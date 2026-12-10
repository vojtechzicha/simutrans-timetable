"""One line's draft timetable (pid-regional/scripts/02c_drafts.py, from PID's PDFs) as a small GTFS export, so a state's
gtfs_lines_later can move the line onto it before PID's own export reaches the date (378 from 4 Jan 2027).
usage: python 01d_draft_feed.py <drafts json> <base export> <date YYYYMMDD of a school weekday> <new export> <line> [...]"""
import csv, io, json, os, re, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(os.path.dirname(HERE), 'data', 'raw', 'gtfs')
drafts, base, day, new, lines = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5:]
D = json.load(open(drafts, encoding='utf-8'))
z = zipfile.ZipFile(os.path.join(RAW, base, 'gtfs.zip')); rd = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding='utf-8-sig'))
k = lambda n: re.sub(r'\W', '', re.sub(r'^praha,\s*', '', n.lower()))
names = {}
for r in rd('stops.txt'): names.setdefault(k(r['stop_name']), r['stop_name'])
R, T, ST, S = [], [], [], {}
for L in lines:
    R.append([f'draft{L}', L, '3'])
    for t in D[L]:
        assert all(k(s) in names for s in t['stops']), [s for s in t['stops'] if k(s) not in names]
        T.append([f'draft{L}', t['tid'], 'wd', 0 if t['sp'] % 2 else 1])
        for i, (s, m) in enumerate(zip(t['stops'], t['times'])):
            n = names[k(s)]; sid = S.setdefault(n, f'd{len(S)}'); h = f'{m // 60}:{m % 60:02d}:00'
            ST.append([t['tid'], i, sid, h, h])
def put(zo, n, head, rows):
    b = io.StringIO(); w = csv.writer(b); w.writerow(head); w.writerows(rows); zo.writestr(n, b.getvalue())
os.makedirs(os.path.join(RAW, new), exist_ok=True)
with zipfile.ZipFile(os.path.join(RAW, new, 'gtfs.zip'), 'w', zipfile.ZIP_DEFLATED) as zo:
    put(zo, 'routes.txt', ['route_id', 'route_short_name', 'route_type'], R)
    put(zo, 'trips.txt', ['route_id', 'trip_id', 'service_id', 'direction_id'], T)
    put(zo, 'stops.txt', ['stop_id', 'stop_name'], [[i, n] for n, i in S.items()])
    put(zo, 'stop_times.txt', ['trip_id', 'stop_sequence', 'stop_id', 'departure_time', 'arrival_time'], ST)
    put(zo, 'calendar.txt', ['service_id', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday', 'start_date', 'end_date'], [['wd', 1, 1, 1, 1, 1, 0, 0, day, day]])
    put(zo, 'calendar_dates.txt', ['service_id', 'date', 'exception_type'], [])
print(new, len(T), 'trips', list(S))

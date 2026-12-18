"""The workday trips of an IDS JMK GTFS export that came without trips.txt, as a small GTFS the pipelines read unchanged.

  python3 gtfs_workday.py 2026-12-18          data/raw/gtfs/2026-12-18/gtfs.zip  ->  data/raw/gtfs/2026-12-18-workday/gtfs.zip

KORDIS exported the feed of 18 Dec 2026 without trips.txt (no route, service or block of any trip). Its api.txt still maps every
trip_id to "line/trip number" (Linka/CVlaku). On the 28 Sep 2026 feed (which has trips.txt) every DPMB tram and trolleybus trip
numbered 1000-1999 runs on Monday-Friday services. Other numbers: 4xxx weekends, 2xxx/3xxx line 12 at weekends, 9xxx garage runs
(34/9005, 3/9004, 30/9005), and 0xxx evening trips of 21 and 31 that run Monday-Thursday (left out with the 9xxx: no daytime trip).
So the workday trips of a line are taken as its trips numbered 1000-1999.

A number can be there more than once (validity variants of the same trip: on 18 Dec the 4 and 9 Christmas-market diversion until
23 Dec next to the regular timetable). The trip with the highest trip_id is kept: for 4 and 9 that is the regular timetable (the same
trips as the 28 Sep feed on Fri 2 Oct); for every other DPMB tram and trolleybus line the variants of a number have the same stops
and times in 13:00-19:00. The written feed has one service, WD (Mon-Fri, the whole of December), only for DPMB's tram (0) and
trolleybus (800) routes. Python 3, standard library only.
"""
import csv, io, os, re, sys, zipfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, 'data', 'raw', 'gtfs')
day = sys.argv[1] if len(sys.argv) > 1 else '2026-12-18'
src = zipfile.ZipFile(os.path.join(RAW, day, 'gtfs.zip'))
rd = lambda n: list(csv.DictReader(io.TextIOWrapper(src.open(n), encoding='utf-8-sig')))

routes = [r for r in rd('routes.txt') if r['route_type'] in ('0', '800')]
rid = {r['route_short_name']: r['route_id'] for r in routes}
keep = {}                                            # (line, number) -> highest trip_id
for l in io.TextIOWrapper(src.open('api.txt'), encoding='utf-8-sig'):
    m = re.match(r'.*= trip_id: (\S+)/(\d+) = (\d+)', l)
    if not m or m.group(1) not in rid or not 1000 <= int(m.group(2)) <= 1999: continue
    k = (m.group(1), int(m.group(2)))
    if k not in keep or int(m.group(3)) > int(keep[k]): keep[k] = m.group(3)
tids = {t: k for k, t in keep.items()}

def write(z, name, header, rows):
    s = io.StringIO(); w = csv.writer(s, lineterminator='\n'); w.writerow(header); w.writerows(rows)
    z.writestr(name, s.getvalue())

out_dir = os.path.join(RAW, day + '-workday'); os.makedirs(out_dir, exist_ok=True)
st = [r for r in rd('stop_times.txt') if r['trip_id'] in tids]
used = {r['stop_id'] for r in st}
with zipfile.ZipFile(os.path.join(out_dir, 'gtfs.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
    write(z, 'routes.txt', ['route_id', 'agency_id', 'route_short_name', 'route_long_name', 'route_type'],
          [[r['route_id'], r['agency_id'], r['route_short_name'], r['route_long_name'], r['route_type']] for r in routes])
    write(z, 'calendar.txt', ['service_id', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday', 'start_date', 'end_date'],
          [['WD', 1, 1, 1, 1, 1, 0, 0, day[:4] + '1201', day[:4] + '1231']])
    write(z, 'calendar_dates.txt', ['service_id', 'date', 'exception_type'], [])
    write(z, 'trips.txt', ['route_id', 'service_id', 'trip_id', 'trip_short_name'],
          [[rid[k[0]], 'WD', t, f'{k[0]}/{k[1]}'] for t, k in sorted(tids.items(), key=lambda kv: int(kv[0]))])
    write(z, 'stops.txt', ['stop_id', 'stop_name'], [[r['stop_id'], r['stop_name']] for r in rd('stops.txt') if r['stop_id'] in used])
    write(z, 'stop_times.txt', ['trip_id', 'arrival_time', 'departure_time', 'stop_id', 'stop_sequence'],
          [[r['trip_id'], r['arrival_time'], r['departure_time'], r['stop_id'], r['stop_sequence']] for r in st])
open(os.path.join(out_dir, 'README.txt'), 'w', encoding='utf-8').write(
    f'Not a download: written by scripts/gtfs_workday.py from ../{day}/gtfs.zip (the IDS JMK export of {day}, which has no trips.txt).\n'
    'DPMB tram and trolleybus trips numbered 1000-1999 (workdays), one per number (the highest trip_id), one service WD (Mon-Fri).\n')
print('workday feed', out_dir, len(tids), 'trips', len(st), 'stop times')

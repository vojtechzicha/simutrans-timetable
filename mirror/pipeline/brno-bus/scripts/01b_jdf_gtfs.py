"""The CIS JŘ export as a small GTFS, so 03_timetable.py reads it like the IDS JMK feed (added 18 Dec 2026, state 2026-12-15).

  python3 01b_jdf_gtfs.py --state 2026-12-15

The state's "jdf" block names the export, the licences, the target day and the day to fall back to:
  {"export": "2026-12-11", "day": "2026-12-15", "fallback_day": "2026-12-10", "lics": [...],
   "names_from": {"gtfs": "2026-09-28", "day": "20260929"}}
Per licence: the version valid on the day (shared rule: latest valid-from, ties to the shortest validity). None of DPMB's own
licences (738xxx) has a version valid on 15 Dec in the export of 11 Dec (every one ends on 12 Dec), so those lines take their
version of the fallback day (Thu 10 Dec 2026), and the line is listed as such in data/derived/<state>/jdf_versions.json.
Stop names: the JDF names ("Brno,,Úzká") become the IDS JMK GTFS names the state's entries use ("Úzká"), learnt by position from
the trips of the names_from day that are in both sources at the same times; a stop never matched keeps a built name (listed).
Writes data/raw/gtfs/<state gtfs_date>/gtfs.zip (one service, running on the state's service_date) and the version list.
"""
import argparse, collections, csv, datetime as dt, io, json, os, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jdf
from common import RAW, DER, state, save, gtfs_path, TRAM

p = argparse.ArgumentParser(); p.add_argument('--state', required=True); a = p.parse_args()
S = state(a.state); J = S['jdf']
D = dt.date.fromisoformat(J['day']); FB = dt.date.fromisoformat(J['fallback_day'])
V = jdf.versions(set(J['lics']), J['export'])

# ---- old feed: full stop lists of the names_from day, by line
def old_trips(path, day):
    z = zipfile.ZipFile(path); rd = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding='utf-8-sig'))
    routes = {r['route_id']: r['route_short_name'] for r in rd('routes.txt') if r['route_type'] == '3'}
    cal = {r['service_id']: r for r in rd('calendar.txt')}; cd = collections.defaultdict(dict)
    for r in rd('calendar_dates.txt'): cd[r['service_id']][r['date']] = r['exception_type']
    wd = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday'][dt.date(int(day[:4]), int(day[4:6]), int(day[6:])).weekday()]
    def act(s):
        e = cd[s].get(day)
        if e: return e == '1'
        c = cal.get(s); return bool(c) and c['start_date'] <= day <= c['end_date'] and c[wd] == '1'
    tr = {t['trip_id']: routes[t['route_id']] for t in rd('trips.txt') if t['route_id'] in routes and act(t['service_id'])}
    names = {r['stop_id']: r['stop_name'].replace('\xa0', ' ') for r in rd('stops.txt')}
    st = collections.defaultdict(list)
    for r in rd('stop_times.txt'):
        if r['trip_id'] in tr:
            f = lambda x: int(x.split(':')[0]) * 60 + int(x.split(':')[1])
            st[r['trip_id']].append((int(r['stop_sequence']), names[r['stop_id']], f(r['departure_time']), f(r['arrival_time'])))
    out = collections.defaultdict(list)
    for k, s in st.items():
        s.sort(); out[tr[k]].append(dict(stops=[x[1] for x in s], dep=s[0][2], arr=s[-1][3]))
    return out

NF = J['names_from']
OLD = old_trips(os.path.join(TRAM, 'data', 'raw', 'gtfs', NF['gtfs'], 'gtfs.zip'), NF['day'])
nd = dt.date(int(NF['day'][:4]), int(NF['day'][4:6]), int(NF['day'][6:]))
pairs = []
for lic in sorted({v['lic'] for v in V}):
    v = jdf.pick([x for x in V if x['lic'] == lic], nd)
    if not v: continue
    old = OLD.get(v['pub'], [])
    for t in jdf.trips(v, nd):
        m = [o for o in old if o['dep'] == t['dep'] and o['arr'] == t['arr'] and len(o['stops']) == len(t['stops'])]
        if len(m) == 1: pairs.append((t, m[0]['stops']))
NAMES = jdf.name_map(pairs)

# ---- the trips of the day
rows = dict(routes=[], trips=[], stop_times=[]); used_names = {}; guessed = set(); info = []
for lic in sorted({v['lic'] for v in V}):
    vs = [x for x in V if x['lic'] == lic]
    v = jdf.pick(vs, D); day = D
    if not v: v = jdf.pick(vs, FB); day = FB
    if not v: info.append(dict(lic=lic, pub=vs[0]['pub'] if vs else '?', version=None)); continue
    T = jdf.tables(v); tt = jdf.trips(v, day, T)
    info.append(dict(lic=lic, pub=v['pub'], name=v['name'], op=v['op'], version=f"{v['frm']:%d %b %Y} – {v['to']:%d %b %Y}", inner=v['inner'],
                     day=day.isoformat(), fallback=day != D, trips=len(tt), links=jdf.links(v, T)))
    rid = 'L' + lic
    rows['routes'].append([rid, '1', v['pub'], v['name'], '3'])
    for t in tt:
        tid = f"{lic}/{t['sp']}"
        rows['trips'].append([rid, 'D', tid, t['to'], lic])
        for i, (z, ar, de) in enumerate(zip(t['stops'], t['arrs'], t['deps'])):
            n = NAMES.get(z)
            if not n: n = jdf.guess_name(z); guessed.add((z, n))
            used_names[n] = 1
            f = lambda m: '%d:%02d:00' % (m // 60, m % 60)
            rows['stop_times'].append([tid, f(ar), f(de), n, str(i + 1)])

dest = os.path.join(RAW, 'gtfs', S['gtfs_date'], 'gtfs.zip'); os.makedirs(os.path.dirname(dest), exist_ok=True)
def csvs(hd, rs):
    b = io.StringIO(); w = csv.writer(b, lineterminator='\n'); w.writerow(hd); w.writerows(rs); return b.getvalue()
sd = S['service_date']
buf = io.BytesIO()     # built in memory: seeking in a file on the synced drive timed out
with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, hd, rs in (('routes.txt', ['route_id', 'agency_id', 'route_short_name', 'route_long_name', 'route_type'], rows['routes']),
                      ('trips.txt', ['route_id', 'service_id', 'trip_id', 'trip_headsign', 'licence'], rows['trips']),
                      ('stop_times.txt', ['trip_id', 'arrival_time', 'departure_time', 'stop_id', 'stop_sequence'], rows['stop_times']),
                      ('stops.txt', ['stop_id', 'stop_name'], [[n, n] for n in sorted(used_names)]),
                      ('calendar.txt', ['service_id', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday', 'start_date', 'end_date'],
                       [['D', '0', '0', '0', '0', '0', '0', '0', sd, sd]]),
                      ('calendar_dates.txt', ['service_id', 'date', 'exception_type'], [['D', sd, '1']])):
        zi = zipfile.ZipInfo(n, (2026, 12, 18, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED; z.writestr(zi, csvs(hd, rs))
open(dest, 'wb').write(buf.getvalue())
save(dict(export=J['export'], day=J['day'], fallback_day=J['fallback_day'], versions=info, guessed=sorted(guessed)),
     os.path.join(DER, S['name'], 'jdf_versions.json'))
print('jdf', dest, len(rows['trips']), 'trips;', sum(1 for x in info if x.get('fallback')), 'licences on the fallback day;',
      len(guessed), 'stop names not matched:', sorted(guessed)[:12])

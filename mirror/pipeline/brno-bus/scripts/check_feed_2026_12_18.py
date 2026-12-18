"""How far a state's trips are from the IDS JMK feed of 18 Dec 2026 (data valid from 18 Dec; no trips.txt, so no calendar per trip).
Since the state of 15 Dec takes its trips from that feed (01c_feed_gtfs.py), this is now a self-check: it should find no line moved.

  python3 check_feed_2026_12_18.py --state 2026-12-15

The feed's api.txt names each trip "line/trip number". DPMB numbers its workday trips 100-399 and 1000-3999 (weekend 400s and
4000s, school-holiday workdays 5000s: read from the JDF fixed codes of 10 Dec), so the feed's workday trips of a line are those
numbers. Per line: trips of the state against the feed's (same number: departure / arrival moved; numbers only on one side). Then
the lines that moved are rebuilt from the feed's trips (a copy of the state's GTFS with those lines swapped) and 03_timetable's
values compared: what the cards would type on the 18 Dec data. Writes data/derived/<state>/feed18_check.json. Nothing of the
state changes; the result goes to the page's To check list.
"""
import argparse, collections, csv, io, json, os, re, shutil, subprocess, sys, tempfile, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import RAW, DER, TRAM, BASE, state, save, gtfs_path

p = argparse.ArgumentParser(); p.add_argument('--state', required=True); a = p.parse_args()
S = state(a.state)
F18 = os.path.join(TRAM, 'data', 'raw', 'gtfs', '2026-12-18', 'gtfs.zip')
wk = lambda n: 100 <= n < 400 or 1000 <= n < 4000
mins = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])

# ---- the feed: workday trips of every line, full stop lists
z = zipfile.ZipFile(F18); rd = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding='utf-8-sig'))
api = {}
for ln in io.TextIOWrapper(z.open('api.txt'), encoding='utf-8-sig'):
    m = re.match(r'Linka/CVlaku = trip_id: (\S+)/(\d+) = (\d+)', ln.strip())
    if m: api[m.group(3)] = (m.group(1), int(m.group(2)))
names = {r['stop_id']: r['stop_name'].replace('\xa0', ' ') for r in rd('stops.txt')}
# the state's GTFS: line names and licences (the feed names some lines by licence number: E50 = 790)
zs = zipfile.ZipFile(gtfs_path(S)); rds = lambda n: list(csv.DictReader(io.TextIOWrapper(zs.open(n), encoding='utf-8')))
routes = {r['route_id']: r['route_short_name'] for r in rds('routes.txt')}
tr_s = {r['trip_id']: r for r in rds('trips.txt')}
alias = {str(int(t['licence'][3:])): routes[t['route_id']] for t in tr_s.values() if t['licence'].startswith('738')}   # the feed's 790 = E50 ...
# the regional lines 211, 302 and 303 and the lines a state takes by trip number (33's bus trips, 73, 610, 611) are left out: the feed holds every operator's trips under one line name and numbers DPMB's
# 211 trips below 100 (their DPMB trips, matched by number and first departure on 18 Dec 2026, were all the same)
want = set(S['line_order']) - {'211', '302', '303'} - set(S.get('feed', {}).get('by_number', {}))   # lines taken by trip number: other operators' or a trolleybus line's trips share the name
st18 = {}; cp = collections.defaultdict(lambda: collections.defaultdict(list))
for r in rd('stop_times.txt'):
    k = api.get(r['trip_id'])
    if not k: continue
    l = alias.get(k[0], k[0])
    if l in want and wk(k[1]) and r['trip_id']:
        cp[(l, k[1])][int(r['trip_id'])].append((int(r['stop_sequence']), names[r['stop_id']], mins(r['arrival_time']), mins(r['departure_time'])))
# one copy per trip number: the data holds a trip once per calendar; the term-time copy (trip_id 36000-41999), else the first
# (fixed 18 Dec 2026: the stop_times of all copies had been merged into one trip, which moved E56 and others by 15-30 min)
for key, copies in cp.items():
    tid = next((t for t in sorted(copies) if 36000 <= t < 42000), min(copies)); st18[key] = copies[tid]
st_s = collections.defaultdict(list)
for r in rds('stop_times.txt'): st_s[r['trip_id']].append(r)
own = {}
for k, rows in st_s.items():
    t = tr_s[k]; l = routes[t['route_id']]
    if l in want and t['licence'].startswith('738'):
        own[(l, int(k.split('/')[1]))] = (mins(rows[0]['departure_time']), mins(rows[-1]['arrival_time']), [x['stop_id'] for x in rows])

per = {}
for l in sorted(want):
    a_ = {n: v for (ll, n), v in own.items() if ll == l}; b_ = {}
    for (ll, n), v in st18.items():
        if ll == l: v.sort(); b_[n] = (v[0][3], v[-1][2], [x[1] for x in v])
    moved = [n for n in a_ if n in b_ and a_[n] != b_[n]]
    pm = lambda n, src: 780 <= src[n][0] < 1140
    per[l] = dict(state=len(a_), feed=len(b_), moved=len(moved), moved_pm=sum(1 for n in moved if pm(n, a_)),
                  only_state=sorted(n for n in a_ if n not in b_), only_feed=sorted(n for n in b_ if n not in a_),
                  only_state_pm=sum(1 for n in a_ if n not in b_ and pm(n, a_)), only_feed_pm=sum(1 for n in b_ if n not in a_ and pm(n, b_)))
changed = [l for l, x in per.items() if x['state'] and (x['moved_pm'] or x['only_state_pm'] or x['only_feed_pm'])]

# ---- the state's GTFS with the changed lines' trips taken from the feed, and 03_timetable on it
tmp = os.path.join(DER, S['name'], '_feed18_tmp'); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
out = io.BytesIO()
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as zo:
    rid = {v: k for k, v in routes.items()}
    keep = {k for k, t in tr_s.items() if not (routes[t['route_id']] in changed and t['licence'].startswith('738'))}
    tr_rows = [[t['route_id'], t['service_id'], t['trip_id'], t['trip_headsign'], t['licence']] for k, t in tr_s.items() if k in keep]
    stt = [[r['trip_id'], r['arrival_time'], r['departure_time'], r['stop_id'], r['stop_sequence']] for k, rows in st_s.items() if k in keep for r in rows]
    stops = {r['stop_id'] for r in rds('stops.txt')}
    f = lambda m: '%d:%02d:00' % (m // 60, m % 60)
    for (l, n), v in st18.items():
        if l not in changed: continue
        tid = f'F18/{l}/{n}'; tr_rows.append([rid[l], 'D', tid, v[-1][1], 'feed18'])
        for i, (q, nm, ar, de) in enumerate(v): stt.append([tid, f(ar), f(de), nm, str(i + 1)]); stops.add(nm)
    def w(n, hd, rs):
        b = io.StringIO(); c = csv.writer(b, lineterminator='\n'); c.writerow(hd); c.writerows(rs); zo.writestr(n, b.getvalue())
    w('routes.txt', ['route_id', 'agency_id', 'route_short_name', 'route_long_name', 'route_type'], [[r['route_id'], r['agency_id'], r['route_short_name'], r['route_long_name'], r['route_type']] for r in rds('routes.txt')])
    w('trips.txt', ['route_id', 'service_id', 'trip_id', 'trip_headsign', 'licence'], tr_rows)
    w('stop_times.txt', ['trip_id', 'arrival_time', 'departure_time', 'stop_id', 'stop_sequence'], stt)
    w('stops.txt', ['stop_id', 'stop_name'], [[s, s] for s in sorted(stops)])
    for n in ('calendar.txt', 'calendar_dates.txt'): zo.writestr(n, zs.read(n))
# run 03_timetable on a copy of the pipeline folder (its state and derived folder), so nothing of the real state is touched
sb = os.path.join(tmp, 'pipeline'); os.makedirs(sb)
for d in ('brno', 'brno-trolleybus'):
    os.symlink(os.path.join(os.path.dirname(BASE), d), os.path.join(sb, d))
shutil.copytree(os.path.join(BASE, 'scripts'), os.path.join(sb, 'brno-bus', 'scripts'), ignore=shutil.ignore_patterns('__pycache__'))
os.makedirs(os.path.join(sb, 'brno-bus', 'states')); os.makedirs(os.path.join(sb, 'brno-bus', 'data', 'raw', 'gtfs', 'feed18'))
open(os.path.join(sb, 'brno-bus', 'data', 'raw', 'gtfs', 'feed18', 'gtfs.zip'), 'wb').write(out.getvalue())
S2 = json.load(open(os.path.join(BASE, 'states', S['name'] + '.json'), encoding='utf-8')); S2['gtfs_date'] = 'feed18'
gone = [sl['id'] for sl in S2['simutrans_lines'] if all(e[0] in changed and per[e[0]]['feed'] == 0 for e in sl['entries'])]
S2['simutrans_lines'] = [sl for sl in S2['simutrans_lines'] if sl['id'] not in gone]
# an entry that keeps some minutes of a leg (41V / 41L: {"mod": 60, "keep": [16]}) follows its trips by number into the feed
refilter = []
for sl in S2['simutrans_lines']:
    for e in sl['entries']:
        if len(e) > 3 and isinstance(e[3], dict) and 'keep' in e[3] and e[0] in changed:
            nums = {n for (l, n), v in own.items() if l == e[0] and v[0] % e[3]['mod'] in e[3]['keep'] and v[2][0] == e[1] and v[2][-1] == e[2]}
            kk = sorted({st18[(e[0], n)][0][3] % e[3]['mod'] for n in nums if (e[0], n) in st18})
            refilter.append(dict(line=sl['id'], entry=e[:3], keep=[e[3]['keep'], kk])); e[3] = dict(e[3], keep=kk)
json.dump(S2, open(os.path.join(sb, 'brno-bus', 'states', S['name'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
_r = subprocess.run([sys.executable, '03_timetable.py', '--state', S['name']], cwd=os.path.join(sb, 'brno-bus', 'scripts'), capture_output=True, text=True); print(_r.stdout[-3000:], _r.stderr[-2000:]) if _r.returncode else None
T2 = json.load(open(os.path.join(sb, 'brno-bus', 'data', 'derived', S['name'], 'timetable.json'), encoding='utf-8'))
T1 = json.load(open(os.path.join(DER, S['name'], 'timetable.json'), encoding='utf-8'))
B = {s['id']: s for s in T2['schedule']}; diffs = {}
for s in T1['schedule']:
    if s['id'] not in B: diffs[s['id']] = dict(gone=True); continue
    x = B[s['id']]
    ra = [(r['stop'], r['every'], r['set'], r['real']) for r in s['rows']]; rb = [(r['stop'], r['every'], r['set'], r['real']) for r in x['rows']]
    na, nb = (s['need'] or {}).get('vehicles'), (x['need'] or {}).get('vehicles')
    if ra != rb or na != nb:
        diffs[s['id']] = dict(need=[na, nb], rows=[dict(stop=p_[0], now=dict(every=p_[1], offset=p_[2], real=p_[3]), feed=dict(every=q[1], offset=q[2], real=q[3]))
                                                  for p_, q in zip(ra, rb) if p_ != q])
shutil.rmtree(tmp, ignore_errors=True)
save(dict(feed='2026-12-18', lines=per, changed=changed, typed=diffs, refilter=refilter, gone=gone), os.path.join(DER, S['name'], 'feed18_check.json'))
print('feed 18 Dec: lines with afternoon trips moved, added or gone:', changed)
for k, v in diffs.items(): print('  ', k, 'gone' if v.get('gone') else '') if v.get('gone') else print('  ', k, 'buses', v['need'], [(r['stop'], r['now']['offset'], '->', r['feed']['offset'], r['feed']['every']) for r in v['rows']])

"""Through and switching buses at the termini of the lines on "Praha: buses", read on Tue 15 Dec 2026 (PID export of 2 Dec 2026,
pipeline/praha-bus/data/raw/gtfs/2026-12-02, read only).   python3 -I kraj/praha-bus_switch.py -> data/praha-bus_switch.json

1. Through buses: PID's block_id links trips one bus runs straight on (the bus changes number). Every pair of consecutive trips of one
   block where the line changes, counted 13:00-19:00 per (line in, line out, stop), with the wait.
2. Switching: at every stop where a line of this page ends or starts, 13:00-19:00, each bus line's arrivals and departures there. A line that
   arrives more than it leaves next to one that leaves more than it arrives (Step 5b), with the wait from each surplus arrival to the next
   surplus departure of the other line, is a candidate; a constant wait over three or more such pairs is listed.
Lines of this page: the cards' lines and their companions (praha-bus_trips.json keys)."""
import collections, csv, datetime, io, json, os, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
Z = os.path.join(PIPE, 'praha-bus', 'data', 'raw', 'gtfs', '2026-12-02', 'gtfs.zip'); SD = '20261215'
import subprocess
SCR = os.path.join(HERE, 'data'); TRF = os.path.join(SCR, 'praha-bus_trips.json')        # the trips cache, written by praha-bus_trips.py
if not os.path.exists(TRF): subprocess.run([sys.executable, '-I', os.path.join(HERE, 'praha-bus_trips.py'), '--cache', SCR], check=True)   # as praha-bus_stops.py
PAGE = set(json.load(open(TRF, encoding='utf-8')))
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
def mins(t): h, m = t.split(':')[:2]; return int(h) * 60 + int(m)
z = zipfile.ZipFile(Z); rd = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding='utf-8-sig'))
routes = {r['route_id']: r['route_short_name'] for r in rd('routes.txt') if r['route_type'] in ('3', '11')}
cal = {r['service_id']: r for r in rd('calendar.txt')}
cd = collections.defaultdict(dict)
for r in rd('calendar_dates.txt'): cd[r['service_id']][r['date']] = r['exception_type']
def active(sid):
    e = cd[sid].get(SD)
    if e: return e == '1'
    c = cal.get(sid); return bool(c) and c['start_date'] <= SD <= c['end_date'] and c['tuesday'] == '1'
trips = {t['trip_id']: t for t in rd('trips.txt') if t['route_id'] in routes and active(t['service_id'])}
stops = {r['stop_id']: r['stop_name'].replace('\xa0', ' ') for r in rd('stops.txt')}
fl = {}
for r in rd('stop_times.txt'):
    if r['trip_id'] not in trips: continue
    q = int(r['stop_sequence']); c = fl.get(r['trip_id'])
    f = (q, r['stop_id'], r['departure_time']); l = (q, r['stop_id'], r['arrival_time'])
    if not c: fl[r['trip_id']] = [f, l]
    else:
        if q < c[0][0]: c[0] = f
        if q > c[1][0]: c[1] = l
T = [dict(id=k, line=routes[t['route_id']], o=stops[fl[k][0][1]], d=stops[fl[k][1][1]], dep=mins(fl[k][0][2]), arr=mins(fl[k][1][2]), block=t['block_id'])
     for k, t in trips.items() if k in fl]
W = lambda m: 780 <= m < 1140
# 1. through buses by block_id
blk = collections.defaultdict(list)
for t in T:
    if t['block']: blk[t['block']].append(t)
thr = collections.defaultdict(list)
for v in blk.values():
    v.sort(key=lambda t: t['dep'])
    for a, c in zip(v, v[1:]):
        if a['line'] != c['line'] and (a['line'] in PAGE or c['line'] in PAGE) and W(a['arr']):
            thr[(a['line'], c['line'], a['d'] if a['d'] == c['o'] else f'{a["d"]} / {c["o"]}')].append(f'{hm(a["arr"])}→{hm(c["dep"])}')
# 2. switching at termini (one-way surplus pairs)
arrs = collections.defaultdict(lambda: collections.defaultdict(list)); deps = collections.defaultdict(lambda: collections.defaultdict(list))
for t in T:
    if W(t['arr']): arrs[t['d']][t['line']].append(t['arr'])
    if W(t['dep']): deps[t['o']][t['line']].append(t['dep'])
sw = []
for s in set(arrs) | set(deps):
    lines = set(arrs[s]) | set(deps[s])
    if not lines & PAGE: continue
    sur_in = {L: len(arrs[s][L]) - len(deps[s][L]) for L in lines}
    for A in lines:
        for B in lines:
            if A == B or sur_in[A] < 3 or sur_in[B] > -3 or not ({A, B} & PAGE): continue
            a_ = sorted(arrs[s][A]); b_ = sorted(deps[s][B]); used = set(); waits = []
            for x in a_:
                y = next((y for y in b_ if y >= x and y not in used and y - x <= 40), None)
                if y is not None: used.add(y); waits.append(y - x)
            if len(waits) < 3: continue
            c = collections.Counter(waits).most_common(1)[0]
            sw.append(dict(stop=s, a=A, b=B, a_in=len(arrs[s][A]), a_out=len(deps[s][A]), b_in=len(arrs[s][B]), b_out=len(deps[s][B]),
                           pairs=len(waits), waits=waits, common_wait=c[0], common_n=c[1]))
out = dict(day=SD, through=[dict(a=a, b=c, stop=s, n=len(v), times=v) for (a, c, s), v in sorted(thr.items(), key=lambda kv: -len(kv[1]))],
           switching=sorted(sw, key=lambda x: -x['common_n']))
json.dump(out, open(os.path.join(HERE, 'data', 'praha-bus_switch.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for x in out['through']: print('THROUGH', x['a'], '->', x['b'], 'at', x['stop'], x['n'], x['times'][:8])
for x in out['switching']: print('SWITCH', x['a'], '->', x['b'], 'at', x['stop'], f"{x['a']} in {x['a_in']} out {x['a_out']}; {x['b']} in {x['b_in']} out {x['b_out']}", 'waits', x['waits'], 'common', x['common_wait'], x['common_n'])

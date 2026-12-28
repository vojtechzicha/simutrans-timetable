"""Which trip a vehicle runs after which: registers/PLK/live/<date>/pmdp.tsv (PMDP's own map: once a minute every vehicle with its fleet number and trip id) read vehicle by vehicle.
                              python3 -I -X utf8 scripts/07_turns.py [date ...] [--from H:MM] [--to H:MM] [--line 4,33,40] [--vehicles] [--types]
The trip id is the feed's trip_id with a minus; it is looked up in the whole feed (registers/PLK/2026-12-22/gtfs), so any service day works. 22 Dec 2026 - 3 Jan 2027 is holiday service:
turns and types only, never frequency. Prints per terminus the turns from one line and end to the next one, with the wait by the timetable (--vehicles: every vehicle's trips; --types: the fleet numbers of every line).
A turn is counted only when both trips were seen on the vehicle and the second starts where the first ends."""
import collections, csv, glob, io, os, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); REG = os.path.join(os.path.dirname(ROOT), 'registers', 'PLK'); arg = sys.argv[1:]
opt = lambda n, d: arg[arg.index(n) + 1] if n in arg else d
mn = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1]); hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
lo, hi = mn(opt('--from', '0:00')), mn(opt('--to', '30:00')); only = set(opt('--line', '').split(',')) - {''}
days = [a for a in arg if a.startswith('20')] or [os.path.basename(p) for p in sorted(glob.glob(os.path.join(REG, 'live', '20*'))) if os.path.exists(os.path.join(p, 'pmdp.tsv'))]
rows = {}; ids = set()
for day in days:
    for l in open(os.path.join(REG, 'live', day, 'pmdp.tsv'), encoding='utf-8'):
        r = l.rstrip('\n').split('\t')
        if len(r) < 10: continue
        t = r[5].lstrip('-'); ids.add(t); k = (day, r[1], t); rows.setdefault(k, [r[3], r[8], r[9], r[0], r[0]])[4] = r[0]
times = collections.defaultdict(list); z = zipfile.ZipFile(os.path.join(REG, '2026-12-22', 'gtfs', 'gtfs.zip'))
for x in csv.DictReader(io.TextIOWrapper(z.open('stop_times.txt'), 'utf-8-sig')):
    if x['trip_id'] in ids: times[x['trip_id']].append((int(x['stop_sequence']), int(x['departure_time'][:-6]) * 60 + int(x['departure_time'][-5:-3]), int(x['arrival_time'][:-6]) * 60 + int(x['arrival_time'][-5:-3])))
V = collections.defaultdict(list); lost = 0
for (day, v, t), (L, fr, to, a, b) in rows.items():
    q = sorted(times.get(t, []))
    if not q: lost += 1; continue
    V[(day, v)].append((q[0][1], q[-1][2], L, fr, to))
P = collections.defaultdict(list); types = collections.defaultdict(set)
for (day, v), x in V.items():
    x.sort()
    for a, b in zip(x, x[1:]):
        if a[4] == b[3] and lo <= b[0] < hi and (not only or {a[2], b[2]} & only): P[(b[3], a[2], a[3], b[2], b[4])].append((b[0], b[0] - a[1], v))
    for a in x: types[a[2]].add(int(v))
print(', '.join(days), '|', len(V), 'vehicles,', len(rows), 'trips' + (f', {lost} not in the feed' if lost else ''))
for (stop, a, fr, b, to), x in sorted(P.items(), key=lambda y: (y[0][0], y[0][1], y[0][3])):
    print(f"  {stop}: {a} from {fr} -> {b} to {to}  {len(x)}x  " + ' '.join(f'{hm(d)}(wait {w}, {v})' for d, w, v in sorted(x))[:260])
if '--types' in arg:
    for L in sorted(types, key=lambda x: (len(x), x)): print(f'  {L:>3}: ' + ' '.join(map(str, sorted(types[L]))))
if '--vehicles' in arg:
    for (day, v), x in sorted(V.items()):
        if not only or {a[2] for a in x} & only: print(day, v, ' | '.join(f'{a[2]} {hm(a[0])}-{hm(a[1])} {a[3]} > {a[4]}' for a in x))

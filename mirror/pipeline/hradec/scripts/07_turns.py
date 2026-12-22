"""Which buses leave as another line: registers/HKK/live/<date>/dpmhk.tsv (the town's own map) read vehicle by vehicle.
                                                        python3 -I -X utf8 scripts/07_turns.py [date ...] [--from H:MM] [--to H:MM] [--all] [--lines]
The map gives, per minute and vehicle: line, route number (line and path: 24001 = 24 Terminál HD - Pod Strání, 24002 = back; not a vehicle duty: two vehicles have
the same one at once), trip number (the departure time, 2032 = 20:32). So a vehicle's day is read from the vehicle number alone: its trips in order, and at each turn the line it
came as, the stop, the wait, the line it left as. 21 Dec - 3 Jan is holiday service: turns only, never frequency.
Prints per terminus the turns of each pair of lines, those that change line first, then (--lines) the vehicles of each line and (--all) every vehicle's trips."""
import collections, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); LIVE = os.path.join(os.path.dirname(ROOT), 'registers', 'HKK', 'live')
arg = sys.argv[1:]; opt = lambda n, d: arg[arg.index(n) + 1] if n in arg else d
mn = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
lo, hi = mn(opt('--from', '0:00')), mn(opt('--to', '24:00'))
days = [a for a in arg if a.startswith('20')] or [os.path.basename(p) for p in sorted(glob.glob(os.path.join(LIVE, '20*')))]
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
for day in days:
    V = collections.defaultdict(list)                    # vehicle -> [[line, route, dep, final stop, first seen, last seen, last previous stop]]
    for l in open(os.path.join(LIVE, day, 'dpmhk.tsv'), encoding='utf-8'):
        r = l.rstrip('\n').split('\t')
        if len(r) < 10 or not r[4].isdigit(): continue
        t = mn(r[0]); d = int(r[4]) // 100 * 60 + int(r[4]) % 100; k = (r[2], r[3], d, r[7])
        if t < d - 60 and t > 200: continue              # a trip shown more than an hour ahead: not that vehicle's next one yet
        o = next((x for x in V[r[1]] if tuple(x[:3]) == k[:3]), None)     # the map shows the old and the new trip in turn for some minutes at a terminus
        if o: o[5:] = [t, r[6]]
        else: V[r[1]].append(list(k) + [t, t, r[6]])
    for v in V: V[v].sort(key=lambda x: (x[2] + 1440 if x[2] < 200 else x[2], x[4]))
    print('====', day, len(V), 'vehicles,', sum(map(len, V.values())), 'trips')
    P = collections.defaultdict(list)
    for v, ts in V.items():
        for a, b in zip(ts, ts[1:]):
            if lo <= b[2] < hi: P[(a[3], a[0], b[0])].append((b[2], v, a[2], b[4] - a[5], b[3]))
    for ch in (True, False):
        print('-- turns onto another line' if ch else '-- turns on the same line')
        for (stop, a, b), x in sorted(P.items(), key=lambda y: (y[0][0], int(y[0][1]) if y[0][1].isdigit() else 0, y[0][2])):
            if (a != b) == ch: print(f"  {stop:24} {a:>3} -> {b:<3} {len(x):3}x  " + ' '.join(f'{hm(d)}({v}<{hm(p)})' for d, v, p, w, to in sorted(x))[:300])
    if '--lines' in arg:                                 # which vehicles were on which line (numbers for the register: length, articulated or not)
        B = collections.defaultdict(set)
        for v, ts in V.items():
            for x in ts: B[x[0]].add(int(v))
        for L in sorted(B, key=lambda x: (len(x), x)): print(f'  {L:>3}: ' + ' '.join(map(str, sorted(B[L]))))
    if '--all' in arg:
        for v in sorted(V, key=int): print(v, ' | '.join(f'{x[0]} {hm(x[2])}>{x[3]}' for x in V[v]))

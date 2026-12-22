"""What the real trams and trolleybuses do at the termini, from a day of DPO's live feed (one file a minute, */data/raw/<day>/live/):
    python3 -I kraj/ostrava_koleje_turns.py 2026-12-22 [from hhmm] [to hhmm] [-v]
A turn = one vehicle's next trip after a trip that it was followed to the end of (gap up to 40 min). Prints, per terminus, which line came in and which
line the same vehicle left as, with the vehicles and times; -v lists every vehicle's trips. Only trams / trolleybuses that carry passengers are in
the feed, so runs to the depot after the last trip do not show. Used for the "vehicles that change line" sentences of the page.
Then, for the lines with two ends (4, 7, 8, 17, 101), whether a vehicle keeps to one end: every trip seen is matched with a trip of the 15 Dec timetable
(the stops it passed and when, up to 12 min late), and at the shared end the end it came from is listed with the end it left for. 107 shows it by itself: the
feed runs Bartovice - sídliště Fifejdy - Hranečník as one trip."""
import collections, json, os, re, statistics, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
a = [x for x in sys.argv[1:] if not x.startswith('-')]; day = a[0]; lo = a[1] if len(a) > 1 else '0000'; hi = a[2] if len(a) > 2 else '2400'
mn = lambda h: int(h[:2]) * 60 + int(h[2:]); hm = lambda h: f'{int(h[:2])}:{h[2:]}'
for name in ('ostrava', 'ostrava-trolleybus'):
    D = os.path.join(PIPE, name, 'data', 'raw', day, 'live')
    if not os.path.isdir(D): continue
    fs = sorted(f for f in os.listdir(D) if f.endswith('.json') and len(f) == 18 and lo <= f[9:13] <= hi); V = collections.defaultdict(list)
    for f in fs:
        for x in json.load(open(os.path.join(D, f), encoding='utf-8')):
            v = V[x['n']]; k = (x['r'], x.get('trip'))
            if v and v[-1]['k'] == k: v[-1].update(z=f[9:13], last=x.get('last'))
            else: v.append(dict(k=k, a=f[9:13], z=f[9:13], r=x['r'], s=x['s'], to=x['to'], fr=x.get('last'), last=x.get('last')))
    T = collections.defaultdict(list)
    for n, v in V.items():
        for p, q in zip(v, v[1:]):
            if p['r'] and q['r'] and mn(q['a']) - mn(p['z']) <= 40: T[p['to']].append((p['r'], q['r'], n, p['z'], q['a'], q['to']))
    print(f'== {name} {day}: {len(fs)} polls {fs[0][9:13]}-{fs[-1][9:13]}, {len(V)} vehicles')
    for t in sorted(T, key=lambda t: -len(T[t])):
        c = collections.defaultdict(list)
        for p, q, n, z, b, to in T[t]: c[(p, q)].append(f'{n} {hm(z)}-{hm(b)}' + (f' >{to}' if p != q else ''))
        print(t); [print(f'   {p} -> {q}: {len(x)}  ', '; '.join(sorted(x, key=lambda y: mn(y.split()[1].split("-")[0].replace(":", "").zfill(4))))) for (p, q), x in sorted(c.items())]
    if '-v' in sys.argv:
        for n in sorted(V): print(n, ' ; '.join(f"{x['r']}/{x['s']} {hm(x['a'])}-{hm(x['z'])} >{x['to']} ({x['fr']}..{x['last']})" for x in V[n]))
# ---- lines with two ends
HUB = {'4': 'Martinov', '7': 'Výškovice', '8': 'Poruba,Vřesinská', '17': 'Dubina', '101': 'hlavní nádraží'}
key = lambda x: re.sub(r'[^a-z0-9]+', '', ''.join(c for c in unicodedata.normalize('NFD', (x or '').lower()) if not unicodedata.combining(c)).split(',')[-1])
tm = lambda m: f'{m // 60}:{m % 60:02d}'
def match(trips, obs):
    """the timetable trip that passes the stops seen at the times seen (median delay -2..12 min, spread up to 8)"""
    best = None
    for t in trips:
        at = collections.defaultdict(list)
        for z, m in zip(t['stops'], t['times']): at[key(z)].append(m)
        d = [min((o - m for m in at[key(z)]), key=abs) for o, z in obs if key(z) in at]
        if len(d) < max(2, 0.6 * len(obs)): continue
        md, sp = statistics.median(d), max(d) - min(d)
        if -2 <= md <= 12 and sp <= 8:
            c = abs(md - 2) + sp * 0.3 - len(d) * 0.05
            if best is None or c < best[0]: best = (c, t)
    return best and best[1]
for name in ('ostrava', 'ostrava-trolleybus'):
    D = os.path.join(PIPE, name, 'data', 'raw', day, 'live')
    if not os.path.isdir(D): continue
    TT = json.load(open(os.path.join(PIPE, name, 'data', 'derived', '2026-12-15', 'trips.json'), encoding='utf-8')); V = collections.defaultdict(list); R = collections.defaultdict(list)
    for f in sorted(f for f in os.listdir(D) if f.endswith('.json') and len(f) == 18 and lo <= f[9:13] <= hi):
        for x in json.load(open(os.path.join(D, f), encoding='utf-8')):
            if x['r'] not in HUB: continue
            v = V[x['n']]; k = (x['r'], x.get('trip'))
            if not v or v[-1]['k'] != k: v.append(dict(k=k, r=x['r'], obs=[]))
            if x.get('last') and (not v[-1]['obs'] or v[-1]['obs'][-1][1] != x['last']): v[-1]['obs'].append((mn(f[9:13]), x['last']))
    for n, v in V.items():
        M = [match(TT[x['r']], x['obs']) if len(x['obs']) > 1 else None for x in v]
        for a_, a, b in zip(v, M, M[1:]):
            if a and b and HUB[a_['r']] in a['stops'][-1] and HUB[a_['r']] in b['stops'][0]:
                R[a_['r']].append((a['stops'][0].split(',')[-1], b['stops'][-1].split(',')[-1], f"{n} {tm(a['times'][-1])}-{tm(b['times'][0])}"))
    for r, l in R.items():
        print('== line', r, 'at', HUB[r].split(',')[-1], '(timetable minutes)')
        for x, y in sorted({(p, q) for p, q, _ in l}): z = [t for p, q, t in l if (p, q) == (x, y)]; print(f'   from {x} -> to {y}: {len(z)}  ', '; '.join(z))

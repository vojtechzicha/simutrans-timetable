"""Every real trip of 12:00-20:00 against the typed departures of this page:  python3 -X utf8 authoring/compare.py [line ...]      (after scripts/run.py; read by write_method_check.py)
near(trip) = (minutes the nearest typed bus is later (+) or earlier (-), Simutrans line, share of the trip's stops on that row), read at the first stop both have; first the rows under the trip's own number, then all."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); A = sys.argv[1:]; sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json'); S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; RD = json.load(open(os.path.join(ROOT, 'data', 'derived', 'roads.json'), encoding='utf-8')); hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
key = {}
for fr, to, st, tm in RD: key.setdefault((fr, to, tuple(st)), tm)
ROWS = []                                                # (Simutrans line, numbers, interval, departures at the first stop, stops, minutes)
for L, x in S.items():
    for y in x['sim']:
        prev = None
        for g in y['legs']:
            tm = key[g['fr'], g['to'], tuple(g['stops'])]; dep = g['real'] if not g['untimed'] else [(m + prev[1]) % y['every'] for m in prev[0]]
            prev = (dep, g['rt']); ROWS.append((y['name'], g['lines'], y['every'], dep, g['stops'], tm))
def match(a, b):
    """the stops both roads have, in order: [(index in a, index in b)]; the longest run found from every first stop"""
    best = []
    for j0 in [j for j, z in enumerate(b) if z in a[:max(1, len(a) // 2)]][:6]:
        o, j = [], j0
        for i in range(a.index(b[j0]), len(a)):
            k = next((k for k in range(j, len(b)) if b[k] == a[i]), None)
            if k is not None: o.append((i, k)); j = k + 1
        if len(o) > len(best): best = o
    return best
def near(L, t, own=True, share=0.75):
    n = [lib.AL(lib.nm(z)) for z in t['stops']]; best = None
    for name, ln, P, dep, st, tm in ROWS:
        if own and L not in ln: continue
        m = match(n, st)
        if len(m) < 2 or len(m) < share * len(n): continue
        i, k = m[0]
        for d in dep:
            v = (d + tm[k] - t['times'][i] + P // 2) % P - P // 2
            if best is None or abs(v) < abs(best[0]) or (abs(v) == abs(best[0]) and len(m) / len(n) > best[2]): best = (v, name, len(m) / len(n))
    return best
if __name__ == '__main__':
    for L in A or T:
        print('==', L)
        for par in (1, 0):
            for t in sorted((t for t in T[L] if t['sp'] % 2 == par and 720 <= t['dep'] < 1200), key=lambda t: t['dep']):
                b = near(L, t); c = '' if b and b[2] >= .75 else near(L, t, own=False, share=.5)
                print(f"  {hm(t['dep'])} {lib.nm(t['fr'])} > {lib.nm(t['to'])} ({t['arr'] - t['dep']}) | " + (f"{b[0]:+d} {b[1]} ({b[2]:.0%})" if b else f"NOT UNDER ITS NUMBER; other: {c and f'{c[0]:+d} {c[1]} ({c[2]:.0%})'}"))

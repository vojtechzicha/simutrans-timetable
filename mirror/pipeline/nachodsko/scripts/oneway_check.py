"""Real frequency in each direction on its own:  python3 -X utf8 scripts/oneway_check.py [min gap, default 1]
For every pair of stops that follow each other on a real trip of 12:00-20:00, the trips that call at the first and later at the second, over all lines of the sheet together:
real and typed. Lists the pairs with fewer typed than real ones (thin_both.py needs both directions thin on one line, village_check.py a quarter fewer). A typed slot's time at a
stop is worked out from the stop times of the real trips that run both stops, else from the even spread. Pairs of one road with the same counts are put on one line."""
import collections, json, os, re, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); GAP = int(sys.argv[1]) if len(sys.argv) > 1 else 1
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json')
# the legs of our line numbers that another page types: 330 in 313 + 330 (Rychnovsko), 421 in 301 + 421 (Trutnovsko)
XL = []
for sid in ('rychnovsko', 'trutnovsko'):
    f = os.path.join(PIPE, sid, 'data', 'derived', 'schedule.json')
    for k, x in json.load(open(f, encoding='utf-8')).items():
        if k[0] != '_': XL += [(y, set(T)) for y in x['sim'] if any(set(g['lines']) & (set(T) - {'408'}) for g in y['legs'])]
IN = lambda m: 720 <= m < 1200
R = [(L, [lib.AL(lib.nm(z)) for z in t['stops']], t['times']) for L, tr in T.items() for t in tr]
runs = []
for y, own in [(y, None) for x in S.values() for y in x['sim']] + XL:
    if True:
        prev = None
        for g in y['legs']:
            q, rt, st = g.get('real') or [], g['rt'], g['stops']
            if g['untimed']: q = [(m + prev[1]) % y['every'] for m in prev[0]]
            o = []
            for i, z in enumerate(st):
                d = [tm[s.index(z, s.index(st[0]))] - tm[s.index(st[0])] for l, s, tm in R if l in g['lines'] and st[0] in s and z in s[s.index(st[0]):]]
                o.append(round(statistics.median(d)) if d else round(rt * i / max(1, len(st) - 1)))
            if own is None or set(g['lines']) & (own - {'408'}): runs.append((y['name'], y['every'], st, o, q))
            prev = (q, rt)
pairs = collections.OrderedDict()
for L, s, tm in sorted(R, key=lambda x: x[2][0]):
    for a, b, m in zip(s, s[1:], tm):
        if IN(m) and a != b: pairs[a, b] = 1
def real(a, b): return sorted((tm[s.index(a)], L) for L, s, tm in R if a in s and b in s[s.index(a) + 1:] and IN(tm[s.index(a)]))
def typed(a, b): return sorted((d, n) for n, P, st, o, q in runs if a in st and b in st[st.index(a) + 1:] for m in q for d in range((m + o[st.index(a)]) % P, 1440, P) if IN(d))
hm = lambda m: f'{m // 60}:{m % 60:02d}'; out = []
for a, b in pairs:
    r, t = real(a, b), typed(a, b)
    if len(r) - len(t) >= GAP: out.append((a, b, r, t))
grp = []
for a, b, r, t in out:
    k = (tuple((L) for _, L in r), len(t))
    if grp and grp[-1][0] == k and grp[-1][1][-1] == a: grp[-1][1].append(b)
    else: grp.append([k, [a, b], r, t])
for k, st, r, t in sorted(grp, key=lambda g: len(g[3]) - len(g[2])):
    print(f"{st[0]} -> {st[-1]} ({len(st)} stops): real {len(r)} ({' '.join(f'{hm(m)}/{L[-3:]}' for m, L in r)}), typed {len(t)} ({', '.join(f'{n} {v}' for n, v in collections.Counter(n for _, n in t).items())})")
print(len(grp), 'stretches with fewer typed than real buses one way')

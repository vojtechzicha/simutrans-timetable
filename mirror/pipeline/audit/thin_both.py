"""Lines truly thinner than reality:  python3 -X utf8 audit/thin_both.py <sheet> [min gap, default 2]
A line is thin when, on some stretch, the typed departures 12:00-20:00 each way are fewer than the real ones BOTH ways (the smaller real direction): one-way peak
extras (buses going home, rules/bus-sheets.md) are not counted. Per public line the stretch with the largest gap, real a / b, typed a / b, its Simutrans lines."""
import json, os, sys, collections
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sid = sys.argv[1]; GAP = int(sys.argv[2]) if len(sys.argv) > 2 else 2; ROOT = os.path.join(PIPE, sid)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in json.load(open(os.path.join(ROOT, 'data', 'derived', 'schedule.json'), encoding='utf-8')).items() if k[0] != '_'}; T = lib.load('trips.json')
base = lambda s: __import__('re').sub(r' \d\.\d$', '', s)
legs = collections.defaultdict(list); names = collections.defaultdict(list)
for x in S.values():
    for y in x['sim']:
        prev = None
        for g in y['legs']:
            st = [base(z) for z in g.get('stops') or []]; real = g.get('real') or []
            if g.get('untimed'):
                if prev is None or len(st) <= 2: prev = None; continue
                real = [(m + prev[1]) % y['every'] for m in prev[0]]
            for L in g['lines']:
                legs[L].append((y['every'], st, g.get('rt') or 0, real))
                if y['name'] not in [n for n, *_ in names[L]]: names[L].append((y['name'], y['every'], y['need']))
            prev = (real, g.get('rt') or 0)
for L in sorted(legs):
    st_t = [([base(lib.AL(lib.nm(z))) for z in t['stops']], t['times']) for t in T.get(L, [])]
    # neighbours by main stops: read each trip at its stops, count once per ordered pair of stops at most 1 apart on some trip
    pairs = collections.Counter()
    for st, tm in st_t:
        for a, b, m in zip(st, st[1:], tm):
            if a != b and 720 <= m < 1200: pairs[a, b] += 1
    def real_over(a, b): return sum(1 for st, tm in st_t if a in st and b in st[st.index(a) + 1:] and 720 <= tm[st.index(a)] < 1200)
    def typed_over(a, b):
        c = 0
        for P, st, rt, real in legs[L]:
            if a in st and b in st[st.index(a) + 1:]:
                o = round(rt * st.index(a) / max(1, len(st) - 1)); c += sum(1 for q in real for d in range((q + o) % P, 1440, P) if 720 <= d < 1200)
        return c
    best = None
    for a, b in pairs:
        if a > b or (b, a) not in pairs and not any(b in st and a in st[st.index(b) + 1:] for st, _ in st_t): continue
        ra, rb = real_over(a, b), real_over(b, a); ta, tb = typed_over(a, b), typed_over(b, a); gap = min(ra, rb) - max(ta, tb)
        if best is None or gap > best[0]: best = (gap, a, b, ra, rb, ta, tb)
    if best and best[0] >= GAP: print(f'{L:7} gap {best[0]:2} | {best[1]} ⇄ {best[2]}: real {best[3]} / {best[4]}, typed {best[5]} / {best[6]} | ' + '; '.join(f'{n} e{e} {b}b' for n, e, b in names[L]))

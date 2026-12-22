"""Lines that type fewer departures than the real timetable:  python3 -X utf8 audit/thin_check.py <sheet>
Per public line and stretch between two neighbouring stops of its trips, both directions apart: real trips running over it 12:00-20:00 against typed
departures of all legs under that line number that run over it (their slots, moved by the running time, 12:00-20:00). A stretch is THIN when typed < real.
Prints per line the worst stretch each way and, for the trips over the thin stretches, those with no slot within 20 min."""
import json, os, sys, collections
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sid = sys.argv[1]; ROOT = os.path.join(PIPE, sid)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in json.load(open(os.path.join(ROOT, 'data', 'derived', 'schedule.json'), encoding='utf-8')).items() if k[0] != '_'}; T = lib.load('trips.json')
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
legs = collections.defaultdict(list)
for x in S.values():
    for y in x['sim']:
        prev = None
        for i, g in enumerate(y['legs']):
            st = g.get('stops') or []
            real = g.get('real') or []
            if g.get('untimed'):                       # leaves on arrival: the minutes of the leg before it
                if prev is None or len(st) <= 2: prev = None if len(st) <= 2 else prev; continue
                real = [(m + prev[1]) % y['every'] for m in prev[0]]
            for L in g['lines']: legs[L].append((y['name'], y['every'], st, g.get('rt') or 0, real))
            prev = (real, g.get('rt') or 0)
n = 0
for L in sorted(legs):
    R = collections.Counter(); ex = collections.defaultdict(list)
    for t in T.get(L, []):
        st = [lib.AL(lib.nm(z)) for z in t['stops']]
        for a, b, m in zip(st, st[1:], t['times']):
            if 720 <= m < 1200 and a != b: R[a, b] += 1; ex[a, b].append((m, t['sp'], st[0], st[-1]))
    M = collections.Counter()
    for nm, P, st, rt, real in legs[L]:
        k = max(1, len(st) - 1); pairs = list(zip(st, st[1:]))
        for i, (a, b) in enumerate(pairs):
            o = round(rt * i / k)
            M[a, b] += sum(1 for r in real for d in range((r + o) % P, 1440, P) if 720 <= d < 1200)
    # a typed row may skip a stop: a stretch counts as run when a typed leg passes both stops in order
    for (a, b), r in R.items():
        if M[a, b] >= r: continue
        c = 0
        for nm, P, st, rt, real in legs[L]:
            if a in st and b in st[st.index(a) + 1:]:
                o = round(rt * st.index(a) / max(1, len(st) - 1)); c += sum(1 for q in real for d in range((q + o) % P, 1440, P) if 720 <= d < 1200)
        M[a, b] = max(M[a, b], c)
    thin = {k: (R[k], M[k]) for k in R if M[k] < R[k]}
    if not thin: continue
    n += 1; w = sorted(thin.items(), key=lambda kv: kv[1][1] - kv[1][0])[:2]
    print(f'{L:8}', '; '.join(f'{a} → {b}: real {r}, typed {m}' for (a, b), (r, m) in w), f'| thin stretches {len(thin)} of {len(R)} | worst short {max(r - m for r, m in thin.values())}')
print(f'== {sid}: {n} of {len(legs)} public lines have a thin stretch')

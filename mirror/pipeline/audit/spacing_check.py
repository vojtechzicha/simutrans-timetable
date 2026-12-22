"""Spacing on shared roads:  python3 -X utf8 audit/spacing_check.py <all sheets of the kraj> [--min 4]
Two interval lines (every 120 or less) that share at least 4 stops in a row of running order and leave together (within 2 minutes) N times or more 12:00-20:00, while the
real buses of that road are spread out. Uses the real running time to each stop (median of the real trips), not an even spread, and reads all the sheets together.
For each road: the mean wait of a passenger who comes at any minute, real and typed (moving a bus by 3 minutes would mend the count, not the wait).
For each pair it tries to shift either line as a whole (all its rows by the same minutes: turns and buses stay) and prints the best shift that shortens the wait by a minute or more,
makes no other shared road worse by a minute, and moves the line's own real departures (fit = mean distance to the nearest slot) by at most 2.5 minutes. The largest loss comes first.
A shift can break a connection to a train or a timed meeting: a line that keeps its real minutes (fit under about 5) usually stays, the already bent one moves."""
import json, os, sys, re, collections, importlib, statistics
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = sys.argv[1:]; MIN = 4
if '--min' in A: i = A.index('--min'); MIN = int(A[i + 1]); del A[i:i + 2]
ALL = '--all' in A; A = [x for x in A if x != '--all']; sys.argv = sys.argv[:1]; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = os.path.join(PIPE, A[0])
import lib
base = lambda s: re.sub(r' \d\.\d$', '', s); IN = lambda m: 720 <= m < 1200; hm = lambda m: f'{int(m) // 60}:{int(m) % 60:02d}'
real = []; runs = []; seen = set()
for sid in A:
    os.environ['ODIS_BASE'] = os.path.join(PIPE, sid); importlib.reload(lib); D = os.path.join(PIPE, sid, 'data', 'derived')
    S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); T = json.load(open(os.path.join(D, 'trips.json'), encoding='utf-8')); by = collections.defaultdict(list)
    for L, tr in T.items():
        for t in tr:
            st = [base(lib.AL(lib.nm(z))) for z in t['stops']]; by[L].append((st, t['times']))
            if (t['lic'], t['sp']) not in seen: seen.add((t['lic'], t['sp'])); real.append((L, st, t['times']))
    def offs(ls, st, rt):          # minutes from the first stop: the real trips that run both stops, else the even spread
        o = {}
        for i, z in enumerate(st):
            if z in o: continue
            d = [tm[s.index(z, s.index(st[0]))] - tm[s.index(st[0])] for l in ls for s, tm in by.get(l, []) if st[0] in s and z in s[s.index(st[0]):]]
            o[z] = round(statistics.median(d)) if d else round(rt * i / max(1, len(st) - 1))
        return o
    for L, x in S.items():
        if L[0] == '_': continue
        for y in x['sim']:
            prev = None
            for g in y['legs']:
                st = [base(z) for z in g.get('stops') or []]; q = g.get('real') or []; rt = g.get('rt') or 0
                if g.get('untimed') or not q:
                    if prev is None: continue
                    q = [(m + prev[1]) % y['every'] for m in prev[0]]
                prev = (q, rt); runs.append(dict(sid=sid, n=y['name'], P=y['every'], st=st, o=offs(g['lines'], st, rt), q=q, ls=g['lines']))
def dep(r, a, sh=0): return [m for q in r['q'] for m in range((q + sh + r['o'][a]) % r['P'], 1440, r['P']) if IN(m)]
def shared(r, s):
    for k, a in enumerate(r['st']):
        if a in s['st']:
            nx = s['st'][s['st'].index(a) + 1:]; sh = [z for z in r['st'][k + 1:] if z in nx]
            return (a, sh) if len(sh) >= 3 else None
def dbl(r, s, a, sh=0): d = dep(s, a); return [m for m in dep(r, a, sh) if any(abs(m - n) <= 2 for n in d)]
def rl(a, b): return sorted(tm[st.index(a)] for _, st, tm in real if a in st and b in st[st.index(a) + 1:] and IN(tm[st.index(a)]))
def one(a):
    o = []
    for m in sorted(a):
        if not o or m - o[-1] > 2: o.append(m)
    return o
key = lambda r: (r['sid'], r['n']); L = collections.defaultdict(list)
for r in runs: L[key(r)].append(r)
pairs = collections.defaultdict(list)
for i, r in enumerate(runs):
    for s in runs[i + 1:]:
        if key(r) == key(s) or max(r['P'], s['P']) > 120: continue
        z = shared(r, s)
        if not z: continue
        a, sh = z; d = dbl(r, s, a); R = rl(a, sh[2])
        d = [m for m in d if sum(1 for q in R if abs(q - m) <= 3) < 2]          # really one bus or none
        if len(d) >= MIN: pairs[key(r), key(s)].append((a, sh[-1], d, rl(a, sh[-1])))   # both counted over the whole shared road
def fit(k, sh=0):
    v = []
    for r in L[k]:
        a, b = r['st'][0], r['st'][-1]; ls = set(r['ls'])
        for l, st, tm in real:
            if l in ls and a in st and st[-1] != a and IN(tm[st.index(a)]) and (b in st[st.index(a) + 1:] or len(set(st[st.index(a):]) & set(r['st'])) > 3):
                m = tm[st.index(a)]; v.append(min(min((m - q - sh) % r['P'], (q + sh - m) % r['P']) for q in r['q']))
    return statistics.mean(v) if v else 0
def wait(ms):                    # mean wait of a passenger who comes at any minute 12:00-20:00
    a = one(ms)
    if not a: return 480.0
    g = [a[0] - 720] + [y - x for x, y in zip(a, a[1:])] + [1200 - a[-1]]; return sum(x * x for x in g) / 960
def road(a, b, k=None, sh=0): return [m for r in runs if a in r['st'] and b in r['st'][r['st'].index(a) + 1:] for m in dep(r, a, sh if key(r) == k else 0)]
roads = {(a, b): wait(R) for v in pairs.values() for a, b, d, R in v}
def allroads(k):                 # every road the line shares with another interval line, both of its ways
    o = set()
    for r in L[k]:
        for s in runs:
            if key(s) != k and s['P'] <= 120:
                z = shared(r, s)
                if z: o.add((z[0], z[1][-1]))
    return o
rep = []; quiet = 0
for (k, j), v in pairs.items():
    out = []; gain = 0
    for a, b, d, R in v: wr, wt = wait(R), wait(road(a, b)); out.append((a, b, d, R, wr, wt)); gain = max(gain, wt - wr)
    best = []
    for x in (k, j):
        P = L[x][0]['P']; f0 = fit(x); ar = allroads(x); w0 = {z: wait(road(*z)) for z in ar}
        for sh in range(-P // 2 + 1, P // 2 + 1):
            if not sh: continue
            df = fit(x, sh) - f0
            if df > 2.5: continue
            here = sum(wait(road(a, b)) - wait(road(a, b, x, sh)) for a, b, *_ in out) / len(out); worse = max([wait(road(*z, x, sh)) - w0[z] for z in ar] or [0])
            if here >= 1 and worse < 1: best.append((here - max(0, df) - max(0, worse), x, sh, here, f0, df, worse))
    best.sort(key=lambda z: -z[0]); rep.append((gain, k, j, out, best))
for gain, k, j, out, best in sorted(rep, key=lambda z: -z[0]):
    if not ALL and gain < 1 and not (best and best[0][3] >= 3): quiet += 1; continue
    print(f'\n{k[0]}: {k[1]} (every {L[k][0]["P"]}) + {j[0]}: {j[1]} (every {L[j][0]["P"]})')
    for a, b, d, R, wr, wt in out: print(f'   {a} -> {b}: {len(d)} together; mean wait real {wr:.0f}, typed {wt:.0f} min; different departures real {len(one(R))}, typed {len(one(road(a, b)))}')
    got = set()
    for _, x, sh, here, f0, df, worse in best:
        if x in got and len(got) < 3 and sum(1 for g in got if g == x): continue
        got.add(x); print(f'      shift {x[1]} by {sh:+d}: wait here {-here:+.1f} min, its fit {f0:.1f} -> {f0 + df:.1f}, worst other road {worse:+.1f}')
    if not best: print('      no shift spreads it without spoiling the minutes or another road')
print(f'\n{len(pairs)} pairs leave together {MIN} times or more; {quiet} of them left out: the wait is no longer than really, and no shift shortens it by 3 minutes (--all shows them)')

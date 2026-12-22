"""The sheet's own check of the design against every real trip (Tue 15 Dec 2026, 12:00-20:00):  python3 -X utf8 scripts/06_check.py [--trips] [--all]
The kraj audits compare with the draft or count both ways together; this one starts from the timetable.
1. TURNS    every Simutrans line followed round its slots: need as in schedule.json, no turn under 2 minutes unless the row says so (lay).
2. TRIPS    every real trip: the nearest typed slot of its own line in its direction, at the first stop both have; and the part of its road no typed row of its line covers.
            FAR = more than half an interval cannot happen, so: more than 20 minutes from a slot, or part of the road not covered. --trips prints them all.
3. VILLAGES per pair of neighbouring villages and direction, all lines of the sheet together: real and typed trips. THIN = fewer typed than real.
4. ONE WAY  villages with real trips both ways but typed ones only one way."""
import collections, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); A = sys.argv[1:]; sys.argv = sys.argv[:1]
os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json'); IN = lambda m: 720 <= m < 1200
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60); vil = lambda s: s.split(',')[0]
TR = {L: [(t['lic'], t['sp'], [lib.AL(lib.nm(x)) for x in t['stops']], t['times']) for t in tr] for L, tr in T.items()}
def offs(ls, st, rt):
    """minutes from the first stop: the real trip with this very road, else the real trips stop by stop, else the even spread"""
    for l in ls:
        for _, _, s, tm in TR.get(l, []):
            for i in range(len(s) - len(st) + 1):
                if s[i:i + len(st)] == st: k = rt / max(1, tm[i + len(st) - 1] - tm[i]); return [round((tm[i + j] - tm[i]) * k) for j in range(len(st))]
    o = [0]
    for a, b in zip(st, st[1:]):
        d = [tm[s.index(a) + 1] - tm[s.index(a)] for l in ls for _, _, s, tm in TR.get(l, []) if a in s[:-1] and s[s.index(a) + 1] == b]
        o.append(o[-1] + (sorted(d)[len(d) // 2] if d else 2))
    k = rt / max(1, o[-1]); return [round(x * k) for x in o]
runs = []
for L, x in S.items():
    for y in x['sim']:
        prev = None
        for i, g in enumerate(y['legs']):
            q = g.get('real') or []; P = y['every']
            if g['untimed']:
                pr = y['legs'][i - 1]; q = [(m + pr['rt']) % P for m in (prev or [])]
            prev = q
            if len(g['stops']) == 2 and 'empty' in g.get('note', ''): continue
            runs.append(dict(L=L, n=y['name'], P=P, st=g['stops'], o=offs(g['lines'], g['stops'], g['rt']), q=q, ls=g['lines'], rt=g['rt']))
# 1
bad = 0
for L, x in S.items():
    for y in x['sim']:
        for i, g in enumerate(y['legs']):
            if g['untimed']: continue
            pv = y['legs'][i - 1]; q = pv['real']
            if pv['untimed']: p2 = y['legs'][i - 2]; q = [(m + p2['rt']) % y['every'] for m in p2['real']]
            for m in q:
                a = m + pv['rt']; w = min((r - a) % y['every'] for r in g['real'])
                if w < 2: bad += 1; print(f"TURN {y['name']}: {pv['fr']} {hm(m)} comes {hm(a)}, {g['fr']} leaves {w} min later")
print(f'1. {bad} turns under 2 minutes; buses', sum(y['need'] for x in S.values() for y in x['sim']))
# 2
far = []; n = ex = w10 = 0
for L, tr in TR.items():
    for lic, sp, s, tm in tr:
        if not IN(tm[0]): continue
        n += 1; best = None; cov = set()
        for r in runs:
            if L not in r['ls']: continue
            com = [z for z in s if z in r['st']]
            if len(com) < 2: continue
            a = com[0]; b = com[-1]; i, j = r['st'].index(a), len(r['st']) - 1 - r['st'][::-1].index(b)
            if i >= j: continue
            k = s.index(a); z0 = s[k + 1] if k + 1 < len(s) else None
            cov |= {z for z in com if r['st'].index(a) <= r['st'].index(z)}
            for m in r['q']:
                d = (tm[k] - m - r['o'][i] + r['P'] // 2) % r['P'] - r['P'] // 2
                key = (abs(d) + (0 if len(com) >= .6 * len(s) else 30), abs(d), len(s) - len(com))
                if best is None or key < best[0]: best = (key, d, r['n'], a, b)
        miss = [z for z in s if z not in cov]
        if best is None: far.append((L, sp, s, tm, 'NO ROW', miss, None)); continue
        d = abs(best[1]); ex += d == 0; w10 += d <= 10
        if d > 20 or (miss and len(miss) > .25 * len(s)) or '--all' in A: far.append((L, sp, s, tm, f'{best[1]:+d} min from a slot of {best[2]} at {best[3]}', miss, best))
print(f'2. {n} real trips 12:00-20:00: {ex} on a slot to the minute, {w10} within 10 minutes; {len(far)} more than 20 minutes from a slot or with a road no row of the line runs')
if '--trips' in A or '--all' in A:
    for L, sp, s, tm, w, miss, _ in far: print(f'   {L}/{sp} {s[0]} {hm(tm[0])} -> {s[-1]} {hm(tm[-1])}: {w}' + (f" | not on a row: {', '.join(miss[:6])}{' …' if len(miss) > 6 else ''}" if miss else ''))
# 3
rc, tc = collections.Counter(), collections.Counter(); rl, tl = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
def pairs(st, tm):
    v = []
    for s_, m in zip(st, tm):
        if not v or v[-1][0] != vil(s_): v.append([vil(s_), m, m])
        v[-1][2] = m
    return {(a[0], b[0]): a[2] for a, b in reversed(list(zip(v, v[1:])))}
for L, tr in TR.items():
    for lic, sp, s, tm in tr:
        for k, m in pairs(s, tm).items():
            if IN(m): rc[k] += 1; rl[k][L] += 1
for r in runs:
    for m0 in r['q']:
        for k, o in pairs(r['st'], r['o']).items():
            for m in range((m0 + o) % r['P'], 1440, r['P']):
                if IN(m): tc[k] += 1; tl[k][r['n']] += 1
thin = sorted((tc[k] - v, k) for k, v in rc.items() if tc[k] < v)
print(f'3. {len(thin)} of {len(rc)} village pairs thinner than reality, by 2 or more:')
for d, k in thin:
    if d <= -2 or '--all' in A: print(f'   {k[0]} -> {k[1]}: real {rc[k]} {dict(rl[k])}, typed {tc[k]} {dict(tl[k])}')
vr = collections.defaultdict(lambda: [0, 0]); 
calls_r, calls_t = collections.Counter(), collections.Counter()
for L, tr in TR.items():
    for lic, sp, s, tm in tr:
        seen = set()
        for z, m in zip(s, tm):
            if vil(z) not in seen and IN(m): seen.add(vil(z)); calls_r[vil(z)] += 1
for r in runs:
    for m0 in r['q']:
        seen = {}
        for z, o in zip(r['st'], r['o']): seen.setdefault(vil(z), o)
        for v, o in seen.items(): calls_t[v] += sum(1 for m in range((m0 + o) % r['P'], 1440, r['P']) if IN(m))
print('4. villages with fewer typed calls than real ones:', ', '.join(f'{v} {calls_t[v]}/{c_}' for v, c_ in sorted(calls_r.items()) if calls_t[v] < c_) or 'none')
one = [k for k in rc if rc[(k[1], k[0])] and tc[k] and not tc[(k[1], k[0])]]
print('   one way only:', ', '.join(f'{b} -> {a} (real {rc[(b, a)]}, typed 0)' for a, b in one) or 'none')

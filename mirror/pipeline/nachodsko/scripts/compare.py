"""The typed departures of every public line against its real trips of 12:00-20:00:  python3 -X utf8 scripts/compare.py  -> data/derived/compare.json
real[L]   the real trips: number, first and last stop, minute, the nearest slot of the rows on the same road (line, minutes off; minus = the slot leaves earlier)
empty[L]  the slots of 12:00-20:00 with no real trip within 20 minutes (at the row's first stop)
exact[L]  the buses the real trips themselves would need typed every 480 (at least 2 minutes to turn; trips linked to the next one of the line at the same stop, or after an empty run)
uneven[L]  true where more real trips start at a stop than end there
Local copy of prerovsko/scripts/compare.py: a line's rows are looked up in every Simutrans line that runs its number, untimed run-ons included, and 313 + 330 is read from the page Rychnovsko.
Read by authoring/write_method_check.py."""
import json, os, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json')
FOLD = {}
X = json.load(open(os.path.join(PIPE, 'rychnovsko', 'data', 'derived', 'schedule.json'), encoding='utf-8'))
R = {L: [dict(sp=t['sp'], lic=t['lic'], st=[lib.AL(lib.nm(z)) for z in t['stops']], tm=t['times']) for t in tr] for L, tr in T.items()}
def last(s, z): return len(s) - 1 - s[::-1].index(z)
def legs(L):
    out = []
    for own, SS in ((True, S), (False, X)):
        for M, x in SS.items():
            if M[0] == '_': continue
            for y in x['sim']:
                prev = None
                for g in y['legs']:
                    qs = g.get('real') or []
                    if g['untimed']: qs = [(m + prev[1]) % y['every'] for m in prev[0]] if prev else []
                    prev = (qs, g['rt'])
                    if L not in g['lines'] or (not own and L != '330'): continue
                    st = g['stops']; o = {}
                    for i, z in enumerate(st):
                        d = [t['tm'][t['st'].index(z, t['st'].index(st[0]))] - t['tm'][t['st'].index(st[0])] for l in g['lines'] for t in R.get(l, []) if st[0] in t['st'] and z in t['st'][t['st'].index(st[0]):]]
                        o.setdefault(z, round(statistics.median(d)) if d else round(g['rt'] * i / max(1, len(st) - 1)))
                    out.append(dict(name=y['name'], P=y['every'], st=st, o=o, q=qs, own=own))
    return out
def near(t, G):
    """the nearest slot of the rows that run the trip's road: at least 60 % of its stops, in its order; only where there is none, of a row that shares a part of it"""
    def on(g):
        i, n = 0, 0
        for z in t['st']:
            if z in g['st'][i:]: i += g['st'][i:].index(z) + 1; n += 1
        return n / len(t['st'])
    most = [g for g in G if on(g) >= .6]; b = None
    for g in most or G:
        com = [z for z in t['st'] if z in g['o']]
        if len(com) < 2 or g['st'].index(com[0]) >= last(g['st'], com[-1]): continue
        t0 = t['tm'][t['st'].index(com[0])] - g['o'][com[0]]
        for m in g['q']:
            d = (t0 - m + g['P'] // 2) % g['P'] - g['P'] // 2
            if b is None or (abs(d), t['st'][-1] not in g['st']) < (abs(b[0]), b[2]): b = (d, g['name'], t['st'][-1] not in g['st'])
    return b
def assign(C):                                           # minimum-cost assignment (Hungarian, small)
    n = len(C); u = [0] * (n + 1); v = [0] * (n + 1); p = [0] * (n + 1); w = [0] * (n + 1)
    for i in range(1, n + 1):
        p[0] = i; j0 = 0; mv = [10 ** 9] * (n + 1); used = [False] * (n + 1)
        while True:
            used[j0] = True; i0 = p[j0]; d = 10 ** 9; j1 = 0
            for j in range(1, n + 1):
                if not used[j]:
                    c = C[i0 - 1][j - 1] - u[i0] - v[j]
                    if c < mv[j]: mv[j] = c; w[j] = j0
                    if mv[j] < d: d = mv[j]; j1 = j
            for j in range(n + 1):
                if used[j]: u[p[j]] += d; v[j] -= d
                else: mv[j] -= d
            j0 = j1
            if p[j0] == 0: break
        while j0: j1 = w[j0]; p[j0] = p[j1]; j0 = j1
    return sum(C[p[j] - 1][j - 1] for j in range(1, n + 1))
def dead(L, a, b):
    if a == b: return 0
    d = [t['tm'][last(t['st'], b)] - t['tm'][t['st'].index(a)] for t in R[L] if a in t['st'] and b in t['st'] and t['st'].index(a) < last(t['st'], b)] + \
        [t['tm'][last(t['st'], a)] - t['tm'][t['st'].index(b)] for t in R[L] if a in t['st'] and b in t['st'] and t['st'].index(b) < last(t['st'], a)]
    return min(d) if d else 60
real, empty, exact, uneven = {}, {}, {}, {}
for L in R:
    G = legs(L); day = sorted((t for t in R[L] if 720 <= t['tm'][0] < 1200), key=lambda t: t['tm'][0]); real[L] = []
    for t in day:
        b = near(t, G); real[L].append(dict(sp=t['sp'], lic=t['lic'], fr=t['st'][0], to=t['st'][-1], dep=t['tm'][0], arr=t['tm'][-1], n=b and b[1], off=b and -b[0], short=b and b[2]))
    empty[L] = []
    for g in G:
        if not g['own']: continue
        ts = []
        for M in [L] + [k for k, v in FOLD.items() if L in v]:
            for t in R[M]:
                com = [z for z in t['st'] if z in g['o']]
                if len(com) >= 2 and g['st'].index(com[0]) < last(g['st'], com[-1]): ts.append(t['tm'][t['st'].index(com[0])] - g['o'][com[0]])
        e = [d for m in g['q'] for d in range(m % g['P'], 1440, g['P']) if 720 <= d < 1200 and not any(abs(d - x) <= 20 for x in ts)]
        if e: empty[L].append([g['name'], g['st'][0], sorted(e)])
    if day:
        # link cost: the empty run to the next trip's first stop, at least 2 minutes to turn, then the wait
        C = [[(q['tm'][0] - t['tm'][-1] - dead(L, t['st'][-1], q['st'][0]) - 2) % 480 + dead(L, t['st'][-1], q['st'][0]) + 2 for q in day] for t in day]
        exact[L] = (sum(t['tm'][-1] - t['tm'][0] for t in day) + assign(C)) // 480
    else: exact[L] = 0
    ends = {}
    for t in day: ends[t['st'][0]] = ends.get(t['st'][0], 0) + 1; ends[t['st'][-1]] = ends.get(t['st'][-1], 0) - 1
    uneven[L] = any(ends.values())                       # somewhere more trips start than end: typed exactly, the line needs empty runs
json.dump(dict(real=real, empty=empty, exact=exact, uneven=uneven), open(os.path.join(ROOT, 'data', 'derived', 'compare.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
if __name__ == '__main__':
    hm = lambda m: f'{m // 60}:{m % 60:02d}'
    for L in R:
        B = sum(y['need'] for y in S.get(L, {}).get('sim', []))
        print(L, 'buses', B, '| real trips alone', exact[L], '| real', len(real[L]), '| over 10 min:', ' '.join(f"{hm(t['dep'])}({t['fr'].split(', ')[0][:6]}{t['off'] if t['off'] is not None else '?'})" for t in real[L] if t['off'] is None or abs(t['off']) > 10), '| empty:', ' '.join(f"{n}/{f.split(', ')[0][:6]}:" + ','.join(hm(x) for x in e) for n, f, e in empty[L]))

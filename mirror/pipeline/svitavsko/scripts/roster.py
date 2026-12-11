"""The buses of every Simutrans line -> data/derived/roster.json.

1. A bus recorded on the line (seznam-autobusu.cz, read in the owner's Chrome on 11 Dec 2026) and still in service. One bus, one line: the
   strongest record wins (times seen, weighted by how recent), as an assignment over all lines at once.
2. No record left: a bus the line's own operator has at the garage nearest to it, by the owner's rule of 11 Dec 2026: the longest
   buses to the busiest lines."""
import collections, json, os, re
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(H, 'data', 'derived'); R = os.path.join(H, 'data', 'raw', 'register', '2026-12-11')
S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); C = json.load(open(os.path.join(D, 'line_class.json'), encoding='utf-8'))
BUSY = {x['sim']: x for x in json.load(open(os.path.join(D, 'busy.json'), encoding='utf-8'))}; SC = json.load(open(os.path.join(H, 'scope.json'), encoding='utf-8'))
F = {}
for l in open(os.path.join(R, 'fleet.txt'), encoding='utf-8'):
    if l.strip() and not l.startswith('#'):
        p, ty, op, g, paint = l.rstrip('\n').split('|'); F[p] = dict(num=p, type=ty, operator=op, garage=g, paint=paint)
LEN = [('CN 12,3', 12.3), ('CN 12', 12.0), ('LE LINE 12M', 12.0), ('Crossway LE 12M', 12.0), ('Intercity LE 12', 12.0), ('LE LINE 13M', 13.0), ('12,8M', 12.8), ('10,8M', 10.8), ('10,5', 10.5), ('NOVO Citi', 8.0), ('Daily', 7.5), ('First FCLEI', 8.0), ('Master', 6.2)]
for v in F.values(): v['len'] = next((x for k, x in LEN if k in v['type']), None)
REC = {}
for l in open(os.path.join(R, 'records_cr.txt'), encoding='utf-8'):
    if l.startswith('#') or ':' not in l: continue
    lic, rest = l.strip().split(':')
    for x in filter(None, rest.split(',')):
        m = re.match(r'(\w{3})(\w+?)x(\d+)@(\d{4})', x); p = f'{m.group(1)} {m.group(2)}'
        REC.setdefault(lic, {})[p] = (int(m.group(3)), int(m.group(4)))
LIC = {}
for x in SC['lines']:
    for l in x['lic']: LIC[l] = x
OPN = lambda o: 'ZDAR' if o.startswith('ZDAR') else 'Zlatovánek' if 'Zlatov' in o else 'RETROBUS' if 'RETRO' in o else 'BusLine Pardubicko'
# the public lines a Simutrans line runs: its own licence + those of its legs (850 + 851)
key2lic = {L: C[L]['lics'] for L in C}
sims = []
for L, x in S.items():
    if L == '_coverage': continue
    for s in x['sim']:
        ls = sorted({l for g in s['legs'] for l in g['lines']} | {L}); lics = sorted({k for l in ls for k in key2lic.get(l, [])})
        if L == '685001': lics = ['685001', '685002', '685003']
        op = OPN(LIC[key2lic[L][0]]['operator']); b = BUSY.get(s['name'], {})
        sims.append(dict(card=L, name=s['name'], need=s['need'], lics=lics, op=op, busy=b.get('model', 0), minutes=b.get('minutes', 0)))
w = lambda n, d: n * (1.0 if d < 2501 else 2.0 if d < 2507 else 4.0 if d < 2601 else 6.0)
# ---- 1. recorded buses: the strongest (bus, public line) pairs first, then spread over that line's Simutrans lines
# as many recorded buses as possible, and of those assignments the one with the strongest records (Hungarian method)
def wt(sim, p): return max((w(*REC[l][p]) for l in sim['lics'] if p in REC.get(l, {})), default=0)
out = {s['name']: [] for s in sims}; used = {}
slots = [s for s in sims for _ in range(s['need'])]; buses = sorted({p for v in REC.values() for p in v if p in F}) ; n = len(slots); m = len(buses) + n
INF = float('inf')
cost = [[-(1000 + wt(s, p)) if wt(s, p) else 0 for p in buses] + [0] * n for s in slots]      # the last n columns: no recorded bus
u, v_, pm, way = [0] * (n + 1), [0] * (m + 1), [0] * (m + 1), [0] * (m + 1)
for i in range(1, n + 1):
    pm[0] = i; j0 = 0; mn = [INF] * (m + 1); dn = [False] * (m + 1)
    while True:
        dn[j0] = True; i0 = pm[j0]; delta = INF; j1 = 0
        for j in range(1, m + 1):
            if not dn[j]:
                cur = cost[i0 - 1][j - 1] - u[i0] - v_[j]
                if cur < mn[j]: mn[j] = cur; way[j] = j0
                if mn[j] < delta: delta = mn[j]; j1 = j
        for j in range(m + 1):
            if dn[j]: u[pm[j]] += delta; v_[j] -= delta
            else: mn[j] -= delta
        j0 = j1
        if pm[j0] == 0: break
    while j0:
        j1 = way[j0]; pm[j0] = pm[j1]; j0 = j1
for j in range(1, len(buses) + 1):
    if pm[j] and cost[pm[j] - 1][j - 1]: used[buses[j - 1]] = slots[pm[j] - 1]['name']
# each public line's recorded buses: the longest on its busiest Simutrans line
assign = collections.defaultdict(list)
for p, n in used.items(): assign[n].append(p)
same = collections.defaultdict(list)
for s in sims: same[tuple(s['lics'])].append(s)
for ss in same.values():
    if len(ss) < 2: continue
    pool = sorted((p for s in ss for p in assign[s['name']]), key=lambda p: (-(F[p]['len'] or 0), p))
    k = {s['name']: len(assign[s['name']]) for s in ss}
    for s in sorted(ss, key=lambda s: (-s['busy'], -s['minutes'])):
        assign[s['name']] = [pool.pop(0) for _ in range(k[s['name']])]
        for p in assign[s['name']]: used[p] = s['name']
for s in sims:
    for p in assign[s['name']]:
        n, d = max((REC[l][p] for l in s['lics'] if p in REC.get(l, {})), key=lambda x: x[1]); l = next(l for l in s['lics'] if REC.get(l, {}).get(p) == (n, d))
        out[s['name']].append(dict(F[p], src='seen', why=f"recorded on {"the coach line" if l == "721852" else l[-3:]} {n} time{'s' if n > 1 else ''}, last in {d % 100}/20{d // 100}"))
# ---- 2. the rest: longest to the busiest
GAR = {'Svitavy': ['Jevíčko', 'Litomyšl', 'Lanškroun'], 'JEV': ['Jevíčko', 'Lanškroun'], 'LIT': ['Litomyšl', 'Ústí nad Orlicí'], 'POL': ['Polička'], 'LAN': ['Lanškroun', 'Jevíčko']}
def area(L):
    return 'POL' if S[L] and OPN(LIC[key2lic[L][0]]['operator']) in ('ZDAR', 'Zlatovánek') else 'LAN' if L == '910' else 'LIT' if L in ('801', '814', '816', '818', '819', '901', '921') else 'JEV' if L in ('800', '861', '862', '864', '865', '880', '881', '882', '883', '884') else 'Svitavy'
short = []
for s in sorted(sims, key=lambda s: (-s['busy'], -s['minutes'])):
    need = s['need'] - len(out[s['name']])
    for _ in range(need):
        pool = [v for p, v in F.items() if p not in used and v['garage'] in GAR[area(s['card'])] and v['operator'] == s['op'] and v['len'] and v['len'] > 7.6]
        if not pool: short.append(s['name']); break
        # the longest for the busy lines (2 or more departures an hour), the longest of the nearest garage for hourly lines, the shortest for thin ones
        g = {x: i for i, x in enumerate(GAR[area(s['card'])])}
        if s['busy'] >= 2: pool.sort(key=lambda v: (-v['len'], g[v['garage']], v['num']))
        elif s['busy'] >= 1: pool.sort(key=lambda v: (g[v['garage']], -v['len'], v['num']))
        else: pool.sort(key=lambda v: (v['len'], g[v['garage']], v['num']))
        v = pool[0]; used[v['num']] = s['name']
        out[s['name']].append(dict(v, src='designed', why=f"no record on the line: a free {v['len']:g} m bus of {v['operator']}, {v['garage']}, for a line with {s['busy']:g} departures an hour"))
json.dump(dict(lines=out, short=short), open(os.path.join(D, 'roster.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for s in sims:
    print(f"{s['name']:22s} need {s['need']} busy {s['busy']:g}: " + '; '.join(f"{v['num']} {v['type']} ({'seen' if v['src'] == 'seen' else 'designed'})" for v in out[s['name']]))
print('need', sum(s['need'] for s in sims), 'seen', sum(v['src'] == 'seen' for x in out.values() for v in x), 'designed', sum(v['src'] != 'seen' for x in out.values() for v in x), 'short', short)

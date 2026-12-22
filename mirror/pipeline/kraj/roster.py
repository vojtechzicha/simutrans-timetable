"""The buses of every Simutrans line of a new regional sheet -> <folder>/data/derived/roster.json   python3 kraj/roster.py <folder> <register dir>
(the general form of svitavsko/scripts/roster.py, 11 Dec 2026). --after <folders>: the sheets done before in the kraj; their buses are not used again. Register dir: records_cr.txt (licence: plate x times @ YYMM, from
seznam-autobusu, read in the owner's Chrome) and fleet.txt (plate|type|operator|garage|paint).
1. Recorded buses: as many lines as possible get buses recorded on them, and of those assignments the one with the strongest records
   (times seen, weighted by how recent), one bus one line. Among the Simutrans lines of one public line the longest go to the busiest.
2. The rest (owner, 11 Dec 2026: the longest buses on the busiest lines): a free bus of the line's operator, from the garage its
   recorded buses come from (else the operator's garage with most buses on this sheet), longest first for lines with 2 or more
   departures an hour, the shortest for lines with less than one."""
import collections, json, os, re, sys
H = os.path.abspath(sys.argv[1]); R = os.path.abspath(sys.argv[2]); TAKEN = set()   # --after <sheet folder> ...: buses those sheets use already
for f in sys.argv[sys.argv.index('--after') + 1:] if '--after' in sys.argv else []:
    TAKEN |= {b['num'] for v in json.load(open(os.path.join(os.path.abspath(f), 'data', 'derived', 'roster.json'), encoding='utf-8'))['lines'].values() for b in v}
D = os.path.join(H, 'data', 'derived')
ld = lambda n: json.load(open(os.path.join(D, n), encoding='utf-8'))
S = ld('schedule.json'); S.pop('_coverage', None); C = ld('line_class.json'); BUSY = {x['sim']: x for x in ld('busy.json')}
# config.json -> extra_bus_why {Simutrans line: text}: the wording of a designed extra bus where the plain one would mislead ({op}, {ty} filled in);
# Brno-venkov 302 U Luhu, 19 Dec 2026: the DPMB buses recorded on 302 are used (7537 on 302, 7539 on a Brno buses card), so the extra bus is ČSAD Tišnov's
XWHY = json.load(open(os.path.join(H, 'config.json'), encoding='utf-8')).get('extra_bus_why', {})
# config.json -> roster_pin {Simutrans line: [plates]}: the buses of lines built in the game stay where they are when the sheet is redesigned
# (Mladá Boleslav, 21 Dec 2026: splitting 20 + 70 + 72 swapped the buses of the built RA and RA Albert Radouč); kept out of the matching below
PIN = json.load(open(os.path.join(H, 'config.json'), encoding='utf-8')).get('roster_pin', {}); PINNED = {p for v in PIN.values() for p in v}
SC = json.load(open(os.path.join(H, 'scope.json'), encoding='utf-8'))
F = {}; ALL = {}
for l in open(os.path.join(R, 'fleet.txt'), encoding='utf-8'):
    if l.strip() and not l.startswith('#'):
        p, ty, op, g, paint = l.rstrip('\n').split('|'); ALL[p] = dict(num=p, type=ty, operator=op, garage=g, paint=paint)
        if p not in TAKEN: F[p] = dict(num=p, type=ty, operator=op, garage=g, paint=paint)
LEN = [('14,5M', 14.5), ('BN 8,5', 8.5), ('Travego 17', 13.9), ('Tourismo 17', 13.9), ('N 1218', 13.7), ('GT-HD', 12.9), ('S 419', 14.0), ('S 417', 13.3), ('S 416', 12.9), ('S 415', 12.2), ('Citaro', 12.1), ('Intouro', 12.1), ('T917', 13.1), ('Dekstra', 11.0), ('TEMSA MD9', 9.5),
       ('NB 12', 12.0), ('BN 12', 12.0), ('EBN 10,5', 10.5), ('Urbanway 12M', 12.0), ('First FC', 8.0), ('Feniksbus', 7.7), ('CN 12,3', 12.3), ('CN 12', 12.0), ('LE LINE 12M', 12.0), ('LE LINE 13M', 13.0), ('Crossway LE 12M', 12.0), ('Crossway LE 13M', 13.0),
       ('Crossway 12M', 12.0), ('Crossway 12,8M', 12.8), ('Crossway 13M', 13.0), ('Crossway 10,8M', 10.8), ('Intercity LE 12', 12.0), ('Intercity 13', 13.0),
       ('12,8M', 12.8), ('13M', 13.0), ('12M', 12.0), ('10,8M', 10.8), ('10,5', 10.5), ('NOVO Citi', 8.0), ('Daily', 7.5), ('First FCLEI', 8.0), ('Master', 6.2), ('18M', 18.0)]
# <register dir>/bus_len.json [[part of the type name, metres]]: lengths of types this list does not know (Jihomoravský kraj, 22 Dec 2026: Conecto, S 515 ...); a type with no length
# is never a designed bus. A register without the file is read as before.
if os.path.exists(os.path.join(R, 'bus_len.json')): LEN = [tuple(x) for x in json.load(open(os.path.join(R, 'bus_len.json'), encoding='utf-8'))] + LEN
for v in list(F.values()) + list(ALL.values()): v['len'] = next((x for k, x in LEN if k in v['type']), None)
REC = {}
for l in open(os.path.join(R, 'records_cr.txt'), encoding='utf-8'):
    if l.startswith('#') or ':' not in l: continue
    lic, rest = l.strip().split(':', 1)
    for x in filter(None, rest.split(',')):
        m = re.match(r'(\w+?)x(\d+)@(\d{4})', x)   # a plate (7 or 8 characters) is keyed '3BS 6247'; a fleet number (DPMB 7537) stays as it is
        if m: k = m.group(1); REC.setdefault(lic, {})[f'{k[:3]} {k[3:]}' if len(k) >= 7 else k] = (int(m.group(2)), int(m.group(3)))
LIC = {l: x for x in SC['lines'] for l in x['lic']}
def short_op(o): return re.sub(r'[^a-z]', '', re.sub(r',? (spol\. )?s\.? ?r\.? ?o\.?|,? a\.? ?s\.?$', '', o).lower())   # a key: 'CAR - TOUR spol. s r.o.' = 'CAR-TOUR'
key2lic = {L: C[L]['lics'] for L in C}
sims = []
for L, x in S.items():
    for s in x['sim']:
        ls = sorted({l for g in s['legs'] for l in g['lines']} | {L}); lics = sorted({k for l in ls for k in key2lic.get(l, [])})
        b = BUSY.get(s['name'], {})
        sims.append(dict(card=L, name=s['name'], need=s['need'], lics=lics, op=short_op(LIC[key2lic[L][0]]['operator']), busy=b.get('model', 0), minutes=b.get('minutes', 0)))
w = lambda n, d: n * (1.0 if d < 2501 else 2.0 if d < 2507 else 4.0 if d < 2601 else 6.0)
def ok_rec(sim, p, d):   # an old record of another operator's bus (a loan, a bus now elsewhere) is no evidence (check, 11 Dec 2026)
    return short_op(F[p]['operator']) == sim['op'] or d >= 2601
def wt(sim, p): return max((w(*REC[l][p]) for l in sim['lics'] if p in REC.get(l, {}) and ok_rec(sim, p, REC[l][p][1])), default=0)
used = {}
slots = [s for s in sims for _ in range(s['need'] - len(PIN.get(s['name'], [])))]; buses = sorted({p for v in REC.values() for p in v if p in F and p not in PINNED}); n = len(slots); m = len(buses) + n
INF = float('inf'); cost = [[-(1000 + wt(s, p)) if wt(s, p) else 0 for p in buses] + [0] * n for s in slots]
u, v_, pm, way = [0] * (n + 1), [0] * (m + 1), [0] * (m + 1), [0] * (m + 1)
for i in range(1, n + 1):                                  # Hungarian method, minimum cost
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
assign = collections.defaultdict(list)
for nm, ps in PIN.items():
    for p in ps: assert p in F and any(p in REC.get(l, {}) for s in sims if s['name'] == nm for l in s['lics']), (nm, p); assign[nm].append(p); used[p] = nm
for p, nm in used.items():
    if p not in PINNED: assign[nm].append(p)
same = collections.defaultdict(list)
for s in sims: same[tuple(s['lics'])].append(s)
for ss in same.values():
    if len(ss) < 2: continue
    pool = sorted((p for s in ss for p in assign[s['name']] if p not in PINNED), key=lambda p: (-(F[p]['len'] or 0), p))
    k = {s['name']: sum(p not in PINNED for p in assign[s['name']]) for s in ss}
    for s in sorted(ss, key=lambda s: (-s['busy'], -s['minutes'])):
        assign[s['name']] = PIN.get(s['name'], []) + [pool.pop(0) for _ in range(k[s['name']])]
        for p in assign[s['name']]: used[p] = s['name']
out = {s['name']: [] for s in sims}
for s in sims:
    for p in assign[s['name']]:
        nn, d = max((REC[l][p] for l in s['lics'] if p in REC.get(l, {})), key=lambda x: x[1]); l = next(l for l in s['lics'] if REC.get(l, {}).get(p) == (nn, d))
        out[s['name']].append(dict(F[p], src='seen', why=f"recorded on {C.get(l[-3:], {}).get('name') and l[-3:] or l} {nn} time{'s' if nn > 1 else ''}, last in {d % 100}/20{d // 100}"))
# garages: where the line's recorded buses come from, else the operator's busiest garage on this sheet
opg = collections.defaultdict(collections.Counter)
for s in sims:
    for v in out[s['name']]: opg[s['op']][v['garage']] += 1
def garages(s):
    own = collections.Counter(F[p]['garage'] for l in s['lics'] for p in REC.get(l, {}) if p in F and short_op(F[p]['operator']) == s['op'])
    order = [g for g, _ in own.most_common()] + [g for g, _ in opg[s['op']].most_common()]
    order += sorted({v['garage'] for v in F.values() if short_op(v['operator']) == s['op']})
    return list(dict.fromkeys(order))
# a bus recorded on a licence of another sheet of the kraj is that sheet's real bus: never a designed bus here, so the sheets after
# this one still find their recorded buses (Jihomoravský confirm check, 19 Dec 2026: Blanensko took 304's recorded buses as designed ones)
MINE = {l for x in sims for l in x['lics']}
ELSEWHERE = {p for l, v in REC.items() if l not in MINE for p in v}
short = []
for s in sorted(sims, key=lambda s: (-s['busy'], -s['minutes'])):
    for _ in range(s['need'] - len(out[s['name']])):
        G = garages(s); g = {x: i for i, x in enumerate(G)}
        pool = [v for p, v in F.items() if p not in used and p not in ELSEWHERE and v['garage'] in g and short_op(v['operator']) == s['op'] and v['len'] and v['len'] > 7.6]
        if not pool:   # the licence holder has no free bus: a free bus recorded on the holder's other lines here first (Vyškovsko 732: 1BL 3368 of 731)
            hl = {l for t in sims if t['op'] == s['op'] for l in t['lics']}
            fleet_own = any(short_op(v['operator']) == s['op'] for v in ALL.values())   # a holder with its own fleet takes only its own buses (311: not DPMB's 7682 of 303)
            pool = [F[p] for l in sorted(hl) for p in REC.get(l, {}) if p in F and p not in used and p not in ELSEWHERE and F[p].get('len')
                    and (not fleet_own or short_op(F[p]['operator']) == s['op'])]
            if pool:
                v = pool[0]; used[v['num']] = s['name']
                out[s['name']].append(dict(v, src='designed', why="no record on the line: a free bus recorded on the licence holder's other lines of this sheet"))
                continue
        if not pool:   # the register has no free bus of the operator left: one more of its most common type there (the game runs every line all day)
            own = [v for v in ALL.values() if short_op(v['operator']) == s['op'] and v.get('len')]
            if not own:   # the licence holder has no bus in the register: the buses really seen on this card are another operator's (Vyškovsko 731: SDS Opava's licence, Z-Group buses; 19 Dec 2026)
                own = [v for t in sims if t['card'] == s['card'] for v in out[t['name']] if v['src'] == 'seen' and v.get('len')] or \
                      [v for t in sims if t['op'] == s['op'] for v in out[t['name']] if v['src'] == 'seen' and v.get('len')]
            if not own: short.append(s['name']); break
            (ty, ga, pa, ln), _ = collections.Counter((v['type'], v['garage'], v['paint'], v['len']) for v in own).most_common(1)[0]
            k = sum(1 for x in out.values() for b in x if b['num'].startswith('extra ')) + 1
            out[s['name']].append(dict(num=f'extra {os.path.basename(H)} {k}', type=ty, operator=own[0]['operator'], garage='', paint=pa, len=ln, src='designed',
                                       why=XWHY[s['name']].format(op=own[0]['operator'], ty=ty) if s['name'] in XWHY else
                                           f"extra bus: {own[0]['operator']} has no free bus left in the register (the game runs every line all day), so one more {ty}, its commonest type"))
            continue
        L0 = next((v['len'] for t in sims if t['card'] == s['card'] for v in out[t['name']] if v['src'] == 'designed'), None)   # a public line keeps one length
        if L0: pool.sort(key=lambda v: (abs(v['len'] - L0), g[v['garage']], v['num']))
        elif s['busy'] >= 2: pool.sort(key=lambda v: (-v['len'], g[v['garage']], v['num']))
        elif s['busy'] >= 1: pool.sort(key=lambda v: (g[v['garage']], -v['len'], v['num']))
        else: pool.sort(key=lambda v: (v['len'], g[v['garage']], v['num']))
        v = pool[0]; used[v['num']] = s['name']
        out[s['name']].append(dict(v, src='designed', why=f"no record on the line: a free {v['len']:g} m bus of {', '.join(x for x in (v['operator'], v['garage']) if x)}, for a line with {s['busy']:g} departures an hour"))
json.dump(dict(lines=out, short=short), open(os.path.join(D, 'roster.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('need', sum(s['need'] for s in sims), 'seen', sum(v['src'] == 'seen' for x in out.values() for v in x), 'designed', sum(v['src'] != 'seen' for x in out.values() for v in x), 'short', short)
if short:   # a Simutrans line with no bus cannot run in the game (owner, 18 Dec 2026, 594 + 595): regroup the trips as the real buses run them
    sys.exit('FAIL: Simutrans lines short of buses: ' + ', '.join(short))

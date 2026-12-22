"""Ostrava trams and trolleybuses (DPO) on the per-kraj page "Ostrava: trams, trolleybuses" (sheets/ostrava-koleje.json):
the stops of every Simutrans line and their checks.   python3 -I kraj/ostrava_koleje.py
-> data/ostrava_koleje_stops.json  {card id: [{sim, line, fr, to, stops, times, other, show}]}  (build.stops_html / chain)

Source: the 15 Dec 2026 states of ../ostrava and ../ostrava-trolleybus (states/2026-12-15.json, run_state.py): the trips of Tue
15 Dec 2026 (CIS JŘ JDF of 11 Dec 2026) and the schedule rows (identical to the published cards; see the state files).

Stop lists (as pardubice_stops.py / olomouc_stops.py): the route variant of a row is the one its own typed minutes belong to. The trips of
the line that run from the row's stop to its end and leave at the row's real minutes (+-1) between 15:00 and 17:00, the sheets' peak (else 14:00-18:00,
13:00-19:00, the whole day) vote; the trip nearest 16:00 breaks a tie. Every other variant in 13:00-19:00 is kept in `other` with its times.
Depot runs (pullin_branches of the state configs) are left out. The game's own lines are compared with the cards by ostrava_koleje_game.py.

Vehicles that change line (everyone gets off). Rule of 18 and 22 Dec 2026: one line only where that needs fewer vehicles than the lines apart,
and a tie keeps the lines as the game has them. All 22 lines are built apart and stay so (fewest moves); the turn is named on the cards. Read from the
timetable and the live feed (Tue 29 Sep 2026 16:29-19:12, trolleybuses; Tue 22 Dec 2026 from 16:47, both; both normal working days):
- 108 + 109 at Hulváky, 103 + 105 at Koblov until about 17:30: 10 and 6 trolleybuses out on 29 Sep, as many as apart (5 + 5, 3 + 3): the real ones stand
  about 25 min at Hlavní nádraží and Karolina U lávky. (The 12 Dec draft had them as two circuits of 9 and 5, a saving only in the model.)
- 1 + 2 at Hlavní nádraží: joined 16 trams (8 min at the turn), apart 15 (3 min). 12 + 15 at Dubina: 13 either way (15 -> 12
  after 8 min; 12 -> 15 after 11-14, not after the 4 the timetable would allow).
- 7 + 17 at Poruba, Vřesinská (joined 9, apart 10) and 5 + 8: on 22 Dec every tram turned there on its own line, so they are not a pair.
- 17's trams serve both ends in turn at Dubina (one alternating line 8, the built 17A + 17B 5 + 4). 8's do too, but joined needs 18 against 17.
- 107: the real trolleybuses run on at sídliště Fifejdy without a stand and serve Bartovice and Hranečník in turn: one line with both ends would need 6,
  the two built lines have 4 + 3. Kept as built; the one-line version, as that of 17, is under To check with its values."""
import collections, importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
D = '2026-12-15'
hm = lambda m: '%d:%02d' % (m // 60, m % 60)

def pipe(name):
    """config (with the state overlay), name function, trips, schedule, roster of one pipeline"""
    cfg = json.load(open(os.path.join(PIPE, name, 'config.json'), encoding='utf-8'))
    st = json.load(open(os.path.join(PIPE, name, 'states', D + '.json'), encoding='utf-8'))
    for k, v in st.items():
        if k.startswith('_'): continue
        if isinstance(v, dict) and isinstance(cfg.get(k), dict): cfg[k].update(v)
        else: cfg[k] = v
    spec = importlib.util.spec_from_file_location('ostrava_lib_' + name.replace('-', '_'), os.path.join(PIPE, 'ostrava', 'scripts', 'lib.py'))
    der = os.path.join(PIPE, name, st['derived'])
    L = lambda f: json.load(open(os.path.join(der, f), encoding='utf-8'))
    return cfg, L('trips.json'), L('schedule.json'), L('roster.json')

def make_nm(cfg):          # = ostrava/scripts/lib.make_nm (copied: lib.py loads config.json on import)
    exp = cfg['stop_name_expansions']; fixed = cfg.get('stop_name_fixed', {}); strip = cfg.get('stop_name_strip_prefix')
    def nm(s):
        if strip and s.startswith(strip): s = s[len(strip):]
        s = fixed.get(s, s)
        if ',' in s and ', ' not in s: s = s.replace(',', ', ')
        for a, b in exp: s = s.replace(a, b)
        return s.replace('  ', ' ').strip().rstrip(',').strip()      # 'Dolní Lhota, ' (no second part) -> 'Dolní Lhota'
    return nm

SHEETS = {'tram': ('ostrava', 'ostrava-tram-vypravenost'), 'trol': ('ostrava-trolleybus', 'ostrava-trolleybus-vypravenost')}
P = {k: pipe(v[0]) for k, v in SHEETS.items()}
# short names the pipelines' expansions leave (their cards never show these stops): written out here, as the game has them
FULL = {'Zábřeh, OC': 'Zábřeh, obchodní centrum', 'Hrabůvka, ÚMOb Jih': 'Hrabůvka, Úřad městského obvodu Jih', 'Slezská Ostrava, ZOO': 'Slezská Ostrava, Zoologická zahrada',
        'Poruba, VŠB-TUO': 'Poruba, Vysoká škola báňská – Technická univerzita Ostrava'}
def full(f): return lambda s: FULL.get(f(s), f(s))
NM = {k: full(make_nm(P[k][0])) for k in P}
import csv, io, zipfile
JDFZ = zipfile.ZipFile(os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', '2026-12-11', 'JDF_mestske.zip'))
def tariff(k, L):
    """{spoj: {stop name: tariff number}} of the line's chosen JDF version. The trips of derived/trips.json have their stops sorted by time
    only, so two stops passed in the same minute can come out in the wrong order (107 Olšák / Bartovická, 101 Ústřední hřbitov / kostel);
    the tariff number (order along the route) puts them right."""
    v = json.load(open(os.path.join(PIPE, SHEETS[k][0], json.load(open(os.path.join(PIPE, SHEETS[k][0], 'states', D + '.json')))['derived'], 'versions.json'), encoding='utf-8'))['chosen'][L]
    inner = zipfile.ZipFile(io.BytesIO(JDFZ.read(v['inner']))); F = {x.lower(): x for x in inner.namelist()}
    rd = lambda f: [r for r in csv.reader(io.StringIO(inner.read(F[f]).decode('cp1250').replace(';\r\n', '\n').replace(';\n', '\n'))) if r]
    zs = {r[0]: ','.join(x for x in r[1:4] if x) for r in rd('zastavky.txt')}
    out = collections.defaultdict(dict)
    for r in rd('zasspoje.txt'): out[int(r[1])][zs[r[3]]] = int(r[2])
    return out
def fix_order(t, tn):
    n = tn.get(t['sp'], {})
    if len(t['stops']) < 2 or t['stops'][0] not in n or t['stops'][-1] not in n: return t
    sg = 1 if n[t['stops'][-1]] >= n[t['stops'][0]] else -1
    z = sorted(zip(t['stops'], t['times']), key=lambda x: (x[1], sg * n.get(x[0], 0)))
    return dict(t, stops=[a for a, _ in z], times=[b for _, b in z])
R = {}
for k in P:
    R[k] = {}
    for L, ts in P[k][1].items():
        tn = tariff(k, L)
        R[k][L] = [dict(u, s=[NM[k](x) for x in u['stops']]) for u in (fix_order(t, tn) for t in ts)]

def sim_label(k, L, fr, to):
    br = P[k][0]['branches'].get(L, [])
    for i, b in enumerate(br):
        if {fr, to} == set(b): return L + ('AB'[i] if len(br) > 1 else '')
    return L

def leg(k, L, fr, to, every, real, sim, t0=960):
    depot = set(P[k][0].get('pullin_branches', {}).get(L, []))
    Pp = []
    for t in R[k][L]:
        ns = t['s']
        if fr not in ns or ns[0] in depot or ns[-1] in depot: continue
        i = ns.index(fr); j = [x for x in range(i + 1, len(ns)) if ns[x] == to]
        if j: Pp.append((tuple(ns[i:j[0] + 1]), t['times'][i]))
    if not Pp: return None
    for lo, hi in ((900, 1020), (840, 1080), (780, 1140), (0, 1440)):
        W = [(s, m) for s, m in Pp if lo <= m < hi]
        hit = [(s, m) for s, m in W if any((m - r) % every in (0, 1, every - 1) for r in real)]
        if hit: break
    hit = hit or W or Pp
    c = collections.Counter(s for s, _ in hit); top = max(c.values())
    exact = lambda m: any((m - r) % every == 0 for r in real)
    best = min((x for x in hit if c[x[0]] == top), key=lambda x: (not exact(x[1]), abs(x[1] - t0)))[0]
    other = collections.defaultdict(list)
    for s, m in Pp:
        if s != best and 780 <= m < 1140: other[s].append(m)
    mine = sorted(m for s, m in Pp if s == best and 780 <= m < 1140)
    return dict(sim=sim, line=L, fr=fr, to=to, stops=list(best), times=[hm(m) for m in mine], show=False,
                other=[dict(times=[hm(m) for m in sorted(v)], without=[x for x in best if x not in s], also=[x for x in s if x not in best], order=order(best, s))
                       for s, v in sorted(other.items(), key=lambda kv: min(kv[1]))])

def order(a, b):
    """stops both variants make, but in another order: [(x, y)] = the other variant passes y before x"""
    common = [x for x in a if x in b]; cb = [x for x in b if x in a]
    out = []
    for i, x in enumerate(common):
        for y in common[i + 1:]:
            if cb.index(y) < cb.index(x) and not any(y == q for _, q in out) and not any(x == q for q, _ in out): out.append((x, y))
    return out

out = {}; bad = []
for k in P:
    for L, rows in P[k][2].items():
        for r in rows:
            if not r.get('every'): continue          # depot runs and one-offs, folded into a row (the card says so)
            g = leg(k, L, r['fr'], r['to'], r['every'], r['real'], sim_label(k, L, r['fr'], r['to']))
            if not g: bad.append((L, r['fr'], r['to'])); continue
            out.setdefault('l' + L, []).append(g)
# lines of two branches: each branch's legs together, in running order (build.chain)
for v in out.values(): v.sort(key=lambda g: g['sim'])

for cid, v in out.items():
    for g in v: print(cid, g['sim'], g['fr'], '->', g['to'], len(g['stops']), 'stops | leaves', ' '.join(g['times'][:6]), '| other:',
                      [(o['times'][:4], '-', o['without'], '+', o['also'], 'order', o['order']) for o in g['other']])
print('NOT FOUND', bad)
# each leg runs from its row's stop to its end; the legs of a Simutrans line join up; fewer than 256 entries
for cid, v in out.items():
    by = collections.defaultdict(list)
    for g in v: by[g['sim']].append(g)
    for sim, gs in by.items():
        for i, g in enumerate(gs):
            if g['stops'][0] != g['fr'] or g['stops'][-1] != g['to']: print('ENDS DO NOT MATCH', cid, g['fr'], '->', g['to'])
        ends = collections.Counter([g['fr'] for g in gs]) - collections.Counter([g['to'] for g in gs])
        if ends: print('DOES NOT JOIN', cid, sim, dict(ends))
        n = sum(len(g['stops']) - 1 for g in gs)
        if n >= 256: print('256 OR MORE ENTRIES', cid, sim, n)
# a variant that only passes the same stops in another order is suspect (same-minute ties): none must be left
for cid, v in out.items():
    for g in v:
        for o in g['other']:
            if o.get('order') and not o['without'] and not o['also']: print('ORDER-ONLY VARIANT LEFT', cid, g['sim'], g['fr'], o['order'])
print('entries per Simutrans line, most:', max((sum(len(g['stops']) - 1 for g in v if g['sim'] == s), c, s) for c, v in out.items() for s in {g['sim'] for g in v}))

# coverage: every stop a line of the plan's ostrava-koleje list serves 13:00-19:00 is on a modelled stop list (or is listed with its reason)
plan = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets']['ostrava-koleje']['lines']
sys.path.insert(0, os.path.join(PIPE, 'ostrava', 'scripts'))
import zipfile, io, csv, datetime as dt
Z = zipfile.ZipFile(os.path.join(PIPE, 'cr-plan', 'data', 'raw', 'jdf', '2026-12-11', 'JDF_mestske.zip'))
srv = collections.defaultdict(set); planned = {}
on = {x for v in out.values() for g in v for x in g['stops']}
lic_of = {l['lic'][0]: l['no'].lstrip('0') for l in plan}
for k in P:
    for L, ts in R[k].items():
        for t in ts:
            for n_, m in zip(t['s'], t['times']):
                if 780 <= m < 1140: srv[n_].add(L)
print('plan lines:', len(plan), '| on cards:', sorted({g['line'] for v in out.values() for g in v}, key=int))
print('stops served 13-19 by the carded lines:', len(srv), '| on a modelled stop list:', len(set(srv) & on))
print('NOT on any modelled stop list:', sorted((n_, sorted(L, key=int)) for n_, L in srv.items() if n_ not in on))
json.dump(out, open(os.path.join(HERE, 'data', 'ostrava_koleje_stops.json'), 'w', encoding='utf-8'), ensure_ascii=False)

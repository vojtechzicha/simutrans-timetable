"""Ostrava trams and trolleybuses (DPO) on the per-kraj page "Ostrava: trams, trolleybuses" (sheets/ostrava-koleje.json):
the stops of every Simutrans line, the two trolleybus circuits, and the checks.   python3 -I kraj/ostrava_koleje.py
-> data/ostrava_koleje_stops.json  {card id: [{sim, line, fr, to, stops, times, other, show}]}  (build.stops_html / chain)
-> data/ostrava_koleje_circuits.json  {card id: design of the circuit card: rows, running times, waits, need, vehicles}

Source: the 15 Dec 2026 states of ../ostrava and ../ostrava-trolleybus (states/2026-12-15.json, run_state.py): the trips of Tue
15 Dec 2026 (CIS JŘ JDF of 11 Dec 2026) and the schedule rows (identical to the published cards; see the state files).

Stop lists (as pardubice_stops.py / olomouc_stops.py): the route variant of a row is the one its own typed minutes belong to. The trips of
the line that run from the row's stop to its end and leave at the row's real minutes (+-1) between 15:00 and 17:00, the sheets' peak (else 14:00-18:00,
13:00-19:00, the whole day) vote; the trip nearest 16:00 breaks a tie. Every other variant in 13:00-19:00 is kept in `other` with its times.
Depot runs (pullin_branches of the state configs) are left out.

Switching, read on 12 Dec 2026 (timetable of 15 Dec and the live feed of Tue 29 Sep 2026, 16:29-19:12, the only weekday DPO trolleybus poll):
- 108 + 109 at Hulváky: 108 arrives :16 :36 :56 and 109 leaves :23 :43 :03 (7 min), 109 arrives :26 :46 :06 and 108 leaves :33 :53 :13
  (7 min); each line's own next departure is 17 min away. In the live feed every 108 or 109 trolleybus that turned at Hulváky left as
  the other line (108 -> 109 five times, 109 -> 108 three times; none turned on its own line; once each 102 -> 108 and 109 -> 102).
  One Simutrans line Hlavní nádraží - Hulváky - Důl Heřmanice - Hulváky - Hlavní nádraží.
- 103 + 105 at Koblov until 17:00: 105 arrives :13 :33 :53 and 103 leaves :19 :39 :59 (6 min); 103 arrives :04 :24 :44 and 105 leaves
  :09 :29 :49 (5 min); own next departures 15-16 min away. Live (review of 12 Dec): every trolleybus that turned there until 17:30
  switched, five times (103 -> 105: 3713 seen leaving 16:51, 3724 17:18; 105 -> 103: 3714 16:41, 3726 17:03, 3725 17:27); from 17:35
  they turned on their own (3712, 3714, 3713). One Simutrans line Náměstí Republiky - Koblov - Karolina U lávky - Koblov - Náměstí Republiky.
- Sizing of the two circuits (review of 12 Dec, the 4 Dec lesson "read the turns of the real buses before setting lay or a bus count"):
  the real trolleybuses stand at the kept line's far end until the second departure after they come in: 108 at Hlavní nádraží
  (3743 16:32 -> 16:58, 3721 ~16:53 -> 17:19, 3717 17:13 -> 17:38, 3730 ~17:33 -> 18:01) and 105 at Karolina U lávky (3725 ~16:30 ->
  16:54, 3712 16:47 -> 17:14). `STAND` gives those stops a lay that skips the first departure: rounds 200 and 120 min, 10 and 6 trolleybuses,
  the ones that ran 108/109 and 103/105 that afternoon (10 and 6). With the 3-min lay everywhere the rounds are 180 and 100 (9 and 5):
  named on the card as the cheaper option.
- Old "Stops" boxes: the stop lists are compared with the boxes of the published cards (the owner built from them), leg by leg, into
  data/ostrava_koleje_stopdiff.json; every difference goes on the card's change list (107B: Olšák and Bartovická were the other way round).
- Not modelled (sentences on the cards): 101 / 106 at Hlavní nádraží (each turns on its own in 3 min; live: 5 hand-overs, each bus once),
  107 -> 101 at Hranečník (from 16:42 107's Hranečník trips have no return; the buses go back as 101 or to the depot).
- Trams: no weekday vehicle data of the peak. Course numbers of the records (Sep 2025 - Jun 2026) stay with their line (7: 701-710,
  17: 751-761; 1 and 2 share 1xx / 2xx courses all day), each line turns on its own at the peak (1 and 2 in 3 min at Hlavní nádraží),
  so no tram line is joined. 7 + 17 at Poruba, Vřesinská has the timetable shape of a switch (3-4 min against 9 and 18): unsettled,
  needs a weekday poll."""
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
NM = {k: make_nm(P[k][0]) for k in P}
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

CIRC = {   # card id: (pipeline, legs in running order: line, from, to)
    'l108-109': ('trol', [('108', 'Hlavní nádraží', 'Hulváky'), ('109', 'Hulváky', 'Heřmanice, Důl Heřmanice'),
                          ('109', 'Heřmanice, Důl Heřmanice', 'Hulváky'), ('108', 'Hulváky', 'Hlavní nádraží')]),
    'l103-105': ('trol', [('103', 'Moravská Ostrava, Náměstí Republiky', 'Koblov'), ('105', 'Koblov', 'Moravská Ostrava, Karolina U lávky'),
                          ('105', 'Moravská Ostrava, Karolina U lávky', 'Koblov'), ('103', 'Koblov', 'Moravská Ostrava, Náměstí Republiky')]),
}
IN_CIRC = {L: cid for cid, (_, lg) in CIRC.items() for L, _, _ in lg}
# where the real trolleybuses of a circuit stand longer than the 3-min lay: a lay that makes the bus take the second departure after it
# comes in, as they did on 29 Sep (108 at Hlavní nádraží 25-28 min, 105 at Karolina U lávky 24-27 min; see the docstring)
STAND = {'l108-109': {'Hlavní nádraží': 20}, 'l103-105': {'Moravská Ostrava, Karolina U lávky': 20}}

out = {}; bad = []
for k in P:
    for L, rows in P[k][2].items():
        for r in rows:
            if not r.get('every'): continue          # depot runs and one-offs, folded into a row (the card says so)
            g = leg(k, L, r['fr'], r['to'], r['every'], r['real'], sim_label(k, L, r['fr'], r['to']))
            if not g: bad.append((L, r['fr'], r['to'])); continue
            cid = IN_CIRC.get(L) if k == 'trol' else None
            if cid: g['sim'] = cid[1:].replace('-', ' + ')
            out.setdefault(cid or 'l' + L, []).append(g)
# a circuit's legs in running order
for cid, (k, lg) in CIRC.items():
    by = {(g['line'], g['fr'], g['to']): g for g in out[cid]}
    out[cid] = [by[x] for x in lg]
# lines of two branches: each branch's legs together, in running order (build.chain)
for cid, v in out.items():
    if cid in CIRC: continue
    v.sort(key=lambda g: g['sim'])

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

# ---- the two trolleybus circuits: rows, running times, sizing (pattern_need of ostrava/scripts/lib.py, copied), vehicles
def pattern_need(rows, rts, lays, t0=960):
    def slots(row, lo, hi): return [t for t in range(lo, hi) if t % row['every'] in row['real']]
    best = None
    for s0 in slots(rows[0], t0 - 30, t0 - 30 + max(60, rows[0]['every'])):
        t = s0; waits = []
        for i in range(len(rows)):
            arr = t + rts[i]; nxt = rows[(i + 1) % len(rows)]; lay = lays[(i + 1) % len(rows)]
            t = next(x for x in range(arr + lay, arr + lay + nxt['every'] + 1) if x % nxt['every'] in nxt['real'])
            waits.append(t - arr)
        cyc = t - s0; n = len(slots(rows[0], s0, t))
        if best is None or (n, cyc) > best[:2]: best = (n, cyc, waits)
    return best
cfg_t, trips_t, sched_t, roster_t = P['trol']
CD = {}
for cid, (k, lg) in CIRC.items():
    rows = []; rts = []
    for L, fr, to in lg:
        r = next(x for x in sched_t[L] if x['fr'] == fr and x['to'] == to)
        rows.append(dict(line=L, fr=fr, to=to, every=r['every'], real=r['real'], set=r['set'], first=r['first'], last=r['last'], n=r['n']))
        # running time of the trip that leaves at the row's minute nearest 16:00
        c = [(abs(t['dep'] - 960), t['times'][t['s'].index(to)] - t['dep']) for t in R[k][L] if t['s'][0] == fr and to in t['s'] and t['dep'] % r['every'] in r['real']]
        rts.append(min(c)[1])
    lays = [STAND.get(cid, {}).get(r['fr'], cfg_t['cycle_lay']) for r in rows]          # lays[k]: before row k leaves
    need, cyc, waits = pattern_need(rows, rts, lays, cfg_t['cycle_t0'])
    need_min, cyc_min, waits_min = pattern_need(rows, rts, [cfg_t['cycle_lay']] * len(rows), cfg_t['cycle_t0'])
    apart = {L: roster_t['branches'][L][0]['need'] for L in dict.fromkeys(L for L, _, _ in lg)}
    cars = {L: roster_t['roster'][L] for L in apart}
    CD[cid] = dict(lines=list(apart), rows=rows, rts=rts, waits=waits, need=need, cycle=cyc, apart=apart, cars=cars,
                   stand=STAND.get(cid, {}), need_min=need_min, cycle_min=cyc_min, waits_min=waits_min)
    print(cid, 'need', need, 'round', cyc, 'min | running', rts, 'waits', waits, '| shortest turns:', need_min, cyc_min, waits_min,
          '| apart', apart, '=', sum(apart.values()))
json.dump(CD, open(os.path.join(HERE, 'data', 'ostrava_koleje_circuits.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---- the published cards' "Stops" boxes (what the owner built from) against the new stop lists, leg by leg
import html as _html
ROOT = os.path.dirname(PIPE)
FILES = {'tram': 'Ostrava Tram Vypravenost.html', 'trol': 'Ostrava Trolleybus Vypravenost.html'}
clean = lambda x: re.sub(r'\s+', ' ', _html.unescape(re.sub(r'<[^>]+>', '', x))).strip().rstrip(',').strip()
def old_boxes(k):
    """{card id: [(fr, to, [stops])]} from the published sheet's <details><summary>Stops</summary> boxes"""
    h = open(os.path.join(ROOT, FILES[k]), encoding='utf-8').read(); out = {}
    for m in re.finditer(r'<article\b[^>]*\bid="(l[^"]+)"', h):
        a = h[m.start():h.find('</article>', m.start())]
        d = re.search(r'<details><summary>Stops</summary>([\s\S]*?)</details>', a)
        if not d: continue
        for p in re.findall(r'<p>([\s\S]*?)</p>', d.group(1)):
            hd, body = re.match(r'<b>([\s\S]*?)</b>\s*\(\d+ stops?\):\s*([\s\S]*)', p).groups()
            fr, to = [clean(x) for x in _html.unescape(hd).split('\u2192')]
            out.setdefault(m.group(1), []).append((fr, to, [clean(x) for x in body.split(' \u00b7 ')]))
    return out
def numbered(legs):
    """[(entry number, stop)] of one Simutrans line in typing order (as stops_html numbers them; legs chained like build.chain)"""
    left = list(legs); ch = [left.pop(0)] if left else []
    while left:
        i = next((i for i, g in enumerate(left) if g['fr'] == ch[-1]['to']), 0); ch.append(left.pop(i))
    out = []; first = {}
    for i, g in enumerate(ch):
        nx = ch[(i + 1) % len(ch)]; joins = nx['stops'][0] == g['stops'][-1] and (i + 1 < len(ch) or g['to'] == ch[0]['fr'])
        first[(g['fr'], g['to'])] = len(out) + 1
        out += [(len(out) + 1, z) for z in (g['stops'][:-1] if joins else g['stops'])]
    return out, first
MERGED = {'l' + L: cid for cid, (_, lg) in CIRC.items() for L, _, _ in lg}
DIFF = []; nleg = 0
for k in P:
    for ocid, dirs in old_boxes(k).items():
        cid = MERGED.get(ocid, ocid)
        for fr, to, ost in dirs:
            g = next((g for g in out.get(cid, []) if clean(g['fr']) == fr and clean(g['to']) == to), None)
            if g is None: print('OLD BOX LEG WITH NO NEW LEG', ocid, fr, '->', to); continue
            nst = [clean(x) for x in g['stops']]; nleg += 1
            if nst == ost: continue
            a = 0
            while a < min(len(nst), len(ost)) and nst[a] == ost[a]: a += 1
            z = 0
            while z < min(len(nst), len(ost)) - a and nst[-1 - z] == ost[-1 - z]: z += 1
            _, first = numbered([x for x in out[cid] if x['sim'] == g['sim']])
            n0 = first[(g['fr'], g['to'])] + a
            DIFF.append(dict(card=cid, old_card=ocid, sim=g['sim'], fr=g['fr'], to=g['to'], at=n0, new=g['stops'][a:len(nst) - z],
                             old=ost[a:len(ost) - z], same_set=sorted(nst) == sorted(ost)))
print('old Stops boxes:', nleg, 'legs compared; differences:', [(d['card'], d['sim'], d['at'], d['old'], '->', d['new']) for d in DIFF])
json.dump(DIFF, open(os.path.join(HERE, 'data', 'ostrava_koleje_stopdiff.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

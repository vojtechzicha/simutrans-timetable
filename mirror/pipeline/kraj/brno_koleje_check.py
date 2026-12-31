"""The real check of "Brno: trams, trolleybuses" (check.py skips adapter cards):  cd kraj && python3 -I brno_koleje_check.py

1. Cards: one card per source card (11 tram cards of brno-tram-fleet-from-29-sep, 13 of brno-trolleybus-peak-fleet), data-src = the source
   card; a tram card whose 15 Dec card says what the published one says carries its hash (so a built mark stays built).
2. Values: every schedule row of the 15 Dec states (Departure every, Offset, Also at, real minutes) is on its card; for the built tram
   lines they also equal the published sheet's values (nothing to type).
3. Vehicles: every vehicle of the state card is on the page card (coupled sets as one entry); the counted ones equal the card's need and
   each Simutrans line has as many as its need; no vehicle on two cards.
4. Stops: every Simutrans line has its stop list, both ways, under 256 entries, each leg starting at its row's entry.
5. Plan: every line of cr-plan structure.json sheets["brno-koleje"] is on a card or under Left out."""
import collections, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as b
PIPE = b.PIPE
load = lambda *p: json.load(open(os.path.join(PIPE, *p), encoding='utf-8'))
SP = load('kraj', 'sheets', 'brno-koleje.json'); PAGE = open(b.cards_page('brno-koleje'), encoding='utf-8').read()
STOPS = load('kraj', 'data', 'brno-koleje_stops.json')
bad = 0
def fail(*a):
    global bad; bad += 1; print('  FAIL', *a)

def cards(page):
    out = {}
    for m in re.finditer(r'<article class="card[^"]*"[^>]*\bid="([^"]+)"[^>]*>', page): out[m.group(1)] = (m.group(0), b.element(page, m.start(), 'article'))
    return out
C = cards(PAGE)
TRAM, TROL = 'brno-tram-fleet-from-29-sep', 'brno-trolleybus-peak-fleet'
want = {TRAM: [l['id'] for l in b.IDX[TRAM]['lines']], TROL: [l['id'] for l in b.IDX[TROL]['lines']]}
# 1. cards
for slug, ids in want.items():
    for cid in ids:
        if cid not in C: fail('no card', slug, cid); continue
        tag = C[cid][0]; src = re.search(r'data-src="([^"]+)"', tag).group(1); hs = re.search(r'data-hash="([^"]+)"', tag).group(1)
        # since 18 Dec 2026 the page keeps its own register (kraj/build.py OWN_REGISTER): the source card is data-from, its hash data-fromhash
        fr = re.search(r'data-from="([^"]+)"', tag); fh = re.search(r'data-fromhash="([^"]+)"', tag)
        own = re.search(r'data-hash="([^"]+)"', tag).group(1)       # the card's own hash, which the page's register marks hold
        if fr: src, hs = fr.group(1), fh.group(1)
        if src != f'{slug}#{cid}': fail(cid, 'data-src', src)
        mark = (b.REG.get(slug) or {}).get('lines', {}).get(cid)
        pmark = (b.REG.get('brno-trams-and-trolleybuses') or {}).get('lines', {}).get(cid)    # marks carried to the page (19 Dec 2026)
        if slug == TRAM:
            chg = '<!--chg-->' in C[cid][1]       # a change box (Brno 12: offsets to the 01:00 count, tram_count.py): the mark is meant to turn changed
            if pmark:
                if (pmark['hash'] != own) != chg: fail(cid, 'page mark', 'changed without a change box' if not chg else 'change box but the mark stays built', pmark['hash'], own)
            elif not mark: fail(cid, 'tram line not built in the register?')
            elif mark['hash'] != hs: fail(cid, 'built mark would turn changed', mark['hash'], hs)
if set(C) != set(want[TRAM]) | set(want[TROL]): fail('extra cards', set(C) - set(want[TRAM]) - set(want[TROL]))

# 2. values
def page_rows(art):
    """[(simutrans line, entry stop, every, offset text, also at text)] from the card's schedule tables"""
    out = []
    for m in re.finditer(r'<div class="sched"><h4>Simutrans line (.+?) · ', art):
        sim = html.unescape(m.group(1)); t = re.search(r'<table class="st2">[\s\S]*?</table>', art[m.end():]).group(0)
        for tr in re.findall(r'<tr>([\s\S]*?)</tr>', t)[1:]:
            c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
            out.append((sim, b.text_of(re.search(r'<b>([\s\S]*?)</b>', c[0]).group(1)), b.text_of(c[1]), b.text_of(c[2]), b.text_of(c[3])))
    return out
def state_rows(kind):
    if kind == 'tram':
        S = load('brno', 'states', '2027-01-12.json'); TT = load('brno', 'data', 'derived', '2027-01-12', 'timetable.json')
        card = lambda sl: 'line-' + sl['entries'][0][0]
    else:
        S = load('brno-trolleybus', 'states', '2026-12-15.json'); TT = load('brno-trolleybus', 'data', 'derived', '2026-12-15', 'timetable.json')
        card = lambda sl: 'line-' + {'33X': '33'}.get(sl['id'], sl['id']).replace('+', '-')      # 33X is typed on card 33
    out = collections.defaultdict(list)
    for sl in S['simutrans_lines']:
        sc = next(x for x in TT['schedule'] if x['id'] == sl['id'])
        for r in sc['rows']: out[card(sl)].append((sl['id'], r['stop'], r['every'], r['set'], r['real']))
    return out, TT
n_rows = 0
for kind in ('tram', 'trol'):
    SR, TT = state_rows(kind)
    for cid, rows in SR.items():
        got = page_rows(C[cid][1])
        def off(st_, re_):
            if list(st_) == list(re_): return str(st_[0])          # stub termini keep the real minute: no "real" line
            return f'{st_[0]} real {re_[0]}' + (('; ' + ','.join(str(x) for x in re_[1:])) if len(re_) > 1 else '')
        exp = [(s, st, str(ev), off(st_, re_), ','.join(str(x) for x in st_[1:]) or '–') for s, st, ev, st_, re_ in rows]
        got_n = [(g[0], g[1], g[2], g[3].replace(' ', ''), g[4]) for g in got]
        exp_n = [(e[0], e[1], e[2], e[3].replace(' ', ''), e[4]) for e in exp]
        if got_n != exp_n: fail(cid, 'values', [x for x in zip(exp_n, got_n) if x[0] != x[1]][:3], len(exp_n), len(got_n))
        n_rows += len(rows)
# built trams: the page's values equal the published sheet's schedule (nothing to type)
pub = b.src(TRAM).html; pub = pub[pub.index('<h2 id="schedule">'):]; t = re.search(r'<table class="sched">([\s\S]*?)</table>', pub).group(1)
old = []; cur = None
for tr in re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', t)[1:]:
    cells = re.findall(r'<td([^>]*)>([\s\S]*?)</td>', tr)
    if cells and 'class="sl"' in cells[0][0]: cur = b.text_of(re.search(r'<span class="badge">([\s\S]*?)</span>', cells[0][1]).group(1)); cells = cells[1:-1]
    if len(cells) == 2: continue
    old.append((cur, b.text_of(re.search(r'<b>([\s\S]*?)</b>', cells[0][1]).group(1)), b.text_of(cells[1][1]), b.text_of(cells[2][1]).replace(' ', ''), b.text_of(cells[3][1])))
new = [(g[0], g[1], g[2], g[3].replace(' ', ''), g[4]) for cid in want[TRAM] for g in page_rows(C[cid][1])]
changed = {cid[5:] for cid in want[TRAM] if '<!--chg-->' in C[cid][1]}      # 1 and 12: the timetable of January 2027, on the change list
old = [x for x in old if x[0] not in changed]; new = [x for x in new if x[0] not in changed]
if old != new: fail('tram values differ from the published sheet', [x for x in zip(old, new) if x[0] != x[1]][:3])
else: print(f'  built trams: {len(new)} entries, every value as on the published sheet (nothing to type)')

# 3. vehicles
seen = {}
FT = load('brno', 'data', 'derived', '2027-01-12', 'fleet.json'); FB = load('brno-trolleybus', 'data', 'derived', '2026-12-15', 'fleet.json')
TTT = load('brno', 'data', 'derived', '2027-01-12', 'timetable.json'); TTB = load('brno-trolleybus', 'data', 'derived', '2026-12-15', 'timetable.json')
need_t = TTT['sline_need']; need_b = {x['id']: x['need']['vehicles'] for x in TTB['schedule']}
n_veh = 0
for cid, (tag, art) in C.items():
    opt = next(c[2] for g in SP['groups'] for c in g['cards'] if c[1] == cid); rel = opt['state']
    st = open(os.path.join(PIPE, rel), encoding='utf-8').read(); sa = ''
    for cid2 in [cid] + [x[0] for x in opt.get('also', [])]:
        m = re.search(rf'<article class="card" id="{re.escape(cid2)}">', st); sa += b.element(st, m.start(), 'article')
    sv = set(re.findall(r'data-v="([^"]+)"', sa)); pv = set(re.findall(r'data-v="([^"]+)"', art))
    if sv != pv: fail(cid, 'vehicles differ', sv ^ pv)
    for v in pv:
        if v in seen: fail('vehicle on two cards', v, seen[v], cid)
        seen[v] = cid
    sets_s = len(re.findall(r'<div class="vb">', sa)); sets_p = len(re.findall(r'<li class="v ', art))
    if sets_s != sets_p: fail(cid, 'vehicle entries', sets_s, sets_p)
    used = len(re.findall(r'<li class="v seen"', art)); n = b.text_of(re.search(r'<div class="cnt"><b>(.*?)</b>', art).group(1))
    if str(used) != n: fail(cid, f'{used} counted, card says {n}')
    for m2 in re.finditer(r'<h4>Simutrans line (.+?) · .*? · (\d+) \w+ needed</h4>', art):
        s = html.unescape(m2.group(1)); k = int(m2.group(2)); nd = need_t.get(s) if cid in want[TRAM] else need_b.get(s)
        if nd is None or k < nd: fail(cid, s, f'{k} vehicles for a need of {nd}')
        elif k != nd: print(f'  NOTE {cid} {s}: {k} vehicles, need {nd}')
    n_veh += used
# 4. stops
for cid, (tag, art) in C.items():
    legs = STOPS.get(cid)
    if not legs: fail(cid, 'no stops'); continue
    sims = re.findall(r'<h4>Simutrans line (.+?) · ', art)
    if art.count('<div class="stops">') != len(sims): fail(cid, 'stop lists', art.count('<div class="stops">'), len(sims))
    by = collections.defaultdict(list)
    for g in legs: by[g['sim']].append(g)
    for s, gs in by.items():
        if sum(len(g['stops']) - 1 for g in gs) >= 255: fail(cid, s, 'too many entries')
        for g in gs:
            if g['stops'][0] != g['fr']: fail(cid, s, 'leg does not start at its entry', g['fr'], g['stops'][0])
# 4b. slots: every typed slot inside its row's window is a real trip of the 15 Dec workday trips (from the row's entry to its terminus)
import importlib.util as _u
_sp = _u.spec_from_file_location('bks', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'brno_koleje_stops.py')); BK = _u.module_from_spec(_sp); _sp.loader.exec_module(BK)
FEED = BK.feed(); n_slots = 0; n_appr = 0
OV = load('brno-trolleybus', 'states', '2026-12-15.json')['fit']['overrides']
for cid, sim, line, o, d, every, real, first, last, al in BK.jobs():
    ov = OV.get(f'{sim}|{line}|{o}|{d}', {})
    known = set(ov.get('no_trip', [])) | set(ov.get('off', []))   # an approximate row names these slots on its card
    if known and 'approx' not in ov: fail(cid, sim, 'slots named off the timetable but the row is not marked approximate')
    n_ = lambda x: al.get(x, x)
    # a trip that runs on past the row's terminus counts (8S 15:50 runs on to Mifkova; the 8 card names it)
    deps = {t['stops'][0][1] for t in FEED[line] if n_(t['stops'][0][0]) == o and any(n_(x) == d for x, _ in t['stops'][1:])}
    for t in range(first, last + 1):
        if t % every in real:
            n_slots += 1
            if t in known:
                n_appr += 1
                if t in deps: fail(cid, sim, o, f'{t // 60}:{t % 60:02d} named as off the timetable but is a real trip')
            elif t not in deps: fail(cid, sim, o, '→', d, f'typed slot {t // 60}:{t % 60:02d} has no real trip')
print(f'  {n_slots} typed slots inside their windows: each a real trip, but {n_appr} named on approximate rows')
# 5. plan
plan = load('cr-plan', 'data', 'derived', 'structure.json')['sheets']['brno-koleje']['lines']
on = set()
for S in (load('brno', 'states', '2027-01-12.json'), load('brno-trolleybus', 'states', '2026-12-15.json')):
    for sl in S['simutrans_lines']: on |= {e[0] for e in sl['entries']}
left = b.text_of(re.search(r'<h2 id="leftout">[\s\S]*?</ul>', PAGE).group(0))
for l in plan:
    no = str(int(l['no']))
    if no in on: continue
    if not re.search(rf'\b(?:line {no}|{no})\b', left): fail('plan line on no card and not left out', l['no'], l['name'])
    else: print(f'  plan line {l["no"]} ({l["name"]}): left out')
print(f'brno-koleje: {len(C)} cards, {n_rows} entry rows, {n_veh} vehicles counted, {len(seen)} vehicle numbers;', 'FAILED' if bad else 'all good', bad)
sys.exit(1 if bad else 0)

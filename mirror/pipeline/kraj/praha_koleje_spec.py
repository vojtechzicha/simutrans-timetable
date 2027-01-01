"""Writes sheets/praha-koleje.json, the page "Praha: trams, trolleybuses, metro, ferries" (output "Praha trams and trolleybuses.html").

    python3 -I -B kraj/praha_koleje_stops.py   (first: the stop lists)
    RAIL_YEAR=2027 RAIL_PART=kraj/data/praha-koleje_rail.json python3 -I -B kraj/praha-koleje_rail.py   (S34)
    python3 kraj/praha_koleje_spec.py && python3 kraj/build.py praha-koleje && (cd kraj && python3 check.py praha-koleje) && python3 -I -B kraj/praha_koleje_check.py
    (check.py only from inside kraj/ and without -I; it skips the adapter cards, so praha_koleje_check.py is the real check)

Cards, all drawn by adapters/praha-koleje.py in their register places: the tram cards of the Prague tram sheet as rebuilt in the working
folder (state 2026-12-22: the closure Nákladové nádraží Žižkov – Ohrada ended on 18 Dec 2026, praha README "Change state 2026-12-22"),
the replacement bus X25, the 5 cards of the Prague trolleybus sheet (13 Dec state); and S34, the plan's one train (structure.json key
1034), a new card from data/praha-koleje_rail.json.
The tram cards are listed from the working-folder sheet, not from the repo index, which keeps the 12 Oct cards (l9-10, l10-9, x16, l30,
l37, nX9) until the next pnpm sync. The deleted lines' cards (x30, x37) are not drawn: they are entries of In the game.

In the game: the change list against the game as the owner built it, i.e. the 12 Oct tram cards whose text hashes equal the owner's
marks. They are read from the repo's published sheet while its cards still carry those hashes and kept in data/praha-koleje_game.json
(after the sync the published sheet is the new one). Each card is compared with its card now: route, entries (old → new Every / Offset
/ Also at), trams in / out by fleet number, where each comes from or goes. No save export has the tram lines, so the list compares
cards. A card as built whose game line still has offsets counted from midnight (every 8; game read from a live snapshot of 19 Dec 2026,
data/tram-save-2026-12-19.json) gets one entry: each timed entry old -> new (tram_count.py; owner, 19 Dec 2026).
The entries also go to data/praha-koleje_chg.json for the change box on a built card that changed.
Sections: this page's own lists (in the game, to check, network state, left out) and the source sheets' own sections, as they are
(Prague look kept by a copy of their stylesheet, scoped to div.pks)."""
import html, json, os, re
import build as b
HERE = b.HERE
TRAM, TROL = 'prague-tram-peak-fleet', 'prague-trolleybus-peak-fleet'
T, R = b.src(TRAM), b.src(TROL)
PSTATE = json.load(open(os.path.join(b.PIPE, 'praha', 'states', '2026-12-22.json'), encoding='utf-8'))
CH = PSTATE['changes']
E = lambda s: html.escape(str(s), quote=True)

def num(lab):
    m = re.match(r'\D*(\d+)', lab); return int(m.group(1)) if m else 999

# ---------------------------------------------------------------------------------------------------------------- cards
def lc_cards(h):
    """{card id: article} of a Prague tram sheet: line cards, deleted lines (x…) and bus cards (n…); depot cards are 'dc', not read"""
    return {m.group(1): b.element(h, m.start(), 'article') for m in re.finditer(r'<article class="lc[^"]*" id="([^"]+)"', h)}
lab_of = lambda h: b.text_of(re.search(r'<span class="lb[^"]*">([\s\S]*?)</span>', h).group(1))
WF = lc_cards(T.html)
tram = sorted([dict(id=k, label=lab_of(h)) for k, h in WF.items() if not k.startswith(('x', 'n'))], key=lambda l: (num(l['label']), l['label']))
nad = [dict(id=k, label=lab_of(h)) for k, h in WF.items() if k.startswith('nX')]
trol = b.IDX[TROL]['lines']
XL = [l['id'] for l in nad]                 # ['nX25']: X9 ended with the closure
# X25 is on Praha: buses too (prague-bus-lines-check lX25), as the same real trips; its buses are counted there.
NAD_ON_PAGE = True
BUSPAGE = os.path.join(b.ROOT, 'Praha buses.html')

def bus_cards(path):
    """{card id: (counted vehicle ids, label)} of a working-folder per-kraj page"""
    h = open(path, encoding='utf-8').read(); out = {}
    for m in re.finditer(r'<article\b[^>]*>', h):
        a = b.element(h, m.start(), 'article'); cid = re.search(r'\bid="([^"]+)"', m.group(0)).group(1); used = set()
        for lm in re.finditer(r'<li class="v([^"]*)"', a):
            if 'spare' in lm.group(1) or 'out' in lm.group(1).split(): continue
            used.update(re.findall(r'data-v="([^"]+)"', b.element(a, lm.start(), 'li')))
        lab = re.search(r'<a class="badge[^"]*"[^>]*>([\s\S]*?)</a>', a); out[cid] = (used, b.text_of(lab.group(1)) if lab else cid)
        NEED[cid] = int(re.search(r'<div class="cnt"><b>(\d+)</b>', a).group(1)) if re.search(r'<div class="cnt"><b>(\d+)</b>', a) else None
    return out
def counted(h):
    out = set()
    for tr in re.findall(r'<tr class="([^"]*)"><td class="k">([\s\S]*?)</tr>', h):
        if 'spare' in tr[0].split() or 'out' in tr[0].split(): continue
        out.update(re.findall(r'data-v="([^"]+)"', tr[1]))
    return out
NEED = {}
BUS = bus_cards(BUSPAGE)
NX = {cid: NEED['l' + cid[1:]] for cid in XL}      # the bus counts of Praha: buses (another target's page: rebuild this one after it)
SHARED = {}       # nX25 -> [(bus page card label, [vehicles counted on both])], the X card itself first
for cid in XL:
    twin = 'l' + cid[1:]; mine = counted(T.article(cid)); assert twin in BUS, twin
    SHARED[cid] = sorted(((lab, sorted(mine & v)) for k, (v, lab) in BUS.items() if mine & v), key=lambda x: (x[0] != BUS[twin][1], x[0]))
def sched(h):
    """{first stop of the entry: (Every, Offset, Also at)} of a card's schedule table (tram sheet 'st' or bus page 'st2')"""
    out = {}
    for tr in re.findall(r'<tr>(<td>[\s\S]*?)</tr>', re.search(r'<table class="st2?">[\s\S]*?</table>', h).group(0)):
        c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
        if len(c) < 5: continue
        v = [b.text_of(re.sub(r'<small[\s\S]*?</small>', '', x)) for x in c[1:4]]
        out[b.text_of(c[0].split('<span class="arr">')[0])] = tuple(v)
    return out
BUSHTML = open(BUSPAGE, encoding='utf-8').read()
def bus_article(cid):
    m = re.search(rf'<article\b[^>]*\bid="{cid}"', BUSHTML); return b.element(BUSHTML, m.start(), 'article')
XCHG = {}         # nX25 -> (buses out, buses in, value differences), this card against its Praha: buses card
for cid in XL:
    twin = 'l' + cid[1:]; mine, theirs = counted(T.article(cid)), BUS[twin][0]
    a_, z_ = sched(T.article(cid)), sched(bus_article(twin)); assert set(a_) == set(z_), (cid, a_, z_)
    XCHG[cid] = (sorted(mine - theirs), sorted(theirs - mine), [(k, a_[k], z_[k]) for k in sorted(a_) if a_[k] != z_[k]])
def bus_desc(cid, v):
    """'3681 (Kačerov, SOR NB 12)' from the Praha: buses card"""
    a_ = bus_article(cid); m = re.search(rf'<li class="v[^"]*"[^>]*>[\s\S]*?data-v="{v}"', a_)
    li = b.text_of(b.element(a_, a_.rfind('<li class="v', 0, m.end()), 'li'))
    d = re.match(rf'\s*{v}\s*·\s*([^·]+?)\s+((?:SOR|Iveco|Solaris|Mercedes|Karosa|Irisbus|SKD|Škoda)[^·]*?)\s*·', li)
    return f'{v} ({d.group(1)}, {d.group(2)})' if d else v
def vals_txt(cid):
    d = XCHG[cid][2]
    if d: return 'values: ' + '; '.join(f'{k}: Every {x[0]} → {y[0]}, Offset {x[1]} → {y[1]}, Also at {x[2]} → {y[2]}' for k, x, y in d)
    v = set(sched(T.article(cid)).values()); e, o, a_ = next(iter(v))     # compares the two cards: no save export holds these game lines
    return ('values the same on both cards (Every ' + e + ', Offset ' + o + ('' if a_ == '—' else ', Also at ' + a_) + (' at both ends' if len(sched(T.article(cid))) > 1 else '')
            + ')') if len(v) == 1 else 'values the same on both cards'
def shared_txt(cid):
    return '; '.join(f'{", ".join(v)} on {lab}' for lab, v in SHARED[cid])
NOTES = {
    'nX25': [f'<b>Build X25 from its card on Praha: buses</b> ({NX.get("nX25")} buses on its card), not from this one: both cards are the same trips. '
             'X25 is a 16-min circle from Palmovka every 4 (Tue 15 Dec 2026); this card’s 4 buses would have to leave Palmovka the minute they arrive, any turn there '
             'makes it 5. Its buses are counted on Praha: buses, not here: ' + (shared_txt('nX25') if 'nX25' in SHARED else '') + '. What to type: In the game, at the top.'],
    'l13': ['On Tue 22 Dec 2026 PID runs 13 Olšanské hřbitovy – Náměstí Bratří Synků (via Pod Karlovem, Nuselské schody), not to Zvonařka: works at Zvonařka '
            'since 2 Nov 2026, until further notice. This card keeps the route to Zvonařka.'],
}
NOT_COUNTED = {cid: dict(head='buses counted here', sched=f'{n_} buses on its card on Praha: buses, counted there',
                         list='{n} buses of the tram sheet, counted on Praha: buses, not here') for cid, n_ in NX.items()}
def c(slug, l): return ['%praha-koleje', l['id'], {'src': slug, **({'notes': NOTES[l['id']]} if l['id'] in NOTES else {}),
                                                   **({'not_counted': NOT_COUNTED[l['id']]} if l['id'] in NOT_COUNTED else {})}]
groups = [
    dict(id='tram', label='Trams', title='Trams', mode='tram', cards=[c(TRAM, l) for l in tram]),
    dict(id='trol', label='Trolleybuses', title='Trolleybuses', mode='trolley', cards=[c(TROL, l) for l in trol]),
    dict(id='nad', label='Buses', title='Tram replacement bus', mode='bus', cards=[c(TRAM, l) for l in nad],
         sub='X25, the long-term replacement for trams over Libeňský most, buses of Mon 12 Oct. Build it from its card on Praha: buses: the same trips, '
             'with the buses the timetable needs. Its buses are counted there, not here.'),
    dict(id='rail', label='Trains', title='Trains', mode='rail', cards=[['@praha-koleje_rail', 's34', {}]]),
]
if not NAD_ON_PAGE or not nad: groups = [g for g in groups if g['id'] != 'nad']

# ---------------------------------------------------------------------------------------------------------------- the game as built, and the change list
REPO_SHEET = os.path.join(b.REPO, 'public', 'sheets', TRAM + '.html')
GAMEF = os.path.join(HERE, 'data', 'praha-koleje_game.json')
MARKS = (b.REG.get(TRAM) or {}).get('lines', {})

def card_facts(h):
    """what a Prague tram sheet card says the game runs: label, routes, entries (typed values and real minutes), counted trams"""
    hd = re.search(r'<header>([\s\S]*?)</header>', h).group(1)
    routes = [b.text_of(re.search(r'<b>([\s\S]*?)</b>', r).group(1)) for r in re.findall(r'<li>([\s\S]*?)</li>', b.inner('ul', hd, 'routes'))]
    rows = []; t = re.search(r'<table class="st">([\s\S]*?)</table>', h)
    if t:
        hdr = [b.text_of(x) for x in re.findall(r'<th[^>]*>([\s\S]*?)</th>', t.group(1))]; ix = {k: i for i, k in enumerate(hdr)}
        sv = lambda x: b.text_of(re.sub(r'<small[\s\S]*?</small>', '', x))
        rl = lambda x: (re.search(r'<small class="real">real ([^<]*)</small>', x) or [None, ''])[1]
        for a, tr in re.findall(r'<tr([^>]*)>([\s\S]*?)</tr>', re.search(r'<tbody>([\s\S]*?)</tbody>', t.group(1)).group(1)):
            cc = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
            if len(cc) < 5: continue
            o, d = [x.strip() for x in b.text_of(re.split(r'<span class="lp', cc[ix['Terminus entry']], maxsplit=1)[0]).split('→')]
            rows.append(dict(line=b.text_of(cc[ix['Line']]) if 'Line' in ix else '', o=o, d=d, every=sv(cc[ix['Departure every']]),
                             offset=sv(cc[ix['Offset']]), real=rl(cc[ix['Offset']]), also=sv(cc[ix['Also at']]), also_real=rl(cc[ix['Also at']])))
    veh = {}
    for cl, tr in re.findall(r'<tr class="([^"]*)">(<td class="k">[\s\S]*?)</tr>', h):
        cc = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
        flags = [b.text_of(x) for x in re.findall(r'<span class="flag[^"]*">([\s\S]*?)</span>', cc[2])] if len(cc) > 2 else []
        if {'spare', 'out'} & set(cl.split()) or 'not counted' in flags: continue
        units = [b.element(cc[1], m.start(), 'div') for m in re.finditer(r'<div class="unit[^"]*">', cc[1])]
        if not units: continue
        u = units[-1]      # the tram at 16:00 (the last after a swap)
        veh[re.search(r'data-v="([^"]+)"', u).group(1)] = dict(course=b.text_of(re.sub(r'<span[\s\S]*?</span>', '', cc[0])),
                                                               depot=b.text_of(b.inner('span', u, 'dp')).lstrip('· '))
    n = b.text_of(re.search(r'<div class="cnt"><b>([\s\S]*?)</b>', h).group(1))
    return dict(label=lab_of(h), routes=routes, rows=rows, veh=veh, n=n, hash=b.thash(h))

def game_cards():
    """the cards the owner built: the published sheet while every marked card still has its marked hash, else the frozen copy"""
    if os.path.exists(REPO_SHEET) and MARKS:
        rc = lc_cards(open(REPO_SHEET, encoding='utf-8').read())
        if all(k in rc and b.thash(rc[k]) == m['hash'] for k, m in MARKS.items()):
            g = {k: card_facts(rc[k]) for k in MARKS}
            json.dump(dict(_doc='The Prague tram cards as the owner built them (their text hashes equal the marks in data/built.json): '
                                'written by praha_koleje_spec.py from the repo sheet while it still has them; read back after the sync.',
                           sheet=TRAM, cards=g), open(GAMEF, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            return g
    return json.load(open(GAMEF, encoding='utf-8'))['cards']
GAME = game_cards()
NEWF = {k: card_facts(h) for k, h in WF.items()}
SUCC = {'l9-10': 'l9', 'l10-9': 'l10', 'x16': 'l16'}       # a card of the game -> its card now (the same Simutrans line, or line 16 again)
PRED = {v: k for k, v in SUCC.items()}
old_at = {v: k for k, f in GAME.items() for v in f['veh'] if not k.startswith('n')}
new_at = {v: k for k, f in NEWF.items() for v in f['veh'] if not k.startswith(('n', 'x'))}
GROUP_OF = {'l' + G.replace('/', '-'): G for G in CH['lines']}       # card id -> the line in the state's change block
OLDSTOPS = json.load(open(os.path.join(HERE, 'data', 'praha-koleje_game_stops.json'), encoding='utf-8'))['cards']    # frozen 18 Dec 2026
NEWSTOPS = json.load(open(os.path.join(HERE, 'data', 'praha-koleje_stops.json'), encoding='utf-8'))
def stop_set(legs):
    out = []
    for g in legs:
        for x in g['stops']:
            if x not in out: out.append(x)
    return out
# X9's game line 100009 also had 3681 if the owner followed Praha: buses (its X9 card of 17 Dec counted 6 buses: the 5 of the 21 Nov screenshot + 3681)
X9_EXTRA = ['3681']
sp_ = lambda v: v.replace('+', ' + ')

def row_txt(r, flat=False):
    real = (f', real {r["real"]}' if flat else f' (real {r["real"]})') if r['real'] and r['real'] != r['offset'] else ''
    return (f'Every {r["every"]}, Offset {r["offset"]}' + real
            + (f', Also at {r["also"]}' if r['also'] not in ('—', '') else ''))
def row_diff(a, z):
    """old → new of one entry: only what changes, or the values that stay"""
    out = []
    if a['every'] != z['every']: out.append(f'Every {a["every"]} → {z["every"]}')
    if a['offset'] != z['offset']: out.append(f'Offset {a["offset"]} → {z["offset"]}' + (f' (real {a["real"] or a["offset"]} → {z["real"] or z["offset"]})' if a['real'] or z['real'] else ''))
    if a['also'] != z['also']: out.append(f'Also at {a["also"]} → {z["also"]}')
    return ', '.join(out)
def pair_rows(old, new):
    pairs, used = [], set()
    for nr in new:
        k = next((i for i, r in enumerate(old) if i not in used and (r['o'], r['d']) == (nr['o'], nr['d'])), None)
        if k is None: k = next((i for i, r in enumerate(old) if i not in used and r['o'] == nr['o']), None)
        if k is None: k = next((i for i, r in enumerate(old) if i not in used and r['d'] == nr['d']), None)
        if k is not None: used.add(k)
        pairs.append((old[k] if k is not None else None, nr))
    return pairs, [r for i, r in enumerate(old) if i not in used]
def lab_line(cid, facts):
    return facts[cid]['label'].split(' ')[0] if cid in facts else cid
def where(v, at, facts, word):
    k = at.get(v)
    return f'{word} the depot' if k is None else f'{word} {lab_line(k, facts)}'
def grouped(vs, fn):
    """'from 30: 8515 + 8227, 8452 + 8383; from the depot: 8757 + 8547'"""
    by = {}
    for v in vs: by.setdefault(fn(v), []).append(v)
    return '; '.join(f'{k}: {", ".join(sp_(x) for x in by[k])}' for k in sorted(by, key=lambda k: (k.endswith('depot'), num(k.split(' ')[-1]))))
def course_of(v, f): return f['veh'][v]['course']

import tram_count as TC
def card_set(r):
    """a card row's typed values, sorted (Offset + Also at)"""
    return sorted(int(x) for x in re.findall(r'\d+', r['offset'] + ' ' + (r['also'] if r['also'] not in ('—', '') else '')))
def card_rows(z):
    """tram_count rows of a card: (departure stop, Every, typed values, real minutes)"""
    return [(r['o'], int(r['every']), card_set(r), sorted(int(x) for x in re.findall(r'\d+', (r['real'] or r['offset']) + ' ' + (r['also_real'] or (r['also'] if r['also'] not in ('—', '') else '')))))
            for r in z['rows'] if r['every'].isdigit()]
ENTRIES = {}     # card id -> (head html, [li text]); deleted cards keyed by their old id
STATUS = {}      # card id -> 'route' / 'values' / 'trams' / 'text' (nothing to type) / 'new' / 'deleted'
for k, z in NEWF.items():
    if k.startswith(('x', 'n')): continue
    ok = PRED.get(k, k); a = GAME.get(ok)
    if a is None: continue                       # not in the game as a card the owner built
    items = []; G = GROUP_OF.get(k); cl = CH['lines'].get(G, {}) if G else {}
    pairs, gone = pair_rows(a['rows'], z['rows'])
    if ok.startswith('x'):        # the line was deleted in the game: build it again
        items.append(f'build Simutrans line {z["label"]} again: {cl.get("new_route", " / ".join(z["routes"]))}, stops as listed on the card')
        items += [f'{r["o"]} → {r["d"]}: {row_txt(r)}' for _, r in pairs]
    else:
        if cl.get('old_route') or cl.get('new_route'):
            so, sn = stop_set(OLDSTOPS.get(ok, [])), stop_set(NEWSTOPS.get(k, []))
            items.append(f'route: {cl.get("old_route", "")} → {cl.get("new_route", "")}, stops in order as listed on the card')
            if so and sn:
                if [x for x in so if x not in sn]: items.append('stops out: ' + ', '.join(x for x in so if x not in sn))
                if [x for x in sn if x not in so]: items.append('stops in: ' + ', '.join(x for x in sn if x not in so))
        vi = len(items)                           # the entry values start here (tram_count may replace them)
        for r0, r in pairs:
            if r0 is None: items.append(f'{r["o"]} → {r["d"]}: new entry, {row_txt(r)}'); continue
            dd = row_diff(r0, r)
            if r0['o'] != r['o']:
                items.append(f'{r["o"]} → {r["d"]}: new entry, {row_txt(r)}; it replaces {r0["o"]} → {r0["d"]} (was {row_txt(r0, True)})')
            elif r0['d'] != r['d']:
                items.append(f'{r["o"]} → {r["d"]} (was to {r0["d"]}): ' + (dd if dd else f'values stay: {row_txt(r)}'))
            elif dd: items.append(f'{r["o"]} → {r["d"]}: {dd}')
        for r0 in gone: items.append(f'{r0["o"]} → {r0["d"]}: delete the entry')
    # the game against the card (tram_count.py, live snapshot of 19 Dec 2026): a line still counted from midnight gets every timed entry
    # old -> new instead of the card's value changes (only where the route stays); a line already counted from 01:00 gets each entry that
    # differs from the card (7 at Lehovec, a no-loop terminus in the owner's game)
    # (16, deleted for the closure, is still in the game as 100016, counted from midnight: its item says how to retype it)
    si = TC.shift_item(TC.game_lines('1000', num(z['label'])), card_rows(z))
    if si and si[0] == 'midnight' and not ok.startswith('x') and not (cl.get('old_route') or cl.get('new_route')) and ok == k: items[vi:] = [si[1]]
    elif si and (si[0] == 'fix' or ok.startswith('x')): items.append(si[1] if si[0] == 'fix' else 'if your game still has it: ' + si[1])
    ins = sorted(set(z['veh']) - set(a['veh'])); outs = sorted(set(a['veh']) - set(z['veh']))
    if ins: items.append(f'trams in ({len(ins)}), ' + grouped(ins, lambda v: where(v, old_at, GAME, 'from')))
    if outs: items.append(f'trams out ({len(outs)}), ' + grouped(outs, lambda v: where(v, new_at, NEWF, 'to')))
    if ins or outs or ok.startswith('x'): items.append(f'{z["n"]} trams on the line')
    if not items:
        if z['hash'] == a['hash']: continue      # unchanged card: no entry
        items.append('nothing to type: only the note of 12 Oct left the card; values and trams are as in your game')
        STATUS[k] = 'text'
    else: STATUS[k] = 'new' if ok.startswith('x') else 'route' if cl.get('old_route') else 'values'
    anchor = f'<span id="chg-{ok}"></span>' if ok != k else ''
    was = f' (your Simutrans line {a["label"].split(" ")[0]}, the card {a["label"]} until now)' if ok != k and not ok.startswith('x') else (' (deleted for the closure)' if ok.startswith('x') else '')
    ENTRIES[k] = (f'{anchor}<a href="#{k}"><b>{E(z["label"])}</b></a>{E(was)}', items)
for ok, a in GAME.items():          # cards of the game with no card now: deleted lines, and X9
    if ok in SUCC or ok in NEWF: continue
    if ok.startswith('n'):
        bx = sorted(a['veh'])
        ENTRIES[ok] = (f'<b>{E(a["label"])}</b>, your game line 100009 (no save is checked for it)', [
            'ended with the closure on 18 Dec 2026: delete the game line (the same line as X9 on Praha: buses)',
            f'buses out ({len(bx)}), to the depot: {", ".join(bx)}' + (f'; also {", ".join(X9_EXTRA)} if you added it from Praha: buses' if X9_EXTRA else '')])
        STATUS[ok] = 'deleted'; continue
    outs = sorted(a['veh'])
    ENTRIES[ok] = (f'<b>{E(a["label"])}</b> ({E(" / ".join(a["routes"]))})', [
        f'delete Simutrans line {a["label"]}: the closure line ended on 18 Dec 2026',
        f'its trams ({len(outs)}), ' + grouped(outs, lambda v: where(v, new_at, NEWF, 'to'))])
    STATUS[ok] = 'deleted'
# 23 (owner, 1 Jan 2027): on its real route, against the game of 1 Jan 2027 (data/tram-save-2027-01-01-l23.json), not the 12 Oct card
G23 = json.load(open(os.path.join(HERE, 'data', 'tram-save-2027-01-01-l23.json'), encoding='utf-8')); e23 = G23['entries']
hold = e23[0]; kr = next(e for e in e23 if e['halt'] == 'Královka' and e['every']); zk = next(r for r in NEWF['l23']['rows'] if r['o'] == 'Královka')
assert hold['halt'] == 'Těšnov' and hold['stop_type'] == 5 and e23[1]['halt'] == 'Bílá labuť' and e23[-1]['halt'] == 'Bílá labuť' and e23[-1]['stop_type'] == 2
ENTRIES['l23'] = (f'<a href="#l23"><b>{E(NEWF["l23"]["label"])}</b></a>, round via Vltavská instead of the Těšnov loop: do this before you build 35', [
    f'Těšnov, Hold, Every {hold["every"]}, Offset {hold["offsets"][0]}: delete the entry',
    'Bílá labuť after it, towards Masarykovo nádraží: delete the entry',
    'Bílá labuť coming from Masarykovo nádraží: All off → normal stop, no time',
    'after it add: Těšnov, Štvanice, Vltavská, Strossmayerovo náměstí (the stops of 12 towards Sídliště Barrandov), Nábřeží Kapitána Jaroše, Dlouhá třída, Náměstí Republiky (the stops of 26 towards Nádraží Hostivař); then Masarykovo nádraží and on as now',
    f'Královka → Bílá labuť: Every {kr["every"]} → {zk["every"]}, Offset {kr["offsets"][0]} → {zk["offset"]} (real {zk["real"]})',
    f'the same {NEWF["l23"]["n"]} trams'])
STATUS['l23'] = 'route'; assert int(NEWF['l23']['n']) == G23['trams']
def chg_ul(items): return '<ul>' + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ul>'
ORDER = ['l23'] + [l['id'] for l in tram if l['id'] != 'l23'] + sorted((k for k in ENTRIES if k not in NEWF), key=lambda k: (k.startswith('n'), num(GAME[k]['label'])))
TRAM_LIST = ''.join(f'<li id="chg-{k}">{ENTRIES[k][0]}{chg_ul(ENTRIES[k][1])}</li>' for k in ORDER if k in ENTRIES)
json.dump({k: dict(ul=chg_ul(v[1]), pred=PRED.get(k, k)) for k, v in ENTRIES.items()}, open(os.path.join(HERE, 'data', 'praha-koleje_chg.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
GONE_IDS = sorted(k for k in MARKS if k not in WF)              # register marks left with no card (for the coordinator)
NOMARK = sorted(k for k in WF if k not in MARKS and not k.startswith('x'))

# ---------------------------------------------------------------------------------------------------------------- the Prague stylesheet, scoped
def scoped(css, pre='.pks'):
    css = re.sub(r'/\*[\s\S]*?\*/', '', css); out = []; i = 0
    SKIP = re.compile(r'^(\*|html|body|h1|h2|h3|h1,h2,h3|p|a|header\.top|\.controls|\.nav\b|\.dnav|input|#hits|\.stats|\.stat\b|\.eyebrow|\.lede)')
    while True:
        j = css.find('{', i)
        if j < 0: break
        sel = css[i:j].strip()
        if sel.startswith('@'):
            d = 1; k = j + 1
            while d: d += {'{': 1, '}': -1}.get(css[k], 0); k += 1
            body = css[j + 1:k - 1]
            if sel.startswith('@media') and 'prefers-color-scheme' in sel:
                v = re.search(r':root:not\(\[data-theme="light"\]\)\s*\{([\s\S]*?)\}', body)
                if v: out.append(f'{sel}{{:root:not([data-theme="light"]) {pre}{{{vars_(v.group(1))}}}}}')
            elif sel.startswith('@media'):
                s_ = scoped(body, pre)
                if s_: out.append(f'{sel}{{{s_}}}')
            i = k; continue
        k = css.find('}', j); decl = css[j + 1:k]; i = k + 1
        if sel.startswith(':root'):
            v = vars_(decl)
            if v: out.append(f'{":root[data-theme=" + chr(34) + "dark" + chr(34) + "] " if "dark" in sel else ""}{pre}{{{v}}}')
            continue
        keep = [f'{pre} {x.strip()}' for x in sel.split(',') if x.strip() and not SKIP.match(x.strip())]
        if keep: out.append(','.join(keep) + '{' + decl + '}')
    return '\n'.join(out)
def vars_(decl):
    """the Prague sheets' own colours (vehicle classes, info, bad, NAD); the page's base colours stay the PID ones"""
    return ';'.join(f'{k}:{v}' for k, v in re.findall(r'(--[\w-]+)\s*:\s*([^;]+)', decl) if re.match(r'--(u|ut|uk|info|bad|nad)', k))
CSS = '\n'.join(re.findall(r'<style[^>]*>([\s\S]*?)</style>', T.html)) + '\n' + '\n'.join(re.findall(r'<style[^>]*>([\s\S]*?)</style>', R.html))
STYLE = ('<style>' + scoped(CSS) + '\n.pks{margin-top:8px}.pks .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,520px),1fr));gap:14px}'
         '\nli.v.out{border-style:dashed;border-color:var(--rule2)}li.v.out .addn{color:var(--warn)}</style>')

# Carried sections are word for word except these named edits (each must match exactly once); praha_koleje_check.py reads them from
# data/praha-koleje_edits.json and compares the source with them applied.
EDITS = {
    'pak-tram': [['tram that joins this line (green row)', 'tram that joins this line'],
                 ['tram taken out of service (red row)', 'tram taken out of service (dashed grey frame)']],
}
def h2sec(src, start_rx, new_id, title=None):
    """a source sheet section: from its <h2> to the next <h2>, <script> or </main>, ids made unique, EDITS[new_id] applied"""
    m = re.search(start_rx, src.html); e = re.search(r'<h2\b|<script|</main>', src.html[m.end():])
    h = src.html[m.start():m.end() + (e.start() if e else 0)]
    h = re.sub(r'^<h2[^>]*>([\s\S]*?)</h2>', lambda x: f'<h2 id="{new_id}">{title or x.group(1)}</h2>', h, count=1)
    for a, z in EDITS.get(new_id, []):
        assert h.count(a) == 1 or (a == '</h2>' and h.startswith(f'<h2 id="{new_id}">')), (new_id, a, h.count(a))
        h = h.replace(a, z, 1)
    return f'<div class="pks">{h}</div>'
json.dump(EDITS, open(os.path.join(HERE, 'data', 'praha-koleje_edits.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------------------------------------------------------- page sections
chg = re.search(r'<ul class="chg">([\s\S]*?)</ul></li></ul>', R.html).group(0)     # the trolleybus sheet's change list, entries chg-l51 / chg-l53
chg_items = re.findall(r'<li id="chg-[^"]+">[\s\S]*?</ul></li>', chg)
assert len(chg_items) == 2, chg_items
rail = json.load(open(os.path.join(HERE, 'data', 'praha-koleje_rail.json'), encoding='utf-8'))
nm_rail = rail['not_modelled_html']
def buses_txt(cid, twin, vs): return ', '.join(bus_desc(twin, v) if v not in counted(T.article(cid)) else v for v in vs)
XLIST = ''
if 'nX25' in XL:
    o25, i25, _ = XCHG['nX25']; N25 = NX['nX25']
    XLIST = ('<li id="chg-nX25"><a href="#nX25"><b>X25</b></a>, to its card on Praha: buses (no save is checked for it)<ul>'
             '<li>if your game has X25 as on Praha: buses: nothing to type</li>'
             f'<li>if it has X25 as on this card: {vals_txt("nX25")}'
             + (f'; buses out: {", ".join(o25)}' if o25 else '') + (f'; buses in: {buses_txt("nX25", "lX25", i25)}; {N25} buses on the line' if i25 else '') + '</li>'
             '<li>if it has no X25: build it from its card on Praha: buses</li></ul></li>')
LEAVE = [(k, v) for k, a in GAME.items() if not k.startswith('n') for v in a['veh'] if new_at.get(v) != SUCC.get(k, k)]
n_moves = sum(1 for k, v in LEAVE if v in new_at); n_depot = sum(1 for k, v in LEAVE if v not in new_at)
n_back = sum(1 for k, z in NEWF.items() if not k.startswith(('n', 'x')) and PRED.get(k, k) in GAME for v in z['veh'] if v not in old_at)
TO_CHECK = ''.join(f'<li>{E(x)}</li>' for x in CH.get('to_check', []))
SECTIONS = [
    dict(id='chg', nav='In the game', place='top', html=STYLE +
         '<h2 id="chg">In the game</h2><p class="sub"><b>New on 1 January 2027: 23</b>, listed first, against your game of that day. The rest of the list is from December. Trams: the closure Nákladové nádraží Žižkov – Ohrada ended on 18 December 2026. '
         'Lines 7, 9, 10 and 11 return to their routes, 16 runs again, 30 and 37 go; the trams that moved for the closure go back to their lines of 27 September '
         f'({n_moves} trams change line, {n_depot} go to the depot, {n_back} come back from it). Listed against the tram cards as you built them. '
         'Most built tram lines also move their offsets to the 01:00 count: your game, checked on 19 December 2026, still counts them from midnight. '
         'Trolleybuses: two changes for 13 December, against the save of 2 December 2026, 19:49. S34: in your save as Os071 [S34]. '
         '<b>X25</b> is the same trips as its card on Praha: buses, which has more buses: one game line, built from there.</p>'
         '<style>ul.chg{margin:0 0 8px;padding-left:20px;max-width:900px}ul.chg>li{margin:6px 0;padding:4px 8px;border-radius:6px}ul.chg>li:target{background:var(--warn-soft)}ul.chg ul{margin:2px 0 0;padding-left:20px}</style>'
         '<ul class="chg">' + TRAM_LIST + ''.join(chg_items) +
         '<li id="chg-t-s34"><a href="#t-s34"><b>S34</b></a><ul><li>Praha-Čakovice → Praha Masarykovo nádraží: Offset 20 → 16 (Leave up to 15 stays)</li></ul></li>'
         + XLIST +
         '</ul>'),
    dict(id='tocheck', nav='To check', place='top', html=
         '<h2 id="tocheck">To check</h2><ul class="sub" style="padding-left:20px">' + TO_CHECK +
         '<li><b>Metro C</b> (Metro, below): the table sends 25 trains an hour from Letňany (every 12, 5 slots) and 22.5 from Háje (every 8, 3 slots), and ends at different rates '
         'do not run in the game. Option: both ends Every 5, Offset 1, Also at 4 (24 an hour, like B). On Tue 15 Dec 2026, 15:00–17:00, 21 of Letňany’s 46 departures and '
         '21 of Háje’s 41 are on these minutes; every slot has a real departure within 1 min at Letňany and within 2 min at Háje.</li>'
         '</ul>'),
    dict(id='network', nav='Network state', place='top', html=
         '<h2 id="network">Network state</h2><ul class="sub" style="padding-left:20px">'
         '<li><b>Trams:</b> the network from Sat 19 Dec 2026, after the closure Nákladové nádraží Žižkov – Ohrada. 7, 9, 10, 11, 16 23 and the new 35 on the timetable of Tue 22 Dec (23 and 35 have the same trips from 4 January 2027); '
         'the other lines keep their cards of 20 Oct (the same values on 22 Dec, except what To check lists). Trams of Fri 25 Sep, as in your game.</li>'
         '<li><b>X25:</b> timetable of Tue 22 Dec, the same departures as on its card; buses of Mon 12 Oct.</li>'
         '<li><b>Trolleybuses:</b> 51 and 53 on the timetable of 13 Dec 2026 (Tue 15 Dec), trolleybuses seen on Tue 3 Nov; 52, 58 and 59 on that of Tue 29 Sep, with the same trips on 22 Dec, trolleybuses of Fri 25 Sep. '
         'On Mon 21 and Tue 22 Dec 53 runs every 10 in the afternoon instead of about every 7.5 (a timetable for those two days, then the holiday timetable, also every 10; '
         'bus 143 to Strahov has fewer trips the same days); the card keeps 15 Dec. 51, 52, 58 and 59 are unchanged.</li>'
         '<li><b>Metro and ferries:</b> timetable of Tue 20 Oct; the 16:00 departures of A, B, C, P1 and P2 are the same in December. Metro trains recorded on Fri 25 Sep. P4, P5 and P6 are summer lines and do not run in December.</li>'
         '<li><b>S34:</b> timetable of 11–15 Jan 2027, trains as in your save.</li></ul>'),
    dict(id='leftout', nav='Left out', html=
         '<h2 id="leftout">Left out</h2><ul class="sub" style="padding-left:20px">'
         + ''.join(f'<li><b>Tram {E(x.split(" ", 1)[0])}</b> {E(x.split(" ", 1)[1])}</li>' for x in CH.get('not_modelled', [])) +
         '<li><b>Night trams 90–99:</b> no service in the afternoon.</li>'
         '<li><b>Tram 42</b> (nostalgic, museum cars): not running on Tue 22 Dec; its cars are listed below.</li>'
         '<li><b>275</b> (Sídliště Čakovice – Náměstí Jiřího Berana): a bus line, 5 trips on Tue 15 Dec 2026 (two buses at 07:32, then 12:20, 13:15 and 14:05), none 15:00–17:00. '
         'Its stops are on Praha: buses.</li>'
         '<li><b>232</b> (Smíchovské nádraží – Na Knížecí): a bus line, on Praha: buses.</li>'
         '<li><b>X9:</b> the replacement bus of the closure, gone from 19 Dec (see In the game).</li>'
         '<li><b>Petřín funicular</b> (Újezd – Petřín, every 10 in the afternoon, 4 min): not planned for any sheet yet. Nebozízek and Petřín have no other line.</li>'
         '<li><b>Short workings and depot runs</b> of each line: on its card, under “Not modelled”.</li>'
         + nm_rail + '</ul>'),
    dict(id='metro', nav='Metro', html=h2sec(T, r'<h2 id="metro">', 'metro')),
    dict(id='ferry', nav='Ferries', html=h2sec(T, r'<h2 id="ferry">', 'ferry')),
    dict(id='trolnet', nav='Trolleybus network', html=h2sec(R, r'<h2 id="network">', 'trolnet', 'Trolleybus network at the peak')),
    dict(id='fleet-tram', nav='Fleet: trams', html=h2sec(T, r'<h2>Fleet by line</h2>', 'fleet-tram', 'Fleet by line: trams')),
    dict(id='fleet-trol', nav='Fleet: trolleybuses', html=h2sec(R, r'<h2>Fleet by line</h2>', 'fleet-trol', 'Fleet by line: trolleybuses')),
    dict(id='pak-tram', nav='Pak objects: trams', html=h2sec(T, r'<h2 id="pak">', 'pak-tram', 'Pak128 objects: trams')),
    dict(id='pak-trol', nav='Pak objects: trolleybuses', html=h2sec(R, r'<h2 id="pak">', 'pak-trol', 'Pak128 objects: trolleybuses')),
    dict(id='dep-tram', nav='Depots: trams', html=h2sec(T, r'<h2 id="depots">', 'dep-tram', 'Depots: trams')),
    dict(id='dep-trol', nav='Garages: trolleybuses', html=h2sec(R, r'<h2 id="depots">', 'dep-trol', 'Garages: trolleybuses')),
    dict(id='line42', nav='Line 42', html=h2sec(T, r'<h2>Nostalgic line 42</h2>', 'line42')),
    dict(id='notcounted', nav='Not counted', html=h2sec(T, r'<h2 id="notcounted">', 'notcounted')),
]
n_tram = sum(int(re.search(r'<div class="cnt"><b>(\d+)</b>', T.article(l['id'])).group(1)) for l in tram)
n_trol = sum(int(re.search(r'<div class="cnt"><b>(\d+)</b>', R.article(l['id'])).group(1)) for l in trol)
spec = dict(
    page_title='Praha: trams, trolleybuses, metro, ferries', output='Praha trams and trolleybuses.html', title='Praha: trams, trolleybuses, metro, ferries',
    slug='praha-koleje',
    eyebrow='Hlavní město Praha · okres Hlavní město Praha · city sheet · trams from Saturday 19 Dec 2026, timetable of Tuesday 22 Dec',
    lede=(f'The trams, trolleybuses, {"tram replacement bus X25, " if NAD_ON_PAGE and nad else ""}metro, ferries and the S34 train of Praha in the afternoon peak; each card lists its stops in the order to build them. '
          'Trams on the network after the Žižkov closure (timetable of Tue 22 Dec 2026), trolleybuses on that of Tue 15 Dec, metro and ferries on that of Tue 20 Oct, S34 on January 2027; '
          'the vehicle days are under Network state.'),
    stats=[[str(n_tram), 'trams needed'], [str(n_trol), 'trolleybuses needed']],
    how=['<b>Typing the values.</b> Scheduling tab of the departure entry, calendar on. Offsets count from 01:00. Tram loops are set 1 min early, with the real minute under each value; '
         'stubs, the Zvonařka triangle and through stops keep the timetable minute. Every trolleybus and bus terminus is a turn: 1 min early. Trains: real minute minus 60, mod the interval.',
         '<b>Vehicles:</b> green frame = recorded on the line (also a tram that comes back to it), dashed orange = designed, dashed grey = leaves the line (see In the game), dimmed = not needed or not counted. '
         '<b>Stops:</b> each card’s own timetable day; bold = timed.',
         '<b>Line badges:</b> pale = not built, full = built, orange frame = changed since you built it. Metro and ferries are tables, not cards.'],
    groups=groups, sections=SECTIONS)
json.dump(spec, open(os.path.join(HERE, 'sheets', 'praha-koleje.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('sheets/praha-koleje.json:', {g['id']: len(g['cards']) for g in groups}, 'trams', n_tram, 'trolleybuses', n_trol)
print('In the game, trams:', {k: STATUS[k] for k in ORDER if k in STATUS})
print('register marks with no card now:', GONE_IDS, '· cards with no mark:', NOMARK)

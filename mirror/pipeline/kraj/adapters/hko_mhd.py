"""The Havířov / Karviná / Orlová town-line cards on the per-kraj pages (Havířov: adapters/havirov.py; Karvinsko: adapters/karvinsko.py).

Source: the town sheet's 15 Dec 2026 state (pipeline/havirov-karvina-orlova, HKO_STATE=2026-12-15, written to
states/Havirov-Karvina-Orlova Bus Vypravenost 2026-12-15.html; the published sheet of 20 Oct in the working folder is not touched) for the
timetable rows, variant tables and notes; the published sheet (20 Oct) for the buses, which stay where they were (no newer poll): a card whose
Simutrans lines kept their names keeps its buses as they are; a card whose lines were joined takes the buses of the lines it joins (MOVE),
the extra ones parked. Stops to build: data/hko_mhd_stops.json (../hko_mhd_stops.py). Each card keeps its place in the register:
data-src="havirov-karvina-orlova-bus-vypravenost#<card>"; the sheet is not in the register yet, so every line counts as built and every
change is on the page's "In the game" list (changes())."""
import html, json, os, re
import build as b
E = lambda s: html.escape(str(s), quote=True)
SRC = 'havirov-karvina-orlova-bus-vypravenost'
NEWF = os.path.join(b.PIPE, 'havirov-karvina-orlova', 'states', 'Havirov-Karvina-Orlova Bus Vypravenost 2026-12-15.html')
NEW = open(NEWF, encoding='utf-8').read()
STOPS = json.load(open(os.path.join(b.HERE, 'data', 'hko_mhd_stops.json'), encoding='utf-8'))
ROSTER = json.load(open(os.path.join(b.PIPE, 'havirov-karvina-orlova', 'data', 'derived', '2026-12-15', 'roster.json'), encoding='utf-8'))

def old(cid): return b.src(SRC).article(cid)
def new(cid):
    m = re.search(rf'<article\b[^>]*\bid="{re.escape(cid)}"[^>]*>', NEW)
    return b.element(NEW, m.start(), 'article') if m else None

def _bake():
    import sys
    f = sys._getframe(2)
    while f is not None and 'reg' not in f.f_locals: f = f.f_back
    if f is not None and isinstance(f.f_locals['reg'], dict): f.f_locals['reg'].setdefault(SRC, b.REG.get(SRC))

# ------------------------------------------------------------------ buses
def groups(a):
    """[(Simutrans line name or None, need, [li of the counted buses])] and the not-needed li, in card order"""
    out = []; spare = []
    for m in re.finditer(r'<p class="brsub">([\s\S]*?)</p>\s*<ul class="vs">', a):
        t = b.text_of(m.group(1)); nm = re.match(r'Simutrans line (.+?):', t)
        need = re.search(r'(\d+) needed', t)
        ul = b.element(a, m.end() - len('<ul class="vs">'), 'ul')
        lis = [b.element(ul, x.start(), 'li') for x in re.finditer(r'<li class="v', ul)]
        out.append((nm.group(1) if nm else None, int(need.group(1)) if need else len(lis), lis))
    for d in re.findall(r'<details class="nn">[\s\S]*?</details>', a):
        spare += [b.element(d, x.start(), 'li') for x in re.finditer(r'<li class="v', d)]
    return out, spare

# card -> {new Simutrans line: [(old card, old line name or None for a one-line card, first, last)]}
MOVE = {
    'l401': {'401 + 405 + 406': [('l401', '401', 0, 9), ('l401', '401B', 0, 9), ('l405', None, 0, 9), ('l406', None, 0, 9)]},
    'l402': {'402 + 404': [('l402', None, 0, 9), ('l404', None, 0, 2)], '402B': [('l402', '402B', 0, 9)]},
    'l412': {'412 + 404': [('l412', None, 0, 2)], '404 + 412': [('l412', None, 2, 9), ('l404', None, 2, 9)]},
    'l514': {'514': [('l514', None, 0, 9)], '514 Ráj': []},
}
def new_lines(a):
    """[(name, need)] of a new-state card, from the state's roster (names as the pipeline gives them: 04_roster sl_name)"""
    L = re.search(r'\bid="l(\d+)"', a).group(1); B = ROSTER['branches'][L]['branches']
    auto = [x for x in B if not x.get('name')]
    return [(x.get('name') or (f"{L}{'ABCDEF'[auto.index(x)]}" if len(auto) > 1 else L), x['need']) for x in B]

def buses(cid, a_new):
    """vehicle blocks of the card: the old card's buses per Simutrans line (or as MOVE says), parked extras listed"""
    nl = new_lines(a_new); used = 0; h = ''; park = []
    og = {}
    for c in {c for v in MOVE.get(cid, {}).values() for c, *_ in v} | {cid}:
        g, sp = groups(old(c)); og[c] = (g, sp)
    if cid not in MOVE:
        g, sp = og[cid]
        for (nm, need, lis), (n2, need2) in zip(g, nl):
            assert len(lis) == need2, (cid, nm, len(lis), need2)
            h += f'<p class="brsub">Buses on {E(n2 or b.text_of(re.search(r"<span class=.badge.>([^<]*)", a_new).group(1)))} · {need2} needed</p><ul class="vs">{"".join(lis)}</ul>'
            used += len(lis)
        spare = sp
    else:
        pool_used = set(); spare = []
        for c in og: spare += og[c][1]
        for n2, need2 in nl:
            src = MOVE[cid][n2]; got = []
            for c, nm, i0, i1 in src:
                g = og[c][0]; grp = next(x for x in g if (x[0] or None) == nm) if nm else g[0]
                for x in grp[2][i0:i1]:
                    v = re.search(r'data-v="([^"]+)"', x).group(1)
                    if v in pool_used: continue
                    pool_used.add(v); got.append((c, x))
            keep, extra = got[:need2], got[need2:]
            park += extra
            li = ''.join(x for _, x in keep)
            if len(keep) < need2:
                li += ''.join(f'<li class="v added"><div class="num">to come</div><div class="vt">one more bus for this line: no bus of the sheet of 20 Oct is free for it (the coordinator picks it)</div></li>' for _ in range(need2 - len(keep)))
            h += f'<p class="brsub">Buses on {E(n2)} · {need2} needed (from ' + ', '.join(sorted({c[1:] for c, _ in keep})) + ')</p>' + f'<ul class="vs">{li}</ul>'
            used += need2
        # buses of the joined cards left over: parked
        for c in og:
            for nm, need, lis in og[c][0]:
                for x in lis:
                    v = re.search(r'data-v="([^"]+)"', x).group(1)
                    if v not in pool_used: pool_used.add(v); park.append((c, x))
        if park:
            pk = ''
            for c, x in park:
                x = re.sub(r'<li class="v( [a-z]+)?">', '<li class="v spare">', x, count=1)
                pk += x[:-5] + f'<div class="vt">not needed from 15 Dec: park it (it was on {E(c[1:])})</div></li>'
            h += f'<p class="brsub">Not needed now ({len(park)})</p><ul class="vs">{pk}</ul>'
    if spare: h += f'<details class="nn"><summary>{len(spare)} more, not needed (as on the sheet of 20 Oct)</summary><ul class="vs">{"".join(spare)}</ul></details>'
    return h, sum(k for _, k in nl)

# ------------------------------------------------------------------ stops
def stops_html(legs):
    if not legs: return ''
    li = ''; notes = []
    for i, g in enumerate(legs):
        nx = legs[(i + 1) % len(legs)]; last = g['stops'][-1]; joins = nx['stops'][0] == last and (i + 1 < len(legs) or g['to'] == legs[0]['fr'])
        seq = g['stops'][:-1] if joins else g['stops']
        for j, z in enumerate(seq):
            end = j == len(seq) - 1 and not joins and len(legs) > 1
            num = f' <small>(numbered {E(g["line"])} from here)</small>' if j == 0 and len({x['line'] for x in legs}) > 1 and legs[i - 1]['line'] != g['line'] else ''
            li += f'<li>{("<b>" + E(z) + "</b>") if j == 0 and not g.get("untimed") else E(z)}{num}{" <small>(everyone gets off)</small>" if end else ""}</li>'
        for o in g.get('other', []):
            bit = ([f'skip {", ".join(o["without"])}'] if o['without'] else []) + ([f'also stop at {", ".join(o["also"])}'] if o['also'] else [])
            if bit: notes.append(f'Not this variant: {g["fr"]} {", ".join(o["times"])}, which {" and ".join(bit)}')
    n = li.count('<li>'); assert n < 256, n
    closed = legs[-1]['to'] == legs[0]['fr'] or b.text_of(legs[0]['fr']) == b.text_of(legs[-1]['stops'][-1])
    return (f'<div class="stops"><h5>Stops to build, in order ({n}) · bold = timed</h5><ol>{li}</ol>' + (f'<p>Then {E(legs[0]["fr"])} again, stop 1.</p>' if closed else '')
            + ''.join(f'<p>{E(x)}.</p>' for x in notes) + '</div>')
def card_stops(cid):
    by = {}
    for g in STOPS.get(cid, []): by.setdefault(g['sim'], []).append(g)
    return ''.join((f'<p class="need"><b>Simutrans line {E(k)}</b></p>' if len(by) > 1 else '') + stops_html(v) for k, v in by.items())

# ------------------------------------------------------------------ typed values and the change list
def rows(a):
    """[(Simutrans line, entry, every, offset, also)] of a card's schedule table"""
    out = []; cur = None
    st = re.search(r'<table class="st2">([\s\S]*?)</table>', a or '')
    if not st: return out
    for tr in re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', st.group(1)):
        if 'colspan' in tr: cur = re.sub(r'[:,].*$', '', b.text_of(tr).replace('Simutrans line ', '')); continue
        c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
        if len(c) < 5: continue
        ent = b.text_of(re.sub(r'<span class=.lp[^>]*>[\s\S]*?</span>', '', c[0]))
        v = lambda x: b.text_of(re.sub(r'<small[\s\S]*?</small>', '', x))
        out.append((cur, ent, v(c[1]), v(c[2]), v(c[3])))
    return out
def fmt(r): return f'Every {r[2]}, Offset {r[3]}' + (f', Also at {r[4]}' if r[4] not in ('—', '') else '')
HAND = {}          # card -> html of the in-game change, for cards whose Simutrans lines were joined or split (set by the page modules)
def change(cid):
    """<ul> of what to type for a card, or '' (old sheet of 20 Oct -> 15 Dec state)"""
    if cid in HAND: return HAND[cid]
    o, n = rows(old(cid)), rows(new(cid))
    if [x[2:] for x in o] == [y[2:] for y in n]: return ''                 # same typed values (the row labels may read differently)
    items = []
    if len(o) == len(n):
        for x, y in zip(o, n):
            if x[2:] != y[2:]: items.append(f'{E(x[1])}: {E(fmt(x))} → <b>{E(fmt(y))}</b>')
    else:
        items.append('Old entries: ' + '; '.join(E(f'{x[1]} {fmt(x)}') for x in o))
        items.append('New entries: ' + '; '.join(E(f'{y[1]} {fmt(y)}') for y in n))
    return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

# ------------------------------------------------------------------ the card
STUB = {}          # card -> (badge, title, note) for a line whose trips are on other cards (set by the page modules)
def card(cid, opt, spec, group):
    _bake()
    mode = group['mode']; data = f'data-src="{E(SRC)}#{E(cid)}" data-hash="HASH"'
    ch = change(cid)
    chg = (f'<div class="lnote"><b>Changed since the sheet of 20 Oct 2026, to type in the game:</b>{ch}</div>' if ch else '')
    if cid in STUB:
        lab, title, note = STUB[cid]
        body = f'<p class="lnote">{note}</p>' + chg
        return b.article(cid, mode, lab, E(title), 'no Simutrans line of its own from 15 Dec 2026', 0, 'buses needed', body, data)
    a = new(cid); assert a, cid
    lab = b.text_of(re.search(r'<span class="badge">([\s\S]*?)</span>', a).group(1))
    title = re.search(r'<h3>([\s\S]*?)</h3>', a).group(1)
    nsl = len(new_lines(a))
    inner = a[a.index('</header>') + len('</header>'):a.rindex('</article>')]
    inner = inner[:inner.index('<p class="brsub">')] if '<p class="brsub">' in inner else inner
    inner = re.sub(r'<details><summary>Stops</summary>[\s\S]*?</details>', '', inner)
    vb, need = buses(cid, a)
    body = chg + inner + card_stops(cid) + ''.join(f'<p class="lnote">{x}</p>' for x in opt.get('notes', [])) + vb
    sub = f'{nsl} Simutrans line{"s" if nsl > 1 else ""} · timetable of 15 Dec 2026 · buses as seen on 20 Oct 2026'
    return b.article(cid, mode, lab, title, sub, need, 'buses needed', body, data)

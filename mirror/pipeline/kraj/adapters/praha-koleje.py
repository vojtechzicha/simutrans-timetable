"""Cards of the Prague tram and trolleybus sheets on the per-kraj page "Praha: trams, trolleybuses, metro, ferries"
(sheets/praha-koleje.json, spec slug "%praha-koleje", written by ../praha_koleje_spec.py).

card(cid, {"src": <sheet slug>, "notes": [...]}) turns one Prague card (class "lc": the tram change sheet of 22 Dec 2026, the trolleybus sheet
of 13 Dec, the replacement-bus card X25) into the PID card look, keeping everything the source card says:
- the "what changed" box, the vehicle mix, the callouts, the battery sections, every schedule row (line, entry, loop / stand note,
  Departure every, Offset with its real minute, Also at, Leave up to, Fit), the depot runs not modelled;
- every vehicle by fleet number with depot, type, length and pak core, its course, flags and note, in the source's groups: trams to change
  (leaving rows are not this line's trams), trams that stay, branch headings; spares and "not counted" ones folded at the end;
- the stops to build, in order, both ways, per Simutrans line (data/praha-koleje_stops.json from ../praha_koleje_stops.py), in place of the
  replacement-bus cards' "PID stops of the main patterns".
The card keeps its source's place in the register: data-src="<sheet>#<card>" and data-hash = the source card's hash as it is in the working
folder (build.thash, the hash tools/lines.mjs gives it), so a built card that did not change shows built; a card the owner built before its
source changed shows changed, with its change box: the trolleybus sheet's own change-list entry (51, 53), or the tram entry of In the game
(data/praha-koleje_chg.json from ../praha_koleje_spec.py; the tram sheet's "What changed" is a table, not a list). The tram cards of
state 2026-12-22 (the Žižkov closure ended) are read from the working-folder sheet: the repo index keeps the 12 Oct cards until the sync. The source sheets' register entries are baked into the page's snapshot (as the Ostrava adapter does)."""
import html, json, os, re, sys
import build as b
E = lambda s: html.escape(str(s), quote=True)
STOPS = json.load(open(os.path.join(b.HERE, 'data', 'praha-koleje_stops.json'), encoding='utf-8'))
TRAMCHG = json.load(open(os.path.join(b.HERE, 'data', 'praha-koleje_chg.json'), encoding='utf-8'))     # the tram change list, from ../praha_koleje_spec.py
TRAM, TROL = 'prague-tram-peak-fleet', 'prague-trolleybus-peak-fleet'
UNIT = {TRAM: 'trams', TROL: 'trolleybuses'}

def _bake(slug):
    f = sys._getframe(2)
    while f is not None and 'reg' not in f.f_locals: f = f.f_back
    if f is not None and isinstance(f.f_locals['reg'], dict): f.f_locals['reg'].setdefault(slug, b.REG.get(slug))

def cls(attrs):
    m = re.search(r'class="([^"]*)"', attrs or ''); return m.group(1).split() if m else []

def kids(h):
    """top-level elements of an html fragment: [(tag, classes, html)]"""
    out = []; i = 0; rx = re.compile(r'<(div|p|h4|details|ul|span|table)\b([^>]*)>')
    while True:
        m = rx.search(h, i)
        if not m: return out
        el = b.element(h, m.start(), m.group(1)); out.append((m.group(1), cls(m.group(2)), el)); i = m.start() + len(el)

def inner(el):
    return el[el.index('>') + 1:el.rindex('<')]

# ---------------------------------------------------------------------------------------------------------------- stops
def stops_html(legs):
    """build.stops_html, with variants that only change the order of stops named as such (as the Ostrava adapter)"""
    if not legs: return ''
    li = ''; notes = []
    for i, g in enumerate(legs):
        nx = legs[(i + 1) % len(legs)]; last = g['stops'][-1]; joins = nx['stops'][0] == last and (i + 1 < len(legs) or g['to'] == legs[0]['fr'])
        seq = g['stops'][:-1] if joins else g['stops']
        for j, z in enumerate(seq):
            end = j == len(seq) - 1 and not joins and len(legs) > 1
            num = f' <small>(numbered {E(g["line"])} from here)</small>' if j == 0 and len({x['line'] for x in legs}) > 1 and (i == 0 or legs[i - 1]['line'] != g['line']) else ''      # stop 1 always has its number (owner, 28 Dec 2026)
            li += f'<li>{("<b>" + E(z) + "</b>") if j == 0 and not g.get('untimed') else E(z)}{num}{" <small>(everyone gets off)</small>" if end else ""}</li>'
        for o in g.get('other', []):
            bit = ([f'skip {", ".join(o["without"])}'] if o['without'] else []) + ([f'also stop at {", ".join(o["also"])}'] if o['also'] else []) \
                + ([f'stop at {" and ".join(f"{y} before {x}" for x, y in o["order"])}'] if o.get('order') else [])
            if bit: notes.append(f'Not this variant: {g["fr"]} {", ".join(o["times"])}, which {" and ".join(bit)}')
    n = li.count('<li>'); closed = legs[-1]['to'] == legs[0]['fr'] or legs[-1]['stops'][-1] == legs[0]['stops'][0]
    return (f'<div class="stops"><h5>Stops to build, in order ({n}) · bold = timed</h5><ol>{li}</ol>' + (f'<p>Then {E(legs[0]["stops"][0])} again, stop 1.</p>' if closed else '')
            + ''.join(f'<p>{E(x)}.</p>' for x in notes) + '</div>')

def card_stops(cid):
    by = {}
    for g in STOPS.get(cid, []): by.setdefault(g['sim'], []).append(g)
    return ''.join((f'<p class="need"><b>Simutrans line {E(k)}</b></p>' if len(by) > 1 else '') + stops_html(b.chain(v)) for k, v in by.items())

# ---------------------------------------------------------------------------------------------------------------- blocks
def sched_table(t):
    """table.st -> st2: Entry | Every | Offset | Also at | Leave up to | Fit; heading rows (52A / 52B) kept as heading rows"""
    hd = [b.text_of(x) for x in re.findall(r'<th[^>]*>([\s\S]*?)</th>', t)]; ix = {k: i for i, k in enumerate(hd)}
    out = ''
    for a, tr in re.findall(r'<tr([^>]*)>([\s\S]*?)</tr>', re.search(r'<tbody>([\s\S]*?)</tbody>', t).group(1)):
        if 'slh' in cls(a):
            out += f'<tr class="brh"><td colspan="6">{re.search(r"<td[^>]*>([\s\S]*?)</td>", tr).group(1).replace("<small>", "<br><small>")}</td></tr>'; continue
        c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
        ent = c[ix['Terminus entry']]
        lps = [b.text_of(re.sub(r'<small>', ' · ', x)) for x in re.findall(r'<span class="lp[^"]*">([\s\S]*?)</span>', ent)]
        head = re.split(r'<span class="lp', ent, maxsplit=1)[0]
        ln = f'<b>{E(b.text_of(c[ix["Line"]]))}</b> ' if 'Line' in ix else ''
        out += (f'<tr><td>{ln}{head}' + (f'<br><small>{E(" · ".join(lps))}</small>' if lps else '') + '</td>'
                f'<td class="n sv">{c[ix["Departure every"]]}</td><td class="n sv">{c[ix["Offset"]]}</td><td class="sv">{c[ix["Also at"]]}</td>'
                f'<td class="sv">{c[ix["Leave up to"]]}</td><td class="fit">{c[ix["Fit"]]}</td></tr>')
    return ('<div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th>'
            f'<th>Leave up to</th><th>Fit</th></tr></thead><tbody>{out}</tbody></table></div>')

def unit_html(u):
    v = re.search(r'<span class="veh" data-v="([^"]*)">([\s\S]*?)</span>(?=<span class="vt">)', u)
    num = b.text_of(re.sub(r'<span class="dp">[\s\S]*?</span>', '', v.group(2))); dp = b.text_of(b.inner('span', v.group(2), 'dp'))
    vt = b.inner('span', u, 'vt'); pk = re.search(r'<span class="pk">([\s\S]*?)</span>\s*$', u.strip()) or re.search(r'<span class="pk">([\s\S]*)</span>', u)
    return (f'<span class="num veh" data-v="{E(v.group(1))}"><b>{E(num)}</b> {E(dp)}</span><span class="vt">{vt}</span>'
            f'<span class="pak">{pk.group(1) if pk else ""}</span>')

def veh_li(tr_cls, c, nc=False):
    """one vehicle row -> (li html, kind) with kind used / out / spare (nc: the card counts no bus, every row is shown dimmed)"""
    units = [b.element(c[1], m.start(), 'div') for m in re.finditer(r'<div class="unit[^"]*">', c[1])]
    flags = [b.text_of(x) for x in re.findall(r'<span class="flag[^"]*">([\s\S]*?)</span>', c[2])]
    rest = b.text_of(re.sub(r'<span class="flag[^"]*">[\s\S]*?</span>', ' ', c[2]))
    kind = 'spare' if nc or 'spare' in tr_cls or 'not counted' in flags else 'out' if 'out' in tr_cls else 'used'
    k = {'spare': 'v spare', 'out': 'v out'}.get(kind) or ('v added' if 'designed' in flags else 'v seen')
    body = '<span class="addn" style="color:var(--muted)">then</span>'.join(unit_html(u) for u in units)
    note = ' · '.join(x for x in [f'course {b.text_of(c[0])}' if b.text_of(c[0]) else ''] + flags + [rest] if x)
    return f'<li class="{k}">{body}<span class="addn"{"" if kind == "out" else " style=" + chr(34) + "color:var(--ink2)" + chr(34)}>{E(note)}</span></li>', kind

def veh_lists(tables, unit, nc=None):
    """[(heading html, table html)] -> the card's vehicle lists, spares at the end (nc: the card counts none of them; nc is the summary text)"""
    out = ''; spare = []; spare_head = []
    for head, t in tables:
        cur = []; hh = head
        def flush():
            nonlocal out, cur, hh
            if cur: out += (f'<p class="brsub">{hh}</p>' if hh else '') + f'<ul class="vs">{"".join(cur)}</ul>'
            elif hh: spare_head.append(hh)       # a heading whose rows are all spares (52: "Not needed"): it goes with them
            cur = []; hh = ''
        for a, tr in re.findall(r'<tr([^>]*)>([\s\S]*?)</tr>', re.search(r'<tbody>([\s\S]*?)</tbody>', t).group(1)):
            if 'brh' in cls(a):
                flush(); hh = re.search(r'<td[^>]*>([\s\S]*?)</td>', tr).group(1).replace('<br>', ' · '); continue
            c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
            li, kind = veh_li(cls(a), c, bool(nc))
            (spare if kind == 'spare' else cur).append(li)
        flush()
    if spare: out += (f'<details class="nn"><summary>{E(nc.format(n=len(spare))) if nc else str(len(spare)) + " more, not needed or not counted"}</summary>' + ''.join(f'<p>{x}</p>' for x in spare_head)
                      + f'<ul class="vs">{"".join(spare)}</ul></details>')
    return out

# ---------------------------------------------------------------------------------------------------------------- the card
def card(cid, opt, spec, group):
    slug = opt['src']; s = b.src(slug); _bake(slug)
    # the card's hash as it is in the working folder (build.thash = tools/lines.mjs): the repo index has it only after the next pnpm sync
    h = s.article(cid); hs = b.thash(h); mode = group['mode']
    hd = re.search(r'<header>([\s\S]*?)</header>', h).group(1); body_src = h[h.index('</header>') + len('</header>'):h.rindex('</article>')]
    lab = b.text_of(re.search(r'<span class="lb[^"]*">([\s\S]*?)</span>', hd).group(1))
    n = b.text_of(b.inner('b', b.inner('div', hd, 'cnt'))); unit = b.text_of(b.inner('span', b.inner('div', hd, 'cnt')))
    routes = re.findall(r'<li>([\s\S]*?)</li>', b.inner('ul', hd, 'routes'))
    rt = [(b.text_of(re.search(r'<b>([\s\S]*?)</b>', r).group(1)), b.text_of(b.inner('span', r, 'muted')).lstrip('· ')) for r in routes]
    if len(rt) == 1: title, sub = E(rt[0][0]), E(rt[0][1])
    else: title, sub = '<br>'.join(f'{E(a)} <small style="font-weight:400">{E(c)}</small>' for a, c in rt), ''
    opn = b.text_of(b.inner('span', hd, 'opn'))
    if opn: sub = (sub + '<br>' if sub else '') + E(opn)
    lead = [b.text_of(x) for x in re.findall(r'<span class="(?:flag [^"]*|ck [^"]*)">([\s\S]*?)</span>', hd)]
    need = b.text_of(b.inner('span', hd, 'need'))
    nc = opt.get('not_counted')        # the same trips are a card on another page, which counts the buses (X9 / X25 on Praha: buses)
    body = ''.join(f'<p class="lnote"><b>{E(x)}</b></p>' for x in lead)
    tables = []; head = ''
    for tag, cl, el in kids(body_src):
        if tag == 'div' and 'chg' in cl:
            ck = b.text_of(b.inner('span', el, 'ck')); rr = b.inner('div', el, 'rr')
            was = b.text_of(b.inner('span', rr, 'was')) if rr else ''      # a new line (16 back) has no old route
            body += f'<p class="lnote"><b>{E(ck)}</b>' + (f': {(E(was) + " → ") if was else ""}<b>{E(b.text_of(re.search(r"<b>([\s\S]*?)</b>", rr).group(1)))}</b>' if rr else '') + '</p>'
            body += ''.join(f'<p class="lnote">{x}</p>' for x in re.findall(r'<p[^>]*>([\s\S]*?)</p>', el))
        elif tag == 'div' and 'mix' in cl:
            body += '<p class="lnote">' + E(' · '.join(b.text_of(x) for x in re.findall(r'<span class="mx[^"]*">([\s\S]*?)</span>', el))) + '</p>'
        elif tag == 'p' and 'callout' in cl:
            body += f'<p class="lnote">{inner(el)}</p>'
        elif tag == 'div' and 'bat' in cl:
            t = re.search(r'<table>[\s\S]*?</table>', el).group(0).replace('<table>', '<table class="st2">')
            t = re.sub(r'<span class="bar">[\s\S]*?</span>', '', t)
            body += f'<div class="sched"><h4>{E(b.text_of(b.inner("h4", el)))}</h4><div class="tw0">{t}</div></div>'
        elif tag == 'div' and 'sch' in cl:
            lpn = re.findall(r'<p class="lpn">([\s\S]*?)</p>', el)
            nm = re.search(r'<details class="nm">[\s\S]*?</details>', el)
            body += (f'<div class="sched"><h4>{E(b.text_of(b.inner("h4", el)))} · ' + (E(nc['sched']) if nc else f'{E(n)} {E(unit)} needed') + '</h4>' + ''.join(f'<p class="lnote" style="padding:4px 0">{x}</p>' for x in lpn)
                     + sched_table(re.search(r'<table class="st">[\s\S]*?</table>', el).group(0)) + (f'<p class="need" style="margin:6px 0 0">{E(need)}</p>' if need else '')
                     + (nm.group(0) if nm else '') + card_stops(cid) + '</div>')
        elif tag == 'h4':
            head = E(b.text_of(inner(el)))
        elif tag == 'div' and re.search(r'<table class="ct">', el):
            tables.append((head, re.search(r'<table class="ct">[\s\S]*?</table>', el).group(0))); head = ''
        elif tag == 'details' and 'stay' in cl:
            tables.append((E(b.text_of(b.inner('summary', el))), re.search(r'<table class="ct">[\s\S]*?</table>', el).group(0)))
        elif tag == 'details' and 'stops' in cl:
            pass       # "PID stops of the main patterns": replaced by the stops to build, under the schedule
        elif tag == 'ul':
            body += ''.join(f'<p class="lnote">{x}</p>' for x in re.findall(r'<li>([\s\S]*?)</li>', el))
        else:
            raise SystemExit(f'{cid}: block not read: {tag} {cl}')
    if 'class="stops"' not in body and STOPS.get(cid): body += card_stops(cid)
    body += ''.join(f'<p class="lnote">{x}</p>' for x in opt.get('notes', []))
    body += veh_lists(tables, UNIT[slug], nc['list'] if nc else None)
    # a tram card that continues another card of the game (l9 the circle l9-10, l10 the circle l10-9, l16 the deleted x16) points at that card:
    # build.own_register turns this into data-from, and the repo's carry-kraj-marks.mjs carries the owner's mark from it (as changed since)
    data = f'data-src="{E(slug)}#{E(TRAMCHG.get(cid, {}).get("pred", cid) if slug == TRAM else cid)}" data-hash="{E(hs)}"'
    art = b.article(cid, mode, lab, title, sub, '0' if nc else n, nc['head'] if nc else f'{unit} needed', body, data)
    ch = b._CHG.setdefault(slug, b.change_items(slug)).get(cid) if slug == TROL else None
    if slug == TRAM and cid in TRAMCHG:      # the card's tram entry of In the game (the change against the cards the owner built): shown as long as
        ch = TRAMCHG[cid]['ul']               # the entry exists, so the card's text does not depend on the marks
    if ch: art = art.replace('</header>', f'</header><!--chg--><div class="chgbox"><p>Changed since you built it. To type:</p>{ch}</div><!--/chg-->', 1)
    return art

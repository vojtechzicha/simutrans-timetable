"""Cards of the Brno tram and trolleybus sheets on the per-kraj page "Brno: trams, trolleybuses" (sheets/brno-koleje.json, spec slug
"%brno-koleje", written by ../brno_koleje_spec.py).

card(cid, {"src": <source sheet slug>, "state": <html of the 15 Dec state, relative to pipeline/>, "notes": [...]}) draws one card of the
state of 15 Dec 2026 (../brno/states/2026-12-15.json, ../brno-trolleybus/states/2026-12-15.json; their renders stay inside the pipeline
folders) in the PID card look, keeping everything the state's card and schedule say:
- per Simutrans line of the card (5 and 5S, 8 and 8S, 25 + 26 …): every schedule row (entry → next terminus, loop / as-line note,
  Departure every, Offset with its real minute, Also at, Leave up to, the fit), the line's notes, its need, and its stops to build in
  order, both ways (data/brno-koleje_stops.json from ../brno_koleje_stops.py);
- every vehicle by fleet number (coupled sets as A + B) with depot, type, length and pak core, its kurz and note, under its Simutrans
  line; the ones not needed folded at the end.
The card keeps its source card's place in the register: data-src="<source sheet>#<card id>". data-hash is the source card's hash
(build.thash = tools/lines.mjs) where the 15 Dec card says the same as the published one (all 11 tram cards: the timetable of 13 Dec
has the same afternoon trips), else the 15 Dec card's own hash, so a card the owner built that changed would show changed.
The source sheets' register entries are baked into the page's snapshot (as the Praha and Ostrava adapters do)."""
import html, json, os, re, sys
import build as b
E = lambda s: html.escape(str(s), quote=True)
STOPS = json.load(open(os.path.join(b.HERE, 'data', 'brno-koleje_stops.json'), encoding='utf-8'))
_H = {}

def _bake(slug):
    f = sys._getframe(2)
    while f is not None and 'reg' not in f.f_locals: f = f.f_back
    if f is not None and isinstance(f.f_locals['reg'], dict): f.f_locals['reg'].setdefault(slug, b.REG.get(slug))

def state_html(rel):
    if rel not in _H: _H[rel] = open(os.path.join(b.PIPE, rel), encoding='utf-8').read()
    return _H[rel]

def state_article(rel, cid):
    h = state_html(rel); m = re.search(rf'<article class="card" id="{re.escape(cid)}">', h)
    return b.element(h, m.start(), 'article')

def schedule(rel):
    """{Simutrans line id: dict(route, rows=[cells], notes=[html], need=html)} from the state's schedule table"""
    key = rel + '#sched'
    if key in _H: return _H[key]
    h = state_html(rel); h = h[h.index('<h2 id="schedule">'):]; t = re.search(r'<table class="sched">([\s\S]*?)</table>', h).group(1)
    out = {}; cur = None
    for tr in re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', t)[1:]:
        cells = re.findall(r'<td([^>]*)>([\s\S]*?)</td>', tr)
        if cells and 'class="sl"' in cells[0][0]:
            sid = b.text_of(re.search(r'<span class="badge">([\s\S]*?)</span>', cells[0][1]).group(1))
            route = re.sub(r'^(?:\+ \d+ )+', '', b.text_of((re.findall(r'<small>([\s\S]*?)</small>', cells[0][1]) or [''])[0]))   # 25+26: "+ 26 Osová …
            cur = out.setdefault(sid, dict(route=route, rows=[], notes=[], need=cells[-1][1])); cells = cells[1:-1]
        if len(cells) == 2 and 'colspan' in cells[1][0]: cur['notes'].append(cells[1][1]); continue
        cur['rows'].append([c[1] for c in cells])
    _H[key] = out; return out

def count_shift(rel, sims):
    """the card's 01:00 change-list item where the game still counts its offsets from midnight (tram_count.py; Brno 12, every 14), else None"""
    import tram_count as TC
    SC = schedule(rel); rows = []; lines = {}
    for s in sims:
        lines.update(TC.game_lines('6000', int(re.match(r'\d+', s).group(0))))
        for c in SC[s]['rows']:
            ev = b.text_of(c[1]); txt = lambda x: b.text_of(re.sub(r'<small[\s\S]*?</small>', '', x))
            real = lambda x: ' '.join(re.findall(r'real ([^<]*)</small>', x)) or txt(x)
            if ev.isdigit(): rows.append((b.text_of(re.search(r'<b>([\s\S]*?)</b>', c[0]).group(1)), int(ev),
                                          sorted(int(x) for x in re.findall(r'\d+', txt(c[2]) + ' ' + txt(c[3]))),
                                          sorted(int(x) for x in re.findall(r'\d+', real(c[2]) + ('' if ';' in real(c[2]) else ' ' + real(c[3]))))))
    si = TC.shift_item(lines, rows)
    return si[1] if si else None

def row_html(c):
    """stop entry, every, offset, also at, terminus, leave up to, per hour, match -> Entry | Every | Offset | Also at | Leave up to | Fit"""
    stop = b.text_of(re.search(r'<b>([\s\S]*?)</b>', c[0]).group(1)); to = b.text_of(b.inner('span', c[0], 'muted'))
    to, _, how = to.partition(' · ')
    small = ' · '.join(x for x in [b.text_of(c[4]), how] if x)
    return (f'<tr><td><b>{E(stop)}</b> <span class="arr">→ {E(re.sub(r"^to ", "", to))}</span><br><small>{E(small)}</small></td>'
            f'<td class="n sv">{c[1]}</td><td class="n sv">{c[2]}</td><td class="sv">{c[3]}</td><td class="sv">{c[5]}</td><td class="fit">{c[7]}</td></tr>')

def stops_html(legs):
    """build.stops_html; a one-way line with an empty return (33X) ends like the other open ends: everyone gets off at the last stop,
    then the first stop again"""
    h = b.stops_html(legs)
    if len(legs) == 1 and legs[0]['to'] != legs[0]['fr']:
        i = h.rindex('</li>'); h = h[:i] + ' <small>(everyone gets off)</small>' + h[i:]
        h = h.replace('</ol>', f'</ol><p>Then {E(legs[0]["fr"])} again, stop 1 (empty).</p>', 1)
    return h

def card_stops(cid, sim):
    return stops_html(b.chain([g for g in STOPS.get(cid, []) if g['sim'] == sim]))

def veh_rows(art):
    """[(heading or None, [(tr class, cells)])] from the card's vehicle table; subhead rows start a group"""
    t = re.search(r'<table>([\s\S]*?)</table>', art)
    groups = [[None, []]]
    for a, tr in re.findall(r'<tr([^>]*)>([\s\S]*?)</tr>', t.group(1))[1:]:
        if 'subhead' in a: groups.append([b.text_of(tr), []]); continue
        cells = re.findall(r'<td([^>]*)>([\s\S]*?)</td>', tr)
        if len(cells) == 1: groups[-1][1].append(('note', cells)); continue
        groups[-1][1].append((a, cells))
    return [g for g in groups if g[1]]

def veh_li(a, c):
    cars = re.findall(r'<span(?: class="veh")? data-v="([^"]*)">([\s\S]*?)</span>', c[1][1])
    dep = re.search(r'<span class="?vd"?>([\s\S]*?)</span>', c[1][1])
    flag = re.search(r'<span class="flagmark" title="([^"]*)"', dep.group(1)) if dep else None
    dep = b.text_of(re.sub(r'<span class="flagmark"[^>]*>[\s\S]*?(?:</span>|$)', '', dep.group(1))).replace('◆', '').lstrip('· ').strip() if dep else ''
    if flag: dep += f' ({html.unescape(flag.group(1))})'
    num = ' + '.join(f'<span class="veh" data-v="{E(v)}">{E(b.text_of(n))}</span>' for v, n in cars)
    vt = b.text_of(b.inner('span', c[1][1], 'vt')); vp = b.text_of(b.inner('span', c[1][1], 'vp'))
    note = b.text_of(re.sub(r'<span class="chip[^"]*">[\s\S]*?</span>', ' ', c[2][1])) if len(c) > 2 else ''
    sp = 'spare' in a
    kurz = b.text_of(c[0][1])
    addn = ' · '.join(x for x in [f'kurz {kurz}' if kurz else '', 'not needed' if sp else '', note] if x)
    return (f'<li class="v {"spare" if sp else "seen"}"><span class="num"><b>{num}</b> {E(dep)}</span><span class="vt">{E(vt)}</span>'
            f'<span class="pak">{E(vp)}</span><span class="addn" style="color:var(--ink2)">{E(addn)}</span></li>'), sp

def card(cid, opt, spec, group):
    slug = opt['src']; rel = opt['state']; _bake(slug)
    art = state_article(rel, cid); src_art = b.src(slug).article(cid)
    hs = b.thash(src_art) if b.text_of(src_art) == b.text_of(art) else b.thash(art)
    hd = re.search(r'<header>([\s\S]*?)</header>', art).group(1)
    lab = b.text_of(re.search(r'<span class="badge">([\s\S]*?)</span>', hd).group(1))
    title = E(b.text_of(b.inner('h3', hd)))
    hds = hd + ''.join(re.search(r'<header>([\s\S]*?)</header>', state_article(rel, c2)).group(1) for c2, _ in opt.get('also', []))
    mix = ' · '.join(b.text_of(x) for x in re.findall(r'<span class="tchip">([\s\S]*?)</span>', hds))
    n = b.text_of(b.inner('b', b.inner('div', hd, 'count'))); unit = b.text_of(b.inner('span', b.inner('div', hd, 'count')))
    trol = unit.startswith('trolley')
    mb = re.match(r'(trolleybuses) \+ (\d+) bus(?:es)?$', unit)        # 31: a bus ran one of the trolleybus kurzy and is counted
    if mb: n, unit = str(int(n) + int(mb.group(2))), f'vehicles ({n} trolleybuses + {mb.group(2)} bus)'
    body = ''
    for p in re.findall(r'<p class="pooltext">([\s\S]*?)</p>', art):
        p = re.sub(r'^\s*<span class="chip[^"]*">([\s\S]*?)</span>\s*', r'<b>\1:</b> ', p)
        body += f'<p class="lnote">{p.replace("needed by the timetable cycle", "needed by the typed slots")}</p>'
    for x in re.findall(r'<td colspan="3" class="note[^"]*">([\s\S]*?)</td>', art): body += f'<p class="lnote">{x}</p>'
    # the Simutrans lines of the card, in the state's order
    sims = opt['sims']; SC = schedule(rel); vg = veh_rows(art); per = {}
    if len(sims) > 1 and not opt.get('also'):     # 5 / 5S, 8 / 8S: the vehicle table's subheads name the Simutrans line
        cur = None
        for head, rows in vg:
            if head and not head.startswith('Not needed'): cur = next(s for s in sims if re.match(rf'{re.escape(s)}\b', head))
            for a, c in rows:
                if a == 'note': continue
                li, sp = veh_li(a, c); per.setdefault('spare' if sp or (head or '').startswith('Not needed') else cur, []).append(li)
    else:
        for head, rows in vg:
            for a, c in rows:
                if a == 'note': continue
                li, sp = veh_li(a, c); per.setdefault('spare' if sp else sims[0], []).append(li)
    for cid2, s2 in opt.get('also', []):     # a second Simutrans line typed on this card (33X): its vehicles from its own state card
        art2 = state_article(rel, cid2)
        for head, rows in veh_rows(art2):
            for a, c in rows:
                if a == 'note': continue
                li, sp = veh_li(a, c); per.setdefault('spare' if sp else s2, []).append(li)
    tot = sum(len(per.get(s, [])) for s in sims)
    if opt.get('also'):
        n = str(tot)
    for s in sims:
        g = SC[s]; k = len(per.get(s, []))
        un = 'vehicles' if mb else unit
        body += (f'<div class="sched"><h4>Simutrans line {E(s)} · {E(g["route"])} · {k} {E(un if k != 1 else un[:-1] if un.endswith("s") else un)} needed</h4>'
                 + ''.join(f'<p class="lnote" style="padding:4px 0">{x}</p>' for x in g['notes'])
                 + '<div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Leave up to</th><th>Fit</th></tr></thead><tbody>'
                 + ''.join(row_html(c) for c in g['rows']) + '</tbody></table></div>'
                 + f'<p class="need" style="margin:6px 0 0">{E(b.text_of(g["need"].replace("<br>", " · ")).replace("by timetable cycle", "by the typed slots" if trol else "by timetable cycle"))}</p>'
                 + card_stops(cid, s) + '</div>')
    body += ''.join(f'<p class="lnote">{x}</p>' for x in opt.get('notes', []))
    for s in sims:
        if per.get(s): body += f'<p class="brsub">{"Trolleybuses" if trol else "Trams"} on {E(s)}</p><ul class="vs">{"".join(per[s])}</ul>'
    if per.get('spare'):
        body += f'<details class="nn"><summary>{len(per["spare"])} more, not needed</summary><ul class="vs">{"".join(per["spare"])}</ul></details>'
    data = f'data-src="{E(slug)}#{E(cid)}" data-hash="{E(hs)}"'
    art = b.article(cid, group['mode'], lab, title, E(mix), n, f'{unit} needed', body, data)
    sh = opt.get('chg') or (count_shift(rel, sims) if group['mode'] == 'tram' else None)      # chg: what the January timetable changes in a built line
    if sh: art = art.replace('</header>', f'</header><!--chg--><div class="chgbox"><p>Changed since you built it. To type:</p><ul>{"".join(f"<li>{E(x)}</li>" for x in ([sh] if isinstance(sh, str) else sh))}</ul></div><!--/chg-->', 1)
    return art

"""Cards of the Ostrava tram and trolleybus sheets on the per-kraj page "Ostrava: trams, trolleybuses" (sheets/ostrava-koleje.json,
spec slug "%ostrava-koleje").

The Ostrava cards are already in the card look (header with badge and count) but build.py has no reader for them: as a tram card
city_tram_card() expects the Olomouc layout, and as a bus card they would go in word for word, with no stop list.
- card(cid, {"src": <sheet slug>}) : the source card as it is, its badge made a link, its old "Stops" box replaced by the stops to
  build in order (data/ostrava_koleje_stops.json, from ../ostrava_koleje.py), plus the card's notes in opt["notes"]. It keeps the
  source card's place in the register: data-src="<sheet>#<card>" and data-hash = the source card's hash (as city_tram_card does), so a
  built card that did not change shows as built.
- card(cid, {"circuit": ...}) : a trolleybus circuit of two lines (108 + 109, 103 + 105), drawn from both source cards and
  data/ostrava_koleje_circuits.json. It takes the register place of the game line it is typed into (l108, l103: built) with its own
  hash, so it shows "changed" with its change box; the other line's mark (l109, l105) is merged away. The page's "In the game" list
  says what to type.
build.py bakes the register snapshot (#gamereg) only for the sheets of its own cards; this module adds the source sheets' entries to the
caller's `reg` dict, so the page shows built / changed offline too (on the site /api/built repaints it anyway)."""
import html, json, os, re, sys
import build as b
E = lambda s: html.escape(str(s), quote=True)
D = os.path.join(b.HERE, 'data')
STOPS = json.load(open(os.path.join(D, 'ostrava_koleje_stops.json'), encoding='utf-8'))
CIRC = json.load(open(os.path.join(D, 'ostrava_koleje_circuits.json'), encoding='utf-8'))

def _bake(slug):
    """put the register entry of a source sheet into build()'s `reg` (the dict behind #gamereg)"""
    f = sys._getframe(2)
    while f is not None and 'reg' not in f.f_locals: f = f.f_back
    if f is not None and isinstance(f.f_locals['reg'], dict): f.f_locals['reg'].setdefault(slug, b.REG.get(slug))

def stops_html(legs):
    """build.stops_html, with variants that only change the order of stops named as such"""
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
            bit = ([f'skip {", ".join(o["without"])}'] if o['without'] else []) + ([f'also stop at {", ".join(o["also"])}'] if o['also'] else []) \
                + ([f'stop at {" and ".join(f"{y} before {x}" for x, y in o["order"])}'] if o.get('order') else [])
            if bit: notes.append(f'Not this variant: {g["fr"]} {", ".join(o["times"])}, which {" and ".join(bit)}')
    n = li.count('<li>'); closed = legs[-1]['to'] == legs[0]['fr']
    return (f'<div class="stops"><h5>Stops to build, in order ({n}) · bold = timed</h5><ol>{li}</ol>' + (f'<p>Then {E(legs[0]["fr"])} again, stop 1.</p>' if closed else '')
            + ''.join(f'<p>{E(x)}.</p>' for x in notes) + '</div>')

def card_stops(cid, single=False):
    by = {}
    for g in STOPS.get(cid, []): by.setdefault(g['sim'], []).append(g)
    return ''.join((f'<p class="need"><b>Simutrans line {E(k)}</b></p>' if len(by) > 1 else '') + stops_html(b.chain(v)) for k, v in by.items())

MODE = {'ostrava-tram-vypravenost': 'tram', 'ostrava-trolleybus-vypravenost': 'trolley'}
def head_fix(h, cid, mode, data):
    h = re.sub(r'<article class="card"', f'<article class="card{b.MODE[mode]}" {data}', h, count=1)
    return re.sub(r'<span class="badge">([\s\S]*?)</span>', rf'<a class="badge{b.MODE[mode]}" href="#{cid}">\1</a>', h, count=1)

def sched_div(h):
    m = re.search(r'<div class="sched">', h); return b.element(h, m.start(), 'div')

def card(cid, opt, spec, group):
    if 'circuit' in opt: return circuit(cid, opt)
    slug = opt['src']; s = b.src(slug); _bake(slug)
    h = s.article(cid); hs = s.lines[cid]['hash']
    h = head_fix(h, cid, MODE[slug], f'data-src="{E(slug)}#{E(cid)}" data-hash="{E(hs)}"')
    h = re.sub(r'<details><summary>Stops</summary>[\s\S]*?</details>', '', h, count=1)
    sd = sched_div(h)
    h = h.replace(sd, sd + card_stops(cid) + ''.join(f'<p class="lnote">{x}</p>' for x in opt.get('notes', [])), 1)
    return h

def lis(h, spare):
    """the vehicle <li> of a source card: counted ones (spare=False) or the 'not needed' ones"""
    out = []
    for m in re.finditer(r'<li class="v( [a-z]+)?">', h):
        x = b.element(h, m.start(), 'li'); sp = (m.group(1) or '').strip() == 'spare'
        if sp == spare: out.append(x)
    return out

def circuit(cid, opt):
    C = CIRC[cid]; S = b.src('ostrava-trolleybus-vypravenost'); _bake('ostrava-trolleybus-vypravenost')
    src = {L: S.article('l' + L) for L in C['lines']}
    # timetable rows of both cards, and their schedule rows, in running order
    tt = ''.join(re.findall(r'<tbody>([\s\S]*?)</tbody>', re.search(r'<table class="tt">[\s\S]*?</table>', src[L]).group(0))[0] for L in C['lines'])
    rows = {}
    for L in C['lines']:
        for tr in re.findall(r'<tr>[\s\S]*?</tr>', re.search(r'<table class="st2">[\s\S]*?</table>', src[L]).group(0))[1:]:
            ent = b.text_of(re.search(r'<td>([\s\S]*?)<span', tr).group(1)); fr, to = [x.strip() for x in ent.split('→')]
            rows[(fr, to)] = tr
    sched = ''.join(rows[(r['fr'], r['to'])] for r in C['rows'])
    lab = ' + '.join(C['lines']); title = ' – '.join(E(r['fr']) for r in C['rows']) + ' – ' + E(C['rows'][0]['fr'])
    keep = opt['game_line']; drop = [L for L in C['lines'] if L != keep][0]
    run = ', '.join(f'{rt} min {E(r["fr"])} → {E(r["to"])} ({r["line"]})' for r, rt in zip(C['rows'], C['rts']))
    waits = ', '.join(f'{w} min at {E(C["rows"][(i + 1) % len(C["rows"])]["fr"])}' for i, w in enumerate(C['waits']))
    body = ''.join(f'<p class="lnote">{x}</p>' for x in opt['notes'])
    body += (f'<div class="tw"><table class="tt"><thead><tr><th>From</th><th></th><th>To</th><th class="n">Headway</th><th class="n">Leaves 16:xx</th><th class="n">Runtime</th></tr></thead><tbody>{tt}</tbody></table></div>'
             f'<div class="sched"><h4>Simutrans schedule · one line · loop departures set 1 min early</h4><div class="tw0"><table class="st2"><thead><tr><th>Terminus entry</th><th class="n">Departure every (min)</th><th class="n">Offset (min)</th><th>Also at (min)</th><th class="n">Leave up to</th><th>Fit</th></tr></thead><tbody>'
             f'<tr class=\'brh\'><td colspan=\'6\'>Simutrans line {E(lab)}: typed into game line {E(keep)}; game line {E(drop)} is not needed</td></tr>{sched}</tbody></table></div></div>'
             f'<p class="brsub">{E(lab)} · {C["need"]} needed: one round {C["cycle"]} min on the typed pattern (every 20): {run}; waits {waits} · apart: {" + ".join(str(C["apart"][L]) for L in C["lines"])} = {sum(C["apart"].values())}</p>')
    body += card_stops(cid)
    used = {L: lis(src[L], False) for L in C['lines']}; spare = []
    park = set(map(str, opt['park'])); u2 = []; p2 = []
    vid = lambda x: re.search(r'data-v="([^"]+)"', x).group(1)
    for L in C['lines']:
        for x in used[L]:
            if vid(x) in park:
                x = re.sub(r'<li class="v( [a-z]+)?">', '<li class="v spare">', x, count=1)
                x = re.sub(r'<div class="addn">[\s\S]*?</div>', '', x)
                x = x[:-5] + f'<div class="vt">not needed: park it (it was on {L}; the one line needs one trolleybus fewer)</div></li>'
                p2.append(x)
            else: u2.append(x)
    seen = {vid(x) for x in u2 + p2}
    for L in C['lines']:
        for x in lis(src[L], True):
            if vid(x) not in seen: seen.add(vid(x)); spare.append(x)
    assert len(u2) == C['need'], (cid, len(u2), C['need'])
    body += (f'<p class="brsub">Trolleybuses on {E(lab)}: those of {" and ".join(C["lines"])}, as seen on Tue 29 Sep 2026</p><ul class="vs">{"".join(u2)}</ul>'
             + (f'<p class="brsub">Not needed now</p><ul class="vs">{"".join(p2)}</ul>' if p2 else '')
             + (f'<details class="nn"><summary>{len(spare)} more, not needed (from the two cards)</summary><ul class="vs">{"".join(spare)}</ul></details>' if spare else ''))
    types = {}
    for x in u2:
        t = b.text_of(re.search(r'<div class="vt">([\s\S]*?)</div>', x).group(1)).split(' · ')[0].replace(' battery', ''); types[t] = types.get(t, 0) + 1
    sub = ', '.join(f'{n}× {E(t)}' for t, n in sorted(types.items(), key=lambda kv: -kv[1]))
    # the card takes the register place of the kept game line's old card: built there, so it shows as changed until typed
    data = f'data-src="ostrava-trolleybus-vypravenost#l{E(keep)}" data-hash="HASH"'
    h = b.article(cid, 'trolley', lab, title, sub, C['need'], 'trolleybuses needed', body, data)
    return h.replace('</header>', f'</header><!--chg--><div class="chgbox"><p>Changed since you built it. To type:</p>{opt["chg"]}</div><!--/chg-->', 1)

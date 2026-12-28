"""Cards of the Prague bus sheet (Prague Bus Lines Check.html, pipeline praha-bus, state 2026-12-13 as published) on the per-kraj page
"Praha: buses" (sheets/praha-bus.json, spec slug "%praha-bus"; written by ../praha-bus_spec.py).

- card(cid, {}) : the published card (layout "lc") redrawn in the card look, keeping every piece of it: routes, need, mix, callouts, the
  "In the game" block (game lines, stops match, names to fix), the schedule table cell by cell (entry, every, offset with the real minute,
  also at, leave up to, fit), the "other stop patterns" note, and every course and bus (number, garage, type, length, pak core and
  livery, flags and notes, the "not needed" ones folded). The old box "PID stops of the main patterns" becomes the stops to build, in
  order, per Simutrans line (data/praha-bus_stops.json, from ../praha-bus_stops.py: the variant the row's typed minutes run).
  The card keeps its register place: data-src = the published card, data-hash = its hash (of the card in the working folder, which the
  repo index takes at the next pnpm sync), so built / changed / not built read as there.
  A changed card gets the sheet's own change-list entry as its box ("To type"). A built card with a change this page found (opt "pin":
  104's stops of 15 Dec) gets an open box of its own: the register still shows it built, so the amber box would stay hidden.
- card(cid, {"coach": licence}) : a coach with no card before (data/praha-bus_coaches.json, ../praha-bus_coaches.py), home this page.
build.py bakes the register snapshot only for the sheets of plain cards; _bake() adds the source sheet's entry."""
import html, json, os, re, sys
import build as b
E = lambda s: html.escape(str(s), quote=True)
SLUG = 'prague-bus-lines-check'
STOPS = json.load(open(os.path.join(b.HERE, 'data', 'praha-bus_stops.json'), encoding='utf-8'))
_CO = os.path.join(b.HERE, 'data', 'praha-bus_coaches.json')
COACH = json.load(open(_CO, encoding='utf-8')) if os.path.exists(_CO) else {}

def _bake(slug):
    f = sys._getframe(2)
    while f is not None and 'reg' not in f.f_locals: f = f.f_back
    if f is not None and isinstance(f.f_locals['reg'], dict): f.f_locals['reg'].setdefault(slug, b.REG.get(slug))

# ---------------------------------------------------------------- stops to build
import datetime as _dt
def day_text(d):
    """'20261215' -> 'Tue 15 Dec 2026'"""
    x = _dt.date(int(d[:4]), int(d[4:6]), int(d[6:])); return x.strftime('%a ') + str(x.day) + x.strftime(' %b %Y')

def stops_html(legs, day=None):
    """one Simutrans line's round, numbered in typing order; termini and timing points bold (a timing point with its stand and values);
    where the line number changes it says so; the last stop of a one-way run is All off (the game's stop type); an empty run is named;
    a round that does not end where it starts says how the bus gets back to stop 1; the trips of the leg's direction on another road are named"""
    if not legs: return ''
    li = ''; notes = []; prev = None; multi = len({x['line'] for x in legs if not x.get('empty')} | {x['then'] for x in legs if x.get('then')}) > 1; first = True      # stop 1 always has its number (owner, 28 Dec 2026)
    for i, g in enumerate(legs):
        if g.get('empty'):
            li += f'<li><i>empty run to {E(g["to"])}</i> <small>(no stops)</small></li>'; prev = g['line']; continue
        nx = next((x for x in legs[i + 1:] + legs[:i + 1] if not x.get('empty')), None)
        joins = nx is not None and nx['stops'][0] == g['stops'][-1] and not (i + 1 < len(legs) and legs[i + 1].get('empty'))
        seq = g['stops'][:-1] if joins else g['stops']
        tp = {x['stop']: x for x in g.get('timed', [])}
        for j, z in enumerate(seq):
            end = j == len(seq) - 1 and not joins
            num = f' <small>(numbered {E(g["line"])} from here)</small>' if j == 0 and (multi and first or prev is not None and prev != g['line']) else ''; first = False
            if g.get('join') and z == g['join'] and j > 0: num += f' <small>(the bus runs on as {E(g["then"])} from here)</small>'
            if z in tp and j > 0:
                t = tp[z]; num += f' <small>(timed, stand {E(t["stand"])}: Every {t["every"]}, Offset {t["offset"]}, real minute {E(t["real"])})</small>'
            bold = j == 0 or (z in tp)
            li += f'<li>{("<b>" + E(z) + "</b>") if bold else E(z)}{num}{" <small>(All off)</small>" if end else ""}</li>'
        prev = g.get('then') or g['line']
        oth = [o for o in g.get('other', []) if o['without'] or o['also'] or o.get('order')]
        if oth and g.get('times'): notes.append(f'This variant: from {g["fr"]} {", ".join(g["times"])}')
        for o in oth:
            bit = ([f'skip {", ".join(o["without"])}'] if o['without'] else []) + ([f'also stop at {", ".join(o["also"])}'] if o['also'] else []) \
                + (['stop in another order'] if o.get('order') else [])
            notes.append(f'Not this variant: from {g["fr"]} {", ".join(o["times"])}, which {" and ".join(bit)}')
    n = li.count('<li>'); live = [x for x in legs if not x.get('empty')]
    closed = live[-1]['to'] == live[0]['fr'] or legs[-1].get('empty')
    back = (f'<p>Then {E(live[0]["fr"])} again, stop 1.</p>' if closed else
            f'<p>Then on to {E(live[0]["fr"])} with no stops between, stop 1 again.</p>')
    head = f'Stops to build, in order ({n})' + (f' · timetable of {day_text(day)}' if day else '') + ' · bold = timed'
    return (f'<div class="stops"><h5>{head}</h5><ol>{li}</ol>' + back + ''.join(f'<p>{E(x)}.</p>' for x in notes) + '</div>')

def card_stops(cid):
    S = STOPS.get(cid, [])
    return ''.join((f'<p class="need"><b>Simutrans line {E(x["sim"])}</b></p>' if len(S) > 1 else '') + stops_html(x['legs'], x.get('day')) for x in S)

# ---------------------------------------------------------------- the published card, piece by piece
def sched(a):
    """the schedule table, cell by cell, in the card look"""
    t = re.search(r'<table class="st">[\s\S]*?</table>', a).group(0)
    out = ''
    for m in re.finditer(r'<tr( class="[^"]*")?>([\s\S]*?)</tr>', t):
        cls, tr = m.group(1) or '', m.group(2)
        cells = re.findall(r'<t[dh]([^>]*)>([\s\S]*?)</t[dh]>', tr)
        if '<th' in tr: continue
        if 'slh' in cls: out += f'<tr class="brh"><td colspan="6">{cells[0][1]}</td></tr>'; continue
        if len(cells) == 1: out += f'<tr><td colspan="6" class="fit">{cells[0][1]}</td></tr>'; continue
        c = [x[1] for x in cells]
        ent = c[0].replace('<span class="lp">', '<br><span class="lp">')
        out += (f'<tr><td>{ent}</td><td class="n sv">{c[1]}</td><td class="n sv">{c[2]}</td><td class="sv">{c[3]}</td>'
                f'<td class="sv">{c[4]}</td><td class="fit">{c[5]}</td></tr>')
    return ('<div class="tw0"><table class="st2"><thead><tr><th>Terminus entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th>'
            f'<th>Leave up to</th><th>Fit</th></tr></thead><tbody>{out}</tbody></table></div>')

def vehicles(a, lab):
    """every course of the card as a bus item: counted ones by Simutrans line heading, the others folded as 'not needed'"""
    t = re.search(r'<table class="ct">[\s\S]*?</table>', a)
    if not t: return f'<p class="brsub">Buses on {E(lab)}</p><ul class="vs"></ul>'
    groups = [['', []]]; spare = []
    for m in re.finditer(r'<tr class="([^"]*)">([\s\S]*?)</tr>', t.group(0)):
        cls, tr = m.group(1), m.group(2)
        if cls == 'brh': groups.append([b.inner('td', tr), []]); continue
        k = b.text_of(b.inner('td', tr, 'k')); n = re.search(r'<td class="n">([\s\S]*?)</td>', tr).group(1)
        flags = re.findall(r'<span class="flag ([^"]*)">([\s\S]*?)</span>', n); nt = b.inner('span', n, 'nt')
        units = ''
        for u in re.findall(r'<div class="unit[^"]*">([\s\S]*?)</div>', tr):
            v = re.search(r'<span class="veh" data-v="([^"]*)">([\s\S]*?) <span class="dp">([\s\S]*?)</span></span>', u)
            units += (f'<span class="num veh" data-v="{v.group(1)}"><b>{v.group(2)}</b> {v.group(3)}</span>'
                      f'<span class="vt">{b.inner("span", u, "vt")}</span><span class="pak">{b.inner("span", u, "pk")}</span>')
        fl = ' '.join(f'<span class="flag {c}">{x}</span>' for c, x in flags)
        st = 'spare' if cls == 'sp' else 'added' if any(c == 'ds' for c, _ in flags) else 'seen'
        add = ' · '.join(x for x in ((f'course {E(k)}' if k else ''), fl, nt) if x.strip())
        li = f'<li class="v {st}">{units}' + (f'<span class="addn">{add}</span>' if add else '') + '</li>'
        (spare if cls == 'sp' else groups[-1][1]).append(li)
    out = ''
    for h, lis in groups:
        if not h and not lis: continue
        out += f'<p class="brsub">{h or "Buses on " + E(lab)}</p><ul class="vs">{"".join(lis)}</ul>'
    if spare: out += f'<details class="nn"><summary>{len(spare)} more, not needed</summary><ul class="vs">{"".join(spare)}</ul></details>'
    return out

def card(cid, opt, spec, group):
    if opt.get('coach'): return coach(cid, opt, group)
    # the hash of the card as it is in the working folder (tools/lines.mjs's hash, build.thash): the repo index has it only after the
    # next pnpm sync, and a card the pipeline changed since (318, 17 Dec 2026) must already read as changed against its built mark
    _bake(SLUG); s = b.src(SLUG); a = s.article(cid); hs = b.thash(a)
    lab = b.text_of(b.inner('a', a, 'lb'))
    alias = ''.join(re.findall(r'<span id="[^"]+"></span>', a[:a.find('<header>')]))
    routes = re.findall(r'<li><b>([\s\S]*?)</b>\s*<span class="muted">([\s\S]*?)</span></li>', b.inner('ul', a, 'routes'))
    title = '<br>'.join(r[0] for r in routes)
    op = b.inner('span', a, 'opn'); need = b.inner('span', a, 'need')
    cnts = re.findall(r'<div class="cnt"><b>([\s\S]*?)</b><span>([\s\S]*?)</span></div>', a)
    n = b.text_of(cnts[0][0]); ingame = b.text_of(cnts[1][0]) if len(cnts) > 1 else '–'
    mix = b.inner('div', a, 'mix'); mix = ' '.join(b.text_of(x) for x in re.findall(r'<span class="mx[^"]*">([\s\S]*?)</span>', mix))
    sub = f'{op} · ' + ' · '.join(f'{r[0]} {b.text_of(r[1])}' for r in routes) if len(routes) > 1 else f'{op} {b.text_of(routes[0][1]) if routes else ""}'
    sub = E(b.text_of(sub)) + f' · <span class="ig">in the game: {E(ingame)}</span>' + (f' · {E(mix)}' if mix else '')
    body = f'<p class="need">{need}</p>'
    body += ''.join(f'<p class="lnote{" warn" if "warn" in c else ""}">{x}</p>' for c, x in re.findall(r'<p class="callout ([^"]*)">([\s\S]*?)</p>', a))
    sch = re.search(r'<div class="sch">([\s\S]*?)</div>\s*<details class="stops">', a).group(1)
    lpn = ''.join(f'<p class="lnote">{x}</p>' for x in re.findall(r'<p class="lpn">([\s\S]*?)</p>', sch))
    pats = re.search(r'<details class="pats">[\s\S]*?</details>', sch)
    body += (f'<div class="sched"><h4>Simutrans schedule</h4>{lpn}{sched(a)}{pats.group(0) if pats else ""}{card_stops(cid)}'
             + ''.join(f'<p class="lnote warn">{E(x)}</p>' for x in opt.get('notes', [])) + '</div>')
    g = re.search(r'<div class="game">([\s\S]*?)</div>\s*<div class="sch">', a)
    if g:
        gi = g.group(1).replace('<h4>In the game</h4>', '', 1)
        gls = [b.text_of(x) for x in re.findall(r'<div class="gl">([\s\S]*?)</div>', gi)]
        chips = sorted({b.text_of(x) for x in re.findall(r'<span class="chip [^"]*">([\s\S]*?)</span>', gi)})
        body += f'<details class="game"><summary>In the game: {E(", ".join(x.split(" ")[0] for x in gls))} · {E(", ".join(chips))}</summary>{gi}</details>'
    body += vehicles(a, lab)
    data = f'data-src="{SLUG}#{E(cid)}" data-hash="{E(hs)}"'
    h = b.article(cid, group['mode'], lab, title, sub, n, 'buses needed', body, data)
    h = h.replace('<header>', alias + '<header>', 1) if alias else h
    if opt.get('pin'):                       # a built card with something to type that the register cannot show (no amber): a box that is always open
        h = h.replace('</header>', f'</header><div class="chgbox pin"><p>Not yet in your game line. To type:</p>{opt["pin"]}</div>', 1)
    ch = b._CHG.setdefault(SLUG, b.change_items(SLUG)).get(cid)
    if ch: h = h.replace('</header>', f'</header><!--chg--><div class="chgbox"><p>Changed since you built it. To type:</p>{ch}'
                         + ''.join(f'<p class="lnote warn">{E(x)}</p>' for x in opt.get('chg_notes', [])) + '</div><!--/chg-->', 1)
    return h

def coach(cid, opt, group):
    c = COACH[opt['coach']]
    data = f'data-src="praha-bus#{E(cid)}" data-hash="HASH" data-new="1"'
    return b.article(cid, 'coach', c['label'], E(c['title']), E(c['sub']), c['need'], 'coach needed' if str(c['need']) == '1' else 'coaches needed', c['body'], data)

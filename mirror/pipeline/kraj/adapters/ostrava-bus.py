"""Cards of the Ostrava bus sheet (DPO) on the per-kraj page "Ostrava: buses" (sheets/ostrava-bus.json, spec slug "%ostrava-bus"),
on the timetable of Tue 15 Dec 2026 (pipeline/ostrava-bus/states/2026-12-15.json, written by new_state_2026_12_15.py).

- A card whose line has the same afternoon trips and values on 15 Dec: the published card as it is (Ostrava Bus Vypravenost.html), its
  badge made a link, its old "Stops" box replaced by the stops to build in order (data/ostrava-bus_stops.json, ../ostrava_stops.py).
  It keeps its place in the register (data-src = the published card, data-hash = its hash), so a built card shows as built.
- A card the 15 Dec state changes (values, buses, stops, or two lines that become one Simutrans line): drawn again from the state, with
  the published card's buses; data-hash "HASH" (build.py hashes the new text), so a built card shows "changed" and its box says what to
  type. A line now typed into another line's Simutrans line keeps a short card saying where it went and what to delete.
- l273: the coach 000273 (new; its home is this page).
build.py bakes the register snapshot only for the sheets of its own cards; _bake() adds this sheet's entry (as the ostrava-koleje
adapter does), so the page shows built / changed offline too."""
import collections, html, json, os, re, sys
import build as b
E = lambda s: html.escape(str(s), quote=True)
SLUG = 'ostrava-bus-vypravenost'
OB = os.path.join(b.PIPE, 'ostrava-bus')
ST = json.load(open(os.path.join(OB, 'states', '2026-12-15.json'), encoding='utf-8'))['cards']
STOPS = json.load(open(os.path.join(b.HERE, 'data', 'ostrava-bus_stops.json'), encoding='utf-8'))
TR = json.load(open(os.path.join(OB, 'data', 'derived', '2026-12-15', 'trips.json'), encoding='utf-8'))
PK = json.load(open(os.path.join(OB, 'data', 'derived', 'peaks.json'), encoding='utf-8'))
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
P = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])

def _bake(slug):
    f = sys._getframe(2)
    while f is not None and 'reg' not in f.f_locals: f = f.f_back
    if f is not None and isinstance(f.f_locals['reg'], dict): f.f_locals['reg'].setdefault(slug, b.REG.get(slug))

def src(): _bake(SLUG); return b.src(SLUG)
def art(cid): return src().article(cid)

# ---------------------------------------------------------------- stops
def stops_html(legs, sim=None):
    """the whole round of one Simutrans line, numbered in typing order; termini bold; a stop where everyone gets off is marked;
    an empty run says so; legs with no timetable are named"""
    if not legs: return ''
    li = ''; notes = []; prev = None
    for i, g in enumerate(legs):
        if g.get('empty'):
            li += f'<li><i>empty run to {E(g["to"])}</i> <small>(no stops, no timetable)</small></li>'; continue
        nx = next((x for x in legs[i + 1:] + legs[:i + 1] if x.get('stops')), None)
        last = g['stops'][-1]; joins = nx is not None and nx['stops'][0] == last and not (i + 1 < len(legs) and legs[i + 1].get('empty'))
        seq = g['stops'][:-1] if joins else g['stops']
        for j, z in enumerate(seq):
            end = j == len(seq) - 1 and not joins
            num = (f' <small>(as {E(g["line"])} from here{", no timetable" if g.get("untimed") else ""})</small>'
                   if j == 0 and len({x['line'] for x in legs if x.get('stops')}) > 1 and prev is not None and prev != g['line'] else '')
            un = ' <small>(no timetable from here)</small>' if j == 0 and g.get('untimed') and not num else ''
            li += f'<li>{("<b>" + E(z) + "</b>") if j == 0 and not g.get("untimed") else E(z)}{num}{un}{" <small>(everyone gets off)</small>" if end else ""}</li>'
        prev = g['line']
        if g.get('times') and not g.get('untimed') and any(o['without'] or o['also'] for o in g.get('other', [])):
            notes.append(f'This variant: {g["fr"]} {", ".join(g["times"])}')
        for o in g.get('other', []):
            bit = ([f'skip {", ".join(o["without"])}'] if o['without'] else []) + ([f'also stop at {", ".join(o["also"])}'] if o['also'] else [])
            if bit: notes.append(f'Not this variant: {g["fr"]} {", ".join(o["times"])}, which {" and ".join(bit)}')
    n = li.count('<li>'); live = [x for x in legs if x.get('stops')]
    AL = {'Přívoz, sad Boženy Němcové': 'Moravská Ostrava, Vozovna trolejbusů', 'Kunčice, Nová huť jižní brána': 'Kunčice, Nová huť garáže'}
    closed = live and (live[-1]['to'] == live[0]['fr'] or AL.get(live[-1]['to']) == live[0]['fr'] or legs[-1].get('empty'))
    return (f'<div class="stops"><h5>Stops to build, in order ({n}) · bold = timed</h5><ol>{li}</ol>'
            + (f'<p>Then {E(live[0]["fr"])} again, stop 1.</p>' if closed else '') + ''.join(f'<p>{E(x)}.</p>' for x in notes) + '</div>')
def card_stops(cid):
    S = STOPS.get(cid, [])
    return ''.join((f'<p class="need"><b>{E(x["sim"]) if x["sim"] != "-" else "Simutrans line"}</b></p>' if len(S) > 1 else '') + stops_html(x['legs']) for x in S)

# ---------------------------------------------------------------- pieces of the published cards
def head_fix(h, cid, mode, data):
    h = re.sub(r'<article class="card"', f'<article class="card{b.MODE[mode]}" {data}', h, count=1)
    return re.sub(r'<span class="badge">([\s\S]*?)</span>', rf'<a class="badge{b.MODE[mode]}" href="#{cid}">\1</a>', h, count=1)
def lis_of(h):
    """[(car, li html, spare?)] of a published card, in its order"""
    out = []
    for m in re.finditer(r'<li class="v( [a-z ]+)?">', h):
        x = b.element(h, m.start(), 'li'); v = re.search(r'data-v="([^"]+)"', x)
        out.append((v.group(1) if v else '?', x, 'spare' in (m.group(1) or '')))
    return out
ALL_LI = None
def li_of(car):
    global ALL_LI
    if ALL_LI is None:
        ALL_LI = {}
        for m in re.finditer(r'<article class="card" id="(l\d+)">', src().html):
            for v, x, sp in lis_of(art(m.group(1))): ALL_LI.setdefault((v, sp), (m.group(1), x))
    return ALL_LI.get((car, False)) or ALL_LI.get((car, True))
def li_used(car, note=None):
    c, x = li_of(car)
    x = re.sub(r'<li class="v [a-z ]+">', '<li class="v seen">' if 'class="v seen"' in x else '<li class="v added">', x, count=1)
    return x.replace('</li>', f'<div class="addn">{note}</div></li>') if note else x
def li_designed(car, why):
    c, x = li_of(car)
    x = re.sub(r'<li class="v [a-z ]+">', '<li class="v added">', x, count=1)
    return re.sub(r'<div class="vt">not needed[\s\S]*?</div>', f'<div class="addn">{E(why)}</div>', x, count=1)
def types_sub(cars):
    c = collections.Counter()
    for v in cars:
        x = li_of(v)[1]; t = b.text_of(re.search(r'<div class="vt">([\s\S]*?)</div>', x).group(1)).split(' · ')[0]
        c[re.sub(r' (III|IV)( |$)', ' III / IV ', t).replace('  ', ' ').strip() if 'Urbino' in t else t] += 1
    return ', '.join(f'{n}× {t}' for t, n in c.most_common())

# ---------------------------------------------------------------- drawing a changed card
def row_tr(g, tag=''):
    lp = (f"<span class='lp lnt'>via {E(g['via'])}</span>" if g.get('via') else '') + (f"<span class='lp lnt'>{E(tag)}</span>" if tag else '') \
        + ("<span class='lp'>1 min early</span>" if g.get('loop', True) else "<span class='lp'>timetable minute</span>")
    if 60 % g['every'] == 0: off = f"{g['typed'][0]}<small class='real'>real {P(g['clock'][0]) % 60}</small>"
    else: off = f"{g['typed'][0]}<small class='real'>real {g['clock'][0]}, every {g['every']}</small>"
    also = '&mdash;' if len(g['typed']) < 2 else ', '.join(str(x) for x in g['typed'][1:])
    return (f"<tr><td>{E(g['fr'])} &rarr; {E(g['to'])}{lp}</td><td class='n sv'>{g['every']}</td><td class='n sv'>{off}</td><td class='sv'>{also}</td>"
            f"<td class='n'>auto</td><td class='fit'>{E(g['fit']['text']) if g.get('fit') else ''}</td></tr>")
TH = ("<thead><tr><th>Terminus entry</th><th class=\"n\">Departure every (min)</th><th class=\"n\">Offset (min)</th><th>Also at (min)</th>"
      "<th class=\"n\">Leave up to</th><th>Fit</th></tr></thead>")
def tt_table(pairs, t0):
    """From / To / Headway / Leaves HH:xx / Runtime, read from the 15 Dec trips (as the published cards)"""
    rows = ''
    for L, fr, to in pairs:
        tr = [t for t in TR[L] if ST_nm(t['fr']) == fr and ST_nm(t['to']) == to] or [t for t in TR[L] if ST_nm(t['fr']).startswith(fr.split(',')[0]) and ST_nm(t['to']) == to]
        lo, hi = (t0 - 60, t0 + 120) if any(t0 - 60 <= t['dep'] < t0 + 120 for t in tr) else (720, 1200)
        d = sorted(t['dep'] for t in tr if lo <= t['dep'] < hi); g = collections.Counter(y - x for x, y in zip(d, d[1:])).most_common(1)
        hr = sorted({x % 60 for x in d if t0 // 60 * 60 <= x < t0 // 60 * 60 + 60}) or sorted({x % 60 for x in d})
        rt = [t['arr'] - t['dep'] for t in tr if lo <= t['dep'] < hi]
        rows += (f"<tr><td>{E(fr)}</td><td class='arr'>&rarr;</td><td>{E(to)}</td><td class='n'>{'every %d min' % g[0][0] if g else '–'}</td>"
                 f"<td class='n mono'>{' '.join(':%02d' % x for x in hr) or '–'}</td><td class='n'>{round(sum(rt) / len(rt)) if rt else '–'} min</td></tr>")
    return (f'<div class="tw"><table class="tt"><thead><tr><th>From</th><th></th><th>To</th><th class="n">Headway</th><th class="n">Leaves {t0 // 60}:xx</th>'
            f'<th class="n">Runtime</th></tr></thead><tbody>{rows}</tbody></table></div>')
_NM = None
def ST_nm(s):
    global _NM
    if _NM is None:
        C = json.load(open(os.path.join(OB, 'config.json'), encoding='utf-8'))
        def nm(x):
            if x.startswith(C['stop_name_strip_prefix']): x = x[len(C['stop_name_strip_prefix']):]
            x = C['stop_name_fixed'].get(x, x)
            if ',' in x and ', ' not in x: x = x.replace(',', ', ')
            for a, c in C['stop_name_expansions']: x = x.replace(a, c)
            return re.sub(r',\s*$', '', x.replace('  ', ' ')).strip()
        _NM = nm
    return _NM(s)
def chgbox(items):
    return ('<!--chg--><div class="chgbox"><p>Changed since you built it. To type:</p><ul>'
            + ''.join(f'<li><b>{E(a)}:</b> {E(c)}</li>' for a, c in items) + '</ul></div><!--/chg-->')
def spares_of(cids, used):
    seen = set(); out = []
    for c in cids:
        for v, x, sp in lis_of(art(c)):
            if sp and v not in used and v not in seen: seen.add(v); out.append(x)
    return out
def header(cid, mode, badge, title, sub, n, unit, data):
    return (f'<article class="card{b.MODE[mode]}" id="{E(cid)}" {data}><header><a class="badge{b.MODE[mode]}" href="#{E(cid)}">{E(badge)}</a>'
            f'<div class="hd"><h3>{E(title)}</h3><p>{E(sub)}</p></div><div class="cnt"><b>{E(n)}</b><span>{E(unit)}</span></div></header>')

def merged(cid, s, mode, data):
    """a card drawn from the state's Simutrans lines (28, the circuits of two lines, 54 + 49A)"""
    old = art(cid); unit = b.text_of(re.search(r'<div class="cnt"><b>[\s\S]*?</b><span>([\s\S]*?)</span>', old).group(1))
    cars = [v for x in s['sims'] for v in x['buses']]; n = sum(x['n'] for x in s['sims'])
    assert len(cars) == n, (cid, len(cars), n)
    title = s.get('title') or b.text_of(re.search(r'<h3>([\s\S]*?)</h3>', old).group(1))
    sub = types_sub(cars) + f' · {len(s["sims"])} Simutrans line' + ('s' if len(s['sims']) > 1 else '')
    h = header(cid, mode, s.get('badge') or cid[1:], title, sub, n, unit, data) + chgbox(s['chg'])
    h += f'<p class="lnote">{E(s["why"])}</p>'
    pairs = []
    for x in s['sims']:
        for g in x['rows']:
            if (g['line'], g['fr'], g['to']) not in pairs: pairs.append((g['line'], g['fr'], g['to']))
    h += tt_table(pairs, s['sims'][0]['t0'])
    body = ''
    for x in s['sims']:
        multi = len({g['line'] for g in x['rows']}) > 1
        ends = ' → '.join([x['rows'][0]['fr']] + [g['to'] for g in x['rows']])
        body += f"<tr class='brh'><td colspan='6'>Simutrans line {E(x['label'])}{', one circuit' if x.get('circuit') else ''}: {E(ends)} · typed into {E(x['game'])}</td></tr>"
        body += ''.join(row_tr(g, f'as {g["line"]}' if multi else '') for g in x['rows'])
    h += f'<div class="sched"><h4>Simutrans schedule · departures set 1 min early</h4><div class="tw0"><table class="st2">{TH}<tbody>{body}</tbody></table></div></div>'
    used = set(cars)
    for x in s['sims']:
        w = ', '.join(f'{a} min' for a in x['waits'])
        h += (f'<p class="brsub">Simutrans line {E(x["label"])} · {x["n"]} buses needed (round {x["round"]} min on the slots above, '
              f'running {" + ".join(str(r) for r in x["runtimes"])} min, waits {w})</p><ul class="vs">')
        for v in x['buses']:
            if v in x.get('designed', {}): h += li_designed(v, x['designed'][v])
            else: h += li_used(v, (f'from card {x["moved"][v][1:]}' if v in x.get('moved', {}) else None))
        h += '</ul>'
    sp = spares_of([cid] + [m for x in s['sims'] for m in x.get('moved', {}).values()], used)
    if sp: h += f'<details class="nn"><summary>Not needed: {len(sp)} more buses from the lines’ history, free that day (not counted)</summary><ul class="vs">{"".join(sp)}</ul></details>'
    return h + card_stops(cid) + '</article>'

def stub(cid, s, mode, data):
    old = art(cid); title = b.text_of(re.search(r'<h3>([\s\S]*?)</h3>', old).group(1))
    return (header(cid, mode, cid[1:], title, f'on the card of {s["on"][1:]}', 0, 'buses (counted on card ' + s['on'][1:] + ')', data)
            + chgbox(s['chg']) + f'<p class="lnote">{E(s["text"])} (<a href="#{E(s["on"])}">card {E(s["on"][1:])}</a>)</p></article>')

def patched(cid, s, mode, data):
    """the published card with the state's edits: values of single rows, a dropped Simutrans line, an added bus, new stops"""
    h = art(cid); h = head_fix(h, cid, mode, data)
    h = re.sub(r'<details><summary>Stops</summary>[\s\S]*?</details>', '', h, count=1)
    if s.get('rename'):
        for a, c in s['rename'].items(): h = h.replace(a, c)
    if s.get('title'): h = re.sub(r'<h3>[\s\S]*?</h3>', f'<h3>{E(s["title"])}</h3>', h, count=1)
    if s.get('row_new'):                                                      # one row: new Offset, real minute and fit
        fr, to = s['row']; r = s['row_new']
        pat = re.compile(rf"(<tr(?: class=chk)?><td>{re.escape(E(fr))} &rarr; {re.escape(E(to))}[\s\S]*?</tr>)")
        m = pat.search(h); tr = m.group(1)
        lab = f"real {P(r['real']) % 60}" if 60 % s['every'] == 0 else f"real {r['real']}, every {s['every']}"
        tr2 = re.sub(r"<td class='n sv'>(\d+)<small class='real'>[\s\S]*?</small>", f"<td class='n sv'>{r['typed'][0]}<small class='real'>{lab}</small>", tr, count=1)
        tr2 = re.sub(r"<td class='fit'>[\s\S]*</td></tr>$", f"<td class='fit'>{E(r['fit']['text'])}</td></tr>", tr2)
        h = h.replace(tr, tr2.replace('<tr class=chk>', '<tr>'), 1)
    for r in s.get('rows_new', []):                                           # 83: every 120 -> 480
        pat = re.compile(rf"(<tr(?: class=chk)?><td>{re.escape(E(r['fr']))} &rarr; {re.escape(E(r['to']))}[\s\S]*?</tr>)")
        tr = pat.search(h).group(1)
        tr2 = re.sub(r"</span></td><td class='n sv'>\d+</td><td class='n sv'>\d+<small class='real'>[\s\S]*?</small>",
                      f"</span></td><td class='n sv'>{r['every']}</td><td class='n sv'>{r['typed'][0]}<small class='real'>real {r['real']}, every {r['every']}</small>", tr, count=1)
        tr2 = re.sub(r"<td class='fit'>[\s\S]*</td></tr>$", f"<td class='fit'>{E(r['fit']['text'])}</td></tr>", tr2)
        h = h.replace(tr, tr2.replace('<tr class=chk>', '<tr>'), 1)
    if s.get('kind') == 'drop49A':                                            # 49: 49A goes to the card of 54
        h = re.sub(r"<tr class='brh'><td colspan='6'>Simutrans line 49A[\s\S]*?(?=<tr class='brh')", '', h, count=1)
        m = re.search(r'<p class="brsub">Simutrans line 49A[\s\S]*?</ul>', h); h = h.replace(m.group(0), '', 1)
        for a in ('Moravská Ostrava, Vozovna trolejbusů</td><td class=\'arr\'>&rarr;</td><td>Poruba, Opavská', 'Poruba, Opavská</td><td class=\'arr\'>&rarr;</td><td>Přívoz, sad Boženy Němcové'):
            h = re.sub(r'<tr><td>' + re.escape(a) + r'[\s\S]*?</tr>', '', h, count=1)
        h = re.sub(r'<div class="cnt"><b>8</b>', '<div class="cnt"><b>5</b>', h, count=1)
        h = re.sub(r'<h3>[\s\S]*?</h3><p>[\s\S]*?</p>', '<h3>Poruba, Opavská – Michálkovice</h3><p>' + E(types_sub([v for v, x, sp in lis_of(h) if not sp])) + ' · 1 Simutrans line</p>', h, count=1)
    if s.get('designed'):                                                     # one more bus on the card's last (or named) Simutrans line
        v, why = next(iter(s['designed'].items()))
        cnt = int(re.search(r'<div class="cnt"><b>(\d+)</b>', h).group(1))
        h = re.sub(r'<div class="cnt"><b>\d+</b>', f'<div class="cnt"><b>{cnt + 1}</b>', h, count=1)
        sz = s['size']; grp = list(re.finditer(r'<p class="brsub">([\s\S]*?)</p><ul class="vs">([\s\S]*?)</ul>', h))
        g = next((x for x in grp if s.get('sim') and f'Simutrans line {s["sim"]}' in x.group(1)), grp[-1])
        n_old = int(re.search(r'(\d+) needed', g.group(1)).group(1))
        bs = re.sub(r'(\d+) assigned', lambda m: f'{int(m.group(1)) + 1} assigned', g.group(1), count=1)
        bs = re.sub(r'\d+ needed \([\s\S]*$', f'{sz["n"]} needed (round {sz["round"]} min on the suggested pattern: {" + ".join(map(str, sz["runtimes"]))} min running, waits {" and ".join(map(str, sz["waits"]))} min at the termini; 15 Dec running times)', bs)
        h = h.replace(g.group(0), f'<p class="brsub">{bs}</p><ul class="vs">{g.group(2)}{li_designed(v, why)}</ul>', 1)
        h = re.sub(rf'<li class="v spare"><div class="num"><span class="veh" data-v="{v}">[\s\S]*?</li>', '', h, count=1)
        h = re.sub(r'<summary>Not needed: (\d+) more', lambda m: f'<summary>Not needed: {int(m.group(1)) - 1} more', h, count=1)
    if s.get('size') and not s.get('designed'):                              # the need re-read on the 15 Dec running times
        sz = s['size']; grp = list(re.finditer(r'<p class="brsub">([\s\S]*?)</p>', h))
        g = next((x for x in grp if s.get('sim') and f'Simutrans line {s["sim"]}' in x.group(1)), grp[-1])
        bs = re.sub(r'\d+ needed \([\s\S]*$', f'{sz["n"]} needed (round {sz["round"]} min on the slots: {" + ".join(map(str, sz["runtimes"]))} min running, waits {" and ".join(map(str, sz["waits"]))} min at the termini; 15 Dec running times)', g.group(1))
        h = h.replace(g.group(0), f'<p class="brsub">{bs}</p>', 1)
    m = re.search(r'<div class="tw"><table class="tt">[\s\S]*?</table></div>', h)            # the timetable facts, read again from the 15 Dec trips
    if m:
        pairs = [(cid[1:], b.text_of(a), b.text_of(c)) for a, c in re.findall(r"<tr><td>([\s\S]*?)</td><td class='arr'>&rarr;</td><td>([\s\S]*?)</td>", m.group(0))]
        h = h.replace(m.group(0), tt_table(pairs, PK.get(cid[1:], {}).get('anchor', 960)), 1)
    note = f'<p class="lnote">{E(s["why"])}</p>' if s.get('why') else (f'<p class="lnote">{E(s["text"])} (<a href="#l54">card 54</a>)</p>' if s.get('text') else '')
    h = h.replace('</header>', '</header>' + chgbox(s['chg']) + note, 1)
    m = re.search(r'<div class="sched">', h); sd = b.element(h, m.start(), 'div')
    return h.replace(sd, sd + card_stops(cid), 1)

def coach(cid, s, mode):
    r1, r2 = s['rows']; sz = s['size']
    rows = ''.join(f"<tr><td>{E(r['fr'])} &rarr; {E(r['to'])}<span class='lp'>1 min early</span></td><td class='n sv'>{r['every']}</td>"
                   f"<td class='n sv'>{r['typed'][0]}<small class='real'>real {r['real']}, every {r['every']}</small></td><td class='sv'>&mdash;</td><td class='n'>auto</td>"
                   f"<td class='fit'>the coach's one trip a day, exact; arrives {E(r['arr'])}</td></tr>" for r in s['rows'])
    calls = lambda r: ', '.join(f"{c['stop']} {c['dep'] or c['arr']}" for c in r['calls'])
    body = (f'<p class="lnote">EASTTRANS coach Charkov – Kyiv – Lviv – Kraków – Katowice – Ostrava – Olomouc – Brno – Praha (licence 000273), every day. '
            f'Its Czech calls are the Simutrans line, from the end away from Praha: towards Praha {E(calls(r1))}; back {E(calls(r2))}. '
            f'The Polish and Ukrainian part and the customs points are not modelled. Every 480 at the real minutes (the longest interval): '
            f'the round with the waits for the next slot at each end takes {sz["round"]} min, so {sz["n"]} coaches.</p>'
            f'<div class="sched"><h4>Simutrans schedule · departures set 1 min early</h4><div class="tw0"><table class="st2">{TH}<tbody>{rows}</tbody></table></div></div>'
            f'<p class="brsub">Simutrans line 000273 · {sz["n"]} coaches needed (round {sz["round"]} min: {" + ".join(map(str, sz["runtimes"]))} min running, waits {" and ".join(map(str, sz["waits"]))} min)</p>'
            '<ul class="vs"><li class="v added"><span class="vt">No record of this coach: the vehicles are chosen with the kraj roster.</span></li></ul>' + card_stops(cid))
    return b.article(cid, mode, '000273', E(s['title']), 'EASTTRANS s.r.o. · Charkov (UA) – Pardubice (CZ) · Czech part only', sz['n'], 'coaches needed', body,
                     'data-src="ostrava-bus#l273" data-hash="HASH" data-new="1"')

def card(cid, opt, spec, group):
    mode = group['mode']; s = ST.get(cid); S_ = src()
    if cid == 'l273': return coach(cid, s, mode)
    hs = S_.lines[cid]['hash'] if cid in S_.lines else b.thash(art(cid))
    if not s:                                                                 # unchanged: the published card with its stops
        h = head_fix(art(cid), cid, mode, f'data-src="{SLUG}#{E(cid)}" data-hash="{E(hs)}"')
        h = re.sub(r'<details><summary>Stops</summary>[\s\S]*?</details>', '', h, count=1)
        m = re.search(r'<div class="sched">', h); sd = b.element(h, m.start(), 'div')
        return h.replace(sd, sd + card_stops(cid) + ''.join(f'<p class="lnote">{x}</p>' for x in opt.get('notes', [])), 1)
    data = f'data-src="{SLUG}#{E(cid)}" data-hash="HASH"'
    if s['kind'] == 'stub': return stub(cid, s, mode, data)
    if s.get('sims'): return merged(cid, s, mode, data)
    return patched(cid, s, mode, data)

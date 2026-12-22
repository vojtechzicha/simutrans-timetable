"""Cards of the Ostrava bus sheet (DPO) on the per-kraj page "Ostrava: buses" (sheets/ostrava-bus.json, spec slug "%ostrava-bus"),
on the timetable of Tue 15 Dec 2026 (pipeline/ostrava-bus/states/2026-12-15.json, written by new_state_2026_12_15.py).

- A card with nothing to type in the game: the published card as it is (Ostrava Bus Vypravenost.html), its badge made a link, its old
  "Stops" box replaced by the stops in building order (data/ostrava-bus_stops.json, ../ostrava_stops.py), and one note where the spec has
  one (opt `notes`). data-src = the published card, data-hash = its hash: a built card shows as built.
- A card the state names has something to type: the 13 Dec timetable changed it, or the game has it wrong. It is the published card with
  the state's edits (rows, a bus, stops, names) and a box "To type in the game"; data-hash "HASH" (build.py hashes the new text), so a
  built card shows "changed" and leads to its entry on the change list.
- A card whose text gave September facts (52, 78, 83; state kind "text") is corrected the same way but keeps the ticked card's hash.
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
            + (f'<p>Then {E(live[0]["stops"][0])} again, stop 1.</p>' if closed else '') + ''.join(f'<p>{E(x)}.</p>' for x in notes) + '</div>')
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
def li_designed(car, why):
    c, x = li_of(car)
    x = re.sub(r'<li class="v [a-z ]+">', '<li class="v added">', x, count=1)
    return re.sub(r'<div class="vt">not needed[\s\S]*?</div>', f'<div class="addn">{E(why)}</div>', x, count=1)

# ---------------------------------------------------------------- drawing a changed card
TH = ("<thead><tr><th>Terminus entry</th><th class=\"n\">Departure every (min)</th><th class=\"n\">Offset (min)</th><th>Also at (min)</th>"
      "<th class=\"n\">Leave up to</th><th>Fit</th></tr></thead>")
def headway(d):
    """what the trips keep, in words: an interval only where every slot of it from the first to the last trip of the run is a trip (within a
    minute), the one or two other trips named; else the shortest and longest gap"""
    g = [y - x for x, y in zip(d, d[1:])]; best = None
    for k in sorted(set(g) | {x + y for x, y in zip(g, g[1:])} | {round((x + y) / 2) for x, y in zip(g, g[1:])}):
        for a in d:
            run = [a]
            while (n := next((x for x in d if abs(x - a - k * len(run)) <= 1), None)) is not None and n > run[-1]: run.append(n)
            rest = [x for x in d if x not in run]
            if len(run) >= 3 and max(y - x for x, y in zip(run, run[1:])) - min(y - x for x, y in zip(run, run[1:])) <= 2 and len(rest) <= 2 and (best is None or len(rest) < len(best[2])): best = (k, run, rest)
    if not best: return f'{min(g)} to {max(g)} min apart'
    k, run, rest = best
    pre, mid, post = [x for x in rest if x < run[0]], [x for x in rest if run[0] < x < run[-1]], [x for x in rest if x > run[-1]]; t = lambda xs: ', '.join(map(hm, xs))
    return f'every {k} min' + (f' from {hm(run[0])}, before it {t(pre)}' if pre else '') + (f' to {hm(run[-1])}, then {t(post)}' if post else '') + (f', also {t(mid)}' if mid else '')
def tt_table(pairs, t0):
    """From / To / Headway / Leaves HH:xx / Runtime, read from the 15 Dec trips (as the published cards). The label and the minutes beside it are the
    same trips: the interval where three or more run in the model hours and some in the hour shown, else all afternoon trips, counted and listed"""
    rows = ''
    for L, fr, to in pairs:
        tr = [t for t in TR[L] if ST_nm(t['fr']) == fr and ST_nm(t['to']) == to] or [t for t in TR[L] if ST_nm(t['fr']).startswith(fr.split(',')[0]) and ST_nm(t['to']) == to]
        span = lambda lo, hi: sorted((t['dep'], t['arr'] - t['dep']) for t in tr if lo <= t['dep'] < hi)
        d = pk = span(t0 - 60, t0 + 120); h = [x for x, _ in d if x // 60 == t0 // 60]
        if len(d) >= 3 and h: head = headway([x for x, _ in d]); mm = ' '.join(':%02d' % (x % 60) for x in h)
        else:
            d = span(780, 1140) or span(720, 1200); head = 'single trip' if len(d) == 1 else f'{len(d)} trips' if d else '–'; mm = ' '.join(hm(x) for x, _ in d) or '–'
        rows += (f"<tr><td>{E(fr)}</td><td class='arr'>&rarr;</td><td>{E(to)}</td><td class='n'>{head}</td>"
                 f"<td class='n mono'>{mm}</td><td class='n'>{round(sum(r for _, r in pk or d) / len(pk or d)) if d else '–'} min</td></tr>")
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
    return ('<!--chg--><div class="chgbox"><p>To type in the game:</p><ul>'
            + ''.join(f'<li><b>{E(a)}:</b> {E(c)}</li>' for a, c in items) + '</ul></div><!--/chg-->')
def patched(cid, s, mode, data, notes=()):
    """the published card with the state's edits: rows typed anew, one more bus, a renamed stop, the stops to build"""
    h = art(cid); h = head_fix(h, cid, mode, data)
    h = re.sub(r'<details><summary>Stops</summary>[\s\S]*?</details>', '', h, count=1)
    if s.get('rename'):
        for a, c in s['rename'].items(): h = h.replace(a, c)
    if s.get('title'): h = re.sub(r'<h3>[\s\S]*?</h3>', f'<h3>{E(s["title"])}</h3>', h, count=1)
    lab = lambda r, x: f"{r.get('says', 'real')} {P(x) % 60 if 60 % r['every'] == 0 else hm(P(x)) + ', every ' + str(r['every'])}"
    val = lambda r: [f"{v}<small class='real'>{lab(r, x)}</small>" for v, x in zip(r['typed'], r['real'])]
    name = lambda t: re.sub(r',(?= →|$)', '', b.text_of(re.sub(r"<span class='lp[\s\S]*?</span>", '', t[:t.index('</td>')])))
    for r in s.get('rows_new', []):                                           # a row typed anew: every, offset, also at, real minutes, fit
        ms = [m for m in re.finditer(r"<tr(?: class=chk)?><td>[\s\S]*?</tr>", h)
              if name(m.group(0)) == f"{r['fr']} → {r['to']}" and (not r['via'] or r['via'] in b.text_of(m.group(0)[:m.group(0).index('</td>')]))]
        m = ms[r.get('nth', 0)]; c = re.findall(r"<td[\s\S]*?</td>", m.group(0)); v = val(r)
        c[1] = f"<td class='n sv'>{r['every']}</td>"; c[2] = f"<td class='n sv'>{v[0]}</td>"; c[3] = f"<td class='sv'>{', '.join(v[1:]) or '&mdash;'}</td>"
        c[5] = f"<td class='fit'>{E(r['fit']['text'])}</td>"
        h = h[:m.start()] + '<tr>' + ''.join(c) + '</tr>' + h[m.end():]
    if s.get('rows_all'):                                                     # a card typed anew row by row (62)
        rows = ''.join(f"<tr><td>{E(r['fr'])} &rarr; {E(r['to'])}<span class='lp'>{'empty' if r.get('empty') else '1 min early'}</span></td>"
                       + ("<td class='n sv'>0</td><td class='n sv'>&mdash;</td>" if r.get('empty') else f"<td class='n sv'>{r['every']}</td><td class='n sv'>{val(r)[0]}</td>")
                       + f"<td class='sv'>&mdash;</td><td class='n'>auto</td><td class='fit'>{E(r['fit']['text'])}</td></tr>" for r in s['rows_all'])
        h = re.sub(r'(<table class="st2">[\s\S]*?<tbody>)[\s\S]*?(</tbody>)', lambda m: m.group(1) + rows + m.group(2), h, count=1)
    if s.get('designed'):                                                     # one more bus on the card's last (or named) Simutrans line
        v, why = next(iter(s['designed'].items()))
        cnt = int(re.search(r'<div class="cnt"><b>(\d+)</b>', h).group(1)); cat = s['designed_type']
        def sub_(m):                                                          # the header's "2× type, 1× type · N Simutrans lines"
            t, _, rest = m.group(2).partition(' · '); x = [(int(y.split('× ')[0]), y.split('× ', 1)[1]) for y in t.split(', ')]
            x = [(n + (c == cat), c) for n, c in x] + ([] if any(c == cat for _, c in x) else [(1, cat)])
            return m.group(1) + ', '.join(f'{n}× {c}' for n, c in sorted(x, key=lambda y: -y[0])) + ' · ' + rest + '</p>'
        h = re.sub(r'(<div class="hd"><h3>[\s\S]*?</h3><p>)([\s\S]*?)</p>', sub_, h, count=1)
        h = re.sub(r'<div class="cnt"><b>\d+</b>', f'<div class="cnt"><b>{cnt + 1}</b>', h, count=1)
        sz = s['size']; grp = list(re.finditer(r'<p class="brsub">([\s\S]*?)</p><ul class="vs">([\s\S]*?)</ul>', h))
        g = next((x for x in grp if s.get('sim') and f'Simutrans line {s["sim"]}' in x.group(1)), grp[-1])
        bs = re.sub(r'(\d+) assigned', lambda m: f'{int(m.group(1)) + 1} assigned', g.group(1), count=1)
        bs = re.sub(r'\d+ needed \([\s\S]*$', f'{sz["n"]} needed (round {sz["round"]} min on the suggested pattern: {" + ".join(map(str, sz["runtimes"]))} min running, waits {" and ".join(map(str, sz["waits"]))} min at the termini; 15 Dec running times)', bs)
        h = h.replace(g.group(0), f'<p class="brsub">{bs}</p><ul class="vs">{g.group(2)}{li_designed(v, why)}</ul>', 1)
        h = re.sub(rf'<li class="v spare"><div class="num"><span class="veh" data-v="{v}">[\s\S]*?</li>', '', h, count=1)
        h = re.sub(r'<summary>Not needed: (\d+) more', lambda m: f'<summary>Not needed: {int(m.group(1)) - 1} more', h, count=1)
    if s.get('size') and not s.get('designed'):                              # the need re-read on the 15 Dec running times
        sz = s['size']; grp = list(re.finditer(r'<p class="brsub">([\s\S]*?)</p>', h))
        g = next((x for x in grp if s.get('sim') and f'Simutrans line {s["sim"]}' in x.group(1)), grp[-1])
        if sz.get('text'): bs = re.sub(r'\d+ needed \([\s\S]*$', f'{sz["n"]} needed ({sz["text"]})', g.group(1))
        else: bs = re.sub(r'\d+ needed \([\s\S]*$', f'{sz["n"]} needed (round {sz["round"]} min on the slots: {" + ".join(map(str, sz["runtimes"]))} min running, waits {" and ".join(map(str, sz["waits"]))} min at the termini; 15 Dec running times)', g.group(1))
        h = h.replace(g.group(0), f'<p class="brsub">{bs}</p>', 1)
    for lb, sz in s.get('sizes', {}).items():                                 # the same need on the 15 Dec running times, per Simutrans line
        g = next(x for x in re.finditer(r'<p class="brsub">([\s\S]*?)</p>', h) if not lb or b.text_of(x.group(1)).startswith(f'Simutrans line {lb}:'))
        h = h.replace(g.group(0), '<p class="brsub">' + re.sub(r'\(round [\s\S]*$', f'(round {sz["round"]} min on the slots: {" + ".join(map(str, sz["runtimes"]))} min running, waits {" and ".join(map(str, sz["waits"]))} min at the termini)', g.group(1)) + '</p>', 1)
    m = re.search(r'<div class="tw"><table class="tt">[\s\S]*?</table></div>', h)            # the timetable facts, read again from the 15 Dec trips
    if m and s.get('tt_rows'):                                                # facts written by hand (83: another timetable each day)
        x = ''.join(f"<tr><td>{E(a)}</td><td class='arr'>&rarr;</td><td>{E(c)}</td><td class='n'>{E(d)}</td><td class='n mono'>{E(e)}</td><td class='n'>{r} min</td></tr>" for a, c, d, e, r in s['tt_rows'])
        h = h.replace(m.group(0), re.sub(r'(<tbody>)[\s\S]*?(</tbody>)', lambda k: k.group(1) + x + k.group(2), re.sub(r'Leaves \d+:xx', 'Leaves', m.group(0)), count=1), 1)
    elif m and (s.get('tt') or s.get('tt_pairs')):
        pairs = [(cid[1:], a, c) for a, c in s.get('tt_pairs', [])] or [(cid[1:], b.text_of(a).strip(' ,'), b.text_of(c).strip(' ,')) for a, c in re.findall(r"<tr><td>([\s\S]*?)</td><td class='arr'>&rarr;</td><td>([\s\S]*?)</td>", m.group(0))]
        t = tt_table(pairs, PK.get(cid[1:], {}).get('anchor', 960))
        if s['kind'] == 'text':                                               # a card whose mark stays: only the running times are replaced
            rt = iter(re.findall(r"<td class='n'>(?:\d+|–) min</td></tr>", t)); t = re.sub(r"<td class='n'>(?:\d+|–) min</td></tr>", lambda k: next(rt), m.group(0))
        h = h.replace(m.group(0), t, 1)
    note = f'<p class="lnote">{E(s["why"])}</p>' if s.get('why') else ''
    h = h.replace('</header>', '</header>' + (chgbox(s['chg']) if s.get('chg') else '') + note, 1)
    m = re.search(r'<div class="sched">', h); sd = b.element(h, m.start(), 'div')
    return h.replace(sd, sd + card_stops(cid) + ''.join(f'<p class="lnote">{x}</p>' for x in notes), 1)

def coach(cid, s, mode):
    r1, r2 = s['rows']; sz = s['size']
    rows = ''.join(f"<tr><td>{E(r['fr'])} &rarr; {E(r['to'])}<span class='lp'>1 min early</span></td><td class='n sv'>{r['every']}</td>"
                   f"<td class='n sv'>{r['typed'][0]}<small class='real'>real {hm(P(r['real']))}, every {r['every']}</small></td><td class='sv'>&mdash;</td><td class='n'>auto</td>"
                   f"<td class='fit'>the coach's one trip a day, exact; arrives {E(r['arr'])}</td></tr>" for r in s['rows'])
    t_ = lambda x: hm(P(x)); calls = lambda r: ', '.join(f"{c['stop']} {t_(c['arr'] if c is r['calls'][-1] else c['dep'])}" for c in r['calls'])
    body = (f'<p class="lnote">The coach Charkov – Kyiv – Lviv – Kraków – Katowice – Ostrava – Brno – Praha – Pardubice of EASTTRANS runs every day, once each way. '
            f'The line is its Czech part: {E(calls(r1))}; back {E(calls(r2))}. Mladá Boleslav, Hradec Králové and Pardubice were closed to it until 14 Dec 2026. '
            f'Every 480 is the longest interval, so the line makes three round trips a day '
            f'where the real coach makes one. A round takes 24 hours with the waits for the next departure, so it needs {sz["n"]} coaches.</p>'
            f'<div class="sched"><h4>Simutrans schedule · departures set 1 min early</h4><div class="tw0"><table class="st2">{TH}<tbody>{rows}</tbody></table></div></div>'
            f'<p class="brsub">Coaches on 000273 · {sz["n"]} needed ({" + ".join(map(str, sz["runtimes"]))} min running, waits {" and ".join(map(str, sz["waits"]))} min)</p>'
            '<ul class="vs">' + '<li class="v added"><div class="num">to come</div><div class="vt">EASTTRANS s.r.o.: no record of its coach yet</div></li>' * sz['n'] + '</ul>' + card_stops(cid))
    return b.article(cid, mode, '000273', E(s['title']), 'EASTTRANS s.r.o. · licence 000273, Charkov – Pardubice · every day · the part in Czechia', sz['n'], 'coaches needed', body,
                     'data-src="ostrava-bus#l273" data-hash="HASH" data-new="1"')

def card(cid, opt, spec, group):
    # the old sheet's working note on 48 A (22 Dec 2026): plain words; the mark follows data-fromhash, so it stays
    return (card_(cid, opt, spec, group).replace('<b>Exception approved by the owner.</b> An exception the owner approved for this case (20 Oct 2026): local lines are otherwise modelled only at their afternoon peak. ', '')
            .replace(' The timetables sit on the terminals only (bus schedule method, 20 Oct 2026)', ' The timetables sit on the terminals only'))

def card_(cid, opt, spec, group):
    mode = group['mode']; s = ST.get(cid); S_ = src()
    if cid == 'l273': return coach(cid, s, mode)
    hs = S_.lines[cid]['hash'] if cid in S_.lines else b.thash(art(cid))
    if not s:                                                                 # unchanged: the published card with its stops
        h = head_fix(art(cid), cid, mode, f'data-src="{SLUG}#{E(cid)}" data-hash="{E(hs)}"')
        h = re.sub(r'<details><summary>Stops</summary>[\s\S]*?</details>', '', h, count=1)
        m = re.search(r'<div class="sched">', h); sd = b.element(h, m.start(), 'div')
        return h.replace(sd, sd + card_stops(cid) + ''.join(f'<p class="lnote">{x}</p>' for x in opt.get('notes', [])), 1)
    # kind "text": nothing to type, only facts of the text corrected: the card keeps the hash the owner ticked, so its mark stays "built"
    data = f'data-src="{SLUG}#{E(cid)}" data-hash="{E(hs) if s["kind"] == "text" else "HASH"}"'
    return patched(cid, s, mode, data, opt.get('notes', []))

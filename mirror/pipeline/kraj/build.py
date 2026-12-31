"""One sheet of the per-kraj set, in the PID look:  python3 kraj/build.py <spec name>  ->  "<spec.output>" in the working folder.

kraj/sheets/<name>.json says which cards go on the sheet and in which group. Bus cards of the PID / ODIS family are taken
as they are (same text, so the same hash and built mark); city tram / bus cards and train sections are turned into the same card.
Every card carries data-src="<sheet>#<card>" and data-hash (tools/lines.mjs hash of the card it comes from): the page reads the
register (/api/built, or the copy baked in here) and shows Built / Changed / Not built on the card and on its line badge.
"""
import hashlib, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import regional
import importlib.util as _iu
_w = _iu.spec_from_file_location('works_2027', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'local-rail', 'works_2027.py')); works_2027 = _iu.module_from_spec(_w); _w.loader.exec_module(works_2027)
_s = _iu.spec_from_file_location('boards', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'local-rail', 'boards.py'))
boards = _iu.module_from_spec(_s); _s.loader.exec_module(boards)   # the Line number block of every train card (22 Dec 2026)
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); ROOT = os.path.dirname(PIPE)
REPO = os.environ.get('SIMU_REPO') or os.path.expanduser('~/Developer/github-vojtechzicha/simutrans-timetable')   # SIMU_REPO: another clone (a session's publish clone) for the card hashes and marks
E = lambda s: html.escape(str(s), quote=True)
IDX = {s['slug']: s for s in json.load(open(os.path.join(REPO, 'data', 'sheets.json'), encoding='utf-8'))['sheets']}
REG = json.load(open(os.path.join(REPO, 'data', 'built.json'), encoding='utf-8'))['sheets']

def _live_lines(fn):
    """tools/lines.mjs's card index of a working-folder sheet: every <article id> with the hash of its visible text"""
    h = open(os.path.join(ROOT, fn), encoding='utf-8').read()
    hs = re.sub(r'<!--[\s\S]*?-->|<(script|style|template)\b[\s\S]*?</\1>', lambda m: ' ' * len(m.group(0)), h)
    out = []; at = 0
    for m in re.finditer(r'<article\b[^>]*\bid="([^"]+)"[^>]*>', hs):
        if m.start() < at: continue
        el = element(hs, m.start(), 'article'); at = m.start() + len(el)
        cls = (re.search(r'\bclass="([^"]*)"', m.group(0)) or [0, ''])[1]
        if re.match(r'(?:d|depot)-', m.group(1)) or re.search(r'\b(?:mirror|batcard)\b', cls): continue   # not line cards (tools/lines.mjs)
        lb = re.search(r'<(?:a|span|b)\b[^>]*class="(?:[^"]*\s)?(?:lb|badge)(?:\s[^"]*)?"[^>]*>([\s\S]*?)</(?:a|span|b)>', el)   # tools/lines.mjs cardLabel
        out.append({'id': m.group(1), 'hash': thash(el), 'label': text_of(lb.group(1)) if lb and text_of(lb.group(1)) else re.sub(r'^(?:line-|l-?)', '', m.group(1))})
    return out

def _live_index():
    """Sheets retired from the site (catalog status "retired", 18 Dec 2026: the old PID and Prague sheets under the Praha and
    Středočeský pages) are no longer in the repo index but stay pipeline inputs: index them from their working-folder file.
    KRAJ_LIVE=1 does the same for every source sheet (before a sync, when the working folder is ahead of the repo)."""
    cat = json.load(open(os.path.join(REPO, 'data', 'catalog.json'), encoding='utf-8'))['sheets']
    for c in cat:
        slug = c.get('slug') or re.sub(r'^-|-$', '', re.sub(r'[^a-z0-9]+', '-', ''.join(ch for ch in __import__('unicodedata').normalize('NFD', c['file'][:-5]) if not __import__('unicodedata').combining(ch)).lower()))
        live = c.get('status') == 'retired' or os.environ.get('KRAJ_LIVE') == '1'
        if live and os.path.exists(os.path.join(ROOT, c['file'])) and (slug not in IDX or os.environ.get('KRAJ_LIVE') == '1'):
            ll = _live_lines(c['file'])
            if ll: IDX[slug] = dict(IDX.get(slug, {}), slug=slug, file=c['file'], lines=ll)   # rail pages (h3 sections) keep the repo index

def text_of(h):
    h = re.sub(r'<!--[\s\S]*?-->', ' ', h); h = re.sub(r'<(script|style|template)\b[\s\S]*?</\1>', ' ', h, flags=re.I)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()
def thash(h): return hashlib.sha256(text_of(h).encode()).hexdigest()[:16]
def inner(tag, h, cls=None):
    m = re.search(rf'<{tag}\b' + (rf'[^>]*class="(?:[^"]*\s)?{cls}(?:\s[^"]*)?"' if cls else '') + r'[^>]*>([\s\S]*?)</' + tag + '>', h)
    return m.group(1) if m else ''
def element(h, start, tag):
    d = 0
    for m in re.finditer(rf'<(/?){tag}\b[^>]*>', h[start:]):
        d += -1 if m.group(1) else 1
        if d == 0: return h[start:start + m.end()]
    return h[start:]

_live_index()

class Src:
    def __init__(s, slug):
        s.slug = slug; s.file = IDX[slug]['file']
        s.html = open(os.path.join(ROOT, s.file), encoding='utf-8').read()
        s.lines = {l['id']: l for l in IDX[slug]['lines']}
    def article(s, cid):
        m = re.search(rf'<article\b[^>]*\bid="{re.escape(cid)}"[^>]*>', s.html)
        return element(s.html, m.start(), 'article') if m else None
    def section(s, cid):           # rail: <h3 id> to the next h2/h3
        m = re.search(rf'<h3\b[^>]*\bid="{re.escape(cid)}"[^>]*>', s.html)
        e = re.search(r'<h[23]\b', s.html[m.end():]); return s.html[m.start():m.end() + (e.start() if e else 0)]
    def h2(s, hid):                # <h2 id> to the next h2
        m = re.search(rf'<h2\b[^>]*\bid="{re.escape(hid)}"[^>]*>', s.html)
        if not m: return ''
        e = re.search(r'<h2\b|<script|</main>', s.html[m.end():]); return s.html[m.start():m.end() + (e.start() if e else len(s.html))]
_S = {}
def src(slug): return _S.setdefault(slug, Src(slug)) if slug in _S or slug in IDX else None

# ---------------------------------------------------------------------------- one card from each kind of sheet
MODE = {'bus': '', 'town': ' m-town', 'coach': ' m-coach', 'tram': ' m-tram', 'trolley': ' m-trol', 'rail': ' m-rail'}
def article(cid, mode, badge, title, sub, n, unit, body, data=''):
    if str(n) == '1': unit = re.sub(r'^(bus|tram|train|trolleybus|vehicle)(?:es|s) ', r'\1 ', unit)
    return (f'<article class="card{MODE[mode]}" id="{E(cid)}" {data}><header><a class="badge{MODE[mode]}" href="#{E(cid)}">{E(badge)}</a>'
            f'<div class="hd"><h3>{title}</h3><p>{sub}</p></div><div class="cnt"><b>{E(n)}</b><span>{E(unit)}</span></div></header>{body}</article>')

def bus_card(h, mode, data):
    """an ODIS / PID card, kept word for word; only attributes are added"""
    return re.sub(r'<article class="card"', f'<article class="card{MODE[mode]}" {data}', h, count=1)

def rows_of(table):
    out = []
    for tr in re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', table): out.append(re.findall(r'<t[dh][^>]*>([\s\S]*?)</t[dh]>', tr))
    return out

def rail_entries(table):
    """Timetable entries table -> the PID entry table. Columns are read by heading (Also at is not always there)."""
    R = rows_of(table); hd = [text_of(x) for x in R[0]]; ix = {k: i for i, k in enumerate(hd)}
    al = 'Also at' in ix and any(len(r) > ix['Also at'] and r[ix['Also at']].strip() for r in R[1:])
    out = ''; last = None
    for r in R[1:]:
        g = lambda k: r[ix[k]] if k in ix and ix[k] < len(r) else ''
        dirn = text_of(g('Direction')).replace('towards ', '')
        if dirn != last: out += f'<tr class="brh"><td colspan="{5 if al else 4}">→ {E(dirn)}</td></tr>'; last = dirn
        out += (f'<tr><td>{g("Stop")}</td><td class="n sv">{g("Departure every")}</td><td class="n sv">{g("Offset")}</td>'
                + (f'<td class="sv">{g("Also at").strip() or "–"}</td>' if al else '') + f'<td class="fit">{g("Real time")}<br>{g("Stay")}</td></tr>')
    return ('<div class="tw0"><table class="st2 rl"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th>' + ('<th>Also at</th>' if al else '')
            + f'<th>Real time and stay</th></tr></thead><tbody>{out}</tbody></table></div>')

def rail_parts(sec):
    head = text_of(inner('h3', sec)).split(' · ')
    st = re.search(r'<p class="stations">([\s\S]*?)</p>', sec); st = st.group(1) if st else ''
    blocks = []                                     # (h4 text, html up to the next h4)
    ms = list(re.finditer(r'<h4>([\s\S]*?)</h4>', sec))
    for i, m in enumerate(ms): blocks.append((text_of(m.group(1)), sec[m.end():ms[i + 1].start() if i + 1 < len(ms) else len(sec)]))
    ent = next((b for b in blocks if b[0].startswith('Timetable entries')), ('', ''))
    trip = next((b for b in blocks if b[0].startswith('Round trip')), ('', ''))
    tail = sec[ms[-1].end():] if ms else sec
    tail = re.sub(r'^[\s\S]*?</table></div>', '', tail, count=1)
    notes = re.findall(r'<li>([\s\S]*?)</li>', inner('ul', tail) or '')
    real = re.findall(r'<p class="small muted">([\s\S]*?)</p>', tail)
    return dict(name=head[0], route=head[1] if len(head) > 1 else '', n=re.sub(r'\D', '', head[-1]) or '?', stations=st,
                entries=inner('table', ent[1]) and re.search(r'<table>[\s\S]*?</table>', ent[1]).group(0), trip=trip,
                notes=notes, real=real)

def rail_sched(p, label=None):
    t = re.search(r'<table>[\s\S]*?</table>', p['trip'][1]); t = t.group(0) if t else ''
    t = t.replace('<table>', '<table class="st2">')
    # the note on vehicles goes to the vehicle line; the rest reads as the card's text
    notes = [x for x in p['notes'] if not text_of(x).startswith('Vehicles:')]
    return (f'<div class="sched{" built" if label == "Built part" else ""}"><h4>{(E(label) + " · ") if label else ""}{E(p["route"])} · {E(p["n"])} vehicle{"" if str(p["n"]) == "1" else "s"}</h4>'
            + ''.join(f'<p class="lnote">{x}</p>' for x in notes)
            + rail_entries(p['entries'])
            + f'<details><summary>Round trip and stations</summary><p>{E(p["trip"][0])}</p><div class="tw0">{t}</div>'
            + f'<p class="win">{p["stations"]}</p>' + ''.join(f'<p class="win">{x}</p>' for x in p['real']) + '</details></div>')

def rail_card(slug, cid, data, full=None, sec=None, lead=''):
    sec = sec or src(slug).section(cid)
    p = rail_parts(sec)
    veh = next((text_of(x)[len('Vehicles:'):].strip() for x in p['notes'] if text_of(x).startswith('Vehicles:')), '')
    f = full and rail_parts(full)
    body = boards.block(full or sec, cid.removesuffix('-built')) + (f'<p class="lnote">{lead}</p>' if lead else '')
    if f:
        body += ('<p class="lnote"><b>Partly built.</b> The game has the track only for the built part; its values are the ones to type now. '
                 'The full line is the real train, for when the rest of the track is there.</p>'
                 + rail_sched(p, 'Built part') + rail_sched(f, 'Full line'))
    else: body += rail_sched(p)
    if veh: body += f'<p class="brsub">Vehicles</p><ul class="vs"><li class="v seen"><span class="vt">{E(veh)}</span></li></ul>'
    return article(f't-{cid}', 'rail', p['name'], E(f['route'] if f else p['route']), 'full line ' + E(f['n']) + ' trains' if f else E(re.sub(r'^.*(every \d+)(?: min)?.*$', r'\1 min', p['trip'][0])) if 'every' in p['trip'][0] else 'train', p['n'], 'buses needed' if 'NAD' in p['name'] else 'trains needed', body, data + (' data-part="1"' if f else ''))   # NAD = replacement buses on a train card

def tram_stops(stops, cid):
    L = (stops or {}).get(cid, []); by = {}
    for g in L: by.setdefault(g.get('sim') or g['line'], []).append(g)
    return ''.join((f'<p class="need"><b>{E(k)}</b></p>' if len(by) > 1 else '') + stops_html(chain(v)) for k, v in by.items())
def chain(legs):
    """legs in running order: each starts where the one before ends"""
    left = list(legs); out = [left.pop(0)] if left else []
    while left:
        k = next((i for i, g in enumerate(left) if g['fr'] == out[-1]['to']), 0); out.append(left.pop(k))
    return out
def stops_html(legs):
    """the whole round of one Simutrans line as a numbered list, the order the stops are typed in; termini bold, a stop only some
    trips make is named below"""
    if not legs: return ''
    li = ''; notes = []
    for i, g in enumerate(legs):
        nx = legs[(i + 1) % len(legs)]; last = g['stops'][-1]; joins = nx['stops'][0] == last and (i + 1 < len(legs) or g['to'] == legs[0]['fr'])
        seq = g['stops'][:-1] if joins else g['stops']
        for j, z in enumerate(seq):
            end = j == len(seq) - 1 and not joins and len(legs) > 1
            num = f' <small>(numbered {E(g["line"])} from here)</small>' if j == 0 and len({x['line'] for x in legs}) > 1 and (i == 0 or legs[i - 1]['line'] != g['line']) else ''      # stop 1 always has its number (owner, 28 Dec 2026)
            li += f'<li>{("<b>" + E(z) + "</b>") if j == 0 and not g.get("untimed") else E(z)}{num}{" <small>(everyone gets off)</small>" if end else ""}</li>'
        if g.get('show') and g.get('times'): notes.append(f'This variant: {g["fr"]} {", ".join(g["times"])}')
        for o in g.get('other', []):
            bit = ([f'skip {", ".join(o["without"])}'] if o['without'] else []) + ([f'also stop at {", ".join(o["also"])}'] if o['also'] else [])
            notes.append(f'Not this variant: {g["fr"]} {", ".join(o["times"])}, which {" and ".join(bit)}')
    n = li.count('<li>')
    closed = legs[-1]['to'] == legs[0]['fr']
    return (f'<div class="stops"><h5>Stops to build, in order ({n}) · bold = timed</h5><ol>{li}</ol>' + (f'<p>Then {E(legs[0]["fr"])} again, stop 1.</p>' if closed else '')
            + ''.join(f'<p>{E(x)}.</p>' for x in notes) + '</div>')

def city_tram_card(h, cid, data, mode='tram', stops=None):
    """Olomouc / Brno / Praha tram article (class lc) -> PID card"""
    lb = text_of(inner('span', h, 'lb')); n = text_of(inner('b', inner('div', h, 'cnt'))) ; unit = text_of(inner('span', inner('div', h, 'cnt')))
    routes = re.findall(r'<li>([\s\S]*?)</li>', inner('ul', h, 'routes'))
    title = '<br>'.join(E(text_of(re.search(r'<b>([\s\S]*?)</b>', r).group(1))) if len(routes) == 1 else E(text_of(r).split(' · ')[0]) for r in routes)
    sub = E('; '.join(text_of(re.sub(r'<b>[\s\S]*?</b>', '', r)).lstrip('· ') for r in routes) if len(routes) == 1 else '')
    need = text_of(inner('span', h, 'need')); call = ''.join(f'<p class="lnote">{x}</p>' for x in re.findall(r'<p class="callout[^"]*">([\s\S]*?)</p>', h))
    st = re.search(r'<table class="st">[\s\S]*?</table>', h); R = rows_of(st.group(0)); hd = [text_of(x) for x in R[0]]; ix = {k: i for i, k in enumerate(hd)}
    cur = None
    out = ''
    for r in R[1:]:
        g = lambda k: r[ix[k]] if k in ix and ix[k] < len(r) else ''
        ent = re.sub(r'<span class="lp st">(?!no loop)[\s\S]*?</span>', '', g('Terminus entry')); lp = text_of(' '.join(re.findall(r'<span class="lp[^"]*">([\s\S]*?)</span>', ent)))
        ent = re.sub(r'<span class="lp[^"]*">[\s\S]*?</span>', '', ent)
        ln = text_of(g('Line'))
        sm = [x for x in re.findall(r'<span class="lp st">([\s\S]*?)</span>', g('Terminus entry')) if not x.startswith('no loop')]
        if sm and sm[0] != cur: out += f'<tr class="brh"><td colspan="5">{E(text_of(sm[0]))}</td></tr>'; cur = sm[0]
        out += (f'<tr><td>{f"<b>{E(ln)}</b> " if ln else ""}{ent}<br><small>{E(lp)}</small></td><td class="n sv">{g("Departure every")}</td><td class="n sv">{g("Offset")}</td>'
                f'<td class="sv">{g("Also at")}</td><td class="fit">{g("Fit")}</td></tr>')
    lpn = [x for x in re.findall(r'<p class="lpn">([\s\S]*?)</p>', h) if not text_of(x).startswith('Loop terminus')]
    body = call + f'<div class="sched"><h4>Simutrans line {E(lb)} · {E(n)} {E(unit)}</h4>' + ''.join(f'<p class="lnote">{x}</p>' for x in lpn) + \
        f'<div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{out}</tbody></table></div><p class="need">{E(need)}</p>' + tram_stops(stops, cid) + '</div>'
    ct = re.search(r'<table class="ct">[\s\S]*?</table>', h); used = spare = ''
    if ct:
        for tr in re.findall(r'<tr\b[^>]*>[\s\S]*?</tr>', ct.group(0))[1:]:
            c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
            if len(c) < 2: continue
            for u in re.findall(r'<div class="unit[^"]*">([\s\S]*?)</div>', c[1]):
                v = re.search(r'<span class="veh" data-v="([^"]*)">([\s\S]*?)</span></span>', u) or re.search(r'<span class="veh" data-v="([^"]*)">([\s\S]*?)</span>', u)
                li = (f'<li class="v {"spare" if "spare" in tr or "not needed" in tr else "seen"}"><span class="num veh" data-v="{v.group(1)}"><b>{E(text_of(v.group(2)))}</b></span>'
                      f'<span class="vt">{inner("span", u, "vt")}</span><span class="pak">{inner("span", u, "pk")}</span>'
                      + (f'<span class="addn" style="color:var(--muted)">course {E(text_of(c[0]))}{(" · " + E(text_of(c[2]))) if len(c) > 2 and text_of(c[2]) else ""}</span>') + '</li>')
                if 'not needed' in tr or 'spare' in tr: spare += li
                else: used += li
    ns = spare.count('<li')
    body += f'<p class="brsub">Trams on {E(lb)}</p><ul class="vs">{used}</ul>' + (f'<details class="nn"><summary>{ns} more, not needed</summary><ul class="vs">{spare}</ul></details>' if spare else '')
    return article(cid, mode, lb, title, sub, n, f'{unit} needed', body, data)


def city_bus_schedules(s):
    """the city bus sheets keep the schedule in one table: {card id: [(line label small text, entry rows html, need text)]}"""
    sec = s.h2('schedule'); out = {}; cur = None; left = 0
    R = re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', sec); hd = [text_of(x) for x in re.findall(r'<th[^>]*>([\s\S]*?)</th>', R[0])]
    pdp = 'Stop type' not in hd       # Pardubice: no Stop type column, the "turn −1 min" chip sits in the entry cell; group heading rows
    for tr in R[1:]:
        cells = re.findall(r'<td([^>]*)>([\s\S]*?)</td>', tr)
        if not cells or (pdp and len(cells) == 1): continue
        if 'sl' in re.findall(r'class="([^"]*)"', cells[0][0])[:1] or 'class="sl"' in cells[0][0]:
            cid = re.search(r'href="#([^"]+)"', cells[0][1]).group(1); small = text_of(inner('small', cells[0][1]))
            left = int((re.search(r'rowspan="(\d+)"', cells[0][0]) or [0, '1'])[1])
            cur = dict(label=text_of(inner('span', cells[0][1], 'badge')), route=small, rows=[], need=cells[-1][1]); out.setdefault(cid, []).append(cur)
            cells = cells[1:-1]
        if pdp and len(cells) == 7:
            chip = re.search(r'<br>\s*<span class="chip loop">([\s\S]*?)</span>', cells[0][1])
            cells = [(cells[0][0], re.sub(r'<br>\s*<span class="chip loop">[\s\S]*?</span>', '', cells[0][1]))] + cells[1:4] + [('', chip.group(1) if chip else '')] + cells[4:]
        if len(cells) < 8: cur['note'] = cur.get('note', '') + ' '.join(text_of(c[1]) for c in cells); continue
        cur['rows'].append([c[1] for c in cells[:8]])
    return out

def city_bus_card(s, cid, data, mode='bus', scheds=None, stops=None):
    h = s.article(cid); lb = text_of(inner('span', h, 'badge')); n = text_of(inner('b', inner('div', h, 'count'))); unit = text_of(inner('span', inner('div', h, 'count')))
    title = inner('h3', h); pool = re.findall(r'<p class="pooltext">([\s\S]*?)</p>', h)
    pool = [re.sub(r'^\s*<span class="chip[^"]*">([\s\S]*?)</span>\s*', r'<b>\1:</b> ', x) for x in pool]
    body = ''.join(f'<p class="lnote">{x}</p>' for x in pool)
    for g in (scheds or {}).get(cid, []):
        out = ''
        for c in g['rows']:
            # stop entry, every, offset, also at, stop type, leave up to, per hour, match
            ent = re.sub(r'<br>\s*<span class="muted">to ([\s\S]*?)</span>', r' <span class="arr">→ \1</span>', c[0], count=1)
            out += (f'<tr><td>{ent}<br><small>{text_of(c[4])}</small></td><td class="n sv">{c[1]}</td><td class="n sv">{c[2]}</td><td class="sv">{c[3]}</td><td class="fit">{c[7]}</td></tr>')
        ndt = re.sub(r'<br>', '; ', g['need'])
        body += (f'<div class="sched"><h4>Simutrans line {E(g["label"])} · {E(g["route"])}</h4><div class="tw0"><table class="st2"><thead><tr><th>Entry</th><th class="n">Every</th><th class="n">Offset</th><th>Also at</th><th>Fit</th></tr></thead><tbody>{out}</tbody></table></div>'
                 f'<p class="need">{text_of(ndt)}{("<br>" + E(g["note"])) if g.get("note") else ""}</p>' + stops_html(chain((stops or {}).get(cid, []))) + '</div>')
    used = spare = ''
    tb = re.search(r'<table>[\s\S]*?</table>', h); kz = bool(tb) and '<th>Kurz</th>' in tb.group(0)     # Pardubice: Kurz first
    for tr in re.findall(r'<tr\b[^>]*>[\s\S]*?</tr>', tb.group(0))[1:] if tb else []:
        c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
        if len(c) < 2: continue
        if kz:
            k_ = text_of(c[0]); c = [c[0], c[1].replace(' <span class="chip des">designed</span>', ''), ' · '.join(x for x in ((f'course {E(k_)}' if k_ != '–' else ''), c[2]) if x.strip())] + c[3:]
        v = re.search(r'<span class="veh" data-v="([^"]*)">([\s\S]*?)</span>', c[1]); vd = text_of(inner('span', c[1], 'vd'))
        sp = '<tr class="spare"' in tr; des = 'chip des' in c[0] or (kz and 'chip des' in tr and not sp)
        vt = re.search(r'<span class="vt">([\s\S]*?)</span></span>|<span class="vt">([\s\S]*?)</span>', c[1]); vp = re.search(r'<span class="vp">([\s\S]*)</span>\s*</div>', c[1])
        nt = text_of(c[2]) if len(c) > 2 else ''
        li = (f'<li class="v {"spare" if sp else "added" if des else "seen"}"><span class="num veh" data-v="{v.group(1) if v else ""}"><b>{E(text_of(v.group(2)) if v else "?")}</b> {E(vd)}</span>'
              f'<span class="vt">{text_of(vt.group(0)) if vt else ""}</span><span class="pak">{text_of(vp.group(1)) if vp else ""}</span>'
              f'<span class="addn"{"" if des or sp else " style=" + chr(34) + "color:var(--ok)" + chr(34)}>{E(nt.replace("not needed Free, not needed:", "free:"))}</span></li>')
        if sp: spare += li
        else: used += li
    ns = spare.count('<li')
    body += f'<p class="brsub">{"Trolleybuses" if mode == "trolley" else "Buses"} on {E(lb)}</p><ul class="vs">{used}</ul>' + (f'<details class="nn"><summary>{ns} more, not needed</summary><ul class="vs">{spare}</ul></details>' if spare else '')
    return article(cid, mode, lb, title, '', n, f'{unit} needed', body, data)

def top_parts(h):
    """the elements of a card's body, in order"""
    out = []; at = 0
    while True:
        m = re.compile(r'<([a-z0-9]+)\b').search(h, at)
        if not m: return out
        el = element(h, m.start(), m.group(1)); out.append(el); at = m.start() + len(el)

def join_cards(cards, badges, g):
    """One card per real line (owner, 31 Dec 2026; kb/rules/city-fleet-sheets.md, "Splits, branches, pools"). The group's key `join`:
    [{id, label, cards: [[card id, name], ...], title?, lead?, alias?}, ...]: the cards of one real line become the card `id` with the real number `label`.
    Up front "N Simutrans lines" with the name, ends and count of each; then each line's notes, schedule, stops and vehicles in its own block; the not needed
    vehicles once at the bottom. A note that all the cards carry, and the note on how the records were split, stands once at the top. `lead`: the first card's first note describes the whole
    line. One card in `cards`: only its id and number change (33B -> 33). -> (cards, badges, how many cards fewer, {old name: new name}, {old id: new id})"""
    names = {}; ids = {}; less = 0
    pick = lambda h: (sorted(re.findall(r'<table class="st2">[\s\S]*?</table>', h)), sorted(re.findall(r'<ol>[\s\S]*?</ol>', h)), sorted(re.findall(r'<li class="v [\s\S]*?</li>', h)))
    for e in g['join']:
        P = []
        for cid, name in e['cards']:
            m = re.search(rf'<article\b[^>]*\bid="{re.escape(cid)}"[^>]*>', cards); assert m, cid
            h = element(cards, m.start(), 'article'); assert '<!--chg-->' not in h, (cid, 'has a change list')
            k = h.index('</header>') + 9; hd = h[:k]; old = text_of(inner('a', hd, 'badge')); num = re.match(r'\w*?\d+', e['label']).group(0)
            ti = re.sub(r'^\+ \d+ ', '', inner('h3', hd)); els = top_parts(h[k:h.rindex('</article>')]); assert ''.join(els) == h[k:h.rindex('</article>')], (cid, 'text outside the elements')
            els = [re.sub(r'(<h4>Simutrans line [^·<]*· )(?:\+ \d+ |' + num + ' )', r'\1', x, count=1) if x.startswith('<div class="sched"') else x for x in els]
            P.append(dict(h=h, tag=m.group(0), old=old, name=name, title=ti, sub=inner('p', hd), n=int(text_of(inner('b', inner('div', hd, 'cnt')))), unit=text_of(inner('span', inner('div', hd, 'cnt'))),
                          notes=[x for x in els if x.startswith('<p class="lnote"')], rest=[x for x in els if not x.startswith(('<p class="lnote"', '<details class="nn"'))],
                          spare=[y for x in els if x.startswith('<details class="nn"') for y in re.findall(r'<li class="v [\s\S]*?</li>', x)]))
            ids[cid] = e['id']
            if old != name: names[old] = name
        names.update(e.get('alias', {}))
        one = re.sub(r'^(bus|trolleybus|coach)(?:es)? needed$', r'\1', P[0]['unit']); many = one + 'es'; assert one in ('bus', 'trolleybus', 'coach'), P[0]['unit']
        subs = [x['sub'] for x in P if x['sub']]
        if subs and all(re.match(r'\d+× ', x) for x in subs):      # "3× Škoda 32 Tr · 12 m · 2× ...": one count of the whole card
            q = {}
            for x in subs:
                for c_, t_ in re.findall(r'(\d+)× (.*?)(?= · \d+× |$)', x): q[t_] = q.get(t_, 0) + int(c_)
            sub = ' · '.join(f'{c_}× {t_}' for t_, c_ in q.items())
        else: sub = ' · '.join(dict.fromkeys(y for x in subs for y in x.split(' · ')))
        body = ''
        if len(P) == 1: body = P[0]['h'][P[0]['h'].index('</header>') + 9:P[0]['h'].rindex('</article>')]; body = re.sub(r'(<h4>Simutrans line [^·<]*· )\+ \d+ ', r'\1', body)
        else:
            if e.get('lead'): body += P[0]['notes'].pop(0).replace('(this line)', f'({E(P[0]["name"])})')
            body += f'<p class="lnote"><b>{len(P)} Simutrans lines:</b>' + ''.join(f'<br><b>{E(x["name"])}</b> · {x["title"]} · {x["n"]} {one if x["n"] == 1 else many}' for x in P) + '</p>'
            every = [n_ for x in P for n_ in dict.fromkeys(x['notes'])]; common = [n_ for n_ in dict.fromkeys(every) if every.count(n_) == len(P) or every.count(n_) > 1 and '<b>split' in n_]
            body += ''.join(common)
            for x in P:
                own = ''.join(n_ for n_ in x['notes'] if n_ not in common); q = next(i_ for i_, y in enumerate(x['rest']) if y.startswith('<div class="sched"'))
                x['rest'][q] = x['rest'][q].replace('</h4>', '</h4>' + own, 1); body += ''.join(x['rest'])
            sp_ = [y for x in P for y in x['spare']]
            if sp_: body += f'<details class="nn"><summary>{len(sp_)} more, not needed</summary><ul class="vs">{"".join(sp_)}</ul></details>'
        data = ' '.join(re.findall(r'\bdata-[a-z]+="[^"]*"', P[0]['tag']))
        new = article(e['id'], g['mode'], e['label'], e.get('title') or ' / '.join(dict.fromkeys(x['title'] for x in P)), sub, sum(x['n'] for x in P), many + ' needed', body, data)
        assert pick(new) == pick(''.join(x['h'] for x in P)), (e['id'], 'a schedule, stop list or vehicle differs after joining')
        for q, x in enumerate(P):
            cards = cards.replace(x['h'], new if not q else '', 1)
            m = re.search(rf'<a class="badge[^>]*href="#{re.escape(e["cards"][q][0])}">[\s\S]*?</a>', badges)
            badges = badges.replace(m.group(0), '' if q else re.sub(r'href="[^"]*">[\s\S]*', '', m.group(0)) + f'href="#{E(e["id"])}">{E(e["label"])}</a>', 1)
        less += len(P) - 1
    return cards, badges, less, names, ids

def branch_names(page, names, ids):
    """a sheet's own names of branch lines (1D) are no real line numbers: everywhere on the page the text says "1 Dražkovice" and links lead to the line's card"""
    for a, z in ids.items(): page = page.replace(f'href="#{a}"', f'href="#{z}"')
    for a in sorted(names, key=len, reverse=True):      # text only, never in a tag; "Urbanway 12M", "Citelis 12M", "LE City 12M" are vehicle types
        page = re.sub(r'(<(?:script|style)\b[\s\S]*?</(?:script|style)>|<[^>]*>)|(?<![\w-])(?<!way )(?<!Citelis )(?<!City )' + re.escape(E(a)) + r'(?![\w-])', lambda m: m.group(1) or E(names[a]), page)
    return page.replace('<header class="top">', '<style>.lhead .badge,.batcard .badge{white-space:nowrap;max-width:none;height:auto}</style>\n<header class="top">', 1)      # a name is longer than a number

def cards_page(name):
    """the page the card checks read: with a `join` the page before joining (every source card by itself), else the page"""
    f = os.path.join(HERE, 'data', name + '_cards.html'); sp = json.load(open(os.path.join(HERE, 'sheets', name + '.json'), encoding='utf-8'))
    return f if any(g.get('join') for g in sp['groups']) else os.path.join(ROOT, sp['output'])

# ---------------------------------------------------------------------------- the page
CSS = """<style>
.badge.m-tram,.card.m-tram .badge{background:#7a2e8e}.badge.m-rail,.card.m-rail .badge{background:#1f4e8c}.badge.m-town,.card.m-town .badge{background:#1f6f5c}
.badge.m-coach,.card.m-coach .badge{background:#8a5a12}.badge.m-trol,.card.m-trol .badge{background:#2f7d4f}
.card.m-rail .badge,.card.m-tram .badge{white-space:nowrap}
.card .badge{color:#fff}
@media (max-width:560px){.card>header{flex-wrap:wrap}.card>header>.badge{max-width:100%}.card>header>.hd{flex:1 1 50%;min-width:50%}}
.sched.built{outline:2px solid var(--ok)}
.gs{display:inline-block;font:600 11px var(--font-display);text-transform:uppercase;letter-spacing:.07em;padding:2px 8px;border-radius:999px;margin-top:5px;border:1px solid transparent}
.gs.built{background:color-mix(in srgb,var(--ok) 18%,transparent);color:var(--ok);border-color:var(--ok)}
.gs.changed{background:var(--warn-soft,#fbefd9);color:var(--warn);border-color:var(--warn)}
.gs.none{color:var(--muted);border-color:var(--rule2)}
.gs.unrec{color:var(--ink2);border-color:var(--rule2);border-style:dashed}
.nav.lines a[data-st="none"]{opacity:.45}.nav.lines a[data-st="changed"]{box-shadow:0 0 0 2px var(--warn)}.nav.lines a[data-st="built"]{box-shadow:inset 0 -3px 0 rgba(255,255,255,.75)}
.gfilter{display:flex;gap:4px;flex-wrap:wrap}.gfilter button{font:600 13px var(--font-display);padding:4px 10px;border:1px solid var(--rule2);border-radius:999px;background:var(--surface);color:var(--ink2);cursor:pointer}
.gfilter button[aria-pressed="true"]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
article.card[hidden]{display:none}
h2.grp{border-top:3px solid var(--rule2);padding-top:12px}
h2.grp small{font:500 15px var(--font-body);color:var(--muted);margin-left:8px}
.st2 td.sv small.real,.st2 small.real{display:block}
.st2 td small.real{white-space:normal}
.controls .nav.lines .lab{flex-shrink:0;margin-left:10px}.controls .nav.lines .lab:first-child{margin-left:0}
.chgbox{display:none;margin:4px 16px 0;padding:8px 12px;background:var(--warn-soft,#fbefd9);border-left:3px solid var(--warn);border-radius:0 6px 6px 0;font-size:13px;color:var(--ink)}
.chgbox p{font:600 12px var(--font-display);text-transform:uppercase;letter-spacing:.08em;color:var(--warn)}.chgbox ul{margin:4px 0 0;padding-left:18px}
article.card[data-st="changed"] .chgbox{display:block}
.st2.rl td:first-child{min-width:130px}tr.brh td{border-bottom:1px solid var(--rule2)}.st2 tr.brh td{background:transparent;padding-top:10px}
.nav.dnav a.grpl{background:var(--ink);color:var(--bg)}.nav.dnav a.grpl b{color:inherit;opacity:.7}
.stops{margin:8px 0 4px;padding-top:8px;border-top:1px solid var(--rule2)}.stops h5{margin:0 0 4px;font:600 12px var(--font-display);text-transform:uppercase;letter-spacing:.08em;color:var(--muted)}.stops ol{margin:0;padding-left:30px;font-size:13px;columns:2 190px;column-gap:22px}.stops li{break-inside:avoid}.stops p{font-size:12.5px;color:var(--ink2);margin-top:4px}
.scroll,.tw{overflow-x:auto;max-width:100%}.st2 td:first-child{min-width:104px}
.sub.how{max-width:86ch;margin:14px 0 0;color:var(--ink2)}
.demo{border-left:3px solid var(--warn);padding-left:10px}
</style>"""
JS = r"""<script>
(function(){
  var snap=JSON.parse(document.getElementById('gamereg').textContent);
  var NAME={built:'built',changed:'changed',none:'not built',unrec:'not recorded'};
  function paint(reg){
    var counts={built:0,changed:0,none:0,unrec:0};
    document.querySelectorAll('article.card[data-src]').forEach(function(c){
      var k=c.dataset.src.split('#'),e=reg[k[0]],m=e&&e.lines&&e.lines[k[1]],st=!e?(c.dataset.new?'none':'unrec'):!m?'none':(m.hash===c.dataset.hash?'built':'changed');
      c.dataset.st=st;counts[st]++;
      var g=c.querySelector('.gs');if(!g){g=document.createElement('span');c.querySelector('.hd').appendChild(g)}
      g.className='gs '+st;var pt=c.dataset.part&&m;g.textContent=(pt?'partly built'+(st==='changed'?', changed':''):NAME[st])+(m&&st!=='none'?' · '+m.at:'');
      document.querySelectorAll('.nav.lines a[href="#'+CSS.escape(c.id)+'"],.nav.lines a[href="#'+c.id+'"]').forEach(function(a){a.dataset.st=st;a.title=NAME[st]});
    });
    ['built','changed','none','unrec'].forEach(function(s){var b=document.querySelector('.gfilter [data-f="'+s+'"]');if(b){b.hidden=!counts[s];b.textContent=NAME[s]+' '+counts[s]}});
    var t=document.getElementById('nbuilt');if(t)t.textContent=counts.built+counts.changed;
  }
  paint(snap);
  fetch('/api/built',{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(function(j){if(j&&j.register&&j.register.sheets)paint(j.register.sheets)}).catch(function(){});
  var bs=[].slice.call(document.querySelectorAll('.gfilter button'));
  bs.forEach(function(b){b.addEventListener('click',function(){
    bs.forEach(function(x){x.setAttribute('aria-pressed',x===b)});var f=b.dataset.f;
    document.querySelectorAll('article.card[data-src]').forEach(function(c){c.hidden=f!=='all'&&c.dataset.st!==f});
    document.querySelectorAll('h2.grp').forEach(function(h){var g=h.nextElementSibling;while(g&&!g.classList.contains('grid'))g=g.nextElementSibling;h.style.display=g&&g.querySelector('article:not([hidden])')?'':'none'});
  })});
})();
</script>"""
OLD_JS = re.search(r'<script>[\s\S]*?</script>\s*$', open(os.path.join(ROOT, 'PID Benesovsko.html'), encoding='utf-8').read().rstrip()).group(0)

def build(name, joined=True):
    sp = json.load(open(os.path.join(HERE, 'sheets', name + '.json'), encoding='utf-8')); has_join = any(g.get('join') for g in sp['groups']); names = {}; ids = {}
    if has_join and joined: build(name, False)      # first the page with every source card by itself, for the checks (cards_page)
    style = open(os.path.join(PIPE, 'pid-regional', 'scripts', 'style.html'), encoding='utf-8').read().replace('{{TITLE}}', E(sp['page_title']))
    stops_ = json.load(open(os.path.join(HERE, 'data', sp['stops']), encoding='utf-8')) if sp.get('stops') else None
    nav = body = ''; seen = []; used = {}; total = 0; reg = {}
    for g in sp['groups']:
        cards = ''; badges = ''
        for c in g['cards']:
            slug, cid = c[0], c[1]; opt = c[2] if len(c) > 2 else {}
            if slug.startswith('%'):        # a card drawn by a sheet's own adapter: kraj/adapters/<name>.py card(cid, opt, spec, group) -> article html
                import importlib
                mod = importlib.import_module('adapters.' + slug[1:])
                h = mod.card(cid, opt, sp, g)
                h = h.replace('data-hash="HASH"', f'data-hash="{thash(h)}"', 1)
                cid_out = re.search(r'\bid="([^"]+)"', h).group(1); assert cid_out not in seen, cid_out
                seen.append(cid_out); total += 1; lab = text_of(inner('a', h, 'badge')); badges += f'<a class="badge sm{MODE[g["mode"]]}" href="#{E(cid_out)}">{E(lab)}</a>'; cards += h; continue
            if slug.startswith('@'):        # a line that has no sheet yet: drawn here, its home is this sheet
                data = f'data-src="{E(sp["slug"])}#{E(("t-" if g["mode"] == "rail" else "") + cid)}" data-hash="HASH" data-new="1"'
                if g['mode'] == 'rail':
                    d = json.load(open(os.path.join(HERE, 'data', slug[1:] + '.json'), encoding='utf-8'))['areas_html']
                    def sec_(i):
                        m = re.search(rf'<h3 id="{re.escape(i)}">', d)
                        if not m: return None
                        e = re.search(r'<h[23]\b', d[m.end():]); return d[m.start():m.end() + (e.start() if e else len(d))]
                    # a new line whose track is in the game only in part: its part has the id <id>-built (Built part + Full line)
                    bp = sec_(cid + '-built')
                    h = rail_card(slug, cid, data, full=sec_(cid), sec=bp, lead=opt.get('lead', '')) if bp else rail_card(slug, cid, data, sec=sec_(cid), lead=opt.get('lead', ''))
                else:
                    reg_ = _REG.setdefault(slug[1:], regional.Region(slug[1:])); lab_, title_, sub_, n_, body_ = reg_.card(cid[2:], opt.get('label'))
                    h = article(cid, g['mode'], lab_, title_, sub_, n_, 'buses needed', body_, data)
                    if g.get('trolley_words'):      # Jihlava, 28 Dec 2026: a page of kraj/regional.py with trolleybuses
                        for a_, b_ in (('Buses on ', 'Trolleybuses on '), ('>buses needed<', '>trolleybuses needed<'), ('>bus needed<', '>trolleybus needed<'), ('no real bus at ', 'no real trolleybus at '), ('no real bus on ', 'no real trolleybus on '), ('A bus that starts', 'A trolleybus that starts')): h = h.replace(a_, b_)
                        h = re.sub(r'(every \d+(?: min)?(?:,| ·) \d+) bus(es)?\b', lambda m_: f'{m_[1]} trolleybus{m_[2] or ""}', h)
                h = h.replace('data-hash="HASH"', f'data-hash="{thash(h)}"', 1)
                cid_out = re.search(r'\bid="([^"]+)"', h).group(1); assert cid_out not in seen, cid_out
                seen.append(cid_out); total += 1; lab = text_of(inner('a', h, 'badge')); badges += f'<a class="badge sm{MODE[g["mode"]]}" href="#{E(cid_out)}">{E(lab)}</a>'; cards += h; continue
            s = src(slug); info = s.lines.get('t-' + cid if opt.get('page_card') else cid) or {'hash': thash(s.article(cid))}; reg[slug] = REG.get(slug)
            data = f'data-src="{E(slug)}#{E(cid)}" data-hash="{E(info["hash"])}"'
            if opt.get('file'):
                h = open(os.path.join(HERE, opt['file']), encoding='utf-8').read()
                if g['mode'] == 'rail':      # a card drawn ahead by its spec script: its Line number block is always today's
                    h = re.sub(r'<!--(lineno|razeni)-->[\s\S]*?<!--/\1-->', '', h).replace('</header>', '</header>' + boards.block(s.section(cid), cid), 1)
                    h = re.sub(r'data-hash="[^"]*"', f'data-hash="{E(info["hash"])}"', h, count=1)      # and the source card's hash of today, or a built card reads as changed
            elif opt.get('page_card'):      # a train card of another per-kraj page, word for word with that page's mark (S31 of Brno-venkov on Žďársko, 28 Dec 2026); the spec names the page in keep_register
                h = s.article('t-' + cid); assert h and f'data-src="{slug}#t-{cid}"' in h, (slug, cid)
            elif g['mode'] == 'rail':
                full = None
                if opt.get('full'):
                    d = json.load(open(os.path.join(HERE, 'data', opt['full']['json']), encoding='utf-8'))['areas_html']
                    m = re.search(rf'<h3 id="{opt["full"]["id"]}">', d); e = re.search(r'<h[23]\b', d[m.end():]); full = d[m.start():m.end() + (e.start() if e else len(d))]
                h = rail_card(slug, cid, data, full); out_id = f't-{cid}'
            elif g['mode'] in ('tram',) : h = city_tram_card(s.article(cid), cid, data, stops=stops_); out_id = cid
            elif opt.get('city_bus') or g.get('city_bus'):
                sc = _SCHED.setdefault(slug, city_bus_schedules(s)); h = city_bus_card(s, cid, data, g['mode'], sc, stops_)
            else: h = bus_card(s.article(cid), g['mode'], data)
            ch = _CHG.setdefault(slug, change_items(slug)).get(cid)
            if ch and '<!--lineno-->' in h:      # the Line number block says it already
                ch = re.sub(r'<li>Board tab \([\s\S]*?</li>', '', ch); ch = ch if '<li' in ch else ''
            if ch: h = h.replace('</header>', f'</header><!--chg--><div class="chgbox"><p>Changed since you built it. To type:</p>{ch}</div><!--/chg-->', 1)
            cid_out = re.search(r'\bid="([^"]+)"', h).group(1)
            assert cid_out not in seen, (cid_out, 'twice'); seen.append(cid_out); total += 1
            lab = text_of(inner('a', h, 'badge')); badges += f'<a class="badge sm{MODE[g["mode"]]}" href="#{E(cid_out)}">{E(lab)}</a>'
            cards += h
            if g['mode'] != 'rail':
                # a card converted from a city sheet must keep its text's numbers: the hash of the source card travels as data-hash only
                if not opt.get('city_bus') and not g.get('city_bus') and g['mode'] != 'tram': assert thash(re.sub(r'<!--chg-->[\s\S]*?<!--/chg-->', '', h)) == info['hash'], (slug, cid, 'text changed')
        g['_n'] = len(g['cards'])
        if g.get('join') and joined:
            cards, badges, less, n_, i_ = join_cards(cards, badges, g); g['_n'] -= less; total -= less; names.update(n_); ids.update(i_)
        nav += f'<span class="lab">{E(g["label"])}</span>{badges}'
        body += f'<h2 class="grp" id="g-{E(g["id"])}">{E(g["title"])}<small>{g["_n"]}</small></h2>' + (f'<p class="sub">{g["sub"]}</p>' if g.get('sub') else '') + (f'<!--lineno--><p class="sub">{boards.HOW}</p><!--/lineno-->' if g['mode'] == 'rail' else '') + f'<div class="grid">{cards}</div>'
    secs = ''; snav = ''
    for x in sp.get('sections', []):
        if x.get('region') and x['id'] == 'depots': x['id_fn'] = 'ops'
        if 'html' in x: h = x['html']
        elif 'region' in x: h = getattr(_REG[x['region']], x.get('id_fn', x['id']) + '_html')()
        else:
            h = src(x['from']).h2(x['id'])
            for cid_ in x.get('drop_vl', []):   # a line gone from the page (18 Dec 2026: X9): its rows in a carried garage / pak list
                while (i_ := h.find(f'<div class="vl"><a class="lb sm" href="#{cid_}">')) >= 0: h = h[:i_] + h[i_ + len(element(h, i_, 'div')):]
            if x.get('only_cards'):      # a change list with one <li> per card: keep this sheet's cards
                h = only_items(h, x['only_cards'], x.get('rename', ''), x.get('title'))
            if not h: continue
        if x.get('h2'): h = re.sub(r'(<h2[^>]*>).*?(</h2>)', lambda m: m.group(1) + E(x['h2']) + m.group(2), h, count=1, flags=re.S)   # its own heading where a page takes the same section from two sheets
        if x.get('new_id'): h = re.sub(r'<h2([^>]*?) id="[^"]*"', rf'<h2\1 id="{x["new_id"]}"', h, count=1)
        x['_h'] = h
    for x in sp.get('sections', []):
        if '_h' in x: snav += f'<a href="#{E(x.get("new_id") or x["id"])}">{E(x["nav"])}</a>'
    snav = ''.join(f'<a class="grpl" href="#g-{E(g["id"])}">{E(g["label"])} <b>{g["_n"]}</b></a>' for g in sp['groups']) + snav
    top = ''.join(x['_h'] for x in sp['sections'] if x.get('_h') and x.get('place') == 'top'); bot = ''.join(x['_h'] for x in sp['sections'] if x.get('_h') and x.get('place') != 'top')
    if name in works_2027.PAGES:      # the long closures on the train lines of this page (28 Dec 2026)
        wk = works_2027.block({m_.group(1): (text_of(re.search(r'<a class="badge[^>]*>[\s\S]*?</a>', m_.group(0)).group(0)), '#t-' + m_.group(1)) for m_ in re.finditer(r'<article[^>]*id="t-([^"]+)"[\s\S]*?</header>', body)})
        if wk: bot = '<h2 id="works">Train works in 2027</h2>' + wk.replace('<p>', '<p class="sub">').replace('<ul>', '<ul class="sub" style="padding-left:20px">') + bot; snav += '<a href="#works">Train works 2027</a>'
    stats = ''.join(f'<div class="stat"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in sp.get('stats', [])) + f'<div class="stat"><b id="nbuilt">–</b><span>of {total} cards in the game</span></div>'
    page = f"""{style}
{CSS}{boards.CSS}
<header class="top"><div style="flex:1;min-width:min(100%,420px)"><p class="eyebrow">{E(sp['eyebrow'])}</p><h1>{E(sp['title'])}</h1><p class="lede">{sp['lede']}</p></div><div class="stats">{stats}</div></header>
<div class="controls">
  <nav class="nav lines" aria-label="Lines">{nav}</nav>
  <nav class="nav dnav" aria-label="Sections">{snav}</nav>
  <div class="gfilter" role="group" aria-label="In the game"><button data-f="all" aria-pressed="true">all {total}</button><button data-f="built"></button><button data-f="changed"></button><button data-f="none"></button><button data-f="unrec"></button></div>
  <input type="search" id="q" placeholder="Find vehicle, e.g. 9513" aria-label="Find vehicle number"><span id="hits" aria-live="polite"></span>
</div>
{''.join('<p class="sub how">' + x + '</p>' for x in sp.get('how', []))}
{top}
{body}
{bot}
<script type="application/json" id="gamereg">{json.dumps({k: {'lines': {i: {'at': m.get('at'), 'hash': m['hash']} for i, m in (v.get('lines') or {}).items()}} for k, v in reg.items() if v}, ensure_ascii=False).replace('<', chr(92) + 'u003c')}</script>
{JS}
{OLD_JS}
"""
    page = page.replace('</head>', '')
    if ids: page = branch_names(page, names, ids)
    if sp.get('register') or name in OWN_REGISTER: page = own_register(page, dict(sp, register=sp.get('register') or site_slug(sp['output'])))
    out = os.path.join(ROOT, sp['output']) if joined or not has_join else cards_page(name); open(out, 'w', encoding='utf-8').write(page)
    print(name, '->', sp['output'], total, 'cards', {g['id']: g['_n'] for g in sp['groups']}, len(page), '' if joined else '(before joining)')
_SCHED = {}; _REG = {}

# Pages that keep their own built marks (the sheets they replaced left the site on 18 Dec 2026). Their register name is the site
# slug of the output file, as tools/sync.mjs makes it.
OWN_REGISTER = {'praha-koleje', 'praha-bus', 'mlada-boleslav', 'benesovsko', 'pribramsko', 'praha-zapad', 'berounsko-rakovnicko',
                'kladensko', 'melnicko', 'mladoboleslavsko', 'nymbursko', 'kolinsko', 'kutnohorsko', 'praha-vychod',
                'brno-koleje', 'brno-bus',   # Jihomoravský, 18 Dec 2026: the old Brno sheets leave the site
                'ostrava-koleje', 'ostrava-bus', 'havirov', 'karvinsko', 'frydek-mistek', 'trinec', 'frydecko-tesinsko', 'opava', 'opavsko',
                'novojicinsko', 'bruntalsko',   # Moravskoslezský, 22 Dec 2026: the old Ostrava, Havířov and ODIS sheets leave the site
                'olomouc', 'olomoucko', 'prostejovsko', 'prerovsko', 'sumpersko-jesenicko', 'zabrezsko',
                'zlin', 'zlinsko', 'kromerizsko', 'slovacko', 'valassko', 'pardubice', 'pardubicko', 'chrudimsko', 'svitavsko', 'orlickoustecko',
                'hradec', 'hradecko-jicinsko', 'nachodsko', 'rychnovsko', 'trutnovsko'}   # Olomoucký, 22 Dec 2026: the two old Olomouc sheets leave the site
def site_slug(fn):
    import unicodedata
    t = ''.join(ch for ch in unicodedata.normalize('NFD', re.sub(r'\.html$', '', fn, flags=re.I)) if not unicodedata.combining(ch))
    return re.sub(r'^-|-$', '', re.sub(r'[^a-z0-9]+', '-', t.lower()))

def as_source(page):
    """A page with its own register read as if its cards still pointed at their sources (for the check scripts, which prove each
    card against its source card): data-src / data-hash become data-from / data-fromhash where a card has them."""
    def one(m):
        t = m.group(0); f = re.search(r'\sdata-from="([^"]*)"', t); fh = re.search(r'\sdata-fromhash="([^"]*)"', t)
        if not f: return t
        t = re.sub(r'\sdata-src="[^"]*"', f' data-src="{f.group(1)}"', t, count=1)
        t = re.sub(r'\sdata-hash="[^"]*"', f' data-hash="{fh.group(1) if fh else ""}"', t, count=1)
        return re.sub(r'\sdata-from(?:hash)?="[^"]*"', '', t)
    return re.sub(r'<article\b[^>]*\bdata-from="[^"]*"[^>]*>', one, page)

def own_register(page, sp):
    """The page keeps its own built marks (spec key `register` = its site slug; 18 Dec 2026, when the Praha and Středočeský
    pages replaced the old sheets on the site). Every card whose source sheet is not in `keep_register` (default: the rail sheets
    that stay on the site) reads its mark from this page's register entry under its own card id: data-src="<register>#<id>",
    data-hash = the card's own text hash (tools/lines.mjs). data-from / data-fromhash keep where it came from and that card's hash:
    the repo's tools/carry-kraj-marks.mjs moves the owner's old marks over with them."""
    slug = sp['register']; keep = set(sp.get('keep_register', ['trains-pid', 'trains-long-distance']))
    out = []; at = 0; reg = {}
    for m in re.finditer(r'<article\b[^>]*\bdata-src="([^"]+)"[^>]*>', page):
        if m.start() < at: continue
        src_ = html.unescape(m.group(1)); sslug = src_.split('#')[0]
        if sslug in keep: reg[sslug] = REG.get(sslug); continue
        cid = re.search(r'\bid="([^"]+)"', m.group(0)).group(1)
        el = element(page, m.start(), 'article')
        oh = re.search(r'\bdata-hash="([^"]*)"', m.group(0)); oh = oh.group(1) if oh else ''
        tag = re.sub(r'\sdata-src="[^"]*"', f' data-src="{E(slug)}#{E(cid)}"', m.group(0), count=1)
        tag = re.sub(r'\sdata-hash="[^"]*"', f' data-hash="{thash(el)}"', tag, count=1)
        if sslug != slug: tag = tag[:-1] + f' data-from="{E(src_)}" data-fromhash="{E(oh)}">'
        out.append(page[at:m.start()] + tag); at = m.end()
    page = ''.join(out) + page[at:]
    reg[slug] = REG.get(slug)
    # a change-list entry of a card that the register has as built with this very card's hash is typed already (or had nothing to
    # type): drop it, one entry per amber line (in-game.md; 18 Dec 2026, cards restored to their built form)
    # Only the pages whose bus change list is the retired PID sheet's, cut by benesovsko_text.changed(): elsewhere an entry of a ticked
    # card can still hold work (Praha buses 104: build the stop first), and those pages' own checks read their lists.
    mine = (REG.get(slug) or {}).get('lines') or {} if slug in ('benesovsko', 'pribramsko', 'praha-zapad') else {}
    for m in re.finditer(r'<article\b[^>]*\bdata-src="([^"#]+)#([^"]+)"[^>]*\bdata-hash="([^"]*)"', page):
        if m.group(1) != slug or (mine.get(m.group(2)) or {}).get('hash') != m.group(3): continue
        for _ in range(9):
            k = re.search(r'<li\b[^>]*\bid="chg-' + re.escape(m.group(2)) + r'"', page)
            if not k: break
            el = element(page, k.start(), 'li'); page = page[:k.start()] + page[k.start() + len(el):]
    snap = json.dumps({k: {'lines': {i: {'at': m_.get('at'), 'hash': m_['hash']} for i, m_ in (v.get('lines') or {}).items()}} for k, v in reg.items() if v}, ensure_ascii=False).replace('<', chr(92) + 'u003c')
    return re.sub(r'(<script type="application/json" id="gamereg">)[\s\S]*?(</script>)', lambda m_: m_.group(1) + snap + m_.group(2), page, count=1)

def change_items(slug):
    """{card id: <ul> of what to type} from a sheet's own change list"""
    h = src(slug).h2('changes'); out = {}
    if '<ul' not in h: return out
    lst = h[h.index('<ul'):]; d = 0
    for m in re.finditer(r'<(/?)(ul|li)\b[^>]*>', lst):
        if m.group(2) == 'ul': d += -1 if m.group(1) else 1
        elif not m.group(1) and d == 1:
            li = element(lst, m.start(), 'li')
            k = re.search(r'id="chg-([^"]+)"', li[:200]) or re.search(r'href="#([^"]+)"', li)
            u = re.search(r'<ul>[\s\S]*</ul>', li)
            if k and u: out[k.group(1)] = u.group(0)
    return out
_CHG = {}

def only_items(h, cards, prefix, title):
    """a change-list section cut to the entries of this sheet's cards (entries keyed by id="chg-<card>" or by href="#<card>")"""
    hd = re.match(r'<h2[^>]*>[\s\S]*?</h2>', h).group(0); items = []
    lst = h[h.index('<ul'):]; st = [m.start() for m in re.finditer(r'<li\b', lst)]
    d = 0; pos = re.search(r'<ul[^>]*>', lst).end()
    # top-level <li> elements
    for m in re.finditer(r'<(/?)(ul|li)\b[^>]*>', lst):
        if m.group(2) == 'ul': d += -1 if m.group(1) else 1
        elif not m.group(1) and d == 1:
            li = element(lst, m.start(), 'li'); items.append(li)
    keep = []
    for li in items:
        k = re.search(r'id="chg-([^"]+)"', li[:200]); k = k.group(1) if k else (re.search(r'href="#([^"]+)"', li) or [0, ''])[1]
        if k in cards: keep.append(re.sub(r'(href="#)([^"]+)"', rf'\g<1>{prefix}\2"', li, count=1))
    if not keep: return ''
    return f'<h2 id="chg">{E(title) if title else text_of(hd)}</h2><ul class="sub" style="padding-left:20px">{"".join(keep)}</ul>'

if __name__ == '__main__':
    for n in sys.argv[1:]: build(n)

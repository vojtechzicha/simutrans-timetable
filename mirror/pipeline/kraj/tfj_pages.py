"""Writes sheets/frydek-mistek.json, sheets/trinec.json and sheets/frydecko-tesinsko.json from the 15 Dec 2026 state of the ODIS Těšínsko /
Třinecko / Frýdecko sheet (odis-regional-tfj/states/2026-12-15).   python3 -X utf8 kraj/tfj_pages.py (after tfj_stops.py); then build.py, check.py,
tfj_check.py (tfj_build.py runs all of it). Cards are drawn by adapters/<page>.py (tfj_common.py), their buses come from registers/MSK (tfj_buses.py). The "To check" tables are worked out by tfj_check.fit(): real trips with no slot
within 10 minutes, slots with no real bus, trips that start or end elsewhere. Trains: data/frydecko-tesinsko_rail.json when it is there, else the
cards of the ODIS train sheet."""
import collections, glob, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(PIPE, 'odis-regional-tfj', 'authoring'))
from tfj_check import fit, hm, stopname
from notes_2026_12_22 import NOTES, LEFT, ONEWAY, NOLINE
E = lambda s: html.escape(str(s), quote=False); L0 = lambda L: 'l' + ('' if L in ('383', '387') else '-') + L
F = fit(); S = F['S']; COV = json.load(open(os.path.join(HERE, 'data', 'tfj_cover.json'), encoding='utf-8'))
LINES = [L for L in S if not L.startswith('_')]; num = lambda L: int(re.sub(r'\D', '', L))
LIC = json.load(open(os.path.join(PIPE, 'odis-regional-tfj', 'states', '2026-12-15', 'data', 'derived', 'line_class.json'), encoding='utf-8'))
def short(x):
    """the stop without its town, unless that leaves only a generic name"""
    x = stopname(x)
    t = x.split(', ', 1)[-1]
    return x if re.match(r'(autobusová stanice|železniční stanice|autobusové nádraží|konečná|střed|náměstí|škola|centrum|kostel|točna|pošta|parkoviště|transformátor|obchod|křižovatka|pila|obecní úřad|přehrada|zámeček|ves)', t, re.I) else t
# ---- how far a plain interval is from the real minutes, per Simutrans line
ghost = collections.defaultdict(list)
for g in F['ghosts']: ghost[(g['H'], g['sim'])].append(g)
host = {}                                  # public line -> the cards its trips are on
for l in F['legs']:
    for q in l['nums']: host.setdefault(q, set()).add(l['H'])
def other_hour(g, m, P):
    """a pad of an every-480 line: the real trip at another hour of the day it stands for (the nearest minute)"""
    got = []
    for t in F['all']:
        if t['L'] in {q for l in F['legs'] if l['g']['fr'] == g['fr'] and l['sim'] == g['sim'] for q in l['nums']} and g['fr'] in t['st'][:-1]:
            i = t['st'].index(g['fr']); d = t['tm'][i]
            if (d - m) % 480 <= 3 or (m - d) % 480 <= 3:
                if not 720 <= d < 1200 and any(z in t['st'][i + 1:] for z in [g['to']] + [x for l in F['legs'] if l['g']['fr'] == g['fr'] and l['sim'] == g['sim'] for x in l['st'][len(l['st']) // 2:]]): got.append((min((d - m) % 480, (m - d) % 480), d))
    return min(got)[1] if got else None
ENDS = {frozenset((l['g']['fr'], l['g']['to'])) for l in F['legs']}
def hop_(t):
    """a short hop on the road of other trips (up to 15 minutes, not between two terminals): named, not typed"""
    return t['tm'][-1] - t['tm'][0] <= 15 and frozenset((t['st'][0], t['st'][-1])) not in ENDS
def check_rows(cards):
    out = []
    for H in sorted(cards, key=num):
        nums = sorted({q for l in F['legs'] if l['H'] == H for q in l['nums']})
        # real trips of the card's own number (a joined number is listed on its own card), and of numbers that have no card
        own = [q for q in nums if q == H or q not in S]
        no = [t for t in F['trips'] if t['L'] in own and not t['served'] and not hop_(t)]
        a = collections.defaultdict(list)
        for t in no: a[(t['L'], short(t['st'][0]), short(t['st'][-1]))].append(hm(t['tm'][0]))
        ta = '; '.join((f'{k[0]} ' if k[0] != H else '') + f'{E(k[1])} → {E(k[2])} {", ".join(v)}' for k, v in a.items())
        hop = [f'{E(short(t["st"][0]))} → {E(short(t["st"][-1]))} {hm(t["tm"][0])}' for t in F['trips'] if t['L'] in own and not t['served'] and hop_(t)]
        if hop: ta += ('; ' if ta else '') + 'short trips (up to 15 min): ' + '; '.join(hop)
        b = []
        for s in S[H]['sim']:
            for g in ghost[(H, s['name'])]:
                if not g['at']: continue
                if s['every'] == 480:
                    q = []
                    for m in g['at']:
                        d = other_hour(g, m, 480); q.append(hm(m) + (f' (real at {hm(d)})' if d is not None else ''))
                    b.append(f'{E(s["name"])}, {E(short(g["fr"]))} {", ".join(q)}')
                else: b.append(f'{E(s["name"])}, {E(short(g["fr"]))} {", ".join(hm(m) for m in g["at"])}')
        c = [f'{hm(t["tm"][0])} {E(short(t["st"][0]))} → {E(short(t["st"][-1]))}' for t in F['trips'] if t['L'] in own and t['served'] and (t['late_start'] or t['early_end'])]
        if ta or b or c: out.append(f'<tr><td><a href="#{L0(H)}">{H}</a></td><td>{ta or "–"}</td><td>{"; ".join(b) or "–"}</td><td>{"; ".join(c) or "–"}</td></tr>')
    return ''.join(out)
def thin_stops(cards):
    """stops with clearly fewer buses than in reality, over all pages of the kraj (registers/MSK/kraj_check.py writes kraj_thin.json)"""
    fs = sorted(glob.glob(os.path.join(PIPE, 'registers', 'MSK', '*', 'kraj_thin.json')))
    own = {re.sub(r'\D', '', c)[:3] for c in cards}
    v = [f'{E(stopname(x["stop"]))} {x["typed"]} instead of {x["real"]} ({", ".join(x["lines"])})' for x in (json.load(open(fs[-1], encoding='utf-8')) if fs else []) if own & set(x['lines'])]
    return ['Stops with clearly fewer buses than in reality (12:00–20:00, both ways): ' + '; '.join(v) + '.'] if v else []
def section_checks(cards, extra=()):
    extra = list(extra) + thin_stops(cards)
    return dict(id='tocheck', nav='To check', html='<h2 id="tocheck">To check</h2><p class="sub">How the plain lines differ from the real timetable, 12:00–20:00. A real trip counts as '
                'typed when a slot of its line leaves within 10 minutes.</p>' + ('<ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in extra) + '</ul>' if extra else '')
                + '<div class="types"><table class="tlist"><thead><tr><th>Line</th><th>Real trips with no slot</th><th>Slots with no real bus</th><th>Real trips that start or end elsewhere</th></tr></thead><tbody>'
                + check_rows(cards) + '</tbody></table></div>')
def section_left(items, elsewhere=''):
    if not items and not elsewhere: return None
    return dict(id='leftout', nav='Left out', html='<h2 id="leftout">Left out</h2>' + ('<ul class="sub" style="padding-left:20px">' + ''.join(f'<li><b>{E(L)}</b> {E(r)}</li>' for L, r in items) + '</ul>' if items else '') + elsewhere)
def simplified(H):
    """the sentence on the card: which of its lines are plain intervals where the real minutes wander, or where the real line has gaps"""
    w, gaps = [], []
    for s in S[H]['sim']:
        if s['every'] == 480: continue
        nums = {q for l in F['legs'] if l['H'] == H and l['sim'] == s['name'] for q in l['nums']}
        no = sum(not t['served'] for t in F['trips'] if t['L'] in nums); g = sum(len(x['at']) for x in ghost[(H, s['name'])])
        if no >= 3: w.append(s)
        elif g >= 5: gaps.append(s)
    def names(x): return 'the line' if len(S[H]['sim']) == 1 or len(x) == len(S[H]['sim']) else ', '.join(s['name'] for s in x[:-1]) + (' and ' if len(x) > 1 else '') + x[-1]['name']
    def often(x): return ' and '.join(dict.fromkeys(('twice every ' if len(s['legs'][0]['real']) == 2 else 'every ') + str(s['every']) + ' min' for s in x))
    return ' '.join(([f'Simplified: the real trips leave at uneven minutes, here {names(w)} {"runs" if len(w) == 1 or names(w) == "the line" else "run"} {often(w)}.'] if w else [])
                    + ([f'{"Simplified: " if not w else "Also "}{names(gaps)} {"runs" if len(gaps) == 1 or names(gaps) == "the line" else "run"} {often(gaps)} all day, the real one has gaps.'] if gaps else []))
HOW = ['<b>Typing the buses.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at (at most 7). Offsets count '
       'from 01:00 and every terminal is a loop, so each value is the departure minus 61 (mod the interval); the time itself is under it.',
       '<b>Stops.</b> Each Simutrans line lists its stops in the order to type them, there and back. Bold = a timed entry.',
       '<b>Buses.</b> Green: seen on the line on the ODIS live map, on 22 or 23 Dec or on 20 Oct 2026. The others are free buses of the same operator, or extra ones it does not have.']
def fleet(ls):
    """operators and pak128 objects of the page's buses (registers/MSK, tfj_buses.py)"""
    import tfj_buses as tb
    kind = lambda L: tb.KIND[LIC[L]['areas'][0]]
    us = [(v, s['name'], kind(L)) for L in sorted(ls, key=num) for s in S[L]['sim'] for v in tb.of(s['name'], s['need'])]
    g = collections.defaultdict(list); n = collections.Counter()
    for v, line, k in us: g[(v['operator'], 'extra' if v['src'] == 'extra' else v['garage'])].append((v, line, k)); n[(tb.full(v), v['paint'], *tb.pak(v, k))] += 1
    c = collections.Counter(v['src'] for v, *_ in us)
    for (t, p, o, there, near), q in n.items():
        if not there: print('   ', 'to draw' if near is not None else 'not installed', q, o, '| until then', near or '-')
    ops = (f'<h2 id="depots">Operators</h2><p class="sub">{c["seen"]} buses were seen on their line' + (f', {c["designed"]} are free buses of the same operator' if c['designed'] else '') + (f', {c["extra"]} {"is" if c["extra"] == 1 else "are"} extra: the operator has no free bus left, so one more of its commonest type' if c['extra'] else '')
           + '.</p><div class="depots">' + ''.join(f'<div class="depot"><header><h3>{E(op)}<small>{"extra buses" if ga == "extra" else E("garage " + ga) if ga else "garage not in the register"}</small></h3><b class="core">{len(x)}</b></header><ul class="vs">'
           + ''.join(tb.li(v, k, line) for v, line, k in x) + '</ul></div>' for (op, ga), x in sorted(g.items(), key=lambda q: -len(q[1]))) + '</div>')
    pk = ('<h2 id="pak">Pak128 objects</h2><div class="types"><table class="tlist"><thead><tr><th>Type and paint</th><th>Object</th><th class="n">Buses</th></tr></thead><tbody>'
          + ''.join(f'<tr><td>{E(t)}<br><span class="pak">{E(p)}</span></td><td class="mono">{E(o) if there else ("to draw: " if near is not None else "drawn, not installed yet: ") + E(o) + (f"<br>until then ≈ {E(near)}" if near else "")}</td><td class="n">{k}</td></tr>'
                    for (t, p, o, there, near), k in sorted(n.items(), key=lambda q: (q[0][3], -q[1]))) + '</tbody></table></div>')
    return [dict(id='depots', nav='Operators', html=ops), dict(id='pak', nav='Pak128 objects', html=pk)]
stations = lambda p: dict(id='stations', nav='Stations and stops', html=json.load(open(os.path.join(PIPE, 'registers', 'MSK', 'stations.json'), encoding='utf-8'))[p])          # registers/MSK/stations_page.py
def page(name, title, eyebrow, lede, groups, sections):
    json.dump(dict(slug=name, page_title=title, output=f'{title}.html', title=title, eyebrow=eyebrow, lede=lede, stats=[[str(sum(s['need'] for g in groups for c in g['cards'] if c[0].startswith('%') for s in S[re.search(r'\d+', c[1]).group(0)]['sim'])), 'buses needed']],
                   how=HOW, groups=groups, sections=[x for x in sections if x]), open(os.path.join(HERE, 'sheets', name + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(name, {g['id']: len(g['cards']) for g in groups})
def G(id_, label, title, mode, ls, slug):
    return dict(id=id_, label=label, title=title, mode=mode, cards=[[f'%{slug}', L0(L), {'simplified': simplified(L)}] for L in sorted(ls, key=num)])
of = lambda *p: [L for L in LINES if any(x.startswith(p) for x in LIC[L]['lics'])]
fm, tr, ct = of('865'), of('866'), of('875'); reg = [L for L in LINES if L not in fm + tr + ct]
def oneway(ls):
    it = [(z, t) for z, l, t in ONEWAY if l in ls]
    if not it: return None
    return dict(id='oneway', nav='Stops', html='<h2 id="oneway">Stops served one way only</h2><p class="sub">Every stop the real lines serve at 13:00–19:00 is on a card. These lose one direction, because only the trips named here serve it.</p>'
                '<ul class="sub" style="padding-left:20px">' + ''.join(f'<li><b>{E(z)}</b>: {E(t)}</li>' for z, t in it) + '</ul>')
page('frydek-mistek', 'Frýdek-Místek', 'Moravskoslezský kraj · city sheet · timetable of Tuesday 15 Dec 2026',
     'The town buses of Frýdek-Místek (Transdev Slezsko) on the timetable of Tuesday 15 Dec 2026, with the buses seen on 22 and 23 Dec and 20 Oct 2026.', [G('town', 'Town buses', 'Town buses', 'town', fm, 'frydek-mistek')],
     [section_checks(fm), oneway(fm), section_left(LEFT['frydek-mistek']), stations('frydek-mistek'), *fleet(fm)])
page('trinec', 'Třinec', 'Moravskoslezský kraj · city sheet · timetable of Tuesday 15 Dec 2026',
     'The town buses of Třinec (ARRIVA autobusy) on the timetable of Tuesday 15 Dec 2026, with the buses seen on 22 and 23 Dec and 20 Oct 2026. The bus station has two stands, autobusová stanice and autobusová stanice pod Kanadou; the stop lists say which.',
     [G('town', 'Town buses', 'Town buses', 'town', tr, 'trinec')], [section_checks(tr), oneway(tr), section_left(LEFT['trinec']), stations('trinec'), *fleet(tr)])
rf = os.path.join(HERE, 'data', 'frydecko-tesinsko_rail.json'); RAIL = {}
if os.path.exists(rf):
    RAIL = json.load(open(rf, encoding='utf-8')); R = RAIL; rail = [list(c) for c in R.get('moved', [])] + [['@frydecko-tesinsko_rail', l['id'], {}] for l in R['lines'] if not l['id'].endswith('-built')]
else: rail = [['trains-odis', x] for x in ('o-s1', 'o-s2', 'o-s5', 'o-s6', 'o-s6v', 'o-s6f', 'o-s7')]
chg = dict(id='chg', nav='In the game', place='top', html='<h2 id="chg">In the game</h2><ul class="sub" style="padding-left:20px">'
           '<li id="chg-l383"><a href="#l383">383</a>: the game’s line 800383 has one old time to remove (Řepiště, U Kříže: All off, every 60, Offset 0) and no buses: build this card.</li>'
           '<li id="chg-l387"><a href="#l387">387</a>: the game’s line 800387 has no times and one bus: build this card.</li>'
           + ''.join(f'<li id="chg-t-{c["id"].removeprefix("chg-").removeprefix("t-")}"><a href="#t-{c["id"].removeprefix("chg-").removeprefix("t-")}">{c["line"]}</a>: {c["text"]}</li>' for c in RAIL.get('changes', [])) + '</ul>')
THROUGH = ''.join(f'<li>{x}</li>' for x in NOLINE)
page('frydecko-tesinsko', 'Frýdecko · Těšínsko', 'Moravskoslezský kraj · okresy Frýdek-Místek and Karviná (Těšínsko) · timetable of Tuesday 15 Dec 2026',
     'The regional buses of Frýdecko-Místecko, Frýdlantsko, Jablunkovsko, Třinecko and Českotěšínsko, the town buses of Český Těšín and the trains of the area. Buses: timetable of Tuesday 15 Dec 2026, vehicles as seen on 22 and 23 Dec and 20 Oct 2026; trains: 11–15 Jan 2027.',
     [G('town', 'Town', 'Town buses of Český Těšín', 'town', ct, 'frydecko-tesinsko'), G('bus', 'Regional buses', 'Regional buses', 'bus', reg, 'frydecko-tesinsko'),
      dict(id='rail', label='Trains', title='Trains', mode='rail', cards=rail)],
     [chg, section_checks(ct + reg), oneway(ct + reg),
      dict(id='through', nav='Through buses', html='<h2 id="through">Buses that run on as another line</h2><p class="sub">Passengers stay on in all of these; the time is the real second trip. The first ones are one Simutrans line, on the card named. The others are two lines here, both trips on their own cards.</p><ul class="sub" style="padding-left:20px">' + THROUGH + '</ul>'),
      section_left(LEFT['frydecko-tesinsko'], '<p class="sub">On other pages: 365–369, 460, 461 and 463 on Karvinsko · Orlovsko · Havířovsko; 331, 370, 371, 372, 374, 376, 379, 621, 651, 655, 657, 662, 670, 690 and 698 on Novojičínsko.</p>'
                   + (f'<h3>Trains</h3><ul class="sub" style="padding-left:20px">{RAIL["sections"]["unmodelled"]}</ul>' if RAIL.get('sections', {}).get('unmodelled') else '')),
      stations('frydecko-tesinsko'), *fleet(ct + reg)])

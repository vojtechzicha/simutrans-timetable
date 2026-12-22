"""The buses of the Havířov page and of Karvinsko · Orlovsko · Havířovsko: the kraj-wide handout registers/MSK/<date>/roster.json (page keys havirov and
karvinsko; the newest date with a roster.json), and their pak128 objects. Used by adapters/hko_mhd.py
(cards), adapters/karvinsko.py (coaches: data/karvinsko_coaches.json names theirs), havirov_spec.py and karvinsko_spec.py (intro, operators and pak tables) and hko_check.py.
A Simutrans line without exactly the buses it needs stops the build with its name.
Pak objects: data/pak_MSK.json first ("type|paint" -> object, or [object to come, nearest until then]), then ODD, then TYPE + PAINT: a town line looks in its own
town's package (VZ-MHD<Town>), then VZ-ODIS, then the other two towns; a regional line in VZ-ODIS, then the towns."""
import collections, glob, html, json, os, re
import regional
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); E = lambda s: html.escape(str(s), quote=True)
FILE = sorted(glob.glob(os.path.join(PIPE, 'registers', 'MSK', '20*', 'roster.json')))[-1]
_R = json.load(open(FILE, encoding='utf-8')); LINES = _R['lines']; DAYS = _R.get('days') or [os.path.basename(os.path.dirname(FILE))]
MAP = json.load(open(os.path.join(HERE, 'data', 'pak_MSK.json'), encoding='utf-8'))
TOWN = {'havirov': 'MHDHavirov', 'karvina': 'MHDKarvina', 'orlova': 'MHDOrlova'}                                            # config areas -> package
ODD = {   # no object of this type in this paint: [object to draw, the nearest one until then]
    'Iveco Crossway LE LINE 12M|3ČSAD, bílo-zelená': ['VZ-ODIS-Crossway_LE_Line_12M-3csadbilozelena', 'VZ-ODIS-Crossway_LE_City_12M-3csadbilozelena'],
    'Irisbus Crossway 12M|3ČSAD, bílo-zelená': ['VZ-ODIS-Irisbus_Crossway_12M-3csadbilozelena', 'VZ-MHDOrlova-Irisbus_Crossway_LE_12M-3csadbilozelena'],
}
TYPE = {'Dekstra LE 37 L CNG': 'Dekstra_LE_37_CNG', 'Dekstra LF 38 CNG': 'Dekstra_LF_38_CNG', 'Irisbus Citelis 12M CNG': 'Citelis_12M_CNG', 'Irisbus Crossway LE 12M': 'Irisbus_Crossway_LE_12M',
        'Isuzu Novociti Life': 'NovoCiti_Life', 'Iveco Crossway LE CITY 12M NP': 'Crossway_LE_City_12M', 'Iveco Crossway LE CITY 12M': 'Crossway_LE_City_12M', 'Iveco Crossway LE LINE 10,8M': 'Crossway_LE_Line_10_8M',
        'Iveco Crossway LE LINE 12M NP': 'Crossway_LE_Line_12M_NP', 'Iveco Streetway 12M CNG': 'Streetway_12M_CNG', 'Iveco Streetway 18M CNG (articulated)': 'Streetway_18M_CNG', 'Iveco Urbanway 10,5M CNG': 'Urbanway_10_5M_CNG',
        'Iveco Urbanway 12M CNG': 'Urbanway_12M_CNG', 'Rošero-P First FCLLI CNG': 'Rosero_First_CNG', 'SKD Iveco Stratos LF 38 CNG': 'Stratos_LF_38_CNG', 'SOR BN 9,5': 'SOR_BN_9_5', 'SOR BNG 10,5 (CNG)': 'SOR_BNG_10_5',
        'SOR CNG 10,5': 'SOR_CNG_10_5', 'SOR CNG 12': 'SOR_CNG_12', 'SOR NBG 18 (articulated, CNG)': 'SOR_NBG_18', 'SOR NS 12 (diesel)': 'SOR_NS_12', 'SOR NS 12 electric (battery)': 'SOR_NS_12_electric', 'SOR NSG 12 (CNG)': 'SOR_NSG_12',
        'SOR NSG 18 (articulated, CNG)': 'SOR_NSG_18', 'Scania Citywide LE 12M CNG': 'Citywide_LE_12M_CNG', 'Scania Citywide LE 13,7M CNG': 'Citywide_LE_13_7M_CNG', 'Scania Citywide LE 15M CNG': 'Citywide_LE_15M_CNG',
        'Scania Citywide LF 12M CNG': 'Citywide_LF_12M_CNG', 'Scania Citywide Suburban LE 15M CNG': 'Citywide_Suburban_LE_15M_CNG'}
def paints(v):
    """the livery names a paint may have in the pakset, best first; the kraj logo's ring on white is red at Ostrava (Hlučínsko) and green elsewhere"""
    p = v['paint']; ring = ['bilacervenykruh', 'bilazelenykruh']
    if v['num'] in ('43-1101', '43-1112'): return ['3csadbilozelenazelenybox', '3csadbilozelena']      # the bright green CNG box on the roof
    return (['havirovmodra'] if p.startswith('schéma města Havířov') else ['zelenametaliza'] if p.startswith('zelená metalíza') else ['3csadbilozelena'] if p.startswith('3ČSAD, bílo-zelená')
            else ['karvinabilocerna'] if p.startswith('bílo-černá') else (ring if v['garage'] == 'Ostrava' else ring[::-1]) if p.startswith('bílá & logo dopravy') else ['bila'] if p.split(' &')[0] == 'bílá' else [])
def pak(v, area=None):
    """(object, is it in the game, nearest one until then or None) of a bus on a line of this area; near '' = no object known"""
    k = f"{v['type']}|{v['paint']}"; m = v.get('pak') or MAP.get(k) or ODD.get(k)          # a coach names its object itself
    if m is None and v['type'] in TYPE:
        own = [TOWN[area]] if area in TOWN else []
        for pk in own + ['ODIS'] + [x for x in TOWN.values() if x not in own]:
            for pt in paints(v):
                o = f'VZ-{pk}-{TYPE[v["type"]]}-{pt}'
                if o in regional.BUILT: m = o; break
            if m: break
    if m is None: return f"{v['type']}, {v['paint']}", False, ''
    o, near = (m, None) if isinstance(m, str) else m
    if v.get('near') and (o.startswith('CZR-') or o in regional.BUILT and regional.installed(o)): return o, True, '≈'          # the nearest object the game has
    if o.startswith('CZR-'): return o, True, None          # an old object of the pakset, in the game
    if o in regional.BUILT and regional.installed(o): return o, True, None
    assert near is None or near in regional.BUILT and regional.installed(near), (k, o, near)
    return o, False, near
short = lambda o: '-'.join(o.split('-')[1:]) if o.startswith(('VZ-', 'CZR-')) else o
def pak_text(o, there, near):
    if there: return f'≈ {E(short(o))}, the nearest in the game' if near == '≈' else E(short(o))
    w = 'drawn, not installed yet' if o in regional.BUILT else 'to draw'
    return f'{w}: {E(short(o))}' + (f' (until then ≈ {E(short(near))})' if near else '')
def full(v): return ' · '.join(x for x in (v['type'], v.get('len') if v.get('len') not in ('', '?', None) else '') if x)
def name(num): return re.sub(r'^extra (havirov|karvinsko) ', 'extra ', num)
def of(page, sim, need):
    """the buses of one Simutrans line, exactly as many as it needs"""
    b = LINES.get(f'{page}/{sim}'); run = 'run python3 -I registers/MSK/roster.py <date> from pipeline/'
    if b is None: raise SystemExit(f'no buses for {page}/{sim} in {FILE}: {run}')
    if len(b) != need: raise SystemExit(f'{page}/{sim} needs {need} buses, {FILE} has {len(b)}: {run}')
    return b
def li(v, area=None, line=None):
    o = pak(v, area); seen = v['src'] == 'seen'
    return (f'<li class="v {"seen" if seen else "added"}"><span class="num veh" data-v="{E(v["num"])}"><b>{E(name(v["num"]))}</b> · {E(v["operator"])}{" · " + E(v["garage"]) if v["garage"] else ""}</span>'
            f'<span class="vt">{E(full(v))} · {E(v["paint"])}</span><span class="pak{"" if o[1] else " subst"}">{pak_text(*o)}</span>'
            f'<span class="addn"{" style=" + chr(34) + "color:var(--ok)" + chr(34) if seen else ""}>{(("line " + E(line) + ": ") if line else "") + E(v["why"])}</span></li>')
def html_of(page, sim, need, area):
    return f'<p class="brsub">Buses on {E(sim)}</p><ul class="vs">{"".join(li(v, area) for v in of(page, sim, need))}</ul>'
def seen_days():
    """the days of the live map behind the handout: '22 Dec 2026 and 20 Oct 2026'"""
    M = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(); f = [f'{int(d[8:])} {M[int(d[5:7]) - 1]} {d[:4]}' for d in sorted(DAYS, reverse=True)] + ['20 Oct 2026']
    return ', '.join(f[:-1]) + ' and ' + f[-1]
def intro(units):
    c = {v['src'] for v, _, _ in units}
    return (f'<b>Buses:</b> a green one was seen on the line on the ODIS live map ({seen_days()}).' + (' The others are free buses of the same operator' if 'designed' in c else '')
            + ((', or' if 'designed' in c else ' The others are') + ' extra ones: the operator has no free bus left, so one more of its usual type' if 'extra' in c else '') + ('.' if c & {'designed', 'extra'} else '')
            + (' <b>Coaches:</b> a green one is recorded on its line, the others are chosen.' if any(a is None for _, a, _ in units) else ''))
def sections(units):
    """operators and pak128 tables of the page's vehicles; units = [(vehicle, area, Simutrans line)]"""
    g = collections.defaultdict(list); n = collections.Counter(); c = collections.Counter(v['src'] for v, _, _ in units)
    for v, a, line in units: g[(v['operator'], 'extra' if v['src'] == 'extra' else v['garage'])].append((v, a, line)); n[(full(v), v['paint'], *pak(v, a))] += 1
    for (t, p, o, there, near), q in n.items():
        if not there: print('  ', 'not installed' if o in regional.BUILT else 'to draw', q, o, '| until then', near or '-')
    pl = lambda k, a, b_: f'{k} {a if k == 1 else b_}'
    ops = (f'<h2 id="depots">Operators</h2><p class="sub">{pl(c["seen"], "vehicle was", "vehicles were")} seen on their line' + (f', {pl(c["designed"], "is a free bus", "are free buses")} of the same operator' if c['designed'] else '')
           + (f', {pl(c["extra"], "is", "are")} extra' if c['extra'] else '') + (f', {pl(c["chosen"], "coach is", "coaches are")} chosen, not recorded' if c['chosen'] else '') + '.</p><div class="depots">'
           + ''.join(f'<div class="depot"><header><h3>{E(op)}<small>{"extra buses" if ga == "extra" else E("garage " + ga) if ga else "garage not in the register"}</small></h3><b class="core">{len(x)}</b></header><ul class="vs">'
                     + ''.join(li(v, a, line) for v, a, line in x) + '</ul></div>' for (op, ga), x in sorted(g.items(), key=lambda q: -len(q[1]))) + '</div>')
    pk = ('<h2 id="pak">Pak128 objects</h2><div class="types"><table class="tlist"><thead><tr><th>Type and paint</th><th>Object</th><th class="n">Vehicles</th></tr></thead><tbody>'
          + ''.join(f'<tr><td>{E(t)}<br><span class="pak">{E(p)}</span></td><td class="mono">{pak_text(o, there, near)}</td><td class="n">{k}</td></tr>' for (t, p, o, there, near), k in sorted(n.items(), key=lambda q: (q[0][3], -q[1]))) + '</tbody></table></div>')
    print('  ', dict(c))
    return [dict(id='depots', nav='Operators', html=ops), dict(id='pak', nav='Pak128 objects', html=pk)]
def units(page, lines):
    """[(vehicle, area, Simutrans line)] of the page's lines, from hko_check's schedule"""
    import hko_check as k
    return [(v, k.C[L]['areas'][0], s['name']) for L in lines for s in k.S[L]['sim'] for v in of(page, s['name'], s['need'])]

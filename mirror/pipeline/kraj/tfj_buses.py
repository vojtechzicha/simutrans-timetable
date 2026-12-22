"""The buses of the Frýdek-Místek, Třinec and Frýdecko · Těšínsko pages: the kraj-wide handout registers/MSK/<date>/roster.json (page key tfj; the newest date
with a roster.json), and their pak128 objects. Used by adapters/tfj_common.py (cards), tfj_pages.py (operators and pak tables), tfj_check.py and
odis-regional-tfj/authoring/msk_buses.py. Pak objects: data/pak_MSK.json first ("type|paint" -> object, or [object to come, nearest until then]), then ODD
below, then the rules of the state's config (pak.rules, agreed with the pakset session on 20 Oct 2026)."""
import glob, html, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); E = lambda s: html.escape(str(s), quote=True)
FILE = sorted(glob.glob(os.path.join(PIPE, 'registers', 'MSK', '20*', 'roster.json')))[-1]
LINES = {k[4:]: v for k, v in json.load(open(FILE, encoding='utf-8'))['lines'].items() if k.startswith('tfj/')}
ST = os.path.join(PIPE, 'odis-regional-tfj', 'states', '2026-12-15')
CF = json.load(open(os.path.join(ST, 'config.json'), encoding='utf-8')); KIND = {a['id']: a['kind'] for a in CF['areas']}; RULES = CF['pak']['rules']
MAP = json.load(open(os.path.join(HERE, 'data', 'pak_MSK.json'), encoding='utf-8'))
ODD = {   # types and paints the 20 Oct rules do not know; a pair = [object to draw, the nearest one until then]
    'Iveco Urbanway 12M CNG|zelená metalíza': ['VZ-MHDFrydekMistek-Urbanway_12M_CNG-zelenametaliza', 'VZ-MHDFrydekMistek-Urbanway_12M_CNG-3csadbilozelena'],
    'SOR EBN 9,5 (battery)|zelená metalíza': ['VZ-MHDFrydekMistek-SOR_EBN_9_5-zelenametaliza', 'VZ-MHDHranice-SOR_EBN_9_5-hranicezelena'],
    'Iveco Crossway LE LINE 12M|3ČSAD, bílo-zelená': ['VZ-ODIS-Crossway_LE_Line_12M-3csadbilozelena', 'VZ-ODIS-Crossway_LE_City_12M-3csadbilozelena'],
    'Rošero-P First FCLLI (diesel)|bílá': 'VZ-IREDO-Rosero_First-bila',
    'Dekstra LE 37 L CNG|3ČSAD, bílo-zelená & logo dopravy Moravskoslezského kraje': 'VZ-ODIS-Dekstra_LE_37_CNG-3csadbilozelena',
    'Scania Citywide LE 12M CNG|bílá & logo dopravy Moravskoslezského kraje': 'VZ-ODIS-Citywide_LE_12M_CNG-bila',
    'Scania Citywide LE 12M CNG|3ČSAD, bílo-zelená & logo dopravy Moravskoslezského kraje': 'VZ-ODIS-Citywide_LE_12M_CNG-3csadbilozelena',
    'Iveco Urbanway 10,5M CNG|3ČSAD, bílo-zelená': 'VZ-ODIS-Urbanway_10_5M_CNG-3csadbilozelena',
    'SOR ICNG 10,5|schéma ODIS, červeno-černá': 'VZ-ODIS-SOR_ICNG_10_5-odiscervenocerna',
}
def of(sim, need):
    """the buses of one Simutrans line, exactly as many as it needs"""
    b = LINES.get(sim)
    if b is None: raise SystemExit(f'no buses for tfj/{sim} in {FILE}: run python3 -I registers/MSK/roster.py <date> from pipeline/')
    if len(b) != need: raise SystemExit(f'tfj/{sim} needs {need} buses, {FILE} has {len(b)}: run python3 -I registers/MSK/roster.py <date> from pipeline/')
    return b
def pak(v, kind):
    """(object, is it in the game, nearest one until then) of a bus on a line of this kind (mhd = a town line)"""
    import regional
    k = f"{v['type']}|{v['paint']}"; m = MAP.get(k) or ODD.get(k); near = None
    if m is None:
        for areas, ty, pt, o in RULES:
            if areas != '*' and areas != kind or ty.lower() not in v['type'].lower() or pt.lower() not in v['paint'].lower(): continue
            m = o.lstrip('~').rsplit('-', 1)[0]
            if o.startswith('~'): m = [f"{v['type']} in {v['paint']}", m]
            break
    if m is None: return f"{v['type']}, {v['paint']}", False, ''          # no object known: shown as "to draw" and printed by tfj_pages.py
    o, near = (m, None) if isinstance(m, str) else m
    ok = o in regional.BUILT
    if ok: return o, regional.installed(o), None
    assert near in regional.BUILT, (k, o, near)
    return o, False, near
def full(v): return ' · '.join(x for x in (v['type'], v['len'] if v['len'] not in ('', '?') else '') if x)
def pak_text(o, there, near):
    c = '-'.join(o.split('-')[1:]) if o.startswith('VZ-') else o
    return E(c) if there else f'to draw: {E(c)}' if near == '' else (f'to draw: {E(c)} (until then ≈ {E("-".join(near.split("-")[1:]))})' if near else f'drawn, not installed yet: {E(c)}')
def li(v, kind, line=None):
    o = pak(v, kind); num = v['num'] or v['plate']; seen = v['src'] == 'seen'
    return (f'<li class="v {"seen" if seen else "added"}"><span class="num veh" data-v="{E(num)}"><b>{E(re.sub(r'^extra (tfj )?', 'extra ', num))}</b> · {E(v["operator"])}{" · " + E(v["garage"]) if v["garage"] else ""}</span>'
            f'<span class="vt">{E(full(v))} · {E(v["paint"])}</span><span class="pak{"" if o[1] else " subst"}">{pak_text(*o)}</span>'
            f'<span class="addn"{" style=" + chr(34) + "color:var(--ok)" + chr(34) if seen else ""}>{(("line " + E(line) + ": ") if line else "") + E(v["why"])}</span></li>')

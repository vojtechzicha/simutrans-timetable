"""The vehicles of both pages: the kraj-wide handout ../registers/MSK/<date>/roster.json (page keys opavsko and opava; the newest date that has a roster.json)
and their pak128 objects. Read by kraj/adapters/opavsko.py (cards), authoring/spec_1222.py (operators, pak table, totals) and authoring/check_1222.py.
Every Simutrans line has exactly the vehicles it needs there; a line that is missing or short stops the build with its name.
Pak objects: kraj/data/pak_MSK.json first ("type|paint" -> object, or [object still to come, nearest object until then]), then OWN, then pak.rules of the
source sheet (../odis-regional-opavsko/config.json, agreed with the pakset session on 21 Oct 2026). No object at all = "to draw"."""
import glob, html, json, os, re, sys
PIPE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); E = lambda s: html.escape(str(s), quote=True)
if os.path.join(PIPE, 'kraj') not in sys.path: sys.path.append(os.path.join(PIPE, 'kraj'))
import regional
ld = lambda p: json.load(open(p, encoding='utf-8'))
FILE = sorted(glob.glob(os.path.join(PIPE, 'registers', 'MSK', '20*', 'roster.json')))[-1]; R = ld(FILE); LINES = R['lines']
MAP = ld(os.path.join(PIPE, 'kraj', 'data', 'pak_MSK.json')); RULES = ld(os.path.join(PIPE, 'odis-regional-opavsko', 'config.json'))['pak']['rules']
TRANSDEV, PLAIN = 'bílá & červené logo Transdev & logo dopravy Moravskoslezského kraje', 'bílá & logo dopravy Moravskoslezského kraje'
OWN = {f'Iveco Crossway LE LINE 12M|{TRANSDEV}': 'VZ-ODIS-Crossway_LE_Line_12M-transdev', f'SOR CN 12|{TRANSDEV}': 'VZ-ODIS-SOR_CN_12-transdev', f'SOR CN 9,5|{TRANSDEV}': 'VZ-ODIS-SOR_CN_9_5-transdev',
       f'SOR C 12|{TRANSDEV}': 'VZ-ODIS-SOR_C_12-transdev', f'SOR CNG 10,5|{TRANSDEV}': 'VZ-ODIS-SOR_CNG_10_5-transdev', 'SOR CNG 12|schéma PID, šedá s červenými svislými pruhy': 'VZ-PID-SOR_CNG_12-pidsedocervena'}
NORMAL = {'MDPO': 'MDPO, městské schéma', 'Z-Group': PLAIN, 'Transdev': TRANSDEV}
BATTERY, DIESEL = {str(n) for n in range(314, 324)}, {'305', '306'}          # trolleybuses that can leave the wire (pakset session, 22 Oct 2026)
def of(page, sim, need):
    """the vehicles of one Simutrans line, exactly as many as it needs"""
    v = LINES.get(f'{page}/{sim}')
    if v is None or len(v) != need: raise SystemExit(f'Simutrans line {page}/{sim}: {"not in the handout" if v is None else str(len(v)) + " vehicles in the handout"}, {need} needed ({FILE}). From pipeline/: python3 -I registers/MSK/roster.py <date>')
    for x in v:
        if x['src'] not in ('seen', 'designed', 'extra'): raise SystemExit(f'Simutrans line {page}/{sim}: {x["num"]} has an unknown source "{x["src"]}" ({FILE})')
    return v
def off_wire(v): return v['num'] in BATTERY | DIESEL
def installed(o):
    """in the pak files the game loads (a bus or a trolleybus file)"""
    f = os.path.join(regional.GAME, '-'.join(o.split('-')[:2]) + '-trolleybus.pak')
    return regional.installed(o) or os.path.exists(f) and o.encode() + b'-' in open(f, 'rb').read()
_P = {}
def pak(v):
    """(object, is it in the game, the nearest object until then: None = drawn but not installed yet, '' = no object known)"""
    paint = NORMAL.get(v['operator'].split()[0], v['paint']) if v['paint'].startswith('CVR') else v['paint']          # an advertising wrap runs in the operator's normal livery
    k = f"{v['type']}|{paint}"
    if k in _P: return _P[k]
    m = MAP.get(k) or OWN.get(k)
    if m is None: m = next((o.lstrip('~').rsplit('-', 1)[0] for _, ty, pt, o in RULES if ty.lower() in v['type'].lower() and pt.lower() in paint.lower()), None)
    if m is None: r = (f"{v['type']}, {v['paint']}", False, '')
    else:
        o, near = (m, None) if isinstance(m, str) else m
        r = (o, installed(o), None) if o in regional.BUILT else (o, False, near or '')
    _P[k] = r; return r
core = lambda o: o.removeprefix('VZ-')
def pak_text(o, there, near, v=None):
    t = E(core(o)) + ('-32Tr_battery' if v and v['num'] in BATTERY else '-26TrDG' if v and v['num'] in DIESEL else '')
    return t if there else f'drawn, not installed yet: {t}' if near is None else f'to draw: {t}' + (f' (until then ≈ {E(core(near))})' if near else '')
num = lambda v: v['num'] or v['plate']
type_ = lambda v: ' · '.join(x for x in (v['type'] + (' + battery' if v['num'] in BATTERY else ' + diesel generator' if v['num'] in DIESEL else ''), v['len']) if x and x != '?')
OPN = {'MDPO': 'Městský dopravní podnik Opava'}
def owner(v): return OPN.get(v['operator'], v['operator']) + (' · ' + v['garage'] if v['garage'] and v['garage'] != v['operator'] else '')
def li(v, line=None):
    """one vehicle: number, operator, garage; type, length, paint; pak object; when it was seen (or where it comes from)"""
    p = pak(v); seen = v['src'] == 'seen'; n = re.sub(r'^extra \S+ ', 'extra ', num(v)); why = v['why'].replace('MDPO has no free bus left in MDPO', 'the operator has no free one left')
    return (f'<li class="v {"seen" if seen else "added"}"><span class="num veh" data-v="{E(num(v))}"><b>{E(n)}</b> · {E("line " + line) if line else E(owner(v))}</span>'
            f'<span class="vt">{E(type_(v))} · {E(v["paint"])}</span><span class="pak{"" if p[1] else " subst"}">{pak_text(*p, v)}</span>'
            f'<span class="addn"{" style=" + chr(34) + "color:var(--ok)" + chr(34) if seen else ""}>{E(why)}</span></li>')
def days():
    """'22 and 23 Dec 2026': the days of the live map in the handout"""
    MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(); g = {}
    for d in sorted(R['days']): y, m, x = d.split('-'); g.setdefault(f'{MON[int(m) - 1]} {y}', []).append(str(int(x)))
    return ' and '.join((', '.join(v[:-1]) + ' and ' + v[-1] if len(v) > 1 else v[0]) + ' ' + k for k, v in g.items())

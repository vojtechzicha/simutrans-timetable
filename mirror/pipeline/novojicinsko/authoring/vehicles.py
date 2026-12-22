"""The buses of the page: the kraj-wide handout ../registers/MSK/<date>/roster.json (page key novojicinsko; the newest date that has a roster.json)
and their pak128 objects. Read by kraj/adapters/novojicinsko.py (cards), authoring/page_spec.py (operators, pak table, intro) and scripts/07_page_check.py.
Every Simutrans line has exactly the buses it needs there; a line that is missing or short stops the build with its name.
Pak objects: kraj/data/pak_MSK.json first ("type|paint" -> object, or [object still to come, nearest object until then]), then pak.rules of config.json
(first rule whose type and paint fit). No object at all = "to draw"."""
import glob, html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); KEY = 'novojicinsko'; E = lambda s: html.escape(str(s), quote=True)
if os.path.join(PIPE, 'kraj') not in sys.path: sys.path.append(os.path.join(PIPE, 'kraj'))
import regional
ld = lambda p: json.load(open(p, encoding='utf-8'))
FILE = sorted(glob.glob(os.path.join(PIPE, 'registers', 'MSK', '20*', 'roster.json')))[-1]; R = ld(FILE)
LINES = {k.split('/', 1)[1]: v for k, v in R['lines'].items() if k.startswith(KEY + '/')}
MAP = ld(os.path.join(PIPE, 'kraj', 'data', 'pak_MSK.json')); RULES = ld(os.path.join(ROOT, 'config.json'))['pak']['rules']
SRC = {'seen': '', 'designed': 'a free bus of the same garage', 'extra': 'extra bus: the operator has no free one left'}
def of(sim, need):
    """the buses of one Simutrans line, exactly as many as it needs"""
    v = LINES.get(sim)
    if v is None or len(v) != need: raise SystemExit(f'Simutrans line {sim}: {"not in the handout" if v is None else str(len(v)) + " buses in the handout"}, {need} needed ({FILE}). Run ../registers/MSK/roster.py again.')
    for x in v:
        if x['src'] not in SRC: raise SystemExit(f'Simutrans line {sim}: bus {x["num"]} has an unknown source "{x["src"]}" ({FILE})')
    return v
def pak(v):
    """(object, is it in the game, the nearest object until then: None = drawn but not installed yet, '' = no object known)"""
    m = MAP.get(f"{v['type']}|{v['paint']}")
    if m is None: m = next((o.rsplit('-', 1)[0] for _, ty, pt, o in RULES if ty.lower() in v['type'].lower() and pt.lower() in v['paint'].lower()), None)
    if m is None: return f"{v['type']}, {v['paint']}", False, ''
    o, near = (m, None) if isinstance(m, str) else m
    if o in regional.BUILT: return o, regional.installed(o), None
    return o, False, near or ''
core = lambda o: o.removeprefix('VZ-')
def pak_text(o, there, near):
    return E(core(o)) if there else f'drawn, not installed yet: {E(core(o))}' if near is None else f'to draw: {E(core(o))}' + (f' (until then ≈ {E(core(near))})' if near else '')
num = lambda v: v['num'] or v['plate']
type_ = lambda v: ' · '.join(x for x in (v['type'], v['len']) if x and x != '?')
why = lambda v: v['why'] or SRC[v['src']]          # the handout's own words say when it was seen, or that it is a free or an extra bus
def li(v, line=None):
    """one bus: number, operator, garage; type, length, paint; pak object; when it was seen (or where it comes from)"""
    p = pak(v); seen = v['src'] == 'seen'; n = re.sub(r'^extra \S+ ', 'extra ', num(v))
    return (f'<li class="v {"seen" if seen else "added"}"><span class="num veh" data-v="{E(num(v))}"><b>{E(n)}</b> · ' + (f'line {E(line)}' if line else E(v['operator']) + (' · ' + E(v['garage']) if v['garage'] else '')) + '</span>'
            f'<span class="vt">{E(type_(v))} · {E(v["paint"])}</span><span class="pak{"" if p[1] else " subst"}">{pak_text(*p)}</span>'
            f'<span class="addn"{" style=" + chr(34) + "color:var(--ok)" + chr(34) if seen else ""}>{E(why(v))}</span></li>')
def days():
    """'22 and 23 Dec 2026': the days of the live map in the handout"""
    MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(); g = {}
    for d in sorted(R['days']): y, m, x = d.split('-'); g.setdefault(f'{MON[int(m) - 1]} {y}', []).append(str(int(x)))
    return ' and '.join((', '.join(v[:-1]) + ' and ' + v[-1] if len(v) > 1 else v[0]) + ' ' + k for k, v in g.items())

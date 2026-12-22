"""Cards of the Karvinsko · Orlovsko · Havířovsko page (sheets/karvinsko.json, spec slug "%karvinsko"): pipeline/karvinsko, drawn by adapters/hko_mhd.py.
Card ids and register places: town lines l5xx (the town sheet), 440, 441, 442, 531, 534, 535 l4xx / l5xx (the old Ostrava bus sheet), 555 l-555 (the
old Opavsko sheet), the other regional lines l-<line> (the old regional sheet); lines that had no card are new here (data-new).
Coaches (opt {"coach": licence}): data/karvinsko_coaches.json (../karvinsko_coaches.py), new cards of this page; their vehicles from hko_buses.COACHES."""
import html, json, os
import build as b, hko_buses
from adapters import hko_mhd as m
E = lambda s: html.escape(str(s), quote=True)
OSTRAVA = ('440', '441', '442', '531', '534', '535')
_S = None
def S():
    global _S
    if _S is None: _S = m.Sheet('karvinsko')
    return _S
def place(cid):
    """(line, old sheet, old card id) of a card; (line, None, None) for a line that had no card"""
    L = cid.lstrip('l-')
    if L in OSTRAVA: return L, m.OST, cid
    slug = m.OPA if L == '555' else m.TOWN if not cid.startswith('l-') else m.REG
    return (L, slug, cid) if m.old(slug, cid) else (L, None, None)
_CO = None
def coach_card(cid, opt, group):
    global _CO
    if _CO is None: _CO = json.load(open(os.path.join(b.HERE, 'data', 'karvinsko_coaches.json'), encoding='utf-8'))
    x = _CO[opt['coach']]
    v = f'<p class="brsub">Coaches on {E(x["label"])}</p><ul class="vs">' + ''.join(map(hko_buses.li, hko_buses.coaches(opt['coach'], x['need']))) + '</ul>'
    return b.article(cid, 'coach', x['label'], E(x['title']), E(x['sub']), x['need'], 'coaches needed', x['body'] + v, f'data-src="karvinsko#{E(cid)}" data-hash="HASH" data-new="1"')
def card(cid, opt, spec, group):
    if opt.get('coach'): return coach_card(cid, opt, group)
    L, slug, oid = place(cid)
    return m.card(S(), L, cid, dict(group, page='karvinsko'), slug, oid)

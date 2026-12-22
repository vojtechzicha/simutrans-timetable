"""Cards of the Havířov city page (sheets/havirov.json, spec slug "%havirov"): pipeline/havirov-karvina-orlova/havirov, drawn by adapters/hko_mhd.py.
Each card keeps its place in the register: data-src="havirov-karvina-orlova-bus-vypravenost#l<line>"."""
from adapters import hko_mhd as m
_S = None
def S():
    global _S
    if _S is None: _S = m.Sheet('havirov-karvina-orlova/havirov')
    return _S
def card(cid, opt, spec, group): return m.card(S(), cid[1:], cid, dict(group, page='havirov'), m.TOWN, cid)

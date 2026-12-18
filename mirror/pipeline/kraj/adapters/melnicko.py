"""Mělnicko (sheets/melnicko.json): the coach cards, new cards of this page (data-new), from data/melnicko_coaches.json
(../melnicko_coaches.py, a copy of karvinsko_coaches.py). The PID bus cards and the train cards are drawn by build.py itself."""
import html, json, os
import build as b
E = lambda s: html.escape(str(s), quote=True)
_CO = None
def card(cid, opt, spec, group):
    global _CO
    if _CO is None: _CO = json.load(open(os.path.join(b.HERE, 'data', 'melnicko_coaches.json'), encoding='utf-8'))
    x = _CO[opt['coach']]
    data = f'data-src="melnicko#{E(cid)}" data-hash="HASH" data-new="1"'
    return b.article(cid, 'coach', x['label'], E(x['title']), E(x['sub']), x['need'], 'coaches needed', x['body'], data)

"""Coach cards of any page, from kraj/data/<file>.json (karvinsko_coaches.py writes bruntalsko_coaches, hkk_coaches.py hradecko-jicinsko_coaches and trutnovsko_coaches).
Spec card ["%coaches", "c-<label>", {"data": "<file>"}]: the card of adapters/karvinsko.py's coaches, new on its page, with its vehicles."""
import html, json, os
import build as b, hko_buses
E = lambda s: html.escape(str(s), quote=True)
_D = {}
def card(cid, opt, spec, group):
    f = opt['data']
    if f not in _D: _D[f] = json.load(open(os.path.join(b.HERE, 'data', f + '.json'), encoding='utf-8'))['cards']
    x = _D[f][cid]; v = f'<p class="brsub">Coaches on {E(x["label"])}</p><ul class="vs">' + ''.join(map(hko_buses.li, x['vehicles'])) + '</ul>'
    return b.article(cid, 'coach', x['label'], E(x['title']), E(x['sub']), x['need'], 'coaches needed' if x['need'] > 1 else 'coach needed', x['body'] + v, f'data-src="{E(spec["slug"])}#{E(cid)}" data-hash="HASH" data-new="1"')

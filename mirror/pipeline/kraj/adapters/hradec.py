"""Cards of the Hradec Králové city page (sheets/hradec.json, written by kraj/hradec_spec.py): regional.Region's cards, with 'trolleybuses' on the trolleybus lines
(as adapters/zlin.py does for Zlín). The region object is the running build's own (_REG), so the Operators and Pak objects sections count these cards."""
import html, os, re, sys
import regional
M = sys.modules['__main__']
if not hasattr(M, '_REG'): import build as M
E = lambda s: html.escape(str(s), quote=True)
_bus = regional.installed
def _inst(o):       # regional.installed looks into the -bus.pak files only; the trolleybuses are in a -trolleybus.pak
    f = os.path.join(regional.GAME, '-'.join(o.split('-')[:2]) + '-trolleybus.pak')
    return _bus(o) or (os.path.exists(f) and o.encode() + b'-' in open(f, 'rb').read())
regional.installed = _inst
def card(cid, opt, spec, group):
    r = M._REG.setdefault('hradec', regional.Region('hradec')); lab, title, sub, n, body = r.card(cid[2:]); title = E(opt['title']) if opt.get('title') else title; T = group['mode'] == 'trolley'
    if T:       # only the words the card builder itself writes; the notes are the design's own
        w = lambda m: f'{m[1]} trolleybus{"es" if m[1] != "1" else ""}'
        body = re.sub(r'(?<=min · )(\d+) bus(?:es)?(?=</h4>)', w, body); head, sep, rest = body.partition('</p>')
        body = re.sub(r'(?<=, )(\d+) bus(?:es)?(?=[;.])', w, head) + sep + rest
        body = body.replace('<p class="brsub">Buses on ', '<p class="brsub">Trolleybuses on ').replace('no real bus at ', 'no real trolleybus at ')
    data = f'data-src="{E(spec["slug"])}#{E(cid)}" data-hash="HASH" data-new="1"'
    return M.article(cid, group['mode'], lab, title, sub, n, ('trolleybuses needed' if n > 1 else 'trolleybus needed') if T else ('buses needed' if n > 1 else 'bus needed'), body, data)

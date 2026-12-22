"""Cards of the Zlín · Otrokovice city page (sheets/zlin.json, written by kraj/zlin_spec.py): regional.Region's cards, with 'trolleybuses' on the trolleybus lines.
The region object is the running build's own (_REG), so the Operators and Pak objects sections count these cards."""
import html, os, re, sys
import regional
M = sys.modules['__main__']
if not hasattr(M, '_REG'): import build as M
E = lambda s: html.escape(str(s), quote=True)
_bus = regional.installed
def _inst(o):       # regional.installed looks into the -bus.pak files only; DSZO's trolleybuses are in VZ-DSZO-trolleybus.pak
    f = os.path.join(regional.GAME, '-'.join(o.split('-')[:2]) + '-trolleybus.pak')
    return _bus(o) or (os.path.exists(f) and o.encode() + b'-' in open(f, 'rb').read())
regional.installed = _inst
def card(cid, opt, spec, group):
    r = M._REG.setdefault('zlin', regional.Region('zlin')); lab, title, sub, n, body = r.card(cid[2:], opt.get('label')); title = E(opt['title']) if opt.get('title') else title; T = group['mode'] == 'trolley'
    if T:       # only the words the card builder itself writes; the notes are the design's own
        w = lambda m: f'{m[1]} trolleybus{"es" if m[1] != "1" else ""}'
        body = re.sub(r'(?<=min · )(\d+) bus(?:es)?(?=</h4>)', w, body); head, sep, rest = body.partition('</p>')
        body = re.sub(r'(?<=, )(\d+) bus(?:es)?(?=[;.])', w, head) + sep + rest
        body = body.replace('<p class="brsub">Buses on ', '<p class="brsub">Trolleybuses on ').replace('no real bus at ', 'no real trolleybus at ')
    data = f'data-src="{E(spec["slug"])}#{E(cid)}" data-hash="HASH" data-new="1"'
    return M.article(cid, group['mode'], lab, title, sub, n, 'trolleybuses needed' if T else 'buses needed', body, data)

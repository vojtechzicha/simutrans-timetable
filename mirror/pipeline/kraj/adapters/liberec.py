"""Cards of the Liberec city page (sheets/liberec.json, written by kraj/liberec_spec.py): regional.Region's cards, with 'trams' on the tram lines (after adapters/plzen.py).
Its home is kraj/adapters/liberec.py; the original lies in registers/LBK/adapter_liberec.py. The region object is the running build's own (_REG), so the Operators and Pak objects sections count these cards."""
import html, os, re, sys
import regional
M = sys.modules['__main__']
if not hasattr(M, '_REG'): import build as M
E = lambda s: html.escape(str(s), quote=True)
_bus = regional.installed
def _inst(o):       # regional.installed looks into the -bus.pak files only; the trams are in a file of their own
    f = os.path.join(regional.GAME, '-'.join(o.split('-')[:2]) + '-tram.pak'); d = open(f, 'rb').read() if os.path.exists(f) else b''
    return o.encode() + b'-' in d or o.encode() + b'\0' in d or _bus(o)
regional.installed = _inst
def card(cid, opt, spec, group):
    r = M._REG.setdefault('liberec', regional.Region('liberec')); r.kraj = 'LBK'; r.clear = True
    lab, title, sub, n, body = r.card(cid[2:], opt.get('label')); title = E(opt['title']) if opt.get('title') else title; one, many = ('tram', 'trams') if group['mode'] == 'tram' else ('bus', 'buses')
    if one == 'tram':       # only the words the card builder itself writes; the notes are the design's own
        w = lambda m: f'{m[1]} {one if m[1] == "1" else many}'
        body = re.sub(r'(?<=min · )(\d+) bus(?:es)?(?=</h4>)', w, body); head, sep, rest = body.partition('</p>'); body = re.sub(r'(?<=, )(\d+) bus(?:es)?(?=[;.])', w, head) + sep + rest
        body = body.replace('<p class="brsub">Buses on ', '<p class="brsub">Trams on ').replace('no real bus on this road within 3 min of ', 'no real tram on this road within 3 min of ').replace('A bus that starts on the way', 'A tram that starts on the way').replace('no real bus starts here', 'no real tram starts here')
    data = f'data-src="{E(spec["slug"])}#{E(cid)}" data-hash="HASH" data-new="1"'
    return M.article(cid, group['mode'], lab, title, sub, n, f'{many if n > 1 else one} needed', body, data)

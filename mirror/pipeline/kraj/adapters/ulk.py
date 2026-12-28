"""Cards of the Ústecký pages that hold trams or trolleybuses (specs written by registers/ULK/pages.py): regional.Region's cards, with the right word for the vehicle (after adapters/plzen.py).
opt['sheet'] = the design's folder. The region object is the running build's own (_REG), so the Operators and Pak objects sections count these cards."""
import html, os, re, sys
import regional
M = sys.modules['__main__']
if not hasattr(M, '_REG'): import build as M
E = lambda s: html.escape(str(s), quote=True)
_bus = regional.installed
def _inst(o):       # regional.installed looks into the -bus.pak files only; trolleybuses and trams are in files of their own
    for k in ('trolleybus', 'tram'):
        f = os.path.join(regional.GAME, '-'.join(o.split('-')[:2]) + f'-{k}.pak'); d = open(f, 'rb').read() if os.path.exists(f) else b''
        if o.encode() + b'-' in d or o.encode() + b'\0' in d: return True
    return _bus(o)
regional.installed = _inst
WORD = {'tram': ('tram', 'trams'), 'trolley': ('trolleybus', 'trolleybuses')}; CITY = {'most': 'DPMostLitvinov'}
def card(cid, opt, spec, group):
    sh = opt['sheet']; r = M._REG.setdefault(sh, regional.Region(sh)); r.lab = {k: re.sub(r'^(Bus|Tram|Trolleybus) (?=\d)', '', v) for k, v in r.lab.items()}; r.kraj = 'ULK'; r.city = CITY.get(sh, r.city)          # the plan calls the page of most/ 'most-litvinov'
    lab, title, sub, n, body = r.card(cid[2:], opt.get('label')); title = E(opt['title']) if opt.get('title') else title; one, many = WORD.get(group['mode'], ('bus', 'buses'))
    if one != 'bus':       # only the words the card builder itself writes; the notes are the design's own
        w = lambda m: f'{m[1]} {one if m[1] == "1" else many}'
        body = re.sub(r'(?<=min · )(\d+) bus(?:es)?(?=</h4>)', w, body); head, sep, rest = body.partition('</p>'); body = re.sub(r'(?<=, )(\d+) bus(?:es)?(?=[;.])', w, head) + sep + rest
        body = body.replace('<p class="brsub">Buses on ', f'<p class="brsub">{many.capitalize()} on ').replace('no real bus at ', f'no real {one} at ').replace('no real bus all the way at ', f'no real {one} all the way at ')
    data = f'data-src="{E(spec["slug"])}#{E(cid)}" data-hash="HASH" data-new="1"'
    return M.article(cid, group['mode'], lab, title, sub, n, f'{many if n > 1 else one} needed' if one != 'bus' else 'buses needed', body, data)

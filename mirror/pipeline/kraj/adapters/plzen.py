"""Cards of the Plzeň city page (sheets/plzen-city.json, written by kraj/plzen_spec.py): regional.Region's cards, with 'trams' and 'trolleybuses' on those lines (as adapters/hradec.py does for Hradec Králové).
The region object is the running build's own (_REG), so the Operators and Pak objects sections count these cards."""
import html, os, re, sys
import regional
M = sys.modules['__main__']
if not hasattr(M, '_REG'): import build as M
E = lambda s: html.escape(str(s), quote=True)
_bus = regional.installed
def _inst(o):       # regional.installed looks into the -bus.pak files only; PMDP's trolleybuses and trams are in files of their own
    for k in ('trolleybus', 'tram'):
        f = os.path.join(regional.GAME, '-'.join(o.split('-')[:2]) + f'-{k}.pak')
        d = open(f, 'rb').read() if os.path.exists(f) else b''
        if o.encode() + b'-' in d or o.encode() + b'\0' in d: return True          # ...-26Tr-Bat is a whole name
    return _bus(o)
regional.installed = _inst
if _inst('VZ-PMDP-26Tr-pmdpzelenobila-26Tr-Bat'): regional.BUILT.add('VZ-PMDP-26Tr-pmdpzelenobila-26Tr-Bat')          # one vehicle of a paint, not a .dat file of its own
WORD = {'tram': ('tram', 'trams'), 'trolley': ('trolleybus', 'trolleybuses')}
def card(cid, opt, spec, group):
    r = M._REG.setdefault('plzen-city', regional.Region('plzen-city')); r.kraj = 'PLK'; r.clear = True          # the plan calls the page 'plzen'
    lab, title, sub, n, body = r.card(cid[2:], opt.get('label')); title = E(opt['title']) if opt.get('title') else title; one, many = WORD.get(group['mode'], ('bus', 'buses'))
    if one != 'bus':       # only the words the card builder itself writes; the notes are the design's own
        w = lambda m: f'{m[1]} {one if m[1] == "1" else many}'
        body = re.sub(r'(?<=min · )(\d+) bus(?:es)?(?=</h4>)', w, body); head, sep, rest = body.partition('</p>')
        body = re.sub(r'(?<=, )(\d+) bus(?:es)?(?=[;.])', w, head) + sep + rest
        body = body.replace('<p class="brsub">Buses on ', f'<p class="brsub">{many.capitalize()} on ')
    body = body.replace('no real bus within 3 min of ', f'no real {one} on this road within 3 min of ').replace('A bus that starts on the way', f'A {one} that starts on the way').replace('no real bus starts here', f'no real {one} starts here')
    sub = re.sub(r'^\s*·\s*', '', re.sub(r'licences? PMDP\w+(?:, PMDP\w+)* · ', '', sub))          # PMDP's feed has no licence numbers
    data = f'data-src="{E(spec["slug"])}#{E(cid)}" data-hash="HASH" data-new="1"'
    return M.article(cid, group['mode'], lab, title, sub, n, f'{many if n > 1 else one} needed', body, data)

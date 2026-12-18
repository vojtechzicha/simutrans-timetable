"""Cards of the Karvinsko · Orlovsko · Havířovsko page (sheets/karvinsko.json, spec slug "%karvinsko").

- Town lines of Karviná (511-520) and Orlová (501-505): adapters/hko_mhd.py, as on the Havířov page (state 2026-12-15 of the town sheet).
- Regional lines (912 Havířovsko, 873 Karvinsko, 874 Orlovsko): the cards of pipeline/karvinsko (the HKO regional sheet's lines on the
  timetable of 15 Dec 2026, run by the odis-regional-hko scripts with --base karvinsko), drawn by regional.Region('karvinsko') with their
  stop lists; the buses are the old card's (ODIS Regional Havirovsko Karvinsko Orlovsko, 20 Oct 2026), per Simutrans line name. Each card
  keeps its place in the register: data-src="odis-regional-havirovsko-karvinsko-orlovsko#l-<line>".
- Coaches (opt {"coach": licence}): data/karvinsko_coaches.json (../karvinsko_coaches.py), new cards of this page (data-new)."""
import html, json, os, re
import build as b, regional
from adapters import hko_mhd as m
E = lambda s: html.escape(str(s), quote=True)
OLDREG = 'odis-regional-havirovsko-karvinsko-orlovsko'
_R = None
def R():
    global _R
    if _R is None: _R = regional.Region('karvinsko')
    return _R
U = lambda *x: '<ul>' + ''.join(f'<li>{y}</li>' for y in x) + '</ul>'
m.HAND.update({
    'l514': U('Game line 514 (Fryštát → Ráj, státní hranice → Staré Město → the 520 loop → Fryštát, every 60) becomes the Staré Město line, every 120 per '
              'entry: delete its stops Fryštát → Ráj, státní hranice → Fryštát (the leg 514 no longer runs in the afternoon); keep Fryštát → Staré Město and the '
              '520 loop back to Fryštát; then add Fryštát → Staré Město again and Staré Město → Fryštát straight (513\'s 6 stops). The card lists the stops in order.',
              'Fryštát → Staré Město: <b>Every 120, Offset 9</b> (odd hours; was Fryštát → Ráj Every 60 Offset 26 and Ráj → Staré Město Every 60 Offset 47). '
              'Staré Město → loop → Fryštát: Every 60, Offset 24 → <b>Every 120, Offset 29</b>. New: Fryštát → Staré Město <b>Every 120, Offset 69</b>; '
              'Staré Město → Fryštát <b>Every 120, Offset 89</b>.',
              'New game line <b>514 Ráj</b>: Fryštát → Ráj, státní hranice Every 60 Offset 9, back Every 60 Offset 29 (stops on the card); 1 bus more (to come).',
              '514\'s two buses stay on 514.'),
})

def _bake(slug):
    import sys
    f = sys._getframe(2)
    while f is not None and 'reg' not in f.f_locals: f = f.f_back
    if f is not None and isinstance(f.f_locals['reg'], dict): f.f_locals['reg'].setdefault(slug, b.REG.get(slug))

def old_buses(L):
    """{Simutrans line name: [li]} and the not-needed li of the old regional card"""
    a = b.src(OLDREG).article('l-' + L); out = {}; spare = []
    if not a: return out, spare
    for mm in re.finditer(r'<p class="brsub">Buses on ([\s\S]*?)</p>\s*<ul class="vs">', a):
        ul = b.element(a, mm.end() - len('<ul class="vs">'), 'ul')
        out[b.text_of(mm.group(1))] = [b.element(ul, x.start(), 'li') for x in re.finditer(r'<li class="v', ul)]
    for d in re.findall(r'<details class="nn">[\s\S]*?</details>', a):
        spare += [b.element(d, x.start(), 'li') for x in re.finditer(r'<li class="v', d)]
    return out, spare

def rows_reg(h):
    """[(Simutrans line, entry, every, offset, also)] of a regional card (old or new)"""
    out = []
    for sd in re.finditer(r'<div class="sched"><h4>Simutrans line ([\s\S]*?) · every', h):
        name = b.text_of(sd.group(1)); st = re.search(r'<table class="st2">([\s\S]*?)</table>', h[sd.end():]).group(1)
        k = 0
        for tr in re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', st):
            c = re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)
            if len(c) < 4 or '<th' in tr: continue
            v = lambda x: b.text_of(re.sub(r'<small[\s\S]*?</small>', '', x))
            ent = b.text_of(re.sub(r'<br>[\s\S]*$', '', c[0])).split(' → ')[0]      # the entry's stop (its end may be named by the real stop or the merged one)
            out.append((name, f'{ent} (entry {k + 1})', v(c[1]), v(c[2]), v(c[3]))); k += 1
    return out

def regional_card(L, opt, group):
    _bake(OLDREG)
    lab, title, sub, need, body = R().card(L, opt.get('label'))
    ob, spare = old_buses(L); parked = []
    names = [y['name'] for y in R().S[L]['sim']]
    for y in R().S[L]['sim']:
        lis = ob.get(y['name'], [])
        keep, extra = lis[:y['need']], lis[y['need']:]
        parked += extra
        if len(keep) < y['need']:
            keep += [f'<li class="v added"><div class="num">to come</div><div class="vt">one more bus for {E(y["name"])}: the sheet of 20 Oct had fewer (the coordinator picks it)</div></li>'] * (y['need'] - len(keep))
        body = body.replace(f'<p class="brsub">Buses on {E(y["name"])}</p><ul class="vs"></ul>', f'<p class="brsub">Buses on {E(y["name"])} · {y["need"]} needed</p><ul class="vs">{"".join(keep)}</ul>', 1)
    for k, v in ob.items():
        if k not in names: parked += v
    if parked:
        pk = ''.join(re.sub(r'<li class="v( [a-z]+)?">', '<li class="v spare">', x, count=1)[:-5] + '<span class="addn">not needed from 15 Dec: park it</span></li>' for x in parked)
        body += f'<p class="brsub">Not needed now ({len(parked)})</p><ul class="vs">{pk}</ul>'
    if spare: body += f'<details class="nn"><summary>{len(spare)} more, not needed (as on the sheet of 20 Oct)</summary><ul class="vs">{"".join(spare)}</ul></details>'
    old = b.src(OLDREG).article('l-' + L) or ''
    o, n = rows_reg(old), rows_reg(body)
    ch = ''
    if o != n:
        on = {(x[0], x[1]): x for x in o}; nn = {(x[0], x[1]): x for x in n}; it = []
        for k in nn:
            if k in on and on[k][2:] != nn[k][2:]: it.append(f'{E(k[0])}, {E(k[1])}: {E(m.fmt(on[k]))} → <b>{E(m.fmt(nn[k]))}</b>')
            if k not in on: it.append(f'{E(k[0])}, {E(k[1])}: new, <b>{E(m.fmt(nn[k]))}</b>')
        gone = sorted({k[0] for k in on} - {k[0] for k in nn})
        for g in gone: it.append(f'Simutrans line {E(g)}: not needed any more (its buses are parked)')
        ch = '<ul>' + ''.join(f'<li>{x}</li>' for x in it) + '</ul>'
        CHG['l-' + L] = ch
        body = f'<div class="lnote"><b>Changed since the sheet of 20 Oct 2026</b> (not built: nothing to retype unless you built it):{ch}</div>' + body
    body += ''.join(f'<p class="lnote">{x}</p>' for x in opt.get('notes', []))
    data = f'data-src="{OLDREG}#l-{E(L)}" data-hash="HASH"'
    return b.article('l-' + L, group['mode'], lab, title, sub, need, 'buses needed', body, data)
CHG = {}

_CO = None
def coach_card(cid, opt, group):
    global _CO
    if _CO is None: _CO = json.load(open(os.path.join(b.HERE, 'data', 'karvinsko_coaches.json'), encoding='utf-8'))
    x = _CO[opt['coach']]
    data = f'data-src="karvinsko#{E(cid)}" data-hash="HASH" data-new="1"'
    return b.article(cid, 'coach', x['label'], E(x['title']), E(x['sub']), x['need'], 'coaches needed', x['body'], data)

def card(cid, opt, spec, group):
    if opt.get('coach'): return coach_card(cid, opt, group)
    if cid.startswith('l-'): return regional_card(cid[2:], opt, group)
    return m.card(cid, opt, spec, group)

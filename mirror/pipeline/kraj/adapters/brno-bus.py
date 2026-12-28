"""Cards of "Brno: buses" (sheets/brno-bus.json, spec slug "%brno-bus"; written by ../brno_bus_spec.py), 18 Dec 2026.

The cards come from the brno-bus pipeline's state of 15 Dec 2026 (../brno-bus/states/2026-12-15.json), rendered by its 05_render.py into
brno-bus/data/derived/2026-12-15/Brno Bus Peak Fleet.html (not published itself). Each card is drawn with build.city_bus_card (the
schedule rows cell by cell, the buses with their notes, the not-needed ones folded), plus:
- the stops to build, in order (data/brno-bus_stops.json from ../brno_bus_stops.py: the variant the row's typed minutes run; empty runs and
  an untimed far end named; where the number changes; All off before an empty run);
- the card's own notes from the spec (opt "notes": to check, partner lines).
Register: a card that continues a card of the old sheet "Brno buses" (opt "from") keeps that card's id and reads its mark there
(data-src = brno-bus-peak-fleet#<id>, data-hash = that card's hash), so build.own_register can carry it; a new card is this page's own."""
import html, json, os, re, sys
import build as b
E = lambda s: html.escape(str(s), quote=True)
OLD = 'brno-bus-peak-fleet'
RENDER = os.path.join('pipeline', 'brno-bus', 'data', 'derived', '2026-12-15', 'Brno Bus Peak Fleet.html')
STOPS = json.load(open(os.path.join(b.HERE, 'data', 'brno-bus_stops.json'), encoding='utf-8'))

class _Render(b.Src):
    def __init__(s):
        s.slug = 'brno-bus-2026-12-15'; s.file = RENDER; s.lines = {}
        s.html = open(os.path.join(b.ROOT, RENDER), encoding='utf-8').read()
_R = None; _SC = None
def render():
    global _R, _SC
    if _R is None: _R = _Render(); _SC = b.city_bus_schedules(_R)
    return _R, _SC

def _bake(slug):
    """build.py bakes the register snapshot only for plain cards: add the old sheet's entry (its marks, if any)"""
    f = sys._getframe(2)
    while f is not None and 'reg' not in f.f_locals: f = f.f_back
    if f is not None and isinstance(f.f_locals['reg'], dict): f.f_locals['reg'].setdefault(slug, b.REG.get(slug))

def stops_html(legs):
    """one Simutrans line's round, numbered in typing order; timed stops bold; where the number changes; an empty run; All off before it"""
    if not legs: return ''
    li = ''; notes = []; prev = None; multi = len({x['line'] for x in legs if not x.get('empty')}) > 1; first = True
    for i, g in enumerate(legs):
        if g.get('empty'):
            li += f'<li><i>empty run to {E(g["to"])}</i> <small>(no stops, about {g.get("minutes", "?")} min)</small></li>'; prev = None; continue
        nx = next((x for x in legs[i + 1:] + legs[:i + 1] if not x.get('empty')), None)
        joins = nx is not None and nx['stops'][0] == g['stops'][-1] and not (i + 1 < len(legs) and legs[i + 1].get('empty'))
        seq = g['stops'][:-1] if joins else g['stops']
        for j, z in enumerate(seq):
            end = j == len(seq) - 1 and not joins
            num = f' <small>(numbered {E(g["line"])} from here)</small>' if j == 0 and (multi and first or prev is not None and prev != g['line']) else ''
            first = False; tm = j == 0 and not g.get('untimed')
            li += (f'<li>{("<b>" + E(z) + "</b>") if tm else E(z)}{num}' + (' <small>(not timed: the bus leaves on arrival)</small>' if j == 0 and g.get('untimed') else '')
                   + (' <small>(All off)</small>' if end else '') + '</li>')
        prev = g['line']
        oth = [o for o in g.get('other', []) if o['without'] or o['also'] or o.get('order')]
        if oth and g.get('times'): notes.append(f'This variant: from {g["fr"]} {", ".join(g["times"])}')
        for o in oth:
            bit = ([f'skip {", ".join(o["without"])}'] if o['without'] else []) + ([f'also stop at {", ".join(o["also"])}'] if o['also'] else []) \
                + (['stop in another order'] if o.get('order') and not o['without'] and not o['also'] else [])
            notes.append(f'Not this variant: from {g["fr"]} {", ".join(o["times"])}, which {" and ".join(bit)}')
    n = li.count('<li>'); live = [x for x in legs if not x.get('empty')]
    closed = live[-1]['to'] == live[0]['fr'] or legs[-1].get('empty')
    tail = f'<p>Then {E(live[0]["fr"])} again, stop 1.</p>' if closed else f'<p>Then on to {E(live[0]["fr"])} with no stops between, stop 1 again.</p>'
    return (f'<div class="stops"><h5>Stops to build, in order ({n}) · timetable of Tue 15 Dec 2026 · bold = timed</h5><ol>{li}</ol>' + tail
            + ''.join(f'<p>{E(x)}.</p>' for x in notes) + '</div>')

_CO = None
def coach_card(cid, opt, spec, group):
    global _CO
    if _CO is None: _CO = json.load(open(os.path.join(b.HERE, 'data', 'brno-bus_coaches.json'), encoding='utf-8'))
    x = _CO[cid]; data = f'data-src="{E(spec["slug"])}#{E(cid)}" data-hash="HASH" data-new="1"'
    return b.article(cid, 'coach', x['label'], E(x['title']), E(x['sub']), x['need'], 'coaches needed' if x['need'] != 1 else 'coach needed', x['body'], data)

POINTER = {'302': ('Brno – Kuřim', 'DPMB runs the trips between Zoologická zahrada and U Luhu; ČSAD Tišnov the rest.'),
           '303': ('Brno – Veverská Bítýška', 'DPMB runs part of the trips; ČSAD Tišnov the rest.')}
def pointer_card(cid, opt, spec, group):
    t, why = POINTER[opt['pointer']]
    data = f'data-src="{E(spec["slug"])}#{E(cid)}" data-hash="HASH" data-new="1"'
    body = (f'<p class="lnote"><b>On the page {E(opt["where"])}.</b> IDS JMK line {E(opt["pointer"])} ({E(t)}) is one line run by two operators: {E(why)} '
            f'It is designed once, with all its trips and both operators\' buses, on {E(opt["where"])}. Nothing to type here.</p>')
    return b.article(cid, group['mode'], opt['pointer'], E(t), E('on ' + opt['where']), 0, 'buses here', body, data)

# names the timetable abbreviates, written out as on the regional pages (the pipeline keeps the timetable's own: they are its keys)
FULL = {'Otnice, zdrav.stř.': 'Otnice, zdravotní středisko', 'Otnice, host. U Marků': 'Otnice, hostinec U Marků', 'Milešovice, zast.': 'Milešovice, zastávka',
        'Milešovice, host. Laštůvka': 'Milešovice, hostinec Laštůvka', 'Bílovice nad Svitavou, žel. stanice': 'Bílovice nad Svitavou, železniční stanice'}
def full(h):
    for a, z in FULL.items(): h = h.replace(E(a), E(z))
    return h

def card(cid, opt, spec, group):
    if opt.get('coach'): return coach_card(cid, opt, spec, group)
    if opt.get('pointer'): return pointer_card(cid, opt, spec, group)
    R, SC = render(); rid = opt['render']
    if opt.get('from'):
        info = {l['id']: l for l in b.IDX[OLD]['lines']}[opt['from']]
        data = f'data-src="{OLD}#{E(opt["from"])}" data-hash="{E(info["hash"])}"'; _bake(OLD)
    else:
        data = f'data-src="{E(spec["slug"])}#{E(cid)}" data-hash="HASH" data-new="1"'
    h = b.city_bus_card(R, rid, data, group['mode'], SC, None)
    h = h.replace(f'id="{rid}"', f'id="{cid}"', 1).replace(f'href="#{rid}"', f'href="#{cid}"')
    h = re.sub(r'course [^ ]+/0 · (Designed, not recorded)', r'\1', h)            # a designed bus has no kurz
    st = ''.join(stops_html(x['legs']) for x in STOPS.get(cid, []))
    k = h.index('<p class="need">'); k = h.index('</p>', k) + 4; h = h[:k] + st + h[k:]
    notes = ''.join(f'<p class="lnote">{x}</p>' for x in opt.get('notes', []))
    if notes: h = h.replace('</header>', '</header>' + notes, 1)
    return full(h)

"""sheets/karvinsko.json: Karvinsko · Orlovsko · Havířovsko (Moravskoslezský kraj, okres Karviná and the regional lines of Havířov): the
Karviná and Orlová town lines (town sheet, 15 Dec 2026 state), the regional lines (pipeline/karvinsko), the coaches the plan gives the
okres (karvinsko_coaches.py) and the trains the plan gives it (cards of Trains ODIS / Trains long distance, as they are).
python3 kraj/karvinsko_spec.py && python3 kraj/build.py karvinsko && python3 kraj/hko_check.py karvinsko"""
import html, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); sys.path.insert(0, HERE)
import build as b
from adapters import karvinsko as A
m = A.m
E = lambda s: html.escape(str(s), quote=True)
ld = lambda p: json.load(open(p, encoding='utf-8'))
PLAN = ld(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'plan.json'))['S']['karvinsko']
ST = ld(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'))['sheets']['karvinsko']
KC = ld(os.path.join(PIPE, 'karvinsko', 'config.json'))
CO = ld(os.path.join(HERE, 'data', 'karvinsko_coaches.json')); COL = ld(os.path.join(HERE, 'data', 'karvinsko_coaches_left.json'))
KAR = ['l511', 'l512', 'l514', 'l515', 'l516', 'l517', 'l518', 'l519']; ORL = ['l501', 'l502', 'l504', 'l505']
REG = [c[1] for c in PLAN['cards'] if c[0] == 'odis-regional-havirovsko-karvinsko-orlovsko']
TRAINS = [[c[0], c[1]] for c in PLAN['cards'] if c[0].startswith('trains-')]
COACHES = sorted(CO, key=lambda k: CO[k]['label'])
groups = [dict(id='karvina', label='Karviná', title='Karviná town buses', mode='town', cards=[['%karvinsko', c] for c in KAR]),
          dict(id='orlova', label='Orlová', title='Orlová town buses', mode='town', cards=[['%karvinsko', c] for c in ORL]),
          dict(id='bus', label='Regional', title='Regional buses', mode='bus', cards=[['%karvinsko', c] for c in REG]),
          dict(id='coach', label='Coaches', title='Coaches', mode='coach', sub='Long-distance and international coaches whose end away from Praha is Ostrava or Karviná: the part in Czechia, every 480 (they run once or twice a day).',
               cards=[['%karvinsko', 'c-' + CO[k]['label'], {'coach': k}] for k in COACHES]),
          dict(id='rail', label='Trains', title='Trains', mode='rail', cards=TRAINS)]
# ---- in the game: the town lines (not in the register: every line counts as built); the regional ones are not built
chg = ''
for c in KAR + ORL:
    x = m.change(c)
    if x: chg += f'<li id="chg-{c}"><a href="#{c}">{c[1:]}</a>{x}</li>'
same = [c[1:] for c in KAR + ORL if not m.change(c)]
for c in REG: b.text_of(A.regional_card(c[2:], {}, groups[2]))           # fills A.CHG
rch = ''.join(f'<li id="chg-{c}"><a href="#{c}">{c[2:]}</a> (not built){x}</li>' for c, x in A.CHG.items())
sections = [dict(id='chg', nav='In the game', place='top', html=(
    '<h2 id="chg">In the game: changes for the timetable of 15 Dec 2026</h2>'
    '<p class="sub">Town lines against the Havířov / Karviná / Orlová sheet of 20 Oct 2026; Karviná has a new timetable from 13 Dec, Orlová\'s trunk leaves '
    'Lazy 6 min earlier. Unchanged: ' + ', '.join(same) + '. Regional lines against the regional sheet of 21 Oct, which is not built: what changed, for reference.</p>'
    f'<ul class="sub" style="padding-left:20px">{chg}{rch}</ul>'))]
lab = KC.get('line_labels', {})
chk = ''.join(f'<li><b>{E(lab.get(L, L))}:</b> {E(w)} The other way: {E(o)}</li>' for L, w, o in KC.get('owner_checks', []))
chk += ('<li><b>512</b> keeps :10 / :50, exact all morning and at 15:50, 16:10, 16:50; its 15:10 and 17:10 slots have no real bus (17:25 is 15 min later). '
        'The other way: every 60 at :50 only (13:50–16:50 exact), the same 2 buses.</li>'
        '<li><b>501</b>: the 13:00 slot to Dětmarovice is the real 12:58, which turns at Lutyně, and the 14:18 back from Dětmarovice is the real 14:30 from Lutyně '
        '(both as on the sheet of 20 Oct, the Orlová trunk the owner set).</li>'
        '<li><b>The Frýdek-Místek – Havířov lines 365–369</b> and Těšínsko\'s 980 pass buses among them at both ends (timetable notes: 365 ⇄ 366 four times each way '
        'in the afternoon, 366 → 369 twice, 367 → 980 twice), at no regular minute: kept as one Simutrans line per real line.</li>'
        '<li><b>Coaches</b>: each typed every 480 at its real minutes; two of the three slots a day have no real coach. The other way: leave a coach out where '
        'its Czech stops are all served by trains (owner\'s call).</li>')
KS = ld(os.path.join(PIPE, 'karvinsko', 'data', 'derived', 'schedule.json')); hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60); ap = []
for L, x in KS.items():                     # as new_spec.py: typed departures 12:30-18:30 with no real departure of their leg within 3 min
    if L.startswith('_'): continue
    for y in x['sim']:
        for g in y['legs']:
            if g.get('untimed') or not g.get('real'): continue
            deps = [t['d'] for t in g.get('trips', [])]
            miss = [t for t in range(750, 1111) if t % y['every'] in g['real'] and not any(abs(t - d) <= 3 for d in deps)]
            if miss: ap.append(f"<b>{E(y['name'])}</b> from {E(g['fr'])}: no real bus within 3 minutes of {', '.join(hm(t) for t in miss)}")
chk += '<li>Regional rows with no real bus near a typed departure (the real buses run at no regular minute there): ' + '; '.join(ap) + '.</li>'
chk += '<li>Town lines: the trips off the pattern are named in each row\'s Fit column.</li>'
sections.append(dict(id='checks', nav='To check', place='top', html=f'<h2 id="checks">To check</h2><ul class="sub" style="padding-left:20px">{chk}</ul>'))
# ---- every line the plan gives this page
UN = KC.get('unmodelled', {})
li = ['<b>On this page:</b> Karviná 511, 512, 514, 515, 516, 517, 518, 519 (513 and 520 run on 514), Orlová 501, 502, 504, 505 (503 runs on 504); regional '
      + ', '.join(c[2:] for c in REG) + '; coaches ' + ', '.join(CO[k]['label'] for k in COACHES) + '.',
      '<b>On Ostrava: buses</b> (the Hranečník cards): 440, 441, 442, 531, 534, 535.',
      '<b>On Opavsko · Hlučínsko:</b> 555 Bohumín – Ostrava (licences 904555 and 874555).',
      '<b>On Novojičínsko:</b> 374 and 379 (Z-Group, licences 883374, 884374, 883379, 863379; the plan counts them here by their Ostrava licence).',
      '<b>365</b> (912365 + 863365): the plan puts the line on Frýdecko · Těšínsko and its card here; the card stays here until the coordinator decides.']
for L, w in UN.items(): li.append(f'<b>{E(L)}:</b> {E(w)}')
for lic, nm, why in COL: li.append(f'<b>{E(lic[-3:])}</b> ({E(nm)}): {E(why)}; not modelled.')
li.append('<b>Bohumín, Nový Bohumín, Eduarda Beneše</b> (one trip each of 546 and 557 in the afternoon) is on 555 (Opavsko · Hlučínsko page).')
sections.append(dict(id='lines', nav='Lines', html='<h2 id="lines">Every line of the okres</h2><ul class="sub" style="padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in li) + '</ul>'))
sections.append(dict(id='partners', nav='Through buses', html=(
    '<h2 id="partners">Buses that run on as another line</h2><ul class="sub" style="padding-left:20px">'
    '<li><b>514 → 520 / 513</b> (Karviná): one Simutrans line, card 514.</li>'
    '<li><b>501 / 504 / 503</b> (Orlová): the trunk, cards 501 and 504.</li>'
    '<li><b>558 ⇄ 555</b> at Bohumín, Nový Bohumín, železniční stanice: the timetable joins them on 4 of 558\'s afternoon trips (Orlová 15:02, 16:02, 17:02 on as 555 '
    'to Ostrava) and 5 of 555\'s (Ostrava 13:20, 14:50, 16:50, 17:50 on as 558 to Orlová). 555 is on the Opavsko · Hlučínsko page: the joint line is to be '
    'designed with it (the coordinator tells that page). Here 558 is still its own line.</li>'
    '<li><b>583 ⇄ 441</b> at Havířov, Město: 441 from Ostrava arrives at železniční stanice and leaves as 583 to Karviná 1 min later, and 583 from Karviná arrives at '
    'nemocnice and leaves as 441 (5 of 5 afternoon arrivals each way; the same buses on 20 Oct). 441 is a built card of Ostrava: buses: the joint line '
    'is for the coordinator. Here 583 is still its own line.</li>'
    '<li><b>534 → 533</b> at Karviná, Fryštát: 7 of 9 afternoon 534 arrivals are followed by a 533 departure 2 min later (no bus seen doing it on 20 Oct); '
    '534 is on Ostrava: buses. Not modelled.</li>'
    '<li><b>543 → 546</b> at Dětmarovice: two buses seen on 20 Oct (13:12 and 15:12 from Ostrava); not regular, not modelled.</li></ul>')))
spec = dict(slug='karvinsko', page_title='Karvinsko · Orlovsko · Havířovsko', output='Karvinsko - Orlovsko - Havířovsko.html', title='Karvinsko · Orlovsko · Havířovsko',
            eyebrow='Moravskoslezský kraj · okres Karviná and the Havířov regional lines · timetable of Tuesday 15 Dec 2026',
            lede=('The town buses of Karviná and Orlová, the regional buses of Havířovsko, Karvinsko and Orlovsko, the coaches and the trains of okres Karviná. '
                  'Timetable of Tuesday 15 Dec 2026; buses as seen on the ODIS live map on Tuesday 20 Oct 2026 (no later poll). Each card lists its stops in the order to build them.'),
            stats=[], how=['<b>Typing the buses.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at; Leave up to stays automatic. '
                           'Offsets count from 01:00 and every terminal is a loop, so each value is the real departure minus 61 (mod the interval); the real time '
                           'is shown under it. Every 0 = no timetable (the bus leaves on arrival).',
                           '<b>Typing the trains.</b> Offset is the real time minus 60 (mod the interval), odd hours first; stations keep the real minute.',
                           '<b>Buses:</b> each card keeps the buses of the sheets of 20–21 Oct; "to come" marks a bus still to be picked.'],
            groups=groups, sections=sections)
json.dump(spec, open(os.path.join(HERE, 'sheets', 'karvinsko.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('sheets/karvinsko.json', {g['id']: len(g['cards']) for g in groups}, 'town changes:', [c for c in KAR + ORL if m.change(c)], 'regional changes:', list(A.CHG))

"""sheets/karvinsko.json: Karvinsko · Orlovsko · Havířovsko (Moravskoslezský kraj): the town lines of Karviná and Orlová, the regional lines of Havířovsko,
Karvinsko and Orlovsko (pipeline/karvinsko, designed on 22 Dec 2026), the coaches the plan gives the okres (karvinsko_coaches.py) and its trains:
data/karvinsko_rail.json when it exists (with the long-distance cards of Trains long distance), else the cards of Trains ODIS / Trains long distance.
Nothing on it is built in the game except the trains; the six lines of the old Ostrava bus sheet have a change-list entry each, because the owner had ticked them there.
python3 kraj/karvinsko_spec.py && python3 kraj/build.py karvinsko && python3 kraj/hko_check.py karvinsko"""
import html, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE); sys.path.insert(0, HERE)
import hko_check as k
import hko_buses as hb
from havirov_spec import HOW, lists
from adapters import karvinsko as A
E = lambda s: html.escape(str(s), quote=True)
ld = lambda p: json.load(open(p, encoding='utf-8'))
PLAN = ld(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'plan.json'))['S']['karvinsko']
KC = ld(os.path.join(PIPE, 'karvinsko', 'config.json'))
_C = ld(os.path.join(HERE, 'data', 'karvinsko_coaches.json')); CO, LEFT, POINT = _C['cards'], _C['left'], _C['point']
KAR = ['l' + L for L in sorted(KC['lines']) if '511' <= L <= '520']; ORL = ['l' + L for L in sorted(KC['lines']) if '501' <= L <= '505']
REG = [('l' if L in A.OSTRAVA else 'l-') + L for L in sorted(KC['lines']) if 'l' + L not in KAR + ORL]
RF = os.path.join(HERE, 'data', 'karvinsko_rail.json'); RAIL = ld(RF) if os.path.exists(RF) else None
TRAINS = [[c[0], c[1]] for c in PLAN['cards'] if c[0].startswith('trains-') and not (RAIL and c[0] == 'trains-odis')]
if RAIL: TRAINS += [['@karvinsko_rail', l['id'], {}] for l in RAIL['lines'] if not l['id'].endswith('-built')]
COACHES = sorted(CO, key=lambda c: CO[c]['label']); JAN = [CO[c]['label'] for c in COACHES if CO[c].get('export')]      # read in the week 11-17 Jan 2027 (karvinsko_coaches.py NEW)
groups = [dict(id='karvina', label='Karviná', title='Karviná town buses', mode='town', cards=[['%karvinsko', c] for c in KAR]),
          dict(id='orlova', label='Orlová', title='Orlová town buses', mode='town', cards=[['%karvinsko', c] for c in ORL]),
          dict(id='bus', label='Regional', title='Regional buses', mode='bus', cards=[['%karvinsko', c] for c in REG]),
          dict(id='coach', label='Coaches', title='Coaches', mode='coach', cards=[['%karvinsko', c, {'coach': CO[c]['lic']}] for c in COACHES],
               sub='Long-distance and international coaches of Ostrava and Karviná: the part between their first and last stop in Czechia. The card says on which days the real coach runs.'
                   + (f' Timetable of 11–17 Jan 2027 for {", ".join(JAN)}' + (', of Tuesday 15 Dec 2026 for the others.' if len(JAN) < len(COACHES) else '.') if JAN else '')),
          dict(id='rail', label='Trains', title='Trains', mode='rail', cards=TRAINS)]
GAME = {'440': "The game's lines 800440 and 800440B have no times and no buses, and 800440V no times and one bus", '441': "The game's lines 800441 and 800441/583 have no times and no buses",
        '531': "The game's lines 800531 and 800531r (the fast bus, new on this card since 28 Dec 2026) have no times and no buses", '535': "The game's lines 800535, 800535R and 800535r have no times and no buses"}
chg = ''.join(f'<li id="chg-l{L}"><a href="#l{L}">{L}</a>: ' + E(GAME.get(L, f"The game's line 800{L} has no times and no buses")) + ': build this card.'
              + (' Its buses that run on to Karviná are on card <a href="#l-583">583</a>, others on card <a href="#l442">442</a>.' if L == '441' else '') + '</li>' for L in A.OSTRAVA)
bz = lambda *n: sum(s['need'] for x in k.S.values() for s in x['sim'] if s['name'] in n)
partners = [
    '<b>583 ⇄ 441</b> at Havířov, Město: one line, 583 + 441 (card <a href="#l-583">583</a>). Five buses each way run through between 12:21 and 17:21.',
    '<b>564 ⇄ 563</b> at Orlová, Lutyně: one line (card <a href="#l-563">563</a>). <b>448 ⇄ 445</b> at Zábřeh, AVION: one line for the evening bus (card <a href="#l-448">448</a>). '
    '<b>366 → 365</b> and <b>465 → 366</b> at Žermanice: one line for the bus to Dolní Domaslavice, Vidíkov (card <a href="#l-366">366</a>).',
    '<b>365, 366, 367, 368, 369, 465 and 443</b> at Havířov and Žermanice: other buses there also run on with their passengers, once or twice an afternoon each. Here everyone changes; the cards name them.',
    f'<b>442 → 441</b> at Havířov, Podlesí and back at Hranečník: everyone gets off, but one line for both needs {bz("442 + 441")} buses, two lines 4 (card <a href="#l442">442</a>).',
    f'<b>514 → 520</b> at Karviná, Staré Město and back at Fryštát: the same, {bz("514 + 520")} buses for one line, 3 for two (card <a href="#l520">520</a>).',
    '<b>555</b> waits for or is met by 557, 558, 559 and 560 at Nový Bohumín, and 533 by 534 at Karviná, but no bus runs through: separate lines.',
    'In reality buses also change lines, with everyone off, between 534, 531 and 535, 501, 503 and 504, 543 and 546, and 557 to 560. Here each line has its own buses.']
checks = ('<li><b>452</b> runs at the real minutes with two buses. The other way: every 90 with one bus, Offset 77 from Podlesí and 35 from Lutyně. Then the real 14:40 and 15:35 from Lutyně share the 15:06, and most buses are 12 to 29 minutes off.</li>'
          '<li><b>557</b> has one bus and is up to 28 minutes from the real bus. The other way: every 480 with two buses at the real minutes, only the 14:58 from Nový Bohumín 20 minutes later: Offset 236, Also at 339, 401 and 209 (the bus going there) from Lutyně, Offset 253, Also at 317, 377, 133 from Nový Bohumín.</li>'
          '<li><b>546</b> has three buses and is up to 10 minutes from the real bus. The other way: two buses, Offset 34 from Karviná and 35 from Nový Bohumín, up to 20 minutes off.</li>'
          '<li><b>559</b> has one bus and leaves Bohumín at :50; 12:20 and 17:20 are half an hour off. The other way: every 30, 2 buses.</li>'
          '<li><b>531 rychlík</b>: the real fast buses leave Hranečník at :40 and Karviná at :01, in the place of a slow one. The other way: the real minutes, Offset 39 from Hranečník and 0 from Karviná; then it needs three buses and leaves both ends together with 531.</li>'
          '<li><b>538</b>: three of the real buses to Prstná (13:29, 16:29 and 17:29) go by Ráj and Mizerov, here none does. The other way: the way out by Ráj and Mizerov, Offset 9 instead of 7 from Prstná, one bus as now; the ride gets eight minutes longer.</li>'
          '<li><b>513</b>: the bus goes back from Staré Město to Fryštát empty after 14:37 and 15:57.</li>' + lists('karvinsko'))
n = lambda L: L.lstrip('l-')
li = ['<b>On this page:</b> Karviná ' + ', '.join(map(n, KAR)) + '; Orlová ' + ', '.join(map(n, ORL)) + '; regional ' + ', '.join(map(n, REG)) + '; coaches ' + ', '.join(CO[c]['label'] for c in COACHES)
      + '. Every stop served between 13:00 and 19:00 is on one of the lines, here or on Havířov; Bruzovice, Zámostí on 387 of Frýdecko · Těšínsko.',
      '<b>293</b> (Bohumín) is on Opavsko · Hlučínsko; the lines of Český Těšín (731, 738, 740 and others) are on Frýdecko · Těšínsko.'] + [f'<b>{E(L)}:</b> {E(w)}' for L, w in KC['unmodelled'].items()] + ['<b>391, 392 and 990:</b> no trip on the day.']
li.append('<b>Coaches on other pages:</b> ' + ', '.join(f'{E(lic[-3:])} ({E(nm)}) on {E(pg)}' for lic, nm, pg in POINT) + ', 308 and 370 (Brno – Ostrava) on Brno buses.')
for why in dict.fromkeys(w for _, _, w in LEFT):
    q = [(lic, nm) for lic, nm, w in LEFT if w == why]; li.append(f'<b>Coach {E(q[0][0][-3:])}</b> ({E(q[0][1])}): {E(why)}.' if len(q) == 1 else 'Coaches ' + ', '.join(f'<b>{E(l[-3:])}</b> ({E(nm)})' for l, nm in q) + f': {E(why)}.')
li.append('<b>R8 and Ex4</b> (Kraków and Warszawa) at Bohumín are on Trains: long distance.')
if RAIL and RAIL.get('not_modelled_html'): li.append(RAIL['not_modelled_html'])
ul = lambda i, h, x: f'<h2 id="{i}">{h}</h2><ul class="sub" style="padding-left:20px">{x}</ul>'
sections = [dict(id='chg', nav='In the game', place='top', html='<h2 id="chg">In the game</h2><ul class="sub" style="padding-left:20px">' + chg + '</ul>'),
            dict(id='checks', nav='To check', place='top', html=ul('checks', 'To check', checks)),
            dict(id='partners', nav='Through buses', html=ul('partners', 'Buses that run on as another line', ''.join(f'<li>{x}</li>' for x in partners))),
            dict(id='lines', nav='Lines', html=ul('lines', 'Every line of the okres', ''.join(x if x.startswith('<li') else f'<li>{x}</li>' for x in li)))]
UN = hb.units('karvinsko', [L for L in sorted(KC['lines'])]) + [(v, None, CO[c]['label']) for c in COACHES for v in CO[c]['vehicles']]
sections += [dict(id='stations', nav='Stations and stops', html=json.load(open(os.path.join(PIPE, 'registers', 'MSK', 'stations.json'), encoding='utf-8'))['karvinsko'])] + hb.sections(UN)
spec = dict(slug='karvinsko', page_title='Karvinsko · Orlovsko · Havířovsko', output='Karvinsko - Orlovsko - Havířovsko.html', title='Karvinsko · Orlovsko · Havířovsko',
            eyebrow='Moravskoslezský kraj · okres Karviná and the Havířov regional lines · timetable of Tuesday 15 Dec 2026',
            lede='The town buses of Karviná and Orlová, the regional buses of Havířovsko, Karvinsko and Orlovsko, the coaches of Ostrava and Karviná and the trains of the okres. Timetable of Tuesday 15 Dec 2026, vehicles as seen on ' + hb.seen_days() + '. Each bus card lists its stops in the order to build them.',
            stats=[[str(len(UN) - sum(CO[c]['need'] for c in COACHES)), 'buses'], [str(sum(CO[c]['need'] for c in COACHES)), 'coaches']], how=HOW[:2] + ['<b>Typing the trains.</b> Offset is the real time minus 60 (mod the interval), odd hours first; stations keep the real minute.', hb.intro(UN)], groups=groups, sections=sections)
json.dump(spec, open(os.path.join(HERE, 'sheets', 'karvinsko.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('sheets/karvinsko.json', {g['id']: len(g['cards']) for g in groups}, 'trains from', 'karvinsko_rail.json' if RAIL else 'the old cards')

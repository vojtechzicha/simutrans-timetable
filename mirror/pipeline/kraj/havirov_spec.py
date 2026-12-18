"""sheets/havirov.json: the Havířov city page (Moravskoslezský kraj), the Havířov town lines of the Havířov / Karviná / Orlová sheet on the
timetable of 15 Dec 2026. Cards drawn by adapters/havirov.py (slug "%havirov"); the in-game change list and the line list are written here.
python3 kraj/havirov_spec.py && python3 kraj/build.py havirov && python3 kraj/hko_check.py havirov"""
import html, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build as b
from adapters import havirov as A
m = A.m
E = lambda s: html.escape(str(s), quote=True)
CARDS = ['l401', 'l402', 'l403', 'l404', 'l405', 'l406', 'l409', 'l410', 'l411', 'l412', 'l413', 'l415', 'l416', 'l417', 'l418', 'l419', 'l420', 'l421', 'l434']
chg = ''
for c in CARDS:
    x = m.change(c)
    if x: chg += f'<li id="chg-{c}"><a href="#{c}">{c[1:]}</a>{x}</li>'
same = [c[1:] for c in CARDS if not m.change(c)]
sections = [
    dict(id='chg', nav='In the game', place='top', html=(
        '<h2 id="chg">In the game: changes for the timetable of 15 Dec 2026</h2>'
        '<p class="sub">Against the Havířov / Karviná / Orlová sheet of 20 Oct 2026. The afternoon timetable of every Havířov line is the same as then; '
        'what changes is that the buses that change number at a terminus run as one Simutrans line. Unchanged: ' + ', '.join(same) + '.</p>'
        f'<ul class="sub" style="padding-left:20px">{chg}</ul>')),
    dict(id='checks', nav='To check', place='top', html=(
        '<h2 id="checks">To check</h2><ul class="sub" style="padding-left:20px">'
        '<li><b>Havířov, Bludovice, pošta</b> (between Podlesí, Okrajová u garáží and Bludovice, škola Frýdecká) has one afternoon bus, 410 at 14:12 from '
        'Šumbark, točna Lidická (there 14:48), and two school trips at 7:00 and 7:25 the other way; no Simutrans line goes there. The other way: its own line '
        'every 480 (Lidická 14:12, Dolní Datyně 7:00), 1 bus more.</li>'
        '<li><b>412 + 404 / 404 + 412</b>: which 404 bus at Šumbark, točna Lidická goes back as 412 is not in the timetable (the :07 / :37 arrivals wait '
        'until :35 / :05); the buses seen on 20 Oct did it, at varying minutes.</li></ul>')),
    dict(id='lines', nav='Lines', html=(
        '<h2 id="lines">Every Havířov line</h2><ul class="sub" style="padding-left:20px">'
        '<li><b>401, 405, 406</b>: one line, card <a href="#l401">401</a>. <b>402, 404, 412</b>: cards <a href="#l402">402</a> and <a href="#l412">412</a>.</li>'
        '<li><b>407, 408</b>: night lines (about 23:00–4:30), not in the afternoon model.</li>'
        '<li><b>414</b>: one afternoon trip (Dolní Datyně – Podlesí) over the stops of 410.</li>'
        '<li>Every other line has its own card. The Havířov regional lines (365–369, 440–465, 533, 583) are on the Karvinsko · Orlovsko · Havířovsko page '
        'and, for 440, 441, 442, on Ostrava: buses.</li></ul>')),
]
spec = dict(slug='havirov', page_title='Havířov', output='Havířov.html', title='Havířov',
            eyebrow='Moravskoslezský kraj · city sheet · timetable of Tuesday 15 Dec 2026',
            lede=('The town buses of Havířov (Transdev Slezsko, provozovna Havířov) in the afternoon peak. Timetable of Tuesday 15 Dec 2026; buses as seen '
                  'on the ODIS live map on Tuesday 20 Oct 2026 (no later poll). Each card lists its stops in the order to build them.'),
            stats=[], how=['<b>Typing the values.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at; Leave up to stays '
                           'automatic. Offsets count from 01:00 and every terminus is a loop, so each value is the real departure minus 61 (mod the interval); '
                           'the real time is shown under it. Every 0 = no timetable at that entry (the bus leaves on arrival).',
                           '<b>Buses:</b> each card keeps the buses of the sheet of 20 Oct. Where lines were joined, the card says which buses go on and which are parked.'],
            groups=[dict(id='town', label='Town buses', title='Town buses', mode='town', cards=[['%havirov', c] for c in CARDS])],
            sections=sections)
json.dump(spec, open(os.path.join(HERE, 'sheets', 'havirov.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('sheets/havirov.json', len(CARDS), 'cards; changed:', [c for c in CARDS if m.change(c)])

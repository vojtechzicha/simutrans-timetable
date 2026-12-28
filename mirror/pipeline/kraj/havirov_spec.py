"""sheets/havirov.json: the Havířov city page (Moravskoslezský kraj), the Havířov town lines on the timetable of 15 Dec 2026, designed on 22 Dec 2026
(pipeline/havirov-karvina-orlova/havirov). Cards: adapters/havirov.py. No line is built in the game, so there is no change list.
python3 kraj/havirov_spec.py && python3 kraj/build.py havirov && python3 kraj/hko_check.py havirov"""
import html, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import hko_check as k
import hko_buses as hb
E = lambda s: html.escape(str(s), quote=True)
CF = json.load(open(os.path.join(k.PIPE, k.FOLD['havirov'], 'config.json'), encoding='utf-8'))
CARDS = ['l' + L for L in sorted(CF['lines'])]
HOW = ['<b>Typing the values.</b> Scheduling tab of the terminal entry, calendar on: Departure every, Offset, Also at; Leave up to stays automatic. Offsets count from 01:00 and '
       'every terminus is a loop, so each value is the real departure minus 61 (mod the interval); the real time is shown under it. Every 0 = no timetable at that entry (the bus leaves on arrival).',
       '<b>Podlesí</b> has two stops two minutes apart, autobusové nádraží and Těšínská. Most lines start at autobusové nádraží, some at Těšínská: build each entry at the stop the card names.']
def lists(page):
    """the To check items both pages share: real buses far from a typed departure, typed departures with no real bus of their own, two buses at one minute, thinner stops"""
    f, g, tw = k.far(page), k.ghosts(page), k.twins(page); h = ''
    if f:
        it = ''
        for L in sorted(f):
            by = {}
            for _, a, t in sorted(f[L]): by.setdefault(a, []).append(t)
            it += f'<li><b>{L}</b>: ' + '; '.join(f'{E(a)} {", ".join(v)}' for a, v in by.items()) + '</li>'
        h += f'<li><b>Real buses more than 10 minutes from a typed departure</b>, or whose typed bus runs to another end (the real end is in brackets), 12:00–20:00:<details><summary>{len(f)} lines, {sum(map(len, f.values()))} buses</summary><ul>{it}</ul></details></li>'
    if g:
        it = ''.join(f'<li><b>{E(n)}</b>: ' + '; '.join(f'{E(a)} {", ".join(v)}' for a, v, _ in r) + '</li>' for n, r in g.items())
        al = sum(1 for L, x in k.S.items() if k.PAGE[L] == page for s in x['sim'] for q in s['legs'] if not q['untimed'] for t in range(720, 1200) if t % s['every'] in q['real'])
        h += (f'<li><b>Typed departures with no real bus of their own within 10 minutes</b> (12:00–20:00): the interval runs on after the real line thins out, or the real bus of that minute is typed on another line.'
              f'<details><summary>{sum(len(v) for r in g.values() for _, v, _ in r)} of {al} departures</summary><ul>{it}</ul></details></li>')
    if tw: h += '<li><b>Two buses within three minutes</b>, an interval line and a line of its own: ' + '; '.join(f'{E(a)} with {E(b_)} at {E(s)} {", ".join(v)}' for a, b_, s, v in tw) + '.</li>'
    th = k.thin_stops(page)
    if th: h += f'<li><b>Stops with fewer buses than in reality</b> (12:00–20:00, both directions together):<details><summary>{len(th)} stops</summary><ul>' + ''.join(f'<li>{E(q)}: {b_} instead of {a}</li>' for q, a, b_ in th) + '</ul></details></li>'
    return h
if __name__ == '__main__':
    UN = hb.units('havirov', sorted(CF['lines']))
    checks = ('<li><b>410 pošta</b>: the way back is the school bus of 7:00 (15:00 in the game), typed six minutes later so that one bus is enough. The other way: Offset 359, exact, and 2 buses.</li>'
              '<li><b>Short buses</b> that a full one stands for: 403 at 14:10 from Petřvald, Na kopci to Podlesí, 413 at 13:52 from Školní to Pacalůvka and at 14:21 from Pacalůvka to Podlesí.</li>' + lists('havirov'))
    sections = [
        dict(id='checks', nav='To check', place='top', html=f'<h2 id="checks">To check</h2><ul class="sub" style="padding-left:20px">{checks}</ul>'),
        dict(id='partners', nav='Buses that change line', html=(
            '<h2 id="partners">Buses that change line</h2><ul class="sub" style="padding-left:20px">'
            '<li><b>401 and 406</b> are one line (card <a href="#l401">401+406</a>): the real buses change number at Pašůvka and Prostřední Suchá, and the ring needs one bus less.</li>'
            '<li>The other lines have their own buses. In reality some 401 and 405 change at Šumbark, točna 2. etapa, and some 402, 404 and 412 at Šumbark, točna Lidická, with everyone off.</li></ul>')),
        dict(id='lines', nav='Lines', html=(
            '<h2 id="lines">Every Havířov line</h2><ul class="sub" style="padding-left:20px">'
            '<li><b>On this page:</b> ' + ', '.join('401 and 406 (one card)' if c == 'l401' else c[1:] for c in CARDS) + '. Every stop served between 13:00 and 19:00 is on one of them.</li>'
            + ''.join(f'<li><b>{L}:</b> {E(w)}</li>' for L, w in CF['unmodelled'].items())
            + '<li>The regional lines of Havířov (365–369, 440–465, 533, 583) are on Karvinsko · Orlovsko · Havířovsko, 383, 730, 732 and 735 on Frýdecko · Těšínsko.</li></ul>')),
        dict(id='stations', nav='Stations and stops', html=json.load(open(os.path.join(os.path.dirname(HERE), 'registers', 'MSK', 'stations.json'), encoding='utf-8'))['havirov'])] + hb.sections(UN)
    spec = dict(slug='havirov', page_title='Havířov', output='Havířov.html', title='Havířov', eyebrow='Moravskoslezský kraj · city sheet · timetable of Tuesday 15 Dec 2026',
                lede='The town buses of Havířov (Transdev Slezsko). Timetable of Tuesday 15 Dec 2026, vehicles as seen on ' + hb.seen_days() + '. Each card lists its stops in the order to build them.',
                stats=[[str(len(UN)), 'buses']], how=HOW + [hb.intro(UN)], groups=[dict(id='town', label='Town buses', title='Town buses', mode='town', cards=[['%havirov', c] for c in CARDS])], sections=sections)
    json.dump(spec, open(os.path.join(HERE, 'sheets', 'havirov.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('sheets/havirov.json', len(CARDS), 'cards')

"""Cards of the Havířov city page (sheets/havirov.json, spec slug "%havirov"): the Havířov town lines 401-434 of the Havířov / Karviná /
Orlová sheet, on the timetable of 15 Dec 2026, drawn by adapters/hko_mhd.py. This module holds what is Havířov's own: the lines whose buses
change number (401 + 405 + 406; 402, 404, 412 at Šumbark, točna Lidická) and their in-game change lists."""
import html
from adapters import hko_mhd as m
E = lambda s: html.escape(str(s), quote=True)
m.STUB.update({
    'l404': ('404', 'Podlesí, autobusové nádraží – Šumbark, točna Lidická',
             'Every 404 bus in the afternoon runs on at Šumbark, točna Lidická as 402 or 412, or comes from them: 404 is on the cards of '
             '<a href="#l402">402</a> (402 + 404) and <a href="#l412">412</a> (412 + 404, 404 + 412).'),
    'l405': ('405', 'Podlesí, lesopark – Šumbark, točna 2. etapa',
             '405 is the Podlesí, lesopark round of the 401 + 405 + 406 circulation: its buses come from 401 at Šumbark, točna 2. etapa and go on as 401. '
             'On the card of <a href="#l401">401</a>.'),
    'l406': ('406', 'Podlesí, autobusové nádraží – Prostřední Suchá – Horní Suchá, Pašůvka',
             '406 is the Podlesí half of the 401 + 405 + 406 circulation: its buses go on as 401 at Pašůvka and come from 401 at Prostřední Suchá, '
             'železniční stanice. On the card of <a href="#l401">401</a>.'),
})
U = lambda *x: '<ul>' + ''.join(f'<li>{y}</li>' for y in x) + '</ul>'
m.HAND.update({
    'l401': U('Game lines 401, 401B, 405 and 406 become one line, <b>401 + 405 + 406</b>, every 60 with the 12 timed entries of the card. Build it in game '
              'line 406: its stops Podlesí → Pašůvka stay as the first leg; then the stops as the card lists them (Pašůvka → Šumbark, the 401 shuttle to '
              'Prostřední Suchá and back, 401 to Prostřední Suchá, 406 to Podlesí, again 406 to Pašůvka and 401 to Šumbark, the 405 round to Podlesí, '
              'lesopark and back, 401 to Prostřední Suchá, 406 to Podlesí). Old 406: Podlesí → Pašůvka Every 30 Offset 11; Pašůvka → Podlesí Every 30 Offset 25.',
              'Delete game lines 401 (Šumbark → Prostřední Suchá Every 60 Offset 13, Also at 58; Pašůvka → Šumbark Every 60 Offset 10, Also at 40), '
              '401B (Every 60 Offset 28 / 57) and 405 (Every 60 Offset 21 / 43).',
              'Buses: the 9 of 401, 401B, 405 and 406 go on the new line; 7 are needed, 2 are parked (listed on the card).'),
    'l405': U('Delete game line 405 (Podlesí, lesopark → Šumbark Every 60 Offset 21; Šumbark → Podlesí, lesopark Every 60 Offset 43); its buses go to '
              '401 + 405 + 406 (card 401).'),
    'l406': U('Game line 406 becomes 401 + 405 + 406 (card 401).'),
    'l402': U('Game line 402 becomes <b>402 + 404</b>: put the 404 stops Podlesí → Šumbark, točna Lidická before Šumbark, točna Lidická → Albrechtice, '
              'and the 404 stops Šumbark, točna Lidická → Podlesí after Albrechtice → Šumbark, točna Lidická (the card lists them in order).',
              'Podlesí → Šumbark, točna Lidická: <b>Every 30, Offset 26</b> (new entry).',
              'Šumbark, točna Lidická → Albrechtice: Every 30, Offset 22 → <b>Every 0</b> (the bus runs straight on).',
              'Albrechtice → Šumbark, točna Lidická: Every 30, Offset 6 (as before). Šumbark, točna Lidická → Podlesí: <b>Every 0</b> (new entry).',
              '402B (Stonava) as before.',
              'Buses: 402\'s 3 and two of 404\'s (5 needed).'),
    'l404': U('Game line 404 becomes <b>404 + 412</b> (card 412): Podlesí → Šumbark, točna Lidická on 404\'s road: Every 15, Offset 11 → <b>Every 30, '
              'Offset 11</b>; the way back takes 412\'s road (replace 404\'s stops Šumbark, točna Lidická → Podlesí by 412\'s): Every 15, Offset 14 → '
              '<b>Every 30, Offset 4</b>.', 'Two of its buses go to 402 + 404 (card 402), two stay.'),
    'l412': U('Game line 412 becomes <b>412 + 404</b>: Podlesí → Šumbark, točna Lidická as before (Every 30, Offset 0); the way back takes 404\'s road '
              '(replace 412\'s stops Šumbark, točna Lidická → Podlesí by 404\'s): Every 30, Offset 4 → <b>Every 0</b> (the bus leaves at once).',
              '<b>404 + 412</b> is game line 404 (see card 404).',
              'Buses: 412 + 404 takes two of 412\'s, 404 + 412 the third and two of 404\'s.'),
})
def card(cid, opt, spec, group): return m.card(cid, opt, spec, group)

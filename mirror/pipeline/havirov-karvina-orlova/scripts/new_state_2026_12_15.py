"""config.json -> states/2026-12-15.json: the Havířov / Karviná / Orlová town lines on the timetable valid on Tue 15 Dec 2026 (CIS JŘ JDF
export of 11 Dec 2026, cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip). Vehicles stay those of the live poll of Tue 20 Oct 2026 (no newer
poll). Run:  python3 new_state_2026_12_15.py  then  HKO_STATE=2026-12-15 python3 -X utf8 run.py   (from scripts/; without HKO_STATE the
20 Oct sheet is rebuilt exactly as before).

What changed in the timetable (trips of 20 Oct and of 15 Dec compared, every licence):
- Havířov (876401-876421, 876434): the same afternoon trips. 411's 8:07 from Adámek is now 8:13 (morning). 420: the diversion version
  of 13-21 Dec is short, so the regular version is read (regular_not_diversion); its afternoon trips are the same on both, only the morning
  trips to Horní Bludovice, Záguří differ.
- Karviná (877511-877520): a new timetable from 13 Dec. 511 :00/:20 (was :10/:30), 516 :40 (was :50), 519 :12 (was :07), 517 hourly
  Fryštát :08 / Darkov :29 (was :15/:36), 512 :10/:50 as before but no 17:10 (17:25 instead), 518 :30 as before. 514 no longer runs Ráj ->
  Staré Město in the afternoon: it is Fryštát :10 -> Ráj, státní hranice, back :30, and separately Fryštát :10 -> Staré Město (12 min);
  from Staré Město the bus goes round as 520 (:30 in odd hours, via Ráj, Na kopci, Mizerov, Hranice) or straight back as 513 (:30 in
  even hours). 515: one trip to Důl Darkov a day (5:11), back 14:10; the Staré Město, Nové pole trips run both ways every 480 (5:05,
  13:05, 21:05 from Nové Město, obchodní dům; 6:15, 14:15, 22:15 back).
- Orlová (878501-878505): the trunk leaves Lazy at :00 instead of :06 (16:03 and 18:03 in the afternoon); the Lutyně and Dětmarovice
  minutes are as before. 503's 14:00 via Důl Lazy is unchanged. 502 runs Lutyně, pošta <-> Lazy 13:00-14:54 (the Lutyně - Město daytime
  pattern is unchanged). 505's afternoon is unchanged.

What the rules of 11 Dec 2026 change in the model ("Through vehicles are modelled, always"):
- 401 + 405 + 406 are one circulation of buses (live poll 20 Oct: 406 -> 401 at Pašůvka 15 times by 13 buses, 401 -> 406 at Prostřední
  Suchá 12 times by 11 buses, 405 -> 401 and 401 -> 405 at Šumbark 6 and 4 times; the timetable gives 2-4 min at each change, the same
  on 15 Dec): Podlesí -406-> Pašůvka -401-> Šumbark, then either the 401 shuttle to Prostřední Suchá and back or the 405 round to Podlesí,
  lesopark, then -401-> Prostřední Suchá -406-> Podlesí. One Simutrans line every 60 (7 buses; 9 as the three lines apart).
- 402, 404 and 412 change number at Šumbark, točna Lidická (timetable: 402 arrivals go on as 404 at 0 min, 404 arrivals as 402 at 1 min,
  412 arrivals as 404 at 0 min; live: 404 -> 402 8 times by 6 buses, 402 -> 404 6, 412 -> 404 6, 404 -> 412 6). Three Simutrans lines:
  402 + 404 (Podlesí - Lidická - Albrechtice), 412 + 404 (Podlesí -412-> Lidická -404-> Podlesí) and 404 + 412 (the other way round,
  the bus waits at Lidická). 10 buses, as apart.
- Karviná 514: a Ráj, státní hranice line (every 60, 1 bus) and the Staré Město line, which alternates hours as the real one does (odd
  hours round the 520 loop, even hours straight back as 513), every 120 legs, 2 buses.
"""
import json, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
c = json.load(open(os.path.join(B, 'config.json'), encoding='utf-8'))
c['timetable_day'] = '2026-12-15'
c['jdf'].update(zip='../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip', export_label='CIS JŘ bus JDF export of 11 Dec 2026 (timetable of Tue 15 Dec 2026)')
c['regular_not_diversion'] = {'876420': 'the 420 diversion version runs 13-21 Dec only (short): the regular route; its afternoon trips are the same on both versions'}
c['output_html'] = 'pipeline/havirov-karvina-orlova/states/Havirov-Karvina-Orlova Bus Vypravenost 2026-12-15.html'
c['pak_request'] = 'states/pak_request_2026-12-15.md'
c['network_state_day'] = '2026-12-15'; c['network_state_label'] = '15 Dec 2026'
c['network_state'] = [x for x in c['network_state'] if not x[1].startswith('Line 420')] + [
    ['in', 'Line 420 on its regular route', 'A diversion timetable for 420 runs 13-21 Dec 2026 only; the regular one is modelled. Their afternoon trips are the same.']]
OV = c['line_overrides']
SU, PS, PA, PO, LE = 'Šumbark, točna 2. etapa', 'Prostřední Suchá, železniční stanice', 'Horní Suchá, Pašůvka', 'Podlesí, autobusové nádraží', 'Podlesí, lesopark'
LI, AL_ = 'Šumbark, točna Lidická', 'Albrechtice, železniční stanice'

# ---------------------------------------------------------------- Havířov: 401 + 405 + 406, one circulation
OV['401'] = {'mode': 'replace', 'lines': [{
    'name': '401 + 405 + 406', 'every': 60, 'window': [840, 1140], 'fitwin': [780, 1140],
    'why': ('The buses of 401, 405 and 406 are one circulation: a bus comes from Podlesí to Pašůvka as 406 and leaves as 401 to Šumbark; '
            'there it runs either the 401 shuttle to Prostřední Suchá and back, or the 405 round to Podlesí, lesopark and back, and then goes '
            'as 401 to Prostřední Suchá and on as 406 to Podlesí. The two Podlesí departures an hour (:12, :42) are the two halves of the round. '
            'One Simutrans line every 60, 7 buses (the three lines apart needed 9).'),
    'legs': [
        {'fr': PO, 'to': PA, 'lines': ['406'], 'at': [12], 'src': '406 Podlesí :12 (13:12 … 17:12)'},
        {'fr': PA, 'to': SU, 'lines': ['401'], 'at': [41], 'src': '401 Pašůvka :41 (13:41 … 16:41)'},
        {'fr': SU, 'to': PS, 'lines': ['401'], 'at': [14], 'src': '401 Šumbark :14, the shuttle (13:14 … 17:14)'},
        {'fr': PS, 'to': SU, 'lines': ['401'], 'at': [58], 'src': '401 Prostřední Suchá :58 (13:58 … 16:58)'},
        {'fr': SU, 'to': PS, 'lines': ['401'], 'at': [29], 'src': '401 Šumbark :29 (13:29 … 17:29), on at :58 as 406'},
        {'fr': PS, 'to': PO, 'lines': ['406'], 'at': [58], 'src': '406 Prostřední Suchá :58 (12:58 … 17:58)'},
        {'fr': PO, 'to': PA, 'lines': ['406'], 'at': [42], 'src': '406 Podlesí :42 (12:42 … 17:42)'},
        {'fr': PA, 'to': SU, 'lines': ['401'], 'at': [11], 'src': '401 Pašůvka :11 (13:11 … 18:10)'},
        {'fr': SU, 'to': LE, 'lines': ['405'], 'at': [44], 'src': '405 Šumbark :44 (12:44 … 17:44)'},
        {'fr': LE, 'to': SU, 'lines': ['405'], 'at': [22], 'src': '405 Podlesí, lesopark :22 (12:22 … 18:24; 14:18 and 17:24 are off by 4 and 2)'},
        {'fr': SU, 'to': PS, 'lines': ['401'], 'at': [59], 'src': '401 Šumbark :59 (12:59 … 16:59), on at :28 as 406'},
        {'fr': PS, 'to': PO, 'lines': ['406'], 'at': [28], 'src': '406 Prostřední Suchá :28 (12:28 … 18:28)'},
    ]}]}
OV['405'] = {'mode': 'carried', 'by': '401', 'why': '405 is the Podlesí, lesopark round of the 401 + 405 + 406 circulation (see 401): its buses come from 401 at Šumbark, točna 2. etapa and go on as 401.'}
OV['406'] = {'mode': 'carried', 'by': '401', 'why': '406 is the Podlesí half of the 401 + 405 + 406 circulation (see 401): its buses go on as 401 at Pašůvka and come from 401 at Prostřední Suchá, železniční stanice.'}

# ---------------------------------------------------------------- Havířov: 402, 404, 412 at Šumbark, točna Lidická
b402 = OV['402']['lines'][0]                      # 402B Stonava, every 480, as before
OV['402'] = {'mode': 'replace', 'lines': [{
    'name': '402 + 404', 'every': 30, 'window': [840, 1140], 'fitwin': [780, 1140],
    'why': ('Every 402 bus runs on as 404 at Šumbark, točna Lidická and back: 404 from Podlesí arrives at :22 / :52 and leaves as 402 to Albrechtice '
            'at :23 / :53; 402 from Albrechtice arrives at :15 / :45 and leaves at once as 404 to Podlesí. One Simutrans line, timed at Podlesí and '
            'Albrechtice; Lidická gets no time (the bus runs straight on; in reality it waits 0-1 min).'),
    'legs': [
        {'fr': PO, 'to': LI, 'lines': ['404'], 'at': [27], 'src': '404 Podlesí :27 / :57'},
        {'fr': LI, 'to': AL_, 'lines': ['402'], 'untimed': True, 'rt_from': ['402', LI, AL_], 'note': 'through: the 404 bus leaves as 402 at :23 / :53, 1 min after it arrives'},
        {'fr': AL_, 'to': LI, 'lines': ['402'], 'at': [7], 'src': '402 Albrechtice :07 / :37'},
        {'fr': LI, 'to': PO, 'lines': ['404'], 'untimed': True, 'rt_from': ['404', LI, PO], 'note': 'through: the 402 bus leaves as 404 at :15 / :45, the minute it arrives'},
    ]}, b402]}
OV['412'] = {'mode': 'replace', 'lines': [
    {'name': '412 + 404', 'every': 30, 'window': [840, 1140], 'fitwin': [780, 1140],
     'why': '412 from Podlesí reaches Šumbark, točna Lidická at :00 / :30 and the bus leaves at once as 404 back to Podlesí (the direct road). Timed at Podlesí only.',
     'legs': [
         {'fr': PO, 'to': LI, 'lines': ['412'], 'at': [1], 'src': '412 Podlesí :01 / :31'},
         {'fr': LI, 'to': PO, 'lines': ['404'], 'untimed': True, 'rt_from': ['404', LI, PO], 'note': 'through: the 412 bus leaves as 404 at :00 / :30, the minute it arrives'}]},
    {'name': '404 + 412', 'every': 30, 'window': [840, 1140], 'fitwin': [780, 1140],
     'why': ('The other 404 trips from Podlesí (:12 / :42) reach Lidická at :37 / :07; the bus waits there and goes back as 412 at :05 / :35 '
             '(the long road). Timed at both ends.'),
     'legs': [
         {'fr': PO, 'to': LI, 'lines': ['404'], 'at': [12], 'src': '404 Podlesí :12 / :42'},
         {'fr': LI, 'to': PO, 'lines': ['412'], 'at': [5], 'src': '412 Lidická :05 / :35'}]}]}
OV['404'] = {'mode': 'carried', 'by': '402', 'why': 'Every 404 trip in the afternoon is part of a 402 or 412 bus round (see 402 and 412): 402 + 404 (Albrechtice), 412 + 404 and 404 + 412.'}

# ---------------------------------------------------------------- Karviná
FR, RA, SM, NP, RN, DD = 'Fryštát, autobusové nádraží', 'Ráj, státní hranice', 'Staré Město, konečná', 'Staré Město, Nové pole', 'Ráj, nemocnice', 'Důl Darkov'
OV['514'] = {'mode': 'replace', 'lines': [
    {'name': '514', 'every': 120, 'window': [900, 1140], 'fitwin': [480, 1200],
     'why': ('514 Fryštát -> Staré Město (:10, 12 min) and the way back, which alternates by the hour as the real buses do: in odd hours round the '
             '520 loop (Staré Město :30 -> Fryštát -> Ráj, Na kopci -> Mizerov -> Hranice -> Fryštát, 60 min), in even hours straight back as 513 '
             '(:30, 10 min). One circuit, every 120 per entry, 2 buses.'),
     'legs': [
         {'fr': FR, 'to': SM, 'lines': ['514'], 'at': [70], 'src': '514 Fryštát -> Staré Město 15:10, 17:10, 19:10 (odd hours)'},
         {'fr': SM, 'to': FR, 'lines': ['520'], 'at': [90], 'src': '520 Staré Město 15:30, 17:30, 19:30 (9:30, 10:30, 11:30 in the morning)'},
         {'fr': FR, 'to': SM, 'lines': ['514'], 'at': [10], 'src': '514 Fryštát -> Staré Město 14:10?, 16:10, 18:10 (even hours)'},
         {'fr': SM, 'to': FR, 'lines': ['513'], 'at': [30], 'src': '513 Staré Město 16:30, 18:30'}]},
    {'name': '514 Ráj', 'every': 60, 'window': [900, 1140], 'fitwin': [480, 1260],
     'why': '514 Fryštát -> Ráj, státní hranice and back, exactly hourly all day (Fryštát :10, Ráj :30), 1 bus.',
     'legs': [
         {'fr': FR, 'to': RA, 'lines': ['514'], 'at': [10], 'src': '514 Fryštát :10 (8:10 … 20:10)'},
         {'fr': RA, 'to': FR, 'lines': ['514'], 'at': [30], 'src': '514 Ráj :30 (8:30 … 20:30)'}]}]}
OV['520'] = {'mode': 'carried', 'by': '514', 'why': ("520's afternoon loop from Staré Město (:30 in odd hours) is the way back of the 514 buses (Simutrans line 514). Its other trips "
             '(14:45 and 18:12 from Staré Město, 16:42 from Fryštát, the Nové pole trips) run over the same stops and are off the pattern.')}
OV['513'] = {'mode': 'carried', 'by': '514', 'why': ("513's Staré Město -> Fryštát trips (16:30, 18:30) are the even-hour way back of the 514 buses (Simutrans line 514). Its "
             'Fryštát <-> Ráj, Na kopci trips (13:48, 14:58; 14:10, 15:30) run over the stops of 514 and the Karviná loops: listed, no line of their own.')}
OV['515'] = {'mode': 'replace', 'lines': [
    {'name': '515', 'every': 480, 'window': [700, 900], 'fitwin': [300, 1380],
     'why': ('A mine shift line, the only service to Důl Darkov and Doly, zastávka ČSA. One trip there a day (Fryštát 5:11) and one back in the '
             'afternoon (Důl Darkov 14:10); every 480 at both: Fryštát 5:11 (also 13:11 and 21:11, no real trip), Důl Darkov 14:10 (also 6:10, real '
             '6:05 to Staré Město, Nové pole; and 22:10).'),
     'legs': [
         {'fr': FR, 'to': DD, 'at': [311], 'src': '515 5:11 (the only trip to Důl Darkov)'},
         {'fr': DD, 'to': FR, 'at': [370], 'src': '515 14:10 (6:05 goes to Staré Město, Nové pole)'}]},
    {'name': '515B', 'every': 480, 'window': [700, 960], 'fitwin': [300, 1380],
     'why': ('The shift trips between Staré Město, Nové pole and Ráj, nemocnice, exactly every 480 both ways: from Nové Město, obchodní dům 5:05, '
             '13:05, 21:05 (Ráj, nemocnice :09) to Staré Město, Nové pole, and back 6:15, 14:15, 22:15. The only service to Staré Město, u mostu and '
             'Hranice, Jäkl. 1 bus. The 14:45 extra is off the pattern.'),
     'legs': [
         {'fr': NP, 'to': RN, 'at': [375], 'src': '515 6:15, 14:15, 22:15 (and 14:45)'},
         {'fr': RN, 'to': NP, 'core': True, 'at': [309], 'stops_from': [['515', '13:05']], 'stops_cut': [RN, NP],
          'src': '515 from Nové Město, obchodní dům 5:05, 13:05, 21:05, at Ráj, nemocnice :09'}]}]}
OV['516'] = {'mode': 'replace', 'lines': [{'name': '516', 'every': 60, 'window': [900, 1080], 'fitwin': [300, 1380],
    'why': 'Circular from Fryštát, hourly at :40 from 7:40 to 15:40 (12:40 and 13:40 take 35 min); after that 17:10 and 18:10.',
    'legs': [{'fr': FR, 'to': FR, 'src': '516 7:40 … 15:40 every hour, then 17:10, 18:10'}]}]}
OV['517'] = {'mode': 'replace', 'lines': [{'name': '517', 'every': 60, 'window': [900, 1080], 'fitwin': [300, 1380],
    'why': 'One bus to Darkov, lázně and back, exactly hourly 8:08-16:08 (Fryštát :08) and 8:29-16:29 (Darkov :29); 17:15, 18:25 and 17:36, 19:11 are off the pattern.',
    'legs': [{'fr': FR, 'to': 'Darkov, lázně', 'src': '517 Fryštát :08 (8:08 … 16:08)'}, {'fr': 'Darkov, lázně', 'to': FR, 'src': '517 Darkov :29 (8:29 … 16:29)'}]}]}
OV['512'] = {'mode': 'replace', 'lines': [{'name': '512', 'every': 60, 'window': [900, 1080], 'fitwin': [300, 1380],
    'why': ('Circular from Fryštát at :10 and :50 all day (7:50-13:10); in the afternoon 13:30, 13:50, 14:50, 15:50, 16:10, 16:50, 17:25. The '
            'typed :10 / :50 have no real bus at 15:10 and 17:10 (17:25 is 15 min later): approximate, as on 20 Oct the slots were exact.'),
    'legs': [{'fr': FR, 'to': FR, 'at': [10, 50], 'src': '512 :10 / :50'}]}]}

# ---------------------------------------------------------------- Orlová: the trunk at :00 instead of :06
LZ, DS, LU, KO = 'Lazy, u Kornase', 'Dětmarovice, železniční stanice', 'Lutyně, autobusové nádraží', 'Dětmarovice, Koukolná'
l501, l501b = OV['501']['lines']
l501['legs'][0].update(at=[660, 780, 900], deps=['11:00', '15:00'], stops_from=[['501', '11:00']],
                       src='501 11:00 (to Elektrárna, passes Dětmarovice, železniční stanice 11:37); 504 15:00; the 13:00 slot is the real 12:58, which turns at Lutyně')
l501['legs'][1].update(src='501 12:15 from Elektrárna (Dětmarovice, železniční stanice 12:18); 501 16:18 (on at 16:30 from Lutyně); the 14:18 slot is the real 504 14:30 from Lutyně (from Dětmarovice in the game)')
l501['why'] = l501['why'].replace('Lazy :06', 'Lazy :00').replace('(Lazy :06, Dětmarovice :18', '(Lazy :00, Dětmarovice :18')
l501b['legs'][0].update(at=[540], deps=['09:00', '17:00'], rt=48, stops_from=[['501', '17:00'], ['501', '17:28']],
                        src='504 9:00 (to Elektrárna), 501 17:00 (to Lutyně, on at 17:28 to Koukolná)')
l501b['why'] = l501b['why'].replace('9:06', '9:00').replace('17:06', '17:00')
l504 = OV['504']['lines'][0]
l504['legs'][0].update(at=[0], stops_from=[['504', '16:03']], src='504 through Lutyně: 8:00 (on to Dětmarovice in reality), 12:00, 16:03')
l504['legs'][2].update(at=[120], stops_from=[['503', '14:00']], src='503 14:00 via Důl Lazy (exact); 504 10:00 and 18:03 take this slot via Poruba, škola in reality')
l504['legs'][1].update(src='504 through Lutyně to Lazy at :35 in odd hours (9:18 from Dětmarovice passes Lutyně 9:30, 13:35, 17:35)')
l504['legs'][3].update(src='504 through Lutyně to Lazy at :35 in odd hours (11:30, 15:35, 19:20 from Dětmarovice passes Lutyně 19:30)')
l504['why'] = ('The other half of the hourly Orlová trunk. In even hours the bus leaves Lazy at :00 and turns at Lutyně, back at :35 in odd hours. '
               "503's 14:00 trip is that even-hour departure by the other path, via Lazy, Důl Lazy, Veverka, Poliklinika and škola, so 504 is one circuit "
               'every 240 that alternates the two paths: via Poruba, škola at 8:00, 12:00, 16:00 (real 16:03), via Důl Lazy at 10:00, 14:00, 18:00. '
               "504's own Dětmarovice trips (8:00 and 18:03 to the railway station, 9:00 to Elektrárna) are the odd ones out: Dětmarovice is 501's and 501B's.")
OV['502']['lines'][0]['why'] = ('Lutyně ⇄ Město, náměstí, hourly 8:01-12:18 (Lutyně :01, Město :18); no Lutyně - Město trips after 12:18, so it is modelled at its daytime '
                                'pattern. Its Lutyně, pošta ⇄ Lazy trips 13:00-14:54 run on the trunk (504) and are off the pattern.')
json.dump(c, open(os.path.join(B, 'states', '2026-12-15.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('states/2026-12-15.json written')

"""states/2026-09-29.json -> states/2026-12-15.json: the Brno bus lines on Tue 15 Dec 2026, for the per-kraj page "Brno: buses"
(kraj/sheets/brno-bus.json). Written 18 Dec 2026, redone the same evening after the independent review.
   python3 new_state_2026_12_15.py; python3 01c_feed_gtfs.py --state 2026-12-15; python3 run.py --state 2026-12-15;
   python3 check_feed_2026_12_18.py --state 2026-12-15        (all from scripts/)

Timetable: the IDS JMK data of 18 Dec 2026, its term-time workday copy (01c_feed_gtfs.py; the trams and trolleybuses page takes the same
group as 15 Dec). It equals DPMB's CIS JŘ version of 10 Dec (the export of 11 Dec has none for 15 Dec) on every line but 41, 62 and 63,
and holds BDS-BUS 48 / 74's version of 13 Dec. 62 has left the network (no route, trip or stop Červený kopec). 41 runs 1-4 min earlier:
Ivanovice :12 / :42, Královo Pole :04 (Lelekovice), :34 (Vranov), so a bus from Ivanovice no longer goes on to Vranov or Lelekovice; it
is redesigned. 63 runs a minute earlier at Pod Hády.

Turns: the game needs 2 min where a bus turns. A 0-1 min turn is kept only where the bus goes round a loop past the stop, or where
IDS JMK's vehicle blocks of 28 Sep show the real bus doing it on trips that are the same on 15 Dec (short_turn_ok, read below).
Joins (bus-sheets.md, 18 Dec 2026): through buses (vehicle blocks of 28 Sep, the trips the same on 15 Dec) are one Simutrans line, the
stop where the number changes untimed where the bus runs straight on: 42 + 70 at Královo Pole, nádraží; 58 + 78 at Novolíšeňská; 57 + 66
at Halasovo náměstí and Poliklinika Lesná; 73 + 611 at Sokolnice (one-way: the bus goes back empty). 73 + 610 waits 9 min at Sokolnice:
timed there like a terminus (confirming review, 18 Dec). Switching buses are one line only where it needs fewer buses than apart, counted at the 2-min turn:
55 + 58 at Židenice, nádraží (fewer); 52 + 54, 46 + 57 / 66 and 78 + 58 do not save one and stay apart, the turn named on the cards.
New lines: 63, the bus trips of 33 (licence 738033, Hlavní nádraží -> Slatina, sídliště, one way), 211 (Bílovice nad Svitavou), 48M.
302 and 303 are designed on Brno-venkov with all their operators' trips (coordinator, 18 Dec); this page has pointer cards for them.
Lines whose busiest two hours are well before 15:00 (47, 49P, 77L) are typed in that form (anchor rule), one more bus each.
"""
import collections, csv, io, json, os, zipfile
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(B)
s = json.load(open(os.path.join(B, 'states', '2026-09-29.json'), encoding='utf-8'))
PLAN = json.load(open(os.path.join(PIPE, 'cr-plan', 'data', 'derived', 'structure.json'), encoding='utf-8'))['sheets']['brno-bus']['lines']
LICS = sorted({l for p in PLAN for l in p['lic'] if l.startswith('738') or l[:3] in ('727', '728', '729')} | {'738033', '728611', '729610'})
s['gtfs_date'] = 'feed-2026-12-15'; s['service_date'] = '20261215'
s['jdf'] = dict(export='2026-12-11', day='2026-12-15', fallback_day='2026-12-10', lics=LICS)
s['output'] = 'pipeline/brno-bus/data/derived/2026-12-15/Brno Bus Peak Fleet.html'      # read by kraj/adapters/brno-bus.py, not published itself
LO = [x for x in s['line_order'] if x != '62']
LO = LO[:LO.index('64')] + ['63'] + LO[LO.index('64'):] + ['33', '73', '610', '611', '211']
s['line_order'] = LO
s['feed'] = dict(gtfs='2026-12-18', tid=[36000, 42000], lines=sorted(set(LO) | {'š85', 'š86', 'š88'}), jdf_lines={},
                 by_number={'33': {'738033': 'all'}, '73': {'727073': 'all', '728073': 'all'}, '211': {'738211': 'all'},
                            '611': {'728611': [7]}, '610': {'729610': [307]}})
s['not_peak'] = {'72 Technologický park > Královo Pole, nádraží': s['not_peak']['72 Technologický park > Královo Pole, nádraží']}
s['not_peak_sheet'] = {}
s['min_turn'] = 2

# ---- turns of under 2 min that the real buses make: consecutive trips of one line in one vehicle block of the 28 Sep feed (13:00-19:00)
def block_turns():
    z = zipfile.ZipFile(os.path.join(PIPE, 'brno', 'data', 'raw', 'gtfs', '2026-09-28', 'gtfs.zip'))
    rd = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding='utf-8-sig'))
    routes = {r['route_id']: r['route_short_name'] for r in rd('routes.txt')}
    cal = {r['service_id']: r for r in rd('calendar.txt')}; cd = collections.defaultdict(dict)
    for r in rd('calendar_dates.txt'): cd[r['service_id']][r['date']] = r['exception_type']
    def act(sid):
        e = cd[sid].get('20260929')
        if e: return e == '1'
        c = cal.get(sid); return bool(c) and c['start_date'] <= '20260929' <= c['end_date'] and c['tuesday'] == '1'
    tr = {t['trip_id']: t for t in rd('trips.txt') if t['block_id'] and act(t['service_id'])}
    names = {r['stop_id']: r['stop_name'] for r in rd('stops.txt')}
    fl = {}
    m = lambda x: int(x.split(':')[0]) * 60 + int(x.split(':')[1])
    for r in rd('stop_times.txt'):
        if r['trip_id'] not in tr: continue
        q = int(r['stop_sequence']); a = (q, names[r['stop_id']], m(r['arrival_time']), m(r['departure_time']))
        f = fl.setdefault(r['trip_id'], [a, a])
        if q < f[0][0]: f[0] = a
        if q > f[1][0]: f[1] = a
    bl = collections.defaultdict(list)
    for k, t in tr.items():
        if k in fl: bl[t['block_id']].append((fl[k][0][3], routes[t['route_id']], fl[k][0][1], fl[k][1][1], fl[k][1][2]))
    out = set()
    for v in bl.values():
        v.sort()
        for x, y in zip(v, v[1:]):
            if x[1] == y[1] and x[3] == y[2] and y[0] - x[4] < 2 and 780 <= y[0] < 1140: out.add(f'{y[1]}|{y[2]}')
    return sorted(out)
s['short_turn_ok'] = block_turns()

OV = s['fit']['overrides']
UNT = {'untimed': True}       # the stop where a through bus changes number: no time (bus-sheets.md)
TURN = {'turn': True}         # a reversal at a loop or terminus typed 1 min early, where the detection would call it a through stop
out = []
for x in s['simutrans_lines']:
    i = x['id']
    if i in ('70', '78N', '55', '62', '41L', '41V', '41M'): continue
    if i == '40':
        out.append(x)
        # 41 from 13 Dec: two circuits of its own branches, as the timetable chains them at Královo Pole, nádraží (9 min each time)
        out.append(dict(id='41I', records='41', card='line-41M', chip='redesigned', name='41 Ivanovice, Globus – Královo Pole, nádraží – Mácova',
                        entries=[['41', 'Ivanovice, Globus', 'Královo Pole, nádraží'], ['41', 'Královo Pole, nádraží', 'Mácova', TURN],
                                 ['41', 'Mácova', 'Královo Pole, nádraží'], ['41', 'Královo Pole, nádraží', 'Ivanovice, Globus', TURN]],
                        text='41 changed on 13 Dec: from Ivanovice, Globus it leaves at :12 and :42 and reaches Královo Pole, nádraží at :35 / :05, after the '
                             'buses for Vranov (:34) and Lelekovice (:04) have left. The timetable now chains it with the Mácova trips: in at :35, out to '
                             'Mácova :44, back :15, out to Ivanovice :24. One line round both, every 30: 4 buses, against 3 + 2 as two lines.'))
        out.append(dict(id='41V', records='41', card='line-41V', chip='redesigned', period=60, name='41 Královo Pole, nádraží – Vranov, myslivna / Lelekovice, u kříže',
                        entries=[['41', 'Královo Pole, nádraží', 'Vranov, myslivna', TURN], ['41', 'Vranov, myslivna', 'Královo Pole, nádraží'],
                                 ['41', 'Královo Pole, nádraží', 'Lelekovice, u kříže', TURN], ['41', 'Lelekovice, u kříže', 'Královo Pole, nádraží']],
                        text='The hourly ends of 41 in turn, as the timetable chains them at Královo Pole, nádraží: to Vranov, myslivna :34, back :55, to '
                             'Lelekovice, u kříže :04, back :25, again to Vranov :34. Every 60: 3 buses, against 2 + 2 as two lines. Twice an evening a '
                             '41 bus runs on at Vranov as 57 (19:23 from Vranov, myslivna; 19:37 from Vranov, smyčka), not in the afternoon pattern.'))
        continue
    if i == '42':
        x = dict(id='42+70', records='42', card='line-42', chip='through buses', name='42+70 Ivanovice, Globus – Královo Pole, nádraží – Ořešín', kind='through',
                 entries=[['42', 'Královo Pole, nádraží', 'Ivanovice, Globus', UNT], ['42', 'Ivanovice, Globus', 'Královo Pole, nádraží'],
                          ['70', 'Královo Pole, nádraží', 'Ořešín', UNT], ['70', 'Ořešín', 'Královo Pole, nádraží']],
                 text='42 and 70 are one line in the game, as the real buses run them: a bus comes to Královo Pole, nádraží as 42 from Ivanovice and '
                      'leaves at once as 70 for Ořešín, and back the same way (one bus, passengers stay on). The timetable links the trips so all day; '
                      'the data that shows the links is of 28 Sep, and the trips of 15 Dec are the same. Královo Pole, nádraží, where the number '
                      'changes, has no time.')
    if i == '58N':
        x = dict(id='58N+78N', records='58+78', card='line-78N', chip='through buses', take={'58': [27, 29], '78': [1, 3, 4]}, kind='through',
                 name='58+78 Líšeň, hřbitov – Novolíšeňská – Areál Slatina',
                 entries=[['58', 'Líšeň, hřbitov', 'Novolíšeňská'], ['78', 'Novolíšeňská', 'Areál Slatina', UNT], ['78', 'Areál Slatina', 'Novolíšeňská'],
                          ['58', 'Novolíšeňská', 'Líšeň, hřbitov', UNT]],
                 text='58 from Líšeň, hřbitov and 78 to Areál Slatina are one line in the game, as the real buses run them in the afternoon: a bus comes '
                      'to Novolíšeňská as 58 and goes on a minute later as 78, and back (one bus, passengers stay on). The timetable links all three '
                      'trips an hour each way from 14:43 to 17:52; the data that shows the links is of 28 Sep, and the trips of 15 Dec are the same. '
                      'Novolíšeňská, where the number changes, has no time. The rest of 78 (Židenice, nádraží – Modřice) is line 78M. It keeps the '
                      'buses the two halves had on 25 Sep.')
    if i == '58Z':
        x = dict(id='58Z+55', records='58', card='line-58Z', chip='switching buses', name='58+55 Líšeň, hřbitov – Židenice, nádraží – Mariánské údolí', kind='pool',
                 entries=[['58', 'Líšeň, hřbitov', 'Židenice, nádraží'], ['55', 'Židenice, nádraží', 'Mariánské údolí', TURN],
                          ['55', 'Mariánské údolí', 'Židenice, nádraží'], ['58', 'Židenice, nádraží', 'Líšeň, hřbitov', TURN]],
                 text=('58 and 55 are one line in the game: at Židenice, nádraží a 58 bus from Líšeň leaves as 55 for Mariánské údolí, and a 55 bus back '
                      'leaves as 58 for Líšeň (everyone gets off); DPMB works 55 with 58 kurzy. As one line 6 buses, against 3 + 4 apart, with at least '
                      '2 min at every turn (the game needs them). 58 to Novolíšeňská is typed on card 58N+78N.'))
    if i == '57L':
        # (review of 18 Dec) both Haškova departures are reversals in the loop (4 and 6 min): typed 1 min early; the two stops where the number
        # changes (Halasovo náměstí, Poliklinika Lesná) the bus leaves the minute it arrives: untimed, as on 42+70 and 58N+78N
        x = dict(x, entries=[['57', 'Haškova', 'Halasovo náměstí', TURN], ['66', 'Halasovo náměstí', 'Haškova', UNT],
                             ['66', 'Haškova', 'Poliklinika Lesná', TURN], ['57', 'Poliklinika Lesná', 'Haškova', UNT]])
        x['text'] += (' The bus turns twice in the loop at Haškova: as 57 (in via Loosova) after about 4 min, and as 66 (in via Brechtova) after '
                      'about 6 min; both departures are typed 1 min early. At Halasovo náměstí and Poliklinika '
                      'Lesná, where the number changes, the bus leaves the minute it arrives: no time.')
    if i == '46':
        x = dict(x, text=('46 is worked by 57 kurzy. At Haškova a 66 bus from Halasovo náměstí could leave as 46 a minute after it arrives, and a 46 back from '
                       'Erbenova as 66 (everyone gets off). With 2 min at every turn that needs 8 buses as one line against 3 + 4 apart, so 46 is its own '
                       'line and the Lesná loop (card 57L) its own.')); x.pop('unconfirmed', None)
    if i == '52':
        x = dict(x, text=('At Zoologická zahrada a 52 bus can leave as 54 for Kamechy a minute after it arrives, and a 54 bus as 52 three minutes after it '
                       'comes back (everyone gets off); DPMB works 54 with 52 kurzy. With 2 min at every turn one line would need 13 buses, as many as '
                       'the two apart (10 + 3), so they stay two lines. At midday (12:48–14:11) some buses run through between 52 and 54 at Kamechy and '
                       'Ondrouškova: the midday form of both lines, not in the afternoon pattern.'))
    if i == '54':
        x = dict(x, text=x['text'] + ' 54 and 52 stay two lines: as one line 13 buses, as many as apart (see card 52).')
    if i == '78M':
        x = dict(x, text=('At Židenice, nádraží a 78 from Modřice could leave as 58 to Líšeň; as one line 10 buses, as many as apart (7 + 3), so they stay two '
                       'lines. 78 to Areál Slatina is typed on card 58N+78N.'))
    if i == '47':
        # (review of 18 Dec) reference hour 14:32-15:31, so each end's hour holds its every-15 minutes only (14:30 took in the 14:31 trip)
        x = dict(x, hour=872, text='47 is typed in its busiest form, every 15: Hlavní nádraží :04 :19 :34 :49 (exact 14:19–15:34), Staré Černovice '
                                   ':12 :27 :42 :57 (exact 14:42–15:27; the 14:31 from Staré Černovice is off the pattern). From about 15:40 it runs '
                                   'every 30 (Staré Černovice 16:14, 16:44). Its busiest two hours are 13:39–15:39 (9 trips against 5 in 15:00–17:00).')
    if i == '49P':
        x = dict(x, hour=880, text='49 to Přízřenice is typed in its busiest form, every 15 (14:35–15:50 from Mariánské náměstí); from 16:15 it runs every 30.')
    if i == '77L':
        x = dict(x, hour=840, text='77 to the airport is typed in its busiest form, every 30 (Úzká :08 :38, airport :12 :42, 14:08–15:42); from about 16:00 '
                                   'the airport end runs every 60 from Úzká.')
    if i == '48':
        x = dict(x, rate=2, period=120, note='', chip='branch')
        x['text'] = ('Every 30 at both ends, but every other hour the trip runs on two stops past Prace, točna to Prace, Mohyla míru (Úzká 13:43, '
                     '15:43, 17:43; back 14:31, 16:31, 18:31), the only service of Prace, Aloise Slováka and Prace, Mohyla míru: those trips are line '
                     '48M. Here the other three trips of every two hours, every 120 with three slots each way. At 13:12 a bus of line 151 (Brno-venkov; the 12:45 from Brno, Jírova) '
                     'runs on at Kobylnice, obecní úřad as 48 to Prace, točna (13:16) and back at 13:38 to Kobylnice (13:42), where it goes on as 151 to Brno, Jírova (one round, the same bus). The 13:12 from Kobylnice is the 12:43 slot of this line, the 151 from Kobylnice at 13:42 is a slot of 151 on Brno-venkov, and the 13:38 from Prace has no slot, as the real 13:34 leaves 4 min before it.')
        out.append(x)
        out.append(dict(id='48M', records='48', card='line-48M', chip='branch', name='48 Úzká – Prace, Mohyla míru', rate=1, period=120,
                        entries=[['48', 'Úzká', 'Prace, Mohyla míru'], ['48', 'Prace, Mohyla míru', 'Úzká']],
                        text='The trips of 48 that run on past Prace, točna to Prace, Aloise Slováka and Prace, Mohyla míru, every 120: Úzká 13:43, '
                             '15:43, 17:43, back 14:31, 16:31, 18:31 (exact). Its own Simutrans line, as Also at cannot change the route; the other '
                             'trips of 48 are line 48.'))
        continue
    if i == 'E50':
        # (review of 18 Dec) the Areál Slatina entry counts only its typed minutes (:17 / :47): with period 30 the off-pattern 15:02 had given
        # the sizing a :02 / :32 slot the bus would never have
        x = dict(x, empty_return={'Říčanská': ['Kamechy', 3]},
                 entries=[['E50', 'Kamechy', 'Areál Slatina'], ['E50', 'Areál Slatina', 'Říčanská', {'mod': 30, 'keep': [17]}]])
        x['text'] += (' The empty run back from Říčanská to Kamechy is three stops, about 3 min. Areál Slatina is typed at :17 / :47 (14:17–18:47); the '
                      '14:02, 14:32 and 15:02 from Areál Slatina, between those slots, are left off it. With these slots a bus from Kamechy '
                      'reaches Areál Slatina at :48 / :18, a minute after a departure, and leaves at the next (:17 / :47); back at Kamechy at :08 / '
                      ':38, it waits for :31 / :01. A 150-min round every 30: 5 buses.')
    if i == '75':
        x = dict(x, note=x.get('note', '') + ' Twice before the peak a 75 bus from Černovičky runs on at Areál Slatina as 78 to Modřice, Olympia (14:11, 14:24): typed on line 75+78.')
    out.append(x)

# ---- new lines
out.append(dict(id='63', records='63', chip='new line', name='63 Novolíšeňská – Pod Hády', card='line-63',
                entries=[['63', 'Novolíšeňská', 'Pod Hády'], ['63', 'Pod Hády', 'Novolíšeňská', UNT]],
                text='New line since 1 Oct 2026: Novolíšeňská – Růženin dvůr – Strnadova – Pod Hády, every 20 min 15:09–16:49, every 30 otherwise. '
                     'One bus: it goes round the loop at Pod Hády and straight back (:13, :33, :53), so only Novolíšeňská is timed. Its bus is designed.'))
out.append(dict(id='33B', records='33B', card='line-33B', chip='bus trips of a trolleybus line', name='33 Hlavní nádraží → Slatina, sídliště (by bus)', kind='oneway',
                entries=[['33', 'Hlavní nádraží', 'Slatina, sídliště']], empty_return={'Slatina, sídliště': ['Hlavní nádraží', 17]},
                text='DPMB runs ten afternoon trips of trolleybus line 33 by bus (14:54–17:34 every 20, and 17:55; Hlavní nádraží → Slatina, sídliště; the '
                     'timetable files them under 33\'s bus licence, for 110 passengers, i.e. articulated buses). In the morning the buses run the '
                     'other way. The last trip, 17:55, leaves a minute after the pattern\'s 17:54 slot: typed as that slot (approximate, 1 min early). '
                     'One way here, with an empty run back; the trolleybus trips of 33 are on Brno: trams, trolleybuses. Its buses are designed.'))
out.append(dict(id='73+611', records='73', card='line-73', chip='through buses', name='73+611 Sokolnice – Areál Slatina – Sokolnice – Otnice', rate=1, need=[1, 480], kind='oneway',
                entries=[['73', 'Sokolnice, železniční stanice', 'Areál Slatina', {'mod': 480, 'keep': [304], 'turn': True}],
                         ['73', 'Areál Slatina', 'Sokolnice, železniční stanice', {'mod': 480, 'keep': [366]}],
                         ['611', 'Sokolnice, železniční stanice', 'Otnice, zdrav.stř.', {'mod': 480, 'keep': [386], 'untimed': True}]],
                empty_return={'Otnice, zdrav.stř.': ['Sokolnice, železniční stanice', 30]},
                text='73 is a few trips between Sokolnice and the Černovická terasa works at Areál Slatina (ČSAD Ústí nad Orlicí, BORS Břeclav). The 14:06 '
                     'from Areál Slatina runs on at Sokolnice, železniční stanice as 611 to Otnice (14:26–14:56; one bus, passengers stay on: the '
                     'data that shows it is of 28 Sep, the trips of 15 Dec are the same). Here as one line every 480: in from Sokolnice 13:04, out '
                     '14:06, on as 611, then back empty to Sokolnice. Sokolnice before 611 has no time (the bus waits 2 min there). The slots repeat every 480: from '
                     'Sokolnice 13:04 and 21:04 are this bus\'s real trips (ČSAD Ústí nad Orlicí) and 5:04 is a real trip of BORS Břeclav; from Areál '
                     'Slatina 14:06 is real, 6:06 is a real trip of BORS Břeclav, and 22:06 is approximate (the real trip leaves at 22:16). The 611 '
                     'after the 22:06 and 6:06 slots has no real trip (approximate). 1 bus: the round runs about 99 min (19 + 18 + 30 min with '
                     'passengers, 2 min at Sokolnice, 30 min empty) of the 480. 611 is otherwise on Vyškovsko, whose hourly line leaves Sokolnice at 14:26 too. The bus is one of the operator\'s seen on 611 in December.'))
OV['73+611|73|Sokolnice, železniční stanice|Areál Slatina'] = dict(I=480, R=[304], first=784, last=784, why='13:04 (5:04, 21:04)')
OV['73+611|73|Areál Slatina|Sokolnice, železniční stanice'] = dict(I=480, R=[366], first=846, last=846, why='14:06')
out.append(dict(id='73+610', records='73', card='line-73-610', chip='through buses', name='73+610 Areál Slatina – Sokolnice – Lovčičky', rate=1, need=[1, 480], kind='oneway',
                entries=[['73', 'Areál Slatina', 'Sokolnice, železniční stanice', {'mod': 480, 'keep': [441]}],
                         ['610', 'Sokolnice, železniční stanice', 'Lovčičky', {'mod': 480, 'keep': [476]}]],
                empty_return={'Lovčičky': ['Areál Slatina', 30]},
                text='The 15:21 of 73 from Areál Slatina runs on at Sokolnice, železniční stanice as 610 to Lovčičky (15:56–16:13; one bus, passengers '
                     'stay on, BORS Břeclav: the data that shows it is of 28 Sep, the trips of 15 Dec are the same). One line every 480, back empty to '
                     'Areál Slatina. The bus waits 9 min at Sokolnice (in as 73 at 15:47, out as 610 at 15:56), so Sokolnice is timed like a '
                     'terminus, at its real minute. The slots repeat every 480: 15:21 and 15:56 are real; 23:21, 7:21 and their 23:56, 7:56 '
                     'have no real trip (approximate). 610 is otherwise on Vyškovsko; its bus at 15:56 is another real one, to Dambořice. The bus is one of the operator\'s seen on 610 in December.'))
OV['73+610|73|Areál Slatina|Sokolnice, železniční stanice'] = dict(I=480, R=[441], first=921, last=921, why='15:21')
OV['73+610|610|Sokolnice, železniční stanice|Lovčičky'] = dict(I=480, R=[476], first=956, last=956, why='15:56, after the bus has waited 9 min (73 in 15:47)')
out.append(dict(id='75+78', records='75+78', take={'75': [9, 13]}, card='line-75-78', chip='through buses', name='75+78 Černovičky – Areál Slatina – Modřice, Olympia',
                rate=1, need=[2, 480], kind='oneway',
                entries=[['75', 'Černovičky', 'Areál Slatina', {'mod': 480, 'keep': [363, 376], 'turn': True}], ['78', 'Areál Slatina', 'Modřice, Olympia', UNT]],
                empty_return={'Modřice, Olympia': ['Černovičky', 25]},
                text='Twice before the afternoon peak a 75 bus from Černovičky runs on at Areál Slatina as 78 to Modřice, Olympia (Černovičky 14:03 and 14:16, '
                     'on as 78 at 14:11 and 14:24; one bus each, passengers stay on: the data that shows it is of 28 Sep, the trips of 15 Dec are the '
                     'same). One line, every 480 with both slots, back empty; Areál Slatina, where the number changes, has no time. The slots repeat '
                     'every 480: 22:03, 22:16, 6:03 and 6:16 from Černovičky have no real trip (approximate). 2 buses, two of the 75 buses not '
                     'needed on line 75.'))
OV['75+78|75|Černovičky|Areál Slatina'] = dict(I=480, R=[363, 376], first=843, last=856, why='14:03 and 14:16')
# 22 Dec 2026: the only bus of Modřice, čistička and Dvůr v lese (a line's unique stops are modelled on a big-city sheet)
out.append(dict(id='49D', records='49D', take={'47': [5]}, card='line-49D', chip='branch', name='49 Hlavní nádraží – Dvůr v lese', rate=2, need=[2, 480],
                entries=[['49', 'Hlavní nádraží', 'Dvůr v lese', {'mod': 480, 'keep': [371, 401]}], ['49', 'Dvůr v lese', 'Hlavní nádraží', {'mod': 480, 'keep': [427, 457]}]],
                text='Two rounds of 49 in the afternoon run to Dvůr v lese: Hlavní nádraží 14:11 and 14:41, back 15:07 and 15:37 (exact). They are the only bus of '
                     'Modřice, čistička and Dvůr v lese. Its own Simutrans line, every 480. The 6:11 and 6:41 slots are real trips too (back 7:07 and 7:32); 22:11 and 22:41 are the pattern repeating. '
                     'In the game a 49 to Modřice, Olympia (49M) leaves Hlavní nádraží in the same minutes; in reality only the Dvůr v lese bus runs then.'))
OV['49D|49|Hlavní nádraží|Dvůr v lese'] = dict(I=480, R=[371, 401], first=851, last=881, why='14:11 and 14:41')
OV['49D|49|Dvůr v lese|Hlavní nádraží'] = dict(I=480, R=[427, 457], first=907, last=937, why='15:07 and 15:37')
out.append(dict(id='211', records='211', chip='regional line, DPMB', name='211 Bílovice nad Svitavou: Soběšická – železniční stanice', card='line-211', rate=1, need=[1, 60],
                entries=[['211', 'Bílovice nad Svitavou, Soběšická', 'Bílovice nad Svitavou, žel. stanice', {'mod': 60, 'keep': [8]}],
                         ['211', 'Bílovice nad Svitavou, žel. stanice', 'Bílovice nad Svitavou, Soběšická', {'mod': 60, 'keep': [46]}]],
                text='The Bílovice nad Svitavou town line (IDS JMK 211, run by DPMB with one midibus). In the afternoon it runs an hourly round: '
                     'Soběšická :08 to the railway station and round Vojanka, Polanka and Nad Tratí back to the station, then from the station :46 '
                     'round the same loop and up to Soběšická. Exact 15:08–18:05. Before 15:00 it runs the round the other way, from Vojanka; at 17:08 '
                     'and 18:08 the bus goes straight to the station and does the loop as a run of its own (17:16). Its bus is designed.'))
OV['211|211|Bílovice nad Svitavou, Soběšická|Bílovice nad Svitavou, žel. stanice'] = dict(I=60, R=[8], first=908, last=1088, why='hourly at :08, 15:08-18:08')
OV['211|211|Bílovice nad Svitavou, žel. stanice|Bílovice nad Svitavou, Soběšická'] = dict(I=60, R=[46], first=946, last=1066, why='hourly at :46, 15:46-17:46')
OV['48|48|Úzká|Prace, točna'] = dict(I=120, R=[73, 13, 43], first=793, last=1093, why='13:13, 14:13, 14:43 and so on every 120 (the :43 of odd hours is 48M)')
OV['48|48|Prace, točna|Úzká'] = dict(I=120, R=[4, 64, 94], first=814, last=1084, why='14:04, 15:04, 15:34 and so on every 120 (the :31 from Mohyla míru is 48M)')
OV['48M|48|Úzká|Prace, Mohyla míru'] = dict(I=120, R=[103], first=823, last=1063, why='13:43, 15:43, 17:43')
OV['48M|48|Prace, Mohyla míru|Úzká'] = dict(I=120, R=[31], first=871, last=1111, why='14:31, 16:31, 18:31')
s['simutrans_lines'] = out

# ---- buses that no 25 Sep record covers
s['fleet']['extra_vehicles'] = {   # JMK register of 18 Dec (registers/JMK/2026-12-18/fleet.txt)
    '7E10410': dict(type='Setra S 415 LE business', depot='Slavkov u Brna', operator='ČSAD Ústí nad Orlicí', livery='schéma IDS JMK, bílo-šedá s červenou střechou'),
    '1BX4072': dict(type='Iveco Crossway LE LINE 12M', depot='Hustopeče', operator='BORS BUS', livery='BORS Břeclav, žlutá s modrými pruhy')}
WHY = 'no record of the line on the vehicle day (25 Sep 2026); DPMB\'s shortest type for a quiet line, as on 65 and x75; free that day'
WHY33 = 'no record of the bus trips of 33 on the vehicle day; articulated (the timetable gives 110 places), of Slatina, which runs 33\'s area; free that day'
s['fleet']['designed'] = [dict(line='63', car='7528', rec='63', why=WHY), dict(line='211', car='7535', rec='211', why=WHY),
                          dict(line='33B', car='2011', rec='33B', why=WHY33), dict(line='33B', car='2013', rec='33B', why=WHY33),
                          dict(line='73+611', car='7E10410', rec='73', why='seen on 611 in December (records of 1-18 Dec), the operator that runs the 14:06 of 73 (ČSAD Ústí nad Orlicí)'),
                          dict(line='73+610', car='1BX4072', rec='73', why='seen on 610 and 611 in December (records of 1-18 Dec), the operator that runs the 15:21 of 73 (BORS Břeclav)')]
s['fleet']['designed'] += [dict(line='49D', car='7051', rec='49D', why="no bus of its own in the records: the second round to Dvůr v lese takes one more Iveco Urbanway 12M CNG of Slatina, as most of 49; free on 25 Sep")]
s['pointers'] = {'302': 'Brno-venkov', '303': 'Brno-venkov'}
s['fleet']['give_away'] = {'7539': 'on 302 in December (records of 1-18 Dec): goes with 302 to Brno-venkov',
                           '2676': 'on 303 in December (records of 1-18 Dec): goes with 303 to Brno-venkov'}
s['fleet']['designed'] += [dict(line='x75', car='7536', rec='x75', why='in place of 7539, which goes with 302 to Brno-venkov; SOR ICN 9,5 as the other x75 buses, free on 25 Sep'),
                           dict(line='78M', car='2015', rec='78', why='78M needs 7 buses with 2 min at every turn; Iveco Urbanway 18M CNG as most of 78, Slatina, free on 25 Sep')]
for x in s['simutrans_lines']:
    if x['id'] == '49M': x['take'] = {'47': [9]}      # 47 and 49 share kurzy; 47's spare bus 7072 for 49P's extra place (49M keeps the pool's surplus)
s['texts'] = dict(eyebrow='Brno city buses · afternoon peak · Simutrans reference',
                  lede='Brno city buses: the timetable of Tue 15 Dec 2026 and the buses that ran in the afternoon peak of Fri 25 Sep 2026.')
json.dump(s, open(os.path.join(B, 'states', '2026-12-15.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('state 2026-12-15:', len(s['simutrans_lines']), 'Simutrans lines; short turns kept by blocks:', s['short_turn_ok'])

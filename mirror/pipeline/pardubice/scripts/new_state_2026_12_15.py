"""states/2026-09-29.json -> states/2026-12-15.json: the DPMP timetable valid on Tue 15 Dec 2026, read from the CIS JŘ JDF exports of
11 Dec 2026 (cr-plan/data/raw/jdf/2026-12-11: JDF_mestske.zip has the trolleybus lines and 12, JDF_bus.zip the bus lines). The vehicle day
is VEHICLES below.   python3 -I new_state_2026_12_15.py  (from scripts/)

First written on 11 Dec; redesigned on 22 Dec 2026 (method-check-2026-12-22.md holds the evidence, line by line). The export of 22 Dec has the
same trips on a January workday for every DPMP licence.

Timetable since 29 Sep: 13 back over the provisional Kapitána Bartoše bridge, 12 to Úhřetice again (since 1 Nov), 90 Fridays and Sundays (Fri 18 Dec used),
small stop changes on 6, 9 and 16, renamed stops (Acurion, STK, ELDIS).

The design of 22 Dec:
- every row is hand-set below as real times (flag typed_rows): the busiest two hours of the line 13:00-18:00, both ends at one rate, a plain
  interval; every 480 with the real departures for the shift lines 23, 25 and the flight line 90;
- 7 to Rybitví, UMA točna and 4 to Globus: 3 or more trips each way 13:00-19:00 go there (after the review);
- vehicles = the typed slots followed round with the real running times, turns of at least 2 min (turn_min, fifo_need in 03); nothing is added
  for trips without a slot;
- 902 and 906 left out: they ended with the bridge on 31 Aug 2026 (DPMP's notice on the old sheet; the only DPMP licences still on a version of
  1 Jan 2026, 906 with the school holidays of 2025/26; no bus recorded on them on 25 Sep or 15 Dec; the lines 2, 6, 13, 18 and 21 run the road again).
"""
import datetime, json, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = json.load(open(os.path.join(B, 'states', '2026-09-29.json'), encoding='utf-8'))

# ---- the vehicle day: change these three (and fetch or place the raw pages, README "Moving the vehicle day"), then run this script and run.py
VEHICLES = dict(vehicles_date='2026-12-15', register_date='2026-09-29', history_since='2026-09-01')
_d = datetime.date.fromisoformat(VEHICLES['vehicles_date']); VDAY = f"{_d:%a} {_d.day} {_d:%b} {_d.year}"
# a car recorded on courses of two lines that day, without notes: the course it is counted on. 188 was on 6/9 and 12/2: the afternoon half of 6/9 was
# another car than the morning one on 15 of the 20 September workdays read, 12/2 changed on 3 of 19, and the site lists the latest change first (6/9)
CAR_COURSE = {'2026-12-15': {'188': '6/9'}}.get(VEHICLES['vehicles_date'], {})
s['car_course'] = CAR_COURSE
s['vehicles_date'] = VEHICLES['vehicles_date']; s['records']['days'] = [VEHICLES['vehicles_date']]
s['register_date'] = VEHICLES['register_date']; s['history']['since'] = VEHICLES['history_since']

s['network_date'] = '2026-12-15'
s['jdf'].update(export_date='2026-12-11', sources={'city': '../cr-plan/data/raw/jdf/2026-12-11/JDF_mestske.zip', 'bus': '../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip'})
s['service_date_overrides'] = {'90': '2026-12-18'}      # Friday: the first day 90 runs from the target date on (no Tuesday service)
s['line_t0'] = {'20': 840, '23': 840, '25': 840}        # their busiest two hours start at 13:00
s['fit_windows'] = {}
s['typed_rows'] = True; s['size_from_pattern'] = True; s['turn_min'] = 2

# ---- Simutrans lines besides each line's main one: branches with 3 or more trips each way 13:00-19:00 beside the main line, ends of their own
s['branches_forced'] = {
    '3': [['Hlavní nádraží', 'Lázně Bohdaneč,U Mlýnů']],
    '30': [['Hlavní nádraží', 'Cihelna,točna'], ['Hlavní nádraží', 'Ohrazenice,točna']],
    '12': [['Hlavní nádraží', 'Mnětice'], ['Hlavní nádraží', 'Úhřetice']],
    '18': [['Hlavní nádraží', 'Živanice,Nerad']],
    '28': [['Závodu míru', 'Sezemice,Veská,most']],
    '23': [['Hlavní nádraží', 'Staré Čívice,Průmyslová zóna']],
}
# lines 4 and 7 run to their farther end all afternoon: the shorter pair is no line of its own
s['branches_dropped'] = {'4': [['Dukla,točna', 'Polabiny,točna']], '7': [['Hlavní nádraží', 'Globus']]}
s['branch_ids'].update({'3|Lázně Bohdaneč, U Mlýnů': '3U', '30|Ohrazenice, točna': '30Oh', '12|Úhřetice': '12U', '18|Živanice, Nerad': '18Z',
                        '28|Sezemice, Veská, most': '28V', '23|Hlavní nádraží': '23R', '23|Staré Čívice, Průmyslová zóna': '23R'})
s['circuits'] = [dict(line='10', id='10N', name='Hlavní nádraží – Nemošice, točna / Ostřešany, park', need=1, cycle=120,
                      how='one bus round both ends', legs=[['Hlavní nádraží', 'Nemošice, točna'], ['Nemošice, točna', 'Hlavní nádraží'],
                                                           ['Hlavní nádraží', 'Ostřešany, park'], ['Ostřešany, park', 'Hlavní nádraží']])]

# ---- the typed rows, as real times
ov = s['fit_overrides'] = {}
HN = 'Hlavní nádraží'; PZ = 'Staré Čívice, Průmyslová zóna'; DD = 'Dubina, Dubinská'; DS = 'Dubina, sever'; PT = 'Polabiny, točna'
def T(sid, a, b, every, times, note='', run=None, plus=None):      # plus: a real trip on these minutes that ends short of b
    m = sorted(int(x.split(':')[0]) * 60 + int(x.split(':')[1]) for x in times.split())
    ov[f'{sid}|{a}|{b}'] = dict(I=every, R=sorted({x % every for x in m}), first=m[0], last=m[-1], how='override', note=note, **({'run': run} if run else {}),
                                 **({'plus': [int(plus.split(':')[0]) * 60 + int(plus.split(':')[1])]} if plus else {}))
# trolleybuses
T('1', 'Slovany, točna', 'Jesničánky, točna', 60, '15:18 15:30 15:54')
T('1', 'Jesničánky, točna', 'Slovany, točna', 60, '15:06 15:30 15:54')
T('1D', 'Slovany, točna', 'Dražkovice', 60, '15:06 15:42')
T('1D', 'Dražkovice', 'Slovany, točna', 60, '15:15 15:39')
T('2', PT, 'Zámeček', 20, '14:03', 'Between 2P’s :13, :33 and :53. From 16:23 to 19:12 every real trip runs to Zámeček.')
T('2', 'Zámeček', PT, 20, '14:12')
T('2P', PT, 'Pardubičky, točna', 20, '14:13', 'Between 2’s :03, :23 and :43. The last real one of the afternoon leaves at 16:13.')
T('2P', 'Pardubičky, točna', PT, 20, '14:44')
T('3', HN, 'Lázně Bohdaneč, točna', 60, '15:12 15:27 15:42', 'The :57 is 3U.')
T('3', 'Lázně Bohdaneč, točna', HN, 60, '15:14 15:44 15:59', '3U passes at :29.')
T('3U', HN, 'Lázně Bohdaneč, U Mlýnů', 60, '14:57')
T('3U', 'Lázně Bohdaneč, U Mlýnů', HN, 60, '14:26')
T('33', 'Globus', HN, 30, '15:03')
T('33', HN, 'Globus', 30, '15:18')
T('4', 'Dukla, točna', 'Globus', 30, '14:22', 'From 15:22 on the real trips end at Polabiny, točna.')
T('4', 'Globus', 'Dukla, točna', 30, '14:22', 'It passes Polabiny, točna at :27 and :57, as the later trips that start there.')
T('5', DS, 'Dukla, točna', 10, '15:01')
T('5', 'Dukla, točna', DS, 10, '15:07')
T('7', HN, 'Rybitví, UMA točna', 30, '14:21', 'The real trips 14:51–16:21 and from 17:52 on end at Globus.')
T('7', 'Rybitví, UMA točna', HN, 30, '14:43', 'It passes Globus at :20 and :50, as the trips that start there.')
T('11', 'Globus', DS, 30, '15:42')
T('11', DS, 'Globus', 30, '15:15')
T('13', DS, 'Ohrazenice, točna', 10, '15:07')
T('13', 'Ohrazenice, točna', DS, 10, '15:05')
T('17', HN, 'Srch, točna', 30, '15:45')
T('17', 'Srch, točna', HN, 30, '15:43')
T('18', 'Černá u Bohdanče, sever', HN, 60, '15:35')
T('18', HN, 'Černá u Bohdanče, sever', 60, '15:05', 'The 17:05 runs on to Živanice.')
T('18Z', HN, 'Živanice, Nerad', 90, '15:25')
T('18Z', 'Živanice, Nerad', HN, 90, '16:07')
T('21', 'Polabiny, Sluneční', 'Polabiny, Sluneční', 20, '15:09')
T('27', 'Zdravotnická škola', 'Zdravotnická škola', 30, '15:15')
T('30', 'Univerzita', HN, 30, '15:08')
T('30', HN, 'Univerzita', 30, '15:25')
T('30C', HN, 'Cihelna, točna', 60, '15:40', 'Outside the peak these leave at :10.')
T('30C', 'Cihelna, točna', HN, 60, '15:21', 'Outside the peak these leave at :51.')
T('30Oh', HN, 'Ohrazenice, točna', 60, '15:10', 'Outside the peak these leave at :40.')
T('30Oh', 'Ohrazenice, točna', HN, 60, '15:43', 'Outside the peak these leave at :13.')
# buses
T('6', 'Vápenka', 'Rosice, točna', 20, '15:00', 'Between 6H’s :10, :30 and :50.')
T('6', 'Rosice, točna', 'Vápenka', 20, '15:16')
T('6H', 'Vápenka', HN, 20, '15:10', 'Between 6’s :00, :20 and :40.')
T('6H', HN, 'Vápenka', 20, '15:17', 'Set 1 min later than the real trips, so a bus can turn.')
T('8', DD, HN, 30, '15:11')
T('8', HN, DD, 30, '15:21')
T('8S', DD, DD, 60, '15:31 15:51')
T('88', DD, DD, 60, '15:01 15:21', 'The 15:21 ends two stops early, at Dubina, točna.', plus='15:21')
T('9', 'Hůrka', HN, 48, '14:44')
T('9', HN, 'Hůrka', 48, '14:26')
T('9S', HN, 'Spojil, točna', 48, '14:46')
T('9S', 'Spojil, točna', HN, 48, '14:18')
T('10', 'Ostřešany, točna', HN, 60, '15:46')
T('10', HN, 'Ostřešany, točna', 60, '15:22')
T('10N', HN, 'Nemošice, točna', 120, '14:52')
T('10N', 'Nemošice, točna', HN, 120, '15:21')
T('10N', HN, 'Ostřešany, park', 120, '15:52')
T('10N', 'Ostřešany, park', HN, 120, '16:20')
T('12', 'Černá za Bory', HN, 30, '15:35')
T('12', HN, 'Černá za Bory', 30, '15:33')
T('12M', HN, 'Mnětice', 60, '15:50')
T('12M', 'Mnětice', HN, 60, '16:22')
T('12U', HN, 'Úhřetice', 90, '15:13')
T('12U', 'Úhřetice', HN, 90, '15:46')
T('14', PT, PZ, 24, '15:12', 'Four more trips start at Masarykovo náměstí, 7 min down the road: 13:19, 13:52, 16:49, 17:49.')
T('14', PZ, PT, 24, '15:45', 'The trips at 13:21, 16:11, 17:17 and 18:57 end at K Polabinám.')
T('15', 'Opočínek', HN, 40, '14:42')
T('15', HN, 'Opočínek', 40, '14:50')
T('16', HN, 'Dříteč', 120, '14:04')
T('16', 'Dříteč', HN, 120, '14:37')
T('20', 'Závodu míru', 'Závodu míru', 30, '13:13')
T('22', 'Závodu míru', 'Nemošice, točna', 60, '14:24')
T('22', 'Nemošice, točna', 'Závodu míru', 60, '14:50')
T('23', PT, PZ, 480, '13:21 15:00 17:48', 'The 17:48 is the real 17:55 from Hlavní nádraží (here about 17:59).')
T('23', PZ, PT, 480, '14:12 17:20 18:18', 'The real 17:20 ends at Hlavní nádraží; 18:18 is the real 18:16. Those two are express trips; here they make every stop.')
T('23R', HN, PZ, 480, '13:28', 'That one is on 23.')
T('23R', PZ, HN, 480, '14:14', 'That one is on 23.')
T('24', 'Čepí, prodejna', HN, 60, '14:53')
T('24', HN, 'Čepí, prodejna', 60, '14:25')
T('25', DS, PZ, 480, '13:00 13:35')
T('25', PZ, DS, 480, '14:15 15:38')
T('28', 'Závodu míru', 'Hostovice', 40, '14:11')
T('28', 'Hostovice', 'Závodu míru', 40, '14:52')
T('28V', 'Závodu míru', 'Sezemice, Veská, most', 90, '15:08')
T('28V', 'Sezemice, Veská, most', 'Závodu míru', 90, '15:48')
T('90', HN, 'Letiště terminál', 480, '15:55', 'The 16:25, for the same flight, has no slot.')
T('90', 'Letiště terminál', HN, 480, '18:00', 'The 18:30, from the same flight, has no slot.')

s['need_overrides'] = {}
s['left_out'].update({
    '29': 'School line: Staré Čívice – Gorkého at 7:04 and a 14:00 trip back, on school days only.',
    '902': 'Bus round Polabiny while the Kapitána Bartoše bridge was closed. It ended on 31 Aug 2026; the national timetable still lists it, but no bus was recorded on it on 15 December.',
    '906': 'Bus to Rosice while the Kapitána Bartoše bridge was closed. It ended on 31 Aug 2026; the national timetable still lists it, but no bus was recorded on it on 15 December.'})
s['left_out']['910'] = 'Service for Škola Svítání on school days, not open to the public.'
s['left_out'] = {k: s['left_out'][k] for k in ('29', '98', '99', '902', '906', '910')}

# ---- vehicles
# the two 15 m Škoda 28 Tr (406, 409) on line 3 itself, not on 3U or 33
s['pin_units'] = {'3': ['406', '409']}
s['battery_required'] = {'1D': 'Jesničánky – Dražkovice has no wire', '17': 'Semtín – Doubravice – Srch has no wire',
                         '18': 'Rybitví – Černá u Bohdanče probably has no wire', '18Z': 'Rybitví – Černá u Bohdanče – Živanice probably has no wire',
                         '27': 'Pardubičky – Zámeček – Zdravotnická škola probably has no wire', '30C': 'Univerzita – Cihelna has no wire',
                         '30Oh': 'Univerzita – Staré Hradiště – Ohrazenice has no wire'}
# 18 has no record as a trolleybus line, while 30 has more battery trolleybuses than its three lines need: 18 and 18Z take those
s['records_of']['18'] = '30'
s['pool_text'] = {
    '18': 'No trolleybus was recorded on 18, and line 30 has more battery trolleybuses than it needs: 18 and 18Z take those. Which ones is a choice.',
    '33': 'Trolleybuses on 33 are recorded under line 3. Which of them run 33 is a choice.',
    '88': 'Buses on 88 are recorded under line 8. Which of them run 88 is a choice.'}
s['short_text'] = {}

# ---- texts (sheet wording: short; the record is in the README and the method check)
X = s['texts']
X['lede'] = ('Every DPMP trolleybus and bus line in the afternoon peak, on the timetable of Tue 15 Dec 2026, with the vehicles recorded on '
             f'{VDAY}. Each line has its Simutrans schedule and each vehicle its pak128 object.')
X['network'] = ('All DPMP day lines with afternoon service: the trip patterns starting 15:00–17:59 (lines 20, 23 and 25: 13:00–15:59). '
                'Airport line 90 runs on Fridays and Sundays: its trips of Fri 18 Dec. “Leaves at”: the minutes of the reference hour. Depot runs are left out.')
X['network_after'] = 'Trips with no line of their own are named on the card of their line.'
X['schedule'] = ('<b>Typing the values.</b> Scheduling tab of the stop entry each vehicle leaves from, calendar on; Leave up to stays automatic. '
                 'Offset counts from 01:00, as the fork does. <b>Every DPMP terminus is a loop or turning point, so every departure is set 1 min early</b>: '
                 'Offset and Also at are the real minute − 1, with the real time underneath. Each branch is its own line.')
X['schedule_after'] = 'Vehicles needed: one vehicle followed round the typed departures with the real running times and at least 2 min at each end.'
X['stops'] = 'Every stop served in 15:00–17:59 (lines 20, 23 and 25: 13:00–15:59), with the trips towards each destination in those three hours. Depot runs are left out.'
X['termini'] = 'Stops where trips start in 15:00–17:59 (lines 20, 23 and 25: 13:00–15:59), busiest first, with every departure by line and the trips that end there.'
X['battery'] = ('Where DPMP trolleybuses run off the wire (on 18 and 27 it is not certain). Trolleybuses with a traction battery: 30 Tr 480–483 and 32 Tr 460–469 and '
                '476–497. Every Simutrans line that leaves the wire has only these.')
X['battery_after'] = 'Line 12 is licensed as a trolleybus line, but buses run it. Lines 2, 3, 4, 5, 7, 11, 13, 21 and 33 run under the wire all the way.'
X['specials'] = 'A connection, express trips and works that last. Short closures are ignored.'
X['pak'] = ('Each type and livery on the cards, in VZ-DPPardubice-trolleybus and VZ-DPPardubice-bus. Advert wraps take the type’s normal DPMP livery; plain white '
            'is a livery of its own. A requested object isn’t built yet.')
X['depot'] = 'One depot, Vozovna Dukla, for every trolleybus and bus.'

# the note of each line (its main card) and of each branch card
N = {
    '1': 'Every 12 min from Slovany in the peak, together with 1D: three departures an hour to Jesničánky (this line), two on to Dražkovice. One afternoon trip runs on to '
         'Mikulovice (14:06, back 14:36): not modelled, regional line 700 serves the village.',
    '2': 'Every 10 min from Polabiny in the peak, in turn to Zámeček (this line) and only to Pardubičky (2P), each every 20. Between 14:53 and 15:53 the real line sends two '
         'of three trips to Pardubičky.',
    '3': 'Every 15 min from Hlavní nádraží together with 3U: three departures an hour to Lázně Bohdaneč, točna (this line), one on to U Mlýnů. The two 15 m Škoda 28 Tr '
         '(406, 409) run here.',
    '4': 'Every 30 min to Globus. The real trips run there from 12:52 to 14:52 (back until 15:22); the later ones end at Polabiny, točna.',
    '5': 'Every 10 min in the peak, every 15 before and after it.',
    '7': 'Every 30 min to Rybitví, UMA točna. The real trips run there until 14:21 and at 16:51 and 17:21; the others end at Globus.',
    '11': 'Dubina – Polabiny – Globus without calling at Hlavní nádraží, about every 30 min. Four trips each way at the shift changes run on to Rybitví, UMA točna (from Dubina 14:00, '
          '14:25, 16:57 and 17:32): typed only to Globus, as 7 and 3 run to Rybitví.',
    '13': 'Every 10 min in the peak. Since 13 Dec 2026 it runs over the provisional Kapitána Bartoše bridge again (Hlavní nádraží – Polabiny, Lidická).',
    '17': 'About every 30 min in the peak. Real trips out run in turn via Globus and via Ohrazenice, škola; typed out via Globus and back via Ohrazenice and Globus, '
          'parkoviště, so every stop of the line has it.',
    '18': 'Hourly to Černá u Bohdanče; the trips on to Živanice are 18Z. Two school-day trips from Rybitví, Stavební škola (14:20, 15:08) are not modelled.',
    '21': 'Every 20 min round Polabiny, Sluneční – Hlavní nádraží – Masarykovo náměstí – Třída Míru and back.',
    '27': 'Every 30 min until 17:45, round Zdravotnická škola – Nemocnice – centre – Dukla and back another way. The trips at 17:05, 18:15 and 18:45 end at Dukla, točna: not modelled.',
    '30': 'Every 15 min from Hlavní nádraží: every 30 to Univerzita (this line), once an hour to Cihelna (30C) and once an hour via Staré Hradiště to Ohrazenice (30Oh).',
    '33': 'Every 30 min to Globus in the afternoon peak. Three school-day trips to Rybitví, Stavební škola (13:04, 13:50, 14:40) are not modelled.',
    '6': 'Every 10 min from Vápenka in the peak, in turn to Rosice (this line) and only to Hlavní nádraží (6H), each every 20. One trip runs on to Rybitví, zadní brána '
         '(13:27, back 14:14): not modelled. The trips out between 12:57 and 14:20 also stop at Polabiny, Okrajová.',
    '8': 'The trips between Dubina and Hlavní nádraží. With the loops 8S and 88 a bus leaves Dubina, Dubinská every 10 min, as really from 14:21 to 16:11.',
    '88': 'The loop of 8S run the other way: Závodiště – K Letišti – Popkovice – Svítkov – Závodiště, twice an hour.',
    '9': 'A bus leaves Hlavní nádraží about every 24 min, in turn to Hůrka (this line) and to Spojil (9S), each every 48. One evening trip runs to Sezemice (18:50, back '
         '19:21): not modelled, regional lines 603 and 610 serve the town.',
    '10': 'Every 30 min from Hlavní nádraží: at :22 to Ostřešany, točna (this line), at :52 in turn to Nemošice and to Ostřešany, park (10N).',
    '12': 'Three branches from Hlavní nádraží: Černá za Bory every 30 (this line), Mnětice every 60 (12M) and Úhřetice every 90 (12U). Typed with the stop at Drozdice, as '
          'the real 14:33 and 16:03; other trips skip it. Licensed as a trolleybus line, but run with buses.',
    '14': 'To the Staré Čívice industrial zone (Panasonic, Acurion, KYB). The real trips follow the shifts, five each way in the busiest two hours; here every 24. Some '
          'run via Svítkov, on the road of 8S, 88 and 15 (14:55 and 15:41 from Polabiny, 13:52 from Masarykovo náměstí, 14:16 and 16:11 from the zone).',
    '15': 'About every 35–40 min, here every 40. One trip each way uses Závodu míru instead of Hlavní nádraží (13:31 from Opočínek, 14:17 back).',
    '16': 'Four trips each way between 12:00 and 20:00, here every 120. Regional line 601 runs the same road to Dříteč.',
    '20': 'City-centre loop every 30 min from 6:43 to 14:43 (none at 11:43); it does not run in the afternoon peak.',
    '22': 'Hourly in the afternoon: four trips out, three back. It runs in the school year only (1 Sep – 30 Jun).',
    '23': 'Shift line to the Staré Čívice industrial zone, one bus at the real shift times. The trips at 13:16 and 13:40 from Polabiny have no slot: 14 leaves there at 13:12 '
          'and 13:36, and 23R and 25 run then too.',
    '24': 'About once an hour. The trips at 13:15 and 17:25 (back 13:41 and 18:24) end one stop short, at Starý Mateřov, točna; here every trip runs to Čepí.',
    '25': 'Shift line from Dubina to the Staré Čívice industrial zone round the centre: the two real trips each way of the afternoon.',
    '28': 'To Hostovice, here every 40 at both ends. Typed over the road of the real 14:11 and 14:52, by Zdravotnická škola and Staročernsko; some trips skip one or the other, '
          'and the 17:57 ends at Černá za Bory. The trips to Sezemice, Veská are 28V.',
    '90': 'Airport shuttle, 8 min, timed to the flights: Fridays and Sundays (Mondays only 21 Dec – 4 Jan), none on Tuesdays. Typed after Friday 18 Dec: one trip there for the '
          'departing flight and one back from the arriving one.',
}
s['branch_note'] = {
    '1D': 'The trips of line 1 that run on from Jesničánky to Dražkovice.',
    '2P': 'The trips of line 2 that end at Pardubičky, točna, two stops before Zámeček.',
    '3U': 'The hourly trip of line 3 that runs on to Lázně Bohdaneč, U Mlýnů.',
    '18Z': 'The trips of line 18 that run on to Živanice: three each way between 12:00 and 20:00, here every 90.',
    '30C': 'The trips of line 30 to Cihelna, hourly.',
    '30Oh': 'The trips of line 30 via Staré Hradiště to Ohrazenice, hourly.',
    '6H': 'The trips of line 6 that end at Hlavní nádraží. On the real :16, :36 and :56 back, a bus from Vápenka would miss its turn by a minute and the line would need 4 buses.',
    '8S': 'The trips of line 8 that run on from Hlavní nádraží round Závodiště – Svítkov – Popkovice – K Letišti – Závodiště and back to Dubina, twice an hour.',
    '9S': 'The trips of line 9 to Spojil.',
    '10N': 'The :52 trips of line 10: one bus runs in turn to Nemošice (even hours) and to Ostřešany, park (odd hours), as the real one does.',
    '12M': 'The trips of line 12 to Mnětice, hourly. Typed out over the direct road and back via ELDIS and Lipiny, as the real 15:50 and 16:22; other trips differ there.',
    '12U': 'The trips of line 12 via Tuněchody to Úhřetice, here every 90. The 14:02 ends at Tuněchody, kostel (back 14:35).',
    '23R': 'The express trip of the 14:00 shift change. It stops only at Závodiště and in the zone, on the way back also at Popkovice, hostinec.',
    '28V': 'The trips of line 28 via Dašice, Pod Dubem to Sezemice, Veská, most, here every 90.',
}
s['reference_patch'] = {'lines': {L: {'note': t} for L, t in N.items()}}
s['battery_sections'] = {
    '1': dict(section='Jesničánky – Dražkovice', detail='Slovany – Jesničánky is under the wire; the Dražkovice trips (1D) run on by battery.'),
    '17': dict(section='Semtín – Doubravice – Srch', detail='Hlavní nádraží – Globus – Semtín, or via Ohrazenice, škola, is under the wire; Doubravice and Srch are served by battery.'),
    '18': dict(section='Rybitví – Černá u Bohdanče – Živanice (not certain)', detail='A trolleybus line since 1 Sep 2026. Beyond Rybitví it probably runs by battery.'),
    '27': dict(section='Pardubičky – Zámeček – Zdravotnická škola (not certain)', detail='Under the wire in the city; the Zdravotnická škola end is probably served by battery.'),
    '30': dict(section='Univerzita – Cihelna – Staré Hradiště – Ohrazenice', detail='Under the wire only to Univerzita. Cihelna (30C) and Ohrazenice (30Oh) are served by battery.')}
s['reference_patch']['specials'] = [
    dict(title='Provisional Kapitána Bartoše bridge', lines=['2', '6', '13', '18', '21'], tag=['warn', 'until about 2028'], body=[
        'The old bridge over the Labe has been closed since February 2023. A provisional one, with trolley wire, opened on <b>1 Sep 2026</b>; the new bridge should open in spring 2028.',
        'Lines <b>2, 6, 18, 21</b> and, since <b>13 Dec 2026, 13</b> run over it. Line <b>7</b> still ends at Hlavní nádraží.']),
    dict(title='Line 23: express trips', lines=['23'], tag=['warn', 'express'], body=[
        'From the industrial zone at 14:14, 17:20 and 18:16 (the last runs on from Hlavní nádraží to Polabiny), stopping before Hlavní nádraží only at Popkovice, hostinec and '
        'Závodiště; to the zone at 13:28, stopping only at Závodiště. The other trips of 23 make every stop.']),
    dict(title='8 and 88: one loop, both directions', lines=['8', '88'], body=[
        'Both run Dubina – centre – Hlavní nádraží and then round Svítkov and Popkovice, 8 by Svítkov first, 88 by K Letišti first.']),
    dict(title='Line 22 waits for 12 and 28', lines=['22', '12', '28'], tag=['ok', 'connection'], body=[
        'In the morning only: the 7:10 from Nemošice waits at Pardubičky, točna until 7:23 and runs on to Dubina, sever.']),
    dict(title='Line 12: Úhřetice again', lines=['12'], tag=['ok', 'since 1 Nov 2026'], body=[
        'The road works in Tuněchody are over: 12 runs through to Úhřetice again (15:13, 16:38 and 18:27 from Hlavní nádraží).']),
]
json.dump(s, open(os.path.join(B, 'states', '2026-12-15.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('states/2026-12-15.json written; vehicles', VDAY)

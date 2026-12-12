"""states/2026-09-29.json -> states/2026-12-15.json: the DPMP timetable valid on Tue 15 Dec 2026, read on 11 Dec 2026 from the CIS JŘ
JDF exports of that day (cr-plan/data/raw/jdf/2026-12-11: JDF_mestske.zip has the trolleybus lines and 12, JDF_bus.zip the bus lines);
the vehicles stay those logged on Fri 25 Sep 2026 (no newer vehicle source).   python3 new_state_2026_12_15.py  (from scripts/)

What changed in the timetable (02_timetable.py on both states, trips compared):
- 13 is back over the provisional Kapitána Bartoše bridge (Masarykovo náměstí – Hlavní nádraží – Polabiny, Lidická) instead of the
  Bělehradská detour: new running times, Ohrazenice departures 3 min earlier (:05 instead of :08).
- 12 serves Úhřetice again (the Tuněchody works are over): the Tuněchody trips run on to Úhřetice; one Tuněchody trip is left (14:02).
- 90 (airport) has a winter timetable from 25 Oct: Fridays and Sundays, Mondays only 21 Dec - 4 Jan; nothing on Tuesdays. Fri 18 Dec.
- New stops on some trips: 6 Polabiny, Okrajová; 9 Sezemice, Počaply, Chalupy; 16 Ráby, Perníková chaloupka. Renamed: Staré Čívice, JTEKT
  -> Acurion; Černá za Bory, pošta -> STK; Černá za Bory, Dělnická -> ELDIS. 28's 6:31 runs to Hostovice instead of Úhřetice.
- Everything else (1, 3, 4, 5, 7, 8, 11, 15, 17, 18, 20-22, 24, 27, 30, 33, 88) has the same trips on both days.

What the rules of 11 Dec 2026 change in the model (nothing of Pardubice is built, so it is redesigned where a rule says so):
- Regular afternoon branches (3+ trips each way 13:00-19:00) and stops no modelled line serves get Simutrans lines: 3U (Lázně Bohdaneč,
  U Mlýnů), 30Oh (Ohrazenice), 12U (Úhřetice), 18Z (Živanice), 28V (Sezemice, Veská) and the
  10N circuit (Nemošice / Ostřešany, park, one bus in turn, as the real one). 4 Globus, 7 and 11 to Rybitví stay folded (reasons on the cards).
- 902 and 906 run on 15 Dec by the export (only the old sheet says they ended): modelled. Rybitví, Stavební škola (33, 18) is school days
  only: not modelled, as line 29. Every line is sized from its typed slots (size_from_pattern; 88 by hand).
- No every-1440 rows (max 480, both ends at one rate): 16, 22, 23, 24, 25 and 90 are hand-set.
- Switching / through buses: none regular in the afternoon. No Navaznosti in DPMP's JDF; the 25 Sep records show no car on two lines in
  the afternoon; FIFO chains of 8 + 88 hand over 3 times (8->88 13:06/13:23 and 14:59/15:01, 88->8 once), 23->25 once (15:28/15:38); the
  constant waits at hubs (30 :02 -> 18 :05, 3 :10 -> 30 :10, 4 :17 -> 5 :17) are pulses: each line leaves again on its own within 2-8 min.
"""
import json, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = json.load(open(os.path.join(B, 'states', '2026-09-29.json'), encoding='utf-8'))
s['network_date'] = '2026-12-15'
s['jdf'].update(export_date='2026-12-11', sources={'city': '../cr-plan/data/raw/jdf/2026-12-11/JDF_mestske.zip', 'bus': '../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip'})
s['service_date_overrides'] = {'90': '2026-12-18'}      # Friday: the first day 90 runs from the target date on (no Tuesday service)
s['line_t0'].pop('90', None); s['fit_windows'].pop('90', None)
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
ov = s['fit_overrides']

# ---- 13: back over the bridge, Ohrazenice departures 3 min earlier
ov['13|Ohrazenice, točna|Dubina, sever'] = dict(I=10, R=[5], first=845, last=995, how='override', note='Every 10, exact 14:05–16:35; every 15 from 16:46.')

# ---- branches by rule (3+ trips each way 13:00-19:00, or stops no modelled line serves)
s['branches_forced'] = {
    '3': [['Hlavní nádraží', 'Lázně Bohdaneč,U Mlýnů']],
    '30': [['Hlavní nádraží', 'Cihelna,točna'], ['Hlavní nádraží', 'Ohrazenice,točna']],
    '12': [['Hlavní nádraží', 'Mnětice'], ['Hlavní nádraží', 'Úhřetice']],
    '18': [['Hlavní nádraží', 'Živanice,Nerad']],
    '28': [['Závodu míru', 'Sezemice,Veská,most']],
}
s['branch_ids'].update({'3|Lázně Bohdaneč, U Mlýnů': '3U', '30|Ohrazenice, točna': '30Oh', '12|Úhřetice': '12U', '18|Živanice, Nerad': '18Z',
                        '28|Sezemice, Veská, most': '28V'})
s['circuits'] = [dict(line='10', id='10N', name='Hlavní nádraží – Nemošice, točna / Ostřešany, park', need=1, cycle=120,
                      how='one bus round both ends', legs=[['Hlavní nádraží', 'Nemošice, točna'], ['Nemošice, točna', 'Hlavní nádraží'],
                                                           ['Hlavní nádraží', 'Ostřešany, park'], ['Ostřešany, park', 'Hlavní nádraží']])]
HN = 'Hlavní nádraží'
def o(key, I, real, how='override', note='', first=None, last=None):
    ov[key] = dict(I=I, R=sorted({r % I for r in real}), first=first or min(real), last=last or max(real), how=how, note=note)
o('3U|Hlavní nádraží|Lázně Bohdaneč, U Mlýnů', 60, [837, 1017], note='Hourly, exact 13:57–16:57 (18:00 is 3 min later). One trolleybus runs the U Mlýnů trips all afternoon.')
o('3U|Lázně Bohdaneč, U Mlýnů|Hlavní nádraží', 60, [866, 1046], note='Hourly, exact 14:26–17:26 (13:16 and 18:28 are off the hour).')
ov['3|Hlavní nádraží|Lázně Bohdaneč, točna']['note'] = 'The line’s own trips (3 an hour, as at the other end). The hourly U Mlýnů trips (:57, back :26) are line 3U.'
o('30Oh|Hlavní nádraží|Ohrazenice, točna', 60, [910, 970], note='Hourly, exact 15:10–16:10; 13:40, 17:40 and 18:40 leave at :40.')
o('30Oh|Ohrazenice, točna|Hlavní nádraží', 60, [943, 1003], note='Hourly, exact 15:43–16:43; 13:13, 14:13 and 18:13 leave at :13.')
ov['30|Hlavní nádraží|Univerzita']['note'] = 'The line’s own trips only (every 30, as at the other end). The Ohrazenice trips (:10 in the peak) are line 30Oh.'
o('12U|Hlavní nádraží|Úhřetice', 90, [913, 1003], how='approx', note='Every 90: 15:13 exact, 16:43 for the real 16:38 (5 min later); 18:27 is 14 min after the 18:13 slot.')
o('12U|Úhřetice|Hlavní nádraží', 90, [946, 1036], note='Every 90, exact 15:46 and 17:16.')
o('12|Hlavní nádraží|Černá za Bory', 60, [963], note='Hourly at :03, the only Černá za Bory departure of the 16:00 hour (16:03), exact; 14:59 and 15:40 are off the hour, 16:38 is an Úhřetice trip (12U).')
o('12|Černá za Bory|Hlavní nádraží', 60, [936, 996], how='approx', note='Hourly at :36, as many as leave the other end: 15:36 exact, 16:36 for the real 16:41, so the 16:03 bus makes the 60-min round (16:10 is off the pattern).')
o('18Z|Hlavní nádraží|Živanice, Nerad', 96, [925, 1021], how='approx', note='Every 96: 15:25 exact, 17:01 for the real 17:05 (4 min earlier).')
o('18Z|Živanice, Nerad|Hlavní nádraží', 96, [967, 1063], how='approx', note='Every 96: 16:07 exact, 17:43 for the real 17:37 (6 min later).')
o('28V|Závodu míru|Sezemice, Veská, most', 96, [812, 908, 1004], how='approx', note='Every 96: 15:08 exact, 13:32 and 16:44 for the real 13:39 and 16:53 (7 and 9 min earlier).')
o('28V|Sezemice, Veská, most|Závodu míru', 96, [852, 948, 1044], how='approx', note='Every 96: 15:48 exact, 14:12 and 17:24 for the real 14:18 and 17:36 (6 and 12 min earlier).')
o('28|Závodu míru|Hostovice', 45, [888, 933, 978], how='approx', note='Every 45 at both ends: 14:48 and 15:33 exact, 16:18 for the real 16:20; the Veská trips are line 28V.')
o('28|Hostovice|Závodu míru', 45, [925, 970, 1015], how='approx', note='Every 45: 15:25 exact, 16:10 and 16:55 for the real 16:09 and 16:56.')
# 15 (trips as on 29 Sep): the 16:00 hour's own minutes (:02 :37 / :04 :45) made the buses wait up to 39 min (4 buses by the pattern
# against 2); the real line runs about every 36-40, so every 36 at both ends: 2 buses, as on the road
o('15|Opočínek|Hlavní nádraží', 36, [890, 926, 962, 998], how='approx', note='Every 36 at both ends: 14:50 and 16:02 exact, 15:26 and 16:38 for the real 15:25 and 16:37 (17:17 is 3 min after 17:14).')
o('15|Hlavní nádraží|Opočínek', 36, [892, 928, 964, 1000], how='approx', note='Every 36: 14:52 and 16:04 exact, 15:28 and 16:40 for the real 15:30 and 16:45.')
o('10N|Hlavní nádraží|Nemošice, točna', 120, [892, 1012], note='Every 120 in the even hours, exact 14:52 and 16:52 (13:52 and 18:23 are off the pattern).')
o('10N|Nemošice, točna|Hlavní nádraží', 120, [921, 1041], note='Every 120, exact 15:21 and 17:21.')
o('10N|Hlavní nádraží|Ostřešany, park', 120, [952, 1072], note='Every 120 in the odd hours, exact 15:52 and 17:52.')
o('10N|Ostřešany, park|Hlavní nádraží', 120, [980, 1100], how='approx', note='Every 120: 16:20 exact, 18:20 for the real 18:19.')
ov['10|Hlavní nádraží|Ostřešany, točna']['note'] = 'The line’s own trips only (hourly, as at the other end). The :52 trips to Nemošice and Ostřešany, park are line 10N.'
ov['6H|Hlavní nádraží|Vápenka'].update(R=[17], note='Every 20 at :17, 1 min after the real :16 :36 :56, so a bus from Vápenka arriving at :35 leaves after the 2-min turn. Every 30 from 16:38.')
o('8S|Dubina, Dubinská|Dubina, Dubinská', 60, [871, 891, 931, 951], note='Two loops an hour at :31 and :51, exact 14:31–15:51 (the longest exact stretch); 16:21, 16:31 and 17:08 are off the pattern.')
# ---- 902 and 906: in the CIS JŘ timetable valid on 15 Dec (versions 2026-2035); only the old sheet says they ended on 31 Aug 2026
s['groups']['bus'] += ['902', '906']
for L in ('902', '906'): s['left_out'].pop(L, None)
o('902|Hlavní nádraží|Hlavní nádraží', 8, [870, 990], note='Every 8, exact 14:30–16:30; then every 10 until 16:50 and every 15.')
o('906|Hlavní nádraží|Rosice, točna', 30, [865, 955], note='Every 30, exact 14:25–15:55, the last departure (the line ends at 16:06).')
o('906|Rosice, točna|Hlavní nádraží', 30, [880, 940], note='Every 30, exact 14:40–15:40.')
s['short_text']['902'] = s['short_text']['906'] = 'The line has no vehicle record; the designed buses are free 12 m buses of DPMP’s usual types.'

# ---- thin lines: no every 1440 (max 480), one slot pair at both ends, one bus
o('16|Hlavní nádraží|Dříteč', 180, [850, 1030], how='approx', note='Every 180: 17:10 exact, 14:10 for the real 14:04. The other trips of the day (5:55, 8:29, 12:00, 19:25) are off the pattern.')
o('16|Dříteč|Hlavní nádraží', 180, [880, 1060], how='approx', note='Every 180: 17:40 exact, 14:40 for the real 14:37.')
o('22|Závodu míru|Nemošice, točna', 60, [804, 984], note='Hourly, exact 13:24–16:24 (the school-year afternoon service).')
o('22|Nemošice, točna|Závodu míru', 60, [830, 950], note='Hourly, exact 13:50–15:50.')
o('23|Hlavní nádraží|Staré Čívice, Průmyslová zóna', 480, [808], note='Every 480 at 13:28, exact, with 21:28 and 5:28 (real 5:55); 17:55 is off the pattern.')
o('23|Staré Čívice, Průmyslová zóna|Hlavní nádraží', 480, [854], note='Every 480 at 14:14, exact, with 22:14 and 6:14 (real 6:15); 17:20 is off the pattern. The Polabiny trips are not modelled.')
o('24|Hlavní nádraží|Čepí, prodejna', 60, [865, 985], how='approx', note='Hourly at :25: 16:25 exact, within 5 min of the real 14:30 and 15:20.')
o('24|Čepí, prodejna|Hlavní nádraží', 60, [893, 1013], how='approx', note='Hourly at :53: 16:53 exact, within 6 min of the real 14:57 and 15:47.')
o('25|Dubina, sever|Staré Čívice, Průmyslová zóna', 480, [815], note='Every 480 at 13:35, exact (21:35 for the real 21:15); 13:00 is off the pattern.')
o('25|Staré Čívice, Průmyslová zóna|Dubina, sever', 480, [855], note='Every 480 at 14:15, exact (22:15 for the real 22:23); 15:38 is off the pattern.')
o('90|Hlavní nádraží|Letiště terminál', 480, [955], note='Fridays: every 480 at 15:55, exact (7:55 for the real 8:30); the second departure for the same flight, 16:25, is off the pattern.')
o('90|Letiště terminál|Hlavní nádraží', 480, [1080], note='Every 480 at 18:00, exact (10:00 for the real 10:35); 18:30 is off the pattern.')


s['size_from_pattern'] = True
s['need_overrides'] = {'88': [1, 'by the typed slots: one loop an hour, round 60 min (the second bus on the road at 16:xx runs the 15:21 trip to Dubina, točna, not modelled)']}
# the two 15 m Škoda 28 Tr (406, 409) on line 3, the busiest of its kurzy (the longest vehicles on the busiest line)
s['pin_units'] = {'3': ['406', '409']}

# off the wire (battery sections of 18 and 30, as on 29 Sep): the new branch lines take battery cars only
s['battery_required']['18Z'] = 'beyond Rybitví to Černá u Bohdanče and Živanice is off the wire (inferred)'
s['battery_required']['30Oh'] = 'beyond U Josefa to Staré Hradiště and Ohrazenice is off the wire'

# 18 has no record since it became a trolleybus line (1 Sep); line 30 logged 7 battery trolleybuses on 25 Sep for 3 needed. As 33 runs on
# line 3's kurzy, 18 and 18Z take 30's logged surplus instead of designed cars (a choice; no record names the line those kurzy ran)
s['records_of']['18'] = '30'
s['pool_text']['18'] = ('No record of line 18 exists since it became a trolleybus line on 1 Sep 2026, while line 30 logged 7 battery trolleybuses on '
                        '25 Sep against a need of 3. So 18 and 18Z take 30’s logged trolleybuses left over once 30, 30C and 30Oh have theirs; '
                        'which 30 kurz runs 18 is a choice.')
s['short_text'].pop('18', None); s['short_text'].pop('18Z', None)

# ---- texts (sheet wording: short; the record is in the README and this script)
X = s['texts']
X['lede'] = ('Every DPMP trolleybus and bus line in the afternoon peak, on the timetable of Tue 15 Dec 2026, with the vehicles logged on '
             'Fri 25 Sep 2026 (no later vehicle records). Each line has its Simutrans schedule and each vehicle its pak128 object.')
X['network'] = ('All DPMP day lines with afternoon service: the trip patterns starting 15:00–17:59. Line 20 (ends 14:43) is shown at 6:30–9:29; '
                'airport line 90 (Fridays and Sundays, no service on Tuesdays) at its trips of Fri 18 Dec. “Leaves at”: the minutes in 16:00–16:59. '
                'School-day trips run; depot runs are left out.')
X['network_after'] = ('The terminus pair with the most trips is the Simutrans line. Another pair is a line of its own with at least 6 trips in 15:00–17:59 '
                      '(3 for a loop) and a departure in the 16:00 hour, or 3 trips each way in 13:00–19:00, or stops no other line serves. '
                      'Everything else is merged into the line leaving the same terminus; each card says what.')
X['schedule'] = ('<b>Typing the values.</b> Scheduling tab of the stop entry each vehicle leaves from, calendar on; Leave up to stays automatic. '
                 'Offset counts from 01:00, as the fork does. <b>Every DPMP terminus is a loop or turning point, so every departure is set 1 min early</b>: '
                 'Offset and Also at are the real minute − 1, with the real time underneath. Each branch is its own line. A row with a note is set by hand.')
X['schedule_after'] = ('Vehicles needed at 16:00: one vehicle followed round the line from about 16:00, with at least 3 min at each end or the timetable’s '
                       'faster turn. A DPMP line never gets fewer than the most of its trips on the road at once in 16:00–16:59; the extra goes to its main line. '
                       'Lines set by hand say how one bus follows the typed slots.')
X['stops'] = ('Every stop served by a modelled trip in 15:00–17:59 (line 20: 6:30–9:29), with the trips towards each destination in those three hours. '
              'Depot runs are left out.')
X['termini'] = 'Stops where trips start in 15:00–17:59 (line 20: 6:30–9:29), busiest first, with every departure by line and the trips that end there.'
s['short_text']['90'] = ('The airport line runs on Fridays and Sundays (no service on Tuesdays); the designed bus is from its September records.')

# ---- the shared reference text (assets/reference.json) as of 15 Dec
s['reference_patch'] = {'lines': {
    '10': {'note': 'Hourly from Hlavní nádraží at :22 to Ostřešany, točna; one bus runs the :52 trips, to Nemošice in the even hours and to '
                   'Ostřešany, park in the odd ones. Some trips detour via Dukla, u náměstí and Dukla, kulturní dům.'},
    '12': {'note': 'A branching suburban line: about every 20 min from Hlavní nádraží, spread over Černá za Bory, Mnětice and Úhřetice (via '
                   'Tuněchody, served again since the road works ended). Some trips also serve Drozdice, Zdravotnická škola or the Lipiny / '
                   'ELDIS / Řempo loop. Licensed as a trolleybus line; buses run it in the day.'},
    '13': {'note': 'Every 10 min, the second 10-min trunk line. Since 13 Dec 2026 it runs over the provisional Kapitána Bartoše bridge again: '
                   'Dubina – centre – Hlavní nádraží – Polabiny, Lidická – Ohrazenice, instead of the Bělehradská detour.'},
    '21': {'note': 'Trolleybus line from 1 Sep 2026, every 20 min: Polabiny, Sluneční – Hlavní nádraží – Masarykovo náměstí – Třída Míru and back.'},
    '28': {'note': 'About every 30–45 min, spread over Hostovice (via Žižín, some via Staročernsko or Zdravotnická škola), Černá za Bory and '
                   'Sezemice, Veská, most (via Dašice, Pod Dubem; one bus all afternoon, line 28V).'},
    '90': {'note': 'Non-stop airport shuttle, 8 min each way, tied to flights (it waits for delayed ones). Winter timetable from 25 Oct 2026: '
                   'Fridays 8:30, 9:00, 15:55 and 16:25 to the airport, 10:35, 11:05, 18:00 and 18:30 back; Sundays in the morning; Mondays '
                   'only 21 Dec – 4 Jan. No service on Tuesdays: the sheet uses Friday 18 Dec.'},
}}
REF0 = json.load(open(os.path.join(B, 'assets', 'reference.json'), encoding='utf-8'))['lines']
add = lambda L, t: s['reference_patch']['lines'].setdefault(L, {}).update(note=(s['reference_patch']['lines'].get(L, {}).get('note') or REF0[L]['note']) + ' ' + t)
s['reference_patch']['lines']['3'] = {'note': 'Every 15 min from Hlavní nádraží. The hourly trips to Lázně Bohdaneč, U Mlýnů (via Na Pískách, under new wire since '
                                      '1 Sep 2026) are line 3U, one trolleybus. The two 15 m three-axle Škoda 28 Tr (406, 409) run on 3.'}
s['reference_patch']['lines']['7'] = {'note': 'Every 30 min. Until 14:21 from Hlavní nádraží, and at 16:51 and 17:21, trips run on from Globus to Rybitví, UMA točna. '
                                      'They replace the Globus trips rather than run beside them, so they are not a line of their own; their stops are on 3 and 18. Still ends at Hlavní nádraží.'}
s['reference_patch']['lines']['11'] = {'note': 'A tangential line: Dubina – Krajský úřad – Polabiny – Globus, bypassing Hlavní nádraží, about every 30 min. Four trips each '
                                       'way at the shift changes run on to Rybitví, UMA točna (from Dubina 14:00, 14:25, 16:57, 17:32): not modelled, no repeating '
                                       'pattern; their stops are on 3 and 18 (see Not modelled).'}
s['reference_patch']['lines']['18'] = {'note': 'Hourly to Černá u Bohdanče. The Živanice trips are line 18Z. '
                                       'The school-day trips from Rybitví, Stavební škola (14:20, 15:08) are not modelled.'}
s['reference_patch']['lines']['33'] = {'note': 'Every 30 min to Globus (:18, :48), fully wired. The school-day trips to Rybitví, Stavební škola (13:04–15:05) are not modelled.'}
add('1', 'The afternoon Mikulovice trip (14:06, back 14:36) is not modelled.')
add('4', 'Those Globus trips replace the Polabiny trips rather than run beside them, so they are not a line of their own; their stops are on 7, 11, 17 and 33.')
add('6', 'One trip runs on to Rybitví, zadní brána (13:27, back 14:14): not modelled.')
add('9', 'The 18:50 Sezemice trip is not modelled.')
add('17', 'The Simutrans line takes the variants of its typed minutes: out via Globus, back with Globus, parkoviště (on no other line). Every stop of the line is on it.')
add('23', 'The Simutrans line runs the express trips at its typed minutes (13:28 out, 14:14 back). The all-stops and Polabiny trips are not modelled; their stops are on 14, 25, 4, 7 and 8S.')
add('24', 'The Starý Mateřov trips (13:15, 17:25) are not modelled; every stop is on the Čepí route.')
add('28', 'The Černá za Bory trips (13:14, 17:57) are not modelled; their stops are on 12.')
s['reference_patch']['lines']['14'] = {'note': 'Serves the Staré Čívice industrial zone (Panasonic, Acurion, KYB). About every 30 min, not on a clock pattern, timed to shift '
                                       'changes. Some trips run via Svítkov or end at K Polabinám; their stops are on 15, 8S, 88 and 20.'}
s['reference_patch']['lines']['902'] = {'note': 'A loop Hlavní nádraží – Polabiny, Lidická – Karla Šípka – Polabiny, točna – Hlavní nádraží, every 8–15 min. It was a bridge '
                                        'replacement line; it is in the timetable valid on 15 Dec 2026.'}
s['reference_patch']['lines']['906'] = {'note': 'Hlavní nádraží – Polabiny – Kréta – Rosice, every 30 min until 16:06. A bridge replacement line, in the timetable valid on 15 Dec 2026.'}
s['battery_sections']['18']['detail'] = ('Since 1 Sep 2026 line 18 is a trolleybus line over the provisional Kapitána Bartoše bridge; the trips to Rybitví, Černá u Bohdanče '
                                         'and Živanice run beyond the wire on batteries (inferred). Simutrans lines 18 and 18Z take battery cars.')
s['battery_sections']['30']['detail'] = ('Wired only as far as Studentská / U Josefa (the Univerzita trips stay under the wire); Cihelna and the Ohrazenice trips via '
                                         'Staré Hradiště run on batteries. Simutrans lines 30C (Cihelna) and 30Oh (Ohrazenice) take battery cars.')
s['pool_text']['33'] = ('No record of line 33 exists since 2020: its cars are logged under line 3. 33 takes its need from line 3’s kurzy left over once 3 and 3U '
                        'have theirs; which kurz runs 33 is a choice.')
s['pool_text']['88'] = ('Lines 8 and 88 run as a pair (the Svítkov loop in opposite directions), and no record of 88 exists since March 2024: its cars are logged '
                        'under line 8. 88 takes line 8’s kurzy left over once 8 and 8S have theirs; on 25 Sep none were left, so its bus is designed from line 8’s history.')
REFS = json.load(open(os.path.join(B, 'assets', 'reference.json'), encoding='utf-8'))['specials']
sp = []
for x in REFS:
    x = json.loads(json.dumps(x))
    if x['title'].startswith('Most Kapitána Bartoše'):
        x['title'] = 'Most Kapitána Bartoše: provisional bridge'
        x['body'] = ['The old Labe bridge in Kapitána Bartoše street closed to buses and trolleybuses on 6 Feb 2023. A provisional bridge, with trolley wire, '
                     'opened on <b>1 Sep 2026</b>; the new bridge should open in <b>spring 2028</b>.',
                     'On the provisional bridge: lines <b>2, 6, 18</b>, night line 98 and, <b>from 13 Dec 2026, line 13</b> (back from its Bělehradská '
                     'detour, now via Hlavní nádraží). <b>Line 21</b> still runs. Line 7 still ends at Hlavní nádraží.']
    elif x['title'].startswith('Line 12: Tuněchody'):
        x['title'] = 'Line 12: Úhřetice again'
        x['body'] = ['The Tuněchody road works are over: line 12 runs to Úhřetice via Tuněchody again (15:13, 16:38 and 18:27 from Hlavní nádraží), '
                     'and one afternoon trip ends at Tuněchody, kostel (14:02). Line 28’s school-day morning trip goes to Hostovice instead.']
        x['tag'] = ['ok', 'from 13 Dec 2026']
    elif x['title'].startswith('Line 23 express'):
        x['body'] = [b.replace('Panasonic, JTEKT and KYB', 'Panasonic, Acurion and KYB') for b in x['body']]
    elif x['title'].startswith('Lines left out'):
        x['body'] = ['<b>29</b>: school line, one morning trip and one afternoon trip, school days only.',
                     '<b>98, 99</b>: night lines (about 0:00–4:30) from Dukla depot.', '<b>910</b>: non-public service for Škola Svítání, school days only.']
        x['lines'] = ['29', '98', '99', '910']
    elif x['title'].startswith('Short-term closures'):
        x['body'] = ['Short-term closures are ignored: the sheet follows the timetable valid on 15 Dec 2026 as published in CIS JŘ.']
        x['lines'] = []
    sp.append(x)
s['reference_patch']['specials'] = sp
json.dump(s, open(os.path.join(B, 'states', '2026-12-15.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('states/2026-12-15.json written')

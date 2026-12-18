"""states/2026-09-29.json -> states/2026-12-15.json: the Brno trolleybuses on the timetable of Tue 15 Dec 2026, vehicles still those
of Fri 25 Sep 2026 (no newer records read).   python3 new_state_2026_12_15.py   (from scripts/), then, for the new state only:
python3 03_timetable.py --state 2026-12-15 && python3 04_fleet.py --state 2026-12-15 && python3 05_render.py --state 2026-12-15

Timetable (read 18 Dec 2026): the CIS JŘ export of 11 Dec has no DPMB trolleybus version valid on 15 Dec (all end on 12 Dec). The IDS
JMK feed of 18 Dec has the timetable from 13 Dec but no trips.txt; ../../brno/scripts/gtfs_workday.py makes its workday trips into
../brno/data/raw/gtfs/2026-12-18-workday/gtfs.zip. Compared with the 28 Sep feed (Fri 2 Oct, the published sheet) and the last JDF
versions (Tue 8 Dec), 13:00-19:00:
- 30 is back on its regular route by 18 Dec (the CIS JŘ versions end on 12 Dec): Černého - Klarisky / Sadová via Lísky and Podveská (1 Sep - 12 Dec it was diverted via
  Branka, Vozovna Komín and Hlavní, the route of the 29 Sep sheet), Černého departures 2 min later (:10 to Klarisky, :03 to Sadová),
  shorter running times. Its garage runs start and end at Hlavní.
- 25 and 27 stop at Mutěnická towards Jírova (in the JDF versions too, not in the 28 Sep feed); times unchanged.
- Every other line has the same afternoon trips (21, 31, 33 and 34 differ only in early or late trips).

Design (no Brno trolleybus line is built in the game, so the rules of 11-18 Dec 2026 apply in full; review fixes of 18 Dec included):
- Every line is sized from its typed slots (03_timetable.py size_from_pattern): real running times, the terminus's own shorter turn where
  the timetable shows one but never under the game's 2-min minimum, except where the 28 Sep vehicle blocks show the same trolleybus going on
  (30S at Sadová, `through`); empty runs (`links`) only where the next entry starts at another stop. Counts: counts_2026_12_15.py.
- 33: the national timetable's 6 an hour each way (the designed :12 return of 29 Sep was a ghost slot). The one-way 14:34 to Slatina,
  sídliště (trolleybus licence 737033, trip 1118) is off the pattern. The ten one-way trips 14:54-17:55 (:14 / :34 / :54) are run by bus
  (CIS JŘ bus licence 738033, vehicle type A; the 25 Sep records show only trolleybuses on 33's kurzy): 33B on the Brno buses page.
- 34 on its busiest two hours, every 10; 36 with Česká on the hours of Komín's fit (every 30, :06 :13 :25).
- Pools (switching joins, no through link in the blocks): 25 + 26 and 35 + 38 + 39 stay one line each (fewer vehicles joined; the notes
  give both counts).
"""
import json, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = json.load(open(os.path.join(B, 'states', '2026-09-29.json'), encoding='utf-8'))
s.update(gtfs_date='2026-12-18-workday', service_date='20261215', title='Brno trolleybuses, timetable of 15 Dec 2026',
         output=os.path.join('pipeline', 'brno-trolleybus', 'data', 'derived', '2026-12-15', 'Brno trolleybuses 15 Dec.html'),
         size_from_pattern=True, min_turn=2)
s.pop('artifact', None)
SL = {x['id']: x for x in s['simutrans_lines']}

# 30: back on its route; 30S at Sadová at the real 0-min turn (the 28 Sep blocks run every Černého - Sadová - Černého round as one vehicle)
SL['30K']['note'] = ('Both 30 branches are back on their route via Lísky and Podveská (diverted via Branka, Vozovna Komín and Hlavní '
                     '1 Sep – 12 Dec) and leave Černého 2 min later.')
SL['30S']['through'] = ['Sadová']
SL['30S']['note'] = ('At Sadová the trolleybus runs straight on: on 15 Dec the timetable still turns it in the same minute, and the IDS JMK '
                     'vehicle blocks of 28 Sep (the diverted timetable of then; the December feed has no blocks) ran every afternoon Černého – '
                     'Sadová – Černého round as one trolleybus. Sized at that turn.')
s['splits_text']['30'] = ('Line 30 has two branches from Černého, to Klarisky and to Sadová, each every 15 min. The timetable turns every car back '
                          'onto its own branch at Černého. The records carry only odd kurzy (1–29) and don’t say which branch each kurz ran. '
                          'Kurzy 1–13 go to Klarisky and 15–27 to Sadová, 7 each. By the typed slots Klarisky needs {n30K} and Sadová {n30S}; '
                          'the surplus is marked not needed. This split is a choice.')
# 34: its own busiest two hours (14:38-16:37) run every 10: approximate (4 slots with no trip, 3 up to 2 min off)
s['fit']['overrides']['34|34|Česká|Vychodilova'] = dict(I=10, R=[8], first=878, last=988, no_trip=[908], off=[988],
    approx='every 10 at :08; 15:08 has no trip, 16:28 is 2 min before the real 16:30 (largest miss 2 min); exact 15:18–16:18')
s['fit']['overrides']['34|34|Vychodilova|Česká'] = dict(I=10, R=[0], first=880, last=990, no_trip=[890, 920, 980], off=[880, 970],
    approx='every 10 at :00; 14:50, 15:20 and 16:20 have no trip, 14:40 and 16:10 are 2 min before the real 14:42 and 16:12 (largest miss 2 min); exact 15:30–16:00')
SL['34']['note'] = ('Typed on the line’s busiest two hours (14:38–16:37), every 10, approximate: four slots have no trip (Česká 15:08, '
                    'Vychodilova 14:50, 15:20, 16:20) and three are 2 min before the real trip. From 16:18 the line runs 4 an hour, exactly '
                    'every 30 at :00 and :18 from Česká (16:18–18:00), which needs 3 (on To check).')
s['fit']['overrides']['36|36|Česká|Komín, sídliště'] = dict(I=30, R=[6, 13, 25], first=985, last=1075)
SL['36']['note'] = ('Česká is set every 30 at :06, :13 and :25 (exact 16:25–17:55), the hours of Komín’s :10, :17 and :29 (15:59–17:40). '
                    'Before 16:14 both ends run every 10.')
SL['31']['note'] = ('At Šlapanice, Kalvodova the timetable turns in 1 min and no vehicle block shows the same trolleybus going on. With the '
                    'game’s 2-min turn the line needs {n31}, so the CNG bus 7010 that ran 31/7 counts; {n31r} would do at the 1-min turn.')

# 33: no designed slot; 6 an hour each way as the national timetable. The one-way :14/:34/:54 trips are buses (licence 738033): Brno buses, 33B
SL['33'].pop('designed_slots', None)
s['fit']['overrides']['33|33|Hlavní nádraží|Slatina, sídliště'] = dict(I=20, R=[1, 7], first=867, last=1067)
SL['33']['note'] = ('6 an hour each way, as in the national timetable: Hlavní nádraží :01 :07 :21 :27 :41 :47, Slatina, sídliště :05 :18 :25 '
                    ':38 :45 :58. The 14:34 to Slatina, sídliště is a one-way trolleybus trip, off the pattern. The buses 14:54–17:55 (ten trips, '
                    ':14 :34 :54) are on the Brno buses page, card 33B.')

# pools: joined against apart (the 18 Dec 2026 rule for switching joins)
SL['25+26']['pool_text'] = ('DPMB runs 25 and 26 as one circulation, and 25 kurzy work every 26 trip: jrbrno.cz publishes a combined 25 + 26 '
                            'timetable, and bmhd.cz files weekday 26 cars under 25. The five 25 legs run every 20 min and 26 leaves Štefánikova '
                            'čtvrť every 10, so one Simutrans line reproduces it exactly.')
SL['25+26']['note'] += (' Joined against apart: 25 brings 3 trolleybuses an hour to Štefánikova čtvrť and has no departure there, and 26 sends '
                        '6 an hour to Kamenný vrch and brings 3 back. Joined, every real trip is typed and the only empty move is the 5 min from '
                        'Kamenný vrch to Nemocnice Bohunice: {n2526} trolleybuses. Apart, with empty runs Štefánikova čtvrť – Nemocnice Bohunice '
                        'and Kamenný vrch – Štefánikova čtvrť (timed as the trips the other way), 25 would need {a25} and 26 {a26}: {a2526}. The '
                        'timetable turns in 1 min at Nemocnice Bohunice (from Jírova) and in the same minute at Pálavské náměstí, with no vehicle '
                        'block to show the same trolleybus going on; with the game’s 2-min turn the line needs {n2526}, {n2526r} at the timetable’s turns.')
SL['35+38+39']['note'] += (' Joined it needs {n353839} trolleybuses; apart 35, 38 and 39 would need {a35} (with the game’s 2-min turn: no vehicle block '
                           'shows a 0-min turn at Preslova or Barvičova; at the timetable’s turns {n353839r} against {a35r}). At Mendlovo náměstí one '
                           'trolleybus goes on from 35 to 37 once a day (17:38 → 17:41, a through trip of 28 Sep): not modelled.')
SL['37J']['note'] = ('At Mendlovo náměstí one trolleybus comes in as 35 from Barvičova (17:38) and goes on as 37 to Jírovcova (17:41), once a day '
                     '(a through trip of the IDS JMK timetable of 28 Sep): not modelled.')

s['splits_text']['37'] = ('Line 37 has two branches from Mendlovo náměstí: to Nemocnice Bohunice via Kamenný vrch, and to Jírovcova, each every 15 min. '
                          'By the typed slots Nemocnice Bohunice needs 4 cars and Jírovcova 3, and 10 were out. The records don’t name the branch, so '
                          'the four afternoon-only kurzy (10–13) go to Jírovcova and the other six to Nemocnice Bohunice; the surplus is marked not '
                          'needed. This split is a choice.')
NUM = json.load(open(os.path.join(B, 'scripts', 'new_state_2026_12_15_counts.json'), encoding='utf-8')) if os.path.exists(os.path.join(B, 'scripts', 'new_state_2026_12_15_counts.json')) else {}
class _D(dict):
    def __missing__(self, k): return '?'
for sl in s['simutrans_lines']:
    for k in ('note', 'pool_text'):
        if sl.get(k): sl[k] = sl[k].format_map(_D(NUM))
s['splits_text']['30'] = s['splits_text']['30'].format_map(_D(NUM))
X = s['texts']
X['eyebrow'] = 'DPMB trolleybuses · afternoon peak · timetable of 15 Dec 2026'
X['lede'] = ('Brno trolleybuses on the timetable of Tue 15 Dec 2026, with the trolleybuses DPMB ran in the afternoon peak of Fri 25 Sep '
             '(no later records).')
json.dump(s, open(os.path.join(B, 'states', '2026-12-15.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote states/2026-12-15.json')

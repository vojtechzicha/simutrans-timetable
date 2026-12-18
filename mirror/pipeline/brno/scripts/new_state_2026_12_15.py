"""states/from-2026-09-29.json -> states/2026-12-15.json: the Brno trams on the timetable of Tue 15 Dec 2026, vehicles still those
of Fri 25 Sep 2026 (no newer records read).   python3 new_state_2026_12_15.py   (from scripts/), then, for the new state only:
python3 03_timetable.py --state 2026-12-15 && python3 04_fleet.py --state 2026-12-15 && python3 05_render.py --state 2026-12-15
(not run.py: it re-runs 02_parse and the compare_with state, which rewrites the old states' derived files).

Where the timetable of 15 Dec comes from (read 18 Dec 2026):
- The CIS JŘ export of 11 Dec 2026 (cr-plan/data/raw/jdf/2026-12-11/JDF_mestske.zip) has DPMB's tram timetables only up to 12 Dec. The
  only versions valid on 15 Dec are the Christmas ones of 27 Nov - 23 Dec: 4 and 9 diverted for the Christmas markets (4 via Nové sady
  and Šilingrovo náměstí instead of Česká - Náměstí Svobody - Zelný trh, 9 via Malinovského náměstí, retimed) and line 000, the retro tram.
- The IDS JMK GTFS of 18 Dec 2026 (data/raw/gtfs/2026-12-18) carries the timetable from 13 Dec but has no trips.txt; gtfs_workday.py
  makes its workday trips into data/raw/gtfs/2026-12-18-workday/gtfs.zip (DPMB trip numbers 1000-1999, the regular variant of 4 and 9).
- Compared trip by trip (first and last stop, departure, arrival), 13:00-19:00: the 28 Sep feed on Fri 2 Oct (the published sheet),
  the last JDF version on Tue 8 Dec and the 18 Dec feed have the same trips on all 11 lines (4 and 9: the regular timetable; the
  diversion is temporary, so it is not modelled). Outside the afternoon, one 10 trip (4:22 from ARENA BRNO) now starts at Česká.
So nothing a tram card types changes. The fits, needs and vehicles are re-run on the 18 Dec workday trips to prove it.
"""
import json, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = json.load(open(os.path.join(B, 'states', 'from-2026-09-29.json'), encoding='utf-8'))
s.update(gtfs_date='2026-12-18-workday', service_date='20261215', compare_with='from-2026-09-29',
         title='Brno trams, timetable of 15 Dec 2026',
         output=os.path.join('pipeline', 'brno', 'data', 'derived', '2026-12-15', 'Brno trams 15 Dec.html'))
s.pop('artifact', None)
s['status'] = {}; s['line_notes'] = {}
X = s['texts']
X.update(eyebrow='Brno · tramvaje · DPMB · jízdní řád od 13. 12. 2026 · odpolední špička',
         lede='Brno trams on the timetable of Tue 15 Dec 2026, with the trams that ran on Fri 25 Sep 2026 (no later records).',
         nav_network='Network on 15 Dec', network_heading='Network on 15 Dec 2026',
         network_intro='Weekday timetable from 13 Dec 2026 (IDS JMK feed of 18 Dec, workday trips); the same trips as from 29 Sep.',
         termini_intro='Track count, layout and departures 16:00–16:59 at each terminus.',
         changes_why={}, changes_route='')
# the record of this state (not rendered): where the timetable comes from
X['method_state'] = ('<p><b>15 Dec 2026.</b> No CIS JŘ version of DPMB’s tram lines is valid on 15 Dec except the Christmas diversions of 4 and 9 '
                     '(27 Nov – 23 Dec, not modelled: temporary). The IDS JMK feed of 18 Dec, read for its workday trips, has the same afternoon '
                     'trips as the sheet of 29 Sep on every line.</p>')
json.dump(s, open(os.path.join(B, 'states', '2026-12-15.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote states/2026-12-15.json')

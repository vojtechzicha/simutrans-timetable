"""states/2026-12-15.json -> states/2027-01-12.json: the Brno trams on the timetable of Tue 12 Jan 2027 (IDS JMK feed of 30 Dec 2026, data/raw/gtfs/2026-12-30), vehicles
still those of Fri 25 Sep 2026.   python3 new_state_2027_01_12.py   (from scripts/), then for the new state only: 03_timetable.py, 04_fleet.py, 05_render.py --state 2027-01-12
What changed (compared trip by trip, the same on 5, 12 and 26 January, 16 February and 16 March, so it lasts):
- 12: every 5 min in the peak at :02 :07 ... at both ends (14:57-16:22) instead of the 5, 5, 4 min cycle.
- 1: leaves Ecerova a minute earlier (:00 :05 ...); Recovice as before.
- 10: the five trips Technologicky park - Konecneho namesti - Novolisenska before the peak are fewer; 8: four trips to the Medlanky garage gone; 6 runs shorter from February, the peak every 5 stays. No typed value of 2-10 changes."""
import json, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = json.load(open(os.path.join(B, 'states', '2026-12-15.json'), encoding='utf-8'))
s.update(gtfs_date='2026-12-30', service_date='20270112', compare_with='2026-12-15', title='Brno trams, timetable of 12 Jan 2027',
         output=os.path.join('pipeline', 'brno', 'data', 'derived', '2027-01-12', 'Brno trams 12 Jan.html'))
s['fleet'].setdefault('need_overrides', {})['1'] = 22      # 21 would leave one minute for both turns of the round; the game needs two at each
s['fit'].pop('any_interval_lines')      # only 12 needed it (every 14)
next(x for x in s['simutrans_lines'] if x['id'] == '12')['note'] = ''
X = s['texts']; X.update(eyebrow='Brno · tramvaje · DPMB · jízdní řád od ledna 2027 · odpolední špička', lede='Brno trams on the timetable of Tue 12 Jan 2027, with the trams that ran on Fri 25 Sep 2026.', nav_network='Network on 12 Jan', network_heading='Network on 12 Jan 2027', network_intro='Weekday timetable of January 2027 (IDS JMK feed of 30 Dec 2026).')
json.dump(s, open(os.path.join(B, 'states', '2027-01-12.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('written')

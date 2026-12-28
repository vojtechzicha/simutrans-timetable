"""The changes of 4 January 2027 that the export of 22 Dec 2026 does not hold yet (registers/PLK/2026-12-22/works_2027.md, part 1c), put into derived/trips.json after 02_timetable:
975 trip 12 leaves Kašperské Hory at 14:18, two minutes earlier all the way. (424 trip 32 goes by Prokopova at the same times: it runs after 20:00 and no row takes its road.)
Safe to run twice; a trip that already has the change is left alone.    python3 -I -X utf8 scripts/02b_january.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = os.path.join(ROOT, 'data', 'derived', 'trips.json'); T = json.load(open(F, encoding='utf-8'))
t = next(t for t in T['975'] if t['lic'] == '430975' and t['sp'] == 12); done = 0
if t['times'][0] == 860: t['times'] = [m - 2 for m in t['times']]; t['dep'], t['arr'] = t['times'][0], t['times'][-1]; done = 1
assert t['times'][0] == 858, t['times']
json.dump(T, open(F, 'w', encoding='utf-8'), ensure_ascii=False); print('changes of 4 January:', done, '| 975/12 leaves at 14:18')

"""The changes of 4 January 2027 that the export of 22 Dec 2026 does not hold yet (registers/PLK/2026-12-22/works_2027.md, part 1c), put into derived/trips.json after 02_timetable:
561 gets the trips 42 and 44 (Plzeň, Bory 13:45 and 15:45 to Dobřany, u čerp.st.), 566 loses the trips 3, 5, 8, 10, 12 and 14 (new city line 48), 551 trip 8 is a minute earlier from u křížku on, trip 14 a minute later from Líšina on.
Safe to run twice; a trip that already has the change is left alone.    python3 -I -X utf8 scripts/02b_january.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = os.path.join(ROOT, 'data', 'derived', 'trips.json'); T = json.load(open(F, encoding='utf-8')); done = []
hm = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
def trip(L, sp): return next((t for t in T[L] if t['sp'] == sp), None)
def close(t): t['dep'], t['arr'], t['fr'], t['to'] = t['times'][0], t['times'][-1], t['stops'][0], t['stops'][-1]
b = trip('561', 38); assert b['stops'] == ['Plzeň,Bory', 'Dobřany,rozc.k žel.st.', 'Dobřany,u čerp.st.']
for sp, tm in ((42, '13:45 13:55 13:57'), (44, '15:45 15:55 15:57')):
    if not trip('561', sp):
        t = dict(b, sp=sp, stops=list(b['stops']), times=[hm(x) for x in tm.split()]); close(t); T['561'].append(t); done.append(f'561/{sp} new')
out = [t['sp'] for t in T['566'] if t['sp'] in (3, 5, 8, 10, 12, 14)]; T['566'] = [t for t in T['566'] if t['sp'] not in out]; done += [f'566/{s} out' for s in out]
assert sorted(t['sp'] for t in T['566']) == [1, 4, 6, 7, 9]
def move(sp, stop, by, first):
    t = trip('551', sp); i = t['stops'].index(stop)
    if t['times'][i] == hm(first): t['times'] = t['times'][:i] + [m + by for m in t['times'][i:]]; close(t); done.append(f'551/{sp} {by:+d} min from {stop}')
    else: assert t['times'][i] == hm(first) + by, (sp, t['times'][i])
move(8, 'Merklín,u křížku', -1, '6:22'); move(14, 'Líšina', 1, '10:28')
json.dump(T, open(F, 'w', encoding='utf-8'), ensure_ascii=False); print('changes of 4 January:', len(done), '|', '; '.join(done))

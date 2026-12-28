"""The changes of 4 January 2027 that the export of 22 Dec 2026 does not hold yet (registers/PLK/2026-12-22/works_2027.md, part 1c), put into derived/trips.json after 02_timetable, stop times as in IDPK's
timetables valid from 4 January: 751 and 753 call at Tachov, hřbitov on the way into Tachov, 753/16 is one and 753/20 two minutes shorter, 751/11 one minute later from Tachov, Chodská Agroservis on.
Safe to run twice; a trip that already has the change is left alone.    python3 -I -X utf8 scripts/02b_january.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = os.path.join(ROOT, 'data', 'derived', 'trips.json'); T = json.load(open(F, encoding='utf-8')); done = []
hm = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
def trip(L, sp): return next(t for t in T[L] if t['sp'] == sp)
def put(L, sp, new):
    """new: {stop: minute} for stops that move or are added (an added one goes before the first later stop)"""
    t = trip(L, sp); s, m = t['stops'], t['times']; old = (list(s), list(m))
    for k, v in new.items():
        if k in s: m[s.index(k)] = hm(v)
    for k, v in new.items():
        if k not in s: i = next(i for i, x in enumerate(m) if x >= hm(v) and i > s.index('Tachov,SSRV')); s.insert(i, k); m.insert(i, hm(v))
    assert m == sorted(m) and len(m) == len(s), (L, sp, list(zip(s, m)))
    t['dep'], t['arr'] = m[0], m[-1]
    if (s, m) != old: done.append(f'{L}/{sp}')
HB, RA, AG, UR, PO, AN = 'Tachov,hřbitov', 'Tachov,Rapotínská', 'Tachov,Chodská Agroservis', 'Tachov,u Rybeny', 'Tachov,poliklinika', 'Tachov,aut.nádr.'
for sp, v in {2: '5:11 5:12 5:13', 4: '7:38 7:39 7:40', 6: '10:43 10:44 10:45', 8: '14:43 14:44 14:45', 14: '16:43 16:44 16:45'}.items(): put('751', sp, dict(zip((HB, RA, AG), v.split())))
put('751', 11, dict(zip((AG, RA, 'Tachov,SSRV', 'Tachov,Velký Rapotín', 'Částkov,Maršovy Chody', 'Částkov,Maršovy Chody,rozc.', 'Dlouhý Újezd,rozc.', 'Hošťka,Žebráky', 'Hošťka', 'Rozvadov,rozc.', 'Rozvadov,u motorestu', 'Rozvadov,hor.zast.'),
                       '17:20 17:21 17:23 17:25 17:28 17:29 17:32 17:39 17:44 17:49 17:51 17:53'.split())))
put('753', 12, {HB: '7:56'}); put('753', 22, {HB: '18:44'})
put('753', 16, dict(zip(('Tachov,SSRV', HB, RA, AG, UR, PO, AN), '15:28 15:29 15:30 15:31 15:32 15:34 15:36'.split())))
put('753', 20, dict(zip(('Staré Sedliště,Labuť,rozc.', 'Staré Sedliště,Nové Sedliště', 'Staré Sedliště', 'Staré Sedliště,Úšava', 'Částkov,obec', 'Částkov,Pernolec', 'Tachov,Malý Rapotín', 'Tachov,mlékárna', UR, PO, AN),
                       '16:32 16:35 16:38 16:40 16:42 16:46 16:48 16:49 16:51 16:53 16:55'.split())))
json.dump(T, open(F, 'w', encoding='utf-8'), ensure_ascii=False); print('changes of 4 January:', len(done), 'trips |', ', '.join(done))

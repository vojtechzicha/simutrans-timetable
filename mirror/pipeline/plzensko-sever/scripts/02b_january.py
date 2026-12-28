"""The changes of 4 January 2027 that the export of 22 Dec 2026 does not hold yet (registers/PLK/2026-12-22/works_2027.md, part 1c), put into derived/trips.json after 02_timetable:
the stop Město Touškov, Malesická (534, 368, 371, 535), 2 minutes more between Nýřany, nádraží and Pankrác (533), one changed departure of 245, 244 and 537, one more stop of 352. The new name Město Touškov, centrum
is in set_config.py (stop_name_fixed). Safe to run twice; a trip that already has the change is left alone.    python3 -I -X utf8 scripts/02b_january.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = os.path.join(ROOT, 'data', 'derived', 'trips.json'); T = json.load(open(F, encoding='utf-8')); done = []
hm = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
def trip(L, lic, sp): return next(t for t in T[L] if t['lic'] == lic and t['sp'] == sp)
def close(t): t['dep'], t['arr'], t['fr'], t['to'] = t['times'][0], t['times'][-1], t['stops'][0], t['stops'][-1]
def shift(L, lic, sp, old, new):
    t = trip(L, lic, sp)
    if t['times'][0] == hm(old): t['times'] = [m + hm(new) - hm(old) for m in t['times']]; close(t); done.append(f'{L}/{sp} {old} → {new}')
    else: assert t['times'][0] == hm(new), (L, sp, t['times'][0])
MT, MA, KU = 'Město Touškov', 'Město Touškov,Malesická', 'Město Touškov,rozc.Kumberk'
for L in ('534', '368', '371', '535'):
    for t in T[L]:
        s, m = t['stops'], t['times']
        for i in range(len(s) - 1):
            if (s[i], s[i + 1]) == (MT, KU): s.insert(i + 1, MA); m.insert(i + 1, m[i] + 1); m[i + 2] = min(m[i + 2], m[i] + 2); done.append(f"{L}/{t['sp']} {MA}"); break
            if (s[i], s[i + 1]) == (KU, MT): s.insert(i + 1, MA); m.insert(i + 1, m[i] + 1); done.append(f"{L}/{t['sp']} {MA}"); break
t = trip('534', '440534', 1); t['times'][-1] = hm('13:20'); close(t)
t = trip('534', '440534', 2); t['times'] = [hm(x) for x in '13:21 13:22 13:23 13:26 13:28 13:29 13:30 13:31 13:33 13:37'.split()]; assert len(t['times']) == len(t['stops']); close(t)
shift('245', '470245', 6, '11:40', '11:43'); shift('244', '470244', 19, '17:30', '17:10'); shift('537', '460537', 1, '5:21', '5:25')
t = trip('244', '470244', 2)
if t['stops'][0] == 'Borovno': t['stops'], t['times'] = t['stops'][1:], t['times'][1:]; close(t); done.append('244/2 from Číčov')
NA, RZ = 'Nýřany,nádraží', 'Nýřany,Pankrác,rozc.1.0'
for n in (13, 16, 17, 21, 23, 29):
    t = trip('533', '460533', n); s, m = t['stops'], t['times']; i = next((i for i in range(len(s) - 1) if {s[i], s[i + 1]} == {NA, RZ}), None)
    assert i is not None, (n, s)
    if m[i + 1] - m[i] == {16: 5}.get(n, 3): t['times'] = m[:i + 1] + [x + 2 for x in m[i + 1:]]; close(t); done.append(f'533/{n} 2 min more')
t = trip('352', '460352', 35); H = 'Kožlany,Hedčany'
if H not in t['stops']: i = t['stops'].index('Kožlany,u školy'); t['stops'].insert(i, H); t['times'].insert(i, hm('17:40')); assert t['times'] == sorted(t['times']); done.append('352/35 Hedčany')
json.dump(T, open(F, 'w', encoding='utf-8'), ensure_ascii=False); print('changes of 4 January:', len(done), '|', '; '.join(done))

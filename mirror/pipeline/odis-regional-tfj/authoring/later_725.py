"""725 (875725) has two more trips from 11 January 2027 (17:50 out, 18:07 back). This state is read for 15 Dec 2026, so the line's trips are taken for Tue 12 Jan 2027 from
states/2026-12-15/data/raw/2027-01-12/jdf_later.zip (its file from the CIS JR export of 30 Dec 2026). Called by new_state_2026_12_15.py each time, so a rerun of 02_timetable does not undo it."""
import datetime, json, os, zipfile
def run(J, st):
    f = os.path.join(st, 'data', 'derived', 'trips.json'); T = json.load(open(f, encoding='utf-8')); z = zipfile.ZipFile(os.path.join(st, 'data', 'raw', '2027-01-12', 'jdf_later.zip'))
    tb = J.jdf_tables(z, z.namelist()[0]); tb['Caskody'] = [r for r in tb['Caskody'] if len(r) > 6 and len(r[5]) == 8]
    tr = J.jdf_trips(tb, datetime.date(2027, 1, 12)); assert tb['Linky'][0][0] == '875725' and len(tr) == 6, len(tr)
    for t in tr: t.update(lic='875725', stops=[x.replace(',,', ',') for x in t['stops']], fr=t['fr'].replace(',,', ','), to=t['to'].replace(',,', ','))
    old = {t['sp']: t for t in T['725']}; assert all(t['stops'] == old[t['sp']]['stops'] and t['times'] == old[t['sp']]['times'] for t in tr if t['sp'] in old)
    T['725'] = sorted(tr, key=lambda t: t['dep']); json.dump(T, open(f, 'w', encoding='utf-8'), ensure_ascii=False)
    f = os.path.join(st, 'data', 'derived', 'line_class.json'); C = json.load(open(f, encoding='utf-8')); hm = lambda m: f'{m // 60}:{m % 60:02d}'; d = [t['dep'] for t in T['725']]
    C['725'].update(trips=len(d), first=hm(d[0]), last=hm(d[-1]), afternoon=sum(1 for x in d if 780 <= x < 1140)); json.dump(C, open(f, 'w', encoding='utf-8'), ensure_ascii=False)

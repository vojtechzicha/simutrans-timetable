"""The vehicle counts the 15 Dec 2026 state's notes name -> scripts/new_state_2026_12_15_counts.json (read by new_state_2026_12_15.py).

  python3 new_state_2026_12_15.py && python3 03_timetable.py --state 2026-12-15 && python3 counts_2026_12_15.py
  && python3 new_state_2026_12_15.py && python3 03_timetable.py --state 2026-12-15 && python3 04_fleet.py ... && python3 05_render.py ...

n<line>: the line's need as typed (03_timetable.py, the game's 2-min turn); n<line>r: the same slots at the timetable's own turns (0-1 min
where it shows them); a<...>: the pools typed apart, every real trip kept, with the empty runs apart needs (timed as the trip the other way):
25 apart = 25's five legs and an empty Štefánikova čtvrť -> Nemocnice Bohunice; 26 apart = its three legs and an empty Kamenný vrch ->
Štefánikova čtvrť; 35, 38 and 39 apart = each line's two legs."""
import json, os
from common import DER, state, gtfs_trips, gtfs_path, turnarounds, pattern_need, ROUTE_TYPE
S = state('2026-12-15'); TT = json.load(open(os.path.join(DER, '2026-12-15', 'timetable.json'), encoding='utf-8'))
trips = [t for t in gtfs_trips(gtfs_path(S), S['service_date'], ROUTE_TYPE) if not (t['o'].startswith('Vozovna') or t['d'].startswith('Vozovna'))]
SC = {x['id']: x for x in TT['schedule']}; SL = {x['id']: x for x in S['simutrans_lines']}
row = lambda r: dict(every=r['every'], real=r['real'], run=r['run'], runs={int(k): v for k, v in r.get('runs', {}).items()})

def need(rows, legs, links, floor):
    lay = turnarounds(trips, legs, S.get('turnaround_default', 3), links)
    lay = {k: max(floor, v) for k, v in lay.items()}
    r = pattern_need(rows, lay, links, legs=legs)
    return r[0] if r else None

out = {}
for sid, sc in SC.items():
    k = sid.replace('+', '')
    out['n' + k] = sc['need']['vehicles']
    sl = SL[sid]; legs = [tuple(e[:3]) for e in sl['entries']]; LK = sl.get('links', S.get('links'))
    out['n' + k + 'r'] = need([row(r) for r in sc['rows']], legs, LK, 0)
R = {(r['line'], r['stop'], r['to'], i): r for i, r in enumerate(SC['25+26']['rows'])}
rr = SC['25+26']['rows']
for floor, suf in ((2, ''), (0, 'r')):
    a25 = need([row(rr[i]) for i in (0, 1, 2, 6, 7)], [('25', 'Osová', 'Jírova'), ('25', 'Jírova', 'Nemocnice Bohunice'),
               ('25', 'Nemocnice Bohunice', 'Štefánikova čtvrť'), ('25', 'Nemocnice Bohunice', 'Pálavské náměstí'), ('25', 'Pálavské náměstí', 'Osová')],
               {'Štefánikova čtvrť': ['Nemocnice Bohunice', rr[2]['run']]}, floor)
    # 26's empty move back is only after its second trip out: the second Štefánikova čtvrť -> Kamenný vrch leg ends at a stop of its own name
    a26 = need([row(rr[i]) for i in (3, 4, 5)], [('26', 'Štefánikova čtvrť', 'Kamenný vrch'), ('26', 'Kamenný vrch', 'Štefánikova čtvrť'),
               ('26', 'Štefánikova čtvrť', 'Kamenný vrch*')], {'Kamenný vrch*': ['Štefánikova čtvrť', rr[4]['run']]}, floor)
    out['a25' + suf], out['a26' + suf], out['a2526' + suf] = a25, a26, a25 + a26
    r3 = SC['35+38+39']['rows']; ap = []
    for a, b in ((2, 3), (0, 5), (1, 4)):        # 35, 38, 39
        ap.append(need([row(r3[a]), row(r3[b])], [(r3[a]['line'], r3[a]['stop'], r3[a]['to']), (r3[b]['line'], r3[b]['stop'], r3[b]['to'])], {}, floor))
    out['a35' + suf] = ' + '.join(map(str, ap)) + f' = {sum(ap)}'
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'new_state_2026_12_15_counts.json'), 'w', encoding='utf-8'), indent=1)
print(out)

"""Map the trips of the live-map days onto the trips of the current feed (3 Dec 2026).

The live-map polls (data/raw/live/<day>/polls.jsonl) name GTFS trip ids of the feed of their own day. When the sheets move to a
newer feed before the next poll, those ids name no current trip and every bus would lose its evidence. config.live.trips_frozen
names a frozen copy of the old trips (one file per oblast, written before 02_gtfs.py ran on the new feed) and the poll days it
belongs to. This script pairs each old trip with the current trip of the same PID line that has the same first and last stop
and the nearest departure, at most 10 min apart (then: same first or same last stop, at most 5 min apart), one to one, and
writes data/derived/live_tid_map.json {old trip id: current trip id}. 03_read.py, 04_vehicles.py and plates_check.py read the
polls of those days through it. A trip with no partner gives no evidence: its route or time changed.
usage: python 02b_live_map.py
"""
import collections, json, os
from common import HOME, DER

SH = json.load(open(os.path.join(HOME, 'config.json'), encoding='utf-8'))
FZ = SH['live'].get('trips_frozen')
if not FZ: raise SystemExit('config.live.trips_frozen is not set: nothing to map')
old = collections.defaultdict(list); new = collections.defaultdict(list)
for f in sorted(os.listdir(os.path.join(HOME, FZ['dir']))):
    for L, tr in json.load(open(os.path.join(HOME, FZ['dir'], f), encoding='utf-8')).items(): old[L] += tr
for o in SH['oblasti']:
    p = os.path.join(HOME, 'oblasti', o['id'], 'data', 'derived', 'trips.json')
    for L, tr in json.load(open(p, encoding='utf-8')).items(): new[L] += tr
M = {}; stat = collections.Counter()
for L, ot in old.items():
    nt = new.get(L, []); used = set(); left = []
    for passes, tol, same in ((0, 10, lambda a, b: a['fr'] == b['fr'] and a['to'] == b['to']),
                              (1, 5, lambda a, b: a['fr'] == b['fr'] or a['to'] == b['to'])):
        pairs = sorted((abs(a['dep'] - b['dep']), i, j) for i, a in enumerate(ot) if a['tid'] not in M
                       for j, b in enumerate(nt) if j not in used and same(a, b) and abs(a['dep'] - b['dep']) <= tol)
        for d, i, j in pairs:
            if ot[i]['tid'] in M or j in used: continue
            M[ot[i]['tid']] = nt[j]['tid']; used.add(j); stat['exact' if d == 0 else 'moved'] += 1
    stat['no partner'] += sum(1 for a in ot if a['tid'] not in M)
json.dump(M, open(os.path.join(DER, 'live_tid_map.json'), 'w', encoding='utf-8'))
print(f"{len(M)} of {sum(len(v) for v in old.values())} trips of {', '.join(FZ['days'])} mapped: {stat['exact']} at the same minute, "
      f"{stat['moved']} moved up to 10 min; {stat['no partner']} with no partner (route or time changed, or the line is gone)")

"""derived/busy.json: how busy each Simutrans line is, for handing out the buses. One row per Simutrans line:
model = departures an hour it runs as typed, both ends together; peak = real departures an hour of the whole public line, both
directions, in its busiest 2 hours of 13:00-18:00 (on Tue 12 Jan 2027, the town lines as on Tue 15 Dec 2026; short trips count); minutes = the longest leg; buses = its need."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'derived')
S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); T = json.load(open(os.path.join(D, 'trips.json'), encoding='utf-8'))
out = []
for L, x in S.items():
    if L.startswith('_'): continue
    dep = [t['dep'] for t in T[L]]
    n, a = max((sum(a <= d < a + 120 for d in dep), -a) for a in range(780, 961, 10))
    for s in x['sim']:
        P = s['every']
        out.append(dict(line=L, sim=s['name'], every=P, buses=s['need'], model=round(sum(len(g['real']) or 1 for g in s['legs']) * 60 / P, 2),
                        peak=n / 2, peak_from=f'{-a // 60}:{-a % 60:02d}', minutes=max(g['rt'] for g in s['legs'])))
json.dump(out, open(os.path.join(D, 'busy.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), 'Simutrans lines,', sum(o['buses'] for o in out), 'buses')

"""Time to turn with the slowest real trip:  python3 -X utf8 scripts/slow_check.py
For every timed row: the real trips of 12:00-20:00 that run its whole road (at least 80 % of its stops, first and last among them), the longest of their running times, and the minutes left from
that arrival to the slot of the next row the same bus takes. Lists the rows with less than 2 minutes."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json'); hm = lambda m: f'{m // 60}:{m % 60:02d}'; n = 0
R = {L: [([lib.AL(lib.nm(z)) for z in t['stops']], t['times'], t['sp']) for t in tr] for L, tr in T.items()}
for L, x in S.items():
    for s in x['sim']:
        P = s['every']; G = [g for g in s['legs'] if not g['untimed']]
        if len(G) != len(s['legs']): continue
        for i, g in enumerate(G):
            nx = G[(i + 1) % len(G)]; a, b = g['fr'], g['to']; tr = []
            for l in g['lines']:
                for q, tm, sp in R[l]:
                    if a in q and b in q[q.index(a) + 1:]:
                        k = q.index(a); j = len(q) - 1 - q[::-1].index(b)
                        if 720 <= tm[k] < 1200 and len(set(q[k:j + 1]) & set(g['stops'])) >= .8 * len(set(g['stops'])): tr.append((tm[j] - tm[k], tm[k], sp))
            if not tr: continue
            slow = max(tr); wait = min(((d - r - g['rt'] - 2) % P) + 2 for r in g['real'] for d in nx['real']); left = wait - (slow[0] - g['rt'])
            if left < 2: n += 1; print(f"{L} {s['name']}: {a} -> {b}: card {g['rt']}, the real {hm(slow[1])} takes {slow[0]}; {left} minutes left to turn (the others take {', '.join(str(v) for v, _, _ in sorted(tr)[:-1]) or '-'})")
print(n, 'rows with less than 2 minutes after their slowest real trip')

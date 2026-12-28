"""Checks the shared audits do not make (the independent reviewers' findings on the first per-kraj sheets).  python3 -X utf8 scripts/check_trips.py
1. ONE TRIP, TWO LINES: a real trip (licence, trip) within 3 min of a slot of two Simutrans lines (or of two legs of one line).
2. SLOT WITHOUT A TRIP: a window slot with no real departure within 3 min (it must be listed as approximate on the card).
3. RATE: the legs of a Simutrans line that are not untimed must have the same number of slots per period (a circuit may visit a terminus
   twice; the check is per leg against the line's first leg).
4. ENTRIES: the stops of a Simutrans line, both ways, fewer than 256.
5. UNCOVERED: afternoon stops on no Simutrans line, with the trips that serve them 13:00-19:00 (for the coverage exceptions).
Reads data/derived/schedule.json and trips.json."""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'derived'); PIPE = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
import lib
S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); T = lib.load('trips.json')
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
own = collections.defaultdict(list); bad = 0
for L, x in S.items():
    if L[0] == '_': continue
    for s in x['sim']:
        P = s['every']; n0 = None
        for g in s['legs']:
            if g['untimed']: continue
            for t in g['trips']:
                if t['dev'] <= 3: own[(t['lic'], t['sp'])].append(f"{s['name']} {g['fr']} {hm(t['d'])}")
            emp = g['window']['empty']
            if emp: print(f"SLOT WITHOUT A TRIP  {s['name']}: {g['fr']} -> {g['to']} at {', '.join(hm(e) for e in emp)} (window {hm(s['window'][0])}-{hm(s['window'][1])})")
            n = len(g['real'])
            if n0 is None: n0 = n
            elif n != n0: print(f"RATE  {s['name']}: {g['fr']} -> {g['to']} has {n} slots per {P}, the first leg {n0}")
        ent = sum(len(g['stops']) - 1 for g in s['legs'])
        if ent >= 256: print(f"ENTRIES  {s['name']}: {ent}"); bad += 1
for k, v in own.items():
    if len(v) > 1: print('ONE TRIP, TWO LINES', k, v); bad += 1
cov = S['_coverage']
for st, u in cov['uncovered'].items():
    tr = [f"{L}/{t['sp']} {hm(t['dep'])} {lib.nm(t['fr'])} > {lib.nm(t['to'])}" for L in u['lines'] for t in T[L]
          if any(lib.AL(lib.nm(a)) == st and 780 <= b < 1140 for a, b in zip(t['stops'], t['times']))]
    print(f"UNCOVERED  {st}: {'; '.join(tr)}" + (f"  [exception: {u['why']}]" if u['why'] else ''))
print('longest Simutrans line:', max((sum(len(g['stops']) - 1 for g in s['legs']), s['name']) for L, x in S.items() if L[0] != '_' for s in x['sim']))

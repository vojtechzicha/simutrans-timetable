"""Checks of the design, read from derived/schedule.json: every typed value, every turn, the slowest real running time on each row's road, stop pairs no real trip makes, and the real trips with no departure within 45 minutes.
    python3 -X utf8 authoring/check_design.py   (from jindrichohradecko/)"""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json'); T['101'] = json.load(open(os.path.join(PIPE, 'ceskobudejovicko', 'data', 'derived', 'trips.json'), encoding='utf-8'))['101']; hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60); n_ = lambda z: lib.AL(lib.nm(z))
REAL = [(L, t['sp'], [n_(x) for x in t['stops']], t['times']) for L, tr in T.items() for t in tr]; PAIR = collections.defaultdict(set)
for L, sp, n, tm in REAL:
    for a, b in zip(n, n[1:]): PAIR[a, b].add(f'{L}/{sp}')
tot = [0, 0, 0, 0]
for L, x in S.items():
    for s in x['sim']:
        P = s['every']; G = s['legs']; assert 1440 % P == 0 and P <= 480; tot[0] += 1; tot[2] += s['need']; tot[3] += P == 480
        for i, g in enumerate(G):
            nx = G[(i + 1) % len(G)]; assert g['to'] == nx['fr'], (s['name'], g['to'], nx['fr'])
            if not g['untimed']:
                tot[1] += 1; assert sorted(g['set']) == sorted((r - (60 if g.get('timing_point') else 61)) % P for r in g['real']), (s['name'], g['set'], g['real'])
            for a, b in zip(g['stops'], g['stops'][1:]):
                if (a, b) not in PAIR and not str(g.get('note', '')).startswith('empty'): print('NO REAL TRIP between', s['name'], a, '->', b)
        # every arrival against the next departure of the next timed row, with the bus count the page gives
        run = sum(g['rt'] * len(g['real'] if not g['untimed'] else next(h for h in G[i::-1] + G[::-1] if not h['untimed'])['real']) for i, g in enumerate(G)); wait = s['need'] * P - run
        for i, g in enumerate(G):
            if g['untimed']: continue
            j = (i + 1) % len(G); arr = [r + g['rt'] for r in g['real']]
            while G[j]['untimed']: arr = [a + G[j]['rt'] for a in arr]; j = (j + 1) % len(G)
            dep = G[j]['real']; gaps = sorted(min((d - a) % P for d in dep) for a in arr)
            same = [tm[len(n) - 1 - n[::-1].index(g['to'])] - tm[n.index(g['fr'])] for _, sp, n, tm in REAL if g['fr'] in n and g['to'] in n[n.index(g['fr']) + 1:] and 720 <= tm[n.index(g['fr'])] < 1080]
            slow = max(same, default=g['rt'])
            if gaps[0] < 2 or slow - g['rt'] > gaps[0] - 1: print(f"turn {s['name']} at {g['to']}: {gaps} min, row {g['rt']} min, slowest real 12-18 {slow}")
        print(f"{s['name']}: every {P}, {s['need']} bus, running {run} of {s['need'] * P} min, standing {wait}")
print('Simutrans lines %d, timed rows %d, buses %d, every 480: %d' % tuple(tot))

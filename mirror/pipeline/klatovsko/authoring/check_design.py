"""The checks the audits leave out, on data/derived/schedule.json (run after scripts/run.py):  python3 -X utf8 authoring/check_design.py
 1 TWICE   a real trip within 3 min of a slot of two Simutrans lines, over at least half its stops;
 2 RUN     every Simutrans line run for 6 days with as many buses as it needs, minute by minute, with the slowest real running time near each slot: a slot left without a bus after the first 2 days;
 3 TURN    a departure less than 2 min after the bus arrives, with the running time of the row and with the slowest real one (12:00-18:00, within 45 min of the slot);
 4 ROWS    an every-480 line over 4 rows (6 for a joined one), a row over 8 slots, a line with 256 stop entries or more, an interval that does not divide 1440, rows with different numbers of slots;
 5 ROAD    two stops in a row on a row's stop list that no real trip calls at one after the other;
 6 BACK    the typed values against the slots: (real - 61) mod every, (real - 60) at a timing point on the way;
 7 TEXT    words and quotes that do not belong on the page, a sentence without its full stop, a minute that is no real and no typed one, a 'why' with another number of buses than the schedule;
 8 MADE UP slots of 12:00-20:00 on every-480 lines with no real trip within 3 min on at least half of the row: the texts name each one."""
import json, os, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json')
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60); flags = collections.defaultdict(list)
TR = [(L, t['lic'], t['sp'], [lib.AL(lib.nm(x)) for x in t['stops']], t['times']) for L, tr in T.items() for t in tr]
# the two pairs added are spurs of 300 to 400 m between a village and its turning (rows of 822 and 941)
NEXT = {(a, b) for *_, st, _ in TR for a, b in zip(st, st[1:])} | {('Hlohovčice', 'Hlohovčice, rozcestí 0.4'), ('Měčín, Nedaničky, rozcestí 0.3', 'Měčín, Nedaničky')}; typed = collections.defaultdict(set)
SLOW = {'951/2'}          # real trips slower than the bus round allows, each named on its card: the 14:12 of 951 takes 67 minutes, 10 more than the others
def runs(g, P):
    """per slot: [(minutes off, line/trip, share of the row's stops the trip calls at in order, minutes it takes from fr to to or None)], trips that pass two or more of the row's stops"""
    o = collections.defaultdict(list); R = g['stops']; n = len(R); full = {}
    for L, lic, sp, st, tm in TR:
        k, hit = 0, []
        for z, m in zip(st, tm):
            if z in R[k:]: k = R.index(z, k); hit.append((k, m)); k += 1
        if len(hit) < 2: continue
        i, m0 = hit[0]; j = hit[-1][0]; off = g['cum'][i]
        for r in g['real']:
            d = (m0 - off - r + P // 2) % P - P // 2
            o[r].append((d, f'{L}/{sp}', len(hit) / n, len(hit) / len(st), hit[-1][1] - m0 if i == 0 and j == n - 1 else None, m0))
    return o
PAIR = collections.defaultdict(list)
for *_, st, tm in TR:
    for a, b, p, q in zip(st, st[1:], tm, tm[1:]): PAIR[a, b].append(q - p)
for L, x in S.items():
    for s in x['sim']:
        P = s['every']; n = sum(len(g['stops']) - 1 for g in s['legs'])
        if P == 480 and len(s['legs']) > (6 if ' + ' in s['name'] else 4): flags['ROWS'].append(f"{s['name']}: {len(s['legs'])} rows")
        if n >= 256 or 1440 % P: flags['ROWS'].append(f"{s['name']}: {n} entries, every {P}")
        if len({len(g['real']) for g in s['legs'] if not g['untimed']}) > 1: flags['ROWS'].append(f"{s['name']}: rows with different numbers of slots")
        slow = []
        for g in s['legs']:
            c = [0]
            for a, b in zip(g['stops'], g['stops'][1:]): d = sorted(PAIR[a, b]) or [1]; c.append(c[-1] + d[len(d) // 2])
            g['cum'] = [round(v * g['rt'] / c[-1]) for v in c]; o = {}
            if not g['untimed']:
                if len(g['real']) > 8: flags['ROWS'].append(f"{s['name']}: {len(g['real'])} slots at {g['fr']}")
                if sorted(g['set']) != sorted((r - (60 if g.get('timing_point') else 61)) % P for r in g['real']): flags['BACK'].append(f"{s['name']} {g['fr']}: {g['real']} typed {g['set']}")
                for a, b in zip(g['stops'], g['stops'][1:]):
                    if (a, b) not in NEXT: flags['ROAD'].append(f"{s['name']}: {a} > {b}")
                for r, v in runs(g, P).items():
                    near = [t[4] for t in v if t[4] and t[1] not in SLOW and t[2] >= .8 and t[3] >= .99 and t[1].split('/')[0] in g['lines'] and 720 <= t[5] < 1080 and abs(t[0]) <= 45]; o[r] = max(near + [g['rt']])
                    for d, nme, shr, own, _, m0 in v:
                        if abs(d) <= 3 and own >= .5 and shr >= .5: typed[nme, hm(m0)].add(s['name'])
                    if P == 480 and not any(abs(d) <= 3 and shr >= .5 for d, _, shr, *_ in v):
                        b = min(((abs(t[0]), t) for t in v if t[2] >= .4 and abs(t[0]) <= 60), default=None, key=lambda z: z[0])
                        flags['MADE UP'].append(f"{s['name']}: {g['fr'].split(', ', 1)[-1]} {hm(r + (960 if r < 240 else 480))}" + (f" (nearest {b[1][1]}, {b[1][0]:+d})" if b else ''))
            slow.append(o)
        legs = s['legs']; k = len(legs); first = next(i for i, g in enumerate(legs) if not g['untimed']); taken = [set() for _ in legs]; q = [(0, b, first) for b in range(s['need'])]; last = 1440 * 6
        while q:
            q.sort(); t, b, i = q.pop(0)
            if t >= last: continue
            g = legs[i]
            if g['untimed']: q.append((t + g['rt'], b, (i + 1) % k)); continue
            d = next(m for m in range(t, t + (s['need'] + 2) * P + 1) if m % P in g['real'] and m not in taken[i]); taken[i].add(d); q.append((d + slow[i].get(d % P, g['rt']), b, (i + 1) % k))
        for i, g in enumerate(legs):
            if g['untimed']: continue
            miss = sorted({m % P for m in range(2880, last - 480) if m % P in g['real'] and m not in taken[i]})
            if miss: flags['RUN'].append(f"{s['name']} with {s['need']} bus(es): {g['fr']} {' '.join(hm(m) for m in miss)} left without a bus")
        for i, g in enumerate(legs):
            h = legs[(i + 1) % k]
            if g['untimed'] or h['untimed']: continue
            for r in g['real']:
                for w, rt in {('row', g['rt']), ('slowest', slow[i][r])}:
                    gap = min((d - r - rt) % P for d in h['real'])
                    if gap < 2 or gap > P - 4: flags['TURN'].append(f"{s['name']}: {g['fr'].split(', ')[-1]} {hm(r if P < 480 else r + (960 if r < 240 else 480))} arrives at {h['fr'].split(', ')[-1]} {gap if gap < 2 else gap - P} min before the next departure ({w} {rt})")
for (nme, d), v in typed.items():
    if len(v) > 1: flags['TWICE'].append(f"{nme} {d}: {', '.join(sorted(v))}")
import re
C = lib.CONFIG; REALM = {hm(m) for L, tr in T.items() for t in tr for m in t['times']}; TYP = {hm(m) for x in S.values() for s in x['sim'] for g in s['legs'] for r in g['real'] for m in range(r % s['every'], 1440, s['every'])}
TXT = [(f'note {L}', x['note']) for L, x in C['lines'].items()] + [(f"why {s['name']}", s['why']) for x in C['lines'].values() for s in x['sim']] + [(f'check {a}', b + ' | ' + d) for a, b, d in C['owner_checks']] + [(f'exception {k}', v) for k, v in C['coverage_exceptions'].items()] + [(f'left out {k}', v) for k, v in C['unmodelled'].items()] + [(f'state {b}', d) for a, b, d in C['network_state']]
for k, v in TXT:
    for w in (r'\bruling', r'\breviewer', r'\bslots?\b', r'\bcore\b', r'\bsettle', r'\bJDF\b', r'typed apart', r'\bnow\b', r'\bagain\b', r'as before', r'"', r'  ', r'\.\.', r'draft'):
        if re.search(w, v): flags['TEXT'].append(f'{k}: "{w}"')
    if not v.strip() or not all(z.strip().endswith('.') for z in v.split(' | ')): flags['TEXT'].append(f'{k}: empty or no full stop')
    for c in re.findall(r'(?<![:\d])\d{1,2}:\d\d', v):
        if c not in REALM and c not in TYP: flags['TEXT'].append(f'{k}: {c} is no real and no typed minute')
for L, x in S.items():
    for s, z in zip(x['sim'], C['lines'][L]['sim']):
        m = re.search(r'Every (\d+), (\d+) bus', z['why'])
        if not m or (int(m[1]), int(m[2])) != (s['every'], s['need']): flags['TEXT'].append(f"why {s['name']}: {m and m[0]}, needs {s['need']}")
for k in ('TEXT', 'ROWS', 'BACK', 'ROAD', 'RUN', 'TURN', 'TWICE', 'MADE UP'):
    print(f'{k}: {len(set(flags[k]))}'); [print('  ' + f) for f in sorted(set(flags[k]))]
A = [s for x in S.values() for s in x['sim']]
print('public lines', len(S), '| Simutrans lines', len(A), '| rows', sum(len(s['legs']) for s in A), '| every 480:', sum(s['every'] == 480 for s in A), '| typed values', sum(len(g['real']) for s in A for g in s['legs']), '| buses', sum(s['need'] for s in A))

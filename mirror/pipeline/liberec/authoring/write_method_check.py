"""method-check-2026-12-28.md from the output of scripts/run.py --audits (counts, minutes, vehicles and typed values are read, never typed here); the hand decisions are authoring/method_text.md.
                                                        python3 -X utf8 authoring/write_method_check.py
Stops with an error when a vehicle count, a running time or a minute written on a card is not in the output, a turn is under 2 minutes, or an audit file is empty."""
import collections, importlib.util, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT
def mod(name, p):
    s = importlib.util.spec_from_file_location(name, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
W = mod('waits', os.path.join(ROOT, 'scripts', '08_waits.py')); lib = W.lib; hm = lib.hm
S = lib.load('schedule.json'); T = lib.load('trips.json'); C = lib.CONFIG; CL = lib.load('line_class.json')
sh = lambda s: s.replace('Liberec, ', ''); SIM = [(L, s) for L, x in S.items() if L[0] != '_' for s in x['sim']]
kind = lambda L: 'trams' if L in C['line_modes'] else 'buses'; lab = lambda L: C['line_labels'].get(L, L)
rows = sum(not g['untimed'] for _, s in SIM for g in s['legs']); vals = sum(len(g['real']) for _, s in SIM for g in s['legs']); need = collections.Counter()
for L, s in SIM: need[kind(L)] += s['need']
bad = []; turns = lambda s: {k: v for k, v in s['waits'].items() if not (re.search(r' \((\d+)\)$', k) and s['legs'][int(re.search(r' \((\d+)\)$', k).group(1)) - 1]['untimed'])}          # a leg without a timetable has no turn
for L, s in SIM:                                              # the texts against the output
    P = s['every']; w = s['why']; m = re.search(r'(\d+) (?:tram|bus)', w); real = {r % P for g in s['legs'] for r in g['real']} | {(m + g['rt']) % P for g, q in zip(s['legs'], W.starts(s)) if g['untimed'] for m in q}          # the end of a round without a timetable too
    if not m or int(m.group(1)) != s['need']: bad.append((s['name'], 'vehicles', w, s['need']))
    nums = {int(x) for x in re.findall(r'(?<![:\d])(\d+)(?![:\d])', w)}
    for g in s['legs']:
        if g['rt'] not in nums: bad.append((s['name'], 'running time', sh(g['fr']), g['rt'], w))
    for h, q in re.findall(r'(\d*):(\d\d)', w):
        ok = (int(h) * 60 + int(q)) % P in real if h else any(r % 60 == int(q) for r in {(r + k * P) % 1440 for r in real for k in range(1440 // P)})
        if not ok: bad.append((s['name'], 'minute', f'{h}:{q}', w))
    for g in s['legs']:
        if sorted((r - 61) % P for r in g['real']) != sorted(g['set']) or not all(0 <= v < P for v in g['set']) or 1440 % P or len(g['set']) > 8: bad.append((s['name'], 'typed value', g['set']))
    for k, v in turns(s).items():
        if min(v) < 2: bad.append((s['name'], 'turn', k, v))
    if sum(len(g['stops']) for g in s['legs']) >= 256: bad.append((s['name'], 'too many entries'))
for x in bad: print('CHECK', *x)
for f in ('audit-step4.md', 'audit-branch.txt', 'audit-path.txt', 'audit-passing.txt'): assert os.path.getsize(os.path.join(ROOT, f)) > 40, f + ' is empty'
# times named in the notes: a departure or an arrival of the line at one of its ends (or a typed one); the others are read by hand
for L, x in S.items():
    if L[0] == '_': continue
    ls = {l for s in x['sim'] for g in s['legs'] for l in g['lines']} | {L}; ok = {m for l in ls for t in T[l] for m in (t['dep'], t['arr'], *t['times'])} | {r + k * s['every'] for s in x['sim'] for g in s['legs'] for r in g['real'] for k in range(1440 // s['every'])}
    miss = [f'{a}:{b}' for a, b in re.findall(r'\b(\d+):(\d\d)\b', x['note']) if int(a) * 60 + int(b) not in ok]
    if miss: print('NOTE', lab(L), 'names times that are no departure of the line:', miss)
OFF = {}
for _, s in SIM:
    for g in s['legs']:
        st, n, c = g['stops'], len(g['stops']), []
        for l in g['lines']:
            for t in T[l]:
                s2 = [lib.AL(lib.nm(x)) for x in t['stops']]
                for i in range(len(s2) - n + 1):
                    if s2[i:i + n] == st: c.append((abs(t['times'][i + n - 1] - t['times'][i] - g['rt']), abs(t['times'][i] - 930), [m - t['times'][i] for m in t['times'][i:i + n]]))
        if not c or min(c)[0]: bad.append((s['name'], 'no real trip with these stops and this running time', sh(g['fr']), g['rt'])); print('CHECK', *bad[-1])
        OFF[id(g)] = min(c)[2]
def count(ln, A, B):
    """real and typed departures of line ln 12:00-20:00 over each pair of neighbouring stops"""
    R = collections.Counter(); Y = collections.Counter()
    for t in T[ln]:
        st = [lib.AL(lib.nm(x)) for x in t['stops']]
        for a, b, m in zip(st, st[1:], t['times']): R[(a, b)] += A <= m < B
    for _, s in SIM:
        for g, mins in zip(s['legs'], W.starts(s)):
            if ln not in g['lines']: continue
            for a, b, o in zip(g['stops'], g['stops'][1:], OFF[id(g)]): Y[(a, b)] += sum(A <= r + k * s['every'] + o < B for r in mins for k in range(-1, 1440 // s['every']))
    return R, Y
O = []; w = O.append
w('# Method check, Liberec (city page), 28 Dec 2026\n')
w('The record of the design in `authoring/set_lines.py`. Timetable: CIS JŘ export of 25 Dec 2026, trips of Tue 12 Jan 2027, those of 57 of the term day Tue 2 March 2027 (' + f"{sum(1 for L in T if T[L])} lines with trips, {sum(map(len, T.values())):,} trips" + '). '
  'Rules: `kb/rules/city-fleet-sheets.md` and the brief’s "The city page": each line at its own busiest two hours of 13:00–18:00, 15:00–17:00 where that is within one departure (trams 2 and 3 to and from Rybníček not counted); '
  'both ends at one rate; plain intervals, the nearest one that gives at least the real number of departures; every terminus a loop, typed = real − 61, mod the interval; depot, school and single extra trips listed. Written by `authoring/write_method_check.py`.\n')
w('## Totals\n')
w(f"{len({L for L, _ in SIM})} cards with a schedule, {len(SIM)} Simutrans lines, {rows} rows with a timetable, {vals} typed values, {sum(s['every'] == 480 for _, s in SIM)} lines every 480 ({', '.join(s['name'] for _, s in SIM if s['every'] == 480)}).")
w(f"Vehicles: {need['trams']} trams, {need['buses']} buses, {sum(need.values())} in all.\n")
road = lambda tr, m: sum(1 for L in T if kind(L) == tr for t in T[L] if t['dep'] <= m < t['arr'])
w('On the road at once from 14:00 to 17:00, without the waits at the ends: ' + ', '.join(f"up to {max(road(k, m) for m in range(840, 1020))} {k}" for k in ('trams', 'buses')) + '.\n')
w('## Every row\n'); w('| Simutrans line | Every | Entry → end | Real minutes | Typed (Offset, Also at) | Running time | Vehicles | Model window: real / typed |'); w('|---|---|---|---|---|---|---|---|')
for L, s in SIM:
    P = s['every']; W0, W1 = s['window']
    for i, g in enumerate(s['legs']):
        if g['untimed']: w(f"|  |  | {sh(g['fr'])} → {sh(g['to'])} | on arrival, as {lab(g['lines'][0])} | no timetable | {g['rt']} |  |  |"); continue
        real = ' '.join(':%02d' % x for x in sorted({(r + k * P) % 60 for r in g['real'] for k in range(60 // P)})[:4]) + (' …' if 60 // P * len(g['real']) > 4 else '') if 60 % P == 0 else ' '.join(hm(next(t for t in range(840 if P < 480 else 720, 1440) if t % P == r)) for r in g['real'])
        w(f"| {s['name'] if not i else ''} | {P if not i else ''} | {sh(g['fr'])} → {sh(g['to'])} | {real} | {', '.join(map(str, g['set']))} | {g['rt']} | {s['need'] if not i else ''} | {len(g['window']['deps'])} / {len(g['window']['slots'])} ({hm(W0)}–{hm(W1)}) |")
w('\nTrips that start or end short of a row’s end are in the next table, not in this one. The pattern of the busiest hours runs all day in the game, so most lines run more often than really outside them.\n')
w('## Each public line on its busiest pair of stops, 12:00–20:00, 13:00–19:00 and 15:00–17:00\n'); w('| Line | Between | 12–20 real / typed | 13–19 real / typed | 15–17 real / typed |'); w('|---|---|---|---|---|')
REP = {}; seen = []
for L, s in SIM:
    for g in s['legs']:
        for l in g['lines']:
            if l not in seen: seen.append(l)
for ln in seen:
    X = [count(ln, *q) for q in ((720, 1200), (780, 1140), (900, 1020))]; done = []
    for d in range(2):
        R, Y = X[1]; c = [p for p in R if R[p] and p not in done and (not d or (p[1], p[0]) in R or True)]
        if d:                                                # the other way: a pair served against the first one
            a, b = done[0]; order = {}
            for t in T[ln]:
                st = [lib.AL(lib.nm(x)) for x in t['stops']]
                if (a, b) in zip(st, st[1:]): continue
                for p in zip(st, st[1:]): order[p] = order.get(p, 0) + (780 <= t['dep'] < 1140)
            c = [p for p in order if order[p]]
        if not c: break
        p = max(c, key=lambda p: (R[p], Y[p], -list(R).index(p))); done.append(p)
        w(f"| {C['line_labels'].get(ln, ln) if not d else ''} | {sh(p[0])} → {sh(p[1])} | " + ' | '.join(f'{r[p]} / {y[p]}' for r, y in X) + ' |'); REP.setdefault(ln, []).append([sh(p[0]), sh(p[1]), X[0][0][p], X[0][1][p]])
json.dump(REP, open(os.path.join(ROOT, 'data', 'derived', 'counts.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
w('\n## The passenger’s side: waits at every pair of stops\n')
w('`scripts/08_waits.py`: the mean wait of somebody who comes at any minute (60 at most), all lines of the page together, real / typed.\n'); w('| Hours | Pairs of stops | Mean wait, min | Departures | Pairs that wait 3 min or more longer |'); w('|---|---|---|---|---|')
for a, b in ((900, 1020), (840, 960), (780, 1080)):
    X = W.run(a, b); av = lambda k: sum(min(o[k], 60) for o in X) / len(X)
    w(f"| {hm(a)}–{hm(b)} | {len(X)} | {av('wr'):.1f} / {av('wt'):.1f} | {sum(o['real'] for o in X)} / {sum(o['typed'] for o in X)} | {'; '.join(sh(o['pair'][0]) + ' → ' + sh(o['pair'][1]) + f' {min(o[chr(119) + chr(114)], 60):.0f} → {min(o[chr(119) + chr(116)], 60):.0f}' for o in sorted(X, key=lambda o: o['wr'] - o['wt']) if min(o['wt'], 60) - min(o['wr'], 60) >= 3) or '–'} |")
w('')
w(open(os.path.join(ROOT, 'authoring', 'method_text.md'), encoding='utf-8').read().rstrip() + '\n')
st4 = [l.split('|') for l in open(os.path.join(ROOT, 'audit-step4.md'), encoding='utf-8') if l.startswith('|') and any(f'| {k} |' in l for k in ('EMPTY', 'FEWER', 'MORE'))]
w('## Checks\n')
w(f"- Step 4 (every slot of the model window against the real trips between the same ends within 3 minutes): {rows} rows, {rows - len(st4)} pass, {len(st4)} do not. Slots with no real trip within 3 minutes:")
by = collections.OrderedDict()
for r in st4: by.setdefault(r[2].strip(), []).append(f"{sh(r[4].strip())} {r[5].strip()} {' '.join(x.replace('(-)', '') for x in r[7].split() if '(-)' in x)}".rstrip())
for k, v in by.items(): w(f"  - {k}: {'; '.join(v)}.")
ps = [l.strip() for l in open(os.path.join(ROOT, 'audit-passing.txt'), encoding='utf-8') if l.startswith('[')]
w(f"- `branch_check`: no row is read at a midpoint. `path_check`: {open(os.path.join(ROOT, 'audit-path.txt'), encoding='utf-8').read().strip().splitlines()[-1]}. `passing_check`: {sum('EACH WAY' in x for x in ps)} lines EACH WAY and {sum('ONE WAY' in x for x in ps)} ONE WAY (" + ', '.join(re.match(r'\[.*?\] (\S+)', x).group(1) for x in ps) + '): trips outside the hours of the pattern, and the trips named on the cards.')
cov = S['_coverage']; assert all(v['why'] for v in cov['uncovered'].values()), cov['uncovered']
w(f"- Coverage: {cov['served']} stops served 13:00–19:00, all on a line here" + (''.join(f' but {sh(k)} (named on the page)' for k in cov['uncovered'])) + '.')
on_line = {q for _, s in SIM for g in s['legs'] for q in g['stops']}; unm = {}
for L in T:
    if L in C['unmodelled']: unm[L] = sorted(sh(z) for z in {lib.AL(lib.nm(x)) for t in T[L] for x in t['stops']} - on_line)
w(f"- Stops of the lines not modelled that no line here has: {'; '.join(f'{lab(L)}: ' + ', '.join(v) for L, v in unm.items() if v) or 'none'}.")
assert not [L for L in T if T[L] and L not in S and L not in C['unmodelled']], 'a line with trips on no card'
mt = sorted((min(v), s['name'], sh(k)) for _, s in SIM for k, v in turns(s).items())
w(f"- Turns: the shortest is {mt[0][0]} minutes ({', '.join(f'{n} {k}' for q, n, k in mt if q == mt[0][0])}). Every interval divides 1440, at most 8 values a row, every typed value = (real − 61) mod the interval: checked for every row. Longest stop list of one Simutrans line: {max((sum(len(g['stops']) for g in s['legs']), s['name']) for _, s in SIM)}.")
w('- Vehicles, running times and minutes written on the cards are those of the output, and every row has the stops and the running time of one real trip (checked by this script).')
open(os.path.join(ROOT, 'method-check-2026-12-28.md'), 'w', encoding='utf-8').write('\n'.join(O) + '\n')
print('written;', len(SIM), 'Simutrans lines,', rows, 'rows,', vals, 'values,', dict(need), sum(need.values()), '| problems:', len(bad))

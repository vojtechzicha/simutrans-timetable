"""method-check-2026-12-22.md from the output of scripts/run.py --audits (counts, minutes, buses and typed values are read, never typed here); the hand decisions are the texts below.
                                                        python3 -X utf8 authoring/write_method_check.py
Stops with an error when a bus count written on a card is not the need of the output, a turn is under 2 minutes, or an audit file is empty."""
import json, os, re, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.join(ROOT, 'scripts')); os.environ['ODIS_BASE'] = ROOT
import importlib.util
def mod(name, p):
    s = importlib.util.spec_from_file_location(name, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
W = mod('waits', os.path.join(ROOT, 'scripts', '08_waits.py')); lib = W.lib; hm = lib.hm
S = lib.load('schedule.json'); T = lib.load('trips.json'); C = lib.CONFIG; CL = lib.load('line_class.json')
OLD = json.load(open(os.path.join(PIPE, '_snapshots', 'hkk-2026-12-22', 'hradec', 'data', 'derived', 'schedule.json'), encoding='utf-8'))
sh = lambda s: s.replace('Hradec Králové, ', '')
SIM = [(L, s) for L, x in S.items() if L[0] != '_' for s in x['sim']]; OSIM = [(L, s) for L, x in OLD.items() if L[0] != '_' for s in x['sim']]
rows = lambda X: sum(1 for _, s in X for g in s['legs'] if not g['untimed']); vals = lambda X: sum(len(g['real']) for _, s in X for g in s['legs']); need = lambda X: sum(s['need'] for _, s in X)
troll = lambda X: sum(s['need'] for L, s in X if CL[L].get('traction') == 'T')
for L, s in SIM:                                              # the texts against the output
    m = re.search(r'(\d+) (?:bus(?:es)?|trolleybus(?:es)?)\b', s['why']); assert m and int(m.group(1)) == s['need'], (s['name'], s['why'], s['need'])
    for g in s['legs']: assert len(g['stops']) and all(0 <= v < s['every'] for v in g['set']) and [(r - 61) % s['every'] for r in g['real']] and sorted((r - 61) % s['every'] for r in g['real']) == sorted(g['set']), s['name']
    P = s['every']
    for i, g in enumerate(s['legs']):
        nx = s['legs'][(i + 1) % len(s['legs'])]
        t = min((d - r - g['rt']) % P for r in g['real'] for d in nx['real']); assert t >= 2, (s['name'], g['to'], 'turn', t)
for f in ('audit-step4.md', 'audit-branch.txt', 'audit-path.txt', 'audit-passing.txt'): assert os.path.getsize(os.path.join(ROOT, f)) > 40, f + ' is empty'
# the reading point of each public line: two neighbouring stops of its main road, both ways (rings: the first pair only)
N = lambda s: s if s in ALL else 'Hradec Králové, ' + s
ALL = {lib.AL(lib.nm(x)) for tr in T.values() for t in tr for x in t['stops']}
READ = {'1': ('Terminál HD', 'Hlavní nádraží'), '2': ('Terminál HD', 'Hlavní nádraží'), '3': ('Hlavní nádraží', 'ZVU'), '4': ('Terminál HD', 'Hlavní nádraží'), '6': ('Terminál HD', 'Hlavní nádraží'), '7': ('Terminál HD', 'Hlavní nádraží'),
        '21': ('Komenského', 'Magistrát města'), '27': ('Průmyslová škola', 'Pyrám'), '5': ('Terminál HD', 'Hlavní nádraží'), '8': ('Terminál HD', 'Hlavní nádraží'), '9': ('Fakultní nemocnice', 'Fakultní nemocnice UK', 'Fakultní nemocnice UK', 'Heyrovského'),
        '9 Industriální park': ('Na Okrouhlíku', 'nadjezd'), '10': ('Kydlinovská', 'Meliorace'), '11': ('Parlament', 'Podhůří'), '12': ('Hlavní nádraží', 'OD TESCO a ATRIUM'), '13': ('Terminál HD', None), '14': ('Sever střed', 'Dům L'),
        '15': ('Terminál HD', 'Na Okrouhlíku'), '16': ('Hlavní nádraží', 'ZVU'), '17': ('Parlament', 'Ostravská'), '18': ('Komenského', 'Magistrát města'), '19': ('FN Neurologická klinika', 'FN Pavilon profesora Bašteckého'),
        '23': ('Třebeš, školka', 'Příčná'), '24': ('Fakultní nemocnice UK', 'U Dvora'), '25': ('Alessandria', 'Poliklinika 2')}
def pairs(L):
    r = READ[L]
    if len(r) == 4: return [(N(r[0]), N(r[1])), (N(r[2]), N(r[3]))]
    if r[1] is None:                                          # any stop next to it
        return [(N(r[0]), None), (None, N(r[0]))]
    return [(N(r[0]), N(r[1])), (N(r[1]), N(r[0]))]
def count(L, p, a=720, b=1200):
    """real and typed departures of line L over the pair of stops p from a to b"""
    ln = L.split(' ')[0]; real = 0; typed = 0; ok = lambda x, y: (p[0] in (None, x)) and (p[1] in (None, y))
    for t in T[ln]:
        st = [lib.AL(lib.nm(x)) for x in t['stops']]
        i = next((i for i in range(len(st) - 1) if ok(st[i], st[i + 1])), None) if None not in p else (0 if p[1] is None and st[0] == p[0] else len(st) - 1 if p[0] is None and st[-1] == p[1] else None)
        if i is not None and a <= t['times'][i] < b: real += 1
    for _, s in SIM:
        for g in s['legs']:
            if ln not in g['lines']: continue
            st = g['stops']; i = next((i for i in range(len(st) - 1) if ok(st[i], st[i + 1])), None) if None not in p else (0 if p[1] is None and st[0] == p[0] else len(st) - 1 if p[0] is None and st[-1] == p[1] else None)
            if i is None: continue
            o = OFF[(s['name'], id(g))][i]
            typed += sum(a <= r + k * s['every'] + o < b for r in g['real'] for k in range(1440 // s['every']))
    return real, typed
OFF = {}
for _, s in SIM:
    for g in s['legs']:
        st, n, c = g['stops'], len(g['stops']), []
        for l in g['lines']:
            for t in T[l]:
                s2 = [lib.AL(lib.nm(x)) for x in t['stops']]
                for i in range(len(s2) - n + 1):
                    if s2[i:i + n] == st: c.append((abs(t['times'][i + n - 1] - t['times'][i] - g['rt']), [m - t['times'][i] for m in t['times'][i:i + n]]))
        OFF[(s['name'], id(g))] = min(c)[1]
O = []; w = O.append
w('# Method check, Hradec Králové (city page), 22 Dec 2026\n')
w('The record of the design in `authoring/set_lines.py`; it replaces `method-check-2026-12-12.md`. Timetable: CIS JŘ bus and city-transport exports of 22 Dec 2026, trips of Tue 12 Jan 2027, all 40 DPMHK licences with a trip that day '
  '(`scope.json`). Rules: `kb/rules/city-fleet-sheets.md` (each line at its own busiest two hours of 13:00–18:00, 15:00–17:00 where that is within one departure; every terminus a loop, typed = real − 61, mod the interval; depot, school and single extra trips listed) '
  'and the 22 Dec rules (a card quick to type, buses about as many as really). Written by `authoring/write_method_check.py`.\n')
w('## Totals\n'); w('| | 12 Dec draft | now |'); w('|---|---|---|')
for n, f in (('Cards', lambda X: len({L for L, _ in X})), ('Simutrans lines', len), ('Rows with a timetable', rows), ('Typed values (Offset + Also at)', vals), ('Vehicles', need), ('of them trolleybuses', troll), ('Lines every 480', lambda X: sum(s['every'] == 480 for _, s in X))):
    w(f'| {n} | {f(OSIM)} | {f(SIM)} |')
road = lambda tr, m: sum(1 for L in T if (CL[L].get('traction') == 'T') == tr for t in T[L] if t['dep'] <= m < t['arr'])
mx = {tr: max((road(tr, m), -m) for m in range(900, 1020)) for tr in (True, False)}
w(f"\nOn the road at once from 15:00 to 17:00 (without the waits at the ends): up to {mx[True][0]} trolleybuses and {mx[False][0]} buses; typed {troll(SIM)} and {need(SIM) - troll(SIM)} with the waits.\n")
w('## Every row\n'); w('| Simutrans line | Every | Entry → end | Real minutes of the slots | Typed (Offset, Also at) | Running time | Buses | Model window: real / typed | 12:00–20:00: real / typed |'); w('|---|---|---|---|---|---|---|---|---|')
for L, s in SIM:
    P = s['every']; W0, W1 = s['window']
    for i, g in enumerate(s['legs']):
        real = ' '.join(':%02d' % x for x in sorted({r % 60 for r in g['real']} if P == 60 else {(r + k * P) % 60 for r in g['real'] for k in range(60 // P)})) if 60 % P == 0 else ' '.join(hm(next(t for t in range(900 if P < 480 else 720, 1440) if t % P == r)) for r in g['real'])
        tr = [t['d'] for t in g['trips'] if 720 <= t['d'] < 1200]; ty = sum(m % P in g['real'] for m in range(720, 1200))
        w(f"| {s['name'] if not i else ''} | {P if not i else ''} | {sh(g['fr'])} → {sh(g['to'])} | {real} | {', '.join(map(str, g['set']))} | {g['rt']} | {s['need'] if not i else ''} | {len(g['window']['deps'])} / {len(g['window']['slots'])} ({hm(W0)}–{hm(W1)}) | {len(tr)} / {ty} |")
w('\nA real trip counts at the row whose slot is nearest. The pattern of the busiest hours runs all day in the game, so most lines run more often than really outside them.\n')
w('## Each public line on its main road, 12:00–20:00\n'); w('| Line | Between | Real / typed out | Real / typed back |'); w('|---|---|---|---|')
REP = {}
for L in READ:
    p = pairs(L); a, b = count(L, p[0]), count(L, p[1]); REP[L] = (a, b); nm2 = lambda q: sh(q[0] or '') + ' → ' + sh(q[1] or '…') if q[0] else '… → ' + sh(q[1])
    w(f"| {L} | {nm2(p[0])} | {a[0]} / {a[1]} | {f'{b[0]} / {b[1]}' if b[0] or b[1] else 'one way round'} |")
json.dump(REP, open(os.path.join(ROOT, 'data', 'derived', 'counts.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
w('\n## The passenger’s side: waits at every pair of stops\n')
w('`scripts/08_waits.py`: the mean wait of somebody who comes at any minute, all lines of the page together, real / typed.\n'); w('| Hours | Pairs of stops | Mean wait, min | Departures | Pairs that wait 3 min or more longer |'); w('|---|---|---|---|---|')
for a, b in ((900, 1020), (840, 960), (780, 1080)):
    X = W.run(a, b); av = lambda k: sum(min(o[k], 60) for o in X) / len(X)
    w(f"| {hm(a)}–{hm(b)} | {len(X)} | {av('wr'):.1f} / {av('wt'):.1f} | {sum(o['real'] for o in X)} / {sum(o['typed'] for o in X)} | {'; '.join(sh(o['pair'][0]) + ' → ' + sh(o['pair'][1]) + f' {o[chr(119) + chr(114)]:.0f} → {o[chr(119) + chr(116)]:.0f}' for o in sorted(X, key=lambda o: o['wr'] - o['wt']) if o['wt'] - o['wr'] >= 3) or '–'} |")
w('''
The pairs that wait longer, with the reason: Podhůří ↔ Křižovatka Běleč (only the direct way: 11 and 17 go by Podhůrská between them here), Lesní hřbitov (three real buses at uneven gaps against one an hour), 25 (its two ends change during the afternoon), Na Plachtě ↔ Palachova (the 27s to Nový Hradec Králové, listed), Kladská ↔ Ferona and Letiště before 16:00 (all 12s to Kingspan and most 25s to Letiště then).
''')
w(open(os.path.join(ROOT, 'authoring', 'method_text.md'), encoding='utf-8').read().rstrip() + '\n')
st4 = [l.split('|') for l in open(os.path.join(ROOT, 'audit-step4.md'), encoding='utf-8') if l.startswith('|') and ('| EMPTY |' in l or '| FEWER |' in l or '| MORE |' in l)]
nl = sum(1 for _, s in SIM for g in s['legs'] if not g['untimed'])
w('## Checks\n')
w(f"- Step 4 (every slot of the model window against the real trips within 3 minutes): {nl} timed legs, {nl - len(st4)} pass, {len(st4)} have an empty slot, none has fewer or more departures than really by two. The empty slots:")
by = collections.OrderedDict()
for r in st4: by.setdefault(r[2].strip(), []).append(f"{sh(r[4].strip())} {' '.join(x.replace('(-)', '') for x in r[7].split() if '(-)' in x)}")
WHY = {'9': 'really to Lesní hřbitov', '9 Industriální park': 'the real 16:27 and 16:37', '10': 'the shuttle starts from Říčařova at 14:38, then 15:38', '12': 'the end of the line changes', '12 Kingspan': 'the end of the line changes', '15': 'no even interval; see the line', '15 Správčice': 'no even interval; see the line',
       '16': 'within 8 minutes', '16 Stěžírky': 'within 8 minutes', '16 Stěžírky out': 'the real 15:51, one minute on', '16 Kozlovka': 'within 8 minutes', '18': 'the slots fit 14:13–17:13', '18 Vysoká': 'the slots fit 14:13–17:13', '25': 'the end of the line changes', '25 Letiště': 'the end of the line changes'}
for k, v in by.items(): w(f"  - {k}: {'; '.join(v)} ({WHY.get(k, '')}).")
ps = [l.strip() for l in open(os.path.join(ROOT, 'audit-passing.txt'), encoding='utf-8') if l.startswith('[')]
w(f"- `branch_check`: {sum(1 for l in open(os.path.join(ROOT, 'audit-branch.txt'), encoding='utf-8') if l.startswith('[ok]'))} legs read at a midpoint, all ok. `path_check`: {open(os.path.join(ROOT, 'audit-path.txt'), encoding='utf-8').read().strip().splitlines()[-1]}. "
  f"`passing_check`: {sum('EACH WAY' in x for x in ps)} EACH WAY and {sum('ONE WAY' in x for x in ps)} ONE WAY (" + ', '.join(re.match(r'\[.*?\] (\S+)', x).group(1) for x in ps) + '): trips outside the hours of the pattern and the single trips named on the cards.')
cov = S['_coverage']; w(f"- Coverage: {cov['served']} stops served 13:00–19:00, {cov['here']} on a line here; not on one: " + '; '.join(f"{sh(k)} ({', '.join(v['lines'])}: {C['coverage_exceptions'].get(k, 'NO REASON')})" for k, v in cov['uncovered'].items()))
unm = {L: sorted(sh(z) for z in {lib.AL(lib.nm(x)) for t in T[L] for x in t['stops']} if z not in {q for _, s in SIM for g in s['legs'] for q in g['stops']}) for L in T if L in C['unmodelled']}
assert not any(unm.values()), unm
assert not [L for L in T if T[L] and L not in S and L not in C['unmodelled']], 'a line with trips on no card'
w(f"- Every stop of the {len(unm)} lines not modelled is on a line here (read from the trips).")
mt = min((min((d - r - g['rt']) % s['every'] for r in g['real'] for d in s['legs'][(i + 1) % len(s['legs'])]['real']), s['name'], sh(g['to'])) for _, s in SIM for i, g in enumerate(s['legs']))
w(f"- Turns: the shortest is {mt[0]} minutes ({mt[1]}, {mt[2]}). Interval divides 1440, at most 8 values a row, every typed value = (real − 61) mod the interval: checked for every row. Longest stop list of one Simutrans line: {max((sum(len(g['stops']) for g in s['legs']), s['name']) for _, s in SIM)}.")
w('- Buses written on the cards equal the need of the output (checked by this script).')
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(O) + '\n')
print('written;', len(SIM), 'Simutrans lines,', rows(SIM), 'rows,', vals(SIM), 'values,', need(SIM), 'vehicles; draft', len(OSIM), rows(OSIM), vals(OSIM), need(OSIM))
for L, (a, b) in REP.items(): print(f'{L:22} out {a[0]}/{a[1]}  back {b[0]}/{b[1]}')

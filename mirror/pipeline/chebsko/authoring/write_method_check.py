"""Writes method-check-2026-12-28.md: per line the real trips 12:00-20:00 with the typed departure each one gets, the departures no real trip is nearest to, the reason of the choice (R, by hand), the buses, the
run-ons and the flags of the checks explained; and through-links.tsv. Rerun after scripts/run.py:  python3 -X utf8 authoring/write_method_check.py [--table]   (--table prints the line table of the report only)"""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); TABLE = '--table' in sys.argv
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json')
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60); n_ = lambda z: lib.AL(lib.nm(z)); LB = lambda L: lib.CONFIG['line_labels'].get(L, L)
def ab(s):
    for a, b in (('Cheb, autobusové nádraží', 'Cheb'), ('Mariánské Lázně, autobusová stanice', 'Mar. Lázně'), ('železniční stanice', 'žst'), ('autobusová stanice', 'AS'), ('rozcestí', 'rozc.'), ('náměstí', 'nám.'), ('Františkovy Lázně', 'Fr. Lázně'), ('Mariánské Lázně', 'ML')): s = s.replace(a, b)
    return s
PAIR = collections.defaultdict(list)
for tr in T.values():
    for t in tr:
        z = [n_(x) for x in t['stops']]
        for a, b, p, q in zip(z, z[1:], t['times'], t['times'][1:]): PAIR[a, b].append(q - p)
RUNS = []
for L, x in S.items():
    for s in x['sim']:
        for i, g in enumerate(s['legs']):
            if g['untimed']: continue
            c = [0]
            for a, b in zip(g['stops'], g['stops'][1:]): d = sorted(PAIR[a, b]) or [1]; c.append(c[-1] + d[len(d) // 2])
            o = [round(v * g['rt'] / c[-1]) for v in c]
            for r in g['real']:
                for m in range(r % s['every'], 1330, s['every']):
                    if m >= 600: RUNS.append((L, g['lines'], s['name'], i, m, g, o))
def best(t, L):
    """the typed departure nearest to a real trip on the road they share: at least half of the trip's stops, the more the better"""
    st = [n_(z) for z in t['stops']]; B = None
    for (l, ln, nme, i, m, g, o) in RUNS:
        if L not in ln and l != L: continue
        R_ = g['stops']; k = 0; hit = []
        for z, tm in zip(st, t['times']):
            if z in R_[k:]: k = R_.index(z, k); hit.append((k, tm)); k += 1
        if len(hit) < max(2, .5 * len(st)): continue
        j, tm = hit[0]; d = m + o[j] - tm; key = (abs(d) - 40 * len(hit) / len(st), nme, i, m)
        if B is None or key < B[0]: B = (key, d, nme, i, m, st[-1] in R_, g)
    return B
R, JOINS, CHECKS = {}, '', ''
RF = os.path.join(ROOT, 'authoring', 'reasons.py')
if os.path.exists(RF): exec(open(RF, encoding='utf-8').read())
if TABLE:
    print('| Line | Real 12-20 | Simutrans line | Every | Minutes at both ends 12-20 | Buses | Typed 12-20 |'); print('|---|---|---|---|---|---|---|')
    for L, x in S.items():
        n = sum(720 <= t['dep'] < 1200 for t in T[L])
        for s in x['sim']:
            rows = [g for g in s['legs'] if not g['untimed']]; at = lambda g: [m for m in range(720, 1200) if m % s['every'] in g['real']]
            w = lambda g: (':' + ' :'.join('%02d' % r for r in sorted({m % 60 for m in at(g)}))) if 60 % s['every'] == 0 else ' '.join(map(hm, at(g)))
            print(f"| {LB(L)} | {n} trips | {s['name']} | {s['every']} | " + '; '.join(f"{ab(g['fr'])} {w(g)}" for g in rows) + f" | {s['need']} | {' / '.join(str(len(at(g))) for g in rows)} |"); n = ''
    sys.exit()
out = []; W = out.append; A = [s for x in S.values() for s in x['sim']]
W('# Method check, Chebsko, 28 Dec 2026'); W('')
W('Timetable: CIS JŘ export of 25 Dec 2026 (bus and city files), Tuesday 12 Jan 2027. Real trips: every trip that leaves its first stop 12:00-20:00. "Typed" is the departure nearest to the trip on the road they share (minutes later +, earlier -). Nothing was designed for this page before.'); W('')
W(f"Totals: {len(S)} public lines with a card, {len(A)} Simutrans lines ({sum(s['every'] == 480 for s in A)} every 480), {sum(len(s['legs']) for s in A)} rows, {sum(len(g['real']) for s in A for g in s['legs'])} typed values, {sum(s['need'] for s in A)} buses."); W('')
for L in S:
    W(f'## {LB(L)}'); W(''); W(R.get(L, 'NO REASON YET')); W('')
    for s in S[L]['sim']:
        W(f"- **{s['name']}** every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}: " + '; '.join(f"{ab(g['fr'])} " + ('empty' if g['untimed'] else ' '.join(hm(m) for m in range(720, 1200) if m % s['every'] in g['real'])) + f" → {ab(g['to'])} ({g['rt']} min)" for g in s['legs']))
    W(''); used = set(); W('| Real trip | Typed |'); W('|---|---|')
    for t in sorted((t for t in T[L] if 720 <= t['dep'] < 1200), key=lambda t: t['dep']):
        b = best(t, L)
        if b: used.add((b[2], b[3], b[4]))
        W(f"| {t['sp']}: {hm(t['dep'])} {ab(n_(t['fr']))} → {ab(n_(t['to']))} {hm(t['arr'])} | " + (f"{b[2]} {hm(b[4])} from {ab(b[6]['fr'])}, {b[1]:+d}" + ('' if b[5] else ', ends on the way') if b and abs(b[1]) <= 60 else 'left out') + ' |')
    free = [f"{nme} {ab(g['fr'])} {hm(m)}" for l, ln, nme, i, m, g, o in RUNS if l == L and 720 <= m < 1200 and (nme, i, m) not in used]
    W('')
    if free: W('Departures no real trip of the line is nearest to: ' + ', '.join(free) + '.'); W('')
W('## Lines without a card'); W('')
for L in T:
    if L not in S: W(f'- **{LB(L)}**: ' + R.get(L, 'NO REASON YET') + ' Trips of the day: ' + ', '.join(f"{t['sp']} {hm(t['dep'])} {ab(n_(t['fr']))} → {ab(n_(t['to']))} {hm(t['arr'])}" for t in T[L]) + '.')
W(''); W('## Run-ons'); W(''); W(JOINS or 'NOT WRITTEN'); W(''); W('## Checks'); W(''); W(CHECKS or 'NOT WRITTEN')
open(os.path.join(ROOT, 'method-check-2026-12-28.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(len(out), 'lines; without a reason:', [L for L in T if L not in R])

"""method-check-2026-12-28.md: per line the real trips 12:00-20:00 each way, what is typed near each (minutes later +, earlier -), what is left off, buses, the hand decisions (WHY). Run after scripts/run.py.
(after domazlicko/authoring/write_method_check.py)    python3 -X utf8 authoring/write_method_check.py [--far: only list the trips more than 10 minutes from a typed bus]"""
import collections, json, os, sys
FAR = '--far' in sys.argv
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
T = lib.load('trips.json'); S = lib.load('schedule.json'); hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
R = {L: [([lib.AL(lib.nm(x)) for x in t['stops']], t['times'], t['sp'], t['lic']) for t in tr] for L, tr in T.items()}
exec(open(os.path.join(ROOT, 'authoring', 'check_texts.py'), encoding='utf-8').read()) if os.path.exists(os.path.join(ROOT, 'authoring', 'check_texts.py')) else None      # WHY, CHECKS
if 'WHY' not in globals(): WHY = {}; CHECKS = ''
def off(ls, st, rt):
    o = []
    for i, z in enumerate(st):
        d = sorted(tm[s.index(z, s.index(st[0]))] - tm[s.index(st[0])] for l in ls for s, tm, _, _ in R[l] if st[0] in s and z in s[s.index(st[0]):]); o.append(d[len(d) // 2] if d else round(rt * i / max(1, len(st) - 1)))
    return o
TY = []
for L, x in S.items():
    if L[0] == '_': continue
    for y in x['sim']:
        for k, g in enumerate(y['legs']):
            if g['untimed']: continue
            o = off(g['lines'], g['stops'], g['rt'])
            for m0 in g['real']:
                for m in range(m0 % y['every'], 1440, y['every']): TY.append((y['name'], k, g['stops'], [m + v for v in o]))
def near(st, tm):
    c = []
    for n, k, s, t in TY:
        for ia0, a in enumerate(st[:max(1, len(st) // 3)]):
            if a in s:
                ia = s.index(a); far = [z for z in st[ia0 + 1:] if z in s[ia + 1:]]
                if far: c.append((far[-1] != st[-1], -st.index(far[-1]), abs(t[ia] - tm[ia0]), t[ia] - tm[ia0], n, far[-1]))
                break
    if not c: return 'no typed bus on this road'
    g = [x for x in c if not x[0]]; b = min(g, key=lambda x: x[2]) if g else None; h = min([x for x in c if x[1] <= -len(st) // 2] or c, key=lambda x: x[2])
    if b and b[2] <= h[2] + 15: return f'{b[4]}, {b[3]:+d}'
    return f'{h[4]}, {h[3]:+d}, as far as {h[5]}'
IN = lambda m: 720 <= m < 1200
if FAR:
    import re
    for L in S:
        if L[0] == '_': continue
        for st, tm, sp, lc in sorted(R[L], key=lambda t: t[1][0]):
            if IN(tm[0]):
                v = near(st, tm); m = re.search(r', ([+-]\d+)', v)
                if not m or abs(int(m[1])) > 10 or 'as far' in v: print(L, sp, hm(tm[0]), st[0], '>', st[-1], hm(tm[-1]), '|', v)
    sys.exit()
out = ['# Method check, Českolipsko, 28 Dec 2026', '', 'Timetable: CIS JŘ export of 25 Dec 2026, service day Tue 12 Jan 2027. Real trips: every trip that leaves its first stop 12:00-20:00. Typed: the departures in the same eight hours. '
 'The last column is the typed departure nearest to the trip on the road they share (minutes later +, earlier -).', '',
 'Bus counts follow each bus round with the slowest real trip of 12:00-18:00 on the road (authoring/check_design.py, SLOW).', '']
n = sum(len(x['sim']) for L, x in S.items() if L[0] != '_'); b = sum(y['need'] for L, x in S.items() if L[0] != '_' for y in x['sim']); rw = sum(len(y['legs']) for L, x in S.items() if L[0] != '_' for y in x['sim'])
e4 = [y for L, x in S.items() if L[0] != '_' for y in x['sim'] if y['every'] == 480]; vals = sum(len(g['real']) for L, x in S.items() if L[0] != '_' for y in x['sim'] for g in y['legs'])
tw = sum(y['need'] for L, x in S.items() if len(L) == 6 and L[0] != '_' for y in x['sim'])
out += ['## Totals', '', f'{len([L for L in S if L[0] != "_"])} public lines, {n} Simutrans lines, {rw} rows, {vals} typed times, {len(e4)} lines every 480, {b} buses. Of these the regional lines have {b - tw} and the town lines {tw}. The real regional trips of 12:00-20:00 need 58 buses when every bus may take any trip that starts in the village where it stands (48 trips are on the road at once at 14:15); the town lines 17 (17 at once at 13:25).', '', '## Line by line', '']
SUM = []
for L, x in S.items():
    if L[0] == '_': continue
    lab = lib.CONFIG.get('line_labels', {}).get(L, L); out += [f'### {lab}', '', WHY[L], '']
    A = [t for t in sorted(R[L], key=lambda t: t[1][0]) if IN(t[1][0])]
    for y in x['sim']:
        r = []
        for g in y['legs']:
            if g['untimed']: r.append(f"{g['fr']} empty to {g['to']}, {g['rt']} min"); continue
            r.append(f"{g['fr']} {' '.join(hm(m) for m in range(720, 1200) if m % y['every'] in g['real'])} → {g['to']} ({g['rt']} min)")
        out.append(f"**{y['name']}** every {y['every']}, {y['need']} bus{'es' if y['need'] > 1 else ''}: " + '; '.join(r) + '.  ')
    odd = sum(t[2] % 2 for t in A); f = [g for y in x['sim'] for g in y['legs'] if not g['untimed']]
    out += ['', f'Real trips: {odd} with an odd number, {len(A) - odd} with an even one (the two directions).', '', '| Real trip | Typed |', '|---|---|']
    for st, tm, sp, lc in A: out.append(f'| {hm(tm[0])} {st[0]} → {st[-1]} {hm(tm[-1])} ({sp}) | {near(st, tm)} |')
    out.append('')
out += ['## Through links', '', 'See `through-links.tsv`: seven links leave 12:00-20:00. Typed: 225 -> 207 at Hlavní nádraží, six times, as MHD Česká Lípa 225 + 207. Dropped: 456 + 251 (19:12 / 19:15 at Česká Lípa). Without a mark, seen in the timetable or on the live map: 253 / 283 (17:46 / 17:48 Ždírec), 474 / 457 (11:29 / 11:30 Nový Bor), 451 / 455 (Česká Lípa), 439 / 269 (Zákupy, škola), 224 / 225 (once, 11:15): apart, named on the card where it matters.', '']
out += [CHECKS]
open(os.path.join(ROOT, 'method-check-2026-12-28.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('method check written', len(out), 'lines')
REP = os.environ.get('REPORT')
if REP:
    rows = []
    for L, x in S.items():
        if L[0] == '_': continue
        A = [t for t in R[L] if IN(t[1][0])]; o = sum(t[2] % 2 for t in A)
        for i, y in enumerate(x['sim']):
            f = [g for g in y['legs'] if not g['untimed']]; n = [sum(1 for m in range(720, 1200) if m % y['every'] in g['real']) for g in f]
            mins = ' / '.join((f"{g['fr']} " + (' '.join(':%02d' % (m % 60) for m in g['real']) if y['every'] == 60 else ' '.join(hm(m) for m in range(720, 1200) if m % y['every'] in g['real']))) for g in f)
            rows.append(f"| {y['name']} | {y['every']} | {mins} | {y['need']} | {f'{o} / {len(A) - o}' if i == 0 else ''} | {' / '.join(map(str, n))} |")
    open(REP, 'w', encoding='utf-8').write('\n'.join(rows))

"""Writes method-check-2026-12-22.md: per line the real trips 12:00-20:00 with the slot each one gets, the slots with no real bus, the reason of the choice (R, by hand),
the buses of the 12 Dec draft and now, and the check flags explained. Rerun after scripts/run.py --audits:  python3 -X utf8 authoring/write_method_check.py"""
import json, os, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json')
OLD = {k: v for k, v in json.load(open(os.path.join(PIPE, '_snapshots', 'vys-2026-12-22', 'velkomeziricsko', 'data', 'derived', 'schedule.json'), encoding='utf-8')).items() if k[0] != '_'}
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60); n_ = lambda z: lib.AL(lib.nm(z)); LB = lambda L: lib.CONFIG['line_labels'].get(L, L)
def ab(s):
    for a, b in (('autobusová stanice', 'AS'), ('autobusové nádraží', 'AN'), ('železniční stanice', 'žst'), ('rozcestí', 'rozc.'), ('náměstí', 'nám.')): s = s.replace(a, b)
    return s
PAIR = collections.defaultdict(list)
for tr in T.values():
    for t in tr:
        z = [n_(x) for x in t['stops']]
        for a, b, p, q in zip(z, z[1:], t['times'], t['times'][1:]): PAIR[a, b].append(q - p)
def offs(g):
    o = [0]
    for a, b in zip(g['stops'], g['stops'][1:]): d = sorted(PAIR[a, b]) or [1]; o.append(o[-1] + d[len(d) // 2])
    return [round(v * g['rt'] / o[-1]) for v in o]
RUNS = collections.defaultdict(list)
for x in S.values():
    for s in x['sim']:
        for g in s['legs']:
            if g['untimed']: continue
            o = offs(g)
            for q in g['real']:
                for m in range(q, 1200, s['every']):
                    if m >= 720 - g['rt']:
                        for l in g['lines']: RUNS[l].append((s['name'], m, g, o))
def meet(t, r):
    st = [n_(z) for z in t['stops']]; name, m, g, o = r; R = g['stops']; best = None
    for i, z in enumerate(st):
        for j, w in enumerate(R):
            if z != w: continue
            c, k = 0, j
            for u in st[i:]:
                if u in R[k:]: k = R.index(u, k); c += 1
            if best is None or c > best[0]: best = (c, m + o[j] - t['times'][i], st[-1] in R[j:])
    return best if best and best[0] >= min(3, len(st)) else None
exec(open(os.path.join(ROOT, 'authoring', 'reasons.py'), encoding='utf-8').read())     # R {line: reason}, TAIL (joins, checks)
out = ['# Method check, Velkomeziříčsko · Bystřicko, 22 Dec 2026', '',
 'Timetable: CIS JŘ export of 22 Dec 2026, service day Tue 12 Jan 2027. Real trips: every trip that leaves its first stop 12:00-20:00. Typed: the departures in the same eight hours. "Now" is the slot nearest to the trip on the road they share '
 '(minutes later +, earlier -). The draft of 12 Dec is in `_snapshots/vys-2026-12-22/velkomeziricsko`; its method check is `method-check-2026-12-12.md`.', '']
W = out.append
tot = lambda X: (sum(len(x['sim']) for x in X.values()), sum(len(s['legs']) for x in X.values() for s in x['sim']), sum(len(g['real']) for x in X.values() for s in x['sim'] for g in s['legs']), sum(s['need'] for x in X.values() for s in x['sim']))
a, b = tot(OLD), tot(S)
W('## Totals'); W(''); W('| | Draft of 12 Dec | Now |'); W('|---|---|---|')
for k, x, y in zip(('Simutrans lines', 'Rows', 'Typed values', 'Buses'), a, b): W(f'| {k} | {x} | {y} |')
W('')
for L, x in S.items():
    K = {'846120': '846001'}.get(L, L); o = sum(s['need'] for s in OLD[K]['sim']) if K in OLD else 0
    W(f"### {LB(L)} – {', '.join(x['lics'])}"); W(''); W(R[L]); W('')
    W(f"Buses {o} → {sum(s['need'] for s in x['sim'])}. " + ' '.join(f"**{s['name']}** every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}: " + '; '.join(f"{ab(g['fr'])} {' '.join(hm(m) for m in range(720, 1200) if m % s['every'] in g['real'])} → {ab(g['to'])} ({g['rt']} min)" for g in s['legs'] if not g['untimed']) + '.' for s in x['sim'])); W('')
    used = set(); rows = []
    for t in sorted((t for t in T[L] if 720 <= t['dep'] < 1200), key=lambda t: t['dep']):
        c = sorted(((abs(m[1]), -m[0], m, r) for r in RUNS[L] if (m := meet(t, r))), key=lambda z: z[:2])
        if c:
            q = min((z for z in c if z[0] <= c[0][0] + 3), key=lambda z: z[1]); used.add((q[3][0], q[3][2]['fr'], q[3][1]))
            w = f"{q[3][0]}: {ab(q[3][2]['fr'])} {hm(q[3][1])}, {q[2][1]:+d}" + ('' if q[2][2] else ', ends on the way') if q[0] <= 65 else 'left off'
        else: w = 'left off'
        rows.append(f"| {hm(t['dep'])} {ab(n_(t['fr']))} → {ab(n_(t['to']))} {hm(t['arr'])} | {w} |")
    W('| Real trip | Now |'); W('|---|---|'); out.extend(rows)
    free = sorted({(r[0], ab(r[2]['fr']), r[1]) for r in RUNS[L] if r[1] >= 720 and (r[0], r[2]['fr'], r[1]) not in used and r[0] in [s['name'] for s in x['sim']]})
    if free: W(''); W('Slots no real trip of the line is nearest to: ' + ', '.join(f'{n} {f} {hm(m)}' for n, f, m in free) + '.')
    W('')
W(TAIL)
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(len(out), 'lines;', a, '→', b)

"""Writes method-check-2026-12-22.md: per line the real trips 12:00-20:00 with the slot each one gets, the slots with no real bus, the reason of the choice (REASON in method_reasons.py, by hand),
the buses of the 12 Dec draft and now. Rerun after scripts/run.py --audits:  python3 -X utf8 authoring/write_method_check.py"""
import json, os, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json')
OP = os.path.join(PIPE, '_snapshots', 'vys-2026-12-22', 'zdarsko', 'data', 'derived', 'schedule.json')
OLD = {k: v for k, v in json.load(open(OP, encoding='utf-8')).items() if k[0] != '_'}
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60); n_ = lambda z: lib.AL(lib.nm(z)); LB = lambda L: lib.CONFIG['line_labels'].get(L, L)
def ab(s):
    for a, b in (('autobusová stanice', 'AS'), ('autobusové nádraží', 'AN'), ('železniční stanice', 'žst'), ('rozcestí', 'rozc.'), ('náměstí', 'nám.'), ('Žďár nad Sázavou', 'Žďár'), ('Nové Město na Moravě', 'Nové Město'), ('Bystřice nad Pernštejnem', 'Bystřice')): s = s.replace(a, b)
    return s
TR = [([n_(x) for x in t['stops']], t['times']) for L, tr in T.items() for t in tr if (L, t['sp']) != ('185', 6)]       # 185/6 stands 5 minutes at Přibyslav
def offs(g):
    """minutes of every stop of a row: from the real trip that runs most of it, joined parts from the next one"""
    st = g['stops']; o = [0]; i = 0
    while i < len(st) - 1:
        best = None
        for n, tm in TR:
            for a in [k for k, z in enumerate(n) if z == st[i]]:
                k = 0
                while i + k + 1 < len(st) and a + k + 1 < len(n) and n[a + k + 1] == st[i + k + 1]: k += 1
                if k and (best is None or k > best[0]): best = (k, [tm[a + q] - tm[a] for q in range(1, k + 1)])
        k, d = best or (1, [2]); o += [o[-1] + x for x in d]; i += k
    return o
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
R = {}; HEAD = TAIL = ''
exec(open(os.path.join(ROOT, 'authoring', 'method_reasons.py'), encoding='utf-8').read())      # R, HEAD, TAIL
out = ['# Method check, Žďársko, 22 Dec 2026', '', HEAD.strip(), '']
W = out.append
tot = lambda X: (sum(len(x['sim']) for x in X.values()), sum(1 for x in X.values() for s in x['sim'] if s['every'] == 480), sum(len(s['legs']) for x in X.values() for s in x['sim']), sum(len(g['real']) for x in X.values() for s in x['sim'] for g in s['legs']), sum(s['need'] for x in X.values() for s in x['sim']))
a, b = tot(OLD), tot(S)
W('## Totals'); W(''); W('| | Draft of 12 Dec | This design |'); W('|---|---|---|')
for k, x, y in zip(('Simutrans lines', 'of them every 480', 'Rows', 'Typed values', 'Buses'), a, b): W(f'| {k} | {x} | {y} |')
W(''); W('## Line by line'); W('')
for L, x in S.items():
    o = sum(s['need'] for s in OLD[L]['sim']) if L in OLD else 0
    W(f"### {LB(L)} – {', '.join(x['lics'])}"); W(''); W(R.get(L, '')); W('')
    W(f"Buses {o} → {sum(s['need'] for s in x['sim'])}. " + ' '.join(f"**{s['name']}** every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}: " + '; '.join(f"{ab(g['fr'])} {' '.join(hm(m) for m in range(720, 1200) if m % s['every'] in g['real'])} → {ab(g['to'])} ({g['rt']} min)" for g in s['legs'] if not g['untimed']) + '.' for s in x['sim'])); W('')
    used = set(); rows = []
    for t in sorted((t for t in T[L] if 720 <= t['dep'] < 1200), key=lambda t: t['dep']):
        c = sorted(((abs(m[1]), -m[0], m, r) for r in RUNS[L] if (m := meet(t, r))), key=lambda z: z[:2])
        if c:
            q = min((z for z in c if z[0] <= c[0][0] + 3), key=lambda z: z[1]); used.add((q[3][0], q[3][2]['fr'], q[3][1]))
            w = f"{q[3][0]}: {ab(q[3][2]['fr'])} {hm(q[3][1])}, {q[2][1]:+d}" + ('' if q[2][2] else ', ends on the way') if q[0] <= 65 else 'left off'
        else: w = 'left off'
        rows.append(f"| {hm(t['dep'])} {ab(n_(t['fr']))} → {ab(n_(t['to']))} {hm(t['arr'])} | {w} |")
    W('| Real trip | Typed as |'); W('|---|---|'); out.extend(rows)
    free = sorted({(r[0], ab(r[2]['fr']), r[1]) for r in RUNS[L] if r[1] >= 720 and (r[0], r[2]['fr'], r[1]) not in used and r[0] in [s['name'] for s in x['sim']]})
    if free: W(''); W('Slots no real trip of the line is nearest to: ' + ', '.join(f'{n} {f} {hm(m)}' for n, f, m in free) + '.')
    W('')
W(TAIL.strip())
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(len(out), 'lines;', a, '→', b)

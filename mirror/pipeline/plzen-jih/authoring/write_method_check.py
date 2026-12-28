"""Writes method-check-2026-12-22.md: per line the real trips 12:00-20:00 with the typed departure each one gets, the typed departures with no real bus, the reason of the choice (R in method_notes.py, by hand),
the totals. Rerun after scripts/run.py --audits:  python3 -X utf8 authoring/write_method_check.py   (from plzen-jih/)"""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); RAW = '--raw' in sys.argv
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json'); hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60); n_ = lambda z: lib.AL(lib.nm(z))
def ab(s):
    for a, b in (('Plzeň, Terminál Hlavní nádraží', 'Plzeň TH'), ('autobusová stanice', 'AS'), ('železniční stanice', 'žst'), ('rozcestí', 'rozc.'), ('náměstí', 'nám.'), ('u čerpací stanice', 'čerp. st.')): s = s.replace(a, b)
    return s
PAIR = collections.defaultdict(list)
for tr in T.values():
    for t in tr:
        z = [n_(x) for x in t['stops']]
        for a, b, p, q in zip(z, z[1:], t['times'], t['times'][1:]): PAIR[a, b].append(q - p)
RUNS = []
for L, x in S.items():
    for s in x['sim']:
        prev = None
        for g in s['legs']:
            q0 = g['real'] if not g['untimed'] else [m + prev[1] for m in prev[0]]; prev = (q0, g['rt'])
            if str(g.get('note', '')).startswith('empty'): continue
            o = [0]
            for a, b in zip(g['stops'], g['stops'][1:]): d = sorted(PAIR[a, b]) or [1]; o.append(o[-1] + d[len(d) // 2])
            o = [round(v * g['rt'] / o[-1]) for v in o]
            for q in q0:
                for m in range(q % s['every'], 1290, s['every']):
                    if m >= 640: RUNS.append((s['name'], L, m, g['stops'], o, g['untimed']))
def meet(t, r):
    st = [n_(z) for z in t['stops']]; name, L, m, R, o, u = r; best = None
    for i, z in enumerate(st):
        for j, w in enumerate(R):
            if z != w: continue
            c, k = 0, j
            for a in st[i:]:
                if a in R[k:]: k = R.index(a, k); c += 1
            if best is None or c > best[0]: best = (c, m + o[j] - t['times'][i], st[-1] in R[j:], len(st))
    return best if best and best[0] >= min(3, len(st)) else None
exec(open(os.path.join(ROOT, 'authoring', 'method_notes.py'), encoding='utf-8').read())       # HEAD, R {line: reason}, TAIL
sims = [s for x in S.values() for s in x['sim']]; out = [HEAD.strip(), '', '## Totals', '']; W = out.append
W(f"{len(S)} public lines with a card, {len(sims)} Simutrans lines, {sum(not g['untimed'] for s in sims for g in s['legs'])} timed rows, {sum(len(g['real']) for s in sims for g in s['legs'])} typed values, {sum(s['need'] for s in sims)} buses, {sum(s['every'] == 480 for s in sims)} lines every 480. "
  'The real trips 12:00-20:00 need 56 buses when every bus may run every line, 95 when each line has its own.'); W(''); W('## Line by line'); W('')
used = set(); body = {}
for L in T:
    rows = []
    for t in sorted((t for t in T[L] if 720 <= t['dep'] < 1200), key=lambda t: t['dep']):
        c = [(abs(m[1]) + 12 * (1 - m[0] / m[3]) * 3 + (0 if r[1] == L else 4), m, r) for r in RUNS if (m := meet(t, r))]
        if c:
            _, m, r = min(c, key=lambda z: z[0]); w = f"{r[0]}: {ab(r[3][0])} {hm(r[2])}, {m[1]:+d} min" + ('' if m[2] else ', change on the way to the end') if abs(m[1]) <= 70 else 'none'
            if abs(m[1]) <= 45: used.add((r[0], r[3][0], r[2]))
        else: w = 'none'
        rows.append(f"| {t['sp']} | {hm(t['dep'])} {ab(n_(t['fr']))} → {ab(n_(t['to']))} {hm(t['arr'])} | {w} |")
    body[L] = rows
for L in T:
    x = S.get(L); W(f"### {L} – {(x or lib.load('line_class.json')[L])['name']}"); W(''); W(R.get(L, '')); W('')
    if x:
        for s in x['sim']: W(f"- **{s['name']}** every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}: " + '; '.join(f"{ab(g['fr'])} {' '.join(hm(m) for m in range(720, 1200) if m % s['every'] in g['real'])} → {ab(g['to'])} ({g['rt']} min)" if not g['untimed'] else f"{'empty' if str(g['note']).startswith('empty') else 'on as ' + g['lines'][0]} → {ab(g['to'])} ({g['rt']} min)" for g in s['legs']))
        W('')
    W('| Trip | Real | Nearest typed departure on its road |'); W('|---|---|---|'); out.extend(body[L]); W('')
    if x:
        free = sorted({(r[0], ab(r[3][0]), r[2]) for r in RUNS if r[1] == L and not r[5] and 720 <= r[2] < 1200 and (r[0], r[3][0], r[2]) not in used})
        if free: W('Typed departures no real trip is nearest to: ' + ', '.join(f'{n} {f} {hm(m)}' for n, f, m in free) + '.'); W('')
W(TAIL.strip())
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(len(out), 'lines')

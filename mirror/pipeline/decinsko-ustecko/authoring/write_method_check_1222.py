"""Writes method-check-2026-12-22.md: totals, the choices made by hand, and per public line the real trips 12:00-20:00 each way with their distance to the nearest typed slot.
python3 -X utf8 authoring/write_method_check_1222.py [--dev]   (after scripts/run.py --audits; --dev only prints the distances)"""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'derived'); ld = lambda f: json.load(open(os.path.join(D, f), encoding='utf-8'))
S, R, T, M = ld('schedule.json'), ld('reading.json'), ld('trips.json'), ld('row_minutes.json'); COV = S.pop('_coverage'); CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8')); lab = CF['line_labels']
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60); G = collections.defaultdict(list)
for x in S.values():
    for s in x['sim']:
        prev = None
        for g, tt in zip(s['legs'], M[s['name']]):
            if tt is None: prev = None; continue                         # an empty run
            q = [(m + prev[1]) % s['every'] for m in prev[0]] if g['untimed'] else g['real']; prev = (q, g['rt'])
            for L in g['lines']: G[L].append((s, g, q, tt))
TR = {L: [dict(S=r['stops'], t=t['times'], sp=t['sp']) for r, t in zip(R[L]['rows'], T[L])] for L in T}
def near(L, r):
    """minutes from a real trip to the nearest typed bus of its line: read at the first stop both serve, the rows that serve the trip's own first stop first, then those that go to its real end"""
    best = None
    for s, g, q, tt in G[L]:
        st = g['stops']; com = [i for i, x in enumerate(r['S']) if x in st]
        if len(com) < 2: continue
        a, b = com[0], com[-1]; j = len(st) - 1 - st[::-1].index(r['S'][b]); i = st.index(r['S'][a])
        if i >= j: continue
        for m in q:
            P = s['every']; d = ((m + tt[i] - r['t'][a]) + P // 2) % P - P // 2; k = (a > 0, r['S'][-1] not in st, abs(d), s['name'])
            if best is None or k < best[0]: best = (k, d)
    return best and best[1]
odd = lambda sp: int(sp) % 2 == 1
def lines():
    for L in sorted(T, key=lambda k: (len(k), k)):
        rows = [r for r in TR[L] if 720 <= r['t'][0] < 1200]; f = lambda z: ' '.join(hm(r['t'][0]) + ('' if (d := near(L, r)) == 0 else ' (none)' if d is None else ' (%+d)' % d) for r in z) or '–'
        O, B = [r for r in rows if odd(r['sp'])], [r for r in rows if not odd(r['sp'])]; sims = {}; tO = tB = 0
        for s, g, q, tt in G[L]:
            sims[s['name']] = (s['every'], s['need']); n = sum(1 for m in q for t in range(m, 1440, s['every']) if 720 <= t < 1200)
            def same(r):
                z = [g['stops'].index(x) for x in r['S'] if x in g['stops']]; return sum(1 if b > a else -1 for a, b in zip(z, z[1:])) > 0
            c = collections.Counter(odd(r['sp']) for r in TR[L] if same(r))
            if c[True] >= c[False]: tO += n
            else: tB += n
        yield L, sims, O, B, tO, tB, f(O), f(B)
if __name__ == '__main__':
    if '--dev' in sys.argv:
        for L, sims, O, B, tO, tB, a, b in lines(): print(L, len(O), len(B), 'typed', tO, tB, '|', a, '||', b)
        sys.exit()
    A = [s for x in S.values() for s in x['sim']]
    o = open(os.path.join(ROOT, 'authoring', 'method_text_1222.md'), encoding='utf-8').read()
    o = o.replace('{TOTALS}', f'{len(A)} Simutrans lines, {sum(not g["untimed"] for s in A for g in s["legs"])} timed rows ({sum(g["untimed"] for s in A for g in s["legs"])} untimed), {sum(len(g["real"]) for s in A for g in s["legs"])} typed departures (Offset + Also at), {sum(s["need"] for s in A)} buses, '
        f'{sum(s["every"] == 480 for s in A)} every-480 lines ({", ".join(s["name"] for s in A if s["every"] == 480)}).')
    t = ['| Line | Simutrans lines | buses | real out / back | typed out / back | real departures out | back |', '|---|---|---|---|---|---|---|']
    for L, sims, O, B, tO, tB, a, b in lines():
        t.append(f"| {lab.get(L, L)} | {'; '.join(f'{n} every {e}' for n, (e, _) in sims.items()) or 'not typed'} | {'; '.join(str(b_) for _, b_ in sims.values()) or '–'} | {len(O)} / {len(B)} | {tO} / {tB} | {a} | {b} |")
    o = o.replace('{LINES}', '\n'.join(t)).replace('{STOPS}', '\n'.join(f'- {k} ({", ".join(v["lines"])}): {v["why"]}' for k, v in COV['uncovered'].items()))
    open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write(o); print(o.count('\n'), 'lines')

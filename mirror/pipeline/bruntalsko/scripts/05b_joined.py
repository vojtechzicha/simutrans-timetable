"""After the shared 05_schedule: the rows typed for a joined run (02c_joined) get the real line numbers back -> data/derived/schedule.json.
lines: the public lines the row carries, in order; change: [[index in the stop list, line], ...]; off_min: minutes from the row's first stop to each stop;
trips: the real trips of the run (licence, trip number), the first one timed. Then the need of every Simutrans line, from its own slots: each departure runs as long as its real trip does (the row's median time only where it has no trip of its own),
and the buses that arrive on one row take the departures of the next row in turn, with the row's minimum turn (2 min; less only where the timetable itself turns the line's own
bus closer, set per row in set_lines). Buses = (running + waiting) / interval. The shared slot_need uses one median per row, which breaks real 2-minute turns.
Run after 05_schedule:  python3 -X utf8 scripts/05b_joined.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PIPE = os.path.dirname(ROOT)
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
from lib import load, save, nm, AL
S = load('schedule.json'); J = load('joined.json'); n = 0
for L, x in S.items():
    if L[0] == '_': continue
    for y in x['sim']:
        for g in y['legs']:
            ks = [q for q in g['lines'] if q in J]
            if not ks: continue
            t = J[ks[0]][0]; st = [AL(nm(z)) for z in t['stops']]; n += 1
            assert g['stops'] == st and all([AL(nm(z)) for z in J[q][0]['stops']] == st for q in ks), (y['name'], g['fr'])
            g['joined'] = ks; g['parts'] = [p for q in ks for p in J[q][0]['parts']]; g['change'] = t['change']; g['off_min'] = [m - t['times'][0] for m in t['times']]
            g['lines'] = list(dict.fromkeys(l for q in ks for l in J[q][0]['lines'])) + [l for l in g['lines'] if l not in J and l not in {x for q in ks for x in J[q][0]['lines']}]
for L, v in json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8'))['lines'].items():      # full_rt of set_lines: every departure of the row runs the row's own time
    for c, y in zip(v['sim'], S.get(L, {}).get('sim', [])):
        assert c['name'] == y['name'] and len(c['legs']) == len(y['legs']), c['name']
        for q, g in zip(c['legs'], y['legs']):
            if q.get('full_rt'): assert q['fr'] == g['fr'] and not g['untimed'], c['name']; g['full_rt'] = True
T = load('trips.json'); BY = {(t['lic'], t['sp']): t for tr in T.values() for t in tr}
def durations(g, P):
    """the running time of each slot of a timed row, from the real trip on it (12:00-20:00 first)"""
    out = {}
    if P < 480 or g.get('full_rt'): return {r: g['rt'] for r in g['real']}          # an interval stands for all its trips: the full run; so does a row built on a longer road than some of its trips take (full_rt)
    for r in g['real']:
        own = [t for t in g.get('trips', []) if min((t['d'] - r) % P, (r - t['d']) % P) <= 3]
        own.sort(key=lambda t: (not 720 <= t['d'] < 1200, t['dev'])); d = next((J[q][0]['times'][-1] - J[q][0]['times'][0] for q in g.get('joined', []) if (J[q][0]['times'][0] - r) % P == 0), None)
        if own and not g.get('joined'):
            t = BY.get((own[0]['lic'], own[0]['sp'])); st = [AL(nm(z)) for z in t['stops']] if t else []
            if g['fr'] in st and g['to'] in st[st.index(g['fr']) + 1:]:
                i = st.index(g['fr']); q = [j for j in range(i + 1, len(st)) if st[j] == g['to']]
                j = q[-1] if g['stops'].count(g['to']) > 1 + (g['fr'] == g['to']) or g['fr'] == g['to'] else q[0]
                if st[i:j + 1].count(g['to']) == g['stops'][1:].count(g['to']) + (g['fr'] == g['to']): d = t['times'][j] - t['times'][i]
            elif g.get('knot_stop') and g['stops'].count(g['to']) == 1 and g['knot_stop'] in st and g['to'] in st[st.index(g['knot_stop']) + 1:]:      # a trip that starts on the way: the run to there, then its own
                i = st.index(g['knot_stop']); d = g['kr'] + t['times'][st.index(g['to'], i + 1)] - t['times'][i]
        out[r] = g['rt'] if d is None else d
    return out
def need(y):
    P = y['every']; legs = y['legs']; n = max(len(g['real']) for g in legs if not g['untimed']); tot = 0; waits = {}
    i0 = next(i for i, g in enumerate(legs) if not g['untimed']); lg = legs[i0:] + legs[:i0]; arr = None
    dep = {i: sorted(g['real']) for i, g in enumerate(lg) if not g['untimed']}
    assert len({len(v) for v in dep.values()}) == 1, (y['name'], 'rows with different numbers of departures')
    dur = {i: durations(g, P) for i, g in enumerate(lg) if not g['untimed']}
    for i, g in enumerate(lg):
        if g['untimed']: continue
        a = [r + dur[i][r] for r in dep[i]]; tot += sum(dur[i].values()); j = (i + 1) % len(lg)
        while lg[j]['untimed']: a = [x + lg[j]['rt'] for x in a]; tot += lg[j]['rt'] * n; j = (j + 1) % len(lg)
        D = dep[j]; best = None
        for k in range(n):
            w = []
            for q, x in enumerate(sorted(z % P for z in a)):
                v = (D[(q + k) % n] - x) % P
                while v < lg[j]['lay']: v += P
                w.append(v)
            if best is None or sum(w) < sum(best): best = w
        tot += sum(best); waits.setdefault(lg[j]['fr'], []); waits[lg[j]['fr']] += best
        g['dur'] = [dur[i][r] for r in dep[i]]
    assert tot % P == 0, (y['name'], tot, P)
    return tot // P, waits
ch = []
for L, x in S.items():
    if L[0] == '_': continue
    for y in x['sim']:
        k, w = need(y)
        if k != y['need']: ch.append(f"{y['name']} {y['need']} -> {k}")
        y['need'] = k; y['waits'] = {a: sorted(b) for a, b in w.items()}; y['how'] = 'row by row, real running times'
save('schedule.json', S); print(n, 'joined rows; buses', sum(y['need'] for L, x in S.items() if L[0] != '_' for y in x['sim']), '; other than the shared count:', ', '.join(ch))

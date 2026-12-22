"""method-check-2026-12-22.md from the derived files: per public line the real trips 12:00-20:00 each way, what is typed, the real trips further than 10 minutes from a slot, the buses of the
12 Dec draft and now, and the decision (DEC below, written by hand).    python3 -X utf8 authoring/write_method_check.py [--table]"""
import collections, json, os, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); TABLE = '--table' in sys.argv
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
hm = lib.hm; T = lib.load('trips.json'); S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; COV = lib.load('schedule.json')['_coverage']; CF = lib.CONFIG
OLD = {k: v for k, v in json.load(open(os.path.join(PIPE, '_snapshots', 'hkk-2026-12-22', 'rychnovsko', 'data', 'derived', 'schedule.json'), encoding='utf-8')).items() if k[0] != '_'}
R = {L: [(t, [lib.nm(z) for z in t['stops']], t['times']) for t in tr] for L, tr in T.items()}
for L, p in CF.get('cross_trips', {}).items(): R[L] = [(t, [lib.nm(z) for z in t['stops']], t['times']) for t in json.load(open(lib.rel(p), encoding='utf-8'))[L]]
IN = lambda m: 720 <= m < 1200
LEGS = collections.defaultdict(list)
for x in S.values():
    for s in x['sim']:
        for g in s['legs']:
            for l in g['lines']: LEGS[l].append((s, g))
def off(g, z):
    st = g['stops']; d = [tm[s.index(z, s.index(st[0]))] - tm[s.index(st[0])] for l in g['lines'] for _, s, tm in R[l] if st[0] in s and z in s[s.index(st[0]):]]
    return round(statistics.median(d)) if d else round(g['rt'] * st.index(z) / (len(st) - 1))
def rc(L, a, b): return sum(1 for _, s, tm in R[L] if a in s and b in s[s.index(a) + 1:] and IN(tm[s.index(a)]))
def tc(L, a, b):
    n = 0
    for s, g in LEGS[L]:
        st = g['stops']
        if a in st and b in st[st.index(a) + 1:]: n += sum(1 for q in g['real'] for m in range((q + off(g, a)) % s['every'], 1440, s['every']) if IN(m))
    return n
def stretch(L):
    """the busiest pair of neighbouring stops 12:00-20:00, both ways together: (a, b, real a-b, b-a, typed a-b, b-a)"""
    P = collections.Counter()
    for _, s, tm in R[L]:
        for a, b, m in zip(s, s[1:], tm):
            if IN(m) and a != b: P[tuple(sorted((a, b)))] += 1
    best = None
    for (a, b), n in P.most_common(40):
        v = (rc(L, a, b), rc(L, b, a)); k = (min(v), sum(v))
        if best is None or k > best[0]: best = (k, a, b, *v)
    if not best: return None
    _, a, b, x, y = best; return a, b, x, y, tc(L, a, b), tc(L, b, a)
def far(L, W=10):
    near, out = 0, []
    for t, s, tm in sorted(R[L], key=lambda x: x[2][0]):
        if not IN(tm[0]): continue
        d = 999
        for y, g in LEGS[L]:
            com = [z for z in s if z in g['stops']]
            if len(com) < 2 or com[-1] not in g['stops'][g['stops'].index(com[0]) + 1:]: continue
            m = tm[s.index(com[0])] - off(g, com[0])
            d = min([d] + [abs((m - q + y['every'] // 2) % y['every'] - y['every'] // 2) for q in g['real']])
        if d <= W: near += 1
        else: out.append(f"{hm(tm[0])} {s[0].split(', ')[-1]} → {s[-1].split(', ')[-1]}" + (f' ({d} min)' if d < 999 else ''))
    return near, out
DEC = json.load(open(os.path.join(ROOT, 'authoring', 'decisions.json'), encoding='utf-8'))
W = []; w = W.append; nm = CF['line_labels']; need = lambda D, L: sum(s['need'] for s in D.get(L, {}).get('sim', []))
sims = [s for x in S.values() for s in x['sim']]; olds = [s for x in OLD.values() for s in x['sim']]
cnt = lambda q: (len(q), sum(len(s['legs']) for s in q), sum(s['every'] == 480 for s in q), sum(s['need'] for s in q))
w('# Method check, Rychnovsko, 22 Dec 2026\n')
w('Timetable: export of 22 Dec 2026, Tuesday 12 Jan 2027. Written by `authoring/write_method_check.py`; the decisions are hand-written in `authoring/decisions.json`.\n')
w('| | Simutrans lines | rows | every 480 | buses |\n|---|---|---|---|---|'); w('| draft of 12 Dec | %d | %d | %d | %d |' % cnt(olds)); w('| now | %d | %d | %d | %d |\n' % cnt(sims))
w(DEC['_head'] + '\n'); w('## Busiest stretch of every line, 12:00–20:00\n'); w('Real and typed departures each way at the first stop named, all Simutrans lines of the number together.\n')
tab = ['| Line | Stretch | Real | Typed | Buses draft → now |', '|---|---|---|---|---|']
for L in T:
    q = stretch(L)
    if L not in S or not LEGS[L]: continue
    n = need(S, L)
    if not q: tab.append(f"| {nm.get(L, L)} | mornings only | 0 / 0 | see below | {need(OLD, L)} → {n if n else 'on another card'} |"); continue
    a, b, x, y, u, v = q
    tab.append(f"| {nm.get(L, L)} | {a} – {b} | {x} / {y} | {u} / {v} | {need(OLD, L)} → {n if n else 'on another card'} |")
W += tab
if TABLE:
    print('\n'.join(tab)); print(cnt(olds), cnt(sims)); sys.exit()
w('\n' + DEC['_table'] + '\n'); w('## Line by line\n')
for L in T:
    w(f'### {nm.get(L, L)}\n')
    if L not in S or not LEGS[L]: w('Not modelled. ' + CF['unmodelled'][L] + '\n'); continue
    w(DEC[L] + '\n')
    for d, name in ((1, 'odd trip numbers'), (0, 'even')):
        tr = sorted((tm[0], s[0].split(', ')[-1], s[-1].split(', ')[-1]) for t, s, tm in R[L] if t['sp'] % 2 == d and IN(tm[0]))
        w(f'- Real, {name}: ' + ('; '.join(f'{hm(m)} {a} → {b}' for m, a, b in tr) or 'none') + '.')
    for s in {id(s): s for s, g in LEGS[L]}.values():
        w(f"- **{s['name']}**, every {s['every']}, {s['need']} bus{'es' if s['need'] > 1 else ''}: " + '; '.join(
            (f"as {'/'.join(g['lines'])} " if len({q for h in s['legs'] for q in h['lines']}) > 1 else '') + f"{g['fr'].split(', ')[-1]} → {g['to'].split(', ')[-1]} "
            + (g['note'] + f" ({g['rt']} min)" if g['untimed'] else '') + ' '.join(hm(m) for q in g['real'] for m in range(q, 1200, s['every']) if m >= 720) + (f" ({g['rt']} min, typed {' '.join(map(str, sorted(g['set'])))})" if not g['untimed'] else '') for g in s['legs']) + '.')
    near, out = far(L); w(f"- Of the real trips leaving 12:00–20:00, {near} are within 10 minutes of a slot" + (', further: ' + '; '.join(out) if out else '') + '.')
    w(f"- Buses {need(OLD, L)} → {need(S, L) or 'on another card'}.\n")
w('## Stops left off\n')
for z, v in COV['uncovered'].items(): w(f"- {z} ({', '.join(nm.get(l, l) for l in v['lines'])}): {v['why']}")
open(os.path.join(ROOT, 'method-check-2026-12-22.md'), 'w', encoding='utf-8').write('\n'.join(W) + '\n'); print('written', len(W), 'lines')

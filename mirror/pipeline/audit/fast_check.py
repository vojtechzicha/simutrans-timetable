"""Fast buses that no typed row runs:  python3 -X utf8 audit/fast_check.py <sheet> [<sheet> ...] [--all]   (owner's rule of 22 Dec 2026, kb/rules/bus-sheets.md "Fast buses are typed")
A real trip leaving 12:00-20:00 is fast when it calls at no more than half of the stops, or needs a fifth less time (8 minutes at least) and fewer stops, than the middle one of the slower trips between the same
two ends (at least three such trips, on any line of the named sheets). Trips with the same ends and nearly the same road (two stops apart) are one group. A group counts as typed when some row runs between the same two ends with
no more than the group's stops + 2. Printed: groups not typed, the ones with three trips or more first (they may fit an interval); fewer stay named on the card. --all also prints the typed groups.
Read the list by hand: a trip that only leaves out a few villages or takes a short cut is no fast bus."""
import collections, json, os, statistics, sys
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ALL = '--all' in sys.argv; SH = [a for a in sys.argv[1:] if a[0] != '-']
os.environ['ODIS_BASE'] = os.path.join(PIPE, SH[0]); sys.argv = sys.argv[:1]; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import importlib, lib
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60); trips = []; rows = []; seen = set()
for s in SH:
    os.environ['ODIS_BASE'] = os.path.join(PIPE, s); importlib.reload(lib); D = os.path.join(PIPE, s, 'data', 'derived'); ld = lambda f: json.load(open(os.path.join(D, f), encoding='utf-8'))
    lab = json.load(open(os.path.join(PIPE, s, 'config.json'), encoding='utf-8')).get('line_labels', {})
    for L, tr in ld('trips.json').items():
        for t in tr:
            if (t['lic'], t['sp']) in seen or len(t['stops']) < 2: continue
            seen.add((t['lic'], t['sp'])); trips.append((s, lab.get(L, L), [lib.AL(lib.nm(x)) for x in t['stops']], t['times'], f"{t['lic']}/{t['sp']}"))
    for L, x in ld('schedule.json').items():
        if L[0] == '_': continue
        for y in x['sim']:
            for g in y['legs']:
                if g.get('stops'): rows.append((y['name'], [q if isinstance(q, str) else q[0] for q in g['stops']]))
where = collections.defaultdict(list)          # stop -> trips that call there, with the place in the trip
for i, (s, l, st, tm, n) in enumerate(trips):
    for j, z in enumerate(st): where[z].append((i, j))
G = collections.defaultdict(list)
for i, (s, l, st, tm, n) in enumerate(trips):
    if not 720 <= tm[0] < 1200 or tm[-1] - tm[0] < 20: continue
    a, b = st[0], st[-1]; end = collections.defaultdict(list); cmp = []
    for k, j in where[b]: end[k].append(j)
    for k, j in where[a]:
        if k == i: continue
        q = [e for e in end.get(k, []) if e > j]
        if q: cmp.append((q[0] - j + 1, trips[k][3][q[0]] - trips[k][3][j]))
    if len(cmp) < 3: continue
    ms, mt = statistics.median(c[0] for c in cmp), statistics.median(c[1] for c in cmp); d = tm[-1] - tm[0]
    if len(st) <= ms / 2 or (d <= 0.8 * mt and mt - d >= 8 and len(st) < ms): G[(s, l, a, b)].append((len(st), d, ms, mt, tm[0], n))
out = []
for (s, l, a, b), v in G.items():
    while v:                                     # nearly the same road = one group
        v.sort(); g = [x for x in v if x[0] - v[0][0] <= 2]; v = [x for x in v if x not in g]; n = max(x[0] for x in g)
        ty = sorted({r for r, st in rows if a in st and b in st[st.index(a) + 1:] and st.index(b, st.index(a) + 1) - st.index(a) + 1 <= n + 2})
        out.append((bool(ty), -len(g), s, l, a, b, g, ty))
for t, _, s, l, a, b, g, ty in sorted(out, key=lambda x: x[:4]):
    if t and not ALL: continue
    print(f"{'typed ' if t else 'NOT TYPED'} {len(g)}x {s} {l}: {a} -> {b}: {g[0][0]} of {int(g[0][2])} stops, {g[0][1]} for {int(g[0][3])} min | " + ', '.join(f'{hm(x[4])}' for x in sorted(g, key=lambda x: x[4])) + (f" | {', '.join(ty)}" if ty else ''))
print(len(out), 'groups,', sum(not o[0] for o in out), 'not typed,', sum(not o[0] and o[1] <= -3 for o in out), 'of them with three trips or more')

"""The stops of every Pardubice (DPMP) Simutrans line as it is modelled -> data/pardubice_stops.json {card id: [{sim, line, fr, to, stops,
times, other, show}]}, in building order (the order the stop entries are typed), both ways.

Source: the trips of the sheet's day (pipeline/pardubice, state 2026-12-15: CIS JŘ JDF of 11 Dec 2026, Tue 15 Dec; line 90 Fri 18 Dec)
and the schedule rows of network.json. As olomouc_stops.py: the route variant of a row is the one its own typed minutes belong to. The
trips of the DPMP line that run from the row's stop to its end (also trips that pass them) and leave at the row's real minutes (+-1)
between 14:00 and 18:00 (else 13:00-19:00, else the whole day; line 20 around 7:30) vote; the trip nearest 16:15 breaks a tie. Every
other variant of the row in 13:00-19:00 is kept in `other` with its times, for the card ("Not this variant").
Checks printed: each leg starts at the row's stop and ends at its end; the legs of a line join up; fewer than 256 entries a line;
every stop served 13:00-19:00 by a DPMP line is on a modelled stop list (or is listed).   python3 -I kraj/pardubice_stops.py"""
import collections, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
D = '2026-12-15'; P = os.path.join(PIPE, 'pardubice')
S = json.load(open(os.path.join(P, 'states', D + '.json'), encoding='utf-8'))
T = json.load(open(os.path.join(P, 'data', 'derived', D, 'trips.json'), encoding='utf-8'))
N = json.load(open(os.path.join(P, 'data', 'derived', D, 'network.json'), encoding='utf-8'))
def nm(s):            # as 03_network.py: full stop names, no abbreviations
    s = S['stop_names'].get(s, s)
    for a, b in S['stop_name_expansions']: s = s.replace(a, b)
    if ',' in s and ', ' not in s: s = s.replace(',', ', ')
    return re.sub(r'\s+', ' ', s).strip()
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
DEPOT = set(S['depot_stops'])
R = {L: [[(nm(x), t['times'][i]) for i, x in enumerate(t['stops'])] for t in v['trips']] for L, v in T.items()}
out = {}; bad = []
# the pairs of ends each Simutrans line models: a trip whose own ends are another Simutrans line's pair belongs to that line, not here
PAIRS = {x['id']: {frozenset((r['stop'], r['to'])) for r in x['rows']} for x in N['simutrans']}
SIBS = {x['id']: [y['id'] for y in N['simutrans'] if y['line'] == x['line'] and y['id'] != x['id']] for x in N['simutrans']}
# a stop no other line serves, on some trips of the row (one of them at a typed minute): the row takes the variant that stops there
PREFER = {('line-17', 'Srch, točna'): 'Globus, parkoviště', ('line-12', 'Hlavní nádraží'): 'Černá za Bory, u pošty', ('line-12', 'Černá za Bory'): 'Drozdice'}

def leg(sim, line, fr, to, every, real, t0):
    P_ = []
    for t in R[line]:
        ns = [x for x, _ in t]
        if fr not in ns or ns[0] in DEPOT or ns[-1] in DEPOT: continue
        own = frozenset((ns[0], ns[-1]))
        if own not in PAIRS[sim] and any(own in PAIRS[y] for y in SIBS[sim]): continue
        i = ns.index(fr)
        j = [k for k in range(i + 1, len(ns)) if ns[k] == to]
        if j: P_.append((tuple(ns[i:(j[-1] if fr == to else j[0]) + 1]), t[i][1]))
    if not P_: bad.append((sim, fr, to)); return None
    near = lambda m: (m - t0 + 720) % 1440 - 720
    W0 = None
    for lo, hi in ((-120, 120), (-180, 180), (-1440, 1440)):      # widen until a trip leaves at a typed minute (every-480 rows)
        W = [(s, m) for s, m in P_ if lo <= near(m) < hi]; W0 = W0 or W
        hit = [(s, m) for s, m in W if any((m - r) % every in (0, 1, every - 1) for r in real)]
        if hit: break
    hit = hit or W0
    pf = PREFER.get(('line-' + sim, fr))
    if pf and any(pf in s for s, _ in hit): hit = [(s, m) for s, m in hit if pf in s]
    c = collections.Counter(s for s, _ in hit); top = max(c.values())
    exact = lambda m: any((m - r) % every == 0 for r in real)
    best = min((x for x in hit if c[x[0]] == top), key=lambda x: (not exact(x[1]), abs(near(x[1]) - 15)))[0]
    win = lambda m: -180 <= near(m) < 180
    other = collections.defaultdict(list)
    for s, m in P_:
        if s != best and win(m): other[s].append(m)
    mine = sorted(m for s, m in P_ if s == best and win(m))
    return dict(sim=sim, line=line, fr=fr, to=to, stops=list(best), times=[hm(m) for m in mine], show=True,
                other=[dict(times=[hm(m) for m in sorted(v)], without=[x for x in best if x not in s], also=[x for x in s if x not in best])
                       for s, v in sorted(other.items(), key=lambda kv: min(kv[1]))])

for s in N['simutrans']:
    t0 = S.get('line_t0', {}).get(s['line'], S['t0'])
    for r in s['rows']:
        g = leg(s['id'], s['line'], r['stop'], r['to'], r['every'], r['real'], t0)
        if g: out.setdefault('line-' + s['id'], []).append(g)

for k, v in out.items():
    for x in v: print(k, x['fr'], '->', x['to'], len(x['stops']), 'stops; leaves', ' '.join(x['times'][:9]), '| other:',
                      [(o['times'], '-', o['without'], '+', o['also']) for o in x['other']])
print('NOT FOUND', bad)
# each leg runs from its row's stop to its end, and the legs of a line join up (each starts where the one before ends)
for k, v in out.items():
    for i, g in enumerate(v):
        if g['stops'][0] != g['fr'] or g['stops'][-1] != g['to']: print('ENDS DO NOT MATCH', k, g['fr'], '->', g['to'])
        nx = v[(i + 1) % len(v)]
        if g['to'] != nx['fr']: print('DOES NOT JOIN', k, g['to'], '->', nx['fr'])
    n = sum(len(g['stops']) - 1 for g in v) if len(v) > 1 or v[0]['fr'] == v[0]['to'] else len(v[0]['stops'])
    if n >= 256: print('256 OR MORE ENTRIES', k, n)
print('entries per Simutrans line, most:', max((sum(len(g['stops']) - 1 for g in v), k) for k, v in out.items()))
# coverage: every stop a DPMP line on the sheet serves 13:00-19:00 is on a modelled stop list
lines = [L for g in S['groups'].values() for L in g]
srv = collections.defaultdict(set)
for L in lines:
    for t in R[L]:
        if t[0][0] in DEPOT or t[-1][0] in DEPOT: continue
        if any(780 <= m < 1140 for _, m in t[:1]):
            for n_, _ in t: srv[n_].add(L)
on = {x for v in out.values() for g in v for x in g['stops']}
print('stops served 13-19:', len(srv), '| on a modelled stop list:', len(set(srv) & on))
print('NOT on any modelled stop list:', sorted((n_, sorted(L, key=int)) for n_, L in srv.items() if n_ not in on))
json.dump(out, open(os.path.join(HERE, 'data', 'pardubice_stops.json'), 'w', encoding='utf-8'), ensure_ascii=False)

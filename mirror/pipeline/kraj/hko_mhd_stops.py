"""The stops of every Havířov / Karviná / Orlová town Simutrans line as it is modelled -> data/hko_mhd_stops.json {card id: [{sim, line, fr,
to, stops, times, other, show, untimed}]}, in building order (the order the stop entries are typed), both ways.

Source: pipeline/havirov-karvina-orlova, state 2026-12-15 (CIS JŘ JDF of 11 Dec 2026, Tue 15 Dec): data/derived/2026-12-15/{roster,schedule,
trips}.json. As pardubice_stops.py: the route variant of a timed leg is the one its own typed minutes belong to. The trips of the leg's
lines that run from the leg's stop to its end (also trips that only pass them: a leg read at core points) and leave the stop at the leg's
real minutes (+-1) in 13:00-19:00 (else 12:00-20:00, else the whole day) vote; the trip nearest 16:00 breaks a tie. A leg whose stops the
designer fixed (stops_from: the slot's own trip) keeps them. Untimed legs take the commonest run in 13:00-19:00. A stop merged for the
pipeline (terminus_alias: Podlesí, Těšínská = Podlesí, autobusové nádraží) keeps its own name: a leg starts where its trips start.
Checks printed: legs start and end at their stops, fewer than 256 entries a Simutrans line, every stop the lines serve 13:00-19:00 is on a
modelled stop list.   python3 -I kraj/hko_mhd_stops.py"""
import collections, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
P = os.path.join(PIPE, 'havirov-karvina-orlova'); ST = '2026-12-15'
D = os.path.join(P, 'data', 'derived', ST); ld = lambda n: json.load(open(os.path.join(D, n), encoding='utf-8'))
C = json.load(open(os.path.join(P, 'states', ST + '.json'), encoding='utf-8'))
R = ld('roster.json'); S = ld('schedule.json'); T = ld('trips.json')
AL = C['terminus_alias']; al = lambda x: AL.get(x, x)
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
def town(L): return next(t for t in C['towns'] if any(a <= int(L) <= b for a, b in t['lines']))['name']
def nm(L, s):
    """as the pipeline's nm_for: the line's own town prefix dropped, abbreviations expanded"""
    s = s.replace(',,', ',')
    t = town(L)
    if s.startswith(t + ','): s = s[len(t) + 1:]
    for k, v in C.get('stop_name_fixed', {}).items():
        if s == k: s = v
    for a, b_ in C['stop_name_expansions']: s = s.replace(a, b_)
    s = re.sub(r',(?=\S)', ', ', s); return re.sub(r'\s+', ' ', s).replace(' ,', ',').strip()
RUNS = {L: [[(nm(L, x), t['times'][i]) for i, x in enumerate(t['stops'])] for t in tr] for L, tr in T.items()}
DEPOT = set(C.get('depot_stops', []))

def parts(lines, fr, to):
    """every run of the lines' trips from fr to to (fr or its alias where the trip starts): (stops, minute at fr)"""
    out = []
    for L in lines:
        for t in RUNS.get(L, []):
            ns = [x for x, _ in t]
            if ns[0] in DEPOT or ns[-1] in DEPOT: continue
            idx = [k for k, x in enumerate(ns) if x == fr or (k == 0 and al(x) == fr)]
            for i in idx:
                j = [k for k in range(i + 1, len(ns)) if ns[k] == to or (k == len(ns) - 1 and al(ns[k]) == to)]
                if fr == to: j = [k for k in range(i + 1, len(ns)) if ns[k] == to or (k == len(ns) - 1 and al(ns[k]) == to)][-1:]
                if j: out.append((tuple(ns[i:j[0] + 1]), t[i][1], L)); break
    return out

def leg(cid, sim, g, every, real, fixed=None, untimed=False, line=None):
    fr, to, lines = g['fr'], g['to'], g.get('lines') or [line]
    P_ = parts(lines, fr, to)
    if not P_ and fixed: P_ = [(tuple(fixed), 0, lines[0])]          # a slot made of split real trips (501B: 17:00 to Lutyně, on at 17:28)
    if not P_: print('NOT FOUND', cid, sim, fr, '->', to, lines); return None
    near = lambda m: abs(m - 960)
    hit = []
    if not untimed and every:
        for lo, hi in ((780, 1140), (720, 1200), (0, 1440)):
            hit = [(s, m) for s, m, _ in P_ if lo <= m < hi and any(min((m - r) % every, (r - m) % every) <= 1 for r in real)]
            if hit: break
    if not hit: hit = [(s, m) for s, m, _ in P_ if 780 <= m < 1140] or [(s, m) for s, m, _ in P_]
    c = collections.Counter(s for s, _ in hit); top = max(c.values())
    exact = lambda m: not every or any((m - r) % every == 0 for r in real)
    best = min((x for x in hit if c[x[0]] == top), key=lambda x: (not exact(x[1]), near(x[1])))[0]
    if fixed: best = tuple(fixed)
    mine = sorted(m for s, m, _ in P_ if s == best and 780 <= m < 1140)
    other = collections.defaultdict(list)
    for s, m, _ in P_:
        if s != best and 780 <= m < 1140: other[s].append(m)
    st = list(best)
    if st[0] != fr and al(st[0]) == fr: pass          # a leg read from the aliased stop keeps the real first stop (Podlesí, Těšínská)
    return dict(sim=sim, line=lines[0], fr=st[0], to=st[-1], stops=st, times=[hm(m) for m in mine], show=bool(fixed is None and not untimed),
                untimed=untimed, other=[dict(times=[hm(m) for m in sorted(v)], without=[x for x in best if x not in s], also=[x for x in s if x not in best])
                                        for s, v in sorted(other.items(), key=lambda kv: min(kv[1]))])

out = {}
OV = C['line_overrides']
for L, B in R['branches'].items():
    cid = 'l' + L
    for b in B['branches']:
        if b.get('override'):
            sim = b['name']
            ov = next(x for x in OV[L]['lines'] if x['name'] == sim)
            for g, og in zip(b['legs'], ov['legs']):
                fixed = g['stops'] if og.get('stops_from') else None
                if fixed: g = dict(g, lines=sorted({l for l, _ in og['stops_from']}))
                x = leg(cid, sim, g, g.get('every') or 0, [r % (g.get('every') or 1440) for r in g.get('real', [])], fixed, g.get('untimed'), L)
                if x: out.setdefault(cid, []).append(x)
        else:
            a, z = b['a'], b['b']; auto = [x for x in B['branches'] if not x.get('name')]
            sim = f"{L}{'ABCDEF'[auto.index(b)]}" if len(auto) > 1 else L          # as the pipeline names them (04_roster sl_name)
            rows = [r for r in S[L] if r.get('every') and {al(r['fr']), al(r['to'])} == {al(a), al(z)} and (a != z or al(r['fr']) == al(r['to']))]
            if b.get('circular'): rows = [r for r in S[L] if r.get('every') and al(r['fr']) == al(r['to']) == al(a)][:1]
            for r in rows:
                g = dict(fr=r['fr'], to=r['to'], lines=[L])
                x = leg(cid, sim, g, r['every'], r['real'])
                if x: out.setdefault(cid, []).append(x)
for k, v in out.items():
    for x in v: print(k, x['sim'], '|', x['fr'], '->', x['to'], len(x['stops']), 'stops; leaves', ' '.join(x['times'][:8]), '| other:', [(o['times'][:4], '-', o['without'][:3], '+', o['also'][:3]) for o in x['other']][:3])
# checks: < 256 entries a Simutrans line; coverage of the stops served 13:00-19:00
by = collections.defaultdict(list)
for k, v in out.items():
    for x in v: by[(k, x['sim'])].append(x)
mx = 0
for k, v in by.items():
    n = sum(len(g['stops']) for g in v) - sum(1 for i, g in enumerate(v) if v[(i + 1) % len(v)]['stops'][0] == g['stops'][-1])
    mx = max(mx, n)
    if n >= 256: print('256 OR MORE ENTRIES', k, n)
print('most entries in one Simutrans line:', mx)
srv = collections.defaultdict(set)
for L, rr in RUNS.items():
    for t in rr:
        if t[0][0] in DEPOT or t[-1][0] in DEPOT: continue
        if any(780 <= m < 1140 for _, m in t):
            for n_, _ in t: srv[n_].add(L)
on = {x for v in out.values() for g in v for x in g['stops']}
print('stops served 13-19:', len(srv), '| on a stop list:', len(set(srv) & on))
print('NOT on any stop list:', sorted((n_, sorted(L)) for n_, L in srv.items() if n_ not in on))
json.dump(out, open(os.path.join(HERE, 'data', 'hko_mhd_stops.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

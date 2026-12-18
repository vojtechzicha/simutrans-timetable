"""Claims check of the Kladno town lines sheet -> audit-claims.txt and data/derived/ghosts.json (run by scripts/run.py --audits).
1. Every real trip is typed at most once: a trip (licence, trip number) within 3 minutes of a slot of two timed legs, of the same or of two
   Simutrans lines, is listed. 05_schedule shares trips only among legs read between the same points, so a full-line leg and a short or
   variant leg could otherwise both stand for one trip.
2. Every typed slot is a real departure at its own terminal: each timed leg's slots 13:00-19:00 against the real trips that leave that stop
   in the leg's direction (every trip of the leg's lines that passes fr and later core_to, with its via / notvia / starts), matched one to one
   within 3 minutes over all legs read between the same points (602 and 602 + 601 share náměstí Svobody -> Ronovka). A slot left over has no
   real bus leaving there. For a leg read at a knot the times the schedule stands for are knot times minus the running time, so a trip that
   starts at the knot is no departure at the terminal: such a slot is listed, with the real trip it meets at the knot (since 17 Dec 2026;
   before, the check took the schedule's own trips, knot reading included, and missed them). Split into slots inside the Simutrans line's own
   window and outside it (the pattern repeating beyond the hours it stands for).
1b. Two typed departures for one bus (added 17 Dec 2026 after the review): two typed buses of two legs that pass the same stop on the same road
   (same next stop, a line in common) within 3 minutes of each other, 12:30-18:30, with fewer real departures of their lines there (between the two
   times, within 3 minutes, on that road) than buses. Every stop of every leg counts, untimed legs too (they leave on arrival); the time at a stop is
   the leg's departure plus the median running time of the real trips of its lines. Each pair is listed once, at the first stop where they meet. Rule 1 cannot see these: 05_schedule gives the real trip to one leg only. Each pair must be declared in
   config.json "doubles" (and said on both cards); an undeclared one is listed as such.
3. Fewer than 256 schedule entries per Simutrans line: the entries of each line (every stop of every leg, a leg's first stop being the
   previous leg's last) against the limit."""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'derived'); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8'))
CF = json.load(open(os.path.join(ROOT, 'config.json'), encoding='utf-8'))
T = lib.load('trips.json')
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
W0, W1 = 780, 1140
claim = collections.defaultdict(list); entries = []

def real_deps(L, g, spec):
    """(time at fr, time at the knot or None, licence, trip) of every real trip leaving fr in the leg's direction"""
    fr, ct = g['fr'], g['core_to']; out = []
    for l in g.get('lines') or [L]:
        for t in T.get(l, []):
            st = [lib.AL(lib.nm(x)) for x in t['stops']]
            if fr not in st: continue
            i = st.index(fr)
            if ct not in st[i + 1:]: continue
            if any(v not in st for v in g.get('via', [])) or any(v in st for v in g.get('notvia', [])): continue
            if spec.get('starts') and i != 0: continue
            out.append((t['times'][i], t['lic'], t['sp']))
    return out
def knot_deps(L, g, spec):
    """trips passing the knot in the leg's direction (a leg read at a knot): (time at the knot, first stop)"""
    k, ct = g['knot_stop'], g['core_to']; out = []
    for l in g.get('lines') or [L]:
        for t in T.get(l, []):
            st = [lib.AL(lib.nm(x)) for x in t['stops']]
            if k not in st: continue
            i = st.index(k)
            if ct not in st[i + 1:]: continue
            if any(v in st for v in g.get('notvia', [])): continue
            out.append((t['times'][i], lib.AL(lib.nm(t['fr']))))
    return out

def short_deps(L, g):
    """trips that leave fr on the leg's road (the leg's next stop) but end before core_to: (time at fr, last stop)"""
    fr, ct = g['fr'], g['core_to']; nx = g['stops'][1] if len(g['stops']) > 1 else None; out = []
    for l in g.get('lines') or [L]:
        for t in T.get(l, []):
            st = [lib.AL(lib.nm(x)) for x in t['stops']]
            if fr not in st: continue
            i = st.index(fr)
            if i + 1 >= len(st) or st[i + 1] != nx or ct in st[i + 1:]: continue
            out.append((t['times'][i], st[-1]))
    return out
groups = collections.defaultdict(lambda: dict(slots=[], deps=set()))
for L, x in S.items():
    if L[0] == '_': continue
    for si, s in enumerate(x['sim']):
        W = s['window']; P = s['every']
        entries.append((s['name'], sum(len(g['stops']) - 1 for g in s['legs'])))
        for gi, g in enumerate(s['legs']):
            if g['untimed']: continue
            for t in g['trips']:
                if t['dev'] <= 3: claim[(t['lic'], t['sp'])].append(f"{s['name']} {g['fr'].split(', ')[-1]} {hm(t['d'])}")
            spec = CF['lines'][L]['sim'][si]['legs'][gi]
            key = (g['fr'], g['core_to'], tuple(g.get('via', [])), tuple(g.get('notvia', [])), bool(spec.get('starts')), tuple(g.get('lines') or [L]))
            groups[key]['deps'] |= set(real_deps(L, g, spec))
            for slot in (t for t in range(W0 - 3, W1 + 3) if t % P in g['real']):
                groups[key]['slots'].append(dict(L=L, name=s['name'], fr=g['fr'], slot=slot, inwin=W[0] <= slot < W[1], g=g, spec=spec))
# 1b: two typed departures for one bus
X0, X1 = 750, 1110
import statistics
def offsets(g, lines):
    """minutes from the leg's first stop to each of its stops: the median over the real trips of its lines that run that road"""
    st0 = g['stops']; out = [0] + [None] * (len(st0) - 1)
    for k in range(1, len(st0)):
        v = []
        for l in lines:
            for t in T.get(l, []):
                st = [lib.AL(lib.nm(x)) for x in t['stops']]
                if st0[0] in st:
                    i = st.index(st0[0])
                    if st0[k] in st[i + 1:]: v.append(t['times'][st.index(st0[k], i + 1)] - t['times'][i])
        out[k] = statistics.median(v) if v else None
    return out
road = []                 # every typed bus 12:30-18:30 at every stop of its leg (untimed legs leave on arrival), with the road it takes on from there
for L, x in S.items():
    if L[0] == '_': continue
    for s_ in x['sim']:
        P = s_['every']; prev = None
        for gi, g in enumerate(s_['legs']):
            lines = tuple(g.get('lines') or [L])
            if g['untimed']: deps = [d + prev[1] for d in prev[0]] if prev else []
            else: deps = [t for t in range(X0 - 180, X1 + 3) if t % P in g['real']]
            prev = (deps, g['rt'])
            if len(g['stops']) < 2: continue
            off = offsets(g, lines)
            for d in deps:
                for k in range(len(g['stops']) - 1):
                    if off[k] is None: continue
                    t = d + off[k]
                    if X0 - 3 <= t < X1 + 3:
                        road.append(dict(L=L, name=s_['name'], fr=g['stops'][k], slot=t, g=g, nx=g['stops'][k + 1], lines=lines, dep=(s_['name'], gi, d), k=k, untimed=g['untimed']))
def deps_on_road(fr, nx, lines, t0, t1):
    out = set()
    for l in lines:
        for t in T.get(l, []):
            st = [lib.AL(lib.nm(x)) for x in t['stops']]
            for i in range(len(st) - 1):
                if st[i] == fr and st[i + 1] == nx and t0 - 3 <= t['times'][i] <= t1 + 3: out.add((t['times'][i], t['lic'], t['sp']))
    return out
byroad = collections.defaultdict(list); first = {}
for r in road: byroad[(r['fr'], r['nx'])].append(r)
for rs in byroad.values():
    rs.sort(key=lambda r: r['slot'])
    for i, a in enumerate(rs):
        for c_ in rs[i + 1:]:
            if c_['slot'] - a['slot'] > 3: break
            if a['dep'][:2] == c_['dep'][:2] or not set(a['lines']) & set(c_['lines']): continue
            pk = frozenset((a['dep'], c_['dep']))
            if pk not in first or a['slot'] < first[pk][0]['slot']: first[pk] = (a, c_)     # the first stop where the two buses meet
doubles = []
for a, c_ in first.values():
    if not (X0 <= a['slot'] < X1): continue
    real = deps_on_road(a['fr'], a['nx'], sorted(set(a['lines']) | set(c_['lines'])), a['slot'], c_['slot'])
    if len(real) < 2: doubles.append(dict(a=a, b=c_, real=sorted(real)))
DECL = {frozenset((d['a'], d['b'])) for d in CF.get('doubles', [])}
dbl_of = {}
for d in doubles:
    d['declared'] = frozenset((d['a']['name'], d['b']['name'])) in DECL
    for u, v in ((d['a'], d['b']), (d['b'], d['a'])):
        if u['k'] == 0 and not u['untimed']: dbl_of[(u['name'], u['fr'], u['slot'])] = (v, d['real'])

ghosts = []
for key, G in groups.items():
    deps = sorted(G['deps']); used = set(); taken = set()
    pairs = sorted((abs(sl['slot'] - d[0]), i, j) for i, sl in enumerate(G['slots']) for j, d in enumerate(deps) if abs(sl['slot'] - d[0]) <= 3)
    for dist, i, j in pairs:
        if i in taken or j in used: continue
        taken.add(i); used.add(j)
    for i, sl in enumerate(G['slots']):
        if i in taken or not (W0 <= sl['slot'] < W1): continue
        g = sl['g']; knot = ''
        if g.get('knot_stop'):
            kt = sl['slot'] + g['kr']; near = [k for k in knot_deps(sl['L'], g, sl['spec']) if abs(k[0] - kt) <= 3]
            if near:
                k_ = g['knot_stop'].split(', ')[-1]; f_ = near[0][1].split(', ')[-1]
                knot = f"the real trip starts at {k_} {hm(near[0][0])}" if near[0][1] == g['knot_stop'] else f"it meets the real trip from {f_} at {k_} {hm(near[0][0])}"
        if (sl['name'], sl['fr'], sl['slot']) in dbl_of:
            o_, real = dbl_of[(sl['name'], sl['fr'], sl['slot'])]
            knot = (f"the real bus at {hm(real[0][0])} is the {o_['name']} bus, which leaves at {hm(o_['slot'])} on the same road" if real else
                    f"{o_['name']} leaves at {hm(o_['slot'])} on the same road, with no real bus either") + (f"; {knot}" if knot else '')
        if not knot:
            sh = [x for x in short_deps(sl['L'], g) if abs(x[0] - sl['slot']) <= 3]
            if sh: knot = f"the real bus at {hm(sh[0][0])} ends at {sh[0][1].split(', ')[-1]}"
        ghosts.append(dict(line=sl['L'], name=sl['name'], fr=sl['fr'], slot=sl['slot'], clock=hm(sl['slot']), inwin=sl['inwin'], knot=knot))
ghosts.sort(key=lambda z: (z['line'], z['name'], z['fr'], z['slot']))
json.dump(ghosts, open(os.path.join(D, 'ghosts.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
gin = [z for z in ghosts if z['inwin']]; gout = [z for z in ghosts if not z['inwin']]
fmt = lambda z: f"   {z['name']} from {z['fr'].split(', ')[-1]} {z['clock']}" + (f"   ({z['knot']})" if z['knot'] else '')
dup = {k: v for k, v in claim.items() if len(v) > 1}
o = ['# Claims check, Kladno town lines', '', f'1. Trips within 3 min of slots of two legs: {len(dup)}']
o += [f'   {k[0]}/{k[1]}: ' + ' | '.join(v) for k, v in sorted(dup.items())]
fd = lambda d: (f"   {d['a']['fr'].split(', ')[-1]} -> {d['a']['nx'].split(', ')[-1]}  {hm(d['a']['slot'])} {d['a']['name']} | {hm(d['b']['slot'])} {d['b']['name']}: "
                + (f"one real bus ({', '.join(f'{hm(r[0])} {r[1]}/{r[2]}' for r in d['real'])})" if d['real'] else 'no real bus') + ('' if d['declared'] else '   NOT DECLARED'))
o += ['', f'1b. Two typed departures for one bus (12:30-18:30): {len(doubles)}, not declared in config.json doubles: {sum(not d["declared"] for d in doubles)}']
o += [fd(d) for d in sorted(doubles, key=lambda d: (d['a']['fr'], min(d['a']['slot'], d['b']['slot'])))]
o += ['', f'2. Typed slots 13:00-19:00 with no real bus leaving that stop within 3 min, inside the line\'s own window: {len(gin)}'] + [fmt(z) for z in gin]
o += [f'   outside the window (the pattern repeating beyond the hours it stands for): {len(gout)}'] + [fmt(z) for z in gout]
o += ['', f'3. Schedule entries per Simutrans line (limit 255): largest {max(entries, key=lambda e: e[1])}'] + [f'   {n}: {k}' for n, k in entries if k > 120]
open(os.path.join(ROOT, 'audit-claims.txt'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('claims: double', len(dup), '; two typed for one bus', len(doubles), 'undeclared', sum(not d['declared'] for d in doubles), '; slots without a real departure in the window', len(gin), ', outside', len(gout), '; most entries', max(e[1] for e in entries))

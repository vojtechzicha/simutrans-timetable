"""The stops of every Simutrans line of the ODIS Těšínsko / Třinecko / Frýdecko state of 15 Dec 2026 (odis-regional-tfj/states/2026-12-15), in
building order -> data/tfj_stops.json {card id: [{sim, line, fr, to, stops, times, other, change, untimed}]}, for the per-kraj pages Frýdek-Místek,
Třinec and Frýdecko · Těšínsko (adapters/tfj_common.py).   python3 -I kraj/tfj_stops.py

The road of a row is the one its own typed minutes run: the real trips the row stands for (12:00-20:00, within 5 min of a slot, within 10 min
where none is closer) vote, the commonest stop sequence from the row's stop to its end wins; a tie goes to the road whose trip takes the row's own running time, then to the
plain road (fewer stops); printed as TIE. A row with
`stops_via` in the config takes the commonest road through those stops, one with `road` the trip named there. Trips that end or start short of the
row's ends vote only when no trip runs the whole row. Stop names are the real ones (the two stands of the Třinec bus station stay two stops).
Through buses (the joined trips of odis-regional-tfj/authoring/through_trips.py) vote as one trip; `change` says where the number changes.
Checks printed: rows that do not join up, 256 or more entries, afternoon stops on no list, and stops that lose a direction (data/tfj_cover.json)."""
import collections, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(HERE)
BASE = 'odis-regional-tfj/states/2026-12-15'; ST = os.path.join(PIPE, BASE)
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = ST
import lib
S = lib.load('schedule.json'); T = lib.load('trips.json'); X = lib.load('through_trips.json'); CF = lib.CONFIG['lines']
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
NM = {}
def nm(x):
    if x not in NM: NM[x] = (lib.nm(x), lib.AL(lib.nm(x)))
    return NM[x]
TR = {L: [dict(real=[nm(x)[0] for x in t['stops']], al=[nm(x)[1] for x in t['stops']], tm=t['times'], parts=t.get('parts'), sp=t['sp'], lic=t['lic']) for t in tr] for L, tr in list(T.items()) + list(X.items())}
BYT = {(t['lic'], t['sp']): (L, t) for L in T for t in TR[L]}
def seg(t, fr, to):
    al = t['al']
    if fr not in al: return None
    i = al.index(fr); j = [k for k in range(i + 1, len(al)) if al[k] == to and (fr != to or k - i > 3)]
    if not j: return None
    k = j[-1] if fr == to else j[0]
    return i, k
def change_of(t, i, k):
    """[(stop, line)] where the number changes between i and k on a joined trip"""
    if not t['parts']: return []
    out = []; pos = 0
    for a, b in zip(t['parts'], t['parts'][1:]):
        pos += len(BYT[tuple(a)][1]['real']) - 1
        if i < pos < k: out.append([t['real'][pos], BYT[tuple(b)][0]])
    return out
def row(L, s, g, spec):
    P = s['every']; base = dict(sim=s['name'], line=L, nums=g['lines'], fr=g['fr'], to=g['to'], untimed=False)
    if g['untimed']: return dict(base, stops=[g['fr'], g['to']], times=[], other=[], change=[]) | dict(untimed=True)
    if spec.get('parts'):                    # a road put together from two trips (lines_2026_12_22.py)
        st, ch, tms = [], [], []
        for n, (l, a, b, tm) in enumerate(spec['parts']):
            t, i = next((t, i) for t in TR[l] for i, z in enumerate(t['al']) if z == a and t['tm'][i] == lib.tmin(tm) and b in t['al'][i + 1:])
            k = len(t['al']) - 1 - t['al'][::-1].index(b)
            if n and any('+' in q for q in g['lines']): ch.append([st[-1], l])
            st = st[:-1] + t['real'][i:k + 1]; tms.append(f'{l} {tm}')
        return dict(base, stops=st, times=[], other=[], change=ch, parts=tms)
    cand = []; via = spec.get('stops_via') or []; notvia = spec.get('notvia') or []; must = spec.get('via') or []
    for l in g['lines']:
        for t in TR.get(l, []):
            r = seg(t, g['fr'], g['to'])
            if not r or any(v in t['al'] for v in notvia) or any(v not in t['al'] for v in must): continue
            i, k = r; d = t['tm'][i]; dev = min(min((d - x) % P, (x - d) % P) for x in g['real'])
            cand.append((tuple(t['real'][i:k + 1]), d, dev, change_of(t, i, k), t, t['tm'][k] - d))
    if spec.get('road'):
        m = lib.tmin(spec['road']); c = [x for x in cand if x[1] == m]; assert c, (L, s['name'], 'road', spec['road']); best = c[0]
    elif not cand:
        return dict(base, stops=list(g['stops']), times=[], other=[], change=[])
    else:
        aft = [x for x in cand if 720 <= x[1] < 1200] or cand
        pool = [x for x in aft if all(v in x[4]['al'] for v in via)] or ([x for x in cand if all(v in x[4]['al'] for v in via)] if via else aft)
        near = [x for x in pool if x[2] <= 5] or [x for x in pool if x[2] <= 10] or pool
        n = collections.Counter(x[0] for x in near); top = max(n.values())
        best = min([x for x in near if n[x[0]] == top], key=lambda x: (abs(x[5] - g['rt']), len(x[0]), x[2], x[1]))
        tied = sorted({(len(x[0]), x[5], hm(x[1])) for x in near if n[x[0]] == top})
        if len({x[0] for x in near if n[x[0]] == top}) > 1: print(f"TIE {L} {s['name']} {g['fr'].split(', ')[-1]} -> {g['to'].split(', ')[-1]} rt {g['rt']}: {hm(best[1])} ({len(best[0])} stops, {best[5]} min) of {tied}")
    other = collections.defaultdict(list)
    for x in cand:
        if 720 <= x[1] < 1200 and x[0] != best[0]: other[x[0]].append(x[1])
    oth = [dict(times=[hm(m) for m in sorted(v)], without=[z for z in best[0] if z not in st], also=[z for z in st if z not in best[0]]) for st, v in sorted(other.items(), key=lambda kv: min(kv[1]))]
    return dict(base, stops=list(best[0]), times=sorted({hm(x[1]) for x in cand if x[0] == best[0] and 720 <= x[1] < 1200}, key=lambda z: int(z.replace(':', ''))),
                other=[o for o in oth if o['without'] or o['also']], change=best[3])
out = {}
for L, x in S.items():
    if L.startswith('_'): continue
    for s, sc in zip(x['sim'], CF[L]['sim']):
        legs = [row(L, s, g, sp) for g, sp in zip(s['legs'], sc['legs'])]; full = []
        for i, g in enumerate(legs):
            full.append(g); nx = legs[(i + 1) % len(legs)]
            if len(legs) > 1 and lib.AL(g['stops'][-1]) != lib.AL(nx['stops'][0]):       # the bus runs empty to where it starts
                full.append(dict(sim=s['name'], line=L, nums=[L], fr=g['stops'][-1], to=nx['stops'][0], stops=[g['stops'][-1], nx['stops'][0]], times=[], other=[], change=[], untimed=True, gap=True))
        out.setdefault('l-' + L, []).extend(full)
for L in ('383', '387'): out['l' + L] = out.pop('l-' + L)          # these two keep the card names of the Ostrava bus sheet
bad = 0; most = (0,)
for k, v in out.items():
    for sim in dict.fromkeys(y['sim'] for y in v):
        legs = [y for y in v if y['sim'] == sim]
        n = sum(len(g['stops']) - 1 for g in legs) if len(legs) > 1 or legs[0]['fr'] == legs[0]['to'] else len(legs[0]['stops'])
        most = max(most, (n, k, sim))
        if n >= 256: print('256 OR MORE ENTRIES', k, sim, n); bad += 1
        for g in legs:
            if g.get('gap'): print('runs empty', k, sim, g['fr'], '->', g['to'])
# ---- coverage 13:00-19:00: every stop, and every direction of it (the next or the last three stops of a real trip, in the same order on a row)
pages = {L for L in T if L in S or any(L in q.split('+') for v in out.values() for g in v for q in g['nums'])}
aft = collections.defaultdict(lambda: collections.defaultdict(set))
for L in T:
    for t in TR[L]:
        for i, (z, m) in enumerate(zip(t['real'], t['tm'])):
            if 780 <= m < 1140: aft[z][(tuple(t['real'][max(0, i - 3):i]), tuple(t['real'][i + 1:i + 4]))].add(f"{L} {hm(t['tm'][0])}")
rows = [g['stops'] for v in out.values() for g in v if not g['untimed']]
pos = collections.defaultdict(list)
for r in rows:
    for i, z in enumerate(r): pos[z].append((r, i))
nostop, oneway = {}, {}
for z, d in aft.items():
    if z not in pos: nostop[z] = sorted({x for v in d.values() for x in v}); continue
    for (pv, nx), who in d.items():
        ok = any(set(r[i + 1:i + 9]) & set(nx) for r, i in pos[z]) if nx else any(set(r[max(0, i - 8):i]) & set(pv) for r, i in pos[z])
        if not ok: oneway.setdefault(z, {}).setdefault(nx[0] if nx else 'ends here', set()).update(who)
json.dump(dict(nostop=nostop, oneway={k: {a: sorted(b) for a, b in v.items()} for k, v in oneway.items()}), open(os.path.join(HERE, 'data', 'tfj_cover.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('afternoon stops', len(aft), '| on no stop list here:', len(nostop), '| a direction missing:', len(oneway))
for z, w in sorted(nostop.items()): print('  NO LIST', z, w[:6])
for z, v in sorted(oneway.items()): print('  ONE WAY', z, {a: sorted(b)[:5] for a, b in v.items()})
print('cards', len(out), '| most entries in one Simutrans line:', most, '| problems', bad)
json.dump(out, open(os.path.join(HERE, 'data', 'tfj_stops.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

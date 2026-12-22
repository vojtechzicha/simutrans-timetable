"""Helpers of authoring/design.py (Pardubicko; the form of prostejovsko/authoring/lines_lib.py): the real trips, stop names by substring, roads made of real trips, the two kinds of row.
A trip is named by its number: Q(15) of the current line, Q('650/7') where two licences of one line share numbers (their first three or all six digits), Q(15, L='605') of another line.
leg()    one row: the road of a real trip (or of consecutive real trips joined with way()) and its minutes at the terminal;
empty()  a run without passengers back to where the next real trip starts (no stops on the way)."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P_ = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
tmin = lib.tmin
CUR = [None]
def S(key, L=None):
    pool = sorted({s for t in T[L or CUR[0]] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    assert len(hit) == 1, f'{L or CUR[0]} {key}: {hit}'
    return hit[0]
def Q(sp, L=None):
    L = L or CUR[0]
    if isinstance(sp, str) and '/' in sp:
        lc, n = sp.split('/'); hit = [t for t in T[L] if t['lic'].startswith(lc) and t['sp'] == int(n)]
    else: hit = [t for t in T[L] if t['sp'] == int(sp)]
    assert len(hit) == 1, f'{L} trip {sp}: {len(hit)} trips'
    return hit[0]
def part(t, fr=None, to=None):
    """(stops, minutes from its first stop) of one trip between two of its stops (first call of fr, last call of to)"""
    st, tm = t['S'], t['times']
    ix = lambda key: [k for k, s in enumerate(st) if s == key] or [k for k, s in enumerate(st) if key in s]
    i = min(ix(fr)) if fr else 0
    j = max(ix(to)) if to else len(st) - 1
    assert j > i, (t['sp'], fr, to)
    return st[i:j + 1], [x - tm[i] for x in tm[i:j + 1]]
def tail(t, fr):
    """one trip from its last call at fr to its end"""
    i = max(k for k, s in enumerate(t['S']) if fr in s); return t['S'][i:], [x - t['times'][i] for x in t['times'][i:]]
def way(*parts):
    """a road of consecutive real trips, one after the other: the parts meet at a stop (the wait there is left out)"""
    st, off = list(parts[0][0]), list(parts[0][1])
    for s, o in parts[1:]:
        assert s[0] == st[-1], (st[-1], s[0]); b = off[-1]; st += s[1:]; off += [b + x for x in o[1:]]
    return st, off
def road(x): return part(x) if isinstance(x, dict) else x
def leg(x, at, core=None, knot=None, lines=None, lay=2, rt=None, **k):
    """core: the stop a trip must reach to count for the row; knot: the stop where the row's trips are read (they may start beyond the terminal)"""
    st, off = road(x); d = dict(fr=st[0], to=st[-1], stops=st, rt=rt or off[-1], lay=lay)
    if rt and rt != off[-1]: off = [round(o * rt / off[-1]) for o in off]
    at = at if isinstance(at, list) else [at]
    if knot:
        kn = next(s for s in st if knot in s); kr = off[st.index(kn)]
        d.update(knot=kn, knot_rt=kr, knot_at=[hm(tmin(a) + kr) for a in at])
    else: d['at'] = at
    if core: d['core_to'] = next(s for s in reversed(st) if core in s)
    if lines: d['lines'] = lines
    for z in ('via', 'notvia'):
        if z in k: k[z] = [S(v) for v in k[z]]
    d.update(k); d['_off'] = off
    return d
def empty(fr, to, rt): return dict(fr=fr, to=to, untimed=True, stops=[fr, to], rt=rt, lay=0, note='empty, no stops on the way', _off=[0, rt])
def slots(every, legs):
    """per row its departures at the first stop, mod every (an empty run leaves when the bus arrives)"""
    o = []
    for i, g in enumerate(legs):
        if g.get('untimed'): o.append(sorted((s + legs[i - 1]['rt']) % every for s in o[-1]))
        else: o.append(sorted((tmin(a) - g.get('knot_rt', 0)) % every for a in (g.get('at') or g['knot_at'])))
    return o
def need(every, legs):
    """buses of a line: one bus followed round its rows, at least `lay` minutes at each turn; with n slots a row the k-th arrival takes the next free slot"""
    sl = slots(every, legs); n = len(sl[0]); assert all(len(s) == n for s in sl), sl
    tot = sum(g['rt'] * n for g in legs)
    for i, g in enumerate(legs):
        nx = legs[(i + 1) % len(legs)]; arr = sorted((s + g['rt'] + nx['lay']) % every for s in sl[i]); dep = sl[(i + 1) % len(legs)]
        tot += min(sum((dep[(j + r) % n] - arr[j]) % every for j in range(n)) for r in range(n)) + n * nx['lay']
    assert tot % every == 0, (every, tot); return tot // every

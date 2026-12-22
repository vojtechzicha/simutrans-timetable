"""Helpers of authoring/set_lines.py (Svitavsko): the real trips, stop names by substring, roads made of real trips, and the two kinds of row.
A trip is named by its first minute and direction at its first stop: P('13:40', 'Lutín') = the trip of the line that leaves its first stop at 13:40 and
passes Lutín (names by substring); or by number, 'lic/number' where two licences share numbers. A name that no longer fits exactly one trip stops the run.
iv()  one row of a line at an interval: one or more minutes at the terminal, the road of a real trip (or of consecutive real trips joined with way());
ex()  one row of a line every 480 typed on the real minutes of its trips."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P_ = os.path.join(ROOT, 'config.json')
ARGS = [a for a in sys.argv[1:] if a[0] != '-']; sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
tmin = lib.tmin
CUR = [None]; LINES = {}
def S(key, L=None):
    pool = sorted({s for t in T[L or CUR[0]] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    assert len(hit) == 1, f'{L or CUR[0]} {key}: {hit}'
    return hit[0]
def P(at, *via, L=None, fr=''):
    """the one real trip of the line that leaves its first stop at `at` (first stop: fr) and calls at every stop of via"""
    L = L or CUR[0]
    hit = [t for t in T[L] if t['dep'] == tmin(at) and t['S'][0].startswith(fr) and all(any(v in s for s in t['S']) for v in via)]
    assert len(hit) == 1, f'{L} {at} {via}: {[(t["lic"], t["sp"], t["S"][0], t["S"][-1]) for t in hit]}'
    return hit[0]
def part(t, fr=None, to=None):
    """(stops, minutes from its first stop) of one trip between two of its stops (first call of fr, last call of to)"""
    st, tm = t['S'], t['times']
    ix = lambda key: [k for k, s in enumerate(st) if s == key] or [k for k, s in enumerate(st) if key in s]
    i = min(ix(fr)) if fr else 0
    j = max(ix(to)) if to else len(st) - 1
    assert j > i, (t['sp'], fr, to)
    return st[i:j + 1], [x - tm[i] for x in tm[i:j + 1]]
def way(*parts):
    """a road of consecutive real trips, one after the other: the parts meet at a stop (the wait there is left out)"""
    st, off = list(parts[0][0]), list(parts[0][1])
    for s, o in parts[1:]:
        assert s[0] == st[-1], (st[-1], s[0]); b = off[-1]; st += s[1:]; off += [b + x for x in o[1:]]
    return st, off
def road(x): return part(x) if isinstance(x, dict) else x
def leg(x, at, core=None, knot=None, lines=None, lay=2, rt=None, kr=None, untimed=False, **k):
    st, off = road(x); d = dict(fr=st[0], to=st[-1], stops=st, rt=rt or off[-1], lay=lay)
    at = at if isinstance(at, list) else [at]
    if untimed: d['untimed'] = True
    elif knot:
        kn = next(s for s in st if knot in s); kr = off[st.index(kn)] if kr is None else kr     # kr: the minutes to the knot when most trips are faster than the road given
        d.update(knot=kn, knot_rt=kr, knot_at=[hm(tmin(a) + kr) for a in at])
    else: d['at'] = at
    if core: d['core_to'] = next(s for s in reversed(st) if core in s)
    if lines: d['lines'] = lines
    for z in ('via', 'notvia'):
        if z in k: k[z] = [S(v) for v in k[z]]
    d.update(k); d['_off'] = off
    return d
iv = leg
def ex(x, *ats, **k): return leg(x, list(ats), **k)
def empty(fr, to, rt):
    """the bus goes on without passengers (no stops on the way)"""
    return dict(fr=fr, to=to, stops=[fr, to], rt=rt, note='empty, no stops on the way', untimed=True, lay=0, _off=[0, rt])
def need(every, legs):
    if any(g.get('untimed') for g in legs):                 # one real row and a run back that leaves on arrival
        import math; return math.ceil((sum(g['rt'] for g in legs) + 2) / every)
    return need_(every, legs)
def need_(every, legs):
    """buses of a line: one bus followed round its rows, at least `lay` minutes at each turn; with n slots a row the k-th arrival takes the next free slot"""
    n = len(legs[0]['at'] if 'at' in legs[0] else legs[0]['knot_at']); best = 0
    slots = [sorted((tmin(a) - g.get('knot_rt', 0)) % every for a in (g.get('at') or g['knot_at'])) for g in legs]
    if any(len(s) != n for s in slots): return None
    # total time in the system = sum of running times and waits, arrivals matched to departures in cyclic order (the matching with the least total wait)
    tot = sum(g['rt'] * n for g in legs)
    for i, g in enumerate(legs):
        nx = legs[(i + 1) % len(legs)]; arr = sorted((s + g['rt'] + nx['lay']) % every for s in slots[i]); dep = slots[(i + 1) % len(legs)]
        w = min(sum((dep[(j + r) % n] - arr[j]) % every for j in range(n)) for r in range(n)); tot += w + n * nx['lay']
    assert tot % every == 0, (every, tot); return tot // every

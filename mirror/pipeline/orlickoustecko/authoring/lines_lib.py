"""Helpers of authoring/set_lines.py (Orlickoústecko): the real trips, stop names by substring, roads made of real trips, and the two kinds of row.
A trip is named by its first minute and direction at its first stop: P('13:40', 'Lutín') = the trip of the line that leaves its first stop at 13:40 and
passes Lutín (names by substring); or by number, 'lic/number' where two licences share numbers. A name that no longer fits exactly one trip stops the run.
iv()  one row of a line at an interval: one or more minutes at the terminal, the road of a real trip (or of consecutive real trips joined with way());
ex()  one row of a line every 480 typed on the real minutes of its trips;
on()  the bus runs straight on under another number, passengers stay on (no time); empty()  a run without passengers back to the stop where the next row starts (no times, the bus leaves on arrival)."""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P_ = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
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
def leg(x, at, core=None, knot=None, lines=None, lay=2, rt=None, **k):
    st, off = road(x); d = dict(fr=st[0], to=st[-1], stops=st, rt=rt or off[-1], lay=lay)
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
iv = leg
def ex(x, *ats, **k): return leg(x, list(ats), **k)
def empty(fr, to, rt): return dict(fr=fr, to=to, stops=[fr, to], rt=rt, lay=0, untimed=True, note='empty, no stops on the way', _off=[0, rt])
def on(x, line):
    """the bus runs straight on under another number, passengers stay on: a row with passengers and no time"""
    st, off = road(x); return dict(fr=st[0], to=st[-1], stops=st, rt=off[-1], lay=0, untimed=True, lines=[line], note='the same bus runs straight on', _off=off)
def pax(g): return not g.get('untimed') or 'lines' in g      # a row with passengers
def slots(every, g): return sorted((tmin(a) - g.get('knot_rt', 0)) % every for a in (g.get('at') or g['knot_at']))
def rowslots(every, legs):
    """the slots of every row; an empty run leaves when the row before it arrives"""
    o = []
    for i, g in enumerate(legs): o.append(None if g.get('untimed') else slots(every, g))
    for i, g in enumerate(legs):
        if o[i] is None: o[i] = sorted((s + legs[i - 1]['rt']) % every for s in o[i - 1])
    return o
def need(every, legs):
    """buses of a line: one bus followed round its rows, at least `lay` minutes at each turn; with n slots a row each arrival takes a free slot so that the total wait is least"""
    sl = rowslots(every, legs); n = len(sl[0])
    if any(len(s) != n for s in sl): return None
    tot = sum(g['rt'] * n for g in legs)
    for i, g in enumerate(legs):
        nx = legs[(i + 1) % len(legs)]; arr = sorted((s + g['rt'] + nx['lay']) % every for s in sl[i]); dep = sl[(i + 1) % len(legs)]
        tot += min(sum((dep[(j + r) % n] - arr[j]) % every for j in range(n)) for r in range(n)) + n * nx['lay']
    assert tot % every == 0, (every, tot); return tot // every
def turns(every, legs):
    """the wait in minutes before each row (least total wait)"""
    sl = rowslots(every, legs); n = len(sl[0]); o = []
    for i, g in enumerate(legs):
        pv = legs[i - 1]; arr = sorted((s + pv['rt'] + g['lay']) % every for s in sl[i - 1]); dep = sl[i]
        r = min(range(n), key=lambda r: sum((dep[(j + r) % n] - arr[j]) % every for j in range(n)))
        o.append([(dep[(j + r) % n] - arr[j]) % every + g['lay'] for j in range(n)])
    return o

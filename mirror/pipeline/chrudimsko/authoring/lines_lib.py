"""Helpers of authoring/set_lines.py (Chrudimsko; from prostejovsko/authoring/lines_lib.py): the real trips, stop names by substring, roads made of real trips, and the rows.
A trip is named by its first minute: P('13:40', 'Lutín') = the trip of the line that leaves its first stop at 13:40 and passes Lutín (names by substring).
A name that no longer fits exactly one trip stops the run.
leg()  one row: one or more minutes at the terminal, the road of a real trip (or of consecutive pieces of real trips joined with way());
E()    an empty run to where the next real trip starts (no time)."""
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
def P(at, *via, L=None, fr='', no=()):
    """the one real trip of the line that leaves its first stop at `at` (first stop: fr), calls at every stop of via and at none of no"""
    L = L or CUR[0]
    hit = [t for t in T[L] if t['dep'] == tmin(at) and t['S'][0].startswith(fr) and all(any(v in s for s in t['S']) for v in via) and not any(any(v in s for s in t['S']) for v in no)]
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
def drive(t, **waits):
    """the road of one trip with its waits taken out (the game holds a bus only at its termini): the stop's last word -> minutes waited there"""
    st, off = part(t); o = []; w = 0
    for z, m in zip(st, off):
        w += waits.pop(next((k for k in waits if k.replace('__', ', ') in z), ''), 0); o.append(m - w)
    assert not waits, waits
    return st, o
def way(*parts):
    """a road of pieces of real trips, one after the other: the parts meet at a stop (the wait there is left out)"""
    st, off = list(parts[0][0]), list(parts[0][1])
    for s, o in parts[1:]:
        assert s[0] == st[-1], (st[-1], s[0]); b = off[-1]; st += s[1:]; off += [b + x for x in o[1:]]
    return st, off
def road(x): return part(x) if isinstance(x, dict) else x
def leg(x, at, core=None, knot=None, lines=None, lay=2, rt=None, last=None, **k):
    st, off = road(x); st = list(st); d = dict(fr=st[0], to=st[-1], stops=st, rt=rt or off[-1], lay=lay)
    at = at if isinstance(at, list) else [at]
    if knot:
        kn = next(s for s in st if knot in s); kr = off[st.index(kn)]
        d.update(knot=kn, knot_rt=kr, knot_at=[hm(tmin(a) + kr) for a in at])
    else: d['at'] = at
    if core: d['core_to'] = next(s for s in reversed(st) if core in s)
    if lines: d['lines'] = lines
    if last: d['stops'] = st[:-1] + [last]             # the stop where the bus sets down, beside the terminus it leaves from
    d.update(k); d['_off'] = off
    return d
def E(fr, to, rt, note='empty, no passengers', stops=None, **k):
    return dict(fr=fr, to=to, untimed=True, rt=rt, stops=stops or [fr, to], note=note, _off=[0, rt] if not stops else None, **k)
def slots(every, g): return sorted((tmin(a) - g.get('knot_rt', 0)) % every for a in (g.get('at') or g['knot_at']))
def need(every, legs):
    """buses of a line: followed round its rows, at least `lay` minutes at each turn (an empty run leaves at once); arrivals matched to departures in cyclic order"""
    k = next(i for i, g in enumerate(legs) if not g.get('untimed')); legs = legs[k:] + legs[:k]; L = []
    for g in legs:
        if g.get('untimed'): L[-1]['rt'] += g['rt']
        else: L.append(dict(s=slots(every, g), rt=g['rt'], lay=g['lay']))
    n = len(L[0]['s'])
    if any(len(x['s']) != n for x in L): return None
    tot = 0
    for i, g in enumerate(L):
        nx = L[(i + 1) % len(L)]; arr = sorted((s + g['rt'] + nx['lay']) % every for s in g['s']); dep = nx['s']
        tot += g['rt'] * n + n * nx['lay'] + min(sum((dep[(j + r) % n] - arr[j]) % every for j in range(n)) for r in range(n))
    assert tot % every == 0, (every, tot); return tot // every

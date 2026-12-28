"""Waits on the shared roads of the Chomutov · Jirkov page:  python3 authoring/measure.py [number of worst pairs to list]
Mean wait of a passenger who comes at any minute 12:00-20:00, for every ordered pair of stops with a direct town bus or trolleybus on Tuesday 12 January 2027: real against
typed, all lines of the page together. Every pass of a stop counts, so the rings (307, 314, 341) and the double stops (303, 306, 313) are read whole, which
audit/spacing_check.py does not do. Minutes along a leg: the median real time between neighbouring stops 12:00-19:00, stretched to the leg's running time."""
import sys, os, json, collections, statistics
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); N = int(sys.argv[1]) if len(sys.argv) > 1 else 30
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json'); S = lib.load('schedule.json'); LO, HI = 720, 1200
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
link = collections.defaultdict(list)
for L, tr in T.items():
    for t in tr:
        for a, b, x, y in zip(t['S'], t['S'][1:], t['times'], t['times'][1:]): link[a, b].append((y - x, 720 <= x < 1140, L))
def lk(a, b, L):
    v = link.get((a, b)) or []; w = [x for x, i, l in v if l == L and i] or [x for x, i, l in v if i] or [x for x, i, l in v]; return statistics.median(w) if w else 1.5
def pairs(st, o):
    out = []
    for i, a in enumerate(st):
        seen = set()
        for j in range(i + 1, len(st)):
            if st[j] == a: break
            if st[j] not in seen: seen.add(st[j]); out.append((a, st[j], o[i]))
    return out
real, typed = collections.defaultdict(list), collections.defaultdict(list)
for tr in T.values():
    for t in tr:
        for a, b, m in pairs(t['S'], t['times']):
            if LO <= m < HI: real[a, b].append(m)
for L, x in S.items():
    if L[0] == '_': continue
    for s in x['sim']:
        for g in s['legs']:
            o = [0]
            for a, b in zip(g['stops'], g['stops'][1:]): o.append(o[-1] + lk(a, b, g['lines'][0]))
            for a, b, m in pairs(g['stops'], [round(z * g['rt'] / o[-1]) for z in o]):
                typed[a, b] += [d for q in g['real'] for d in range((q + m) % s['every'], 1440, s['every']) if LO <= d < HI]
def wait(ms):
    o = []
    for m in sorted(ms):
        if not o or m - o[-1] > 2: o.append(m)
    if not o: return 480.0
    g = [o[0] - LO] + [y - x for x, y in zip(o, o[1:])] + [HI - o[-1]]; return sum(x * x for x in g) / (2 * (HI - LO))
if __name__ == '__main__':
    W = {k: len(v) ** .5 for k, v in real.items()}; w = sum(W.values()); D = sorted(((wait(typed[k]) - wait(real[k]), k) for k in real), reverse=True)
    print(len(real), 'pairs of stops; mean wait real %.1f, typed %.1f minutes' % (sum(W[k] * wait(real[k]) for k in real) / w, sum(W[k] * wait(typed[k]) for k in real) / w))
    no = [k for _, k in D if not typed[k]]; print(len(no), 'pairs lose their direct bus:', '; '.join(f'{a} > {b} ({len(real[a, b])})' for a, b in no))
    D = [x for x in D if typed[x[1]]]; print('longer by 3 minutes or more:', sum(d >= 3 for d, _ in D), '; shorter:', sum(d < 0 for d, _ in D))
    for d, k in D[:N]: print('  %+.1f' % d, ' > '.join(k), 'real %.0f typed %.0f, departures %d / %d' % (wait(real[k]), wait(typed[k]), len(real[k]), len(typed[k])))

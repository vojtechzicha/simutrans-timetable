"""What the texts and the method check say about every line, counted from the design and the real trips (never typed by hand): the real trips of 12:00-20:00 against the slots, the
slots with no real trip within FAR minutes, the buses the real trips alone need. A real trip is read at the first stop it shares with a row, worked back to the row's first stop.
python3 -X utf8 authoring/facts.py [line ...] prints it."""
from design import *
import collections
FAR = 15; LO, HI = 720, 1200; IN = lambda m: LO <= m < HI
def dep(every, sl): return [m for m in range(LO, HI) if any((m - s) % every == 0 for s in sl)]
def cand(t, rows):
    """the rows a real trip can ride: [(row, its time worked back to the row's first stop, stops shared)]; only rows that share the most of its road"""
    o = []
    for q, (s, g) in enumerate(rows):
        if g.get('untimed'): continue
        st = g['stops']; com = []; last = -1
        for k, z in enumerate(t['S']):
            j = next((i for i in range(last + 1, len(st)) if st[i] == z), None)
            if j is not None: com.append((k, j)); last = j
        if len(com) >= 2: o.append((q, t['times'][com[0][0]] - g['_off'][com[0][1]], len(com)))
    m = max((x[2] for x in o), default=0)
    return [x for x in o if x[2] >= .6 * m]
def look(L, FAR=FAR):
    """(rows, trips, near {trip: (row, deviation, reaches its last stop)}, hits {row: [times at the row's first stop]})"""
    rows = [(s, g, sl) for s in D[L]['sims'] for g, sl in zip(s['legs'], slots(s['every'], s['legs']))]
    tr = [t for t in T[L] if IN(t['dep'])]; near = {}; hit = collections.defaultdict(list)
    for t in tr:
        c = cand(t, [(s, g) for s, g, _ in rows]); best = None
        for q, m, n in c: hit[q].append(m)
        for q, m, n in [x for x in c if t['S'][0] in rows[x[0]][1]['stops']] or c:                    # the trip's nearest slot: on a row that calls where the trip starts, if there is one
            s, g, sl = rows[q]; P = s['every']; d = min(((x - m + P // 2) % P - P // 2 for x in sl), key=abs)
            k = (abs(d), t['S'][-1] not in g['stops'])
            if best is None or k < best[0]: best = (k, q, d, t['S'][-1] in g['stops'])
        near[id(t)] = best and best[1:]
    return rows, tr, near, hit
RUN = {}                                                 # the fastest real run between two stops, either way: what an empty bus needs
for _tr in T.values():
    for _t in _tr:
        for _i, _a in enumerate(_t['S']):
            for _j in range(_i + 1, len(_t['S'])):
                _b, _d = _t['S'][_j], _t['times'][_j] - _t['times'][_i]
                for _k in ((_a, _b), (_b, _a)): RUN[_k] = min(RUN.get(_k, 999), _d)
def real_need(trips):
    """the fewest buses that can run the trips: a bus turns at once where it stands, as the exact rows here do, or drives empty to the next start (matching of trips)"""
    tr = sorted(trips, key=lambda t: t['dep']); n = len(tr); gap = lambda a, b: 0 if a == b else RUN.get((a, b), 999)
    adj = [[j for j in range(i + 1, n) if tr[i]['arr'] + gap(tr[i]['S'][-1], tr[j]['S'][0]) <= tr[j]['dep']] for i in range(n)]; m = [-1] * n
    def go(i, seen):
        for j in adj[i]:
            if j not in seen:
                seen.add(j)
                if m[j] < 0 or go(m[j], seen): m[j] = i; return True
        return False
    return n - sum(go(i, set()) for i in range(n))
if __name__ == '__main__':
    import sys
    for L in (os.environ.get('ONLY') or ' '.join(D)).split():
        rows, tr, near, hit = look(L); dv = [abs(near[id(t)][1]) for t in tr if near[id(t)]]
        print(f"\n## {L}: real {len(tr)}, buses at once {real_need(tr)}; mean {sum(dv) / max(1, len(dv)):.1f} min; " + '; '.join(f"{s['name']} e{s['every']} {need(s['every'], s['legs'])}b" for s in D[L]['sims']))
        for q, (s, g, sl) in enumerate(rows):
            if g.get('untimed'): continue
            dp = dep(s['every'], sl); idle = [m for m in dp if not any(abs(m - x) <= FAR for x in hit[q])]
            print(f"   {s['name']}: {g['fr']} -> {g['to']} rt {g['rt']}: {' '.join(map(hm, dp))} | real {' '.join(hm(m) for m in sorted(hit[q]))} | no real bus: {' '.join(map(hm, idle)) or '-'}")
        for t in tr:
            b = near[id(t)]
            if b is None: print(f"   NO ROW {hm(t['dep'])} {t['S'][0]} -> {t['S'][-1]} ({t['sp']})")
            elif abs(b[1]) > FAR or not b[2]: print(f"   {'far %+d' % b[1] if abs(b[1]) > FAR else 'ends'} {hm(t['dep'])} {t['S'][0]} -> {t['S'][-1]} ({t['sp']}){'' if b[2] else ' (last stop not on the row)'}")

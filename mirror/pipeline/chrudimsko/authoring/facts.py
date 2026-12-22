"""What the texts and the method check say about every line, counted from the design and the real trips (never typed by hand): the real trips of 12:00-20:00, the typed
departures, the real trips more than FAR minutes from a slot, the slots with no real trip within FAR minutes, and the buses the real trips alone need at one moment.
A real trip is read at the first stop it shares with a row; its time is given at its own first stop, a slot at the row's first stop."""
from design import *
FAR = 15; LO, HI = 720, 1200
IN = lambda m: LO <= m < HI
def deps(every, g): return [m for m in range(LO, HI) if m % every in slots(every, g)]
def rows_of(L):
    """every timed row that runs trips of line L, on whatever card: (Simutrans line, row)"""
    return [(s, g) for K, x in D.items() for s in x['sims'] for g in s['legs'] if not g.get('untimed') and L in (g.get('lines') or [K])]
def first(st, off):
    o = {}
    for z, m in zip(st, off): o.setdefault(z, m)
    return o
def look(L, FAR=FAR):
    """rows, real trips, {trip: nearest slot (row index, minutes off, reaches the real last stop)}, {row index: real times worked back to the row's first stop}"""
    rows = rows_of(L); tr = [t for t in T[L] if IN(t['dep'])]; near = {}; hit = {}
    for t in tr:
        best = None
        for q, (s, g) in enumerate(rows):
            st = g['stops'][:-1] + [g['to']]; of = first(st, g['_off']); com = []; last = -1
            for k, z in enumerate(t['S']):
                j = next((i for i, y in enumerate(st) if y == z and i > last), None)
                if j is not None: com.append((k, j)); last = j
            if len(com) < 2 or len(com) < .3 * min(len(t['S']), len(st)): continue
            back = t['times'][com[0][0]] - g['_off'][com[0][1]]; hit.setdefault(q, []).append(back)
            for m in slots(s['every'], g):
                d = (back - m + s['every'] // 2) % s['every'] - s['every'] // 2
                key = (len(com) < .55 * len(t['S']), abs(d))
                if best is None or key < best[0]: best = (key, q, d, t['S'][-1] in st[com[0][1]:])
        near[id(t)] = best
    return rows, tr, near, hit
def heads(t, g):
    """the trip calls at the row's first stop and goes on in the row's direction: its minute there, else None"""
    st = g['stops'][:-1] + [g['to']]
    if g['fr'] not in t['S'][:-1]:                          # a trip that starts at the row's second stop, a minute or two on (770 from Skuteč, KB)
        return t['dep'] - g['_off'][1] if t['S'][0] == st[1] and g['_off'][1] <= 2 else None
    k = t['S'].index(g['fr']); nx = set(t['S'][k + 1:]) & set(st[1:]); return t['times'][k] if len(nx) >= max(1, .3 * min(len(t['S']) - k - 1, len(st) - 1)) else None
def idle(L):
    """[(row's first stop, minute, the real trip 8 hours away or None)]: the typed departures of 12:00-20:00 with no real bus from that stop in that direction within FAR minutes. Every real
    trip stands for one slot only, the nearest over all rows that start there in its direction (703 14:40 for the line by Poděčely, not for the 14:36). A slot of an every-480 row
    whose real trip runs 8 hours earlier (11:45 for 19:45) is given with it."""
    rows = rows_of(L); sl = [(q, m) for q, (s, g) in enumerate(rows) for m in deps(s['every'], g)]; used = set(); out = []; far = {}
    own = {q: [t for l in (rows[q][1].get('lines') or [L]) for t in T[l]] for q in range(len(rows))}; seen = {}
    for q, (s, g) in enumerate(rows):
        for t in own[q]:
            m = heads(t, g)
            if m is not None: seen.setdefault(id(t), (t, []))[1].append((q, m))
    for t, v in seen.values():
        c = sorted((t['S'][-1] not in rows[q][1]['stops'] + [rows[q][1]['to']], rows[q][0]['every'] != 480, abs(m - x), q, x) for q, m in v for r, x in sl if r == q and abs(m - x) <= FAR)
        if c: used.add(c[0][3:])                                # the slot that reaches the trip's own end, an exact line first
        for q, m in v:
            if rows[q][0]['every'] == 480 and not IN(m): far.setdefault(q, []).append(m)
    for q, x in sl:
        if (q, x) not in used: out.append((rows[q][1]['fr'], x, next((m for m in far.get(q, []) if abs(m + 480 - x) <= FAR and m >= 600), None)))
    return out
RIDE = {}                                                # the shortest real ride between neighbouring stops, either way: empty runs
for tr in T.values():
    for t in tr:
        for a, b, x, y in zip(t['S'], t['S'][1:], t['times'], t['times'][1:]):
            for u, v in ((a, b), (b, a)):
                if u != v and y - x < RIDE.setdefault(u, {}).get(v, 999): RIDE[u][v] = max(1, y - x)
def ride(a, _c={}):
    """minutes of an empty run from stop a to every other stop"""
    import heapq
    if a not in _c:
        d = {a: 0}; h = [(0, a)]
        while h:
            x, u = heapq.heappop(h)
            if x > d[u]: continue
            for v, w in RIDE.get(u, {}).items():
                if x + w < d.get(v, 9999): d[v] = x + w; heapq.heappush(h, (x + w, v))
        _c[a] = d
    return _c[a]
def real_need(trips, empty=True):
    """the fewest buses that run all the trips on their real minutes: a bus takes a next trip from the stop where it stands at once (it often turns in 0 or 1 minute), from another
    stop after an empty run (empty=False: never). Trips minus the largest matching of a trip to the next one of its bus."""
    tr = sorted(trips, key=lambda t: t['dep']); nx = [[j for j, u in enumerate(tr) if u is not t and u['dep'] >= t['arr'] and
          (u['S'][0] == t['S'][-1] or empty and u['dep'] >= t['arr'] + ride(t['S'][-1]).get(u['S'][0], 9999))] for t in tr]; pv = {}
    def take(i, seen):
        for j in nx[i]:
            if j in seen: continue
            seen.add(j)
            if j not in pv or take(pv[j], seen): pv[j] = i; return True
        return False
    return len(tr) - sum(take(i, set()) for i in range(len(tr)))
if __name__ == '__main__':
    for L in D:
        rows, tr, near, hit = look(L)
        print(f"\n## {L}: real {len(tr)}, at once {real_need(tr)} buses")
        for q, (s, g) in enumerate(rows): print(f"   {s['name']}: {g['fr']} -> {g['to']} rt {g['rt']}: {' '.join(map(hm, deps(s['every'], g)))}")
        print('   no real bus:', '; '.join(f"{z} {hm(m)}" + (f' (real {hm(e)})' if e else '') for z, m, e in idle(L)) or '-')
        for t in tr:
            b = near[id(t)]
            if b is None: print(f"   NO ROW {hm(t['dep'])} {t['S'][0]} -> {t['S'][-1]}")
            elif abs(b[2]) > FAR or not b[3]: print(f"   {'far %+d' % b[2] if abs(b[2]) > FAR else 'ends off'} {hm(t['dep'])} {t['S'][0]} -> {t['S'][-1]}{'' if b[3] else ' (last stop not on the row)'} [{rows[b[1]][0]['name']}]")

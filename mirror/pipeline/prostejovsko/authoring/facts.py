"""What the texts and the method check say about every line, counted from the design and the real trips (never typed by hand): per line and direction the real trips of
12:00-20:00, the typed departures, the real trips more than FAR minutes from a slot, the slots with no real trip within FAR minutes, and the buses the real trips alone would need.
A real trip is read at the first stop it shares with a row; its time is given at its own first stop, a slot at the row's first stop."""
from design import *
FAR = 15; LO, HI = 720, 1200
def slots(every, g):
    kr = g.get('knot_rt', 0); return sorted((tmin(a) - kr) % every for a in (g.get('at') or g['knot_at']))
def deps(every, g): return [m for m in range(LO, HI) if any((m - s) % every == 0 for s in slots(every, g))]
def look(L, FAR=FAR):
    """[(first stop, last stop, real trips, typed departures, far trips, idle slots)] per direction of the main pair of ends"""
    sims = D[L]['sims']; own = [L] + (['444'] if L == '445' else [])
    rows = [(s, g) for s in sims for g in s['legs']]
    near = {}; hit = {}
    tr = [t for l in own for t in T[l] if LO <= t['dep'] < HI and (l != '444' or (L == '445') == (t['S'][-1] == 'Skřípov, LINAPLAST'))]   # the 13:45 of 444 is typed on card 445
    for t in tr:
        best = None
        for q, (s, g) in enumerate(rows):
            st = g['stops']; com = []; last = -1
            for k, z in enumerate(t['S']):
                if z in st and st.index(z) > last: com.append((k, st.index(z))); last = st.index(z)
            if len(com) < 2: continue
            off = t['times'][com[0][0]] - g['_off'][com[0][1]]            # the trip's time worked back to the row's first stop
            for m in slots(s['every'], g):
                d = (off - m + s['every'] // 2) % s['every'] - s['every'] // 2
                key = (len(com) < 0.6 * len(t['S']), abs(d))
                if best is None or key < best[0]: best = (key, q, d, off - d, g['to'] == t['S'][-1] or t['S'][-1] in st)
        near[id(t)] = best
    for t in [t for l in own for t in T[l] if l != '444' or (L == '445') == (t['S'][-1] == 'Skřípov, LINAPLAST')]:   # the whole day: a slot at 12:05 stands for the 11:55
        for q, (s, g) in enumerate(rows):
            st = g['stops']; com = [z for z in t['S'] if z in st]
            if len(com) >= 2 and st.index(com[0]) < len(st) - 1 - st[::-1].index(com[-1]) and (len(set(st)) == len(st) or run_(t['S'], st)):
                off = t['times'][t['S'].index(com[0])] - g['_off'][st.index(com[0])]; hit.setdefault(q, []).append(off)
    return rows, tr, near, hit
def run_(a, b):
    """a loop: the trip a goes round the same way as the row b (its stops, first calls, mostly in the row's order)"""
    q = [b.index(z) for z in dict.fromkeys(a) if z in b]; return sum(y > x for x, y in zip(q, q[1:])) > len(q) / 2
def real_need(trips):
    """buses the trips need at least at one moment (each trip and 2 minutes), the afternoon as it is"""
    ev = sorted([(t['dep'], 1) for t in trips] + [(t['arr'] + 2, -1) for t in trips]); n = b = 0
    for _, x in ev: n += x; b = max(b, n)
    return b
if __name__ == '__main__':
    import sys
    sh = lambda z: z.split(', ', 1)[-1] if z.startswith('Prostějov, ') else z
    for L in D:
        rows, tr, near, hit = look(L)
        print(f"\n## {L}: real {len(tr)}, buses at once {real_need(tr)}; typed " + '; '.join(f"{s['name']} e{s['every']} {need(s['every'], s['legs'])}b" for s in D[L]['sims']))
        for q, (s, g) in enumerate(rows):
            dp = deps(s['every'], g); idle = [m for m in dp if not any(abs(m - x) <= FAR for x in hit.get(q, []))]
            print(f"   {s['name']}: {sh(g['fr'])} -> {sh(g['to'])} rt {g['rt']}: {' '.join(map(hm, dp))} | no real bus: {' '.join(map(hm, idle)) or '-'}")
        for t in tr:
            b = near[id(t)]
            if b is None: print(f"   NO ROW {hm(t['dep'])} {sh(t['S'][0])} -> {sh(t['S'][-1])} ({t['sp']})")
            elif abs(b[2]) > FAR or not b[4]: print(f"   {'far ' + str(b[2]) if abs(b[2]) > FAR else 'ends'} {hm(t['dep'])} {sh(t['S'][0])} -> {sh(t['S'][-1])}{'' if b[4] else ' (last stop not on the row)'}")

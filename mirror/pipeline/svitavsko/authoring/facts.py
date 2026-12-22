"""What the texts and the method check say about every line, counted from the design and the real trips (never typed by hand): per line the real trips that leave between 12:00
and 20:00, the typed departures of every row, the real trips more than FAR minutes from a slot, the slots with no real trip within FAR minutes, and the buses the real trips
alone would need. A real trip is read at the first stop it shares with a row; its time is given at its own first stop, a slot at the row's first stop.
python3 -X utf8 authoring/facts.py [line ...]"""
from design import *
FAR = 15; LO, HI = 720, 1200
def slots(every, g):
    if g.get('untimed'): return []
    kr = g.get('knot_rt', 0); return sorted((tmin(a) - kr) % every for a in (g.get('at') or g['knot_at']))
def deps(every, g): return [m for m in range(LO, HI) if any((m - s) % every == 0 for s in slots(every, g))]
def own(L):
    """the rows that can carry a trip of line L: its own Simutrans lines and the rows other lines run under its number"""
    return [(s, g) for K, x in D.items() for s in x['sims'] for g in s['legs'] if L in g.get('lines', [K])]
def mine(L, t):
    """the fast trips of 910 (by Rudoltice, not by Luková) are typed on Orlickoústecko as 910 + 870"""
    return L != '910' or any('Anenská Studánka' in z for z in t['S'])
def look(L, FAR=FAR):
    rows = own(L); near = {}; hit = {}; tr = [t for t in T[L] if LO <= t['dep'] < HI and mine(L, t)]
    for t in tr:
        best = None
        for q, (s, g) in enumerate(rows):
            st = g['stops']; com = []; last = -1
            for k, z in enumerate(t['S']):
                i = next((i for i in range(last + 1, len(st)) if st[i] == z), None)
                if i is not None and (not com or i - com[-1][1] < 12): com.append((k, i)); last = i
            if len(com) < 2: continue
            off = t['times'][com[0][0]] - g['_off'][com[0][1]]            # the trip's time worked back to the row's first stop
            for m in slots(s['every'], g):
                d = (off - m + s['every'] // 2) % s['every'] - s['every'] // 2
                key = (len(com) < 0.55 * len(t['S']), abs(d))
                if best is None or key < best[0]: best = (key, q, d, off - d, t['S'][-1] in st)
            if len(com) >= .55 * len(t['S']): hit.setdefault(q, []).append(off)
        near[id(t)] = best
    return rows, tr, near, hit
def real_need(trips):
    """buses the trips need at least at one moment (each trip and 2 minutes), the afternoon as it is"""
    ev = sorted([(t['dep'], 1) for t in trips] + [(t['arr'] + 2, -1) for t in trips]); n = b = 0
    for _, x in ev: n += x; b = max(b, n)
    return b
if __name__ == '__main__':
    for L in sys.argv[1:] or ARGS or D:
        rows, tr, near, hit = look(L)
        print(f"\n## {L}: real {len(tr)}, buses at once {real_need(tr)}; typed " + '; '.join(f"{s['name']} e{s['every']} {need(s['every'], s['legs'])}b" for s in D[L]['sims']))
        ends = {}
        for t in tr: ends.setdefault((t['S'][0], t['S'][-1]), []).append(t['dep'])
        for (a, b), v in ends.items(): print(f"   real {a} -> {b}: {' '.join(map(hm, sorted(v)))}")
        for q, (s, g) in enumerate(rows):
            dp = deps(s['every'], g); idle = [m for m in dp if not any(abs(m - x) <= FAR for x in hit.get(q, []))]
            print(f"   {s['name']}: {g['fr']} -> {g['to']} rt {g['rt']}: {' '.join(map(hm, dp))} | no real bus: {' '.join(map(hm, idle)) or '-'}")
        for t in tr:
            b = near[id(t)]
            if b is None: print(f"   NO ROW {hm(t['dep'])} {t['S'][0]} -> {t['S'][-1]} ({t['sp']})")
            elif abs(b[2]) > FAR or not b[4]: print(f"   {'far ' + str(b[2]) if abs(b[2]) > FAR else 'ends'} {hm(t['dep'])} {t['S'][0]} -> {t['S'][-1]}{'' if b[4] else ' (last stop not on the row)'} [{rows[b[1]][0]['name']}]")

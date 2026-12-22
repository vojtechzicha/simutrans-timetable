"""What the texts and the method check say about every line, counted from the design and the real trips (never typed by hand): the real trips of 12:00-20:00, the typed
departures, the real trips more than FAR minutes from a slot, the slots with no real trip within FAR minutes, and the buses the real trips alone would need.
A real trip is read at the first stop it shares with a row and worked back to the row's first stop."""
from design import *
FAR = 15; LO, HI = 720, 1200
IN = lambda m: LO <= m < HI
HOST = {'871': '870', '910': '870', '907': '904', '960': '963'}      # numbers whose rows are on another card
def deps(every, g): sl = g['_sl']; return [m for m in range(LO, HI) if m % every in sl]
def numbers(L): return sorted({L} | {l for s in D[L]['sims'] for g in s['legs'] for l in g.get('lines', [])})
def common(st, gs):
    """[(index on the trip, index on the row)] of the stops they share, in running order"""
    com = []; last = -1
    for k, z in enumerate(st):
        if z in gs[last + 1:]: last = gs.index(z, last + 1); com.append((k, last))
    return com
def look(L):
    """rows [(Simutrans line, row)], real trips of the line (own number only), {trip: (minutes off, row number, its last stop is on the row)}, {row: [times worked back to its first stop]}"""
    H = HOST.get(L, L); rows = [(s, g) for s in D[H]['sims'] for g in s['legs'] if pax(g)]; own = len(rows)
    rows += [(s, g) for K, x in D.items() if K != H for s in x['sims'] for g in s['legs'] if L in g.get('lines', [])]      # rows of another card that run this number
    tr = [t for t in T[L] if IN(t['dep'])]; near = {}; hit = collections.defaultdict(list)
    for l in numbers(H):
        for t in T[l]:
            c = []
            for q, (s, g) in enumerate(rows):
                if l not in g.get('lines', [H] if q < own else []): continue
                com = common(t['S'], g['stops'])
                if len(com) < 2: continue
                m = t['times'][com[0][0]] - g['_off'][com[0][1]]; P = s['every']; share = len(com) / len(t['S'])
                if len(com) >= .3 * len(g['stops']) or share > .75: hit[q].append(m)
                d = min(((m - y + P // 2) % P - P // 2 for y in g['_sl']), key=abs); c.append((-share if share < .7 else -1, abs(d), q, d, t['S'][-1] in g['stops']))
            if c and l == L and IN(t['dep']): b = min(c); near[t['lic'], t['sp']] = (b[3], b[2], b[4])
    return rows, tr, near, hit, own
def far(L):
    rows, tr, near, hit, own = look(L); tr = [t for t in tr if L != '910' or 'Rudoltice, hlavní silnice' in t['S'] and 'Damníkov, škola' not in t['S']]      # 910 by Luková is on the Svitavsko page
    return [t for t in tr if (t['lic'], t['sp']) not in near or abs(near[t['lic'], t['sp']][0]) > FAR]
def idle(L):
    """slots of the interval rows with no real trip within FAR minutes"""
    rows, tr, near, hit, own = look(L)
    return [(g['fr'], m) for q, (s, g) in enumerate(rows[:own]) if not g.get('untimed') for m in deps(s['every'], g) if not any(abs(m - x) <= FAR for x in hit[q])]
def real_need(trips):
    """buses the trips need at least at one moment (each trip and 2 minutes), the afternoon as it is"""
    ev = sorted([(t['dep'], 1) for t in trips] + [(t['arr'] + 2, -1) for t in trips]); n = b = 0
    for _, x in ev: n += x; b = max(b, n)
    return b
def R(L, fr='', to=''):
    """the real trips of line L that pass fr between 12:00 and 20:00 and later to (by default: that leave their first stop then)"""
    n = 0
    for t in T[L]:
        i = next((k for k, s in enumerate(t['S']) if fr in s), None) if fr else 0
        if i is None or not IN(t['times'][i]) or i == len(t['S']) - 1 or to and not any(to in s for s in t['S'][i + 1:]): continue
        n += 1
    return n
def Y(L, fr, to):
    """the typed departures of all rows of the card from fr to to, 12:00-20:00"""
    n = 0
    for s in D[L]['sims']:
        for g in s['legs']:
            i = next((k for k, z in enumerate(g['stops']) if fr in z), None)
            if not pax(g) or i is None or not any(to in z for z in g['stops'][i + 1:]): continue
            n += sum(1 for q in g['_sl'] for m in range((q + g['_off'][i]) % s['every'], 1440, s['every']) if IN(m))
    return n

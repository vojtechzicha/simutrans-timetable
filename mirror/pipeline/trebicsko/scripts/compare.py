"""Real trips against typed rows, per public line (copied from olomoucko/scripts; used by authoring/set_lines.py for the To check list and by authoring/write_method_check.py).
compare(LINES, T): {line: dict(trips=[…], slots=[…], buses)}; T = trips.json with t['S'] = the stop names of the page."""
import collections
IN = lambda m: 720 <= m < 1200
mn = lambda v: int(v.split(':')[0]) * 60 + int(v.split(':')[1])
def offs(T, ls, st, rt):
    """minutes from the first stop: a real trip with this very road, else the median hop by hop, stretched to the running time"""
    tr = [t for l in ls for t in T.get(l, [])]
    for t in tr:
        s = t['S']
        for i in range(len(s) - len(st) + 1):
            if s[i:i + len(st)] == st: k = rt / max(1, t['times'][i + len(st) - 1] - t['times'][i]); return [round((t['times'][i + j] - t['times'][i]) * k) for j in range(len(st))]
    o = [0]
    for a, b in zip(st, st[1:]):
        d = sorted(t['times'][t['S'].index(a) + 1] - t['times'][t['S'].index(a)] for t in tr if a in t['S'][:-1] and t['S'][t['S'].index(a) + 1] == b)
        o.append(o[-1] + (d[len(d) // 2] if d else 2))
    k = rt / max(1, o[-1]); return [round(x * k) for x in o]
def rows(LINES, T):
    out = []
    for L, x in LINES.items():
        for y in x['sim']:
            pq = None
            for i, g in enumerate(y['legs']):
                P = y['every']; ls = g.get('lines', [L])
                q = [mn(v) % P for v in g['at']] if g.get('at') else [(m + y['legs'][i - 1]['rt']) % P for m in (pq or [])]; pq = q
                if g.get('untimed') and str(g.get('note', '')).startswith('empty'): continue
                o = offs(T, ls, g['stops'], g['rt'])
                if g.get('knot'):        # the real bus stands at this stop on the way, the one here does not: every stop from it on comes knot_rt after the start
                    a = g['stops'].index(g['knot']); w = next(t['times'][t['S'].index(g['knot'])] - t['times'][0] for l in ls for t in T[l] if t['S'][0] == g['stops'][0] and g['knot'] in t['S'])
                    o = offs(T, ls, g['stops'], g['rt'] + w - g['knot_rt']); o = [min(v, g['knot_rt']) if i < a else v - w + g['knot_rt'] for i, v in enumerate(o)]
                out.append(dict(card=L, n=y['name'], P=P, st=g['stops'], o=o, q=q, ls=ls, rt=g['rt'], need=0))
    return out
def fits(r, s):
    """the part of the road a row and a trip share, in the row's direction: (first, last stop) or None"""
    com = [z for z in s if z in r['st']]
    if len(com) < 2: return None
    a = com[0]; b = next((z for z in reversed(com) if r['st'].index(z) > r['st'].index(a)), None)
    return (a, b, len(com)) if b else None
def minbuses(tr):
    """fewest buses that run these trips: a bus takes a next trip that starts in the town (a town line: at the stop) where it is, at the earliest in the minute it comes"""
    tr = sorted(tr, key=lambda t: t['times'][0]); town = lambda z: z.split(',')[0]
    one = len({town(z) for t in tr for z in (t['S'][0], t['S'][-1])}) == 1; key = (lambda z: z) if one else town
    adj = [[j for j, b in enumerate(tr) if j != i and key(a['S'][-1]) == key(b['S'][0]) and 0 <= b['times'][0] - a['times'][-1]] for i, a in enumerate(tr)]; m = {}
    def aug(i, seen):
        for j in adj[i]:
            if j in seen: continue
            seen.add(j)
            if j not in m or aug(m[j], seen): m[j] = i; return True
        return False
    return len(tr) - sum(aug(i, set()) for i in range(len(tr)))
def compare(LINES, T):
    R = rows(LINES, T); out = {}
    for L, tr in T.items():
        mine = [r for r in R if L in r['ls']]; day = [t for t in tr if IN(t['times'][0])]; A = []; used = collections.defaultdict(lambda: 999)
        for t in tr:
            best = None; cov = set()
            for k, r in enumerate(mine):
                f = fits(r, t['S'])
                if not f: continue
                i = r['st'].index(f[0]); m = t['times'][t['S'].index(f[0])]; cov |= {z for z in t['S'] if z in r['st']}
                for q in r['q']:
                    d = (m - q - r['o'][i] + r['P'] // 2) % r['P'] - r['P'] // 2; x = (abs(d) + (0 if f[2] >= .6 * len(t['S']) else 30), d, r['n'], f)
                    if best is None or x[0] < best[0]: best = x
                    for v in range(q, 1440, r['P']):
                        if IN(v): used[k, v] = min(used[k, v], abs(m - v - r['o'][i]))
            if t in day: A.append(dict(t=t, d=best[1] if best else None, n=best[2] if best else None, miss=[z for z in t['S'] if z not in cov]))
        sl = [dict(n=r['n'], fr=r['st'][0], to=r['st'][-1], m=v, d=used[k, v], P=r['P']) for k, r in enumerate(mine) for q in r['q'] for v in range(q, 1440, r['P']) if IN(v)]
        out[L] = dict(trips=A, slots=sorted(sl, key=lambda x: (x['n'], x['fr'], x['m'])), buses=minbuses(day))
    return out
def stretch(LINES, T, L, a, b):
    """departures at a towards b, 12:00-20:00: (real, typed on the rows of this public line)"""
    r = sorted(t['times'][t['S'].index(a)] for t in T[L] if a in t['S'] and b in t['S'][t['S'].index(a) + 1:] and IN(t['times'][t['S'].index(a)]))
    q = sorted(m for x in rows(LINES, T) if L in x['ls'] and a in x['st'] and b in x['st'][x['st'].index(a) + 1:] for v in x['q'] for m in range((v + x['o'][x['st'].index(a)]) % x['P'], 1440, x['P']) if IN(m))
    return r, q

"""Every real trip that leaves 12:00-20:00 against the typed departures:   python3 -X utf8 authoring/compare.py [line ...]
For each trip the typed row that covers most of its stops in order and leaves nearest to it (the time is read at the first stop both share); prints the difference and the stops the row does not call at. Then, per
Simutrans line and row, the typed departures of 12:00-20:00 with no real trip of any line of the page on that road within 10 minutes. compare() is used by write_method_check.py."""
import json, os, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); ARG = sys.argv[1:]
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json'); hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
R = [dict(L=L, sp=t['sp'], lic=t['lic'], st=[lib.AL(lib.nm(z)) for z in t['stops']], tm=t['times']) for L, tr in T.items() for t in tr]
STEP = {}
for r in R:
    for a, b, x, y in zip(r['st'], r['st'][1:], r['tm'], r['tm'][1:]): STEP.setdefault((a, b), []).append(y - x)
runs = []
for L, x in S.items():
    for y in x['sim']:
        for i, g in enumerate(y['legs']):
            if g['untimed']: continue
            o = [0]
            for a, b in zip(g['stops'], g['stops'][1:]): o.append(o[-1] + (statistics.median(STEP[a, b]) if (a, b) in STEP else 1))
            k = g['rt'] / max(1, o[-1]); runs.append(dict(L=L, n=y['name'], E=y['every'], i=i, g=g, o=[round(v * k) for v in o]))
def cover(st, g):                                         # the longest run of the trip's stops that the row calls at in the same order
    pos = 0; hit = []
    for j, z in enumerate(st):
        if z in g[pos:]: hit.append((j, g.index(z, pos))); pos = hit[-1][1] + 1
    return hit
def best(r):
    out = []
    for u in runs:
        h = cover(r['st'], u['g']['stops'])
        if len(h) < 2: continue
        j, k = h[0]
        d = min(((q + u['o'][k] - r['tm'][j] + u['E'] / 2) % u['E'] - u['E'] / 2 for q in u['g']['real']), key=abs)
        out.append((-round(len(h) / len(r['st']) * 5), abs(d), -len(h), d, u, [z for i, z in enumerate(r['st']) if i not in {a for a, _ in h}]))
    return min(out, key=lambda x: x[:3]) if out else None
def compare(L):
    o = []
    for r in sorted((r for r in R if r['L'] == L and 720 <= r['tm'][0] < 1200), key=lambda r: (r['sp'] % 2 == 0, r['tm'][0])):
        b = best(r); o.append((r, b))
    return o
def unreal(L):                                            # typed departures without a real trip near them
    o = []
    for u in (u for u in runs if u['L'] == L):
        for q in u['g']['real']:
            for m in range(q % u['E'], 1440, u['E']):
                if not 720 <= m < 1200: continue
                ok = any(len(h := cover(r['st'], u['g']['stops'])) >= 2 and abs(r['tm'][h[0][0]] - m - u['o'][h[0][1]]) <= 10 and len(h) >= 0.4 * min(len(r['st']), len(u['g']['stops'])) for r in R)
                if not ok: o.append((u['n'], u['g']['fr'], hm(m), u['g']['to']))
    return o
if __name__ == '__main__':
    for L in ARG or list(S):
        print('==', L, S[L]['name'])
        for r, b in compare(L):
            sh = lambda s: s.replace(', autobusové nádraží', ' AN')
            print(f"  {r['sp']:>4} {hm(r['tm'][0])} {sh(r['st'][0])} → {hm(r['tm'][-1])} {sh(r['st'][-1])} | " + (f"{b[4]['n']} ({sh(b[4]['g']['fr'])[:22]}) {b[3]:+.0f} min" + (f" | not: {', '.join(b[5])}" if b[5] else '') if b else 'NO ROW'))
        u = unreal(L)
        if u: print('   no real bus near:', '; '.join(f'{n} {sh(a)} {m}' for n, a, m, z in u))

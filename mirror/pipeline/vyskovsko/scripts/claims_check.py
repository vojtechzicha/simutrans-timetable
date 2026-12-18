"""Claims check of the Vyškovsko sheet -> audit-claims.txt (run by run.py --audits).
1. Every typed slot 13:00-19:00 has a real trip of its leg's line(s) passing the leg's read point (its terminal, or its knot) within 3 min, the
   trip running on to the leg's core point: else the slot is a trip that does not run (listed with the nearest real trip).
2. No real trip stands within 3 min of slots of two legs (two Simutrans lines typing one real trip).
3. Slots outside 13:00-19:00 are the pattern repeating beyond the hours it stands for: counted, not listed.
Read from data/derived/schedule.json and trips.json; a leg's trips are read as 05_schedule reads them (via / notvia on the whole trip)."""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'derived')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'odis-regional-hko', 'scripts'))
import lib
S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); T = lib.load('trips.json')
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
ST = {L: [(t, [lib.AL(lib.nm(x)) for x in t['stops']]) for t in tr] for L, tr in T.items()}
def cands(g):
    rd = g.get('knot_stop') or g['fr']; out = []
    for L in g['lines']:
        for t, st in ST.get(L, []):
            if rd not in st: continue
            i = st.index(rd)
            if g['core_to'] not in st[i + 1:]: continue
            if any(v not in st for v in g.get('via', [])) or any(v in st for v in g.get('notvia', [])): continue
            out.append(((L, t['lic'], t['sp']), t['times'][i] - g.get('kr', 0)))
    return out
ghost, outside, claims = [], 0, collections.defaultdict(list)
for L, x in S.items():
    if L[0] == '_': continue
    for s in x['sim']:
        P = s['every']
        for gi, g in enumerate(s['legs']):
            if g['untimed']: continue
            cs = cands(g)
            for r in g['real']:
                for t in range(r, 1440, P):
                    if not 780 <= t < 1140: outside += 1; continue
                    near = [(abs(d - t), k, d) for k, d in cs if abs(d - t) <= 3]
                    if not near:
                        nb = min(((abs(d - t), d) for _, d in cs), default=None)
                        ghost.append(f"   {L} {s['name']} from {g['fr']} {hm(t)}" + (f"   (nearest real {hm(nb[1])}, {nb[0]} min)" if nb else '   (no real trip on this leg)'))
                    if near: _, k, d = min(near); claims[k].append((L, s['name'], gi, g['fr'], hm(t)))   # the real trip a slot stands for: its nearest
dbl = {k: v for k, v in claims.items() if len({(a, b, c) for a, b, c, _, _ in v}) > 1}
o = ['# Claims check, Vyškovsko', '', f'1. Typed slots 13:00-19:00 with no real trip within 3 min at the read point: {len(ghost)}'] + ghost
o += ['', f'2. Real trips within 3 min of slots of two legs: {len(dbl)}'] + [f"   {k[0]}/{k[2]} ({k[1]}): " + '; '.join(f'{a} {b} from {d} {e}' for a, b, c, d, e in v) for k, v in dbl.items()]
o += ['', f'3. Slots outside 13:00-19:00 (the pattern repeating): {outside}', '']
open(os.path.join(ROOT, 'audit-claims.txt'), 'w', encoding='utf-8').write('\n'.join(o))
print('claims: ghosts', len(ghost), 'doubles', len(dbl))

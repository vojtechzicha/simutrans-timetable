"""registers/ULK/2026-12-22/reports/minutes_most.tsv: the typed minutes of every Simutrans line at every stop, and --joint: departures at the main stops, real against typed.
A stop's minute = the leg's slot + the running time to that stop, read piece by piece from the real trips of the leg's lines (median of the trips that run from one stop straight to the next)."""
import collections, json, os, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); JOINT = '--joint' in sys.argv
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json'); S = lib.load('schedule.json'); hm = lib.hm
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
def offsets(g):
    """minutes from the first stop to every stop of a leg"""
    st = g['stops']; near = [t for L in g['lines'] for t in T[L]]
    whole = [t for t in near if any(t['S'][i:i + len(st)] == st for i in range(len(t['S']) - len(st) + 1))]
    if whole:
        aft = [t for t in whole if 780 <= t['dep'] < 1140] or whole; O = []
        for t in aft:
            i = next(i for i in range(len(t['S']) - len(st) + 1) if t['S'][i:i + len(st)] == st)
            if t['times'][i + len(st) - 1] - t['times'][i] in (g['rt'], g['rt'] + 0): O.append([m - t['times'][i] for m in t['times'][i:i + len(st)]])
        O = O or [[m - t['times'][0] for m in t['times'][:len(st)]] for t in aft]
        return [round(statistics.median(o[k] for o in O)) for k in range(len(st))]
    out = [0]
    for a, b in zip(st, st[1:]):
        d = [t['times'][i + 1] - t['times'][i] for t in near for i in range(len(t['S']) - 1) if t['S'][i] == a and t['S'][i + 1] == b] or \
            [t['times'][i + 1] - t['times'][i] for t in near for i in range(len(t['S']) - 1) if t['S'][i] == b and t['S'][i + 1] == a] or [3]
        out.append(out[-1] + statistics.median(d))
    k = g['rt'] / out[-1] if out[-1] else 1
    return [round(o * k) for o in out]
rows = []; TY = collections.defaultdict(list)
for L, x in S.items():
    if L[0] == '_': continue
    for y in x['sim']:
        for g in y['legs']:
            if g['untimed']: continue
            P = y['every']
            for i, (z, o) in enumerate(zip(g['stops'], offsets(g))):
                last = i == len(g['stops']) - 1; m = sorted({(r + o) % P for r in g['real']}); ts = [t for t in range(1440) if t % P in m]
                if not last: TY[z] += [(t, y['name'], g['to'], g['stops'][i + 1]) for t in ts if 720 <= t < 1200]
                txt = ' '.join(':%02d' % v for v in sorted({r % 60 for q in m for r in range(q, q + 60, P)})) if 60 % P == 0 else ' '.join(hm(t) for t in ts if 720 <= t < 1200)
                rows.append((y['name'], g['to'], z, ('arr ' if last else '') + txt, str(P), str(y['need'])))
F = os.path.join(PIPE, 'registers', 'ULK', '2026-12-22', 'reports', 'minutes_most.tsv')
open(F, 'w', encoding='utf-8').write('line\tto\tstop\tminutes (12:00-20:00, real clock time)\tevery\tbuses\n' + ''.join('\t'.join(r) + '\n' for r in rows)); print(len(rows), 'rows', F)
if JOINT:
    RE = collections.defaultdict(list)
    for L, tr in T.items():
        for t in tr:
            for i, (z, m) in enumerate(zip(t['S'], t['times'])):
                if i < len(t['S']) - 1 and 720 <= m < 1200: RE[z].append((m, L, t['S'][-1], t['S'][i + 1]))
    def wait(ds, a, b):
        d = sorted({x[0] for x in ds if a <= x[0] <= b + 60}); w = []
        for m in range(a, b):
            n = [x for x in d if x >= m]
            if n: w.append(n[0] - m)
        return sum(w) / len(w) if w else 0
    M = 'Most, '; Q = [(M + 'nádraží', M + 'Rudolická MUS a.s.'), (M + 'nádraží', M + 'Sever'), (M + 'nádraží', M + 'TESCO'), (M + 'Obchodní dům PRIOR', M + '1. náměstí'), (M + 'Obchodní dům PRIOR', M + 'Josefa Skupy'),
         (M + 'Obchodní dům PRIOR', M + 'Okresní soud'), (M + 'Obchodní dům PRIOR', M + 'Sportovní hala'), (M + '1. náměstí', M + 'Aquadrom'), (M + '1. náměstí', M + 'Obchodní dům PRIOR'), (M + '1. náměstí', M + 'Československé mládeže'), (M + 'Dopravní podnik', M + 'Československé mládeže'),
         ('Litvínov, nádraží', 'Litvínov, náměstí Míru'), ('Litvínov, nádraží', 'Litvínov, areál staveb'), ('Litvínov, nádraží', 'Litvínov, Chudeřín, Bílý sloup'), ('Litvínov, Hamr, škola', 'Litvínov, Hamr, Sklářská'), ('Litvínov, náměstí Míru', 'Litvínov, nádraží'), ('Litvínov, Citadela', 'Litvínov, sportovní škola')]
    for z, nx in Q:
        r = [x for x in RE[z] if x[3] == nx or (nx.endswith('Sklářská') and x[3].endswith('Lounická'))]; t = [x for x in TY[z] if x[3] == nx or (nx.endswith('Sklářská') and x[3].endswith('Lounická'))]
        def joint(v, a, b): v = sorted(x for x in v if a <= x[0] < b); return sum(1 for p, q in zip(v, v[1:]) if q[0] - p[0] <= 1 and p[1] != q[1])
        print(f"{z} -> {nx.split(', ')[-1]}: 14-16 h departures real {sum(840 <= x[0] < 960 for x in r)} typed {sum(840 <= x[0] < 960 for x in t)}; within a minute of another line real {joint(r, 840, 960)} typed {joint(t, 840, 960)}; mean wait real {wait(r, 840, 960):.1f} typed {wait(t, 840, 960):.1f} | 12-20 h real {len(r)} typed {len(t)}")

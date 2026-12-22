"""Do the real buses leave together too?  python3 -X utf8 audit/bunch_check.py <sheet> [<sheet> ...] [--window 3]   (from pipeline/, 23 Dec 2026)
Rule "Real minutes come before even spacing" (kb/rules/bus-sheets.md): a line may be moved off its real minutes for spacing only where the real buses are spread out. For every pair of Simutrans lines whose rows run from one common stop straight on to
the same next two stops, 12:00-20:00: how often they leave that stop within the window, typed, and how often the real trips of the two rows do. Printed: pairs that are really together at least twice and at least twice as often as typed (moved apart
against reality?), and pairs typed together at least three times more often than really (put together by our typing). First common stop of each pair and direction only. Read by hand."""
import collections, importlib, json, os, sys
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W = int(sys.argv[sys.argv.index('--window') + 1]) if '--window' in sys.argv else 3; SH = [a for a in sys.argv[1:] if a[0] != '-' and not a.isdigit()]; sys.argv = sys.argv[:1]
os.environ['ODIS_BASE'] = os.path.join(PIPE, SH[0]); sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60); ROW = []
for s in SH:
    os.environ['ODIS_BASE'] = os.path.join(PIPE, s); importlib.reload(lib); ld = lambda f: json.load(open(os.path.join(PIPE, s, 'data', 'derived', f), encoding='utf-8')); T = collections.defaultdict(list)
    for L, v in ld('trips.json').items():
        for t in v: T[L].append(([lib.AL(lib.nm(z)) for z in t['stops']], t['times']))
    for L, x in ld('schedule.json').items():
        if L[0] == '_': continue
        for y in x['sim']:
            for g in y['legs']:
                st = [z if isinstance(z, str) else z[0] for z in g.get('stops') or []]; q = g.get('real') or []; rt = g.get('rt') or 0
                if len(st) < 3 or not q: continue
                tr = [(n, tm) for l in g['lines'] for n, tm in T.get(l, [])]; o = []
                for i, z in enumerate(st):
                    d = sorted(tm[n.index(z, n.index(st[0]))] - tm[n.index(st[0])] for n, tm in tr if st[0] in n and z in n[n.index(st[0]):]); o.append(d[len(d) // 2] if d else round(rt * i / (len(st) - 1)))
                real = collections.defaultdict(set)
                for n, tm in tr:
                    for i in range(len(n) - 2): real[(n[i], n[i + 1], n[i + 2])].add(tm[i] % 1440)
                ROW.append((s, y['name'], y['every'], st, [m for m0 in q for m in range(m0 % y['every'], 1440, y['every'])], o, real, tuple(sorted(g['lines']))))
IN = lambda m: 720 <= m % 1440 < 1200; near = lambda a, b: sum(any(abs(p - r) <= W for r in b) for p in a); done = set(); out = []
for i, a in enumerate(ROW):
    for b in ROW[i + 1:]:
        if (a[0], a[1]) == (b[0], b[1]): continue
        tri = {(b[3][k], b[3][k + 1], b[3][k + 2]): k for k in range(len(b[3]) - 2)}
        k = next((k for k in range(len(a[3]) - 2) if (a[3][k], a[3][k + 1], a[3][k + 2]) in tri), None)
        if k is None: continue
        z = (a[3][k], a[3][k + 1], a[3][k + 2]); key = (a[0], a[1], b[0], b[1], z[0])
        if key in done: continue
        done.add(key); ta = sorted((m + a[5][k]) % 1440 for m in a[4] if IN(m + a[5][k])); tb = sorted((m + b[5][tri[z]]) % 1440 for m in b[4] if IN(m + b[5][tri[z]]))
        if a[7] == b[7]: continue                                   # two lines of one public line share their real trips: no pair of their own
        ra = sorted(m for m in a[6].get(z, ()) if IN(m)); rb = sorted(m for m in b[6].get(z, ()) if IN(m)); nt, nr = near(ta, tb), near(ra, rb)
        if nr >= 2 and nr >= 2 * max(nt, 1) or nt - nr >= 3: out.append((nt - nr, a, b, z, ta, tb, ra, rb, nt, nr))
for d, a, b, z, ta, tb, ra, rb, nt, nr in sorted(out, key=lambda x: x[0]):
    f = lambda v: ' '.join(map(hm, v)); print(f"{'REALLY TOGETHER, typed apart' if d < 0 else 'typed together, REALLY SPREAD'}: {a[0]} {a[1]} (e{a[2]}) + {b[0]} {b[1]} (e{b[2]}) at {z[0]} towards {z[1]}: typed {nt} together, real {nr}\n     {a[1]}: typed {f(ta)} | real {f(ra)}\n     {b[1]}: typed {f(tb)} | real {f(rb)}")
print(len(done), 'pairs of rows with a common road;', sum(x[0] < 0 for x in out), 'really together but typed apart;', sum(x[0] > 0 for x in out), 'typed together though really spread')

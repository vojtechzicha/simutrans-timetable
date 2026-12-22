"""Places that lose a third or more of their buses, however few they are:  python3 -X utf8 audit/share_check.py <all sheets of the kraj> [--stops]   (from pipeline/, 23 Dec 2026)
settle_check.py and oneway_check.py start at two buses; a hamlet that falls from two buses to one was never listed (Biskupice-Pulkov, Pulkov on 814). Counted 12:00-20:00, all named sheets together: the buses one can
get on at a place (it is not the end of the trip) and the buses one can get off, real and typed, each trip once. Place = village or village part by the timetable's own columns (registers/PLK/parts.py).
In IDS JMK those columns hold ordinary stops too: a row like "Boskovice - Komenskeho" is marked STOP when the town itself has other stops with buses, and hidden unless --stops is given. EXC = a stop of the place stands
under coverage_exceptions. Read by hand: a loop that passes twice counts once. Rows whose note begins with "empty" are not counted. A joined line is counted in its pieces (380, then 811), as its real trips are."""
import collections, importlib, json, os, re, sys
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SH = [a for a in sys.argv[1:] if a[0] != '-']; STOPS = '--stops' in sys.argv; sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); sys.path.insert(0, os.path.join(PIPE, 'registers', 'PLK')); os.environ['ODIS_BASE'] = os.path.join(PIPE, SH[0]); import lib, parts as pt
P = pt.parts(PIPE, SH); hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60); SET = {}; seen = set(); R = collections.defaultdict(list); T = collections.defaultdict(list); EX = {}
def calls(n, tm):
    z = [SET.get(x, x.split(',')[0]) for x in n]; on, off = {}, {}
    for i, q in enumerate(z):
        if any(w != q for w in z[i + 1:]): on.setdefault(q, tm[i])
        if any(w != q for w in z[:i]): off.setdefault(q, tm[i])
    for q, m in on.items(): yield (q, 'on'), m
    for q, m in off.items(): yield (q, 'off'), m
sheets = {}
for s in SH:
    os.environ['ODIS_BASE'] = os.path.join(PIPE, s); importlib.reload(lib); ld = lambda f: json.load(open(os.path.join(PIPE, s, f), encoding='utf-8')); tr = ld('data/derived/trips.json'); lab = ld('config.json').get('line_labels', {}); W = []
    for L, v in tr.items():
        for t in v:
            n = [lib.AL(lib.nm(z)) for z in t['stops']]
            for raw, x in zip(t['stops'], n): SET.setdefault(x, pt.settlement(P, raw))
            W.append((L, n, t['times'], (t['lic'], t['sp']), lab.get(L, L)))
    sheets[s] = (W, ld('data/derived/schedule.json')); EX.update({SET.get(z, z): 1 for z in ld('config.json').get('coverage_exceptions', {})})
for s, (W, S) in sheets.items():
    for L, n, tm, k, l in W:
        if k in seen: continue
        seen.add(k)
        for p, m in calls(n, tm):
            if 720 <= m < 1200: R[p].append((m, l))
    for L, x in S.items():
        if L[0] == '_': continue
        for y in x['sim']:
            prev = None
            for g in y['legs']:
                st = [q if isinstance(q, str) else q[0] for q in g.get('stops') or []]; q = g.get('real') or []; rt = g.get('rt') or 0
                if not st: prev = None; continue
                empty = re.match(r'\s*empty\b', g.get('note') or '', re.I)      # an empty run carries nobody: not a bus at the places it passes (23 Dec 2026)
                if g.get('untimed') or not q:
                    if prev is None: continue
                    q = [(m + prev[1]) % y['every'] for m in prev[0]]
                o = []
                for i, z in enumerate(st):
                    d = sorted(tm[n.index(z, n.index(st[0]))] - tm[n.index(st[0])] for l, n, tm, _, _ in W if l in g['lines'] and st[0] in n and z in n[n.index(st[0]):]); o.append(d[len(d) // 2] if d else round(rt * i / max(1, len(st) - 1)))
                for m0 in [] if empty else q:
                    for m in range(m0 % y['every'], 1440, y['every']):
                        for p, a in calls(st, [m + v for v in o]):
                            if 720 <= a % 1440 < 1200: T[p].append((a % 1440, y['name']))
                prev = (q, rt)
n = h = 0; towns = collections.Counter(p[0].split(' - ')[0] for p in T)
for p, r in sorted(R.items(), key=lambda x: (-(len(x[1]) - len(T[x[0]])) / len(x[1]), x[0])):
    t = T[p]
    if len(t) > len(r) * 2 / 3: continue
    stop = ' - ' in p[0] and towns[p[0].split(' - ')[0]] > 1
    if stop and not STOPS: h += 1; continue
    n += 1; print(f"{p[0]}, get {p[1]}: {len(r)} -> {len(t)} | real {' '.join(f'{hm(m)} {l}' for m, l in sorted(r))[:170]} | typed {' '.join(f'{hm(m)} {l}' for m, l in sorted(t))[:110]}" + (' | EXC' if p[0] in EX else '') + (' | STOP' if stop else ''))
print(n, 'rows of places that lose a third or more of their buses;', h, 'rows of single stops or parts of a served place hidden (--stops)')

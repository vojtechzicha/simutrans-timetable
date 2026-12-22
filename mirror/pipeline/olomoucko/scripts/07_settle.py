"""The count per part-village and direction (registers/PLK/settle_check.py, the version of 23 Dec that tells the parts of a town apart, all five sheets of the kraj together) reduced to this page:  python3 -X utf8 scripts/07_settle.py
Every settlement with fewer typed than real calls, and every settlement / hub / direction that is short, is counted again for this page's own lines, like with like: the real trips and the typed
departures that START 12:00-20:00, wherever they are when they pass (a typed row that starts before 12:00 counts when it stands for a real trip that starts later). From that count come off, on the
real side, the single trips of authoring/settle_reasons.py, which are not typed on their own road, and, in the plain count of calls, trips that never leave the settlement and runs the timetable
cuts in two at a stop there (the next trip leaves the same stop 0 to 5 minutes later; the rows run through). If more real trips than typed departures are left, the row is OPEN.
The row is also OPEN when it is short at the stop itself by two or more beyond those trips and the trips from before 12:00 that have no typed departure within 20 minutes of them (each typed one counts for one):
a departure that passes after 20:00 must not hide a missing one (Štěpánov, Moravská Huzová, 23 Dec). Short by one: listed as 'one'. What is short only because a trip left before 12:00 and passes later is listed trip by trip, with the typed departure next to it, if there is one.
Result: data/derived/settle.json, read by write_method_check.py."""
import collections, contextlib, io, json, os, runpy, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); SH = ['olomoucko', 'prostejovsko', 'prerovsko', 'sumpersko-jesenicko', 'zabrezsko']
D = lambda f: json.load(open(os.path.join(ROOT, 'data', 'derived', f), encoding='utf-8')); hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
WHY = runpy.run_path(os.path.join(ROOT, 'authoring', 'settle_reasons.py'))['WHY']; T = D('trips.json'); S = D('schedule.json'); NAMES = {s['name'] for L, x in S.items() if L[0] != '_' for s in x['sim']}
place = lambda s: G['_pt'].settlement(G['PARTS'], s)      # settle_check's settlement of a raw stop name: 'obec' or 'obec - part'
TR = {f"{L}/{t['sp']}": (t['stops'], t['times']) for L, tr in T.items() for t in tr}; DEP = {l: m[0] for l, (s, m) in TR.items()}; assert set(WHY) <= set(DEP), set(WHY) - set(DEP)
inside = lambda l, z: all(place(s) == z for s in TR[l][0])
START = collections.defaultdict(list)
for l, (s, m) in TR.items(): START[s[0]].append((m[0], l))
cut = lambda l, z: place(TR[l][0][-1]) == z and any(0 <= m - TR[l][1][-1] <= 5 and k != l and not inside(k, z) for m, k in START[TR[l][0][-1]])
os.chdir(PIPE); sys.argv = ['settle_check.py', '--min', '1', *SH]
# the shared script leaves empty runs out and counts a loop at each stay since 23 Dec; passes() below counts the same way
F = os.path.join(PIPE, 'registers', 'PLK', 'settle_check.py'); G = {'__file__': F, '__name__': 'settle_check'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(F, encoding='utf-8').read(), F, 'exec'), G)
IN = lambda m: 720 <= m < 1200
def passes(X):
    """like settle_check's rel, without its look at the clock: {(settlement, hub, direction): [(minute there, label, first minute)]}, 'calls' for the settlement alone; one ride counts once"""
    o = collections.defaultdict(list); one_ = lambda v: next((m for m in v if IN(m)), v[0])
    for n, tm, lab in X:
        V = G['_rd'].visits([G['SET'].get(s, s.split(',')[0]) for s in n])
        for z, v in V.items():
            o[z, '', 'calls'].append((one_([tm[i] for p in v for i in p]), lab, tm[0]))
            for h in G['HUBS']:
                if h == z or h not in V: continue
                w = V[h]; to = [tm[k] for i, k in v if w[-1][0] > k]; fr = [tm[i] for i, k in v if w[0][1] < i]
                if to: o[z, h, 'to'].append((one_(to), lab, tm[0]))
                if fr: o[z, h, 'from'].append((one_(fr), lab, tm[0]))
    return o
R = passes([x for x in G['REAL'] if x[2] in DEP]); Q = passes([x for x in G['TYPED'] if x[2] in NAMES])
keys = [(z, '', 'calls') for z in G['Z']] + [(z, h, d) for z in G['Z'] for h in G['HUBS'] for d in ('to', 'from')]
short = other = 0; used = collections.defaultdict(set); early = collections.defaultdict(dict); op = []; one = []; town = {}; ne = nw = nt = 0
for key in keys:
    z, h, d = key; A, B = (G['ra'][z], G['ya'][z]) if d == 'calls' else (G['r'][z, h, d], G['y'][z, h, d])
    if len(A) <= len(B): continue
    short += 1; mine = [x for x in A if x[1] in DEP]; typed = [x for x in B if x[1] in NAMES]
    if len(mine) <= len(typed): other += 1; continue
    a = [x for x in R[key] if IN(x[2])]; ea = [x for x in R[key] if x[2] < 720 and IN(x[0])]; b = [x for x in Q[key] if IN(x[2])]
    for x in sorted(x for x in Q[key] if x[2] < 720 and IN(x[0])):      # a typed row that starts before 12:00: whose is it, an early trip's or a later one's?
        n = min(a + ea, key=lambda r: abs(r[0] - x[0]), default=None)
        if n and n in a and abs(n[0] - x[0]) <= 20: b.append(x)
    k = len(a) - len(b); w = [x for x in a if x[1] in WHY]; q = [x for x in a if d == 'calls' and x not in w and (inside(x[1], z) or cut(x[1], z))]
    if k > len(w) + len(q): op.append((z, d, h, len(A), len(B), k, sorted(a), sorted(b), [x[1] for x in w + q]))
    free = []; pool = sorted(typed)
    for x in sorted(ea):                                  # early trips without a typed departure of their own near
        n = min(pool, key=lambda r: abs(r[0] - x[0]), default=None)
        if n and abs(n[0] - x[0]) <= 20: pool.remove(n)
        else: free.append(x)
    miss = len(mine) - len(typed) - len(free) - len(w) - len(q)
    if miss == 1 and k <= len(w) + len(q): one.append(f"{z} {d} {h} ({len(B)} for {len(A)})")
    if miss > 1 and k <= len(w) + len(q): op.append((z, d, h, len(A), len(B), f'{miss} at the stop', sorted(mine), sorted(typed), [x[1] for x in free + w + q]))
    if k > 0 and q: town[z] = [sorted(x[1] for x in q if inside(x[1], z)), sorted(x[1] for x in q if not inside(x[1], z))]; nt += 1
    if k > 0 and w and k > len(q): nw += 1; [used[x[1]].add(z) for x in w]
    if len(mine) - len(typed) > max(k, 0):
        ne += 1; te = [y for y in Q[key] if y[2] < 720 and IN(y[0])]; e = [x for x in ea if not any(abs(x[0] - y[0]) <= 5 for y in te)]      # an early trip typed on its own minute is no cause
        if not e and not any(IN(x[2]) and not IN(x[0]) for x in Q[key]): op.append((z, d, h, len(A), len(B), 'edge without a trip', sorted(mine), sorted(typed), []))
        for x in e: early[x[1]][z] = min((abs(x[0] - y[0]) for y in typed), default=999)
json.dump(dict(short=short, other=other, open=len(op), one=one, early_rows=ne, named_rows=nw, town_rows=nt, town=town, early={l: [hm(DEP[l]), sorted(v), max(v.values())] for l, v in sorted(early.items())}, named={l: [hm(DEP[l]), sorted(v)] for l, v in sorted(used.items())}),
          open(os.path.join(ROOT, 'data', 'derived', 'settle.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'{short} counts short in the kraj, {other} of them of other pages alone; {short - other} of this page: {ne} by trips that left before 12:00, {nw} by single trips with a reason, {nt} by calls counted twice in a town (a row can have two causes); {len(op)} OPEN')
P = lambda v: ' '.join(f'{hm(x[0])} {x[1]}' for x in v)
for z, d, h, x, y, k, a, b, w in op: print(f'OPEN {z} {d} {h} {x}->{y} [{k}]: real {P(a)} | typed {P(b)} | reasons {" ".join(w) or "-"}')
for l, v in sorted(early.items(), key=lambda x: DEP[x[0]]): print('early', hm(DEP[l]), l, ', '.join(f'{z} {"no bus typed near" if m > 60 else str(m) + " min"}' for z, m in sorted(v.items())))
print('one short at the stop:', '; '.join(one) or 'none')
print('reasons not needed:', [l for l in WHY if l not in used] or 'none')

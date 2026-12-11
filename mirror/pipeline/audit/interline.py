"""Buses that change line, all over Czechia:  python3 -I audit/interline.py [YYYY-MM-DD]  -> cr-plan/data/derived/interline.json + a list.

Two kinds of evidence in the national timetable (CIS JR JDF), for the trips that run on the day:
 M   Navaznosti.txt "M": trip X of line A is run on, by the same bus, as trip Y of line B ("bez prestupu").
 T   at one stop, trips of A that end there are followed by trips of B that start there at a constant wait (0-20 min), one to one, at least
     4 times between 12:30 and 18:30, where A's own next departure does not take them up.
A pair counts as both ways when A -> B and B -> A both occur at least 3 times. Candidates, not decisions: a designer reads each one."""
import collections, csv, datetime as dt, io, json, os, re, sys, zipfile
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CR = os.path.join(PIPE, 'cr-plan')
DAY = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.date(2026, 12, 15)
def rows(b): return list(csv.reader(io.StringIO(b.decode('cp1250', 'replace').replace(';\r\n', '\n').replace(';\n', '\n'))))
def d(s):
    try: return dt.date(int(s[4:8]), int(s[2:4]), int(s[:2]))
    except Exception: return None
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
plan = json.load(open(os.path.join(CR, 'data', 'derived', 'plan.json'), encoding='utf-8'))['S']
sheet = {lic: i for i, s in plan.items() for l in s['lines'] for lic in l[0]}; nm = {lic: l[1] for s in plan.values() for l in s['lines'] for lic in l[0]}
inv = {o['lic']: o for o in json.load(open(os.path.join(CR, 'data', 'derived', 'inventory.json'), encoding='utf-8'))}
best = {}
Z = {f: zipfile.ZipFile(os.path.join(CR, 'data', 'raw', 'jdf', '2026-12-11', f)) for f in ('JDF_bus.zip', 'JDF_mestske.zip')}
for f, z in Z.items():
    for n in z.namelist():
        i = zipfile.ZipFile(io.BytesIO(z.read(n))); F = {x.lower(): x for x in i.namelist()}
        for L in rows(i.read(F['linky.txt'])):
            ds = [x for x in (d(c) for c in L[5:] if len(c) == 8 and c.isdigit()) if x and 2000 < x.year < 2100]
            if len(ds) < 2: continue
            vf, vt = ds[-2:]; day = dt.date.fromisoformat(inv.get(L[0], {}).get('day', str(DAY)))
            if vf <= day <= vt and ((vf, -(vt - vf).days) > best.get(L[0], ((dt.date.min, 0),))[0]): best[L[0]] = ((vf, -(vt - vf).days), f, n, day)
trips = {}; M = collections.Counter(); ex = {}
for lic, (_, f, n, day) in best.items():
    i = zipfile.ZipFile(io.BytesIO(Z[f].read(n))); F = {x.lower(): x for x in i.namelist()}; g = lambda k: rows(i.read(F[k])) if k in F else []
    pk = {r[0]: r[1] for r in g('pevnykod.txt') if len(r) > 1}; st = {r[0]: ','.join(x for x in r[1:4] if x) for r in g('zastavky.txt') if len(r) > 3}
    ck = collections.defaultdict(list)
    for r in g('caskody.txt'):
        if len(r) > 6 and r[0] == lic: ck[r[1]].append((r[4], d(r[5]), d(r[6]) or d(r[5])))
    def runs(sp):
        days = [pk.get(x, '') for x in sp[2:12] if x]; days = [x for x in days if x in ('X', '+') or x in '1234567' and x]
        ok = not days or 'X' in days or str(day.isoweekday()) in days; T = ck.get(sp[1], []); inr = lambda t: t[1] and t[2] and t[1] <= day <= t[2]
        if any(t[0] == '3' for t in T): return any(inr(t) for t in T if t[0] == '3')
        if any(inr(t) for t in T if t[0] == '2'): return True
        if any(t[0] == '1' for t in T) and not any(inr(t) for t in T if t[0] == '1'): return False
        return ok and not any(inr(t) for t in T if t[0] == '4')
    go = {sp[1] for sp in g('spoje.txt') if len(sp) > 2 and sp[0] == lic and runs(sp)}
    call = collections.defaultdict(list)
    for r in g('zasspoje.txt'):
        if len(r) < 9 or r[0] != lic or r[1] not in go: continue
        t = [x for x in r[5:14] if len(x) == 4 and x.isdigit()]
        if t and int(r[2]): call[r[1]].append((int(t[-1][:2]) * 60 + int(t[-1][2:]), int(r[2]), st.get(r[3], '?'), int(t[0][:2]) * 60 + int(t[0][2:])))
    for sp, v in call.items():
        v.sort(key=lambda x: x[1] if int(sp) % 2 else -x[1])
        if len(v) > 1: trips[(lic, sp)] = (v[0][2], v[0][0], v[-1][2], v[-1][3])
    for r in g('navaznosti.txt'):
        if len(r) > 2 and r[0] == 'M' and r[1] == lic and r[2] in go:
            t = ' '.join(r); m = re.search(r'linky (\d{6})', t)
            if m and m.group(1) != lic: M[(lic, m.group(1))] += 1; ex.setdefault((lic, m.group(1)), t[-110:])
# kind T
A = collections.defaultdict(list); D = collections.defaultdict(list)
for (lic, sp), (a, ta, b, tb) in trips.items(): D[a].append((ta, lic)); A[b].append((tb, lic))
T = collections.Counter(); te = {}
for s in set(A) & set(D):
    a = sorted(x for x in A[s] if 750 <= x[0] <= 1110); dp = sorted(x for x in D[s] if 750 <= x[0] <= 1130)
    for la in {l for _, l in a}:
        for lb in {l for _, l in dp}:
            if la == lb or len(dp) > 260: continue
            xs = [t for t, l in a if l == la]; ys = [t for t, l in dp if l == lb]; own = [t for t, l in dp if l == la]
            if len(xs) < 4 or len(ys) < 4: continue
            w = collections.Counter(y - x for x in xs for y in ys if 0 <= y - x <= 20)
            if not w: continue
            k, c = w.most_common(1)[0]
            # A's own departures that could take the same arrivals sooner
            sooner = sum(1 for x in xs if any(0 <= o - x <= k for o in own))
            if c >= 4 and c >= .7 * min(len(xs), len(ys)) and sooner <= .3 * len(xs): T[(la, lb, s)] = c; te[(la, lb, s)] = f'{c} of {len(xs)} arrivals, {k} min'
key = lambda a, b: tuple(sorted((a, b)))
res = {}
for (a, b), c in M.items(): res.setdefault(key(a, b), dict(M={}, T=[]))['M'][f'{a}>{b}'] = c
for (a, b, s), c in T.items(): res.setdefault(key(a, b), dict(M={}, T=[]))['T'].append((a, b, s, te[(a, b, s)]))
out = []
for (a, b), v in res.items():
    if a not in sheet or b not in sheet: continue
    ab = max([v['M'].get(f'{a}>{b}', 0)] + [T[(x, y, s)] for x, y, s, _ in v['T'] if x == a]); ba = max([v['M'].get(f'{b}>{a}', 0)] + [T[(x, y, s)] for x, y, s, _ in v['T'] if x == b])
    out.append(dict(a=a, b=b, na=nm[a], nb=nm[b], sheet=[sheet[a], sheet[b]], ab=ab, ba=ba, both=ab >= 3 and ba >= 3, M=v['M'], T=v['T'], ex=ex.get((a, b)) or ex.get((b, a))))
out.sort(key=lambda x: (not x['both'], x['sheet'][0], -(x['ab'] + x['ba'])))
json.dump(out, open(os.path.join(CR, 'data', 'derived', 'interline.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
b = [x for x in out if x['both']]
print(len(trips), 'trips;', len(out), 'pairs with some evidence;', len(b), 'both ways;', sum(1 for x in b if x['M']), 'of them named in Navaznosti; on one sheet', sum(1 for x in b if x['sheet'][0] == x['sheet'][1]))
c = collections.Counter(x['sheet'][0] for x in b); print(c.most_common(60))
for x in b[:400]: print(x['sheet'][0] + ('' if x['sheet'][0] == x['sheet'][1] else '/' + x['sheet'][1]), x['a'], x['na'][:34], '<>', x['b'], x['nb'][:34], x['ab'], x['ba'], 'M' if x['M'] else '', [(t[2], t[3]) for t in x['T']][:2])

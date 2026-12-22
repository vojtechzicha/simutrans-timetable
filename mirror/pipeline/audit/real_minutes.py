"""Typed rows that stand on no real departure of their line:  python3 -X utf8 audit/real_minutes.py [--all] <sheet folder> [...]   (from pipeline/, 23 Dec 2026)
INFORMATION for a new design only: no fault list, no gate, no reason to change a designed, reviewed or built line (owner, 23 Dec 2026; kb/rules/bus-sheets.md "Bunching that is real stays"). Per typed row (every, offset, first and last stop) the departures 12:00-20:00 against the real trips of the row's line numbers that run from its first stop
towards its last one (or, if none does, that leave the first stop and pass the row's second or third stop): how many typed minutes are a real departure, how many lie within 3 minutes. Prints rows with none on the minute;
OFF = none within 3 minutes either. --all prints every row. Untimed and empty rows are skipped. A row may be right without an exact hit (few or uneven trips): read it by hand; the last column gives the real minutes."""
import importlib, json, os, re, sys
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ALL = '--all' in sys.argv; SH = [a for a in sys.argv[1:] if a[0] != '-']; sys.argv = sys.argv[:1]
os.environ['ODIS_BASE'] = os.path.join(PIPE, SH[0]); sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60); tot = none = off = 0
for s in SH:
    os.environ['ODIS_BASE'] = os.path.join(PIPE, s); importlib.reload(lib); D = os.path.join(PIPE, s, 'data', 'derived')
    T = json.load(open(os.path.join(D, 'trips.json'), encoding='utf-8')); S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); N = {}
    def trips(L):
        if L not in N: N[L] = [([lib.AL(lib.nm(z)) for z in t['stops']], t['times']) for t in T.get(L, [])]
        return N[L]
    for L, x in S.items():
        if L[0] == '_' or not isinstance(x, dict): continue
        for y in x.get('sim', []):
            for g in y['legs']:
                st = [q if isinstance(q, str) else q[0] for q in g.get('stops') or []]; q = g.get('real') or []
                if len(st) < 2 or not q or g.get('untimed') or re.match(r'\s*empty\b', g.get('note') or '', re.I): continue
                P = y['every']; typed = sorted({m for r in q for m in range(r % P, 1440, P) if 720 <= m < 1200})
                def real(ends):
                    o = set()
                    for l in g['lines']:
                        for n, tm in trips(l):
                            if st[0] in n[:-1]:
                                i = n.index(st[0])
                                if any(e in n[i + 1:] for e in ends) and 690 <= tm[i] < 1230: o.add(tm[i])
                    return sorted(o)
                R = real([st[-1]]) or real(st[1:4]); tot += 1
                ex = sum(m in R for m in typed); w3 = sum(any(abs(m - r) <= 3 for r in R) for m in typed)
                if ex and not ALL: continue
                none += not ex; bad = R and not w3; off += bool(bad)
                print(f"{'OFF ' if bad else '    '}{s.split('/')[-1]} {y['name']} every {P}: {st[0]} → {st[-1]} | typed {' '.join(map(hm, typed))} | exact {ex}, within 3 min {w3} | real {' '.join(map(hm, R)) or 'no real trip found'}")
print(f'{tot} timed rows, {none} on no real minute, {off} of them more than 3 minutes off')

"""Doubled slots:  python3 -X utf8 audit/double_check.py <sheet> [<sheet> ...]
Two Simutrans lines typed to leave a stop within 2 minutes and share at least the next 3 stops, where really only one bus (or none) goes then; counted 12:00-20:00.
A doubled slot hides a missing one from thin_both.py and village_check.py, which count trips (Znojemsko 825, 22 Dec 2026: 13:21 twice, the real 16:21 not at all).
Different lines that share a road often leave together, harmlessly. So a pair is printed only where the stretch is thin once buses leaving within 2 minutes count as one
(fewer than the real ones, also counted that way), with the doubled minutes and the real departures with no slot within 15 minutes."""
import json, os, sys, re, collections, importlib
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SH = sys.argv[1:]; sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = os.path.join(PIPE, SH[0])
import lib
base = lambda s: re.sub(r' \d\.\d$', '', s); IN = lambda m: 720 <= m < 1200; hm = lambda m: f'{m // 60}:{m % 60:02d}'; tot = 0
def one(a):
    o = []
    for m in sorted(a):
        if not o or m - o[-1] > 2: o.append(m)
    return o
for sid in SH:
    os.environ['ODIS_BASE'] = os.path.join(PIPE, sid); importlib.reload(lib); D = os.path.join(PIPE, sid, 'data', 'derived')
    S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); T = json.load(open(os.path.join(D, 'trips.json'), encoding='utf-8'))
    real = [([base(lib.AL(lib.nm(z))) for z in t['stops']], t['times']) for tr in T.values() for t in tr]
    runs = []
    for L, x in S.items():
        if L[0] == '_': continue
        for y in x['sim']:
            prev = None
            for g in y['legs']:
                st = [base(z) for z in g.get('stops') or []]; q = g.get('real') or []; rt = g.get('rt') or 0
                if g.get('untimed') or not q:
                    if prev is None: continue
                    q = [(m + prev[1]) % y['every'] for m in prev[0]]
                prev = (q, rt); runs.append((y['name'], y['every'], st, {z: round(rt * i / max(1, len(st) - 1)) for i, z in reversed(list(enumerate(st)))}, q))
    dep = lambda r, a: sorted(m for q in r[4] for m in range((q + r[3][a]) % r[1], 1440, r[1]) if IN(m))
    seen = set()
    for i, r in enumerate(runs):
        for s in runs[i + 1:]:
            if r[0] == s[0]: continue
            for k, a in enumerate(r[2][:-3]):
                if a not in s[2]: continue
                j = s[2].index(a); nx = s[2][j + 1:]; sh = [z for z in r[2][k + 1:] if z in nx]
                if len(sh) < 3: continue
                b = sh[2]; rl = sorted(tm[st.index(a)] for st, tm in real if a in st and b in st[st.index(a) + 1:] and IN(tm[st.index(a)]))
                both = [(m, n) for m in dep(r, a) for n in dep(s, a) if abs(m - n) <= 2 and sum(1 for q in rl if abs(q - m) <= 5) < 2]
                if both and (r[0], s[0], sh[-1]) not in seen:
                    seen.add((r[0], s[0], sh[-1])); al = sorted({m for z in runs if a in z[2] and b in z[2][z[2].index(a) + 1:] for m in dep(z, a)})
                    miss = [q for q in rl if not any(abs(q - m) <= 15 for m in al)]
                    if len(one(al)) >= len(one(rl)): break
                    tot += 1
                    print(f'{sid[:9]:9} {r[0]} (e{r[1]}) + {s[0]} (e{s[1]}) from {a} to {sh[-1]}: {len(both)} doubled {" ".join(hm(m) for m, _ in both)}' + f' | real {len(one(rl))}, typed {len(one(al))}' + (f' | real with no slot: {" ".join(map(hm, miss))}' if miss else ''))
                break
print(tot, 'pairs')

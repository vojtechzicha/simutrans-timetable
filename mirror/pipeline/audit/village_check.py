"""Villages with fewer typed buses than real ones:  python3 -X utf8 audit/village_check.py <sheet> [<sheet> ...]
Per village (the stop name up to its first comma) over all the named sheets together: trips that call there 12:00-20:00, real and typed, each trip once.
Line checks (thin_both.py) miss a village whose only line has a 'reason' for being thin (Bantice, 810, 22 Dec 2026). Prints the villages with at least 2 trips and
a quarter fewer than really, the lines that serve them, and the longest typed gap against the longest real one. Name the sheets of a whole kraj: a village can be on two."""
import json, os, sys, re, collections
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SH = sys.argv[1:]; sys.argv = sys.argv[:1]
os.environ['ODIS_BASE'] = os.path.join(PIPE, SH[0]); sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib, importlib
base = lambda s: re.sub(r' \d\.\d$', '', s); vil = lambda s: re.sub(r'\s*(\[\w+\])?\s*(,.*)?$', '', s, count=1); IN = lambda m: 720 <= m < 1200
real = collections.defaultdict(list); typed = collections.defaultdict(list); rl = collections.defaultdict(collections.Counter); tl = collections.defaultdict(collections.Counter); own = collections.defaultdict(set); seen = set()
for sid in SH:
    os.environ['ODIS_BASE'] = os.path.join(PIPE, sid); importlib.reload(lib)       # each sheet's own stop names
    D = os.path.join(PIPE, sid, 'data', 'derived'); S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); T = json.load(open(os.path.join(D, 'trips.json'), encoding='utf-8'))
    for L, tr in T.items():
        for t in tr:
            if (t['lic'], t['sp']) in seen: continue        # a trip read by two sheets
            seen.add((t['lic'], t['sp'])); f = {}
            for z, m in zip(t['stops'], t['times']): f.setdefault(vil(base(lib.AL(lib.nm(z)))), m)
            for v, m in f.items():
                if IN(m % 1440): real[v].append(m % 1440); rl[v][L] += 1
    for L, x in S.items():
        if L[0] == '_': continue
        for y in x['sim']:
            prev = None
            for g in y['legs']:
                st = [base(z) for z in g.get('stops') or []]; q = g.get('real') or []; rt = g.get('rt') or 0
                if g.get('untimed') or not q:
                    if prev is None: continue
                    q = [(m + prev[1]) % y['every'] for m in prev[0]]
                f = {}
                for i, z in enumerate(st): f.setdefault(vil(z), round(rt * i / max(1, len(st) - 1)))
                for v, o in f.items():
                    own[v].add(sid)
                    for m0 in q:
                        for m in range((m0 + o) % y['every'], 1440, y['every']):
                            if IN(m): typed[v].append(m); tl[v][y['name']] += 1
                prev = (q, rt)
def gap(a): a = sorted([720] + a + [1200]); return max(q - p for p, q in zip(a, a[1:]))
hhmm = lambda a: ' '.join(f'{m // 60}:{m % 60:02d}' for m in sorted(a))
bad = [(len(typed[v]) / len(r), v) for v, r in real.items() if own[v] and len(r) - len(typed[v]) >= 2 and len(typed[v]) < .75 * len(r)]
none = sorted(v for v in real if not own[v] and len(real[v]) >= 2)
for k, v in sorted(bad): print(f'{v}: real {len(real[v])}, typed {len(typed[v])}, gap {gap(real[v])} -> {gap(typed[v])} | real lines {dict(rl[v])} | typed {dict(tl[v])}')
print(f'{len(bad)} villages of {sum(1 for v in real if own[v])} thin; {len(none)} on no line: ' + ', '.join(f'{v} {len(real[v])}' for v in none))

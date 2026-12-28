"""What do the real minutes cost?  python3 -X utf8 audit/real_fit.py <sheet> [<sheet> ...] [--all]   (from pipeline/, 23 Dec 2026)
For NEW designs only: it shows which real minutes fit a round. Never a reason to change a designed line: its interval, approximations and exceptions stay (owner, 23 Dec 2026). For every Simutrans line with a row that stands on no real departure (as audit/real_minutes.py counts them; --all: every
two-row interval line) this gives, for a plain round of two rows: the present minutes, waits and buses, and the best minutes with the same buses and with one more. Best = most rows on a real minute, then most typed slots that are real, then the
least distance of the real trips. A turn is at least 2 minutes. Lines with other shapes (several rows, joined, circles, every 480) are only listed with their rows: by hand."""
import importlib, json, os, re, sys
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ALL = '--all' in sys.argv; SH = [a for a in sys.argv[1:] if a[0] != '-']; sys.argv = sys.argv[:1]
os.environ['ODIS_BASE'] = os.path.join(PIPE, SH[0]); sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); import lib
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60); f = lambda m, P: ':%02d' % m if P <= 60 else hm(m) + ('' if P == 1440 else '')
for s in SH:
    os.environ['ODIS_BASE'] = os.path.join(PIPE, s); importlib.reload(lib); D = os.path.join(PIPE, s, 'data', 'derived'); T = json.load(open(os.path.join(D, 'trips.json'), encoding='utf-8')); S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); N = {}; k = 0
    lab = json.load(open(os.path.join(PIPE, s, 'config.json'), encoding='utf-8')).get('line_labels', {}); print(f'\n######## {s}')
    def trips(L):
        if L not in N: N[L] = [([lib.AL(lib.nm(z)) for z in t['stops']], t['times']) for t in T.get(L, [])]
        return N[L]
    def real(g):
        st = [q if isinstance(q, str) else q[0] for q in g.get('stops') or []]
        for ends in ([st[-1]], st[1:4]):
            o = sorted({tm[n.index(st[0])] for l in g['lines'] for n, tm in trips(l) if st[0] in n[:-1] and any(e in n[n.index(st[0]) + 1:] for e in ends) and 690 <= tm[n.index(st[0])] < 1230})
            if o: return o
        return []
    for L, x in S.items():
        if L[0] == '_' or not isinstance(x, dict): continue
        for y in x['sim']:
            P = y['every']; rows = [g for g in y['legs'] if (g.get('stops') and len(g['stops']) > 1)]; ty = [g for g in rows if g.get('real') and not g.get('untimed') and not re.match(r'\s*empty\b', g.get('note') or '', re.I)]; R = {id(g): real(g) for g in ty}
            hit = lambda g, m0: sum(m in R[id(g)] for m in range(m0 % P, 1440, P) if 720 <= m < 1200); bad = [g for g in ty if not any(hit(g, m) for m in g['real'])]
            if not bad and not ALL: continue
            k += 1; print(f"\n{y['name']} every {P}, {y['need']} b, waits {list(y['waits'].values())}" + (' | BAD ' + str(len(bad)) + ' of ' + str(len(ty)) if bad else ''))
            for g in ty: print(f"   {'x' if g in bad else ' '} {g['fr']} → {g['to']}, {g['rt']} min: typed {' '.join(f(m % P, P) for m in g['real'])} | real {' '.join(hm(m) for m in R[id(g)])}")
            if len(ty) == 2 and len(y['legs']) == 2 and all(len(g['real']) == 1 for g in ty) and P < 480:
                a, b = ty; dist = lambda g, m: sum(min((r - m) % P, (m - r) % P) for r in R[id(g)] if 720 <= r < 1200); C = []
                for m in range(P):
                    for n in range(P):
                        w1 = (n - m - a['rt']) % P; w2 = (m - n - b['rt']) % P
                        if w1 < 2 or w2 < 2: continue
                        ha, hb = hit(a, m), hit(b, n); C.append(((a['rt'] + b['rt'] + w1 + w2) // P, -((ha > 0) + (hb > 0)), -(ha + hb), dist(a, m) + dist(b, n), m, n, w1, w2, ha, hb))
                m, n = a['real'][0] % P, b['real'][0] % P; print(f"     now: distance {dist(a, m) + dist(b, n)}, real slots {hit(a, m)} + {hit(b, n)}")
                for nb in sorted({y['need'], y['need'] + 1}):
                    c = sorted(q for q in C if q[0] == nb)[:2]
                    for q in c: print(f"     {nb} buses: {f(q[4], P)} / {f(q[5], P)}, waits {q[6]} and {q[7]}, real slots {q[8]} + {q[9]}, distance {q[3]}")
            elif bad: print('     other shape: by hand')
    print(k, 'lines')

"""Do the typed minutes of the Brno and Pardubice city sheets stand on the feed?   python3 -X utf8 audit/city_real.py [--all] [--from 14:00 --to 18:00]   (from pipeline/, 23 Dec 2026)
Per row of every Simutrans line (brno, brno-trolleybus, brno-bus, pardubice; state 2026-12-15): the typed slots inside the window against the real departures of the row's own real line from that stop towards that end. Printed: slots, how many are real to
the minute, how many within 1, the mean distance of the real departures; the best other offset at the same interval. Listed: rows with no exact slot, rows under half exact, and rows where another offset has clearly more. --all prints every row."""
import json, sys, glob, os
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ALL = '--all' in sys.argv; W = (870, 1080)
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60); n = lst = 0
for s in ('brno', 'brno-trolleybus', 'brno-bus', 'pardubice'):
    p = f'{PIPE}/{s}/data/derived/2026-12-15/' + ('schedule.json' if s == 'pardubice' else 'timetable.json')
    if not os.path.exists(p): print(s, 'no file', p); continue
    d = json.load(open(p, encoding='utf-8')); F = d.get('fits', {})
    for y in d['schedule']:
        for r in y['rows']:
            P = r.get('every'); q = r.get('real') or []; dep = r.get('deps') or (F.get(f"{r.get('line', y['id'])}|{r['stop']}|{r['to']}") or {}).get('deps')
            if not P or not q: continue
            if not dep: print(f"{s} {y['name']}: {r['stop']} → {r['to']}: no real list"); continue
            n += 1; R = [t for t in dep if W[0] <= t < W[1]] or dep
            def fit(o):
                sl = [m for m in range(min(R) // P * P - P, W[1] + P) if any((m - x - o) % P == 0 for x in q)]; ins = [m for m in sl if min(R) <= m <= max(R)]
                return len(ins), sum(m in R for m in ins), sum(min((abs(m - t) for t in R), default=99) <= 1 for m in ins), sum(min(abs(m - t) for m in sl) for t in R) / len(R)
            now = fit(0); B = max(((fit(o)[1], -fit(o)[3], o) for o in range(P)), default=None); b = fit(B[2])
            if ALL or now[1] == 0 or now[1] * 2 < now[0] or b[1] >= now[1] + 2:
                lst += 1; print(f"{s} | {y['name'][:44]} | {r['stop'][:26]} → {r['to'][:26]} | every {P} at {' '.join(hm(x % P) if P > 60 else ':%02d' % (x % P) for x in q)} | {now[0]} slots, {now[1]} real, {now[2]} within 1, mean {now[3]:.1f} of {len(R)} | {'exact' if r.get('exact') else 'approx'} {r.get('span') or ''} | other +{B[2]}: {b[1]} real, mean {b[3]:.1f} | real {' '.join(hm(t) for t in R[:14])}")
print(n, 'rows,', lst, 'listed')

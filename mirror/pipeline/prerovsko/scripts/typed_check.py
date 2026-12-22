"""Typed departures against the real trips, from data/derived/schedule.json:  python3 -X utf8 scripts/typed_check.py   (writes audit-typed.txt)
1. rows on the real minutes (every 480): each typed minute must have a real trip within 3 minutes; the ones that have none are listed (each is named on the card or under To check);
2. a real trip typed by two Simutrans lines on such rows;
3. rows on an interval: departures 12:00-20:00, typed and real (read where the row reads its trips), and how many real ones are within 3, 10 and 20 minutes of a slot."""
import collections, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, 'data', 'derived', 'schedule.json'), encoding='utf-8')); hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
claims = collections.defaultdict(set); ghosts = []; iv = []; n480 = 0
for L, x in S.items():
    if L.startswith('_'): continue
    for s in x['sim']:
        P = s['every']
        for g in s['legs']:
            if g['untimed']: continue
            tr = g.get('trips', [])
            if P == 480:
                for r in g['real']:
                    n480 += 1; near = sorted((abs(t['d'] - d), t['lic'], t['sp'], d) for t in tr for d in (r, r + 480, r + 960) if abs(t['d'] - d) <= 3 and 600 <= d < 1200)
                    if near: claims[near[0][1], near[0][2]].add(f"{L} {s['name']}")
                    else: ghosts.append(f"{L} {s['name']}: {g['fr']} -> {g['to']} {' / '.join(hm(d) for d in (r, r + 480, r + 960) if 600 <= d < 1320)}")
            else:
                day = [t['d'] for t in tr if 720 <= t['d'] < 1200]; dist = [min((d - r) % P if (d - r) % P < P / 2 else P - (d - r) % P for r in g['real']) for d in day]
                iv.append(f"{L} {s['name']} every {P}: {g['fr'].split(', ')[-1]} -> {g['to'].split(', ')[-1]}: typed {sum(1 for r in g['real'] for d in range(r, 1440, P) if 720 <= d < 1200)}, real {len(day)}, within 3 / 10 / 20 min {sum(v <= 3 for v in dist)} / {sum(v <= 10 for v in dist)} / {sum(v <= 20 for v in dist)}")
dup = {k: sorted(v) for k, v in claims.items() if len(v) > 1}
out = [f'typed minutes on the every-480 rows: {n480}, with no real trip within 3 min: {len(ghosts)}'] + ['  ' + g for g in ghosts]
out += [f'real trips typed by two Simutrans lines on such rows: {len(dup)}'] + [f'  {k[0]}/{k[1]}: {", ".join(v)}' for k, v in sorted(dup.items())]
out += [f'rows on an interval: {len(iv)}'] + ['  ' + v for v in iv]
open(os.path.join(ROOT, 'audit-typed.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(out[0]); print(f'real trips typed by two Simutrans lines: {len(dup)}; interval rows: {len(iv)}')

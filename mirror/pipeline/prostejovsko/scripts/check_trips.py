"""Two checks the four shared audits do not make (the reviewers' first findings on the Pardubický kraj sheets), on derived/schedule.json:
1. one real trip, one typed slot: every real trip (licence, number) stands for at most one typed slot of the whole sheet (a slot it is within
   3 minutes of, read where its leg reads it), whatever Simutrans line or line number the leg belongs to;
2. no ghost slots: every typed slot of a leg (one period, the window's day: for every 480 each typed minute, for shorter intervals the slots
   in the leg's model window) has a real trip within 3 minutes, else it is listed (the card must call it approximate);
3. roads: for each typed slot, the stops of the real trip it stands for, fr..to, against the leg's stop list: stops the trip has that the
   leg lacks, and stops the leg has that the trip skips (the card names such trips).
Writes audit-trips.txt.  python3 -X utf8 scripts/check_trips.py"""
import collections, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'derived')
S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); T = json.load(open(os.path.join(D, 'trips.json'), encoding='utf-8'))
import sys; sys.path.insert(0, os.path.join(os.path.dirname(ROOT), 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = ROOT; sys.argv = sys.argv[:1]
import lib
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
TR = {(t['lic'], t['sp']): t for tr in T.values() for t in tr}
claims = collections.defaultdict(list); ghosts = []; roads = []; empty_aft = []
for L, x in S.items():
    if L[0] == '_': continue
    for s in x['sim']:
        P = s['every']
        for g in s['legs']:
            if g['untimed']: continue
            W = g['window']['slots'] if P < 240 else sorted({(r + 0) for r in g['real']} | set(g['window']['slots']))
            if P >= 240:   # every typed minute once, on the day of the window
                inst = lambda r: [r + k * P for k in range(0, 1440 // P + 1) if 300 <= r + k * P < 1380]
                W = sorted({next((t for t in inst(r) if s['window'][0] <= t < s['window'][1]), min(inst(r), key=lambda t: abs(t - s['window'][0]))) for r in g['real']})
            # every slot instance 13:00-19:00 (the game repeats the row all day): those with no real trip of the leg within 3 min
            aft = [t for t in range(780, 1140) if t % P in g['real']]
            no = [t for t in aft if not any(abs(x['d'] - t) <= 3 for x in g['trips'])]
            if no: empty_aft.append(f"{L} | {s['name']} | {g['fr'].split(', ')[-1]} -> {g['to'].split(', ')[-1]} | every {P} | no real bus at " + ' '.join(hm(t) for t in no) + f" (of {len(aft)} slots 13-19)")
            for slot in W:
                near = [t for t in g['trips'] if abs(t['d'] - slot) <= 3]
                if not near: ghosts.append(f"{L} | {s['name']} | {g['fr']} -> {g['to']} | slot {hm(slot)}: no real trip within 3 min"); continue
                t = min(near, key=lambda t: abs(t['d'] - slot)); claims[(t['lic'], t['sp'])].append(f"{s['name']} {g['fr']} {hm(slot)}")
                tr = TR[(t['lic'], t['sp'])]; st = [lib.AL(lib.nm(z)) for z in tr['stops']]
                k = g['knot_stop'] or g['fr']
                if k in st:
                    i = st.index(k); j = next((n for n in range(len(st) - 1, i, -1) if st[n] == g['to']), len(st) - 1)
                    seg = st[i:j + 1] if g['knot_stop'] is None else st[i:j + 1]
                    extra = [z for z in seg if z not in g['stops']]; miss = [z for z in g['stops'] if z not in seg and z not in (g['fr'], g['to'])]
                    if g['knot_stop'] is None and (extra or miss):
                        roads.append(f"{L} | {s['name']} | {g['fr'].split(', ')[-1]} -> {g['to'].split(', ')[-1]} {hm(slot)} = real {t['line']}/{t['sp']} {hm(t['d'])}: trip also stops at {extra or '-'}; skips {miss or '-'}")
dup = {k: v for k, v in claims.items() if len(v) > 1}
o = [f'# Trip check, {len(claims)} real trips stand for typed slots', '', f'## Real trips typed twice: {len(dup)}'] + [f'- {k[0]}/{k[1]}: ' + '; '.join(v) for k, v in dup.items()]
o += ['', f'## Typed slots without a real trip within 3 min: {len(ghosts)}'] + ['- ' + g for g in ghosts]
o += ['', f'## Slot repeats 13:00-19:00 with no real trip of the leg within 3 min (the card says so): {len(empty_aft)} legs'] + ['- ' + e for e in empty_aft]
o += ['', f'## Typed slots whose real trip runs another road than the stop list: {len(roads)}'] + ['- ' + r for r in roads]
open(os.path.join(ROOT, 'audit-trips.txt'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print(f'trips: {len(claims)} typed, {len(dup)} typed twice, {len(ghosts)} ghost slots, {len(roads)} slots on another road, {len(empty_aft)} legs with empty repeats 13-19')

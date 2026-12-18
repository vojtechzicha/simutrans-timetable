"""Claims check of the Mladá Boleslav city sheet (the form of the Jihlava one) -> audit-claims.txt (run by scripts/run.py --audits).
1. Every real trip is typed at most once: a trip (licence, trip number) within 3 minutes of a slot of two timed legs, of the same or of two
   Simutrans lines, is listed. 05_schedule shares trips only among legs read between the same points, so a full-line leg and a short or
   variant leg could otherwise both stand for one trip.
2. Every typed slot is a real trip: each timed leg's slots 13:00-19:00 without a real trip within 3 minutes, split into those inside the
   Simutrans line's own window (they would be ghosts) and those outside it (the pattern repeating beyond the hours it stands for).
3. Fewer than 256 schedule entries per Simutrans line: the entries of each line (every stop of every leg, a leg's first stop being the
   previous leg's last) against the limit."""
import collections, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, 'data', 'derived')
S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8'))
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
claim = collections.defaultdict(list); ghosts_in, ghosts_out, entries = [], [], []
for L, x in S.items():
    if L[0] == '_': continue
    for s in x['sim']:
        W = s['window']; P = s['every']
        entries.append((s['name'], sum(len(g['stops']) - 1 for g in s['legs'])))
        for g in s['legs']:
            if g['untimed']: continue
            for t in g['trips']:
                if t['dev'] <= 3: claim[(t['lic'], t['sp'])].append(f"{s['name']} {g['fr'].split(', ')[-1]} {hm(t['d'])}")
            ds = [t['d'] for t in g['trips']]
            for slot in (t for t in range(780, 1140) if t % P in g['real']):
                if any(abs(slot - d) <= 3 for d in ds): continue
                (ghosts_in if W[0] <= slot < W[1] else ghosts_out).append(f"{s['name']} from {g['fr'].split(', ')[-1]} {hm(slot)}")
dup = {k: v for k, v in claim.items() if len(v) > 1}
o = ['# Claims check, Mladá Boleslav', '', f'1. Trips within 3 min of slots of two legs: {len(dup)}']
o += [f'   {k[0]}/{k[1]}: ' + ' | '.join(v) for k, v in sorted(dup.items())]
o += ['', f'2. Typed slots 13:00-19:00 with no real trip within 3 min, inside the line\'s own window: {len(ghosts_in)}'] + [f'   {g}' for g in ghosts_in]
o += [f'   outside the window (the pattern repeating beyond the hours it stands for): {len(ghosts_out)}'] + [f'   {g}' for g in ghosts_out]
o += ['', f'3. Schedule entries per Simutrans line (limit 255): largest {max(entries, key=lambda e: e[1])}'] + [f'   {n}: {k}' for n, k in entries if k > 120]
open(os.path.join(ROOT, 'audit-claims.txt'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('claims: double', len(dup), '; slots without a trip in the window', len(ghosts_in), ', outside', len(ghosts_out), '; most entries', max(e[1] for e in entries))

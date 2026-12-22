"""Before / after check of a simplified regional sheet:  python3 -X utf8 audit/simplify_check.py <sheet> [--before <folder with schedule.json>] [--md <out.md>]
Compares <sheet>/data/derived/schedule.json with the snapshot (default _snapshots/jmk-2026-12-22/<sheet>).
1. LIMIT   every-480 Simutrans lines with more than 4 rows (6 where the line changes number; say which are through joins).
2. SWITCH  legs of one Simutrans line under different line numbers (each must be a through join: block_id, passengers stay on).
3. TRIPS   per public line, the real trips leaving their first stop 12:00-20:00: how many have a slot (a typed slot within 3 / 10 min at a stop the
           trip passes, in the same direction), before and after, and how many of those reach their real last stop. LOST = had a slot before, none within 10 min now.
4. RATE    typed departures 12:00-20:00 against real ones, per public line (both directions together): THIN = fewer typed than real.
5. STOPS   stops the old lines served and the new ones do not.
6. BUSES   need before / after, per Simutrans line that changed; the lines that did not change (their buses stay)."""
import json, os, sys, collections
PIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sid = sys.argv[1]
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
OLD = arg('--before', os.path.join(PIPE, '_snapshots', 'jmk-2026-12-22', sid)); MD = arg('--md', None); ROOT = os.path.join(PIPE, sid)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
ld = lambda p: {k: v for k, v in json.load(open(p, encoding='utf-8')).items() if k[0] != '_'}
A, B = ld(os.path.join(OLD, 'schedule.json')), ld(os.path.join(ROOT, 'data', 'derived', 'schedule.json')); T = lib.load('trips.json')
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
TR = {L: [dict(sp=t['sp'], lic=t['lic'], st=[lib.AL(lib.nm(x)) for x in t['stops']], tm=t['times']) for t in tr] for L, tr in T.items()}
sims = lambda S: {(L, s['name']): s for L, x in S.items() for s in x['sim']}
SA, SB = sims(A), sims(B)
def offs(L, a, b, c={}):   # minutes from stop a to stop b on line L (the shortest real run)
    k = (L, a, b)
    if k not in c: c[k] = min((t['tm'][len(t['st']) - 1 - t['st'][::-1].index(b)] - t['tm'][t['st'].index(a)] for t in TR.get(L, []) if a in t['st'] and b in t['st'] and t['st'].index(a) < len(t['st']) - 1 - t['st'][::-1].index(b)), default=None)
    return c[k]
def legs(S):
    o = collections.defaultdict(list)
    for x in S.values():
        for s in x['sim']:
            for g in s['legs']:
                if g.get('untimed') and not g.get('trips'): continue
                for L in g['lines']: o[L].append((s, g))
    return o
def best(L, t, G):         # the nearest typed slot of any leg for this real trip, and whether the leg reaches the trip's last stop
    r = (999, False)
    for s, g in G.get(L, []):
        st = g.get('stops') or []
        com = [x for x in t['st'] if x in st]
        if len(com) < 2: continue
        i0, i1 = st.index(com[0]), len(st) - 1 - st[::-1].index(com[-1])
        if i0 >= i1: continue
        a = com[0]; ta = t['tm'][t['st'].index(a)]; o = 0 if a == g['fr'] else offs(L, g['fr'], a)
        if o is None: o = round((g.get('rt') or 0) * i0 / max(1, len(st) - 1))
        for m in g.get('real') or []:
            P = s['every']; d = abs((ta - o - m + P // 2) % P - P // 2); full = t['st'][-1] in st
            if (d, not full) < (r[0], not r[1]): r = (d, full)
    return r
out = [f'# Simplify check, {sid}', '']; W = out.append
th = [(L, n, len(s['legs']), len({q for g in s['legs'] for q in g['lines']})) for (L, n), s in SB.items() if s['every'] == 480]
bad = [x for x in th if x[2] > (6 if x[3] > 1 else 4)]
W(f'1. LIMIT: {len(bad)} every-480 Simutrans lines over the limit (before: ' + str(sum(len(s['legs']) > (6 if len({q for g in s['legs'] for q in g['lines']}) > 1 else 4) for s in SA.values() if s['every'] == 480)) + ')')
out += [f'   {L} {n}: {r} rows, {k} line number(s)' for L, n, r, k in bad]
sw = [(L, n, sorted({q for g in s['legs'] for q in g['lines']})) for (L, n), s in SB.items() if len({q for g in s['legs'] for q in g['lines']}) > 1]
W(f'2. SWITCH: {len(sw)} Simutrans lines change number; each must be a through join'); out += [f'   {L} {n}: {" / ".join(q)}' for L, n, q in sw]
GA, GB = legs(A), legs(B); lost = []; rows = []
for L in sorted(set(GA) | set(GB)):
    day = [t for t in TR.get(L, []) if 720 <= t['tm'][0] < 1200]
    a = [best(L, t, GA) for t in day]; b = [best(L, t, GB) for t in day]
    typed = lambda G: sum(1 for s, g in G.get(L, []) if not g.get('untimed') for m in g.get('real') or [] for t in range(m, 1440, s['every']) if 720 <= t < 1200)
    ta, tb = typed(GA), typed(GB)
    rows.append((L, len(day), sum(x[0] <= 3 for x in a), sum(x[0] <= 3 for x in b), sum(x[0] <= 10 for x in b), sum(x[0] <= 10 and x[1] for x in a), sum(x[0] <= 10 and x[1] for x in b), ta, tb))
    for t, x, y in zip(day, a, b):
        if x[0] <= 10 and (y[0] > 10 or (x[1] and not y[1])): lost.append(f"   {L}/{t['sp']} {t['st'][0]} {hm(t['tm'][0])} → {t['st'][-1]} {hm(t['tm'][-1])}: " + (f'nearest slot {y[0]} min off' if y[0] > 10 and y[0] < 999 else 'no slot' if y[0] == 999 else 'its slot stops short of the last stop'))
ch = [r for r in rows if (GA.get(r[0]) or []) and [(s['name'], s['every'], [(g['fr'], g['to'], g.get('real')) for g in s['legs']]) for s, _ in GA[r[0]]] != [(s['name'], s['every'], [(g['fr'], g['to'], g.get('real')) for g in s['legs']]) for s, _ in GB.get(r[0], [])]]
W(''); W(f'3-4. TRIPS and RATE of the public lines that changed ({len(ch)}): real trips 12:00-20:00 | slot within 3 min before → now | within 10 min now | reaching the real end before → now | typed departures before → now')
for L, n, a3, b3, b10, ea, eb, ta, tb in ch: W(f'   {L:8} real {n:3} | {a3:3} → {b3:3} | {b10:3} | {ea:3} → {eb:3} | {ta:3} → {tb:3}' + ('   THIN' if tb < n and tb < ta else ''))
W(''); W(f'LOST trips (had a slot, now none within 10 min or cut short): {len(lost)}'); out += lost
sa = {x for G in GA.values() for _, g in G for x in g.get('stops') or []}; sb = {x for G in GB.values() for _, g in G for x in g.get('stops') or []}
W(''); W(f'5. STOPS no longer served by any line: {len(sa - sb)}'); out += ['   ' + x for x in sorted(sa - sb)]
key = lambda s: (s['every'], s['need'], [(g['fr'], g['to'], g.get('real'), g.get('stops'), g.get('untimed')) for g in s['legs']])
same = [k for k in SB if k in SA and key(SA[k]) == key(SB[k])]
W(''); W(f'6. BUSES {sum(s["need"] for s in SA.values())} → {sum(s["need"] for s in SB.values())}; Simutrans lines {len(SA)} → {len(SB)}, unchanged {len(same)}')
W('   gone: ' + ', '.join(f'{n} ({SA[L, n]["need"]})' for L, n in SA if (L, n) not in SB)); W('   new: ' + ', '.join(f'{n} ({SB[L, n]["need"]})' for L, n in SB if (L, n) not in SA))
W('   changed: ' + ', '.join(f'{n} ({SA[L, n]["need"]} → {SB[L, n]["need"]})' for L, n in SB if (L, n) in SA and (L, n) not in same))
txt = '\n'.join(out) + '\n'
if MD: open(MD, 'w', encoding='utf-8').write(txt)
print(txt)

"""The checks the audits leave out, on data/derived/schedule.json:
 1 TWICE   a real trip within 3 min of a slot of two Simutrans lines, over at least half its stops;
 2 RUN     every Simutrans line run for 6 days with as many buses as it needs, minute by minute: a slot left late or empty after the first 2 days;
 3 TURN    a departure less than 2 min after the bus arrives, with the running time of the slot's own real trip where it has one;
 4 ROWS    an every-480 line over 4 rows, a row over 8 slots, a line with 256 stop entries or more, an interval that does not divide 1440;
 5 ROAD    two stops in a row on a row's stop list that no real trip of the sheet calls at one after the other;
 7 SLOW    the round run with the slowest real trip of 12:00-18:00 between the two ends of each row (same road to at least 80 % of the stops): the bus comes less than 1 min before, or after, its next departure;
 6 BACK    the typed values against the slots: (real - 61) mod every, (real - 60) at the timing point on the way (none here).
Run after scripts/run.py:  python3 -X utf8 authoring/check_design.py"""
import json, os, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; T = lib.load('trips.json')
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60); flags = collections.defaultdict(list)
TR = {(L, t['lic'], t['sp']): ([lib.AL(lib.nm(x)) for x in t['stops']], t['times']) for L, tr in T.items() for t in tr}
NEXT = {(a, b) for st, _ in TR.values() for a, b in zip(st, st[1:])}
typed = collections.defaultdict(set)
for L, x in S.items():
    for s in x['sim']:
        P = s['every']; n = sum(len(g['stops']) - 1 for g in s['legs'])
        if P >= 240 and len(s['legs']) > 4: flags['ROWS'].append(f"{s['name']}: {len(s['legs'])} rows")
        if n >= 256 or 1440 % P: flags['ROWS'].append(f"{s['name']}: {n} entries, every {P}")
        if len({len(g['real']) for g in s['legs'] if not g['untimed']}) > 1: flags['ROWS'].append(f"{s['name']}: rows with different numbers of slots")
        own = []                                         # per leg {slot: minutes the slot's own real trip takes over the whole row}
        for g in s['legs']:
            o = {}
            if not g['untimed']:
                if len(g['real']) > 8: flags['ROWS'].append(f"{s['name']}: {len(g['real'])} slots at {g['fr']}")
                if sorted(g['set']) != sorted((r - (60 if g.get('timing_point') else 61)) % P for r in g['real']): flags['BACK'].append(f"{s['name']} {g['fr']}: {g['real']} typed {g['set']}")
                for t in g['trips']:
                    if t['dev'] <= 3:
                        st, tm = TR[t['line'], t['lic'], t['sp']]
                        if sum(z in g['stops'] for z in st) >= len(st) / 2: typed[t['line'], t['sp'], hm(t['dep0'])].add(s['name'])
                        if g['fr'] in st and g['to'] in st[st.index(g['fr']) + 1:]:
                            r = min(g['real'], key=lambda r: min((t['d'] - r) % P, (r - t['d']) % P)); o[r] = max(o.get(r, 0), tm[len(st) - 1 - st[::-1].index(g['to'])] - tm[st.index(g['fr'])])
                for a, b in zip(g['stops'], g['stops'][1:]):
                    if (a, b) not in NEXT: flags['ROAD'].append(f"{s['name']} {g['fr'].split(', ')[-1]} → {g['to'].split(', ')[-1]}: {a} > {b}")
            own.append(o)
        # run it: buses start at the first leg's stop one after another and take each next free slot
        legs = s['legs']; k = len(legs); first = next(i for i, g in enumerate(legs) if not g['untimed']); taken = [set() for _ in legs]; q = [(0, b, first) for b in range(s['need'])]
        last = 1440 * 6; late = []
        while q:
            q.sort(); t, b, i = q.pop(0)
            if t >= last: continue
            g = legs[i]
            if g['untimed']: q.append((t + g['rt'], b, (i + 1) % k)); continue
            d = next(m for m in range(t, t + (s['need'] + 2) * P + 1) if m % P in g['real'] and m not in taken[i]); taken[i].add(d)
            q.append((d + own[i].get(d % P, g['rt']), b, (i + 1) % k))
        for i, g in enumerate(legs):
            if g['untimed']: continue
            miss = sorted({m % P for m in range(2880, last - 480) if m % P in g['real'] and m not in taken[i]})
            if miss: flags['RUN'].append(f"{s['name']} with {s['need']} bus(es): {g['fr']} {' '.join(hm(m + (480 if P == 480 and m < 240 else 0)) for m in miss)} left without a bus")
        for i, g in enumerate(legs):
            h = legs[(i + 1) % k]
            if g['untimed'] or h['untimed'] or h.get('timing_point'): continue
            for r in g['real']:
                for w, rt in {('own', own[i].get(r)), ('row', g['rt'])}:
                    if rt is None: continue
                    gap = min((d - r - rt) % P for d in h['real'])
                    if gap < 2: flags['TURN'].append(f"{s['name']}: {g['fr'].split(', ')[-1]} {hm(r + (480 if P == 480 else 720) if r < 720 else r)} arrives {h['fr']} {gap} min before a departure ({w} time {rt})")
for L, x in S.items():
    for s in x['sim']:
        P = s['every']; legs = s['legs']; k = len(legs)
        for i, g in enumerate(legs):
            h = legs[(i + 1) % k]
            if g['untimed'] or h['untimed']: continue
            sl = []
            for l in g['lines']:
                for (ll, lic, sp), (st, tm) in TR.items():
                    if ll != l or g['fr'] not in st or g['to'] not in st: continue
                    a = st.index(g['fr']); b = len(st) - 1 - st[::-1].index(g['to'])
                    if b <= a or not 720 <= tm[a] <= 1080: continue
                    q = st[a:b + 1]
                    if len(set(q) & set(g['stops'])) >= .8 * max(len(set(q)), len(set(g['stops']))): sl.append((tm[b] - tm[a], sp, hm(tm[a])))
            if not sl: flags['SLOW'].append(f"{s['name']}: no real trip of 12:00-18:00 runs the whole row {g['fr'].split(', ')[-1]} > {g['to'].split(', ')[-1]} (typed {g['rt']} min)"); continue
            m = max(sl)
            for r in g['real']:
                n0 = min((d - r - g['rt']) % P for d in h['real']); gap = n0 - (m[0] - g['rt'])
                if gap < 1: flags['SLOW'].append(f"{s['name']}: {g['fr'].split(', ')[-1]} {hm(r)} with the {m[0]} min of trip {m[1]} ({m[2]}): {gap} min before the next departure (typed {g['rt']} min)")
for (L, sp, d), v in typed.items():
    if len(v) > 1: flags['TWICE'].append(f"{L}/{sp} {d}: {', '.join(sorted(v))}")
for k in ('TWICE', 'RUN', 'TURN', 'ROWS', 'ROAD', 'BACK', 'SLOW'):
    print(f'{k}: {len(flags[k])}'); [print('  ' + f) for f in sorted(set(flags[k]))]
print('Simutrans lines', sum(len(x['sim']) for x in S.values()), '| rows', sum(len(s['legs']) for x in S.values() for s in x['sim']), '| typed values', sum(len(g['real']) for x in S.values() for s in x['sim'] for g in s['legs']),
      '| buses', sum(s['need'] for x in S.values() for s in x['sim']))

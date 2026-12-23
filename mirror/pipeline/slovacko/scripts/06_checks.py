"""config.json -> owner_checks, from the finished schedule: one entry per public line that does not type every real trip of 12:00-20:00 at its own minute.
What is typed, how far the real buses are from it, and the exact form with its rows and buses. Run by run.py after 05_schedule.   python3 -X utf8 scripts/06_checks.py
A real trip is set against the nearest typed run that passes at least half of its stops in the same order, or runs from its first stop to its last one (any line of the page); a run goes on over legs
where the bus runs straight on. EXTRA = the gaps a count does not show, written by hand."""
import collections, json, os, re, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
TR = lib.load('trips.json'); S = {k: v for k, v in lib.load('schedule.json').items() if k[0] != '_'}; hm = lib.hm
base = lambda s: re.sub(r' \d\.\d$', '', s)
real = {L: [dict(sp=t['sp'], lic=t['lic'], st=[base(lib.AL(lib.nm(x))) for x in t['stops']], tm=t['times']) for t in tr] for L, tr in TR.items()}
mid = collections.defaultdict(list)
for tr in real.values():
    for t in tr:
        for a, b, x, y in zip(t['st'], t['st'][1:], t['tm'], t['tm'][1:]): mid[a, b].append(y - x)
def chain(st, rt):
    q = [statistics.median(mid[a, b]) if mid.get((a, b)) else 1 for a, b in zip(st, st[1:])]; k = rt / max(1, sum(q)); o = [0]
    for x in q: o.append(o[-1] + x * k)
    return o
runs = []
for x in S.values():
    for y in x['sim']:
        G = y['legs']; n = len(G)
        for i, g in enumerate(G):
            if g['untimed']: continue
            st = [base(z) for z in g['stops']]; o = chain(st, g['rt']); j = i + 1
            while j < n + i and G[j % n]['untimed'] and not G[j % n]['note'].startswith('empty'):
                h = G[j % n]; s2 = [base(z) for z in h['stops']]; o2 = chain(s2, h['rt']); o += [o[-1] + z for z in o2[1:]]; st = st + s2[1:]; j += 1
            for r in g['real']: runs += [(y['name'], y['every'], st, [m + z for z in o]) for m in range(r, 1440 + y['every'], y['every'])]
def off(t):
    b = None
    for n, e, st, o in runs:
        k = -1; first = None; c = 0
        for s_, m in zip(t['st'], t['tm']):
            try: q = st.index(s_, k + 1)
            except ValueError: continue
            if first is None: first = abs(o[q] - m)
            k = q; c += 1
        if c >= max(2, .5 * len(t['st'])) and (b is None or first < b[0]): b = (first, n, e)
        i = st.index(t['st'][0]) if t['st'][0] in st else None          # or a run from its first stop to its last one by another road
        if i is not None and t['st'][-1] in st[i + 1:] and (b is None or abs(o[i] - t['tm'][0]) < b[0]): b = (abs(o[i] - t['tm'][0]), n, e)
    return b
def cover(ts):
    """buses for the trips as they are: each bus goes on from where it ended, 0 minutes or more later"""
    ts = sorted(ts, key=lambda t: t['tm'][0]); free = []; n = 0
    for t in ts:
        c = [f for f in free if f[1] == t['st'][0] and f[0] <= t['tm'][0]]
        if c: free.remove(max(c))
        else: n += 1
        free.append((t['tm'][-1], t['st'][-1]))
    return n
EXTRA = {
 '300': 'In the evening (17:35, 18:35 and 19:35) the real buses go to Kunovice, Petříkovec and not to Sady, so Petříkovec has 8 buses each way instead of 11.',
 '360': 'The road by Boršice crossroads has one bus each way instead of two (the round 14:50 / 15:20 is left out).',
 '365': 'Two real buses leave Uherské Hradiště at 12:55, so Kostelany has 12 buses out for 13 real ones.',
 '366': 'By Hostějov the 13:05 from Osvětimany is typed at 13:55: at its own minute it would take one more bus.',
 '390': 'Towards Nezdenice Šumice has 4 buses of this line for 5 real ones; the quick trips past Rudice take 24 minutes longer.',
 '345': 'The 13:33 from Uherský Brod really calls at the school of Dolní Němčí.'}
ALT = {     # the other way where the count would not say it: written by hand, checked against the timetable
 '321': 'the real factory times on one line every 480, also 1 bus, 12 values: from the terminal Offset 4, Also at 64, 244, 311, 364, 434 (13:05, 14:12, 15:05, 16:15, 17:05, 18:05); '
        'from Slovácké strojírny Offset 29, Also at 89, 282, 337, 394, 459 (13:43, 14:38, 15:35, 16:40, 17:30, 18:30). Real are 13:05, 15:05, 16:15 and 13:43, 14:38, 15:35; the others bring the bus back.',
 '956': 'every 60 at the real hour, also 2 buses: Uherské Hradiště Offset 19 (:20), Veselí Offset 24 (:25, the real 14:25 to 17:25 exact). Uherský Ostroh then has 8 buses out for 9 real ones, or a second line Uherské Hradiště 14:35 and 15:50, Ostroh 15:05 with one more bus.'}
c = json.load(open(P, encoding='utf-8')); oc = []
town = {'805301', '805302', '805303', '805304', '805305', '805306', '805310', '805314', '805315', '805316', '000391', '000059', '800801'}
rowlog = {}
for L, tr in real.items():
    day = [t for t in tr if 720 <= t['tm'][0] < 1200]; o = [(off(t), t) for t in day]
    d = [round(x[0]) if x else None for x, _ in o]; rowlog[L] = dict(n=len(day), off=d)
    if L in town or L not in S or not S[L]['sim'] or all(v is not None and v <= 2 for v in d): continue
    f = [v for v in d if v is not None]; e0 = sum(v <= 1 for v in f); e10 = sum(v <= 10 for v in f); w, wt = max(((v, t) for v, (_, t) in zip(d, o) if v is not None), key=lambda z: z[0])
    ev = sorted({y['every'] for y in S[L]['sim'] if y['every'] < 480})
    rest = [t for v, t in zip(d, (t for _, t in o)) if v is None or v > (1 if ev else 2)]
    ends = {frozenset((t['st'][0], t['st'][-1])) for t in rest}; now = sum(y['need'] for y in S[L]['sim'])
    typed = ('Typed every ' + ' and '.join(map(str, ev)) + ' instead of the uneven real minutes' if ev else 'Typed at the real departures, a few bent to save a bus')
    far = [f"{hm(t['tm'][0])} from {t['st'][0]}" + (f" ({v} minutes from the next bus on this page)" if v else '') for v, (_, t) in zip(d, o) if v is None or v > 2]
    if ev:
        what = (f"{typed}. Of {len(day)} real trips between 12:00 and 20:00, {e0} {'has' if e0 == 1 else 'have'} a departure at their minute or one off, {e10} within 10 minutes; "
                f"the furthest is {w} minutes off ({hm(wt['tm'][0])} from {wt['st'][0]}).")
    else: what = 'Typed at the real departures, except: ' + ', '.join(far) + '.'
    if EXTRA.get(L): what += ' ' + EXTRA[L]
    k = len(ends)
    alt = (f"{'the one other trip at its real minute' if len(rest) == 1 else f'the other {len(rest)} trips at the real minutes'}, every 480: about {2 * k} more rows for {k} pair{'s' if k > 1 else ''} of ends and about {cover(rest)} bus{'es' if cover(rest) > 1 else ''} more"
           f" (the card has {now} now).")
    oc.append([L, what, ALT.get(L, alt)])
c['owner_checks'] = sorted(oc, key=lambda x: x[0]); json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
allv = [v for r in rowlog.values() for v in r['off'] if v is not None]
print('checks:', len(oc), 'entries; real trips 12:00-20:00:', sum(r['n'] for r in rowlog.values()), '; at their minute', sum(v <= 1 for v in allv), ', within 10 min', sum(v <= 10 for v in allv), ', within 20', sum(v <= 20 for v in allv), ', more than 30', sum(v > 30 for v in allv), ', none', sum(v is None for r in rowlog.values() for v in r['off']))

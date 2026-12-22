"""Every real trip against every typed departure, 12:00-20:00:  python3 -I -X utf8 scripts/check_trips.py [--base <folder>] [--json out.json] [--quiet]
Those eight hours hold each departure of an every-480 line once and are the hours the rules count (typed departures >= real ones, each way).
Each real run (a trip, or the joined trips one bus runs straight on: joined.json) gets one typed departure of its own, the assignment with the least total deviation:
on an every-480 row within 15 min (the exact ones are 0), on an interval row within 0.6 of the interval, at most 60 min. Where some row of the line has the run's own two ends, only that row may take it,
and a row that ends short of the run never does. A run is timed at the first of its stops that is on the
row's stop list. Prints per public line the real trips and typed departures each way, and lists: NO SLOT (real trip with no typed departure), SPARE (typed departure with no real trip),
SHORT (the row ends before the trip does), BEYOND (the row starts earlier or runs on further than the trip, in minutes), ROAD (the row leaves out stops of the trip), BENT (minutes off, per Simutrans line)."""
import collections, json, os, sys
from statistics import median
PIPE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); a = sys.argv[1:]
arg = lambda k, d=None: a[a.index(k) + 1] if k in a else d
ROOT = os.path.abspath(arg('--base', os.path.join(PIPE, 'bruntalsko'))); sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
W0, W1, NONE = 720, 1200, 150.0
def hungarian(C):                                          # rows <= columns; least total cost; returns the column of each row
    n, m = len(C), len(C[0]); INF = float('inf'); u, v, p, way = [0] * (n + 1), [0] * (m + 1), [0] * (m + 1), [0] * (m + 1)
    for i in range(1, n + 1):
        p[0] = i; j0 = 0; mn = [INF] * (m + 1); used = [False] * (m + 1)
        while True:
            used[j0] = True; i0 = p[j0]; d = INF; j1 = 0
            for j in range(1, m + 1):
                if not used[j]:
                    cur = C[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < mn[j]: mn[j] = cur; way[j] = j0
                    if mn[j] < d: d = mn[j]; j1 = j
            for j in range(m + 1):
                if used[j]: u[p[j]] += d; v[j] -= d
                else: mn[j] -= d
            j0 = j1
            if p[j0] == 0: break
        while j0: j1 = way[j0]; p[j0] = p[j1]; j0 = j1
    ans = [None] * n
    for j in range(1, m + 1):
        if p[j]: ans[p[j] - 1] = j - 1
    return ans
def run(root=ROOT):
    ld = lambda n: json.load(open(os.path.join(root, 'data', 'derived', n), encoding='utf-8')); me = os.path.join(PIPE, 'bruntalsko')
    S = {k: v for k, v in ld('schedule.json').items() if k[0] != '_'}; T0 = ld('trips.json')
    OTHER = json.load(open(os.path.join(me, 'config.json'), encoding='utf-8')).get('other_page', {})      # lines whose card is on another page
    J = json.load(open(os.path.join(me, 'data', 'derived', 'joined.json'), encoding='utf-8'))
    N = lambda x: lib.AL(lib.nm(x))
    T = {L: [dict(L=L, id=(t['lic'], t['sp']), st=[N(x) for x in t['stops']], tm=t['times']) for t in tr if t['times'][-1] - t['times'][0] < 300] for L, tr in T0.items() if L not in OTHER}
    BY = {t['id']: t for tr in T.values() for t in tr}; day = [t for tr in T.values() for t in tr if W0 <= t['tm'][0] < W1]
    runs = []; inrun = set()
    for k, v in J.items():
        t = v[0]; ps = [tuple(p) for p in t['parts']]
        if not any(p in {q['id'] for q in day} for p in ps): continue
        if not W0 <= t['times'][0] < W1: continue          # it leaves before 12:00: its parts stand alone
        runs.append(dict(ids=ps, lines=t['lines'], st=[N(x) for x in t['stops']], tm=t['times'])); inrun |= set(ps)
    runs += [dict(ids=[t['id']], lines=[t['L']], st=t['st'], tm=t['tm']) for t in day if t['id'] not in inrun]
    def offs(g):
        st = g['stops']; n = len(st)
        if g.get('off_min') and len(g['off_min']) == n: o = g['off_min']; return [x * g['rt'] / o[-1] for x in o]
        o = []
        for i in range(n):
            if i == 0: o.append(0); continue
            v = []; nth = st[:i + 1].count(st[i])
            for L in set(g['lines']):
                for t in T.get(L, []):
                    if st[0] not in t['st']: continue
                    p = t['st'].index(st[0]); q = [j for j in range(p + 1, len(t['st'])) if t['st'][j] == st[i]]
                    if len(q) >= nth: v.append((sum(1 for z in t['st'][p:q[nth - 1]] if z not in st), t['tm'][q[nth - 1]] - t['tm'][p]))
            m = min((x[0] for x in v), default=None); o.append(median([x[1] for x in v if x[0] == m]) if v else None)
        if g.get('knot_stop') and g['knot_stop'] in st:     # beyond the knot the row's own trips start there
            ik = st.index(g['knot_stop'])
            for i in range(ik, n):
                if o[i] is None or i == ik:
                    v = [t['tm'][t['st'].index(st[i], t['st'].index(st[ik]))] - t['tm'][t['st'].index(st[ik])] for L in set(g['lines']) for t in T.get(L, []) if st[ik] in t['st'] and st[i] in t['st'][t['st'].index(st[ik]):]]
                    if v: o[i] = g['kr'] + median(v)
        return [round(g['rt'] * i / max(1, n - 1)) if x is None else x for i, x in enumerate(o)]
    slots = []
    for K, x in S.items():
        for y in x['sim']:
            for gi, g in enumerate(y['legs']):
                if g['untimed'] or not g.get('real'): continue
                o = offs(g); P = y['every']
                for r in g['real']:
                    for t in range(r % P, W1 + 60, P):
                        if t >= W0 - 200: slots.append(dict(card=K, sim=y['name'], leg=gi, first=g['lines'][0], fr=g['fr'], to=g['to'], t=t, st=g['stops'], o=o, lines=set(g['lines']), every=P, near=15 if P == 480 else min(60, (0.5 if '--half' in a else 0.6) * P), own=None,
                                                            parts={tuple(q) for q in g.get('parts', [])}, trips=g.get('trips', [])))
    def beyond(t, s):                                       # minutes the row runs before the trip's real start and after its real end
        st = s['st']; a_ = next((i for i, z in enumerate(st) if z == t['st'][0]), None)
        if a_ is None or (st[0] == st[-1] == t['st'][0] == t['st'][-1]): return 0, 0
        b_ = [i for i in range(a_ + 1, len(st)) if st[i] == t['st'][-1]]
        if not b_: return round(s['o'][a_]), 0
        dur = t['tm'][-1] - t['tm'][0]; e = min(b_, key=lambda i: abs(s['o'][i] - s['o'][a_] - dur)); return round(s['o'][a_]), round(s['o'][-1] - s['o'][e])
    def fit(t, s):                                          # (deviation, stops the row does not serve, reaches the real end, minutes at the row's first stop)
        if t['lines'][0] not in s['lines']: return None
        st = s['st']; i0 = next((i for i, z in enumerate(t['st'][:-1]) if z in st), None); best = None
        if i0 != 0: return None                              # the row must stop where the trip starts
        if st[0] == st[-1] == t['st'][0] == t['st'][-1] and len(s['lines']) == 1:      # a round and a round, whichever way: the same departure
            return (abs(s['t'] - t['tm'][0]), sum(1 for z in t['st'] if z not in st), True, round(s['t'] - t['tm'][0]))
        for p in [i for i, z in enumerate(st) if z == t['st'][i0]]:
            q, miss, last = p, i0, i0
            for j in range(i0 + 1, len(t['st'])):
                nx = next((k for k in range(q + 1, len(st)) if st[k] == t['st'][j]), None)
                if nx is None: miss += 1
                else: q = nx; last = j
            if last == i0: continue
            c = (abs(s['t'] + s['o'][p] - t['tm'][i0]), miss, t['st'][-1] in st[p + 1:], round(s['t'] + s['o'][p] - t['tm'][i0]))
            if best is None or (c[0], c[1]) < (best[0], best[1]): best = c
        return best
    # one component per set of public lines that share rows
    par = {}
    def find(x):
        while par.setdefault(x, x) != x: x = par[x]
        return x
    for s in slots:
        ls = sorted(s['lines'])
        for l in ls[1:]: par[find(l)] = find(ls[0])
        par.setdefault(ls[0], ls[0])
    for r in runs:
        for l in r['lines'][1:]: par[find(l)] = find(r['lines'][0])
    comp = collections.defaultdict(lambda: ([], []))
    for i, r in enumerate(runs): comp[find(r['lines'][0])][0].append(i)
    for j, s in enumerate(slots): comp[find(sorted(s['lines'])[0])][1].append(j)
    # a run whose own two ends a row of its line has goes only to such a row, where one of its departures is near enough
    def tied(r):
        return any(r['lines'][0] in s['lines'] and (s['fr'], s['to']) == (r['st'][0], r['st'][-1]) and (f := fit(r, s)) and f[0] <= s['near'] for s in slots)
    TIED = [tied(r) for r in runs]
    own_ends = lambda i, s: not TIED[i] or (s['fr'], s['to']) == (runs[i]['st'][0], runs[i]['st'][-1]) or bool(set(runs[i]['ids']) & s['parts'])
    got = {}
    for R, Q in comp.values():
        if not R: continue
        F = {(i, j): fit(runs[i], slots[j]) for i in R for j in Q}; C = []
        for i in R:
            row = []
            for j in Q:
                f = F[(i, j)]; s = slots[j]
                ok = f and f[2] and own_ends(i, s) and f[0] <= s['near'] and f[1] <= max(6, 0.4 * len(runs[i]['st']))
                row.append(f[0] + 3 * f[1] + (0 if f[2] else 60) + (0 if set(runs[i]['ids']) & s['parts'] else 4 if s['parts'] else 1) + (0 if W0 <= s['t'] < W1 else 2) if ok else 1e6)
            C.append(row + [NONE] * len(R))
        for i, j in zip(R, hungarian(C)):
            if j is not None and j < len(Q) and C[R.index(i)][j] < 1e6: got[i] = (Q[j], F[(i, Q[j])]); slots[Q[j]]['own'] = i
    nm_ = lambda r: '+'.join(dict.fromkeys(r['lines'])) + '/' + '+'.join(str(p[1]) for p in r['ids'])
    out = dict(noslot=[], spare=[], short=[], beyond=[], road=[], bent={}, lines={}, sims=[], slots=[])
    for i, r in enumerate(runs):
        d = f"{nm_(r)} {r['st'][0]} {hm(r['tm'][0])} -> {r['st'][-1]} {hm(r['tm'][-1])}"; rec = dict(lines=r['lines'], d=d, fr=r['st'][0], to=r['st'][-1], dep=r['tm'][0], arr=r['tm'][-1])
        if i not in got:
            near = min((abs(f[3]), s['sim'], r['tm'][0] + f[3]) for s in slots for f in [fit(r, s)] if f and f[2] and f[1] <= 8) if any((f := fit(r, s)) and f[2] and f[1] <= 8 for s in slots) else None
            out['noslot'].append(dict(rec, near=dict(sim=near[1], at=near[2], off=near[0]) if near else None)); continue
        j, f = got[i]; s = slots[j]; miss = [z for z in r['st'] if z not in s['st']]
        if not f[2]: out['short'].append(dict(rec, sim=s['sim']))
        bb = beyond(r, s)
        if max(bb) >= 5: out['beyond'].append(dict(rec, sim=s['sim'], before=bb[0], after=bb[1]))
        if f[1]: out['road'].append(dict(rec, sim=s['sim'], stops=miss))
        out['bent'].setdefault(s['sim'], []).append(f[3])
    for s in slots:
        if s['own'] is None and W0 <= s['t'] < W1:
            rd = sorted({t['d'] for t in s['trips'] if s['every'] == 480 and t['dev'] <= 3 and (t['d'] - s['t'] + 3) % 480 <= 6})
            out['spare'].append(dict(card=s['card'], sim=s['sim'], fr=s['fr'], to=s['to'], t=hm(s['t']), min=s['t'], real=[hm(t) for t in rd], every=s['every'], leg=s['leg']))
        r = runs[s['own']] if s['own'] is not None else None
        if r or W0 <= s['t'] < W1:
            out['slots'].append(dict(card=s['card'], sim=s['sim'], leg=s['leg'], t=s['t'], own=dict(d=nm_(r), dep=r['tm'][0], fr=r['st'][0], to=r['st'][-1], off=got[s['own']][1][3], ends=got[s['own']][1][2]) if r else None))
    # per public line and way: stops the real trips of 13:00-19:00 serve and no typed row of the line does; other = the public lines whose rows serve the stop the same way (towards the same next main stop)
    out['oneway'] = []
    nxt = collections.defaultdict(set)                      # stop -> stops reached after it on a typed row
    for s in slots:
        for i, z in enumerate(s['st']): nxt[z] |= set(s['st'][i + 1:])
    for L, tr in T.items():
        lost = collections.defaultdict(list)
        for t in tr:
            for i, (z, m) in enumerate(zip(t['st'], t['tm'])):
                if 780 <= m < 1140 and i < len(t['st']) - 1 and not (set(t['st'][i + 1:]) & nxt[z]): lost[z].append(f"{hm(m)} to {t['st'][-1]}")
                elif 780 <= m < 1140 and i < len(t['st']) - 1 and t['st'][-1] not in nxt[z]: lost['~' + z].append(f"{hm(m)} to {t['st'][-1]}")
        for z, v in lost.items(): out['oneway'].append(dict(L=L, stop=z, trips=v))
    old = 0                                                 # the draft's measure: typed departures 12:00-19:30 with no trip of the row within 3 min
    for x in S.values():
        for y in x['sim']:
            for g in y['legs']:
                if g['untimed'] or not g.get('real'): continue
                dp = [t['d'] for t in g.get('trips', [])]; old += sum(1 for t in range(720, 1170) if t % y['every'] in g['real'] and not any(abs(t - d) <= 3 for d in dp))
    out['old_measure'] = old
    # each way, per public line: a run counts for the line it starts as, a typed row likewise; the way is read against the line's longest trip
    for L, tr in T.items():
        rs = [r for r in runs if r['lines'][0] == L]; ss = [s for s in slots if s['first'] == L and W0 <= s['t'] < W1]
        if not rs and not ss: continue
        Rr = max(tr, key=lambda t: len(t['st']))['st']; Ri = {}
        for i, z in enumerate(Rr): Ri.setdefault(z, i)
        def way(st):
            c = [Ri[z] for z in st if z in Ri]; up = sum(1 for p, q in zip(c, c[1:]) if q > p); dn = sum(1 for p, q in zip(c, c[1:]) if q < p); return 0 if up >= dn else 1
        re_, ty = [0, 0], [0, 0]
        for r in rs: re_[way(r['st'])] += 1
        for s in ss: ty[way(s['st'])] += 1
        out['lines'][L] = dict(real=re_, typed=ty)
    for K, x in S.items():
        for y in x['sim']:
            tl = [g for g in y['legs'] if not g['untimed']]; b = out['bent'].get(y['name'], [])
            legs = [[sum(1 for s in slots if s['card'] == K and s['sim'] == y['name'] and s['leg'] == i and W0 <= s['t'] < W1), sum(1 for s in slots if s['card'] == K and s['sim'] == y['name'] and s['leg'] == i and s['own'] is not None)] for i, g in enumerate(y['legs']) if not g['untimed']]
            out['sims'].append(dict(card=K, sim=y['name'], every=y['every'], rows=len(tl), empty=len(y['legs']) - len(tl), slots=[len(g['real']) for g in tl], need=y['need'], typed=[z[0] for z in legs], real=[z[1] for z in legs],
                                    exact=sum(1 for z in b if z == 0), near=sum(1 for z in b if abs(z) <= 3), n=len(b), worst=max((abs(z) for z in b), default=0)))
    out['totals'] = dict(real=len([t for t in day]), typed=sum(sum(s['typed']) for s in out['sims']), noslot=len(out['noslot']), spare=len(out['spare']), beyond10=sum(1 for z in out['beyond'] if max(z['before'], z['after']) > 10), lines=len(out['sims']), buses=sum(s['need'] for s in out['sims']), old_measure=old,
                         exact=sum(1 for b in out['bent'].values() for z in b if z == 0), near=sum(1 for b in out['bent'].values() for z in b if abs(z) <= 3), over15=sum(1 for b in out['bent'].values() for z in b if abs(z) > 15), runs=len(runs))
    return out
if __name__ == '__main__':
    o = run()
    if '--json' in a: json.dump(o, open(arg('--json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if '--quiet' not in a:
        print('line  real each way | typed each way')
        for L, v in sorted(o['lines'].items(), key=lambda k: (len(k[0]), k[0])): print(f"{L:5} {v['real'][0]:3} {v['real'][1]:3} | {v['typed'][0]:3} {v['typed'][1]:3}" + ('   THIN' if v['typed'][0] < v['real'][0] or v['typed'][1] < v['real'][1] else ''))
        print('\nSimutrans line | every | rows + empty | slots a row | buses | typed 12-20 | real runs on it | exact, within 3, of | worst')
        for s in o['sims']: print(f"  {s['sim']:28} {s['every']:4} {s['rows']}+{s['empty']} {s['slots']} {s['need']} | {s['typed']} | {s['real']} | {s['exact']} {s['near']} {s['n']} | {s['worst']}" + ('   LONG' if s['every'] == 480 and (s['rows'] > 2 or max(s['slots']) > 4) else ''))
        print('\nNO SLOT'); [print('  ', z['d'], '| nearest typed bus there', (z['near']['sim'], hm(round(z['near']['at'])), z['near']['off']) if z['near'] else '-') for z in o['noslot']]
        print('\nSHORT'); [print('  ', z['d'], '| on', z['sim']) for z in o['short']]
        print('\nBEYOND'); [print('  ', z['d'], '| on', z['sim'], '| the row starts', z['before'], 'min earlier, ends', z['after'], 'min later') for z in sorted(o['beyond'], key=lambda z: -z['before'] - z['after'])]
        print('\nONE WAY (a stop with a real bus 13:00-19:00 from which no typed row runs on that way; ~ = it does, but not to the end of that trip)'); [print('  ', z['L'], z['stop'], '|', '; '.join(z['trips'])) for z in o['oneway']]
        print('\nROAD'); [print('  ', z['d'], '| on', z['sim'], '| leaves out', ', '.join(z['stops'])) for z in o['road']]
        print('\nSPARE'); [print('  ', z['sim'], z['fr'], z['t'], '->', z['to'], ('| real at ' + ', '.join(z['real'])) if z['real'] else '') for z in o['spare']]
    print('\n' + json.dumps(o['totals']))

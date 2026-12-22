"""After 05_schedule, both bases: (1) the bus count of every Simutrans line from its own rows (the rows in typing order; each arrival takes the
next departure of the next row after the minimum turn), written into schedule.json; (2) the check of 22 Dec 2026: every real trip of 12:00-20:00
against the typed departures, one to one, and every typed departure of 12:00-20:00 against the real trips -> <base>/data/derived/typed.json
and <base>/audit-typed.txt. Run: python3 -X utf8 authoring/finish_1222.py [line ...] (lines given: only print them, write nothing)"""
import collections, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PIPE = os.path.dirname(os.path.dirname(HERE))
hm = lambda t: '%d:%02d' % (t // 60 % 24, t % 60)
mn = lambda s: int(s.split(':')[0]) * 60 + int(s.split(':')[1])
sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts')); os.environ['ODIS_BASE'] = os.path.join(PIPE, 'opavsko'); ONLY = sys.argv[1:]; sys.argv = sys.argv[:1]
import lib
ROADS = json.load(open(os.path.join(HERE, 'roads.json'), encoding='utf-8'))
RUNS_ON = 'runs on with the passengers on board'
is_on = lambda g: g['untimed'] and g.get('note', '').startswith('runs on')
LAY = {}
def rows_of(L, s, road, spec):
    """the typed rows: each timed leg with the runs-on legs after it (passengers stay) and the empty runs behind them"""
    out = []
    for g, r, sp in zip(s['legs'], road, spec['legs']):
        if not g['untimed']: out.append(dict(fr=g['fr'], real=sorted(g['real']), lay=sp.get('lay', 2), rt=0, segs=[], empty=0, to=g['to'], lines=[]))
        x = out[-1]
        if g['untimed'] and not is_on(g): x['empty'] += g['rt']; x['next'] = g['to']; continue
        x['segs'].append(dict(line=g['lines'][0], stops=g['stops'], offs=[x['rt'] + o for o in r['offs']])); x['rt'] += g['rt']; x['to'] = g['to']; x['lines'].append(g['lines'][0])
    return out
def need_of(P, rows):
    n = {len(r['real']) for r in rows}; assert len(n) == 1, ('rows with different numbers of departures', [(r['fr'], len(r['real'])) for r in rows])
    n = n.pop(); tot = sum((r['rt'] + r['empty']) * n for r in rows); W = []
    for i, r in enumerate(rows):
        nx = rows[(i + 1) % len(rows)]; arr = sorted((d + r['rt'] + r['empty']) % P for d in r['real']); dep = sorted(d % P for d in nx['real']); best = None
        for k in range(n):
            w = []
            for j, a in enumerate(arr):
                w.append((dep[(j + k) % n] - a - nx['lay']) % P + nx['lay'])
            if best is None or sum(w) < sum(best): best = w
        W.append((nx['fr'], best)); tot += sum(best)
    assert tot % P == 0, (tot, P); return tot // P, W
def orient(ref, st):
    a = [ref.index(x) for x in st if x in ref]; c = sum(1 if q > p else -1 for p, q in zip(a, a[1:]) if p != q); return 0 if not c else 1 if c > 0 else -1
rep = {}
for base in ('opavsko', 'opava'):
    D = os.path.join(PIPE, base, 'data', 'derived'); S = json.load(open(os.path.join(D, 'schedule.json'), encoding='utf-8')); cov = S.pop('_coverage')
    CF = json.load(open(os.path.join(PIPE, base, 'config.json'), encoding='utf-8'))
    T = {L: [dict(id=f"{t['lic']}/{t['sp']}", tm=t['times'], st=[lib.AL(lib.nm(x)) for x in t['stops']]) for t in tr] for L, tr in json.load(open(os.path.join(D, 'trips.json'), encoding='utf-8')).items()}
    runs = []; info = {}
    for L, x in S.items():
        for s, sp in zip(x['sim'], CF['lines'][L]['sim']):
            P = s['every']; rows = rows_of(L, s, ROADS[base][L][s['name']], sp)
            try: s['need'], W = need_of(P, rows)
            except AssertionError as e: print('  NEED', s['name'], e); s['need'], W = 0, []
            s['waits'] = {}
            for fr, w in W: s['waits'].setdefault(fr, []).extend(w)
            s['how'] = 'rows'; s['rows'] = [dict(fr=r['fr'], to=r['to'], lines=r['lines'], real=r['real'], rt=r['rt'], empty=r['empty']) for r in rows]
            info[s['name']] = dict(L=L, every=P, need=s['need'], rows=rows, waits=W)
            for ri, r in enumerate(rows):
                for t in range(720 - 240, 1200):
                    if t % P in {v % P for v in r['real']}: runs.append(dict(sim=s['name'], row=ri, t=t, segs=r['segs'], used=[]))
    # pairs real trip x run
    pub = {L for L in S} | {l for n in info.values() for r in n['rows'] for l in r['lines']}
    real = [dict(line=l, **t) for l in sorted(pub) for t in T.get(l, []) if 720 <= t['tm'][0] < 1200]
    pairs = []
    for i, t in enumerate(real):
        for j, r in enumerate(runs):
            if abs(t['tm'][0] - r['t']) > 240: continue
            seq = [(z, r['t'] + o, sg['line']) for sg in r['segs'] for z, o in zip(sg['stops'], sg['offs'])]
            k = 0; hit = []
            for a, z in enumerate(t['st']):
                b = next((q for q in range(k, len(seq)) if seq[q][0] == z and (seq[q][2] == t['line'])), None)
                if b is not None: hit.append((a, b)); k = b + 1
            if len(hit) < 2: continue
            if hit[0][0] > 3 and hit[0][0] > len(t['st']) // 3: continue
            diff = abs(t['tm'][hit[0][0]] - seq[hit[0][1]][1])
            if diff > 10: continue
            cut0, cut1 = hit[0][0], len(t['st']) - 1 - hit[-1][0]
            miss = len(t['st']) - len(hit) - cut0 - cut1
            pairs.append(((diff > 3), cut0 + cut1, miss, diff, -len(hit), i, j, hit, [t['st'][a] for a in range(len(t['st'])) if a not in {h[0] for h in hit}], cut0, cut1))
    pairs.sort(key=lambda p: p[:7]); done = {}
    for p in pairs:
        i, j, hit = p[5], p[6], p[7]
        if i in done: continue
        sp_ = (hit[0][1], hit[-1][1])
        if any(not (sp_[1] <= a or sp_[0] >= b) for a, b, _ in runs[j]['used']): continue
        done[i] = p; runs[j]['used'].append((sp_[0], sp_[1], i))
    out = {}; txt = []
    for L in sorted(pub, key=lambda l: (len(l), l)):
        me = [(i, t) for i, t in enumerate(real) if t['line'] == L]; ref = None
        myr = [r for r in runs for sg in r['segs'] if sg['line'] == L]
        segs = [(r, sg) for r in runs if 720 <= r['t'] < 1200 or r['segs'] for sg in r['segs'] if sg['line'] == L]
        if segs: ref = max((sg['stops'] for r, sg in segs if r['row'] == 0), key=len, default=segs[0][1]['stops'])
        cnt = lambda it: collections.Counter({1: 'out', -1: 'back', 0: 'out'}[orient(ref, z)] if ref else 'out' for z in it)
        rc = cnt([t['st'] for _, t in me]); tc = cnt([sg['stops'] for r, sg in segs if 720 <= r['t'] + sg['offs'][0] < 1200] + [real[u[2]]['st'] for r in runs for u in r['used'][1:] if real[u[2]]['line'] == L and real[r['used'][0][2]]['line'] == L])   # two short trips on one run count as two
        none = [(t, None) for i, t in me if i not in done]; near = [(t, done[i]) for i, t in me if i in done and done[i][0]]; cut = [(t, done[i]) for i, t in me if i in done and not done[i][0] and done[i][1]]
        out[L] = dict(real=[rc['out'], rc['back']], typed=[tc['out'], tc['back']],
                      none=[dict(d=hm(t['tm'][0]), fr=t['st'][0], to=t['st'][-1], id=t['id']) for t, _ in none],
                      near=[dict(d=hm(t['tm'][0]), fr=t['st'][0], to=t['st'][-1], id=t['id'], diff=p[3], sim=runs[p[6]]['sim'], slot=hm(runs[p[6]]['t'])) for t, p in near],
                      cut=[dict(d=hm(t['tm'][0]), fr=t['st'][0], to=t['st'][-1], id=t['id'], sim=runs[p[6]]['sim'], slot=hm(runs[p[6]]['t']), miss=p[8]) for t, p in cut])
        # departures at every stop, each direction, 12:00-20:00: the real ones against the typed ones (last stop of a trip not counted)
        rs, ts = collections.Counter(), collections.Counter()
        for t in T.get(L, []):
            o = orient(ref, t['st']) if ref else 1
            for z in {z for z, m in zip(t['st'][:-1], t['tm']) if 720 <= m < 1200}: rs[(o, z)] += 1
        for r in runs:
            for sg in r['segs']:
                if sg['line'] != L: continue
                o = orient(ref, sg['stops']) if ref else 1
                for z in {z for z, k in zip(sg['stops'][:-1], sg['offs']) if 720 <= r['t'] + k < 1200}: ts[(o, z)] += 1
        less = sorted((o, z, n, ts[(o, z)]) for (o, z), n in rs.items() if n > ts[(o, z)] and o)
        out[L]['less'] = [dict(dir=o, stop=z, real=n, typed=k) for o, z, n, k in less]
        thin = max(rc['out'], 0) > tc['out'] or rc['back'] > tc['back']
        if L in ONLY or not ONLY:
            txt.append(f"{L}: real {rc['out']}/{rc['back']} typed {tc['out']}/{tc['back']}" + ('  THIN' if thin else ''))
            by = collections.defaultdict(list)
            for o, z, n, k in less: by[('out' if o > 0 else 'back', n, k)].append(z)
            for (o, n, k), zs in by.items(): txt.append(f"    LESS {o} real {n} typed {k}: {', '.join(zs)}")
            for t, _ in none: txt.append(f"    NO SLOT {hm(t['tm'][0])} {t['st'][0]} > {t['st'][-1]} {hm(t['tm'][-1])} [{t['id']}]")
            for t, p in near: txt.append(f"    near    {hm(t['tm'][0])} {t['st'][0]} > {t['st'][-1]} [{t['id']}] {p[3]} min from {runs[p[6]]['sim']} {hm(runs[p[6]]['t'])}")
            for t, p in cut: txt.append(f"    cut     {hm(t['tm'][0])} {t['st'][0]} > {t['st'][-1]} [{t['id']}] on {runs[p[6]]['sim']} {hm(runs[p[6]]['t'])}: not to {', '.join(p[8])}")
    sims = {}
    for n, x in info.items():
        rr = []
        for ri, r in enumerate(x['rows']):
            sl = []
            for q in runs:
                if q['sim'] != n or q['row'] != ri or not 720 <= q['t'] < 1200: continue
                us = [real[u[2]] for u in q['used']]; other = ''
                if not us:   # a real trip of another hour on the same slot
                    P = x['every']; f = r['segs'][0]
                    for t in T.get(f['line'], []):
                        com = [(a, t['st'].index(a)) for a in f['stops'][:4] if a in t['st']]
                        if com and orient(f['stops'], t['st']) > 0:
                            a, k = com[0]; d = t['tm'][k] - f['offs'][f['stops'].index(a)]
                            if min((d - q['t']) % 480, (q['t'] - d) % 480) <= 1: other = hm(t['tm'][k]); break
                part = sorted({f"{hm(u['tm'][0])} {u['st'][0]} > {u['st'][-1]}" for u in us if u['st'][0] != r['fr'] or u['st'][-1] != r['to']})
                sl.append(dict(t=hm(q['t']), real=[u['id'] for u in us], other=other, part=part))
            rr.append(dict(fr=r['fr'], to=r['to'], slots=sl))
        sims[n] = dict(L=x['L'], every=x['every'], need=x['need'], rows=rr)
        if x['L'] in ONLY or not ONLY:
            txt.append(f"[{n}] every {x['every']}, {len(x['rows'])} rows x {len(x['rows'][0]['real'])}, need {x['need']}, waits {[w for _, w in x['waits']]}")
            for r, a in zip(rr, x['rows']): txt.append(f"    {r['fr']} > {r['to']} ({a['rt']}{'+' + str(a['empty']) if a['empty'] else ''}): " + ' '.join(q['t'] + ('' if q['real'] else f"(={q['other']})" if q['other'] else '(-)') for q in r['slots']))
    txt.append(f"{base}: {len(info)} Simutrans lines, {sum(x['need'] for x in info.values())} vehicles; thin: {[l for l, o in out.items() if o['real'][0] > o['typed'][0] or o['real'][1] > o['typed'][1]]}; trips with no slot: {sum(len(o['none']) for o in out.values())}")
    if ONLY: print('\n'.join(txt)); continue
    S['_coverage'] = cov
    json.dump(S, open(os.path.join(D, 'schedule.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(dict(lines=out, sims=sims), open(os.path.join(D, 'typed.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(PIPE, base, 'audit-typed.txt'), 'w', encoding='utf-8').write('\n'.join(txt) + '\n'); print(txt[-1])

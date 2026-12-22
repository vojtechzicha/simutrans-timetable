"""Real trips against typed departures, 12:00-20:00, one to one -> page/slots.json (read by the cards and by authoring/page_spec.py) and audit-slots.txt.
A typed departure stands for a real trip of its number in the same direction that is within 3 minutes of it at the first stop they share. Per row: which
slots have a real bus, and where that trip really starts or ends; for the others the morning or evening trip that leaves 8 or 16 hours apart, if there is one.
Per public line: real and typed departures each way, the real trips without a slot, and per stop fewer typed than real departures (THIN).
Also: stops with fewer departures than in reality, all numbers of the page together (FEWER), and LOST: a real bus of 12:00-20:00 goes from a stop to towns that no row goes to from
there without a change (a through link counts as one row; the lines of the neighbouring pages count too).   python3 -X utf8 scripts/06_slots.py"""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT)
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
hm = lib.hm; S = lib.load('schedule.json'); COV = S.pop('_coverage'); T = lib.load('trips.json')
OTHER = set(lib.CONFIG['lines_elsewhere'])                                  # read for the coverage check only, their cards are on other pages
HERE = {l for x in S.values() for s in x['sim'] for g in s['legs'] for l in g['lines']} & OTHER      # but one of their trips runs on a joined line here (651 + 985)
A0, A1 = 720, 1200
TR = {L: [dict(L=L, lic=t['lic'], sp=t['sp'], st=[lib.AL(lib.nm(x)) for x in t['stops']], tm=t['times']) for t in ts] for L, ts in T.items() if L not in OTHER or L in HERE}
def off(lines, a, b, at):
    """minutes a -> b on these lines, on the trip nearest to `at`"""
    d = [(abs(t['tm'][i] - at) % 1440, t['tm'][j] - t['tm'][i]) for l in lines for t in TR.get(l, []) if a in t['st'] for i in [t['st'].index(a)]
         if b in t['st'][i + 1:] for j in [i + 1 + t['st'][i + 1:].index(b)]]
    return min(d)[1] if d else None
slots = []; rows = {}
for L, x in S.items():
    for s in x['sim']:
        prev = None
        for k, g in enumerate(s['legs']):
            if g['untimed']:
                if g['note'] != 'through': prev = None; continue
                tt = [a + r for a, r in prev]
            else: tt = [m for m in range(600, 1330) if m % s['every'] in g['real']]
            for t in tt:
                slots.append(dict(card=L, sim=s['name'], k=k, lines=g['lines'], st=g['stops'], t=t, rt=g['rt'], knot=g.get('knot'), pos={0: t}, n=len(slots)))
                rows.setdefault((s['name'], k), []).append(slots[-1])
            prev = [(t, g['rt']) for t in tt]
def tpos(sl, i):
    if i not in sl['pos']:
        s = sl['st'][i]; o = None; kn = sl['knot']
        if kn and kn['stop'] in sl['st'] and i >= (ki := sl['st'].index(kn['stop'])):
            o = kn['rt'] if i == ki else (None if (q := off(sl['lines'], kn['stop'], s, sl['t'] + kn['rt'])) is None else kn['rt'] + q)
        if o is None: o = off(sl['lines'], sl['st'][0], s, sl['t'])
        sl['pos'][i] = sl['t'] + (round(sl['rt'] * i / max(1, len(sl['st']) - 1)) if o is None else o)
    return sl['pos'][i]
cand = []
for L, ts in TR.items():
    for q, t in enumerate(ts):
        if not 690 <= t['tm'][0] < 1260: continue
        for sl in slots:
            if L not in sl['lines']: continue
            com = [i for i, s in enumerate(t['st']) if s in sl['st']]
            if len(com) < 2: continue
            i0 = com[0]; p = sl['st'].index(t['st'][i0])
            if not any(t['st'][i] in sl['st'][p + 1:] for i in com[1:]) or (t['st'][0] == t['st'][-1] and sl['st'].count(t['st'][0]) < 2): continue
            d = t['tm'][i0] - tpos(sl, p)
            if abs(d) <= 3: cand.append((not (i0 == 0 and t['st'][-1] in sl['st'][p + 1:]), abs(d), sl['n'], L, q, d))
used = set()
for bad, dd, n, L, q, d in sorted(cand):
    t = TR[L][q]
    if n in used or 'slot' in t: continue
    used.add(n); t['slot'] = slots[n]; slots[n]['trip'] = t; slots[n]['d'] = d
def other(sl):
    """a trip of the day outside the afternoon that leaves the row's first stop (or its knot) at this minute 8 or 16 hours apart"""
    a = sl['knot']['stop'] if sl['knot'] else sl['st'][0]; m = sl['t'] + (sl['knot']['rt'] if sl['knot'] else 0); i = sl['st'].index(a)
    r = [t['tm'][j] for l in sl['lines'] for t in TR[l] if a in t['st'][:-1] for j in [t['st'].index(a)] if (t['tm'][j] - m) % 480 in (0, 1, 479)
         and not A0 <= t['tm'][j] < A1 and set(t['st'][j + 1:]) & set(sl['st'][i + 1:])]
    return hm(min(r)) if r else None
def also(t, sl):
    """stops of the real trip, between the first and the last stop it shares with the row, that the row has not"""
    c = [i for i, x in enumerate(t['st']) if x in sl['st']]; return [x for x in t['st'][c[0]:c[-1]] if x not in sl['st']]
out = dict(rows={}, lines={}); log = []
for (name, k), sls in rows.items():
    v = []
    for sl in sls:
        if not A0 <= sl['t'] < A1: continue
        t = sl.get('trip')
        if t: v.append(dict(t=hm(sl['t']), off=sl['d'], line=t['L'], dep=hm(t['tm'][0]), fr=t['st'][0], to=t['st'][-1], starts=t['st'][0] if t['st'][0] != sl['st'][0] and t['st'][0] in sl['st'] else None,
                            ends=t['st'][-1] if t['st'][-1] != sl['st'][-1] and t['st'][-1] in sl['st'] else None, beyond=t['st'][-1] if t['st'][-1] not in sl['st'] else None,
                            before=t['st'][0] if t['st'][0] not in sl['st'] else None, also=also(t, sl)))
        else: v.append(dict(t=hm(sl['t']), other=other(sl)))
    out['rows'].setdefault(name, {})[str(k)] = v
def ori(st, Ri):
    c = [s for s in st if s in Ri]; return 1 if len(c) > 1 and Ri[c[-1]] > Ri[c[0]] else -1
tot = collections.Counter()
for L, ts in TR.items():
    if L in OTHER: continue
    R = max(ts, key=lambda t: len(t['st']))['st']; Ri = {s: i for i, s in enumerate(R)}
    day = [t for t in ts if A0 <= t['tm'][0] < A1]; me = [s for s in slots if A0 <= s['t'] < A1 and (s['trip']['L'] if s.get('trip') else s['lines'][0]) == L]
    real = [sum(ori(t['st'], Ri) == o for t in day) for o in (1, -1)]; typed = [sum(ori(s['st'], Ri) == o for s in me) for o in (1, -1)]
    no = [dict(dep=hm(t['tm'][0]), fr=t['st'][0], to=t['st'][-1]) for t in sorted(day, key=lambda t: t['tm'][0]) if 'slot' not in t]
    rs, ty = collections.Counter(), collections.Counter()                   # departures per stop and direction
    for t in ts:
        for s, m in list(zip(t['st'], t['tm']))[:-1]:
            if A0 <= m < A1: rs[ori(t['st'], Ri), s] += 1
    for sl in slots:
        if L in sl['lines']:
            for i, s in enumerate(sl['st'][:-1]):
                if A0 <= tpos(sl, i) < A1: ty[ori(sl['st'], Ri), s] += 1
    thin = [dict(dir=o, stop=s, real=n, typed=ty[o, s]) for (o, s), n in rs.items() if ty[o, s] < n]
    out['lines'][L] = dict(real=real, typed=typed, frm=[R[0], R[-1]], noslot=no, thin=thin)
    tot.update(real=len(day), typed=len(me), without=len(no), empty=sum('trip' not in s for s in me))
    if not day and not me: continue
    log.append(f"{L}: real {real[0]}/{real[1]}, typed {typed[0]}/{typed[1]}" + (f"; no slot within 3 min: {', '.join(x['dep'] + ' ' + x['fr'] + ' - ' + x['to'] for x in no)}" if no else ''))
    by = collections.defaultdict(list)
    for x in thin: by[x['dir'], x['real'], x['typed']].append(x['stop'])
    log += [f"     THIN {'->' if o > 0 else '<-'} real {n} typed {k_}: {', '.join(ss)}" for (o, n, k_), ss in sorted(by.items())]
reach = collections.defaultdict(set)
town = lambda s: s.split(', ')[0]
for L, x in S.items():
    for y in x['sim']:
        G = y['legs']; n = len(G)
        for k, g in enumerate(G):
            if g['note'] == 'empty': continue
            st = list(g['stops']); m = (k + 1) % n
            while m != k and G[m]['note'] == 'through': st += G[m]['stops'][1:]; m = (m + 1) % n
            for i, s in enumerate(g['stops'][:-1]): reach[s] |= {town(z) for z in st[i + 1:]}
for L in OTHER:
    for t in T.get(L, []):
        st = [lib.AL(lib.nm(x)) for x in t['stops']]
        for i, s in enumerate(st[:-1]):
            if A0 <= t['times'][i] < A1: reach[s] |= {town(z) for z in st[i + 1:]}
grp = collections.OrderedDict()                                             # (line, stops, towns) -> the times at the first of the stops
for L, ts in TR.items():
    if L in OTHER: continue
    for t in sorted(ts, key=lambda t: t['tm'][0]):
        by = collections.OrderedDict()
        for i, s in enumerate(t['st'][:-1]):
            if A0 <= t['tm'][i] < A1:
                z = tuple(x for x in dict.fromkeys(map(town, t['st'][i + 1:])) if x not in reach[s] and x != town(s))
                if z: by.setdefault(z, []).append((s, hm(t['tm'][i])))
        for z, v in by.items(): grp.setdefault((L, tuple(dict.fromkeys(s for s, _ in v)), z), []).append(v[0][1])
lost = [dict(line=L, stops=list(st), towns=list(z), at=v) for (L, st, z), v in grp.items()]
out['lost'] = lost; out['total'] = dict(tot)
re_, ty_ = collections.Counter(), collections.Counter()                    # every number of the page together: departures per stop
for ts in (v for k, v in TR.items() if k not in OTHER):
    for t in ts:
        for s, m in list(zip(t['st'], t['tm']))[:-1]: re_[s] += A0 <= m < A1
for sl in slots:
    for i, s in enumerate(sl['st'][:-1]): ty_[s] += A0 <= tpos(sl, i) < A1
out['fewer'] = {s: [n, ty_[s]] for s, n in re_.items() if ty_[s] < n}; out['nstops'] = sum(n > 0 for n in re_.values())
log += ['', f"FEWER departures than in reality, all numbers together: {len(out['fewer'])} of {out['nstops']} stops"] + [f'  {s}: {b} instead of {a}' for s, (a, b) in out['fewer'].items()]
log += ['', 'LOST: ' + str(len(lost))] + [f"  {x['line']} {' '.join(x['at'])}: {', '.join(x['stops'])} -> {', '.join(x['towns'])}" for x in lost] + ['', 'total ' + str(dict(tot))]
os.makedirs(os.path.join(ROOT, 'page'), exist_ok=True); json.dump(out, open(os.path.join(ROOT, 'page', 'slots.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(os.path.join(ROOT, 'audit-slots.txt'), 'w', encoding='utf-8').write('\n'.join(log) + '\n'); print('slots:', dict(tot), 'lost directions', len(lost))

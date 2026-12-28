"""The line designs of the Třebíčsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed on 22 Dec 2026 by the rules for simplified cards (kb/rules/bus-sheets.md; timetable of Tue 12 Jan 2027): a line is one pair of ends in two rows, on a plain interval where 4 or
more trips run each way 12:00-20:00, else every 480 on the real minutes; the reasoning is in method-check-2026-12-22.md. The lines are in lines_1222.py, the checks in checks_1222.py.
R() is one row: ends, minute(s), the real trip whose road and running time it takes. J() joins two or three real trips one bus runs one after the other, P2() / PN() put the road of one row
together from pieces of real trips. two() is a line; its card sentence, bus count and times are worked out from the typed values, never written by hand. Stop names are found by substring among
the line's own stops, so a renamed stop stops the run. A trip is named by its number, or 'lic/number' where two licences of one line share trip numbers. Edit and rerun scripts/run.py."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}; CUR = None; COUNT = {}
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
def S(key, L=None):
    pool = sorted({s for t in T[L or CUR] for s in t['S']})
    if key in pool: return key
    short = lambda z: re.sub(r' (?:\(okres [^)]*\)|\[[A-Z]{2}\])', '', z); hit = [s for s in pool if short(s) == key] or [s for s in pool if key in s] or [s for s in pool if key in short(s)]      # the okres in brackets may be left out
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def trip(sp, L=None):
    L = L or CUR
    if isinstance(sp, str) and '/' in sp: lc, n = sp.split('/'); hit = [t for t in T[L] if t['lic'].endswith(lc) and t['sp'] == int(n)]
    else: hit = [t for t in T[L] if t['sp'] == int(sp)]
    assert len(hit) == 1, f'{L} trip {sp}: {len(hit)} trips'
    return hit[0]
def road(sp, fr, to, L=None):
    """the stops and minutes of a real trip between two of its stops (its first call at fr, its last at to)"""
    t = trip(sp, L); i = t['S'].index(fr); j = len(t['S']) - 1 - t['S'][::-1].index(to)
    assert i < j, (L or CUR, sp, fr, to); return t['S'][i:j + 1], t['times'][j] - t['times'][i]
def J(*sps, stand=0, cut=None):
    """the road of two or three trips one bus runs one after the other: all their stops, their running times (stand: minutes it waits between them; cut: the stop of the first trip where the row begins)"""
    st, rt = [], stand
    for x in sps:
        L, sp = x if isinstance(x, tuple) else (CUR, x); t = trip(sp, L); s = t['S']; rt += t['times'][-1] - t['times'][0]
        st += s[1:] if st and st[-1] == s[0] else s
    if cut:
        x = sps[0]; t = trip(x[1], x[0]) if isinstance(x, tuple) else trip(x); i = st.index(S(cut)); st, rt = st[i:], rt - (t['times'][i] - t['times'][0])
    return st, rt
def P2(a, fr, mid, b, to):
    """the road of trip a from fr to mid and of trip b from mid on: a real trip that ends short of the line's end, run on over the road another real trip takes"""
    x, y = road(a, S(fr), S(mid)), road(b, S(mid), S(to)); return x[0] + y[0][1:], x[1] + y[1]
def PN(fr, *q):
    """P2 for more pieces: PN(from, trip, to, trip, to, ...): each piece is the road of the real trip that runs there"""
    st, rt, a = [], 0, S(fr)
    for sp, b in zip(q[::2], q[1::2]): x = road(sp, a, S(b)); st += x[0][1:] if st else x[0]; rt += x[1]; a = S(b)
    return st, rt
def R(fr, to, at, by, lay=2, rt=None, L=None, **k):
    """one row: leaves fr at the minute(s) `at` ('14:20' or '13:10 15:25'); `by` = the real trip it follows, or J(...)"""
    f, o = S(fr, L), S(to, L); st, r = by if isinstance(by, tuple) else road(by, f, o, L); a, b = st.index(f), len(st) - 1 - st[::-1].index(o)
    assert a == 0 and b == len(st) - 1, (CUR, fr, to, st[0], st[-1])
    d = dict(fr=f, to=o, stops=st, rt=rt or r, lay=lay, **k)
    if at: d['at'] = at.split()
    else: d['untimed'] = True; d.pop('lay')
    if L: d['lines'] = [L]
    return d
def empty(fr, to, rt): return dict(fr=fr, to=to, untimed=True, stops=[fr, to], rt=rt, note='empty, no stops on the way')
def slots(g, P, a=720, b=1200): return [m for m in range(a, b) if any((m - lib.tmin(x)) % P == 0 for x in g['at'])]
def need(P, legs):
    rows = [dict(every=1, real=[0]) if g.get('untimed') else dict(every=P, real=sorted({lib.tmin(x) % P for x in g['at']})) for g in legs]
    if len({g['fr'] for g in legs}) == len(legs):
        tl = []
        for i, g in enumerate(legs):
            pv = legs[i - 1]; nx = legs[(i + 1) % len(legs)]
            tl.append((g['fr'], g['to'], [(r + pv['rt']) % P for r in rows[i - 1]['real']] if g.get('untimed') else rows[i]['real'], g['rt'], 0 if nx.get('untimed') else nx['lay']))
        try: return lib.buslib.slot_need(P, tl)[0]
        except ValueError: pass
    return lib.pattern_need(rows, [g['rt'] for g in legs], [0 if g.get('untimed') else g['lay'] for g in legs], 960)[0]
def isreal(g):
    """every minute of the row is a real departure from its first stop towards its last (or towards the end of that road)"""
    dep = set()
    for L in g.get('lines', [CUR]):
        for t in T[L]:
            if g['fr'] in t['S'][:-1]:
                i = t['S'].index(g['fr']); rest = t['S'][i + 1:]
                if len([s for s in rest if s in g['stops'][1:]]) >= min(2, len(rest)): dep.add(t['times'][i] % 480)
    return all(lib.tmin(x) % 480 in dep for x in g['at'])
def say(g, P):
    m = lib.tmin(g['at'][0])
    if P == 480: return ' and '.join([', '.join(g['at'][:-1]), g['at'][-1]] if len(g['at']) > 1 else g['at'])
    if 60 % P == 0: return ':%02d' % (m % P)
    x = [hm(v) for v in slots(g, P)]; return ', '.join(x[:3]) + ' …' if len(x) > 3 else ' and '.join([', '.join(x[:-1]), x[-1]] if len(x) > 1 else x)
def two(name, P, *legs, tail='', kind='bus'):
    """a Simutrans line and its card sentence: the interval, the buses, the ends with their minutes and running times"""
    # one bus takes the rows in their order, so each must begin where the one before ended (round to the first), and all must leave equally often
    assert all(a['to'] == b['fr'] for a, b in zip(legs, legs[1:] + legs[:1])), (name, 'the rows do not meet', [(g['fr'], g['to']) for g in legs])
    assert len({len(g['at']) for g in legs if g.get('at')}) == 1, (name, 'rows with unequal numbers of departures')
    n = need(P, legs); run = [g for g in legs if g.get('at')]; b = f"{n} {kind}{'' if n == 1 else 'es'}"
    w = f'Every {P}' + (', the real minutes' if P == 480 and all(isreal(g) for g in run) else '') + f', {b}: '
    if len(run) == 2 and len(legs) == 2 and run[0]['to'] == run[1]['fr'] and run[1]['to'] == run[0]['fr'] and run[0]['fr'] != run[0]['to']:
        w += f"{run[0]['fr']} {say(run[0], P)} → {run[0]['to']}, {run[0]['rt']} minutes; back {say(run[1], P)}, {run[1]['rt']} minutes."
    else:                                                 # a leg without a time that is no empty run: the bus runs straight on under another number
        part = []
        for i, g in enumerate(legs):
            if not g.get('at'): continue
            nx = legs[(i + 1) % len(legs)]; on = nx.get('untimed') and not str(nx.get('note', '')).startswith('empty')
            part.append(f"{g['fr']} {say(g, P)} → {g['to']}" + (f" → {nx['to']}, {g['rt'] + nx['rt']} minutes" if on else f", {g['rt']} minutes"))
        w += '; '.join(part) + '.'
    last = [CUR]
    for g in legs:
        if g.get('untimed') and 'lines' not in g: g['lines'] = list(last)
        last = g.get('lines', [CUR])
    return dict(name=name, every=P, legs=list(legs), why=w + (' ' + tail if tail else ''), window=['12:00', '20:00'])
def line(L, core, note, *sims, count=(), anchor=None):
    """count: the stretches (a, b) on which real and typed departures are compared in the method check"""
    for s in sims:                                       # every leg carries the number of a line whose trips call at both its ends, in its direction
        for g in s['legs']:
            if str(g.get('note', '')).startswith('empty'): continue
            for l in g.get('lines', [L]):
                if not any(g['fr'] in t['S'] and g['to'] in t['S'][t['S'].index(g['fr']) + 1:] for t in T[l]): print('  joined road:', s['name'], g['fr'], '->', g['to'])
    LINES[L] = dict(core=[S(x) for x in core], note=note, sim=list(sims)); COUNT[L] = [[S(a), S(b)] for a, b in count]

TA, TZ, TU = 'Třebíč, autobusové nádraží', 'Třebíč, železniční stanice', 'Třebíč, u autobusového nádraží'
MB, JE, JA = 'Moravské Budějovice, autobusové nádraží', 'Jemnice, autobusové nádraží', 'Jaroměřice nad Rokytnou, autobusové nádraží'
HR, NO, NK = 'Hrotovice, autobusové nádraží', 'Náměšť nad Oslavou, autobusové nádraží', 'Náměšť nad Oslavou, Kamenný most'
VB, VP, EDU, JI = 'Velká Bíteš, náměstí', 'Velká Bíteš, PBS', 'Dukovany, EDU', 'Kožichovice, Jitona'
ZR, PV, HA, NH, UH, KN = ('Třebíč, Za Rybníkem', 'Třebíč, Poliklinika Vltavínská', 'Třebíč, Hotel Atom', 'Třebíč, Na Holečku', 'Třebíč, U Hřbitova', 'Třebíč, Karlovo náměstí')
exec(open(os.path.join(ROOT, 'authoring', 'lines_1222.py'), encoding='utf-8').read())
exec(open(os.path.join(ROOT, 'authoring', 'checks_1222.py'), encoding='utf-8').read())
c.update(lines=LINES, unmodelled=UNMODELLED, coverage_exceptions=COVERAGE, owner_checks=CHECKS, network_state=STATE)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(COUNT, open(os.path.join(ROOT, 'data', 'derived', 'count_stretches.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(1 for x in LINES.values() for s in x['sim'] for g in s['legs'] if g.get('at')),
      'buses:', sum(need(s['every'], s['legs']) for x in LINES.values() for s in x['sim']))

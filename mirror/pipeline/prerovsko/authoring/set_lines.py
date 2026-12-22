"""The line designs of the Přerovsko sheet: config.json -> lines (authoring/lines_town.py and lines_regional.py; the other texts: set_texts.py).
Plain lines by the rules of 22 Dec 2026 (kb/rules/bus-sheets.md, "Simplified cards"): one pair of ends, two rows, an interval where 4 or more
trips run each way, the real minutes every 480 for three or fewer and for school and factory trips. The reasoning, line by line, is in
method-check-2026-12-22.md (authoring/write_method_check.py). Timetable of Tue 15 Dec 2026.
two() writes a line and its card text from the numbers typed here; the bus count n is checked against 05_schedule by scripts/text_check.py.
Stop names are found by substring among the line's own stops, so a renamed stop stops the run. Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}; CUR = None; COUNT = {}
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
tm = lib.tmin
def S(key, L=None):
    pool = sorted({s for t in T[L or CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def trip(sp, L=None):
    hit = [t for t in T[L or CUR] if t['sp'] == sp]; assert len(hit) == 1, (L or CUR, sp, len(hit)); return hit[0]
def road(sp, fr, to, L=None, pre=(), plus=(), at=None):
    """the stops and the running time of one real trip, fr to to; pre / plus = (stop, minutes) run before its first / after its last stop"""
    t = trip(sp, L); st, ti = list(t['S']), list(t['times'])
    for s, m in reversed(pre): st.insert(0, S(s, L)); ti.insert(0, ti[0] - m)
    for s, m in plus: st.append(S(s, L)); ti.append(ti[-1] + m)
    f, o = S(fr, L), S(to, L); i = st.index(f); j = len(st) - 1 - st[::-1].index(o); assert i < j, (CUR, sp, f, o)
    return st[i:j + 1], ti[j] - ti[i], {s: m - ti[i] for s, m in reversed(list(zip(st, ti)))}
def row(fr, to, at, sp, rt=None, L=None, knot=None, core_to=None, lay=2, pre=(), plus=(), ins=(), segs=(), only=None, **k):
    """one row: at = the minutes the bus leaves fr; stops and running time of the real trip sp. knot / core_to: the stops between which the
    real trips are read, where some start later or end earlier on the road (the slot stays the departure at fr)."""
    if only:                                             # the road of another page's line, stop by stop with its minutes (its trips are not read here)
        st, r, off = [s for s, _ in only], only[-1][1], dict(only)
    elif segs:                                           # the road of several real trips one after the other: (trip, from, to)
        st, r, off = [], 0, {}
        for q, a, b in segs:
            s1, r1, o1 = road(q, a, b, L); off.update({z: r + m for z, m in o1.items() if z not in off}); st += s1 if not st else s1[1:]; r += r1
    else: st, r, off = road(sp, fr, to, L, pre, plus)
    for a, z in ins: st.insert(st.index(S(a, L)) + 1, S(z, L))          # a stop the bus passes on this road and other real trips call at
    at = [at] if isinstance(at, str) else list(at); assert len(at) <= 8 and st[0] == S(fr, L) and st[-1] == S(to, L), (CUR, fr, to, st[0], st[-1])
    d = dict(fr=S(fr, L), to=S(to, L), stops=st, rt=rt or r, lay=lay, **k)
    if L and L != CUR: d['lines'] = [L]
    if core_to: d['core_to'] = S(core_to, L)
    if knot:
        kn = S(knot, L); d.update(knot=kn, knot_rt=off[kn], knot_at=[hm(tm(x) + off[kn]) for x in at])
    else: d['at'] = at
    return d
def on(fr, to, sp, L, note):
    """a leg the bus runs straight on into under another number: no time where the number changes"""
    st, r, _ = road(sp, fr, to, L); return dict(fr=S(fr, L), to=S(to, L), stops=st, rt=r, lines=[L], untimed=True, board=True, note=note)
SHORT = {'Přerov, autobusové nádraží': 'Přerov bus station', 'Hranice, autobusová stanice': 'Hranice bus station', 'Lipník nad Bečvou, autobusová stanice': 'Lipník bus station',
         'Lipník nad Bečvou, železniční stanice': 'Lipník railway station', 'Kojetín, železniční stanice': 'Kojetín railway station', 'Prostějov, autobusová stanice': 'Prostějov bus station',
         'Olomouc, hlavní nádraží': 'Olomouc main station', 'Opava, Východní nádraží': 'Opava východ station', 'Odry, autobusová stanice': 'Odry bus station',
         'Bystřice pod Hostýnem, autobusová stanice': 'Bystřice pod Hostýnem bus station', 'Velký Újezd, autobusová stanice': 'Velký Újezd bus station', 'Všechovice, autobusová stanice': 'Všechovice bus station',
         'Polom, rozcestí k železniční stanici': 'Polom, the turn to the railway station'}
def nice(s, town=()):
    """a stop as the card text names it"""
    if s in SHORT: return SHORT[s]
    p = s.split(', '); p = [{'náves': 'village green', 'náměstí': 'square', 'točna': 'turning loop'}.get(x, x) for x in p]
    if p[0] in town: p = p[1:]
    return ', '.join(p)
def times(P, at):
    """the slots as the card says them: :MM for intervals dividing 60, the typed times every 480, else the clock times of 12:00-20:00"""
    if P == 480: x = [hm(tm(a)) for a in at]; return x[0] if len(x) == 1 else ', '.join(x[:-1]) + ' and ' + x[-1]
    if 60 % P == 0: x = [':%02d' % (tm(a) % 60 + k) if tm(a) % 60 + k < 60 else ':%02d' % (tm(a) % 60 + k - 60) for a in at for k in range(0, 60, P)]
    else: x = [hm(t) for t in range(720, 1200) if any((t - tm(a)) % P == 0 for a in at)]
    x = sorted(set(x), key=lambda v: int(v.replace(':', '') or 0)); return x[0] if len(x) == 1 else ', '.join(x[:-1]) + ' and ' + x[-1]
TOWN = {}
def two(name, every, n, a, b, more='', n1=None, n2=None):
    """a line there and back: its two rows and the card's sentence. n = buses (checked after the run)"""
    tw = TOWN.get(CUR, ()); A, B = n1 or nice(a['fr'], tw), n2 or nice(a['to'], tw)
    ta = times(every, [hm(tm(x) - a.get('knot_rt', 0)) for x in a.get('knot_at') or a['at']]); tb = times(every, [hm(tm(x) - b.get('knot_rt', 0)) for x in b.get('knot_at') or b['at']])
    bus = f"{n} bus" + ('es' if n > 1 else '')
    d = dict(name=name, every=every, legs=[a, b], why=f"Every {every}, {bus}: {A} {ta} → {B}, {a['rt']} minutes; back {tb}, {b['rt']} minutes." + (' ' + more if more else ''))
    COUNT[CUR, name] = n; return d
def sim(name, every, n, why, *legs): COUNT[CUR, name] = n; return dict(name=name, every=every, legs=list(legs), why=why)
def line(L, core, note, *sims):
    LINES[L] = dict(core=[S(x, L) for x in core], note=note, sim=list(sims))

PAN, HAS, LAS, LZS = 'Přerov, autobusové nádraží', 'Hranice, autobusová stanice', 'Lipník nad Bečvou, autobusová stanice', 'Lipník nad Bečvou, železniční stanice'
exec(open(os.path.join(ROOT, 'authoring', 'lines_town.py'), encoding='utf-8').read())
exec(open(os.path.join(ROOT, 'authoring', 'lines_regional.py'), encoding='utf-8').read())
c['lines'] = LINES
json.dump(COUNT_ := {f'{L}|{n}': v for (L, n), v in COUNT.items()}, open(os.path.join(ROOT, 'data', 'derived', 'counts.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
sys.path.insert(0, os.path.join(PIPE, 'audit')); from history import clean_config; clean_config(c)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']), 'buses:', sum(COUNT.values()))

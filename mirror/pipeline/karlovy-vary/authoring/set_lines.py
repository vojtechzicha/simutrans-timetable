"""The line designs of the Karlovy Vary city page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed 28 Dec 2026 on the timetable of Tue 12 Jan 2027 by the big-city rules: each line at its own busiest two hours of 13:00-18:00 (15:00-17:00 where that is within one departure), plus its own stops; both ends
at one rate, every terminus a loop. The city runs every 24 minutes in the afternoon, so the lines do too; where the departures of a line go to three ends in turn, each end has one bus every 72.
go() types one row: the stops and the running time of one real trip, the slowest of the window on its commonest road. The reasoning is in method-check-2026-12-28.md, the texts in authoring/texts.py.
Stops are found by a part of their name among the line's own stops, so a renamed stop stops the run. Edit and rerun scripts/run.py --audits."""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib, re
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}; CUR = None; WIN = None
DAY = ('12:00', '20:00'); PEAK = ('15:00', '17:00'); EARLY = ('14:00', '16:00')
lic = lambda n: '425%03d' % int(n)
bare = lambda s: re.sub(r' \[[A-Z]{2}\]', '', s)          # a stop is found without its okres code
def S(key, L=None):
    """the full name of a stop of the line from its end or a part of it"""
    pool = sorted({s for t in T[L or CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if bare(s) == bare(key)] or [s for s in pool if s.endswith(', ' + key)] or [s for s in pool if key in s]
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def go(fr, to, at=None, W=None, via=(), notvia=(), L=None, **k):
    """a row: the stops and the running time of one real trip fr -> to, the slowest of the window on its commonest road. L: the bus is numbered L on it.
    No `at`: the bus runs straight on with its passengers and gets no time there"""
    l = lic(L) if L else CUR; f, t_ = S(fr, l), S(to, l); v, nv = [S(x, l) for x in via], [S(x, l) for x in notvia]; w = tuple(lib.tmin(x) for x in (W or WIN)); q = []
    for t in T[l]:
        if f not in t['S'] or any(x not in t['S'] for x in v) or any(x in t['S'] for x in nv): continue
        i = t['S'].index(f)
        if t_ not in t['S'][i + 1:]: continue
        j = t['S'].index(t_, i + 1)
        if w[0] <= t['times'][i] < w[1]: q.append((tuple(t['S'][i:j + 1]), t['times'][j] - t['times'][i], t['sp']))
    assert q, (l, fr, to, 'no real trip in the window', w)
    road = collections.Counter(s for s, *_ in q).most_common(1)[0][0]; rt, sp = max((r, -n) for s, r, n in q if s == road)
    d = dict(fr=f, to=t_, stops=list(road), rt=rt, src=f'{l}/{-sp}')
    if at is None: d.update(untimed=True, board=True, note=f'numbered {int(l[3:])} from here, the passengers stay on')
    else: d['at'] = at if isinstance(at, list) else [at]
    if v: d['via'] = v
    if nv: d['notvia'] = nv
    if L: d['lines'] = [l]
    d.update(k); return d
def sim(name, every, *legs, W=None): return dict(name=name, every=every, legs=list(legs), why='', window=list(W or WIN))
def line(n, core, *sims):
    LINES[lic(n)] = dict(core=[S(x) for x in core], note='', sim=list(sims), anchor=lib.hm(lib.tmin(WIN[0]) + 30))
def begin(n, W=PEAK):
    global CUR, WIN
    CUR = lic(n); WIN = W
def on(n, other): LINES[lic(n)] = dict(core=[], note=f'On the card of {other}.', sim=[])

TR = 'Tržnice'
# ------------------------------------------------------------------------------------------------ 1 (and the tail of 16)
begin(1, ('14:00', '17:00')); L3, GL, TA, TAR, JE, PV = 'Lázně III', 'Jenišov, Globus', 'Tašovice', 'Tašovice rozcestí', 'Jenišov', 'Jenišov, Pod Vrchem'
line(1, [L3, TR, 'Krajský úřad', GL],
 sim('1 + 16', 72, go(L3, GL, '14:01', notvia=[TA, JE]), go(GL, PV, L=16), go(PV, GL, '14:37', L=16), go(GL, L3, notvia=[TA, JE], L=1)),
 sim('1 Tašovice', 72, go(L3, GL, '14:25', via=[TA]), go(GL, L3, '15:04', via=[TA])),
 sim('1 Jenišov', 72, go(L3, JE, '14:49'), go(JE, L3, '15:24')))
# ------------------------------------------------------------------------------------------------ 2
begin(2); DN, OC = 'Divadelní náměstí', 'OC Varyáda'
line(2, [DN, TR, OC], sim('2', 24, go(DN, OC, 13), go(OC, DN, 5)))
# ------------------------------------------------------------------------------------------------ 3 and 15, every 12 minutes between Lidická, Tržnice and Stará Role
SK, SR, LD = 'Stará Kysibelská', 'Stará Role', 'Lidická'
begin(3, EARLY); line(3, [SK, TR, SR], sim('3', 24, go(SK, SR, 6), go(SR, SK, 14)))
begin(15, EARLY); line(15, [LD, TR, SR], sim('15', 24, go(LD, SR, 20), go(SR, LD, 3)))
# ------------------------------------------------------------------------------------------------ 4
begin(4, ('15:00', '18:30')); KZ = 'Křižíkova'
line(4, [L3, TR, KZ], sim('4', 60, go(L3, KZ, 30), go(KZ, L3, 7)))
# ------------------------------------------------------------------------------------------------ 5 and 19
begin(5, EARLY); BO, SE = 'Bohatice', 'Sedlec'
line(5, [BO, TR, SE], sim('5', 24, go(BO, SE, 13), go(SE, BO, 13)))
begin(19, ('14:00', '16:00')); GA, UK, PO = 'Garáže MHD', 'Otovice, u Kovárny', 'Otovice, pošta'
line(19, [GA, TR, 'Otovice, pošta'],
 sim('19', 24, go(GA, UK, 0, W=('13:30', '15:00')), go(UK, GA, 22, W=('13:30', '15:00'), lay=1)),
 # one bus: the 18:07 by Sedlec with the running time of the day (21 minutes; in the evening 19), back to Tržnice, then the only trip by Dubová (6:42) and straight back
 sim('19 Sedlec', 480, go(GA, UK, '18:07', W=('11:00', '12:00'), via=['Otovice, SÚS']), go(UK, TR, '18:30', W=('13:30', '15:00'), lay=2), go(TR, PO, '14:42', W=('6:30', '7:00'), via=['Dubová']), go(PO, GA, '14:56', lay=2), W=DAY))
# ------------------------------------------------------------------------------------------------ 6 and 10, every 24 minutes together
DO = 'Doubí'
begin(6); line(6, [SK, TR, DO], sim('6', 72, go(SK, DO, ['14:57', '15:21'], notvia=['MATTONI Arena - parkoviště']), go(DO, SK, ['15:26', '15:50'])))
begin(10, ('14:00', '17:30')); line(10, [SK, TR, 'Krajský úřad', DO], sim('10', 72, go(SK, DO, '15:45'), go(DO, SK, '16:15', via=['Kapitána Jaroše', 'Šumavská'])))
# ------------------------------------------------------------------------------------------------ 7, 8, 9
begin(7, DAY); BS = 'restaurace Slunce'
line(7, [TR, 'Richmond', BS], sim('7', 480, go(TR, BS, ['12:25', '15:00']), go(BS, TR, ['13:05', '15:18'])))
begin(8, ('13:30', '18:30')); LE, MO = 'Letiště', 'Motýlek'
line(8, [TR, 'Hůrky', LE], sim('8', 120, go(TR, LE, '15:38'), go(LE, TR, '16:04', lay=1), go(TR, MO, '16:50', notvia=[LE]), go(MO, TR, '17:08', notvia=[LE], lay=1)))
begin(9, ('15:00', '18:00')); CA = 'Čankov'
line(9, [TR, SR, CA], sim('9', 60, go(TR, CA, 37), go(CA, TR, 0)))
# ------------------------------------------------------------------------------------------------ 12
begin(12); TE, CK = 'Karlovy Vary, terminál', 'Čankovská'
line(12, [TE, TR, CK], sim('12', 24, go(TE, CK, 9), go(CK, TE, 0)))
# ------------------------------------------------------------------------------------------------ 13 and 11
begin(13, EARLY); IM, SS, LT, HN = 'Lanovka Imperial', 'Stará Role, sídliště', 'Letná - Dykova', 'Horní nádraží'
line(13, [IM, TR, SS],
 sim('13', 72, go(IM, SS, '14:56', notvia=[LT]), go(SS, IM, '15:28', notvia=[LT])),
 sim('13 Letná', 72, go(IM, LT, '14:32'), go(LT, IM, '15:03')),
 sim('13 + 11', 72, go(SS, HN, '14:40', notvia=[LT]), go(HN, DN, L=11), go(DN, IM, '15:13', L=11), go(IM, SS, notvia=[LT], L=13)))
on(11, 13)
# ------------------------------------------------------------------------------------------------ 16, 22
begin(16, DAY); HO = 'Hory, restaurace'
line(16, [TR, 'Doubí', HO],
 sim('16', 480, go(TR, HO, '14:00', notvia=[PV]), go(HO, TR, '7:16', W=('7:00', '8:00'))))
begin(22, ('14:30', '17:30'))
line(22, [TR, 'Shopland', HO], sim('22', 60, go(TR, HO, 47, notvia=[JE]), go(HO, TR, 15)))
# ------------------------------------------------------------------------------------------------ 17, 21
begin(17, ('14:00', '17:00')); DA = 'Dalovice'
line(17, [TE, TR, DA], sim('17', 40, go(TE, DA, '15:04'), go(DA, TE, '15:26')))
begin(21, DAY); HD = 'Hřbitov Drahovice'
line(21, [TR, HD], sim('21', 480, go(TR, HD, '13:38'), go(HD, TR, '14:03')))

UNMOD = {}; EXC = {}; CHECKS = []; STATE = []; F = os.path.join(ROOT, 'authoring', 'texts.py')
exec(open(F, encoding='utf-8').read())     # the texts: TEXT, CHECKS, EXC, UNMOD, STATE
for L, x in LINES.items():
    if not x['sim']: continue
    x['note'], w = TEXT[str(int(L[3:]))]; assert len(w) == len(x['sim']), (L, len(w))
    for z, y in zip(x['sim'], w): z['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

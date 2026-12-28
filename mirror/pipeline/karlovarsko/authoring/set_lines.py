"""The line designs of the Karlovarsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 28 Dec 2026 for the timetable of Tue 12 Jan 2027 as plain lines there and back: two rows for one pair of ends, an interval where 4 or more trips run each way 12:00-20:00, the real
minutes every 480 where 3 or fewer do. The reasoning is in method-check-2026-12-28.md, every run-on in through-links.tsv, the texts in authoring/texts.py.
row() types one row: its road is one real trip (a trip number), or real trips joined end to end [(trip, from, to), ...]; a trip of another line is (line, trip, from, to). Stops are found by a part of their
name among the line's own stops, so a renamed stop stops the run. Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib, re
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}; CUR = None
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
ALL = sorted({s for tr in T.values() for t in tr for s in t['S']})
bare = lambda s: re.sub(r' \[[A-Z]{2}\]', '', s)          # a stop is found without its okres code
def S(key, L=None):
    """the full name of a stop from a part of it, among the stops of the line; a full name of another line passes"""
    pool = sorted({s for t in T[L or CUR] for s in t['S']})
    if key in pool or key in ALL: return key
    hit = [s for s in pool if bare(s) == bare(key)] or [s for s in pool if key in s]
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def trip(sp, L=None):
    """one real trip: its number, or 'licence/number' where the line has two licences"""
    lic, _, n = str(sp).rpartition('/'); hit = [t for t in T[L or CUR] if t['sp'] == int(n) and (not lic or t['lic'] == lic)]
    assert len(hit) == 1, f'{L or CUR} trip {sp}: {len(hit)} trips'
    return hit[0]
def part(sp, a, b, L=None):
    """the stops of a real trip from a (first call) to b (last call) and the minutes to each"""
    t = trip(sp, L); a, b = S(a, L), S(b, L); i = t['S'].index(a); j = len(t['S']) - 1 - t['S'][::-1].index(b) if b in t['S'] else -1
    assert j > i, (L or CUR, sp, a, b, t['S'])
    return t['S'][i:j + 1], [m - t['times'][i] for m in t['times'][i:j + 1]]
def road(path, fr, to, L=None):
    if isinstance(path, tuple): path = [(path[0], path[1], fr, to)]          # a whole trip of another line
    if not isinstance(path, list): path = [(path, fr, to)]
    st, tm, src = [], [0], []
    for p in path:
        if p[0] == 'stand': tm[-1] += p[1]; src.append(f'{p[1]} min stand'); continue          # the real bus waits there between the two pieces of the trip
        if p[0] == '+': st = st + [S(p[1], L)]; tm = tm + [tm[-1] + p[2]]; src.append(f'{p[2]} min to {p[1]}'); continue     # a spur of 300 to 400 m between a village and its turning
        l, q = (p[0], p[1:]) if len(p) == 4 else (L, p)
        s, m = part(*q, L=l); assert not st or s[0] == st[-1], (st[-1], s[0])
        tm = tm + [tm[-1] + x for x in m[1:]]; st = st + s[1:] if st else s; src.append(f'{l or CUR}/{q[0]}')
    return st, tm, src
def row(fr, to, at, path, knot=None, lay=2, lines=None, L=None, **k):
    """one timed row: leaves fr at the clock time(s) at (or passes the stop knot then), on the road and with the running time of path. lay = the shortest turn before it; tp = a timing point on the way"""
    st, tm, src = road(path, fr, to, L); at = at if isinstance(at, list) else [at]; assert len(at) <= 8
    d = dict(fr=st[0], to=st[-1], stops=st, rt=tm[-1], lay=lay, src=' + '.join(src))
    if knot: kn = S(knot, L); d.update(knot=kn, knot_at=at, knot_rt=tm[st.index(kn)])
    else: d['at'] = at
    if lines or L: d['lines'] = lines or [L]
    for x in ('core_to',):
        if x in k: k[x] = S(k[x], L)
    d.update(k); return d
def on(L, fr, to, path):
    """the bus runs straight on as line L with its passengers ("pokračuje na lince" in the timetable): the stop where the number changes gets no time"""
    st, tm, src = road(path, fr, to, L)
    return dict(fr=st[0], to=st[-1], stops=st, rt=tm[-1], lines=[L], untimed=True, board=True, note=f'numbered {L} from here, the passengers stay on', src=src[0])
def back(fr, to, rt, note='empty, no stops on the way'):
    """an untimed row: the bus goes to where its next trip starts"""
    a, b = S(fr), S(to); return dict(fr=a, to=b, stops=[a, b], rt=rt, note=note, untimed=True, empty=True)
DAY = ['12:00', '20:00']                                 # the window of a row with the real minutes: the whole afternoon
def sim(name, every, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=''); w = window or (DAY if every == 480 else None)
    if w: d['window'] = w
    return d
def line(L, core, *sims, anchor=None):
    assert L not in LINES, L
    LINES[L] = dict(core=[S(x) for x in core], note='', sim=list(sims), **({'anchor': anchor} if anchor else {}))

TR = 'Karlovy Vary, terminál'
# ------------------------------------------------------------------------------------------------ Karlovy Vary – Chodov – Kraslice
CUR = '222'; CS = 'Chodov, sídliště'
line(CUR, [TR, 'Mírová', CS],
 sim('222', 240, row(TR, CS, ['12:00', '12:30', '13:15', '13:45', '14:30', '15:30'], 728), row(CS, TR, ['12:00', '12:30', '13:00', '13:45', '14:30', '15:00'], 731)))
CUR = '202'; KR, VK, CA, VJ = 'Kraslice, autobusová stanice', 'Vřesová, kombinát', 'Chodov, aut', 'Vintířov, velkolom Jiří'
line(CUR, [KR, 'Jindřichovice', VK, CS, CA],
 sim('202 + 222', 480, row(TR, KR, '15:00', [('222', 102, TR, CS), ('202', 102, CS, KR)], lines=['222', '202']), row(KR, TR, '17:00', [('202', 109, KR, CS), ('222', 109, CS, TR)], lines=['202', '222'])),
 sim('202 + 222 Vintířov', 480, row(TR, KR, '12:55', [('222', 4, TR, CS), ('202', 4, CS, KR)], lines=['222', '202']), row(KR, TR, '16:35', [('202', 9, KR, CA), ('222', 9, CA, TR)], lines=['202', '222']),
     row(TR, KR, '18:00', [('222', 12, TR, CA), ('202', 12, CA, KR)], lines=['222', '202']), back(KR, TR, 60)),
 sim('202 Vintířov', 480, row(KR, VJ, '12:45', 5), row(VJ, KR, '14:28', 6)),
 sim('202 + 222 Vřesová', 480, row(TR, VK, '14:15', [('222', 8, TR, CS), ('202', 8, CS, VK)], lines=['222', '202']), row(VK, TR, '15:10', [('202', 7, VK, CS), ('222', 7, CS, TR)], lines=['202', '222'])))
# ------------------------------------------------------------------------------------------------ Nejdek, Nová Role
CUR = '300'; NA, MR, NI = 'Nejdek, autobusová stanice', 'Nová Role, Mezirolí, rozcestí', 'Děpoltovice, Nivy'
line(CUR, [TR, MR, 'Děpoltovice, U Stöhrů', NA],
 sim('300', 80, row(TR, NA, '13:40', 24), row(NA, TR, '14:20', 33)),
 sim('300 Otovice', 120, row(TR, NA, '14:30', 22), row(NA, TR, '15:12', 31)),
 sim('300 Smolné Pece', 480, row(TR, NA, '14:50', 30), row(NA, TR, '13:45', 27)))
CUR = '306'; NS, UP = 'Nová Role, sídliště', 'Nová Role, u přejezdu'
line(CUR, [TR, MR, NS, CA],
 sim('306', 80, row(TR, CA, '13:15', 33), row(CA, TR, '13:58', 108)),
 sim('306 Jimlíkov', 80, row(TR, CA, '14:05', 773, core_to=NS), row(CA, TR, '14:42', [(2, CA, UP), (108, UP, TR)], core_to=MR)))
CUR = '301'; NSI = 'Nejdek, sídliště'
line(CUR, [NSI, NA, 'Tatrovice', VK, CA, VJ],
 sim('301', 480, row(NSI, CA, ['12:40', '14:20'], 11), row(CA, NSI, ['13:10', '15:00'], [(16, CA, NA), (14, NA, NSI)], lay=0)),
 sim('301 Vintířov', 480, row(NSI, VJ, ['13:30', '16:55'], 13), row(VJ, NSI, ['14:15', '18:15'], 14)))
CUR = '303'
line(CUR, [NA, 'Nové Hamry, u kostela'], sim('303', 480, row(NA, NA, ['13:00', '14:50', '16:15'], 11)))
CUR = '304'; ON, NM = 'Ostrov, náměstí', 'Nejdek, METALIS'
line(CUR, [ON, 'Hroznětín, náměstí', 'Děpoltovice, horní statek', NA, NM],
 sim('304', 480, row(ON, NM, ['13:00', '14:05', '15:35'], 8), row(NM, ON, ['12:10', '13:00', '14:30'], 101)))
CUR = '307'; MN = 'Merklín, nádraží'
line(CUR, [ON, 'Hroznětín, náměstí', MN, 'Děpoltovice, U Stöhrů', NS, CA, VK],
 sim('307', 80, row(ON, VK, '13:15', 21, core_to=CA), row(VK, ON, '14:48', 24, core_to=NS)))
# ------------------------------------------------------------------------------------------------ Karlovy Vary – Ostrov – Jáchymov and the mountains
CUR = '308'; JR, BD, US, OZ = 'Jáchymov, radnice', 'Boží Dar, celnice', 'Jáchymov, Mariánská, ÚSP', 'Ostrov, Zámek'
line(CUR, [TR, 'Sadov', OZ, ON, JR, BD, US],
 sim('308', 80, row(TR, ON, '13:15', 349), row(ON, TR, '13:55', 354)),
 sim('308 Boží Dar', 90, row(TR, BD, '13:32', 19), row(BD, TR, '14:00', 14)),
 sim('308 Mariánská', 240, row(TR, US, '13:45', 17), row(US, TR, '15:10', 16)))
CUR = '309'; PO, AB = 'Potůčky, paneláky', 'Abertamy, náměstí'
line(CUR, [TR, 'Dalovice, náměstí', OZ, ON, JR, AB, 'Horní Blatná, náměstí', PO],
 sim('309', 60, row(TR, JR, '14:05', 217), row(JR, TR, '14:50', 232)),
 sim('309 Ostrov', 60, row(TR, ON, '14:20', 359), row(ON, TR, '14:47', 356)),
 sim('309 Potůčky', 120, row(TR, PO, '14:48', 19), row(PO, TR, '14:22', 20)),
 sim('309 Ostrov – Potůčky', 480, row(OZ, PO, '14:00', 13), row(PO, TR, '15:05', 20), back(TR, OZ, 15)))
CUR = '310'; HN = 'Hroznětín, náměstí'
line(CUR, [TR, 'Otovice, pošta', HN, 'Merklín, náves', 'Pernink, škola', AB],
 sim('310', 120, row(TR, AB, '14:44', 17), row(AB, TR, '15:47', 20)),
 sim('310 Hroznětín', 480, row(TR, HN, '13:43', 13), row(HN, TR, '14:20', 16), row(TR, HN, '14:48', 15), row(HN, TR, '15:25', 18)))
# ------------------------------------------------------------------------------------------------ Dalovice, Sadov, Stráň, Pulovice
CUR = '312'; ST, PU = 'Sadov, Stráň', 'Šemnice, Pulovice'; OP = 'Otovice, pošta'
line(CUR, [TR, 'Dalovice, náměstí', 'Sadov, Bor, škola', ST, PU],
 sim('312', 480, row(TR, ST, ['13:15', '16:45'], 5), row(ST, TR, ['13:50', '17:20'], 10)))
CUR = '311'
line(CUR, [OP, 'Sadov, škola', 'Hájek', ST, TR],
 sim('311 + 312', 480, row(OP, TR, '14:12', 2), row(TR, PU, '15:15', ('312', 11), lines=['312']), row(PU, TR, '16:05', ('312', 16), lines=['312']), dict(fr=TR, to=OP, stops=[TR, OP], rt=15, note='empty, no stops on the way', untimed=True, empty=True)))
# ------------------------------------------------------------------------------------------------ the Ohře valley
CUR = '313'; JS, SM, KY = 'Vojkovice, Jakubov, škola', 'Šemnice, most', 'Kyselka'
line(CUR, [TR, 'Šemnice, Dubina', 'Kyselka', 'Velichov', JS],
 sim('313', 120, row(TR, JS, '15:15', 19), row(JS, TR, '16:10', 24)),
 sim('313 Šemnice', 480, row(JS, SM, '12:52', [(24, JS, KY), (18, KY, SM)]), row(SM, JS, '13:20', [(15, SM, KY), (19, KY, JS)]), row(JS, TR, '14:24', 22), row(TR, JS, '15:45', 21)))
CUR = '314'; LC = 'Doupovské Hradiště, Lučiny'
line(CUR, [ON, 'Velichov', 'Kyselka', LC], sim('314', 90, row(ON, LC, '13:55', 13, core_to='Velichov'), row(LC, ON, '14:45', 18)))
CUR = '315'; PK = 'Perštejn, kino'
line(CUR, [ON, 'Krásný Les', 'Stráž nad Ohří', PK], sim('315', 90, row(ON, PK, '14:20', 11), row(PK, ON, '13:35', 14)))
# ------------------------------------------------------------------------------------------------ Bochov, Žlutice, Valeč
CUR = '401'; BN, ZS, ZH, HT = 'Bochov, náměstí', 'Žlutice, železniční stanice', 'Žlutice, hostinec Zlaté hrábě', 'Stružná, Horní Tašovice'
line(CUR, [TR, 'Stružná, obec', BN, 'Verušičky, Hvězda', ZS],
 sim('401', 120, row(TR, ZS, '14:00', [(19, TR, HT), (25, HT, ZS)]), row(ZS, TR, '15:00', 20)),
 sim('401 Bražec', 120, row(TR, ZS, '15:00', 21), row(ZS, TR, '14:00', 24)),
 sim('401 Čichalov', 480, row(ZS, BN, '12:45', 22), back(BN, ZS, 20)))
CUR = '402'; VA, HR, VL = 'Valeč', 'Hradiště, Radošov', 'Verušičky, Luka'
line(CUR, [BN, 'Verušičky, Albeřice', HR, VA],
 sim('402 + 403', 480, row(BN, VA, ['13:05', '14:40'], 11), row(VA, ZS, ['13:46', '15:20'], ('403', 14), lines=['403'], lay=1), dict(fr=ZS, to=BN, stops=[ZS, BN], rt=20, note='empty, no stops on the way', untimed=True, empty=True)),
 sim('402 Radošov', 480, row(BN, BN, '12:15', [(15, BN, VA), ('stand', 2), (4, VA, VL), (10, VL, BN)]), row(BN, BN, '15:20', [(13, BN, HR), ('stand', 4), (12, HR, BN)]), row(BN, VA, '18:05', 15), row(VA, BN, '18:50', 14)))          # the six trips of ZEPRA, one bus
CUR = '403'; LU, BO = 'Lubenec, Karlovarská', 'Vrbice, Bošov'
line(CUR, [ZS, 'Chyše, náměstí', LU, 'Vrbice, Bošov', VA],
 sim('403', 480, row(ZS, VA, '13:35', 11), row(VA, ZS, '14:20', 10), row(ZS, LU, '15:30', [(15, ZS, VA), ('stand', 1), (16, VA, LU)]), row(LU, BO, '16:50', [(17, LU, VA), (20, VA, BO)], lay=0), row(BO, ZH, '17:25', 22, tp=True)))
CUR = '413'
TY = 'Verušičky, Týniště, rozcestí'
line(CUR, [ZS, 'Verušičky, Albeřice', VA], sim('413', 120, row(ZS, VA, '15:45', [(5, ZS, TY), (2, TY, TY), (5, TY, VA)]), row(VA, ZS, '14:55', 4)))
CUR = '404'
line(CUR, [ZS, 'Pšov, Kobylé', 'Pšov, Novosedly'], sim('404', 480, row(ZS, ZS, ['15:15', '16:05', '18:00'], 6)))
CUR = '353'; ME = 'Manětín, náměstí'
line(CUR, [ME, 'Pšov, Novosedly', ZS], sim('353', 480, row(ME, ZS, '15:14', 3), row(ZS, ME, '16:42', 4)))
CUR = '405'; TO, BR, ND4 = 'Toužim, autobusová stanice', 'Štědrá, Brložec', 'Žlutice, Nádražní'
line(CUR, [ZH, 'Štědrá, Zbraslav', 'Štědrá, Brložec', TO],
 sim('405', 480, row(TO, ZH, ['13:45', '15:15', '17:10'], [(6, TO, ZS), (16, ZS, ZH)]), row(ZH, TO, ['14:42', '16:26', '18:30'], 17)),
 sim('405 Prohoř', 480, row(ZH, TO, '12:35', 9), row(TO, ZS, '14:30', 8), row(ZS, BR, '15:20', [(11, ZS, BR)]), row(BR, ZH, '16:00', [(12, BR, ND4), (16, ND4, ZH)])))
# ------------------------------------------------------------------------------------------------ Toužim, Teplá, Bečov
CUR = '409'; SO = 'Bochov, Sovolusky'
line(CUR, [BN, 'Bochov, Kozlov', TO],
 sim('409', 120, row(BN, TO, '15:10', 27), row(TO, BN, '14:20', 28)),
 sim('409 Sovolusky', 120, row(BN, TO, '14:10', 25), row(TO, BN, '15:20', 8)))
CUR = '415'; ML, TS = 'Mariánské Lázně, autobusová stanice', 'Teplá, železniční stanice'
line(CUR, [TO, 'Toužim, Prachomety', 'Teplá, náměstí', TS, ML],
 sim('415', 120, row(TO, ML, '15:10', 17), row(ML, TO, '14:20', 24)),
 sim('415 Teplá', 120, row(TO, TS, '14:10', 21), row(TS, TO, '15:10', [(20, TS, 'Teplá, náměstí'), (8, 'Teplá, náměstí', TO)])))
CUR = '408'; BE, LO = 'Bečov nad Teplou, železniční stanice', 'Nová Ves u Bečova, Louka'          # trips 1-14, 17 and 18 run with a small bus, 15, 16, 19 and 20 with a bigger one: two lines
line(CUR, [TO, 'Otročín', 'Otročín, Měchov, rozcestí', BE, LO],
 sim('408', 480, row(TO, BE, '10:50', 9), row(BE, TO, '12:55', 10), row(TO, LO, '14:10', [(11, TO, BE), (13, BE, LO)]), row(LO, TO, '15:15', [(12, LO, BE), (14, BE, TO)])),
 sim('408 Otročín', 480, row(TO, TO, '16:25', [(15, TO, 'Otročín'), ('stand', 1), (16, 'Otročín', TO)]), row(TO, TO, '18:30', [(19, TO, 'Krásné Údolí'), (20, 'Krásné Údolí', TO)])))
CUR = '410'; HL = 'Stanovice, Hlinky'
line(CUR, [TR, 'Stanovice', HL, 'Bečov nad Teplou', TO],
 sim('410', 120, row(TR, TO, '15:10', 9), row(TO, TR, '15:50', 12)))
CUR = '411'; JA, PR = 'Bochov, Javorná', 'Pila, restaurace'
line(CUR, [TR, 'Březová [KV], restaurace Slunce', PR, JA], sim('411', 240, row(TR, PR, '13:20', 9), row(PR, TR, '14:00', 12), row(TR, JA, '14:37', 11), row(JA, TR, '15:35', 14)))
CUR = '412'          # trips 5 and 6 run with a small bus, 7 and 8 with a bigger one, as 410/11 and 14 before them
line(CUR, [TR, 'Karlovy Vary, Vítkova hora', PR, 'Stanovice', JA],
 sim('412', 480, row(TR, PR, '14:15', 5), row(PR, TR, '14:55', 6)),
 sim('410 + 412', 480, row(TR, HL, '14:10', ('410', 11), lines=['410']), row(HL, TR, '15:20', ('410', 14), lines=['410']), row(TR, JA, '16:00', 7), row(JA, TR, '17:08', 8)))
CUR = '414'; TE, KZ = 'Bochov, Těšetice', 'Bochov, Kozlov'
line(CUR, [BN, 'Bochov, Dlouhá Lomnice', 'Bochov, Kozlov', TE],
 sim('414', 480, row(BN, BN, '13:19', [(15, BN, KZ), (19, KZ, BN)]), row(BN, BN, '14:10', 18), row(BN, BN, '15:47', 18), row(BN, BN, '17:35', 24)),
 sim('414 Těšetice', 480, row(BN, BN, ['14:05', '16:06'], [(14, BN, TE), (21, TE, BN)]), row(BN, BN, ['14:40', '16:40'], 23)))
# ------------------------------------------------------------------------------------------------ the town lines of Ostrov and Jáchymov
CUR = '426001'; NE, PZ = 'Ostrov, Nemocnice', 'Ostrov, Průmyslová zóna II'
line(CUR, [NE, ON, PZ], sim('MHD Ostrov 1', 80, row(NE, PZ, '15:05', 25), row(PZ, NE, '15:28', 28)))
CUR = '426002'; ND = 'Ostrov, Nádraží'
line(CUR, [ON, ND], sim('MHD Ostrov 2', 480, row(ON, ND, ['13:00', '14:35'], 5), row(ND, ON, ['13:24', '14:55'], 6)))
CUR = '426003'; VY = 'Ostrov, Vykmanov'
line(CUR, [ON, 'Ostrov, Lidl'], sim('MHD Ostrov 3 + 4', 480, row(ON, ON, '12:30', ('426004', 5), lines=['426004']), row(ON, ON, '13:51', 9), row(ON, VY, '15:00', ('426004', 7), lines=['426004']), row(VY, ON, '15:10', ('426004', 6), lines=['426004'])))
CUR = '426004'
line(CUR, [ON, 'Ostrov, Hluboký'])          # on the card of line 3: one bus runs both rounds
CUR = '427001'; FI, SK = 'Jáchymov, Fibichova', 'Jáchymov, Škola'
line(CUR, [JR, 'Jáchymov, Škola', FI], sim('MHD Jáchymov 1', 480, row(JR, SK, ['12:00', '13:50'], 3), row(SK, JR, ['12:10', '14:00'], 8), row(JR, FI, ['12:20', '14:10'], 5), row(FI, JR, ['13:10', '14:37'], 14)))

UNMOD = {}; EXC = {}; CHECKS = []; STATE = []; TEXT = {}; F = os.path.join(ROOT, 'authoring', 'texts.py')
if os.path.exists(F): exec(open(F, encoding='utf-8').read())     # the texts: TEXT, CHECKS, EXC, UNMOD, STATE
for L, x in LINES.items():
    if L not in TEXT: continue
    x['note'], w = TEXT[L]; assert len(w) == len(x['sim']), L
    for z, y in zip(x['sim'], w): z['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

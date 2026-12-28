"""The line designs of the Semilsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 28 Dec 2026 (timetable of Tue 12 Jan 2027, the regular one where the works at Rokytnice have a diversion timetable until 31 March) as plain lines there and back: two rows for one pair of ends, an interval where the real
buses keep one or run four times or more each way 12:00-20:00, the real minutes every 480 where they don't; run-ons marked "přímý vůz" joined where they repeat. The reasoning is in method-check-2026-12-28.md,
every run-on in through-links.tsv, the texts in texts.py.
row() types one row: its road is one real trip (path), or real trips joined end to end (path=[(line, trip, from, to), ...]). Stop names are exact, so a renamed stop stops the run. Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
CUR = None; ROADS = []                                  # ROADS: the minutes at every stop of every row, for write_method_check.py
def trip(L, n):
    hit = [t for t in T[L] if t['sp'] == int(n)]
    assert len(hit) == 1, f'{L} trip {n}: {len(hit)} trips'
    return hit[0]
def part(L, sp, a, b):
    """the stops of a real trip from a to b and the minutes to each (first call at a, or the second with '2:' before the name; last call at b)"""
    t = trip(L, sp); two = a.startswith('2:'); a = a[2 * two:]; assert a in t['S'], (L, sp, a, t['S']); i = t['S'].index(a)
    if two: i = t['S'].index(a, i + 1)
    j = len(t['S']) - 1 - t['S'][::-1].index(b) if b in t['S'] else -1
    assert j > i, (L, sp, a, b, t['S'])
    return t['S'][i:j + 1], [m - t['times'][i] for m in t['times'][i:j + 1]]
def road(path, fr, to):
    """the road of a row: path = a trip number of the line, or [(line, trip, from, to), ...] joined at the common stop; a fifth value = the minutes to the last stop of the part, where the real bus stands there;
    ('=', stops, minutes) = a piece between two stops that no trip runs on its own (the minutes are those of the same road in the other direction or of the trips on both sides)"""
    if not isinstance(path, list): path = [(CUR, path, fr, to)]
    st, tm = [], [0]
    for p in path:
        s, m = (list(p[1]), list(p[2])) if p[0] == '=' else part(*p[:4]); m = m[:-1] + [p[4]] if len(p) > 4 else m; assert not st or s[0] == st[-1], (st[-1], s[0])
        tm = tm + [tm[-1] + x for x in m[1:]]; st = st + s[1:] if st else s
    assert st[0] == fr and st[-1] == to, (fr, to, st[0], st[-1])
    return st, tm
def row(fr, to, at, path, knot=None, lay=2, lines=None, **k):
    """one timed row: at = its minutes ('H:MM') at fr, or at the stop `knot` on the way (then the time at fr is worked back by the running time fr -> knot)"""
    st, tm = road(path if isinstance(path, list) else [((lines or [CUR])[0], path, fr, to)], fr, to); ROADS.append((fr, to, st, tm)); at = at if isinstance(at, list) else [at]; assert len(at) <= 8
    d = dict(fr=fr, to=to, stops=st, rt=tm[-1], lay=lay)
    if knot: d.update(knot=knot, knot_at=at, knot_rt=tm[st.index(knot)])
    else: d['at'] = at
    if lines: d['lines'] = lines
    d.update(k); return d
def on(L, fr, to, path):
    """the bus runs straight on as line L with its passengers (marked "přímý vůz" in the timetable): the stop where the number changes gets no time"""
    st, tm = road(path, fr, to); ROADS.append((fr, to, st, tm))
    return dict(fr=fr, to=to, stops=st, rt=tm[-1], lines=[L], untimed=True, board=True, note=f'numbered {L} from here, the passengers stay on')
DAY = ['12:00', '20:00']                                 # the window of a row with the real minutes: the whole afternoon
def sim(name, every, *legs, window=None):
    n = {len(g.get('at') or g.get('knot_at')) for g in legs if not g.get('untimed')}
    assert len(n) == 1, (name, 'rows with different numbers of times: a bus passes every row once a round', n)
    d = dict(name=name, every=every, legs=list(legs)); w = window or (DAY if every >= 90 else None)
    if w: d['window'] = w
    return d
def line(L, core, *sims, anchor=None):
    al = {s for tr in T.values() for t in tr for s in t['S']}
    for x in core: assert x in al, (L, x)
    LINES[L] = dict(core=core, sim=list(sims), **({'anchor': anchor} if anchor else {}))

TU, NL, TN, UM = 'Turnov, Terminál u železniční stanice', 'Turnov, Na Lukách', 'Turnov, nemocnice', 'Turnov, u masny'
LI, JN, SE, SL, RI = 'Liberec, autobusové nádraží', 'Jablonec nad Nisou, autobusové nádraží', 'Semily, Terminál', 'Semily, Luční', 'Semily, Řeky'
LO, RO, RS, JC = 'Lomnice nad Popelkou, autobusové nádraží', 'Rovensko pod Troskami, náměstí', 'Rovensko pod Troskami, u školy', 'Jičín, autobusová stanice'
JI, JZ, VR, SK = 'Jilemnice, autobusové nádraží', 'Jilemnice, ZŠ', 'Vrchlabí, autobusová stanice', 'Vrchlabí, Škoda Auto'
HR, JA, JZE, VY = 'Rokytnice nad Jizerou, Horní Rokytnice', 'Jablonec nad Jizerou, náměstí', 'Jablonec nad Jizerou, železniční stanice', 'Vysoké nad Jizerou, náměstí'
ZB, LK, LB, PR = 'Železný Brod, sokolovna', 'Mírová pod Kozákovem, Loktuše, na Špici', 'Libštát, náměstí', 'Praha, Černý Most'

# ------------------------------------------------------------------------------------------------ Turnov, town lines
CUR = '301'; KC = 'Kacanovy, Kulturní dům'
line(CUR, [TU, 'Turnov, Pelešany', 'Turnov, Mašov', KC],
 sim('301', 480, row(TU, KC, ['13:02', '14:32', '15:32', '17:40'], 13), row(KC, TU, ['13:28', '14:58', '15:58', '18:06'], 14)))
CUR = '302'; PY = 'Ohrazenice, Pyrám'
line(CUR, [PY, TU, TN], sim('302', 60, row(PY, PY, '14:45', 21, core_to=TN)))
CUR = '310'; MY = 'Mírová pod Kozákovem, Bělá, Myšina'
line(CUR, [PY, TU, TN, MY], sim('310', 60, row(PY, PY, '14:23', 13, core_to=MY)))
CUR = '311'; BK, VH = 'Turnov, Bukovina', 'Turnov, Vesecko hlavní silnice'
line(CUR, [TN, TU, VH, BK],
 sim('311', 480, row(TN, BK, ['11:35', '13:31', '14:38', '15:45'], 13, core_to=VH), row(BK, TN, ['12:10', '14:03', '15:10', '16:17'], 14)))

# ------------------------------------------------------------------------------------------------ Liberec - Turnov - Jičín, Lomnice
CUR = '350'; HK = 'Hodkovice nad Mohelkou, autobusové nádraží'
line(CUR, [LI, HK, TU, RO, JC],
 sim('350', 480, row(LI, JC, ['12:00', '13:53', '19:02'], 19, core_to='Kbelnice'), row(JC, LI, ['12:25', '14:40', '16:37'], [('350', 24, JC, TU), ('350', 22, TU, LI)], core_to=TU)),
 sim('350 Rovensko', 480, row(TU, RO, ['13:47', '17:35'], 7), row(RO, NL, ['14:20', '18:04'], 18, core_to=TU)))
CUR = '550'; VO, OZ = 'Ohrazenice, u výkupny', 'Ohrazenice, průmyslová zóna'; VE, TZ = 'Turnov, Vesecko', 'Stružinec, Tuhaň, Zelený háj'
line(CUR, [LO, TZ, LK, TN, TU, LI],
 sim('550', 60, row(LO, LI, '15:46', [('550', 19, LO, VO), ('=', [VO, OZ], [0, 2]), ('550', 15, OZ, LI)], core_to=TU),
     row(LI, LO, '15:02', [('=', [LI, OZ], [0, 20]), ('550', 14, OZ, VO), ('550', 18, VO, TU, 8), ('550', 18, TU, LO)])),
 sim('550 Vesecko', 480, row(LO, VE, '12:46', 13), row(VE, LO, '14:20', 16)), anchor='15:30')
CUR = '546'; VD = 'Turnov, Valdštejnsko'
line(CUR, [SE, TZ, LK, TN, VD],
 sim('546', 480, row(SE, VD, ['13:07', '18:26'], 7), row(VD, SE, ['14:50', '19:33'], 4, core_to=TZ)))

# ------------------------------------------------------------------------------------------------ Turnov - Rovensko - Lomnice, Troskovice
CUR = '358'; L553 = 'Holenice, lom'
line(CUR, [TU, 'Karlovice [SM]', RO, L553, LO],
 sim('358 + 553', 480, row(TU, RO, ['12:16', '14:41', '16:31'], 5), on('553', RO, LO, [('553', 7, RO, LO)]),
     row(LO, RO, ['12:15', '14:46', '16:15'], [('553', 8, LO, RO)], lines=['553'], core_to='Lomnice nad Popelkou, Rváčov, Dráčov'), on('358', RO, TU, [('358', 8, RO, TU)])))
CUR = '553'; KS = 'Lomnice nad Popelkou, Košov'
line(CUR, [LO, KS], sim('553 Košov', 480, row(LO, KS, '14:30', 33), row(KS, LO, '14:38', 30, lay=1)))
CUR = '555'; ZK = 'Syřenov, Žďár u Kumburku'
line(CUR, [LO, 'Syřenov', ZK], sim('555', 480, row(LO, LO, ['13:12', '15:05', '16:40'], 3, core_to=ZK)))
CUR = '353'; KR = 'Troskovice, Křenovy'
line(CUR, [TU, VD, 'Troskovice, Tachov, Trosky', KR], sim('353', 480, row(TU, KR, '15:11', 3), row(KR, TU, '15:44', 4)))
CUR = '542'; JV, BZ = 'Troskovice, Jivina', 'Hrubá Skála, Borek, železniční zastávka'
line(CUR, [SE, TZ, RO, BZ, JV, KR],
 sim('542', 480, row(RS, SE, '12:50', [('542', 8, RS, JV, 30), ('542', 7, JV, SE)], core_to=JV), row(SE, RO, '14:43', [('542', 10, SE, BZ, 50), ('542', 9, BZ, RO)], core_to=BZ),
     row(RO, TZ, '16:23', 11), row(TZ, RS, '16:56', [('542', 2, TZ, KR), ('353', 4, KR, JV), ('542', 7, JV, RS)], core_to=KR)))

# ------------------------------------------------------------------------------------------------ south and west of Turnov
CUR = '355'; VK, MS, PL, OU = 'Vyskeř', 'Všeň, Malá Strana', 'Všeň, Ploukonice', 'Všeň, obecní úřad'
line(CUR, [NL, TU, 'Turnov, Mašov', MS, VK],
 sim('355', 60, row(NL, VK, '14:22', [('355', 13, NL, MS), ('355', 11, MS, VK)]), row(VK, NL, '15:05', [('355', 16, VK, OU), ('=', [OU, PL], [0, 3]), ('364', 6, PL, MS), ('355', 16, MS, NL)], core_to=TU)))
CUR = '364'; SV, HU = 'Svijany, obec', 'Loukovec, Hubálov'
line(CUR, [NL, TU, 'Příšovice, SDZ', SV, HU],
 sim('364', 90, row(NL, SV, '13:50', 9), row(SV, NL, '14:40', 10)),
 sim('364 Hubálov', 480, row(NL, HU, '13:15', 7), row(HU, NL, '14:00', 8)))
CUR = '365'; SO, ZR = 'Sobotka, náměstí', 'Žďár [MB], Žehrov'
line(CUR, [NL, TU, SV, ZR, SO],
 sim('365', 480, row(NL, SO, ['11:35', '14:25', '17:35'], 5, core_to=ZR), row(SO, NL, ['13:10', '16:10', '18:30'], 10)))

# ------------------------------------------------------------------------------------------------ Semily - Lomnice - Jičín, Libštát, Svojek
CUR = '501'; PV = 'Stružinec, Pohoří'
line(CUR, [SE, TZ, PV, LO, 'Železnice, škola', JC],
 sim('501', 60, row(SE, JC, '15:33', 19, via=[TZ]), row(JC, SE, '15:32', 20, via=[TZ])),
 sim('501 Pohoří', 60, row(SE, JC, '15:03', 39, via=[PV]), row(JC, SE, '15:04', 40, via=[PV])), anchor='15:00')
CUR = '502'
line(CUR, [SE, LB, LO, JC], sim('502', 480, row(SE, JC, ['14:15', '19:30'], 1), row(JC, SE, ['12:32', '18:32'], 2)))
CUR = '543'; SJ, KU = 'Svojek', 'Košťálov, Kundratice, střed'
line(CUR, [LK, SL, SE, LB, SJ, KU],
 sim('541 + 543', 480, row(SE, LK, '13:48', 11, lines=['541']), row(LK, SL, '14:19', 10, lines=['541']),
     row(SL, SJ, '14:55', [('543', 13, SL, SE, 5), ('543', 13, SE, LB, 20), ('543', 15, LB, SJ)], knot=SE, core_to=LB, tp=True), row(SJ, SL, '15:35', 16),
     row(SL, KU, '16:29', 27), row(KU, SE, '12:12', [('543', 18, KU, LB), ('543', 6, LB, SE)], knot=LB, core_to=SE)))

# ------------------------------------------------------------------------------------------------ around Semily
CUR = '505'; SP, BE = 'Semily, Spálov', 'Benešov u Semil, škola'
line(CUR, [RI, SE, SP, BE],
 sim('505', 480, row(RI, SP, ['13:35', '15:15', '16:35'], [('505', 8, RI, SE), ('505', 22, SE, SP)], knot=SE), row(SP, RI, ['13:57', '15:31', '16:51'], 15)),
 sim('505 Benešov', 480, row(RI, BE, ['12:01', '14:45', '16:00', '17:31'], 8, knot=SE), row(BE, RI, ['12:16', '15:00', '16:18', '17:44'], 17, core_to=SE)))
CUR = '541'
line(CUR, [SE, 'Chuchelna, u pomníku', LK], sim('541', 480, row(SE, LK, ['15:32', '17:33'], 11), row(LK, SE, ['16:03', '18:04'], 12)))
CUR = '861'
line(CUR, [SL, SE, 'Záhoří [SM]', ZB], sim('861', 60, row(SE, ZB, '14:35', 15), row(ZB, SE, '15:00', 16, core_to='Záhoří [SM]', lay=1)))
CUR = '530'; PI = 'Příšovice, Písečáky'
line(CUR, [SE, ZB, TU, PI], sim('530', 480, row(SE, PI, '12:49', 13), row(PI, SE, '14:08', 14)), sim('530 Turnov', 480, row(TU, ZB, '14:10', 34), row(ZB, TU, '15:00', 1)))
CUR = '862'; KB = 'Koberovy, střed'
line(CUR, [TU, TN, LK, KB, ZB],
 sim('862', 480, row(TU, ZB, ['13:05', '14:40', '16:10', '17:31'], [('862', 9, TU, KB), ('862', 1, KB, ZB)], core_to=LK), row(ZB, TU, ['13:00', '14:52', '16:52', '19:03'], 10, core_to=LK)))
CUR = '864'
line(CUR, [TU, TN, 'Klokočí', 'Koberovy, Besedice', ZB], sim('864', 120, row(TU, ZB, '14:45', 9), row(ZB, TU, '15:55', 10)))

# ------------------------------------------------------------------------------------------------ Semily - Vysoké - Jablonec, Rokytnice; Tanvald - Jilemnice
CUR = '951'
line(CUR, [JA, VY, 'Bozkov', SE], sim('951', 60, row(JA, SE, '14:35', 13, core_to=VY), row(SE, JA, '15:35', 16, core_to=VY)))
CUR = '952'; HD = 'Rokytnice nad Jizerou, Horní Domky'
line(CUR, [HD, HR, JA, VY, 'Příkrý', SE], sim('952', 60, row(HD, SE, '15:38', 17, core_to=VY), row(SE, HD, '15:18', 22, core_to=VY)))
CUR = '953'; TA, MX, SY = 'Tanvald, Terminál u železniční stanice', 'Vysoké nad Jizerou, Sklenařice, hostinec Mexiko', 'Zlatá Olešnice, Stanový, ZD'
line(CUR, [TA, 'Zlatá Olešnice, pošta', VY, 'Roprachtice, rozcestí', JI],
 sim('953', 120, row(TA, JI, '17:06', 23, via=[MX], core_to=VY), row(JI, TA, '14:45', 18, via=[MX]), row(TA, JI, '14:06', 17, via=[SY], core_to=VY), row(JI, TA, '15:45', 20, via=[SY])))
CUR = '960'; GY = 'Jablonec nad Nisou, u gymnázia'
line(CUR, [LI, JN, ZB, SE, JI, VR],
 sim('960', 120, row(LI, JI, '13:05', 9, core_to=SE), row(JI, LI, '14:47', 14, core_to=SE)),
 sim('960 Vrchlabí', 120, row(LI, VR, '14:00', [('960', 11, LI, GY), ('960', 17, GY, ZB), ('960', 11, ZB, VR)], core_to=SE), row(VR, LI, '15:30', [('960', 56, VR, SE, 62), ('960', 14, SE, LI)], core_to=SE)))

# ------------------------------------------------------------------------------------------------ Praha, Liberec - Rokytnice, Harrachov
CUR = '900'
line(CUR, [HR, 'Harrachov, autobusové nádraží', TA, JN, HK, PR],
 sim('900', 120, row(HR, PR, '16:45', 13), row(PR, HR, '14:30', 10)),
 sim('900 Jablonec', 120, row(JN, PR, '13:20', 37, starts=True), row(PR, JN, '15:30', 38, notvia=[HR])))
CUR = '940'
line(CUR, [LI, JN, TA, JA, JI], sim('940', 480, row(LI, JI, '16:20', 5), row(JI, LI, '13:40', 2)))
CUR = '941'
line(CUR, [HR, JA, 'Poniklá, pošta', JI, VR], sim('941', 120, row(HR, VR, '14:59', 13), row(VR, HR, '15:54', 14)))
CUR = '942'; HA = 'Harrachov, autobusové nádraží'; DU = 'Jablonec nad Jizerou, Horní Dušnice'
line(CUR, [HR, DU, JZE, HA],
 sim('945 + 942', 480, row(HR, JZE, '15:01', [('945', 5, HR, DU), ('945', 6, DU, JZE)], lines=['945'], core_to=DU), row(JZE, HA, '16:00', 9), row(HA, HR, '17:35', 12)))
CUR = '945'
line(CUR, [HR, DU, JZE])                                 # on card 942
CUR = '944'; PA = 'Paseky nad Jizerou, střed'
line(CUR, [HR, JA, PA], sim('944', 480, row(HR, PA, ['13:35', '17:10'], 7), row(PA, HR, ['14:09', '17:44'], 8)))

# ------------------------------------------------------------------------------------------------ around Jilemnice
CUR = '946'; VL, SKA = 'Víchová nad Jizerou, Víchovská Lhota, hostinec', 'Jestřabí v Krkonoších, Křížlice, u Skálů'
line(CUR, [JI, 'Poniklá, pošta', SKA, VL],
 sim('946', 480, row(JI, JI, ['12:38', '14:38', '16:38'], 10, core_to='Poniklá, u školy'), row(JI, JI, ['13:43', '15:43', '17:28'], 7, core_to=SKA)))
CUR = '947'; MA, HM = 'Martinice v Krkonoších, železniční stanice', 'Vítkovice, Horní Mísečky'
line(CUR, [MA, JI, 'Vítkovice, obecní úřad', HM],
 sim('947', 120, row(MA, HM, '15:10', 13), row(HM, MA, '14:00', 12)), sim('947 Jilemnice', 480, row(JI, HM, '14:20', 11), row(HM, JI, '15:30', 14)))
CUR = '949'; BN = 'Benecko, obecní úřad'
line(CUR, [JI, BN, VR],
 sim('949 + 948', 120, row(JI, VR, '14:40', 15), row(VR, JI, '16:38', 20), row(JI, JI, '15:45', 17, lines=['948'], core_to=BN)))
CUR = '948'
line(CUR, [JI, BN])                                      # on card 949
CUR = '963'; HB = 'Horní Branná, pošta'
line(CUR, [VR, HB, JI, LB, LO],
 sim('963 + 966', 120, row(VR, JI, '14:55', 16), row(JI, LO, '15:18', 15, lines=['966'], lay=1, tp=True), row(LO, JI, '16:02', 18, lines=['966']), row(JI, VR, '14:45', 13, lay=1, tp=True)))
CUR = '966'
line(CUR, [JI, 'Košťálov, železniční stanice', LB, LO], sim('966', 480, row(JI, LO, ['14:18', '16:18'], 13), row(LO, JI, ['15:02', '17:02'], 16)))
CUR = '965'; ZL, DB = 'Studenec, Zálesní Lhota, dolní část', 'Dolní Branná, pošta'
line(CUR, [JI, 'Studenec, škola', ZL, DB, SK],
 sim('965', 480, row(JI, SK, '12:38', 5), row(SK, JI, '18:35', 10)),
 sim('965 + 963', 480, row(JI, SK, '13:10', 1, lines=['963']), row(SK, JZ, '14:12', [('963', 14, SK, JI), ('963', 6, JI, JZ)], lines=['963'], core_to=JI), row(JZ, ZL, '14:48', 7), row(ZL, JI, '15:30', 8)))
CUR = '964'; LE, HO, SS = 'Levínská Olešnice, obecní úřad', 'Horka u Staré Paky, autobusová stanice', 'Studenec, škola'
line(CUR, [JI, SS, 'Dolní Kalná, autobusová stanice', HO, LE],
 sim('964', 480, row(JI, LE, '14:33', 9), row(LE, JI, '15:25', 10)),
 sim('964 Studenec', 480, row(JI, LE, '12:15', [('964', 13, JI, HO), ('964', 15, HO, LE)], knot=HO), row(LE, SS, '12:27', 16), row(SS, LE, '12:57', 5),
     row(LE, JI, '13:40', [('964', 6, LE, SS, 15), ('964', 7, SS, HO, 25), ('964', 8, HO, JI)], core_to=SS)))
CUR = '968'; KH = 'Kruh, hostinec na Rychtě'
line(CUR, [JI, 'Roztoky u Jilemnice, škola', KH, SJ],
 sim('968', 120, row(JI, JI, '14:47', [('968', 11, JI, SJ, 33), ('968', 12, SJ, JI)], core_to=SJ), row(JI, JI, '15:48', [('968', 13, JI, KH, 22), ('968', 14, KH, JI)], core_to=KH, notvia=[SJ])))

exec(open(os.path.join(ROOT, 'authoring', 'texts.py'), encoding='utf-8').read())     # notes, whys, checks: TEXT, CHECKS, EXC, UNMOD, STATE
for L, x in LINES.items():
    n, w = TEXT.get(L, ('', [''] * len(x['sim']))); x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))
json.dump(ROADS, open(os.path.join(ROOT, 'data', 'derived', 'roads.json'), 'w', encoding='utf-8'), ensure_ascii=False)

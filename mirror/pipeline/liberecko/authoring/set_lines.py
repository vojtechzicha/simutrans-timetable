"""The line designs of the Liberecko · Frýdlantsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 28 Dec 2026 (timetable of Tue 12 Jan 2027) as plain lines there and back: two rows for one pair of ends, an interval where the real buses keep one or run four times or more each
way 12:00-20:00, the real minutes every 480 where they don't; run-ons marked "přímý vůz" joined where they repeat. The reasoning is in method-check-2026-12-28.md, every run-on in through-links.tsv.
row() types one row: its road is one real trip (path), or real trips joined end to end (path=[(line, trip, from, to), ...]). Stop names are exact, so a renamed stop stops the run.
Trips are named by number, or 'licence/number' where a line number has several licences. Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}; CUR = None
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
def trip(L, sp):
    lc, _, n = str(sp).rpartition('/')
    hit = [t for t in T[L] if t['sp'] == int(n) and (not lc or t['lic'] == lc)]
    assert len(hit) == 1, f'{L} trip {sp}: {len(hit)} trips'
    return hit[0]
def part(L, sp, a, b):
    """the stops of a real trip from a to b and the minutes to each (first call at a, or the second with '2:' before the name; last call at b, or the first with '1:' before the name)"""
    t = trip(L, sp); two = a.startswith('2:'); a = a[2 * two:]; one = b.startswith('1:'); b = b[2 * one:]; assert a in t['S'], (L, sp, a, t['S']); i = t['S'].index(a)
    if two: i = t['S'].index(a, i + 1)
    j = -1 if b not in t['S'] else t['S'].index(b, i + 1) if one else len(t['S']) - 1 - t['S'][::-1].index(b)
    assert j > i, (L, sp, a, b, t['S'])
    return t['S'][i:j + 1], [m - t['times'][i] for m in t['times'][i:j + 1]]
def road(path, fr, to):
    """the road of a row: path = a trip number of the line, or [(line, trip, from, to), ...] joined at the common stop; a fifth value = the minutes to the last stop of the part, where the real bus stands there"""
    if not isinstance(path, list): path = [(CUR, path, fr, to)]
    st, tm = [], [0]
    for p in path:
        s, m = part(*p[:4]); m = m[:-1] + [p[4]] if len(p) > 4 else m; assert not st or s[0] == st[-1], (st[-1], s[0])
        tm = tm + [tm[-1] + x for x in m[1:]]; st = st + s[1:] if st else s
    assert st[0] == fr and st[-1] == to, (fr, to, st[0], st[-1])
    return st, tm
def row(fr, to, at, path, lay=2, lines=None, knot=None, **k):
    """one timed row: at = its minutes ('H:MM') at fr. knot = a stop on the way where the real trips are read (some of them start there)"""
    st, tm = road(path, fr, to); at = at if isinstance(at, list) else [at]; assert len(at) <= 8
    d = dict(fr=fr, to=to, stops=st, rt=tm[-1], lay=lay)
    if knot: kr = tm[st.index(knot)]; d.update(knot=knot, knot_rt=kr, knot_at=[hm(lib.tmin(x) + kr) for x in at])
    else: d['at'] = at
    if lines: d['lines'] = lines
    d.update(k); return d
def on(L, fr, to, path):
    """the bus runs straight on as line L with its passengers (marked "přímý vůz" in the timetable): the stop where the number changes gets no time"""
    st, tm = road([(L, path, fr, to)], fr, to)
    return dict(fr=fr, to=to, stops=st, rt=tm[-1], lines=[L], untimed=True, board=True, note=f'numbered {L} from here, the passengers stay on')
def back(fr, to, rt, note='empty, no stops on the way'):
    """an untimed row: the bus goes to where its next trip starts"""
    return dict(fr=fr, to=to, stops=[fr, to], rt=rt, note=note, untimed=True, empty=True)
DAY = ['12:00', '20:00']                                 # the window of a row with the real minutes: the whole afternoon
def sim(name, every, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs)); w = window or (DAY if every >= 80 else None)
    if w: d['window'] = w
    return d
def line(L, core, *sims, anchor=None):
    al = {s for tr in T.values() for t in tr for s in t['S']}
    for x in core: assert x in al, (L, x)
    assert L not in LINES, L
    LINES[L] = dict(core=core, sim=list(sims), **({'anchor': anchor} if anchor else {}))

LB, FU, IZ = 'Liberec, autobusové nádraží', 'Liberec, Fügnerova', 'Liberec, Průmyslová zóna Jih'
CHA, CHZ, HAN = 'Chrastava, autobusové nádraží', 'Chrastava, železniční stanice', 'Hrádek nad Nisou, autobusové nádraží'
CD, HKA, HKK = 'Český Dub, náměstí', 'Hodkovice nad Mohelkou, autobusové nádraží', 'Hodkovice nad Mohelkou, křižovatka'
F, FZ, FN = 'Frýdlant, autobusové nádraží', 'Frýdlant, železniční stanice', 'Frýdlant, nemocnice'
JAB, JSK, SP, OS = 'Jablonné v Podještědí, železniční stanice', 'Jablonné v Podještědí, škola', 'Stráž pod Ralskem, autobusová stanice', 'Osečná, kostel'
PCM, TL = 'Praha, Černý Most', 'Turnov, Na Lukách'

# ------------------------------------------------------------------------------------------------ Liberec - Chrastava - Hrádek nad Nisou
CUR = '070'; HV = 'Chrastava, Horní Vítkov, vozovna'
line(CUR, [LB, 'Liberec, Machnín', CHA],
 sim('070', 30, row(LB, CHA, '12:05', 29), row(CHA, LB, '12:25', 34)))
CUR = '077'; AH = 'Chrastava, Andělská Hora, náves'
line(CUR, [CHA, AH, CHZ, HV],
 sim('077 + 070', 60, row(CHA, AH, '14:07', 13), row(AH, CHZ, '14:12', 14, lay=0), on('070', CHZ, HV, 79), row(HV, CHA, '14:39', [('070', 80, HV, CHA)], lines=['070'])))
CUR = '071'
line(CUR, [LB, 'Mníšek, křižovatka', CHA, CHZ],
 sim('071', 60, row(LB, CHZ, '12:10', 13), row(CHZ, LB, '12:58', 12)))
CUR = '072'; FO, MF, MZ = 'Mníšek, Fojtka, otočka', 'Mníšek, Frýdlantská', 'Mníšek, železniční stanice'
line(CUR, [LB, MF, MZ, FO],
 sim('072', 480, row(LB, FO, '12:27', 3), row(FO, LB, '16:07', 6), row(MZ, FO, '18:16', 21, starts=True), row(FO, MZ, '18:26', 22, lay=1, notvia=[MF, LB])),
 sim('072 Oldřichov', 480, row(FO, MF, ['13:11', '14:07', '15:07'], 16), row(MF, FO, ['13:50', '14:50', '15:50'], 15)))
CUR = '073'; VO, OH, DR = 'Hrádek nad Nisou, Václavice, obratiště', 'Hrádek nad Nisou, Oldřichov na Hranicích, obratiště', 'Hrádek nad Nisou, Drylock'; GH, GM = 'Chotyně, Grabštejn, hrad', 'Chotyně, Grabštejn, U mlýna'
line(CUR, [OH, HAN, VO, CHA, CHZ],
 sim('073', 160, row(HAN, CHZ, '12:15', 13, via=[GH]), row(CHZ, HAN, '12:52', 18, via=[GH]), row(HAN, CHZ, '13:35', 15, via=[GM], core_to=VO), row(CHZ, HAN, '14:12', 14, via=[GM])),
 sim('073 Oldřichov', 480, row(HAN, OH, ['12:45', '14:10', '16:00'], 36), row(OH, HAN, ['12:50', '14:20', '16:05'], 39, lay=0)),
 sim('073 Drylock', 480, row(CHA, DR, '17:15', 20), row(DR, CHA, '18:20', 17)))
CUR = '074'; DSO = 'Hrádek nad Nisou, Dolní Suchá, obratiště'
line(CUR, [LB, CHA, 'Bílý Kostel nad Nisou, křižovatka', HAN],
 sim('074', 120, row(LB, HAN, '12:20', [('074', 43, LB, CHA), ('074', 5, CHA, HAN)], core_to=CHA), row(HAN, LB, '13:17', [('074', 6, HAN, CHA), ('074', 44, CHA, LB)], core_to=CHA)))
CUR = '075'; RY = 'Rynoltice, kulturní dům'
line(CUR, [HAN, DSO, RY, 'Hrádek nad Nisou, Loučná'],
 sim('075 + 074', 480, row(HAN, HAN, '13:05', [('074', 26, HAN, DSO), ('074', 25, DSO, HAN)], lines=['074'], core_to=DSO), row(HAN, RY, '14:32', 20), row(RY, HAN, '14:55', 23, lay=0),
     row(HAN, HAN, '15:32', 25, core_to='Hrádek nad Nisou, Loučná')))
CUR = '076'; HS_ = 'Hrádek nad Nisou, Horní Sedlo'
line(CUR, [HAN, HS_, JAB],
 sim('076', 60, row(HAN, JAB, '12:32', 11, core_to=HS_), row(JAB, HAN, '12:58', 12, lay=1)))
CUR = '689'
line(CUR, [IZ, CHA, HAN],
 sim('689', 480, row(IZ, HAN, '14:15', 3), row(HAN, IZ, '12:37', 4)))

# ------------------------------------------------------------------------------------------------ Liberec - Výpřež - Český Dub, Osečná, Křižany
CUR = '080'; HD = 'Světlá pod Ještědem, Hodky'; SV, KZ, MOD = 'Světlá pod Ještědem', 'Světlá pod Ještědem, Na Kozlenci', 'Český Dub, Modlibohov, požární zbrojnice'
line(CUR, [LB, HD, SV, CD],
 sim('080', 90, row(LB, CD, '12:45', 21, via=[SV]), row(CD, LB, '13:30', 28, via=[SV], core_to=HD)),
 sim('080 Rozstání', 480, row(LB, CD, ['13:45', '14:45', '16:45'], 5, via=[KZ]), row(CD, LB, ['12:35', '13:35', '14:42'], [('080', 18, CD, MOD), ('080', 22, MOD, HD), ('080', 28, HD, LB)], via=[KZ], core_to='Světlá pod Ještědem, Dolení Paseky')))
CUR = '270'
line(CUR, [LB, HD, OS, SP],
 sim('270', 60, row(LB, SP, '12:20', 17, core_to=OS), row(SP, LB, '12:30', 18)))
CUR = '086'; ZD, ZS = 'Zdislava, kostel', 'Křižany, Žibřidice, škola'
line(CUR, [LB, 'Křižany, pošta', ZS, ZD],
 sim('086', 120, row(LB, ZD, '12:28', [('086', 7, LB, '1:' + ZS), ('276', 9, ZS, '1:' + ZD)], core_to=ZS), row(ZD, LB, '13:38', 8, knot=ZS)))
CUR = '276'
line(CUR, [OS, 'Křižany, obecní úřad', ZS, ZD],
 sim('276', 480, row(OS, ZS, '13:10', 15), row(ZS, OS, '13:28', 12), row(OS, ZS, '15:10', 11), row(ZS, OS, '12:00', 10)))
CUR = '271'; NAH = 'Ralsko, Náhlov'
line(CUR, [CD, OS, NAH],
 sim('271', 60, row(CD, NAH, '12:45', 11, core_to=OS), row(NAH, CD, '13:08', 12, lay=0, core_to=OS)))
CUR = '272'; PET = 'Jablonné v Podještědí, Petrovice'
line(CUR, [PET, JAB, JSK, SP],
 sim('272', 120, row(SP, PET, '12:25', '500272/12', core_to=JAB), row(PET, SP, '13:00', [('272', '501272/25', PET, JSK), ('272', '501272/13', JSK, SP)], knot=JSK)),
 sim('272 Petrovice', 120, row(JAB, PET, '13:45', '501272/26'), row(PET, JAB, '14:00', '501272/27')))
CUR = '273'; HE = 'Jablonné v Podještědí, Heřmanice, restaurace'
line(CUR, [HE, JAB, JSK, ZS, SP],
 sim('273', 120, row(SP, HE, '13:35', '500273/6'), row(HE, JAB, '14:25', '500273/37', lay=1), row(JAB, SP, '13:50', '500273/5')),
 sim('273 Heřmanice', 120, row(JSK, HE, '13:10', '500273/28'), row(HE, JSK, '13:25', '500273/33', lay=1, core_to=JAB)))

# ------------------------------------------------------------------------------------------------ Liberec - Hodkovice - Český Dub, Turnov
CUR = '081'; PEV, VLC = 'Bílá, Petrašovice', 'Bílá, Vlčetín, dolní ves'
line(CUR, [LB, HKA, HKK, PEV, VLC, CD],
 sim('081 Bílá', 90, row(LB, CD, '13:15', 13, via=[PEV]), row(CD, LB, '14:00', [('081', 60, CD, HKA), ('081', 16, HKA, LB)], via=[PEV], core_to=HKK)),
 sim('081 Vlčetín', 90, row(LB, CD, '12:45', 19, via=[VLC]), row(CD, LB, '13:35', 22, via=[VLC], core_to=HKK)),
 sim('081 Hodkovice', 480, row(LB, HKK, ['13:55', '15:00'], 35, notvia=[CD]), row(HKK, LB, ['14:30', '15:30'], 38, lay=0, notvia=[CD])))
CUR = '088'; HRA = 'Bílá, Hradčany, ves'
line(CUR, [CD, HRA, HKA],
 sim('088 + 081', 480, row(CD, HKA, '13:15', 5), row(HKK, CD, '14:12', [('081', 61, HKK, CD)], lines=['081'], notvia=[LB, 'Liberec, Fügnerova'], via=['Hodkovice nad Mohelkou, Nové Hodkovice']), row(CD, CD, '14:50', 7, core_to=HRA), row(CD, CD, '16:00', 9, core_to=HRA)))
CUR = '340'
line(CUR, [LB, HKA, TL],
 sim('340', 60, row(LB, TL, '12:30', 17), row(TL, LB, '12:30', 20, core_to=HKA)))
CUR = '362'; NE = 'Kobyly, Nechálov'
line(CUR, [TL, 'Pěnčín, Jednota', NE, CD],
 sim('362', 120, row(TL, CD, '12:35', 13), row(CD, TL, '12:40', 12)))
CUR = '366'
line(CUR, [TL, NE, 'Příšovice, sídliště'],
 sim('362 + 366', 240, row(TL, NE, '13:35', [('362', 21, TL, NE)], lines=['362'], via=['Lažany [LI]']), on('366', NE, TL, 6), row(TL, NE, '15:35', [('362', 15, TL, NE)], lines=['362'], via=['Přepeře, Nad potůčkem']), on('366', NE, TL, 6)))

# ------------------------------------------------------------------------------------------------ coaches, ski bus
CUR = '100'
line(CUR, [LB, FU, PCM],
 sim('100', 120, row(LB, PCM, '13:30', 18), row(PCM, LB, '13:15', 5)))
CUR = '420'
line(CUR, [LB, FU, PCM],
 sim('420', 120, row(LB, PCM, ['12:40', '13:40', '14:10'], 28, knot=FU), row(PCM, LB, ['12:00', '13:00', '14:30'], 25)))
CUR = '190'
line(CUR, [LB, 'Jablonec nad Nisou, autobusové nádraží', HKA, PCM],
 sim('190', 480, row(LB, PCM, '8:50', 31), row(PCM, LB, '11:30', 32), window=['8:00', '16:00']))
CUR = '145'; HRB, BS, BO = 'Janov nad Nisou, Hrabětice, kaplička', 'Bedřichov, stadion', 'Bedřichov, u bowlingu'
line(CUR, [LB, FU, BS, HRB],
 sim('145', 480, row(LB, HRB, ['12:45', '16:05'], 21, knot=FU), row(HRB, LB, ['13:32', '16:52'], 22)),
 sim('145 Bedřichov', 480, row(FU, BS, ['12:05', '14:05', '15:15'], 25, notvia=[BO]), row(BS, FU, ['12:47', '14:47', '15:47'], 30, notvia=[BO])))

CUR = '000383'; FLO, ZVO, SVI = 'Praha, ÚAN Florenc', 'Brno, ÚAN Zvonařka', 'Ostrava, Svinov, nádraží'; EVE, NIGHT = ['12:00', '20:00'], ['0:00', '8:00']      # foreign coaches: the part in Czechia
line(CUR, [LB, FLO, ZVO, SVI],
 sim('Coach 383', 480, row(LB, SVI, '15:00', 1, window=EVE), row(SVI, LB, '2:00', 2, window=NIGHT)))
CUR = '000027'
line(CUR, [LB, FLO, ZVO],
 sim('Coach 27', 480, row(LB, ZVO, '15:00', 1, window=EVE), row(ZVO, LB, '6:50', 2, window=NIGHT)))
CUR = '000350'
line(CUR, [LB, FLO, ZVO],
 sim('Coach 350', 480, row(LB, ZVO, '10:00', 9, window=['8:00', '16:00']), row(ZVO, LB, '3:40', 6, window=NIGHT)))

# ------------------------------------------------------------------------------------------------ Liberec - Frýdlant
CUR = '640'; DE, VPZ = 'Dětřichov', 'Frýdlant, Větrov, požární zbrojnice'
line(CUR, [LB, 'Mníšek, křižovatka', DE, VPZ, F],
 sim('640', 480, row(LB, F, '14:58', 7), row(F, LB, '13:40', 8)),
 sim('640 Dětřichov', 480, row(LB, F, '13:58', 5), row(F, DE, '15:40', 10), row(DE, F, '16:06', 9), row(F, LB, '8:25', 6)))
CUR = '641'
line(CUR, [LB, 'Mníšek, křižovatka', 'Heřmanice [LI]', F],
 sim('641', 60, row(LB, F, '12:43', 9), row(F, LB, '13:08', 12)))
CUR = '645'; KU = 'Kunratice, u mostu'
line(CUR, [IZ, 'Mníšek, křižovatka', KU],
 sim('645', 480, row(IZ, KU, '14:18', 3), row(KU, IZ, '12:38', 4)))
CUR = '669'; HG = 'Habartice, státní hranice'
line(CUR, [IZ, 'Mníšek, křižovatka', FZ, HG],
 sim('669', 480, row(IZ, HG, '14:15', 3), row(HG, IZ, '12:09', 4)))
CUR = '659'; NM = 'Nové Město pod Smrkem, náměstí'; HJ = 'Hejnice, autobusová stanice'
line(CUR, [IZ, 'Oldřichov v Hájích, hostinec', HJ, NM],
 sim('659', 480, row(IZ, NM, '14:15', 3), row(NM, IZ, '12:26', 4)))

# ------------------------------------------------------------------------------------------------ out of Frýdlant
CUR = '650'; BP, SM = 'Bílý Potok, u Krakonoše', 'Bílý Potok, Smědava'
line(CUR, [F, 'Raspenava, křižovatka', HJ, BP],
 sim('650', 120, row(F, BP, '13:13', 17), row(BP, F, '14:06', 20)),
 sim('650 + 651', 120, row(HJ, BP, '12:43', 27, starts=True), row(BP, HJ, '13:03', 30, notvia=[F]), row(HJ, NM, '13:38', [('651', 17, HJ, NM)], lines=['651'], starts=True), back(NM, HJ, 14)),
 sim('650 Smědava', 480, row(HJ, SM, '16:38', [('650', 19, HJ, BP, 10), ('650', 73, BP, SM)], knot=BP), row(SM, HJ, '17:10', [('650', 72, SM, BP, 13), ('650', 22, BP, HJ)], core_to=BP)))
CUR = '651'
line(CUR, [F, 'Raspenava, křižovatka', HJ, 'Lázně Libverda, centrum', NM],
 sim('651', 120, row(F, NM, '12:13', 19), row(NM, F, '13:00', 16, core_to=HJ)))
CUR = '652'
line(CUR, [F, 'Raspenava, křižovatka', NM],
 sim('652 + 651', 120, row(F, NM, '13:45', 3), row(NM, F, '14:23', [('651', 18, NM, F)], lines=['651'], core_to=HJ)))
CUR = '660'; HS = 'Habartice, škola'
line(CUR, [FZ, F, 'Bulovka, střed', HG],
 sim('660', 60, row(FZ, HS, '12:11', '001660/11', core_to=HG), row(HS, FZ, '13:04', '001660/16', knot=HG)))
CUR = '661'; DO = 'Bulovka, Dolní Oldřiš, statek'
line(CUR, [F, 'Bulovka, střed', DO],
 sim('661', 120, row(F, DO, '13:38', 5), row(DO, F, '14:12', 6)))
CUR = '662'; AN, VI = 'Višňová, Andělka', 'Višňová, Víska'
line(CUR, [FN, VI, 'Višňová, železniční stanice', AN],
 sim('662', 90, row(FN, AN, '13:08', 7, knot=VI), row(AN, FN, '13:48', [('662', 10, AN, VI), ('662', 16, VI, FN)], core_to='Višňová, železniční stanice')))
CUR = '670'; SRB = 'Horní Řasnice, Srbská, státní hranice'; JI = 'Jindřichovice pod Smrkem, obecní úřad'
line(CUR, [FZ, F, 'Dolní Řasnice, škola', JI],
 sim('670', 60, row(FZ, JI, '13:10', 17), row(JI, FZ, '13:08', 20)),
 sim('670 Srbská', 480, row(FZ, SRB, '6:30', 5), row(SRB, FZ, '6:57', 10, lay=1), window=['5:00', '13:00']))
CUR = '671'
line(CUR, [FZ, F, 'Dolní Řasnice, škola', NM, JI],
 sim('671', 480, row(FZ, JI, '19:10', 5), back(JI, NM, 20), row(NM, FZ, '14:15', 6)))
CUR = '602'; UD = 'Frýdlant, Údolí, dolní'
line(CUR, [F, UD, VPZ, DE],
 sim('602', 480, row(F, F, '12:25', 2, core_to=UD)))
CUR = '692'; LD = 'Frýdlant, Větrov, Lidový dům'
line(CUR, [F, LD],
 sim('692', 120, row(F, LD, '12:08', 10), row(LD, F, '13:51', 7)))

TX = os.path.join(ROOT, 'authoring', 'texts.py')         # notes, whys, checks: TEXT, CHECKS, EXC, UNMOD, STATE
TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())
for L, x in LINES.items():
    n, w = TEXT.get(L, ('', [''] * len(x['sim']))); x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

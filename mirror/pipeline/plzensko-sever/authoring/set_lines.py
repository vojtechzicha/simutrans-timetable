"""The line designs of the Plzeň-sever · Rokycansko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 22 Dec 2026 for the timetable of Tue 12 Jan 2027 with the simplified-cards rules (kb/rules/bus-sheets.md): one line = one pair of ends = two rows, a plain interval where 4 or
more trips run each way 12:00-20:00, the real minutes every 480 where 3 or fewer do, run-ons ("pokračuje na lince") joined where they repeat or are clean. The reasoning is in
method-check-2026-12-22.md, every run-on in through-links.tsv, the texts in texts.py.
row() types one row: its road and running time are one real trip (path = trip number), or real trips joined end to end (path = [(line, trip, from, to), ...]).
Stop names are exact, so a renamed stop stops the run. Trips are named 'licence/number' where two licences of a line share numbers (055). Edit and rerun scripts/run.py."""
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
    lc, n = str(sp).split('/') if '/' in str(sp) else ('', sp)
    hit = [t for t in T[L] if t['lic'].startswith(lc) and t['sp'] == int(n)]
    assert len(hit) == 1, f'{L} trip {sp}: {len(hit)} trips'
    return hit[0]
def part(L, sp, a, b, call=1):
    """the stops of a real trip from a to b and the minutes to each (first call at a, or its call-th one; last call at b)"""
    t = trip(L, sp); assert a in t['S'], (L, sp, a, t['S']); i = [k for k, x in enumerate(t['S']) if x == a][call - 1]; j = len(t['S']) - 1 - t['S'][::-1].index(b) if b in t['S'] else -1
    assert j > i, (L, sp, a, b, t['S']); return t['S'][i:j + 1], [m - t['times'][i] for m in t['times'][i:j + 1]]
def road(path, fr, to):
    if not isinstance(path, list): path = [(CUR, path, fr, to)]
    st, tm = [], [0]
    for p in path:
        s, m = part(*p[:5]); assert not st or s[0] == st[-1], (st[-1], s[0])
        tm = tm + [tm[-1] + x for x in m[1:]]; st = st + s[1:] if st else s
    assert st[0] == fr and st[-1] == to, (fr, to, st[0], st[-1]); return st, tm
def row(fr, to, at, path, lay=2, lines=None, **k):
    """one timed row: at = its minutes ('H:MM') at fr"""
    st, tm = road(path, fr, to); at = at if isinstance(at, list) else [at]; assert len(at) <= 8
    d = dict(fr=fr, to=to, stops=st, rt=tm[-1], lay=lay, at=at); L = lines or sorted({p[0] for p in path} if isinstance(path, list) else {CUR})
    if L != [CUR]: d['lines'] = L
    d.update(k); return d
def on(L, fr, to, path, note=None):
    """the bus runs straight on as line L with its passengers: the stop where the number changes gets no time"""
    st, tm = road([(L, path, fr, to)] if not isinstance(path, list) else path, fr, to)
    return dict(fr=fr, to=to, stops=st, rt=tm[-1], lines=[L], untimed=True, board=True, note=note or f'numbered {L} from here, the passengers stay on')
def back(fr, to, rt, note='empty, no stops on the way'):
    """an untimed row: the bus goes to where its next trip starts"""
    return dict(fr=fr, to=to, stops=[fr, to], rt=rt, note=note, untimed=True, empty=True)
DAY = ['12:00', '20:00']
def sim(name, every, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=''); w = window or (DAY if every >= 240 else None)
    if w: d['window'] = w
    return d
def line(L, core, *sims, anchor=None):
    al = {s for tr in T.values() for t in tr for s in t['S']}
    for x in core: assert x in al, (L, x)
    assert L not in LINES, L; LINES[L] = dict(core=core, note='', sim=list(sims), **({'anchor': anchor} if anchor else {}))

CAN, HN, DOU, NEM = 'Plzeň, CAN', 'Plzeň, Terminál Hlavní nádraží', 'Plzeň, Doubravka', 'Plzeň, Nemocnice Lochotín'
MT, CHU = 'Město Touškov, centrum', 'Chotíkov, u školy'
MAN, PLA, PLB, PLZ, KRA, KRZ = 'Manětín, náměstí', 'Plasy', 'Plasy, Babinská', 'Plasy, železniční stanice', 'Kralovice', 'Kralovice, Žatecká'
RO, RAD, RAZ, KAZ, ZB = 'Rokycany, autobusové nádraží', 'Radnice, náměstí', 'Radnice, ZŠ', 'Kařez, železniční zastávka', 'Zbiroh, náměstí'

# ================================================================================================ Vejprnice, Tlučná, Nýřany
CUR = '055'; TLU = 'Tlučná, konečná'
line(CUR, [CAN, 'Vejprnice, Pod farou', 'Tlučná, ZŠ', TLU], sim('055', 40, row(CAN, TLU, '14:10', '440055/17'), row(TLU, CAN, '14:40', '440055/18')))

CUR = '066'; VEJ = 'Vejprnice, U hřiště'
line(CUR, [CAN, 'Vejprnice, Pod farou', VEJ], sim('066', 40, row(CAN, VEJ, '14:30', 21), row(VEJ, CAN, '14:28', 12)))

CUR = '531'; HH, OST, PRE, NYN, KBE = 'Heřmanova Huť', 'Kostelec, Ostrov, průmyslová zóna II', 'Přehýšov', 'Nýřany, nádraží', 'Kbelany, rozcestí 0.3'
line(CUR, [CAN, 'Vejprnice, Pod farou', NYN, PRE, HH, OST],
 sim('531', 480, row(CAN, HH, ['13:45', '16:45', '18:45'], 11, core_to=NYN, notvia=['Hněvnice']), row(HH, CAN, ['15:35', '17:41', '19:45'], 20, notvia=['Hněvnice'])),
 sim('531 Hněvnice', 480, row(CAN, HH, '13:10', 9, via=['Hněvnice']), row(HH, CAN, '14:02', [('531', 14, HH, 'Hněvnice'), ('531', 8, 'Hněvnice', KBE), ('531', 14, KBE, CAN)], via=['Hněvnice'], lay=1)),
 sim('531 Kostelec', 480, row(CAN, OST, '12:50', 53), row(OST, CAN, '14:20', 54), row(CAN, PRE, '15:07', 13), row(PRE, CAN, '16:27', 16)))

CUR = '532'; MYS, DOB = 'Myslinka', 'Nýřany, Doubrava'
line(CUR, [CAN, 'Vochov', 'Kozolupy', MYS, DOB],
 sim('532', 480, row(CAN, MYS, ['13:30', '15:30'], 5), row(MYS, CAN, ['13:55', '15:55'], 8), row(CAN, DOB, ['14:25', '16:25'], 7), row(DOB, CAN, ['14:55', '16:55'], 10)))

CUR = '533'; UPZ, DIO = 'Úherce, Průmyslová zóna', 'Nýřany, DIOSS'
line(CUR, [NYN, DOB, UPZ, MYS, MT],
 sim('533 + 537', 480, row(NYN, DOB, '12:58', 21), row(DOB, UPZ, '13:10', 16), row(UPZ, MT, '14:12', 23), row(MT, NYN, '15:17', 22), on('537', NYN, DIO, 7), row(DIO, NYN, '16:10', [('537', 8, DIO, NYN)])),
 sim('533 Doubrava', 480, row(NYN, DOB, '16:25', 29), row(DOB, NYN, '17:05', 26)))

CUR = '537'; STR = 'Stříbro, autobusová stanice'
line(CUR, [NYN, DIO, HH, 'Kladruby, u školy', STR],
 sim('537', 480, row(NYN, STR, ['9:40', '11:40'], 3), row(STR, NYN, ['9:30', '11:37'], 4)))

CUR = '521'; BOR, NYS, ZBU = 'Plzeň, Bory', 'Nýřany, sídliště', 'Zbůch, náměstí'
line(CUR, [HN, BOR, 'Líně', ZBU, 'Úherce', NYN, NYS, DIO],
 sim('521', 60, row(BOR, NYS, '15:20', 24, core_to=ZBU, notvia=[UPZ]), row(NYS, BOR, '15:10', 25, notvia=[UPZ])),
 sim('521 DIOSS', 480, row(BOR, DIO, '13:10', 18), row(DIO, BOR, '14:12', 23), row(BOR, ZBU, '15:40', 20, via=['Líně, sídliště']), row(ZBU, BOR, '16:06', 19, lay=1)), anchor='16:00')

# ================================================================================================ Město Touškov, Pernarec, Úterý, Úněšov
CUR = '371'; KUS, NOV = 'Město Touškov, Kůští', 'Město Touškov, Novem Car'
line(CUR, [CAN, 'Plzeň, Radčice', MT, 'Čeminy', KUS],
 sim('371', 60, row(CAN, KUS, '14:30', 18, core_to='Čeminy'), row(KUS, CAN, '14:55', 21)),
 sim('371 Novem Car', 480, row(CAN, KUS, '13:25', 14, via=[NOV]), row(KUS, CAN, '14:05', 17, via=[NOV]), row(CAN, MT, '18:05', 2, via=['Vochov']), row(MT, CAN, '19:04', 29, via=['Vochov'])), anchor='15:30')

CUR = '369'; PNO = 'Pňovany'
line(CUR, [CAN, MT, 'Plešnice', PNO],
 sim('371 + 369', 480, row(CAN, MT, '12:00', [('371', 32, CAN, MT)], via=['Vochov']), on('369', MT, MT, 3), row(MT, MT, '13:50', 5, core_to=PNO), row(MT, MT, '15:13', 7, core_to=PNO), row(MT, CAN, '16:20', [('371', 37, MT, CAN)])))

CUR = '534'
line(CUR, [CAN, 'Plzeň, Malesice', MT], sim('534', 480, row(CAN, MT, '13:00', 1), row(MT, CAN, '13:21', 2, lay=1)))
CUR = '535'
line(CUR, [MT, 'Plzeň, Malesice', CHU], sim('535', 480, row(MT, CHU, ['13:05', '14:50'], 5), row(CHU, MT, ['13:20', '15:02'], 4, lay=1)))

CUR = '370'; VSE, UNI = 'Všeruby [PS]', 'Plzeň, Univerzita'
line(CUR, [VSE, 'Čeminy', MT, UNI], sim('370', 480, row(VSE, UNI, ['13:05', '15:05'], 3), row(UNI, VSE, ['14:25', '16:15'], 4)))

CUR = '368'; PER, LIP, PLN = 'Pernarec', 'Líšťany, Lipno', 'Ostrov u Bezdružic, Pláň'
line(CUR, [CAN, MT, 'Újezd nade Mží', 'Líšťany', PER, 'Křelovice', PLN],
 sim('368', 180, row(CAN, PER, '15:45', 22), row(PER, CAN, '13:40', 17)),
 sim('368 Lipno', 180, row(CAN, PER, '14:00', 14), row(PER, CAN, '15:00', 17)),
 sim('368 Pláň', 480, row(CAN, PLN, '15:00', 16), row(PLN, CAN, '16:30', 21)), anchor='15:30')

CUR = '361'; UTE, KRS = 'Úterý, sídliště', 'Krsy'
line(CUR, [HN, 'Chotíkov', VSE, 'Úněšov', 'Ostrov u Bezdružic', KRS, UTE],
 sim('361', 240, row(HN, UTE, '17:10', 22, core_to=KRS), row(UTE, HN, '15:44', 17, core_to='Úněšov')),
 sim('361 Chrančovice', 240, row(HN, UTE, '15:10', 16, core_to=KRS), row(UTE, HN, '17:44', 17, core_to='Úněšov')),
 sim('361 Krsy', 480, row(HN, KRS, '12:50', 12), row(KRS, HN, '14:15', 19)))

CUR = '323'; KV = 'Karlovy Vary, terminál'
line(CUR, [HN, 'Chotíkov, spalovna', 'Úněšov', 'Toužim, autobusová stanice', 'Bečov nad Teplou', KV], sim('323', 120, row(HN, KV, '14:05', 7), row(KV, HN, '14:10', 12)))

CUR = '363'; ZAH, HUR = 'Zahrádka', 'Zahrádka, Hůrky'
line(CUR, [NEM, 'Chotíkov', VSE, 'Kunějovice', ZAH, HUR],
 sim('363', 60, row(NEM, HUR, '15:40', 14, core_to=ZAH), row(HUR, NEM, '15:40', 21)), anchor='16:00')

CUR = '364'; HBA, HBS = 'Horní Bříza, autobusová stanice', 'Horní Bříza, sídliště'
line(CUR, [HBA, 'Žilov', 'Nekmíř', VSE], sim('364', 480, row(HBA, VSE, ['12:30', '14:30'], 2), row(VSE, HBS, ['12:59', '14:59'], [('364', 1, VSE, HBS, 2)]), back(HBS, HBA, 2)))

CUR = '362'; HBE, LEK = 'Horní Bělá', 'Ledce, kulturní dům'
line(CUR, [NEM, 'Ledce, kulturní dům', 'Žilov', 'Nekmíř', HBE], sim('362', 60, row(NEM, HBE, '15:16', 16, core_to='Ledce, kulturní dům'), row(HBE, NEM, '15:09', 17, core_to='Ledce, kulturní dům')),
 sim('362 Třemošná', 480, row(NEM, LEK, '13:10', 32, via=['Třemošná, sídliště']), row(LEK, NEM, '13:39', 9, via=['Třemošná, Belgická'])))

# ================================================================================================ Horní Bříza, Dolní Bělá, Manětín, Nečtiny
CUR = '322'; SLU, DBE, PCH, NEC = 'Horní Bříza, Sluneční údolí', 'Dolní Bělá', 'Nečtiny, Plachtín', 'Nečtiny'
line(CUR, [CAN, 'Horní Bříza', DBE, HBE, MAN, NEC, PCH],
 sim('322 + 367', 60, row(CAN, MAN, '15:30', [('322', 35, CAN, DBE), ('322', 21, DBE, MAN)], core_to=DBE), on('367', MAN, PCH, 9), row(PCH, MAN, '15:02', [('367', 20, PCH, MAN)], lines=['367', '322']), on('322', MAN, CAN, [('322', 30, MAN, SLU), ('322', 42, SLU, CAN)])),
 sim('322 Horní Bělá', 120, row(CAN, HBE, '14:00', 23, core_to=DBE), row(HBE, CAN, '14:58', 36)), anchor='15:30')

CUR = '367'; UNE = 'Úněšov'
line(CUR, [MAN, NEC, PCH, UNE], sim('367', 480, row(MAN, UNE, '15:13', 9), row(UNE, MAN, '15:45', 12)))

CUR = '365'; KZN = 'Kaznějov'
line(CUR, [HUR, HBE, DBE, 'Mrtník', KZN, PLA, UNE],
 sim('365', 480, row(HUR, PLA, '12:17', 8, core_to='Mrtník'), row(PLA, HUR, '12:53', 7), row(HUR, KZN, '13:37', 10, core_to='Mrtník'), row(KZN, HUR, '14:30', 9)),
 sim('365 + 367', 480, row(HUR, PLA, '15:27', 12), row(PLA, UNE, '16:23', 13), on('367', UNE, NEC, 16), on('367', NEC, HUR, [('367', 9, NEC, UNE), ('365', 4, UNE, HUR)], note='straight back with passengers, no real bus')))

CUR = '366'; BZD, UTN = 'Bezdružice, autobusová stanice', 'Úterý, Na točně'
line(CUR, [MAN, 'Bezvěrov, Služetín', UTN, BZD],
 sim('366', 480, row(MAN, BZD, '12:50', 7), row(BZD, MAN, '14:18', 8), row(MAN, UTN, '15:30', 9), row(UTN, MAN, '16:38', 12)))

# ================================================================================================ Třemošná, Kaznějov, Plasy, Kralovice
CUR = '321'; KRC, KOZ = 'Kralovice, ČSAD', 'Kožlany, u školy'
line(CUR, [CAN, 'Třemošná, ZŠ', 'Kaznějov', PLA, KRA, KRC, KOZ],
 sim('321', 60, row(CAN, KRC, '14:35', 41, core_to=KRA), back(KRC, KRZ, 2), row(KRZ, CAN, '14:13', 42, core_to=PLA)),
 sim('321 Kožlany', 120, row(CAN, KOZ, '15:05', 35, core_to=KRA), row(KOZ, CAN, '15:37', 36, core_to=KRA)))

CUR = '334'; OKO, DON = 'Plzeň, Okounová', 'Dobříč, náves'
line(CUR, [OKO, 'Třemošná, ZŠ', DON],
 sim('334', 480, row(OKO, DON, ['15:10', '16:10'], 13), row(DON, OKO, ['15:36', '16:36'], 14)))

CUR = '335'
line(CUR, [HBS, 'Třemošná, ZŠ', OKO, UNI], sim('335', 480, row(HBS, UNI, '12:57', 3), row(UNI, HBS, '14:12', 4)))

CUR = '333'; NYE = 'Hromnice, Nynice'
line(CUR, [HBS, 'Třemošná, ZŠ', 'Česká Bříza', 'Hromnice', NYE],
 sim('333', 480, row(HBS, NYE, '12:45', 5), row(NYE, HBS, '13:26', 8, lay=1), row(HBS, NYE, '14:25', 11), row(NYE, HBS, '15:08', 12, lay=1)))

CUR = '341'; KOP, KZP = 'Kopidlo', 'Kaznějov, Prefa'
line(CUR, [PLB, KZN, 'Obora [PS]', 'Dobříč', 'Koryta [PS]', KOP, KRA],
 sim('341', 120, row(PLB, KOP, '15:07', 16, core_to='Koryta [PS]'), row(KOP, PLB, '16:16', [('341', 25, KOP, 'Koryta [PS]'), ('341', 21, 'Koryta [PS]', PLB)], core_to=KZN)),
 sim('341 Kralovice', 480, row(KRA, KZP, '12:45', 17), row(KZP, KRA, '14:28', 14), row(KRA, KZN, '15:36', 23), row(KZN, KRA, '16:12', 20)))

CUR = '342'; NEB = 'Plasy, Nebřeziny'
line(CUR, [PLZ, PLA, 'Plasy, Babina', KOP, KRA], sim('342', 90, row(PLZ, KRA, '13:55', 16, core_to='Plasy, Babina'), row(KRA, PLZ, '14:36', [('342', 7, KRA, NEB), ('342', 15, NEB, PLZ)], core_to=PLZ)))

CUR = '343'; LOM = 'Plasy, Lomnička'
line(CUR, [PLZ, PLA, LOM], sim('343', 480, row(PLZ, LOM, '15:07', 3), row(LOM, PLZ, '15:24', [('343', 4, LOM, PLA), ('344', 10, PLA, PLZ)], core_to=PLA, lines=['343'])))

CUR = '344'; VRR = 'Pláně, Vrážné, rozcestí'
line(CUR, [PLZ, PLB, 'Pláně', 'Hvozd, rozcestí', MAN],
 sim('344', 90, row(PLZ, MAN, '13:57', 5, core_to='Pláně'), row(MAN, PLZ, '14:53', [('344', 14, MAN, VRR), ('344', 10, VRR, PLZ)], core_to='Pláně')))

CUR = '345'; ZIH, CHR, LUB = 'Žihle, železniční stanice', 'Mladotice, Chrášťovice', 'Lubenec, Karlovarská'
line(CUR, [PLZ, 'Mladotice', CHR, ZIH, 'Blatno [LN]', LUB],
 sim('345', 120, row(PLZ, ZIH, '15:04', 23, core_to='Mladotice'), row(ZIH, PLZ, '14:10', 14)),
 sim('345 Mladotice', 120, row(PLZ, CHR, '14:06', 19, core_to='Mladotice'), row(CHR, PLZ, '15:17', 8, core_to=PLA)),
 sim('345 Lubenec', 120, row(ZIH, LUB, '15:04', 15, core_to='Tis u Blatna, Kračín'), row(LUB, ZIH, '14:23', 20)))

CUR = '351'; LIB, KZJ, LED = 'Liblín', 'Kozojedy', 'Kozojedy, Lednice'
line(CUR, [KRA, 'Bohy, točna', KZJ, LIB],
 sim('351', 480, row(KRA, LIB, ['12:02', '15:45'], [('351', 13, KRA, LED), ('351', 9, LED, LIB)], core_to=KZJ), row(LIB, KRA, ['12:50', '16:23'], 14, core_to=KRA),
     row(KRA, LIB, ['14:20', '17:20'], 15, core_to=KZJ), row(LIB, KRA, ['14:42', '17:45'], [('351', 14, LIB, KZJ), ('351', 16, KZJ, KRA)], core_to=KRA)))

CUR = '352'; SLA = 'Slatina [PS]'
line(CUR, [KRA, KOZ, 'Černíkovice', 'Chříč', SLA],
 sim('352', 160, row(KRA, SLA, '13:40', 25, core_to='Chříč'), row(SLA, KRA, '14:19', 21, core_to=KOZ), row(KRA, KRA, '15:06', 31, core_to=SLA)))

CUR = '354'; STI, RAB = 'Štichovice, náves', 'Manětín, Rabštejn nad Střelou'
line(CUR, [KRA, 'Mladotice', 'Štichovice, rozcestí', MAN, RAB],
 sim('354', 120, row(KRA, MAN, '14:10', 7), row(MAN, KRA, '15:05', 6)),
 sim('354 Rabštejn', 480, row(MAN, STI, ['13:50', '15:50'], 12), row(STI, RAB, ['14:07', '16:07'], 13, core_to=RAB), row(RAB, MAN, ['14:48', '16:50'], 16)))

CUR = '355'
line(CUR, [KRA, 'Sedlec', 'Potvorov', ZIH], sim('355', 480, row(KRA, ZIH, ['12:30', '13:30', '16:15', '18:20'], 19), row(ZIH, KRA, ['13:03', '15:05', '17:05', '18:50'], 14)))

CUR = '683'; VLI = 'Vysoká Libyně'
line(CUR, [KRA, KRC, VLI], sim('683', 480, row(KRA, VLI, ['12:58', '15:10'], 11), row(VLI, KRA, ['13:11', '15:22'], 12, lay=1)))

# ================================================================================================ Zruč, Liblín, Dýšina, Chrást, Tymákov
CUR = '331'; NAD = 'Nadryby'
line(CUR, [HN, 'Zruč-Senec, rozcestí', 'Druztová', 'Dolany [PS]', NAD], sim('331', 60, row(HN, NAD, '14:45', 14, core_to='Zruč-Senec, rozcestí'), row(NAD, HN, '14:31', 13, core_to=HN)))

CUR = '332'; CHM, BRZ = 'Hromnice, Chotiná, u mostu', 'Kozojedy, Břízsko'
line(CUR, [HN, 'Česká Bříza', 'Hromnice, Žichlice', CHM, 'Kaceřov', KZJ, LIB],
 sim('332', 120, row(HN, LIB, '15:15', [('332', 11, HN, BRZ), ('332', 17, BRZ, LIB)], core_to='Hromnice, Nynice'), row(LIB, HN, '14:32', 22)),
 sim('332 Chotiná', 120, row(HN, CHM, '14:15', 15, core_to='Česká Bříza'), row(CHM, HN, '15:33', 28, core_to=HN)))

CUR = '253'; NHU, KYS, CHL = 'Dýšina, Nová Huť', 'Kyšice, obecní úřad', 'Chrást, Lidový dům'
line(CUR, [DOU, KYS, 'Dýšina, náves', NHU, CHL],
 sim('253', 60, row(DOU, NHU, '14:40', 19), row(NHU, DOU, '15:11', 46)),
 sim('253 Kyšice', 480, row(DOU, KYS, ['15:20', '16:22', '17:22'], 23, notvia=['Dýšina, náves']), row(KYS, DOU, ['15:40', '16:40', '17:40'], 24, notvia=['Dýšina, náves'])),
 sim('253 Chrást', 480, row(DOU, CHL, ['13:25', '18:10'], 17), row(CHL, DOU, ['14:01', '18:39'], 6)))

CUR = '336'; TYM, LHU, SPN, SPS = 'Tymákov, garáž ČSAD konečná', 'Lhůta', 'Starý Plzenec, nádraží', 'Starý Plzenec, u školy'
line(CUR, [HN, 'Letkov', 'Tymákov, obecní úřad', TYM, LHU, SPN],
 sim('336', 90, row(HN, LHU, '14:45', 23), row(LHU, HN, '15:35', 28)),
 sim('336 Tymákov', 90, row(HN, TYM, '15:30', 29, core_to='Tymákov, obecní úřad'), row(TYM, HN, '14:57', 30, core_to=HN)),
 sim('336 Starý Plzenec', 480, row(HN, SPN, ['12:50', '15:15'], 17), back(SPN, SPS, 2), row(SPS, HN, ['13:55', '16:03'], 24)))

# ================================================================================================ Rokycany: Plzeň, Radnice, Volduchy
CUR = '221'
line(CUR, [HN, CHL, 'Bušovice', 'Břasy, obecní úřad', RAD], sim('221', 120, row(HN, RAD, '14:10', 12), row(RAD, HN, '15:08', 17)))

CUR = '231'; VOL, BUK, SME, OSO, VIT = 'Volduchy', 'Bušovice, konečná', 'Smědčice', 'Osek, Sokolovna', 'Osek, Vitinka'
line(CUR, [HN, CHL, 'Bušovice', VIT, OSO, VOL],
 sim('231', 120, row(HN, VOL, '15:10', 14), row(VOL, HN, '14:05', 11)),
 sim('231 Bušovice', 480, row(HN, BUK, ['14:32', '15:30', '16:38', '17:40'], 112, core_to=CHL, notvia=[OSO]), row(BUK, HN, ['15:02', '16:00', '17:08', '18:18'], 111, core_to=HN)))

CUR = '232'; OSL = 'Osek, Lidový dům'
line(CUR, [RO, 'Svojkovice [RO]', VOL, OSL],
 sim('232', 60, row(RO, OSL, '14:38', 20, core_to=VOL), row(OSL, RO, '15:02', 23)),
 sim('232 + 231', 480, row(RO, VOL, ['13:05', '15:05'], 16), on('231', VOL, SME, 13), row(SME, OSO, ['13:39', '15:45'], [('231', 14, SME, OSO)], core_to=OSO, lines=['231']), on('223', OSO, RO, 27)))

CUR = '223'; ZVI, PR2 = 'Zvíkovec', 'Podmokly, rozcestí 2.0'
line(CUR, [RO, OSL, 'Břasy, závod', RAD, 'Hlohovice', 'Mlečice', ZVI],
 sim('223', 120, row(RO, ZVI, '15:40', 20), row(ZVI, RO, '16:17', [('223', 19, ZVI, PR2), ('223', 29, PR2, RAD), ('223', 37, RAD, RO)])),
 sim('223 Radnice', 120, row(RO, RAD, '14:40', 14), row(RAD, RO, '15:56', 25)), anchor='15:30')

CUR = '224'
line(CUR, [RO, 'Holoubkov', 'Mýto, náměstí', 'Těškov', ZB], sim('224', 60, row(RO, ZB, '14:35', 14), row(ZB, RO, '14:46', 19)))

CUR = '222'; CHZ = 'Cheznovice, Obecní úřad'
line(CUR, [HN, 'Ejpovice', RO, 'Dobřív', 'Strašice [RO], Obecní úřad', CHZ],
 sim('222', 120, row(HN, CHZ, '14:45', 18), row(CHZ, HN, '15:15', 17)),
 sim('222 Rokycany', 120, row(RO, CHZ, '14:11', 16), row(CHZ, RO, '14:52', 19)))

CUR = '233'; KLA, HRS, TRI, VIO, POD = 'Kladruby [RO]', 'Kladruby, Hřešihlavy', 'Kladruby, Třímany', 'Kladruby, Vítání', 'Podmokly [RO]'
line(CUR, [RAZ, RAD, 'Hlohovice', KLA, TRI, POD],
 sim('233', 480, row(RAZ, TRI, ['12:13', '15:13', '17:13'], [('233', 5, RAZ, HRS), ('233', 9, HRS, TRI)], core_to=KLA), row(TRI, RAZ, ['12:47', '15:47', '17:47'], [('233', 12, TRI, RAD), ('233', 8, RAD, RAZ)], core_to=RAD)),
 sim('233 + 223', 480, row(RAZ, VIO, '13:10', [('233', 7, RAZ, KLA), ('233', 10, KLA, VIO)], core_to=KLA), on('223', VIO, POD, 36), row(POD, RAZ, '14:10', [('223', 35, POD, RAD), ('233', 8, RAD, RAZ)], core_to=RAD, lines=['223'])))

CUR = '234'; RZS = 'Radnice, železniční stanice'
line(CUR, [RAZ, RAD, 'Němčovice', 'Bujesily', LIB],
 sim('234', 120, row(RAZ, LIB, '14:12', 6, core_to='Němčovice'), row(LIB, RAD, '14:48', 11, notvia=['Bujesily']), row(RAD, LIB, '15:12', 10, notvia=['Němčovice'], core_to='Bujesily'), row(LIB, RAZ, '15:43', [('234', 9, LIB, RAD), ('234', 10, RAD, RAZ)], core_to='Bujesily', via=['Bujesily'])), anchor='16:00')

CUR = '235'; STU, DAR, UHR = 'Břasy, Stupno, železniční stanice', 'Břasy, Darová', 'Břasy, u hřiště'
line(CUR, [STU, UHR, DAR], sim('235', 480, row(STU, DAR, ['13:15', '14:52', '15:57'], 8, core_to='Břasy, Vranovice'), row(DAR, STU, ['13:40', '15:25', '16:20'], 11, core_to=UHR)))

CUR = '236'; SKO = 'Skomelno'
line(CUR, [RAZ, RAD, SKO], sim('236', 480, row(RAZ, SKO, ['12:13', '13:13', '15:13', '16:10'], 8, core_to='Přívětice'), row(SKO, RAZ, ['12:26', '13:26', '15:26', '16:23'], [('236', 11, SKO, RAD), ('233', 8, RAD, RAZ)], core_to=RAD, lay=1, lines=['236'])))

CUR = '237'; ZBZ, SEB = 'Zbiroh, závod', 'Sebečice'
line(CUR, [RAD, 'Vejvanov', SEB, ZBZ], sim('237', 480, row(RAD, ZBZ, '14:09', 5), row(ZBZ, RAD, '14:38', 6, lay=1), row(RAD, SEB, '16:11', 7), row(SEB, RAD, '16:27', 8, lay=1)))

CUR = '238'; JPZ = 'Rokycany, základní škola Jižní předměstí'
line(CUR, [RO, 'Litohlavy, náves', 'Klabava', JPZ],
 sim('238', 120, row(RO, RO, '14:40', 23, core_to='Litohlavy, náves'), back(RO, JPZ, 3), row(JPZ, RO, '13:45', 21, core_to='Litohlavy, náves')), anchor='16:00')

CUR = '245'; NEV = 'Nevid'
line(CUR, [RO, 'Raková, Jednota', NEV], sim('245', 60, row(RO, NEV, '14:10', 16), row(NEV, RO, '14:27', 9, lay=1)))

# ================================================================================================ Zbiroh, Kařez, Zvíkovec, Chříč
CUR = '240'; CEK, CHC = 'Cekov', 'Chříč'
line(CUR, [CEK, KAZ, ZB, 'Terešov', 'Mlečice', ZVI, CHC],
 sim('240 + 241', 480, row(CEK, KAZ, ['12:43', '15:15'], [('241', 21, CEK, KAZ)], lines=['241']), on('240', KAZ, ZVI, 9), row(ZVI, KAZ, ['13:56', '16:29'], 12, lay=1, notvia=[CHC]), on('241', KAZ, CEK, 2)),
 sim('240 + 241 Chříč', 480, row(CHC, KAZ, ['13:15', '15:45', '18:25'], 22), on('241', KAZ, CEK, 18), row(CEK, KAZ, ['14:15', '17:15', '19:20'], [('241', 21, CEK, KAZ)], lines=['241']), on('240', KAZ, CHC, [('240', 15, KAZ, ZVI), ('240', 13, ZVI, CHC)])))

CUR = '241'; LIS = 'Líšná [RO]'
line(CUR, [LIS, ZB, KAZ, CEK], sim('241', 60, row(LIS, KAZ, '15:03', 32, core_to=ZB), row(KAZ, LIS, '15:42', 33, core_to=ZB)))

CUR = '239'; HRN, HOL, DBV = 'Hrádek [RO], Nová Huť', 'Holoubkov', 'Dobřív'
line(CUR, [HOL, 'Hůrky, Obecní úřad', DBV, HRN], sim('239', 480, row(HOL, HRN, ['13:51', '15:45'], [('239', 7, HOL, DBV), ('239', 1, DBV, HRN)], core_to='Hůrky, Obecní úřad'), row(HRN, HOL, ['14:17', '16:11'], 6)))

CUR = '242'; MYT = 'Mýto, náměstí'
line(CUR, [MYT, 'Medový Újezd, u pomníku', HOL], sim('242', 480, row(MYT, HOL, ['12:40', '13:40', '15:30'], 5), row(HOL, MYT, ['12:57', '14:50', '15:45'], 8)))

CUR = '243'; HRA, MLE = 'Hradiště [RO], ves', 'Mlečice'
line(CUR, [ZVI, HRA, 'Čilá', MLE], sim('243', 480, row(ZVI, HRA, '7:12', 1), row(HRA, MLE, '7:25', 2, lay=1), back(MLE, ZVI, 12)))

CUR = '247'; OSA, MYZ = 'Mýto, Kařízek, osada', 'Mýto, Základní škola'
line(CUR, [MYT, OSA], sim('247', 480, row(MYZ, OSA, '7:28', [('242', 8, MYZ, MYT), ('247', 4, MYT, OSA)], lines=['247']), row(OSA, MYZ, '7:40', 3)))

# ================================================================================================ Hrádek, Mirošov, Borovno, Spálené Poříčí, Blovice
CUR = '244'; BRV = 'Borovno'
line(CUR, [RO, 'Hrádek [RO], kulturní dům', 'Mirošov', 'Skořice', 'Spálené Poříčí', BRV],
 sim('244', 180, row(RO, BRV, '13:45', 9, core_to='Mirošov'), row(BRV, RO, '15:20', 16)),
 sim('244 Příkosice', 180, row(RO, BRV, '15:15', 7, core_to='Mirošov'), row(BRV, RO, '13:50', 16)))

CUR = '437'; BLO, SPP, LPN = 'Blovice, železniční stanice', 'Spálené Poříčí', 'Spálené Poříčí, Lipnice, železniční stanice'
line(CUR, [RO, 'Mirošov, náměstí', SPP, BLO],
 sim('437', 480, row(RO, BLO, ['12:45', '14:50', '18:05'], 10, core_to=SPP), row(BLO, RO, ['13:55', '15:55', '19:42'], [('437', 17, BLO, SPP), ('437', 13, SPP, RO)], core_to=SPP)),
 sim('437 Lipnice', 480, row(BLO, LPN, '15:45', 17, core_to=SPP), row(LPN, BLO, '16:18', 16, core_to=SPP)))

# ================================================================================================ MHD Rokycany
CUR = '475211'; NMO = 'Rokycany, nemocnice'
line(CUR, [RO, JPZ, NMO], sim('MHD Rokycany 211', 60, row(RO, NMO, '14:50', 33), row(NMO, RO, '14:30', 24)))

if os.path.exists(os.path.join(ROOT, 'authoring', 'texts.py')): exec(open(os.path.join(ROOT, 'authoring', 'texts.py'), encoding='utf-8').read())     # notes, whys, checks: TEXT, CHECKS, EXC, UNMOD, STATE
else: TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
for L, x in LINES.items():
    if L not in TEXT: print('no text for', L); continue
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']), '| no design:', sorted(set(T) - set(LINES)))

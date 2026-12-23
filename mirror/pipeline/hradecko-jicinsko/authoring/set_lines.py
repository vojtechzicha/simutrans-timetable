"""The line designs of the Hradecko · Jičínsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Redesigned by hand on 22 Dec 2026 on the timetable of Tue 12 Jan 2027 (simplified cards: plain intervals, or the real minutes where a line has three trips or fewer);
the reasoning is in method-check-2026-12-22.md. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.
A trip is named by its number and, where a line has two or three licences, the first three digits of its licence (sp=(15, '662')).
A leg takes its stops and its running time from one real trip (sp). Edit and rerun scripts/run.py."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
CUR = None
def S(key):
    pool = sorted({s for t in T[CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    assert len(hit) == 1, f'{CUR} {key}: {hit}'
    return hit[0]
def trip(sp, L=None):
    """one real trip: its number, or (number, first three digits of its licence)"""
    sp, lic = sp if isinstance(sp, tuple) else (sp, None)
    hit = [t for t in T[L or CUR] if t['sp'] == sp and (lic is None or t['lic'].startswith(lic))]
    assert len(hit) == 1, f'{L or CUR} trip {sp} {lic}: {len(hit)}'
    return hit[0]
def part(sp, fr, to, L=None):
    """the stops and the running time of one real trip between two of its stops (first call at fr, last call at to)"""
    t = trip(sp, L); i = t['S'].index(fr); j = len(t['S']) - 1 - t['S'][::-1].index(to); assert i < j, (CUR, sp, fr, to)
    return t['S'][i:j + 1], t['times'][j] - t['times'][i]
def leg(fr, to, at=None, sp=None, **k):
    """fr -> to at the minute(s) `at` ('H:MM'); no `at`: the bus runs on from the leg before. sp: the real trip whose stops and running time it takes."""
    d = dict(fr=S(fr), to=S(to))
    if sp:
        st, rt = part(sp, d['fr'], d['to']); k.setdefault('stops', st); k.setdefault('rt', rt)
    if at is not None: d['at'] = at if isinstance(at, list) else [at]
    for x in ('via', 'notvia', 'stops_via'):
        if x in k: k[x] = [S(v) for v in k[x]]
    for x in ('core_to', 'knot'):
        if x in k: k[x] = S(k[x])
    if at is None and 'knot_at' not in k: k['untimed'] = True
    d.update(k); return d
def plus(stops, new, after):
    """a stop put on a trip's road: other trips of the line call there on the same road, in the same minutes"""
    i = stops.index(S(after)) + 1; return stops[:i] + [S(new)] + stops[i:]
def leg8(L, *a, **k):
    """a leg run as another line: the number changes (its trips are read from that line)"""
    global CUR
    me, CUR = CUR, L
    try: return leg(*a, lines=[L], **k)
    finally: CUR = me
def empty(fr, to, rt):
    """a run without passengers between two stops of the line (no stops on the way)"""
    fr, to = S(fr), S(to)
    return dict(fr=fr, to=to, untimed=True, empty=True, stops=[fr, to], rt=rt, note='empty, no stops on the way')
def sim(name, every, why, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window: d['window'] = window
    return d
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def C(key):
    """a core point: a stop of the line, or (on a joint card) the exact name of a stop of the line it runs on as"""
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def line(L, core, note, *sims, anchor=None):
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

HK, NB, NE = 'Hradec Králové, Terminál HD', 'Nový Bydžov, Terminál HD', 'Nechanice, náměstí'
CHZ, CHS = 'Chlumec nad Cidlinou, železniční stanice', 'Chlumec nad Cidlinou, sokolovna'
JA, JH, JP, JT = 'Jičín, autobusová stanice', 'Jaroměř, Husova', 'Jaroměř, pod náměstím', 'Jaroměř, Terminál HD'
HO, NP, LB = 'Hořice, autobusová stanice', 'Nová Paka, autobusová stanice', 'Lázně Bělohrad, náměstí'
HOR, DK, PE = 'Hořiněves, hospoda U Šáfrů', 'Dvůr Králové nad Labem, autobusová stanice', 'Pecka, náměstí'
SPZ, SPU = 'Stará Paka, železniční stanice', 'Stará Paka, Ústí, točna'

# ------------------------------------------------------------------------------------------------ from Hradec Králové to Nový Bydžov, Nechanice and Chlumec
CUR = '101'
line(CUR, [HK, NE, NB], '',
 sim('101', 60, '', leg(HK, NB, '13:05', sp=17), leg(NB, HK, '13:05', sp=26)),
 sim('101 fast', 60, '', leg(HK, NB, '14:45', notvia=['Dolní Přím, pošta'], sp=23), leg(NB, HK, '15:35', sp=30)),
 sim('101 Měník', 480, '', leg(NB, 'Měník, Libeň', '13:55', sp=52), leg('Měník, Libeň', NB, '6:51', sp=51), window=['6:30', '14:30']),
 sim('101 Přím', 480, '', leg(HK, NE, '14:55', via=['Dolní Přím, Horní Přím'], sp=25), leg(NE, HK, '15:27', via=['Dolní Přím, Horní Přím'], sp=16), window=['14:30', '16:00']), anchor='16:30')
CUR = '102'
line(CUR, [HK, 'Libčany, pošta', 'Boharyně, Trnava,', NB], '',
 sim('102', 80, '', leg(HK, NB, '15:40', sp=25), leg(NB, HK, '14:05', sp=20)), anchor='15:00')
CUR = '103'
line(CUR, [HK, 'Roudnice, střed', 'Kosice', CHZ], '',
 sim('103', 80, '', leg(HK, CHZ, '13:20', core_to='Kosice', sp=13), leg(CHZ, HK, '14:40', sp=14)), anchor='14:30')
CUR = '104'
line(CUR, [HK, 'Roudnice, střed', 'Kunčice, obecní úřad', NE], '',
 sim('104', 160, '', leg(HK, NE, '15:00', sp=13), leg(NE, HK, '13:13', sp=16)))
CUR = '105'
line(CUR, [HK, NE, 'Myštěves', NB], '',
 sim('105', 120, '', leg(HK, NB, '15:25', core_to='Myštěves', sp=19), leg(NB, HK, '15:45', sp=22)),
 sim('105 Nerošov', 240, '', leg(HK, NB, '14:25', core_to='Myštěves', sp=17), leg(NB, HK, '17:15', sp=20)))
CUR = '106'
line(CUR, [HK, 'Všestary, Bříza, náves', 'Třesovice, prodejna', NE], '',
 sim('106', 90, '', leg(HK, NE, '13:17', sp=9), leg(NE, HK, '14:03', sp=10, lay=2)), anchor='14:30')

# ------------------------------------------------------------------------------------------------ 107 + 315, 108, 109, 110, 112, 311
CUR = '107'; VV = 'Velký Vřešťov, náměstí'
CUR = '315'; _c, _r = part((13, '662'), JP, HOR); _c = plus(_c, 'Černožice, kombinát', 'Jaroměř, Semonice'); CUR = '107'    # Semonice - Rožnov is 6 minutes with and without it
line(CUR, [HK, HOR, VV, DK], '',
 sim('107', 240, '', leg(HK, DK, '13:05', core_to=VV, sp=17), leg(DK, HK, '14:40', via=['Lanžov, Miřejov'], sp=20)),
 sim('107 Vilantice', 240, '', leg(HK, DK, '15:05', core_to=VV, sp=17), leg(DK, HK, '16:40', notvia=['Lanžov, Miřejov'], sp=26)),
 sim('107 + 315', 90, '', leg(HK, HOR, '14:00', sp=(15, '662')), leg8('315', HOR, JP, sp=(16, '662'), core_to='Habřina, střed', board=True, note='numbered 315 from here'),
     leg8('315', JP, HOR, knot=JH, knot_at=['15:35'], stops=_c, rt=_r), leg(HOR, HK, sp=(22, '662'), board=True, note='numbered 107 from here')))
CUR = '315'
line(CUR, [JP, JH, 'Smiřice, železniční stanice', HOR], '')
CUR = '108'; CE = 'Cerekvice nad Bystřicí, náves'
line(CUR, [HK, 'Všestary, Chlum, kostel', 'Máslojedy, u váhy', CE], '',
 sim('108', 180, '', leg(HK, CE, '12:27', core_to='Všestary, Chlum, kostel', sp=(13, '611')), leg(CE, HK, '16:07', via=['Všestary, železniční stanice'], sp=(18, '611'), lay=2),
     leg(HK, CE, '13:57', core_to='Všestary, Chlum, kostel', sp=(13, '611')), leg(CE, HK, '14:37', via=['Světí, střed'], sp=(14, '611'), lay=2)))
CUR = '109'; LBO = 'Lázně Bohdaneč, autobusové nádraží'
line(CUR, [HK, 'Osice, k', LBO], '',
 sim('109', 60, '', leg(HK, LBO, '15:35', core_to='Osice, k', sp=15), leg(LBO, HK, '14:38', sp=2)), anchor='15:30')
CUR = '110'; DO, TM, TZ, JE = 'Dobruška, autobusová stanice', 'Třebechovice pod Orebem, Masarykovo náměstí', 'Třebechovice pod Orebem, železniční stanice', 'Jeníkovice, kostel'
line(CUR, [HK, TM, 'Opočno, náměstí', DO], '',
 sim('110', 120, '', leg(HK, DO, '14:05', sp=1), leg(DO, TZ, '13:40', core_to=TM, sp=16), leg(TZ, JE, '14:30', notvia=[DO], sp=11, tp=True), leg(JE, HK, '14:48', sp=20, lay=2, tp=True)))
CUR = '112'
line(CUR, [HK, 'Černilov, kino', 'Jaroměř, Josefov, sokolovna', JT, JP], '',
 sim('112', 80, '', leg(HK, JP, '13:52', core_to='Libřice, Lejšovská', sp=(26, '662')), leg(JP, HK, '18:06', core_to='Černilov, kino', sp=(19, '662'), lay=2)), anchor='13:30')
CUR = '311'
line(CUR, [HK, 'Smiřice, železniční stanice', JT, JP], '',
 sim('311', 60, '', leg(HK, JP, '16:20', core_to=JT, sp=40), leg(JP, HK, knot=JH, knot_at=['15:37'], sp=19)), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Nový Bydžov, Chlumec
CUR = '150'; KZ = 'Kozojedy, obecní úřad'
line(CUR, [NB, 'Hlušice, kulturní dům', KZ, 'Vysoké Veselí, náměstí', JA] if 'Vysoké Veselí, náměstí' in {s for t in T['150'] for s in t['S']} else [NB, 'Hlušice, kulturní dům', KZ, JA], '',
 sim('150', 90, '', leg(NB, JA, '13:05', core_to='Žlunice', sp=13), leg(JA, NB, '14:40', core_to='Češov, Liběšice', sp=16)), anchor='15:00')
CUR = '151'; VY, ZPZ = 'Nový Bydžov, Vysočany', 'Nový Bydžov, Zábědov, průmyslová zóna'
line(CUR, [NB, 'Nepolisy', CHS], '',
 sim('151', 120, '', leg(NB, CHS, '14:05', notvia=[VY], sp=17, lay=1), leg(CHS, NB, '14:36', notvia=[VY], sp=16),
     leg(NB, CHS, '15:00', via=[VY], sp=15, lay=1), leg(CHS, NB, '13:36', via=[VY], sp=14)),
 sim('151 Zábědov', 480, '', leg(NB, ZPZ, '14:00', sp=13), leg(ZPZ, NB, '14:14', starts=True, sp=52)))
CUR = '152'; VLK = 'Běrunice, Vlkov nad Lesy'
_a, _b = part(10, NB, VLK), part(8, 'Lužec nad Cidlinou, odbočka Vlkov', CHZ)          # the 16:00 to Vlkov, then on by the road of the 14:00
line(CUR, [CHZ, 'Převýšov, hřiště', 'Lovčice, škola', NB], '',
 sim('152', 480, '', leg(CHZ, NB, '12:43', sp=7), leg(NB, CHZ, '14:00', notvia=[VLK], sp=8), leg(CHZ, NB, '14:45', sp=9), leg(NB, CHZ, '16:00', core_to=VLK, stops=_a[0] + _b[0], rt=46)))
CUR = '154'; KOZ = 'Kopidlno, železniční stanice'
line(CUR, [NB, 'Smidary', 'Žlunice', 'Kopidlno, náměstí', KOZ], '',
 sim('154', 480, '', leg(NB, KOZ, ['12:14', '15:03', '18:05'], core_to='Žlunice', sp=7), leg(KOZ, NB, ['13:15', '17:05', '19:05'], sp=8)))
CUR = '155'; VVE = 'Vysoké Veselí, náměstí'
line(CUR, [NB, 'Smidary', VVE, 'Chomutice', HO], '',
 sim('155', 120, '', leg(NB, HO, '15:05', sp=17), leg(HO, NB, '14:49', sp=16), leg(NB, VVE, '16:02', notvia=[HO], sp=19), leg(VVE, NB, '16:30', notvia=[HO], sp=18, lay=1)), anchor='15:00')
CUR = '156'; HZS = 'Hořice, železniční stanice'; _a, _b = part(9, HO, 'Smidary'), part(7, 'Smidary', NB)          # the 17:20 goes on to Nový Bydžov, where the 12:22 starts
line(CUR, [HO, 'Bašnice', 'Sukorady', 'Šaplava, točna', 'Smidary', NB], '',
 sim('156', 480, '', leg(HO, 'Smidary', '14:52', sp=9), leg('Smidary', HO, '15:25', starts=True, sp=10), leg(HO, NB, '17:20', core_to='Šaplava, točna', stops=_a[0] + _b[0][1:], rt=_a[1] + _b[1]), leg(NB, HO, '12:22', sp=8)),
 sim('156 Doubravka', 480, '', leg(HZS, 'Hořice, Doubravka', '7:19', sp=50), leg('Hořice, Doubravka', HO, '7:29', sp=53), leg(HO, NB, '10:20', via=['Sukorady, Kouty'], sp=7), empty(NB, HZS, 40), window=['7:00', '11:00']))
CUR = '173'; KAR = 'Káranice, železniční stanice'
line(CUR, [CHZ, 'Stará Voda', KAR], '',
 sim('173', 480, '', leg(CHZ, KAR, '13:45', sp=5), leg(KAR, CHZ, '14:12', sp=6)))

# ------------------------------------------------------------------------------------------------ Liberec, Jičín, Špindlerův Mlýn – Hořice – Hradec Králové; the coach
CUR = '370'; LI = 'Liberec, autobusové nádraží'; _a, _b = part((13, '670'), LI, HK), part((10, '670'), HK, LI); CIM = 'Újezd pod Troskami, Čímyšl'     # two morning trips call there in the same minutes
line(CUR, [LI, 'Turnov, Terminál u železniční stanice', JA, HO, HK], '',
 sim('370', 120, '', leg(LI, HK, '15:25', stops=plus(_a[0], CIM, 'Újezd pod Troskami, hlavní silnice'), rt=_a[1]), leg(HK, LI, '14:25', stops=plus(_b[0], CIM, 'Libuň, obecní úřad'), rt=_b[1])), anchor='13:30')
CUR = '504'
line(CUR, [JA, 'Ostroměř, T. G. Masaryka', HO, HK], '',
 sim('504', 120, '', leg(HK, JA, ['13:23', '14:00'], sp=(16, '631')), leg(JA, HK, ['13:37', '14:57'], core_to=HO, sp=(17, '631'))), anchor='14:30')
CUR = '530'; SM, VR = 'Špindlerův Mlýn, autobusová stanice', 'Vrchlabí, autobusová stanice'
_a = part((23, '631'), SM, HK)          # the 11:39 and 13:39 from Vrchlabí call at Vrchovina in the same minutes
line(CUR, [SM, VR, NP, LB, HO, HK], '',
 sim('530', 120, '', leg(HK, SM, '14:40', sp=(36, '691')), leg(SM, HK, '15:11', stops=plus(_a[0], 'Nová Paka, Vrchovina, hlavní silnice', 'Vidochov, hlavní silnice'), rt=_a[1]), leg(HK, NP, '13:45', notvia=[SM], sp=(20, '692')), leg(NP, HK, '15:10', notvia=[VR], core_to=HO, sp=(31, '691'))),
 sim('530 Valdov', 480, '', leg(LB, NP, ['13:05', '14:05', '15:50', '17:30'], only=['13:05', '15:50', '17:30'], sp=(22, '692')), leg(NP, LB, ['13:30', '15:10', '17:05', '19:10'], via=['Nová Paka, Valdov'], sp=(59, '692'))), anchor='14:00')
CUR = '610001'; CB = 'České Budějovice, autobusové nádraží'
line(CUR, [HK, 'Pardubice, Hlavní nádraží', 'Havlíčkův Brod, Dopravní terminál', 'Pelhřimov, Pražská', CB], '',
 sim('610001', 480, '', leg(HK, CB, '5:25', sp=1 if any(t['sp'] == 1 for t in T['610001']) else T['610001'][0]['sp']), leg(CB, HK, '12:45', sp=2), window=['5:00', '13:00']))

# ------------------------------------------------------------------------------------------------ Jičín
CUR = '503'; LIB, DN, DB = 'Libáň, autobusová stanice', 'Dětenice, náves', 'Dětenice, Brodek'
line(CUR, [JA, 'Veliš, obecní úřad', LIB, DN], '',
 sim('503', 60, '', leg(JA, DB, '14:45', core_to=LIB, sp=9), leg(DB, JA, knot=LIB, knot_at=['15:45'], knot_rt=10, sp=18)), anchor='16:00')
CUR = '507'; SPI = 'Dřevěnice, Na Špici'
line(CUR, [JA, 'Mlázovice, náměstí', LB], '',
 sim('507', 120, '', leg(JA, LB, '15:45', notvia=[SPI], sp=(17, '631')), leg(LB, JA, '14:40', notvia=[SPI], sp=(18, '631'))),
 sim('507 Dřevěnice', 120, '', leg(JA, LB, '14:45', via=[SPI], sp=(15, '631')), leg(LB, JA, '15:40', sp=(14, '631'))),
 sim('507 Pecka', 480, '', leg(PE, LB, '14:18', sp=(52, '692')), leg(LB, PE, '14:38', sp=(53, '692'))), anchor='15:30')
CUR = '508'
line(CUR, [JA, 'Kacákova Lhota, odbočka Náchodsko', VVE], '',
 sim('508', 80, '', leg(JA, VVE, '14:45', sp=19), leg(VVE, JA, '15:24', sp=20)),
 sim('508 Řeheč', 480, '', leg(JA, 'Úlibice, Řeheč', '14:20', sp=51), leg('Úlibice, Řeheč', JA, '14:35', sp=52, lay=1)), anchor='15:30')
CUR = '509'; MA, POV = 'Markvartice, pošta', 'Podhradí, odbočka Veliš'
_a, _b = part(20, LIB, MA), part(16, MA, JA)
line(CUR, [JA, 'Chyjice, škola', MA, LIB], '',
 sim('509', 120, '', leg(JA, LIB, '15:00', core_to=MA, sp=17), leg(LIB, JA, '16:04', core_to=MA, stops=_a[0] + _b[0][1:], rt=_a[1] + _b[1])),
 sim('509 Podhradí', 120, '', leg(JA, POV, '14:35', sp=15), leg(POV, JA, '14:53', starts=True, sp=18)))
CUR = '510'; PL = 'Holín, Pařezská Lhota, odbočka Pařez'
line(CUR, [JA, 'Holín, obecní úřad', PL], '',
 sim('510', 90, '', leg(JA, PL, '13:45', sp=9), leg(PL, JA, '14:03', sp=12, lay=1)))
CUR = '511'; HR, ML = 'Újezd pod Troskami, Hrdoňovice', 'Mladějov, knihovna'
line(CUR, [JA, 'Podůlší', HR, ML], '',
 sim('511 + 512', 90, '', leg(JA, ML, '17:35', core_to=HR, sp=11), leg8('512', ML, 'Libošovice, náves', sp=13, board=True, note='numbered 512 from here'),
     leg8('512', 'Libošovice, náves', ML, '18:22', sp=4, lay=2), leg(ML, JA, sp=12, board=True, note='numbered 511 from here')))
CUR = '512'; JZ = 'Jičín, železniční stanice'
line(CUR, [JZ, 'Ostružno', ML], '',
 sim('512', 120, '', leg(JZ, ML, '14:35', sp=9), leg(ML, JZ, '15:53', sp=12)), anchor='15:00')
CUR = '513'; KY, ZS = 'Kyje, obecní úřad', 'Železnice, škola'
line(CUR, [JA, 'Dřevěnice', ZS, KY], '',
 sim('513', 120, '', leg(JA, KY, '14:35', core_to='Soběraz', notvia=['Soběraz, haly'], sp=(9, '631')), leg(KY, JA, '13:12', sp=(12, '631'), lay=1, tp=True),
     leg(JA, ZS, '15:45', core_to='Dřevěnice', sp=(11, '631')), leg(ZS, JA, '14:14', notvia=[KY], sp=(14, '631'), lay=2, tp=True)))
CUR = '515'
line(CUR, [JA, 'Lužany, obecní úřad', 'Chomutice, Obora', HO], '',
 sim('515', 90, '', leg(JA, HO, '13:35', core_to='Chomutice', sp=11), leg(HO, JA, '14:50', core_to='Chomutice', sp=10, lay=2)))
CUR = '571'
line(CUR, ['Vysoké Veselí, náměstí', 'Vrbice, Stříbrnice'], '',
 sim('571', 480, '', leg('Vysoké Veselí, náměstí', 'Vysoké Veselí, náměstí', '15:21', core_to='Vrbice, Stříbrnice', sp=7)))
CUR = '551'; LO, SN, SS, SZ = 'Lomnice nad Popelkou, autobusové nádraží', 'Sobotka, náměstí', 'Sobotka, škola', 'Sobotka, železniční stanice'
line(CUR, [LO, 'Libuň, obecní úřad', ML, SN], '',
 sim('551', 480, '', leg(LO, SS, '13:05', sp=5), leg(SS, LO, '14:05', sp=4), leg(LO, SZ, '15:05', sp=7), leg(SZ, LO, '16:12', sp=6)))
CUR = '635007'
line(CUR, [JA, 'Jičín, Nové Město, Lidické', 'Jičín, Čeřovka'], '',
 sim('MHD Jičín', 120, '', leg(JA, JA, '13:30', sp=13), leg(JA, JA, '14:30', sp=8)), anchor='14:30')

# ------------------------------------------------------------------------------------------------ Hořice, Lázně Bělohrad
CUR = '514'; OS = 'Ostroměř, škola'
line(CUR, [OS, 'Chomutice, Obora', 'Ostroměř, Domoslavice', HO], '',
 sim('514', 480, '', leg(OS, HO, '13:00', sp=6), empty(HO, OS, 15), leg(OS, HO, '15:00', sp=8), leg(HO, HO, '16:55', core_to='Ostroměř, Domoslavice', starts=True, sp=7), empty(HO, OS, 15)))
CUR = '520'; MIL, ZD, UC = 'Miletín, náměstí', 'Zdobín', 'Úhlejov, Chroustov'
line(CUR, [LB, MIL, UC, ZD], '',
 sim('520', 90, '', leg(LB, MIL, '12:34', sp=(7, '692')), leg(MIL, UC, '12:52', starts=True, sp=(12, '692'), tp=True), leg(UC, ZD, '13:05', core_to='Miletín, odbočka Brodek', sp=(11, '692'), lay=2, tp=True), leg(ZD, LB, '13:21', sp=(14, '692'), lay=2)))
CUR = '521'; SAZ = 'Sadová, železniční stanice'
line(CUR, [HO, 'Stračov, náves', 'Petrovice, obecní úřad', SAZ], '',
 sim('521', 120, '', leg(HO, SAZ, '13:10', core_to='Pšánky, obecní úřad', sp=9), leg(SAZ, HO, '14:28', sp=10)), anchor='14:00')
CUR = '523'
line(CUR, [HO, 'Ostroměř, T. G. Masaryka', 'Mlázovice, náměstí'], '',
 sim('523', 480, '', leg(HO, 'Mlázovice, náměstí', ['13:25', '15:12'], sp=1), leg('Mlázovice, náměstí', HO, ['13:54', '15:41'], sp=4, lay=2)))
CUR = '524'
line(CUR, [HO, 'Jeřice, Dolní', 'Cerekvice nad Bystřicí, Třebovětice', SAZ], '',
 sim('524', 480, '', leg(HO, SAZ, ['12:45', '14:57', '17:20'], core_to='Cerekvice nad Bystřicí, Třebovětice', sp=7), leg(SAZ, HO, ['13:30', '15:35', '18:05'], sp=8, lay=1, tp=True)))

# ------------------------------------------------------------------------------------------------ Nová Paka
CUR = '536'; RAD = 'Nová Paka, Radkyně'
line(CUR, [SPU, SPZ, NP, PE, 'Mostek, autobusová stanice', DK], '',
 sim('536 + 535', 120, '', leg(SPU, DK, knot=SPZ, knot_at=['14:43'], knot_rt=8, sp=(22, '692')), leg(DK, NP, '16:05', sp=(17, '692')), leg8('535', NP, NP, '15:05', core_to='Levínská Olešnice, Žďár', sp=3, tp=True), leg(NP, SPU, '14:05', core_to=SPZ, sp=(37, '692'))),
 sim('536 Pecka', 240, '', leg(SPU, PE, knot=NP, knot_at=['14:03'], knot_rt=28, notvia=[DK, RAD], sp=(20, '692')), leg(PE, NP, '14:20', notvia=[DK, RAD], sp=(35, '692')), leg(NP, PE, '16:03', via=[RAD], sp=(24, '692')), leg(PE, NP, '16:20', via=[RAD], sp=(9, '692')), empty(NP, SPU, 17)))
CUR = '535'
line(CUR, [NP, SPU, 'Levínská Olešnice, obecní úřad'], '')
CUR = '537'; STA = 'Pecka, Staňkov'
line(CUR, [PE, STA, 'Pecka, Bukovina u Pecky'], '',
 sim('537', 480, '', leg(PE, STA, '14:55', sp=4), leg(STA, PE, '15:00', sp=5, lay=0), leg(PE, PE, '15:07', sp=7)))
CUR = '538'
line(CUR, [NP, 'Vidochov, obecní úřad', 'Vidochov, Stupná, točna', PE], '',
 sim('538 + 536', 120, '', leg(NP, PE, '15:15', core_to='Vidochov, Stupná, točna', sp=9), leg8('536', PE, NP, '15:43', sp=(23, '692'), notvia=[DK], tp=True)))
CUR = '539'
line(CUR, [NP, 'Úbislavice, obecní úřad', 'Stará Paka, Brdo'], '',
 sim('539', 160, '', leg(NP, NP, '13:35', via=['Nová Paka, Lomnická'], sp=8), leg(NP, NP, '15:15', notvia=['Nová Paka, Lomnická'], sp=3)))
CUR = '635001'; JG = 'Nová Paka, J.Grafka'
line(CUR, [JG, NP, 'Nová Paka, U Studénky'], '',
 sim('MHD Nová Paka', 480, '', leg(JG, JG, ['6:56', '7:36', '9:15', '10:55'], core_to='Nová Paka, U Studénky', sp=1), window=['6:30', '11:30']))


# ------------------------------------------------------------------------------------------------ the texts of the cards: line -> (note, {Simutrans line: why})
ND, TR, MB_, NY, RY, PA = 'Náchodsko', 'Trutnovsko', 'Mladoboleslavsko', 'Nymbursko', 'Rychnovsko', 'Pardubicko'
TX = {
 '101': ('Hradec Králové – Dolní Přím – Nechanice – Nový Bydžov every hour at :05 from both ends, and a fast bus from Hradec Králové every hour at :45. Really three fast buses run in the afternoon out (13:45, 14:45, 15:45) and two early in the morning back (5:30, 6:25). Two short lines serve places without another bus: Zdechovice with Měník, Libeň, and Horní Přím with Nový Přím. '
         'From Nový Bydžov the real buses leave at 14:50 and 15:25 instead of 15:05; here :05 and :35.',
   {'101': 'Every 60, 2 buses: both ends at :05, 48 minutes each way. All buses from Hradec Králové call at Prasek, škola; really only those until 15:05 do.',
    '101 fast': 'Every 60, 2 buses: Hradec Králové :45, few stops, 36 minutes; Nový Bydžov :35 back by all stops, 48 minutes, half an hour from the other 101.',
    '101 Měník': 'Every 480, 1 bus: Nový Bydžov 13:55 through Zdechovice to Měník, Libeň, 13 minutes. The only bus back is the real 6:51, 27 minutes; it repeats at 14:51.',
    '101 Přím': 'Every 480, 1 bus: Hradec Králové 14:55 through Horní Přím and Nový Přím to Nechanice, 30 minutes. Back at 15:27; it stands for the real 7:05, the only bus that way.'}),
 '102': ('Hradec Králové – Libčany – Boharyně – Nový Bydžov. Simplified: the real buses run about once an hour in the afternoon with gaps before and after; here one every 80 minutes, six each way from 12:00 to 20:00, as many as in reality.',
   {'102': 'Every 80, 2 buses: Hradec Králové 13:00, 14:20, 15:40, 17:00, 18:20, through Radostov, Boharyně, hospoda and Zvíkov, 57 minutes; Nový Bydžov 12:45, 14:05, 15:25, 16:45, 18:05, round by Kosičky and Kosice, 63 minutes.'}),
 '103': ('Hradec Králové – Roudnice – Kosice – Chlumec nad Cidlinou. Simplified: the real buses run about once an hour, at :20 from Hradec Králové and :40 from Chlumec, with gaps; here one every 80 minutes, six each way from 12:00 to 20:00. The real 16:20 ends at Kosice.',
   {'103': 'Every 80, 2 buses: both ends at 13:20, 14:40, 16:00, 17:20, 18:40. From Hradec Králové by Libčany, pošta and Obědovice, 67 minutes; from Chlumec, railway station round by Stará Voda, Chudeřice and Káranice, Mramorit, as the real 14:40, 74 minutes.'}),
 '104': ('Hradec Králové – Libčany – Roudnice – Puchlovice – Kunčice – Nechanice, three buses each way in the afternoon, really each by a somewhat different road. Simplified to one line every 160 minutes.',
   {'104': 'Every 160, 1 bus: Hradec Králové 12:20, 15:00, 17:40, by Libčany, pošta, Lhota pod Libčany and Zvíkov, 51 minutes; Nechanice 13:13, 15:53, 18:33, by Libčany, jídelna, Radíkovice and Těchlovice, 45 minutes.'}),
 '105': ('Hradec Králové – Hrádek – Nechanice – Myštěves – Králíky – Nový Bydžov on two roads: the main line by Tůně, and every four hours one by Nerošov, Stračov and Pšánky, which comes back by Skřivany. Simplified: the real buses run at uneven hours, six from Hradec Králové '
         'and four from Nový Bydžov; here six each way. The real 16:25 ends at Myštěves. The short buses Nový Bydžov – Králíky (13:32, 14:30, back 14:39) are left to this line.',
   {'105': 'Every 120, 2 buses: Hradec Králové :25 in odd hours by Tůně, 64 minutes; Nový Bydžov :45 in odd hours round by Králíky, Řehoty, 70 minutes.',
    '105 Nerošov': 'Every 240, 1 bus: Hradec Králové 14:25 and 18:25 by Nerošov, Stračov and Pšánky, 73 minutes; Nový Bydžov 13:15 and 17:15 by Sloupno and Skřivany, 65 minutes. Nerošov has no other bus.'}),
 '106': ('Hradec Králové – Všestary – Třesovice – Nechanice. Simplified: the real buses run about once an hour (Hradec Králové :17 to :20, Nechanice :02) with gaps, five there and four back from 12:00 to 20:00; here one every 90 minutes.',
   {'106': 'Every 90, 1 bus: Hradec Králové 13:17, 14:47, 16:17, 17:47, 19:17, round by Mokrovousy and Tůně, 44 minutes; Nechanice 12:33, 14:03, 15:33, 17:03, 18:33 back the same way, 41 minutes.'}),
 '107': ('Hradec Králové – Hořiněves – Velký Vřešťov – Dvůr Králové nad Labem every two hours on two lines, one back by Lanžov, the other by Vilantice, and the short buses Hradec Králové – Hořiněves, which run on there as 315 to Jaroměř and come back the same way: line 107 + 315, passengers stay on. The real buses run on at Hořiněves at 14:29, 16:29 and 17:56 '
         'towards Jaroměř and at 14:34 and 16:29 towards Hradec Králové. Simplified: one of them really goes to Velichovky and one only to Habřina; here all go to Jaroměř. Velichovky and Hustířany are on 312 (Náchodsko). '
         'The 17:25 of 108 runs on at Velký Vřešťov at 18:05 as 107 to Dvůr Králové; here the 17:05 of 107 stands for it.',
   {'107': 'Every 240, 1 bus: Hradec Králové 13:05 and 17:05, 62 minutes; Dvůr Králové, bus station 14:40 and 18:40, by Dubenec and Lanžov, 75 minutes.',
    '107 Vilantice': 'Every 240, 1 bus: Hradec Králové 15:05 and 19:05, 62 minutes; Dvůr Králové, bus station 12:40 and 16:40, by Dubenec and Vilantice, 75 minutes.',
    '107 + 315': 'Every 90, 2 buses: Hradec Králové 12:30, 14:00, 15:30, 17:00, 18:30 as 107 by Plotiště and Předměřice to Hořiněves, 29 minutes, on as 315 by Habřina and Smiřice to Jaroměř, pod náměstím, 54 minutes; '
                 'Jaroměř, pod náměstím 12:33, 14:03, 15:33, 17:03, 18:33 as 315 by Černožice, kombinát to Hořiněves, 55 minutes, on as 107 to Hradec Králové, 25 minutes. Hořiněves gets no time.'}),
 '315': ('Jaroměř – Habřina – Smiřice – Hořiněves. All its buses are on the card of 107: at Hořiněves they run on as 107 to Hradec Králové, line 107 + 315. Towards Hořiněves three of the four real buses go straight by Rodov and Račice, váha; here all go by Lužany. The 14:39 from Jaroměř really comes from Náchod as 306 and the 13:54 from Velichovky, Hustířany from Jaroměř as 312, once a day each (Náchodsko); '
         'they are not drawn.', {}),
 '108': ('Hradec Králové – Všestary – Máslojedy – Cerekvice nad Bystřicí. Simplified: the real buses run at uneven minutes, six there and four back from 12:00 to 20:00; here one every 90 minutes. Two of the real six do not come back: the 17:25 runs on at Velký Vřešťov as 107 to Dvůr Králové, the 19:10 ends at Boháňka. The 13:55 and the 17:25 go from Benátky on to Hořiněves; here Benátky has no bus that way.',
   {'108': 'Every 180, 1 bus, two rounds: Hradec Králové 12:27, 15:27, 18:27, 38 minutes, back from Cerekvice 13:07, 16:07, 19:07 by Všestary, railway station and Bříza, 45 minutes; Hradec Králové 13:57, 16:57, 38 minutes, back from Cerekvice 14:37, 17:37 by Světí, 46 minutes.'}),
 '109': ('Hradec Králové – Praskačka – Osice – Křičeň – Lázně Bohdaneč every hour. The real buses keep these minutes from 14:35 to 17:35 and from 14:38 to 16:38. One morning bus runs on to Pardubice.',
   {'109': 'Every 60, 2 buses: Hradec Králové :35, 53 minutes; Lázně Bohdaneč :38, 48 minutes, both ways by Krásnice.'}),
 '110': ('Hradec Králové – Třebechovice – Opočno – Dobruška as the real bus goes round: to Dobruška, back to Třebechovice, on to Jeníkovice and from there by Štěnkov to Hradec Králové. Simplified: the real trips have uneven minutes, and the 15:50 and the 17:32 from Třebechovice go by Jílovice; here one round every two hours. From Dobruška to Hradec Králové one stays on the bus at Třebechovice and Jeníkovice. '
         'Jílovice has 111 (Rychnovsko), Jeníkovice has both.',
   {'110': 'Every 120, 2 buses: Hradec Králové :05 in even hours to Dobruška, 64 minutes; Dobruška :40 in odd hours to Třebechovice, railway station, 41 minutes; the railway station :30 in even hours to Jeníkovice, 16 minutes; Jeníkovice :48 in even hours by Štěnkov to Hradec Králové, 40 minutes. Třebechovice and Jeníkovice are stops on the way, so they are typed on the real minute (no − 1).'}),
 '112': ('Hradec Králové – Černilov – Libřice – Josefov – Jaroměř. Simplified: the real buses run about once an hour with gaps; here one every 80 minutes, six each way from 12:00 to 20:00, as many as in reality. The real 14:50 from Hradec Králové runs on at Jaroměř as 330 to Zvole, and the 18:06 from Jaroměř comes from Zvole as 330 '
         '(passengers stay on). Here the lines are apart, 330 is on Náchodsko; from the 17:55 of 330 one can change to the 18:06. The real 14:08 from Jaroměř goes by Divec and Slatina; Divec has 111 (Rychnovsko) and town line 5. The one fast bus, 6:45 from Hradec Králové by Divec to Černilov, fits no pattern.',
   {'112': 'Every 80, 2 buses: Hradec Králové 12:32, 13:52, 15:12, 16:32, 17:52, 19:12, 65 minutes; Jaroměř, pod náměstím 12:46, 14:06, 15:26, 16:46, 18:06, 19:26, 64 minutes.'}),
 '311': ('Hradec Králové – Skalice – Smiřice – Josefov – Jaroměř every hour. Four of the seven real buses from Hradec Králové end at the Jaroměř terminal; here all go on to pod náměstím. The 18:25 from Hradec Králové runs on at Jaroměř as 312 to Dubenec (Náchodsko), once a day; here everyone changes.',
   {'311': 'Every 60, 3 buses: Hradec Králové :20, 63 minutes; Jaroměř, pod náměstím :36, by Josefov, škola, 67 minutes. Most real buses leave within 5 minutes of these.'}),
 '150': ('Nový Bydžov – Hlušice – Kozojedy – Jičín. Simplified: the real buses run every hour from 13:05 to 16:05 (from Jičín 13:40 to 16:40), and one evening bus each way ends at Kozojedy; here one every 90 minutes, five each way, as many as in reality.',
   {'150': 'Every 90, 2 buses: Nový Bydžov 13:05, 14:35, 16:05, 17:35, 19:05, 65 minutes; Jičín 13:10, 14:40, 16:10, 17:40, 19:10, 64 minutes.'}),
 '151': ('Nový Bydžov – Nepolisy – Chlumec nad Cidlinou every hour, in turn straight by Zábědov and round by Vysočany, as the real bus does early in the afternoon; later it goes straight, only the 17:36 from Chlumec still calls at Mlékosrby. The industrial zone in Zábědov has a bus at the change of shifts only.',
   {'151': 'Every 120, 1 bus, two rounds: Nový Bydžov :05 in even hours by Zábědov, 24 minutes, Chlumec, sokolovna :36 in even hours back the same way, 23 minutes; Nový Bydžov :00 in odd hours by Vysočany and Mlékosrby, 31 minutes, Chlumec :36 in odd hours back the same way, 28 minutes. '
           'The bus turns at Nový Bydžov in 1 minute, as the real one.',
    '151 Zábědov': 'Every 480, 1 bus: Nový Bydžov 14:00 to Zábědov, průmyslová zóna, 11 minutes; back 14:14, 8 minutes. The real 14:00 goes on from the zone to Chlumec; here 151 leaves Zábědov for Chlumec at 14:11. It comes round for the morning shift at 6:00 and 6:14 (the real bus back leaves at 6:12).'}),
 '152': ('Chlumec nad Cidlinou – Převýšov – Lovčice – Lužec – Nový Bydžov, two buses each way. The 16:00 from Nový Bydžov really ends at Běrunice, Vlkov nad Lesy; here it goes on to Chlumec.',
   {'152': 'Every 480, 1 bus, two rounds: Chlumec, railway station 12:43 by Skřeněř, 47 minutes; Nový Bydžov 14:00, 40 minutes; Chlumec 14:45, 42 minutes; Nový Bydžov 16:00 by Vlkov nad Lesy, 46 minutes.'}),
 '154': ('Nový Bydžov – Smidary – Žlunice – Kopidlno on the real minutes. To Kopidlno all go by Kněžice, Osek, as the real 15:03; 598 (Nymbursko) calls there both ways. The real 12:14 goes by Slavhostice, which has 150. The 18:05 really ends at Kozojedy, where this line does not call; 150 does.',
   {'154': 'Every 480, 1 bus: Nový Bydžov 12:14, 15:03 and 18:05, 54 minutes; Kopidlno, railway station 13:15, 17:05 and 19:05, 47 minutes. The 19:05 has no real bus.'}),
 '155': ('Nový Bydžov – Smidary – Vysoké Veselí every hour, every second bus on by Chomutice and Ostroměř to Hořice. The two buses do both in turn, as the real ones. The 14:32 to Smidary is left off.',
   {'155': 'Every 120, 2 buses, two rounds: Nový Bydžov :05 in odd hours to Hořice, 70 minutes, Hořice :49 in even hours back, 69 minutes; Nový Bydžov :02 in even hours to Vysoké Veselí, 27 minutes, Vysoké Veselí :30 in even hours back, 28 minutes (the bus turns there in 1 minute, as the real one).'}),
 '156': ('Hořice – Bašnice – Sukorady – Šaplava – Smidary, two buses each way on the real minutes; the first bus to Hořice comes from Nový Bydžov. The 17:20 really ends at Šaplava; here it goes on to Nový Bydžov, where the next trip starts. A second line holds three morning buses: the school run in Hořice and the 10:20 by Sukorady, Kouty, which has morning buses only.',
   {'156': 'Every 480, 1 bus: Hořice 14:52 to Smidary, 30 minutes; Smidary 15:25 back by Ohnišťany, 30 minutes; Hořice 17:20 by Šaplava and Smidary to Nový Bydžov, 42 minutes; Nový Bydžov 12:22 by Ohnišťany to Hořice, 41 minutes.',
    '156 Doubravka': 'Every 480, 1 bus: Hořice, railway station 7:19 by the bus station, nemocnice and zemědělská škola to Doubravka, 9 minutes; back at once at 7:29 to the bus station, 6 minutes; Hořice, bus station 10:20 by Kouty and Smidary to Nový Bydžov, 38 minutes; then empty to the Hořice railway station. The repeats at 15:19, 15:29 and 18:20 have no real bus.'}),
 '173': ('Chlumec nad Cidlinou – Stará Voda – Káranice, one round in the afternoon.',
   {'173': 'Every 480, 1 bus: Chlumec, railway station 13:45, 25 minutes; Káranice, railway station 14:12, 18 minutes.'}),
 '370': ('Liberec – Turnov – Jičín – Hořice – Hradec Králové every two hours, two operators in turn. From 16:30 the real buses leave 5 minutes later. The real 18:30 from Hradec Králové and the 17:30 from Liberec also call at the villages between Všestary and Vojice; here 504 does. Újezd pod Troskami, Čímyšl has two morning buses; here all call there.',
   {'370': 'Every 120, 3 buses: Liberec :25 in odd hours, Hradec Králové :25 in even hours, both ways by Hodkovice nad Mohelkou, 130 minutes.'}),
 '504': ('Hradec Králové – Hořice – Ostroměř – Jičín, about once an hour. Simplified: the real 13:25, 15:23 and 17:23 from Hradec Králové take the main road past the villages before Hořice; here every bus calls there, and in the evening the villages have 504 instead of the 18:30 of 370; the fast morning buses, 6:45 from Hradec Králové and 6:35 and 8:05 from Jičín, stopping only at Hořice, fit no pattern. Of the real buses eight leave Hradec Králové and six Jičín from 12:00 to 20:00, the 19:33 only to Hořice.',
   {'504': 'Every 120, 3 buses, two times at each end: Hradec Králové :00 in even hours and :23 in odd hours, Jičín :57 in even hours and :37 in odd hours, 60 minutes each way.'}),
 '530': ('Hradec Králové – Hořice – Lázně Bělohrad – Nová Paka every hour, every second bus on to Vrchlabí and Špindlerův Mlýn; two operators in turn. Between Lázně Bělohrad and Nová Paka the long line goes out by Uhlíře and Bělá u Pecky and comes back by Valdov, the short one goes out by Valdov and comes back by Bělá; really both change the road from trip to trip. '
         'The four buses do both in turn. A line of its own holds the real short buses from Lázně Bělohrad to Nová Paka and the 17:30 and, back, the 15:10, which really come from Hradec Králové and go there. The 17:05 Špindlerův Mlýn – Vrchlabí is left to the 17:11.',
   {'530': 'Every 120, 4 buses, two rounds: Hradec Králové :40 in even hours to Špindlerův Mlýn, 132 minutes, back from there :11 in odd hours, 128 minutes; Hradec Králové :45 in odd hours to Nová Paka, 70 minutes, Nová Paka :10 in odd hours back, 67 minutes. The real minutes.',
    '530 Valdov': 'Every 480, 1 bus: Lázně Bělohrad 13:05, 14:05, 15:50 and 17:30 by Valdov to Nová Paka, 20 minutes; back 13:30, 15:10, 17:05 and 19:10 the same way, 21 minutes. The 14:05 and, back, the 17:05 and the 19:10 have no real bus; the 13:30 stands for the 13:10.'}),
 '610001': ('Coach Hradec Králové – Pardubice – Havlíčkův Brod – Pelhřimov – Jindřichův Hradec – České Budějovice, one trip each way on workdays. On Sundays and holidays it runs at other times.',
   {'610001': 'Every 480, 2 coaches: Hradec Králové 5:25, 5 hours; České Budějovice 12:45, 5 hours 10 minutes. The real line has one coach; repeated every 8 hours the trips need two.'}),
 '503': ('Jičín – Veliš – Libáň – Dětenice every hour. Simplified: the real 13:45 and 15:45 from Jičín and four of the seven buses back run only to and from Libáň; here all go on to Dětenice. The short round Libáň – Křešice (12:50, back 12:58) is left off: 723 (Mladoboleslavsko) calls at Psinice both ways and at Křešice towards Libáň only.',
   {'503': 'Every 60, 2 buses: Jičín :45 by Libáň to Dětenice, Brodek, 41 minutes; Brodek :35, at Libáň :45, 43 minutes. The real minutes.'}),
 '507': ('Jičín – Mlázovice – Lázně Bělohrad every hour, in turn by Lužany and by Dřevěnice, Na Špici. The afternoon round Pecka – Lázně Bělohrad and back is a line of its own.',
   {'507': 'Every 120, 1 bus: Jičín :45 in odd hours by Lužany, 35 minutes; Lázně Bělohrad :40 in even hours back the same way, 35 minutes.',
    '507 Dřevěnice': 'Every 120, 1 bus: Jičín :45 in even hours by Úlibice, Pyrám and Dřevěnice, Na Špici, 35 minutes; Lázně Bělohrad :40 in odd hours back the same way, also by Šárovcova Lhota, truhlárna, 37 minutes.',
    '507 Pecka': 'Every 480, 1 bus: Pecka 14:18 by Bělá u Pecky and Uhlíře to Lázně Bělohrad, 14 minutes; back 14:38 the same way, 15 minutes.'}),
 '508': ('Jičín – Kacákova Lhota – Vysoké Veselí. Simplified: the real buses leave Jičín at :45 and Vysoké Veselí at :35, about once an hour with gaps; here one every 80 minutes, six each way from 12:00 to 20:00. Řeheč has a line of its own, its only bus. The last bus really ends at Volanice (19:22), which is on the way here. The 14:35 from Vysoké Veselí really goes by Popovice, which has 150.',
   {'508': 'Every 80, 1 bus: Jičín 13:25, 14:45, 16:05, 17:25, 18:45, 35 minutes; Vysoké Veselí 12:44, 14:04, 15:24, 16:44, 18:04, 38 minutes.',
    '508 Řeheč': 'Every 480, 1 bus: Jičín 14:20 to Úlibice, Řeheč, 14 minutes; back at once at 14:35, 18 minutes.'}),
 '509': ('Jičín – Chyjice – Markvartice – Libáň, and the short line to Podhradí, odbočka Veliš. Simplified: really four buses leave Jičín at uneven hours, two of them only to Markvartice; here every two hours, all to Libáň. The real 15:44 from Libáň goes by Bukvice and Podhradí instead of Chyjice; both are on 503. '
         'The short round Libáň 12:30 – Zelenecká Lhota and back is left to this line.',
   {'509': 'Every 120, 1 bus: Jičín :00 in odd hours, 61 minutes; Libáň :04 in even hours, 53 minutes.',
    '509 Podhradí': 'Every 120, 1 bus: Jičín :35 in even hours to Podhradí, odbočka Veliš, 16 minutes; back :53 in even hours, 14 minutes. The real buses run at 14:35 and 16:16, back 14:53 and 16:33. Šlikova Ves has no other line.'}),
 '510': ('Jičín – Holín – Prachov – Pařezská Lhota. Simplified: five real buses at uneven minutes; here one every 90 minutes. The rest of the line, to Mladějov, Sobotka and Podkost, runs only at weekends in the season (24 April to 28 September) and on workdays in July and August.',
   {'510': 'Every 90, 1 bus: Jičín 12:15, 13:45, 15:15, 16:45, 18:15, 17 minutes; Pařezská Lhota, odbočka 12:33, 14:03, 15:33, 17:03, 18:33, 17 minutes (the bus turns there in 1 minute, as the real one).'}),
 '511': ('Jičín – Jinolice – Hrdoňovice – Mladějov. The real 17:35 runs on at Mladějov as 512 to Libošovice, passengers stay on; here every bus does. Simplified: four real buses from Jičín at uneven hours, two of them only to Hrdoňovice; here one every 90 minutes.',
   {'511 + 512': 'Every 90, 1 bus: Jičín 13:05, 14:35, 16:05, 17:35, 19:05 as 511 to Mladějov, 28 minutes, on as 512 to Libošovice, 9 minutes; Libošovice 12:22, 13:52, 15:22, 16:52, 18:22 as 512 back to Mladějov, 11 minutes, on as 511 to Jičín, 28 minutes. Mladějov gets no time.'}),
 '512': ('Jičín – Ostružno – Mladějov every two hours. The bus to Libošovice is on the card of 511.',
   {'512': 'Every 120, 1 bus: Jičín, railway station :35 in even hours by Hubojedy, 36 minutes; Mladějov :53 in odd hours, 32 minutes.'}),
 '513': ('Jičín – Dřevěnice – Soběraz – Železnice, every second bus on to Kyje; one bus does both in turn, as the real one, and passengers may stay on at the far ends. Simplified: the real bus turns at another place each time (Železnice, Kyje, Dřevěnice, Soběraz), and two of its trips back from Kyje and Soběraz go by Valdice, where here the buses from Železnice stop every two hours.',
   {'513': 'Every 120, 1 bus, two rounds: Jičín :35 in even hours to Kyje, 36 minutes, Kyje :12 in odd hours back by Soběraz and Dřevěnice, 29 minutes (the bus turns in 1 minute, as the real one); Jičín :45 in odd hours by Soběraz, haly and Lháň to Železnice, škola, 27 minutes, back :14 in even hours by Valdice, 14 minutes. Passengers may stay on at Kyje and Železnice, so both are typed on the real minute (no − 1).'}),
 '514': ('Ostroměř – Hořice – Domoslavice – Chomutice – Sobčice – Ostroměř – Hořice, a loop that passes Hořice twice. It serves Domoslavice, Nové Smrkovice and Sobčice while the roads round Ostroměř are closed. Three buses in the afternoon, on the real minutes; the last one starts at Hořice and goes the other way round.',
   {'514': 'Every 480, 1 bus: Ostroměř, škola 13:00 round the loop to Hořice, 56 minutes; everyone gets off and the bus goes back to Ostroměř empty, about 15 minutes; Ostroměř, škola 15:00 again, 56 minutes; Hořice 16:55 the other way round and back to Hořice, 41 minutes; then empty to Ostroměř.'}),
 '515': ('Jičín – Lužany – Konecchlumí – Chomutice – Hořice. Simplified: five real buses there and four back at uneven minutes, the last ones only to Chomutice; here one every 90 minutes.',
   {'515': 'Every 90, 2 buses: Jičín 12:05, 13:35, 15:05, 16:35, 18:05, 73 minutes; Hořice 13:20, 14:50, 16:20, 17:50, 19:20, 73 minutes.'}),
 '551': ('Lomnice nad Popelkou – Libuň – Mladějov – Sobotka, two buses each way on the real minutes, the first to the school in Sobotka, the second to the railway station.',
   {'551': 'Every 480, 1 bus, two rounds: Lomnice 13:05 to Sobotka, škola, 47 minutes, back 14:05, 52 minutes; Lomnice 15:05 to Sobotka, railway station, 49 minutes, back 16:12, 45 minutes.'}),
 '571': ('A loop from Vysoké Veselí by Vrbice, Stříbrnice and Žeretice, Hradíšťko, the only bus there: 6:17, 7:37 and 15:21. The bus of 508 really does it between two trips.',
   {'571': 'Every 480, 1 bus: Vysoké Veselí 15:21, 13 minutes. Its repeat at 7:21 stands for the 7:37.'}),
 '635007': ('MHD Jičín: a round trip from the bus station every hour at :30, really until 16:30.',
   {'MHD Jičín': 'Every 120, 1 bus, two rounds: by Nové Město and Čeřovka at :30 in odd hours, 33 minutes; the longer one, also by the railway station, Allanovy sady and C.S.CARGO, at :30 in even hours, 36 minutes.'}),
 '520': ('Lázně Bělohrad – Miletín – Úhlejov – Zdobín and back by Borek and Vřesník: the round the real bus makes from 12:34 to 14:22. Simplified: later the real bus makes shorter rounds; here the same round every 90 minutes. To Zdobín one stays on the bus at Miletín and Úhlejov.',
   {'520': 'Every 90, 1 bus: Lázně Bělohrad 12:34, 14:04, 15:34, 17:04, 18:34 to Miletín, 14 minutes; Miletín 12:52, 14:22, 15:52, 17:22, 18:52 to Úhlejov, Chroustov, 11 minutes; Chroustov 13:05, 14:35, 16:05, 17:35, 19:05 to Zdobín, 14 minutes; Zdobín 13:21, 14:51, 16:21, 17:51, 19:21 by Borek and Vřesník to Lázně Bělohrad, 39 minutes. Miletín and Úhlejov are stops on the way, so they are typed on the real minute (no − 1).'}),
 '521': ('Hořice – Stračov – Petrovice – Sadová every two hours. The 17:20 really ends at Pšánky.',
   {'521': 'Every 120, 1 bus: Hořice :10 in odd hours, 60 minutes; Sadová, railway station :28 in even hours, 29 minutes. The real minutes.'}),
 '523': ('Hořice – Ostroměř – Mlázovice, two buses there and one back.',
   {'523': 'Every 480, 1 bus: Hořice 13:25 and 15:12, 27 minutes; Mlázovice 13:54 and 15:41, 25 minutes. The 15:41 has no real bus.'}),
 '524': ('Hořice – Jeřice – Cerekvice nad Bystřicí – Sadová; the bus turns at Sadová and passengers may stay on. The 17:20 really ends at Cerekvice, Třebovětice.',
   {'524': 'Every 480, 1 bus: Hořice 12:45, 14:57 and 17:20, 37 minutes; Sadová, railway station 13:30, 15:35 and 18:05, 37 minutes. The 18:05 has no real bus. Passengers may stay on at Sadová, so it is typed on the real minute (no − 1).'}),
 '536': ('Stará Paka – Nová Paka – Pecka – Mostek – Dvůr Králové nad Labem every two hours, and between Nová Paka and Pecka once an hour. At Nová Paka the bus from Dvůr Králové (14:57) runs on as 535 round Levínská Olešnice, passengers stay on: line 536 + 535. One more bus from Pecka is on the card of 538. '
         'The short line to Pecka goes in turn by Štikov and by Přibyslav and Radkyně, where the real 16:03 is the only afternoon bus; that one really goes on to Bílá Třemešná.',
   {'536 + 535': 'Every 120, 2 buses: Stará Paka, Ústí :35 in even hours by the railway station (:43) to Dvůr Králové, 86 minutes; Dvůr Králové, bus station :05 in even hours to Nová Paka, 57 minutes; on at :05 in odd hours as 535 round Stará Paka, Ústí and Levínská Olešnice, 50 minutes; '
                  'Nová Paka :05 in even hours as 536 to Stará Paka, Ústí, 17 minutes. Where the bus runs on as 535, Nová Paka is a stop on the way, so it is typed on the real minute (no − 1).',
    '536 Pecka': 'Every 240, 1 bus: Stará Paka, Ústí 13:35 and 17:35 by Nová Paka (14:03, 18:03) and Štikov to Pecka, 41 minutes, back to Nová Paka 14:20 and 18:20, 14 minutes; Nová Paka 12:03 and 16:03 by Přibyslav and Radkyně to Pecka, 14 minutes, back 12:20 and 16:20 the same way, 15 minutes; then empty to Ústí. The real 18:03 starts at Nová Paka.'}),
 '535': ('Nová Paka – Stará Paka – Ústí – Levínská Olešnice – Horka – Nová Paka, a loop: on the card of 536, line 536 + 535, at Nová Paka :05 in odd hours. The real loops start at 13:30 and 15:05, the 15:05 is the bus that comes from Dvůr Králové; the 17:10 ends at Levínská Olešnice, Žďár, and a bus goes back from Karlov, horní at 17:45.', {}),
 '537': ('Pecka – Staňkov and the loop by Bukovina u Pecky and Kal, one short afternoon run. Staňkov, Bukovina and Kal have no other bus.',
   {'537': 'Every 480, 1 bus: Pecka 14:55 to Staňkov, 5 minutes; Staňkov 15:00 back at once, 5 minutes; Pecka 15:07 round by Bukovina and Kal, 20 minutes.'}),
 '538': ('Nová Paka – Vidochov – Stupná – Pecka every two hours. At Pecka the bus runs on as 536 back to Nová Paka, passengers stay on: line 538 + 536, as the real 15:43. The real 13:43 goes on from Nová Paka to Stará Paka, Ústí; here one changes at Nová Paka to the :05 of 536. The 17:15 really ends at Stupná.',
   {'538 + 536': 'Every 120, 1 bus: Nová Paka :15 in odd hours as 538 to Pecka, 23 minutes; on at :43 in odd hours as 536 by Štikov to Nová Paka, 14 minutes. Pecka is a stop on the way, so it is typed on the real minute (no − 1).'}),
 '539': ('Nová Paka – Kumburský Újezd – Úbislavice – Zboží – Nová Paka, a loop in both directions. Simplified: two real loops one way and three the other from 12:00 to 20:00; here three each way.',
   {'539': 'Every 160, 1 bus: Nová Paka 13:35, 16:15, 18:55 by Lomnická and Zápříčnice first, 34 minutes; 12:35, 15:15, 17:55 by Studénka first, 32 minutes.'}),
 '635001': ('MHD Nová Paka runs in the morning only: J. Grafka 6:56, 7:36, 9:15 and 10:55, on a road that changes from day to day. It is typed because J. Grafka, U Studénky, U Smeťáku, U Penny, U Kapličky and Masarykovo náměstí have no other bus. Na Vyhlídce and Na Habeši have a bus on some days only and are left off.',
   {'MHD Nová Paka': 'Every 480, 1 bus: J. Grafka 6:56, 7:36, 9:15 and 10:55 round the town and back, 32 minutes, on the road of the 6:56. The repeats from 14:56 on have no real bus.'}),
}
for L_, (n_, w_) in TX.items():
    x_ = LINES[L_]; assert not x_['note'] and {y['name'] for y in x_['sim']} == set(w_), (L_, [y['name'] for y in x_['sim']], list(w_))
    x_['note'] = n_
    for y in x_['sim']: y['why'] = w_[y['name']]
assert set(TX) == set(LINES), set(TX) ^ set(LINES)

c['lines'] = LINES
c['unmodelled'] = {'525': 'Hořice – Holovousy – Hořice, two morning rounds (6:20 and 7:25) and nothing later. All its stops have 155, 504 or 523.'}
EXC = [   # (stops, why)
 (['Máslojedy, obec'], 'On one afternoon bus of 108 (14:33 from Hořiněves, odbočka železniční zastávka) and three in the morning. Máslojedy, u váhy is on 108.'),
 (['Kozojedy, odbočka Volanice'], 'On the 16:05 and the 19:05 of 150 from Nový Bydžov and four morning buses. Kozojedy, obecní úřad is on 150.'),
 (['Velichovky, Hustířany, točna', 'Velichovky, Hustířany, autoservis', 'Velichovky, točna', 'Velichovky, lázně'], 'One afternoon bus of 315 each way (13:54 from Hustířany, 14:35 from Hořiněves). Velichovky and Hustířany are on 312 (Náchodsko).'),
 (['Smiřice, Rodov, Obecní dům', 'Račice nad Trotinou, váha'], 'On the three afternoon buses of 315 that go to Hořiněves straight instead of by Lužany. Rodov, hřiště and Račice, obecní úřad are on 107 + 315.'),
 (['Jaroměř, Na Obci', 'Jaroměř, poliklinika', 'Jaroměř, gymnázium'], 'On one afternoon bus each of 311 and 315. 312 and 330 (Náchodsko) call there too, and the other Jaroměř stops are on 112, 311 and 315.'),
 (['Libáň, Psinice, transformátor', 'Libáň, Psinice, kostel', 'Libáň, Křešice'], 'The short 503 at 12:50. 723 (Mladoboleslavsko) calls at Psinice both ways and at Křešice towards Libáň only.'),
 (['Jičín, Popovice, cihelna'], 'On one afternoon and one morning bus of 508. Popovice, škola and odbočka Tuř are on 150.'),
 (['Kacákova Lhota, Náchodsko', 'Kacákova Lhota, odbočka Náchodsko'], 'On one bus a day, the 15:45 of 508 from Jičín; none goes back. Kacákova Lhota is on 508.'),
 (['Zelenecká Lhota, hostinec', 'Staré Hrady, rozcestí'], 'On the 15:40 of 509 from Jičín and short buses. Zelenecká Lhota, rozcestí is on 509, Staré Hrady, zámek on 503.'),
 (['Horní Brusnice, kostel', 'Horní Brusnice, dolní', 'Horní Brusnice, viadukt'], 'In the afternoon on the 16:03 of 536 from Nová Paka only. 975 (Trutnovsko) calls there.'),
 (['Divec, obecní úřad', 'Divec, odbočka'], 'In the afternoon on the 14:08 of 112 from Jaroměř only. 111 (Rychnovsko) stops at Divec, odbočka, town line 5 in Divec.'),
 (['Hradec Králové, Slatina, zastávka', 'Hradec Králové, Slatina, zahrádky', 'Hradec Králové, Sněžka', 'Hradec Králové, Stoletá'], 'In the afternoon on the 14:08 of 112 from Jaroměř only. 111 (Rychnovsko) and town lines serve that side of the town.'),
 (['Jeníkovice, Polsko', 'Jílovice, odbočka Vysoký Újezd', 'Jílovice'], 'In the afternoon on the 15:50 and the 17:32 of 110 from Třebechovice only. 111 (Rychnovsko) calls there every hour.'),
 (['Ledce, pivovar'], 'In the afternoon on the 15:50 of 110 from Třebechovice only. 264 (Rychnovsko) calls there.')]
PLACES = [   # stops with a bus only outside the afternoon that no line here calls at (rule: every place has a bus; registers/HKK/places_check.py)
 (['Ohaveč', 'Holín, Horní Lochov', 'Dolní Lochov, hlavní silnice'], 'One morning bus of 512 (7:01 from Jičín). 412 (Mladoboleslavsko) calls there both ways.'),
 (['Libošovice, Vesec u Sobotky, rozcestí', 'Libošovice, Nepřívěc', 'Sobotka, koupaliště'], 'One morning bus of 512 (7:44 from Sobotka). 714 (Mladoboleslavsko) calls there both ways.'),
 (['Rybitví, Uma', 'Rybitví, závod', 'Pardubice, Semtín, hlavní brána', 'Pardubice, Semtín, železniční zastávka', 'Pardubice, Poděbradská', 'Pardubice, Terminál Univerzita', 'Pardubice, Masarykovo náměstí'],
  'One morning bus of 109 each way goes on to Pardubice. 607 (Pardubicko) calls at all these stops every hour.'),
 (['Kopidlno, Ledkov'], 'One late bus of 503 (22:27 from Jičín). 723 (Mladoboleslavsko) calls there both ways.'),
 (['Třebnouševes, Ostrov, odbočka', 'Třebnouševes, náves'], 'One morning bus of 521 each. Třebnouševes, prodejna and Vinice are on 521; Ostrov is a turn-off.'),
 (['Všestary, Rozběřice, hlavní silnice'], 'Morning and late buses of 108 and 504. Rozběřice, pomník is on 108.'),
 (['Lázně Bohdaneč, Na Lužci'], 'Three morning buses of 109 and the 12:30. The bus station is on 109.'),
 (['Měník, Barchůvek'], 'A morning school round of 102 (7:00 from Nový Bydžov). Barchůvek, REKOM is on 102.'),
 (['Podhorní Újezd a Vojice, Vojice, náves'], 'One morning bus of 523 (6:55 from Mlázovice). Vojice, odbočka is on 504 and 523.'),
 (['Nová Paka, Vrchovina, hasičská zbrojnice', 'Nová Paka, Vrchovina, dolní'], 'One morning bus of 538 (6:26 from Stupná). Vrchovina, hlavní silnice is on 530, 535 and 538.'),
 (['Nová Paka, Na Vyhlídce', 'Nová Paka, Na Habeši'], 'One morning round of MHD Nová Paka, not every day. Its other stops are typed.'),
 (['Libuň, náves'], 'One morning bus of 511 (6:25 from Hrdoňovice). Libuň, obecní úřad is on 370 and 551.'),
 (['Vysoké Veselí, Družstevní'], 'An early and an evening bus of 508. Vysoké Veselí, náměstí is on 508 and 155.'),
 (['Jičín, TESCO'], 'Two morning rounds of MHD Jičín. The stops round it are on the line.'),
 (['Turnov, Na Lukách'], 'One morning bus of 370 (5:55 from Liberec). Turnov has the terminal and u masny on 370.')]
c['coverage_exceptions'] = {k: why for ks, why in EXC + PLACES for k in ks}
c['owner_checks'] = [
 ['Road works', 'Lines with long closures are typed as they run now. Round Ostroměř and Konecchlumí (until 31 December 2028): 155, 515 and 523, and 514 runs only because of it. Afterwards 155 calls again at Domoslavice, Nové Smrkovice and Chomutice, Obora, and 515 at Sobčice and Konecchlumí, odbočka Kovač. '
  'Jičín, Ruská street (until 30 June 2027): 503 and 509 get Nové Město, Lidické náměstí back, the town line Nové Město, Raisova and Javůrkova louka; 512 no longer calls at Komenského náměstí. Dvůr Králové (until about summer or autumn 2027): 107 and 536 use the stops in Dobrovského and 17. listopadu. '
  '108 (until 31 August 2027) leaves out Světí, jih and Bříza, náves on one morning bus.', 'the regular timetables, with other minutes and these stops.'],
 ['102', 'Typed every 80 minutes. The real buses leave up to 35 minutes from a slot, among them Hradec Králové 13:45 and 14:45 and Nový Bydžov 12:15, 13:15 and 16:15. The 18:45 from Hradec Králové goes round by Kosice, which has no bus towards Nový Bydžov here; it has 103 and the way back of 102. The 14:10 from Nový Bydžov goes by Radíkovice and Stěžery, which have 105.', 'the real minutes, every 480 with six times each way, 3 buses instead of 2.'],
 ['103', 'Typed every 80 minutes. The real 13:20 and 17:20 from Hradec Králové and 14:40 and 18:40 from Chlumec are on a slot, the others 20 to 40 minutes away.', 'every 60 at the real :20 and :40, 3 buses instead of 2.'],
 ['104', 'Typed every 160 minutes. The real 18:20 from Hradec Králové is 40 minutes from a slot, the 15:27 and the 16:35 from Nechanice 26 and 42. The 18:20 goes by Těchlovice and Kratonohy, the 15:27 by Libčany, Želí and Stěžery, Hřibsko and the 16:35 by Hřibsko; those places have 105, 103, 102 and the way out of 104.', 'the real minutes, every 480 with three times each way, 2 buses instead of 1.'],
 ['105', 'The real 12:37 from Hradec Králové is 48 minutes from a slot, the 16:25 an hour, the 15:05 from Nový Bydžov 40 minutes. By Nerošov the real buses leave at 12:37 and 14:25, here at 14:25 and 18:25; by Skřivany at 13:20 and 15:05, here at 13:15 and 17:15.', 'the main line every 60, 3 buses instead of 2.'],
 ['106', 'Typed every 90 minutes. The real 13:17 and 19:20 from Hradec Králové and the 14:02 from Nechanice are on a slot; the 14:17, 15:20, 17:20, 13:15, 15:02 and 16:02 are 27 to 42 minutes away.', 'every 60 at the real minutes, 2 buses instead of 1.'],
 ['107', '107 + 315 is typed every 90 minutes. The real 14:00 from Hradec Králové and the 12:30, 15:35 and 18:30 from Jaroměř are on a slot; the 16:05 and 17:30 from Hradec Králové and the 14:39 from Jaroměř are 30 to 36 minutes away. The 12:18 from Velký Vřešťov is an hour from a slot, and from Dvůr Králové the 12:40 goes by Lanžov, here by Vilantice, and the 18:40 the other way round.',
  '107 + 315 every 120 at :05 in even hours and a 315 of its own for the rounds from Jaroměř at 12:30 and 14:39, 1 bus more.'],
 ['108', 'One bus every 90 minutes. The real 13:55 is on a slot; the 14:50, 16:15, 17:25 and 19:10 from Hradec Králové and the 15:40 and 16:58 from Cerekvice are 27 to 43 minutes away. Of the six real buses from Hradec Králové four come back; the 17:25 runs on as 107, the 19:10 ends at Boháňka.', 'the real minutes, every 480 with six times each way, 3 buses instead of 1.'],
 ['110', 'Typed every 120 minutes. From Dobruška the real 14:53 and 16:38 are 47 and 58 minutes from a slot, the 12:25 from Hradec Králové 20 and the 19:38 27. The 19:23 from Dobruška is in Hradec Králové at 20:17, here the last one at 21:28. The 15:50 and the 17:32 from Třebechovice by Jílovice have no slot on that road.',
  'a plain line Hradec Králové – Dobruška and back every 120, the same 2 buses; Štěnkov then has no bus.'],
 ['112', 'Typed every 80 minutes. The real 13:50 from Hradec Králové and the 14:08, 15:24 and 18:06 from Jaroměř are within 4 minutes of a slot, the others 13 to 40 away. The short 12:42 from Černilov has no slot of its own.', 'every 60 at the real :50 and :08, 3 buses instead of 2.'],
 ['150', 'Typed every 90 minutes. The real 13:05, 16:05 and 19:05 from Nový Bydžov and the 14:40 from Jičín are on a slot, the others 25 to 30 minutes away.', 'every 60 at the real :05 and :40, 3 buses instead of 2.'],
 ['156', 'The buses of 156 Doubravka (7:19, 7:29 and 10:20) are real in the morning only.', 'leave the line out, 1 bus fewer; nemocnice, zemědělská škola and Doubravka in Hořice and Sukorady, Kouty then have no bus.'],
 ['503', 'Dětenice has a bus every hour, really four there and three back in the afternoon.', 'every second bus only to Libáň, two lines every 120, the same 2 buses; the real 17:45 to Dětenice then ends at Libáň.'],
 ['504', 'The real 13:00 and 15:00 from Hradec Králové and the 14:00 from Jičín are 23 minutes from a slot; the 12:00 and 18:00 from Hradec Králové and the 12:57, 16:57 and 18:57 from Jičín have no real bus.', 'the real minutes, every 480 with eight times each way, 6 buses instead of 3.'],
 ['507', 'Four real buses are 13 to 25 minutes from a slot: Jičín 13:25 and 14:10, Lázně Bělohrad 12:53 and 14:05. The 18:45 from Jičín goes by Sedličky and Radim, which have 513. 507 Pecka has a bus of its own for one round in the afternoon.', 'leave 507 Pecka out, 1 bus fewer; between Pecka and Lázně Bělohrad one then changes at Bělá u Pecky.'],
 ['508', 'Typed every 80 minutes. The real 14:45 and 18:45 from Jičín are on a slot, the others from there 20 to 40 minutes away, from Vysoké Veselí 9 to 31.', 'every 60 at the real :45 and :35, 2 buses instead of 1.'],
 ['509', 'The real 12:58 from Jičín is on a slot, the 14:40 is 20 minutes away, the 15:40 and the 17:40 40; the 15:44 from Libáň 20, the 13:40 from Markvartice 40 and the 12:41 from Zelenecká Lhota to Libáň about 50. To Podhradí the 16:16 and the 16:33 back are 19 and 20 minutes away, and the rounds at 12:35 and 18:35 have no real bus.', 'the real minutes to Libáň, every 480 with four times each way, 3 buses instead of 1.'],
 ['510', 'Typed every 90 minutes. The real 12:45 and 17:40 from Jičín and the 13:03 back are 30 to 35 minutes from a slot.', 'the real minutes, every 480 with five times each way, the same 1 bus.'],
 ['511', 'Typed every 90 minutes. The real 17:35 from Jičín, which runs on to Libošovice, is on a slot; the 12:35 and the 13:35 are 30 minutes away, the 15:10 35, the 13:01 from Hrdoňovice 25 and the 15:12 from Mladějov 21. Libošovice really has one afternoon bus of this line, here one every 90 minutes.', 'the real minutes to Mladějov, every 480 with four times each way, 2 buses instead of 1, and no bus of 512 to Libošovice.'],
 ['513', 'The real buses to Dřevěnice (15:45, 17:45) and Soběraz (16:50) turn there; here they go on to Železnice or Kyje. The 16:50 is 15 minutes from a slot.', 'the real round from 13:40 to 17:20, every 240 with eight rows, the same 1 bus.'],
 ['515', 'Typed every 90 minutes. The real 12:09, 13:35 and 16:35 from Jičín are on a slot; the 14:35 and 18:35 are 30 minutes away, the 12:41, 14:25 and 16:00 from Hořice 20 to 39.', 'the real minutes, every 480 with five times each way, 3 buses instead of 2.'],
 ['520', 'Typed every 90 minutes. The real 12:34 and 15:34 from Lázně Bělohrad are on a slot, the others up to 28 minutes away. The 14:52 from Miletín really goes by Úhlejov straight to Lázně Bělohrad.', 'the whole real afternoon as one round of eight rows every 240, the same 1 bus.'],
 ['530', 'Between Lázně Bělohrad and Nová Paka the real 15:45 from Hradec Králové and the 12:13 from Nová Paka go by Uhlíře and Bělá u Pecky, here by Valdov; on that road the nearest bus is almost an hour away.', 'a line Lázně Bělohrad – Nová Paka by Bělá on these two trips, every 480, 1 bus more.'],
 ['535', 'The real loop at 13:30 is 25 minutes from a slot, and the short bus from Karlov, horní at 17:45 has none; the loop at 17:05 calls at Karlov at 17:29.', 'the real loops on a line of their own, every 480, 1 bus more.'],
 ['536', 'The real 12:03 from Nová Paka to Pecka goes by Štikov, here by Radkyně. The real 16:03 goes on from Pecka to Bílá Třemešná; here one changes to the 17:17 at Pecka.', 'a line of its own for the 16:03 to Bílá Třemešná, every 480, 1 bus more.'],
 ['539', 'Typed every 160 minutes. The real 14:20 is 45 minutes from a slot, the 16:07 and the 18:05 about 50; the 16:15 and 18:55 one way and the 12:35 and 17:55 the other have no real bus.', 'the real minutes, every 480 with three loops each way, 2 buses instead of 1.'],
 ['635001', 'The real bus runs from 6:56 to 11:30 only. The game repeats its four rounds at 14:56, 15:36, 17:15 and 18:55, without a real bus.', 'leave the line out, 1 bus fewer; six stops of the town then have no bus.']]
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable, except the road works named under To check.'],
 ['out', 'Lines of other pages that serve these towns', '405, 412, 713, 714, 718, 723, 724, 725 and 735 are on Mladoboleslavsko, 425, 585, 598 and 853 on Nymbursko, 607, 622 and the other lines from Pardubice on Pardubicko, 533 on Kutnohorsko, 406 and 522 on Trutnovsko, 111, 115 and 264 on Rychnovsko, 305, 312 and 330 on Náchodsko. '
  '350, 365, 501 and 502 from Semily and Turnov (Jičín, Valdice, Železnice, Libuň, Sobotka) are not on a page yet.']]
sys.path.insert(0, os.path.join(PIPE, 'audit')); from history import clean_config; clean_config(c)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

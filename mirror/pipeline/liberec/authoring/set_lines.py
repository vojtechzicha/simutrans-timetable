"""The line designs of the Liberec page: config.json -> lines, line_modes, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed 28 Dec 2026 on the CIS JŘ timetable of Tue 12 Jan 2027 by the big-city rules: each line at its own busiest two hours of 13:00-18:00 (15:00-17:00 where that is within one departure; trams 2 and 3 to and
from Rybníček not counted), both ends at one rate, every terminus a loop, plain intervals. Road and running time of a row are those of one real trip: the slowest one of the model window on the commonest road
there (go()). The reasoning is in method-check-2026-12-28.md. Stop names are found by substring among the line's own stops, so a renamed stop stops the run. Lines are keyed by licence (545012 = bus 12). Bus 57 is read from a term day (scripts/02b_term.py).
Edit and rerun scripts/run.py --audits."""
import collections, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
CUR = None; WIN = None
DEPOT = {'545002': {'Liberec, Rybníček'}, '545003': {'Liberec, Rybníček'}}        # trams 2 and 3 start and end their day there
lic = lambda n: '545' + str(n).zfill(3)
def S(key):
    pool = sorted({s for t in T[CUR] for s in t['S']})
    if key in pool: return key
    if 'Liberec, ' + key in pool: return 'Liberec, ' + key
    hit = [s for s in pool if s.endswith(', ' + key)] or [s for s in pool if key in s]
    assert len(hit) == 1, f'{CUR} {key}: {hit}'
    return hit[0]
def window(L):
    d = [t['dep'] for t in T[L] if not {t['S'][0], t['S'][-1]} & DEPOT.get(L, set())]; n = lambda a: sum(a <= x < a + 120 for x in d)
    b = max(range(780, 961, 10), key=lambda a: (n(a), -abs(a + 60 - 960)))
    return (900, 1020) if n(b) - n(900) <= 1 else (b, b + 120)
def begin(n, W=None):
    """start line n; its model window: W by hand ('H:MM', 'H:MM'), else window()"""
    global CUR, WIN
    CUR = lic(n); WIN = tuple(lib.tmin(x) for x in W) if W else window(CUR)
def go(fr, to, *at, W=None, via=(), notvia=(), **k):
    """a timed row: the stops and the running time of one real trip fr -> to, the slowest of the window on its commonest road; at: clock times or minutes"""
    f, t_ = S(fr), S(to); v, nv = [S(x) for x in via], [S(x) for x in notvia]; w = tuple(lib.tmin(x) for x in W) if W else WIN; q = []
    for t in T[CUR]:
        if f not in t['S'] or any(x not in t['S'] for x in v) or any(x in t['S'] for x in nv): continue
        i = t['S'].index(f); j = len(t['S']) - 1 - t['S'][::-1].index(t_) if t_ in t['S'][i + 1:] else None
        if j and w[0] <= t['times'][i] < w[1]: q.append((tuple(t['S'][i:j + 1]), t['times'][j] - t['times'][i]))
    assert q, (CUR, fr, to, 'no real trip in the window', w)
    road = collections.Counter(s for s, _ in q).most_common(1)[0][0]
    d = dict(fr=f, to=t_, at=list(at), stops=list(road), rt=max(r for s, r in q if s == road))
    if v: d['via'] = v
    if nv: d['notvia'] = nv
    d.update(k); return d
def on_as(n, fr, to, W=None, notvia=(), first=None):
    """a leg run as line n of a bus that changes its number at Rudolfov. first = the time of a round that starts so; without it no timetable: the same bus runs straight on"""
    global CUR
    me = CUR; CUR = lic(n)
    try: d = go(fr, to, first or '0:00', W=W, notvia=notvia, lines=[lic(n)])
    finally: CUR = me
    if first: d['lay'] = 2
    else: del d['at']; d.update(untimed=True, note='the same bus runs straight on')
    return d
def sim(name, every, why, *legs, W=None):
    return dict(name=name, every=every, legs=list(legs), why=why, window=list(W) if W else [lib.hm(WIN[0]), lib.hm(WIN[1])])
def line(core, note, *sims):
    LINES[CUR] = dict(core=[S(x) for x in core], note=note, sim=list(sims), anchor=lib.hm(WIN[0] + 30))
AFT = ('12:00', '20:00'); PM = ('13:00', '19:00')
FU = 'Liberec, Fügnerova'

# ------------------------------------------------------------------------------------------------ trams
LS, DH, HH, RY, VI = 'Lidové sady-ZOO', 'Dolní Hanychov', 'Horní Hanychov', 'Rybníček', 'Viadukt'
begin(2)
line([LS, FU, DH],
 'Tram 2 Lidové sady-ZOO – Fügnerova – nádraží – Dolní Hanychov every 12 minutes from 12:55 to 16:43, before and later less often. Together with 3 a tram leaves every 6 minutes. '
 'Not here: trams that start or end at Rybníček (after noon from there 12:41, to there 17:15 and 17:45).',
 sim('2', 12, 'Dolní Hanychov :07, Lidové sady-ZOO :02, 20 minutes each way, 5 trams.', go(DH, LS, '15:07'), go(LS, DH, '15:02')))
begin(3)
line([LS, FU, DH, HH],
 'Tram 3 Lidové sady-ZOO – Fügnerova – nádraží – Dolní Hanychov – Horní Hanychov every 12 minutes from 12:56 to 16:32, in the gaps of 2, before and later less often. '
 'Not here: trams that start or end at Rybníček (after noon from there 12:35, 12:43 and 12:53, to there 16:16, 17:13, 17:55 and 19:46).',
 sim('3', 12, 'Both ends :08, 25 minutes each way, 6 trams.', go(HH, LS, '15:08'), go(LS, HH, '15:08')))
VV, TS = 'Vratislavice nad Nisou, výhybna', 'Jablonec nad Nisou, Tyršovy sady'
begin(5)
line([RY, FU, VV],
 'Tram 5 Rybníček – Fügnerova – Vratislavice nad Nisou every 15 minutes from 12:51 to 18:33, in the gaps of 11: together a tram every 7 to 8 minutes. '
 'From 16:45 to 18:00 the trams from Vratislavice go on to Viadukt, and from 17:18 to 18:33 they start there, while 11 turns at Rybníček; here 5 always turns at Rybníček.',
 sim('5', 15, 'Rybníček :06, Vratislavice :00, 15 minutes out and 14 back, 3 trams.', go(RY, VV, '15:06'), go(VV, RY, '15:00')))
begin(11)
line([VI, FU, VV, TS],
 'Tram 11 Viadukt – nádraží – Fügnerova – Vratislavice nad Nisou – Jablonec nad Nisou, Tyršovy sady every 15 minutes all afternoon. '
 'The real trams stand at Viadukt for only 1 minute and leave at :10, :25, :40 and :55. Here they leave 1 minute later, so that they have 2 minutes to turn and 5 trams are enough. The trips from Jablonec from 16:38 to 17:53 and at 19:38 end at Rybníček, those from 17:28 to 18:43 start there; here all run from and to Viadukt.',
 sim('11', 15, 'Viadukt :11, Jablonec :08, 34 minutes out and 31 back, 5 trams.', go(VI, TS, '15:11'), go(TS, VI, '15:08')))

# ------------------------------------------------------------------------------------------------ buses 12 to 21
BR, ZU, LE = 'Broumovská', 'Zelené Údolí', 'Pavlovice, Letná'
begin(12)
line([BR, ZU, 'Dobiášova', FU, 'Růžodol I', LE],
 'Bus 12 Zelené Údolí – Dobiášova – Fügnerova – Růžodol I – Pavlovice, Letná, from Zelené Údolí every 10 minutes from about 14:00 to 16:00, from Letná every 8 from 14:18 to 15:54. '
 'After 16:00 only every second bus goes beyond Fügnerova (every 16 minutes); here all do. About one an hour runs from and to Broumovská instead of Zelené Údolí. '
 'The 15:35 and the 17:12 from Zelené Údolí go one stop beyond Letná, to Pavlovice, křižovatka; the 14:40, the 16:08 and the 17:44 start there. Pekárny, the stop behind Zelené Údolí, has buses only before 7:30 and after 21:00.',
 sim('12', 10, 'Zelené Údolí :05, Letná :02, 24 minutes each way, 6 buses.', go(ZU, LE, '15:05', notvia=[BR]), go(LE, ZU, '15:02', notvia=[BR])),
 sim('12 Broumovská', 60, 'Broumovská :07, Letná :37, 27 minutes out and 28 back, 1 bus. It runs in the middle between two buses from Zelené Údolí.', go(BR, LE, '15:07', W=PM), go(LE, BR, '15:37', W=PM), W=PM))
DS, SK, LK, PK = 'Doubí, sídliště', 'Škola Kateřinky', 'Kateřinky, Lesní správa', 'Pavlovice, křižovatka'
begin(13)
line([DS, FU, PK, LK, SK],
 'Bus 13 Doubí, sídliště – Vesec – Rochlice – Fügnerova – Pavlovice – Kateřinky every 21 to 32 minutes until 16:05, then every 36 to 48. From Doubí to Pavlovice, křižovatka 13, 24 and 26 share the road, one bus every 6 minutes. '
 'Until 15:33 (from the school until 16:19) most buses go on from Lesní správa to the school; here all do. An extra bus leaves the school at 13:49, only to Fügnerova.',
 sim('13', 24, 'Doubí 14:20, Škola Kateřinky 14:25, 39 minutes out and 40 back, 4 buses.', go(DS, SK, '14:20'), go(SK, DS, '14:25')))
GL = 'Růžodol I, Globus'
begin(14)
line([FU, 'Ruprechtice, sídliště', LE, 'Polní', GL],
 'Bus 14 Fügnerova – Ruprechtice – Pavlovice – Polní – Růžodol I, Globus, uneven: from Fügnerova 13:19, 14:18, 15:05, 16:01, 16:34, 17:13 and 18:12, back 13:18, 13:52, 14:49, 15:40, 16:39, 17:11, 17:48 and 18:40. Here every 30 minutes. '
 'The 13:53 from Fügnerova ends at Pavlovice, Letná. After 19:00 the buses turn at Polní.',
 sim('14', 30, 'Both ends :18, 26 minutes out and 28 back, 2 buses.', go(FU, GL, '14:18'), go(GL, FU, '14:48')))
HK, MY = 'Harcov, kostel', 'Harcov, Myslivna'
begin(15)
line([FU, 'Technická univerzita', HK, MY],
 'Bus 15 Fügnerova – Technická univerzita – Univerzitní koleje – Harcov, kostel, about every 15 minutes from 14:00 to 15:15, later every 20. Once an hour it goes on to Harcov, Myslivna.',
 sim('15', 60, 'Fügnerova :15, :30 and :45, Harcov, kostel :00, :30 and :45, 12 minutes out and 13 back, 2 buses.', go(FU, HK, '15:15', '15:30', '15:45', notvia=[MY]), go(HK, FU, '15:00', '15:30', '15:45', notvia=[MY])),
 sim('15 Myslivna', 60, 'Fügnerova :00, Myslivna :17, 15 minutes out and 17 back, 1 bus.', go(FU, MY, '15:00', W=PM), go(MY, FU, '15:17', W=PM, notvia=['Březová alej']), W=PM))
NO, MA, KP, OS = 'Kryštofovo Údolí, Novina', 'Machnín, železniční zastávka', 'Karlov pod Ještědem', 'Ostašov'
begin(16)
line([FU, 'nádraží', OS, KP, MA, NO],
 'Bus 16 Fügnerova – nádraží – Ostašov every 20 minutes from 14:05 to 17:05, to four ends: about once an hour to Kryštofovo Údolí, Novina and to Machnín, železniční zastávka, the third one to Ostašov or Karlov pod Ještědem; here the third one always goes to Karlov. '
 'At Fügnerova the buses change ends, so Novina and Karlov are one line with Fügnerova twice in its schedule.',
 sim('16', 60, 'To Novina :25, back :05, to Karlov :44, back :04; 35 minutes to Novina and 36 back, 18 to Karlov and 19 back. 2 buses; a line for each end would need 2 + 1.', go(FU, NO, '15:25'), go(NO, FU, '16:05'), go(FU, KP, '16:44', notvia=[MA]), go(KP, FU, '17:04', notvia=[MA])),
 sim('16 Machnín', 60, 'Fügnerova :05, Machnín :40, 22 minutes out and 23 back, 1 bus.', go(FU, MA, '16:05', notvia=[NO]), go(MA, FU, '16:40', notvia=[NO])))
begin(17)
line([FU, 'ulice 28. října', 'Aréna'],
 'Bus 17 goes round from Fügnerova by Zimní stadion, ulice 28. října and Aréna back to Fügnerova, every 30 minutes from 11:30 to 18:30, before 11:30 once an hour.',
 sim('17', 30, 'One round, 16 minutes, 1 bus.', go(FU, FU, '15:00')))
BE, UP, BL, RU = 'Bedřichov, stadion', 'U Pramenů', 'Ruprechtice, Blanická', 'Rudolfov, Česká chalupa'
begin(18)
line([FU, UP, BL, SK, RU, BE],
 'Bus 18 Fügnerova – Žižkovo náměstí – U Pramenů – Ruprechtice, Blanická – Škola Kateřinky – Rudolfov – Bedřichov, stadion. From 14:55 to 16:55 a bus leaves Fügnerova every 20 minutes: at :35 to Bedřichov, at :15 and :55 to Škola Kateřinky or only to Blanická, two stops before; here always to the school. '
 'Before and later some end at U Pramenů (12:50, 13:50, 17:45, 18:45 and 19:45). The 18s that end at Rudolfov, Česká chalupa (17:28 and 19:15 from Fügnerova) come back as 19, and those that start there (14:52, 17:50 and 19:36) come in as 19: they are on the card of 19. After school extra buses run back: three leave the school from 14:42 to 14:45 and two at 15:37. '
 'At Fügnerova the buses change ends, so Bedřichov and every second bus to the school are one line with Fügnerova twice in its schedule.',
 sim('18', 60, 'To Bedřichov :35, back :17, to Škola Kateřinky :55, back :15; 28 minutes to Bedřichov and back, 17 to the school and 18 back. 2 buses; a line for each end would need 2 + 1.', go(FU, BE, '15:35'), go(BE, FU, '15:17'), go(FU, SK, '14:55', notvia=[BE]), go(SK, FU, '15:15', notvia=[RU])),
 sim('18 Škola Kateřinky', 60, 'Fügnerova :15, Škola Kateřinky :47, 17 minutes out and 18 back, 1 bus.', go(FU, SK, '15:15', notvia=[BE]), go(SK, FU, '14:47', notvia=[RU])))
ST = 'Starý Harcov, střelnice'
begin(19)
line([FU, 'Technická univerzita', ST],
 'Bus 19 Fügnerova – Technická univerzita – Starý Harcov, střelnice every 30 to 45 minutes. Three buses go on to Rudolfov, Česká chalupa (14:35, 17:33 and 19:19) and from there as 18 by Škola Kateřinky to Fügnerova (14:52, 17:50 and 19:36); the 18s that end at Rudolfov (17:28 and 19:15 from Fügnerova) come back as 19 (17:50 and 19:37). '
 'Here one bus runs both rounds in turn; the number changes at Rudolfov. The 14:07 goes by Rudolfov to Škola Kateřinky, back at 14:27; it is not here.',
 sim('19', 30, 'Fügnerova :19, Starý Harcov :03, 12 minutes out and 14 back, 1 bus.', go(FU, ST, '16:19', notvia=[RU]), go(ST, FU, '16:03', notvia=[RU])),
 sim('19 + 18', 90, 'Out as 19, back as 18: Fügnerova 14:34, 17 and 22 minutes, back at 15:13. Then out as 18, back as 19: Fügnerova 15:19, 22 and 21 minutes, back at 16:02. The bus does not stand at Rudolfov, 1 bus.',
     go(FU, RU, '14:34', notvia=[SK], W=AFT, lay=2), on_as(18, RU, FU, W=AFT, notvia=[BE]), on_as(18, FU, RU, W=AFT, notvia=[BE], first='15:19'), on_as(19, RU, FU, W=AFT, notvia=[SK]), W=AFT))
SI, PI, UC = 'Šimonovice', 'Pilínkov', 'Doubí, UCT'
begin(20)
line([FU, 'Rochlice', 'Doubí, pošta', PI, SI],
 'Bus 20 Fügnerova – Rochlice – Doubí – Pilínkov – Šimonovice, about every 20 minutes together with 60. Line 60 goes by Vesec and Doubí, sídliště and after noon only out (13:00, 13:50, 14:10, 14:30 and 15:25 from Fügnerova); its trips are counted here. '
 'Really about every third bus ends at Pilínkov; here all go to Šimonovice. Doubí, UCT has two buses in the afternoon from Fügnerova (13:20 and 17:14) and four back (from Pilínkov 14:16, 15:21, 16:15 and 18:17), for the shifts also early and late; here one an hour each way.',
 sim('20', 60, 'Fügnerova :05 and :45, Šimonovice :13 and :33, 24 minutes out and 25 back, 2 buses.', go(FU, SI, '15:05', '15:45', notvia=[UC]), go(SI, FU, '15:13', '15:33', notvia=[UC])),
 sim('20 Doubí, UCT', 60, 'Fügnerova :25, Šimonovice :53, 25 minutes out and 29 back, 1 bus.', go(FU, SI, '15:25', via=[UC], W=PM), go(SI, FU, '14:53', via=[UC], W=PM), W=PM))
KH = 'Králův Háj'
begin(21)
line([KH, FU],
 'Bus 21 goes round from Králův Háj by Vojtěšská to Fügnerova and back by Šaldovo náměstí and poliklinika, every 10 minutes from 14:03 to 15:03, then every 12 to 15, before 14:00 and after 17:30 about every 20. Two extra buses run from Fügnerova to Králův Háj at 14:00 and 14:33, one back at 14:23.',
 sim('21', 10, 'Králův Háj :03, one round, 16 minutes, 2 buses.', go(KH, KH, '15:03')))

# ------------------------------------------------------------------------------------------------ buses 22 to 40
KM, KS, PJ, OC, CM, AM = 'Kunratice, Mšenská', 'Kunratická sídliště', 'Průmyslová zóna Jih', 'OC NISA', 'České mládeže', 'Americká'
begin(22)
line([KM, KS, FU, 'nádraží', AM, PJ, OC],
 'Bus 22 has two halves that meet at Fügnerova. To Kunratická sídliště it runs every 12 minutes from 14:10 to 17:10; until 16:00 two buses an hour, later one, go on to Kunratice, Mšenská (14:22, 14:46, 15:22, 15:46, 16:34 and 17:25), here every second one. '
 'By nádraží and Americká it runs every 20 minutes from 14:35 to 16:55, to Průmyslová zóna Jih and about once an hour to OC NISA; the 15:55, the 16:35 and the 18:15 end at Americká. '
 'Extra buses leave Průmyslová zóna Jih around two o’clock (14:07, 14:17, 14:29 and 14:39). '
 'Some buses run through Fügnerova; here everyone changes there.',
 sim('22 Kunratická sídliště', 24, 'Fügnerova 15:10, Kunratická sídliště 15:22, 10 minutes each way, 1 bus.', go(FU, KS, '15:10', notvia=[KM]), go(KS, FU, '15:22', notvia=[KM])),
 sim('22 Mšenská', 24, 'Fügnerova 15:22, Mšenská 15:54, 13 minutes out and 14 back, 2 buses.', go(FU, KM, '15:22'), go(KM, FU, '15:54')),
 sim('22 Průmyslová zóna Jih', 60, 'Fügnerova :15 and :55, Průmyslová zóna Jih :30 and :50, 22 minutes each way by České mládeže, 2 buses.', go(FU, PJ, '15:15', '15:55', via=[CM], notvia=[OC], W=PM), go(PJ, FU, '15:30', '15:50', via=[CM], notvia=[OC], W=PM), W=PM),
 sim('22 OC NISA', 60, 'Fügnerova :35, OC NISA :11, 21 minutes each way, 1 bus.', go(FU, OC, '15:35', notvia=[PJ], W=PM), go(OC, FU, '15:11', notvia=[PJ], W=PM), W=PM))
RA = 'Liberec, Radčice'
begin(24)
line([DS, FU, PK, RA],
 'Bus 24 Doubí, sídliště – Vesec – Rochlice – Fügnerova – Pavlovice, křižovatka, about every 12 minutes from 14:00 to 15:00, then about every 15, after 16:30 every 12 to 36. From Doubí to Pavlovice, křižovatka 13, 24 and 26 share the road, one bus every 6 minutes. '
 'Four buses in the afternoon go on to Radčice (from Doubí 13:51, 16:14, 17:08 and 18:20, back 14:34, 16:59 and 17:57); they have a line of their own in a gap. 28 goes to Radčice too.',
 sim('24', 12, 'Doubí :02, Pavlovice, křižovatka :06, 28 minutes out and 29 back, 6 buses.', go(DS, PK, '15:02', notvia=[RA]), go(PK, DS, '15:06', notvia=[RA])),
 sim('24 Radčice', 90, 'Doubí 13:53, Radčice 14:37, 37 minutes each way, 1 bus.', go(DS, RA, '13:53', W=PM), go(RA, DS, '14:37', W=PM), W=PM))
RS = 'Ruprechtice, sídliště'
begin(25)
line([BR, FU, RS],
 'Bus 25 Broumovská – U Lomu – Fügnerova – Ruprechtice, sídliště every 8 minutes from 14:04 to 15:08 (from Ruprechtice from 14:28 to 15:32), before and later every 10 to 13. The real buses leave Ruprechtice at the minute at which one comes in; here 2 minutes later. '
 'Extra buses run from Fügnerova to Pavlovice, křižovatka (12:55, 14:26 and 14:42, back 14:52 and 15:42) and to Broumovská (14:08).',
 sim('25', 8, 'Broumovská 15:00, Ruprechtice 15:02, 24 minutes each way, 7 buses.', go(BR, RS, '15:00'), go(RS, BR, '15:02')))
KR, SN = 'Krásná Studánka', 'Stráž nad Nisou'
begin(26)
line([DS, FU, PK, KR, SN],
 'Bus 26 Doubí, sídliště – Vesec – Rochlice – Fügnerova – Pavlovice – Krásná Studánka every 19 to 30 minutes until 15:49, then every 36 to 48. From Doubí to Pavlovice, křižovatka 13, 24 and 26 share the road, one bus every 6 minutes. '
 'Three buses each way in the afternoon go on to Stráž nad Nisou (from Doubí 13:20, 14:58 and 17:56, back 14:02, 15:41 and 18:43); they have a line of their own in a gap.',
 sim('26', 24, 'Doubí 14:32, Krásná Studánka 14:43, 33 minutes out and 34 back, 3 buses.', go(DS, KR, '14:32', notvia=[SN]), go(KR, DS, '14:43', notvia=[SN])),
 sim('26 Stráž nad Nisou', 90, 'Doubí 14:53, Stráž nad Nisou 15:41, 38 minutes out and 39 back, 1 bus.', go(DS, SN, '14:53', W=PM), go(SN, DS, '15:41', W=PM), W=PM))
PS = 'Průmyslová zóna SEVER'
begin(27)
line([FU, 'nádraží', 'Růžodol I', PS],
 'Bus 27 Fügnerova – nádraží – Růžodol I – Průmyslová zóna SEVER every 30 minutes from 14:25 to 16:55 (without a 15:25), for the shifts also early and late. Extra buses around two o’clock: from Fügnerova 13:20, 13:25 and 13:30, back 14:15 (two) and 14:25.',
 sim('27', 30, 'Fügnerova :25, Průmyslová zóna SEVER :15, 15 minutes out and 14 back, 2 buses.', go(FU, PS, '15:25'), go(PS, FU, '15:15')))
begin(28)
line([FU, 'Růžodol I', 'Stráž nad Nisou, Neumannova', PK, RA],
 'Bus 28 Fügnerova – Růžodol I – Stráž nad Nisou, Neumannova – Pavlovice – Radčice has three rounds in the afternoon (from Fügnerova 13:30, 14:50 and 15:44, back 14:00, 15:15 and 16:12) and a few early and late; here one an hour. The 14:07 ends at Pavlovice, křižovatka.',
 sim('28', 60, 'Fügnerova :50, Radčice :15, 23 minutes out and 21 back, 1 bus.', go(FU, RA, '14:50'), go(RA, FU, '15:15')))
begin(29)
line([FU, 'Univerzitní koleje', KS],
 'Bus 29 Fügnerova – Technická univerzita – Univerzitní koleje – Kunratická sídliště every 40 to 55 minutes; the last one leaves at 16:05, back at 16:27.',
 sim('29', 40, 'Fügnerova 15:25, Kunratická sídliště 15:47, 15 minutes each way, 1 bus.', go(FU, KS, '15:25'), go(KS, FU, '15:47')))
begin(30)
line([FU, 'nádraží', 'Růžodol I', SN],
 'Bus 30 Fügnerova – nádraží – Růžodol I – Stráž nad Nisou every 45 minutes from 14:35 to 17:35.',
 sim('30', 45, 'Fügnerova 15:20, Stráž nad Nisou 15:40, 16 minutes out and 17 back, 1 bus.', go(FU, SN, '15:20'), go(SN, FU, '15:40')))
GA = 'Garáže ČSAD'
begin(31, W=AFT)
line([FU, GA, PJ],
 'Bus 31 Fügnerova – Garáže ČSAD – Průmyslová zóna Jih runs for the shifts, around six, two and ten o’clock. Two trips each way of the afternoon are here at their real minutes. '
 'Not here: from Průmyslová zóna Jih the 14:30 and the 16:45, from České mládeže the 14:02 (two buses). 33, 34 and 35 run by Garáže ČSAD too, with single trips.',
 sim('31', 480, 'Fügnerova 13:15 and 13:25, Průmyslová zóna Jih 14:09 and 14:18, 14 minutes out and 15 back, 2 buses.', go(FU, PJ, '13:15', '13:25'), go(PJ, FU, '14:09', '14:18')))
KT = 'U Krematoria'
begin(38, W=AFT)
line([FU, KT],
 'Bus 38 Fügnerova – U Krematoria runs three times a day (8:30, 11:30 and 15:00, back 8:55, 11:55 and 15:25). No other bus stops at U Krematoria, so the afternoon round is here.',
 sim('38', 480, 'Fügnerova 15:00, U Krematoria 15:25, 5 minutes each way, 1 bus.', go(FU, KT, '15:00'), go(KT, FU, '15:25')))
begin(40)
line([FU, 'Nemocnice', 'poliklinika'],
 'Bus 40 goes round from Fügnerova by Šaldovo náměstí, Nemocnice and poliklinika back to Fügnerova, every 20 minutes from 5:40 to 17:00.',
 sim('40', 20, 'One round, 11 minutes, 1 bus.', go(FU, FU, '15:00')))

# ------------------------------------------------------------------------------------------------ buses 57, 59, 500, 600
begin(57)          # read from a term day, Tue 2 March 2027: scripts/02b_term.py
line([FU, 'Technická univerzita', 'Univerzitní koleje', HK],
 'Bus 57 Fügnerova – Technická univerzita – Univerzitní koleje – Harcov, kostel runs only in term time: until 8 January 2027, from the middle of February to 21 May and again from 20 September, on Fridays only until 15:45. '
 'The minutes are those of a term day, Tuesday 2 March 2027: from Fügnerova every 16 to 24 minutes from 15:31 to 17:50, before at uneven times. It runs in the gaps of 15: from Fügnerova together a bus every 7 to 8 minutes, but towards the city one 57 an hour follows the 15 from Myslivna after 2 minutes. '
 'Really most 57s turn at Univerzitní koleje; only three each way in the afternoon go on to Harcov, kostel (from Fügnerova 13:48, 14:23 and 15:10, back 14:10, 14:29 and 15:31). Here all do.',
 sim('57', 15, 'Fügnerova :08, Harcov, kostel :08, 12 minutes out and 13 back, 2 buses.', go(FU, HK, '15:08', W=PM), go(HK, FU, '15:08', W=PM)))
VS = 'Vratislavice nad Nisou, škola'
begin(59, W=('12:00', '14:15'))
line([VS, 'Tyršův Vrch'],
 'Bus 59 goes round Vratislavice from the school by Vyhlídková, Sportovní Areál and Tyršův Vrch. It is a school bus: after noon at 12:15, 13:15 and 14:15, before school two trips one way (7:17 from Vinařská, 7:39 from Tyršův Vrch). No other bus serves these streets. Here once an hour.',
 sim('59', 60, 'One round, 20 minutes, 1 bus.', go(VS, VS, '13:15')))
begin(500)
line([FU, OC], 'Bus 500 is the shopping bus Fügnerova – OC NISA, every 30 minutes from 11:55 to 18:25.',
 sim('500', 30, 'Fügnerova :25, OC NISA :13, 7 minutes out and 10 back, 1 bus.', go(FU, OC, '15:25'), go(OC, FU, '15:13')))
BA = 'Růžodol I, Bauhaus'
begin(600)
line([FU, GL, BA],
 'Bus 600 is the shopping bus Fügnerova – Šaldovo náměstí – Růžodol I, Globus, every 20 minutes from 8:10 to 19:50. Really one an hour goes on to Bauhaus (from Fügnerova at :50, back at :10); here all do, with the same two buses.',
 sim('600', 20, 'Both ends :10, 15 minutes out and 17 back, 2 buses.', go(FU, BA, '15:10'), go(BA, FU, '15:10')))

c['lines'] = LINES
c['line_modes'] = {lic(n): 'tram' for n in (2, 3, 5, 11)}
c['line_modes_why'] = '2, 3, 5 and 11 are trams; every other line runs buses.'
c['unmodelled'] = {lic(k): v for k, v in {
 23: 'Fügnerova – Růžodol I – Stráž nad Nisou, only before 8:00 and after 20:00. 30 serves Stráž nad Nisou in the afternoon; every stop but Pekárny is on another line.',
 32: 'Two trips a day for the shifts: 5:45 from Fügnerova to Růžodol I, Globus and 21:50 from Průmyslová zóna SEVER to Fügnerova. Every stop is on another line.',
 33: 'Kunratická sídliště – Dobiášova – Rochlice – Průmyslová zóna Jih, eight trips a day for the shifts, after noon 13:10 (a second bus from Krejčího 13:16) and back 14:24. Every stop is on another line.',
 34: 'Fügnerova – Ruprechtice – Růžodol I – nádraží – Průmyslová zóna Jih, nine trips a day for the shifts, after noon 13:00 and back 14:25, from nádraží 17:35 and back 18:13. Every stop is on another line.',
 35: 'Fügnerova – U Lomu – Zelené Údolí – Rochlice – Průmyslová zóna Jih, four trips a day for the shifts: 7:18 and 15:11, back 15:48 and 18:13. Every stop is on another line.',
 36: 'Two morning rounds from Fügnerova (6:38 and 7:26) by nádraží, ulice 28. října and Viadukt. U Soudu and Jungmannova have only these two buses.',
 37: 'Two trips a day: 5:06 Františkov, sídliště – Pilínkov and 14:15 Pilínkov – Fügnerova. Every stop is on another line.',
 51: 'One school trip, 7:30 from Fügnerova to základní škola Jabloňová, which has no other bus.',
 52: 'Two school trips, 7:40 and 7:47 from Fügnerova to Králův Háj. Every stop is on another line.',
 53: 'Six school trips between Fügnerova and Škola Kateřinky, after noon 13:44 out and 14:05 back. Every stop is on 18.',
 55: 'One school trip, 7:10 from Škola Kateřinky by Radčice and Ruprechtice to Fügnerova.',
 56: 'One school trip, 7:20 from Králův Háj to Kunratická sídliště. Every stop is on another line.',
 60: 'Fügnerova – Vesec – Doubí, sídliště – Pilínkov – Šimonovice for the schools: two buses at 7:16 from Šimonovice, after noon only out (13:00 twice, 13:50, 14:10, 14:30 and 15:25). They are counted on the card of 20; every stop is on another line.',
 91: 'Night bus, one round from Fügnerova at 0:20. Every stop is on another line.',
 92: 'Night bus, one round from Fügnerova at 0:20, and one school trip at 13:58 from Fügnerova to Letná.',
 93: 'Night bus, one round from Fügnerova at 0:20. Every stop is on another line.',
 94: 'Night bus, one round from Fügnerova at 0:20. Every stop is on another line.',
 97: 'Night bus, one trip at 3:13 from Žitavská to nádraží. Every stop is on another line.',
 98: 'Night bus, one trip at 3:31 from Doubská to nádraží. Every stop is on another line.',
 99: 'Night bus, one trip at 3:12 from Broumovská to nádraží. Every stop is on another line.'}.items()}
c['coverage_exceptions'] = {'Liberec, základní škola Vrchlického': 'Only two school trips a day stop there, 55 at 7:45 and 92 at 14:11. The stops before and after it, Ruprechtice, Hlávkova and Vrchlického, are served.'}
c['owner_checks'] = [
 ['12 and 25', 'Both run as in their busiest hours, 14:00 to 16:00: 12 every 10 minutes, 25 every 8. After 16:00 every second 12 really ends at Fügnerova and 25 runs every 10 to 13 minutes. From Fügnerova towards Zelené Údolí 12 really runs every 8 minutes from 14:33 to 17:13, the other way from 16:08 to 17:28.',
  '12 every 12 minutes: 5 buses instead of 6. 25 every 10: 6 instead of 7.'],
 ['13, 24 and 26', 'Between Doubí, sídliště and Pavlovice, křižovatka a bus every 6 minutes, as from 13:50 to 15:30; from 16:00 on they are really 8 to 12 minutes apart. With the two branch lines 15 buses.',
  '24 every 15, 13 and 26 every 30: together every 7 to 8 minutes, 13 buses.'],
 ['18 and 22', 'Around the end of school and of the shifts more buses come back than here. 18 from U Pramenů to Fügnerova from 14:40 to 16:40: eight, really ten, some of them extra school buses. '
  '22 from Průmyslová zóna Jih and OC NISA: six in two hours, really eight from 14:00 to 16:00.',
  'One more an hour each way: 18 with 4 buses instead of 3, 22 to Průmyslová zóna Jih with 3 instead of 2.']]
c['network_state'] = [
 ['in', 'Timetables valid on Tuesday 12 Jan 2027', 'Every line as DPMLJ runs it that day. Trams 2 and 3 run the whole way to Lidové sady-ZOO again since 23 December 2026.'],
 ['in', 'Tram track Jánská – Rybníček – Žitavská', 'Nothing is closed on 12 January 2027. The track is to be rebuilt from the middle of March 2027 for about 11 months; that touches 2, 3, 5 and 11, and there is no timetable for it yet.'],
 ['in', 'Single tram cars', 'All trams are single cars, the usual form in Liberec; which cars run on which line is not recorded.'],
 ['in', 'Bus 57', 'It has no trip on 12 January 2027, so it is read from a term day, Tuesday 2 March 2027.'],
 ['out', '902 and 903', 'Ended on 23 December 2026.'],
 ['out', '39, 54 and 58', 'Not on ordinary workdays: 39 at weekends and on holidays, 54 two school trips on Fridays, 58 one trip on Sunday evenings.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

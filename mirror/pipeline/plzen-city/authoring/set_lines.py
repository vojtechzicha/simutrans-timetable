"""The line designs of the Plzeň city page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed 22 Dec 2026 on PMDP's timetable of Tue 12 Jan 2027 by the big-city rules: each line at its own busiest two hours of 13:00-18:00 (15:00-17:00 where that is within one departure; trips to and from
the depots are not counted), both ends at one rate, every terminus a loop, plain intervals. Road and running time of a row are those of one real trip: the slowest one of the model window on the
commonest road there (go()). The reasoning is in method-check-2026-12-22.md. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.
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
DEPOT = {'Plzeň, Karlov', 'Plzeň, Cínová', 'Plzeň, Vozovna Slovany', 'Plzeň, Zátiší', 'Plzeň, Ke Karlovu'}
def S(key):
    pool = sorted({s for t in T[CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if s.endswith(', ' + key)] or [s for s in pool if key in s]
    assert len(hit) == 1, f'{CUR} {key}: {hit}'
    return hit[0]
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def C(key):
    """a core point: a stop of the line, or on a joint card the exact name of a stop of the other line"""
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def window(*lines):
    """the busiest two hours of 13:00-18:00 of these lines together, trips to and from the depots left out; 15:00-17:00 where that is within one departure"""
    d = [t['dep'] for L in lines for t in T[L] if t['S'][0] not in DEPOT and t['S'][-1] not in DEPOT]; n = lambda a: sum(a <= x < a + 120 for x in d)
    b = max(range(780, 961, 10), key=lambda a: (n(a), -abs(a + 60 - 960)))
    return (900, 1020) if n(b) - n(900) <= 1 else (b, b + 120)
def begin(L, *lines, W=None):
    """start line L; its model window: W by hand ('H:MM', 'H:MM'), else window() of the line (or of `lines` together)"""
    global CUR, WIN
    CUR = L; WIN = tuple(lib.tmin(x) for x in W) if W else window(*(lines or [L]))
def go(fr, to, at, W=None, via=(), notvia=(), L=None, **k):
    """a timed row: the stops and the running time of one real trip fr -> to, the slowest of the window on its commonest road; L: a row run as another line (the bus changes number)"""
    global CUR
    me = CUR; CUR = L or CUR
    try:
        f, t_ = S(fr), S(to); v, nv = [S(x) for x in via], [S(x) for x in notvia]; w = tuple(lib.tmin(x) for x in W) if W else WIN; q = []
        for t in T[CUR]:
            if f not in t['S'] or any(x not in t['S'] for x in v) or any(x in t['S'] for x in nv): continue
            i = t['S'].index(f); j = len(t['S']) - 1 - t['S'][::-1].index(t_) if t_ in t['S'][i + 1:] else None
            if j and w[0] <= t['times'][i] < w[1]: q.append((tuple(t['S'][i:j + 1]), t['times'][j] - t['times'][i]))
        assert q, (CUR, fr, to, 'no real trip in the window', w)
        road = collections.Counter(s for s, _ in q).most_common(1)[0][0]
        d = dict(fr=f, to=t_, at=at if isinstance(at, list) else [at], stops=list(road), rt=max(r for s, r in q if s == road))
        if v: d['via'] = v
        if nv: d['notvia'] = nv
        if L: d['lines'] = [L]
        d.update(k); return d
    finally: CUR = me
def sim(name, every, why, *legs, W=None):
    return dict(name=name, every=every, legs=list(legs), why=why, window=list(W) if W else [lib.hm(WIN[0]), lib.hm(WIN[1])])
def line(core, note, *sims):
    a = lib.line_anchor(T[CUR], dict(peak_minute=960)); own = a['anchor'] - 30 == WIN[0] or (not a['moved'] and WIN == (900, 1020))
    LINES[CUR] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({} if own else {'anchor': lib.hm(WIN[0] + 30 if WIN != (900, 1020) else 960)}))
def on(L, other):
    """line L has no card of its own: it is on the card of another line"""
    LINES[L] = dict(core=[], note=f'On the card of {other}.', sim=[])
BATTERY = 'only trolleybuses that run without a wire can work it: 565 to 626 (26 Tr 565–582, every 26 TrNU and 27 TrNU)'
DAY = ('12:00', '20:00')

# ------------------------------------------------------------------------------------------------ trams
begin('1'); SL, BO = 'Slovany', 'Bolevec'
line([SL, 'Hlavní nádraží', BO],
 'Tram 1 Slovany – Hlavní nádraží – Bolevec every 5 minutes from 12:49 to 16:04 (from Bolevec from 13:41 to 16:21), later every 6 to 8. Trams that end at Vozovna Slovany (from Bolevec 15:46, 15:56, 17:21, 17:44 and 18:02) leave Bolevec in the same pattern; here all turn at Slovany. At Hlavní nádraží 2 leaves 1 minute after it towards the centre, as really from 14:52 to 15:52, and 3 minutes after it the other way (really 2 to 3).',
 sim('1', 5, '23 minutes out and 24 back, 11 trams.', go(SL, BO, 4), go(BO, SL, 1)))

begin('2'); SV, SK = 'Světovar', 'Skvrňany'
line([SV, 'Hlavní nádraží', SK],
 'Tram 2 Skvrňany – Hlavní nádraží – Světovar every 5 minutes from about 14:00 to 16:20, before and later every 6 to 8. At Hlavní nádraží it leaves 1 minute after 1 towards the centre, as the real trams do from 14:52 to 15:52, and 3 minutes after it towards Světovar (really 2 to 3).',
 sim('2', 5, '28 minutes from Skvrňany and 26 back, 12 trams.', go(SK, SV, 2), go(SV, SK, 3)))

begin('4'); KO, UN, BR = 'Košutka', 'Univerzita', 'Bory'
line([KO, 'Sady Pětatřicátníků', BR, UN],
 'Tram 4 from Košutka through the centre to Bory every 3 minutes from 14:01 to 16:04, mostly in turn to Univerzita and to Bory; from 16:04 to 17:44 every 4. '
 'The trams change ends at Košutka, so it is one line with Košutka twice in its schedule. Trams to Vozovna Slovany (from Košutka 16:22, 16:34, 16:46, 17:56 and 18:01, from Bory 16:19, 16:36 and 18:30) are not here.',
 sim('4', 6, 'To each end every 6 minutes: 25 minutes to Univerzita and 24 back, 23 to Bory and 22 back. 19 trams; a line for each end would need 10 + 10 with 3 minutes to turn.',
     go(KO, UN, 4, lay=3), go(UN, KO, 2, lay=3), go(KO, BR, 1, notvia=[UN], lay=3), go(BR, KO, 1, notvia=[UN], lay=3)))

# ------------------------------------------------------------------------------------------------ trolleybuses
begin('10'); TY, CR, CE = 'Tylova', 'Čechurov', 'Černice'
line([TY, 'Slovany', CR, CE],
 'Trolleybus 10 goes round through the centre (Tylova – Mrakodrap – U Radbuzy – Jižní Předměstí – Tylova) and by Slovany and Čechurov to Černice, every 12 minutes from 14:08 to 17:08. In these hours about half of the real ones end at Čechurov, from about 7:30 to 13:38 and from 16:56 on all; here every one goes on to Černice. '
 'At Tylova the real trolleybuses go straight on; here they leave Černice 2 minutes earlier, so that there is time at Tylova. Not here: trips from Cínová and to Karlov.',
 sim('10', 12, 'Tylova :08, Černice :06, 23 minutes out and 24 back, 5 trolleybuses.', go(TY, CE, 8), go(CE, TY, 6)))

begin('11'); UH, KR, MA, CH = 'Ústřední hřbitov', 'Křimice', 'Malesice', 'CAN Husova'
line([UH, 'Hlavní nádraží', CH, 'Náves Radčice', MA, KR],
 'Trolleybus 11 from Ústřední hřbitov by Hlavní nádraží, CAN Husova and Radčice every 15 minutes from 13:12 to 18:12, in turn to Křimice and to Malesice. At Ústřední hřbitov the trolleybuses change ends, so it is one line. '
 f'There is no wire from CAN Husova to Malesice and Křimice; {BATTERY}. Before 13:00 every second one turns at CAN Husova, as the 18:42 from Ústřední hřbitov does (back at 19:02). Not here: trips from Cínová and to Karlov.',
 sim('11', 30, 'To each end every 30 minutes: 32 minutes to Křimice and 33 back, 31 to Malesice and 31 back. 5 trolleybuses; a line for each end would need 3 + 3.',
     go(UH, KR, 12, notvia=[MA]), go(KR, UH, 18, notvia=[MA]), go(UH, MA, 27, notvia=[KR]), go(MA, UH, 5, notvia=[KR])))

begin('12'); NH, BZ, LK = 'Nová Hospoda', 'Božkov', 'Letkov, V Podlesí'
line([NH, 'Zátiší', 'Mrakodrap', BZ, LK],
 'Trolleybus 12 Nová Hospoda – Škoda III. brána – centre – Nádraží Slovany – Božkov, from Nová Hospoda every 5 minutes from 14:01 to 15:20 and from Božkov every 5 to 6 from 14:00 to 15:45, then every 6 to 8, from 17:22 on every 10 to 15. '
 'Two in the afternoon go on to Letkov, V Podlesí (12:53 and 14:15, back 13:47 and 15:13); V Podlesí has no other bus, so these have a line of their own, two times a few minutes off, so that one trolleybus can do both. Their road is that of the closure of Plzeňská street in Letkov, until about 30 June 2027. '
 f'There is no wire from Božkov to Letkov; {BATTERY}. Not here: trips to and from Karlov, Cínová and Zátiší, and those that start at Nádraží Slovany (until 13:38).',
 sim('12', 5, '30 minutes each way, 13 trolleybuses.', go(NH, BZ, 0, notvia=[LK]), go(BZ, NH, 2, notvia=[LK])),
 sim('12 Letkov', 480, 'Nová Hospoda 12:53 and 14:18, Letkov, V Podlesí 13:40 and 15:13, 38 minutes out and 36 back, 1 trolleybus.', go(NH, LK, ['12:53', '14:18'], W=DAY), go(LK, NH, ['13:40', '15:13'], W=DAY), W=DAY))

begin('13'); ND, NC = 'Na Dlouhých', 'NC Černice'
line([ND, 'Goethova', 'Slovany', CE, NC],
 'Trolleybus 13 Na Dlouhých – centre – Slovany – Černice – NC Černice every 12 minutes from 13:57 to 17:05, before and later every 15. '
 f'There is no wire from U Staré Kovárny to NC Černice; {BATTERY}. The 16:41, the 17:17 and the 19:40 from Na Dlouhých end at Černice. Not here: trips from Cínová and to Karlov.',
 sim('13', 12, '37 minutes out and 36 back, 7 trolleybuses.', go(ND, NC, 5), go(NC, ND, 9)))

begin('14'); PA, SB = 'Pařížská', 'Sídliště Bory'
line([PA, 'Zimní stadion', SB],
 'Trolleybus 14 Pařížská – Doudlevce – Tyršův most – Sídliště Bory. In the afternoon peak every 20 to 32 minutes (from Pařížská 13:35, 14:06, 14:26 and 14:56, from Sídliště Bory 13:46, 14:06, 14:36 and 15:08), later once an hour. The 15:28 ends at Tyršův most. Not here: trips from Cínová and to Karlov.',
 sim('14', 30, '18 minutes out and 20 back, 2 trolleybuses.', go(PA, SB, 28), go(SB, PA, 6)))

begin('15'); LO, BP = 'Lobzy', 'Borská pole'
line([LO, 'Hlavní nádraží', 'Karlov', BP, NH],
 'Trolleybus 15 from Lobzy by Hlavní nádraží, the centre and Karlov every 10 minutes, most of them to Borská pole and one or two an hour to Nová Hospoda (from Lobzy 13:52, 14:22, 15:48, 16:14, 16:44 and 17:44, back 14:37, 15:44, 16:34 and 17:35). '
 'Here Borská pole has a trolleybus every 10 minutes and Nová Hospoda its own line in the gaps: from Lobzy about one an hour more than really, between Hlavní nádraží and Borská pole one an hour fewer from 14:00 to 16:00, because the short trips are missing. Not here: short trips from Borská pole (14:05, 14:15, 14:26, 18:04 and 18:13) and from Nová Hospoda (15:09, 17:10 and 19:02) to Hlavní nádraží, from there to Borská pole (from 12:22 to 13:12, 14:34, 14:46, 15:52 and 17:48) and Nová Hospoda (15:06 and 18:34), and trips to Karlov.',
 sim('15', 10, '29 minutes each way, 7 trolleybuses.', go(LO, BP, 2, notvia=[NH]), go(BP, LO, 7, notvia=[NH])),
 sim('15 Nová Hospoda', 40, 'Lobzy 15:47, Nová Hospoda 15:10, 31 minutes out and 32 back, 2 trolleybuses.', go(LO, NH, '15:47', W=('13:30', '18:00')), go(NH, LO, '15:10', W=('13:30', '18:00')), W=('13:30', '18:00')))

begin('16'); DO = 'Doubravka'
line([DO, 'Hlavní nádraží', 'Jižní Předměstí', SB],
 'Trolleybus 16 Doubravka – Hlavní nádraží – centre – Nemocnice Bory – Sídliště Bory every 5 to 6 minutes from 14:00 to 16:50, before and later every 6 to 8. Not here: trips from Cínová and to Karlov.',
 sim('16', 5, '28 minutes out and 31 back, 13 trolleybuses.', go(DO, SB, 4), go(SB, DO, 0)))

begin('17', W=DAY)
line([DO, 'Hlavní nádraží', 'Karlov', NH],
 'Trolleybus 17 Doubravka – Hlavní nádraží – Karlov – Borská pole – Nová Hospoda runs for the shifts at Borská pole, most of all around six, two and ten o’clock. Here are the trips of the afternoon at their real minutes; the 18:07 really ends at Hlavní nádraží. '
 'Not here: from Nová Hospoda the 13:30 and the 14:11, the 12:57 from Hlavní nádraží, and trips to and from Karlov. 15 and 16 have all its stops.',
 sim('17', 480, 'Doubravka 13:11, 13:39, 15:20 and 17:12, Nová Hospoda 14:06, 14:18, 16:10 and 18:07, 30 minutes out and 36 back, 2 trolleybuses.', go(DO, NH, ['13:11', '13:39', '15:20', '17:12']), go(NH, DO, ['14:06', '14:18', '16:10', '18:07'])))

begin('18', W=('14:00', '18:00'))
line([CH, 'Karlov', BP],
 'Trolleybus 18 CAN Husova – Karlov – Borská pole, once an hour from 13:30 to 16:30 and at 17:55, with one more at 13:22 (back at 14:18). It also runs from 5:10 to 7:57 and around 22:00. Not here: trips from Cínová and to Karlov.',
 sim('18', 60, 'CAN Husova :30, Borská pole :05, 16 minutes out and 15 back, 1 trolleybus.', go(CH, BP, 30), go(BP, CH, 5)))

begin('22'); KT, MV, S8, UP, JA = 'Koterov', 'Malvíny', 'Škoda VIII. brána', 'U Přivaděče', 'Jasmínová'
line([KT, 'Slovany', 'Karlov', S8, MV],
 'Trolleybus 22 Koterov – Slovany – Tyršův most – Nemocnice Bory – Karlov, about every 15 minutes from 14:11 to 16:45, half of the trips to Malvíny and half to Škoda VIII. brána, the stop next to Karlov. '
 'At Koterov the trolleybuses change ends, so it is one line. After 15:22 none starts at Škoda VIII. brána, only later ones end there; here it has a trolleybus every 30 minutes each way. '
 'The 14:26, 15:26 and 16:26 from Koterov call at U Přivaděče; here every trip to Škoda VIII. brána does. The 17:36 and the 18:46 from Koterov end at Slovany, the 18:10 and the 19:20 start there. Jasmínová has one round in the afternoon and hourly ones in the morning; no other line stops there, so it has its own line. The list below has only the two trolleybuses to Škoda VIII. brána that call at U Přivaděče; after noon the others leave Koterov at 13:24, 15:05, 15:43, 16:09, 16:45 and 18:25. '
 f'There is no wire from Vodárna to Koterov; {BATTERY}.',
 sim('22', 30, 'To each end every 30 minutes: 32 minutes to Malvíny and 33 back, 34 to Škoda VIII. brána and 30 back. 5 trolleybuses; a line for each end would need 3 + 3.',
     go(KT, MV, 11, notvia=[S8, JA]), go(MV, KT, 18, notvia=[JA]), go(KT, S8, 26, via=[UP], notvia=[MV]), go(S8, KT, 9, notvia=[MV, JA])),
 sim('22 Jasmínová', 480, 'Malvíny 13:30, Jasmínová 14:05, 25 minutes out and 28 back, 1 trolleybus.', go(MV, JA, '13:30', W=DAY), go(JA, MV, '14:05', W=DAY), W=DAY))

begin('49'); HN, FN = 'Hlavní nádraží', 'Areál FN'
line([HN, 'Sady Pětatřicátníků', FN],
 'Trolleybus 49 Hlavní nádraží – Sady Pětatřicátníků – Areál FN and back by Nemocnice Lochotín, every 30 minutes from 13:15 to 18:15. '
 f'There is no wire from U Práce to Areál FN; {BATTERY}. At Areál FN the trolleybus goes straight on at :00 and :30; here it leaves 2 minutes later. Not here: trips from Cínová and to Karlov.',
 sim('49', 30, '15 minutes out and 19 back, 2 trolleybuses.', go(HN, FN, 15), go(FN, HN, 2)))

# ------------------------------------------------------------------------------------------------ buses
begin('20'); MR, BH = 'Mrakodrap', 'Bílá Hora'
line([MR, 'Sady Pětatřicátníků', BH],
 'Bus 20 Mrakodrap – Sady Pětatřicátníků – Bílá Hora every 15 minutes from 13:15 to 18:15, before and later every 30. The real buses leave Bílá Hora at :00, :15, :30 and :45; here 2 minutes later, so they have time to turn. The 18:35 from Bílá Hora ends at Goethova.',
 sim('20', 15, '15 minutes each way, 3 buses.', go(MR, BH, 0), go(BH, MR, 2)))

begin('21'); LI = 'Litice'
line([BR, 'Tyršův sad', LI],
 'Bus 21 Bory – Věznice Bory – Litice every 15 minutes from 14:10 to 16:10, before and later every 20 to 30. The real buses turn at Litice at once and leave at :05, :20, :35 and :50; here 2 minutes later.',
 sim('21', 15, '10 minutes each way, 2 buses.', go(BR, LI, 10), go(LI, BR, 7)))

begin('23', W=DAY)
line([BR, 'Radobyčická náves', 'Chválenická', SL],
 'Bus 23 Bory – Radobyčice – Podhájí – Čechurov – Slovany runs once a day each way, from Bory at 7:20 and back from Slovany at 14:00. It is here because of its stops: '
 'Chválenická has only morning buses (this one, two of 31 and one of 51), and Podhájí, Kruhová and Nad Úhlavou only this one and eight buses of 32 a day, most of them before 13:00 (in the afternoon the 14:53 from Škoda VIII. brána).',
 sim('23', 480, 'Bory 7:20, Slovany 14:00, 23 minutes to Slovany and 22 back, 1 bus.', go(BR, SL, '7:20', W=('5:00', '20:00')), go(SL, BR, '14:00')))

begin('24'); RD = 'Radčice'
line([BR, 'Folmavská rondel', 'Zadní Skvrňany', RD, BO],
 'Bus 24 Bory – Zadní Skvrňany – Košutka – Bolevec every 30 minutes until 16:00, then once an hour. From Bory nearly all buses go round by Křimice and Radčice (from 13:17 to 16:32 all but the 15:47), back every second one (13:06, 14:11, 15:26, 16:26 and 17:26). '
 'Here all go by Radčice, both ways, and 25 goes straight. The 13:20 to Bory starts at Zadní Skvrňany.',
 sim('24', 30, 'By Radčice, 40 minutes out and 39 back, 3 buses.', go(BR, BO, 17, via=[RD]), go(BO, BR, 29, via=[RD])))

begin('25')
line([BR, 'Obchodní rondel', 'Zadní Skvrňany', 'Nemocnice Lochotín', BO],
 'Bus 25 Bory – Borská pole – Zadní Skvrňany – Nemocnice Lochotín – Bolevec every 30 to 40 minutes until 16:15, then once an hour. From 12:47 to 14:37 from Bory and from 12:37 to 15:05 from Bolevec the buses go round by Křimice and Radčice, later straight (only the 18:07 goes by Radčice). '
 'Here all go straight, and 24 serves Radčice. The 14:12 to Bory starts at Obchodní rondel.',
 sim('25', 30, '37 minutes out and 36 back, 3 buses.', go(BR, BO, 7, notvia=[RD]), go(BO, BR, 17, notvia=[RD])))

begin('26'); LH, NV = 'Lhota', 'Nová Ves [PJ]'
line([BR, 'U Prodejny', 'Valcha', LH, NV],
 'Bus 26 Bory – Valcha – Lhota, two an hour from 14:20 to 16:04, and once an hour to Nová Ves. With 42 a bus leaves Bory towards Lhota every 10 minutes. After 16:04 Lhota has one 26 an hour. The 13:12 to Nová Ves starts at U Luny. '
 'By the timetable the buses seem to change between 26 and 42 at Bory; one line for both would need as many (5).',
 sim('26', 60, 'Bory :20 and :40, Lhota :04 and :44, 16 minutes each way, 2 buses.', go(BR, LH, [20, 40], notvia=[NV]), go(LH, BR, [4, 44], notvia=[NV])),
 sim('26 Nová Ves', 60, 'Bory :00, Nová Ves :23, 17 minutes out and 13 back, 1 bus.', go(BR, NV, 0), go(NV, BR, 23)))

begin('27'); KS = 'Sídliště Košutka'
line([MR, 'Nemocnice Privamed', KS],
 'Bus 27 Mrakodrap – Nemocnice Privamed – Sídliště Košutka every 30 minutes from 13:00 to 17:42. The 17:42 from Sídliště Košutka ends at Sady Pětatřicátníků.',
 sim('27', 30, '16 minutes each way, 2 buses.', go(MR, KS, 1), go(KS, MR, 12)))

begin('28'); PB, BU = 'Papírna Bukovec', 'Bukovec'
line([CH, 'Sady Pětatřicátníků', DO, BU, PB],
 'Bus 28 CAN Husova – Sady Pětatřicátníků – Doubravka – Bukovec every 15 minutes from 14:03 to 17:48, every second bus goes on to Papírna Bukovec. At CAN Husova the buses change ends, so it is one line. The 17:41 and the 18:11 from Papírna Bukovec and the 18:55 from Bukovec end at Sady Pětatřicátníků.',
 sim('28', 30, 'To each end every 30 minutes: 30 minutes each way to Papírna Bukovec, 26 to Bukovec. 5 buses; a line for each end would need 3 + 3.',
     go(CH, PB, 3), go(PB, CH, 11), go(CH, BU, 18, notvia=[PB]), go(BU, CH, 0, notvia=[PB])))

begin('29')
line([BP, 'Slovany', DO],
 'Bus 29 Borská pole – Slovany – Nádraží Slovany – Doubravka every 15 minutes, from Borská pole from 14:49 to 16:33 and from Doubravka from 15:03 to 16:49, before and later every 30. The buses at 13:14 and 13:44 from Doubravka and at 14:05, 14:15 and 14:30 from Borská pole go round by Obchodní; the 14:38 to Borská pole starts at U Pietasu.',
 sim('29', 15, '31 minutes each way, 6 buses.', go(BP, DO, 4), go(DO, BP, 4)))

begin('30'); NU = 'NC Úněšovská'
line([BP, BR, 'Slovany', 'Nádraží Bílá Hora', 'Okounová', KS],
 'Bus 30 Bory – Slovany – Nádraží Bílá Hora – Bolevec – Sídliště Košutka, eight an hour each way from 14:06 to 17:25, every second one round by NC Úněšovská. Some start or end at Borská pole, beyond Bory: from 13:29 to 15:16 all towards Košutka start there, later two an hour; '
 'from Sídliště Košutka all go there until 14:10, later two an hour. Here every second bus runs from and to Borská pole, four an hour: 24 each way from 13:00 to 19:00, really 23 from there and 18 to it. From 12:15 to 13:24 a few buses start or end at Západočeská univerzita, Husův park, U Pietasu or Severka, and the 13:39 from Bory goes only to Borská pole.',
 sim('30', 15, 'Bory :08 by NC Úněšovská, Sídliště Košutka :06 straight, 51 minutes out and 45 back, 7 buses.', go(BR, KS, 8, via=[NU], notvia=[BP]), go(KS, BR, 6, notvia=[NU, BP])),
 sim('30 Borská pole', 15, 'Borská pole :08 straight, Sídliště Košutka :10 by NC Úněšovská, 54 minutes out and 55 back, 8 buses.', go(BP, KS, 8, notvia=[NU]), go(KS, BP, 10, via=[NU])))

begin('31', W=('15:00', '17:00')); HR = 'Hradiště'
line([SL, HR],
 'Bus 31 Slovany – Zelenohorská – Hradiště once an hour until 18:37.',
 sim('31', 60, 'Slovany :30, Hradiště :38, 6 minutes each way, 1 bus.', go(SL, HR, 30), go(HR, SL, 38)))

begin('32')
line([S8, BR, 'Radobyčická náves', NC],
 'Bus 32 Bory – Tyršův most – Radobyčice – NC Černice every 20 minutes from 14:20 to 17:22; one or two an hour start at Škoda VIII. brána until 16:14 and go there until 15:42.',
 sim('32', 60, 'Bory :00 and :40, NC Černice :02 and :22, 18 minutes each way, 2 buses.', go(BR, NC, [0, 40], notvia=[S8, 'Podhájí']), go(NC, BR, [2, 22], notvia=[S8, 'Podhájí'])),
 sim('32 Škoda VIII. brána', 60, 'Škoda VIII. brána :13, NC Černice :42, 25 minutes out and 23 back, 1 bus.', go(S8, NC, 13, notvia=['Podhájí'], W=('13:00', '17:00')), go(NC, S8, 42, W=('13:00', '17:00')), W=('13:30', '16:30')))

begin('33', '33', '40')
line([HN, 'Nemocnice Lochotín', 'Úřad Lochotín', KS],
 'Buses 33 and 40 both run Hlavní nádraží – Náměstí Republiky – Lochotín – Sídliště Košutka, 33 by Nemocnice Lochotín and 40 straight. From about 14:40 to 16:40 each runs every 15 minutes, later every 20; until 14:30 there is only 33, every 10 minutes. '
 'The same buses work both lines. Here a bus goes out as one line and comes back as the other; the number changes at both ends, where everyone gets off. The 14:14 to Hlavní nádraží starts at Nemocnice Lochotín; from Sídliště Košutka 40 goes only to Goethova from 18:00 on, 33 from 18:30 on.',
 sim('33 + 40', 15, 'Out as 33, back as 40: Hlavní nádraží :11, Sídliště Košutka :10, 25 minutes out and 22 back, 4 buses.', go(HN, KS, 11), go('Plzeň, Sídliště Košutka', 'Plzeň, Hlavní nádraží', 10, L='40')),
 sim('40 + 33', 15, 'Out as 40, back as 33: Hlavní nádraží :04, Sídliště Košutka :02, 22 minutes out and 25 back, 4 buses. At these minutes 33 and 40 each on its own would need 5 + 4.', go('Plzeň, Hlavní nádraží', 'Plzeň, Sídliště Košutka', 4, L='40'), go(KS, HN, 2)))
on('40', '33')

begin('34'); OR, OK = 'Orlík', 'Okounová'
line([OR, 'Bolevec', OK],
 'Bus 34 Okounová – Bolevec – Orlík every 15 minutes from 14:03 to 15:40, before and later about once an hour. Two buses in the afternoon run from and to Mrakodrap (13:24 to Orlík, 18:10 back).',
 sim('34', 15, 'Orlík :10, Okounová :03, 6 minutes to Okounová and 5 back, 1 bus.', go(OR, OK, 10), go(OK, OR, 3)))

begin('35'); DV = 'Dolní Vlkýš'
line([DV, MA],
 'Bus 35 Dolní Vlkýš – Malesice every 30 minutes until 17:55, with 11 to and from the centre at Malesice. One more round at 15:10. In the morning and until 13:03 some buses run from and to Radčice.',
 sim('35', 30, '3 minutes each way, 1 bus.', go(DV, MA, 25), go(MA, DV, 4)))

begin('36'); SI = 'Sídliště Litice'
line([BR, 'Náves Litice', SI],
 'Bus 36 Bory – Litice – Sídliště Litice, a daytime line: every 30 to 40 minutes, the last bus from Bory at 14:47 and back at 14:58. The real buses go straight on at Sídliště Litice (14:28 and 14:58); here they leave 2 minutes later.',
 sim('36', 30, '11 minutes out and 10 back, 1 bus.', go(BR, SI, 17), go(SI, BR, 0)))

begin('38'); CV = 'Červený Hrádek'
line([DO, CV],
 'Bus 38 Doubravka – Červený Hrádek, from Doubravka at 13:50, 14:05, 14:20, 14:35, 15:00 and 15:30, back at 13:58, 14:13, 14:28, 14:43, 15:08 and 15:38, later once an hour. Here every 20 minutes.',
 sim('38', 20, '6 minutes each way, 1 bus.', go(DO, CV, 0), go(CV, DO, 8)))

begin('39')
line([BR, 'Kalendářní', 'Tyršův sad'],
 'Bus 39 goes round from Bory by Tyršův most, Výsluní and Věznice Bory back to Bory every 30 minutes until 15:56, then at 16:56, 17:56 and 18:56.',
 sim('39', 30, 'One round, 18 minutes, 1 bus.', go(BR, BR, 26)))

begin('41'); VI = 'Vinice'
line([VI, 'Sady Pětatřicátníků', CH, KR],
 'Bus 41 Vinice – Amfiteátr – Sady Pětatřicátníků – CAN Husova every 5 minutes from 15:12 to 16:12, then every 6 until 17:54; two to four an hour go on to Křimice. Here three of four go to CAN Husova and one to Křimice. The 18:06, 18:18, 18:24 and 19:50 from Vinice end at Sady Pětatřicátníků.',
 sim('41', 20, 'Vinice :07, :12 and :17, CAN Husova :05, :10 and :15, 15 minutes each way, 6 buses.', go(VI, CH, [7, 12, 17], notvia=[KR]), go(CH, VI, [5, 10, 15], notvia=[KR])),
 sim('41 Křimice', 20, 'Vinice :02, Křimice :10, 25 minutes each way, 3 buses.', go(VI, KR, 2), go(KR, VI, 10)))

begin('42')
line([BR, 'Špačková', LH],
 'Bus 42 Bory – Valcha, Špačková – Lhota, only in the afternoon and early morning: every 20 minutes from 14:10 to 15:50, then at 16:15, 16:45 and 17:20, back every 20 to 35 from 14:09 to 17:44. 26 runs in its gaps. The first two (13:42 and 14:07) start at U Luny. Here the buses leave Lhota 2 minutes earlier than really, so two buses are enough.',
 sim('42', 20, '16 minutes each way, 2 buses.', go(BR, LH, 10), go(LH, BR, 12)))

begin('43', W=('12:00', '15:00')); ZT, ZS = 'Zátiší', 'Zadní Skvrňany'
line([ZT, NH, 'Macháčkova', ZS],
 'Bus 43 Zátiší – Nová Hospoda – Macháčkova – Zadní Skvrňany once an hour. The real buses run from 7:25 to 14:51; here it runs all day. Prostřední has no other bus.',
 sim('43', 60, 'Zátiší :15, Zadní Skvrňany :40, 11 minutes each way, 1 bus.', go(ZT, ZS, 15), go(ZS, ZT, 40)))

begin('51'); VC = 'Starý Plzenec, Vilová čtvrť'
line([SL, KT, 'Starý Plzenec, U Mlýna', 'Starý Plzenec, Sedlec, Školní', VC],
 'Bus 51 Slovany – Koterov – Starý Plzenec, Vilová čtvrť once an hour. Three of the six afternoon buses go round by Sedlec (13:45, 14:45 and 16:45); here all do. The bus back leaves at :14 after them, really at :06 after the others. The 12:00 from Koterov starts there, the 19:45 from Slovany ends there.',
 sim('51', 60, 'Slovany :45, Vilová čtvrť :14, 27 minutes out and 19 back, 1 bus.', go(SL, VC, 45, W=('13:00', '19:00'), via=['Starý Plzenec, Sedlec, Školní']), go(VC, SL, 14)))

begin('56', W=DAY); MT = 'Město Touškov, centrum'
line([VI, CH, 'Chebská', 'Vochov', MT],
 'Bus 56 Vinice – CAN Husova – Vochov – Kozolupy – Město Touškov has six rounds a day, four of them after noon. All four are here; the first one runs a little earlier than really (12:50, back 13:35), so that one bus can do them all.',
 sim('56', 480, 'Vinice 12:48, 14:03, 17:18 and 19:20, Město Touškov 13:25, 14:43, 17:59 and 20:06, 35 minutes out and 36 back, 1 bus.',
     go(VI, MT, ['12:48', '14:03', '17:18', '19:20']), go(MT, VI, ['13:25', '14:43', '17:59', '20:06'], W=('12:00', '20:10'))))

begin('58', W=('12:00', '14:30')); NB = 'Nádraží Bílá Hora'
line([OK, 'Třemošná, sídliště', 'Zruč-Senec, U pomníku', NB],
 'Bus 58 Okounová – Třemošná – Zruč-Senec – Nádraží Bílá Hora runs only in the morning and until 14:24, every 60 to 90 minutes. The 14:05 is the last one; the way back at 14:33 has no real bus. The 13:05 and the 13:33 go by Třemošná, ves and, as the 14:05, not to the stop Zruč-Senec; here all go as the 12:05 and the 12:33. Třemošná, ves is on NC Karlovarská.',
 sim('58', 480, 'Okounová 12:05, 13:05 and 14:05, Nádraží Bílá Hora 12:33, 13:33 and 14:33, 23 minutes each way, 1 bus.', go(OK, NB, ['12:05', '13:05', '14:05']), go(NB, OK, ['12:33', '13:33', '14:33'])))

begin('440070', W=('12:00', '18:00')); NK, TV = 'NC Karlovarská', 'Třemošná, ves'
line([NK, 'Hodonínská', KO, OK, TV],
 'The shopping bus NC Karlovarská runs from 17 December 2026, from 7:39 to 20:23, every day but 25 and 26 December, 1 January and Easter Monday (29 March 2027); on 24 and 31 December it stops earlier. At even hours it goes by Hodonínská, Skautská, Sídliště Košutka and Okounová to Třemošná, ves and back; at odd hours only to Okounová. Last rounds: 19:00, with the way back at 19:39, and 20:00 to Okounová.',
 sim('NC Karlovarská', 120, 'NC Karlovarská :00, the long round 53 minutes, the short one 23 out and 14 back, 1 bus.', go(NK, NK, '14:00', via=[TV]), go(NK, OK, '15:00', notvia=[TV]), go(OK, NK, '15:25', notvia=[TV])))

c['lines'] = LINES
CL = lib.load('line_class.json')
c['line_modes'] = {L: {'E': 'tram', 'T': 'trolleybus'}[x['traction']] for L, x in CL.items() if x.get('traction') in ('E', 'T')}
c['line_modes_why'] = 'Route type in PMDP’s own feed: 1, 2 and 4 are trams, 10–19, 22, 49 and N7 trolleybuses; every other line runs buses.'
c['unmodelled'] = {
 '19': 'Karlov – Bory – Nová Hospoda, one trip a day each way (7:23 from Nová Hospoda, 13:34 from Karlov). Every stop is on another line.',
 '37': 'Two trips a day (7:16 Radčice – Macháčkova, 14:05 Macháčkova – Křimice). Every stop is on another line.',
 '48': 'Three trips on school days between Lhota, Litice and Bory (7:32 from Lhota, 13:07 and 14:00 from U Luny). Every stop is on another line.',
 'N1': 'Night line Bolevec – Mrakodrap – Bory, from 0:16 to 4:14. Every stop is on another line.',
 'N2': 'Night line Zadní Skvrňany – Mrakodrap – Černice, from 0:17 to 4:17. Sladová and U Světovaru are stops of the night buses only.',
 'N3': 'Night line Doubravka – Mrakodrap – Košutka, from 0:25 to 4:14. Every stop is on another line.',
 'N7': 'Night trolleybus Mrakodrap – Nová Hospoda, from 0:19 to 4:31. Every stop is on another line.'}
c['coverage_exceptions'] = {}
c['owner_checks'] = [
 ['22, 30 and 33', 'In their busiest two hours these run less often than really; over the whole afternoon 22 and 30 fit. 22 from Koterov, 14:10 to 16:10: 8 trolleybuses, really 10. 30 from Borská pole, 14:10 to 16:10: 8 buses, really 12. '
  '33 from Nemocnice Lochotín to the centre, 13:00 to 15:00: 8 buses, really 13; from 13:00 to 19:00 24, really 28.',
  '22 as two lines, each end every 24 minutes: 6 trolleybuses instead of 5. All buses of 30 from and to Borská pole: 16 instead of 15, and after 15:30 four times as many there as really. 33 every 10 minutes on its own and 40 every 15: 6 + 4 buses instead of 8.'],
 ['12, 16 and 41', 'Every 5 minutes, 35 vehicles (13 + 13 + 9). In their busiest two hours 24 leave each way, really 21 to 23.', 'Every 6 minutes: 20 each way, 29 vehicles (11 + 11 + 7).']]
c['network_state'] = [
 ['in', 'Timetables valid on Tuesday 12 Jan 2027', 'Every line as PMDP runs it that day, with the changes of 4 January 2027 (line 48, tram 4).'],
 ['in', 'Letkov, Plzeňská street', 'Closed until about 30 June 2027. 12 to Letkov, V Podlesí is typed as it runs.'],
 ['in', 'Slovanská alej', 'Works from 4 January 2027 for about half a year. At Slovany towards Světovar 22, 29, 30 and 51 stop at another post; no line changes its road.'],
 ['in', 'Město Touškov, centrum', 'The end of 56 has had this name since 4 January 2027; before it was Město Touškov.'],
 ['out', '111', '111 (CAN – NC Studentská) ended on 31 December 2026.'],
 ['out', '50, N4, N5, N6, N11 and N12', 'Weekends and holidays only.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

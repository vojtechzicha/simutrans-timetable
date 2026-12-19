"""The line designs of the Znojemsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand with the bus schedule method v4 (18 Dec 2026, timetable of Tue 15 Dec 2026), the same way as Svitavsko, Orlickoústecko
and Pardubicko, with the joined-lines rule of 18 Dec 2026; the reasoning is in method-check-2026-12-18.md. Stop names are found by
substring among the line's own stops, so a renamed stop stops the run. A trip is named by its number (sp); trip numbers are unique
within every line here (checked). Edit and rerun scripts/run.py.

Through buses (passengers stay on, only the number changes) come from the IDS JMK GTFS of 28 Sep 2026 (block_id): a pair counts where on
15 Dec a trip of the first line still ends at the joining stop within 3 minutes of its September arrival and a trip of the second line
still leaves there within 3 minutes of its September departure, the second leaving 12:00-20:00. The export's Navaznosti.txt rows have no
target line (they are connections), so they are not evidence. Every other change of number is switching."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
CUR = None
def S(key, L=None):
    pool = sorted({s for t in T[L or CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def trip(sp, L=None):
    ts = [t for t in T[L or CUR] if t['sp'] == sp]
    assert len(ts) == 1, f'{L or CUR} trip {sp}: {len(ts)} found'
    return ts[0]
def path(sp, L=None): return trip(sp, L)['S']
def leg(fr, to, at=None, sp=None, **k):
    d = dict(fr=S(fr), to=S(to))
    if sp:                                               # the stops and the running time of one real trip, fr to to
        t = trip(sp); i = t['S'].index(d['fr']); j = len(t['S']) - 1 - t['S'][::-1].index(d['to'])
        k.setdefault('stops', t['S'][i:j + 1]); k.setdefault('rt', t['times'][j] - t['times'][i])
    if at is not None: d['at'] = at if isinstance(at, list) else [at]
    for x in ('via', 'notvia', 'stops_via'):
        if x in k: k[x] = [S(v) for v in k[x]]
    for x in ('core_to', 'knot'):
        if x in k: k[x] = S(k[x])
    if at is None and 'knot_at' not in k: k['untimed'] = True
    d.update(k); return d
def leg8(L, *a, **k):
    """a leg run as another line: the bus changes number at the terminus (its trips are read from that line)"""
    global CUR
    me, CUR = CUR, L
    try: return leg(*a, lines=[L], **k)
    finally: CUR = me
def empty(fr, to, rt):
    """the bus goes back without passengers (no stops on the way); fr and to are exact stop names of any line"""
    assert fr in ALL and to in ALL, (fr, to)
    return dict(fr=fr, to=to, stops=[fr, to], rt=rt, note='empty, no stops on the way', untimed=True)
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

ZN, BR = 'Znojmo, nádraží', 'Brno, ÚAN Zvonařka'
MK, MKZ = 'Moravský Krumlov, autobusové nádraží', 'Moravský Krumlov, železniční stanice'
MI, MIR = 'Miroslav, autobusová stanice', 'Miroslav, rozcestí 4.0'
VR, TA = 'Vranov nad Dyjí, Zámecký hotel', 'Tavíkovice, hostinec'

# ------------------------------------------------------------------------------------------------ Znojmo radials
CUR = '813'; HO = 'Hostim, náměstí'
line(CUR, [ZN, 'Jevišovice, náměstí', HO],
 'Every two hours: Hostim 14:00, 16:00, 18:00, Znojmo 14:52, 16:52, 18:52, all exact. Two buses, as in the timetable (each waits at Znojmo). '
 'Slots with no real bus (approximate): Znojmo 12:52. '
 'The short trips Hostim – Jevišovice and back (12:00, 13:32) run on the line\'s road.',
 sim('813', 120, 'Znojmo – Jevišovice – Boskovštejn – Hostim, 59 minutes each way.', leg(HO, ZN, '16:00'), leg(ZN, HO, '16:52')))

CUR = '817'; CI = 'Horní Břečkov, Čížov'
line(CUR, [ZN, 'Mašovice, hostinec', CI],
 'Every two hours with one bus: Znojmo 15:00, 17:00, 19:00, Čížov 14:12, 16:12, 18:12, all exact; the 13:00 slot has no real bus (the 13:30 is 30 minutes later). Off the pattern: Znojmo 13:30 and 14:30 '
 'and Čížov 15:12, a second bus in the early afternoon on the same road.',
 sim('817', 120, 'Znojmo – Hradiště – Mašovice – Bezkov – Horní Břečkov, Čížov, 37 to 38 minutes.', leg(ZN, CI, '17:00'), leg(CI, ZN, '16:12'), window=['14:30', '16:30']))

CUR = '818'; SA = 'Šatov, obecní úřad'
line(CUR, [ZN, 'Havraníky', SA],
 'Hourly with one bus: Znojmo :00 (13:00 to 17:00), Šatov :21 (12:21 to 17:21); the 18:00 and 18:21 slots have no real bus (approximate). Some trips back go round Konice (24 or 32 minutes); '
 'the 19:00 to Šatov, železniční stanice through Popice is off the pattern (Popice has town line 809).',
 sim('818', 60, 'Znojmo – Konice – Havraníky – Hnanice – Šatov, 21 minutes out, back by the road of the 14:21 (32 minutes); the bus turns at Šatov in the same minute, as in the timetable.',
     leg(ZN, SA, 0), leg(SA, ZN, 21, sp=14, lay=0)))

CUR = '819'; CHV, FP = 'Chvalovice', 'Chvalovice, Hatě, FREEPORT'
line(CUR, [ZN, 'Vrbovec, stará zastávka', CHV, FP],
 'One bus all afternoon, in turn to Chvalovice village and to the FREEPORT shopping centre: Znojmo 13:18 and 14:18 to the village (back 13:44, '
 '14:39), 15:00 to FREEPORT (back 15:32), 16:00 to the village (back 16:34), 17:00 to FREEPORT (back 17:32). The ten trips are typed as they '
 'run, every eight hours. Off the pattern: 12:20 to FREEPORT and back 12:54, 19:00 and back 19:32.',
 sim('819', 480, 'Ten legs, one bus: to Chvalovice and back (17 and 11 to 18 minutes), to FREEPORT and back (30 and 23 minutes).',
     leg(ZN, CHV, '13:18', notvia=[FP], sp=11), leg(CHV, ZN, '13:44', notvia=[FP], sp=14), leg(ZN, CHV, '14:18', notvia=[FP], sp=13),
     leg(CHV, ZN, '14:39', notvia=[FP], sp=16), leg(ZN, FP, '15:00', via=[FP], sp=15), leg(FP, ZN, '15:32', via=[FP], sp=18),
     leg(ZN, CHV, '16:00', notvia=[FP], sp=17), leg(CHV, ZN, '16:34', notvia=[FP], sp=20), leg(ZN, FP, '17:00', via=[FP], sp=19),
     leg(FP, ZN, '17:32', via=[FP], sp=22), window=['13:00', '18:00']))

CUR = '822'; HZ, HL = 'Hrušovany nad Jevišovkou, železniční stanice', 'Hrušovany nad Jevišovkou, Lidická VÚPP'
line(CUR, [ZN, 'Božice, škola', 'Břežany, u hostince', HL, HZ],
 'Hourly Znojmo :07 – Hrušovany, železniční stanice :20, back at :30 (13:30 to 16:30, Znojmo :46), exact. Three buses. '
 'Slots with no real bus (approximate): Znojmo 18:07 (it runs only to Božice), Hrušovany 12:30, 17:30 (to Božice), 18:30 (a town shuttle). Off the pattern: '
 'short trips Hrušovany – Božice (17:30, 19:40), Znojmo – Božice (18:07), Božice – Znojmo (12:46), Hrušovany – Mackovice and back (12:40), '
 'the shuttles inside Hrušovany between the station and Lidická; their stops are on the line. The shift trips to DAPO are their own line.',
 sim('822', 60, 'Znojmo – Práče – Lechovice – Božice – Břežany – Hrušovany, Lidická – Hrušovany, železniční stanice, 73 to 76 minutes.',
     leg(ZN, HZ, 7), leg(HZ, ZN, 30)),
 sim('822 DAPO', 480, 'The shift bus Hrušovany, Lidická 14:25 – DAPO 14:30, back 14:31 (and 5:34 / 5:55 in the morning): DAPO has no other bus. One bus.',
     leg(HL, 'Hrušovany nad Jevišovkou, DAPO', '14:25', sp=162), leg('Hrušovany nad Jevišovkou, DAPO', HL, '14:31', sp=161), window=['14:00', '15:00']))

CUR = '825'; HM, PL = 'Hluboké Mašůvky, hostinec', 'Plenkovice, u rybníka'
line(CUR, [ZN, 'Znojmo, Kasárna', 'Kravsko, u kovárny', PL, HM],
 'Two roads. Through Kasárna and Mramotice, u čekárny to Hluboké Mašůvky: Znojmo 12:01, 13:21, 14:21, back 12:39, 13:59, 14:59. Through Přímětice, '
 'Plenkovická and Mramotice, u hřbitova, turning at Plenkovice: Znojmo 15:21, 16:21, 17:21, back 16:03, 18:03; the 16:21 does not come back '
 '(the bus stays at Plenkovice). Each road is its own Simutrans line at its real minutes, every eight hours. Off the pattern: 16:21 and 19:21.',
 sim('825', 480, 'Znojmo – Kasárna – Mramotice – Kravsko – Plenkovice – Hluboké Mašůvky, 33 minutes out, 36 back. Two buses.',
     leg(ZN, HM, ['12:01', '13:21', '14:21'], sp=13), leg(HM, ZN, ['12:39', '13:59', '14:59'], sp=18), window=['12:00', '15:30']),
 sim('825 Plenkovice', 480, 'Znojmo – Přímětice, Plenkovická – Mramotice, u hřbitova – Kravsko – Plenkovice, 29 minutes out, 32 back. One bus.',
     leg(ZN, PL, ['15:21', '17:21'], notvia=[HM], sp=101), leg(PL, ZN, ['16:03', '18:03'], notvia=[HM], sp=102), window=['15:00', '18:30']))

CUR = '815'; MB = 'Moravské Budějovice, autobusové nádraží'
line(CUR, [ZN, 'Vranovská Ves, u lesa', 'Blanné', MB],
 'IDS JMK line 815 is run under two licences (728815 PSOTA, 795815 TRADO-BUS); no trip is in both. Hourly Moravské Budějovice :04 – Znojmo :52 and '
 'Znojmo :10 – Moravské Budějovice :58. Slots with no real bus (approximate): Moravské Budějovice 13:04, 17:04, Znojmo 18:10 (it ends at Blanné). Two buses. Off the '
 'pattern: the short trips to Blanné (12:15, 13:45, 18:10; back 12:56, 17:16, through Kravsko). The round Znojmo 14:40 – Kravsko – Pavlice, back 15:51, '
 'is its own line: Kravsko, škola has no other bus.',
 sim('815', 60, 'Znojmo – Žerůtky – Olbramkostel – Vranovská Ves – Pavlice – Blanné – Moravské Budějovice, 48 minutes each way.',
     leg(MB, ZN, 4), leg(ZN, MB, 10), window=['14:00', '16:00']),
 sim('815 Pavlice', 480, 'Znojmo 14:40 – Mramotice – Kravsko – Žerůtky – Vranovská Ves – Pavlice (36 minutes), back 15:51 straight through Mramotice, '
     'rozcestí (31 minutes). One bus.', leg(ZN, 'Pavlice, na kopci', '14:40', sp=73), leg('Pavlice, na kopci', ZN, '15:51', sp=74), window=['14:30', '16:30']))

CUR = '183102'; PR = 'Praha, ÚAN Florenc'
line(CUR, [ZN, 'Moravské Budějovice, autobusové nádraží', 'Jihlava, autobusové nádraží', PR],
 'Coach Znojmo – Moravské Budějovice – Jihlava – Praha, three each way: Znojmo 6:30, 13:00, 16:30, Praha 8:00, 12:00, 18:00. '
 'One coach runs Praha 12:00 – Znojmo 15:10 and Znojmo 16:30 – Praha 19:45.',
 sim('183102', 480, 'Praha 12:00 – Znojmo 15:10, back at 16:30 (195 minutes). One coach; the eight-hour repeats are 20:00 / 0:30 and 4:00 / 8:30.',
     leg(PR, ZN, '12:00'), leg(ZN, PR, '16:30'), window=['11:00', '17:00']))

CUR = '814'; BI, PU = 'Biskupice-Pulkov, Biskupice', 'Biskupice-Pulkov, Pulkov'
line(CUR, [ZN, 'Hluboké Mašůvky, hostinec', 'Jevišovice, náměstí', 'Slatina, obecní úřad', BI, PU],
 'Znojmo hourly at :01 to Biskupice, Pulkov or Slatina. Every two hours one bus runs Znojmo :01 odd – Biskupice and back :58 (13:58 is the '
 'Pulkov bus passing), all exact. The bus of the even hours runs Znojmo 14:01 – Pulkov and back 15:25: its own line, as Pulkov, Biskupice has no '
 'other bus. The 16:01 and 19:01 end at Slatina and do not come back (buses going home); the 12:04 from Slatina is off the pattern.',
 sim('814', 120, 'Znojmo – Hluboké Mašůvky – Jevišovice – Slatina – Biskupice, 52 minutes out, 53 back.', leg(ZN, BI, '15:01', sp=3), leg(BI, ZN, '15:58', sp=6)),
 sim('814 Pulkov', 480, 'Znojmo 14:01 – Biskupice – Pulkov (55 minutes), back 15:25 (56 minutes). One bus; the eight-hour repeats are at night.',
     leg(ZN, PU, '14:01', sp=83), leg(PU, ZN, '15:25', sp=84), window=['13:30', '16:30']))

CUR = '108'; PO = 'Pohořelice, náměstí'
line(CUR, [BR, PO, MIR, 'Lechovice, zámek', ZN],
 'Brno – Pohořelice – Miroslav, rozcestí – Znojmo, every 30 minutes in the afternoon: Brno :25 and :55 (12:25 to 17:55), Znojmo :12 and :42 '
 '(13:12 to 16:12), 75 minutes. After 16:12 Znojmo is hourly at :12, so its :42 slots (16:42 to 18:42, and 12:42 before the 30-minute pattern starts) have no real bus: approximate there. '
 'From Brno the 18:55 and 19:55 slots have no real bus to Znojmo: approximate (the real 18:55 runs only to Miroslav, rozcestí; the real trip is typed on 108 + 158 Miroslav). The express '
 'buses Brno – Znojmo without stops (Brno 12:55, 13:55, 14:25, 14:55, 15:25, 15:55, 16:25, 16:55; Znojmo 15:42) serve no stop of their own: listed, not modelled. All four short buses '
 'Brno – Miroslav, rozcestí (13:40, 14:40, 16:40, 18:55) run on into Miroslav as 158 (through buses), and two come back that way (Miroslav 14:48, '
 '17:47): two more Simutrans lines.',
 sim('108', 30, 'Brno, ÚAN Zvonařka – Pohořelice – Miroslav, rozcestí – Lechovice – Znojmo, every stop, 75 minutes out, 73 back.',
     leg(BR, ZN, 25, via=[PO]), leg(ZN, BR, 12, via=[PO]), window=['14:00', '16:00']),
 sim('108 + 158 Miroslav', 480, 'Through buses: Brno 13:40 – Miroslav, rozcestí, on as 158 to the Miroslav bus station 14:33, back 14:48 round Kašenec, '
     'točna (158) and on as 108 to Brno 15:45; Brno 16:40 the same way to the bus station 17:33, back 17:47 straight, Brno 18:40; Brno 18:55 to Miroslav, '
     'rozcestí and on as 158 to Hostěradice 19:56, where the bus sleeps. Back to Brno without passengers, 61 minutes as 158 and 108 run that road '
     '(Hostěradice – Miroslav, rozcestí 16, Miroslav, rozcestí – Brno 45). The number changes at Miroslav, rozcestí without a stop. One bus.',
     leg(BR, MIR, '13:40', notvia=[ZN], sp=131), leg8('158', MIR, MI, sp=82, starts=True, note='the bus runs on as 158'),
     leg8('158', MI, MIR, '14:48', sp=83, starts=True), leg(MIR, BR, sp=134, notvia=[ZN], starts=True, note='the bus runs on as 108'),
     leg(BR, MIR, '16:40', notvia=[ZN], sp=109), leg8('158', MIR, MI, sp=78, starts=True, note='the bus runs on as 158'),
     leg8('158', MI, MIR, '17:47', sp=81, starts=True), leg(MIR, BR, sp=112, notvia=[ZN], starts=True, note='the bus runs on as 108'),
     leg(BR, MIR, '18:55', notvia=[ZN], sp=111), leg8('158', MIR, 'Hostěradice, náměstí', sp=80, starts=True, note='the bus runs on as 158'),
     empty('Hostěradice, náměstí', BR, 61), window=['13:30', '20:00']),
 sim('108 + 158 Miroslav 14:40', 480, 'Through bus: Brno 14:40 – Miroslav, rozcestí, on as 158 to the Miroslav bus station 15:33, where it stays (no real '
     'trip takes it back). Back to Brno without passengers, 53 minutes as 158 and 108 run that road. One bus.',
     leg(BR, MIR, '14:40', notvia=[ZN], sp=107), leg8('158', MIR, MI, sp=76, starts=True, note='the bus runs on as 158'), empty(MI, BR, 53),
     window=['14:00', '16:00']))

CUR = '158'; HD, BZ = 'Horní Dunajovice, obecní úřad', 'Břežany, u hostince'
line(CUR, [HD, 'Hostěradice, náměstí', MI, 'Jiřice u Miroslavi', BZ, TA],
 'Horní Dunajovice – Hostěradice – Miroslav – Jiřice – Dolenice – Břežany, read at the Miroslav bus station: towards Břežany hourly at :32, '
 'towards Horní Dunajovice hourly at :18, typed as they run every eight hours: Miroslav 11:32, 13:32, 14:32, 15:32, 16:32, 17:32 towards '
 'Břežany and 12:18, 14:18, 15:18, 16:18, 17:18, 18:18 towards Horní Dunajovice (the 13:18 is the through bus to 443 below). Some buses start or end further on, at Tavíkovice '
 'or Hrušovany, Lidická; those stops have 443, 812 and 822. The Miroslav 13:18 to Tavíkovice runs on there as 443 at 14:14 to Moravský Krumlov '
 '(the same trip numbers as the IDS JMK block, and the bus still meets: through): its own line, which then stays a 443 bus for the 15:42 back to '
 'Tavíkovice. The short trips Miroslav – Dolenice and back and the '
 'through buses with 108 (card of 108) are not on this line.',
 sim('158', 480, 'Horní Dunajovice – Miroslav (26 minutes) – Jiřice – Břežany (43 minutes); back 36 and 24 minutes. Timed at both ends, worked '
     'back from the Miroslav minutes.',
     leg(HD, BZ, knot=MI, knot_at=['11:32', '13:32', '14:32', '15:32', '16:32', '17:32'], sp=59),
     leg(BZ, HD, knot=MI, knot_at=['12:18', '14:18', '15:18', '16:18', '17:18', '18:18'], sp=124), window=['11:30', '18:30']),
 sim('158 + 443', 480, 'Through bus: Miroslav 13:18 – Horní Dunajovice – Višňové – Tavíkovice 14:10 (158), on as 443 at 14:14 to Moravský Krumlov, '
     'železniční stanice 15:10, back as 443 at 15:42 to Tavíkovice 16:29. No real trip takes it back to Miroslav, so it goes there without passengers, '
     '52 minutes as 158 runs that road. One bus.',
     leg(MI, TA, '13:18', sp=112), leg8('443', TA, MKZ, '14:14', sp=64), leg8('443', MKZ, TA, '15:42', sp=93), empty(TA, MI, 52), window=['13:00', '17:00']))

CUR = '820'; HE = 'Hevlín, škola'; DY = 'Dyjákovice, škola'
line(CUR, [ZN, 'Jaroslavice', 'Hrádek, kulturní dům', DY, HE],
 'Znojmo :00 – Hevlín :50 (14:00 to 17:00; no 18:00) and Hevlín :59 – Znojmo :48 (11:59, 14:59, 15:59, 16:59; no 12:59 or 13:59, the 17:59 ends at '
 'Jaroslavice), typed as they run every eight hours; two buses. 19:00 stays at Hevlín. The 11:59 and 14:59 go through Hrádek, škola; each row '
 'takes the road of its own trip, so the 14:59 row calls there (Hrádek, škola is also on 821 + 820 Hevlín, the 821 13:38 from Velký Karlov). Three trips by two 821 buses run on as 820 at Dyjákovice and back (through buses): on the card of '
 '821. Off the pattern: Znojmo – Jaroslavice 14:30, Znojmo – Hrádek, škola and back (12:15, 13:26), Znojmo – Strachotice, Micmanice 14:15, '
 'Hevlín – Jaroslavice 17:59, and Hevlín 11:59 (typed, it would come back at 19:59 with no real bus). The 13:30 to Jaroslavice and its 14:12 back go through Vrbovec, Načeratice, křižovatka and Oleksovičky, u mostu, '
 'which have no other bus: their own line.',
 sim('820', 480, 'Znojmo – Načeratice – Strachotice – Jaroslavice – Hrádek – Dyjákovice – Hevlín, 50 minutes out, 49 back, as the bus runs: '
     'Znojmo 14:00, Hevlín 14:59, Znojmo 16:00, Hevlín 16:59. One bus.',
     leg(ZN, HE, '14:00', sp=45, only=['14:00']), leg(HE, ZN, '14:59', sp=46, only=['14:59']),
     leg(ZN, HE, '16:00', sp=11, only=['16:00']), leg(HE, ZN, '16:59', sp=16, only=['16:59']), window=['13:30', '17:30']),
 sim('820 B', 480, 'The same road, the second bus: Znojmo 15:00, Hevlín 15:59, Znojmo 17:00, then back to Znojmo without passengers (the real bus '
     'goes on 17:59 to Jaroslavice, off the pattern). One bus.',
     leg(ZN, HE, '15:00', sp=9, only=['15:00']), leg(HE, ZN, '15:59', sp=14, only=['15:59']),
     leg(ZN, HE, '17:00', sp=13, only=['17:00']), empty(HE, ZN, 49), window=['14:30', '18:00']),
 sim('820 Jaroslavice', 480, 'Znojmo 13:30 – Vrbovec, Jednota – Načeratice – Strachotice – Oleksovičky, u mostu – Jaroslavice (41 minutes), back 14:12 (36 minutes), '
     'one bus that turns in one minute.', leg(ZN, 'Jaroslavice', '13:30', sp=5), leg('Jaroslavice', ZN, '14:12', sp=8), window=['13:00', '15:00']))

CUR = '821'; VK = 'Velký Karlov'
line(CUR, [ZN, 'Tasovice, u prodejen', 'Hrádek, kulturní dům', DY, VK],
 'Znojmo – Tasovice – Hodonice – Hrádek – Dyjákovice – Velký Karlov. Znojmo 11:10, 12:30, 15:10, 16:10, 17:10, 19:10 to Velký Karlov; back 12:30, 13:38, '
 '16:00, 17:38. The trips are grouped by the buses that run them (28 Sep IDS JMK vehicle chains, unchanged on 15 Dec). One bus: Znojmo 11:10, Velký '
 'Karlov 12:30, Znojmo 13:45 to Valtrovice, Formosa (no other bus) and back 14:22, Znojmo 16:10, Velký Karlov 17:38. A second: Znojmo 12:30, Velký Karlov '
 '13:38, Znojmo 14:44 on as 820 to Hevlín (through). A third: Znojmo 13:04 on as 820 to Hevlín and back on as 821 to Velký Karlov, 16:00 to Znojmo '
 '(through). A fourth: Znojmo 14:07 to Božice (Božice, železniční stanice has no other bus), back 15:10. The 15:10, 17:10 and 19:10 stay at Velký '
 'Karlov (buses going home).',
 sim('821', 480, 'One bus as it runs: Znojmo 11:10 – Velký Karlov (39 minutes), 12:30 back (40), Znojmo 13:45 – Valtrovice, Formosa (31), 14:22 back '
     '(31), Znojmo 16:10 – Velký Karlov, 17:38 back (42).',
     leg(ZN, VK, '11:10', notvia=['Božice, škola'], sp=11), leg(VK, ZN, '12:30', sp=18), leg(ZN, 'Valtrovice, Formosa', '13:45', sp=83),
     leg('Valtrovice, Formosa', ZN, '14:22', sp=86), leg(ZN, VK, '16:10', notvia=['Božice, škola'], sp=27), leg(VK, ZN, '17:38', sp=32), window=['11:00', '18:30']),
 sim('821 Božice', 480, 'Znojmo 14:07 – Velký Karlov – Božice, železniční stanice – Božice, škola (50 minutes), back 15:10 (50 minutes). One bus.',
     leg(ZN, 'Božice, škola', '14:07', sp=21), leg('Božice, škola', ZN, '15:10', sp=28), window=['14:00', '16:30']),
 sim('821 + 820 Velký Karlov', 480, 'Through buses: Znojmo 13:04 (821) – Dyjákovice, on as 820 to Hevlín 13:50; Hevlín 13:54 (820) – Dyjákovice, on as '
     '821 to Velký Karlov 14:05; Velký Karlov 16:00 – Znojmo (821). The number changes at Dyjákovice without a stop. One bus.',
     leg(ZN, DY, '13:04', sp=15), leg8('820', DY, HE, sp=81, starts=True, note='the bus runs on as 820'),
     leg8('820', HE, DY, '13:54', sp=82), leg(DY, VK, sp=19, starts=True, note='the bus runs on as 821'), leg(VK, ZN, '16:00', sp=30), window=['13:00', '17:00']),
 sim('821 + 820 Hevlín', 480, 'One bus as it runs: Znojmo 12:30 – Velký Karlov (821), 13:38 back, Znojmo 14:44 – Dyjákovice, on as 820 to Hevlín 15:30 '
     '(through). 820\'s own 15:59 takes the 820 bus back, so this one goes back without passengers, 49 minutes as 820 runs that road.',
     leg(ZN, VK, '12:30', notvia=['Božice, škola'], sp=63), leg(VK, ZN, '13:38', sp=64), leg(ZN, DY, '14:44', sp=65), leg8('820', DY, HE, sp=121, starts=True, note='the bus runs on as 820'), empty(HE, ZN, 49), window=['12:00', '16:00']))

CUR = '811'; TS, VI = 'Trstěnice', 'Višňové, náměstí'
line(CUR, [ZN, 'Tvořihráz, obecní úřad', 'Horní Dunajovice, obecní úřad', VI, TS],
 'Znojmo – Tvořihráz – Horní Dunajovice – Višňové – Trstěnice. Slots with no real bus (approximate): Znojmo 12:58, 13:58 (the real 13:51), 17:58, Trstěnice 12:59, Moravský Krumlov 12:30, 13:30 (the real 12:55), 17:30, 18:30 (the real 18:55). Every 811 that reaches Trstěnice runs on as 444 to Moravský Krumlov '
 '(through buses, IDS JMK blocks: 14:56, 15:56/15:59, 16:56/16:59, 17:56/17:59), and the 444 from Moravský Krumlov at 15:30 runs on at Višňové '
 'as 811 to Znojmo (16:02/16:03). So 811 and 444 are one Simutrans line, hourly round Znojmo :58 – Trstěnice – Moravský Krumlov :30 – Višňové '
 '– Znojmo. Real: Znojmo 14:58, 15:58, 16:58, 18:58; Moravský Krumlov 14:30, 15:30, 16:30, 18:55; Višňové 15:03, 16:03, 17:13. Approximate: the '
 '444 14:30 and 16:30 reach Višňové at 15:02 and 17:02 and the 811 leaves there at 15:03 and 17:13; no block joins them (only the 16:02/16:03 '
 'has one), so these two turns are the line\'s, not known from the timetable. Before 14:00 the same buses turn at Višňové (Znojmo 11:58, '
 '13:04; Višňové 13:33): off the pattern.',
 sim('811 + 444', 60, 'Znojmo – Višňové – Trstěnice (811, 58 minutes), on as 444 Trstěnice – Vémyslice – Moravský Krumlov (27 minutes); Moravský Krumlov – '
     'Vémyslice – Trstěnice – Višňové (444, 32 minutes), on as 811 to Znojmo (44 minutes). The number changes at Trstěnice (3 minutes, timed) and at '
     'Višňové (1 minute, no time). The leg from Trstěnice is read at Vémyslice, where the 16:59 ends. From Trstěnice the line takes the road of the 15:59 and 17:59 through Rybníky; the 14:56 goes through '
     'Dobelice, obecní úřad and Petrovice instead (coverage list). Three buses; the line needs no more buses than the two lines apart would.',
     leg(ZN, TS, 58, core_to=VI, sp=9), leg8('444', TS, MK, 59, core_to='Vémyslice, u kostela', sp=10), leg8('444', MK, VI, 30, sp=7), leg(VI, ZN, sp=10, note='the bus runs on as 811')))

CUR = '444'
line(CUR, [MK, 'Vémyslice, u kostela', TS, VI], 'On the card of 811. The 444 trips from Trstěnice are 811 buses running on (IDS JMK blocks), and '
 'the 15:30 from Moravský Krumlov runs on at Višňové as 811 16:03 (block). The 14:30 and 16:30 from Moravský Krumlov end at Višňové; the line '
 'takes them on as 811 at 15:03 and 17:13 with no evidence (approximate). The 12:20 and 13:50 start at Višňové, škola, not from 811: off the '
 'pattern.')

CUR = '812'; TA = 'Tavíkovice, hostinec'
line(CUR, [ZN, 'Plaveč', 'Mikulovice, náměstí', 'Běhařovice, obecní úřad', TA, 'Rouchovany'],
 'Znojmo – Plaveč – Mikulovice – Běhařovice – Tavíkovice, about hourly with no repeating minute. The trips are grouped by the buses that run them '
 '(28 Sep IDS JMK vehicle chains, unchanged on 15 Dec): Tavíkovice 11:45 – Znojmo (off the pattern: typed, it would come back at 19:45), 13:01 – Tavíkovice, 14:50 – Znojmo, then 16:21 – Tavíkovice; the '
 'round Znojmo 14:21 to Rouchovany through Šemíkovice, back 15:36; Znojmo 15:21 on at Tavíkovice as 443 to Horní Kounice (16:24), back in the '
 'morning as 443 and 812 (3:53, 4:05); Tavíkovice 16:45 – Znojmo, 18:21 – Tavíkovice and on as 443 to Horní Kounice; Znojmo 11:17 on at Tavíkovice as '
 '443 (12:24). Two buses sleep at Horní Kounice and the timetable does not show which takes the 3:53; the line gives it to the 15:21 bus. The changes of number are through buses (IDS JMK blocks). Each group is a Simutrans line. Off the pattern: Tavíkovice 13:00, the short trip to Plaveč '
 '(13:41, back 14:05), Rouchovany – Tavíkovice 19:24, Tavíkovice – Mikulovice 18:42. Some trips go by Stupešice and Ratišovice, some by Křepice: '
 'the line runs by Křepice, as the 16:21.',
 sim('812', 480, 'One bus as it runs: Znojmo 13:01, Tavíkovice 14:50, Znojmo 16:21, about an hour each way; then back to Znojmo without passengers. '
     'Its first trip, Tavíkovice 11:45, is off the pattern: typed, it would come back at 19:45 with no real bus.',
     leg(ZN, TA, '13:01', sp=73, only=['13:01']), leg(TA, ZN, '14:50', sp=74, only=['14:50']), leg(ZN, TA, '16:21', sp=73, only=['16:21']),
     empty(TA, ZN, 54), window=['12:30', '17:30']),
 sim('812 Rouchovany', 480, 'Znojmo 14:21 – Tavíkovice – Rouchovany, Šemíkovice – Rouchovany (72 minutes), back 15:36 (69 minutes): Šemíkovice has no other bus. One bus.',
     leg(ZN, 'Rouchovany', '14:21', sp=5), leg('Rouchovany', ZN, '15:36', sp=6), window=['14:00', '17:00']),
 sim('812 + 443', 480, 'Through bus: Znojmo 11:17 – Tavíkovice 12:18 (812), on as 443 at 12:24 to Moravský Krumlov, železniční stanice 13:10; it stays a '
     '443 bus: 13:42 to Tavíkovice and 15:24 back to Moravský Krumlov 16:10 (the 15:24 follows the 13:42 in the vehicle chain). The turn 13:10 to '
     '13:42 at the station is in no chain (approximate: in September the 12:24 ended at Rešice and the 13:42 came from 442). No real trip takes it '
     'back to Znojmo in the afternoon; it goes there without passengers, 58 minutes by the direct road (443 to Kavalírka, then 432). One bus. '
     'Approximate: in the game it also leaves Znojmo at 19:17, eight hours after the 11:17, when no bus runs; the through round is typed whole.',
     leg(ZN, TA, '11:17', sp=29), leg8('443', TA, MKZ, '12:24', sp=92), leg8('443', MKZ, TA, '13:42', sp=61), leg8('443', TA, MKZ, '15:24', sp=66),
     empty(MKZ, ZN, 58), window=['11:00', '16:30']),
 sim('812 + 443 Horní Kounice', 480, 'Through bus: Znojmo 15:21 – Tavíkovice 16:18 (812), on as 443 at 16:24 to Horní Kounice 16:35, where it sleeps; it '
     'leaves at 3:53 as 443 to Tavíkovice and goes on at 4:05 as 812 to Znojmo 5:05 (IDS JMK block). The 3:53 and 4:05 are typed at their 19:53 and '
     '20:05 repeats. Two buses sleep at Horní Kounice (this one and the 19:16 of the next line); the timetable does not show which takes the 3:53, '
     'so the line gives it to this one, which needs no empty run. One bus.',
     leg(ZN, TA, '15:21', sp=41), leg8('443', TA, 'Horní Kounice', '16:24', sp=112),
     leg8('443', 'Horní Kounice', TA, '19:53', sp=111), leg(TA, ZN, sp=42, starts=True, note='the bus runs on as 812'), window=['15:00', '21:00']),
 sim('812 + 443 Horní Kounice 16:45', 480, 'One bus as it runs: Tavíkovice 16:45 – Znojmo 17:43, Znojmo 18:21 – Tavíkovice 19:15, on as 443 at 19:16 to '
     'Horní Kounice 19:27 (through). Back to Tavíkovice without passengers, 11 minutes as 443 runs that road, for the 16:45 (the timetable does not '
     'show which bus sleeping at Horní Kounice takes the morning trips).',
     leg(TA, ZN, '16:45', sp=28), leg(ZN, TA, '18:21', sp=31), leg8('443', TA, 'Horní Kounice', sp=94, starts=True, note='the bus runs on as 443'),
     empty('Horní Kounice', TA, 11), window=['16:30', '20:00']))

CUR = '432'; IV, HOS = 'Ivančice, náměstí', 'Hostěradice, náměstí'
line(CUR, [IV, MK, HOS, 'Prosiměřice, u bufetu', ZN],
 'Two kinds of bus. Long: Ivančice :38 – Moravský Krumlov – Hostěradice – Znojmo, and Znojmo :56 – Ivančice, about hourly: Ivančice 11:38 to '
 '15:38 and 17:38, Znojmo 12:56 to 16:56 and 18:56. Short: Ivančice – Moravský Krumlov, Ivančice 12:58 to 16:58, Moravský Krumlov 12:49 to 16:29. '
 'The trips are grouped by the buses that run them (28 Sep IDS JMK vehicle chains, the same trips on 15 Dec), each typed at its real minute every '
 'eight hours. One bus runs the shorts Moravský Krumlov 13:29 to 15:29 and then the 16:38 from Ivančice, which runs on at Hostěradice as 810 to '
 'Znojmo (through bus, IDS JMK block); it also takes the 12:58 from Ivančice, which reaches Moravský Krumlov at 13:21 (its chain ends there). '
 'The 12:58 is the 406 bus from Brno, Nemocnice Bohunice 12:19 running on at Ivančice (through, IDS JMK block); that 406 trip is off the '
 'pattern of the Brno-venkov 406 (every 30, Bohunice :29 and :59) and is a line of its own there, 406 12:19. A second bus: Moravský Krumlov 12:49 to Ivančice, on as the long 13:38 to '
 'Znojmo, back at 14:56 (Znojmo 14:53, the chains do not say which bus takes it) and from Ivančice 16:58 to Moravský Krumlov. A third runs '
 'Ivančice 15:58 to Moravský Krumlov and back 16:29. The other long trips are two buses. Five buses; the trips typed by kind, not by bus, '
 'needed six. Off the pattern: Moravský Krumlov 18:49, Ivančice 18:18 and 19:48.',
 sim('432', 480, 'Ivančice – Moravský Krumlov – Hostěradice – Prosiměřice – Suchohrdly – Znojmo, 75 minutes each way: Ivančice 11:38, 12:38, '
     '14:38, 15:38, 17:38, Znojmo 12:56, 13:56, 15:56, 16:56, 18:56. Two buses. Towards Znojmo the line takes the road of the 12:38, 15:38 and 17:38 '
     'through Petrovice; the 11:38 and 14:38 go through Kadov instead (Kadov is on the 13:38 of 432 Moravský Krumlov 12:49, Petrovice '
     'on 445). Towards Ivančice the 15:56 also stops at Ivančice, Budkovice. Approximate: in the game it also leaves Ivančice at 19:38, eight hours '
     'after the 11:38, when no bus runs; the bus of the 11:38 is out until 20:12, longer than the eight-hour cycle, so leaving the 11:38 out would cost a bus.',
     leg(IV, ZN, ['11:38', '12:38', '14:38', '15:38', '17:38'], sp=131), leg(ZN, IV, ['12:56', '13:56', '15:56', '16:56', '18:56'], sp=16),
     window=['11:30', '19:00']),
 sim('432 Moravský Krumlov', 480, 'Ivančice 15:58 – Budkovice – Moravský Krumlov 16:21, back 16:29 – Ivančice 16:53: one bus\'s real round.',
     leg(IV, MK, '15:58', sp=301), leg(MK, IV, '16:29', sp=302), window=['15:30', '17:30']),
 sim('432 Moravský Krumlov 12:49', 480, 'One bus as it runs: Moravský Krumlov 12:49 – Polánka – Ivančice 13:12 (24 minutes), Ivančice 13:38 – Znojmo 14:53 '
     '(75), Znojmo 14:56 – Ivančice 16:12 (76), Ivančice 16:58 – Budkovice – Moravský Krumlov 17:21 (23).',
     leg(MK, IV, '12:49', sp=96), leg(IV, ZN, '13:38', sp=93), leg(ZN, IV, '14:56', sp=16), leg(IV, MK, '16:58', sp=21), window=['12:30', '17:30']),
 sim('432 + 810', 480, 'One bus as it runs: Ivančice 12:58 – Budkovice – Moravský Krumlov 13:21 (23 minutes), back 13:29 (24), 13:58, 14:29, 14:58, '
     '15:29 (Ivančice 15:53), then Ivančice 16:38 – Moravský Krumlov – Hostěradice 17:24 (432), on as 810 at 17:26 to Znojmo 18:08 (through bus). No '
     'real trip takes it back to Ivančice, so it goes back without passengers, 76 minutes as 432 runs that road.',
     leg(IV, MK, '12:58', sp=45), leg(MK, IV, '13:29', sp=12), leg(IV, MK, '13:58', sp=17), leg(MK, IV, '14:29', sp=14),
     leg(IV, MK, '14:58', sp=19), leg(MK, IV, '15:29', sp=50),
     leg(IV, HOS, '16:38', sp=49), leg8('810', HOS, ZN, '17:26', sp=94), empty(ZN, IV, 76), window=['12:30', '18:30']))

CUR = '810'; OL = 'Oleksovice, hostinec'
line(CUR, [ZN, 'Prosiměřice, hostinec', 'Vítonice', OL, HOS, MI],
 'Znojmo – Bantice – Prosiměřice – Vítonice – Oleksovice (– Hostěradice – Miroslav), no repeating minute: Znojmo 11:42, 12:42, 13:42, '
 '14:52, 15:12, 16:42, 17:32; back 13:28, 14:18, 15:26 and 17:26 (the through bus of 432, on the card of 432). In the afternoon no bus comes '
 'back from Miroslav or Hostěradice (11:18 is the last): the buses that go there stay (buses going home). The line is the two exact '
 'Oleksovice rounds; off the pattern: 14:52 to Vítonice and back 15:26, 15:12 and 17:32 to Miroslav, 16:42 to Hostěradice. The stops past '
 'Oleksovice are on 432 and 158.',
 sim('810', 480, 'Znojmo 12:42 and 13:42 to Oleksovice (32 and 36 minutes), back 13:28 and 14:18 (37 and 32 minutes); the 14:18 bus turns in the '
     'same minute, as in the timetable. Two buses.',
     leg(ZN, OL, ['12:42', '13:42'], notvia=[HOS], sp=91), leg(OL, ZN, ['13:28', '14:18'], sp=92, lay=0), window=['12:30', '14:30']))

# ------------------------------------------------------------------------------------------------ Vranov nad Dyjí: 816, 830, 831
CUR = '816'; VT, LE = 'Vratěnín', 'Lesná, penzion'; UH, ST = 'Uherčice, u parku', 'Štítary, obecní úřad'
line(CUR, [ZN, 'Citonice', LE, VR, 'Uherčice, u parku', VT],
 'Znojmo – Lesná – Vranov nad Dyjí – Uherčice – Vratěnín. The Znojmo – Lesná – Vranov road has a bus about every hour each way: from Znojmo '
 '11:02, 12:02, 13:02, 13:32, 14:02, 14:32, 15:02, 16:02, 17:02, 18:02, 19:02, back through Vranov 12:15, 13:15, 14:12, 15:15, 16:15, 17:15, '
 '18:15. Its variants together are typed here and on the cards of 830 and 831: Vratěnín (Znojmo 13:32, 15:02, 17:02, Vratěnín 11:28, 15:28, 17:28), '
 'the Vranov round 13:02 and 14:32 / 15:15, and the through rounds of the IDS JMK blocks (Znojmo 11:02 on to Dešná and back 13:28, 12:02 on to '
 'Podhradí and back 13:15, 13:55 on to Šumná and back, 14:55 on to Bítov, from Štítary 13:43, from Uherčice 16:42 and back to Vranov at 18:02). '
 'Three buses from Znojmo to Vranov go on there as 830 or 831 with the same trip number but no IDS JMK block, so everyone changes: the 14:02 '
 'as 830 at 14:45 to Štítary, Lesná and back to Štítary, and the 16:02 (the Šumná bus\'s next trip) as 831 at 17:35 to Uherčice are each one '
 'Simutrans line, as that saves a bus each; the 13:02 as 831 at 14:05 is not joined, as it saves none (the turn at Vranov, 13:36 to 14:05, is '
 'named here). Off the pattern: the 19:02 to Vratěnín, which stays there (bus going home), and the 11:28 from Vratěnín (typed, it would come back '
 'at 19:28 with no real bus: the 17:02 bus goes back to Znojmo without passengers instead).',
 sim('816 Vratěnín', 480, 'Znojmo – Lesná – Vranov – Uherčice – Vratěnín, 78 minutes out, 80 back, as the bus runs: Znojmo 13:32, Vratěnín 15:28, '
     'Znojmo 17:02, then back to Znojmo without passengers. One bus.',
     leg(ZN, VT, '13:32', sp=107, only=['13:32']), leg(VT, ZN, '15:28', sp=106, only=['15:28']), leg(ZN, VT, '17:02', sp=107, only=['17:02']),
     empty(VT, ZN, 80), window=['13:00', '19:00']),
 sim('816 Vratěnín B', 480, 'The same road, the second bus as it runs: Znojmo 15:02, Vratěnín 17:28. One bus.',
     leg(ZN, VT, '15:02', sp=107, only=['15:02']), leg(VT, ZN, '17:28', sp=106, only=['17:28']), window=['14:30', '19:00']),
 sim('816 Vranov', 480, 'Znojmo 13:02 – Lesná – Vranov 13:36 (in the timetable the bus goes on as 831 at 14:05); back to Znojmo without passengers, 33 '
     'minutes as 816 runs that road; then Znojmo 14:32 – Citonice – Lesná – Onšov, obecní úřad – Vranov 15:06, back 15:15 – Znojmo 15:48. One bus.',
     leg(ZN, VR, '13:02', sp=11), empty(VR, ZN, 33), leg(ZN, VR, '14:32', sp=175), leg(VR, ZN, '15:15', sp=176), window=['12:30', '16:00']),
 sim('816 + 830 Dešná', 480, 'Through buses: Znojmo 11:02 – Vratěnín 12:20 (816), on at 12:40 as 830 to Dešná; Dešná 13:07 – Vratěnín 13:28 (830), on as '
     '816 to Znojmo 14:48 without a stop at Vratěnín. One bus.',
     leg(ZN, VT, '11:02', sp=143), leg8('830', VT, 'Dešná', '12:40', sp=143), leg8('830', 'Dešná', VT, '13:07', sp=144),
     leg(VT, ZN, sp=144, starts=True, note='the bus runs on as 816'), window=['11:00', '15:00']),
 sim('816 + 831 Podhradí', 480, 'Through buses: Znojmo 12:02 – Vranov 12:34 (816), on as 831 to Podhradí nad Dyjí 12:53 and back to Vranov 13:14, '
     'on as 816 to Znojmo 13:48. The number changes at Vranov in one minute. One bus.',
     leg(ZN, VR, '12:02', sp=9), leg8('831', VR, 'Podhradí nad Dyjí', sp=9, starts=True, note='the bus runs on as 831'),
     leg8('831', 'Podhradí nad Dyjí', VR, '12:53', sp=10, lay=0), leg(VR, ZN, sp=10, starts=True, note='the bus runs on as 816'), window=['12:00', '14:00']),
 sim('816 + 830 Šumná + 831', 480, 'Through buses: Znojmo 13:55 – Lesná 14:24 (816), on as 830 to Šumná 14:32; Šumná 14:51 – Lesná (830), on as 816 to '
     'Znojmo 15:30. The number changes at Lesná in one minute. Its next trip is Znojmo 16:02 – Vranov 16:34 (IDS JMK vehicle chain); there everyone '
     'changes and it leaves at 17:35 as 831 to Uherčice 18:06 (the same trip number, no block: joined, as that saves a bus). No real trip takes it '
     'back: it goes to Znojmo without passengers, 71 minutes as 816 runs that road. One bus.',
     leg(ZN, LE, '13:55', sp=95), leg8('830', LE, 'Šumná, obecní úřad', sp=95, starts=True, note='the bus runs on as 830'),
     leg8('830', 'Šumná, obecní úřad', LE, '14:51', sp=96), leg(LE, ZN, sp=96, starts=True, note='the bus runs on as 816'),
     leg(ZN, VR, '16:02', sp=15), leg8('831', VR, UH, '17:35', sp=15), empty(UH, ZN, 71), window=['13:30', '18:30']),
 sim('816 + 830 Štítary', 480, 'Znojmo 14:02 – Lesná – Vranov 14:34 (816); there everyone changes and it leaves at 14:45 as 830 to Štítary 15:07 (the same '
     'trip number, no block: joined, as that saves a bus), 15:13 to Lesná 15:24 and 16:25 back to Štítary 16:37 (IDS JMK vehicle chain). No real trip '
     'takes it back: it goes to Znojmo without passengers, 46 minutes as 830 and 816 run that road. One bus.',
     leg(ZN, VR, '14:02', sp=183), leg8('830', VR, ST, '14:45', sp=183), leg8('830', ST, LE, '15:13', sp=184), leg8('830', LE, ST, '16:25', sp=185),
     empty(ST, ZN, 46), window=['13:30', '17:30']))

CUR = '830'; LU, ST, BT = 'Lubnice, škola', 'Štítary, obecní úřad', 'Bítov, náměstí'
line(CUR, [LE, 'Šumná, obecní úřad', ST, BT, LU],
 'Lesná – Šumná – Štítary – Bítov – Lubnice, from Lesná at :25 to meet 816 there. One bus to Lubnice and back, typed as it runs: Lesná 12:25 and '
 '14:25, Lubnice 13:21 and 15:31; its 17:25 to Lubnice, u kostela stays there (back 19:12 to Vranov). A second bus: Lesná 13:25 to Štítary, back 13:43 and on as 816 to '
 'Znojmo, back at 14:55 as 816 and on to Bítov, Bítov 17:53 to Lesná (through buses at Lesná): its own Simutrans line. The other through '
 'rounds with 816 are on the card of 816, also the bus of Vranov 14:45 – Štítary, 15:13 to Lesná and 16:25 back to Štítary (816 + 830 Štítary). '
 'Off the pattern: Bítov 12:53, Lesná 17:25 and 19:25, Lubnice 19:12 to Vranov (on as 816 at 20:15).',
 sim('830', 480, 'Lesná – Šumná – Štítary – Bítov – Lubnice, 50 minutes out, 53 back. One bus.', leg(LE, LU, ['12:25', '14:25'], sp=15), leg(LU, LE, ['13:21', '15:31'], sp=16),
     window=['12:00', '16:30']),
 sim('830 + 816', 480, 'One bus, as it runs: Lesná 13:25 – Štítary (830), 13:43 – Lesná, on as 816 to Znojmo 14:30; Znojmo 14:55 (816) – Lesná, on as 830 '
     'through Zblovice to Bítov 16:09; Bítov 17:53 – Lesná 18:24 (830). The number changes at Lesná in one minute.',
     leg(LE, ST, '13:25', sp=13), leg(ST, LE, '13:43', sp=92), leg8('816', LE, ZN, sp=92, starts=True, note='the bus runs on as 816'),
     leg8('816', ZN, LE, '14:55', sp=93), leg(LE, BT, sp=93, starts=True, note='the bus runs on as 830'), leg(BT, LE, '17:53', sp=14),
     window=['13:00', '18:30']))

CUR = '831'; UH = 'Uherčice, u parku'
line(CUR, [VR, 'Podhradí nad Dyjí', UH],
 'Vranov nad Dyjí – Podhradí – Uherčice: Vranov 12:35 (to Podhradí), 14:05, 15:35, 17:35, 19:35; Uherčice 14:42, 16:42; Podhradí 12:53. '
 'The 12:35 / 12:53 to Podhradí comes from Znojmo as 816 and goes back as 816 (card of 816). The 16:42 from Uherčice runs on at Vranov as 816 '
 'to Znojmo (through bus), and the bus goes back from Znojmo to Vranov as 816 at 18:02: its afternoon from 14:05 is one Simutrans line. In the '
 'timetable this bus comes from Znojmo as 816 at 13:02 (Vranov 13:36): not joined, as that saves no bus (card of 816). The 17:35 to Uherčice is '
 'the Šumná bus of 816 (card of 816); the 19:35 stays at Uherčice (bus going home).',
 sim('831 + 816', 480, 'One bus, as it runs: Vranov 14:05 – Uherčice and back 14:42, Vranov 15:35 – Uherčice and back 16:42, on at Vranov as 816 to '
     'Znojmo 17:48, back at 18:02 as 816 to Vranov 18:34, where the next round starts.',
     leg(VR, UH, '14:05', sp=11), leg(UH, VR, '14:42', sp=12), leg(VR, UH, '15:35', sp=13), leg(UH, VR, '16:42', sp=14),
     leg8('816', VR, ZN, sp=14, starts=True, note='the bus runs on as 816'), leg8('816', ZN, VR, '18:02', sp=17), window=['14:00', '18:30']))

# ------------------------------------------------------------------------------------------------ Moravský Krumlov, Miroslav, Pohořelice
CUR = '443'; HK = 'Horní Kounice'
line(CUR, [MKZ, MK, 'Vémyslice, u kostela', HK, TA],
 'Moravský Krumlov, železniční stanice – Vémyslice – Horní Kounice – Tavíkovice: Moravský Krumlov 11:42 to 17:42 at :42 (no 16:42), Tavíkovice 12:24, '
 '13:14, 14:14, 15:24, 16:24, 17:24, 18:24, 19:16. Buses that come from 812 or 158 at Tavíkovice (through buses) run much of it, on the cards of 812 and '
 '158: Tavíkovice 12:24, then 13:42 and 15:24; Tavíkovice 14:14, then 15:42; the 16:24 and 19:16 to Horní Kounice. The rest is typed as it runs, every '
 'eight hours: Moravský Krumlov 11:42, 12:42, 14:42, Tavíkovice 13:14, 17:24, 18:24. The 17:42 stays at Tavíkovice (bus going home).',
 sim('443', 480, 'Moravský Krumlov, železniční stanice – Vémyslice – Horní Kounice – Tavíkovice, 47 minutes out, 46 back.',
     leg(MKZ, TA, ['11:42', '12:42', '14:42'], sp=51), leg(TA, MKZ, ['13:14', '17:24', '18:24'], sp=8), window=['11:30', '19:00']))

CUR = '441'; DO, EDU, HR = 'Dukovany, obec', 'Dukovany, EDU', 'Hrotovice, autobusové nádraží'
line(CUR, [MKZ, MK, 'Jamolice, restaurace', DO, EDU, HR],
 'Moravský Krumlov, železniční stanice hourly at :42 to Dukovany: 14:42 and 16:42 on to the power station (EDU, back 15:38 and 17:38), '
 '15:42 and 18:42 on to Slavětice and Hrotovice (back 16:28 and 19:28); 13:42 and 19:42 end in Dukovany village. Each end is one bus and its '
 'own Simutrans line, typed as the real trips run. Off the pattern: the village trips 12:43, 13:42, 14:15, 19:42 (their stops are on both lines).',
 sim('441 EDU', 480, 'Moravský Krumlov – Jamolice – Dukovany – Dukovany, EDU, 36 minutes out, 34 back. One bus.',
     leg(MKZ, EDU, ['14:42', '16:42'], notvia=[HR], sp=15), leg(EDU, MKZ, ['15:38', '17:38'], notvia=[HR], sp=18), window=['14:30', '18:30']),
 sim('441 Hrotovice', 480, 'Moravský Krumlov – Dukovany – EDU – Slavětice – Hrotovice, 46 minutes out, 44 back. One bus.',
     leg(MKZ, HR, ['15:42', '18:42'], sp=53), leg(HR, MKZ, ['16:28', '19:28'], sp=54, lay=0), window=['15:30', '19:30']))

CUR = '442'; RO = 'Rouchovany'
line(CUR, [MKZ, MK, 'Dobřínsko', 'Rešice, restaurace', RO, HR],
 'Moravský Krumlov – Dobřínsko – Dubňany – Rešice – Rouchovany (– Hrotovice). Hrotovice: Moravský Krumlov 11:42 (off the pattern: typed, it would come back at 19:42) and 14:42, Hrotovice 13:10 and '
 '16:10, one bus. Rouchovany: Moravský Krumlov 13:42 (from the railway station), 14:30, 16:42, 18:42, Rouchovany 14:24, 15:12; the 16:42 and '
 '18:42 stay at Rouchovany (buses going home). Each end its own Simutrans line; the Rouchovany one starts at the bus station, where every '
 'trip passes. Off the pattern: Rouchovany 11:22, the 15:50 to Rešice.',
 sim('442 Hrotovice', 480, 'Moravský Krumlov, železniční stanice – Rouchovany – Hrotovice, 51 to 54 minutes, as the bus runs: Hrotovice 13:10, Moravský Krumlov '
     '14:42, Hrotovice 16:10, then back to Hrotovice without passengers. The 11:42 from Moravský Krumlov is off the pattern: typed, it would come back at 19:42 with no real bus. One bus.',
     leg(HR, MKZ, '13:10', sp=56, only=['13:10']), leg(MKZ, HR, '14:42', sp=53, only=['14:42']), leg(HR, MKZ, '16:10', sp=56, only=['16:10']),
     empty(MKZ, HR, 51), window=['12:30', '17:30']),
 sim('442 Rouchovany', 480, 'Moravský Krumlov, autobusové nádraží – Rouchovany, 34 to 37 minutes, at the real 13:50 (13:42 from the railway station) '
     'and 14:30, back 14:24 and 15:12. Two buses.',
     leg(MK, RO, ['13:50', '14:30'], notvia=[HR], sp=71, rt=34), leg(RO, MK, ['14:24', '15:12'], notvia=[HR], sp=8, lay=0), window=['13:30', '15:30']))

CUR = '440'; RA, PZ = 'Moravský Krumlov, Rakšice, restaurace', 'Moravský Krumlov, průmyslová zóna'
line(CUR, [MKZ, MK, RA, PZ],
 'Town line Moravský Krumlov, one bus (ADOSA): railway station 11:42 to Rakšice, Rakšice 13:14 to the industrial zone, industrial zone 14:09 '
 'to the railway station, then loops station – bus station – Rakšice – station at 15:12, 16:12, 16:42, 17:12 and 17:42. Its afternoon is one '
 'circuit, repeated every eight hours. Off the pattern: 11:42 to Rakšice (typed, it would come back at 19:42 with no real bus), 18:12 to Rakšice and 19:49 back.',
 sim('MHD Moravský Krumlov', 480, 'One circuit: Rakšice 13:14 – industrial zone (24 minutes), industrial zone 14:09 – railway station (30), five loops of '
     '27 minutes, then to Rakšice without passengers. The 11:42 from the railway station to Rakšice is off the pattern: typed, it would come back at 19:42 with no real bus. One bus.',
     leg(RA, PZ, '13:14', sp=24), leg(PZ, MKZ, '14:09', sp=25),
     *[leg(MKZ, MKZ, t, sp=27) for t in ('15:12', '16:12', '16:42', '17:12', '17:42')], empty(MKZ, RA, 19), window=['12:30', '18:30']))

CUR = '445'
line(CUR, [MK, 'Petrovice', 'Miroslavské Knínice', MI],
 'Hourly Moravský Krumlov :57 – Miroslav :26 and Miroslav :27 – Moravský Krumlov :55, one bus that turns at Miroslav in one minute. The 12:57 slot has '
 'no real bus (11:57 and 13:07 instead). Moravský Krumlov '
 'has no 14:57 (15:07 instead) and Miroslav no 14:27 (13:57, 14:37 instead): those two slots are approximate. A second bus in the early afternoon '
 '(Moravský Krumlov 13:07, 15:07, Miroslav 13:57, 14:37) is off the pattern; it also runs Miroslav – Kadov 14:37, 15:37 and back 14:48, 15:48. Kadov '
 'has 432: listed, no line.',
 sim('445', 60, 'Moravský Krumlov – Petrovice – Lesonice – Miroslavské Knínice – Miroslav, 29 minutes out, 28 back. One bus.', leg(MK, MI, 57, sp=87), leg(MI, MK, 27, sp=84), window=['15:30', '17:30']))

CUR = '450'; JI = 'Jiřice u Miroslavi'
line(CUR, [MI, 'Olbramovice, restaurace', 'Branišovice, pošta', JI],
 'Miroslav – Našiměřice – Olbramovice – Branišovice – Jiřice, one bus as it runs: Miroslav 13:10, Jiřice 14:06, Miroslav 14:46, Jiřice 15:36, Miroslav '
 '16:46, Jiřice 17:36, typed every eight hours, all exact; the 18:46 stays at Jiřice. Off the pattern: Miroslav 12:10 and 15:46, Jiřice 12:01 and 13:01 '
 '(a second bus before 14:00).',
 sim('450', 480, 'Miroslav – Jiřice u Miroslavi, 39 to 46 minutes out, 39 to 49 back. One bus.', leg(MI, JI, ['13:10', '14:46', '16:46'], sp=51),
     leg(JI, MI, ['14:06', '15:36', '17:36'], sp=10), window=['13:00', '18:30']))

CUR = '104'; HE4 = 'Hevlín, škola'
line(CUR, [BR, PO, 'Vlasatice, obecní úřad', 'Hrušovany nad Jevišovkou, Lidická VÚPP', HE4],
 'Brno – Pohořelice – Vlasatice – Hrušovany – Hevlín (the timetable ends at Hevlín; the IDS JMK trips to Laa an der Thaya are not in it). '
 'Hourly Brno :10 – Hevlín :43 and Hevlín :07 – Brno :40, exact 13:10 to 17:10 and 14:07 to 16:07. Four buses. Slots with no real bus (approximate): Hevlín 13:07, 17:07, 18:07 and Brno 18:10 (the real 18:15). From 16:59 the Hevlín buses '
 'run only to Pohořelice (:59, bus going home there), and the 17:10 and 18:15 from Brno stay at Hevlín: off the pattern, with the short trips '
 'Pohořelice – Hevlín 13:00, Pohořelice – Hrušovany 12:00, Hrušovany – Brno 13:10, Hrušovany – Pohořelice 13:41, Brno – Hrušovany 14:40.',
 sim('104', 60, 'Brno, ÚAN Zvonařka – Pohořelice – Vlasatice – Troskotovice – Hrušovany – Hevlín, 93 minutes each way.', leg(BR, HE4, 10, sp=53), leg(HE4, BR, 7, sp=22),
     window=['14:00', '16:00']))

CUR = '164'; PO1, LOS, LOO, JE = 'Pohořelice, náměstí', 'Loděnice, škola', 'Loděnice, obecní úřad', 'Jezeřany-Maršovice, točna'
line(CUR, [PO1, LOS, 'Olbramovice, restaurace', MK],
 'Pohořelice – Loděnice – Olbramovice – Moravský Krumlov, on the timetable of the diversion valid 13 Dec 2026 – 31 Mar 2027 (same stops). '
 'Pohořelice 14:39, 15:39, 16:39, 17:39 to Moravský Krumlov, Moravský Krumlov 14:34, 15:34, 16:34, 17:41 back, typed as they run every eight hours; '
 'two buses. The Pohořelice 13:39 is the through bus on to 446 at Loděnice (IDS JMK blocks), with the 14:03 back and the 18:44 out (the 20:15 back is off the pattern): '
 'one Simutrans line. Off the pattern: Pohořelice 11:59, the Olbramovice shorts (Moravský Krumlov 14:01, 15:04, 18:41; Olbramovice 14:34, 19:30), '
 'the industrial zone south of Pohořelice (12:54, 14:04; 104 serves it), Loděnice 13:05 to Moravský Krumlov (the 446 bus going back there), '
 'Pohořelice 16:10 to Kubšice.',
 sim('164', 480, 'Pohořelice – Cvrčovice – Odrovice – Loděnice – Olbramovice – Vedrovice – Rakšice – Moravský Krumlov, 50 minutes out, 59 back through '
     'the town centre.', leg(PO1, MK, ['14:39', '15:39', '16:39', '17:39'], sp=111), leg(MK, PO1, ['14:34', '15:34', '16:34', '17:41'], sp=112),
     window=['14:00', '18:00']),
 sim('164 + 446', 480, 'Through buses: Pohořelice 13:39 – Loděnice, škola (164), on as 446 to Jezeřany-Maršovice 14:03; Jezeřany 14:03 – Loděnice, obecní úřad '
     '(446), on as 164 to Pohořelice 14:23. Again at 18:44 (164 to Loděnice, on as 446 to Jezeřany 19:07), then back to Pohořelice without passengers. '
     'The number changes at Loděnice without a stop. The 20:15 from Jezeřany (446, on as 164 at 20:24 to Pohořelice) is off the pattern: typed, it '
     'would come back at 12:15 and 12:24 with no real bus. One bus.',
     leg(PO1, LOS, '13:39', sp=109), leg8('446', LOS, JE, sp=10, starts=True, note='the bus runs on as 446'),
     leg8('446', JE, LOO, '14:03', sp=11, lay=0), leg(LOO, PO1, sp=110, starts=True, note='the bus runs on as 164'),
     leg(PO1, LOO, '18:44', sp=115), leg8('446', LOO, JE, sp=12, starts=True, note='the bus runs on as 446'),
     empty(JE, PO1, 20), window=['13:00', '20:00']))

CUR = '446'
line(CUR, [MK, JE, LOO, LOS],
 'Moravský Krumlov – Jezeřany-Maršovice – Loděnice, one bus going to and fro. Its exact round Moravský Krumlov 14:46 – Loděnice 15:12, Loděnice '
 '15:19 – Jezeřany 15:27, Jezeřany 15:45 – Loděnice 15:52, Loděnice 16:00 – Moravský Krumlov 16:25 is the Simutrans line. Off the pattern: the '
 '12:16 round (it goes back to Moravský Krumlov as 164 at 13:05) and 16:46 to Loděnice. The through buses with 164 are on the card of 164.',
 sim('446', 480, 'One round of the real bus, as it runs: Moravský Krumlov – Jezeřany – Loděnice (26 minutes), Loděnice – Jezeřany and back (8 and 7), '
     'Loděnice – Moravský Krumlov (25). One bus.',
     leg(MK, LOO, '14:46', sp=5), leg(LOO, JE, '15:20', sp=6), leg(JE, LOO, '15:45', sp=7), leg(LOO, MK, '16:00', sp=8), window=['14:30', '16:30']))

CUR = '835'; LZ, ZE = 'Lechovice, zámek', 'Žerotice, požární zbrojnice'
line(CUR, [LZ, 'Práče, obecní úřad', 'Prosiměřice, hostinec', 'Kyjovice', ZE],
 'Lechovice – Práče – Prosiměřice – Kyjovice – Žerotice, one bus as it runs: Lechovice 14:00, 15:00, 17:00, Žerotice 14:31, 15:31, 17:31 (the 17:31 ends at Prosiměřice), typed every eight hours. '
 'Off the pattern: Prosiměřice 12:49 to Lechovice, Lechovice 13:10 to Kyjovice and back 13:35.',
 sim('835', 480, 'Lechovice, zámek – Žerotice, 25 minutes out, 24 back (read at Prosiměřice). One bus.', leg(LZ, ZE, ['14:00', '15:00', '17:00'], sp=11),
     leg(ZE, LZ, ['14:31', '15:31', '17:31'], core_to='Prosiměřice, hostinec', sp=16), window=['13:30', '18:00']))

# ------------------------------------------------------------------------------------------------ Znojmo town lines (AKV bus)
ZNM, NEM = 'Znojmo, nádraží', 'Znojmo, Nemocnice'
CUR = '835801'; KT, HS = 'Kuchařovice, točna', 'Znojmo, Hradiště, sýpka'
line(CUR, [KT, 'Suchohrdly, prodejna', ZNM, HS],
 'Kuchařovice – Suchohrdly – Dobšická – Znojmo, nádraží, with buses going on to Hradiště or to the hospital: Kuchařovice 13:41, 14:19, 14:41, 15:11, '
 '15:39, 16:11, 16:41, 17:41 and the station towards Kuchařovice 13:51, 14:13, 14:43, 15:03, 15:23, 15:53, 16:23, 17:03, typed as they run every eight '
 'hours between Kuchařovice and the station. The continuations to Hradiště, sýpka (817, 803 serve it) and round Kuchařovice to the hospital (802 to '
 '804) are not on the line. Off the pattern: 12:41, 12:53, 17:53, 18:39, 19:13.',
 sim('MHD Znojmo 801', 480, 'Kuchařovice, točna – Suchohrdly – Dobšická – Znojmo, nádraží, 17 minutes out, 18 back.',
     leg(KT, ZNM, ['13:41', '14:19', '14:41', '15:11', '15:39', '16:11', '16:41', '17:41'], sp=34),
     leg(ZNM, KT, ['13:51', '14:13', '14:43', '15:03', '15:23', '15:53', '16:23', '17:03'], sp=37), window=['13:30', '18:00']))

CUR = '835802'; OB = 'Znojmo, Oblekovice, U Řeky'
line(CUR, [OB, 'Nový Šaldorf - Sedlešovice, Sedlešovice', ZNM, 'Znojmo, Jubilejní park', NEM],
 'Oblekovice, U Řeky – Nový Šaldorf – Znojmo, nádraží – Jubilejní park – hospital, three buses: Oblekovice 12:59, 13:19, 13:59 … 16:19 (:19 and :59), '
 'hospital 12:56, 13:46, 14:26 … 16:46 (:26 and :46), typed as they run every eight hours. Off the pattern: the Nesachleby trips (17:16, 19:16, 19:50), '
 'the 16:59 to Jubilejní park and the evening trips.',
 sim('MHD Znojmo 802', 480, 'Oblekovice, U Řeky – Znojmo, nádraží – hospital, 27 minutes out, 23 back. Three buses: '
     'Oblekovice has three departures in 40 minutes (12:59, 13:19, 13:59) and only the hospital 12:56 arrives in between; it reaches '
     'Oblekovice at 13:19 and leaves again at 13:19, and the buses turn at the hospital in the same minute, as in the timetable.',
     leg(OB, NEM, ['12:59', '13:19', '13:59', '14:19', '14:59', '15:19', '15:59', '16:19'], sp=42, lay=0),
     leg(NEM, OB, ['12:56', '13:46', '14:26', '14:46', '15:26', '15:46', '16:26', '16:46'], sp=31, lay=0), window=['12:30', '17:00']))

CUR = '835803'; DB, PSV = 'Dobšice, požární zbrojnice', 'Znojmo, Pod Soudním vrchem'
line(CUR, [NEM, 'Znojmo, Pražská Kolonka', ZNM, DB],
 'Hospital – Pražská – Znojmo, nádraží – Dobšice, about every 20 minutes until 16:00: hospital 13:13, 13:53, 14:13 … 15:53, Dobšice 13:27, 13:49, '
 '14:09 … 15:29, 16:09, typed as they run every eight hours. The way out goes round Dobšice, MŠ as the 15:13 and 15:53 do (two minutes more); the '
 'other trips skip it. After 16:00 the buses alternate between the hospital and Pod Soudním vrchem, a stop on the line\'s way back: off the pattern, '
 'with the station – Pod Soudním vrchem shorts (12:16, 13:11, back 12:30).',
 sim('MHD Znojmo 803', 480, 'Hospital – Legionářská – Pražská – Znojmo, nádraží – Brněnská – Dobšice, MŠ – Dobšice, požární zbrojnice, 30 minutes out, 27 '
     'back through Pod Soudním vrchem.',
     leg(NEM, DB, ['13:13', '13:53', '14:13', '14:33', '14:53', '15:13', '15:33', '15:53'], sp=63),
     leg(DB, NEM, ['13:27', '13:49', '14:09', '14:29', '14:49', '15:09', '15:29', '16:09'], sp=62), window=['13:00', '16:30']))

CUR = '835804'; OT, PH, NS = 'Znojmo, Oblekovice, točna', 'Znojmo, Přímětice, hřbitov', 'Znojmo, Nesachleby'
N = lambda x: lib.AL(lib.nm(x))
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
def run804(*sps):
    """the 804 trips of one bus in their order, each at its real minute (the bus waits at the end for its next trip)"""
    return [leg(trip(sp)['S'][0], trip(sp)['S'][-1], hm(trip(sp)['dep']), sp=sp, lay=0) for sp in sps]
TH = lambda: [leg8('835807', PH, 'Znojmo, Mramotice, u čekárny', sp=60, starts=True, note='the bus runs on as 807'),
              leg8('835807', 'Znojmo, Mramotice, u čekárny', PH, '17:26', sp=61, lay=0)]
line(CUR, [OT, ZNM, 'Znojmo, Přímětická rozcestí k Městskému lesíku', PH, NS],
 'The busiest town line: Oblekovice, točna – Znojmo, nádraží – Přímětice, hřbitov about four times an hour each way, Nesachleby – Přímětice, hřbitov '
 'about twice, and a few trips to Přímětice, K Suchopádu, with no steady minute. Every trip between these four ends from 12:50 to 18:00 is typed, '
 'grouped by the buses that run them (28 Sep IDS JMK vehicle chains, the same trips on 15 Dec), each at its real minute, every eight hours: '
 'eight buses on seven Simutrans lines. Where a chain ends at točna, Nesachleby or hřbitov and another starts there, the bus waits for that '
 'trip (the chains do not say which bus it is). One change from the chains: the bus of 13:16 from točna takes the 14:56 from točna, which the '
 'chains give to the bus that comes from the station at 12:51 and waits at točna from 13:00 (one bus fewer). Two buses swap ends, so they '
 'share a line. One bus runs on as 807 to Mramotice and back (IDS JMK blocks). Off the pattern: 12:51 from the station, 17:17 from Oblekovice, '
 'U Řeky, the trips before 12:50 and the evening trips.',
 sim('MHD Znojmo 804 hřbitov 13:01', 480, 'One bus as it runs: hřbitov 13:01 to Nesachleby and back 13:34, 14:11 and back 14:44, hřbitov 15:21 to točna and '
     'back 15:56 (to hřbitov 16:21).', *run804(88, 97, 102, 111, 116, 125), window=['12:30', '19:00']),
 sim('MHD Znojmo 804 točna 13:06', 480, 'One bus: točna 13:06, hřbitov 13:41, točna 14:26, hřbitov 15:01 (točna 15:26), then točna 17:31 to K Suchopádu and back '
     '18:19 (točna 18:46).', *run804(91, 96, 107, 112, 141, 144), window=['12:30', '19:00']),
 sim('MHD Znojmo 804 hřbitov 13:17', 480, 'One bus as it runs: hřbitov 13:17, točna 14:16, hřbitov 14:51, točna 15:26, hřbitov 16:01, točna 16:36, hřbitov '
     '17:21 to Nesachleby, back 17:59 (hřbitov 18:26).', *run804(92, 105, 110, 119, 124, 133, 136, 145), window=['12:30', '19:00']),
 sim('MHD Znojmo 804 točna 13:26', 480, 'One bus as it runs: točna 13:26, hřbitov 13:57, točna 14:36, hřbitov 15:07 to Nesachleby, back 15:44, hřbitov '
     '16:21, točna 17:01 to K Suchopádu, back 17:49 (točna 18:16).', *run804(95, 100, 109, 114, 123, 128, 137, 140), window=['12:30', '19:00']),
 sim('MHD Znojmo 804 Nesachleby 12:54 + točna 13:16', 480, 'Two buses on one line, as they swap ends. One: Nesachleby 12:54, hřbitov 13:31, Nesachleby '
     '14:04, hřbitov 14:37, Nesachleby 15:14, hřbitov 15:51, točna 16:26, hřbitov 17:01 (točna 17:31). The other: točna 13:16, hřbitov 13:51 (točna '
     '14:16), točna 14:56, hřbitov 15:31, točna 16:06, hřbitov 16:36 (Nesachleby 17:05). Each takes the other\'s afternoon the next time round.',
     *run804(89, 94, 103, 108, 117, 122, 131, 134), *run804(93, 98, 113, 118, 127, 130), window=['12:30', '19:00']),
 sim('MHD Znojmo 804 hřbitov 13:11 + 807', 480, 'One bus as it runs: hřbitov 13:11, točna 13:56, hřbitov 14:31, točna 15:36, hřbitov 16:07 to Nesachleby, back '
     '16:44; at Přímětice, hřbitov it runs on as 807 to Mramotice, u čekárny 17:20 and back 17:26, on as 804 to točna 18:01 and hřbitov 18:46 '
     '(IDS JMK blocks).', *run804(90, 101, 106, 121, 126, 135), *TH(), leg(PH, OT, sp=138, starts=True, note='the bus runs on as 804'),
     *run804(147), window=['12:30', '19:00']),
 sim('MHD Znojmo 804 točna 13:46', 480, 'One bus as it runs: točna 13:46 to K Suchopádu, back 14:19, točna 15:06, hřbitov 15:37 to Nesachleby, back 16:14, '
     'hřbitov 16:51, točna 17:46 (hřbitov 18:11). No real trip takes it back to točna: it goes there without passengers, 25 minutes as 804 runs that road.',
     *run804(99, 104, 115, 120, 129, 132, 143), empty(PH, OT, 25), window=['12:30', '19:00']))

CUR = '835806'; CH, VD = 'Znojmo, Cínová hora točna', 'Znojmo, Vančurova DPS'
line(CUR, [CH, 'Znojmo, Pražská sídliště', 'Znojmo, Horní náměstí', VD],
 'Cínová hora – Pražská – Horní náměstí – Vančurova, one bus every hour: Cínová hora :41, Vančurova :05, exact 12:41 to 18:41. '
 'Off the pattern: the station trips 11:47 and 12:14.',
 sim('MHD Znojmo 806', 60, 'Cínová hora, točna – Horní náměstí – Vančurova DPS, 22 minutes out, 25 back. One bus.', leg(CH, VD, 41, sp=19), leg(VD, CH, 5, sp=22)))

CUR = '835807'; PT, KZ = 'Znojmo, Přímětice, točna', 'Znojmo, Koželužská u mostu'
line(CUR, [PT, 'Znojmo, U Lesíka', 'Znojmo, Horní náměstí', KZ, ZNM],
 'Přímětice, točna – U Lesíka – Horní náměstí – Koželužská, two buses (28 Sep IDS JMK vehicle chains, unchanged on 15 Dec). One runs every hour: '
 'Přímětice :49 (12:49 to 16:49), Koželužská :26 (13:26 to 17:26). The other alternates Koželužská and the station: Přímětice 13:19 to the station, '
 '13:58 back, 14:19 to Koželužská, 14:56 back, 15:19, 15:56, then 16:19 to the station, 16:58 back, 17:19 to the station, 17:58 back. Each bus is a '
 'Simutrans line as it runs. Off the pattern: the 12:04, 18:04, 18:41, 19:04 and 19:43. The Mramotice trips are through buses with 804 (card of 804).',
 sim('MHD Znojmo 807', 480, 'Přímětice, točna – Koželužská u mostu, 22 minutes out, 21 back, at the real minutes. One bus.',
     leg(PT, KZ, ['12:49', '13:49', '14:49', '15:49', '16:49'], sp=33), leg(KZ, PT, ['13:26', '14:26', '15:26', '16:26', '17:26'], sp=34), window=['12:30', '17:30']),
 sim('MHD Znojmo 807 nádraží', 480, 'The second bus as it runs, ten legs: to the station 13:19 (20 minutes), back 13:58 (19), to Koželužská 14:19, back 14:56, '
     '15:19, 15:56, to the station 16:19, back 16:58, 17:19, back 17:58.',
     leg(PT, ZNM, '13:19', sp=27), leg(ZNM, PT, '13:58', sp=30), leg(PT, KZ, '14:19', sp=31), leg(KZ, PT, '14:56', sp=34), leg(PT, KZ, '15:19', sp=35),
     leg(KZ, PT, '15:56', sp=38), leg(PT, ZNM, '16:19', sp=39), leg(ZNM, PT, '16:58', sp=42), leg(PT, ZNM, '17:19', sp=43), leg(ZNM, PT, '17:58', sp=46),
     window=['13:00', '18:30']))

CUR = '835809'; PP = 'Znojmo, Popice, u kostela'
line(CUR, [ZNM, 'Znojmo, Konice, hostinec', PP],
 'Znojmo, nádraží – Konice – Popice, one bus every hour, typed as it runs every eight hours: station 13:17, 14:17, 15:17, 16:17 (the 13:17 and '
 '14:17 come from náměstí Komenského, 13:13 and 14:13), 17:27, 18:27, Popice 13:35, 14:35, 15:35, 16:35, 17:45, 18:45; the bus turns at Popice '
 'in the same minute.',
 sim('MHD Znojmo 809', 480, 'Znojmo, nádraží – Nový Šaldorf – Konice – Popice, u kostela, 18 minutes out, 19 back. One bus.', leg(ZNM, PP, ['13:17', '14:17', '15:17', '16:17', '17:27', '18:27'], sp=17),
     leg(PP, ZNM, ['13:35', '14:35', '15:35', '16:35', '17:45', '18:45'], sp=18, lay=0), window=['13:00', '19:00']))

c['lines'] = LINES
c['unmodelled'] = {
 '835808': 'MHD Znojmo 808: on Tuesday one trip only, at 23:50 from the station through Přímětice to Hradiště, sýpka; nothing in the afternoon.',
 '836': 'Hodonice – Tasovice – Lechovice, five trips in the late afternoon (Lechovice 16:58, 17:58, 18:58, Hodonice 17:12, 18:12): every stop has '
        '821 or 822 and 835, so it is listed, not a line (Step 8).'}
c['coverage_exceptions'] = {
 'Hrušovany nad Jevišovkou, Pastviny': 'A stop in Hrušovany on one afternoon trip of 104 (Hrušovany, Lidická 13:41 to Pohořelice) and one morning trip; the other Hrušovany stops have 104, 158 and 822.',
 'Dobelice, obecní úřad': 'A stop in Dobelice on the 444 14:56 from Trstěnice and the 443 13:14 from Tavíkovice; Dobelice, Krumlovská has 443 and 811 + 444.'}
c['owner_checks'] = [
 ['coverage', 'Two stops in villages whose other stops have buses are left without a Simutrans line: Hrušovany, Pastviny (104) and Dobelice, obecní úřad (443, 444).',
  'A line for each, every eight hours, at +1 bus each: Pastviny one way with an empty return, Dobelice on the 444 14:56 from Trstěnice.']]
c['network_state'] = [
 ['in', '164 Pohořelice – Moravský Krumlov and 446 Moravský Krumlov – Loděnice, diversion timetables valid 13 Dec 2026 – 31 Mar 2027',
  'The diversion timetable is modelled (the only one valid on the day); it serves the same stops as the regular one.'],
 ['in', 'Timetables valid from 13 December 2026', 'Every other line runs its regular timetable.']]
# Coordinator, 18 Dec 2026: coaches are held back on every Jihomoravský page until their real coach types are read (no coach fleet data yet;
# a line without its vehicles can't be built). The design above stays for that pass.
COACH_LATER = {'183102': 'Coach Praha – Jihlava – Znojmo (one coach, Praha 12:00 – Znojmo 15:10, back 16:30): to come, once the operator\'s real coaches are known.'}
COACH_NAME = {'183102': 'the coach Praha – Jihlava – Znojmo (183102)'}
for k, t in COACH_LATER.items():
    if k in LINES: del LINES[k]
    c.setdefault('unmodelled', {})[k] = t
    for t_ in T.get(k, []):              # its stops that no other line serves in the afternoon get the reason on the Left out list
        for s_ in t_['S']: c.setdefault('coverage_exceptions', {}).setdefault(s_, 'A stop of %s, which is held back (below); no other line of this sheet stops here.' % COACH_NAME[k])
c['lines'] = LINES
# Card texts after the 2-minute turns (19 Dec 2026): the bus counts and the same-minute turns the cards named
TXT2 = {
 ('441', '441 Hrotovice'): [(' One bus.', ' Two buses: at Hrotovice the timetable turns the bus in the same minute; with 2 minutes there one bus is not enough.')],
 ('442', '442 Rouchovany'): [(' Two buses.', ' Three buses: at Rouchovany the 14:24 leaves in the minute the 13:50 arrives, and with 2 minutes there two buses are not enough.')],
 ('810', '810'): [('the 14:18 bus turns in the same minute, as in the timetable. Two buses.', 'the timetable turns the 14:18 bus in the same minute; with 2 minutes there the line takes three buses.')],
 ('816', '816 + 831 Podhradí'): [(' One bus.', ' At Podhradí the timetable turns the bus in the same minute; with 2 minutes there the line takes two buses.')],
 ('818', '818'): [('the bus turns at Šatov in the same minute, as in the timetable.', 'the timetable turns the bus at Šatov in the same minute; with 2 minutes there the line takes two buses.')],
 ('818', None): [('Hourly with one bus:', 'Hourly (one bus in the timetable, two in the game: the turn at Šatov is in the same minute):')],
 ('820', '820 Jaroslavice'): [(', one bus that turns in one minute.', '; the timetable turns the bus in one minute, so with 2 minutes the line takes two buses.')],
}
for (L_, sn_), reps_ in TXT2.items():
    o_ = LINES[L_] if sn_ is None else next(x for x in LINES[L_]['sim'] if x['name'] == sn_)
    k_ = 'note' if sn_ is None else 'why'
    for a_, b_ in reps_:
        if not a_: o_[k_] += b_; continue
        assert a_ in o_[k_], (L_, sn_, a_); o_[k_] = o_[k_].replace(a_, b_, 1)
# Switching joins recounted with 2-minute turns (coordinator round 3, 19 Dec 2026)
TXT3 = {
 ('816', '816 + 830 Štítary'): [('(the same trip number, no block: joined, as that saves a bus)', '(the same trip number, no block: a switching join, kept as joined it needs 1 bus and apart 2, 816 one and 830 one, counted with 2-minute turns)')],
}
for (L_, sn_), reps_ in TXT3.items():
    o_ = LINES[L_] if sn_ is None else next(x for x in LINES[L_]['sim'] if x['name'] == sn_)
    k_ = 'note' if sn_ is None else 'why'
    for a_, b_ in reps_:
        if not a_: o_[k_] += b_; continue
        assert a_ in o_[k_], (L_, sn_, a_); o_[k_] = o_[k_].replace(a_, b_, 1)
# Turns (coordinator ruling, 19 Dec 2026): a turn is at least 2 minutes unless the terminus is a loop the bus runs through or the IDS JMK
# feed (28 Sep, the same trips on 15 Dec) shows the real bus making it. These departures turned in 0-1 minutes with no such evidence
# (scratch fixer2/turns.md): they wait at least 2 minutes and the line's bus count follows (05_schedule).
TURN2 = [
 ('441', '441 Hrotovice', 1, 'Hrotovice, autobusové nádraží'),
 ('442', '442 Rouchovany', 1, 'Rouchovany'),
 ('810', '810', 1, 'Oleksovice, hostinec'),
 ('816', '816 + 831 Podhradí', 2, 'Podhradí nad Dyjí'),
 ('818', '818', 1, 'Šatov, obecní úřad'),
 ('820', '820 Jaroslavice', 1, 'Jaroslavice'),
 ('835802', 'MHD Znojmo 802', 1, 'Znojmo, Nemocnice')]
for L_, sn_, i_, fr_ in TURN2:
    g_ = next(x for x in LINES[L_]['sim'] if x['name'] == sn_)['legs'][i_]
    assert g_['fr'] == fr_ and not g_.get('untimed'), (L_, sn_, i_, g_['fr'])
    g_['lay'] = 2
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

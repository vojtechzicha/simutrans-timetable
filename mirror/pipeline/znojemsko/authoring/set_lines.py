"""The line designs of the Znojemsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand with the bus schedule method v4 (18 Dec 2026, timetable of Tue 15 Dec 2026), the same way as Svitavsko, Orlickoústecko
and Pardubicko, with the joined-lines rule of 18 Dec 2026; the reasoning is in method-check-2026-12-18.md. Stop names are found by
substring among the line's own stops, so a renamed stop stops the run. A trip is named by its number (sp); trip numbers are unique
within every line here (checked). Edit and rerun scripts/run.py.

22 Dec 2026: the every-480 lines with many rows and the one-bus lines are plain lines now (two rows, one pair of ends; go / go8, window DAY):
819, 820, 821, 812, 443, 432, 816, 830, 831, 440, 804, 807, then 164, 441, 450, 801, 802, 803 (thinner than the real lines) and the through buses of 108 + 158 and 164 + 446. Reasoning and counts in
method-check-2026-12-22.md. The other lines keep their values.
Thin places corrected (registers/JMK/2026-12-22/thin_audit.md; method-check-2026-12-22.md, last section): new lines 836, 158 Tavíkovice, 158 Hrušovany, 445 Kadov, 104 Hrušovany and
432 Petrovice; 432 every 120, 810 on to Miroslav, 817 every 90, three trips each way on 820 Jaroslavice, 811 back by Želetice, škola.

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
DAY = ['12:00', '20:00']
def go(fr, to, at, sp, **k):
    """a leg of a line simplified on 22 Dec 2026: the road and running time of one real trip (sp), a turn of at least 2 minutes before it"""
    k.setdefault('lay', 2); return leg(fr, to, at, sp=sp, **k)
def go8(L, fr, to, at, sp, **k):
    k.setdefault('lay', 2); return leg8(L, fr, to, at, sp=sp, **k)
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
 'Znojmo – Hradiště – Mašovice – Bezkov – Podmolí – Lukov – Horní Břečkov, Čížov, five buses each way: Znojmo 13:30, 14:30, 15:00, 17:00 and 19:00, Čížov 12:12, 14:12, 15:12, 16:12 and 18:12. '
 'Simplified: every hour and a half.',
 sim('817', 90, 'Every 90: Znojmo, nádraží 13:00, 14:30, 16:00, 17:30 and 19:00 – Mašovice – Bezkov – Lukov – Horní Břečkov, Čížov, 37 minutes; back 12:12, 13:42, 15:12, 16:42, 18:12 and 19:42, 38 minutes. 1 bus.',
     go(ZN, CI, '14:30', 53), go(CI, ZN, '15:12', 54), window=DAY))

CUR = '818'; SA = 'Šatov, obecní úřad'
line(CUR, [ZN, 'Havraníky', SA],
 'Hourly with one bus: Znojmo :00 (13:00 to 17:00), Šatov :21 (12:21 to 17:21); the 18:00 and 18:21 slots have no real bus (approximate). Some trips back go round Konice (24 or 32 minutes); '
 'the 19:00 to Šatov, železniční stanice through Popice is off the pattern (Popice has town line 809).',
 sim('818', 60, 'Znojmo – Konice – Havraníky – Hnanice – Šatov, 21 minutes out, back by the road of the 14:21 (32 minutes); the bus turns at Šatov in the same minute, as in the timetable.',
     leg(ZN, SA, 0), leg(SA, ZN, 21, sp=14, lay=0)))

CUR = '819'; CHV, FP = 'Chvalovice', 'Chvalovice, Hatě, FREEPORT'
line(CUR, [ZN, 'Vrbovec, stará zastávka', CHV, FP],
 'Znojmo – Vrbovec – Dyjákovičky – Chvalovice, about once an hour (Znojmo 12:20 to 19:00); every other bus goes on one stop further, to the FREEPORT shopping centre. '
 'Simplified: every bus runs to FREEPORT, once an hour; before 22 Dec this was one bus every 480 with 10 rows. The list of real departures from FREEPORT below is read at Chvalovice (:37) and moved 5 minutes earlier.',
 sim('819', 60, 'Znojmo :00 – Vrbovec – Dyjákovičky – Chvalovice – FREEPORT, 30 minutes; FREEPORT :32 back, 23 minutes. 1 bus.',
     go(ZN, FP, 0, 15, core_to=CHV), go(FP, ZN, None, 18, knot=CHV, knot_at=[37]), window=DAY))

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
PH_ = [S('Plenkovice, u hřiště'), S('Hluboké Mašůvky, rozcestí Plenkovice'), S(HM)]     # from Plenkovice, u rybníka on to Hluboké Mašůvky, as the 14:21 runs (4 minutes); the 14:59 back leaves out rozcestí
line(CUR, [ZN, 'Znojmo, Přímětice, Plenkovická', 'Kravsko, u kovárny', PL, HM],
 'Znojmo – Přímětice – Mramotice – Kravsko – Plenkovice (– Hluboké Mašůvky), about once an hour: Znojmo 12:01, 13:21 and 14:21 by Kasárna to Hluboké Mašůvky, 15:21, 16:21, 17:21 and 19:21 by Přímětice, Plenkovická to Plenkovice; '
 'back from Hluboké Mašůvky 12:39, 13:59 and 14:59, from Plenkovice 16:03 and 18:03. Both roads take the same time. Simplified: every hour to Hluboké Mašůvky, always by Přímětice, Plenkovická, from Znojmo also by Mramotice, u hřbitova, which have almost no '
 'other bus; Kasárna has 815 every hour. The list of real departures from Hluboké Mašůvky below is read at Plenkovice, u rybníka (:03) and moved 4 minutes earlier.',
 sim('825', 60, 'Znojmo :21 – Přímětice, Plenkovická – Mramotice – Kravsko – Plenkovice – Hluboké Mašůvky, hostinec, 33 minutes; back :59, at Plenkovice :03, 36 minutes. 2 buses.',
     leg(ZN, HM, 21, core_to=PL, stops=path(101) + PH_, rt=33, lay=2), leg(HM, ZN, knot=PL, knot_at=[3], knot_rt=4, stops=[S(HM), PH_[0]] + path(102), rt=36, lay=2), window=DAY))

CUR = '815'; MB = 'Moravské Budějovice, autobusové nádraží'
line(CUR, [ZN, 'Vranovská Ves, u lesa', 'Blanné', MB],
 'IDS JMK line 815 is run under two licences (728815 PSOTA, 795815 TRADO-BUS); no trip is in both. Hourly Moravské Budějovice :04 – Znojmo :52 and '
 'Znojmo :10 – Moravské Budějovice :58. Slots with no real bus (approximate): Moravské Budějovice 13:04, 17:04, Znojmo 18:10 (it ends at Blanné). Two buses. The short '
 'trips go by Kravsko and Kravsko, škola: Znojmo 12:15 and 13:45 to Blanné and 14:40 to Pavlice, Blanné 12:56 and 17:16 back. They are a line of their own, simplified to every two hours to Blanné and back. The 18:10 to Blanné and the '
 '15:51 from Pavlice run on the main road.',
 sim('815', 60, 'Znojmo – Žerůtky – Olbramkostel – Vranovská Ves – Pavlice – Blanné – Moravské Budějovice, 48 minutes each way.',
     leg(MB, ZN, 4), leg(ZN, MB, 10), window=['14:00', '16:00']),
 sim('815 Blanné', 120, 'Every 120: Znojmo 12:40, 14:40, 16:40 and 18:40 – Mramotice – Kravsko – Kravsko, škola – Žerůtky – Vranovská Ves – Pavlice – Blanné, 41 minutes; back 13:26, 15:26, 17:26 and 19:26 the same way, 42 minutes. '
     '1 bus.', go(ZN, 'Blanné', '14:40', 143, core_to='Kravsko, škola'), go('Blanné', ZN, '17:26', 144, via=['Kravsko, škola']), window=DAY))

CUR = '183102'; PR = 'Praha, ÚAN Florenc'
line(CUR, [ZN, 'Moravské Budějovice, autobusové nádraží', 'Jihlava, autobusové nádraží', PR],
 'Coach 102 Znojmo – Moravské Budějovice – Jihlava – Praha, run by RegioJet. Znojmo 6:30, 13:00 and 16:30 every day, 18:00 on Sunday; Praha 8:00, 12:00 and 18:00 every day, '
 '17:00 on Friday. Simplified: a coach every four hours each way.',
 sim('102', 240, 'Every 240: Znojmo, nádraží 8:30, 12:30 and 16:30 – Moravské Budějovice – Jihlava – Praha, ÚAN Florenc, 195 minutes; back 8:00, 12:00 and 16:00, 190 minutes. 2 coaches.',
     go(ZN, PR, '16:30', 8, lay=5), go(PR, ZN, '12:00', 3, lay=5), window=['8:00', '20:00']))

CUR = '814'; BI, PU = 'Biskupice-Pulkov, Biskupice', 'Biskupice-Pulkov, Pulkov'
line(CUR, [ZN, 'Hluboké Mašůvky, hostinec', 'Jevišovice, náměstí', 'Slatina, obecní úřad', BI, PU],
 'Znojmo hourly at :01 to Biskupice, Pulkov or Slatina. One bus runs every two hours from Znojmo at :01 in odd hours, exact, by Biskupice to Pulkov and back at :57 (the real 13:55; '
 'the real 15:01 and 17:01 turn at Biskupice, here all go on to Pulkov, so Biskupice is passed 2 minutes later than really). The bus of the even hours runs Znojmo 14:01 – Pulkov and back 15:25: its own line. '
 'The 16:01 and 19:01 end at Slatina and do not come back (buses going home); the 12:04 from Slatina is off the pattern.',
 sim('814', 120, 'Znojmo – Hluboké Mašůvky – Jevišovice – Slatina – Biskupice – Pulkov, 54 minutes out, 53 back.', leg(ZN, PU, '13:01', sp=25), leg(PU, ZN, '13:57', sp=30)),
 sim('814 Pulkov', 480, 'Znojmo 14:01 – Biskupice – Pulkov (55 minutes), back 15:25 (56 minutes). One bus; the eight-hour repeats are at night.',
     leg(ZN, PU, '14:01', sp=83), leg(PU, ZN, '15:25', sp=84), window=['13:30', '16:30']))

CUR = '108'; PO = 'Pohořelice, náměstí'; HOS_ = 'Hostěradice, náměstí'
line(CUR, [BR, PO, MIR, 'Lechovice, zámek', ZN],
 'Brno – Pohořelice – Miroslav, rozcestí – Znojmo, every 30 minutes in the afternoon: Brno :25 and :55 (12:25 to 17:55), Znojmo :12 and :42 '
 '(13:12 to 16:12), 75 minutes. After 16:12 Znojmo is hourly at :12, so its :42 slots (16:42 to 18:42, and 12:42 before the 30-minute pattern starts) have no real bus: approximate there. '
 'From Brno the 18:55 and 19:55 slots have no real bus to Znojmo: approximate (the real 18:55 runs to Hostěradice, on its own line below). The fast '
 'buses Brno – Znojmo without stops, 52 minutes, are 108 rychlík: eight real ones from Brno (12:55, 13:55, 14:25, 14:55, 15:25, 15:55, 16:25, 16:55) and one from Znojmo (15:42), here one every hour each way. The four short buses '
 'Brno – Miroslav, rozcestí run on as 158 (through buses): 13:40, 14:40 and 16:40 to the Miroslav bus station, 18:55 to Hostěradice. The 13:40 comes back round Kašenec, točna, so it has a line of its own. '
 'Simplified: before 22 Dec these through buses were one bus every 480 with 11 rows and a second one with 3 rows.',
 sim('108', 30, 'Brno, ÚAN Zvonařka – Pohořelice – Miroslav, rozcestí – Lechovice – Znojmo, every stop, 75 minutes out, 73 back.',
     leg(BR, ZN, 25, via=[PO]), leg(ZN, BR, 12, via=[PO]), window=['14:00', '16:00']),
 sim('108 rychlík', 60, 'Every 60, 2 buses: Brno :55 – Znojmo :47 without stops, 52 minutes, with the slow bus of the same minute as in reality; Znojmo :57 back, halfway between two slow buses.',
     leg(BR, ZN, 55, notvia=[PO, MIR]), leg(ZN, BR, 57, notvia=[PO, MIR]), window=['12:50', '17:00']),
 sim('108 + 158 Miroslav', 480, 'Through buses: Brno 14:40 and 16:40 – Miroslav, rozcestí, on as 158 to the Miroslav bus station, 53 minutes; back 15:45 and 17:47 as 158 straight to Miroslav, rozcestí (8 minutes) and on as 108 to Brno, '
     '53 minutes. The real 14:40 bus stays at Miroslav; here it goes back at 15:45. The number changes at Miroslav, rozcestí without a stop. 1 bus.',
     go(BR, MIR, ['14:40', '16:40'], 109, notvia=[ZN]), leg8('158', MIR, MI, sp=78, starts=True, note='the bus runs on as 158'),
     go8('158', MI, MIR, ['15:45', '17:47'], 81, starts=True), leg(MIR, BR, sp=112, notvia=[ZN], starts=True, note='the bus runs on as 108'), window=DAY),
 sim('108 + 158 Kašenec', 480, 'Through bus: Brno 13:40 – Miroslav, rozcestí, on as 158 to the Miroslav bus station, 53 minutes; back 14:48 as 158 round Kašenec, točna and on as 108 to Brno, 57 minutes. The number changes at '
     'Miroslav, rozcestí without a stop. 1 bus.',
     go(BR, MIR, '13:40', 131, notvia=[ZN]), leg8('158', MIR, MI, sp=82, starts=True, note='the bus runs on as 158'),
     go8('158', MI, MIR, '14:48', 83, starts=True), leg(MIR, BR, sp=134, notvia=[ZN], starts=True, note='the bus runs on as 108'), window=DAY),
 sim('108 + 158 Hostěradice', 480, 'Through bus: Brno 18:55 – Miroslav, rozcestí, on as 158 through Miroslav to Hostěradice 19:56, where it sleeps; back in the morning as 158 at 4:59 '
     'and on as 108 to Brno 6:00, typed as 20:59. The number changes at Miroslav, rozcestí without a stop. 1 bus.',
     go(BR, MIR, '18:55', 111, notvia=[ZN]), leg8('158', MIR, HOS_, sp=80, starts=True, note='the bus runs on as 158'),
     go8('158', HOS_, MIR, '20:59', 141, starts=True), leg(MIR, BR, sp=274, notvia=[ZN], starts=True, note='the bus runs on as 108'), window=DAY))

CUR = '158'; HD, BZ = 'Horní Dunajovice, obecní úřad', 'Břežany, u hostince'
HL_, KA_ = 'Hrušovany nad Jevišovkou, Lidická VÚPP', 'Miroslav, Kašenec, točna'
line(CUR, [HD, 'Hostěradice, náměstí', MI, 'Jiřice u Miroslavi', BZ, TA],
 'Horní Dunajovice – Hostěradice – Miroslav – Jiřice – Dolenice – Břežany, read at the Miroslav bus station: towards Břežany hourly at :32, '
 'towards Horní Dunajovice hourly at :18, typed as they run every eight hours: Miroslav 11:32, 13:32, 14:32, 15:32, 16:32, 17:32 towards '
 'Břežany and 12:18, 14:18, 15:18, 16:18, 17:18, 18:18 towards Horní Dunajovice (the 13:18 is the through bus to 443 below). Some buses run on beyond the two ends: to and from Tavíkovice, 158 Tavíkovice here, '
 'and to and from Hrušovany, Lidická, 158 Hrušovany here, which also stands for the short trips Miroslav – Dolenice and back. The Miroslav 13:18 to Tavíkovice runs on there as 443 at 14:14 to Moravský Krumlov '
 '(through bus): its own line, which then stays a 443 bus for the 15:42 back to '
 'Tavíkovice. The through buses with 108 are on the card of 108.',
 sim('158', 480, 'Horní Dunajovice – Miroslav (26 minutes) – Jiřice – Břežany (43 minutes); back 36 and 24 minutes. Timed at both ends, worked '
     'back from the Miroslav minutes.',
     leg(HD, BZ, knot=MI, knot_at=['11:32', '13:32', '14:32', '15:32', '16:32', '17:32'], sp=59),
     leg(BZ, HD, knot=MI, knot_at=['12:18', '14:18', '15:18', '16:18', '17:18', '18:18'], sp=124), window=['11:30', '18:30']),
 sim('158 + 443', 480, 'Through bus: Miroslav 13:18 – Horní Dunajovice – Višňové – Tavíkovice 14:10 (158), on as 443 at 14:14 to Moravský Krumlov, '
     'železniční stanice 15:10, back as 443 at 15:42 to Tavíkovice 16:29. No real trip takes it back to Miroslav, so it goes there without passengers, '
     '52 minutes as 158 runs that road. One bus.',
     leg(MI, TA, '13:18', sp=112), leg8('443', TA, MKZ, '14:14', sp=64), leg8('443', MKZ, TA, '15:42', sp=93), empty(TA, MI, 52), window=['13:00', '17:00']),
 sim('158 Tavíkovice', 480, 'Horní Dunajovice 12:44 and 15:44 – Višňové – Medlice – Přeskače – Tavíkovice, 28 minutes; back 13:37 and 16:14, 26 minutes. The 12:44 and 15:44 leave 2 minutes after the real buses, so that people can change from 158. '
     'The real 15:40 back leaves at 16:14, when the bus of the 15:44 has come. 1 bus.',
     go(HD, TA, ['12:44', '15:44'], 8, skip=['13:42']), go(TA, HD, ['13:37', '16:14'], 125), window=DAY),
 sim('158 Hrušovany', 480, 'Miroslav, autobusová stanice 13:02 and 15:02 – Kašenec, točna – Suchohrdly – Damnice – Jiřice – Dolenice – Břežany – Hrušovany, Lidická, 51 minutes; back 14:03 and 16:14 by Dolenice and Damnice, 34 minutes. '
     'The 14:03 is at Dolenice at 14:22, when the real short trip to Miroslav leaves; the 16:14 is exact. 1 bus.',
     leg(MI, HL_, ['13:02', '15:02'], core_to='Dolenice', via=[KA_], stops=path(213) + path(33)[path(33).index(S('Dolenice')) + 1:], rt=51, lay=2),
     go(HL_, MI, ['14:03', '16:14'], 144, notvia=['Jiřice u Miroslavi']), window=DAY))

CUR = '820'; HE = 'Hevlín, škola'; DY = 'Dyjákovice, škola'
line(CUR, [ZN, 'Jaroslavice', 'Hrádek, kulturní dům', DY, HE],
 'Znojmo :00 – Hevlín :50 (14:00 to 17:00 and 19:00), Hevlín :59 – Znojmo :50 (14:59 to 16:59; the 17:59 ends at Jaroslavice, and there is an 11:59). So the line runs every hour at the '
 'minutes the Hevlín buses keep; the short trip Znojmo 14:30 to Jaroslavice runs on its road. The short trips Znojmo 12:15 (to Hrádek), 13:30 (to Jaroslavice) and 14:15 (to Strachotice) go through Vrbovec and Načeratice, křižovatka, '
 'and Hrádek 13:26 and Jaroslavice 14:12 come back by Oleksovičky, u mostu; these stops of 820 have no other bus: their own line. Three more buses to and from Hevlín are 821 buses running on as 820 at Dyjákovice (through buses, card of 821). '
 'Simplified: before 22 Dec this was two one-bus lines every 480 (820 with 4 rows and 820 B with 4).',
 sim('820', 60, 'Znojmo :00 – Načeratice – Strachotice – Jaroslavice – Hrádek – Dyjákovice – Hevlín, 50 minutes; Hevlín :59 back by Hrádek, škola, 51 minutes. 2 buses.',
     go(ZN, HE, 0, 45), go(HE, ZN, 59, 46, core_to='Jaroslavice'), window=DAY),
 sim('820 Jaroslavice', 480, 'Znojmo 12:15, 13:30 and 14:15 – Vrbovec, Jednota – Načeratice, křižovatka – Strachotice – Oleksovičky, u mostu – Jaroslavice, 41 minutes; back 13:32, 14:13 and 14:58, 36 minutes. '
     'The 13:32 is the real bus from Hrádek 13:26; the 14:13 is the real 14:12, a minute later. 2 buses.',
     go(ZN, 'Jaroslavice', ['12:15', '13:30', '14:15'], 5, via=['Znojmo, Načeratice, křižovatka'], core_to='Strachotice, Micmanice'), go('Jaroslavice', ZN, ['13:32', '14:13', '14:58'], 8, via=['Slup, Oleksovičky, u mostu']), window=DAY))

CUR = '821'; VK = 'Velký Karlov'
line(CUR, [ZN, 'Tasovice, u prodejen', 'Hrádek, kulturní dům', DY, VK],
 'Znojmo – Tasovice – Hodonice – Hrádek – Dyjákovice – Velký Karlov: Znojmo 12:30, 15:10, 16:10, 17:10 and 19:10, back 12:30, 13:38, 16:00, 17:38 and 20:00. One trip turns at Valtrovice, '
 'Formosa and one goes on to Božice, železniční stanice, each stop with no other bus: a line each. The 13:38 from Velký Karlov is the only afternoon bus from Křídlůvky to Znojmo: a line of its own, with the 12:30 out. Two buses from Znojmo run on at Dyjákovice as 820 to Hevlín (through buses): the '
 '13:04 comes back from Hevlín as 820 and on as 821 to Velký Karlov, then 16:00 to Znojmo; the 14:44 stays at Hevlín. '
 'Simplified: the other trips to Velký Karlov run every hour and a half; before 22 Dec 821 and 821 + 820 Hevlín were one bus each every 480 with 6 and 5 rows.',
 sim('821', 90, 'Every 90: Znojmo 12:45, 14:15, 15:45, 17:15 and 18:45 – Velký Karlov, 39 minutes; back 12:03, 13:33, 15:03, 16:33, 18:03 and 19:33, 40 minutes. 1 bus.',
     go(ZN, VK, '12:45', 11, notvia=['Božice, škola']), go(VK, ZN, '13:33', 18), window=DAY),
 sim('821 Křídlůvky', 480, 'Znojmo 12:30 – Tasovice, škola – Hodonice – Hrádek – Velký Karlov, 42 minutes; back 13:38 by Hrádek, škola, Křídlůvky and Tasovice, škola, 48 minutes. 1 bus.',
     go(ZN, VK, '12:30', 63), go(VK, ZN, '13:38', 64), window=DAY),
 sim('821 Valtrovice', 480, 'Znojmo 13:45 – Tasovice – Hodonice – Valtrovice, Formosa, 31 minutes; back 14:22, 31 minutes. 1 bus.',
     go(ZN, 'Valtrovice, Formosa', '13:45', 83), go('Valtrovice, Formosa', ZN, '14:22', 86), window=DAY),
 sim('821 Božice', 480, 'Znojmo 14:07 – Velký Karlov – Božice, železniční stanice – Božice, škola (50 minutes), back 15:10 (50 minutes). One bus.',
     leg(ZN, 'Božice, škola', '14:07', sp=21), leg('Božice, škola', ZN, '15:10', sp=28), window=['14:00', '16:30']),
 sim('821 + 820 Velký Karlov', 480, 'Through buses: Znojmo 13:04 (821) – Dyjákovice, on as 820 to Hevlín 13:50; Hevlín 13:54 (820) – Dyjákovice, on as '
     '821 to Velký Karlov 14:05; Velký Karlov 16:00 – Znojmo (821). The number changes at Dyjákovice without a stop. One bus.',
     leg(ZN, DY, '13:04', sp=15), leg8('820', DY, HE, sp=81, starts=True, note='the bus runs on as 820'),
     leg8('820', HE, DY, '13:54', sp=82), leg(DY, VK, sp=19, starts=True, note='the bus runs on as 821'), leg(VK, ZN, '16:00', sp=30), window=['13:00', '17:00']),
 sim('821 + 820 Hevlín', 480, 'Through bus: Znojmo 14:44 – Dyjákovice (821), on as 820 to Hevlín 15:30; the number changes at Dyjákovice without a stop. No real trip takes this bus back, so it goes '
     'to Znojmo without passengers, 49 minutes as 820 runs that road. 1 bus.',
     go(ZN, DY, '14:44', 65), leg8('820', DY, HE, sp=121, starts=True, note='the bus runs on as 820'), empty(HE, ZN, 49), window=['14:00', '16:30']))

CUR = '811'; TS, VI = 'Trstěnice', 'Višňové, náměstí'
line(CUR, [ZN, 'Tvořihráz, obecní úřad', 'Horní Dunajovice, obecní úřad', VI, TS],
 'Znojmo – Tvořihráz – Horní Dunajovice – Višňové – Trstěnice. Slots with no real bus (approximate): Znojmo 12:58, 13:58 (the real 13:51), 17:58, Trstěnice 12:59, Moravský Krumlov 12:30, 13:30 (the real 12:55), 17:30, 18:30 (the real 18:55). Every 811 that reaches Trstěnice runs on as 444 to Moravský Krumlov '
 '(through buses, IDS JMK blocks: 14:56, 15:56/15:59, 16:56/16:59, 17:56/17:59), and the 444 from Moravský Krumlov at 15:30 runs on at Višňové '
 'as 811 to Znojmo (16:02/16:03). So 811 and 444 are one Simutrans line, hourly round Znojmo :58 – Trstěnice – Moravský Krumlov :30 – Višňové '
 '– Znojmo. Real: Znojmo 14:58, 15:58, 16:58, 18:58; Moravský Krumlov 14:30, 15:30, 16:30, 18:55; Višňové 15:03, 16:03, 17:13. Approximate: the '
 '444 14:30 and 16:30 reach Višňové at 15:02 and 17:02 and the 811 leaves there at 15:03 and 17:13; no block joins them (only the 16:02/16:03 '
 'has one), so these two turns are the line\'s, not known from the timetable. Before 14:00 the same buses turn at Višňové (Znojmo 11:58, '
 '13:04; Višňové 13:33): off the pattern. Those two from Znojmo go by Žerotice, Kyjovická and Kyjovice, four minutes longer; both stops have 835 every hour. From Višňové the 13:33 and the 15:03 go by Želetice, škola; here all do.',
 sim('811 + 444', 60, 'Znojmo – Višňové – Trstěnice (811, 58 minutes), on as 444 Trstěnice – Vémyslice – Moravský Krumlov (27 minutes); Moravský Krumlov – '
     'Vémyslice – Trstěnice – Višňové (444, 32 minutes), on as 811 by Želetice, škola to Znojmo (46 minutes). The number changes at Trstěnice (3 minutes, timed) and at '
     'Višňové (1 minute, no time). The leg from Trstěnice is read at Vémyslice, where the 16:59 ends. From Trstěnice the line takes the road of the 15:59 and 17:59 through Rybníky; the 14:56 goes through '
     'Dobelice, obecní úřad and Petrovice instead (coverage list). Three buses; the line needs no more buses than the two lines apart would.',
     leg(ZN, TS, 58, core_to=VI, sp=9), leg8('444', TS, MK, 59, core_to='Vémyslice, u kostela', sp=10), leg8('444', MK, VI, 30, sp=7), leg(VI, ZN, sp=8, note='the bus runs on as 811')))

CUR = '444'
line(CUR, [MK, 'Vémyslice, u kostela', TS, VI], 'On the card of 811. The 444 trips from Trstěnice are 811 buses running on (IDS JMK blocks), and '
 'the 15:30 from Moravský Krumlov runs on at Višňové as 811 16:03 (block). The 14:30 and 16:30 from Moravský Krumlov end at Višňové; the line '
 'takes them on as 811 at 15:03 and 17:13 with no evidence (approximate). The 12:20 and 13:50 start at Višňové, škola, not from 811: off the '
 'pattern.')

CUR = '812'; TA = 'Tavíkovice, hostinec'; HKO = 'Horní Kounice'
line(CUR, [ZN, 'Plaveč', 'Mikulovice, náměstí', 'Běhařovice, obecní úřad', TA, 'Rouchovany'],
 'Znojmo – Plaveč – Mikulovice – Běhařovice – Tavíkovice, about hourly at uneven minutes: Znojmo 13:01, 13:41 (only to Plaveč), 14:21 (on to Rouchovany), 15:21, 16:21 and 18:21, back '
 '13:00, 14:50, 15:36 (from Rouchovany), 16:45 and 18:42 (only to Mikulovice). Three buses from Znojmo run on at Tavíkovice as 443 (through buses): the 15:21 (by Němčičky) and 18:21 to Horní Kounice, where they sleep, and the 11:17 to '
 'Moravský Krumlov. Some trips go by Stupešice and Ratišovice, some by Křepice; the line takes the road of the 13:01 out, by all three. Off the pattern: Rouchovany 19:24 to Tavíkovice. '
 'Simplified: the trips that turn at Tavíkovice run every two hours; before 22 Dec 812 and its through buses were four one-bus lines every 480 with 4 or 5 rows each.',
 sim('812', 120, 'Every 120: Znojmo 13:41, 15:41, 17:41 and 19:41 – Křepice – Stupešice – Tavíkovice, 61 minutes; back 12:45, 14:45, 16:45 and 18:45 by Křepice, 54 minutes. 1 bus.',
     go(ZN, TA, '13:41', 71, core_to='Plaveč'), go(TA, ZN, '14:45', 74, core_to='Mikulovice, škola'), window=DAY),
 sim('812 Rouchovany', 480, 'Znojmo 14:21 – Tavíkovice – Rouchovany, Šemíkovice – Rouchovany (72 minutes), back 15:36 (69 minutes): Šemíkovice has no other bus. One bus.',
     leg(ZN, 'Rouchovany', '14:21', sp=5), leg('Rouchovany', ZN, '15:36', sp=6), window=['14:00', '17:00']),
 sim('812 + 443', 480, 'Through bus: Znojmo 11:17 – Tavíkovice 12:18 (812), on as 443 at 12:24 to Moravský Krumlov, železniční stanice 13:10. No real trip takes it back to Znojmo, so it goes '
     'there without passengers, 58 minutes by the direct road. The 19:17 from Znojmo, eight hours later, has no real bus. 1 bus.',
     go(ZN, TA, '11:17', 29), go8('443', TA, MKZ, '12:24', 92), empty(MKZ, ZN, 58), window=['11:00', '14:30']),
 sim('812 + 443 Horní Kounice', 480, 'Through bus: Znojmo 18:21 – Tavíkovice 19:15 (812), on as 443 at 19:16 to Horní Kounice 19:27, where it sleeps; back in the morning as 443 at 5:18, on at Tavíkovice as 812 to Znojmo 6:24, typed as '
     '21:18. 1 bus.',
     go(ZN, TA, '18:21', 31), go8('443', TA, HKO, '19:16', 94, lay=1), go8('443', HKO, TA, '21:18', 91), leg(TA, ZN, sp=22, starts=True, note='the bus runs on as 812'), window=DAY),
 sim('812 + 443 Němčičky', 480, 'Through bus: Znojmo 15:21 – Němčičky – Tavíkovice 16:18 (812), on as 443 at 16:24 to Horní Kounice 16:35, where it sleeps; back in the morning as 443 at 3:53, on at Tavíkovice as 812 by Stupešice and '
     'Němčičky to Znojmo 5:05, typed as 19:53. 1 bus.',
     go(ZN, TA, '15:21', 41), go8('443', TA, HKO, '16:24', 112), go8('443', HKO, TA, '19:53', 111), leg(TA, ZN, sp=42, starts=True, note='the bus runs on as 812'), window=DAY))

CUR = '432'; IV, HOS = 'Ivančice, náměstí', 'Hostěradice, náměstí'
line(CUR, [IV, MK, HOS, 'Prosiměřice, u bufetu', ZN],
 'Two kinds of trip. Long: Ivančice :38 – Moravský Krumlov – Hostěradice – Znojmo (12:38 to 17:38) and Znojmo :56 – Ivančice (12:56 to 16:56 and 18:56). Short: Ivančice – Moravský Krumlov, '
 'Ivančice 12:58 to 16:58, 18:18 and 19:48, Moravský Krumlov 12:49, 13:29 to 16:29 and 18:49. The 16:38 from Ivančice runs on at Hostěradice as 810 to Znojmo (through bus). The 12:58 is the '
 '406 bus from Brno, Nemocnice Bohunice 12:19 running on at Ivančice (through bus); that 406 trip has a line of its own on the Brno-venkov page, 406 12:19. '
 'Towards Znojmo the 13:38 and 14:38 go through Kadov, the 12:38 and the later ones through Petrovice; from Znojmo all go through Petrovice. '
 'Simplified: two lines every two hours, one on each road, together a bus every hour at the real minutes; the short trips run every hour.',
 sim('432', 120, 'Every 120, by Kadov: Ivančice 12:38, 14:38, 16:38 and 18:38 – Moravský Krumlov – Kadov – Hostěradice – Prosiměřice – Suchohrdly – Znojmo, 75 minutes; Znojmo 13:56, 15:56, 17:56 and 19:56 back by Petrovice, 76 minutes. 2 buses.',
     go(IV, ZN, '14:38', 93, core_to=HOS, via=[MK]), go(ZN, IV, '15:56', 16, via=[MK]), window=DAY),
 sim('432 Petrovice', 120, 'Every 120, by Petrovice both ways: Ivančice 13:38, 15:38, 17:38 and 19:38 – Moravský Krumlov – Petrovice – Hostěradice – Prosiměřice – Suchohrdly – Znojmo, 75 minutes; Znojmo 12:56, 14:56, 16:56 and 18:56 back, 76 minutes. 2 buses.',
     go(IV, ZN, '15:38', 111, core_to=HOS, via=[MK]), go(ZN, IV, '14:56', 16, via=[MK]), window=DAY),
 sim('432 Moravský Krumlov', 60, 'Ivančice :58 – Budkovice – Rokytná – Moravský Krumlov, 23 minutes; back :29, 24 minutes. 1 bus.',
     go(IV, MK, 58, 17, notvia=[ZN, HOS]), go(MK, IV, 29, 14, notvia=[ZN, HOS]), window=DAY),
 sim('432 + 810', 480, 'Through bus: Ivančice 16:38 – Moravský Krumlov – Hostěradice 17:24 (432), on as 810 at 17:26 to Znojmo 18:08; back at 18:56 as 432 to Ivančice 20:12. 1 bus.',
     go(IV, HOS, '16:38', 49, only=['16:38']), go8('810', HOS, ZN, '17:26', 94, only=['17:26']), go(ZN, IV, '18:56', 16, only=['18:56']), window=DAY))

CUR = '810'; OL = 'Oleksovice, hostinec'
line(CUR, [ZN, 'Prosiměřice, hostinec', 'Vítonice', OL, HOS, MI],
 'Znojmo – Bantice – Stošíkovice na Louce – Prosiměřice – Vítonice – Oleksovice – Hostěradice, about once an hour: Znojmo 12:42, 13:42, 14:52, 15:12, 16:42, 17:32 and 19:37; back from Oleksovice 13:28 and 14:18, from Vítonice 15:26 and '
 'from Hostěradice 17:26 (the through bus of 432, on the card of 432) and 20:28. The 14:52 ends at Vítonice, the 12:42 and 13:42 at Oleksovice; the 16:42 and 19:37 run to Hostěradice, the 15:12 and 17:32 on to Miroslav. '
 'Simplified: every hour all the way to Miroslav and back. The list of real departures from Miroslav below is read at Vítonice (:10) and moved 26 minutes earlier.',
 sim('810', 60, 'Znojmo :42 – Bantice – Stošíkovice na Louce – Prosiměřice – Vítonice – Oleksovice – Hostěradice – Miroslav, autobusová stanice, 54 minutes; back :44, at Hostěradice :52 and Oleksovice :02, 55 minutes. 2 buses.',
     go(ZN, MI, 42, 43, core_to='Vítonice'), leg(MI, ZN, knot='Vítonice', knot_at=[10], knot_rt=26, stops=path(2)[:path(2).index(S(OL))] + path(114), rt=55, lay=2), window=DAY))

# ------------------------------------------------------------------------------------------------ Vranov nad Dyjí: 816, 830, 831
CUR = '816'; VT, LE = 'Vratěnín', 'Lesná, penzion'; UH, ST = 'Uherčice, u parku', 'Štítary, obecní úřad'
line(CUR, [ZN, 'Citonice', LE, VR, 'Uherčice, u parku', VT],
 'Znojmo – Lesná – Vranov nad Dyjí – Uherčice – Vratěnín. The Znojmo – Lesná – Vranov road has a bus about every hour each way: from Znojmo '
 '12:02, 13:02, 13:32, 14:02, 14:32, 15:02, 16:02, 17:02, 18:02 and 19:02, back through Vranov 12:15, 13:15, 14:12, 15:15, 16:15, 17:15, '
 '18:15 and 20:15. Its trips are typed by where they go: Vratěnín, Vranov, and the through buses that go on as 830 or 831 (Dešná, Podhradí and Šumná here, Bítov on the card of 830, '
 'Uherčice on the card of 831). The buses of 13:02, 14:02 and 16:02 leave Vranov later as 831 or 830; everyone changes there, so those trips are on the cards of 830 and 831. '
 'Simplified: the trips that turn at Vranov run every hour and a half; before 22 Dec Vratěnín was two one-bus lines, and two buses that changed number at Vranov had 5 and 7 rows every 480.',
 sim('816 Vratěnín', 480, 'Znojmo 13:32, 15:02 and 17:02 – Lesná – Vranov – Uherčice – Vratěnín, 78 minutes; back 15:28, 17:28 and 19:28 (the morning\'s 11:28), 80 minutes. The 19:02 to Vratěnín is typed by '
     '816 + 830 Dešná, eight hours after its 11:02. 2 buses.',
     go(ZN, VT, ['13:32', '15:02', '17:02'], 107), go(VT, ZN, ['11:28', '15:28', '17:28'], 106), window=DAY),
 sim('816 Vranov', 90, 'Every 90: Znojmo 13:02, 14:32, 16:02, 17:32 and 19:02 – Citonice – Lesná – Onšov, obecní úřad – Vranov, 34 minutes; back 12:25, 13:55, 15:25, 16:55, 18:25 and 19:55, 33 minutes. 1 bus.',
     go(ZN, VR, '13:02', 175), go(VR, ZN, '15:25', 176), window=DAY),
 sim('816 + 830 Dešná', 480, 'Through buses: Znojmo 11:02 – Vratěnín 12:20 (816), on at 12:40 as 830 to Dešná; Dešná 13:07 – Vratěnín 13:28 (830), on as '
     '816 to Znojmo 14:48 without a stop at Vratěnín. One bus.',
     leg(ZN, VT, '11:02', sp=143), leg8('830', VT, 'Dešná', '12:40', sp=143), leg8('830', 'Dešná', VT, '13:07', sp=144),
     leg(VT, ZN, sp=144, starts=True, note='the bus runs on as 816'), window=['11:00', '15:00']),
 sim('816 + 831 Podhradí', 480, 'Through buses: Znojmo 12:02 – Vranov 12:34 (816), on as 831 to Podhradí nad Dyjí 12:53 and back to Vranov 13:14, '
     'on as 816 to Znojmo 13:48. The number changes at Vranov in one minute. One bus.',
     leg(ZN, VR, '12:02', sp=9), leg8('831', VR, 'Podhradí nad Dyjí', sp=9, starts=True, note='the bus runs on as 831'),
     leg8('831', 'Podhradí nad Dyjí', VR, '12:53', sp=10, lay=0), leg(VR, ZN, sp=10, starts=True, note='the bus runs on as 816'), window=['12:00', '14:00']),
 sim('816 + 830 Šumná', 480, 'Through buses: Znojmo 13:55 – Lesná 14:24 (816), on as 830 to Šumná 14:32; Šumná 14:51 – Lesná (830), on as 816 to '
     'Znojmo 15:30. The number changes at Lesná in one minute. 1 bus.',
     go(ZN, LE, '13:55', 95), leg8('830', LE, 'Šumná, obecní úřad', sp=95, starts=True, note='the bus runs on as 830'),
     go8('830', 'Šumná, obecní úřad', LE, '14:51', 96), leg(LE, ZN, sp=96, starts=True, note='the bus runs on as 816'), window=['13:30', '16:00']))

CUR = '830'; LU, ST, BT = 'Lubnice, škola', 'Štítary, obecní úřad', 'Bítov, náměstí'
line(CUR, [LE, 'Šumná, obecní úřad', ST, BT, LU],
 'Lesná – Šumná – Štítary – Bítov – Lubnice, from Lesná at :25 to meet 816 there, about once an hour: 12:25, 14:25 and 17:25 to Lubnice, 15:25 and 19:25 to Bítov, 13:25 and 16:25 to '
 'Štítary; back from Lubnice 13:21, 15:31 and 19:12, from Bítov 12:53 and 17:53, from Štítary 13:43 and 15:13. Zblovice has the 13:21 from Lubnice and the 15:25 from Lesná (830 + 816). One bus runs as 816 between Lesná and Znojmo in the middle of its afternoon '
 '(through both ways): its own Simutrans line. The through buses to Šumná and Dešná are on the card of 816. '
 'Simplified: 830 runs every hour to Lubnice, so the short trips have their minutes too, and always comes back by Zblovice, as the 13:21 does; before 22 Dec it had two trips each way every 480, and the Štítary trips were on a bus of 816 with 5 rows. The list of real departures from Lubnice below is read at Štítary (:12) and moved 52 minutes earlier.',
 sim('830', 60, 'Lesná :25 – Šumná – Štítary – Bítov – Lubnice, 50 minutes; Lubnice :20 back by Zblovice, at Štítary :12, 63 minutes. 2 buses.',
     go(LE, LU, 25, 15, core_to=ST, via=['Šumná, obecní úřad']), go(LU, LE, None, 12, knot=ST, knot_at=[12], knot_rt=52), window=DAY),
 sim('830 + 816', 480, 'One bus, as it runs: Lesná 13:25 – Štítary (830), 13:43 – Lesná, on as 816 to Znojmo 14:30; Znojmo 14:55 (816) – Lesná, on as 830 '
     'through Zblovice to Bítov 16:09; Bítov 17:53 – Lesná 18:24 (830). The number changes at Lesná in one minute.',
     leg(LE, ST, '13:25', sp=13, only=['13:25']), leg(ST, LE, '13:43', sp=92), leg8('816', LE, ZN, sp=92, starts=True, note='the bus runs on as 816'),
     leg8('816', ZN, LE, '14:55', sp=93), leg(LE, BT, sp=93, starts=True, note='the bus runs on as 830'), leg(BT, LE, '17:53', sp=14),
     window=['13:00', '18:30']))

CUR = '831'; UH = 'Uherčice, u parku'
line(CUR, [VR, 'Podhradí nad Dyjí', UH],
 'Vranov nad Dyjí – Podhradí – Uherčice: Vranov 12:35 (to Podhradí), 14:05, 15:35, 17:35 and 19:35; Uherčice 14:42 and 16:42, Podhradí 12:53. '
 'The 16:42 from Uherčice runs on at Vranov as 816 to Znojmo (through bus): its own Simutrans line. The 12:35 and 12:53 are a through bus from and to Znojmo, on the card of 816. '
 'Two of the evening buses stay at Uherčice and go back in the morning. '
 'Simplified: before 22 Dec this was one bus every 480 with 6 rows, and the 17:35 was on a bus of 816.',
 sim('831', 480, 'Vranov 14:05, 15:35 and 17:35 – Podhradí – Uherčice, 31 minutes; back 14:42, 16:12 and 20:02 (the morning\'s 4:02), 32 minutes. The 16:12 has no real bus: the real one waits '
     'for the 16:42, which is on 831 + 816. 1 bus.',
     go(VR, UH, ['14:05', '15:35', '17:35'], 11), go(UH, VR, ['14:42', '16:12', '20:02'], 12), window=DAY),
 sim('831 + 816', 480, 'Through bus: Uherčice 16:42 – Vranov 17:14 (831), on as 816 to Znojmo 17:48; back at 18:02 as 816 to Vranov 18:34, and at 19:35 as 831 to Uherčice 20:06, where it sleeps. '
     '1 bus.',
     go(UH, VR, '16:42', 14), leg8('816', VR, ZN, sp=14, starts=True, note='the bus runs on as 816'), go8('816', ZN, VR, '18:02', 17), go(VR, UH, '19:35', 17), window=DAY))

# ------------------------------------------------------------------------------------------------ Moravský Krumlov, Miroslav, Pohořelice
CUR = '443'; HK = 'Horní Kounice'
line(CUR, [MKZ, MK, 'Vémyslice, u kostela', HK, TA],
 'Moravský Krumlov, železniční stanice – Vémyslice – Horní Kounice – Tavíkovice: Moravský Krumlov :42 (12:42 to 15:42, 17:42 and 19:42), Tavíkovice 12:24, '
 '13:14, 14:14, 15:24, 17:24 and 18:24, and 16:24 and 19:16 to Horní Kounice only. Four of them are buses that come from 812 or 158 at Tavíkovice (through buses), on the cards of 812 and '
 '158: Tavíkovice 12:24, 14:14 (back 15:42), 16:24 and 19:16. '
 'Simplified: the other trips run every hour and a half; before 22 Dec they were typed one by one every 480, two of them on a 812 bus with 5 rows.',
 sim('443', 90, 'Every 90: Moravský Krumlov, železniční stanice 12:12, 13:42, 15:12, 16:42, 18:12 and 19:42 – Vémyslice – Horní Kounice – Tavíkovice, 49 minutes; back 12:34, 14:04, 15:34, 17:04 and 18:34, 46 minutes. 2 buses.',
     go(MKZ, TA, '13:42', 51), go(TA, MKZ, '15:34', 8), window=DAY))

CUR = '441'; DO, EDU, HR = 'Dukovany, obec', 'Dukovany, EDU', 'Hrotovice, autobusové nádraží'
line(CUR, [MKZ, MK, 'Jamolice, restaurace', DO, EDU, HR],
 'Moravský Krumlov, železniční stanice at :42 (13:42 to 16:42, 18:42 and 19:42) through Jamolice to Dukovany: 14:42 and 16:42 on to the power station (EDU, back 15:38 and 17:38), 15:42 and '
 '18:42 on through the power station to Slavětice and Hrotovice (back 16:28 and 19:28), 13:42 and 19:42 only to the village (back 12:43 and 14:15). '
 'Simplified: one line every hour, all the way to Hrotovice; before 22 Dec there were two lines every 480 with four trips each way for the six real ones. The list of real departures from Hrotovice below is read at Dukovany, obec (:45) and moved 15 minutes earlier.',
 sim('441', 60, 'Moravský Krumlov, železniční stanice :42 – Jamolice – Dukovany – Dukovany, EDU – Slavětice – Hrotovice, 46 minutes; back :30, at the power station :40, 44 minutes. 2 buses.',
     go(MKZ, HR, 42, 53, core_to=DO), go(HR, MKZ, None, 54, knot=DO, knot_at=[45], knot_rt=15), window=DAY))

CUR = '442'; RO = 'Rouchovany'
line(CUR, [MKZ, MK, 'Dobřínsko', 'Rešice, restaurace', RO, HR],
 'Moravský Krumlov – Dobřínsko – Dolní Dubňany – Horní Dubňany – Rešice – Rouchovany (– Hrotovice), about once an hour: from Moravský Krumlov, autobusové nádraží 13:50, 14:30, 14:50, 15:50, 16:50 and 18:50, most of them to '
 'Rouchovany, the 14:50 on to Hrotovice, the 15:50 only to Rešice; back from Hrotovice 13:10 and 16:10, from Rouchovany 14:24 and 15:12. Simplified: every hour, all the way to Hrotovice. The lists of real departures below are read at autobusové nádraží (:50, moved 8 minutes earlier) and at Rouchovany (:54, moved 9 minutes earlier).',
 sim('442', 60, 'Moravský Krumlov, železniční stanice :42 – autobusové nádraží :50 – Dobřínsko – Dolní Dubňany – Horní Dubňany – Rešice – Rouchovany – Hrotovice, 54 minutes; back :45, at Rouchovany :54, 54 minutes. 2 buses.',
     go(MKZ, HR, None, 51, knot=MK, knot_at=[50], knot_rt=8, core_to='Rešice, restaurace'), go(HR, MKZ, None, 56, knot=RO, knot_at=[54], knot_rt=9), window=DAY))

CUR = '440'; RA, PZ = 'Moravský Krumlov, Rakšice, restaurace', 'Moravský Krumlov, průmyslová zóna'
line(CUR, [MKZ, MK, RA, PZ],
 'Town line Moravský Krumlov, one bus (ADOSA). In the afternoon it runs a loop from the railway station through the bus station and Rakšice and back: 15:12, 16:12, 16:42, 17:12 and 17:42. '
 'Before that it goes to the industrial zone: Rakšice 13:14, back 14:09. The last bus runs to Rakšice at 18:12 and comes back at 19:49 through the centre. '
 'Simplified: before 22 Dec its whole afternoon was one line every 480 with 8 rows.',
 sim('MHD Moravský Krumlov', 480, 'Railway station 15:12, 16:12, 16:42, 17:12, 17:42 and 19:42 – bus station – Rakšice – railway station, a loop of 27 minutes. The 19:42 stands for the last bus back from '
     'Rakšice: the real one leaves there at 19:49 through the centre, this one at 20:01 straight to the station; both are there at 20:09. 1 bus.',
     go(MKZ, MKZ, ['15:12', '16:12', '16:42', '17:12', '17:42', '19:42'], 27), window=DAY),
 sim('MHD Moravský Krumlov průmyslová zóna', 480, 'Rakšice 13:14 – bus station – railway station – industrial zone, 24 minutes; industrial zone 14:09 – railway station – Rakšice – railway station, 30 minutes; railway '
     'station 18:12 – Rakšice, 19 minutes. 1 bus.',
     go(RA, PZ, '13:14', 24), go(PZ, MKZ, '14:09', 25), go(MKZ, RA, '18:12', 37), window=DAY))

CUR = '445'
line(CUR, [MK, 'Petrovice', 'Miroslavské Knínice', MI],
 'Hourly Moravský Krumlov :57 – Miroslav :26 and Miroslav :27 – Moravský Krumlov :55, one bus that turns at Miroslav in one minute. The 12:57 slot has '
 'no real bus (11:57 and 13:07 instead). Moravský Krumlov '
 'has no 14:57 (15:07 instead) and Miroslav no 14:27 (13:57, 14:37 instead): those two slots are approximate. A second bus in the early afternoon '
 '(Moravský Krumlov 13:07, 15:07, Miroslav 13:57, 14:37) is off the pattern, so from Miroslav to Moravský Krumlov there is one bus fewer than in reality. The trips Miroslav – Kadov and back have their own line.',
 sim('445', 60, 'Moravský Krumlov – Petrovice – Lesonice – Miroslavské Knínice – Miroslav, 29 minutes out, 28 back. One bus.', leg(MK, MI, 57, sp=87), leg(MI, MK, 27, sp=84), window=['15:30', '17:30']),
 sim('445 Kadov', 480, 'Miroslav, autobusová stanice 14:37 and 15:37 – Kadov, 9 minutes; back 14:48 and 15:48, 8 minutes. The other two each way are the real morning trips, Miroslav 8:37 and 10:37 and Kadov 8:48 and 10:48, '
     'which also run eight hours later. 1 bus.', go(MI, 'Kadov', ['8:37', '10:37', '14:37', '15:37'], 86), go('Kadov', MI, ['8:48', '10:48', '14:48', '15:48'], 85), window=DAY))

CUR = '450'; JI = 'Jiřice u Miroslavi'
line(CUR, [MI, 'Olbramovice, restaurace', 'Branišovice, pošta', JI],
 'Miroslav – Našiměřice – Olbramovice – Branišovice – Jiřice: Miroslav 12:10, 13:10, 14:46, 15:46, 16:46 and 18:46, Jiřice 12:01, 13:01, 14:06, 15:36 and 17:36. '
 'Simplified: every hour and a half; before 22 Dec three trips each way were typed every 480 for the five and six real ones.',
 sim('450', 90, 'Every 90: Miroslav 12:16, 13:46, 15:16, 16:46, 18:16 and 19:46 – Jiřice u Miroslavi, 39 minutes; back 13:05, 14:35, 16:05, 17:35 and 19:05, 39 minutes. 1 bus.',
     go(MI, JI, '16:46', 51), go(JI, MI, '17:35', 10), window=DAY))

CUR = '104'; HE4 = 'Hevlín, škola'; HLE = 'Hrušovany nad Jevišovkou, lékárna'
line(CUR, [BR, PO, 'Vlasatice, obecní úřad', 'Hrušovany nad Jevišovkou, Lidická VÚPP', HE4],
 'Brno – Pohořelice – Vlasatice – Hrušovany – Hevlín (the timetable ends at Hevlín; the IDS JMK trips to Laa an der Thaya are not in it). '
 'Hourly Brno :10 – Hevlín :43 and Hevlín :07 – Brno :40, exact 13:10 to 17:10 and 14:07 to 16:07. Four buses. Slots with no real bus (approximate): Hevlín 13:07, 17:07, 18:07 and Brno 18:10 (the real 18:15). From 16:59 the Hevlín buses '
 'run only to Pohořelice (:59, bus going home there), and the 17:10 and 18:15 from Brno stay at Hevlín: off the pattern, with the Pohořelice – Hevlín 13:00. The short trips Pohořelice – Hrušovany 12:00, Brno – Hrušovany 14:40 and Hrušovany – Brno 13:10 have their own line; '
 'the Hrušovany – Pohořelice 13:41 has the hourly bus 4 minutes before it.',
 sim('104', 60, 'Brno, ÚAN Zvonařka – Pohořelice – Vlasatice – Troskotovice – Hrušovany – Hevlín, 93 minutes each way.', leg(BR, HE4, 10, sp=53), leg(HE4, BR, 7, sp=22),
     window=['14:00', '16:00']),
 sim('104 Hrušovany', 480, 'Brno, ÚAN Zvonařka 11:30 and 14:40 – Pohořelice 12:00 and 15:10 – Vlasatice – Troskotovice – Litobratřice – Hrušovany, lékárna, 62 minutes; back 13:10 and 16:05 by Hrušovany, Pastviny, 70 minutes. '
     'The 11:30 stands for the real bus that starts at Pohořelice at 12:00. The 11:30 also runs at 19:30, when no real bus does. Pastviny really has one bus in the afternoon, the 13:41 from Hrušovany; here both trips back go that way, 5 minutes longer. 1 bus.',
     leg(BR, HLE, knot=PO, knot_at=['12:00', '15:10'], knot_rt=30, core_to='Hrušovany nad Jevišovkou, Lidická VÚPP', notvia=[HE4], stops=path(301) + [S(HLE)], rt=62, lay=2),
     leg(HLE, BR, knot='Hrušovany nad Jevišovkou, Lidická VÚPP', knot_at=['13:12', '16:07'], knot_rt=2, core_to=PO, notvia=[HE4], stops=[S(HLE)] + path(362) + path(84)[path(84).index(S(PO)) + 1:], rt=70, lay=2), window=DAY))

CUR = '164'; PO1, LOS, LOO, JE = 'Pohořelice, náměstí', 'Loděnice, škola', 'Loděnice, obecní úřad', 'Jezeřany-Maršovice, točna'
line(CUR, [PO1, LOS, 'Olbramovice, restaurace', MK],
 'Pohořelice – Loděnice – Olbramovice – Moravský Krumlov, on the timetable of the diversion valid 13 Dec 2026 – 31 Mar 2027 (same stops). '
 'Pohořelice :39 (14:39 to 17:39) to Moravský Krumlov, Moravský Krumlov 14:34, 15:34, 16:34 and 17:41 back (the 14:01, 17:41 and 18:41 leave straight by Kavalírka, here all go through the town centre, as most do); other trips run only part of the road: Loděnice 13:05 and Olbramovice 14:34 to Moravský Krumlov, '
 'Moravský Krumlov 14:01, 15:04 and 18:41 to Olbramovice, Olbramovice 19:30 and Pohořelice 16:10 to Kubšice, and two between Moravský Krumlov and the industrial zone south of Pohořelice (12:54, 14:04; 104 serves it). '
 'The Pohořelice 13:39 and 18:44 run on at Loděnice as 446 to Jezeřany-Maršovice, and come back that way at 14:03 and 20:15 (through buses): one Simutrans line. '
 'Simplified: 164 runs every hour, so the short trips count too; before 22 Dec it had four trips each way every 480 for the eight real ones, and the through bus had 7 rows.',
 sim('164', 60, 'Pohořelice :39 – Cvrčovice – Odrovice – Loděnice – Olbramovice – Vedrovice – Rakšice – Moravský Krumlov, 50 minutes; back :34 through the town centre, 59 minutes. 2 buses.',
     go(PO1, MK, 39, 111, core_to=LOS, via=['Cvrčovice']), go(MK, PO1, 34, 112), window=DAY),
 sim('164 + 446', 480, 'Through buses: Pohořelice 13:39 and 18:44 – Loděnice (164), on as 446 to Jezeřany-Maršovice, 23 minutes; back 14:03 and 20:15 as 446 to Loděnice and on as 164 to Pohořelice, 20 minutes. '
     'The number changes at Loděnice without a stop. The 13:39 bus turns at Jezeřany in the same minute, as in the timetable. 1 bus.',
     go(PO1, LOO, ['13:39', '18:44'], 115, core_to=LOS), leg8('446', LOO, JE, sp=12, starts=True, note='the bus runs on as 446'),
     go8('446', JE, LOO, ['14:03', '20:15'], 11, lay=0), leg(LOO, PO1, sp=110, starts=True, note='the bus runs on as 164'), window=DAY))

CUR = '446'
line(CUR, [MK, JE, LOO, LOS],
 'Moravský Krumlov – Jezeřany-Maršovice – Loděnice: Moravský Krumlov 12:16, 14:46 and 16:46, Loděnice 16:00 back; in between the bus runs from Loděnice to Jezeřany and back (Loděnice 12:47 and 15:19). '
 'The through buses with 164 are on the card of 164. Simplified: every two hours the whole way.',
 sim('446', 120, 'Every 120: Moravský Krumlov 12:46, 14:46, 16:46 and 18:46 – Jezeřany-Maršovice – Loděnice, obecní úřad, 26 minutes; back 12:00, 14:00, 16:00 and 18:00, 25 minutes. 1 bus.',
     go(MK, LOO, '14:46', 5), go(LOO, MK, '16:00', 8), window=DAY))

CUR = '835'; LZ, ZE = 'Lechovice, zámek', 'Žerotice, požární zbrojnice'
line(CUR, [LZ, 'Práče, obecní úřad', 'Prosiměřice, hostinec', 'Kyjovice', ZE],
 'Lechovice – Práče – Stošíkovice na Louce – Prosiměřice – Kyjovice – Žerotice: Lechovice 13:10 (to Kyjovice), 14:00, 15:00 and 17:00; back from Žerotice 14:31, 15:31 and 17:31 (to Prosiměřice), from Kyjovice 13:35 and from '
 'Prosiměřice 12:49. Simplified: every hour the whole way. The list of real departures from Žerotice below is read at Kyjovice (:35) and moved 4 minutes earlier.',
 sim('835', 60, 'Lechovice, zámek :00 – Práče – Stošíkovice na Louce – Prosiměřice – Kyjovice – Žerotice, 25 minutes; back :31, 24 minutes. 1 bus.',
     go(LZ, ZE, 0, 13, core_to='Kyjovice'), go(ZE, LZ, None, 16, knot='Kyjovice', knot_at=[35], knot_rt=4, core_to='Prosiměřice, hostinec'), window=DAY))

CUR = '836'; LO_, HO_ = 'Lechovice, obecní úřad', 'Hodonice, střed'
line(CUR, [LO_, 'Tasovice, škola', HO_],
 'Lechovice – Tasovice – Hodonice, the only bus between Lechovice and Tasovice: Lechovice 16:58, 17:58 and 18:58, Hodonice 17:12 and 18:12, and in the morning Hodonice 5:07 and 6:07 and Lechovice 5:28.',
 sim('836', 480, 'All eight real trips: Lechovice 5:28, 16:58, 17:58 and 18:58 – Tasovice – Hodonice, 12 minutes; back 5:07, 6:07, 17:12 and 18:12, 13 minutes. The morning trips also run at 13:07, 13:28 and 14:07, when no real bus does. 1 bus.',
     go(LO_, HO_, ['5:28', '16:58', '17:58', '18:58'], 4), go(HO_, LO_, ['5:07', '6:07', '17:12', '18:12'], 5), window=DAY))

# ------------------------------------------------------------------------------------------------ Znojmo town lines (AKV bus)
ZNM, NEM = 'Znojmo, nádraží', 'Znojmo, Nemocnice'
CUR = '835801'; KT, HS = 'Kuchařovice, točna', 'Znojmo, Hradiště, sýpka'
line(CUR, [KT, 'Suchohrdly, prodejna', ZNM, HS, NEM],
 'Kuchařovice – Suchohrdly – Dobšická – Znojmo, nádraží, 11 trips each way between 12:00 and 20:00. About half of them go on through náměstí Komenského to Hradiště, sýpka, and every third one runs on the '
 'other side from Kuchařovice to the hospital. Simplified: two plain lines, one to each end; before 22 Dec only eight trips each way were typed every 480, and only between Kuchařovice and the station. The list of real departures from Hradiště below is read at Znojmo, nádraží (:23) and moved 12 minutes earlier.',
 sim('MHD Znojmo 801', 60, 'Kuchařovice, točna :41 – Suchohrdly – Dobšická – Znojmo, nádraží – náměstí Komenského – Hradiště, sýpka, 28 minutes; back :11, at the station :23, 30 minutes. 2 buses.',
     go(KT, HS, 41, 36, core_to=ZNM), go(HS, KT, None, 35, knot=ZNM, knot_at=[23], knot_rt=12), window=DAY),
 sim('MHD Znojmo 801 Nemocnice', 120, 'Every 120: hospital 12:15, 14:15, 16:15 and 18:15 – Kuchařovice, točna – Suchohrdly – Znojmo, nádraží, 21 minutes; back 13:03, 15:03, 17:03 and 19:03, 23 minutes. 1 bus.',
     go(NEM, ZNM, '14:15', 32), go(ZNM, NEM, '15:03', 83), window=DAY))

CUR = '835802'; OB = 'Znojmo, Oblekovice, U Řeky'
line(CUR, [OB, 'Nový Šaldorf - Sedlešovice, Sedlešovice', ZNM, 'Znojmo, Jubilejní park', NEM],
 'Oblekovice, U Řeky – Nový Šaldorf – Znojmo, nádraží – Jubilejní park – hospital, two trips an hour each way until 17:00 (Oblekovice :19 and :59, hospital :26 and :46), one an hour later. A few evening trips start '
 'or end at Nesachleby, four stops past U Řeky (804 serves it), or turn at Jubilejní park. '
 'Simplified: every half hour; before 22 Dec eight trips each way were typed every 480 for the 12 to 13 real ones.',
 sim('MHD Znojmo 802', 30, 'Oblekovice, U Řeky :19, :49 – Nový Šaldorf – Znojmo, nádraží – hospital, 27 minutes; back :21, :51, 23 minutes. 2 buses.',
     go(OB, NEM, 19, 42, core_to=ZNM), go(NEM, OB, 21, 31), window=DAY))

CUR = '835803'; DB, PSV = 'Dobšice, požární zbrojnice', 'Znojmo, Pod Soudním vrchem'
line(CUR, [NEM, 'Znojmo, Pražská Kolonka', ZNM, DB],
 'Hospital – Pražská – Znojmo, nádraží – Dobšice, about every 20 minutes (hospital 13:13 to 15:53, Dobšice 13:49 to 16:29). After 16:00 every other bus turns at Pod Soudním vrchem, a few stops short of the hospital. '
 'Two of the buses go round by Dobšice, MŠ; here they all do, as that stop has no other bus. Pod Soudním vrchem has buses only towards the hospital. '
 'Simplified: every 20 minutes, always to the hospital; before 22 Dec eight trips each way were typed every 480 for about 20 real ones.',
 sim('MHD Znojmo 803', 20, 'Hospital :13, :33, :53 – Legionářská – Pražská – Znojmo, nádraží – Dobšice, MŠ – Dobšice, požární zbrojnice, 30 minutes; back :09, :29, :49 by Pod Soudním vrchem, 27 minutes. 4 buses.',
     go(NEM, DB, 13, 63), go(DB, NEM, 9, 62, core_to=PSV), window=DAY))

CUR = '835804'; OT, PH, NS, KS = 'Znojmo, Oblekovice, točna', 'Znojmo, Přímětice, hřbitov', 'Znojmo, Nesachleby', 'Znojmo, Přímětice, K Suchopádu'
MR = 'Znojmo, Mramotice, u čekárny'
line(CUR, [OT, ZNM, 'Znojmo, Přímětická rozcestí k Městskému lesíku', PH, NS],
 'The busiest town line, between Oblekovice or Nesachleby in the south and Přímětice in the north: three to five trips an hour in the afternoon (fewer before 13:00 and in the evening) each way between Oblekovice, točna and Přímětice, hřbitov, '
 'one to two an hour from Nesachleby. Three trips go on from hřbitov to K Suchopádu, a stop with no other bus. Some trips from točna go round by the hospital: here only the 17:01 does, and the Nesachleby buses serve the hospital every half hour. The 16:44 from Nesachleby runs on at hřbitov as 807 to Mramotice and back (through bus). '
 'Simplified: the buses mix all these ends; before 22 Dec each bus was typed by its own day, seven lines every 480 with 6 to 14 rows.',
 sim('MHD Znojmo 804', 15, 'Oblekovice, točna :11, :26, :41, :56 – Znojmo, nádraží – Přímětice, hřbitov, 25 minutes; back :14, :29, :44, :59, 25 minutes. 4 buses.',
     go(OT, PH, 11, 91, notvia=[KS]), go(PH, OT, 14, 90, notvia=[KS]), window=DAY),
 sim('MHD Znojmo 804 Nesachleby', 30, 'Nesachleby :14, :44 – Znojmo, nádraží – hospital – Přímětice, hřbitov, 32 minutes; back :07, :37 by the hospital, 34 minutes. 3 buses.',
     go(NS, PH, 14, 97, via=[ZNM]), go(PH, NS, 7, 108), window=DAY),
 sim('MHD Znojmo 804 K Suchopádu', 480, 'Oblekovice, točna 13:46 and 17:31 – Znojmo, nádraží – hřbitov – Přímětice, K Suchopádu, 30 minutes; back 14:19 and 18:19, 27 minutes. 1 bus.',
     go(OT, KS, ['13:46', '17:31'], 99), go(KS, OT, ['14:19', '18:19'], 104), window=DAY),
 sim('MHD Znojmo 804 K Suchopádu via Nemocnice', 480, 'Oblekovice, točna 17:01 – Znojmo, nádraží – hospital – hřbitov – Přímětice, K Suchopádu, 35 minutes; back 17:49 straight, 27 minutes. 1 bus.',
     go(OT, KS, '17:01', 137, only=['17:01']), go(KS, OT, '17:49', 140, only=['17:49']), window=DAY),
 sim('MHD Znojmo 804 + 807', 480, 'Through bus: Nesachleby 16:44 – Přímětice, hřbitov (804), on as 807 to Mramotice, u čekárny 17:20; back 17:26 as 807 to hřbitov and on as 804 to Oblekovice, točna 18:01. '
     'From točna to Nesachleby without passengers, 9 minutes. 1 bus.',
     go(NS, PH, '16:44', 135, only=['16:44']), leg8('835807', PH, MR, sp=60, starts=True, note='the bus runs on as 807'),
     go8('835807', MR, PH, '17:26', 61), leg(PH, OT, sp=138, starts=True, note='the bus runs on as 804'), empty(OT, NS, 9), window=['16:30', '18:30']))

CUR = '835806'; CH, VD = 'Znojmo, Cínová hora točna', 'Znojmo, Vančurova DPS'
line(CUR, [CH, 'Znojmo, Pražská sídliště', 'Znojmo, Horní náměstí', VD],
 'Cínová hora – Pražská – Horní náměstí – Vančurova, one bus every hour: Cínová hora :41, Vančurova :05, exact 12:41 to 18:41. '
 'Off the pattern: the station trips 11:47 and 12:14.',
 sim('MHD Znojmo 806', 60, 'Cínová hora, točna – Horní náměstí – Vančurova DPS, 22 minutes out, 25 back. One bus.', leg(CH, VD, 41, sp=19), leg(VD, CH, 5, sp=22)))

CUR = '835807'; PT, KZ = 'Znojmo, Přímětice, točna', 'Znojmo, Koželužská u mostu'
NK, NR = 'Znojmo, náměstí Komenského', 'Znojmo, náměstí Republiky'
line(CUR, [PT, 'Znojmo, U Lesíka', 'Znojmo, Horní náměstí', KZ, ZNM],
 'Přímětice, točna – U Lesíka – Horní náměstí, then to Koželužská or to the station: Přímětice at :19 and :49 from 12:49 to 17:19, before and after once an hour (12:04, 18:04, 19:04). The 13:19, '
 '16:19, 17:19 and 19:04 go to the station, the others to Koželužská. The Mramotice trips are a through bus with 804 (card of 804). '
 'Simplified: every half hour to Koželužská and every two hours to the station; before 22 Dec the second bus was typed by its day, ten rows every 480 with both ends mixed.',
 sim('MHD Znojmo 807', 30, 'Přímětice, točna :19, :49 – Koželužská u mostu, 22 minutes; back :26, :56, 21 minutes. 2 buses.', go(PT, KZ, 19, 33), go(KZ, PT, 26, 34), window=DAY),
 sim('MHD Znojmo 807 nádraží', 120, 'Every 120: Přímětice, točna 13:04, 15:04, 17:04 and 19:04 – Znojmo, nádraží, 20 minutes; back 13:43, 15:43, 17:43 and 19:43, 19 minutes. 1 bus.',
     go(PT, ZNM, '13:04', 27), go(ZNM, PT, '13:43', 30), window=DAY))

CUR = '835809'; PP = 'Znojmo, Popice, u kostela'
line(CUR, [ZNM, 'Znojmo, Konice, hostinec', PP],
 'Znojmo, nádraží – Konice – Popice, one bus every hour, typed as it runs every eight hours: station 13:17, 14:17, 15:17, 16:17 (the 13:17 and '
 '14:17 come from náměstí Komenského, 13:13 and 14:13), 17:27, 18:27, Popice 13:35, 14:35, 15:35, 16:35, 17:45, 18:45; the bus turns at Popice '
 'in the same minute.',
 sim('MHD Znojmo 809', 480, 'Znojmo, nádraží – Nový Šaldorf – Konice – Popice, u kostela, 18 minutes out, 19 back. One bus.', leg(ZNM, PP, ['13:17', '14:17', '15:17', '16:17', '17:27', '18:27'], sp=17),
     leg(PP, ZNM, ['13:35', '14:35', '15:35', '16:35', '17:45', '18:45'], sp=18, lay=0), window=['13:00', '19:00']))

c['lines'] = LINES
c['unmodelled'] = {
 '835808': 'MHD Znojmo 808: on Tuesday one trip only, at 23:50 from the station through Přímětice to Hradiště, sýpka; nothing in the afternoon.'}
c['coverage_exceptions'] = {
 'Dobelice, obecní úřad': 'A stop in Dobelice on the 444 14:56 from Trstěnice and the 443 13:14 from Tavíkovice; Dobelice, Krumlovská has 443 and 811 + 444.'}
c['owner_checks'] = [
 ['coverage', 'One stop in a village whose other stop has buses is left without a Simutrans line: Dobelice, obecní úřad (443, 444).',
  'a line every eight hours on the 444 14:56 from Trstěnice, 1 more bus.'],
 # the lines simplified on 22 Dec 2026, one entry each
 ['819', 'Every 60, 1 bus, eight trips each way for the seven real ones: exact from Znojmo 15:00 to 17:00 and at 19:00, up to 20 minutes off before that. The real 13:18, 14:18 and 16:00 end at Chvalovice, one stop short.',
  'the seven real trips each way every 480, 2 buses.'],
 ['810', 'Every 60, 2 buses, eight trips each way, all to and from Miroslav, for the seven real ones from Znojmo (two of them go on to Miroslav) and four back: exact at Znojmo 12:42, 13:42 and 16:42, the others 5 to 30 minutes off; back the 13:28, 14:18 and 15:26 are 16 to 26 minutes off. '
  'From Hostěradice to Miroslav it runs 4 minutes behind 158 (:24).', 'only to Oleksovice, back at :20, the same 2 buses: the three real ones back are then 2 to 8 minutes off, but four of the seven real ones from Znojmo go on.'],
 ['817', 'Every 90, 1 bus, five trips from Znojmo and six from Čížov for five real ones each way: exact at Znojmo 14:30 and 19:00 and at Čížov 12:12, 15:12 and 18:12, the other five half an hour off.', 'the ten real trips every 480, 2 buses.'],
 ['836', 'All eight real trips of the day, 1 bus, but the three morning ones also run at 13:07, 13:28 and 14:07.', 'only the afternoon trips, the same 1 bus.'],
 ['158', '158 Tavíkovice: Tavíkovice 13:37 is exact, Horní Dunajovice 12:44 and 15:44 are 2 minutes after the real buses for the change from 158, the real 15:40 back leaves 34 minutes later, 1 bus (2 buses with the 15:40). 158 Hrušovany: Hrušovany 16:14 is exact, the 14:03 is exact from Dolenice (14:22), 1 bus; no real bus leaves Miroslav at 13:02 and 15:02 '
  '(the real ones that go on to Hrušovany leave at 11:32 and 13:32, the one to Dolenice at 13:48). The real Hrušovany 13:33 and 14:40 have 158 from Břežany and 822 from Hrušovany.', '158 all the way to Hrušovany, the same 3 buses, and a line Miroslav – Dolenice 13:48 and 14:22, 1 bus.'],
 ['445', '445 Kadov: every real trip but the first pair of the morning (Miroslav 6:27, Kadov 6:44), 1 bus; the 8:37, 10:37, 8:48 and 10:48 also run in the afternoon. 445: Miroslav 14:27 has no real bus and Miroslav 13:57 and 14:37 have no trip, so there are eight buses to Moravský Krumlov for nine real ones.', '445 every 30, 1 more bus: 16 trips each way.'],
 ['104', '104 Hrušovany: Brno 14:40 and Hrušovany, lékárna 13:10 are exact, 1 bus; the 11:30 is the real bus from Pohořelice at 12:00. The 11:30 also runs at 19:30, when no real bus does, and no real bus leaves Hrušovany at 16:05. The real 13:41 from Hrušovany is 4 minutes after the hourly 104. Pastviny has a bus only towards Pohořelice, as in the real afternoon.',
  '104 every 45 instead of every 60, 5 buses in all as well: every real minute goes.'],
 ['108', '108 + 158 Miroslav: two trips each way, 1 bus. No real bus leaves Miroslav at 15:45; the 14:40 from Brno stays there until 6:17. 108 + 158 Hostěradice goes back at the morning\'s 4:59 (20:59), so also at 12:59, when no real '
  'bus does. 108 rychlík every 60, 2 buses: Brno 12:55, 13:55, 14:55, 15:55 and 16:55 are exact, the real 14:25, 15:25 and 16:25 are 30 minutes from a slot; no real fast bus leaves Brno at 17:55, 18:55 and 19:55, and from Znojmo only the 15:42 (here 15:57).',
  '108 + 158 Miroslav back at the real 6:17 (22:17) instead of 15:45, 2 buses. 108 rychlík every 30, as from Brno between 14 and 17: 4 buses instead of 2.'],
 ['820', 'Every 60, 2 buses: exact for every Hevlín bus. No real bus to Hevlín at Znojmo 12:00, 13:00 and 18:00, and none from Hevlín at 12:59, 13:59, 18:59 and 19:59. 820 Jaroslavice: Znojmo 12:15, 13:30 and 14:15 and Jaroslavice 13:32 are exact and the 14:12 is a minute later, 2 buses; no real bus leaves Jaroslavice at 14:58, the real 12:15 goes on to Hrádek and the 14:15 ends at Strachotice. '
  'The Znojmo 14:30 to Jaroslavice is 15 minutes from a trip.', 'the real Hevlín trips only, every 480, the same 2 buses and fewer trips than the real line.'],
 ['821', 'Every 90, 1 bus: five trips from Znojmo and six from Velký Karlov between 12:00 and 20:00, for four and two real ones, which leave 5 to 35 minutes from a trip; the 12:30 out and the 13:38 back are exact on 821 Křídlůvky, 1 bus. From Velký Karlov the two leave five minutes apart (13:33 and 13:38).', '821 without a line for Křídlůvky, 1 bus fewer: that village then has no afternoon bus towards Znojmo.'],
 ['812', '812 every 120, 1 bus, four trips each way: back within 15 minutes of the real buses, from Znojmo the 13:41 is exact and the 13:01 and 16:21 are 40 minutes off. The real 16:45 and 18:42 go back by Ratišovice and Stupešice, 812 goes by Křepice. The real 13:41 ends at Plaveč and the 18:42 back at Mikulovice. '
  'The through lines also leave Znojmo at 19:17 and Horní Kounice at 13:18 and 19:53, when no real bus does.', 'the real trips every 480, 3 buses.'],
 ['443', 'Every 90, 2 buses: six trips from Moravský Krumlov and five from Tavíkovice for five and four real ones, which leave up to 30 and 40 minutes from a trip.', 'the real trips every 480, 3 buses.'],
 ['432', '432 and 432 Petrovice, each every 120, 4 buses: together every real minute is exact. No real bus at Ivančice 18:38 and 19:38 and at Znojmo 17:56 and 19:56; at Ivančice 16:38 and Znojmo 18:56 a bus leaves together with 432 + 810. The real 12:38 goes through '
  'Petrovice and the 13:38 through Kadov, here the other way round. 432 Moravský Krumlov every 60, 1 bus: exact from 12:58 to 16:58, four trips 10 to 20 minutes off.',
  'one line every 120 with both roads in its schedule, 4 rows and 3 buses.'],
 ['816', '816 Vranov every 90, 1 bus: exact at Znojmo 13:02, 14:32 and 16:02, the 14:02 half an hour off; the one real bus back, Vranov 15:15, 10 minutes off. At 19:02 it leaves Znojmo together with 816 + 830 Dešná. '
  '816 Vratěnín also leaves Vratěnín at 19:28, eight hours after the 11:28; from Vranov on that is the real 20:15.', '816 Vranov with its four real trips from Znojmo every 480, 3 buses.'],
 ['830', 'Every 60, 2 buses: every real minute at Lesná (:25), no real bus at 18:25; back within a minute at Štítary (:12), only the last one is off, 8 minutes at Lubnice (19:12) and 21 at Štítary (19:51). All come back by Zblovice (10 minutes more), really only the 13:21 does: without it Zblovice would have one bus for three real ones. The real trips to Štítary and Bítov are shorter; here every bus runs to Lubnice. The 14:45 from Vranov to Štítary starts at Lesná here '
  '(14:25 or 15:25). At 13:25 and 15:25 the bus leaves Lesná together with 830 + 816, and at Bítov it is there 12 minutes before the 17:53.', 'the real trips every 480 and a line of its own to Štítary, 3 buses.'],
 ['831', 'Three trips each way, 1 bus. No real bus leaves Uherčice at 16:12 (the next real one is the 16:42 of 831 + 816) and at 12:02 (eight hours after the 4:02).', 'the morning\'s 9:42 (17:42) instead of the 16:12, 2 buses.'],
 ['440', 'The loop has every real trip, 1 bus; the last bus back is typed as a loop from the railway station at 19:42: it leaves Rakšice at 20:01 and goes straight to the station, the real one leaves at 19:49 through the centre; both are at the station at 20:09.',
  'the loop every 60 at :12, 1 bus: 16:42 and 17:42 half an hour off.'],
 ['442', 'Every 60, 2 buses, eight trips each way for the six real ones out and four back: exact at Moravský Krumlov, autobusové nádraží 13:50, 14:50, 15:50, 16:50 and 18:50, the 14:30 20 minutes off; back 18 to 30 minutes off. '
  'Only one real bus out goes on to Hrotovice; here all do.', 'every 60 only to Rouchovany, the same 2 buses; Hrotovice then has 441 alone.'],
 ['446', 'Every 120, 1 bus, four trips each way: exact at Moravský Krumlov 14:46 and 16:46 and Loděnice 16:00, the 12:16 half an hour off. The short trips Loděnice – Jezeřany and back (12:47, 15:19) have no minute of their own; '
  'Jezeřany has as many buses to and from Loděnice as in reality, with 164 + 446. Five of the eleven real trips start or end at Loděnice, škola, one stop on; 164 stops there every hour.', 'the real trips every 480: four rows for one round, without the 12:16 and the 16:46, 1 bus.'],
 ['835', 'Every 60, 1 bus, eight trips each way for the four real ones out and five back: exact at Lechovice 14:00, 15:00 and 17:00 and Žerotice 14:31, 15:31 and 17:31, the 13:10 and the 12:49 from Prosiměřice ten minutes off.', 'every 90, the same 1 bus, fewer exact minutes.'],
 ['815', '815 Blanné every 120, 1 bus, four trips each way for the three real ones out by Kravsko and two back: exact at Znojmo 14:40, the 12:15 and 13:45 25 and 55 minutes off; back the 17:16 10 and the 12:56 30 minutes off.',
  'only the round of 14:40 to Pavlice, 1 bus: Kravsko, škola then has one bus for five real ones.'],
 ['825', 'Every 60, 2 buses, eight trips each way for the seven real ones from Znojmo and five back: exact from Znojmo from 13:21 on (:21), back at Hluboké Mašůvky :59 and Plenkovice :03; the 12:01 and 12:39 are 20 minutes off. No real bus from Znojmo at 12:21 and 18:21. The real 12:01, 12:39, 13:21, 13:59, 14:21 and 14:59 go by Kasárna: it has 12 buses from Znojmo for 13 real ones, Mramotice, u čekárny 4 to Znojmo for 5.', 'the road by Kasárna, the same 2 buses: Přímětice, Plenkovická and Mramotice, u hřbitova then have only the 804 + 807 bus.'],
 ['441', 'Every 60, 2 buses, eight trips each way for the six real ones: exact at Moravský Krumlov (:42), no real bus at 12:42 and 17:42; back 2 minutes after the real ones, the 14:15 from Dukovany half an hour off. '
  'Only two real trips each way go to Hrotovice and two to the power station; here all do.', 'every 90, the same 2 buses: 13:42, 16:42 and 19:42 exact, the others half an hour off.'],
 ['450', 'Every 90, 1 bus, six trips from Miroslav and five back, as many as in reality: exact at Miroslav 16:46 and a minute early at Jiřice (17:35 for the real 17:36), the other real trips up to 36 minutes off.', 'every 60, 1 more bus.'],
 ['164', '164 every 60, 2 buses: exact at both ends from 14:34 to 17:39, more long trips than in reality instead of the short ones. The 13:39 from Pohořelice leaves together with the through bus. 164 + 446: two trips each way, 1 bus, all real. It also leaves Jezeřany-Maršovice at 12:15, eight hours before the 20:15, when no real bus does.', '164 with its four long trips each way every 480, the same 2 buses, half of the real trips on the road to Olbramovice.'],
 ['835801', 'MHD Znojmo 801 every 60, 2 buses, and MHD Znojmo 801 Nemocnice every 120, 1 bus: 12 trips each way between Kuchařovice and the station for the 11 real ones, eight to and from Hradiště for six and four, '
  'four to and from the hospital for four and three. The real trips are up to half an hour off, and the two that run the whole way (hospital 15:35, Hradiště 17:41) need a change at the station.', 'one line all the way from Hradiště to the hospital every 30, the same 3 buses and 16 trips each way.'],
 ['835802', 'Every 30, 2 buses, 16 trips each way for the 12 and 13 real ones: within 10 minutes of the real trips.', 'its real trips every 480, eight at most each way, 3 buses.'],
 ['835803', 'Every 20, 4 buses, 24 trips each way for the 19 and 20 real ones: exact for every bus from the hospital from 13:13 to 15:53 and from Dobšice from 13:49 to 16:29, within 9 minutes for the others. The real buses that turn at Pod Soudním vrchem run on to the hospital, and those that start there start at the hospital, by the other road.',
  'without the way round by Dobšice, MŠ, which has no other bus: 3 buses.'],
 ['835804', 'MHD Znojmo 804 every 15, 4 buses, and MHD Znojmo 804 Nesachleby every 30, 3 buses: more trips than the real line before 13:00 and after 17:00, every real one within 7 minutes of a trip (to and from Nesachleby within 15). '
  'The buses from točna do not go by the hospital, apart from the 17:01; the Nesachleby buses serve it. The 16:44 from Nesachleby is doubled by 804 + 807.',
  'MHD Znojmo 804 every 20, 3 buses: as many trips as in reality from 12:00 to 20:00, but three an hour where the real line has up to five between 13:00 and 17:00.'],
 ['835807', 'MHD Znojmo 807 every 30, 2 buses: every real minute from 12:49 to 17:26, though the real 13:19, 16:19 and 17:19 go to the station; the 12:04 and 18:04 are 15 minutes off. MHD Znojmo 807 nádraží every 120, 1 bus, its real trips 0 to 45 minutes off.',
  'the two real buses: every 60 to Koželužská (Přímětice :49, back :26) and every 60 to the station (:19, back :58), 2 buses; Koželužská then has eight trips each way for nine real ones.'],
 ['183102', 'Every 240, 2 coaches, both recorded on the line: exact at Znojmo 16:30 and Praha 8:00 and 12:00. The 13:00 from Znojmo is half an hour off; the 6:30 from Znojmo and the 18:00 from Praha are two hours off.',
  'every 480 with the three real coaches each way, 4 coaches.'],
 ['one bus short', 'On these roads one bus fewer runs between 12:00 and 20:00 than in reality: 814 Znojmo – Slatina (the 16:01 stays at Slatina), 164 Pohořelice – industrial zone south (the 12:54 from Moravský Krumlov), 164 and 450 inside Olbramovice, '
  '812 Ratišovice – Mikulovice, 809 with the 818 of 19:00 through Popice, and 445 from Miroslav to Moravský Krumlov.', 'a line of its own for each road, at least 1 more bus each.']]
c['network_state'] = [
 ['in', '164 Pohořelice – Moravský Krumlov and 446 Moravský Krumlov – Loděnice, diversion timetables valid 13 Dec 2026 – 31 Mar 2027',
  'The diversion timetable is modelled (the only one valid on the day); it serves the same stops as the regular one.'],
 ['in', 'Timetables valid from 13 December 2026', 'Every other line runs its regular timetable.']]
# Card texts after the 2-minute turns (19 Dec 2026): the bus counts and the same-minute turns the cards named
TXT2 = {
 ('816', '816 + 831 Podhradí'): [(' One bus.', ' At Podhradí the timetable turns the bus in the same minute; with 2 minutes there the line takes two buses.')],
 ('818', '818'): [('the bus turns at Šatov in the same minute, as in the timetable.', 'the timetable turns the bus at Šatov in the same minute; with 2 minutes there the line takes two buses.')],
 ('818', None): [('Hourly with one bus:', 'Hourly (one bus in the timetable, two in the game: the turn at Šatov is in the same minute):')],
}
for (L_, sn_), reps_ in TXT2.items():
    o_ = LINES[L_] if sn_ is None else next(x for x in LINES[L_]['sim'] if x['name'] == sn_)
    k_ = 'note' if sn_ is None else 'why'
    for a_, b_ in reps_:
        if not a_: o_[k_] += b_; continue
        assert a_ in o_[k_], (L_, sn_, a_); o_[k_] = o_[k_].replace(a_, b_, 1)
# Turns (coordinator ruling, 19 Dec 2026): a turn is at least 2 minutes unless the terminus is a loop the bus runs through or the IDS JMK
# feed (28 Sep, the same trips on 15 Dec) shows the real bus making it. These departures turned in 0-1 minutes with no such evidence
# (scratch fixer2/turns.md): they wait at least 2 minutes and the line's bus count follows (05_schedule).
TURN2 = [
 ('816', '816 + 831 Podhradí', 2, 'Podhradí nad Dyjí'),
 ('818', '818', 1, 'Šatov, obecní úřad')]
for L_, sn_, i_, fr_ in TURN2:
    g_ = next(x for x in LINES[L_]['sim'] if x['name'] == sn_)['legs'][i_]
    assert g_['fr'] == fr_ and not g_.get('untimed'), (L_, sn_, i_, g_['fr'])
    g_['lay'] = 2
# the title of a card comes from the line's name in the timetable export; 440's is a list of stops with an empty town part ("Moravský Krumlov,,žel.st."): written out
CL = lib.load('line_class.json')
for x_ in CL.values():
    if ',,' in x_['name']: x_['name'] = ' - '.join(lib.nm(y_) for y_ in x_['name'].split(' - '))
lib.save('line_class.json', CL)
sys.path.insert(0, os.path.join(PIPE, 'audit')); from history import clean_config; clean_config(c)     # no version history on the page (kb/rules/sheet-wording.md)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

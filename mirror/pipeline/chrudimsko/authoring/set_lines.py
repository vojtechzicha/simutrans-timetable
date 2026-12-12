"""The line designs of the Chrudimsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand with the bus schedule method v4 (11 Dec 2026, timetable of Tue 15 Dec 2026); the reasoning is in
method-check-2026-12-11.md. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.
Line 606 holds two licences (650606, 620606) whose trip numbers overlap: its trips are named (licence, trip).
Edit and rerun scripts/run.py."""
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
def trip(sp):
    """a trip of the current line by its number, or by (licence, number) where two licences share numbers (606)"""
    hit = [t for t in T[CUR] if (t['lic'], t['sp']) == sp] if isinstance(sp, tuple) else [t for t in T[CUR] if t['sp'] == sp]
    assert len(hit) == 1, f'{CUR} trip {sp}: {len(hit)} found'
    return hit[0]
def path(sp, L=None):
    global CUR
    me, CUR = CUR, L or CUR
    try: return trip(sp)['S']
    finally: CUR = me
def leg(fr, to, at=None, sp=None, **k):
    d = dict(fr=S(fr), to=S(to))
    if sp:                                               # the stops and the running time of one real trip, fr to to
        t = trip(sp); i = t['S'].index(d['fr']); j = t['S'].index(d['to'], i + 1)
        k.update(stops=t['S'][i:j + 1], rt=t['times'][j] - t['times'][i])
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
def sim(name, every, why, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window: d['window'] = window
    return d
def line(L, core, note, *sims, anchor=None):
    LINES[L] = dict(core=[S(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

PZST = 'Polička, železniční stanice'; CH = 'Chrudim, autobusová stanice'; PA = 'Pardubice, Hlavní nádraží'; HL = 'Hlinsko, nádraží'; SK = 'Skuteč, náměstí'
HM = 'Heřmanův Městec, nádraží'; TR = 'Třemošnice, autobusová stanice'; RO = 'Ronov nad Doubravou, náměstí'; SE = 'Seč, náměstí'
CR = 'Chrast, náměstí'; CRZ = 'Chrast, železniční stanice'; TK = 'Trhová Kamenice, náměstí'; PL = 'Polička, autobusová stanice'

# ------------------------------------------------------------------------------------------------ MHD Chrudim
DT, NV, MK = 'Chrudim, Dopravní terminál', 'Chrudim, Na Větrníku', 'Chrudim, Markovice, hřiště'
WHERE = 'The town buses run lines 3, 5 and 1 or 4 in turn: 3 from Na Větrníku to Markovice, 5 from Markovice through the terminal, the hospital and Na Větrníku back to the terminal, then 1 or 4 from the terminal to Na Větrníku, where the bus starts again as 3.'
CUR = '625003'; P5 = path(539, '625005')        # 5 passes the terminal twice: its whole path, Markovice to the end at the terminal
assert P5[0] == MK and P5[-1] == DT and len(P5) == 31
line(CUR, [NV, MK, DT],
 WHERE + ' Every 30 minutes until 16:32 (Na Větrníku :02 and :32, Markovice :12 and :42); after that 17:12, 18:12 and 19:30 from Na Větrníku. A bus that leaves Na Větrníku at :02 comes back as 1 (terminal :48), one that leaves at :32 comes back as 4 (terminal :17). Two Simutrans lines, two buses each.',
 sim('MHD Chrudim 3 + 5 + 1', 60, 'Na Větrníku :02 as 3 to Markovice (38 minutes), Markovice :42 as 5 round the town to the terminal (51 minutes; it passes the terminal and Na Větrníku on the way without a time), terminal :48 as 1 to Na Větrníku (12 minutes). Two buses.',
     leg(NV, MK, 2, sp=355), leg8('625005', MK, DT, 42, stops=P5, rt=51), leg8('625001', DT, NV, 48)),
 sim('MHD Chrudim 3 + 5 + 4', 60, 'Na Větrníku :32 as 3 to Markovice, Markovice :12 as 5 round the town to the terminal, terminal :17 as 4 through V Malecku to Na Větrníku (14 minutes). Two buses.',
     leg(NV, MK, 32, sp=355), leg8('625005', MK, DT, 12, stops=P5, rt=51), leg8('625004', DT, NV, 17)))
for L_, n_ in (('625001', 'Terminal :48 to Na Větrníku through Poděbradova and Tovární, 12:48 to 16:48, and four morning trips.'),
               ('625004', 'Terminal :17 to Na Větrníku through Poděbradova, Tovární and V Malecku, hourly 7:17 to 17:17.'),
               ('625005', 'Markovice :12 and :42 round the town to the terminal, 51 minutes, until 16:42; then 17:12, 18:12 and two evening trips that end at Na Větrníku.')):
    CUR = L_; line(CUR, [DT, NV], n_ + ' On the card of MHD Chrudim 3: the same buses run 3, 5 and 1 or 4 in turn.')

CUR = '625002'; PR2 = 'Chrudim, Průmyslová II'
line(CUR, [PR2, DT, NV], 'In the afternoon one trip each way: Průmyslová II 14:25 through the terminal, the stadium estate and the shopping centre to Na Větrníku, back from Na Větrníku 14:53 to the terminal. Průmyslová I and II, K Píšťovům and the shopping centre have no other line. The evening 17:53 and 19:00 from the terminal reach Na Větrníku in time for the 18:12 and 19:30 of line 3.',
 sim('MHD Chrudim 2', 480, 'The real 14:25 and 14:53. No afternoon trip goes out to Průmyslová II, so the bus runs there from the terminal as the morning 5:25 does, untimed.',
     leg(PR2, NV, '14:25', sp=211), leg(NV, DT, '14:53', sp=218), leg(DT, PR2, sp=206, note='as the morning 5:25, no time'), window=['14:00', '16:00']))

CUR = '625006'
line(CUR, [DT, 'Chrudim, Topol'], 'Two afternoon trips by one bus: Obce Ležáků 13:47 to Topol, Topol 14:05 to the terminal. Every stop is on another line (2, 3, 5 and 704).')

# ------------------------------------------------------------------------------------------------ Chrudim – Hlinsko, Pardubice
CUR = '037'
line(CUR, [HL, TK, 'Nasavrky, náměstí', CH, PA], 'Fast bus Hlinsko – Trhová Kamenice – Nasavrky – Slatiňany – Chrudim – Pardubice, four pairs a day. In the afternoon Pardubice 13:40 and 17:25, Hlinsko 15:20 (and 11:45). The 13:10 from Trhová Kamenice to Chrudim is off the pattern.',
 sim('037', 480, 'The real trips of one bus: Pardubice 13:40 and 17:25 (64 to 67 minutes), Hlinsko 15:20 and 11:45 (72 minutes).', leg(PA, HL, ['13:40', '17:25']), leg(HL, PA, ['15:20', '11:45'])))

CUR = '702'; MI, SR = 'Miřetice, autobusová stanice', 'Hlinsko, Srní'; LV = 'Lukavice, Lukavička'
line(CUR, [CH, 'Bítovany, u rybníčka', MI, HL, SR], 'Chrudim – Slatiňany – Žumberk – Miřetice – Hlinsko. From Chrudim 13:21, 14:21, 15:21 and 16:35 to Hlinsko, most on to Srní, from where the bus comes back to the station as a short trip; from Hlinsko 14:20, 15:47, 16:31 and 17:28. Four buses. Short trips to and from Miřetice and Bítovany are off the pattern; their stops are on the line. Chrudim 13:51 to Lukavička through Výsonín and back 14:15 is its own line: Výsonín has no other bus.',
 sim('702', 480, 'The real afternoon trips: Chrudim 13:21, 14:21, 15:21, 16:35 to Srní (63 to 74 minutes; the 14:21 ends at the station), Srní to the station as the short trips 13:45, 14:38, 16:38 (5 minutes), Hlinsko 14:20, 15:47, 16:31, 17:28 to Chrudim through Dolní Babákov as the 15:47 (62 to 78 minutes); the 14:20 and 16:31 really go round by Tisovec.',
     leg(CH, SR, ['13:21', '14:21', '15:21', '16:35'], core_to=HL), leg(SR, HL, rt=5, sp=33, note='as the short trips from Srní'), leg(HL, CH, ['14:20', '15:47', '16:31', '17:28'], stops_via=['Včelákov, Dolní Babákov']), window=['13:00', '18:00']),
 sim('702 Lukavička', 480, 'Chrudim – Slatiňany – Lukavice, Výsonín – Lukavička, the real 13:51 (23 minutes) and 14:15 back (18 minutes). One bus.', leg(CH, LV, '13:51', sp=34), leg(LV, CH, '14:15', sp=25)))

CUR = '750'; NA = 'Nasavrky, náměstí'
line(CUR, [HL, TK, NA, CH, PA], 'Hlinsko – Trhová Kamenice – Nasavrky – Slatiňany – Chrudim – Pardubice, all stops. In the afternoon Pardubice 15:15 to Hlinsko, Hlinsko 18:10 to Pardubice; Hlinsko (škola Smetanova) 14:35 to Chrudim, Chrudim 14:45 and 18:33 to Hlinsko. Shuttles Hlinsko – Trhová Kamenice run with line 754. On 750 Chrudim everyone gets off at Hlinsko, nádraží and the bus runs empty to škola Smetanova.',
 sim('750', 480, 'Pardubice – Hlinsko, the real 15:15 and 18:10, 77 to 80 minutes. One bus.', leg(PA, HL, '15:15'), leg(HL, PA, '18:10')),
 sim('750 Chrudim', 480, 'Hlinsko, škola Smetanova 14:35 to Chrudim (67 minutes), Chrudim 18:33 to Hlinsko (45 minutes). One bus. The 14:45 from Chrudim is off the pattern.', leg('Hlinsko, škola Smetanova', CH, '14:35'), leg(CH, HL, '18:33', note='everyone gets off at Hlinsko, nádraží; the bus goes on empty to škola Smetanova')))

CUR = '754'; HB, VR, HS = 'Horní Bradlo, autobusová stanice', 'Horní Bradlo, Vršov', 'Hlinsko, škola Smetanova'
line(CUR, [TK, HB, VR, 'Ždírec nad Doubravou, Údavy', HS], 'The trips of 754 and two Hlinsko shuttles of 750 fit one bus all afternoon: Vršov at 12:36 and 15:22, Hlinsko by Údavy at 13:10 and back at 14:35, as 750 to Hlinsko at 16:50 and back at 17:10, and to Horní Bradlo at 17:36. At Trhová Kamenice 750 arrives and 754 leaves within a minute (12:35 / 12:36, 17:35 / 17:36). The 16:35 Hlinsko – Údavy and 17:20 back are another bus, off the pattern.',
 sim('754 + 750', 480, 'The real afternoon of one bus as one circuit: Trhová Kamenice 12:36 to Vršov and back 12:53; 13:10 by Údavy to Hlinsko, škola Smetanova, back 14:35; 15:22 to Vršov and back 15:40; 16:50 as 750 to Hlinsko and back 17:10; 17:36 to Horní Bradlo and back 17:47.',
     leg(TK, VR, '12:36', sp=20), leg(VR, TK, '12:53', sp=19), leg(TK, HS, '13:10', sp=11), leg(HS, TK, '14:35', sp=14), leg(TK, VR, '15:22', sp=12), leg(VR, TK, '15:40', sp=15),
     leg8('750', TK, HL, '16:50'), leg8('750', HL, TK, '17:10'), leg(TK, HB, '17:36', sp=24), leg(HB, TK, '17:47', sp=21), window=['12:30', '18:00']))

CUR = '705'; LS = 'Licibořice, Šiškovice'
line(CUR, [CH, 'Slatiňany, Sokolovo', 'Slatiňany, Trpišov', LS], 'Chrudim – Slatiňany – Svídnice – Licibořice, Šiškovice: Chrudim 13:35, 14:45, 16:05, Šiškovice 14:10, 15:36, one bus that turns at once. Each trip takes another road through Slatiňany; the line runs the first two rounds as the real ones. The 16:05 is off the pattern: more buses go out than come back.',
 sim('705', 480, 'Chrudim 13:35 by Škrovád and Lukavice (35 minutes), back 14:10 (30 minutes); Chrudim 14:45 by the hospital and Svídnice (40 minutes), back 15:36 (24 minutes). Chrudim and Šiškovice are each twice in the schedule.',
     leg(CH, LS, '13:35', sp=12), leg(LS, CH, '14:10', sp=13, lay=0), leg(CH, LS, '14:45', sp=14), leg(LS, CH, '15:36', sp=15), window=['13:30', '16:00']))

CUR = '709'; TU, VE = 'Tuněchody', 'Vejvanovice'
line(CUR, [CH, TU, VE], 'One bus Chrudim – Tuněchody every two hours (Chrudim :47, Tuněchody :01), and once to Vejvanovice (Chrudim 14:47, back 15:13).',
 sim('709', 120, 'One line with Chrudim twice in its schedule: to Tuněchody and back in odd hours (12 minutes), to Vejvanovice through Úhřetice and back in even hours (17 minutes). The 13:49 and 14:03 are 2 minutes off.',
     leg(CH, TU, '15:47', notvia=[VE]), leg(TU, CH, '16:01', notvia=[VE]), leg(CH, VE, '14:47'), leg(VE, CH, '15:13'), window=['13:30', '16:30']))

CUR = '704'
line(CUR, [CH, 'Přestavlky, kaple', CR], 'Chrudim – Kočí – Přestavlky – Chrast, one bus every two hours: Chrudim 12:40, 14:50, 16:40 (and 18:40), Chrast 13:45, 15:50, 17:38. No repeating minute, so the three afternoon rounds are typed as they are, each by its own road: the 16:40 through Topol, MŠ, the 13:45 and 17:38 back by the short road through Trojovice, hřiště.',
 sim('704', 480, 'Three rounds, each trip by its real road: Chrudim 12:40 by Přestavlky (45 minutes), Chrast 13:45 by Trojovice (39), Chrudim 14:50 by Přestavlky (46), Chrast 15:50 by Přestavlky (40), Chrudim 16:40 by Topol, MŠ and Přestavlky (42), Chrast 17:38 by Trojovice and Nabočany (30). Chrudim and Chrast are each three times in the schedule.',
     leg(CH, CR, '12:40', sp=9), leg(CR, CH, '13:45', sp=12), leg(CH, CR, '14:50', sp=11), leg(CR, CH, '15:50', sp=14), leg(CH, CR, '16:40', sp=13), leg(CR, CH, '17:38', sp=16), window=['12:30', '18:30']))

CUR = '730'; NA = 'Nasavrky, náměstí'; KC = 'Krásné, Chlum, zvonice'
line(CUR, [CH, 'Lukavice, Lukavička', NA, MI], 'Chrudim – Lukavice – Nasavrky, with shuttles from Nasavrky to Miřetice and, as line 731, to Krásné. One bus runs them in turn every afternoon: Chrudim 13:20 to Nasavrky, 731 at 14:05 to Krásné, Chlum and back, 730 at 14:48 to Miřetice and back, 731 at 15:20 to Hodonín and back, and 15:35 back to Chrudim. A second bus runs Nasavrky 13:20 through Miřetice to Chrudim and back at 14:51, then as 731 to Krásné, Chlum (15:35, off the pattern). The 16:20 from Chrudim is off the pattern.',
 sim('730 + 731', 480, 'The real afternoon of one bus: Chrudim 13:20 to Nasavrky (45 minutes); 14:05 as 731 to Krásné, Chlum (25 minutes) and back at 14:30; 14:48 to Miřetice and back at 15:05; 15:20 as 731 to Hodonín and back at 15:23; 15:35 to Chrudim (50 minutes). The 14:05 is typed by the road of the 15:35 to Krásné, through Vedralka, which has no other bus; the real 14:05 goes by Hodonín, which the 15:20 serves.',
     leg(CH, NA, '13:20', sp=10), leg8('731', NA, KC, '14:05', sp=12, lay=0), leg8('731', KC, NA, '14:30', sp=9, lay=0), leg(NA, MI, '14:48', sp=17), leg(MI, NA, '15:05', sp=12),
     leg8('731', NA, 'Hodonín', '15:20', sp=10), leg8('731', 'Hodonín', NA, '15:23', sp=11, lay=0), leg(NA, CH, '15:35', sp=19), window=['13:00', '17:00']),
 sim('730', 480, 'The second bus: Nasavrky 13:20 through Miřetice to Chrudim (60 minutes), Chrudim 14:51 back to Nasavrky (43 minutes). At Nasavrky three buses arrive in the afternoon and two leave, so the 16:20 from Chrudim is off the pattern; the 15:35 to Krásné after the 14:51 is too.',
     leg(NA, CH, '13:20', sp=21), leg(CH, NA, '14:51', sp=14)))
CUR = '731'
line(CUR, [NA, KC, 'Hodonín'], 'On the card of 730: one bus runs 730 and 731 in turn in the afternoon. The 15:35 to Krásné, Chlum follows the 14:51 from Chrudim (at Nasavrky 15:34); no bus leaves Krásné, Chlum again until 6:12.')

# ------------------------------------------------------------------------------------------------ Chrudim – Seč, Bojanov, Heřmanův Městec, Třemošnice, Ronov
CUR = '706'; BK, KM = 'Bojanov, kostel', 'Bojanov, Kovářov, muzeum'
line(CUR, [CH, BK, SE], 'Chrudim – Rabštejnská Lhota – Křižanovice – Bojanov – Seč every two hours: Chrudim :38 (14:43 is 5 minutes later), Seč :35. The 16:41 from Seč and the 18:15 from Chrudim are off the pattern. The two short trips Bojanov, kostel – Kovářov are run by the buses of 708 (on its card). At Seč 715 arrives 1 to 6 minutes before 706 leaves (11:29 / 11:30, 13:29 / 13:35, 16:39 / 16:41), but the 13:35 is the turn of 706\'s own 13:25 arrival and ARRIVA\'s 606 leaves 13:33 and 16:40 as well, so only the 11:30 and the 16:41 are clear: once each in the afternoon, not joined.',
 sim('706', 120, 'Chrudim – Seč, 47 minutes; back by Šiškovice, 53 minutes. One bus.', leg(CH, SE, '14:38'), leg(SE, CH, '15:35')))

CUR = '707'; BE = 'Běstvina, zámek'
line(CUR, [CH, BK, SE, BE], 'Chrudim – Mladoňovice – Bojanov – Seč – Běstvina. Chrudim 11:38, 14:38 and 17:35 to Seč, on to Běstvina at 12:35 and 15:32; from Běstvina only the 12:52 runs back to Chrudim, the 15:45 ends at Seč and the 17:35 stays there: at Seč three 707 buses arrive from Chrudim and one leaves for it. The Simutrans line runs out as the 14:38 (the only bus by the Seč dam and Prosíčka) and back as the 12:52. The 11:38, 12:35, 15:45 and 17:35 and the 15:45 to Bojanov, kostel and back (16:17) are off the pattern; their stops are on the line. Once a day the 14:38 bus goes on from Seč as 715 to Starý Dvůr (16:00).',
 sim('707', 480, 'One bus, every 8 hours: Chrudim 14:38 by Mladoňovice, Bojanov, the dam and Prosíčka to Seč (54 minutes), on to Běstvina at once (15:32, 13 minutes), back from Běstvina at 12:52 (typed 20:52, the same minute 8 hours on) through Seč and Bojanov to Chrudim (59 minutes).',
     leg(CH, SE, '14:38', sp=13), leg(SE, BE, '15:32', sp=23, lay=0), leg(BE, CH, '12:52', sp=10), window=['12:30', '16:00']))

CUR = '708'
line(CUR, [CH, 'Morašice, Skupice', KM, BK], 'Chrudim – Morašice – Hrbokov – Bojanov, one bus: Chrudim 12:46, 14:42, 16:46, back from Kovářov 13:49, 15:44, 17:28. The bus that comes to Bojanov, kostel (13:32, 15:32) runs the short trip of line 706 round Horní Bezděkov to Kovářov (13:38, 15:33) and leaves from there as 708 (13:49, 15:44): the church is the end of the 708 trip and the start of the 706 trip, and 706 runs these two trips only. The 16:46 turns at Kovářov without the loop. The 18:37 to Kovářov, dolní is off the pattern.',
 sim('708 + 706', 480, 'Three rounds of one bus as the real ones: Chrudim 12:46 and 14:42 to Bojanov, kostel as 708 (46 and 50 minutes), round Bojanov to Kovářov as 706 (10 minutes), back to Chrudim as 708 (35 minutes); Chrudim 16:46 to Kovářov (41 minutes) and back at 17:28 (32 minutes).',
     leg(CH, BK, '12:46', sp=7), leg8('706', BK, KM, '13:38', sp=17), leg(KM, CH, '13:49', sp=10), leg(CH, BK, '14:42', sp=9), leg8('706', BK, KM, '15:33', sp=19), leg(KM, CH, '15:44', sp=12),
     leg(CH, KM, '16:46', sp=11, notvia=[BK]), leg(KM, CH, '17:28', sp=14), window=['12:30', '18:00']))

CUR = '710'; CA = 'Čáslav, železniční stanice'
line(CUR, [CH, HM, CA], 'Chrudim – Heřmanův Městec – Čáslav, hourly: Chrudim :42, Čáslav :18. Chrudim has no 16:42 to Čáslav; Čáslav has no 13:18 and 16:18. Earlier buses at :42 turn at Heřmanův Městec.',
 sim('710', 60, 'Chrudim – Heřmanův Městec – Podhořany – Čáslav, 60 minutes; back 59 minutes.', leg(CH, CA, 42), leg(CA, CH, 18)))

CUR = '711'; DR = 'Dřenice'
line(CUR, [CH, DR, HM], 'Chrudim – Sobětuchy – Bylany – Čepí – Heřmanův Městec, two trips each way a day. In the afternoon Chrudim 13:20 to Dřenice and back 13:36, Chrudim 14:45 to Heřmanův Městec; the 15:05 from Heřmanův Městec leaves before the 14:45 arrives.',
 sim('711', 480, 'Chrudim 13:20 to Dřenice and back 13:36 (15 and 13 minutes); Chrudim 14:45 by Sobětuchy, Třibřichy and Čepí to Heřmanův Městec (30 minutes); back by Rozhovice as the 15:05, not timed: the bus leaves when it arrives.',
     leg(CH, DR, '13:20', sp=5), leg(DR, CH, '13:36', sp=14), leg(CH, HM, '14:45', sp=7), leg(HM, CH, sp=12, note='no time: the real 15:05 leaves before the 14:45 arrives')))

CUR = '713'; MO = 'Ronov nad Doubravou, Moravany'; PZ, HO, SD = 'Prachovice, závod', 'Seč, Hoješín', 'Třemošnice, Starý Dvůr'
line(CUR, [CH, HM, RO], 'Chrudim – Heřmanův Městec – Načešice – Podhořany – Ronov nad Doubravou. The buses from Chrudim run the Ronov loop of line 712 when they arrive (12:42, 13:40, 15:45). The 11:46 and 14:44 then go back to Chrudim (13:36, 16:47). The 12:44 goes on from Ronov as 714 to Prachovice, as 715 to Hoješín and to Třemošnice, as 714 back to Ronov and as 713 to Chrudim at 15:50. The 13:46 to Heřmanův Městec goes on as 720 to Míčov and back, and returns as 713 at 14:52. Off the pattern: the 15:46 and 17:49 from Chrudim and the other short trips to Heřmanův Městec.',
 sim('713 + 712', 480, 'Chrudim to Ronov as 713, the loop to Moravany as 712 (12 to 18 minutes, through Biskupice except the 12:42), back to Ronov as 712 without a time (8 to 10 minutes; the real buses leave Moravany at 12:55 and 16:04, a minute after arriving), back to Chrudim as 713 (45 to 59 minutes). The real 11:46 and 14:44 (53 and 57 minutes to Ronov); the 11:46 goes by Sobětuchy and Stolany, the 14:44 by Lány. One bus.',
     leg(CH, RO, ['11:46', '14:44'], stops=path(15)[:path(15).index(RO) + 1], rt=53), leg8('712', RO, MO, ['12:42', '15:45'], sp=1), leg8('712', MO, RO, sp=2, note='no time: the bus leaves Moravany when it arrives'), leg(RO, CH, ['13:36', '16:47'], sp=16), window=['11:30', '17:00']),
 sim('713 + 712 + 714 + 715', 480, 'The real afternoon of one bus: Chrudim 12:44 to Ronov as 713 (55 minutes); 13:40 the loop to Moravany as 712 (18 minutes) and back without a time; 14:07 round Žlebské Chvalovice and through Třemošnice to Prachovice, závod as 714 (23 minutes); 14:31 by Počátky and Seč to Hoješín as 715 (31 minutes); 15:18 through Seč to Třemošnice as 715 (25 minutes); 15:45 to Ronov as 714 (5 minutes); 15:50 to Chrudim as 713 (50 minutes).',
     leg(CH, RO, '12:44', sp=11), leg8('712', RO, MO, '13:40', sp=11), leg8('712', MO, RO, sp=14, note='no time: the bus leaves Moravany when it arrives'),
     leg8('714', RO, PZ, '14:07', sp=10, lay=0), leg8('715', PZ, HO, '14:31', sp=18), leg8('715', HO, TR, '15:18', sp=1), leg8('714', TR, RO, '15:45', sp=21), leg(RO, CH, '15:50', sp=20, lay=0), window=['12:30', '17:00']),
 sim('713 + 720', 480, 'Chrudim 13:46 by Sobětuchy and Morašice to Heřmanův Městec as 713 (26 minutes), 14:13 through Načešice to Míčov as 720 (12 minutes), back 14:25 as 720 (14 minutes), 14:52 back to Chrudim as 713 by Stolany (26 minutes). One bus.',
     leg(CH, HM, '13:46', sp=13), leg8('720', HM, 'Míčov-Sušice, Míčov, točna', '14:13', sp=16, lay=0), leg8('720', 'Míčov-Sušice, Míčov, točna', HM, '14:25', sp=17, lay=0), leg(HM, CH, '14:52', sp=18), window=['13:30', '15:30']))
CUR = '712'
line(CUR, [RO, MO], 'Ronov – Biskupice – Kněžice – Moravany and back to Ronov: 12:42, 13:40, 15:45. On the card of 713: the buses of 713 run it.')

CUR = '714'; ZC = 'Žlebské Chvalovice'
line(CUR, [CH, HM, 'Prachovice, závod', TR, RO], 'Chrudim – Heřmanův Městec – Kostelec – Prachovice – Třemošnice: Chrudim 13:10, 14:20, 15:38, 16:35, Třemošnice 13:35, 14:16, 15:15, 16:30, by two buses at no fixed minute. Ronov 14:07 round Žlebské Chvalovice to Prachovice and Třemošnice 15:45 to Ronov are on the card of 713. The trips to and from Heřmanův Městec are off the pattern. Typed by the road of the 14:20 (Rozhovice, Nová Doubrava, Třemošnice, Skoranov): the 16:35 runs Bylany, hlavní silnice – Lány – Morašice – Chotěnice instead of Rozhovice – Nová Doubrava; the 13:10, 13:35 and 14:16 go by Prachovice, hájovna instead of Třemošnice, Skoranov, and the 14:16 also by Prachovice, závod and without Rozhovice and Nová Doubrava.',
 sim('714', 480, 'Chrudim – Třemošnice, 43 to 51 minutes; back 43 to 46 minutes. The 13:35 from Třemošnice arrives at 14:20 and leaves again at once. Two buses.',
     leg(CH, TR, ['13:10', '14:20', '15:38', '16:35'], lay=0), leg(TR, CH, ['13:35', '14:16', '15:15', '16:30'], rt=45), window=['13:00', '17:00']))

CUR = '715'
line(CUR, [SE, PZ, TR, SD, HO], 'Seč – Počátky – Třemošnice – Prachovice, and Hoješín. One bus runs Seč 12:55 to Prachovice and back 13:16. Prachovice 14:31 through Seč to Hoješín and Hoješín 15:18 to Třemošnice are run by a bus of 713 (on its card). The 16:00 Seč – Starý Dvůr and 16:20 back are off the pattern.',
 sim('715', 480, 'Seč 12:55 by Počátky to Prachovice (21 minutes), back 13:16 by Starý Dvůr and Žďárec (13 minutes). One bus.', leg(SE, PZ, '12:55', sp=19, lay=0), leg(PZ, SE, '13:16', sp=2, lay=0)))

CUR = '720'; MC = 'Míčov-Sušice, Míčov, točna'
line(CUR, [HM, MC, TR, RO], 'Heřmanův Městec – Vyžice – Míčov – Třemošnice: Heřmanův Městec 13:15 and 16:05, Třemošnice 14:30 and 17:10, and between them a trip to Míčov and back (15:15, 15:34), all one bus. The 14:13 through Načešice to Míčov and back is run by a bus of 713 (on its card); the 18:02 to Ronov also follows a 713.',
 sim('720', 480, 'The real afternoon of one bus: Heřmanův Městec 13:15 to Třemošnice (32 minutes), back 14:30 (30 minutes), 15:15 to Míčov and back 15:34, 16:05 to Třemošnice, back 17:10.',
     leg(HM, TR, '13:15', sp=8), leg(TR, HM, '14:30', sp=9), leg(HM, MC, '15:15', sp=10), leg(MC, HM, '15:34', sp=11), leg(HM, TR, '16:05', sp=8), leg(TR, HM, '17:10', sp=9), window=['13:00', '17:30']))

CUR = '606'; VP = 'Vápenný Podol'; BE = 'Běstvina, zámek'
line(CUR, [PA, HM, VP, SE], 'Pardubice – Čepí – Heřmanův Městec – Vápenný Podol – Seč, run by UMBRELLA and five trips by ARRIVA. Pardubice about :20 every hour: to Seč 14:20, 15:20, 17:20, 18:28, to Heřmanův Městec 12:26, 13:20, 16:22; back from Seč 12:33, 13:33, 15:35, 18:31, from Heřmanův Městec 13:32, 15:32, 17:02. At Heřmanův Městec the UMBRELLA buses go on under another number within 2 to 5 minutes: the 12:26 and 13:20 from Pardubice leave as 604 to Třemošnice (13:02, 14:02), the 604 from Pardubice at 12:54 leaves as 606 back (13:32). Off the pattern: the 15:32 to Pardubice, Heřmanův Městec – Vápenný Podol and back (13:47, 14:14) and the 16:40 Seč – Heřmanův Městec.',
 sim('606', 480, 'Pardubice – Seč, 61 to 73 minutes, the real afternoon trips: Pardubice 14:20, 15:20, 17:20, 18:28, Seč 12:33, 13:33, 15:35, 18:31. Three buses.',
     leg(PA, SE, ['14:20', '15:20', '17:20', '18:28']), leg(SE, PA, ['12:33', '13:33', '15:35', '18:31']), window=['12:30', '19:00']),
 sim('606 + 604', 480, 'One bus: Pardubice 12:26 to Heřmanův Městec as 606 (33 minutes), 13:02 to Třemošnice as 604 (23 minutes), 14:28 back to Pardubice as 604 (69 minutes).',
     leg(PA, HM, '12:26', sp=('650606', 39), notvia=[SE]), leg8('604', HM, TR, '13:02', sp=13), leg8('604', TR, PA, '14:28', sp=18)),
 sim('606 + 604 Běstvina', 480, 'One bus: Pardubice 13:20 to Heřmanův Městec as 606 (37 minutes), 14:02 to Třemošnice as 604 (29 minutes), 14:56 to Běstvina (8 minutes), 16:01 to Pardubice (63 minutes), 17:25 to Běstvina (61 minutes), 18:30 back (62 minutes).',
     leg(PA, HM, '13:20', sp=('650606', 23), notvia=[SE]), leg8('604', HM, TR, '14:02', sp=15), leg8('604', TR, BE, '14:56', sp=41), leg8('604', BE, PA, '16:01', sp=20), leg8('604', PA, BE, '17:25', sp=27), leg8('604', BE, PA, '18:30', sp=26), window=['13:00', '19:00']),
 sim('606 Heřmanův Městec', 480, 'The short trip Pardubice 16:22 to Heřmanův Městec (37 minutes) and back 17:02 (33 minutes). One bus.',
     leg(PA, HM, '16:22', sp=('650606', 29), notvia=[SE]), leg(HM, PA, '17:02', sp=('650606', 26), notvia=[SE])))

CUR = '604'
line(CUR, [PA, 'Třibřichy, hostinec', HM, TR, 'Běstvina, zámek'], 'Pardubice – Dřenice – Heřmanův Městec – Kostelec – Prachovice – Třemošnice – Běstvina. The trips from Heřmanův Městec at 13:02 and 14:02 and on to Třemošnice, Běstvina and Pardubice are run by buses that come in as 606: on the card of 606. The 12:54 by Dřenice to Heřmanův Městec goes back as 606 at 13:32. The 13:54 and 15:54 to Heřmanův Městec go on as 605 and the 18:02 from Heřmanův Městec comes as 627: they are drawn as 604 + 605 and 627 + 605 + 604 on the Pardubicko sheet. Off the pattern: the 14:54 and 19:25 to Třemošnice and the 12:33 from there.',
 sim('604 + 606', 480, 'One bus: Pardubice 12:54 by Dřenice and Rozhovice to Heřmanův Městec as 604 (36 minutes), 13:32 back to Pardubice by Čepí as 606 (33 minutes).',
     leg(PA, HM, '12:54', sp=19), leg8('606', HM, PA, '13:32', sp=('650606', 18), notvia=[SE])))

# ------------------------------------------------------------------------------------------------ Hlinsko
CUR = '751'; HE, VO = 'Herálec', 'Vortová, točna'
line(CUR, [HL, HE, VO], 'Hourly from Hlinsko at :10, to Herálec in odd hours and to Vortová in even hours, back :35 to :40. One bus. The 18:10 to Herálec is off the pattern. The 16:10 to Vortová skips Hlinsko, sídliště.',
 sim('751', 120, 'One line with Hlinsko twice in its schedule: Herálec in odd hours (22 minutes out, 25 back), Vortová in even hours (13 to 20 minutes out, 15 back).',
     leg(HL, HE, '15:10'), leg(HE, HL, '15:35'), leg(HL, VO, '16:10'), leg(VO, HL, '16:40')))

CUR = '755'; KR, SV, DE, SA = 'Krouna, kampelička', 'Svratouch, horní', 'Dědová', 'Svratka, autobusová stanice'
line(CUR, [HL, SA, SV, KR, DE], 'Hlinsko – Kameničky – Svratka – Svratouch – Krouna. To Krouna 13:06, 14:20, 15:28, back 14:10 and 15:35; to Svratouch 16:20 and 18:10, back 13:00, 17:10 and 19:20; to Dědová 14:45, back 15:15, and 17:10 through Dědová and Filipov to Svratka. At Krouna three buses arrive in the afternoon and two leave; the next trip from Krouna is at 4:42, so the 15:28 is off the pattern. The 14:20 to Krouna goes without the Dědová detour (Ovčín – Dědová – Ovčín) that the line types.',
 sim('755 Krouna', 480, 'Hlinsko – Krouna, 54 minutes; back 44 to 45 minutes. The real 13:06 / 14:10 and 14:20 / 15:35. Two buses.', leg(HL, KR, ['13:06', '14:20']), leg(KR, HL, ['14:10', '15:35'])),
 sim('755 Svratouch', 480, 'One bus: Hlinsko 16:20 to Svratouch, back 17:10, 18:10 to Svratouch, back 19:20 (30 to 36 minutes each way).',
     leg(HL, SV, '16:20', sp=37), leg(SV, HL, '17:10', sp=34), leg(HL, SV, '18:10', sp=39), leg(SV, HL, '19:20', sp=42), window=['16:00', '19:30']),
 sim('755 Dědová', 480, 'One bus: Hlinsko 14:45 to Dědová and back 15:15, then 17:10 through Dědová, Filipov and Kameničky to Svratka (41 minutes) and back from Svratka at 20:40, the evening trip.',
     leg(HL, DE, '14:45', sp=27), leg(DE, HL, '15:15', sp=28, lay=0), leg(HL, SA, '17:10', sp=21), leg(SA, HL, '20:40', sp=38), window=['14:30', '17:30']))

CUR = '758'; KB_ = 'Krucemburk'
line(CUR, [HL, 'Studnice', KB_], 'Hlinsko – Studnice – Vojnův Městec – Krucemburk, one bus at no fixed minute: Hlinsko 12:10, 14:35, 16:22, Krucemburk 12:35, 15:18, 17:15. The 18:22 from Hlinsko and the short trip to Studnice (14:15, back 14:23) are off the pattern. The 12:10 and 14:35 leave Hlinsko by škola Smetanova and pošta instead of Tylovo náměstí.',
 sim('758', 480, 'The real three rounds, 23 to 30 minutes each way.', leg(HL, KB_, ['12:10', '14:35', '16:22']), leg(KB_, HL, ['12:35', '15:18', '17:15']), window=['12:00', '17:30']))

CUR = '777'
line(CUR, [HL, 'Pokřikov', SK], 'Hlinsko – Holetín – Raná – Skuteč, one bus: Hlinsko 12:40, 15:00, 17:20 (and 18:35), Skuteč 13:05, 15:45, 18:03. The 15:00 and 17:20 go by Pokřikov, as do the 13:05 and 15:45 back; the 18:03 skips it. The 12:40 / 13:05 round (25 minutes, the same bus turning in no time) and the Pokřikov trips (14:18, back 14:40) are off the pattern.',
 sim('777', 480, 'The real rounds of the afternoon by Pokřikov: Hlinsko 15:00 and 17:20 (30 minutes), Skuteč 15:45 and 18:03 (25 to 33 minutes). One bus.',
     leg(HL, SK, ['15:00', '17:20'], stops_via=['Pokřikov']), leg(SK, HL, ['15:45', '18:03'], stops_via=['Pokřikov']), window=['14:30', '18:30']))

CUR = '778'; VI = 'Vítanov'
line(CUR, [HL, 'Mrákotín, obecní úřad', SK], 'Hlinsko – Vojtěchov – Mrákotín – Skuteč, by two buses at no fixed minute: Hlinsko 12:25, 13:45, 14:33, 16:35, 18:15, Skuteč 12:03, 13:03, 14:28, 15:50, 17:12. Typed as they are; the 12:25, 14:33 and 18:15 also call at Skuteč, gymnázium, and the 12:03, 15:50 and 17:12 skip Prosetín, Malinné. Hlinsko – Vítanov and back (13:45, 14:10) is off the pattern: its stops are on 754 + 750.',
 sim('778', 480, 'Hlinsko – Skuteč, 33 to 36 minutes; back 34 to 40 minutes.', leg(HL, SK, ['12:25', '13:45', '14:33', '16:35', '18:15']), leg(SK, HL, ['12:03', '13:03', '14:28', '15:50', '17:12']), window=['12:00', '18:30']))

CUR = '832'; BO = 'Borová, železniční stanice'
line(CUR, [HL, BO, PL], 'Hlinsko – Krouna – Borová – Polička, one bus: Hlinsko 13:10 and 15:10, Polička 14:08 and 16:13. In Polička the buses set down at the railway station and leave from the bus station. The 12:50 from Polička, the 18:10 from Hlinsko and the short trips Hlinsko – Borová (14:20, 16:10, back 15:20) are off the pattern. The 16:13 from Polička skips Kladno.',
 sim('832', 480, 'Hlinsko – Polička, železniční stanice, 52 minutes; Polička, autobusová stanice – Hlinsko, 43 to 48 minutes. The real two rounds of one bus.', leg(HL, PL, ['13:10', '15:10'], stops=path(14)[:-1] + [PZST], rt=52, note='everyone gets off at Polička, železniční stanice; the bus goes on empty to the bus station'), leg(PL, HL, ['14:08', '16:13'])))

# ------------------------------------------------------------------------------------------------ Skuteč, Chrast, Luže
CUR = '831'; ZD, PRO = 'Skuteč, Žďárec u Skutče, železniční stanice', 'Proseč, náměstí'
line(CUR, [PL, PRO, SK, ZD], 'Polička – Borová – Proseč – Zderaz – Skuteč – Žďárec u Skutče, hourly: Polička :05, Žďárec :53. In Polička the buses set down at the railway station and leave from the bus station. A second bus shuttles Proseč – Miřetín – Skuteč: Proseč 13:40, 15:05, 16:45, Skuteč 14:20, 16:10, 17:10.',
 sim('831', 60, 'Polička – Proseč – Skuteč – Žďárec, železniční stanice, 54 to 61 minutes; back 54 to 59 minutes. Three buses.', leg(PL, ZD, 5), leg(ZD, PL, 53, stops=path(30)[:-1] + [PZST], rt=59, note='everyone gets off at Polička, železniční stanice; the bus goes on empty to the bus station')),
 sim('831 Miřetín', 480, 'Proseč – Česká Rybná – Miřetín – Předhradí – Skuteč, 21 minutes, the real three rounds of one bus.', leg(PRO, SK, ['13:40', '15:05', '16:45'], sp=17), leg(SK, PRO, ['14:20', '16:10', '17:10'], sp=24), window=['13:30', '17:30']))

CUR = '238'
line(CUR, [SK], 'A loop from Skuteč through Žďárec, Prosetín and Mrákotín, 22 minutes: 13:46 and 15:46 (and 7:36).',
 sim('238', 120, 'Skuteč – Žďárec – Malinné – Mrákotín – Prosetín – Skuteč. One bus.', leg(SK, SK, '15:46')))

CUR = '770'; KB2, CA_ = 'Skuteč, KB', 'Krouna, Čachnov, železniční stanice'
line(CUR, [SK, KB2, 'Krouna, kampelička', CA_], 'Skuteč – Předhradí – Otradov – Krouna – Čachnov: one bus to Čachnov at 13:08 (from Skuteč, KB) and 14:53 (from Skuteč, náměstí, through KB), back 13:45 (by Lešany) and 15:27 to Skuteč, náměstí. After the 15:27 everyone gets off at the square and the bus runs empty to KB. Trips that turn at Krouna (12:45, 16:30, 17:30, 18:15) are off the pattern; their stops are on the line.',
 sim('770', 480, 'Two rounds, each trip by its real road: Skuteč, KB 13:08 to Čachnov (31 minutes), back 13:45 by Lešany (31 minutes); Skuteč, náměstí 14:53 to Čachnov (29 minutes), back 15:27 (23 minutes).',
     leg(KB2, CA_, '13:08', sp=5), leg(CA_, SK, '13:45', sp=32), leg(SK, CA_, '14:53', sp=35), leg(CA_, SK, '15:27', sp=40, note='everyone gets off at Skuteč, náměstí; the bus goes on empty to Skuteč, KB'), window=['13:00', '16:00']))

CUR = '771'
line(CUR, [SK, MI], 'Skuteč – Prosetín – Tisovec – Miřetice, one bus: Skuteč 12:48 and 14:28, Miřetice 13:20 and 15:01. The 12:48 skips Tisovec, the 15:01 skips Skuteč, gymnázium.',
 sim('771', 480, 'The real two rounds, 25 to 27 minutes each way.', leg(SK, MI, ['12:48', '14:28']), leg(MI, SK, ['13:20', '15:01'])))

CUR = '774'; HS_ = 'Hluboká, Střítež'; LK = 'Luže, kostel'
line(CUR, [KB2, HS_, LK, 'Střemošice'], 'Skuteč – Hluboká – Perálec – Hněvětice – Luže, one bus in the afternoon: Skuteč, KB 13:25 to Hluboká, Střítež and back 14:01, 15:15 to Luže, kostel and back 16:55 through Střemošice. The 16:50 to Luže, autobusová stanice is another bus, off the pattern.',
 sim('774', 480, 'The real afternoon of one bus: 13:25 / 14:01 to Hluboká and back (21 to 34 minutes), 15:15 to Luže (45 minutes), 16:55 back through Střemošice (32 minutes).',
     leg(KB2, HS_, '13:25'), leg(HS_, KB2, '14:01'), leg(KB2, LK, '15:15'), leg(LK, KB2, '16:55'), window=['13:00', '17:30']))

CUR = '780'; ZC2 = 'Zaječice, škola'
line(CUR, [CH, CR, SK], 'Chrudim – Chrast – Skuteč. Chrudim :08 every hour to Skuteč: by Chacholice at 12:08, 14:08, 15:08 and 17:08, by Nová Ves at 13:08 and 16:10 (to Skuteč, KB). From Skuteč by Chacholice and Bítovany 13:20, 15:10, 17:05, by Nová Ves 14:14 and 18:16. Short trips Chrudim – Chrast by Slatiňany: 13:55 and 15:38, back 14:55 through Bítovany and 16:28. Three Simutrans lines; the 18:38 to Chrast and the 16:10 are off the pattern.',
 sim('780', 480, 'Chrudim – Vlčnov – Chrast – Chacholice – Skuteč at the real 12:08, 14:08, 15:08, 17:08 (47 to 53 minutes); back at 13:20, 15:10, 17:05 and 18:16, through Bítovany as the 15:10 (63 minutes). The 13:20 takes Bítovany the other way round, the 17:05 skips it and the 18:16 goes by Nová Ves. Two buses.',
     leg(CH, SK, ['12:08', '14:08', '15:08', '17:08'], sp=26), leg(SK, CH, ['13:20', '15:10', '17:05', '18:16'], sp=31), window=['12:00', '18:30']),
 sim('780 Nová Ves', 480, 'Chrudim 13:08 through Chrast and Nová Ves to Skuteč (37 minutes), back 14:14 the same road (39 minutes). One bus.', leg(CH, SK, '13:08', sp=22), leg(SK, CH, '14:14', sp=27)),
 sim('780 Slatiňany', 480, 'Chrudim – Slatiňany, prodejna – Chrast: Chrudim 13:55 (22 minutes), Chrast 14:55 through Bítovany and Slatiňany (32 minutes), Chrudim 15:38, Chrast 16:28 by Vlčnov (25 minutes). One bus.',
     leg(CH, CR, '13:55', sp=24), leg(CR, CH, '14:55', sp=29), leg(CH, CR, '15:38', sp=32), leg(CR, CH, '16:28', sp=35)))

CUR = '781'
line(CUR, [CR, MI], 'Chrast – Horka – Miřetice, one bus about every hour: Chrast 12:35, 13:38, 14:38, 15:40, 16:40, Miřetice 13:04, 14:06, 15:07, 16:06. At Miřetice five buses arrive in the afternoon and four leave; the 16:40 from Chrast is off the pattern. Typed by the commonest road: the 13:04 back goes by Na Perku and Smrček instead of Dubová – Havlovice – Louka – Hlína, the 12:35 starts by Osady Ležáků instead of the railway station, the 13:38 skips Smrček.',
 sim('781', 480, 'The real four rounds, 20 to 23 minutes out, 13 to 19 minutes back.', leg(CR, MI, ['12:35', '13:38', '14:38', '15:40']), leg(MI, CR, ['13:04', '14:06', '15:07', '16:06']), window=['12:30', '16:30']))

CUR = '782'; UH = 'Uhersko, železniční stanice'; BOR = 'Rosice, Bor u Chroustovic'
line(CUR, [CR, 'Chroustovice, náměstí', UH], 'Chrast – Rosice – Chroustovice – Uhersko. The buses to Uhersko come from 608 at Chrast (14:05 / 14:08, 16:11 / 16:15) and go back from Uhersko at 15:15 and 17:13: drawn as 608 + 782 on the Pardubicko sheet. The 19:02 to Chroustovice, also from 608, is not modelled. Here: the two short rounds of 782 alone, Chrast 12:40 to Chroustovice and back 13:22, and Chrast 15:21 to Rosice, Bor and back 15:36.',
 sim('782', 480, 'One bus: Chrast 12:40 to Chroustovice (23 minutes), back 13:22 (21 minutes); Chrast 15:21 to Rosice, Bor (11 minutes), back 15:36 (14 minutes).',
     leg(CR, 'Chroustovice, náměstí', '12:40', sp=19), leg('Chroustovice, náměstí', CR, '13:22', sp=10), leg(CR, BOR, '15:21', sp=17), leg(BOR, CR, '15:36', sp=18)))

CUR = '783'; HT = 'Hrochův Týnec, náměstí'
line(CUR, [CR, HT, 'Bořice, Podbor'], 'One bus: Hrochův Týnec 12:57 to Bořice, Podbor and back, 13:20 to Chrast, then 14:45 a loop from Chrast through Honbice, Hrochův Týnec and Rosice back to Chrast.',
 sim('783', 480, 'The real afternoon of the bus: Hrochův Týnec 12:57 to Bořice and back 13:02, 13:20 to Chrast (23 minutes), 14:45 round the loop (40 minutes); everyone gets off at Chrast, náměstí and the bus runs empty to Hrochův Týnec.',
     leg(HT, 'Bořice, Podbor', '12:57'), leg('Bořice, Podbor', HT, '13:02'), leg(HT, CR, '13:20'), leg(CR, CR, '14:45'), leg(CR, HT, stops=[S(CR), S(HT)], rt=20, note='everyone gets off at Chrast, náměstí; the bus runs empty to Hrochův Týnec')))

CUR = '785'; LU = 'Luže, autobusová stanice'
line(CUR, [CRZ, CR, LU], 'Chrast, železniční stanice – Chrast – Bělá – Luže, one bus about every hour at no fixed minute: from the station 13:35, 14:30, 15:39, 16:35 (and 17:39, 18:32), from Luže 14:04 (to Chrast, náměstí), 15:00, 16:01 and 17:51.',
 sim('785', 480, 'The real four rounds: Chrast, železniční stanice through Bělá, hřbitov as the 13:35 (20 to 22 minutes); Luže back as the 15:00 (21 to 27 minutes). The 14:04 ends at Chrast, náměstí; here it runs on to the station like the others.',
     leg(CRZ, LU, ['13:35', '14:30', '15:39', '16:35'], stops_via=['Luže, Bělá, hřbitov']), leg(LU, CRZ, ['14:04', '15:00', '16:01', '17:51'], core_to=CR), window=['13:00', '18:30']))

CUR = '651'; DA = 'Dašice, náměstí'; CHO = 'Chroustovice, náměstí'
HO2 = 'Pardubice, Hostovice'
line(CUR, [SK, LU, CHO, UH, DA], 'Skuteč – Luže – Jenišovice – Chroustovice – Uhersko, and Dašice. No two trips alike. The trips fit one bus: Uhersko 13:13 to Skuteč, 14:05 to Dašice, 15:08 as line 650652 to Pardubice, Hostovice and back (15:21), 15:30 by Moravany and Slepotice to Uhersko, 16:13 to Luže, 18:02 to Skuteč and 18:17 to Uhersko. The bus changes number at Dašice: in as 651, out and back as 650652, out again as 651. The other bus (Skuteč 12:13 to Dašice, the 13:40 to Hostovice, Dašice 14:05 to Skuteč, 16:05 to Chroustovice and 17:18 back) is off the pattern.',
 sim('651 + 650652', 480, 'The real afternoon of one bus: Uhersko 13:13 to Skuteč (45 minutes), Skuteč 14:05 to Dašice (62 minutes), 15:08 as 650652 through Kostěnice to Pardubice, Hostovice (13 minutes) and back 15:21 (8 minutes), Dašice 15:30 to Uhersko (36 minutes), Uhersko 16:13 to Luže (30 minutes), Luže 18:02 to Skuteč (13 minutes), Skuteč 18:17 to Uhersko (36 minutes).',
     leg(UH, SK, '13:13', sp=9), leg(SK, DA, '14:05', sp=12, lay=0), leg8('652', DA, HO2, '15:08', sp=3, lay=0), leg8('652', HO2, DA, '15:21', sp=4, lay=0), leg(DA, UH, '15:30', sp=15, lay=0), leg(UH, LU, '16:13', sp=29), leg(LU, SK, '18:02', sp=21), leg(SK, UH, '18:17', sp=4), window=['13:00', '19:00']))

CUR = '652'
line(CUR, ['Dašice, náměstí', 'Pardubice, Hostovice'], 'Line 650652 (a Pardubice licence): Dašice – Kostěnice – Pardubice, Hostovice and back, 13:40 and 15:08. Its buses are those of 651: on the card of 651.')

CUR = '703'; VM = 'Vysoké Mýto, autobusové nádraží'
line(CUR, [CH, HT, VM], 'Chrudim – Hrochův Týnec – Chroustovice – Vysoké Mýto (BusLine), on its detour timetable valid to 30 June 2027 (through Vysoké Mýto, železniční stanice and Vraclav instead of Zámrsk, Nová Ves). Chrudim sends six buses (12:36, 13:36, 14:40, 15:36, 16:36, 17:36) and Vysoké Mýto four back (12:27, 13:27, 14:24, 16:35), so the line runs four rounds, each trip by its own road: out 13:36 by Dolní Bezděkov, Blížňovice and Čankovice, bytovky; 14:40 by Blansko, Poděčely and Mentour; 15:36 and 17:36 by the Čankovice turn (the 17:36 also without Dolní Bezděkov); back 12:27 and 13:27 by Ostrov, 14:24 by Mentour and Poděčely, 16:35 by Ostrov. The 12:36 and 16:36 from Chrudim, the 14:50 to Hrochův Týnec and the 16:05 from there are off the pattern.',
 sim('703', 480, 'Four rounds, as the real trips: Vysoké Mýto 12:27 (59 minutes), Chrudim 13:36 (62), Vysoké Mýto 13:27 (61), Chrudim 14:40 (70), Vysoké Mýto 14:24 (62), Chrudim 15:36 (56), Vysoké Mýto 16:35 (53), Chrudim 17:36 (54). Chrudim and Vysoké Mýto are each four times in the schedule.',
     leg(VM, CH, '12:27', sp=11), leg(CH, VM, '13:36', sp=14), leg(VM, CH, '16:35', sp=19), leg(CH, VM, '17:36', sp=22),
     leg(VM, CH, '13:27', sp=23), leg(CH, VM, '14:40', sp=26), leg(VM, CH, '14:24', sp=13), leg(CH, VM, '15:36', sp=18), window=['12:00', '18:00']))

c['lines'] = LINES
c['unmodelled'] = {'625006': 'Two afternoon trips, Obce Ležáků 13:47 to Topol and Topol 14:05 to the terminal; every stop is on MHD Chrudim 2, the 3 + 5 lines or 704.'}
c['coverage_exceptions'] = {}
c['owner_checks'] = [
 ['625003', 'MHD Chrudim 3 + 5 + 1 and 3 + 5 + 4 run every 30 minutes all day with 4 buses; the real town buses run every 30 minutes only until 16:32, then 17:12 and 18:12.', 'MHD Chrudim 3 + 5 + 4 alone, every 60 minutes, 2 buses (1 and the :02 / :42 trips of 3 and 5 not modelled).']]
c['network_state'] = [
 ['in', '703 Vysoké Mýto – Chrudim, detour until 30 June 2027', 'The detour timetable is modelled: the buses run through Vysoké Mýto, železniční stanice and Vraclav instead of Zámrsk, Nová Ves.'],
 ['in', 'Timetables valid from 13 December 2026', 'Every other line runs its regular timetable.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

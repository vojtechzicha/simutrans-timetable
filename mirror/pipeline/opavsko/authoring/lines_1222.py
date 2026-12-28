"""Every Simutrans line of the pages Opava and Opavsko · Hlučínsko, set by hand on the timetable of Tue 15 Dec 2026 by the rules of 22 Dec 2026
(plain two-row lines, real frequency and real ends, through trips joined, switching joins only where they save a bus). Read by new_state.py.

R(from, to, times, ...) is one row: the real departures at `from` (12:00-20:00, or a real departure of another hour, which is the same slot of
an every-480 line). Options: line='255' (another line's number), road='H:MM' (the stop list is that trip's; else the road most of the row's own
trips run), lay (minimum turn before this row; 2 unless a real bus turns faster), ext=[(stop, minutes)] (stops after the road's end),
add=[(after, stop, minutes on, minutes longer)] (a stop between two of the road's).
ON(from, to, line) = the bus runs on under another number (or trip) with the passengers on board: no timetable. EMPTY(from, to, min) = an empty run."""
O, OV, V, OD = 'Opava, Bílovecká TQM', 'Opava, Východní nádraží', 'Vítkov, autobusová stanice', 'Odry, autobusová stanice'
FZ, FN, BIL, NJ = 'Fulnek, železniční stanice', 'Fulnek, náměstí', 'Bílovec, železniční stanice', 'Nový Jičín, autobusové nádraží'
BU, POD, OLD, DVO = 'Budišov n.Bud., autobusová stanice', 'Budišov n.Bud., Podlesí, točna', 'Budišov n.Bud., St.Oldřůvky, točna', 'Dvorce, náměstí'
MEL, BRE, KLO, ZIM = 'Melč, střed', 'Březová, škola', 'Odry, Klokočůvek, restaurace', 'Hradec n.Moravicí, Žimrovice, restaurace'
DOM, LIP, BEN, ZAM = 'Hradec n.Moravicí, Domoradovice', 'Štáblovice, Lipina, střed', 'Hradec n.Moravicí, Benkovice, střed', 'Hradec n.Moravicí, zámek'
HSK, BRA, BOH, JAK = 'Hradec n.Moravicí, škola', 'Branka u Opavy, továrna', 'Hradec n.Moravicí, Bohučovice, střed', 'Hradec n.Moravicí, Jakubčovice, restaurace'
KUN, DZ, LIT, LIK, LIS = 'Jakartovice, Hoř.Kunčice, točna', 'Dolní Životice, hor.konec', 'Litultovice, točna', 'Litultovice, kostel', 'Litultovice, střed'
HLA, MOR, NL, KRU, JEZ = 'Hlavnice, střed', 'Moravice, střed', 'Nové Lublice, střed', 'Kružberk, Proletář', 'Jezdkovice, rozcestí'
SHE, ARB, STS, MIL, JAM = 'Svobodné Heřmanice, rozcestí', 'Stěbořice, Nový Dvůr, ARBORETUM', 'Stěbořice, škola', 'Opava, Milostovice', 'Stěbořice, Jamnice, rybník'
VHA, VHS, TAB, MAL = 'Velké Heraltice, autobusová stanice', 'Velké Heraltice, škola', 'Velké Heraltice, Tábor, střed', 'Velké Heraltice, Malé Heral., has.zbroj.'
NEP, KAM, HOL, UBL, KRN = 'Neplachovice, škola', 'Holasovice, Kamenec, střed', 'Holasovice, mateřská škola', 'Brumovice, Úblo, točna', 'Krnov, autobusová stanice'
CHL, KOB, CHU, CHZ, TRE = 'Chlebičov, točna', 'Kobeřice, autobusová stanice', 'Chuchelná, rehabilitační ústav', 'Chuchelná, železniční stanice', 'Třebom, náměstí'
SVO, VRB, BOR, BEL, PIS = 'Štěpánkovice, Svoboda', 'Služovice, Vrbka, točna', 'Bolatice, Borová, Bělská', 'Bělá, střed', 'Píšť, kostel'
OLS, SUL, STI, POR, MOK = 'Kravaře, Kouty, Olšinky', 'Opava, Suché Lazce, střed', 'Štítina, škola', 'Ostrava, Poruba, Dílny DP Ostrava', 'Mokré Lazce, restaurace'
BRT, MLA, BRN, BRZ, HB = 'Bratříkovice, střed', 'Mladecko, točna', 'Bruntál, autobusová stanice', 'Bruntál, železniční stanice', 'Horní Benešov, autobusová stanice'
RYM, SUM, SKR, TES, PUS = 'Rýmařov, autobusová stanice', 'Šumperk, autobusová stanice', 'Skřipov, Hrabství, točna', 'Těškovice, střed', 'Pustá Polom, autobusová stanice'
BUZ, HLT, SVI, HLU = 'Budišovice, ZD', 'Hlubočec, točna', 'Ostrava, Svinov, nádraží', 'Hlučín, autobusové nádraží'
BOL, DBZ, DBK, ZAV, STR = 'Bolatice, U hřiště', 'Dolní Benešov, železniční stanice', 'Dolní Benešov, kaple', 'Závada, restaurace', 'Strahovice, kaple'
SUD, DOB, SMO, BOA, ZDV = 'Sudice, náměstí', 'Dobroslavice', 'Háj ve Slezsku, Smolkov, Jednota', 'Bohumín, Nový Bohumín, autobusová stanice', 'Bohumín, Nový Bohumín, ŽD vrát.III'
RIC, MU, SB, MYT, BES = 'Šilheřovice, Ricka', 'Ostrava, Mor.Ostrava, Muglinovská', 'Ostrava, Přívoz, sad B.Němcové', 'Píšť, Mýto', 'Bílovec, restaurace Beseda'
OLO, HAT, HSI, STU = 'Olomouc, autobusové nádraží', 'Hať, točna', 'Hlučín, sídliště OKD', 'Ostrava, Poruba, Studentská'
MHZ, BON = 'Mokré Lazce, has.zbroj.', 'Bolatice, náměstí'
JMT = 'Rýmařov, Jamartice, hřbitov'
RUNS_ON = 'runs on with the passengers on board'
def R(fr, to, times, line=None, lay=2, **k):
    g = dict(fr=fr, to=to, at=times.split(), lay=lay, **k)
    if line: g['lines'] = [line]
    return g
def ON(fr, to, line=None, **k):
    g = dict(fr=fr, to=to, untimed=True, note=RUNS_ON, **k)
    if line: g['lines'] = [line]
    return g
def EMPTY(fr, to, rt, note='empty run, everyone gets off before it'): return dict(fr=fr, to=to, untimed=True, rt=rt, stops=[fr, to], note=note)
def X(name, *legs, every=480, why='', window=None):
    s = dict(name=name, every=every, legs=list(legs))
    if every == 480 or window: s['window'] = window or ['12:00', '20:00']
    if why: s['why'] = why
    return s
def L(*sim, note='', core=(), **k): return dict(core=list(core), sim=list(sim), note=note, **k)

LINES = {
'075': L(X('075', R(HSI, STU, '16:12'), R(STU, HSI, '15:59'), every=20), core=[HSI, HLU, STU],
    note='Hlučín – Děhylov – Ostrava, Poruba, every 20 minutes with 4 buses, as built. The real line runs every 10 minutes in 13:20–14:30 and every 30 at midday and after 18:30. '
         'The buses that reach Hlučín, autobusové nádraží at 14:35 and 15:05 go on as 281 to Bolatice; those trips are on 281 (281 Kobeřice).'),
'232': L(X('232', R(V, OD, '13:30 14:00', rt=47), R(OD, V, '12:48 14:37')), core=[V, FZ, OD],
    note='Vítkov – Fulnek – Odry. The real 13:30 from Vítkov ends at Fulnek and the 14:35 starts there for Odry; the 13:00 starts at Fulnek for Vítkov. '
         'Simplified: all of them run the whole line, so Vítkov 14:00 passes Fulnek at 14:35 and Odry 12:48 passes it at 13:00.'),
'233': L(X('233', R(V, MEL, '12:00 14:45 16:15'), R(MEL, V, '13:00 14:01 15:45')), core=[V, MOR, MEL],
    note='Vítkov – Kružberk – Moravice – Melč. The 15:02 from Melč and the 18:35 from Vítkov are the 240 bus running on, so they are on 240 (240 + 233); the 19:15 from Melč '
         'is on 240 too (245 + 240 + 233). The 13:45 from Moravice to Melč is on 247 (247 + 233).'),
'234': L(X('234', R(V, BRE, '12:11 14:45 16:20', road='14:45'), R(BRE, V, '13:15 15:55 17:05', road='15:55')),
         X('234 + 261', R(V, BRE, '12:30'), R(BRE, FZ, '13:14', line='261'), R(FZ, BRE, '5:35', line='261'), R(BRE, V, '6:00')), core=[V, BRE],
    note='Vítkov – Větřkovice – Březová, the real trips; Vítkov 16:20 is the bus going back for the 17:05. The 12:30 from Vítkov waits at Březová, škola and runs on as 261 to Fulnek at 13:14 without a change, '
         'and the morning bus back does the same the other way (234 + 261). Březová, střed has no bus until 28 Feb 2027 (works); 234 stops at the school instead.'),
'235': L(X('235', R(V, V, '13:05', road='13:05'), every=80), core=[V],
    note='A loop from Vítkov through Klokočov and back, 23 minutes. Simplified: every 80 minutes with one bus, about as often as the real one. '
         'The 15:25 from Klokočůvek is the 238 bus from Odry running on without a change; it is on 238 (238 + 235).'),
'236': L(X('236', R(V, BU, '12:15', road='16:20'), R(BU, V, '12:50', road='13:40'), every=80),
         X('236 Podlesí', R(V, BU, '14:40 19:55'), R(BU, POD, '12:55 15:20'), R(POD, V, '13:06 15:31')),
         X('236 + 237', R(V, BU, '16:00'), ON(BU, DVO, '237', road='16:17'), R(DVO, BU, '17:13', line='237'), ON(BU, V, '236', road='17:30')), core=[V, BU],
    note='Vítkov – Čermná – Svatoňovice – Budišov. Simplified: every 80 minutes with one bus; the real buses run at uneven times, most often in 13:20–16:20. '
         'The two Podlesí trips are a line of their own: Vítkov – Budišov – Podlesí and back to Vítkov. The 16:00 from Vítkov runs on at Budišov as 237 to Dvorce with the passengers on board and comes back the same way (236 + 237).'),
'237': L(X('237 Dvorce', R(BU, DVO, '14:57 11:57'), R(DVO, BU, '15:20 12:35')),
         X('237 Staré Oldřůvky', R(BU, OLD, '12:52 14:57 15:52'), R(OLD, BU, '13:04 15:09 16:05', lay=1)), core=[BU, OLD, DVO],
    note='From Budišov to Dvorce and to Staré Oldřůvky. The third Dvorce trip (Budišov 16:17, Dvorce 17:13) is the 236 bus running on, on 236 (236 + 237). '
         'The real 12:35 from Dvorce goes on from Budišov to Staré Oldřůvky; here that is the 12:52 of the Staré Oldřůvky line.'),
'238': L(X('238', R(V, OD, '12:50', road='16:32'), R(OD, V, '12:03', road='16:10'), every=90),
         X('238 + 235', R(V, OD, '14:12', road='12:57'), R(OD, KLO, '15:10'), ON(KLO, V, '235')), core=[V, KLO, OD],
    note='Vítkov – Jakubčovice – Odry. Simplified: every 90 minutes with one bus, always by Klokočůvek, where about half the real buses go. '
         'The 15:10 from Odry runs on at Klokočůvek as 235 to Vítkov without a change (238 + 235); the bus for it is the one that stops at Loučky, škola and u mostu.'),
'240': L(X('240', R(O, V, '12:05', road='14:06'), R(V, O, '13:13', road='15:16'), every=80),
         X('240 + 233', R(O, MEL, '14:24'), ON(MEL, V, '233'), R(V, MEL, '18:35', line='233'), ON(MEL, O, '240')),
         X('245 + 240 + 233', R(O, ZIM, '18:23', line='245'), ON(ZIM, MEL, '240'), ON(MEL, V, '233'), R(V, O, '17:22')), core=[O, MEL, V],
    note='Opava – Hradec – Melč – Vítkov. Simplified: every 80 minutes, all the way; the real buses run at uneven times, and one afternoon trip each way turns at Domoradovice. Some buses change number on the way without a change of bus: '
         'Opava 14:24 goes on from Melč as 233 to Vítkov, and Vítkov 18:35 comes as 233 to Melč and goes on as 240 to Opava (240 + 233); Opava 18:23 leaves as 245 by Benkovice, is 240 from Žimrovice '
         'and 233 from Melč to Vítkov, and the bus for it comes from Vítkov at 17:22 (245 + 240 + 233).'),
'241': L(X('241', R(O, V, '12:53', road='14:14'), R(V, O, '12:38', road='14:51'), every=80),
         X('241 Zálužné', R(O, V, '15:04', road='15:04'), R(V, O, '13:37', road='13:37')),
         X('241 Lipina', R(O, LIP, '14:28 15:59'), R(LIP, O, '15:01 16:34', lay=0)), core=[O, MEL, V],
    note='Opava – Štáblovice – Melč – Vítkov. Simplified: every 80 minutes by Radkov both ways; real trips that end at Štáblovice or Melč run all the way here. 241 Zálužné is the road by Mokřinky and Zálužné, the real 15:04 from Opava and 13:37 from Vítkov (the 15:15 back goes by Radkov here); '
         '241 Lipina is the short line to Lipina, two rounds: the real 14:28 and 15:59 from Opava; the 15:59 really goes on from Lipina to Melč, here the bus goes back. Zálužné and Lipina have no other bus. 241 no longer stops at Opava, Psychiatrická léčebna.'),
'242': L(X('242', R(O, V, '16:33', road='14:35'), R(V, O, '15:33', road='14:15'), every=60), core=[O, BRE, V],
    note='Opava – Hradec – Březová – Větřkovice – Vítkov. Simplified: every hour; the real buses run at uneven times, and one trip each way (Opava 14:45, Vítkov 14:30) is a fast bus with few stops. '
         'Březová, střed has no bus until 28 Feb 2027 (works).'),
'243': L(X('243', R(O, BU, '12:25 16:37'), R(BU, O, '12:10 6:35')), core=[O, MEL, BU],
    note='Opava – Melč – Kružberk – Budišov, two trips each way. It no longer stops at Opava, Psychiatrická léčebna.'),
'244': L(X('244', R(OV, BRA, '4:54'), EMPTY(BRA, HSK, 5), R(HSK, OV, '14:20')), core=[HSK, OV],
    note='The school bus from Hradec by Chvalíkovice and Raduň to Opava, 1 bus. Out it is the early bus to Branka, továrna; from there it runs empty to the school.'),
'245': L(X('245', R(O, BEN, '14:08 15:28'), R(BEN, O, '14:35 15:55')),
         X('245 + 262', R(O, BEN, '12:48'), R(BEN, ZAM, '13:15'), R(ZAM, BEN, '13:52'), R(BEN, BRA, '14:05'), ON(BRA, O, '262', road='14:20')), core=[O, BEN],
    note='Opava – Hradec – Benkovice. 245 + 262 is one early-afternoon bus: to Benkovice, to the castle and back, and to Opava; that last trip runs on at Branka, továrna as 262 by Otice, Rybníčky with the passengers on board. '
         'The 18:23 from Opava runs on as 240 and 233 to Vítkov; it is on 240.'),
'246': L(X('246', R(O, KUN, '16:33', road='16:30'), R(KUN, O, '14:35', road='14:35', add=[('Jakartovice, Deštné, rozcestí', MLA, 4, 2)]), every=60),
         X('246 Dolní Životice', R(O, DZ, '13:18 14:18'), R(DZ, O, '13:47 14:47', lay=0)), core=[O, DZ, KUN],
    note='Opava – Litultovice – Jakartovice – Hořejší Kunčice. Simplified: every hour, all the way; the real buses run at uneven times and some turn at Litultovice, Hlavnice or Jakartovice. Both ways by Mladecko, točna, as three of the five real buses back do. '
         'Two trips in the early afternoon turn at Dolní Životice (246 Dolní Životice).'),
'247': L(X('247', R(O, KRU, '15:00 18:40'), R(KRU, O, '12:25 16:46', road='4:05')),
         X('247 + 233', R(LIT, MOR, '13:30'), R(MOR, MEL, '13:45', line='233', lay=0), EMPTY(MEL, O, 32), R(O, MOR, '11:55'), R(MOR, LIT, '12:53', lay=1)),
         X('247 + 267', R(O, JEZ, '15:39'), R(JEZ, O, '16:15', line='267', lay=1), R(O, NL, '17:00'), R(NL, O, '18:02', line='267')), core=[O, LIT, MOR, KRU],
    note='Opava – Stěbořice – Litultovice – Moravice – Kružberk. The real 15:00 from Opava ends at Moravice; back, the real 17:00 starts at Moravice and the 12:57 at Litultovice; here all run from and to Kružberk. '
         '247 + 233 is one bus on the short trips: Litultovice – Moravice as 247, on to Melč as 233 (in reality everyone changes at Moravice), then empty to Opava and as the 247 of 11:55 to Moravice, and back to Litultovice. '
         '247 + 267 is one bus that goes out as 247 and comes back as 267 by Dolní Životice, first from Jezdkovice, rozcestí, then from Nové Lublice.'),
'248': L(X('248', R(O, SHE, '14:53', road='13:53'), R(SHE, O, '15:47', road='14:45'), every=60),
         X('248 + 249 Stěbořice', R(ARB, STS, '13:30'), ON(STS, MIL, '248', road='13:40'), R(MIL, STS, '13:45', lay=1), R(STS, STS, '13:55', line='249', core_to=JAM, rt=15, stops=[STS, JAM, 'Stěbořice, Nový Dvůr, Březová', STS]),
           EMPTY(STS, ARB, 6)), core=[O, STS, SHE],
    note='Opava – Stěbořice – Hlavnice – Svobodné Heřmanice. Simplified: every hour; the real buses skip some hours. 248 + 249 Stěbořice is the school bus around Stěbořice: to Milostovice and back as 248, then the loop by Jamnice as 249.'),
'249': L(X('249', R(O, VHA, '15:02', road='15:02'), R(VHA, O, '15:52', road='15:50'), every=90),
         X('249 + 260 školní', R(NEP, KAM, '13:07', line='250'), EMPTY(KAM, VHS, 10), R(VHS, TAB, '13:28'), ON(TAB, VHS, '249', road='13:35'), R(VHS, MAL, '13:45', line='260'), ON(MAL, VHS, '260', road='13:49'), EMPTY(VHS, NEP, 16)), core=[O, VHA],
    note='Opava – Jamnice – Sádek – Velké Heraltice. Simplified: every 90 minutes with one bus; the real 14:48 from Opava turns at Jamnice. 249 + 260 školní is one school bus: Neplachovice – Kamenec as 250, then from the Velké Heraltice school to Tábor and back as 249 '
         'and to Malé Heraltice and back as 260. The loop at Stěbořice is on 248, the 15:00 to Tábor on 250.'),
'250': L(X('250 Úblo', R(O, UBL, '15:40'), R(UBL, O, '16:27', lay=1)),
         X('250 Krnov', R(O, KRN, '16:32'), R(KRN, O, '18:25')),
         X('250 + 260 + 249', R(O, NEP, '13:45'), ON(NEP, KAM, '250'), ON(KAM, SHE, '260'), R(SHE, VHA, '14:48', line='260'), ON(VHA, TAB, '249'), ON(TAB, HOL, '250'), R(HOL, O, '15:38')), core=[O, UBL, KRN],
    note='Opava – Neplachovice – Brumovice, Úblo or Krnov, one afternoon trip each. 250 + 260 + 249 is one school bus that changes number on the way with the passengers on board: Opava – Neplachovice – Kamenec as 250, '
         'to Svobodné Heřmanice and Velké Heraltice as 260, to Tábor as 249, to the Holasovice nursery school and back to Opava as 250. The earlier school trip Neplachovice 13:07 – Kamenec is on 249.'),
'251': L(X('251', R(O, CHL, '12:33', road='14:35'), R(CHL, O, '15:05'), every=60), core=[O, CHL],
    note='Opava – Velké Hoštice – Chlebičov, 24 minutes. Simplified: every hour with one bus; the real buses skip some hours and have one more at 15:05 from Opava.'),
'252': L(X('252 + 255', R(O, KOB, '12:35', road='16:25'), ON(KOB, CHU, '255', road='17:09'), R(CHU, KOB, '13:48', line='255', road='14:18'), ON(KOB, O, '252', road='14:45'), every=120),
         X('252 + 255 Třebom', R(O, KOB, '18:25'), ON(KOB, TRE, '255', road='19:09'), R(TRE, KOB, '16:20', line='255'), ON(KOB, O, '252')),
         X('252', R(O, KOB, '12:47', road='16:25'), R(KOB, O, '12:05', road='19:45'), every=90), core=[O, KOB, CHU, TRE],
    note='Opava – Kravaře – Štěpánkovice – Kobeřice. Through the day buses run on at Kobeřice as 255 without a change: to Chuchelná (252 + 255, simplified to every 2 hours) or to Třebom, one afternoon trip each way (252 + 255 Třebom). '
         'The other buses end at Kobeřice or Štěpánkovice: 252, simplified to every 90 minutes with one bus, all to Kobeřice.'),
'253': L(X('253', R(O, KOB, '14:30', road='14:30'), R(KOB, O, '14:20', road='15:20'), every=60),
         X('253 Vrbka', R(O, VRB, '14:20', road='14:20'), R(VRB, O, '15:04', road='15:00'), every=80), core=[O, KOB, VRB],
    note='Opava – Oldřišov – Hněvošice – Kobeřice, and 253 Vrbka to Služovice, Vrbka. Simplified: Kobeřice every hour, Vrbka every 80 minutes with one bus; the real buses run at uneven times.'),
'254': L(X('254', R(O, CHU, '14:28', road='16:28'), R(CHU, O, '14:30'), every=60), core=[O, BOR, CHU],
    note='Opava – Kravaře – Bolatice – Chuchelná. Simplified: every hour, all the way; some real buses turn at Bolatice, Borová. The real 14:38 from Opava runs on at Chuchelná at 15:31 as 292 to Bělá without a change; '
         'both are departures of the lines as they stand (254 at 14:28, 292 Strahovice through Chuchelná at 15:40). The 14:40 from Bolatice to Strahovice is on 281 (281 + 254).'),
'256': L(X('256', R(O, PIS, '14:11'), R(PIS, O, '15:10', core_to=DBK, road='6:30')),
         X('256 Kouty', R(O, OLS, '14:02', road='14:02'), R(OLS, O, '14:30', lay=0)), core=[O, OLS, PIS],
    note='One afternoon trip to Píšť and one to Kravaře, Kouty. The real 15:10 from Píšť ends at Dolní Benešov; here it runs on to Opava by the road of the morning bus.'),
'257': L(X('257', R(O, OLS, '12:00 14:10'), R(OLS, O, '12:45 8:05', road='12:45')),
         X('257 Suché Lazce', R(OLS, SUL, '15:00'), R(SUL, OLS, '15:30', lay=1)),
         X('257 + 285 + 270', R(O, STI, '12:37'), ON(STI, POR, '285'), R(POR, MOK, '15:49', line='285', core_to=MHZ, ext=[(MOK, 1)]), ON(MOK, O, '270')), core=[O, STI, OLS],
    note='Opava – Štítina – Kravaře, Kouty. 257 Suché Lazce is the short trip Kouty – Suché Lazce and back. The 12:37 from Opava runs on at Štítina as 285 to Ostrava, Poruba without a change; back it is the 15:49 from Poruba (257 + 285 + 270). '
         'The real 15:49 ends at Mokré Lazce; the run on to Opava as 270 is added here and has no real bus, only the morning bus goes on that way.'),
'259': L(X('259', R(KUN, LIK, '12:15'), EMPTY(LIK, MLA, 6), R(MLA, LIK, '13:15'), ON(LIK, BRT, '259', road='13:25'), R(BRT, LIS, '13:47'), ON(LIS, KUN, '259', road='14:00'),
           R(KUN, LIK, '14:42', road='14:42'), ON(LIK, BRT, '259', road='15:35'), EMPTY(BRT, KUN, 25)),
         X('259 Hlavnice', R(LIK, HLA, '12:44'), R(HLA, LIT, '12:51', lay=0), EMPTY(LIT, LIK, 1)), core=[KUN, LIK, BRT],
    note='The school buses around Litultovice. 259 is one bus: Hořejší Kunčice – Litultovice, then Mladecko – Litultovice – Bratříkovice, Bratříkovice – Litultovice – Hořejší Kunčice and back to Bratříkovice. '
         '259 Hlavnice is the short trip from Litultovice to Hlavnice and back.'),
'260': L(X('260', R(O, BRN, '12:22', road='18:37'), R(BRN, O, '12:20', road='20:16'), every=90),
         X('260 + 920', R(O, BRZ, '15:06'), ON(BRZ, RYM, '920', road='16:21'), R(RYM, O, '17:02', line='920')), core=[O, VHA, HB, BRN],
    note='Opava – Velké Heraltice – Horní Benešov – Bruntál. Simplified: every 90 minutes, all the way; many real buses run only to or from Velké Heraltice or Horní Benešov. The 15:06 from Opava runs on at Bruntál as 920 to Rýmařov '
         'with the passengers on board (260 + 920). The school trips to Svobodné Heřmanice are on 250, those to Malé Heraltice on 249.'),
'261': L(X('261', R(O, NJ, '12:15', road='12:15'), R(NJ, O, '12:15', road='16:35'), every=80), core=[O, BRE, FN, NJ],
    note='Opava – Hradec – Březová – Fulnek – Nový Jičín, the trips of both operators. Simplified: every 80 minutes, all the way, straight between Fulnek and Kunín both ways; three real buses go by Hladké Životice, which 614 serves every hour (Novojičínsko page). '
         'The 13:14 from Březová to Fulnek is the 234 bus running on (on 234). Until 28 Feb 2027 the line skips Březová, střed (works) and stops at Šenov u Nového Jičína, Jeremenkova.'),
'262': L(X('262', R(O, BIL, '16:40', road='14:43'), R(BIL, O, '17:22', road='15:45'), every=60), core=[O, SKR, BIL],
    note='Opava – Hradec – Skřipov – Bílovec. Simplified: every hour, all the way, out by Slatina and back by Výškovice, kaple; a few real buses take the other road, and four trips turn at Bohučovice, Jakubčovice or Hrabství. '
         'The 14:20 from Branka, továrna is the 245 bus running on (on 245). 262 no longer stops at Opava, Psychiatrická léčebna.'),
'263': L(X('263', R(O, TES, '12:14', road='12:14'), R(TES, O, '12:05', road='12:05'), every=90), core=[O, HLT, PUS, TES],
    note='Opava – Hrabyně – Budišovice – Pustá Polom – Těškovice. Simplified: every 90 minutes, all the way, by Hlubočec both ways; many real buses turn at Budišovice or Pustá Polom. It stops at Opava, Praskova and not at Dolní náměstí, '
         'where four real buses go. The 12:05 from Těškovice is the 692 bus of 11:45 from Bílovec running on without a change; 692 is on the Novojičínsko page.'),
'264': L(X('264', R(O, TES, '14:21 15:01 16:44', road='14:21'), R(TES, O, '13:30 15:30 16:03', road='16:03')),
         X('264 Suché Lazce', R(O, TES, '14:11', road='6:12'), R(TES, O, '12:40', road='12:40')), core=[O, HLT, PUS, TES],
    note='Opava – Podvihov – Hlubočec – Pustá Polom – Těškovice, the real trips. The real 13:30 from Těškovice goes by Suché Lazce; the 15:30 is the bus going back for the 16:44. '
         '264 Suché Lazce is the road by Suché Lazce and Podvihovský mlýnek, one bus; the real 14:11 ends at Pustá Polom.'),
'270': L(X('270', R(O, SVI, '13:22', road='15:19'), R(SVI, O, '13:23', road='16:26'), every=90), core=[O, SVI],
    note='Opava – Hrabyně – Velká Polom – Ostrava, Svinov, the trips of both operators. Simplified: every 90 minutes; the real buses run five times each way in 12:00–20:00, at uneven times. '
         'Two of the five stop at Opava, Globus, where the town lines stop all day; here none does.'),
'275': L(X('275', R(O, HLU, '12:20 14:33 15:33', road='14:33'), R(HLU, O, '14:47 4:47 10:57', road='14:47')), core=[O, HLU],
    note='Opava – Kravaře – Dolní Benešov – Hlučín, three buses from Opava in the afternoon, as in reality, and back at 14:47. Simplified: the real 15:21 leaves at 15:33, when the bus from Hlučín is back, so 2 buses are enough. The other two departures from Hlučín are morning ones.'),
'678': L(X('678', R(SVI, V, '12:45', road='16:35'), R(V, SVI, '13:01', road='16:25'), every=80),
         X('678 Fulnek', R(SVI, FN, '5:15 15:55', road='5:15'), R(FN, SVI, '14:20 9:55', road='14:20')), core=[SVI, BIL, FN, V],
    note='Ostrava, Svinov – Klimkovice – Bílovec – Fulnek – Vítkov, the trips of both operators. Simplified: every 80 minutes, all the way, by Poruba. 678 Fulnek is one bus for the trips that turn at Fulnek: it stops at Bravantice, Lidl both ways and comes back by Polanka. '
         'The 14:20 from Fulnek runs on at Svinov as the 15:17 of 920 to Rýmařov without a change.'),
'920': L(X('920', R(SVI, RYM, '12:03', road='19:02', add=[('Malá Štáhle, restaurace', JMT, 2, 0)]), R(RYM, SVI, '12:48', road='17:32', add=[('Rýmařov, závod RD', JMT, 3, 0)]), every=90),
         X('920 Šumperk', R(SVI, SUM, '14:17 16:47 10:17'), R(SUM, SVI, '12:35 14:35 18:35')), core=[SVI, O, BRN, RYM, SUM],
    note='Ostrava, Svinov – Opava – Bruntál – Rýmařov, and three times each way on to Šumperk (920 Šumperk), the trips of both operators. Simplified: 920 every 90 minutes, all the way, by Rýmařov, Jamartice, hřbitov as the real buses between Bruntál and Rýmařov; '
         'many real buses run only Opava – Bruntál, Opava – Rýmařov or Bruntál – Rýmařov. The 15:17 from Svinov, here at 15:03, is the 678 bus from Fulnek running on without a change; the 16:21 from Bruntál is the 260 bus (260 + 920, on 260). '
         'Bruntál, nemocnice, where the buses that end at Bruntál stop, is on the Bruntálsko page.'),
'923': L(X('923', R(O, OLO, '14:20'), R(OLO, O, '18:00')), core=[O, OLO], note='Opava – Dvorce – Šternberk – Olomouc, 1 bus. The Opava 17:30 and Olomouc 14:30 are run by another operator; a line of Olomoucký kraj.'),
'281': L(X('281', R(MU, TRE, '14:15', road='13:40'), R(TRE, SB, '14:58', road='17:16'), EMPTY(SB, MU, 2), every=60),
         X('281 Kobeřice', R(MU, KOB, '12:48', road='15:45'), R(KOB, SB, '13:47', road='20:00'), EMPTY(SB, MU, 2), every=120),
         X('281 + 254', R(DBZ, BOL, '14:30'), ON(BOL, STR, '254', road='14:40'), R(STR, BON, '4:58', line='254'), ON(BON, HLU, '281', road='5:15'), EMPTY(HLU, DBZ, 9)), core=[TRE, KOB, HLU, SB],
    note='Třebom – Kobeřice – Bolatice – Hlučín – Ostrava. Simplified: every hour, all the way, by Strahovice both ways: out the real 15:45 and 16:10 end there, back the real 17:16 and 19:37 from Třebom go through. 281 Kobeřice runs every 2 hours with one bus by Bolatice, Borová to Kobeřice, where the real 12:45 ends; '
         'the real short trips to Borová start at Hlučín (13:40, 14:40, 15:10; the last two are 075 buses going on). The 14:30 from Dolní Benešov runs on at Bolatice as 254 to Strahovice without a change, and the morning bus back does the same (281 + 254).'),
'282': L(X('282', R(MU, PIS, '14:15', road='14:50'), R(PIS, SB, '15:55', road='15:55'), EMPTY(SB, MU, 2), every=160),
         X('282 Hlučín', R(HLU, PIS, '12:58', road='16:10'), R(PIS, HLU, '12:25', road='17:55'), every=90), core=[PIS, ZAV, HLU, SB],
    note='Píšť – Bohuslavice – Hlučín – Ostrava. Simplified: every 160 minutes with one bus; three real buses leave Ostrava in the afternoon (14:15, 14:50, 16:51) and one leaves Píšť (15:55). 282 Hlučín runs between Hlučín and Píšť every 90 minutes, also with one bus; two real trips each way turn at Závada. '
         'The 13:36 of 292 from Strahovice runs on at Píšť as the 13:55 of 282 to Dolní Benešov without a change; here that is 282 Hlučín.'),
'283': L(X('283', R(KOB, SB, '18:48'), EMPTY(SB, MU, 2), R(MU, KOB, '21:05')), core=[KOB, HLU, SB],
    note='Kobeřice – Štěpánkovice – Kravaře – Hlučín – Ostrava, two trips a day: Kobeřice 18:48 and Ostrava 21:05.'),
'284': L(X('284', R(HLU, SVO, '14:35', road='16:15'), R(SVO, HLU, '13:36', road='16:24'), every=90), core=[HLU, SVO],
    note='Hlučín – Kravaře – Štěpánkovice. Simplified: every 90 minutes both ways with one bus; five real buses leave Hlučín in 12:00–20:00, at uneven times, and one comes back.'),
'285': L(X('285', R(POR, STI, '15:09', road='15:09'), R(STI, POR, '15:50', road='14:53'), every=60), core=[POR, DOB, SMO, STI],
    note='Ostrava, Poruba – Dobroslavice – Háj ve Slezsku – Štítina, the trips of both operators. Simplified: every hour, all the way; the real buses turn in part at Dobroslavice, Smolkov or Mokré Lazce. '
         'The 13:03 from Štítina is the 257 bus running on (on 257).'),
'290': L(X('290', R(SB, HAT, '14:44 14:59 15:24 15:54', pre=MU), R(HAT, SB, '14:47 15:31 16:07 16:37'), every=120, window=['14:40', '16:40']), core=[HAT, HLU, SB], anchor='15:10',
    note='Hať – Hlučín – Ostrava, Přívoz, every 2 hours with four departures each way and 4 buses, as built. In 14:40–16:40 they are the real ones. It leaves Muglinovská 3 minutes after the real minute; on the minute, a bus that comes in at 17:20 '
         'would have to leave at 17:21, and the line would need a fifth bus. The 16:24 from Ostrava takes a bus home to Hať and has no departure here.'),
'292': L(X('292', R(MU, CHZ, '15:30', notvia=[STR]), R(CHZ, SB, '14:21'), EMPTY(SB, MU, 2), every=160),
         X('292 Strahovice', R(MU, STR, '14:30', via=[CHZ]), R(STR, SB, '15:36', road='16:43'), EMPTY(SB, MU, 2), every=160),
         X('292 B', R(MU, STR, '13:26', road='18:46'), R(STR, SB, '14:57', road='18:53'), EMPTY(SB, MU, 2), every=160),
         X('292 Hlučín', R(HLU, STR, '14:00 14:30 18:10', road='4:50'), R(STR, HLU, '13:36 16:43 19:53', road='19:53')), core=[CHZ, STR, PIS, HLU, SB],
    note='Ostrava – Hlučín – Píšť – Bělá, half the buses to Chuchelná (292) and half to Strahovice (292 Strahovice, 292S in the game); both are built and every 160 minutes. The real line runs more often, so two lines are new: '
         '292 B, one more bus every 160 minutes between them, and 292 Hlučín, the real trips that start at Hlučín. Simplified: all of them run all the way; some real ones turn at Vřesina or Píšť. '
         'The 13:36 from Strahovice runs on at Píšť as 282 to Dolní Benešov without a change; the 15:31 from Chuchelná to Bělá is the 254 bus running on, here 292 Strahovice at 15:40.'),
'293': L(X('293', R(HLU, BOA, '13:55'), R(BOA, HLU, '14:47', road='16:22'), every=120),
         X('293 ŽD', R(HLU, ZDV, '13:05'), R(ZDV, HLU, '14:13')), core=[HLU, RIC, BOA],
    note='Hlučín – Markvartovice – Šilheřovice – Bohumín. Simplified: every 2 hours with one bus. 293 ŽD is the bus for the shift change at the ŽD works.'),
}
# ------------------------------------------------------------------ Opava, the town network
PRA, PDV, DIV, VLA, KSK = 'Opava, Praskova', 'Opava, Podvihov Na Nové', 'Opava, Divadlo', 'Opava, Vlaštovičky', 'Opava, Kylešovice, škola'
SUS, KAR, LIL, GLO, DNA = 'Opava, Kylešovice, SÚS', 'Opava, Vávrovice, Karlovec', 'Opava, Liliová', 'Opava, Globus', 'Opava, Dolní náměstí'
DRZ, KOU, SLA, CHV, MHO = 'Opava, Vávrovice, Držkovice', 'Opava, Koupaliště', 'Slavkov', 'Chvalíkovice', 'Opava, Malé Hoštice'
OTI, PRE, RAD, TEV, DBR = 'Otice, kaple', 'Opava, Suché Lazce, Přerovec', 'Raduň, škola', 'Opava, Komárov, TEVA 2', 'Opava, Dobrovského'
CITY = {
'211': L(X('211', R(PRA, PDV, '15:27', via=[GLO], road='17:28'), R(PDV, PRA, '16:00', road='16:59'), every=60),
         X('211 špička', R(PRA, PDV, '14:45', road='14:45'), R(PDV, PRA, '15:19', road='15:19')), core=[PRA, PDV],
    note='Praskova – Komárov – Podvihov. Simplified: every hour with one bus, by Globus, where not all real buses stop. 211 špička is the extra peak trip each way.'),
'212': L(X('212', R(DIV, VLA, '16:14', road='16:02'), R(VLA, DIV, '15:06', road='15:08'), every=40), core=[DIV, MIL, VLA],
    note='Divadlo – Jaktař – Milostovice – Vlaštovičky. Simplified: every 40 minutes, all to Vlaštovičky; half the real buses turn at Milostovice, two stops before.'),
'214': L(X('214', R(DBR, TEV, '13:03'), R(TEV, PRA, '6:15'), EMPTY(PRA, DBR, 10)), core=[DBR, TEV],
    note='The shift bus from Kateřinky to the TEVA works at Komárov: Dobrovského 13:03, the same minute as the real 5:03; back to Praskova after the shift change. 1 bus.'),
'215': L(X('215', R(LIL, GLO, '16:46', road='16:45'), R(GLO, LIL, '16:16', road='16:14'), every=40), core=[LIL, KSK, GLO],
    note='Liliová – Divadlo – Praskova – Kylešovice – Globus. Simplified: every 40 minutes, all to Globus; about half the real buses turn at Kylešovice, škola.'),
'216': L(X('216', R(DNA, DRZ, '14:57', via=['Opava, Vávrovice, OPAVIA'], road='13:05'), R(DRZ, DNA, '14:02', road='15:01'), every=30), core=[DNA, DRZ],
    note='Dolní náměstí – Jaktař – Vávrovice – Držkovice. Simplified: every 30 minutes, always by OPAVIA; the real buses run every 25 to 40 minutes, some of them by OPAVIA.'),
'217': L(X('217', R(KOU, SLA, '17:04', road='17:04', lay=1), R(SLA, KOU, '17:25', road='17:25', lay=1), every=60),
         X('217 Divadlo', R(DIV, SLA, '12:44 14:38 15:43', road='15:43', lay=1), R(SLA, DIV, '13:00 14:53 15:58', road='14:53', lay=1)),
         X('217 Otice', R(DIV, SLA, '15:25', road='7:10'), R(SLA, DIV, '14:12', road='14:12')), core=[KOU, DIV, SLA],
    note='Koupaliště – Divadlo – Slavkov. Simplified: every hour with one bus, all the way; in the early afternoon the real buses run only from Divadlo and more often, so 217 Divadlo adds the trips between the hours. '
         'One afternoon trip from Slavkov runs by Otice, statek and Slavkovská, which have no other bus (217 Otice); the real one out that way is at 7:10.'),
'218': L(X('218', R(KOU, CHV, '15:11'), R(CHV, KOU, '13:09'), every=40),
         X('218 Dolní náměstí', R(KOU, DNA, '12:51', road='13:00'), R(DNA, KOU, '13:10', road='12:12'), every=80), core=[KOU, DNA, PRA, CHV],
    note='Koupaliště – Praskova – Kylešovice – Raduň – Chvalíkovice. Simplified: every 40 minutes, all the way; the real buses run every 25 to 60 minutes. Between every second pair of them a bus runs only Koupaliště – Dolní náměstí (218 Dolní náměstí, every 80 minutes).'),
'219': L(X('219', R(MHO, OTI, '15:46'), R(OTI, MHO, '15:42'), every=30), core=[MHO, PRA, OTI],
    note='Malé Hoštice – Praskova – Otice. Simplified: every 30 minutes, as the real buses run in 13:12–16:42; at midday and in the evening they are fewer.'),
'222': L(X('222', R(RAD, PDV, '12:49 14:05'), R(PDV, RAD, '13:48 7:00')), core=[RAD, PDV], note='The school bus Raduň – Podvihov, 1 bus.'),
'223': L(X('223', R(PRA, TEV, '21:27'), R(TEV, PRA, '14:13')), core=[PRA, TEV],
    note='The shift bus Praskova – Kylešovice – TEVA works: back from the works at 14:13; out at 13:27, the minute of the real 21:27. 1 bus.'),
}
BIV, HRB, KAT, ALB, JAKT, ENG = 'Opava, Kylešovice, Bílovecká', 'Opava, Městský hřbitov', 'Opava, Kateřinky', 'Opava, Albert hypermarket', 'Opava, Jaktař', 'Opava, Englišova'
CITY.update({
'201': L(X('201', R(BIV, HRB, '16:07'), R(HRB, BIV, '16:09'), every=12), core=[BIV, PRA, HRB],
    note='Trolleybus Kylešovice, Bílovecká – Praskova – Městský hřbitov, every 12 minutes in the afternoon. At 12:40 a bus goes on at Praskova as 203 to Globus; at 18:19 and 19:11 at Praskova and at 18:35 at Divadlo one of 203 goes on as 201 to Bílovecká.'),
'202': L(X('202', R(KAT, ALB, '16:07'), R(ALB, KAT, '16:02'), every=12), core=[KAT, DIV, ALB],
    note='Trolleybus Kateřinky – Divadlo – Albert hypermarket, every 12 minutes in the afternoon. At 18:12 and 18:25 a bus from Kateřinky goes on at Holasická as 204.'),
'203': L(X('203', R(GLO, JAKT, '16:07'), R(JAKT, GLO, '16:11'), every=12), core=[GLO, DIV, JAKT],
    note='Trolleybus Globus – Divadlo – Jaktař, every 12 minutes in the afternoon. At 18:19 and 19:11 at Praskova and at 18:35 at Divadlo a bus goes on as 201 to Kylešovice, Bílovecká; at 12:40 one of 201 goes on at Praskova as 203 to Globus.'),
'204': L(X('204', R(KSK, ENG, '16:00 16:24 16:36'), R(ENG, KSK, '16:09 16:33 16:57'), every=60), core=[KSK, PRA, ENG],
    note='Trolleybus Kylešovice, škola – Praskova – Englišova, three trips an hour. It leaves the wire on Vrchní street and at Kylešovice, škola, so its trolleybuses have batteries or a diesel generator. At 18:17 and 18:30 a bus of 202 from Kateřinky goes on at Holasická as 204 to Kylešovice, Bílovecká.'),
'213': L(X('213', R(SUS, KAR, '16:26'), R(KAR, SUS, '16:26'), every=30), core=[SUS, DIV, KAR],
    note='Kylešovice, SÚS – Divadlo – Vávrovice, Karlovec, every 30 minutes from both ends at :26 and :56.'),
'220': L(X('220', R(PRA, PRE, '16:15 16:40'), R(PRE, PRA, '16:12 16:50'), every=60), core=[PRA, PRE],
    note='Praskova – Komárov – Suché Lazce, Přerovec, two trips an hour each way. About half the real buses also stop at Globus; here none does, and 203, 211 and 215 stop there.'),
})

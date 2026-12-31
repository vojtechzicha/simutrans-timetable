# MHD Přerov and MHD Hranice (run by set_lines.py, which holds the helpers)
for L_ in ('925101', '925102', '925103', '925104', '925105', '925106', '925107', '925108', '925115'): TOWN[L_] = ('Přerov',)
for L_ in ('926001', '926002', '926003', '926004', '926008'): TOWN[L_] = ('Hranice',)

# ======================================================================================================== MHD Přerov
CUR = '925101'; PS, NB, KZ = 'Přerov, Předmostí, škola', 'Přerov, nemocnice brána', 'Přerov, Kozlovice, točna'
line(CUR, [PS, PAN, NB, KZ],
 'Předmostí – bus station – hospital, on to Kozlovice or to the hospital gate, each once an hour, so every half hour between Předmostí and the hospital. Line 8 adds a bus to the gate by Polní. '
 'Simplified: the real buses to the gate run in bursts, two or three an hour at school and shift times and none in others.',
 two('101 Kozlovice', 60, 1, row(PS, KZ, '12:00', 69), row(KZ, PS, '12:32', 74), 'Kozlovice really leaves at :34; two minutes earlier the bus has time to turn in Předmostí.'),
 two('101 nemocnice', 60, 1, row(PS, NB, '12:30', 49), row(NB, PS, '12:58', 54), n2='the hospital gate'))

CUR = '925108'
line(CUR, [PS, 'Přerov, Polní', NB],
 'Předmostí – Polní – bus station – hospital gate, a school and shift line and the only bus of Polní. Simplified: the three real trips from Předmostí and the four back run between 13:21 and 17:30; here a bus runs all day, and with 101 nemocnice it gives the gate as many buses as it really has. In the afternoon the real buses probably change between 1 and 8 at the gate and in Předmostí.',
 two('108', 80, 1, row(PS, NB, '12:50', 65), row(NB, PS, '13:23', 58), n2='the hospital gate'))

CUR = '925102'; VI, STR = 'Přerov, Vinary, restaurace', 'Přerov, strojírny'
line(CUR, [VI, PS, PAN, STR],
 'Vinary – Předmostí – bus station every half hour: one bus an hour goes by Lipnická, the other takes the direct road and runs on to strojírny. Simplified: the real buses leave Vinary 15 to 70 minutes apart; a third of them call at Lýsky, here all do, and only four each way run to strojírny. '
 'Line 12 has a card of its own.',
 two('102', 60, 1, row(VI, PAN, '12:40', 57), row(PAN, VI, '12:08', 38)),
 two('102 strojírny', 60, 1, row(VI, STR, '12:10', 47), row(STR, VI, '12:40', 40), 'Four real buses each way run there, between 13:15 and 15:40.'))

CUR = '925103'; LO, HE = 'Přerov, Lověšice, točna', 'Přerov, Henčlov, náves'
line(CUR, [LO, PAN, HE],
 'Lověšice – Újezdec – bus station every 40 minutes, every second bus on to Henčlov. Simplified: the real buses leave 20 to 50 minutes apart, and none goes to Henčlov after 16:00; line 12 to the hospital and Vinary has a card of its own.',
 two('103', 80, 1, row(LO, PAN, '13:25', 41), row(PAN, LO, '12:44', 38)),
 two('103 Henčlov', 80, 1, row(LO, HE, '12:45', 33), row(HE, LO, '13:14', 32)))

CUR = '925104'; HZ, KV = 'Přerov, HZS', 'Přerov, Kopaniny, výstaviště'
line(CUR, [HZ, 'Přerov, Palackého', KV],
 'HZS – Želatovská – Palackého – Kopaniny every half hour all day, out by Svépomoc, back by Šířava. In Kopaniny the real bus turns at once; here it has two minutes. Every bus back calls at Kopaniny, ZTŠ, as four real ones do in the afternoon.',
 two('104', 30, 2, row(HZ, KV, '12:05', 45), row(KV, HZ, '12:02', 46)))

CUR = '925105'; DL = 'Přerov, Dluhonice, točna'
line(CUR, [PAN, 'Přerov, nemocnice Meopta', DL],
 'A loop from the bus station by Palackého, the cemetery and the Meopta hospital every 15 minutes. At 11:45, 13:45 and 18:15 line 15 goes on from the loop to the chemical works and Dluhonice, and five minutes after it has come line 5 leaves there, '
 'probably the same bus; neither has a trip the other way, so the two are one line. Simplified: at 13:45 and 18:15 a loop leaves together with line 15, where really only line 15 goes, and the loops run on after the last real one at 18:30.',
 sim('105', 15, 3, 'Every 15, 3 buses: a one-way loop from the bus station at :00, :15, :30 and :45, 36 minutes. At 13:45 and 18:15 the real bus is the one to Dluhonice.', row(PAN, PAN, '12:00', 117, core_to='Přerov, nemocnice Meopta')),
 sim('115 + 105 Dluhonice', 480, 1, 'Every 480, 1 bus, on the real minutes: Přerov bus station 11:45, 13:45 and 18:15 as line 15 round the loop to the chemical works and Dluhonice, 37 minutes; Dluhonice 12:27, 14:27 and 18:57 as line 5, 39 minutes. The 11:45 comes round again at 19:45, where no real bus leaves.',
     row(PAN, DL, ['11:45', '13:45', '18:15'], 11, L='925115'), row(DL, PAN, ['12:27', '14:27', '18:57'], 95)))
CUR = '925115'
line(CUR, [PAN, DL], 'Bus station – the loop – chemical works – Dluhonice, three trips from midday to the evening (11:45, 13:45, 18:15). Typed on the card of 5, which brings the bus back.')

CUR = '925106'
line(CUR, [PAN, KV], 'Bus station – Palackého – Kopaniny. Simplified: the real line runs every half hour, but only until 15:51; here six buses each way are spread over the whole afternoon. The way back is that of the real 14:40 and 15:40 by Palackého; three others go by the two bridges.',
 two('106', 80, 1, row(PAN, KV, '12:40', 23), row(KV, PAN, '12:52', 24)))

CUR = '925107'; ZE = 'Přerov, Žeravice, náves'
line(CUR, [PAN, PS, ZE], 'Bus station – Předmostí – Čekyně – Žeravice, one bus back and forth every hour. Simplified: the real buses leave 55 to 80 minutes apart, and none between 16:25 and 18:50; the hourly bus also stands for two trips of 513 that go by Čekyně.',
 two('107', 60, 1, row(PAN, ZE, '12:50', 15), row(ZE, PAN, '12:22', 16)))

CUR = '925112'; TOWN[CUR] = ('Přerov',)
line(CUR, [VI, PS, PAN, 'Přerov, nemocnice', LO],
 'Vinary – Předmostí – bus station – hospital – Újezdec – Lověšice, the only bus from Lověšice and Újezdec to Předmostí and Vinary. Simplified: really an evening line, at 17:55, 18:55 and 19:53 from Vinary and at 18:53 and 19:48 from Lověšice; here one bus runs it all day.',
 two('112', 120, 1, row(VI, LO, '13:55', 1), row(LO, VI, '12:53', 4)))

# ======================================================================================================== MHD Hranice
CUR = '926001'; KA, SP = 'Hranice, Kaufland', 'Hranice, sportovní areál'
line(CUR, [KA, HAS, SP], 'Kaufland – bus station – Struhlovsko – sports ground every hour, on the real minutes; only the real 15:02 is 7 minutes later. The real 14:20 from the sports ground ends at Schäfer. The last real trips, 19:00 and 19:55, end at Struhlovsko and Motošín.',
 two('MHD Hranice 1', 60, 1, row(KA, SP, '12:55', 29), row(SP, KA, '12:21', 34), n2='the sports ground'))

CUR = '926002'; ZB, LH = 'Teplice nad Bečvou, Zbrašov', 'Hranice, Lhotka, náves'
line(CUR, [HAS, ZB, LH],
 'Lhotka – bus station – Teplice nad Bečvou, Zbrašov. The three real trips of line 5 from Lhotka to the bus station leave in the minute line 2 comes, probably the same bus, so line 5 is on this card. Simplified: every trip runs the whole way; '
 'some real ones start or end at the bus station. The one trip to Valšovice (12:40, back 13:06) is left to line 539.',
 two('MHD Hranice 2', 80, 1, row(LH, ZB, '12:17', 21, core_to='Hranice, Motošín'), row(ZB, LH, '13:01', 18, core_to=HAS)))

CUR = '926003'; SL, SCH = 'Hranice, Slavíč, škola', 'Hranice, Schäfer'
line(CUR, [SCH, HAS, 'Hranice, Drahotuše, náměstí', SL],
 'Schäfer – bus station – Drahotuše – Slavíč every hour. Five real trips run each way, one of them as line 13; the hourly bus also stands for the short trips of line 7 between the bus station and Schäfer. '
 'Simplified: every bus runs on to Schäfer, where most real ones stop at the bus station. The bus to the CTP gates is on the card of 4.',
 two('MHD Hranice 3', 60, 1, row(SCH, SL, '12:10', 7, knot=HAS), row(SL, SCH, '12:35', 8, plus=[(SCH, 2)], core_to=HAS)))

CUR = '926004'; DS, STU, JAR, CTP = 'Hranice, domov seniorů', 'Hranice, Studentská', 'Hranice, sídliště kapitána Jaroše', 'Hranice, CTP zadní brána'
line(CUR, [HAS, DS, STU, SCH],
 'Schäfer or Studentská, in turn – bus station – hospital – Masarykovo náměstí – the old people\'s home every hour; it also stands for the few trips of lines 6 and 7 to the home. Once an afternoon a bus runs from Schäfer to the CTP gates and back, partly as line 3. '
 'Simplified: the real buses take several roads. Here the buses from and to Schäfer go by Struhlovsko, as the real 14:25 and the 12:47 back do, those from and to Studentská straight. '
 'Line 7\'s four calls at Nová ulice on the way to the bus station (14:09, 14:11, 14:41 and 15:00) have no slot of their own; lines 1 and 4 run there twice an hour.',
 sim('MHD Hranice 4', 120, 1, 'Every 120, 1 bus, two ways in turn: Schäfer 12:24, 14:24, 16:24 and 18:24 → the old people\'s home, 31 minutes; from the home 13:00, 15:00, 17:00 and 19:00 → Studentská, 23 minutes; '
     'Studentská 13:26, 15:26, 17:26 and 19:26 → the home, 30 minutes; from the home 13:58, 15:58, 17:58 and 19:58 → Schäfer, 24 minutes.',
     row(SCH, DS, '14:24', 15, knot=HAS), row(DS, STU, '15:00', 10, core_to=HAS), row(STU, DS, '15:26', 9, knot=HAS), row(DS, SCH, '15:58', 12, core_to=HAS)),
 sim('MHD Hranice 4 + 3 CTP', 480, 1, 'Every 480, 1 bus, on the real minutes, for the change of shifts: Schäfer 13:18 as line 4 to sídliště kapitána Jaroše, on to the gates as line 3 (13:33 to 13:39), back 14:10 as line 3 to Schäfer, 15 minutes. '
     'Probably the same bus: line 3 leaves in the minute line 4 comes. The shift bus 929 from Odry (Novojičínsko) also stops at the gates.',
     row(SCH, JAR, '13:18', 11), on(JAR, CTP, 13, '926003', 'numbered 3 from here, the real 13:33'), row(CTP, SCH, '14:10', 16, L='926003')))

CUR = '926008'; AL = 'Hranice, Albert hypermarket'
line(CUR, [HAS, DS, AL],
 'Bus station – pošta – the old people\'s home – Hřbitovní – hospital – Albert every two hours. The real line has two trips each way, 13:05 and 15:10, back 13:35 and 15:40, and the 13:40 to the home only; the other slots stand for line 7, '
 'which joins the same stops with the home four times in the afternoon. In the afternoon it is the only bus of Partyzánská, Skalní and Sklený kopec.',
 two('MHD Hranice 8', 120, 1, row(HAS, AL, '13:07', 9), row(AL, HAS, '13:37', 10), n2='Albert'))

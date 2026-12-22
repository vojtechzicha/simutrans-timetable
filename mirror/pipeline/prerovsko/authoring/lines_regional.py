# the regional lines and the long-distance line (run by set_lines.py, which holds the helpers)
# ======================================================================================================== from Přerov
CUR = '403'; PV = 'Prostějov, autobusová stanice'; TOV = 'Tovačov, autobusová stanice'
line(CUR, [PAN, 'Brodek u Přerova, Masarykovo náměstí', 'Dub nad Moravou, náměstí', PV],
 'Přerov – Brodek – Dub nad Moravou – Prostějov, run by FTL and ARRIVA. Simplified: the four real buses each way leave at no fixed minute; a fifth, the 16:10 from Prostějov, runs by Biskupice and Klopotovice to Tovačov and has no slot of its own: from Prostějov to Tovačov there are 404, 404 Biskupice and 405 (Prostějovsko).',
 two('403', 90, 2, row(PAN, PV, '12:40', 36), row(PV, PAN, '12:40', 11)))

CUR = '501'; KJ, TV = 'Kojetín, železniční stanice', 'Tovačov, autobusová stanice'
line(CUR, [PAN, TV, 'Lobodice, točna', KJ],
 'Přerov – Troubky – Tovačov – Lobodice – Kojetín every hour. Simplified: the real buses are 45 to 115 minutes apart, and three from Kojetín and one from Tovačov run only a part of the road; here every bus runs the whole of it. The real 16:15 from Tovačov is probably the bus that comes from Olomouc as 500.',
 two('501', 60, 2, row(PAN, KJ, '12:21', 21), row(KJ, PAN, '12:24', 22)))

CUR = '502'; LI = 'Líšná, náves'
line(CUR, [PAN, 'Horní Moštěnice, Jednota', LI], 'Přerov – Horní Moštěnice – Beňov – Domaželice – Líšná, one bus back and forth. Simplified: the real buses leave 65 to 80 minutes apart.',
 two('502', 80, 1, row(PAN, LI, '12:20', 13), row(LI, PAN, '12:50', 16), n2='Líšná'))

CUR = '503'; HN = 'Horní Nětčice, rozcestí'
line(CUR, [PAN, 'Pavlovice u Přerova, rozcestí', 'Soběchleby, kostel', HN],
 'Přerov – Pavlovice – Oprostovice – Soběchleby – Horní Nětčice every hour. Simplified: two of the six real buses each way turn at Soběchleby or Oprostovice; here all run to Horní Nětčice, so the trip of 523 to Oprostovice needs no bus of its own.',
 two('503', 60, 2, row(PAN, HN, '12:45', 9, core_to='Oprostovice, restaurace'), row(HN, PAN, '12:48', 12, knot='Oprostovice, restaurace'), n2='Horní Nětčice'))

CUR = '510'; TR = 'Tršice, náměstí'
line(CUR, [PAN, 'Přerov, Penčice, Penčičky náves', TR],
 'Přerov – Čekyně – Penčice – Tršice every hour, one bus. Simplified: the real buses leave 40 to 75 minutes apart; one turns at Penčičky and the last one runs on to Lipňany, where 513 and 346 (Olomoucko) stop. The real 12:45 and 14:05 from Tršice are probably the buses that come from Olomouc as 346.',
 two('510', 60, 1, row(PAN, TR, '12:28', 27, core_to='Přerov, Penčice, Penčičky náves'), row(TR, PAN, '12:58', 38, knot='Přerov, Penčice, Penčičky náves'), n2='Tršice'))

CUR = '511'; BS, KRC = 'Brodek u Přerova, škola', 'Krčmaň, náves'
line(CUR, [PAN, 'Přerov, Dluhonice, náves', 'Císařov, u pomníku', BS, KRC],
 'Přerov – Dluhonice – Rokytnice – Císařov – Citov – Brodek, and three buses an afternoon each way to Majetín and Krčmaň. Simplified: the real short trips turn at Císařov, Citov or Brodek, here all at Brodek; every second bus out goes by Předmostí, hřbitov, as the real 13:50. The real 15:28 from Brodek by Luková and Předmostí has no slot of its own.',
 sim('511', 160, 1, 'Every 160, 1 bus, two ways out in turn: Přerov bus station 13:14, 15:54 and 18:34 → Brodek, škola, 30 minutes, back 14:01, 16:41 and 19:21; Přerov bus station 14:34, 17:14 and 19:54 by Předmostí, hřbitov, 37 minutes, back 12:41, 15:21 and 18:01. The way back takes 30 minutes.',
     row(PAN, BS, '13:14', 13, core_to='Císařov, u pomníku'), row(BS, PAN, '14:01', 18, knot='Císařov, u pomníku'),
     row(PAN, BS, '14:34', None, segs=[(15, PAN, 'Císařov, u křižovatky'), (13, 'Císařov, u křižovatky', BS)], core_to='Císařov, u pomníku'), row(BS, PAN, '15:21', 18, knot='Císařov, u pomníku')),
 two('511 Krčmaň', 480, 1, row(PAN, KRC, ['14:40', '16:10', '19:05'], 37), row(KRC, PAN, ['12:55', '15:20', '17:45'], 22), n2='Krčmaň',
     more='All real trips. Towards Krčmaň by Luková and Brodek square, back by Citov and Dluhonice; the real 19:05 goes out by Dluhonice and Citov, and the 12:55 back leaves Dluhonice out.'))

CUR = '512'; OH = 'Olomouc, hlavní nádraží'
line(CUR, [PAN, 'Velký Týnec, sokolovna', OH],
 'Přerov – Brodek – Velký Týnec – Olomouc main station, three buses each way between 11:50 and 17:55, all here on their real minutes. The real 13:58 runs on to the Olomouc bus station and the 15:41 back comes from there.',
 two('512', 480, 1, row(PAN, OH, ['11:50', '13:58', '16:55'], 7), row(OH, PAN, ['12:50', '15:41', '17:55'], 8), 'All real trips. The 11:50 comes round again at 19:50, where no real bus leaves.'))

CUR = '513'; LIP = 'Tršice, Lipňany, náves'
line(CUR, [PAN, 'Přerov, Žeravice, náves', 'Kokory, restaurace U Dohnalů', 'Nelešovice, náves', LIP],
 'Přerov – Žeravice – Kokory – Čelechovice – Nelešovice – Lipňany, one bus, close to the real minutes. Simplified: the real buses end at Nelešovice, Suchonice, Lipňany or Tršice; here all run by Suchonice to Lipňany. '
 'The school trip Lipňany 12:15 to Žeravice and back at 12:32 is left off.',
 two('513', 80, 1, row(PAN, LIP, '12:03', 15, core_to='Nelešovice, náves'), row(LIP, PAN, '12:47', 4, rt=34, ins=[('Přerov, Žeravice, Lapač', 'Přerov, Předmostí, hřbitov')], knot='Nelešovice, náves'), n2='Lipňany'))

CUR = '514'; ZL = 'Zábeštní Lhota, restaurace'
line(CUR, [PAN, 'Prosenice, náves', 'Buk, hasičská nádrž', ZL],
 'Přerov – Prosenice – Radvanice – Buk – Zábeštní Lhota, one bus. Simplified: three real buses run out and five back, one of them only from Buk, where a bus of 515 has come; here there are as many each way.',
 two('514', 90, 1, row(PAN, ZL, '13:18', 9), row(ZL, PAN, '12:22', 8, knot='Buk, hasičská nádrž'), n2='Zábeštní Lhota'))

CUR = '515'; VU, KZK = 'Velký Újezd, autobusová stanice', 'Kozlov, kasárna'
line(CUR, [PAN, 'Buk, hasičská nádrž', VU, KZK],
 'Přerov – Grymov – Buk – Lazníky – Velký Újezd, and two buses an afternoon each way on to Kozlov, those on their real minutes. Simplified: the real buses to Velký Újezd leave at 13:25, 14:50 and 17:15, back at 14:05, 16:05 and 18:15, and one at 14:35 only to Buk.',
 two('515', 90, 1, row(PAN, VU, '13:20', 19, core_to='Buk, hasičská nádrž', notvia=['Kozlov, kasárna']), row(VU, PAN, '14:05', 14, starts=True)),
 two('515 Kozlov', 480, 1, row(PAN, KZK, ['15:45', '18:40'], 9), row(KZK, PAN, ['12:40', '17:25'], 18), 'All real trips. The real 15:45 stands 24 minutes at Velký Újezd on the way, the two back 10 minutes. Back by Svrčov, which has no other bus; the real 12:40 goes by Lazníčky instead, and the real 18:40 also calls at Zábeštní Lhota.'))

CUR = '516'; ST = 'Dolní Újezd, Staměřice, restaurace'; DUK = 'Dolní Újezd, kostel'
line(CUR, [PAN, 'Osek nad Bečvou, škola', DUK, ST],
 'Přerov – Prosenice – Osek – Veselíčko – Dolní Újezd – Staměřice every hour. Simplified: five of the 13 real buses turn at Dolní Újezd; here all run to Staměřice.',
 two('516', 60, 2, row(PAN, ST, '12:15', 17, core_to=DUK), row(ST, PAN, '12:05', 18, knot=DUK), n2='Staměřice'))

CUR = '518'
line(CUR, [PAN, 'Sušice, náves', LAS],
 'Přerov – Radslavice – Sušice – Oldřichov – Lipník, one bus. Simplified: five real buses run towards Lipník and four back at no fixed minute; the real 13:45 from Přerov and 14:50 from Lipník go by Grymov and Osek, where 515 and 516 stop. The real 16:00 and 18:10 from Lipník are probably the buses that come from Olomouc as 345.',
 two('518', 90, 1, row(PAN, LAS, '12:45', 14), row(LAS, PAN, '13:20', 13)))

CUR = '522'; LH_ = 'Lhota, náves'
line(CUR, [PAN, 'Hlinsko, požární zbrojnice', 'Týn nad Bečvou, restaurace', LZS],
 'Přerov – Pavlovice – Hlinsko – Kladníky – Lhota – Týn – Lipník every two hours, and a short line Lipník – Týn – Lhota. Simplified: the real buses leave at no fixed minute, and two from Lipník turn at Hlinsko and Lhota; '
 'line 944 also runs between Lipník and Lhota.',
 two('522', 120, 1, row(PAN, LZS, '13:09', 18), row(LZS, PAN, '12:12', 29, core_to='Hlinsko, požární zbrojnice')),
 two('522 Lhota', 80, 1, row(LZS, LH_, '12:05', 33, core_to='Týn nad Bečvou, náves'), row(LH_, LZS, '12:34', 24, knot='Týn nad Bečvou, náves', core_to=LAS), 'Both ways by the turning loop in Týn, which has no other bus.', n2='Lhota'))

CUR = '523'; PRU = 'Pavlovice u Přerova, Prusinky'
line(CUR, [PAN, 'Sušice, pomník', PRU],
 'Přerov – Radslavice – Sušice – Pavlovice – Prusinky, three buses each way in the afternoon. The real 13:40 and the 13:05 and 14:10 back turn at the cemetery in Pavlovice, 5 minutes before Prusinky; here all run to Prusinky. '
 'The school trip Pavlovice 12:30 to Oprostovice and back at 12:45 is left to 503.',
 two('523', 480, 1, row(PAN, PRU, ['13:40', '14:40', '16:10'], 13), row(PRU, PAN, ['13:00', '14:07', '15:15'], 16), 'The real minutes; at the cemetery the 14:07 is 2 minutes later than the real bus.', n2='Prusinky'))

CUR = '941'; BY, DRE = 'Bystřice pod Hostýnem, autobusová stanice', 'Dřevohostice, náměstí'
line(CUR, [PAN, 'Čechy, náves', DRE, BY],
 'Přerov – Domaželice – Dřevohostice – Bystřice pod Hostýnem every hour. The trips of 941 run from the Zlínský kraj, most of them on to Vsetín, are on the Kroměřížsko page. '
 'Simplified: the real buses leave 5 to 90 minutes apart, and three of them run only between Přerov and Dřevohostice, where 943 runs too.',
 two('941', 60, 2, row(PAN, BY, '12:50', 17, core_to=DRE, ins=[('Bystřice pod Hostýnem, Rychlov, restaurace', 'Bystřice pod Hostýnem, TON')]), row(BY, PAN, '12:38', 20, knot=DRE)))

CUR = '942'; KAR = 'Kostelec u Holešova, Karlovice, restaurace'; KOS = 'Kostelec u Holešova, náměstí'
line(CUR, [PAN, 'Horní Moštěnice, Jednota', KOS, KAR],
 'Přerov – Horní Moštěnice – Stará Ves – Kostelec u Holešova – Karlovice every two hours, and one round by Říkovice, which has no other bus. The other trips of 942, on to Holešov, are run from the Zlínský kraj and are on the Kroměřížsko page. '
 'Simplified: the real buses turn at the square in Kostelec or in Karlovice, here all in Karlovice. From Přerov they leave half an hour after the buses to Holešov, and back they run half an hour after the buses from Holešov; so the real 17:05 and 19:05 from Karlovice have no slot at their minutes.',
 two('942', 120, 1, row(PAN, KAR, '12:28', 11, core_to=KOS), row(KAR, PAN, '13:50', 14, knot=KOS), n2='Karlovice'),
 two('942 Říkovice', 480, 1, row(PAN, KOS, '13:28', 7), row(KOS, PAN, '14:05', 10), 'The real trips: out by Říkovice, back the short way by Stará Ves and Dobrčice.', n2='Kostelec'))

CUR = '943'; VSE, TU = 'Všechovice, autobusová stanice', 'Turovice, náves'
line(CUR, [PAN, DRE, 'Radkova Lhota, kulturní dům', VSE],
 'Přerov – Dřevohostice – Radkovy – Býškovice – Všechovice every two hours, every second bus out by Beňov, Prusy, and two short rounds to Turovice, which has no other bus. '
 'Simplified: the real buses leave at no fixed minute; the 16:40 and the 17:33 from Všechovice end at Dřevohostice, and the 19:00 to Všechovice starts there. Here all run from and to Přerov; out they leave out the stop Nahošovice, náves, where the real 16:05 calls.',
 sim('943', 240, 1, 'Every 240, 1 bus, two ways out in turn: Přerov bus station 13:40 and 17:40 by Podolí and Beňov, Prusy → Všechovice bus station, 63 minutes, back 14:45 and 18:45; Přerov bus station 15:42 and 19:42 by Podolí, past Prusy, 58 minutes, back 12:43 and 16:43. The way back takes 50 minutes, always by Prusy.',
     row(PAN, VSE, '13:40', 19), row(VSE, PAN, '14:45', 20, core_to=DRE), row(PAN, VSE, '15:42', 23), row(VSE, PAN, '16:43', 20, core_to=DRE)),
 two('943 Turovice', 480, 1, row(PAN, TU, ['12:05', '14:45'], 17, plus=[(TU, 2)]), row(TU, PAN, ['12:53', '15:24'], 18, pre=[(TU, 2)]), 'Both ways by Podolí and the village of Nahošovice, the road of the real 12:05 and 12:55, which turn at Dřevohostice. The real 15:18 from Turovice takes the direct road; here it waits 6 minutes for the bus from Přerov.', n2='Turovice'))

CUR = '940'; STR_, VLK, CHZ = 'Stříbrnice, restaurace', 'Vlkoš, u kostela', 'Chropyně, závod'
line(CUR, [PAN, 'Chropyně, Masarykova', KJ, STR_],
 'Four lines on one road: Přerov – Vlkoš, the whole way Přerov – Chropyně – Kojetín – Stříbrnice twice an afternoon, and from Kojetín short lines to Stříbrnice and to Chropyně. In Kojetín the buses leave out Ingstav, Vyškovská and Popůvky, most: the detour lasts until 30 June 2027. '
 'The trips of 940 run from the Zlínský kraj, between Kroměříž and Přerov and one each way between Přerov and Chropyně, are on the Kroměřížsko page. Simplified: the short lines run at an interval; all to Vlkoš call at Včelín, as three of the real ones do.',
 two('940', 480, 1, row(PAN, STR_, ['14:45', '18:45'], 27), row(STR_, PAN, ['12:20', '17:30'], 26), 'All real trips. Out also by Kovalovice.', n2='Stříbrnice'),
 two('940 Vlkoš', 90, 1, row(PAN, VLK, '12:00', 29), row(VLK, PAN, '12:24', 36), n2='Vlkoš'),
 two('940 Stříbrnice', 120, 1, row(KJ, STR_, '13:00', 31), row(STR_, KJ, '13:50', 34), 'The way back also calls at the square in Kojetín.', n2='Stříbrnice'),
 two('940 Chropyně', 480, 1, row(KJ, CHZ, ['13:10', '14:08'], 54), row(CHZ, KJ, ['13:30', '14:23'], 49), 'All real trips, for the schools. The real 14:22 ends at the square in Kojetín.', n2='Chropyně, závod'))

# ======================================================================================================== from Lipník
CUR = '517'; LZ = 'Lazníky, náves'
line(CUR, [LAS, 'Osek nad Bečvou, škola', 'Veselíčko, restaurace', LZ],
 'Lipník – Osek – Veselíčko – Lazníky, one bus. Simplified: four real buses run out and three back; the last one, 18:35 and back at 19:00, turns at Tupec.',
 two('517', 120, 1, row(LAS, LZ, '12:45', 7, core_to='Veselíčko, restaurace'), row(LZ, LAS, '13:30', 10), n2='Lazníky'))

CUR = '519'; SLA = 'Kozlov, Slavkov, konečná'
line(CUR, [LZS, 'Lipník nad Bečvou, Loučka, škola', 'Bohuslávky, střed', DUK, SLA],
 'Lipník – Loučka – Bohuslávky – Dolní Újezd every hour, and three buses an afternoon to Slavkov. The hourly line also stands for the trips of 520 that only join Lipník and Dolní Újezd (14:05 and 16:05 from Lipník, 14:15 back), so the short buses between Lipník, Bohuslávky and Dolní Újezd are all on one line. '
 'Simplified: the real 12:05 serves Dolní Újezd and Slavkov on one trip; here two buses do it.',
 two('519', 60, 1, row(LZS, DUK, '12:04', 13), row(DUK, LZS, '12:33', 10), n2='Dolní Újezd'),
 two('519 Slavkov', 480, 1, row(LZS, SLA, ['12:05', '13:45', '16:00'], 11), row(SLA, LZS, ['12:37', '14:17', '16:32'], 14), 'The real trips, the way back 2 minutes later twice, so that the bus has time to turn. The first real one starts at Slavkov, osada.', n2='Slavkov'))

CUR = '520'
line(CUR, [LZS, 'Jezernice, kostel', 'Lipník nad Bečvou, Podhoří, náves', 'Lipník nad Bečvou, Loučka, škola'],
 'Two one-way rings from Lipník by Jezernice and Podhoří: three buses an afternoon go straight back by Loučka, two go on from there by Bohuslávky and Dolní Újezd. '
 'The three more trips of 520 that only join Lipník and Dolní Újezd are on 519. One real bus (15:30 from Dolní Újezd, Jezernice 15:52) goes round the other way; that way there is 521.',
 sim('520', 480, 1, 'Every 480, 1 bus, on the real minutes: from Lipník railway station 14:48, 15:55 and 16:53 by Jezernice, Podhoří and Loučka back to the station, 37 minutes. The real 15:57 starts at the bus station.',
     row(LZS, LZS, ['14:48', '15:55', '16:53'], 17, core_to='Lipník nad Bečvou, Podhoří, náves')),
 sim('520 Dolní Újezd', 480, 1, 'Every 480, 1 bus, on the real minutes: from Lipník railway station 13:48 and 18:45 by Podhoří, Loučka, Bohuslávky and Dolní Újezd back to the station, 55 minutes.',
     row(LZS, LZS, ['13:48', '18:45'], 9, core_to='Lipník nad Bečvou, Podhoří, náves')))

CUR = '521'
line(CUR, [LAS, 'Jezernice, kostel', HAS],
 'Lipník – Loučka – Podhoří – Jezernice – Drahotuše – Hranice, one bus each way in the afternoon. It is the only one here that runs from Podhoří towards Jezernice; the rings of 520 go the other way.',
 two('521', 480, 1, row(LAS, HAS, '12:50', 7), row(HAS, LAS, '14:50', 8), 'The real trips.'))

CUR = '524'; HUS = 'Lipník nad Bečvou, Husova'
line(CUR, [LZS, 'Lipník nad Bečvou, stadion Míru', HUS],
 'The Lipník town round by stadion Míru, Bratrská and sídliště Zahradní, which have no other bus. One bus each way in the afternoon.',
 two('524', 480, 1, row(LZS, HUS, '15:35', 13), row(HUS, LZS, '16:05', 15), 'The real trips.', n2='Husova'))

CUR = '944'
line(CUR, [LZS, 'Lhota, náves', 'Soběchleby, kostel', 'Žákovice, kulturní dům', BY],
 'Lipník – Hlinsko – Lhota – Soběchleby – Horní Nětčice – Žákovice – Bystřice pod Hostýnem, two buses. Simplified: most real buses run only a part of the road (Lipník – Horní Nětčice or Žákovice, Soběchleby – Bystřice); here all run the whole way. '
 'The real 14:10 from Lipník and the 15:02 from Horní Nětčice go by Týn, which has 522.',
 two('944', 80, 2, row(LZS, BY, '13:10', 25, core_to='Soběchleby, kostel'), row(BY, LZS, '12:08', 28, knot='Soběchleby, kostel')))

# ======================================================================================================== from Hranice
CUR = '531'; SR = 'Hranice, Středolesí, kostel'
line(CUR, [HAS, 'Hranice, Drahotuše, náměstí', 'Lipník nad Bečvou, Podhoří, náves', SR],
 'Hranice – Drahotuše – Milenov – Podhoří – Uhřínov – Středolesí, one bus. Simplified: the real buses leave Hranice at 13:30, 15:05, 16:35 and 18:40, back at 12:35, 14:10, 15:50 and 17:15.',
 two('531', 90, 1, row(HAS, SR, '13:35', 11), row(SR, HAS, '12:47', 10), n2='Středolesí'))

CUR = '532'; RA = 'Radíkov, točna'
line(CUR, [HAS, 'Hranice, Drahotuše, náměstí', 'Klokočí, náves', RA],
 'Hranice – Drahotuše – Klokočí – Hrabůvka – Radíkov, one bus. Simplified: four real buses each way at no fixed minute; the 14:18 from Radíkov takes the straight road by Velká.',
 two('532', 90, 1, row(HAS, RA, '13:45', 11), row(RA, HAS, '12:52', 18), n2='Radíkov'))

CUR = '533'; BOS, LUB, PAS = 'Potštát, Boškov, točna', 'Luboměř pod Strážnou', 'Potštát, autobusová stanice'
line(CUR, [HAS, 'Olšovec, škola', PAS, BOS, LUB],
 'Hranice – Olšovec – Potštát with two ends: Boškov, and Luboměř pod Strážnou by Kovářov, Kyžlířov and Lipná. Simplified: the real 14:35 goes to Boškov by Kyžlířov, and short trips run between Potštát, Boškov, Kyžlířov and the school; here every bus runs from Hranice.',
 two('533 Boškov', 120, 1, row(HAS, BOS, '12:45', 21), row(BOS, HAS, '13:27', 26), n2='Boškov'),
 two('533 Luboměř', 120, 1, row(HAS, LUB, '13:18', 13, core_to='Potštát, Kyžlířov, točna'), row(LUB, HAS, '12:12', 12), 'Both ways by Potštát; the real 13:50 from Luboměř runs past the town.', n2='Luboměř pod Strážnou'))

CUR = '534'; JH = 'Jindřichov, horní konec'
line(CUR, [HAS, 'Střítež nad Ludinou, škola', JH],
 'Hranice – Střítež – Jindřichov every hour, on the real minutes from 14:50 to 18:50. Simplified: the real 12:20 and its way back at 12:50 leave half an hour earlier, and no real bus runs at 13:50 and 17:50.',
 two('534', 60, 1, row(HAS, JH, '12:50', 11), row(JH, HAS, '12:20', 18), n2='Jindřichov'))

CUR = '535'; POR, HUN = 'Hustopeče nad Bečvou, Poruba, točna', 'Hustopeče nad Bečvou, náměstí'; VY, NEJ, MIL = 'Hustopeče nad Bečvou, Vysoká, točna', 'Bělotín, Nejdek, svatý Jan Nepomucký', 'Milotice nad Bečvou, E-TECHNIK'
line(CUR, [HAS, 'Bělotín, střed', 'Špičky, točna', 'Hustopeče nad Bečvou, náměstí', VY],
 'Hranice – Bělotín – Špičky – Milotice – Hustopeče – Vysoká, and a second line to Nejdek, each every two hours. Poruba, where some of the real buses end, is on the way: on the way back here, on the way to Vysoká on 536. '
 'Simplified: the short school trips around Hustopeče, Milotice and Bělotín have no bus of their own; in Hustopeče these are 12:10 to Poruba, 12:50 and 16:55 back from there, and 12:55 to Vysoká. In even weeks the real 12:50 ends at Poruba instead of Vysoká.',
 two('535', 120, 1, row(HAS, VY, '12:47', 21), row(VY, HAS, '13:41', None, segs=[(29, VY, POR), (26, POR, HUN), (34, HUN, HAS)]), 'The way back starts by Poruba.', n2='Vysoká'),
 two('535 Nejdek', 120, 1, row(HAS, NEJ, '12:29', 33, core_to='Bělotín, rozcestí Nejdek'), row(NEJ, HAS, '13:06', 28, core_to='Bělotín, střed'), n2='Nejdek'))

CUR = '536'; SKA, HRI = 'Skalička, točna', 'Ústí, hřiště'
line(CUR, [HAS, 'Černotín, Obecní úřad', 'Černotín, Hluzov, točna', MIL, VY],
 'Hranice – Teplice – Černotín – Hluzov – Milotice – Hustopeče – Poruba – Vysoká every two hours, and a school bus Skalička – Černotín – Milotice. Simplified: the real 13:25 turns at Milotice, the 14:50 at Hluzov, and two each way leave Hluzov out; here every bus runs the whole road of the 17:05.',
 two('536', 120, 1, row(HAS, VY, '13:03', 15, core_to='Černotín, rozcestí'), row(VY, HAS, '14:07', 18), 'The bus calls at Poruba on the way to Vysoká.', n2='Vysoká'),
 two('536 Skalička', 480, 1, row(SKA, MIL, '13:20', 11), row(MIL, SKA, '14:15', 14, plus=[('Skalička, škola', 3), (SKA, 1)]), 'The real trips; the way back really ends in Ústí, 4 minutes before Skalička.', n1='Skalička', n2='Milotice'))

CUR = '537'; PRO = 'Provodovice, rozcestí'
line(CUR, [HAS, 'Ústí, hřiště', 'Rouské, náves', VSE, PRO],
 'Hranice – Teplice – Ústí – Rouské – Všechovice – Provodovice, one bus. Simplified: only one real trip each way runs on to Provodovice, here all do; the school trip Všechovice – Rouské and back (14:49, 14:54) is left off.',
 two('537', 80, 1, row(HAS, PRO, '12:36', 13, core_to=VSE), row(PRO, HAS, '13:13', 10, knot=VSE), n2='Provodovice'))

CUR = '538'; HU = 'Horní Újezd, točna'
line(CUR, [HAS, 'Opatovice, restaurace', 'Malhotice, náves', VSE, HU],
 'Hranice – Teplice – Opatovice – Malhotice – Všechovice – Horní Újezd, one bus. Simplified: the real 13:50 turns at Malhotice and the 15:01 back starts in Všechovice; the 17:05 back runs on to the cement works.',
 two('538', 90, 1, row(HAS, HU, '13:12', 9, core_to='Malhotice, náves'), row(HU, HAS, '12:27', 8, knot='Malhotice, náves'), n2='Horní Újezd'))

CUR = '539'; SK, RK = 'Soběchleby, kostel', 'Rakov, restaurace'
line(CUR, [HAS, 'Teplice nad Bečvou, Zbrašov', RK, SK],
 'Hranice – Teplice – Valšovice – Paršovice – Rakov – Soběchleby, together once an hour: every second bus goes by Býškovice, as the real 15:55 and the 12:55 back do. Simplified: two real buses each way turn at Rakov, here all run to Soběchleby; the real 14:45 goes by Opatovice.',
 two('539', 120, 1, row(HAS, SK, '12:50', 21, core_to=RK), row(SK, HAS, '12:00', 30, knot=RK), n2='Soběchleby'),
 two('539 Býškovice', 120, 1, row(HAS, SK, '13:50', 17, via=['Býškovice, DESTA']), row(SK, HAS, '12:55', 20, via=['Býškovice, DESTA']), 'By Býškovice, DESTA.', n2='Soběchleby'))

CUR = '928'; SPA = 'Spálov, obecní úřad'
line(CUR, [HAS, 'Olšovec, škola', 'Partutovice, dolní konec', SPA],
 'Hranice – Olšovec – Partutovice – Lipná – Spálov, together once an hour: every second bus goes from Lipná also by Luboměř pod Strážnou. Simplified: the real 14:40 and 16:10 turn in Partutovice, here all run to Spálov; the real 12:20 and 14:40 go round by Střítež, which has 534.',
 two('928', 120, 1, row(HAS, SPA, '12:05', 15, core_to='Partutovice, dolní konec'), row(SPA, HAS, '13:05', 14, knot='Partutovice, dolní konec'), n2='Spálov'),
 two('928 Luboměř', 120, 1, row(HAS, SPA, '13:05', 19, via=['Luboměř pod Strážnou']), row(SPA, HAS, '12:05', 14, knot='Partutovice, dolní konec'), 'Out by Luboměř pod Strážnou, back by the same road as 928.', n2='Spálov'))

CUR = '929'; OD, POL = 'Odry, autobusová stanice', 'Polom, rozcestí k železniční stanici'
line(CUR, [HAS, 'Bělotín, střed', 'Polom, pošta', OD],
 'ARRIVA\'s part of 929: one round Hranice – Bělotín – Odry, and Odry – Bělotín – Lučice – Polom three times an afternoon. Transdev\'s 929, a shift bus Odry – Hranice – CTP, is on the Novojičínsko page. '
 'Simplified: the real 12:45 and 19:10 to Polom start in Bělotín, here in Odry.',
 two('929', 480, 1, row(HAS, OD, '15:35', 11), row(OD, HAS, '16:08', 10), 'The real trips, the way back a minute later.'),
 two('929 Polom', 480, 1, row(OD, POL, ['12:22', '14:35', '18:50'], 8), row(POL, OD, ['13:05', '15:18', '19:33'], 9), 'The only bus of Lučice.', n2='Polom'))

CUR = '949'; DT = 'Dolní Těšice, Obecní úřad'
line(CUR, [HAS, 'Skalička, škola', 'Kelč, autobusová stanice', DT],
 'Hranice – Teplice – Ústí – Skalička – Kelč – Dolní Těšice, one bus. Simplified: the real 13:00 turns at Skalička, and two buses each way at Kelč; here all run to Dolní Těšice.',
 two('949', 90, 1, row(HAS, DT, '13:20', 9, core_to='Skalička, škola'), row(DT, HAS, '12:35', 18, knot='Kelč, autobusová stanice'), n2='Dolní Těšice'))

CUR = '950'
line(CUR, [HAS, 'Opatovice, restaurace', 'Býškovice, DESTA', BY],
 'Hranice – Opatovice – Paršovice – Býškovice – Bystřice pod Hostýnem every two hours, one bus. The other trips of 950 are run from the Zlínský kraj and are on the Kroměřížsko page. '
 'Simplified: four real buses run each way, some of them only as far as Býškovice; the 12:40 goes there by Všechovice, which has 537 and 538.',
 two('950', 120, 1, row(HAS, BY, '12:59', 9, core_to='Opatovice, restaurace'), row(BY, HAS, '14:08', 12, knot='Býškovice, DESTA')))

CUR = '920930'; OPA = 'Opava, Východní nádraží'
line(CUR, [PAN, LAS, HAS, OD, OPA],
 'The long-distance line Přerov – Lipník – Hranice – Odry – Fulnek – Opava: one round the whole way, and three buses each way between Přerov and Hranice, all on the real minutes.',
 two('930 Opava', 480, 1, row(PAN, OPA, '15:25', 7), row(OPA, PAN, '18:10', 12), 'The real trips.'),
 two('930 Hranice', 480, 2, row(PAN, HAS, ['11:00', '14:45', '17:40'], 5), row(HAS, PAN, ['12:20', '14:10', '16:35'], 8), 'The real minutes; the real 12:20 comes from Opava, which it leaves at 10:50. The 11:00 comes round again at 19:00, where no real bus leaves.'))

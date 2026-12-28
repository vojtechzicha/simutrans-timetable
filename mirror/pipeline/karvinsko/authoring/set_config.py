"""Karvinsko · Orlovsko · Havířovsko on the per-kraj page (22 Dec 2026): the regional lines of Havířovsko, Karvinsko and Orlovsko with 365 (both
licences), 555 (moved from Opavsko) and 440, 441, 442, 531, 534, 535 (moved from the old Ostrava bus sheet), and the Karviná and Orlová town
lines, every one by the regional method -> ../config.json. Real interval, two rows and one pair of ends per Simutrans line; shift, school and
one-off trips every 480 on lines of their own. A run-on marked "bez přestupu" in Navaznosti.txt is a Simutrans line (thru legs) only where it is regular or one part has
no other line; the others are named on both cards.
python3 authoring/set_config.py, then from ../odis-regional-hko/scripts 02_timetable.py and 05_schedule.py, each with --base karvinsko (the first time
02 before this script too: the stop lists taken from a real trip need trips.json). The reading behind every line: ../method-check-2026-12-22.md."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hko_lines import *
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FM = 'Frýdek-Místek, Místek, Anenská'; FMA = 'Frýdek-Místek, Frýdek, autobusové nádraží'; ZER = 'Žermanice, rozcestí'; VID = 'Dolní Domaslavice, Vidíkov'; DDS = 'Dolní Domaslavice, škola'
TRA = 'Třanovice, křižovatka'; KAN = 'Kaňovice, restaurace U Magerů'
AN = 'Havířov, Podlesí, autobusové nádraží'; TES = 'Havířov, Podlesí, Těšínská'; MZS = 'Havířov, Město, železniční stanice'; NEM = 'Havířov, Město, nemocnice'; MAG = 'Havířov, Město, Magistrát'
SU2 = 'Havířov, Šumbark, točna 2. etapa'; BYT = 'Šenov, bytovky'
HRN = 'Ostrava, Hranečník'; REP = 'Ostrava, Moravská Ostrava, Náměstí Republiky'; POR = 'Ostrava, Poruba, Opavská'; AVI = 'Ostrava, Zábřeh, AVION'; POL = 'Ostrava, Hrabůvka, Poliklinika'
OVH = 'Ostrava, hlavní nádraží'; KAR = 'Vratimov, Kartonážka'; PZJ = 'Ostrava, Hrabová, PZ jih'; NHJ = 'Ostrava, Kunčice, NH jižní brána'; HYU = 'Nošovice, PZ Hyundai - hlavní brána'
FAN = 'Karviná, Fryštát, autobusové nádraží'; RSH = 'Karviná, Ráj, státní hranice'; RNK = 'Karviná, Ráj, Na kopci'; SMK = 'Karviná, Staré Město, konečná'; SNP = 'Karviná, Staré Město, Nové pole'
OBD = 'Karviná, Nové Město, obchodní dům'; RNE = 'Karviná, Ráj, nemocnice'; DDA = 'Karviná, Důl Darkov'; LAZ = 'Karviná, Darkov, lázně'
LZK = 'Orlová, Lazy, u Kornase'; LAN = 'Orlová, Lutyně, autobusové nádraží'; LPO = 'Orlová, Lutyně, pošta'; LVE = 'Orlová, Lutyně, věžáky'; LNS = 'Orlová, Lutyně, nákupní středisko'
MNA = 'Orlová, Město, náměstí'; MEZ = 'Orlová, Město, Mezilesí'
DZS = 'Dětmarovice, železniční stanice'; DOU = 'Dětmarovice, obecní úřad'; EDE = 'Dětmarovice, Elektrárna Dětmarovice, autobusová stanice'; KOU = 'Dětmarovice, Koukolná'
RYR = 'Rychvald, rozcestí'; DLO = 'Dolní Lutyně, obecní úřad'; VER = 'Dolní Lutyně, Věřňovice, restaurace'; ZSK = 'Dolní Lutyně, Zbytky škola'
NBZ = 'Bohumín, Nový Bohumín, železniční stanice'; NBA = 'Bohumín, Nový Bohumín, autobusová stanice'; EBE = 'Bohumín, Nový Bohumín, Eduarda Beneše'; SBO = 'Bohumín, Starý Bohumín, náměstí Svobody'
OKR = 'Bohumín, Nový Bohumín, Okružní'; MIR = 'Bohumín, Nový Bohumín, Mírová'; PUZ = 'Bohumín, Pudlov, ŽD točna'; PUS = 'Bohumín, Pudlov, střed'; KOP = 'Bohumín, Kopytov, točna'
ZAV = 'Petrovice u Karviné, Závada, konečná'; MKO = 'Petrovice u Karviné, Dolní Marklovice, kostel'; PRT = 'Petrovice u Karviné, Prstná, konečná'
JIH = 'Stonava, Důl ČSM-Jih'; SEV = 'Stonava, Důl ČSM-Sever'; SZS = 'Stonava, základní škola'; PZK = 'Stonava, PZKO'; HSD = 'Horní Suchá, dvůr'; HSS = 'Horní Suchá, škola'
ALZ = 'Albrechtice, železniční stanice'; ALS = 'Albrechtice, sídliště'; AUT = 'Rychvald, Autopal'
# ================================================================ Karviná town lines
line('511', 'Ring line Fryštát – Nové Město – Hranice – Mizerov – Ráj – Nové Město – Fryštát, twice an hour. Simplified: after 16:20 the real line runs once an hour.',
     sim('511', 60, row(FAN, FAN, [0, 20]), window=['12:00', '16:30']))
line('512', 'The same ring the other way round (Nové Město – Ráj – Mizerov – Hranice), every 40 minutes. With 518 there is a bus every 20 minutes. Simplified: the real buses leave at :10, :50 and sometimes :30.',
     sim('512', 40, row(FAN, FAN, [10]), window=['12:00', '18:00']))
line('513', 'A school-day line Fryštát – Ráj, Na kopci – Staré Město: two rounds in eight hours. Simplified: the real 15:30 from Ráj ends at Fryštát, and the 16:30 and 18:30 from Staré Město to Fryštát are on card 520.',
     sim('513', 480, row(FAN, RNK, ['13:48', '14:58'], starts=True), row(RNK, SMK, ['14:10', '15:30'], core_to=FAN, rt=27, stops_of=[('513', '14:10')]), empty(SMK, FAN, 10)))
line('514', 'Fryštát – Ráj, státní hranice every hour, one more bus in the early afternoon, and two rounds in eight hours that run through Fryštát between Staré Město and Ráj. '
     'The hourly buses Fryštát – Staré Město go on there as 520 and are on card 520. Simplified: the real 13:05 and 13:55 from Fryštát are the 13:10 and 14:10.',
     sim('514', 60, row(FAN, RSH, [10]), row(RSH, FAN, [30]), window=['12:00', '20:00']),
     sim('514 13:35', 480, row(FAN, RSH, ['13:35'], starts=True), row(RSH, FAN, ['14:13'], starts=True), why='The extra bus of the early afternoon.'),
     sim('514 Ráj – Staré Město', 480, row(SMK, RSH, ['12:34', '14:10']), row(RSH, SMK, ['13:10', '14:43'], only=['13:10', '13:22', '14:43'], core_to=FAN, rt=28, stops_of=[('514', '13:10')]),
         why='The buses that run through Fryštát. The real 14:43 ends at Fryštát; the real 13:22 to Staré Město is the 13:10.'))
line('515', 'Shift line of the Darkov mine and Staré Město.',
     sim('515', 480, row(OBD, SNP, ['13:05']), row(SNP, RNE, ['14:15']), empty(RNE, OBD, 5), why='Ráj, nemocnice is two stops from the start.'),
     sim('515 Důl Darkov', 480, row(FAN, DDA, ['13:11']), row(DDA, FAN, ['14:10']), why='The way out is the real 5:11.'),
     sim('515 14:45', 480, row(SNP, RNE, ['14:45']), empty(RNE, SNP, 18), why='The second bus from Staré Město, Nové pole.'))
line('516', 'Ring line Fryštát – Nové Město, hornická nemocnice – Hranice – Ráj – Fryštát every hour. Simplified: the real 17:10 and 18:10 are the 16:40 and 17:40.',
     sim('516', 60, row(FAN, FAN, [40]), window=['12:00', '16:00']))
line('517', 'Fryštát – Nové Město – Hranice – Darkov, lázně every hour. Simplified: from 17:15 the real buses leave 7 to 17 minutes later.',
     sim('517', 60, row(FAN, LAZ, [8]), row(LAZ, FAN, [29]), window=['12:00', '17:00']))
line('518', 'Ring line Fryštát – Nové Město, hornická nemocnice – Ráj – Mizerov – Hranice – Fryštát every 40 minutes, halfway between the buses of 512. Simplified: the real line has nine buses between 12:00 and 20:00, at :10 and :30.',
     sim('518', 40, row(FAN, FAN, [30]), window=['12:00', '18:00'], why='The bus turns in three minutes.'))
line('519', 'Ring line Fryštát – Ráj – Hranice – Ráj – Fryštát every hour, and one school bus at 13:42.',
     sim('519', 60, row(FAN, FAN, [12])), sim('519 13:42', 480, row(FAN, FAN, ['13:42']), why='The school bus.'))
line('520', 'Fryštát – Staré Město as 514, and back as 520 on the long round Fryštát – Ráj – Mizerov – Ráj, Na kopci – Fryštát (60 minutes), every hour: one Simutrans line saves a bus. '
     'Simplified: the real 16:30 and 18:30 from Staré Město go straight to Fryštát as 513, and the real 12:42, 14:15 and 16:42 of 520 begin or end at another point of the round.',
     sim('514 + 520', 60, row(FAN, SMK, [10], line='514', starts=True), row(SMK, FAN, [30], core_to=RNK, rt=60, stops_of=[('520', '15:30')]), window=['15:00', '20:00'], why='Out as 514, back as 520; the bus waits at both ends.'))
# ================================================================ Orlová town lines
line('501', 'Orlová, Lazy – Lutyně twice in eight hours at the real minutes, and beyond Lutyně to Dětmarovice, Koukolná and the power station. The buses between are on card 504, with the real 16:18 from Dětmarovice.',
     sim('501', 480, row(LZK, LAN, ['12:58', '17:00']), row(LAN, LZK, ['f12:30', '16:30'], starts=True), why='The 12:30 from Lutyně goes back together with the bus from the power station.'),
     sim('501 Koukolná', 480, row(LAN, KOU, ['17:28']), row(KOU, LZK, ['18:09']), row(LZK, LAN, ['19:56'], only=['19:56']), why='One bus: Lutyně – Koukolná – Lazy – Lutyně.'),
     sim('501 Elektrárna', 480, row(LZK, EDE, ['11:00']), row(EDE, LZK, ['12:15']), why='The bus to the power station: 11:00 out (in the game also 19:00) and 12:15 back.'))
line('502', 'Lutyně – Město, náměstí at 12:01 and back at 12:18, and two school rounds Lutyně – Mezilesí – Město – Lazy after 13:00. Simplified: in the morning the real line to Město runs every hour or so from 8:01.',
     sim('502', 480, row(LAN, MNA, ['12:01'], notvia=[LZK]), row(MNA, LAN, ['12:18'], starts=True)),
     sim('502 Lazy', 480, row(LPO, LZK, ['13:00', '13:59']), row(LZK, LPO, ['13:32', '14:30'], core_to=LNS), why='The school rounds. The real 14:30 ends at Lutyně, autobusové nádraží; here it goes on to pošta like the 13:32.'))
line('503', 'Lazy – Lutyně by Lazy, Důl Lazy and Poliklinika: one bus each way in eight hours. The way to Lazy is the real 4:37.',
     sim('503', 480, row(LZK, LAN, ['14:00']), empty(LAN, MEZ, 7), row(MEZ, LZK, ['12:37'])))
line('504', 'Lazy – Lutyně every two hours, and two buses in eight hours that go on to Dětmarovice. With 501 and 503 there is a bus about every hour. Simplified: the real 14:30 from Lutyně has no bus near it.',
     sim('504', 120, row(LZK, LAN, [0]), row(LAN, LZK, [93]), window=['12:00', '19:40']),
     sim('504 Dětmarovice', 480, row(LZK, DZS, ['15:00', '18:03']), row(DZS, LZK, ['16:18', '19:20']), why='To Dětmarovice, železniční stanice. 16:18 back is the real 8:18; the real 16:18 is numbered 501 and ends at Lutyně, pošta.'))
line('505', 'Lutyně – Rychvald, rozcestí, Dolní Lutyně and Věřňovice at the real minutes, one bus for each road.',
     sim('505', 480, row(LPO, RYR, ['12:48', '13:45', '16:21', '18:23'], notvia=[ZSK]), row(RYR, LPO, ['13:04', '14:16', '16:38', '18:39'], starts=True)),
     sim('505 Dolní Lutyně', 480, row(LPO, DLO, ['11:25', '14:38'], notvia=[VER]), row(DLO, LPO, ['12:03', '15:10'], starts=True), why='To Dolní Lutyně, obecní úřad.'),
     sim('505 Věřňovice', 480, row(LAN, VER, [], knot=LPO, knot_at=['15:18', '17:07']), row(VER, LPO, ['15:50', '17:52'], starts=True), empty(LPO, LAN, 5), why='To Věřňovice. The 17:07 starts at Lutyně, pošta in reality; here at the bus station, six minutes before.'))
# ================================================================ Frýdek-Místek – Havířov
line('365', 'Frýdek-Místek – Dobrá – Horní Domaslavice – Soběšovice – Havířov every 80 minutes, and a school bus to Dolní Domaslavice, Vidíkov. In reality the 11:50 and 17:50 from Frýdek-Místek run on from Havířov as 369 without a change, '
     'the 13:40 runs on from Žermanice as 366, and the 17:12 from Havířov comes in as 369. Simplified: the real buses leave Podlesí at 12:25, 14:05, 15:00, 16:45 and 17:24. The 13:11 from Žermanice to Vidíkov is on card 366.',
     sim('365', 80, row(TES, FM, [25]), row(FM, AN, [20], core_to=TES), window=['12:00', '18:30']),
     sim('365 Vidíkov', 480, row(FM, VID, ['12:40'], notvia=[TES, ZER]), row(VID, FM, ['13:21'], starts=True), why='The school bus.'),
     title='Frýdek-Místek – Dobrá – Horní Domaslavice – Soběšovice – Havířov')
line('366', 'Frýdek-Místek – Dobrá – Lučina – Žermanice – Havířov every hour. In reality the 13:20 and 16:58 from Frýdek-Místek run on from Havířov as 369 without a change and the 18:58 as 443, and the 12:36 and 14:31 from Žermanice come in as 465 and 365. '
     'Simplified: the real buses do not keep a minute.',
     sim('366', 60, row(FM, AN, [10], core_to=TES), row(TES, FM, [20]), window=['13:00', '19:15']),
     sim('366 + 365 + 465', 480, row(FM, ZER, ['12:35'], only=['12:35']), thru(ZER, VID, '365'), row(VID, ZER, ['13:35'], line='465', only=['13:35']), thru(ZER, FM, '366'),
         why='The bus to Vidíkov by Žermanice: 366, then 365, and back as 465 and 366. Passengers stay on at Žermanice both times.'))
line('367', 'Frýdek-Místek – Sedliště – Bruzovice – Žermanice – Havířov at the real minutes. In reality the 15:27 and 18:12 from Město, železniční stanice come in from Frýdek-Místek as 369 without a change. '
     'Simplified: every bus back goes by Žermanice, Zbytky, as the real 12:28 and 15:40 do; the 18:24 really goes by Lučina.',
     sim('367', 480, row(FM, AN, ['13:25', '14:20', '16:35']), empty(AN, MZS, 10), row(MZS, FM, [], knot=TES, knot_at=['12:28', '15:40', '18:24'], knot_rt=13, stops_of=[('367', '15:27')]),
         why='The bus back starts at Město, železniční stanice, 13 minutes before Těšínská, as two of the real ones do; the 12:28 really starts at Těšínská.'))
line('368', 'Frýdek-Místek – Sedliště – Bruzovice – Horní Bludovice – Havířov at the real minutes. In reality the 16:35 from Těšínská comes in from Frýdek-Místek as 369 without a change.',
     sim('368', 480, row(FM, AN, ['12:40', '15:30']), row(TES, FM, ['13:35', '16:35'])))
line('369', 'Frýdek-Místek – Sedliště – Šenov – Havířov every hour. In reality the 14:45 and 17:30 from Frýdek-Místek run on from Havířov as 367 without a change, the 15:40 as 368, the 16:30 as 365 and the 18:30 as 465, '
     'and the buses back at 12:45 and 18:45 come in as 365, at 14:10 and 17:45 as 366 and at 16:40 as 465. Simplified: five of the real buses from Frýdek-Místek end at Město, železniční stanice, and the 14:25 is a school bus to Kaňovice.',
     sim('369', 60, row(FM, AN, [30], core_to=MZS), row(TES, FM, [45]), window=['12:00', '19:00']))
line('465', 'Třanovice – Dolní Domaslavice – Soběšovice – Žermanice – Havířov at the real minutes. In reality the 16:06 from Třanovice runs on from Havířov as 369 without a change, the 19:12 from Město, železniční stanice comes in as 369, '
     'and the school bus of 12:29 from Dolní Domaslavice, škola runs on from Žermanice as 366. Simplified: the real 14:45 from Havířov ends at Třanovice, U Paverů, and the 12:29 is the 12:11 from Třanovice (the real 20:11). The 13:35 from Vidíkov to Žermanice is on card 366.',
     sim('465', 480, row(MZS, TRA, [], knot=TES, knot_at=['13:40', '14:45', '15:30', '19:24'], core_to='Třanovice, U Paverů', stops_of=[('465', '19:12')]), row(TRA, AN, ['12:11', '13:16', '14:16', '16:06'], core_to=TES), empty(AN, MZS, 10),
         why='From Město, železniční stanice, 12 minutes before Těšínská, as the real 19:12. The other three really start at Těšínská.'))
# ================================================================ Havířov – Ostrava
line('440', 'Havířov, Šumbark – Šenov – Ostrava, Hranečník every 30 minutes, a second road by Bartovice and Kunčice every two hours, and the shift bus to Vratimov, Kartonážka. '
     'Simplified: by Bartovice the real buses leave Šumbark at 12:45 and 16:47 and Hranečník at 13:48, 14:13, 14:28, 17:43, 18:18 and 18:58.',
     sim('440', 30, row(SU2, HRN, [27], stops_via=['Ostrava, Radvanice, škola']), row(HRN, SU2, [13], stops_via=['Ostrava, Radvanice, škola'])),
     sim('440 Bartovice', 120, row(SU2, HRN, [46], via=['Ostrava, Bartovice, Pod Tratí']), row(HRN, SU2, [118], via=['Ostrava, Bartovice, Pod Tratí']), window=['12:00', '18:00'], why='By Bartovice, u Plodiny and Kunčice, NH Zářičí.'),
     sim('440 Kartonážka', 480, row(SU2, KAR, ['13:05']), row(KAR, SU2, ['14:15']), why='The shift bus.'))
line('441', 'Havířov, Podlesí – Šenov – Ostrava, Hranečník every hour, and three more buses in eight hours. The buses that run on to Karviná as 583 are on card 583, and the 441 of :17 and :47 on card 442.',
     sim('441', 60, row(HRN, AN, [30]), row(AN, HRN, [32]), window=['13:15', '18:45']),
     sim('441 B', 480, row(HRN, AN, ['18:00', '19:16', '20:21']), row(AN, HRN, ['18:40', '19:48', '20:53'], rt=31), why='The evening buses. The 20:21 also stands for the real 12:04; the buses back run between those of 441.'))
line('442', 'The fast line Ostrava, Hranečník – Havířov, Podlesí, five buses an hour. Two of them go back as 441, as the real buses do; that round is one Simutrans line and saves a bus. '
     'Simplified: this is the real timetable of 14:00 to 17:30; outside those hours the real line has fewer buses.',
     sim('442', 60, row(HRN, AN, [10, 20, 50]), row(AN, HRN, [21, 36, 51]), window=['14:00', '17:30']),
     sim('442 + 441', 60, row(HRN, AN, [5, 40]), row(AN, HRN, [17, 47], line='441'), window=['14:30', '17:00'], why='Out as 442, back as 441; everyone gets off at both ends.'))
line('443', 'Havířov – Ostrava, Náměstí Republiky every hour, and one more round after 13:41. In reality the 19:46 from Těšínská comes in from Frýdek-Místek as 366 without a change. Simplified: the real 13:01 goes by PZ Rudná instead of Důl Jeremenko.',
     sim('443', 60, row(AN, REP, [1]), row(REP, AN, [40]), window=['13:00', '19:00']),
     sim('443 13:41', 480, row(AN, REP, ['13:41']), row(REP, AN, ['14:15']), why='The second bus of the early afternoon; back by PZ Rudná.'))
line('444', 'Shift line Havířov – Ostrava, Kunčice (NH) and Hrabová (industrial zone).',
     sim('444 NH', 480, row(AN, NHJ, ['12:43']), row(NHJ, AN, ['14:15']), why='To Kunčice, NH jižní brána.'),
     sim('444 Hrabová', 480, row(AN, PZJ, ['12:40', '12:47'], stops_via=['Ostrava, Hrabová, Žižkovská']), row(PZJ, AN, ['14:17', '14:40'], stops_via=['Havířov, Podlesí, Nad Terasou']), why='To Hrabová, PZ jih. 12:40 is the real 4:40.'))
line('445', 'Havířov – Ostrava, Poruba every 80 minutes. The evening bus that runs through as 448 is on card 448. Simplified: the real buses leave Podlesí at 12:57, 14:12, 15:12 and 16:47 and Poruba at 12:44, 14:14, 15:32, 16:32 and 18:10.',
     sim('445', 80, row(POR, AN, [45]), row(AN, POR, [45], starts=True), window=['12:30', '18:30']))
line('446', 'School bus Havířov – Šenov, bytovky, once in eight hours each way. The way back is the real 7:10.',
     sim('446', 480, row(AN, BYT, ['13:40']), row(BYT, AN, ['15:10'])))
line('448', 'Havířov – Vratimov – Ostrava, Hrabůvka every two hours, the buses by Vratimov, Kartonážka and Hrabová, and the evening bus that runs on to Poruba as 445. '
     'Simplified: the real 15:05 from Havířov and 15:55 back take the shorter road.',
     sim('448', 120, row(AN, POL, [5], notvia=[AVI, KAR]), row(POL, AN, [50], notvia=[KAR]), window=['12:00', '18:00']),
     sim('448 Kartonážka', 480, row(AN, POL, ['13:03', '15:05', '17:03'], via=[KAR], notvia=[AVI]), row(POL, AN, ['14:00', '15:55', '18:05'], via=[KAR]), why='By Vratimov, Kartonážka and Hrabová, with the 15:05 and 15:55 between the shift buses.'),
     sim('448 + 445', 480, row(AN, AVI, ['18:50']), thru(AVI, POR, '445'), row(POR, AVI, ['12:57'], line='445', only=['20:57']), thru(AVI, AN, '448'),
         why='The evening bus to Zábřeh, AVION that runs on to Poruba as 445 with its passengers, and the same way back (the real 20:57).'))
# ================================================================ Havířov – Orlová, Karviná, shift lines
line('451', 'Havířov – Orlová, Lutyně every 30 minutes, and two shift buses in eight hours to the power station in Dětmarovice. Simplified: the real 12:00, 14:00, 14:35, 16:30 and 17:30 from Havířov and 13:16 and 16:16 back go by Orlová, Město, náměstí; the real 13:08 is a fast bus with ten stops; around 17:30 the real buses also call at the Dukla industrial zone, which 452 serves.',
     sim('451', 30, row(AN, LAN, [0]), row(LAN, AN, [16])),
     sim('451 Elektrárna', 480, row(AN, EDE, ['13:00', '14:15']), row(EDE, AN, ['14:10', '15:10']), why='To the power station.'))
line('452', 'Havířov – Prostřední Suchá – Orlová, Lutyně by the Dukla industrial zone, at the real minutes. Simplified: only the real 17:00 and 18:20 from Havířov and 16:48 back call at the zone; the others take three other roads.',
     sim('452', 480, row(AN, LAN, ['12:45', '14:35', 'f15:45', '17:00', '18:20'], stops_via=['Havířov, Dolní Suchá, Průmyslová zóna Dukla']), row(LAN, AN, ['13:50', '14:40', '15:35', '16:48', 'f19:30'], stops_via=['Havířov, Dolní Suchá, Průmyslová zóna Dukla']), why='15:45 from Havířov and 19:30 from Lutyně are the bus coming back.'))
line('453', 'Havířov – Petřvald – Rychvald – Bohumín: the shift bus to Pudlov, ŽD točna and the one to the bus station, each once in eight hours.',
     sim('453', 480, row(AN, NBA, ['18:05'], notvia=[PUZ]), row(NBA, AN, ['16:10'], starts=True), why='To Nový Bohumín, autobusová stanice.'),
     sim('453 Pudlov', 480, row(AN, PUZ, ['12:45']), row(PUZ, AN, ['14:18']), why='The shift bus to Pudlov.'))
line('455', 'Shift bus Havířov – Karviná, Důl Darkov. The way out is the real 5:20.', sim('455', 480, row(AN, DDA, ['13:20']), row(DDA, AN, ['14:05'])))
line('457', 'Shift bus Havířov – Stonava, Důl ČSM.', sim('457', 480, row(AN, SEV, ['12:38']), row(SEV, AN, ['14:10'])))
line('460', 'Shift bus Orlová – Nošovice, Hyundai.', sim('460', 480, row(LAN, HYU, ['12:30']), row(HYU, LAN, ['14:25'])))
line('461', 'Shift buses Havířov – Nošovice, Hyundai: one from Šumbark, one from Magistrát by Lučina.',
     sim('461 Šumbark', 480, row(SU2, HYU, ['12:37']), row(HYU, SU2, ['14:22'])),
     sim('461 Magistrát', 480, row(MAG, HYU, ['12:49'], starts=True), row(HYU, MAG, ['14:24'], notvia=[SU2]), why='By Horní Bludovice, Lučina and Dobrá.'))
line('463', 'Shift bus Horní Suchá – Havířov – Nošovice, Hyundai.', sim('463', 480, row(HSD, HYU, ['12:40']), row(HYU, HSD, ['14:20'])))
# ================================================================ Karviná
line('531', 'Karviná – Orlová – Petřvald – Ostrava, Hranečník every 30 minutes, and the fast bus without Petřvald and Orlová every hour (531 rychlík). In reality the fast buses are the 15:40, 16:40, 17:40 and 18:40 from Hranečník and the 8:01, 16:01 and 17:01 from Karviná, in the place of a slow one; here they leave between the slow ones.',
     sim('531', 30, row(HRN, FAN, [10], stops_via=['Petřvald, pošta']), row(FAN, HRN, [1], stops_via=['Petřvald, pošta']), window=['13:00', '17:00']),
     sim('531 rychlík', 60, row(HRN, FAN, [53], notvia=['Petřvald, pošta'], stops_of=[('531', '15:40')], rt=40), row(FAN, HRN, [46], notvia=['Petřvald, pošta'], stops_of=[('531', '16:01')], rt=40), window=['15:30', '19:00'],
         why='The fast bus: no stop between Hranečník and Karviná, Nové Město, obchodní dům. It leaves Hranečník two minutes before 534.'))
line('532', 'Karviná – Orlová – Ostrava, Náměstí Republiky every hour, and the shift buses by PZ Rudná. Simplified: from Karviná the real buses leave at :03, :20, :38 and :51.',
     sim('532', 60, row(REP, FAN, [39]), row(FAN, REP, [38]), window=['13:00', '17:00']),
     sim('532 PZ Rudná', 480, row(FAN, REP, ['12:33'], via=['Ostrava, Vítkovice, PZ Rudná']), row(REP, FAN, ['14:09'], via=['Ostrava, Vítkovice, PZ Rudná']), why='The shift bus by Vítkovice, PZ Rudná.'))
line('533', 'Karviná – Horní Suchá – Havířov every 30 minutes. Simplified: the real 13:00, 14:25, 15:40 and 16:40 from Havířov and 14:07 and 15:07 from Karviná take shorter roads.',
     sim('533', 60, row(FAN, AN, [8, 38]), row(AN, FAN, [5, 40], stops_via=['Karviná, Doly, zastávka Barbora'])))
line('534', 'Karviná – Doubrava – Orlová – Petřvald – Ostrava, Hranečník every hour. Together with 535 there is a bus every 30 minutes; the real 534 of :25 from Hranečník are on card 535.',
     sim('534', 60, row(HRN, FAN, [55]), row(FAN, HRN, [20]), window=['13:00', '18:00']))
line('535', 'Karviná – Doubrava – Orlová, Lutyně – Petřvald – Ostrava, Hranečník every hour, between the buses of 534, and a school pair without Petřvald. Simplified: the real 13:25, 14:25, 15:25 and 18:25 from Hranečník are numbered 534 and take its road, '
     'the 17:25 and 18:55 end at Orlová, Lutyně, and the 13:51 from Karviná goes round by Mizerov and Ráj.',
     sim('535', 60, row(HRN, FAN, [25], line=['535', '534'], core_to=LVE, skip=['15:17'], stops_of=[('535', '16:25')], rt=71), row(FAN, HRN, [1], skip=['14:14'], stops_via=['Karviná, Nové Město, Osvobození']), window=['13:00', '18:30']),
     sim('535 škola', 480, row(FAN, HRN, ['14:14'], only=['14:14']), row(HRN, FAN, ['15:17'], only=['15:17']), why='The school pair without Petřvald.'))
line('537', 'Karviná – Petrovice – Závada, Dětmarovice and Orlová, Lutyně at the real minutes: from Karviná at :37 to Závada or Dětmarovice.',
     sim('537', 480, row(FAN, ZAV, ['12:37', '13:37', '15:37', '18:37']), row(ZAV, FAN, ['12:05', '13:05', '14:05', '17:00']), why='The bus turns at Závada in one minute, as the real one does. 12:05 is the real 12:10, 17:00 the real 9:00.'),
     sim('537 Dětmarovice', 480, row(FAN, DZS, ['14:37', '17:37']), row(DZS, FAN, ['16:15', '18:15'], starts=True), why='On to Dětmarovice, železniční stanice.'),
     sim('537 Lutyně', 480, row(MKO, LVE, ['12:32'], starts=True), row(LVE, FAN, ['14:55']), empty(FAN, MKO, 17), why='From Dolní Marklovice to Orlová, Lutyně, and back to Karviná.'))
line('538', 'Karviná – Petrovice – Prstná every hour. Simplified: the real 13:29, 16:29 and 17:29 from Karviná go by Ráj and Mizerov.',
     sim('538', 60, row(PRT, FAN, [8]), row(FAN, PRT, [35], stops_via=['Karviná, Nové Město, Osvobození'], rt=25), window=['12:00', '17:30']))
line('540', 'Shift bus Karviná – Stonava, Důl ČSM-Jih.', sim('540', 480, row(FAN, JIH, ['12:35']), row(JIH, FAN, ['14:00'])))
line('541', 'Shift bus Karviná – Stonava, Důl ČSM-Jih by the other road. The way out is the real 5:05.', sim('541', 480, row(FAN, JIH, ['13:05']), row(JIH, FAN, ['14:15'])))
line('581', 'Karviná – Stonava – Albrechtice, sídliště every hour.', sim('581', 60, row(ALS, FAN, [0]), row(FAN, ALS, [10])))
line('582', 'Karviná – Stonava – Albrechtice – Horní Suchá every hour, the shift bus by the Stonava mines and a school bus. Simplified: several real buses run a part of the road only; from 17:36 they all run between Albrechtice and Stonava, '
     'základní škola by Stonava, PZKO, where 581 and 583 also stop.',
     sim('582', 60, row(FAN, HSS, [40], core_to=ALZ, stops_of=[('582', '14:40')], rt=42), row(HSS, FAN, [], knot=HSD, knot_at=[33], core_to='Stonava, Bonkov rozcestí', notvia=['Stonava, Mexico'], rt=42), window=['13:30', '17:00']),
     sim('582 ČSM', 480, row(FAN, HSS, ['12:40'], via=['Stonava, Mexico'], stops_of=[('582', '12:40')]), row(HSS, FAN, ['14:00'], via=['Stonava, Mexico']), why='The shift bus by the Stonava mines: the only service of Stonava, Mexico.'),
     sim('582 škola', 480, row(HSS, PZK, ['12:55']), row(PZK, HSS, ['15:21'], starts=True, stops_of=[('582', '7:21')]), why='The school bus Horní Suchá – Stonava; the way back is the real 7:21.'))
line('583', 'Karviná – Stonava – Havířov – Ostrava, Hranečník every hour: at Havířov the bus runs on between 583 and 441 without a change, both ways, and in the evening it runs to Podlesí. Simplified: the real buses run through to Ostrava from 12:21 to 17:21 only.',
     sim('583 + 441', 60, row(FAN, NEM, [21], only=['5:21', '6:21', '7:21', '12:21', '13:21', '14:21', '15:21', '16:21']), thru(NEM, HRN, '441'),
         row(HRN, MZS, [0], line='441', only=['6:00', '6:40', '7:45', '13:00', '14:00', '15:00', '16:00', '17:00', '21:22']), thru(MZS, FAN, '583'), window=['12:00', '17:30'], why='The through buses.'),
     sim('583 Podlesí', 480, row(FAN, AN, ['17:30', '18:30', '19:30']), row(AN, FAN, ['12:22', '18:22', '19:22']), why='The evening buses to Podlesí, and the noon one back (the real 12:15).'))
# ================================================================ Orlovsko and Bohumín
line('543', 'Ostrava, hlavní nádraží – Rychvald – Dolní Lutyně – Dětmarovice every hour, and one bus from Karviná. Simplified: only the 13:04 and 15:04 of the real buses come back this way; the others go on to Bohumín as 546.',
     sim('543', 60, row(OVH, DZS, [12]), row(DZS, OVH, [4], starts=True), window=['13:00', '16:30']),
     sim('543 Karviná', 480, row(FAN, OVH, ['15:26']), empty(OVH, FAN, 45), why='The 15:26 from Karviná.'))
line('546', 'Bohumín – Dolní Lutyně – Dětmarovice – Karviná every hour, and the shift bus from Pudlov. Simplified: half of the real buses only run between Bohumín and Dětmarovice, obecní úřad, and the school bus of 13:45 from Nový Bohumín, Eduarda Beneše is the 13:50; 555 serves that stop.',
     sim('546', 60, row(FAN, NBZ, [15]), row(NBZ, FAN, [50], notvia=[PUZ]), window=['14:00', '19:00']),
     sim('546 Pudlov', 480, row(FAN, PUZ, ['12:30']), row(PUZ, FAN, ['14:30']), why='The shift bus.'))
line('550', 'Shift bus Orlová – Šenov – Vratimov – Ostrava, Hrabůvka.', sim('550', 480, row(LAN, POL, ['12:42']), row(POL, LAN, ['14:01'])))
line('552', 'Orlová – Petřvald – Ostrava, Náměstí Republiky at the real minutes. Simplified: the real 14:35 from Ostrava and 12:40 from Lutyně also call at PZ Rudná.',
     sim('552', 480, row(REP, LAN, ['12:50', '13:30', '14:35', '15:35']), row(LAN, REP, ['12:40', '13:40', '14:45', '17:30']), why='17:30 is the real 9:30.'))
line('553', 'Ostrava, hlavní nádraží – Rychvald – Orlová – Karviná every hour, the buses that turn at Orlová, Lutyně, and the shift bus of Rychvald, Autopal. Simplified: the real 13:32 from Ostrava and 13:06 from Karviná also call at the Dětmarovice power station, and the 12:32 and 15:32 from Ostrava leave out Mizerov and Ráj.',
     sim('553', 60, row(OVH, FAN, [32], stops_of=[('553', '14:32')]), row(FAN, OVH, [53]), window=['13:00', '18:00']),
     sim('553 Lutyně', 60, row(OVH, LAN, [2], notvia=[FAN, AUT]), row(LAN, OVH, [1], starts=True, notvia=[AUT]), window=['14:00', '19:30'],
         why='The buses that turn at Lutyně; the real ones leave Ostrava at 14:52, 15:52, 17:02, 18:02 and 19:02.'),
     sim('553 Autopal', 480, row(LAN, OVH, ['13:17'], via=[AUT], starts=True), row(OVH, LAN, ['14:00'], via=[AUT], notvia=[FAN]), why='The shift bus: the only service of Rychvald, Autopal. The real way back leaves at 13:59.'))
line('554', 'Shift bus Orlová – Petřvald – Ostrava, Kunčice (NH).', sim('554', 480, row(LAN, NHJ, ['12:35']), row(NHJ, LAN, ['14:20'])))
line('555', 'Starý Bohumín – Nový Bohumín – Ostrava, Náměstí Republiky twice an hour, in turn on two roads through Nový Bohumín: by Okružní and by Mírová. Each road is a Simutrans line. The buses to Orlová wait for it at Nový Bohumín, but no bus runs through.',
     sim('555', 60, row(SBO, REP, [28], via=[OKR]), row(REP, SBO, [20], via=[OKR]), window=['14:00', '18:30'], why='By Pudlov, Rybena and Okružní.'),
     sim('555 Mírová', 60, row(SBO, REP, [0], via=[MIR]), row(REP, SBO, [50], via=[MIR]), window=['14:30', '18:30'], why='By Mírová.'))
line('557', 'Orlová – Rychvald – Bohumín every 80 minutes. Simplified: the real buses leave Lutyně at 12:57, 14:40 and 15:42 and Nový Bohumín at 13:14 (from Eduarda Beneše), 14:18, 14:58 and 19:14.',
     sim('557', 80, row(LAN, NBZ, [3]), row(NBZ, LAN, [46]), window=['12:00', '19:40']))
line('558', 'Orlová – Petřvald – Rychvald – Bohumín every hour, and the bus from Pudlov. Simplified: from Bohumín the real buses leave at :16, and at 12:04, 13:44 and 15:50.',
     sim('558', 60, row(LAN, NBZ, [2]), row(NBZ, LAN, [16], notvia=[PUS]), window=['14:00', '18:30']),
     sim('558 Pudlov', 480, row(PUS, LAN, ['14:40']), empty(LAN, PUS, 35), why='The 14:40 from Pudlov, střed.'))
line('559', 'Orlová – Dolní Lutyně – Bohumín, Skřečoň every hour, and the shift bus of Nový Bohumín, Kovošrot. Simplified: the real line has five buses to Bohumín and nine back between 12:00 and 20:00, at no fixed minute.',
     sim('559', 60, row(LAN, NBA, [15], notvia=['Bohumín, Nový Bohumín, Kovošrot']), row(NBA, LAN, [50], notvia=['Bohumín, Nový Bohumín, Kovošrot']), window=['12:00', '20:00']),
     sim('559 Kovošrot', 480, row(LAN, NBA, ['13:00'], via=['Bohumín, Nový Bohumín, Kovošrot']), row(NBA, LAN, ['14:30'], via=['Bohumín, Nový Bohumín, Kovošrot']), why='The shift bus.'))
line('560', 'Orlová – Dolní Lutyně, Borek – Bohumín every hour, and the shift bus to the Dětmarovice power station. Simplified: the real line has five buses each way between 12:00 and 20:00.',
     sim('560', 60, row(LAN, NBA, [40]), row(NBA, LAN, [10]), window=['12:30', '18:00']),
     sim('560 Elektrárna', 480, row(NBA, EDE, ['13:30']), row(EDE, NBA, ['14:12']), why='The shift bus; the way out is the real 5:30.'))
line('563', 'Shift bus Věřňovice – Orlová – Stonava, Důl ČSM-Jih: 564 to Lutyně and 563 from there without a change; the same way back.',
     sim('564 + 563', 480, row(VER, LAN, ['12:25'], line='564', only=['12:25']), thru(LAN, JIH, '563'), row(JIH, LAN, ['14:07']), thru(LAN, VER, '564')))
line('564', 'Orlová – Dolní Lutyně – Věřňovice: the buses that do not run through to Stonava (those are on card 563).',
     sim('564', 480, row(LAN, VER, ['12:45'], notvia=[LVE]), row(VER, LAN, ['19:15'], notvia=[LVE])),
     sim('564 škola', 480, row(LVE, VER, ['13:40', 'f14:50']), row(VER, LVE, ['14:15', '15:25']), why='The buses to and from Lutyně, věžáky; 14:50 is the bus going back.'))
line('565', 'Bohumín – Kopytov – Skřečoň – Věřňovice at the real minutes, and the short bus to Kopytov. Simplified: every bus to Věřňovice starts at Pudlov, střed, as the real 14:30 does; the real 13:00 from Věřňovice leaves out Kopytov.',
     sim('565', 480, row(PUS, VER, [], knot=NBA, knot_at=['14:35', '16:10', '18:30'], rt=39, stops_of=[('565', '14:30')]), row(VER, NBA, ['13:00', '15:15', '16:45'], stops_via=[KOP]), empty(NBA, PUS, 7),
         why='The bus turns at Věřňovice in one minute, as the real one does.'),
     sim('565 Kopytov', 480, row(NBA, KOP, ['13:10', '14:05'], notvia=[VER]), row(KOP, NBA, ['13:25', '15:07'], starts=True), why='The short bus; 15:07 is the real 7:07.'))

c = base(R, title='Karvinsko · Orlovsko · Havířovsko', output_html='Karvinsko - Orlovsko - Havířovsko.html',
         areas=[dict(id='havirovsko', name='Havířovsko', prefix='912', branch='Transdev Slezsko pr. Havířov', depot='provozovna Havířov', fleet=['42', '43']),
                dict(id='karvinsko', name='Karvinsko', prefix='873', branch='Transdev Slezsko pr. Karviná', depot='provozovna Karviná', fleet=['52']),
                dict(id='orlovsko', name='Orlovsko', prefix='874', branch='Transdev Slezsko pr. Orlová', depot='provozovna Orlová', fleet=['51']),
                dict(id='karvina', name='Karviná', prefix='877', kind='mhd', town='Karviná', branch='Transdev Slezsko pr. Karviná', depot='provozovna Karviná', fleet=['50', '52']),
                dict(id='orlova', name='Orlová', prefix='878', kind='mhd', town='Orlová', branch='Transdev Slezsko pr. Orlová', depot='provozovna Orlová', fleet=['50', '51'])],
         towns=['Dolní Lutyně', 'Dětmarovice', 'Rychvald', 'Karviná', 'Orlová'], regular_not_diversion={},
         unmodelled={'562': 'its timetable ended on 12 Dec 2026.', '566': 'one school trip on the day, 7:00 from Dolní Lutyně to Bohumín.'})
c['jdf']['extra_lics'] = {'863365': 'havirovsko', '904555': 'orlovsko'}
write(R, c)

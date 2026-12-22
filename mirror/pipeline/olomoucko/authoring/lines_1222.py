# Run by set_lines.py (its helpers R, J, two, line, empty are in scope). One block per public line.
def real(a, b, L=None):
    """the real trips of the line that leave a between 12:00 and 20:00 and call at b later"""
    a, b = S(a, L), S(b, L); return sum(1 for t in T[L or CUR] if a in t['S'] and b in t['S'][t['S'].index(a) + 1:] and 720 <= t['times'][t['S'].index(a)] < 1200)
def rr(a, b): return f'{real(a, b)} out, {real(b, a)} back'
# ================================================================================================ Litovel (ARRIVA)
CUR = '302'
line(CUR, [OA, OH, OT, LA],
 f"Olomouc – Křelov – Příkazy – Náklo – Litovel every 40 minutes, and the fast road Olomouc, tržnice – Náklo – Litovel every 90 minutes. Simplified: the real buses run at no fixed minute "
 f"(main road {rr(OH, 'Příkazy, železniční stanice')} between 12:00 and 20:00; some of them go home to Litovel in the afternoon, so more run out than back). "
 "The trips that start or end at Litovel, rozcestí k cukrovaru turn at the bus station here; the 14:50 from Litovel, which goes round by Březové in reality, takes the fast road here; Březové has 308.",
 two('302', 40, R(OA, LA, '14:40', 52), R(LA, OA, '14:12', 55)),
 two('302 Tržnice', 90, R(OT, LA, '14:15', 60), R(LA, OT, '15:05', 53), tail='The fast road, without Příkazy.'),
 count=[(OH, 'Příkazy, železniční stanice'), ('Olomouc, U zlaté koule', LP)])
CUR = '303'; BZ = 'Bouzov, náměstí'
line(CUR, [LA, 'Bílá Lhota, náměstí', BZ],
 f"Litovel – Bílá Lhota – Bouzov ({rr(LA, BZ)} between 12:00 and 20:00). Simplified to one bus every 80 minutes. The short round Litovel – Mladeč (13:55, back 14:08) is left off; Mladeč, náměstí has 307 and 309.",
 two('303', 80, R(LA, BZ, '14:40', 21), R(BZ, LA, '15:17', 28)), count=[(LA, BZ)])
CUR = '304'; KA, LU, CE = 'Konice, autobusová stanice', 'Luká, náměstí', 'Červenka, železniční stanice'
line(CUR, [CE, LA, LU, 'Hvozd', KA],
 f"Červenka – Litovel – Haňovice – Savín – Luká – Hvozd – Konice. Between Litovel and Luká {rr(LA, LU)} between 12:00 and 20:00, at no fixed minute. Simplified to every 80 minutes over the whole road; in reality one trip each way runs from and to Červenka, the others turn at Litovel, and the trips in the middle of the road turn at Luká or Hvozd. "
 "The 14:13 from Luká is probably the bus that comes from Konice as 301.",
 two('304', 80, R(CE, KA, '14:14', P2(19, CE, LA, 23, KA)), R(KA, CE, '15:25', P2(30, KA, LU, 20, CE)), tail='From Červenka it is at Litovel, autobusové nádraží 11 minutes later.'), count=[(LA, LU), (LU, KA)])
CUR = '305'
line(CUR, [LA, 'Cholina, náměstí', 'Bohuslavice', KA], "Litovel – Cholina – Vilémov – Bohuslavice – Konice, two buses each way in the afternoon, all on their real minutes.",
 two('305', 480, R(LA, KA, '14:25 18:35', 7), R(KA, LA, '11:55 16:05', 12), tail='The 19:55 from Konice is the 11:55 eight hours later.'), count=[(LA, KA)])
CUR = '306'; KD = 'Bouzov, Kadeřín, náves'
line(CUR, [BZ, KD], "Bouzov village line: two rounds to Kadeřín and one round by Podolí and Obectov. Simplified: the round by Podolí runs after each trip from Kadeřín, so there is one more at 16:00.",
 two('306', 480, R(BZ, KD, '14:05 15:15', 3), R(KD, BZ, '14:26 15:38', 8), R(BZ, BZ, '14:50 16:00', 5)), count=[(BZ, KD)])
CUR = '307'; NZ, BL, HA = 'Mladeč, Nové Zámky, křižovatka', 'Bílá Lhota, náměstí', 'Haňovice, náves'
line(CUR, [LA, NZ, BL, HA],
 "Short rounds from Litovel: three to Nové Zámky, which has no other bus line, the 12:20 to Bílá Lhota and back by Měrotín, the 13:55 round by Chudobín and Haňovice, and the 14:45 to Měrotín. Simplified: the 14:45 runs as the 12:20, so it is at Měrotín on the way back, and the round by Haňovice runs once more, at 15:23. "
 "The 13:20 from Nové Zámky is probably the bus that goes on to Olomouc as 302.",
 two('307', 480, R(LA, NZ, '13:10 15:25 18:25', 27), R(NZ, LA, '13:20 15:35 19:00', 30)),
 two('307 Bílá Lhota', 480, R(LA, BL, '12:20 14:45', 19), R(BL, LA, '12:36 15:01', 24), R(LA, LA, '13:55 15:23', J(23, 26)), tail='The third row is one round: Chudobín, Haňovice and back.'),
 count=[(LA, NZ), (LA, BL), (HA, LA)])
CUR = '308'; BR = 'Litovel, Březové, náves'
line(CUR, [LS, LP, BR], "Rounds Litovel, škola – Unčovice – Březové, on the real minutes (16:12 back instead of 16:11). The trips Střeň – Náklo – Litovel (14:50 to 15:25) are on the card of 310.",
 two('308', 480, R(LS, BR, '13:50 15:50', 9), R(BR, LP, '14:15 16:12', 8), empty(LP, LS, 7), tail='Everyone gets off at Palackého; the bus goes back to the school empty.'), count=[(LS, BR), (BR, LP)])
CUR = '309'; BH, JA, ME = 'Bohuslavice', 'Luká, Javoříčko, jeskyně', 'Měrotín, náves'
line(CUR, [LA, ME, JA, LU, BH],
 "Two buses once in the afternoon, both on the real minutes: Litovel – Savín – Javoříčko – Luká and back, and Litovel – Mladeč – Měrotín – Luká – Bohuslavice, which goes back only as far as Luká.",
 two('309', 480, R(LA, LU, '15:45', 7), R(LU, LA, '16:25', 10)),
 two('309 Bohuslavice', 480, R(LA, BH, '15:35', 5), R(BH, LU, '16:12', 8), empty(LU, LA, 25), tail='Everyone gets off at Luká; the bus goes back to Litovel empty.'), count=[(LA, LU), (LA, JA)])
CUR = '310'; NO, LS_ = 'Náklo, obchod', 'Střeň, obchod'
line(CUR, [LA, 'Pňovice, obecní úřad', LS_, NO],
 "Litovel – Pňovice – Střeň – Náklo, two rounds as in reality: back at 13:55 through Dětřichov and Renoty, and at 15:04 through Střeň, Náklo and Unčovice as 308. The second round runs three or four minutes later than the real one, because the same bus comes in at 14:30. "
 "The 14:05 to Uničov and the 14:30 back through Renoty, Dětřichov and Pňovice are on 335 Dětřichov.",
 two('310', 480, R(LA, NO, '13:20', 3), R(NO, LA, '13:55', 8), R(LA, NO, '14:32', 3), R(NO, LA, '15:04', J(('308', 11), ('308', 14), stand=1, cut=NO), L='308')),
 count=[(LA, 'Pňovice, obecní úřad'), ('Pňovice, obecní úřad', LS_), (LS_, LA)])
CUR = '312'; KR = 'Medlov, Králová, náves'
line(CUR, [LP, LA, KR, UA],
 "Litovel – Nový Dvůr – Medlov – Uničov and back, then Litovel – Střelice – Benkov – Medlov, Králová and back by Nový Dvůr, on the real minutes. The 14:15 from the school to Palackého, just before the second round, is left off; 308 serves the school.",
 two('312', 480, R(LP, UA, '12:30', 7), R(UA, LP, '13:10', 10), R(LP, KR, '14:22', 13), R(KR, LP, '14:59', P2(14, KR, LA, 10, LP))), count=[(LP, KR), (KR, LA)])
CUR = '313'
line(CUR, [LP, 'Pňovice, obecní úřad', 'Hnojice, náměstí', DV],
 f"Litovel – Pňovice – Hnojice – Šternberk ({rr(LA, DV)} between 12:00 and 20:00). Simplified to every two hours. The short round Šternberk – Hnojice has a line of its own.",
 two('313', 120, R(LP, DV, '15:20', 15), R(DV, LP, '14:28', 14)),
 two('313 Hnojice', 480, R(DV, 'Hnojice, náměstí', '14:02', 8), R('Hnojice, náměstí', DV, '14:23', 13)), count=[(LA, DV), ('Hnojice, náměstí', DV)])
# ================================================================================================ Uničov (VOJTILA TRANS BUS)
CUR = '321'; BE, BV = 'Oskava, Bedřichov, konečná', 'Šumvald, Břevenec, křižovatka'
line(CUR, [UX, UA, BV, BE],
 f"Uničov – Šumvald – Oskava – Bedřichov. Between Uničov and Břevenec {rr(UA, BV)} between 12:00 and 20:00, two of them each way only as far as Břevenec. Simplified to once an hour over the whole road, from UNEX, "
 "where the real buses start at 14:45, 16:18 and 17:40.",
 two('321', 60, R(UX, BE, '14:43', 27), R(BE, UX, '14:40', 16)), count=[(UA, BV), (UA, BE)])
CUR = '323'; UV, MK, ZS = 'Úsov, náměstí', 'Medlov, Králová, náves', 'Uničov, železniční stanice'
line(CUR, [UX, UA, MK, 'Medlov, Zadní Újezd', UV],
 f"Uničov – Medlov – Úsov. Between Uničov and Medlov {rr(UA, 'Medlov, čekárna')} between 12:00 and 20:00, about half of them as far as Úsov. Simplified to every two hours to Úsov, from UNEX and by Zadní Újezd both ways, and three trips to Medlov, Králová; "
 "the real 15:28 turns at Zadní Újezd.",
 two('323', 120, R(UX, UV, '14:45', 21), R(UV, UX, '15:35', 2)),
 two('323 Medlov', 480, R(ZS, MK, '13:50 15:28 16:27', 17), R(MK, ZS, '14:21 15:59 17:00', 14)), count=[(UA, 'Medlov, čekárna'), (UA, UV), ('Medlov, Zadní Újezd', UA)])
CUR = '325'; L1 = 'Libina, náměstí 1. máje'
line(CUR, [UX, UA, 'Libina, u Cásků', L1],
 f"Uničov – Troubelice – Nová Hradečná – Libina ({rr(UA, 'Libina, u Cásků')} between 12:00 and 20:00). Simplified to every 80 minutes over the whole road, from UNEX; some real trips turn at Libina, u Cásků.",
 two('325', 80, R(UX, L1, '14:45', 13), R(L1, UX, '14:20', PN(L1, 12, 'Libina, u Cásků', 16, UA, 12, UX))), count=[(UA, 'Libina, u Cásků')])
CUR = '326'; UJ, PH = 'Újezd, restaurace Jednota', 'Paseka, horní konec'; PJ, UH = 'Dlouhá Loučka, Plinkout, Jednota', 'Dlouhá Loučka, restaurace U Hvězdy'
line(CUR, [UA, 'Dlouhá Loučka, radnice', PH, UJ],
 "Uničov – Dlouhá Loučka – Paseka – Újezd, in reality almost every trip on a road of its own. Simplified to three roads: every two hours to Újezd by Plinkout, three trips from UNEX to Paseka, horní konec by Valšův Důl, and the round through Újezd and Brníčko. "
 "The 14:43 and 19:55 run the round the other way, by Brníčko first; they and the 12:20 in the town are left off, and so is the 13:47 from UNEX, on the same round as the 14:50. The real bus from Újezd to Plinkout at 13:05 goes back to Újezd by Valšův Důl at 13:34.",
 two('326', 240, R(UA, UJ, '14:05', 27, rt=51), R(UJ, UA, '14:58', PN(UJ, 78, PJ, 73, UH, 26, UA)), R(UA, UJ, '16:05', 27, rt=51), R(UJ, UA, '16:58', 26), tail='Out by UNEX and Plinkout every two hours; every second bus comes back by Plinkout too.'),
 two('326 Paseka', 480, R(UX, PH, '12:37 14:22 16:27', 19), R(PH, UA, '13:30 15:14 17:19', 22), empty(UA, UX, 5), tail='It passes the bus station at 12:50, 14:35 and 16:40. From the bus station the bus goes to UNEX empty.'),
 two('326 Brníčko', 480, R(UA, UA, '14:50 18:40', 23), tail='One round: Dlouhá Loučka – Paseka – Újezd – Brníčko – UNEX and back to the bus station.'),
 count=[(UA, 'Dlouhá Loučka, radnice'), ('Dlouhá Loučka, radnice', 'Paseka, rozcestí'), ('Paseka, u mostu', UJ)])
CUR = '327'; PI = 'Troubelice, Pískov, náves'
line(CUR, [UA, PI], "One round in the afternoon to Troubelice, sídliště, which has no other line, and Pískov, which also has 272.",
 two('327', 480, R(UA, PI, '12:43', 5), R(PI, UA, '13:09', 6), tail='The real bus leaves Pískov at 13:07, the minute it comes.'), count=[(UA, PI)])
CUR = '335'; ZN = 'Litovel, Nasobůrky, průmyslová zóna'
line(CUR, [ZN, LA, UA],
 f"Uničov – Červenka – Litovel – Nasobůrky, industrial zone ({real(LA, UA)} trips to Uničov and {real('Litovel, Papcel', LA)} to Litovel between 12:00 and 20:00, at no fixed minute). Simplified to every 40 minutes over the whole road; in reality 3 trips go on to the "
 "industrial zone and 4 come from it. The 14:25 starts at Uničov, Šumperská, the 14:35 at UNEX; here they run as the others. The 16:28 by Benkov, Renoty and Dětřichov has a line of its own, together with the 14:30, which is a 310 in reality.",
 two('335', 40, R(UA, ZN, '13:45', 22), R(ZN, UA, '14:15', 23)),
 two('335 Dětřichov', 480, R(LA, UA, '14:05', J(('310', 5)), L='310'), R(UA, LA, '14:30', J(('310', 11), ('310', 10)), L='310'), R(LA, UA, '16:05', 37), R(UA, LA, '16:28', 52), tail='The 14:05 and the 14:30 by Pňovice are the real trips of 310; the 16:05 has no real bus.'), count=[(LA, UA), (ZN, LA), (UA, 'Uničov, Dětřichov, náves')])
CUR = '336'; PG, ZS = 'Uničov, sídliště Pionýrů', 'Uničov, železniční stanice'
line(CUR, [PG, ZS],
 f"Uničov town line, sídliště Pionýrů – poliklinika – railway station ({rr(PG, ZS)} between 12:00 and 20:00). Simplified to every 80 minutes both ways. The 13:50 by Benkov to UNEX is left off; Benkov has 312 and the 16:28 of 335 Dětřichov.",
 two('336', 80, R(PG, ZS, '15:35', 25), R(ZS, PG, '16:23', 26)), count=[(PG, ZS)])
CUR = '922'; RA, RZ = 'Rýmařov, autobusová stanice', 'Rýmařov, RD dopravní závod'
line(CUR, [UA, 'Tvrdkov, kostel', RA],
 "Uničov – Tvrdkov – Horní Město – Rýmařov, the two trips a day of licence 890922: 4:30 out and 15:20 back. The other trips of 922 (licence 854922) are on the Bruntálsko page.",
 two('922', 480, R(UA, RZ, '4:30', 1), empty(RZ, RA, 5), R(RA, UA, '15:20', 28), tail='The 12:30 from Uničov is the 4:30 eight hours later.'), count=[(UA, RA)])
# ================================================================================================ Šternberk (VOJTILA TRANS BUS, 923 Opava ARRIVA)
CUR = '328'; HP, JV = 'Hraničné Petrovice, restaurace', 'Jívová, náměstí'
line(CUR, [DV, JV, HP],
 "Šternberk – Domašov u Šternberka – Jívová – Hraničné Petrovice, four trips each way. Simplified: two real trips turn at Jívová, the 11:55 runs on to Domašov nad Bystřicí and comes back from there at 12:52; here all run to and from Hraničné Petrovice, "
 "where 333 goes on to Domašov.",
 two('328', 480, R(DV, HP, '11:55 14:00 15:29 17:30', 15), R(HP, DV, '12:59 14:47 16:35 18:20', 20), tail='The 19:55 from Šternberk is the 11:55 eight hours later. The 18:20 has no real bus.'), count=[(SA, JV)])
CUR = '329'; BN = 'Štěpánov, Moravská Huzová, Benátky'
line(CUR, [DV, 'Štěpánov, kino', BN],
 f"Šternberk – Moravská Huzová – Štěpánov – Benátky. Between Šternberk and Štěpánov {rr(SA, 'Štěpánov, kino')} between 12:00 and 20:00. Simplified to every 90 minutes to Benátky; the real 17:25 starts at Stádlo; the trips to and from Štěpánov, Novoveská (13:50, back 12:15 and 14:20) "
 "have no line of their own, Novoveská has 364.",
 two('329', 90, R(DV, BN, '14:40', 11), R(BN, DV, '15:17', 8)), count=[(SA, 'Štěpánov, kino')])
CUR = '330'; SM = 'Samotíšky, škola'
line(CUR, [DV, 'Dolany, restaurace', SM], "Šternberk – Bělkovice-Lašťany – Dolany – Samotíšky, two rounds on the real minutes.",
 two('330', 480, R(DV, SM, '13:50 15:05', 7), R(SM, DV, '14:32 15:40', 8)), count=[(DV, SM)])
CUR = '331'; MB = 'Moravský Beroun, náměstí'
line(CUR, [SA, 'Horní Loděnice, u váhy', MB],
 f"Šternberk – Dolní Žleb – Horní Loděnice – Moravský Beroun ({rr(SA, 'Horní Loděnice, u váhy')} between 12:00 and 20:00). Simplified to every two hours; 923 runs between the same towns by Lipina. The short trips inside Šternberk between the bus station, Dvorská and Dlouhá "
 "(about six each way) have no line of their own: 313, 328, 329, 330, 332, 333 and 921 run between these stops.",
 two('331', 120, R(SA, MB, '15:15', 37), R(MB, SA, '16:20', 38)), count=[(DV, 'Horní Loděnice, u váhy')])
CUR = '332'; PS, MF, RT = 'Paseka, sanatorium', 'Mladějovice, farma', 'Řídeč, točna'
line(CUR, [DV, RT, PS, MF],
 "Šternberk – Babice – Řídeč, with one bus that runs on to Paseka and to Mladějovice in turn. Out of Šternberk all four trips are on the real minutes. Simplified: the real 12:50 and 17:15 turn at Řídeč; here the first runs on to Paseka and the second to Mladějovice.",
 two('332', 480, R(DV, PS, '12:50 15:10', 14), R(PS, DV, '13:29 15:49', 15), R(DV, MF, '14:05 17:15', 12), R(MF, DV, '14:43 17:53', 13)), count=[(DV, RT)])
CUR = '333'; SL, DB = 'Norberčany, Stará Libavá, křižovatka', 'Domašov nad Bystřicí, železniční stanice'
line(CUR, [SA, DB, 'Město Libavá, náměstí', SL],
 "Šternberk – Těšíkov – Domašov nad Bystřicí – Město Libavá – Stará Libavá, three trips each way. Towards Šternberk the bus is on the real minutes from Domašov on (16:25 and 18:00); in reality there is a wait of about 25 minutes there, so it leaves "
 "Stará Libavá that much later here. The 17:15 from Šternberk ends at Město Libavá in reality. The evening trips between Město Libavá and Domašov have a line of their own.",
 two('333', 480, R(DV, SL, '14:20 15:38 17:15', J(17, 19)), R(SL, DV, '11:45 15:58 17:33', J(16, 22))),
 two('333 Město Libavá', 480, R('Město Libavá, náměstí', DB, '19:10', 30), R(DB, 'Město Libavá, náměstí', '19:50', 31)), count=[(DV, DB), (DB, SL), (DB, 'Město Libavá, náměstí')])
CUR = '334'; ZB, ML, NV = 'Moravský Beroun, železniční stanice', 'Město Libavá, náměstí', 'Moravský Beroun, Nové Valteřice, točna'
line(CUR, [ZB, MB, ML, NV],
 "Moravský Beroun – Norberčany – Město Libavá, then Moravský Beroun – Nové Valteřice, one bus in turn, three rounds. The trips to and from Město Libavá and the 15:07 to Nové Valteřice are on the real minutes or a few minutes from them; the other two to Nové Valteřice have no real bus. The short trips between the railway station and the square and the 17:40 to Horní Loděnice are left off; every round here runs between the station and the square.",
 two('334', 480, R(ZB, ML, '14:04 16:15 18:15', 29), R(ML, ZB, '14:35 16:45 18:45', 32), R(ZB, NV, '15:07 17:12 19:12', 21), R(NV, ZB, '15:26 17:31 19:31', 36)), count=[(MB, ML), (MB, NV), (ZB, MB)])
CUR = '921'; BD, CH, RA = 'Břidličná, autobusová stanice', 'Šternberk, Chabičov', 'Rýmařov, autobusová stanice'
line(CUR, [OA, SA, CH, 'Huzová, restaurace', BD, RA],
 "Olomouc – Šternberk – Huzová – Břidličná – Rýmařov, licence 890921. Out on the real minutes; the real 14:48 ends at Břidličná, here it runs on to Rýmařov. Back the 16:55 from Rýmařov is the real 17:10 from Břidličná, and the 15:07 has no real bus. "
 "The short trips between Šternberk and Chabičov (13:45, 14:05 and 14:55) and the 15:30 from Chabičov have a line of their own. The other trips of 921 (licence 854921) are on the Bruntálsko page.",
 two('921', 480, R(OA, RA, '13:00 14:48', 15), R(RA, OA, '15:07 16:55', P2(12, RA, BD, 32, OA))),
 two('921 Chabičov', 480, R(SA, CH, '13:45 14:55', 17), R(CH, SA, '14:07 15:30', 24), tail='The real 15:30 goes on to Olomouc.'), count=[(SA, CH), (SA, 'Huzová, restaurace'), (OA, RA)])
CUR = '923'; OP = 'Opava, Východní nádraží'
line(CUR, [OA, SA, MB, OP],
 "Olomouc – Šternberk – Moravský Beroun – Opava (ARRIVA, licence 891923), and the bus of licence 890923 from Moravský Beroun through Šternberk to Olomouc. The other trips to Opava (licence 902923) are on the Opavsko · Hlučínsko page. "
 "The real 16:55 from Moravský Beroun ends at Šternberk; here it runs on to Olomouc.",
 two('923', 480, R(OA, OP, '7:00', '891923/3'), R(OP, OA, '11:35', '891923/4'), R(OA, OP, '14:30', '891923/7'), R(OP, OA, '17:30', '891923/6'),
     tail='The four real trips of the day, each on its own road. The 15:00 from Olomouc is the 7:00 eight hours later, the 19:35 from Opava the 11:35.'),
 two('923 Moravský Beroun', 480, R(MB, OA, '11:35 13:50 16:55', J('890923/12', '890923/10', stand=10)), R(OA, MB, '12:47 15:54 18:25', '891923/7'),
     tail='The 11:35 from Moravský Beroun is a real bus too, of ARRIVA, which goes by Dolany and Tovéř. The 13:50 is on the real 14:25 from Šternberk, Dvorská to Olomouc, and the 15:54 is the real 16:25 from Šternberk, at the bus station six minutes early. From Olomouc to Šternberk, by Dolánky, the timetable has no trip for this bus, and the 12:47 and 18:25 have no real bus.'), count=[(SA, MB), (SA, OA)])
# ================================================================================================ east of Olomouc
CUR = '340'; LG, DR = 'Bělkovice-Lašťany, Lašťany, garáž', 'Dolany, restaurace'
line(CUR, [OA, OH, DR, LG],
 f"Olomouc – Tovéř – Dolany – Bělkovice-Lašťany ({rr(OH, 'Bělkovice-Lašťany, Bělkovice')} between 12:00 and 20:00 at no fixed minute, and a short round to Dolany). Simplified to every 40 minutes; two trips by Dolánky, the 15:10 out and the 19:40 back, are on 343 + 340, on the card of 343; the 16:25 by Dolánky runs through Dolany here, and 923 calls at Dolánky at 16:14.",
 two('340', 40, R(OA, LG, '14:15', 21), R(LG, OA, '13:38', 240)), count=[(OH, 'Bělkovice-Lašťany, Bělkovice'), (OH, DR)])
CUR = '341'; PO = 'Dolany, Pohořany, horní konec'
line(CUR, [OA, OH, DR, PO, JV],
 f"Olomouc – Dolany – Véska – Pohořany ({rr(DR, 'Dolany, Véska, náves')} between 12:00 and 20:00, the short trips from and to Dolany counted), and Olomouc – Jívová (licence 890341). Simplified to every 80 minutes to Pohořany. "
 "The bus to Jívová is on the real minutes, with its evening round to Dolany; it goes back to Olomouc at the real 5:15.",
 two('341', 80, R(OA, PO, '15:15', '891341/331'), R(PO, OA, '14:37', '891341/318')),
 two('341 Jívová', 480, R(OA, JV, '15:05', '890341/7'), R(JV, DR, '18:55', '890341/8'), R(DR, JV, '19:35', '890341/9'), R(JV, OA, '5:15', '890341/6'), tail='The 13:15 from Jívová is the 5:15 eight hours later.'), count=[(OH, DR), (DR, 'Dolany, Véska, náves')])
CUR = '342'
line(CUR, [PO, DR, SM, HDD], "Pohořany – Dolany – Samotíšky – Svatý Kopeček – Velká Bystřice – Hlubočky, one round in the afternoon on the real minutes. The short trips between Mariánské Údolí and Domov důchodců (14:30, 14:40) are on the card of 348.",
 two('342', 480, R(PO, HDD, '12:47', 20), R(HDD, PO, '14:25', 19)), count=[(PO, HDD)])
CUR = '343'; VB, PRZ = 'Velká Bystřice, radnice', 'Přáslavice, rozcestí'
line(CUR, [OH, 'Velká Bystřice, radnice', MORA, HDD],
 f"Olomouc – Velká Bystřice – Mrsklesy – Hlubočky, Mariánské Údolí ({rr(OH, MORA)} between 12:00 and 20:00). Simplified to every 90 minutes to MORA and two trips each way through Hlubočky to Domov důchodců, back by Posluchov. "
 "The two early rounds Velká Bystřice – Bukovany – Mrsklesy – Přáslavice have a line of their own. The 15:10 to MORA goes through Přáslavice in reality. The 14:25 from MORA to Posluchov, where the bus turns for the 14:30 to Olomouc, is left off, and so are the 11:20 from Olomouc to Domov důchodců and the 13:48 inside Mariánské Údolí, from sídliště to potraviny.",
 two('343', 90, R(OH, MORA, '15:10', 45), R(MORA, OH, '16:05', 36)),
 two('343 + 340', 480, R(OH, HDD, '13:00 17:15', 23), R(HDD, OH, '13:44 18:03', 12), R(OH, LG, '15:18 19:15', 19, L='340'), R(LG, OH, '16:38 19:40', 344, L='340'),
     tail='The 13:44 stands for the real 12:06 and for the 13:40, which ends at MORA. Everyone gets off at Olomouc, hlavní nádraží, where the bus changes its number. Of the trips of 340, by Dolánky, the 15:18 is the real 15:10 from the bus station and the 19:40 the last bus back; the 16:38 and 19:15 have no real bus.'),
 two('343 Bukovany', 480, R(VB, PRZ, '12:40 13:35', J(13, 22)), R(PRZ, VB, '', J(('347', 17)), rt=14, L='347', note='numbered 347 from here'),
     tail='One round: Bukovany, back through Velká Bystřice, Mrsklesy, and from Přáslavice, rozcestí as 347 by Svésedlice to Velká Bystřice. The real 13:57 from Přáslavice ends at Kocourovec.'), count=[(OH, MORA), (MORA, 'Hlubočky, Obuv')])
CUR = '344'; PT, VU = 'Potštát, autobusová stanice', 'Velký Újezd, autobusová stanice'
line(CUR, [OA, 'Mrsklesy, kulturní dům', VU, 'Kozlov, kasárna', PT],
 f"Olomouc – Velký Újezd – Kozlov – Potštát ({rr(OA, VU)} at Velký Újezd between 12:00 and 20:00; {real(OA, 'Kozlov, kasárna')} of those out reach Kozlov and one Potštát). Simplified to every two hours over the whole road, both ways by Velká Bystřice and Mrsklesy, as the real 14:25 and 18:15 "
 "out and the 16:30 and 19:00 back; the other real trips take the main road, where 345 runs.",
 two('344', 120, R(OA, PT, '14:00', P2(9, OA, VU, 7, PT)), R(PT, OA, '14:57', 10)), count=[(OA, VU), (VU, 'Kozlov, kasárna'), ('Mrsklesy, kulturní dům', VU)])
CUR = '345'; LB, HR = 'Lipník nad Bečvou, autobusová stanice', 'Hranice, autobusová stanice'
line(CUR, [OA, VU, LB, HR],
 f"Olomouc – Velký Újezd – Lipník ({rr('Velký Újezd, rozcestí Výkleky', 'Dolní Újezd, kostel')} between Velký Újezd and Dolní Újezd from 12:00 to 20:00), some trips on to Hranice. Simplified to every 80 minutes to Lipník and every four hours to Hranice; the line to Hranice takes in Doloplazy and Výkleky, where only a few real buses call. The real buses that reach Lipník at 16:00 and 18:10 probably go on to Přerov as 518.",
 two('345', 80, R(OA, LB, '16:20', '891345/27'), R(LB, OA, '15:10', '891345/16')),
 two('345 Hranice', 240, R(OA, HR, '12:50', PN(OA, '891345/15', VU, '891345/23', LB, '891345/15', HR)), R(HR, OA, '14:35', PN(HR, '891345/22', VU, '891345/58', OA))), count=[(OA, VU), (VU, 'Dolní Újezd, kostel'), (LB, HR)])
CUR = '346'; TR, NE = 'Tršice, náměstí', 'Nelešovice, náves'
line(CUR, [OH, 'Velký Týnec, sokolovna', NE, TR],
 f"Olomouc – Velký Týnec – Tršice ({rr('Olomouc, Týnecká', TR)} between 12:00 and 20:00, and one trip to Nelešovice). Half of the service is here, every two hours, out through Nelešovice as the real 11:56 and 15:00; the other half is 364 + 346 on the card of 364, an hour apart, where the bus runs on through Olomouc to Štěpánov. "
 "The short trips between Tršice and Přestavlky (12:40 and 15:35 out, 12:53 and 15:48 back) are left off. The real buses that reach Tršice at 12:45 and 14:05 probably go on to Přerov as 510.",
 two('346', 120, R(OH, TR, '14:31', 21), R(TR, OH, '15:46', 412)), count=[('Olomouc, Týnecká', TR), ('Olomouc, Týnecká', NE)])
CUR = '347'; DL = 'Doloplazy, u lípy'
line(CUR, [OH, 'Velká Bystřice, radnice', DL, TR],
 f"Olomouc – Velká Bystřice – Svésedlice – Doloplazy – Tršice ({rr(OH, DL)} at Doloplazy between 12:00 and 20:00). Simplified to every 80 minutes to Tršice, out by Svésedlice and back by Kocourovec, as most real trips go, and three rounds the other way, so that Svésedlice has buses towards Olomouc too. The 13:00 from Přáslavice, rozcestí to Velká Bystřice is on the card of 343; the 12:15 and the 13:57 are left off.",
 two('347', 80, R(OH, TR, '15:05', 23), R(TR, OH, '15:56', 26)),
 two('347 Svésedlice', 480, R(TR, OH, '12:50 15:35 18:00', 16), R(OH, TR, '12:00 14:25 17:05', 21), tail='Out by Kocourovec, back by Svésedlice and Přáslavice, as the 12:50. The 12:50 and 15:35 from Tršice and the 18:05 from Doloplazy are real buses; the 12:00 is the real 343 to Přáslavice. The real 15:35 goes by Velká Bystřice, radnice.'),
 count=[(OH, DL), ('Svésedlice, obecní úřad', 'Velká Bystřice, radnice')])
CUR = '348'; GR, CC = 'Grygov, u parku', 'Velký Týnec, Čechovice, křižovatka'
line(CUR, [OA, 'Velký Týnec, sokolovna', GR, MORA],
 "Olomouc – Velký Týnec – Svésedlice – Hlubočky, MORA, one round, and one round to Grygov, u parku, which has no other bus line. While it waits at MORA the bus runs the short 342 round to Hlubočky, Domov důchodců (the real 14:30 and 14:40). "
 "The bus of the Grygov round runs the 14:35 to Čechovice too.",
 two('348', 480, R(OA, MORA, '13:10', 7), R(MORA, HDD, '14:30', 24, L='342'), R(HDD, MORA, '14:42', 17, L='342'), R(MORA, OA, '14:54', J(12, 16, stand=2), L='348'), tail='Everyone gets off at MORA before and after the round to Hlubočky. The real bus back stands at Velký Týnec for a quarter of an hour before it goes on to Olomouc.'),
 two('348 Grygov', 480, R(OA, GR, '13:40', 13), R(GR, OA, '14:00', 18), R(OA, CC, '14:35', 9), empty(CC, OA, 15), tail='Everyone gets off at Čechovice; the bus goes back to Olomouc empty.'), count=[(OA, GR), (OA, MORA)])
CUR = '350'; LZ = 'Lazníky, náves'
line(CUR, [MORA, DL, TR, LZ],
 f"Hlubočky, MORA – Doloplazy – Tršice – Zákřov – Lazníky ({rr(TR, LZ)} between Tršice and Lazníky from 12:00 to 20:00, one of them each way to MORA). Simplified to every two hours over the whole road, one bus as in reality. The 14:40 from MORA is the real minute, the 13:20 from Lazníky a minute after the real one.",
 two('350', 120, R(MORA, LZ, '14:40', 7), R(LZ, MORA, '15:20', 6)), count=[(TR, LZ), (MORA, TR)])
CUR = '351'; KK = 'Kokory, restaurace U Dohnalů'
line(CUR, [OA, 'Velký Týnec, sokolovna', KK], f"Olomouc – Velký Týnec – Krčmaň – Majetín – Brodek u Přerova – Kokory ({rr(OA, KK)} between 12:00 and 20:00). Simplified to every two hours.",
 two('351', 120, R(OA, KK, '15:05', 15), R(KK, OA, '16:28', 14)), count=[(OA, KK)])
# ================================================================================================ Olomouc – Štěpánov – Uničov
CUR = '364'; NOV, ZE, KI = 'Štěpánov, Novoveská', 'Žerotín, u kaple', 'Štěpánov, kino'
line(CUR, [OA, OH, 'Olomouc, Chomoutov', KI, NOV, ZE, UA],
 f"Olomouc – Chomoutov – Štěpánov ({rr('Olomouc, Lazce', KI)} between 12:00 and 20:00), on to Uničov by Pňovice or by Hnojice, or only to Žerotín. Simplified to three lines; every road has at least as many buses as in reality. Towards Olomouc two buses leave Štěpánov, kino two minutes apart twice, at 16:56 and at 18:58. "
 "The trips to and from Moravská Huzová and between Štěpánov, kino and Uničov (13:05, 13:40, 16:15) are covered by the longer lines. The 14:15 from Uničov to Želechovice and the 14:23 back to UNEX are left off.",
 two('364 + 346', 120, R(TR, OH, '14:55', road(414, S(TR, '346'), OH, '346'), L='346'), R(OH, ZE, '', '891364/44', rt=54, L='364', note='numbered 364 from here'), R(ZE, OH, '14:40', '891364/515', L='364'),
     R(OH, TR, '', road(415, OH, S(TR, '346'), '346'), rt=41, L='346', note='numbered 346 from here'),
     tail='Passengers stay on at Olomouc, hlavní nádraží, where the bus changes its number and leaves after a minute or two. The real buses do this three times each way between 12:00 and 20:00, twice at hlavní nádraží and once at the bus station; half of them run to and from Štěpánov, Novoveská instead of Žerotín.'),
 two('364', 96, R(OA, UA, '12:10', '890364/16', rt=66), R(UA, OA, '13:19', '890364/17', rt=64), R(OA, UA, '12:52', '890364/50'), R(UA, OA, '12:31', '890364/47'), tail='Each bus runs one round by Pňovice, then one by Moravská Huzová and Hnojice. By Pňovice the times are those of the slowest real buses, the quickest take 58 and 55 minutes.'),
 two('364 Štěpánov', 96, R(OA, NOV, '13:19', '891364/360'), R(NOV, OA, '14:07', '891364/63')),
 count=[('Olomouc, Lazce', KI), (KI, 'Štěpánov, Moravská Huzová'), (KI, 'Pňovice, obecní úřad'), ('Želechovice, Jednota', UA)])
# ================================================================================================ west of Olomouc
CUR = '370'; SZ, HN = 'Slatinice, lázně', 'Hněvotín, náměstí'
line(CUR, [OA, HN, SI, SZ],
 f"Olomouc – Hněvotín – Lutín – Slatinice ({rr(HN, 'Lutín, Třebčín, škola')} to Slatinice and {real(HN, SI)} out, {real(SI, HN)} back to Lutín, Sigma between 12:00 and 20:00). Simplified to every 40 minutes to Slatinice; two trips each way to Sigma are on the real minutes.",
 two('370', 40, R(OA, SZ, '14:12', '891370/11'), R(SZ, OA, '14:00', '891370/26')),
 two('370 Sigma', 480, R(OA, SI, '13:45 14:50', '891370/45'), R(SI, OA, '14:18 15:25', '891370/48')), count=[(HN, 'Lutín, Třebčín, škola'), ('Olomouc, Fakultní nemocnice', HN)])
CUR = '371'; TP_ = 'Těšetice, pošta'
line(CUR, [OTP, TP_, 'Luběnice, náves', SI],
 f"Olomouc – Těšetice – Luběnice – Lutín ({rr('Ústín, restaurace', TP_)} at Těšetice between 12:00 and 20:00). In the afternoon nearly all buses run only out; in the morning they run in. Simplified to every 80 minutes both ways, "
 "from Tržnice, where three of the real trips start; the others come from the bus station. The round to Hněvotín, škola (14:25, back 14:57) is left off; 372 and 370 serve Hněvotín.",
 two('371', 80, R(OTP, SI, '14:55', 9), R(SI, OTP, '15:33', 6)), count=[('Ústín, restaurace', TP_), ('Luběnice, náves', SI)])
CUR = '372'; TO = 'Olomouc, Topolany'
line(CUR, [SI, 'Hněvotín, škola', TO, TP_], "Lutín – Hněvotín, škola – Topolany and back, then Lutín – Hněvotín, škola – Těšetice, on the real minutes.",
 two('372', 480, R(SI, TO, '13:20', '891372/13'), R(TO, SI, '13:50', '891372/16'), R(SI, TP_, '14:30', '891372/15'), empty(TP_, SI, 15), tail='Everyone gets off at Těšetice; the bus goes back to Lutín empty.'), count=[(SI, 'Hněvotín, škola'), ('Hněvotín, škola', TP_)])
CUR = '373'
line(CUR, [SI, 'Náměšť na Hané, náměstí', LU], "Lutín – Náměšť na Hané – Krakovec – Luká, two trips a day: 4:40 to Lutín and 14:30 back.",
 two('373', 480, R(SI, LU, '14:30', 7), R(LU, SI, '4:40', 2), tail='The 12:40 from Luká is the 4:40 eight hours later.'), count=[(SI, LU)])
CUR = '374'; LO, SZS, NM = 'Loučka, náves', 'Senice na Hané, železniční stanice', 'Náměšť na Hané, náměstí'
line(CUR, [SI, NM, SZS, LO],
 f"Lutín – Náměšť na Hané – Senice – Vilémov – Loučka ({rr('Senice na Hané, škola', 'Bílsko, náves')} between Senice and Loučka from 12:00 to 20:00). Simplified to every two hours over the whole road, three rounds between Senice and Loučka, and two rounds by Cholina. "
 "The short trips round Náměšť (12:30, 16:02, 16:50) and the 18:10 from Náměšť are left off.",
 two('374', 120, R(SI, LO, '14:30', 29), R(LO, SI, '15:37', 30)),
 two('374 Senice', 480, R(SZS, LO, '14:25 16:10 17:20', 23), R(LO, SZS, '13:55 15:20 16:38', 32), tail='The 16:38 is the real 16:20, later because the same bus runs the 16:10; the real 15:38 is on 374.'),
 two('374 Cholina', 480, R(SI, LO, '12:45 14:34', P2(29, SI, 'Náměšť na Hané, u železniční přejezdu', 17, LO)), R(LO, SI, '13:57 15:46', 34),
     tail='By Olbramice, Dubčany and Odrlice, restaurace. The 12:45 is the real 13:05 from Náměšť, which waits there for the bus from Lutín; the 14:34 is the real 14:30, which goes by Nové Dvory; the 15:46 has no real bus.'),
 count=[('Senice na Hané, škola', 'Bílsko, náves'), ('Drahanovice, Na Nové', 'Luběnice, náves')])
CUR = '375'
line(CUR, [OA, NM, SZS, LO], "Olomouc – Těšetice – Náměšť na Hané – Senice – Loučka, three trips each way on the real minutes. Simplified: the 13:50 ends at Senice in reality; here it runs on to Loučka. The 18:45 also calls at Olbramice in reality. The 15:25 from Senice to Drahanovice is left off.",
 two('375', 480, R(OA, LO, '13:50 15:03 18:45', 17), R(LO, OA, '12:18 15:10 17:10', 22)), count=[(OA, NM), (SZS, LO)])
CUR = '377'; OB, ND = 'Olbramice, čekárna', 'Náměšť na Hané, Nové Dvory, točna'
line(CUR, [OA, NM, OB],
 f"Olomouc – Těšetice – Náměšť na Hané – Olbramice ({rr(OA, NM)} between Olomouc and Náměšť from 12:00 to 20:00; the first buses of the morning start at Olbramice and Náměšť). Simplified to every two hours both ways; back through Náměšť, Nové Dvory.",
 two('377', 120, R(OA, OB, '16:40', 11), R(OB, OA, '15:35', J(8, ('374', 33), 6))), count=[(OA, NM), (NM, OB)])
CUR = '378'; NN, DZ = 'Drahanovice, Na Nové', 'Drahanovice, železniční stanice'
line(CUR, [NN, DZ],
 "Drahanovice village round by Kníničky, Ludéřov and Střížov, two rounds: the real 12:37 and the 16:05 from the school. The trips to Olomouc (Luběnice 14:26, Těšetice 15:00) are left off; 370, 371 and 375 run there.",
 two('378', 480, R(NN, DZ, '12:37 16:01', 6), empty(DZ, NN, 3)), count=[(NN, 'Drahanovice, Střížov, čekárna')])
CUR = '392'; HY, BU = 'Příkazy, Hynkov, restaurace', 'Křelov-Břuchotín, Břuchotín, náves'
line(CUR, [OA, OT, BU, HY],
 f"Olomouc – Křelov – Břuchotín – Příkazy – Hynkov ({rr(OT, BU)} at Břuchotín between 12:00 and 20:00, {real(OT, HY)} and {real(HY, OT)} of them to and from Hynkov). Simplified to one line, every 80 minutes to Hynkov and every 80 minutes to Břuchotín. "
 "The short round Hynkov – Příkazy (12:30, back 12:40) is left off.",
 two('392', 80, R(OA, HY, '12:27', 476), R(HY, OA, '12:03', 477), R(OA, BU, '12:44', 474), R(BU, OA, '13:17', 491), tail='Each bus runs one round to Hynkov, then one to Břuchotín.'), count=[(OT, BU), (OT, HY)])
CUR = '411'; ZV = 'Bystročice, Žerůvky, kaplička'
line(CUR, [OA, OTP, ZV, SI],
 f"Olomouc – Slavonín – Nedvězí – Bystročice – Lutín ({rr(OTP, ZV)} at Žerůvky between 12:00 and 20:00, one out and two back to Lutín). Simplified to every 80 minutes over the whole road, from Tržnice, where half of the real trips start and end; the others run to and from the bus station. "
 "The 14:30 to Olšany, u parku runs to Lutín here; Olšany has 400 too.",
 two('411', 80, R(OTP, SI, '13:22', 410), R(SI, OTP, '14:05', 411)), count=[(OTP, ZV)])
CUR = '500'; TV, KJ, DU = 'Tovačov, autobusová stanice', 'Kojetín, náměstí', 'Charváty, náves'
line(CUR, [OA, DU, TV, KJ],
 f"Olomouc – Charváty – Dub nad Moravou – Tovačov ({rr(OA, TV)} between 12:00 and 20:00), one trip each way on to Kojetín. Simplified to once an hour to Tovačov; the trip to Kojetín is on its real minutes. "
 "The 15:20 from Olomouc is probably the bus that goes on from Tovačov to Přerov as 501 at 16:15.",
 two('500', 60, R(OA, TV, '14:15', 50), R(TV, OA, '14:13', 33)),
 two('500 Kojetín', 480, R(OA, KJ, '15:00', 34), R(KJ, OA, '16:37', 41)), count=[(OA, DU), (TV, KJ)])
# ================================================================================================ coaches
CUR = '332001'; PLH = 'Pelhřimov, Říčanského III'; TA, CB, PV, PU = 'Tábor, autobusové nádraží', 'České Budějovice, autobusové nádraží', 'Prostějov, autobusová stanice', 'Prostějov, Újezd'
line(CUR, [OTP, PU, 'Brno, Dolní nádraží', TA, CB],
 "Coach Olomouc – Prostějov – Brno – Jihlava – Pelhřimov – Tábor, two trips each way (one of them only to Pelhřimov), and Prostějov – Brno – Třebíč – Telč – České Budějovice, one each way. Simplified: the coach leaves Pelhřimov at 16:15 instead of 16:30, so that one coach makes the round. The two Pelhřimov trips run only from Monday to Thursday. The morning run Olomouc 5:20 – Vyškov, back at 6:35, is left off.",
 two('332001', 480, R(OTP, TA, '14:00', 22), R(TA, OTP, '6:20', 21), kind='coach', tail='The 14:20 from Tábor is the 6:20 eight hours later.'),
 two('332001 Pelhřimov', 480, R(OTP, PLH, '11:46', 44), R(PLH, OTP, '16:15', 41), kind='coach', tail='The 19:46 from Olomouc is the 11:46 eight hours later.'),
 two('332001 České Budějovice', 480, R(PV, CB, '6:00', 2), R(CB, PU, '15:30', 1), empty(PU, PV, 3), kind='coach', tail='The 14:00 from Prostějov is the 6:00 eight hours later.'), count=[(OTP, 'Brno, Dolní nádraží')])
CUR = '721308'; ZL, OHC, PR = 'Zlín, autobusové nádraží', OH, 'Přerov, autobusové nádraží'
line(CUR, [OHC, PR, ZL],
 "Coach 308 of RegioJet, Olomouc – Přerov – Zlín, six trips a day each way, all on their real minutes. The trips of 308 between Brno, Olomouc, Frýdek-Místek and Ostrava are on the Brno buses page.",
 two('308 Zlín', 480, R(OHC, ZL, '12:20 16:20 18:20', 56), R(ZL, OHC, '14:15 16:15 18:15', 63), kind='coach'), count=[(OHC, ZL)])
CUR = '940831'; UZ = 'Brno, Úzká'
line(CUR, [OTP, 'Prostějov, autobusová stanice', UZ],
 "Evening coach of RETROBUS, Olomouc – Prostějov – Vyškov – Brno and back, every workday except 24 December to 3 January.",
 two('940831', 480, R(OTP, UZ, '21:05', 11), R(UZ, OTP, '22:35', 12), kind='coach', tail='Only these two are real: the 5:05 and 13:05 from Olomouc and the 6:35 and 14:35 from Brno are repeats with no real coach.'), count=[(OTP, UZ)])

UNMODELLED = {
 '000015': "Coach of REGABUS Plzeň – Praha – Brno – Olomouc to Ukraine, daily only from 1 January 2027 and without Olomouc on the way back; no coach is recorded on it.",
 '000277': "Coach of ROCA TRAVELINO Karlovy Vary – Plzeň – Praha – Hradec Králové – Olomouc to Ukraine, daily; no coach is recorded on it.",
 '320926': "Coach of UNITED BUSES České Budějovice – Telč – Třebíč – Brno – Prostějov – Olomouc, daily (from Olomouc 14:25, to Olomouc 14:35); it belongs to the Českobudějovicko page, which is not made yet.",
 '311': "One trip in the afternoon (Litovel 14:25 to Slatinice); its stops are on 305, 374, 374 Cholina and 370. From Litovel to Senice and Náměšť people change at Vilémov: 305 at 14:49, 375 at 15:17.",
 '324': "Three trips in the morning (6:00 to 7:44), none in the afternoon; its stops are on 326 and 332.",
 '349': "Three trips in the afternoon between Výkleky or Velký Újezd and Hlubočky, MORA (13:20, and 14:35 and 14:40 the other way). Every stop they call at is on 343, 344, 345, 348 or 350; between Velký Újezd and MORA people change at Mrsklesy, where 344 and 343 call.",
 '376': "Two trips a day (Loučka 8:10, Litovel 11:54); its stops are on 305, 374, 374 Cholina and 375.",
 '332004': "On a workday this coach runs only between Brno and Kaplice; it has no stop in the Olomoucký kraj."}
COVERAGE = {
 'Olšany u Prostějova, u parku': "One trip of 411 (Olomouc 14:30, one way); 400 on the Prostějovsko page serves the stop.",
 'Olomouc, Řepčín, Máchova': "A stop in the city on two trips of 302 (Litovel, rozcestí k cukrovaru 12:45 and 13:25).",
 'Olomouc, Řepčín, železárny': "A stop in the city on three trips of 302 (Litovel, rozcestí k cukrovaru 12:45 and 13:25, Olomouc 14:10).",
 'Olomouc, Technologický park': "A stop in the city on five trips of 370 (12:40 and 13:00 from Slatinice, 12:55, 14:00 and 15:00 from Olomouc); the city lines serve it.",
 'Olomouc, Zenit': "A stop in the city on two trips of 370 (Olomouc 14:25 and 15:45).",
 'Olomouc, Dvořákova': "A stop in the city on two trips of 375 (Loučka 17:10, Olomouc 18:45).",
 'Litovel, Savín, náves': "On two trips of 304 (11:55 and 15:25 from Konice); Savín, rozcestí and Savín, Na Pindě are on 304.",
 'Šumvald, rozcestí Libina': "On one trip of 325 (Libina, u Cásků 16:50) that takes another road to Uničov.",
 'Troubelice, u kaple': "On one trip of 325 (Libina 17:50); the other stops of Troubelice are on 325 and 327.",
 'Újezd, Rybníček, rozcestí': "On one trip of 326 (Uničov 14:43), which runs the round the other way.",
 'Svésedlice, rozcestí': "On one trip of 347 (Olomouc 16:47); Svésedlice, obecní úřad is on 343, 347 and 348.",
 'Blatec, náves': "On two trips of 500 (Tovačov 12:55, Olomouc 13:50); Blatec, rozcestí is on 500.",
 'Tovačov, U učiliště': "On two trips of 500 (Tovačov 14:45 and 15:10); the bus station of Tovačov is on 500."}
STATE = [['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable on 15 December; no diversion is in force.'],
         ['out', '348 Velký Týnec – Grygov 15:15 and 15:23', 'They run on Tuesdays and Thursdays only.']]

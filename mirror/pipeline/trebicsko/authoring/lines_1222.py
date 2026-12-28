# Run by set_lines.py (its helpers R, P2, PN, two, line, empty are in scope). One block per public line.
def real(a, b, L=None):
    """the real trips of the line that leave a between 12:00 and 20:00 and call at b later"""
    a, b = S(a, L), S(b, L); return sum(1 for t in T[L or CUR] if a in t['S'] and b in t['S'][t['S'].index(a) + 1:] and 720 <= t['times'][t['S'].index(a)] < 1200)
def rr(a, b): return f'{real(a, b)} out, {real(b, a)} back'
W = 'between 12:00 and 20:00'
# ================================================================================================ town lines of Třebíč (BORS)
CUR = '795001'
line(CUR, [PV, KN, ZR],
 f"Poliklinika Vltavínská – Karlovo náměstí – Za Rybníkem ({rr(PV, ZR)} {W}). Simplified to every 40 minutes; the real buses run every 30 minutes from 13:42 to 15:48 and about once an hour before and after that.",
 two('MHD Třebíč 1', 40, R(PV, ZR, '14:22', 34), R(ZR, PV, '14:18', 27)), count=[(PV, ZR)])
CUR = '795004'
line(CUR, [PV, KN, HA],
 f"Hotel Atom – Karlovo náměstí – Poliklinika Vltavínská ({rr(HA, PV)} {W}). Simplified to every 20 minutes; the real buses run every 15 minutes until about 16:15 and every 30 after that. "
 "Towards Hotel Atom they go round by A. Kratochvíla, Míčova, Generála Svobody and Poliklinika Hájek, the other way straight by Modřínová.",
 two('MHD Třebíč 4', 20, R(HA, PV, '14:18', 78), R(PV, HA, '14:11', 81)), count=[(HA, PV)])
CUR = '795005'; DD = 'Třebíč, Dům dětí a mládeže'
line(CUR, [ZR, KN, NH, UH],
 f"Za Rybníkem – Karlovo náměstí – Na Holečku, some trips one stop further to U Hřbitova ({rr(ZR, NH)} {W}). Simplified to two lines, each every 40 minutes: one by Koželužská to U Hřbitova, one by Dům dětí a mládeže to Na Holečku. "
 "In reality both roads are used in the afternoon, Dům dětí a mládeže mostly after 14:00.",
 two('MHD Třebíč 5', 40, R(ZR, UH, '14:33', 87), R(UH, ZR, '14:33', 76)),
 two('MHD Třebíč 5 Dům dětí', 40, R(ZR, NH, '14:08', 111), R(NH, ZR, '14:11', 108)), count=[(ZR, NH), (NH, ZR)])
CUR = '795010'; LV = 'Třebíč, Lavického'
line(CUR, [UH, KN, PV],
 f"U Hřbitova – Karlovo náměstí – Poliklinika Vltavínská ({rr(UH, PV)} {W}), on two roads: by Lavického and by Generála Svobody and Na Holečku. Simplified: every 45 minutes by Lavického and every 90 by Na Holečku. "
 "The evening trips that run only between U Hřbitova and Karlovo náměstí (18:01 and 19:01 in by Týn and Sýpky, 18:46 and 19:46 out) run over the whole road by Lavického here.",
 two('MHD Třebíč 10', 45, R(UH, PV, '14:30', 33), R(PV, UH, '14:15', 44)),
 two('MHD Třebíč 10 Na Holečku', 90, R(UH, PV, '14:42', 45), R(PV, UH, '13:53', 30)), count=[(UH, KN), (LV, KN)])
CUR = '795011'
line(CUR, [KN, HA, NH],
 "A round from Karlovo náměstí by Kaufland, Hotel Atom, Na Holečku, Týn and Zámek, six times between 12:47 and 16:47. Once an hour at :47, so that Týn, which also has two evening buses of line 10 in reality, keeps as many buses as it has. In the morning some real buses run the round the other way.",
 two('MHD Třebíč 11', 60, R(KN, KN, '13:47', 11)), count=[(KN, HA)])
CUR = '795012'; PT = 'Třebíč, Ptáčov'
line(CUR, [KN, PT],
 f"Karlovo náměstí – Ptáčov ({rr(KN, PT)} {W}). Simplified to every two hours; the real trips are up to half an hour from those here.",
 two('MHD Třebíč 12', 120, R(KN, PT, '15:30', 19), R(PT, KN, '15:14', 20)), count=[(KN, PT)])
CUR = '795013'
line(CUR, [KN, JI],
 "Karlovo náměstí – Kožichovice, Jitona (the factory) around the change of shifts, on the real minutes. The 13:26 out and the 14:12 back, 11 and 18 minutes from another trip, are left off: they would need a second bus. 407 Jitona runs to the factory too.",
 two('MHD Třebíč 13', 480, R(KN, JI, '13:15 14:15 15:15', 17), R(JI, KN, '13:32 14:30 15:42', 18, lay=1)), count=[(KN, JI)])
CUR = '795014'; PO_, SS = 'Třebíč, Poušov', 'Třebíč, Stop shop'
line(CUR, [ZR, KN, PV],
 f"Za Rybníkem – Karlovo náměstí – Poliklinika Vltavínská ({rr(ZR, PV)} {W}); towards Za Rybníkem {real(PV, S(PO_))} trips go by Poušov. Simplified: once an hour, back by Stop shop, and every two hours by Poušov and Stop shop both ways. "
 "The 14:50, which starts at Karlovo náměstí, and the 15:56, which ends at the railway station, run over the whole road here.",
 two('MHD Třebíč 14', 60, R(ZR, PV, '14:33', 45), R(PV, ZR, '14:01', 46)),
 two('MHD Třebíč 14 Poušov', 120, R(ZR, PV, '15:56', PN(ZR, 29, 'Třebíč, Březinova', 65, PV)), R(PV, ZR, '14:36', 120)), count=[(ZR, KN), (PV, KN), (PV, PO_)])
# ================================================================================================ Třebíč – Jaroměřice – Moravské Budějovice – Jemnice
CUR = '370'
line(CUR, [TA, JA, MB, JE],
 f"Třebíč – Jaroměřice – Moravské Budějovice – Jemnice once an hour, and short trips to Moravské Budějovice in between ({real(TA, MB)} out and {real(MB, TA)} back between the two towns {W}, {real(TA, JE)} and {real(JE, TA)} of them to and from Jemnice). "
 "Simplified: every bus to Jemnice calls at all stops and goes by Mladoňovice and Lhotice, as the 18:00 does; in reality every second bus goes by Lhotice and only some call at every stop. The full road takes at most three minutes longer. The short trips run once an hour both ways. "
 "Two fast buses to Moravské Budějovice, Třebíč 13:50 and 14:50 (37 minutes, seven stops), have no line of their own. The 14:20, which starts at Koželužská, and the 17:20 go through Blatnice and Lukov in reality; Blatnice has 380 and 383, Lukov 385.",
 two('370', 60, R(TA, JE, '14:00', 47), R(JE, TA, '14:43', 46)),
 two('370 Moravské Budějovice', 60, R(TA, MB, '15:20', 37), R(MB, TA, '15:02', 38)), count=[(TA, MB), (MB, JE), ('Petrůvky, rozcestí 1.0', JA)])
CUR = '384'
line(CUR, [TA, 'Kojetice', JA],
 f"Třebíč – Kojetice – Šebkovice – Jaroměřice ({rr(TA, JA)} {W}), once an hour as the real buses run from 12:43 to 16:43. At Jaroměřice the bus runs the round of 383 through Bohušice and Blatnice before it goes back, so 383 needs no bus of its own; the real round runs at 13:45, 14:50, 15:50 and 17:50. "
 "The 12:17 from Jaroměřice ends at Šebkovice in reality and the 18:17 at the railway station; here both run to Třebíč. The 14:20 from Kojetice and the 18:32 from the railway station are left off: the hourly line runs there.",
 two('384 + 383', 60, R(TA, JA, '14:43', 17), R(JA, JA, '13:50', 6, L='383'), R(JA, TA, '14:17', 18, lay=1), tail='The second row is the round of 383.'), count=[(TA, JA)])
CUR = '383'
LINES[CUR] = dict(core=[JA, S('Blatnice, obecní úřad')], note="The round Jaroměřice – Bohušice – Blatnice – Jaroměřice runs once an hour with the buses of 384 (on the card of 384); the real one runs at 13:45, 14:50, 15:50 and 17:50.", sim=[])
CUR = '381'; PR, MI = 'Příštpo', 'Třebíč, Míčova'
line(CUR, [MI, TA, JA, PR],
 f"Třebíč – Ratibořice – Jaroměřice – Příštpo ({rr(TA, PR)} over the whole road, {rr(TA, 'Jaroměřice nad Rokytnou, Ratibořice')} at Ratibořice {W}). Simplified to every two hours; every bus runs from and to Míčova in Třebíč, as two of the real ones do (from Míčova at 14:23, from Příštpo at 13:30), out by Příložany as the 12:40 and back through Boňov. "
 "The short trips 13:40 and 14:15 to Jaroměřice and 14:44 back have no line of their own; 370 runs between the two towns twice an hour, and Ratibořice and Boňov have a bus an hour before and after them.",
 two('381', 120, R(MI, PR, '14:33', P2(11, MI, JA, 5, PR), rt=56, knot=TA, knot_rt=7, core_to='Výčapy'), R(PR, MI, '13:30', 10, lay=1), tail='It leaves Třebíč, autobusové nádraží at 14:40, 16:40 …'), count=[(TA, PR), (TA, 'Jaroměřice nad Rokytnou, Ratibořice')])
CUR = '382'; VA, HU, CA = 'Jaroměřice nad Rokytnou, Vacenovice', 'Horní Újezd', 'Čáslavice'
line(CUR, [JA, VA, HU, CA],
 "School buses from Jaroměřice to Vacenovice, which has no other bus in the village, on the real minutes: 14:12 round by Výčapy, Petrůvky and Slavice to Horní Újezd and back at 14:42, 15:22 to Vacenovice and back, and 12:50 and 14:12 from Čáslavice. "
 "In reality the 14:12 from Čáslavice ends at Kojetice at 14:19; here it runs on to Jaroměřice.",
 two('382', 480, R(JA, HU, '14:12', 5), R(HU, JA, '14:42', 10), R(JA, VA, '15:22', 7), R(VA, JA, '15:30', 12)),
 two('382 Čáslavice', 480, R(CA, JA, '12:50 14:12', 6), R(JA, CA, '13:45 14:47', 3), tail='The 14:47 from Jaroměřice is the 6:47 eight hours later; the 13:45 has no real bus.'), count=[(JA, VA), (CA, 'Kojetice')])
CUR = '372'; HOS = 'Hostim, náměstí'
line(CUR, [MB, HOS, HR],
 f"Moravské Budějovice – Hostim – Slatina – Biskupice – Hrotovice ({rr(MB, HOS)} at Hostim {W}, {real(MB, HR)} and {real(HR, MB)} of them to and from Hrotovice). Simplified to every two hours over the whole road; in reality the 13:43 and the 15:43 turn at Hostim. "
 "The 14:43 to Hrotovice is 60 minutes from a trip here, the 15:48 back 50 and the 14:00 from Hostim 45.",
 two('372', 120, R(MB, HR, '13:43', 9), R(HR, MB, '14:38', 14)), count=[(MB, HOS), (MB, HR)])
CUR = '373'; DE = 'Dešov'
line(CUR, [MB, DE, JE],
 f"Moravské Budějovice – Dešov – Vysočany – Police – Jemnice ({real(MB, JE)} out, {real(JE, MB)} back over the whole road {W}; {real(MB, DE)} out, {real(DE, MB)} back at Dešov). Every two hours to Jemnice by Kojatice and Velký Újezd, and every two hours in between to Dešov by Láz, both with the same two buses. "
 "The 16:15 from Jemnice goes by Láz in reality; the 18:05 from Jemnice ends at Dešov, and the bus of the 15:47 stays there. The 11:47 to Jemnice runs at 12:47 here.",
 two('373', 120, R(MB, JE, '12:47', 17), R(JE, MB, '14:15', 14), R(MB, DE, '13:47', 11), R(DE, MB, '14:12', 12), tail='The first two rows go to Jemnice, the other two to Dešov.'), count=[(MB, DE), (MB, JE)])
CUR = '380'
line(CUR, [MB, JA, HR, EDU],
 f"Moravské Budějovice – Jaroměřice – Hrotovice – Dukovany, the power plant ({rr(MB, 'Slavětice')} {W}). Simplified to every two hours, on the minutes of the 14:42 out and the 15:28 back; the 13:42 out and the 12:28 and 14:28 back are an hour from a trip here. The 18:42 ends at Slavětice in reality.",
 two('380', 120, R(MB, EDU, '14:42', 11), R(EDU, MB, '15:28', 14, lay=1), tail='The bus turns at the power plant in one minute, as in the timetable.'), count=[(MB, 'Slavětice')])
CUR = '832'; PA = 'Pavlice, na kopci'
line(CUR, [MB, PA],
 f"Moravské Budějovice – Častohostice – Blížkovice – Pavlice ({rr(MB, PA)} {W}). Two of the three real trips back go by Blanné, Prokopov and Hostim. Simplified: every two hours both ways, back in turn by Ctidružice and by Blanné, Prokopov and Hostim, always through Blížkovice. "
 "The 14:47 out is an hour from a trip here and the 13:58 back a little more; the real bus back at 11:46 has the 12:46 here.",
 two('832', 240, R(MB, PA, '15:47', 11), R(PA, MB, '16:46', 14), R(MB, PA, '17:47', 13), R(PA, MB, '15:08', 10), tail='The fourth row goes by Blanné.'), count=[(MB, PA)])
CUR = '937'; BU, BD, DM = 'Budkov', 'Budeč [JH]', 'Domamil'
line(CUR, [MB, DM, BD],
 f"Moravské Budějovice – Domamil – Budeč every two hours, always through Budkov, where only the 15:47 and the 18:47 go in reality, and every two hours in between to Budkov, back by Lesonice and Jakubov ({rr(MB, DM)} at Domamil {W}). "
 "The 15:47 runs on from Budkov to Budeč in reality, where the bus ends its day: five buses go to Budeč in the afternoon and three come back. The 13:09 starts at Domamil in reality, here at Budkov at 13:10.",
 two('937', 120, R(MB, BD, '14:47', 13), R(BD, MB, '15:35', 10)),
 two('937 Budkov', 120, R(MB, BU, '13:47', 9), R(BU, MB, '15:10', 12)), count=[(MB, DM), (MB, BD)])
CUR = '938'
line(CUR, [MB, BU, JE],
 f"Moravské Budějovice – Nové Syrovice – Budkov – Jemnice ({rr(MB, BU)} over the road as far as Budkov {W}). Simplified to every two hours over the whole road. The one round between Budkov and Jemnice has a line of its own, because in the afternoon only this bus calls in the village of Budeč on the way to Jemnice. "
 "The 17:47 ends its day at Chotěbudice in reality; here buses leave at 16:47 and 18:47.",
 two('938', 120, R(MB, JE, '14:47', 7), R(JE, MB, '13:49', 10)),
 two('938 Budeč', 480, R(BU, JE, '14:20', 15), R(JE, BU, '14:49', 16), tail='The real bus leaves Jemnice at 14:39, before this one is there.'), count=[(MB, BU), (BU, JE), (BD, JE)])
CUR = '379'; JR = 'Jiratice'
line(CUR, [JE, JR], "Jemnice – Jiratice, which has no other line: one round in the afternoon, on the real minutes.",
 two('379', 480, R(JE, JR, '14:20', 3), R(JR, JE, '14:28', 4, lay=1)), count=[(JE, JR)])
CUR = '385'; SK = 'Šebkovice'; RI = 'Římov'; VEV = 'Rokytnice nad Rokytnou, Veverka'
line(CUR, [TA, VEV, CA, SK, MB],
 f"Třebíč – Římov – Čáslavice – Šebkovice – Moravské Budějovice, on two roads: by Loukovice, and by Babice and Lesonice ({rr(SK, MB)} at Šebkovice towards and from Moravské Budějovice {W}, {rr(TA, RI)} between Třebíč and Římov). "
 "Simplified to every two hours on each road, together once an hour. The buses by Loukovice also go round by Čechočovice, Markvartice, Chlístov and Veverka, both ways, as the 12:15 from Moravské Budějovice does on its way to Třebíč; Veverka has no other bus, 407 stops only at the turn-off. "
 "In reality the 12:15 goes by Babice, and the 15:50, 16:45 and 18:45 from Moravské Budějovice end at Čáslavice and Římov. "
 "The 13:45 from Moravské Budějovice leaves at 13:40 here, so that one bus is enough. "
 "The 13:35 and the 17:40 from Třebíč go by Loukovice; the buses at these minutes go by Babice here, and Loukovice has one an hour before and after.",
 two('385', 120, R(TA, MB, '14:40', P2(22, TA, CA, 16, MB)), R(MB, TA, '13:40', P2(13, MB, CA, 11, TA)), tail='By Veverka and Loukovice.'),
 two('385 Babice', 120, R(TA, MB, '13:45', P2(16, TA, CA, 18, MB)), R(MB, TA, '14:45', 15), tail='By Babice and Lesonice.'), count=[(SK, MB), (TA, RI), (TA, VEV)])
CUR = '405'; CI = 'Cidlina'; LE = 'Lesonice'; PC = 'Třebíč, Průmyslová čtvrť'
line(CUR, [PC, TA, CA, BU, JE],
 f"Jemnice – Budkov – Lesonice – Čáslavice – Třebíč every two hours, and every two hours in between to Cidlina, which has no other bus in the village ({rr(TA, LE)} at Lesonice {W}). Simplified: every bus to Jemnice makes the round by Třebelovice and Rácovice, as the 12:55 and the 14:55 do, and all run from and to Průmyslová čtvrť, where the 14:55 starts at 14:37. "
 "The 18:55 ends its day at Budkov in reality, and so does the 15:50, which goes through Cidlina and here turns there: to Budkov five buses run in the afternoon and three come back.",
 two('405', 120, R(PC, JE, '14:46', 14, rt=94, knot=TA, knot_rt=9, core_to=BU), R(JE, PC, '14:55', P2(17, JE, TA, 1, PC)), tail='It leaves Třebíč, autobusové nádraží at 14:55, 16:55 …'),
 two('405 Cidlina', 120, R(TA, CI, '13:45', 12), R(CI, TA, '14:28', 15, lay=1)), count=[(TA, LE), (TA, BU)])
# ================================================================================================ Třebíč to the west and north
CUR = '935'; DA, ZE, MZ = 'Dačice, autobusové nádraží', 'Želetava', 'Meziříčko'
line(CUR, [TZ, ZE, 'Nová Říše, náměstí', DA],
 f"Třebíč – Želetava – Nová Říše – Dačice every two hours, on the real minutes, and every two hours in between by Šašovice to Meziříčko ({rr(TZ, ZE)} at Želetava {W}). In reality one bus goes to Meziříčko, at 14:00, back at 15:05, and the 16:02 ends at Želetava.",
 two('935', 120, R(TZ, DA, '13:02', 11), R(DA, TZ, '13:45', 14)),
 two('935 Meziříčko', 120, R(TZ, MZ, '14:00', 13), R(MZ, TZ, '15:05', 16)), count=[(TZ, ZE), (TZ, DA)])
CUR = '407'; DB, CH, PRE = 'Dlouhá Brtnice, obecní úřad', 'Chlístov [TR]', 'Předín'
line(CUR, [JI, TZ, PRE, DB],
 f"Třebíč – Stařeč – Předín – Opatov – Dlouhá Brtnice every two hours ({rr(TA, PRE)} at Předín {W}), and the bus for the shifts at Kožichovice, Jitona, on its real minutes. "
 "The 13:35 from Třebíč to Chlístov is left off: a bus leaves for Chlístov half an hour later. The 12:28 from Opatov to Dlouhá Brtnice is left off too, the main line follows 20 minutes later.",
 two('407', 120, R(TZ, DB, '14:05', 27), R(DB, TZ, '15:08', 28)),
 two('407 Jitona', 480, R(DB, JI, '12:38', 20), R(JI, DB, '14:21', 25)), count=[(TA, PRE), (TA, CH)])
CUR = '421'; HV, OK_, NV = 'Hvězdoňovice', 'Okříšky, autobusové nádraží', 'Nová Ves, MANN+HUMMEL'
line(CUR, [TA, NV, OK_, HV],
 f"Třebíč – Nová Ves – Okříšky – Heraltice – Hvězdoňovice ({rr(TA, OK_)} at Okříšky {W}). Some real buses make a round between Třebíč and Hvězdoňovice, two of them out by Okříšky and back by Krahulov (12:25 and 14:25), two the other way (12:55 and 14:55). "
 "Simplified to three lines: every two hours there and back, every two hours the round out by Okříšky, and the round out by Krahulov on its two real minutes. "
 "The buses there and back always go through the village of Sokolí, where only the 15:20 goes in reality; the 13:05 out and the 14:03 back go round through the town by Hotel Atom, and the 17:25 and the 18:10 turn at Okříšky. The 16:25 and the 18:25 end at Hvězdoňovice. "
 "The 16:33 of 455 from Mohelno runs on at Třebíč as 421 to Okříšky at 17:25, passengers stay on; here the 421 leaves at 17:20, before that bus is in, and people take 420 (Jihlavsko page) at 17:35.",
 two('421', 120, R(TA, HV, '15:20', 18), R(HV, TA, '14:03', 17)),
 two('421 Okříšky', 120, R(TA, TA, '14:25', '796421/12'), tail='Out by Okříšky, back by Krahulov.'),
 two('421 Krahulov', 480, R(TA, TA, '12:55 14:55', '796421/11'), tail='Out by Krahulov, back by Okříšky.'), count=[(TA, OK_), (OK_, HV), (TA, 'Krahulov, rozcestí')])
CUR = '422'; CL = 'Červená Lhota'
line(CUR, [TA, OK_, CL], "Třebíč – Krahulov – Okříšky – Přibyslavice – Číhalín – Červená Lhota, one round in the afternoon, on the real minutes.",
 two('422', 480, R(TA, CL, '13:55', 3), R(CL, TA, '14:32', 4)), count=[(TA, CL)])
CUR = '423'; RZ, HZ, BE, BOC = 'Rudíkov, ZD', 'Hroznatín', 'Benetice, škola', 'Bochovice'
line(CUR, [TA, BE, BOC, 'Vlčatín', RZ],
 f"Třebíč – Benetice – Bochovice – Vlčatín – Rudíkov, back round by Hroznatín and Přeckov ({rr(TA, BOC)} between Třebíč and Bochovice {W}). Simplified to every two hours over the whole road; the 16:40 and the 18:40 end at Vlčatín in reality. The 13:40 from Třebíč is an hour from a trip here, and the 12:35 from Horní Heřmanice to the school at Benetice a little more; the 11:35 from Třebíč runs at 12:40. "
 "The short road by Přeckov to Hroznatín has a line of its own: the 15:40 out, the 17:00 from Rudíkov back, and a bus at 12:32 for the one that really starts at Benetice at 12:54 and runs to Rudíkov. The 13:15 from Hroznatín has no real bus on the short road; the real one goes round by Bochovice.",
 two('423', 120, R(TA, RZ, '14:40', 9), R(RZ, TA, '15:00', 14)),
 two('423 Hroznatín', 480, R(TA, HZ, '12:32 15:40', 11), R(HZ, TA, '13:15 17:09', 16)), count=[(TA, BE), (TA, BOC)])
CUR = '471'; KS, CLM, CL = 'Kamenice, škola', 'Chlum [TR]', 'Červená Lhota'
LINES[CUR] = dict(core=[TA, S(CL), S(CLM), S(KS)], sim=[], note=f"Třebíč – Červená Lhota – Čechtín – Chlum – Kamenice ({rr(TA, CL)} at Červená Lhota {W}). Most buses run on at Kamenice as 470 or 472 to Jihlava or come from there, so the line is on the Jihlavsko page, on the cards of 470 (470 + 471) and 472 (472 + 471), each every two hours. "
 "From Třebíč they leave at 13:50 and 14:40, from Kamenice at about 14:25 and 13:30, and every two hours before and after that. "
 "The real 12:30 from Kamenice, škola is not among them, but a bus leaves Kamenice, náměstí at about 12:25; the 11:40 from Třebíč, at Chlum at 12:07, has the 12:40 here.")
# ================================================================================================ Třebíč to the south-east
CUR = '480'; DO, RO = 'Dukovany, obec', 'Rouchovany'
line(CUR, [TA, HR, DO],
 f"Třebíč – Třebenice – Hrotovice – Rouchovany – Dukovany once an hour ({rr(TA, HR)} {W}), on the real minutes. The 14:15, which ends at Rouchovany, is left off: a bus leaves at 14:40. The 18:40 ends at Rouchovany in reality. The 14:17 from Dukovany goes through Dolní Vilémovice, which has 481. Every bus out goes through Okrašovice, where only the 16:40 goes in reality.",
 two('480', 60, R(TA, DO, '14:40', 23), R(DO, TA, '15:17', 22)), count=[(TA, HR), (HR, DO)])
CUR = '481'; DV, PZ = 'Dolní Vilémovice', 'Slavičky, Pozďátky'
line(CUR, [TA, DV, 'Dalešice, škola', HR],
 f"Třebíč – Klučov – Dolní Vilémovice – Dalešice – Hrotovice every two hours, and every two hours in between a round by Dolní Vilémovice and Slavičky to Pozďátky ({rr(TA, DV)} at Dolní Vilémovice {W}). In reality the 13:43, which leaves Třebíč by Demlova and Družstevní, ends at Dolní Vilémovice, and only the 15:35 goes on to Pozďátky, back at 16:10. "
 "The 14:35 out and the 13:29 back go by Valeč in reality, which has 480 every hour.",
 two('481', 120, R(TA, HR, '12:35', 5), R(HR, TA, '13:37', 14)),
 two('481 Pozďátky', 120, R(TA, PZ, '13:35', 11), R(PZ, TA, '14:10', 18)), count=[(TA, DV), (TA, HR)])
CUR = '482'; TV, BI, RH = 'Tavíkovice, hostinec', 'Biskupice-Pulkov, Biskupice', 'Radkovice u Hrotovic'
line(CUR, [TA, 'Myslibořice', RH, TV],
 f"Třebíč – Myslibořice – Radkovice – Rouchovany – Tavíkovice ({rr(TA, RH)} at Radkovice {W}). Simplified to every 90 minutes; the trip to Biskupice by Zárubice has a line of its own. In reality the bus from Biskupice at 15:48 goes only to Radkovice and people change there; here it runs on to Třebíč. "
 "The 17:05 from Radkovice to Biskupice is left off, Biskupice also has 372 and 814; so is the 19:32 from Tavíkovice to Rouchovany.",
 two('482', 90, R(TA, TV, '15:15', 13), R(TV, TA, '14:01', 16)),
 two('482 Biskupice', 480, R(TA, BI, '14:45', 11), R(BI, TA, '15:48', 6)), count=[(TA, RH), (RH, TV)])
CUR = '483'; TR_, OD = 'Třebenice', 'Odunec'
line(CUR, [TA, PZ, TR_, HR],
 "Třebíč – Pozďátky – Třebenice and back, then Třebíč – Valeč – Odunec – Hrotovice, one bus on its real minutes; Odunec has no other line. The 15:48 from Hrotovice has no real bus; the real way back is the 6:42. The morning trip to Kožichovice (7:16, back 7:30) is left off, 480 runs there.",
 two('483', 480, R(TA, TR_, '13:45', '795483/3'), R(TR_, TA, '14:24', '795483/6', lay=1), R(TA, HR, '15:00', '795483/5'), R(HR, TA, '15:48', '795483/2')), count=[(TA, OD), (TA, PZ)])
# ================================================================================================ Náměšť, Budišov, Velká Bíteš
CUR = '105'; BS, TS = 'Budišov', 'Tasov [ZR]'
line(CUR, [TA, BS, TS, VB, VP],
 f"Třebíč – Budišov – Tasov – Velká Bíteš every two hours ({rr(TA, VB)} between Třebíč and Velká Bíteš {W}), and every two hours in between to Budišov ({rr(TA, BS)} at Budišov), all with the same two buses. The 18:35 from Třebíč ends its day at Tasov in reality. "
 "Two real trips run through Třebíč to the factory at Kožichovice, Jitona: the 12:13 from Velká Bíteš is there at 13:28, and the 14:35 from Třebíč starts there at 14:18. MHD Třebíč 13 (13:15 from Karlovo náměstí, 14:30 from Jitona) and 407 Jitona serve the factory at these times. "
 "The school trip Velká Bíteš – Holubí Zhoř (12:50, back 13:05) is left off; the main line runs there about half an hour before it.",
 two('105', 120, R(TA, VP, '12:35', 11), R(VP, TA, '14:14', 16), R(TA, BS, '13:35', 13), R(BS, TA, '14:03', 14), tail='The first two rows go to Velká Bíteš, the other two to Budišov.'), count=[(TA, BS), (BS, TS), (TS, VB)])
CUR = '450'; ST, KO = 'Studenec', 'Koněšín'
line(CUR, [KO, ST, NO, VB, VP],
 f"Studenec – Náměšť nad Oslavou – Jinošov – Velká Bíteš ({rr(ST, NO)} between Studenec and Náměšť {W}, {rr(NO, VB)} between Náměšť and Velká Bíteš). Once an hour, which puts every real trip within ten minutes. "
 "Simplified: every bus runs from and to Koněšín, as the 18:59 from Koněšín and the 18:09 from Velká Bíteš do, and towards Velká Bíteš through Zňátky, as the 16:03 from Studenec. "
 "The 13:37 from Třebíč to Náměšť has no line of its own: 452 is the direct line between the two towns. From Vladislav to Náměšť, and from Třebíč to Okarec, Vícenice and Zňátky, people take 455 at 14:05, change at Studenec after half an hour and are there an hour later than with the real bus. The 13:22 from Velká Bíteš goes through Košíkov in reality.",
 two('450', 60, R(KO, VP, '15:00', PN(KO, 23, ST, 19, NO, 13, VP)), R(VP, KO, '14:09', 24)), count=[(ST, NO), (NO, VB)])
CUR = '451'; JS, CK, HL = 'Jasenice', 'Čikov', 'Hluboké'
line(CUR, [NO, HL, JS, VB, VP],
 f"Náměšť nad Oslavou – Hluboké – Jasenice – Velká Bíteš ({rr(NO, JS)} at Jasenice {W}). Simplified to every 90 minutes, out by Hluboké as the 13:37 and back straight as the 14:25; the 14:37 and the 16:37 go straight in reality. The two trips to Čikov are on their real minutes. The 13:32 starts at the school in Náměšť, here at the bus station.",
 two('451', 90, R(NO, VP, '13:37', 8), R(VP, NO, '14:25', 11)),
 two('451 Čikov', 480, R(NO, CK, '15:37 18:37', 12), R(CK, NO, '16:12 19:33', 9), tail='The 19:33 is the 11:33 eight hours later; the 16:12 has no real bus.'), count=[(NO, JS), (NO, VB)])
CUR = '452'; ZH, PY = 'Zahrádka [TR]', 'Pyšel'
line(CUR, [TA, PY, ZH, NO],
 f"Třebíč – Smrk – Pyšel – Ocmanice – Náměšť nad Oslavou ({rr(TA, NO)} {W}, and the 18:40 from Náměšť as far as Pyšel). Once an hour, which puts all of them within six minutes. "
 "Simplified: every bus goes out by Častotice, as the 14:35, and back by Jedov, as the school trip 13:55 from Náměšť to Zahrádka; that trip and its way back at 14:21 have no line of their own.",
 two('452', 60, R(TA, NO, '14:35', 17), R(NO, TA, '14:34', P2(52, NO, ZH, 12, TA))), count=[(TA, PY), (PY, NO)])
CUR = '453'
line(CUR, [TA, 'Vladislav', BS, PY, TS],
 f"Třebíč – Vladislav – Budišov – Pyšel – Tasov ({rr(TA, TS)} {W}): every 160 minutes, all five real trips within three minutes.",
 two('453', 160, R(TA, TS, '14:57', 5), R(TS, TA, '15:47', 8)), count=[(TA, TS)])
CUR = '454'; HK = 'Hartvíkovice'
line(CUR, [NK, NO, HK],
 f"Náměšť nad Oslavou – Sedlec – Hartvíkovice ({rr(NK, HK)} {W}). Once an hour with one bus, which puts all real trips within five minutes. Simplified: every bus goes out through Zňátky, as three of the five real ones. "
 "The 13:40 out goes by the school in Náměšť and the 14:18 from Hartvíkovice by Třesov in reality; from Třesov no bus goes to Náměšť here, it has 455.",
 two('454', 60, R(NK, HK, '15:40', 19), R(HK, NK, '15:15', 18)), count=[(NK, HK)])
CUR = '455'; MO, KRM = 'Mohelno', 'Kramolín [TR]'
line(CUR, [NV, TA, ST, HK, MO],
 f"Třebíč – Studenec – Hartvíkovice – Mohelno ({rr('Třebíč, Nemocnice', HK)} at Hartvíkovice {W}). Simplified to every 90 minutes, always through Kramolín. The bus for the shifts at MANN+HUMMEL in Nová Ves runs through between Mohelno and Nová Ves by Petrovice, and one bus goes by Koněšín to the power plant at Dukovany; both are on their real minutes. "
 "The 16:33 of 455 from Mohelno runs on at Třebíč as 421 to Okříšky at 17:25, passengers stay on; here the 421 leaves at 17:20, before that bus is in, and people take 420 (Jihlavsko page) at 17:35.",
 two('455', 90, R(TA, MO, '15:35', 21), R(MO, TA, '15:03', 16)),
 two('455 Nová Ves', 480, R(MO, NV, '12:27', 14), R(NV, MO, '14:11', 15)),
 two('455 EDU', 480, R(TA, EDU, '14:25', 13), R(EDU, TA, '15:18', 20)), count=[(TA, HK), (TA, MO)])
CUR = '456'; STR = 'Vladislav, Střížov'
line(CUR, [TA, 'Vladislav', STR],
 f"Třebíč – Vladislav – Číměř – Střížov, back by Smrk and Valdíkov ({rr(TA, STR)} {W}). Every 90 minutes: all five real trips are on their minute, and a few more run each way.",
 two('456', 90, R(TA, STR, '13:07', 5), R(STR, TA, '13:30', 8)), count=[(TA, STR)])
CUR = '457'; KU, LJ = 'Kuroslepy', 'Lesní Jakubov'
line(CUR, [NO, KU, MO, EDU],
 f"Náměšť nad Oslavou – Kralice – Březník – Kuroslepy – Mohelno – Dukovany ({real('Březník', KU)} to Kuroslepy and {real(KU, 'Kralice nad Oslavou, železniční stanice')} from it {W}). Simplified to every 90 minutes over the whole road; in reality only one round goes to the power plant (14:37 from the school in Náměšť, back 15:20), the others turn at Kuroslepy or Mohelno, and two start at the railway station of Kralice. "
 "The 13:30 from Kuroslepy by Rapotice, Lesní Jakubov (14:07) and Sudice has a line of its own, on its real minutes. The school trip Náměšť – Kralice (13:37, back 13:52) is left off; other buses of 457 run there within 40 minutes.",
 two('457', 90, R(NO, EDU, '14:30', 11), R(EDU, NO, '15:13', 16)),
 two('457 Rapotice', 480, R(KU, NO, '13:30', 12), R(NO, KU, '15:30', 15), tail='The 15:30 is the bus that starts at the railway station of Kralice at 15:40; on from Kuroslepy to Mohelno people take the main line half an hour later.'), count=[('Březník', KU), (KU, MO)])
# ================================================================================================ coaches
CUR = '790200'; PF, PRZ = 'Praha, ÚAN Florenc', 'Praha, Roztyly'; JH_ = 'Jihlava, autobusové nádraží'
line(CUR, [PF, JH_, OK_, TA, HA],
 "Coach of TRADO-BUS Praha – Humpolec – Jihlava – Okříšky – Třebíč, one trip each way every workday (from Praha 15:55, to Praha 5:28), and one between Jihlava and Praha (to Praha 5:25, back 14:45). On Fridays one more round runs between Jihlava and Praha, on Sundays one from Třebíč and one from Jihlava.",
 two('790200', 480, R(PF, HA, '15:55', 4), R(HA, PF, '5:28', 5), kind='coach', tail='The 13:28 from Třebíč is the 5:28 eight hours later.'),
 two('790200 Jihlava', 480, R(PF, JH_, '14:45', 8), R(JH_, PF, '5:25', 1), kind='coach', tail='The 13:25 from Jihlava is the 5:25 eight hours later.'), count=[(PF, HA)])
CUR = '172101'
line(CUR, [PRZ, JH_, TU, HA],
 "Coach of AUTO-BEY Praha – Jihlava – Okříšky – Třebíč, one trip each way every workday (from Praha 16:40, to Praha 7:00); more run on Fridays, Saturdays and Sundays. From July 2027 it goes on to Brno.",
 two('172101', 480, R(PRZ, HA, '16:40', 409), empty(HA, TU, 10), R(TU, PRZ, '7:00', 404), kind='coach', tail='Everyone gets off at Hotel Atom; the coach goes back to the bus station empty. The 15:00 from Třebíč is the 7:00 eight hours later.'), count=[(PRZ, HA)])
CUR = '790802'
line(CUR, [PF, JH_, TU],
 "Coach of H.F. TOUR Praha – Jihlava – Třebíč. It runs on Mondays, Thursdays and Fridays, and on Saturdays with the way back at 16:45; not on Tuesdays. The licence also has coaches Praha – Špindlerův Mlýn on Fridays, Saturdays and Sundays, which do not come to Třebíč and have no line here.",
 two('790802', 480, R(PF, TU, '11:45', 4), R(TU, PRZ, '15:30', 3), empty(PRZ, PF, 20), kind='coach', tail='The coach goes from Roztyly to Florenc empty.'), count=[(PF, TU)])
UNMODELLED = {
 '795021': "Six school trips in the morning (6:53 to 7:34) between Za Rybníkem and ZŠ Na Kopcích, nothing later. All its stops but ZŠ Bartuškova are on the other town lines.",
 '795031': "One round a day, 10:16 from Karlovo náměstí by Račerovice and Budíkovice. Račerovice has 471, Budíkovice 423.",
 '795091': "Two trips at night (0:04 from the railway station, 3:38 to it). All its stops are on the other town lines."}
COVERAGE = {
 'Velká Bíteš, Hybešova': "On one trip of 450 (from Velká Bíteš, náměstí at 13:22).",
 'Velká Bíteš, Košíkov, rozcestí': "On one trip of 450 (from Velká Bíteš, náměstí at 13:22); Košíkov also has 111, on the Velkomeziříčsko page.",
 'Náměšť nad Oslavou, sídliště': "On one trip of 452 (from Zahrádka at 14:21); the bus station and škola na sídlišti are on 452.",
 'Bačice, Udeřice, rozcestí 1.0': "On one trip of 482 in the afternoon (from Tavíkovice at 14:07); the stop in Udeřice is on 372 and 482."}
STATE = [['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable on 12 January 2027.'],
         ['out', 'Lines of other pages in these towns', '420, 350, 337, 400, 410, 932, 933, 470 + 471 and 472 + 471 on Jihlavsko; 460, 102 and 107 on Velkomeziříčsko · Bystřicko; 441, 442, 812, 813, 814, 815 and the coach 102 on Znojemsko; 401, 420, 423, 430 and the coach 330 on Brno-venkov; the coach 332001 on Olomoucko and the coach 000435 on Zlínsko.'],
         ['out', '340912, 340915 – 340919 and 346912, round Jemnice and Želetava', 'Lines of the Jihočeský kraj from Dačice and Slavonice, which has no page yet. Pálovice, Menhartice, Lovčovice, Bačkovice, Radotice and Panenská (part of Jemnice) have a bus only on them.'],
         ['out', 'Coaches České Budějovice – Brno through Třebíč (320920, 320926, 320928, 322006)', 'They belong to the Jihočeský kraj, which has no page yet.'],
         ['out', 'Coach Kaplice – České Budějovice – Telč – Třebíč – Brno (332004)', 'One trip each way every workday, from Třebíč at 9:35 to Brno and at 13:35 from Brno. It has no page yet either.'],
         ['out', 'Coaches that run only on Fridays and at weekends', '790902 Třebíč – Praha on Sundays, 840703 Velké Meziříčí – Třebíč – Praha on Fridays and Sundays, 830800 Znojmo – Moravské Budějovice – Praha on Fridays, Saturdays and Sundays, 760701 Telč – Jemnice – Moravské Budějovice – Brno on Fridays and Sundays.'],
         ['out', 'Znojmo – Třebíč – Velké Meziříčí – Praha – Most (721392)', 'A weekend coach with a timetable of May 2017; no coach is recorded on it.'],
         ['out', '790803 Praha – Pec pod Sněžkou – Malá Úpa', 'It starts at Třebíč only from 24 to 31 December 2027.']]

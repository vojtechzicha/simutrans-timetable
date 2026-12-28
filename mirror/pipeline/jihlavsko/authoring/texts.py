# Run by set_lines.py (LINES, T, S, R ... are in scope): the texts of the page. rr() and tt() count real trips and typed departures 12:00-20:00, so no count is written by hand.
sys.path.insert(0, os.path.join(ROOT, 'scripts')); import compare as CMP
CMP_L = {L: dict(x) for L, x in LINES.items()}
def rr(L, a, b):
    """'9 out and 6 back': the real trips of the public line between two stops"""
    a, b = S(a, L), S(b, L); return f'{len(CMP.stretch(LINES, T, L, a, b)[0])} out and {len(CMP.stretch(LINES, T, L, b, a)[0])} back'
def tt(L, a, b):
    a, b = S(a, L), S(b, L); return f'{len(CMP.stretch(LINES, T, L, a, b)[1])} out and {len(CMP.stretch(LINES, T, L, b, a)[1])} back'
DAY_ = 'between 12:00 and 20:00'
NOTE = {
 '260': f"Humpolec – Větrný Jeníkov – Jihlava every hour on the real minutes ({rr('260', HU, JA)} in reality {DAY_}). The bus that reaches Humpolec at 13:30 as 255 runs on at 13:35 as 260 to Jihlava in reality; here passengers change.",
 '263': "Větrný Jeníkov – Mysletín together with 259 to Humpolec, because the bus runs on: it comes from Humpolec as 259 and leaves Mysletín at 12:05 and 15:10 as 263, passengers stay on. The 11:32 from Humpolec, autobusové nádraží starts at Kuchařov here, three minutes earlier. "
        "The bus goes back to Humpolec as the 14:02 of 259; the 16:02 has no real bus. The other trips of 259 are on the Pelhřimovsko page.",
 '195': "Jihlava – Štoky – Štoky, Petrovice, one bus on the real minutes from Jihlava. The 15:34 from Jihlava and the 16:08 from Štoky back are on 193 + 195 (Havlíčkobrodsko page), because that bus runs on to Štoky, Smilov as 193. Simplified: every bus goes to Petrovice, while the 13:34 and the 18:34 turn at Štoky, náměstí in reality. "
        "The bus that leaves Petrovice at 17:37 stands at Štoky until 18:08 in reality; here it leaves Petrovice at 18:01.",
 '181': f"Jihlava – Polná – Přibyslav every hour on the real minutes; the 17:41 ends at Polná in reality. Between Jihlava and Polná more buses run out than back in the afternoon ({rr('181', JA, PO)} {DAY_}): the 14:11 and the 14:31 from Jihlava, by Filipovské Chaloupky, are left off as buses going home. 180 stops at Filipovské Chaloupky.",
 '182': "Two operators under one number: ZDAR from Žďár nad Sázavou through Nížkov, Polná and BOSCH Pávov to Jihlava, ČSAD between Polná and Jihlava. ZDAR's two rounds of the afternoon run every four hours here: the 16:32 from Žďár is at 16:27 and the 18:08 from Jihlava at 18:05. "
        "The 18:08 ends at Nížkov in reality; here it runs on to Žďár. 182 Polná is on the real minutes.",
 '183': "Rounds from Polná through Dobronín and Kamenná, by turns in both directions. The 12:16 and the 15:16 end at Dobronín, škola in reality; here they go on round to Polná. The 16:46 has no real bus.",
 '184': "Dobronín – Střítež – Měšín – Jihlava, three buses to Jihlava and three back. Simplified: the 13:02 from Dobronín turns at Heroltice in reality and leaves it again at 13:20; here it goes to Jihlava and comes back at 13:33. The village of Heroltice has line 4 of the Jihlava town network. "
        "The 14:35 and the 16:10 from Jihlava have no real bus.",
 '186': f"Polná – Rudolec – Bohdalov – Kyjov every two hours; the real trips to and from Kyjov are on the minute. The short trip to Janovice at 13:22 and back at 13:37 is left off: Janovice has {tt('186', PO, 'Polná, Janovice')} here, {rr('186', PO, 'Polná, Janovice')} in reality.",
 '201': "Měřín – Zhoř – Polná every two hours on the real minutes, but for the 16:58 from Měřín, which is at 16:53. The 16:58 from Měřín and the 17:49 from Polná end at Zhoř in reality; here every bus runs the whole road.",
 '202': f"Jihlava – Kozlov – Jamné – Nadějov – Arnolec every hour on the real minutes ({rr('202', JA, 'Nadějov')} in reality as far as Nadějov). The 13:40 turns at Nadějov and comes back at 14:20 by a shorter road in reality; here the next bus back passes Nadějov at 14:42. "
        "The 13:32 from Arnolec goes round by Stáj and Zhoř, which have 201. In Velký Beranov every bus out stops at the school; the real 15:40, 16:40 and 18:40 stop in the village instead.",
 '261': f"Jihlava – Rantířov – Vyskytná nad Jihlavou – Dudín every 80 minutes ({rr('261', JA, VS)} in reality {DAY_} as far as Vyskytná). The card has the timetable of the bridge closure at Hlávkov, valid until 30 April 2027: Šimanov, rozcestí Trojan has no bus. "
        "The 13:10 from both ends and the 17:10 from Dudín are on the minute, the other buses up to 40 minutes from the real ones. The 19:40 from Jihlava ends at Vyskytná in reality.",
 '262': f"Jihlava – Plandry – Vyskytná nad Jihlavou – Dušejov – Nový Rychnov every hour ({rr('262', JA, NR)} in reality {DAY_}). Simplified: every bus goes through Jiřín; in reality the 12:40 from Jihlava and the 13:40 and 15:40 from Nový Rychnov pass it by.",
 '330': "Jihlava – Třešť – Telč every hour on the real minutes, and two lines for what has no place in the hour. 330 BOSCH is the shift bus from Telč to BOSCH Pávov and back. 330 Volevčice is the only bus to the village of Volevčice, from the school in Telč at 14:03; "
        "until it is back in Telč it runs the short trips between Jihlava and Třešť, all on the real minutes. The 18:32 from Jihlava ends at Třešť in reality; here it goes on to Telč. The 19:32 is at 19:02 here. The 13:47 from Jihlava and the 14:00 from Třešť are left off, 15 and 30 minutes from another bus of this card. "
        f"Between Jihlava and Třešť there are {rr('330', JA, TR)} in reality and {tt('330', JA, TR)} here. At Třešť the 14:30 to Jihlava leaves twice, as 330 and as 330 Volevčice; the real one is 330 Volevčice. "
        "The bus that reaches Telč at 16:50 as 330 runs on at 16:55 as 933 to Jemnice in reality; here passengers change.",
 '311': "Počátky – Batelov – Třešť by two roads: through Jihlávka, and through Horní Vilímeč and Panské Dubenky. The buses change to the other road at each end, so both roads are one line with four rows, each every two hours on the real minutes. By Horní Vilímeč the bus stands about a quarter of an hour at Batelov, železniční stanice.",
 '331': f"Jihlava – Cejle – Kostelec – Rohozná – Batelov every hour. By turns the bus goes through Dolní Cerekev and on to Lovětín, or through Spělov and only to Batelov. Simplified: Lovětín has {rr('331', BA, LO)} in reality (13:05, 14:40 and 16:05 from Jihlava, 14:05 and 15:55 back), here one every two hours. "
        "The 16:05 ends at Batelov here, and the straight 14:40 to Lovětín is left off, 25 minutes before the 15:05. From Spělov to Lovětín passengers change at Batelov. The bus that reaches Batelov at 13:16 as 331 runs on at 13:17 as 332 to Třešť in reality; here passengers change.",
 '332': "Batelov – Švábov and back once in the afternoon; Švábov has no other line. The 13:17 from Batelov to Třešť is left off: 311 runs there at 12:57 and 13:57. The bus that reaches Batelov at 13:16 as 331 runs on at 13:17 as 332 to Třešť in reality; here passengers change.",
 '333': f"Třešť – Řásná – Telč every 90 minutes with one bus, by turns past Vanov and through Lhotka and Mrákotín ({rr('333', TR, 'Řásná')} in reality {DAY_}). The way back is always past Vanov, every second bus by the school in Telč. "
        "Through Mrákotín the 15:35 and the 18:35 are on the minute, the 13:35 is an hour earlier; past Vanov the 14:35 and the 16:35 are half an hour from a bus here.",
 '336': "Třešť – Pavlov – Dlouhá Brtnice every 90 minutes, one bus. The 17:00 from Dlouhá Brtnice is at 16:32 and 18:02 here; the other trips are within five minutes. The 13:00 from Třešť also stops at Třešť, učiliště in reality.",
 '337': "Třešť – Stonařov – Brtnice – Okříšky every two hours on the real minutes. Simplified: every bus runs on to Radonín, in reality only the 15:05 from Třešť does. The 15:05 itself has no departure: it is the fourth bus out against three back and ends its day at Radonín. "
        "The shift bus of 410 also runs between Nová Ves and Radonín as 337 (13:40, back 13:58); it is on the card of 410.",
 '338': f"Třešť – Růžená every 90 minutes, one bus ({rr('338', TR, RU)} in reality {DAY_}). The 13:35 and the 16:35 from Třešť with their way back are on the minute; the 14:35, the 15:35 and the 18:35 are half an hour from a bus here.",
 '342': "Two rounds from Telč run by one bus in turn, two of each on the real minutes: 342 through Borovná and Zadní Vydří, 343 through Radkov and Černíč. At Telč everyone gets off and the bus changes its number.",
 '343': "On the card of 342: one bus runs both rounds in turn.",
 '350': "Telč – Stará Říše – Předín – Třebíč every two hours on the real minutes. 350 Ořechov adds the fifth bus each way: Třebíč 14:00, and Telč 15:05 through the village of Ořechov. The 15:05 ends at Předín in reality; here it runs on to Třebíč. "
        "The 14:05 starts at the school in Telč (Hradecká škola 13:58) in reality; here every bus turns at the bus station.",
 '402': f"Jihlava – Suchá – Stonařov – Pavlov – Telč every 80 minutes with two buses. Between Telč and Stonařov there are {rr('402', TE, 'Stonařov')} in reality, between Jihlava and Stonařov {rr('402', JA, 'Stonařov')}; here every bus runs the whole road, up to 40 minutes from the real ones. The 13:30 from Jihlava and the 13:40 from Telč are on the minute. "
        "The school trips start at Hradecká škola in Telč at 13:33 and 14:33 and end there at 14:26 in reality; here every bus turns at the bus station.",
 '403': "Jihlava – Stonařov – Stará Říše – Nová Říše, four departures each way with two buses, on or close to the real minutes. Simplified: every bus out goes through Sedlatice, in reality only the 14:50; the village has no other bus. The 18:22 from Nová Říše ends at Dlouhá Brtnice in reality and comes back from there at 19:06; here it runs to Jihlava, "
        "and the way back is the 18:50 from Jihlava, at Dlouhá Brtnice at 19:21. The 16:52 from Nová Říše has no real bus.",
 '409': "Jihlava – Cerekvička – Rosice – Vílanec, Loučky, three buses each way. Simplified: every bus runs through Rosice to Loučky. In reality the 16:00 and the 18:00 from Jihlava end at Rosice, the 12:11 and the 14:56 from Loučky go straight to Jihlava, and the 16:22 from Rosice is at 16:42 here. The 11:40 from Jihlava to Loučky is left off.",
 '410': f"Jihlava – Brtnice – Předín – Želetava every 80 minutes with two buses ({rr('410', JA, PR)} in reality between Jihlava and Předín, {rr('410', JA, ZE)} as far as Želetava). The 15:55 from Jihlava and the 16:05 from Želetava are on the minute, the others up to 40 minutes from the real ones. "
        "410 + 337 is the shift bus to MANN+HUMMEL at Nová Ves: between the shifts it runs to Radonín and back as 337.",
 '412': f"Jihlava – Puklice – Střížov – Přímělkov every 90 minutes with one bus ({rr('412', JA, SZ)} in reality {DAY_}). It comes back by turns through Luka nad Jihlavou and Svatoslav and through Komárovice and Příseka, as in reality. The 13:25, the 16:25 and the 17:55 from Jihlava and the 14:04 back are on the minute. "
        "Simplified: every bus goes to Přímělkov; the later real buses turn at Střížov, four minutes before it, and the 11:55 ends at Komárovice. The 16:08 from Střížov through Luka is at 17:08 here.",
 '413': f"The local bus of Brtnice, Uhřínovice – náměstí – Panská Lhota – Dolní Smrčné, every 90 minutes with one bus ({rr('413', UO, 'Brtnice, náměstí')} at Uhřínovice in reality {DAY_}). At Brtnice, náměstí it stands about a quarter of an hour on the way out. The trip that starts at Komárovice at 12:24 starts at Uhřínovice here; Komárovice has 412.",
 '420': f"Třebíč – Okříšky – Brtnice – Jihlava every hour. Simplified: every bus runs on to BOSCH Pávov; in reality the shift buses do (there at 13:30 and 17:35, back at 14:17 and 18:13). Between Jihlava and Třebíč more buses run out than back ({rr('420', JA, TB)} {DAY_}): the 14:08 from Jihlava, which runs without a stop between the two towns, and the 14:38 are left off. "
        "Both run on to Znojemská in Třebíč, and the 12:05 starts there; here every bus turns at the bus station, and the town lines run to Znojemská. The 12:05 and the 14:38 go by Nová Brtnice, which has 337; here every bus goes by Kněžice. The 18:35 from Třebíč and the 19:40 from Jihlava go through Puklice in reality, here on the straight road, "
        "the 19:40 at 19:28. The 13:25 from Jihlava to Motorpal is left off; trolleybuses stop there.",
 '400': f"Jihlava – Stonařov – Želetava – Moravské Budějovice every hour, by turns straight to Stonařov and through Rančířov, Vílanec and Suchá. The buses through Suchá run on to BOSCH Pávov, as the shift buses do in reality (there at 13:37 and 17:44, back at 14:15 and 18:15). The 12:12 from Moravské Budějovice is at 12:25 here.",
 '931': "Telč – Mrákotín – Studená on the real minutes. 931 runs through Krahulčí, 931 Hostětice goes out through Hostětice and Lhotka once in the afternoon. The 19:07 from Studená has no real bus. TRADO-BUS also runs on this number, only between 7:24 and 9:04: Telč – Studená and a school trip in Studená.",
 '932': "One bus from Telč through Nová Říše, by turns to Želetava and only to Krasonice, on the real minutes. The way back from Želetava goes through Šašovice and Meziříčko as the 15:50; the 12:40 goes through Jindřichovice and Zdeňkov in reality, which have 935 (Třebíčsko page). The 17:25 from Krasonice has no real bus. "
        "The 14:05 starts at the school in Telč (Hradecká škola 13:58) in reality; here every bus turns at the bus station.",
 '933': "One bus from Telč: the shift trip to Dačice, Strojírenská at 13:20 and back at 14:12, then the 16:55 through Ostojkovice to Jemnice. The way back from Jemnice is the real 5:11, here at 4:28, 12:28 and 20:28. The bus that reaches Telč at 16:50 as 330 runs on at 16:55 as 933 to Jemnice in reality; here passengers change.",
 '934': "Stará Říše – Nová Říše – Hříšice – Dačice, two buses each way on the real minutes, all through Jersice; in reality the 12:17 from Dačice passes Jersice by.",
 '911': "Dačice – Mrákotín – Telč every two hours, one bus; the three real buses each way are on the minute. Every bus from Telč goes through Lhotka; in reality the 13:00 does not.",
 '470': f"Jihlava – Luka nad Jihlavou – Kamenice – Měřín every hour. From Jihlava every bus goes through Otín, as the real 13:13, 14:13, 15:13, 16:13 and 17:43; the 12:13 and the 16:43 go through Jeclov in reality, where 470 + 471 and 470 JIPOCAR stop here; from there to Měřín passengers change at Kamenice. The way back is by turns through Jeclov and through Otín; the 13:54 from Měřín goes through Jeclov in reality, here through Otín. "
        "The 16:43 and the 17:43 from Jihlava to Měřín are half an hour from a bus here, and the 16:13 ends at Kamenička in reality. The 12:20 from Kamenice, škola to Kamenička is left off. 470 JIPOCAR is the shift bus between Kamenička and JIPOCAR at Střítež; the 16:36 from Kamenička is at 16:28. "
        "470 + 471 runs on at Kamenice as 471 to Třebíč, passengers stay on; back from Třebíč it waits twelve minutes at Kamenice and goes on to Jihlava. In reality it does so from Jihlava at 13:43 and 15:43 (the second only to Chlum) and from Třebíč at 13:50; here every two hours, "
        f"so the departures of 470 + 471 at Kamenice, náměstí to Jihlava other than the 14:40 have no real bus. Between Jihlava and Kamenice, náměstí there are {rr('470', JA, KN)} in reality and {tt('470', JA, KN)} here.",
 '472': "Jihlava – Vysoké Studnice – Kamenice, škola and on as 471 through Horní Smrčné to Třebíč, passengers stay on. In reality this bus runs from Jihlava at 12:55 and 14:55; here it runs every two hours, and with 470 + 471 it carries all of 471. Back from Třebíč it goes on from Kamenice, škola as 472 through Řehořov, as the real 15:30. "
        f"Between Kamenice, škola and Třebíč there are {rr('471', KS, TB)} in reality and {tt('471', KS, TB)} here; Kamenice, náměstí has the buses of 470 + 471 too. The 19:30 from Kamenice, škola ends at Chlum in reality, and the 11:40 from Třebíč, which passes Chlum at 12:07, passes it at 13:07 here. "
        "Left off: the 13:35 from Jihlava to Měřín, five minutes before 100 on the same road, the 14:10 back, 23 minutes after 100, and the school trips between Řehořov and Kamenice (13:15, back 13:25).",
 '100': f"Jihlava – Měřín – Velké Meziříčí – Velká Bíteš – Brno every hour on the real minutes. 100 rychlík is the fast bus by the motorway: from Jihlava 13:30 to 16:30, from Brno 13:05 to 18:05 in reality, here every hour. 100 Měřín stands for the extra buses of the afternoon between Měřín, Velké Meziříčí and Brno. "
        f"Between Brno and Velká Bíteš there are {rr('100', BRN, VB)} in reality and {tt('100', BRN, VB)} here: the 15:55 and the 17:55 from Brno to Velká Bíteš are left off as buses going home. "
        "The 13:55 from Brno, the 14:00 from Velké Meziříčí and the 15:43 from Měřín to Brno and the 12:57 from Velké Meziříčí to Měřín are left off too, each half an hour from another bus of this card. The 17:25 from Brno ends at Měřín and the 18:40 from Jihlava at Velké Meziříčí in reality."}
WHY = {
 '330 BOSCH': 'For the shift change at 14:00; the timetable has the same pair for the change at 6:00 (Telč 4:37, BOSCH Pávov 6:13).',
 '420': 'BOSCH Pávov is the turning point; the bus passes Jihlava, autobusové nádraží at :28 towards Třebíč.',
 '400 Suchá': 'It passes Jihlava, autobusové nádraží at 14:32, 16:32, 18:32 … towards Moravské Budějovice.',
 '470 JIPOCAR': 'For the shift changes at 14:00 and 18:00.',
 '410 + 337': 'For the shift change at 14:00; the timetable has the same trips for the changes at 6:00 and 22:00.',
}
EXC = {
 'Polná, rozcestí Filipovské Chaloupky': "Only the 14:11 and the 14:31 of 181 stop there; 180 (Žďársko page) does all day.",
 'Jihlava, Heroltice': "On 184's trips at 13:02 and 13:20; line 4 of the Jihlava town network ends there.",
 'Jihlava, Heroltice, Švábka': "On 184's trips at 13:02 and 13:20; line 4 of the Jihlava town network stops there.",
 'Jihlava, Motorpal hala': "A factory stop where single trips of 331 and 420 start or end; trolleybuses and line 8 of the Jihlava town network stop there.",
 'Studená, Horní Bolíkov': "One school trip of 931 at 7:43. 909 of the Jihočeský kraj stops at its turn-off and has no page yet.",
 'Nadějov, u křížku': "On the 13:32 of 202 from Arnolec, which goes round by Zhoř; Nadějov has its other stop on every bus.",
 'Třešť, učiliště': "On the 13:00 of 336 and in the morning on 330; the other stops of Třešť have a bus all day.",
 **{f'Třebíč, {z}': "On 420's trips to and from Třebíč, Znojemská (12:05, 14:08 and 14:38); Třebíč town lines stop there." for z in ('Sýpky', 'Na Holečku', 'Marie Majerové', 'Hotel Atom', 'Znojemská')},
}
UNMOD = {}
STATE = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable on 12 January 2027, except 261.'],
 ['in', '261 Jihlava – Dudín, bridge closure at Hlávkov until 30 April 2027', 'The timetable of the closure is typed; Šimanov, rozcestí Trojan has no bus.'],
 ['out', '259 Humpolec – Pelhřimov', 'On the Pelhřimovsko page. Only its trips that run on as 263 at Mysletín are here, as 259 + 263.'],
 ['out', '908 Jindřichův Hradec – Panské Dubenky – Studená (340908) and 909 Jindřichův Hradec – Studená – Telč (340909, 344909)', 'Lines of the Jihočeský kraj, which has no page yet. Most buses from Telč to Krahulčí and Studená are 909.'],
 ['out', 'Coaches through Telč to České Budějovice and Brno (320920, 320926, 320928, 322006, 332004)', 'They belong to the Jihočeský kraj, which has no page yet.'],
 ['out', 'Coaches on other pages', '172100 and 721309 Brno – Jihlava – Praha on Brno: buses, 102 Znojmo – Praha on Znojemsko, 330 Třebíč – Praha on Brno-venkov, 790200, 790802 and 172101 on Třebíčsko, 332001 Olomouc – České Budějovice on Olomoucko, 000435 Zlín – Český Krumlov on Zlínsko, 000414 Praha – Kyjev on Karvinsko · Orlovsko · Havířovsko.'],
 ['out', 'Coaches that run only on Fridays and at weekends', '760701 Telč – Brno and 380900 Strakonice – Jihlava – Brno on Fridays and Sundays, 840703 Velké Meziříčí – Jihlava – Praha on Fridays and Sundays, 830800 Znojmo – Jihlava – Praha from Friday to Sunday, 790801 Jemnice – Telč – Praha on Saturdays and Sundays, 790902 Třebíč – Jihlava – Praha on Sundays.']]
exec(open(os.path.join(ROOT, 'authoring', 'checks.py'), encoding='utf-8').read()); CHECKS = checks()

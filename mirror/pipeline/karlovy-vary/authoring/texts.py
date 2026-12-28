"""The texts of the page, read by set_lines.py: TEXT {line: (note, [why of each Simutrans line])}, CHECKS, EXC, UNMOD, STATE.
Short, plain English; the numbers were checked against data/derived/schedule.json and the trips of Tue 12 Jan 2027."""
TEXT = {
'1': ('Line 1 Lázně III – Tržnice – Horní nádraží – Dvory – Krajský úřad – Jenišov every 24 minutes in the afternoon, to three ends in turn: Globus, Globus by Tašovice, and Jenišov. Each has a line of its own here with one bus every 72 minutes. '
  'On school days the 14:01 goes on from Globus as 16 to Jenišov, Pod Vrchem, and that bus comes back at 15:01; here every bus of the first line does. The 16:49, the 18:18 and the 19:18 really end at Tašovice, and the 17:28 and the 19:10 start there. '
  'From 18:48 on the buses from Lázně III stop at Krajský úřad rozcestí and not at Krajský úřad. Not here: the 14:09 from Dvory to Tržnice and the early and late buses to and from Hory.',
  ['Every 72, 1 bus: Lázně III 14:01, 15:13 and 16:25 – Globus – on as 16 to Pod Vrchem, 32 minutes; Pod Vrchem 14:37, 15:49 and 17:01 – Globus – on as 1 to Lázně III, 32 minutes.',
   'Every 72, 1 bus: Lázně III 14:25, 15:37 and 16:49 – Tašovice – Globus, 31 minutes; Globus 15:04, 16:16 and 17:28 back by Tašovice, 29 minutes.',
   'Every 72, 1 bus: Lázně III 14:49, 16:01 and 17:13 – Globus – Jenišov, 33 minutes; Jenišov 14:12, 15:24 and 16:36 back, 34 minutes.']),
'2': ('Line 2 Divadelní náměstí – Nemocnice – Tržnice – Šumavská – OC Varyáda every 24 minutes until 16:38, later every 30. With 13 and 11 a bus runs every 12 minutes between Libušina and Tržnice, as really. '
  'From OC Varyáda about half of the buses go by MATTONI Arena - parkoviště, here all do; from Divadelní náměstí the 12:05, the 13:02, the 14:14 and all from 18:07 on go by MATTONI Arena and not by the car park. The 13:59, the 14:47 and the 15:11 back start at Krajský úřad; to Krajský úřad line 2 runs only in the early morning.',
  ['Every 24, 3 buses: Divadelní náměstí 15:01, 15:25, 15:49 and so on – OC Varyáda, 29 minutes; OC Varyáda 15:17, 15:41, 16:05 and so on back, 27 minutes.']),
'3': ('Line 3 Stará Kysibelská – Nemocnice – Tržnice – Dolní nádraží – Borová – Stará Role every 24 minutes from 14:06 to 16:55. With 15 a bus runs every 12 minutes from Lidická by Tržnice to Stará Role and back, as really. '
  'Not here: four short trips before 14:00 (from Lidická 13:39, from Stará Kysibelská 13:43 and 13:50, from Tržnice 13:54).',
  ['Every 24, 3 buses: Stará Kysibelská 14:06, 14:30, 14:54 and so on – Stará Role, 27 minutes; Stará Role 14:14, 14:38, 15:02 and so on back, 26 minutes.']),
'4': ('Line 4 Lázně III – Tržnice – Křižíkova about once an hour with one bus. From Tržnice it leaves at 14:10, 14:45, 15:35, 16:35, 17:35 and 18:35. Some of the buses run only from and to Tržnice; here all run from and to Lázně III. Until 13:11 some also run from and to Horní nádraží.',
  ['Every 60, 1 bus: Lázně III :30 – Tržnice :35 – Křižíkova, 13 minutes; Křižíkova :07 – Tržnice :15 – Lázně III, 11 minutes.']),
'5': ('Line 5 Bohatice – Tržnice – Sedlec every 24 minutes from 14:13 to 16:37. The 15:25 goes on to Otovice, SÚS and comes back from there at 15:47; here all end at Sedlec, and SÚS has 19 Sedlec (card 19). The 12:45, the 13:15 and the 13:45 from Sedlec go round by Garáže MHD.',
  ['Every 24, 2 buses: Bohatice 14:13, 14:37, 15:01 and so on – Sedlec, 19 minutes; Sedlec 14:13, 14:37, 15:01 and so on back, 22 minutes.']),
'6': ('Lines 6 and 10 together run every 24 minutes from Stará Kysibelská by Tržnice to Doubí: 6 by Plzeňská and U Zámečku, 10 by Dvory and Krajský úřad. Here two of three buses are 6, and the third is on card 10. '
  'The 15:21, the 16:09 and the 16:57 from Stará Kysibelská go by MATTONI Arena - parkoviště, where 2 stops; here all go by MATTONI Arena. From 17:41 on some buses go by Dolní nádraží and not by Šumavská.',
  ['Every 72, 2 buses: Stará Kysibelská 14:57, 15:21, 16:09 and 16:33 – Doubí, 25 minutes; Doubí 14:38, 15:26, 15:50 and 16:38 back, 24 minutes.']),
'7': ('Line 7 Tržnice – Richmond – Březová, restaurace Slunce, five buses a day each way. The two between 12:00 and 20:00 are here at their real minutes. One more in the morning (6:48) goes on to Staromlýnská. The regional 410 and 411 stop at Březová too.',
  ['Every 480, 1 bus: Tržnice 12:25 and 15:00 – Březová, restaurace Slunce, 16 minutes; Březová 13:05 and 15:18 back, 18 minutes.']),
'8': ('Line 8 Tržnice – Hůrky – Olšová Vrata with one bus, in turn to Letiště and to Motýlek. To Letiště it leaves at 13:43, 15:38 and 17:38, to Motýlek at 12:55, 14:50 and 16:50; the 18:50 ends at Olšová Vrata. '
  'At Motýlek the bus goes straight on, back by Olšová Vrata; here it leaves 2 minutes later. Not here: the evening buses to Kolová, where the regional 412 stops.',
  ['Every 120, 1 bus on four rows: Tržnice 15:38 – Olšová Vrata – Letiště, 24 minutes; Letiště 16:04 back, 26 minutes; Tržnice 16:50 – Motýlek, 16 minutes; Motýlek 17:08 – Olšová Vrata – Tržnice, 23 minutes.']),
'9': ('Line 9 Tržnice – Pivovar – Stará Role – Čankov once an hour from 15:00 to 19:00, on the real minutes; only the 18:32 from Tržnice leaves here at 18:37. Before that it leaves Tržnice at 13:00 and 14:20 and Čankov at 13:38.',
  ['Every 60, 1 bus: Tržnice :37 – Čankov, 21 minutes; Čankov :00 back, 21 minutes.']),
'10': ('Line 10 Stará Kysibelská – Tržnice – Krajský úřad – Doubí runs between the buses of 6 (card 6). In the afternoon it leaves Doubí at 13:00, 14:12, 15:01, 16:10 and 17:05 and Stará Kysibelská at 12:55, 14:09 and 14:57; by the timetable its buses go out as 6 and come back as 10, or the other way round. '
  'Here it runs every 72 minutes both ways. The 13:00 from Doubí goes round by Sklářská and Chebská, the 14:12 by Dolní nádraží.',
  ['Every 72, 1 bus: Stará Kysibelská 14:33, 15:45 and 16:57 – Krajský úřad – Doubí, 28 minutes; Doubí 15:03, 16:15 and 17:27 back, 28 minutes.']),
'12': ('Line 12 terminál – Tržnice – Horní nádraží – Čankovská every 24 minutes, and back round by Rolava, Mlýnská and Konečná. At Čankovská the bus goes straight on; here it leaves 2 minutes later. '
  'Some buses run from Garáže MHD (13:41 and 15:17) or go there (from Čankovská 14:47 and 15:59); the 16:49 starts at Tržnice and the 17:27 from Čankovská ends there. Here all run from and to terminál.',
  ['Every 24, 2 buses: terminál 14:09, 14:33, 14:57 and so on – Čankovská, 13 minutes; Čankovská 14:24, 14:48, 15:12 and so on – Rolava – terminál, 15 minutes.']),
'13': ('Line 13 Lanovka Imperial – Tržnice – Horní nádraží – Stará Role, sídliště every 24 minutes from 13:20 to 16:56. Some of the buses go on to Letná (from Lanovka Imperial 14:32, 16:32 and 18:26, back 15:03 and 17:06). '
  'Others run on at Horní nádraží as 11 by Richmond to Divadelní náměstí (14:02, 14:50, 16:50, 18:51 and 19:51) and come back as 11 to Lanovka Imperial, where they turn into 13; the passengers stay on. '
  'Here each of the three ways has one bus every 72 minutes. In the evening 11 also runs from Divadelní náměstí to Tržnice (19:20 and 20:22).',
  ['Every 72, 1 bus: Lanovka Imperial 14:56 and 16:08 – Stará Role, sídliště, 24 minutes; Stará Role, sídliště 14:16, 15:28 and 16:40 back, 23 minutes.',
   'Every 72, 1 bus: Lanovka Imperial 14:32, 15:44 and 16:56 – Stará Role – Letná, 28 minutes; Letná 15:03, 16:15 and 17:27 back, 28 minutes.',
   'Every 72, 1 bus: Stará Role, sídliště 14:40, 15:52 and 17:04 – Horní nádraží – on as 11 to Divadelní náměstí, 28 minutes; Divadelní náměstí 15:13, 16:25 and 17:37 – Lanovka Imperial – on as 13 to Stará Role, sídliště, 31 minutes.']),
'15': ('Line 15 Lidická – Nemocnice – Tržnice – Pivovar – Stará Role every 24 minutes from 14:20 to 16:45, in the gaps of 3. The 13:55 and the 18:40 to Stará Role start at Stará Kysibelská, and the 13:10, the 14:22 and the 18:53 from Stará Role go on there; 3 runs there every 24 minutes. '
  'Not here: three more buses on school days, from Tržnice 13:35, from Lidická 13:49 and from Stará Role 14:22.',
  ['Every 24, 3 buses: Lidická 14:20, 14:44, 15:08 and so on – Stará Role, 25 minutes; Stará Role 14:03, 14:27, 14:51 and so on back, 24 minutes.']),
'16': ('Line 16 Tržnice – MATTONI Arena – Doubí – Tašovice – Jenišov – Hory runs to Hory only on school days, from Tržnice at 13:00 and 14:00. Here are the 14:00 and the morning bus back, 7:16 from Hory, the only one that goes all the way to Tržnice and the only bus that stops at Škola Dvory; every eight hours it comes round, so at 15:16 too. '
  'Not here: the 13:00 from Tržnice, the 13:48 and the 15:00 from Hory to Krajský úřad, and the 13:53 and the 14:40 from OC Varyáda to Dvory and Krajský úřad; all their stops are on other lines. The short run from Globus to Jenišov, Pod Vrchem is on card 1.',
  ['Every 480, 1 bus: Tržnice 14:00 – Doubí – Jenišov – Hory, 32 minutes; Hory 15:16 (the real 7:16) – Jenišov – Doubí – Škola Dvory – Tržnice, 34 minutes.']),
'17': ('Line 17 terminál – Tržnice – Dalovice about every 40 minutes: from Tržnice at 14:33, 15:09, 15:48, 16:33 and 17:18. Really every second bus turns at Tržnice; here all run from and to terminál. The 13:05 and the 13:46 go round by Garáže MHD and, on school days, the 13:45 from Dalovice by Bohatice.',
  ['Every 40, 1 bus: terminál 15:04, 15:44, 16:24 and so on – Tržnice – Dalovice, 17 minutes; Dalovice 15:26, 16:06, 16:46 and so on back, 15 minutes.']),
'19': ('Line 19 Garáže MHD – Tržnice – Růžový Vrch – Otovice about every 24 minutes in the afternoon, and back by the railway station Dalovice, nádraží. The 13:34, the 14:02 and the 18:07 stop at u Kovárny at the end of Otovice, the others go back one stop earlier, at pošta; here every bus of the 24-minute line stops there. '
  'In Otovice the bus goes straight on; here it leaves u Kovárny a minute later. Nine real buses from 13:00 to 19:00 start at pošta towards the town; here the passengers from pošta ride round by u Kovárny. The 14:43 and the 15:56 from Otovice and the 16:25 from Garáže MHD end at Tržnice, the 15:19 and the 16:36 to Otovice start there. '
  'From 8:06 to 11:06 and at 18:07, 21:17 and 22:10 the buses go out by Sedlec and Otovice, SÚS. 19 Sedlec is the 18:07; the real one leaves u Kovárny at 18:26 and goes on to Garáže MHD, here it leaves at 18:30 and ends at Tržnice. '
  'There the bus waits for the 6:42 from Tržnice, the only bus that stops at Dubová; every eight hours it comes round, so at 14:42 and 22:42 too.',
  ['Every 24, 2 buses: Garáže MHD 14:24, 14:48, 15:12 and so on – Otovice, u Kovárny, 21 minutes; u Kovárny 14:22, 14:46, 15:10 and so on back, 24 minutes.',
   'Every 480, 1 bus on four rows: Garáže MHD 18:07 – Sedlec – Otovice, SÚS – u Kovárny, 21 minutes; u Kovárny 18:30 – Tržnice, 16 minutes; Tržnice 14:42 (the real 6:42) – Dubová – Otovice, pošta, 12 minutes; pošta 14:56 – Tržnice – Garáže MHD, 24 minutes.']),
'21': ('The cemetery bus Tržnice – Hřbitov Drahovice runs on Tuesdays and Thursdays, 10:37 and 13:38 from Tržnice, and on Sunday afternoon. It is here because no other line stops at the cemetery.',
  ['Every 480, 1 bus: Tržnice 13:38 – Hřbitov Drahovice, 6 minutes; Hřbitov Drahovice 14:03 – Nemocnice – Tržnice, 7 minutes.']),
'22': ('Line 22 Tržnice – Pivovar – Shopland – Dvory II – Hory once an hour in the afternoon: from Tržnice at 13:37, 14:42, 15:47 and 16:47, from Hory at 14:00, 15:15, 16:15 and 17:15. The 15:47 goes by the village of Jenišov, where 1 stops. The 12:40, the 17:47 and every second bus before noon end at Shopland.',
  ['Every 60, 1 bus: Tržnice :47 – Shopland – Hory, 21 minutes; Hory :15 back, 22 minutes.']),
}
CHECKS = [
 ['425001', 'The buses from Jenišov leave at 15:24 and 16:36 for the real 15:47 and 16:59, so that one bus can do the round. At Jenišov, Pod Vrchem a bus to the town leaves every 72 minutes; really there is one in the afternoon, at 15:01.',
  'the real minutes from Jenišov, 4 buses on line 1 instead of 3.'],
 ['425006', 'The real buses change between 6 and 10 at Doubí. Here every bus keeps its number, so the 14:09 and the 14:57 from Stará Kysibelská are 6, really 10, and the 14:33, the 15:45 and the 16:57 are 10, really 6; from Doubí the 14:12 and the 17:05 are 6, really 10. From 14:00 to 17:10 all leave within 5 minutes of the real ones.',
  'a bus that goes out as 6 and comes back as 10, one the other way round and one that is always 6: three lines instead of two, the same 3 buses.'],
 ['425013', 'Letná and line 11 have a bus every 72 minutes, more often than really: from 13:00 to 19:00 five each way, really three to Letná and two back, four with 11 to Divadelní náměstí and three back to Lanovka Imperial. Of the buses from Stará Role, sídliště two of three run straight to Lanovka Imperial, really 10 of 14 from 13:00 to 19:00.',
  '13 every 24 minutes with 3 buses, and Letná and 11 every 120 with one bus each: 5 buses instead of 3.'],
 ['425016', 'One round for really two buses out and two back from 13:00 to 15:11, all on school days.',
  'a second line for the 13:00 from Tržnice and the 13:48 from Hory, 1 bus more; or no line 16, 1 bus fewer and no bus at Škola Dvory.'],
 ['425019', '19 Sedlec has a bus of its own for the stops Otovice, SÚS and Dubová. SÚS has one departure between 12:00 and 20:00, the 18:07 from Garáže MHD; the 15:25 of line 5 from Bohatice, back from SÚS at 15:47, has none.', 'without it 1 bus fewer and no town bus at SÚS and Dubová.'],
]
EXC = {'Karlovy Vary, Krajský úřad rozcestí': 'The stop on the main road: 1 stops here in the evening, from the 18:48 from Lázně III on, and 10 on a few trips, in the afternoon only the 12:55 from Stará Kysibelská. All other buses go in to Krajský úřad.',
       'Kolová, obecní úřad': 'Of the town lines only 8 in the evening (from Tržnice 19:55 and 22:25, back 20:23). The regional 412 stops here.',
       'Březová [KV], Staromlýnská': 'Of the town lines only the first round of 7 in the morning (6:48 from Tržnice). The regional 410 stops here.',
       'Karlovy Vary, Stará Role, Letná': 'Of the town lines only the night bus 51. The regional 300 and 306 stop here in the day.',
       'Nová Role, Mezirolí': 'Of the town lines only the night bus 51. The regional 300 and 306 stop here in the day.',
       'Nová Role, Mezirolí, rozcestí': 'Of the town lines only the night bus 51. The regional 300, 306 and 307 stop here in the day.'}
UNMOD = {'425051': 'Night bus Garáže MHD – Stará Kysibelská – Tržnice – Stará Role, with one round to Nová Role, Mezirolí. All its stops in the town but Stará Role, Letná are on day lines.',
         '425052': 'Night bus Divadelní náměstí – Tržnice – Doubí. All its stops but Krajský úřad rozcestí are on day lines.'}
STATE = [['in', 'The network of 1 January 2027', 'Every line has a new timetable. The day is Tuesday 12 January 2027, a school day; in the school holidays many buses before 14:00 and after 17:00 run at other minutes.'],
         ['out', '20, 23 and 44', 'They ended on 31 December 2026: 20 Parkoviště KOME – Divadelní náměstí, 23 Tržnice – Loket, 44 U Zámečku – Tržnice – Letiště.']]

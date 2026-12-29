"""The texts of the page, read by set_lines.py: TEXT {line: (note, [why of each Simutrans line])}, CHECKS, EXC, UNMOD, STATE.
Short, plain English; every number is checked against data/derived/schedule.json and the trips of Tue 12 Jan 2027."""
TEXT = {
'205': ('Tábor – Planá nad Lužnicí – Soběslav – Veselí nad Lužnicí once an hour, on the real minutes from Tábor; from Veselí the real buses leave at 12:35, 13:35 and 14:35, from 15:40 at :40. The 19:30 from Tábor and the 19:40 from Veselí have no real bus. '
  'Simplified: the 14:30 from Tábor and the 12:35 from Veselí really also call at Masokombinát točna in Planá, where 207 Tábor stops, and the 13:35 from Veselí goes by Roudná, obecní úřad. The school bus by Janov is on card 901.',
  ['Every 60, 2 buses: Tábor :30 – Soběslav, škola :00 – Veselí, kulturní dům, 45 minutes; Veselí, kulturní dům :40 back, 47 minutes. The bus turns in 3 minutes at Tábor.']),
'207': ('Sezimovo Ústí, Kovosvit – Planá – Želeč – Hlavatce – Zálší, Klečaty, and one bus that runs from and to Tábor by Masokombinát točna, at the real minutes or at most 4 minutes from them. The first bus also runs the 14:28 of 208 from Kovosvit by Lom to Želeč. '
  'Simplified: some real buses run only a part of the way. The 12:35 from Kovosvit really starts at Planá, náměstí at 12:42 and the 17:35 from Klečaty at Želeč at 18:00; the 18:35 from Kovosvit ends at Želeč, here it leaves Tábor at 18:23 and goes on to Klečaty. '
  'The 12:30 from Klečaty really starts at Hlavatce at 12:42, and the 15:35 ends at Kovosvit. The 18:28 to Želeč has no real bus.',
  ['Every 240, 1 bus on four rows: Kovosvit 12:35 and 16:35 – Planá, náměstí 7 minutes later – Želeč – Klečaty, 44 minutes; Klečaty 13:35 and 17:35 back, 44 minutes; Kovosvit 14:28 and 18:28 as 208 – Lom – Želeč, 25 minutes; then empty to Kovosvit, 20 minutes.',
   'Every 480, 1 bus: Tábor 14:23 and 18:23 – Masokombinát točna – Klečaty, 56 minutes; Klečaty 12:30 and 15:35 – Hlavatce, Vyhnanice – Masokombinát točna – Tábor, 55 minutes.']),
'208': ('Sezimovo Ústí, Kovosvit – Planá – Lom – Želeč – Skrýchov u Malšic, Dudov every two hours, on the real minutes. On the way back the bus waits 28 minutes at Želeč, as the real one does. The 19:33 from Kovosvit really ends at Želeč. '
  'The 14:28 from Kovosvit to Želeč is on card 207.',
  ['Every 120, 1 bus on three rows: Kovosvit :33 in odd hours – Želeč – Dudov, 39 minutes; Dudov :17 in even hours – Želeč, 12 minutes; Želeč :57 in even hours – Kovosvit, 25 minutes.']),
'225': ('Tábor – Planá – Košice – Tučapy, and on as 229 with the passengers: every two hours to Budislav, every two hours by Budislav and Dírná to Samosoly, so once an hour as far as Budislav. '
  'Simplified: the buses to Samosoly all run by Brisk, Vožická Elektroizola and Masokombinát točna, as the real 14:04 from Tábor and the 12:48 from Tučapy do for the shifts; the real 12:15 starts at Kovosvit. From 12:00 to 20:00 really two buses run to Samosoly and one back, and the 16:07 from Tábor ends at Dírná, from where the 17:36 comes back; the 15:32 and the 19:32 from Samosoly have no real bus.',
  ['Every 120, 1 bus on four rows: Tábor :12 in odd hours – Tučapy – on as 229 at :51 by Katov – Budislav, 46 minutes; Budislav :00 in even hours – Katov – Tučapy, 7 minutes; Tučapy :08 in even hours – Tábor, 40 minutes.',
   'Every 120, 2 buses on four rows: Tábor :04 in even hours – Brisk – Masokombinát točna – Tučapy – on as 229 at :51 by Katov, Budislav, Chotěmice and Dírná – Samosoly, 78 minutes; Samosoly :32 in odd hours – Dírná – Tučapy, 13 minutes; Tučapy :48 in even hours – Masokombinát točna – Brisk – Tábor, 48 minutes. The bus stands an hour at Tučapy.']),
'229': ('Tučapy – Budislav, and by Chotěmice and Dírná to Samosoly. All buses are on card 225: from Tábor they run on at Tučapy as 229 with their passengers.', []),
'210': ('Tábor – Slapy – Malšice – Bechyně once an hour, at most 25 minutes from the real buses. Simplified: from 12:00 to 20:00 really six buses run from Tábor to Bechyně and four back, at uneven minutes. '
  'The 13:00 from Tábor to Malšice runs on there at 13:24 as 254 by Bečice to Lom; here people change at Malšice.',
  ['Every 60, 2 buses: Tábor :35 – Malšice :53 – Bechyně, 40 minutes; Bechyně :50 – Malšice :13 – Tábor, 40 minutes. The bus turns in 5 minutes at Tábor.']),
'254': ('Lom – Malšice – Dobřejice, four rounds with one bus, out by Malšice, Nové Lány and Bečice, back by the station of Malšice. On the way out the bus waits 12 minutes at Malšice, náměstí, as the real one does. '
  'Simplified: the real 13:52 from Lom does not go by Bečice, the 16:30 from Dobřejice ends at Malšice, and the 14:25 from Dobřejice leaves at 14:30. '
  'The 13:00 of 210 from Tábor to Malšice runs on there at 13:24 as 254 by Bečice to Lom; here people change at Malšice.',
  ['Every 480, 1 bus on three rows: Lom 12:52, 13:52, 14:52 and 15:52 – Malšice, náměstí, 5 minutes; Malšice, náměstí 13:09, 14:09, 15:09 and 16:09 – Bečice – Malšice – Dobřejice, 20 minutes; Dobřejice 13:30, 14:30, 15:30 and 16:30 – Malšice – Lom, 17 minutes. The bus turns in a minute at Dobřejice, as the real one does. The 12:52 has no real bus.']),
'154': ('Týn nad Vltavou – Březnice – Hodětín – Bechyně at the real minutes. The 18:35 from Týn is the real 10:35.',
  ['Every 480, 2 buses: Týn 12:35, 14:50, 17:00 and 18:35 – Hodětín – Bechyně, 59 minutes; Bechyně 12:25, 13:48, 15:56 and 18:48 back, 54 minutes.']),
'250': ('Bechyně – Stádlec – Opařany – Milevsko once an hour, on the real minutes from Milevsko. Simplified: really five buses run each way from 12:00 to 20:00. Every bus goes by Haškovcova Lhota and Dobronice u Bechyně, really only three out and one back; the straight ones take 49 minutes.',
  ['Every 60, 2 buses: Bechyně :02 – Opařany :35 – Milevsko, 57 minutes; Milevsko :00 – Opařany :23 – Bechyně, 57 minutes. The bus turns in a minute at Milevsko, as the real one does.']),
'251': ('Bechyně – Hodonice – Březnice, four rounds at the real minutes.',
  ['Every 480, 1 bus: Bechyně 12:18, 14:13, 15:13 and 16:13 – Březnice, 9 minutes; Březnice 12:28, 14:23, 15:23 and 16:23 back, 11 minutes. The bus turns in a minute at Březnice, as the real one does.']),
'215': ('Tábor – Stádlec – Opařany – Bernartice once an hour, on the real minutes from Tábor. A peak bus runs to Drhovice and to Opařany at the real minutes. '
  'Simplified: every bus goes by Řepeč and Stádlec; five of the real ones, three out and two back, take the straight road from Oltyně to Opařany, which is 10 to 13 minutes shorter. Beyond Opařany really five buses run each way from 12:00 to 20:00. '
  'The 15:45 and the 17:45 really turn at Opařany and go straight back by Stádlec. The school run from Opařany at 13:41 to Oltyně and back is left out; 215 leaves Opařany at 13:51. The 16:11 from Opařany goes by the village of Meziříčí and not by the stop Dražice, Západ, where the real one calls.',
  ['Every 60, 2 buses: Tábor :45 – Stádlec :18 – Opařany :23 – Bernartice, 48 minutes; Bernartice :43 – Opařany :51 – Tábor, 49 minutes.',
   'Every 480, 1 bus on four rows: Tábor 14:10 – Drhovice, 18 minutes; Drhovice 14:29 back, 21 minutes; Tábor 15:15 – Stádlec – Opařany, 38 minutes; Opařany 16:11 – Stádlec – Meziříčí – Tábor, 43 minutes. It is the only bus that goes into the village of Meziříčí, really in the morning (7:01 and 8:36). The bus turns in a minute at Drhovice, as the real one does.']),
'257': ('Opařany – Hodušín – Božejovice, railway station, from there as 258 to Jistebnice, and on as 458 with the passengers to Borotín. Two buses run all three lines, one goes out to Borotín by Smrkov and back by Cunkov, the other one the other way round, each every four hours. '
  'The buses of 257 and 458 run at the real minutes. Simplified: the 12:35 from Božejovice leaves at 12:33, every bus of 257 out calls at Hodušín, really not the 12:12, and every bus of 258 at Svoříž, really not the 12:35 from Božejovice and the 16:05 from Jistebnice. '
  'The real 12:50 from Jistebnice to Božejovice runs at 12:05. The 17:20 from Borotín and all departures after 18:00 have no real bus.',
  ['Every 240, 1 bus on six rows: Opařany 12:12 and 16:12 – Božejovice, 17 minutes; Božejovice 12:33 and 16:33 as 258 – Jistebnice – on as 458 at :55 by Smrkov and Střezimíř – Borotín, 41 minutes; Borotín 13:20 and 17:20 as 458 by Cunkov – Jistebnice, 23 minutes; Jistebnice 14:50 and 18:50 as 258 – Božejovice, 21 minutes; Božejovice 15:23 and 19:23 as 257 – Opařany, 14 minutes.',
   'Every 240, 1 bus on six rows: Opařany 14:12 and 18:12 – Božejovice, 17 minutes; Božejovice 14:33 and 18:33 as 258 – Jistebnice – on as 458 at :55 by Cunkov – Borotín, 46 minutes; Borotín 15:20 and 19:20 as 458 by Střezimíř and Smrkov – Jistebnice, 21 minutes; Jistebnice 12:05 and 16:05 as 258 – Božejovice, 21 minutes; Božejovice 13:23 and 17:23 as 257 – Opařany, 14 minutes. The bus turns in a minute at Borotín, as the real one does.']),
'258': ('Jistebnice – Svoříž – Božejovice, railway station. All buses are on card 257; from Božejovice they run on at Jistebnice as 458 with their passengers.', []),
'458': ('Jistebnice – Borotín, by two roads in turn: by Tisová, Smrkov and Střezimíř or by Starcova Lhota and Cunkov. All buses are on card 257, at the real minutes: from Jistebnice 12:55 and 16:55 by Smrkov and 14:55 by Cunkov, from Borotín 13:20 by Cunkov and 15:20 by Smrkov. '
  'The 18:55 from Jistebnice and the 17:20 and 19:20 from Borotín have no real bus.', []),
'216': ('Tábor – Svrabov – Radkov – Borotín every two hours, on the real minutes; only the 18:00 from Borotín leaves at 18:10. The 19:10 from Tábor and the 16:10 from Borotín have no real bus.',
  ['Every 120, 1 bus: Tábor :10 in odd hours – Radkov – Borotín, 43 minutes; Borotín :10 in even hours back, 43 minutes.']),
'217': ('Tábor – Hlasivo – Mladá Vožice, the straight road, four buses each way at the real minutes. Every bus back goes by Řemíčov, really not the 14:33, which leaves here at 14:31. The 18:33 is the real 10:33. Towards Mladá Vožice Řemíčov really has a bus only in the morning.',
  ['Every 480, 1 bus: Tábor 12:11, 13:51, 15:11 and 16:51 – Hlasivo – Mladá Vožice, 31 minutes; Mladá Vožice 12:47, 14:31, 15:47 and 18:33 – Řemíčov – Tábor, 37 minutes.']),
'218': ('Dobronice u Chýnova – Chýnov – Ratibořské Hory – Pohnání – Dolní Hrachovice, Mostek every two hours; a bus for the short runs Ratibořské Hory – Ratibořice – Chýnov – Dobronice at the real minutes; and one bus from Tábor that runs on at Chýnov as 224 to Pořín with its passengers and goes back by Dobronice and Stříbrné Hutě. '
  'Simplified: the real 15:10 round from Chýnov to Mostek (16:02 back) leaves at 14:40 and 15:32, and the 18:40 from Chýnov ends at Pohnání. The 19:32 from Mostek has no real bus. Stříbrné Hutě has a bus the other way only in the morning. At 14:20 two buses leave Chýnov for Dobronice, really one.',
  ['Every 120, 1 bus: Dobronice :30 in even hours – Chýnov, škola :40 – Ratibořské Hory – Mostek, 58 minutes; Mostek :32 in odd hours – Chýnov, škola :20 – Dobronice, 56 minutes. The bus turns in 2 minutes at Dobronice and 4 at Mostek, as the real one does.',
   'Every 480, 1 bus on four rows: Ratibořské Hory 14:03 – Ratibořice, 3 minutes; Ratibořice 14:24 – Chýnov, škola, 25 minutes; Chýnov, škola 15:10 – Dobronice – Chýnov, škola, 19 minutes with the 2 minutes the real bus stands at Dobronice; then empty to Ratibořské Hory, 17 minutes. No time is typed at Dobronice, so the bus leaves there 2 minutes before the real 15:20.',
   'Every 480, 1 bus on four rows: Tábor 13:23 – Chýnov, škola – on as 224 at 13:41 – Pořín, 35 minutes; Pořín 13:58 straight back as 224, 17 minutes; Chýnov, škola 14:20 – Dobronice – Stříbrné Hutě – Tábor, 26 minutes.']),
'220': ('Tábor – Chýnov – Choustník once an hour, on the real minutes. One bus goes out by the straight road and back by Bítov and Terezín, the other one out by Lažany, Bítov and Terezín and straight back, so each road has a bus every two hours each way. The real 12:42 from Tábor waits at Chýnov, škola until 13:18, the 13:42 until 14:13 and the 14:42 until 15:08; here they leave there at 13:03, 14:03 and 15:03. '
  'Simplified: really six buses run out and five back from 12:00 to 20:00, and the 17:42 goes by Lažany and Bítov.',
  ['Every 120, 1 bus: Tábor :42 in odd hours – Chýnov, škola :03 – Záhostice – Choustník, 41 minutes; Choustník :50 in even hours – Terezín – Bítov – Tábor, 48 minutes.',
   'Every 120, 1 bus: Tábor :42 in even hours – Chýnov, škola :03 – Lažany – Bítov – Terezín – Choustník, 48 minutes; Choustník :57 in odd hours straight back, 41 minutes. The bus turns in 4 minutes at Tábor.']),
'224': ('Sezimovo Ústí, Kovosvit – Planá – Turovec – Chýnov – Dolní Hořice – Pořín – Pojbuky every 90 minutes. Simplified: from 12:00 to 20:00 really five buses run from Kovosvit to Chýnov, three of them on to Pojbuky, and four come back, two of them from Pojbuky. Every bus goes by Pořín both ways. '
  'The real 13:57 from Tábor and the 13:20 from Chýnov to Tábor run here from and to Kovosvit, where 205 goes on. The 13:41 from Chýnov to Pořín and the 13:58 back are on card 218.',
  ['Every 90, 2 buses: Kovosvit 12:20, 13:50, 15:20, 16:50, 18:20 and 19:50 – Chýnov, škola 19 minutes later – Pořín – Pojbuky, 55 minutes; Pojbuky 12:30, 14:00, 15:30, 17:00 and 18:30 back, 57 minutes.']),
'922': ('Pacov – Vodice – Chýnov – Tábor every two hours, on the real minutes. The 19:06 from Pacov has no real bus.',
  ['Every 120, 1 bus: Pacov :06 in odd hours – Chýnov, náměstí :35 – Tábor, 46 minutes; Tábor :13 in even hours – Chýnov, náměstí :29 – Pacov, 46 minutes.']),
'260': ('Mladá Vožice – Oldřichov – Sudoměřice u Tábora, railway station, once an hour with one bus, on the minutes of most real buses. Simplified: from 12:00 to 20:00 really five buses run to Sudoměřice and four back; the 13:50 and the 15:50 turn at Oldřichov.',
  ['Every 60, 1 bus: Mladá Vožice :30 – Oldřichov :39 – Sudoměřice u Tábora, 26 minutes; Sudoměřice :57 back, 25 minutes. The bus turns in a minute at Sudoměřice, as the real one does.']),
'904': ('Mladá Vožice – Smilovy Hory – Pacov every two hours, on the real minutes. The 18:50 from Mladá Vožice really ends at Velký Ježov, and the 19:28 from Pacov has no real bus.',
  ['Every 120, 1 bus: Mladá Vožice :50 in even hours – Smilovy Hory – Pacov, 35 minutes; Pacov :28 in odd hours back, 35 minutes.']),
'900': ('Tábor – Turovec – Choustník – Mnich once an hour, on the real minutes. Simplified: from 12:00 to 20:00 really five buses run each way; the 12:10, 16:10 and 18:10 from Tábor and the 13:02, 17:02 and 19:02 from Mnich have no real bus.',
  ['Every 60, 2 buses: Tábor :10 – Choustník :41 – Mnich, 48 minutes; Mnich :02 – Choustník :20 – Tábor, 48 minutes.']),
'230': ('Soběslav – Vlastiboř – Sudoměřice u Bechyně – Bechyně every two hours, on the real minutes. The 19:30 from Bechyně has no real bus.',
  ['Every 120, 1 bus: Soběslav :50 in even hours – Vlastiboř – Bechyně, 34 minutes; Bechyně :30 in odd hours back, 34 minutes.']),
'232': ('Soběslav – Vesce – Nedvědice – Debrník – Vlastiboř every two hours, on the real minutes. The 19:50 from Soběslav and the 19:08 from Vlastiboř have no real bus.',
  ['Every 120, 1 bus: Soběslav :50 in odd hours – Vesce – Vlastiboř, 27 minutes; Vlastiboř :08 in odd hours back, 27 minutes.']),
'233': ('Soběslav – Skalice – Želeč – Hlavatce – Vyhnanice every 90 minutes, on the real minutes. Simplified: the 14:19 from Soběslav really ends at Želeč and the 17:19 at Hlavatce, and only the 14:19 and the 15:49 go by Radimov, here every bus out. The 12:07 and the 19:37 from Vyhnanice have no real bus.',
  ['Every 90, 1 bus: Soběslav 12:49, 14:19, 15:49, 17:19 and 18:49 – Radimov – Želeč – Vyhnanice, 38 minutes; Vyhnanice 12:07, 13:37, 15:07, 16:37, 18:07 and 19:37 back, 31 minutes.']),
'237': ('Soběslav – Přehořov – Dírná – Deštná every two hours, on the real minutes. The 18:18 from Soběslav really ends at Dírná, and the 18:55 from Deštná has no real bus.',
  ['Every 120, 1 bus: Soběslav :18 in even hours – Dírná – Deštná, 36 minutes; Deštná :55 in even hours – Vícemil – Jižná – Dírná – Soběslav, 45 minutes. The bus turns in a minute at Deštná, as the real one does.']),
'239': ('Soběslav – Veselí nad Lužnicí – Sviny – Borkovice – Zálší, Klečaty every two hours, and a round from Veselí by Žíšov to Borkovice and back by Sviny every two hours, all on the real minutes. '
  'The 14:17 round starts at Soběslav, as in reality, and so does the 18:17, which really starts at Veselí at 18:37. The 19:17 from Soběslav and the 12:16 and 18:16 from Klečaty have no real bus.',
  ['Every 120, 1 bus: Soběslav, náměstí hotel Slunce :17 in odd hours – Veselí, autobusová stanice :37 – Borkovice – Klečaty, 42 minutes; Klečaty :16 in even hours back, 43 minutes.',
   'Every 240, 1 bus on three rows: Soběslav, náměstí hotel Slunce 14:17 and 18:17 – Veselí – Žíšov – Borkovice – Sviny – Veselí, autobusová stanice, 46 minutes; Veselí, autobusová stanice 12:37 and 16:37 – the same round, 26 minutes; then empty to Soběslav, 20 minutes.']),
'242': ('Veselí nad Lužnicí – Drahov – Kardašova Řečice, two buses each way at the real minutes. The buses that turn at Drahov (14:54, 17:54 and 19:54 from Veselí) are on card 243.',
  ['Every 480, 1 bus: Veselí 13:54 and 15:54 – Drahov – Kardašova Řečice, 24 minutes; Kardašova Řečice 14:34 and 16:34 – Řehořinky – Drahov – Veselí, 27 minutes.']),
'243': ('Rounds from Veselí nad Lužnicí with one bus, in turn to Hamr as 243 and to Drahov as 242, at the real minutes. The 19:54 to Drahov is also the real 11:54.',
  ['Every 480, 1 bus on two rows: Veselí 13:59, 15:59 and 18:39 – Hamr – Veselí, 26 minutes; Veselí 14:54, 17:54 and 19:54 as 242 – Drahov – Veselí, 22 minutes.']),
'901': ('Soběslav – Košice – Choustník – Vlčeves – Černovice once an hour, on the real minutes from Soběslav; from Černovice at :24, the real buses at :47. Simplified: from 12:00 to 20:00 really five buses leave Soběslav, the last one only to Choustník, and three leave Černovice. '
  '902 leaves Soběslav by another road in the same minute at 12:20, 13:20, 14:20, 15:20 and 16:20, as the real buses do at 13:20, 14:20 and 15:20. '
  'A school bus to Myslkovice runs on as 205 by Janov and Roudná back to Soběslav; Janov has no other bus. Really it runs at 7:20, so every eight hours it comes round at 15:20, together with the hourly bus as far as Myslkovice.',
  ['Every 60, 2 buses: Soběslav :20 – Choustník :49 – Černovice, 53 minutes; Černovice :24 – Choustník :49 – Soběslav, 53 minutes. The bus turns in 3 minutes at Soběslav.',
   'Every 480, 1 bus on three rows: Soběslav 15:20 – Myslkovice – on as 205 at 15:32 – Janov – Roudná, obecní úřad – Soběslav, škola, 27 minutes; then empty to the bus station, 2 minutes.']),
'902': ('Soběslav – Zvěrotice – Tučapy – Budislav – Choustník, and on by Hojovice to Černovice, all at the real minutes. Simplified: the 18:30 from Soběslav really ends at Choustník and the 17:43 from Černovice at Psárov. The 15:50 to Zvěrotice and back has no real bus.',
  ['Every 480, 1 bus on three rows: Soběslav 13:20 and 15:50 – Zvěrotice – Soběslav, 20 minutes with the 3 minutes the real bus stands at Zvěrotice; Soběslav 14:20 and 16:20 – Tučapy – Choustník, 33 minutes; Choustník 15:06 and 17:06 back, 34 minutes.',
   'Every 480, 2 buses: Soběslav 12:20, 15:20 and 18:30 – Tučapy – Choustník 34 minutes later – Hojovice – Černovice, 56 minutes; Černovice 12:43, 15:43 and 17:43 – Hojovice – Choustník 23 minutes later – Soběslav, 57 minutes.']),
'903': ('Soběslav – Chotěmice – Deštná – Rosička – Mnich every two hours, on the real minutes. The 13:20 and the 15:20 from Soběslav really end at the stop Mnich, a minute before kulturní dům. The 19:20 has no real bus. The real 14:02 from Mnich waits at Deštná until 14:28, here it leaves there at 14:13.',
  ['Every 120, 1 bus: Soběslav :20 in odd hours – Deštná, náměstí :48 – Mnich, kulturní dům, 39 minutes; Mnich, kulturní dům :01 in even hours back, 39 minutes. The bus turns in 2 minutes at Mnich.']),
}
CHECKS = [
 ['208', 'The real 12:42 from Dudov is typed at 12:17 and waits at Želeč until 12:57.',
  'no wait at Želeč and Dudov :42 in even hours, 1 bus too; then the 14:17, 16:17 and 18:17 from Dudov are 25 minutes late.'],
 ['210', 'Typed every 60. The real 12:10 and 13:00 from Tábor are 25 minutes from a departure and the 13:10 from Bechyně 20; the other eight are at most 10.',
  'the real minutes, every 480 with six times each way, 2 buses too.'],
 ['215', 'Typed every 60. The real 12:03 and 14:03 from Bernartice and the 18:11 from Opařany by Stádlec are 20 minutes from a departure.',
  'every 120 by Stádlec and every 120 on the straight road, 2 buses too; then Stádlec has a bus from Tábor only every two hours, and at 15:48.'],
 ['218', 'To Mostek typed every 120. The real 15:10 from Chýnov to Mostek and the 16:02 back are 30 minutes from a departure.',
  'the real minutes, every 480, 2 buses instead of 1.'],
 ['220', 'The real 17:42 by Lažany goes the straight road here. Lažany has a bus at 17:08 and 19:08, really at 18:08. Beyond Chýnov the 12:42 and the 13:42 from Tábor run 15 and 10 minutes earlier than the real ones.',
  'every bus out by Lažany, 2 buses too; then Záhostice has only 924 from Tábor.'],
 ['224', 'Typed every 90. The real 16:20 from Kovosvit is 30 minutes from a departure, the 14:05 is 15 and the 15:10 is 10; the 14:34 from Chýnov to Pořín is 25, the 16:49 is 20 and the 14:48 from Pořín 28. Towards Kovosvit the 15:30 from Chýnov is 37 minutes away, the 17:20 is 17 and the 13:20 is 13; the 16:47 from Pojbuky is 13, and 22 at Dolní Hořice.',
  'every bus from and to Tábor, 8 minutes longer each way, 2 buses too.'],
 ['224', 'Typed by the regular timetable. Until 31 May 2027 the real buses go round a closure between Hartvíkov and Domamyšl, by Vodice and Babčice, and leave Pojbuky 4 minutes earlier in the afternoon.',
  'the detour timetable until then, 2 buses too.'],
 ['225', 'Typed every 120 on each road. The real 18:42 from Tábor is 30 minutes from a departure and the 17:22 is 10, the 15:10 from Tučapy 22 and the 12:37 from Budislav 37.',
  'a line of its own for the 18:42 and the 15:10, every 480, 1 bus more.'],
 ['233', 'The real 14:57 from Želeč to Soběslav is typed at 15:17.',
  'a line of its own for it, every 480, 1 bus more.'],
 ['250', 'Typed every 60. The real 16:30 from Bechyně is 28 minutes from a departure and the 14:10 is 8.',
  'the real minutes, every 480 with five times each way, 2 buses too.'],
 ['254', 'The real 13:24 from Malšice by Bečice to Lom calls at Bečice at 13:31, here a bus calls there at 13:16 and 14:16 and goes to Lom by Dobřejice.',
  'a line Tábor 13:00 – Malšice – on as 254 – Lom, every 480, 1 bus more.'],
 ['257', 'Typed every 240 on each bus. The real 12:50 from Jistebnice to Božejovice runs at 12:05, 45 minutes earlier; the next one leaves at 14:50.',
  'every 480 at the real minutes: 257 + 258 with 2 buses and 458 apart with 1, 3 buses instead of 2; then people for Borotín change at Jistebnice.'],
 ['260', 'Typed every 60. The real 13:50 and 15:50 from Mladá Vožice to Oldřichov are 20 minutes from a departure.',
  'the real minutes, 2 buses instead of 1.'],
 ['901', 'Typed every 60. The real 13:47, 15:47 and 17:47 from Černovice leave here at 13:24, 15:24 and 17:24.',
  'the real minutes, every 480, 3 buses instead of 2.'],
 ['903', 'The real 14:02 from Mnich waits at Deštná until 14:28; here it leaves there at 14:13 and is 15 minutes early from Deštná to Soběslav.',
  'a timed stop at Deštná, 1 bus too; then every bus from Mnich waits there 15 minutes.'],
]
EXC = {'Řepeč, rozcestí 1.5': 'The turn-off on the straight road from Oltyně to Opařany. Every bus of 215 goes by the village of Řepeč.'}
UNMOD = {'256': 'One school round a day, Opařany 7:21 – Srlín – Staré Sedlo – Stádlec – Opařany 7:42. 868 (Písecko) stops in Srlín and Staré Sedlo, 215 and 250 in Stádlec.'}
STATE = [['in', 'Timetable of January 2027', 'Every line is typed by the timetable of Tuesday 12 January 2027.'],
         ['out', 'Stop with a bus only in the morning', 'Borotín, škola (458, 7:55). In the afternoon 454 stops there.'],
         ['out', 'Lines of other pages', '408, 452, 453, 455, 456, 457 and 459 are on Benešovsko, 454 on Příbramsko, 923 and 924 on Pelhřimovsko, 865 and 868 on Písecko, 130, 140, 153 and 155 on Českobudějovicko and 310 on Jindřichohradecko; the town lines of Tábor, Sezimovo Ústí and Planá are on the Tábor page.']]

"""The texts of the page, read by set_lines.py: TEXT {line: (note, [why of each Simutrans line])}, CHECKS, EXC, UNMOD, STATE.
Short, plain English; the numbers were checked against data/derived/schedule.json and the trips of Tue 12 Jan 2027."""
TEXT = {
# ---------------------------------------------------------------- Kraslice
'201': ('Kraslice – Rotava every two hours. Simplified: from 12:00 to 20:00 really four buses run out and two come back. The 15:15 from Kraslice, město to Rotava, sídliště is left out: 203 calls at město at 15:35.',
  ['Every 120, 1 bus: Kraslice :13 in even hours – Rotava, 25 minutes; Rotava :22 in odd hours back, 27 minutes.']),
'203': ('Kraslice – Rotava – Šindelová – Přebuz every two hours. The 15:30 from Kraslice and the 16:17 from Přebuz are at the real minutes, the others at most 15 minutes from them. Simplified: from 12:00 to 20:00 really three buses run out and four back.',
  ['Every 120, 1 bus: Kraslice :30 in odd hours – Šindelová – Přebuz, 45 minutes; Přebuz :17 in even hours back, 46 minutes. The bus turns in 2 minutes at Přebuz, as the real one does.']),
'204': ('A round from Kraslice by Stříbrná and Bublava, all six buses of the afternoon at the real minutes. Two of them go to Bublava first, four to Stříbrná first.',
  ['Every 480, 1 bus on three rows: Kraslice 13:13 and 15:39 – Bublava – Stříbrná – Kraslice, 32 minutes (the 15:39 really 43); 14:10 and 17:35 – Stříbrná – Bublava – Kraslice, 32 minutes; 15:05 and 19:19 the same way, 33 minutes. The bus turns in a minute for the 15:39, as the real one does.']),
'205': ('A round from Kraslice by Sněžná, Mlýnská, Liboc, Čirá, Kostelní and Počátky, once in each direction at the real minutes.',
  ['Every 480, 1 bus: Kraslice, město 14:00 – Sněžná – Liboc – Kostelní – Kraslice, bus station, 57 minutes; bus station 15:50 – Kostelní – Liboc – Sněžná – bus station, 56 minutes, then 5 minutes empty to město.']),
'206': ('Kraslice – Rotava – Jindřichovice – Dolní Nivy – Sokolov every 90 minutes, on two lines with one bus each. Every bus from Sokolov goes by Smrčina and Šindelová, as the real 14:00, 15:30 and 16:55 do; towards Sokolov every second one does, and the others go straight by Rotava, parlament. To Kraslice only 202 calls at parlament (Karlovarsko page): two buses from 12:00 to 20:00, where really five buses of 202 and 206 do. '
  'Simplified: from 12:00 to 20:00 really six buses run to Kraslice and three come back, so three stay there for the night; here five run each way. The real 17:55 from Sokolov leaves at 18:30.',
  ['Every 180, 1 bus: Kraslice 14:23 and 17:23 – Šindelová – Smrčina – Sokolov, 65 minutes; Sokolov 12:30, 15:30 and 18:30 back the same way, 65 minutes. The bus turns in 2 minutes at Sokolov.',
   'Every 180, 1 bus: Kraslice 12:53, 15:53 and 18:53 – Rotava, parlament – Sokolov, 60 minutes; Sokolov 14:00 and 17:00 – Horní Nivy – Háj – Smrčina – Šindelová – Kraslice, 71 minutes. Really only the 14:00 goes by Horní Nivy and Háj.']),
'302': ('Nejdek – Šindelová – Rotava – Kraslice at the real minutes, three buses to Kraslice and two back. The 13:50 from Kraslice has no real bus; it brings a bus back for the 15:02.',
  ['Every 480, 2 buses: Nejdek, METALIS 12:10, 14:15 and 15:02 – Šindelová – Kraslice, 51 minutes; Kraslice 12:58, 13:50 and 16:50 back, 45 minutes. The last bus really starts at Nejdek, bus station, at 15:05.']),
# ---------------------------------------------------------------- Kynšperk, Habartov, Krajková
'207': ('Sokolov – Citice – Tisová – Libavské Údolí – Kynšperk once an hour, and a small line from Kynšperk to Kolová and Chotíkov. Simplified: from 12:00 to 20:00 really eight buses run each way, from Sokolov half an hour apart between 14:15 and 15:45. In the evening 110 from Cheb runs here once each way (Chebsko page).',
  ['Every 60, 2 buses: Sokolov :45 – Libavské Údolí – Kynšperk, 30 minutes; Kynšperk :45 back, 30 minutes.',
   'Every 480, 1 bus on four rows: Kynšperk 13:15 and 15:30 – Zlatá – Kolová, 8 minutes; Kolová 13:24 and 15:40 back, 10 minutes; then as 208 Kynšperk 13:40 and 16:00 – Liboc – Chotíkov, 10 minutes; Chotíkov 13:52 and 16:12 back, 10 minutes. '
   'The four times of 207 are the real ones, but the first round really turns at Zlatá, obec. Liboc and Chotíkov really have a bus only in the morning, at 7:20 from Kynšperk and at 7:30 back.']),
'208': ('Sokolov – Bukovany – Chlum Svaté Maří – Kaceřov – Kynšperk every 90 minutes. With 210 a bus leaves Sokolov for Bukovany and Chlum every 45 minutes. Every bus back calls at Dasnice, really only the 13:00 from Kynšperk. '
  'Simplified: from 12:00 to 20:00 really five buses run out and four back, and three of the nine run only a part of the road. The 14:15 from Sokolov, Cheza is left out; it passes the terminal at 14:25, and 210 leaves there at 14:40. The morning bus to Chotíkov is on card 207.',
  ['Every 90, 1 bus: Sokolov 12:25, 13:55, 15:25, 16:55, 18:25 and 19:55 – Bukovany – Chlum Svaté Maří – Kynšperk, 40 minutes; Kynšperk 13:09, 14:39, 16:09, 17:39 and 19:09 back by Dasnice, 42 minutes.']),
'209': ('Sokolov – Svatava – Habartov – Lítov every 40 minutes, and two buses on from Habartov to Kynšperk and Libavské Údolí. Simplified: from 12:00 to 20:00 really twelve buses run from Sokolov to Habartov and eight back; here twelve run each way, and all go on to Lítov. '
  'The real 14:30 from Sokolov goes through to Kynšperk; here people change at Habartov.',
  ['Every 40, 2 buses: Sokolov 12:15, 12:55, 13:35 and so on – Svatava – Habartov – Lítov, 30 minutes; Lítov 12:20, 13:00, 13:40 and so on back, 30 minutes.',
   'Every 480, 2 buses: Habartov 13:30 and 14:50 – Lítov – Kynšperk – Libavské Údolí, 25 minutes; Libavské Údolí 14:40 and 16:30 – Kynšperk – Chlum Svaté Maří – Habartov, 45 minutes. The 14:50 is the real bus of 14:30 from Sokolov and really ends at Kynšperk; the 16:30 is the real 8:40 from Kynšperk.']),
'210': ('Sokolov – Bukovany – Chlum Svaté Maří – Habartov every 90 minutes, back the short way by Dukla, and a line between Habartov and Tisová for the shifts. Every bus from Sokolov calls at Dasnice and Lítov. '
  'Simplified: from 12:00 to 20:00 really two buses run from Sokolov to Habartov, one more to Chlum and one to Bukovany, and four come back. The 14:50 from Habartov is left out; 209 leaves there for Sokolov at 15:05 and 208 passes Bukovany at 15:03.',
  ['Every 90, 1 bus: Sokolov 13:10, 14:40, 16:10, 17:40 and 19:10 – Bukovany – Dasnice – Chlum Svaté Maří – Lítov – Habartov, 40 minutes; Habartov 12:35, 14:05, 15:35, 17:05 and 18:35 – Dukla – Bukovany – Sokolov, 25 minutes.',
   'Every 480, 1 bus: Habartov 13:10 and 15:05 – Dukla – Tisová, ETI, 15 minutes; Tisová 14:35 and 15:20 back, 20 minutes, all at the real minutes. At 15:20 the bus goes straight back, as the real one does.']),
'211': ('Sokolov – Josefov – Krajková – Oloví, Studenec every 90 minutes, and one round by Habartov, Anenská Ves and Květná. Simplified: from 12:00 to 20:00 really four buses run each way between Sokolov and Krajková, and only the 15:10 goes to Studenec and the 18:30 to Libnov; here all do. '
  'On the way back every bus is at Krajková at the real minute or at most 7 minutes before it.',
  ['Every 90, 1 bus: Sokolov 12:10, 13:40, 15:10, 16:40, 18:10 and 19:40 – Krajková – Studenec, 35 minutes; Studenec 12:45, 14:15, 15:45, 17:15 and 18:45 back, 30 minutes. At Studenec the bus goes straight back, as the real one does at 15:45.',
   'Every 480, 1 bus on four rows: Sokolov 13:30 – Habartov, Kluč – Anenská Ves – Krajková – Květná, 30 minutes; Květná 14:05 – Krajková – Habartov, 20 minutes; Habartov 14:27 – Krajková, sklárna, 15 minutes; sklárna 14:45 – Habartov, Kluč – Sokolov, 25 minutes. '
   'The 13:30 and the 14:05 are at the real minutes, and the 14:27 is the real 14:15. The real 14:35 from sklárna to Habartov leaves at 14:10, 25 minutes early. The 14:45 has no real bus; it stops at Habartov, Kluč.']),
# ---------------------------------------------------------------- Chodov, Vintířov, Vřesová
'212': ('Two lines. The first runs every two hours from Sokolov by Vintířov to Chodov as 212 and comes back from Vřesová by Chodov and Loket as 215 (its other part, Loket – Loket, sídliště, is on card 218): in the afternoon the real 212 runs to Chodov and not back, and the real 215 comes in and hardly goes out. The second carries the shifts between Těšovice, Sokolov and Vřesová. '
  'Simplified: the 13:35 from Sokolov leaves at 13:15, and the 17:05 and the 19:20 from Těšovice start at Sokolov at 17:15 and 19:15. The 14:15 from Vintířov, velkolom Jiří to Sokolov is left out; the 14:20 from Vřesová calls there at 14:30.',
  ['Every 120, 1 bus: Sokolov :15 in odd hours as 212 – Vintířov – Chodov, bus station, 25 minutes, then 12 minutes empty to Vřesová, kombinát; kombinát :15 in even hours as 215 – Chodov – Nové Sedlo – Loket – Sokolov, 51 minutes.',
   'Every 480, 2 buses: Těšovice 12:50, 13:45 and 16:15 – Sokolov – Vintířov – Vřesová, kombinát, 28 minutes; kombinát 14:20, 15:05 and 18:20 back, 25 minutes (the 18:20 really 30). The 13:45 is the real 13:50 from Sokolov, which ends at Vintířov, velkolom Jiří. The 16:15 has no real bus; it brings the bus for the 18:20.']),
'213': ('Sokolov – Dolní Nivy – Vřesová – Chodov, one bus each way at the real minutes.',
  ['Every 480, 1 bus: Chodov 13:15 – Vřesová – Dolní Nivy – Sokolov, 32 minutes; Sokolov 15:15 back, 25 minutes.']),
'214': ('Sokolov – Královské Poříčí – Nové Sedlo – Chodov – Vintířov – Vřesová every 80 minutes. The 12:30 and the 13:50 from Sokolov are at the real minutes. Simplified: from 12:00 to 20:00 really five buses leave Sokolov and each ends at another place, from Královské Poříčí to Vřesová; here all go to Vřesová, kombinát, and come back from there. '
  'The real 14:50 goes to Tatrovice, where 301 runs from Chodov (Karlovarsko page).',
  ['Every 80, 2 buses: Sokolov 12:30, 13:50, 15:10, 16:30, 17:50 and 19:10 – Nové Sedlo – Chodov – Vintířov – Vřesová, kombinát, 60 minutes; kombinát 12:50, 14:10, 15:30, 16:50, 18:10 and 19:30 – Vintířov, velkolom Jiří – Chodov – Nové Sedlo – Sokolov, 56 minutes.']),
'215': ('Vřesová – Chodov – Nové Sedlo – Loket – Sokolov every two hours. It is on card 212: one bus runs out as 212 and back as 215. From 12:00 to 20:00 really five buses of 215 come into Sokolov and two leave it, at 18:10 for Chodov and at 19:15 for Loket. Those two are left out: 304 leaves Sokolov for Loket at 18:15 and 19:15, and 217 leaves Horní Slavkov for Loket and Chodov at 18:10. '
  'The 15:10 from Vřesová, kombinát is left out too: 212 leaves there for Sokolov at 15:05, and 217 leaves Vintířov for Chodov and Loket at 15:10. The stop Nové Sedlo, Loučky, rozcestí keeps a bus to Sokolov every two hours and has none to Chodov; Loučky itself is on 316 and 219. Loket, sídliště is on card 218.', []),
'216': ('Three short branches that meet at Chodov: Vintířov – Chodov – Nová Role once an hour, and Chodov – Vřesová once an hour. Every bus to Vřesová calls at Nová Chodovská, really only the 13:00. '
  'Simplified: from 12:00 to 20:00 really eight buses run from Chodov to Vřesová and eight back, ten to Vintířov and eight back, six to Nová Role and six back, at uneven minutes. The real 13:15 from Nová Role runs on to Vřesová and the 14:10 from Vřesová on to Nová Role; here people change at Chodov, or take 307 (Karlovarsko page). To Vintířov 212, 214 and 217 run too.',
  ['Every 60, 1 bus: Vintířov, velkolom Jiří :15 – Chodov, bus station :25 – Nová Role, 25 minutes; Nová Role :45 – Chodov, bus station :55 – Vintířov, velkolom Jiří, 19 minutes.',
   'Every 60, 1 bus: Chodov, bus station :45 – Vřesová, kombinát – Vřesová, obecní úřad, 15 minutes; obecní úřad :05 back, 12 minutes.']),
'217': ('Horní Slavkov – Loket – Nové Sedlo – Chodov – Vintířov, all six real buses at their minutes; the 15:30 from Horní Slavkov really ends at Chodov, and the real 15:20 from Chodov starts here at Vintířov at 15:10. '
  'The same two buses run one more round. The 18:10 from Horní Slavkov passes Loket when the real 215 leaves there for Nové Sedlo and Chodov; the 16:55 from Vintířov has no real bus.',
  ['Every 480, 2 buses: Horní Slavkov 12:45, 15:30, 16:35 and 18:10 – Loket – Chodov – Vintířov, velkolom Jiří, 40 minutes; velkolom Jiří 14:35, 15:10, 16:55 and 18:35 back, 35 minutes (the 14:35 really 42).']),
'316': ('Karlovy Vary – Jenišov – Nové Sedlo – Chodov at the real minutes, three buses to Chodov and one back. The 16:45 from Chodov has no real bus, and the 19:35 is the real 11:35.',
  ['Every 480, 1 bus: Karlovy Vary, terminál 13:30, 14:45 and 18:30 – Nové Sedlo – Chodov, sídliště, 30 minutes; Chodov, sídliště 14:05, 16:45 and 19:35 back, 29 minutes.']),
# ---------------------------------------------------------------- Loket, Horní Slavkov, Krásno, Bečov, Rovná
'218': ('Sokolov – Loket – Horní Slavkov once an hour, and on as 221 to Krásno and Bečov with the passengers. Three real buses each way do the same: the 14:45, 16:25 and 17:20 from Sokolov, the 15:55 and 18:05 from Krásno and the 17:30 from Bečov. Here every bus runs to Bečov; the 14:45 really ends at Krásno, and the 17:20 at Nová Ves u Bečova, which has a line on card 221. '
  'Simplified: from 12:00 to 20:00 really eight buses run from Sokolov to Horní Slavkov and seven back, at uneven minutes, and between Krásno and Bečov six run out and five back; here, with card 221, ten run each way there. A second line serves Nadlesí, where the real 15:45 from Sokolov goes round, and Loket, sídliště.',
  ['Every 60, 2 buses: Sokolov :45 – Loket – Horní Slavkov, 33 minutes, on as 221 – Krásno – Bečov, railway station, 17 minutes; Bečov, railway station :45 – Krásno – Horní Slavkov, 20 minutes, on as 218 – Loket – Sokolov, 37 minutes.',
   'Every 480, 1 bus on four rows: Horní Slavkov 15:00 – Nadlesí – Loket, 26 minutes; as 215 Loket 15:30 – Loket, sídliště, 10 minutes; sídliště 15:42 back, 10 minutes; as 218 Loket 16:00 – Nadlesí – Horní Slavkov, 26 minutes. '
   'The 16:00 is the real bus of 15:45 from Sokolov, and the 15:00 is the real 7:00. Loket, sídliště really has a bus only in the morning.']),
'219': ('Horní Slavkov – Loket – Karlovy Vary once an hour. The 14:50 from both ends and the 13:50 from Karlovy Vary are at the real minutes. Between Loket and Karlovy Vary 304 runs about half an hour later. '
  'Simplified: from 12:00 to 20:00 really four buses run to Karlovy Vary, and six leave there; one of the six, the 17:10, ends at Loket. Every bus from Karlovy Vary goes by Nové Sedlo, Loučky, as three of the real ones do.',
  ['Every 60, 2 buses: Horní Slavkov :50 – Loket – Karlovy Vary, terminál, 40 minutes; Karlovy Vary, terminál :50 – Nové Sedlo, Loučky – Loket – Horní Slavkov, 45 minutes.']),
'221': ('Horní Slavkov – Krásno – Bečov runs once an hour as a part of the line from Sokolov, on card 218. The branches are here: Krásno, Háje and Nová Ves u Bečova at the real minutes, and Ležnice every 90 minutes. '
  'Simplified: from 12:00 to 20:00 really eleven buses run from Horní Slavkov to Krásno and nine back; with card 218 twelve run each way. Between Bečov and Nová Ves 408 runs too (Karlovarsko page).',
  ['Every 480, 1 bus: Horní Slavkov 12:00 and 14:05 – Krásno – Háje, 13 minutes; Háje 12:25 and 14:20 back, 15 minutes. The 14:20 really ends at Krásno.',
   'Every 480, 1 bus: Horní Slavkov 15:45 and 17:54 – Bečov – Nová Ves u Bečova, Louka, 35 minutes; Louka 16:30 and 18:31 – Bečov – Krásno – Horní Slavkov, 40 minutes. The 17:54 really ends in the village and the 16:30 at Krásno; the 18:31 has no real bus.',
   'Every 90, 1 bus: Horní Slavkov 12:40, 14:10, 15:40, 17:10 and 18:40 – Kounice – Ležnice, rozcestí, 7 minutes; Ležnice, rozcestí 12:50, 14:20, 15:50, 17:20 and 18:50 back, 7 minutes. Really three buses run each way, and a fourth only to Kounice.']),
'304': ('The commercial line Karlovy Vary – Loket – Sokolov once an hour. The other 304, Nejdek – Ostrov, is on Karlovarsko. It is named to Františkovy Lázně, but on an ordinary day it ends at Sokolov. '
  'Simplified: from 12:00 to 20:00 really four buses leave Karlovy Vary by Loket and five leave Sokolov. Two more each way run straight and take 30 minutes: 13:00 and 14:30 from Karlovy Vary, 16:30 and 18:45 from Sokolov. These fast buses fit no interval and are left out; 100 is the fast line on this road (Chebsko page).',
  ['Every 60, 2 buses: Karlovy Vary, terminál :25 – Loket – Sokolov, 45 minutes; Sokolov :15 back, 45 minutes.']),
'220': ('Sokolov – Březová – Rovná every 160 minutes. All five real buses are at most 5 minutes from a departure, and the 14:55 and the 17:35 from Rovná are at the real minutes. The 19:35 from Sokolov has no real bus.',
  ['Every 160, 1 bus: Sokolov 14:15, 16:55 and 19:35 – Březová – Rovná, 30 minutes (the real 14:10 takes 35); Rovná 12:15, 14:55 and 17:35 back, 30 minutes.']),
# ---------------------------------------------------------------- MHD Sokolov
'485001': ('A round Březová – Dolní Rychnov – Sokolov, Terminál and back every half hour, in turn on two roads: one bus calls at Dolní Rychnov, zbrojnice and pošta both ways, as the real 15:05, 15:55 and 18:00 do, the other goes straight in and comes back by Sokolov, Vítězná II and pošta, as the 13:30 and the 19:35 do. '
  'Simplified: from 12:00 to 20:00 really 13 buses leave Březová, about every 25 minutes up to 15:55. Two of them end at the terminal, four go straight both ways, the 12:40 comes in by Dolní Rychnov, pošta and goes back by Vítězná II, and the 14:40 comes in by Citice, u mostu and Vítězná II.',
  ['Every 60, 1 bus on one row: Březová, bus station :05 – Dolní Rychnov, pošta – Sokolov, Terminál :26 – Dolní Rychnov, pošta – Březová, 45 minutes.',
   'Every 60, 1 bus on one row: Březová, bus station :35 – Dolní Rychnov, BS – Sokolov, Terminál :49 – Vítězná II :57 – Dolní Rychnov, pošta – Březová, 32 minutes.']),
'485002': ('Sokolov – Svatava – Lomnice once an hour. The minutes from Sokolov are the real ones from 14:30 on, and from Lomnice at 15:55, 17:55 and 18:55. Every bus goes by Podlesí, really every second one. '
  'Simplified: from 12:00 to 20:00 really seven buses run each way, and the 16:30 from Sokolov turns at Podlesí. The 12:58 from Lomnice really runs on to sídliště Michal, and the 13:40 to Lomnice starts there; line 3 runs between the terminal and Michal.',
  ['Every 60, 1 bus: Sokolov, Terminál :30 – Svatava, Podlesí – Lomnice, Týn, 19 minutes; Lomnice, Týn :55 back, 19 minutes.']),
'485003': ('The main line of the town, Závodu míru – sídliště Michal – Těšovice – Terminál, every 20 minutes. Every two hours one more bus runs on to u kláštera and one from Hrušková to Tisová, so 32 buses run each way from 12:00 to 20:00. '
  'Simplified: really 28 run to the terminal and 27 back, at uneven minutes. Hrušková really has one bus each way in the afternoon, at 15:44 and 15:45. Every bus to Tisová goes by Citice, Hlavno, really only the 13:43 from Stará ovčárna; the 12:10 to Hlavno and the 12:35 back are on card 5.',
  ['Every 20, 2 buses: Závodu míru :18, :38 and :58 – Terminál, 18 minutes; Terminál :00, :20 and :40 back, 15 minutes.',
   'Every 120, 1 bus: Závodu míru :48 in even hours – Terminál – u kláštera, 23 minutes; u kláštera :22 in odd hours back, 20 minutes.',
   'Every 120, 1 bus: Hrušková :02 in odd hours – Závodu míru – Terminál – Citice, Hlavno – Tisová, ETI, 43 minutes; Tisová :15 in even hours straight back, 36 minutes.']),
'485004': ('A round Závodu míru – sídliště Michal – Cheza – Terminál – Cheza – sídliště Michal – Závodu míru, the five real buses at their minutes. The 13:47 really ends at Stará ovčárna, two minutes further, the next one starts there, and the 17:07 ends at the terminal.',
  ['Every 480, 1 bus on one row: Závodu míru 13:47, 14:24, 15:48, 16:33 and 17:07 – Cheza – Terminál – Cheza – Závodu míru, 32 minutes.']),
'485005': ('One bus for a round of line 3 to Citice, Hlavno and for the shift buses of line 5 to Tisová, all at the real minutes.',
  ['Every 480, 1 bus on four rows: sídliště Michal 12:10 as 3 – Terminál – Citice, Hlavno, 23 minutes; Hlavno 12:35 – Terminál – Závodu míru, 28 minutes; Závodu míru 13:25 as 5 – Tisová, ETI, 20 minutes; Tisová 14:35 – sídliště Michal, 15 minutes. The 12:35 really ends at the terminal.']),
'485006': ('A round from sídliště Michal, škola by Vítězná II and the terminal. It is on card 33: the same bus runs both lines, as the real ones do.', []),
'485007': ('Březová – Stará ovčárna – sídliště Michal – Sokolov, Terminál, two buses each way at the real minutes. A third bus to Březová, the 16:25 from the terminal, is left out; this line leaves there at 15:50 and 16:55.',
  ['Every 480, 1 bus: Březová, bus station 12:50 and 16:20 – sídliště Michal – Sokolov, Terminál, 25 minutes; Terminál 15:50 and 16:55 back, 23 minutes.']),
'485033': ('One bus runs lines 33 and 6 once an hour, as the real ones do: out by the hospital as 33, then the round of line 6. Simplified: from 12:00 to 20:00 really seven buses of each line run, at uneven minutes and only up to about 17:00.',
  ['Every 60, 1 bus: Terminál :30 as 33 – nemocnice – sídliště Michal, škola, 12 minutes; škola :45 as 6 – Závodu míru – Vítězná II – Terminál – Vítězná II – Závodu míru – škola, 25 minutes; then 10 minutes empty to the terminal.']),
}
CHECKS = [
 ['201', 'Typed every 120. The real 15:15 from Kraslice, město to Rotava, sídliště has no departure; 203 calls at město at 15:35.',
  'the real minutes, every 480, 2 buses instead of 1.'],
 ['203', 'Typed every 120. The real 13:45 from Kraslice and the 12:02 from Přebuz are 15 minutes from a departure, the 14:30 from Přebuz is 13.',
  'the real minutes, every 480 with four times each way, also 1 bus.'],
 ['206', 'Typed every 90. The real 11:45 from Sokolov is 45 minutes from a departure, the 17:55 is 35 and the 12:15 is 15; the 13:05 and the 14:35 from Kraslice are 12. The real 12:15, 17:55 and 19:50 from Sokolov go straight by Rotava, parlament, here by Šindelová.',
  'the real minutes, every 480 with six times each way, 3 buses instead of 2.'],
 ['207', 'Typed every 60. From Sokolov the real 14:15 and 15:15 are 30 minutes from a departure, the 17:20 is 25 and the 14:00 is 15; from Kynšperk the 13:20 is 25, the 15:23 is 22, the 12:05 is 20 and the 19:00 is 15.',
  'the real minutes, every 480 with eight times each way, 3 buses instead of 2.'],
 ['208', 'Typed every 90. The real 14:15 from Cheza passes the terminal at 14:25, 30 minutes from a departure of 208 and 15 from one of 210. The other real buses are at most 15 minutes from a departure.',
  'the real minutes, every 480 with five times each way, 2 buses instead of 1. The 16:10 from Kaceřov, Horní Pochlovice to Citice stays out of it.'],
 ['209', 'Typed every 40. From Sokolov the real 18:32 is 17 minutes from a departure and the 13:20, 15:50, 16:40 and 17:20 are 15; from Habartov the 15:25 and the 16:45 are 20 and the 14:50 is 15.',
  'every 60 to Lítov, also 2 buses, but four buses fewer out of Sokolov than really.'],
 ['210', 'Typed every 90. The real 12:30 from Sokolov is 40 minutes from a departure and the 13:40 is 30; 208 leaves for Bukovany and Chlum at 12:25 and 13:55. From Habartov the 14:50 is 45 minutes from a departure and the 18:55 is 20; 209 leaves for Sokolov at 15:05 and 19:05.',
  'the real minutes, every 480 with three times each way, 2 buses instead of 1. The 14:50 from Sokolov to Chlum Svaté Maří and the 15:15 back stay out of it.'],
 ['211', 'Typed every 90. The real 17:10 from Sokolov is 30 minutes from a departure and the 18:30 is 20. On the round by Květná the real 14:35 from Krajková, sklárna to Habartov leaves at 14:10 and the 14:15 from Habartov at 14:27.',
  'the main line at the real minutes, every 480 with four times each way, 1 bus more; the 14:15 and the 14:35 on a line of their own between Habartov and sklárna, 1 bus more.'],
 ['212', 'As 212 the real 13:35 from Sokolov is 20 minutes from a departure and the 19:20 from Těšovice, 19:25 from the terminal, is 10. As 215 the real 12:00 from Chodov is 30 minutes from a departure and the 16:15 is 15.',
  'the real minutes, every 480 with four times each way, 2 buses instead of 1.'],
 ['214', 'Typed every 80. The real 18:25 from Sokolov to Královské Poříčí is 35 minutes from a departure and the 14:50 is 20; the 18:35 from Královské Poříčí is 17 and the 13:00 from Chodov is 10.',
  'the real minutes, every 480, 3 buses instead of 2.'],
 ['216', 'Typed every 60 on each road. To Vřesová the real 16:10 from Chodov is 25 minutes from a departure and the 12:00, 13:00 and 17:30 are 15, and from there the 16:23 is 18; to Vintířov the 13:30, 14:20 and 18:20 are 25 and the 14:15 and 16:35 are 20; from Vintířov, velkolom Jiří the 16:45 is 30, the 13:40 is 25, the 18:35 is 20 and the 14:30 is 15; to Nová Role the 12:45 and the 18:45 are 20, and from there the 13:15 is 30 and the 19:10 is 25.',
  'the real minutes, every 480 with eight times each way, 3 buses instead of 1 to Vřesová alone.'],
 ['218', 'Typed every 60. From Sokolov the real 14:20, 15:10 and 17:20 are 25 minutes from a departure and the 12:25 and 16:25 are 20; from Horní Slavkov the 17:49 is 16, the 15:50 is 15 and the 18:15 is 10. As 221 the 16:25 from Krásno is 30 minutes from a departure, the 12:58 and the 16:58 from Horní Slavkov are 20 and the 15:30 and the 17:30 from Bečov are 15.',
  'the real minutes, every 480 with eight times each way, 4 buses between Sokolov and Horní Slavkov alone, where 2 run all the way to Bečov here.'],
 ['219', 'Typed every 60. From Horní Slavkov the real 14:30 and 17:30 are 20 minutes from a departure; from Karlovy Vary the 18:20 is 30, the 17:10 is 20 and the 16:00 is 10.',
  'the real minutes, every 480 with six times each way, 3 buses instead of 2.'],
 ['221', 'Ležnice typed every 90. From Horní Slavkov the real 15:20 and 16:00 are 20 minutes from a departure and the 14:25 is 15; from Ležnice the 15:33 and the 16:07 are 17 and the 14:35 is 15.',
  'the real minutes, every 480 with four times each way, also 1 bus.'],
 ['304', 'Typed every 60. From Karlovy Vary the real 13:50 and 18:00 are 25 minutes from a departure and the 15:40 is 15; from Sokolov the 14:40 is 25 and the 12:55 and 13:35 are 20. The four fast buses are left out.',
  'the real minutes, every 480 with seven times each way and the fast buses in it, 3 buses instead of 2.'],
 ['485001', 'Typed every 30, in turn on two roads. From Březová the real 18:50 is 15 minutes from a departure and the 13:52 is 13. Back by Vítězná II the 17:34 from the terminal is 15 minutes from one. Back by Dolní Rychnov, BS eight buses run for nine real ones; the real 14:06 from the terminal is 20 minutes from one, the 15:04 and the 19:04 are 22. In by Dolní Rychnov, pošta the 12:40 and the 14:40 from Březová are 25 minutes from one.',
  'one line every 30 by zbrojnice and pošta both ways, also 2 buses, but then Vítězná II has no bus to Dolní Rychnov and Březová.'],
 ['485002', 'Typed every 60. The real 14:20 from Lomnice is 25 minutes from a departure and the 13:40 from sídliště Michal, 13:53 from the terminal, is 23.',
  'the real minutes, every 480 with seven times each way, 2 buses instead of 1.'],
 ['485003', 'Between Závodu míru and the terminal no real bus is more than 10 minutes from a departure. To u kláštera the 15:30 from sídliště Michal is 37 minutes from one and the 15:50 back 28. To Tisová the 14:36 from Závodu míru is 32 minutes from one and the 13:43 from Stará ovčárna is 37. The 15:08 from Tisová to Hrušková is 53.',
  'the real minutes on these two branches, every 480 with four times each way, 5 buses instead of 2.'],
 ['485033', 'Typed every 60. As 33 the real 13:00 and 14:00 are 30 minutes from a departure, the 15:05 is 25 and the 16:12 is 18; as 6 the 14:20 is 25 and the 15:00, 16:30 and 17:00 are 15.',
  'each line on its own at the real minutes, every 480 with seven times, 2 buses instead of 1.'],
]
EXC = {}
UNMOD = {}
STATE = [['in', 'Timetable of January 2027', 'Every line is typed by the timetable of Tuesday 12 January 2027. No line of this page runs by a closure or detour timetable.'],
         ['in', 'Works in Loket', 'Until 5 November 2027 one lane is open in Loket, with traffic lights. The timetables do not change for it, and nothing is typed for it.'],
         ['in', 'Sokolov, Terminál', 'The town buses really use two stops side by side, Terminál and u Terminálu. Here they are one stop, Sokolov, Terminál.'],
         ['out', 'Stops with a bus only in the morning', 'Horní Slavkov, věznice and Cheza (219, 5:39 to 6:12) and Dolní Rychnov, VISHAY (town line 3, 5:44).']]

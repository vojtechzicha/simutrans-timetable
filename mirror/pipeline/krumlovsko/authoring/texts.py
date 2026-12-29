"""The texts of the page, read by set_lines.py: TEXT {line: (note, [why of each Simutrans line])}, CHECKS, EXC, UNMOD, STATE.
Short, plain English; every number is checked against data/derived/schedule.json and the trips of Tue 12 Jan 2027."""
TEXT = {
'500': ('České Budějovice – Kamenný Újezd – Dolní Třebonín – Český Krumlov every 30 minutes, on the real minutes. '
  'Simplified: every bus runs to and from Plešivec, sídliště. From 12:00 to 20:00 really eight of 14 run there and eight of 13 start there, the others turn at the bus station of Český Krumlov. '
  'The 12:10 from České Budějovice and the 12:20 and the 19:50 from Český Krumlov are 15 minutes from a departure. 540 leaves České Budějovice five minutes after 500, as in reality.',
  ['Every 30, 4 buses: České Budějovice :25 and :55 – Český Krumlov, bus station :10 and :40 – Plešivec, sídliště, 50 minutes; Plešivec, sídliště :25 and :55 – Český Krumlov, bus station :35 and :05 – České Budějovice, 56 minutes.']),
'530': ('České Budějovice – Český Krumlov – Větřní once an hour, on the real minutes, by the fast road without stops between Antala Staška and Dolní Třebonín, rozcestí Věncova Hora. '
  'Simplified: every bus runs to and from Větřní, točna; really five of eight do each way, the others turn at the stop Větřní. The 19:53 from točna is half an hour from a departure.',
  ['Every 60, 3 buses: České Budějovice :39 – Český Krumlov, bus station :23 – Větřní, točna, 59 minutes; Větřní, točna :23 – Český Krumlov, bus station :48 – České Budějovice, 62 minutes. The bus stands 45 minutes at Větřní.']),
'535': ('České Budějovice – Český Krumlov – Kájov – Hořice na Šumavě – Černá v Pošumaví – Horní Planá once an hour, by the fast road without stops between Antala Staška and Dolní Třebonín, rozcestí Věncova Hora. '
  'Simplified: every bus runs the whole way. From 12:00 to 20:00 really seven buses run each way between České Budějovice and Český Krumlov, and beyond Český Krumlov six run to Horní Planá and four back. '
  'Every bus to České Budějovice calls at Boršov, průmyslová zóna; really only the 14:20 from Český Krumlov does, in the same running time. In odd hours 555 leaves Horní Planá three minutes after 535.',
  ['Every 60, 3 buses: České Budějovice :05 – Český Krumlov, bus station :47 – Černá :20 – Horní Planá, 85 minutes; Horní Planá :37 – Černá :47 – Český Krumlov, bus station :26 – České Budějovice, 86 minutes.']),
'540': ('České Budějovice – Kamenný Újezd – Velešín – Kaplice once an hour, on the real minutes from České Budějovice and a minute later than most real ones from Kaplice, and every two hours one more bus to Velešín. '
  'Simplified: from 12:00 to 20:00 really 12 buses run from České Budějovice to Velešín, nine of them on to Kaplice, and nine come back from Velešín, eight of them from Kaplice; three buses go home. '
  'The 15:00 to Kaplice and the 17:00 to Velešín have no departure of their own, a bus leaves half an hour before and after them. The 16:03 from Kaplice runs at 16:31, and from Velešín at 16:35 (really 16:23). '
  'Every bus to Kaplice calls at Boršov, průmyslová zóna, really only the 14:30. From Kaplice the 12:30 really calls there for the change of shifts (13:14); here the buses that start at Velešín do, the first one at 12:54. '
  'The 12:00 and the 18:00 from České Budějovice and the 12:35 and the 18:35 from Velešín have no real bus.',
  ['Every 60, 2 buses: Kaplice :31 – Velešín :56 – České Budějovice, 57 minutes; České Budějovice :30 – Velešín :05 – Kaplice, 59 minutes. The bus has two minutes at each end.',
   'Every 120, 1 bus: České Budějovice :00 in even hours – Velešín, 32 minutes; Velešín :35 in even hours – Boršov, průmyslová zóna – České Budějovice, 34 minutes.']),
'503': ('Český Krumlov – Rájov – Mojné – Velešín, two buses each way at the real minutes, and three rounds from Velešín with a second bus: two by Mojné to Zlatá Koruna and back by Chlumec, Záluží and Prostřední Svince, and one by Prostřední Svince to Horní Třebonín and back by Mojné. '
  'Simplified: both buses from Český Krumlov call at Tovární točna, really only the 14:10. The other way, from Velešín to Zlatá Koruna, a bus really goes by Chlumec and Záluží only in the morning (7:05).',
  ['Every 480, 1 bus: Český Krumlov 14:10 and 16:10 – Tovární točna – Mojné – Velešín, 34 minutes; Velešín 12:05 and 15:35 – Mojné – Český Krumlov, 29 minutes.',
   'Every 480, 1 bus on three rows: Velešín 13:05 and 14:05 – Mojné – Zlatá Koruna – Chlumec – Prostřední Svince – Velešín, 47 minutes each; Velešín 17:31 – Prostřední Svince – Horní Třebonín – Mojné – Velešín, 22 minutes.']),
'504': ('Český Krumlov – Mirkovice – Velešín once an hour with one bus, on the real minutes, in turn by Žaltice and by Zubčice, as in reality. '
  'Simplified: the buses by Žaltice start and end at the stop Chvalšinská, the ones by Zubčice at the bus station. Really the 13:43 and the 14:43 from the bus station start at Chvalšinská five minutes earlier, and the 13:10 and the 14:10 from Velešín go on there. '
  'Every bus back by Zubčice calls at Mirkovice, náves, in the afternoon really only the 15:10. The 19:43 from Český Krumlov and the 12:10 and the 19:10 from Velešín have no real bus. '
  '510 follows 504 from Mirkovice to Český Krumlov after three to six minutes, as in reality.',
  ['Every 120, 1 bus on four rows: Chvalšinská :38 in even hours – bus station :43 – Žaltice – Velešín, 25 minutes; Velešín :10 in odd hours – Zubčice – bus station, 27 minutes; bus station :43 in odd hours – Zubčice – Velešín, 23 minutes; Velešín :10 in even hours – Žaltice – bus station :30 – Chvalšinská, 25 minutes.']),
'510': ('Český Krumlov – Kaplice – Malonty once an hour, on the real minutes. Every second bus runs on at Malonty as 551 with its passengers, the round by Bukovsko, Meziříčí and Bělá, and then back to Český Krumlov as 510. '
  'Simplified: the first round really starts at Kaplice at 12:20 and at Malonty at 12:37 and ends at Kaplice at 13:25; here it starts at Český Krumlov at 12:23 and at Malonty at 13:17. '
  'By the village of Střítež four buses run each way, really two from Český Krumlov (12:23 and 18:23) and three back; so by Střítež, Rejty, rozcestí only four run towards Kaplice, really five. Mostky has two roads: by samoty four buses run to Kaplice, really six; by the village and Dobechov also four, really only the 14:42 from Malonty. '
  'The 12:23 from Český Krumlov really goes by Dobechov (13:10), here the next bus there is at 14:07. The round at 19:17, the 19:23 from Český Krumlov and the 18:42 from Malonty have no real bus.',
  ['Every 120, 3 buses on five rows: Český Krumlov :23 in even hours – Střítež – Kaplice :01 – Mostky, samoty – Malonty, 54 minutes; on as 551 at :17 – Bukovsko – Meziříčí – Bělá – Malonty, 26 minutes; on as 510 at :43 – Mostky, samoty – Kaplice :03 – Český Krumlov, 52 minutes; '
   'Český Krumlov :23 in odd hours – Kaplice :58 – Dobechov – Malonty, 54 minutes; Malonty :42 in even hours – Dobechov – Kaplice :02 – Střítež – Český Krumlov, 56 minutes.']),
'551': ('The round from Malonty by Bukovsko, Meziříčí and Bělá. All buses are on card 510: from Český Krumlov they run on at Malonty as 551 with their passengers.', []),
'512': ('Český Krumlov – Přídolí – Práčov every two hours, on the real minutes; only the 13:05 from Práčov leaves at 13:10. '
  'Simplified: every bus starts and ends at the stop Chvalšinská. Really the 12:50 and the 14:50 from the bus station start there, and a bus goes on there only in the morning (7:15). The 18:50 from the bus station and the 19:10 from Práčov have no real bus.',
  ['Every 120, 1 bus: Chvalšinská :45 in even hours – bus station :50 – Přídolí – Práčov, 20 minutes; Práčov :10 in odd hours – bus station :24 – Chvalšinská, 19 minutes.']),
'515': ('Český Krumlov – Větřní, závod – Rožmberk nad Vltavou – Vyšší Brod every two hours, four buses each way at the real minutes. '
  'The 14:28 from the bus station really starts at the stop Chvalšinská at 14:15; here people from there change at the bus station.',
  ['Every 120, 2 buses: Český Krumlov :28 in even hours – Rožmberk nad Vltavou :05 – Vyšší Brod, railway station, 52 minutes; Vyšší Brod, railway station :40 in even hours back, 56 minutes.']),
'516': ('Český Krumlov – Větřní – Bohdalovice – Slavkov, two buses each way at the real minutes. The 16:51 from Slavkov really runs past the village of Bohdalovice; here it calls there and is at Český Krumlov at 17:20, six minutes later.',
  ['Every 480, 1 bus: Český Krumlov 13:50 and 15:50 – Větřní, točna – Bohdalovice – Slavkov, 29 minutes; Slavkov 14:45 and 16:51 back, 29 minutes.']),
'518': ('Český Krumlov – Větřní – Světlík – Frymburk – Lipno nad Vltavou – Loučovice every two hours, on the real minutes. '
  'Simplified: every bus runs from and to Tovární točna by the railway station of Český Krumlov, as the real 14:30 from there and the 12:20 from Loučovice do; the others turn at the bus station. '
  'The 13:00 from the bus station leaves at 12:50 and the 12:20 from Loučovice at 12:50. The 18:50 from Loučovice has no real bus.',
  ['Every 120, 2 buses: Tovární točna :30 in even hours – bus station :50 – Frymburk :28 – Loučovice, 75 minutes; Loučovice :50 in even hours – Frymburk :09 – bus station :44 – Tovární točna, 69 minutes.']),
'519': ('Český Krumlov – Chvalšiny – Boletice – Polná na Šumavě – Květušín, the afternoon round at the real minutes. The other real round is in the morning (6:17 from Český Krumlov). Boletice, Polná and Květušín have no other bus.',
  ['Every 480, 1 bus: Český Krumlov 14:50 – Chvalšiny – Květušín, 34 minutes; Květušín 15:35 back, 30 minutes.']),
'520': ('Český Krumlov – Chvalšiny – Ktiš, three buses each way at the real minutes. The 19:50 from Český Krumlov is the real 11:50.',
  ['Every 480, 1 bus: Český Krumlov 14:40, 16:10 and 19:50 – Chvalšiny – Ktiš, 30 minutes; Ktiš 13:15, 15:15 and 17:20 back, 30 minutes.']),
'522': ('Český Krumlov – Kájov – Chvalšiny – Brloh – Nová Ves with one bus, at the real minutes; the 16:50 from Český Krumlov leaves at 16:56 and the 17:41 from Nová Ves at 17:44. A second bus runs from Tovární točna at the real 14:08 by the village of Borová, and back by Borová. '
  'Simplified: every bus back stops at České Chalupy, Jaronín, Sedm Chalup and Stržíšek, really only the 12:25. The 12:25 really goes on to Tovární točna (13:24), here it ends at the bus station. '
  'The 15:15 from Nová Ves has no real bus: by Borová towards Český Krumlov a bus really runs only in the morning (6:52 from Nová Ves).',
  ['Every 480, 1 bus: Český Krumlov 13:15, 15:15, 16:56 and 18:45 – Chvalšiny – Brloh – Nová Ves, 46 minutes; Nová Ves 12:25, 14:21, 16:06 and 17:44 back, 48 minutes.',
   'Every 480, 1 bus: Tovární točna 14:08 – bus station 14:20 – Chvalšiny – Borová – Brloh – Nová Ves, 63 minutes; Nová Ves 15:15 – Borová – bus station – Tovární točna, 62 minutes.']),
'525': ('Český Krumlov – Zlatá Koruna – Křemže – Brloh, four buses each way at the real minutes, and a short bus between Křemže and Holubov. '
  'Simplified: every bus calls at Tovární točna, as the real 14:20 from Český Krumlov and the 12:40 from Brloh do, and every bus back goes by the village of Holubov, as the real 14:40 and 17:50 do. So the 15:50 from Brloh takes 73 minutes, really 59. '
  'The 15:23 from Holubov is the real 7:23. From Český Krumlov a bus really goes by the village of Holubov only in the morning (7:23 and 9:23).',
  ['Every 480, 2 buses: Český Krumlov 13:00, 14:20, 16:00 and 18:30 – Tovární točna – Zlatá Koruna – Křemže – Brloh, 61 minutes; Brloh 12:40, 14:40, 15:50 and 17:50 – Křemže – Holubov – Zlatá Koruna – Tovární točna – Český Krumlov, 73 minutes.',
   'Every 480, 1 bus: Křemže, Chlum, rozcestí at 14:10 – Křemže – Holubov, 18 minutes; Holubov 15:23 back, 19 minutes.']),
'542': ('Kaplice – Besednice – Soběnov with one bus, at the real minutes. Simplified: every bus runs the whole way. The real 14:25 from Kaplice ends at Besednice and the bus back starts there at 15:33; '
  'the last bus really runs from Soběnov at 16:48 straight to Kaplice, here at 16:50 back by Besednice.',
  ['Every 480, 1 bus: Kaplice 13:00, 14:25 and 16:25 – Besednice – Soběnov, 23 minutes; Soběnov 13:30, 15:28 and 16:50 – Besednice – Kaplice, 24 minutes.']),
'546': ('Kaplice – Dolní Dvořiště – Rychnov nad Malší – Tichá, four buses each way at the real minutes. '
  'Simplified: every bus runs the whole way. The real 18:35 from Kaplice ends at Rychnov and goes back from there at 19:02, here at 19:17, and the 17:10 from Tichá ends at Rychnov. The 12:02 from Rychnov to Kaplice is left out; the buses from there leave at 11:17 and 14:02.',
  ['Every 480, 1 bus: Kaplice 12:45, 14:57, 16:35 and 18:35 – Dolní Dvořiště – Rychnov – Tichá, 33 minutes; Tichá 13:55, 15:55, 17:10 and 19:10 back, 30 minutes.']),
'548': ('Kaplice – Dolní Dvořiště – Horní Dvořiště – Vyšší Brod – Loučovice, at the real minutes or at most 12 minutes from them. '
  'Simplified: every bus goes by Český Heršlák and by the stops Hauser and ENGEL in Kaplice, as the real 14:20 from Kaplice and the 12:30 from Loučovice do; the others are three to seven minutes faster. The 19:10 from Loučovice stands for the real 11:00.',
  ['Every 480, 2 buses: Kaplice 13:05, 14:20, 16:05, 18:07 and 19:40 – Horní Dvořiště – Vyšší Brod – Loučovice, 60 minutes; Loučovice 12:42, 15:00, 17:05, 18:38 and 19:10 back, 60 minutes.']),
'549': ('Kaplice – Omlenice – Bujanov – Rožmitál na Šumavě once an hour with one bus, on the real minutes. '
  'Simplified: from 12:00 to 20:00 really five buses run from Kaplice, the last one at 16:45 (here 16:30), and four back, the last one at 16:00. Every bus back goes by the village of Hněvanov, really the 12:55 and the 14:55; the 14:00 and the 16:00 leave five minutes earlier. From Kaplice a bus really goes by Hněvanov only in the morning (6:50).',
  ['Every 60, 1 bus: Kaplice :30 – Omlenice – Rožmitál, 22 minutes; Rožmitál :55 – Hněvanov – Omlenice – Kaplice, 27 minutes.']),
'553': ('Vyšší Brod – Malšín – Rožmberk nad Vltavou, two buses each way at the real minutes. Only the buses from Vyšší Brod go by Dolní Jílovice and Kyselov, as in reality; the other way a bus stops there only in the morning.',
  ['Every 480, 1 bus: Vyšší Brod 12:25 and 15:17 – Kyselov – Malšín, Ostrov – Rožmberk nad Vltavou, 30 minutes; Rožmberk nad Vltavou 13:10 and 15:49 back, 24 minutes.']),
'554': ('Vyšší Brod – Studánky – Dolní Drkolná every two hours. All buses are on card 555: at Vyšší Brod, náměstí the bus from Horní Planá runs on as 554 with its passengers.', []),
'555': ('Vyšší Brod – Loučovice – Lipno nad Vltavou – Frymburk – Černá v Pošumaví – Horní Planá every two hours, on the real minutes; only the 17:35 from Horní Planá leaves at 17:40. '
  'At Vyšší Brod, náměstí the bus from Horní Planá runs on as 554 to Dolní Drkolná with its passengers, then goes back to Horní Planá as 555; apart the two lines would need three buses. '
  'Simplified: every bus to Horní Planá goes by the village of Muckov, really only the 11:35 and the 13:35, the others are ten minutes faster. The other way Muckov really has a bus only in the morning (6:54). '
  'The 13:40 and the 17:35 from Horní Planá really go on from náměstí to the railway station of Vyšší Brod. The 19:35 and the 18:35 (554) from Vyšší Brod and the 19:40 from Horní Planá have no real bus.',
  ['Every 120, 2 buses on four rows: Vyšší Brod :35 in odd hours – Frymburk :01 – Muckov – Černá :26 – Horní Planá, 61 minutes; Horní Planá :40 in odd hours – Frymburk :05 – Vyšší Brod, 49 minutes; '
   'on as 554 at :35 in even hours – Dolní Drkolná, 9 minutes; Dolní Drkolná :45 in even hours back, 9 minutes. The bus turns in a minute at Dolní Drkolná, as the real one does.']),
'557': ('Frymburk – Lipno nad Vltavou – Přední Výtoň, two buses each way at the real minutes. From Přední Výtoň the bus runs on in a round by Frýdava, Svatý Tomáš, Pasečná and Spáleniště, as the real one does at 16:07. The round at 14:07 has no real bus.',
  ['Every 480, 1 bus: Přední Výtoň, náves 13:20 and 15:03 – Lipno – Frymburk, 21 minutes; Frymburk 13:45 and 15:45 – Lipno – Přední Výtoň, náves 14:07 and 16:07 – Svatý Tomáš – Přední Výtoň, náves, 65 minutes.']),
'559': ('Černá v Pošumaví, Dolní Vltavice – Černá – Horní Planá – Nová Pec every two hours, on the real minutes, and a second bus for the two afternoon rounds from Horní Planá to Hodňov at the real minutes; they really run on school days. '
  'Simplified: the real 13:23 from Horní Planá to Nová Pec leaves at 13:08 and comes from Dolní Vltavice, where no real bus leaves at 12:45. The 16:45 from Dolní Vltavice really ends at Horní Planá. The 18:45 from Dolní Vltavice and the 17:55 and the 19:55 from Nová Pec have no real bus.',
  ['Every 120, 1 bus: Dolní Vltavice :45 in even hours – Černá :53 – Horní Planá :08 – Nová Pec, 38 minutes; Nová Pec :55 in odd hours – Horní Planá :10 – Černá – Dolní Vltavice, 43 minutes.',
   'Every 480, 1 bus on one row: Horní Planá 13:25 and 15:10 – Hodňov – Horní Planá, 12 minutes.']),
'335075': ('Spolí – Plešivec – bus station – railway station – U Supermarketu once an hour, on the real minutes of the morning and the evening. Around the change of shifts a second bus runs on to Tovární točna, two buses each way at the real minutes. '
  'Simplified: really one bus runs both, so from 12:00 to 16:00 the hourly buses (Spolí :25, U Supermarketu :53) have no real bus. '
  'The 13:15 and the 13:45 from the bus station to Tovární točna have no departure of their own: a bus is there at 13:20, and at 13:50 one is at U Supermarketu, the next stop. Of the two real buses at 14:10 from Tovární točna one is typed; the one to Spolí really goes by the stop Chvalšinská, here by the railway station.',
  ['Every 60, 1 bus: Spolí, Kemp :25 – bus station :37 – U Supermarketu, 25 minutes; U Supermarketu :53 – bus station :04 – Spolí, Kemp, 25 minutes.',
   'Every 480, 1 bus: Spolí, Kemp 12:50 and 15:06 – bus station – Chvalšinská – Tovární točna, 30 minutes; Tovární točna 14:10 and 15:40 – bus station – Spolí, Kemp, 26 minutes.']),
'335076': ('Bus station – Špičák – railway station – Vyšný, osada once an hour with one bus, on the real minutes from the bus station; from Vyšný the real buses leave two minutes earlier. '
  'Simplified: at 14:00 and 15:00 there is really no bus, but one at 14:27. The 19:16 from Vyšný really ends at the railway station.',
  ['Every 60, 1 bus: bus station :00 – Vyšný, osada, 16 minutes; Vyšný, osada :18 back, 14 minutes.']),
'336550': ('The town round of Kaplice by the school, Omlenická, PENNY Market and sídliště 9. května, twice in the afternoon at the real minutes. In the morning two of the three real buses run the other way round.',
  ['Every 480, 1 bus on one row: Kaplice, bus station 14:15 and 16:00 – sídliště 9. května – bus station, 23 minutes.']),
}
CHECKS = [
 ['510', 'The real round of 551 at 12:37 from Malonty is typed at 13:17, and the 13:05 from Malonty to Kaplice at 12:42 and 13:43.',
  'a line of its own Kaplice 12:20 – Malonty – the round as 551 – Kaplice, every 480, 1 bus more.'],
 ['518', 'The real 12:20 from Loučovice leaves at 12:50 and is at Tovární točna at 13:59 instead of 13:32.',
  'a line of its own for it, every 480, 1 bus more.'],
 ['530', 'Every bus runs to and from Větřní, točna. The bus stands 45 minutes there.',
  'every bus only to the stop Větřní, five minutes shorter each way, 2 buses instead of 3; then the buses leave there eight minutes later than the real ones, and točna has only 516 and 518.'],
 ['535', 'Every bus runs to Horní Planá, eight each way from 12:00 to 20:00; really six run there and four back.',
  'every second bus only to Český Krumlov, 3 buses too; then four run each way beyond Český Krumlov, two fewer than really towards Horní Planá.'],
 ['540', 'Boršov, průmyslová zóna has no direct bus from Kaplice; the real 12:30 is there at 13:14. Here a bus from Velešín is there at 12:54.',
  'every bus from Kaplice by the zone, two minutes longer, 2 buses too; then the bus has only a minute at each end.'],
 ['546', 'The real 12:02 from Rychnov to Kaplice is 45 minutes from a departure.',
  'every 120, 1 bus too; then that bus is typed, but the 19:02 from Rychnov is an hour from a departure.'],
 ['549', 'Typed every 60, eight buses each way; really five run out and four back, the last one out at 16:45.',
  'the real minutes, every 480 with five times each way, 1 bus too; then the last bus back has no real one.'],
 ['557', 'Typed by the regular timetable, and 555 too. Until 23 April 2027 a detour timetable is valid at Lipno nad Vltavou: the 13:45 and the 15:45 from Frymburk and the 16:07 round leave five minutes later. The afternoon buses of 555 are the same in both.',
  'the detour timetable until then, 1 bus too.'],
 ['335075', 'The real 13:45 from the bus station to Tovární točna has no departure of its own.',
  'every hourly bus on to Tovární točna; one bus is enough for that, with two minutes at each end, and a second one is needed only while the line for the shifts stays. Then U Supermarketu is served only towards the town.'],
 ['335076', 'Typed every 60. The real 14:27 from the bus station is 27 minutes from a departure and the 14:49 back 29.',
  'the real minutes, every 480 with seven times each way, 1 bus too.'],
]
EXC = {}
UNMOD = {}
STATE = [['in', 'Timetable of January 2027', 'Every line is typed by the timetable of Tuesday 12 January 2027.'],
         ['out', 'A stop with a bus only in the morning', 'Kaplice, Školní (542, 7:42).'],
         ['out', 'A line that runs only at weekends', '162 Trhové Sviny – Velešín – Český Krumlov runs only on Saturdays, Sundays and holidays.'],
         ['out', 'Lines of other pages', '560, 605 and 608, which stop at Křemže, Brloh, Nová Ves, Ktiš, Želnava and Nová Pec, are on Prachaticko; 115, 116, 160, 163, 168, 169, 175 and 561, which stop at Včelná, Velešín, Besednice, Soběnov, Kaplice, Benešov nad Černou, Pohorská Ves and Křemže, are on Českobudějovicko.']]

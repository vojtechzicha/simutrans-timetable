"""The texts of the page, read by set_lines.py: TEXT {line: (note, [why of each Simutrans line])}, CHECKS, EXC, UNMOD, STATE.
Short, plain English; every number is checked against data/derived/schedule.json and the trips of Tue 12 Jan 2027."""
TEXT = {
'325001': ('Bus 1 Haklovy Dvory – Výstaviště – Nádraží – Vráto – Rudolfov every 15 minutes, as from 13:00 to 17:00, by turns to Rudolfov, kostel and to Na Americe; later every 30. '
  'Every sixth bus to Na Americe goes on to Hlincová Hora, as the real 13:49 and 16:49 do. That is every three hours, so the line to Na Americe has five departures in three hours and the line to Hlincová Hora the sixth. '
  'Every bus goes by Vráto; really about one in four goes straight to Rudolfov. '
  'Left out are short runs: from Nádraží 13:01 and 14:16 to Haklovy Dvory and 13:15 to kostel, to Nádraží 17:04 from Haklovy Dvory, 17:03 and 17:33 from kostel and 19:47 from Na Americe. Eleven more go before 9:00 and two after 23:00.',
  ['Every 30, 4 buses: Haklovy Dvory :04 and :34, 41 minutes; Rudolfov, kostel :02 and :32 back, 39 minutes.',
   'Every 180 with five departures, 4 buses: Haklovy Dvory 14:19, 14:49, 15:19, 15:49 and 16:19, 40 minutes; Rudolfov, Na Americe 14:16, 15:16, 15:46, 16:16 and 16:46 back, 40 minutes.',
   'Every 180, 1 bus: Haklovy Dvory 13:49 and 16:49, 44 minutes; Hlincová Hora, Východní 14:42 and 17:42 back, 44 minutes.']),
'325002': ('Trolleybus 2 Rožnov or Papírenská – Poliklinika Jih – Senovážné náměstí – Družba - IGY – Nemanice – Borek. Two lines share the road, Papírenská – Borek and Centrum Rožnov – Nemanice, each every 20 minutes, as the real ones run from about 13:45 to 15:20. '
  'Together they run every 10 minutes, as from 13:30 to 16:45; before 12:45 and after 17:15 the real ones run every 15 or less often. '
  'At other times the ends change: from 15:22 to 16:22 the ones from Papírenská end at Nemanice. Between Centrum Rožnov and Borek run the 15:29, 16:09, 17:09 and 17:38, and back the 12:29, 13:09, 13:29 and 16:09.',
  ['Every 20, 4 trolleybuses: Papírenská - točna :02, :22 and :42, 30 minutes; Borek, Točna :19, :39 and :59 back, 29 minutes.',
   'Every 20, 4 trolleybuses: Centrum Rožnov :09, :29 and :49, 28 minutes; Nemanice :14, :34 and :54 back, 27 minutes.']),
'325003': ('Trolleybus 3 Máj – Vysokoškolské koleje – Poliklinika Sever – Nádraží, the busiest line of the town. Every 6 minutes, as from 14:00 to 15:50. The hour before and from then until 18:20 the real one runs every 7 to 8 minutes, at midday every 10.',
  ['Every 6, 7 trolleybuses: Máj - Antonína Barcala :00, 19 minutes; Nádraží :02 back, 20 minutes. At Nádraží the trolleybus leaves a minute after it comes, as the timetable has it until the late evening; with two minutes there the line would need an eighth.']),
'325005': ('Trolleybus 5 Rožnov – Poliklinika Jih – Nádraží – Družba - IGY – Vltava střed – Máj every 10 minutes, as from 13:15 to 17:05 from Rožnov and from 12:31 to 16:21 from Máj; at midday and later every 15.',
  ['Every 10, 9 trolleybuses: Rožnov - točna :05, 39 minutes; Máj - Antonína Barcala :01 back, 36 minutes.']),
'325006': ('Bus 6 Dobrá Voda – Nádraží – Poliklinika Sever – Družba - IGY – Kněžské Dvory every 15 minutes, as from 13:30 to 17:00, every second one on to Hrdějovice; at midday every 30. '
  'It is typed as it runs while Nemanická street is closed, into 2028: by Kněžskodvorská, and the short buses end at Kněžské Dvory - sokolovna. '
  'The real buses to Hrdějovice leave Dobrá Voda at 14:22, 14:37, 15:22, 15:37, 16:07, 16:37 and 17:07, here at :07 and :37. '
  'Left out are short runs: from Nádraží 13:04 and 13:12 to Kněžské Dvory, 13:25 to Dobrá Voda and 13:35 to Hrdějovice, to Nádraží 14:13, 16:58 and 17:43 from Kněžské Dvory and 17:20 and 19:43 from Dobrá Voda. Ten more go before 8:10 and seven after 21:20.',
  ['Every 30, 4 buses: Hrdějovice, Točna :13 and :43, 41 minutes; Dobrá Voda, Točna :07 and :37 back, 40 minutes.',
   'Every 30, 3 buses: Kněžské Dvory - sokolovna :03 and :33, 36 minutes; Dobrá Voda, Točna :22 and :52 back, 34 minutes.']),
'325007': ('Bus 7 Máj – Výstaviště – Poliklinika Jih – Rožnov – Včelná – Boršov nad Vltavou every 15 minutes, as from 14:11 to 16:56 from Máj; at midday and later about every 30. Of eight buses five go to Boršov and three end at Včelná, Točna, as from 15:00 to 17:00. '
  'Left out are two short runs, 14:14 from Centrum Rožnov to Máj and 14:11 from Poliklinika Jih to Včelná, Točna. In the morning and late evening a few more run from or to Centrum Rožnov, and the 6:59 from Březí goes round by Včelná, Točna.',
  ['Every 120 with five departures, 4 buses: Máj - Antonína Barcala 14:11, 14:41, 14:56, 15:26 and 15:41, 33 minutes; Boršov nad Vltavou, Březí 14:16, 14:46, 15:16, 15:31 and 16:01 back, 35 minutes. The bus has 2 minutes to turn at Březí, as really.',
   'Every 120 with three departures, 2 buses: Máj - Antonína Barcala 14:26, 15:11 and 15:56, 29 minutes; Včelná, Točna 14:36, 15:06 and 15:51 back, 30 minutes.']),
'325008': ('Trolleybus 8 Nemanice – Strakonická - obchodní zóna – Vltava střed – Čtyři Dvory – Máj once an hour with one trolleybus, as from 14:00 to 18:00. The real one runs only from 4:54 to 8:23 and from 13:23 to 17:41. The 13:23 from Nemanice is 14 minutes from a departure. Čtyři Dvory and Větrná have no other town line.',
  ['Every 60, 1 trolleybus: Nemanice :37, 21 minutes; Máj - Antonína Barcala :06 back, 21 minutes.']),
'325009': ('Trolleybus 9 Suché Vrbné – Nádraží – Družba - IGY – Vltava střed – Globus – České Vrbné every 10 minutes, as from 13:27 to 16:47 from Suché Vrbné and from 12:36 to 16:16 from České Vrbné; at midday and later every 15. The 18:22 and the 19:47 from České Vrbné end at Strakonická - obchodní zóna, and a few until 6:30 run only from or to Vltava.',
  ['Every 10, 8 trolleybuses: Suché Vrbné :07, 31 minutes; České Vrbné :06 back, 31 minutes.']),
'325010': ('Bus 10 Kaliště – Dobrá Voda – Nádraží – Poliklinika Jih – Roudné – Vidov every 24 minutes. The real one leaves Kaliště every 24 to 29 minutes from 13:52 to 16:55; from 15:00 to 17:00 five buses run each way. '
  'Towards Vidov every bus goes by Roudné, U Stadionu, as the real 15:12 and 16:29 from Kaliště do. On the way back none does; the real 15:54 and 18:53 from Vidov stop there. '
  'Some real buses run only a part of the road: from Kaliště to Roudné (15:36 and 16:29) or Na Děkanských polích (17:22 and 19:44), from Roudné (12:38 and 16:30, 17:22 to Nádraží), and from Nádraží (12:42 to Vidov, 14:15 to Kaliště). Thirteen more such runs go before noon and eight after 20:00. Here all run the whole way.',
  ['Every 24, 4 buses, five departures in two hours: Kaliště 15:12, 15:36, 16:00, 16:24 and 16:48, 47 minutes; Vidov, Náves 15:13, 15:37, 16:01, 16:25 and 16:49 back, 45 minutes. The bus has 2 minutes to turn at each end.']),
'325011': ('Bus 11 goes from Hodějovice by Mladé, Nádraží and Družba - IGY round Pražské sídliště and back the same way. From Nové Hodějovice every 10 minutes, about as from 13:13 to 17:03, every second bus from and to Staré Hodějovice, which has three an hour each way, as really from 14:00 to 17:00. Before 12:45 the real one runs every 15. '
  'Here each bus ends where it started; really some start at Staré Hodějovice and end at Nové Hodějovice, or the other way round. The real 13:08 and 13:58 start at Mladé - točna, the 16:33 and the 17:12 end there.',
  ['Every 20, 3 buses, one row: Nové Hodějovice - točna :13, :33 and :53, the whole round 55 minutes.',
   'Every 20, 4 buses, one row: Staré Hodějovice, Náves :00, :20 and :40, the whole round 61 minutes.']),
'325012': ('Bus 12 Máj – Švábův Hrádek – Poliklinika Sever – Nádraží – Husova kolonie on its new road of January 2027. Every 30 minutes, as from 12:51 to 16:07, by turns to Husova kolonie and on to Slévárenská; later about once an hour. '
  'In the afternoon one real bus each way runs from and to Areál VŠTE instead (14:51 from Máj, 15:33 back), early and late a few more; 14 and 18 stop there. '
  'The buses that start at Husova kolonie go by Pekárenská - U Křížku, as the real 15:07 and 16:07, the others by Žerotínova and Blahoslavova. '
  'From Máj 12 leaves in the same minute as 18, as really at 14:21, 14:51 and 15:21; they take different roads.',
  ['Every 60, 3 buses on four rows: Máj - Antonína Barcala :21 – Husova kolonie, 31 minutes; Husova kolonie :07 back, 32 minutes; Máj :51 – Slévárenská, 37 minutes; Slévárenská :33 back, 37 minutes. One round takes 180 minutes. Two separate lines would need 2 + 2.']),
'325013': ('Bus 13 Srubec – Pohůrka – Nádraží – Metropol – Papírenská every 20 minutes, about as between Srubec and Nádraží from 14:00 to 17:15. '
  'Really about one in four turns at Nádraží (13:33, 14:50, 16:05 and 18:39 from Srubec, 14:06, 14:26, 15:26 and 16:36 back); here all run to Papírenská. '
  'Every bus to Srubec ends at Na Štětkách. Really the 14:58, 16:48, 17:43 and 18:59 from Papírenská end at Točna; here Točna has only the buses to the town, 4 minutes after they leave Na Štětkách.',
  ['Every 20, 4 buses: Srubec, Na Štětkách :10, :30 and :50, 36 minutes; Papírenská - točna :13, :33 and :53 back, 34 minutes.']),
'325014': ('Bus 14 Vltava – Výstaviště – Poliklinika Sever – Nové Vráto every 30 minutes, as from 14:15 to 17:02: two buses to U SCANIE, the third to Areál VŠTE. At midday and after that the real one runs once an hour or less.',
  ['Every 90 with two departures, 2 buses: Vltava 14:45 and 15:15, 28 minutes; Nové Vráto - U SCANIE 15:32 and 16:02 back, 30 minutes.',
   'Every 90, 1 bus: Vltava 14:15 and 15:45, 29 minutes; Areál VŠTE 15:00 and 16:30 back, 32 minutes.']),
'325015': ('Trolleybus 15 České Vrbné – Globus – Šumava – Výstaviště – Poliklinika Jih – Papírenská every 15 minutes, as from 13:26 to 16:26 from České Vrbné and from 13:22 to 16:37 from Papírenská; at midday and later every 30.',
  ['Every 15, 5 trolleybuses: České Vrbné :11, :26, :41 and :56, 28 minutes; Papírenská - točna :07, :22, :37 and :52 back, 31 minutes.']),
'325016': ('Bus 16 Nádraží – Metropol – Litvínovice – Šindlovy Dvory – Mokré every 30 minutes, as from 13:10 to 16:40; at midday and later once an hour.',
  ['Every 30, 2 buses: Nádraží :10 and :40, 18 minutes; Litvínovice, Mokré, Točna :10 and :40 back, 20 minutes.']),
'325018': ('Bus 18 Máj – Vltava střed – hřbitov – Areál VŠTE – Rozcestí Hlinsko – Nádraží every 30 minutes, about as from 12:20 to 18:10. It is typed as it runs while Nemanická street is closed, into 2028. '
  'Every bus stops at Areál VŠTE, really about every second one. From Máj 18 leaves in the same minute as 12, as really at 14:21, 14:51 and 15:21; they take different roads.',
  ['Every 30, 3 buses: Máj - Antonína Barcala :21 and :51, 32 minutes; Nádraží :00 and :30 back, 33 minutes.']),
'325019': ('Bus 19 Nádraží – Metropol – Planá – Homole – Nové Homole every 30 minutes, as from 13:00 to 18:00; at midday and later once an hour. Every second one goes on to Korosecký dvůr; really three each way do in the afternoon (13:27, 14:57 and 16:57, back 13:57, 15:27 and 17:27). Until 10:00 most real buses from Nádraží leave out Planá, Náves - střed.',
  ['Every 60, 1 bus: Nádraží :27, 24 minutes; Homole, Nové Homole :00 back, 23 minutes.',
   'Every 60, 1 bus: Nádraží :57, 27 minutes; Korosecký dvůr :27 back, 26 minutes. The bus has 3 minutes to turn there, as really.']),
'325021': ('Bus 21 náměstí Přemysla Otakara II. – Nádraží – Havlíčkova kolonie every 20 minutes, as all day until 19:40. The real buses go round the square and straight back, at :00, :20 and :40; here they leave the square 2 minutes later, so they have time to turn. '
  'Typed by the regular timetable; the square is closed until 5 April 2027.',
  ['Every 20, 2 buses: the square :02, :22 and :42, 16 minutes; Havlíčkova kolonie - Aspera :04, :24 and :44 back, 16 minutes.']),
'325022': ('Bus 22 náměstí Přemysla Otakara II. – Nádraží – Metropol – Nemocnice every 20 minutes, as all day until 18:10. The real buses go round the square and straight back, at :10, :30 and :50; here they leave the square a minute later. '
  'In the evening (18:50 and from 20:00 on) the real one goes on from Nemocnice to Papírenská; back from 19:43 it starts at Papírenská and leaves out Nemocnice, as the 5:33 and the 5:51 do. 2, 13 and 15 stop at Papírenská. '
  'Typed by the regular timetable; the square is closed until 5 April 2027.',
  ['Every 20, 2 buses: the square :11, :31 and :51, 18 minutes; Nemocnice :11, :31 and :51 back, 19 minutes. The bus has a minute in the square and 2 at Nemocnice; with 2 at both ends the line would need a third bus.']),
'325023': ('Bus 23 náměstí Přemysla Otakara II. – Senovážné náměstí – Poliklinika Sever – Parkoviště Jírovcova every 10 minutes, as all day until 19:20. Typed by the regular timetable; the square is closed until 5 April 2027.',
  ['Every 10, 3 buses: the square :01, 12 minutes; Parkoviště Jírovcova :08 back, 11 minutes.']),
}
CHECKS = [
 ['Road works', '1, 6 and 18 are typed as they run during long closures: 1 with the works in Haklovy Dvory, until 30 June 2027 (only its minutes differ), 6 and 18 with Nemanická street closed, into 2028. 21, 22 and 23 are typed by the regular timetable, because náměstí Přemysla Otakara II. is closed only until 5 April 2027.',
  'when the works end: 1 leaves Haklovy Dvory 2 minutes later; the short buses of 6 end at Kněžské Dvory - točna and 6 leaves out Kněžskodvorská; 18 goes by Motor Jikov, Kněžské Dvory and Nemanická.'],
 ['1', 'Three lines with 9 buses, so that every end has its real number of buses. For the real timetable 7 are enough, because a bus can go to kostel and to Na Americe by turns. The real 17:57 from Hlincová Hora is typed at 17:42.',
  'one line on four rows, every 30: Haklovy Dvory :04 – kostel :02 – Haklovy Dvory :19 – Hlincová Hora :12, 7 buses. Hlincová Hora then has a bus of 1 every 30 minutes, really two each way in the afternoon; the regional 103 stops in the village too.'],
 ['3', 'Every 6 minutes all day, as really from 14:00 to 15:50.',
  'every 15 with two departures, Máj :00 and :07, Nádraží :05 and :12, 6 trolleybuses instead of 7. From 14:10 to 16:10 then 16 leave each way, really 19.'],
 ['6', 'To Hrdějovice at :07 and :37 from Dobrá Voda. The real 13:52, 14:22 and 15:22 are 15 minutes from a departure, and so are the 13:28 and the 16:28 from Hrdějovice. To Kněžské Dvory a bus leaves every 15 minutes.',
  'to Hrdějovice at :22 and :52, to Kněžské Dvory at :07 and :37: 8 buses instead of 7, and the real 14:37, 15:37, 16:07, 16:37 and 17:07 are then 15 minutes from a departure.'],
 ['7', 'Three of eight buses to Včelná, Točna. The real 12:56, 16:11 and 16:41 from Máj are 15 minutes from a departure there; back, the 13:36 and the 16:51 are 15 and the 12:08 and the 17:23 are 17. To and from Boršov no real bus is more than 15 minutes from a departure.',
  'every 60, to Boršov at :26, :41 and :56 from Máj and :01, :16 and :31 back, to Včelná, Točna at :11 from Máj and :51 back: also 6 buses and half the values to type, but two buses in two hours at Včelná, Točna, really three.'],
 ['9', 'The trolleybuses stand 10 minutes at Suché Vrbné and 8 at České Vrbné.',
  'from Suché Vrbné 2 minutes later, at :09: 7 trolleybuses instead of 8.'],
 ['10', 'Every 24 minutes, so the minutes change from hour to hour. From 15:00 to 17:00 every real bus is within 7 minutes of a departure.',
  'every 30, also 4 buses: four departures in two hours, really five.'],
 ['12', 'To Slévárenská once an hour, eight each way from 12:00 to 20:00, really four. The real 13:21 from Máj and the 14:03 and 17:03 from Slévárenská are 30 minutes from a departure there.',
  'every bus to Slévárenská: every 30 with two rows, also 3 buses. Slévárenská then has 16 each way.'],
 ['13', 'Every 20 minutes on the whole line. Between Nádraží and Papírenská the real one runs about twice an hour.',
  'the whole line every 60 with two departures (Srubec :10 and :30, Papírenská :33 and :53) and a second line Srubec :50 – Nádraží :26 every 60: also 4 buses, two rows more.'],
 ['14', 'Every 90 minutes in the order of the real buses from 14:15 to 17:02. Outside these hours the real 13:05 from Areál VŠTE is 25 minutes from a departure, the 17:36 from Vltava 21, the 12:31 and the 13:31 14.',
  'every bus to U SCANIE: every 30 with two rows, also 3 buses. Areál VŠTE then has only 18.'],
 ['19', 'To Korosecký dvůr once an hour, eight each way from 12:00 to 20:00, really three. The real 13:27 from Nádraží and the 13:57 back are 30 minutes from a departure.',
  'every bus to Korosecký dvůr: every 30 with two rows, also 2 buses. It then has 16 each way; the regional 560 stops there too.'],
]
EXC = {'České Budějovice, Pohůrecká, U školy': 'A school stop, only on some buses of 13 to Srubec: 7:18 and 12:58 from Papírenská, 14:06 and 15:26 from Nádraží; in the morning also the 7:22 of 13 from Srubec and the 7:08 of 10 from Vidov. These buses leave out Želivského and Pohůrka - U Křížku, where 10 and 13 stop.'}
UNMOD = {'325033': 'Night trolleybus Máj – Nádraží – Centrum Rožnov, from 0:00 to 3:39. Every stop is on another line.',
         '325039': 'Night trolleybus Vltava – Nádraží – Suché Vrbné, from 0:00 to 3:43. Every stop is on 9.'}
STATE = [['in', 'Timetable of January 2027', 'Every line is typed by the timetable of Tuesday 12 January 2027. 1, 6 and 18 run by the timetable of a long closure; 21, 22 and 23 are typed without the closure of the square.'],
         ['out', 'Line 25', 'It ended on 31 December 2026; 12 has a new road and replaces it.'],
         ['out', 'Line 40', 'Nádraží – letiště has no timetable after 31 December 2026.']]

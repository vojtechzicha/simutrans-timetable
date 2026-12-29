"""The texts of the page, read by set_lines.py: TEXT {line: (note, [why of each Simutrans line])}, CHECKS, EXC, UNMOD, STATE.
Short, plain English; every number is checked against data/derived/schedule.json and the trips of Tue 12 Jan 2027."""
TEXT = {
'395040': ('Bus 40 sídliště Nad Lužnicí střed – bus station – poliklinika – hospital, main entrance, the busiest town line. Every 10 minutes, as from 15:00 to 17:00; the real one runs every 15 minutes from noon to 14:00 and from 17:00 to 18:30, later every 45.',
  ['Every 10, 4 buses: sídliště Nad Lužnicí střed :00, 18 minutes; hospital, main entrance :09 back, 19 minutes. At the hospital the bus turns in a minute, as every real one does; with two minutes there the line would need a fifth bus.']),
'395041': ('Bus 41 Klokoty – hospital – bus station – sídliště Nad Lužnicí – Sezimovo Ústí, Kovosvit every 30 minutes, and one bus on to Planá, Svit at the shift change, at its real minutes. '
  '41, 43, 44, 46 and 47 share the road from Klokoty to Sezimovo Ústí; together eight buses an hour leave Klokoty, as really from 14:00 to 17:00. '
  'Simplified: the real 41 leaves at uneven minutes. Its trips to and from Masokombinát (13:35 from Klokoty, 14:24 and 15:39 back) are left out; a bus of 43 or 45 runs there within a minute of each. So is the 14:20 from the bus station to Klokoty. '
  'Early in the morning four buses take another road: 5:13 from Kovosvit to Chýnovská, 5:22 from there and 5:25 from Klokoty to Vožická Elektroizola, and 7:09 from Masokombinát to Údolní.',
  ['Every 30, 2 buses: Klokoty, točna :15 and :45, 24 minutes; Kovosvit :15 and :45 back, 24 minutes.',
   'Every 480, 1 bus: Klokoty, točna 14:20 – Kovosvit – Masokombinát – Planá, Svit, 33 minutes; Svit 15:03 back, 32 minutes.']),
'395042': ('Bus 42 from sídliště Nad Lužnicí střed to the factories in Sezimovo Ústí and Planá, really an early-morning line: 5:10, 5:30 and 6:00 to Masokombinát, 5:20 and 5:47 back, and one more at 13:15. '
  'Here one bus runs each way. Left out are the 7:35 and the 7:40 to school (II 9. května MŠ) and the 12:40 from Kovosvit back to the housing estate; 46 and 40 stop at these places.',
  ['Every 480, 1 bus: sídliště Nad Lužnicí střed 13:15, 10 minutes; Masokombinát točna 13:47 back, 10 minutes. The 13:47 is the real 5:47.']),
'395043': ('Bus 43 Klokoty – hospital – bus station – Sezimovo Ústí – Planá, náměstí every hour, every second one on to Strkov. Really nine buses leave Klokoty from 12:00 to 20:00 and eight come back, two each way from and to Strkov (14:00 and 15:35, back 14:42 and 16:17). '
  'The real 13:15 from Klokoty and the 14:02 from Planá go round by Planá, Chýnovská, where 41 Svit stops here.',
  ['Every 120, 1 bus: Klokoty, točna :35 in even hours, 33 minutes; Planá, náměstí :20 in odd hours back, 33 minutes.',
   'Every 120, 1 bus: Klokoty, točna :35 in odd hours, 39 minutes; Strkov :17 in even hours back, 38 minutes.']),
'395044': ('Bus 44, the quick one: it leaves out the bus station and the centre of Sezimovo Ústí and takes 19 minutes from Klokoty to Kovosvit instead of 24. Every 30 minutes, as from 14:15 to 15:40, one of two on to Masokombinát in Planá. Really it runs only in the early morning and from 13:10 to 18:15. '
  'To Masokombinát it goes only around the shift change (13:10 and 14:40, back 13:36, 14:07 and 15:07). With 41, 42, 43, 45 and 47 about 15 buses each way go there from 12:00 to 20:00; here 43 and 44, each once an hour, and towards Tábor 45 too. '
  '44 does not call at the bus station, sídliště Nad Lužnicí and Sezimovo Ústí, I náměstí: from there four buses go to Masokombinát from 14:00 to 17:00, really six. '
  'In the morning the 7:15 from Klokoty goes round by Údolní, and the 7:35 runs from Údolní to Kovosvit.',
  ['Every 60, 1 bus: Klokoty, točna :40, 19 minutes; Kovosvit :13 back, 19 minutes.',
   'Every 60, 1 bus: Klokoty, točna :10, 25 minutes; Masokombinát točna :37 back, 25 minutes.']),
'395045': ('Bus 45 bus station – sídliště Nad Lužnicí E55 – Kovosvit – Planá, náměstí twice an hour, one of the two on to Strkov. The real ones leave the bus station five times from 13:05 to 15:00, later, until 18:20, every 25 to 70 minutes. '
  'The stop Za mostem is really served by about half of the buses, here by 45 Strkov, both ways. The way back from Planá, náměstí goes by Masokombinát, as the real 15:35 does; the 12:35, 14:32 and 16:30 go straight, 2 minutes quicker. '
  'Left out: 14:10 from Vožická Elektroizola to Planá, Svit and 14:34 from Svit to the bus station; 41 Svit leaves Klokoty at 14:20 and Svit at 15:03. '
  'Early in the morning some buses go to Masokombinát (5:05, 5:35 and 6:40 from the bus station, 5:16 from sídliště Nad Lužnicí E55) and back (5:25 to Vožická Elektroizola, 6:10 to the bus station).',
  ['Every 60, 1 bus: bus station :00, 19 minutes; Planá, náměstí :35 back by Masokombinát, 21 minutes.',
   'Every 60, 1 bus: bus station :23, 25 minutes, at the end round by Okružní bytovky; Strkov :52 back, 22 minutes.']),
'395046': ('Bus 46 Klokoty – hospital – bus station – Sezimovo Ústí, I náměstí – II Svépomoc – II Průmyslová, the only town line with an afternoon bus to its last three stops. Every hour with one bus, as from 15:45 to 16:46. The way back goes by Kovosvit.',
  ['Every 60, 1 bus: Klokoty, točna :48, 29 minutes; II Průmyslová :19 back, 26 minutes. The bus has 2 and 3 minutes to turn.']),
'395047': ('Bus 47 runs as 41 from Klokoty to Sezimovo Ústí, Kovosvit, but round by Petrohradská and Zimní stadion, 4 minutes longer. Every 30 minutes, about as in the busiest hours (from Klokoty 14:55, 15:25, 16:00, 16:25 and 16:55); earlier and later the real one runs less often. '
  'The real 14:38 goes on to Masokombinát; the 14:35 of 43 runs there too.',
  ['Every 30, 2 buses: Klokoty, točna :25 and :55, 28 minutes; Kovosvit :25 and :55 back, 28 minutes. The bus has 2 minutes to turn at each end.']),
'395050': ('Bus 50 Náchod – bus station – Čekanice – Stoklasná Lhota every hour, every second one on to Košín with the same bus. In the afternoon the real ones go to Košín at 16:05 and 18:20 and come back at 16:45 and 18:45. '
  'Simplified: some real buses run only on a part of the road, from or to the bus station (14:15 out, 16:45 and 17:36 in, 18:05 to Náchod) or to Čekanice (19:20, back 19:40); here all run the whole way. The 14:15 goes round by DITA, where 51 stops. '
  'In the morning the 5:20 to Košín and the 5:45 back go by Stránského, and the 7:30 from Náchod by Zimní stadion and the hospital.',
  ['Every 120, 1 bus on four rows: Náchod, točna :05 in even hours – Košín, 23 minutes; Košín :45 in even hours back, 23 minutes; Náchod, točna :10 in odd hours – Stoklasná Lhota, 20 minutes; Stoklasná Lhota :32 in odd hours back, 20 minutes.']),
'395051': ('Bus 51 Náchod – bus station – Čekanice twice an hour, about as from 14:05 to 16:40; before and after that the real one runs about once an hour, the last at 18:03. One bus every two hours goes on to Radimovice u Tábora, at the real minutes. A small line of its own runs from the bus station to dům s pečovatelskou službou in Čekanice. '
  'To Radimovice every bus goes by Stránského and Košín, kiosek, and back by Nasavrky, Svrabov and DITA, as the 15:03 and the 15:30 do. The real 17:02 goes by Blanické předměstí and Košín, the 13:15 from the bus station by Košín too; the 13:32 and the 17:30 back go by Blanické předměstí. Košín has the buses of 50. The real 14:05 from Čekanice also goes by Stránského and the 14:35 from Náchod by DITA.',
  ['Every 60, 1 bus: Čekanice, točna :40, 18 minutes; Náchod, točna :20 back, 18 minutes.',
   'Every 120, 1 bus on four rows: Čekanice, točna :03 in odd hours – Radimovice u Tábora, 25 minutes; Radimovice :30 in odd hours back, 25 minutes; Čekanice, točna :05 in even hours – Náchod, točna, 19 minutes; Náchod, točna :35 in even hours back, 18 minutes.',
   'Every 480, 1 bus: bus station 12:30, 13:50 and 15:00, 6 minutes; dům s pečovatelskou službou 12:49, 13:57 and 15:15 back, 8 minutes. For the 13:57 the bus turns in a minute, as the real one does. The real 8:48 and 11:08, back 8:55 and 11:15, are left out.']),
'395052': ('Bus 52 bus station – Měšice, točna runs only early and late: 5:05, 5:45, 6:27 and 18:15, back 4:55, 5:13, 5:54 and 18:40. Typed are one early and one late bus each way. '
  'Some real buses of 53 end at Měšice, točna too (13:22 from Radimovice u Želče, 16:25 from Větrovy, 17:05 from Dražičky), and one starts there at 17:50; here they all run from and to Zárybničná Lhota. '
  'Also left out: 5:10 from Měšice to sídliště Nad Lužnicí and 5:12 from Lužnická to poliklinika.',
  ['Every 480, 1 bus: bus station 13:45 and 18:15, 8 minutes; Měšice, točna 13:54 and 18:40 back, 8 minutes. The 13:45 and the 13:54 are the real 5:45 and 5:54, with the same turn of a minute.']),
'395053': ('Bus 53 Zárybničná Lhota – Měšice – bus station – Větrovy twice an hour, in turn on to Dražičky and only to Radimovice u Želče. '
  'Most real short buses end at Větrovy, 3 minutes before Radimovice; from 13:00 to 19:00 two out (14:05 and 17:15) and three back (13:22, 14:47 and 17:46) run from and to Radimovice. Here all do: the bus has the time, and no other line serves Radimovice u Želče. '
  'Real buses that run only a part of the road, from the bus station (12:23 and 19:23 to Zárybničná Lhota, 13:44 to Dražičky), to it (18:57 from Dražičky) or from and to Měšice, točna (card 52), run the whole way here. '
  'In the early morning the 5:40 from Zárybničná Lhota, the 5:47, 7:00 and 7:19 from Větrovy and the 6:03 from Dražičky go by Čelkovice, and the 4:40 and the 5:50 to Dražičky straight from Horky to Slapy.',
  ['Every 60, 3 buses on four rows: Zárybničná Lhota :30 – Dražičky, 39 minutes; Dražičky :13 back, 38 minutes; Zárybničná Lhota :55 – Radimovice u Želče, 30 minutes; Radimovice u Želče :52 back, 29 minutes. One round takes 180 minutes. Two separate lines at these minutes would need 4 buses.']),
'395054': ('Bus 54 bus station – Záluží – Smyslov – Hlinice, back straight by Záluží, the two afternoon buses at their real minutes. Left out are the morning buses (6:05, 7:10 and 9:50, back 6:20, 7:24 and 10:05) and the 14:15 from Vožická Elektroizola to the bus station.',
  ['Every 480, 1 bus: bus station 14:25 and 15:40, 14 minutes; Hlinice 14:40 and 15:55 back, 8 minutes. The bus turns in a minute at Hlinice, as the real one does.']),
'395056': ('Bus 56 Maredova – bus station – Žižkovo náměstí – Čelkovice, MŠ every hour with one bus, as from 14:00 to 16:00; in the rest of the day about every two hours. Some real buses start at the bus station (13:39, 17:09 and 19:09) or end there (16:00 from Čelkovice). The real 13:10 from Maredova goes by poliklinika instead of 9. května and Křižíkovo náměstí. With 57 a bus leaves Maredova every 30 minutes. '
  'From Čelkovice, MŠ it leaves a minute later than really, so it has 2 minutes to turn.',
  ['Every 60, 1 bus: Maredova :30, 29 minutes; Čelkovice, MŠ :01 back, 20 minutes.']),
'395057': ('Bus 57 Maredova – bus station – Žižkovo náměstí – Lužnická U Přibíků every hour with one bus, as from 14:10 to 16:30; in the rest of the day about every two hours. Three of the five afternoon buses from Lužnická end at the bus station (14:37, 16:30 and 18:30), and the 15:09 starts there; here all run from and to Maredova.',
  ['Every 60, 1 bus: Maredova :00, 25 minutes; Lužnická U Přibíků :30 back, 22 minutes.']),
'395058': ('Bus 58, a short run from the bus station to Žižkovo náměstí in the old town and back, four times from 9:32 to 13:16. It is typed at its real minutes; every eight hours they come round, so it also runs at 17:32, 18:47 and 19:52. All its stops are on 56 or 57 too.',
  ['Every 480, 1 bus: bus station 9:32, 10:47, 11:52 and 13:00, 8 minutes; Žižkovo náměstí 9:41, 10:56, 12:01 and 13:09 back, 7 minutes. The bus turns in a minute there, as the real one does.']),
}
CHECKS = [
 ['40', 'Every 10 minutes all day, as really from 15:00 to 17:00. Before 14:00 and after 17:00 the real one runs every 15.',
  'every 15, 3 buses instead of 4. In the busiest hours the line then has four an hour, really six.'],
 ['41, 44 and 47', 'Each every 30 minutes on fixed minutes. The real ones leave at uneven minutes, up to 15 from these; between Klokoty and Kovosvit another of the three then leaves within 5 minutes.',
  'the real minutes do not fit one row: from 12:00 to 20:00 there are 16 departures of 41 from Klokoty and 12 of 47, and a row holds eight.'],
 ['43', 'Every hour on fixed minutes. The real 15:05 from Klokoty is 30 minutes from a departure, the 14:00 to Strkov 25, the 13:15 20, the 17:20 15; back, the 14:42 from Strkov is 25 minutes from one, the 16:00 from Planá, náměstí 22, the 14:02 20, the 18:05 17 and the 19:35 15.',
  'all buses only to Planá, náměstí: one line every 60 with two rows, also 2 buses. Of the town lines Strkov then has only 45, once an hour; the regional 225 stops there too.'],
 ['44', 'To Masokombinát once an hour all day, really only around the shift change. From 14:00 to 16:00 nine real buses of all lines leave Masokombinát for Tábor, seven here; the 14:07 is 18 minutes from the nearest one, a bus of 43.',
  'all buses only to Kovosvit: one line every 30 with two rows, also 2 buses. Masokombinát then has 10 buses out and 18 back from 12:00 to 20:00, really about 15 each way.'],
 ['45', 'Twice an hour on fixed minutes, 16 buses each way from 12:00 to 20:00, really 10. To Strkov the real 14:48 from the bus station is 25 minutes from a departure, the 13:05 18 and the 17:10 13; back, the 15:14 is 22 minutes from one, the 13:31 21, the 14:10 18 (43 leaves at 14:17) and the 17:36 16.',
  'the real minutes, every 480 with four times each way to Planá, náměstí and six to Strkov: 3 buses instead of 2.'],
 ['46', 'Every hour. The real one leaves every 60 to 85 minutes: 13:05, 14:30 and 18:05 from Klokoty and 13:35, 15:00 and 18:35 from II Průmyslová are 16 to 19 minutes from a departure.',
  'the real minutes, every 480 with five times each way, also 1 bus.'],
 ['50', 'To Košín every two hours, four each way from 12:00 to 20:00, really two. The real 14:28 from Stoklasná Lhota is 20 minutes from a departure, the 18:20 from Náchod 15 and the 12:35 from Stoklasná Lhota 13.',
  'every bus to Košín: every 60 with two rows, also 1 bus. Košín then has eight each way.'],
 ['51', 'Twice an hour all day, 16 each way from 12:00 to 20:00, really eight, most of them from 14:00 to 17:00. The real 14:05 from Náchod is 15 minutes from a departure.',
  'only 51 Radimovice, once an hour between Čekanice and Náchod, 1 bus fewer. From 14:00 to 17:00 there are then half as many as really.'],
 ['53', 'Radimovice u Želče has a bus twice an hour, 16 each way from 12:00 to 20:00, really nine. The real 12:10 from Zárybničná Lhota to Dražičky is 20 minutes from a departure, others up to 16.',
  'the short buses turn at Větrovy: two plain lines, Zárybničná Lhota – Dražičky with 2 buses and Zárybničná Lhota – Větrovy with 1, also 3 together, but back at other minutes (Dražičky :43, Větrovy :25). Radimovice then has eight each way.'],
 ['56', 'Every hour, eight each way from 12:00 to 20:00, really six. The real 17:09 and 19:09 from the bus station and the 17:30 and 19:30 from Čelkovice are about 30 minutes from a departure, the 13:39 from Čelkovice 22 and the 13:10 from Maredova 20.',
  'every 90, also 1 bus: closer to the real number, further from the hourly buses of the afternoon.'],
]
EXC = {'Slapy, rozcestí': 'Three morning buses of 53 call there, at 6:08, 11:07 and 11:08. The stop Slapy has 53 every hour.'}
UNMOD = {}
STATE = [['in', 'Timetable of January 2027', 'Every line is typed by the timetable of Tuesday 12 January 2027. No line of this page runs by a closure timetable.']]

# read by write_method_check.py: the reasons of the design, by hand
HEAD = """# Jindřichohradecko: what was typed and why (timetable of Tue 12 Jan 2027)

Real trips and typed departures of 12:00–20:00. A line is a plain interval with two rows where the pair of ends has four or more buses each way, otherwise its real trips every 480. Of the 41 run-ons the timetable marks in the afternoon 35 are typed (through-links.tsv)."""
R = {
'300': 'Eight real buses each way on the whole line, hourly at :27 / :32 and :01 / :06. Four rows every 120, one round of 6 hours, need 3 buses (93 + 87 + 83 + 87 minutes, turns of 2, 2, 4 and 2), pass Lásenice towards Jindřichův Hradec at :06 and :07 as the real ones do at :08, between 303 and 304, and give the railway station of Třeboň its four buses back and Malíkov a bus both ways. Two rows every 60 with the station on the way back would need 4 buses. The peak bus Třeboň – České Budějovice has four real trips out and three back: exact, every 480. The slowest real trips (96 and 86 minutes) also stop at Nerudova, which the rows do not.',
'303': 'Four real buses each way, exactly every two hours.',
'304': 'Links 304 → 351 and 351 → 304 at Stráž, two each in the afternoon, two more each in the morning: one line. Every 120 types every real trip exactly with the 2 buses the exact form needs. The bus waits 8 minutes at Stráž, so the stop is timed.',
'351': 'On 304.',
'305': 'The run-on 101 → 305 at Lišov (four in the afternoon) is one way only; no 101 comes back from Lišov, so the round is closed by an empty run Lišov – České Budějovice. Every 60 on the real minutes needs 4 buses. The exact form (all real trips, two lines, nine rows, every 480) needs 4 buses too, so the hourly line is taken: from Lišov really seven of the eight departures of 12:00–20:00 run. '
       'Every 120 to Jindřichův Hradec and every 120 to Novosedly would need 3 buses, but the 15:32 from Lišov would then end at Novosedly.',
'335': 'Five and six real buses at uneven minutes. Every 80 gives six each way with 1 bus; the exact form needs 2, every 90 gives five from Lišov, one fewer than really.',
'340': 'Four and five real buses. Every 90 gives six and five with 1 bus; the exact form needs 2, every 120 gives four from Frahelž and Lomnice, one fewer than really. The minutes keep the 15:18 from Třeboň and the 16:00 from Frahelž.',
'342': 'Three real buses each way between Lomnice and Ševětín: exact. The time at Lomnice on the way back types the real 14:51 and 12:06 to Smržov without another bus. The Mazelov round (16:10 / 16:19) would need rows of its own.',
'343': 'Five real buses each way, four of them on :37 and three on :07: hourly on those minutes with 1 bus.',
'345': 'Nine links with 359 at Majdalena: the round Chlum – Majdalena – Cep – Majdalena – Chlum is one line, every 480 with its four real departures; the times at Majdalena are the train connections, so both stops there are timed. The round of 11:35 and the one of 19:20 are 465 minutes apart, so one departure stands for both. '
       'The two buses from Třeboň go home; they are typed because they are the only direct buses, with the real morning trips as the way back. Chlum – Staňkov: six real buses each way, two of them typed with the Třeboň buses, four on a line of their own; 350 adds four each way.',
'359': 'On 345.',
'353': 'Two real buses each way to Hranice and one to Rapšach. The run-on 355 → 353 at Rapšach (12:43, 15:43) is typed on Českobudějovicko. All rows go by Spáleniště: with the straight 14:04 its two afternoon buses to Suchdol would be one.',
'930': 'A commuter bus, one trip each way.',
'310': 'Three real buses each way every two hours, and a short round by a second bus. Every 120 types them exactly with 1 bus and gives four each way everywhere, as many as really.',
'312': 'Three and two real buses, exactly every two hours. The way back has the road of the morning trips, because Kardašova Řečice, Mnich has no other bus.',
'315': 'Five real buses each way, most at :35, and a short round: hourly at :35 with 2 buses, as many as the exact form needs.',
'317': 'Five out, three back: every 120, all exact; the 14:08, which ends at Popelín, starts the round of 362 to Heřmaneč (14:40 from Popelín, two minutes after it comes in), so it needs no bus of its own.',
'920': 'Two patterns: Pacov – Jindřichův Hradec and Mnich – Jindřichův Hradec, every two hours each. The Pacov buses are typed exactly, each by its own road, with the 2 buses an every-120 line needs. The links at Mnich (12:59 / 13:01 and 14:59 / 15:01) are the turn of the second line.',
'322': 'Three real rounds, exact.',
'325': 'Five real buses each way by two roads, from Slavonice always at :50, from Jindřichův Hradec mostly at :07. One round of 6 hours by both roads needs the same 3 buses as the two lines typed before and has every minute back exact. Every real bus by its own road would need 4.',
'326': 'Six out, two back; three more buses come back as 325. Every 80 with 1 bus gives six each way; every trip takes 36 minutes at any hour, so the turns of 6 and 2 minutes hold. The minutes are the ones most real buses are near: five of eight within 8 minutes. It stays 5 minutes or more from 325 and 300.',
'369': 'The bus of 12:39 from Strmilov really runs Kunžak – Strmilov – Popelín – Strmilov – Kunžak (13:32 to 14:26), with the link 362 → 369 at Strmilov: one line, exact, 1 bus. The other bus runs Nová Bystřice – Strmilov twice; the 18:14 from Strmilov closes its round.',
'362': 'What is left of 362 is two buses: Dačice – Strmilov and Dačice – Popelín, four rows with one departure each, and the round Popelín – Heřmaneč, which the bus of 317 (14:08 from Jindřichův Hradec) runs.',
'373': 'Three out, two back, exactly every two hours: every 120. The round to Senotín fits into the wait of the same bus.',
'377': 'Two real buses each way between Nová Bystřice and Lásenice and one round to Mýtinky: exact, 1 bus.',
'908': 'Four and three real buses to Studená and two each way only to Strmilov, all on one hourly pattern: two lines every 120 with 3 buses, the real number.',
'909': 'Hourly on the real minutes, the roads by Střížovice and by Oldřiš in turn. Two lines every 120, one per road, need 4 buses; one line of four rows needs 3.',
'320': 'Eight real buses each way, two in two hours, exact. The run to Strojírenská fits into the wait at Dačice without another bus; 16 real trips run at most 5 minutes from their departure.',
'360': 'Seven out, five back: every 60. The road by Staré Hobzí (one out, three back) gets every second bus: two lines every 120 with 1 bus each, the same 2 buses as one line every 60.',
'361': 'Five out, four back. Every 90 gives five each way with 1 bus also by Matějovec, which has no other line; the exact form needs 2. The minutes keep 11 minutes from 360 between Dačice and Peč.',
'363': 'Five out, four back, all from Dačice at :25 and from Studená at :01 to :06: hourly on those minutes with 2 buses; two real buses are on the road at once.',
'364': 'Malý Pěčín has no other bus: the school round of 7:27 every 480.',
'367': 'Two real buses each way, exact, 1 bus. Skrýchov (Studená) has only the two short rounds: every 120 types both exactly.',
'368': 'Mutišov has no other bus: its afternoon round, exact.',
'912': 'Eight of the ten real buses run exactly every 90 minutes, with 1 bus. The 15:30 from Budíškovice is on 915.',
'915': 'Four real buses to Jemnice and three back, exactly every two hours: 1 bus. The 15:12 to Budíškovice comes back at 15:30 as 912: a real peak bus, a line of its own.',
'916': 'The run-on 917 → 916 at Dačice (13:26, 15:26) is one line; the third real 917 from Jemnice (18:13) fits on the same bus. Dačice – Vratěnín and Jemnice – Vratěnín: two and two real buses, exact. Four buses with 917, the real number.',
'917': 'The three buses to Jemnice are exact (the 14:26 six minutes later). Their partners back are on the join, so this bus returns by the 916 road, where the 14:11 is a real trip.',
'918': 'Five out, three back: timed at the inbound rate, every 120 with 1 bus. The exact form needs 2.',
'919': 'Five and four real buses. Every 90 fits all of them within 12 minutes with 2 buses, the real number.',
'345061': 'The town licences are workings of eight or nine buses, read here by pairs of ends; 10 buses are typed. Radouňka has 11 real buses each way and Otín 13 and 8: every 40 with 2 buses gives 12; every 60 needs 2 buses too and gives 8.',
'345062': 'Fifteen marked run-ons in the town network in the afternoon. 63 → 62 and 62 → 63 link three times each and 65 → 62 three times: two lines through the centre, each every 60 with 1 bus, Dolní Skrýchov – Jitka Bobelovka and Ke Kanclovu – Jitka Bobelovka. Together they give the real half-hourly 62 on its minutes (:52 and :23 out, :14 and :52 back), so 62, 63 and the Ke Kanclovu part of 65 need 2 buses. The way back 62 → 65 is marked in the morning (6:47 / 6:48). 62 → 61 (three times, only towards Radouňka) is dropped: it would need an every-480 line and a bus of its own beside 61 every 40 and three hourly lines at Jitka Bobelovka, and no real bus runs the other way.',
'345063': 'On 62. Four real buses each way at Dolní Skrýchov; the hourly line passes within 2 minutes of three of them.',
'345065': 'Ke Kanclovu is on 62. Fruko has seven and eight real buses on 65, 66, 67 and 71: the real round of 14:27 (71 out, 65 back) every 60 with 1 bus. The minute out keeps six minutes from 71.',
'345066': 'Seven real buses each way between Vajgar and Hvězdárna. Hourly with 1 bus; it starts at Otín, točna, where the real bus comes in as 61.',
'345067': 'Seven out, eight back: hourly with 1 bus. The minutes (:12 and :46) are near the real ones and keep 5 minutes from 61 and 66 between Vajgar, the hospital and sídliště Hvězdárna; at :10 and :47 it would follow or lead 61 by 4 minutes every second hour.',
'345070': 'No trip between 6:30 and 20:45; no stop of its own.',
'345071': 'Sixteen out, eleven back. 71 every 40, the Fruko round and 72 every 60 give 28 departures from the centre to sídliště Hvězdárna for 21 real ones, and 20 back for 19.',
'345072': 'Five out, seven back: hourly from Jitka Bobelovka on the real :43. The other end leaves at :14 instead of :27: that saves a bus and keeps away from 71 on the way back.',
'345073': 'Three real buses each way, exact.',
}
TAIL = """## Order of the lines on shared roads

- Jindřichův Hradec, centre: the minutes of 71, 72, the Fruko round and 62 + 65 are chosen together, both ways, against 61, 326 and 300 (71 at :00 / :20 / :40, the Fruko round at :14, 72 back at :14); 62 passes at :52 and :23, 72 sídliště U nádraží at :50.
- Dačice – Budíškovice: 912 every 90, 915 every 120, both on their real minutes.
- Jindřichův Hradec – Nová Bystřice: 325 at :07 every hour, 326 every 80 minutes by Dolní Pěna.
- Třeboň – Stráž and Lásenice – Stráž: 300, 303 and 343 as the real buses run.
"""

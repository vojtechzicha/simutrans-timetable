# read by write_method_check.py: the reasons of the design, by hand
HEAD = '''# České Budějovice: what was typed and why (timetable of Tue 12 Jan 2027)

City method: every line at its own busiest two hours of 13:00-18:00 (15:00-17:00 where that is within one departure of it; the short runs of 1, 6, 7 and 10 not counted, they only made other hours look busy), plus its unique stops; branches where 3 or more trips each way run 13:00-19:00; both ends at one rate; every terminus a loop, typed real - 61.'''
R = {
'325001': '15:00-17:00: 8 and 8, every 15, by turns kostel and Na Americe. :04/:34 and :02/:32, :19/:49 and :16/:46 are the real minutes of 14:00 to 17:15, nearly to the minute. Hlincová Hora has two trips each way 13:00-19:00 (no branch), but no other line of the page stops there: 13:49 and 16:49 are three hours apart and back 14:42 (17:57), so every 180 types them, and the line to Na Americe leaves that departure out (five of six), so no real trip is typed twice.\n\nBuses: kostel 4 (80 of 120 minutes), Na Americe 4, Hlincová Hora 1. One circuit kostel - Na Americe on four rows needs 7 (210 minutes), as the real timetable; with Hlincová Hora beside it 8, and then 13:49 and 16:49 are typed twice; with every Na Americe bus on to Hlincová Hora 7, and 16 buses each way there from 12:00 to 20:00 for the real two. The three plain lines are exact, at two buses more than the real timetable (9 against 7).',
'325002': 'Own busiest 14:10-16:10 (25; 15:00-17:00 has 22): every 10 each way. Read by ends in these hours: from the south Papírenská - Borek 13:42-15:02 every 20 and Centrum Rožnov - Nemanice 13:49-15:09 every 20; from the north Borek - Papírenská 13:59-15:39 every 20 and Nemanice - Centrum Rožnov 13:54-15:54 every 20. So two lines of 20 minutes on their real minutes, 10 apart on the shared road. 80 minutes a round each, 4 + 4; the real timetable needs 8.',
'325003': 'Own busiest 14:10-16:10 (38; 15:00-17:00 has 35): every 6, all minutes real. 19 + 20 minutes. At Nádraží 121 of 129 trips, all until 21:00, come in one minute before a departure (12:19/12:20 at every 10, 13:19/13:20 at every 7 to 8, 14:19/14:20 at every 6), so the turn of a minute is taken as real: 7 trolleybuses, with two minutes 8.',
'325005': '15:00-17:00: 12 and 11, every 10 on the real minutes. 75 minutes on the road, 8 and 7 to turn, 9 trolleybuses, as the real timetable needs.',
'325006': '15:00-17:00 without short runs: 8 and 8, every 15. From the north every second one from Hrdějovice (15:13, 15:43, 16:13), the others from Kněžské Dvory - sokolovna (15:03, 15:33, 16:03). From Dobrá Voda the order is H 14:22, H 14:37, S 14:52, S 15:07, H 15:22, H 15:37, S 15:52, H 16:07, S 16:22, H 16:37, S 16:52, H 17:07: :07/:37 to Hrdějovice hits 14:37, 15:37, 16:07, 16:37 and 17:07 and keeps 4 + 3 buses; :22/:52 needs 4 + 4. The real timetable needs 8.',
'325007': '15:00-17:00: 8 and 8 (14:10-16:10 has two more with the short runs from Centrum Rožnov and Poliklinika Jih, without them 8 and 8 too), every 15 on the shared road. By ends 5 to Boršov and 3 to Včelná, Točna, both ways (from Máj V 15:11, 16:11, 16:41; back 15:06, 15:51, 16:51). An hour cannot hold 5 to 3, so both lines run every 120. Minutes of 14:11 to 16:01: every real departure of these two hours is on its minute except the 15:56 from Máj, which goes to Včelná, Točna here and to Boršov really. No other line has the stops Včelná, Jiráskova and Včelná, Točna.\n\nBuses: Boršov 5 x 68 = 340 minutes on the road, 2 to turn at Březí, 4 buses; Včelná 3 x 59 = 177 minutes, 2 buses. The first design had three departures an hour to Boršov and one to Včelná, Točna, also 4 + 2: one bus fewer in two hours at Včelná, Točna than really.',
'325008': '15:00-17:00: 2 and 2, every 60. One trolleybus runs the whole real afternoon, as here.',
'325009': 'Own busiest 14:30-16:30 (24; 15:00-17:00 has 22): every 10 on the real minutes. A trolleybus comes to Suché Vrbné in the minute of a departure; with no time to turn 7 would do, so it takes the next one, 8.',
'325010': '15:00-17:00: 5 and 5; from 13:52 to 16:55 every 24 to 29 minutes. Every 30 gives four in two hours, every 20 six and a fifth bus; every 24 gives five with the same 4 buses as every 30. Phase by the real 15:12 and 15:36. The road by U Stadionu (47 minutes, only this line stops there) fits one way: 47 + 45 + 2 + 2 = 96 = 4 x 24; both ways (47 + 48) would need a fifth bus. The phase against 13 and 6 was tried over the whole interval: the mean wait on the shared road moves by at most a minute in the sum of both ways, so the real minutes stay.',
'325011': '15:00-17:00: 12 rounds. At Nové Hodějovice - točna they pass every 10 minutes at :03, :13 ... :53. Ends 12:00-20:00: from Staré Hodějovice 17, from Nové Hodějovice 20 and from Mladé 2; to Staré Hodějovice 16. So half and half, each line one round back to its own start: 55 minutes every 20 = 3 buses, 61 minutes = 4. One line from Staré to Nové Hodějovice and back would also need 7. The line passes Nádraží, Poliklinika Sever and Družba - IGY twice; settle_check counts a round once, so its 27 -> 24 at Staré Hodějovice is 17 -> 24 out and 16 -> 24 back.',
'325012': 'Own busiest 14:20-16:20 (8; 15:00-17:00 has 6): every 30. Slévárenská and Pod Červeným vrchem are only here (3 out, 4 back 13:00-19:00), Husova kolonie 4 and 4. The real minutes run by turns: Máj 14:21, 15:21 to Husova kolonie, 12:51, 13:51, 15:56 to Slévárenská; from Husova kolonie 15:07, 16:07, from Slévárenská 13:33, 14:33. One circuit on these minutes: 137 of 180 minutes, 3 buses, as the real timetable. It leaves Máj with 18, as the real two do, so it was not moved (the roads part after Jaroslava Bendy).',
'325013': 'Own busiest 14:10-16:10 (12; 15:00-17:00 has 10): every 20. From Srubec 14:10, 14:30, 14:50, 15:15, 15:44, 16:05, 16:30, 16:50, 17:10: all within 6 minutes of :10/:30/:50. At Nádraží towards Srubec 14:06, 14:26, 14:46, 15:11, 15:26, 15:46, 16:11: :06/:26/:46, so Papírenská :13/:33/:53. A third of them really turn at Nádraží; the whole line every 20 needs the same 4 buses and two rows fewer than a line for each end. The four trips to Srubec, Točna end one stop beside the road of the others; a line of their own would cost a bus.',
'325014': '15:00-17:00: 4 and 4, every 30, and the ends come in a fixed order of 90 minutes: Vltava 14:15 V, 14:45 S, 15:15 S, 15:45 V, 16:15 S, 16:45 S; 15:00 V, 15:32 S, 16:02 S, 16:30 V, 17:02 S. Both ends are branches (S 5 and 4, V 3 and 4). Typed so, every trip of these hours is on its minute, 2 + 1 buses, as really.',
'325015': 'Own busiest 14:40-16:40 (16; 15:00-17:00 has 14): every 15 on the real minutes, 5 trolleybuses.',
'325016': '15:00-17:00: 4 and 4, every 30 on the real minutes, 2 buses.',
'325018': 'Own busiest 15:50-17:50 (10; 15:00-17:00 has 8). From 12:24 to 18:11 13 buses leave Máj, about every 30 (gaps 20 to 35); 13:00-19:00 12 and 12, every 30 gives 12. Each way that is one more than the 4 of 15:00-17:00. Every 24 would give the 5 of 15:50-17:50, but 15 for the 12 of 13:00-19:00. Areál VŠTE costs no bus (65 of 90 minutes), so every bus calls there.',
'325019': '15:00-17:00: 4 and 4 (own busiest 13:30-15:30 has 9). Korosecký dvůr 3 and 3 13:00-19:00, a branch and only here. Two lines every 60 on :27 / :00 and :57 / :27, 1 + 1 bus, no more than one line every 30; :57 and :27 are the real minutes of 14:57, 16:57, 15:27 and 17:27.',
'325021': '15:00-17:00: 6 and 6, every 20. The real trip ends at the square in the minute the next one starts: the buses go round it. With the square 2 minutes later 2 buses do it (32 + 6 + 2 = 40).',
'325022': '15:00-17:00: 6 and 6, every 20. The same at the square; 37 minutes on the road leave 3, so a minute at the square and 2 at Nemocnice. The square at :11 and not :10.',
'325023': '15:00-17:00: 12 and 12, every 10 on the real minutes, 2 and 5 minutes to turn, 3 buses.',
'325033': 'Night line, no trip after 3:39: left out.',
'325039': 'Night line, no trip after 3:43: left out.',
}
TAIL = '''## The shared roads
All lines together, buses from 14:00 to 17:00 and the mean wait of somebody who comes at any minute of these hours:

| Stretch | Lines | Buses typed / real | Wait typed / real |
|---|---|---|---|
| Nádraží – Poliklinika Sever | 1 3 6 9 11 12 | 96 / 92 | 1.2 / 1.2 |
| Poliklinika Sever – Nádraží | 1 3 6 9 11 12 | 96 / 93 | 1.2 / 1.2 |
| Poliklinika Sever – Družba - IGY | 2 6 9 11 | 66 / 66 | 1.7 / 1.7 |
| Družba - IGY – Poliklinika Sever | 2 6 9 11 | 66 / 66 | 1.3 / 1.3 |
| Nádraží – Máj - Antonína Barcala | 3 5 12 18 | 60 / 56 | 1.8 / 1.9 |
| Máj - Antonína Barcala – Nádraží | 3 5 12 18 | 60 / 55 | 1.9 / 1.9 |
| Strakonická - obchodní zóna – Vltava střed | 5 8 9 | 39 / 39 | 1.9 / 1.9 |
| Vltava střed – Strakonická - obchodní zóna | 5 8 9 | 39 / 37 | 1.9 / 2.1 |
| Výstaviště – Vysokoškolské koleje | 3 7 15 | 54 / 51 | 1.6 / 1.5 |
| Vysokoškolské koleje – Výstaviště | 3 7 15 | 54 / 49 | 1.6 / 1.7 |
| U Soudu – Poliklinika Jih | 2 5 10 | 44 / 43 | 1.8 / 1.9 |
| Poliklinika Jih – U Soudu | 2 5 10 | 43 / 42 | 1.8 / 1.8 |
| Poliklinika Jih – Rožnov | 5 7 | 30 / 29 | 3.3 / 3.2 |
| Rožnov – Poliklinika Jih | 5 7 | 30 / 29 | 3.3 / 3.4 |
| Poliklinika Jih – Antala Staška | 2 5 7 | 39 / 38 | 2.4 / 2.4 |
| Antala Staška – Poliklinika Jih | 2 5 7 | 39 / 39 | 2.8 / 2.8 |
| Metropol – Nádraží | 5 10 13 16 19 22 | 55 / 50 | 2.2 / 2.3 |
| Nádraží – Metropol | 5 10 13 16 19 22 | 55 / 51 | 1.9 / 2.2 |
| Nádraží – Vrbenská | 6 9 10 13 | 47 / 45 | 2.5 / 2.5 |
| Vrbenská – Nádraží | 6 9 10 13 | 46 / 44 | 2.6 / 2.8 |
| Nádraží – Pohůrka - kulturní dům | 10 13 | 17 / 15 | 7.2 / 6.2 |
| Pohůrka - kulturní dům – Nádraží | 10 13 | 16 / 14 | 6.4 / 8.2 |
| Nádraží – Dobrá Voda, Točna | 6 10 | 20 / 19 | 5.5 / 5.6 |
| Dobrá Voda, Točna – Nádraží | 6 10 | 20 / 18 | 5.5 / 5.7 |
| Nádraží – Rozcestí Hlinsko | 1 18 | 18 / 18 | 7.0 / 6.4 |
| Rozcestí Hlinsko – Nádraží | 1 18 | 18 / 17 | 5.1 / 5.8 |
| Otavská – České Vrbné | 9 15 | 30 / 30 | 3.7 / 3.7 |
| České Vrbné – Otavská | 9 15 | 30 / 28 | 3.7 / 4.1 |
| Papírenská - točna – Poliklinika Jih | 2 15 | 21 / 20 | 5.3 / 5.8 |
| Poliklinika Jih – Papírenská - točna | 2 15 | 21 / 21 | 5.1 / 5.4 |

The lines of the stem (1, 2, 3, 5, 9) stand on their real minutes, so the buses are spread as really. Nádraží – Pohůrka is a minute worse, although two more buses run: 10 every 24 and 13 every 20 come together once in two hours. Nádraží – Rozcestí Hlinsko: 18 leaves a minute after 1, as the real 14:30, 15:00, 15:30 and 16:30 do; the first stop of both is the same, so 18 was not moved. 12 and 18 leave Máj together, as really at 14:21, 14:51 and 15:21.

## Run-ons
None of the licences has a mark in the export of 25 Dec 2026, and registers/JHC/through.tsv has no link of a 325 licence: through-links.tsv holds only its header. In the square the buses of 21 and 22 go straight back on the same line: 46 of 47 arrivals of 21 and all 45 of 22 have a departure of the same line in the same minute. A change of numbers there would need five buses instead of four.

## Buses
95 typed. Chained line by line (a bus waits at its terminus for the next trip of its line, trips that leave 14:00-17:00) the real timetable needs 93, over all lines together 92 to 96 from 13:00 to 18:00; at most 77 are on the road at once (15:22).'''

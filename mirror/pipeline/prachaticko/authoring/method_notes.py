# read by write_method_check.py: the reasons of the design, by hand. P = Prachatice, V = Vimperk, CB = České Budějovice; counts are real trips 12:00-20:00, out / back
HEAD = '''# Prachaticko: what was typed and why (timetable of Tue 12 Jan 2027)

Timetable: CIS JŘ export of 25 Dec 2026. Nothing was designed here before and no line is built. Lines of other pages that share the roads: 120, 124, 126, 561, 660 (Českobudějovicko), 520, 522, 525, 559 (Českokrumlovsko), 709, 710, 715, 725, 750, 752, 758 (Strakonicko), 975 (Klatovsko).
The export holds 560 and 600 in two files with the same dates: all trips, minutes and day codes are equal.'''
R = {
'630': '8 / 8 on the whole road, hourly with 4 buses, as really. V :05 is real six times of eight, CB :10 six of eight. Fast trips 3 / 1 (13:05, 14:05, 15:05; 12:48) and over the whole day 5 / 4: 6 stops of 26, 61 minutes instead of 69. Fast line every 120: CB :05 and P :48, so the 13:05, the 15:05 and the 12:48 are exact, 4 for 3 in the heavier direction. Back on the road and the time of the 12:48 by Běleč (62 minutes, the only fast trip that way after noon): 61 + 62 with two turns needs 2 buses. One bus would need the 55 minutes of the morning trip 7:43. The 14:05 has the 14:10.',
'620': '6 / 7 to and from V, and one to Husinec. P :55 and V :35 to :40 need 3 buses. P :48 and V :41 need 2 and leave no real bus more than 10 minutes away; 630 at :20 and :05 stays in between. Budkov 2 / 2, Buk 1 / 4: one road for all, 51 minutes each way (P to Hoštice as the 14:55, on as the 12:55; back as the 16:40), still 2 buses. A second line without Budkov would only win minutes. Radhostice (17:58): on 658 at 18:17. The run-on 13:20 + 659 13:35 (one link) is dropped, see through-links.tsv.',
'625': '6 / 6, hourly on :25 and :55 with 3 buses; the bus stands 49 minutes at each end. Volyně :08 needs 2 buses. P :25 kept, because 630 leaves at :20. All by Tvrzice, as five of six do.',
'613': 'P to Lažiště 4, back 5; Řepešín 2 / 3. Every 80 with one bus (66 minutes of 80): the nearest interval not thinner than 5. P 13:10 and Řepešín 13:45 lie closest to all nine. Exact needs a line to Řepešín and one to Lažiště, 2 buses.',
'628': '3 / 2 and the 11:35 (Netolice 12:13). Exact; the 17:35 at 17:54, because the bus is back at P at 17:52. The fourth round types the 11:35 at no extra bus. The real buses of 17:35 end at Netolice.',
'655': '3 / 3, and between Čkyně and Vacov 645 Čkyně 15:20, 17:20 and Vacov 13:00, 14:35. The timetable links the two lines twice after noon (645 13:00 > 655 13:15, 655 16:46 > 645 17:20), so they are typed as one line of four rows, Vacov - Čkyně - VB - Čkyně - Vacov. One bus: Vacov 13:00, Čkyně 13:17, VB 13:46, Čkyně 15:20, Vacov 16:05, Čkyně 16:22, VB 16:49, Čkyně 17:20; the other: Vacov 14:35, Čkyně 15:23, VB 15:49, Čkyně 16:50; they change places every eight hours. All ten real trips are typed, 8 of them to the minute, the 13:15 and the 16:46 2 and 3 minutes later (a turn of 2 minutes; the row to VB takes 25 minutes by Bušanovice, the real 16:22 only 22). For equal rows the 16:05 from Vacov and the 16:50 from Čkyně are added. 2 buses, as 655 and 645 Čkyně would need apart. Čkyně is on the way in both directions: real - 60. Turn of 1 minute at VB for the 15:49 real.',
'656': '1 / 1 exact, the only bus of Chocholatá Lhota and Šipoun.',
'657': '2 / 2 exact.',
'658': '2 / 2 and the 17:58 of 620 by Radhostice: 3 / 2. Exact, 18:17 from VB (really 18:14 to 18:17), one bus. Out by Uhřice as the 14:21, back as the 5:47, so Uhřice keeps both directions. Apart from 656 and 657, although one real bus runs all three: the rounds come in the order 657, 657, 658, 656, 658, which no line of four rows can hold with fewer buses.',
'659': '4 / 3 exact with one bus, 17:16 back added. Hourly would need one bus too, but eight each way for 4 / 3. Back by Javornice only 5:00 and 7:19.',
'632': '3 trips to and from Lažiště and one round to Včelná: one real bus. Three rows, 2 departures each: the 14:10, 14:48, 15:02 and 15:17 exact; the 13:15 from V becomes the 13:25 from Šumavské Hoštice. With one departure a row Lažiště would have one bus of two.',
'600': 'P to Lhenice 8, to CB 6; back 7 and 8. Hourly on the real minutes, 3 buses, as the exact form. P to Lhenice typed 8 for 8, Lhenice to P 8 for 8, so the short 15:35 and 14:05 need no line. Run-on 18:10 + 120 18:40: both lines keep their trips.',
'605': '3 / 3, and Lhenice to Tisovka and back once: 4 / 4 at Ktiš. Every 120 with one bus, all by Tisovka on the roads of the 6:40 and the 16:20. The real line has 2 buses; exact with the Tisovka round 3.',
'560': '6 / 5, Ktiš 2 / 2. Hourly on the real minutes, the real alternation Brloh / Ktiš: one line of four rows every 120 with 3 buses; two lines would need 4. ČB 18:40 is 30 minutes away. Towards CB all by Slavče (as the 12:30 and the 15:25), 65 and 80 minutes, still 3 buses: so the 13:08 at Slavče is exact.',
'757': '6 / 5, hourly. The real buses go in turn by Rabín and by Malovice: two lines every 120, each out by one road and back by the other, one bus each. Both ways by the same road each line would need 2 buses.',
'663': 'Strýčice 2 / 2 exact. Lhenice 13:00 to Netolice and Netolice 16:27 to Lhenice are the only buses of Třešňový Újezdec, Vodice and Lužice to Lhenice; the bus is at Netolice at 13:35 and at Lhenice at 14:33, so it runs both trips of 664 (14:21, 15:28) at no extra bus: four rows, all real, nothing added.',
'664': 'On the card of 663.',
'667': 'Strunkovice 2 / 2, Malovičky 2 / 2. Two real buses at 14:05; one bus on three rows with 5, 10 and 8 minutes. Exact on two lines 2 buses.',
'668': '2 rounds, exact, one row.',
'635': '5 / 4, hourly on the real minutes with 2 buses, as really. Every 90 with one bus would move six of nine trips by 30 minutes. Klášterec and Lipka (7:07, 7:19): on 647.',
'636': 'Stachy 8 / 7, Zadov 3 / 4 (the 17:20 and the 17:50 only from and to Churáňov). Two lines every 120, one bus each: Zadov V :10, back :20; Stachy V :05, back :35. Together V to Stachy hourly and Stachy :35 hourly, as really. Run-on 651 15:20 + 636 15:48 (one link) dropped.',
'640': '6 / 5, hourly on the real minutes with one bus. Turn of 1 minute at Vacov real (13:01 / 13:02, 14:01 / 14:02, 15:01 / 15:02, 16:01 / 16:02, 17:01 / 17:02).',
'641': '2 / 2 exact. The 15:44 runs on to V by Křesanov, as the 14:02.',
'645': 'V to Čkyně 4, back 2; Čkyně to Vacov 5, back 4. 645 every 120 on the real minutes, one bus, back by Onšovice (its only bus is the 7:24 from Vacov, whose road and 31 minutes are used). The other two trips each way between Čkyně and Vacov are on 655 + 645 with one more each way: together 7 / 7. One line every 60 has one bus, but 8 for 4 to and from V and no time for Onšovice.',
'647': '1 / 1 exact. Klášterec and Lipka have a bus only at 7:07 (= 15:07): the same bus runs there after Bořanovice; two lines would need 2 buses.',
'648': 'To Záhoří 4 / 4, to Čkyně 3 / 3. Every 80 with one bus: V 12:30, 13:50 and 16:30 exact. Every 120 would leave the 13:50 at 40 minutes. By Pravětín both ways on the roads of the 14:50 and the 6:53 (31 minutes).',
'651': 'Javorník 4 / 4, Stachy 3 / 3. School trips and the only buses of Tejmlov, Javorník, Javorina, Bošice and Lhota: exact with one bus. The bus is at Zdíkov for the 14:50 only if it leaves Vacov at 14:16 (the real one comes as 652), and back at Vacov for the 17:05 it leaves Zdíkov at 16:05. Every 90 or 120 with one bus moves the 14:50 or the 13:05 by 41 to 47 minutes.',
'652': '3 / 3 exact with one bus, the first round on to Zdíkov, as the other two.',
'949': '2 / 2 and the 11:35: three rounds, exact, one bus.',
'953': '1 / 1 exact.',
'608': 'P to Volary 5 / 5, Nová Pec 3 / 3. Every 120 to Nová Pec, statky with one bus (P 13:25, 15:25 and statky 14:31 = Nová Pec 14:35, 16:31 exact), turn of 1 minute at P real (15:24 / 15:25). The other real departures of the Volary road (14:00, 15:00 / 12:00, 14:30) exact with a second bus. The 13:31 from statky is 60 minutes from the 12:31 and the 14:31 and nothing else runs from Nová Pec to Volary: a third bus, every 480, 13:31 and before it P 11:54, which is at Volary at 12:20, the real departure to Nová Pec. Three real buses are out at 13:55 too.',
'607': '2 / 1. One bus, the way back by Křišťanov and Koryto on the road of the 6:50. Arnoštov 15:07 instead of 15:05: the real bus turns in no time.',
'671': '2 / 2 exact. 671 and 674 in turn with one bus, as really; two lines would need 2 buses.',
'673': '1 / 1 exact.',
'674': 'On the card of 671.',
'609': '2 / 2 exact. The town line 610 has two short rounds just before: one bus for both, two lines would need 2 buses.',
'376610': 'On the card of 609.',
'375650': 'Two real rounds, 14:25 (36 minutes) and 17:05 (11 minutes), one row each.',
}
TAIL = '''## Turns under 3 minutes and longer real times

Turns of 1 minute are the real ones: 655 Vlachovo Březí (15:48 / 15:49), 656 Velký Bor (15:27 / 15:28), 657 Dachov (12:14 / 12:15), 658 Šumavské Hoštice (14:41 / 14:42), 659 Strunkovice (15:14 / 15:15), 632 Včelná (15:01 / 15:02), 663 Strýčice (12:45 / 12:46, 15:58 / 15:59), 640 Vacov, 647 Bořanovice (14:57 / 14:58) and Lipka (7:18 / 7:19), 608 Prachatice (15:24 / 15:25), 671 Mlynářovice (13:40 / 13:41, 15:45 / 15:46), 674 Zátoň (14:20 / 14:21), 609 Oseky (14:59 / 15:00, 16:51 / 16:52).
The longer "slowest real" times of 640 at Vacov and 652 at Zdíkov are those of 645 and 651 between the same two stops.'''

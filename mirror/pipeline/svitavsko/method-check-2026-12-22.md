# Method check, Svitavsko, 22 Dec 2026

Timetable: CIS JŘ export of 9 Dec 2026 on Tue 15 Dec 2026. Real trips are those that leave their first stop between 12:00 and 20:00; every afternoon trip here runs on every workday, only the coach 680075 on Fridays and Sundays. Written by `authoring/write_method_check.py`; the 12 Dec design and its method check are in `_snapshots/pak-2026-12-22/svitavsko/`.

## Summary

- 46 public lines on 12 Dec, 47 now (coach 680075); Simutrans lines 52 -> 58, rows 120 -> 125, typed values 135 -> 155, every 480: 13 -> 16, buses 69 -> 71.
- More than two rows: 880 + 882 (three), 805, MHD Polička and MHD Litomyšl (four), each on an interval with one time a row, and 864 Jevíčko (every 480, three timed rows and the empty run back).
- Number changes kept: 880 + 882 (2 buses, apart 3) and MHD Polička 1 + 2 + 3 (1 bus, apart 3). Given up: 850 + 851 both ways (2 and 2), 824 + 827 (3 on 12 Dec with fewer trips, 4 now with every road), 864 + 861 (4 and 4 with the 861 lines).
- Run-ons with passengers staying on: only 910 -> 870 at Lanškroun, three of them 12:00-20:00, typed on Orlickoústecko as 910 + 870 (`through-links.tsv`).
- Rule used for three or fewer trips each way: exact every 480 where one bus can run them; where the exact trips need a second bus (834, 835, 862, 814 Holice) the plainest interval that one bus runs.
- Minutes were chosen for all lines together: distance of the real trips from the slots plus the mean wait on every road two or more lines share, both ways; then set by hand to the minutes most real trips keep.

## Every line

Real and typed: departures 12:00-20:00 out / back (odd / even trip numbers of the timetable), all Simutrans lines and short trips of the number.

| Line | Now | Real | Typed | Buses 12 Dec -> now |
|---|---|---|---|---|
| 036 | 036 e60 4b | 5 / 8 | 8 / 8 | 4 -> 4 |
| 800 | 800 e60 3b; 800 Biskupice e480 1b | 8 / 8 | 9 / 9 | 4 -> 4 |
| 801 | 801 e60 2b | 7 / 8 | 8 / 8 | 2 -> 2 |
| 802 | 802 e480 1b | 4 / 3 | 4 / 4 | 1 -> 1 |
| 803 | 803 e480 1b | 3 / 3 | 3 / 3 | 1 -> 1 |
| 804 | 804 e480 1b | 3 / 3 | 3 / 3 | 1 -> 1 |
| 805 | 805 e240 1b | 3 / 3 | 4 / 4 | 1 -> 1 |
| 808 | 808 e90 1b | 5 / 5 | 5 / 6 | 1 -> 1 |
| 809 | 809 e120 1b | 4 / 4 | 4 / 4 | 1 -> 1 |
| 811 | 811 e120 1b; 811 Vendolí e120 1b | 8 / 8 | 8 / 8 | 3 -> 2 |
| 850 | 850 e90 1b | 4 / 4 | 5 / 5 | 2 -> 1 |
| 851 | 851 e90 1b | 6 / 4 | 6 / 5 | 0 -> 1 |
| 852 | 852 e480 1b | 4 / 3 | 4 / 4 | 1 -> 1 |
| 853 | 853 e90 1b | 5 / 3 | 5 / 5 | 1 -> 1 |
| 880 | 880 + 882 e60 2b | 6 / 7 | 8 / 8 | 2 -> 2 |
| 882 | on 880 | 5 / 0 | 8 / 0 | 0 -> 0 |
| 910 | 910 Luková e120 1b | 2 / 3 | 4 / 4 | 1 -> 1 |
| 814 | 814 e480 2b; 814 Holice e160 1b | 3 / 5 | 5 / 5 | 2 -> 3 |
| 816 | 816 e120 1b; 816 Desná e120 1b; 816 Budislav e120 1b | 12 / 11 | 12 / 12 | 3 -> 3 |
| 818 | 818 e60 2b | 6 / 8 | 8 / 8 | 2 -> 2 |
| 819 | 819 e120 1b; 819 Haberka e120 1b | 6 / 5 | 8 / 8 | 2 -> 2 |
| 901 | 901 e60 2b; 901 Vlčkov e480 1b | 9 / 9 | 10 / 10 | 4 -> 3 |
| 921 | 921 e120 1b; 921 Nová Sídla e120 1b | 7 / 8 | 8 / 8 | 2 -> 2 |
| 824 | 824 e120 1b; 824 Krásnoves e480 1b | 4 / 3 | 5 / 5 | 1 -> 2 |
| 825 | 825 e60 1b | 5 / 4 | 8 / 8 | 1 -> 1 |
| 827 | 827 e120 1b; 827 Střítež e120 1b | 6 / 10 | 8 / 8 | 2 -> 2 |
| 828 | 828 e80 1b; 828 Pomezí e80 1b | 9 / 11 | 12 / 12 | 3 -> 2 |
| 830 | 830 e480 1b | 0 / 1 | 1 / 1 | 1 -> 1 |
| 833 | 833 e480 1b | 2 / 2 | 2 / 2 | 1 -> 1 |
| 834 | 834 e120 1b | 3 / 2 | 4 / 4 | 1 -> 1 |
| 835 | 835 e120 1b | 3 / 3 | 4 / 4 | 1 -> 1 |
| 839 | 839 e120 1b; 839 Bohuňov e480 1b | 5 / 5 | 5 / 5 | 1 -> 2 |
| 840 | 840 e60 2b | 6 / 6 | 8 / 8 | 2 -> 2 |
| 141 | 141 e120 2b | 4 / 4 | 4 / 4 | 2 -> 2 |
| 861 | 861 Velké Opatovice e120 1b; 861 přehrada e120 1b | 7 / 7 | 8 / 8 | 2 -> 2 |
| 862 | 862 e120 1b | 4 / 4 | 4 / 4 | 1 -> 1 |
| 864 | 864 e480 1b; 864 Jevíčko e480 1b | 3 / 4 | 3 / 4 | 2 -> 2 |
| 865 | 865 e120 1b | 4 / 4 | 4 / 4 | 1 -> 1 |
| 881 | 881 e60 1b | 6 / 5 | 8 / 8 | 1 -> 1 |
| 883 | 883 e120 1b | 4 / 4 | 4 / 4 | 1 -> 1 |
| 884 | 884 e480 1b | 3 / 3 | 3 / 3 | 1 -> 1 |
| MHD Polička 1 | MHD Polička 1 + 2 + 3 e240 1b | 2 / 0 | 4 / 0 | 1 -> 1 |
| MHD Polička 2 | on MHD Polička 1 | 1 / 0 | 2 / 0 | 0 -> 0 |
| MHD Polička 3 | on MHD Polička 1 | 1 / 0 | 2 / 0 | 0 -> 0 |
| MHD Litomyšl | MHD Litomyšl e360 1b | 4 / 2 | 4 / 1 | 1 -> 1 |
| 721852 | 721852 e480 1b | 0 / 0 | 1 / 1 | 1 -> 1 |
| 680075 | 680075 e480 2b | 1 / 1 | 1 / 1 | 0 -> 2 |

12 Dec: 850 also ran 851, 824 and 827 shared their buses, 864 + 861 ran a trip of 861.

## Line by line

### 036

Real: Svitavy, railway station - Hradec Králové, Terminál HD 12:05 13:05 14:05 15:05 17:05; Hradec Králové, Terminál HD - Svitavy, railway station 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:35. Buses out at once: 4.

- 036, every 60, 4 buses: Svitavy, railway station - Hradec Králové, Terminál HD 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 (108 min); Hradec Králové, Terminál HD - Svitavy, railway station 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 (109 min)

More than 15 minutes from a slot: 19:35 Hradec Králové, Terminál HD - Svitavy, railway station (30 min). Kept: plain, hourly, exact at both ends. Hradec Králové sends eight buses, so the hour is needed; Svitavy has five.

### 800

Real: Svitavy - Jevíčko, náměstí 12:05 13:32 14:08 15:05 16:05 17:05 18:05; Jevíčko, náměstí - Svitavy 12:50 13:50 14:48 15:55 16:50 18:53; Jevíčko, náměstí - Biskupice, Zálesí 15:03; Biskupice, Zálesí - Jevíčko, náměstí 15:14; Jevíčko, náměstí - Moravská Třebová 17:50. Buses out at once: 4.

- 800, every 60, 3 buses: Jevíčko, náměstí - Svitavy 12:50 13:50 14:50 15:50 16:50 17:50 18:50 19:50 (64 min); Svitavy - Jevíčko, náměstí 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 (65 min)
- 800 Biskupice, every 480, 1 bus: Jevíčko, náměstí - Biskupice, Zálesí 15:03 (11 min); Biskupice, Zálesí - Jevíčko, náměstí 15:14 (13 min)

More than 15 minutes from a slot: 13:32 Svitavy - Jevíčko, náměstí (27 min). Kept. 128 minutes of driving a round: three buses are the fewest. 800 Biskupice stays a line of its own: three stops with no other bus, one real trip, exact.

### 801

Real: Svitavy - Litomyšl 12:55 13:25 15:05; Litomyšl - Svitavy, railway station 13:10 15:20 16:20 17:15; Litomyšl - Svitavy 14:10 14:35 15:35 18:40; Svitavy, railway station - Litomyšl 14:12 16:12 17:12 18:12. Buses out at once: 3.

- 801, every 60, 2 buses: Litomyšl - Svitavy, railway station 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20 (36 min); Svitavy, railway station - Litomyšl 12:12 13:12 14:12 15:12 16:12 17:12 18:12 19:12 (37 min)

More than 15 minutes from a slot: 12:55 Svitavy - Litomyšl (22 min); 18:40 Litomyšl - Svitavy (20 min). Kept.

### 802

Real: Svitavy - Radiměř, točna 12:57 15:04 16:35 18:19; Radiměř, točna - Svitavy 13:33 15:43 17:08. Buses out at once: 2.

- 802, every 480, 1 bus: Svitavy - Radiměř, točna 12:57 15:04 16:35 18:19 (32 min); Radiměř, točna - Svitavy 13:33 15:43 17:08 19:43 (31 min)

Exact: three trips back. The fourth value back (11:43 = 19:43) is the trip whose bus runs the 12:57 out; all seven real trips are typed (12 Dec: six).

### 803

Real: Svitavy - Kamenná Horka, horní 13:05 15:15 17:35; Kamenná Horka, horní - Svitavy 13:25 15:35 17:55. Buses out at once: 1.

- 803, every 480, 1 bus: Svitavy - Kamenná Horka, horní 13:05 15:15 17:35 (18 min); Kamenná Horka, horní - Svitavy 13:25 15:35 17:55 (18 min)

Kept: exact.

### 804

Real: Bohuňov, náves - Svitavy 12:49 15:44 18:14; Svitavy - Bohuňov, náves 14:45 17:14 19:30. Buses out at once: 1.

- 804, every 480, 1 bus: Svitavy - Bohuňov, náves 14:45 17:14 19:30 (40 min); Bohuňov, náves - Svitavy 12:49 15:44 18:14 (40 min)

Exact: three trips each way, all six on their minutes, one bus. The road past Hradec has a fourth real bus from Svitavy, the 11:52, which comes there after noon; every 120 would give four each way and meet two of the six minutes.

### 805

Real: Svitavy - Česká Třebová, Terminál Jana Pernera 12:05 15:05 17:05; Česká Třebová, Terminál Jana Pernera - Svitavy 14:10 16:20 18:15. Buses out at once: 1.

- 805, every 240, 1 bus: Svitavy - Česká Třebová, Terminál Jana Pernera 13:05 17:05 (45 min); Česká Třebová, Terminál Jana Pernera - Svitavy 14:10 18:10 (45 min); Svitavy - Česká Třebová, Terminál Jana Pernera 15:05 19:05 (45 min); Česká Třebová, Terminál Jana Pernera - Svitavy 12:20 16:20 (40 min)

More than 15 minutes from a slot: 12:05 Svitavy - Česká Třebová, Terminál Jana Pernera (60 min). 12 Dec: every 120, by Třebovice out and straight back, so Opatovec had no bus to or from Opatov and Česká Třebová. Every 240 with four rows, one bus, the two roads in turn: four each way for three. 17:05, 14:10, 15:05 and 16:20 are exact, 18:15 is five minutes off, 12:05 an hour. Turns 20, 10, 30 and 5 minutes.

### 808

Real: Svitavy - Dětřichov, Víska 12:36 13:35 14:35 16:08 18:05; Dětřichov, Víska - Svitavy 13:01 14:01 15:01 16:34 18:31. Buses out at once: 2.

- 808, every 90, 1 bus: Svitavy - Dětřichov, Víska 13:08 14:38 16:08 17:38 19:08 (25 min); Dětřichov, Víska - Svitavy 12:04 13:34 15:04 16:34 18:04 19:34 (24 min)

More than 15 minutes from a slot: 12:36 Svitavy - Dětřichov, Víska (32 min); 13:01 Dětřichov, Víska - Svitavy (33 min); 13:35 Svitavy - Dětřichov, Víska (27 min); 14:01 Dětřichov, Víska - Svitavy (27 min); 18:05 Svitavy - Dětřichov, Víska (27 min); 18:31 Dětřichov, Víska - Svitavy (27 min). Kept as on 12 Dec, every 90. Opatovec has seven real buses from Svitavy: five of 808, one of 805, one of 910; typed are five of 808 and two of 805.

### 809

Real: Svojanov, rozcestí - Svitavy 12:40 15:27 16:47 18:37; Svitavy - Svojanov, rozcestí 12:42 14:39 16:19 17:42. Buses out at once: 2.

- 809, every 120, 1 bus: Svitavy - Svojanov, rozcestí 13:45 15:45 17:45 19:45 (48 min); Svojanov, rozcestí - Svitavy 12:40 14:40 16:40 18:40 (40 min)

More than 15 minutes from a slot: 12:42 Svitavy - Svojanov, rozcestí (57 min); 14:39 Svitavy - Svojanov, rozcestí (54 min); 15:27 Svojanov, rozcestí - Svitavy (47 min); 16:19 Svitavy - Svojanov, rozcestí (34 min). 12 Dec: every 180, two or three each way. Four real each way: every 120, one bus (88 minutes of driving). Out by Banín (three of four), back straight (three of four); the 16:47 back by Banín and the 14:39 out by Radiměř, obecní úřad have no row of their own: one trip each, both villages have 802, 804 and 853.

### 811

Real: Svitavy - Litomyšl 12:25 13:15 14:20 15:15 16:20 17:20 18:20; Litomyšl - Svitavy 12:45 13:55 14:55 16:00; Litomyšl - Čistá, pohostinství 14:15; Čistá, pohostinství - Litomyšl 14:27; Litomyšl - Svitavy, railway station 17:00; Litomyšl - Karle, škola 17:55 19:20. Buses out at once: 4.

- 811, every 120, 1 bus: Svitavy - Litomyšl 12:20 14:20 16:20 18:20 (51 min); Litomyšl - Svitavy 13:13 15:13 17:13 19:13 (52 min)
- 811 Vendolí, every 120, 1 bus: Svitavy - Litomyšl 13:15 15:15 17:15 19:15 (55 min); Litomyšl - Svitavy 12:12 14:12 16:12 18:12 (58 min)

More than 15 minutes from a slot: 12:45 Litomyšl - Svitavy (28 min); 13:55 Litomyšl - Svitavy (17 min); 14:27 Čistá, pohostinství - Litomyšl (30 min); 14:55 Litomyšl - Svitavy (18 min); 17:55 Litomyšl - Karle, škola (17 min). 12 Dec: one line every 120 with four rows, 3 buses. Now two plain lines every 120, one bus each: Litomyšl moves from :00 to :12-:13. Trstěnice, škola, Vendolí, točna and two more stops in Vendolí are only on 811: 811 Vendolí goes round by točna both ways, back on the road of trip 42 (Litomyšl 11:52, 58 minutes).

### 850

Real: Brněnec, Moravská Chrastová, pošta - Svitavy 12:25 16:18; Březová nad Svitavou, railway station - Svitavy 14:20 17:51; Svitavy - Brněnec, Moravská Chrastová, pošta 14:34 15:37 17:42 19:32. Buses out at once: 2.

- 850, every 90, 1 bus: Svitavy - Brněnec, Moravská Chrastová, pošta 12:35 14:05 15:35 17:05 18:35 (40 min); Brněnec, Moravská Chrastová, pošta - Svitavy 13:21 14:51 16:21 17:51 19:21 (39 min)

More than 15 minutes from a slot: 12:25 Brněnec, Moravská Chrastová, pošta - Svitavy (34 min); 14:20 Březová nad Svitavou, railway station - Svitavy (36 min); 14:34 Svitavy - Brněnec, Moravská Chrastová, pošta (29 min); 17:42 Svitavy - Brněnec, Moravská Chrastová, pošta (37 min); 19:32 Svitavy - Brněnec, Moravská Chrastová, pošta (33 min). 12 Dec: joined with 851 both ways, 2 buses. Apart they also need 2, with every real trip of both typed, so they are apart. Four real each way would be every 120; the road Svitavy - Březová has eleven real buses out (851 seven), and with 851 every 90 only every 90 on 850 keeps ten. Same bus. It leaves Svitavy 34 minutes after one 851 and 56 before the next: mean wait Svitavy - Březová 23 minutes out and 22 back. Exactly in the middle it would be 22 and 22, but the real 15:37 and 16:18 would be ten minutes off.

### 851

Real: Svitavy - Brněnec, Moravská Chrastová, pošta 12:37 15:10 18:32; Březová nad Svitavou, railway station - Svitavy 12:41; Svitavy - Březová nad Svitavou, railway station 13:30 16:32; Brněnec, Moravská Chrastová, pošta - Svitavy 13:55 14:45 16:55; Svitavy - Březová nad Svitavou, náměstí 15:32. Buses out at once: 2.

- 851, every 90, 1 bus: Svitavy - Brněnec, Moravská Chrastová, pošta 12:01 13:31 15:01 16:31 18:01 19:31 (42 min); Brněnec, Moravská Chrastová, pošta - Svitavy 12:45 14:15 15:45 17:15 18:45 (39 min)

More than 15 minutes from a slot: 12:37 Svitavy - Brněnec, Moravská Chrastová, pošta (36 min); 13:55 Brněnec, Moravská Chrastová, pošta - Svitavy (20 min); 14:45 Brněnec, Moravská Chrastová, pošta - Svitavy (30 min); 15:32 Svitavy - Březová nad Svitavou, náměstí (31 min); 16:55 Brněnec, Moravská Chrastová, pošta - Svitavy (20 min); 18:32 Svitavy - Brněnec, Moravská Chrastová, pošta (31 min). Six leave Svitavy and four come back: buses sleep at Březová. Every 90 gives six and five with one bus that is always on the road; every 80 needs two. In Pohledy seven real buses come from Svitavy (the 11:42 after noon) and six are typed: a bus going home.

### 852

Real: Brněnec, Moravská Chrastová, pošta - Študlov, točna 12:30 15:45 18:30; Študlov, točna - Březová nad Svitavou, náměstí 12:45; Březová nad Svitavou, náměstí - Študlov, točna 14:40; Študlov, točna - Brněnec, Moravská Chrastová, pošta 15:00 16:10. Buses out at once: 1.

- 852, every 480, 1 bus: Březová nad Svitavou, náměstí - Študlov, točna 12:25 14:40 15:40 18:25 (18 min); Študlov, točna - Březová nad Svitavou, náměstí 12:45 15:00 16:10 18:45 (17 min)

Exact: all seven real trips on their minutes, one bus; the fourth value back (18:45) is the bus of the 18:30 going home. Runs from and to Březová, the real end of one trip each way.

### 853

Real: Březová nad Svitavou, náměstí - Bohuňov, náves 12:03 14:40 17:30; Bohuňov, náves - Březová nad Svitavou, náměstí 12:45 15:50; Březová nad Svitavou, náměstí - Vítějeves, zdravotní středisko 13:15; Vítějeves, zdravotní středisko - Březová nad Svitavou, náměstí 13:56; Březová nad Svitavou, náměstí - Svojanov, rozcestí 16:20. Buses out at once: 2.

- 853, every 90, 1 bus: Březová nad Svitavou, náměstí - Bohuňov, náves 13:17 14:47 16:17 17:47 19:17 (48 min); Bohuňov, náves - Březová nad Svitavou, náměstí 12:42 14:12 15:42 17:12 18:42 (33 min)

More than 15 minutes from a slot: 12:03 Březová nad Svitavou, náměstí - Bohuňov, náves (16 min); 13:56 Vítějeves, zdravotní středisko - Březová nad Svitavou, náměstí (22 min); 17:30 Březová nad Svitavou, náměstí - Bohuňov, náves (17 min). 12 Dec: every 480, two each way for five and three. Every 90 gives five each way with one bus. Lavičné and Banín stay on it. The 16:20 goes on from Svojanov as 809 at 16:47: everyone gets off there, both are typed on their own lines.

### 880

Real: Moravská Třebová - Svitavy 12:20 13:20 14:20 15:22 16:20 17:20 18:27; Svitavy - Moravská Třebová 13:03 14:03 15:05 16:03 18:03 19:03. Buses out at once: 2.

- 880 + 882, every 60, 2 buses: Svitavy - Moravská Třebová 12:03 13:03 14:03 15:03 16:03 17:03 18:03 19:03 (38 min); Moravská Třebová - Moravská Třebová 12:48 13:48 14:48 15:48 16:48 17:48 18:48 19:48 (28 min); Moravská Třebová - Svitavy 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20 (38 min)

Kept joined, three rows, 2 buses. Apart 880 every 60 needs 2 and 882 every 90 one more. All 18 real trips have a slot.

### 882

Real: Moravská Třebová - Moravská Třebová 12:16 13:48 14:48 15:48 16:48. Buses out at once: 1.


More than 15 minutes from a slot: 12:16 Moravská Třebová - Moravská Třebová (28 min). See 880.

### 910

Real: Lanškroun - Svitavy 12:30 14:30 16:40; Svitavy - Lanškroun 13:35; Svitavy - Anenská Studánka, rozcestí 15:35. Buses out at once: 1.

- 910 Luková, every 120, 1 bus: Svitavy - Lanškroun 13:35 15:35 17:35 19:35 (45 min); Lanškroun - Svitavy 12:30 14:30 16:30 18:30 (55 min)

Only the slow line is here. The fast trips (Svitavy 14:05, 15:05, 16:05, 18:05; Lanškroun 13:20, 14:20, 15:20) are the through line 910 + 870 on Orlickoústecko: three of them run on as 870 with passengers on board (through-links.tsv); they are not counted here. By Luková two out and three back, two hours apart in reality: every 120 kept, one bus. The exact form would need a third departure from Svitavy that does not exist.

### 814

Real: Vysoké Mýto - Holice 12:45 17:50; Holice - Vysoké Mýto 12:48 13:48 18:48; Litomyšl - Pardubice, Hlavní nádraží 14:25; Pardubice, Hlavní nádraží - Litomyšl 15:53 17:18. Buses out at once: 2.

- 814, every 480, 2 buses: Litomyšl - Pardubice, Hlavní nádraží 14:25 19:20 (90 min); Pardubice, Hlavní nádraží - Litomyšl 15:53 17:18 (77 min)
- 814 Holice, every 160, 1 bus: Vysoké Mýto - Holice 12:45 15:25 18:05 (27 min); Holice - Vysoké Mýto 13:31 16:11 18:51 (26 min)

More than 15 minutes from a slot: 12:48 Holice - Vysoké Mýto (43 min); 13:48 Holice - Vysoké Mýto (17 min). Exact for Pardubice: one out and two back, 85 minutes apart, so two buses; the second trip out is the real 11:20. The short trips every 160 with one bus: exact they would need two. One bus more than 12 Dec.

### 816

Real: Litomyšl - Proseč, náměstí 12:40 13:45 15:00 15:50 16:55 17:40 18:50; Proseč, náměstí - Litomyšl 12:45 13:35 14:45 15:40 16:35 17:35 18:35 19:35; Litomyšl - Desná, obecní úřad 13:15 14:10; Desná, obecní úřad - Litomyšl 13:38 14:33; Litomyšl - Poříčí u Litomyšle 15:23; Poříčí u Litomyšle - Litomyšl 15:53; Litomyšl - Budislav, hasičská zbrojnice 16:20 19:55. Buses out at once: 3.

- 816, every 120, 1 bus: Litomyšl - Proseč, náměstí 12:00 14:00 16:00 18:00 (35 min); Proseč, náměstí - Litomyšl 12:38 14:38 16:38 18:38 (46 min)
- 816 Desná, every 120, 1 bus: Litomyšl - Proseč, náměstí 12:50 14:50 16:50 18:50 (34 min); Proseč, náměstí - Litomyšl 13:35 15:35 17:35 19:35 (38 min)
- 816 Budislav, every 120, 1 bus: Litomyšl - Budislav, hasičská zbrojnice 13:23 15:23 17:23 19:23 (25 min); Budislav, hasičská zbrojnice - Litomyšl 12:29 14:29 16:29 18:29 (23 min)

More than 15 minutes from a slot: 16:20 Litomyšl - Budislav, hasičská zbrojnice (20 min); 17:40 Litomyšl - Proseč, náměstí (17 min). Three lines every 120, one bus each. The two ways to Proseč (four real by Horní Újezd, three by Desná) are apart; back all but one real trips go by Horní Újezd. 816 comes back by Václavky as the real 12:45 does. It leaves Litomyšl at :00: at :48 it would leave three minutes after 824 all afternoon, on the same road to Poříčí (mean wait Litomyšl - Horní Újezd 53 minutes, now 44, really 38). The short trips to Desná, Poříčí and Budislav are one line to their farthest end, Budislav.

### 818

Real: Choceň, kino - Litomyšl 12:31 18:31; Litomyšl - Choceň, railway station 12:55 13:55 14:54 15:54 18:22; Choceň, railway station - Litomyšl 13:36 14:36 15:36 16:36 17:43 19:45; Litomyšl - Choceň, kino 16:55. Buses out at once: 2.

- 818, every 60, 2 buses: Litomyšl - Choceň, railway station 12:55 13:55 14:55 15:55 16:55 17:55 18:55 19:55 (34 min); Choceň, railway station - Litomyšl 12:36 13:36 14:36 15:36 16:36 17:36 18:36 19:36 (34 min)

More than 15 minutes from a slot: 18:22 Litomyšl - Choceň, railway station (27 min). Kept. Choceň, kino (three trips) is a coverage exception: with it the Choceň departure would move from the real :36 to :41.

### 819

Real: Nové Hrady, náměstí - Litomyšl 12:20 14:10 15:25 16:32 17:20; Litomyšl - Nové Hrady, náměstí 12:50 14:25 15:20 16:25 17:20 19:55. Buses out at once: 2.

- 819, every 120, 1 bus: Litomyšl - Nové Hrady, náměstí 13:20 15:20 17:20 19:20 (67 min); Nové Hrady, náměstí - Litomyšl 12:32 14:32 16:32 18:32 (44 min)
- 819 Haberka, every 120, 1 bus: Litomyšl - Nové Hrady, náměstí 12:25 14:25 16:25 18:25 (49 min); Nové Hrady, náměstí - Litomyšl 13:20 15:20 17:20 19:20 (28 min)

More than 15 minutes from a slot: 12:50 Litomyšl - Nové Hrady, náměstí (25 min); 14:10 Nové Hrady, náměstí - Litomyšl (22 min); 19:55 Litomyšl - Nové Hrady, náměstí (30 min). Kept: two plain lines, one bus each; every stop has its real direction.

### 901

Real: Ústí nad Orlicí - Litomyšl 12:28 13:28 14:28 15:28 16:31 18:31; Litomyšl - Ústí nad Orlicí 12:40 13:41 14:38 15:41 16:40 17:45 19:30; Litomyšl - Vlčkov 13:45 15:45; Vlčkov - Litomyšl 14:00 16:00; Ústí nad Orlicí - Sloupnice 17:25. Buses out at once: 4.

- 901, every 60, 2 buses: Litomyšl - Ústí nad Orlicí 12:36 13:36 14:36 15:36 16:36 17:36 18:36 19:36 (53 min); Ústí nad Orlicí - Litomyšl 12:31 13:31 14:31 15:31 16:31 17:31 18:31 19:31 (51 min)
- 901 Vlčkov, every 480, 1 bus: Litomyšl - Vlčkov 13:45 15:45 (15 min); Vlčkov - Litomyšl 14:00 16:00 (15 min)

Every 60 as before, with 2 buses instead of 3: Litomyšl :41 to :36, Ústí nad Orlicí :28 to :31. 901 Vlčkov: exact for two trips each way (12 Dec: every 120).

### 921

Real: Litomyšl - Vysoké Mýto 12:08 12:45 13:19 13:48 15:10 16:18 17:25 18:23; Vysoké Mýto - Litomyšl 12:25 12:50 14:35 15:55 17:18 17:50 19:05. Buses out at once: 3.

- 921, every 120, 1 bus: Vysoké Mýto - Litomyšl 13:18 15:18 17:18 19:18 (28 min); Litomyšl - Vysoké Mýto 12:18 14:18 16:18 18:18 (32 min)
- 921 Nová Sídla, every 120, 1 bus: Vysoké Mýto - Litomyšl 12:32 14:32 16:32 18:32 (51 min); Litomyšl - Vysoké Mýto 13:25 15:25 17:25 19:25 (41 min)

More than 15 minutes from a slot: 12:45 Litomyšl - Vysoké Mýto (27 min); 12:50 Vysoké Mýto - Litomyšl (18 min); 13:48 Litomyšl - Vysoké Mýto (23 min); 15:55 Vysoké Mýto - Litomyšl (37 min); 17:50 Vysoké Mýto - Litomyšl (32 min). 12 Dec: two of four and five real trips by Nová Sídla. Now two lines every 120, one bus each. The way out has both Horky and Morašice as the real 12:50. Nová Sídla has four from Vysoké Mýto for five: a fifth (every 90) needs a second bus.

### 824

Real: Polička - Litomyšl 12:50 14:50 16:45 18:55; Litomyšl - Polička 12:50 14:50 17:30. Buses out at once: 2.

- 824, every 120, 1 bus: Polička - Litomyšl 12:50 14:50 16:50 18:50 (50 min); Litomyšl - Polička 13:45 15:45 17:45 19:45 (53 min)
- 824 Krásnoves, every 480, 1 bus: Polička - Litomyšl 16:45 (40 min); Litomyšl - Polička 17:30 (53 min)

More than 15 minutes from a slot: 12:50 Litomyšl - Polička (55 min); 14:50 Litomyšl - Polička (55 min). 12 Dec: joined with 827, changing number at Litomyšl and Polička. Now 824 every 120 by Desná, the road of three of the four trips from Polička, and the fourth with the real 17:30 back on a line of its own for Krásnoves. Two buses, as the real trips need. The 16:50 slot leaves five minutes after the 16:45.

### 825

Real: Polička - Litomyšl 12:35 13:35 13:55 14:35 15:35; Litomyšl - Polička 14:03 15:03 16:10 19:03. Buses out at once: 2.

- 825, every 60, 1 bus: Polička - Litomyšl 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 (21 min); Litomyšl - Polička 12:03 13:03 14:03 15:03 16:03 17:03 18:03 19:03 (21 min)

More than 15 minutes from a slot: 13:55 Polička - Litomyšl (20 min). Kept: hourly at the real minutes. Every 90 would do for five and four real trips; same bus.

### 827

Real: Litomyšl - Polička 12:05 13:00 13:45 14:15 14:45 15:45 16:55 17:45 19:50; Polička - Litomyšl 13:25 14:05 15:45 16:35 17:40; Polička - Široký Důl, kulturní dům 14:55; Široký Důl, kulturní dům - Polička 15:10. Buses out at once: 3.

- 827, every 120, 1 bus: Polička - Litomyšl 12:35 14:35 16:35 18:35 (42 min); Litomyšl - Polička 13:48 15:48 17:48 19:48 (40 min)
- 827 Střítež, every 120, 1 bus: Polička - Litomyšl 13:45 15:45 17:45 19:45 (42 min); Litomyšl - Polička 12:55 14:55 16:55 18:55 (40 min)

More than 15 minutes from a slot: 12:05 Litomyšl - Polička (17 min); 13:25 Polička - Litomyšl (20 min); 14:05 Polička - Litomyšl (20 min); 14:15 Litomyšl - Polička (27 min); 14:55 Polička - Široký Důl, kulturní dům (20 min). Nine real from Litomyšl, five to it, a short pair to Široký Důl. Two lines every 120 that take turns: eight each way, one bus each. The 12:05 from Litomyšl goes back through Sebranice and Lezník, the road of 824 and 825, so Široký Důl has eight from Litomyšl, as typed. All by Flídr or by Střítež alone would leave the other stops with MHD Polička only.

### 828

Real: Polička - Svitavy 12:10 12:40 13:40 14:10 14:40 16:40; Svitavy, railway station - Polička 12:15 14:15 16:15 18:15 19:15; Svitavy - Polička 13:10 13:55 14:55 15:20 15:55 17:10; Polička - Svitavy, railway station 13:10 15:10 17:10. Buses out at once: 3.

- 828, every 80, 1 bus: Polička - Svitavy 12:40 14:00 15:20 16:40 18:00 19:20 (23 min); Svitavy - Polička 13:13 14:33 15:53 17:13 18:33 19:53 (21 min)
- 828 Pomezí, every 80, 1 bus: Polička - Svitavy, railway station 13:10 14:30 15:50 17:10 18:30 19:50 (36 min); Svitavy, railway station - Polička 12:35 13:55 15:15 16:35 17:55 19:15 (33 min)

More than 15 minutes from a slot: 12:10 Polička - Svitavy (20 min); 12:15 Svitavy, railway station - Polička (20 min); 13:40 Polička - Svitavy (20 min); 14:55 Svitavy - Polička (22 min); 16:15 Svitavy, railway station - Polička (20 min). 12 Dec: one line every 60 with four rows, 16 each way for 9 and 11 real, 3 buses. Two lines every 80 give 12 each way with 2 buses; the five trips by Pomezí have six slots, the four and six straight ones six.

### 830

Real: Hradec Králové, Terminál HD - Polička 13:25. Buses out at once: 1.

- 830, every 480, 1 bus: Hradec Králové, Terminál HD - Polička 13:25 (169 min); Polička - Hradec Králové, Terminál HD untimed (164 min)

Kept: one real afternoon trip, exact; the bus goes back untimed.

### 833

Real: Polička - Telecí, Lukásova lípa 13:37 15:37; Telecí, Lukásova lípa - Polička 14:00 16:00. Buses out at once: 2.

- 833, every 480, 1 bus: Polička - Telecí, Lukásova lípa 13:37 15:37 (22 min); Telecí, Lukásova lípa - Polička 14:00 16:00 (20 min)

12 Dec: every 120, four each way for two real ones. Now exact, one bus.

### 834

Real: Polička - Bohuňov, náves 12:40 14:40 16:40; Bohuňov, náves - Polička 12:45 15:45. Buses out at once: 2.

- 834, every 120, 1 bus: Polička - Bohuňov, náves 12:40 14:40 16:40 18:40 (62 min); Bohuňov, náves - Polička 13:44 15:44 17:44 19:44 (54 min)

More than 15 minutes from a slot: 12:45 Bohuňov, náves - Polička (59 min). The three real departures from Polička are two hours apart; the exact form needs two buses (12:40 out and 12:45 back at the same time). The way back takes the road of the real 12:45 by Modřec, which had no bus from Jedlová towards Polička, and leaves Bohuňov at :44: 62 + 2 + 54 + 2 = 120 minutes, no spare minute.

### 835

Real: Bystré, městský úřad - Polička 13:08 14:23 15:23; Polička - Bystré, městský úřad 13:23 14:53; Polička - Nedvězí, obecní úřad 16:53. Buses out at once: 2.

- 835, every 120, 1 bus: Polička - Bystré, městský úřad 12:53 14:53 16:53 18:53 (27 min); Bystré, městský úřad - Polička 13:23 15:23 17:23 19:23 (24 min)

More than 15 minutes from a slot: 13:23 Polička - Bystré, městský úřad (30 min); 14:23 Bystré, městský úřad - Polička (60 min). 12 Dec: every 90, five each way for three. The exact form needs two buses (13:08 and 13:23), so every 120 with one bus: three real minutes exact. Every 160 would give just three each way with the same bus, but keeps only two of the real minutes.

### 839

Real: Polička - Rohozná, škola 12:50 14:45 16:45 19:05; Rohozná, škola - Polička 12:50 13:25 15:40 17:15; Bohuňov, náves - Polička 14:06; Polička - Bohuňov, náves 15:45. Buses out at once: 2.

- 839, every 120, 1 bus: Polička - Rohozná, škola 12:45 14:45 16:45 18:45 (35 min); Rohozná, škola - Polička 13:25 15:25 17:25 19:25 (24 min)
- 839 Bohuňov, every 480, 1 bus: Polička - Bohuňov, náves 15:45 (50 min); Bohuňov, náves - Polička 14:06 (43 min)

More than 15 minutes from a slot: 12:50 Rohozná, škola - Polička (35 min); 19:05 Polička - Rohozná, škola (20 min). 12 Dec: every 120 to Rohozná only. The same line, and the one trip each way on to Bohuňov on a line of its own, exact: five each way for five. One bus more; the real trips need two.

### 840

Real: Bystré, městský úřad - Polička 12:04 17:04; Olešnice, náměstí - Polička 12:44 14:44 15:44 17:44; Polička - Olešnice, náměstí 13:35 14:35 16:35 19:45; Polička - Bystré, městský úřad 15:35; Polička - Trpín, dolní 17:35. Buses out at once: 2.

- 840, every 60, 2 buses: Polička - Olešnice, náměstí 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 (46 min); Olešnice, náměstí - Polička 12:44 13:44 14:44 15:44 16:44 17:44 18:44 19:44 (42 min)

Kept: hourly at the real :35. The way out now goes round by Trpín, Hlásnice, točna as the real 14:35 (three minutes more, still two buses): on 12 Dec that stop had no bus from Polička.

### 141

Real: Svratka - Polička 12:29 14:27 16:29; Polička - Svratka 12:37 14:37 16:37 18:40; Svratka - Pustá Rybná, hostinec 18:27. Buses out at once: 2.

- 141, every 120, 2 buses: Polička - Svratka 12:37 14:37 16:37 18:37 (56 min); Svratka - Polička 12:29 14:29 16:29 18:29 (56 min)

Minutes kept. The way back now goes by Krásné, as the real 14:27: on 12 Dec Krásné had no bus towards Polička. Six minutes longer, still two buses.

### 861

Real: Moravská Třebová - Jevíčko, náměstí 12:45 13:45 14:40 15:35 16:35 17:35; Jevíčko, náměstí - Moravská Třebová 12:48 13:48 14:48 15:48 16:48 18:45 19:55; Křenov, pošta - Jevíčko, náměstí 16:14. Buses out at once: 3.

- 861 Velké Opatovice, every 120, 1 bus: Moravská Třebová - Jevíčko, náměstí 13:35 15:35 17:35 19:35 (48 min); Jevíčko, náměstí - Moravská Třebová 12:48 14:48 16:48 18:48 (40 min)
- 861 přehrada, every 120, 1 bus: Moravská Třebová - Jevíčko, náměstí 12:35 14:35 16:35 18:35 (40 min); Jevíčko, náměstí - Moravská Třebová 13:48 15:48 17:48 19:48 (37 min)

More than 15 minutes from a slot: 16:14 Křenov, pošta - Jevíčko, náměstí (20 min). Kept: two plain lines, one bus each. By the dam four of the five real trips back have a slot; the stop has eight buses as really (three out and five back).

### 862

Real: Kladky, ZŠ - Jevíčko, náměstí 12:10 16:00 19:10; Jevíčko, náměstí - Víska u Jevíčka, zvonička 13:55; Víska u Jevíčka, zvonička - Jevíčko, náměstí 14:00; Jevíčko, náměstí - Kladky, ZŠ 15:20 17:15 18:50. Buses out at once: 2.

- 862, every 120, 1 bus: Jevíčko, náměstí - Kladky, ZŠ 13:15 15:15 17:15 19:15 (34 min); Kladky, ZŠ - Jevíčko, náměstí 12:00 14:00 16:00 18:00 (35 min)

More than 15 minutes from a slot: 13:55 Jevíčko, náměstí - Víska u Jevíčka, zvonička (40 min); 14:00 Víska u Jevíčka, zvonička - Jevíčko, náměstí (29 min); 18:50 Jevíčko, náměstí - Kladky, ZŠ (25 min); 19:10 Kladky, ZŠ - Jevíčko, náměstí (50 min). 12 Dec: every 240, two each way. Four each way on the road to Víska, three to Kladky: every 120, one bus. The exact form needs two. The way back by Hartinkov, as the 12:10.

### 864

Real: Městečko Trnávka, kulturní dům - Březová nad Svitavou, náměstí 13:25; Březová nad Svitavou, náměstí - Jevíčko, náměstí 13:30; Jevíčko, náměstí - Brněnec, Moravská Chrastová, pošta 14:47; Brněnec, Moravská Chrastová, pošta - Městečko Trnávka, kulturní dům 15:20 17:00; Brněnec, Moravská Chrastová, pošta - Křenov, pošta 15:55; Městečko Trnávka, kulturní dům - Brněnec, Moravská Chrastová, pošta 16:15. Buses out at once: 2.

- 864, every 480, 1 bus: Brněnec, Moravská Chrastová, pošta - Městečko Trnávka, kulturní dům 15:20 17:00 (33 min); Městečko Trnávka, kulturní dům - Brněnec, Moravská Chrastová, pošta 13:25 16:15 (38 min)
- 864 Jevíčko, every 480, 1 bus: Březová nad Svitavou, náměstí - Jevíčko, náměstí 13:30 (72 min); Jevíčko, náměstí - Brněnec, Moravská Chrastová, pošta 14:47 (63 min); Brněnec, Moravská Chrastová, pošta - Křenov, pošta 15:55 (18 min); Křenov, pošta - Březová nad Svitavou, náměstí untimed (22 min)

The run 864 + 861 of 12 Dec (five rows, one bus) is gone: everyone gets off at Křenov, and apart both ways need the same buses. 864 exact, two each way. 864 Jevíčko is the other real bus: 13:30, 14:47 and 15:55 on their minutes, then empty back to Březová. The real 13:25 from Městečko Trnávka goes on to Březová; here one changes at Brněnec. Running it on would push the 17:00 from Brněnec three minutes back.

### 865

Real: Vranová Lhota, obecní úřad - Městečko Trnávka, kulturní dům 12:20 14:52 16:21; Městečko Trnávka, kulturní dům - Městečko Trnávka, Stará Roveň 13:30; Městečko Trnávka, Stará Roveň - Městečko Trnávka, kulturní dům 13:46; Městečko Trnávka, kulturní dům - Vranová Lhota, obecní úřad 14:25 15:15 17:15. Buses out at once: 2.

- 865, every 120, 1 bus: Městečko Trnávka, kulturní dům - Vranová Lhota, obecní úřad 13:15 15:15 17:15 19:15 (39 min); Vranová Lhota, obecní úřad - Městečko Trnávka, kulturní dům 12:21 14:21 16:21 18:21 (38 min)

More than 15 minutes from a slot: 13:46 Městečko Trnávka, Stará Roveň - Městečko Trnávka, kulturní dům (57 min); 14:25 Městečko Trnávka, kulturní dům - Vranová Lhota, obecní úřad (50 min); 14:52 Vranová Lhota, obecní úřad - Městečko Trnávka, kulturní dům (31 min). Kept, but the way back is now the road of the 12:20 by Bohdalov and Stará Roveň: on 12 Dec Stará Roveň had no bus towards Městečko Trnávka (two real).

### 881

Real: Moravská Třebová - Kunčina, Nová Ves, točna 12:43 13:47 14:47 15:50 16:50 17:50; Kunčina, Nová Ves, točna - Moravská Třebová 12:59 14:05 15:05 16:08 18:08. Buses out at once: 2.

- 881, every 60, 1 bus: Moravská Třebová - Kunčina, Nová Ves, točna 12:50 13:50 14:50 15:50 16:50 17:50 18:50 19:50 (17 min); Kunčina, Nová Ves, točna - Moravská Třebová 12:08 13:08 14:08 15:08 16:08 17:08 18:08 19:08 (16 min)

Kept.

### 883

Real: Moravská Třebová - Městečko Trnávka, kulturní dům 12:50 14:35 18:35; Městečko Trnávka, kulturní dům - Moravská Třebová 12:50 13:35 15:15; Moravská Třebová - Malíkov, náves 15:50; Malíkov, náves - Moravská Třebová 16:14. Buses out at once: 2.

- 883, every 120, 1 bus: Moravská Třebová - Městečko Trnávka, kulturní dům 12:35 14:35 16:35 18:35 (30 min); Městečko Trnávka, kulturní dům - Moravská Třebová 13:20 15:20 17:20 19:20 (30 min)

More than 15 minutes from a slot: 12:50 Městečko Trnávka, kulturní dům - Moravská Třebová (30 min); 15:50 Moravská Třebová - Malíkov, náves (45 min); 16:14 Malíkov, náves - Moravská Třebová (48 min). 12 Dec: every 480, two each way for four real. Every 120, four each way, one bus.

### 884

Real: Jevíčko, náměstí - Jevíčko, Zadní Arnoštov 12:25 15:30; Jevíčko, Zadní Arnoštov - Jevíčko, náměstí 12:36 15:38; Jevíčko, náměstí - Jevíčko, léčebna 14:30; Jevíčko, léčebna - Jevíčko, náměstí 14:40. Buses out at once: 2.

- 884, every 480, 1 bus: Jevíčko, náměstí - Jevíčko, Zadní Arnoštov 12:25 14:30 15:30 (11 min); Jevíčko, Zadní Arnoštov - Jevíčko, náměstí 12:38 14:43 15:43 (11 min)

12 Dec: every 120 with four rows, eight trips for three. Now exact, two rows: every trip goes by the sanatorium to Zadní Arnoštov.

### MHD Polička 1

Real: Polička - Polička 13:10 15:30. Buses out at once: 1.

- MHD Polička 1 + 2 + 3, every 240, 1 bus: Polička - Polička 13:10 17:10 (20 min); Polička - Polička 13:45 17:45 (30 min); Polička - Polička 15:05 19:05 (20 min); Polička - Polička 15:30 19:30 (20 min)

Kept joined: three loops with one bus against three lines with three. Four rows. Every 240 instead of 480: the round takes 160 minutes and the bus stood five hours.

### MHD Polička 2

Real: Polička - Polička 13:45. Buses out at once: 1.


See MHD Polička 1.

### MHD Polička 3

Real: Polička - Polička 15:05. Buses out at once: 1.


See MHD Polička 1.

### MHD Litomyšl

Real: Litomyšl - Litomyšl 12:15 13:00 13:15 16:30; Litomyšl - Litomyšl, Pazucha 14:15; Litomyšl, Pazucha - Litomyšl 15:25. Buses out at once: 2.

- MHD Litomyšl, every 360, 1 bus: Litomyšl - Litomyšl 12:15 18:15 (107 min); Litomyšl - Litomyšl, Pazucha 14:15 (69 min); Litomyšl, Pazucha - Litomyšl 15:25 (45 min); Litomyšl - Litomyšl 16:30 (62 min)

More than 15 minutes from a slot: 13:00 Litomyšl - Litomyšl (45 min); 13:15 Litomyšl - Litomyšl (60 min). Kept: one circuit of the one real bus, always on the road. Apart (rings, Záhradí, Pazucha) it would need more buses.

### 721852

Real: none between 12:00 and 20:00 (Olomouc 7:35, Hradec Králové 11:40). Buses out at once: 0.

- 721852, every 480, 1 bus: Olomouc, Tržnice plocha - Hradec Králové, Terminál HD 15:35 (165 min); Hradec Králové, Terminál HD - Olomouc, Tržnice plocha 19:40 (170 min)

Kept: exact, one coach.

### 680075

Real: Praha, Černý Most - Polička 15:00; Polička - Praha, Černý Most 16:45. Buses out at once: 2.

- 680075, every 480, 2 buses: Praha, Černý Most - Polička 15:00 (188 min); Polička - Praha, Černý Most 16:45 (190 min)

New. It runs on Fridays (out), Sundays and holidays (back); read on Fri 18 and Sun 20 Dec 2026 (scope.json, other_days). Exact, two rows. The coach from Praha is at Polička at 18:08 and the trip back leaves at 16:45, so the round does not close with one coach: two.

## Checks

- **simplify_check** (`audit-simplify.txt`): LIMIT 0. STOPS lists one, and only a new name: Velké Opatovice, autobusová stanice is now autobusové stanoviště, as on Blanensko · Boskovicko (861). SWITCH lists 880 + 882 and MHD Polička 1 + 2 + 3; both save buses (2 for 3, 1 for 3). LOST lists the real trips more than 10 minutes from a slot of an interval line; they are under each line above. 828 at 15:10 is "cut short" because its slot 15:20 goes to the bus station and not on to the railway station; 828 Pomezí does. 901 at 13:41 and 15:41 are compared with 901 Vlčkov at :45, the nearest slot; 901 itself runs to Ústí nad Orlicí at :36.
- **thin_both**: at a gap of 2 only 910, whose fast trips are on Orlickoústecko. At 1: 802 (the detour to the Svitavy railway station), 811 (Vendolí, ZD: every second bus goes round by točna), 818 (Choceň, kino), 827 (Lubná, horní: the 12:05 turns there; 824 stops there), 839 (the 12:50 passes Rohozná, obecní úřad twice), 851 (trips that end at the Březová railway station, where 850 stops).
- **village_check** over the four pages: no village of this page is a quarter short. Alone, this page shows Rudoltice and Lanškroun, which have 910 + 870 on Orlickoústecko.
- **settle_check --min 1** over the four pages: every row of this page is one short, for one of these reasons.
  - The window's edge: a trip that leaves before 12:00 and passes later stops after noon counts there. Bělá and Lavičné from Svitavy (804, 11:52), Kukle and Javorník (801, 11:40), Čistá (811, 11:52), Pohledy and Sklené (851, 11:42), Březová from Svitavy ten for eleven, Perálec, Zderaz and Proseč from Pardubice and Chrudim (830/4, 10:45 from Pardubice).
  - Horní Hynčina - Březová shows five for seven: the sixth typed bus gets to Březová at 20:01. Every 80 instead of 90 would need a second bus on 851.
  - Banín to Svitavy three for four: the fourth is the 16:47 of 809, which goes back by Banín; the other three go straight, as here.
  - Nová Sídla from Vysoké Mýto four for five: a fifth needs a second bus.
  - Městečko Trnávka, Rudná and Janůvky to Březová one real trip (864, 13:25): here one changes at Brněnec.
  - Nová Sídla to Morašice is no gap: the bus stops at Sedlišťka before and after Morašice and the script reads the second stop.
- **oneway_check** (each direction on its own): besides the cases above, trips on another road whose stops other rows serve: Radiměř - Rohozná straight (809, 14:39), Horní Újezd - Desná (816), Příluka - Chotovice and Chotovice - Makov, Haberka (819), Lanškroun - Luková straight (910, 16:40), Morašice, škola - Litomyšl, základní školy (921, 14:35), Rohozná - Stašov by obecní úřad (839, 12:50), Choceň, kino; four for five by the dam from Jevíčko (861; the stop has eight buses, as really) and from Široký Důl by Flídr (827; four for three by Střítež); Opatov and Rudoltice, which have 910 + 870.
- **double_check**: 800 + 880 from Svitavy to Moravská Třebová, both at their exact real minutes (:05 and :03): the real buses leave together too. **spacing_check**: the same pair, wait 28 minutes for 27 really; both keep their minutes.
- **kraj_check**: only the buses, which are handed out later; no departure is typed on two pages.
- **Step 4** (`audit-step4.md`): the EMPTY rows are interval lines whose slots stand for uneven real trips; that is the simplified form, and the slots with no real bus are under To check. The one FEWER row is 865 (the 13:30 only goes to Stará Roveň).
- **branch_check**: 851 is read at Březová, where two of its trips end (SLOT-BRANCH); the railway station there is on 850. "Beyond" on 816 Budislav: longer trips that run on have rows of their own. **path_check**: slots whose real trip takes another road; each is on its card. **passing_check**: EACH WAY and ONE WAY list the real trips more than three minutes from a slot; expected on bent lines.
- **check_trips** (`audit-trips.txt`): no real trip is typed twice.
- Fewer than 256 entries a line: the longest list has 145 entries (MHD Litomyšl).

# Method check, Jablonecko, 28 Dec 2026, after the review

Timetable: CIS JŘ export of 25 Dec 2026, service day Tue 12 Jan 2027; town lines from the files of the works at the bus terminal (registers/LBK/2026-12-28/works_2027.md, part 1): the same trips and minutes as the regular files, checked trip by trip, only without Kamenná and Mírové náměstí. Real trips: every trip that leaves its first stop 12:00-20:00. Typed: the departures in the same eight hours. The last column is the typed departure nearest to the trip on the road they share (minutes later +, earlier -).

## Totals

33 public lines with a line of their own and 3 on another card (102, 106, 116), 50 Simutrans lines, 111 rows, 113 typed times, 17 lines every 480, 69 buses. The real trips of 12:00-20:00 need 63 buses when every bus may take any trip that starts in the town where it stands; 53 trips are on the road at once at 14:21. Counted group by group (each family of lines with its own buses) they need 69.

## Line by line

### 115

5 each way to Rychnov beside the Hodkovice bus. The real minutes are on the clock (:00 / :30 out, :15 / :45 back): every 60 at :00 / :43, 1 bus, as the exact form. :43 and not :45, because the 13:45 takes 15 minutes; not :15, because the Hodkovice bus leaves Rychnov at 15:15. Every 80 or 90 moves more trips by 30 minutes. Hodkovice is a shift bus with its own end (ELP): exact.

**115** every 60, 1 bus: Jablonec nad Nisou, autobusové nádraží 12:00 13:00 14:00 15:00 16:00 17:00 18:00 19:00 → Rychnov u Jablonce nad Nisou, nádraží (13 min); Rychnov u Jablonce nad Nisou, nádraží 12:43 13:43 14:43 15:43 16:43 17:43 18:43 19:43 → Jablonec nad Nisou, autobusové nádraží (13 min).  
**115 Hodkovice** every 480, 1 bus: Jablonec nad Nisou, Jablonecké Paseky, ELP 14:12 → Hodkovice nad Mohelkou, autobusové nádraží (44 min); Hodkovice nad Mohelkou, autobusové nádraží 15:05 → Jablonec nad Nisou, Jablonecké Paseky, ELP (30 min).  

Real trips: 6 with an odd number, 6 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:00 Jablonec nad Nisou, autobusové nádraží → Rychnov u Jablonce nad Nisou, nádraží 13:13 (11) | 115, +0 |
| 13:45 Rychnov u Jablonce nad Nisou, nádraží → Jablonec nad Nisou, Jablonecké Paseky, ELP 14:07 (14) | 115 Hodkovice, +90 |
| 14:12 Jablonec nad Nisou, Jablonecké Paseky, ELP → Hodkovice nad Mohelkou, autobusové nádraží 14:56 (13) | 115 Hodkovice, +0 |
| 15:05 Hodkovice nad Mohelkou, autobusové nádraží → Jablonec nad Nisou, autobusové nádraží 15:28 (16) | 115 Hodkovice, +0 |
| 15:30 Jablonec nad Nisou, autobusové nádraží → Rychnov u Jablonce nad Nisou, nádraží 15:43 (15) | 115, -30 |
| 15:45 Rychnov u Jablonce nad Nisou, nádraží → Jablonec nad Nisou, autobusové nádraží 15:58 (18) | 115, -2 |
| 16:01 Jablonec nad Nisou, autobusové nádraží → Rychnov u Jablonce nad Nisou, nádraží 16:13 (17) | 115, -1 |
| 16:15 Rychnov u Jablonce nad Nisou, nádraží → Jablonec nad Nisou, autobusové nádraží 16:28 (20) | 115, +28 |
| 16:31 Jablonec nad Nisou, autobusové nádraží → Rychnov u Jablonce nad Nisou, nádraží 16:43 (19) | 115, +29 |
| 17:15 Rychnov u Jablonce nad Nisou, nádraží → Jablonec nad Nisou, autobusové nádraží 17:28 (22) | 115, +28 |
| 18:01 Jablonec nad Nisou, autobusové nádraží → Rychnov u Jablonce nad Nisou, nádraží 18:13 (21) | 115, -1 |
| 18:15 Rychnov u Jablonce nad Nisou, nádraží → Jablonec nad Nisou, autobusové nádraží 18:28 (24) | 115, +28 |

### 150

Shift bus, 5:23 / 13:23 / 21:23 and 6:13 / 14:13 / 22:13: exact. The extra pair 6:58 / 7:15 is a morning bus. Not joined with 115 Hodkovice: they overlap (14:12 - 14:31).

**150** every 480, 1 bus: Jablonec nad Nisou, autobusové nádraží 13:23 → Hodkovice nad Mohelkou, autobusové nádraží (17 min); Hodkovice nad Mohelkou, autobusové nádraží 14:13 → Jablonec nad Nisou, autobusové nádraží (18 min).  

Real trips: 1 with an odd number, 1 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:23 Jablonec nad Nisou, autobusové nádraží → Hodkovice nad Mohelkou, autobusové nádraží 13:40 (13) | 150, +0 |
| 14:13 Hodkovice nad Mohelkou, autobusové nádraží → Jablonec nad Nisou, autobusové nádraží 14:31 (14) | 150, +0 |

### 151

6 each way at uneven minutes: every 80 gives exactly 6. 12:20 has the smallest distances (25, 25, 0, 0, 20, 25). At 15:00 and 19:00 it leaves with 115; they share four stops.

**151** every 80, 1 bus: Jablonec nad Nisou, autobusové nádraží 12:20 13:40 15:00 16:20 17:40 19:00 → Rádlo, u kostela (14 min); Rádlo, u kostela 12:36 13:56 15:16 16:36 17:56 19:16 → Jablonec nad Nisou, autobusové nádraží (14 min).  

Real trips: 6 with an odd number, 6 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:45 Jablonec nad Nisou, autobusové nádraží → Rádlo, u kostela 12:59 (9) | 151, -25 |
| 13:00 Rádlo, u kostela → Jablonec nad Nisou, autobusové nádraží 13:14 (14) | 151, -24 |
| 14:05 Jablonec nad Nisou, autobusové nádraží → Rádlo, u kostela 14:19 (15) | 151, -25 |
| 14:20 Rádlo, u kostela → Jablonec nad Nisou, autobusové nádraží 14:34 (18) | 151, -24 |
| 15:00 Jablonec nad Nisou, autobusové nádraží → Rádlo, u kostela 15:14 (17) | 151, +0 |
| 15:15 Rádlo, u kostela → Jablonec nad Nisou, autobusové nádraží 15:29 (20) | 151, +1 |
| 16:20 Jablonec nad Nisou, autobusové nádraží → Rádlo, u kostela 16:34 (19) | 151, +0 |
| 16:35 Rádlo, u kostela → Jablonec nad Nisou, autobusové nádraží 16:49 (22) | 151, +1 |
| 17:20 Jablonec nad Nisou, autobusové nádraží → Rádlo, u kostela 17:34 (27) | 151, +20 |
| 17:35 Rádlo, u kostela → Jablonec nad Nisou, autobusové nádraží 17:49 (30) | 151, +21 |
| 18:35 Jablonec nad Nisou, autobusové nádraží → Rádlo, u kostela 18:47 (23) | 151, +25 |
| 18:50 Rádlo, u kostela → Jablonec nad Nisou, autobusové nádraží 19:04 (26) | 151, +26 |

### 341

Hourly :36 / :33 with two buses of 120 minutes, which really take the two roads between Frýdštejn and Jenišovice in turn: two lines every 120. Third bus: 13:03 to Frýdštejn, 13:32 back, 14:03 to Jablonec, 15:06 back, four rows of real trips. The 14:03 goes by Marjánka and the 13:33 by Voděrady (really the other way round), so that both roads have a bus within 30 minutes of every real one; otherwise Sestroňovice and Marjánka had 60 minutes at 13:52. Left off: 15:03 to Frýdštejn (14:33 and 15:33).

**341 Voděrady** every 120, 1 bus: Jablonec nad Nisou, autobusové nádraží 12:36 14:36 16:36 18:36 → Turnov, Na Lukách (48 min); Turnov, Na Lukách 13:33 15:33 17:33 19:33 → Jablonec nad Nisou, autobusové nádraží (48 min).  
**341 Marjánka** every 120, 1 bus: Jablonec nad Nisou, autobusové nádraží 13:36 15:36 17:36 19:36 → Turnov, Na Lukách (48 min); Turnov, Na Lukách 12:33 14:33 16:33 18:33 → Jablonec nad Nisou, autobusové nádraží (48 min).  
**341 Frýdštejn** every 480, 1 bus: Turnov, Na Lukách 13:03 → Frýdštejn, náves (24 min); Frýdštejn, náves 13:32 → Turnov, Na Lukách (22 min); Turnov, Na Lukách 14:03 → Jablonec nad Nisou, autobusové nádraží (48 min); Jablonec nad Nisou, autobusové nádraží 15:06 → Turnov, Na Lukách (48 min).  

Real trips: 9 with an odd number, 10 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:33 Turnov, Na Lukách → Jablonec nad Nisou, autobusové nádraží 13:21 (14) | 341 Marjánka, +0 |
| 12:36 Jablonec nad Nisou, autobusové nádraží → Turnov, Na Lukách 13:24 (13) | 341 Voděrady, +0 |
| 13:03 Turnov, Na Lukách → Frýdštejn, náves 13:27 (44) | 341 Frýdštejn, +0 |
| 13:32 Frýdštejn, náves → Turnov, Na Lukách 13:54 (45) | 341 Frýdštejn, +0 |
| 13:33 Turnov, Na Lukách → Jablonec nad Nisou, autobusové nádraží 14:21 (16) | 341 Voděrady, +0 |
| 13:36 Jablonec nad Nisou, autobusové nádraží → Turnov, Na Lukách 14:24 (15) | 341 Marjánka, +0 |
| 14:03 Turnov, Na Lukách → Jablonec nad Nisou, autobusové nádraží 14:50 (46) | 341 Frýdštejn, +0 |
| 14:33 Turnov, Na Lukách → Jablonec nad Nisou, autobusové nádraží 15:21 (18) | 341 Marjánka, +0 |
| 14:36 Jablonec nad Nisou, autobusové nádraží → Turnov, Na Lukách 15:24 (17) | 341 Voděrady, +0 |
| 15:03 Turnov, Na Lukách → Frýdštejn, náves 15:25 (48) | 341 Voděrady, +30 |
| 15:06 Jablonec nad Nisou, autobusové nádraží → Turnov, Na Lukách 15:54 (47) | 341 Frýdštejn, +0 |
| 15:33 Turnov, Na Lukách → Jablonec nad Nisou, autobusové nádraží 16:21 (20) | 341 Voděrady, +0 |
| 15:36 Jablonec nad Nisou, autobusové nádraží → Turnov, Na Lukách 16:24 (19) | 341 Marjánka, +0 |
| 16:33 Turnov, Na Lukách → Jablonec nad Nisou, autobusové nádraží 17:21 (22) | 341 Marjánka, +0 |
| 16:36 Jablonec nad Nisou, autobusové nádraží → Turnov, Na Lukách 17:22 (21) | 341 Voděrady, +0 |
| 17:33 Turnov, Na Lukách → Jablonec nad Nisou, autobusové nádraží 18:20 (24) | 341 Voděrady, +0 |
| 17:36 Jablonec nad Nisou, autobusové nádraží → Turnov, Na Lukách 18:21 (23) | 341 Marjánka, +0 |
| 18:43 Turnov, Na Lukách → Jablonec nad Nisou, autobusové nádraží 19:24 (26) | 341 Marjánka, -10 |
| 18:48 Jablonec nad Nisou, autobusové nádraží → Turnov, Na Lukách 19:32 (25) | 341 Voděrady, -12 |

### 342

3 each way every two hours: an interval with one value keeps all within 5 minutes with 1 bus. Round with the running times of 15:50 and 14:50 (54 + 55); the 13:45 takes 59 (5 of them standing at Vranové) and the 12:55 58, with these the bus still turns in 1 minute or more. The 15:05 Vranové - Dalešice is 45 minutes or more from a departure: a line of its own, 1 bus, back empty.

**342** every 120, 1 bus: Turnov, Terminál u železniční stanice 13:50 15:50 17:50 19:50 → Jablonec nad Nisou, autobusové nádraží (54 min); Jablonec nad Nisou, autobusové nádraží 12:50 14:50 16:50 18:50 → Turnov, Terminál u železniční stanice (55 min).  
**342 Mukařov** every 480, 1 bus: Malá Skála, Vranové, u sokolovny 15:05 → Dalešice (16 min); Dalešice empty to Malá Skála, Vranové, u sokolovny, 16 min.  

Real trips: 4 with an odd number, 3 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:55 Jablonec nad Nisou, autobusové nádraží → Turnov, Terminál u železniční stanice 13:53 (12) | 342, -5 |
| 13:45 Turnov, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 14:44 (11) | 342, +5 |
| 14:50 Jablonec nad Nisou, autobusové nádraží → Turnov, Terminál u železniční stanice 15:45 (14) | 342, +0 |
| 15:05 Malá Skála, Vranové, u sokolovny → Dalešice 15:21 (15) | 342 Mukařov, +0 |
| 15:50 Turnov, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 16:44 (13) | 342, +0 |
| 16:50 Jablonec nad Nisou, autobusové nádraží → Turnov, Terminál u železniční stanice 17:43 (16) | 342, +0 |
| 17:52 Turnov, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 18:44 (17) | 342, -2 |

### 152

2 each way, 120 minutes apart: every 120, all exact, 1 bus. An every-480 line would need the same bus.

**152** every 120, 1 bus: Hodkovice nad Mohelkou, autobusové nádraží 13:47 15:47 17:47 19:47 → Frýdštejn, náves (10 min); Frýdštejn, náves 12:00 14:00 16:00 18:00 → Hodkovice nad Mohelkou, autobusové nádraží (10 min).  

Real trips: 2 with an odd number, 2 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:47 Hodkovice nad Mohelkou, autobusové nádraží → Frýdštejn, náves 13:57 (3) | 152, +0 |
| 14:00 Frýdštejn, náves → Hodkovice nad Mohelkou, autobusové nádraží 14:10 (4) | 152, +0 |
| 15:47 Hodkovice nad Mohelkou, autobusové nádraží → Frýdštejn, náves 15:57 (5) | 152, +0 |
| 16:00 Frýdštejn, náves → Hodkovice nad Mohelkou, autobusové nádraží 16:10 (6) | 152, +0 |

### 141

22 out and 21 back (at Fügnerova and at the Jablonec bus station), 17 of them by Jablonecké Paseky out. The clock is :05 / :35 at Fügnerova by Jablonecké Paseky all day and :20 / :50 beside it 13:20 - 17:10: every 30 and every 60 between them, 24 each way. Every 20 for all loses the minutes; the second line every 80 would need 1 bus instead of 2, but runs into the first one every four hours. Slowest run 50 minutes: still 4 buses. Road of trips 43 and 40, which call at Nad Lukášovem and Koruna in the same time.

**141** every 30, 4 buses: Liberec, autobusové nádraží 12:25 12:55 13:25 13:55 14:25 14:55 15:25 15:55 16:25 16:55 17:25 17:55 18:25 18:55 19:25 19:55 → Jablonec nad Nisou, autobusové nádraží (45 min); Jablonec nad Nisou, autobusové nádraží 12:20 12:50 13:20 13:50 14:20 14:50 15:20 15:50 16:20 16:50 17:20 17:50 18:20 18:50 19:20 19:50 → Liberec, autobusové nádraží (43 min).  
**141 Jablonex** every 60, 2 buses: Liberec, Fügnerova 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20 → Jablonec nad Nisou, autobusové nádraží (27 min); Jablonec nad Nisou, autobusové nádraží 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 → Liberec, Fügnerova (30 min).  

Real trips: 21 with an odd number, 21 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:20 Jablonec nad Nisou, autobusové nádraží → Liberec, autobusové nádraží 13:03 (40) | 141, +0 |
| 12:35 Liberec, Fügnerova → Jablonec nad Nisou, autobusové nádraží 13:07 (35) | 141, +0 |
| 12:50 Jablonec nad Nisou, autobusové nádraží → Liberec, autobusové nádraží 13:31 (42) | 141, +0 |
| 12:55 Liberec, autobusové nádraží → Jablonec nad Nisou, autobusové nádraží 13:37 (37) | 141, +0 |
| 13:20 Jablonec nad Nisou, autobusové nádraží → Liberec, autobusové nádraží 14:01 (44) | 141, +0 |
| 13:20 Liberec, Fügnerova → Jablonec nad Nisou, autobusové nádraží 13:47 (91) | 141 Jablonex, +0 |
| 13:25 Liberec, autobusové nádraží → Jablonec nad Nisou, autobusové nádraží 14:07 (39) | 141, +0 |
| 13:40 Jablonec nad Nisou, autobusové nádraží → Liberec, Fügnerova 14:10 (46) | 141 Jablonex, +0 |
| 13:40 Liberec, autobusové nádraží → Jablonec nad Nisou, autobusové nádraží 14:22 (41) | 141, -15 |
| 13:50 Jablonec nad Nisou, autobusové nádraží → Liberec, Fügnerova 14:25 (48) | 141, +0 |
| 13:55 Liberec, autobusové nádraží → Jablonec nad Nisou, autobusové nádraží 14:40 (43) | 141, +0 |
| 14:10 Jablonec nad Nisou, autobusové nádraží → Liberec, Fügnerova 14:40 (84) | 141, +10 |
| 14:20 Liberec, Fügnerova → Jablonec nad Nisou, autobusové nádraží 14:52 (45) | 141 Jablonex, +0 |
| 14:20 Jablonec nad Nisou, autobusové nádraží → Liberec, Fügnerova 14:57 (50) | 141, +0 |
| 14:35 Liberec, Fügnerova → Jablonec nad Nisou, autobusové nádraží 15:07 (47) | 141, +0 |
| 14:40 Jablonec nad Nisou, autobusové nádraží → Liberec, Fügnerova 15:10 (86) | 141 Jablonex, +0 |
| 14:50 Liberec, Fügnerova → Jablonec nad Nisou, autobusové nádraží 15:22 (49) | 141, -15 |
| 14:50 Jablonec nad Nisou, autobusové nádraží → Liberec, Fügnerova 15:25 (52) | 141, +0 |
| 15:05 Liberec, Fügnerova → Jablonec nad Nisou, autobusové nádraží 15:40 (51) | 141, +0 |
| 15:10 Jablonec nad Nisou, autobusové nádraží → Liberec, Fügnerova 15:40 (88) | 141, +10 |
| 15:20 Liberec, Fügnerova → Jablonec nad Nisou, autobusové nádraží 15:47 (53) | 141 Jablonex, +0 |
| 15:20 Jablonec nad Nisou, autobusové nádraží → Liberec, autobusové nádraží 16:01 (54) | 141, +0 |
| 15:35 Liberec, Fügnerova → Jablonec nad Nisou, autobusové nádraží 16:07 (55) | 141, +0 |
| 15:40 Jablonec nad Nisou, autobusové nádraží → Liberec, Fügnerova 16:10 (94) | 141 Jablonex, +0 |
| 15:50 Jablonec nad Nisou, autobusové nádraží → Liberec, autobusové nádraží 16:31 (56) | 141, +0 |
| 15:50 Liberec, autobusové nádraží → Jablonec nad Nisou, autobusové nádraží 16:37 (57) | 141, +5 |
| 15:50 Liberec, Fügnerova → Jablonec nad Nisou, autobusové nádraží 16:17 (87) | 141, -15 |
| 16:20 Jablonec nad Nisou, autobusové nádraží → Liberec, autobusové nádraží 17:01 (58) | 141, +0 |
| 16:20 Liberec, autobusové nádraží → Jablonec nad Nisou, autobusové nádraží 17:10 (59) | 141, +5 |
| 16:20 Liberec, Fügnerova → Jablonec nad Nisou, autobusové nádraží 16:47 (93) | 141 Jablonex, +0 |
| 16:40 Jablonec nad Nisou, autobusové nádraží → Liberec, Fügnerova 17:10 (96) | 141 Jablonex, +0 |
| 16:50 Jablonec nad Nisou, autobusové nádraží → Liberec, autobusové nádraží 17:31 (60) | 141, +0 |
| 16:50 Liberec, autobusové nádraží → Jablonec nad Nisou, autobusové nádraží 17:37 (61) | 141, +5 |
| 17:10 Jablonec nad Nisou, autobusové nádraží → Liberec, Fügnerova 17:40 (98) | 141, +10 |
| 17:20 Jablonec nad Nisou, autobusové nádraží → Liberec, autobusové nádraží 18:01 (62) | 141, +0 |
| 17:20 Liberec, autobusové nádraží → Jablonec nad Nisou, autobusové nádraží 18:07 (63) | 141, +5 |
| 17:50 Jablonec nad Nisou, autobusové nádraží → Liberec, autobusové nádraží 18:31 (64) | 141, +0 |
| 17:55 Liberec, autobusové nádraží → Jablonec nad Nisou, autobusové nádraží 18:32 (65) | 141, +0 |
| 18:20 Jablonec nad Nisou, autobusové nádraží → Liberec, autobusové nádraží 19:01 (66) | 141, +0 |
| 18:25 Liberec, autobusové nádraží → Jablonec nad Nisou, autobusové nádraží 19:07 (67) | 141, +0 |
| 19:00 Liberec, autobusové nádraží → Jablonec nad Nisou, autobusové nádraží 19:40 (69) | 141, -5 |
| 19:20 Jablonec nad Nisou, autobusové nádraží → Liberec, autobusové nádraží 19:58 (68) | 141, +0 |

### 740

Shift buses every eight hours, two with different roads: exact. The 14:20 is 2 minutes at Tanvald longer, to the Terminál (trip 2).

**740** every 480, 1 bus: Tanvald, Terminál u železniční stanice 12:20 → Liberec, Průmyslová zóna Jih (78 min); Liberec, Průmyslová zóna Jih 14:20 → Tanvald, Terminál u železniční stanice (75 min).  
**740 Jablonec** every 480, 1 bus: Jablonec nad Nisou, autobusové nádraží 13:05 → Liberec, Průmyslová zóna Jih (31 min); Liberec, Průmyslová zóna Jih 14:10 → Jablonec nad Nisou, autobusové nádraží (30 min).  

Real trips: 2 with an odd number, 2 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:20 Tanvald, Terminál u železniční stanice → Liberec, Průmyslová zóna Jih 13:38 (3) | 740, +0 |
| 13:05 Jablonec nad Nisou, autobusové nádraží → Liberec, Průmyslová zóna Jih 13:36 (13) | 740 Jablonec, +0 |
| 14:10 Liberec, Průmyslová zóna Jih → Jablonec nad Nisou, autobusové nádraží 14:40 (14) | 740 Jablonec, +0 |
| 14:20 Liberec, Průmyslová zóna Jih → Tanvald, centrum 15:32 (4) | 740, +0 |

### 750

Shift bus every eight hours: exact.

**750** every 480, 1 bus: Tanvald, Terminál u železniční stanice 12:15 → Mladá Boleslav, autobusové stanoviště (74 min); Mladá Boleslav, autobusové stanoviště 14:25 → Tanvald, Terminál u železniční stanice (72 min).  

Real trips: 1 with an odd number, 1 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:15 Tanvald, Terminál u železniční stanice → Mladá Boleslav, autobusové stanoviště 13:29 (3) | 750, +0 |
| 14:25 Mladá Boleslav, autobusové stanoviště → Tanvald, Terminál u železniční stanice 15:37 (4) | 750, +0 |

### 741

6 out, 4 back. Every two hours at :00 - :05 / :13: every 120, 1 bus, all the way to Desná, odbočka at no bus more (the 14:00 really goes there). 12:58 / 14:04 and 14:08 by Rýnovice are shift buses: exact. The way back of the 14:08 is the real 4:58 from Tanvald (12:58 eight hours later), so there is no empty run. The 19:29 is 33 minutes from the 20:02.

**741** every 120, 1 bus: Jablonec nad Nisou, autobusové nádraží 12:02 14:02 16:02 18:02 → Desná, odbočka (48 min); Desná, odbočka 13:04 15:04 17:04 19:04 → Jablonec nad Nisou, autobusové nádraží (51 min).  
**741 12:58** every 480, 1 bus: Jablonec nad Nisou, autobusové nádraží 12:58 → Desná, odbočka (50 min); Desná, odbočka 14:04 → Jablonec nad Nisou, autobusové nádraží (51 min).  
**741 Rýnovice** every 480, 1 bus: Jablonec nad Nisou, autobusové nádraží 14:08 → Tanvald, centrum (46 min); Tanvald, centrum 12:58 → Jablonec nad Nisou, autobusové nádraží (42 min).  

Real trips: 6 with an odd number, 4 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:58 Jablonec nad Nisou, autobusové nádraží → Desná, odbočka 13:48 (13) | 741 12:58, +0 |
| 13:13 Tanvald, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 13:51 (18) | 741, +4 |
| 14:00 Jablonec nad Nisou, autobusové nádraží → Desná, odbočka 14:48 (15) | 741, +2 |
| 14:04 Desná, odbočka → Jablonec nad Nisou, autobusové nádraží 14:55 (20) | 741 12:58, +0 |
| 14:08 Jablonec nad Nisou, autobusové nádraží → Tanvald, centrum 14:54 (17) | 741 Rýnovice, +0 |
| 15:13 Tanvald, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 15:50 (22) | 741, +4 |
| 16:05 Jablonec nad Nisou, autobusové nádraží → Tanvald, Terminál u železniční stanice 16:43 (21) | 741, -3 |
| 17:13 Tanvald, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 17:49 (26) | 741, +4 |
| 18:02 Jablonec nad Nisou, autobusové nádraží → Tanvald, Terminál u železniční stanice 18:36 (25) | 741, +0 |
| 19:29 Jablonec nad Nisou, autobusové nádraží → Tanvald, Terminál u železniční stanice 20:00 (29) | 741, +33 |

### 742

7 out, 6 back and one from Tanvald to Harrachov. Hourly :34 from the railway station: Tanvald and Harrachov every 120 in turn. Four real buses leave Harrachov (12:10, 14:10, 16:15, 18:10), two go there. Horní Ves towards Tanvald has one real bus (AN 18:50): so the Harrachov buses are two lines every 240, one by each road; one line every 120 would leave Horní Ves without a bus that way. Bílý mlýn towards Tanvald 6 typed for 6 real. 4 buses; one line of four rows (Harrachov and Tanvald in turn) would need 3, but is no plain line.

**742** every 120, 2 buses: Jablonec nad Nisou, hlavní nádraží 13:34 15:34 17:34 19:34 → Tanvald, Terminál u železniční stanice (39 min); Tanvald, Terminál u železniční stanice 13:45 15:45 17:45 19:45 → Jablonec nad Nisou, hlavní nádraží (37 min).  
**742 Harrachov** every 240, 1 bus: Jablonec nad Nisou, hlavní nádraží 12:34 16:34 → Harrachov, autobusové nádraží (71 min); Harrachov, autobusové nádraží 14:10 18:10 → Jablonec nad Nisou, hlavní nádraží (69 min).  
**742 Horní Ves** every 240, 1 bus: Jablonec nad Nisou, hlavní nádraží 14:34 18:34 → Harrachov, autobusové nádraží (71 min); Harrachov, autobusové nádraží 12:10 16:10 → Jablonec nad Nisou, hlavní nádraží (69 min).  

Real trips: 8 with an odd number, 6 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:10 Harrachov, autobusové nádraží → Jablonec nad Nisou, hlavní nádraží 13:19 (14) | 742 Horní Ves, +0 |
| 12:22 Jablonec nad Nisou, hlavní nádraží → Harrachov, autobusové nádraží 13:33 (11) | 742 Harrachov, +12 |
| 13:34 Jablonec nad Nisou, hlavní nádraží → Tanvald, centrum 14:08 (13) | 742, +0 |
| 13:45 Tanvald, Terminál u železniční stanice → Jablonec nad Nisou, hlavní nádraží 14:22 (16) | 742, +0 |
| 14:10 Harrachov, autobusové nádraží → Jablonec nad Nisou, hlavní nádraží 15:19 (18) | 742 Harrachov, +0 |
| 14:34 Jablonec nad Nisou, hlavní nádraží → Tanvald, Terminál u železniční stanice 15:13 (15) | 742 Horní Ves, +0 |
| 15:32 Tanvald, centrum → Harrachov, autobusové nádraží 16:08 (51) | 742 Horní Ves, -24 |
| 15:34 Jablonec nad Nisou, hlavní nádraží → Tanvald, Terminál u železniční stanice 16:13 (17) | 742, +0 |
| 15:45 Tanvald, Terminál u železniční stanice → Jablonec nad Nisou, hlavní nádraží 16:22 (20) | 742, +0 |
| 16:15 Harrachov, autobusové nádraží → Jablonec nad Nisou, hlavní nádraží 17:22 (22) | 742 Horní Ves, -5 |
| 16:34 Jablonec nad Nisou, hlavní nádraží → Tanvald, Terminál u železniční stanice 17:13 (19) | 742 Harrachov, +0 |
| 17:34 Jablonec nad Nisou, hlavní nádraží → Smržovka, Bílý mlýn 17:59 (31) | 742, +0 |
| 18:10 Harrachov, autobusové nádraží → Jablonec nad Nisou, autobusové nádraží 19:14 (24) | 742 Harrachov, +0 |
| 18:50 Jablonec nad Nisou, autobusové nádraží → Tanvald, Terminál u železniční stanice 19:18 (23) | 742 Horní Ves, -6 |

### 744

3 each way, one real bus. Two rows with three times each: 16:40 -> 16:30, so that the bus turns for the 17:10, which stands for the 17:05 from Jiřetín (17:26 there). Josefův Důl has buses only at 9:52 and 11:52: its own line, every place is served.

**744** every 480, 1 bus: Tanvald, centrum 14:15 16:30 18:35 → Tanvald, Terminál u železniční stanice (38 min); Tanvald, Terminál u železniční stanice 12:32 15:02 17:10 → Tanvald, centrum (38 min).  
**744 Josefův Důl** every 480, 1 bus: Tanvald, centrum 17:30 19:30 → Josefův Důl, železniční stanice (22 min); Josefův Důl, železniční stanice 17:56 19:56 → Tanvald, centrum (25 min).  

Real trips: 3 with an odd number, 3 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:32 Tanvald, Terminál u železniční stanice → Tanvald, Terminál u železniční stanice 13:05 (8) | 744, +0 |
| 14:15 Tanvald, centrum → Tanvald, Terminál u železniční stanice 14:53 (11) | 744, +0 |
| 15:02 Tanvald, Terminál u železniční stanice → Tanvald, centrum 15:40 (10) | 744, +0 |
| 16:40 Tanvald, centrum → Jiřetín pod Bukovou, obecní úřad 17:01 (13) | 744, -10 |
| 17:05 Jiřetín pod Bukovou, obecní úřad → Tanvald, centrum 17:28 (12) | 744, -20 |
| 18:35 Tanvald, centrum → Tanvald, centrum 19:08 (15) | 744, +0 |

### 745

3 out (one turns at Český Šumburk), 2 back. The bus of the 15:20 and the 17:15 comes back as 747/38 and 747/40 (15:59 - 16:00, 17:54 - 17:55, also 11:14 - 11:15): one line, no empty run. No mark in the timetable, the turn is 1 minute three times a day. The 13:40 goes on round by Desná (Český Šumburk to Tanvald 34 minutes instead of 13). 14:15 the other way: Desná - Pustiny has no other bus that way, 1 bus, back empty.

**745 + 747** every 480, 1 bus: Tanvald, centrum 13:40 15:20 17:15 → Desná, odbočka (39 min); Desná, odbočka straight on to Tanvald, centrum, 10 min.  
**745 Desná** every 480, 1 bus: Desná, odbočka 14:15 → Tanvald, centrum (25 min); Tanvald, centrum empty to Desná, odbočka, 11 min.  

Real trips: 3 with an odd number, 2 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:40 Tanvald, centrum → Tanvald, Český Šumburk, otočka 13:55 (3) | 745 + 747, +0 |
| 13:57 Tanvald, Český Šumburk, otočka → Tanvald, centrum 14:10 (4) | 745 + 747, +0, as far as Tanvald, Šumburk nad Desnou, u Průchů |
| 14:15 Desná, odbočka → Tanvald, centrum 14:40 (6) | 745 Desná, +0 |
| 15:20 Tanvald, centrum → Desná, odbočka 15:59 (5) | 745 + 747, +0 |
| 17:15 Tanvald, centrum → Desná, odbočka 17:54 (7) | 745 + 747, +0 |

### 746

12 rounds at uneven minutes: every 40 gives 12 with 1 bus; 12:18 hits five of them to the minute, the farthest is 20 minutes away. 746/27 - 747/13 dropped: both run on intervals.

**746** every 40, 1 bus: Tanvald, centrum 12:18 12:58 13:38 14:18 14:58 15:38 16:18 16:58 17:38 18:18 18:58 19:38 → Tanvald, centrum (20 min).  

Real trips: 12 with an odd number, 0 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:38 Tanvald, centrum → Tanvald, centrum 12:58 (23) | 746, -20 |
| 13:08 Tanvald, centrum → Tanvald, centrum 13:28 (25) | 746, -10 |
| 13:43 Tanvald, centrum → Tanvald, centrum 14:03 (27) | 746, -5 |
| 14:13 Tanvald, centrum → Tanvald, centrum 14:33 (29) | 746, +5 |
| 14:38 Tanvald, centrum → Tanvald, centrum 14:58 (31) | 746, -20 |
| 15:13 Tanvald, centrum → Tanvald, centrum 15:33 (33) | 746, -15 |
| 15:38 Tanvald, centrum → Tanvald, centrum 15:58 (37) | 746, +0 |
| 16:18 Tanvald, centrum → Tanvald, centrum 16:38 (39) | 746, +0 |
| 16:58 Tanvald, centrum → Tanvald, centrum 17:18 (41) | 746, +0 |
| 17:38 Tanvald, centrum → Tanvald, centrum 17:58 (43) | 746, +0 |
| 18:38 Tanvald, centrum → Tanvald, centrum 18:58 (45) | 746, -20 |
| 19:38 Tanvald, centrum → Tanvald, centrum 19:56 (47) | 746, +0 |

### 747

Hourly :58 out (5), back :02 / :16 (4). Two real buses, two typed: all to Vysoké, because the round fits (54 + 49). Vysoké every second hour with ZD in between also needs 2 buses, but loses the 14:03 and the 15:02 by an hour. 747/38 and 40 from Desná, odbočka are typed on 745.

**747** every 60, 2 buses: Tanvald, centrum 12:58 13:58 14:58 15:58 16:58 17:58 18:58 19:58 → Vysoké nad Jizerou, náměstí (54 min); Vysoké nad Jizerou, náměstí 12:02 13:02 14:02 15:02 16:02 17:02 18:02 19:02 → Tanvald, centrum (49 min).  

Real trips: 5 with an odd number, 6 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:14 Kořenov, Příchovice, ZD → Tanvald, centrum 12:51 (16) | 747, +2 |
| 12:58 Tanvald, centrum → Vysoké nad Jizerou, náměstí 13:52 (11) | 747, +0 |
| 14:02 Vysoké nad Jizerou, náměstí → Tanvald, centrum 14:51 (18) | 747, +0 |
| 14:03 Tanvald, centrum → Vysoké nad Jizerou, náměstí 14:57 (13) | 747, -5 |
| 14:58 Tanvald, centrum → Kořenov, Příchovice, ZD 15:36 (15) | 747, +0 |
| 15:02 Vysoké nad Jizerou, náměstí → Tanvald, centrum 15:51 (20) | 747, +0 |
| 15:58 Tanvald, centrum → Kořenov, Příchovice, ZD 16:33 (17) | 747, +0 |
| 16:00 Desná, odbočka → Tanvald, centrum 16:10 (38) | 745 + 747, -1 |
| 16:16 Kořenov, Příchovice, ZD → Tanvald, centrum 16:51 (22) | 747, +0 |
| 16:58 Tanvald, centrum → Kořenov, Příchovice, ZD 17:36 (19) | 747, +0 |
| 17:55 Desná, odbočka → Tanvald, centrum 18:03 (40) | 745 + 747, -1 |

### 748

4 out, 4 back, 60 to 67 minutes apart: hourly at :40 / :05, all but the 17:49 within 7 minutes, 1 bus as in the exact form. The 13:58 to Desná, odbočka: 747 and 741 serve the stops from Desná, centrum on.

**748** every 60, 1 bus: Tanvald, centrum 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 → Desná, otočka (13 min); Desná, otočka 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Tanvald, centrum (12 min).  

Real trips: 4 with an odd number, 4 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:35 Tanvald, centrum → Desná, otočka 13:48 (11) | 748, +5 |
| 13:58 Desná, otočka → Desná, odbočka 14:11 (12) | 748, +7, as far as Desná, střed |
| 14:42 Tanvald, centrum → Desná, otočka 14:55 (13) | 748, -2 |
| 15:05 Desná, otočka → Tanvald, centrum 15:17 (14) | 748, +0 |
| 15:45 Tanvald, centrum → Desná, otočka 15:58 (15) | 748, -5 |
| 16:07 Desná, otočka → Tanvald, centrum 16:19 (16) | 748, -2 |
| 17:37 Tanvald, centrum → Desná, otočka 17:49 (17) | 748, +3 |
| 17:49 Desná, otočka → Tanvald, centrum 18:01 (18) | 748, +16 |

### 841

7 each way and a short pair Pěnčín - Železný Brod. Every 60 at :15 / :05, 2 buses. All by Bzí, kostel (really 2 of 8 out, 4 of 8 back): no bus more, and no village part thinner one way. Slowest run back 49 minutes (14:05): the bus still turns in 21.

**841** every 60, 2 buses: Jablonec nad Nisou, autobusové nádraží 12:15 13:15 14:15 15:15 16:15 17:15 18:15 19:15 → Železný Brod, Terminál u železniční stanice (42 min); Železný Brod, Terminál u železniční stanice 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Jablonec nad Nisou, autobusové nádraží (44 min).  

Real trips: 8 with an odd number, 8 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:15 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 12:52 (11) | 841, +0 |
| 12:25 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 13:11 (16) | 841, -20 |
| 13:05 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 13:45 (18) | 841, +0 |
| 13:15 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 13:57 (13) | 841, +0 |
| 14:00 Železný Brod, nová škola → Jablonec nad Nisou, autobusové nádraží 14:54 (20) | 841, +0 |
| 14:15 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 14:52 (15) | 841, +0 |
| 14:40 Železný Brod, Terminál u železniční stanice → Pěnčín 15:04 (44) | 841, +25 |
| 15:05 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 15:47 (22) | 841, +0 |
| 15:05 Pěnčín → Železný Brod, Terminál u železniční stanice 15:30 (43) | 841, +28 |
| 15:15 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 15:52 (17) | 841, +0 |
| 16:10 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 16:54 (24) | 841, -5 |
| 16:15 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 16:52 (19) | 841, +0 |
| 17:05 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 17:45 (26) | 841, +0 |
| 17:15 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 17:52 (21) | 841, +0 |
| 18:15 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 18:52 (23) | 841, +0 |
| 19:05 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 19:45 (28) | 841, +0 |

### 842

6 each way: every 60 with 2 buses, every 80 needs 2 as well. Back at :37 and not :32: the bus comes in at :35. Back by Líšný (trip 16): LIGLASS has its only afternoon bus there; 5 minutes more by Líšný and 4 by Pěnčín, Dřevěnka (really the 12:05, 13:15 and 14:32), no bus more; the other way, 1 bus more, is under To check.

**842** every 60, 2 buses: Jablonec nad Nisou, autobusové nádraží 12:48 13:48 14:48 15:48 16:48 17:48 18:48 19:48 → Železný Brod, Terminál u železniční stanice (47 min); Železný Brod, Terminál u železniční stanice 12:37 13:37 14:37 15:37 16:37 17:37 18:37 19:37 → Jablonec nad Nisou, autobusové nádraží (52 min).  

Real trips: 6 with an odd number, 6 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:05 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 12:52 (12) | 842, -28 |
| 13:08 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 13:55 (11) | 842, -20 |
| 13:15 Železný Brod, nová škola → Jablonec nad Nisou, autobusové nádraží 14:05 (14) | 851 Na Hutích, -6 |
| 13:48 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 14:35 (13) | 842, +0 |
| 14:32 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 15:24 (16) | 842, +5 |
| 14:48 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 15:35 (15) | 842, +0 |
| 15:32 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 16:15 (18) | 842, +5 |
| 15:48 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 16:35 (17) | 842, +0 |
| 16:32 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 17:15 (20) | 842, +5 |
| 16:48 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 17:31 (19) | 842, +0 |
| 18:05 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 18:48 (22) | 842, -28 |
| 18:48 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 19:31 (21) | 842, +0 |

### 851

5 out and 6 back without the glassworks bus: every 80 (6), 2 buses, really 3. 12:30 / 12:20 have the smallest distances (3, 5, 20, 0, 15 out). Na Hutích sklárna: a shift bus (in 6:09, out 14:42), exact, in eight-hour steps 14:09 and 14:42. Horská Kamenice and Malá Horka have no other bus: the round 13:53 (trips 36 + 33, marked as one bus) and 15:50, every 120, 1 bus.

**851** every 80, 2 buses: Jablonec nad Nisou, autobusové nádraží 12:30 13:50 15:10 16:30 17:50 19:10 → Železný Brod, Terminál u železniční stanice (60 min); Železný Brod, Terminál u železniční stanice 12:20 13:40 15:00 16:20 17:40 19:00 → Jablonec nad Nisou, autobusové nádraží (69 min).  
**851 Na Hutích** every 480, 1 bus: Jablonec nad Nisou, autobusové nádraží 14:37 → Železný Brod, Terminál u železniční stanice (58 min); Železný Brod, Terminál u železniční stanice 13:10 → Jablonec nad Nisou, autobusové nádraží (64 min).  
**851 Horská Kamenice** every 120, 1 bus: Železný Brod, Terminál u železniční stanice 13:50 15:50 17:50 19:50 → Železný Brod, Terminál u železniční stanice (39 min).  

Real trips: 7 with an odd number, 8 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:20 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 13:29 (12) | 851, +0 |
| 12:27 Jablonec nad Nisou, autobusové nádraží → Železný Brod, sokolovna 13:27 (13) | 851, +3 |
| 13:34 Železný Brod, sokolovna → Jablonec nad Nisou, autobusové nádraží 14:37 (14) | 851, +12 |
| 13:45 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 14:46 (15) | 851, +5 |
| 13:53 Železný Brod, sokolovna → Železný Brod, Jirkov, Střevelná 14:16 (36) | 851 Horská Kamenice, +3 |
| 14:17 Železný Brod, Jirkov, Střevelná → Železný Brod, Terminál u železniční stanice 14:30 (33) | 851 Horská Kamenice, -8 |
| 14:37 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 15:35 (17) | 851 Na Hutích, +0 |
| 14:39 Železný Brod, sokolovna → Jablonec nad Nisou, autobusové nádraží 15:39 (18) | 851, +27 |
| 15:28 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 16:34 (20) | 851, -28 |
| 15:30 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 16:30 (19) | 851, -20 |
| 15:50 Železný Brod, Terminál u železniční stanice → Železný Brod, Jirkov 16:14 (38) | 851, +30 |
| 16:30 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 17:30 (21) | 851, +0 |
| 17:20 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 18:28 (22) | 851, +20 |
| 18:05 Jablonec nad Nisou, autobusové nádraží → Železný Brod, Terminál u železniční stanice 19:03 (23) | 851, -15 |
| 19:20 Železný Brod, Terminál u železniční stanice → Jablonec nad Nisou, autobusové nádraží 20:12 (24) | 851, -20 |

### 852

4 out and 4 back beside the Zbytky bus: every 60 at :30 / :05, all within 10 minutes, 1 bus. Zbytky: exact, its only afternoon bus.

**852** every 60, 1 bus: Tanvald, Terminál u železniční stanice 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30 → Zásada, škola (20 min); Zásada, škola 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Tanvald, Terminál u železniční stanice (20 min).  
**852 Zbytky** every 480, 1 bus: Tanvald, Terminál u železniční stanice 13:38 → Velké Hamry, sokolovna (33 min); Velké Hamry, sokolovna 14:12 → Tanvald, Terminál u železniční stanice (13 min).  

Real trips: 6 with an odd number, 5 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:30 Tanvald, Terminál u železniční stanice → Zásada, škola 12:50 (9) | 852, +0 |
| 13:05 Zásada, škola → Tanvald, Terminál u železniční stanice 13:25 (12) | 852, +0 |
| 13:38 Tanvald, Terminál u železniční stanice → Velké Hamry, sokolovna 14:11 (11) | 852 Zbytky, +0 |
| 14:12 Velké Hamry, sokolovna → Tanvald, Terminál u železniční stanice 14:25 (14) | 852, +0 |
| 14:35 Tanvald, Terminál u železniční stanice → Zásada, škola 14:55 (13) | 852, -5 |
| 15:15 Zásada, škola → Tanvald, centrum 15:31 (16) | 852, -10 |
| 15:30 Tanvald, Terminál u železniční stanice → Zásada, škola 15:50 (15) | 852, +0 |
| 16:10 Zásada, škola → Tanvald, Terminál u železniční stanice 16:29 (18) | 852, -5 |
| 16:30 Tanvald, Terminál u železniční stanice → Zásada, škola 16:50 (17) | 852, +0 |
| 17:05 Zásada, škola → Tanvald, Terminál u železniční stanice 17:25 (20) | 852, +0 |
| 18:30 Tanvald, Terminál u železniční stanice → Zásada, škola 18:50 (19) | 852, +0 |

### 853

6 out, 5 back, 4 of each at Vlastiboř. Hourly at :40 with 1 bus, and the round to Vlastiboř fits into the hour, so all go there. Changed after the review: with all out by dolní ves and all back by Klapanda, dolní ves had no bus towards Tanvald (really 14:05) and Klapanda none from Tanvald (really 13:59). Every 120 on four rows gives both places both ways at the same minutes: 12:40 - 13:09 / 13:11 - 13:35 / 13:40 - 14:05 / 14:11 - 14:34 / 14:40. Roads of trips 35, 22, 23 and 6; slower only the 6:46 in the morning (29 instead of 23, the bus is then in at :40). Left off: the 14:03 round by Loužnice and Zásada (851 at 14:09 and 14:13).

**853** every 120, 1 bus: Tanvald, Terminál u železniční stanice 12:40 14:40 16:40 18:40 → Vlastiboř [JN] (29 min); Vlastiboř [JN] 13:11 15:11 17:11 19:11 → Tanvald, Terminál u železniční stanice (24 min); Tanvald, Terminál u železniční stanice 13:40 15:40 17:40 19:40 → Vlastiboř [JN] (25 min); Vlastiboř [JN] 12:11 14:11 16:11 18:11 → Tanvald, Terminál u železniční stanice (23 min).  

Real trips: 6 with an odd number, 5 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:23 Vlastiboř [JN] → Tanvald, Terminál u železniční stanice 12:47 (22) | 853, -12 |
| 12:40 Tanvald, Terminál u železniční stanice → Držkov, náměstí 12:58 (19) | 853, +0 |
| 13:00 Držkov, náměstí → Tanvald, Terminál u železniční stanice 13:17 (24) | 853, +20 |
| 13:37 Tanvald, Terminál u železniční stanice → Vlastiboř [JN] 14:02 (23) | 853, +3 |
| 14:03 Vlastiboř [JN] → Tanvald, Terminál u železniční stanice 14:38 (26) | 853, +8 |
| 14:45 Tanvald, Terminál u železniční stanice → Vlastiboř [JN] 15:14 (29) | 853, -5 |
| 15:16 Vlastiboř [JN] → Tanvald, centrum 15:34 (34) | 853, -5 |
| 15:40 Tanvald, Terminál u železniční stanice → Držkov, náměstí 15:58 (31) | 853, +0 |
| 16:40 Tanvald, Terminál u železniční stanice → Držkov, náměstí 16:58 (33) | 853, +0 |
| 17:40 Tanvald, Terminál u železniční stanice → Vlastiboř [JN] 18:09 (35) | 853, +0 |
| 18:11 Vlastiboř [JN] → Tanvald, centrum 18:31 (36) | 853, +0 |

### 943

7 each way, every hour to the minute.

**943** every 60, 1 bus: Harrachov, hotel FIT-FUN 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30 → Harrachov, železniční stanice (20 min); Harrachov, železniční stanice 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Harrachov, hotel FIT-FUN (20 min).  

Real trips: 7 with an odd number, 7 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:30 Harrachov, hotel FIT-FUN → Harrachov, železniční stanice 12:50 (11) | 943, +0 |
| 13:05 Harrachov, železniční stanice → Harrachov, hotel FIT-FUN 13:25 (14) | 943, +0 |
| 13:30 Harrachov, hotel FIT-FUN → Harrachov, železniční stanice 13:50 (13) | 943, +0 |
| 14:05 Harrachov, železniční stanice → Harrachov, hotel FIT-FUN 14:25 (16) | 943, +0 |
| 14:30 Harrachov, hotel FIT-FUN → Harrachov, železniční stanice 14:50 (15) | 943, +0 |
| 15:05 Harrachov, železniční stanice → Harrachov, hotel FIT-FUN 15:25 (18) | 943, +0 |
| 15:30 Harrachov, hotel FIT-FUN → Harrachov, železniční stanice 15:50 (17) | 943, +0 |
| 16:05 Harrachov, železniční stanice → Harrachov, hotel FIT-FUN 16:25 (20) | 943, +0 |
| 16:30 Harrachov, hotel FIT-FUN → Harrachov, železniční stanice 16:50 (19) | 943, +0 |
| 17:05 Harrachov, železniční stanice → Harrachov, hotel FIT-FUN 17:25 (22) | 943, +0 |
| 17:30 Harrachov, hotel FIT-FUN → Harrachov, železniční stanice 17:50 (21) | 943, +0 |
| 18:05 Harrachov, železniční stanice → Harrachov, hotel FIT-FUN 18:25 (24) | 943, +0 |
| 18:30 Harrachov, hotel FIT-FUN → Harrachov, železniční stanice 18:50 (23) | 943, +0 |
| 19:05 Harrachov, železniční stanice → Harrachov, hotel FIT-FUN 19:25 (26) | 943, +0 |

### MHD Jablonec nad Nisou 101

16 each way every 30. The real bus runs Janov - Rychnov - Bedřichov - Rychnov - Janov: 5 buses on four rows with one value each. Two lines of two rows need 6 with the same minutes, or 5 with Bedřichov half an hour off. Bedřichov 8 each way for 7.

**MHD Jablonec nad Nisou 101** every 60, 5 buses: Janov nad Nisou, samoobsluha 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20 → Rychnov u Jablonce nad Nisou, nádraží (46 min); Rychnov u Jablonce nad Nisou, nádraží 12:21 13:21 14:21 15:21 16:21 17:21 18:21 19:21 → Bedřichov, Maliník otočka (55 min); Bedřichov, Maliník otočka 12:36 13:36 14:36 15:36 16:36 17:36 18:36 19:36 → Rychnov u Jablonce nad Nisou, nádraží (60 min); Rychnov u Jablonce nad Nisou, nádraží 12:51 13:51 14:51 15:51 16:51 17:51 18:51 19:51 → Janov nad Nisou, samoobsluha (45 min).  

Real trips: 16 with an odd number, 16 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:20 Janov nad Nisou, samoobsluha → Rychnov u Jablonce nad Nisou, nádraží 13:06 (37) | MHD Jablonec nad Nisou 101, +0 |
| 12:21 Rychnov u Jablonce nad Nisou, nádraží → Janov nad Nisou, samoobsluha 13:06 (38) | MHD Jablonec nad Nisou 101, +0 |
| 12:50 Janov nad Nisou, samoobsluha → Rychnov u Jablonce nad Nisou, nádraží 13:36 (39) | MHD Jablonec nad Nisou 101, +0 |
| 12:51 Rychnov u Jablonce nad Nisou, nádraží → Bedřichov, Maliník otočka 13:46 (40) | MHD Jablonec nad Nisou 101, -30 |
| 13:06 Bedřichov, Maliník otočka → Rychnov u Jablonce nad Nisou, nádraží 14:06 (41) | MHD Jablonec nad Nisou 101, -30 |
| 13:21 Rychnov u Jablonce nad Nisou, nádraží → Bedřichov, Maliník otočka 14:16 (42) | MHD Jablonec nad Nisou 101, +0 |
| 13:50 Janov nad Nisou, samoobsluha → Rychnov u Jablonce nad Nisou, nádraží 14:36 (43) | MHD Jablonec nad Nisou 101, +0 |
| 13:51 Rychnov u Jablonce nad Nisou, nádraží → Janov nad Nisou, samoobsluha 14:36 (44) | MHD Jablonec nad Nisou 101, +0 |
| 14:06 Bedřichov, Maliník otočka → Rychnov u Jablonce nad Nisou, nádraží 15:06 (45) | MHD Jablonec nad Nisou 101, -30 |
| 14:21 Rychnov u Jablonce nad Nisou, nádraží → Bedřichov, Maliník otočka 15:16 (46) | MHD Jablonec nad Nisou 101, +0 |
| 14:36 Bedřichov, Maliník otočka → Rychnov u Jablonce nad Nisou, nádraží 15:36 (47) | MHD Jablonec nad Nisou 101, +0 |
| 14:51 Rychnov u Jablonce nad Nisou, nádraží → Janov nad Nisou, samoobsluha 15:36 (48) | MHD Jablonec nad Nisou 101, +0 |
| 15:20 Janov nad Nisou, samoobsluha → Rychnov u Jablonce nad Nisou, nádraží 16:06 (49) | MHD Jablonec nad Nisou 101, +0 |
| 15:21 Rychnov u Jablonce nad Nisou, nádraží → Bedřichov, Maliník otočka 16:16 (50) | MHD Jablonec nad Nisou 101, +0 |
| 15:36 Bedřichov, Maliník otočka → Rychnov u Jablonce nad Nisou, nádraží 16:36 (51) | MHD Jablonec nad Nisou 101, +0 |
| 15:51 Rychnov u Jablonce nad Nisou, nádraží → Janov nad Nisou, samoobsluha 16:36 (52) | MHD Jablonec nad Nisou 101, +0 |
| 16:20 Janov nad Nisou, samoobsluha → Rychnov u Jablonce nad Nisou, nádraží 17:06 (53) | MHD Jablonec nad Nisou 101, +0 |
| 16:21 Rychnov u Jablonce nad Nisou, nádraží → Bedřichov, Maliník otočka 17:16 (54) | MHD Jablonec nad Nisou 101, +0 |
| 16:36 Bedřichov, Maliník otočka → Rychnov u Jablonce nad Nisou, nádraží 17:36 (55) | MHD Jablonec nad Nisou 101, +0 |
| 16:51 Rychnov u Jablonce nad Nisou, nádraží → Janov nad Nisou, samoobsluha 17:36 (56) | MHD Jablonec nad Nisou 101, +0 |
| 17:20 Janov nad Nisou, samoobsluha → Rychnov u Jablonce nad Nisou, nádraží 18:06 (57) | MHD Jablonec nad Nisou 101, +0 |
| 17:21 Rychnov u Jablonce nad Nisou, nádraží → Bedřichov, Maliník otočka 18:16 (58) | MHD Jablonec nad Nisou 101, +0 |
| 17:36 Bedřichov, Maliník otočka → Rychnov u Jablonce nad Nisou, nádraží 18:36 (59) | MHD Jablonec nad Nisou 101, +0 |
| 17:51 Rychnov u Jablonce nad Nisou, nádraží → Janov nad Nisou, samoobsluha 18:36 (60) | MHD Jablonec nad Nisou 101, +0 |
| 18:20 Janov nad Nisou, samoobsluha → Rychnov u Jablonce nad Nisou, nádraží 19:06 (61) | MHD Jablonec nad Nisou 101, +0 |
| 18:21 Rychnov u Jablonce nad Nisou, nádraží → Janov nad Nisou, samoobsluha 19:06 (62) | MHD Jablonec nad Nisou 101, +0 |
| 18:36 Bedřichov, Maliník otočka → Rychnov u Jablonce nad Nisou, nádraží 19:36 (63) | MHD Jablonec nad Nisou 101, +0 |
| 18:51 Rychnov u Jablonce nad Nisou, nádraží → Janov nad Nisou, samoobsluha 19:36 (64) | MHD Jablonec nad Nisou 101, +0 |
| 19:20 Janov nad Nisou, samoobsluha → Rychnov u Jablonce nad Nisou, nádraží 20:06 (65) | MHD Jablonec nad Nisou 101, +0 |
| 19:21 Rychnov u Jablonce nad Nisou, nádraží → Bedřichov, Maliník otočka 20:16 (66) | MHD Jablonec nad Nisou 101, +0 |
| 19:50 Janov nad Nisou, samoobsluha → Rychnov u Jablonce nad Nisou, nádraží 20:36 (67) | MHD Jablonec nad Nisou 101, +0 |
| 19:51 Rychnov u Jablonce nad Nisou, nádraží → Janov nad Nisou, samoobsluha 20:36 (68) | MHD Jablonec nad Nisou 101, +0 |

### MHD Jablonec nad Nisou 126

5 each way: every 90 gives 5 or 6, three of five to the minute, and always meets 101. Every 60 (8) hits as many.

**MHD Jablonec nad Nisou 126** every 90, 1 bus: Janov nad Nisou, samoobsluha 13:10 14:40 16:10 17:40 19:10 → Janov nad Nisou, Hrabětice, kaplička (15 min); Janov nad Nisou, Hrabětice, kaplička 12:03 13:33 15:03 16:33 18:03 19:33 → Janov nad Nisou, samoobsluha (14 min).  

Real trips: 5 with an odd number, 5 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:10 Janov nad Nisou, samoobsluha → Janov nad Nisou, Hrabětice, kaplička 13:25 (7) | MHD Jablonec nad Nisou 126, +0 |
| 13:33 Janov nad Nisou, Hrabětice, kaplička → Janov nad Nisou, samoobsluha 13:47 (8) | MHD Jablonec nad Nisou 126, +0 |
| 14:40 Janov nad Nisou, samoobsluha → Janov nad Nisou, Hrabětice, kaplička 14:55 (9) | MHD Jablonec nad Nisou 126, +0 |
| 14:55 Janov nad Nisou, Hrabětice, kaplička → Janov nad Nisou, samoobsluha 15:09 (10) | MHD Jablonec nad Nisou 126, +8 |
| 15:10 Janov nad Nisou, samoobsluha → Janov nad Nisou, Hrabětice, kaplička 15:25 (11) | MHD Jablonec nad Nisou 126, -30 |
| 15:33 Janov nad Nisou, Hrabětice, kaplička → Janov nad Nisou, samoobsluha 15:47 (12) | MHD Jablonec nad Nisou 126, -30 |
| 16:40 Janov nad Nisou, samoobsluha → Janov nad Nisou, Hrabětice, kaplička 16:55 (13) | MHD Jablonec nad Nisou 126, -30 |
| 17:03 Janov nad Nisou, Hrabětice, kaplička → Janov nad Nisou, samoobsluha 17:17 (14) | MHD Jablonec nad Nisou 126, -30 |
| 17:40 Janov nad Nisou, samoobsluha → Janov nad Nisou, Hrabětice, kaplička 17:55 (17) | MHD Jablonec nad Nisou 126, +0 |
| 18:03 Janov nad Nisou, Hrabětice, kaplička → Janov nad Nisou, samoobsluha 18:17 (18) | MHD Jablonec nad Nisou 126, +0 |

### MHD Jablonec nad Nisou 103

103 every 60 (8 each way), 102 every 60 (8 out, 6 back). 103 comes to ELP at :26, 102 leaves at :31, comes back at :56, and 103 leaves at :01, every hour from 13:01 to 18:31: one line of four rows with 2 buses, apart 3. No mark in the timetable. All to Horní Proseč: 2 buses either way. The 19:31 is a second bus. Jindřichov (7:08 / 7:18) has only morning buses: its own line, at the real minutes, the turn is 0 minutes as really (7:18 in and out).

**MHD Jablonec nad Nisou 103 + 102** every 60, 2 buses: Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 12:55 13:55 14:55 15:55 16:55 17:55 18:55 19:55 → Jablonec nad Nisou, Jablonecké Paseky, ELP (31 min); Jablonec nad Nisou, Jablonecké Paseky, ELP 12:31 13:31 14:31 15:31 16:31 17:31 18:31 19:31 → Jablonec nad Nisou, autobusové nádraží (13 min); Jablonec nad Nisou, autobusové nádraží 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45 → Jablonec nad Nisou, Jablonecké Paseky, ELP (11 min); Jablonec nad Nisou, Jablonecké Paseky, ELP 12:01 13:01 14:01 15:01 16:01 17:01 18:01 19:01 → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč (30 min).  
**MHD Jablonec nad Nisou 103 Jindřichov** every 480, 1 bus: Jablonec nad Nisou, Jablonecké Paseky, ELP 15:08 → Lučany nad Nisou, Jindřichov, konečná (10 min); Lučany nad Nisou, Jindřichov, konečná 15:18 → Jablonec nad Nisou, Jablonecké Paseky, ELP (11 min).  

Real trips: 8 with an odd number, 9 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:01 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 12:31 (22) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 12:55 Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč → Jablonec nad Nisou, Jablonecké Paseky, ELP 13:26 (19) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 13:01 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 13:31 (24) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 13:55 Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč → Jablonec nad Nisou, Jablonecké Paseky, ELP 14:26 (21) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 14:01 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, Proseč nad Nisou, U Tenisu 14:27 (26) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 15:00 Jablonec nad Nisou, Proseč nad Nisou, U Tenisu → Jablonec nad Nisou, Jablonecké Paseky, ELP 15:26 (23) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 15:01 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, Proseč nad Nisou, U Tenisu 15:27 (28) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 16:00 Jablonec nad Nisou, Proseč nad Nisou, U Tenisu → Jablonec nad Nisou, Jablonecké Paseky, ELP 16:26 (25) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 16:01 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, Proseč nad Nisou, U Tenisu 16:27 (30) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 17:00 Jablonec nad Nisou, Proseč nad Nisou, U Tenisu → Jablonec nad Nisou, Jablonecké Paseky, ELP 17:26 (27) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 17:01 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, Proseč nad Nisou, U Tenisu 17:27 (32) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 18:00 Jablonec nad Nisou, Proseč nad Nisou, U Tenisu → Jablonec nad Nisou, Jablonecké Paseky, ELP 18:26 (29) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 18:01 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 18:31 (34) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 18:59 Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč → Jablonec nad Nisou, Jablonecké Paseky, ELP 19:26 (31) | MHD Jablonec nad Nisou 103 + 102, -4 |
| 19:01 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, Proseč nad Nisou, U Tenisu 19:27 (36) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 19:31 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 19:59 (38) | MHD Jablonec nad Nisou 103 + 102, -30 |
| 19:59 Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč → Jablonec nad Nisou, Jablonecké Paseky, ELP 20:26 (33) | MHD Jablonec nad Nisou 103 + 102, -4 |

### MHD Jablonec nad Nisou 102

On card 103.


Real trips: 8 with an odd number, 6 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Jablonecké Paseky, ELP 12:56 (9) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 13:31 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, autobusové nádraží 13:44 (8) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 13:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Jablonecké Paseky, ELP 13:56 (11) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 14:31 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, autobusové nádraží 14:44 (10) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 14:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Jablonecké Paseky, ELP 14:56 (13) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 15:31 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, autobusové nádraží 15:44 (12) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 15:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Jablonecké Paseky, ELP 15:56 (15) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 16:31 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, autobusové nádraží 16:44 (14) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 16:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Jablonecké Paseky, ELP 16:56 (17) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 17:31 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, autobusové nádraží 17:44 (16) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 17:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Jablonecké Paseky, ELP 17:56 (19) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 18:31 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, autobusové nádraží 18:44 (18) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 18:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Jablonecké Paseky, ELP 18:56 (21) | MHD Jablonec nad Nisou 103 + 102, +0 |
| 19:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Jablonecké Paseky, ELP 19:56 (23) | MHD Jablonec nad Nisou 103 + 102, +0 |

### MHD Jablonec nad Nisou 104

16 each way every 30, three real buses. The four real ends pair as typed: Rýnovice - Horní Maxov - Lukášov - Lučany, škola - Rýnovice, 180 minutes, one value a row. Two lines of two rows need 4 buses and swap the western ends. Lukášov 8 for 10: the 15:02 and 15:59 from there and the 14:26 and 15:26 from Lučany have no departure, each within 33 minutes of another 104. With 141 Lukášov, Cihelná has 32 buses towards Jablonec, really 32; the coordinator keeps the form. Named, and under To check with 2 buses more. Horní Maxov 8 for 6.

**MHD Jablonec nad Nisou 104** every 60, 3 buses: Jablonec nad Nisou, Rýnovice, průmyslová zóna 12:01 13:01 14:01 15:01 16:01 17:01 18:01 19:01 → Lučany nad Nisou, Horní Maxov, kostel (39 min); Lučany nad Nisou, Horní Maxov, kostel 12:49 13:49 14:49 15:49 16:49 17:49 18:49 19:49 → Jablonec nad Nisou, Lukášov, Koruna (38 min); Jablonec nad Nisou, Lukášov, Koruna 12:29 13:29 14:29 15:29 16:29 17:29 18:29 19:29 → Lučany nad Nisou, škola (32 min); Lučany nad Nisou, škola 12:26 13:26 14:26 15:26 16:26 17:26 18:26 19:26 → Jablonec nad Nisou, Rýnovice, průmyslová zóna (30 min).  

Real trips: 16 with an odd number, 15 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:01 Jablonec nad Nisou, Rýnovice, průmyslová zóna → Lučany nad Nisou, škola 12:31 (35) | MHD Jablonec nad Nisou 104, +0 |
| 12:29 Jablonec nad Nisou, Lukášov, Koruna → Lučany nad Nisou, Horní Maxov, kostel 13:10 (37) | MHD Jablonec nad Nisou 104, +0, as far as Lučany nad Nisou, škola |
| 12:35 Jablonec nad Nisou, Jablonecké Paseky, ELP → Jablonec nad Nisou, Rýnovice, průmyslová zóna 12:56 (34) | MHD Jablonec nad Nisou 104, +0 |
| 12:56 Lučany nad Nisou, škola → Jablonec nad Nisou, Lukášov, Koruna 13:27 (36) | MHD Jablonec nad Nisou 104, +0 |
| 13:01 Jablonec nad Nisou, Rýnovice, průmyslová zóna → Lučany nad Nisou, škola 13:31 (39) | MHD Jablonec nad Nisou 104, +0 |
| 13:19 Lučany nad Nisou, Horní Maxov, kostel → Jablonec nad Nisou, Rýnovice, průmyslová zóna 13:56 (38) | MHD Jablonec nad Nisou 104, +0 |
| 13:29 Jablonec nad Nisou, Lukášov, Koruna → Lučany nad Nisou, škola 14:01 (41) | MHD Jablonec nad Nisou 104, +0 |
| 13:56 Lučany nad Nisou, škola → Jablonec nad Nisou, Lukášov, Koruna 14:27 (40) | MHD Jablonec nad Nisou 104, +0 |
| 14:01 Jablonec nad Nisou, Rýnovice, průmyslová zóna → Lučany nad Nisou, Horní Maxov, kostel 14:40 (43) | MHD Jablonec nad Nisou 104, +0 |
| 14:26 Lučany nad Nisou, škola → Jablonec nad Nisou, Lukášov, Koruna 14:57 (42) | MHD Jablonec nad Nisou 104, -30 |
| 14:29 Jablonec nad Nisou, Lukášov, Koruna → Lučany nad Nisou, škola 15:01 (45) | MHD Jablonec nad Nisou 104, +0 |
| 14:49 Lučany nad Nisou, Horní Maxov, kostel → Jablonec nad Nisou, Lukášov, Koruna 15:27 (44) | MHD Jablonec nad Nisou 104, +0 |
| 15:02 Jablonec nad Nisou, Lukášov, Koruna → Lučany nad Nisou, Horní Maxov, kostel 15:46 (47) | MHD Jablonec nad Nisou 104, -6 |
| 15:26 Lučany nad Nisou, škola → Jablonec nad Nisou, Lukášov, Koruna 15:57 (46) | MHD Jablonec nad Nisou 104, -30 |
| 15:32 Jablonec nad Nisou, Lukášov, Koruna → Lučany nad Nisou, škola 16:06 (49) | MHD Jablonec nad Nisou 104, -3 |
| 15:49 Lučany nad Nisou, Horní Maxov, kostel → Jablonec nad Nisou, Lukášov, Koruna 16:27 (48) | MHD Jablonec nad Nisou 104, +0 |
| 15:59 Jablonec nad Nisou, Lukášov, Koruna → Lučany nad Nisou, Horní Maxov, kostel 16:40 (51) | MHD Jablonec nad Nisou 104, +0 |
| 16:26 Lučany nad Nisou, škola → Jablonec nad Nisou, Rýnovice, průmyslová zóna 16:56 (50) | MHD Jablonec nad Nisou 104, +0 |
| 16:29 Jablonec nad Nisou, Lukášov, Koruna → Lučany nad Nisou, škola 17:01 (53) | MHD Jablonec nad Nisou 104, +0 |
| 16:49 Lučany nad Nisou, Horní Maxov, kostel → Jablonec nad Nisou, Lukášov, Koruna 17:27 (52) | MHD Jablonec nad Nisou 104, +0 |
| 17:01 Jablonec nad Nisou, Rýnovice, průmyslová zóna → Lučany nad Nisou, Horní Maxov, kostel 17:40 (55) | MHD Jablonec nad Nisou 104, +0 |
| 17:26 Lučany nad Nisou, škola → Jablonec nad Nisou, Rýnovice, průmyslová zóna 17:56 (54) | MHD Jablonec nad Nisou 104, +0 |
| 17:29 Jablonec nad Nisou, Lukášov, Koruna → Lučany nad Nisou, škola 18:01 (57) | MHD Jablonec nad Nisou 104, +0 |
| 17:49 Lučany nad Nisou, Horní Maxov, kostel → Jablonec nad Nisou, Lukášov, Koruna 18:27 (56) | MHD Jablonec nad Nisou 104, +0 |
| 18:01 Jablonec nad Nisou, Rýnovice, průmyslová zóna → Lučany nad Nisou, Horní Maxov, kostel 18:40 (59) | MHD Jablonec nad Nisou 104, +0 |
| 18:26 Lučany nad Nisou, škola → Jablonec nad Nisou, Rýnovice, průmyslová zóna 18:56 (58) | MHD Jablonec nad Nisou 104, +0 |
| 18:29 Jablonec nad Nisou, Lukášov, Koruna → Lučany nad Nisou, škola 19:01 (61) | MHD Jablonec nad Nisou 104, +0 |
| 18:49 Lučany nad Nisou, Horní Maxov, kostel → Jablonec nad Nisou, Lukášov, Koruna 19:27 (60) | MHD Jablonec nad Nisou 104, +0 |
| 19:01 Jablonec nad Nisou, Rýnovice, průmyslová zóna → Jablonec nad Nisou, Jablonecké Paseky, ELP 19:25 (63) | MHD Jablonec nad Nisou 103 + 102, -1 |
| 19:26 Lučany nad Nisou, škola → Jablonec nad Nisou, Rýnovice, průmyslová zóna 19:56 (62) | MHD Jablonec nad Nisou 104, +0 |
| 19:29 Jablonec nad Nisou, Lukášov, Koruna → Lučany nad Nisou, škola 19:57 (67) | MHD Jablonec nad Nisou 104, +0 |

### MHD Jablonec nad Nisou 105

9 out and 10 back at Horní Proseč in 13:18 - 17:59, every 30 to the minute. Every 60 leaves U Tenisu with 16 for 18; every 40 and 45 need the same 2 buses and lose the minutes and the gap to 101: every 30. Turn of 0 minutes at Horní Proseč as really (arrives and leaves at :14 / :44).

**MHD Jablonec nad Nisou 105** every 30, 2 buses: Jablonec nad Nisou, Kokonín, IMP 12:15 12:45 13:15 13:45 14:15 14:45 15:15 15:45 16:15 16:45 17:15 17:45 18:15 18:45 19:15 19:45 → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč (29 min); Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 12:14 12:44 13:14 13:44 14:14 14:44 15:14 15:44 16:14 16:44 17:14 17:44 18:14 18:44 19:14 19:44 → Jablonec nad Nisou, Kokonín, IMP (29 min).  

Real trips: 9 with an odd number, 10 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:18 Jablonec nad Nisou, Proseč nad Nisou, U Tenisu → Jablonec nad Nisou, Kokonín, IMP 13:43 (14) | MHD Jablonec nad Nisou 105, +0 |
| 13:30 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 13:44 (17) | MHD Jablonec nad Nisou 105, +0 |
| 13:44 Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč → Jablonec nad Nisou, Kokonín, IMP 14:13 (16) | MHD Jablonec nad Nisou 105, +0 |
| 13:45 Jablonec nad Nisou, Kokonín, IMP → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 14:14 (19) | MHD Jablonec nad Nisou 105, +0 |
| 14:14 Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč → Jablonec nad Nisou, Kokonín, IMP 14:43 (18) | MHD Jablonec nad Nisou 105, +0 |
| 14:15 Jablonec nad Nisou, Kokonín, IMP → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 14:44 (21) | MHD Jablonec nad Nisou 105, +0 |
| 14:44 Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč → Jablonec nad Nisou, Kokonín, IMP 15:13 (20) | MHD Jablonec nad Nisou 105, +0 |
| 14:45 Jablonec nad Nisou, Kokonín, IMP → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 15:14 (23) | MHD Jablonec nad Nisou 105, +0 |
| 15:14 Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč → Jablonec nad Nisou, Kokonín, IMP 15:43 (22) | MHD Jablonec nad Nisou 105, +0 |
| 15:15 Jablonec nad Nisou, Kokonín, IMP → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 15:44 (27) | MHD Jablonec nad Nisou 105, +0 |
| 15:44 Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč → Jablonec nad Nisou, Kokonín, IMP 16:13 (24) | MHD Jablonec nad Nisou 105, +0 |
| 15:45 Jablonec nad Nisou, Kokonín, IMP → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 16:14 (29) | MHD Jablonec nad Nisou 105, +0 |
| 16:14 Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč → Jablonec nad Nisou, Kokonín, IMP 16:43 (26) | MHD Jablonec nad Nisou 105, +0 |
| 16:15 Jablonec nad Nisou, Kokonín, IMP → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 16:44 (31) | MHD Jablonec nad Nisou 105, +0 |
| 16:44 Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč → Jablonec nad Nisou, autobusové nádraží 16:59 (28) | MHD Jablonec nad Nisou 105, +0 |
| 16:45 Jablonec nad Nisou, Kokonín, IMP → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 17:14 (33) | MHD Jablonec nad Nisou 105, +0 |
| 17:14 Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč → Jablonec nad Nisou, autobusové nádraží 17:29 (30) | MHD Jablonec nad Nisou 105, +0 |
| 17:30 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč 17:44 (35) | MHD Jablonec nad Nisou 105, +0 |
| 17:44 Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč → Jablonec nad Nisou, autobusové nádraží 17:59 (32) | MHD Jablonec nad Nisou 105, +0 |

### MHD Jablonec nad Nisou 107

16 each way every 30. The timetable marks every trip at Želivského: 107 of :20 runs on as 116, 107 of :50 as 106, both come back and run on as 107 (28 of the 38 links in through-links.tsv). Two lines, 4 buses; apart the real minutes need 3 + 2 + 2.

**MHD Jablonec nad Nisou 107 + 116 + 106** every 60, 2 buses: Jablonec nad Nisou, Žižkův vrch 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20 → Jablonec nad Nisou, Rýnovice, Želivského (27 min); Jablonec nad Nisou, Rýnovice, Želivského straight on to Jablonec nad Nisou, Jablonecké Paseky, nádraží, 23 min; Jablonec nad Nisou, Jablonecké Paseky, nádraží 12:16 13:16 14:16 15:16 16:16 17:16 18:16 19:16 → Jablonec nad Nisou, Rýnovice, Želivského (24 min); Jablonec nad Nisou, Rýnovice, Želivského straight on to Jablonec nad Nisou, Žižkův vrch, 27 min.  
**MHD Jablonec nad Nisou 107 + 106 + 116** every 60, 2 buses: Jablonec nad Nisou, Žižkův vrch 12:50 13:50 14:50 15:50 16:50 17:50 18:50 19:50 → Jablonec nad Nisou, Rýnovice, Želivského (27 min); Jablonec nad Nisou, Rýnovice, Želivského straight on to Jablonec nad Nisou, Jablonecké Paseky, nádraží, 23 min; Jablonec nad Nisou, Jablonecké Paseky, nádraží 12:46 13:46 14:46 15:46 16:46 17:46 18:46 19:46 → Jablonec nad Nisou, Rýnovice, Želivského (24 min); Jablonec nad Nisou, Rýnovice, Želivského straight on to Jablonec nad Nisou, Žižkův vrch, 27 min.  

Real trips: 16 with an odd number, 16 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:11 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Žižkův vrch 12:38 (83) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |
| 12:20 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, Želivského 12:47 (84) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 12:41 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Žižkův vrch 13:08 (35) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |
| 12:50 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, Želivského 13:17 (36) | MHD Jablonec nad Nisou 107 + 106 + 116, +0 |
| 13:11 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Žižkův vrch 13:38 (85) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |
| 13:20 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, Želivského 13:47 (86) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 13:41 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Žižkův vrch 14:08 (37) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |
| 13:50 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, Želivského 14:17 (38) | MHD Jablonec nad Nisou 107 + 106 + 116, +0 |
| 14:11 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Žižkův vrch 14:38 (87) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |
| 14:20 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, Želivského 14:47 (88) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 14:41 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Žižkův vrch 15:08 (39) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |
| 14:50 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, Želivského 15:17 (40) | MHD Jablonec nad Nisou 107 + 106 + 116, +0 |
| 15:11 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Žižkův vrch 15:38 (89) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |
| 15:20 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, Želivského 15:47 (90) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 15:41 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Žižkův vrch 16:08 (41) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |
| 15:50 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, Želivského 16:17 (42) | MHD Jablonec nad Nisou 107 + 106 + 116, +0 |
| 16:11 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Žižkův vrch 16:38 (91) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |
| 16:20 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, Želivského 16:47 (92) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 16:41 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Žižkův vrch 17:08 (43) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |
| 16:50 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, Želivského 17:17 (44) | MHD Jablonec nad Nisou 107 + 106 + 116, +0 |
| 17:11 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Žižkův vrch 17:38 (93) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |
| 17:20 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, Želivského 17:47 (94) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 17:41 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Žižkův vrch 18:08 (45) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |
| 17:50 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, Želivského 18:17 (46) | MHD Jablonec nad Nisou 107 + 106 + 116, +0 |
| 18:11 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Žižkův vrch 18:38 (95) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |
| 18:20 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, Želivského 18:47 (96) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 18:41 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Žižkův vrch 19:08 (47) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |
| 18:50 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, samoobsluha 19:12 (8) | MHD Jablonec nad Nisou 107 + 106 + 116, +0 |
| 19:14 Jablonec nad Nisou, Rýnovice, samoobsluha → Jablonec nad Nisou, Žižkův vrch 19:38 (11) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |
| 19:20 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, samoobsluha 19:42 (10) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 19:44 Jablonec nad Nisou, Rýnovice, samoobsluha → Jablonec nad Nisou, Žižkův vrch 20:08 (13) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |
| 19:50 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, Rýnovice, samoobsluha 20:12 (12) | MHD Jablonec nad Nisou 107 + 106 + 116, +0 |

### MHD Jablonec nad Nisou 106

On card 107.


Real trips: 7 with an odd number, 7 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:16 Jablonec nad Nisou, Jablonecké Paseky, nádraží → Jablonec nad Nisou, Rýnovice, Želivského 12:40 (35) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 12:18 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Jablonecké Paseky, nádraží 12:41 (34) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |
| 13:16 Jablonec nad Nisou, Jablonecké Paseky, nádraží → Jablonec nad Nisou, Rýnovice, Želivského 13:40 (37) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 13:18 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Jablonecké Paseky, nádraží 13:41 (36) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |
| 14:16 Jablonec nad Nisou, Jablonecké Paseky, nádraží → Jablonec nad Nisou, Rýnovice, Želivského 14:40 (39) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 14:18 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Jablonecké Paseky, nádraží 14:41 (38) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |
| 15:16 Jablonec nad Nisou, Jablonecké Paseky, nádraží → Jablonec nad Nisou, Rýnovice, Želivského 15:40 (41) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 15:18 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Jablonecké Paseky, nádraží 15:41 (40) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |
| 16:16 Jablonec nad Nisou, Jablonecké Paseky, nádraží → Jablonec nad Nisou, Rýnovice, Želivského 16:40 (43) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 16:18 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Jablonecké Paseky, nádraží 16:41 (42) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |
| 17:16 Jablonec nad Nisou, Jablonecké Paseky, nádraží → Jablonec nad Nisou, Rýnovice, Želivského 17:40 (45) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 17:18 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Jablonecké Paseky, nádraží 17:41 (44) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |
| 18:16 Jablonec nad Nisou, Jablonecké Paseky, nádraží → Jablonec nad Nisou, Rýnovice, Želivského 18:40 (47) | MHD Jablonec nad Nisou 107 + 116 + 106, +0 |
| 18:18 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, autobusové nádraží 18:29 (46) | MHD Jablonec nad Nisou 107 + 106 + 116, -1 |

### MHD Jablonec nad Nisou 116

On card 107. The early round to Jindřichov (6:08 / 6:18) is an hour before the one typed on 103.


Real trips: 6 with an odd number, 7 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:46 Jablonec nad Nisou, Jablonecké Paseky, nádraží → Jablonec nad Nisou, Rýnovice, Želivského 13:10 (85) | MHD Jablonec nad Nisou 107 + 106 + 116, +0 |
| 12:48 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Jablonecké Paseky, nádraží 13:11 (84) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |
| 13:46 Jablonec nad Nisou, Jablonecké Paseky, nádraží → Jablonec nad Nisou, Rýnovice, Želivského 14:10 (87) | MHD Jablonec nad Nisou 107 + 106 + 116, +0 |
| 13:48 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Jablonecké Paseky, nádraží 14:11 (86) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |
| 14:46 Jablonec nad Nisou, Jablonecké Paseky, nádraží → Jablonec nad Nisou, Rýnovice, Želivského 15:10 (89) | MHD Jablonec nad Nisou 107 + 106 + 116, +0 |
| 14:48 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Jablonecké Paseky, nádraží 15:11 (88) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |
| 15:46 Jablonec nad Nisou, Jablonecké Paseky, nádraží → Jablonec nad Nisou, Rýnovice, Želivského 16:10 (91) | MHD Jablonec nad Nisou 107 + 106 + 116, +0 |
| 15:48 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Jablonecké Paseky, nádraží 16:11 (90) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |
| 16:46 Jablonec nad Nisou, Jablonecké Paseky, nádraží → Jablonec nad Nisou, Rýnovice, Želivského 17:10 (93) | MHD Jablonec nad Nisou 107 + 106 + 116, +0 |
| 16:48 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Jablonecké Paseky, nádraží 17:11 (92) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |
| 17:46 Jablonec nad Nisou, Jablonecké Paseky, nádraží → Jablonec nad Nisou, Rýnovice, Želivského 18:10 (95) | MHD Jablonec nad Nisou 107 + 106 + 116, +0 |
| 17:48 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, Jablonecké Paseky, nádraží 18:11 (94) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |
| 18:48 Jablonec nad Nisou, Rýnovice, Želivského → Jablonec nad Nisou, autobusové nádraží 18:59 (96) | MHD Jablonec nad Nisou 107 + 116 + 106, -1 |

### MHD Jablonec nad Nisou 108

8 each way: every 60 gives 8 with 1 bus. The real 30-minute clock 13:04 - 16:53 would fit the same bus; named under To check.

**MHD Jablonec nad Nisou 108** every 60, 1 bus: Jablonec nad Nisou, Žižkův vrch 12:04 13:04 14:04 15:04 16:04 17:04 18:04 19:04 → Jablonec nad Nisou, autobusové nádraží (9 min); Jablonec nad Nisou, autobusové nádraží 12:15 13:15 14:15 15:15 16:15 17:15 18:15 19:15 → Jablonec nad Nisou, Žižkův vrch (8 min).  

Real trips: 8 with an odd number, 8 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:04 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, autobusové nádraží 13:13 (75) | MHD Jablonec nad Nisou 108, +0 |
| 13:15 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Žižkův vrch 13:23 (76) | MHD Jablonec nad Nisou 108, +0 |
| 13:34 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, autobusové nádraží 13:43 (77) | MHD Jablonec nad Nisou 108, -30 |
| 13:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Žižkův vrch 13:53 (78) | MHD Jablonec nad Nisou 108, -30 |
| 14:04 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, autobusové nádraží 14:13 (79) | MHD Jablonec nad Nisou 108, +0 |
| 14:15 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Žižkův vrch 14:23 (80) | MHD Jablonec nad Nisou 108, +0 |
| 14:34 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, autobusové nádraží 14:43 (81) | MHD Jablonec nad Nisou 108, -30 |
| 14:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Žižkův vrch 14:53 (82) | MHD Jablonec nad Nisou 108, -30 |
| 15:04 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, autobusové nádraží 15:13 (83) | MHD Jablonec nad Nisou 108, +0 |
| 15:15 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Žižkův vrch 15:23 (84) | MHD Jablonec nad Nisou 108, +0 |
| 15:34 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, autobusové nádraží 15:43 (85) | MHD Jablonec nad Nisou 108, -30 |
| 15:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Žižkův vrch 15:53 (86) | MHD Jablonec nad Nisou 108, -30 |
| 16:04 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, autobusové nádraží 16:13 (87) | MHD Jablonec nad Nisou 108, +0 |
| 16:15 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Žižkův vrch 16:23 (88) | MHD Jablonec nad Nisou 108, +0 |
| 16:34 Jablonec nad Nisou, Žižkův vrch → Jablonec nad Nisou, autobusové nádraží 16:43 (89) | MHD Jablonec nad Nisou 108, -30 |
| 16:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Žižkův vrch 16:53 (90) | MHD Jablonec nad Nisou 108, -30 |

### MHD Jablonec nad Nisou 109

Shift bus, 3 trips: exact, two rows with two times; the 14:43 leaves in the minute the 14:26 comes in, as really. The fourth is the real 5:27 (13:24 with the piece Jablonecké Paseky, nádraží - Jeronýmova).

**MHD Jablonec nad Nisou 109** every 480, 1 bus: Jablonec nad Nisou, Rýnovice, průmyslová zóna 14:10 14:43 → Jablonec nad Nisou, Jablonecké Paseky, nádraží (15 min); Jablonec nad Nisou, Jablonecké Paseky, nádraží 13:24 14:26 → Jablonec nad Nisou, Rýnovice, průmyslová zóna (17 min).  

Real trips: 1 with an odd number, 2 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 14:10 Jablonec nad Nisou, Rýnovice, průmyslová zóna → Jablonec nad Nisou, Jablonecké Paseky, nádraží 14:25 (24) | MHD Jablonec nad Nisou 109, +0 |
| 14:26 Jablonec nad Nisou, Jablonecké Paseky, nádraží → Jablonec nad Nisou, Rýnovice, průmyslová zóna 14:43 (21) | MHD Jablonec nad Nisou 109, +0 |
| 14:43 Jablonec nad Nisou, Rýnovice, průmyslová zóna → Jablonec nad Nisou, Jablonecké Paseky, ELP 14:56 (36) | MHD Jablonec nad Nisou 109, +0 |

### MHD Jablonec nad Nisou 110

4 in and 5 out, hourly at :39 / :23 but the short pair 14:53 / 15:11: every 60, 1 bus.

**MHD Jablonec nad Nisou 110** every 60, 1 bus: Jablonec nad Nisou, Mšeno, Arbesova MŠ 12:39 13:39 14:39 15:39 16:39 17:39 18:39 19:39 → Jablonec nad Nisou, autobusové nádraží (11 min); Jablonec nad Nisou, autobusové nádraží 12:23 13:23 14:23 15:23 16:23 17:23 18:23 19:23 → Jablonec nad Nisou, Mšeno, Arbesova MŠ (12 min).  

Real trips: 4 with an odd number, 5 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:23 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Mšeno, Arbesova MŠ 13:35 (12) | MHD Jablonec nad Nisou 110, +0 |
| 13:39 Jablonec nad Nisou, Mšeno, Arbesova MŠ → Jablonec nad Nisou, autobusové nádraží 13:50 (13) | MHD Jablonec nad Nisou 110, +0 |
| 14:23 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Mšeno, Arbesova MŠ 14:35 (16) | MHD Jablonec nad Nisou 110, +0 |
| 14:39 Jablonec nad Nisou, Mšeno, Arbesova MŠ → Jablonec nad Nisou, autobusové nádraží 14:50 (17) | MHD Jablonec nad Nisou 110, +0 |
| 14:53 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Mšeno, škola 15:02 (18) | 141, -3 |
| 15:11 Jablonec nad Nisou, Mšeno, škola → Jablonec nad Nisou, autobusové nádraží 15:20 (19) | MHD Jablonec nad Nisou 110, -30 |
| 15:23 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Mšeno, Arbesova MŠ 15:35 (20) | MHD Jablonec nad Nisou 110, +0 |
| 15:39 Jablonec nad Nisou, Mšeno, Arbesova MŠ → Jablonec nad Nisou, autobusové nádraží 15:50 (21) | MHD Jablonec nad Nisou 110, +0 |
| 16:23 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Mšeno, Arbesova MŠ 16:35 (24) | MHD Jablonec nad Nisou 110, +0 |

### MHD Jablonec nad Nisou 112

5 rounds and the 13:09 from the bus station: every 60 (8), 1 bus. Road of trip 25 with Slévárna, :13, so that it leaves the bus station at the real :39. The 13:09 from the bus station (12:39 and 13:39) is named.

**MHD Jablonec nad Nisou 112** every 60, 1 bus: Jablonec nad Nisou, Rýnovice, průmyslová zóna 12:13 13:13 14:13 15:13 16:13 17:13 18:13 19:13 → Jablonec nad Nisou, Rýnovice, průmyslová zóna (44 min).  

Real trips: 6 with an odd number, 0 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:09 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Rýnovice, průmyslová zóna 13:27 (19) | MHD Jablonec nad Nisou 112, +26 |
| 13:17 Jablonec nad Nisou, Rýnovice, průmyslová zóna → Jablonec nad Nisou, Rýnovice, průmyslová zóna 13:57 (21) | MHD Jablonec nad Nisou 112, -4 |
| 13:47 Jablonec nad Nisou, Rýnovice, průmyslová zóna → Jablonec nad Nisou, Rýnovice, průmyslová zóna 14:27 (23) | MHD Jablonec nad Nisou 112, +26 |
| 14:13 Jablonec nad Nisou, Rýnovice, průmyslová zóna → Jablonec nad Nisou, Rýnovice, průmyslová zóna 14:57 (25) | MHD Jablonec nad Nisou 112, +0 |
| 14:47 Jablonec nad Nisou, Rýnovice, průmyslová zóna → Jablonec nad Nisou, Rýnovice, Ostrý Roh 15:21 (27) | MHD Jablonec nad Nisou 112, +26 |
| 15:17 Jablonec nad Nisou, Rýnovice, průmyslová zóna → Jablonec nad Nisou, Rýnovice, Ostrý Roh 15:51 (29) | MHD Jablonec nad Nisou 112, -4 |

### MHD Jablonec nad Nisou 113

9 out, 8 back; the 17:30 goes home to Rychnov. Marked as running straight on at Kokonín. Changed after the review: every 60 gave 8 for 9, and four stops have no other line. Every 40 from 12:15 gives 12 with the same 1 bus, all within 10 minutes but the 15:15 (20).

**MHD Jablonec nad Nisou 113** every 40, 1 bus: Jablonec nad Nisou, autobusové nádraží 12:15 12:55 13:35 14:15 14:55 15:35 16:15 16:55 17:35 18:15 18:55 19:35 → Jablonec nad Nisou, Kokonín, pošta (13 min); Jablonec nad Nisou, Kokonín, pošta straight on to Jablonec nad Nisou, autobusové nádraží, 12 min.  

Real trips: 9 with an odd number, 8 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:15 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Kokonín, pošta 12:28 (7) | MHD Jablonec nad Nisou 113, +0 |
| 12:29 Jablonec nad Nisou, Kokonín, pošta → Jablonec nad Nisou, autobusové nádraží 12:41 (6) | MHD Jablonec nad Nisou 113, -1 |
| 13:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Kokonín, pošta 13:58 (9) | MHD Jablonec nad Nisou 113, -10 |
| 13:59 Jablonec nad Nisou, Kokonín, pošta → Jablonec nad Nisou, autobusové nádraží 14:11 (8) | MHD Jablonec nad Nisou 113, -11 |
| 14:15 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Kokonín, pošta 14:28 (11) | MHD Jablonec nad Nisou 113, +0 |
| 14:29 Jablonec nad Nisou, Kokonín, pošta → Jablonec nad Nisou, autobusové nádraží 14:41 (10) | MHD Jablonec nad Nisou 113, -1 |
| 14:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Kokonín, pošta 14:58 (13) | MHD Jablonec nad Nisou 113, +10 |
| 14:59 Jablonec nad Nisou, Kokonín, pošta → Jablonec nad Nisou, autobusové nádraží 15:11 (20) | MHD Jablonec nad Nisou 113, +9 |
| 15:15 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Kokonín, pošta 15:28 (15) | MHD Jablonec nad Nisou 113, -20 |
| 15:29 Jablonec nad Nisou, Kokonín, pošta → Jablonec nad Nisou, autobusové nádraží 15:41 (12) | MHD Jablonec nad Nisou 113, +19 |
| 15:45 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Kokonín, pošta 15:58 (17) | MHD Jablonec nad Nisou 113, -10 |
| 15:59 Jablonec nad Nisou, Kokonín, pošta → Jablonec nad Nisou, autobusové nádraží 16:11 (14) | MHD Jablonec nad Nisou 113, -11 |
| 16:15 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Kokonín, pošta 16:28 (19) | MHD Jablonec nad Nisou 113, +0 |
| 16:29 Jablonec nad Nisou, Kokonín, pošta → Jablonec nad Nisou, autobusové nádraží 16:41 (16) | MHD Jablonec nad Nisou 113, -1 |
| 17:00 Jablonec nad Nisou, autobusové nádraží → Jablonec nad Nisou, Kokonín, pošta 17:13 (21) | MHD Jablonec nad Nisou 113, -5 |
| 17:14 Jablonec nad Nisou, Kokonín, pošta → Jablonec nad Nisou, autobusové nádraží 17:26 (18) | MHD Jablonec nad Nisou 113, -6 |
| 17:30 Jablonec nad Nisou, autobusové nádraží → Rychnov u Jablonce nad Nisou, nádraží 17:54 (23) | MHD Jablonec nad Nisou 101, +15 |

## Through links

`through-links.tsv`: 38 links whose second trip leaves 12:00-20:00. 37 typed: 851 + 851 (one trip in two pieces), 107 with 106 and 116 at Želivského (28), 113 at Kokonín (8). 1 dropped: 746 + 747. The same 38 as in registers/LBK/through.tsv since that also reads the notes of type p in the town files ("pokračuje jako linka č. ...").
Without a mark in the timetable: 745 + 747 (turn of 1 minute, three times a day, no empty run) and 103 + 102 (5 minutes at ELP every hour, 2 buses instead of 3, four rows, only real minutes).

## Trips on order

No trip of the page runs only when ordered by phone. Single stops do: Desná, Souš from Tanvald (747, its only buses that way in the afternoon), Kunratice, Nad Lukášovem and Lukášov, Koruna towards Liberec (141, always), Smržovka, dolní nádraží (744); these are named on the cards. Not named, because the place has other buses: Rádlo, odbočka back (115), Bzí, kostel from Jablonec (841), Desná, porcelánka at 17:37 and porcelánka and otočka at 17:49 (748), Horská Kamenice and Malá Horka at 15:50 (851), Jiřetín on the way to Josefův Důl (744).

## Checks (after the review; with Liberec, Liberecko, Semilsko and Českolipsko as they stood then, and Hradecko - Jičínsko, Trutnovsko)

- `settle_check --min 2`: rows of 104 (Lukášov 10 -> 8, Lukášov - Horní Maxov 3 -> 0) and Lukášov - Jablonecké Paseky with 141 (27 -> 24), named on card 104. The check splits Jablonec, Rychnov and Lučany by the spellings of the timetable (n.Nisou, n.N., nad Nisou), so the page was counted once more by hand with one name per stop, for every stop and direction to 111 big stops: short by one single trip each are 103 (19:31), 113 (17:30, only on to Rychnov), 141 (17 -> 16 by Jablonecké Paseky), 746 (the round of 11:58 in the window), 341 (15:03 to Frýdštejn), 748 (13:58 to Desná, odbočka), 853 (14:03 round) and 102 by the school; each is named on its card.
- `far_check` (45 minutes): 853 14:03 at Radčice, Loužnice and Zásada, named and under To check. With 25 minutes: nothing over 30.
- `places_check`: no settlement on no line. Six stops with morning buses only or one bus (Harrachov, škola; Jízdárna; Příchovice, Tesařov; two stations in Smržovka; the school in Jablonec).
- `fast_check`: none. 150 is a shift bus and typed.
- `spacing_check`: nothing to move. By hand (mean wait 12:00-20:00 with the real buses of Semilsko and Liberecko on both sides, every pair of stops with four real buses or more): longest gain 4 minutes (104 at Lukášov, 741 at Lučany), 7 at Sestroňovice; the town lines meet at the bus station at :00, :15, :30 and :45 as really.
- `double_check`: 141 with 102 at ELP three times (:30 and :31, really so), 107 with 112 at Rýnovice, samoobsluha (112 at the minutes of its 14:13 trip, apart from Mšeno, U Jelena on), 741 Rýnovice with 109 once (14:18 and 14:10, two real buses).
- `village_check`: none thin. `thin_both`: only 104 Belgická - křižovatka (Lukášov). `simplify_check`: LIMIT 0; SWITCH 745 + 747, 103 + 102, both 107 lines.
- `oneway_check`: rounds (746, 851 Horská Kamenice, 744) and single trips named on the cards; Liberec, Babylon, where 141 calls only on the way back (really also at 17:57, 18:27 and 19:02 out), is a stop of the town buses.
- `path_check`: 341 14:03 and 742 14:34 run the other road of their line, named on the cards. `branch_check`: 851 (15:50 ends at Jirkov), 104 (the ends in turn). `passing_check` EACH WAY: 108, 113, 851, 151, 141, all intervals whose minutes differ, under To check or on the card. Its ONE WAY rows of 107, 106 and 116 are none: it does not read a row that runs straight on without a time of its own.
- Step 4: 45 of 103 timed rows have a departure without a real bus within 3 minutes or fewer departures than real trips in the two hours of the model: intervals of this page run on where the real buses stop or change their minutes; each is named on the card or under To check.
- Buses were followed round every line with the slowest real running time 11:00-20:30 on the same road: no line needs one more, shortest turns 0 where the real bus does so (105, 103 Jindřichov, 109), 1 (103 + 102, 852 Zbytky, 342 with its two slowest trips) and 2 minutes.


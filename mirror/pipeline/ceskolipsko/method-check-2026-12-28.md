# Method check, Českolipsko, 28 Dec 2026

Timetable: CIS JŘ export of 25 Dec 2026, service day Tue 12 Jan 2027. Real trips: every trip that leaves its first stop 12:00-20:00. Typed: the departures in the same eight hours. The last column is the typed departure nearest to the trip on the road they share (minutes later +, earlier -).

Bus counts follow each bus round with the slowest real trip of 12:00-18:00 on the road (authoring/check_design.py, SLOW).

## Totals

47 public lines, 62 Simutrans lines, 135 rows, 182 typed times, 27 lines every 480, 84 buses. Of these the regional lines have 61 and the town lines 23. The real regional trips of 12:00-20:00 need 58 buses when every bus may take any trip that starts in the village where it stands (48 trips are on the road at once at 14:15); the town lines 17 (17 at once at 13:25).

## Line by line

### 240

Liberec - Nový Bor with 440: 9 real buses out (12:10 to 18:10) and the 14:10 to Jablonné, 7 back. 240 has three kinds of trips: the shift bus 12:10 / 14:07 (exact, repeats every 480: 4:42, 20:10, 6:07, 22:07), the 17:10 through to Česká Lípa (more out than back: Liberec - Česká Lípa 2, back 1) and the short trips Nový Bor - Jablonné. Every 240 the one bus runs a second round (16:10 / 18:07) instead of standing eight hours. The short line has the 14:10 / 14:44 exact and 15:20 / 15:54 for the 15:10 and the Liberec buses of 15:35. The review asked for the real 15:10 instead of 15:20: it does not hold with one bus (Nový Bor 14:10 - Jablonné 14:42, back 14:44 - Nový Bor 15:17), so 15:20 stays, in the same minute as 441.

**240** every 240, 1 bus: Liberec, autobusové nádraží 12:10 16:10 → Česká Lípa, Obecní les (92 min); Česká Lípa, Obecní les 14:07 18:07 → Liberec, autobusové nádraží (108 min).  
**240 Jablonné** every 480, 1 bus: Nový Bor, autobusové nádraží 14:10 15:20 → Jablonné v Podještědí, Zdislavy z Lemberka (32 min); Jablonné v Podještědí, Zdislavy z Lemberka 14:44 15:54 → Nový Bor, autobusové nádraží (33 min).  

Real trips: 4 with an odd number, 4 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:10 Liberec, autobusové nádraží → Česká Lípa, Obecní les 13:42 (14) | 240, +0 |
| 14:07 Česká Lípa, Obecní les → Liberec, autobusové nádraží 15:55 (11) | 240, +0 |
| 14:10 Liberec, autobusové nádraží → Jablonné v Podještědí, železniční stanice 14:38 (12) | 440, +0 |
| 14:10 Nový Bor, autobusové nádraží → Jablonné v Podještědí, Zdislavy z Lemberka 14:42 (13) | 240 Jablonné, +0 |
| 14:44 Jablonné v Podještědí, Zdislavy z Lemberka → Nový Bor, autobusové nádraží 15:17 (44) | 240 Jablonné, +0 |
| 15:10 Nový Bor, autobusové nádraží → Jablonné v Podještědí, Zdislavy z Lemberka 15:42 (15) | 240 Jablonné, +10 |
| 16:10 Nový Bor, autobusové nádraží → Cvikov, autobusová stanice 16:25 (17) | 441, +10 |
| 17:10 Liberec, autobusové nádraží → Česká Lípa, autobusové nádraží 18:35 (16) | 440, +0, as far as Nový Bor, autobusové nádraží |

### 440

The hourly clock :10 at Liberec, :40 at Nový Bor holds for 7 of 9 and 6 of 7 real trips with 240 counted in. Offered: 440 every 60 (3 buses) beside 240 rides together with it at 12:10 / 16:10 and 14:40 / 18:40; every 240 with three slots needs the same 3 buses and leaves the fourth to 240. The shift trips to Průmyslová zóna Jih are exact every 480 (4:15, 12:15, 20:15 out; 6:15, 14:15, 22:15 back). 13:35 and 15:35: three trips more out than back; as a line of their own 2 buses. Liberec - Jablonné 10 real, 9 typed; back 7 real, 9 typed.

**440** every 240, 3 buses: Liberec, autobusové nádraží 13:10 14:10 15:10 17:10 18:10 19:10 → Nový Bor, autobusové nádraží (67 min); Nový Bor, autobusové nádraží 12:40 13:40 15:40 16:40 17:40 19:40 → Liberec, autobusové nádraží (65 min).  
**440 Průmyslová zóna Jih** every 480, 1 bus: Nový Bor, autobusové nádraží 12:15 → Liberec, Průmyslová zóna Jih (80 min); Liberec, Průmyslová zóna Jih 14:15 → Nový Bor, autobusové nádraží (89 min).  

Real trips: 6 with an odd number, 7 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:15 Nový Bor, autobusové nádraží → Liberec, Průmyslová zóna Jih 13:35 (17) | 440 Průmyslová zóna Jih, +0 |
| 13:10 Liberec, autobusové nádraží → Nový Bor, autobusové nádraží 14:12 (16) | 440, +0 |
| 13:35 Liberec, autobusové nádraží → Nový Bor, autobusové nádraží 14:57 (18) | 440, -25 |
| 13:40 Nový Bor, autobusové nádraží → Liberec, autobusové nádraží 14:45 (19) | 440, +0 |
| 14:15 Liberec, Průmyslová zóna Jih → Nový Bor, autobusové nádraží 15:44 (20) | 440 Průmyslová zóna Jih, +0 |
| 15:05 Liberec, autobusové nádraží → Nový Bor, autobusové nádraží 16:12 (22) | 440, +5 |
| 15:35 Liberec, autobusové nádraží → Nový Bor, autobusové nádraží 16:39 (24) | 440, -25 |
| 15:40 Nový Bor, autobusové nádraží → Liberec, autobusové nádraží 16:45 (21) | 440, +0 |
| 16:05 Liberec, autobusové nádraží → Nový Bor, autobusové nádraží 17:14 (26) | 240, +5 |
| 16:40 Nový Bor, autobusové nádraží → Liberec, autobusové nádraží 17:45 (23) | 440, +0 |
| 17:40 Nový Bor, autobusové nádraží → Liberec, autobusové nádraží 18:45 (25) | 440, +0 |
| 18:10 Liberec, autobusové nádraží → Nový Bor, autobusové nádraží 19:17 (28) | 440, +0 |
| 18:40 Nový Bor, autobusové nádraží → Liberec, autobusové nádraží 19:49 (27) | 240, +3 |

### 441

Real minutes on the clock :20 / :00 - :05, 6 out and 4 back (and Cvikov 16:27). Hourly with the 2 real buses. Both ways by Dolní Světlá (roads of trips 17 and 12), which has three buses each way really: 88 minutes for the round, 1 minute at Krompach as the real one (17:20 - 18:04, 18:05).

**441** every 60, 2 buses: Nový Bor, autobusové nádraží 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20 → Krompach, kostel (44 min); Krompach, kostel 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Nový Bor, autobusové nádraží (43 min).  

Real trips: 6 with an odd number, 5 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:20 Nový Bor, autobusové nádraží → Krompach, kostel 13:59 (9) | 441, +0 |
| 14:00 Krompach, kostel → Nový Bor, autobusové nádraží 14:43 (12) | 441, +5 |
| 14:20 Nový Bor, autobusové nádraží → Krompach, kostel 14:59 (11) | 441, +0 |
| 15:00 Krompach, kostel → Nový Bor, autobusové nádraží 15:45 (14) | 441, +5 |
| 15:20 Nový Bor, autobusové nádraží → Krompach, kostel 15:59 (13) | 441, +0 |
| 16:00 Krompach, kostel → Cvikov, autobusová stanice 16:24 (16) | 441, +5 |
| 16:20 Nový Bor, autobusové nádraží → Krompach, kostel 17:04 (15) | 441, +0 |
| 16:27 Cvikov, autobusová stanice → Nový Bor, autobusové nádraží 16:45 (26) | 441, +3 |
| 17:20 Nový Bor, autobusové nádraží → Krompach, kostel 18:04 (17) | 441, +0 |
| 18:05 Krompach, kostel → Nový Bor, autobusové nádraží 18:43 (18) | 441, +0 |
| 19:20 Nový Bor, autobusové nádraží → Krompach, kostel 20:00 (19) | 441, +0 |

### 451

10 out, 9 back, 2 real buses. Every 60 at :30 / :05 is real for 8 and 7 of them; the peak bus 15:00 / 15:32 / 16:00 / 16:32 is a real bus. Every 40 (12 each way, 2 buses) leaves most real minutes. NB :03 instead of :05: 3 minutes for the turn at Česká Lípa. With 400 (Mělnicko, :15 and odd :45 to Nový Bor) the road has a bus about every 15 minutes.

**451** every 60, 1 bus: Česká Lípa, autobusové nádraží 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30 → Nový Bor, autobusové nádraží (28 min); Nový Bor, autobusové nádraží 12:03 13:03 14:03 15:03 16:03 17:03 18:03 19:03 → Česká Lípa, autobusové nádraží (25 min).  
**451 15:00** every 480, 1 bus: Česká Lípa, autobusové nádraží 15:00 16:00 → Nový Bor, autobusové nádraží (28 min); Nový Bor, autobusové nádraží 15:32 16:32 → Česká Lípa, autobusové nádraží (25 min).  

Real trips: 10 with an odd number, 9 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:05 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 12:30 (24) | 451, -2 |
| 12:30 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 12:58 (21) | 451, +0 |
| 13:05 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 13:30 (26) | 451, -2 |
| 13:30 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 13:58 (23) | 451, +0 |
| 14:05 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 14:36 (27) | 240, +8 |
| 14:05 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 14:30 (30) | 451, -2 |
| 14:30 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 14:58 (29) | 451, +0 |
| 15:00 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 15:28 (31) | 451 15:00, +0 |
| 15:05 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 15:30 (34) | 451, -2 |
| 15:30 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 15:58 (33) | 451, +0 |
| 15:32 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 15:57 (36) | 451 15:00, +0 |
| 16:00 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 16:28 (35) | 451 15:00, +0 |
| 16:05 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 16:30 (38) | 451, -2 |
| 16:30 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 16:58 (37) | 451, +0 |
| 16:32 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 16:57 (40) | 451 15:00, +0 |
| 17:05 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 17:30 (42) | 451, -2 |
| 17:35 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 17:59 (41) | 451, -5 |
| 18:35 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 18:59 (45) | 451, -5 |
| 19:25 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 19:50 (48) | 457 Česká Lípa, +5 |

### 455

9 out, 8 back, 2 real buses. Every 60 at :45. 14:20 is a ninth trip within 25 minutes of a slot.

**455** every 60, 2 buses: Nový Bor, autobusové nádraží 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45 → Česká Lípa, autobusové nádraží (31 min); Česká Lípa, autobusové nádraží 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45 → Nový Bor, autobusové nádraží (28 min).  

Real trips: 8 with an odd number, 9 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:40 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 13:13 (17) | 455, +5 |
| 12:45 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 13:16 (18) | 455, +0 |
| 13:40 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 14:13 (19) | 455, +5 |
| 13:45 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 14:16 (20) | 455, +0 |
| 14:20 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 14:51 (22) | 453, -4 |
| 14:35 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 15:13 (21) | 451, -5 |
| 14:45 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 15:16 (24) | 455, +0 |
| 15:45 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 16:13 (23) | 455, +0 |
| 15:45 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 16:16 (26) | 455, +0 |
| 16:45 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 17:13 (25) | 455, +0 |
| 16:45 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 17:16 (28) | 455, +0 |
| 17:45 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 18:13 (27) | 455, +0 |
| 17:45 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 18:16 (30) | 455, +0 |
| 18:45 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 19:13 (29) | 455, +0 |
| 19:00 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 19:29 (32) | 451, +3 |
| 19:45 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 20:13 (31) | 455, +0 |
| 19:55 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 20:26 (34) | 451, +8 |

### 453

5 each way at hourly minutes, 2 real buses: hourly stays hourly (ruling 1). Every 90 would need 1 bus but moves half of the trips by 30 minutes. To Česká Lípa on the road of trip 16 by Svitava, obratiště (its only stop); slowest trip back 47 minutes (13): in at :00, out at :02.

**453** every 60, 2 buses: Cvikov, sídliště 12:02 13:02 14:02 15:02 16:02 17:02 18:02 19:02 → Česká Lípa, autobusové nádraží (45 min); Česká Lípa, autobusové nádraží 12:13 13:13 14:13 15:13 16:13 17:13 18:13 19:13 → Cvikov, sídliště (45 min).  

Real trips: 5 with an odd number, 5 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:05 Cvikov, autobusová stanice → Česká Lípa, autobusové nádraží 12:44 (12) | 453, +1 |
| 13:15 Česká Lípa, autobusové nádraží → Cvikov, sídliště 13:57 (11) | 453, -2 |
| 13:58 Cvikov, sídliště → Česká Lípa, autobusové nádraží 14:44 (14) | 453, +4 |
| 14:12 Česká Lípa, autobusové nádraží → Cvikov, sídliště 14:59 (13) | 453, +1 |
| 14:59 Cvikov, sídliště → Česká Lípa, autobusové nádraží 15:44 (16) | 453, +3 |
| 15:12 Česká Lípa, autobusové nádraží → Cvikov, sídliště 15:57 (15) | 453, +1 |
| 16:02 Cvikov, sídliště → Česká Lípa, autobusové nádraží 16:44 (18) | 453, +0 |
| 16:15 Česká Lípa, autobusové nádraží → Cvikov, sídliště 16:57 (17) | 453, -2 |
| 17:02 Cvikov, sídliště → Česká Lípa, autobusové nádraží 17:44 (20) | 453, +0 |
| 17:15 Česká Lípa, autobusové nádraží → Cvikov, autobusová stanice 17:54 (19) | 453, -2 |

### 456

6 each way, hourly, 2 real buses. Two roads with stops of their own (na kopci; four stops of Okrouhlá): every 120 each, 1 bus each; one line for all would lose the direct ride Okrouhlá - Česká Lípa. Crystalex is the real end of trips 16, 22, 26, 19 and 25.

**456** every 120, 1 bus: Česká Lípa, autobusové nádraží 13:50 15:50 17:50 19:50 → Nový Bor, Crystalex (33 min); Nový Bor, Crystalex 12:25 14:25 16:25 18:25 → Česká Lípa, autobusové nádraží (37 min).  
**456 Okrouhlá** every 120, 1 bus: Česká Lípa, autobusové nádraží 12:50 14:50 16:50 18:50 → Nový Bor, autobusové nádraží (40 min); Nový Bor, autobusové nádraží 13:32 15:32 17:32 19:32 → Česká Lípa, autobusové nádraží (40 min).  

Real trips: 6 with an odd number, 6 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:30 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 13:02 (15) | 456, +0 |
| 13:50 Česká Lípa, autobusové nádraží → Nový Bor, Crystalex 14:23 (16) | 456, +0 |
| 14:25 Nový Bor, Crystalex → Česká Lípa, autobusové nádraží 15:02 (19) | 456, +0 |
| 14:45 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 15:25 (20) | 455, +0 |
| 15:30 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 16:02 (21) | 451 15:00, +2 |
| 15:50 Česká Lípa, autobusové nádraží → Nový Bor, Crystalex 16:23 (22) | 456, +0 |
| 16:25 Nový Bor, Crystalex → Česká Lípa, autobusové nádraží 17:02 (25) | 456, +0 |
| 16:50 Česká Lípa, autobusové nádraží → Nový Bor, Crystalex 17:23 (26) | 456 Okrouhlá, +0, as far as Nový Bor, autobusové nádraží |
| 17:30 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 18:02 (27) | 456 Okrouhlá, +2 |
| 17:50 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 18:21 (28) | 456, +0 |
| 18:32 Nový Bor, autobusové nádraží → Česká Lípa, autobusové nádraží 19:12 (29) | 456, -2 |
| 18:50 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 19:30 (30) | 456 Okrouhlá, +0 |

### 457

Slunečná 2 rounds from Nový Bor (17 / 18, 23 / 24) and one pair to Česká Lípa (13 at 11:30, 14 at 12:45): two lines of two rows; one line would have six rows. The rounds every 120 since the review (ruling 8): 13:35, 14:02, 16:02 exact, 15:40 five minutes earlier, the same bus. Every 120 between the far ends (1 bus for all) was 60 minutes off for the ways back of 14:02 and 16:02. Once in eight hours the 11:35 follows the 11:30 to Česká Lípa. The real bus of 11:30 comes as 474 (live map, 28 Dec); joined they would have more than four rows.

**457** every 120, 1 bus: Nový Bor, autobusové nádraží 13:35 15:35 17:35 19:35 → Slunečná, otočka (25 min); Slunečná, otočka 12:02 14:02 16:02 18:02 → Nový Bor, autobusové nádraží (21 min).  
**457 Česká Lípa** every 480, 1 bus: Nový Bor, autobusové nádraží 19:30 → Česká Lípa, autobusové nádraží (40 min); Česká Lípa, autobusové nádraží 12:45 → Nový Bor, autobusové nádraží (39 min).  

Real trips: 2 with an odd number, 3 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:45 Česká Lípa, autobusové nádraží → Nový Bor, autobusové nádraží 13:24 (14) | 455, +0 |
| 13:35 Nový Bor, autobusové nádraží → Slunečná, otočka 14:00 (17) | 457, +0 |
| 14:02 Slunečná, otočka → Nový Bor, autobusové nádraží 14:23 (18) | 457, +0 |
| 15:40 Nový Bor, autobusové nádraží → Slunečná, otočka 16:00 (23) | 457, -5 |
| 16:02 Slunečná, otočka → Nový Bor, autobusové nádraží 16:23 (24) | 457, +0 |

### 459

2 each way and the short 14:00 from Zákupy to Velenice (262 at 14:25 on the same road). Every 240 since the review (ruling 8): 12:45 and 16:55 five minutes off, 18:10 exact, 14:10 instead of the start at Velenice 14:16; 1 bus.

**459** every 240, 1 bus: Nový Bor, autobusové nádraží 12:50 16:50 → Brniště, náves (54 min); Brniště, náves 14:10 18:10 → Nový Bor, autobusové nádraží (55 min).  

Real trips: 3 with an odd number, 2 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:45 Nový Bor, autobusové nádraží → Brniště, náves 13:39 (3) | 459, +5 |
| 14:00 Zákupy, náměstí → Velenice, prodejna 14:14 (41) | 262, +26 |
| 14:16 Velenice, prodejna → Nový Bor, autobusové nádraží 15:05 (4) | 459, +0 |
| 16:55 Nový Bor, autobusové nádraží → Brniště, náves 17:49 (5) | 459, -5 |
| 18:10 Brniště, náves → Nový Bor, autobusové nádraží 19:05 (6) | 459, +0 |

### 461

8 through trips each way, 3 to Kamenický Šenov, sídliště. Every 60 at the real minutes; out by Horní Prysk (road of trip 25), which has one real bus from Nový Bor (13:35): 5 minutes more, no bus. :24 is real for 13:24, 15:24, 16:24, 17:24. The three school trips exact, one bus. File 4297.zip (16:41 at the bus station).

**461** every 60, 2 buses: Nový Bor, náměstí Míru 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 → Česká Kamenice, Pražská (45 min); Česká Kamenice, Pražská 12:24 13:24 14:24 15:24 16:24 17:24 18:24 19:24 → Nový Bor, náměstí Míru (47 min).  
**461 Kamenický Šenov** every 480, 1 bus: Nový Bor, základní škola U Lesa 13:00 14:00 15:00 → Kamenický Šenov, sídliště (26 min); Kamenický Šenov, sídliště 13:29 14:29 15:29 → Nový Bor, základní škola U Lesa (28 min).  

Real trips: 11 with an odd number, 11 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:35 Nový Bor, náměstí Míru → Česká Kamenice, Pražská 13:15 (21) | 461, +0 |
| 12:35 Česká Kamenice, Pražská → Nový Bor, autobusové nádraží 13:08 (24) | 461, -11 |
| 13:00 Nový Bor, základní škola U Lesa → Kamenický Šenov, sídliště 13:26 (23) | 461 Kamenický Šenov, +0 |
| 13:24 Česká Kamenice, Pražská → Nový Bor, autobusové nádraží 14:07 (28) | 461, +0 |
| 13:29 Kamenický Šenov, sídliště → Nový Bor, základní škola U Lesa 13:57 (26) | 461 Kamenický Šenov, +0 |
| 13:35 Nový Bor, náměstí Míru → Česká Kamenice, Pražská 14:20 (25) | 461, +0 |
| 14:00 Nový Bor, základní škola U Lesa → Kamenický Šenov, sídliště 14:26 (27) | 461 Kamenický Šenov, +0 |
| 14:29 Kamenický Šenov, sídliště → Nový Bor, náměstí Míru 14:56 (30) | 461 Kamenický Šenov, +0 |
| 14:30 Česká Kamenice, Pražská → Nový Bor, náměstí Míru 15:16 (32) | 461, -6 |
| 14:35 Nový Bor, náměstí Míru → Česká Kamenice, Pražská 15:15 (29) | 461, +0 |
| 15:05 Nový Bor, autobusové nádraží → Kamenický Šenov, sídliště 15:26 (31) | 461 Kamenický Šenov, +0 |
| 15:24 Česká Kamenice, Pražská → Nový Bor, náměstí Míru 16:11 (36) | 461, +0 |
| 15:29 Kamenický Šenov, sídliště → Nový Bor, náměstí Míru 15:56 (34) | 461 Kamenický Šenov, +0 |
| 15:35 Nový Bor, náměstí Míru → Česká Kamenice, Pražská 16:15 (33) | 461, +0 |
| 16:24 Česká Kamenice, Pražská → Nový Bor, náměstí Míru 17:11 (38) | 461, +0 |
| 16:35 Nový Bor, náměstí Míru → Česká Kamenice, Pražská 17:15 (35) | 461, +0 |
| 17:24 Česká Kamenice, Pražská → Nový Bor, náměstí Míru 18:11 (40) | 461, +0 |
| 17:35 Nový Bor, náměstí Míru → Česká Kamenice, Pražská 18:15 (37) | 461, +0 |
| 18:35 Nový Bor, náměstí Míru → Česká Kamenice, Pražská 19:15 (39) | 461, +0 |
| 18:45 Česká Kamenice, Pražská → Nový Bor, náměstí Míru 19:19 (42) | 461, -21 |
| 19:35 Nový Bor, náměstí Míru → Česká Kamenice, Pražská 20:12 (41) | 461, +0 |
| 19:37 Česká Kamenice, Pražská → Nový Bor, autobusové nádraží 20:08 (44) | 461, -13 |

### 462

9 each way, the two short ones to Volfartice counted. The hours alternate really between Nový Svět (12:35 - 14:30) and the housing estate (from 15:35): two lines every 120, each 1 bus, 8 each way, and Dolní Prysk and the housing estate keep a direct bus to Česká Lípa. 14:00 / 14:29 within 25 minutes.

**462** every 120, 1 bus: Česká Lípa, autobusové nádraží 12:35 14:35 16:35 18:35 → Česká Kamenice, Pražská (55 min); Česká Kamenice, Pražská 13:42 15:42 17:42 19:42 → Česká Lípa, autobusové nádraží (48 min).  
**462 Prysk** every 120, 1 bus: Česká Lípa, autobusové nádraží 13:35 15:35 17:35 19:35 → Česká Kamenice, Pražská (57 min); Česká Kamenice, Pražská 12:33 14:33 16:33 18:33 → Česká Lípa, autobusové nádraží (57 min).  

Real trips: 9 with an odd number, 9 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:35 Česká Lípa, autobusové nádraží → Česká Kamenice, Pražská 13:30 (17) | 462, +0 |
| 12:55 Kamenický Šenov, náměstí → Česká Lípa, Litoměřická 13:38 (20) | 462 Prysk, -9, as far as Česká Lípa, autobusové nádraží |
| 13:32 Česká Lípa, autobusové nádraží → Česká Kamenice, Pražská 14:30 (19) | 462 Prysk, +3 |
| 13:42 Česká Kamenice, Pražská → Česká Lípa, autobusové nádraží 14:30 (22) | 462, +0 |
| 14:00 Česká Lípa, autobusové nádraží → Volfartice, obecní úřad 14:25 (43) | 462 Prysk, -25 |
| 14:10 Česká Lípa, Litoměřická → Česká Kamenice, Pražská 15:30 (21) | 462, +5 |
| 14:29 Volfartice, obecní úřad → Česká Lípa, autobusové nádraží 14:50 (44) | 462, -18 |
| 14:42 Česká Kamenice, Pražská → Česká Lípa, autobusové nádraží 15:30 (24) | 462 Prysk, -9 |
| 15:35 Česká Lípa, autobusové nádraží → Kamenický Šenov, sídliště 16:21 (23) | 462 Prysk, +0 |
| 15:42 Česká Kamenice, Pražská → Česká Lípa, autobusové nádraží 16:30 (26) | 462, +0 |
| 16:35 Česká Lípa, autobusové nádraží → Kamenický Šenov, sídliště 17:21 (25) | 462, +0, as far as Kamenický Šenov, vlečka |
| 16:42 Kamenický Šenov, sídliště → Česká Lípa, Svatopluka Čecha 17:35 (28) | 462 Prysk, +0, as far as Česká Lípa, autobusové nádraží |
| 17:35 Česká Lípa, autobusové nádraží → Česká Kamenice, Pražská 18:32 (27) | 462 Prysk, +0 |
| 17:42 Kamenický Šenov, sídliště → Česká Lípa, autobusové nádraží 18:30 (30) | 462, +3 |
| 18:25 Česká Lípa, Svatopluka Čecha → Kamenický Šenov, sídliště 19:21 (29) | 462, +0, as far as Kamenický Šenov, vlečka |
| 18:33 Česká Kamenice, Pražská → Česká Lípa, autobusové nádraží 19:30 (32) | 462 Prysk, +0 |
| 19:35 Česká Lípa, autobusové nádraží → Česká Kamenice, Pražská 20:32 (31) | 462 Prysk, +0 |
| 19:42 Kamenický Šenov, sídliště → Česká Lípa, autobusové nádraží 20:30 (34) | 462, +3 |

### 460

2 each way, exact. 14:15 and 16:15 out, 14:45 and 15:45 back cannot be run by one bus.

**460** every 480, 2 buses: Nový Bor, autobusové nádraží 14:15 16:15 → Děčín, autobusové nádraží (55 min); Děčín, autobusové nádraží 14:45 15:45 → Nový Bor, autobusové nádraží (54 min).  

Real trips: 2 with an odd number, 2 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 14:15 Nový Bor, autobusové nádraží → Děčín, autobusové nádraží 15:10 (11) | 460, +0 |
| 14:45 Děčín, autobusové nádraží → Nový Bor, autobusové nádraží 15:39 (10) | 460, +0 |
| 15:45 Děčín, autobusové nádraží → Nový Bor, náměstí Míru 16:40 (12) | 460, +0, as far as Nový Bor, autobusové nádraží |
| 16:15 Nový Bor, autobusové nádraží → Česká Kamenice, železniční stanice 16:42 (13) | 460, +0, as far as Česká Kamenice, Pražská |

### 482

6 out, 7 back with one real bus. Changed after the review: every 60 to Kytlice sent all buses out by Lipová and back by za Větrem; really the two roads change every hour, Lipová has five buses back and za Větrem two out. Four rows every 120 (trips 15, 16, 17, 18): 1 bus, turns of 2 minutes at Polevsko and Kytlice, both stops both ways, Kytlice 4 for 3. Farthest: 12:10 from Polevsko 15 minutes, 16:06 and 18:34 from Kytlice 14, 18:15 from the bus station 13.

**482** every 120, 1 bus: Nový Bor, kpt. Jaroše 12:50 14:50 16:50 18:50 → Polevsko, otočka (20 min); Polevsko, otočka 13:12 15:12 17:12 19:12 → Nový Bor, kpt. Jaroše (20 min); Nový Bor, kpt. Jaroše 13:50 15:50 17:50 19:50 → Kytlice, železniční stanice (28 min); Kytlice, železniční stanice 12:20 14:20 16:20 18:20 → Nový Bor, kpt. Jaroše (25 min).  

Real trips: 6 with an odd number, 7 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:10 Polevsko, otočka → Nový Bor, kpt. Jaroše 12:30 (14) | 482, +17 |
| 12:50 Nový Bor, kpt. Jaroše → Polevsko, otočka 13:10 (15) | 482, +0 |
| 13:10 Polevsko, otočka → Nový Bor, kpt. Jaroše 13:30 (16) | 482, +2 |
| 13:50 Nový Bor, kpt. Jaroše → Kytlice, železniční stanice 14:18 (17) | 482, +0 |
| 14:20 Kytlice, železniční stanice → Nový Bor, kpt. Jaroše 14:45 (18) | 482, +0 |
| 14:50 Nový Bor, kpt. Jaroše → Polevsko, otočka 15:10 (19) | 482, +0 |
| 15:10 Polevsko, otočka → Nový Bor, kpt. Jaroše 15:28 (20) | 482, +2 |
| 15:40 Nový Bor, kpt. Jaroše → Kytlice, železniční stanice 16:05 (21) | 482, +10 |
| 16:06 Kytlice, železniční stanice → Nový Bor, kpt. Jaroše 16:31 (22) | 482, +14 |
| 16:40 Nový Bor, kpt. Jaroše → Polevsko, otočka 17:00 (23) | 482, +10 |
| 17:10 Polevsko, otočka → Nový Bor, autobusové nádraží 17:19 (24) | 482, +2 |
| 18:15 Nový Bor, autobusové nádraží → Kytlice, železniční stanice 18:33 (25) | 482, -15 |
| 18:34 Kytlice, železniční stanice → Nový Bor, autobusové nádraží 18:49 (26) | 482, -14 |

### 481

Rounds 14:20, 15:20, 16:20 and 13:27 from Nový Bor: every 60, 1 bus as really.

**481** every 60, 1 bus: Okrouhlá, otočka 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20 → Okrouhlá, otočka (48 min).  

Real trips: 1 with an odd number, 6 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:25 Nový Bor, poliklinika → Okrouhlá, otočka 12:34 (13) | 481, +6 |
| 12:35 Okrouhlá, otočka → Nový Bor, autobusové nádraží 12:42 (10) | 481, -15 |
| 13:27 Nový Bor, autobusové nádraží → Okrouhlá, otočka 14:18 (12) | 481, +0 |
| 14:20 Okrouhlá, otočka → Okrouhlá, otočka 15:08 (14) | 481, +0 |
| 15:20 Okrouhlá, otočka → Okrouhlá, otočka 16:08 (16) | 481, +0 |
| 16:20 Okrouhlá, otočka → Okrouhlá, otočka 17:08 (18) | 481, +0 |
| 17:10 Okrouhlá, otočka → Nový Bor, autobusové nádraží 17:17 (20) | 456 Okrouhlá, +6 |

### 474

2 out to Zákupy, 1 to Mimoň; 2 back from Zákupy. Every 120 (ruling 8), 1 bus, no real trip more than 10 minutes away. To Mimoň always: the real 18:15 goes there and no bus is added. Way back: road of the 5:00 from Mimoň (trip 2).

**474** every 120, 1 bus: Nový Bor, autobusové nádraží 12:25 14:25 16:25 18:25 → Mimoň, autobusové stanoviště (35 min); Mimoň, autobusové stanoviště 13:02 15:02 17:02 19:02 → Nový Bor, autobusové nádraží (40 min).  

Real trips: 3 with an odd number, 2 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 14:25 Nový Bor, autobusové nádraží → Zákupy, náměstí 14:53 (11) | 474, +0 |
| 15:05 Zákupy, náměstí → Nový Bor, autobusové nádraží 15:33 (12) | 474, +8 |
| 16:25 Nový Bor, autobusové nádraží → Zákupy, náměstí 16:53 (13) | 474, +0 |
| 17:05 Zákupy, náměstí → Nový Bor, Crystalex 17:35 (14) | 474, +8, as far as Nový Bor, autobusové nádraží |
| 18:13 Nový Bor, Crystalex → Mimoň, autobusové stanoviště 18:50 (15) | 474, +10 |

### 260

15 out of Česká Lípa for Mimoň, 12 for Stráž; 11 back. The real clock is :05 / :35 at Stráž (11 of 11) and :05 - :10 / :30 - :40 at Česká Lípa: a bus every 30 minutes, 4 buses as really at 15:20. Typed as two hourly lines so that Adient (shift trips 12:35, 13:30 out, 13:30, 14:30 back) and Dobranov (12:35, 13:30 back, 13:10, 16:05, 18:40 out) keep theirs. :30 at Česká Lípa: the 13:30 takes 58 minutes. Hamr 16:05: 270 from Stráž.

**260** every 60, 2 buses: Česká Lípa, autobusové nádraží 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30 → Stráž pod Ralskem, Adient (53 min); Stráž pod Ralskem, Adient 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30 → Česká Lípa, autobusové nádraží (53 min).  
**260 Stráž** every 60, 2 buses: Česká Lípa, autobusové nádraží 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Stráž pod Ralskem, autobusová stanice (46 min); Stráž pod Ralskem, autobusová stanice 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Česká Lípa, autobusové nádraží (45 min).  

Real trips: 15 with an odd number, 11 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:10 Česká Lípa, autobusové nádraží → Mimoň, autobusové stanoviště 12:38 (25) | 260 Stráž, -5 |
| 12:35 Česká Lípa, autobusové nádraží → Stráž pod Ralskem, Adient 13:28 (27) | 260, -5 |
| 12:35 Stráž pod Ralskem, autobusová stanice → Česká Lípa, Litoměřická 13:30 (32) | 260, +1, as far as Česká Lípa, autobusové nádraží |
| 13:10 Česká Lípa, autobusové nádraží → Stráž pod Ralskem, autobusová stanice 13:56 (29) | 260 Stráž, -5 |
| 13:30 Česká Lípa, autobusové nádraží → Stráž pod Ralskem, Adient 14:28 (31) | 260, +0 |
| 13:30 Stráž pod Ralskem, Adient → Česká Lípa, autobusové nádraží 14:23 (34) | 260, +0 |
| 14:00 Česká Lípa, autobusové nádraží → Mimoň, autobusové stanoviště 14:29 (33) | 260 Stráž, +5 |
| 14:05 Česká Lípa, Litoměřická → Stráž pod Ralskem, autobusová stanice 14:57 (35) | 260 Stráž, -10 |
| 14:05 Stráž pod Ralskem, autobusová stanice → Česká Lípa, autobusové nádraží 14:45 (36) | 260 Stráž, +0 |
| 14:30 Česká Lípa, autobusové nádraží → Stráž pod Ralskem, autobusová stanice 15:23 (37) | 260, +0 |
| 14:30 Stráž pod Ralskem, Adient → Česká Lípa, autobusové nádraží 15:22 (38) | 260, +0 |
| 15:05 Česká Lípa, autobusové nádraží → Stráž pod Ralskem, autobusová stanice 15:53 (39) | 260 Stráž, +0 |
| 15:05 Stráž pod Ralskem, autobusová stanice → Česká Lípa, autobusové nádraží 15:50 (40) | 260 Stráž, +0 |
| 15:35 Česká Lípa, autobusové nádraží → Stráž pod Ralskem, autobusová stanice 16:23 (41) | 260, -5 |
| 15:35 Stráž pod Ralskem, autobusová stanice → Česká Lípa, autobusové nádraží 16:20 (42) | 260, +1 |
| 16:05 Česká Lípa, autobusové nádraží → Hamr na Jezeře, náměstí 17:04 (43) | 260 Stráž, +0, as far as Stráž pod Ralskem, autobusová stanice |
| 16:05 Stráž pod Ralskem, autobusová stanice → Česká Lípa, autobusové nádraží 16:45 (44) | 260 Stráž, +0 |
| 16:35 Stráž pod Ralskem, autobusová stanice → Česká Lípa, autobusové nádraží 17:15 (46) | 260, +1 |
| 16:40 Česká Lípa, autobusové nádraží → Stráž pod Ralskem, autobusová stanice 17:23 (45) | 260, -10 |
| 17:10 Česká Lípa, autobusové nádraží → Mimoň, autobusové stanoviště 17:38 (47) | 260 Stráž, -5 |
| 17:35 Stráž pod Ralskem, autobusová stanice → Česká Lípa, autobusové nádraží 18:20 (48) | 260, +1 |
| 17:35 Česká Lípa, autobusové nádraží → Stráž pod Ralskem, autobusová stanice 18:23 (49) | 260, -5 |
| 18:35 Stráž pod Ralskem, autobusová stanice → Česká Lípa, autobusové nádraží 19:20 (50) | 260, +1 |
| 18:40 Česká Lípa, autobusové nádraží → Stráž pod Ralskem, autobusová stanice 19:24 (51) | 260, -10 |
| 19:35 Stráž pod Ralskem, autobusová stanice → Česká Lípa, autobusové nádraží 20:23 (52) | 260, +1 |
| 19:35 Česká Lípa, autobusové nádraží → Stráž pod Ralskem, autobusová stanice 20:27 (53) | 260, -5 |

### 262

5 out, 4 back. With 459 (13:10 and 17:10 from U Jezu) the real buses are hourly: every 120 for 12:15, 14:10, 16:10, 18:10 and the 15:10 round as a real peak bus, 2 buses as really. Out on the road of trip 11 by the school in Zákupy (review): 38 minutes, 2 at Brniště as the real bus. 262 every 60 rides together with 459 twice.

**262** every 120, 1 bus: Česká Lípa, autobusové nádraží 12:10 14:10 16:10 18:10 → Brniště, náves (38 min); Brniště, náves 12:50 14:50 16:50 18:50 → Česká Lípa, autobusové nádraží (35 min).  
**262 15:10** every 480, 1 bus: Česká Lípa, autobusové nádraží 15:10 → Brniště, náves (34 min); Brniště, náves 15:50 → Česká Lípa, autobusové nádraží (35 min).  

Real trips: 5 with an odd number, 4 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:15 Česká Lípa, autobusové nádraží → Brniště, náves 12:53 (9) | 262, -5 |
| 12:55 Brniště, náves → Česká Lípa, autobusové nádraží 13:30 (10) | 262, -5 |
| 14:10 Česká Lípa, autobusové nádraží → Brniště, náves 14:48 (11) | 262, +0 |
| 14:50 Brniště, náves → Česká Lípa, autobusové nádraží 15:25 (14) | 262, +0 |
| 15:10 Česká Lípa, autobusové nádraží → Brniště, náves 15:44 (13) | 262 15:10, +0 |
| 15:50 Brniště, náves → Česká Lípa, autobusové nádraží 16:25 (16) | 262 15:10, +0 |
| 16:10 Česká Lípa, autobusové nádraží → Brniště, náves 16:44 (15) | 262, +0 |
| 16:50 Brniště, náves → Česká Lípa, autobusové nádraží 17:25 (18) | 262, +0 |
| 18:10 Česká Lípa, autobusové nádraží → Brniště, náves 18:44 (17) | 262, +0 |

### 439

All seven trips of 12:00-20:00, one real bus (review; every 240 had left out the school run): 13:00 - 13:28 - 13:35, 13:50 - 14:08 - 14:20, 14:25 - 14:50, 17:00 - 17:35, 18:15 - 18:50. Four rows; the school run 5 minutes later (13:55), so that the bus leaves Nové Zákupy at the real 14:25 without a timing point (confirm round). 269 13:35 leaves the school when 439 comes in, so with 439 exact it cannot be the same bus without 0 minutes: apart.

**439** every 480, 1 bus: Mimoň, autobusové stanoviště 13:00 → Zákupy, škola (35 min); Zákupy, škola 13:55 → Mimoň, autobusové stanoviště (55 min); Mimoň, autobusové stanoviště 17:00 → Zákupy, náměstí (35 min); Zákupy, náměstí 18:15 → Mimoň, autobusové stanoviště (35 min).  

Real trips: 4 with an odd number, 3 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:00 Mimoň, autobusové stanoviště → Zákupy, Nové Zákupy sídliště 13:28 (3) | 439, +0 |
| 13:28 Zákupy, Nové Zákupy sídliště → Zákupy, škola 13:35 (31) | 439, +0 |
| 13:50 Zákupy, škola → Brniště, náves 14:08 (14) | 439, +5 |
| 14:08 Brniště, náves → Zákupy, Nové Zákupy sídliště 14:20 (13) | 459, +2 |
| 14:25 Zákupy, Nové Zákupy sídliště → Mimoň, autobusové stanoviště 14:50 (4) | 439, -2 |
| 17:00 Mimoň, autobusové stanoviště → Zákupy, náměstí 17:35 (5) | 439, +0 |
| 18:15 Zákupy, náměstí → Mimoň, autobusové stanoviště 18:50 (6) | 439, +0 |

### 269

The only trip of the afternoon, the only bus of Božíkov, prodejna and Brenná: exact.

**269** every 480, 1 bus: Zákupy, škola 13:35 → Zákupy, škola (13 min).  

Real trips: 0 with an odd number, 1 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:35 Zákupy, škola → Zákupy, škola 13:48 (4) | 269, +0 |

### 261

To Jablonné 14:05, 14:45, 15:45 (and 11:15), back 12:45, 14:45, 15:45, 16:50: exact, 2 real buses. Every 120 (1 bus) is 40 to 60 minutes off for the 14:45 and the 15:45 back. Shuttle Brniště - Stráž 3 each way exact.

**261** every 480, 2 buses: Mimoň, autobusové stanoviště 14:05 14:45 15:45 19:15 → Jablonné v Podještědí, škola (40 min); Jablonné v Podještědí, škola 12:45 14:47 15:45 16:45 → Mimoň, autobusové stanoviště (39 min).  
**261 Stráž** every 480, 1 bus: Brniště, náves 13:05 14:05 15:50 → Stráž pod Ralskem, autobusová stanice (15 min); Stráž pod Ralskem, autobusová stanice 12:50 13:50 15:35 → Brniště, náves (10 min).  

Real trips: 7 with an odd number, 7 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:45 Jablonné v Podještědí, škola → Mimoň, autobusové stanoviště 13:24 (12) | 261, +0 |
| 12:50 Stráž pod Ralskem, autobusová stanice → Brniště, náves 13:00 (46) | 261 Stráž, +0 |
| 13:05 Brniště, náves → Stráž pod Ralskem, autobusová stanice 13:18 (47) | 261 Stráž, +0 |
| 13:50 Stráž pod Ralskem, autobusová stanice → Brniště, náves 14:00 (42) | 261 Stráž, +0 |
| 14:05 Brniště, náves → Stráž pod Ralskem, autobusová stanice 14:20 (15) | 261 Stráž, +0 |
| 14:05 Mimoň, autobusové stanoviště → Jablonné v Podještědí, škola 14:45 (13) | 261, +0 |
| 14:45 Mimoň, autobusové stanoviště → Jablonné v Podještědí, škola 15:25 (17) | 261, +0 |
| 14:45 Jablonné v Podještědí, škola → Mimoň, autobusové stanoviště 15:24 (24) | 261, +2 |
| 15:35 Stráž pod Ralskem, autobusová stanice → Brniště, náves 15:45 (44) | 261 Stráž, +0 |
| 15:45 Jablonné v Podještědí, škola → Mimoň, autobusové stanoviště 16:24 (16) | 261, +0 |
| 15:45 Mimoň, autobusové stanoviště → Jablonné v Podještědí, železniční stanice 16:20 (19) | 261, +0 |
| 15:50 Brniště, náves → Stráž pod Ralskem, autobusová stanice 16:03 (21) | 261 Stráž, +0 |
| 16:50 Jablonné v Podještědí, železniční stanice → Mimoň, autobusové stanoviště 17:24 (18) | 261, +0 |
| 19:25 Mimoň, autobusové stanoviště → Stráž pod Ralskem, autobusová stanice 19:37 (27) | 260 Stráž, +10 |

### 267

Bělá 3 each way (13:23 + 13:55 and 13:40 + 13:57 are one ride in two pieces) and Kuřivody 16:10, 19:10 out, 16:59 back: every 120 on 15:10, 17:15, 19:10 / 16:00, 17:55, 1 bus; exact 2. 427 (Mladoboleslavsko, every 120, 14:35 and 16:35 from Mimoň) in between. The second bus: Vranov (its only line) and the 16:10 / 16:59 on four rows. Mimoň - Kuřivody 5 real, 5 typed; back 4 and 5. Versions: 1942.zip and 5642.zip (closure, to 30 April 2027); regular 3550.zip and 2739.zip.

**267** every 120, 1 bus: Mimoň, autobusové stanoviště 13:10 15:10 17:10 19:10 → Bělá pod Bezdězem, Náměstí (47 min); Bělá pod Bezdězem, Náměstí 12:00 14:00 16:00 18:00 → Mimoň, autobusové stanoviště (34 min).  
**267 Vranov** every 480, 1 bus: Mimoň, autobusové stanoviště 14:52 → Mimoň, Vranov (9 min); Mimoň, Vranov 15:02 → Mimoň, autobusové stanoviště (7 min); Mimoň, autobusové stanoviště 16:10 → Ralsko, Kuřivody (31 min); Ralsko, Kuřivody 16:59 → Mimoň, autobusové stanoviště (15 min).  

Real trips: 8 with an odd number, 8 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:40 Ralsko, Ploužnice → Mimoň, autobusové stanoviště 12:48 (1022) | 267, -18 |
| 13:23 Mimoň, Žitavská → Ralsko, Kuřivody 13:52 (1023) | 267, -15 |
| 13:40 Bělá pod Bezdězem, Náměstí → Ralsko, Kuřivody 13:54 (1024) | 267, +20 |
| 13:42 Mimoň, autobusové stanoviště → Mimoň, Luční-škola 13:50 (1025) | 267, -32 |
| 13:50 Mimoň, Luční-škola → Mimoň, autobusové stanoviště 13:59 (1026) | 282, -22 |
| 13:55 Ralsko, Kuřivody → Bělá pod Bezdězem, Náměstí 14:10 (1027) | 267, -25 |
| 13:57 Ralsko, Kuřivody → Mimoň, Žitavská 14:22 (1028) | 267, +18, as far as Mimoň, autobusové stanoviště |
| 14:52 Mimoň, autobusové stanoviště → Mimoň, Vranov 15:01 (1029) | 267 Vranov, +0 |
| 15:01 Mimoň, Vranov → Mimoň, autobusové stanoviště 15:08 (1030) | 267 Vranov, +1 |
| 15:10 Mimoň, autobusové stanoviště → Bělá pod Bezdězem, Náměstí 15:57 (1031) | 267, +0 |
| 16:00 Bělá pod Bezdězem, Náměstí → Mimoň, autobusové stanoviště 16:34 (1034) | 267, +0 |
| 16:10 Mimoň, autobusové stanoviště → Ralsko, Kuřivody 16:41 (1033) | 267 Vranov, +0 |
| 16:59 Ralsko, Kuřivody → Mimoň, autobusové stanoviště 17:14 (1036) | 267 Vranov, +0 |
| 17:15 Mimoň, autobusové stanoviště → Bělá pod Bezdězem, Náměstí 17:53 (1035) | 267, -5 |
| 17:55 Bělá pod Bezdězem, Náměstí → Mimoň, autobusové stanoviště 18:31 (1038) | 267, +5 |
| 19:10 Mimoň, autobusové stanoviště → Ralsko, Kuřivody 19:26 (1037) | 267, +0 |

### 250

Česká Lípa 12:05, 14:05, 16:05, 18:05 exact; Bělá 12:35, 14:20, 16:48, 18:55. Every 120, 2 buses; the real minutes from Bělá need 3. To papírny always: 13 minutes more each way, no bus. The second bus: Doksy 14:05 (review, no bus more) - 14:29, 15:15 - 15:50, 15:52 - 16:29, empty to Doksy. Doksy - Česká Lípa 8 of 8 with 450.

**250** every 120, 2 buses: Česká Lípa, Purkyňova - nemocnice 12:05 14:05 16:05 18:05 → Bělá pod Bezdězem, papírny (85 min); Bělá pod Bezdězem, papírny 12:20 14:20 16:20 18:20 → Česká Lípa, Purkyňova - nemocnice (86 min).  
**250 Bezděz** every 480, 1 bus: Doksy [CL], autobusové stanoviště 14:05 → Česká Lípa, autobusové nádraží (24 min); Česká Lípa, autobusové nádraží 15:15 → Bezděz, obec (35 min); Bezděz, obec 15:52 → Česká Lípa, autobusové nádraží (37 min); Česká Lípa, autobusové nádraží empty to Doksy [CL], autobusové stanoviště, 25 min.  

Real trips: 6 with an odd number, 7 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:05 Česká Lípa, Purkyňova - nemocnice → Bělá pod Bezdězem, papírny 13:30 (1013) | 250, +0 |
| 12:35 Bělá pod Bezdězem, Náměstí → Česká Lípa, Sluneční 13:51 (1016) | 250, -2, as far as Česká Lípa, Purkyňova - nemocnice |
| 13:30 Bělá pod Bezdězem, papírny → Bělá pod Bezdězem, Náměstí 13:39 (1042) | 250, +50 |
| 14:05 Česká Lípa, Sluneční → Bělá pod Bezdězem, Náměstí 15:22 (1015) | 250, -3 |
| 14:05 Doksy [CL], autobusové stanoviště → Česká Lípa, autobusové nádraží 14:29 (1018) | 250 Bezděz, +0 |
| 14:10 Bělá pod Bezdězem, Náměstí → Bělá pod Bezdězem, papírny 14:19 (1041) | 250, -57 |
| 14:20 Bělá pod Bezdězem, papírny → Česká Lípa, Purkyňova - nemocnice 15:46 (1020) | 250, +0 |
| 15:05 Česká Lípa, Purkyňova - nemocnice → Bezděz, obec 15:50 (1017) | 250 Bezděz, +0 |
| 15:52 Bezděz, obec → Česká Lípa, autobusové nádraží 16:29 (1022) | 250 Bezděz, +0 |
| 16:05 Česká Lípa, Purkyňova - nemocnice → Bělá pod Bezdězem, Náměstí 17:12 (1019) | 250, +0 |
| 16:48 Bělá pod Bezdězem, Náměstí → Česká Lípa, Purkyňova - nemocnice 17:48 (1024) | 250, -15 |
| 18:05 Česká Lípa, Purkyňova - nemocnice → Bělá pod Bezdězem, Náměstí 19:12 (1021) | 250, +0 |
| 18:55 Bělá pod Bezdězem, Náměstí → Česká Lípa, autobusové nádraží 19:42 (1026) | 250, -22 |

### 251

Every two hours at the real 13:15, 17:15, 19:15 / 14:00; 3 out of Dubá, 4 back. Two roads out of Dubá (Provodín 12, Zahrádky 10 and 14): four rows every 240, 1 bus; with one road for all either Provodín lost its bus from Dubá or Zahrádky, Borek four of five to Česká Lípa. Exact 2 buses.

**251** every 240, 1 bus: Česká Lípa, autobusové nádraží 13:15 17:15 → Dubá, autobusové nádraží (43 min); Dubá, autobusové nádraží 14:00 18:00 → Česká Lípa, autobusové nádraží (38 min); Česká Lípa, autobusové nádraží 15:15 19:15 → Dubá, autobusové nádraží (43 min); Dubá, autobusové nádraží 12:00 16:00 → Česká Lípa, autobusové nádraží (30 min).  

Real trips: 4 with an odd number, 3 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:55 Dubá, autobusové nádraží → Česká Lípa, autobusové nádraží 13:25 (10) | 281 Obecní les, +10 |
| 13:07 Česká Lípa, Stadion → Dubá, autobusové nádraží 13:58 (15) | 251, +0 |
| 14:00 Dubá, autobusové nádraží → Česká Lípa, autobusové nádraží 14:38 (12) | 251, +0 |
| 14:50 Česká Lípa, autobusové nádraží → Dubá, autobusové nádraží 15:33 (17) | 251, +25 |
| 15:40 Dubá, autobusové nádraží → Česká Lípa, Stadion 16:15 (14) | 251, +20, as far as Česká Lípa, autobusové nádraží |
| 17:07 Česká Lípa, Stadion → Dubá, autobusové nádraží 17:58 (19) | 251, +0 |
| 19:15 Česká Lípa, autobusové nádraží → Dubá, autobusové nádraží 19:58 (21) | 251, +0 |

### 253

3 out, 2 back exact; the third way back for the bus that really goes on as 283.

**253** every 480, 1 bus: Doksy [CL], železniční stanice 13:57 15:57 17:20 → Ždírec [CL], náves (29 min); Ždírec [CL], náves 14:33 16:33 17:52 → Doksy [CL], železniční stanice (35 min).  

Real trips: 3 with an odd number, 2 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:57 Doksy [CL], železniční stanice → Ždírec [CL], náves 14:26 (13) | 253, +0 |
| 14:33 Ždírec [CL], náves → Doksy [CL], železniční stanice 15:08 (12) | 253, +0 |
| 15:57 Doksy [CL], železniční stanice → Ždírec [CL], náves 16:26 (15) | 253, +0 |
| 16:33 Ždírec [CL], náves → Doksy [CL], železniční stanice 17:08 (14) | 253, +0 |
| 17:20 Doksy [CL], železniční stanice → Ždírec [CL], náves 17:46 (19) | 253, +0 |

### 281

5 out, 6 back, 2 real buses. Changed after the review: at :15 the first line left Česká Lípa together with 251 every two hours (Ramš - Dubá: wait 55 minutes for 30), and the way from Dubá by Drchlava and Obecní les was no real road. Now 13:35 exact, 15:15 typed at 15:35, Dubá :20 by Drchlava and Ramš (trip 17, real 14:15), and the second line by Obecní les both ways (trips 14 and 15), towards Dubá also by Drchlava. Lhota and Zátyní have only trip 16.

**281** every 120, 1 bus: Česká Lípa, autobusové nádraží 13:35 15:35 17:35 19:35 → Dubá, autobusové nádraží (40 min); Dubá, autobusové nádraží 12:20 14:20 16:20 18:20 → Česká Lípa, autobusové nádraží (43 min).  
**281 Obecní les** every 120, 1 bus: Česká Lípa, autobusové nádraží 12:15 14:15 16:15 18:15 → Dubá, autobusové nádraží (47 min); Dubá, autobusové nádraží 13:05 15:05 17:05 19:05 → Česká Lípa, autobusové nádraží (43 min).  

Real trips: 5 with an odd number, 6 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:10 Česká Lípa, autobusové nádraží → Dubá, autobusové nádraží 12:53 (12) | 281 Obecní les, +5 |
| 12:55 Dubá, autobusové nádraží → Česká Lípa, autobusové nádraží 13:38 (15) | 281 Obecní les, +10 |
| 13:25 Česká Lípa, Bardějovská → Dubá, autobusové nádraží 14:12 (32) | 281, +0 |
| 14:15 Česká Lípa, autobusové nádraží → Dubá, autobusové nádraží 15:02 (14) | 281 Obecní les, +0 |
| 14:15 Dubá, autobusové nádraží → Česká Lípa, autobusové nádraží 14:58 (17) | 281, +5 |
| 15:15 Česká Lípa, autobusové nádraží → Dubá, autobusové nádraží 15:55 (16) | 251, +0 |
| 15:15 Dubá, autobusové nádraží → Česká Lípa, autobusové nádraží 15:53 (19) | 281 Obecní les, -10 |
| 16:15 Česká Lípa, autobusové nádraží → Dubá, autobusové nádraží 16:53 (18) | 281 Obecní les, +0 |
| 17:00 Dubá, autobusové nádraží → Česká Lípa, autobusové nádraží 17:38 (21) | 281 Obecní les, +5 |
| 18:15 Česká Lípa, autobusové nádraží → Dubá, autobusové nádraží 18:53 (24) | 281 Obecní les, +0 |
| 19:00 Dubá, autobusové nádraží → Česká Lípa, autobusové nádraží 19:38 (23) | 281 Obecní les, +5 |

### 282

Dubá - Doksy - Mimoň: 12:45 / 13:35 are two halves in reality; one round for each, 1 bus. Timing point at Doksy towards Dubá (review): the 16:12 waits there for 250 (16:50) and leaves at 16:55; the first at 14:10 (in at 14:09) for the real 13:50. 285 passes Doksy for Dubá at 14:10 too, by another road. 13:05 and 15:40 round Skalka and Zbyny call there only on order: no line (ruling of 28 Dec). 18:00: 410 (typed 17:21 from Mimoň) passes Zbyny just before 18:00.

**282** every 480, 1 bus: Dubá, autobusové nádraží 12:45 15:20 → Mimoň, Žitavská (49 min); Mimoň, Žitavská 13:36 16:12 → Doksy [CL], autobusové stanoviště (33 min); Doksy [CL], autobusové stanoviště 14:10 16:55 → Dubá, autobusové nádraží (19 min).  

Real trips: 3 with an odd number, 6 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:45 Dubá, autobusové nádraží → Doksy [CL], autobusové stanoviště 13:03 (11) | 282, +0 |
| 13:05 Doksy [CL], autobusové stanoviště → Doksy [CL], autobusové stanoviště 13:18 (10) | 282, +65, as far as Doksy [CL], Zbyny, náves |
| 13:35 Mimoň, autobusové stanoviště → Doksy [CL], autobusové stanoviště 13:59 (22) | 282, +4 |
| 13:50 Doksy [CL], autobusové stanoviště → Dubá, autobusové nádraží 14:09 (12) | 282, +20 |
| 15:20 Dubá, autobusové nádraží → Mimoň, Žitavská 16:09 (15) | 282, +0 |
| 15:40 Doksy [CL], autobusové stanoviště → Doksy [CL], autobusové stanoviště 15:53 (14) | 282, +75, as far as Doksy [CL], Zbyny, náves |
| 15:54 Doksy [CL], autobusové stanoviště → Doksy [CL], železniční stanice 15:57 (17) | 285, -9 |
| 16:12 Mimoň, Žitavská → Dubá, autobusové nádraží 17:14 (16) | 282, +0, as far as Doksy [CL], autobusové stanoviště |
| 18:00 Doksy [CL], železniční stanice → Dubá, autobusové nádraží 18:24 (18) | 285, +5 |

### 283

One real trip each way in the day (7:42, 17:48): exact, only the 17:48 at 17:51, so that the bus of 253 (typed road 29 minutes, in at 17:49) is met. Not joined with 253: the way back would be empty and 253 would lose its third departure.

**283** every 480, 1 bus: Dubá, autobusové nádraží 15:42 → Ždírec [CL], náves (12 min); Ždírec [CL], náves 17:51 → Dubá, autobusové nádraží (12 min).  

Real trips: 1 with an odd number, 0 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 17:48 Ždírec [CL], náves → Dubá, autobusové nádraží 18:00 (1) | 283, +3 |

### 284

5 out, 5 back with the trip from Sukorady: hourly from 14:15 on, one real bus. Domašice :32 for a turn of 2 minutes. Tuhaň - Sukorady 14:37 and 14:55: 682 Dubá (Litoměřicko, every 120).

**284** every 60, 1 bus: Dubá, autobusové nádraží 12:15 13:15 14:15 15:15 16:15 17:15 18:15 19:15 → Tuhaň, Domašice (15 min); Tuhaň, Domašice 12:32 13:32 14:32 15:32 16:32 17:32 18:32 19:32 → Dubá, autobusové nádraží (15 min).  

Real trips: 6 with an odd number, 6 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:50 Dubá, autobusové nádraží → Tuhaň, Domašice 13:05 (7) | 284, +25 |
| 13:05 Tuhaň, Domašice → Dubá, autobusové nádraží 13:22 (8) | 284, +27 |
| 14:15 Dubá, autobusové nádraží → Tuhaň, Domašice 14:30 (9) | 284, +0 |
| 14:30 Tuhaň, Domašice → Tuhaň [CL] 14:37 (10) | 284, +2 |
| 14:37 Tuhaň [CL] → Snědovice, Sukorady 14:42 (11) | no typed bus on this road |
| 14:55 Snědovice, Sukorady → Dubá, autobusové nádraží 15:10 (12) | no typed bus on this road |
| 15:15 Dubá, autobusové nádraží → Tuhaň, Domašice 15:30 (13) | 284, +0 |
| 15:30 Tuhaň, Domašice → Dubá, autobusové nádraží 15:45 (14) | 284, +2 |
| 16:15 Dubá, autobusové nádraží → Tuhaň [CL] 16:24 (15) | 284, +0 |
| 16:32 Tuhaň [CL] → Dubá, autobusové nádraží 16:42 (16) | 284, +7 |
| 17:15 Dubá, autobusové nádraží → Tuhaň, Domašice 17:28 (17) | 284, +0 |
| 17:30 Tuhaň, Domašice → Dubá, autobusové nádraží 17:43 (18) | 284, +2 |

### 285

2 each way and a round Doksy - Tachov - Doksy 15:10 / 15:40, the 15:40 (on order) typed as the third pair of the full road; 1 bus. The 15:10 has a line of its own (review, ruling 2): 55 minutes to the next bus. Every 120 (1 bus) moves the 16:55 by 30 minutes.

**285** every 480, 1 bus: Dubá, autobusové nádraží 13:25 15:25 16:55 → Doksy [CL], železniční stanice (24 min); Doksy [CL], železniční stanice 14:05 16:05 18:05 → Dubá, autobusové nádraží (25 min).  
**285 Tachov** every 480, 1 bus: Doksy [CL], železniční stanice 15:10 → Tachov [CL] (10 min); Tachov [CL] empty to Doksy [CL], železniční stanice, 9 min.  

Real trips: 3 with an odd number, 3 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:25 Dubá, autobusové nádraží → Doksy [CL], železniční stanice 13:49 (5) | 285, +0 |
| 14:05 Doksy [CL], železniční stanice → Dubá, autobusové nádraží 14:30 (6) | 282, +0 |
| 15:10 Doksy [CL], železniční stanice → Tachov [CL] 15:20 (8) | 285 Tachov, +0 |
| 15:40 Tachov [CL] → Doksy [CL], železniční stanice 15:49 (7) | 285, +0 |
| 16:05 Doksy [CL], železniční stanice → Dubá, autobusové nádraží 16:30 (10) | 285, +0 |
| 16:55 Dubá, autobusové nádraží → Doksy [CL], železniční stanice 17:18 (9) | 285, +0 |

### 290

8 each way at Žandov, 5 and 4 at Kravaře. Every 60, 2 buses. Alternating Žandov and Kravaře also needs 2 and gives Kravaře one bus fewer than really. Road out trip 21 (59 minutes, slowest), 1 minute at Kravaře as the real one (16:04 / 16:05).

**290** every 60, 2 buses: Česká Lípa, autobusové nádraží 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Kravaře (59 min); Kravaře 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Česká Lípa, autobusové nádraží (52 min).  

Real trips: 10 with an odd number, 10 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:05 Česká Lípa, autobusové nádraží → Žandov, náměstí 12:29 (13) | 290, +0 |
| 12:10 Kravaře → Žandov, náměstí 12:30 (48) | 290, -5 |
| 12:30 Žandov, náměstí → Česká Lípa, autobusové nádraží 12:55 (16) | 290, +3 |
| 12:30 Žandov, náměstí → Kravaře 12:54 (49) | 290, +0 |
| 12:57 Kravaře → Kravaře, Janovice 13:00 (58) | 290, +8 |
| 13:05 Česká Lípa, autobusové nádraží → Kravaře 13:54 (15) | 290, +0 |
| 13:30 Žandov, náměstí → Česká Lípa, autobusové nádraží 13:55 (18) | 290, +3 |
| 14:03 Česká Lípa, autobusové nádraží → Kravaře 15:01 (17) | 290, +2 |
| 14:05 Kravaře → Česká Lípa, autobusové nádraží 14:55 (20) | 290, +0 |
| 14:32 Česká Lípa, autobusové nádraží → Žandov, náměstí 14:59 (19) | 290, -27 |
| 15:00 Žandov, náměstí → Česká Lípa, autobusové nádraží 15:25 (22) | 290, -27 |
| 15:02 Kravaře → Česká Lípa, autobusové nádraží 15:55 (24) | 290, +3 |
| 15:05 Česká Lípa, autobusové nádraží → Kravaře 16:04 (21) | 290, +0 |
| 16:05 Česká Lípa, autobusové nádraží → Žandov, náměstí 16:35 (23) | 290, +0 |
| 16:05 Kravaře → Česká Lípa, autobusové nádraží 16:57 (26) | 290, +0 |
| 17:05 Česká Lípa, autobusové nádraží → Žandov, náměstí 17:35 (25) | 290, +0 |
| 17:30 Žandov, náměstí → Kravaře 17:54 (57) | 290, +0 |
| 18:30 Žandov, náměstí → Česká Lípa, autobusové nádraží 18:55 (30) | 290, +3 |
| 19:05 Česká Lípa, autobusové nádraží → Žandov, náměstí 19:29 (29) | 290, +0 |
| 19:40 Žandov, náměstí → Česká Lípa, autobusové nádraží 20:05 (32) | 290, -7 |

### 292

At Kravaře 5 to and 4 from Česká Lípa, 5 and 6 at Skalka, all on the clock :35: every 60, 2 real buses. Slowest way in 58 minutes (trip 22): 2 minutes at Česká Lípa.

**292** every 60, 2 buses: Blíževedly, Skalka 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 → Česká Lípa, autobusové nádraží (58 min); Česká Lípa, autobusové nádraží 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 → Blíževedly, Skalka (50 min).  

Real trips: 8 with an odd number, 7 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:10 Kravaře → Blíževedly, Skalka 12:30 (13) | 292, -6 |
| 12:35 Blíževedly, Skalka → Česká Lípa, Purkyňova - nemocnice 13:33 (16) | 292, +0, as far as Česká Lípa, autobusové nádraží |
| 13:05 Kravaře → Blíževedly, Skalka 13:25 (15) | 292, -1 |
| 13:32 Blíževedly, Skalka → Kravaře 13:52 (18) | 292, +3 |
| 13:35 Česká Lípa, autobusové nádraží → Kravaře 14:04 (17) | 292, +0 |
| 13:55 Kravaře → Česká Lípa, autobusové nádraží 14:23 (20) | 292, +3 |
| 14:05 Kravaře → Blíževedly, Skalka 14:25 (19) | 292, -1 |
| 14:25 Česká Lípa, Purkyňova - nemocnice → Blíževedly, Skalka 15:25 (21) | 292, +5 |
| 14:35 Blíževedly, Skalka → Česká Lípa, autobusové nádraží 15:33 (22) | 292, +0 |
| 15:35 Česká Lípa, autobusové nádraží → Blíževedly, Skalka 16:25 (23) | 292, +0 |
| 15:35 Blíževedly, Skalka → Stvolínky 16:10 (24) | 292, +0 |
| 16:35 Blíževedly, Skalka → Kravaře 17:04 (26) | 292, +0 |
| 17:35 Česká Lípa, autobusové nádraží → Blíževedly, Skalka 18:25 (25) | 292, +0 |
| 17:55 Kravaře → Česká Lípa, autobusové nádraží 18:23 (28) | 292, +3 |
| 19:35 Česká Lípa, autobusové nádraží → Kravaře 20:04 (27) | 292, +0 |

### 450

Shift trips, exact. 12:00 and 12:10 from Nový Bor run together; the 12:10 is typed, the bus station has the 12:20.

**450** every 480, 1 bus: Nový Bor, autobusové nádraží 12:10 → Mladá Boleslav, Bezděčín, CTP (90 min); Mladá Boleslav, Bezděčín, CTP 14:10 → Nový Bor, autobusové nádraží (95 min).  
**450 Česká Lípa** every 480, 1 bus: Česká Lípa, autobusové nádraží 12:20 → Mladá Boleslav, autobusové stanoviště (65 min); Mladá Boleslav, autobusové stanoviště 13:55 → Česká Lípa, autobusové nádraží (55 min).  

Real trips: 3 with an odd number, 2 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:00 Nový Bor, autobusové nádraží → Mladá Boleslav, Bezděčín, CTP 13:40 (1053) | 450, +10 |
| 12:10 Nový Bor, autobusové nádraží → Mladá Boleslav, Bezděčín, CTP 13:40 (1003) | 450, +0 |
| 12:20 Česká Lípa, autobusové nádraží → Mladá Boleslav, autobusové stanoviště 13:25 (1011) | 450 Česká Lípa, +0 |
| 13:55 Mladá Boleslav, autobusové stanoviště → Česká Lípa, autobusové nádraží 14:50 (1012) | 450 Česká Lípa, +0 |
| 14:10 Mladá Boleslav, Bezděčín, CTP → Nový Bor, autobusové nádraží 15:45 (1004) | 450, +0 |

### 259

Shift trips, exact.

**259** every 480, 1 bus: Česká Lípa, K Rozvodně 12:10 → Mladá Boleslav, Zalužany, ŠKODA (70 min); Mladá Boleslav, Zalužany, ŠKODA 14:20 → Česká Lípa, K Rozvodně (66 min).  

Real trips: 1 with an odd number, 1 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:10 Česká Lípa, K Rozvodně → Mladá Boleslav, Zalužany, ŠKODA 13:20 (3) | 259, +0 |
| 14:20 Mladá Boleslav, Zalužany, ŠKODA → Česká Lípa, K Rozvodně 15:26 (4) | 259, +0 |

### MHD Česká Lípa 202

Exact, 3 buses.

**MHD Česká Lípa 202** every 60, 3 buses: Česká Lípa, Sídliště Lada 12:12 12:36 13:12 13:36 14:12 14:36 15:12 15:36 16:12 16:36 17:12 17:36 18:12 18:36 19:12 19:36 → Česká Lípa, Hlavní nádraží (23 min); Česká Lípa, Hlavní nádraží 12:21 12:57 13:21 13:57 14:21 14:57 15:21 15:57 16:21 16:57 17:21 17:57 18:21 18:57 19:21 19:57 → Česká Lípa, Sídliště Lada (23 min).  

Real trips: 16 with an odd number, 16 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:12 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 12:35 (29) | MHD Česká Lípa 202, +0 |
| 12:21 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 12:44 (34) | MHD Česká Lípa 202, +0 |
| 12:36 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 12:59 (31) | MHD Česká Lípa 202, +0 |
| 12:57 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 13:20 (36) | MHD Česká Lípa 202, +0 |
| 13:12 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 13:35 (33) | MHD Česká Lípa 202, +0 |
| 13:21 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 13:44 (38) | MHD Česká Lípa 202, +0 |
| 13:36 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 13:59 (35) | MHD Česká Lípa 202, +0 |
| 13:57 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 14:20 (40) | MHD Česká Lípa 202, +0 |
| 14:12 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 14:35 (37) | MHD Česká Lípa 202, +0 |
| 14:21 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 14:44 (42) | MHD Česká Lípa 202, +0 |
| 14:36 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 14:59 (39) | MHD Česká Lípa 202, +0 |
| 14:57 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 15:20 (44) | MHD Česká Lípa 202, +0 |
| 15:12 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 15:35 (41) | MHD Česká Lípa 202, +0 |
| 15:21 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 15:44 (46) | MHD Česká Lípa 202, +0 |
| 15:36 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 15:59 (43) | MHD Česká Lípa 202, +0 |
| 15:57 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 16:20 (48) | MHD Česká Lípa 202, +0 |
| 16:12 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 16:35 (45) | MHD Česká Lípa 202, +0 |
| 16:21 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 16:44 (50) | MHD Česká Lípa 202, +0 |
| 16:36 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 16:59 (47) | MHD Česká Lípa 202, +0 |
| 16:57 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 17:20 (52) | MHD Česká Lípa 202, +0 |
| 17:12 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 17:35 (49) | MHD Česká Lípa 202, +0 |
| 17:21 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 17:44 (54) | MHD Česká Lípa 202, +0 |
| 17:36 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 17:59 (51) | MHD Česká Lípa 202, +0 |
| 17:57 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 18:20 (56) | MHD Česká Lípa 202, +0 |
| 18:12 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 18:35 (53) | MHD Česká Lípa 202, +0 |
| 18:21 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 18:44 (58) | MHD Česká Lípa 202, +0 |
| 18:36 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 18:59 (55) | MHD Česká Lípa 202, +0 |
| 18:57 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 19:20 (60) | MHD Česká Lípa 202, +0 |
| 19:12 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 19:35 (57) | MHD Česká Lípa 202, +0 |
| 19:21 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 19:44 (62) | MHD Česká Lípa 202, +0 |
| 19:36 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 19:59 (59) | MHD Česká Lípa 202, +0 |
| 19:57 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 20:20 (64) | MHD Česká Lípa 202, +0 |

### MHD Česká Lípa 203

22 and 23 each way; 15 and 16 of them at Dubice. Three slots an hour both ways, all to Dubice: 4 buses as really (live map); Dubice and Hlavní nádraží as separate lines 5.

**MHD Česká Lípa 203** every 60, 4 buses: Česká Lípa, Sídliště Lada 12:00 12:24 12:48 13:00 13:24 13:48 14:00 14:24 14:48 15:00 15:24 15:48 16:00 16:24 16:48 17:00 17:24 17:48 18:00 18:24 18:48 19:00 19:24 19:48 → Česká Lípa, Dubice (32 min); Česká Lípa, Dubice 12:00 12:24 12:36 13:00 13:24 13:36 14:00 14:24 14:36 15:00 15:24 15:36 16:00 16:24 16:36 17:00 17:24 17:36 18:00 18:24 18:36 19:00 19:24 19:36 → Česká Lípa, Sídliště Lada (32 min).  

Real trips: 22 with an odd number, 23 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:00 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 12:20 (47) | MHD Česká Lípa 203, +0 |
| 12:00 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 12:30 (50) | MHD Česká Lípa 203, +0 |
| 12:24 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 12:54 (49) | MHD Česká Lípa 203, +0 |
| 12:24 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 12:54 (52) | MHD Česká Lípa 203, +0 |
| 12:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 13:06 (54) | MHD Česká Lípa 203, +0 |
| 12:48 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 13:20 (51) | MHD Česká Lípa 203, +0 |
| 13:00 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 13:32 (53) | MHD Česká Lípa 203, +0 |
| 13:00 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 13:30 (56) | MHD Česká Lípa 203, +0 |
| 13:24 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 13:56 (55) | MHD Česká Lípa 203, +0 |
| 13:24 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 13:54 (58) | MHD Česká Lípa 203, +0 |
| 13:36 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 14:06 (60) | MHD Česká Lípa 203, +0 |
| 13:48 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 14:18 (57) | MHD Česká Lípa 203, +0 |
| 14:00 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 14:20 (59) | MHD Česká Lípa 203, +0 |
| 14:05 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 14:39 (62) | MHD Česká Lípa 203, -5 |
| 14:22 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 14:54 (64) | MHD Česká Lípa 203, +2 |
| 14:24 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 14:54 (61) | MHD Česká Lípa 203, +0 |
| 14:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 15:06 (66) | MHD Česká Lípa 203, +0 |
| 14:48 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 15:18 (63) | MHD Česká Lípa 203, +0 |
| 14:58 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 15:30 (68) | MHD Česká Lípa 203, +2 |
| 15:00 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 15:20 (65) | MHD Česká Lípa 203, +0 |
| 15:22 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 15:54 (70) | MHD Česká Lípa 203, +2 |
| 15:24 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 15:54 (67) | MHD Česká Lípa 203, +0 |
| 15:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 16:06 (72) | MHD Česká Lípa 203, +0 |
| 15:48 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 16:18 (69) | MHD Česká Lípa 203, +0 |
| 16:00 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 16:20 (71) | MHD Česká Lípa 203, +0 |
| 16:00 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 16:30 (74) | MHD Česká Lípa 203, +0 |
| 16:24 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 16:54 (73) | MHD Česká Lípa 203, +0 |
| 16:24 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 16:54 (76) | MHD Česká Lípa 203, +0 |
| 16:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 17:06 (78) | MHD Česká Lípa 203, +0 |
| 16:48 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 17:18 (75) | MHD Česká Lípa 203, +0 |
| 17:00 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 17:20 (77) | MHD Česká Lípa 203, +0 |
| 17:00 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 17:30 (80) | MHD Česká Lípa 203, +0 |
| 17:24 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 17:56 (79) | MHD Česká Lípa 203, +0 |
| 17:24 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 17:54 (82) | MHD Česká Lípa 203, +0 |
| 17:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 18:06 (84) | MHD Česká Lípa 203, +0 |
| 17:48 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 18:18 (81) | MHD Česká Lípa 203, +0 |
| 18:00 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 18:20 (83) | MHD Česká Lípa 203, +0 |
| 18:00 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 18:30 (86) | MHD Česká Lípa 203, +0 |
| 18:22 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 18:54 (88) | MHD Česká Lípa 203, +2 |
| 18:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 19:06 (90) | MHD Česká Lípa 203, +0 |
| 18:48 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 19:18 (87) | MHD Česká Lípa 203, +0 |
| 19:00 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 19:20 (89) | MHD Česká Lípa 203, +0 |
| 19:24 Česká Lípa, Sídliště Lada → Česká Lípa, Dubice 19:54 (91) | MHD Česká Lípa 203, +0 |
| 19:24 Česká Lípa, Dubice → Česká Lípa, Sídliště Lada 19:54 (94) | MHD Česká Lípa 203, +0 |
| 19:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 20:06 (96) | MHD Česká Lípa 203, +0 |

### MHD Česká Lípa 205

Exact, but Dolní Libchava 2 minutes later: the real bus stands 30 minutes there (live map), 3 buses.

**MHD Česká Lípa 205** every 30, 2 buses: Česká Lípa, Na Výsluní 12:25 12:55 13:25 13:55 14:25 14:55 15:25 15:55 16:25 16:55 17:25 17:55 18:25 18:55 19:25 19:55 → Česká Lípa, Dolní Libchava (25 min); Česká Lípa, Dolní Libchava 12:22 12:52 13:22 13:52 14:22 14:52 15:22 15:52 16:22 16:52 17:22 17:52 18:22 18:52 19:22 19:52 → Česká Lípa, Na Výsluní (25 min).  

Real trips: 16 with an odd number, 16 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:20 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 12:45 (33) | MHD Česká Lípa 205, +2 |
| 12:25 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 12:50 (36) | MHD Česká Lípa 205, +0 |
| 12:50 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 13:15 (35) | MHD Česká Lípa 205, +2 |
| 12:55 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 13:20 (38) | MHD Česká Lípa 205, +0 |
| 13:20 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 13:45 (37) | MHD Česká Lípa 205, +2 |
| 13:25 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 13:50 (40) | MHD Česká Lípa 205, +0 |
| 13:50 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 14:15 (39) | MHD Česká Lípa 205, +2 |
| 13:55 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 14:20 (42) | MHD Česká Lípa 205, +0 |
| 14:20 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 14:45 (41) | MHD Česká Lípa 205, +2 |
| 14:25 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 14:50 (44) | MHD Česká Lípa 205, +0 |
| 14:50 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 15:15 (43) | MHD Česká Lípa 205, +2 |
| 14:55 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 15:20 (46) | MHD Česká Lípa 205, +0 |
| 15:20 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 15:45 (45) | MHD Česká Lípa 205, +2 |
| 15:25 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 15:50 (48) | MHD Česká Lípa 205, +0 |
| 15:50 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 16:15 (47) | MHD Česká Lípa 205, +2 |
| 15:55 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 16:20 (50) | MHD Česká Lípa 205, +0 |
| 16:20 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 16:45 (49) | MHD Česká Lípa 205, +2 |
| 16:25 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 16:50 (52) | MHD Česká Lípa 205, +0 |
| 16:50 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 17:15 (51) | MHD Česká Lípa 205, +2 |
| 16:55 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 17:20 (54) | MHD Česká Lípa 205, +0 |
| 17:20 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 17:45 (53) | MHD Česká Lípa 205, +2 |
| 17:25 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 17:50 (56) | MHD Česká Lípa 205, +0 |
| 17:50 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 18:15 (55) | MHD Česká Lípa 205, +2 |
| 17:55 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 18:20 (58) | MHD Česká Lípa 205, +0 |
| 18:20 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 18:45 (57) | MHD Česká Lípa 205, +2 |
| 18:25 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 18:50 (60) | MHD Česká Lípa 205, +0 |
| 18:50 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 19:15 (59) | MHD Česká Lípa 205, +2 |
| 18:55 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 19:20 (62) | MHD Česká Lípa 205, +0 |
| 19:20 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 19:45 (61) | MHD Česká Lípa 205, +2 |
| 19:25 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 19:50 (64) | MHD Česká Lípa 205, +0 |
| 19:50 Česká Lípa, Dolní Libchava → Česká Lípa, Na Výsluní 20:15 (63) | MHD Česká Lípa 205, +2 |
| 19:55 Česká Lípa, Na Výsluní → Česká Lípa, Dolní Libchava 20:20 (66) | MHD Česká Lípa 205, +0 |

### MHD Česká Lípa 206

5 out, 4 back. Every 120 exact for 8 of 9, 1 bus. Out by Stará Lípa (trip 12), which has one bus from Hlavní nádraží. The 15:20: every 80 leaves two trips 40 minutes off, every 90 four trips 30 minutes, exact needs a second bus (14:30 - 15:10 is still under way at 15:20). The bus of 212 stands at Hlavní nádraží from 14:28 and went home empty: it runs the 15:20 (212 + 206, two rows, no bus more, only real trips; ruling 4).

**MHD Česká Lípa 206** every 120, 1 bus: Česká Lípa, Hlavní nádraží 12:30 14:30 16:30 18:30 → Česká Lípa, Sídliště Lada (40 min); Česká Lípa, Sídliště Lada 13:15 15:15 17:15 19:15 → Česká Lípa, Hlavní nádraží (31 min).  

Real trips: 4 with an odd number, 5 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:30 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 13:05 (10) | MHD Česká Lípa 206, +0 |
| 13:15 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 13:46 (11) | MHD Česká Lípa 206, +0 |
| 14:30 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 15:10 (12) | MHD Česká Lípa 206, +0 |
| 15:15 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 15:46 (13) | MHD Česká Lípa 206, +0 |
| 15:20 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 15:51 (20) | MHD Česká Lípa 212 + 206, +0 |
| 16:30 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 17:01 (14) | MHD Česká Lípa 206, +0 |
| 17:15 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 17:46 (15) | MHD Česká Lípa 206, +0 |
| 18:30 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Lada 19:01 (16) | MHD Česká Lípa 206, +0 |
| 19:15 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 19:46 (17) | MHD Česká Lípa 206, +0 |

### MHD Česká Lípa 207

7 each way, hourly. Typed on the card of 225 (through join, see there).


Real trips: 7 with an odd number, 7 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:00 Česká Lípa, Hlavní nádraží → Česká Lípa, Okřešice 12:15 (20) | MHD Česká Lípa 225 + 207, +0 |
| 12:30 Česká Lípa, Okřešice → Česká Lípa, Hlavní nádraží 12:45 (19) | MHD Česká Lípa 225 + 207, +0 |
| 13:00 Česká Lípa, Hlavní nádraží → Česká Lípa, Okřešice 13:15 (22) | MHD Česká Lípa 225 + 207, +0 |
| 13:30 Česká Lípa, Okřešice → Česká Lípa, Hlavní nádraží 13:45 (21) | MHD Česká Lípa 225 + 207, +0 |
| 14:00 Česká Lípa, Hlavní nádraží → Česká Lípa, Okřešice 14:15 (24) | MHD Česká Lípa 225 + 207, +0 |
| 14:30 Česká Lípa, Okřešice → Česká Lípa, Hlavní nádraží 14:45 (23) | MHD Česká Lípa 225 + 207, +0 |
| 15:00 Česká Lípa, Hlavní nádraží → Sosnová 15:10 (26) | MHD Česká Lípa 225 + 207, +0 |
| 15:35 Sosnová → Česká Lípa, Hlavní nádraží 15:45 (25) | MHD Česká Lípa 225 + 207, +0 |
| 16:00 Česká Lípa, Hlavní nádraží → Česká Lípa, Okřešice 16:15 (28) | MHD Česká Lípa 225 + 207, +0 |
| 16:30 Česká Lípa, Okřešice → Česká Lípa, Hlavní nádraží 16:45 (27) | MHD Česká Lípa 225 + 207, +0 |
| 17:00 Česká Lípa, Hlavní nádraží → Sosnová 17:10 (30) | MHD Česká Lípa 225 + 207, +0 |
| 17:35 Sosnová → Česká Lípa, Hlavní nádraží 17:45 (29) | MHD Česká Lípa 225 + 207, +0 |
| 18:00 Česká Lípa, Hlavní nádraží → Česká Lípa, Okřešice 18:15 (32) | MHD Česká Lípa 225 + 207, +0 |
| 18:30 Česká Lípa, Okřešice → Česká Lípa, Hlavní nádraží 18:45 (31) | MHD Česká Lípa 225 + 207, +0 |

### MHD Česká Lípa 209

7 each way, 4 of them Heřmaničky. Every 60 to Heřmaničky with 1 bus; exact 2.

**MHD Česká Lípa 209** every 60, 1 bus: Česká Lípa, Hlavní nádraží 12:03 13:03 14:03 15:03 16:03 17:03 18:03 19:03 → Česká Lípa, Heřmaničky (23 min); Česká Lípa, Heřmaničky 12:34 13:34 14:34 15:34 16:34 17:34 18:34 19:34 → Česká Lípa, Hlavní nádraží (23 min).  

Real trips: 7 with an odd number, 7 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:03 Česká Lípa, Hlavní nádraží → Česká Lípa, Heřmaničky 12:26 (14) | MHD Česká Lípa 209, +0 |
| 12:34 Česká Lípa, Heřmaničky → Česká Lípa, Hlavní nádraží 12:57 (13) | MHD Česká Lípa 209, +0 |
| 14:03 Česká Lípa, Hlavní nádraží → Česká Lípa, Heřmaničky 14:26 (16) | MHD Česká Lípa 209, +0 |
| 14:34 Česká Lípa, Heřmaničky → Česká Lípa, Hlavní nádraží 14:57 (15) | MHD Česká Lípa 209, +0 |
| 15:03 Česká Lípa, Hlavní nádraží → Česká Lípa, Žizníkov 15:20 (18) | MHD Česká Lípa 209, +0 |
| 15:40 Česká Lípa, Žizníkov → Česká Lípa, Hlavní nádraží 15:57 (17) | MHD Česká Lípa 209, +0 |
| 16:03 Česká Lípa, Hlavní nádraží → Česká Lípa, Heřmaničky 16:26 (20) | MHD Česká Lípa 209, +0 |
| 16:34 Česká Lípa, Heřmaničky → Česká Lípa, Hlavní nádraží 16:57 (19) | MHD Česká Lípa 209, +0 |
| 17:33 Česká Lípa, Hlavní nádraží → Česká Lípa, Žizníkov 17:48 (22) | MHD Česká Lípa 218, -4 |
| 18:00 Česká Lípa, Žizníkov → Česká Lípa, Hlavní nádraží 18:17 (21) | MHD Česká Lípa 218, +10 |
| 18:03 Česká Lípa, Hlavní nádraží → Česká Lípa, Heřmaničky 18:26 (24) | MHD Česká Lípa 209, +0 |
| 18:34 Česká Lípa, Heřmaničky → Česká Lípa, Hlavní nádraží 18:57 (23) | MHD Česká Lípa 209, +0 |
| 19:03 Česká Lípa, Hlavní nádraží → Česká Lípa, Žizníkov 19:18 (26) | MHD Česká Lípa 209, +0 |
| 19:40 Česká Lípa, Žizníkov → Česká Lípa, Hlavní nádraží 19:57 (25) | MHD Česká Lípa 209, +0 |

### MHD Česká Lípa 218

6 each way, hourly, 1 bus, turn of 1 minute at Vítkov as really (16:00 / 16:01). Obecní les: 2 each way, only line from Hlavní nádraží to Peklo and Obecní les.

**MHD Česká Lípa 218** every 60, 1 bus: Česká Lípa, Hlavní nádraží 12:29 13:29 14:29 15:29 16:29 17:29 18:29 19:29 → Česká Lípa, Vítkov (31 min); Česká Lípa, Vítkov 12:01 13:01 14:01 15:01 16:01 17:01 18:01 19:01 → Česká Lípa, Hlavní nádraží (26 min).  
**MHD Česká Lípa 218 Obecní les** every 480, 1 bus: Česká Lípa, Hlavní nádraží 13:29 17:37 → Česká Lípa, Obecní les (8 min); Česká Lípa, Obecní les 14:12 18:12 → Česká Lípa, Hlavní nádraží (10 min).  

Real trips: 7 with an odd number, 7 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:29 Česká Lípa, Hlavní nádraží → Česká Lípa, Vítkov 12:56 (12) | MHD Česká Lípa 218, +0 |
| 12:59 Česká Lípa, Hlavní nádraží → Česká Lípa, Vítkov 13:30 (14) | MHD Česká Lípa 209, +4, as far as Česká Lípa, Žizníkov |
| 13:01 Česká Lípa, Vítkov → Česká Lípa, Obecní les 13:35 (9) | 455, +0, as far as Česká Lípa, Hrnčířská |
| 13:31 Česká Lípa, Vítkov → Česká Lípa, Hlavní nádraží 13:57 (11) | MHD Česká Lípa 209, +0 |
| 14:12 Česká Lípa, Obecní les → Česká Lípa, Vítkov 14:50 (16) | MHD Česká Lípa 218, +7 |
| 15:01 Česká Lípa, Vítkov → Česká Lípa, Hlavní nádraží 15:27 (13) | MHD Česká Lípa 218, +0 |
| 15:29 Česká Lípa, Hlavní nádraží → Česká Lípa, Vítkov 16:00 (28) | MHD Česká Lípa 218, +0 |
| 16:01 Česká Lípa, Vítkov → Česká Lípa, Hlavní nádraží 16:27 (25) | MHD Česká Lípa 218, +0 |
| 16:29 Česká Lípa, Hlavní nádraží → Česká Lípa, Vítkov 16:56 (18) | MHD Česká Lípa 218, +0 |
| 17:01 Česká Lípa, Vítkov → Česká Lípa, Hlavní nádraží 17:27 (15) | MHD Česká Lípa 218, +0 |
| 17:37 Česká Lípa, Hlavní nádraží → Česká Lípa, Obecní les 17:45 (17) | MHD Česká Lípa 218 Obecní les, +0 |
| 18:12 Česká Lípa, Obecní les → Česká Lípa, Hlavní nádraží 18:20 (20) | MHD Česká Lípa 218 Obecní les, +0 |
| 18:29 Česká Lípa, Hlavní nádraží → Česká Lípa, Vítkov 18:56 (22) | MHD Česká Lípa 218, +0 |
| 19:01 Česká Lípa, Vítkov → Česká Lípa, Hlavní nádraží 19:27 (19) | MHD Česká Lípa 218, +0 |

### MHD Česká Lípa 212

One trip in the afternoon, three stops of its own; the way back is the real 15:20 of 206 (see there).

**MHD Česká Lípa 212 + 206** every 480, 1 bus: Česká Lípa, Sídliště Lada 14:05 → Česká Lípa, Hlavní nádraží (23 min); Česká Lípa, Hlavní nádraží 15:20 → Česká Lípa, Sídliště Lada (31 min).  

Real trips: 1 with an odd number, 0 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 14:05 Česká Lípa, Sídliště Lada → Česká Lípa, Hlavní nádraží 14:28 (5) | MHD Česká Lípa 212 + 206, +0 |

### MHD Česká Lípa 213

3 each way, one real bus with turns of 0 minutes; 2 minutes here.

**MHD Česká Lípa 213** every 480, 1 bus: Česká Lípa, Sídliště Lada 12:30 13:20 13:56 → Česká Lípa, Česká (16 min); Česká Lípa, Česká 12:48 13:38 14:15 → Česká Lípa, Sídliště Lada (16 min).  

Real trips: 3 with an odd number, 3 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:30 Česká Lípa, Sídliště Lada → Česká Lípa, Česká 12:46 (9) | MHD Česká Lípa 213, +0 |
| 12:46 Česká Lípa, Česká → Česká Lípa, Sídliště Lada 13:02 (8) | MHD Česká Lípa 213, +2 |
| 13:20 Česká Lípa, Sídliště Lada → Česká Lípa, Česká 13:36 (11) | MHD Česká Lípa 213, +0 |
| 13:36 Česká Lípa, Česká → Česká Lípa, Sídliště Lada 13:52 (10) | MHD Česká Lípa 213, +2 |
| 13:52 Česká Lípa, Sídliště Lada → Česká Lípa, Česká 14:08 (13) | MHD Česká Lípa 213, +4 |
| 14:15 Česká Lípa, Česká → Česká Lípa, Sídliště Lada 14:31 (12) | MHD Česká Lípa 213, +0 |

### MHD Česká Lípa 224

Exact. 224/28 ran on as 225/33 at 11:15 on the live map of 28 Dec, once; the timetable has no note, so apart.

**MHD Česká Lípa 224** every 30, 2 buses: Česká Lípa, Hlavní nádraží 12:00 12:30 13:00 13:30 14:00 14:30 15:00 15:30 16:00 16:30 17:00 17:30 18:00 18:30 19:00 19:30 → Česká Lípa, Sídliště Špičák (15 min); Česká Lípa, Sídliště Špičák 12:00 12:30 13:00 13:30 14:00 14:30 15:00 15:30 16:00 16:30 17:00 17:30 18:00 18:30 19:00 19:30 → Česká Lípa, Hlavní nádraží (15 min).  

Real trips: 16 with an odd number, 16 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:00 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 12:15 (32) | MHD Česká Lípa 224, +0 |
| 12:00 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 12:15 (33) | MHD Česká Lípa 224, +0 |
| 12:30 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 12:45 (34) | MHD Česká Lípa 224, +0 |
| 12:30 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 12:45 (35) | MHD Česká Lípa 224, +0 |
| 13:00 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 13:15 (36) | MHD Česká Lípa 224, +0 |
| 13:00 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 13:15 (37) | MHD Česká Lípa 224, +0 |
| 13:30 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 13:45 (38) | MHD Česká Lípa 224, +0 |
| 13:30 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 13:45 (39) | MHD Česká Lípa 224, +0 |
| 14:00 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 14:15 (40) | MHD Česká Lípa 224, +0 |
| 14:00 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 14:15 (41) | MHD Česká Lípa 224, +0 |
| 14:30 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 14:45 (42) | MHD Česká Lípa 224, +0 |
| 14:30 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 14:45 (43) | MHD Česká Lípa 224, +0 |
| 15:00 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 15:15 (44) | MHD Česká Lípa 224, +0 |
| 15:00 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 15:15 (45) | MHD Česká Lípa 224, +0 |
| 15:30 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 15:45 (46) | MHD Česká Lípa 224, +0 |
| 15:30 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 15:45 (47) | MHD Česká Lípa 224, +0 |
| 16:00 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 16:15 (48) | MHD Česká Lípa 224, +0 |
| 16:00 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 16:15 (49) | MHD Česká Lípa 224, +0 |
| 16:30 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 16:45 (50) | MHD Česká Lípa 224, +0 |
| 16:30 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 16:45 (51) | MHD Česká Lípa 224, +0 |
| 17:00 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 17:15 (52) | MHD Česká Lípa 224, +0 |
| 17:00 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 17:15 (53) | MHD Česká Lípa 224, +0 |
| 17:30 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 17:45 (54) | MHD Česká Lípa 224, +0 |
| 17:30 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 17:45 (55) | MHD Česká Lípa 224, +0 |
| 18:00 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 18:15 (56) | MHD Česká Lípa 224, +0 |
| 18:00 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 18:15 (57) | MHD Česká Lípa 224, +0 |
| 18:30 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 18:45 (58) | MHD Česká Lípa 224, +0 |
| 18:30 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 18:45 (59) | MHD Česká Lípa 224, +0 |
| 19:00 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 19:15 (60) | MHD Česká Lípa 224, +0 |
| 19:00 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 19:15 (61) | MHD Česká Lípa 224, +0 |
| 19:30 Česká Lípa, Sídliště Špičák → Česká Lípa, Hlavní nádraží 19:45 (62) | MHD Česká Lípa 224, +0 |
| 19:30 Česká Lípa, Hlavní nádraží → Česká Lípa, Sídliště Špičák 19:45 (63) | MHD Česká Lípa 224, +0 |

### MHD Česká Lípa 225

Through join with 207: 14 trips of 225 carry the note that the bus runs on at Hlavní nádraží as 207, six of them leave there 12:00-20:00 (13:00 to 18:00), on the same minute. The other way 207/19 and 207/20 (12:30 and 12:00) carry the opposite note, not the same bus as 225, so the others are; 207/17 ran on as 225/35 at 11:45 on the live map. One line every 60 on four rows: :45 - :00 - :15, :30 - :45 - :00, :15 - :30, :15 - :30, all real minutes; round 180 minutes, 3 buses, as many as 225 every 30 (2) and 207 every 60 (1) apart. Offered: only the :45 buses joined and 225 every 60 beside them, 4 buses.

**MHD Česká Lípa 225 + 207** every 60, 3 buses: Česká Lípa, Na Výsluní 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45 → Česká Lípa, Okřešice (30 min); Česká Lípa, Okřešice 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30 → Česká Lípa, Na Výsluní (30 min); Česká Lípa, Na Výsluní 12:15 13:15 14:15 15:15 16:15 17:15 18:15 19:15 → Česká Lípa, Hlavní nádraží (15 min); Česká Lípa, Hlavní nádraží 12:15 13:15 14:15 15:15 16:15 17:15 18:15 19:15 → Česká Lípa, Na Výsluní (15 min).  

Real trips: 16 with an odd number, 16 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 12:15 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 12:30 (36) | MHD Česká Lípa 225 + 207, +0 |
| 12:15 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 12:30 (37) | MHD Česká Lípa 225 + 207, +0 |
| 12:45 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 13:00 (38) | MHD Česká Lípa 225 + 207, +0 |
| 12:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 13:00 (39) | MHD Česká Lípa 225 + 207, +0 |
| 13:15 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 13:30 (40) | MHD Česká Lípa 225 + 207, +0 |
| 13:15 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 13:30 (41) | MHD Česká Lípa 225 + 207, +0 |
| 13:45 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 14:00 (42) | MHD Česká Lípa 225 + 207, +0 |
| 13:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 14:00 (43) | MHD Česká Lípa 225 + 207, +0 |
| 14:15 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 14:30 (44) | MHD Česká Lípa 225 + 207, +0 |
| 14:15 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 14:30 (45) | MHD Česká Lípa 225 + 207, +0 |
| 14:45 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 15:00 (46) | MHD Česká Lípa 225 + 207, +0 |
| 14:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 15:00 (47) | MHD Česká Lípa 225 + 207, +0 |
| 15:15 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 15:30 (48) | MHD Česká Lípa 225 + 207, +0 |
| 15:15 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 15:30 (49) | MHD Česká Lípa 225 + 207, +0 |
| 15:45 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 16:00 (50) | MHD Česká Lípa 225 + 207, +0 |
| 15:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 16:00 (51) | MHD Česká Lípa 225 + 207, +0 |
| 16:15 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 16:30 (52) | MHD Česká Lípa 225 + 207, +0 |
| 16:15 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 16:30 (53) | MHD Česká Lípa 225 + 207, +0 |
| 16:45 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 17:00 (54) | MHD Česká Lípa 225 + 207, +0 |
| 16:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 17:00 (55) | MHD Česká Lípa 225 + 207, +0 |
| 17:15 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 17:30 (56) | MHD Česká Lípa 225 + 207, +0 |
| 17:15 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 17:30 (57) | MHD Česká Lípa 225 + 207, +0 |
| 17:45 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 18:00 (58) | MHD Česká Lípa 225 + 207, +0 |
| 17:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 18:00 (59) | MHD Česká Lípa 225 + 207, +0 |
| 18:15 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 18:30 (60) | MHD Česká Lípa 225 + 207, +0 |
| 18:15 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 18:30 (61) | MHD Česká Lípa 225 + 207, +0 |
| 18:45 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 19:00 (62) | MHD Česká Lípa 225 + 207, +0 |
| 18:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 19:00 (63) | MHD Česká Lípa 225 + 207, +0 |
| 19:15 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 19:30 (64) | MHD Česká Lípa 225 + 207, +0 |
| 19:15 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 19:30 (65) | MHD Česká Lípa 225 + 207, +0 |
| 19:45 Česká Lípa, Na Výsluní → Česká Lípa, Hlavní nádraží 20:00 (66) | MHD Česká Lípa 225 + 207, +0 |
| 19:45 Česká Lípa, Hlavní nádraží → Česká Lípa, Na Výsluní 20:00 (67) | MHD Česká Lípa 225 + 207, +0 |

### MHD Česká Lípa 232

Shift trips, exact.

**MHD Česká Lípa 232** every 480, 1 bus: Česká Lípa, Sídliště Lada 13:20 → Česká Lípa, Svatopluka Čecha (20 min); Česká Lípa, Svatopluka Čecha 14:10 → Česká Lípa, Sídliště Lada (20 min).  

Real trips: 1 with an odd number, 1 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:20 Česká Lípa, Sídliště Lada → Česká Lípa, Svatopluka Čecha 13:40 (5) | MHD Česká Lípa 232, +0 |
| 14:10 Česká Lípa, Svatopluka Čecha → Česká Lípa, Sídliště Lada 14:30 (4) | MHD Česká Lípa 232, +0 |

### MHD Česká Lípa 234

Shift trips, exact; 15:11 back is a second one, its way out 14:33 (really 6:32).

**MHD Česká Lípa 234** every 480, 1 bus: Česká Lípa, Sídliště Špičák 13:20 14:33 → Česká Lípa, Svatopluka Čecha (20 min); Česká Lípa, Svatopluka Čecha 14:11 15:11 → Česká Lípa, Sídliště Špičák (20 min).  

Real trips: 1 with an odd number, 2 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:20 Česká Lípa, Sídliště Špičák → Česká Lípa, Svatopluka Čecha 13:40 (5) | MHD Česká Lípa 234, +0 |
| 14:11 Česká Lípa, Svatopluka Čecha → Česká Lípa, Sídliště Špičák 14:31 (4) | MHD Česká Lípa 234, +0 |
| 15:11 Česká Lípa, Svatopluka Čecha → Česká Lípa, Sídliště Špičák 15:31 (6) | MHD Česká Lípa 234, +0 |

### MHD Česká Lípa 235

Shift trips, exact.

**MHD Česká Lípa 235** every 480, 1 bus: Česká Lípa, Na Výsluní 13:20 → Česká Lípa, Svatopluka Čecha (20 min); Česká Lípa, Svatopluka Čecha 14:12 → Česká Lípa, Na Výsluní (20 min).  

Real trips: 1 with an odd number, 1 with an even one (the two directions).

| Real trip | Typed |
|---|---|
| 13:20 Česká Lípa, Na Výsluní → Česká Lípa, Svatopluka Čecha 13:40 (5) | MHD Česká Lípa 235, +0 |
| 14:12 Česká Lípa, Svatopluka Čecha → Česká Lípa, Na Výsluní 14:32 (4) | MHD Česká Lípa 235, +0 |

## Through links

See `through-links.tsv`: seven links leave 12:00-20:00. Typed: 225 -> 207 at Hlavní nádraží, six times, as MHD Česká Lípa 225 + 207. Dropped: 456 + 251 (19:12 / 19:15 at Česká Lípa). Without a mark, seen in the timetable or on the live map: 253 / 283 (17:46 / 17:48 Ždírec), 474 / 457 (11:29 / 11:30 Nový Bor), 451 / 455 (Česká Lípa), 439 / 269 (Zákupy, škola), 224 / 225 (once, 11:15): apart, named on the card where it matters.

## Checks

Run on 28 Dec after the corrections of the review, with liberecko, jablonecko, semilsko, liberec, hradecko-jicinsko, trutnovsko and litomericko (their designs of that hour).

- `settle_check --min 2`: Skalka and Zbyny (the two rounds on order, card 282; 410 is not counted here); Sosnová, Ramš 17 -> 15 and Zahrádky from there 9 -> 7 (the second line of 281 goes by the industrial zone, the 12:00 of 450 is left out). The calls of Doksy, Horní Police and Žandov are fewer because the export cuts one ride in pieces (Žandov 12:29 / 12:30) and with the rounds on order. `--min 1`: 109 rows (128 before the review), single trips named on their cards.
- `far_check` (45 minutes), 10 trips of this page: 250 18:55 from Bělá at Borek and Zahrádky; 251 12:55 from Dubá (400 at 12:48, on Mělnicko); 267 13:57 at Hvězdov (427 on Mladoboleslavsko at 14:15); 281 15:15 from Dubá at Ramš; 282 13:05 and 15:40 (on order) and 18:00 from Doksy (410 on Mělnicko); 284 14:55 from Sukorady (682); 440 16:05 at Chrastava (the 16:10 of 240 does not call there); 456 18:32 at Okrouhlá. Each has its sentence but the 440 one, cut to shorten the note (last reader).
- `places_check`: Sukorady (okres Litoměřice): 682 on Litoměřicko. Single stops with one to three buses a day: Doksy, škola; Staré Splavy, otočka; Holany, náměstí; Jablonné, vodojem and Postřelná, hlavní silnice; Mimoň, Okružní; Rynoltice, hřiště and Jítrava, obec; Stráž, SMP; Tuhaň, rozcestí Mošnice (284 to Sukorady). Every settlement has a typed line.
- `share_check` and `village_check`: Skalka u Doks 7 -> 4, the rounds on order (410 not counted); nothing else.
- `fast_check`: two single trips of 250 (15:05 to Bezděz, 18:55 from Bělá): shorter roads, no fast buses.
- `spacing_check`: no pair with a longer wait than really. 251 and 281 no longer leave Česká Lípa together (251 13:15, 15:15 …, 281 13:35, 15:35 … and 12:15, 14:15 …). By hand: Česká Lípa - Nový Bor 451 :30, 455 :45, 456 :50, 453 :13 as far as Sloup, 400 :15 and odd :45; back 451 :03, 455 :45, 456 :30, 400 :25 and odd :55; Nový Bor - Cvikov 440 / 240 :40 - :45, 441 :20 (15:20 together with 240 Jablonné); Dubá - Česká Lípa 251 even :00, 281 even :20 and odd :05, 400 :48; Česká Lípa - Zákupy 260 :05 and :30, 262 even :10 (really also together). Doksy - Dubá 282 and 285 at 14:10 on two roads.
- `double_check`: 450 + 259 at Mladá Boleslav 14:20 (real), town lines 218 + 225 and 462 + 203 on a few stops.
- `oneway_check`: variants of road inside Nový Bor, Zákupy and Česká Lípa and the named single trips; Lipová and za Větrem in Nový Bor are now served both ways.
- `simplify_check`: LIMIT 0. SWITCH 2: 225 + 207 (through) and 212 + 206 (two rows instead of an empty run). LOST 4: 267 13:57 (16 minutes), 281 15:15 (20), the two rounds on order.
- `authoring/check_design.py`: no trip on two lines, no slot without a bus with the afternoon times (260: the 5:27 from Adient takes 61 minutes; 281 Obecní les: the last bus at 22:18 from Česká Lípa 52), turns of 1 minute only where the real bus has 0 or 1 (267 Vranov, 290 Kravaře, 441 Krompach, 462 Česká Kamenice, MHD 218 Vítkov) and once at Česká Kamenice (461 12:35 in 48 minutes). SLOW: 282 compares with the 43 minutes that hold the stand at Doksy, 482 with the other road; both rounds hold.
- `audit-step4`: EMPTY = hours of an hourly line without a real bus and second rounds of lines every 120 or 240, named on the cards; FEWER = the short line of a pair whose road the interval line runs too. `audit-path`, `audit-branch`, `audit-passing`: read, each on its card or above.


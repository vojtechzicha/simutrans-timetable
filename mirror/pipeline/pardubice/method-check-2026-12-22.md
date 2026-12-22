# Pardubice (DPMP): method check of 22 Dec 2026

Timetable: CIS JŘ JDF export of 11 Dec 2026, Tue 15 Dec 2026 (line 90: Fri 18 Dec), read with a second reader written for this check
(`JDF_bus.zip`, `JDF_mestske.zip` directly; fixed codes, date codes of types 1–4). It gives the same trips, stops and times as
`02_timetable.py` for every line (two night trips across midnight are ordered differently there; neither is modelled). Mon 14, Wed 16 and
Thu 17 Dec have the same trips; Fri 18 Dec adds one round trip on 33 and the 8 trips of 90. The export of 22 Dec has the same trips on Tue
12 Jan, 9 Feb and 9 Mar 2027 for every licence (90 ends on 31 Jan).

How to read it: the times are real clock times; the typed value is (time − 61) mod every. “Real” counts the trips of the line that run from the
row's stop to its end or past it, without the trips of its other Simutrans lines. Vehicles: every typed departure followed round with the running
time of the real trip whose road the stop list is, at least 2 min at each end. The finished page was read back: all 85 rows, the time labels, the
stop lists (each is the road of a real trip at a typed minute) and the vehicle counts agree with it for all 44 lines.

An independent review (`../registers/PAK/2026-12-22/reports/review-pardubice.md`) changed lines 4, 5, 7 and 14 and some texts; every point of it was checked
against the timetable first and held. The lines below are as they stand after it. The vehicle day is Tue 15 Dec 2026 (last section).


### 1

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 5 → 5.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 1 | Slovany, točna → Jesničánky, točna | 60 | 17, 29, 53 | :18 :30 :54 | 13:21 13:36 13:51 14:06 14:18 14:42 14:54 15:18 15:30 15:54 16:18 16:30 16:54 17:21 17:36 17:51 18:21 | 6 / 6 | 24 / 24 | 3 |
| 1 | Jesničánky, točna → Slovany, točna | 60 | 5, 29, 53 | :06 :30 :54 | 13:13 13:28 13:54 14:06 14:18 14:30 14:42 14:54 15:06 15:30 15:54 16:06 16:30 16:58 17:13 17:28 18:13 18:28 | 6 / 6 | 24 / 24 |  |
| 1D | Slovany, točna → Dražkovice | 60 | 5, 41 | :06 :42 | 13:06 14:06 14:30 15:06 15:42 16:06 16:42 17:06 18:06 | 4 / 4 | 12 / 16 | 2 |
| 1D | Dražkovice → Slovany, točna | 60 | 14, 38 | :15 :39 | 13:39 14:39 15:15 15:39 16:15 16:39 17:40 17:55 | 4 / 4 | 11 / 16 |  |

Unchanged. With 1D exactly every 12 min, 15:06–17:06. 3 + 2 vehicles, no slack to save. The Mikulovice trip (14:06, back 14:36) stays out: one trip, regional 700 has 34 calls there 12:00–20:00.

### 2

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 6 → 6.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 2 | Polabiny, točna → Zámeček | 20 | 2 | :03 :23 :43 | 13:13 13:28 13:43 13:53 14:03 14:23 14:43 15:13 15:43 16:03 16:23 16:33 16:43 16:58 17:13 17:28 17:43 17:57 18:12 18:27 | 7 / 6 | 26 / 24 | 3 |
| 2 | Zámeček → Polabiny, točna | 20 | 11 | :12 :32 :52 | 13:27 13:42 13:52 14:02 14:12 14:22 14:32 14:52 15:12 15:42 16:12 16:32 16:57 17:12 17:27 17:42 17:57 18:12 18:27 | 5 / 6 | 24 / 24 |  |
| 2P | Polabiny, točna → Pardubičky, točna | 20 | 12 | :13 :33 :53 | 14:13 14:33 14:53 15:03 15:23 15:33 15:53 16:13 | 5 / 6 | 11 / 24 | 3 |
| 2P | Pardubičky, točna → Polabiny, točna | 20 | 3 | :04 :24 :44 | 13:14 14:44 15:04 15:24 15:34 15:54 16:04 16:24 16:44 | 7 / 6 | 13 / 24 |  |

Changed. Was 2 every 30 (one slot) and 2P every 30 (two slots): the pattern of 14:53–15:53 only, with 2 trips an hour to Zámeček where 10 run 14:00–17:00. Now each every 20 with one value: the real alternation of 14:03–14:43 and 15:53–16:23. Same 6 trolleybuses.

### 3

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 5 → 4.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 3 | Lázně Bohdaneč, točna → Hlavní nádraží | 60 | 13, 43, 58 | :14 :44 :59 | 13:49 14:09 14:44 14:59 15:14 15:44 15:59 16:14 16:44 16:59 17:14 17:44 18:01 | 6 / 6 | 15 / 24 | 3 |
| 3 | Hlavní nádraží → Lázně Bohdaneč, točna | 60 | 11, 26, 41 | :12 :27 :42 | 13:17 13:37 14:12 14:27 14:42 15:12 15:27 15:42 16:12 16:27 16:42 17:12 17:30 18:30 | 6 / 6 | 16 / 24 |  |
| 3U | Hlavní nádraží → Lázně Bohdaneč, U Mlýnů | 60 | 56 | :57 | 13:57 14:57 15:57 16:57 18:00 | 2 / 2 | 7 / 8 | 1 |
| 3U | Lázně Bohdaneč, U Mlýnů → Hlavní nádraží | 60 | 25 | :26 | 13:16 14:26 15:26 16:26 17:26 18:28 | 2 / 2 | 8 / 8 |  |

Values unchanged. Vehicles of 3: 4 → 3. The extra one came from counting a bus twice while it turns in 2 min at Hlavní nádraží; every real turn there is 2 min (:10/:12, :25/:27, :40/:42, :55/:57). 3 + 33 as one line saves nothing (3 + 1 + 1 full rounds of 60, 60 and 30 min).

### 4

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 2 → 2.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 4 | Globus → Dukla, točna | 30 | 21 | :22 :52 | 13:22 13:52 14:22 14:52 15:22 | 1 / 4 | 5 / 16 | 2 |
| 4 | Dukla, točna → Globus | 30 | 21 | :22 :52 | 13:22 13:52 14:22 14:52 | 0 / 4 | 5 / 16 |  |

Changed after the review: to Globus, Offset 21 at both ends, with the same 2 trolleybuses. Four trips out and five back run there 13:00–19:00, so it is a branch to model. With the trips that end at Polabiny, točna the line has 4 / 4 in every two hours; it passes Polabiny, točna at :27 and :57 as before.

### 5

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 6 → 5.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 5 | Dubina, sever → Dukla, točna | 10 | 0 | :01 :11 :21 :31 :41 :51 | 13:07 13:22 13:37 13:51 14:01 14:11 14:21 14:31 14:41 14:51 15:01 15:11 15:21 15:31 15:41 15:51 16:01 16:11 16:21 16:31 16:41 16:52 17:07 17:22 17:37 17:52 18:22 | 12 / 12 | 37 / 48 | 5 |
| 5 | Dukla, točna → Dubina, sever | 10 | 6 | :07 :17 :27 :37 :47 :57 | 13:03 13:18 13:33 13:47 13:57 14:07 14:17 14:27 14:37 14:47 14:57 15:07 15:17 15:27 15:37 15:47 15:57 16:07 16:17 16:27 16:37 16:47 16:57 17:07 17:18 17:48 18:03 18:18 | 12 / 12 | 38 / 48 |  |

Values unchanged. 6 → 5 trolleybuses after the review, as the slots need (2 min at Dubina, sever, 4 at Dukla). The sixth course of 15 Dec, a bus, is not needed.

### 6

Busiest two hours 13:57–15:57. Vehicles 12 Dec → now: 8 → 7.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 6 | Vápenka → Rosice, točna | 20 | 19 | :00 :20 :40 | 13:27 13:57 14:20 14:40 15:00 15:20 15:40 16:00 16:20 16:30 16:57 17:27 17:59 18:29 | 6 / 6 | 18 / 24 | 4 |
| 6 | Rosice, točna → Vápenka | 20 | 15 | :16 :36 :56 | 13:13 13:43 14:06 14:16 14:36 14:56 15:16 15:36 15:56 16:16 16:43 17:13 17:43 18:13 | 7 / 6 | 19 / 24 |  |
| 6H | Vápenka → Hlavní nádraží | 20 | 9 | :10 :30 :50 | 13:12 13:27 13:42 14:10 14:30 14:50 15:10 15:30 15:50 16:10 16:42 17:12 17:42 18:14 | 6 / 6 | 18 / 24 | 3 |
| 6H | Hlavní nádraží → Vápenka | 20 | 16 | :17 :37 :57 | 13:08 13:38 14:06 14:26 14:36 14:56 15:16 15:36 15:56 16:16 16:38 17:08 17:38 18:08 | 7 / 6 | 19 / 24 |  |

Values unchanged; 6H 4 → 3 buses. The :17 (1 min later than the real :16) was typed to save a bus, but the count still had the bus. On the real minute the bus arriving at :35 misses :36 and 6H needs 4.

### 7

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 2 → 3.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 7 | Rybitví, UMA točna → Hlavní nádraží | 30 | 12 | :13 :43 | 13:13 13:43 14:13 14:43 15:13 17:43 18:13 | 1 / 4 | 8 / 16 | 3 |
| 7 | Hlavní nádraží → Rybitví, UMA točna | 30 | 20 | :21 :51 | 13:21 13:51 14:21 16:51 17:21 | 1 / 4 | 7 / 16 |  |

Changed after the review: to Rybitví, UMA točna (:21 out, :13 back) with 3 trolleybuses instead of 2. Five trips out and seven back run there 13:00–19:00. With the trips that end at Globus the line has 4 / 4 in every two hours. The road Semtín – Rybitví, UMA točna then has as many trips as in reality or a few more (numbers under 11).

### 8

Busiest two hours 14:22–16:22. Vehicles 12 Dec → now: 5 → 4.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 8 | Dubina, Dubinská → Hlavní nádraží | 30 | 10 | :11 :41 | 13:38 14:06 14:41 15:11 15:41 16:11 16:53 17:23 17:38 18:08 18:23 | 4 / 4 | 12 / 16 | 2 |
| 8 | Hlavní nádraží → Dubina, Dubinská | 30 | 20 | :21 :51 | 13:18 13:48 14:18 14:41 14:51 15:21 15:51 16:21 17:33 18:17 | 5 / 4 | 15 / 16 |  |
| 8S | Dubina, Dubinská → Dubina, Dubinská | 60 | 30, 50 | :31 :51 | 13:51 14:31 14:51 15:31 15:51 16:21 16:31 17:08 | 5 / 4 | 11 / 16 | 2 |

Values unchanged. Vehicles of 8: 3 → 2, as the slots need.

### 9

Busiest two hours 15:36–17:36. Vehicles 12 Dec → now: 2 → 2.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 9 | Hůrka → Hlavní nádraží | 48 | 7 | from 12:20 | 13:56 14:46 15:36 16:48 17:13 17:54 | 3 / 2 | 10 / 10 | 1 |
| 9 | Hlavní nádraží → Hůrka | 48 | 37 | from 12:02 | 13:38 14:25 15:16 16:23 16:52 17:35 18:11 | 3 / 2 | 11 / 10 |  |
| 9S | Hlavní nádraží → Spojil, točna | 48 | 9 | from 12:22 | 13:04 13:57 14:46 15:39 16:01 17:13 | 3 / 2 | 7 / 10 | 1 |
| 9S | Spojil, točna → Hlavní nádraží | 48 | 29 | from 12:42 | 13:30 14:18 15:08 16:01 16:22 17:35 | 3 / 3 | 7 / 10 |  |

Changed. Was every 60 (typed after one round trip, up to 29 min off); six real trips each way 13:00–18:00 on both branches. Now every 48, alternating at Hlavní nádraží 14:26, 14:46, 15:14, 15:34, 16:02, 16:22, 16:50, 17:10 against the real 14:25, 14:46, 15:16, 15:39, 16:01, 16:23, 16:52, 17:13 (the two numbers swap at 16:01/16:23). Every 45 fits worse (190 against 132 min of deviation over the 24 trips), every 40 needs a third bus. Still one bus each.

### 10

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 2 → 2.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 10 | Ostřešany, točna → Hlavní nádraží | 60 | 45 | :46 | 13:16 14:46 15:46 16:46 17:46 | 2 / 2 | 6 / 8 | 1 |
| 10 | Hlavní nádraží → Ostřešany, točna | 60 | 21 | :22 | 14:22 15:22 16:22 17:22 | 2 / 2 | 6 / 8 |  |
| 10N | Hlavní nádraží → Nemošice, točna | 120 | 111 | 12:52 14:52 16:52 18:52 | 13:52 14:52 16:52 18:23 | 1 / 1 | 7 / 4 | 1 |
| 10N | Nemošice, točna → Hlavní nádraží | 120 | 20 | 13:21 15:21 17:21 19:21 | 14:21 15:21 16:25 17:21 | 2 / 1 | 8 / 4 |  |
| 10N | Hlavní nádraží → Ostřešany, park | 120 | 51 | 13:52 15:52 17:52 19:52 | 13:22 15:52 17:52 | 1 / 1 | 3 / 4 |  |
| 10N | Ostřešany, park → Hlavní nádraží | 120 | 79 | 12:20 14:20 16:20 18:20 | 13:49 16:20 18:19 | 1 / 1 | 3 / 4 |  |

Unchanged. The circuit 10N is what the real bus does (14:52 Nemošice, 15:52 Ostřešany, park, 16:52 Nemošice, 17:52 Ostřešany, park): four rows with one value each. Two lines would need two buses.

### 11

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 3 → 2.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 11 | Globus → Dubina, sever | 30 | 11 | :12 :42 | 13:12 13:42 14:12 14:41 15:11 15:22 15:42 16:12 16:42 17:02 17:37 18:13 | 5 / 4 | 17 / 16 | 2 |
| 11 | Dubina, sever → Globus | 30 | 14 | :15 :45 | 13:17 13:47 14:00 14:25 14:55 15:15 15:45 16:15 16:35 16:57 17:32 18:17 | 5 / 4 | 17 / 16 |  |

Values unchanged; 3 → 2 trolleybuses, as the slots need. Every 30 meets 8 of the 11 trips from Globus 13:00–18:00 within a minute; every 20 with 3 would type 6 for the real 5 in two hours. The four trips each way to Rybitví, UMA točna stay typed to Globus: with 7 there, the road has its number without them: 13:00–18:00 real / typed 28 / 30 out and 27 / 30 back at UMA točna, 38 / 38 and 38 / 39 at Semtín. Typed there, 11 needs a third trolleybus.

### 12

Busiest two hours 14:11–16:11. Vehicles 12 Dec → now: 5 → 4.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 12 | Černá za Bory → Hlavní nádraží | 30 | 4 | :05 :35 | 14:28 15:18 15:28 15:36 16:10 16:41 17:57 | 5 / 4 | 8 / 16 | 2 |
| 12 | Hlavní nádraží → Černá za Bory | 30 | 2 | :03 :33 | 13:48 14:33 14:59 15:40 16:03 17:18 18:11 | 4 / 4 | 7 / 16 |  |
| 12M | Hlavní nádraží → Mnětice | 60 | 49 | :50 | 13:19 14:24 15:50 17:03 17:33 | 2 / 2 | 8 / 8 | 1 |
| 12M | Mnětice → Hlavní nádraží | 60 | 21 | :22 | 13:39 14:12 14:40 15:00 16:22 17:33 18:13 | 3 / 2 | 8 / 8 |  |
| 12U | Hlavní nádraží → Úhřetice | 90 | 42 | 12:13 13:43 15:13 16:43 18:13 19:43 | 15:13 16:38 18:27 | 1 / 1 | 3 / 6 | 1 |
| 12U | Úhřetice → Hlavní nádraží | 90 | 75 | 12:46 14:16 15:46 17:16 18:46 | 15:46 17:16 | 1 / 2 | 3 / 5 |  |

Changed. Černá za Bory was hourly with 3 buses (1 by its slots) where 4–5 trips run in two hours: now every 30 with 2. Typed over Drozdice both ways (14:33, 16:03, 15:36, 16:41). 12M back to the real 15:50 (a 2-min turn is enough). 12U unchanged. Together 5 → 4 buses, 3.7 departures an hour instead of 2.7 (the real line has 7 out and 9 back 14:00–16:00).

### 13

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 7 → 7.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 13 | Dubina, sever → Ohrazenice, točna | 10 | 6 | :07 :17 :27 :37 :47 :57 | 13:14 13:29 13:44 13:57 14:07 14:17 14:27 14:37 14:47 14:57 15:07 15:17 15:27 15:37 15:47 15:57 16:07 16:17 16:27 16:37 16:47 16:59 17:14 17:29 17:44 17:59 18:14 18:29 | 12 / 12 | 38 / 48 | 7 |
| 13 | Ohrazenice, točna → Dubina, sever | 10 | 4 | :05 :15 :25 :35 :45 :55 | 13:01 13:16 13:31 13:45 13:55 14:05 14:15 14:25 14:35 14:45 14:55 15:05 15:15 15:25 15:35 15:45 15:55 16:05 16:15 16:25 16:35 16:46 17:01 17:16 17:31 17:46 18:00 18:15 18:30 | 11 / 12 | 39 / 48 |  |

Unchanged.

### 14

Busiest two hours 13:04–15:04. Vehicles 12 Dec → now: 3 → 3.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 14 | Polabiny, točna → Staré Čívice, Průmyslová zóna | 24 | 11 | from 12:00 | 13:07 14:26 14:55 15:12 15:41 16:21 17:12 17:20 18:24 | 3 / 5 | 9 / 20 | 3 |
| 14 | Staré Čívice, Průmyslová zóna → Polabiny, točna | 24 | 20 | from 12:09 | 13:44 14:16 14:23 15:03 15:45 16:36 17:46 18:18 | 4 / 5 | 8 / 20 |  |

Changed twice. Was every 30 at :16 / :10; now every 24 (review): Polabiny :12 (15:12 and 17:12 exact), zone :21 (13:21 and 15:45 exact), the same 3 buses. With the trips that start at Masarykovo náměstí and end at K Polabinám the busiest two hours have 5 each way, every 30 typed 4. Within 10 min of every real trip 13:00–18:30.

### 15

Busiest two hours 13:31–15:31. Vehicles 12 Dec → now: 2 → 2.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 15 | Opočínek → Hlavní nádraží | 40 | 21 | from 12:02 | 14:11 14:50 15:25 16:02 16:37 17:17 17:59 | 3 / 3 | 11 / 12 | 2 |
| 15 | Hlavní nádraží → Opočínek | 40 | 29 | from 12:10 | 13:37 14:52 15:30 16:04 16:45 17:26 18:20 | 3 / 3 | 10 / 12 |  |

Changed. Was every 36, now the plain every 40: 12 each way 12:00–20:00 for the real 12 and 11, within 9 min of every trip 13:30–18:00. 2 buses both ways.

### 16

Busiest two hours 13:00–15:00. Vehicles 12 Dec → now: 1 → 1.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 16 | Hlavní nádraží → Dříteč | 120 | 63 | 12:04 14:04 16:04 18:04 | 14:04 17:10 | 1 / 1 | 4 / 4 | 1 |
| 16 | Dříteč → Hlavní nádraží | 120 | 96 | 12:37 14:37 16:37 18:37 | 14:37 17:40 | 1 / 1 | 4 / 4 |  |

Changed. Was every 180 (fewer trips than real); now every 120, 4 each way 12:00–20:00 as in reality. 14:04 and 14:37 exact. One bus.

### 17

Busiest two hours 13:00–15:00. Vehicles 12 Dec → now: 2 → 2.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 17 | Hlavní nádraží → Srch, točna | 30 | 14 | :15 :45 | 13:06 13:30 14:06 14:30 15:13 15:45 16:16 17:02 17:44 | 4 / 4 | 10 / 16 | 2 |
| 17 | Srch, točna → Hlavní nádraží | 30 | 12 | :13 :43 | 13:36 13:57 14:35 14:57 15:43 16:13 16:46 17:33 18:15 | 4 / 4 | 11 / 16 |  |

Unchanged: every 30 within 3 min 15:13–16:46. Out via Globus, back via Ohrazenice and Globus, parkoviště, so every stop of the line is on it.

### 18

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 2 → 2.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 18 | Černá u Bohdanče, sever → Hlavní nádraží | 60 | 34 | :35 | 14:35 15:35 16:35 | 2 / 2 | 6 / 8 | 1 |
| 18 | Hlavní nádraží → Černá u Bohdanče, sever | 60 | 4 | :05 | 14:05 15:05 16:05 18:05 | 2 / 2 | 6 / 8 |  |
| 18Z | Hlavní nádraží → Živanice, Nerad | 90 | 54 | 12:25 13:55 15:25 16:55 18:25 19:55 | 15:25 17:05 | 1 / 2 | 3 / 6 | 1 |
| 18Z | Živanice, Nerad → Hlavní nádraží | 90 | 6 | 13:07 14:37 16:07 17:37 19:07 | 13:27 16:07 17:37 | 1 / 1 | 3 / 5 |  |

18 unchanged. 18Z every 90 instead of 96: 15:25, 16:07 and 17:37 exact, 17:05 at 16:55, clear of 18’s :05. One trolleybus each. Two school-day trips from Stavební škola listed.

### 20

Busiest two hours 13:00–15:00. Vehicles 12 Dec → now: 1 → 1.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 20 | Závodu míru → Závodu míru | 30 | 12 | :13 :43 | 13:13 13:43 14:13 14:43 | 4 / 4 | 6 / 16 | 1 |

Values unchanged. Read at its own two hours 13:00–15:00 instead of the morning: exact 13:13–14:43.

### 21

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 2 → 2.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 21 | Polabiny, Sluneční → Polabiny, Sluneční | 20 | 8 | :09 :29 :49 | 13:10 13:29 13:49 14:09 14:29 14:49 15:09 15:29 15:49 16:09 16:29 16:49 17:09 17:30 17:50 18:10 18:30 | 6 / 6 | 23 / 24 | 2 |

Unchanged.

### 22

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 1 → 1.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 22 | Závodu míru → Nemošice, točna | 60 | 23 | :24 | 13:24 14:24 15:24 16:24 | 2 / 2 | 4 / 8 | 1 |
| 22 | Nemošice, točna → Závodu míru | 60 | 49 | :50 | 13:50 14:50 15:50 | 1 / 2 | 3 / 8 |  |

Unchanged.

### 23

Busiest two hours 13:01–15:01. Vehicles 12 Dec → now: 1 → 2.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 23 | Polabiny, točna → Staré Čívice, Průmyslová zóna | 480 | 47, 260, 359 | 13:21 15:00 17:48 | 13:16 13:21 13:40 15:00 | 4 / 2 | 4 / 3 | 1 |
| 23 | Staré Čívice, Průmyslová zóna → Polabiny, točna | 480 | 19, 77, 311 | 14:12 17:20 18:18 | 14:12 18:16 | 1 / 1 | 2 / 3 |  |
| 23R | Staré Čívice, Průmyslová zóna → Hlavní nádraží | 480 | 313 | 14:14 | 14:14 17:20 | 1 / 1 | 2 / 1 | 1 |
| 23R | Hlavní nádraží → Staré Čívice, Průmyslová zóna | 480 | 267 | 13:28 | 13:28 17:55 | 1 / 1 | 2 / 1 |  |

Changed. Was one express round trip (13:28 / 14:14), 1 of 6 trips out and 1 of 4 back. Now 23 Polabiny – zone with one bus on the real chain 13:21, 14:12, 15:00, 17:20, 17:55 (typed 17:48 from Polabiny), 18:16 (typed 18:18), and 23R for the express pair. The real 17:20 ends and the 17:55 starts at Hlavní nádraží; run through to Polabiny one bus does all of it, as two lines from Hlavní nádraží and Polabiny it takes three. 2 buses, as logged (23/1, 23/2). 13:16 and 13:40 have no slot.

### 24

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 1 → 1.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 24 | Čepí, prodejna → Hlavní nádraží | 60 | 52 | :53 | 14:57 15:47 16:53 | 2 / 2 | 3 / 8 | 1 |
| 24 | Hlavní nádraží → Čepí, prodejna | 60 | 24 | :25 | 14:30 15:20 16:25 | 2 / 2 | 3 / 8 |  |

Unchanged (hourly, within 6 min).

### 25

Busiest two hours 13:00–15:00. Vehicles 12 Dec → now: 1 → 2.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 25 | Staré Čívice, Průmyslová zóna → Dubina, sever | 480 | 314, 397 | 14:15 15:38 | 14:15 15:38 | 1 / 1 | 2 / 2 | 2 |
| 25 | Dubina, sever → Staré Čívice, Průmyslová zóna | 480 | 239, 274 | 13:00 13:35 | 13:00 13:35 | 2 / 2 | 2 / 2 |  |

Changed. Was 13:35 / 14:15 only; now both trips each way, exact. 1 → 2 buses: the 13:00 bus is still on its way when the 13:35 leaves.

### 27

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 2 → 2.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 27 | Zdravotnická škola → Zdravotnická škola | 30 | 14 | :15 :45 | 13:15 13:45 14:15 14:45 15:15 15:45 16:15 16:45 17:15 17:45 | 4 / 4 | 12 / 16 | 2 |

Unchanged.

### 28

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 3 → 3.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 28 | Závodu míru → Hostovice | 40 | 30 | from 12:11 | 13:08 14:11 14:48 15:33 16:20 17:23 | 2 / 3 | 7 / 12 | 2 |
| 28 | Hostovice → Závodu míru | 40 | 31 | from 12:12 | 13:52 14:52 15:25 16:09 16:56 18:06 | 3 / 3 | 8 / 12 |  |
| 28V | Závodu míru → Sezemice, Veská, most | 90 | 37 | 12:08 13:38 15:08 16:38 18:08 19:38 | 13:39 15:08 16:53 | 2 / 2 | 3 / 6 | 1 |
| 28V | Sezemice, Veská, most → Závodu míru | 90 | 77 | 12:48 14:18 15:48 17:18 18:48 | 14:18 15:48 17:36 | 1 / 1 | 3 / 5 |  |

Changed. Was every 45; now the plain every 40 with the same 2 buses, 3 in the busiest two hours as in reality. Both ways over Zdravotnická škola and Staročernsko (the road of 14:11 and 14:52), so Staročernsko has a bus back to town. 28V every 90 instead of 96: 13:38, 15:08, 14:18, 15:48 within a minute.

### 30

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 3 → 3.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 30 | Univerzita → Hlavní nádraží | 30 | 7 | :08 :38 | 13:08 13:38 14:08 14:38 15:08 15:38 16:08 16:38 17:08 17:38 18:08 | 4 / 4 | 13 / 16 | 1 |
| 30 | Hlavní nádraží → Univerzita | 30 | 24 | :25 :55 | 13:25 13:55 14:25 14:55 15:25 15:55 16:25 16:55 17:25 17:55 | 4 / 4 | 12 / 16 |  |
| 30C | Hlavní nádraží → Cihelna, točna | 60 | 39 | :40 | 13:10 14:10 14:40 15:40 16:40 17:10 18:10 | 2 / 2 | 10 / 8 | 1 |
| 30C | Cihelna, točna → Hlavní nádraží | 60 | 20 | :21 | 13:51 14:51 15:21 16:21 17:21 17:51 | 2 / 2 | 10 / 8 |  |
| 30Oh | Hlavní nádraží → Ohrazenice, točna | 60 | 9 | :10 | 13:40 15:10 16:10 17:40 | 2 / 2 | 6 / 8 | 1 |
| 30Oh | Ohrazenice, točna → Hlavní nádraží | 60 | 42 | :43 | 13:13 14:13 15:43 16:43 18:13 | 2 / 2 | 6 / 8 |  |

Unchanged.

### 33

Busiest two hours 13:04–15:04. Vehicles 12 Dec → now: 1 → 1.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 33 | Globus → Hlavní nádraží | 30 | 2 | :03 :33 | 13:33 13:37 14:03 14:12 14:24 14:33 15:03 15:14 15:33 16:03 16:33 17:03 | 7 / 4 | 12 / 16 | 1 |
| 33 | Hlavní nádraží → Globus | 30 | 17 | :18 :48 | 13:04 13:18 13:46 13:50 14:18 14:40 14:48 15:18 15:48 16:18 16:48 | 7 / 4 | 11 / 16 |  |

Unchanged.

### 88

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 1 → 2.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 88 | Dubina, Dubinská → Dubina, Dubinská | 60 | 0, 20 | :01 :21 | 13:23 14:21 15:01 16:01 | 2 / 4 | 6 / 16 | 2 |

Changed. Was one loop an hour (:01); the real line has 14:21, 15:01, 15:21, 16:01 and 16:43. Now :01 and :21, exact 14:21–16:01; with 8 and 8S a bus every 10 min from Dubina, Dubinská as in reality. 1 → 2 buses. 8 + 88 as one line saves nothing: each loop is a full 60-min round, the shuttle another.

### 90

Busiest two hours 15:00–17:00. Vehicles 12 Dec → now: 1 → 1.

| Simutrans line | From → to | Every | Offset, Also at | Leaves | Real departures 13:00–18:30 | Real / typed in the two hours | Real / typed 12:00–20:00 | Vehicles |
|---|---|---|---|---|---|---|---|---|
| 90 | Hlavní nádraží → Letiště terminál | 480 | 414 | 15:55 | 15:55 16:25 | 2 / 1 | 2 / 1 | 1 |
| 90 | Letiště terminál → Hlavní nádraží | 480 | 59 | 18:00 | 18:00 18:30 | 0 / 0 | 2 / 1 |  |

Unchanged: Fridays, one bus, 15:55 and 18:00. The second departure for the same flights needs a second bus: put to the owner.

### 902 and 906: left out (were 3 + 1 buses)

- DPMP’s change notice of 1 Sep 2026 (read for the old sheet, `assets/reference.json`): the two bridge replacement lines ended on 31 Aug 2026, when the
  provisional Kapitána Bartoše bridge opened. The old sheet names the minibuses that ran them.
- Every other DPMP licence has a version from September or later in both exports; 902 and 906 only the one of 1 Jan 2026, and the holiday dates of
  906 are those of the school year 2025/26 (27–29 Oct 2025, 22 Dec 2025 – 2 Jan 2026). They are left over in both exports, valid “until 31 Dec 2035”.
- No bus on either line in the records of Fri 25 Sep and Tue 15 Dec 2026.
- Lines 2, 6, 13, 18 and 21 run the bridge again (503 trips a day). Only the stop Karla Šípka has no other line.

### Spacing on shared roads

Mean wait on 452 roads 13:00–18:00, real running times: 23.7 min real, 20.9 typed; 15:00–17:00 16.9 against 14.4. Worse by 3 min or more on 8 roads
15:00–17:00 (16 on 14:00–17:00): 18 + 18Z at Rybitví and Globus (two school-day trips and the shift trips of 33 are not modelled), 12M + 12U behind Černá za Bory
(3–6 min; line 12 runs by Drozdice there), the rest roads of one line. Every approximate row was moved by −6 to +6 min: no road gains 3 min, so none was moved. Lines that leave a stop together
three times or more where the real ones do so half as often (3 and 17, 2 and 28, 5 and 28) share it with six or more other departures.

### Stops

211 stops have a bus of these lines 13:00–19:00, 203 are on a typed stop list. Not: Mikulovice (2), Rybitví, Stavební škola (school days), Rybitví, zadní brána,
Sezemice (3), Černá za Bory, u pošty (12 at 12:59 and 15:40); the page lists them. The school line 29 has two more of its own (Jilemnického, Staňkova škola).

### Vehicles of Tue 15 Dec 2026

90 records (`data/raw/vypravenost/2026-12-15/records.tsv`), register of 29 Sep plus car 71. 84 needed: 71 were recorded on their line that day, 13 ran it on another day (history
read on 29 Sep, so all of them in September, 191 on 22 in June) and were not out on 15 Dec, none is designed without a record. 13 recorded vehicles are not needed.

- Recorded twice, counted once: 478 (2/1, 2/6), 414 (2/2, 2/4) and 423 (2/3, 2/5), all on line 2; 188 on 6/9 and 12/2; 192 and 69 also ran at night (98/99).
- 188 is counted on 6/9 (`CAR_COURSE` in the state script), a choice: the records have no note. The afternoon half of 6/9 had another car than the morning one on 15 of 20 September
  workdays, 12/2 on 3 of 19, and the site puts the latest change first (188 on 6/9 is fourth in the list).
- No record that day: 16, 18, 21, 22, 33, 88, 90. 33 takes line 3’s courses, 88 line 8’s, 18 and 18Z line 30’s; 16, 21, 22 and 90 take vehicles from their own history.
- 226, a bus on course 5/5, is a substitute on a trolleybus line and not needed. 115, a 12 m bus, ran 20, normally a midibus line; it is shown as recorded.

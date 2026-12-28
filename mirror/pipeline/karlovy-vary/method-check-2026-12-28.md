# Method check, Karlovy Vary (city page), 28 Dec 2026

The record of the design in `authoring/set_lines.py`. Timetable: CIS JŘ export of 25 Dec 2026, Tuesday 12 January 2027. Rules: the big-city rules of `kb/rules/city-fleet-sheets.md` and "The city page" of `registers/KVK/briefs/BRIEF.md`. From 14:00 to 17:00 the whole city runs every 24 minutes with all lines at Tržnice at the same minutes, so the lines are typed every 24, or every 72 = 3 × 24 where three ends take turns, on their real minutes. Written by `authoring/write_method_check.py`.

18 cards, 23 Simutrans lines, 54 rows (50 with a timetable), 54 typed values, 4 lines every 480 (19 Sedlec, 7, 16, 21), 33 buses.

## Every line

### 1

Out of Lázně III every 24 minutes, in turn to Globus, by Tašovice and to Jenišov (13:37, 14:49 and 16:04 to Jenišov; 14:25, 15:37 and 16:49 by or to Tašovice): three lines every 72, one bus each. A line for all three ends would need six rows and as many buses. From Globus the departures of the three lines are 23 to 26 minutes apart. Jenišov back at the real 15:47 would leave the bus 25 minutes there and need a second one: typed at 15:24. The Globus bus runs on as 16 to Pod Vrchem, as the real one of 14:01 does; it has the time, so it costs no bus.

- **1 + 16** every 72, 1 bus, waits Lázně III (1) 4, Jenišov, Pod Vrchem (3) 4 min
  - Lázně III → Jenišov, Globus, 29 min, typed 60 = 12:49 14:01 15:13 16:25 17:37 18:49. Real to this end 12:00–20:00: 12:16 12:46 13:13 13:37 14:01 14:25 14:49 15:18 15:37 16:04 16:25 17:18 17:48 18:48 19:48; to another end: 16:49 18:18 19:18.
  - Jenišov, Globus → Jenišov, Pod Vrchem: no time, 3 min, numbered 16 from here, the passengers stay on
  - Jenišov, Pod Vrchem → Jenišov, Globus, 4 min, typed 24 = 12:13 13:25 14:37 15:49 17:01 18:13 19:25. Real to this end 12:00–20:00: 15:01.
  - Jenišov, Globus → Lázně III: no time, 28 min, numbered 1 from here, the passengers stay on
- **1 Tašovice** every 72, 1 bus, waits Lázně III 4, Jenišov, Globus 8 min
  - Lázně III → Jenišov, Globus, 31 min, typed 12 = 12:01 13:13 14:25 15:37 16:49 18:01 19:13. Real to this end 12:00–20:00: 12:16 12:46 13:13 13:37 14:01 14:25 14:49 15:18 15:37 16:04 16:25 17:18 17:48 18:48 19:48; to another end: 16:49 18:18 19:18.
  - Jenišov, Globus → Lázně III, 29 min, typed 51 = 12:40 13:52 15:04 16:16 17:28 18:40 19:52. Real to this end 12:00–20:00: 12:10 13:10 13:40 14:11 14:41 15:05 15:29 15:53 16:16 16:41 17:05 17:47 18:13 18:43 19:42.
- **1 Jenišov** every 72, 1 bus, waits Lázně III 3, Jenišov 2 min
  - Lázně III → Jenišov, 33 min, typed 36 = 12:25 13:37 14:49 16:01 17:13 18:25 19:37. Real to this end 12:00–20:00: 12:16 13:37 14:49 16:04 17:48; to another end: 12:46 13:13 14:01 14:25 15:18 15:37 16:25 16:49 17:18 18:18 18:48 19:18 19:48.
  - Jenišov → Lázně III, 34 min, typed 71 = 13:00 14:12 15:24 16:36 17:48 19:00. Real to this end 12:00–20:00: 13:04 14:35 15:47 16:59 18:37.

### 2

Every 24 on the real minutes, three buses as really (OC Varyáda about 11 minutes, Divadelní náměstí 5). The three departures from Krajský úřad are the departures of 14:05, 14:53 and 15:17 from OC Varyáda.

- **2** every 24, 3 buses, waits Divadelní náměstí 5, OC Varyáda 11 min
  - Divadelní náměstí → OC Varyáda, 29 min, typed 0 = 12:13 12:37 13:01 13:25 13:49 14:13 14:37 15:01 15:25 15:49 16:13 16:37 17:01 17:25 17:49 18:13 18:37 19:01 19:25 19:49. Real to this end 12:00–20:00: 12:05 12:35 13:02 13:26 13:50 14:14 14:37 15:01 15:25 15:49 16:14 16:38 17:07 17:37 18:07 18:37 19:07 19:37.
  - OC Varyáda → Divadelní náměstí, 27 min, typed 16 = 12:05 12:29 12:53 13:17 13:41 14:05 14:29 14:53 15:17 15:41 16:05 16:29 16:53 17:17 17:41 18:05 18:29 18:53 19:17 19:41. Real to this end 12:00–20:00: 12:27 12:54 13:18 13:40 14:05 14:29 14:53 15:17 15:41 16:05 16:29 16:57 17:27 17:57 18:27 18:57 19:34.

### 3

Every 24 on the real minutes. 3 leaves Tržnice for Stará Role at :18, :42, :06 of the 24-minute rhythm, 15 twelve minutes later; from Stará Role the same.

- **3** every 24, 3 buses, waits Stará Kysibelská 14, Stará Role 5 min
  - Stará Kysibelská → Stará Role, 27 min, typed 17 = 12:06 12:30 12:54 13:18 13:42 14:06 14:30 14:54 15:18 15:42 16:06 16:30 16:54 17:18 17:42 18:06 18:30 18:54 19:18 19:42. Real to this end 12:00–20:00: 12:22 12:55 13:19 14:06 14:30 14:54 15:18 15:42 16:07 16:31 16:55 17:25 17:55 18:55 19:25 19:58; to another end: 13:43 13:50.
  - Stará Role → Stará Kysibelská, 26 min, typed 1 = 12:14 12:38 13:02 13:26 13:50 14:14 14:38 15:02 15:26 15:50 16:14 16:38 17:02 17:26 17:50 18:14 18:38 19:02 19:26 19:50. Real to this end 12:00–20:00: 12:24 12:54 13:24 13:50 14:14 14:38 15:02 15:26 15:50 16:14 16:38 17:07 17:52 18:22 19:22; to another end: 19:52.

### 15

Every 24 on the real minutes, between the buses of 3. One line for 3 and 15 (out as one, back as the other) needs 6 buses too: apart.

- **15** every 24, 3 buses, waits Lidická 17, Stará Role 6 min
  - Lidická → Stará Role, 25 min, typed 7 = 12:20 12:44 13:08 13:32 13:56 14:20 14:44 15:08 15:32 15:56 16:20 16:44 17:08 17:32 17:56 18:20 18:44 19:08 19:32 19:56. Real to this end 12:00–20:00: 12:12 12:42 13:09 13:33 13:49 13:57 14:20 14:44 15:08 15:32 15:56 16:21 16:45 17:12 17:42 18:12 18:27 18:42 19:12 19:42.
  - Stará Role → Lidická, 24 min, typed 14 = 12:03 12:27 12:51 13:15 13:39 14:03 14:27 14:51 15:15 15:39 16:03 16:27 16:51 17:15 17:39 18:03 18:27 18:51 19:15 19:39. Real to this end 12:00–20:00: 12:10 12:40 13:10 13:40 14:03 14:22 14:27 14:51 15:15 15:39 16:03 16:27 16:53 17:23 17:38 18:08 18:38 18:53 19:08 19:38.

### 4

Seven rounds from 13:00 to 19:00 at uneven minutes; hourly holds the real ones from 15:30 on. Every 40 would fit one bus too, but gives nine rounds. All to Lázně III: 3 minutes more and no bus more.

- **4** every 60, 1 bus, waits Lázně III 12, Křižíkova 24 min
  - Lázně III → Křižíkova, 13 min, typed 29 = 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30. Real to this end 12:00–20:00: 13:15 15:30 17:30 18:30 19:35.
  - Křižíkova → Lázně III, 11 min, typed 6 = 12:07 13:07 14:07 15:07 16:07 17:07 18:07 19:07. Real to this end 12:00–20:00: 15:10 17:07 18:12; to another end: 12:20 13:30 14:35 16:07 19:07 19:50.

### 5

Every 24 on the real minutes, two buses with 2 minutes at Bohatice and 5 at Sedlec, as really. The 15:25 to Otovice, SÚS is one trip in the afternoon; a line of its own would leave Bohatice together with the bus of the main line, so it is named; SÚS is served by 19 Sedlec.

- **5** every 24, 2 buses, waits Bohatice 2, Sedlec 5 min
  - Bohatice → Sedlec, 19 min, typed 0 = 12:13 12:37 13:01 13:25 13:49 14:13 14:37 15:01 15:25 15:49 16:13 16:37 17:01 17:25 17:49 18:13 18:37 19:01 19:25 19:49. Real to this end 12:00–20:00: 12:19 12:49 13:19 13:47 14:13 14:37 15:01 15:25 15:49 16:13 16:37 17:12 17:42 18:32 19:35.
  - Sedlec → Bohatice, 22 min, typed 0 = 12:13 12:37 13:01 13:25 13:49 14:13 14:37 15:01 15:25 15:49 16:13 16:37 17:01 17:25 17:49 18:13 18:37 19:01 19:25 19:49. Real to this end 12:00–20:00: 12:00 12:45 13:15 13:45 14:13 14:37 15:01 15:25 15:49 16:13 16:37 17:04 17:32 18:06 18:59.

### 19

Every 24, two buses as really. All to u Kovárny (three of twelve really, 1 minute further): 21 + 24 minutes with 1 minute at u Kovárny, where the real bus goes straight on, and 2 at Garáže MHD. 19 Sedlec, one bus on four real trips every 480: the 18:07 by Otovice, SÚS with the running time of the day trips 8:06 and 11:06 (21 minutes; the evening trip takes 19), u Kovárny 18:30 for the real 18:26, only to Tržnice; then the 6:42 by Dubová, the only trip there, and from pošta 2 minutes later straight back (really at once). The round: 18:07 – 18:28 / 18:30 – 18:46 Tržnice / 22:42 – 22:54 / 22:56 – 23:20 Garáže MHD / 2:07. SÚS really has two buses to it of 12:00-20:00 (15:25 of 5 and 18:07 of 19), typed one.

- **19** every 24, 2 buses, waits Garáže MHD 2, Otovice, u Kovárny 1 min
  - Garáže MHD → Otovice, u Kovárny, 21 min, typed 11 = 12:00 12:24 12:48 13:12 13:36 14:00 14:24 14:48 15:12 15:36 16:00 16:24 16:48 17:12 17:36 18:00 18:24 18:48 19:12 19:36. Real to this end 12:00–20:00: 13:34 14:02 18:07; to another end: 12:06 12:36 13:06 14:23 14:48 15:36 16:01 16:25 16:54 17:27 19:15.
  - Otovice, u Kovárny → Garáže MHD, 24 min, typed 9 = 12:22 12:46 13:10 13:34 13:58 14:22 14:46 15:10 15:34 15:58 16:22 16:46 17:10 17:34 17:58 18:22 18:46 19:10 19:34 19:58. Real to this end 12:00–20:00: 13:55 14:23 18:26.
- **19 Sedlec** every 480, 1 bus, waits Garáže MHD 167, Otovice, u Kovárny 2, Tržnice 236, Otovice, pošta 2 min
  - Garáže MHD → Otovice, u Kovárny, 21 min, typed 66 = 18:07. Real to this end 12:00–20:00: 13:34 14:02 18:07; to another end: 12:06 12:36 13:06 14:23 14:48 15:36 16:01 16:25 16:54 17:27 19:15.
  - Otovice, u Kovárny → Tržnice, 16 min, typed 89 = 18:30. Real to this end 12:00–20:00: 13:55 14:23 18:26.
  - Tržnice → Otovice, pošta, 12 min, typed 341 = 14:42. Real to this end 12:00–20:00: 12:15 12:45 13:15 13:43 14:11 14:32 14:57 15:19 15:45 16:10 16:36 17:03 17:36 18:15 19:23.
  - Otovice, pošta → Garáže MHD, 24 min, typed 355 = 14:56. Real to this end 12:00–20:00: 12:26 12:56 13:26 15:08 15:30 16:21 16:47 17:14 17:47 19:33; to another end: 14:43 15:56.

### 6

6 and 10 together every 24, really in the order 10 6 10 6 6 6 6 6 6 from Stará Kysibelská and 10 6 10 6 6 10 6 10 6 from Doubí (from 14:09 and 14:12 on). Every 72: two departures of 6 and one of 10. The real buses change number at Doubí (arrival and departure 1 to 7 minutes apart); one line for the change needs the same three buses, so 6 and 10 stay apart. Out by MATTONI Arena, as 11 of the 15 real buses to Doubí of 12:00–20:00 (25 minutes, 4 left at Doubí); the car park leads only from 15:00 to 17:00 (three of five) and keeps 2 every 24 minutes.

- **6** every 72, 2 buses, waits Stará Kysibelská 19/19, Doubí 4/4 min
  - Stará Kysibelská → Doubí, 25 min, typed 44, 68 = 12:33 12:57 13:45 14:09 14:57 15:21 16:09 16:33 17:21 17:45 18:33 18:57 19:45. Real to this end 12:00–20:00: 12:25 13:21 14:33 15:21 15:45 16:09 16:33 16:57 17:27 17:58 18:28 18:58 19:28 19:55; to another end: 13:45.
  - Doubí → Stará Kysibelská, 24 min, typed 1, 25 = 12:14 13:02 13:26 14:14 14:38 15:26 15:50 16:38 17:02 17:50 18:14 19:02 19:26. Real to this end 12:00–20:00: 12:11 12:41 13:26 13:47 14:38 15:26 15:50 16:38 17:41 18:11 18:39 19:11 19:41.

### 10

One departure of the three every 72. At 15:03 and 16:15 from Doubí, the real 15:01 and 16:10. Every 24 minutes there is a bus on the common road, whichever number it has.

- **10** every 72, 1 bus, waits Stará Kysibelská 14, Doubí 2 min
  - Stará Kysibelská → Doubí, 28 min, typed 20 = 12:09 13:21 14:33 15:45 16:57 18:09 19:21. Real to this end 12:00–20:00: 12:55 14:09 14:57.
  - Doubí → Stará Kysibelská, 28 min, typed 50 = 12:39 13:51 15:03 16:15 17:27 18:39 19:51. Real to this end 12:00–20:00: 13:00 14:12 15:01 16:10 17:05.

### 7

Two rounds, exact, one bus. All stops also have the regional 410 and 411, but it is a line of its own to Březová.

- **7** every 480, 1 bus, waits Tržnice 97/289, Březová [KV], restaurace Slunce 24/2 min
  - Tržnice → Březová [KV], restaurace Slunce, 16 min, typed 204, 359 = 12:25 15:00. Real to this end 12:00–20:00: 12:25 15:00.
  - Březová [KV], restaurace Slunce → Tržnice, 18 min, typed 244, 377 = 13:05 15:18. Real to this end 12:00–20:00: 13:05 15:18.

### 8

One real bus: Tržnice 13:43 Letiště, 14:50 Motýlek, 15:38 Letiště, 16:50 Motýlek, 17:38 Letiště. One line every 120 with four rows; a line for each end would need two buses. Letiště 16:04 for 16:03; Motýlek 17:08 for 17:06 (really 0 minutes there).

- **8** every 120, 1 bus, waits Tržnice (1) 7, Tržnice (3) 20, Letiště (2) 2, Motýlek (4) 2 min
  - Tržnice → Letiště, 24 min, typed 37 = 13:38 15:38 17:38 19:38. Real to this end 12:00–20:00: 13:43 15:38 17:38; to another end: 12:55 14:50 16:50 18:50 19:55.
  - Letiště → Tržnice, 26 min, typed 63 = 12:04 14:04 16:04 18:04. Real to this end 12:00–20:00: 14:08 16:03 18:03.
  - Tržnice → Motýlek, 16 min, typed 109 = 12:50 14:50 16:50 18:50. Real to this end 12:00–20:00: 12:55 13:43 14:50 15:38 16:50 17:38 19:55; to another end: 18:50.
  - Motýlek → Tržnice, 23 min, typed 7 = 13:08 15:08 17:08 19:08. Real to this end 12:00–20:00: 13:11 15:06 17:06.

### 9

Hourly, exact from 15:00 to 17:37, one bus with 2 minutes at Čankov.

- **9** every 60, 1 bus, waits Tržnice 16, Čankov 2 min
  - Tržnice → Čankov, 21 min, typed 36 = 12:37 13:37 14:37 15:37 16:37 17:37 18:37 19:37. Real to this end 12:00–20:00: 13:00 14:20 15:37 16:37 17:37 18:32.
  - Čankov → Tržnice, 21 min, typed 59 = 12:00 13:00 14:00 15:00 16:00 17:00 18:00 19:00. Real to this end 12:00–20:00: 12:10 13:38 15:00 16:00 17:00 18:00 19:00.

### 12

Every 24, two buses as really. Čankovská is on a one-way round: 0 minutes there in the timetable, 2 typed. Trips to and from Garáže MHD are depot runs.

- **12** every 24, 2 buses, waits terminál 18, Čankovská 2 min
  - terminál → Čankovská, 13 min, typed 20 = 12:09 12:33 12:57 13:21 13:45 14:09 14:33 14:57 15:21 15:45 16:09 16:33 16:57 17:21 17:45 18:09 18:33 18:57 19:21 19:45. Real to this end 12:00–20:00: 12:34 13:18 14:09 14:34 14:57 15:46 16:09 17:14 17:39 18:11 18:53.
  - Čankovská → terminál, 15 min, typed 11 = 12:00 12:24 12:48 13:12 13:36 14:00 14:24 14:48 15:12 15:36 16:00 16:24 16:48 17:12 17:36 18:00 18:24 18:48 19:12 19:36. Real to this end 12:00–20:00: 12:07 12:47 13:31 13:58 14:22 15:10 15:34 16:22 16:57 17:52 18:24; to another end: 14:47 15:59 17:27 19:06 19:56.

### 13

From Lanovka Imperial every 24 on the real minutes. In 120 minutes five buses leave: one to Letná, one or two of the ways back as 11, the rest straight. Every 72 with three lines of one bus each is the plain form nearest to it (3 buses, as really). The real mix every 120 (3 + 1 + 1 departures) needs 5 buses.

- **13** every 72, 1 bus, waits Lanovka Imperial 17, Stará Role, sídliště 8 min
  - Lanovka Imperial → Stará Role, sídliště, 24 min, typed 43 = 12:32 13:44 14:56 16:08 17:20 18:32 19:44. Real to this end 12:00–20:00: 12:24 12:54 13:20 13:44 14:08 14:32 14:56 15:20 15:44 16:08 16:32 16:56 17:26 17:56 18:26 18:56 19:53.
  - Stará Role, sídliště → Lanovka Imperial, 23 min, typed 3 = 13:04 14:16 15:28 16:40 17:52 19:04. Real to this end 12:00–20:00: 12:11 12:41 13:04 13:28 14:16 15:08 15:28 15:52 16:16 17:11 17:41 18:11 19:11; to another end: 13:52 14:40 16:40 18:41 19:41.
- **13 Letná** every 72, 1 bus, waits Lanovka Imperial 13, Letná - Dykova 3 min
  - Lanovka Imperial → Letná - Dykova, 28 min, typed 19 = 12:08 13:20 14:32 15:44 16:56 18:08 19:20. Real to this end 12:00–20:00: 12:24 14:32 16:32 18:26; to another end: 12:54 13:20 13:44 14:08 14:56 15:20 15:44 16:08 16:56 17:26 17:56 18:56 19:53.
  - Letná - Dykova → Lanovka Imperial, 28 min, typed 50 = 12:39 13:51 15:03 16:15 17:27 18:39 19:51. Real to this end 12:00–20:00: 12:59 15:03 17:06 19:06.
- **13 + 11** every 72, 1 bus, waits Stará Role, sídliště 8, Divadelní náměstí 5 min
  - Stará Role, sídliště → Horní nádraží, 10 min, typed 27 = 12:16 13:28 14:40 15:52 17:04 18:16 19:28. Real to this end 12:00–20:00: 12:11 12:41 13:04 13:28 13:52 14:16 14:40 15:08 15:28 15:52 16:16 16:40 17:11 17:41 18:11 18:41 19:11 19:41.
  - Horní nádraží → Divadelní náměstí: no time, 18 min, numbered 11 from here, the passengers stay on
  - Divadelní náměstí → Lanovka Imperial, 7 min, typed 60 = 12:49 14:01 15:13 16:25 17:37 18:49. Real to this end 12:00–20:00: 12:17 14:25 15:13 17:19; to another end: 19:20.
  - Lanovka Imperial → Stará Role, sídliště: no time, 24 min, numbered 13 from here, the passengers stay on

### 16

A school line. One round with the two real trips that run the whole way with the same road: 14:00 out and 7:16 back. The other school runs are listed: their stops are on 1, 2, 6, 10 and 22, K Rohu and Pod Vrchem on 1 + 16.

- **16** every 480, 1 bus, waits Tržnice 370, Hory, restaurace 44 min
  - Tržnice → Hory, restaurace, 32 min, typed 299 = 14:00. Real to this end 12:00–20:00: 13:00 14:00.
  - Hory, restaurace → Tržnice, 34 min, typed 375 = 15:16. Real to this end 12:00–20:00: none; to another end: 13:48 15:00.

### 22

Hourly, exact from Hory, one bus. All by Dvory II straight to Hory.

- **22** every 60, 1 bus, waits Tržnice 10, Hory, restaurace 7 min
  - Tržnice → Hory, restaurace, 21 min, typed 46 = 12:47 13:47 14:47 15:47 16:47 17:47 18:47 19:47. Real to this end 12:00–20:00: 13:37 14:42 15:47 16:47 18:38; to another end: 12:40 17:47 19:38.
  - Hory, restaurace → Tržnice, 22 min, typed 14 = 12:15 13:15 14:15 15:15 16:15 17:15 18:15 19:15. Real to this end 12:00–20:00: 12:00 14:00 15:15 16:15 17:15 19:00.

### 17

One real bus, 42 minutes a round. Every 40, all to terminál (really every second one): 17 + 15 minutes and 8 at the ends.

- **17** every 40, 1 bus, waits terminál 3, Dalovice 5 min
  - terminál → Dalovice, 17 min, typed 3 = 12:24 13:04 13:44 14:24 15:04 15:44 16:24 17:04 17:44 18:24 19:04 19:44. Real to this end 12:00–20:00: 13:46 15:04 16:28 19:47.
  - Dalovice → terminál, 15 min, typed 25 = 12:06 12:46 13:26 14:06 14:46 15:26 16:06 16:46 17:26 18:06 18:46 19:26. Real to this end 12:00–20:00: 13:27 14:47 16:09 19:20; to another end: 12:35 13:45 14:09 15:26 17:03 17:33 18:27.

### 21

Runs on Tuesdays and Thursdays; Hřbitov Drahovice has no other line. Exact.

- **21** every 480, 1 bus, waits Tržnice 448, Hřbitov Drahovice 19 min
  - Tržnice → Hřbitov Drahovice, 6 min, typed 277 = 13:38. Real to this end 12:00–20:00: 13:38.
  - Hřbitov Drahovice → Tržnice, 7 min, typed 302 = 14:03. Real to this end 12:00–20:00: 14:03.

## Tržnice, each way on, all lines together

| From Tržnice to | 14–16 real / typed | 15–17 | 13–19 |
|---|---|---|---|
| Nemocnice | 24 / 23 | 23 / 23 | 64 / 67 |
| Elite | 18 / 20 | 18 / 19 | 53 / 59 |
| Vítězná | 17 / 19 | 18 / 19 | 48 / 55 |
| Horní nádraží | 15 / 15 | 15 / 15 | 42 / 45 |
| Náměstí Dr. Horákové | 14 / 13 | 12 / 12 | 36 / 37 |
| I. P. Pavlova | 6 / 7 | 6 / 7 | 17 / 21 |
| Dolní nádraží | 5 / 5 | 5 / 5 | 14 / 15 |
| terminál | 5 / 8 | 5 / 8 | 13 / 24 |

## Pairs of stops with fewer buses than really, 14:00–17:00

- Otovice, pošta → Otovice, panelárna: real 6, typed 1 (lines 19)
- Závodiště → OC Varyáda: real 3, typed 0 (lines 2)
- Doubský most → Krajský úřad: real 11, typed 9 (lines 1, 10, 16)
- Krajský úřad → Závodiště: real 12, typed 10 (lines 1, 2, 10)
- Kapitána Jaroše → Stadion ZM: real 6, typed 4 (lines 2, 10)
- Slavie → Národní: real 17, typed 15 (lines 3, 15)
- MATTONI Arena - parkoviště → Plzeňská: real 2, typed 0 (lines 6)
- Dvory → Závodiště: real 1, typed 0 (lines 1)
- MATTONI Arena → OC Varyáda: real 1, typed 0 (lines 2)
- Garáže MHD → Orlov: real 1, typed 0 (lines 5)
- Sedlec → Otovice, SÚS: real 1, typed 0 (lines 5)
- Otovice, SÚS → Sedlec: real 1, typed 0 (lines 5)
- OC Varyáda → Moser: real 1, typed 0 (lines 16)
- Jenišov, rozcestí → Tašovice: real 1, typed 0 (lines 16)
- Dvory II → Jenišov: real 1, typed 0 (lines 22)

Reasons: Závodiště → OC Varyáda is the way from Krajský úřad on line 2 (named on card 2; 10 and 1 run from Krajský úřad). MATTONI Arena - parkoviště → Plzeňská is 6 by the car park (named; here all go by MATTONI Arena, and the car park has 2). Otovice, pošta → panelárna is 19 without u Kovárny (here the passengers ride round by u Kovárny; named). Garáže MHD and OC Varyáda → Moser are depot and school runs of 12, 5 and 16 (named). Jenišov, rozcestí → Tašovice is the school run of 16. Sedlec ↔ Otovice, SÚS is the 15:25 of 5 (named; 19 Sedlec at 18:07).

## Stops

138 stops served 13:00–19:00. On no line here, the whole day: Březová [KV], Staromlýnská (7); Krajský úřad rozcestí (1, 10, 52); Stará Role, Letná (51); Kolová, obecní úřad (8); Nová Role, Mezirolí (51); Nová Role, Mezirolí, rozcestí (51). Each has its sentence under the stops left out.

## Checks

- `check_design.py`: every line run for six days with its buses and the slowest real running time near each departure: no departure without a bus; every typed value = (real − 61) mod the interval; no stop pair that no real trip has. One turn of 1 minute, 19 at u Kovárny, where the real bus goes straight on. One departure of an every-480 line with no real trip within 3 minutes: 19 Sedlec from u Kovárny at 18:30 for the real 18:26, named on the card.

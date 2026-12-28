# Method check, Chebsko, 28 Dec 2026

Timetable: CIS JŘ export of 25 Dec 2026 (bus and city files), Tuesday 12 Jan 2027. Real trips: every trip that leaves its first stop 12:00-20:00. "Typed" is the departure nearest to the trip on the road they share (minutes later +, earlier -). Nothing was designed for this page before.

Totals: 34 public lines with a card, 50 Simutrans lines (24 every 480), 101 rows, 145 typed values, 59 buses.

## 100

2 / 2, a line of its own on the page of three kraj sheets. Every 240 leaves no real trip more than 10 minutes off, with 2 rows, 2 values and the same 1 bus as every 480 with four values (ruling 8). A fast bus on a plain interval.

- **100** every 240, 1 bus: Aš, sídliště 13:50 17:50 → Karlovy Vary, terminál (85 min); Karlovy Vary, terminál 12:00 16:00 → Aš, sídliště (85 min)

| Real trip | Typed |
|---|---|
| 4: 12:00 Karlovy Vary, terminál → Aš, sídliště 13:25 | 100 12:00 from Karlovy Vary, terminál, +0 |
| 7: 13:50 Aš, sídliště → Karlovy Vary, terminál 15:15 | 100 13:50 from Aš, sídliště, +0 |
| 8: 16:10 Karlovy Vary, terminál → Aš, sídliště 17:35 | 100 16:00 from Karlovy Vary, terminál, -10 |
| 9: 18:00 Aš, sídliště → Karlovy Vary, terminál 19:25 | 100 17:50 from Aš, sídliště, -10 |

## 101

Libá 5 out / 3 back (the 16:10 ends at Libá, going home), Hazlov 4 / 3. Two roads: Klest and Komorní Dvůr 2 / 1, Cetnov 3 / 3 with the 11:35. After the review two lines every 480, one per road, 1 bus each (3 in reality): every real trip but the 16:10 is on its own road within 12 minutes, and Cetnov has its three buses each way. By Cetnov the free departures are the real 4:55 and 11:35, eight hours on; by Klest the 17:10 brings the bus back. One bus on four rows every 240 (the first design) gave Cetnov two of three.

- **101** every 480, 1 bus: Cheb 12:55 16:50 18:52 → Hazlov, žst (40 min); Hazlov, žst 16:08 18:10 19:35 → Cheb (40 min)
- **101 Klest** every 480, 1 bus: Cheb 13:10 14:57 → Hazlov, žst (40 min); Hazlov, žst 14:10 17:10 → Cheb (45 min)

| Real trip | Typed |
|---|---|
| 13: 13:10 Cheb → Hazlov, žst 13:50 | 101 Klest 13:10 from Cheb, +0 |
| 18: 14:10 Hazlov, žst → Cheb 14:55 | 101 Klest 14:10 from Hazlov, žst, +0 |
| 15: 14:50 Cheb → Hazlov, žst 15:30 | 101 Klest 14:57 from Cheb, +7 |
| 20: 16:10 Hazlov, žst → Cheb 16:50 | 101 16:08 from Hazlov, žst, -2 |
| 101: 16:10 Cheb → Libá, nám. 16:36 | 101 16:50 from Cheb, +40 |
| 19: 16:50 Cheb → Hazlov, žst 17:30 | 101 16:50 from Cheb, +0 |
| 24: 18:10 Hazlov, žst → Cheb 18:50 | 101 18:10 from Hazlov, žst, +0 |
| 21: 18:40 Cheb → Hazlov, žst 19:20 | 101 18:52 from Cheb, +12 |

Departures no real trip of the line is nearest to: 101 Cheb 12:55, 101 Hazlov, žst 19:35, 101 Klest Hazlov, žst 17:10.

## 102

One real bus from 12:45 to 16:34; its six trips on four rows, 0 to 4 minutes off. The real turns at Vojtanov and at městské sady (13:50) take 0 minutes, here 2. File 7795 (regular), not 2095.

- **102** every 480, 1 bus: Cheb 12:43 → Vojtanov, žst (37 min); Vojtanov, žst 13:22 → Fr. Lázně, městské sady (28 min); Fr. Lázně, městské sady 13:52 → Fr. Lázně, městské sady (31 min); Fr. Lázně, městské sady 16:00 → Cheb (32 min)

| Real trip | Typed |
|---|---|
| 7: 12:45 Cheb → Vojtanov, žst 13:22 | 102 12:43 from Cheb, -2 |
| 12: 13:22 Vojtanov, žst → Fr. Lázně, městské sady 13:50 | 102 13:22 from Vojtanov, žst, +0 |
| 9: 13:50 Fr. Lázně, městské sady → Poustka, Ostroh 14:10 | 102 13:52 from Fr. Lázně, městské sady, +2 |
| 14: 14:10 Poustka, Ostroh → Fr. Lázně, městské sady 14:21 | 102 13:52 from Fr. Lázně, městské sady, +1 |
| 13: 16:00 Fr. Lázně, městské sady → Poustka, Ostroh 16:10 | 102 16:00 from Fr. Lázně, městské sady, +0 |
| 16: 16:12 Poustka, Ostroh → Cheb 16:34 | 102 16:00 from Fr. Lázně, městské sady, -4 |

## 103

Counted at Aš with 104 and every trip that passes: from Cheb 9 (4 by Nebesa, 5 by Pata), to Cheb 7 and one to Františkovy Lázně (4 by Nebesa, 4 by Pata). By Nebesa the real 13:45 (104), 15:15, 16:50, 18:30 out and 14:05, 15:36 (104), 17:11, 18:08 from Aš lie on every 90 within 6 minutes but for one trip each way (15, 27). Every 60 on each road would need 3 + 3 buses, every 120 on each gives 8 for 9 with the same 4 buses. Doubrava 7 / 5: 103 gives 5 / 6, so the three rounds from the railway station are typed too (exact, 1 bus): 8 / 9.

- **103** every 90, 2 buses: Cheb 12:15 13:45 15:15 16:45 18:15 19:45 → Aš, Doubrava (65 min); Aš, Doubrava 12:19 13:49 15:19 16:49 18:19 19:49 → Cheb (60 min)
- **103 Aš** every 480, 1 bus: Aš, žst 12:50 14:20 15:20 → Aš, Doubrava (20 min); Aš, Doubrava 13:20 14:45 15:42 → Aš, žst (20 min)

| Real trip | Typed |
|---|---|
| 15: 12:50 Aš, žst → Aš, Doubrava 13:10 | 103 Aš 12:50 from Aš, žst, +0 |
| 18: 13:20 Aš, Doubrava → Aš, žst 13:40 | 103 Aš 13:20 from Aš, Doubrava, +0 |
| 111: 13:22 Cheb → Aš, sídliště 14:02 | 103 13:45 from Cheb, +23 |
| 22: 14:05 Aš, sídliště → Cheb 15:00 | 103 13:49 from Aš, Doubrava, -3 |
| 20: 14:15 Aš, sídliště → Cheb 15:00 | 103 13:49 from Aš, Doubrava, -13 |
| 19: 14:20 Aš, žst → Aš, Doubrava 14:40 | 103 Aš 14:20 from Aš, žst, +0 |
| 24: 14:45 Aš, Doubrava → Aš, žst 15:05 | 103 Aš 14:45 from Aš, Doubrava, +0 |
| 102: 14:50 Aš, sídliště → Cheb 15:35 | 103 15:19 from Aš, Doubrava, +42 |
| 23: 15:00 Cheb → Aš, sídliště 15:40 | 103 15:15 from Cheb, +15 |
| 110: 15:05 Aš, žst → Fr. Lázně, městské sady 15:31 | 103 15:19 from Aš, Doubrava, +29 |
| 25: 15:15 Cheb → Aš, Doubrava 16:20 | 103 15:15 from Cheb, +0 |
| 21: 15:20 Aš, žst → Aš, Doubrava 15:40 | 103 Aš 15:20 from Aš, žst, +0 |
| 26: 15:40 Aš, Doubrava → Aš, žst 16:05 | 103 Aš 15:42 from Aš, Doubrava, +2 |
| 101: 16:20 Cheb → Aš, sídliště 17:00 | 103 16:45 from Cheb, +25 |
| 27: 16:50 Cheb → Aš, Doubrava 17:55 | 103 16:45 from Cheb, -5 |
| 28: 16:55 Aš, Doubrava → Cheb 17:55 | 103 16:49 from Aš, Doubrava, -6 |
| 113: 17:05 Aš, sídliště → Aš, Doubrava 17:20 | 103 16:45 from Cheb, +30 |
| 30: 17:30 Aš, sídliště → Hazlov, Pata 17:40 | 103 16:49 from Aš, Doubrava, -28, ends on the way |
| 32: 17:55 Aš, Doubrava → Cheb 19:00 | 103 18:19 from Aš, Doubrava, +24 |
| 29: 18:30 Cheb → Aš, Doubrava 19:35 | 103 18:15 from Cheb, -15 |
| 107: 19:20 Hazlov, žst → Aš, Lidový dům 19:36 | 103 18:15 from Cheb, -40 |

Departures no real trip of the line is nearest to: 103 Cheb 12:15, 103 Cheb 19:45, 103 Aš, Doubrava 12:19, 103 Aš, Doubrava 19:49.

## 104

By Pata every 90, 45 minutes from 103. Cheb – Hranice 3 / 2 (3 with the run-on), Aš – Hranice 7 / 8: 5 from Cheb and 3 from the railway station (real minutes 13:10, 16:20, 18:20 out, 14:05 back). All three go on to Trojmezí: two rows, same bus. Between Hazlov, přejezd and Aš the road of trips 103/101 and 103/102, which stop at Lipná, rozcestí: most real buses do.

- **104** every 90, 2 buses: Cheb 13:00 14:30 16:00 17:30 19:00 → Hranice, pod školou (68 min); Hranice, pod školou 12:58 14:28 15:58 17:28 18:58 → Cheb (68 min)
- **104 Trojmezí** every 480, 1 bus: Aš, žst 13:10 16:20 18:20 → Hranice, Trojmezí, restaurace (38 min); Hranice, Trojmezí, restaurace 14:05 17:00 19:00 → Aš, žst (43 min)

| Real trip | Typed |
|---|---|
| 25: 12:00 Cheb → Hranice, pod školou 13:10 | 104 11:30 from Cheb, -30 |
| 24: 12:15 Hranice, pod školou → Cheb 13:20 | 104 12:58 from Hranice, pod školou, +43 |
| 29: 13:10 Aš, žst → Hranice, Trojmezí, restaurace 13:48 | 104 Trojmezí 13:10 from Aš, žst, +0 |
| 28: 13:15 Hranice, pod školou → Aš, žst 13:45 | 104 12:58 from Hranice, pod školou, -17, ends on the way |
| 104: 13:35 Hranice, pod školou → Aš, sídliště 14:01 | 104 12:58 from Hranice, pod školou, -37 |
| 31: 13:45 Cheb → Hranice, pod školou 15:05 | 104 13:00 from Cheb, -45 |
| 30: 14:05 Hranice, Trojmezí, restaurace → Aš, žst 14:48 | 104 Trojmezí 14:05 from Hranice, Trojmezí, restaurace, +0 |
| 33: 14:32 Cheb → Hranice, pod školou 15:42 | 104 14:30 from Cheb, -2 |
| 34: 15:10 Hranice, pod školou → Cheb 16:30 | 104 14:28 from Hranice, pod školou, -42 |
| 36: 15:42 Hranice, pod školou → Aš, žst 16:12 | 104 15:58 from Hranice, pod školou, +16, ends on the way |
| 37: 16:20 Aš, žst → Hranice, pod školou 16:45 | 104 Trojmezí 16:20 from Aš, žst, +0 |
| 38: 16:45 Hranice, pod školou → Aš, žst 17:13 | 104 Trojmezí 17:00 from Hranice, Trojmezí, restaurace, +25 |
| 41: 18:13 Hazlov, Pata → Hranice, pod školou 18:45 | 104 Trojmezí 18:20 from Aš, žst, +0 |
| 42: 18:48 Hranice, pod školou → Aš, žst 19:20 | 104 18:58 from Hranice, pod školou, +10, ends on the way |
| 43: 19:22 Aš, žst → Hranice, pod školou 19:46 | 104 19:00 from Cheb, +17 |

Departures no real trip of the line is nearest to: 104 Cheb 16:00, 104 Cheb 17:30, 104 Hranice, pod školou 17:28, 104 Trojmezí Hranice, Trojmezí, restaurace 19:00.

## 105

Krásná 4 / 4 (12:00, 13:35 + 14:03, 15:05, 16:00) and 2 rounds of town line 2 on the same stops. Every 90 (6), 1 bus. Trip 9 as far as ZDM, trip 13 on by Střelnice and kino to sídliště, then town line 1 (trip 25) to hřbitov: three of the four real buses from Krásná run on to kino and sídliště. 34 minutes.

- **105** every 90, 1 bus: Aš, hřbitov točna 12:00 13:30 15:00 16:30 18:00 19:30 → Aš, hřbitov točna (34 min)

| Real trip | Typed |
|---|---|
| 9: 12:00 Aš, hřbitov točna → Aš, hřbitov točna 12:25 | 105 12:00 from Aš, hřbitov točna, +0 |
| 4: 13:35 Aš, hřbitov točna → Krásná 13:55 | left out |
| 11: 14:03 Krásná → Aš, sídliště 14:17 | 105 13:30 from Aš, hřbitov točna, -21 |
| 6: 15:05 Aš, sídliště → Aš, žst 15:26 | left out |
| 13: 16:00 Aš, hřbitov točna → Aš, sídliště 16:25 | 105 16:30 from Aš, hřbitov točna, +30 |

Departures no real trip of the line is nearest to: 105 Aš, hřbitov točna 15:00, 105 Aš, hřbitov točna 18:00, 105 Aš, hřbitov točna 19:30.

## 106

Two pairs of ends, hourly each: Dolní Lomany 9 / 8, railway station 6 / 7. 1 bus each, as really.

- **106 Dolní Lomany** every 60, 1 bus: Cheb 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Fr. Lázně, Dolní Lomany, sídliště (20 min); Fr. Lázně, Dolní Lomany, sídliště 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30 → Cheb (20 min)
- **106 železniční stanice** every 60, 1 bus: Cheb 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 → Fr. Lázně, žst (20 min); Fr. Lázně, žst 12:00 13:00 14:00 15:00 16:00 17:00 18:00 19:00 → Cheb (20 min)

| Real trip | Typed |
|---|---|
| 28: 12:00 Fr. Lázně, žst → Cheb 12:20 | 106 železniční stanice 12:00 from Fr. Lázně, žst, +0 |
| 29: 12:00 Cheb → Fr. Lázně, Dolní Lomany, sídliště 12:20 | 106 Dolní Lomany 12:05 from Cheb, +5 |
| 30: 12:30 Fr. Lázně, Dolní Lomany, sídliště → Cheb 12:50 | 106 Dolní Lomany 12:30 from Fr. Lázně, Dolní Lomany, sídliště, +0 |
| 31: 12:30 Cheb → Fr. Lázně, žst 12:50 | 106 železniční stanice 12:35 from Cheb, +5 |
| 32: 13:00 Fr. Lázně, žst → Cheb 13:20 | 106 železniční stanice 13:00 from Fr. Lázně, žst, +0 |
| 33: 13:05 Cheb → Fr. Lázně, Dolní Lomany, sídliště 13:25 | 106 Dolní Lomany 13:05 from Cheb, +0 |
| 34: 13:30 Fr. Lázně, Dolní Lomany, sídliště → Cheb 13:50 | 106 Dolní Lomany 13:30 from Fr. Lázně, Dolní Lomany, sídliště, +0 |
| 35: 13:35 Cheb → Fr. Lázně, žst 13:55 | 106 železniční stanice 13:35 from Cheb, +0 |
| 36: 14:00 Fr. Lázně, žst → Cheb 14:20 | 106 železniční stanice 14:00 from Fr. Lázně, žst, +0 |
| 37: 14:05 Cheb → Fr. Lázně, Dolní Lomany, sídliště 14:25 | 106 Dolní Lomany 14:05 from Cheb, +0 |
| 38: 14:30 Fr. Lázně, Dolní Lomany, sídliště → Cheb 14:50 | 106 Dolní Lomany 14:30 from Fr. Lázně, Dolní Lomany, sídliště, +0 |
| 39: 14:30 Cheb → Fr. Lázně, žst 14:50 | 106 železniční stanice 14:35 from Cheb, +5 |
| 40: 15:05 Fr. Lázně, žst → Cheb 15:25 | 106 železniční stanice 15:00 from Fr. Lázně, žst, -5 |
| 41: 15:05 Cheb → Fr. Lázně, Dolní Lomany, sídliště 15:25 | 106 Dolní Lomany 15:05 from Cheb, +0 |
| 42: 15:30 Fr. Lázně, Dolní Lomany, sídliště → Cheb 15:50 | 106 Dolní Lomany 15:30 from Fr. Lázně, Dolní Lomany, sídliště, +0 |
| 43: 15:35 Cheb → Fr. Lázně, žst 15:55 | 106 železniční stanice 15:35 from Cheb, +0 |
| 44: 16:00 Fr. Lázně, žst → Cheb 16:20 | 106 železniční stanice 16:00 from Fr. Lázně, žst, +0 |
| 45: 16:05 Cheb → Fr. Lázně, Dolní Lomany, sídliště 16:25 | 106 Dolní Lomany 16:05 from Cheb, +0 |
| 46: 16:30 Fr. Lázně, Dolní Lomany, sídliště → Cheb 16:50 | 106 Dolní Lomany 16:30 from Fr. Lázně, Dolní Lomany, sídliště, +0 |
| 47: 16:30 Cheb → Fr. Lázně, žst 16:50 | 106 železniční stanice 16:35 from Cheb, +5 |
| 48: 17:05 Fr. Lázně, žst → Cheb 17:25 | 106 železniční stanice 17:00 from Fr. Lázně, žst, -5 |
| 49: 17:05 Cheb → Fr. Lázně, Dolní Lomany, sídliště 17:25 | 106 Dolní Lomany 17:05 from Cheb, +0 |
| 50: 17:30 Fr. Lázně, Dolní Lomany, sídliště → Cheb 17:50 | 106 Dolní Lomany 17:30 from Fr. Lázně, Dolní Lomany, sídliště, +0 |
| 51: 17:35 Cheb → Fr. Lázně, žst 17:55 | 106 železniční stanice 17:35 from Cheb, +0 |
| 52: 18:00 Fr. Lázně, žst → Cheb 18:20 | 106 železniční stanice 18:00 from Fr. Lázně, žst, +0 |
| 53: 18:05 Cheb → Fr. Lázně, Dolní Lomany, sídliště 18:25 | 106 Dolní Lomany 18:05 from Cheb, +0 |
| 54: 18:30 Fr. Lázně, Dolní Lomany, sídliště → Cheb 18:50 | 106 Dolní Lomany 18:30 from Fr. Lázně, Dolní Lomany, sídliště, +0 |
| 55: 19:00 Cheb → Fr. Lázně, Dolní Lomany, sídliště 19:20 | 106 Dolní Lomany 19:05 from Cheb, +5 |
| 56: 19:30 Fr. Lázně, Dolní Lomany, sídliště → Cheb 19:50 | 106 Dolní Lomany 19:30 from Fr. Lázně, Dolní Lomany, sídliště, +0 |
| 57: 19:35 Cheb → Fr. Lázně, Dolní Lomany, sídliště 19:50 | 106 železniční stanice 19:35 from Cheb, +0, ends on the way |

Departures no real trip of the line is nearest to: 106 železniční stanice Cheb 18:35, 106 železniční stanice Fr. Lázně, žst 19:00.

## 107

Skalná 11 / 11 from and to Cheb, Plesná 10 / 9, Lomnička 7 / 7, Luby 5 / 5. Every 60 to Lomnička (8) and every 120 to Luby (4) give 12 / 12 at Skalná. Cheb :10 fits the real 13:10, 14:00, 15:12, 17:10, 18:15 within 10 minutes; Luby at :38 in even hours lies halfway (real 14:40 and 16:45). Luby :20 in even hours is the real 12:20 and 16:20 and passes Plesná 26 minutes after 107. 107 Luby runs from Průmyslový park II: the real shift bus (14:25 out, 12:20 back) does, and the 2 buses have the time. Nová Ves: one real bus from Cheb (13:10) and one to Skalná (15:35), typed on Luby out and Hrzín back. Hrzín: exact, 1 bus (14:58 and 16:24 from Křižovatka, 15:35 and 12:00 back). Fast trips 52 and 64 (14:05, 15:30, past Františkovy Lázně) and 69 (Skalná 16:45): named or covered within 10 minutes. 5 buses, 7 in the real pool of the line.

- **107** every 60, 2 buses: Cheb 12:10 13:10 14:10 15:10 16:10 17:10 18:10 19:10 → Plesná, Lomnička (53 min); Plesná, Lomnička 12:12 13:12 14:12 15:12 16:12 17:12 18:12 19:12 → Cheb (50 min)
- **107 Luby** every 120, 2 buses: Cheb, Průmyslový park II 12:25 14:25 16:25 18:25 → Luby (89 min); Luby 12:20 14:20 16:20 18:20 → Cheb, Průmyslový park II (72 min)
- **107 Hrzín** every 480, 1 bus: Skalná 14:52 16:18 → Luby (28 min); Luby 15:35 19:50 → Skalná (40 min)

| Real trip | Typed |
|---|---|
| 38: 12:00 Nový Kostel → Cheb 12:39 | 107 12:12 from Plesná, Lomnička, +16 |
| 42: 12:05 Plesná → Cheb 12:50 | 107 12:12 from Plesná, Lomnička, +12 |
| 43: 12:20 Cheb → Plesná, Lomnička 13:20 | 107 12:10 from Cheb, -10 |
| 44: 12:20 Luby → Cheb, Průmyslový park II 13:32 | 107 Luby 12:20 from Luby, +0 |
| 45: 13:10 Plesná → Luby 13:25 | 107 Luby 12:25 from Cheb, Průmyslový park II, +20 |
| 47: 13:10 Cheb → Plesná 14:05 | 107 13:10 from Cheb, +0 |
| 48: 13:25 Plesná, Lomnička → Cheb 14:15 | 107 13:12 from Plesná, Lomnička, -13 |
| 49: 13:30 Cheb → Plesná 14:15 | 107 13:10 from Cheb, -20 |
| 55: 14:00 Cheb → Plesná 14:48 | 107 14:10 from Cheb, +10 |
| 52: 14:05 Plesná → Cheb 14:45 | 107 14:12 from Plesná, Lomnička, +12 |
| 51: 14:15 Plesná, Šneky → Luby 14:30 | 107 Luby 12:25 from Cheb, Průmyslový park II, -47 |
| 53: 14:20 Plesná → Plesná, Lomnička 14:25 | 107 13:10 from Cheb, -25 |
| 59: 14:25 Cheb, Průmyslový park II → Luby 15:45 | 107 Luby 14:25 from Cheb, Průmyslový park II, +0 |
| 103: 14:30 Fr. Lázně, městské sady → Plesná 15:03 | 107 14:10 from Cheb, -5 |
| 56: 14:35 Plesná, Lomnička → Cheb 15:25 | 107 Luby 14:20 from Luby, +4 |
| 58: 14:35 Luby → Plesná 14:50 | 107 Luby 14:20 from Luby, -15 |
| 60: 14:50 Plesná → Křižovatka 14:58 | 107 Luby 14:20 from Luby, -7 |
| 57: 14:58 Křižovatka → Luby 15:20 | 107 Hrzín 14:52 from Skalná, +0 |
| 62: 15:10 Luby → Křižovatka 15:31 | 107 Hrzín 15:35 from Luby, +25 |
| 63: 15:12 Cheb → Plesná 15:53 | 107 15:10 from Cheb, -2 |
| 64: 15:30 Plesná → Cheb 16:05 | 107 15:12 from Plesná, Lomnička, -13 |
| 61: 15:31 Křižovatka → Plesná 15:40 | 107 15:10 from Cheb, +14 |
| 68: 15:35 Luby → Skalná 16:15 | 107 Hrzín 15:35 from Luby, +0 |
| 65: 15:45 Cheb → Plesná, Lomnička 16:38 | 107 16:10 from Cheb, +25 |
| 70: 15:55 Plesná → Cheb 16:35 | 107 16:12 from Plesná, Lomnička, +22 |
| 72: 16:10 Plesná → Křižovatka 16:19 | 107 16:12 from Plesná, Lomnička, +7 |
| 74: 16:20 Luby → Cheb 17:15 | 107 Luby 16:20 from Luby, +0 |
| 67: 16:24 Křižovatka → Luby 16:45 | 107 Hrzín 16:18 from Skalná, +0 |
| 76: 16:40 Plesná, Lomnička → Plesná 16:45 | 107 Luby 16:20 from Luby, -1 |
| 69: 16:45 Cheb → Skalná 17:10 | 107 Luby 16:25 from Cheb, Průmyslový park II, -7 |
| 71: 17:10 Cheb → Plesná 17:58 | 107 17:10 from Cheb, +0 |
| 78: 18:00 Plesná → Skalná 18:15 | 107 18:12 from Plesná, Lomnička, +17 |
| 75: 18:15 Cheb → Plesná, Lomnička 19:10 | 107 18:10 from Cheb, -5 |
| 80: 18:15 Skalná → Cheb 18:40 | 107 18:12 from Plesná, Lomnička, +17 |
| 84: 19:10 Plesná, Lomnička → Plesná 19:15 | 107 19:12 from Plesná, Lomnička, +2 |
| 86: 19:15 Plesná → Cheb 19:50 | 107 19:12 from Plesná, Lomnička, +2 |
| 77: 19:50 Cheb → Luby 20:40 | 107 20:10 from Cheb, +20, ends on the way |

Departures no real trip of the line is nearest to: 107 Cheb 19:10, 107 Plesná, Lomnička 17:12, 107 Luby Cheb, Průmyslový park II 18:25, 107 Luby Luby 18:20, 107 Hrzín Luby 19:50.

## 108

Per pair of ends 2 / 2 (Luby), 2 / 2 (Milhostov), 2 rounds (Třebeň): exact. Two roads to Třebeň with a village each (Horní Ves; Nový Drahov): each trip keeps its own, so Milhostov has four rows. The 13:20 ends at městské sady, typed on to Cheb, because the bus is needed there. Povodí and Dvorek (108/8, 6:53) lie on the 13:46 round: Dvorek has no other bus. The 15:35 from Třebeň goes to its real end Cheb, so the bus runs back empty (15 minutes). An interval for Luby (every 90, 2 buses) would move the 13:55 and the 15:15 by 15 and 25 minutes.

- **108** every 480, 2 buses: Cheb 13:55 15:15 → Luby (65 min); Luby 13:50 16:45 → Cheb (65 min)
- **108 Milhostov** every 480, 1 bus: Cheb 12:40 → Milhostov (39 min); Milhostov 13:21 → Cheb (40 min); Cheb 17:10 → Milhostov (35 min); Milhostov 17:50 → Cheb (40 min)
- **108 Třebeň** every 480, 1 bus: Fr. Lázně, městské sady 13:46 → Fr. Lázně, městské sady (44 min); Fr. Lázně, městské sady 15:20 → Cheb (38 min); Cheb empty → Fr. Lázně, městské sady (15 min)

| Real trip | Typed |
|---|---|
| 13: 12:40 Cheb → Milhostov 13:19 | 108 Milhostov 12:40 from Cheb, +0 |
| 14: 13:20 Milhostov → Fr. Lázně, městské sady 13:45 | 108 Milhostov 13:21 from Milhostov, +1 |
| 15: 13:46 Fr. Lázně, městské sady → Třebeň 13:58 | 108 Třebeň 13:46 from Fr. Lázně, městské sady, +0 |
| 18: 13:50 Luby → Cheb 14:55 | 108 13:50 from Luby, +0 |
| 17: 13:55 Cheb → Luby 15:00 | 108 13:55 from Cheb, +0 |
| 16: 13:58 Třebeň → Fr. Lázně, městské sady 14:14 | 108 Třebeň 13:46 from Fr. Lázně, městské sady, -3 |
| 21: 15:15 Cheb → Luby 16:20 | 108 15:15 from Cheb, +0 |
| 19: 15:20 Fr. Lázně, městské sady → Třebeň 15:35 | 108 Třebeň 15:20 from Fr. Lázně, městské sady, +0 |
| 20: 15:35 Třebeň → Cheb 15:58 | 108 Třebeň 15:20 from Fr. Lázně, městské sady, -1 |
| 22: 16:45 Luby → Cheb 17:42 | 108 16:45 from Luby, +0 |
| 23: 17:10 Cheb → Milhostov 17:45 | 108 Milhostov 17:10 from Cheb, +0 |
| 24: 17:50 Milhostov → Cheb 18:30 | 108 Milhostov 17:50 from Milhostov, +0 |

## 109

2 / 3, exact. Two roads back: by Mýtina (15:20, 17:00) and by Dolní Lipina (12:25). One bus cannot hold them in four rows (three different rows in the order 1-2-1-2-1-3), so the midday bus is a line of its own: Dolní Lipina and Všeboř would lose their only bus to Cheb.

- **109** every 480, 1 bus: Cheb 14:45 16:25 → Lipová, Palič (35 min); Lipová, Palič 15:22 17:02 → Cheb (42 min)
- **109 Dolní Lipina** every 480, 1 bus: Cheb 19:05 → Lipová, Palič (30 min); Lipová, Palič 12:25 → Cheb (30 min)

| Real trip | Typed |
|---|---|
| 8: 12:25 Lipová, Palič → Cheb 12:55 | 109 Dolní Lipina 12:25 from Lipová, Palič, +0 |
| 9: 14:45 Cheb → Lipová, Palič 15:20 | 109 14:45 from Cheb, +0 |
| 12: 15:20 Lipová, Palič → Cheb 16:02 | 109 15:22 from Lipová, Palič, +2 |
| 11: 16:25 Cheb → Lipová, Palič 17:00 | 109 16:25 from Cheb, +0 |
| 16: 17:00 Lipová, Palič → Cheb 17:42 | 109 17:02 from Lipová, Palič, +2 |

Departures no real trip of the line is nearest to: 109 Dolní Lipina Cheb 19:05.

## 110

Kynšperk 4 / 4; the 17:10 and the 18:45 belong to the Sokolov line, so 3 / 3 are left: exact (ruling 3), 1 bus. With Průmyslový park K Hradišti out (31 minutes, trip 21 to Dolní Dvory, trip 101 from there) and back (trip 18, 30 minutes) the bus of the 15:20 is in Kynšperk at 15:51, so the 15:50 goes at 15:53 and the 16:10 at 16:25; 15:51 and 16:23 would leave no minute to turn and need 2 buses. Tuřany exact (the real bus turns in 2 and 1 minutes). Nebanice (13:50 / 14:22) and Sokolov (17:10 / 18:22): one bus on four rows, both real trips at both ends, no switching. 3 buses, as really.

- **110** every 480, 1 bus: Cheb 14:00 15:20 16:25 → Kynšperk nad Ohří, AS (31 min); Kynšperk nad Ohří, AS 12:25 14:45 15:53 → Cheb (30 min)
- **110 Tuřany** every 480, 1 bus: Cheb 13:45 15:45 → Tuřany, Návrší (32 min); Tuřany, Návrší 14:27 16:19 → Cheb (25 min)
- **110 Sokolov** every 480, 1 bus: Cheb 13:50 → Odrava (31 min); Odrava 14:23 → Cheb (18 min); Cheb 17:10 → Sokolov, Terminál (53 min); Sokolov, Terminál 18:20 → Cheb (53 min)

| Real trip | Typed |
|---|---|
| 18: 12:25 Kynšperk nad Ohří, AS → Cheb 12:55 | 110 12:25 from Kynšperk nad Ohří, AS, +0 |
| 17: 13:45 Cheb → Tuřany, Návrší 14:25 | 110 Tuřany 13:45 from Cheb, +0 |
| 19: 13:50 Cheb → Odrava 14:21 | 110 Sokolov 13:50 from Cheb, +0 |
| 21: 14:00 Cheb → Kynšperk nad Ohří, AS 14:31 | 110 14:00 from Cheb, +0 |
| 20: 14:22 Odrava → Cheb 14:40 | 110 Sokolov 14:23 from Odrava, +1 |
| 24: 14:27 Tuřany, Návrší → Cheb 14:52 | 110 Tuřany 14:27 from Tuřany, Návrší, +0 |
| 26: 14:45 Kynšperk nad Ohří, AS → Cheb 15:15 | 110 14:45 from Kynšperk nad Ohří, AS, +0 |
| 27: 15:20 Cheb → Kynšperk nad Ohří, AS 15:49 | 110 15:20 from Cheb, +0 |
| 31: 15:45 Cheb → Tuřany, Návrší 16:17 | 110 Tuřany 15:45 from Cheb, +0 |
| 102: 15:50 Kynšperk nad Ohří, AS → Cheb 16:20 | 110 15:53 from Kynšperk nad Ohří, AS, +3 |
| 101: 16:10 Cheb → Kynšperk nad Ohří, AS 16:38 | 110 16:25 from Cheb, +15 |
| 30: 16:18 Tuřany, Návrší → Cheb 16:43 | 110 Tuřany 16:19 from Tuřany, Návrší, +1 |
| 33: 17:10 Cheb → Kynšperk nad Ohří, AS 17:38 | 110 Sokolov 17:10 from Cheb, +0 |
| 35: 17:40 Kynšperk nad Ohří, AS → Sokolov, Terminál 18:05 | 110 Sokolov 17:10 from Cheb, -5 |
| 32: 18:22 Sokolov, Terminál → Kynšperk nad Ohří, AS 18:45 | 110 Sokolov 18:20 from Sokolov, Terminál, -2 |
| 34: 18:45 Kynšperk nad Ohří, AS → Cheb 19:15 | 110 Sokolov 18:20 from Sokolov, Terminál, +1 |

## 111

5 / 4, two of the four only to Dolní Žandov; to Cheb 2. Every 90 (6) with 2 buses; every 120 (4) with 1 bus is one short out. Malá and Velká Šitboř have only 6:42 out and 10:12 back, a place of their own: both ways by them. The way out is trip 11 with the piece Ždírnice – Šitboř – Manský Dvůr of trip 10 turned round (10 minutes), because the real 6:05 goes on by Mokřina; the way back is trip 10 to Průmyslový park I and trip 14 from there (K Hradišti). 60 + 65 minutes in 180.

- **111** every 90, 2 buses: Cheb 12:05 13:35 15:05 16:35 18:05 19:35 → Mar. Lázně (60 min); Mar. Lázně 12:05 13:35 15:05 16:35 18:05 19:35 → Cheb (65 min)

| Real trip | Typed |
|---|---|
| 7: 12:05 Cheb → Mar. Lázně 12:55 | 111 12:05 from Cheb, +0 |
| 9: 13:35 Cheb → Mar. Lázně 14:25 | 111 13:35 from Cheb, +0 |
| 14: 13:35 Mar. Lázně → Cheb 14:25 | 111 13:35 from Mar. Lázně, +0 |
| 11: 14:40 Cheb → Mar. Lázně 15:32 | 111 15:05 from Cheb, +25 |
| 16: 14:50 Mar. Lázně → Dolní Žandov 15:10 | 111 15:05 from Mar. Lázně, +15 |
| 18: 15:35 Mar. Lázně → Cheb 16:35 | 111 15:05 from Mar. Lázně, -30 |
| 15: 16:10 Cheb → Mar. Lázně 17:05 | 111 16:35 from Cheb, +25 |
| 17: 18:20 Cheb → Mar. Lázně 19:05 | 111 18:05 from Cheb, -15 |
| 22: 19:20 Mar. Lázně → Dolní Žandov 19:40 | 111 19:35 from Mar. Lázně, +15 |
| 19: 19:40 Dolní Žandov → Mar. Lázně 20:00 | 111 19:35 from Cheb, +33 |

Departures no real trip of the line is nearest to: 111 Mar. Lázně 12:05, 111 Mar. Lázně 16:35, 111 Mar. Lázně 18:05.

## 112

Mokřina 3 / 2: exact, the third way back brings the bus home. Out on the straight road (2 of 3), back by Lázně Kynžvart (2 of 2). Lázně Kynžvart – Dolní Žandov 2 out (12:40, 15:40) / 3 back, two of them on 112 (13:20 and 14:50 from Mokřina): every 180 has the 12:40, 15:40 and 16:20 exact, one value a row, 1 bus (ruling 8). The 16:55 serves Těšov and Mokřina only on request to the driver. The 15:50 to Lázně Kynžvart is between 113 at 15:17 and 16:20.

- **112** every 480, 1 bus: Mar. Lázně 12:10 14:17 16:55 → Milíkov, Mokřina (35 min); Milíkov, Mokřina 13:20 14:54 17:37 → Mar. Lázně (55 min)
- **112 Dolní Žandov** every 180, 1 bus: Lázně Kynžvart, AS 12:40 15:40 18:40 → Dolní Žandov (15 min); Dolní Žandov 13:20 16:20 19:20 → Lázně Kynžvart, AS (13 min)

| Real trip | Typed |
|---|---|
| 5: 12:10 Mar. Lázně → Milíkov, Mokřina 13:10 | 112 12:10 from Mar. Lázně, +0 |
| 8: 13:20 Milíkov, Mokřina → Mar. Lázně 14:15 | 112 13:20 from Milíkov, Mokřina, +0 |
| 9: 14:15 Mar. Lázně → Milíkov, Mokřina 14:50 | 112 14:17 from Mar. Lázně, +2 |
| 10: 14:50 Milíkov, Mokřina → Lázně Kynžvart, AS 15:25 | 112 14:54 from Milíkov, Mokřina, +4 |
| 11: 15:40 Lázně Kynžvart, AS → Dolní Žandov 15:55 | 112 Dolní Žandov 15:40 from Lázně Kynžvart, AS, +0 |
| 101: 15:50 Mar. Lázně → Lázně Kynžvart, AS 16:15 | left out |
| 12: 16:20 Dolní Žandov → Lázně Kynžvart, AS 16:33 | 112 Dolní Žandov 16:20 from Dolní Žandov, +0 |
| 13: 16:55 Mar. Lázně → Milíkov, Mokřina 17:35 | 112 16:55 from Mar. Lázně, +0 |

Departures no real trip of the line is nearest to: 112 Milíkov, Mokřina 17:37, 112 Dolní Žandov Lázně Kynžvart, AS 12:40, 112 Dolní Žandov Lázně Kynžvart, AS 18:40, 112 Dolní Žandov Dolní Žandov 13:20, 112 Dolní Žandov Dolní Žandov 19:20.

## 113

Lázně Kynžvart 6 / 6 (8 / 7 with 112): every 60 in two halves of every 120, one to the bus station by the railway station (real 13:15, 19:20, 12:10, 18:10), one by 5. května to Stará Voda (14:20, 16:20, 15:35). 1 bus each. Lazy: a place of its own, one round.

- **113** every 120, 1 bus: Mar. Lázně 13:17 15:17 17:17 19:17 → Lázně Kynžvart, AS (20 min); Lázně Kynžvart, AS 12:10 14:10 16:10 18:10 → Mar. Lázně (20 min)
- **113 Stará Voda** every 120, 1 bus: Mar. Lázně 12:20 14:20 16:20 18:20 → Stará Voda (25 min); Stará Voda 13:35 15:35 17:35 19:35 → Mar. Lázně (35 min)
- **113 Lazy** every 480, 1 bus: Lázně Kynžvart, AS 15:25 → Lázně Kynžvart, Lazy (15 min); Lázně Kynžvart, Lazy 15:45 → Lázně Kynžvart, AS (15 min)

| Real trip | Typed |
|---|---|
| 28: 12:10 Lázně Kynžvart, AS → Mar. Lázně 12:30 | 113 12:10 from Lázně Kynžvart, AS, +0 |
| 17: 13:15 Mar. Lázně → Lázně Kynžvart, AS 13:35 | 113 13:17 from Mar. Lázně, +2 |
| 32: 13:35 Lázně Kynžvart, AS → Mar. Lázně 13:57 | 113 Stará Voda 13:35 from Stará Voda, +10 |
| 21: 14:20 Mar. Lázně → Stará Voda 14:45 | 113 Stará Voda 14:20 from Mar. Lázně, +0 |
| 27: 15:20 Mar. Lázně → Lázně Kynžvart, AS 15:40 | 113 15:17 from Mar. Lázně, -3 |
| 25: 15:25 Lázně Kynžvart, AS → Lázně Kynžvart, Lazy 15:40 | 113 Lazy 15:25 from Lázně Kynžvart, AS, +0 |
| 36: 15:35 Stará Voda → Mar. Lázně 16:10 | 113 Stará Voda 15:35 from Stará Voda, +0 |
| 38: 15:45 Lázně Kynžvart, Lazy → Lázně Kynžvart, AS 16:00 | 113 Lazy 15:45 from Lázně Kynžvart, Lazy, +0 |
| 40: 16:05 Lázně Kynžvart, AS → Mar. Lázně 16:25 | 113 16:10 from Lázně Kynžvart, AS, +5 |
| 29: 16:20 Mar. Lázně → Stará Voda 16:50 | 113 Stará Voda 16:20 from Mar. Lázně, +0 |
| 44: 16:35 Lázně Kynžvart, AS → Mar. Lázně 16:55 | 113 16:10 from Lázně Kynžvart, AS, -25 |
| 46: 16:55 Stará Voda → Lázně Kynžvart, AS 17:05 | 113 Stará Voda 17:35 from Stará Voda, +40 |
| 33: 17:15 Mar. Lázně → Lázně Kynžvart, AS 17:35 | 113 17:17 from Mar. Lázně, +2 |
| 48: 18:10 Lázně Kynžvart, AS → Mar. Lázně 18:35 | 113 18:10 from Lázně Kynžvart, AS, +0 |
| 35: 19:20 Mar. Lázně → Lázně Kynžvart, AS 19:40 | 113 19:17 from Mar. Lázně, -3 |

Departures no real trip of the line is nearest to: 113 Lázně Kynžvart, AS 14:10, 113 Stará Voda Mar. Lázně 12:20, 113 Stará Voda Mar. Lázně 18:20, 113 Stará Voda Stará Voda 19:35.

## 114

Tři Sekery 4 / 4 on the usual road: every 90 (5 / 6), 1 bus (every 120 would leave the 15:40 an hour off). The 14:40 / 15:20 the other way round to Tachovská Huť: a real round, and the only bus that starts there for Mariánské Lázně, so a line of its own, 1 bus more. 3 buses, as really. Trstěnice 4 / 4 at uneven minutes: exact, 1 bus (every 80 would move two of four by 25). Both out by the school, as 4 of 9: the round has the time. 

- **114 Tři Sekery** every 90, 1 bus: Mar. Lázně 12:45 14:15 15:45 17:15 18:45 → Tři Sekery, Krásné (44 min); Tři Sekery, Krásné 12:01 13:31 15:01 16:31 18:01 19:31 → Mar. Lázně (26 min)
- **114 Trstěnice** every 480, 1 bus: Mar. Lázně 13:10 14:05 15:25 17:10 → Trstěnice, Horní Ves (30 min); Trstěnice, Horní Ves 13:42 14:37 15:57 17:42 → Mar. Lázně (17 min)
- **114 Tachovská Huť** every 480, 1 bus: ML, Úšovice, škola 14:40 → Tři Sekery, Tachovská Huť (35 min); Tři Sekery, Tachovská Huť 15:20 → ML, Úšovice, škola (26 min)

| Real trip | Typed |
|---|---|
| 23: 12:40 Mar. Lázně → Tři Sekery, Krásné 13:24 | 114 Tři Sekery 12:45 from Mar. Lázně, +5 |
| 25: 13:15 ML, Úšovice, škola → Trstěnice, Horní Ves 13:40 | 114 Trstěnice 13:10 from Mar. Lázně, -2 |
| 24: 13:25 Tři Sekery, Krásné → Mar. Lázně 13:53 | 114 Tři Sekery 13:31 from Tři Sekery, Krásné, +6 |
| 26: 13:40 Trstěnice, Horní Ves → ML, Úšovice, škola 13:55 | 114 Trstěnice 13:42 from Trstěnice, Horní Ves, +2 |
| 27: 14:10 ML, Úšovice, škola → Trstěnice, Horní Ves 14:35 | 114 Trstěnice 14:05 from Mar. Lázně, -2 |
| 28: 14:35 Trstěnice, Horní Ves → Mar. Lázně 14:56 | 114 Trstěnice 14:37 from Trstěnice, Horní Ves, +2 |
| 29: 14:40 ML, Úšovice, škola → Tři Sekery, Tachovská Huť 15:15 | 114 Tachovská Huť 14:40 from ML, Úšovice, škola, +0 |
| 30: 15:20 Tři Sekery, Tachovská Huť → Mar. Lázně 15:44 | 114 Tachovská Huť 15:20 from Tři Sekery, Tachovská Huť, +0 |
| 33: 15:30 Mar. Lázně → Trstěnice, Horní Ves 15:50 | 114 Trstěnice 15:25 from Mar. Lázně, -5 |
| 31: 15:40 Mar. Lázně → Tři Sekery, Krásné 16:16 | 114 Tři Sekery 15:45 from Mar. Lázně, +5 |
| 32: 15:50 Trstěnice, Horní Ves → Mar. Lázně 16:05 | 114 Trstěnice 15:57 from Trstěnice, Horní Ves, +7 |
| 34: 16:20 Tři Sekery, Krásné → Mar. Lázně 16:46 | 114 Tři Sekery 16:31 from Tři Sekery, Krásné, +11 |
| 37: 17:15 Mar. Lázně → Tři Sekery, Krásné 17:50 | 114 Tři Sekery 17:15 from Mar. Lázně, +0 |
| 39: 17:15 Mar. Lázně → Trstěnice, Horní Ves 17:35 | 114 Trstěnice 17:10 from Mar. Lázně, -5 |
| 38: 17:35 Trstěnice, Horní Ves → Mar. Lázně 17:50 | 114 Trstěnice 17:42 from Trstěnice, Horní Ves, +7 |
| 40: 17:50 Tři Sekery, Krásné → Mar. Lázně 18:15 | 114 Tři Sekery 18:01 from Tři Sekery, Krásné, +11 |
| 41: 18:20 Mar. Lázně → Tři Sekery, Krásné 18:47 | 114 Tři Sekery 18:45 from Mar. Lázně, +25 |
| 42: 18:50 Tři Sekery, Krásné → Mar. Lázně 19:15 | 114 Tři Sekery 19:31 from Tři Sekery, Krásné, +41 |

Departures no real trip of the line is nearest to: 114 Tři Sekery Mar. Lázně 14:15, 114 Tři Sekery Tři Sekery, Krásné 12:01, 114 Tři Sekery Tři Sekery, Krásné 15:01.

## 115

Mnichov 4 / 4, Zádub 5 / 5: every 80 (6), 1 bus, at most 20 minutes off.

- **115** every 80, 1 bus: Mar. Lázně 13:00 14:20 15:40 17:00 18:20 19:40 → Mnichov, AS (30 min); Mnichov, AS 12:12 13:32 14:52 16:12 17:32 18:52 → Mar. Lázně (35 min)

| Real trip | Typed |
|---|---|
| 11: 13:00 Mar. Lázně → Mnichov, AS 13:30 | 115 13:00 from Mar. Lázně, +0 |
| 18: 13:30 Mnichov, AS → ML, Úšovice, škola 13:58 | 115 13:32 from Mnichov, AS, +2, ends on the way |
| 17: 14:05 ML, Úšovice, škola → Mnichov, AS 14:45 | 115 14:20 from Mar. Lázně, +10 |
| 22: 14:45 Mnichov, AS → Mar. Lázně 15:10 | 115 14:52 from Mnichov, AS, +7 |
| 21: 15:20 Mar. Lázně → Zádub, Závišín 15:35 | 115 15:40 from Mar. Lázně, +20 |
| 24: 15:40 Zádub, Závišín → Mar. Lázně 15:50 | 115 14:52 from Mnichov, AS, -26 |
| 23: 16:00 Mar. Lázně → Mnichov, AS 16:30 | 115 15:40 from Mar. Lázně, -20 |
| 28: 16:30 Mnichov, AS → Mar. Lázně 17:05 | 115 16:12 from Mnichov, AS, -18 |
| 25: 18:25 Mar. Lázně → Mnichov, AS 18:55 | 115 18:20 from Mar. Lázně, -5 |
| 30: 18:55 Mnichov, AS → Mar. Lázně 19:30 | 115 18:52 from Mnichov, AS, -3 |

Departures no real trip of the line is nearest to: 115 Mar. Lázně 17:00, 115 Mar. Lázně 19:40, 115 Mnichov, AS 12:12, 115 Mnichov, AS 17:32.

## 116

2 / 2 exact; from and to the school (2 to 3 minutes more), so Úšovice, škola has 116 besides 114.

- **116** every 480, 1 bus: ML, Úšovice, škola 14:05 17:13 → Prameny (30 min); Prameny 15:40 17:47 → ML, Úšovice, škola (32 min)

| Real trip | Typed |
|---|---|
| 9: 14:05 ML, Úšovice, škola → Prameny 14:35 | 116 14:05 from ML, Úšovice, škola, +0 |
| 12: 15:40 Prameny → Mar. Lázně 16:10 | 116 15:40 from Prameny, +0 |
| 11: 17:15 Mar. Lázně → Prameny 17:45 | 116 17:13 from ML, Úšovice, škola, +3 |
| 14: 17:45 Prameny → Mar. Lázně 18:10 | 116 17:47 from Prameny, +2 |

## 406

Two rounds of 406 and one of 407 by one real bus (14:40 / 15:45, 16:30 / 16:35): one line saves a bus, four rows with one empty, nothing invented (ruling 4).

- **406 + 407** every 480, 1 bus: Teplá, žst 13:45 → Teplá, žst (55 min); Teplá, žst empty → Teplá, škola (4 min); Teplá, škola 15:45 → Teplá, žst (45 min); Teplá, žst 16:35 → Teplá, žst (25 min)

| Real trip | Typed |
|---|---|
| 3: 13:45 Teplá, žst → Teplá, žst 14:40 | 406 + 407 13:45 from Teplá, žst, +0 |
| 5: 16:35 Teplá, žst → Teplá, žst 17:00 | 406 + 407 16:35 from Teplá, žst, +0 |

Departures no real trip of the line is nearest to: 406 + 407 Teplá, škola 15:45.

## 407

On 406 + 407.


| Real trip | Typed |
|---|---|
| 2: 15:45 Teplá, škola → Teplá, žst 16:30 | 406 + 407 15:45 from Teplá, škola, +0 |

## MHD Aš 1

The town bus of Aš makes 12:55 to 17:09 of lines 1, 2 and 3 in one go: seven rows. Line 3 alone is one row; line 1 four rows, exact.

- **MHD Aš 1** every 480, 1 bus: Aš, garáže 14:08 → Aš, hřbitov točna (11 min); Aš, hřbitov točna 14:21 → Aš, garáže (7 min); Aš, garáže 15:23 → Aš, žst (20 min); Aš, žst empty → Aš, garáže (5 min)

| Real trip | Typed |
|---|---|
| 25: 14:08 Aš, garáže → Aš, hřbitov točna 14:19 | MHD Aš 1 14:08 from Aš, garáže, +0 |
| 24: 14:20 Aš, hřbitov točna → Aš, garáže 14:27 | MHD Aš 1 14:21 from Aš, hřbitov točna, +1 |
| 21: 15:25 Aš, sídliště → Aš, žst 15:43 | MHD Aš 1 15:23 from Aš, garáže, +0 |
| 6: 17:04 Aš, Střelnice → Aš, garáže 17:09 | left out |

## MHD Aš 3

2 rounds, exact, one row. Dolní Paseky, Vernéřov and Horní Paseky have nothing else.

- **MHD Aš 3** every 480, 1 bus: Aš, garáže 14:30 16:06 → Aš, garáže (52 min)

| Real trip | Typed |
|---|---|
| 9: 14:30 Aš, garáže → Aš, garáže 15:22 | MHD Aš 3 14:30 from Aš, garáže, +0 |
| 11: 16:15 Aš, žst → Aš, kino 16:52 | MHD Aš 3 16:06 from Aš, garáže, +0 |

## MHD Cheb 1

8 rounds: every 60, 1 bus. 1 and 6 could run on one bus (30 + 30 minutes) only without a minute to turn or without Skalka on one of them: apart.

- **MHD Cheb 1** every 60, 1 bus: Cheb 12:00 13:00 14:00 15:00 16:00 17:00 18:00 19:00 → Cheb (30 min)

| Real trip | Typed |
|---|---|
| 15: 12:45 Cheb → Cheb 13:15 | MHD Cheb 1 13:00 from Cheb, +15 |
| 17: 13:35 Cheb → Cheb 14:05 | MHD Cheb 1 14:00 from Cheb, +25 |
| 19: 14:30 Cheb → Cheb 14:50 | MHD Cheb 1 14:00 from Cheb, -30 |
| 21: 15:05 Cheb → Cheb 15:35 | MHD Cheb 1 15:00 from Cheb, -5 |
| 23: 16:00 Cheb → Cheb 16:25 | MHD Cheb 1 16:00 from Cheb, +0 |
| 25: 17:00 Cheb → Cheb 17:25 | MHD Cheb 1 17:00 from Cheb, +0 |
| 27: 18:00 Cheb → Cheb 18:30 | MHD Cheb 1 18:00 from Cheb, +0 |
| 29: 19:45 Cheb → Cheb 20:08 | MHD Cheb 1 20:00 from Cheb, +15 |

Departures no real trip of the line is nearest to: MHD Cheb 1 Cheb 12:00, MHD Cheb 1 Cheb 19:00.

## MHD Cheb 2

Podhrad 7 / 7, Jindřichov 4 / 4: every 60 on the real minutes, 1 bus; two minutes to turn at Podhrad, really 0.

- **MHD Cheb 2** every 60, 1 bus: Cheb, Podhrad, točna 12:36 13:36 14:36 15:36 16:36 17:36 18:36 19:36 → Cheb, Jindřichov, točna (23 min); Cheb, Jindřichov, točna 12:10 13:10 14:10 15:10 16:10 17:10 18:10 19:10 → Cheb, Podhrad, točna (24 min)

| Real trip | Typed |
|---|---|
| 16: 12:35 Cheb → Cheb, Podhrad, točna 12:47 | MHD Cheb 2 12:10 from Cheb, Jindřichov, točna, -11 |
| 15: 12:47 Cheb, Podhrad, točna → Cheb 12:59 | MHD Cheb 2 12:36 from Cheb, Podhrad, točna, -11 |
| 18: 13:23 Cheb → Cheb, Podhrad, točna 13:35 | MHD Cheb 2 13:10 from Cheb, Jindřichov, točna, +1 |
| 17: 13:35 Cheb, Podhrad, točna → Cheb, Jindřichov, točna 13:58 | MHD Cheb 2 13:36 from Cheb, Podhrad, točna, +1 |
| 20: 14:11 Cheb, Jindřichov, točna → Cheb, Podhrad, točna 14:35 | MHD Cheb 2 14:10 from Cheb, Jindřichov, točna, -1 |
| 19: 14:35 Cheb, Podhrad, točna → Cheb, Jindřichov, točna 14:58 | MHD Cheb 2 14:36 from Cheb, Podhrad, točna, +1 |
| 22: 15:11 Cheb, Jindřichov, točna → Cheb, Podhrad, točna 15:35 | MHD Cheb 2 15:10 from Cheb, Jindřichov, točna, -1 |
| 21: 15:35 Cheb, Podhrad, točna → Cheb, Jindřichov, točna 15:58 | MHD Cheb 2 15:36 from Cheb, Podhrad, točna, +1 |
| 24: 16:11 Cheb, Jindřichov, točna → Cheb, Podhrad, točna 16:35 | MHD Cheb 2 16:10 from Cheb, Jindřichov, točna, -1 |
| 23: 16:35 Cheb, Podhrad, točna → Cheb, Jindřichov, točna 16:58 | MHD Cheb 2 16:36 from Cheb, Podhrad, točna, +1 |
| 26: 17:11 Cheb, Jindřichov, točna → Cheb, Podhrad, točna 17:35 | MHD Cheb 2 17:10 from Cheb, Jindřichov, točna, -1 |
| 25: 17:35 Cheb, Podhrad, točna → Cheb 17:47 | MHD Cheb 2 17:36 from Cheb, Podhrad, točna, +1 |
| 28: 18:23 Cheb → Cheb, Podhrad, točna 18:35 | MHD Cheb 2 18:10 from Cheb, Jindřichov, točna, +1 |
| 27: 18:35 Cheb, Podhrad, točna → Cheb 18:47 | MHD Cheb 2 18:36 from Cheb, Podhrad, točna, +1 |

Departures no real trip of the line is nearest to: MHD Cheb 2 Cheb, Podhrad, točna 19:36, MHD Cheb 2 Cheb, Jindřichov, točna 19:10.

## MHD Cheb 3

Dolní Dvory 8 / 7 besides the shift buses: every 60 on the minutes from 13:40 on. Shift buses 5:15 / 13:15 / 21:15 and 6:13 / 14:13 / 22:13: exact, two buses, as the real ones; the third pair (13:23, 14:19) lies between them and the hourly line (13:22 at the bus station).

- **MHD Cheb 3** every 60, 1 bus: Cheb, Dolní Dvory 12:38 13:38 14:38 15:38 16:38 17:38 18:38 19:38 → Cheb, Háje, Požárníků (29 min); Cheb, Háje, Požárníků 12:09 13:09 14:09 15:09 16:09 17:09 18:09 19:09 → Cheb, Dolní Dvory (26 min)
- **MHD Cheb 3 Průmyslový park** every 480, 2 buses: Cheb 13:15 13:25 → Cheb, Dolní Dvory (15 min); Cheb, Dolní Dvory 14:11 14:19 → Cheb (15 min)

| Real trip | Typed |
|---|---|
| 19: 12:05 Cheb, Dolní Dvory → Cheb, Háje, Požárníků 12:32 | MHD Cheb 3 11:38 from Cheb, Dolní Dvory, -27 |
| 22: 12:32 Cheb, Háje, Požárníků → Cheb, Dolní Dvory 12:57 | MHD Cheb 3 12:09 from Cheb, Háje, Požárníků, -23 |
| 21: 13:08 Cheb, Dolní Dvory → Cheb 13:20 | MHD Cheb 3 12:38 from Cheb, Dolní Dvory, -30 |
| 24: 13:15 Cheb → Cheb, Dolní Dvory 13:30 | MHD Cheb 3 Průmyslový park 13:15 from Cheb, +0 |
| 26: 13:23 Cheb → Cheb, Průmyslový park K Hradišti 13:34 | MHD Cheb 3 Průmyslový park 13:25 from Cheb, +2 |
| 28: 13:25 Cheb → Cheb, Dolní Dvory 13:40 | MHD Cheb 3 Průmyslový park 13:25 from Cheb, +0 |
| 23: 13:40 Cheb, Dolní Dvory → Cheb, Háje, Požárníků 14:07 | MHD Cheb 3 13:38 from Cheb, Dolní Dvory, -2 |
| 30: 14:07 Cheb, Háje, Požárníků → Cheb, Dolní Dvory 14:33 | MHD Cheb 3 14:09 from Cheb, Háje, Požárníků, +2 |
| 29: 14:13 Cheb, Dolní Dvory → Cheb 14:35 | MHD Cheb 3 Průmyslový park 14:11 from Cheb, Dolní Dvory, -2 |
| 25: 14:15 Cheb, Průmyslový park K Hradišti → Cheb 14:26 | MHD Cheb 3 Průmyslový park 14:11 from Cheb, Dolní Dvory, +0 |
| 27: 14:19 Cheb, Průmyslový park K Hradišti → Cheb 14:30 | MHD Cheb 3 Průmyslový park 14:11 from Cheb, Dolní Dvory, -4 |
| 31: 14:38 Cheb, Dolní Dvory → Cheb, Háje, Požárníků 15:07 | MHD Cheb 3 14:38 from Cheb, Dolní Dvory, +0 |
| 32: 15:07 Cheb, Háje, Požárníků → Cheb, Dolní Dvory 15:30 | MHD Cheb 3 15:09 from Cheb, Háje, Požárníků, +2 |
| 33: 15:40 Cheb, Dolní Dvory → Cheb, Háje, Požárníků 16:07 | MHD Cheb 3 15:38 from Cheb, Dolní Dvory, -2 |
| 34: 16:07 Cheb, Háje, Požárníků → Cheb, Dolní Dvory 16:29 | MHD Cheb 3 16:09 from Cheb, Háje, Požárníků, +2 |
| 35: 16:40 Cheb, Dolní Dvory → Cheb 16:55 | MHD Cheb 3 16:38 from Cheb, Dolní Dvory, -2 |
| 36: 17:20 Cheb → Cheb, Dolní Dvory 17:32 | MHD Cheb 3 17:09 from Cheb, Háje, Požárníků, +2 |
| 37: 17:40 Cheb, Dolní Dvory → Cheb 17:55 | MHD Cheb 3 17:38 from Cheb, Dolní Dvory, -2 |

Departures no real trip of the line is nearest to: MHD Cheb 3 Cheb, Dolní Dvory 18:38, MHD Cheb 3 Cheb, Dolní Dvory 19:38, MHD Cheb 3 Cheb, Háje, Požárníků 13:09, MHD Cheb 3 Cheb, Háje, Požárníků 18:09, MHD Cheb 3 Cheb, Háje, Požárníků 19:09, MHD Cheb 3 Průmyslový park Cheb, Dolní Dvory 14:19.

## MHD Cheb 4

9 trips in 8 rounds: every 60, the long round of trip 27 (Myslivna, Skalka railway stop), :20 between line 1 (:00) and line 5 / 6 (:35).

- **MHD Cheb 4** every 60, 1 bus: Cheb 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20 → Cheb (25 min)

| Real trip | Typed |
|---|---|
| 23: 12:20 Cheb → Cheb, Skalka u střelnice 12:32 | MHD Cheb 4 12:20 from Cheb, +0 |
| 25: 12:43 Cheb, Skalka u střelnice → Cheb 12:55 | MHD Cheb 4 12:20 from Cheb, -11 |
| 27: 14:10 Cheb → Cheb 14:35 | MHD Cheb 4 14:20 from Cheb, +10 |
| 29: 15:35 Cheb → Cheb 15:55 | MHD Cheb 4 15:20 from Cheb, -15 |
| 31: 15:50 Cheb → Cheb 16:10 | MHD Cheb 4 15:20 from Cheb, -30 |
| 33: 16:20 Cheb → Cheb 16:40 | MHD Cheb 4 16:20 from Cheb, +0 |
| 35: 16:50 Cheb → Cheb 17:10 | MHD Cheb 4 16:20 from Cheb, -30 |
| 37: 17:35 Cheb → Cheb 17:55 | MHD Cheb 4 17:20 from Cheb, -15 |
| 39: 18:35 Cheb → Cheb 18:55 | MHD Cheb 4 18:20 from Cheb, -15 |

Departures no real trip of the line is nearest to: MHD Cheb 4 Cheb 13:20, MHD Cheb 4 Cheb 19:20.

## MHD Cheb 5

5 / 5: every 90, 1 bus.

- **MHD Cheb 5** every 90, 1 bus: Cheb 13:05 14:35 16:05 17:35 19:05 → Pomezí nad Ohří (25 min); Pomezí nad Ohří 12:05 13:35 15:05 16:35 18:05 19:35 → Cheb (20 min)

| Real trip | Typed |
|---|---|
| 7: 13:10 Cheb → Pomezí nad Ohří 13:35 | MHD Cheb 5 13:05 from Cheb, -5 |
| 8: 13:35 Pomezí nad Ohří → Cheb 13:55 | MHD Cheb 5 13:35 from Pomezí nad Ohří, +0 |
| 9: 14:35 Cheb → Pomezí nad Ohří 15:00 | MHD Cheb 5 14:35 from Cheb, +0 |
| 10: 15:05 Pomezí nad Ohří → Cheb 15:25 | MHD Cheb 5 15:05 from Pomezí nad Ohří, +0 |
| 11: 16:05 Cheb → Pomezí nad Ohří 16:30 | MHD Cheb 5 16:05 from Cheb, +0 |
| 12: 16:35 Pomezí nad Ohří → Cheb 16:55 | MHD Cheb 5 16:35 from Pomezí nad Ohří, +0 |
| 13: 17:05 Cheb → Pomezí nad Ohří 17:25 | MHD Cheb 5 17:35 from Cheb, +30 |
| 14: 17:25 Pomezí nad Ohří → Cheb 17:45 | MHD Cheb 5 18:05 from Pomezí nad Ohří, +40 |
| 15: 19:00 Cheb → Pomezí nad Ohří 19:25 | MHD Cheb 5 19:05 from Cheb, +5 |
| 16: 19:25 Pomezí nad Ohří → Cheb 19:45 | MHD Cheb 5 19:35 from Pomezí nad Ohří, +10 |

Departures no real trip of the line is nearest to: MHD Cheb 5 Pomezí nad Ohří 12:05.

## MHD Cheb 6

7 rounds: every 60, :35 as the real ones from 14:35.

- **MHD Cheb 6** every 60, 1 bus: Cheb 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 → Cheb (30 min)

| Real trip | Typed |
|---|---|
| 15: 12:00 Cheb → Cheb 12:30 | MHD Cheb 6 11:35 from Cheb, -25 |
| 17: 13:00 Cheb → Cheb 13:25 | MHD Cheb 6 12:35 from Cheb, -25 |
| 19: 14:35 Cheb → Cheb 15:05 | MHD Cheb 6 14:35 from Cheb, +0 |
| 21: 15:35 Cheb → Cheb 16:00 | MHD Cheb 6 15:35 from Cheb, +0 |
| 23: 16:35 Cheb → Cheb 17:00 | MHD Cheb 6 16:35 from Cheb, +0 |
| 25: 17:35 Cheb → Cheb 18:00 | MHD Cheb 6 17:35 from Cheb, +0 |
| 27: 19:00 Cheb → Cheb 19:22 | MHD Cheb 6 18:35 from Cheb, -25 |

Departures no real trip of the line is nearest to: MHD Cheb 6 Cheb 13:35, MHD Cheb 6 Cheb 19:35.

## MHD Cheb 7

4 / 4: exact after the review, 1 bus; the real times make one round, the 14:35 and the 15:05 go 5 minutes later. Every 120 left the 13:45 and the 14:15 50 minutes off with the same bus. Out by Dolní Pelhřimov (one real bus), a part of the town with nothing else.

- **MHD Cheb 7** every 480, 1 bus: Cheb 13:45 14:40 16:35 18:35 → Cheb, Hrozňatov (28 min); Cheb, Hrozňatov 14:15 15:10 17:05 19:05 → Cheb (23 min)

| Real trip | Typed |
|---|---|
| 11: 13:45 Cheb → Cheb, Hrozňatov 14:13 | MHD Cheb 7 13:45 from Cheb, +0 |
| 12: 14:15 Cheb, Hrozňatov → Cheb 14:33 | left out |
| 13: 14:35 Cheb → Cheb, Hrozňatov 15:00 | MHD Cheb 7 14:40 from Cheb, +5 |
| 14: 15:05 Cheb, Hrozňatov → Cheb 15:28 | MHD Cheb 7 15:10 from Cheb, Hrozňatov, +5 |
| 15: 16:35 Cheb → Cheb, Hrozňatov 17:00 | MHD Cheb 7 16:35 from Cheb, +0 |
| 16: 17:05 Cheb, Hrozňatov → Cheb 17:28 | MHD Cheb 7 17:05 from Cheb, Hrozňatov, +0 |
| 17: 18:35 Cheb → Cheb, Hrozňatov 19:00 | MHD Cheb 7 18:35 from Cheb, +0 |
| 18: 19:05 Cheb, Hrozňatov → Cheb 19:28 | MHD Cheb 7 19:05 from Cheb, Hrozňatov, +0 |

Departures no real trip of the line is nearest to: MHD Cheb 7 Cheb, Hrozňatov 14:15.

## MHD Cheb 8

15 rounds: every 30, 1 bus, the round of trip 41 with Topolová.

- **MHD Cheb 8** every 30, 1 bus: Cheb 12:05 12:35 13:05 13:35 14:05 14:35 15:05 15:35 16:05 16:35 17:05 17:35 18:05 18:35 19:05 19:35 → Cheb (27 min)

| Real trip | Typed |
|---|---|
| 29: 12:00 Cheb → Cheb 12:22 | MHD Cheb 8 12:05 from Cheb, +5 |
| 31: 12:35 Cheb → Cheb 13:00 | MHD Cheb 8 12:35 from Cheb, +0 |
| 33: 13:00 Cheb → Cheb 13:24 | MHD Cheb 8 13:05 from Cheb, +5 |
| 35: 13:30 Cheb → Cheb 13:55 | MHD Cheb 8 13:35 from Cheb, +5 |
| 37: 14:00 Cheb → Cheb 14:24 | MHD Cheb 8 14:05 from Cheb, +5 |
| 39: 14:35 Cheb → Cheb 15:00 | MHD Cheb 8 14:35 from Cheb, +0 |
| 41: 15:05 Cheb → Cheb 15:32 | MHD Cheb 8 15:05 from Cheb, +0 |
| 43: 15:35 Cheb → Cheb 16:00 | MHD Cheb 8 15:35 from Cheb, +0 |
| 45: 16:00 Cheb → Cheb 16:24 | MHD Cheb 8 16:05 from Cheb, +5 |
| 47: 16:35 Cheb → Cheb 17:00 | MHD Cheb 8 16:35 from Cheb, +0 |
| 49: 17:05 Cheb → Cheb 17:32 | MHD Cheb 8 17:05 from Cheb, +0 |
| 51: 17:45 Cheb → Cheb 18:10 | MHD Cheb 8 17:35 from Cheb, -10 |
| 53: 18:25 Cheb → Cheb 18:50 | MHD Cheb 8 18:35 from Cheb, +10 |
| 55: 19:05 Cheb → Cheb 19:30 | MHD Cheb 8 19:05 from Cheb, +0 |
| 57: 19:45 Cheb → Cheb 20:08 | MHD Cheb 8 19:35 from Cheb, -10 |

Departures no real trip of the line is nearest to: MHD Cheb 8 Cheb 18:05.

## MHD Mariánské Lázně 3

12 rounds: every 40 (12), 1 bus.

- **MHD Mariánské Lázně 3** every 40, 1 bus: ML, Antoníčkův pramen 12:24 13:04 13:44 14:24 15:04 15:44 16:24 17:04 17:44 18:24 19:04 19:44 → ML, Antoníčkův pramen (32 min)

| Real trip | Typed |
|---|---|
| 11: 12:23 ML, Antoníčkův pramen → ML, Antoníčkův pramen 12:55 | MHD Mariánské Lázně 3 12:24 from ML, Antoníčkův pramen, +1 |
| 15: 12:45 ML, Antoníčkův pramen → ML, Antoníčkův pramen 13:17 | MHD Mariánské Lázně 3 13:04 from ML, Antoníčkův pramen, +19 |
| 17: 13:05 ML, Antoníčkův pramen → ML, Antoníčkův pramen 13:37 | MHD Mariánské Lázně 3 13:04 from ML, Antoníčkův pramen, -1 |
| 19: 13:23 ML, Antoníčkův pramen → ML, Antoníčkův pramen 13:55 | MHD Mariánské Lázně 3 13:04 from ML, Antoníčkův pramen, -19 |
| 21: 13:41 ML, Antoníčkův pramen → ML, Antoníčkův pramen 14:13 | MHD Mariánské Lázně 3 13:44 from ML, Antoníčkův pramen, +3 |
| 23: 14:04 ML, Antoníčkův pramen → ML, Antoníčkův pramen 14:36 | MHD Mariánské Lázně 3 13:44 from ML, Antoníčkův pramen, -20 |
| 25: 14:24 ML, Antoníčkův pramen → ML, Antoníčkův pramen 14:56 | MHD Mariánské Lázně 3 14:24 from ML, Antoníčkův pramen, +0 |
| 27: 14:44 ML, Antoníčkův pramen → ML, Antoníčkův pramen 15:16 | MHD Mariánské Lázně 3 14:24 from ML, Antoníčkův pramen, -20 |
| 29: 15:04 ML, Antoníčkův pramen → ML, Antoníčkův pramen 15:36 | MHD Mariánské Lázně 3 15:04 from ML, Antoníčkův pramen, +0 |
| 31: 15:24 ML, Antoníčkův pramen → ML, Antoníčkův pramen 15:56 | MHD Mariánské Lázně 3 15:04 from ML, Antoníčkův pramen, -20 |
| 33: 15:44 ML, Antoníčkův pramen → ML, Antoníčkův pramen 16:16 | MHD Mariánské Lázně 3 15:44 from ML, Antoníčkův pramen, +0 |
| 35: 16:05 ML, Antoníčkův pramen → ML, Dopravní podnik 16:36 | MHD Mariánské Lázně 3 16:24 from ML, Antoníčkův pramen, +19 |

Departures no real trip of the line is nearest to: MHD Mariánské Lázně 3 ML, Antoníčkův pramen 17:04, MHD Mariánské Lázně 3 ML, Antoníčkův pramen 17:44, MHD Mariánské Lázně 3 ML, Antoníčkův pramen 18:24, MHD Mariánské Lázně 3 ML, Antoníčkův pramen 19:04, MHD Mariánské Lázně 3 ML, Antoníčkův pramen 19:44.

## MHD Mariánské Lázně 6

12 rounds (13 with line 16): every 40 (12), 1 bus. Closed by Kolonáda as trip 13.

- **MHD Mariánské Lázně 6** every 40, 1 bus: ML, City service 12:20 13:00 13:40 14:20 15:00 15:40 16:20 17:00 17:40 18:20 19:00 19:40 → ML, City service (34 min)

| Real trip | Typed |
|---|---|
| 55: 12:18 ML, City service → ML, Centrum 12:45 | MHD Mariánské Lázně 6 12:20 from ML, City service, +2 |
| 69: 13:02 ML, City service → ML, Centrum 13:24 | MHD Mariánské Lázně 6 13:00 from ML, City service, -2 |
| 77: 13:36 ML, City service → ML, Centrum 14:03 | MHD Mariánské Lázně 6 13:40 from ML, City service, +4 |
| 81: 14:20 ML, City service → ML, Centrum 14:42 | MHD Mariánské Lázně 6 14:20 from ML, City service, +0 |
| 89: 14:55 ML, City service → ML, Centrum 15:22 | MHD Mariánské Lázně 6 15:00 from ML, City service, +5 |
| 59: 15:32 ML, City service → ML, Centrum 15:54 | MHD Mariánské Lázně 6 15:40 from ML, City service, +8 |
| 63: 16:00 ML, City service → ML, Centrum 16:27 | MHD Mariánské Lázně 6 15:40 from ML, City service, -20 |
| 67: 16:42 ML, City service → ML, Centrum 17:04 | MHD Mariánské Lázně 6 17:00 from ML, City service, +18 |
| 101: 17:15 ML, City service → ML, Centrum 17:42 | MHD Mariánské Lázně 6 17:00 from ML, City service, -15 |
| 109: 17:49 ML, City service → ML, Centrum 18:11 | MHD Mariánské Lázně 6 17:40 from ML, City service, -9 |
| 113: 18:15 ML, City service → ML, Centrum 18:42 | MHD Mariánské Lázně 6 18:20 from ML, City service, +5 |
| 117: 18:50 ML, City service → ML, Centrum 19:12 | MHD Mariánské Lázně 6 19:00 from ML, City service, +10 |

Departures no real trip of the line is nearest to: MHD Mariánské Lázně 6 ML, City service 16:20, MHD Mariánské Lázně 6 ML, City service 19:40.

## MHD Mariánské Lázně 7

24: every 20, 43 minutes, 3 buses.

- **MHD Mariánské Lázně 7** every 20, 3 buses: ML, Antoníčkův pramen 12:08 12:28 12:48 13:08 13:28 13:48 14:08 14:28 14:48 15:08 15:28 15:48 16:08 16:28 16:48 17:08 17:28 17:48 18:08 18:28 18:48 19:08 19:28 19:48 → ML, Antoníčkův pramen (43 min)

| Real trip | Typed |
|---|---|
| 117: 12:07 ML, Antoníčkův pramen → ML, Antoníčkův pramen 12:50 | MHD Mariánské Lázně 7 12:08 from ML, Antoníčkův pramen, +1 |
| 121: 12:29 ML, Antoníčkův pramen → ML, Antoníčkův pramen 13:12 | MHD Mariánské Lázně 7 12:28 from ML, Antoníčkův pramen, -1 |
| 127: 12:51 ML, Antoníčkův pramen → ML, Antoníčkův pramen 13:34 | MHD Mariánské Lázně 7 12:48 from ML, Antoníčkův pramen, -3 |
| 137: 13:13 ML, Antoníčkův pramen → ML, Antoníčkův pramen 13:56 | MHD Mariánské Lázně 7 13:08 from ML, Antoníčkův pramen, -5 |
| 133: 13:16 ML, Nádraží → ML, Antoníčkův pramen 13:49 | MHD Mariánské Lázně 7 13:08 from ML, Antoníčkův pramen, +2 |
| 139: 13:26 ML, Antoníčkův pramen → ML, Antoníčkův pramen 14:09 | MHD Mariánské Lázně 7 13:28 from ML, Antoníčkův pramen, +2 |
| 145: 13:47 ML, Antoníčkův pramen → ML, Antoníčkův pramen 14:30 | MHD Mariánské Lázně 7 13:48 from ML, Antoníčkův pramen, +1 |
| 149: 14:09 ML, Antoníčkův pramen → ML, Antoníčkův pramen 14:52 | MHD Mariánské Lázně 7 14:08 from ML, Antoníčkův pramen, -1 |
| 153: 14:29 ML, Antoníčkův pramen → ML, Antoníčkův pramen 15:12 | MHD Mariánské Lázně 7 14:28 from ML, Antoníčkův pramen, -1 |
| 163: 14:50 ML, Antoníčkův pramen → ML, Antoníčkův pramen 15:33 | MHD Mariánské Lázně 7 14:48 from ML, Antoníčkův pramen, -2 |
| 167: 15:09 ML, Antoníčkův pramen → ML, Antoníčkův pramen 15:52 | MHD Mariánské Lázně 7 15:08 from ML, Antoníčkův pramen, -1 |
| 171: 15:26 ML, Antoníčkův pramen → ML, Antoníčkův pramen 16:12 | MHD Mariánské Lázně 7 15:28 from ML, Antoníčkův pramen, +2 |
| 175: 15:49 ML, Antoníčkův pramen → ML, Antoníčkův pramen 16:35 | MHD Mariánské Lázně 7 15:48 from ML, Antoníčkův pramen, -1 |
| 177: 16:10 ML, Antoníčkův pramen → ML, Dopravní podnik 16:52 | MHD Mariánské Lázně 7 16:08 from ML, Antoníčkův pramen, -2 |
| 183: 16:28 ML, Antoníčkův pramen → ML, Antoníčkův pramen 17:14 | MHD Mariánské Lázně 7 16:28 from ML, Antoníčkův pramen, +0 |
| 187: 16:48 ML, Antoníčkův pramen → ML, Antoníčkův pramen 17:31 | MHD Mariánské Lázně 7 16:48 from ML, Antoníčkův pramen, +0 |
| 189: 17:05 ML, Antoníčkův pramen → ML, Antoníčkův pramen 17:51 | MHD Mariánské Lázně 7 17:08 from ML, Antoníčkův pramen, +3 |
| 195: 17:24 ML, Antoníčkův pramen → ML, Antoníčkův pramen 18:10 | MHD Mariánské Lázně 7 17:28 from ML, Antoníčkův pramen, +4 |
| 199: 17:47 ML, Antoníčkův pramen → ML, Dopravní podnik 18:29 | MHD Mariánské Lázně 7 17:48 from ML, Antoníčkův pramen, +1 |
| 205: 18:05 ML, Antoníčkův pramen → ML, Antoníčkův pramen 18:51 | MHD Mariánské Lázně 7 18:08 from ML, Antoníčkův pramen, +3 |
| 207: 18:36 ML, Antoníčkův pramen → ML, Antoníčkův pramen 19:22 | MHD Mariánské Lázně 7 18:28 from ML, Antoníčkův pramen, -8 |
| 215: 19:08 ML, Antoníčkův pramen → ML, Antoníčkův pramen 19:51 | MHD Mariánské Lázně 7 19:08 from ML, Antoníčkův pramen, +0 |
| 211: 19:23 ML, City service → ML, Dopravní podnik 19:43 | MHD Mariánské Lázně 7 18:48 from ML, Antoníčkův pramen, -10 |
| 217: 19:45 ML, Antoníčkův pramen → ML, Antoníčkův pramen 20:25 | MHD Mariánské Lázně 7 19:48 from ML, Antoníčkův pramen, +3 |

Departures no real trip of the line is nearest to: MHD Mariánské Lázně 7 ML, Antoníčkův pramen 19:28.

## MHD Mariánské Lázně 10

4 rounds: every 80, :15 between line 13; the real ones are 72 minutes apart.

- **MHD Mariánské Lázně 10** every 80, 1 bus: ML, Hamrníky 12:55 14:15 15:35 16:55 18:15 19:35 → ML, Hamrníky (48 min)

| Real trip | Typed |
|---|---|
| 9: 13:06 ML, Hamrníky → ML, Hamrníky 13:50 | MHD Mariánské Lázně 10 12:55 from ML, Hamrníky, -11 |
| 15: 14:18 ML, Hamrníky → ML, Hamrníky 15:06 | MHD Mariánské Lázně 10 14:15 from ML, Hamrníky, -3 |
| 17: 15:31 ML, Hamrníky → ML, Hamrníky 16:15 | MHD Mariánské Lázně 10 15:35 from ML, Hamrníky, +4 |
| 21: 16:40 ML, Hamrníky → ML, Hamrníky 17:28 | MHD Mariánské Lázně 10 16:55 from ML, Hamrníky, +15 |

Departures no real trip of the line is nearest to: MHD Mariánské Lázně 10 ML, Hamrníky 18:15, MHD Mariánské Lázně 10 ML, Hamrníky 19:35.

## MHD Mariánské Lázně 13

Krakonoš 4 / 4, Centrum 6 / 6: every 80 (6), 1 bus.

- **MHD Mariánské Lázně 13** every 80, 1 bus: ML, Hamrníky 12:30 13:50 15:10 16:30 17:50 19:10 → ML, Krakonoš (22 min); ML, Krakonoš 12:57 14:17 15:37 16:57 18:17 19:37 → ML, Hamrníky (23 min)

| Real trip | Typed |
|---|---|
| 51: 12:05 ML, Hamrníky → ML, Krakonoš 12:27 | MHD Mariánské Lázně 13 12:30 from ML, Hamrníky, +25 |
| 34: 12:33 ML, Krakonoš → ML, Hamrníky 12:56 | MHD Mariánské Lázně 13 12:57 from ML, Krakonoš, +24 |
| 55: 13:51 ML, Hamrníky → ML, Krakonoš 14:13 | MHD Mariánské Lázně 13 13:50 from ML, Hamrníky, -1 |
| 40: 14:19 ML, Krakonoš → ML, Hamrníky 14:42 | MHD Mariánské Lázně 13 14:17 from ML, Krakonoš, -2 |
| 59: 14:48 ML, Hamrníky → ML, Centrum 15:02 | MHD Mariánské Lázně 13 15:10 from ML, Hamrníky, +22 |
| 44: 15:13 ML, City service → ML, Hamrníky 15:28 | MHD Mariánské Lázně 13 15:37 from ML, Krakonoš, +32 |
| 65: 15:20 ML, Hamrníky → ML, Krakonoš 15:42 | MHD Mariánské Lázně 13 15:10 from ML, Hamrníky, -10 |
| 48: 16:02 ML, Krakonoš → Drmoul, nám. 16:29 | MHD Mariánské Lázně 13 15:37 from ML, Krakonoš, -25, ends on the way |
| 67: 16:35 Drmoul, nám. → ML, Hamrníky, Sádky 16:41 | left out |
| 71: 17:47 ML, Hamrníky → ML, Krakonoš 18:09 | MHD Mariánské Lázně 13 17:50 from ML, Hamrníky, +3 |
| 54: 18:12 ML, Krakonoš → ML, Hamrníky 18:33 | MHD Mariánské Lázně 13 18:17 from ML, Krakonoš, +5 |
| 79: 18:48 ML, Hamrníky → ML, Centrum 19:02 | MHD Mariánské Lázně 13 19:10 from ML, Hamrníky, +22 |
| 58: 19:46 ML, City service → ML, Hamrníky 19:59 | MHD Mariánské Lázně 13 19:37 from ML, Krakonoš, -1 |

Departures no real trip of the line is nearest to: MHD Mariánské Lázně 13 ML, Hamrníky 16:30, MHD Mariánské Lázně 13 ML, Krakonoš 16:57.

## Lines without a card

- **440**: 411440: two morning trips, on this day only Sokolov – Karlovy Vary; every stop is on a line of Karlovarsko or Sokolovsko (places_check with their drafts of 28 Dec, 12:00). Trips of the day: 5 6:45 Sokolov, Terminál → Karlovy Vary, terminál 7:18, 4 7:46 Karlovy Vary, terminál → Sokolov, Terminál 8:31.
- **MHD Aš 2**: Two afternoon trips, all their stops on 105 since it runs by Střelnice. Trips of the day: 1 5:55 Aš, žst → Aš, sídliště 6:09, 3 6:25 Aš, žst → Aš, kino 6:45, 2 12:55 Aš, kino → Aš, Střelnice 13:06, 4 16:52 Aš, kino → Aš, Střelnice 17:04.
- **MHD Mariánské Lázně 14**: Morning school trips. Trips of the day: 1 7:23 ML, Hamrníky → ML, Ruský kostel 7:42, 5 7:32 ML, Antoníčkův pramen → ML, Ruský kostel 7:45.
- **MHD Mariánské Lázně 16**: The evening form of line 6. Trips of the day: 21 19:10 ML, City service → ML, Centrum 19:35, 25 20:40 ML, City service → ML, Centrum 21:01, 29 21:55 ML, City service → ML, Centrum 22:16.
- **MHD Mariánské Lázně 114**: One trip. Trips of the day: 3 14:05 ML, Úšovice, škola → ML, Hamrníky 14:11.
- **MHD Mariánské Lázně 214**: One morning trip. Trips of the day: 1 7:20 ML, City service → ML, Ruský kostel 7:41.

## Run-ons

`through-links.tsv`: one marked run-on of this page has its second trip between 12:00 and 20:00, 104/104 (Hranice 13:35 – Aš 14:01) + 103/22 (Aš 14:05 – Cheb). Dropped: it links once; both lines run every 90 on two roads, a joined line would be an every-480 line beside them with a bus of its own, and 104 runs Hranice – Cheb itself. The sentence is on both cards. 107/2 + 111/101 (5:42) and 113/1 + 111/102 (4:55) are morning links.

Changes of number without a mark: 406 → 407 → 406 at Teplá is typed on one line (saves a bus). Kept apart: 1 and 6 in Cheb (above); 10 and 13 at Hamrníky (13:50 / 13:51), 111 and 113, 115 and 116 at Mariánské Lázně; lines 1, 2 and 3 in Aš.

## Checks

- `authoring/check_design.py`: no text, row, value, road or run fault; every line runs six days with its buses and the slowest real running time near each departure. TURN: trolleybus 7 needs 43 minutes, 3 more than two intervals, so it has 3 buses (really up to 4). TWICE: town lines 3 and 7 share half of their stops (two real lines on one road); 13:25 of Cheb 3 is the shift bus, 3 minutes before it passes the hourly one. MADE UP: ways back without a real bus (named on the cards), rows on two roads joined, trips that start elsewhere.
- `registers/KVK/settle_check.py --min 2` with karlovarsko, sokolovsko and tachovsko: no row of this page. With `--min 1`: Dolní Lomany 10 → 9 (the 19:35 goes to the station here), single trips to and from the school in Úšovice, Trstěnice – Velká Hleďsebe: each has its sentence on the card or under To check.
- `far_check.py`: 107/51 (Plesná 14:15 – Luby), 112/5 and /101 (by Lázně Kynžvart), 114/28, 416007/12 (Hrozňatov – Podhrad): named on the cards. 107/77 (19:50 to Luby, 48 minutes) is under To check.
- `places_check.py`: every settlement has a typed stop; four stops of served places have none (Aš, Palackého; Aš, Mokřiny, domky; Škola Jih; Vojtanov, tržnice).
- `fast_check.py`: 107/38, /64 and /77, one each; 107/52 and /64 are named. `village_check`: 0 thin. `share_check`: 0 rows. `thin_both`: roads that another line of the page takes (103 by Pata = 104, 416008 by plynárna = 106 and 107) or a stop beside (Kaufland, named on card 7).
- `spacing_check`, `double_check` with the three neighbours: lines 2 and 3 in Cheb pass křižovatka 2 to 3 minutes apart towards Vrázova (three stops together); 106 and 107 Luby once (18:35 / 18:38). By hand (typed against real minutes both ways): Cheb – Františkovy Lázně, Aš, Hranice, Doubrava, Skalná, Plesná, Lázně Kynžvart, Stará Voda, Dolní Žandov, Drmoul, Kynšperk, Mnichov, Skalka: the mean wait is nowhere more than 1 minute longer than really. Mean waits per village and big place (own script), 484 pairs: shorter than really or equal on 464, longer by more than 3 minutes only from Trstěnice to Velká Hleďsebe (one real bus, 14:35).
- `oneway_check`: town stops, the Okružní side of Aš (reverse rounds of 105) and the runs named above. ROAD: two stop pairs of 111 (Malá Šitboř – rozcestí – Manský Dvůr) are real only the other way round; they are listed in check_design.py.
- `audit-step4`: the interval rows fail by design (bent minutes). `audit-branch`: nothing but trips that go on beyond a point. `audit-path`: 112 at 12:10 (by Lázně Kynžvart), 113 at 16:20 (by the castle), 114 at 14:37 (by Velká Hleďsebe), MHD Cheb 7 at 14:15 (by Podhrad). `audit-passing`: the trips listed are those bent to the intervals.

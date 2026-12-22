# Method check, Zábřežsko · Mohelnicko, 22 Dec 2026

Timetable: CIS JŘ export of 11 Dec 2026, service day Tue 15 Dec 2026. Real trips: every trip that leaves its first stop 12:00-20:00. Typed: the slots in the same eight hours. "Now" is the slot nearest to the trip on the road they share (minutes later +, earlier -). The draft of 12 Dec is in `_snapshots/olk-2026-12-22/zabrezsko`; its method check is `method-check-2026-12-12.md`.

## Totals

| | Draft, 31 lines | Draft with MHD Zábřeh (it was on Šumpersko · Jesenicko) | Now, 33 lines |
|---|---|---|---|
| Simutrans lines | 39 | 41 | 49 |
| Rows | 125 | 134 | 114 |
| Typed values | 163 | 171 | 156 |
| Buses | 49 | 51 | 58 |

The real afternoon needs 74 buses with every line on its own and 49 with all buses shared (trips 12:00-20:00, a new trip from the same stop, or 5 minutes later from another stop of the town).

## Line by line

### 246 – 930246, 932246, 933246

Read at Šumperk, Zábřeh and Mohelnice. Šumperk → Zábřeh 18 / 15 real, beyond Zábřeh 11 / 11, Loštice 6 / 5. The real minutes are :10 and :40 with extras at :25 and :55 (13:25-15:25): two hourly lines and one peak bus. The :10 line runs to Mohelnice (the real 14:10, 15:10 and 17:10 do) and has 3 buses. Beyond Zábřeh that is 16 for 11 real ones; three exact trips to Mohelnice and the rest to Zábřeh would take 3 buses too. Every 120 to Mohelnice and every 120 to Zábřeh would do with 2, but only with 2-minute turns and Mohelnice at :09, 18 to 42 minutes from the real 12:51, 13:41 and 15:51 and 14 minutes before the Loštice line. Loštice :15 instead of :13 puts SIEMENS on :25, the end of the shift, so the shift bus Šumperk 13:25 / SIEMENS 14:25 needs no line. The way in by kino and SIEMENS is that of the 12:40 and 16:40, the way back that of the 18:12.

Buses 5 → 7. **246** every 60, 3 buses: Šumperk, AS 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 → Loštice, nám. (72 min); Loštice, nám. 12:15 13:15 14:15 15:15 16:15 17:15 18:15 19:15 → Šumperk, AS (68 min). **246 Mohelnice** every 60, 3 buses: Šumperk, AS 12:10 13:10 14:10 15:10 16:10 17:10 18:10 19:10 → Mohelnice, AS (57 min); Mohelnice, AS 12:51 13:51 14:51 15:51 16:51 17:51 18:51 19:51 → Šumperk, AS (59 min). **246 Zábřeh** every 480, 1 bus: Šumperk, AS 13:55 14:55 → Zábřeh, poliklinika (28 min); Zábřeh, poliklinika 14:25 15:35 → Šumperk, AS (25 min).

| Real trip | Now |
|---|---|
| 12:20 Zábřeh, AS → Šumperk, AS 12:50 | 246 Mohelnice: Mohelnice, AS 11:51, +0 |
| 12:21 Mohelnice, AS → Šumperk, AS 13:20 | 246: Loštice, nám. 12:15, +2 |
| 12:36 Mohelnice, AS → Zvole 12:50 | 246: Loštice, nám. 12:15, -13 |
| 12:40 Šumperk, AS → Loštice, nám. 13:57 | 246: Šumperk, AS 12:40, +0 |
| 12:51 Mohelnice, AS → Šumperk, AS 13:50 | 246 Mohelnice: Mohelnice, AS 12:51, +0 |
| 12:55 Zvole → Mohelnice, AS 13:07 | 246 Mohelnice: Šumperk, AS 12:10, +0 |
| 13:10 Šumperk, AS → Zábřeh, AS 13:40 | 246 Mohelnice: Šumperk, AS 13:10, +0 |
| 13:18 Zábřeh, Olomoucká → Šumperk, AS 13:58 | 246 Mohelnice: Mohelnice, AS 12:51, -5 |
| 13:25 Šumperk, AS → Mohelnice, SIEMENS AS 14:23 | 246: Šumperk, AS 13:40, +15 |
| 13:26 Mohelnice, AS → Zábřeh, žst 13:50 | 246: Loštice, nám. 13:15, -3 |
| 13:41 Mohelnice, AS → Šumperk, AS 14:40 | 246 Mohelnice: Mohelnice, AS 13:51, +10 |
| 13:55 Šumperk, AS → Zábřeh, poliklinika 14:23 | 246 Zábřeh: Šumperk, AS 13:55, +0 |
| 14:10 Šumperk, AS → Loštice, nám. 15:22 | 246 Mohelnice: Šumperk, AS 14:10, +0, ends on the way |
| 14:12 Loštice, nám. → Šumperk, AS 15:20 | 246: Loštice, nám. 14:15, +3 |
| 14:25 Zábřeh, poliklinika → Šumperk, AS 14:50 | 246 Mohelnice: Mohelnice, AS 13:51, +0 |
| 14:25 Šumperk, AS → Zábřeh, AS 14:55 | 246: Šumperk, AS 14:40, +15 |
| 14:25 Mohelnice, SIEMENS AS → Šumperk, AS 15:20 | 246: Loštice, nám. 14:15, +1 |
| 14:40 Šumperk, AS → Loštice, nám. 15:52 | 246: Šumperk, AS 14:40, +0 |
| 14:55 Šumperk, AS → Zábřeh, AS 15:25 | 246 Zábřeh: Šumperk, AS 14:55, +0, ends on the way |
| 15:10 Šumperk, AS → Mohelnice, AS 16:07 | 246 Mohelnice: Šumperk, AS 15:10, +0 |
| 15:25 Šumperk, AS → Zábřeh, poliklinika 15:52 | 246: Šumperk, AS 15:40, +15 |
| 15:30 Zábřeh, AS → Šumperk, AS 16:00 | 246 Zábřeh: Zábřeh, poliklinika 15:35, +0 |
| 15:40 Šumperk, AS → Loštice, nám. 16:46 | 246: Šumperk, AS 15:40, +0 |
| 15:43 Loštice, nám. → Šumperk, AS 16:50 | 246 Mohelnice: Mohelnice, AS 15:51, +0 |
| 15:52 Zábřeh, poliklinika → Šumperk, AS 16:08 | 246: Loštice, nám. 15:15, +7 |
| 16:10 Šumperk, AS → Zábřeh, žst 16:45 | 246 Mohelnice: Šumperk, AS 16:10, +0 |
| 16:13 Loštice, nám. → Šumperk, AS 17:20 | 246: Loštice, nám. 16:15, +2 |
| 16:40 Šumperk, AS → Loštice, nám. 17:52 | 246: Šumperk, AS 16:40, +0 |
| 17:10 Šumperk, AS → Lukavice, Vlachov 17:58 | 246 Mohelnice: Šumperk, AS 17:10, +0 |
| 17:13 Loštice, nám. → Šumperk, AS 18:20 | 246: Loštice, nám. 17:15, +2 |
| 17:20 Zábřeh, AS → Šumperk, AS 17:50 | 246 Mohelnice: Mohelnice, AS 16:51, +0 |
| 17:40 Šumperk, AS → Mohelnice, AS 18:37 | 246: Šumperk, AS 17:40, +0 |
| 18:10 Šumperk, AS → Zábřeh, AS 18:39 | 246 Mohelnice: Šumperk, AS 18:10, +0 |
| 18:12 Loštice, nám. → Šumperk, AS 19:20 | 246: Loštice, nám. 18:15, +3 |
| 18:40 Šumperk, AS → Zábřeh, Olomoucká 19:17 | 246: Šumperk, AS 18:40, +0 |
| 19:40 Šumperk, AS → Loštice, nám. 20:45 | 246: Šumperk, AS 19:40, +0 |

Slots no real trip of the line is nearest to: 246 Loštice, nám. 19:15, 246 Mohelnice Mohelnice, AS 14:51, 246 Mohelnice Mohelnice, AS 17:51, 246 Mohelnice Mohelnice, AS 18:51, 246 Mohelnice Mohelnice, AS 19:51, 246 Mohelnice Šumperk, AS 19:10, 246 Zábřeh Zábřeh, poliklinika 14:25.

### 207 – 930207, 932207

Five each way at uneven minutes. Every 90 gives five too but lies 14 minutes off on average, every 80 (six) 8 minutes, both 2 buses. The spur to Postřelmov, železniční stanice (lihovar has no other bus): see Joins.

Buses 3 → 3. **207** every 80, 2 buses: Šumperk, AS 12:00 13:20 14:40 16:00 17:20 18:40 → Zábřeh, žst (41 min); Zábřeh, žst 12:58 14:18 15:38 16:58 18:18 19:38 → Šumperk, AS (42 min). **207 Postřelmov** every 480, 1 bus: Šumperk, AS 14:15 → Postřelmov, žst (26 min); Postřelmov, žst 14:43 → Šumperk, AS (27 min).

| Real trip | Now |
|---|---|
| 12:58 Zábřeh, žst → Šumperk, AS 13:40 | 207: Zábřeh, žst 12:58, +0 |
| 13:58 Zábřeh, žst → Šumperk, AS 14:40 | 207: Zábřeh, žst 14:18, +20 |
| 14:35 Chromeč, náves → Postřelmov, žst 14:41 | 207 Postřelmov: Šumperk, AS 14:15, +0 |
| 14:43 Postřelmov, žst → Šumperk, AS 15:10 | 207 Postřelmov: Postřelmov, žst 14:43, +0 |
| 14:50 Šumperk, AS → Zábřeh, žst 15:31 | 207: Šumperk, AS 14:40, -10 |
| 15:38 Zábřeh, žst → Šumperk, AS 16:20 | 207: Zábřeh, žst 15:38, +0 |
| 15:40 Šumperk, AS → Zábřeh, žst 16:21 | 207: Šumperk, AS 16:00, +20 |
| 16:05 Šumperk, AS → Zábřeh, AS 16:40 | 207: Šumperk, AS 16:00, -5 |
| 17:08 Zábřeh, žst → Šumperk, AS 17:50 | 207: Zábřeh, žst 16:58, -10 |
| 17:20 Šumperk, AS → Zábřeh, žst 18:01 | 207: Šumperk, AS 17:20, +0 |
| 18:30 Šumperk, AS → Zábřeh, žst 19:11 | 207: Šumperk, AS 18:40, +10 |
| 19:38 Zábřeh, žst → Šumperk, AS 20:20 | 207: Zábřeh, žst 19:38, +0 |

Slots no real trip of the line is nearest to: 207 Zábřeh, žst 18:18, 207 Šumperk, AS 12:00, 207 Šumperk, AS 13:20.

### 212 – 930212

Šumperk – Brníčko 5 / 6, from Zábřeh 3, the round Brníčko 12:35 – Hrabišín – Benkov – Brníčko 13:29: every trip but the 18:00 from Leština at its own minute, on three lines with 3 buses. 212: three exact rounds to Brníčko. 212 Benkov: the 18:30, the round and the 14:54, four rows; from Brníčko the round goes on to Zábřeh for the 13:24 from Dlouhomilov (real 13:53 at the station, here 13:57). 212 Zábřeh: 13:46 and 18:27 back, 15:05 out; its second way out is the real 11:35, which repeats at 19:35 (the 18:27 comes in at 19:30). Another time without a real bus, 12:48, would leave 18 minutes after the 12:30.

Buses 2 → 3. **212** every 480, 1 bus: Šumperk, AS 12:30 14:05 16:30 → Brníčko, rozc. (27 min); Brníčko, rozc. 13:10 14:35 17:05 → Šumperk, AS (30 min). **212 Zábřeh** every 480, 1 bus: Šumperk, AS 15:05 19:35 → Zábřeh, žst (55 min); Zábřeh, žst 13:46 18:27 → Šumperk, AS (63 min). **212 Benkov** every 480, 1 bus: Šumperk, AS 18:30 → Brníčko, rozc. (27 min); Brníčko, rozc. 12:35 → Hrabišín, náves (13 min); Hrabišín, náves 13:00 → Zábřeh, žst (57 min); Zábřeh, žst 14:54 → Šumperk, AS (71 min).

| Real trip | Now |
|---|---|
| 12:30 Šumperk, AS → Brníčko, rozc. 12:57 | 212: Šumperk, AS 12:30, +0 |
| 12:35 Brníčko, rozc. → Hrabišín, náves 12:48 | 212 Benkov: Brníčko, rozc. 12:35, +0 |
| 13:00 Hrabišín, náves → Brníčko, rozc. 13:29 | 212 Benkov: Hrabišín, náves 13:00, +0 |
| 13:10 Brníčko, rozc. → Šumperk, AS 13:35 | 212: Brníčko, rozc. 13:10, +0 |
| 13:24 Dlouhomilov, u Langrů → Zábřeh, žst 13:53 | 212 Benkov: Hrabišín, náves 13:00, -15 |
| 13:52 Zábřeh, AS → Šumperk, AS 14:45 | 212 Zábřeh: Zábřeh, žst 13:46, -1 |
| 14:05 Šumperk, AS → Brníčko, rozc. 14:29 | 212: Šumperk, AS 14:05, +0 |
| 14:35 Brníčko, rozc. → Šumperk, AS 14:57 | 212: Brníčko, rozc. 14:35, +0 |
| 14:54 Zábřeh, žst → Šumperk, AS 16:05 | 212 Benkov: Zábřeh, žst 14:54, +0 |
| 15:05 Šumperk, AS → Zábřeh, Olomoucká 16:02 | 212 Zábřeh: Šumperk, AS 15:05, +0, ends on the way |
| 16:30 Šumperk, AS → Brníčko, rozc. 16:57 | 212: Šumperk, AS 16:30, +0 |
| 17:05 Brníčko, rozc. → Šumperk, AS 17:35 | 212: Brníčko, rozc. 17:05, +0 |
| 18:00 Leština, obecní úřad → Zábřeh, žst 18:10 | left off |
| 18:27 Zábřeh, žst → Šumperk, AS 19:30 | 212 Zábřeh: Zábřeh, žst 18:27, +0 |
| 18:30 Šumperk, AS → Brníčko, rozc. 18:57 | 212 Benkov: Šumperk, AS 18:30, +0 |

Slots no real trip of the line is nearest to: 212 Zábřeh Šumperk, AS 19:35.

### 280 – 930280, 932280, 933280

Two each way, exact; the 14:20 moved by 17 minutes saves a bus.

Buses 2 → 1. **280** every 480, 1 bus: Šumperk, AS 13:13 14:37 → Zábřeh, žst (32 min); Zábřeh, žst 13:51 16:49 → Šumperk, AS (44 min).

| Real trip | Now |
|---|---|
| 13:13 Šumperk, AS → Zábřeh, AS 13:49 | 280: Šumperk, AS 13:13, +0, ends on the way |
| 13:51 Zábřeh, žst → Šumperk, AS 14:33 | 280: Zábřeh, žst 13:51, +0 |
| 14:20 Šumperk, AS → Zábřeh, žst 14:52 | 280: Šumperk, AS 14:37, +17 |
| 16:47 Zábřeh, Olomoucká → Šumperk, AS 17:33 | 280: Zábřeh, žst 16:49, +0 |

### 279 – 930279

One each way 12:00-20:00 (the draft typed the 11:30, outside it, and left the 15:05 off). Exact.

Buses 1 → 1. **279** every 480, 1 bus: Šumperk, AS 15:05 → Cotkytle, obecní úřad (67 min); Cotkytle, obecní úřad 12:50 → Šumperk, AS (62 min).

| Real trip | Now |
|---|---|
| 12:50 Cotkytle, obecní úřad → Šumperk, AS 13:52 | 279: Cotkytle, obecní úřad 12:50, +0 |
| 15:05 Šumperk, AS → Cotkytle, obecní úřad 16:12 | 279: Šumperk, AS 15:05, +0 |

### 275 – 932275

4 / 5 of its own and the 12:10 of 272 to Klopina: every 90. Offsets: 12:50 (at SIEMENS 13:45, before the shift, 2 minutes after the real one) keeps 5 minutes from 271 Úsov at 18:45; 14:27 (at SIEMENS 14:32) is real. 2 buses either way.

Buses 2 → 2. **275** every 90, 2 buses: Zábřeh, AS 12:50 14:20 15:50 17:20 18:50 → Mohelnice, AS (61 min); Mohelnice, AS 12:57 14:27 15:57 17:27 18:57 → Zábřeh, AS (58 min).

| Real trip | Now |
|---|---|
| 12:15 Mohelnice, AS → Úsov, nám. 12:35 | 275: Mohelnice, AS 12:57, +42 |
| 12:45 Zábřeh, AS → Mohelnice, AS 13:49 | 275: Zábřeh, AS 12:50, +5 |
| 12:55 Úsov, nám. → Zábřeh, AS 13:33 | 275: Mohelnice, AS 12:57, +22 |
| 14:25 Mohelnice, AS → Zábřeh, AS 15:25 | 275: Mohelnice, AS 14:27, +2 |
| 14:31 Dubicko, škola → Zábřeh, AS 14:52 | 289 + 275: Dubicko, škola 14:31, +0 |
| 14:45 Zábřeh, AS → Mohelnice, AS 15:54 | 275: Zábřeh, AS 14:20, -25 |
| 16:00 Zábřeh, AS → Mohelnice, AS 17:00 | 275: Zábřeh, AS 15:50, -10 |
| 16:10 Mohelnice, AS → Zábřeh, AS 17:05 | 275: Mohelnice, AS 15:57, -13 |
| 17:45 Zábřeh, AS → Úsov, nám. 18:27 | 275: Zábřeh, AS 17:20, -25 |
| 18:15 Mohelnice, AS → Zábřeh, AS 19:13 | 275: Mohelnice, AS 18:57, +42 |

Slots no real trip of the line is nearest to: 275 Mohelnice, AS 17:27, 275 Zábřeh, AS 18:50.

### 271 – 932271

Every 120 to Kamenná stands for the 15:10, the round to Leština and 289's two rounds on the same road; 271 Úsov has the two real long trips. Together 5 / 5, as really; Zábřeh – Leština 11 / 11. The mean wait there is 32 minutes for 26: the evening buses leave at 18:45, 18:50 and 19:10.

Buses 1 → 2. **271** every 120, 1 bus: Zábřeh, AS 13:10 15:10 17:10 19:10 → Kamenná, ŽD (48 min); Kamenná, ŽD 12:20 14:20 16:20 18:20 → Zábřeh, AS (45 min). **271 Úsov** every 480, 1 bus: Zábřeh, AS 18:45 → Úsov, nám. (60 min); Úsov, nám. 12:36 → Zábřeh, AS (58 min).

| Real trip | Now |
|---|---|
| 12:36 Úsov, nám. → Zábřeh, AS 13:34 | 271 Úsov: Úsov, nám. 12:36, +0 |
| 14:59 Zábřeh, NH → Kamenná, ŽD 15:58 | 271: Zábřeh, AS 15:10, +0 |
| 16:05 Kamenná, ŽD → Zábřeh, AS 16:50 | 271: Kamenná, ŽD 16:20, +15 |
| 16:45 Zábřeh, AS → Leština, obecní úřad 16:58 | 271: Zábřeh, AS 17:10, +25 |
| 17:05 Leština, obecní úřad → Zábřeh, AS 17:22 | 271: Kamenná, ŽD 16:20, -13 |
| 18:45 Zábřeh, AS → Úsov, nám. 19:45 | 271 Úsov: Zábřeh, AS 18:45, +0 |

Slots no real trip of the line is nearest to: 271 Kamenná, ŽD 12:20, 271 Kamenná, ŽD 14:20, 271 Kamenná, ŽD 18:20, 271 Zábřeh, AS 13:10, 271 Zábřeh, AS 19:10.

### 272 – 932272

All real trips but the 12:10 (road of 275). Uničov – Rohle has a time at Klopina, 15:40 and 18:59, where the real 14:55 stands from 15:27 to 15:40; the same bus goes on, so Veleboř, Kamenná and Rohle keep their direct bus from Uničov. From Klopina it takes the road of the 18:35, which also calls at Kamenná, ŽD (19:10). The other bus: one round trip to Kamenná and two rounds back to Klopina, four rows, 1 bus.

Buses 2 → 2. **272 Uničov** every 480, 1 bus: Rohle, střední zastávka 13:05 16:20 → Uničov, UNEX (50 min); Uničov, UNEX 14:55 18:25 → Klopina, restaurace (34 min); Klopina, restaurace 15:40 18:59 → Rohle, střední zastávka (15 min). **272 Kamenná** every 480, 1 bus: Klopina, restaurace 13:15 → Kamenná, ŽD (36 min); Kamenná, ŽD 14:10 → Klopina, restaurace (38 min); Klopina, restaurace 15:10 → Klopina, restaurace (38 min); Klopina, restaurace 16:40 → Klopina, restaurace (38 min).

| Real trip | Now |
|---|---|
| 12:10 Zábřeh, AS → Klopina, restaurace 12:39 | left off |
| 13:05 Rohle, střední zastávka → Uničov, UNEX 13:55 | 272 Uničov: Rohle, střední zastávka 13:05, +0 |
| 13:15 Klopina, restaurace → Troubelice, u kaple 13:24 | 272 Kamenná: Klopina, restaurace 13:15, +0 |
| 13:25 Troubelice, u kaple → Kamenná, ŽD 13:52 | 272 Kamenná: Klopina, restaurace 13:15, +0 |
| 14:10 Kamenná, ŽD → Troubelice, u Kropáčů 14:39 | 272 Kamenná: Kamenná, ŽD 14:10, +0 |
| 14:40 Troubelice, u Kropáčů → Klopina, restaurace 14:49 | 272 Kamenná: Kamenná, ŽD 14:10, -1 |
| 14:55 Uničov, UNEX → Rohle, střední zastávka 16:00 | 272 Uničov: Uničov, UNEX 14:55, +0, ends on the way |
| 15:10 Klopina, restaurace → Troubelice, u kaple 15:20 | 272 Kamenná: Klopina, restaurace 15:10, +0 |
| 15:21 Troubelice, u kaple → Klopina, restaurace 15:49 | 272 Kamenná: Klopina, restaurace 15:10, +0 |
| 16:20 Rohle, střední zastávka → Uničov, AS 17:00 | 272 Uničov: Rohle, střední zastávka 16:20, +0 |
| 16:40 Klopina, restaurace → Troubelice, u kaple 16:49 | 272 Kamenná: Klopina, restaurace 16:40, +0 |
| 16:50 Troubelice, u kaple → Klopina, restaurace 17:13 | 272 Kamenná: Klopina, restaurace 16:40, +1 |
| 18:35 Uničov, AS → Rohle, střední zastávka 19:14 | 272 Uničov: Uničov, UNEX 18:25, +0, ends on the way |

Slots no real trip of the line is nearest to: 272 Uničov Klopina, restaurace 15:40, 272 Uničov Klopina, restaurace 18:59.

### 284 – 932284

Bezděkov and Janoslavice 3 / 3: out 13:20, 15:05, 16:35, back 12:25 (932271/11, from Zábřeh 11:40), 14:15, 16:05. One pair Mohelnice – Kamenná and two pairs Úsov – Kamenná, 2 buses, no made-up run. The 16:35 is 3 minutes late, so that the bus of the 16:05 can turn at Úsov.

Buses 1 → 2. **284** every 480, 1 bus: Mohelnice, AS 15:05 → Kamenná, ŽD (52 min); Kamenná, ŽD 14:15 → Mohelnice, AS (45 min). **284 Úsov** every 480, 1 bus: Úsov, nám. 13:20 16:33 → Kamenná, ŽD (30 min); Kamenná, ŽD 12:25 16:05 → Úsov, nám. (26 min).

| Real trip | Now |
|---|---|
| 13:20 Úsov, nám. → Kamenná, ŽD 13:50 | 284 Úsov: Úsov, nám. 13:20, +0 |
| 14:15 Kamenná, ŽD → Mohelnice, AS 15:00 | 284: Kamenná, ŽD 14:15, +0 |
| 15:05 Mohelnice, AS → Kamenná, ŽD 15:57 | 284: Mohelnice, AS 15:05, +0 |
| 16:05 Kamenná, ŽD → Klopina, restaurace 16:27 | 284 Úsov: Kamenná, ŽD 16:05, +0 |
| 16:35 Klopina, restaurace → Kamenná, ŽD 16:57 | 284 Úsov: Úsov, nám. 16:33, +3 |

Slots no real trip of the line is nearest to: 284 Úsov Kamenná, ŽD 12:25.

### 273 – 932273

The two trips of 273 between Zábřeh and Štíty, exact, 1 bus; the three to Písařov and back, exact but the 19:05 from točna (škola 19:10, 8 minutes later at točna), 1 bus.

Buses 1 → 2. **273** every 480, 1 bus: Zábřeh, žst 16:17 → Štíty, závod (66 min); Štíty, závod 14:27 → Zábřeh, žst (65 min). **273 Písařov** every 480, 1 bus: Štíty, nám. 12:30 13:30 18:50 → Písařov, škola (19 min); Písařov, škola 12:50 13:50 19:10 → Štíty, nám. (18 min).

| Real trip | Now |
|---|---|
| 12:30 Štíty, nám. → Písařov, škola 12:49 | 273 Písařov: Štíty, nám. 12:30, +0 |
| 12:50 Písařov, škola → Štíty, závod 13:11 | 273 Písařov: Písařov, škola 12:50, +0, ends on the way |
| 13:30 Štíty, nám. → Písařov, škola 13:49 | 273 Písařov: Štíty, nám. 13:30, +0 |
| 13:50 Písařov, škola → Štíty, nám. 14:08 | 273 Písařov: Písařov, škola 13:50, +0 |
| 14:27 Štíty, závod → Zábřeh, žst 15:32 | 273: Štíty, závod 14:27, +0 |
| 16:17 Zábřeh, žst → Štíty, nám. 17:20 | 273: Zábřeh, žst 16:17, +0 |
| 18:50 Štíty, nám. → Písařov, točna 19:05 | 273 Písařov: Štíty, nám. 18:50, +0 |
| 19:05 Písařov, točna → Štíty, Na pilníku 19:17 | 273 Písařov: Písařov, škola 19:10, +9 |

### 283 – 932283

Its real afternoon on four rows, 1 bus: 12:32, 13:25, 14:20, 14:55, each on its own road. The turn of 1 minute at Štíty (13:24 / 13:25) is the real one. The last row ends at Zábřeh instead of Bušín, so no fifth row is needed for an empty run.

Buses 1 → 1. **283** every 480, 1 bus: Zábřeh, žst 12:32 → Štíty, nám. (52 min); Štíty, nám. 13:25 → Olšany, závod (20 min); Olšany, závod 14:20 → Štíty, nám. (25 min); Štíty, nám. 14:55 → Zábřeh, žst (62 min).

| Real trip | Now |
|---|---|
| 12:32 Zábřeh, žst → Štíty, nám. 13:24 | 283: Zábřeh, žst 12:32, +0 |
| 13:25 Štíty, nám. → Olšany, závod 13:45 | 283: Štíty, nám. 13:25, +0 |
| 14:20 Olšany, závod → Štíty, nám. 14:45 | 283: Olšany, závod 14:20, +0 |
| 14:55 Štíty, nám. → Bušín, hřbitov 15:29 | 283: Štíty, nám. 14:55, +0 |
| 15:46 Bušín, hřbitov → Jakubovice, kostel 15:51 | left off |

### 286 – 932286

4 / 4 at Zborov: every 120, 1 bus. The two shift trips are exact: NH 15:05 and Štíty, závod 14:07; that fixes both ends (60 + 49 minutes, turns 2 and 9). Out by the road of the 12:28 (Chromeč, Olšany, závod, Klášterec, rozcestí) and from Horní Studénky, rozcestí by that of the 15:05 (kostel); back by kostel as the 16:55 and from Horní Studénky, rozcestí as the 14:07.

Buses 1 → 1. **286** every 120, 1 bus: Zábřeh, NH 13:05 15:05 17:05 19:05 → Štíty, závod (60 min); Štíty, závod 12:07 14:07 16:07 18:07 → Zábřeh, NH (49 min).

| Real trip | Now |
|---|---|
| 12:28 Zábřeh, žst → Štíty, nám. 13:18 | 286: Zábřeh, NH 13:05, +41 |
| 12:40 Štíty, nám. → Zábřeh, Olomoucká 13:30 | 286: Štíty, závod 12:07, -30 |
| 14:05 Zábřeh, NH → Chromeč, náves 14:30 | 286: Zábřeh, NH 13:05, -60 |
| 14:07 Štíty, závod → Zábřeh, NH 14:54 | 286: Štíty, závod 14:07, +0 |
| 15:00 Zábřeh, AS → Vyšehoří, u kaple 15:12 | 286: Zábřeh, NH 15:05, +15 |
| 15:05 Zábřeh, NH → Štíty, nám. 16:00 | 286: Zábřeh, NH 15:05, +0 |
| 15:13 Vyšehoří, u kaple → Zábřeh, Olomoucká 15:30 | 286: Štíty, závod 14:07, -34 |
| 15:30 Štíty, nám. → Chromeč, náves 15:58 | 286: Štíty, závod 16:07, +40, ends on the way |
| 16:38 Chromeč, náves → Štíty, nám. 17:05 | 286: Zábřeh, NH 17:05, +52 |
| 16:55 Štíty, nám. → Zábřeh, žst 17:37 | 286: Štíty, závod 16:07, -45 |
| 18:34 Zábřeh, žst → Štíty, nám. 19:23 | 286: Zábřeh, NH 19:05, +35 |

Slots no real trip of the line is nearest to: 286 Štíty, závod 18:07.

### 274 – 932274

4 / 5 with the round to Jedlí: every 90, 1 bus (43 + 42 minutes and 5 minutes of turns).

Buses 2 → 1. **274** every 90, 1 bus: Zábřeh, žst 12:10 13:40 15:10 16:40 18:10 19:40 → Štíty, nám. (43 min); Štíty, nám. 12:55 14:25 15:55 17:25 18:55 → Zábřeh, žst (42 min).

| Real trip | Now |
|---|---|
| 12:55 Štíty, nám. → Zábřeh, NH 13:41 | 274: Štíty, nám. 12:55, +0, ends on the way |
| 14:17 Zábřeh, AS → Jedlí, U Rýznarů 14:38 | 274: Zábřeh, žst 13:40, -31 |
| 14:36 Zábřeh, NH → Štíty, nám. 15:23 | 274: Zábřeh, žst 15:10, +30 |
| 14:40 Jedlí, U Rýznarů → Zábřeh, AS 14:58 | 274: Štíty, nám. 14:25, -1 |
| 15:22 Zábřeh, žst → Štíty, nám. 16:05 | 274: Zábřeh, žst 15:10, -12 |
| 15:25 Štíty, nám. → Zábřeh, AS 15:58 | 274: Štíty, nám. 15:55, +30 |
| 16:20 Štíty, nám. → Zábřeh, žst 17:02 | 274: Štíty, nám. 15:55, -25 |
| 17:47 Zábřeh, žst → Štíty, nám. 18:30 | 274: Zábřeh, žst 18:10, +23 |
| 18:55 Štíty, nám. → Zábřeh, žst 19:37 | 274: Štíty, nám. 18:55, +0 |

Slots no real trip of the line is nearest to: 274 Zábřeh, žst 12:10, 274 Zábřeh, žst 16:40, 274 Zábřeh, žst 19:40, 274 Štíty, nám. 17:25.

### 287 – 932287

2 / 1: the 16:25 goes home to Štíty. Listing it only would leave Cotkytle and Crhov without the afternoon bus from Zábřeh (village check 4 of 6), and the same bus can run it, so it is typed, with a way back at 17:40 that has no real bus.

Buses 1 → 1. **287** every 480, 1 bus: Zábřeh, žst 13:02 16:25 → Štíty, závod (62 min); Štíty, závod 14:10 17:40 → Zábřeh, žst (61 min).

| Real trip | Now |
|---|---|
| 13:02 Zábřeh, žst → Štíty, nový závod 14:03 | 287: Zábřeh, žst 13:02, +0 |
| 14:10 Štíty, závod → Zábřeh, žst 15:11 | 287: Štíty, závod 14:10, +0 |
| 16:25 Zábřeh, žst → Štíty, nám. 17:25 | 287: Zábřeh, žst 16:25, +0 |

Slots no real trip of the line is nearest to: 287 Štíty, závod 17:40.

### 291 – 932291

Exact, the real 0-minute turn at Heroltice (12:45 / 12:45, 16:30 / 16:31).

Buses 1 → 1. **291** every 480, 1 bus: Štíty, nám. 12:35 16:20 → Štíty, Heroltice (10 min); Štíty, Heroltice 12:45 16:31 → Štíty, nám. (10 min).

| Real trip | Now |
|---|---|
| 12:35 Štíty, nám. → Štíty, Heroltice 12:45 | 291: Štíty, nám. 12:35, +0 |
| 12:45 Štíty, Heroltice → Štíty, nám. 12:55 | 291: Štíty, Heroltice 12:45, +0 |
| 16:20 Štíty, nám. → Štíty, Heroltice 16:30 | 291: Štíty, nám. 16:20, +0 |
| 16:31 Štíty, Heroltice → Štíty, nám. 16:42 | 291: Štíty, Heroltice 16:31, +0 |

### 276 – 932276

From Hněvkov 5, to Hněvkov 4; Zábřeh – Pobučí 4 / 4, three trips straight through Zábřeh. One line every 90 with 2 buses; two lines meeting at Zábřeh would take 2 buses as well and cut the through trips.

Buses 2 → 2. **276** every 90, 2 buses: Zábřeh, Hněvkov, obchod 12:30 14:00 15:30 17:00 18:30 → Maletín, točna (59 min); Maletín, točna 12:59 14:29 15:59 17:29 18:59 → Zábřeh, Hněvkov, obchod (59 min).

| Real trip | Now |
|---|---|
| 12:35 Maletín, točna → Zábřeh, AS 13:15 | 276: Maletín, točna 12:59, +24 |
| 13:00 Zábřeh, Hněvkov, obchod → Zábřeh, NH 13:28 | 276: Zábřeh, Hněvkov, obchod 12:30, -30, ends on the way |
| 14:03 Zábřeh, NH → Zábřeh, Hněvkov, obchod 14:33 | 276: Maletín, točna 12:59, -33 |
| 14:05 Zábřeh, AS → Jestřebí, Pobučí, kulturní dům 14:30 | 276: Zábřeh, Hněvkov, obchod 14:00, +14 |
| 14:45 Jestřebí, Pobučí, kulturní dům → Zábřeh, Hněvkov, obchod 15:30 | 276: Maletín, točna 14:29, +1 |
| 14:55 Zábřeh, Hněvkov, obchod → Maletín, točna 15:54 | 276: Zábřeh, Hněvkov, obchod 15:30, +35 |
| 15:30 Zábřeh, Hněvkov, obchod → Zábřeh, žst 15:55 | 276: Zábřeh, Hněvkov, obchod 15:30, +0 |
| 15:59 Maletín, točna → Zábřeh, Hněvkov, obchod 16:58 | 276: Maletín, točna 15:59, +0 |
| 16:45 Zábřeh, AS → Jestřebí, Pobučí, kulturní dům 17:08 | 276: Zábřeh, Hněvkov, obchod 17:00, +34 |
| 17:00 Zábřeh, Hněvkov, obchod → Zábřeh, AS 17:18 | 276: Zábřeh, Hněvkov, obchod 17:00, +0 |
| 17:09 Jestřebí, Pobučí, kulturní dům → Zábřeh, AS 17:30 | 276: Maletín, točna 17:29, +37 |
| 18:11 Zábřeh, NH → Zábřeh, Hněvkov, obchod 18:40 | 276: Maletín, točna 17:29, -11 |
| 18:40 Zábřeh, AS → Hynčina, rozc. Lupěné 19:29 | 276: Zábřeh, Hněvkov, obchod 18:30, +9, ends on the way |
| 18:40 Zábřeh, Hněvkov, obchod → Zábřeh, žst 19:05 | 276: Zábřeh, Hněvkov, obchod 18:30, -10 |

Slots no real trip of the line is nearest to: 276 Maletín, točna 18:59.

### 277 – 932277

To Kosov 5 / 4: every 96, 1 bus, gives five each way (48 + 40 minutes, turns 2 and 6). Every 90 would take 2 buses.

Buses 1 → 1. **277** every 96, 1 bus: Zábřeh, žst 12:10 13:46 15:22 16:58 18:34 → Hynčina, Dlouhá Ves (48 min); Hynčina, Dlouhá Ves 13:00 14:36 16:12 17:48 19:24 → Zábřeh, žst (40 min).

| Real trip | Now |
|---|---|
| 12:50 Hynčina, Dlouhá Ves → Zábřeh, žst 13:34 | 277: Hynčina, Dlouhá Ves 13:00, +10 |
| 13:45 Zábřeh, AS → Kosov, restaurace 13:58 | 277: Zábřeh, žst 13:46, +7 |
| 13:54 Zábřeh, žst → Hynčina, Dlouhá Ves 14:42 | 277: Zábřeh, žst 13:46, -8 |
| 14:01 Kosov, restaurace → Zábřeh, AS 14:13 | 277: Hynčina, Dlouhá Ves 13:00, -36 |
| 14:45 Hynčina, Dlouhá Ves → Zábřeh, žst 15:25 | 277: Hynčina, Dlouhá Ves 14:36, -9 |
| 14:56 Zábřeh, žst → Hoštejn, škola 15:25 | 277: Zábřeh, žst 15:22, +26 |
| 15:37 Zábřeh, žst → Hynčina, Dlouhá Ves 16:25 | 277: Zábřeh, žst 15:22, -15 |
| 16:30 Hoštejn, škola → Zábřeh, žst 16:54 | 277: Hynčina, Dlouhá Ves 16:12, +0 |
| 18:15 Zábřeh, žst → Hoštejn, škola 18:40 | 277: Zábřeh, žst 18:34, +19 |

Slots no real trip of the line is nearest to: 277 Hynčina, Dlouhá Ves 17:48, 277 Hynčina, Dlouhá Ves 19:24, 277 Zábřeh, žst 12:10, 277 Zábřeh, žst 16:58.

### 278 – 932278

4 / 4: every 120, 1 bus, from and to NH (25 + 21 minutes). The pair around the shift is exact: Drozdov 14:17 – NH 14:38, NH 14:45. The other six are 13 to 57 minutes off; at NH :03 they would be 0 to 44 off, but would leave Zábřeh with 274 at 12:10 and 18:10.

Buses 2 → 1. **278** every 120, 1 bus: Zábřeh, NH 12:45 14:45 16:45 18:45 → Drozdov (25 min); Drozdov 12:17 14:17 16:17 18:17 → Zábřeh, NH (21 min).

| Real trip | Now |
|---|---|
| 13:00 Drozdov → Zábřeh, AS 13:15 | 278: Drozdov 12:17, -43 |
| 13:53 Zábřeh, žst → Drozdov 14:15 | 278: Zábřeh, NH 14:45, +56 |
| 14:17 Drozdov → Zábřeh, NH 14:38 | 278: Drozdov 14:17, +0 |
| 14:45 Zábřeh, NH → Drozdov 15:10 | 278: Zábřeh, NH 14:45, +0 |
| 15:50 Drozdov → Zábřeh, žst 16:09 | 278: Drozdov 16:17, +27 |
| 16:18 Zábřeh, žst → Drozdov 16:42 | 278: Zábřeh, NH 16:45, +31 |
| 18:08 Zábřeh, žst → Drozdov 18:30 | 278: Zábřeh, NH 18:45, +41 |
| 18:30 Drozdov → Zábřeh, AS 18:44 | 278: Drozdov 18:17, -13 |

Slots no real trip of the line is nearest to: 278 Zábřeh, NH 12:45.

### 289 – 932289

Two real rounds, 12:15 / 13:00 to Dubicko, Textil and 15:05 / 15:45 to Mírov, 40 minutes of road in common: one line of four rows, all exact, 1 bus. Two lines would take a second bus. 13:45 to Dubicko, škola: see Joins.

Buses 2 → 2. **289** every 480, 1 bus: Zábřeh, AS 12:15 → Dubicko, Textil (38 min); Dubicko, Textil 13:00 → Zábřeh, AS (40 min); Zábřeh, AS 15:05 → Mírov (37 min); Mírov 15:45 → Zábřeh, AS (34 min). **289 + 275** every 480, 1 bus: Zábřeh, AS 13:45 → Dubicko, škola (37 min); Dubicko, škola 14:31 → Zábřeh, AS (21 min).

| Real trip | Now |
|---|---|
| 12:15 Zábřeh, AS → Dubicko, Textil 12:53 | 289: Zábřeh, AS 12:15, +0 |
| 13:00 Dubicko, Textil → Zábřeh, AS 13:40 | 289: Dubicko, Textil 13:00, +0 |
| 13:17 Zábřeh, AS → Zábřeh, žst 13:49 | 289 + 275: Zábřeh, AS 13:45, +28, ends on the way |
| 13:45 Zábřeh, AS → Dubicko, škola 14:22 | 289 + 275: Zábřeh, AS 13:45, +0 |
| 14:00 Zábřeh, AS → Lukavice, Vlachov 14:16 | 289: Zábřeh, AS 15:05, +65 |
| 14:00 Zábřeh, AS → Zábřeh, AS 14:23 | 289: Dubicko, Textil 13:00, -25 |
| 14:17 Lukavice, Vlachov → Zábřeh, žst 14:35 | 289: Dubicko, Textil 13:00, -60 |
| 15:05 Zábřeh, AS → Mírov 15:42 | 289: Zábřeh, AS 15:05, +0 |
| 15:45 Mírov → Zábřeh, AS 16:19 | 289: Mírov 15:45, +0 |

### 242 – 933242

15 / 14: every 120 with four slots each way, exact, 2 buses. The 13:37 from the bus station is not the bus that comes in at 13:37.

Buses 2 → 2. **242** every 120, 2 buses: Mohelnice, AS 12:07 12:37 13:00 13:37 14:07 14:37 15:00 15:37 16:07 16:37 17:00 17:37 18:07 18:37 19:00 19:37 → Mohelnice, žst (13 min); Mohelnice, žst 12:04 12:35 13:04 13:25 14:04 14:35 15:04 15:25 16:04 16:35 17:04 17:25 18:04 18:35 19:04 19:25 → Mohelnice, AS (12 min).

| Real trip | Now |
|---|---|
| 12:07 Mohelnice, AS → Mohelnice, žst 12:20 | 242: Mohelnice, AS 12:07, +0 |
| 12:35 Mohelnice, žst → Mohelnice, AS 12:47 | 242: Mohelnice, žst 12:35, +0 |
| 12:37 Mohelnice, AS → Mohelnice, žst 12:50 | 242: Mohelnice, AS 12:37, +0 |
| 13:00 Mohelnice, AS → Mohelnice, žst 13:13 | 242: Mohelnice, AS 13:00, +0 |
| 13:04 Mohelnice, žst → Mohelnice, AS 13:16 | 242: Mohelnice, žst 13:04, +0 |
| 13:25 Mohelnice, žst → Mohelnice, AS 13:37 | 242: Mohelnice, žst 13:25, +0 |
| 13:37 Mohelnice, AS → Mohelnice, žst 13:50 | 242: Mohelnice, AS 13:37, +0 |
| 14:04 Mohelnice, žst → Mohelnice, AS 14:16 | 242: Mohelnice, žst 14:04, +0 |
| 14:07 Mohelnice, AS → Mohelnice, žst 14:20 | 242: Mohelnice, AS 14:07, +0 |
| 14:37 Mohelnice, AS → Mohelnice, žst 14:50 | 242: Mohelnice, AS 14:37, +0 |
| 15:00 Mohelnice, AS → Mohelnice, žst 15:13 | 242: Mohelnice, AS 15:00, +0 |
| 15:04 Mohelnice, žst → Mohelnice, AS 15:16 | 242: Mohelnice, žst 15:04, +0 |
| 15:25 Mohelnice, žst → Mohelnice, AS 15:37 | 242: Mohelnice, žst 15:25, +0 |
| 15:37 Mohelnice, AS → Mohelnice, žst 15:50 | 242: Mohelnice, AS 15:37, +0 |
| 16:04 Mohelnice, žst → Mohelnice, AS 16:16 | 242: Mohelnice, žst 16:04, +0 |
| 16:07 Mohelnice, AS → Mohelnice, žst 16:20 | 242: Mohelnice, AS 16:07, +0 |
| 16:35 Mohelnice, žst → Mohelnice, AS 16:47 | 242: Mohelnice, žst 16:35, +0 |
| 16:37 Mohelnice, AS → Mohelnice, žst 16:50 | 242: Mohelnice, AS 16:37, +0 |
| 17:00 Mohelnice, AS → Mohelnice, žst 17:13 | 242: Mohelnice, AS 17:00, +0 |
| 17:04 Mohelnice, žst → Mohelnice, AS 17:16 | 242: Mohelnice, žst 17:04, +0 |
| 17:25 Mohelnice, žst → Mohelnice, AS 17:37 | 242: Mohelnice, žst 17:25, +0 |
| 17:37 Mohelnice, AS → Mohelnice, žst 17:50 | 242: Mohelnice, AS 17:37, +0 |
| 18:04 Mohelnice, žst → Mohelnice, AS 18:16 | 242: Mohelnice, žst 18:04, +0 |
| 18:07 Mohelnice, AS → Mohelnice, žst 18:20 | 242: Mohelnice, AS 18:07, +0 |
| 18:35 Mohelnice, žst → Mohelnice, AS 18:47 | 242: Mohelnice, žst 18:35, +0 |
| 18:37 Mohelnice, AS → Mohelnice, žst 18:50 | 242: Mohelnice, AS 18:37, +0 |
| 19:00 Mohelnice, AS → Mohelnice, žst 19:13 | 242: Mohelnice, AS 19:00, +0 |
| 19:04 Mohelnice, žst → Mohelnice, AS 19:16 | 242: Mohelnice, žst 19:04, +0 |
| 19:25 Mohelnice, žst → Mohelnice, AS 19:37 | 242: Mohelnice, žst 19:25, +0 |

Slots no real trip of the line is nearest to: 242 Mohelnice, AS 19:37, 242 Mohelnice, žst 12:04, 242 Mohelnice, žst 14:35.

### 241 – 933241

4 / 4 (one back only in even weeks): every 120. SIEMENS 14:30 is real; the row runs by the bus station, as the 6:35 does, where the other three real trips start, and by Mlýnská as the 12:40 and 14:30. The fifth out, SIEMENS 13:41 – Řepová, and the 13:53 of 253 back have a line of their own, 1 bus: see Joins. The bus of 244 Bílá Lhota has the time for them, but that would put three unrelated lines on one bus.

Buses 1 → 2. **241** every 120, 1 bus: Mohelnice, SIEMENS AS 12:30 14:30 16:30 18:30 → Borušov, Svojanov, točna (39 min); Borušov, Svojanov, točna 13:12 15:12 17:12 19:12 → Mohelnice, SIEMENS AS (39 min). **241 Řepová** every 480, 1 bus: Mohelnice, SIEMENS AS 13:41 → Mohelnice, Řepová, rozc. Mírov (11 min); Mohelnice, Řepová, rozc. Mírov 13:53 → Mohelnice, SIEMENS AS (16 min).

| Real trip | Now |
|---|---|
| 12:40 Mohelnice, AS → Maletín, točna 13:08 | 241: Mohelnice, SIEMENS AS 12:30, -5 |
| 13:12 Maletín, točna → Mohelnice, SIEMENS AS 13:44 | 241: Borušov, Svojanov, točna 13:12, +6 |
| 13:41 Mohelnice, SIEMENS AS → Mohelnice, Řepová, rozc. Mírov 13:52 | 241 Řepová: Mohelnice, SIEMENS AS 13:41, +0 |
| 14:30 Mohelnice, SIEMENS AS → Borušov, Svojanov, točna 15:06 | 241: Mohelnice, SIEMENS AS 14:30, +0 |
| 15:10 Borušov, Svojanov, točna → Mohelnice, AS 15:45 | 241: Borušov, Svojanov, točna 15:12, +2 |
| 16:21 Mohelnice, AS → Borušov, Svojanov, točna 16:56 | 241: Mohelnice, SIEMENS AS 16:30, +14 |
| 16:56 Borušov, Svojanov, točna → Mohelnice, SIEMENS AS 17:35 | 241: Borušov, Svojanov, točna 17:12, +16 |
| 18:40 Mohelnice, AS → Maletín, točna 19:17 | 241: Mohelnice, SIEMENS AS 18:30, -5 |
| 19:20 Maletín, točna → Mohelnice, AS 19:55 | 241: Borušov, Svojanov, točna 19:12, -2 |

### 243 – 933243

4 / 3: every 120, 1 bus; SIEMENS 14:30, Veselí 13:15 and 15:15 are real.

Buses 1 → 1. **243** every 120, 1 bus: Mohelnice, SIEMENS AS 12:30 14:30 16:30 18:30 → Pavlov, Veselí, restaurace (36 min); Pavlov, Veselí, restaurace 13:15 15:15 17:15 19:15 → Mohelnice, SIEMENS AS (25 min).

| Real trip | Now |
|---|---|
| 12:55 Mohelnice, AS → Pavlov, Veselí, restaurace 13:13 | 243: Mohelnice, SIEMENS AS 12:30, -20 |
| 13:15 Pavlov, Veselí, restaurace → Mohelnice, SIEMENS AS 13:40 | 243: Pavlov, Veselí, restaurace 13:15, +0 |
| 14:30 Mohelnice, SIEMENS AS → Pavlov, Veselí, restaurace 15:06 | 243: Mohelnice, SIEMENS AS 14:30, +0 |
| 15:15 Pavlov, Veselí, restaurace → Mohelnice, AS 15:35 | 243: Pavlov, Veselí, restaurace 15:15, +0 |
| 16:10 Mohelnice, AS → Pavlov, Veselí, restaurace 16:29 | 243: Mohelnice, SIEMENS AS 16:30, +25 |
| 17:00 Pavlov, Veselí, restaurace → Mohelnice, AS 17:20 | 243: Pavlov, Veselí, restaurace 17:15, +15 |
| 19:20 Mohelnice, AS → Pavlov, Veselí, restaurace 19:38 | 243: Mohelnice, SIEMENS AS 18:30, -45 |

Slots no real trip of the line is nearest to: 243 Pavlov, Veselí, restaurace 19:15.

### 244 – 933244

5 / 5 at Palonín, every trip on its own road. Four rows with 2 buses: out by Měník 12:05, 13:15, back 13:00, 14:20 from Litovel; out by Bílá Lhota 14:25, 16:08, back 15:40, 12:00. The 17:32 to Bílá Lhota and the 18:00 back need a third bus. From Mohelnice Bílá Lhota has 6 for 5 (250 three, 244 three, of which the 16:08 really starts at Loštice), Měník 3 for 3; from Loštice 3 and 2, as really. Papcel leaves 5 minutes before the Litovel bus station: the drive takes 5 minutes, the real 14:10 stands there for 5.

Buses 2 → 3. **244** every 480, 2 buses: Mohelnice, SIEMENS AS 12:05 13:15 → Litovel, Papcel (44 min); Litovel, Papcel 12:55 14:15 → Mohelnice, SIEMENS AS (46 min); Mohelnice, SIEMENS AS 14:25 16:08 → Litovel, AN (42 min); Litovel, AN 12:00 15:40 → Mohelnice, SIEMENS AS (41 min). **244 Bílá Lhota** every 480, 1 bus: Mohelnice, SIEMENS AS 17:32 → Bílá Lhota, nám. (26 min); Bílá Lhota, nám. 18:00 → Mohelnice, SIEMENS AS (20 min).

| Real trip | Now |
|---|---|
| 12:00 Litovel, AN → Mohelnice, AS 12:39 | 244: Litovel, AN 12:00, +0 |
| 12:10 Mohelnice, AS → Litovel, AN 12:45 | 244: Mohelnice, SIEMENS AS 12:05, +0 |
| 13:00 Litovel, AN → Mohelnice, SIEMENS AS 13:41 | 244: Litovel, Papcel 12:55, +4 |
| 13:20 Mohelnice, AS → Litovel, Papcel 13:59 | 244: Mohelnice, SIEMENS AS 13:15, +0 |
| 14:10 Litovel, Papcel → Mohelnice, AS 15:00 | 244: Litovel, Papcel 14:15, +5 |
| 14:25 Mohelnice, SIEMENS AS → Litovel, AN 15:07 | 244: Mohelnice, SIEMENS AS 14:25, +0 |
| 15:40 Litovel, AN → Loštice, nám. 16:09 | 244: Litovel, AN 15:40, +0 |
| 16:20 Loštice, nám. → Bouzov, Podolí, rozc. náves 16:39 | 244: Mohelnice, SIEMENS AS 16:08, +0, ends on the way |
| 17:32 Mohelnice, SIEMENS AS → Bílá Lhota, nám. 17:58 | 244 Bílá Lhota: Mohelnice, SIEMENS AS 17:32, +0 |
| 18:00 Bílá Lhota, nám. → Loštice, nám. 18:11 | 244 Bílá Lhota: Bílá Lhota, nám. 18:00, +0 |

### 245 – 933245

4 / 4 to Jeřmaň, 3 / 3 to Vranová Lhota: every 120, 1 bus. SIEMENS 14:25 is real; Vranová :12 reaches SIEMENS at 13:51, before the shift.

Buses 1 → 1. **245** every 120, 1 bus: Mohelnice, SIEMENS AS 12:25 14:25 16:25 18:25 → Vranová Lhota, Vranová (45 min); Vranová Lhota, Vranová 13:12 15:12 17:12 19:12 → Mohelnice, SIEMENS AS (39 min).

| Real trip | Now |
|---|---|
| 12:45 Vranová Lhota, Vranová → Mohelnice, SIEMENS AS 13:24 | 245: Vranová Lhota, Vranová 13:12, +27 |
| 13:30 Mohelnice, SIEMENS AS → Bouzov, Jeřmaň, náves 14:00 | 245: Mohelnice, SIEMENS AS 14:25, +55 |
| 14:00 Bouzov, Jeřmaň, náves → Mohelnice, SIEMENS AS 14:23 | 245: Vranová Lhota, Vranová 13:12, -31 |
| 14:25 Mohelnice, SIEMENS AS → Vranová Lhota, Vranová 15:10 | 245: Mohelnice, SIEMENS AS 14:25, +0 |
| 15:37 Vranová Lhota, Vranová → Loštice, nám. 16:05 | 245: Vranová Lhota, Vranová 15:12, -25 |
| 16:20 Loštice, nám. → Vranová Lhota, obecní úřad 16:45 | 245: Mohelnice, SIEMENS AS 16:25, +19 |
| 16:46 Vranová Lhota, obecní úřad → Loštice, nám. 17:11 | 245: Vranová Lhota, Vranová 17:12, +29 |
| 18:30 Mohelnice, SIEMENS AS → Vranová Lhota, Vranová 19:13 | 245: Mohelnice, SIEMENS AS 18:25, -5 |

Slots no real trip of the line is nearest to: 245 Mohelnice, SIEMENS AS 12:25, 245 Vranová Lhota, Vranová 19:12.

### 247 – 933247

Every 60, real. The way on to Palonín costs no bus; without it Palonín has 10 of 14 real buses.

Buses 1 → 1. **247** every 60, 1 bus: Palonín, u kostela 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30 → Moravičany, žst (19 min); Moravičany, žst 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Palonín, u kostela (17 min).

| Real trip | Now |
|---|---|
| 12:40 Loštice, nám. → Moravičany, žst 12:49 | 247: Palonín, u kostela 12:30, -1 |
| 13:05 Moravičany, žst → Loštice, nám. 13:14 | 247: Moravičany, žst 13:05, +0 |
| 13:40 Loštice, nám. → Moravičany, žst 13:49 | 247: Palonín, u kostela 13:30, -1 |
| 14:05 Moravičany, žst → Palonín, u kostela 14:22 | 247: Moravičany, žst 14:05, +0 |
| 14:30 Palonín, u kostela → Moravičany, žst 14:49 | 247: Palonín, u kostela 14:30, +0 |
| 15:05 Moravičany, žst → Loštice, nám. 15:14 | 247: Moravičany, žst 15:05, +0 |
| 15:40 Loštice, nám. → Moravičany, žst 15:49 | 247: Palonín, u kostela 15:30, -1 |
| 16:05 Moravičany, žst → Loštice, nám. 16:14 | 247: Moravičany, žst 16:05, +0 |
| 16:40 Loštice, nám. → Moravičany, žst 16:49 | 247: Palonín, u kostela 16:30, -1 |
| 17:05 Moravičany, žst → Loštice, nám. 17:14 | 247: Moravičany, žst 17:05, +0 |
| 17:40 Loštice, nám. → Moravičany, žst 17:49 | 247: Palonín, u kostela 17:30, -1 |
| 18:05 Moravičany, žst → Loštice, nám. 18:14 | 247: Moravičany, žst 18:05, +0 |
| 18:40 Loštice, nám. → Moravičany, žst 18:49 | 247: Palonín, u kostela 18:30, -1 |
| 18:50 Loštice, nám. → Palonín, u kostela 18:55 | 247: Moravičany, žst 19:05, +26 |
| 18:58 Palonín, u kostela → Loštice, nám. 19:05 | 247: Palonín, u kostela 18:30, -28 |
| 19:05 Moravičany, žst → Loštice, nám. 19:14 | 247: Moravičany, žst 19:05, +0 |
| 19:40 Loštice, nám. → Moravičany, žst 19:49 | 247: Palonín, u kostela 19:30, -1 |

Slots no real trip of the line is nearest to: 247 Moravičany, žst 12:05.

### 248 – 933248

4 / 4: every 120, 1 bus; SIEMENS 14:30 and Radnice 13:10 are real.

Buses 1 → 1. **248** every 120, 1 bus: Mohelnice, SIEMENS AS 12:30 14:30 16:30 18:30 → Pavlov, Radnice (31 min); Pavlov, Radnice 13:10 15:10 17:10 19:10 → Mohelnice, SIEMENS AS (29 min).

| Real trip | Now |
|---|---|
| 12:45 Mohelnice, AS → Pavlov, Radnice 13:10 | 248: Mohelnice, SIEMENS AS 12:30, -9 |
| 13:10 Pavlov, Radnice → Mohelnice, SIEMENS AS 13:39 | 248: Pavlov, Radnice 13:10, +0 |
| 14:30 Mohelnice, SIEMENS AS → Pavlov, Radnice 15:01 | 248: Mohelnice, SIEMENS AS 14:30, +0 |
| 15:15 Pavlov, Radnice → Loštice, nám. 15:30 | 248: Pavlov, Radnice 15:10, -5 |
| 16:20 Loštice, nám. → Pavlov, Radnice 16:35 | 248: Mohelnice, SIEMENS AS 16:30, +24 |
| 16:50 Pavlov, Radnice → Loštice, nám. 17:05 | 248: Pavlov, Radnice 17:10, +20 |
| 19:20 Loštice, nám. → Pavlov, Radnice 19:35 | 248: Mohelnice, SIEMENS AS 18:30, -36 |
| 19:40 Pavlov, Radnice → Mohelnice, AS 20:04 | 248: Pavlov, Radnice 19:10, -30 |

### 249 – 933249

Beyond Bouzov the real 11:20, 14:20 out, 12:45, 15:50 back; Mohelnice – Bouzov 3 / 3. All exact, 2 buses. The Bouzov bus has four rows, because the 19:10 and 19:35 take other roads than the 16:05 and 16:55 (not by SIEMENS; back by Jeřmaň and Vlčice). Javoříčko, Veselíčko, Střemeníčko and Březina have two buses each way.

Buses 1 → 2. **249** every 480, 1 bus: Mohelnice, AS 14:20 19:20 → Bohuslavice (64 min); Bohuslavice 12:40 15:50 → Mohelnice, AS (60 min). **249 Bouzov** every 480, 1 bus: Mohelnice, AS 16:05 → Bouzov, nám. (28 min); Bouzov, nám. 16:55 → Mohelnice, AS (32 min); Mohelnice, AS 19:10 → Bouzov, nám. (22 min); Bouzov, nám. 19:35 → Mohelnice, AS (23 min).

| Real trip | Now |
|---|---|
| 12:45 Luká, nám. → Mohelnice, AS 13:45 | 249: Bohuslavice 12:40, +0 |
| 14:20 Mohelnice, AS → Bohuslavice 15:24 | 249: Mohelnice, AS 14:20, +0 |
| 15:50 Bohuslavice → Bouzov, nám. 16:20 | 249: Bohuslavice 15:50, +0 |
| 16:05 Mohelnice, AS → Bouzov, nám. 16:33 | 249 Bouzov: Mohelnice, AS 16:05, +0 |
| 16:55 Bouzov, nám. → Mohelnice, SIEMENS AS 17:22 | 249 Bouzov: Bouzov, nám. 16:55, +0 |
| 19:10 Mohelnice, AS → Bouzov, nám. 19:32 | 249 Bouzov: Mohelnice, AS 19:10, +0 |
| 19:35 Bouzov, nám. → Mohelnice, AS 19:58 | 249 Bouzov: Bouzov, nám. 19:35, +0 |

Slots no real trip of the line is nearest to: 249 Mohelnice, AS 19:20.

### 250 – 933250

To Hradečná 4 / 3 on two roads: 12:40, 16:00, 18:15 by Bílá Lhota and Pateřín, 14:30 by Měník and Měrotín. Two lines, 2 buses. The second also runs the 14:07 to Moravičany and the 14:19 back, 2 minutes early, and leaves at 14:32 instead of 14:30: 4 rows, no bus more.

Buses 1 → 2. **250** every 480, 1 bus: Mohelnice, AS 12:40 16:00 18:15 → Bílá Lhota, Hradečná, náves (33 min); Bílá Lhota, Hradečná, náves 13:15 16:45 18:55 → Mohelnice, AS (29 min). **250 Měrotín** every 480, 1 bus: Mohelnice, AS 14:03 → Moravičany, most (12 min); Moravičany, most 14:17 → Mohelnice, AS (13 min); Mohelnice, AS 14:32 → Bílá Lhota, Hradečná, náves (40 min); Bílá Lhota, Hradečná, náves 15:15 → Mohelnice, AS (31 min).

| Real trip | Now |
|---|---|
| 12:40 Mohelnice, AS → Bílá Lhota, Hradečná, náves 13:14 | 250: Mohelnice, AS 12:40, +0 |
| 13:15 Bílá Lhota, Hradečná, náves → Mohelnice, AS 13:44 | 250: Bílá Lhota, Hradečná, náves 13:15, +0 |
| 14:07 Mohelnice, kino → Moravičany, most 14:17 | 250 Měrotín: Mohelnice, AS 14:03, -2 |
| 14:19 Moravičany, most → Mohelnice, SIEMENS AS 14:27 | 250 Měrotín: Moravičany, most 14:17, -2 |
| 14:30 Mohelnice, AS → Bílá Lhota, Hradečná, náves 15:10 | 250 Měrotín: Mohelnice, AS 14:32, +2 |
| 15:15 Bílá Lhota, Hradečná, náves → Mohelnice, AS 15:46 | 250 Měrotín: Bílá Lhota, Hradečná, náves 15:15, +0 |
| 16:00 Mohelnice, AS → Bílá Lhota, Hradečná, náves 16:33 | 250: Mohelnice, AS 16:00, +0 |
| 16:45 Bílá Lhota, Hradečná, náves → Mohelnice, AS 17:22 | 250: Bílá Lhota, Hradečná, náves 16:45, +0 |
| 18:15 Mohelnice, AS → Bílá Lhota, Hradečná, náves 18:51 | 250: Mohelnice, AS 18:15, +0 |

Slots no real trip of the line is nearest to: 250 Bílá Lhota, Hradečná, náves 18:55.

### 251 – 933251

Moravská Třebová 4 / 4: every 120, 1 bus; 13:32 and 14:30, 16:30 are real. The way back takes the road of the 12:28, which calls at Studená Loučka, Buková. Líšnice round: five exact trips by Mlýnská, SIEMENS 14:25 and 18:10 among them.

Buses 3 → 2. **251** every 120, 1 bus: Mohelnice, žst 13:32 15:32 17:32 19:32 → Moravská Třebová, AN (50 min); Moravská Třebová, AN 12:30 14:30 16:30 18:30 → Mohelnice, žst (40 min). **251 Líšnice** every 480, 1 bus: Mohelnice, SIEMENS AS 12:55 14:25 15:40 17:15 18:10 → Mohelnice, AS (27 min).

| Real trip | Now |
|---|---|
| 12:28 Moravská Třebová, AN → Mohelnice, žst 13:08 | 251: Moravská Třebová, AN 12:30, +2 |
| 13:00 Mohelnice, AS → Líšnice, rozc. 13:15 | 251 Líšnice: Mohelnice, SIEMENS AS 12:55, -1 |
| 13:16 Líšnice, rozc. → Mohelnice, AS 13:31 | left off |
| 13:32 Mohelnice, žst → Moravská Třebová, AN 14:22 | 251: Mohelnice, žst 13:32, +0 |
| 14:25 Mohelnice, SIEMENS AS → Mohelnice, AS 14:52 | 251 Líšnice: Mohelnice, SIEMENS AS 14:25, +0 |
| 14:30 Moravská Třebová, AN → Mohelnice, žst 15:08 | 251: Moravská Třebová, AN 14:30, +0 |
| 14:46 Mohelnice, žst → Moravská Třebová, AN 15:32 | 251 Líšnice: Mohelnice, SIEMENS AS 14:25, -24, ends on the way |
| 15:45 Mohelnice, AS → Mohelnice, AS 16:10 | 251 Líšnice: Mohelnice, SIEMENS AS 15:40, -1 |
| 16:06 Mohelnice, žst → Moravská Třebová, AN 16:51 | 251 Líšnice: Mohelnice, SIEMENS AS 15:40, -29, ends on the way |
| 16:30 Moravská Třebová, AN → Mohelnice, žst 17:08 | 251: Moravská Třebová, AN 16:30, +0 |
| 17:20 Mohelnice, AS → Líšnice, rozc. 17:35 | 251 Líšnice: Mohelnice, SIEMENS AS 17:15, -1 |
| 18:10 Mohelnice, SIEMENS AS → Mohelnice, AS 18:35 | 251 Líšnice: Mohelnice, SIEMENS AS 18:10, +0 |
| 18:46 Mohelnice, žst → Moravská Třebová, AN 19:32 | 251 Líšnice: Mohelnice, SIEMENS AS 18:10, -39, ends on the way |
| 19:33 Moravská Třebová, AN → Mohelnice, AS 20:03 | 251: Moravská Třebová, AN 18:30, -63 |

Slots no real trip of the line is nearest to: 251 Mohelnice, žst 15:32, 251 Mohelnice, žst 17:32, 251 Mohelnice, žst 19:32.

### 252 – 933252

5 / 4 between Mohelnice and Zvole. One bus runs four real trips: 12:00, 12:55 (SIEMENS 13:34, before the shift), 14:08 to Lukavice, náves, 14:35 back. The rest every 90, 1 bus (45 + 35 minutes), with SIEMENS 14:34 real.

Buses 1 → 2. **252** every 90, 1 bus: Mohelnice, AS 13:00 14:30 16:00 17:30 19:00 → Zvole (45 min); Zvole 12:20 13:50 15:20 16:50 18:20 19:50 → Mohelnice, AS (35 min). **252 Lukavice** every 480, 1 bus: Mohelnice, AS 12:00 → Zvole (45 min); Zvole 12:55 → Mohelnice, AS (44 min); Mohelnice, AS 14:08 → Lukavice, náves (27 min); Lukavice, náves 14:35 → Mohelnice, AS (22 min).

| Real trip | Now |
|---|---|
| 12:00 Mohelnice, AS → Zvole 12:45 | 252 Lukavice: Mohelnice, AS 12:00, +0 |
| 12:55 Zvole → Mohelnice, AS 13:39 | 252 Lukavice: Zvole 12:55, +0 |
| 14:08 Mohelnice, AS → Lukavice, náves 14:35 | 252 Lukavice: Mohelnice, AS 14:08, +0 |
| 14:25 Mohelnice, AS → Zvole 15:28 | 252: Mohelnice, AS 14:30, +5 |
| 14:35 Lukavice, náves → Mohelnice, žst 14:45 | 252 Lukavice: Lukavice, náves 14:35, +0 |
| 15:30 Zvole → Dubicko, Textil 15:42 | 252: Zvole 15:20, -10 |
| 15:50 Dubicko, Textil → Zvole 16:02 | 252: Mohelnice, AS 16:00, +44 |
| 16:10 Zvole → Mohelnice, AS 16:45 | 252: Zvole 16:50, +40 |
| 16:15 Mohelnice, AS → Zvole 16:45 | 252: Mohelnice, AS 16:00, -15 |
| 17:37 Mohelnice, AS → Zvole 18:22 | 252: Mohelnice, AS 17:30, -7 |
| 18:25 Zvole → Mohelnice, AS 19:05 | 252: Zvole 18:20, -5 |

Slots no real trip of the line is nearest to: 252 Mohelnice, AS 13:00, 252 Mohelnice, AS 19:00, 252 Zvole 12:20, 252 Zvole 13:50, 252 Zvole 19:50.

### 253 – 933253

5 / 6 at Květín with the short trips: every 90, 1 bus (27 + 25 minutes, turns 2 and 36). SIEMENS 14:40 is real; the 13:34 from Mírov reaches SIEMENS at 13:55. The row joins the railway station, SIEMENS and the bus station (roads of 253, 241 and 251).

Buses 1 → 1. **253** every 90, 1 bus: Mohelnice, žst 13:05 14:35 16:05 17:35 19:05 → Mírov (27 min); Mírov 12:04 13:34 15:04 16:34 18:04 19:34 → Mohelnice, žst (25 min).

| Real trip | Now |
|---|---|
| 13:00 Mohelnice, AS → Mírov 13:17 | 253: Mohelnice, žst 13:05, +13 |
| 13:20 Mírov → Mohelnice, SIEMENS AS 13:38 | 253: Mírov 13:34, +14 |
| 13:53 Mohelnice, Řepová, rozc. Mírov → Mohelnice, kino 14:06 | 241 Řepová: Mohelnice, Řepová, rozc. Mírov 13:53, +0 |
| 14:35 Mohelnice, žst → Mírov 15:00 | 253: Mohelnice, žst 14:35, +0 |
| 15:10 Mírov → Mohelnice, žst 15:30 | 253: Mírov 15:04, -6 |
| 15:30 Mohelnice, žst → Mírov 15:55 | 253: Mohelnice, žst 16:05, +35 |
| 15:58 Mírov → Mohelnice, AS 16:15 | 253: Mírov 16:34, +36 |
| 17:10 Mohelnice, AS → Mírov 17:29 | 253: Mohelnice, žst 17:35, +33 |
| 17:30 Mírov → Mohelnice, SIEMENS AS 17:48 | 253: Mírov 18:04, +34 |
| 18:20 Mohelnice, AS → Mohelnice, Květín, náves 18:29 | 253: Mohelnice, žst 17:35, -37 |
| 18:29 Mohelnice, Květín, náves → Mohelnice, AS 18:38 | left off |

Slots no real trip of the line is nearest to: 253 Mohelnice, žst 19:05, 253 Mírov 12:04, 253 Mírov 19:34.

### MHD Zábřeh 1 – 936001

Read at the railway station: 13:00, 14:00, 15:00, 16:00, 17:00, 18:01, 19:00. Every 60 at :00 there. Two buses "A" and "B" of the draft are gone.

Buses 1 → 1. **MHD Zábřeh 1** every 60, 1 bus: Zábřeh, Skalička, rozc. 12:51 13:51 14:51 15:51 16:51 17:51 18:51 19:51 → Zábřeh, Skalička, rozc. (55 min).

| Real trip | Now |
|---|---|
| 12:53 Zábřeh, Skalička, rozc. → Zábřeh, Skalička, rozc. 13:46 | MHD Zábřeh 1: Zábřeh, Skalička, rozc. 12:51, -2 |
| 13:56 Zábřeh, NH → Zábřeh, Skalička, rozc. 14:46 | MHD Zábřeh 1: Zábřeh, Skalička, rozc. 13:51, +0 |
| 14:51 Zábřeh, Skalička, rozc. → Zábřeh, Skalička, rozc. 15:46 | MHD Zábřeh 1: Zábřeh, Skalička, rozc. 14:51, +0 |
| 15:53 Zábřeh, Skalička, rozc. → Zábřeh, Skalička, rozc. 16:42 | MHD Zábřeh 1: Zábřeh, Skalička, rozc. 15:51, -2 |
| 17:00 Zábřeh, žst → Zábřeh, Skalička, rozc. 17:44 | MHD Zábřeh 1: Zábřeh, Skalička, rozc. 16:51, +0 |
| 18:01 Zábřeh, žst → Zábřeh, Skalička, rozc. 18:45 | MHD Zábřeh 1: Zábřeh, Skalička, rozc. 17:51, -1 |
| 18:53 Zábřeh, Skalička, rozc. → Zábřeh, Skalička, rozc. 19:44 | MHD Zábřeh 1: Zábřeh, Skalička, rozc. 18:51, -2 |

Slots no real trip of the line is nearest to: MHD Zábřeh 1 Zábřeh, Skalička, rozc. 19:51.

### MHD Zábřeh 2 – 936002

Five real rounds on two roads, three by Krytý bazén and two by sídliště Výsluní: every 120 each, 1 bus. At the railway station :30, half an hour from line 1.

Buses 1 → 1. **MHD Zábřeh 2** every 120, 1 bus: Zábřeh, Skalička, rozc. 12:21 14:21 16:21 18:21 → Zábřeh, Skalička, rozc. (49 min); Zábřeh, Skalička, rozc. 13:21 15:21 17:21 19:21 → Zábřeh, Skalička, rozc. (49 min).

| Real trip | Now |
|---|---|
| 12:28 Zábřeh, Olomoucká → Zábřeh, Skalička, rozc. 13:10 | MHD Zábřeh 2: Zábřeh, Skalička, rozc. 12:21, +0 |
| 13:21 Zábřeh, Skalička, rozc. → Zábřeh, Skalička, rozc. 14:10 | MHD Zábřeh 2: Zábřeh, Skalička, rozc. 13:21, +0 |
| 14:31 Zábřeh, Skalička, rozc. → Zábřeh, Olomoucká 15:13 | MHD Zábřeh 2: Zábřeh, Skalička, rozc. 14:21, -10 |
| 15:28 Zábřeh, Olomoucká → Zábřeh, Olomoucká 16:03 | MHD Zábřeh 2: Zábřeh, Skalička, rozc. 15:21, +0 |
| 17:20 Zábřeh, Skalička, rozc. → Zábřeh, žst 18:00 | MHD Zábřeh 2: Zábřeh, Skalička, rozc. 17:21, +1 |

Slots no real trip of the line is nearest to: MHD Zábřeh 2 Zábřeh, Skalička, rozc. 16:21, MHD Zábřeh 2 Zábřeh, Skalička, rozc. 18:21, MHD Zábřeh 2 Zábřeh, Skalička, rozc. 19:21.

## Joins

None of the pairs is a through run: the export names no run-on for any licence of this page, and each pair happens once a day.

| Pair | Evidence 12:00-20:00 | Joined | Apart, every real trip typed | Now |
|---|---|---|---|---|
| 286 → 207 at Chromeč | once: in 14:30, out 14:35, both end / start there, licences 932 | 1 bus, 4 rows with a 30-minute empty run | 1 bus, 2 rows (207 Postřelmov); the 286 trip has its stops on 207 every 80 | apart |
| 289 → 275 at Dubicko, škola | once: in 14:22, out 14:31, both end / start there | 1 bus, 2 rows | 2 buses: the 13:45 needs a way back, the 14:31 a bus of its own (275 passes Dubicko 35 minutes earlier and later) | joined; Nový dvůr has no other bus |
| MHD Zábřeh 2 → 1 at the railway station | once: in 18:00, out 18:01 | 2 buses, 9 rows (bus A, bus B) | 2 buses, 2 rows | apart |
| 241 → 253 at Řepová, rozcestí Mírov | once: in 13:52, out 13:53, both end / start there | 1 bus, 2 rows | 2 buses, each with a made-up way back | joined (241 Řepová); Křemačov is short without it |
| 271 → 284 at Kamenná | no change of number: the 12:25 is the second half of the 271 from Zábřeh 11:40, on the road of 284 | 1 bus with the 16:05 | 2 buses | on 284 Úsov |

Other pairs that meet once (278 / 289 at Zábřeh 13:15 / 13:17, 253 → 250 at Mohelnice, kino 14:06 / 14:07, 203 → 212 at Leština 17:59 / 18:00): the lines are typed apart and the cards say nothing.

## SIEMENS

The real buses come in 13:24 – 13:46 and leave 14:25 – 14:40, so the shift changes at 14:00; a second, smaller wave is 17:22 – 17:48 in and 17:32 – 18:30 out. Minutes at SIEMENS, autobusová stanice, real → typed:

| Line | In before 14:00 | Out after the shift |
|---|---|---|
| 241 | 13:44 → 13:51 | 14:30 → 14:30 |
| 243 | 13:40 → 13:40 | 14:30 → 14:30 |
| 244 | 13:41 → 13:41 | 14:25, 17:32 → the same |
| 245 | 13:24 → 13:51 | 14:25 → 14:25; 18:30 → 18:25 |
| 246 | 13:38 → 13:38 | 14:25 → 14:25; 18:22 → 18:25 |
| 248 | 13:39 → 13:39 | 14:30 → 14:30 |
| 249 | 13:41 → 13:36 | 14:26 → 14:26; in 17:22 → 17:22 |
| 250 | 13:40 → 13:40 | 14:38 → 14:40 |
| 251 Líšnice | – | 14:25, 18:10 → the same |
| 252 | 13:34 → 13:34 | 14:34 → 14:34 |
| 253 | 13:38 → 13:55 | 14:40 → 14:40; in 17:48 → 16:55, 18:25 |
| 275 | 13:43 → 13:45 | 14:32 → 14:32 |

## Checks

- `authoring/check_design.py`: no real trip typed twice, every line runs six days with its buses and no slot is left empty, no stop pair that no real trip makes, all typed values (real − 61) mod every, at Klopina on 272 (real − 60). Turns under 2 minutes: 291 at Heroltice, 273 Písařov at the school, 252 Lukavice, 283 at Štíty, 241 Řepová at Řepová and 250 at Hradečná (13:14 / 13:15), all the real turn of one bus (same stop, 0 to 1 minute, one-to-one); 242 is listed because the other bus leaves in the minute this one comes.
- `simplify_check`: LIMIT 0, STOPS lists stops Olomoucko serves, stops only spelled differently now (č. 127, č. 4, restaurace STOP) and Zábřeh, Strejcova. SWITCH lists the two lines with two numbers (Joins). THIN 272 and 276: trips of two parts of the road typed as one (Klopina – Troubelice – Kamenná; Hněvkov – Zábřeh – Maletín); 283: the 15:46 Bušín – Jakubovice, left out.
- `thin_both`: only 241 Řepová – Mírov (the evening trips by Mírov; 253 and 289 serve Mírov).
- `village_check` on this page: Troubelice 12 → 8, because two real trips of 272 (to Troubelice and on) are one row; the bus is there as often as really.
- Count per part-village and direction with all pages of the kraj (`registers/PLK/settle_check.py`): two rows it shows are counting effects, checked by hand. Zábřeh, Skalička from the town 14 real, 21 typed, to the town 11 and 21: the town rounds start and end there and the script counts only the first call. Kamenná, Veleboř and Rohle from Uničov 2 and 2: the row is split at the timing point in Klopina. Otherwise short of the real number is only what is left out on purpose: Vyšehorky to Mohelnice (251, 13:16), Bohutín from Zábřeh 1 of 2 (286, 15:05), Bouzov, Podolí and Hrabí from Loštice (244, 16:20), Hrabová and Police from Zvole 1 of 2 (252, 18:25), Lukavice, papírny direct to Zábřeh 1 of 2 (289, 14:17), and trips that leave before 12:00 or belong to other pages (871, 883, 301 – 309, 206, 327).
- Mean waits on 42 roads by hand: longer than really only Zábřeh – Leština (26 → 32).
- `double_check`: no pair. `spacing_check` with Šumpersko, Olomoucko, Svitavsko and Orlickoústecko: no pair of this page but 241 + 245 inside Mohelnice (bus station – SIEMENS).
- `audit-step4`: the interval rows fail by design (bent minutes, two-hour window); the exact rows pass, except where a fill-in slot stands (212 Zábřeh 19:35, 280 14:37, 250 18:55, 251 Líšnice read at SIEMENS) and FEWER, where the other trips are on the sister line.
- `audit-branch`, `audit-path`: the ends named on the cards (280 bus station, 286 Chromeč, 244 Podolí).
- `audit-passing`: trips more than 3 minutes from a slot, as listed line by line above.

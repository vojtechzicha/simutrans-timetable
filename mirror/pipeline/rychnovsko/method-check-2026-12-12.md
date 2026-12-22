# Method check, Rychnovsko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. Every licence of `scope.json` was read from the version valid on the day; the trip counts, licences of one line counted together, equal `scope.json`. Every trip of the day also runs on 14, 16, 17 and 18 Dec and in the week of 11 Jan 2027, except the 271 at 14:42 / 15:06 (Monday to Thursday) and MHD Kostelec (new timetable from 1 Jan 2027). 661210 and 661211 each have two versions valid on the same dates; the two are identical table by table. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 46 lines: 37 with Simutrans lines, 665273 on the card of 665271, unmodelled 209, 217, 223, 266, 305, 338, 665275, 665285. 48 Simutrans lines, 61 buses.
- 123 timed legs: 123 pass Step 4 in their window, 0 do not.
- Coverage: 608 stops served 13:00-19:00, 577 on a line here, 2 on Orlickoústecko lines (Hradec Králové, Silnice on 991 (Orlickoústecko sheet), Záměl, prodejna on 931 Česká Třebová (Orlickoústecko sheet)), 29 listed with their reason (below).
- branch_check: 1 flag (beyond 202; 202: two window trips run on 2 minutes to the hospital). path_check: none. passing_check: EACH WAY on 309, 240; ONE WAY on 225, 202, 204, 206, 207, 264, 205, 313, 222. Each is explained under its line.
- Typed slots of 13:00-19:00 with no real trip within 3 min: 26 (listed below; each is on its card as approximate). Real trips typed by two slots: none.
- The longest stop list has 92 entries (331 Ohnišov; the limit is 255).
- No owner checks: every choice is settled by a rule.
- Read in each line's own model hour (no hand anchor or window), 6 legs do not pass Step 4; each is explained under its line:
  - 111 111, from Dobruška, autobusová stanice: window 15:30-17:30, slots 16:23 17:23(-), real 16:23
  - 263 263, from Česká Skalice, náměstí: window 13:20-15:20, slots 14:37(-), real 14:41
  - 208 208, from Rychnov nad Kněžnou, nemocnice: window 15:30-17:30, slots 17:02(-), real none
  - 261 261, from Rychnov nad Kněžnou, železniční stanice: window 13:30-15:30, slots 14:25(-), real 14:10
  - 261 261, from Opočno, náměstí: window 13:30-15:30, slots 15:01(-), real 15:06
  - 665281 MHD Rychnov 665281, from Vamberk, Merklovice, točna: window 15:30-17:30, slots 15:56 16:56(-), real 15:56

Empty slots 13:00-19:00:

- 111 111, Dobruška, autobusová stanice: 17:23
- 111 111, Hradec Králové, Terminál HD: 17:30
- 111 111, Hradec Králové, Terminál HD: 18:30
- 263 263, Česká Skalice, náměstí: 14:37
- 262 262, Dobruška, autobusová stanice: 18:42
- 262 262, Olešnice v Orlických horách, náměstí: 13:39
- 313 313, Jaroměř, pod náměstím: 13:25
- 201 201, Rychnov nad Kněžnou, nemocnice: 13:14
- 201 201, Rokytnice v Orlických horách, železniční stanice: 14:05
- 201 201, Rokytnice v Orlických horách, železniční stanice: 18:05
- 201 201 Pěčín, Rychnov nad Kněžnou, nemocnice: 14:10
- 201 201 Pěčín, Rokytnice v Orlických horách, železniční stanice: 15:05
- 203 203, Rychnov nad Kněžnou, střed: 18:10
- 208 208, Rychnov nad Kněžnou, nemocnice: 17:02
- 208 208, Kostelec nad Orlicí, náměstí: 18:30
- 225 225, Deštné v Orlických horách, Zákoutí hotel Orlice: 18:54
- 261 261, Rychnov nad Kněžnou, železniční stanice: 14:25
- 261 261, Opočno, náměstí: 15:01
- 222 222, Kostelec nad Orlicí, náměstí: 17:42
- 222 222, Kostelec nad Orlicí, náměstí: 18:42
- 222 222, Choceň, železniční stanice: 17:33
- 665281 MHD Rychnov 665281, Rychnov nad Kněžnou, železniční stanice: 13:27
- 665281 MHD Rychnov 665281, Rychnov nad Kněžnou, železniční stanice: 18:27
- 665281 MHD Rychnov 665281, Vamberk, Merklovice, točna: 13:56
- 665281 MHD Rychnov 665281, Vamberk, Merklovice, točna: 16:56
- 665281 MHD Rychnov 665281, Vamberk, Merklovice, točna: 18:56

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 111 | 480 | 3 | 1.75 | 2 (from 13:00) | 67 |
| 263 + 111 Pohoří | 480 | 1 | 0.38 | 2 (from 13:00) | 66 |
| 263 | 120 | 2 | 1 | 3 (from 13:20) | 47 |
| 262 | 120 | 1 | 1 | 2.5 (from 13:40) | 44 |
| 262 B | 480 | 1 | 0.5 | 2.5 (from 13:40) | 44 |
| 264 | 480 | 1 | 0.5 | 3 (from 13:40) | 51 |
| 264 Deštné | 480 | 2 | 0.75 | 3 (from 13:40) | 38 |
| 267 | 480 | 1 | 0.5 | 1.5 (from 13:30) | 18 |
| 313 | 120 | 2 | 1 | 2.5 (from 13:00) | 55 |
| 331 | 480 | 1 | 0.5 | 2 (from 13:40) | 55 |
| 331 Ohnišov | 480 | 1 | 0.5 | 2 (from 13:40) | 57 |
| 309 | 480 | 3 | 1.25 | 4.5 (from 13:10) | 75 |
| 309 B | 480 | 2 | 0.5 | 4.5 (from 13:10) | 80 |
| 309 Vysokov | 480 | 1 | 0.25 | 4.5 (from 13:10) | 84 |
| 201 | 120 | 1 | 1 | 2.5 (from 14:10) | 46 |
| 201 Pěčín | 120 | 1 | 1 | 2.5 (from 14:10) | 40 |
| 202 | 480 | 2 | 1.25 | 2 (from 13:00) | 41 |
| 203 | 120 | 1 | 1 | 1 (from 13:00) | 49 |
| 204 | 480 | 1 | 0.25 | 2 (from 13:00) | 34 |
| 205 | 480 | 1 | 0.5 | 1.5 (from 13:30) | 62 |
| 206 | 480 | 1 | 0.5 | 1.5 (from 15:40) | 31 |
| 207 | 480 | 1 | 0.25 | 2.5 (from 13:10) | 39 |
| 208 | 120 | 1 | 1 | 1.5 (from 13:00) | 26 |
| 219 | 480 | 1 | 0.25 | 1 (from 13:00) | 30 |
| 220 | 480 | 1 | 0.25 | 2.5 (from 13:10) | 34 |
| 225 | 120 | 2 | 1 | 3.5 (from 13:00) | 95 |
| 260 | 240 | 1 | 0.5 | 4 (from 13:20) | 63 |
| 260 Dobré | 480 | 1 | 0.75 | 4 (from 13:20) | 25 |
| 261 | 120 | 1 | 1 | 3 (from 13:00) | 34 |
| 261 Trnov | 480 | 1 | 0.25 | 3 (from 13:00) | 22 |
| 261 Škoda | 480 | 1 | 0.25 | 3 (from 13:00) | 20 |
| 265 | 480 | 2 | 0.5 | 2 (from 13:00) | 47 |
| 265 Ježkovice | 480 | 2 | 0.5 | 2 (from 13:00) | 52 |
| 931 | 240 | 1 | 0.5 | 1.5 (from 13:30) | 81 |
| 115 | 480 | 1 | 0.25 | 1 (from 13:00) | 94 |
| 221 | 240 | 1 | 0.25 | 1 (from 13:00) | 42 |
| 222 | 60 | 2 | 2 | 2.5 (from 13:00) | 45 |
| 227 | 480 | 1 | 0.75 | 2 (from 14:00) | 32 |
| 210 | 480 | 1 | 0.75 | 2 (from 13:50) | 38 |
| 211 | 480 | 1 | 0.75 | 1 (from 13:00) | 31 |
| 270 | 480 | 1 | 0.25 | 1 (from 13:00) | 21 |
| 240 | 480 | 1 | 0.5 | 2.5 (from 13:50) | 72 |
| 981 | 480 | 1 | 0.75 | 2 (from 13:00) | 36 |
| MHD Rychnov 665281 | 60 | 1 | 2 | 2.5 (from 14:00) | 31 |
| MHD Rychnov 665282 | 480 | 1 | 1 | 2 (from 13:10) | 21 |
| MHD Rychnov 665283 | 480 | 1 | 0.38 | 1.5 (from 13:00) | 30 |
| MHD Kostelec nad Orlicí | 480 | 1 | 0.25 | 0.5 (from 13:00) | 85 |
| MHD Týniště 271 + 273 | 480 | 1 | 1.38 | 2.5 (from 13:10) | 17 |

## Buses that change line

Every terminus was read: Navaznosti.txt "M" rows of every licence of the export that names a line here (resolved on the day: both trips must run), arrivals of one line followed by departures of another at every shared terminus 12:00-19:30, stops where one line only arrives and another only leaves, and the national list `cr-plan/data/derived/interline.json`. Rychnov, Kostelec, Dobruška, Týniště and Opočno are hubs where many lines turn; there a pair counts only with an M row or if no other line fits as well.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 263 → 111 | České Meziříčí, autobusová stanice | M row: 263 trip 21 (Dobruška 15:10 through Pohoří, 15:32) → 111 trip 29 (15:34 → Hradec Králové 16:23). Once; it is 111's 15:23 hour, and Pohoří has no other afternoon bus. | Yes: 263 + 111 Pohoří every 480, back as the 111 at 16:30; 111 has seven slots in eight hours. |
| 271 ⇄ 273 | Týniště nad Orlicí, náměstí | All afternoon one line arrives and the other leaves 0 to 3 minutes later (13:00 – 16:03), never both. | Yes: one circuit, 1 bus. |
| 219 → 665282 hour | Rychnov, železniční stanice / Lukavice, horní | 219 16:27 / 16:50 to Lukavice runs in the hour the town line leaves free, same road, same operator. | Yes: typed in MHD Rychnov 665282. |
| 206, 207, 260 inside | Kačerov; Libel; Skuhrov, Brocná | M rows inside one line: one trip cut in two. | 206 one loop, Kačerov untimed; 207 loop and 260 Brocná are off the pattern (stops on the lines). |
| 201 → 205 | Rokytnice, Nebeská Rybná, konečná | M row: 201 trip 33 (Rokytnice 15:15 → 15:26) → 205 trip 15 (15:27 → Rychnov 15:55). Once a day; the Pěčín bus's 15:05 hour. | No: a sentence on both cards; Hamernice and Kunčina Ves, Kovárna listed. |
| 204 → 225 | Rychnov, střed | M row: 204 trip 16 (Osečnice 16:05 → 16:39) → 225 trip 45 (16:43 → Častolovice 17:13). Once. | No: sentence on 204 and 225. |
| 204 → 260 → 204 → 261 | Skuhrov, nákupní středisko; Solnice, náměstí | 204 arrives 14:00, 260 (Brocná) leaves 14:04; 260 arrives Solnice 14:22, 204 leaves 14:32; 204 arrives 15:20, 261 leaves 15:36. One arrives / one leaves, once each. | No: sentence on 204. |
| 313 ⇄ 330 (Náchodsko) | Jaroměř, Terminál HD / pod náměstím | M rows: 313 13:40 → 330 14:30; 330 14:50 → 313 15:25; 330 16:10 → 313 16:20 (to Jasenná); 330 18:50 → 313 19:25; morning 330 4:50 → 313 5:25, 313 5:40 → 330 6:25, 330 8:50 → 313 9:25. 313's 15:40 and 17:40 and 330's other rounds do not run through; 330 has its own every-120 round. | No: not every bus; sentence on 313; reported to Náchodsko. |
| 314 → 313 (Náchodsko) | Jaroměř, pod náměstím | M row: 314 14:00 → 313 14:24 (to České Meziříčí). Once. | No. |
| 267 → 330, 333 → 267 (Náchodsko) | Nové Město, náměstí Republiky; Slza | M rows: 267 13:42 → 330 14:02; 333 13:40 → 267 14:15. Once each. | No: sentence on 267. |
| 337 → 331 (Náchodsko) | Nové Město, Náchodská | M row: 337 Dobruška 14:10 → 331 14:33 (by Ohnišov to Deštné). Once. | No: sentence on 331; the 331 Ohnišov circuit starts at Náchodská 14:33. |
| 308 → 262 (Náchodsko) | Nový Hrádek, náměstí | M row: 308 Náchod 14:50 → 262 15:26. Once. | No: sentence on 262. |
| 261 ⇄ 210 | Voděrady, náves | M rows: 261 Dobruška 20:38 → 210 21:01 to Rychnov; 210 22:12 → 261 22:47 to Opočno. Evening only. | No. |
| 209 → 208, 217 → 209, 211 → 210, 270 → 210, 265 → 207, 203 ⇄ 227, 115 → 225, 225 → 240, 208 → 309, 338 → 309, 262 → 111, 240 → 243 | various | M rows, morning or night only. | No. |
| 111 → 264, 240 → 201 | Dobruška; Rokytnice | M rows in the export, but the trips do not run on Tuesday (weekend ski buses). | No. |
| 210 / 225 → 261 → 210 / 225 | Kvasiny, Škoda Auto | 210 and 225 arrive 13:30, 261 leaves 13:34 and returns 14:15, 210 and 225 leave 14:25. Two lines fit equally, no M row. | No: a pair without evidence stays apart. |
| 818 → 222 (Svitavsko) | Choceň, železniční stanice | interline T: 4 of 4 arrivals, 4 minutes. Another operator; Choceň is a railway hub. | No. |
| 202 → 963, 970, 980 (Orlickoústecko) | Žamberk, autobusové nádraží | interline T, 7 to 10 minutes. Another operator; three lines fit. | No. |
| 240 → 902 (Orlickoústecko) | Rokytnice, železniční stanice | interline T, 5 minutes. Another operator; 902 turns there on its own. | No. |
| 111 → 611105 (Hradecko · Jičínsko) | Hradec Králové, Terminál HD | interline T, 2 minutes. Big terminal, many lines fit. | No. |

## Line by line

### 111 111 Dobruška-Opočno-Č.Meziříčí-Jílovice-Hr.Králové

Dobruška → Hradec Králové :23 (12:23, 13:23, 14:23, 16:23, 18:23; none at 17:23), Hradec Králové → Dobruška :30 (12:30 – 16:30, then 17:35 and 18:35). Navaznosti M: 263 trip 21 (Dobruška 15:10 through Pohoří, České Meziříčí 15:32) runs on as 111 trip 29 (České Meziříčí 15:34 → Hradec Králové 16:23): that is the 15:23 hour, by Pohoří, whose four stops have no other afternoon bus. Step 5 (Ex4): 111 every 480 with seven hourly slots each way, and 263 + 111 Pohoří every 480 in the eighth (Dobruška 15:10, back the 16:30 from Hradec Králové; České Meziříčí untimed, the bus waits 2 minutes and keeps going). Hourly :23 would type a 15:23 that does not run. Dobruška 17:23 and 19:23 have no real trip (approximate); Hradec Králové 17:30 and 18:30 stand for 17:35 and 18:35 (5 minutes). 3 + 1 buses.

- **111**, every 480, 3 buses, window 14:00-16:00
  - Dobruška, autobusová stanice → Hradec Králové, Terminál HD: ok; slots 14:23, real 14:23; exact / within 3 / all 9 / 9 / 12; 60 min; typed 22 82 142 202 262 322 442
  - Hradec Králové, Terminál HD → Dobruška, autobusová stanice: ok; slots 14:30 15:30, real 14:30 15:30; exact / within 3 / all 6 / 6 / 12; 67 min; typed 29 89 149 209 269 329 389
- **263 + 111 Pohoří**, every 480, 1 bus, window 14:00-16:00
  - Dobruška, autobusová stanice → České Meziříčí, autobusová stanice: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 2; 22 min; typed 369
  - České Meziříčí, autobusová stanice → Hradec Králové, Terminál HD: not timed (the bus runs on as 111)
  - Hradec Králové, Terminál HD → Dobruška, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 66 min; typed 449. Stands for the real 16:30

### 263 263 Dobruška-Opočno/Pohoří-Č.Meziříčí

Dobruška :35 and Česká Skalice :37 in even hours, both ends at once (12:35 – 18:35; Česká Skalice 14:41). Every 120, 2 buses, window 16:00 – 18:00 (both exact; the 14:37 slot is 4 minutes before the real 14:41). Dobruška – Opočno shorts 13:20 / 13:35 and 14:00 to Opočno, náměstí run on the line's road. The 15:10 through Pohoří is on the card of 111 (263 + 111 Pohoří).

- **263**, every 120, 2 buses, window 16:00-18:00
  - Dobruška, autobusová stanice → Česká Skalice, náměstí: ok; slots 16:35, real 16:35; exact / within 3 / all 5 / 5 / 6; 47 min; typed 94
  - Česká Skalice, náměstí → Dobruška, autobusová stanice: ok; slots 16:37, real 16:37; exact / within 3 / all 4 / 4 / 6; 44 min; typed 96

### 262 262 Dobruška-Val-Ohnišov-Nový Hrádek-Olešnice v Orl.h.

Dobruška :42 every hour from 13:42 (no 18:42), Olešnice 11:39, 12:31, 14:30, 15:39, 17:39, 19:39, Nový Hrádek 15:26 (Navaznosti M: the 308 Náchod 14:50 runs on as 262 trip 24; once, Náchodsko sheet). Read at Val, horní (passing check), the odd hours repeat too (13:42, 15:42, 17:42 out; 12:31, 14:30 back), so two lines: 262 every 120 (Dobruška even :42, Olešnice odd :39; one bus, real round 14:42 – 15:26 – 15:39 – 16:18 – 16:42) and 262 B every 480 with the real Dobruška 13:42, 15:42 and Olešnice 12:31, 14:30 (Olešnice has no 16:30, so every 120 would type a bus that does not run). The 17:42 out goes by Sněžné, Horalka and its bus stays at Olešnice: off the pattern, Horalka listed. Approximate in 262: Olešnice 13:39 and Dobruška 18:42 have no trip. 1 + 1 buses.

- **262**, every 120, 1 bus, window 14:00-16:00
  - Dobruška, autobusová stanice → Olešnice v Orlických horách, náměstí: ok; slots 14:42, real 14:42; exact / within 3 / all 3 / 3 / 7; 44 min; typed 101
  - Olešnice v Orlických horách, náměstí → Dobruška, autobusová stanice: ok; slots 15:39, real 15:39; exact / within 3 / all 4 / 4 / 7; 39 min; typed 38
- **262 B**, every 480, 1 bus, window 14:00-16:00
  - Dobruška, autobusová stanice → Olešnice v Orlických horách, náměstí: ok; slots 15:42, real 15:42; exact / within 3 / all 2 / 2 / 3; 44 min; typed 281 401
  - Olešnice v Orlických horách, náměstí → Dobruška, autobusová stanice: ok; slots 14:30, real 14:30; exact / within 3 / all 2 / 3 / 3; 35 min; typed 210 329

### 264 264 Orlické Záhoří-Deštné v Orl.h.-Dobruška-Třebechovice pod Orebem-Hradec Králové

Hradec Králové → Dobruška every hour at :47 (12:47 – 15:47, 16:50, 18:10), 12:47, 14:47 and 16:50 on to Deštné; → Hradec Králové only Dobruška 14:15, 17:20 and Deštné 14:36. Dobruška – Deštné up at :47 (13:47, 14:47, 15:47, 17:47, 19:47), down Deštné 12:36, 14:36, 15:36, 17:36. Buses sleep at Dobruška and Deštné (five leave Hradec Králové in the afternoon, three come back). No even interval passes either part. Split at Dobruška, each real trip in one Simutrans line only: 264 (Dobruška – Hradec Králové) every 480 with the real round 14:15 – 15:47 – 17:20 – 18:10, one bus; the 18:10 goes by Vysoký Újezd and Ledce, Klášter, the only afternoon bus there, so that leg has its own stops. 264 Deštné (Dobruška – Deštné) every 480 with Dobruška 14:47, 15:47, 17:47 (the 15:47 and 17:47 are the through buses from Hradec Králové at 14:47 and 16:50) and Deštné 14:36, 15:36, 17:36, two buses. Off the pattern: Hradec Králové 12:47 and 13:47, the Hradec Králové part of the 14:47 and 16:50 and the Dobruška – Hradec Králové part of the Deštné 14:36 (named on the card), Deštné 12:36, Dobruška 19:47. The Navaznosti M rows 111 → 264 at Dobruška run on weekends only.

- **264**, every 480, 1 bus, window 14:00-16:00
  - Dobruška, autobusová stanice → Hradec Králové, Terminál HD: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 2; 49 min; typed 314
  - Hradec Králové, Terminál HD → Dobruška, autobusová stanice: ok; slots 15:47, real 15:47; exact / within 3 / all 1 / 1 / 2; 50 min; typed 406
  - Dobruška, autobusová stanice → Hradec Králové, Terminál HD: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 45 min; typed 19. Stands for the real 17:20
  - Hradec Králové, Terminál HD → Dobruška, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 51 min; typed 69. Stands for the real 18:10
- **264 Deštné**, every 480, 2 buses, window 14:00-16:00
  - Dobruška, autobusová stanice → Deštné v Orlických horách, Zákoutí hotel Orlice: ok; slots 14:47 15:47, real 14:47 15:47; exact / within 3 / all 3 / 3 / 6; 38 min; typed 46 346 406
  - Deštné v Orlických horách, Zákoutí hotel Orlice → Dobruška, autobusová stanice: ok; slots 14:36 15:36, real 14:36 15:36; exact / within 3 / all 4 / 4 / 6; 37 min; typed 35 335 395

### 267 267 Nové Město n.Met.-Dobruška

Nové Město 12:40 (železniční stanice) and 14:15 (Slza; the 333 from Česká Skalice 13:40, M row), Dobruška 13:42 (ends at náměstí Republiky and runs on as 330 at 14:02 to Jaroměř, M row) and 15:25. Typed at Nové Město, náměstí Republiky, which all four pass: 12:45, 14:22 / 13:42, 15:25, every 480, one bus. No 120 phase fits both pairs.

- **267**, every 480, 1 bus, window 13:40-15:40
  - Nové Město nad Metují, náměstí Republiky → Dobruška, autobusová stanice: ok; slots 14:22, real 14:22; exact / within 3 / all 2 / 2 / 5; 18 min; typed 224 321
  - Dobruška, autobusová stanice → Nové Město nad Metují, náměstí Republiky: ok; slots 13:42 15:25, real 13:42 15:25; exact / within 3 / all 2 / 2 / 5; 18 min; typed 281 384

### 313 313 Dobruška-Opočno-Č. Meziříčí-Král. Lhota-Jasenná-Jaroměř

Dobruška :40 in odd hours (11:40 – 19:40, exact), Jaroměř, pod náměstím :25 in odd hours (15:25, 17:25, 19:25; 13:26 from Husova, 11:30 from the Terminál). Every 120, 2 buses; the Dobruška leg read at Jaroměř, Terminál HD, where the 13:40 ends (branch check ok). Short trips: Jaroměř, Na Obci 13:45 → Starý Ples → Jasenná, točna; Jaroměř 14:24 → České Meziříčí, back 14:56; Jaroměř 16:20 → Jasenná. Their Jaroměř and Jasenná stops are served all afternoon by 316, 312, 330 (Náchodsko) and 311, 112, 315 (Hradecko · Jičínsko): listed as coverage exceptions. Navaznosti M with 330 (Náchodsko): 313 13:40 → 330 14:30; 330 14:50 → 313 15:25; 330 16:10 → 313 16:20; 330 18:50 → 313 19:25; also 5:25, 6:25, 9:25; 314 14:00 → 313 14:24. Not every bus runs through (the 15:40 and 17:40 do not; 330 runs its own every-120 round Jaroměř :30 / Nové Město :50), so the lines stay apart and the card says so.

- **313**, every 120, 2 buses, window 14:30-16:30
  - Dobruška, autobusová stanice → Jaroměř, pod náměstím: ok; slots 15:40, real 15:40; exact / within 3 / all 8 / 8 / 8; 53 min; typed 39
  - Jaroměř, pod náměstím → Dobruška, autobusová stanice: ok; slots 15:25, real 15:25; exact / within 3 / all 5 / 5 / 5; 55 min; typed 24

### 331 331 Dobřany v Orl.h.-Deštné v Orl.h.

Nové Město :39 every hour from 13:39 (14:33 from Náchodská, none at 18:39), Deštné 12:27, 14:27, 15:35, 17:30, 19:35. Two buses: 331 every 480 with the real Deštné 12:27, 14:27 and Nové Město 13:39, 15:39 (every 120 would type Deštné 16:27 and 18:27, which do not run); 331 Ohnišov every 480 is the other bus's real round 14:33 – 15:30 – 15:35 – 16:22 – 16:39 – 17:30 – 17:30 – 18:22 (turn 0 at Deštné, lay 0). The 14:33 goes by Žďár, Ohnišov, Bačetín and Bystré, the only afternoon bus there; it is the 337 from Dobruška 14:10 (Navaznosti M, Náchodsko sheet). Nové Město 17:39 and 19:39 go out and their buses stay at Deštné: off the pattern.

- **331**, every 480, 1 bus, window 13:00-15:00
  - Nové Město nad Metují, železniční stanice → Deštné v Orlických horách, Zákoutí hotel Orlice: ok; slots 13:39, real 13:39 14:39; exact / within 3 / all 2 / 2 / 6; 46 min; typed 278 398
  - Deštné v Orlických horách, Zákoutí hotel Orlice → Nové Město nad Metují, železniční stanice: ok; slots 14:27, real 14:27; exact / within 3 / all 2 / 2 / 5; 55 min; typed 206 326
- **331 Ohnišov**, every 480, 1 bus, window 13:00-15:00
  - Nové Město nad Metují, Náchodská → Deštné v Orlických horách, Zákoutí hotel Orlice: ok; slots 14:33, real 14:33; exact / within 3 / all 1 / 1 / 1; 57 min; typed 332
  - Deštné v Orlických horách, Zákoutí hotel Orlice → Nové Město nad Metují, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 47 min; typed 394. Stands for the real 15:35
  - Nové Město nad Metují, železniční stanice → Deštné v Orlických horách, Zákoutí hotel Orlice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 51 min; typed 458. Stands for the real 16:39
  - Deštné v Orlických horách, Zákoutí hotel Orlice → Nové Město nad Metují, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 2; 52 min; typed 29. Stands for the real 9:30, 17:30

### 309 309 Náchod-Nové Město n.Met.-Dobruška-Rychnov n.Kněž.

Two carriers in one timetable (CDS Náchod 641309 / 642309, Transdev 661309 / 662309). Rychnov → Náchod 12:03, 12:33, 13:30, 14:04 (fast, not through Solnice, Ještětice), 14:12 (Škoda Auto), 14:39 (Vysokov), 15:05, 15:35, 16:03, 16:34 (Vysokov), 17:03, 18:08; Náchod → Rychnov 12:07 (Vysokov), 12:37, 13:02, 13:30, 14:00, 14:35, 15:00, 15:40, 16:15 (Vysokov), 16:40, 17:40, 18:40. Hourly :03 / :40 from 15:00, other minutes before. Every 60 leaves 13:03, 14:03, 13:40 and 14:40 empty, so: 309 every 480 with the hourly trips (Rychnov 12:03, 15:05, 16:03, 17:03, 18:08; Náchod 12:37, 15:40, 16:40, 17:40, 18:40), 3 buses; 309 B every 480 with Rychnov 13:30, 15:35 and Náchod 14:00, 15:00 (CDS buses), 2 buses; 309 Vysokov every 480, Rychnov 14:39 and Náchod 16:15 round Vysokov and Provodov (stops nobody else on this sheet serves), 1 bus. Off the pattern (passing check EACH WAY at Dobruška, all at other minutes): Rychnov 12:33, 14:04, 14:12, 16:34, Náchod 12:07, 13:02, 13:30 (by Slza and Náchodská), 14:35. Some trips also stop at Solnice, Ještětice, u Königů and Bílý Újezd, Hroška (17:03, 18:08); those stops are on 309 B.

- **309**, every 480, 3 buses, window 15:00-17:00
  - Rychnov nad Kněžnou, železniční stanice → Náchod, autobusová stanice: ok; slots 15:05 16:03, real 15:05 16:03; exact / within 3 / all 7 / 7 / 11; 75 min; typed 2 67 182 364 422
  - Náchod, autobusová stanice → Rychnov nad Kněžnou, železniční stanice: ok; slots 15:40 16:40, real 15:40 16:40; exact / within 3 / all 8 / 8 / 11; 75 min; typed 39 99 216 399 459
- **309 B**, every 480, 2 buses, window 15:00-17:00
  - Rychnov nad Kněžnou, železniční stanice → Náchod, autobusová stanice: ok; slots 15:35, real 15:35; exact / within 3 / all 2 / 2 / 7; 80 min; typed 269 394
  - Náchod, autobusová stanice → Rychnov nad Kněžnou, železniční stanice: ok; slots 15:00, real 15:00; exact / within 3 / all 2 / 2 / 7; 75 min; typed 299 359
- **309 Vysokov**, every 480, 1 bus, window 15:00-17:00
  - Rychnov nad Kněžnou, železniční stanice → Náchod, autobusová stanice: ok; slots no slot, real 16:34; exact / within 3 / all 1 / 1 / 3; 84 min; typed 338. Stands for the real 14:39
  - Náchod, autobusová stanice → Rychnov nad Kněžnou, železniční stanice: ok; slots 16:15, real 16:15; exact / within 3 / all 1 / 1 / 4; 80 min; typed 434

### 201 201 Rychnov n.Kn.-Javornice-Pěčín-Rokytnice v O.h.

Rychnov → Rokytnice hourly, by turns: through Slatina in odd hours (13:05, 15:14, 17:14, 19:25), through Pěčín in even hours (12:08, 14:15, 16:10, 18:10). Rokytnice → Rychnov: through Slatina 12:05, 16:05; through Pěčín 13:05, 14:10, 17:05. The buses keep to their hour: the Pěčín bus Rychnov :10 even → Rokytnice :50 → :05 odd → Rychnov :41; the Slatina bus Rychnov :14 odd → Rokytnice :00 → :05 even → Rychnov :45. Two lines every 120, 1 bus each, window 15:30 – 17:30, all exact. Approximate: 201 Rychnov 13:14 (real 13:05), Rokytnice 14:05 (the 14:10 goes through Pěčín) and 18:05 (none); 201 Pěčín Rychnov 14:10 (14:15), Rokytnice 15:05: the Pěčín bus leaves at 15:15 only to Nebeská Rybná and runs on as 205 15:27 to Rychnov (Navaznosti M, once). Hamernice and Kunčina Ves, Kovárna are served only by that through trip: listed. Morning M 240 → 201 at Rokytnice does not run on the day.

- **201**, every 120, 1 bus, window 15:30-17:30
  - Rychnov nad Kněžnou, nemocnice → Rokytnice v Orlických horách, železniční stanice: ok; slots 17:14, real 17:14; exact / within 3 / all 2 / 2 / 6; 46 min; typed 13
  - Rokytnice v Orlických horách, železniční stanice → Rychnov nad Kněžnou, nemocnice: ok; slots 16:05, real 16:05; exact / within 3 / all 3 / 3 / 6; 40 min; typed 64
- **201 Pěčín**, every 120, 1 bus, window 15:30-17:30
  - Rychnov nad Kněžnou, nemocnice → Rokytnice v Orlických horách, železniční stanice: ok; slots 16:10, real 16:10; exact / within 3 / all 2 / 3 / 6; 40 min; typed 69
  - Rokytnice v Orlických horách, železniční stanice → Rychnov nad Kněžnou, nemocnice: ok; slots 17:05, real 17:05; exact / within 3 / all 3 / 3 / 5; 36 min; typed 4

### 202 202 Rychnov n.Kněž.-Javornice-Slatina n.Zd.-Žamberk

Rychnov (střed, most from the hospital 2 minutes before) 13:40, 14:44, 15:44, 17:44, 18:44, Žamberk 13:35, 14:38, 15:35, 17:35, 19:35 (to the station). Hourly but no bus at 16:xx and 12:xx: every 60 would type 12:42, 16:42, 12:35, 16:35. Every 480 with the five real trips each way, 2 buses. Branch check "beyond": two window trips run on 2 minutes to the hospital (passing check ONE WAY at nemocnice: the same trips); the hospital is on 201, 205, 206. Interline candidates at Žamberk (202 → 963, 970, 980 of Orlickoústecko, 7 to 10 minutes): another operator (BusLine), several lines fit, no M row: no pair.

- **202**, every 480, 2 buses, window 14:30-16:30
  - Rychnov nad Kněžnou, střed → Žamberk, autobusové nádraží: ok; slots 14:44 15:44, real 14:44 15:44; exact / within 3 / all 5 / 6 / 8; 41 min; typed 43 103 279 343 403
  - Žamberk, autobusové nádraží → Rychnov nad Kněžnou, střed: ok; slots 14:38 15:35, real 14:38 15:35; exact / within 3 / all 5 / 6 / 8; 40 min; typed 34 154 274 337 394

### 203 203 Borovnice-Lhoty u Potštejna-Sudslava-Potštejn-Vamberk-Rychnov n.Kněž.

One bus every two hours: Rychnov, střed :10 even (12:04 from the hospital, 14:10, 16:10), Borovnice :01 odd (13:01, 15:01, 17:01 to Vamberk only). Every 120, window 13:30 – 15:30, exact; the Borovnice leg is read at Vamberk, so the 17:01, which ends there, is its 17:01 slot. The bus comes back from Vamberk at 18:26: the 18:10 slot has no trip (end of the service). Morning M rows with 227 at Borovnice only.

- **203**, every 120, 1 bus, window 13:30-15:30
  - Rychnov nad Kněžnou, střed → Borovnice, Přestavlky: ok; slots 14:10, real 14:10; exact / within 3 / all 2 / 2 / 5; 48 min; typed 69
  - Borovnice, Přestavlky → Rychnov nad Kněžnou, střed: ok; slots 15:01, real 15:01; exact / within 3 / all 3 / 4 / 5; 49 min; typed 0

### 204 204 Rychnov n.Kněž.-Solnice-Kvasiny-Skuhrov n.Bělou-Osečnice

Rychnov 13:02, 15:15, 17:07 to Osečnice, back 16:05 (to Rychnov, střed; Navaznosti M: runs on as 225 16:43 to Častolovice, once). Buses sleep at Osečnice. Short trips Osečnice – Skuhrov 13:48, Solnice – Osečnice 14:32, Osečnice – Solnice 14:57 on the same road. One real bus: 13:02 → Osečnice → 13:48 to Skuhrov, nákupní středisko 14:00 → 260 (Brocná) 14:04 → Solnice 14:22 → 204 14:32 → 14:57 → Solnice 15:20 → 261 15:36 to Opočno: only one stop arrives / one leaves each time, once a day; a sentence on the card. Every 480, Rychnov, střed 15:20 (the 15:15) and Osečnice 16:05, 1 bus. Off: 13:02 and 17:07 out (at Osečnice 3 out, 1 back; the 17:07 bus stays there), the shorts.

- **204**, every 480, 1 bus, window 14:30-16:30
  - Rychnov nad Kněžnou, střed → Osečnice, Lomy: ok; slots 15:20, real 15:20; exact / within 3 / all 1 / 1 / 3; 33 min; typed 379
  - Osečnice, Lomy → Rychnov nad Kněžnou, střed: ok; slots 16:05, real 16:05; exact / within 3 / all 1 / 1 / 4; 34 min; typed 424

### 205 205 Zdobnice-Rychnov n.Kněž.

One bus: Rychnov 13:00 (hospital) → Dlouhá Ves, Jahodov, Javornice, Liberk, Nebeská Rybná → Zdobnice 14:05; 14:08 → Liberk, Javornice, Jaroslav → Rychnov 14:45; 15:10 (střed) the long road → 16:12; 16:17 → 16:50; 17:15 the short road → 18:04 (the bus stays). Rychnov 13:00 / 15:10 and Zdobnice 14:08 / 16:17 are 130 and 129 minutes apart: every 120 is 5 to 10 minutes off. Every 480 with the real four, typed at Rychnov, střed (13:02, 15:10), exact, 1 bus. The 15:27 from Nebeská Rybná is the 201 bus (Navaznosti M).

- **205**, every 480, 1 bus, window 15:30-17:30
  - Rychnov nad Kněžnou, střed → Zdobnice, hotel: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 2; 62 min; typed 241 369. Stands for the real 13:02, 15:10
  - Zdobnice, hotel → Rychnov nad Kněžnou, střed: ok; slots 16:17, real 16:17; exact / within 3 / all 2 / 2 / 4; 35 min; typed 307 436

### 206 206 Rychnov n.Kněž.-Javornice-Liberk-Zdobnice,Kačerov

A loop: Rychnov 13:00 (hospital, 13:06 station), 15:08 (střed, 15:12 station), 17:08 (station) through Javornice and Liberk, obecní úřad to Kačerov, back at once (Navaznosti M rows inside 206, 1 minute at Kačerov) through Kunčina Ves, Rampuše and Liberk, Hláska. One Simutrans line, Kačerov untimed (lay 0), every 480 with 13:06, 15:12, 17:08 at the station (every 120 at :08 is 4 minutes off the 15:12), 1 bus. Passing check ONE WAY at Kunčina Ves: the three returns, which are the untimed second half of the loop.

- **206**, every 480, 1 bus, window 15:30-17:30
  - Rychnov nad Kněžnou, železniční stanice → Zdobnice, Kačerov, odbočka Prorubky: ok; slots 17:08, real 17:08; exact / within 3 / all 3 / 3 / 5; 29 min; typed 7 245 371
  - Zdobnice, Kačerov, odbočka Prorubky → Rychnov nad Kněžnou, železniční stanice: not timed

### 207 207 Rychnov n.Kněž.-Lipovka-Litohrady-Černíkovice-Lično-Libel-Častolovice-Kostelec n.Orl.

Rychnov 15:02 and 17:07 to Častolovice, back 16:25; loop Rychnov 14:10 → Černíkovice → Lično → Libel 14:52 → (Navaznosti M inside 207) 14:53 → Lokot → Rychnov, střed 15:02; Lično 13:24 → Kostelec; Kostelec 14:12 → Rychnov. One bus 15:02 – 16:25: every 480 exact. The 17:07 bus stays at Častolovice. Off (passing check ONE WAY at Třebešov): 13:24, 14:10 loop, 14:12, 17:07; Lipovka, bytovky has only the loop and the town line's 12:24: listed. Morning M 265 → 207 at Třebešov only.

- **207**, every 480, 1 bus, window 13:20-15:20
  - Rychnov nad Kněžnou, železniční stanice → Častolovice, železniční stanice: ok; slots 15:02, real 15:02; exact / within 3 / all 1 / 1 / 4; 39 min; typed 361
  - Častolovice, železniční stanice → Rychnov nad Kněžnou, železniční stanice: ok; slots no slot, real 14:22; exact / within 3 / all 1 / 1 / 4; 35 min; typed 444. Stands for the real 16:25

### 208 208 Kvasiny-Rychnov n.Kněž.-Vamberk-Kostelec n.Orl.

Rychnov 13:02 and 15:02 to Kostelec, Kostelec 14:02, 14:32, 16:30 (evening 19:17, 20:32, 21:17, 22:05). One bus every 120: Rychnov :02 odd, Kostelec :30 even (14:32, 16:30; round 26 + 25 minutes). The 14:02 from Kostelec is another bus: off. Window 13:30 – 15:30 exact; Rychnov 17:02 and Kostelec 18:30 have no trip (end of the afternoon). Its road is also 115's, but 208 is a line of 18 trips, not a sparse variant.

- **208**, every 120, 1 bus, window 13:30-15:30
  - Rychnov nad Kněžnou, nemocnice → Kostelec nad Orlicí, náměstí: ok; slots 15:02, real 15:02; exact / within 3 / all 2 / 2 / 7; 26 min; typed 1
  - Kostelec nad Orlicí, náměstí → Rychnov nad Kněžnou, nemocnice: ok; slots 14:30, real 14:02 14:32; exact / within 3 / all 1 / 2 / 5; 25 min; typed 89

### 219 219 Rychnov n.Kněž.-Lukavice-Kvasiny

Rychnov – Lukavice – Kvasiny, zámek: Rychnov 5:03, 13:00, 21:02, Kvasiny 6:21, 14:21, 22:20 – shift times, every 480 (13:00 exact, 21:02 and 5:03 within 3), 1 bus. The 16:27 and 20:05 to Lukavice, horní and back are the town line's road and hour: they are typed in MHD Rychnov 665282 (leg read from both licences), not here.

- **219**, every 480, 1 bus, window 15:30-17:30
  - Rychnov nad Kněžnou, železniční stanice → Kvasiny, zámek: ok; slots no slot, real none; exact / within 3 / all 1 / 3 / 3; 30 min; typed 239. Stands for the real 5:03, 13:00, 21:02
  - Kvasiny, zámek → Rychnov nad Kněžnou, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 2; 26 min; typed 320. Stands for the real 6:21, 14:21

### 220 220 Rychnov n.Kn.-Synkov-Slemeno-Kostelec n.O.

Rychnov 13:27 and 14:25 to Kostelec, Kostelec 15:00 to Rychnov; Častolovice 13:30 → Hřibiny-Ledská, Paseky → 13:44. One bus 14:25 – 15:00: every 480, exact. 13:27 off. Paseky and Častolovice, škola have only the short at 13:30: listed (roadside stops; Hřibiny-Ledská's other stops on 221).

- **220**, every 480, 1 bus, window 13:20-15:20
  - Rychnov nad Kněžnou, nemocnice → Kostelec nad Orlicí, náměstí: ok; slots 14:25, real 13:27 14:25; exact / within 3 / all 1 / 1 / 2; 34 min; typed 324
  - Kostelec nad Orlicí, náměstí → Rychnov nad Kněžnou, železniční stanice: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 3; 34 min; typed 359

### 225 225 Deštné v O.h.-Skuhrov n.B.-Rychnov n.Kn.-Kostelec n.O.-Častolovice

Častolovice → Rychnov hourly :48 (12:45 to Škoda Auto, 13:48 to Deštné, Národní dům, 14:48, 15:48 to Rychnov only, 16:48, 18:48), on to Deštné at 14:48, 16:48, 18:48; Deštné 14:54 and 16:54 through to Častolovice, 13:52 and 17:54 to Rychnov; Rychnov 13:17 up. Every 120 Častolovice :48 / Deštné :54 even, 2 buses, window 14:30 – 16:30 exact (12:48 and 12:54 have no trip; 18:54 none). The trips that start or end at Rychnov (13:17, 13:52, 17:54) are a sparse short working whose stops are all on 225: Step 8, listed (passing check ONE WAY at Rychnov). Shorts Rychnov – Častolovice (12:38, 13:38, 15:48 back, 18:35 to Kostelec) and the Škoda shift trips (12:45, 14:25; Škoda Auto is on 261 Škoda) off. The 16:43 from Rychnov, střed is the 204 bus (M).

- **225**, every 120, 2 buses, window 14:30-16:30
  - Častolovice, železniční stanice → Deštné v Orlických horách, Zákoutí hotel Orlice: ok; slots 14:48, real 14:48; exact / within 3 / all 3 / 3 / 3; 95 min; typed 107
  - Deštné v Orlických horách, Zákoutí hotel Orlice → Častolovice, železniční stanice: ok; slots 14:54, real 14:54; exact / within 3 / all 2 / 2 / 3; 79 min; typed 113

### 260 260 Rychnov n.K.-Solnice-Skuhrov n.Bělou-Dobré-Dobruška

Rychnov :15 even to Dobruška (12:15, 14:15, 16:15, 18:15, exact every 120). From Dobruška 12:35, 15:12 (through Podbřezí), 16:40 (not through Skuhrov and Kvasiny), 20:40. Buses sleep at Dobruška; the Rychnov side has more departures. At the inbound rate: every 240, Rychnov 14:15 / 18:15 and Dobruška 16:40 / 20:40 (also 4:40, 22:15 exact), 1 bus; the Dobruška leg takes the main road of the 20:40, the card names the 16:40's short road. 260 Dobré: one bus's real afternoon from Dobruška 13:30 Rovné – 14:03 – 14:50 Dobré – 15:12 through Podbřezí – 15:45 Rovné – 16:10, every 480, all exact (Rovné and Podbřezí have no other line). Off: Rychnov 12:15, 16:15, Dobruška 12:35, 15:12 to Rychnov, 17:45 to Dobré. The 14:04 Skuhrov – Brocná – Solnice (M inside 260) is the 204 bus. Branch check: none.

- **260**, every 240, 1 bus, window 13:30-15:30
  - Rychnov nad Kněžnou, železniční stanice → Dobruška, autobusová stanice: ok; slots 14:15, real 14:15; exact / within 3 / all 3 / 3 / 7; 63 min; typed 74
  - Dobruška, autobusová stanice → Rychnov nad Kněžnou, železniční stanice: ok; slots no slot, real 15:12; exact / within 3 / all 2 / 2 / 6; 59 min; typed 219. Stands for the real 4:40, 16:40, 20:40
- **260 Dobré**, every 480, 1 bus, window 13:30-15:30
  - Dobruška, autobusová stanice → Dobré, Rovné, klubovna: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 3; 25 min; typed 269
  - Dobré, Rovné, klubovna → Dobruška, autobusová stanice: ok; slots 14:03, real 14:03; exact / within 3 / all 1 / 1 / 3; 25 min; typed 302
  - Dobruška, autobusová stanice → Dobré, autobusová stanice: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 3; 20 min; typed 349
  - Dobré, autobusová stanice → Dobruška, autobusová stanice: ok; slots 15:12, real 15:12; exact / within 3 / all 1 / 1 / 3; 23 min; typed 371
  - Dobruška, autobusová stanice → Dobré, Rovné, klubovna: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 23 min; typed 404. Stands for the real 15:45
  - Dobré, Rovné, klubovna → Dobruška, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 23 min; typed 429. Stands for the real 16:10

### 261 261 Rychnov n.Kněž.-Solnice-Byzhradec-Trnov-Opočno-Dobruška

One bus Rychnov ↔ Opočno: Rychnov 12:13, 14:10 (by Voděrady and Škoda Auto), 16:25, 18:25; Opočno 13:01, 15:06, 17:01 (19:06 to Voděrady). Every 120 Rychnov :25 even / Opočno :01 odd, window 15:30 – 17:30 exact; approximate: Rychnov 14:25 (the 14:10, 15 minutes and another road), Opočno 15:01 (15:06). The 16:01 from Opočno by Záhornice is the 204 bus from Solnice 15:36. 261 Trnov: Dobruška 13:34 → Trnov 13:53, back 13:55 by Zádolí, Záhornice, Malá Záhornice and Kruhovka (no other afternoon bus except the 16:01): every 480, 1 bus. 261 Škoda: Kvasiny, Škoda Auto 13:34 → Voděrady 13:53, back 13:55 → 14:15: the one line that serves Škoda Auto (the shift trips of 210, 225 and 309 there are listed). Interline: 210 and 225 arrive at Škoda Auto 13:30, 261 leaves 13:34 and is back 14:15, 210 and 225 leave 14:25: two lines fit equally, no M row: no pair.

- **261**, every 120, 1 bus, window 15:30-17:30
  - Rychnov nad Kněžnou, železniční stanice → Opočno, náměstí: ok; slots 16:25, real 16:25; exact / within 3 / all 2 / 2 / 7; 33 min; typed 84
  - Opočno, náměstí → Rychnov nad Kněžnou, železniční stanice: ok; slots 17:01, real 16:01 17:01; exact / within 3 / all 3 / 3 / 8; 34 min; typed 0
- **261 Trnov**, every 480, 1 bus, window 15:30-17:30
  - Dobruška, autobusová stanice → Trnov, náves: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 19 min; typed 273. Stands for the real 13:34
  - Trnov, náves → Dobruška, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 22 min; typed 294. Stands for the real 13:55
- **261 Škoda**, every 480, 1 bus, window 15:30-17:30
  - Kvasiny, Škoda Auto → Voděrady, náves: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 19 min; typed 273. Stands for the real 13:34
  - Voděrady, náves → Kvasiny, Škoda Auto: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 20 min; typed 294. Stands for the real 13:55

### 265 265 Dobruška-Opočno-Přepychy-Voděrady-Lično-Černíkovice-Rychnov n.Kněž.

Hourly Rychnov – Opočno by two roads in turn: through Voděrady, zastávka (Rychnov 13:36, 15:43 to Dobruška; Opočno 13:45, 15:40) and round Ježkovice, Vyhnanice and Nová Ves (Rychnov 12:24 to Dobruška, 14:31, 16:35; Opočno 12:35 and 14:37 from Dobruška, 16:35). Every 120 per road fails (Rychnov :36 vs 15:43, Opočno 13:45 vs 15:40). Each road every 480 with its real trips, exact: 265 (2 buses) and 265 Ježkovice (2 buses). Opočno 18:35 to Lično and Rychnov 17:48 to Voděrady off.

- **265**, every 480, 2 buses, window 15:30-17:30
  - Rychnov nad Kněžnou, železniční stanice → Opočno, náměstí: ok; slots 15:43, real 15:43; exact / within 3 / all 2 / 3 / 3; 47 min; typed 275 402
  - Opočno, náměstí → Rychnov nad Kněžnou, železniční stanice: ok; slots 15:40, real 15:40; exact / within 3 / all 2 / 2 / 3; 42 min; typed 284 399
- **265 Ježkovice**, every 480, 2 buses, window 15:30-17:30
  - Rychnov nad Kněžnou, železniční stanice → Opočno, náměstí: ok; slots 16:35, real 16:35; exact / within 3 / all 2 / 2 / 5; 52 min; typed 330 454
  - Opočno, náměstí → Rychnov nad Kněžnou, železniční stanice: ok; slots 16:35, real 16:35; exact / within 3 / all 2 / 2 / 5; 52 min; typed 336 454

### 931 931 Kvasiny-Rychnov n.Kněž.-Vamberk-Ústí n.Orl.-Česká Třebová

Transdev's 931 (661931; BusLine's 700931 is on Orlickoústecko: Ústí 12:26 to Kvasiny, Česká Třebová 13:22 and 15:14 – no minute in common). Rychnov 8:25, 12:25, 16:22 and Česká Třebová 10:22, 14:22, 18:22: every 240, Rychnov :25 / Česká Třebová :22, 1 bus (round 73 + 81 minutes). The 18:22 ends at the Rychnov station (leg read there). The 16:22 goes by Doudleby and Záměl, prodejna (prodejna is on Orlickoústecko's 931 Česká Třebová). Shorts Rychnov – Ústí 14:00 and back 15:27 on the line's road: off.

- **931**, every 240, 1 bus, window 12:30-14:30
  - Rychnov nad Kněžnou, nemocnice → Česká Třebová, Terminál Jana Pernera: ok; slots no slot, real none; exact / within 3 / all 2 / 3 / 3; 73 min; typed 204. Stands for the real 8:25, 12:25, 16:22
  - Česká Třebová, Terminál Jana Pernera → Rychnov nad Kněžnou, nemocnice: ok; slots 14:22, real 14:22; exact / within 3 / all 3 / 3 / 4; 81 min; typed 81

### 115 115 Třebechovice p.Orebem-Hradec Králové

Afternoon: Častolovice 12:49 → Rychnov; Hradec Králové 14:20 → Rychnov by Silnice, Blešno, Bor, from Kostelec straight to the station; Rychnov 14:30 → Vamberk – Kostelec – Týniště – Třebechovice – Svinary – Hradec Králové 16:04; Hradec Králové 16:55 back the same way by Bor and Tutleky. One bus 14:30 – 16:55, every 480, exact. 14:20 off (Silnice is on Orlickoústecko's 991). Morning M 115 → 225 at Častolovice only.

- **115**, every 480, 1 bus, window 15:30-17:30
  - Rychnov nad Kněžnou, nemocnice → Hradec Králové, Terminál HD: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 94 min; typed 329. Stands for the real 14:30
  - Hradec Králové, Terminál HD → Rychnov nad Kněžnou, nemocnice: ok; slots 16:55, real 16:55; exact / within 3 / all 1 / 1 / 2; 81 min; typed 474

### 221 221 Kostelec n.O.-Častolovice-Olešnice-Hřibiny-Ledská-Častolovice-Kostelec n.O.

Loops from Kostelec through Častolovice, Dvůr Polná, Hřibiny, Ledská, Olešnice, Čestice: 13:15 and 17:15, the other way round 15:37; from Častolovice 14:22 (short loop). Every 240 at 13:15, exact twice, 1 bus. 15:37 and 14:22 off (same stops).

- **221**, every 240, 1 bus, window 13:00-18:00
  - Kostelec nad Orlicí, náměstí → Kostelec nad Orlicí, náměstí: ok; slots 13:15 17:15, real 13:15 15:37 17:15; exact / within 3 / all 2 / 2 / 4; 42 min; typed 14

### 222 222 Kostelec n.Orl.-Kost.Lhota-Borovnice-Choceň-Vysoké Mýto

Kostelec :42 (12:42 – 16:42), Choceň :33 (12:33 – 16:33, 18:33; no 17:33). After 17:00 Kostelec buses only go to Lhoty u Potštejna (17:42, 18:42), whose stops are on 227 and 203. Every 60, 2 buses, window 13:30 – 15:30 exact. The 13:42 and 15:42 also stop at Borovnice, u kapličky (passing check ONE WAY; the stop is on 203 and 227). Interline 818 → 222 at Choceň (Svitavsko, 4 minutes): other operator, Choceň is a railway hub: no pair. Kostelec 14:07 to Kozodry is on the town line's road.

- **222**, every 60, 2 buses, window 13:30-15:30
  - Kostelec nad Orlicí, náměstí → Choceň, železniční stanice: ok; slots 13:42 14:42, real 13:42 14:42; exact / within 3 / all 6 / 7 / 8; 44 min; typed 41
  - Choceň, železniční stanice → Kostelec nad Orlicí, náměstí: ok; slots 13:33 14:33, real 13:33 14:33; exact / within 3 / all 7 / 9 / 9; 45 min; typed 32

### 227 227 Kostelec n.Orl.-Kost.Lhota-Doudleby n.Orl.-Krchleby-Borovnice,Přestavlky-Lhoty u Potštejna

One bus: Kostelec 12:02, 14:00, 15:23 to Lhoty u Potštejna, back 12:40, 14:40, 15:58; 18:17 to Borovnice. Every 120 fails the third round (15:23 / 15:58). Every 480 with the real three each way, exact, 1 bus (leg running time from the 15:23, 32 minutes, so the 15:58 is caught).

- **227**, every 480, 1 bus, window 14:00-16:00
  - Kostelec nad Orlicí, náměstí → Lhoty u Potštejna, náves: ok; slots 14:00 15:23, real 14:00 15:23; exact / within 3 / all 3 / 3 / 3; 32 min; typed 181 299 382
  - Lhoty u Potštejna, náves → Kostelec nad Orlicí, náměstí: ok; slots 14:40 15:58, real 14:40 15:58; exact / within 3 / all 3 / 3 / 3; 31 min; typed 219 339 417

### 210 210 Týniště n.Orl.-Lípa n.Orl.-Křivice-Lično-Voděrady-Černíkovice-Kvasiny-Rychnov n.Kněž.

In the afternoon 210 is Týniště-based: Týniště 12:40 → Křivice → 13:14; 12:51 → Kvasiny, Škoda Auto 13:30, back 14:25 → 15:16 (shift); loop through Lípa and Rašovice 14:35, 16:35; 15:00 → Solnice 15:38 → 15:49 → 16:21; 17:15 → Lično 17:32. Through to Rychnov only 6:37, 9:35, 10:40, 21:01, 22:12. One bus runs 14:35 – 17:32 in sequence: one circuit every 480, all exact, closed by the real 4:43 Lično → Týniště (typed 20:43 in the afternoon cycle). Lípa, škola, Hromkovy garáže and Rašovice, Prefa are on the loop. The Škoda shift trips run over the Solnice leg's stops; Škoda Auto is on 261 Škoda: listed.

- **210**, every 480, 1 bus, window 15:30-17:30
  - Týniště nad Orlicí, železniční stanice → Týniště nad Orlicí, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 23 min; typed 334. Stands for the real 14:35
  - Týniště nad Orlicí, železniční stanice → Solnice, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 38 min; typed 359. Stands for the real 15:00
  - Solnice, náměstí → Týniště nad Orlicí, železniční stanice: ok; slots 15:49, real 15:49; exact / within 3 / all 1 / 1 / 3; 32 min; typed 408
  - Týniště nad Orlicí, železniční stanice → Týniště nad Orlicí, železniční stanice: ok; slots 16:35, real 16:35; exact / within 3 / all 1 / 1 / 2; 23 min; typed 454
  - Týniště nad Orlicí, železniční stanice → Lično, náves: ok; slots 17:15, real 17:15; exact / within 3 / all 1 / 1 / 5; 17 min; typed 14
  - Lično, náves → Týniště nad Orlicí, železniční stanice: ok; slots no slot, real 16:05; exact / within 3 / all 0 / 0 / 3; 16 min; typed 222. Stands for the real 4:43

### 211 211 Týniště n.Orl.-Albrechtice n.Orl.-Borohrádek-Čermná n.Orl.

Týniště :37 odd (13:37, 15:37, 17:37), Borohrádek :03 even (14:03, 16:03), one bus. The 17:37 runs on to Čermná and stays: Čermná has no other afternoon bus, so the circuit returns empty from Čermná (a stop nobody else serves). Every 480, 1 bus, all exact. Morning M 211 → 210 at Týniště only.

- **211**, every 480, 1 bus, window 15:30-17:30
  - Týniště nad Orlicí, železniční stanice → Borohrádek, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 4; 23 min; typed 276. Stands for the real 13:37
  - Borohrádek, autobusová stanice → Týniště nad Orlicí, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 4; 20 min; typed 302. Stands for the real 14:03
  - Týniště nad Orlicí, železniční stanice → Borohrádek, autobusová stanice: ok; slots 15:37, real 15:37; exact / within 3 / all 1 / 1 / 3; 23 min; typed 396
  - Borohrádek, autobusová stanice → Týniště nad Orlicí, železniční stanice: ok; slots 16:03, real 16:03; exact / within 3 / all 1 / 1 / 2; 20 min; typed 422
  - Týniště nad Orlicí, železniční stanice → Čermná nad Orlicí, Velká Čermná, obecní úřad: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 31 min; typed 36. Stands for the real 17:37
  - Čermná nad Orlicí, Velká Čermná, obecní úřad → Týniště nad Orlicí, železniční stanice: not timed (empty, no stops on the way)

### 270 270 Opočno-Přepychy-Bolehošť-Týniště n.Orl.,Křivice

Křivice 13:04, 15:14 to Opočno, Opočno 14:38 to Křivice; Dobruška 12:18 to Křivice through Pohoří and Očelice (stops on 111 Pohoří and 264). One bus 14:38 – 15:14, every 480, exact. 13:04 off. Morning M 270 → 210 at Křivice only.

- **270**, every 480, 1 bus, window 15:30-17:30
  - Opočno, náměstí → Týniště nad Orlicí, Křivice, hostinec: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 21 min; typed 337. Stands for the real 14:38
  - Týniště nad Orlicí, Křivice, hostinec → Opočno, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 4; 20 min; typed 373. Stands for the real 15:14

### 240 240 Rokytnice v Orl.h.-Bartošovice v Orl.h.-Orlické Záhoří-Šerlich-Deštné v Orl.h.

Deštné 12:45 and 15:45 (9:38) to Rokytnice, Rokytnice 15:15 (9:05, 11:05) to Deštné; Rokytnice – Říčky 14:25 / 14:40 and 17:10 / 17:25; Rokytnice – Bartošovice 13:05, back 15:38; 17:05 to Orlické Záhoří, 19:05 to Bartošovice through Říčky. One bus: Deštné 12:45 → Rokytnice 13:55 → Říčky 14:25 → 14:55 → 15:15 → Deštné 16:27: one circuit every 480, all exact. Every other trip runs on that road (Bartošovice has no stop of its own), so by Step 8 they are listed, not given a bus (passing check EACH WAY at Rokytnice: these trips, at no repeating minute on the way back). Interline 240 → 902 at Rokytnice (Orlickoústecko, BusLine): 902 turns there on its own: no pair. Morning M rows 240 → 243 and 225 → 240 only.

- **240**, every 480, 1 bus, window 15:30-17:30
  - Deštné v Orlických horách, Národní dům → Rokytnice v Orlických horách, železniční stanice: ok; slots no slot, real 15:45; exact / within 3 / all 1 / 1 / 3; 70 min; typed 224. Stands for the real 12:45
  - Rokytnice v Orlických horách, železniční stanice → Říčky v Orlických horách, obecní úřad: ok; slots no slot, real 17:10; exact / within 3 / all 1 / 1 / 6; 14 min; typed 324. Stands for the real 14:25
  - Říčky v Orlických horách, obecní úřad → Rokytnice v Orlických horách, železniční stanice: ok; slots no slot, real 17:25; exact / within 3 / all 1 / 1 / 6; 15 min; typed 339. Stands for the real 14:40
  - Rokytnice v Orlických horách, železniční stanice → Deštné v Orlických horách, Národní dům: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 72 min; typed 374. Stands for the real 15:15

### 981 981 Doudleby n. Orl.-Vamberk-Rybná n. Zdob.-Žamberk

One bus: Doudleby, železniční stanice 13:00 → Žamberk 13:25 → 13:27 round Rybná, Dvorek and Slatina, škola → Vamberk 14:03 → 14:05 through Pekelec → Žamberk 14:33 → 14:35 → Doudleby 14:59 → 15:00 → 15:25 → 16:35 → 16:59; 17:00 last trip. Doudleby :00 odd and Žamberk :35 even are exactly every 120, but the service ends at 17:25, so the bus's real afternoon is one circuit every 480 (every 240 would run four empty-of-trips departures 17:27 – 19:00). 1 bus.

- **981**, every 480, 1 bus, window 13:30-15:30
  - Doudleby nad Orlicí, železniční stanice → Žamberk, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 4; 25 min; typed 239. Stands for the real 5:00, 13:00
  - Žamberk, autobusové nádraží → Vamberk, náměstí: ok; slots no slot, real 14:35; exact / within 3 / all 1 / 1 / 6; 36 min; typed 266. Stands for the real 13:27
  - Vamberk, náměstí → Žamberk, autobusové nádraží: ok; slots 14:05, real 14:05 15:05; exact / within 3 / all 2 / 2 / 8; 28 min; typed 304
  - Žamberk, autobusové nádraží → Doudleby nad Orlicí, železniční stanice: ok; slots 14:35, real 14:35; exact / within 3 / all 2 / 2 / 4; 24 min; typed 334
  - Doudleby nad Orlicí, železniční stanice → Žamberk, autobusové nádraží: ok; slots 15:00, real 15:00; exact / within 3 / all 2 / 2 / 3; 25 min; typed 359
  - Žamberk, autobusové nádraží → Doudleby nad Orlicí, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 24 min; typed 454. Stands for the real 16:35

### MHD Rychnov nad Kněžnou 665281 Rychnov n.Kněž.-Dlouhá Ves-Roveň-Peklo n.Zdob.-Vamberk-Merklovice a zpět

Rychnov, železniční stanice :27 hourly (14:27 – 17:27; 13:17 and 12:22 from the hospital), Merklovice :56 (14:56, 15:56, 17:56; 12:56, 14:05). One bus turning at once at Rychnov (lay 0) and in 1 minute at Merklovice. Every 60, window 14:30 – 16:30 exact. Approximate: 13:27 / 13:56 (real 13:17 and 14:05, by Vamberk, dolní závod, listed), 16:56 (the 16:55 only goes to Vamberk, sokolovna; the bus is back at Rychnov for 17:27), 18:27 / 18:56 (none).

- **MHD Rychnov 665281**, every 60, 1 bus, window 14:30-16:30
  - Rychnov nad Kněžnou, železniční stanice → Vamberk, Merklovice, točna: ok; slots 15:27 16:27, real 15:27 16:27; exact / within 3 / all 7 / 7 / 10; 28 min; typed 26
  - Vamberk, Merklovice, točna → Rychnov nad Kněžnou, železniční stanice: ok; slots 14:56 15:56, real 14:56 15:56; exact / within 3 / all 6 / 8 / 9; 31 min; typed 55

### MHD Rychnov nad Kněžnou 665282 Rychnov n.Kněž.-sídl.Nad Habrovou-Panská Habrová-Lukavice a zpět

Rychnov, železniční stanice 12:28, 14:38, 15:28, 17:28 to Lukavice, back 12:52, 15:02, 15:55; in the 16:00 hour the 219 runs the same road (16:27, back 16:50; same operator). Hourly from 15:28 but not before (13:28 is a short loop to Nad Habrovou, 14:38 ten minutes later), so every 480 with the real trips of both licences: Rychnov 14:38, 15:28, 16:27, 17:28 and Lukavice 12:52, 15:02, 15:55, 16:50, exact, 1 bus. Shorts to Nad Habrovou and Prorubky (13:28, 18:40) run on the line's road.

- **MHD Rychnov 665282**, every 480, 1 bus, window 15:30-17:30
  - Rychnov nad Kněžnou, železniční stanice → Lukavice, horní: ok; slots 16:27 17:28, real 16:27 17:28; exact / within 3 / all 5 / 5 / 11; 18 min; typed 27 337 387 446
  - Lukavice, horní → Rychnov nad Kněžnou, železniční stanice: ok; slots 15:55 16:50, real 15:55 16:50; exact / within 3 / all 4 / 4 / 10; 21 min; typed 231 361 414 469

### MHD Rychnov nad Kněžnou 665283 Litohrady-Lipovka-město a zpět

Rychnov, nemocnice: loops round the town 14:05, 14:50, 15:35 (45 minutes apart, nothing after them); 12:24 to Litohrady, back 13:08. Every 45 would type loops at 16:20 – 18:35 that do not run: every 480 with the three, exact, 1 bus. The Litohrady trip runs over 207's stops (Lipovka, bytovky listed).

- **MHD Rychnov 665283**, every 480, 1 bus, window 14:00-16:00
  - Rychnov nad Kněžnou, nemocnice → Rychnov nad Kněžnou, nemocnice: ok; slots 14:05 14:50 15:35, real 14:05 14:50 15:35; exact / within 3 / all 3 / 3 / 8; 30 min; typed 304 349 394

### MHD Kostelec nad Orlicí Kostelec n.Orl.,Kozodry-Kostelec n.Orl.,Koryta-Kostelec n.Orl.,Kost.Lhota-Kostelec n.Orl.-a zpět

One bus all day. Afternoon: náměstí 12:24 → Kozodry 12:39; loops from Kozodry 12:45 (55 minutes) and 13:50 (85 minutes, by Technické služby). One circuit every 480 with the two loops, exact, 1 bus; the 12:24 runs on the first loop's stops. Version 8609.zip valid 13 – 31 Dec 2026 (the timetable in force on the day); from 1 Jan 2027 a new one (14794.zip: 15 trips, the afternoon ending at 15:15 as now).

- **MHD Kostelec nad Orlicí**, every 480, 1 bus, window 12:30-14:30
  - Kostelec nad Orlicí, Kozodry → Kostelec nad Orlicí, Kozodry: ok; slots 12:45, real 12:45; exact / within 3 / all 1 / 1 / 1; 55 min; typed 224
  - Kostelec nad Orlicí, Kozodry → Kostelec nad Orlicí, Kozodry: ok; slots 13:50, real 13:50; exact / within 3 / all 1 / 1 / 2; 85 min; typed 289

### MHD Týniště nad Orlicí 271 271 Týniště n.Orl.-Lípa n.Orl.-Rašovice-Křivice-a zpět

271 and 273 are run in turn by one bus at Týniště, náměstí, each trip starting where the last one ended, 0 to 3 minutes later: 273 13:00, 271 13:35 (to Rašovice and back), 271 14:05 (round Lípa), 273 14:20, 273 15:15, 271 15:40 (to Křivice and back). One circuit every 480 (window 13:00 – 15:00), all exact, 1 bus; the 0-minute turns at 14:05 and 14:20 have lay 0. The 271 at 14:42 / 15:06 to Posádková správa runs Monday to Thursday only (time code 2 of the timetable: not every workday), so it is not modelled and the stop is listed.

- **MHD Týniště 271 + 273**, every 480, 1 bus, window 13:00-15:00
  - Týniště nad Orlicí, náměstí → Týniště nad Orlicí, Petrovičky, autoservis: ok; slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 1; 12 min; typed 239
  - Týniště nad Orlicí, Petrovičky, autoservis → Týniště nad Orlicí, náměstí: ok; slots 13:13, real 13:13; exact / within 3 / all 1 / 1 / 1; 9 min; typed 252
  - Týniště nad Orlicí, náměstí → Týniště nad Orlicí, Rašovice, škola: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 1 / 3; 17 min; typed 274
  - Týniště nad Orlicí, Rašovice, škola → Týniště nad Orlicí, náměstí: ok; slots 13:53, real 13:53; exact / within 3 / all 1 / 1 / 3; 12 min; typed 292
  - Týniště nad Orlicí, náměstí → Týniště nad Orlicí, náměstí: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 3; 15 min; typed 304
  - Týniště nad Orlicí, náměstí → Týniště nad Orlicí, Petrovičky, autoservis: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 1; 12 min; typed 319
  - Týniště nad Orlicí, Petrovičky, autoservis → Týniště nad Orlicí, náměstí: ok; slots 14:33, real 14:33; exact / within 3 / all 1 / 1 / 1; 9 min; typed 332
  - Týniště nad Orlicí, náměstí → Týniště nad Orlicí, Petrovičky, autoservis: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 12 min; typed 374. Stands for the real 15:15
  - Týniště nad Orlicí, Petrovičky, autoservis → Týniště nad Orlicí, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 9 min; typed 387. Stands for the real 15:28
  - Týniště nad Orlicí, náměstí → Týniště nad Orlicí, Křivice, hostinec: ok; slots no slot, real 13:35; exact / within 3 / all 1 / 1 / 4; 11 min; typed 399. Stands for the real 15:40
  - Týniště nad Orlicí, Křivice, hostinec → Týniště nad Orlicí, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 11 min; typed 411. Stands for the real 15:52

### MHD Týniště nad Orlicí 273 273 Týniště n.Orl.-Petrovice-a zpět

On the card of MHD Týniště 271 (one bus runs both).


### Not modelled

- 209: Two trips a day: Rokytnice 6:51 to Vamberk and Vamberk 22:55 to Rokytnice; none in the afternoon. Every stop is on 201, 202 and 981.
- 217: One trip a day, Rychnov 22:37 to Vamberk through Dlouhá Ves and Peklo (it runs on as 209). Every stop is on MHD Rychnov 665281.
- 223: Four trips in the morning only (Kostelec 5:15 and 7:22, back 5:47 and 7:48).
- 266: One trip a day, Dobruška 7:10 to Deštné.
- 305: This licence (662305) has one trip, Hradec Králové 15:10 – Náchod. Line 305 is on the Náchodsko sheet with its other licences (641305, 642305, 643305).
- 338: One trip in the afternoon, Nové Město 12:37 through Nahořany, České Meziříčí, Skršice, Černilov and Divec to Hradec Králové (and one at 4:55). Its stops are on 263, 313 and 111 here and on lines of the Náchodsko sheet (330, 333, 305) and the Hradecko · Jičínsko sheet (112); only Králova Lhota, u Javůrků is not (listed with the stops below).
- 665275: Two morning trips round Štěpánovsko and Nová Ves (7:00, 9:51).
- 665285: One trip a day, 11:45 round Dlouhá Ves, Roveň and Jahodov; its stops are on 205 and MHD Rychnov 665281.

### Stops listed (coverage exceptions)

- Rokytnice v Orlických horách, Nebeská Rybná, Hamernice: Only the 201 at 15:15 from Rokytnice to Nebeská Rybná, whose bus runs on as 205 to Rychnov; once a day. Nebeská Rybná, konečná and Roudná are on 205.
- Zdobnice, Kunčina Ves, Kovárna: Only the 205 at 15:27 from Nebeská Rybná (the 201 bus from Rokytnice); once a day. The other Kunčina Ves stops are on 205 and 206.
- Rychnov nad Kněžnou, Lipovka, bytovky: Only the 207 loop to Libel at 14:10 and the town line's trip to Litohrady at 12:24. The other Lipovka stops are on 207.
- Častolovice, škola: Only the 220 short Častolovice – Paseky and back (13:30, 14 minutes). Častolovice's other stops are on 225, 207 and 221.
- Hřibiny-Ledská, Paseky: Only the 220 short Častolovice – Paseky and back (13:30). The other stops of Hřibiny-Ledská are on 221.
- Sněžné, Horalka: Only the 262 at 17:42 from Dobruška, whose bus stays at Olešnice (and the 12:31 back). Sněžné's other stops are on 262.
- Černilov, kino: On 112 (Hradecko · Jičínsko sheet) and 305 (Náchodsko sheet) all afternoon; here only the 338 at 12:37.
- Libřice, kostel: On 305 of the Náchodsko sheet all afternoon; here only the 338 at 12:37.
- Rohenice, obecní úřad: On 305 (Náchod – Hradec Králové), whose trips are on the Náchodsko sheet; this sheet has one trip of it.
- Bohuslavice, Na Ostrém: On 305 and 337 of the Náchodsko sheet.
- Černčice: On 305 and 337 of the Náchodsko sheet.
- Jaroměř, Na Obci: Jaroměř and Jasenná stops of the 313 short trips (13:45 from Jaroměř, Na Obci to Jasenná; 16:20 from Jaroměř). Served all afternoon by lines of the Náchodsko sheet (312, 316, 330) and Hradecko · Jičínsko (311, 315).
- Jaroměř, poliklinika: Jaroměř and Jasenná stops of the 313 short trips (13:45 from Jaroměř, Na Obci to Jasenná; 16:20 from Jaroměř). Served all afternoon by lines of the Náchodsko sheet (312, 330) and Hradecko · Jičínsko (311, 315).
- Jaroměř, gymnázium: Jaroměř and Jasenná stops of the 313 short trips (13:45 from Jaroměř, Na Obci to Jasenná; 16:20 from Jaroměř). Served all afternoon by lines of the Náchodsko sheet (312, 330) and Hradecko · Jičínsko (311, 315).
- Jaroměř, Svatopluka Čecha: Jaroměř and Jasenná stops of the 313 short trips (13:45 from Jaroměř, Na Obci to Jasenná; 16:20 from Jaroměř). Served all afternoon by lines of the Náchodsko sheet (312, 314, 316, 330) and Hradecko · Jičínsko (112, 311, 315).
- Jaroměř, Josefov, škola: Jaroměř and Jasenná stops of the 313 short trips (13:45 from Jaroměř, Na Obci to Jasenná; 16:20 from Jaroměř). Served all afternoon by 112 and 311 of the Hradecko · Jičínsko sheet.
- Jaroměř, Starý Ples, rybník: Jaroměř and Jasenná stops of the 313 short trips (13:45 from Jaroměř, Na Obci to Jasenná; 16:20 from Jaroměř). Served all afternoon by lines of the Náchodsko sheet (316).
- Jaroměř, Starý Ples, hasičská zbrojnice: Jaroměř and Jasenná stops of the 313 short trips (13:45 from Jaroměř, Na Obci to Jasenná; 16:20 from Jaroměř). Served all afternoon by lines of the Náchodsko sheet (316).
- Jaroměř, Starý Ples, točna: Jaroměř and Jasenná stops of the 313 short trips (13:45 from Jaroměř, Na Obci to Jasenná; 16:20 from Jaroměř). Served all afternoon by lines of the Náchodsko sheet (316).
- Šestajovice: Jaroměř and Jasenná stops of the 313 short trips (13:45 from Jaroměř, Na Obci to Jasenná; 16:20 from Jaroměř). Served all afternoon by lines of the Náchodsko sheet (316).
- Jasenná, u Dubnových: Jaroměř and Jasenná stops of the 313 short trips (13:45 from Jaroměř, Na Obci to Jasenná; 16:20 from Jaroměř). Served all afternoon by lines of the Náchodsko sheet (316).
- Jasenná, u Slezákových: Jaroměř and Jasenná stops of the 313 short trips (13:45 from Jaroměř, Na Obci to Jasenná; 16:20 from Jaroměř). Served all afternoon by lines of the Náchodsko sheet (316).
- Králova Lhota, u Javůrků: Only the 338 at 12:37, once a day; Králova Lhota, prodejna is on 313.
- Černilov, Beta: On 112 of the Hradecko · Jičínsko sheet all afternoon; here only the 338 at 12:37.
- Černilov, škola: On 112 of the Hradecko · Jičínsko sheet all afternoon; here only the 338 at 12:37.
- Černilov, u Ciprů: On 112 of the Hradecko · Jičínsko sheet all afternoon; here only the 338 at 12:37.
- Divec, obecní úřad: On 112 of the Hradecko · Jičínsko sheet all afternoon; here only the 338 at 12:37.
- Týniště nad Orlicí, Posádková správa: Only the 271 at 14:42 and back 15:06, which run Monday to Thursday, not every workday.
- Vamberk, dolní závod: Only the town line's 13:17 and 14:05, which go round by dolní závod; Vamberk's other stops are on the line.

## Found in the data

- 305: this sheet holds licence 662305, one trip of line 305, whose other licences (641305, 642305, 643305) are on the Náchodsko sheet. A plan correction: 662305 belongs there.
- 931 is two licences of two operators on two sheets: 700931 (BusLine, Orlickoústecko) and 661931 (Transdev, here). Each is designed on its sheet; the typed minutes do not clash.
- 661200 (200 Rychnov – Borohrádek – Pardubice) is on Pardubicko, 661241 and 661243 on Orlickoústecko; licences of the area with no sheet (250, 291, 294, 295, 297, 393, 395, 396, 397, Říčky ski bus) have no trip on the day.
- The town lines keep their licence as their number (665021, 665271 – 665285): the export gives Týniště's lines numbers 271, 273, 275 in their names, Rychnov's and Kostelec's none.
- Two trips list one stop twice in a row (a detour row); the local reader keeps it once. Nothing is out of tariff order.
- The town-line stops are written without the town except in villages with their own name (Vamberk, Lukavice, Jahodov, Lípa, Albrechtice, Nová Ves: `config.towns`); no stop is merged (`terminus_alias` is empty).

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- The owner's save: no bus export of the save is in the working folder, and the repo lists no card for Rychnovsko, so every line is shown as new.
- Plates: there is no vehicle source yet. Worth checking first: whether 313 and 330 buses really swap at Jaroměř every round, which bus runs the 220 Paseky short, and the 204 bus's chain through Skuhrov and Solnice.
- Guaranteed connections and timed hubs; stands.
- The sheet page: 04_roster and 06_render were not run.

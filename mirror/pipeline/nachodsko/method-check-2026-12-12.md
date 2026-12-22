# Method check, Náchodsko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026 (`cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip`), Tue 15 Dec 2026. Every licence of `scope.json` was read from the version valid on the day; the trip counts equal `scope.json` (lines of two licences counted together, coaches before their identical copies were dropped). 641408 (408, Trutnovsko) is read for its through buses with 371 only. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 41 lines of the sheet (and 408 of Trutnovsko): 38 with Simutrans lines here, 363, 366 and 307 on the cards of 361, 364 and 333. Nothing unmodelled. 52 Simutrans lines, 78 buses.
- 171 timed legs: 165 pass Step 4 in the window on the sheet, 6 do not: 375 375 from Náchod, autobusová stanice (FEWER), 300 300 Čertovina from Červený Kostelec, autobusová stanice (EMPTY), 381 MHD Náchod 381 from Náchod, Pavlišov, točna (FEWER), 381 MHD Náchod 381 from Náchod, autobusová stanice (FEWER), 000457 000457 from Český Krumlov, autobusové nádraží (EMPTY), 000457 000457 from Hradec Králové, Terminál HD (EMPTY). Each is explained under its line.
- Read in each line's own model hour (no hand anchor or window), 6 legs fail; each is explained under its line:
  - 375 375, from Náchod, autobusová stanice: window 13:20-15:20, slots 13:25 14:25, real 13:25 13:45 14:10 14:25 14:55
  - 300 300 Čertovina, from Červený Kostelec, autobusová stanice: window 13:50-15:50, slots 15:00(-), real none
  - 383 MHD Náchod 383, from Náchod, autobusová stanice: window 13:50-15:50, slots 13:50 14:50(-), real 13:50 14:35
  - 000219 000219, from Praha, ÚAN Florenc: window 15:30-17:30, slots 16:00(-), real none
  - 000457 000457, from Český Krumlov, autobusové nádraží: window 15:30-17:30, slots 16:15(-), real none
  - 000457 000457, from Hradec Králové, Terminál HD: window 15:30-17:30, slots 15:35(-), real none
- Coverage: 552 stops served 13:00-19:00, 542 on a line here, 6 on lines of the Pardubicko and Trutnovsko sheets (Chlumec nad Cidlinou, náměstí: 607 (Pardubicko sheet), 622 (Pardubicko sheet); Praha, Černý Most: 000174 (Pardubicko sheet), 100425 (Trutnovsko sheet); Jívka, SKJ: 408 Jívka (Trutnovsko sheet); Libňatov, horní: 301 + 421 (Trutnovsko sheet), 422 (Trutnovsko sheet); Maršov u Úpice, dolní: 301 + 421 (Trutnovsko sheet), 422 (Trutnovsko sheet); Maršov u Úpice, garáž: 301 + 421 (Trutnovsko sheet), 422 (Trutnovsko sheet)), coverage exceptions with their reason: Červený Kostelec, pošta, Velichovky, Hustířany, točna, Opočno, železniční stanice, Pohoří, prodejna.
- branch_check: BRANCH 333 Říkov, beyond 336, SLOT-BRANCH 336, SLOT-BRANCH 337. path_check: 351, 303, 421, 421, 336, 337. passing_check: EACH WAY on 375; ONE WAY on 305, 302, 332, 421, 408. Each is explained under its line.
- 9 timed legs have no slot in their window (the 480 rows and circuits outside it); every typed value of every leg was checked against the real trips (no typed slot without a real departure within 3 min, no real trip that is the slot trip of two legs), and each trip on another road is named on its card.
- The longest stop list has 140 entries (MHD Náchod 381; the limit is 255).
- No owner checks: every choice below is settled by a rule. No Náchodsko line is in the save (no card was ever built), so there is no change list.
- No `terminus_alias`: every stop keeps its name.

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 375 | 60 | 3 | 2 | 5 (from 13:00) | 62 |
| 305 | 120 | 3 | 1 | 3.5 (from 13:00) | 140 |
| 305 České Meziříčí | 120 | 2 | 1 | 3.5 (from 13:00) | 75 |
| 351 | 120 | 1 | 1 | 3.5 (from 13:20) | 41 |
| 351 Stárkov | 120 | 1 | 1 | 3.5 (from 13:20) | 23 |
| 351 Jívka | 480 | 1 | 0.25 | 3.5 (from 13:20) | 30 |
| 352 | 360 | 1 | 1.83 | 2 (from 13:50) | 35 |
| 340 | 30 | 2 | 4 | 4 (from 13:00) | 25 |
| 303 | 480 | 2 | 1 | 2 (from 14:00) | 32 |
| 300 | 60 | 3 | 2 | 3 (from 13:00) | 80 |
| 300 Čertovina | 480 | 1 | 0.25 | 3 (from 13:00) | 20 |
| 302 | 120 | 1 | 1 | 2 (from 13:10) | 30 |
| 306 | 60 | 2 | 2 | 3 (from 13:00) | 45 |
| 411 | 480 | 3 | 1 | 2.5 (from 14:20) | 67 |
| 382 | 120 | 1 | 1 | 1.5 (from 15:20) | 9 |
| 360 | 60 | 2 | 2 | 3 (from 13:00) | 22 |
| 360 Vlásenka | 480 | 1 | 0.25 | 3 (from 13:00) | 14 |
| 361 + 363 | 60 | 2 | 2 | 3 (from 13:20) | 37 |
| 361 Machovská Lhota | 480 | 1 | 0.5 | 3 (from 13:20) | 25 |
| 371 + 408 | 120 | 3 | 2 | 3.5 (from 13:30) | 64 |
| 371 Teplice | 120 | 1 | 1 | 3.5 (from 13:30) | 40 |
| 372 | 360 | 1 | 2 | 5 (from 13:20) | 29 |
| 372 Otovice | 240 | 1 | 2 | 5 (from 13:20) | 22 |
| 374 | 480 | 1 | 1 | 2 (from 13:20) | 20 |
| 373 | 480 | 1 | 0.25 | 0.5 (from 13:00) | 10 |
| 376 Křinice | 360 | 1 | 1.67 | 4.5 (from 14:10) | 28 |
| 376 Heřmánkovice | 360 | 1 | 1.83 | 4.5 (from 14:10) | 27 |
| 364 + 366 | 240 | 2 | 3.5 | 2.5 (from 13:30) | 33 |
| 321 | 60 | 1 | 2 | 2 (from 14:10) | 24 |
| 320 | 120 | 1 | 1 | 1.5 (from 13:00) | 38 |
| 421 | 60 | 2 | 2 | 4 (from 14:40) | 47 |
| 308 | 60 | 3 | 2 | 4 (from 13:00) | 57 |
| 332 + 308 | 120 | 1 | 1.5 | 2 (from 13:20) | 24 |
| 332 Dobřany | 480 | 1 | 0.25 | 2 (from 13:20) | 47 |
| 330 | 120 | 2 | 1 | 2.5 (from 15:40) | 40 |
| 330 Zvole | 480 | 1 | 0.5 | 2.5 (from 15:40) | 14 |
| 333 + 307 | 480 | 1 | 0.5 | 1.5 (from 13:40) | 32 |
| 333 Říkov | 120 | 1 | 1 | 1.5 (from 13:40) | 40 |
| 334 | 480 | 1 | 0.25 | 1.5 (from 13:00) | 37 |
| 336 | 80 | 1 | 1.5 | 2 (from 13:30) | 11 |
| 337 | 480 | 3 | 1 | 3 (from 14:10) | 35 |
| 312 | 240 | 1 | 1 | 3 (from 15:40) | 41 |
| 312 poliklinika | 480 | 1 | 0.25 | 3 (from 15:40) | 35 |
| 314 | 120 | 1 | 1 | 2 (from 13:00) | 38 |
| 314 HARTMANN | 480 | 1 | 0.25 | 2 (from 13:00) | 18 |
| 316 | 480 | 1 | 1.38 | 1.5 (from 13:50) | 49 |
| 341 | 120 | 1 | 0.5 | 0.5 (from 13:00) | 26 |
| MHD Náchod 381 | 360 | 1 | 1.17 | 2.5 (from 14:10) | 67 |
| MHD Náchod 383 | 60 | 1 | 2 | 2 (from 13:00) | 10 |
| 000219 | 480 | 2 | 0.25 | 0.5 (from 13:00) | 240 |
| 000303 | 480 | 2 | 0.25 | 0.5 (from 13:30) | 290 |
| 000457 | 480 | 2 | 0.25 | 0 (from 13:00) | 355 |

## Buses that change line

Every terminus was read: Navaznosti.txt "M" rows of every chosen version (and of the other sheets' licences that name a line here), each resolved to the two trips on 15 Dec; arrivals of one line followed by departures of another at the same stop (constant waits, 12:00-20:00); stops where one line only arrives and another only leaves; the national list `cr-plan/data/derived/interline.json`. CDS Náchod, P-transport and Transdev mark their through buses with M rows; Náchod, Broumov, Police, Česká Skalice, Jaroměř and Nové Město are hubs where several lines turn within 15 minutes, so there a pair without an M row counts only if nothing else fits.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 371 ⇄ 408 | Adršpach, Horní Adršpach, železniční zastávka | M rows on every afternoon pair: 371 11:25, 13:30, 15:25 → 408 12:30, 14:35, 16:30 (waits 1-4); 408 12:35, 14:32, 16:40 → 371 13:30, 15:36, 17:40 (waits 4-9); also the morning. 371 has 28-30 stops, 408 27. | Yes: 371 + 408 here, every 120, 3 buses; 641408 read as partner (Trutnovsko). |
| 361 ⇄ 363 | Police nad Metují, autobusová stanice | 361 :39 → 363 :43 (4 times), 363 :13 → 361 :20 (4 times), 13:50 / 13:50 and 16:03 / 16:04; M rows on the same pairs of the trips of other days. 360 fits :40 / :43 too, without M rows. | Yes: 361 + 363 every 60, 2 buses. |
| 364 ⇄ 366 | Meziměstí, železniční stanice; Ruprechtice | The two shuttles never overlap; each leaves 2-7 min after the other arrives (14:28 / 14:30, 15:18 / 15:25, 15:44 / 15:50, 17:03 / 17:05); M row 364 13:45 → 14:19 at Ruprechtice (bus swap). | Yes: 364 + 366 every 240, 2 buses. |
| 332 → 308 | Slavoňov, Blažkov, rozcestí | Only 332 arrives (13:56, 15:56) and only 308 leaves (13:58, 15:58). M rows 332 → 308 at Nový Hrádek on other days. | Yes: 332 + 308 every 120, 1 bus. |
| 307 → 333 | Nové Město nad Metují, náměstí Republiky | 307 13:44 → 333 13:47 (both CDS), 307 15:49 → 333 15:52 (both Transdev); 307 has no other afternoon trip that way. | Yes: 333 + 307 every 480, 1 bus. |
| 301 ⇄ 421 | Úpice, most F. L. Riegra | M rows 301 → 421 13:01 / 13:02, 16:01 / 16:05; 421 → 301 12:50 / 12:57, 13:40 / 13:42, 16:50 / 16:52. 301 has more stops. | Yes, on the Trutnovsko sheet (301 + 421). |
| 375 → 305, 305 → 375 | Náchod; Broumov | 375 :05 arrivals → 305 :15 to Hradec Králové (14:05 / 14:15, 16:05 / 16:15, 19:06 / 19:15, 12:05 / 12:15); 305 → 375 at Broumov 15 min (16:50 / 17:05, 17:50 / 18:05). No M row; half are P-transport into CDS. | No: connections. |
| 300 ⇄ 301 | Trutnov; Červený Kostelec; Úpice | M rows 6:57 / 7:05, 10:26 / 10:30, 18:55 / 19:00, 7:34 / 7:38. Not regular in the afternoon. | No. |
| 300 ⇄ 375 | Náchod | 375 arrives :35 when 300 leaves :35; 300 arrives :24, 375 leaves :25. 300 turns on itself every hour in 11 min. | No. |
| 330 ⇄ 313, 112, 267, 332, 336 | Jaroměř; Nové Město | M rows, each pair once or twice in the afternoon (see 330). | No: sentences on the card of 330. |
| 340 → 303, 300 → 303 | Červený Kostelec | M rows 12:37 / 12:40 and 7:37 / 7:40; 6:55 / 6:58. | No. |
| 340 ⇄ 321, 302 → 421, 302 → 411, 363 → 001361 | Červený Kostelec; Česká Skalice; Police | M rows only on trips that do not run on 15 Dec (1xx numbers; 001361 runs on other days). | No. |
| 302 → 382 (001382) | Náchod | M row 12:22 / 12:30, once. | No. |
| 306 → 375, 306 → 421, 306 → 315, 312 → 315, 314 → 313, 316 → 312, 311 → 312 | Náchod; Česká Skalice; Jaroměř; Velichovky | M rows once each (7:05, 9:37, 14:39, 13:54, 14:24, 5:30, 19:25). | No. |
| 308 → 262, 308 → 332, 337 → 308, 336 → 337, 337 → 331, 333 → 267, 334 → 337 | Nový Hrádek; Nové Město | M rows once each in the afternoon (or at 22:51). | No. |
| 371 ⇄ 375, 372 → 364, 376 → 372, 373 → 371, 364 → 371, 366 → 371 | Pěkov; Broumov; Meziměstí | M rows at 21:09, 22:35, 5:30, 22:28, 7:16 or not on 15 Dec. | No. |
| 383 → 381, 360 / 363, 314 / 321, 375 → 308 | Náchod; Police; Hořičky | One-off (15:10 / 15:15) or two operators (Transdev / CDS) at a timed connection; 360 / 363 fit as well as the M-row pair 361 / 363. | No. |

## Line by line

### 375 375 Broumov-Police n. Met.-Hronov-Náchod

Broumov – Police – Hronov – Náchod, CDS and P-transport. Broumov → Náchod 13:00-19:00: 13:05, 13:35, 14:33, 15:05, 15:33, 16:35, 17:05, 18:05 (8); Náchod → Broumov 13:25, 13:45, 14:10 (fast, 17 stops), 14:25, 14:55, 16:25 (6), and from 15:35 the buses of 305 from Hradec Králové carry Náchod → Broumov. :35 from Broumov is exact or within 2 every hour 12:33-16:35; :25 from Náchod is exact at 12:25, 13:25, 14:25, 16:25. Hourly both ways at the lower rate (3 buses): the Broumov :05 buses (13:05, 15:05, 17:05, 18:05) and the Náchod 13:45, 14:10, 14:55 are off the pattern. In the line's model hour (13:20-15:20) Náchod has 5 departures against 2 slots (FEWER): every 30 would fill 3 of 4 Náchod slots and 3 of 4 Broumov slots (75 %, fails) and leave Náchod 15:25 / 15:55 / 17:25 empty. passing_check EACH WAY at Velké Poříčí: these extras; they have no repeating minute out of Náchod. The Broumov :05 buses reach Náchod 10 minutes before the 305 buses to Hradec Králové (14:05 / 14:15, 16:05 / 16:15, 19:06 / 19:15), but no M row joins them and two of the four are P-transport (641375) running into CDS trips (642305): a connection. Stop list: the U Hanušů road of the 14:33, 15:33, 16:35 (the 13:35 takes Krausova; path_check).

- **375**, every 60, 3 buses, window 13:20-15:20
  - Broumov, železniční stanice → Náchod, autobusová stanice: ok; slots 13:35 14:35, real 13:35 14:33 15:05; exact / within 3 / all 4 / 8 / 17; 62 min; typed 34
  - Náchod, autobusová stanice → Broumov, železniční stanice: FEWER; slots 13:25 14:25, real 13:25 13:45 14:10 14:25 14:55; exact / within 3 / all 6 / 7 / 16; 57 min; typed 24

### 305 305 Broumov-Náchod-Nové Město n.Met.-Hradec Králové-Praha

Outstation line: 13:00-19:00 nine buses leave Hradec Králové for Broumov (and one each to Police and Náchod) and two come back from Broumov (14:05 to Praha, 16:05; also 12:05; :05 in even hours, all exact). Timed both ways at the inbound rate, every 120 (Step 4 outstation rule): Broumov :05, Hradec Králové :40 in even hours, where the buses from Praha pass at 12:40, 14:38, 16:40, 18:40 (3 exact, 4 within 3). The Simutrans line is Hradec Králové – Broumov; the Praha – Hradec Králové part of the Praha buses is read at Hradec Králové (Praha, Černý Most and Chlumec nad Cidlinou, náměstí are on the Pardubicko sheet's lines 607, 622 and coach 000174, and on Trutnovsko's coaches). Round by České Meziříčí every two hours: Hradec Králové 14:10, 16:10 and Náchod 14:15, 16:15, all exact; České Meziříčí, Na Vrtáčku, u Bukačových, autobusová stanice and Rohenice, Roheničky have no other modelled bus (Roheničky has none at all in the afternoon), so it is its own line, every 120, 2 buses, real minutes. passing_check ONE WAY at Velké Poříčí: the extra outbound buses.

- **305**, every 120, 3 buses, window 13:10-15:10
  - Broumov, železniční stanice → Hradec Králové, Terminál HD: ok; slots 14:05, real 14:05; exact / within 3 / all 6 / 6 / 11; 140 min; typed 64
  - Hradec Králové, Terminál HD → Broumov, železniční stanice: ok; slots 14:40, real 13:10 14:38; exact / within 3 / all 3 / 4 / 11; 130 min; typed 99
- **305 České Meziříčí**, every 120, 2 buses, window 13:10-15:10
  - Hradec Králové, Terminál HD → Náchod, autobusová stanice: ok; slots 14:10, real 14:10; exact / within 3 / all 2 / 2 / 4; 75 min; typed 69
  - Náchod, autobusová stanice → Hradec Králové, Terminál HD: ok; slots 14:15, real 14:15; exact / within 3 / all 2 / 2 / 2; 75 min; typed 74

### 351 351 Náchod-Hronov-Stárkov-Jívka-Radvanice

Hronov, železniční stanice → Radvanice :16 in odd hours (13:16, 15:16, 17:16, 19:16, exact) and back :02 in even hours (14:02, 16:02, 18:02, exact): every 120, 1 bus. Hronov – Stárkov short trips: Stárkov → Hronov 12:50, 14:50, 16:50 (:50 even, exact), Hronov → Stárkov at the bus station 12:20, 14:25 (the 14:05 from Náchod), 16:20, 18:20: every 120 at :22, within 3 of all four, no exact (:20 leaves the 14:25 5 min off in the line's model hour). Short workings at a repeating slot both ways, Step 5: own line, 1 bus. Jívka II (továrna, penzion, hasičská zbrojnice) is only on the 15:18 from Jívka (and 6:13): 351 Jívka every 480 with the 14:46 out and 15:18 back, 1 bus. path_check: the 14:02 from Radvanice runs by Velký Dřevíč, pila and pošta and Jívka, SKJ, the line by the road of the 16:02; both roads are on lines (SKJ on Trutnovsko's 408 Jívka). passing_check ONE WAY at Velký Dřevíč, hostinec: the Stárkov trips that go round by Rokytník (12:50, 14:50, 14:05, 16:20) and the main line's two roads; every stop is on a line.

- **351**, every 120, 1 bus, window 13:40-15:40
  - Hronov, železniční stanice → Radvanice, železniční stanice: ok; slots 15:16, real 15:16; exact / within 3 / all 5 / 5 / 5; 41 min; typed 15
  - Radvanice, železniční stanice → Hronov, železniční stanice: ok; slots 14:02, real 14:02; exact / within 3 / all 3 / 4 / 4; 41 min; typed 61
- **351 Stárkov**, every 120, 1 bus, window 13:40-15:40
  - Hronov, autobusová stanice → Stárkov, náměstí: ok; slots 14:22, real 14:25; exact / within 3 / all 0 / 4 / 10; 20 min; typed 81
  - Stárkov, náměstí → Hronov, železniční stanice: ok; slots 14:50, real 14:50; exact / within 3 / all 4 / 4 / 8; 23 min; typed 109
- **351 Jívka**, every 480, 1 bus, window 13:40-15:40
  - Hronov, železniční stanice → Jívka, Horní Vernéřovice, autobusová stanice: ok; slots 14:46, real 14:46; exact / within 3 / all 1 / 1 / 1; 29 min; typed 345
  - Jívka, Horní Vernéřovice, autobusová stanice → Hronov, autobusová stanice: ok; slots 15:18, real 15:18; exact / within 3 / all 1 / 1 / 3; 30 min; typed 377

### 352 352 Hronov-Vysoká Srbská-Žďárky-Malá Čermná-Kudowa Zdrój

One bus all afternoon, from Hronov, železniční stanice every hour at :17 on a different round each time, and its sequence 13:17-18:55 ends where it began: the next 13:17 is 19:17, the real 19:17 to Malá Čermná. So one circuit every 360 with eleven entries, all exact; Velké Poříčí, ATAS (13:17 / 14:07, 18:17 / 18:47), Zálesí, Vysoká Srbská and Žďárky are all on it. Every 120 (Malá Čermná in odd hours, Žďárky in even hours) would be exact 15:17-17:47 but drops ATAS, which only 351's 13:42 also serves. Trips to Kudowa-Zdrój (licence 001352: 4:31, 5:12, 10:11, 12:11, 21:00 in the timetable) are cut at Malá Čermná, the last stop in Czechia.

- **352**, every 360, 1 bus, window 13:00-19:00
  - Hronov, železniční stanice → Velké Poříčí, ATAS: ok; slots 13:17, real 13:17; exact / within 3 / all 1 / 1 / 2; 35 min; typed 16
  - Velké Poříčí, ATAS → Žďárky, hasičská zbrojnice: ok; slots 14:07, real 14:07; exact / within 3 / all 1 / 1 / 2; 26 min; typed 66
  - Žďárky, hasičská zbrojnice → Hronov, železniční stanice: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 25 min; typed 94
  - Hronov, železniční stanice → Hronov, Malá Čermná: ok; slots 15:17, real 15:17; exact / within 3 / all 2 / 2 / 3; 29 min; typed 136
  - Hronov, Malá Čermná → Hronov, železniční stanice: ok; slots 15:47, real 15:47; exact / within 3 / all 1 / 1 / 3; 17 min; typed 166
  - Hronov, železniční stanice → Žďárky, hasičská zbrojnice: ok; slots 16:17, real 16:17; exact / within 3 / all 1 / 1 / 3; 11 min; typed 196
  - Žďárky, hasičská zbrojnice → Hronov, železniční stanice: ok; slots 16:30, real 16:30; exact / within 3 / all 1 / 1 / 2; 25 min; typed 209
  - Hronov, železniční stanice → Hronov, Malá Čermná: ok; slots 17:17, real 17:17; exact / within 3 / all 2 / 2 / 3; 29 min; typed 256
  - Hronov, Malá Čermná → Hronov, železniční stanice: ok; slots 17:47, real 17:47; exact / within 3 / all 1 / 1 / 3; 17 min; typed 286
  - Hronov, železniční stanice → Velké Poříčí, ATAS: ok; slots 18:17, real 18:17; exact / within 3 / all 1 / 1 / 2; 29 min; typed 316
  - Velké Poříčí, ATAS → Hronov, železniční stanice: ok; slots 18:47, real 14:07 18:47; exact / within 3 / all 1 / 1 / 3; 8 min; typed 346

### 340 340 Červený Kostelec-Hronov

Every 30 minutes 13:15-16:15 (Červený Kostelec, železniční stanice :15 / :45, Hronov :17 / :47, the :47 trips start at the Hronov bus station at :50), hourly after 16:15. Model hour 14:30-16:30 (hand anchor 15:00, inside the busiest two hours): all eight slots have a real bus within 3 min (the :45 / :50 trips read at the Hronov bus station). Every 30, 2 buses. Short trips Červený Kostelec station – bus station and to Luko are off the pattern; Luko is on 303, 320 and 321. Červený Kostelec, pošta is only on the 12:52 (and 7:43): coverage exception. M rows to 321 and from 321 are on trips that do not run on Tuesday (1xx).

- **340**, every 30, 2 buses, window 14:30-16:30
  - Červený Kostelec, železniční stanice → Hronov, železniční stanice: ok; slots 14:45 15:15 15:45 16:15, real 14:45 15:15 15:45 16:15; exact / within 3 / all 15 / 17 / 18; 25 min; typed 14
  - Hronov, železniční stanice → Červený Kostelec, železniční stanice: ok; slots 14:47 15:17 15:47 16:17, real 14:47 15:17 15:47 16:17; exact / within 3 / all 11 / 14 / 16; 25 min; typed 16

### 303 303 Náchod-Kramolna-Olešnice-Červený Kostelec

Náchod 13:13, 14:45, 15:50, 16:50 and Červený Kostelec 14:10, 15:10, 16:10, 17:25 (plus 11:45, 12:40, 18:30, 19:20). Hourly (Náchod :50, Červený Kostelec :10) fails in the line's model hour 15:30-17:30 (17:10 has no bus; the real one leaves at 17:25). Exact every 480 with four slots each way (rule: an exact multi-slot row beats a simpler interval that fails Step 4), 2 buses. path_check: the 16:50 and 13:13 go round by Stolín, průmyslová zóna and Elitex (on 321 and 340); the stop list is the road of the 15:50 and 14:45.

- **303**, every 480, 2 buses, window 15:30-17:30
  - Náchod, autobusová stanice → Červený Kostelec, autobusová stanice: ok; slots 15:50 16:50, real 15:50 16:50; exact / within 3 / all 4 / 5 / 11; 32 min; typed 252 344 409 469
  - Červený Kostelec, autobusová stanice → Náchod, autobusová stanice: ok; slots 16:10 17:25, real 16:10 17:25; exact / within 3 / all 4 / 5 / 12; 31 min; typed 24 309 369 429

### 300 300 Trutnov-Starý Rokytník-Úpice-Červený Kostelec-Náchod

Trutnov :05 → Náchod and Náchod :35 → Trutnov, hourly all day (13 of 15 and 9 of 12 exact). 3 buses; the bus turns at Náchod :24 → :35 and at Trutnov :55 → :05 by itself. Some buses take the road by Rtyně, Pančák and Kampelička (17:05, 17:35, morning): their stops are on 341. Zábrodí, Horní Rybníky, Čertovina is only on the 13:50 Náchod – Červený Kostelec and the 7:00 back: 300 Čertovina every 480 with exactly those two (as Svitavsko 373 / Orlickoústecko 930 Svinná), 1 bus; its 15:00 slot stands for the 7:00 (Step 4 EMPTY by design). M rows 300 → 301 at Trutnov and Červený Kostelec: 6:57 / 7:05, 18:55 / 19:00 and 10:26 / 10:30, not regular in the afternoon. At Náchod 375 arrives :35 when 300 leaves :35, and 300 arrives :24 when 375 leaves :25, but 300 turns on itself in 11 minutes every hour: no pair.

- **300**, every 60, 3 buses, window 13:50-15:50
  - Trutnov, autobusová stanice → Náchod, autobusová stanice: ok; slots 14:05 15:05, real 14:05 15:05; exact / within 3 / all 13 / 13 / 15; 79 min; typed 4
  - Náchod, autobusová stanice → Trutnov, autobusová stanice: ok; slots 14:35 15:35, real 14:35 15:35; exact / within 3 / all 9 / 9 / 12; 80 min; typed 34
- **300 Čertovina**, every 480, 1 bus, window 13:50-15:50
  - Náchod, autobusová stanice → Červený Kostelec, autobusová stanice: ok; slots 13:50, real 13:50; exact / within 3 / all 1 / 1 / 1; 18 min; typed 289
  - Červený Kostelec, autobusová stanice → Náchod, autobusová stanice: EMPTY; slots 15:00(-), real none; exact / within 3 / all 1 / 1 / 1; 20 min; typed 359

### 302 302 Náchod-Kramolna-Studnice-Česká Skalice-Jaroměř

Outstation line: Náchod → Česká Skalice 14:20, 15:05, 16:20, 17:20, 18:20 (and 13:35 to Studnice), back 13:55 (the 13:30 from Jaroměř), 15:45, 17:40, 19:40; at Česká Skalice 5 in, 3 out 13:00-19:00. Both ways at the inbound rate, every 120: Náchod :20 in even hours (exact), Česká Skalice :42 (the 15:45, 17:40, 19:40 within 3; :40 leaves 15:45 5 min off in the model hour). 1 bus. 15:05 and 17:20 from Náchod off the pattern (passing_check ONE WAY). The two Jaroměř trips use stops 306 serves.

- **302**, every 120, 1 bus, window 15:30-17:30
  - Náchod, autobusová stanice → Česká Skalice, náměstí: ok; slots 16:20, real 16:20 17:20; exact / within 3 / all 4 / 4 / 12; 30 min; typed 79
  - Česká Skalice, náměstí → Náchod, autobusová stanice: ok; slots 15:42, real 15:45; exact / within 3 / all 0 / 3 / 10; 30 min; typed 41

### 306 306 Náchod-Česká Skalice-Jaroměř-Hradec Králové

Hourly Náchod :10 → Jaroměř and Jaroměř :05 → Náchod (9 of 14 exact each way), 2 buses. The CDS half (642306) has a detour version 13-31 Dec 2026; a short detour, so the regular version is read (`regular_not_diversion`). No trip runs on to Hradec Králové on 15 Dec. M rows 306 → 375 (6:57 / 7:05), 306 → 421 (9:33 / 9:37), 306 → 315 (14:35 / 14:39): once each.

- **306**, every 60, 2 buses, window 13:50-15:50
  - Náchod, autobusová stanice → Jaroměř, Terminál HD: ok; slots 14:10 15:10, real 14:10 14:45 15:10; exact / within 3 / all 9 / 9 / 14; 45 min; typed 9
  - Jaroměř, Terminál HD → Náchod, autobusová stanice: ok; slots 14:05 15:05, real 14:05 15:05; exact / within 3 / all 9 / 9 / 14; 45 min; typed 4

### 411 411 Dvůr Králové n.L.-Chvalkovice-Česká Skalice-Náchod

Detour timetable valid 13 Dec 2026 - 31 Aug 2027 (8.5 months: modelled as run). Náchod 13:30, 14:30, 15:45, 17:40; Dvůr Králové (read at the bus station) 13:20 (from the ZOO 13:11), 14:26, 15:26, 16:27 (ZOO 16:18), 17:51. Hourly fails (15:30 and 16:30 from Náchod have no bus). Exact every 480 with four slots each way, 3 buses; the line runs to Dvůr Králové, ZOO by obecní domy as the 14:30 does, because the ZOO and obecní domy have no other modelled bus here (they are Trutnovsko stops). 12:30, 19:10 and 17:51 off the pattern.

- **411**, every 480, 3 buses, window 14:20-16:20
  - Náchod, autobusová stanice → Dvůr Králové nad Labem, ZOO: ok; slots 14:30 15:45, real 14:30 15:45; exact / within 3 / all 5 / 5 / 9; 65 min; typed 39 269 329 404
  - Dvůr Králové nad Labem, ZOO → Náchod, autobusová stanice: ok; slots 15:17 16:18, real 15:17 16:18; exact / within 3 / all 5 / 6 / 10; 67 min; typed 250 316 376 437

### 382 382 Náchod-Kudowa Zdrój

Náchod – Kudowa-Zdrój (Poland), cut at Běloves, Kaufland, the last Czech stop. Náchod :30 in even hours (12:30, 14:30, 16:30; 18:30 has none, 19:30 instead), Kaufland 13:15, 15:20, 17:14. Every 120, Náchod :30, Kaufland :14 (within 3 of 13:15 and 17:14; 15:20 6 min off), 1 bus; everyone gets off at Kaufland. Běloves, škola, stadion, Montace are also on 381's 15:15 (off the pattern) and Ida on 375.

- **382**, every 120, 1 bus, window 15:30-17:30
  - Náchod, autobusová stanice → Náchod, Běloves, Kaufland: ok; slots 16:30, real 16:30; exact / within 3 / all 4 / 4 / 7; 9 min; typed 89
  - Náchod, Běloves, Kaufland → Náchod, autobusová stanice: ok; slots 17:14, real 17:14; exact / within 3 / all 1 / 2 / 7; 9 min; typed 13

### 360 360 Police n.Met.-Česká Metuje-Teplice n.Met.-Adršpach

Police :20 → Teplice nad Metují and Teplice :18 → Police every hour (13:20-17:20, 13:18-17:18), 2 buses. The 14:22 runs on to Teplice, skály (on 371). Česká Metuje, Vlásenka is only on the 13:52 / 14:07 short trip (and two morning trips): 360 Vlásenka every 480, exact, 1 bus. At Police 360 arrives :40 and 363 leaves :43, but the timetable joins 363 with 361 (below).

- **360**, every 60, 2 buses, window 13:50-15:50
  - Police nad Metují, autobusová stanice → Teplice nad Metují, náměstí: ok; slots 14:20 15:20, real 14:22 15:20; exact / within 3 / all 4 / 7 / 12; 22 min; typed 19
  - Teplice nad Metují, náměstí → Police nad Metují, autobusová stanice: ok; slots 14:18 15:18, real 14:18 15:18; exact / within 3 / all 6 / 6 / 11; 22 min; typed 17
- **360 Vlásenka**, every 480, 1 bus, window 13:50-15:50
  - Police nad Metují, autobusová stanice → Česká Metuje, Vlásenka: ok; slots 13:52, real 13:52; exact / within 3 / all 1 / 1 / 1; 14 min; typed 291
  - Česká Metuje, Vlásenka → Police nad Metují, autobusová stanice: ok; slots 14:07, real 14:07; exact / within 3 / all 1 / 1 / 2; 11 min; typed 306

### 361 361 Police n.Met.-Machov-Bělý-Police n.Met.

Police: 363 leaves every hour at :43 and comes back at :13 (long loop by Slavný, even hours) or :03 / :10 (short loop); the 361 loop leaves at :20 and is back at :50 / :57, and 361 trips to Machovská Lhota run between. The 361 bus back at :39 leaves at :43 on 363 (14:39 / 14:43, 15:39 / 15:43, 16:39 / 16:43, 18:39 / 18:43) and the 363 bus back at :13 leaves at :20 on the 361 loop (13:13 / 13:20, 15:13 / 15:20, 17:13 / 17:20, 19:13 / 19:20); 13:50 / 13:50 and 16:03 / 16:04 chain in 0 and 1 minute. The timetable marks exactly these as through buses (M rows 361 → 363 and 363 → 361 on the trips of other days, 1xx numbers). 360 fits the :40 / :43 as well but has no M row. So 361 + 363 is one Simutrans line every 60: 363 :43 (8 of 13 exact; every second one is the short loop, the line takes the long one) and the 361 loop :20 (13:20, 14:20, 15:20, 19:20 exact, 17:20 the one-way Bělý run; 16:04 off). 2 buses. Velké Petrovice, obecní úřad and most (13:45) and Vysoká Srbská, odbočka (14:50) have no other bus: 361 Machovská Lhota every 480 with the 13:45 / 14:19 / 14:50 / 15:19, all exact, 1 bus. The other Lhota trips (12:49, 16:20, 18:20) run over stops of the loop the other way round: off the pattern.

- **361 + 363**, every 60, 2 buses, window 14:00-16:00
  - Police nad Metují, autobusová stanice → Police nad Metují, autobusová stanice: ok; slots 14:43 15:43, real 14:43 15:43; exact / within 3 / all 8 / 8 / 13; 30 min; typed 42
  - Police nad Metují, autobusová stanice → Police nad Metují, autobusová stanice: ok; slots 14:20 15:20, real 14:20 15:20; exact / within 3 / all 4 / 4 / 8; 37 min; typed 19
- **361 Machovská Lhota**, every 480, 1 bus, window 14:00-16:00
  - Police nad Metují, autobusová stanice → Machov, Machovská Lhota: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 6; 25 min; typed 284. Stands for the real 13:45
  - Machov, Machovská Lhota → Police nad Metují, autobusová stanice: ok; slots 14:19, real 14:19; exact / within 3 / all 1 / 1 / 6; 20 min; typed 318
  - Police nad Metují, autobusová stanice → Machov, Machovská Lhota: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 3; 20 min; typed 349
  - Machov, Machovská Lhota → Police nad Metují, autobusová stanice: ok; slots 15:19, real 15:19; exact / within 3 / all 1 / 1 / 1; 20 min; typed 378

### 363 363 Police n. Met.-Suchý Důl-Slavný-Hlavňov-Police n. Met.

On the card of 361: 361 + 363.


### 371 371 Broumov-Meziměstí-Teplice n.M.-Adršpach

Every two hours a P-transport bus runs Broumov – Adršpach and on as 408 to Trutnov, and back (M rows on all of them: 371 11:25 → 408 12:30, 13:30 → 14:35, 15:25 → 16:30; 408 12:35 → 371 13:30, 14:32 → 15:36, 16:40 → 17:40, plus the morning). the afternoon through trips have 28 to 30 stops Broumov – Adršpach on 371 and 27 Adršpach – Trutnov on 408, so the joint line is here; 641408 is read as partner (scope `partner: trutnovsko`); Trutnovsko's card of 408 already says so. 371 + 408 every 120: Broumov :30 in odd hours (the 13:30, by Zdoňov, točna, which only it serves; 11:25 and 15:25 are 5 min earlier), straight on at Adršpach (1-4 min, untimed), Trutnov :35 in even hours (12:35, 14:32), Adršpach :30 in odd hours (13:30; 15:36 and 17:40 are 6 and 10 min later; the bus waits there 4-9 min, so it is timed). Exact in its model hour (13:00-15:00, also the default one), approximate over the day; 3 buses. Teplice short trips: Broumov 12:15, 14:25 (from Olivětín), 16:20, 18:25 and Teplice 13:00, 15:03, 17:05: every 120 at Broumov :22 (within 3 of three, 12:15 7 min early) and Teplice :03 (within 3 of all), 1 bus (Step 5 short working; hourly Broumov – Teplice together with 371 + 408). Broumov – Meziměstí 14:40 / 15:00 off the pattern. M rows 371 ⇄ 375 at Pěkov are at 21:09 and 22:35 only.

- **371 + 408**, every 120, 3 buses, window 13:00-15:00
  - Broumov, železniční stanice → Adršpach, Horní Adršpach, železniční zastávka: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 6; 64 min; typed 29
  - Adršpach, Horní Adršpach, železniční zastávka → Trutnov, autobusová stanice: not timed
  - Trutnov, autobusová stanice → Adršpach, Horní Adršpach, železniční zastávka: ok; slots 14:35, real 14:32; exact / within 3 / all 2 / 3 / 5; 51 min; typed 94
  - Adršpach, Horní Adršpach, železniční zastávka → Broumov, železniční stanice: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 7; 63 min; typed 29
- **371 Teplice**, every 120, 1 bus, window 13:30-15:30
  - Broumov, železniční stanice → Teplice nad Metují, náměstí: ok; slots 14:22, real 14:25; exact / within 3 / all 0 / 4 / 5; 40 min; typed 81
  - Teplice nad Metují, náměstí → Broumov, železniční stanice: ok; slots 15:03, real 15:03; exact / within 3 / all 1 / 3 / 4; 38 min; typed 2

### 408 408 Trutnov-Radvanice-Adršpach

Partner line of the Trutnovsko sheet: only its through buses with 371 are drawn here (371 + 408). passing_check ONE WAY at Trutnov, železniční stanice: the 408 legs are the untimed part of 371 + 408.


### 372 372 Broumov-Otovice-Božanov

Two P-transport buses run Broumov – Božanov and Broumov – Otovice at no repeating minute (Broumov 13:10, 13:30, 14:05, 14:35, 14:48, 15:15, 16:15, 16:25, 17:10, 18:25). The roads differ: the 14:35 (and 12:05) goes round by the airfield, Božanov, Dům seniorů and dolní, which nothing else serves; Otovice has only this line. Each bus is one circuit of its real afternoon (as Orlickoústecko 925, 243): the Božanov bus 13:10-19:07 every 360 (the next 13:10 is 19:10), the Otovice bus 13:30-16:45 every 240; all 20 entries exact, 0-minute turns as in the timetable, 1 bus each. Every 120 would have put the even-hour bus on the 16:15 and lost the Dům seniorů stops.

- **372**, every 360, 1 bus, window 13:00-19:00
  - Broumov, železniční stanice → Božanov, horní: ok; slots 13:10, real 13:10; exact / within 3 / all 1 / 1 / 1; 14 min; typed 9
  - Božanov, horní → Broumov, železniční stanice: ok; slots 13:25, real 13:25; exact / within 3 / all 1 / 1 / 1; 17 min; typed 24
  - Broumov, železniční stanice → Božanov, obecní úřad: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 3; 11 min; typed 64
  - Božanov, obecní úřad → Broumov, železniční stanice: ok; slots 14:17, real 14:17; exact / within 3 / all 1 / 1 / 2; 13 min; typed 76
  - Broumov, železniční stanice → Božanov, horní: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 2; 29 min; typed 94
  - Božanov, horní → Broumov, železniční stanice: ok; slots 15:19, real 15:19; exact / within 3 / all 1 / 1 / 1; 25 min; typed 138
  - Broumov, železniční stanice → Božanov, horní: ok; slots 16:15, real 16:15; exact / within 3 / all 1 / 1 / 2; 23 min; typed 194
  - Božanov, horní → Broumov, železniční stanice: ok; slots 16:40, real 16:40; exact / within 3 / all 1 / 1 / 2; 17 min; typed 219
  - Broumov, železniční stanice → Božanov, horní: ok; slots 17:10, real 17:10; exact / within 3 / all 1 / 1 / 2; 15 min; typed 249
  - Božanov, horní → Broumov, železniční stanice: ok; slots 17:25, real 17:25; exact / within 3 / all 1 / 1 / 3; 17 min; typed 264
  - Broumov, železniční stanice → Božanov, horní: ok; slots 18:25, real 18:25; exact / within 3 / all 1 / 1 / 3; 24 min; typed 324
  - Božanov, horní → Broumov, železniční stanice: ok; slots 18:50, real 18:50; exact / within 3 / all 1 / 1 / 3; 17 min; typed 349
- **372 Otovice**, every 240, 1 bus, window 13:00-17:00
  - Broumov, železniční stanice → Otovice, točna: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 2; 22 min; typed 29
  - Otovice, točna → Broumov, železniční stanice: ok; slots 13:53, real 13:53; exact / within 3 / all 1 / 1 / 3; 10 min; typed 52
  - Broumov, železniční stanice → Otovice, točna: ok; slots 14:48, real 14:48; exact / within 3 / all 1 / 1 / 3; 10 min; typed 107
  - Otovice, točna → Broumov, železniční stanice: ok; slots 15:00, real 15:00 15:34; exact / within 3 / all 1 / 1 / 3; 10 min; typed 119
  - Broumov, železniční stanice → Božanov, horní: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 1; 15 min; typed 134
  - Božanov, horní → Broumov, železniční stanice: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 2; 17 min; typed 149
  - Broumov, železniční stanice → Otovice, točna: ok; slots 16:25, real 16:25; exact / within 3 / all 1 / 1 / 3; 10 min; typed 204
  - Otovice, točna → Broumov, železniční stanice: ok; slots 16:35, real 16:35; exact / within 3 / all 2 / 2 / 3; 10 min; typed 214

### 374 374 Broumov-Šonov

Broumov – Šonov, one bus: Broumov 13:39, 14:50, 16:05, 17:10, back 13:59, 15:10, 16:30, 17:33 (gaps 65-75 min); no interval of the list passes Step 4 (every 60 and every 72 / 80 leave slots 10-20 min off). Exact every 480 with four slots each way, 1 bus (0-minute turn at Šonov as in the timetable).

- **374**, every 480, 1 bus, window 15:30-17:30
  - Broumov, železniční stanice → Šonov, konečná: ok; slots 16:05 17:10, real 16:05 17:10; exact / within 3 / all 4 / 4 / 8; 20 min; typed 9 278 349 424
  - Šonov, konečná → Broumov, železniční stanice: ok; slots 16:30, real 16:30; exact / within 3 / all 4 / 4 / 9; 15 min; typed 32 298 369 449

### 373 373 Broumov-Heřmánkovice,Janovičky

Broumov – Benešov, točna: the 14:00 out and, back, only the 6:58 (and 6:45 out). Benešov, penzion and točna have no other bus. Every 480 with the 14:00 and the 6:58 (its afternoon repeat 14:58 stands for the 6:58), 1 bus.

- **373**, every 480, 1 bus, window 15:30-17:30
  - Broumov, železniční stanice → Broumov, Benešov, točna: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 9 min; typed 299. Stands for the real 14:00
  - Broumov, Benešov, točna → Broumov, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 10 min; typed 357. Stands for the real 6:58

### 376 376 Křinice-Broumov-Heřmánkovice

Two P-transport buses to Křinice and Heřmánkovice at no fixed minute (Broumov → Křinice 13:05, 14:25, 15:25, 16:25, 17:15, 19:35; → Heřmánkovice 12:55, 14:15, 15:00, 18:00, 18:55 and through Broumov from Křinice 15:51, 16:51, 18:31). The buses can be followed through the timetable without a gap (0-3 min turns). Each is one circuit of its real afternoon every 360: the Křinice bus 13:05-17:23, the Heřmánkovice bus 12:55-18:53 (its next 12:55 is 18:55, the real 18:55); all 21 entries exact, 1 bus each. An hourly circuit fitted only 15:25-17:23 (Step 4 EMPTY at 17:25 and 15:09).

- **376 Křinice**, every 360, 1 bus, window 13:00-19:00
  - Broumov, železniční stanice → Křinice, konečná: ok; slots 13:05, real 13:05 18:30; exact / within 3 / all 1 / 1 / 4; 11 min; typed 4
  - Křinice, konečná → Broumov, železniční stanice: ok; slots 13:16, real 13:16; exact / within 3 / all 1 / 1 / 3; 12 min; typed 15
  - Broumov, železniční stanice → Křinice, konečná: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 1; 11 min; typed 84
  - Křinice, konečná → Broumov, železniční stanice: ok; slots 14:36, real 14:36 15:41; exact / within 3 / all 1 / 1 / 3; 12 min; typed 95
  - Broumov, železniční stanice → Křinice, konečná: ok; slots 15:25, real 15:25; exact / within 3 / all 1 / 1 / 2; 11 min; typed 144
  - Křinice, konečná → Heřmánkovice, odbočka Janovičky: ok; slots 15:41, real 15:41 16:41; exact / within 3 / all 1 / 1 / 3; 27 min; typed 160
  - Heřmánkovice, odbočka Janovičky → Broumov, železniční stanice: ok; slots 16:09, real 16:09 17:10; exact / within 3 / all 1 / 1 / 4; 14 min; typed 188
  - Broumov, železniční stanice → Křinice, konečná: ok; slots 16:25, real 16:25; exact / within 3 / all 1 / 1 / 1; 11 min; typed 204
  - Křinice, konečná → Heřmánkovice, točna: ok; slots 16:41, real 16:41; exact / within 3 / all 1 / 1 / 1; 28 min; typed 220
  - Heřmánkovice, točna → Broumov, železniční stanice: ok; slots 17:09, real 17:09; exact / within 3 / all 1 / 1 / 2; 14 min; typed 248
- **376 Heřmánkovice**, every 360, 1 bus, window 12:45-18:45
  - Broumov, železniční stanice → Heřmánkovice, odbočka Janovičky: ok; slots 12:55, real 12:55; exact / within 3 / all 2 / 2 / 2; 16 min; typed 354
  - Heřmánkovice, odbočka Janovičky → Broumov, železniční stanice: ok; slots 13:12, real 13:12 18:14; exact / within 3 / all 1 / 3 / 5; 14 min; typed 11
  - Broumov, železniční stanice → Heřmánkovice, odbočka Janovičky: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 3; 16 min; typed 74
  - Heřmánkovice, odbočka Janovičky → Broumov, železniční stanice: ok; slots 14:32, real 14:32 15:16; exact / within 3 / all 1 / 1 / 3; 14 min; typed 91
  - Broumov, železniční stanice → Heřmánkovice, točna: ok; slots 15:00, real 15:00 16:55; exact / within 3 / all 1 / 1 / 3; 14 min; typed 119
  - Heřmánkovice, točna → Broumov, železniční stanice: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 1; 15 min; typed 134
  - Broumov, železniční stanice → Křinice, konečná: ok; slots 17:15, real 17:15; exact / within 3 / all 1 / 1 / 4; 11 min; typed 254
  - Křinice, konečná → Broumov, železniční stanice: ok; slots 17:26, real 16:41 17:26; exact / within 3 / all 1 / 1 / 4; 12 min; typed 265
  - Broumov, železniční stanice → Heřmánkovice, odbočka Janovičky: ok; slots 18:00, real 18:00; exact / within 3 / all 1 / 1 / 2; 13 min; typed 299
  - Heřmánkovice, odbočka Janovičky → Křinice, konečná: ok; slots 18:14, real 18:14; exact / within 3 / all 1 / 1 / 4; 27 min; typed 313
  - Křinice, konečná → Broumov, železniční stanice: ok; slots 18:41, real 18:41; exact / within 3 / all 1 / 1 / 2; 12 min; typed 340

### 364 364 Broumov-Hynčice-Meziměstí-Ruprechtice

Meziměstí: one bus runs the 364 shuttles to Ruprechtice and the 366 shuttles to Vižňov in turn all afternoon (Meziměstí, železniční stanice: 14:28 / 14:30, 15:18 / 15:25, 15:44 / 15:50, 17:03 / 17:05; the trips never overlap), as one bus ran MHD Polička 1, 2, 3. At Ruprechtice two buses swap at 14:00 / 14:19: the bus from Broumov at 13:45 goes on to Meziměstí (M row 364 13 → 16) and the bus that went up at 13:30 goes to Broumov at 14:00. Hynčice, železniční zastávka and Jetřichov, Lučná are only on these Broumov trips. One circuit every 240 holds the afternoon with both buses (14 entries, all real minutes; the 17:30 and 18:00 stand for the 13:30 and 14:00), 2 buses. M rows 364 → 371 and 366 → 371 at Meziměstí (7:16) and 372 → 364 (5:30) are morning only.

- **364 + 366**, every 240, 2 buses, window 13:30-17:30
  - Broumov, železniční stanice → Meziměstí, Ruprechtice, točna: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 2; 33 min; typed 44
  - Meziměstí, Ruprechtice, točna → Meziměstí, železniční stanice: ok; slots 14:19, real 14:19; exact / within 3 / all 1 / 1 / 1; 9 min; typed 78
  - Meziměstí, železniční stanice → Meziměstí, Vižňov, konečná: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 2; 8 min; typed 89
  - Meziměstí, Vižňov, konečná → Meziměstí, železniční stanice: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 2; 8 min; typed 99
  - Meziměstí, železniční stanice → Meziměstí, Vižňov, konečná: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 3; 9 min; typed 119
  - Meziměstí, Vižňov, konečná → Meziměstí, železniční stanice: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 2; 8 min; typed 129
  - Meziměstí, železniční stanice → Meziměstí, Ruprechtice, točna: ok; slots 15:25, real 15:25; exact / within 3 / all 1 / 1 / 1; 9 min; typed 144
  - Meziměstí, Ruprechtice, točna → Meziměstí, železniční stanice: ok; slots 15:35, real 15:35; exact / within 3 / all 1 / 1 / 2; 9 min; typed 154
  - Meziměstí, železniční stanice → Meziměstí, Vižňov, konečná: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 2; 8 min; typed 169
  - Meziměstí, Vižňov, konečná → Meziměstí, železniční stanice: ok; slots 16:55, real 16:55; exact / within 3 / all 1 / 1 / 3; 8 min; typed 234
  - Meziměstí, železniční stanice → Meziměstí, Ruprechtice, točna: ok; slots 17:05, real 17:05; exact / within 3 / all 1 / 1 / 2; 9 min; typed 4
  - Meziměstí, Ruprechtice, točna → Meziměstí, železniční stanice: ok; slots 17:15, real 17:15; exact / within 3 / all 1 / 1 / 2; 9 min; typed 14
  - Meziměstí, železniční stanice → Meziměstí, Ruprechtice, točna: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 2; 9 min; typed 29
  - Meziměstí, Ruprechtice, točna → Broumov, železniční stanice: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 2; 22 min; typed 59

### 366 366 Starostín-Meziměstí-Vižňov

On the card of 364: 364 + 366.


### 321 321 Červený Kostelec-Červená Hora-Hořičky-Lhota p. Hořičkami

Červený Kostelec :35 → Hořičky :59, Hořičky :01 → back :25, hourly 14:35-16:35 (12:35, 18:42 also), 1 bus, all window slots exact. At Hořičky 314 (Transdev) arrives :57 and leaves :00 and 321 (CDS) arrives :59 and leaves :01: a timed connection of two operators, no M row.

- **321**, every 60, 1 bus, window 15:30-17:30
  - Červený Kostelec, autobusová stanice → Hořičky, náměstí: ok; slots 15:35 16:35, real 15:35 16:35; exact / within 3 / all 4 / 4 / 8; 24 min; typed 34
  - Hořičky, náměstí → Červený Kostelec, autobusová stanice: ok; slots 16:01 17:01, real 16:01 17:01; exact / within 3 / all 6 / 6 / 7; 24 min; typed 0

### 320 320 Česká Skalice-Žernov-Červená Hora-Česká Skalice/Červený Kostelec

Loops from Česká Skalice: Studnice first in even hours (14:36, 16:36, 18:35, exact), Žernov first in odd hours (15:37). One line with both loops every 120 (the Plzeň 4 form), 1 bus, exact. Červený Kostelec trips (13:30 / 13:55, 17:35) run over stops of 321, 303 and 340; off the pattern. M rows 302 ⇄ 320 at Studnice and 421 → 320 at Česká Skalice are in the morning.

- **320**, every 120, 1 bus, window 15:30-17:30
  - Česká Skalice, náměstí → Česká Skalice, náměstí: ok; slots 16:36, real 16:36; exact / within 3 / all 2 / 3 / 3; 37 min; typed 95
  - Česká Skalice, náměstí → Česká Skalice, náměstí: ok; slots 15:37, real 15:37; exact / within 3 / all 1 / 1 / 1; 38 min; typed 36

### 421 421 Úpice-Hořičky-Česká Skalice

Úpice :35 → Česká Skalice, železniční stanice and back :37, hourly 12:35-16:37, all exact, 2 buses. Between Hořičky and Česká Skalice the buses alternate two roads (by Vestec, Větrník and Lhota pod Hořičkami, or by Vestec, odbočka Pohodlí and Světlá); the stop list is the road of the slot in the model hour, the other road's stops are on the other direction or 321 (path_check 16:35 and 16:37, passing_check ONE WAY at Větrník). The Maršov u Úpice trips (12:05, 13:02, 16:05; back 12:31, 13:21, 16:31) are run by 301 buses from Trutnov (M rows 301 → 421 13:01 / 13:02, 16:01 / 16:05; 421 → 301 12:50 / 12:57, 13:40 / 13:42, 16:50 / 16:52); 301 has more stops, so the joint line 301 + 421 is on the Trutnovsko sheet, which models it (its scope has 642421 as partner). M row 421 → 307 (13:16 / 13:20) once.

- **421**, every 60, 2 buses, window 15:30-17:30
  - Úpice, most F. L. Riegra → Česká Skalice, železniční stanice: ok; slots 15:35 16:35, real 15:35 16:35; exact / within 3 / all 5 / 5 / 5; 44 min; typed 34
  - Česká Skalice, železniční stanice → Úpice, most F. L. Riegra: ok; slots 15:37 16:37, real 15:38 16:37; exact / within 3 / all 6 / 9 / 9; 47 min; typed 36

### 308 308 N.Město n.Met.-Slavoňov-N.Hrádek-Č.Čermná-Náchod

Náchod :20 → Nové Město (14:20-17:20 to the railway station; 12:20 and 13:20 only to Nový Hrádek, read there) and Nové Město, železniční stanice :43 → Náchod (13:43-17:43, and 14:35 from Náchodská), all exact; the line runs every bus to Nové Město (as Svitavsko 840), 3 buses. Náchod – Nový Hrádek 14:50, 18:20, 19:20 and Nový Hrádek – Náchod 13:07 off the pattern on the same road. M rows 308 → 332 (13:52 / 13:55) and 308 → 262 (15:22 / 15:26, Rychnovsko) once each.

- **308**, every 60, 3 buses, window 13:00-15:00
  - Náchod, autobusová stanice → Nové Město nad Metují, železniční stanice: ok; slots 13:20 14:20, real 13:20 14:20 14:50; exact / within 3 / all 13 / 13 / 17; 56 min; typed 19
  - Nové Město nad Metují, železniční stanice → Náchod, autobusová stanice: ok; slots 13:43 14:43, real 13:43 14:43; exact / within 3 / all 9 / 9 / 9; 57 min; typed 42

### 332 332 Nové Město n.Met.-Mezilesí-Dobřany/ Nový Hrádek

At Slavoňov, Blažkov, rozcestí only 332 arrives (13:56, 15:56) and only 308 leaves (13:58, 15:58): the 332 buses from the Nové Město railway station through Libchyně change number there and go back as 308 to the square, every two hours. On other days the timetable marks 332 → 308 at Nový Hrádek as through buses. 332 + 308 every 120, :32 from the railway station (both exact), straight on at the turn-off, 1 bus. Dobřany: Nové Město 14:28 (from Náchodská, the bus of 330 13:40, M row) and 11:36, back 12:45, 15:19: 332 Dobřany every 480 with the 14:28 / 15:19, exact, 1 bus. Mezilesí, Sendraž, Jestřebí, Janov and Dobřany are only on 332. Janov trips (16:35 / 17:53) and the 13:55 from Nový Hrádek are off the pattern (passing_check ONE WAY at Slavoňov, střed).

- **332 + 308**, every 120, 1 bus, window 15:30-17:30
  - Nové Město nad Metují, železniční stanice → Slavoňov, Blažkov, rozcestí: ok; slots 15:32, real 15:32 16:35; exact / within 3 / all 2 / 2 / 8; 24 min; typed 31
  - Slavoňov, Blažkov, rozcestí → Nové Město nad Metují, náměstí Republiky: not timed
  - Nové Město nad Metují, náměstí Republiky → Nové Město nad Metují, železniční stanice: not timed
- **332 Dobřany**, every 480, 1 bus, window 15:30-17:30
  - Nové Město nad Metují, Náchodská → Dobřany: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 47 min; typed 327. Stands for the real 14:28
  - Dobřany → Nové Město nad Metují, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 38 min; typed 378. Stands for the real 15:19

### 330 330 Nové Město n.Met.-Nahořany-Velká Jesenice-Rychnovek-Jaroměř

Jaroměř :30 → Nové Město and Nové Město :50 → Jaroměř in even hours (12:30, 16:30, 18:30, 20:30; 12:50, 14:50, 16:50, 18:50), exact, every 120, 2 buses. In between single trips continue from other lines (M rows 267 → 330 13:59 / 14:02, 313 → 330 14:29 / 14:30, 330 → 332 14:26 / 14:28, 330 → 336 15:07 / 15:08, 330 → 313 15:23 / 15:25, 19:23 / 19:25, 330 → 313 16:19 / 16:20, 112 → 330 15:48 / 15:50, 330 → 112 18:04 / 18:06): each pair once or twice, Transdev's pool at Jaroměř and Nové Město, not regular; sentences on the card. Rychnovek, Zvole: Jaroměř 15:50, 17:32, back 16:10, 17:55; Zvole, Volovka and Rychnovek have no other bus: 330 Zvole every 480, exact, 1 bus.

- **330**, every 120, 2 buses, window 15:30-17:30
  - Jaroměř, Terminál HD → Nové Město nad Metují, náměstí Republiky: ok; slots 16:30, real 16:30; exact / within 3 / all 5 / 5 / 5; 40 min; typed 89
  - Nové Město nad Metují, náměstí Republiky → Jaroměř, Terminál HD: ok; slots 16:50, real 16:50; exact / within 3 / all 3 / 3 / 4; 40 min; typed 109
- **330 Zvole**, every 480, 1 bus, window 15:30-17:30
  - Jaroměř, Terminál HD → Rychnovek, Zvole, náves: ok; slots 15:50, real 15:50; exact / within 3 / all 2 / 2 / 3; 14 min; typed 31 409
  - Rychnovek, Zvole, náves → Jaroměř, pod náměstím: ok; slots 16:10, real 16:10; exact / within 3 / all 2 / 2 / 3; 9 min; typed 54 429

### 307 307 Česká Skalice-Provodov-Šonov-Nové Město n.Met.

On the card of 333: 333 + 307.


### 333 333 Nové Město n.Met.-Nahořany-Velká Jesenice-Česká Skalice

Twice in the afternoon a bus comes to Nové Město as 307 and leaves 3 min later as 333 (13:44 / 13:47 CDS, 15:49 / 15:52 Transdev; at Nové Město, náměstí Republiky nothing else fits). 307 has no other afternoon trip that way, so the 307 buses go back as 333. Every 120 fails (307 has no bus at 17:25 and the real minutes drift by 5), so 333 + 307 is exact every 480 with two slots each way, 1 bus; the 333 leg takes the road of the 13:47 through the meat works (masokombinát), which only it serves. From Česká Skalice, železniční stanice buses go through Říkov, kaple and Doubravice (only there) to Nové Město every two hours (13:40, 15:35) and come back as other trips: 333 Říkov every 120 at :37 (within 3 of both), back empty for these stops, 1 bus (the 13:40 ends at Nové Město, Slza: path_check / branch_check). 17:45 and 307 14:12 off the pattern.

- **333 + 307**, every 480, 1 bus, window 15:30-17:30
  - Česká Skalice, náměstí → Nové Město nad Metují, náměstí Republiky: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 2; 24 min; typed 259 384. Stands for the real 13:20, 15:25
  - Nové Město nad Metují, náměstí Republiky → Česká Skalice, náměstí: ok; slots 15:52, real 15:52; exact / within 3 / all 2 / 2 / 3; 32 min; typed 286 411
- **333 Říkov**, every 120, 1 bus, window 15:30-17:30
  - Česká Skalice, železniční stanice → Nové Město nad Metují, náměstí Republiky: ok; slots 15:37, real 15:35; exact / within 3 / all 0 / 2 / 2; 40 min; typed 36
  - Nové Město nad Metují, náměstí Republiky → Česká Skalice, železniční stanice: not timed

### 334 334 Náchod-Provodov-Šonov-Nové Město n.Met.

Náchod 13:15 → Nové Město, Náchodská through AMMANN, and the same bus back 14:05 by the short road (AMMANN, Vrchoviny, dolní, Staré Město, Bartoň): AMMANN has no other bus. Every 480 with those two, 1 bus. 14:12, 18:15 out and 12:55, 19:15 back run on the Provodov road of the 13:15 (on 307 too); off the pattern.

- **334**, every 480, 1 bus, window 13:10-15:10
  - Náchod, autobusová stanice → Nové Město nad Metují, Náchodská: ok; slots 13:15, real 13:15; exact / within 3 / all 1 / 1 / 1; 37 min; typed 254
  - Nové Město nad Metují, Náchodská → Náchod, autobusová stanice: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 1; 20 min; typed 304

### 336 336 Nové Město n.Met.-Přibyslav

Two afternoon round trips 77 minutes apart (13:49 / 14:03, 15:08 / 15:20), from different stops in Nové Město. Step 8: the interval the trips have, every 80, read at Nové Město, sokolovna, which all pass (within 2 of both), 1 bus. branch_check / path_check: the 14:03 ends at the square, the 13:49 starts at Náchodská.

- **336**, every 80, 1 bus, window 13:40-15:40
  - Nové Město nad Metují, železniční stanice → Přibyslav: ok; slots 13:50 15:10, real 13:51 15:08; exact / within 3 / all 0 / 2 / 3; 11 min; typed 49
  - Přibyslav → Nové Město nad Metují, železniční stanice: ok; slots 14:02 15:22, real 14:03 15:20; exact / within 3 / all 0 / 2 / 4; 8 min; typed 61

### 337 337 Nové Město n.Met.-Bohuslavice-Dobruška

Nové Město – Dobruška, about hourly at no fixed minute: Nové Město 13:20, 14:11, 15:10, 16:08 (14:11, 16:08 through Vršovka, which only 337 serves), Dobruška 13:13, 14:10, 14:41 (by Opočno), 15:55, 17:30. Hourly passes from Nové Město but not from Dobruška. Exact every 480 with four slots each way, 3 buses (sized from the slots), read at Krčín, most for the Dobruška buses (they end at four different stops in Nové Město). 12:24 and 14:41 off the pattern; Opočno, železniční stanice and Pohoří, prodejna (14:41 only) are on Rychnovsko's 263 and 313: coverage exception. M rows 337 → 308 (13:41 / 13:43) and 337 → 331 (14:33) once.

- **337**, every 480, 3 buses, window 14:10-16:10
  - Nové Město nad Metují, náměstí Republiky → Dobruška, autobusová stanice: ok; slots 14:11 15:10 16:08, real 14:11 15:10 16:08; exact / within 3 / all 4 / 4 / 5; 35 min; typed 259 310 369 427
  - Dobruška, autobusová stanice → Nové Město nad Metují, náměstí Republiky: ok; slots 14:10 15:55, real 14:10 14:41 15:55; exact / within 3 / all 5 / 5 / 8; 25 min; typed 29 252 309 414

### 312 312 Jaroměř-Zaloňov-Velichovky-Dubenec

One bus: Jaroměř → Dubenec 12:27, 14:24, 16:30, 18:28 (the 16:30 straight, the others round by Zaloňov and Litíč, the 14:24 and 18:28 also by Zaloňov, Rtyně, obec, which only they serve) and Dubenec → Jaroměř 13:02 (by Zaloňov), 15:07, 17:02, 19:04 (straight). Every 120 on one road would drop Rtyně or put the line on a road its slot trip does not take; so one line with Jaroměř twice every 240 (the Plzeň 4 form): 14:24 by Zaloňov / 15:07 and 16:30 straight / 17:02, all four exact, 1 bus; its repeats 18:24 / 19:07 stand for the real 18:28 / 19:04, 12:27 is 3 min from 12:30. 15:43 through the town (gymnázium, poliklinika, also on 330's 13:40) and by Zaloňov, back 16:19: 312 poliklinika every 480, exact, 1 bus. Velichovky short trips off the pattern (stops on 312). Hustířany, točna: only the 13:23, whose bus runs on as 315 (M row, once): coverage exception. The M rows 312 → 312 at Dubenec are the loop of one bus.

- **312**, every 240, 1 bus, window 15:30-17:30
  - Jaroměř, Terminál HD → Dubenec, hostinec: ok; slots no slot, real 15:43; exact / within 3 / all 1 / 1 / 4; 41 min; typed 83. Stands for the real 14:24
  - Dubenec, hostinec → Jaroměř, Terminál HD: ok; slots no slot, real none; exact / within 3 / all 1 / 2 / 5; 26 min; typed 126. Stands for the real 15:07, 19:04
  - Jaroměř, Terminál HD → Dubenec, hostinec: ok; slots 16:30, real 16:30; exact / within 3 / all 1 / 1 / 6; 26 min; typed 209
  - Dubenec, hostinec → Jaroměř, Terminál HD: ok; slots 17:02, real 17:02; exact / within 3 / all 1 / 1 / 1; 28 min; typed 1
- **312 poliklinika**, every 480, 1 bus, window 15:30-17:30
  - Jaroměř, Terminál HD → Dubenec, hostinec: ok; slots 15:43, real 15:43; exact / within 3 / all 1 / 1 / 1; 35 min; typed 402
  - Dubenec, hostinec → Jaroměř, Terminál HD: ok; slots 16:19, real 16:19; exact / within 3 / all 1 / 1 / 1; 27 min; typed 438

### 314 314 Jaroměř-Heřmanice-Chvalkovice-Brzice-Hořičky

Jaroměř :25 in even hours (12:25, 14:25, 16:25, exact) and Hořičky :00 in odd hours (15:00, 17:00 exact; 13:00 goes to HARTMANN-RICO): every 120, 1 bus. Chvalkovice, HARTMANN-RICO is in the afternoon only on the 13:00 / 13:41: 314 HARTMANN every 480, 1 bus. M row 314 → 313 at Jaroměř (14:24 / 14:24) once.

- **314**, every 120, 1 bus, window 13:40-15:40
  - Jaroměř, Terminál HD → Hořičky, náměstí: ok; slots 14:25, real 14:25; exact / within 3 / all 3 / 3 / 5; 32 min; typed 84
  - Hořičky, náměstí → Jaroměř, Terminál HD: ok; slots 15:00, real 15:00; exact / within 3 / all 3 / 3 / 5; 38 min; typed 119
- **314 HARTMANN**, every 480, 1 bus, window 13:40-15:40
  - Hořičky, náměstí → Chvalkovice, HARTMANN-RICO: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 15 min; typed 239. Stands for the real 13:00
  - Chvalkovice, HARTMANN-RICO → Hořičky, náměstí: ok; slots 13:41, real 13:41; exact / within 3 / all 2 / 2 / 2; 18 min; typed 280

### 316 316 Jaroměř-Josefov-Jasenná-Šestajovice-Městec

One Transdev bus 12:00-19:31 between Jaroměř, Josefov, Jasenná and Nahořany, Městec: Městec :11 in odd hours, back from four different stops at 12:00, 14:45, 15:42, 18:15. As its real afternoon, one circuit every 480 with eight timed entries, all exact, and the three moves of the real bus without passengers (Na Obci → Jasenná, Terminál HD → pod náměstím, Jasenná → Jaroměř), 1 bus. Starý Ples and Josefov stops are only on 316.

- **316**, every 480, 1 bus, window 12:00-19:30
  - Jaroměř, pod náměstím → Nahořany, Městec: ok; slots 12:00, real 12:00; exact / within 3 / all 1 / 1 / 1; 49 min; typed 179
  - Nahořany, Městec → Jaroměř, Na Obci: ok; slots 13:11, real 13:11; exact / within 3 / all 1 / 1 / 2; 32 min; typed 250
  - Jaroměř, Na Obci → Jasenná, točna: not timed
  - Jasenná, točna → Nahořany, Městec: ok; slots 14:45, real 12:28 14:45; exact / within 3 / all 1 / 1 / 2; 21 min; typed 344
  - Nahořany, Městec → Jaroměř, Josefov, náměstí: ok; slots 15:11, real 15:11; exact / within 3 / all 1 / 1 / 1; 26 min; typed 370
  - Jaroměř, Josefov, náměstí → Nahořany, Městec: ok; slots 15:42, real 15:42; exact / within 3 / all 1 / 1 / 1; 28 min; typed 401
  - Nahořany, Městec → Jaroměř, Terminál HD: ok; slots 17:11, real 17:11; exact / within 3 / all 1 / 1 / 2; 28 min; typed 10
  - Jaroměř, Terminál HD → Jaroměř, pod náměstím: not timed
  - Jaroměř, pod náměstím → Nahořany, Městec: ok; slots 18:15, real 18:15; exact / within 3 / all 1 / 1 / 2; 35 min; typed 74
  - Nahořany, Městec → Jasenná, točna: ok; slots 19:11, real 19:11; exact / within 3 / all 1 / 1 / 2; 20 min; typed 130
  - Jasenná, točna → Jaroměř, pod náměstím: not timed

### 341 341 Červený Kostelec-Rtyně v Podkrkonoší-Červený Kostelec

Three loops a day from Červený Kostelec through Rtyně: 14:51, 16:55 from the railway station, 18:51 (all pass the railway station at :55). Rtyně, u kříže, Kampelička, Pančák and Bohdašín, odbočka are otherwise only on off-pattern 300 trips, so it is a line: every 120, read at the railway station (:55, all three exact), 1 bus.

- **341**, every 120, 1 bus, window 15:30-17:30
  - Červený Kostelec, autobusová stanice → Červený Kostelec, autobusová stanice: ok; slots 16:51, real 16:51; exact / within 3 / all 3 / 3 / 3; 26 min; typed 110

### 381 381 Pavlišov-aut.st.-Běloves-nemocnice-Branka-Bražec-aut.st.-Pavlišov

MHD Náchod 381: one bus all day on loops from Pavlišov through the bus station, Staré Město, Bražec and Babí, and to Skalka. Its afternoon 13:10-18:57 is one circuit every 360 (seven entries, exact), 1 bus. A second bus runs the 15:15 round Běloves (stops on 382) and the 15:40 round Staré Město (on the circuit); 12:55, 19:00 and later off the pattern. Step 4 FEWER on the bus station legs: the loops pass the bus station too, so those legs read every loop; the circuit is exact. M row 381 → "645121" is the old licence number of 381 itself.

- **MHD Náchod 381**, every 360, 1 bus, window 13:00-19:00
  - Náchod, Pavlišov, točna → Náchod, Pavlišov, točna: ok; slots 13:10, real 13:10; exact / within 3 / all 1 / 1 / 1; 62 min; typed 9
  - Náchod, Pavlišov, točna → Náchod, Pavlišov, točna: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 1; 67 min; typed 74
  - Náchod, Pavlišov, točna → Náchod, Staré Město, Skalka: ok; slots 15:25, real 15:25; exact / within 3 / all 1 / 1 / 3; 23 min; typed 144
  - Náchod, Staré Město, Skalka → Náchod, Pavlišov, točna: ok; slots 16:02, real 16:02; exact / within 3 / all 1 / 1 / 1; 22 min; typed 181
  - Náchod, Pavlišov, točna → Náchod, autobusová stanice: FEWER; slots 16:25, real 13:10 14:15 15:25 16:25 17:55; exact / within 3 / all 1 / 1 / 12; 42 min; typed 204
  - Náchod, autobusová stanice → Náchod, Pavlišov, točna: FEWER; slots 17:35, real 13:25 14:30 16:12 17:35 18:10; exact / within 3 / all 1 / 1 / 12; 12 min; typed 274
  - Náchod, Pavlišov, točna → Náchod, Pavlišov, točna: ok; slots 17:55, real 17:55; exact / within 3 / all 1 / 1 / 2; 62 min; typed 294

### 383 383 aut.st.-sídliště SUN-Skalka

MHD Náchod 383, bus station – sídliště SUN – Skalka, hourly in the day: bus station :50 7:50-13:50, Skalka :00 9:00-15:00, then the last bus 14:35. A day line (25 trips, the last back at 15:10): modelled at its daytime pattern every 60, window 12:30-14:30, 1 bus. In the line's computed model hour (13:50-15:50) the 14:50 slot is empty: the real last bus leaves 15 min earlier. Its stops are also on 381 and 308.

- **MHD Náchod 383**, every 60, 1 bus, window 12:30-14:30
  - Náchod, autobusová stanice → Náchod, Staré Město, Skalka: ok; slots 12:50 13:50, real 12:50 13:50; exact / within 3 / all 7 / 7 / 12; 8 min; typed 49
  - Náchod, Staré Město, Skalka → Náchod, autobusová stanice: ok; slots 13:00 14:00, real 13:00 14:00; exact / within 3 / all 8 / 8 / 13; 10 min; typed 59

### 000219 CHARKOV (UA)-PRAHA (CZ)

Coach Charkov – Praha (EASTTRANS and three Ukrainian/Polish partners; the export has four identical trips each way, one per operator, kept once). In Czechia Náchod – Jaroměř – Hradec Králové – Pardubice – Mladá Boleslav – Praha, Florenc: Praha 8:00, Náchod 13:40. Every 480 at the real times, 2 coaches (the two directions do not meet in one 8-hour round). In a 15:30-17:30 window its 16:00 slot is the 8-hour repeat of the 8:00 (Step 4 EMPTY there by design).

- **000219**, every 480, 2 buses, window 7:30-14:30
  - Praha, ÚAN Florenc → Náchod, autobusová stanice: ok; slots 8:00, real 8:00; exact / within 3 / all 1 / 1 / 1; 235 min; typed 419
  - Náchod, autobusová stanice → Praha, ÚAN Florenc: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 1; 240 min; typed 279

### 000303 KOLOMYIA (UA)-PLZEŇ (CZ)

Coach Kolomyja – Plzeň: in Czechia only Hradec Králové, Praha, Roztyly and Plzeň (Náchod is a customs point, not a stop). Plzeň 10:00, Hradec Králové 15:20. Every 480, 2 coaches. It has no stop in okres Náchod: a plan question for the coordinator.

- **000303**, every 480, 2 buses, window 9:30-16:30
  - Plzeň, CAN → Hradec Králové, Terminál HD: ok; slots 10:00, real 10:00; exact / within 3 / all 1 / 1 / 1; 290 min; typed 59
  - Hradec Králové, Terminál HD → Plzeň, CAN: ok; slots 15:20, real 15:20; exact / within 3 / all 1 / 1 / 1; 200 min; typed 379

### 000457 ČESKÝ KRUMLOV (CZ) -STEBNYK (UA)

Coach Český Krumlov – Stebnyk: in Czechia Český Krumlov – České Budějovice – Tábor – … – Hradec Králové (7 stops), Český Krumlov 8:15, Hradec Králové 23:35 (into Český Krumlov 5:00). No afternoon trip and no stop in okres Náchod: a plan question. Every 480 at the real times, 2 coaches; Step 4 EMPTY on the 8-hour repeats (the 23:35 is outside 5:00-23:00, so its leg counts no trip).

- **000457**, every 480, 2 buses, window 8:00-24:00
  - Český Krumlov, autobusové nádraží → Hradec Králové, Terminál HD: EMPTY; slots 8:15 16:15(-), real 8:15; exact / within 3 / all 1 / 1 / 1; 355 min; typed 434
  - Hradec Králové, Terminál HD → Český Krumlov, autobusové nádraží: EMPTY; slots 15:35(-) 23:35, real 23:35; exact / within 3 / all 0 / 0 / 0; 325 min; typed 394

## Found in the data

- Cross-border trips are cut to their stops in Czechia (CLO and ZOLL are customs points, not stops): the coaches 000219, 000303, 000457 (km order, times run on past midnight) and the regional buses to Kudowa-Zdrój, 382 (001382) and 352 (001352), which end at Běloves, Kaufland and Malá Čermná. 000303 and 000457 have no stop in okres Náchod.
- The coach licences publish one identical trip per operator or day of the week (000219 four each way, 000303 six, 000457 two); one is kept.
- 411 (642411 and 692411) is read from detour versions valid 13 Dec 2026 - 31 Aug 2027; 642306 from its regular version (its detour lasts only 13-31 Dec 2026).
- 306 is named "… – Hradec Králové", but on 15 Dec no trip runs beyond Jaroměř.
- The M row of 381 names 645121, the licence number 381 had until 12 Dec 2026.
- 662302, 662308, 662334 and 662337 each have two versions valid 13 Dec 2026 - 11 Dec 2027; they differ only in one late-evening trip (20:53 / 20:57, 22:30 / 22:25, 22:51 / 22:56), so the first (the shared rule) changes nothing.

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Plates: there is no vehicle source yet. Worth checking first: 361 + 363 at Police (whether 360 joins 363 instead), 364 + 366 at Meziměstí, 307 + 333 at Nové Město, and whether the 375 :05 buses go on as 305 at Náchod.
- Guaranteed connections and timed hubs; stands.
- The sheet page: 04_roster and 06_render were not run.

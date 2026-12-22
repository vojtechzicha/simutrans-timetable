# Method check, Olomoucko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. All 63 licences of `scope.json` (57 lines; 341, 345, 364, 370, 372 and 923 are each one line run by two operators under two licences) were read from the version valid on that day; none is a diversion, and the trip counts equal `scope.json`. Trips that run on the service day but on fewer than four of the workdays 14-18 Dec are left out by the reader (`day_specific.json`: 891348 trip 4 15:15, 891348 trip 6 15:23, Tuesdays and Thursdays only). Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00. Almost every line here runs at no repeating minute, so most Simutrans lines follow one bus through its real afternoon trips: one slot per leg, each at its real minute, and the leg reads the other buses' trips on the same pair of stops, which shows as FEWER. That is said once here, not under each line.

## Summary

- 57 lines: 50 on 95 Simutrans lines with 100 buses (307, 306 and 310 run on the lines of 302, 303 and 308; 378 as "374 + 378"); not modelled: 311, 324, 376 (no afternoon trip or one, every stop on other lines) and coach 332004 (no stop in okres Olomouc).
- 394 timed legs: 313 pass Step 4, 81 do not: FEWER on circuit legs (see above), and EMPTY on six legs whose slot stands for a real morning trip sixteen hours away (922, 341 Jívová, 346 Nelešovice, 373, and the two coach lines of 332001).
- Approximate: 305 only (every 240 at the real 14:25 and 16:05; the 18:35 and 11:55 are 10 minutes from the repeats). Every other typed departure is a real trip at its real minute, and no real trip is typed twice (each circuit leg names its trip; `config.json` legs carry it as `src`).
- Coverage: 598 stops served 13:00-19:00, 586 on a line here, 8 on the Bruntálsko sheet's lines (the 921 Rýmařov stops); exceptions: Kaplice, autobusové nádraží (Coach 332004 (Brno – Kaplice), not on this sheet.); Olšany u Prostějova, u parku (A second stop of Olšany on one afternoon trip (411, Olomouc 14:30, one way); Olšany u Prostějova, sokolovna is on 411.); Přáslavice, rozcestí (A roadside stop of Přáslavice on the short trips of 343 and 347 (12:55, 13:00, 13:52, 13:57); the other Přáslavice stops are on 343, 344, 345 and 347.); Svésedlice, rozcestí (A roadside stop of Svésedlice on one 347 trip (16:47); Svésedlice, obecní úřad is on 347.).
- Audits: branch_check: no leg read at a midpoint; path_check 3 slots whose trip leaves the modelled road (364 Uničov, named on the card); passing_check 2 EACH WAY, 10 ONE WAY, each explained under its line.
- The longest stop list of a Simutrans line has 155 entries (the limit is 255).
- One owner check: Olšany u Prostějova, u parku and the roadside stops Přáslavice, rozcestí and Svésedlice, rozcestí (the other stops of these villages are served).

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 302 + 307 | 480 | 1 | 1.25 | 6.5 (from 14:00) | 58 |
| 302 | 480 | 1 | 0.88 | 6.5 (from 14:00) | 55 |
| 302 + 307 Měrotín | 480 | 1 | 0.75 | 6.5 (from 14:00) | 38 |
| 302 Křelov | 360 | 1 | 0.67 | 6.5 (from 14:00) | 50 |
| 307 + 302 | 360 | 1 | 0.83 | 6.5 (from 14:00) | 57 |
| 303 | 480 | 1 | 0.75 | 3 (from 13:30) | 40 |
| 303 + 306 | 360 | 1 | 1.17 | 3 (from 13:30) | 35 |
| 304 | 360 | 1 | 0.33 | 2 (from 13:00) | 52 |
| 304 Červenka | 360 | 1 | 0.5 | 2 (from 13:00) | 63 |
| 305 | 240 | 1 | 0.5 | 1 (from 14:10) | 58 |
| 308 + 310 | 360 | 1 | 1.83 | 2.5 (from 13:10) | 20 |
| 309 | 240 | 1 | 0.5 | 2 (from 14:30) | 30 |
| 312 | 480 | 1 | 0.88 | 2 (from 13:00) | 36 |
| 313 | 480 | 1 | 1 | 2 (from 13:00) | 53 |
| 321 | 360 | 1 | 0.67 | 2.5 (from 13:00) | 65 |
| 321 Břevenec | 360 | 1 | 0.67 | 2.5 (from 13:00) | 44 |
| 323 | 480 | 1 | 0.75 | 3 (from 13:50) | 41 |
| 325 | 480 | 1 | 0.62 | 2.5 (from 14:00) | 43 |
| 325 Libina | 360 | 1 | 0.5 | 2.5 (from 14:00) | 50 |
| 325 Cásků | 360 | 1 | 0.83 | 2.5 (from 14:00) | 39 |
| 326 | 360 | 1 | 0.17 | 4 (from 13:00) | 53 |
| 326 Paseka | 480 | 1 | 0.62 | 4 (from 13:00) | 51 |
| 326 Újezd | 360 | 1 | 1 | 4 (from 13:00) | 62 |
| 327 | 480 | 1 | 0.38 | 0.5 (from 13:00) | 27 |
| 335 | 360 | 1 | 0.67 | 4 (from 13:20) | 21 |
| 335 průmyslová zóna | 480 | 1 | 0.5 | 4 (from 13:20) | 28 |
| 335 Červenka | 360 | 1 | 0.67 | 4 (from 13:20) | 40 |
| 335 Nasobůrky | 360 | 1 | 0.5 | 4 (from 13:20) | 25 |
| 335 Litovel | 480 | 1 | 0.38 | 4 (from 13:20) | 20 |
| 336 | 240 | 1 | 1.5 | 2 (from 13:00) | 10 |
| 922 | 480 | 1 | 0.38 | 0.5 (from 13:30) | 72 |
| 328 | 480 | 1 | 0.75 | 1.5 (from 13:30) | 49 |
| 329 | 480 | 1 | 0.5 | 2 (from 13:00) | 36 |
| 329 Novoveská | 360 | 1 | 0.5 | 2 (from 13:00) | 28 |
| 330 | 360 | 1 | 0.67 | 2 (from 13:50) | 30 |
| 331 | 480 | 2 | 0.5 | 4 (from 13:30) | 45 |
| 332 | 480 | 1 | 1 | 2 (from 13:50) | 37 |
| 333 | 360 | 1 | 0.83 | 3 (from 15:20) | 76 |
| 333 Domašov | 240 | 1 | 1.25 | 3 (from 15:20) | 42 |
| 334 | 360 | 1 | 2.5 | 3 (from 13:30) | 27 |
| 921 | 360 | 1 | 0.33 | 2.5 (from 13:00) | 103 |
| 921 Chabičov | 360 | 1 | 0.67 | 2.5 (from 13:00) | 20 |
| 923 | 360 | 1 | 0.33 | 1.5 (from 13:00) | 135 |
| 923 Moravský Beroun | 360 | 1 | 0.5 | 1.5 (from 13:00) | 30 |
| 340 | 480 | 1 | 0.75 | 4 (from 13:30) | 33 |
| 340 Dolany | 480 | 1 | 0.75 | 4 (from 13:30) | 35 |
| 340 Bělkovice | 360 | 1 | 0.67 | 4 (from 13:30) | 35 |
| 341 | 360 | 1 | 0.67 | 2.5 (from 14:30) | 43 |
| 341 Jívová | 480 | 1 | 0.38 | 2.5 (from 14:30) | 45 |
| 342 | 480 | 1 | 0.25 | 1.5 (from 13:00) | 68 |
| 343 | 360 | 1 | 0.67 | 5.5 (from 13:00) | 40 |
| 343 MORA | 360 | 1 | 0.67 | 5.5 (from 13:00) | 25 |
| 343 Domov důchodců | 240 | 1 | 1 | 5.5 (from 13:00) | 42 |
| 344 | 480 | 1 | 1 | 2.5 (from 13:00) | 58 |
| 345 | 480 | 1 | 0.5 | 3 (from 14:30) | 85 |
| 349 + 345 | 360 | 1 | 1 | 3 (from 14:30) | 55 |
| 345 Hranice | 480 | 1 | 0.25 | 3 (from 14:30) | 77 |
| 346 + 364 | 480 | 1 | 1 | 3.5 (from 14:00) | 43 |
| 346 | 360 | 1 | 0.83 | 3.5 (from 14:00) | 35 |
| 346 Nelešovice | 480 | 1 | 0.25 | 3.5 (from 14:00) | 30 |
| 347 | 480 | 1 | 1.25 | 3.5 (from 13:40) | 35 |
| 348 | 360 | 1 | 0.67 | 2.5 (from 13:00) | 18 |
| 348 Hlubočky | 360 | 1 | 0.5 | 2.5 (from 13:00) | 40 |
| 349 | 360 | 1 | 0.33 | 1.5 (from 13:00) | 25 |
| 350 | 360 | 1 | 1 | 1.5 (from 13:00) | 38 |
| 351 | 360 | 1 | 1 | 2 (from 13:50) | 37 |
| 364 + 346 | 480 | 1 | 0.75 | 8 (from 13:30) | 56 |
| 364 | 480 | 1 | 1 | 8 (from 13:30) | 55 |
| 364 Uničov | 480 | 3 | 1.25 | 8 (from 13:30) | 58 |
| 370 | 480 | 1 | 0.5 | 6 (from 13:30) | 51 |
| 370 Lutín | 480 | 1 | 0.75 | 6 (from 13:30) | 57 |
| 370 Slatinice | 480 | 1 | 0.75 | 6 (from 13:30) | 48 |
| 370 Neptun | 360 | 1 | 0.67 | 6 (from 13:30) | 50 |
| 370 Sigma | 360 | 1 | 0.67 | 6 (from 13:30) | 40 |
| 371 | 360 | 1 | 0.5 | 3 (from 13:30) | 45 |
| 371 Hněvotín | 360 | 1 | 0.33 | 3 (from 13:30) | 28 |
| 372 | 360 | 1 | 0.67 | 1.5 (from 13:00) | 22 |
| 373 | 480 | 1 | 0.25 | 0.5 (from 13:00) | 45 |
| 374 | 480 | 1 | 0.25 | 3 (from 13:00) | 65 |
| 374 Loučka | 480 | 1 | 0.5 | 3 (from 13:00) | 50 |
| 374 Senice | 360 | 1 | 0.67 | 3 (from 13:00) | 25 |
| 375 | 480 | 1 | 0.38 | 2 (from 13:30) | 73 |
| 375 Loučka | 240 | 1 | 0.5 | 2 (from 13:30) | 77 |
| 377 | 240 | 1 | 1 | 2.5 (from 14:50) | 53 |
| 374 + 378 | 480 | 1 | 0.38 | 1.5 (from 14:10) | 18 |
| 392 | 360 | 1 | 1 | 4 (from 13:20) | 45 |
| 392 Břuchotín | 480 | 1 | 1 | 4 (from 13:20) | 37 |
| 500 | 480 | 1 | 0.5 | 4.5 (from 14:20) | 58 |
| 500 Dub | 480 | 1 | 0.5 | 4.5 (from 14:20) | 65 |
| 500 Charváty | 480 | 1 | 0.25 | 4.5 (from 14:20) | 57 |
| 500 Kojetín | 240 | 1 | 0.5 | 4.5 (from 14:20) | 95 |
| 500 Tovačov | 360 | 1 | 0.33 | 4.5 (from 14:20) | 55 |
| 411 | 480 | 1 | 1.38 | 2 (from 14:10) | 45 |
| 332001 | 480 | 2 | 0.25 | 1 (from 13:40) | 255 |
| 332001 České Budějovice | 480 | 2 | 0.38 | 1 (from 13:40) | 290 |

## Buses that change line

Read at every terminus of the sheet's lines with every bus line of the national export that ends or starts there (`audit/interline.py` and its trip ends for 15 Dec): Navaznosti.txt rows (all versions of the sheet's licences; an "M" row says a trip "navazuje" on another, an "m" row that it waits, "vyčká", for another), arrivals of one line followed by departures of another at the same stop, and stops where one line only arrives and another only leaves. An "M" row is a through bus only where one trip ends at the stop and the other starts there within minutes; where both trips go on (or run opposite ways) it is a passenger connection, and an "m" row means two buses by definition. The national list had only 780401 <> 891370, a connection.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 346 <-> 364 | Olomouc, hlavní nádraží | M rows, 1-2 minutes, both ARRIVA: 346 412 arr 13:38 / 364 512 13:39; 364 505 arr 14:58 / 346 405 15:00; 364 515 arr 13:24 / 346 415 13:26; 346 414 arr 15:12 / 364 44 15:13; morning 501 / 401, 509 / 409, 523 / 423 (bus station). Both ways, twice each in the afternoon. | Yes: "346 + 364" (346 card) and "364 + 346" (364 card), one bus each. |
| 307 -> 302 | Litovel, rozcestí k cukrovaru | M row: 307 36 arr 13:25 / 302 51 13:25; 302 trips start at rozcestí k cukrovaru and Litovel; every afternoon 307 trip sits between 302 trips of one bus (12:16 / 12:20, 12:55 / 12:55, 14:15 / 14:15, 14:20 / 14:45, 15:15 / 15:25, 15:42 / 16:00). | Yes: in four of the six 302 circuits. |
| 308 -> 310 | Litovel, Palackého | M row: 308 8 arr 14:22 / 310 7 14:27. Once. | Yes, at no extra bus: "308 + 310". |
| 312 -> 312 | Litovel, Palackého | M row: 312 11 arr 14:22 / 312 13 14:22 (same line). | Yes: "312". |
| 349 -> 345 | Velký Újezd | M row: 349 15 arr 15:00 / 345 19 15:05, both ARRIVA. Once. | Yes: "349 + 345" (345 card, the longer part). |
| 374 -> 378 | Drahanovice, Na Nové | M row: 374 24 arr 12:37 / 378 6 12:37. Once (378 has no other afternoon round). | Yes: "374 + 378" (378 card, the longer part). |
| 303 -> 306 -> 303 | Bouzov | No row; 303 arr 14:03 / 306 14:05, 306 back 15:58 / 303 16:33; 306 has no other afternoon trip. | Folded (Step 8) at no extra bus: "303 + 306". |
| 500 -> 920501 | Tovačov | M row: 500 36 arr 18:00 / 920501 23 to Kojetín (Přerovsko, same operator). Once. 500 rows 7, 13, 15, 29, 34, 40 are waits for 780404 / 920501 (connections). | No: a sentence on 500 (single, across two sheets). Tell Přerovsko. |
| 891370 <-> 780401 | Slatinice, Větřák | M and m rows (6 / 4): 370 trips from Slatinice, lázně pass Větřák going to Olomouc, 780401 trips pass it going to Prostějov; both go on. FTL vs VOJTILA TRANS. | No: passenger connections. |
| 930204 / 930205 -> 321 | Oskava, horní závod | M rows (7 + 1): ARRIVA (Šumpersko) trips that go on to Šumperk; 321 is VOJTILA TRANS BUS. | No: connections. |
| 780404 -> 500, 854877 -> 921, 371 -> 780439, 305 -> 375, 340 / 342 / 330 at Dolany | Tovačov, Břidličná, Luběnice, Vilémov, Dolany | M / m rows between different operators or trips that both go on. | No: connections. |
| Hubs | Litovel, Uničov, Šternberk, Tršice, Lutín, Olomouc | Same-operator arrivals and departures within 25 min (Litovel 302 / 303 / 304 / 305 / 307, Uničov 321-336, Šternberk 328-333, Tršice 346 / 347 / 350 / 920510): no pair one to one at a constant wait, and an operator's many lines meet there within minutes. | No, beyond the rows above. |

## Line by line

### 302 Litovel-Olomouc

Read at Olomouc, autobusové nádraží / hlavní nádraží / tržnice and Litovel, autobusové nádraží / rozcestí k cukrovaru. About every 40 minutes, no repeating minute (Olomouc 12:00, 12:42, 13:10, 14:10, 14:40, 15:20, 15:40, 16:25, 17:10, 18:20; Litovel 12:50-19:20). The 7-of-8 hourly design (every 480, Olomouc :10, Litovel :20) failed Step 4 (EMPTY at 15:10 and 14:20, real 15:20 and 14:15) and the only passing candidates (every 90 with three slots at Olomouc, every 120 with three at Litovel) have different rates at the two ends. Two roads: the main one through Křelov and Příkazy and the fast one through Náměstí Hrdinů and tržnice (school-time trips 12:55-15:55). The 307 trips round Litovel are run by the same buses between Olomouc trips (Navaznosti M: 307 trip 36, Nové Zámky 13:20, runs on at rozcestí k cukrovaru as 302 trip 51 at 13:25; 302 trips start there). So 302 + 307 is five circuits, one per bus, read from the minutes, all real: 302 + 307 (11:35-19:07, Bílá Lhota and Nové Zámky as 307), 302 (12:45-19:10), 302 + 307 Měrotín (12:55-15:42), 302 Křelov (13:10-16:08), 307 + 302 (13:55-16:17). The bus that runs only the fast road (Litovel 13:35, 14:50; tržnice 14:15, 15:45) gets no line of its own: its stops are all on these circuits and on 364, 392 and 371 (Step 8). Each bus is a circuit of its real trips at their real minutes (Step 8: a one-bus sequence is a circuit on the shortest period that holds it; the period is the shortest of 120, 180, 240, 360 and 480 that also keeps the repeats out of 12:00-19:00, so no typed departure falls on an afternoon hour without its real trip). Off the pattern: Olomouc 12:00, 12:42, 15:40, 16:25, Litovel 19:20, the fast-road bus and the 307 Nové Zámky round 18:25 / 19:00 (buses that come from or go on to other work). Step 4 FEWER on the circuit legs is the reading of the other buses on the same pair of stops. Passing check ONE WAY at Skrbeň: those trips.

- **302 + 307**, every 480, 1 bus, window 11:35-19:35
  - Olomouc, autobusové nádraží → Litovel, autobusové nádraží: FEWER; slots 11:35; exact / within 3 / all 1 / 1 / 4; 41 min; typed 154; trip 302/84
  - Litovel, autobusové nádraží → Bílá Lhota, náměstí: ok; slots 12:20; exact / within 3 / all 1 / 1 / 4; 14 min; typed 199; trip 307/19
  - Bílá Lhota, náměstí → Litovel, autobusové nádraží: ok; slots 12:35; exact / within 3 / all 1 / 1 / 3; 20 min; typed 214; trip 307/24
  - Litovel, autobusové nádraží → Mladeč, Nové Zámky, křižovatka: ok; slots 13:10; exact / within 3 / all 1 / 1 / 2; 7 min; typed 249; trip 307/33
  - Mladeč, Nové Zámky, křižovatka → Litovel, rozcestí k cukrovaru: FEWER; slots 13:20; exact / within 3 / all 1 / 1 / 5; 5 min; typed 259; trip 307/36
  - Litovel, rozcestí k cukrovaru → Olomouc, autobusové nádraží: ok; slots 13:25; exact / within 3 / all 1 / 1 / 2; 58 min; typed 264; trip 302/51
  - Olomouc, autobusové nádraží → Litovel, autobusové nádraží: ok; slots 14:40; exact / within 3 / all 1 / 1 / 3; 50 min; typed 339; trip 302/52
  - Litovel, autobusové nádraží → Olomouc, autobusové nádraží: ok; slots 16:00; exact / within 3 / all 2 / 2 / 2; 48 min; typed 419; trip 302/63
  - Olomouc, autobusové nádraží → Litovel, autobusové nádraží: ok; slots 17:10; exact / within 3 / all 1 / 1 / 2; 50 min; typed 9; trip 302/66
  - Litovel, autobusové nádraží → Olomouc, autobusové nádraží: ok; slots 18:20; exact / within 3 / all 1 / 1 / 5; 47 min; typed 79; trip 302/71
- **302**, every 480, 1 bus, window 12:45-20:45
  - Litovel, rozcestí k cukrovaru → Olomouc, autobusové nádraží: ok; slots 12:45; exact / within 3 / all 1 / 1 / 3; 53 min; typed 224; trip 302/45
  - Olomouc, autobusové nádraží → Litovel, autobusové nádraží: ok; slots 14:10; exact / within 3 / all 1 / 1 / 4; 55 min; typed 309; trip 302/48
  - Litovel, autobusové nádraží → Olomouc, autobusové nádraží: ok; slots 15:05; exact / within 3 / all 1 / 1 / 6; 39 min; typed 364; trip 302/59
  - Olomouc, autobusové nádraží → Litovel, autobusové nádraží: FEWER; slots 15:55; exact / within 3 / all 1 / 1 / 6; 40 min; typed 414; trip 302/60
  - Litovel, autobusové nádraží → Olomouc, autobusové nádraží: ok; slots 17:10; exact / within 3 / all 1 / 1 / 2; 49 min; typed 9; trip 302/67
  - Olomouc, autobusové nádraží → Litovel, autobusové nádraží: ok; slots 18:20; exact / within 3 / all 1 / 1 / 3; 50 min; typed 79; trip 302/70
  - Litovel, autobusové nádraží → Litovel, rozcestí k cukrovaru: not timed (empty, no stops on the way)
- **302 + 307 Měrotín**, every 480, 1 bus, window 12:55-20:55
  - Litovel, autobusové nádraží → Olomouc, hlavní nádraží: FEWER; slots 12:55; exact / within 3 / all 1 / 1 / 24; 38 min; typed 234; trip 302/47
  - Olomouc, hlavní nádraží → Litovel, autobusové nádraží: FEWER; slots 13:43; exact / within 3 / all 1 / 1 / 27; 37 min; typed 282; trip 302/44
  - Litovel, autobusové nádraží → Měrotín, náves: ok; slots 14:45; exact / within 3 / all 1 / 2 / 3; 15 min; typed 344; trip 307/25
  - Měrotín, náves → Litovel, autobusové nádraží: ok; slots 15:00; exact / within 3 / all 1 / 1 / 5; 15 min; typed 359; trip 307/28
  - Litovel, autobusové nádraží → Mladeč, Nové Zámky, křižovatka: ok; slots 15:25; exact / within 3 / all 1 / 1 / 3; 7 min; typed 384; trip 307/27
  - Mladeč, Nové Zámky, křižovatka → Litovel, autobusové nádraží: ok; slots 15:35; exact / within 3 / all 1 / 1 / 4; 7 min; typed 394; trip 307/30
- **302 Křelov**, every 360, 1 bus, window 13:10-19:10
  - Olomouc, autobusové nádraží → Litovel, autobusové nádraží: ok; slots 13:10; exact / within 3 / all 1 / 1 / 2; 50 min; typed 9; trip 302/42
  - Litovel, autobusové nádraží → Olomouc, tržnice: FEWER; slots 14:05; exact / within 3 / all 1 / 1 / 12; 30 min; typed 64; trip 302/53
  - Olomouc, tržnice → Litovel, autobusové nádraží: FEWER; slots 14:45; exact / within 3 / all 1 / 1 / 12; 30 min; typed 104; trip 302/54
  - Litovel, autobusové nádraží → Olomouc, autobusové nádraží: ok; slots 15:20; exact / within 3 / all 1 / 1 / 1; 48 min; typed 139; trip 302/61
- **307 + 302**, every 360, 1 bus, window 13:55-19:55
  - Litovel, autobusové nádraží → Litovel, Chudobín, pošta: ok; slots 13:55; exact / within 3 / all 1 / 1 / 3; 8 min; typed 54; trip 307/23
  - Litovel, Chudobín, pošta → Litovel, autobusové nádraží: ok; slots 14:03; exact / within 3 / all 1 / 1 / 4; 12 min; typed 62; trip 307/26
  - Litovel, autobusové nádraží → Olomouc, autobusové nádraží: ok; slots 14:15; exact / within 3 / all 1 / 1 / 5; 48 min; typed 74; trip 302/55
  - Olomouc, autobusové nádraží → Litovel, rozcestí k cukrovaru: ok; slots 15:20; exact / within 3 / all 1 / 1 / 7; 57 min; typed 139; trip 302/56
  - Litovel, rozcestí k cukrovaru → Litovel, autobusové nádraží: not timed (empty, no stops on the way)

### 307 Litovel-Nové Zámky-Bílá Lhota

No bus of its own: every afternoon 307 trip but the 18:25 / 19:00 Nové Zámky round is a leg of a 302 circuit (Bílá Lhota 12:20 / 12:35, Nové Zámky 13:10 / 13:20, Chudobín 13:55 / 14:03, Měrotín 14:45 / 15:00, Nové Zámky 15:25 / 15:35). Nové Zámky, křižovatka has no other line and is on these legs.


### 303 Litovel-Bouzov

Litovel 13:30, 14:25, 15:25, 16:15, 17:20, 18:35; Bouzov 13:10, 15:20, 16:33, 17:20: out 6, back 4 (outstation: the first morning trips start at Bouzov, 4:35 and 5:35). Timed at the inbound rate, 4 out and 4 back: "303" one bus Bouzov 13:10, Litovel 14:25, Bouzov 15:20, Litovel 16:15, Bouzov 17:20, Litovel 18:35 (every 480, ends at Bouzov where it began); "303 + 306" one bus Litovel 13:30, the Bouzov village line 306 (14:05-15:58), Bouzov 16:33 back (every 360). 306 is folded in (Step 8): its afternoon trips start 2 minutes after the 303 arrives at Bouzov (14:03 / 14:05) and end before the 16:33; no timetable row says it is the same bus, so this is the fold of a sparse line into the line it belongs to, at no extra bus. Off the pattern: Litovel 15:25 and 17:20 (buses going home to Bouzov), Mladeč 13:55 / 14:08. Passing check ONE WAY at Sobáčov: those.

- **303**, every 480, 1 bus, window 13:10-21:10
  - Bouzov, náměstí → Litovel, autobusové nádraží: ok; slots 13:10; exact / within 3 / all 2 / 2 / 3; 40 min; typed 249; trip 303/20
  - Litovel, autobusové nádraží → Bouzov, náměstí: ok; slots 14:25; exact / within 3 / all 2 / 2 / 3; 40 min; typed 324; trip 303/13
  - Bouzov, náměstí → Litovel, autobusové nádraží: ok; slots 15:20; exact / within 3 / all 1 / 1 / 3; 30 min; typed 379; trip 303/26
  - Litovel, autobusové nádraží → Bouzov, náměstí: FEWER; slots 16:15; exact / within 3 / all 1 / 1 / 3; 32 min; typed 434; trip 303/17
  - Bouzov, náměstí → Litovel, autobusové nádraží: ok; slots 17:20; exact / within 3 / all 1 / 1 / 1; 30 min; typed 19; trip 303/30
  - Litovel, autobusové nádraží → Bouzov, náměstí: ok; slots 18:35; exact / within 3 / all 1 / 1 / 2; 33 min; typed 94; trip 303/23
- **303 + 306**, every 360, 1 bus, window 13:30-19:30
  - Litovel, autobusové nádraží → Bouzov, náměstí: ok; slots 13:30; exact / within 3 / all 1 / 1 / 1; 33 min; typed 29; trip 303/7
  - Bouzov, náměstí → Bouzov, Kadeřín, náves: ok; slots 14:05; exact / within 3 / all 1 / 1 / 2; 19 min; typed 64; trip 306/3
  - Bouzov, Kadeřín, náves → Bouzov, náměstí: ok; slots 14:25; exact / within 3 / all 1 / 1 / 2; 17 min; typed 84; trip 306/8
  - Bouzov, náměstí → Bouzov, náměstí: ok; slots 14:50; exact / within 3 / all 1 / 1 / 1; 21 min; typed 109; trip 306/5
  - Bouzov, náměstí → Bouzov, Kadeřín, náves: ok; slots 15:15; exact / within 3 / all 1 / 1 / 1; 20 min; typed 134; trip 306/7
  - Bouzov, Kadeřín, náves → Bouzov, náměstí: ok; slots 15:38; exact / within 3 / all 1 / 1 / 2; 20 min; typed 157; trip 306/10
  - Bouzov, náměstí → Litovel, autobusové nádraží: ok; slots 16:33; exact / within 3 / all 1 / 1 / 1; 35 min; typed 212; trip 303/28

### 306 Bouzov-Kadeřín

Bouzov village line (Kadeřín, Podolí, Obectov): afternoon 14:05-15:58, folded into "303 + 306" (see 303). Its village stops have no other line and are on those legs.


### 304 Červenka-Litovel-Luká-Konice

Červenka - Litovel - Luká - Hvozd - Konice, no repeating minute: Litovel 13:25, 15:25, 17:20, 18:35 and Červenka 14:14 to Konice; Konice 15:25, 16:40 back; Luká and Hvozd short trips. Back 2, out 5 from Litovel: buses stay at Konice (the morning trips start there). At the inbound rate: "304" Litovel 13:25 / Konice 15:25 and "304 Červenka" Červenka 14:14 / Konice 16:40, one bus each (every 360). Off the pattern: Litovel 15:25, 17:20, 18:35 (to Konice for the night), Luká 12:56, 14:13, Konice 12:30 to Hvozd. Passing check ONE WAY at Slavětín: those. The Hvozd and Haňovice stops differ by trip; every one is on the two typed roads.

- **304**, every 360, 1 bus, window 13:25-19:25
  - Litovel, autobusové nádraží → Konice, autobusová stanice: FEWER; slots 13:25; exact / within 3 / all 1 / 1 / 7; 50 min; typed 24; trip 304/17
  - Konice, autobusová stanice → Litovel, autobusové nádraží: ok; slots 15:25; exact / within 3 / all 1 / 1 / 2; 52 min; typed 144; trip 304/24
- **304 Červenka**, every 360, 1 bus, window 14:14-20:14
  - Červenka, železniční stanice → Konice, autobusová stanice: ok; slots 14:14; exact / within 3 / all 1 / 1 / 1; 63 min; typed 73; trip 304/19
  - Konice, autobusová stanice → Litovel, autobusové nádraží: ok; slots 16:40; exact / within 3 / all 1 / 1 / 3; 55 min; typed 219; trip 304/30
  - Litovel, autobusové nádraží → Červenka, železniční stanice: not timed (empty, no stops on the way)

### 305 Litovel-Bohuslavice-Konice

Four trips a day: Litovel 14:25 and 18:35, Konice 11:55 and 16:05, one bus. The real interval is about four hours: every 240 at the exact 14:25 and 16:05, the 18:35 and 11:55 are 10 minutes from the repeats (18:25, 12:05): approximate by 10 minutes. Every 120 would add trips that do not exist.

- **305**, every 240, 1 bus, window 15:30-17:30
  - Litovel, autobusové nádraží → Konice, autobusová stanice: ok; slots no slot; exact / within 3 / all 1 / 1 / 4; 58 min; typed 84
  - Konice, autobusová stanice → Litovel, autobusové nádraží: ok; slots 16:05; exact / within 3 / all 1 / 1 / 3; 55 min; typed 184

### 308 Litovel-Březové-Střeň

School trips round Litovel (škola - Březové - Palackého) and Střeň - Náklo. Navaznosti M: 308 trip 8 (Březové 14:15 to Palackého 14:22) runs on as 310 trip 7 (Palackého 14:27 to Pňovice and Střeň). One bus runs them all: "308 + 310", every 360, all real (13:50-16:18).

- **308 + 310**, every 360, 1 bus, window 13:50-19:50
  - Litovel, škola → Litovel, Březové, náves: ok; slots 13:50; exact / within 3 / all 1 / 1 / 1; 20 min; typed 49; trip 308/9
  - Litovel, Březové, náves → Litovel, Palackého: ok; slots 14:15; exact / within 3 / all 1 / 1 / 1; 7 min; typed 74; trip 308/8
  - Litovel, Palackého → Pňovice, obecní úřad: ok; slots 14:27; exact / within 3 / all 1 / 1 / 1; 15 min; typed 86; trip 310/7
  - Pňovice, obecní úřad → Střeň, obchod: ok; slots 14:42; exact / within 3 / all 1 / 1 / 2; 6 min; typed 101; trip 310/9
  - Střeň, obchod → Náklo, rozcestí: ok; slots 14:50; exact / within 3 / all 1 / 1 / 2; 8 min; typed 109; trip 308/12
  - Náklo, rozcestí → Střeň, obchod: ok; slots 14:59; exact / within 3 / all 1 / 1 / 1; 6 min; typed 118; trip 308/11
  - Střeň, obchod → Litovel, autobusové nádraží: ok; slots 15:06; exact / within 3 / all 1 / 1 / 1; 19 min; typed 125; trip 308/14
  - Litovel, autobusové nádraží → Litovel, škola: not timed (empty, no stops on the way)
  - Litovel, škola → Litovel, Březové, náves: ok; slots 15:50; exact / within 3 / all 1 / 1 / 1; 20 min; typed 169; trip 308/17
  - Litovel, Březové, náves → Litovel, Palackého: ok; slots 16:11; exact / within 3 / all 1 / 1 / 1; 7 min; typed 190; trip 308/16
  - Litovel, Palackého → Litovel, škola: not timed (empty, no stops on the way)

### 310 Litovel-Pňovice-Náklo

Litovel - Pňovice - Střeň - Náklo / Uničov: 13:20 / 13:55 (Náklo) and 14:05 / 14:30 / 14:50 (Uničov - Pňovice - Litovel) off the pattern; the 14:27 Palackého - Pňovice - Střeň is in "308 + 310". Every 310 stop is on 308 + 310, 313 or 335 (Step 8: listed).


### 309 Litovel-Luká-Bohuslavice

Litovel 15:35 (to Bohuslavice, on to Luká 16:12) and 15:45 (through Javoříčko and Veselíčko to Luká, back 16:25). Javoříčko, Veselíčko, Střemeníčko and Březina have no other line: "309" one bus 15:45 / 16:25 (every 240). The 15:35 is off the pattern; Bohuslavice and Polomí are on 305 and 373.

- **309**, every 240, 1 bus, window 15:45-19:45
  - Litovel, autobusové nádraží → Luká, náměstí: ok; slots 15:45; exact / within 3 / all 1 / 1 / 3; 30 min; typed 164; trip 309/7
  - Luká, náměstí → Litovel, autobusové nádraží: ok; slots 16:25; exact / within 3 / all 1 / 1 / 2; 30 min; typed 204; trip 309/10

### 311 Litovel-Slatinice

One afternoon trip (Litovel 14:25 to Slatinice); every stop is on 305, 374 and 370 (coverage check): listed, not modelled (Step 8).


### 312 Litovel-Medlov-Uničov

Litovel - Medlov - Uničov. Navaznosti M: 312 trip 11 (Litovel, škola 14:15 to Palackého 14:22) runs on as 312 trip 13 to Medlov, Králová. One bus: Palackého 12:30 to Uničov, 13:10 back, škola 14:15, Medlov 14:22, back 14:58 (every 480, all real).

- **312**, every 480, 1 bus, window 12:30-20:30
  - Litovel, Palackého → Uničov, autobusová stanice: ok; slots 12:30; exact / within 3 / all 1 / 1 / 2; 36 min; typed 209; trip 312/7
  - Uničov, autobusová stanice → Litovel, Palackého: ok; slots 13:10; exact / within 3 / all 1 / 1 / 2; 30 min; typed 249; trip 312/10
  - Litovel, Palackého → Litovel, škola: not timed (empty, no stops on the way)
  - Litovel, škola → Litovel, Palackého: ok; slots 14:15; exact / within 3 / all 1 / 1 / 1; 7 min; typed 314; trip 312/11
  - Litovel, Palackého → Medlov, Králová, náves: ok; slots 14:22; exact / within 3 / all 1 / 1 / 2; 35 min; typed 321; trip 312/13
  - Medlov, Králová, náves → Litovel, autobusové nádraží: ok; slots 14:58; exact / within 3 / all 1 / 1 / 4; 16 min; typed 357; trip 312/14
  - Litovel, autobusové nádraží → Litovel, Palackého: not timed (empty, no stops on the way)

### 313 Litovel-Pňovice-Šternberk

Šternberk - Hnojice - Pňovice - Litovel, one bus all afternoon at no fixed minute (Šternberk 12:10, 14:40, 16:28; Litovel 13:10, 15:35, 17:20; Hnojice round 14:02 / 14:23). Every 120 would be 10-15 minutes off four of seven. "313" every 480 with the real sequence 12:10-18:04. The 18:16 is off the pattern.

- **313**, every 480, 1 bus, window 12:10-20:10
  - Šternberk, Dvorská → Litovel, autobusové nádraží: FEWER; slots 12:10; exact / within 3 / all 1 / 1 / 6; 48 min; typed 189; trip 313/6
  - Litovel, autobusové nádraží → Šternberk, Dvorská: FEWER; slots 13:10; exact / within 3 / all 1 / 1 / 5; 41 min; typed 249; trip 313/11
  - Šternberk, Dvorská → Hnojice, náměstí: FEWER; slots 14:02; exact / within 3 / all 1 / 1 / 7; 19 min; typed 301; trip 313/8
  - Hnojice, náměstí → Šternberk, Dvorská: FEWER; slots 14:23; exact / within 3 / all 1 / 1 / 7; 12 min; typed 322; trip 313/13
  - Šternberk, Dvorská → Litovel, Palackého: ok; slots 14:40; exact / within 3 / all 1 / 1 / 2; 53 min; typed 339; trip 313/10
  - Litovel, Palackého → Šternberk, Dvorská: ok; slots 15:35; exact / within 3 / all 1 / 1 / 2; 49 min; typed 394; trip 313/15
  - Šternberk, Dvorská → Litovel, Palackého: ok; slots 16:28; exact / within 3 / all 1 / 1 / 1; 44 min; typed 447; trip 313/14
  - Litovel, Palackého → Šternberk, Dvorská: ok; slots 17:20; exact / within 3 / all 1 / 1 / 1; 44 min; typed 19; trip 313/17

### 321 Uničov-Šumvald-Oskava,Bedřichov

Uničov - Šumvald - Oskava - Bedřichov at no fixed minute, three buses. "321" one bus: Břevenec round 13:50 / 14:15 to UNEX, on at 14:45 to Bedřichov, 16:00 back (every 360); "321 Břevenec": Uničov 13:05 to Bedřichov, 14:05 back, Břevenec 15:25 / 15:55 (every 360). Off the pattern: 12:33 from Bedřichov, 16:18 to Bedřichov, the 17:40 / 18:15 horní závod round (no way back in the timetable for those buses). Navaznosti M from 930204 / 930205 (ARRIVA, Šumpersko) at Oskava, horní závod are passenger connections (another operator, both buses go on).

- **321**, every 360, 1 bus, window 13:50-19:50
  - Uničov, autobusová stanice → Šumvald, Břevenec, křižovatka: ok; slots 13:50; exact / within 3 / all 2 / 2 / 7; 22 min; typed 49; trip 321/37
  - Šumvald, Břevenec, křižovatka → Uničov, UNEX: ok; slots 14:15; exact / within 3 / all 1 / 1 / 3; 30 min; typed 74; trip 321/38
  - Uničov, UNEX → Oskava, Bedřichov, konečná: ok; slots 14:45; exact / within 3 / all 1 / 1 / 3; 65 min; typed 104; trip 321/21
  - Oskava, Bedřichov, konečná → Uničov, autobusová stanice: ok; slots 16:00; exact / within 3 / all 1 / 1 / 2; 40 min; typed 179; trip 321/24
- **321 Břevenec**, every 360, 1 bus, window 13:05-19:05
  - Uničov, autobusová stanice → Oskava, Bedřichov, konečná: FEWER; slots 13:05; exact / within 3 / all 1 / 1 / 6; 44 min; typed 4; trip 321/15
  - Oskava, Bedřichov, konečná → Uničov, autobusová stanice: ok; slots 14:05; exact / within 3 / all 1 / 1 / 4; 40 min; typed 64; trip 321/18
  - Uničov, autobusová stanice → Šumvald, Břevenec, křižovatka: FEWER; slots 15:25; exact / within 3 / all 1 / 1 / 6; 24 min; typed 144; trip 321/23
  - Šumvald, Břevenec, křižovatka → Uničov, autobusová stanice: FEWER; slots 15:55; exact / within 3 / all 1 / 1 / 12; 20 min; typed 174; trip 321/22

### 323 Uničov-Úsov

Uničov - Medlov - Úsov, short trips to Medlov, Králová and Zadní Újezd. One bus at its real minutes (12:15-17:19, every 480): Úsov twice and Medlov, Králová. Off the pattern: 13:50 / 14:10 Králová, 15:28 / 15:45 Zadní Újezd, the evening 17:17 / 17:53 / 18:26. Passing check ONE WAY at the railway station: those.

- **323**, every 480, 1 bus, window 12:15-20:15
  - Uničov, autobusová stanice → Úsov, náměstí: FEWER; slots 12:15; exact / within 3 / all 1 / 1 / 6; 35 min; typed 194; trip 323/9
  - Úsov, náměstí → Uničov, UNEX: ok; slots 12:55; exact / within 3 / all 1 / 1 / 2; 35 min; typed 234; trip 323/16
  - Uničov, UNEX → Úsov, náměstí: ok; slots 14:45; exact / within 3 / all 1 / 1 / 3; 41 min; typed 344; trip 323/13
  - Úsov, náměstí → Uničov, železniční stanice: ok; slots 15:35; exact / within 3 / all 1 / 1 / 3; 30 min; typed 394; trip 323/22
  - Uničov, železniční stanice → Medlov, Králová, náves: FEWER; slots 16:27; exact / within 3 / all 1 / 1 / 5; 29 min; typed 446; trip 323/17
  - Medlov, Králová, náves → Uničov, autobusová stanice: FEWER; slots 17:00; exact / within 3 / all 1 / 1 / 9; 19 min; typed 479; trip 323/24

### 325 Uničov-Troubelice-Libina

Uničov - Troubelice - Nová Hradečná - Libina, three buses at no fixed minute; each bus is a circuit at its real minutes: "325" (TESCO 12:52, Libina 14:20, Uničov 16:25 to u Cásků, back 16:50), "325 Libina" (UNEX 14:45, Libina 15:50), "325 Cásků" (Uničov 14:00 / 15:10 u Cásků, Uničov 17:10 to Libina, 17:50 to TESCO). Off the pattern: Libina 12:40, Uničov 19:15.

- **325**, every 480, 1 bus, window 12:52-20:52
  - Uničov, TESCO → Libina, náměstí 1. máje: ok; slots 12:52; exact / within 3 / all 1 / 1 / 2; 43 min; typed 231; trip 325/9
  - Libina, náměstí 1. máje → Uničov, autobusová stanice: ok; slots 14:20; exact / within 3 / all 1 / 1 / 5; 40 min; typed 319; trip 325/14
  - Uničov, autobusová stanice → Libina, u Cásků: ok; slots 16:25; exact / within 3 / all 1 / 1 / 3; 24 min; typed 444; trip 325/15
  - Libina, u Cásků → Uničov, autobusová stanice: FEWER; slots 16:50; exact / within 3 / all 1 / 1 / 5; 20 min; typed 469; trip 325/20
  - Uničov, autobusová stanice → Uničov, TESCO: not timed (empty, no stops on the way)
- **325 Libina**, every 360, 1 bus, window 14:45-20:45
  - Uničov, UNEX → Libina, náměstí 1. máje: ok; slots 14:45; exact / within 3 / all 1 / 1 / 3; 50 min; typed 104; trip 325/13
  - Libina, náměstí 1. máje → Uničov, autobusová stanice: ok; slots 15:50; exact / within 3 / all 1 / 1 / 3; 35 min; typed 169; trip 325/18
  - Uničov, autobusová stanice → Uničov, UNEX: not timed (empty, no stops on the way)
- **325 Cásků**, every 360, 1 bus, window 14:00-20:00
  - Uničov, autobusová stanice → Libina, u Cásků: FEWER; slots 14:00; exact / within 3 / all 1 / 1 / 7; 29 min; typed 59; trip 325/11
  - Libina, u Cásků → Uničov, autobusová stanice: ok; slots 15:10; exact / within 3 / all 1 / 1 / 5; 30 min; typed 129; trip 325/16
  - Uničov, autobusová stanice → Libina, náměstí 1. máje: FEWER; slots 17:10; exact / within 3 / all 1 / 1 / 8; 39 min; typed 249; trip 325/17
  - Libina, náměstí 1. máje → Uničov, TESCO: ok; slots 17:50; exact / within 3 / all 1 / 1 / 1; 34 min; typed 289; trip 325/22
  - Uničov, TESCO → Uničov, autobusová stanice: not timed (empty, no stops on the way)

### 326 Uničov-Dlouhá Loučka-Paseka-Uničov

Uničov - Dlouhá Loučka - Paseka - Újezd with loops through Plinkout and Valšův Důl, at no fixed minute. Three circuits at their real minutes: "326" the 14:50 round Uničov - Paseka - Újezd - Uničov; "326 Paseka" Uničov 12:50 / Paseka 13:30, Uničov 14:43 to Plinkout and Dlouhá Loučka, radnice; "326 Újezd" UNEX 14:22 to Paseka, 15:12 back, 16:05 to Újezd, 17:10 back, 18:40 round. Off the pattern: the 13:05 / 13:34 Plinkout round, 14:08 from Újezd, 13:47 UNEX round, 16:40 to Paseka, 12:20 town trip; their stops are on these circuits.

- **326**, every 360, 1 bus, window 14:50-20:50
  - Uničov, autobusová stanice → Uničov, autobusová stanice: ok; slots 14:50; exact / within 3 / all 1 / 1 / 3; 53 min; typed 109; trip 326/23
- **326 Paseka**, every 480, 1 bus, window 12:50-20:50
  - Uničov, autobusová stanice → Paseka, horní konec: FEWER; slots 12:50; exact / within 3 / all 1 / 1 / 4; 37 min; typed 229; trip 326/15
  - Paseka, horní konec → Uničov, autobusová stanice: ok; slots 13:30; exact / within 3 / all 1 / 1 / 2; 30 min; typed 269; trip 326/22
  - Uničov, autobusová stanice → Dlouhá Loučka, Plinkout, Jednota: FEWER; slots 14:43; exact / within 3 / all 1 / 1 / 5; 51 min; typed 342; trip 326/80
  - Dlouhá Loučka, Plinkout, Jednota → Dlouhá Loučka, radnice: FEWER; slots 15:35; exact / within 3 / all 1 / 1 / 5; 7 min; typed 394; trip 326/32
  - Dlouhá Loučka, radnice → Uničov, autobusová stanice: not timed (empty, no stops on the way)
- **326 Újezd**, every 360, 1 bus, window 14:22-20:22
  - Uničov, UNEX → Paseka, horní konec: ok; slots 14:22; exact / within 3 / all 1 / 1 / 4; 50 min; typed 81; trip 326/19
  - Paseka, horní konec → Uničov, autobusová stanice: ok; slots 15:12; exact / within 3 / all 1 / 1 / 1; 25 min; typed 131; trip 326/28
  - Uničov, autobusová stanice → Újezd, restaurace Jednota: FEWER; slots 16:05; exact / within 3 / all 1 / 1 / 10; 62 min; typed 184; trip 326/27
  - Újezd, restaurace Jednota → Uničov, autobusová stanice: FEWER; slots 17:10; exact / within 3 / all 1 / 1 / 7; 35 min; typed 249; trip 326/34
  - Uničov, autobusová stanice → Uničov, autobusová stanice: ok; slots 18:40; exact / within 3 / all 1 / 1 / 3; 42 min; typed 339; trip 326/31
  - Uničov, autobusová stanice → Uničov, UNEX: not timed (empty, no stops on the way)

### 327 Uničov-Troubelice-Lipinka

One afternoon round to Troubelice, Pískov (12:40 / 13:07); Pískov and Troubelice, sídliště and u Krškových have no other line: "327" every 480 at the real minutes.

- **327**, every 480, 1 bus, window 12:40-20:40
  - Uničov, TESCO → Troubelice, Pískov, náves: ok; slots 12:40; exact / within 3 / all 1 / 1 / 1; 27 min; typed 219; trip 327/5
  - Troubelice, Pískov, náves → Uničov, autobusová stanice: ok; slots 13:07; exact / within 3 / all 1 / 1 / 3; 19 min; typed 246; trip 327/6
  - Uničov, autobusová stanice → Uničov, TESCO: not timed (empty, no stops on the way)

### 335 Litovel-Uničov

Litovel - Červenka - Uničov with shift trips to the Nasobůrky industrial zone, no fixed minute (from Uničov 12:30-18:27, nine; from Litovel 12:55-18:55, ten). Five circuits at real minutes: "335" (Palackého 14:08, Uničov 15:45, Palackého 17:14), "335 průmyslová zóna" (Uničov 12:30, Litovel 12:55, Uničov 13:25 to the zone, 14:15 back), "335 Červenka" (railway station 13:45 to the zone, 15:10 back, Uničov 16:28), "335 Nasobůrky" (17:40 / 18:07 shift trip), "335 Litovel" (18:27 / 18:55). Off the pattern: Uničov 14:25 (Šumperská) and 14:35 (UNEX), Litovel 13:30, 15:35, 16:44: single trips of buses that come from or go on to other work. Passing check ONE WAY at Červenka: those.

- **335**, every 360, 1 bus, window 14:08-20:08
  - Litovel, Palackého → Uničov, autobusová stanice: FEWER; slots 14:08; exact / within 3 / all 1 / 1 / 5; 16 min; typed 67; trip 335/17
  - Uničov, autobusová stanice → Litovel, Palackého: ok; slots 15:45; exact / within 3 / all 1 / 1 / 6; 19 min; typed 164; trip 335/32
  - Litovel, Palackého → Uničov, autobusová stanice: ok; slots 17:14; exact / within 3 / all 1 / 2 / 7; 21 min; typed 253; trip 335/27
  - Uničov, autobusová stanice → Litovel, Palackého: not timed (empty, no stops on the way)
- **335 průmyslová zóna**, every 480, 1 bus, window 12:30-20:30
  - Uničov, autobusová stanice → Litovel, autobusové nádraží: FEWER; slots 12:30; exact / within 3 / all 1 / 1 / 16; 17 min; typed 209; trip 335/38
  - Litovel, autobusové nádraží → Uničov, autobusová stanice: FEWER; slots 12:55; exact / within 3 / all 1 / 1 / 12; 18 min; typed 234; trip 335/37
  - Uničov, autobusová stanice → Litovel, Nasobůrky, průmyslová zóna: FEWER; slots 13:25; exact / within 3 / all 2 / 2 / 6; 24 min; typed 264; trip 335/22
  - Litovel, Nasobůrky, průmyslová zóna → Uničov, autobusová stanice: ok; slots 14:15; exact / within 3 / all 1 / 1 / 3; 28 min; typed 314; trip 335/21
- **335 Červenka**, every 360, 1 bus, window 13:45-19:45
  - Uničov, železniční stanice → Litovel, Nasobůrky, průmyslová zóna: ok; slots 13:45; exact / within 3 / all 1 / 1 / 1; 26 min; typed 44; trip 335/24
  - Litovel, Nasobůrky, průmyslová zóna → Uničov, autobusová stanice: ok; slots 15:10; exact / within 3 / all 1 / 1 / 2; 25 min; typed 129; trip 335/23
  - Uničov, autobusová stanice → Litovel, Palackého: ok; slots 16:28; exact / within 3 / all 1 / 1 / 6; 40 min; typed 207; trip 335/52
  - Litovel, Palackého → Uničov, železniční stanice: not timed (empty, no stops on the way)
- **335 Nasobůrky**, every 360, 1 bus, window 17:40-23:40
  - Uničov, železniční stanice → Litovel, Nasobůrky, průmyslová zóna: ok; slots 17:40; exact / within 3 / all 1 / 1 / 1; 25 min; typed 279; trip 335/34
  - Litovel, Nasobůrky, průmyslová zóna → Uničov, autobusová stanice: ok; slots 18:07; exact / within 3 / all 1 / 2 / 2; 24 min; typed 306; trip 335/29
  - Uničov, autobusová stanice → Uničov, železniční stanice: not timed (empty, no stops on the way)
- **335 Litovel**, every 480, 1 bus, window 18:27-2:27
  - Uničov, železniční stanice → Litovel, autobusové nádraží: ok; slots 18:27; exact / within 3 / all 1 / 1 / 5; 20 min; typed 86; trip 335/40
  - Litovel, autobusové nádraží → Uničov, autobusová stanice: ok; slots 18:55; exact / within 3 / all 2 / 2 / 6; 18 min; typed 114; trip 335/33
  - Uničov, autobusová stanice → Uničov, železniční stanice: not timed (empty, no stops on the way)

### 336 Uničov-Benkov-Dětřichov-Uničov

Uničov town round, railway station - bus station - Dukelská - sídliště Pionýrů: one bus in the late afternoon (15:25, 15:35, 16:23, 16:34, 17:33), turns of 0-1 minute as in the timetable. "336" every 240 with those five trips. An hourly line (:25 / :35) had an empty 17:25 slot (real 17:33). Earlier one-way trips (12:02, 13:02, 13:22, 13:50, 14:10) off the pattern; their town stops are on 325, 326, 335 and 336.

- **336**, every 240, 1 bus, window 15:25-19:25
  - Uničov, železniční stanice → Uničov, sídliště Pionýrů: ok; slots 15:25; exact / within 3 / all 1 / 1 / 1; 10 min; typed 144; trip 336/22
  - Uničov, sídliště Pionýrů → Uničov, železniční stanice: ok; slots 15:35; exact / within 3 / all 1 / 1 / 4; 8 min; typed 154; trip 336/25
  - Uničov, železniční stanice → Uničov, sídliště Pionýrů: ok; slots 16:23; exact / within 3 / all 1 / 1 / 1; 10 min; typed 202; trip 336/26
  - Uničov, sídliště Pionýrů → Uničov, železniční stanice: ok; slots 16:34; exact / within 3 / all 1 / 1 / 7; 8 min; typed 213; trip 336/27
  - Uničov, železniční stanice → Uničov, sídliště Pionýrů: ok; slots 17:33; exact / within 3 / all 1 / 1 / 1; 10 min; typed 32; trip 336/30
  - Uničov, sídliště Pionýrů → Uničov, železniční stanice: not timed (empty, no stops on the way)

### 922 Uničov-Horní Město-Rýmařov

Two trips a day: Uničov 4:30 to Rýmařov, Rýmařov 15:20 to Uničov; Horní Město, Tvrdkov and Dlouhá Loučka, Křivá have no other line. Every 480 keeps both exact (4:30 + 960 = 20:30): Step 4 shows the 20:30 slot EMPTY by construction, it stands for the real 4:30. One bus.

- **922**, every 480, 1 bus, window 15:20-23:20
  - Rýmařov, autobusová stanice → Uničov, autobusová stanice: ok; slots 15:20; exact / within 3 / all 1 / 1 / 1; 60 min; typed 379
  - Uničov, autobusová stanice → Rýmařov, RD dopravní závod: EMPTY; slots 20:30(-); exact / within 3 / all 0 / 0 / 0; 72 min; typed 209
  - Rýmařov, RD dopravní závod → Rýmařov, autobusová stanice: not timed (empty, no stops on the way)

### 324 Uničov-Řídeč-Šternberk

Three morning trips (6:00-7:44), no afternoon service; its stops are on 326 and 332. Listed, not modelled (Step 8).


### 328 Šternberk-Jívová-Domašov nad Bystřicí

One bus all day at no fixed minute. "328" every 480 with its real sequence 11:55-17:15 (Domašov, Jívová, Hraničné Petrovice). The 17:30 to Jívová is off the pattern.

- **328**, every 480, 1 bus, window 11:55-19:55
  - Šternberk, Dvorská → Domašov nad Bystřicí, železniční stanice: ok; slots 11:55; exact / within 3 / all 1 / 1 / 1; 49 min; typed 174; trip 328/9
  - Domašov nad Bystřicí, železniční stanice → Šternberk, autobusová stanice: ok; slots 12:52; exact / within 3 / all 1 / 1 / 2; 39 min; typed 231; trip 328/14
  - Šternberk, autobusová stanice → Jívová, náměstí: FEWER; slots 14:05; exact / within 3 / all 1 / 1 / 5; 40 min; typed 304; trip 328/13
  - Jívová, náměstí → Šternberk, Dvorská: ok; slots 14:45; exact / within 3 / all 1 / 1 / 4; 29 min; typed 344; trip 328/18
  - Šternberk, Dvorská → Hraničné Petrovice, restaurace: ok; slots 15:25; exact / within 3 / all 1 / 1 / 2; 45 min; typed 384; trip 328/15
  - Hraničné Petrovice, restaurace → Šternberk, Dvorská: ok; slots 16:35; exact / within 3 / all 1 / 1 / 2; 40 min; typed 454; trip 328/20

### 329 Šternberk-Štěpánov,Moravská Huzová,Benátky

Šternberk - Štěpánov - Moravská Huzová. "329" one bus 12:45 / 13:25 / 14:50 / 15:30 to Benátky and back; "329 Novoveská" 13:50 to Novoveská, 14:20 back. Off the pattern: 12:15 from Novoveská, 17:25 / 17:35. Their stops are on 364.

- **329**, every 480, 1 bus, window 12:45-20:45
  - Šternberk, Dvorská → Štěpánov, Moravská Huzová, Benátky: ok; slots 12:45; exact / within 3 / all 1 / 1 / 1; 35 min; typed 224; trip 329/7
  - Štěpánov, Moravská Huzová, Benátky → Šternberk, Dvorská: ok; slots 13:25; exact / within 3 / all 1 / 1 / 1; 36 min; typed 264; trip 329/8
  - Šternberk, Dvorská → Štěpánov, Moravská Huzová, Benátky: ok; slots 14:50; exact / within 3 / all 1 / 1 / 3; 35 min; typed 349; trip 329/11
  - Štěpánov, Moravská Huzová, Benátky → Šternberk, Dvorská: ok; slots 15:30; exact / within 3 / all 1 / 1 / 2; 30 min; typed 389; trip 329/12
- **329 Novoveská**, every 360, 1 bus, window 13:50-19:50
  - Šternberk, Dvorská → Štěpánov, Novoveská: ok; slots 13:50; exact / within 3 / all 1 / 1 / 3; 28 min; typed 49; trip 329/9
  - Štěpánov, Novoveská → Šternberk, autobusová stanice: ok; slots 14:20; exact / within 3 / all 1 / 1 / 2; 25 min; typed 79; trip 329/10
  - Šternberk, autobusová stanice → Šternberk, Dvorská: not timed (empty, no stops on the way)

### 330 Šternberk-Bělkovice-Lašťany-Samotíšky

One bus, Šternberk 13:50 / 15:05, Samotíšky 14:32 / 15:40: "330" every 360 at the real minutes. (Navaznosti M 891340 trip 359 to 330 trip 6 at Dolany is a passenger connection: 330 trip 6 starts at Samotíšky before the 340 arrives.)

- **330**, every 360, 1 bus, window 13:50-19:50
  - Šternberk, Dvorská → Samotíšky, škola: ok; slots 13:50; exact / within 3 / all 1 / 1 / 2; 30 min; typed 49; trip 330/5
  - Samotíšky, škola → Šternberk, Dvorská: ok; slots 14:32; exact / within 3 / all 1 / 1 / 2; 28 min; typed 91; trip 330/6
  - Šternberk, Dvorská → Samotíšky, škola: ok; slots 15:05; exact / within 3 / all 1 / 1 / 1; 30 min; typed 124; trip 330/7
  - Samotíšky, škola → Šternberk, Dvorská: ok; slots 15:40; exact / within 3 / all 1 / 1 / 2; 30 min; typed 159; trip 330/8

### 331 Šternberk-Horní Loděnice-Moravský Beroun

Šternberk - Dalov - Horní Loděnice - Moravský Beroun: out 13:00, 14:15, 15:25; back 15:00, 16:13. At the inbound rate: every 480 with two slots each way at the real minutes, 2 buses. Off the pattern: the 15:25 (stays at Moravský Beroun), 17:15 to Horní Loděnice, and the town trips between the Šternberk bus station, Dvorská and Dlouhá (passing check EACH WAY at the bus station: five each way). Those town trips are all within Šternberk; every stop is on 313, 328, 329, 332 and 333.

- **331**, every 480, 2 buses, window 13:00-17:00
  - Šternberk, autobusová stanice → Moravský Beroun, náměstí: ok; slots 13:00 14:15; exact / within 3 / all 2 / 2 / 3; 45 min; typed 239 314
  - Moravský Beroun, náměstí → Šternberk, autobusová stanice: ok; slots 15:00 16:13; exact / within 3 / all 2 / 2 / 2; 40 min; typed 359 432

### 332 Paseka-Řídeč-Šternberk

One bus all afternoon (Řídeč, Mladějovice, Paseka): every 480 with its real sequence 12:50-17:50.

- **332**, every 480, 1 bus, window 12:50-20:50
  - Šternberk, Dvorská → Řídeč, točna: ok; slots 12:50; exact / within 3 / all 1 / 1 / 3; 21 min; typed 229; trip 332/10
  - Řídeč, točna → Šternberk, Dvorská: ok; slots 13:15; exact / within 3 / all 1 / 1 / 2; 23 min; typed 254; trip 332/11
  - Šternberk, Dvorská → Mladějovice, farma: ok; slots 14:05; exact / within 3 / all 1 / 1 / 3; 36 min; typed 304; trip 332/12
  - Mladějovice, farma → Šternberk, Dvorská: ok; slots 14:42; exact / within 3 / all 1 / 1 / 1; 18 min; typed 341; trip 332/13
  - Šternberk, Dvorská → Paseka, sanatorium: ok; slots 15:10; exact / within 3 / all 1 / 1 / 1; 37 min; typed 369; trip 332/14
  - Paseka, sanatorium → Šternberk, Dvorská: ok; slots 15:48; exact / within 3 / all 1 / 1 / 1; 33 min; typed 407; trip 332/15
  - Šternberk, Dvorská → Řídeč, točna: ok; slots 17:15; exact / within 3 / all 1 / 1 / 3; 22 min; typed 14; trip 332/16
  - Řídeč, točna → Šternberk, Dvorská: ok; slots 17:42; exact / within 3 / all 1 / 1 / 3; 8 min; typed 41; trip 332/17

### 333 Šternberk-Domašov nad Bystřicí-Norberčany

Šternberk - Hraničné Petrovice - Domašov - Město Libavá - Norberčany. Two circuits at the real minutes: "333" (14:15 to Stará Libavá, the Domašov - Stará Libavá shuttle to 17:33, back to Šternberk without passengers) and "333 Domašov" (15:38 / 16:25 / 17:15 / 18:00). Off the pattern: 12:00 from Město Libavá and the evening trips there (the bus sleeps at Město Libavá).

- **333**, every 360, 1 bus, window 14:15-20:15
  - Šternberk, autobusová stanice → Norberčany, Stará Libavá, křižovatka: ok; slots 14:15; exact / within 3 / all 1 / 1 / 1; 76 min; typed 74; trip 333/13
  - Norberčany, Stará Libavá, křižovatka → Domašov nad Bystřicí, železniční stanice: ok; slots 15:35; exact / within 3 / all 1 / 1 / 1; 27 min; typed 154; trip 333/16
  - Domašov nad Bystřicí, železniční stanice → Norberčany, Stará Libavá, křižovatka: ok; slots 16:25; exact / within 3 / all 1 / 1 / 2; 32 min; typed 204; trip 333/19
  - Norberčany, Stará Libavá, křižovatka → Domašov nad Bystřicí, železniční stanice: ok; slots 17:05; exact / within 3 / all 1 / 1 / 1; 28 min; typed 244; trip 333/24
  - Domašov nad Bystřicí, železniční stanice → Šternberk, autobusová stanice: not timed (empty, no stops on the way)
- **333 Domašov**, every 240, 1 bus, window 15:38-19:38
  - Šternberk, Dvorská → Domašov nad Bystřicí, železniční stanice: ok; slots 15:38; exact / within 3 / all 1 / 1 / 3; 42 min; typed 157; trip 333/17
  - Domašov nad Bystřicí, železniční stanice → Šternberk, Dvorská: ok; slots 16:25; exact / within 3 / all 1 / 1 / 4; 35 min; typed 204; trip 333/22
  - Šternberk, Dvorská → Domašov nad Bystřicí, železniční stanice: ok; slots 17:15; exact / within 3 / all 1 / 1 / 3; 40 min; typed 14; trip 333/23
  - Domašov nad Bystřicí, železniční stanice → Šternberk, autobusová stanice: ok; slots 18:00; exact / within 3 / all 1 / 1 / 4; 38 min; typed 59; trip 333/28
  - Šternberk, autobusová stanice → Šternberk, Dvorská: not timed (empty, no stops on the way)

### 334 Moravský Beroun-Norberčany-Moravský Beroun,Nové Valteřice

Moravský Beroun town and village line, one bus all afternoon: every 360 with its 15 real trips 13:40-19:06.

- **334**, every 360, 1 bus, window 13:40-19:40
  - Moravský Beroun, náměstí → Moravský Beroun, železniční stanice: ok; slots 13:40; exact / within 3 / all 2 / 2 / 4; 4 min; typed 39; trip 334/28
  - Moravský Beroun, železniční stanice → Moravský Beroun, náměstí: FEWER; slots 14:00; exact / within 3 / all 1 / 1 / 8; 3 min; typed 59; trip 334/17
  - Moravský Beroun, náměstí → Město Libavá, náměstí: FEWER; slots 14:10; exact / within 3 / all 1 / 1 / 5; 21 min; typed 69; trip 334/19
  - Město Libavá, náměstí → Moravský Beroun, železniční stanice: ok; slots 14:35; exact / within 3 / all 1 / 1 / 2; 25 min; typed 94; trip 334/32
  - Moravský Beroun, železniční stanice → Moravský Beroun, Nové Valteřice, točna: ok; slots 15:07; exact / within 3 / all 1 / 1 / 2; 17 min; typed 126; trip 334/21
  - Moravský Beroun, Nové Valteřice, točna → Moravský Beroun, železniční stanice: ok; slots 15:25; exact / within 3 / all 1 / 1 / 2; 20 min; typed 144; trip 334/36
  - Moravský Beroun, železniční stanice → Moravský Beroun, náměstí: FEWER; slots 15:56; exact / within 3 / all 1 / 2 / 7; 3 min; typed 175; trip 334/27
  - Moravský Beroun, náměstí → Moravský Beroun, železniční stanice: FEWER; slots 16:02; exact / within 3 / all 1 / 1 / 5; 3 min; typed 181; trip 334/40
  - Moravský Beroun, železniční stanice → Město Libavá, náměstí: ok; slots 16:15; exact / within 3 / all 1 / 1 / 1; 27 min; typed 194; trip 334/29
  - Město Libavá, náměstí → Moravský Beroun, náměstí: ok; slots 16:45; exact / within 3 / all 1 / 1 / 3; 23 min; typed 224; trip 334/44
  - Moravský Beroun, náměstí → Horní Loděnice, restaurace: ok; slots 17:40; exact / within 3 / all 1 / 1 / 1; 10 min; typed 279; trip 334/35
  - Horní Loděnice, restaurace → Moravský Beroun, náměstí: ok; slots 17:52; exact / within 3 / all 1 / 1 / 1; 10 min; typed 291; trip 334/48
  - Moravský Beroun, náměstí → Moravský Beroun, železniční stanice: ok; slots 18:05; exact / within 3 / all 1 / 1 / 4; 3 min; typed 304; trip 334/50
  - Moravský Beroun, železniční stanice → Město Libavá, náměstí: ok; slots 18:15; exact / within 3 / all 1 / 1 / 2; 27 min; typed 314; trip 334/49
  - Město Libavá, náměstí → Moravský Beroun, náměstí: ok; slots 18:45; exact / within 3 / all 1 / 1 / 3; 21 min; typed 344; trip 334/64

### 921 Olomouc-Šternberk-Bruntál-Rýmařov

Olomouc - Šternberk - Huzová - Břidličná - Rýmařov / Bruntál: Olomouc 13:00 (Rýmařov, one way), 14:48 (Břidličná), back 17:10; Chabičov shorts. "921" one bus 14:48 / 17:10 (every 360); "921 Chabičov" Šternberk 13:45 / 14:05 / 14:55. Off the pattern: 13:00 to Rýmařov, 15:30 Chabičov - Olomouc, 18:55. The Rýmařov stops past Břidličná (Velká Štáhle, Jamartice, STS, GP závod, 8. května) are on the Bruntálsko sheet's lines (coverage reads its schedule). Navaznosti M 854877 to 921 at Břidličná: a connection (Transdev Morava, another operator).

- **921**, every 360, 1 bus, window 14:48-20:48
  - Olomouc, autobusové nádraží → Břidličná, autobusová stanice: ok; slots 14:48; exact / within 3 / all 1 / 1 / 3; 92 min; typed 107; trip 921/23
  - Břidličná, autobusová stanice → Olomouc, autobusové nádraží: ok; slots 17:10; exact / within 3 / all 1 / 1 / 3; 103 min; typed 249; trip 921/32
- **921 Chabičov**, every 360, 1 bus, window 13:45-19:45
  - Šternberk, autobusová stanice → Šternberk, Chabičov: ok; slots 13:45; exact / within 3 / all 1 / 2 / 3; 20 min; typed 44; trip 921/17
  - Šternberk, Chabičov → Šternberk, autobusová stanice: FEWER; slots 14:05; exact / within 3 / all 1 / 1 / 8; 15 min; typed 64; trip 921/24
  - Šternberk, autobusová stanice → Šternberk, Chabičov: ok; slots 14:55; exact / within 3 / all 1 / 1 / 4; 20 min; typed 114; trip 921/21
  - Šternberk, Chabičov → Šternberk, autobusová stanice: not timed (empty, no stops on the way)

### 923 Olomouc-Moravský Beroun

Two operators. ARRIVA 891923 Olomouc - Šternberk - Moravský Beroun - Opava (Opava 11:35, 17:30; Olomouc 14:30): "923" one bus 14:30 / 17:30, every 360 (its 11:30 repeat is 5 minutes from the real 11:35). VOJTILA TRANS BUS 890923: "923 Moravský Beroun" 16:25 / 16:55 (every 360); the 13:50 and 14:25 are off the pattern (the bus goes on to Olomouc at 14:25 and has no way back).

- **923**, every 360, 1 bus, window 14:30-20:30
  - Olomouc, autobusové nádraží → Opava, Východní nádraží: ok; slots 14:30; exact / within 3 / all 1 / 1 / 2; 120 min; typed 89; trip 923/7
  - Opava, Východní nádraží → Olomouc, autobusové nádraží: ok; slots 17:30; exact / within 3 / all 1 / 1 / 2; 135 min; typed 269; trip 923/6
- **923 Moravský Beroun**, every 360, 1 bus, window 16:25-22:25
  - Šternberk, Dvorská → Moravský Beroun, náměstí: ok; slots 16:25; exact / within 3 / all 1 / 1 / 4; 30 min; typed 204; trip 923/9
  - Moravský Beroun, náměstí → Šternberk, autobusová stanice: ok; slots 16:55; exact / within 3 / all 1 / 1 / 7; 25 min; typed 234; trip 923/12
  - Šternberk, autobusová stanice → Šternberk, Dvorská: not timed (empty, no stops on the way)

### 340 Olomouc-Dolany-Bělkovice-Lašťany

Olomouc - Dolany - Lašťany about every 40 minutes at no fixed minute. Hourly (Olomouc :45, Lašťany :25) left 12:55, 15:10, 16:25, 17:10 off and 17:45 / 18:25 slots 25-35 minutes from any trip. Three circuits at real minutes: "340" (Lašťany 12:55 - Olomouc 17:10), "340 Dolany" (12:55-17:00, the Dolany short trip included), "340 Bělkovice" (14:45-18:20). Off the pattern: 18:35, 19:10, 19:40.

- **340**, every 480, 1 bus, window 12:55-20:55
  - Bělkovice-Lašťany, Lašťany, garáž → Olomouc, autobusové nádraží: ok; slots 12:55; exact / within 3 / all 1 / 1 / 3; 30 min; typed 234; trip 340/20
  - Olomouc, autobusové nádraží → Bělkovice-Lašťany, Lašťany, garáž: ok; slots 13:45; exact / within 3 / all 1 / 1 / 3; 33 min; typed 284; trip 340/15
  - Bělkovice-Lašťany, Lašťany, garáž → Olomouc, autobusové nádraží: ok; slots 14:25; exact / within 3 / all 1 / 1 / 4; 30 min; typed 324; trip 340/322
  - Olomouc, autobusové nádraží → Bělkovice-Lašťany, Lašťany, garáž: ok; slots 15:10; exact / within 3 / all 1 / 1 / 2; 31 min; typed 369; trip 340/19
  - Bělkovice-Lašťany, Lašťany, garáž → Olomouc, autobusové nádraží: ok; slots 15:50; exact / within 3 / all 1 / 1 / 2; 33 min; typed 409; trip 340/326
  - Olomouc, autobusové nádraží → Bělkovice-Lašťany, Lašťany, garáž: ok; slots 17:10; exact / within 3 / all 1 / 1 / 2; 30 min; typed 9; trip 340/27
- **340 Dolany**, every 480, 1 bus, window 12:55-20:55
  - Olomouc, autobusové nádraží → Bělkovice-Lašťany, Lašťany, garáž: ok; slots 12:55; exact / within 3 / all 1 / 1 / 2; 35 min; typed 234; trip 340/237
  - Bělkovice-Lašťany, Lašťany, garáž → Olomouc, autobusové nádraží: ok; slots 13:30; exact / within 3 / all 1 / 1 / 2; 30 min; typed 269; trip 340/240
  - Olomouc, autobusové nádraží → Dolany, restaurace: FEWER; slots 14:08; exact / within 3 / all 1 / 1 / 15; 25 min; typed 307; trip 340/359
  - Dolany, restaurace → Olomouc, autobusové nádraží: FEWER; slots 14:45; exact / within 3 / all 1 / 1 / 15; 20 min; typed 344; trip 340/64
  - Olomouc, autobusové nádraží → Bělkovice-Lašťany, Lašťany, garáž: ok; slots 15:45; exact / within 3 / all 1 / 1 / 2; 30 min; typed 404; trip 340/21
  - Bělkovice-Lašťany, Lašťany, garáž → Olomouc, autobusové nádraží: ok; slots 16:30; exact / within 3 / all 1 / 1 / 1; 30 min; typed 449; trip 340/356
- **340 Bělkovice**, every 360, 1 bus, window 14:45-20:45
  - Olomouc, autobusové nádraží → Bělkovice-Lašťany, Lašťany, garáž: ok; slots 14:45; exact / within 3 / all 1 / 1 / 2; 35 min; typed 104; trip 340/37
  - Bělkovice-Lašťany, Lašťany, garáž → Olomouc, autobusové nádraží: ok; slots 15:25; exact / within 3 / all 1 / 1 / 1; 31 min; typed 144; trip 340/324
  - Olomouc, autobusové nádraží → Bělkovice-Lašťany, Lašťany, garáž: ok; slots 16:25; exact / within 3 / all 1 / 1 / 2; 30 min; typed 204; trip 340/353
  - Bělkovice-Lašťany, Lašťany, garáž → Olomouc, autobusové nádraží: ok; slots 17:50; exact / within 3 / all 1 / 1 / 2; 30 min; typed 289; trip 340/150

### 341 Olomouc-Dolany-Jívová

Two operators. ARRIVA 891341 Olomouc - Dolany - Pohořany: "341" one bus 13:47, 14:35, 15:15, 17:00 (every 360). VOJTILA TRANS BUS 890341 Olomouc - Jívová: three trips out a day (5:50, 9:50, 15:05), two back (5:15, 6:41); the bus sleeps at Jívová. "341 Jívová" every 480 with the real 15:05 out and 5:15 back (21:15 in the model; Step 4 EMPTY by construction), so Jívová, Olomoucká (no other line) is served without an empty return. Off the pattern: Pohořany 15:40 / hlavní nádraží 16:23, 17:50, the Dolany school trips and the Jívová - Dolany evening round.

- **341**, every 360, 1 bus, window 13:47-19:47
  - Olomouc, autobusové nádraží → Dolany, Pohořany, horní konec: ok; slots 13:47; exact / within 3 / all 1 / 1 / 3; 43 min; typed 46; trip 341/319
  - Dolany, Pohořany, horní konec → Olomouc, autobusové nádraží: ok; slots 14:35; exact / within 3 / all 1 / 1 / 3; 33 min; typed 94; trip 341/318
  - Olomouc, autobusové nádraží → Dolany, Pohořany, horní konec: ok; slots 15:15; exact / within 3 / all 1 / 1 / 3; 40 min; typed 134; trip 341/331
  - Dolany, Pohořany, horní konec → Olomouc, autobusové nádraží: ok; slots 17:00; exact / within 3 / all 1 / 1 / 2; 35 min; typed 239; trip 341/12
- **341 Jívová**, every 480, 1 bus, window 15:05-23:05
  - Olomouc, autobusové nádraží → Jívová, náměstí: ok; slots 15:05; exact / within 3 / all 1 / 1 / 3; 45 min; typed 364
  - Jívová, náměstí → Olomouc, hlavní nádraží: EMPTY; slots 21:15(-); exact / within 3 / all 1 / 1 / 3; 33 min; typed 254
  - Olomouc, hlavní nádraží → Olomouc, autobusové nádraží: not timed (empty, no stops on the way)

### 342 Hlubočky-Dolany-Pohořany

One round in the afternoon (Pohořany 12:47, Hlubočky 14:25): every 480, real minutes. The Hlubočky MORA shorts are off the pattern (stops on 343).

- **342**, every 480, 1 bus, window 12:47-20:47
  - Dolany, Pohořany, horní konec → Hlubočky, Domov důchodců: ok; slots 12:47; exact / within 3 / all 1 / 1 / 1; 68 min; typed 226; trip 342/20
  - Hlubočky, Domov důchodců → Dolany, Pohořany, horní konec: ok; slots 14:25; exact / within 3 / all 1 / 1 / 3; 65 min; typed 324; trip 342/19

### 343 Olomouc-Velká Bystřice-Hlubočky

Olomouc, hlavní nádraží - Velká Bystřice - Hlubočky at no fixed minute; Step 4 found no passing interval at either end. Three circuits at real minutes: "343" (13:00 to Domov důchodců, MORA, Posluchov, back 14:30), "343 MORA" (14:05 / 14:35 / 15:10 / 15:35; read without the Posluchov trip, which also passes MORA at 14:35), "343 Domov důchodců" (15:29 / 16:05 and 17:15 through Mariánské Údolí, sídliště and Lesní, stops with no other line). Off the pattern: 12:06, 13:24, the second 14:35 from MORA, the Mrsklesy and Přáslavice shorts (Přáslavice, rozcestí is a coverage exception).

- **343**, every 360, 1 bus, window 13:00-19:00
  - Olomouc, hlavní nádraží → Hlubočky, Domov důchodců: ok; slots 13:00; exact / within 3 / all 1 / 1 / 2; 40 min; typed 359; trip 343/15
  - Hlubočky, Domov důchodců → Hlubočky, Mariánské Údolí, MORA: ok; slots 13:40; exact / within 3 / all 1 / 1 / 5; 10 min; typed 39; trip 343/14
  - Hlubočky, Mariánské Údolí, MORA → Hlubočky, Posluchov, náves: ok; slots 14:25; exact / within 3 / all 1 / 1 / 3; 5 min; typed 84; trip 343/17
  - Hlubočky, Posluchov, náves → Olomouc, hlavní nádraží: ok; slots 14:30; exact / within 3 / all 1 / 1 / 3; 32 min; typed 89; trip 343/16
- **343 MORA**, every 360, 1 bus, window 14:05-20:05
  - Olomouc, hlavní nádraží → Hlubočky, Mariánské Údolí, MORA: ok; slots 14:05; exact / within 3 / all 1 / 1 / 4; 25 min; typed 64; trip 343/45
  - Hlubočky, Mariánské Údolí, MORA → Olomouc, hlavní nádraží: ok; slots 14:35; exact / within 3 / all 2 / 2 / 5; 18 min; typed 94; trip 343/32
  - Olomouc, hlavní nádraží → Hlubočky, Mariánské Údolí, MORA: FEWER; slots 15:10; exact / within 3 / all 1 / 1 / 9; 25 min; typed 129; trip 343/19
  - Hlubočky, Mariánské Údolí, MORA → Olomouc, hlavní nádraží: ok; slots 15:35; exact / within 3 / all 1 / 1 / 5; 21 min; typed 154; trip 343/18
- **343 Domov důchodců**, every 240, 1 bus, window 15:29-19:29
  - Olomouc, hlavní nádraží → Hlubočky, Mariánské Údolí, MORA: ok; slots 15:29; exact / within 3 / all 1 / 1 / 13; 26 min; typed 148; trip 343/41
  - Hlubočky, Mariánské Údolí, MORA → Olomouc, hlavní nádraží: ok; slots 16:05; exact / within 3 / all 1 / 1 / 13; 22 min; typed 184; trip 343/36
  - Olomouc, hlavní nádraží → Hlubočky, Domov důchodců: ok; slots 17:15; exact / within 3 / all 1 / 1 / 3; 42 min; typed 14; trip 343/23
  - Hlubočky, Domov důchodců → Olomouc, hlavní nádraží: not timed (empty, no stops on the way)

### 344 Olomouc-Velký Újezd-Potštát

One bus all afternoon (Kozlov twice, Potštát, Velký Újezd): every 480 with its real sequence 12:30-19:33. The 14:00 and 14:25 to Velký Újezd are off the pattern.

- **344**, every 480, 1 bus, window 12:30-20:30
  - Olomouc, autobusové nádraží → Kozlov, kasárna: ok; slots 12:30; exact / within 3 / all 1 / 1 / 2; 45 min; typed 209; trip 344/319
  - Kozlov, kasárna → Olomouc, autobusové nádraží: ok; slots 13:15; exact / within 3 / all 1 / 1 / 1; 40 min; typed 254; trip 344/18
  - Olomouc, autobusové nádraží → Kozlov, kasárna: ok; slots 14:00; exact / within 3 / all 1 / 1 / 4; 50 min; typed 299; trip 344/5
  - Kozlov, kasárna → Olomouc, autobusové nádraží: ok; slots 14:50; exact / within 3 / all 1 / 1 / 5; 40 min; typed 349; trip 344/8
  - Olomouc, autobusové nádraží → Potštát, autobusová stanice: ok; slots 15:40; exact / within 3 / all 1 / 1 / 2; 45 min; typed 399; trip 344/7
  - Potštát, autobusová stanice → Olomouc, autobusové nádraží: ok; slots 16:30; exact / within 3 / all 1 / 1 / 2; 58 min; typed 449; trip 344/10
  - Olomouc, autobusové nádraží → Velký Újezd, autobusová stanice: FEWER; slots 18:15; exact / within 3 / all 1 / 1 / 10; 30 min; typed 74; trip 344/11
  - Velký Újezd, autobusová stanice → Olomouc, autobusové nádraží: FEWER; slots 19:00; exact / within 3 / all 1 / 1 / 9; 33 min; typed 119; trip 344/12

### 345 Olomouc-Lipník n.Bečvou-Hranice

Olomouc - Velký Újezd - Lipník - Hranice, ARRIVA (891345) and VOJTILA TRANS (890345, two trips). Navaznosti M: 349 trip 15 (Hlubočky 14:40 to Velký Újezd 15:00) runs on as 345 trip 19 at 15:05. Three circuits: "345" (ARRIVA 12:30 to Hranice, 14:35 back, 16:20 / 17:50 Lipník), "349 + 345" (the 349 bus: 14:40, on as 345 15:05-18:55; on this card because 345 is the part with more stops), "345 Hranice" (VOJTILA TRANS 11:45 / 13:40). Off the pattern: 15:05 Olomouc - Lipník with 17:05 back, 12:40, 18:50 and the Velký Újezd shorts.

- **345**, every 480, 1 bus, window 12:30-20:30
  - Olomouc, autobusové nádraží → Hranice, autobusová stanice: ok; slots 12:30; exact / within 3 / all 1 / 1 / 3; 85 min; typed 209; trip 345/15
  - Hranice, autobusová stanice → Olomouc, autobusové nádraží: ok; slots 14:35; exact / within 3 / all 1 / 1 / 1; 85 min; typed 334; trip 345/22
  - Olomouc, autobusové nádraží → Lipník nad Bečvou, autobusová stanice: ok; slots 16:20; exact / within 3 / all 1 / 1 / 2; 60 min; typed 439; trip 345/23
  - Lipník nad Bečvou, autobusová stanice → Olomouc, autobusové nádraží: ok; slots 17:50; exact / within 3 / all 1 / 1 / 2; 55 min; typed 49; trip 345/58
- **349 + 345**, every 360, 1 bus, window 14:40-20:40
  - Hlubočky, Mariánské Údolí, MORA → Velký Újezd, autobusová stanice: ok; slots 14:40; exact / within 3 / all 1 / 1 / 5; 20 min; typed 99; trip 349/15
  - Velký Újezd, autobusová stanice → Lipník nad Bečvou, autobusová stanice: FEWER; slots 15:05; exact / within 3 / all 1 / 1 / 12; 25 min; typed 124; trip 345/19
  - Lipník nad Bečvou, autobusová stanice → Olomouc, autobusové nádraží: FEWER; slots 15:55; exact / within 3 / all 1 / 1 / 9; 55 min; typed 174; trip 345/24
  - Olomouc, autobusové nádraží → Lipník nad Bečvou, autobusová stanice: ok; slots 17:15; exact / within 3 / all 1 / 1 / 6; 55 min; typed 254; trip 345/27
  - Lipník nad Bečvou, autobusová stanice → Velký Újezd, autobusová stanice: FEWER; slots 18:30; exact / within 3 / all 2 / 2 / 14; 25 min; typed 329; trip 345/28
  - Velký Újezd, autobusová stanice → Hlubočky, Mariánské Údolí, MORA: not timed (empty, no stops on the way)
- **345 Hranice**, every 480, 1 bus, window 11:45-19:45
  - Olomouc, autobusové nádraží → Hranice, autobusová stanice: ok; slots 11:45; exact / within 3 / all 1 / 1 / 1; 77 min; typed 164; trip 345/43
  - Hranice, autobusová stanice → Olomouc, autobusové nádraží: ok; slots 13:40; exact / within 3 / all 1 / 1 / 4; 75 min; typed 279; trip 345/20

### 346 Olomouc-Velký Týnec-Tršice

Olomouc - Velký Týnec - Tršice. Through buses with 364 at Olomouc, hlavní nádraží, from Navaznosti M rows: 346 trip 412 (Tršice 12:55, arr 13:38) runs on as 364 trip 512 at 13:39; 364 trip 505 (arr 14:58) as 346 trip 405 at 15:00; 364 trip 515 (arr 13:24) as 346 trip 415 at 13:26; 346 trip 414 (arr 15:12) as 364 trip 44 at 15:13; in the morning 501 / 401, 509 / 409 and at the bus station 523 / 423. Both ways, twice each in the afternoon, both ARRIVA licences: the through rule makes them one Simutrans line each, at the real minutes: "346 + 364" here (the 346 part is longer), "364 + 346" on the card of 364. "346" a third bus 14:31-18:15. "346 Nelešovice": Nelešovice has one afternoon trip (15:00) and no other line, so it gets its own line with the real 4:40 back (20:40 in the model; Step 4 EMPTY by construction). Off the pattern: 12:40 Přestavlky round, 18:31, 18:50.

- **346 + 364**, every 480, 1 bus, window 12:55-20:55
  - Tršice, náměstí → Olomouc, hlavní nádraží: ok; slots 12:55; exact / within 3 / all 1 / 1 / 6; 43 min; typed 234; trip 346/412
  - Olomouc, hlavní nádraží → Štěpánov, Novoveská: FEWER; slots 13:39; exact / within 3 / all 1 / 1 / 19; 35 min; typed 278; trip 364/512
  - Štěpánov, Novoveská → Olomouc, hlavní nádraží: FEWER; slots 14:17; exact / within 3 / all 1 / 1 / 18; 41 min; typed 316; trip 364/505
  - Olomouc, hlavní nádraží → Tršice, náměstí: ok; slots 15:00; exact / within 3 / all 1 / 1 / 2; 35 min; typed 359; trip 346/405
  - Tršice, náměstí → Olomouc, autobusové nádraží: ok; slots 15:55; exact / within 3 / all 1 / 1 / 1; 30 min; typed 414; trip 346/330
  - Olomouc, autobusové nádraží → Tršice, náměstí: ok; slots 16:35; exact / within 3 / all 1 / 1 / 5; 27 min; typed 454; trip 346/407
  - Tršice, náměstí → Olomouc, autobusové nádraží: ok; slots 17:05; exact / within 3 / all 1 / 1 / 1; 30 min; typed 4; trip 346/428
  - Olomouc, autobusové nádraží → Tršice, náměstí: FEWER; slots 17:40; exact / within 3 / all 1 / 1 / 3; 33 min; typed 39; trip 346/419
- **346**, every 360, 1 bus, window 14:31-20:31
  - Olomouc, hlavní nádraží → Tršice, náměstí: ok; slots 14:31; exact / within 3 / all 1 / 1 / 5; 32 min; typed 90; trip 346/19
  - Tršice, náměstí → Tršice, Přestavlky, křižovatka: FEWER; slots 15:35; exact / within 3 / all 1 / 1 / 13; 13 min; typed 154; trip 346/328
  - Tršice, Přestavlky, křižovatka → Tršice, náměstí: FEWER; slots 15:48; exact / within 3 / all 1 / 1 / 13; 12 min; typed 167; trip 346/327
  - Tršice, náměstí → Olomouc, autobusové nádraží: FEWER; slots 17:40; exact / within 3 / all 1 / 1 / 5; 35 min; typed 279; trip 346/18
  - Olomouc, autobusové nádraží → Olomouc, hlavní nádraží: not timed (empty, no stops on the way)
- **346 Nelešovice**, every 480, 1 bus, window 15:00-23:00
  - Olomouc, autobusové nádraží → Nelešovice, náves: ok; slots 15:00; exact / within 3 / all 1 / 1 / 2; 30 min; typed 359
  - Nelešovice, náves → Olomouc, autobusové nádraží: EMPTY; slots 20:40(-); exact / within 3 / all 0 / 0 / 0; 30 min; typed 219

### 347 Olomouc-Doloplazy-Tršice

One bus most of the afternoon: every 480 with its real sequence 12:50-19:30 (Doloplazy, Tršice). Off the pattern: 15:32, 16:10 and the Velká Bystřice and Přáslavice shorts (Přáslavice, rozcestí and Svésedlice, rozcestí are coverage exceptions).

- **347**, every 480, 1 bus, window 12:50-20:50
  - Tršice, náměstí → Olomouc, hlavní nádraží: ok; slots 12:50; exact / within 3 / all 1 / 1 / 1; 35 min; typed 229; trip 347/16
  - Olomouc, hlavní nádraží → Doloplazy, u lípy: ok; slots 14:10; exact / within 3 / all 1 / 1 / 6; 28 min; typed 309; trip 347/15
  - Doloplazy, u lípy → Olomouc, hlavní nádraží: FEWER; slots 14:40; exact / within 3 / all 1 / 1 / 7; 23 min; typed 339; trip 347/22
  - Olomouc, hlavní nádraží → Tršice, náměstí: ok; slots 15:05; exact / within 3 / all 1 / 1 / 3; 25 min; typed 364; trip 347/21
  - Tršice, náměstí → Olomouc, hlavní nádraží: ok; slots 15:35; exact / within 3 / all 1 / 1 / 3; 35 min; typed 394; trip 347/24
  - Olomouc, hlavní nádraží → Doloplazy, u lípy: ok; slots 16:15; exact / within 3 / all 1 / 1 / 3; 26 min; typed 434; trip 347/25
  - Doloplazy, u lípy → Olomouc, hlavní nádraží: ok; slots 17:05; exact / within 3 / all 1 / 1 / 3; 23 min; typed 4; trip 347/34
  - Olomouc, hlavní nádraží → Doloplazy, u lípy: ok; slots 17:30; exact / within 3 / all 1 / 1 / 3; 20 min; typed 29; trip 347/1
  - Doloplazy, u lípy → Olomouc, hlavní nádraží: ok; slots 18:05; exact / within 3 / all 1 / 1 / 1; 23 min; typed 64; trip 347/28
  - Olomouc, hlavní nádraží → Tršice, náměstí: ok; slots 19:00; exact / within 3 / all 1 / 1 / 2; 30 min; typed 119; trip 347/29

### 348 Olomouc-Grygov-Velký Týnec-Hlubočky

Olomouc - Velký Týnec - Grygov / Hlubočky. The Tuesday-and-Thursday trips 15:15 / 15:23 (891348 trips 4 and 6) are left out by the reader. Two circuits at real minutes: "348" (13:40 / 14:00 Grygov, 14:35 Čechovice) and "348 Hlubočky" (13:10, 14:52 to Na Návsi). The 15:30 from Velký Týnec is off the pattern.

- **348**, every 360, 1 bus, window 13:40-19:40
  - Olomouc, autobusové nádraží → Grygov, u parku: ok; slots 13:40; exact / within 3 / all 1 / 1 / 1; 18 min; typed 39; trip 348/13
  - Grygov, u parku → Olomouc, autobusové nádraží: ok; slots 14:00; exact / within 3 / all 1 / 1 / 1; 18 min; typed 59; trip 348/18
  - Olomouc, autobusové nádraží → Velký Týnec, Čechovice, křižovatka: ok; slots 14:35; exact / within 3 / all 1 / 1 / 1; 15 min; typed 94; trip 348/9
  - Velký Týnec, Čechovice, křižovatka → Olomouc, autobusové nádraží: not timed (empty, no stops on the way)
- **348 Hlubočky**, every 360, 1 bus, window 13:10-19:10
  - Olomouc, autobusové nádraží → Hlubočky, Mariánské Údolí, MORA: ok; slots 13:10; exact / within 3 / all 1 / 1 / 2; 40 min; typed 9; trip 348/7
  - Hlubočky, Mariánské Údolí, MORA → Velký Týnec, Na Návsi: ok; slots 14:52; exact / within 3 / all 1 / 1 / 1; 23 min; typed 111; trip 348/12
  - Velký Týnec, Na Návsi → Olomouc, autobusové nádraží: not timed (empty, no stops on the way)

### 349 Hlubočky-Velký Újezd-Tršice

Výkleky 13:20, Hlubočky 14:35: "349" one bus, real minutes. The 14:40 Hlubočky - Velký Újezd runs on as 345 (in "349 + 345").

- **349**, every 360, 1 bus, window 13:20-19:20
  - Výkleky, čekárna → Hlubočky, Mariánské Údolí, MORA: ok; slots 13:20; exact / within 3 / all 1 / 1 / 2; 25 min; typed 19; trip 349/18
  - Hlubočky, Mariánské Údolí, MORA → Výkleky, čekárna: ok; slots 14:35; exact / within 3 / all 1 / 1 / 2; 25 min; typed 94; trip 349/17

### 350 Hlubočky-Tršice-Lazníky

One bus (Tršice - Lazníky - Hlubočky): every 360 with its real sequence 13:05-16:13.

- **350**, every 360, 1 bus, window 13:05-19:05
  - Tršice, náměstí → Lazníky, náves: ok; slots 13:05; exact / within 3 / all 1 / 1 / 1; 13 min; typed 4; trip 350/11
  - Lazníky, náves → Hlubočky, Mariánské Údolí, MORA: ok; slots 13:19; exact / within 3 / all 1 / 1 / 1; 32 min; typed 18; trip 350/6
  - Hlubočky, Mariánské Údolí, MORA → Lazníky, náves: ok; slots 14:40; exact / within 3 / all 1 / 1 / 1; 38 min; typed 99; trip 350/7
  - Lazníky, náves → Tršice, náměstí: ok; slots 15:22; exact / within 3 / all 1 / 1 / 2; 13 min; typed 141; trip 350/4
  - Tršice, náměstí → Lazníky, náves: ok; slots 16:00; exact / within 3 / all 1 / 1 / 2; 13 min; typed 179; trip 350/13
  - Lazníky, náves → Tršice, náměstí: not timed (empty, no stops on the way)

### 351 Olomouc-Velký Týnec-Kokory

One bus all afternoon: every 360 with its real sequence 13:50-18:05. The 12:45 and 18:55 are off the pattern.

- **351**, every 360, 1 bus, window 13:50-19:50
  - Olomouc, autobusové nádraží → Kokory, restaurace U Dohnalů: ok; slots 13:50; exact / within 3 / all 2 / 2 / 5; 35 min; typed 49; trip 351/15
  - Kokory, restaurace U Dohnalů → Olomouc, autobusové nádraží: ok; slots 14:30; exact / within 3 / all 1 / 1 / 4; 20 min; typed 89; trip 351/318
  - Olomouc, autobusové nádraží → Kokory, restaurace U Dohnalů: ok; slots 15:05; exact / within 3 / all 1 / 1 / 1; 35 min; typed 124; trip 351/17
  - Kokory, restaurace U Dohnalů → Olomouc, autobusové nádraží: ok; slots 15:45; exact / within 3 / all 1 / 1 / 2; 30 min; typed 164; trip 351/324
  - Olomouc, autobusové nádraží → Kokory, restaurace U Dohnalů: ok; slots 16:25; exact / within 3 / all 1 / 1 / 5; 37 min; typed 204; trip 351/19
  - Kokory, restaurace U Dohnalů → Olomouc, autobusové nádraží: ok; slots 17:30; exact / within 3 / all 2 / 2 / 4; 35 min; typed 269; trip 351/30

### 364 Uničov-Štěpánov-Olomouc

Olomouc - Štěpánov - Moravská Huzová - Žerotín / Pňovice - Uničov, ARRIVA (891364, the Štěpánov and Žerotín trips) and VOJTILA TRANS BUS (890364, Uničov). "364 + 346" is the through bus with 346 (see 346): Žerotín 12:35 - 19:01. "364" one ARRIVA bus 12:40-19:05 (tržnice 16:05 included). "364 Uničov": five departures each way at their real minutes, every 480, 3 buses (Step 4 ok; the path check flags the 14:35 and 18:20 from Uničov and the 17:00 from Olomouc, which go round by UNEX / Brníčko / Žerotín / Moravská Huzová, Březce; the card names them). Off the pattern: the 13:50 / 14:34 Moravská Huzová round, 15:10 from tržnice, 16:35 to Stádlo and the Uničov - Štěpánov / Želechovice short trips (passing check EACH WAY at Moravská Huzová, three each way: every stop of these trips is on the typed roads).

- **364 + 346**, every 480, 1 bus, window 12:35-20:35
  - Žerotín, u kaple → Olomouc, hlavní nádraží: FEWER; slots 12:35; exact / within 3 / all 1 / 1 / 10; 49 min; typed 214; trip 364/515
  - Olomouc, hlavní nádraží → Tršice, náměstí: FEWER; slots 13:26; exact / within 3 / all 1 / 1 / 7; 39 min; typed 265; trip 346/415
  - Tršice, náměstí → Olomouc, hlavní nádraží: ok; slots 14:35; exact / within 3 / all 1 / 1 / 6; 37 min; typed 334; trip 346/414
  - Olomouc, hlavní nádraží → Žerotín, u kaple: FEWER; slots 15:13; exact / within 3 / all 1 / 1 / 8; 53 min; typed 372; trip 364/44
  - Žerotín, u kaple → Olomouc, autobusové nádraží: ok; slots 16:40; exact / within 3 / all 1 / 1 / 5; 54 min; typed 459; trip 364/519
  - Olomouc, autobusové nádraží → Žerotín, u kaple: ok; slots 18:05; exact / within 3 / all 1 / 1 / 3; 56 min; typed 64; trip 364/522
- **364**, every 480, 1 bus, window 12:40-20:40
  - Olomouc, autobusové nádraží → Žerotín, u kaple: ok; slots 12:40; exact / within 3 / all 1 / 1 / 3; 55 min; typed 219; trip 364/510
  - Žerotín, u kaple → Olomouc, autobusové nádraží: ok; slots 13:40; exact / within 3 / all 1 / 1 / 4; 54 min; typed 279; trip 364/517
  - Olomouc, autobusové nádraží → Štěpánov, Novoveská: FEWER; slots 14:40; exact / within 3 / all 1 / 1 / 8; 41 min; typed 339; trip 364/514
  - Štěpánov, Novoveská → Olomouc, tržnice: ok; slots 15:25; exact / within 3 / all 1 / 1 / 2; 33 min; typed 384; trip 364/311
  - Olomouc, tržnice → Štěpánov, Novoveská: ok; slots 16:05; exact / within 3 / all 1 / 1 / 2; 30 min; typed 424; trip 364/348
  - Štěpánov, Novoveská → Olomouc, autobusové nádraží: FEWER; slots 16:45; exact / within 3 / all 1 / 2 / 11; 41 min; typed 464; trip 364/63
  - Olomouc, autobusové nádraží → Štěpánov, Novoveská: FEWER; slots 17:35; exact / within 3 / all 1 / 1 / 7; 43 min; typed 34; trip 364/528
  - Štěpánov, Novoveská → Olomouc, autobusové nádraží: ok; slots 18:28; exact / within 3 / all 1 / 1 / 4; 37 min; typed 87; trip 364/351
- **364 Uničov**, every 480, 3 buses, window 12:45-18:45
  - Uničov, autobusová stanice → Olomouc, autobusové nádraží: ok; slots 12:50 14:35 15:00 16:45 18:20; exact / within 3 / all 5 / 5 / 11; 55 min; typed 79 229 334 359 464
  - Olomouc, autobusové nádraží → Uničov, autobusová stanice: ok; slots 13:58 15:05 16:10 17:00 18:35; exact / within 3 / all 5 / 6 / 13; 58 min; typed 94 297 364 429 479

### 370 Olomouc-Lutín

Olomouc - Lutín - Slatinice, VOJTILA TRANS, about two buses an hour at no fixed minute; Step 4 found only multi-slot 240 candidates at Olomouc and every 90 at Slatinice, at different rates. Five circuits at real minutes, one per bus: "370", "370 Lutín", "370 Slatinice", "370 Neptun", "370 Sigma". Off the pattern: 17:03 and the 19:15 / 19:20. Navaznosti M with 780401 (FTL, Prostějovsko) at Slatinice, Větřák are passenger connections: the trips pass Větřák in opposite directions and both go on.

- **370**, every 480, 1 bus, window 12:00-20:00
  - Olomouc, autobusové nádraží → Slatinice, lázně: ok; slots 12:00; exact / within 3 / all 1 / 1 / 2; 50 min; typed 179; trip 370/21
  - Slatinice, lázně → Olomouc, autobusové nádraží: ok; slots 13:00; exact / within 3 / all 1 / 1 / 3; 50 min; typed 239; trip 370/24
  - Olomouc, autobusové nádraží → Slatinice, lázně: ok; slots 14:00; exact / within 3 / all 1 / 1 / 4; 51 min; typed 299; trip 370/23
  - Slatinice, lázně → Olomouc, autobusové nádraží: ok; slots 15:30; exact / within 3 / all 1 / 1 / 3; 43 min; typed 389; trip 370/26
- **370 Lutín**, every 480, 1 bus, window 12:55-20:55
  - Olomouc, autobusové nádraží → Slatinice, lázně: ok; slots 12:55; exact / within 3 / all 1 / 1 / 1; 57 min; typed 234; trip 370/37
  - Slatinice, lázně → Olomouc, autobusové nádraží: ok; slots 14:00; exact / within 3 / all 1 / 1 / 3; 41 min; typed 299; trip 370/38
  - Olomouc, autobusové nádraží → Lutín, Sigma: ok; slots 14:50; exact / within 3 / all 1 / 1 / 6; 31 min; typed 349; trip 370/47
  - Lutín, Sigma → Olomouc, autobusové nádraží: ok; slots 15:25; exact / within 3 / all 1 / 1 / 4; 26 min; typed 384; trip 370/50
  - Olomouc, autobusové nádraží → Slatinice, lázně: ok; slots 16:40; exact / within 3 / all 2 / 2 / 3; 40 min; typed 459; trip 370/49
  - Slatinice, lázně → Olomouc, autobusové nádraží: ok; slots 18:00; exact / within 3 / all 1 / 1 / 3; 45 min; typed 59; trip 370/28
- **370 Slatinice**, every 480, 1 bus, window 12:40-20:40
  - Slatinice, lázně → Olomouc, autobusové nádraží: ok; slots 12:40; exact / within 3 / all 1 / 1 / 1; 46 min; typed 219; trip 370/10
  - Olomouc, autobusové nádraží → Slatinice, lázně: ok; slots 13:32; exact / within 3 / all 1 / 1 / 2; 40 min; typed 271; trip 370/7
  - Slatinice, lázně → Olomouc, autobusové nádraží: ok; slots 14:35; exact / within 3 / all 1 / 1 / 1; 47 min; typed 334; trip 370/12
  - Olomouc, autobusové nádraží → Slatinice, lázně: ok; slots 16:20; exact / within 3 / all 1 / 1 / 2; 48 min; typed 439; trip 370/11
  - Slatinice, lázně → Olomouc, autobusové nádraží: ok; slots 17:10; exact / within 3 / all 1 / 1 / 2; 43 min; typed 9; trip 370/14
  - Olomouc, autobusové nádraží → Slatinice, lázně: ok; slots 18:15; exact / within 3 / all 1 / 1 / 3; 42 min; typed 74; trip 370/13
- **370 Neptun**, every 360, 1 bus, window 13:45-19:45
  - Olomouc, autobusové nádraží → Lutín, Sigma: ok; slots 13:45; exact / within 3 / all 1 / 1 / 2; 30 min; typed 44; trip 370/45
  - Lutín, Sigma → Olomouc, autobusové nádraží: ok; slots 14:18; exact / within 3 / all 1 / 1 / 2; 28 min; typed 77; trip 370/48
  - Olomouc, autobusové nádraží → Slatinice, lázně: ok; slots 15:00; exact / within 3 / all 1 / 1 / 2; 50 min; typed 119; trip 370/39
  - Slatinice, lázně → Olomouc, autobusové nádraží: ok; slots 16:05; exact / within 3 / all 1 / 1 / 3; 40 min; typed 184; trip 370/40
- **370 Sigma**, every 360, 1 bus, window 13:45-19:45
  - Lutín, Sigma → Olomouc, autobusové nádraží: ok; slots 13:45; exact / within 3 / all 1 / 2 / 4; 31 min; typed 44; trip 370/60
  - Olomouc, autobusové nádraží → Lutín, Sigma: ok; slots 14:25; exact / within 3 / all 1 / 1 / 2; 40 min; typed 84; trip 370/65
  - Lutín, Sigma → Olomouc, Tržnice plocha: FEWER; slots 15:15; exact / within 3 / all 1 / 1 / 11; 20 min; typed 134; trip 370/68
  - Olomouc, Tržnice plocha → Lutín, Sigma: FEWER; slots 15:45; exact / within 3 / all 1 / 1 / 11; 22 min; typed 164; trip 370/67

### 371 Olomouc-Těšetice-Lutín

Olomouc - Těšetice - Luběnice - Lutín: out 12:50, 13:35, 13:45, 14:25, 14:55, 15:25, 16:05; back 14:57 (Hněvotín), 15:31. More buses go out than come back (they go on from Lutín or end there): at the inbound rate, "371" (13:35 / 15:31) and "371 Hněvotín" (14:25 / 14:57). Off the pattern: the other five outbound trips. Navaznosti M 371 trip 11 to 780439 trip 25 at Luběnice: a connection (ARRIVA, another operator). Passing check ONE WAY at Ústín: those.

- **371**, every 360, 1 bus, window 13:35-19:35
  - Olomouc, autobusové nádraží → Lutín, Sigma: ok; slots 13:35; exact / within 3 / all 1 / 1 / 3; 45 min; typed 34; trip 371/21
  - Lutín, Sigma → Olomouc, Tržnice plocha: ok; slots 15:31; exact / within 3 / all 1 / 1 / 3; 32 min; typed 150; trip 371/6
  - Olomouc, Tržnice plocha → Olomouc, autobusové nádraží: not timed (empty, no stops on the way)
- **371 Hněvotín**, every 360, 1 bus, window 14:25-20:25
  - Olomouc, autobusové nádraží → Hněvotín, škola: ok; slots 14:25; exact / within 3 / all 1 / 1 / 1; 28 min; typed 84; trip 371/23
  - Hněvotín, škola → Olomouc, autobusové nádraží: ok; slots 14:57; exact / within 3 / all 1 / 1 / 3; 25 min; typed 116; trip 371/24

### 372 Lutín-Těšetice

Lutín - Topolany / Těšetice short trips, one bus: every 360 at the real 13:20, 13:50, 14:30.

- **372**, every 360, 1 bus, window 13:20-19:20
  - Lutín, Sigma → Olomouc, Topolany: ok; slots 13:20; exact / within 3 / all 1 / 1 / 1; 15 min; typed 19; trip 372/13
  - Olomouc, Topolany → Lutín, Sigma: ok; slots 13:50; exact / within 3 / all 1 / 1 / 1; 15 min; typed 49; trip 372/16
  - Lutín, Sigma → Těšetice, pošta: ok; slots 14:30; exact / within 3 / all 1 / 1 / 3; 22 min; typed 89; trip 372/15
  - Těšetice, pošta → Lutín, Sigma: not timed (empty, no stops on the way)

### 373 Lutín-Bohuslavice-Luká

Two trips a day (Luká 4:40, Lutín 14:30); Laškov, Krakovec, Náměšť na Hané, železniční stanice and the Raková farm stops have no other line. Every 480 keeps both exact (4:40 + 960 = 20:40; Step 4 EMPTY by construction). One bus.

- **373**, every 480, 1 bus, window 14:30-22:30
  - Lutín, Sigma → Luká, náměstí: ok; slots 14:30; exact / within 3 / all 1 / 1 / 1; 45 min; typed 329
  - Luká, náměstí → Lutín, Sigma: EMPTY; slots 20:40(-); exact / within 3 / all 0 / 0 / 0; 40 min; typed 219

### 374 Lutín-Senice na Hané-Loučka

Lutín - Náměšť - Senice - Vilémov - Loučka with Loučka - Senice shuttles, no fixed minute. Three circuits at real minutes: "374" (12:45 / 13:50), "374 Loučka" (12:55, 14:30, 16:20, 17:20), "374 Senice" (13:55-16:35). Two buses leave Lutín at 14:30 (trip 25 to Loučka, typed; trip 31 through Odrlice and Cakov to Loučka and Vilémov, off the pattern; the reader counts both on that pair of stops). Off the pattern: 13:05 from Náměšť, the Náměšť and Olbramice short trips, 18:10. The 12:30 Náměšť - Drahanovice is in "374 + 378".

- **374**, every 480, 1 bus, window 12:45-20:45
  - Lutín, Sigma → Loučka, náves: ok; slots 12:45; exact / within 3 / all 1 / 1 / 1; 65 min; typed 224; trip 374/29
  - Loučka, náves → Lutín, Sigma: ok; slots 13:50; exact / within 3 / all 1 / 1 / 2; 35 min; typed 289; trip 374/34
- **374 Loučka**, every 480, 1 bus, window 12:55-20:55
  - Loučka, náves → Lutín, Sigma: ok; slots 12:55; exact / within 3 / all 1 / 1 / 1; 50 min; typed 234; trip 374/30
  - Lutín, Sigma → Loučka, náves: ok; slots 14:30; exact / within 3 / all 2 / 2 / 3; 50 min; typed 329; trip 374/25
  - Loučka, náves → Senice na Hané, železniční stanice: ok; slots 16:20; exact / within 3 / all 1 / 1 / 1; 25 min; typed 439; trip 374/346
  - Senice na Hané, železniční stanice → Loučka, náves: ok; slots 17:20; exact / within 3 / all 1 / 1 / 2; 25 min; typed 19; trip 374/37
- **374 Senice**, every 360, 1 bus, window 13:55-19:55
  - Loučka, náves → Senice na Hané, železniční stanice: ok; slots 13:55; exact / within 3 / all 1 / 1 / 2; 25 min; typed 54; trip 374/32
  - Senice na Hané, železniční stanice → Loučka, náves: FEWER; slots 14:25; exact / within 3 / all 1 / 1 / 5; 25 min; typed 84; trip 374/23
  - Loučka, náves → Senice na Hané, železniční stanice: ok; slots 15:38; exact / within 3 / all 1 / 1 / 2; 25 min; typed 157; trip 374/302
  - Senice na Hané, železniční stanice → Loučka, náves: ok; slots 16:10; exact / within 3 / all 1 / 1 / 2; 25 min; typed 189; trip 374/321

### 375 Olomouc-Vilémov-Bílsko-Loučka

Olomouc - Náměšť - Senice - Loučka: "375" (Loučka 12:18 to Olomouc, 13:50 to Senice) and "375 Loučka" (15:03 / 17:10), real minutes. Off the pattern: 15:10 from Loučka, 15:25 Senice - Drahanovice, 18:45.

- **375**, every 480, 1 bus, window 12:18-20:18
  - Loučka, náves → Olomouc, autobusové nádraží: ok; slots 12:18; exact / within 3 / all 1 / 2 / 2; 73 min; typed 197; trip 375/18
  - Olomouc, autobusové nádraží → Senice na Hané, železniční stanice: ok; slots 13:50; exact / within 3 / all 1 / 1 / 3; 61 min; typed 289; trip 375/13
  - Senice na Hané, železniční stanice → Loučka, náves: not timed (empty, no stops on the way)
- **375 Loučka**, every 240, 1 bus, window 15:03-19:03
  - Olomouc, autobusové nádraží → Loučka, náves: ok; slots 15:03; exact / within 3 / all 1 / 1 / 6; 77 min; typed 122; trip 375/17
  - Loučka, náves → Olomouc, autobusové nádraží: ok; slots 17:10; exact / within 3 / all 1 / 1 / 4; 72 min; typed 9; trip 375/24

### 377 Olomouc-Náměšť na Hané-Olbramice

Olomouc - Náměšť - Olbramice: "377" one bus 15:00, 15:54, 16:13 (every 240). Off the pattern: 16:00, 16:45, 17:10, 18:00.

- **377**, every 240, 1 bus, window 15:00-19:00
  - Olomouc, autobusové nádraží → Olbramice, čekárna: FEWER; slots 15:00; exact / within 3 / all 1 / 1 / 5; 53 min; typed 119; trip 377/7
  - Olbramice, čekárna → Náměšť na Hané, náměstí: ok; slots 15:54; exact / within 3 / all 1 / 1 / 3; 8 min; typed 173; trip 377/8
  - Náměšť na Hané, náměstí → Náměšť na Hané, Nové Dvory, točna: not timed (empty, no stops on the way)
  - Náměšť na Hané, Nové Dvory, točna → Olomouc, autobusové nádraží: ok; slots 16:13; exact / within 3 / all 1 / 1 / 2; 47 min; typed 192; trip 377/6

### 378 Drahanovice-Lutín-Olomouc

Single trips. Navaznosti M: 374 trip 24 (Náměšť 12:30 to Drahanovice, Na Nové 12:37) runs on as 378 trip 6 at 12:37 round Ludéřov and Střížov to the railway station. "374 + 378" one bus at those minutes (every 480), on this card because the 378 part has more stops; Ludéřov, Střížov and Kníničky have no other line. Off the pattern: 14:26 Luběnice, 15:00 Těšetice, 16:05 škola - Střížov.

- **374 + 378**, every 480, 1 bus, window 12:30-20:30
  - Náměšť na Hané, náměstí → Drahanovice, Na Nové: ok; slots 12:30; exact / within 3 / all 1 / 1 / 4; 7 min; typed 209; trip 374/24
  - Drahanovice, Na Nové → Drahanovice, železniční stanice: ok; slots 12:37; exact / within 3 / all 1 / 1 / 3; 18 min; typed 216; trip 378/6
  - Drahanovice, železniční stanice → Náměšť na Hané, náměstí: not timed (empty, no stops on the way)

### 376 Loučka-Cholina-Litovel

Two trips a day (8:10, 11:54), none in the afternoon; its stops are on 305, 374 and 375. Listed, not modelled.


### 392 Příkazy-Olomouc

Olomouc - Křelov - Břuchotín - Příkazy - Hynkov, two buses at no fixed minute: "392" (13:40-18:34) and "392 Břuchotín" (12:45-17:47), real minutes. Off the pattern: the 12:30-12:50 Hynkov shuttle and trip, 15:10, 16:00, 18:50.

- **392**, every 360, 1 bus, window 13:40-19:40
  - Olomouc, autobusové nádraží → Příkazy, Hynkov, restaurace: FEWER; slots 13:40; exact / within 3 / all 1 / 1 / 3; 45 min; typed 39; trip 392/492
  - Příkazy, Hynkov, restaurace → Olomouc, tržnice: FEWER; slots 14:50; exact / within 3 / all 1 / 1 / 9; 30 min; typed 109; trip 392/493
  - Olomouc, tržnice → Křelov-Břuchotín, Břuchotín, náves: FEWER; slots 15:40; exact / within 3 / all 1 / 1 / 8; 18 min; typed 159; trip 392/486
  - Křelov-Břuchotín, Břuchotín, náves → Olomouc, autobusové nádraží: FEWER; slots 16:10; exact / within 3 / all 1 / 1 / 4; 28 min; typed 189; trip 392/487
  - Olomouc, autobusové nádraží → Příkazy, Hynkov, restaurace: ok; slots 17:05; exact / within 3 / all 1 / 1 / 2; 45 min; typed 244; trip 392/488
  - Příkazy, Hynkov, restaurace → Olomouc, autobusové nádraží: ok; slots 17:55; exact / within 3 / all 1 / 1 / 3; 39 min; typed 294; trip 392/479
- **392 Břuchotín**, every 480, 1 bus, window 12:45-20:45
  - Olomouc, autobusové nádraží → Křelov-Břuchotín, Břuchotín, náves: ok; slots 12:45; exact / within 3 / all 1 / 1 / 3; 31 min; typed 224; trip 392/420
  - Křelov-Břuchotín, Břuchotín, náves → Olomouc, autobusové nádraží: ok; slots 13:20; exact / within 3 / all 1 / 1 / 3; 26 min; typed 259; trip 392/491
  - Olomouc, autobusové nádraží → Křelov-Břuchotín, Břuchotín, náves: FEWER; slots 13:55; exact / within 3 / all 1 / 1 / 5; 27 min; typed 294; trip 392/474
  - Křelov-Břuchotín, Břuchotín, náves → Olomouc, tržnice: FEWER; slots 14:27; exact / within 3 / all 1 / 1 / 6; 18 min; typed 326; trip 392/473
  - Olomouc, tržnice → Křelov-Břuchotín, Břuchotín, náves: FEWER; slots 14:50; exact / within 3 / all 1 / 1 / 8; 18 min; typed 349; trip 392/458
  - Křelov-Břuchotín, Břuchotín, náves → Olomouc, tržnice: FEWER; slots 15:15; exact / within 3 / all 1 / 3 / 9; 21 min; typed 374; trip 392/455
  - Olomouc, tržnice → Příkazy, Hynkov, restaurace: FEWER; slots 16:35; exact / within 3 / all 1 / 1 / 10; 30 min; typed 454; trip 392/460
  - Příkazy, Hynkov, restaurace → Olomouc, autobusové nádraží: ok; slots 17:10; exact / within 3 / all 1 / 1 / 1; 37 min; typed 9; trip 392/477

### 500 Kojetín-Tovačov-Olomouc

Olomouc - Dub nad Moravou - Tovačov - Kojetín, no fixed minute, five buses. Five circuits at real minutes ("500", "500 Dub", "500 Charváty", "500 Kojetín", "500 Tovačov"). Off the pattern: Olomouc 15:20, 18:20, Tovačov 18:10, 19:15. Navaznosti M 500 trip 36 (Olomouc 17:05, Tovačov 18:00) runs on as 920501 trip 23 (Přerovsko) to Kojetín: once in the afternoon, a sentence on the card. The other Tovačov rows are waits ("vyčká") for 780404 and 920501, i.e. connections between two buses.

- **500**, every 480, 1 bus, window 12:35-20:35
  - Tovačov, autobusová stanice → Olomouc, autobusové nádraží: ok; slots 12:35; exact / within 3 / all 1 / 1 / 3; 50 min; typed 214; trip 500/21
  - Olomouc, autobusové nádraží → Tovačov, autobusová stanice: ok; slots 13:50; exact / within 3 / all 1 / 1 / 1; 58 min; typed 289; trip 500/22
  - Tovačov, autobusová stanice → Olomouc, autobusové nádraží: ok; slots 15:10; exact / within 3 / all 1 / 1 / 1; 55 min; typed 369; trip 500/29
  - Olomouc, autobusové nádraží → Tovačov, autobusová stanice: ok; slots 16:10; exact / within 3 / all 1 / 1 / 2; 50 min; typed 429; trip 500/32
- **500 Dub**, every 480, 1 bus, window 12:55-20:55
  - Tovačov, autobusová stanice → Olomouc, autobusové nádraží: ok; slots 12:55; exact / within 3 / all 1 / 1 / 3; 65 min; typed 234; trip 500/23
  - Olomouc, autobusové nádraží → Tovačov, autobusová stanice: ok; slots 14:30; exact / within 3 / all 3 / 3 / 5; 55 min; typed 329; trip 500/50
  - Tovačov, autobusová stanice → Olomouc, autobusové nádraží: FEWER; slots 16:05; exact / within 3 / all 1 / 1 / 5; 50 min; typed 424; trip 500/33
  - Olomouc, autobusové nádraží → Tovačov, autobusová stanice: ok; slots 17:05; exact / within 3 / all 1 / 1 / 3; 55 min; typed 4; trip 500/36
- **500 Charváty**, every 480, 1 bus, window 12:55-20:55
  - Olomouc, autobusové nádraží → Tovačov, autobusová stanice: ok; slots 12:55; exact / within 3 / all 1 / 1 / 5; 57 min; typed 234; trip 500/20
  - Tovačov, autobusová stanice → Olomouc, autobusové nádraží: ok; slots 14:30; exact / within 3 / all 1 / 1 / 2; 45 min; typed 329; trip 500/27
- **500 Kojetín**, every 240, 1 bus, window 15:00-19:00
  - Olomouc, autobusové nádraží → Kojetín, náměstí: ok; slots 15:00; exact / within 3 / all 1 / 1 / 5; 95 min; typed 119; trip 500/34
  - Kojetín, náměstí → Olomouc, autobusové nádraží: ok; slots 16:37; exact / within 3 / all 1 / 1 / 5; 63 min; typed 216; trip 500/41
- **500 Tovačov**, every 360, 1 bus, window 14:45-20:45
  - Tovačov, autobusová stanice → Olomouc, autobusové nádraží: ok; slots 14:45; exact / within 3 / all 1 / 1 / 3; 50 min; typed 104; trip 500/47
  - Olomouc, autobusové nádraží → Tovačov, autobusová stanice: ok; slots 15:45; exact / within 3 / all 2 / 2 / 4; 55 min; typed 164; trip 500/28

### 411 Lutín-Olšany u Prostějova-Olomouc

FTL, one bus all afternoon: Lutín 12:15 / 14:15, Olomouc 13:10, then hourly Bystročice shuttles 15:20-18:57. "411" every 480 with its real sequence. Off the pattern: 14:30 to Olšany, u parku (one way) and the 19:35. Olšany u Prostějova, u parku is the one owner check.

- **411**, every 480, 1 bus, window 12:15-20:15
  - Lutín, Sigma → Olomouc, autobusové nádraží: ok; slots 12:15; exact / within 3 / all 1 / 1 / 1; 45 min; typed 194; trip 411/409
  - Olomouc, autobusové nádraží → Lutín, Sigma: ok; slots 13:10; exact / within 3 / all 1 / 1 / 2; 40 min; typed 249; trip 411/410
  - Lutín, Sigma → Olomouc, autobusové nádraží: ok; slots 14:15; exact / within 3 / all 1 / 1 / 1; 45 min; typed 314; trip 411/411
  - Olomouc, autobusové nádraží → Bystročice, Žerůvky, kaplička: FEWER; slots 15:20; exact / within 3 / all 1 / 1 / 6; 33 min; typed 379; trip 411/412
  - Bystročice, Žerůvky, kaplička → Olomouc, Tržnice plocha: ok; slots 16:00; exact / within 3 / all 1 / 1 / 4; 25 min; typed 419; trip 411/413
  - Olomouc, Tržnice plocha → Bystročice, Žerůvky, kaplička: FEWER; slots 16:30; exact / within 3 / all 1 / 1 / 6; 22 min; typed 449; trip 411/414
  - Bystročice, Žerůvky, kaplička → Olomouc, Tržnice plocha: ok; slots 17:00; exact / within 3 / all 1 / 1 / 2; 20 min; typed 479; trip 411/415
  - Olomouc, Tržnice plocha → Bystročice, Žerůvky, kaplička: ok; slots 17:25; exact / within 3 / all 1 / 1 / 2; 22 min; typed 24; trip 411/416
  - Bystročice, Žerůvky, kaplička → Olomouc, Tržnice plocha: FEWER; slots 18:00; exact / within 3 / all 1 / 1 / 5; 25 min; typed 59; trip 411/417
  - Olomouc, Tržnice plocha → Bystročice, Žerůvky, kaplička: ok; slots 18:35; exact / within 3 / all 1 / 1 / 6; 22 min; typed 94; trip 411/418
  - Bystročice, Žerůvky, kaplička → Lutín, Sigma: not timed (empty, no stops on the way)

### 332001 Lipno nad Vltavou - České Budějovice - Brno - Olomouc

Coach RETROBUS Line, licence named Lipno - České Budějovice - Brno - Olomouc; on 15 Dec no trip reaches Lipno. Two roads, each its own Simutrans line every 480 at the real minutes: Olomouc 14:00 to Tábor and Tábor 6:20 back (2 coaches), and Prostějov 6:00 to České Budějovice and 15:30 back (2 coaches; Step 4 EMPTY by construction on the second leg of each, whose slot in the window stands for the real morning or afternoon trip). The Olomouc 11:46 - Pelhřimov and 16:30 back and the Olomouc - Vyškov trips are off the pattern; every stop of theirs is on these two lines.

- **332001**, every 480, 2 buses, window 14:00-22:00
  - Olomouc, Tržnice plocha → Tábor, autobusové nádraží: ok; slots 14:00; exact / within 3 / all 1 / 1 / 1; 255 min; typed 299
  - Tábor, autobusové nádraží → Olomouc, Tržnice plocha: EMPTY; slots 14:20(-); exact / within 3 / all 1 / 1 / 1; 248 min; typed 319
- **332001 České Budějovice**, every 480, 2 buses, window 6:00-14:00
  - Prostějov, autobusová stanice → České Budějovice, autobusové nádraží: ok; slots 6:00; exact / within 3 / all 1 / 1 / 1; 290 min; typed 299
  - České Budějovice, autobusové nádraží → Prostějov, Újezd: EMPTY; slots 7:30(-); exact / within 3 / all 1 / 1 / 1; 265 min; typed 389
  - Prostějov, Újezd → Prostějov, autobusová stanice: not timed (empty, no stops on the way)

### 332004 Lipno nad Vltavou - České Budějovice - Brno - Olomouc

On 15 December this coach runs only Brno – Kaplice and back (6:20 from Kaplice, 12:30 from Brno); it has no stop in okres Olomouc. It belongs to another sheet.

## Found in the data

- 332004 runs only Brno, ÚAN Zvonařka - Kaplice and back on 15 Dec: no stop in okres Olomouc (plan correction; its Czech ends are Brno and Kaplice).
- 332001: the Prostějov - České Budějovice trips never reach okres Olomouc; they stay on this sheet with the licence.
- 891923 (ARRIVA part of 923) runs on to Opava (Moravskoslezský kraj); on this sheet by its licence.
- 895061 (Olomouc, Náměstí Hrdinů - Velký Týnec, ARRIVA), planned on the Olomouc city sheet, has no version valid on 15 Dec (the dry run counted it on 10 Dec), and that sheet does not carry it.
- No trip lists a stop twice in a row and none is out of tariff order on this export; no `terminus_alias` is used.
- The 891348 trips 4 and 6 (Velký Týnec 15:15, Grygov 15:23) run on Tuesdays and Thursdays only; 890308 13, 890310 1 / 6, 890333 9 / 10 and 891350 5 / 10 run Mon, Wed, Fri only (not on the service day); 332001 41 / 44 run Mon-Thu.

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Vehicles: there is no vehicle record for these lines yet; every bus sequence and pairing above is read from the timetable alone.
- Guaranteed connections and timed hubs; stands.
- The trains of the Olomoucko row of the plan: not part of this design.
- The sheet page: the buses and 06_render were not run.

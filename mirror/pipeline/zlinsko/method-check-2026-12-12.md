# Method check, Zlínsko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026 (`cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip`), Tue 15 Dec 2026. Every licence of `scope.json` was read from the version valid on the day; the trip counts equal `scope.json` (several licences of one line together). Written by `authoring/write_method_check.py` from `data/derived/schedule.json` and the audit files.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 61 lines in `scope.json`: 49 with Simutrans lines; 520, 432, 535, 822955 and 824955 on the cards of 190, 425, 505 and 823955; 820811 drawn on the sheet of 721380; unmodelled 443, 515, 525, 592, 823952, 823975. 63 Simutrans lines, 103 buses.
- 143 timed legs: 136 pass Step 4 in their window, 7 do not: 430 430 Zlín, autobusové nádraží (FEWER), 431 431 Vizovice, náměstí (FEWER), 431 431 Vizovice, náměstí (FEWER), 505 505 + 535 Valašské Klobouky, autobusová stanice (FEWER), 505 505 + 535 Slavičín, Radnice (FEWER), 510 510 Zlín, autobusové nádraží (FEWER), 822990 822990 Brno, ÚAN Zvonařka (FEWER); each is explained under its line (outstation rate, or the window also holding the bus's own other legs).
- Coverage: 591 stops served 13:00-19:00, 565 on a line here, uncovered 26, each with a reason in `coverage_exceptions` (24 are on lines of the neighbouring sheets: Zlín · Otrokovice, Kroměřížsko, Uherskohradišťsko, Vsetínsko · Valašsko, or on the joint 820811 + 721380; two are single-trip town stops: Slavičín, železniční stanice and Zlín, Zimní lázně).
- branch_check: 1 flag (beyond 522; explained under 522). path_check: 22 slots on another road than the stop list, all named on their cards and below. passing_check: EACH WAY on 154, 130, 190, 165, 505, 192, 160, 410, 480, 506, 535, 532; ONE WAY on 510, 153, 170, 425, 430, 442, 472, 474, 503, 511, 520, 193, 432, 822990. Each is explained under its line.
- The longest stop list has 115 entries (190 + 520 evening; the limit is 255).
- No two Simutrans lines type the same real trip (checked: every slot of the day against the trips within 3 min). Every typed value is a real departure; afternoon repeats without a real bus are listed under their lines.
- No owner checks: every choice below is settled by a rule. No line of this sheet is in the save (`data/built.json` has no Zlínsko sheet; the plan counts 0 cards).
- Read in each line's own model hour (no hand window), 10 legs fail Step 4. They are kept at the real rate, as Orlickoústecko keeps 904 and 970: 152 (every 30 in the peak; Holešov is hourly from 16:35), 153 (peak extras 15:15 and 16:15), 421 (the shuttle's last round is 16:10), 430, 431, 505, 511 (the window also holds the bus's own other legs or outstation trips, as explained under each line), 000435 (a coach once a day; the repeat has no coach):
  - 152 152, from Holešov, železniční stanice: window 15:30-17:30, slots 15:35 16:05 16:35 17:05(-), real 15:35 16:05 16:35
  - 153 153, from Holešov, železniční stanice: window 14:20-16:20, slots 14:45 15:45, real 14:45 15:15 15:45 16:15
  - 421 421, from Vizovice, náměstí: window 15:30-17:30, slots 16:10 17:10(-), real 16:10
  - 430 430, from Zlín, autobusové nádraží: window 14:30-16:30, slots 14:55, real 14:30 14:55 16:10
  - 431 431, from Vizovice, náměstí: window 13:10-15:10, slots 13:10, real 13:10 13:55 14:45
  - 431 431, from Vizovice, náměstí: window 13:10-15:10, slots 14:45, real 13:10 13:55 14:45
  - 505 505 + 535, from Slavičín, Radnice: window 13:30-15:30, slots none, real 14:17 15:06
  - 511 511, from Valašské Klobouky, autobusová stanice: window 13:10-15:10, slots 14:40, real 13:10 13:40 14:40
  - 511 511, from Tichov, Kamenec: window 13:10-15:10, slots 14:54, real 13:13 14:02 14:18 14:54
  - 000435 000435, from Zlín, autobusové nádraží: window 15:30-17:30, slots 15:30(-), real none

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 160 | 120 | 3 | 2 | 2.5 (from 13:50) | 60 |
| 165 | 480 | 2 | 0.5 | 3.5 (from 13:00) | 95 |
| 170 | 120 | 3 | 2 | 3 (from 13:30) | 54 |
| 190 + 520 | 480 | 1 | 0.75 | 4 (from 13:30) | 60 |
| 190 + 520 evening | 480 | 1 | 0.75 | 4 (from 13:30) | 65 |
| 192 | 240 | 4 | 1.5 | 3.5 (from 13:00) | 63 |
| 152 | 30 | 3 | 4 | 4 (from 13:50) | 35 |
| 153 | 60 | 2 | 2 | 4 (from 13:20) | 35 |
| 154 | 480 | 2 | 0.75 | 4.5 (from 14:10) | 44 |
| 193 | 480 | 3 | 1 | 3.5 (from 13:20) | 50 |
| 193 Hostětín | 480 | 1 | 0.38 | 3.5 (from 13:20) | 12 |
| 522 | 480 | 2 | 0.75 | 3 (from 13:00) | 18 |
| 522 Řetechov | 480 | 1 | 0.38 | 3 (from 13:00) | 22 |
| 522 Valaška | 480 | 1 | 0.25 | 3 (from 13:00) | 25 |
| 122 | 480 | 2 | 0.75 | 2 (from 13:20) | 30 |
| 130 | 480 | 3 | 1 | 5 (from 13:40) | 72 |
| 421 | 60 | 1 | 2 | 3 (from 13:50) | 17 |
| 425 + 432 | 480 | 2 | 0.75 | 2.5 (from 13:20) | 30 |
| 432 + 425 | 480 | 2 | 0.75 | 2.5 (from 13:20) | 49 |
| 430 | 480 | 3 | 0.75 | 3 (from 14:10) | 50 |
| 431 | 480 | 1 | 0.88 | 5 (from 13:10) | 22 |
| 431 Lázeňská | 480 | 1 | 0.75 | 5 (from 13:10) | 4 |
| 410 | 160 | 1 | 0.75 | 4 (from 13:50) | 48 |
| 410 Ludkovice, hájenka | 160 | 1 | 0.75 | 4 (from 13:50) | 40 |
| 411 | 480 | 1 | 0.5 | 2 (from 13:10) | 30 |
| 532 | 480 | 1 | 0.5 | 2 (from 15:20) | 53 |
| 440 | 480 | 1 | 0.5 | 1.5 (from 14:10) | 41 |
| 442 | 480 | 1 | 1.25 | 4.5 (from 13:00) | 10 |
| 442 Zlín | 480 | 1 | 0.5 | 4.5 (from 13:00) | 31 |
| 445 | 480 | 1 | 0.5 | 2 (from 13:00) | 10 |
| 456 | 480 | 1 | 0.25 | 1 (from 13:00) | 22 |
| 460 | 480 | 1 | 0.5 | 1 (from 13:00) | 60 |
| 471 | 480 | 1 | 0.5 | 2 (from 15:40) | 50 |
| 472 | 480 | 1 | 0.25 | 2.5 (from 13:40) | 38 |
| 473 | 480 | 2 | 0.75 | 3 (from 13:00) | 34 |
| 474 | 480 | 1 | 0.25 | 2.5 (from 13:20) | 53 |
| 474 Prusinky | 480 | 1 | 0.25 | 2.5 (from 13:20) | 37 |
| 480 | 120 | 1 | 3 | 3 (from 13:30) | 15 |
| 500 | 480 | 3 | 1 | 2 (from 13:10) | 75 |
| 501 | 480 | 1 | 0.25 | 1.5 (from 13:00) | 45 |
| 503 | 480 | 3 | 1 | 3.5 (from 13:10) | 34 |
| 504 | 480 | 2 | 0.75 | 2.5 (from 13:00) | 42 |
| 505 + 535 | 480 | 2 | 1 | 4 (from 13:00) | 60 |
| 535 + 505 | 480 | 1 | 0.5 | 4 (from 13:00) | 65 |
| 505 Štítná | 480 | 1 | 0.25 | 4 (from 13:00) | 36 |
| 506 | 480 | 3 | 0.75 | 4 (from 13:00) | 32 |
| 506 Bohuslavice | 480 | 1 | 0.25 | 4 (from 13:00) | 13 |
| 510 | 480 | 2 | 0.75 | 2.5 (from 13:50) | 70 |
| 511 | 480 | 1 | 0.75 | 3 (from 13:00) | 14 |
| 511 Újezd | 480 | 1 | 0.38 | 3 (from 13:00) | 32 |
| 516 | 480 | 1 | 0.75 | 2.5 (from 14:20) | 23 |
| 521 | 480 | 3 | 0.88 | 2.5 (from 13:30) | 54 |
| 523 | 480 | 1 | 0.5 | 4 (from 13:30) | 9 |
| 523 Divnice | 480 | 1 | 0.5 | 4 (from 13:30) | 8 |
| 000435 | 480 | 3 | 0.25 | 0 (from 13:00) | 370 |
| 001735 | 240 | 2 | 0.5 | 1 (from 14:30) | 90 |
| 822990 | 480 | 1 | 0.25 | 1 (from 13:00) | 110 |
| 824990 | 480 | 1 | 0.38 | 1 (from 13:40) | 165 |
| 823955 | 60 | 4 | 2 | 2 (from 14:10) | 92 |
| 820823 | 360 | 1 | 0.33 | 0.5 (from 13:00) | 100 |
| 823995 | 480 | 1 | 0.25 | 0.5 (from 13:00) | 165 |
| 823971 | 480 | 1 | 0.25 | 0.5 (from 14:00) | 171 |
| 827971 | 480 | 1 | 0.38 | 1.5 (from 13:50) | 173 |

## Buses that change line

Read: Navaznosti.txt of every licence (an "M" row is a through bus only with "bez přestupu"; plain "navazuje" rows are connections), arrivals of one line followed by departures of another at every terminus of the sheet (0 – 20 min, one to one), stops where one line only arrives and another only leaves, and `cr-plan/data/derived/interline.json`. Zlín, autobusové nádraží is a hub where some line leaves within 20 min of every arrival; there a pair counts only with an M row.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 190 → 520 | Luhačovice, autobusová stanice | In the afternoon 190 only arrives from Uherský Brod (15:05, 16:00, 16:39, 18:35, 19:35) and 520 only leaves for Zlín 0 – 10 min later; 190 runs 5 times Zlín → UB and once back. | Yes: 190 + 520 and 190 + 520 evening, 1 bus each, every 480. |
| 505 ⇄ 535 | Slavičín, Radnice / Lukšín | 505 arrives 14:30, 14:52, 15:57, 18:08, 535 leaves 14:35, 15:00, 16:00, 18:10; 535 arrives 15:00, 16:56, 19:00, 505 leaves 15:01, 17:02, 19:00. Same carrier; at Slavičín 505 ends and 535 starts. | Yes: 505 + 535 (2 buses), 535 + 505 (1 bus). |
| 425 ⇄ 432 | Hrobice, restaurace; Ostrata, horní zastávka | 425 arrives Hrobice 12:48, 14:14, 15:03, 432 leaves 12:55, 14:15, 15:06 (3 of 3); 432 arrives Ostrata 13:34, 14:00, 16:54, 425 leaves 13:50, 14:45, 17:10. | Yes: two rings, 2 buses each. |
| 820811 ⇄ 721380 | Hulín, náměstí | M rows "bez přestupu": 820811 trips 4, 5, 6 → 721380 trips 3, 8, 5 (afternoon), waits 1 min; morning 721380 2, 4 → 820811 1, 3. | Yes, on the sheet of 721380 (more stops): to the coordinator. |
| 440 ⇄ 443 | Držková, točna | 440 arrives 19:28, 443 leaves 19:30; 443 arrives 20:54, 440 leaves 20:55. Evening only, twice. | No: a sentence on the card of 440. |
| 822955, 824955 → 823955 | Zlín, Brno | Not a through bus: two single trips of another carrier on the same hourly coach. | Read into the 823955 legs. |
| 190 → 535 | Luhačovice | UB 15:05 arrives 15:30, 535 leaves 15:35. Once. | No. |
| 506 → 505, 511 → 521, 506 → 193 | Valašské Klobouky, Slavičín, Lukšín | 3 of 7, 3 of 5, 3 of 9 with waits 3 – 20 min, at hubs where other lines fit as well; no M row. | No. |
| 823153 → 823150, 823955 → 823150, 823150 → 823152, 823152 → 771251 | Zlín, Holešov | interline T-candidates, one way, 5 – 17 min at the Zlín hub and Holešov station; no M row. | No (823150 and 771251 are on Kroměřížsko). |
| 771160 → 771161, 777250 → 827152, 947110 → 824500, 824500 → 947120, 947620 → 827130, 823971 → 824122 | Otrokovice, Holešov, Vizovice, Vsetín | Single M rows, most "navazuje" (connections); 771160 trip 14 → 771161 (morning 13:15 Zlín → Otrokovice, then to Nová Dědina) is one trip. | No. |
| 823955 → Brno lines | Brno, ÚAN Zvonařka | T-candidates 3 – 20 min with 729074, 727602, 728106, 726109, 738044, 725108, 729108. | No: chance at the terminal. |

## Line by line

### 160 Kroměříž-Tlumačov-Otrokovice-Zlín

Zlín → Kroměříž 12:50 (by Bělov), 13:15 (only to Otrokovice), 14:25, 15:25, 16:10, 17:25 (by Bělov), 18:25, 20:40; Kroměříž → Zlín 12:30, 14:15, 14:45, 15:40, 16:40, then 22:15. Hourly at Zlín :25 / Kroměříž :40 fails Step 4 in every two-hour window (Zlín 16:10 is 15 min early, Kroměříž 14:15 / 14:45 straddle :40). The passing pattern with the most exact trips is every 120 with Zlín :25 odd / :10 even and Kroměříž :40 hourly, window 15:00 – 17:00; 3 buses. Passing check EACH WAY at Zlín: Kroměříž 12:30, 14:15, 14:45 and Zlín 13:15, 14:25, 18:25 are off the pattern (named on the card). Afternoon slots with no real bus: Zlín 14:10, 18:10, Kroměříž 13:40, 17:40, 18:40; the Zlín 17:25 slot is the real 17:25 by Bělov (named on the card).

- **160**, every 120, 3 buses, window 15:00-17:00
  - Zlín, autobusové nádraží → Kroměříž, autobusové nádraží: ok; slots 15:25 16:10, real 15:25 16:10; exact / within 3 / all 3 / 3 / 14; 59 min; typed 24 69
  - Kroměříž, autobusové nádraží → Zlín, autobusové nádraží: ok; slots 15:40 16:40, real 15:40 16:40; exact / within 3 / all 3 / 3 / 14; 60 min; typed 39 99

### 165 Kroměříž-Otrokovice-Babice-Uherské Hradiště

Kroměříž → Uherské Hradiště 12:00, 13:00, 13:35 (by teplárna and pneumatikárna); Uherské Hradiště → Kroměříž 12:00, 13:40 (by pneumatikárna), 14:45 (by Tlumačov), 15:50; short trips Kroměříž – Otrokovice – Napajedla and Otrokovice – Napajedla, hospodářská škola. Three buses go out and come back; the pneumatikárna round (13:35 out, 13:40 back) is run by two different buses and every stop of it is on 160 and lines of three neighbouring sheets, so it is off the pattern (Step 8). Every 480 with Kroměříž 12:00, 13:00 and Uherské Hradiště 14:45, 15:50, exact, 2 buses, window 12:30 – 16:30. Passing check EACH WAY at Baťov: the short trips and the pneumatikárna round. path_check: the 15:50 slot goes by Bělov and Otrokovice, pošta (named on the card).

- **165**, every 480, 2 buses, window 12:30-16:30
  - Kroměříž, autobusové nádraží → Uherské Hradiště, autobusové nádraží: ok; slots 13:00, real 13:00; exact / within 3 / all 2 / 2 / 2; 95 min; typed 179 239
  - Uherské Hradiště, autobusové nádraží → Kroměříž, autobusové nádraží: ok; slots 14:45 15:50, real 14:45 15:50; exact / within 3 / all 2 / 2 / 4; 75 min; typed 344 409

### 170 Uherské Hradiště-Babice-Zlín

Uherské Hradiště → Zlín :15 hourly 12:15 – 16:15 (12:45, 13:15; 14:05 a fast bus), 17:20, 18:18; Zlín → Uherské Hradiště 12:00, 14:20 (by Staré Město, Tovární), 14:45, 15:25, 16:20, 17:20, 18:10, 19:10. Hourly at Zlín fails in every window (15:25 against 16:20). Every 120 with Uherské Hradiště :15 hourly and Zlín :25 odd / :20 even passes in 15:00 – 17:00 (search: the most exact of the passing patterns), 3 buses. Passing check ONE WAY at Zlín: Uherské Hradiště 12:45, 14:05 and Zlín 14:45, 17:20, 18:10 off the pattern. Afternoon slots without a real bus within 3 min: Zlín 13:25, 17:25 (17:20 is 5 min off), 18:20 (18:10), Uherské Hradiště 17:15 (17:20).

- **170**, every 120, 3 buses, window 15:00-17:00
  - Uherské Hradiště, autobusové nádraží → Zlín, autobusové nádraží: ok; slots 15:15 16:15, real 15:15 16:15; exact / within 3 / all 5 / 6 / 17; 52 min; typed 14 74
  - Zlín, autobusové nádraží → Uherské Hradiště, autobusové nádraží: ok; slots 15:25 16:20, real 15:25 16:20; exact / within 3 / all 4 / 4 / 14; 54 min; typed 24 79

### 190 Uherský Brod-Luhačovice-Zlín

Switching at Luhačovice, autobusová stanice: in the afternoon 190 only arrives there from Uherský Brod (15:05, 16:00, 16:39, 18:35, 19:35) and 520 only leaves for Zlín 0 to 10 min later (15:05, 16:05, 16:45, 18:45, 20:20); 190 runs from Zlín to Uherský Brod five times and back to Zlín once. Following the chains (Zlín 14:30 → UB 15:14 → 15:40 → Luhačovice 16:00 → 520 16:05 → Zlín 16:50 → 17:00 → UB 18:00 → 18:15 → 18:35 → 18:45; UB 14:45 → 15:05 → 520 15:05 → Zlín 15:55 → 17:35 → UB 18:40 → 19:10 → 19:35 → 520 20:20 → Zlín 21:00 → 21:30 → UB 22:28) gives two one-bus circuits every 480, every slot a real trip. Off the pattern (stops on the circuits): UB 13:00 → Zlín, Zlín 13:45 and 15:20 → UB, Zlín 15:00 → Luhačovice, UB 15:05 and 16:20 → Luhačovice, Luhačovice 14:40 and 19:40 → UB, Slovácké strojírny 14:00. The evening circuit's Zlín 21:30 repeats at 13:30, 15 min before the real 13:45. Passing check EACH WAY at Újezdec: these trips. Interline also listed 190 → 535 once (UB 15:05, Luhačovice 15:30 → 535 15:35): once, not modelled.

- **190 + 520**, every 480, 1 bus, window 14:00-19:00
  - Zlín, autobusové nádraží → Uherský Brod, dopravní terminál: ok; slots 14:30, real 14:30 15:20; exact / within 3 / all 1 / 1 / 5; 44 min; typed 329
  - Uherský Brod, dopravní terminál → Luhačovice, autobusová stanice: ok; slots 15:40, real 15:40 16:20; exact / within 3 / all 1 / 1 / 3; 20 min; typed 399
  - Luhačovice, autobusová stanice → Zlín, autobusové nádraží: ok; slots 16:05, real 16:05; exact / within 3 / all 1 / 1 / 3; 45 min; typed 424
  - Zlín, autobusové nádraží → Uherský Brod, dopravní terminál: ok; slots 17:00, real 17:00; exact / within 3 / all 1 / 1 / 1; 60 min; typed 479
  - Uherský Brod, dopravní terminál → Luhačovice, autobusová stanice: ok; slots 18:15, real 18:15; exact / within 3 / all 2 / 2 / 3; 20 min; typed 74
  - Luhačovice, autobusová stanice → Zlín, autobusové nádraží: ok; slots 18:45, real 18:45; exact / within 3 / all 1 / 1 / 2; 45 min; typed 104
- **190 + 520 evening**, every 480, 1 bus, window 14:30-19:30
  - Uherský Brod, dopravní terminál → Luhačovice, autobusová stanice: ok; slots 14:45, real 14:45 15:05; exact / within 3 / all 1 / 1 / 9; 20 min; typed 344
  - Luhačovice, autobusová stanice → Zlín, autobusové nádraží: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 2; 50 min; typed 364
  - Zlín, autobusové nádraží → Uherský Brod, dopravní terminál: ok; slots 17:35, real 17:35; exact / within 3 / all 1 / 1 / 1; 65 min; typed 34
  - Uherský Brod, dopravní terminál → Luhačovice, autobusová stanice: ok; slots 19:10, real 19:10; exact / within 3 / all 1 / 1 / 3; 25 min; typed 129
  - Luhačovice, autobusová stanice → Zlín, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 40 min; typed 199. Stands for the real 20:20
  - Zlín, autobusové nádraží → Uherský Brod, dopravní terminál: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 58 min; typed 269. Stands for the real 21:30

### 520 Luhačovice-Dolní Lhota-Zlín

On the card of 190 (190 + 520). Its own afternoon trips besides the circuit legs: Luhačovice 14:15 to Zlín, Zlín 17:15 to Zahradní čtvrť, short trips to Dolní Lhota (16:45, back 14:12, 17:10). Passing check ONE WAY at Pozlovice, Nad přehradou: these.


### 192 Uherský Brod-Velký Ořechov-Zlín

Zlín → Uherský Brod 13:25, 14:05 (fast), 14:25 (round Kelníky), 15:20, 16:20, 17:20, 18:30; Uherský Brod → Zlín 14:10, 14:55, 15:40, 17:20, 18:45; three road variants. Hourly fails at Uherský Brod in every window. In its model hour 14:00 – 16:00 every 240 with three slots each way is exact (Zlín 14:05, 14:25, 15:20; UB 14:10, 14:55, 15:40), the most exact passing pattern; 4 buses. The Zlín leg takes the road of the 14:25 round Kelníky (Kelníky has no other line here), the UB leg the 14:10. Passing check EACH WAY at Částkov: Zlín 13:25, 16:20, 17:20 and UB 16:20 (to Velký Ořechov), 17:20, 18:45 off the pattern. Afternoon slots without a real bus: Zlín 18:05, 18:25, UB 18:10, 18:55 (the 240 repeats).

- **192**, every 240, 4 buses, window 14:00-16:00
  - Zlín, autobusové nádraží → Uherský Brod, dopravní terminál: ok; slots 14:05 14:25 15:20, real 14:05 14:25 15:20; exact / within 3 / all 4 / 4 / 15; 63 min; typed 64 84 139
  - Uherský Brod, dopravní terminál → Zlín, autobusové nádraží: ok; slots 14:10 14:55 15:40, real 14:10 14:55 15:40; exact / within 3 / all 4 / 4 / 15; 55 min; typed 69 114 159

### 152 Zlín-Fryšták-Lukoveček-Přílepy-Holešov

Zlín :15 / :45 every 30 from 14:15 to 17:45 (no 13:45; hourly after), Holešov :05 / :35 to 16:35, then 17:35, 18:35. Every 30 exact in 15:00 – 17:00, 3 buses. Afternoon slots without a real bus: Zlín 13:45, 18:15, Holešov 13:05, 17:05, 18:05 (the half-hourly peak pattern repeats; outside the peak the line is hourly). Interline candidates at Zlín (425 → 152 6 of 6, 0 to 16 min) are chance at the hub: no M row, waits vary.

- **152**, every 30, 3 buses, window 15:00-17:00
  - Zlín, autobusové nádraží → Holešov, železniční stanice: ok; slots 15:15 15:45 16:15 16:45, real 15:15 15:45 16:15 16:45; exact / within 3 / all 21 / 21 / 24; 33 min; typed 14
  - Holešov, železniční stanice → Zlín, autobusové nádraží: ok; slots 15:05 15:35 16:05 16:35, real 15:05 15:35 16:05 16:35; exact / within 3 / all 19 / 19 / 22; 35 min; typed 4

### 153 Zlín-Racková-Žeranovice-Holešov

Holešov → Zlín :45 hourly (12:45 – 15:45, 17:45, 18:45; extra 15:15, 16:15, no 16:45); Zlín → Holešov :35 hourly (extra 15:05); short trip to Žeranovice 14:05 / 14:29. Hourly exact in 13:30 – 15:30, 2 buses. The Zlín leg takes the road of the 13:35 round Čepkov and Mladcová, hřiště (the 14:35, 15:05 and 17:35 skip it). Passing check ONE WAY: the extras and the Žeranovice short. Afternoon slot without a real bus: Holešov 16:45.

- **153**, every 60, 2 buses, window 13:30-15:30
  - Zlín, autobusové nádraží → Holešov, železniční stanice: ok; slots 13:35 14:35, real 13:35 14:35 15:05; exact / within 3 / all 10 / 10 / 16; 35 min; typed 34
  - Holešov, železniční stanice → Zlín, autobusové nádraží: ok; slots 13:45 14:45, real 13:45 14:45 15:15; exact / within 3 / all 12 / 12 / 17; 35 min; typed 44

### 154 Zlín-Malenovice-Holešov

Many variants. Zlín → Lechotice 14:25 (straight), 15:20 and 15:45, 16:45, 18:40 (by Míškovice, the last three also by Hostišová); Lechotice → Zlín 12:30, 13:30, 14:50, 16:33 (by Míškovice), 17:30, 19:25; shorts to Míškovice and Mysločovice; Holešov – Lechotice 12:55, 15:45, back 15:00. Hourly at Zlín :45 / Lechotice :30 fails Step 4 in every window (no 17:45, no 15:30 / 18:30). Every 480 with the three late-afternoon rounds, exact, 2 buses (the 15:45 bus turns at Lechotice in 1 min as the real one). The Holešov branch (2 out, 1 back) is off the pattern; its stops are on 155 (Kroměřížsko). Passing check EACH WAY at Mysločovice: the shorts, the Holešov branch and the early trips. path_check: the 16:33 goes by Míškovice and Hostišová (named).

- **154**, every 480, 2 buses, window 15:30-19:30
  - Zlín, autobusové nádraží → Lechotice: ok; slots 15:45 16:45 18:40, real 15:45 16:45 18:40; exact / within 3 / all 3 / 3 / 7; 44 min; typed 99 404 464
  - Lechotice → Zlín, autobusové nádraží: ok; slots 16:33 17:30 19:25, real 16:33 17:30 19:25; exact / within 3 / all 3 / 3 / 10; 30 min; typed 29 144 452

### 193 Slavičín-Šanov-Bojkovice

Slavičín → Bojkovice 13:40 and 15:10 (round Kochavec), 14:30 (by Zeveta), 16:10 from Radnice and 17:10 (round Divnice), 19:10; Bojkovice → Slavičín 14:15, 15:15, 15:50, 17:20, 18:10. At Slavičín every 120 (:10 / :12) passes, at Bojkovice no interval also passing there except every 160; the 480 row with the four afternoon trips each way is exact (8 exact against 6 for every 120), 3 buses. The Slavičín leg follows the 15:10 through Kochavec (its only other service is the morning); the others go by Zeveta and Divnice (path_check; Divnice is on 523 Divnice, Zeveta on the Bojkovice leg). Hostětín, obecní úřad has only the 13:45 / 13:58 round: 193 Hostětín, every 480, 1 bus. Passing check ONE WAY at Bojkovice, u lékárny. M row 5 → 6 at Rokytnice is inside 193 (a morning trip cut in two).

- **193**, every 480, 3 buses, window 14:00-18:00
  - Slavičín, Lukšín → Bojkovice, železniční stanice: ok; slots 14:33 15:10 16:08 17:10, real 14:33 15:10 16:08 17:10; exact / within 3 / all 4 / 4 / 8; 50 min; typed 9 332 369 427
  - Bojkovice, železniční stanice → Slavičín, Lukšín: ok; slots 14:15 15:15 15:50 17:20, real 14:15 15:15 15:50 17:20; exact / within 3 / all 4 / 4 / 7; 37 min; typed 19 314 374 409
- **193 Hostětín**, every 480, 1 bus, window 13:30-14:30
  - Bojkovice, Zeveta → Hostětín, obecní úřad: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 1; 11 min; typed 284
  - Hostětín, obecní úřad → Bojkovice, železniční stanice: ok; slots 13:58, real 13:58; exact / within 3 / all 1 / 1 / 2; 12 min; typed 297
  - Bojkovice, železniční stanice → Bojkovice, Zeveta: not timed (empty, no stops on the way)

### 522 Luhačovice-Podhradí-Luhačovice,Řetechov

Luhačovice – Podhradí: towards Podhradí past the bus station 13:45, 14:47, 15:40, 16:40, 17:40, 18:25; back from Podhradí 13:30, 14:05, 16:00 (from Řetechov), 18:00, 19:00; Řetechov and Valaška trips 14:03 – 15:00. Hourly fails (no 17:00 from Podhradí). Every 480: past the bus station 15:40, 16:40, 17:40 and Podhradí 16:00, 18:00, 19:00, exact, 2 buses. Řetechov / Pozlovice, PV ZD and Valaška have no other afternoon bus: 522 Řetechov and 522 Valaška, one real round each, 1 bus each. branch_check "beyond" on the knot leg: the 14:35 from Valaška, which 522 Valaška types.

- **522**, every 480, 2 buses, window 15:30-19:30
  - Luhačovice, Zahradní čtvrť → Podhradí: ok; slots 15:35 16:35 17:35, real 15:35 16:35 17:35 18:20; exact / within 3 / all 4 / 4 / 12; 17 min; typed 34 394 454
  - Podhradí → Luhačovice, Zahradní čtvrť: ok; slots 16:00 18:00 19:00, real 16:00 18:00 19:00; exact / within 3 / all 3 / 3 / 10; 18 min; typed 59 119 419
- **522 Řetechov**, every 480, 1 bus, window 13:30-15:00
  - Luhačovice, Zahradní čtvrť → Luhačovice, Řetechov: ok; slots 14:03, real 14:03; exact / within 3 / all 1 / 1 / 3; 22 min; typed 302
  - Luhačovice, Řetechov → Luhačovice, autobusová stanice: ok; slots 14:27, real 14:27; exact / within 3 / all 1 / 1 / 5; 15 min; typed 326
  - Luhačovice, autobusová stanice → Luhačovice, Zahradní čtvrť: not timed (empty, no stops on the way)
- **522 Valaška**, every 480, 1 bus, window 13:30-15:30
  - Podhradí → Luhačovice, Valaška: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 2; 20 min; typed 304
  - Luhačovice, Valaška → Podhradí: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 2; 25 min; typed 334

### 122 Luhačovice-Vizovice-Vsetín

Vizovice → Luhačovice 12:15, 13:25, 14:25, 16:05 (to Zahradní čtvrť); Luhačovice → Vizovice 12:15, 13:20, 15:17 (from Zahradní čtvrť). No interval passes. Every 480 with the three trips each way, exact, 2 buses (Luhačovice 13:20 → 13:49 → 14:25 → 14:53 → 15:17 → 15:50 → 16:05 is one bus). M row 823971 trip 2 → 824122 at Vizovice is a connection ("navazuje"), not a through bus.

- **122**, every 480, 2 buses, window 12:00-16:30
  - Luhačovice, autobusová stanice → Vizovice, náměstí: ok; slots 12:15 13:20 15:25, real 12:15 13:20 15:25; exact / within 3 / all 3 / 3 / 7; 29 min; typed 194 259 384
  - Vizovice, náměstí → Luhačovice, autobusová stanice: ok; slots 13:25 14:25 16:05, real 12:15 13:25 14:25 16:05; exact / within 3 / all 3 / 3 / 6; 30 min; typed 264 324 424

### 130 Zlín-Všemina-Vsetín

Through Zlín 12:00, 13:20, 14:20, 15:30, 17:25, 18:05, 19:55 and Vsetín 12:15, 13:00, 13:55, 14:45, 16:10, 19:00; shorts to Všemina, Liptál and Slušovice – Všemina. Every 60 fails at Vsetín (13:55 / 14:45). Every 480 with the four afternoon rounds each way (Zlín 13:20 – 17:25, Vsetín 13:00 – 16:10), exact, 3 buses. The shorts serve only stops of the through road; they are off the pattern (Step 8). Passing check EACH WAY at Slušovice, Dlouhá: those shorts. path_check: 13:20 by Želechovice, střed and 15:30 / 16:10 by Lípa (two roads, named on the card). M row 827130 → 947640 at Vsetín and 947620 → 827130 (once) are connections or a single morning trip.

- **130**, every 480, 3 buses, window 13:00-17:30
  - Zlín, autobusové nádraží → Vsetín, dopravní terminál: ok; slots 13:20 14:20 15:30 17:25, real 13:20 14:20 15:30 17:25; exact / within 3 / all 4 / 4 / 13; 72 min; typed 24 259 319 389
  - Vsetín, dopravní terminál → Zlín, autobusové nádraží: ok; slots 13:00 13:55 14:45 16:10, real 13:00 13:55 14:45 16:10; exact / within 3 / all 4 / 4 / 12; 69 min; typed 239 294 344 429

### 421 Zlín-Vizovice-Chrastěšov-Ublo

Shuttle Vizovice :10 – Ublo :30 (one bus, 12:10 – 16:30; 14:05 earlier), plus Zlín 12:03, 13:20, 15:45 and Ublo 14:30 to Zlín. Every 60 exact in 15:00 – 17:00, 1 bus. The Zlín trips are off the pattern; between Zlín and Vizovice their stops are on 500 / 510. Afternoon slots without a real bus: Vizovice 13:10, 17:10, 18:10, Ublo 13:30, 17:30, 18:30 (the shuttle does not run every hour).

- **421**, every 60, 1 bus, window 15:00-17:00
  - Vizovice, náměstí → Ublo, MŠ: ok; slots 15:10 16:10, real 15:10 16:10; exact / within 3 / all 7 / 7 / 12; 17 min; typed 9
  - Ublo, MŠ → Vizovice, náměstí: ok; slots 15:30 16:30, real 15:30 16:30; exact / within 3 / all 7 / 7 / 13; 17 min; typed 29

### 425 Zlín-Hvozdná-Ostrata-Hrobice-Slušovice

Switching at Hrobice and Ostrata: 425 arrives Hrobice 12:48, 14:14, 15:03 and 432 leaves 12:55, 14:15, 15:06 (3 of 3); 432 arrives Ostrata 13:34, 14:00, 16:54 and 425 leaves 13:50, 14:45, 17:10. Two rings, each one Simutrans line every 480, every slot a real trip: 425 + 432 (Zlín 12:20, 13:45, 14:30 by Hvozdná, back by Slušovice), 432 + 425 (Zlín 12:45, 13:30, 16:15 by Slušovice, back by Hvozdná), 2 buses each. Off the pattern on the same roads: 425 Zlín – Ostrata 16:40, 18:30, 20:15 and back 19:00, 20:45, Hrobice 15:10, Zlín 15:50 to Slušovice, Slušovice 12:30 (passing check ONE WAY at Želechovice, křižovatka). Window of 432 + 425 13:30 – 17:30: the Ostrata leg also counts the 15:15 from Hrobice, off the pattern.

- **425 + 432**, every 480, 2 buses, window 12:00-15:30
  - Zlín, autobusové nádraží → Hrobice, restaurace: ok; slots 12:20 13:45 14:30, real 12:20 13:45 14:30; exact / within 3 / all 3 / 3 / 9; 29 min; typed 199 284 329
  - Hrobice, restaurace → Zlín, autobusové nádraží: ok; slots 12:55 14:15 15:06, real 12:55 13:39 14:15 15:06; exact / within 3 / all 3 / 3 / 6; 30 min; typed 234 314 365
- **432 + 425**, every 480, 2 buses, window 13:30-17:30
  - Zlín, autobusové nádraží → Ostrata, horní zastávka: ok; slots 13:30 16:15, real 13:30 16:15; exact / within 3 / all 3 / 3 / 3; 49 min; typed 224 269 434
  - Ostrata, horní zastávka → Zlín, autobusové nádraží: ok; slots 13:50 14:45 17:10, real 13:50 14:45 15:15 17:10; exact / within 3 / all 4 / 4 / 12; 25 min; typed 9 289 344

### 432 Zlín-Slušovice-Hrobice-Ostrata

On the card of 425. Off the pattern: Ostrata 13:35 to Zlín and Zlín 14:30 to Hrobice. path_check on 425 + 432: the 14:15 from Hrobice skips Březová (named).


### 430 Zlín-Hrobice-Podkopná Lhota

Outstation: buses sleep at Podkopná Lhota (first trips 4:25 – 6:45 start there). Read at Podkopná Lhota 13:00 – 19:00: out from Zlín 14:10, 14:30, 14:55, 16:10, 16:50, 18:50 (6), back 14:55, 16:00, 17:45 to Zlín plus 15:15 and 19:45 to Slušovice (5). At the inbound rate: Zlín 14:10, 14:55, 16:50 whose buses turn at once, and back 14:55, 16:00, 17:45; 3 buses (one running time for both roads). Zlín 14:30, 16:10, 18:50 end there for the night (no plates to confirm). Step 4 FEWER on the Zlín leg is this. path_check: 14:55 and 16:00 by Klečůvka (two roads, named).

- **430**, every 480, 3 buses, window 14:00-18:00
  - Zlín, autobusové nádraží → Podkopná Lhota, Moravan: FEWER; slots 14:10 14:55 16:50, real 14:10 14:30 14:55 16:10 16:50; exact / within 3 / all 3 / 3 / 11; 50 min; typed 309 354 469
  - Podkopná Lhota, Moravan → Zlín, autobusové nádraží: ok; slots 14:55 16:00 17:45, real 14:55 16:00 17:45; exact / within 3 / all 3 / 3 / 10; 43 min; typed 44 354 419

### 431 Slušovice-Zádveřice-Raková-Vizovice

One bus 13:10 – 15:19 (Raková, Slušovice, Zádveřice railway stop) and one on the Lázeňská točna shuttle; Vizovice 16:10 and 16:47 to the railway stop come back without passengers and are off the pattern. Every 480 with the bus as it runs, 1 bus each. Step 4 FEWER on the Raková and Jednota legs: the window counts the bus's own next legs (13:55 and 14:45 also pass Raková and Zádveřice), each typed on its own leg. M rows with trains at Zádveřice are connections.

- **431**, every 480, 1 bus, window 13:00-15:30
  - Vizovice, náměstí → Zádveřice-Raková, Raková: FEWER; slots 13:10, real 13:10 13:55 14:45; exact / within 3 / all 1 / 1 / 8; 11 min; typed 249
  - Zádveřice-Raková, Raková → Vizovice, náměstí: ok; slots 13:25, real 13:25; exact / within 3 / all 1 / 1 / 5; 11 min; typed 264
  - Vizovice, náměstí → Slušovice, Dlouhá: ok; slots 13:55, real 13:55; exact / within 3 / all 1 / 1 / 3; 22 min; typed 294
  - Slušovice, Dlouhá → Vizovice, náměstí: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 3; 14 min; typed 319
  - Vizovice, náměstí → Zádveřice-Raková, Zádveřice, Jednota: FEWER; slots 14:45, real 13:10 13:55 14:45; exact / within 3 / all 1 / 1 / 10; 17 min; typed 344
  - Zádveřice-Raková, Zádveřice, Jednota → Zádveřice-Raková, Zádveřice, Jednota: ok; slots 15:09, real 14:51 15:09; exact / within 3 / all 1 / 1 / 4; 10 min; typed 368
  - Zádveřice-Raková, Zádveřice, Jednota → Vizovice, náměstí: not timed (empty, no stops on the way)
- **431 Lázeňská**, every 480, 1 bus, window 13:30-16:30
  - Vizovice, náměstí → Vizovice, Lázeňská točna: ok; slots 13:55 14:45 15:55, real 13:55 14:45 15:55; exact / within 3 / all 3 / 3 / 7; 4 min; typed 294 344 414
  - Vizovice, Lázeňská točna → Vizovice, náměstí: ok; slots 14:05 14:55 15:59, real 14:05 14:55 15:59; exact / within 3 / all 3 / 3 / 7; 4 min; typed 304 354 418

### 410 Luhačovice-Ludkovice-Provodov-Zlín

Two roads: by Provodov (Zlín 13:00, 15:40, 18:20; Luhačovice 12:30, 13:50, 14:45, 19:35) and by Ludkovice, hájenka (Zlín 14:35; Luhačovice 15:40, 18:20). Zlín 13:00 / 15:40 / 18:20 and Luhačovice 15:40 / 18:20 are 160 min apart. Each road is one bus every 160, exact at 13:00, 15:40, 18:20, 14:45 (Provodov) and 14:35, 15:40, 18:20 (hájenka); ghosts: Luhačovice 17:25 and Zlín 17:15. Every 160 passes Step 4 with more exact trips than any divisor of 60. Passing check EACH WAY at Zlín: the shorts to Ludkovice and Provodov and Luhačovice 12:30, 13:50.

- **410**, every 160, 1 bus, window 14:30-16:30
  - Zlín, autobusové nádraží → Luhačovice, autobusová stanice: ok; slots 15:40, real 15:40; exact / within 3 / all 3 / 3 / 9; 45 min; typed 79
  - Luhačovice, autobusová stanice → Zlín, autobusové nádraží: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 6; 48 min; typed 24
- **410 Ludkovice, hájenka**, every 160, 1 bus, window 14:30-16:30
  - Zlín, autobusové nádraží → Luhačovice, autobusová stanice: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 2; 40 min; typed 14
  - Luhačovice, autobusová stanice → Zlín, autobusové nádraží: ok; slots 15:40, real 15:40; exact / within 3 / all 2 / 2 / 3; 40 min; typed 79

### 411 Luhačovice-Ludkovice-Provodov-Zlín

Zlín 13:45 and 18:45 to Provodov, back 15:00 and 19:20 (one bus); Provodov 12:35, Luhačovice 13:10 to Zlín, Zlín 14:45 and 16:35 to Ludkovice / Luhačovice. Every 480 exact, 1 bus. The Želechovice and Provodov stops of 411 have no other line. path_check: the 13:45 by Želechovice, střed (named).

- **411**, every 480, 1 bus, window 13:30-19:30
  - Zlín, autobusové nádraží → Provodov, Obecní úřad: ok; slots 13:45 18:45, real 13:45 14:45 18:45; exact / within 3 / all 2 / 2 / 7; 30 min; typed 104 284
  - Provodov, Obecní úřad → Zlín, autobusové nádraží: ok; slots 15:00 19:20, real 15:00 19:20; exact / within 3 / all 2 / 2 / 6; 30 min; typed 139 359

### 532 Ludkovice-Podhradí-Luhačovice-Zlín

Zlín 13:10, 14:30 (on to Řetechov), 16:25, 19:00; Podhradí 17:00, 20:00; Ludkovice 14:50 through Řetechov to Zlín; shorts Luhačovice – Ludkovice. One bus: Zlín 14:30 → Podhradí, 17:00 back, 19:00 out, 20:00 back. Every 480 exact. Passing check EACH WAY at Luhačovice: the other trips.

- **532**, every 480, 1 bus, window 14:00-20:30
  - Zlín, autobusové nádraží → Podhradí: ok; slots 14:30 19:00, real 14:30 19:00 20:05; exact / within 3 / all 2 / 2 / 5; 53 min; typed 119 329
  - Podhradí → Zlín, autobusové nádraží: ok; slots 17:00 20:00, real 15:02 17:00 20:00; exact / within 3 / all 2 / 2 / 4; 52 min; typed 179 479

### 440 Zlín-Lukov-Vlčková-Držková

One bus: Držková 12:46 → Zlín 13:26, 14:10 → Držková 14:48, 15:15 → Zlín, 18:50 → Držková; Lukov 16:09 / Zlín 16:25 / Lukov 19:09 shorts. Every 480 exact, 1 bus. 440 ⇄ 443 at Držková twice in the evening (19:28 → 19:30, 20:54 → 20:55): not regular in the afternoon, a sentence on the card.

- **440**, every 480, 1 bus, window 12:30-19:30
  - Držková, točna → Zlín, autobusové nádraží: ok; slots 12:46 15:15, real 12:46 15:15; exact / within 3 / all 2 / 2 / 7; 41 min; typed 225 374
  - Zlín, autobusové nádraží → Držková, točna: ok; slots 14:10 18:50, real 14:10 18:50; exact / within 3 / all 2 / 2 / 5; 38 min; typed 109 309

### 442 Zlín-Fryšták-Lukov

Diversion version (valid to 28 Feb 2027) modelled: the shuttle Lukov – Fryšták, Dolní Ves every 30 min 12:13 – 14:43 by one bus, which then runs to Zlín and back (14:43, 15:15, 16:43, 18:15). The shuttle as every 480 with the five real rounds (not every 30: that would repeat all day and type a second bus on the 14:43 to Zlín). 1 bus each line. Every second shuttle goes round Vítová (named; Vítová is on 442 Zlín). Passing check ONE WAY at Vítová: the shuttles round Vítová, Zlín 14:35 and Lukov 15:43.

- **442**, every 480, 1 bus, window 12:00-14:45
  - Lukov, točna → Fryšták, Dolní Ves, točna: ok; slots 12:13 12:43 13:13 13:43 14:13, real 12:13 12:43 13:13 13:43 14:13; exact / within 3 / all 7 / 7 / 10; 10 min; typed 192 222 252 282 312
  - Fryšták, Dolní Ves, točna → Lukov, točna: ok; slots 12:28 13:02 13:26 13:57 14:28, real 12:28 13:02 13:26 13:57 14:28; exact / within 3 / all 6 / 7 / 10; 10 min; typed 207 241 265 296 327
- **442 Zlín**, every 480, 1 bus, window 14:30-19:00
  - Lukov, točna → Zlín, autobusové nádraží: ok; slots 14:43 16:43, real 14:43 16:43; exact / within 3 / all 2 / 4 / 5; 25 min; typed 342 462
  - Zlín, autobusové nádraží → Lukov, točna: ok; slots 15:15 18:15, real 14:35 15:15 18:15; exact / within 3 / all 2 / 3 / 7; 31 min; typed 74 374

### 445 Zlín-Zlín-Štípa-Ostrata-Držková

One bus: Ostrata 13:25 → Štípa, škola 13:35 → 13:40 → Ostrata 13:49 → 14:05 → 14:15 → 14:18 → 14:28. Every 40 leaves a slot at 14:45 empty; every 480 with the real round, exact, 1 bus. Zlín 12:30 and 15:20 to Ostrata off the pattern.

- **445**, every 480, 1 bus, window 13:00-15:00
  - Ostrata, horní zastávka → Zlín, Štípa, škola: ok; slots 13:25 14:05, real 13:25 14:05; exact / within 3 / all 2 / 2 / 4; 10 min; typed 264 304
  - Zlín, Štípa, škola → Ostrata, horní zastávka: ok; slots 13:40 14:18, real 13:40 14:18; exact / within 3 / all 2 / 2 / 4; 9 min; typed 279 317

### 456 Otrokovice-Mysločovice-Lechotice

In the afternoon only Lechotice 13:15 → Otrokovice, Baťov and Štěrkoviště 14:25 → Lechotice, one bus. Every 480, typed at Baťov (the 14:25 passes it at 14:27). Terezov has no other line.

- **456**, every 480, 1 bus, window 13:00-15:00
  - Lechotice → Otrokovice, Baťov, autobusové nádraží: ok; slots 13:15, real 13:15; exact / within 3 / all 1 / 1 / 1; 20 min; typed 254
  - Otrokovice, Baťov, autobusové nádraží → Lechotice: ok; slots 14:27, real 14:27; exact / within 3 / all 1 / 1 / 2; 22 min; typed 326

### 460 Zlín-Lhota-Zlín

Loop Zlín – Malenovice – Karlovice – Lhota – Salaš – Zlín 12:25, 13:17, 14:35, 15:50, 16:55, 18:25, 20:30; from 14:35 one bus. No interval fits (75, 65, 90). Every 480 with the four loops 14:35 – 18:25, exact, 60 min round (the 14:35 takes 71), 1 bus.

- **460**, every 480, 1 bus, window 14:30-18:30
  - Zlín, autobusové nádraží → Zlín, autobusové nádraží: ok; slots 14:35 15:50 16:55 18:25, real 14:35 15:50 16:55 18:25; exact / within 3 / all 4 / 4 / 11; 60 min; typed 84 334 409 474

### 471 Zlín-Otrokovice-Halenkovice

Outstation at Halenkovice (morning trips start there). 13:00 – 19:00 out from Zlín 14:25, 15:40, 16:40, 18:40, back to Zlín 15:40, 17:30 (13:15 and 19:30 only to Otrokovice). At the inbound rate, the bus that turns at once: Zlín 14:25 / Halenkovice 15:40 and Zlín 16:40 / Halenkovice 17:30, every 480, 1 bus. Zlín 15:40 and 18:40 end at Halenkovice (no plates to confirm).

- **471**, every 480, 1 bus, window 14:00-18:30
  - Zlín, autobusové nádraží → Halenkovice, Na Kopci: ok; slots 14:25 16:40, real 14:25 15:40 16:40; exact / within 3 / all 2 / 2 / 8; 49 min; typed 324 459
  - Halenkovice, Na Kopci → Zlín, autobusové nádraží: ok; slots 15:40 17:30, real 15:40 17:30; exact / within 3 / all 2 / 2 / 7; 50 min; typed 29 399

### 472 Zlín-Otrokovice-Žlutava

Otrokovice 12:05, 14:25, 15:37, Zlín 13:40, 16:20, Napajedla 19:10 to Žlutava; Žlutava 12:44, 14:26 (to Napajedla), 15:04, 17:05 (to Zlín), 20:58. Štěrkoviště 14:25 → Žlutava 15:03 → 15:04 → Štěrkoviště 15:30 is one bus; every 480 with that round, exact, 1 bus. Every 72 would repeat it (14:25, 15:37) but type 16:49 and 16:16 with no bus. Passing check ONE WAY at Žlutava, Žlaby: the Zlín and Napajedla trips, on the same road beyond Napajedla.

- **472**, every 480, 1 bus, window 14:00-16:00
  - Otrokovice, Štěrkoviště → Žlutava, točna: ok; slots 14:25, real 14:25 15:37; exact / within 3 / all 1 / 1 / 2; 38 min; typed 324
  - Žlutava, točna → Otrokovice, Štěrkoviště: ok; slots 15:04, real 15:04; exact / within 3 / all 1 / 1 / 3; 26 min; typed 363

### 473 Zlín-Napajedla-Komárov

Zlín 12:25, 13:25, 13:55, 15:00 to Napajedla, hospodářská škola, back 14:08 (Slávia), 14:35, 15:35; Komárov 12:10, 13:05 and Zlín 14:15, 18:10 to Oldřichovice / Komárov. Every 480 with the three each way, exact, 2 buses; the Komárov and Oldřichovice trips are on 474's roads.

- **473**, every 480, 2 buses, window 13:00-16:00
  - Zlín, autobusové nádraží → Napajedla, hospodářská škola: ok; slots 13:25 13:55 15:00, real 13:25 13:55 15:00; exact / within 3 / all 3 / 3 / 6; 34 min; typed 264 294 359
  - Napajedla, hospodářská škola → Zlín, autobusové nádraží: ok; slots 14:10 14:35 15:35, real 14:10 14:35 15:35; exact / within 3 / all 3 / 4 / 6; 31 min; typed 309 334 394

### 474 Otrokovice-Napajedla-Oldřichovice-Komárov

Otrokovice 13:20 (by Oldřichovice) and 14:30 (by Prusinky) to Komárov, Komárov 14:15 (Prusinky) and 15:15 (Pohořelice) back; two buses (13:20 → 14:13 → 14:15 and 14:30 → 15:07 → 15:15). Each bus's round is its own Simutrans line, exact, 1 bus each. Passing check ONE WAY at Pohořelice: the Napajedla – Oldřichovice – Komárov shorts.

- **474**, every 480, 1 bus, window 13:00-15:00
  - Otrokovice, Baťov, autobusové nádraží → Komárov: ok; slots 13:20, real 13:20; exact / within 3 / all 1 / 1 / 3; 53 min; typed 259
  - Komárov → Otrokovice, Baťov, autobusové nádraží: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 2; 29 min; typed 314
- **474 Prusinky**, every 480, 1 bus, window 14:00-16:00
  - Otrokovice, Baťov, autobusové nádraží → Komárov: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 1; 37 min; typed 329
  - Komárov → Otrokovice, Baťov, autobusové nádraží: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 1; 33 min; typed 374

### 480 Zlín-Březnice

Shuttle Zlín – Březnice by one bus: Zlín 13:30, 14:15, 15:00, 15:40, 17:10, 18:25; Březnice 13:50, 14:35, 15:20, 15:55, 17:25, 18:40. In the model hour 14:00 – 16:00 every 120 with three slots each way is exact and is the bus as it runs (0 to 5 min at Březnice), 1 bus. Passing check EACH WAY at Zlín: 13:30, 17:10, 18:25 and their returns are off the pattern; the 120 repeats (13:00, 13:40, 16:15, 17:00, 17:40, 18:15 and Březnice 13:20 …) have no real bus.

- **480**, every 120, 1 bus, window 14:00-16:00
  - Zlín, autobusové nádraží → Březnice, točna: ok; slots 14:15 15:00 15:40, real 14:15 15:00 15:40; exact / within 3 / all 6 / 6 / 12; 15 min; typed 39 74 119
  - Březnice, točna → Zlín, autobusové nádraží: ok; slots 14:35 15:20 15:55, real 14:35 15:20 15:55; exact / within 3 / all 4 / 4 / 12; 15 min; typed 19 54 94

### 500 Valašské Klobouky-Horní Lideč-Vizovice-Zlín

Zlín 12:45, 14:15, 15:05, 17:10, 18:00, 19:25; Valašské Klobouky 12:00, 13:30, 14:20, 17:15 (90 and 50 min apart at both ends). No interval passes. Every 480 with four rounds (Zlín to 17:10, VK from 12:00), exact, 3 buses; 18:00 and 19:25 from Zlín go home to Valašské Klobouky. M rows 824500 trip 19 → 947120 and 947110 → 824500 at Vizovice are connections ("navazuje"), not through buses.

- **500**, every 480, 3 buses, window 12:00-17:30
  - Zlín, autobusové nádraží → Valašské Klobouky, autobusová stanice: ok; slots 12:45 14:15 15:05 17:10, real 12:45 14:15 15:05 17:10; exact / within 3 / all 4 / 4 / 11; 75 min; typed 9 224 314 364
  - Valašské Klobouky, autobusová stanice → Zlín, autobusové nádraží: ok; slots 12:00 13:30 14:20 17:15, real 12:00 13:30 14:20 17:15; exact / within 3 / all 4 / 4 / 8; 70 min; typed 14 179 269 319

### 501 Valašské Klobouky-Horní Lideč-Valašská Senice

Diversion version (valid to 12 Jun 2027) modelled. One bus: VK 15:15 → Valašská Senice 15:53 → 17:05 → (round Študlov) VK 17:50. Every 480 exact, 1 bus. Off: Valašská Senice 13:00, VK 13:30 → Študlov, 14:05 back.

- **501**, every 480, 1 bus, window 15:00-17:30
  - Valašské Klobouky, autobusová stanice → Valašská Senice, konečná: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 4; 38 min; typed 374
  - Valašská Senice, konečná → Valašské Klobouky, autobusová stanice: ok; slots 17:05, real 17:05; exact / within 3 / all 1 / 1 / 5; 45 min; typed 4

### 503 Valašské Klobouky-Nedašov-Nedašova Lhota

VK 13:30, 14:20, 14:40, 15:53, 18:40 and Nedašova Lhota 13:23, 14:02, 16:17, 18:02, 19:20; Brumov – Nedašova Lhota shorts. No interval passes in the model hour. Every 480 with four each way, exact, 3 buses; the VK leg follows the 14:40 round Nedašov, točna (its only bus). Passing check ONE WAY at Nedašova Lhota: the shorts.

- **503**, every 480, 3 buses, window 13:00-19:30
  - Valašské Klobouky, autobusová stanice → Nedašova Lhota, točna: ok; slots 13:30 14:40 15:53 18:40, real 13:30 14:20 14:40 15:53 18:40; exact / within 3 / all 4 / 4 / 10; 34 min; typed 99 269 339 412
  - Nedašova Lhota, točna → Valašské Klobouky, autobusová stanice: ok; slots 14:02 16:17 18:02 19:20, real 13:23 14:02 16:17 18:02 19:20; exact / within 3 / all 4 / 4 / 10; 25 min; typed 61 139 301 436

### 504 Valašské Klobouky-Brumov-Bylnice,Sidonie

VK 12:05, 13:00, 13:45, 14:45, 18:10 and Sidonie 12:55 (to the railway station), 13:45, 14:55; Sidonie – Brumov shorts. Every 480 with three each way, exact, 2 buses; the 12:55 also covers Valašské Klobouky, závod Igla and the railway station is on 506.

- **504**, every 480, 2 buses, window 12:30-15:30
  - Valašské Klobouky, autobusová stanice → Brumov-Bylnice, Sidonie, Kopanice: ok; slots 13:00 13:45 14:45, real 13:00 13:45 14:45; exact / within 3 / all 3 / 3 / 7; 42 min; typed 239 284 344
  - Brumov-Bylnice, Sidonie, Kopanice → Valašské Klobouky, autobusová stanice: ok; slots 12:55 13:45 14:55, real 12:55 13:45 14:55; exact / within 3 / all 3 / 3 / 8; 39 min; typed 234 284 354

### 505 Valašské Klobouky-Štítná nad Vl.-Popov-Slavičín

Switching at Slavičín both ways: 505 arrives Radnice 14:30, 14:52, 15:57, 18:08 and 535 leaves 14:35, 15:00, 16:00, 18:10; 535 arrives 15:00 (Lukšín), 16:56, 19:00 and 505 leaves 15:01, 17:02, 19:00. Three buses run whole rounds: VK 13:55 / 15:25 → Slavičín → Zlín → Slavičín → VK 17:02 / 19:00 (505 + 535, 2 buses) and Zlín 14:00 → Slavičín → VK, VK 17:35 → Slavičín → Zlín (535 + 505, 1 bus). Štítná, Popov and Březová have only the 13:35 round Popov and the 17:05: 505 Štítná with Štítná 13:35 / VK 14:45, 1 bus. Step 4 FEWER on the VK and Radnice legs of 505 + 535: the window holds VK 14:05 (from the railway station) and 16:25, Slavičín 14:10 and the 15:01 typed by 535 + 505; all off the pattern or on the other line. path_check: the 16:00 / 15:50 by Nevšová and the 19:00 round Popov (named). Passing check EACH WAY at Štítná, Brálova: the Štítná / Brumov shorts.

- **505 + 535**, every 480, 2 buses, window 13:30-19:30
  - Valašské Klobouky, autobusová stanice → Slavičín, Radnice: FEWER; slots 13:55 15:25, real 13:55 14:10 15:25 16:25; exact / within 3 / all 2 / 2 / 8; 33 min; typed 294 384
  - Slavičín, Radnice → Zlín, autobusové nádraží: ok; slots 14:35 16:00, real 14:00 14:35 16:00; exact / within 3 / all 2 / 2 / 5; 60 min; typed 334 419
  - Zlín, autobusové nádraží → Slavičín, Radnice: ok; slots 15:50 18:00, real 15:50 18:00; exact / within 3 / all 2 / 2 / 6; 60 min; typed 59 409
  - Slavičín, Radnice → Valašské Klobouky, autobusová stanice: FEWER; slots 17:02 19:00, real 14:17 15:06 17:02 19:00; exact / within 3 / all 2 / 3 / 10; 35 min; typed 1 119
- **535 + 505**, every 480, 1 bus, window 13:30-19:30
  - Zlín, autobusové nádraží → Slavičín, Lukšín: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 2; 60 min; typed 299
  - Slavičín, Lukšín → Valašské Klobouky, autobusová stanice: ok; slots 15:01, real 14:10 15:01; exact / within 3 / all 1 / 1 / 7; 38 min; typed 360
  - Valašské Klobouky, autobusová stanice → Slavičín, Radnice: ok; slots 17:35, real 17:35; exact / within 3 / all 1 / 1 / 3; 33 min; typed 34
  - Slavičín, Radnice → Zlín, autobusové nádraží: ok; slots 18:10, real 18:10; exact / within 3 / all 1 / 1 / 2; 65 min; typed 69
- **505 Štítná**, every 480, 1 bus, window 13:30-15:30
  - Štítná nad Vláří-Popov, Štítná → Valašské Klobouky, autobusová stanice: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 1 / 5; 36 min; typed 274
  - Valašské Klobouky, autobusová stanice → Štítná nad Vláří-Popov, Štítná: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 3; 29 min; typed 344

### 535 Slavičín-Luhačovice-Zlín

On the card of 505. Passing check EACH WAY at Nevšová: Luhačovice – Slavičín shorts (12:45, 14:15, 15:00, 15:35) and Slavičín, Hrádek 13:53, off the pattern; every stop is on 505 + 535 or 190 + 520.


### 506 Valašské Klobouky-Vlachovice-Slavičín

VK 12:05, 12:45, 13:20, 14:10 (from ZŠ), 14:55, 15:25, 16:30, 18:10; Slavičín 12:38, 13:11, 13:50, 14:35, 15:10, 16:25, 17:10 (Radnice), 19:02. No interval passes both ways. Every 480 with three each way, 14:35 – 16:30, exact, 3 buses; the Slavičín leg follows the 15:10 on to the VK railway station (covers závod Igla and the station). Slavičín, ZŠ Vlára has only the 13:45 / 14:00 Bohuslavice short: 506 Bohuslavice, 1 bus. Passing check EACH WAY at Vlachovice, sídliště: the other trips.

- **506**, every 480, 3 buses, window 14:30-17:30
  - Valašské Klobouky, autobusová stanice → Slavičín, Lukšín: ok; slots 14:55 15:25 16:30, real 14:55 15:25 16:30; exact / within 3 / all 3 / 3 / 16; 32 min; typed 354 384 449
  - Slavičín, Lukšín → Valašské Klobouky, železniční stanice: ok; slots 14:35 15:09 16:25, real 14:35 15:09 16:25 17:07; exact / within 3 / all 3 / 4 / 18; 28 min; typed 334 368 444
- **506 Bohuslavice**, every 480, 1 bus, window 13:30-14:30
  - Slavičín, Lukšín → Bohuslavice nad Vláří, točna: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 2; 13 min; typed 284
  - Bohuslavice nad Vláří, točna → Slavičín, Lukšín: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 3; 10 min; typed 299

### 510 Valašské Klobouky-Drnovice-Dolní Lhota-Zlín

Outstation at VK (morning buses start there). 13:00 – 19:00 out from Zlín 13:10, 14:10, 14:30, 15:10, 15:40, 16:40, 18:30 (7), back 14:15, 16:25, 17:05 (3). At the inbound rate: Zlín 12:00 (to ZŠ), 15:10, 15:40 and VK 14:15, 16:25, 17:05, 2 buses. The other four from Zlín end at VK (no plates). Step 4 FEWER on the Zlín leg and passing check ONE WAY at Želechovice, škola are these. The leg runs on to VK, ZŠ as the 12:00 does (ZŠ has no other line).

- **510**, every 480, 2 buses, window 12:00-17:30
  - Zlín, autobusové nádraží → Valašské Klobouky, ZŠ: FEWER; slots 12:00 15:10 15:40, real 12:00 13:10 14:10 14:30 15:10 15:40 16:40; exact / within 3 / all 3 / 3 / 12; 70 min; typed 179 369 399
  - Valašské Klobouky, autobusová stanice → Zlín, autobusové nádraží: ok; slots 14:15 16:25 17:05, real 12:50 14:15 16:25 17:05; exact / within 3 / all 3 / 3 / 8; 70 min; typed 4 314 444

### 511 Valašské Klobouky-Tichov-Loučka

Tichov shuttle VK 14:40, 17:35, 19:15 / Tichov 14:54, 17:50, 19:29 (one bus) and VK 13:10 → Újezd, Újezd, škola 14:00 → VK (one bus); every 480 exact. Smolina and Tichov have no other line; Drnovice, průmyslový areál is on the Újezd round. Passing check ONE WAY at Tichov, Obecní úřad: the 15:45 / 16:15 Vysoké Pole trips.

- **511**, every 480, 1 bus, window 14:30-19:30
  - Valašské Klobouky, autobusová stanice → Tichov, Kamenec: ok; slots 14:40 17:35 19:15, real 14:40 15:50 17:35 19:15; exact / within 3 / all 4 / 4 / 11; 13 min; typed 34 134 339
  - Tichov, Kamenec → Valašské Klobouky, autobusová stanice: ok; slots 14:54 17:50 19:29, real 14:54 17:50 19:29; exact / within 3 / all 3 / 3 / 10; 14 min; typed 49 148 353
- **511 Újezd**, every 480, 1 bus, window 13:00-15:00
  - Valašské Klobouky, autobusová stanice → Újezd: ok; slots 13:10, real 13:10; exact / within 3 / all 3 / 3 / 4; 26 min; typed 249
  - Újezd → Újezd, škola: not timed (empty, no stops on the way)
  - Újezd, škola → Valašské Klobouky, autobusová stanice: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 2; 32 min; typed 299

### 516 Slavičín-Újezd

One bus all afternoon: Radnice 13:55 → Újezd → 14:22 → Lukšín, Radnice 14:58 → Újezd, Loučka 15:55 → Radnice (it reaches Loučka without passengers). Every 480 as it runs, 1 bus; covers Lipová and Haluzice for 515 too.

- **516**, every 480, 1 bus, window 13:30-16:30
  - Slavičín, Radnice → Újezd: ok; slots 13:55, real 13:55; exact / within 3 / all 1 / 1 / 3; 22 min; typed 294
  - Újezd → Slavičín, Lukšín: ok; slots 14:22, real 14:22; exact / within 3 / all 1 / 1 / 1; 23 min; typed 321
  - Slavičín, Lukšín → Slavičín, Radnice: not timed (empty, no stops on the way)
  - Slavičín, Radnice → Újezd: ok; slots 14:58, real 14:58; exact / within 3 / all 1 / 1 / 1; 22 min; typed 357
  - Újezd → Loučka, náves: not timed (empty, no stops on the way)
  - Loučka, náves → Slavičín, Radnice: ok; slots 15:55, real 15:55; exact / within 3 / all 1 / 1 / 2; 13 min; typed 414

### 521 Luhačovice-Dolní Lhota-Drnovice-Valašské Klobouky

Through VK → Luhačovice 13:40 (ZŠ), 14:35, 18:20; Luhačovice → Újezd 14:00, 14:45, 17:28; nothing back from Luhačovice to VK in the afternoon. One-way through running: the line goes VK → Luhačovice → Újezd and back to VK without passengers (fork-schedule: directions need not join up). Every 480, 3 buses.

- **521**, every 480, 3 buses, window 13:30-18:30
  - Valašské Klobouky, autobusová stanice → Luhačovice, autobusová stanice: ok; slots 13:40 14:35 18:20, real 13:40 14:35 18:20; exact / within 3 / all 3 / 3 / 7; 54 min; typed 79 279 334
  - Luhačovice, autobusová stanice → Újezd: ok; slots 14:00 14:45 17:28, real 14:00 14:45 17:28; exact / within 3 / all 3 / 3 / 3; 30 min; typed 27 299 344
  - Újezd → Valašské Klobouky, autobusová stanice: not timed (empty, no stops on the way)

### 523 Slavičín-Rudimov-Petrůvka

Rudimov: Slavičín 13:40 (Radnice) and 14:48 → Rudimov, back 13:50 and 15:00 (one bus, every 480). Divnice and Hrádek, Divnická have no other afternoon bus: 523 Divnice with Slavičín 14:00 / 14:50 and Divnice 14:20 / 15:20, 1 bus. Rudimov 12:15, 19:25 and Slavičín 19:10 off.

- **523**, every 480, 1 bus, window 13:30-15:30
  - Slavičín, Lukšín → Rudimov, točna: ok; slots 13:42 14:48, real 13:42 14:48; exact / within 3 / all 2 / 2 / 6; 8 min; typed 281 347
  - Rudimov, točna → Slavičín, Lukšín: ok; slots 13:50 15:00, real 13:50 15:00; exact / within 3 / all 2 / 2 / 5; 9 min; typed 289 359
- **523 Divnice**, every 480, 1 bus, window 14:00-15:30
  - Slavičín, Radnice → Slavičín, Divnice: ok; slots 14:02 14:52, real 14:02 14:52; exact / within 3 / all 2 / 2 / 5; 8 min; typed 301 351
  - Slavičín, Divnice → Slavičín, Radnice: ok; slots 14:20 15:20, real 14:20 15:20; exact / within 3 / all 2 / 2 / 5; 8 min; typed 319 379

### 000435 Zlín (CZ)-München (D)

FlixBus Zlín – München, cut to Czechia (Zlín – Český Krumlov). Once each way: Zlín 7:30, Český Krumlov 12:35. Every 480 keeps both exact; the two directions cross, so three coaches run the pattern (an approximation could save one, but exact beats approximate). The 15:30 repeat at Zlín has no coach.

- **000435**, every 480, 3 buses, window 7:00-13:00
  - Zlín, autobusové nádraží → Český Krumlov, autobusové nádraží: ok; slots 7:30, real 7:30; exact / within 3 / all 1 / 1 / 1; 365 min; typed 389
  - Český Krumlov, autobusové nádraží → Zlín, autobusové nádraží: ok; slots 12:35, real 12:35; exact / within 3 / all 1 / 1 / 1; 370 min; typed 214

### 001735 Zlín-Luhačovice-Uherský Brod-Trenčín

Coach Zlín – Trenčín, cut to its last Czech stop (Starý Hrozenkov, celnice; the Slovak stops are dropped by the local reader, which now also cuts trips with a stop outside CZ even without a customs stop). Zlín 8:20, 12:20, 16:20 exact every 240; the border 12:10, 16:10 exact, 10:10 two hours off; 2 coaches. UB 6:50 and 19:10 off. M rows 824990 → 001735 at Uherský Brod are connections.

- **001735**, every 240, 2 buses, window 15:30-17:30
  - Zlín, autobusové nádraží → Starý Hrozenkov, celnice: ok; slots 16:20, real 16:20; exact / within 3 / all 3 / 3 / 3; 89 min; typed 199
  - Starý Hrozenkov, celnice → Zlín, autobusové nádraží: ok; slots 16:10, real 16:10; exact / within 3 / all 2 / 2 / 3; 90 min; typed 189

### 822990 Valašské Klobouky-Luhačovice-Uherské Hradiště-Brno

Coaches sleep at Uherský Brod / Luhačovice: Brno 12:30, 13:30, 14:30, 16:30, 19:45 out, Luhačovice 12:40, 16:35 back. At the inbound rate: Brno 13:30 and back past UB 17:00, 1 coach. Step 4 FEWER on the Brno leg is this. Not merged with 824990 (another licence of the same carrier): `scope.json` keeps them apart.

- **822990**, every 480, 1 bus, window 13:00-17:30
  - Brno, ÚAN Zvonařka → Uherský Brod, dopravní terminál: FEWER; slots 13:30, real 13:30 14:30 16:30; exact / within 3 / all 1 / 1 / 4; 110 min; typed 269
  - Uherský Brod, dopravní terminál → Brno, ÚAN Zvonařka: ok; slots 17:00, real 13:05 17:00; exact / within 3 / all 1 / 1 / 4; 105 min; typed 479

### 824990 Valašské Klobouky-Luhačovice-Uherské Hradiště-Brno

Luhačovice 15:05 → Brno 17:15 → 18:40 → VK 21:25 is one coach; Brno 11:20 and 15:30 go home to VK. Every 480 with that round and VK → Luhačovice without passengers, 1 coach.

- **824990**, every 480, 1 bus, window 15:00-19:00
  - Luhačovice, autobusová stanice → Brno, ÚAN Zvonařka: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 5; 130 min; typed 364
  - Brno, ÚAN Zvonařka → Valašské Klobouky, autobusová stanice: ok; slots 18:40, real 15:30 18:40; exact / within 3 / all 1 / 1 / 3; 165 min; typed 99
  - Valašské Klobouky, autobusová stanice → Luhačovice, autobusová stanice: not timed (empty, no stops on the way)

### 823955 Zlín-Kroměříž-Brno

Zlín :05 and Brno :15 hourly most of the day; 822955 (Zlín 9:05) and 824955 (Brno 16:15) of ČSAD BUS UH fill gaps of the same hourly coach, so their trips are read into its legs. Every 60 exact in 15:00 – 17:00, 4 coaches. Interline candidates at Brno, ÚAN Zvonařka (729074, 727602, 728106, 726109, 738044, 725108, 729108; 3 to 20 min) are chance at the biggest terminal: no M row, other carriers. The Zlín 14:05 slot has no coach.

- **823955**, every 60, 4 buses, window 15:00-17:00
  - Zlín, autobusové nádraží → Brno, ÚAN Zvonařka: ok; slots 15:05 16:05, real 15:05 16:05; exact / within 3 / all 10 / 10 / 10; 90 min; typed 4
  - Brno, ÚAN Zvonařka → Zlín, autobusové nádraží: ok; slots 15:15 16:15, real 15:15 16:15; exact / within 3 / all 11 / 11 / 11; 92 min; typed 14

### 822955 Zlín-Kroměříž-Brno

On the card of 823955.


### 824955 Zlín-Kroměříž-Brno

On the card of 823955.


### 820823 Zlín-Kroměříž-Brno

FlixBus Zlín – Brno, Benešova třída: Zlín 5:50, Brno 14:50. Every 360 keeps both exact with one coach (480 needs two); the 11:50 and 17:50 Zlín repeats have no coach. Window 14:30 – 16:30 (holds the Brno slot).

- **820823**, every 360, 1 bus, window 14:30-16:30
  - Zlín, autobusové nádraží → Brno, Benešova třída, hotel GRAND: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 100 min; typed 289. Stands for the real 5:50
  - Brno, Benešova třída, hotel GRAND → Zlín, autobusové nádraží: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 1; 95 min; typed 109

### 823995 Zlín-Uherské Hradiště-Střílky-Brno

Zlín 13:30 → Brno, Brno 17:30 → Zlín, one coach, every 480 exact. Koryčany and Stupava stops have no other line here.

- **823995**, every 480, 1 bus, window 13:00-20:00
  - Zlín, autobusové nádraží → Brno, ÚAN Zvonařka: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 1; 165 min; typed 269
  - Brno, ÚAN Zvonařka → Zlín, autobusové nádraží: ok; slots 17:30, real 17:30; exact / within 3 / all 1 / 1 / 1; 135 min; typed 29

### 823971 Zlín-Vsetín-Nový Jičín-Ostrava

Arriva: Zlín 4:25, 5:30, 11:00, Ostrava 9:40, 15:55. Zlín 11:00 / Ostrava 15:55 is one coach, every 480 exact. M row trip 2 → 824122 at Vizovice is a connection.

- **823971**, every 480, 1 bus, window 10:30-19:00
  - Zlín, autobusové nádraží → Ostrava, Moravská Ostrava, Náměstí Republiky: ok; slots 11:00, real 11:00; exact / within 3 / all 1 / 1 / 2; 171 min; typed 119
  - Ostrava, Moravská Ostrava, Náměstí Republiky → Zlín, autobusové nádraží: ok; slots 15:55, real 15:55; exact / within 3 / all 1 / 1 / 2; 170 min; typed 414

### 827971 Zlín-Vsetín-Nový Jičín-Ostrava

Transdev: Zlín 6:45, 9:00 (to Nový Jičín), 14:05; Ostrava 12:00, 18:15 (to Vsetín); Nový Jičín – Valašské Meziříčí shorts. Zlín 14:05 → Ostrava 16:58 → 18:15 → Vsetín 20:15 is one coach; it returns to Zlín without passengers. Every 480, 1 coach.

- **827971**, every 480, 1 bus, window 14:00-19:00
  - Zlín, autobusové nádraží → Ostrava, Moravská Ostrava, Náměstí Republiky: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 2; 173 min; typed 304
  - Ostrava, Moravská Ostrava, Náměstí Republiky → Vsetín, dopravní terminál: ok; slots 18:15, real 18:15; exact / within 3 / all 1 / 1 / 2; 120 min; typed 74
  - Vsetín, dopravní terminál → Zlín, autobusové nádraží: not timed (empty, no stops on the way)

### 820811 Zlín-Kroměříž-Brno

Not drawn here. Navaznosti "M ... (bez přestupu)": 820811 trip 4 (Brno 14:40) → 721380 trip 3 (Hulín 15:42 → Vsetín), trip 5 (Zlín 14:10) → 721380 trip 8 (Hulín 14:38 → Brno), trip 6 (Brno 17:00) → 721380 trip 5 (Hulín 17:57 → Vsetín), and the "m" waits trips 1, 3 for 721380 2, 4 (Vsetín 5:50, 7:35 → Hulín → Brno). 721380 has more stops (Vsetín, Vizovice, Zlín, Otrokovice, Holešov, Kroměříž, Brno) than 820811, so the joint line belongs on the sheet of 721380 (plan: brno-bus). Only Brno 12:00 → Zlín runs as 820811 alone.


### Not modelled

- 443: Zlín – Fryšták, Dolní Ves – Lukov – Vlčková – Držková, on the timetable valid until 28 February 2027: Zlín 16:00 (to Vlčková), 16:40, 20:10; Držková 17:27, 19:30. Every stop is on 440 and 442, so it has no Simutrans line of its own.
- 515: Zlín – Dolní Lhota – Slopné – Loučka – Lipová – Slavičín, three trips in the afternoon: Slavičín 14:35 and 15:35 to Zlín, Zlín 17:55 to Slavičín. Every stop is on 510 and 516, so it has no Simutrans line of its own.
- 525: Zlín – Dolní Lhota – Petrůvka – Slavičín. In the afternoon the buses only go out from Zlín (12:40, 13:35, 14:45, 16:10, 19:15) and go home to Slavičín; none comes back to Zlín after 11:30 (Slavičín 13:15 runs only to Dolní Lhota). Every stop is on 510 and 505 + 535, so it has no Simutrans line of its own.
- 592: Horní Lideč – Valašské Klobouky – Brumov-Bylnice: buses instead of the trains of line S2 during engineering works, until 8 February 2027. Not modelled: the works end within weeks, so the sheet keeps the trains.
- 823952: Coach Zlín – Fryšták – Holešov – Hulín – Kroměříž – Vyškov – Brno, one morning trip (Zlín 8:00). Every stop in the Zlín region is on 152 and 823955.
- 823975: Coach Ostrava – Vsetín – Vizovice – Luhačovice, one morning trip (Ostrava 8:25). Every stop is on 823971 and 122.

## Found in the data

- 592 (Arriva, licence type V, LinExt "xS2") is the rail replacement for train line S2 Horní Lideč – Valašské Klobouky – Bylnice, valid 13 Dec 2026 – 8 Feb 2027. Works ending within weeks: the regular trains stay (rail rule), so 592 is not modelled. Its stops are all on modelled lines here.
- 442 and 443 are read from diversion versions valid to 28 Feb 2027 and 501 from one valid to 12 Jun 2027; they win by the version rule. Regular versions (5292.zip, 2383.zip, 8635.zip) start the same day.
- 001735 (Zlín – Trenčín) has no customs stop in its trips; the reader now also treats a stop whose country in Zastavky is not CZ as the border (10 trips cut: 2 of 000435, 8 of 001735).
- Stop names: added expansions for this region (rest., zast., hor./dol. zast., záv., rozc.k žel.st., n.Vláří, p.Lop., nám.Velké Moravy, Zel.údolí, hosp.škola, Mor.Ostrava …). No `terminus_alias`: Slavičín, Radnice and Lukšín, Valašské Klobouky, autobusová stanice / ZŠ / železniční stanice and Luhačovice, autobusová stanice / Zahradní čtvrť stay separate stops; where a bus starts at one and the slot is read at the other, the card says so.
- Coach licences keep their whole number as the line number (822955, 823955, 824955 would clash).

## Not checked

- Plates: there is no vehicle source yet. Worth checking first: the 190 + 520 and 505 + 535 rounds, the 425 / 432 rings, and where the 430, 471, 510, 822990 buses sleep.
- Whether the export holds every trip: `scope.json` counts come from the same export.
- Guaranteed connections, timed hubs and stands. The page: 04_roster and 06_render were not run.

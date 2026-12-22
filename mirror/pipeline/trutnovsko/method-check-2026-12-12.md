# Method check, Trutnovsko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. Every licence of `scope.json` was read from the version valid on the day; the trip counts equal `scope.json` (a line under two or three licences counted together). 642421 (421, Náchodsko) is read for its Maršov trips only (partner). 692410 is read from its long works version (11123.zip) instead of the 13 – 31 Dec detour the shared rule picks (`config.jdf.prefer_inner`). Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 51 lines of the sheet: 46 with Simutrans lines; 424 on the card of 423 and 421 (partner) on the card of 301; unmodelled 404, 457, 695213, 696002 (every stop on a modelled line, or no afternoon service). 58 Simutrans lines, 90 buses.
- 157 timed legs: 148 pass Step 4 in their window, 9 do not: 696480 MHD Vrchlabí from autobusová stanice (FEWER); 696480 MHD Vrchlabí from odbočka Strážné (FEWER); 423 423 + 424 from železniční stanice (FEWER); 330801 330801 from Černý Most (EMPTY); 330801 330801 from Pomezní Boudy (EMPTY); 690102 690102 from autobusová stanice (EMPTY); 690102 690102 from Černý Most (EMPTY); 695211 MHD Trutnov 1 from Poříčí, Petříkovická (EMPTY); 695481 MHD Dvůr Králové 1 from kostel (FEWER). Each is explained under its line.
- Coverage: 635 stops served 13:00-19:00, 604 on a line here, 27 on Náchodsko lines (371 + 408 and 421 there), uncovered with a reason: Kuks, parkoviště (One trip a day, 451 13:40 Dvůr Králové, 17. listopadu – Kuks, parkoviště, 11 minutes, one way; the Kuks stop on the main road (Kuks, odbočka) is on 410.); Studenec, Zálesní Lhota, křižovatka (One trip, the 690405 coach 14:35 Praha – Vrchlabí (it ends at Vrchlabí); the coaches to and from Špindlerův Mlýn do not stop there.); Libotov, Malý Libotov (One trip, 417 16:00 Dvůr Králové – Libotov – Dubenec, kovárna, off the pattern; Libotov is on the 417 circuit.); Pecka, náměstí (On 457 Pecka 15:30 only (457 has no Simutrans line: every stop is on another line). Pecka, náměstí is on 536 Dvůr Králové – Nová Paka (Hradecko · Jičínsko sheet) all afternoon.).
- branch_check: BRANCH MHD Trutnov 1 (the 17:20 to Porfix, under MHD Trutnov 1). path_check: 453 + 410, 406 Nová Paka, 422, 169223 (each named under its line). passing_check: EACH WAY on 421, 695211, 423, 406, 408; ONE WAY on 424, 454, 301, 410, 522. Each is explained under its line.
- No real trip is typed by two Simutrans lines (each typed slot of 13:00-19:00 matched to its nearest real trip within 3 min): none twice.
- Typed slots of 13:00-19:00 with no real trip of their leg within 3 min are listed under "Slots with no real bus" below; they are the regular patterns running on past a line's last bus or through a gap in the real timetable (approximate, as the method allows), and the repeats of every-480 coaches.
- The longest Simutrans line has 144 schedule entries (403 + 453; the limit is 255).
- No owner checks: every choice below is settled by a rule.
- 38 timed legs have no slot in their window (mostly every-480 rows); Step 4 and path_check say nothing about them, so every typed slot of the day was compared with the stops of the real trip it stands for (trips on another road are named on the cards).
- Read in each line's own model hour (no hand anchor or window), 12 timed legs do not pass Step 4; they are the approximate rows, each explained under its line:
  - 400 400, from Trutnov, autobusová stanice: window 15:30-17:30, slots 16:30(-), real none
  - 696480 MHD Vrchlabí, from Vrchlabí, autobusová stanice: window 15:30-17:30, slots none, real 15:37 16:30
  - 696480 MHD Vrchlabí, from Vrchlabí, odbočka Strážné: window 15:30-17:30, slots 16:35, real 16:04 16:35 17:15
  - 401 401 Babí, Královec, from Trutnov, autobusová stanice: window 13:30-15:30, slots 13:33(-), real 13:38
  - 407 407, from Trutnov, autobusová stanice: window 15:30-17:30, slots none, real 15:35 16:50
  - 451 451 + 407, from Dvůr Králové nad Labem, autobusová stanice: window 15:30-17:30, slots none, real 15:53 16:43
  - 423 423 + 424, from Malé Svatoňovice, železniční stanice: window 15:30-17:30, slots none, real 16:05 17:05
  - 695211 MHD Trutnov 1, from Trutnov, Poříčí, Petříkovická: window 15:30-17:30, slots 15:40 16:00 16:20(-) 16:40(-) 17:00(-) 17:20, real 15:40 16:00 16:15 16:30 16:55 17:20
  - 695217 MHD Trutnov 7, from Trutnov, autobusová stanice: window 15:30-17:30, slots 15:55 16:55(-), real 15:55
  - 695481 MHD Dvůr Králové 1, from Dvůr Králové nad Labem, kostel: window 15:30-17:30, slots 17:00, real 15:40 16:22 17:02
  - 695481 MHD Dvůr Králové 1, from Dvůr Králové nad Labem, železniční stanice: window 15:30-17:30, slots 17:23(-), real none
  - 695482 MHD Dvůr Králové 2, from Dvůr Králové nad Labem, Žireč: window 15:30-17:30, slots 16:03(-) 17:03(-), real none

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 400 | 120 | 1 | 1 | 2 (from 13:00) | 50 |
| 400 Mladé Buky | 120 | 1 | 1 | 2 (from 13:00) | 50 |
| 413 | 120 | 2 | 1 | 2 (from 14:00) | 69 |
| 452 + 413 | 480 | 1 | 0.5 | 1 (from 13:00) | 37 |
| 453 + 410 | 480 | 4 | 1 | 2 (from 13:00) | 148 |
| 403 + 453 | 480 | 2 | 0.5 | 1 (from 13:00) | 88 |
| 454 | 60 | 1 | 2 | 2.5 (from 13:00) | 16 |
| 455 | 480 | 1 | 0.75 | 1.5 (from 13:30) | 50 |
| 456 | 480 | 1 | 0.75 | 1.5 (from 14:40) | 19 |
| 460 | 120 | 1 | 2 | 5.5 (from 14:10) | 16 |
| 460 Čermná | 480 | 1 | 1 | 5.5 (from 14:10) | 20 |
| 460 Fořt | 480 | 1 | 0.38 | 5.5 (from 14:10) | 25 |
| MHD Vrchlabí | 480 | 1 | 0.88 | 3.5 (from 13:00) | 32 |
| MHD Vrchlabí Herlíkovice | 480 | 1 | 0.75 | 3.5 (from 13:00) | 39 |
| 401 | 60 | 2 | 1 | 4 (from 13:00) | 74 |
| 401 Babí, Lampertice | 120 | 1 | 0.5 | 4 (from 13:00) | 75 |
| 401 Babí, Královec | 120 | 1 | 0.5 | 4 (from 13:00) | 75 |
| 401 Křenov | 480 | 1 | 0.25 | 4 (from 13:00) | 25 |
| 402 | 90 | 1 | 1.33 | 1.5 (from 14:10) | 32 |
| 410 Dvůr Králové | 120 | 1 | 1 | 2.5 (from 13:00) | 44 |
| 407 | 480 | 2 | 1 | 2 (from 13:00) | 43 |
| 451 + 407 | 480 | 3 | 1 | 1.5 (from 13:30) | 44 |
| 406 | 120 | 3 | 1 | 4 (from 13:00) | 103 |
| 406 Nová Paka | 480 | 1 | 0.5 | 4 (from 13:00) | 27 |
| 408 Jívka | 480 | 1 | 0.25 | 2 (from 13:00) | 35 |
| 414 | 120 | 1 | 1.5 | 1.5 (from 13:10) | 47 |
| 415 | 480 | 1 | 0.5 | 1 (from 13:30) | 53 |
| 417 | 480 | 1 | 0.62 | 1.5 (from 14:10) | 54 |
| 419 | 480 | 1 | 0.5 | 2 (from 14:30) | 21 |
| 462 | 480 | 2 | 0.25 | 1 (from 13:00) | 46 |
| 522 | 480 | 3 | 1.25 | 3 (from 13:00) | 45 |
| 522 Lanžov | 480 | 1 | 0.25 | 3 (from 13:00) | 51 |
| 975 | 120 | 2 | 1 | 1.5 (from 15:20) | 73 |
| 301 | 480 | 2 | 0.25 | 5 (from 13:00) | 85 |
| 301 Náchod | 480 | 1 | 1 | 5 (from 13:00) | 20 |
| 301 Úpice | 480 | 1 | 0.25 | 5 (from 13:00) | 30 |
| 301 + 421 | 480 | 1 | 1 | 5 (from 13:00) | 28 |
| 422 | 480 | 1 | 0.5 | 2 (from 13:10) | 24 |
| 423 + 424 | 480 | 1 | 0.88 | 3.5 (from 13:50) | 44 |
| 100425 | 120 | 3 | 1 | 1.5 (from 13:00) | 143 |
| 169223 | 480 | 2 | 0.5 | 1.5 (from 15:20) | 164 |
| 169230 | 480 | 1 | 0.25 | 0.5 (from 13:00) | 160 |
| 330801 | 480 | 2 | 0.38 | 0.5 (from 13:40) | 235 |
| 690101 | 480 | 3 | 0.5 | 1 (from 13:00) | 180 |
| 690102 | 480 | 2 | 0.25 | 0.5 (from 14:00) | 132 |
| 690405 | 120 | 5 | 1 | 1.5 (from 13:10) | 182 |
| MHD Trutnov 1 | 60 | 3 | 6 | 7 (from 13:20) | 23 |
| MHD Trutnov 2 | 480 | 1 | 0.5 | 2 (from 13:10) | 32 |
| MHD Trutnov 4 | 60 | 2 | 2 | 2.5 (from 13:00) | 47 |
| MHD Trutnov 1 + 5 | 480 | 1 | 0.75 | 1.5 (from 13:00) | 9 |
| MHD Trutnov 6 | 120 | 3 | 4 | 4 (from 15:10) | 8 |
| MHD Trutnov 7 | 60 | 1 | 1 | 1 (from 13:00) | 50 |
| MHD Dvůr Králové 1 | 120 | 1 | 3 | 3 (from 13:30) | 15 |
| MHD Dvůr Králové 2 | 60 | 1 | 1 | 1.5 (from 13:10) | 42 |
| 696001 | 60 | 1 | 2 | 2 (from 13:00) | 22 |
| Skibus 1 | 480 | 1 | 0.5 | 1 (from 13:20) | 70 |
| Skibus 2 | 480 | 1 | 0.75 | 2 (from 15:10) | 29 |
| Skibus 3 | 480 | 1 | 0.75 | 2 (from 13:00) | 24 |

## Buses that change line

Every terminus was read: Navaznosti.txt "M" rows of every licence of the sheet and of the neighbours that name one (tested structurally: the first trip ends where the second starts, 0 to 30 minutes later), arrivals of one line followed by departures of another at the same stop, stops where one line only arrives and another only leaves, and `cr-plan/data/derived/interline.txt`. Trutnov, autobusová stanice, Dvůr Králové, autobusová stanice and Vrchlabí are pulse hubs where many lines turn within 15 minutes; there a pair counts only with an M row or if no other line fits as well.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 408 ⇄ 371 (Náchodsko) | Adršpach, Horní Adršpach, železniční zastávka | M rows "přímý vůz" all three afternoon rounds both ways: 408 12:35 → 371 13:30, 14:32 → 15:36, 16:40 → 17:40; 371 11:25 → 408 12:30, 13:30 → 14:35, 15:25 → 16:30 (and 4:17, 5:23, 10:35; 3:40, 5:24, 7:05). | Yes, on the Náchodsko sheet (371 has 27 to 30 stops, 408 27). Partner to be told. |
| 301 ⇄ 421 (Náchodsko) | Úpice, most F.L.Riegra | M rows: 301 12:35 → 421 13:02, 15:35 → 16:05; 421 12:31 → 301 12:57, 13:21 → 13:42, 16:31 → 16:52. Every afternoon Maršov trip of 421 is a 301 bus. | Yes: 301 + 421 every 480, 1 bus, here (301 part 19 stops, 421 part 11); partner licence 642421 in `scope.json`. |
| 403 ⇄ 453 | Malá Úpa, Pomezní Boudy | No M row. After 14:00 at Pomezní Boudy 403 only arrives (16:01, 18:17) and 453 only leaves (16:21, 18:21); 453 arrives 17:36, 403 leaves 17:55. Both Transdev. | Yes: 403 + 453 every 480 (14:55 → 16:21, 16:10 → 17:55), 2 buses; the 17:15 → 18:21 run off the pattern. |
| 451 → 407 | Dvůr Králové, autobusová stanice | M rows "přímý vůz": 451 15:25 → 407 15:53, 17:31 → 17:55, 20:29 → 20:50. Back: 407 arrives 16:16, 451 leaves 16:20; 407 arrives 17:31, next 451 18:55. | Yes: 451 + 407 every 480, two chains, 3 buses. |
| 423 → 424 → 423 | Úpice, most F.L.Riegra; Malé Svatoňovice, železniční stanice | M rows: 423 14:19 → 424 14:47 → 423 15:20 (and 423 6:33 → 301 6:51 in the morning). | Yes: inside the one-bus circuit 423 + 424. |
| 452 / 413 short | Hostinné; Vrchlabí | No M row; at Hostinné 413 only arrives in the afternoon (14:10, 16:15, 18:11), 452 only leaves (13:00, 15:20); at Vrchlabí 452 arrives 15:47 and the 413 short leaves 15:50. | Yes: 452 + 413 every 480, 1 bus. |
| 215 ⇄ 211, 216 (MHD Trutnov) | Poříčí, Benešova; Poříčí, náměstí; bus station | M rows in the town JDF: 211 14:00 → 215 14:10, 215 14:20 → 211 14:30, 215 16:25 → 211 16:35, 215 13:00 → 216 13:15, 214 14:50 → 211 15:00 (and mornings 216 → 215). | Yes: MHD Trutnov 1 + 5 every 480 (14:00 / 14:10 / 14:20 and 16:25), 1 bus. 214 → 211 once: off the pattern. |
| 301 → 422 | Úpice, most F.L.Riegra | M row 301 14:15 → 422 14:43, once a day. | No: a sentence on 422 and 301. |
| 642300 → 301, 301 → 642300 (Náchodsko) | Červený Kostelec, Úpice, Trutnov | M rows 6:00, 7:05, 9:35, 18:35, one each, none 13:00 – 18:00. | No. |
| 410 → 419 | Hajnice, Horní Žďár, Výšinka | M rows 5:50 and 6:44 only. | No. |
| 692522 ⇄ 692520 (Hradecko · Jičínsko) | Miletín | M rows 7:09 and 10:00 only. | No. |
| 406 ⇄ 460, 407 → 401 | Hostinné; Trutnov | M rows 20:40, 22:25, 22:05 only. | No. |
| 691453 → 691404, 691454 → 691530 | Pec; Vrchlabí | M rows 9:41, 7:08 only. | No. |
| Liberecký kraj 670370 / 671370 / 670960 / 540960 / 670501 → 690405 | Jičín, Jilemnice | M rows without "přímý vůz"; the target coach started an hour before the source arrives: connections. | No. |
| 670964 → 406 (Semilsko) | Horka u Staré Paky | M rows name 406 trips 6 and 16, which do not run on Tuesday. | No. |
| 414 → 522, 407 → 401 / 400 / 408, 413 / 410 / MHD 1 | DK and Trutnov bus stations, DK railway station | Arrivals followed by departures within 1 to 14 minutes 4 to 6 times (`ends` scan), but other lines fit equally and there is no M row. | No: chance at a pulse hub. |
| 211 → 216, 216 → 211, 211 → 214 | Trutnov, Horní Staré Město, hřiště | 2 to 7 minutes, 3 to 4 of 19 arrivals, no M row. | No. |
| 100425 → 690405 | Praha, Černý Most | ARRIVA and KAD BUS, 5 to 10 minutes at a Prague terminal. | No: different operators. |

## Line by line

### 400 400 Vrchlabí-Rudník-Mladé Buky-Trutnov

Trutnov :30 / Vrchlabí :37 about hourly, 51 minutes. Two roads through Mladé Buky: past the Kalná Voda railway station and Mladé Buky, střed (Trutnov 12:30, 14:30; Vrchlabí 14:37, 16:37) or through the town by the schools (Trutnov 13:33, 15:30, 16:30, 18:30; Vrchlabí 12:37, 13:33, 15:40, 18:37). Chained: the bus out by the station at 14:30 comes back through the town at 15:40, the one out through the town at 15:30 back by the station at 16:37: each bus keeps one figure, so two Simutrans lines every 120 (Svitavsko 819 precedent), 1 bus each, window 14:00 – 16:00 exact. Trutnov, železniční stanice Kalná Voda is served only by the station road, so that road must be on a line. Off the pattern: Trutnov 16:30, 18:30, Vrchlabí 12:37, 18:37 (town road at the other road's hour) and the 17:37 Vrchlabí – Rudník short; Trutnov has no 17:30. In the default model hour (15:30 – 17:30) the station-road slot 16:30 is the town-road bus: approximate there.

- **400**, every 120, 1 bus, window 14:00-16:00
  - Trutnov, autobusová stanice → Vrchlabí, autobusová stanice: ok; slots 14:30, real 14:30; exact / within 3 / all 2 / 3 / 4; 50 min; typed 89
  - Vrchlabí, autobusová stanice → Trutnov, autobusová stanice: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 7; 49 min; typed 39
  - Slots with no real bus 13:00-19:00: 16:30 from autobusová stanice, 18:30 from autobusová stanice, 13:40 from autobusová stanice, 17:40 from autobusová stanice
- **400 Mladé Buky**, every 120, 1 bus, window 14:00-16:00
  - Trutnov, autobusová stanice → Vrchlabí, autobusová stanice: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 3 / 8; 50 min; typed 29
  - Vrchlabí, autobusová stanice → Trutnov, autobusová stanice: ok; slots 14:37, real 14:37; exact / within 3 / all 4 / 4 / 4; 49 min; typed 96
  - Slots with no real bus 13:00-19:00: 17:30 from autobusová stanice, 18:37 from autobusová stanice

### 413 413 Vrchlabí-Hostinné-Dvůr Králové n.L.

Vrchlabí :45 even (12:45, 14:45, 16:45; 18:35 10 minutes early), Dvůr Králové, železniční stanice :03 even (all exact). Every 120, 2 buses. At DK železniční stanice 413 and 410 both arrive :49 / :50 and both leave :03 with the town line 1: no M row and two lines fit equally, so no pair. Short trips Vrchlabí – Hostinné 13:45, 15:50, 17:45 and Hostinné 15:45: the 15:50 is on 452 + 413; the rest are off the pattern on the same road.

- **413**, every 120, 2 buses, window 15:30-17:30
  - Vrchlabí, autobusová stanice → Dvůr Králové nad Labem, železniční stanice: ok; slots 16:45, real 16:45; exact / within 3 / all 5 / 5 / 7; 64 min; typed 104
  - Dvůr Králové nad Labem, železniční stanice → Vrchlabí, autobusová stanice: ok; slots 16:03, real 16:03; exact / within 3 / all 8 / 8 / 8; 69 min; typed 62
  - Slots with no real bus 13:00-19:00: 18:45 from autobusová stanice

### 452 452 Vrchlabí-Kunčice-Klášterská Lhota-Hostinné

Three afternoon trips: Hostinné 13:00, 15:20 to Vrchlabí; Vrchlabí, Bucharova 14:05 (through Vrchlabí AS 14:15) to Hostinné. At Hostinné in the afternoon 413 only arrives (14:10, 16:15, 18:11) and 452 only leaves; at Vrchlabí the 452 arrives 15:47 and the 413 short leaves 15:50. One bus: circuit every 480 with the four real trips, all exact. Bucharova has no other bus, so the 14:05 starts there (the bus runs empty from the bus station).

- **452 + 413**, every 480, 1 bus, window 15:30-17:30
  - Hostinné, autobusová stanice → Vrchlabí, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 27 min; typed 239. Stands for the real 13:00
  - Vrchlabí, Bucharova → Hostinné, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 37 min; typed 304. Stands for the real 14:05
  - Hostinné, autobusová stanice → Vrchlabí, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 27 min; typed 379. Stands for the real 15:20
  - Vrchlabí, autobusová stanice → Hostinné, autobusová stanice: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 6; 25 min; typed 409

### 453 453 Špindlerův Mlýn-Vrchlabí-Černý Důl-Janské Lázně-Svoboda n.Úpou-Pec p.Sněžkou-Malá Úpa

At Vrchlabí every 453 leaves at :10 in even hours (12:10, 14:10 coming from Špindlerův Mlýn, 16:10 to Malá Úpa, 18:10) and at Černý Důl the buses back pass at :32 in odd hours: an every-120 line whose far end varies (Pec or Malá Úpa). The Malá Úpa trips are the 403 + 453 line. At Pec the 453 buses go on as 410: 453 arrives 11:08, 13:08, 15:08 and 410 leaves 11:21, 13:18, 15:18 (10 to 13 minutes, constant), and no 410 arrives at Pec between 10:38 and 16:43, so those 410 departures can only be the 453 buses (both Transdev; no M row). The other way only 410 8:29 → 453 8:51 (morning). Through running modelled: 453 + 410 every 480, Vrchlabí 12:10, 14:10 → Pec → 13:18, 15:18 Hradec Králové; Hradec Králové 14:26, 16:26 → Pec; Pec 12:51, 14:51 → Vrchlabí (the round closed the way the real buses get back: 410 to Pec, then 453 from Pec), all eight slots real, 4 buses (453 Pec part and 410 Hradec Králové – Pec had 2 + 3 apart). Every 480 rather than 120: the even-hour Vrchlabí 16:10 and Pec 16:51 belong to the Malá Úpa round, and Hradec Králové 10:26, 12:26, 18:30 end at Trutnov. At Pec 3 buses of 453 arrive and 2 leave: the 18:10 stays (19:35 to Janské Lázně and back), off the pattern. Also off: Svoboda shorts 14:01 / 14:42.

- **453 + 410**, every 480, 4 buses, window 14:40-16:40
  - Vrchlabí, autobusová stanice → Pec pod Sněžkou, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 6; 58 min; typed 189 309. Stands for the real 12:10, 14:10
  - Pec pod Sněžkou, autobusová stanice → Hradec Králové, Terminál HD: ok; slots 15:18, real 15:18; exact / within 3 / all 2 / 2 / 4; 148 min; typed 257 377
  - Hradec Králové, Terminál HD → Pec pod Sněžkou, autobusová stanice: ok; slots 16:26, real 16:26; exact / within 3 / all 3 / 3 / 4; 137 min; typed 325 445
  - Pec pod Sněžkou, autobusová stanice → Vrchlabí, autobusová stanice: ok; slots 14:51, real 14:51; exact / within 3 / all 2 / 2 / 5; 58 min; typed 230 350

### 403 403 Trutnov-Svoboda nad Úpou-Malá Úpa

Trutnov 12:50, 14:55, 17:15 to Malá Úpa, Pomezní Boudy; back 13:45, 17:55. At Pomezní Boudy after 14:00, 403 only arrives (16:01, 18:17) and 453 only leaves (16:21, 18:21), and 453 arrives 17:36 while 403 leaves 17:55: a stop where one line only arrives and the other only leaves, three times, both operated by Transdev; no M rows. Through running modelled: 403 + 453 every 480: Trutnov 14:55 → MÚ (403) → 16:21 Vrchlabí (453); Vrchlabí 16:10 → MÚ (453) → 17:55 Trutnov (403); all four exact, 2 buses, 144 entries (under 255). The second forward run (403 17:15 → 453 18:21) and the 12:50 / 13:45 round are off the pattern on the same roads (the forward direction does it twice, the back once).

- **403 + 453**, every 480, 2 buses, window 16:00-18:00
  - Trutnov, autobusová stanice → Malá Úpa, Pomezní Boudy: ok; slots no slot, real 17:15; exact / within 3 / all 1 / 1 / 5; 66 min; typed 354. Stands for the real 14:55
  - Malá Úpa, Pomezní Boudy → Vrchlabí, autobusová stanice: ok; slots 16:21, real 16:21; exact / within 3 / all 1 / 1 / 3; 88 min; typed 440
  - Vrchlabí, autobusová stanice → Malá Úpa, Pomezní Boudy: ok; slots 16:10, real 16:10; exact / within 3 / all 2 / 2 / 2; 86 min; typed 429
  - Malá Úpa, Pomezní Boudy → Trutnov, autobusová stanice: ok; slots 17:55, real 17:55; exact / within 3 / all 1 / 1 / 3; 64 min; typed 54

### 454 454 Vrchlabí-Dolní Dvůr

One bus, about hourly to 15:00: Vrchlabí 12:35, 13:35, 14:35, 15:40, 17:00; back from hotel Morava 13:06, 14:56, 16:06 or náměstí 13:55, 17:18 (alternate turns at náměstí). Every 60 Vrchlabí :35, read back at náměstí :57 (knot), window 13:00 – 15:00. Approximate after 15:00 (15:40, 16:06, 17:00, 17:18 off by 5 to 25 minutes); hours with no real bus listed below.

- **454**, every 60, 1 bus, window 13:00-15:00
  - Vrchlabí, autobusová stanice → Dolní Dvůr, hotel Morava: ok; slots 13:35 14:35, real 13:35 14:35; exact / within 3 / all 4 / 4 / 8; 15 min; typed 34
  - Dolní Dvůr, hotel Morava → Vrchlabí, autobusová stanice: ok; slots 13:56 14:56, real 13:06 13:54 14:56; exact / within 3 / all 1 / 3 / 9; 16 min; typed 55
  - Slots with no real bus 13:00-19:00: 15:35 from autobusová stanice, 16:35 from autobusová stanice, 17:35 from autobusová stanice, 18:35 from autobusová stanice, 15:56 from hotel Morava, 16:56 from hotel Morava, 17:56 from hotel Morava, 18:56 from hotel Morava

### 455 455 Vrchlabí-Dolní Kalná-Zadní Ždírnice

One bus: Vrchlabí 12:35 and 14:30 to Zadní Ždírnice (back 13:37, 15:22), 16:00 to Dolní Kalná (back 16:30), 17:35 to Dolní Kalná. No repeating interval; one circuit every 480 (every 288 would repeat at 17:23 with no bus there), all six legs exact. The 17:35 is off the pattern.

- **455**, every 480, 1 bus, window 12:30-17:00
  - Vrchlabí, autobusová stanice → Horní Olešnice, Zadní Ždírnice: ok; slots 12:35, real 12:35; exact / within 3 / all 1 / 1 / 1; 50 min; typed 214
  - Horní Olešnice, Zadní Ždírnice → Vrchlabí, autobusová stanice: ok; slots 13:37, real 13:37; exact / within 3 / all 1 / 1 / 1; 41 min; typed 276
  - Vrchlabí, autobusová stanice → Horní Olešnice, Zadní Ždírnice: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 2; 50 min; typed 329
  - Horní Olešnice, Zadní Ždírnice → Vrchlabí, autobusová stanice: ok; slots 15:22, real 15:22; exact / within 3 / all 1 / 1 / 2; 36 min; typed 381
  - Vrchlabí, autobusová stanice → Dolní Kalná, autobusová stanice: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 5; 28 min; typed 419
  - Dolní Kalná, autobusová stanice → Vrchlabí, autobusová stanice: ok; slots 16:30, real 16:30; exact / within 3 / all 1 / 1 / 4; 28 min; typed 449

### 456 456 Vrchlabí-Strážné

Vrchlabí 12:40, 14:45, 16:35, Strážné 13:02, 15:07, 16:57: no allowed interval hits them (125 / 110 minutes); every 480 with the three real trips each way, exact, 1 bus.

- **456**, every 480, 1 bus, window 15:30-17:30
  - Vrchlabí, autobusová stanice → Strážné, náměstí: ok; slots 16:35, real 16:35; exact / within 3 / all 4 / 4 / 5; 19 min; typed 219 344 454
  - Strážné, náměstí → Vrchlabí, autobusová stanice: ok; slots 16:57, real 16:57; exact / within 3 / all 3 / 4 / 5; 18 min; typed 241 366 476

### 460 460 Rudník,Fořt-Rudník-Hostinné-Čermná

Rudník branch hourly: Hostinné :45 (14:45, 15:45, 16:45, 17:45, 18:45), Rudník :01 / :02, back straight in odd hours (15:02, 17:01, 19:02) and round AKWEL in even hours (16:02, 18:01): one line with Hostinné twice every 120, all exact from 14:45, 1 bus. Čermná: one bus, four rounds with no repeating minute (Hostinné 13:16 through from Rudník 13:01, 14:45 to konečná, 16:06, 18:18; back 13:33, 15:08, 16:23, 18:34 to the railway station): 8 legs every 480, all exact, 1 bus. Lázně Fořt and Černý Důl, Fořt are served only by the 15:23 Hostinné – Lázně Fořt – Vrchlabí (one way, two trip records 50 + 25): its own line every 480 with an empty return, 1 bus (a stop nobody else serves). Off the pattern: 13:33 via AKWEL, 14:08 from Rudník, 14:17 / 14:30 AKWEL shorts, 13:01 / 12:43 midday trips.

- **460**, every 120, 1 bus, window 14:30-16:30
  - Hostinné, autobusová stanice → Rudník, pošta: ok; slots 14:45, real 14:45; exact / within 3 / all 5 / 5 / 7; 11 min; typed 104
  - Rudník, pošta → Hostinné, autobusová stanice: ok; slots 15:02, real 15:02; exact / within 3 / all 2 / 5 / 8; 10 min; typed 1
  - Hostinné, autobusová stanice → Rudník, pošta: ok; slots 15:45, real 15:45; exact / within 3 / all 2 / 2 / 3; 11 min; typed 44
  - Rudník, pošta → Hostinné, autobusová stanice: ok; slots 16:02, real 16:02; exact / within 3 / all 1 / 3 / 6; 16 min; typed 61
  - Slots with no real bus 13:00-19:00: 13:02 from pošta, 13:45 from autobusová stanice, 14:02 from pošta
- **460 Čermná**, every 480, 1 bus, window 14:30-16:30
  - Hostinné, autobusová stanice → Čermná, obecní úřad: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 10 min; typed 255. Stands for the real 13:16
  - Čermná, obecní úřad → Hostinné, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 11 min; typed 272. Stands for the real 13:33
  - Hostinné, autobusová stanice → Čermná, konečná: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 2; 20 min; typed 344
  - Čermná, konečná → Hostinné, autobusová stanice: ok; slots 15:08, real 15:08; exact / within 3 / all 1 / 1 / 2; 12 min; typed 367
  - Hostinné, autobusová stanice → Čermná, obecní úřad: ok; slots 16:06, real 16:06; exact / within 3 / all 1 / 1 / 1; 16 min; typed 425
  - Čermná, obecní úřad → Hostinné, autobusová stanice: ok; slots 16:23, real 16:23; exact / within 3 / all 1 / 1 / 1; 10 min; typed 442
  - Hostinné, autobusová stanice → Čermná, obecní úřad: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 16 min; typed 77. Stands for the real 18:18
  - Čermná, obecní úřad → Hostinné, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 4; 9 min; typed 93. Stands for the real 18:34
- **460 Fořt**, every 480, 1 bus, window 14:30-16:30
  - Hostinné, autobusová stanice → Rudník, Lázně Fořt: ok; slots 15:23, real 15:23; exact / within 3 / all 1 / 1 / 2; 25 min; typed 382
  - Rudník, Lázně Fořt → Vrchlabí, autobusová stanice: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 1; 14 min; typed 409
  - Vrchlabí, autobusová stanice → Hostinné, autobusová stanice: not timed

### MHD Vrchlabí MHD Vrchlabí: -Herlíkovice-nám.-Liščí kopec-aut.nádr.-Harta

Town line Harta – railway station – bus station – Liščí kopec – hospital – náměstí – odbočka Strážné, some to Herlíkovice, one to Střelnice. No repeating minute (Harta 13:30, 14:10, 15:23, 16:00, 16:40, 18:00). Two buses run 13:20 – 17:44 on two clean sequences (trip ends chained: bus station 13:20 → Harta → Strážné → Harta → Střelnice → Harta → Strážné → bus station 16:55; Harta 14:10 → Strážné → Harta → Herlíkovice → Harta → Strážné → Harta 17:44), so each is its own circuit every 480, all thirteen legs exact, 1 bus each. Střelnice has no other bus and is on the first circuit. Step 4 FEWER on two legs (bus station → Harta, Strážné → bus station): their reading counts the other circuit's trips that pass the bus station; the slots themselves are the real 13:20 and 16:35. The town JDF writes the bus station "Autobusové stanoviště"; it is the same stop as the regional "Vrchlabí, aut.st." (both next to Škoda Auto on every path) and is joined by name (stop_name_fixed). Off the pattern: 12:30 to Herlíkovice and 13:00 back, 18:00 / 18:30.

- **MHD Vrchlabí**, every 480, 1 bus, window 15:30-17:30
  - Vrchlabí, autobusová stanice → Vrchlabí, Harta: FEWER; slots no slot, real 15:37 16:30; exact / within 3 / all 1 / 1 / 13; 9 min; typed 259. Stands for the real 13:20
  - Vrchlabí, Harta → Vrchlabí, odbočka Strážné: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 27 min; typed 269. Stands for the real 13:30
  - Vrchlabí, odbočka Strážné → Vrchlabí, Harta: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 32 min; typed 299. Stands for the real 14:00
  - Vrchlabí, Harta → Vrchlabí, Střelnice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 26 min; typed 339. Stands for the real 14:40
  - Vrchlabí, Střelnice → Vrchlabí, Harta: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 26 min; typed 379. Stands for the real 15:20
  - Vrchlabí, Harta → Vrchlabí, odbočka Strážné: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 4; 30 min; typed 419
  - Vrchlabí, odbočka Strážné → Vrchlabí, autobusová stanice: FEWER; slots 16:35, real 16:04 16:35 17:15; exact / within 3 / all 1 / 1 / 13; 20 min; typed 454
- **MHD Vrchlabí Herlíkovice**, every 480, 1 bus, window 15:30-17:30
  - Vrchlabí, Harta → Vrchlabí, odbočka Strážné: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 36 min; typed 309. Stands for the real 14:10
  - Vrchlabí, odbočka Strážné → Vrchlabí, Harta: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 32 min; typed 349. Stands for the real 14:50
  - Vrchlabí, Harta → Vrchlabí, Herlíkovice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 33 min; typed 382. Stands for the real 15:23
  - Vrchlabí, Herlíkovice → Vrchlabí, Harta: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 3; 39 min; typed 419
  - Vrchlabí, Harta → Vrchlabí, odbočka Strážné: ok; slots 16:40, real 16:40; exact / within 3 / all 1 / 1 / 3; 30 min; typed 459
  - Vrchlabí, odbočka Strážné → Vrchlabí, Harta: ok; slots 17:15, real 16:04 17:15; exact / within 3 / all 1 / 1 / 3; 29 min; typed 14

### 401 401 Trutnov-Babí-Žacléř-Lampertice/Královec-Bernartice-Trutnov

A ring both ways, hourly each. Through Poříčí first: Trutnov :13 (14:10 3 early; 17:13 ends at Žacléř) – every 60, 2 buses (74-minute ring). Through Babí first: Trutnov :33, alternating by Lampertice (14:33, 16:33, 18:45) and by Královec (13:38, 15:33, 17:33); chained, each of the two buses keeps its road (13:38 → 14:58 → 15:33; 14:33 → 15:48 → 16:33), so two Simutrans lines every 120, 1 bus each (one line with both roads would need 3). The ring legs are told apart by Horní Staré Město, Kolonky, which only the Babí-first rings serve. Bernartice, Křenov is served only by the Žacléř shorts 13:02 / 13:33 (a Žacléř-based bus that also runs Žacléř – Bernartice 14:12 / 14:40 and Žacléř 15:07 to Trutnov): its own line every 480, 1 bus; the other shorts are off the pattern on ring roads. In its own model hour (13:30 – 15:30) the Královec ring's slot 13:33 is 5 minutes before the real 13:38: approximate there, exact at 15:33 and 17:33 (window 15:00 – 17:00).

- **401**, every 60, 2 buses, window 13:30-15:30
  - Trutnov, autobusová stanice → Trutnov, autobusová stanice: ok; slots 14:13 15:13, real 14:10 15:13; exact / within 3 / all 7 / 9 / 10; 74 min; typed 12
  - Slots with no real bus 13:00-19:00: 17:13 from autobusová stanice
- **401 Babí, Lampertice**, every 120, 1 bus, window 13:30-15:30
  - Trutnov, autobusová stanice → Trutnov, autobusová stanice: ok; slots 14:33, real 14:33; exact / within 3 / all 3 / 3 / 8; 75 min; typed 92
  - Slots with no real bus 13:00-19:00: 18:33 from autobusová stanice
- **401 Babí, Královec**, every 120, 1 bus, window 15:00-17:00
  - Trutnov, autobusová stanice → Trutnov, autobusová stanice: ok; slots 15:33, real 15:33; exact / within 3 / all 3 / 3 / 4; 75 min; typed 32
  - Slots with no real bus 13:00-19:00: 13:33 from autobusová stanice
- **401 Křenov**, every 480, 1 bus, window 13:30-15:30
  - Žacléř, náměstí → Bernartice, Křenov: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 25 min; typed 241. Stands for the real 13:02
  - Bernartice, Křenov → Žacléř, náměstí: ok; slots 13:33, real 13:33; exact / within 3 / all 1 / 1 / 2; 24 min; typed 272

### 402 402 Trutnov-Vlčice-Staré Buky-Pilníkov

One bus: Trutnov 14:30 to Pilníkov (back 15:12), 16:05 and 17:35 to Horní Staré Buky (back 16:38, 18:08). The last two rounds are exactly 90 apart: every 90, window 15:30 – 18:30 exact, 1 bus. The Pilníkov round is off the pattern (Pilníkov, škola and náměstí are on 406). Back by the 16:38 road (Volanov, točna); the 18:08 passes the průmyslová zóna instead (path check).

- **402**, every 90, 1 bus, window 15:30-18:30
  - Trutnov, autobusová stanice → Staré Buky, Horní Staré Buky, točna: ok; slots 16:05 17:35, real 16:05 17:35; exact / within 3 / all 2 / 2 / 4; 32 min; typed 4
  - Staré Buky, Horní Staré Buky, točna → Trutnov, autobusová stanice: ok; slots 16:38 18:08, real 16:38 18:08; exact / within 3 / all 2 / 2 / 4; 21 min; typed 37
  - Slots with no real bus 13:00-19:00: 13:05 from autobusová stanice, 14:35 from autobusová stanice, 13:38 from Horní Staré Buky, točna, 15:08 from Horní Staré Buky, točna

### 410 410 Hradec Králové-Dvůr Králové n.L.-Trutnov-Janské Lázně-Pec p. Sněž.-Malá Úpa

Hradec Králové :26 even (8:26, 14:26, 16:26 to Pec; 10:26, 12:26, 18:30 end at Trutnov), Pec :18 / :21 odd (9:21, 11:21, 13:18, 15:18; 17:32 to Trutnov only). The afternoon Pec trips are the 453 buses (453 + 410, on the card of 453). Trutnov – Dvůr Králové, železniční stanice: Trutnov :10 odd, DK :03 even, all exact, 1 bus. M rows 410 → 419 at Horní Žďár, Výšinka are morning only (5:50, 6:44). The BusLine part 692410 is read from its long works timetable (11123.zip), not the 13 – 31 Dec detour (10966.zip), which only adds Holohlavy, JIPA. Off the pattern: HK 12:26, 18:30 and Pec 17:32 (Trutnov only), BusLine HK 13:40 and 16:55 to Dvůr Králové, DK 18:03 to Svoboda, Trutnov 18:15 to DK.

- **410 Dvůr Králové**, every 120, 1 bus, window 15:30-17:30
  - Trutnov, autobusová stanice → Dvůr Králové nad Labem, železniční stanice: ok; slots 17:10, real 17:13; exact / within 3 / all 3 / 6 / 6; 39 min; typed 9
  - Dvůr Králové nad Labem, železniční stanice → Trutnov, autobusová stanice: ok; slots 16:03, real 16:03; exact / within 3 / all 7 / 7 / 7; 44 min; typed 62

### 407 407 Dvůr Králové n.Lab.-Hajnice-Trutnov

Trutnov :35 (13:35, 14:35, 15:35, 16:50, 18:45), Dvůr Králové read at pošta 12:43, 13:46, 14:46, 15:58, 16:48, 18:00. The 451 + 407 line takes Trutnov 15:35, 16:50 and DK 17:55 (and 20:50); 407 keeps the other hours: every 480 with Trutnov 11:35, 13:35, 14:35, 18:45 and pošta 12:43, 13:46, 14:46, 16:48 (all real), window 13:00 – 15:00 exact, 2 buses (Ex4: the variant takes the hours of an hourly line). The 15:53 / pošta 15:58 is the first 451 through bus (off the pattern). In the default model hour (15:30 – 17:30) 407 has no slot: the 15:35 and 16:50 are typed on 451 + 407.

- **407**, every 480, 2 buses, window 13:00-15:00
  - Trutnov, autobusová stanice → Dvůr Králové nad Labem, autobusová stanice: ok; slots 13:35 14:35, real 13:35 14:35; exact / within 3 / all 4 / 4 / 13; 41 min; typed 104 154 274 334
  - Dvůr Králové nad Labem, autobusová stanice → Trutnov, autobusová stanice: ok; slots 13:42 14:42, real 13:42 14:42; exact / within 3 / all 5 / 6 / 13; 43 min; typed 218 281 341 463

### 451 451 Dvůr Králové n.L.-Jaroměř

Why the 16:50 chain and not the 14:10 one: the 14:10 starts at Dvůr Králové with no 407 from Trutnov before it, so it is not a full round of a line from Trutnov; the 16:50 chain is (its repeats at 12:29 / 12:50 have no bus, listed). Afternoon Dvůr Králové – Jaroměř shuttles: DK 14:10, 16:20, 18:55, Jaroměř 15:25, 17:31, 20:29. M rows 451 → 407 at DK: 15:25 → 15:53, 17:31 → 17:55, 20:29 → 20:50 (every Jaroměř bus runs on to Trutnov). The other way no M row, but 407 from Trutnov arrives 16:16 and 451 leaves 16:20, and 407 16:50 arrives 17:31 with the next 451 at 18:55; at DK no other line fits the 16:20 as well. Through running is modelled: 451 + 407 every 480 with two chains (Trutnov 15:35 → DK → 16:20 J → 17:31 → DK 17:55 → Trutnov; Trutnov 16:50 → DK → 18:55 J → 20:29 → 20:50 Trutnov), all eight slots real, window 16:00 – 18:00 exact, 3 buses (the slots repeat at 12:29 / 12:50, which have no bus; listed). Off the pattern: the 14:10 / 15:25 / 15:53 chain. The long trips Vrchlabí 5:32 – HK and HK 12:50 – Vrchlabí run once; their stops are on 413 and 410.

- **451 + 407**, every 480, 3 buses, window 16:00-18:00
  - Trutnov, autobusová stanice → Dvůr Králové nad Labem, autobusová stanice: ok; slots 16:50, real 16:50; exact / within 3 / all 3 / 3 / 13; 41 min; typed 394 469
  - Dvůr Králové nad Labem, autobusová stanice → Jaroměř, Terminál HD: ok; slots 16:20, real 16:20; exact / within 3 / all 2 / 2 / 7; 26 min; typed 114 439
  - Jaroměř, Terminál HD → Dvůr Králové nad Labem, autobusová stanice: ok; slots 17:31, real 17:31; exact / within 3 / all 2 / 2 / 6; 23 min; typed 30 208
  - Dvůr Králové nad Labem, autobusová stanice → Trutnov, autobusová stanice: ok; slots 17:55, real 16:43 17:55; exact / within 3 / all 2 / 2 / 10; 44 min; typed 54 229

### 406 Jičín-Nová Paka-Hostinné-Trutnov

Trutnov :40 in even hours (12:40, 14:38, 16:40) and Jičín :32 in odd hours (13:34, 15:32, 17:32) from 12:40 on: every 120, window 13:00 – 17:00 exact, 2 buses; the Trutnov 13:40 and Jičín 12:32 (12:32 by Jičín, železniční stanice and Stav: path check) are extra buses off the pattern. Nová Paka – Jičín shorts: two rounds by one bus (NP 13:30, 14:30; Jičín 14:04, 15:04), every 480 exact (every 60 would add 15:30 – 18:30 buses that do not run); out through Lužany as the 14:30 (the 13:30 goes straight, path check). Off the pattern: 13:00 and 17:00 NP – Jičín, 16:32 Jičín – NP, 14:32 Jičín – Hostinné, 18:10 Trutnov – NP. M rows 670964 → 406 (Semilsko) at Horka name trips that do not run on Tuesdays.

- **406**, every 120, 3 buses, window 13:00-17:00
  - Trutnov, autobusová stanice → Jičín, autobusová stanice: ok; slots 14:40 16:40, real 13:40 14:38 16:40; exact / within 3 / all 5 / 6 / 8; 103 min; typed 99
  - Jičín, autobusová stanice → Trutnov, autobusová stanice: ok; slots 13:32 15:32, real 13:34 15:32; exact / within 3 / all 5 / 6 / 8; 103 min; typed 31
  - Slots with no real bus 13:00-19:00: 18:40 from autobusová stanice
- **406 Nová Paka**, every 480, 1 bus, window 13:30-15:30
  - Nová Paka, autobusová stanice → Jičín, autobusová stanice: ok; slots 13:30 14:30, real 13:30 14:30; exact / within 3 / all 4 / 4 / 7; 27 min; typed 269 329
  - Jičín, autobusová stanice → Nová Paka, autobusová stanice: ok; slots 14:04 15:04, real 14:04 14:32 15:04; exact / within 3 / all 2 / 2 / 10; 24 min; typed 303 363

### 408 408 Trutnov-Radvanice-Adršpach

Every afternoon 408 Trutnov – Adršpach trip runs through at Adršpach, Horní Adršpach, železniční zastávka as 371 (Náchodsko) both ways, M rows: 408 12:35 → 371 13:30, 14:32 → 15:36, 16:40 → 17:40; 371 11:25 → 408 12:30, 13:30 → 14:35, 15:25 → 16:30 (and morning). 371 has 27 to 30 stops, 408 27: the joint line 371 + 408 belongs on the Náchodsko sheet (partner). Here only the Jívka, SKJ factory trip (Trutnov 13:35, back 14:12; no other bus) is a line, every 480, 1 bus. The 18:35 to Horní Vernéřovice is off the pattern.

- **408 Jívka**, every 480, 1 bus, window 13:30-15:30
  - Trutnov, autobusová stanice → Jívka, SKJ: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 1 / 2; 35 min; typed 274
  - Jívka, SKJ → Trutnov, autobusová stanice: ok; slots 14:12, real 14:12; exact / within 3 / all 1 / 1 / 1; 35 min; typed 311

### 414 Dvůr Králové n.L.-Vítězná-Nemojov-Dvůr Králové n.L.

One bus: round Kocbeře – Vítězná – Nemojov – Verdek at :38 in odd hours (13:38, 15:38, 17:43; the 12:35 goes the other way round), Kocléřov out and back at :38 in even hours (16:38 / 17:01, 18:38 / 19:00; the 14:39 goes on to Starobucké Debrné and back 15:07). Every 120 with DK twice, window 15:00 – 17:00 exact, 1 bus. At DK 414 arrives :21 – :33 and 522 leaves :35: DK is a BusLine pulse where several lines fit each arrival; no M row: no pair.

- **414**, every 120, 1 bus, window 15:30-17:30
  - Dvůr Králové nad Labem, autobusová stanice → Dvůr Králové nad Labem, autobusová stanice: ok; slots 15:38, real 15:38; exact / within 3 / all 2 / 2 / 7; 47 min; typed 37
  - Dvůr Králové nad Labem, autobusová stanice → Vítězná, Kocléřov, kašna: ok; slots 16:38, real 16:38; exact / within 3 / all 2 / 3 / 5; 21 min; typed 97
  - Vítězná, Kocléřov, kašna → Dvůr Králové nad Labem, autobusová stanice: ok; slots 17:01, real 17:01; exact / within 3 / all 1 / 2 / 6; 20 min; typed 0
  - Slots with no real bus 13:00-19:00: 17:38 from autobusová stanice, 13:01 from Kocléřov, kašna, 15:01 from Kocléřov, kašna

### 415 Dvůr Králové n.L.-Třebihošť-Bílá Třemešná-Dvůr Králové n.L.

One bus round Třebihošť both ways: 12:30 and 15:20 through Bílá Třemešná first, 14:20 and 16:50 through Doubravice, Trotina and Zdobín first (different stops). Every 480 circuit of the four rings, all exact (360 would add an 18:30). The 18:05 to Třebihošť, koupaliště is off the pattern.

- **415**, every 480, 1 bus, window 15:30-17:30
  - Dvůr Králové nad Labem, autobusová stanice → Dvůr Králové nad Labem, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 50 min; typed 209. Stands for the real 12:30
  - Dvůr Králové nad Labem, autobusová stanice → Dvůr Králové nad Labem, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 48 min; typed 319. Stands for the real 14:20
  - Dvůr Králové nad Labem, autobusová stanice → Dvůr Králové nad Labem, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 53 min; typed 379. Stands for the real 15:20
  - Dvůr Králové nad Labem, autobusová stanice → Dvůr Králové nad Labem, autobusová stanice: ok; slots 16:50, real 16:50; exact / within 3 / all 1 / 1 / 1; 48 min; typed 469

### 417 Dvůr Králové n.L.-Doubravice-Dubenec-Velichovky-Dvůr Králové n.L.

One bus: 12:05 to Dubenec, škola, 12:50 on to Libotov (M row inside 417), 12:58 back through Hřibojedy; 14:20 through Velichovky and Litíč to Libotov, 15:15 back (M row). Circuit every 480, five legs, all exact. The 16:00 through Malý Libotov to Dubenec, kovárna is off the pattern (Malý Libotov: coverage exception).

- **417**, every 480, 1 bus, window 15:30-17:30
  - Dvůr Králové nad Labem, autobusová stanice → Dubenec, škola: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 4; 25 min; typed 184. Stands for the real 12:05
  - Dubenec, škola → Libotov: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 7 min; typed 229. Stands for the real 12:50
  - Libotov → Dvůr Králové nad Labem, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 47 min; typed 237. Stands for the real 12:58
  - Dvůr Králové nad Labem, autobusová stanice → Libotov: ok; slots no slot, real 16:00; exact / within 3 / all 1 / 1 / 4; 54 min; typed 319. Stands for the real 14:20
  - Libotov → Dvůr Králové nad Labem, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 35 min; typed 374. Stands for the real 15:15

### 419 419 Dvůr Králové n.L.-Kohoutov-Hajnice

One bus: DK 12:43 and 14:33 to Kohoutov, Kladruby (back 13:07, 14:55), DK 17. listopadu 16:05 and DK 17:35 to Kohoutov, obecní úřad (back 16:25). Every 480 with the two Kladruby rounds, exact; the obecní úřad trips are off the pattern on the same road. 410/692410 → 419 M rows at Horní Žďár are morning only.

- **419**, every 480, 1 bus, window 14:30-16:30
  - Dvůr Králové nad Labem, autobusová stanice → Kohoutov, Kladruby: ok; slots 14:33, real 14:33; exact / within 3 / all 2 / 2 / 2; 21 min; typed 222 332
  - Kohoutov, Kladruby → Dvůr Králové nad Labem, autobusová stanice: ok; slots 14:55, real 14:55; exact / within 3 / all 2 / 2 / 3; 20 min; typed 246 354

### 462 Hostinné-Mostek-Bílá Třemešná-Dvůr Králové n.L.

Hostinné 14:45 → DK and DK 14:52 → Hostinné cross on the way: every 480, both exact, 2 buses. The 16:45 Hostinné – Mostek is off the pattern.

- **462**, every 480, 2 buses, window 15:30-17:30
  - Hostinné, autobusová stanice → Dvůr Králové nad Labem, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 46 min; typed 344. Stands for the real 14:45
  - Dvůr Králové nad Labem, autobusová stanice → Hostinné, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 2 / 2; 45 min; typed 351. Stands for the real 6:50, 14:52

### 522 Hořice-Miletín-Dvůr Králové n.Lab.

DK :35 and Hořice :35 hourly. One pair goes round Lanžov and Bílé Poličany (DK 12:30, Hořice 14:35), stops with no other bus: its own line every 480, exact, 1 bus. Ex4: the hourly line takes the other hours, every 480 with DK 13:35, 14:35, 15:35, 16:35, 17:35 and Hořice 11:08, 12:35, 13:35, 15:35, 16:35 (all real), 3 buses. Hořice – Miletín shorts off the pattern. M rows 692522 ⇄ 692520 (Hradecko · Jičínsko) at Miletín are morning only (7:09, 10:00).

- **522**, every 480, 3 buses, window 13:00-17:00
  - Dvůr Králové nad Labem, autobusová stanice → Hořice, autobusová stanice: ok; slots 13:35 14:35 15:35 16:35, real 13:35 14:35 15:35 16:35; exact / within 3 / all 7 / 7 / 9; 43 min; typed 34 274 334 394 454
  - Hořice, autobusová stanice → Dvůr Králové nad Labem, autobusová stanice: ok; slots 13:35 15:35 16:35, real 13:35 15:35 16:35; exact / within 3 / all 5 / 5 / 8; 45 min; typed 127 214 274 394 454
- **522 Lanžov**, every 480, 1 bus, window 14:10-16:10
  - Dvůr Králové nad Labem, autobusová stanice → Hořice, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 48 min; typed 209. Stands for the real 12:30
  - Hořice, autobusová stanice → Dvůr Králové nad Labem, autobusová stanice: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 51 min; typed 334

### 975 Jilemnice-Horka u St.Paky-Mostek-Dvůr Králové n.L.

DK :13 odd (13:13, 15:21 eight late, 17:13), Jilemnice :33 odd (13:38, 15:33, 17:33): every 120, 2 buses. Back by the road of the 15:33 (Bukovina u Čisté, Souvrať), which only the afternoon trips take. Read from the works timetable to 31 Aug 2027 (Dvůr Králové, 17. listopadu added). The cr-plan interline list (built from plan.json) labels 670975 / 671975 Semilsko; structure.json and scope.json put it here.

- **975**, every 120, 2 buses, window 15:30-17:30
  - Dvůr Králové nad Labem, autobusová stanice → Jilemnice, autobusové nádraží: ok; slots 17:13, real 17:13; exact / within 3 / all 4 / 5 / 6; 66 min; typed 12
  - Jilemnice, autobusové nádraží → Dvůr Králové nad Labem, autobusová stanice: ok; slots 15:33, real 15:33; exact / within 3 / all 3 / 4 / 6; 73 min; typed 32
  - Slots with no real bus 13:00-19:00: 15:13 from autobusová stanice, 13:33 from autobusové nádraží

### 301 301 Trutnov-Suchovršice-Úpice-Červený Kostelec-Náchod

Trutnov – Úpice, Červený Kostelec – Náchod and one through bus each way (Trutnov 14:40, Náchod 15:05). M rows 301 → 421 at Úpice: 12:35 → 13:02, 15:35 → 16:05; 421 → 301: 12:31 → 12:57, 13:21 → 13:42, 16:31 → 16:52 (421 Úpice – Maršov u Úpice, garáž). All afternoon Maršov trips of 421 (3 out, 3 back) are 301 buses: one Simutrans line 301 + 421 every 480 with both rounds, all exact, 1 bus; 301 has 19 stops on its part, 421 11, so it is drawn here (partner licence 642421). The 14:15 Trutnov → Úpice runs on as 422 14:43 (M row, once a day): a sentence on 422. Červený Kostelec – Náchod hourly (Náchod :05, ČK :35) minus the hour of the through bus: every 480 with four slots each way, 1 bus; the 12:35 from ČK and 18:05 from Náchod need a second bus and are off the pattern. Trutnov – Úpice, most II. odboje: 13:40 out, 14:15 back, 1 bus; at Úpice 4 buses arrive from Trutnov and 1 leaves off 301 + 421 (16:35, 17:35 end there; the CDS garage is at Maršov u Úpice): outstation, timed at the inbound rate; no vehicle source to name the buses. Through Trutnov – Náchod every 480, 2 buses. The 14:53 Rtyně – ČK and 19:00 ČK – Trutnov are off the pattern. Also M rows 642300 → 301 (Náchodsko) at Červený Kostelec and Úpice: 6:00, 9:35 and 18:35 only, one each; not regular.

- **301**, every 480, 2 buses, window 13:40-15:40
  - Trutnov, autobusová stanice → Náchod, autobusová stanice: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 1; 78 min; typed 339
  - Náchod, autobusová stanice → Trutnov, autobusová stanice: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 2; 85 min; typed 364
- **301 Náchod**, every 480, 1 bus, window 13:40-15:40
  - Náchod, autobusová stanice → Červený Kostelec, autobusová stanice: ok; slots 14:05, real 14:05; exact / within 3 / all 4 / 4 / 9; 20 min; typed 124 244 304 424
  - Červený Kostelec, autobusová stanice → Náchod, autobusová stanice: ok; slots 14:30, real 14:30; exact / within 3 / all 6 / 6 / 11; 20 min; typed 154 274 329 454
- **301 Úpice**, every 480, 1 bus, window 13:40-15:40
  - Trutnov, autobusová stanice → Úpice, most II. odboje: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 8; 29 min; typed 279
  - Úpice, most II. odboje → Trutnov, autobusová stanice: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 7; 30 min; typed 314
- **301 + 421**, every 480, 1 bus, window 13:40-15:40
  - Trutnov, autobusová stanice → Úpice, most F.L.Riegra: ok; slots 15:35, real 14:15 15:35; exact / within 3 / all 2 / 2 / 5; 26 min; typed 214 394
  - Úpice, most F.L.Riegra → Maršov u Úpice, garáž: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 4; 17 min; typed 241 424. Stands for the real 13:02, 16:05
  - Maršov u Úpice, garáž → Úpice, most F.L.Riegra: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 4; 19 min; typed 260 450. Stands for the real 13:21, 16:31
  - Úpice, most F.L.Riegra → Trutnov, autobusová stanice: ok; slots 13:42, real 13:42 14:17; exact / within 3 / all 3 / 3 / 13; 28 min; typed 281 471

### 421 421 Úpice-Hořičky-Česká Skalice

Partner licence 642421 (Náchodsko): read here for its Maršov u Úpice trips only, which are on 301 + 421. Its Úpice – Česká Skalice trips (passing check EACH WAY at Česká Skalice) stay on the Náchodsko sheet, as do its M rows to 642320 / 642307 at Česká Skalice.


### 422 422 Úpice-Maršov u Úpice-Hajnice

One bus, two rounds: Úpice 13:52, 14:43 to Hajnice, back 14:17, 15:09. Every 480 with both, exact. The 14:43 is the 301 bus from Trutnov 14:15 (M row, once a day): a sentence on the card. The back legs differ: 14:17 straight through Radeč, 15:09 through Maršov and Libňatov (path check); the stop list takes the 14:17 road, the Maršov road is on the out legs.

- **422**, every 480, 1 bus, window 13:50-15:50
  - Úpice, most F.L.Riegra → Hajnice, obecní úřad: ok; slots 13:52 14:43, real 13:52 14:43; exact / within 3 / all 2 / 2 / 3; 24 min; typed 291 342
  - Hajnice, obecní úřad → Úpice, most F.L.Riegra: ok; slots 14:17 15:09, real 14:17 15:09; exact / within 3 / all 2 / 3 / 4; 20 min; typed 316 368

### 423 423 Suchovršice-Úpice-Malé Svatoňovice-Malé Svatoňovice,Odolov

Two buses with no repeating minute. One: Malé Svatoňovice 13:05 → Suchovršice → 13:33 → Tmavý Důl → 14:19 → Úpice, on at 14:47 as 424 (M row) through Bohuslavice and Velké Svatoňovice to Malé Svatoňovice, on at 15:20 as 423 (M row) to Tmavý Důl, 15:40 → Suchovršice, 16:30 → Malé Svatoňovice. That is the Simutrans line 423 + 424, every 480, all seven legs exact, 1 bus, 94 entries. The other bus (Úpice 14:37, MS 15:05, Suchovršice 15:26, Úpice 15:38 to Odolov, Odolov 16:43, Úpice 17:37, Tmavý Důl 18:42, MS 18:05, Úpice 18:37) runs on the same roads, off the pattern (passing check EACH WAY at Úpice, most II. odboje). Step 4 FEWER on the MS → Suchovršice leg: its reading counts the other bus and the 15:40 Tmavý Důl trip passing MS; the slot itself is the real 13:05.

- **423 + 424**, every 480, 1 bus, window 15:30-17:30
  - Malé Svatoňovice, železniční stanice → Suchovršice, hasičská zbrojnice: FEWER; slots no slot, real 16:05 17:05; exact / within 3 / all 1 / 1 / 6; 16 min; typed 244. Stands for the real 13:05
  - Suchovršice, hasičská zbrojnice → Rtyně v Podkrkonoší, Tmavý Důl: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 44 min; typed 272. Stands for the real 13:33
  - Rtyně v Podkrkonoší, Tmavý Důl → Úpice, most F.L.Riegra: ok; slots no slot, real 15:40; exact / within 3 / all 1 / 1 / 5; 26 min; typed 318. Stands for the real 14:19
  - Úpice, most F.L.Riegra → Malé Svatoňovice, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 5; 32 min; typed 346. Stands for the real 14:47
  - Malé Svatoňovice, železniční stanice → Rtyně v Podkrkonoší, Tmavý Důl: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 5; 12 min; typed 379. Stands for the real 15:20
  - Rtyně v Podkrkonoší, Tmavý Důl → Suchovršice, hasičská zbrojnice: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 2; 41 min; typed 399
  - Suchovršice, hasičská zbrojnice → Malé Svatoňovice, železniční stanice: ok; slots 16:30, real 16:30; exact / within 3 / all 1 / 2 / 5; 23 min; typed 449

### 424 424 Suchovršice-Úpice-Malé Svatoňovice-Velké Svatoňovice-Trutnov

On the card of 423 (423 + 424). The 13:06 Bohuslavice – Úpice, 15:33 Úpice – Bohuslavice, 16:00 Bohuslavice – Úpice, Veselka and 17:42 Úpice loop run on roads the 14:47 and 301 cover; off the pattern (passing check ONE WAY).


### 100425 Praha,Černý Most - Městec Králové - Trutnov - Pec pod Sněžkou

Trutnov 14:27, 16:27 (18:32 by POLKOST), Praha 13:10, 15:10, 17:10 (+20:10): every 120, Trutnov :27 even, Praha :10 odd, 3 coaches. Hořice 13:22 → Praha (short) off the pattern. Coach of the end away from Praha (plan).

- **100425**, every 120, 3 buses, window 15:30-17:30
  - Trutnov, autobusová stanice → Praha, Černý Most: ok; slots 16:27, real 16:27; exact / within 3 / all 2 / 2 / 7; 143 min; typed 86
  - Praha, Černý Most → Trutnov, autobusová stanice: ok; slots 17:10, real 17:10; exact / within 3 / all 5 / 5 / 6; 138 min; typed 9
  - Slots with no real bus 13:00-19:00: 18:27 from autobusová stanice

### 169223 Praha - Pec pod Sněžkou

Praha 12:40, 16:20 (and 7:45, 8:55, 10:55), Pec 13:17, 16:15, 17:10 (and 7:00, 11:45): no repeating interval. Every 480 with Praha 12:40, 16:20 and Pec 13:17, 16:15, all exact, 2 coaches; Pec 17:10 off. The 16:15 from Pec runs through Velká Úpa, Vavřincův Důl and Mladé Buky, železniční zastávka (path check). Trip 103 16:20 runs Monday – Thursday, trip 153 at the same minute on Fridays: every workday.

- **169223**, every 480, 2 buses, window 15:30-17:30
  - Praha, Černý Most → Pec pod Sněžkou, autobusová stanice: ok; slots 16:20, real 16:20; exact / within 3 / all 2 / 2 / 5; 153 min; typed 219 439
  - Pec pod Sněžkou, autobusová stanice → Praha, Černý Most: ok; slots 16:15, real 16:15 17:10; exact / within 3 / all 2 / 2 / 5; 164 min; typed 256 434

### 169230 Praha-Turnov-Semily-Jilemnice-Vrchlabí-Špindlerův Mlýn

One trip each way on workdays (Praha 9:45, Špindlerův Mlýn 13:05; Friday trips not used). Every 480, window 9:00 – 14:00, 1 coach; the repeat 17:45 from Praha has no coach (listed).

- **169230**, every 480, 1 bus, window 9:00-14:00
  - Praha, Černý Most → Špindlerův Mlýn, autobusová stanice: ok; slots 9:45, real 9:45; exact / within 3 / all 1 / 1 / 1; 145 min; typed 44
  - Špindlerův Mlýn, autobusová stanice → Praha, Černý Most: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 1; 160 min; typed 244
  - Slots with no real bus 13:00-19:00: 17:45 from Černý Most

### 330801 Lipno nad Vltavou-Český Krumlov-Tábor-Praha-Vrchlabí-Pec pod Sněžkou-Malá Úpa

On workdays only Praha, Černý Most 7:00 → Malá Úpa and Malá Úpa 15:30 → Praha, Hlavní nádraží (Lipno part on other days). Every 480 with an empty run Hlavní nádraží → Černý Most, 2 coaches by the rule (the round is longer than 480). Step 4 EMPTY: the 7:00 repeats at 15:00 and the 15:30 at 7:30 with no coach; unavoidable for a once-a-day coach at the 480 limit (Svitavsko 721852 precedent), listed.

- **330801**, every 480, 2 buses, window 6:30-16:00
  - Praha, Černý Most → Malá Úpa, Pomezní Boudy: EMPTY; slots 7:00 15:00(-), real 7:00; exact / within 3 / all 1 / 1 / 1; 190 min; typed 359
  - Malá Úpa, Pomezní Boudy → Praha, Hlavní nádraží: EMPTY; slots 7:30(-) 15:30, real 15:30; exact / within 3 / all 1 / 1 / 1; 235 min; typed 389
  - Praha, Hlavní nádraží → Praha, Černý Most: not timed
  - Slots with no real bus 13:00-19:00: 15:00 from Černý Most

### 690101 Pec p.Sněžkou-Janské Lázně-Trutnov-Dvůr Králové n.L.-Hradec Králové-Praha

Pec 12:05, 14:10, Praha 14:45, 16:50 (9:50 morning): every 480 with the four afternoon trips, exact, 3 coaches.

- **690101**, every 480, 3 buses, window 15:30-17:30
  - Pec pod Sněžkou, autobusová stanice → Praha, Černý Most: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 2; 180 min; typed 184 309. Stands for the real 12:05, 14:10
  - Praha, Černý Most → Pec pod Sněžkou, autobusová stanice: ok; slots 16:50, real 16:50; exact / within 3 / all 2 / 2 / 3; 168 min; typed 344 469

### 690102 Pec p.Sněžkou-Janské Lázně-Trutnov-Nová Paka-Jičín-Praha

Trutnov 6:55 and Pec 9:10 to Praha in the morning, Praha 15:55 and 18:05 to Trutnov: the coaches sleep in Trutnov. Every 480 with Trutnov 6:55 / Praha 15:55, 2 coaches; Step 4 EMPTY because the repeats (14:55 from Trutnov, 7:55 from Praha) have no coach, listed. Pec 9:10 and Praha 18:05 off.

- **690102**, every 480, 2 buses, window 6:30-18:30
  - Trutnov, autobusová stanice → Praha, Černý Most: EMPTY; slots 6:55 14:55(-), real 6:55 9:55; exact / within 3 / all 1 / 1 / 2; 132 min; typed 354
  - Praha, Černý Most → Trutnov, autobusová stanice: EMPTY; slots 7:55(-) 15:55, real 15:55 18:05; exact / within 3 / all 1 / 1 / 2; 132 min; typed 414
  - Slots with no real bus 13:00-19:00: 14:55 from autobusová stanice

### 690405 Špindlerův Mlýn - Vrchlabí - Jilemnice - Jičín - Mladá Boleslav- Praha

Špindlerův Mlýn :58 odd (13:55, 15:58, 17:58; 9:58, 11:58), Praha :00 odd (12:55, 15:00, 17:00): every 120, 5 coaches. Stop list by the 15:58 (through Studenec, u Trojice). Praha 14:35 → Vrchlabí and Špindlerův Mlýn 18:50 → Vrchlabí are short trips off the pattern. M rows from Liberecký kraj lines (670370, 671370, 670960, 540960) at Jičín and Jilemnice are connections: their target trips started an hour earlier (not end to start).

- **690405**, every 120, 5 buses, window 15:30-17:30
  - Špindlerův Mlýn, autobusová stanice → Praha, Černý Most: ok; slots 15:58, real 15:58; exact / within 3 / all 5 / 6 / 7; 182 min; typed 57
  - Praha, Černý Most → Špindlerův Mlýn, autobusová stanice: ok; slots 17:00, real 17:00; exact / within 3 / all 5 / 5 / 6; 179 min; typed 119
  - Slots with no real bus 13:00-19:00: 13:00 from Černý Most

### MHD Trutnov 1 Hor.Staré Město,Rýchorská-aut.st.-Poříčí,nám.-Poříčí,Petříkovická

Horní Staré Město :15 / :50 to Petříkovická and :30 to Poříčí, náměstí: every 60 with three slots, 23 of 33 trips exact. Back from Poříčí (read at náměstí): 13:20 – 17:45 every 15 to 25 minutes with drifting minutes; several of these buses come from 214 (Lhota 14:50 → Petříkovická 15:00, M row) and 215 (M rows). No three-slot hourly set passes Step 4 back; the step4 search's FIXABLE candidate (every 90 with five slots) would give a different rate each way and five Also-at values for a 3-an-hour line, so the simplest even pattern at the real rate (:05, :25, :45 at náměstí) is kept, approximate (7 of 16 exact, worst 10). Every bus runs to Petříkovická (the Poříčí, náměstí shorts extended by 4 stops; the typed :30 slot stands for those shorts). 3 buses. The 17:20 to Porfix (branch check) is one trip; Porfix is on the line.

- **MHD Trutnov 1**, every 60, 3 buses, window 15:30-17:30
  - Trutnov, Horní Staré Město, hřiště → Trutnov, Poříčí, Petříkovická: ok; slots 15:30 15:50 16:15 16:30 16:50 17:15(-), real 15:30 15:50 16:15 16:30 16:50 17:20; exact / within 3 / all 23 / 23 / 33; 23 min; typed 14 29 49
  - Trutnov, Poříčí, Petříkovická → Trutnov, Horní Staré Město, hřiště: EMPTY; slots 15:40 16:00 16:20(-) 16:40(-) 17:00(-) 17:20, real 15:40 16:00 16:15 16:30 16:55 17:20; exact / within 3 / all 15 / 16 / 37; 23 min; typed 19 39 59
  - Slots with no real bus 13:00-19:00: 13:15 from Horní Staré Město, hřiště, 13:30 from Horní Staré Město, hřiště, 13:50 from Horní Staré Město, hřiště, 14:15 from Horní Staré Město, hřiště, 17:15 from Horní Staré Město, hřiště, 17:30 from Horní Staré Město, hřiště, 17:50 from Horní Staré Město, hřiště, 18:30 from Horní Staré Město, hřiště, 18:50 from Horní Staré Město, hřiště, 13:00 from Poříčí, Petříkovická, 13:20 from Poříčí, Petříkovická, 13:40 from Poříčí, Petříkovická, 14:20 from Poříčí, Petříkovická, 14:40 from Poříčí, Petříkovická, 16:20 from Poříčí, Petříkovická, 16:40 from Poříčí, Petříkovická, 17:00 from Poříčí, Petříkovická, 18:00 from Poříčí, Petříkovická, 18:20 from Poříčí, Petříkovická, 18:40 from Poříčí, Petříkovická

### MHD Trutnov 2 Hor.Staré Město,Rýchorská-aut.st.-ZŠ Komenského-Volanov,točna-Dolce točna

One bus, two rounds: Horní Staré Město 13:30, 15:05 to Dolce, točna, back 14:04, 15:34. Every 90 would miss the 15:05 by 5 and add a 16:30 that does not run: every 480 with both rounds, exact. Průmyslová / průmyslová zóna shorts off the pattern.

- **MHD Trutnov 2**, every 480, 1 bus, window 13:20-15:20
  - Trutnov, Horní Staré Město, hřiště → Trutnov, Dolce točna: ok; slots 13:30 15:05, real 13:30 15:05; exact / within 3 / all 2 / 2 / 3; 24 min; typed 269 364
  - Trutnov, Dolce točna → Trutnov, Horní Staré Město, hřiště: ok; slots 14:04, real 14:04; exact / within 3 / all 2 / 2 / 3; 32 min; typed 303 393

### MHD Trutnov 4 Hor.Staré Město,Rýchorská-aut.st.-ZŠ Komenského-nemocnice-Poříčí,nám.-Lhota,točna

Horní Staré Město :10, Lhota :14 hourly (13:14 / 14:06 via Rýchorská; 18:00 early): every 60, 2 buses. The 14:50 Lhota – Petříkovická (on as 211 15:00, M row) and 15:18 Petříkovická – HSM are off the pattern.

- **MHD Trutnov 4**, every 60, 2 buses, window 15:30-17:30
  - Trutnov, Horní Staré Město, hřiště → Trutnov, Lhota, točna: ok; slots 16:10 17:10, real 16:10 17:10; exact / within 3 / all 8 / 9 / 11; 44 min; typed 9
  - Trutnov, Lhota, točna → Trutnov, Horní Staré Město, hřiště: ok; slots 16:14 17:14, real 16:14 17:14; exact / within 3 / all 7 / 9 / 11; 47 min; typed 13
  - Slots with no real bus 13:00-19:00: 18:10 from Horní Staré Město, hřiště, 15:14 from Lhota, točna

### MHD Trutnov 5 aut.st.-Poříčí,nám.-Voletiny,točna-Libeč,točna

Seven trips, all run by buses of lines 1 and 6 (M rows in the town JDF: 211 14:00 → 215 14:10 at Poříčí, Benešova; 215 14:20 → 211 14:30 and 215 16:25 → 211 16:35 at Poříčí, náměstí; 215 13:00 → 216 13:15 at the bus station; mornings 216 → 215 6:55, 7:50). Voletiny, točna, Libeč, K Lesu, točna, Poříčí, Růžová cesta and kolonie have no other afternoon bus. One Simutrans line MHD Trutnov 1 + 5 every 480: 211 14:00 → 215 14:10 → 215 14:20, empty back, 215 16:25, empty back, 1 bus. The 13:00 is off the pattern.

- **MHD Trutnov 1 + 5**, every 480, 1 bus, window 13:00-15:00
  - Trutnov, autobusová stanice → Trutnov, Poříčí, Benešova: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 2; 9 min; typed 299
  - Trutnov, Poříčí, Benešova → Trutnov, Libeč, točna: ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 1; 9 min; typed 309
  - Trutnov, Libeč, točna → Trutnov, Poříčí, náměstí: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 1; 9 min; typed 319
  - Trutnov, Poříčí, náměstí → Trutnov, autobusová stanice: not timed
  - Trutnov, autobusová stanice → Trutnov, Poříčí, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 9 min; typed 444. Stands for the real 16:25
  - Trutnov, Poříčí, náměstí → Trutnov, autobusová stanice: not timed

### MHD Trutnov 6 aut.st.-Hor.Staré Město,Rýchorská

Bus station – Horní Staré Město shuttle, 8 minutes, about twice an hour, irregular. Every 120 with four slots each way (bus station 14:05, 15:00 ≡ 17:00, 15:25, 15:45; HSM 14:00 ≡ 16:00, 14:40 ≡ 16:40, 15:00 ≡ 17:00, 15:35), 7 and 5 exact; 3 buses by the rule. Its stops are all on line 1, but it is a regular peak line, so it is its own line. At HSM 211 arrives and 216 leaves 2 to 7 minutes later 4 of 19 times (and back 3 of 7): no M row, no constant wait: no pair.

- **MHD Trutnov 6**, every 120, 3 buses, window 15:10-17:10
  - Trutnov, autobusová stanice → Trutnov, Horní Staré Město, hřiště: ok; slots 15:25 15:45 16:05 17:00, real 15:25 15:45 16:05 17:00; exact / within 3 / all 7 / 7 / 13; 8 min; typed 24 44 64 119
  - Trutnov, Horní Staré Město, hřiště → Trutnov, autobusová stanice: ok; slots 15:35 16:00 16:40 17:00, real 15:35 16:00 16:40 17:00; exact / within 3 / all 5 / 5 / 17; 8 min; typed 34 59 99 119
  - Slots with no real bus 13:00-19:00: 13:00 from autobusová stanice, 13:25 from autobusová stanice, 13:45 from autobusová stanice, 15:00 from autobusová stanice, 17:45 from autobusová stanice, 18:05 from autobusová stanice, 13:00 from Horní Staré Město, hřiště, 13:35 from Horní Staré Město, hřiště, 14:00 from Horní Staré Město, hřiště, 14:40 from Horní Staré Město, hřiště, 17:35 from Horní Staré Město, hřiště, 18:00 from Horní Staré Město, hřiště, 18:40 from Horní Staré Město, hřiště

### MHD Trutnov 7 aut.st.-Humlův Kopec-Nové Dvory-ZŠ Komenského-Bojiště-aut.st.

A loop from the bus station hourly at :55 until 15:55, 50 minutes, 1 bus; window 13:00 – 16:00. 695213 (one 17:10 loop) runs over its stops. The last loop is 15:55: the hourly slots from 16:55 have no bus (approximate in the default model hour 15:30 – 17:30).

- **MHD Trutnov 7**, every 60, 1 bus, window 13:00-16:00
  - Trutnov, autobusová stanice → Trutnov, autobusová stanice: ok; slots 13:55 14:55 15:55, real 13:55 14:55 15:55; exact / within 3 / all 7 / 7 / 9; 50 min; typed 54
  - Slots with no real bus 13:00-19:00: 16:55 from autobusová stanice, 17:55 from autobusová stanice, 18:55 from autobusová stanice

### MHD Dvůr Králové 1 MHD linka č.1 Dvůr Králové nad Labem-nemocnice-ZOO-Strž-kostel-aut.st.-žel.st.

One bus all afternoon from the railway station: :03 even to Strž, :40 to the church, :23 odd to the ZOO (17:23 to Strž, 18:03 to the hospital after 17:00). Every 120 with three out-and-backs, window 14:00 – 16:00 exact, 1 bus. Step 4 FEWER on church → station: its reading also counts the Strž and ZOO trips that pass the church; the 15:00 slot is the real 15:00. After 17:00 the :23 goes to Strž (17:23) and the 18:03 to the hospital, so the ZOO slot 17:23 has no bus (approximate in the default model hour).

- **MHD Dvůr Králové 1**, every 120, 1 bus, window 14:00-16:00
  - Dvůr Králové nad Labem, železniční stanice → Dvůr Králové nad Labem, Strž: ok; slots 14:03, real 14:03; exact / within 3 / all 2 / 2 / 6; 12 min; typed 62
  - Dvůr Králové nad Labem, Strž → Dvůr Králové nad Labem, železniční stanice: ok; slots 14:17, real 14:17; exact / within 3 / all 2 / 2 / 6; 13 min; typed 76
  - Dvůr Králové nad Labem, železniční stanice → Dvůr Králové nad Labem, kostel: ok; slots 14:40, real 14:40; exact / within 3 / all 4 / 4 / 13; 8 min; typed 99
  - Dvůr Králové nad Labem, kostel → Dvůr Králové nad Labem, železniční stanice: FEWER; slots 15:00, real 14:22 15:00 15:40; exact / within 3 / all 1 / 4 / 15; 12 min; typed 119
  - Dvůr Králové nad Labem, železniční stanice → Dvůr Králové nad Labem, ZOO: ok; slots 15:23, real 15:23; exact / within 3 / all 1 / 1 / 2; 10 min; typed 22
  - Dvůr Králové nad Labem, ZOO → Dvůr Králové nad Labem, železniční stanice: ok; slots 15:35, real 15:35; exact / within 3 / all 1 / 1 / 1; 15 min; typed 34
  - Slots with no real bus 13:00-19:00: 18:03 from železniční stanice, 18:17 from Strž, 13:00 from kostel, 13:23 from železniční stanice, 17:23 from železniční stanice, 13:35 from ZOO, 17:35 from ZOO

### MHD Dvůr Králové 2 MHD linka č.2 Dvůr Králové n.L.-Strž/Žireč-aut.st.-nemocnice-aut.st.-Žireč/Strž

A loop Žireč – town – Žireč hourly at :03 (14:03, 15:03), 1 bus; the 16:03 ends at the bus station and the 13:35 / 17:13 / 17:49 are the bus's way out and back. Window 13:30 – 15:30. Stop list by the 15:03 (past the cemetery). Tuesday / Thursday-only morning trips (13, 17) are not used. No loop at 16:03 (that bus ends at the bus station) or 17:03: approximate in the default model hour.

- **MHD Dvůr Králové 2**, every 60, 1 bus, window 13:30-15:30
  - Dvůr Králové nad Labem, Žireč → Dvůr Králové nad Labem, Žireč: ok; slots 14:03 15:03, real 14:03 15:03; exact / within 3 / all 2 / 2 / 2; 42 min; typed 2
  - Slots with no real bus 13:00-19:00: 13:03 from Žireč, 16:03 from Žireč, 17:03 from Žireč, 18:03 from Žireč

### Špindlerův Mlýn – Špindlerova bouda Špindlerův Mlýn - Špindlerova bouda

Ski season. Špindlerova bouda :00, P2 :30 hourly until 17:00, exact, 1 bus.

- **696001**, every 60, 1 bus, window 15:30-17:30
  - Špindlerův Mlýn, Parkoviště P2 - Hromovka a Svatý Petr → Špindlerův Mlýn, Špindlerova bouda: ok; slots 15:30 16:30, real 15:30 16:30; exact / within 3 / all 9 / 9 / 9; 22 min; typed 29
  - Špindlerův Mlýn, Špindlerova bouda → Špindlerův Mlýn, Parkoviště P2 - Hromovka a Svatý Petr: ok; slots 16:00 17:00, real 16:00 17:00; exact / within 3 / all 9 / 9 / 9; 17 min; typed 59
  - Slots with no real bus 13:00-19:00: 17:30 from Parkoviště P2 - Hromovka a Svatý Petr, 18:30 from Parkoviště P2 - Hromovka a Svatý Petr, 18:00 from Špindlerova bouda

### Skibus 1 SKIBUS 1: Hromovka - Bedřichov - Centrum - Svatý Petr - Medvědín

Ski bus 1, a 70-minute loop from P2 (passing P2 in the middle) every 75 minutes: 12:45, 14:00, 15:15, 16:30. No allowed interval is 75 (72 drifts 6 minutes by 16:30): every 480 with the four loops, exact, 1 bus.

- **Skibus 1**, every 480, 1 bus, window 15:30-17:30
  - Špindlerův Mlýn, Parkoviště P2 - Hromovka a Svatý Petr → Špindlerův Mlýn, Parkoviště P2 - Hromovka a Svatý Petr: ok; slots 16:30, real 16:30; exact / within 3 / all 4 / 4 / 8; 70 min; typed 224 299 374 449

### Skibus 2 Skibus 2: Medvědín - Svatý Petr - Stoh

Ski bus 2, a 29-minute loop from P3 at 12:45, 13:30, 14:15, 15:10, 15:45, 16:25 (no repeating minute): every 480 with the six, exact, 1 bus. The 17:00 ends in the centre.

- **Skibus 2**, every 480, 1 bus, window 15:30-17:30
  - Špindlerův Mlýn, Parkoviště P3 - Medvědín → Špindlerův Mlýn, Parkoviště P3 - Medvědín: ok; slots 15:45 16:25, real 15:45 16:25; exact / within 3 / all 6 / 6 / 11; 29 min; typed 224 269 314 369 404 444

### Skibus 3 Skibus 3: Labská - Hromovka - Medvědín

Ski bus 3, Labská – terminal – Hromovka – P3 and back, one bus: Labská 12:50, 13:55, 14:55, terminal 13:20, 14:25, 15:30 (65 minutes apart, no allowed interval): every 480, exact, 1 bus. The 16:05 loop is off the pattern.

- **Skibus 3**, every 480, 1 bus, window 14:20-16:20
  - Špindlerův Mlýn, Labská → Špindlerův Mlýn, parkovací terminál: ok; slots 14:55, real 14:55 16:05; exact / within 3 / all 3 / 3 / 9; 24 min; typed 229 294 354
  - Špindlerův Mlýn, parkovací terminál → Špindlerův Mlýn, Labská: ok; slots 14:25 15:30, real 14:25 15:30 16:08; exact / within 3 / all 3 / 3 / 9; 24 min; typed 259 324 389

### Not modelled

- 404: Trutnov – Svoboda – Janské Lázně, mostly in the morning. In the afternoon only Trutnov 13:50 to Pec, Janské Lázně 16:55 to Trutnov and the short trips Svoboda – Janské Lázně (12:48, 13:05 back, 16:48). Every stop of these trips is on 410 and 453 (Pec pod Sněžkou, dopravní terminál and Velká Úpa, Tetřívek on 453), so 404 has no Simutrans line of its own.
- 457: Four trips a day; in the afternoon Pecka 15:30 – Borovnička 15:47, on at 15:55 to Nová Paka. Borovnička and Borovnice are on 975, Vidochov and Vrchovina on 406, and Pecka, náměstí on 536 (Hradecko · Jičínsko sheet) all afternoon, so 457 has no Simutrans line of its own.
- 695213: Four trips a day round Humlův Kopec and the hospital; in the afternoon one, 17:10 from the bus station through Humlův Kopec, Novodvorská and Výsluní. All its stops are on MHD Trutnov 7, so it has no Simutrans line of its own.
- 696002: Two morning trips (6:25, 7:05); no afternoon service. All its stops are on the ski buses and 696001.

## Found in the data

- The town JDFs of Trutnov and Vrchlabí spell four stops differently from the regional ones (Trutnov, Hřbitov; Vrchlabí, Autobusové stanoviště, Nemocnice, Náměstí T.G.Masaryka); they are joined by name (`stop_name_fixed`), not by `terminus_alias` (which is empty). The Dvůr Králové town JDFs write "Dvůr Králové n.L." in front, as the regional ones do.
- Dvůr Králové nad Labem, autobusová stanice and 17. listopadu are two stops: thirteen licences run works timetables to 31 Aug 2027 (MHD 2 to 31 May) that add 17. listopadu and start or end a few trips there. They are modelled as run; nothing is merged.
- 692410 has three versions valid on 15 Dec: the regular one, a works timetable to 31 Aug 2027 (DK, 17. listopadu) and a detour to 31 Dec 2026 (Holohlavy, JIPA instead of Holohlavy, a few minutes shifted). The shared rule takes the shortest (the detour); the short detour gives way to the regular state, here the long works version.
- Day-specific trips: 695482 trips 13 and 17 (9:03, 10:03) run on Tuesdays and Thursdays only, morning, not used. 169223 trip 103 (16:20) runs Monday – Thursday and trip 153 at the same minute on Fridays. Friday-only trips of 169230, 330801 and 690405 are not used.
- 8 trips list a stop twice in a row; the local reader keeps it once. No trip is out of tariff order.
- 642421 has 33 trips on the day in the shared reader.

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Plates: there is no vehicle source yet. Worth checking first: 403 + 453 at Malá Úpa and 452 + 413 at Hostinné (timetable evidence only, no M row), whether the 451 + 407 back direction runs as inferred, and where the Úpice-bound 301 buses go (16:35, 17:35).
- Guaranteed connections and timed hubs; stands.
- The sheet page: 04_roster and 06_render were not run.

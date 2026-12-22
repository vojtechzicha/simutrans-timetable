# Method check, Vsetínsko · Valašsko, 22 Dec 2026

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026; 79 licences of 56 lines (scope.json), each read from its version valid on the day. 101, 100 and 502 run the versions valid 13 Dec 2026 – 12 Jun 2027, because of the closed railway Vsetín – Střelná. Written by `scripts/record.py` from the typed lines; the reasons are hand-written in `authoring/record_1222.py`. It replaces the check of 12 Dec 2026.

## Summary

- 53 cards, 79 Simutrans lines, 104 buses, 165 timed rows, 181 typed departures; 15 lines every 480, the longest with 4 timed rows. Before: 62 lines, 91 buses, 160 rows, 180 typed departures, 7 lines every 480.
- 833 real trips leave between 12:00 and 20:00. 393 are on the minute of a slot of their own number, 607 within 10 minutes; 60 do not run from end to end on one typed line, each is named below.
- Coverage: 569 stops served 13:00–19:00, 565 on a line; the others: Vlčková, zast. (one trip of 140 a day each way; 440 and 443 on Zlínsko); Vlčková, most (the same); Vlčková, točna (the same); Všechovice, autobusová stanice (two trips of 631; 537, 538, 943, 945 and 946 on Přerovsko and Kroměřížsko).

## How it was decided

- Trips are read at the stops they pass, not by their ends; short trips on a longer line's road count as its departures.
- Four or more trips each way on a pair of ends: two rows on the plainest interval that gives at least the real number of departures and is nearest to it. A shorter interval is kept only where it is the line's own clock (its real trips within 3 minutes) and needs no more buses: 602, 606 and 607 every 30, 603, 604, 624, 628, 630, 640, 641, 648, 651, 662 Pustevny. It never doubles the real number: 645 (4 trips each way) is every 120 though every 60 would hit its minutes. The one exception is 101 Střelná, every 60 for 4 / 5 (see there).
- A real fast bus has a line of its own where a plain interval fits: 101 rychlík. Three trips or fewer each way and shift, factory and school trips: the real departures every 480. Where such trips repeat every 180 or 240 minutes all day (979 Bílá, 644 Jablůnka) they are typed so, with one value a row.
- Every bus round was followed with the real running times and turns of at least 2 minutes; shorter turns are real ones: 601 at Červenka and 602 at Horní Jasenka (1 minute), 607 at Rybníky, 623 at Oznice and Holešov, 624 at Mikulůvka (none).
- The lines of one road were set together: 101 (rychlík, Senice, Střelná, 101 + 641), 110 (Zlín, Vizovice), 120 and 620, 140 (Hošťálková at :10, Zlín at :40), 626 half an hour from 621, 630 half an hour from 631, 633 straight and by Vysoká in turn, 640 and 640 + 648, 649 and 661 to Podťaté, 651 and 654 by Vidče, 662 Pustevny and Kněhyně, 979 and its two others. On these roads the mean wait of a passenger who comes at any minute is as short as in the timetable, shorter, or at most 5 minutes longer (Valašská Polanka, rozcestí – Vsetín 29 against 24, Vsetín – Pozděchov 33 against 29, Pozděchov – Vsetín 28 against 24, Karolinka – rozcestí Soláň 28 against 24).
- Hubs kept at their real minutes: rozcestí Soláň (640 at :21 and :36, 661 at :19, 649 at :22), Prostřední Bečva, rozcestí Nová (662 and 979 at :50 out and :07 back, a guaranteed connection), Bílá (979 at 15:33 and 15:35, where 348 of Frýdecko · Těšínsko waits), Vsetín (101 rychlík in at :57 before the M7 at :00, 101 Střelná in at :45 before Ex2 at :57 and out at :05 after Ex2 at :01) and Horní Lideč (101 rychlík with the hourly 592 of Zlínsko, in at :31 and out at :22, and from 9 February with S2, in at :28 and out at :30).

## Lines

Real and typed: trips of the line's own number each way on its busiest stretch, 12:00–20:00. Off: real trips on the minute / within 10 minutes / all, and the furthest.

| Line | Simutrans line | Every | Minutes out / back | Buses | Busiest stretch | Real | Typed | Off |
|---|---|---|---|---|---|---|---|---|
| 100 | 100 | 480 | 14:45 / 16:30 | 1 | rozcestí – restaurace | 3 / 2 | 2 / 2 | 2 / 2 / 2, 0 |
| 101 | 101 Valašská Senice | 120 | 13:15 15:15 17:15 19:15 / 12:20 14:20 16:20 18:20 | 1 | u železniční stanice – rozcestí | 15 / 14 | 18 / 18 | 10 / 21 / 31, 50 |
|  | 101 rychlík | 120 | 12:50 14:50 16:50 18:50 / 13:26 15:26 17:26 19:26 | 1 | | | | |
|  | 101 Střelná | 60 | :05 / :05 | 2 | | | | |
|  | 101 + 641 | 480 | 12:35 15:40 / 13:30 17:30 / 14:08 18:08 / 14:30 18:25 | 1 | | | | |
| 102 | 102 | 120 | 12:40 14:40 16:40 18:40 / 13:35 15:35 17:35 19:35 | 1 | pila – u železniční stanice | 4 / 3 | 4 / 4 | 3 / 4 / 8, 38 |
| 110 | 110 Zlín | 120 | 12:45 14:45 16:45 18:45 / 12:20 14:20 16:20 18:20 | 2 | Na čtvrti – požární zbrojnice | 10 / 9 | 10 / 10 | 7 / 9 / 20, 55 |
|  | 110 Vizovice | 120 | 12:20 14:20 16:20 18:20 / 13:25 15:25 17:25 19:25 | 1 | | | | |
|  | 110 Pozděchov | 480 | 12:05 17:15 / 13:05 17:50 | 1 | | | | |
| 120 | 120 | 30 | :03 :33 / :00 :30 | 8 | Syrákov – Lůžko | 14 / 13 | 16 / 16 | 22 / 31 / 31, 5 |
| 140 | 140 Zlín | 120 | 13:40 15:40 17:40 19:40 / 13:46 15:46 17:46 19:46 | 2 | rozcestí Ratiboř – Bobrky | 13 / 12 | 13 / 13 | 15 / 17 / 25, 60 |
|  | 140 Hošťálková | 60 | :10 / :01 | 2 | | | | |
|  | 140 + 641 | 480 | 12:16 / 14:08 / 14:25 | 1 | | | | |
| 502 | 502 | 60 | :04 / :37 | 1 | rybník – škola | 8 / 7 | 8 / 8 | 1 / 11 / 14, 17 |
| 620 | 620 | 30 | :15 :45 / :14 :44 | 4 | restaurace – Žabárna | 17 / 16 | 16 / 16 | 10 / 27 / 34, 14 |
| 621 | 621 | 120 | 12:28 14:28 16:28 18:28 / 12:30 14:30 16:30 18:30 | 2 | restaurace U Bušů – škola | 5 / 5 | 5 / 5 | 9 / 10 / 10, 10 |
|  | 621 Malá Bystřice | 480 | 13:03 / 13:55 | 1 | | | | |
| 622 | 622 | 90 | 12:22 13:52 15:22 16:52 18:22 19:52 / 12:58 14:28 15:58 17:28 18:58 | 1 | Dolinky – přehrada | 5 / 5 | 5 / 5 | 4 / 6 / 10, 43 |
| 623 | 623 | 60 | :50 / :59 / :25 | 1 | obecní úřad – pošta | 9 / 9 | 12 / 12 | 21 / 23 / 24, 20 |
|  | 623 vozovna | 120 | 12:50 14:50 16:50 18:50 / 13:04 15:04 17:04 19:04 | 1 | | | | |
| 624 | 624 | 60 | :50 / :59 | 1 | u Marků – Čarabovská | 8 / 7 | 8 / 8 | 9 / 13 / 15, 14 |
| 625 | 625 + 632 | 120 | 12:30 14:30 16:30 18:30 / 13:00 15:00 17:00 19:00 / 13:30 15:30 17:30 19:30 / 12:10 14:10 16:10 18:10 | 1 | Brdky – Drážky | 4 / 4 | 4 / 4 | 4 / 6 / 8, 60 |
| 626 | 626 | 60 | :00 / :30 | 1 | Kelnar – Paseky | 13 / 13 | 14 / 14 | 6 / 12 / 26, 40 |
|  | 626 Hajdůšky | 80 | 12:20 13:40 15:00 16:20 17:40 19:00 / 12:37 13:57 15:17 16:37 17:57 19:17 | 1 | | | | |
| 627 | not modelled | | | | železniční stanice – rozcestí | 2 / 2 | 0 / 0 | |
| 628 | 628 | 30 | :22 :52 / :06 :36 | 1 | lom – škola | 12 / 12 | 16 / 16 | 8 / 22 / 24, 14 |
| 630 | 630 | 60 | :35 / :50 | 2 | rozcestí Lhota – dolní konec | 9 / 8 | 8 / 8 | 11 / 12 / 16, 30 |
| 631 | 631 | 60 | :05 / :00 | 2 | rozcestí – točna | 8 / 8 | 16 / 16 | 3 / 11 / 26, 30 |
|  | 631 Lázy | 80 | 12:17 13:37 14:57 16:17 17:37 18:57 / 12:40 14:00 15:20 16:40 18:00 19:20 | 1 | | | | |
| 632 | 625 + 632 | 120 | 12:30 14:30 16:30 18:30 / 13:00 15:00 17:00 19:00 / 13:30 15:30 17:30 19:30 / 12:10 14:10 16:10 18:10 | 1 | Masarykova rozcestí – Tesco | 7 / 6 | 10 / 10 | 6 / 9 / 14, 37 |
|  | 632 | 80 | 12:13 13:33 14:53 16:13 17:33 18:53 / 12:55 14:15 15:35 16:55 18:15 19:35 | 1 | | | | |
| 633 | 633 | 120 | 12:35 14:35 16:35 18:35 / 13:08 15:08 17:08 19:08 | 1 | CS CABOT – škola | 6 / 5 | 8 / 8 | 6 / 10 / 16, 56 |
|  | 633 Vysoká | 120 | 13:35 15:35 17:35 19:35 / 12:54 14:54 16:54 18:54 | 1 | | | | |
| 640 | 640 | 60 | :35 / :20 | 3 | obec – železniční stanice | 12 / 11 | 13 / 13 | 14 / 18 / 23, 30 |
|  | 640 + 648 | 120 | 12:05 14:05 16:05 18:05 / 13:06 15:06 17:06 19:06 | 1 | | | | |
|  | 640 + 641 | 480 | 12:20 / 14:13 | 1 | | | | |
| 641 | 101 + 641 | 480 | 12:35 15:40 / 13:30 17:30 / 14:08 18:08 / 14:30 18:25 | 1 | Na čtvrti – točna | 6 / 5 | 8 / 8 | 13 / 18 / 19, 15 |
|  | 140 + 641 | 480 | 12:16 / 14:08 / 14:25 | 1 | | | | |
|  | 640 + 641 | 480 | 12:20 / 14:13 | 1 | | | | |
|  | 641 | 60 | :35 / :00 | 1 | | | | |
| 643 | 643 | 480 | 12:52 / 13:45 / 14:05 / 14:45 | 1 | Jednota – Pod zákopů | 5 / 5 | 6 / 6 | 7 / 7 / 7, 0 |
|  | 643 Hovězí | 480 | 12:20 15:47 / 15:15 17:42 | 1 | | | | |
| 644 | 644 | 120 | 13:37 15:37 17:37 19:37 / 12:04 14:04 16:04 18:04 | 1 | obec – železniční stanice | 6 / 6 | 6 / 6 | 4 / 8 / 12, 56 |
|  | 644 Jablůnka | 240 | 13:00 17:00 / 14:10 18:10 | 1 | | | | |
| 645 | 645 | 120 | 12:32 14:32 16:32 18:32 / 12:07 14:07 16:07 18:07 | 1 | škola – Pod černým | 4 / 4 | 4 / 4 | 2 / 4 / 8, 60 |
| 646 | 646 | 60 | :45 / :13 | 1 | Hluboček – kovárna | 6 / 6 | 8 / 8 | 6 / 9 / 16, 41 |
|  | 646 + 647 | 120 | 13:00 15:00 17:00 19:00 / 13:10 15:10 17:10 19:10 / 13:40 15:40 17:40 19:40 | 1 | | | | |
| 647 | 646 + 647 | 120 | 13:00 15:00 17:00 19:00 / 13:10 15:10 17:10 19:10 / 13:40 15:40 17:40 19:40 | 1 | revír – u Kučerů | 4 / 4 | 4 / 4 | 3 / 4 / 8, 60 |
| 648 | 661 + 648 | 120 | 13:35 15:35 17:35 19:35 / 12:31 14:31 16:31 18:31 | 1 | Hluchá – Ráztoka | 8 / 8 | 12 / 12 | 10 / 12 / 18, 59 |
|  | 640 + 648 | 120 | 12:05 14:05 16:05 18:05 / 13:06 15:06 17:06 19:06 | 1 | | | | |
|  | 648 | 60 | :08 / :30 | 1 | | | | |
| 649 | 649 | 120 | 13:00 15:00 17:00 19:00 / 12:02 14:02 16:02 18:02 | 1 | rozcestí Tísňavy – U Vojvodíků | 6 / 6 | 8 / 8 | 2 / 5 / 8, 60 |
| 650 | 650 Dolní Paseky | 80 | 12:27 13:47 15:07 16:27 17:47 19:07 / 12:47 14:07 15:27 16:47 18:07 19:27 | 1 | Koryčanské paseky – 1.máje | 7 / 7 | 8 / 8 | 4 / 12 / 20, 32 |
|  | 650 Koryčanské paseky | 60 | :40 / :17 | 1 | | | | |
| 651 | 651 | 60 | :35 / :00 | 1 | Stračka – konečná | 11 / 10 | 12 / 12 | 8 / 13 / 26, 55 |
|  | 651 Rožnov | 120 | 12:48 14:48 16:48 18:48 / 13:10 15:10 17:10 19:10 | 1 | | | | |
|  | 651 Vidče | 120 | 12:25 14:25 16:25 18:25 / 13:20 15:20 17:20 19:20 | 1 | | | | |
| 652 | 652 | 480 | 13:15 / 14:15 | 1 | rozcestí – železniční stanice | 2 / 1 | 1 / 1 | 2 / 2 / 3, 57 |
| 653 | 653 | 40 | 12:35 13:15 13:55 14:35 15:15 15:55 16:35 17:15 17:55 18:35 19:15 19:55 | 2 | Staré Zubří – u Dořičáků | 9 / 9 | 12 / 12 | 5 / 12 / 16, 18 |
|  | 653 lesní závod | 480 | 13:45 / 14:00 | 1 | | | | |
| 654 | 654 | 120 | 12:35 14:35 16:35 18:35 / 12:00 14:00 16:00 18:00 | 1 | Videčská – autobusová stanice | 6 / 6 | 8 / 8 | 2 / 3 / 7, 60 |
| 661 | 661 Podťaté | 120 | 12:35 14:35 16:35 18:35 / 13:36 15:36 17:36 19:36 | 1 | Za kopcem – pila | 7 / 7 | 8 / 8 | 7 / 9 / 12, 45 |
|  | 661 + 648 | 120 | 13:35 15:35 17:35 19:35 / 12:31 14:31 16:31 18:31 | 1 | | | | |
| 662 | 662 Pustevny | 60 | :30 / :45 | 2 | Fojtství – Bártek | 13 / 12 | 12 / 12 | 16 / 19 / 24, 30 |
|  | 662 Kněhyně | 120 | 13:00 15:00 17:00 19:00 / 13:30 15:30 17:30 19:30 | 1 | | | | |
| 663 | 663 | 480 | 12:40 / 15:23 / 16:40 | 1 | autobusová stanice – u náměstí | 4 / 4 | 3 / 3 | 3 / 3 / 5, 166 |
| 979 | 979 | 180 | 12:35 13:35 15:35 16:35 18:35 19:35 / 13:50 14:50 16:50 17:50 19:50 | 2 | stará pošta – obecní úřad | 13 / 11 | 12 / 12 | 18 / 20 / 23, 30 |
|  | 979 Bílá | 180 | 14:35 17:35 / 12:35 15:35 18:35 | 1 | | | | |
|  | 979 Horní Bečva | 120 | 12:15 14:15 16:15 18:15 / 13:20 15:20 17:20 19:20 | 1 | | | | |
| 001101 | 001101 | 480 | 12:00 16:00 / 12:02 16:12 | 2 | rozcestí – u železniční stanice | 2 / 2 | 2 / 2 | 4 / 4 / 4, 0 |
| 940831 | not modelled | | | | none | 0 / 0 | 0 / 0 | |
| MHD Vsetín 1 | 601 Jasenice | 60 | :44 / :08 | 1 | Climax – Jasenice točna | 15 / 14 | 16 / 16 | 21 / 24 / 28, 30 |
|  | 601 Červenka | 60 | :12 / :38 | 1 | | | | |
| MHD Vsetín 2 | 602 | 30 | :26 :56 / :08 :38 | 1 | Dolní Jasenka – sídliště | 11 / 10 | 16 / 16 | 19 / 20 / 20, 7 |
| MHD Vsetín 3 | 603 | 60 | :31 / :59 | 1 | Bobrky – Vesník | 8 / 7 | 8 / 8 | 11 / 13 / 14, 19 |
| MHD Vsetín 4 | 604 | 60 | :08 / :45 | 1 | Dolní náměstí – dopravní terminál | 6 / 6 | 8 / 8 | 8 / 10 / 12, 15 |
| MHD Vsetín 6 | 606 | 30 | :24 :54 | 1 | Dolní náměstí – Kotovo | 12 / 12 | 16 / 16 | 10 / 11 / 12, 15 |
| MHD Vsetín 7 | 607 | 30 | :29 :59 / :08 :38 | 1 | rozcestí – Dolní náměstí | 12 / 10 | 16 / 16 | 16 / 22 / 22, 10 |
| MHD Vsetín 8 | 608 | 480 | 12:59 / 14:07 | 1 | rozcestí – škola | 1 / 1 | 1 / 1 | 2 / 2 / 2, 0 |
| MHD Vsetín 9 | not modelled | | | | rozcestí – škola | 2 / 0 | 0 / 0 | |
| MHD Vsetín 11 | 611 | 480 | 13:00 / 14:08 | 1 | Dolní náměstí – Kotovo | 2 / 1 | 1 / 1 | 2 / 3 / 3, 10 |
| MHD Valašské Meziříčí 1 | MHD Valašské Meziříčí 1 | 40 | 12:37 13:17 13:57 14:37 15:17 15:57 16:37 17:17 17:57 18:37 19:17 19:57 / 12:37 13:17 13:57 14:37 15:17 15:57 16:37 17:17 17:57 18:37 19:17 19:57 | 2 | Jednota – Lipta | 9 / 9 | 12 / 12 | 3 / 20 / 27, 18 |
| MHD Valašské Meziříčí 3 | MHD Valašské Meziříčí 3 Nemocnice | 80 | 12:41 14:01 15:21 16:41 18:01 19:21 / 12:00 13:20 14:40 16:00 17:20 18:40 | 1 | Drážky – točna | 10 / 9 | 12 / 12 | 1 / 14 / 27, 39 |
|  | MHD Valašské Meziříčí 3 Palackého | 80 | 12:01 13:21 14:41 16:01 17:21 18:41 / 12:40 14:00 15:20 16:40 18:00 19:20 | 1 | | | | |
| MHD Valašské Meziříčí 5 | MHD Valašské Meziříčí 5 | 60 | :07 / :35 | 1 | Hranická – Hřbitov | 6 / 6 | 8 / 8 | 1 / 5 / 9, 26 |
| MHD Valašské Meziříčí 6 | MHD Valašské Meziříčí 6 | 60 | :55 | 1 | Vsetínská – Nemocnice | 9 / 8 | 8 / 8 | 0 / 7 / 15, 28 |
| MHD Valašské Meziříčí 7 | MHD Valašské Meziříčí 7 | 60 | :44 / :06 | 1 | Beskydská – rozcestí | 5 / 5 | 8 / 8 | 2 / 4 / 8, 27 |
| MHD Valašské Meziříčí 8 | MHD Valašské Meziříčí 8 | 480 | 13:15 13:35 17:18 / 14:05 15:05 18:08 | 2 | DEZA I – Masarykova rozcestí | 3 / 3 | 3 / 3 | 7 / 7 / 7, 0 |
| MHD Valašské Meziříčí 10 | MHD Valašské Meziříčí 10 | 80 | 12:10 13:30 14:50 16:10 17:30 18:50 / 12:55 14:15 15:35 16:55 18:15 19:35 | 1 | Nádražní ul. – železniční stanice | 11 / 10 | 12 / 12 | 3 / 7 / 10, 21 |

## Hand decisions, line by line

- **100** (Valašské Klobouky-Horní Lideč-Vsetín): one trip each way, exact. The version valid after 12 June 2027 has 11 trips a day too and the same two in the afternoon.
- **101** (Vsetín-Horní Lideč-Valašská Senice): 14 / 14 between Vsetín and Horní Lideč: Senice 5 / 5 the whole way and 1 / 1 from Horní Lideč (every 120 and 101 + 641, 6 / 6 typed); 101 Střelná with all stops 4 / 5; fast 5 / 4, seven of the nine without a stop between Vsetín and Horní Lideč (4 / 3), the 18:00 and the 19:26 with 8 of 19 stops. 101 rychlík every 120, 1 bus, 4 / 4: the real fast buses back leave Střelná about every two hours (13:28, 15:24 by Horní Lideč 15:29, 17:24, 19:26), and :26 is within 2 minutes of all four; out :50 is on 12:50 and within 10 minutes of 15:00 and 16:54; 13:30 and 18:00 have none (40 and 50 minutes). Every 90 would be 5 or 6 departures but within 10 minutes of only 4 of the 9, every 60 would be 8 for 5 / 4 and 2 buses. With the stops of the 12:50 and the 13:28. 101 Střelná stays every 60 with 2 buses, moved from :50 / :08 to :05 / :05 (14:05 and 15:05 from Střelná exact), out of the way of the rychlík and of 001101. Every 90 with 1 bus would hold the real number in every village, but the mean wait between Vsetín and Horní Lideč would be 18 instead of 17 and 13 minutes, on the villages' stops 22 to 29 instead of 18 to 21, the gaps up to 67 minutes, and no form of it meets all four Ex2 to Praha of an afternoon, as the real 14:05 and 18:10 from Střelná and 001101 do. Licence 947101 has 49 trips a day in the closure version (to 12 June 2027) and 12 in the next one, 944101 has 28 in both: between Vsetín and Horní Lideč 14 / 14 now, 8 / 8 then. Left out: železniční stanice 13:00 → konečná: the last part of the Senice road only; 101 Valašská Senice and 101 + 641 run it whole; konečná 16:30 → železniční stanice: the first part of the Senice road only; 101 Valašská Senice runs on to Vsetín at 16:20.
- **102** (Valašské Klobouky-Horní Lideč-Francova Lhota,Pulčín): 3 / 3 at Pulčín, but the trips do not pair up (two come from Valašské Klobouky, one goes there), so the exact form would need 4 buses in 5 rows. Every 120 the whole way holds all of them with 1 bus; Pulčín 13:35 and 15:35 stay exact. The way back joins the real 13:35 Pulčín – Horní Lideč and the 12:31 Horní Lideč – Študlov – Valašské Klobouky. Left out: železniční stanice 17:34 → Pulčín: 102 passes Horní Lideč at 17:12 (from the bus stop by the station, not the station itself).
- **110** (Vsetín-Valašská Polanka-Vizovice-Zlín): 9 / 10 at Vsetín. Zlín 3 / 4: every 120, 2 buses, straight as five of the seven real ones; Vizovice 4 / 4: every 120, 1 bus, out by Pozděchov, točna and Bratřejov, točna and back by Bratřejov, točna, the roads of the real 12:55 and 14:35; Pozděchov, točna 2 / 2 exact, 1 bus. Vizovice buses leave Vsetín at 14:20 and not at the real 15:20: with 15:20 they would run just ahead of the Zlín buses between Pozděchov and Vsetín (mean wait 35 minutes instead of 28, 24 really).
- **120** (Rožnov pod Radhoštěm-Valašské Meziříčí-Vsetín-Zlín): Zlín 14, Rožnov 11 (the 14:00 and 15:05 are one trip): every 30. Zlín at the real :00 / :30 instead of :28 / :58 closes the round with 8 buses instead of 9.
- **140** (Vsetín-Hošťálková-Zlín): 12 / 13: Hošťálková every 60 at the real :10 and :01, 2 buses; Zlín 4 / 5 every 120 at the real 15:40 and 15:46, 2 buses; the run-on to Jasenice is a line of its own (140 + 641). Zlín runs in odd hours. In even hours (12:40 / 14:46) the wait at Ratiboř towards Vsetín would be 2 minutes shorter, but the 14:40 would leave Vsetín 15 minutes after the 14:25 of 140 + 641 and in the same minute as the 941 of Kroměřížsko, and between Držková and Zlín, with the lines of Zlínsko, the wait would be 7 minutes longer both ways. At 13:01 and 13:02 the hourly bus and 140 + 641 leave Pod horou for Vsetín one after the other, both at real minutes. Left out: Troják 12:30 → dopravní terminál: from Rajnochovice, Troják, which has 141 and 941 on Kroměřížsko; from Hošťálková 140 leaves at 13:01.
- **502** (Valašské Klobouky-Horní Lideč-Lačnov): 7 / 7 at Lačnov, 3 / 2 of them from and to Valašské Klobouky: every 60 the whole way needs the same single bus as every 60 to Horní Lideč. Valašské Klobouky is so served more often than really. Left out: u železniční stanice 13:50 → Kozinec: starts at the bus stop by the station (u železniční stanice); 502 leaves the station itself at 13:50; u železniční stanice 16:58 → Kozinec: starts at the bus stop by the station; 502 leaves the station itself at 16:50.
- **620** (Vsetín-Valašské Meziříčí-Rožnov pod Radhoštěm): 15 / 13 the whole way, with the short ones 19 / 15: every 30. Rožnov at :15 instead of :18 closes the round with 4 buses instead of 5. Sychrov is on 120: 16 / 16 typed, as many as 120 and 620 have there together. Towards Rožnov with the stops of the 14:44, which calls at Jarcová, obecní úřad instead of rozcestí in the same 56 minutes: the stop has no other bus, Jarcová, rozcestí has 120 and 622. The 15:05 from Rožnov and the 15:33 back are fast (5 of 10 stops), one each way: no interval fits, so they are only named.
- **621** (Vsetín-Malá Bystřice-Rožnov pod Radhoštěm): 4 / 4 to Rožnov, every 120, exact (:28 / :30), by Spina both ways as the 12:28 and the 14:30. The school bus to Malá Bystřice exact, 1 bus.
- **622** (Valašské Meziříčí-Malá Bystřice): 5 / 5 at Bystřička, 2 / 2 of them the whole way: every 90 the whole way with 1 bus; Valašské Meziříčí 18:22, Malá Bystřice 12:58, 15:58 and 18:58 exact. Every 60 from Bystřička only would hit all minutes, but cut the four trips to Valašské Meziříčí short.
- **623** (Růžďka-Oznice): Oznice 5 / 5 (7 / 7 with 627), Růžďka 9 / 9 (10 / 9). The evening round is typed as it is, every 60; it has the real 12:50 and 12:59 to and from Oznice, whose bus comes as 620 and goes back as 620. 623 vozovna every 120 for the early afternoon buses.
- **624** (Vsetín-Mikulůvka): 7 / 7 and two rounds of 627: every 60 at the real minutes. The two 627 buses reach Mikulůvka within 6 minutes of each other, typed once. Left out: hájenka 12:53 → dopravní terminál: runs on to Vsetín; 624 to Bystřička at 12:59, then 620 or 120; dopravní terminál 14:25 → železniční stanice: Vsetín – Bystřička; the road is on 620 and 120.
- **625** (Valašské Meziříčí-Velká Lhota): 4 / 4 to Velká Lhota, 2 / 2 to Lhotka as 632: one line of four rows every 120, 1 bus instead of 2. The real bus runs so (632/30, 32, 34 and 36 before 625/5, 9, 17 and 23), everyone gets off at the bus station: a change of number that saves a bus. A row can only be used once a lap, so with Velká Lhota every 120 the lap is 120 minutes and Lhotka runs every 120 too: 13:30, 17:30, 14:10 and 18:10 exact, 15:30 and 16:10 without a real bus.
- **626** (Rožnov pod Radhoštěm-Valašská Bystřice): Kelnar 7 / 7, Hajdůšky 6 / 6. Every 60 needs 1 bus, the draft had 2. The real minute at Rožnov is :30 in odd hours, 621 has :30 in even hours; an hourly 626 at :30 would leave with 621 every second hour (mean wait 28 minutes instead of 22 out, 29 instead of 21 back, 24 really), so it leaves at :00.
- **627** (Bystřička-Mikulůvka-Oznice-Růžďka): four trips a day, two in the afternoon, both run-ons (from 620 and from 624). Every stop is on 623 and 624. Left out: železniční stanice 14:48 → železniční stanice: a round by Oznice and Mikulůvka; 623 at 14:50 and 624 at 14:50 run to both; železniční stanice 14:55 → vozovna ČSAD: a round by Mikulůvka and Oznice to Růžďka; 623 and 624 at 14:50, 623 to Růžďka at 15:12.
- **628** (Hošťálková-Kateřinice-Valašské Meziříčí): 9 / 10 and the school buses: every 30, its own clock, 1 bus. Left out: tělocvična 12:30 → pod Vrtaným: a school bus; Hošťálková – Ratiboř on 140, Ratiboř – Kateřinice on 628; pod Vrtaným 12:50 → tělocvična: a school bus; Kateřinice – Ratiboř on 628, Ratiboř – Hošťálková on 140; tělocvična 13:20 → kino: a school bus that runs on as 140 to Vsetín; the roads are on 140 and 628; autobusová stanice 14:28 → kino: Valašské Meziříčí – Jablůnka on 620 and 120, on to Ratiboř on 140 and 628; kino 14:53 → autobusová stanice: the same road back.
- **630** (Valašské Meziříčí-Choryně-Kladeruby-Kelč): 8 / 8 (7 / 7 to Kelč): every 60, exact but for the first two from Valašské Meziříčí.
- **631** (Valašské Meziříčí-Kunovice-Všechovice-Kelč): 8 / 6 at Valašské Meziříčí: every 60, the same 2 buses as every 80, with the stops of the 13:00 (by Police, točna). Valašské Meziříčí :05 and Kelč :00 lie between the 630 buses. Lázy 6 / 5: every 80, 1 bus. Left out: autobusová stanice 12:05 → autobusová stanice: ends at Všechovice, which has 537, 538 and 943 (Přerovsko) and 945 and 946 (Kroměřížsko); as far as Kelč, Babice it is the 12:05 of 631; autobusová stanice 12:50 → autobusová stanice: Všechovice – Kelč, the same bus on; Kelč has 946 (Kroměřížsko) and 949 (Přerovsko) on that road; obecní úřad 14:00 → autobusová stanice: Lázy – Kelč; change at Loučka, rozcestí between 631 Lázy and 631; autobusová stanice 14:35 → obecní úřad: Valašské Meziříčí – Lázy; change at Loučka, rozcestí; autobusová stanice 16:05 → obecní úřad: Valašské Meziříčí – Lázy; change at Loučka, rozcestí; autobusová stanice 16:40 → železniční stanice: Kelč – Kunovice, railway station; change at Loučka, rozcestí; železniční stanice 17:09 → autobusová stanice: Kunovice, railway station – Kelč; change at Loučka, rozcestí; železniční stanice 18:09 → autobusová stanice: Kunovice, railway station – Kelč; change at Loučka, rozcestí.
- **632** (Valašské Meziříčí-Lešná-Choryně-Kelč): 5 / 5 to Kelč: every 80, 1 bus. The shift bus to Lhotka is on 625 + 632.
- **633** (Valašské Meziříčí-Lešná,Jasenice): 6 / 5: straight and by Vysoká every 120 each, in turn at :35; the Jasenice minutes 12:54, 14:54, 16:54, 18:54 are the real ones of the buses to Vysoká (14:54, 16:53, 18:50).
- **640** (Vsetín-Velké Karlovice-Bílá,Bumbálka): 12 / 11 at Halenkov: every 60 at the exact minutes (8), 640 + 648 every 120 (4) and 640 + 641 (1). 640 + 641 goes straight on at Vsetín at 14:25, so it does not leave with the hourly 14:35; at 12:20 from Leskové the two leave together, once in the afternoon. Every 40 would do with one line and the same buses, but lose the hourly meeting at rozcestí Soláň. Above Nový Hrozenkov 9 / 9 of its own.
- **641** (Vsetín-Ústí,točna): Seninka 5 / 6: every 60, 1 bus; every 80 gives 6 but only 3 of 11 minutes. Jasenice 4 / 4 are all run-ons, typed exactly on the joined lines.
- **643** (Vsetín-Ústí,točna-Hovězí,Hovízky-Hovězí,Hořansko): one real bus, 7 trips: two exact lines of four and two rows, 2 buses, because one line would need 7 rows. Hořansko 17:42 is the real 9:42 on the 480 cycle.
- **644** (Jablůnka-Vsetín-Zděchov): 4 / 4 to Zděchov only: every 120 at 15:37 / 16:04, exact. Jablůnka, závod 2 / 2 in the afternoon, 4 / 4 over the day (Zděchov 4:50, 12:50, 17:00, 21:00): every 240, Zděchov 13:00 for the real 12:50.
- **645** (Huslenky,Uherská-Halenkov,Černé): 4 / 3: every 120, 1 bus. Left out: střed 12:15 → konečná: Halenkov – Uherská only; the bus from Černé passes Huslenky at 12:15.
- **646** (Huslenky,Kychová-Huslenky,žel.st.-Halenkov,Dinotice): Kychová 6 / 6: every 60, 1 bus (every 80 misses all but 2 of 13 minutes). Dinotice is on 646 + 647. Left out: u Svrčinů 12:29 → ozdravovna: Dinotice – Halenkov on 646 + 647, Huslenky – Kychová on 646; ozdravovna 12:58 → střed: Kychová – Halenkov; 646 to Huslenky, Bařiny, then 640 or 645; u Svrčinů 13:39 → ozdravovna: Dinotice – Halenkov on 646 + 647, Huslenky – Kychová on 646.
- **647** (Halenkov,střed-Nový Hrozenkov,Břežitá-Halenkov,Lušová): 4 / 4, Dinotice 3 / 3: one line every 120 with 1 bus instead of two lines with 2.
- **648** (Nový Hrozenkov,Vranča-Velké Karlovice,Miloňov): Vranča 8 / 8: every 60, exact; 640 + 648 adds 4 / 4 at other minutes. Miloňov 2 / 2 is on 661 + 648, 4 / 4 typed. Left out: konečná 13:33 → hotel: Vranča – Nový Hrozenkov on 648, on to rozcestí Soláň on 640, Miloňov on 661 + 648; hotel 14:04 → konečná: Miloňov – rozcestí Soláň on 661 + 648, on on 640 and 648; konečná 14:45 → rozcestí Soláň: Vranča – Nový Hrozenkov on 648, on to rozcestí Soláň on 640.
- **649** (Karolinka, Stanovnice-Velké Karlovice, Pluskovec-Velké Karlovice, Tísňavy): Podťaté 4 / 3 and Stanovnice 2 / 2 of its own, three of the trips from one to the other: one line every 120 with 1 bus, the roads of the real 15:00 and 14:00. It keeps the real meeting with 640 at rozcestí Soláň (to Podťaté at :22 after the 640 of :21, to Stanovnice at :35 before the 640 of :36), so between Karolinka and Soláň it rides with 640, as the real one does.
- **650** (Rožnov p.Radh.,Dolní Paseky-Rožnov p.Radh.,u náměstí): Dolní Paseky 6 / 6: every 80, 1 bus. Koryčanské paseky 7 / 7 with 663: every 60, 1 bus. Left out: Koryčanské paseky 14:20 → točna: from one branch to the other; both branches have their line; točna 14:35 → Koryčanské paseky: from one branch to the other; both branches have their line.
- **651** (Rožnov pod Radhoštěm-Vidče-Zašová-Valašské Meziříčí): three roads. Zašová 6 / 5: every 60 (:35 / :00). Zašová – Rožnov 4 / 4: every 120, 13 minutes later than really at Rožnov so that it does not reach Zašová with the bus from Valašské Meziříčí. By Vidče 3 / 3 and with 654 7 / 7: every 120 each, 8 / 8 typed. Left out: autobusová stanice 12:35 → konečná: Rožnov – Vidče – Střítež on 651 Vidče and 654, Zašová on 651 Rožnov at 12:48; střed 13:40 → autobusová stanice: Veselá – Zašová on 651, Střítež – Vidče – Rožnov on 651 Vidče and 654; konečná 15:20 → hotel Květoň: Zašová – Střítež; Střítež, rozcestí is on 651 Rožnov, the village on 651 Vidče and 654; hotel Květoň 15:30 → autobusová stanice: Střítež – Valašské Meziříčí; the village on 651 Vidče, Veselá on 651.
- **652** (Rožnov pod Radhoštěm-Zubří-Valašské Meziříčí): the DEZA shift bus, exact. Left out: Staré Zubří 12:15 → autobusová stanice: Staré Zubří on 653, the road is on 620 and 120.
- **653** (Rožnov pod Radhoštěm-Zubří-Rožnov pod Radhoštěm): 9 / 9 at Staré Zubří: the loop every 40, 2 buses; every 60 would give 8. The pair to lesní závod exact (5:35, 13:45, 21:50). Left out: autobusová stanice 12:33 → Klub: the loop ends at Klub; the loop itself is 653 at 12:35; Klub 13:04 → točna: Klub – Zubří, točna; Klub has its pair to Rožnov, točna is on the loop; Staré Zubří 15:00 → Klub: Staré Zubří – Klub; the same.
- **654** (Rožnov pod Radhoštěm-Střítež nad Bečvou-Rožnov pod Radhoštěm): 4 by Vidče first, 3 by Zubří first: each way every 120, 1 bus. It leaves with 653 at :35, but the two share only the road from the bus station to u trati, which has 120 and 620 every 15 minutes. 16 minutes later the buses from 120, 662 and 979 (in at :22 to :25), which the real 15:35, 16:35 and 18:35 wait for, would be missed by 26 minutes, and between Vidče and Střítež the bus would come nearer to 651 (mean wait 35 and 38 minutes instead of 29 and 32).
- **661** (Rožnov pod Radhoštěm-Velké Karlovice): 6 / 6: every 60 at :35, in turn to Podťaté (3 / 3 really, with 649 7 / 6, typed 8 / 8) and as 661 + 648 to Miloňov, 1 bus each.
- **662** (Rožnov pod Radhoštěm-Hutisko-Solanec-Prostřední Bečva,Pustevny): 12 / 12: Pustevny every 60 at the exact minutes, Kněhyně every 120 half an hour apart.
- **663** (Rožnov pod Radhoštěm-Hutisko-Solanec-Dolní Bečva,Rozpité-Rožnov pod Radhoštěm): three trips by Rozpité, each on its own road: three exact rows, 1 bus. Left out: Koryčanské paseky 13:45 → autobusová stanice: does not reach Rozpité; its roads are on 650, 661, 662 and 979; autobusová stanice 14:10 → Koryčanské paseky: Rožnov – Koryčanské paseky; the road of 650 Koryčanské paseky.
- **979** (Rožnov pod Radhoštěm-Dolní Bečva-Horní Bečva-Bílá): 12 / 11: every hour (979 with two slots in 180 minutes, 979 Bílá the third) and 979 Horní Bečva every 120 between them (Rožnov 14:15 and Horní Bečva 13:20 exact). Bílá 1 / 2 in the afternoon, all day every 3 hours: every 180, 14:35, 12:36 and 15:35 exact. Out by Bacov as the real 12:35, 14:35, 16:35 and 18:35; back 979 Horní Bečva goes by Kněhyně and Bacov as the 13:20.
- **001101** (Vsetín-Horní Lideč-Střelná-Púchov): line 101 on to Púchov, a regional bus and no coach: the export gives it the number 101 in the tariff of the region (LinExt), type P (international, open to passengers within Czechia), operator Transdev Morava. Its first version is of 16 Feb 2026, the day the railway closed; the present one is valid 13 Dec 2026 – 11 Dec 2027 and has no closure mark. Cut at the last Czech stop. Two trips each way, exact. Vsetín 12:00 comes back at Střelná 16:12, 16:00 at 20:11, 10:00 at 12:02: two buses, each standing at Střelná while the real one is in Slovakia. The save has Púchov only as a railway station, no bus stop beyond Střelná.
- **940831** (Horní Bečva – Rožnov pod Radhoštěm – Hranice – Přerov – Brno): on workdays Olomouc 21:05 – Brno and back 22:35: a card on Olomoucko. It reaches Horní Bečva only on 31 December and 1 January.
- **MHD Vsetín 1** (Jasenice-Dopravní terminál-Trávníky,točna): 14 / 14: two lines every 60, 1 bus each, unchanged. Left out: XV 13:08 → točna: ends at Trávníky, točna, two minutes past TES; the Červenka buses do; točna 13:39 → XV: starts at Trávníky, točna; the same; XV 13:46 → točna: ends at Trávníky, točna; the same; XV 14:28 → točna: ends at Trávníky, točna; the same.
- **MHD Vsetín 2** (Dopravní terminál-Jasenka): 10 / 10: every 30, the line's own clock from 14:26 to 16:56, 1 bus, unchanged.
- **MHD Vsetín 3** (Ohrada-Dopravní terminál-Semetín): 7 / 7: every 60, 1 bus. Back by průmyslová zóna II as the 14:18 and 15:03: 1 minute more and no bus more.
- **MHD Vsetín 4** (Ohrada-Dopravní terminál-Rokytnice-Janišov): 6 / 6: every 60, 1 bus, unchanged.
- **MHD Vsetín 6** (Dopravní terminál-Sychrov-Rokytnice-Dopravní terminál): 12 (one starts, one ends on the way): every 30, unchanged.
- **MHD Vsetín 7** (Dopravní terminál-Rybníky): 10 / 12: every 30, unchanged.
- **MHD Vsetín 8** (Jasenice-Ohrada-Sychrov-Jasenka-Rybníky): the shift bus, exact, three times a day.
- **MHD Vsetín 9** (Trávníky-Rybníky-Rokytnice-Rybníky): two afternoon trips one way, at the end of school; no trip back that would pair with them. Left out: škola 13:09 → Rybníky: Rokytnice, škola – Rybníky; both ends and every stop are on 606 and 607, every 30 minutes each; škola 14:09 → Rybníky: Rokytnice, škola – Rybníky; the same.
- **MHD Vsetín 11** (Jasenice-Dopravní terminál-Trávníky-Rokytnice-Janišov): the shift bus, exact. Left out: XV 13:58 → škola: Jasenice, XV – Rokytnice, škola; 601 at 14:08 and 611 at 14:08, the end on 606.
- **MHD Valašské Meziříčí 1** (Krhová - stan.MHD u náměstí - Poličná): Krhová 9 / 9, Poličná 7 / 7, five of them through: one line every 40, 2 buses. Every 60 with 1 bus would give 8. 987 (Novojičínsko) also serves Krhová. Left out: železniční stanice 17:26 → točna: starts at the railway station, which is on MHD Valašské Meziříčí 3, 5, 6, 7 and 10; from the town stop it is line 1; točna 17:39 → železniční stanice: ends at the railway station; the same.
- **MHD Valašské Meziříčí 3** (Podlesí - Valašské Meziříčí stan.MHD u náměstí- Bynina): Bynina 9 / 9, Podlesí 10 / 9, about half by the hospital and half by Palackého between the town and Podlesí: a line on each road every 80, 1 bus each. The Palackého road out joins the 13:58 Bynina – railway station and the 14:25 railway station – Podlesí.
- **MHD Valašské Meziříčí 5** (Juřinka - Valašské Meziříčí stan.MHD u náměstí - Juřinka): 6 / 6: every 60, 1 bus, unchanged. Left out: železniční stanice 14:27 → točna: starts at the railway station; MHD Valašské Meziříčí 5 passes it on the way from Juřinka; železniční stanice 18:10 → točna: starts at the railway station; the same.
- **MHD Valašské Meziříčí 6** (Hrachovec - Na Štěpánově - nemocnice - žel.st.): Na Štěpánově 7 / 8: a loop every 60, 1 bus, joined from the 15:53 to the town stop and the 15:32 round by the railway station back. The three evening trips each way to Hrachovec count on MHD Valašské Meziříčí 7. Left out: Stan.MHD u náměstí 16:05 → lom: town stop – railway station – Na Štěpánově on MHD Valašské Meziříčí 6, on to Hrachovec on line 7; lom 16:49 → železniční stanice: Hrachovec – town stop on MHD Valašské Meziříčí 7, the railway station on line 6; železniční stanice 17:24 → lom: the railway station on MHD Valašské Meziříčí 6, Hrachovec on line 7; lom 17:57 → železniční stanice: Hrachovec – town stop on MHD Valašské Meziříčí 7, the railway station on line 6; železniční stanice 18:52 → lom: the railway station on MHD Valašské Meziříčí 6, Hrachovec on line 7; lom 19:40 → železniční stanice: Hrachovec – town stop on MHD Valašské Meziříčí 7, the railway station on line 6.
- **MHD Valašské Meziříčí 7** (Hrachovec - Valašské Meziříčí, žel.st. - Hrachovec): 5 / 5 and 3 / 3 of MHD Valašské Meziříčí 6: every 60, 1 bus, both ways by Hrachovec, kulturní dům.
- **MHD Valašské Meziříčí 8** (DEZA I - aut.st.): shift buses, exact, 2 buses, 6 of 7 trips (two leave DEZA at 14:05). One line of two rows, so the stops in the town are those of the 13:15 and the 14:05 for all; the other streets are on MHD Valašské Meziříčí 1, 3, 5, 6 and 10. Left out: DEZA I 14:05 → u autobusové stanice: the second bus of 14:05; the hospital is on MHD Valašské Meziříčí 3, 6 and 10.
- **MHD Valašské Meziříčí 10** (Valašské Meziříčí,žel.st. - Valašské Meziříčí,žel.st.): 6 / 4: each way round every 80, 1 bus.

## Run-ons

- Typed: 101 + 641 (three links 12:00–20:00), 140 + 641 and 640 + 641 (two each) on lines every 480 with their real times, 640 + 648 (two) on an interval. They add three lines every 480; the Jasenice trips of 641 would have needed at least one of these anyway, as they have no other bus.
- 641 to Jasenice is part of three joins because buses from three valleys drive there for the same shift. Each join is one bus with its own valley trips; none is strung to another.
- Pairs with one link that fit cleanly are typed on an interval, with no line every 480, no bus more and no trips left over: 646 + 647 and 661 + 648, each 1 bus fewer than apart. 661 → 649 needs no line: the 14:35 from Rožnov goes to Podťaté itself.
- 620 ⇄ 623 has two links, but they are one bus there and back, and 623 types both trips to the minute: dropped. So is the rest; the first line's card says so in one sentence.

| First trip | Second trip | Where | Links a workday | | Line, or why not |
|---|---|---|---|---|---|
| 824100/11 (arr 17:25) | 944641/76 (dep 17:30) | Vsetín, dopravní terminál | 3 | dropped | card 100: the 17:30 to Jasenice is the second round of 101 + 641, whose bus has to be there for the 18:08; a line of its own would be a second every-480 line (4 rows, 1 bus more) and leave that round open |
| 824102/8 (arr 13:49) | 824502/25 (dep 13:50) | Horní Lideč, u žel.st. | 1 | dropped | card 102: one link a day between a line every 120 and one every 60: a new every-480 line and 1 bus more (2 rows); the 1-minute connection at Horní Lideč stays (13:49 / 13:50) |
| 824504/20 (arr 14:29) | 824502/11 (dep 14:32) | Valašské Klobouky, aut.st. | 2 | dropped | card 504 on Zlínsko: a new every-480 line over two pages and 1 bus more; 502 leaves Valašské Klobouky at 14:37 |
| 827102/52 (arr 18:02) | 947101/61 (dep 18:03) | Horní Lideč, u žel.st. | 2 | dropped | card 102: a new every-480 line and 1 bus more for a trip of 6 minutes |
| 944101/24 (arr 13:28) | 944641/74 (dep 13:30) | Vsetín, dopravní terminál | 5 | typed | 101 + 641 |
| 944641/73 (arr 14:19) | 944101/21 (dep 14:30) | Vsetín, dopravní terminál | 5 | typed | 101 + 641 |
| 944641/75 (arr 18:18) | 944101/31 (dep 18:25) | Vsetín, dopravní terminál | 5 | typed | 101 + 641 |
| 945607/30 (arr 14:48) | 945601/40 (dep 14:49) | Dolní náměstí | 1 | dropped | card MHD Vsetín 607: a new every-480 line beside two interval lines and 1 bus more |
| 947101/57 (arr 16:50) | 827502/51 (dep 16:58) | Horní Lideč, u žel.st. | 2 | dropped | card 101: a new every-480 line and 1 bus more |
| 947120/23 (arr 15:00) | 947120/27 (dep 15:05) | Vsetín, dopravní terminál | 2 | typed | 120: one trip in two pieces, run through on 120 |
| 947125/8 (arr 15:29) | 947620/105 (dep 15:33) | Valašské Meziříčí, aut.st. | 2 | dropped | card 125 on Kroměřížsko: the 15:33 is a short trip on the road of 620 and 120: a new every-480 line over two pages and 1 bus more |
| 947140/22 (arr 13:30) | 947641/34 (dep 13:31) | Vsetín, dopravní terminál | 6 | typed | 140 + 641 |
| 947620/34 (arr 12:48) | 947623/23 (dep 12:50) | Bystřička, žel.st. | 3 | dropped | card 620: the way out and the way back of one bus; 623 has both trips to the minute (12:50, 12:59), so a line of its own would be a new every-480 line, leave together with 623 at both ends and take 1 bus more |
| 947620/36 (arr 14:50) | 947627/5 (dep 14:55) | Bystřička, žel.st. | 1 | dropped | card 620: 627 has no line of its own; a new every-480 line beside 620 and 623 and 1 bus more (3 rows) |
| 947623/32 (arr 13:08) | 947620/33 (dep 13:10) | Bystřička, žel.st. | 3 | dropped | card 620: the same bus on its way back |
| 947624/5 (arr 14:46) | 947627/4 (dep 14:48) | Bystřička, žel.st. | 3 | dropped | card 624: the same: a new every-480 line beside 624 and 1 bus more (3 rows) |
| 947628/107 (arr 13:43) | 947140/24 (dep 13:45) | Ratiboř, kino | 4 | dropped | card 628: more links in the morning, but two side effects: a new every-480 line beside 628 and 140 and 1 bus more (5 rows with the school buses 12:30 and 12:50) |
| 947640/107 (arr 15:03) | 947648/4 (dep 15:03) | Nový Hrozenkov, točna | 6 | typed | 640 + 648: every 120, Vsetín 14:05 for the real 14:30 |
| 947640/113 (arr 12:44) | 947647/5 (dep 12:44) | Halenkov, střed | 2 | dropped | card 640: a new every-480 line and 1 bus more; 647 leaves Halenkov at 13:20 |
| 947640/22 (arr 13:22) | 947641/32 (dep 13:24) | Vsetín, dopravní terminál | 8 | typed | 640 + 641 |
| 947641/29 (arr 14:20) | 947140/25 (dep 14:25) | Vsetín, dopravní terminál | 6 | typed | 140 + 641 |
| 947641/31 (arr 14:25) | 947640/23 (dep 14:35) | Vsetín, dopravní terminál | 8 | typed | 640 + 641 |
| 947646/40 (arr 15:20) | 947647/9 (dep 15:20) | Halenkov, střed | 3 | typed | 646 + 647: clean: every 120 at the real 15:20, 1 bus fewer than apart |
| 947648/11 (arr 12:56) | 947640/108 (dep 12:56) | Nový Hrozenkov, točna | 6 | typed | 640 + 648: every 120, Vranča 13:06 for the real 12:42 |
| 947648/40 (arr 15:39) | 947661/22 (dep 15:40) | Velké Karlovice, rozc.Soláň | 4 | typed | 661 + 648: clean: every 120 with the bus of 661, 1 bus fewer than apart; Miloňov 14:31 and 16:31 for the real 15:30 |
| 947661/9 (arr 15:19) | 947649/21 (dep 15:22) | Velké Karlovice, rozc.Soláň | 2 | typed | 661 Podťaté: the 14:35 from Rožnov runs to Podťaté without a change, as 661 the whole way and without the detour to Tísňavy |

## Checks and their flags

- `simplify_check.py` (`audit-simplify.txt`): LIMIT 0. SWITCH lists seven lines: six run-ons ("pokračuje na lince") and 625 + 632, a change of number where everyone gets off that saves a bus in four rows. STOPS lists Břežitá, which 646 + 647 serves on the row that runs on without a timetable (the check does not read such rows), and Všechovice (see Coverage). THIN: 647 (same reason), 663 (two of five trips left out) and 946006 (its Hrachovec trips are on MHD Valašské Meziříčí 7).
- `thin_both.py`: 620 at Sychrov (120 stops there every 30 minutes: 16 / 16 typed on the road, as many as really), 641 at Valašská Polanka (its 13:30 and 14:45 go round there; 101 and 110 give the village 14 and 10 buses each way), 650 between 1. máje and zemědělská škola (two roads to the same two ends; each stop is on a line both ways) and 946006 at Hrachovec (MHD Valašské Meziříčí 7 has all 8 / 8 of lines 6 and 7).
- `village_check.py`: 0 of 76 villages thin; Všechovice on no line.
- `spacing_check.py`: MHD Valašské Meziříčí 10 with line 1 and line 3 leave together at one stop, but the typed wait there is not longer than the real one, and line 10 keeps real minutes: left. 653 with 654: left, see 654.
- Joined lines, lines by turns and rings, by hand with their real passing minutes and the neighbour pages (what `spacing_check.py` does not read). All afternoon together with another line at a shared stop: 640 with 644 at Vsetín (:35 / :37, as the real ones), 640 with 649 between Karolinka and rozcestí Soláň (the real meeting there), 640 with 645 at Huslenky (645 waits there for 640), 662 Pustevny with the hourly 979 at rozcestí Nová (the guaranteed connection), 662 Kněhyně with 979 Horní Bečva between Fojtství and rozcestí Nová (4 stops), MHD Valašské Meziříčí 10 with line 3 Nemocnice from the railway station to the hospital, 651 Vidče with 651 as far as Zašová, 654 with 653 to u trati. In every case the mean wait on the road, all lines together, is no longer than the real one, but for Karolinka (28 against 24). Once in the afternoon: 640 + 641 with 640 at 12:20 from Leskové, 140 + 641 with 140 at 13:02 from Pod horou, 101 + 641 with 140 + 641 at 13:30 and 14:08 between Vsetín and Jasenice, all as the real buses.
- Own count over all lines of the page together, every stretch between two stops with a real bus 12:00–20:00 (about 1,310): 124 have fewer typed than real departures, nearly all by 1 or 2 where a trip is left out above; more only between single streets of Valašské Meziříčí, where the real buses take turns.
- Own count of the buses: every line followed round with its running times gives the typed number.
- `audit-step4.md`: 68 of 165 legs do not pass, as expected of a plain interval in place of trips at no fixed minute; the rows with exact minutes pass. `audit-path.txt`, seven slots whose nearest real trip goes another way: MHD Valašské Meziříčí 1 13:57 (also to the railway station), line 3 Palackého 14:41 and 14:00 (by the hospital, the road of the other line), line 8 17:18, 15:05 and 18:08 (other streets, on the card), 631 16:05 (to Lázy, 631 Lázy). `audit-branch.txt`, legs read at a stop on the way: 650 Koryčanské paseky (two trips go on to Dolní Paseky), 640 (short trips end at Halenkov and Nový Hrozenkov), 631 (trips to Lázy and Branky); each is named on its card. `audit-passing.txt`: trips that no slot passes within 3 minutes, the bent minutes above.

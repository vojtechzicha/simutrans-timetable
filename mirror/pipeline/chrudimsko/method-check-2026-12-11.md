# Method check, Chrudimsko, 11 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. 45 lines (46 licences) of okres Chrudim and the partner licence 650652 (pardubicko), each from the version valid on the day; the trip counts equal `scope.json`. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00. Every typed slot of every leg has a real trip on its exact minute (checked by script).

## Summary

- 46 cards (46 scope lines; 625006 not modelled, its stops are on other lines) as 53 Simutrans lines, 70 buses.
- 182 timed legs: 167 pass Step 4, 15 do not; each is explained under its line: 625003 MHD Chrudim 3 + 5 + 1 Na Větrníku → hřiště EMPTY; 754 754 + 750 náměstí → nádraží FEWER; 754 754 + 750 nádraží → náměstí FEWER; 754 754 + 750 náměstí → autobusová stanice FEWER; 754 754 + 750 autobusová stanice → náměstí FEWER; 720 720 nádraží → točna FEWER; 720 720 točna → nádraží FEWER; 604 604 + 606 Hlavní nádraží → nádraží FEWER; 755 755 Dědová nádraží → autobusová stanice FEWER; 755 755 Dědová autobusová stanice → nádraží FEWER; 831 831 Miřetín náměstí → náměstí FEWER; 831 831 Miřetín náměstí → náměstí FEWER; 780 780 Slatiňany náměstí → autobusová stanice FEWER; 782 782 Bor u Chroustovic → náměstí FEWER; 651 651 + 650652 autobusová stanice → náměstí FEWER.
- Coverage: 594 stops served 13:00-19:00, 594 on a line; no exception.
- Approximate row (Step 4 fails, no passing pattern used): MHD Chrudim 3 + 5 + 1 (17:02 against the real 17:12, after the 30-minute service ends), an owner check. The once-a-day Vejvanovice branch of 709 is bent onto every 120 by the thin-branch rule; its window is set to the hours it runs (in the automatic window its slots have no trip).
- Hand windows: every-480 circuits and multi-slot rows carry the window of the hours their real trips run; 709 likewise. No hand anchor.
- The longest Simutrans line has 162 schedule entries (the limit is 255).

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| MHD Chrudim 3 + 5 + 1 | 60 | 2 | 3 | 2 (from 13:00) | 51 |
| MHD Chrudim 3 + 5 + 4 | 60 | 2 | 3 | 2 (from 13:00) | 51 |
| MHD Chrudim 2 | 480 | 1 | 0.38 | 1 (from 13:00) | 26 |
| 037 | 480 | 1 | 0.5 | 1 (from 13:00) | 72 |
| 702 | 480 | 4 | 1.12 | 5 (from 13:00) | 74 |
| 702 Lukavička | 480 | 1 | 0.25 | 5 (from 13:00) | 23 |
| 750 | 480 | 1 | 0.25 | 3 (from 13:00) | 80 |
| 750 Chrudim | 480 | 1 | 0.25 | 3 (from 13:00) | 67 |
| 754 + 750 | 480 | 1 | 1.25 | 2 (from 15:40) | 32 |
| 705 | 480 | 1 | 0.5 | 2 (from 14:10) | 40 |
| 709 | 120 | 1 | 2 | 2 (from 13:20) | 17 |
| 704 | 480 | 1 | 0.75 | 1.5 (from 14:50) | 46 |
| 730 + 731 | 480 | 1 | 1 | 2.5 (from 13:10) | 50 |
| 730 | 480 | 1 | 0.25 | 2.5 (from 13:10) | 60 |
| 706 | 120 | 1 | 1 | 2 (from 14:40) | 50 |
| 707 | 480 | 1 | 0.38 | 2.5 (from 14:20) | 59 |
| 708 + 706 | 480 | 1 | 1 | 1.5 (from 15:30) | 50 |
| 710 | 60 | 3 | 2 | 2 (from 13:20) | 60 |
| 711 | 480 | 1 | 0.5 | 2 (from 13:10) | 30 |
| 713 + 712 | 480 | 1 | 0.88 | 2 (from 13:00) | 59 |
| 713 + 712 + 714 + 715 | 480 | 1 | 1 | 2 (from 13:00) | 55 |
| 713 + 720 | 480 | 1 | 0.5 | 2 (from 13:00) | 26 |
| 714 | 480 | 2 | 1 | 3 (from 13:50) | 46 |
| 715 | 480 | 1 | 0.25 | 2 (from 14:30) | 21 |
| 720 | 480 | 1 | 0.75 | 3 (from 14:10) | 32 |
| 606 | 480 | 3 | 1 | 3 (from 13:00) | 69 |
| 606 + 604 | 480 | 1 | 0.38 | 3 (from 13:00) | 69 |
| 606 + 604 Běstvina | 480 | 1 | 0.75 | 3 (from 13:00) | 63 |
| 606 Heřmanův Městec | 480 | 1 | 0.25 | 3 (from 13:00) | 37 |
| 604 + 606 | 480 | 1 | 0.25 | 3 (from 13:00) | 36 |
| 751 | 120 | 1 | 2 | 2.5 (from 13:40) | 25 |
| 755 Krouna | 480 | 2 | 0.5 | 3 (from 13:40) | 50 |
| 755 Svratouch | 480 | 1 | 0.5 | 3 (from 13:40) | 36 |
| 755 Dědová | 480 | 1 | 0.5 | 3 (from 13:40) | 41 |
| 758 | 480 | 1 | 0.75 | 2 (from 13:20) | 25 |
| 777 | 480 | 1 | 0.5 | 2 (from 13:50) | 33 |
| 778 | 480 | 2 | 1.25 | 3 (from 13:00) | 36 |
| 832 | 480 | 1 | 0.5 | 2.5 (from 14:20) | 52 |
| 831 | 60 | 3 | 2 | 4 (from 13:10) | 61 |
| 831 Miřetín | 480 | 1 | 0.75 | 4 (from 13:10) | 21 |
| 238 | 120 | 1 | 0.5 | 0.5 (from 13:00) | 22 |
| 770 | 480 | 1 | 0.5 | 1.5 (from 13:00) | 31 |
| 771 | 480 | 1 | 0.5 | 1.5 (from 13:10) | 26 |
| 774 | 480 | 1 | 0.5 | 1.5 (from 13:20) | 45 |
| 780 | 480 | 2 | 1 | 3.5 (from 13:20) | 63 |
| 780 Nová Ves | 480 | 1 | 0.25 | 3.5 (from 13:20) | 39 |
| 780 Slatiňany | 480 | 1 | 0.5 | 3.5 (from 13:20) | 32 |
| 781 | 480 | 1 | 1 | 2 (from 13:00) | 23 |
| 782 | 480 | 1 | 0.5 | 2 (from 13:40) | 23 |
| 783 | 480 | 1 | 0.62 | 1.5 (from 13:00) | 40 |
| 785 | 480 | 1 | 1 | 2.5 (from 13:10) | 24 |
| 651 + 650652 | 480 | 1 | 1 | 2 (from 15:20) | 62 |
| 703 | 480 | 3 | 1 | 3 (from 14:40) | 70 |

## Buses that change line

Every terminus was read: Navaznosti.txt "M" rows (only two, both morning, on the town lines), the national candidate list `cr-plan/data/derived/interline.txt`, and every arrival of one line followed by a departure of another of the same operator within 25 minutes, 12:00-19:30, at every stop where a line of this sheet ends (also the other sheets' lines there). Chrudim, autobusová stanice, Hlinsko, nádraží, Pardubice, Polička, Skuteč, náměstí and Vysoké Mýto work as hubs: many lines arrive and leave within 15 minutes; a pair counts there only if no other line fits as well.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| MHD 3 → 5 → 1 or 4 → 3 | Chrudim | 3 ends at Markovice :10 / :40, 5 leaves :12 / :42 (11 of 13 at 2 minutes); 5 ends at the terminal :03 / :33, 4 leaves :17, 1 :48 (11 and 15 minutes); 1 ends at Na Větrníku :00 and 3 leaves :02 (4 of 5 at 2 minutes), 4 ends :31 and 3 leaves :32 (5 of 6 at 1 minute). Each line runs one way only. | Yes: 3 + 5 + 1 and 3 + 5 + 4, 2 buses each. |
| 708 → 706 → 708 | Bojanov | 708 ends at the church 13:32 / 15:32, 706 leaves 13:38 / 15:33 round to Kovářov (13:48 / 15:43), 708 leaves Kovářov 13:49 / 15:44. 706 has no other trips there. | Yes: 708 + 706, 1 bus. |
| 730 ⇄ 731 | Nasavrky | 14:05 / 14:05, 14:45 / 14:48, 15:19 / 15:20, 15:26 / 15:35; 15:34 / 15:35. | Yes: 730 + 731, 1 bus. |
| 713 → 712 → 713 | Ronov nad Doubravou | 12:39 / 12:42, 13:39 / 13:40, 15:41 / 15:45; nothing else arrives between. Back 13:05 / 13:36, 16:14 / 16:47. | Yes: 713 + 712, 1 bus. |
| 713 → 720 → 713 | Heřmanův Městec | 14:12 / 14:13 (and 17:57 / 18:02), back 14:39 / 14:52. | Yes: 713 + 720, 1 bus (it also serves Stolany, u Chvojků and Načešice, Vlastějov). |
| 713 → 712 → 714 → 715 → 715 → 714 → 713 | Ronov, Prachovice, závod, Třemošnice | 13:39 / 13:40, 14:06 / 14:07, 14:30 / 14:31, 15:43 / 15:45, 15:50 / 15:50, once a day. | Yes, at no cost: one line, 1 bus; the Ronov trips of 714 (Žlebské Chvalovice) and the Hoješín trips of 715 need a line anyway, and apart they cost one bus more. |
| 750 → 754 | Trhová Kamenice | 12:35 / 12:36, 17:35 / 17:36 (and 15:58 / 16:50); both lines end and start there. | Yes: 754 + 750, 1 bus. |
| 651 → 650652 → 651 | Dašice | 15:07 / 15:08 and 15:29 / 15:30; 14:01 / 14:05 (the 13:40 leaves 26 minutes after the 651 arrives). 650652 is on the Pardubicko sheet; 651 has more stops; the Pardubicko designer reads every 652 trip as run by 651 buses. | Yes, at no cost: 651 + 650652 here; 650652 added to `scope.json` with `"partner": "pardubicko"`. |
| 650608 → 782 | Chrast | 650608 (Pardubicko, CAR - TOUR) arrives 14:05, 16:11, 19:02 and 782 leaves 14:08, 16:15, 19:02; 15:07 / 15:21 to Rosice. Back once (13:43 / 13:50). | No: regular one way, but 650608 has more stops (23-30 a trip against 15), so the through line 608 + 782 belongs on the Pardubicko sheet; the card of 782 says so and its line keeps only the Chroustovice and Rosice rounds. |
| 650606 → 650600, 620700, 650604; 650604 → 650602; 650607 → 650604 | Pardubice, Hlavní nádraží | 650606 → 650600 13:35 / 13:35, 14:05 / 14:05 is another operator (CAR - TOUR). Same operator (UMBRELLA): 650606 → 620700 0 to 21 minutes, 650604 → 650602 6 / 6 / 11, 650607 → 650604 4 / 4. Pardubice is the main hub; 604 and 606 have their own departures and Pardubicko lines fit as well. | No: hub. |
| 713 → 707, 713 → 702, 710 → 702, 730 → 714 and others | Chrudim, autobusová stanice | 713 → 707 14:35 / 14:38, 17:32 / 17:35; 713 → 702 3 to 5 minutes four times; 710 → 702 13:17 / 13:21, 15:17 / 15:21; 730 → 714 14:20 / 14:20. All ARRIVA; at each arrival several lines leave within 10 minutes and no M row names any. | No: hub. |
| 606 ⇄ 604 | Heřmanův Městec | UMBRELLA, every arrival followed within 2 to 5 minutes by a departure of another number: 606 12:59 → 604 13:02, 604 13:30 → 606 13:32, 606 13:57 → 604 14:02. | Yes: 606 + 604, 606 + 604 Běstvina, 604 + 606, 1 bus each. |
| 604 → 650605 | Heřmanův Městec | 14:30 / 14:32, 16:30 / 16:35; 650605 is on the Pardubicko sheet (Pardubice – Choltice – Heřmanův Městec) and the 606 from Vápenný Podol also arrives 14:30. | No: the 13:54 and 15:54 are off the pattern here; for the Pardubicko sheet to judge. |
| 832 ⇄ 831 | Polička | 832 → 831 14:02 / 14:05, 16:02 / 16:05, 19:02 / 19:05; 831 → 832 13:47 / 14:08, 15:52 / 16:13. Each line's own departures fit as well (832 after 6 and 11 minutes, 831 after 13 to 18). | No: hub. |
| 828 → 831 | Polička | 17 minutes, four times. 831's own arrivals fit better. | No: hub. |
| 707 → 715 → 706 | Seč | 15:58 / 16:00, 16:39 / 16:41, once; ARRIVA's 606 also leaves 16:40. | No: a sentence on the card of 707. |
| 715 → 706 or 606 (ARRIVA) | Seč | 715 arrives 11:29, 13:29, 16:39; 706 leaves 11:30, 13:35, 16:41 and 606 leaves 13:33, 16:40; 706's own 13:25 arrival fits the 13:35. Clear only at 11:30 and 16:41. | No: once each, a sentence on the card of 706. |
| 702 → 755, 751 → 755, 037 → 777, 778 → 832 | Hlinsko | Waits of 0 to 20 minutes, two or three times, each line turning on its own as well. | No: hub. |
| 238 → 831, 770 / 777 / 778 / 780 / 651 | Skuteč | Waits of 1 to 25 minutes, not constant. | No. |
| 704 → 781 | Chrast | 13:25 / 13:38, 15:36 / 15:40; 781's own bus is there (13:17). | No. |
| 711 → 720 | Heřmanův Městec | 15:15 / 15:15, once. | No. |
| 625002 → 625003 | Na Větrníku | 18:09 / 18:12, 19:15 / 19:30, evening only. | No: a sentence on the card of 2. |
| M rows 625005 → 625002, 625005 → 625006 | Chrudim, Dopravní terminál | 5:08 → 5:25, 6:40 → 7:35, mornings. | No. |
| 605002 / 605001 / 605003 → 625001 / 625004 (interline.txt) | "Dopravní terminál" | Town lines of Havlíčkův Brod: the two towns' terminal stops share the name without the town. | No: chance. |

## Polička: one terminus under two names

831 and 832 set down at Polička, železniční stanice and leave from Polička, autobusová stanice (as on the Svitavsko sheet); no trip calls at both. `terminus_alias` makes them one terminus, under the name of the stop the buses leave from. The stop lists name both: the way into Polička ends at the railway station.

## Stops passed twice in one leg

Real second passes, kept in the stop lists: MHD 5 (Chrudim, autobusová stanice and Dopravní terminál, passed and then the end), 238 (gymnázium, Vítězslava Nováka out and back), 712 (Ronov, náměstí, out to Biskupice and back), 783 (Chrast, náměstí, start and end of the loop), 651 (Luže, ALFA; Jenišovice, Martinice; Chroustovice, zámek), 755 (Kameničky, pošta and Ovčín on the Dědová spur), 714 + 715 and 715 (Počátky spur, Žlebské Chvalovice loop), 704, 708, 730, 774, 782, 832, 703 (one village spur each).

## Line by line

### MHD Chrudim 3 Na Větrníku-Tyršovo nám.-nemocnice-Dopr.terminál-Markovice

The town network is four one-way pieces: 3 only runs Na Větrníku → Markovice (every 30 at :02 / :32 until 16:32, then 17:12, 18:12, 19:30), 5 only runs Markovice → round the town → the terminal (:12 / :42 until 16:42, 51 minutes, passing the terminal and Na Větrníku on the way), 1 (:48) and 4 (:17) only run the terminal → Na Větrníku. At Markovice 3 arrives :10 / :40 and 5 leaves :12 / :42 (11 of 13 afternoon arrivals 2 minutes apart); at the terminal 5 ends :03 / :33 and 4 leaves :17, 1 :48; at Na Větrníku 1 ends :00 and 4 :31 and 3 leaves :02 / :32 (5 of 5 each). So a bus runs 3 :02, 5 :42, 1 :48, back at :02, a 120-minute round, and another 3 :32, 5 :12, 4 :17. Two Simutrans lines every 60, two buses each, all legs exact in the window. The 5 leg is typed with its whole path (31 stops) and 51 minutes by hand, because 5 calls at the terminal twice and the reader would cut it at the first call. Step 4 EMPTY on 3 + 5 + 1: the automatic window (15:30-17:30) holds 17:02, where the real 3 leaves at 17:12; after 16:32 the service is hourly. Owner check: one circuit only.

- **MHD Chrudim 3 + 5 + 1**, every 60, 2 buses, window 15:30-17:30
  - Chrudim, Na Větrníku → Chrudim, Markovice, hřiště: EMPTY; slots 16:02 17:02(-), real 16:02 17:12; exact / within 3 / all 7 / 8 / 10; 38 min; typed 1
  - Chrudim, Markovice, hřiště → Chrudim, Dopravní terminál: ok; slots 15:42 16:42, real 15:42 16:42; exact / within 3 / all 5 / 8 / 8; 51 min; typed 41
  - Chrudim, Dopravní terminál → Chrudim, Na Větrníku: ok; slots 15:48 16:48, real 15:48 16:48; exact / within 3 / all 7 / 7 / 8; 12 min; typed 47
- **MHD Chrudim 3 + 5 + 4**, every 60, 2 buses, window 15:30-17:30
  - Chrudim, Na Větrníku → Chrudim, Markovice, hřiště: ok; slots 15:32 16:32, real 15:32 16:32; exact / within 3 / all 12 / 13 / 13; 38 min; typed 31
  - Chrudim, Markovice, hřiště → Chrudim, Dopravní terminál: ok; slots 16:12 17:12, real 16:12 17:12; exact / within 3 / all 13 / 14 / 16; 51 min; typed 11
  - Chrudim, Dopravní terminál → Chrudim, Na Větrníku: ok; slots 16:17 17:17, real 16:17 17:17; exact / within 3 / all 11 / 11 / 11; 14 min; typed 16

### MHD Chrudim 1 Dopr.terminál-Poděbradova-Tovární-Topolská-Na Větrníku

On the line of MHD Chrudim 3 (3 + 5 + 1).


### MHD Chrudim 4 Dopr.terminál-Poděbradova-Tovární-V Malecku-Topolská-Na Větrníku

On the line of MHD Chrudim 3 (3 + 5 + 4).


### MHD Chrudim 5 Markovice-Dopr.terminál-nemocnice-Tyršovo nám.-Na Větrníku-Tovární-Dopr.terminál

On the lines of MHD Chrudim 3.


### MHD Chrudim 2 Průmyslová II-Dopr.terminál-sídl.U Stadionu-nemocnice-Na Větrníku

In the afternoon only 14:25 Průmyslová II → Na Větrníku and 14:53 Na Větrníku → the terminal, plus 17:53 and 19:00 the terminal → Na Větrníku (18:09 / 18:12 and 19:15 / 19:30 before line 3: evening, not modelled). Průmyslová I and II, K Píšťovům and obchodní centrum have no other bus, so it gets a line every 480 with the two real trips; the bus goes from the terminal to Průmyslová II untimed, by the stops of the real 5:25. M row: the 5:08 of 5 runs on as the 5:25 of 2 (morning, once).

- **MHD Chrudim 2**, every 480, 1 bus, window 14:00-16:00
  - Chrudim, Průmyslová II → Chrudim, Na Větrníku: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 2; 26 min; typed 324
  - Chrudim, Na Větrníku → Chrudim, Dopravní terminál: ok; slots 14:53, real 14:53; exact / within 3 / all 1 / 2 / 5; 17 min; typed 352
  - Chrudim, Dopravní terminál → Chrudim, Průmyslová II: not timed

### MHD Chrudim 6 Dopr.terminál-sídl.U Stadionu-nemocnice-Tyršovo nám.-Na Větrníku-Topol

Not modelled: two afternoon trips (13:47 Obce Ležáků → Topol, 14:05 Topol → the terminal); every stop is on MHD Chrudim 2, the 3 + 5 lines or 704. M row: the 6:40 of 5 runs on as the 7:35 of 6 (morning, once).


### 037 Hlinsko-Chrudim-Pardubice

Four pairs a day, Hlinsko 6:20, 9:15, 11:45, 15:20 and Pardubice 7:55, 10:40, 13:40, 17:25; no repeating minute. One bus runs 13:40 → 14:47, 15:20 → 16:32, 17:25: exact every 480 with two slots each way (Pardubice 13:40, 17:25; Hlinsko 15:20, 11:45 typed as 19:45). The 13:10 Trhová Kamenice → Chrudim is off the pattern, its stops on the line.

- **037**, every 480, 1 bus, window 15:30-17:30
  - Pardubice, Hlavní nádraží → Hlinsko, nádraží: ok; slots 17:25, real 17:25; exact / within 3 / all 2 / 2 / 4; 64 min; typed 24 279
  - Hlinsko, nádraží → Pardubice, Hlavní nádraží: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 4; 72 min; typed 164 379

### 702 Hlinsko-Miřetice-Chrudim

Chrudim → Hlinsko 13:21, 14:21, 15:21, 16:35 (all but the 14:21 on to Srní, from where the bus comes back to the station as a 5-minute trip: 13:45, 14:38, 16:38); Hlinsko → Chrudim 14:20, 15:47, 16:31, 17:28. No repeating minute (Chrudim :21 three times, then :35; Hlinsko :20, :47, :31, :28): exact every 480 with four slots each way, 4 buses, the Srní return untimed. Short trips Hlinsko → Miřetice 13:23, 18:15, Miřetice → Chrudim 14:10, Chrudim → Miřetice 17:35, 18:40, Bítovany → Chrudim 13:02 are off the pattern, stops on the line. Lukavice, Výsonín is only on the Chrudim → Lukavička 13:51 (back 14:15): its own line every 480, 1 bus. Path check: the 14:20 and 16:31 go round by Tisovec (and the 14:20 by Smrček); the line takes the road of the 15:47 through Dolní Babákov (only there); Tisovec is on 771, Smrček on 781. Passing check ONE WAY at Hlinsko: the Miřetice and Srní short trips above.

- **702**, every 480, 4 buses, window 13:00-18:00
  - Chrudim, autobusová stanice → Hlinsko, Srní: ok; slots 13:21 14:21 15:21 16:35, real 13:21 14:21 15:21 16:35; exact / within 3 / all 4 / 6 / 10; 74 min; typed 260 320 380 454
  - Hlinsko, Srní → Hlinsko, nádraží: not timed
  - Hlinsko, nádraží → Chrudim, autobusová stanice: ok; slots 14:20 15:47 16:31 17:28, real 14:20 15:47 16:31 17:28; exact / within 3 / all 4 / 5 / 10; 73 min; typed 27 319 406 450
- **702 Lukavička**, every 480, 1 bus, window 13:00-15:00
  - Chrudim, autobusová stanice → Lukavice, Lukavička: ok; slots 13:51, real 13:51; exact / within 3 / all 1 / 1 / 1; 23 min; typed 290
  - Lukavice, Lukavička → Chrudim, autobusová stanice: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 1; 18 min; typed 314

### 750 Hlinsko-Trhová Kamenice-Nasavrky-Slatiňany-Chrudim-Pardubice

Long trips Hlinsko – Trhová Kamenice – Nasavrky – Chrudim – Pardubice: Pardubice 15:15 → Hlinsko, Hlinsko 18:10 → Pardubice, Hlinsko, škola Smetanova 14:35 → Chrudim, Chrudim 14:45 and 18:33 → Hlinsko, Chrudim 14:26 → Pardubice; shuttles Trhová Kamenice – Hlinsko 13:10, 13:45, 14:11, 16:50, 17:10. Two lines every 480, one bus each: 750 (Pardubice 15:15, Hlinsko 18:10) and 750 Chrudim (škola Smetanova 14:35, Chrudim 18:33; everyone gets off at Hlinsko, nádraží and the bus runs empty to škola Smetanova). The 14:45 Chrudim → Hlinsko and the 13:10 / 13:45 / 14:11 shuttles are off the pattern, stops on the lines; the 16:50 / 17:10 shuttles run with 754. Passing check ONE WAY at Rváčov: those trips.

- **750**, every 480, 1 bus, window 13:40-15:40
  - Pardubice, Hlavní nádraží → Hlinsko, nádraží: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 3; 80 min; typed 374
  - Hlinsko, nádraží → Pardubice, Hlavní nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 77 min; typed 69
- **750 Chrudim**, every 480, 1 bus, window 13:40-15:40
  - Hlinsko, škola Smetanova → Chrudim, autobusová stanice: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 67 min; typed 334
  - Chrudim, autobusová stanice → Hlinsko, nádraží: ok; slots no slot, real 14:45; exact / within 3 / all 2 / 2 / 7; 54 min; typed 92

### 754 Horní Bradlo-Trhová Kamenice-Údavy-Hlinsko

754 runs Trhová Kamenice → Vršov 12:36, 15:22 (back 12:53, 15:40), Trhová Kamenice → Hlinsko by Údavy 13:10 (back 14:35), Trhová Kamenice → Horní Bradlo 17:36 (back 17:47), and Hlinsko → Údavy 16:35 / Údavy → Hlinsko 17:20. At Trhová Kamenice 750 arrives and 754 leaves within a minute twice (12:35 / 12:36, 17:35 / 17:36). The trips fit one bus all afternoon with the 750 shuttles 16:50 / 17:10 between them: one circuit every 480, all ten legs exact. Step 4 FEWER on the four legs Trhová Kamenice ↔ Hlinsko and ↔ Horní Bradlo: the other real departures there are 750 trips of other lines (13:10, 14:11, 15:19, 16:22 to Hlinsko; 13:50, 14:42 from Hlinsko) and the Vršov trips of this line passing Horní Bradlo (12:36, 15:22; 12:57, 15:44).

- **754 + 750**, every 480, 1 bus, window 12:30-18:00
  - Trhová Kamenice, náměstí → Horní Bradlo, Vršov: ok; slots 12:36, real 12:36; exact / within 3 / all 1 / 1 / 1; 15 min; typed 215
  - Horní Bradlo, Vršov → Trhová Kamenice, náměstí: ok; slots 12:53, real 12:53; exact / within 3 / all 1 / 1 / 1; 15 min; typed 232
  - Trhová Kamenice, náměstí → Hlinsko, škola Smetanova: ok; slots 13:10, real 13:10; exact / within 3 / all 1 / 1 / 2; 30 min; typed 249
  - Hlinsko, škola Smetanova → Trhová Kamenice, náměstí: ok; slots 14:35, real 12:35 14:35; exact / within 3 / all 1 / 1 / 2; 32 min; typed 334
  - Trhová Kamenice, náměstí → Horní Bradlo, Vršov: ok; slots 15:22, real 15:22; exact / within 3 / all 1 / 1 / 2; 15 min; typed 381
  - Horní Bradlo, Vršov → Trhová Kamenice, náměstí: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 2; 18 min; typed 399
  - Trhová Kamenice, náměstí → Hlinsko, nádraží: FEWER; slots 16:50, real 13:10 14:11 15:19 16:22 16:50; exact / within 3 / all 1 / 1 / 11; 14 min; typed 469
  - Hlinsko, nádraží → Trhová Kamenice, náměstí: FEWER; slots 17:10, real 13:50 14:42 17:10; exact / within 3 / all 1 / 1 / 8; 25 min; typed 9
  - Trhová Kamenice, náměstí → Horní Bradlo, autobusová stanice: FEWER; slots 17:36, real 12:36 15:22 17:36; exact / within 3 / all 1 / 1 / 6; 10 min; typed 35
  - Horní Bradlo, autobusová stanice → Trhová Kamenice, náměstí: FEWER; slots 17:47, real 12:57 15:44 17:47; exact / within 3 / all 1 / 1 / 6; 11 min; typed 46

### 705 Licibořice,Šiškovice-Svídnice-Slatiňany-Chrudim

Chrudim 13:35, 14:45, 16:05 → Licibořice, Šiškovice, back 14:10, 15:36, one bus turning at once at 14:10. Each trip goes another road (by Škrovád and Lukavice, by the hospital and Svídnice, by Borzna). Exact every 480 with the two real rounds, each leg on its own trip's road; at Šiškovice three buses arrive in the afternoon and two leave (the morning starts there at 4:35), so the 16:05 is off the pattern.

- **705**, every 480, 1 bus, window 13:30-16:00
  - Chrudim, autobusová stanice → Licibořice, Šiškovice: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 1 / 1; 35 min; typed 274
  - Licibořice, Šiškovice → Chrudim, autobusová stanice: ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 2; 30 min; typed 309
  - Chrudim, autobusová stanice → Licibořice, Šiškovice: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 4; 40 min; typed 344
  - Licibořice, Šiškovice → Chrudim, autobusová stanice: ok; slots 15:36, real 15:36; exact / within 3 / all 1 / 1 / 2; 24 min; typed 395

### 709 Chrudim-Tuněchody-Hrochův Týnec-Bořice,Podbor

Chrudim → Tuněchody :47 every two hours all day (9:47, 11:47, 13:49, 15:47), back :01 (10:01, 12:01, 14:03, 16:01); once to Vejvanovice through Úhřetice (14:47, back 15:13), in the even hour the Tuněchody bus does not run. One bus alternates, so one line every 120 with Chrudim twice (fork-schedule.md, a branch too thin for its own line, PID 483). Window 13:30-16:30, the hours the alternation runs; in the automatic window (15:30-17:30) the Vejvanovice slots 16:47 / 17:13 have no real trip, because the branch runs once a day.

- **709**, every 120, 1 bus, window 13:30-16:30
  - Chrudim, autobusová stanice → Tuněchody: ok; slots 13:47 15:47, real 13:49 15:47; exact / within 3 / all 3 / 4 / 4; 12 min; typed 46
  - Tuněchody → Chrudim, autobusová stanice: ok; slots 14:01 16:01, real 14:03 16:01; exact / within 3 / all 3 / 4 / 6; 12 min; typed 60
  - Chrudim, autobusová stanice → Vejvanovice: ok; slots 14:47, real 14:47; exact / within 3 / all 1 / 1 / 2; 17 min; typed 106
  - Vejvanovice → Chrudim, autobusová stanice: ok; slots 15:13, real 15:13; exact / within 3 / all 1 / 1 / 1; 17 min; typed 12

### 704 Chrudim-Kočí-Trojovice-Chrast

Chrudim 12:40, 14:50, 16:40, 18:40 → Chrast, Chrast 13:45, 15:50, 17:38 → Chrudim, one bus, no repeating minute (every 120 at :40 / :45 fails at 14:50 and 17:38). Three roads: by Přestavlky, by Topol, MŠ, and the short one by Trojovice, hřiště. Exact every 480 with the three rounds, each leg on its own trip's road, so Trojovice, hřiště, Topol, MŠ and Nabočany are on the line. The 18:40 is off the pattern.

- **704**, every 480, 1 bus, window 12:30-18:30
  - Chrudim, autobusová stanice → Chrast, náměstí: ok; slots 12:40, real 12:40; exact / within 3 / all 1 / 1 / 2; 45 min; typed 219
  - Chrast, náměstí → Chrudim, autobusová stanice: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 2; 39 min; typed 284
  - Chrudim, autobusová stanice → Chrast, náměstí: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 2; 46 min; typed 349
  - Chrast, náměstí → Chrudim, autobusová stanice: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 1; 40 min; typed 409
  - Chrudim, autobusová stanice → Chrast, náměstí: ok; slots 16:40, real 16:40; exact / within 3 / all 1 / 1 / 2; 42 min; typed 459
  - Chrast, náměstí → Chrudim, autobusová stanice: ok; slots 17:38, real 17:38; exact / within 3 / all 2 / 2 / 2; 30 min; typed 37

### 730 Nasavrky-Ctětín-Miřetice-Podlíšťany-Chrudim

At Nasavrky 730 and 731 hand over all afternoon: 730 arrives 14:05, 731 leaves 14:05; 731 arrives 14:45, 730 leaves 14:48 (to Miřetice); 730 arrives 15:19, 731 leaves 15:20; 731 arrives 15:26, 730 leaves 15:35. One circuit every 480 with the real trips (Chrudim 13:20 … 15:35), 1 bus. Nasavrky has three arrivals from Chrudim (13:20, 14:51, 16:20) and two departures for it (13:20 by Miřetice, 15:35): the 13:20 by Miřetice and 14:51 back are a second line every 480, 1 bus; the 16:20 is off the pattern (the 730 morning starts at Nasavrky 4:30). The 14:05 to Krásné is typed by the road of the 15:35 (through České Lhotice, Vedralka, which has no other bus); the real 14:05 goes by Hodonín, served by the 15:20 / 15:23.

- **730 + 731**, every 480, 1 bus, window 13:00-17:00
  - Chrudim, autobusová stanice → Nasavrky, náměstí: ok; slots 13:20, real 13:20; exact / within 3 / all 1 / 1 / 2; 45 min; typed 259
  - Nasavrky, náměstí → Krásné, Chlum, zvonice: ok; slots 14:05, real 14:05 15:35; exact / within 3 / all 1 / 1 / 3; 23 min; typed 304
  - Krásné, Chlum, zvonice → Nasavrky, náměstí: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 3; 15 min; typed 329
  - Nasavrky, náměstí → Miřetice, autobusová stanice: ok; slots 14:48, real 13:20 14:48; exact / within 3 / all 1 / 1 / 3; 11 min; typed 347
  - Miřetice, autobusová stanice → Nasavrky, náměstí: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 2; 14 min; typed 364
  - Nasavrky, náměstí → Hodonín: ok; slots 15:20, real 14:05 15:20; exact / within 3 / all 1 / 1 / 4; 3 min; typed 379
  - Hodonín → Nasavrky, náměstí: ok; slots 15:23, real 14:41 15:23; exact / within 3 / all 1 / 1 / 4; 3 min; typed 382
  - Nasavrky, náměstí → Chrudim, autobusová stanice: ok; slots 15:35, real 15:35; exact / within 3 / all 1 / 1 / 2; 50 min; typed 394
- **730**, every 480, 1 bus, window 14:40-16:40
  - Nasavrky, náměstí → Chrudim, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 60 min; typed 259
  - Chrudim, autobusová stanice → Nasavrky, náměstí: ok; slots 14:51, real 14:51 16:20; exact / within 3 / all 1 / 2 / 3; 43 min; typed 350

### 731 Krásné,Chlum-Krásné-Nasavrky

On the line of 730 (730 + 731). The 15:35 to Krásné, Chlum is off the pattern; no bus leaves there until 6:12.


### 706 Chrudim-Rabštejnská Lhota-Křižanovice-Bojanov-Seč

At Seč 715 arrives before 706 leaves (11:29 / 11:30, 13:29 / 13:35, 16:39 / 16:41), but the 13:35 is the turn of 706's own 13:25 arrival and ARRIVA's 606 leaves 13:33 and 16:40 too, so only 11:30 and 16:41 are clear, once each in the afternoon: a sentence on the card, not joined. Chrudim → Seč 12:38, 14:43, 16:38, 18:15 (and 5:38, 9:38); Seč → Chrudim 11:30, 13:35, 15:35, 16:41. Every 120 at :38 / :35 is exact four times at Chrudim and twice at Seč; the 14:43 is 5 minutes off, the 16:41 and 18:15 off the pattern. It passes Step 4 in the automatic window (15:30-17:30); :43 would hit one trip instead of four, so the 14:43 stays 5 minutes off. The two short trips Bojanov, kostel → Kovářov are on 708 + 706.

- **706**, every 120, 1 bus, window 15:30-17:30
  - Chrudim, autobusová stanice → Seč, náměstí: ok; slots 16:38, real 16:38; exact / within 3 / all 2 / 2 / 7; 47 min; typed 97
  - Seč, náměstí → Chrudim, autobusová stanice: ok; slots 15:35, real 15:35 16:41; exact / within 3 / all 2 / 2 / 5; 50 min; typed 34

### 707 Chrudim-Mladoňovice-Bojanov-Seč-Běstvina

Chrudim → Seč 11:38, 14:38, 17:35; Seč → Běstvina 12:35, 15:32 (the same buses, at once or after 9 minutes); Běstvina → Chrudim only 12:52 (and 6:13); the 15:45 Běstvina → Seč ends at Seč, the 17:35 too. At Seč three 707 buses arrive from Chrudim and one leaves for it, so the line runs once per 8 hours: out as the 14:38 (the only trip by the Seč dam and Prosíčka, which have no other afternoon bus), on to Běstvina at 15:32, back as the 12:52 (typed 20:52). Exact, 1 bus. Chrudim 15:45 → Bojanov, kostel and 16:17 back are off the pattern. Once a day the 14:38 bus is back at Seč at 15:58 and 715 leaves for Starý Dvůr at 16:00: a sentence on the card.

- **707**, every 480, 1 bus, window 12:30-16:00
  - Chrudim, autobusová stanice → Seč, náměstí: ok; slots 14:38, real 14:38; exact / within 3 / all 1 / 1 / 3; 54 min; typed 337
  - Seč, náměstí → Běstvina, zámek: ok; slots 15:32, real 12:35 15:32; exact / within 3 / all 1 / 1 / 3; 13 min; typed 391
  - Běstvina, zámek → Chrudim, autobusová stanice: ok; slots 12:52, real 12:52; exact / within 3 / all 1 / 1 / 2; 59 min; typed 231

### 708 Chrudim-Morašice-Hrbokov-Bojanov

Chrudim 12:46, 14:42 → Bojanov, kostel (13:32, 15:32); 706 leaves the church at 13:38 and 15:33 round Horní Bezděkov to Kovářov (13:48, 15:43), and 708 leaves Kovářov at 13:49 and 15:44 for Chrudim. 706 runs no other trips there, and 708 ends at the church only these two times: a switching pair, both afternoon rounds. Chrudim 16:46 turns at Kovářov (17:27 / 17:28) without the loop. One circuit every 480 with the three real rounds, 1 bus, all exact. The 18:37 to Kovářov, dolní is off the pattern.

- **708 + 706**, every 480, 1 bus, window 12:30-18:00
  - Chrudim, autobusová stanice → Bojanov, kostel: ok; slots 12:46, real 12:46; exact / within 3 / all 1 / 1 / 1; 46 min; typed 225
  - Bojanov, kostel → Bojanov, Kovářov, muzeum: ok; slots 13:38, real 13:38; exact / within 3 / all 1 / 1 / 1; 10 min; typed 277
  - Bojanov, Kovářov, muzeum → Chrudim, autobusová stanice: ok; slots 13:49, real 13:49; exact / within 3 / all 1 / 1 / 1; 36 min; typed 288
  - Chrudim, autobusová stanice → Bojanov, kostel: ok; slots 14:42, real 14:42; exact / within 3 / all 1 / 1 / 1; 50 min; typed 341
  - Bojanov, kostel → Bojanov, Kovářov, muzeum: ok; slots 15:33, real 15:33; exact / within 3 / all 1 / 1 / 2; 10 min; typed 392
  - Bojanov, Kovářov, muzeum → Chrudim, autobusová stanice: ok; slots 15:44, real 15:44; exact / within 3 / all 1 / 1 / 1; 35 min; typed 403
  - Chrudim, autobusová stanice → Bojanov, Kovářov, muzeum: ok; slots 16:46, real 16:46; exact / within 3 / all 1 / 1 / 1; 41 min; typed 465
  - Bojanov, Kovářov, muzeum → Chrudim, autobusová stanice: ok; slots 17:28, real 17:28; exact / within 3 / all 1 / 1 / 1; 32 min; typed 27

### 710 Chrudim-Heřmanův Městec-Čáslav

Chrudim → Čáslav :42 all day (6:42, 8:42, 11:42, 13:42, 14:42, 15:42, 17:42), with :42 short trips to Heřmanův Městec in the morning; Čáslav → Chrudim :18 (5:18, 9:18, 12:18, 14:18, 15:18, 17:18, 19:18). Hourly passes Step 4 in the automatic window (14:10-16:10) and is exact 7 times each way; Chrudim has no 16:42, Čáslav no 13:18 and 16:18. 3 buses. The three hours without a bus are outside the model window and the hourly row is exact seven times each way, so Step 4 decides it; no owner check.

- **710**, every 60, 3 buses, window 14:10-16:10
  - Chrudim, autobusová stanice → Čáslav, železniční stanice: ok; slots 14:42 15:42, real 14:42 15:42; exact / within 3 / all 7 / 7 / 8; 60 min; typed 41
  - Čáslav, železniční stanice → Chrudim, autobusová stanice: ok; slots 14:18 15:18, real 14:18 15:18; exact / within 3 / all 7 / 7 / 8; 59 min; typed 17

### 711 Chrudim-Sobětuchy-Rozhovice-Čepí-Heřmanův Městec

Two trips each way a day. Afternoon: Chrudim 13:20 → Dřenice, back 13:36; Chrudim 14:45 → Heřmanův Městec (15:15); Heřmanův Městec 15:05 → Chrudim leaves before the 14:45 arrives. Sobětuchy, Zavadilka and Markovická have no other bus. One line every 480, 1 bus: the Dřenice round and the 14:45 exact, the return from Heřmanův Městec untimed by the stops of the 15:05. At Heřmanův Městec 711 arrives 15:15 and 720 leaves 15:15 to Míčov, once: not joined.

- **711**, every 480, 1 bus, window 13:20-15:20
  - Chrudim, autobusová stanice → Dřenice: ok; slots 13:20, real 13:20 14:45; exact / within 3 / all 1 / 1 / 2; 15 min; typed 259
  - Dřenice → Chrudim, autobusová stanice: ok; slots 13:36, real 13:36; exact / within 3 / all 1 / 1 / 2; 13 min; typed 275
  - Chrudim, autobusová stanice → Heřmanův Městec, nádraží: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 2; 30 min; typed 344
  - Heřmanův Městec, nádraží → Chrudim, autobusová stanice: not timed

### 713 Chrudim-Morašice-Heřmanův Městec-Načešice-Podhořany u Ronova n.D.-Ronov n.Doubr.

Chrudim → Ronov 11:46, 12:44, 14:44, 15:46, 17:49, Ronov → Chrudim 13:36, 15:50, 16:47; short trips Chrudim → Heřmanův Městec 13:46, 18:36 and back 12:52, 14:52, 18:15, 19:00. Each 712 loop leaves Ronov 1 to 4 minutes after a 713 arrives (12:39 / 12:42, 13:39 / 13:40, 15:41 / 15:45), with no other arrival between. After the 12:42 and 15:45 loops 713 leaves for Chrudim at 13:36 and 16:47. After the 13:40 loop (back 14:06) the hand-overs are each 0 to 2 minutes: 714 Ronov 14:07 → Prachovice, závod 14:30; 715 14:31 → Hoješín 15:02; 715 15:18 → Třemošnice 15:43; 714 15:45 → Ronov 15:50; 713 15:50 → Chrudim. Three lines every 480, all exact: 713 + 712 (the 11:46 and 14:44 rounds, which chain at Chrudim 14:35 / 14:44; 1 bus), 713 + 712 + 714 + 715 (the 12:44 chain; 1 bus, 114 entries) and 713 + 720 (713 → 720 at Heřmanův Městec 14:12 / 14:13, and again 17:57 / 18:02; back 14:39 / 14:52; 1 bus, which also serves Stolany, u Chvojků and Načešice, Vlastějov, which have no other bus). The Moravany → Ronov returns are untimed (the real buses leave Moravany a minute after arriving). The 15:46, 17:49 and the other short trips are off the pattern. Path check: the 11:46 goes by Sobětuchy and Stolany (on 708 + 706 and 713 + 720). Passing check ONE WAY at Stolany: the short trips.

- **713 + 712**, every 480, 1 bus, window 11:30-17:00
  - Chrudim, autobusová stanice → Ronov nad Doubravou, náměstí: ok; slots 11:46 14:44, real 11:46 14:44 15:46; exact / within 3 / all 2 / 2 / 7; 53 min; typed 165 343
  - Ronov nad Doubravou, náměstí → Ronov nad Doubravou, Moravany: ok; slots 12:42 15:45, real 12:42 15:45; exact / within 3 / all 2 / 2 / 2; 18 min; typed 221 404
  - Ronov nad Doubravou, Moravany → Ronov nad Doubravou, náměstí: not timed
  - Ronov nad Doubravou, náměstí → Chrudim, autobusová stanice: ok; slots 13:36 16:47, real 13:36 16:47; exact / within 3 / all 2 / 2 / 6; 59 min; typed 275 466
- **713 + 712 + 714 + 715**, every 480, 1 bus, window 12:30-17:00
  - Chrudim, autobusová stanice → Ronov nad Doubravou, náměstí: ok; slots 12:44, real 12:44; exact / within 3 / all 1 / 1 / 2; 55 min; typed 223
  - Ronov nad Doubravou, náměstí → Ronov nad Doubravou, Moravany: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 1; 18 min; typed 279
  - Ronov nad Doubravou, Moravany → Ronov nad Doubravou, náměstí: not timed
  - Ronov nad Doubravou, náměstí → Prachovice, závod: ok; slots 14:07, real 14:07; exact / within 3 / all 1 / 1 / 1; 23 min; typed 306
  - Prachovice, závod → Seč, Hoješín: ok; slots 14:31, real 14:31; exact / within 3 / all 1 / 1 / 1; 31 min; typed 330
  - Seč, Hoješín → Třemošnice, autobusová stanice: ok; slots 15:18, real 15:18; exact / within 3 / all 1 / 1 / 1; 25 min; typed 377
  - Třemošnice, autobusová stanice → Ronov nad Doubravou, náměstí: ok; slots 15:45, real 15:45; exact / within 3 / all 1 / 1 / 1; 5 min; typed 404
  - Ronov nad Doubravou, náměstí → Chrudim, autobusová stanice: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 2; 50 min; typed 409
- **713 + 720**, every 480, 1 bus, window 13:30-15:30
  - Chrudim, autobusová stanice → Heřmanův Městec, nádraží: ok; slots 13:46, real 13:46 14:44; exact / within 3 / all 1 / 1 / 11; 26 min; typed 285
  - Heřmanův Městec, nádraží → Míčov-Sušice, Míčov, točna: ok; slots 14:13, real 14:13 15:15; exact / within 3 / all 1 / 1 / 6; 12 min; typed 312
  - Míčov-Sušice, Míčov, točna → Heřmanův Městec, nádraží: ok; slots 14:25, real 14:25 14:45; exact / within 3 / all 1 / 1 / 9; 14 min; typed 324
  - Heřmanův Městec, nádraží → Chrudim, autobusová stanice: ok; slots 14:52, real 14:14 14:52; exact / within 3 / all 1 / 1 / 13; 26 min; typed 351

### 712 Ronov n.Doubr.-Biskupice-Kněžice-Ronov n.Doubr.,Moravany-Třemošnice

On the lines 713 + 712 and 713 + 712 + 714 + 715. The 13:40 and 15:45 run out to Biskupice and back through the square before going on, so Ronov, náměstí is twice in the leg. Passing check ONE WAY: the Moravany → Ronov legs are untimed, so their three real trips read as off the pattern.


### 714 Chrudim-Heřmanův Městec-Prachovice-Třemošnice-Ronov n.Doubr.

Chrudim → Třemošnice 13:10, 14:20, 15:38, 16:35; Třemošnice → Chrudim 13:35, 14:16, 15:15, 16:30; no repeating minute: exact every 480, 2 buses (the 13:35 arrives at 14:20 and leaves again at once). Ronov 14:07 → Prachovice and Třemošnice 15:45 → Ronov are on 713 + 712 + 714 + 715; Heřmanův Městec trips 12:02, 17:35, 18:40, 19:00 off the pattern. Path check (said on the card): the 16:35 goes by Bylany, hlavní silnice – Lány – Morašice – Chotěnice instead of Rozhovice – Nová Doubrava; the 13:10, 13:35 and 14:16 by Prachovice, hájovna instead of Třemošnice, Skoranov, the 14:16 also by Prachovice, závod and without Rozhovice and Nová Doubrava. All those stops are on other lines.

- **714**, every 480, 2 buses, window 13:00-17:00
  - Chrudim, autobusová stanice → Třemošnice, autobusová stanice: ok; slots 13:10 14:20 15:38 16:35, real 13:10 14:20 15:38 16:35; exact / within 3 / all 4 / 4 / 6; 46 min; typed 249 319 397 454
  - Třemošnice, autobusová stanice → Chrudim, autobusová stanice: ok; slots 13:35 14:16 15:15 16:30, real 13:35 14:16 15:15 16:30; exact / within 3 / all 4 / 4 / 5; 45 min; typed 274 315 374 449

### 715 Seč-Třemošnice-Prachovice

Seč 12:55 → Prachovice by Počátky and 13:16 back; Prachovice 14:31 → Hoješín through Seč and Hoješín 15:18 → Třemošnice (on 713 + 712 + 714 + 715, see 713); Seč 16:00 → Starý Dvůr, 16:20 back. 715 is the 12:55 / 13:16 shuttle, 1 bus. The Starý Dvůr trips are off the pattern, stops on the lines.

- **715**, every 480, 1 bus, window 15:30-17:30
  - Seč, náměstí → Prachovice, závod: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 21 min; typed 234
  - Prachovice, závod → Seč, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 13 min; typed 255

### 720 Ronov n.Doubr.-Třemošnice-Míčov-Sušice-Heřmanův Městec

Heřmanův Městec → Třemošnice 13:15, 16:05; Třemošnice → Heřmanův Městec 14:30, 17:10; Míčov 14:13 / 14:25 and 15:15 / 15:34. The trips but the 14:13 fit one bus: one circuit every 480, all exact. The 14:13 is on 713 + 720. Step 4 FEWER on the Míčov legs: the other departures there are the Třemošnice trips of this line passing Míčov (13:15 / 16:05 out, 14:45 / 17:25 back) and the 14:13 / 14:25 on 713 + 720.

- **720**, every 480, 1 bus, window 13:00-17:30
  - Heřmanův Městec, nádraží → Třemošnice, autobusová stanice: ok; slots 13:15, real 13:15; exact / within 3 / all 1 / 1 / 1; 32 min; typed 254
  - Třemošnice, autobusová stanice → Heřmanův Městec, nádraží: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 2; 30 min; typed 329
  - Heřmanův Městec, nádraží → Míčov-Sušice, Míčov, točna: FEWER; slots 15:15, real 13:15 14:13 15:15 16:05; exact / within 3 / all 1 / 1 / 6; 18 min; typed 374
  - Míčov-Sušice, Míčov, točna → Heřmanův Městec, nádraží: FEWER; slots 15:34, real 14:25 14:45 15:34 17:25; exact / within 3 / all 1 / 1 / 9; 15 min; typed 393
  - Heřmanův Městec, nádraží → Třemošnice, autobusová stanice: ok; slots 16:05, real 16:05; exact / within 3 / all 1 / 1 / 3; 32 min; typed 424
  - Třemošnice, autobusová stanice → Heřmanův Městec, nádraží: ok; slots 17:10, real 17:10; exact / within 3 / all 1 / 1 / 2; 30 min; typed 9

### 606 Seč-Vápenný Podol-Heřmanův Městec-Čepí-Pardubice

Two licences: 650606 (UMBRELLA, 34 trips) and 620606 (ARRIVA, 5 trips; trip numbers 1-6 repeat, so the design names trips by licence). Pardubice → Seč 14:20, 15:20 (ARRIVA), 17:20, 18:28; Seč → Pardubice 12:33, 13:33 (ARRIVA), 15:35, 18:31: exact every 480, 3 buses. At Heřmanův Městec the UMBRELLA buses never wait: every arrival is followed within 2 to 5 minutes by a departure of another number (606 12:59 → 604 13:02, 604 13:30 → 606 13:32, 606 13:57 → 604 14:02, 604 14:30 → 650605 14:32, 604 16:30 → 650605 16:35, 606 16:59 → 606 17:02; 650605 12:48 is the only other arrival, 14 minutes before the 13:02). So the short 606 trips run through with 604: 606 + 604 (12:26 / 13:02 / 14:28, 1 bus), 606 + 604 Běstvina (13:20 / 14:02 / 14:56 / 16:01 / 17:25 / 18:30, 1 bus), 604 + 606 on the card of 604 (12:54 / 13:32, 1 bus), and 606 Heřmanův Městec (16:22 / 17:02, 1 bus), all exact. Off the pattern: the 15:32 to Pardubice, the Vápenný Podol trip (13:47 / 14:14) and the 16:40 Seč → Heřmanův Městec. Step 4 FEWER on 606 + 604 Běstvina at Pardubice: the other departures read there are the 606 trips of the other lines. Passing check ONE WAY at Heřmanův Městec: the 15:32, the Vápenný Podol trip and the 16:40.

- **606**, every 480, 3 buses, window 12:30-19:00
  - Pardubice, Hlavní nádraží → Seč, náměstí: ok; slots 14:20 15:20 17:20 18:28, real 14:20 15:20 17:20 18:28; exact / within 3 / all 4 / 4 / 8; 69 min; typed 19 87 319 379
  - Seč, náměstí → Pardubice, Hlavní nádraží: ok; slots 12:33 13:33 15:35 18:31, real 12:33 13:33 15:35 18:31; exact / within 3 / all 4 / 4 / 6; 62 min; typed 90 212 272 394
- **606 + 604**, every 480, 1 bus, window 15:30-17:30
  - Pardubice, Hlavní nádraží → Heřmanův Městec, nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 33 min; typed 205
  - Heřmanův Městec, nádraží → Třemošnice, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 5; 23 min; typed 241
  - Třemošnice, autobusová stanice → Pardubice, Hlavní nádraží: ok; slots no slot, real 16:07; exact / within 3 / all 1 / 1 / 9; 69 min; typed 327
- **606 + 604 Běstvina**, every 480, 1 bus, window 13:00-19:00
  - Pardubice, Hlavní nádraží → Heřmanův Městec, nádraží: ok; slots 13:20, real 13:20; exact / within 3 / all 1 / 1 / 4; 37 min; typed 259
  - Heřmanův Městec, nádraží → Třemošnice, autobusová stanice: ok; slots 14:02, real 14:02 15:32; exact / within 3 / all 1 / 1 / 6; 29 min; typed 301
  - Třemošnice, autobusová stanice → Běstvina, zámek: ok; slots 14:56, real 14:56 18:21; exact / within 3 / all 1 / 1 / 3; 8 min; typed 355
  - Běstvina, zámek → Pardubice, Hlavní nádraží: ok; slots 16:01, real 16:01; exact / within 3 / all 1 / 1 / 1; 63 min; typed 420
  - Pardubice, Hlavní nádraží → Běstvina, zámek: ok; slots 17:25, real 17:25; exact / within 3 / all 1 / 1 / 1; 61 min; typed 24
  - Běstvina, zámek → Pardubice, Hlavní nádraží: ok; slots 18:30, real 18:30; exact / within 3 / all 1 / 1 / 2; 62 min; typed 89
- **606 Heřmanův Městec**, every 480, 1 bus, window 15:30-17:30
  - Pardubice, Hlavní nádraží → Heřmanův Městec, nádraží: ok; slots 16:22, real 16:22; exact / within 3 / all 1 / 1 / 3; 37 min; typed 441
  - Heřmanův Městec, nádraží → Pardubice, Hlavní nádraží: ok; slots 17:02, real 15:32 17:02; exact / within 3 / all 1 / 1 / 8; 33 min; typed 1

### 604 Pardubice-Heřmanův Městec-Prachovice-Seč-Třemošnice-Běstvina

Pardubice → Heřmanův Městec by Dřenice 12:54, 13:54, 15:54; Heřmanův Městec → Třemošnice 13:02, 14:02; Třemošnice → Pardubice 12:33, 14:28; Pardubice → Třemošnice 14:54, 19:25; Třemošnice → Běstvina 14:56; Běstvina → Pardubice 16:01, 18:30; Pardubice → Běstvina 17:25; Heřmanův Městec → Pardubice 18:02. The trips from Heřmanův Městec are run by the buses of the short 606 trips (on the card of 606); the 12:54 goes back as 606 at 13:32 (604 + 606, 1 bus). The 13:54 and 15:54 go on as 650605 (Pardubicko sheet) and are off the pattern here, with the 14:54, 19:25, 12:33 and 18:02. Step 4 FEWER on 604 + 606: the other Pardubice departures by Dřenice in its window are those trips. Passing check ONE WAY at Třibřichy: the same trips.

- **604 + 606**, every 480, 1 bus, window 13:00-15:00
  - Pardubice, Hlavní nádraží → Heřmanův Městec, nádraží: FEWER; slots no slot, real 13:54 14:54; exact / within 3 / all 1 / 1 / 11; 36 min; typed 233
  - Heřmanův Městec, nádraží → Pardubice, Hlavní nádraží: ok; slots 13:32, real 13:32; exact / within 3 / all 1 / 1 / 8; 33 min; typed 271

### 751 Hlinsko-Herálec

Hlinsko :10 every hour, to Herálec in odd hours (13:10, 15:10, 17:10, 18:10) and to Vortová in even hours (14:10, 16:10); back :35-:40. One bus alternates: one line every 120 with Hlinsko twice, all slots exact in the window. The 18:10 to Herálec (an even hour) and the 13:40 back (5 minutes before the :35) are off the pattern.

- **751**, every 120, 1 bus, window 15:30-17:30
  - Hlinsko, nádraží → Herálec: ok; slots 17:10, real 17:10; exact / within 3 / all 3 / 3 / 7; 22 min; typed 9
  - Herálec → Hlinsko, nádraží: ok; slots 15:35, real 15:35; exact / within 3 / all 2 / 2 / 6; 25 min; typed 34
  - Hlinsko, nádraží → Vortová, točna: ok; slots 16:10, real 16:10; exact / within 3 / all 2 / 2 / 2; 13 min; typed 69
  - Vortová, točna → Hlinsko, nádraží: ok; slots 16:40, real 16:40; exact / within 3 / all 2 / 2 / 2; 15 min; typed 99

### 755 Hlinsko-Svratka-Krouna

Hlinsko → Krouna 13:06, 14:20, 15:28, Krouna → Hlinsko 14:10, 15:35 (at Krouna three arrive, two leave; next trip from Krouna 4:42); Hlinsko → Svratouch 16:20, 18:10, back 13:00, 17:10, 19:20; Hlinsko → Dědová 14:45, back 15:15; Hlinsko 17:10 through Dědová, Filipov and Kameničky to Svratka (the only trip by Kameničky and Chlumětín, Krejcar). Three lines every 480: Krouna (2 rounds, 2 buses), Svratouch (2 rounds, 1 bus), Dědová (14:45 / 15:15, 17:10 to Svratka and 20:40 back, 1 bus). The 13:00 Svratouch → Hlinsko and 15:28 to Krouna are off the pattern. Step 4 FEWER on the Dědová line's Svratka legs: the other departures in its window are Krouna and Svratouch trips passing Svratka.

- **755 Krouna**, every 480, 2 buses, window 14:10-16:10
  - Hlinsko, nádraží → Krouna, kampelička: ok; slots 14:20, real 14:20 15:28; exact / within 3 / all 2 / 2 / 5; 50 min; typed 245 319
  - Krouna, kampelička → Hlinsko, nádraží: ok; slots 14:10 15:35, real 14:10 15:35; exact / within 3 / all 2 / 2 / 4; 44 min; typed 309 394
- **755 Svratouch**, every 480, 1 bus, window 16:00-19:30
  - Hlinsko, nádraží → Svratouch, horní: ok; slots 16:20, real 16:20; exact / within 3 / all 1 / 1 / 6; 35 min; typed 439
  - Svratouch, horní → Hlinsko, nádraží: ok; slots 17:10, real 17:10; exact / within 3 / all 1 / 1 / 5; 36 min; typed 9
  - Hlinsko, nádraží → Svratouch, horní: ok; slots 18:10, real 18:10; exact / within 3 / all 1 / 1 / 4; 30 min; typed 69
  - Svratouch, horní → Hlinsko, nádraží: ok; slots 19:20, real 19:20; exact / within 3 / all 1 / 1 / 4; 34 min; typed 139
- **755 Dědová**, every 480, 1 bus, window 14:30-17:30
  - Hlinsko, nádraží → Dědová: ok; slots 14:45, real 14:45 17:10; exact / within 3 / all 1 / 1 / 4; 30 min; typed 344
  - Dědová → Hlinsko, nádraží: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 2; 20 min; typed 374
  - Hlinsko, nádraží → Svratka, autobusová stanice: FEWER; slots 17:10, real 15:28 16:20 17:10; exact / within 3 / all 2 / 2 / 12; 41 min; typed 9
  - Svratka, autobusová stanice → Hlinsko, nádraží: FEWER; slots no slot, real 15:52 17:17; exact / within 3 / all 1 / 1 / 11; 28 min; typed 219

### 758 Hlinsko-Studnice-Vojnův Městec-Krucemburk

Hlinsko → Krucemburk 12:10, 14:35, 16:22, 18:22; Krucemburk → Hlinsko 12:35, 15:18, 17:15. Every 120 at :22 / :15 left the 14:35 13 minutes off (EMPTY in the automatic window). Exact every 480 with three rounds of one bus; the 18:22 and the Studnice trip (14:15 / 14:23) are off the pattern. Path check: the 12:10 and 14:35 go by Hlinsko, škola Smetanova and pošta (on 702, 754 and 777).

- **758**, every 480, 1 bus, window 12:00-17:30
  - Hlinsko, nádraží → Krucemburk, náměstí Jana Zrzavého: ok; slots 12:10 14:35 16:22, real 12:10 14:35 16:22; exact / within 3 / all 3 / 3 / 5; 24 min; typed 189 334 441
  - Krucemburk, náměstí Jana Zrzavého → Hlinsko, nádraží: ok; slots 12:35 15:18 17:15, real 12:35 15:18 17:15; exact / within 3 / all 3 / 3 / 5; 25 min; typed 14 214 377

### 777 Skuteč-Hlinsko

Hlinsko → Skuteč 12:40, 15:00, 17:20, 18:35; Skuteč → Hlinsko 13:05, 15:45, 18:03 (and 14:18 / 14:40 to Pokřikov and back). 12:40 / 13:05 turns in no time at Skuteč. Exact every 480 with the 15:00 / 15:45 and 17:20 / 18:03 rounds, by Pokřikov, 1 bus. The 12:40, 13:05, 18:35 and the Pokřikov trips are off the pattern; the 18:03 skips Pokřikov. Passing check ONE WAY at Žďárec, prodejna: these trips.

- **777**, every 480, 1 bus, window 14:30-18:30
  - Hlinsko, nádraží → Skuteč, náměstí: ok; slots 15:00 17:20, real 15:00 17:20; exact / within 3 / all 2 / 2 / 7; 30 min; typed 19 359
  - Skuteč, náměstí → Hlinsko, nádraží: ok; slots 15:45 18:03, real 15:45 18:03; exact / within 3 / all 2 / 2 / 7; 33 min; typed 62 404

### 778 Vítanov-Hlinsko-Mrákotín-Skuteč

Hlinsko → Skuteč 12:25, 13:45, 14:33, 16:35, 18:15; Skuteč → Hlinsko 12:03, 13:03, 14:28, 15:50, 17:12; gaps 48 to 122 minutes. Exact every 480 with five slots each way, 2 buses. The 12:25, 14:33 and 18:15 also call at Skuteč, gymnázium; the 12:03, 15:50 and 17:12 skip Prosetín, Malinné (both said on the card). Hlinsko – Vítanov and back (13:45 / 14:10): every stop is on 754 + 750, so it is listed, not a line (Step 8).

- **778**, every 480, 2 buses, window 12:00-18:30
  - Hlinsko, nádraží → Skuteč, náměstí: ok; slots 12:25 13:45 14:33 16:35 18:15, real 12:25 13:45 14:33 16:35 18:15; exact / within 3 / all 5 / 5 / 8; 33 min; typed 74 204 284 332 454
  - Skuteč, náměstí → Hlinsko, nádraží: ok; slots 12:03 13:03 14:28 15:50 17:12, real 12:03 13:03 14:28 15:50 17:12; exact / within 3 / all 5 / 5 / 7; 36 min; typed 11 182 242 327 409

### 832 Polička-Borová-Krouna-Hlinsko

Into Polička the stop list ends at Polička, železniční stanice (terminus alias). Hlinsko → Polička 13:10, 15:10, 18:10 (and 11:10), Polička → Hlinsko 12:50, 14:08, 16:13; short trips Hlinsko – Borová 14:20, 16:10, 15:20. Every 120 at :10 had no exact trip at Polička (14:08, 16:13): exact every 480 with the two rounds of one bus. The rest off the pattern. In Polička the buses set down at the railway station and leave from the bus station (terminus alias). Passing check ONE WAY at Krouna: these trips.

- **832**, every 480, 1 bus, window 15:30-17:30
  - Hlinsko, nádraží → Polička, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 6; 52 min; typed 249 369
  - Polička, autobusová stanice → Hlinsko, nádraží: ok; slots 16:13, real 16:13; exact / within 3 / all 2 / 2 / 6; 43 min; typed 307 432

### 831 Polička-Borová-Proseč-Zderaz-Skuteč

Polička :05 hourly 14:05-17:05 (and 12:05, 18:05 to Proseč, 19:05), Žďárec :53 hourly 12:53-16:53: every 60, all exact, 3 buses. The Proseč – Miřetín – Skuteč shuttle by another road (Proseč 13:40, 15:05, 16:45, Skuteč 14:20, 16:10, 17:10): exact every 480, 1 bus. Into Polička the stop list ends at Polička, železniční stanice, where the real buses set down (terminus alias); the line leaves from the bus station. Step 4 FEWER on the shuttle legs: the other departures between Proseč and Skuteč are the hourly through trips. Passing check ONE WAY at Polička, autobusová stanice: the five trips from Žďárec end at the railway station, which the check reads under the alias, so they show as off the pattern; they are the line's own trips.

- **831**, every 60, 3 buses, window 15:30-17:30
  - Polička, autobusová stanice → Skuteč, Žďárec u Skutče, železniční stanice: ok; slots 16:05 17:05, real 16:05 17:05; exact / within 3 / all 8 / 8 / 8; 61 min; typed 4
  - Skuteč, Žďárec u Skutče, železniční stanice → Polička, autobusová stanice: ok; slots 15:53 16:53, real 15:53 16:53; exact / within 3 / all 6 / 6 / 9; 59 min; typed 52
- **831 Miřetín**, every 480, 1 bus, window 13:30-17:30
  - Proseč, náměstí → Skuteč, náměstí: FEWER; slots 13:40 15:05 16:45, real 13:40 14:40 15:05 15:40 16:40 16:45; exact / within 3 / all 3 / 3 / 20; 21 min; typed 279 364 464
  - Skuteč, náměstí → Proseč, náměstí: FEWER; slots 14:20 16:10 17:10, real 14:00 14:20 15:05 16:00 16:10 17:00 17:10; exact / within 3 / all 3 / 3 / 20; 21 min; typed 9 319 429

### 238 Skuteč-Prosetín-Mrákotín-Skuteč

A loop from Skuteč by Žďárec, Malinné, Mrákotín and Prosetín, 22 minutes: 7:36, 13:46, 15:46. Every 120 at :46, exact twice, 1 bus. The loop runs out and back through gymnázium and Vítězslava Nováka, so those are twice in it; Skuteč, náměstí is its start and end.

- **238**, every 120, 1 bus, window 15:30-17:30
  - Skuteč, náměstí → Skuteč, náměstí: ok; slots 15:46, real 15:46; exact / within 3 / all 2 / 2 / 3; 22 min; typed 45

### 770 Skuteč-Krouna-Pustá Kamenice-Krouna,Čachnov

Skuteč, KB → Čachnov 13:08, Skuteč, náměstí → Čachnov 14:53 (through KB 14:54), Čachnov → Skuteč, náměstí 13:45 (by Lešany), 15:27; Krouna → Skuteč 12:45, 16:30, Skuteč, KB → Krouna 17:30, 18:15. One bus does the Čachnov trips: one circuit every 480 with the two rounds, each trip by its own road and from its own stop, so Skuteč, náměstí keeps its 14:53. After the 15:27 everyone gets off at the square and the bus runs empty to KB. The Krouna-only trips are off the pattern, stops on the line.

- **770**, every 480, 1 bus, window 13:00-16:00
  - Skuteč, KB → Krouna, Čachnov, železniční stanice: ok; slots 13:08, real 13:08 14:54; exact / within 3 / all 1 / 1 / 3; 31 min; typed 247
  - Krouna, Čachnov, železniční stanice → Skuteč, náměstí: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 1; 31 min; typed 284
  - Skuteč, náměstí → Krouna, Čachnov, železniční stanice: ok; slots 14:53, real 14:53; exact / within 3 / all 1 / 1 / 1; 29 min; typed 352
  - Krouna, Čachnov, železniční stanice → Skuteč, náměstí: ok; slots 15:27, real 15:27; exact / within 3 / all 1 / 1 / 2; 23 min; typed 386

### 771 Miřetice-Skuteč

Skuteč 12:48, 14:28, Miřetice 13:20, 15:01, one bus: exact every 480, two rounds.

- **771**, every 480, 1 bus, window 13:20-15:20
  - Skuteč, náměstí → Miřetice, autobusová stanice: ok; slots 14:28, real 14:28; exact / within 3 / all 2 / 2 / 5; 26 min; typed 227 327
  - Miřetice, autobusová stanice → Skuteč, náměstí: ok; slots 13:20 15:01, real 13:20 15:01; exact / within 3 / all 2 / 2 / 4; 26 min; typed 259 360

### 774 Luže-Hluboká-Perálec-Hněvětice-Skuteč

Afternoon: Skuteč, KB 13:25 → Hluboká, Střítež, 14:01 back; 15:15 → Luže, kostel; 16:55 Luže, kostel → Skuteč through Střemošice; 16:50 Skuteč → Luže, autobusová stanice. The first four fit one bus: one circuit every 480, all exact; the 16:50 is off the pattern.

- **774**, every 480, 1 bus, window 13:00-17:30
  - Skuteč, KB → Hluboká, Střítež: ok; slots 13:25, real 13:25; exact / within 3 / all 1 / 1 / 1; 34 min; typed 264
  - Hluboká, Střítež → Skuteč, KB: ok; slots 14:01, real 14:01; exact / within 3 / all 1 / 1 / 1; 21 min; typed 300
  - Skuteč, KB → Luže, kostel: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 1; 45 min; typed 374
  - Luže, kostel → Skuteč, KB: ok; slots 16:55, real 16:55; exact / within 3 / all 1 / 1 / 1; 32 min; typed 474

### 780 Skuteč-Chrast-Chrudim

Chrudim → Skuteč :08 every hour: by Chacholice 12:08, 14:08, 15:08, 17:08, by Nová Ves 13:08, 16:10 (to KB). Skuteč → Chrudim 13:20 (by Chacholice and Bítovany), 14:14 (Nová Ves), 15:10 (Bítovany the other way round), 17:05, 18:16 (Nová Ves). Chrudim → Chrast by Slatiňany 13:55, 15:38, back 14:55 (through Bítovany) and 16:28; Chrudim → Bítovany 12:38. No repeating minute from Skuteč, and two roads: three lines every 480, all exact: 780 (four rounds by Chacholice, 2 buses; the back leg by the road of the 15:10, with Bítovany, MŠ), 780 Nová Ves (13:08 / 14:14, 1 bus), 780 Slatiňany (two short rounds, 1 bus). Path check: the 13:20 takes Bítovany, kostel and Zaječice, zdravotní středisko (on 702 and 780 Slatiňany), the 18:16 the Nová Ves road (on 780 Nová Ves). Step 4 FEWER on 780 Slatiňany Chrast → Chrudim: the other departures are the Skuteč trips passing Chrast.

- **780**, every 480, 2 buses, window 12:00-18:30
  - Chrudim, autobusová stanice → Skuteč, náměstí: ok; slots 12:08 14:08 15:08 17:08, real 12:08 14:08 15:08 17:08; exact / within 3 / all 5 / 5 / 6; 53 min; typed 7 187 307 367
  - Skuteč, náměstí → Chrudim, autobusová stanice: ok; slots 13:20 15:10 17:05 18:16, real 13:20 15:10 17:05 18:16; exact / within 3 / all 4 / 4 / 7; 63 min; typed 4 75 259 369
- **780 Nová Ves**, every 480, 1 bus, window 13:50-15:50
  - Chrudim, autobusová stanice → Skuteč, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 37 min; typed 247
  - Skuteč, náměstí → Chrudim, autobusová stanice: ok; slots 14:14, real 14:14; exact / within 3 / all 1 / 1 / 1; 39 min; typed 313
- **780 Slatiňany**, every 480, 1 bus, window 13:50-15:50
  - Chrudim, autobusová stanice → Chrast, náměstí: ok; slots 13:55, real 13:55 14:08; exact / within 3 / all 1 / 1 / 7; 22 min; typed 294
  - Chrast, náměstí → Chrudim, autobusová stanice: FEWER; slots 14:55, real 14:29 14:55 15:36; exact / within 3 / all 1 / 1 / 8; 32 min; typed 354
  - Chrudim, autobusová stanice → Chrast, náměstí: ok; slots 15:38, real 15:08 15:38; exact / within 3 / all 1 / 1 / 8; 22 min; typed 397
  - Chrast, náměstí → Chrudim, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 6; 25 min; typed 447

### 781 Chrast-Miřetice

Chrast → Miřetice 12:35, 13:38, 14:38, 15:40, 16:40, Miřetice → Chrast 13:04, 14:06, 15:07, 16:06, one bus. Hourly :38 / :06 read EMPTY in the automatic window (no 17:06: at Miřetice five arrive and four leave). Exact every 480 with four rounds; the 16:40 is off the pattern. Said on the card: the 13:04 goes by Na Perku and Smrček instead of Dubová – Havlovice – Louka – Hlína, the 12:35 starts by Osady Ležáků, the 13:38 skips Smrček.

- **781**, every 480, 1 bus, window 12:30-16:30
  - Chrast, náměstí → Miřetice, autobusová stanice: ok; slots 12:35 13:38 14:38 15:40, real 12:35 13:38 14:38 15:40; exact / within 3 / all 4 / 5 / 8; 23 min; typed 214 277 337 399
  - Miřetice, autobusová stanice → Chrast, náměstí: ok; slots 13:04 14:06 15:07 16:06, real 13:04 14:06 15:07 16:06; exact / within 3 / all 4 / 5 / 7; 18 min; typed 243 305 366 425

### 782 Chrast-Chroustovice-Uhersko

Chrast → Uhersko 14:08, 16:15, Uhersko → Chrast 15:15, 17:13; Chrast → Chroustovice 12:40, 19:02, back 13:22; Chrast → Rosice, Bor 15:21, back 15:36. 650608 (CAR - TOUR, Pardubicko) arrives at Chrast 14:05, 16:11, 19:02 and 782 leaves 14:08, 16:15, 19:02: the Uhersko trips (and their returns 15:15, 17:13) are the buses of 608, drawn as 608 + 782 on the Pardubicko sheet. The 782 line here keeps the trips that do not come from 608: Chrast 12:40 to Chroustovice and 13:22 back, 15:21 to Rosice, Bor and 15:36 back; one circuit every 480, 1 bus. Every stop of the Uhersko trips is on 782, 651 or 703 here. Step 4 FEWER on Rosice, Bor → Chrast: the other departures there are the 608 + 782 trips from Uhersko.

- **782**, every 480, 1 bus, window 15:30-17:30
  - Chrast, náměstí → Chroustovice, náměstí: ok; slots no slot, real 16:15; exact / within 3 / all 1 / 1 / 7; 23 min; typed 219
  - Chroustovice, náměstí → Chrast, náměstí: ok; slots no slot, real 17:20; exact / within 3 / all 1 / 1 / 7; 21 min; typed 261
  - Chrast, náměstí → Rosice, Bor u Chroustovic: ok; slots no slot, real 16:15; exact / within 3 / all 1 / 1 / 8; 11 min; typed 380
  - Rosice, Bor u Chroustovic → Chrast, náměstí: FEWER; slots 15:36, real 15:35 15:36 17:28; exact / within 3 / all 1 / 2 / 8; 14 min; typed 395

### 783 Chrast-Hrochův Týnec-Chrast

Five trips a day. Afternoon: Hrochův Týnec 12:57 → Bořice, Podbor, 13:02 back; 13:20 → Chrast; 14:45 a loop Chrast → Rosice → Hrochův Týnec → Honbice → Chrast. Bořice, Podbor and the loop villages are served only here. One circuit every 480 with the real trips of the bus; everyone gets off at Chrast, náměstí after the loop and the bus runs empty to Hrochův Týnec; 1 bus.

- **783**, every 480, 1 bus, window 13:00-15:00
  - Hrochův Týnec, náměstí → Bořice, Podbor: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 4 min; typed 236
  - Bořice, Podbor → Hrochův Týnec, náměstí: ok; slots 13:02, real 13:02; exact / within 3 / all 1 / 1 / 1; 4 min; typed 241
  - Hrochův Týnec, náměstí → Chrast, náměstí: ok; slots 13:20, real 13:20; exact / within 3 / all 1 / 1 / 3; 22 min; typed 259
  - Chrast, náměstí → Chrast, náměstí: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 2 / 2; 40 min; typed 344
  - Chrast, náměstí → Hrochův Týnec, náměstí: not timed

### 785 Chrast-Luže-Střemošice

Chrast, železniční stanice → Luže 13:35, 14:30, 15:39, 16:35, 17:39, 18:32; Luže → Chrast 14:04 (to the square), 15:00, 16:01, 17:51. Hourly at :35 / :00 read EMPTY, every 120 at :32 / :38 had no exact trip. Exact every 480 with four rounds of one bus; the 17:39 and 18:32 and the short trips in Chrast are off the pattern. Branch check: the 14:04 ends at Chrast, náměstí and is read there. Passing check ONE WAY at the station: those trips.

- **785**, every 480, 1 bus, window 13:00-18:30
  - Chrast, železniční stanice → Luže, autobusová stanice: ok; slots 13:35 14:30 15:39 16:35, real 13:35 14:30 15:39 16:35 17:39; exact / within 3 / all 4 / 4 / 10; 20 min; typed 274 329 398 454
  - Luže, autobusová stanice → Chrast, železniční stanice: ok; slots 14:04 15:00 16:01 17:51, real 14:04 15:00 16:01 17:51; exact / within 3 / all 4 / 4 / 9; 24 min; typed 50 303 359 420

### 651 Dašice-Uhersko-Chroustovice-Jenišovice-Luže-Skuteč

No two trips alike: Uhersko 13:13 → Skuteč, Skuteč 14:05 → Dašice, Dašice 15:30 → Uhersko by Moravany and Slepotice (only there), Uhersko 16:13 → Luže, Luže 18:02 → Skuteč, Skuteč 18:17 → Uhersko; and Skuteč 12:13 → Dašice, Dašice 14:05 → Skuteč, Skuteč 16:05 → Chroustovice, 17:18 back. 650652 (Pardubicko, the same operator) leaves Dašice at 15:08, a minute after the 651 from Skuteč arrives, and is back at 15:29 for the 651 at 15:30; its 13:40 trip is back at 14:01 for the 651 at 14:05. The first chain fits one bus and holds the 650652 trip in its wait at Dašice: one circuit every 480, all exact, 1 bus. Step 4 FEWER on Luže → Skuteč: the other departures are the trips of the second chain.

- **651 + 650652**, every 480, 1 bus, window 13:00-19:00
  - Uhersko, železniční stanice → Skuteč, náměstí: ok; slots 13:13, real 13:13; exact / within 3 / all 1 / 1 / 1; 45 min; typed 252
  - Skuteč, náměstí → Dašice, náměstí: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 2; 62 min; typed 304
  - Dašice, náměstí → Pardubice, Hostovice: ok; slots 15:08, real 13:40 15:08; exact / within 3 / all 1 / 1 / 2; 13 min; typed 367
  - Pardubice, Hostovice → Dašice, náměstí: ok; slots 15:21, real 13:53 15:21; exact / within 3 / all 1 / 1 / 2; 8 min; typed 380
  - Dašice, náměstí → Uhersko, železniční stanice: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 1; 36 min; typed 389
  - Uhersko, železniční stanice → Luže, autobusová stanice: ok; slots 16:13, real 13:13 16:13; exact / within 3 / all 1 / 1 / 3; 30 min; typed 432
  - Luže, autobusová stanice → Skuteč, náměstí: FEWER; slots 18:02, real 13:44 14:44 17:35 18:02; exact / within 3 / all 1 / 1 / 6; 13 min; typed 61
  - Skuteč, náměstí → Uhersko, železniční stanice: ok; slots 18:17, real 18:17; exact / within 3 / all 1 / 1 / 2; 36 min; typed 76

### 652 Dašice-Kostěnice-Pardubice,Hostovice

Licence 650652 of the Pardubicko sheet (scope partner, at the coordinator's request and by the pairs at Dašice): on the line of 651 (651 + 650652), with Kostěnice, obecní úřad and železniční stanice. Its 13:40 trip is off the pattern: it belongs to the other 651 bus. 650653 (Pardubice – Úhřetická Lhota – Dašice, UMBRELLA) has two morning trips only and no afternoon service; its Kostěnice stops are on 651 + 650652 and it is not taken in.


### 703 Vysoké Mýto-Chroustovice-Hrochův Týnec-Chrudim

Detour timetable (valid 13 Dec 2026 - 30 Jun 2027): trips go through Vysoké Mýto, železniční stanice and Vraclav instead of Zámrsk, Nová Ves, plus a Zámrsk shuttle at 6:00. Chrudim sends six buses (12:36, 13:36, 14:40, 15:36, 16:36, 17:36) and Vysoké Mýto four back (12:27, 13:27, 14:24, 16:35; none at 15:27, 17:27). Outstation line: timed both ways at the inbound rate, four rounds every 480, each trip by its own road (13:36 by Dolní Bezděkov, Blížňovice and Čankovice, bytovky; 14:40 by Blansko, Poděčely and Mentour; 15:36 and 17:36 by the Čankovice turn, the 17:36 without Dolní Bezděkov; back 14:24 by Mentour and Poděčely, the others by Ostrov). The Chrudim departures typed are those that follow a Vysoké Mýto arrival; the 12:36 and 16:36 are off the pattern (no plates). All exact, 3 buses. The 14:50 to Hrochův Týnec and the 16:05 from there are off the pattern.

- **703**, every 480, 3 buses, window 12:00-18:00
  - Vysoké Mýto, autobusové nádraží → Chrudim, autobusová stanice: ok; slots 12:27, real 12:27; exact / within 3 / all 1 / 1 / 1; 59 min; typed 206
  - Chrudim, autobusová stanice → Vysoké Mýto, autobusové nádraží: ok; slots 13:36, real 12:36 13:36; exact / within 3 / all 1 / 2 / 3; 62 min; typed 275
  - Vysoké Mýto, autobusové nádraží → Chrudim, autobusová stanice: ok; slots 16:35, real 16:35; exact / within 3 / all 1 / 1 / 3; 53 min; typed 454
  - Chrudim, autobusová stanice → Vysoké Mýto, autobusové nádraží: ok; slots 17:36, real 16:36 17:36; exact / within 3 / all 1 / 1 / 4; 54 min; typed 35
  - Vysoké Mýto, autobusové nádraží → Chrudim, autobusová stanice: ok; slots 13:27, real 13:27; exact / within 3 / all 1 / 2 / 2; 61 min; typed 266
  - Chrudim, autobusová stanice → Vysoké Mýto, autobusové nádraží: ok; slots 14:40, real 14:40; exact / within 3 / all 2 / 2 / 2; 70 min; typed 339
  - Vysoké Mýto, autobusové nádraží → Chrudim, autobusová stanice: ok; slots 14:24, real 14:24; exact / within 3 / all 1 / 2 / 2; 62 min; typed 323
  - Chrudim, autobusová stanice → Vysoké Mýto, autobusové nádraží: ok; slots 15:36, real 15:36; exact / within 3 / all 1 / 1 / 1; 56 min; typed 395

## Audits

`audit-step4.md`, `audit-branch.txt`, `audit-path.txt`, `audit-passing.txt` (run by `scripts/run.py --audits`). Every flag is explained under its line above.

```
======== chrudimsko 2 legs read at a midpoint
[ok] 702: autobusová stanice -> Srní (core_to Hlinsko, nádraží)
      afternoon trips {'term': 3, 'path': 1}; window slots [('13:21', 'term', 'Hlinsko, Srní'), ('14:21', 'path', 'Hlinsko, nádraží'), ('15:21', 'term', 'Hlinsko, Srní'), ('16:35', 'term', 'Hlinsko, Srní')]
[ok] 785: autobusová stanice -> železniční stanice (core_to Chrast, náměstí)
      afternoon trips {'path': 1, 'term': 3}; window slots [('14:04', 'path', 'Chrast, náměstí'), ('15:00', 'term', 'Chrast, železniční stanice'), ('16:01', 'term', 'Chrast, železniční stanice'), ('17:51', 'term', 'Chrast, železniční stanice')]
======== chrudimsko 10 slots whose trip leaves the modelled path
  702: nádraží -> autobusová stanice slot 14:20 = trip nádraží -> autobusová stanice; off-path stops: Tisovec, Dřeveš, Smrček
  702: nádraží -> autobusová stanice slot 16:31 = trip nádraží -> autobusová stanice; off-path stops: Tisovec, Dřeveš
  713 + 712: autobusová stanice -> náměstí slot 11:46 = trip autobusová stanice -> náměstí; off-path stops: Vrcha, Sobětuchy, Na paloučku, rybník
  714: autobusová stanice -> autobusová stanice slot 16:35 = trip autobusová stanice -> autobusová stanice; off-path stops: hlavní silnice, dolní, horní, Práchovna, Morašice, Chotěnice, náves, Chotěnice, hájovna
  714: autobusová stanice -> autobusová stanice slot 14:16 = trip autobusová stanice -> autobusová stanice; off-path stops: hájovna, závod
  758: nádraží -> náměstí Jana Zrzavého slot 12:10 = trip nádraží -> náměstí Jana Zrzavého; off-path stops: škola Smetanova, pošta
  758: nádraží -> náměstí Jana Zrzavého slot 14:35 = trip nádraží -> náměstí Jana Zrzavého; off-path stops: škola Smetanova, pošta
  780: náměstí -> autobusová stanice slot 13:20 = trip náměstí -> autobusová stanice; off-path stops: kostel, zdravotní středisko
  780: náměstí -> autobusová stanice slot 18:16 = trip náměstí -> autobusová stanice; off-path stops: Bílý Kopeček, Přibylov, Nová Ves, odbočka, Podlažice, odbočka Luže
  781: autobusová stanice -> náměstí slot 13:04 = trip autobusová stanice -> náměstí; off-path stops: Na Perku, Smrček
total 10
[ONE WAY] 702 (702, 702 Lukavička): 2 each way, 5 one way at Hlinsko, nádraží; off the pattern there:
[ONE WAY] 604 (604 + 606, 606 + 604, 606 + 604 Běstvina): 2 each way, 3 one way at Třibřichy, hostinec; off the pattern there:
[ONE WAY] 713 (713 + 712, 713 + 712 + 714 + 715, 713 + 720): 2 each way, 3 one way at Stolany, rybník; off the pattern there:
[ONE WAY] 777 (777): 2 each way, 3 one way at Skuteč, Žďárec u Skutče, prodejna; off the pattern there:
[ONE WAY] 785 (785): 2 each way, 3 one way at Chrast, železniční stanice; off the pattern there:
[ONE WAY] 832 (832): 2 each way, 3 one way at Krouna, pod křižovatkou; off the pattern there:
[ONE WAY] 606 (604 + 606, 606, 606 + 604, 606 + 604 Běstvina, 606 Heřmanův Městec): 1 each way, 3 one way at Heřmanův Městec, nádraží; off the pattern there:
[ONE WAY] 750 (750, 750 Chrudim, 754 + 750): 1 each way, 3 one way at Vysočina, Rváčov; off the pattern there:
[ONE WAY] 831 (831, 831 Miřetín): 0 each way, 5 one way at Polička, autobusová stanice; off the pattern there:
[ONE WAY] 712 (713 + 712, 713 + 712 + 714 + 715): 0 each way, 3 one way at Ronov nad Doubravou, náměstí; off the pattern there:
```

## Found in the data

- 700703 (703) has a detour version valid 13 Dec 2026 - 30 Jun 2027 beside the regular one; the version rule takes the detour. Against the regular version the trips run through Vysoké Mýto, železniční stanice and Vraclav instead of Zámrsk, Nová Ves, and two Zámrsk shuttles (6:00, 6:06) are added.
- Line 606 is two licences (650606 UMBRELLA, 620606 ARRIVA) whose trip numbers 1, 2, 4, 6 repeat; trips are named by licence and number.
- 132 trips list a stop twice in a row (arrival and departure rows of a turning stop); kept once by `scripts/02_timetable.py`. No trip is out of tariff order.
- The town lines write their stops without the town; every stop gets "Chrudim, " in front.

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Plates: there is no vehicle source yet. The pairs to check first: 832 / 831 at Polička, 606 / 604 at Heřmanův Městec, 650608 / 782 at Chrast, 707 / 715 at Seč.
- Guaranteed connections and timed hubs; stands.
- The sheet page: 04_roster and 06_render were not run.

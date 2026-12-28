# Method check, Litoměřicko, 22 – 23 Dec 2026

Timetable: CIS JŘ bus export of 22 Dec 2026, design day Tue 12 Jan 2027. All 46 lines of `scope.json` are read but 650 (552650 + 553650), which is typed whole on Kladensko; the trip counts equal the scope. Added: 100423, PID line 423 Praha, Prosek – Mšené-lázně (one trip each way on school days), which stood in no scope and on no page. The lines are set in `authoring/set_lines.py`, the general part in `authoring/set_config.py`.

## 1. Totals

50 Simutrans lines, 107 timed rows, 120 typed departures (Offset + Also at), 71 buses, 6 every-480 lines (MHD Litoměřice A Timo, 620, 662, 666, 706, 423), two rows at most on any of them. There was no draft. The real trips of 11:30 – 20:30, chained at the same stop or within one town, need 72 buses (every line but 650 and 423).

## 2. Choices

- **Versions:** 552682, 552683 and 552686 have two on the design day: the regular one (inner zips 1204, 6369, 7737, to 11 Dec 2027) is typed, the diversion (7371, 3483, 33, to 28 Feb 2027) is not. They differ in one stop towards the centre of Roudnice: Dobrovského instead of Bezděkov škola on 682 and 683, no stop on 686; every other stop has the same minute (compared stop by stop). 552620, 552650 and 553650 carry the diversion mark for the whole year and have no regular version beside them. 552620 of this year goes to Hlinná by Mentaurov and Lbín; the version of 14 Dec 2025 went straight.
- **097** is the bus part of U6, all year. JR2027: trains Radejčín – Teplice leave at 12:32, 14:32, 16:32, 18:32 and arrive at 13:22, 15:22, 17:22, 19:22; the bus arrives at :28 and leaves at :27.
- **Form:** an interval where a line has 4 or more real trips a direction 12:00 – 20:00; else the real departures every 480. The network is a clock-face one, so an interval of 60 or 120 with the real minutes was kept where 80 or 90 would be nearer in number and needs as many buses (626 and 629 with 5 out and 4 back, 632, 652, 681, MHD Lovosice with 6 and 5, MHD Roudnice with 5 and 6). Not the plainest interval: 628 every 80 (the real buses leave 60 to 75 minutes apart; 120 has four departures as really, but the 14:24, 15:34 and 16:34 are then 25 to 45 minutes off), B and D every 45.
- **Three trips or fewer, on an interval all the same:** 622 (every 240 is exact), 625 and 633 (three out, four back, two-hourly), 663 Dobkovičky (four out by Sutom, three back), 680 (2 + 4 short trips in four pieces; one line of two rows every 120 instead of three every 480), 631 with the short 636 (the real 120 minutes apart), 385 (four back in the afternoon, the ways to Praha in the morning).
- **Two roads in turn:** 660 (by Skršín, by Bělušice) and 685 (by Kostelec, by Břežany) are one circuit of four rows every 120, because the bus that comes by one road goes back by the other: 3 buses instead of 4 as two lines each. 660 follows the real 12:05, 13:05, 12:26 and 17:29, which also stop at Sulejovice, Čížkovice and Jenčice and take no longer than the straight ones. 623 (by Myštice, by Těchobuzice) is two lines of two rows: 2 buses either way. 637 goes out by Radovesice and by Slatina in turn (the real 14:33 and 17:43, and 15:33) and comes back by Rochov, Doksany and Hrdly and by Brňany in turn (the real 14:46, and 13:38 and 16:58), one line of four rows every 240 with 1 bus. 682 every hour, every second one to Dubá: two lines of 2 buses; one circuit of four rows needs 4 too, 682 every 60 with an every-480 Dubá line 5.
- **Switching pairs** (everyone changes): 624 + 629 (Litoměřice :08 / :11 and :44 / :47): 2 buses instead of 3, four rows. 636 + 631 (Liběšice 14:00 / 14:03 and 16:00 / 16:03): 1 bus instead of 2, four rows and an empty run Lovečkovice – Úštěk. Tried and left apart: 625 + 633 at Hněvice (4 buses either way), 625 + 634 (3 either way), 625 + 634 + 633 (4 instead of 5, but six rows), 662 + 666 (eight rows).
- **Run-ons:** `through-links.tsv`. 652, the through line 652 + 689 + 687 and 689 need 1 bus each. Without the through line: 652 every 60 (1 bus) and 689 every 120 (1 bus), one bus fewer, but no through ride Lovosice – Roudnice and none of the extra trips of 687 (Mšené 13:23, Roudnice 14:18).
- **Turns under 2 minutes, as in the timetable:** 621 at Velké Žernoseky (:28 / :29), 629 at Kamýk (:27 / :28), 636 at Polepy (13:46 / 13:47), 639 at Hněvice (:41 / :42), 685 at Libochovice (:27 / :28), 706 at Semeč (14:33 / 14:34). Real turns of 0 minutes were not copied: 662 at Medvědice 12:57, 663 at Dobkovičky 13:06, 628 at Libochovany 13:48.
- **Stop lists joined from two or more real trips:** MHD Lovosice (závod 2 of 14:09), MHD Štětí :42 (Stračí of 13:42 – 13:51 – 13:58 and the end of the 15:42), 623 (Staňkovice, mlýn, on call), 637 back by Rochov (Slatina of the 8:29, Rochov of the 6:40; the row by Brňany is the 16:58), 652 (Průmyslová of 14:33 and 12:55), 661 back (Dřemčice of 14:44, the rest of 13:44), 680 (its four pieces), 683 out (Předonín of 13:31 in the road of 15:36), 689 back (16:28 to Libochovice and 15:34 on). Every neighbouring pair of stops on every row is run by a real bus in that direction, and no running time is below the sum of the shortest real ones.
- **On call** (`registers/ULK/2026-12-22/ondemand.tsv`): 630 is on call all afternoon; Lukov has no other bus, so it has a line, every 240. Sutom, Dobrčice, Staňkovice mlýn, Kocourov (back), Evaň Horka (back), Prosmyky (back) lie on the road or a minute or two from it. Lomy and Strachaly are a detour of 4 minutes on 633; towards Úštěk the 14:48 and the 16:48 serve them without a call, towards Hněvice only on call: every bus goes there both ways, which keeps the real minutes.

## 3. Spacing over the border and on rings, by hand

- **Litoměřice – Terezín:** from Litoměřice 661 :02, 413 :15 (Mělnicko), 623 :43, 650 :54 (Kladensko), 683 :34 and 637 every second hour :33. 637 and 683 leave a minute apart every two hours, as the real ones do (13:31 / 13:33, 15:33 / 15:36). To Litoměřice: 650 :05, 623 :12, 683 :22, 637 every second hour :29, 413 :46, 661 :51.
- **Litoměřice – Lovosice:** 661 :02 by Terezín, 651 :31 by Mlékojedy; back 651 :09, 661 :21. On the real minutes.
- **Litoměřice, Pokratice:** B is there at 16 and D at 12 minutes after the bus station, D leaves 20 minutes after B, so a passenger to Pokratice has a bus every 16 or 29 minutes; A leaves the bus station at :25 and C at :00.
- **Roudnice, hospital – Podlusky:** 680 :29 (every second hour), 681 :39, 685 :49, 682 :57 from the bus station; 680 first left at :39 with 681 every second hour and was moved by 10 minutes. 467 (built) passes the bus station about :52 towards Mělník, 617 leaves the railway station at :21.
- **Velemín – Lovosice:** from Velemín 663 :37, 097 every second hour :38 (both on the real minutes) and 663 Dobkovičky in the other hours :00; it first left at Dobkovičky :19 and came in at Lovosice a minute before the Milešov bus.
- **Lovosice – Třebenice:** 660, 664 and 665 leave together at :05, 661 half an hour later, as really; they stay.

## 4. Line by line

Real trips leaving 12:00 – 20:00; behind a departure the minutes to the nearest slot of the line in its direction (+ typed later, – typed earlier), nothing = exact. Rings are listed as one direction.

| Line | Simutrans lines | buses | real out / back | typed out / back | real departures out | back |
|---|---|---|---|---|---|---|
| 097 | 097 every 120 | 1 | 4 / 4 | 4 / 4 | 12:03 14:03 16:03 18:03 | 13:27 15:27 17:27 19:27 |
| 385 | 385 every 120 | 2 | 0 / 4 | 4 / 4 | – | 15:00 16:00 (-60) 17:00 18:30 (+30) |
| 423 | 423 every 480 | 1 | 0 / 1 | 1 / 1 | – | 13:30 |
| 620 | 620 every 480 | 1 | 3 / 3 | 3 / 3 | 13:50 15:15 17:25 | 14:11 (+9) 15:46 17:49 (+11) |
| 621 | 621 every 60 | 1 | 8 / 8 | 8 / 8 | 12:29 13:29 14:29 15:29 16:29 17:29 18:29 19:34 (-5) | 12:06 (+5) 13:04 14:04 15:04 16:04 17:04 18:11 19:09 (-5) |
| 622 | 622 every 240 | 1 | 2 / 2 | 2 / 2 | 12:06 16:06 | 12:27 16:27 |
| 623 | 623 Myštice every 120; 623 Těchobuzice every 120 | 1; 1 | 8 / 9 | 8 / 8 | 12:57 (+2) 13:59 14:59 15:59 16:59 17:59 18:59 19:59 | 12:03 13:03 14:03 15:03 16:03 17:03 18:03 18:43 19:37 |
| 624 | 624 + 629 every 60 | 2 | 7 / 6 | 8 / 8 | 12:42 (+5) 13:47 14:47 15:47 16:47 17:47 18:47 | 12:29 13:29 14:29 15:29 17:29 19:19 (-30) |
| 625 | 625 every 120 | 2 | 3 / 4 | 4 / 4 | 12:46 (+2) 14:48 16:48 | 12:13 14:13 16:13 18:13 |
| 626 | 626 every 60 | 2 | 5 / 4 | 8 / 8 | 13:10 14:10 15:10 16:10 17:10 | 12:05 14:05 15:05 16:05 |
| 627 | 627 every 120 | 1 | 4 / 3 | 4 / 4 | 12:20 (-52) 13:28 13:48 (-20) 14:38 (+50) | 12:33 (+10) 14:13 (+30) 15:01 (-2) |
| 628 | 628 every 80 | 1 | 4 / 3 | 6 / 6 | 13:09 14:24 (+5) 15:34 (+15) 16:34 (+35) | 13:48 (+2) 15:03 (+7) 15:59 (+39) |
| 629 | 624 + 629 every 60 | 2 | 5 / 4 | 8 / 8 | 13:11 14:11 15:11 16:11 18:11 | 13:28 14:28 15:28 16:28 |
| 630 | 630 every 240 | 1 | 3 / 3 | 2 / 2 | 12:54 (+91) 14:25 16:21 (-116) | 13:02 (+92) 14:32 (+2) 16:28 (-114) |
| 631 | 636 + 631 every 120 | 1 | 2 / 2 | 4 / 4 | 14:03 16:03 | 14:22 16:22 |
| 632 | 632 every 60 | 1 | 8 / 8 | 8 / 8 | 12:16 13:04 14:04 15:04 16:04 17:04 18:04 19:04 | 12:30 13:36 14:30 15:30 16:30 17:30 18:36 19:36 |
| 633 | 633 every 120 | 2 | 3 / 4 | 4 / 4 | 13:10 (-6) 15:06 17:04 | 12:35 (+20) 14:48 16:48 19:48 (-60) |
| 634 | 634 every 120 | 1 | 4 / 4 | 4 / 4 | 13:44 15:44 17:44 18:44 (-60) | 14:11 16:11 18:11 19:11 (-60) |
| 635 | 635 every 60 | 3 | 7 / 8 | 8 / 8 | 12:37 13:37 14:37 16:00 16:37 17:37 19:00 | 12:17 13:17 14:17 15:17 16:17 17:17 18:17 19:43 |
| 636 | 636 every 120; 636 + 631 every 120 | 2; 1 | 5 / 6 | 8 / 8 | 13:01 (-1) 13:25 14:51 15:25 17:00 | 12:21 (-7) 13:47 14:14 15:47 16:14 18:14 |
| 637 | 637 every 240 | 1 | 4 / 3 | 4 / 4 | 13:33 14:33 (-60) 15:33 17:43 (-10) | 13:34 (-52) 14:46 (+1) 16:58 (-12) |
| MHD Štětí | MHD Štětí every 60 | 1 | 10 / 10 | 16 / 16 | 13:42 14:14 14:42 15:14 15:42 16:14 16:42 17:14 17:42 18:42 | 13:51 (+8) 14:34 14:58 15:34 15:58 16:34 16:58 17:34 17:58 18:58 |
| 651 | 651 every 60 | 1 | 7 / 6 | 8 / 8 | 12:15 (-29) 13:31 14:31 15:31 16:31 17:31 19:01 (-30) | 12:58 13:58 14:58 15:58 16:58 17:58 |
| 652 | 652 every 240; 652 + 689 + 687 every 240 | 1; 1 | 6 / 5 | 6 / 6 | 12:31 13:25 14:30 (-5) 16:01 (+30) 16:31 18:31 | 12:55 (+3) 13:56 (+2) 15:21 (-1) 15:58 (-38) 16:58 |
| 660 | 660 every 120 | 3 | 8 / 9 | 8 / 8 | 12:05 13:05 14:02 15:05 16:05 17:05 18:02 19:05 | 12:03 12:26 13:29 14:26 15:29 16:26 17:29 18:29 (-3) 19:26 (+3) |
| 661 | 661 every 60 | 3 | 8 / 7 | 8 / 8 | 12:02 13:02 13:05 (-30) 14:02 15:02 16:02 17:02 18:02 | 13:13 13:44 14:39 (+15) 14:44 15:44 16:44 17:44 |
| 662 | 662 every 480 | 1 | 3 / 2 | 3 / 3 | 12:31 15:06 17:06 | 12:57 (+6) 15:50 |
| 663 | 663 every 60; 663 Dobkovičky every 120 | 1; 1 | 10 / 9 | 12 / 12 | 12:02 12:29 (+3) 13:02 14:02 14:25 15:02 16:02 16:32 17:02 18:32 | 12:28 13:06 (+20) 13:28 14:28 15:28 15:48 (+1) 16:28 17:19 (+7) 19:28 |
| 664 | 664 every 120 | 1 | 5 / 4 | 4 / 4 | 12:35 (+30) 13:57 (-52) 15:05 17:05 19:05 | 13:59 15:59 17:59 19:59 |
| 665 | 665 every 120 | 1 | 4 / 4 | 4 / 4 | 12:15 (-10) 14:05 16:05 18:05 | 13:20 (-15) 15:05 17:05 19:10 |
| 666 | 666 every 480 | 1 | 1 / 1 | 1 / 1 | 13:30 | 14:05 |
| 680 | 680 every 120 | 1 | 2 / 4 | 4 / 4 | 12:25 (-38) 13:57 (-10) | 12:05 (+52) 13:20 (-45) 14:35 15:19 (-18) |
| 681 | 681 every 60 | 1 | 6 / 7 | 8 / 8 | 12:44 (+15) 13:49 (+10) 15:09 (-10) 16:00 17:00 18:00 | 12:11 (+28) 13:18 (+12) 14:28 (+2) 15:33 (+2) 16:33 (+2) 17:33 (+2) 18:33 (+2) |
| 682 | 682 every 120; 682 Dubá every 120 | 2; 2 | 7 / 7 | 8 / 8 | 12:46 13:46 14:46 15:53 16:46 17:11 (-25) 18:00 (-7) | 12:56 12:57 14:08 15:08 16:08 17:08 19:45 (-16) |
| 683 | 683 every 60 | 3 | 7 / 6 | 8 / 8 | 12:31 (+3) 13:31 (+3) 14:31 (+3) 15:36 (-2) 16:36 (-2) 17:36 (-2) 18:36 (-2) | 13:07 (-8) 13:59 15:04 (-5) 15:59 17:31 17:59 |
| 684 | 684 every 60 | 2 | 8 / 9 | 8 / 8 | 12:01 13:01 14:01 15:01 16:01 17:01 18:01 19:01 | 12:12 13:12 14:12 14:42 (-30) 15:12 16:12 17:12 18:12 19:12 |
| 685 | 685 every 120 | 3 | 8 / 10 | 8 / 8 | 12:49 13:15 14:15 15:13 (-13) 15:15 16:15 17:49 18:15 | 12:28 12:35 (+8) 13:33 13:35 (+13) 14:28 15:33 16:28 17:33 19:05 (-5) 19:28 (+5) |
| MHD Roudnice nad Labem | MHD Roudnice nad Labem every 60 | 1 | 5 / 6 | 8 / 8 | 13:13 14:13 15:13 16:13 17:13 | 13:04 13:45 14:45 15:45 16:45 17:56 |
| 687 | 687 every 60; 652 + 689 + 687 every 240 | 3; 1 | 7 / 7 | 10 / 10 | 13:03 (-5) 14:18 14:58 15:06 (-27) 15:58 16:58 17:58 | 13:23 (-1) 13:42 14:42 15:49 16:49 17:49 19:49 |
| 689 | 652 + 689 + 687 every 240; 689 every 120 | 1; 1 | 4 / 6 | 6 / 6 | 12:56 (-1) 14:13 (-3) 15:15 (-29) 16:31 (-6) | 12:18 (+57) 14:54 (-8) 15:30 (+7) 15:37 (-5) 16:28 (+47) 18:23 (+23) |
| 706 | 706 every 480 | 1 | 1 / 1 | 1 / 1 | 14:30 | 14:34 |
| MHD Litoměřice A | MHD Litoměřice A every 60; MHD Litoměřice A Timo every 480 | 1; 1 | 10 / 0 | 12 / 0 | 12:20 13:20 13:55 14:30 15:00 15:35 (+19) 16:00 16:40 (+14) 17:40 (-20) 18:50 (-30) | – |
| MHD Litoměřice B | MHD Litoměřice B every 45 | 1 | 11 / 0 | 11 / 0 | 12:00 13:05 (-20) 13:40 (-10) 14:15 14:45 (+15) 15:20 (-20) 15:55 (-10) 16:30 17:15 18:15 (-15) 19:30 | – |
| MHD Litoměřice C | MHD Litoměřice C every 60 | 1 | 6 / 0 | 8 / 0 | 13:00 14:00 15:00 16:00 17:00 18:00 | – |
| MHD Litoměřice D | MHD Litoměřice D every 45 | 1 | 10 / 0 | 11 / 0 | 12:20 13:35 (+15) 14:10 (-20) 14:45 (-10) 15:30 (-10) 16:05 16:35 (+15) 17:35 18:35 (-15) 19:10 (-5) | – |
| MHD Lovosice | MHD Lovosice every 60 | 1 | 6 / 5 | 8 / 8 | 12:05 13:05 14:09 (-5) 15:05 16:05 18:09 (-5) | 12:35 13:45 (-10) 14:35 15:35 17:35 |

## 5. Stops on no line

- Libochovice, škola (637): One school trip of 637 (13:36) and one of 665 (12:44). The bus station and the railway stop are on 637, 652, 665, 685 and 689.
- Budyně nad Ohří, Písty (685): The short trips of 685 between Budyně and Dušníky (12:35, 13:35, 15:13); 650 (Kladensko page) stops there every hour.
- Roudnice nad Labem, Hornická (686): One short trip of the town line (13:05); 467 to Mělník and Mladá Boleslav (Mladoboleslavsko page) stops there every hour.
- Louny, Praga (687): Two trips of 687 each way between the bus station and the railway station in Louny (13:05 and 14:05, back 13:42 and 14:42); the town buses of Louny are on the Lounsko · Chomutovsko page.
- Louny, železniční stanice (687): Two trips of 687 each way between the bus station and the railway station in Louny (13:05 and 14:05, back 13:42 and 14:42); the town buses of Louny are on the Lounsko · Chomutovsko page.

## 6. Checks

Run on 23 Dec 2026 after the changes of the review (663 Dobkovičky back at :49, 637 every second time by Brňany, MHD Štětí :14 straight).

- **run.py --audits:** 46 lines in scope, trip counts equal (650 not read). Coverage: 505 afternoon stops, 500 on a line, 5 with a reason (section 5). Step 4: 107 timed legs, 83 ok, 23 EMPTY, 1 FEWER; every failing leg but one is an interval line whose real buses leave a gap in its model hour, and has its entry under To check. The one is 423 from Praha: its 7:20 is exact, but there is no real bus in the afternoon window.
  path_check: 1 slot (MHD Štětí 15:42, typed by Stračí, really by Okružní: on the card). branch_check: 682, 687 and 637 "beyond", their longer trips are on their own line or named. passing_check: 1 EACH WAY (689: six trips 15 to 57 minutes from a slot of 689, two of them slots of the through line), 6 ONE WAY (MHD Štětí at prádelna: the :42 goes by Stračí, 681, 661 at the Dřemčice turn, A, B, D).
- **simplify_check** (no draft, compared with an empty design): LIMIT 0. SWITCH 3: 624 + 629 and 636 + 631 save a bus each, 652 + 689 + 687 is the through line.
- **thin_both:** five rows, all end pieces of a minute or two: 652 and 660 at Lovosice, závod 1 (651, 661 and the town line stop there every hour); 663 at Průmyslová (652 and 661); 681 at Brozany, křižovatka (637, and 650 on Kladensko); 687 Louny, bus station – railway station (town lines of Louny).
- **village_check:** 0 of 121 villages thin, none without a line.
- **registers/PLK/settle_check --min 2:** 0 settlement / hub / direction rows short. Lukov has 4 calls for 6, all on call. On no line: Budyně, Písty (650 stops there every hour).
  Three groups were mended without a bus: Brňany (637 comes back that way every second time), Bělušice and Bedřichův Světec from Sulejovice, Čížkovice and Jenčice (660 by Bělušice now stops at all three), Radovesice from Litoměřice and Terezín (637 now goes there every second time).
- **share_check** (this page, and together with Lounsko · Chomutovsko and Chomutov · Jirkov): of this page only Budyně, Písty (650) and Lukov (3 to 2, on call); Praha is short by 389 and 415, which other pages type. Lounsko · Chomutovsko was still being changed at that moment.
- **registers/PLK/places_check:** nothing of this page.
- **registers/PLK/far_check (45 minutes):** 34 trips: 623 (7, the hours when the real bus takes the other road between Ploskovice and Chudoslavice), 630 (4, on call), 660 (3: the 18:29 and 19:26 from Most and the 19:05), 664 (3: 13:57, and the two evening ones by Želechovice, on 689), 680 (3: 12:05, 12:25, 13:20), 634 (18:44 and 19:11), 637 (14:33 and 13:34), 663 (13:06 from Dobkovičky, 43 minutes from its slot; 14:28 by Opárno, on 097; 18:32 by Režný Újezd),
  689 (12:18 and 16:28), 385 16:00, 627 14:38, 635 13:17 at Julčín (on 626), 682 18:07, 685 15:13. Each is on its card or under To check.
- **spacing_check:** no pair with a gain of 3 minutes. **spacing6** on this page alone: 660 + 664 (3.3 minutes on Děčany – Lovosice if 660 moves by 9); 660 keeps its real minutes. Both only move both rows of a line together: that 663 Dobkovičky came back with the Milešov bus was found by hand in the review. Run together with Lounsko · Chomutovsko and Chomutov · Jirkov: no pair over the border of this page.
- **double_check:** 6 pairs, on the real minutes at Lovosice (660 with 664 and 665 at :05), single ones of 662 and 666, or false on the rings (A and C against 624 + 629).
- **fast_check:** one single trip not typed, the 14:39 of 661 Třebívlice – Lovosice (10 of 14 stops, 22 for 31 minutes): on the card. The straight trips of 627 between Litoměřice and Dolní Nezly (12:20, 14:13) are single trips too.
- **oneway_check:** stretches with a bus one way only that really have one both ways: MHD Štětí at Ostrovní and Okružní (towards Hněvice every hour; from Hněvice through the railway station) and Litoměřice, výstaviště – 6. ZŠ (A Timo runs without 6. ZŠ). Both on the cards.
- Every pair of neighbouring stops on every row is run by a real bus; the longest line (660) has 145 entries.

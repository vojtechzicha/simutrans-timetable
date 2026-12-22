# Method check, Vyškovsko, 22 Dec 2026: simplified cards

Same timetable as the check of 18 Dec (CIS JŘ export of 9 Dec 2026, Tue 15 Dec 2026). Only the every-480 lines with more than 4 rows (more than 6 for a through join), the switching pair 741 + 742 and the one-bus strings were redesigned, and 730 EDP has a second slot in both rows. A second pass took the lines that typed fewer trips than the timetable in both directions: 107, 166, 167, 610, 631 (one line added), 640, 641, 743, 751, 752 and 754. Each pair of ends is one plain line there and back, two rows: on an interval with the minutes bent where that needs no more buses, else every 480 with the real departures (`kb/rules/bus-sheets.md`, "Simplified cards"). The other 18 Simutrans lines keep every value and their buses. `method-check-2026-12-18.md` still holds for them.

## Summary

- Simutrans lines 50 → 60, buses 82 → 86. No public line has more than twice the buses it had. Over the limit 17 → 0; the longest line now has 5 rows (631 + 601, 620 + 630, both through joins that did not change).
- Every redesigned line has at least as many departures 12:00 – 20:00 as the timetable both ways, one-way extra buses left out (107 from Brno, one of 640 to Rašovice). Stops no longer served: none; coverage 306 of 308 as before.
- `audit-simplify.txt` lists 56 LOST trips: real trips with a slot before and none within 10 minutes now. That is the interval form; how far each line is from its real trips is in the table "How far from the real minutes". Two of them have a slot that ends short: Koryčany 13:20 on 650 Nesovice (650 runs on to Bohdalice at 14:00) and Vyškov 15:30, nearest to a bus to Nové Sady (750 Opatovice runs at 15:10 and 16:10).
- Where a longer interval would also give the number of trips, every 60 is taken if it keeps more real minutes with the same bus: 620, 641, 651, 751, 752, 731 Vítovice.
- Typed with the real minutes, every 480: the through joins, 730 EDP, 732, 756 Dědice, both lines of 744, 651 Střílky, 741 + 742 Pustiměřská and 741 + 742 autobusové nádraží.

| Public line | Real out / back | Typed before | Typed now | Buses before → now |
|---|---|---|---|---|
| 107 | 17 / 21 | 16 / 12 | 20 / 17 | 5 → 3 |
| 730 | 13 / 10 | 10 / 9 | 14 / 13 | 6 → 6 |
| 620 | 7 / 8 | 5 / 5 | 10 / 10 | 2 → 3 |
| 611 | 9 / 10 | 8 / 8 | 10 / 10 | 2 → 2 |
| 610 | 18 / 15 | 10 / 10 | 20 / 20 | 3 → 4 |
| 631 | 12 / 13 | 10 / 9 | 14 / 13 | 5 → 6 |
| 731 | 13 / 13 | 9 / 10 | 16 / 16 | 2 → 3 |
| 732 | 3 / 4 | 2 / 3 | 4 / 4 | 3 → 3 |
| 750 | 18 / 18 | 9 / 10 | 18 / 18 | 2 → 3 |
| 756 | 6 / 6 | 6 / 5 | 6 / 6 | 2 → 3 |
| 751 | 5 / 5 | 4 / 4 | 8 / 8 | 2 → 1 |
| 752 | 6 / 5 | 5 / 5 | 8 / 8 | 3 → 1 |
| 753 | 11 / 9 | 5 / 4 | 13 / 12 | 2 → 4 |
| 754 | 9 / 8 | 8 / 7 | 10 / 9 | 3 → 2 |
| 166 | 8 / 5 | 3 / 4 | 9 / 10 | 2 → 3 |
| 167 | 8 / 8 | 4 / 4 | 8 / 8 | 3 → 3 |
| 640 | 9 / 8 | 4 / 4 | 8 / 8 | 2 → 1 |
| 641 | 5 / 5 | 4 / 4 | 8 / 8 | 1 → 1 |
| 643 | 7 / 8 | 5 / 6 | 8 / 8 | 2 → 2 |
| 650 | 6 / 8 | 6 / 7 | 9 / 9 | 3 → 3 |
| 651 | 7 / 6 | 4 / 4 | 10 / 10 | 1 → 2 |
| 741 | 8 / 0 | 7 / 0 | 10 / 0 | 2 → 3 |
| 742 | 0 / 8 | 0 / 7 | 0 / 10 | (with 741) |
| 743 | 8 / 6 | 5 / 5 | 8 / 8 | 2 → 1 |
| 744 | 4 / 4 | 4 / 4 | 4 / 4 | 1 → 2 |

Typed on through lines counts for both numbers.

## Through joins

Read again in the 28 Sep 2026 IDS JMK GTFS (`block_id`, workday trips); each pair has the same minutes on 15 Dec.

| Simutrans line | Block | Rows | Changed |
|---|---|---|---|
| 602 + 730 + 107 | 602 Brno 14:21, 15:21, 16:21 → 730 Rousínov 15:00, 16:00, 17:00; 730 Vyškov 14:30, 15:30, 16:30 → 107 Rousínov 15:00, 16:00, 17:00 | 4 | no |
| 730 + 107 | 730 Vyškov 13:56 → 107 Rousínov 14:30 | 3 | the pair kept, the plain 730 trips cut off |
| 631 + 602 | 631 Vyškov 14:56 → 602 Komořany, EDP 15:07 | 3 | no |
| 631 + 601 | 631 Kobeřice 14:53 → 601 Slavkov 15:13 | 5 | no |
| 601 + 632 | 601 Brno 14:51 → 632 Slavkov 15:25 | 3 | no |
| 630 + 620 | 630 Hodějice 14:10 → 620 Slavkov 14:24 | 3 | the pair kept, the plain 620 trips cut off |
| 620 + 630 | 620 Křenovice 18:40 → 630 Slavkov, železniční stanice 18:58 | 5 | no |
| 630 + 611 | 630 Slavkov 13:56, 14:56 → 611 Hostěrádky 14:22, 15:22; 611 Sokolnice 14:56, 15:56 → 630 Šaratice 15:08, 16:08 | 4 | no |
| 756 + 750 | 756 Podivice 15:57 → 750 Dědice, kasárna 16:25 | 3 | the pair kept with the trip before it (Vyškov 15:17) |
| 753 + 754 | 753 Vyškov 15:04 → 754 Medlovice, rozcestí 15:25 | 3 | the pair kept, the plain 753 trips cut off |
| 156 + 166 | 156 Vyškov 14:35 → 166 Bohdalice 14:58 | 4 | no |
| 651 + 650 | 651 Brankovice 13:05 → 650 Nesovice 13:22 | 4 | the pair kept with the next trip of the same bus (Koryčany, závod 14:17), the plain 650 trips cut off |

Not a through join: 741 + 742, 741 + 742 Pustiměřská and 741 + 742 autobusové nádraží (no block, everyone changes). They are on the SWITCH list of `audit-simplify.txt` for that reason.

## Both forms compared

Buses with turns of at least 2 minutes, or the real shorter one.

| Pair of ends | Real trips out / back on it | Interval form | Buses | Real departures, every 480: buses | Taken |
|---|---|---|---|---|---|
| 107 Vyškov – Brno | 13 / 21 | every 30, :16 and :02 | 3 | 4 rows, 5 | interval |
| 730 Vyškov – Rousínov | 7 / 6 | every 60, :00 and :30 | 1 | 2 | interval |
| 620 Slavkov – Křenovice | 5 / 5 | every 60, :17 and :40 | 1 | 2 | interval |
| 611 Sokolnice – Otnice | 7 / 8 | every 60, :26 and :31 | 2 | 2 | interval |
| 731 Rousínov – Olšany (out by Vítovice) | 4 / 4 | every 120, 16:35 and 16:17 | 1 | 1 | interval |
| 731 Rousínov – Vítovice | 5 / 5 | every 60, :05 and :17 | 1 | 1 | interval |
| 731 Olšany – Slavíkovice | 4 / 4 | every 120, 13:07 and 13:34 | 1 | 2 | interval |
| 750 Vyškov – Nové Sady | 5 / 4 | every 90, 12:20 and 13:04 | 1 | 2 | interval |
| 750 Vyškov – Opatovice | 6 / 6 | every 60, :10 and :53 | 1 | 2 | interval |
| 750 Vyškov – Rychtářov | 2 / 2, with the 5 / 5 short trips to Dědice | every 120, 14:30 and 15:15 | 1 | 2 + 2 | interval |
| 756 Vyškov – Podivice | 4 / 4 | every 120, 14:07 and 13:04 | 1 | 3 | interval |
| 756 Podivice – Dědice, kasárna | 1 / 1 | | | 1 | exact |
| 753 Vyškov – Morkovice | 8 / 6 | every 60, :21 and :28 | 2 | 4 | interval |
| 753 Ivanovice – Pačlavice | 2 / 3 | every 120, 18:21 and 18:04 | 1 | 2 | interval, else 753 has 5 buses |
| 643 Bučovice – Brankovice, with the trips to Nesovice | 7 / 8 | every 60, :01 and :05 | 2 | 3 + 3 | interval |
| 650 Bohdalice – Koryčany | 2 / 2 | every 120, 14:56 and 16:00 | 1 | 2 | interval |
| 650 Nesovice – Koryčany | 3 / 5 | every 120, 16:22 and 17:20 | 1 | 2 | interval |
| 651 Nesovice – Kožušice, with the trips to Brankovice | 5 / 4 | every 60, :19 and :55 | 1 | 1 + 2 | interval |
| 651 Nesovice – Střílky | 2 / 1 | | | 1 | exact |
| 741 + 742 poliklinika – Fritzmeier | 7 / 7 | every 60, :10 and :40 | 1 | 3 | interval |
| 741 + 742 poliklinika – Pustiměřská | 1 / 1 | | | 1 | exact |
| 741 + 742 bus station – Pustiměřská – poliklinika | 1 / 1 | | | 1 | exact |
| 744, two rounds | 4 / 4 | | | 1 + 1 | exact |
| 732 | 3 / 4 | | | 3 | exact, the only buses there |
| 610 Sokolnice – Dambořice | 14 / 11 | every 30, :26 and :19 | 3 | more than 8 a row | interval |
| 610 Sokolnice – Lovčičky | 4 / 4 | every 120, 16:26 and 15:13 | 1 | 2 | interval |
| 166 Vyškov – Brankovice | 3 / 3, with 3 / 0 to Bohdalice | every 60, :02 and :59 | 2 | 1, without the trips to Bohdalice | interval |
| 167 Vyškov – Blansko, with the short trips | 8 / 8 | every 60, :45 and :13 | 3 | not counted | interval |
| 640 Bučovice – Rašovice, with the short trips | 9 / 8 | every 60, :21 and :50 | 1 | more than 8 a row | interval |
| 641 Bučovice – Mouřínov | 5 / 5 | every 60, :10 and :38 | 1 | 1 | interval |
| 743 bus station – poliklinika | 8 / 6 | every 60, :24 and :50 | 1 | 2 | interval |
| 751 Vyškov – Lysovice | 5 / 5 | every 60, :05 and :35 | 1 | 2 | interval |
| 752 Vyškov – Vážany | 6 / 5 | every 60, :11 and :41 | 1 | 3 | interval |
| 754 Ivanovice – Orlovice | 7 / 6 | every 60, :31 and :05 | 1 | 2 | interval |
| 631 Vyškov – Slavkov, poliklinika (added) | 1 / 3 | every 120, 14:44 and 13:37 | 1 | not counted | interval |

## How far from the real minutes

Real trips 12:00 – 20:00 against the nearest slot of a line that runs from their first to their last stop.

| Public line | Real trips | Same minute | Within 3 min | Within 10 min | Furthest |
|---|---|---|---|---|---|
| 754 | 17 | 7 | 7 | 12 | 25 min |
| 631 | 25 | 15 | 16 | 21 | 60 min |
| 107 | 38 | 17 | 29 | 31 | 15 min |
| 166 | 13 | 7 | 8 | 9 | 30 min |
| 167 | 16 | 6 | 7 | 8 | 24 min |
| 610 | 33 | 17 | 17 | 28 | 60 min |
| 640 | 17 | 5 | 6 | 10 | 30 min |
| 641 | 10 | 7 | 7 | 9 | 25 min |
| 743 | 14 | 6 | 6 | 8 | 30 min |
| 751 | 10 | 6 | 6 | 6 | 30 min |
| 752 | 11 | 2 | 5 | 5 | 30 min |
| 730 | 23 | 18 | 18 | 18 | 30 min |
| 753 | 20 | 9 | 9 | 12 | 35 min |
| 756 | 12 | 6 | 6 | 7 | 60 min |
| 744 | 8 | 8 | 8 | 8 | 0 min |
| 731 | 26 | 19 | 19 | 26 | 10 min |
| 611 | 19 | 19 | 19 | 19 | 0 min |
| 732 | 7 | 7 | 7 | 7 | 0 min |
| 643 | 15 | 7 | 7 | 10 | 29 min |
| 651 | 13 | 7 | 7 | 11 | 58 min |
| 650 | 14 | 10 | 11 | 11 | 40 min |
| 750 | 36 | 11 | 19 | 22 | 31 min |
| 620 | 15 | 10 | 11 | 11 | 14 min |
| 741 | 8 | 4 | 4 | 6 | 30 min |
| 742 | 8 | 4 | 5 | 5 | 30 min |

## Line by line

### 107

Before: 107 (4 rows, 5). Now: 107 (every 30, 2 rows, 3). Buses 5 → 3.

- Real, Vyškov → Brno (17): Vyškov, aut. nádr. → Brno, ÚAN Zvonařka 12:46, 13:46, 14:16, 14:31, 14:46, 15:16, 15:46, 16:16, 16:46, 17:16, 17:46, 18:16, 19:16; Rousínov, aut. st. → Brno, ÚAN Zvonařka 14:30, 15:00, 16:00, 17:00.
- Typed, Vyškov → Brno (20, at the first stop of the row): 107 12:16, 12:46, 13:16, 13:46, 14:16, 14:46, 15:16, 15:46, 16:16, 16:46, 17:16, 17:46, 18:16, 18:46, 19:16, 19:46; 730 + 107 14:30; 602 + 730 + 107 15:00, 16:00, 17:00.
- Real, back (21): Brno, ÚAN Zvonařka → Vyškov, aut. nádr. 12:04, 13:04, 13:34, 13:49, 14:04, 14:19, 14:34, 14:49, 15:04, 15:19, 15:34, 15:49, 16:04, 16:24, 16:44, 17:04, 17:24, 17:44, 18:04, 18:34, 19:34.
- Typed, back (17, at the first stop of the row): 107 12:02, 12:32, 13:02, 13:32, 14:02, 14:32, 15:02, 15:32, 16:02, 16:32, 17:02, 17:32, 18:02, 18:32, 19:02, 19:32; 730 + 107 15:19.

Every 30, Vyškov :16 and :46 exact; Brno :02 and :32, 2 minutes before the real :04 and :34, closes the round with 3 buses (4 with the real minutes, 5 as it was typed). Rousínov – Brno has 17 real buses towards Brno and 21 back; typed 20 and 17 with the buses that come by Luleč. The other buses from Brno (13:49, 14:19, 14:49, 15:49, 16:44, 17:44) are one-way extras that stay at Vyškov.

### 730

Before: 602 + 730 + 107 (4 rows, 3), 730 + 107 (13 rows, 2), 730 EDP (2 rows, 1). Now: 602 + 730 + 107 (every 480, 4 rows, 3), 730 (every 60, 2 rows, 1), 730 + 107 (every 480, 3 rows, 1), 730 EDP (every 480, 2 rows, 1). Buses 6 → 6.

- Real, Vyškov → Rousínov / EDP (13): Vyškov, aut. nádr. → Rousínov, aut. st. 12:30, 13:26, 13:56, 14:30, 15:00, 15:30, 16:30, 17:00, 17:30, 18:00, 19:00; Rousínov, aut. st. → Rousínov, EDP 14:35, 18:15.
- Typed, Vyškov → Rousínov / EDP (14, at the first stop of the row): 730 12:00, 13:00, 14:00, 15:00, 16:00, 17:00, 18:00, 19:00; 730 + 107 13:56; 602 + 730 + 107 14:30, 15:30, 16:30; 730 EDP 14:35, 18:15.
- Real, back (10): Rousínov, aut. st. → Vyškov, aut. nádr. 13:00, 14:00, 15:00, 15:30, 16:00, 17:00, 17:30, 19:30; Rousínov, EDP → Rousínov, aut. st. 14:45; Rousínov, EDP → Vyškov, aut. nádr. 18:20.
- Typed, back (13, at the first stop of the row): 730 12:30, 13:30, 14:30, 15:30, 16:30, 17:30, 18:30, 19:30; 730 EDP 14:45, 18:20; 602 + 730 + 107 15:00, 16:00, 17:00.

Every 60, Vyškov :00 and Rousínov :30, the minutes most real trips keep. 730 EDP has both its rounds exact; its 18:20 is the bus that the line 730 takes on from Rousínov at 18:30 (one real trip, two slots, no part of the road twice). 730 + 107 keeps the block 13:56 → 14:30 and comes back as the real 107 from Brno at 15:19.

### 620

Before: 630 + 620 (9 rows, 1), 620 + 630 (5 rows, 1). Now: 630 + 620 (every 480, 3 rows, 1), 620 + 630 (every 480, 5 rows, 1), 620 (every 60, 2 rows, 1). Buses 2 → 3.

- Real, Slavkov → Křenovice (7): Slavkov u Brna, poliklinika → Křenovice, horní žel. st. 12:31, 13:31; Slavkov u Brna, aut. st. → Křenovice, horní žel. st. 14:24, 15:24, 16:36, 17:36, 18:36.
- Typed, Slavkov → Křenovice (10, at the first stop of the row): 620 12:17, 13:17, 14:17, 15:17, 16:17, 17:17, 18:17, 19:17; 630 + 620 14:24; 620 + 630 17:36.
- Real, back (8): Křenovice, horní žel. st. → Slavkov u Brna, aut. st. 12:40, 13:40, 14:40, 15:40, 16:40, 17:40; Křenovice, horní žel. st. → Slavkov u Brna, žel. st. 18:40; Křenovice, horní žel. st. → Slavkov u Brna, poliklinika 19:40.
- Typed, back (10, at the first stop of the row): 620 12:40, 13:40, 14:40, 15:40, 16:40, 17:40, 18:40, 19:40; 620 + 630 16:40, 18:40.

Every 60 at Křenovice :40, the minute of every real trip. Slavkov, autobusová stanice :22 closes the round with one bus, as the real 14:24 and 15:24; the other real trips leave at :36, and typed so the line needs 2 buses. The line runs to poliklinika, one stop on, where three real trips start or end. The 16:40 and 18:40 are typed on 620 + 630 too: two buses then leave together. The 14:40 is only here: 630 + 620 goes back empty.

### 611

Before: 611 (13 rows, 2). Now: 611 (every 60, 2 rows, 2). Buses 2 → 2.

- Real, Sokolnice → Milešovice / Otnice (9): Sokolnice, žel. st. → Milešovice, hostinec Laštůvka 13:26, 16:26, 17:26, 18:26, 19:26; Sokolnice, žel. st. → Otnice, zdravotní středisko 14:26, 15:26; Sokolnice, žel. st. → Šaratice 14:56, 15:56.
- Typed, Sokolnice → Milešovice / Otnice (10, at the first stop of the row): 611 12:26, 13:26, 14:26, 15:26, 16:26, 17:26, 18:26, 19:26; 630 + 611 14:56, 15:56.
- Real, back (10): Otnice, zdravotní středisko → Sokolnice, žel. st. 12:31, 13:31, 15:31, 16:31; Hostěrádky-Rešov → Sokolnice, žel. st. 14:22, 15:22; Milešovice, hostinec Laštůvka → Sokolnice, žel. st. 14:39, 17:39, 18:39, 19:39.
- Typed, back (10, at the first stop of the row): 611 12:31, 13:31, 14:31, 15:31, 16:31, 17:31, 18:31, 19:31; 630 + 611 14:22, 15:22.

Every 60, all real minutes; every bus runs to Otnice, zdravotní středisko, 8 minutes beyond Milešovice. The 12:26 has no real bus. The 14:26 (block from Brno line 73) is typed on the Brno buses sheet too: this sheet cannot change that.

### 610

Before: 610 (2 rows, 2), 610 :56 (2 rows, 1). Now: 610 (every 30, 2 rows, 3), 610 Lovčičky (every 120, 2 rows, 1). Buses 3 → 4.

- Real, Sokolnice → Dambořice / Lovčičky (18): Sokolnice, žel. st. → Dambořice 12:26, 13:26, 13:56, 14:26, 14:56, 15:26, 15:56, 16:26, 16:56, 17:26, 17:56, 18:26, 18:56, 19:26; Sokolnice, žel. st. → Lovčičky 14:56, 15:30, 15:56, 16:26.
- Typed, Sokolnice → Dambořice / Lovčičky (20, at the first stop of the row): 610 12:26, 12:56, 13:26, 13:56, 14:26, 14:56, 15:26, 15:56, 16:26, 16:56, 17:26, 17:56, 18:26, 18:56, 19:26, 19:56; 610 Lovčičky 12:26, 14:26, 16:26, 18:26.
- Real, back (15): Dambořice → Sokolnice, žel. st. 12:26, 13:26, 14:26, 14:56, 15:26, 15:56, 16:26, 17:26, 17:56, 18:26, 19:26; Lovčičky → Sokolnice, žel. st. 14:13, 15:13, 15:58, 17:13.
- Typed, back (20, at the first stop of the row): 610 12:19, 12:49, 13:19, 13:49, 14:19, 14:49, 15:19, 15:49, 16:19, 16:49, 17:19, 17:49, 18:19, 18:49, 19:19, 19:49; 610 Lovčičky 13:13, 15:13, 17:13, 19:13.

Dambořice every 30, Sokolnice :26 and :56 exact; Dambořice :19 and :49, 7 minutes early, closes the round with 3 buses instead of 4. Lovčičky, four trips each way, is on 630 too (typed 8 each way there), but the real 630 and 610 together give it 10 buses in and 9 out, so it gets its own line every 120. The run-ons 151 + 610 (Brno-venkov sheet) and 73 + 610 (Brno buses sheet) stand on slots of the every-30 line: they are typed twice, once here.

### 631

Before: 631 (2 rows, 3), 631 + 602 (3 rows, 1), 631 + 601 (5 rows, 1). Now: 631 (every 60, 2 rows, 3), 631 + 602 (every 480, 3 rows, 1), 631 + 601 (every 480, 5 rows, 1), 631 Slavkov (every 120, 3 rows, 1). Buses 5 → 6.

- Real, Vyškov → Slavkov / Kobeřice (12): Vyškov, aut. nádr. → Kobeřice, pohostinství 12:14, 13:14, 13:44, 14:14, 14:44, 15:14, 16:14, 17:14, 18:14; Slavkov u Brna, poliklinika → Nížkovice 13:47; Vyškov, aut. nádr. → Komořany, EDP 14:56; Vyškov, aut. nádr. → Slavkov u Brna, aut. st. 19:15.
- Typed, Vyškov → Slavkov / Kobeřice (14, at the first stop of the row): 631 12:14, 13:14, 14:14, 15:14, 16:14, 17:14, 18:14, 19:14; 631 Slavkov 12:44, 14:44, 16:44, 18:44; 631 + 601 13:44; 631 + 602 14:56.
- Real, back (13): Slavkov u Brna, poliklinika → Vyškov, aut. nádr. 12:37, 13:37; Kobeřice, pohostinství → Vyškov, aut. nádr. 12:48, 13:43, 14:48, 15:43, 16:48, 18:48; Nížkovice → Slavkov u Brna, aut. st. 14:03; Kobeřice, pohostinství → Slavkov u Brna, aut. st. 14:53, 19:38; Slavkov u Brna, poliklinika → Rousínov, aut. st. 14:57; Slavkov u Brna, aut. st. → Vyškov, aut. nádr. 18:13.
- Typed, back (13, at the first stop of the row): 631 12:48, 13:48, 14:48, 15:48, 16:48, 17:48, 18:48, 19:48; 631 Slavkov 13:37, 15:37, 17:37, 19:37; 631 + 601 14:53.

A line of its own, 631 Slavkov, every 120 for the buses between Vyškov and Slavkov that the hourly line has no slot for: Vyškov 14:44 by poliklinika to the bus station, empty to poliklinika, and poliklinika 13:37 back, one bus. The real 14:44 runs on to Kobeřice, which the hourly 631 serves. It also gives the road poliklinika – Velešovice, listed with 3 and 2 real trips and none typed, its buses. The other three Simutrans lines keep every value; 631 + 602 and 631 + 601 are through joins.

### 731

Before: 731 (12 rows, 1), 731 Olšany (8 rows, 1). Now: 731 (every 120, 2 rows, 1), 731 Vítovice (every 60, 2 rows, 1), 731 Slavíkovice (every 120, 2 rows, 1). Buses 2 → 3.

- Real, Rousínov → Vítovice / Olšany (13): Rousínov, aut. st. → Rousínov, Vítovice 12:05, 13:05, 14:05, 15:05, 16:05; Rousínov, aut. st. → Olšany 12:40, 14:35, 16:35, 17:35, 18:35, 19:35; Rousínov, Slavíkovice → Olšany 13:24, 15:34.
- Typed, Rousínov → Vítovice / Olšany (16, at the first stop of the row): 731 Vítovice 12:05, 13:05, 14:05, 15:05, 16:05, 17:05, 18:05, 19:05; 731 12:35, 14:35, 16:35, 18:35; 731 Slavíkovice 13:34, 15:34, 17:34, 19:34.
- Real, back (13): Olšany → Rousínov, aut. st. 12:17, 14:17, 16:17, 17:07, 18:07, 19:17; Rousínov, Vítovice → Rousínov, aut. st. 12:17, 13:17, 14:17, 15:17, 16:17; Olšany → Rousínov, Slavíkovice 13:07, 15:17.
- Typed, back (16, at the first stop of the row): 731 12:17, 14:17, 16:17, 18:17; 731 Vítovice 12:17, 13:17, 14:17, 15:17, 16:17, 17:17, 18:17, 19:17; 731 Slavíkovice 13:07, 15:07, 17:07, 19:07.

Three roads, three lines: Rousínov – Vítovice every 60 at the real :05 and :17; Rousínov – Vítovice – Olšany and straight back every 120 at 16:35 and 16:17, the real evening round, and Olšany – škola – Slavíkovice every 120 at 13:07 and, from the bus station, 13:40, in turn: Olšany has a bus every hour each way, 8 as in the timetable. With two lines (Rousínov – Vítovice every 30, Olšany – Slavíkovice every 60) 2 buses would do, but the four evening buses Vítovice – Olšany would have no slot. The 18:07 from Olšany goes back by Vítovice in the timetable: that ride needs a change here.

### 732

Before: 732 (4 rows, 1), 732 B (4 rows, 1), 732 C (2 rows, 1). Now: 732 (every 480, 4 rows, 3). Buses 3 → 3.

- Real, towards Čechyně (3): Rousínov, aut. st. → Rousínov, Čechyně, náves 12:35; Rousínov, Kroužek → Rousínov, Čechyně, náves 13:45; Rousínov, Kroužek → Rousínov, aut. st. 15:50.
- Typed, towards Čechyně (4, at the first stop of the row): 732 12:35, 13:45, 13:50, 15:50.
- Real, towards Kroužek (4): Rousínov, Čechyně, náves → Rousínov, aut. st. 12:40, 13:55; Rousínov, aut. st. → Rousínov, Kroužek 13:40, 15:45.
- Typed, towards Kroužek (4, at the first stop of the row): 732 12:40, 13:40, 13:55, 15:45.

The only buses at Kroužek and Čechyně: exact, one line with the bus station twice in its schedule. The 13:45 Kroužek → Čechyně runs through it at 13:50 without a stand, as the real trip. 3 buses with 2-minute turns, two lines apart 4.

### 750

Before: 750 (18 rows, 2). Now: 750 (every 90, 2 rows, 1), 750 Opatovice (every 60, 2 rows, 1), 750 Rychtářov (every 120, 2 rows, 1). Buses 2 → 3.

- Real, Vyškov → Dědice / Opatovice / Rychtářov / Nové Sady (18): Vyškov, aut. nádr. → Vyškov, Opatovice, náves 12:10, 13:10, 14:10, 15:30, 16:30, 17:50; Vyškov, aut. nádr. → Vyškov, Rychtářov, točna 12:50, 14:30; Vyškov, aut. nádr. → Nové Sady 13:30, 14:55, 16:50, 18:20; Vyškov, aut. nádr. → Vyškov, Dědice, kasárna 13:50, 16:10, 17:20, 18:50, 19:20; Vyškov, aut. nádr. → Studnice 15:50.
- Typed, Vyškov → Dědice / Opatovice / Rychtářov / Nové Sady (18, at the first stop of the row): 750 Opatovice 12:10, 13:10, 14:10, 15:10, 16:10, 17:10, 18:10, 19:10; 750 12:20, 13:50, 15:20, 16:50, 18:20, 19:50; 750 Rychtářov 12:30, 14:30, 16:30, 18:30.
- Real, back (18): Nové Sady → Vyškov, aut. nádr. 12:33, 14:18, 15:44, 17:33; Vyškov, Opatovice, náves → Vyškov, aut. nádr. 12:55, 13:40, 14:28, 15:55, 16:55, 18:25; Vyškov, Rychtářov, točna → Vyškov, aut. nádr. 13:16, 15:15; Vyškov, Dědice, kasárna → Vyškov, aut. nádr. 14:10, 16:25, 16:30, 17:30, 19:00, 19:30.
- Typed, back (18, at the first stop of the row): 750 Opatovice 12:53, 13:53, 14:53, 15:53, 16:53, 17:53, 18:53, 19:53; 750 13:04, 14:34, 16:04, 17:34, 19:04; 750 Rychtářov 13:15, 15:15, 17:15, 19:15; 756 + 750 16:25.

All 18 buses each way pass Dědice, so the three lines are counted together there: 6 + 8 + 4 = 18 out, 5 + 8 + 4 and the 16:25 of 756 + 750 = 18 back. Nové Sady every 90 is the longest interval that gives its five trips and closes with one bus (42 + 42 minutes, waits 2 and 4). Opatovice every 60 at the real Vyškov :10; Opatovice :53, 2 minutes before the real :55, saves a bus. Rychtářov every 120 at the real 14:30 and 15:15, round Opatovice as the 14:30. The short trips to Dědice, kasárna have no stops of their own. Buses out to Opatovice 12 (real 9), to Rychtářov 10 (real 7). The direct ride Opatovice – Nové Sady (13:30, 18:20) needs a change at Dědice.

### 756

Before: 756 (8 rows, 1), 756 + 750 (7 rows, 1). Now: 756 (every 120, 2 rows, 1), 756 + 750 (every 480, 3 rows, 1), 756 Dědice (every 480, 2 rows, 1). Buses 2 → 3.

- Real, towards Podivice (6): Vyškov, aut. nádr. → Podivice 13:07, 15:17, 16:17; Vyškov, aut. nádr. → Radslavice, Radslavičky 14:07, 15:02; Vyškov, Dědice, kasárna → Podivice 18:32.
- Typed, towards Podivice (6, at the first stop of the row): 756 12:07, 14:07, 16:07, 18:07; 756 + 750 15:17; 756 Dědice 18:32.
- Real, from Podivice (6): Podivice → Vyškov, aut. nádr. 13:04, 13:51; Radslavice, Radslavičky → Vyškov, aut. nádr. 14:35; Podivice → Vyškov, Dědice, kasárna 15:57, 18:04; Podivice → Pustiměř, náves 19:29.
- Typed, from Podivice (6, at the first stop of the row): 756 13:04, 15:04, 17:04, 19:04; 756 + 750 15:57; 756 Dědice 18:04.

Every 120 at the real 14:07 and 13:04, by Radslavičky; the Radslavičky trips are folded in. 756 + 750 is the real round of the block bus. Podivice – Dědice, kasárna 18:04 / 18:32 is the only bus from Dědice by sídliště V. Nejedlého: exact.

### 751

Before: 751 (2 rows, 2). Now: 751 (every 60, 2 rows, 1). Buses 2 → 1.

- Real, Vyškov → Lysovice (5): Vyškov, aut. nádr. → Lysovice, obecní úřad 12:05, 14:05, 15:05, 16:35, 18:35.
- Typed, Vyškov → Lysovice (8, at the first stop of the row): 751 12:05, 13:05, 14:05, 15:05, 16:05, 17:05, 18:05, 19:05.
- Real, back (5): Lysovice, obecní úřad → Vyškov, aut. nádr. 13:05, 14:35, 15:35, 16:55, 19:35.
- Typed, back (8, at the first stop of the row): 751 12:35, 13:35, 14:35, 15:35, 16:35, 17:35, 18:35, 19:35.

Every 60, Vyškov :05 (real 12:05, 14:05, 15:05) and Lysovice :35 (real 14:35, 15:35, 19:35), with 1 bus. It typed one trip each way fewer than the real five.

### 752

Before: 752 (2 rows, 3). Now: 752 (every 60, 2 rows, 1). Buses 3 → 1.

- Real, Vyškov → Vážany (6): Vyškov, aut. nádr. → Vážany 12:11, 14:08, 14:41, 15:11, 16:36, 18:26.
- Typed, Vyškov → Vážany (8, at the first stop of the row): 752 12:11, 13:11, 14:11, 15:11, 16:11, 17:11, 18:11, 19:11.
- Real, back (5): Vážany → Vyškov, aut. nádr. 13:02, 14:43, 15:09, 15:43, 17:13.
- Typed, back (8, at the first stop of the row): 752 12:41, 13:41, 14:41, 15:41, 16:41, 17:41, 18:41, 19:41.

Every 60, Vyškov :11 (real 12:11, 15:11) and Vážany :41 (2 minutes before the real 14:43 and 15:43), through Boškůvky both ways as the real 13:02 back, with 1 bus. The gap thin_both listed at Boškůvky, 7 against 5, counts the road into the village and out again.

### 753

Before: 753 + 754 (11 rows, 2). Now: 753 (every 60, 2 rows, 2), 753 + 754 (every 480, 3 rows, 1), 753 Ivanovice (every 120, 2 rows, 1). Buses 2 → 4.

- Real, towards Pačlavice / Morkovice (11): Vyškov, aut. nádr. → Pačlavice 12:11, 14:41, 16:16, 17:21, 18:21; Ivanovice na Hané, aut. st. → Dětkovice 13:46; Vyškov, aut. nádr. → Dětkovice 13:54, 14:09; Vyškov, aut. nádr. → Medlovice, rozcestí 1.0 15:04; Vyškov, aut. nádr. → Morkovice-Slížany, Morkovice, náměstí 15:21; Ivanovice na Hané, aut. st. → Pačlavice 18:21.
- Typed, towards Pačlavice / Morkovice (13, at the first stop of the row): 753 12:21, 13:21, 14:21, 15:21, 16:21, 17:21, 18:21, 19:21; 753 Ivanovice 12:21, 14:21, 16:21, 18:21; 753 + 754 15:04.
- Real, back (9): Pačlavice → Vyškov, aut. nádr. 12:59, 15:34, 17:04, 19:09; Dětkovice → Ivanovice na Hané, aut. st. 13:57, 14:37; Dětkovice → Vyškov, aut. nádr. 14:37; Morkovice-Slížany, Morkovice, náměstí → Vyškov, aut. nádr. 16:28; Pačlavice → Ivanovice na Hané, aut. st. 18:04.
- Typed, back (12, at the first stop of the row): 753 Ivanovice 12:04, 14:04, 16:04, 18:04; 753 12:28, 13:28, 14:28, 15:28, 16:28, 17:28, 18:28, 19:28.

Vyškov – Morkovice every 60: Vyškov :21 (real 15:21, 17:21, 18:21), Morkovice :28 (real 16:28; Pačlavice :34 as the real 15:34). Ivanovice – Pačlavice has only two and three trips, but with its real minutes it needs 2 buses and 753 five in all, so it runs every 120 at the real 18:21 and 18:04. Medlovice, Hoštice, kostel, Palánek and Tyršova, where single trips of 753 pass, are on 754, 754 Vyškov and the town lines.

### 754

Before: 754 (2 rows, 2), 754 Vyškov (2 rows, 1). Now: 754 (every 60, 2 rows, 1), 754 Vyškov (every 480, 2 rows, 1). Buses 3 → 2.

- Real, Vyškov / Ivanovice → Orlovice (9): Ivanovice na Hané, aut. st. → Orlovice 12:21, 14:21, 14:51, 15:31, 16:26, 17:31, 18:31; Vyškov, aut. nádr. → Orlovice 13:18; Medlovice, rozcestí 1.0 → Orlovice 15:25.
- Typed, Vyškov / Ivanovice → Orlovice (10, at the first stop of the row): 754 12:31, 13:31, 14:31, 15:31, 16:31, 17:31, 18:31, 19:31; 754 Vyškov 13:18; 753 + 754 15:25.
- Real, back (8): Orlovice → Ivanovice na Hané, aut. st. 13:00, 14:50, 15:30, 17:05, 17:30, 19:10; Orlovice → Vyškov, aut. nádr. 14:20; Orlovice → Moravské Málkovice 15:45.
- Typed, back (9, at the first stop of the row): 754 12:05, 13:05, 14:05, 15:05, 16:05, 17:05, 18:05, 19:05; 754 Vyškov 14:20.

Every 60, Ivanovice :31 (real 15:31, 17:31, 18:31) and Orlovice :05 (real 17:05), with 1 bus instead of 2. It typed one trip each way fewer than the real ones. 754 Vyškov and the block from 753 did not change; the second bus to Chvalkovice na Hané (Orlovice 15:30) is a single trip.

### 166

Before: 166 (4 rows, 1), 156 + 166 (4 rows, 1). Now: 166 (every 60, 2 rows, 2), 156 + 166 (every 480, 4 rows, 1). Buses 2 → 3.

- Real, Vyškov / Bohdalice → Brankovice (8): Vyškov, aut. nádr. → Brankovice, škola 13:02; Vyškov, aut. nádr. → Bohdalice-Pavlovice, Bohdalice 14:32, 15:02, 16:37; Bohdalice-Pavlovice, Bohdalice → Brankovice, žel. st. 14:58; Vyškov, aut. nádr. → Brankovice, žel. st. 16:02; Bohdalice-Pavlovice, Bohdalice → Brankovice, motorest 17:28; Vyškov, aut. nádr. → Brankovice, motorest 18:32.
- Typed, Vyškov / Bohdalice → Brankovice (9, at the first stop of the row): 166 12:02, 13:02, 14:02, 15:02, 16:02, 17:02, 18:02, 19:02; 156 + 166 14:57.
- Real, back (5): Brankovice, motorest → Vyškov, aut. nádr. 12:31; Brankovice, škola → Vyškov, aut. nádr. 14:03; Brankovice, žel. st. → Bohdalice-Pavlovice, Bohdalice 15:27; Bohdalice-Pavlovice, Bohdalice → Vyškov, aut. nádr. 15:58; Brankovice, žel. st. → Vyškov, aut. nádr. 16:59.
- Typed, back (10, at the first stop of the row): 166 12:59, 13:59, 14:59, 15:59, 16:59, 17:59, 18:59, 19:59; 156 + 166 15:27, 15:58.

Every 60, 2 buses: Vyškov :02 (real 13:02, 15:02, 16:02) and Brankovice, železniční stanice :59 (real 16:59; škola :03 as the real 14:03). The road Vyškov – Bohdalice by Zouvalka and Pavlovice has no other line and six real buses out: every 120 with 1 bus gave it only four. The gap thin_both listed at Pavlovice, 9 against 5, was partly an artefact: every bus goes into the village and out again, so each counts both ways. The line runs by škola to železniční stanice, 4 minutes on, the road of the real 15:27 in both directions; motorest, one stop from obecní úřad, is on 643.

### 167

Before: 167 (2 rows, 3). Now: 167 (every 60, 2 rows, 3). Buses 3 → 3.

- Real, Vyškov → Blansko (8): Vyškov, aut. nádr. → Senetářov, MŠ 12:05, 17:05, 18:30; Vyškov, aut. nádr. → Blansko, aut. st. 12:45, 13:45, 14:45, 15:45; Vyškov, aut. nádr. → Krásensko 14:25.
- Typed, Vyškov → Blansko (8, at the first stop of the row): 167 12:45, 13:45, 14:45, 15:45, 16:45, 17:45, 18:45, 19:45.
- Real, back (8): Senetářov, MŠ → Vyškov, aut. nádr. 12:41, 19:21; Blansko, aut. st. → Vyškov, aut. nádr. 13:37, 14:37, 15:13, 16:15, 17:13; Krásensko → Vyškov, aut. nádr. 14:55.
- Typed, back (8, at the first stop of the row): 167 12:13, 13:13, 14:13, 15:13, 16:13, 17:13, 18:13, 19:13.

Every 60 at the real Vyškov :45 and Blansko :13, the whole way, with the 3 buses it had. Half the real buses turn at Krásensko or Senetářov; a separate line for them would need the same number of buses in all.

### 640

Before: 640 (2 rows, 2). Now: 640 (every 60, 2 rows, 1). Buses 2 → 1.

- Real, Bučovice → Rašovice (9): Bučovice, aut. st. → Rašovice, škola 12:19, 14:29, 16:21, 17:51; Bučovice, u školy → Rašovice, škola 13:36; Křižanovice, žel. st. → Rašovice, škola 15:12, 15:37, 17:02, 19:00.
- Typed, Bučovice → Rašovice (8, at the first stop of the row): 640 12:21, 13:21, 14:21, 15:21, 16:21, 17:21, 18:21, 19:21.
- Real, back (8): Rašovice, škola → Bučovice, aut. st. 12:45, 14:00, 15:50, 17:20; Rašovice, škola → Křižanovice, žel. st. 14:50, 15:20, 16:50, 18:50.
- Typed, back (8, at the first stop of the row): 640 12:50, 13:50, 14:50, 15:50, 16:50, 17:50, 18:50, 19:50.

Every 60, Bučovice :21 (real 16:21) and Rašovice :50 (real 14:50, 15:50, 16:50, 18:50). The short trips Rašovice – Křižanovice, four each way, are counted on it.

### 641

Before: 641 (2 rows, 1). Now: 641 (every 60, 2 rows, 1). Buses 1 → 1.

- Real, Bučovice → Mouřínov (5): Bučovice, u školy → Mouřínov 12:30, 14:05; Bučovice, aut. st. → Mouřínov 15:20, 16:10, 18:10.
- Typed, Bučovice → Mouřínov (8, at the first stop of the row): 641 12:10, 13:10, 14:10, 15:10, 16:10, 17:10, 18:10, 19:10.
- Real, back (5): Mouřínov → Bučovice, aut. st. 12:48, 14:38, 15:38, 16:38, 18:38.
- Typed, back (8, at the first stop of the row): 641 12:38, 13:38, 14:38, 15:38, 16:38, 17:38, 18:38, 19:38.

Every 60, Bučovice :10 and Mouřínov :38, the minutes most real trips keep. It typed one trip each way fewer than the real five.

### 643

Before: 643 (8 rows, 1), 643 Nesovice (6 rows, 1). Now: 643 (every 60, 2 rows, 2). Buses 2 → 2.

- Real, Bučovice → Brankovice (7): Bučovice, aut. st. → Brankovice, škola 12:06; Bučovice, u školy → Nevojice, točna 12:30; Bučovice, u školy → Nesovice, žel. st. 13:25; Bučovice, u školy → Brankovice, škola 14:01; Bučovice, u školy → Chvalkovice 15:01; Bučovice, aut. st. → Hvězdlice, Nové Hvězdlice 16:06; Bučovice, aut. st. → Brankovice, motorest 18:06.
- Typed, Bučovice → Brankovice (8, at the first stop of the row): 643 12:01, 13:01, 14:01, 15:01, 16:01, 17:01, 18:01, 19:01.
- Real, back (8): Nesovice, žel. st. → Bučovice, u školy 12:20, 14:42; Nevojice, točna → Bučovice, u školy 12:46; Brankovice, škola → Bučovice, u školy 13:05; Brankovice, škola → Bučovice, aut. st. 15:00; Chvalkovice → Nesovice, žel. st. 15:50; Hvězdlice, Nové Hvězdlice → Nesovice, žel. st. 16:55; Nesovice, žel. st. → Bučovice, aut. st. 18:35.
- Typed, back (8, at the first stop of the row): 643 12:05, 13:05, 14:05, 15:05, 16:05, 17:05, 18:05, 19:05.

Every 60 the whole way holds the trips to Nesovice, Hvězdlice and Chvalkovice too: Bučovice, autobusová stanice :06 (real 12:06, 14:06, 15:06, 16:06, 18:06), Brankovice :05 (real 13:05; Nesovice :35 as the real 18:35). 56 + 49 minutes and waits of 8 and 7 make exactly 2 buses. Every bus calls at Brankovice, motorest on the way to škola (only the real 18:06 does, and it ends there).

### 650

Before: 651 + 650 (8 rows, 1), 650 (8 rows, 2). Now: 651 + 650 (every 480, 4 rows, 1), 650 (every 120, 2 rows, 1), 650 Nesovice (every 120, 2 rows, 1). Buses 3 → 3.

- Real, towards Koryčany (6): Nesovice, žel. st. → Koryčany, závod 13:22; Nesovice, žel. st. → Nemotice 14:22; Bohdalice-Pavlovice, Bohdalice → Koryčany, náměstí 14:56, 16:56; Nesovice, žel. st. → Koryčany, náměstí 16:22; Nemotice, žel. st. → Koryčany, náměstí 18:31.
- Typed, towards Koryčany (9, at the first stop of the row): 650 Nesovice 12:22, 14:22, 16:22, 18:22; 650 12:56, 14:56, 16:56, 18:56; 651 + 650 13:22.
- Real, back (8): Koryčany, náměstí → Nesovice, žel. st. 12:00, 16:00, 17:20; Koryčany, náměstí → Bohdalice-Pavlovice, Bohdalice 13:20; Koryčany, závod → Bohdalice-Pavlovice, Bohdalice 14:17; Nemotice → Nesovice, žel. st. 14:32; Nesovice, žel. st. → Bohdalice-Pavlovice, Bohdalice 16:39; Koryčany, náměstí → Nemotice, žel. st. 18:20.
- Typed, back (9, at the first stop of the row): 650 12:00, 14:00, 16:00, 18:00; 650 Nesovice 13:20, 15:20, 17:20, 19:20; 651 + 650 14:17.

Two lines every 120, one after the other: Bohdalice – Koryčany at the real 14:56, 16:56 and 12:00, 16:00, Nesovice – Koryčany at the real 14:22, 16:22 and 13:20, 17:20. Between Nesovice and Koryčany that is a bus every hour towards Koryčany. 651 + 650 keeps the block and the next trip of the same bus (Koryčany, závod 14:17).

### 651

Before: 651 (8 rows, 1). Now: 651 (every 60, 2 rows, 1), 651 Střílky (every 480, 4 rows, 1). Buses 1 → 2.

- Real, Nesovice → Kožušice / Střílky (7): Nesovice, žel. st. → Dobročkovice 12:29; Nesovice, žel. st. → Brankovice, škola 13:44; Nesovice, žel. st. → Střílky, náměstí 13:49, 16:24; Nesovice, žel. st. → Kožušice, točna 15:29, 17:19, 19:19.
- Typed, Nesovice → Kožušice / Střílky (10, at the first stop of the row): 651 12:19, 13:19, 14:19, 15:19, 16:19, 17:19, 18:19, 19:19; 651 Střílky 13:49, 16:24.
- Real, back (6): Dobročkovice → Nesovice, žel. st. 12:38; Brankovice, škola → Nesovice, žel. st. 13:05, 14:03; Střílky, náměstí → Nesovice, žel. st. 14:57; Kožušice, točna → Nesovice, žel. st. 15:55, 18:05.
- Typed, back (10, at the first stop of the row): 651 12:55, 13:55, 14:55, 15:55, 16:55, 17:55, 18:55, 19:55; 651 + 650 13:05; 651 Střílky 14:57.

Kožušice every 60 with 1 bus, Nesovice :19 (real 17:19, 19:19) and Kožušice :55 (real 15:55); by Brankovice, škola out, as the real 15:29. The short trips to Dobročkovice and Brankovice are counted on it. Střílky keeps its three real trips on their own roads, the 16:24 without škola, and an empty run back after it. The 14:03 from Brankovice, škola has no slot of its own (off before too).

### 741 and 742

Before: 741 + 742 (8 rows, 1), 741 + 742 B (7 rows, 1). Now: 741 + 742 (every 60, 2 rows, 1), 741 + 742 Pustiměřská (every 480, 2 rows, 1), 741 + 742 autobusové nádraží (every 480, 3 rows, 1). Buses 2 → 3.

**741**

- Real, to the factories (8): Vyškov, poliklinika → Vyškov, Fritzmeier 12:10, 14:40, 15:10, 15:40, 16:20; Vyškov, poliklinika → Vyškov, Pustiměřská 13:15; Vyškov, aut. nádr. → Vyškov, Pustiměřská 13:40; Vyškov, poliklinika → Vyškov, Remagg 17:15.
- Typed, to the factories (10, at the first stop of the row): 741 + 742 12:10, 13:10, 14:10, 15:10, 16:10, 17:10, 18:10, 19:10; 741 + 742 Pustiměřská 13:15; 741 + 742 autobusové nádraží 13:40.

Every 60 at poliklinika :10 and Fritzmeier :40, the minutes of the real round from 10:10 to 12:40, one bus. The four trips to and from Pustiměřská around 14:00 are exact, on their own roads: poliklinika 13:15 with the 14:12, the bus station 13:40 with the 14:25 and an empty run back to the bus station, one bus each. No vehicle block links 741 and 742, everyone changes; joined the three lines need 3 buses, apart 6, each running back empty.

**742**

- Real, from the factories (8): Vyškov, Fritzmeier → Vyškov, poliklinika 12:40, 15:10, 15:40, 16:10, 17:10; Vyškov, Pustiměřská → Vyškov, poliklinika 14:12, 14:25; Vyškov, Remagg → Vyškov, poliklinika 17:42.
- Typed, from the factories (10, at the first stop of the row): 741 + 742 12:40, 13:40, 14:40, 15:40, 16:40, 17:40, 18:40, 19:40; 741 + 742 Pustiměřská 14:12; 741 + 742 autobusové nádraží 14:25.

On the lines of 741.

### 743

Before: 743 (2 rows, 2). Now: 743 (every 60, 2 rows, 1). Buses 2 → 1.

- Real, the bus station → poliklinika (8): Vyškov, aut. nádr. → Vyškov, poliklinika 12:24, 13:14, 14:04, 14:54, 15:44, 16:24, 17:24, 18:24.
- Typed, the bus station → poliklinika (8, at the first stop of the row): 743 12:24, 13:24, 14:24, 15:24, 16:24, 17:24, 18:24, 19:24.
- Real, back (6): Vyškov, poliklinika → Vyškov, aut. nádr. 12:50, 13:40, 14:30, 15:20, 16:10, 16:50.
- Typed, back (8, at the first stop of the row): 743 12:50, 13:50, 14:50, 15:50, 16:50, 17:50, 18:50, 19:50.

Every 60, the bus station :24 (real 12:24, 16:24, 17:24, 18:24) and poliklinika :50 (real 12:50, 16:50), with 1 bus.

### 744

Before: 744 (8 rows, 1). Now: 744 (every 480, 4 rows, 1), 744 VTÚPV (every 480, 4 rows, 1). Buses 1 → 2.

- Real, towards Dědice / VTÚPV (4): Vyškov, Na vyhlídce → Vyškov, Dědice, kasárna 13:00, 15:50; Vyškov, Fritzmeier → Vyškov, Dědice, kasárna 14:10; Vyškov, Na vyhlídce → Vyškov, VTÚPV 15:05.
- Typed, towards Dědice / VTÚPV (4, at the first stop of the row): 744 13:00, 14:10; 744 VTÚPV 15:05, 15:50.
- Real, back (4): Vyškov, Dědice, kasárna → Vyškov, Fritzmeier 13:25; Vyškov, Dědice, kasárna → Vyškov, Na vyhlídce 14:35, 16:10; Vyškov, VTÚPV → Vyškov, Na vyhlídce 15:30.
- Typed, back (4, at the first stop of the row): 744 13:25, 14:35; 744 VTÚPV 15:30, 16:10.

All eight trips exact, on their own roads: two rounds of four rows, 1 bus each. As pairs of ends (Dědice, VTÚPV, Fritzmeier) they would be three lines with 3 buses, against 1 before.

## Second pass: lines thinner than the timetable

`audit/thin_both.py` compares the smaller real direction with the typed departures, stretch by stretch. Busiest stretch of each line it listed, and of 107, 641, 751 and 754, one trip short:

| Line | Busiest stretch | Real | Typed before | Typed now | Buses |
|---|---|---|---|---|---|
| 107 | Rousínov, aut. st. – Brno, Tržní | 17 / 21 | 16 / 12 | 20 / 17 | 5 → 3 |
| 166 | Brankovice, obecní úřad – Nemochovice | 4 / 6 | 3 / 3 | 9 / 9 | 2 → 3 |
| 167 | Senetářov, MŠ – Senetářov, Jednota | 9 / 9 | 8 / 8 | 16 / 16 | 3 → 3 |
| 610 | Otnice, dělnický dům – Otnice, hostinec u Marků | 15 / 18 | 10 / 10 | 20 / 20 | 3 → 4 |
| 631 | Velešovice, u hřiště – Velešovice, obecní úřad | 11 / 10 | 8 / 9 | 12 / 13 | 5 → 6 |
| 640 | Rašovice, škola – Rašovice, u křížku | 8 / 9 | 4 / 4 | 8 / 8 | 2 → 1 |
| 641 | Bučovice, aut. st. – Bučovice, garáže ČSAD | 5 / 5 | 4 / 4 | 8 / 8 | 1 → 1 |
| 743 | Vyškov, žel. st. – Vyškov, aut. nádr. | 7 / 8 | 5 / 5 | 8 / 8 | 2 → 1 |
| 751 | Lysovice, obecní úřad – Lysovice, kulturní dům | 5 / 5 | 4 / 4 | 8 / 8 | 2 → 1 |
| 752 | Prusy-Boškůvky, Moravské Prusy, křižovatka – Prusy-Boškůvky, Boškůvky | 7 / 7 | 5 / 5 | 16 / 16 | 3 → 1 |
| 754 | Orlovice – Moravské Málkovice, u koupaliště | 8 / 9 | 7 / 8 | 9 / 10 | 3 → 2 |

`thin_both.py` lists no line any more. Lines left as they are, real and typed departures of the whole line 12:00 – 20:00 each way:

| Line | Real | Typed | Why left |
|---|---|---|---|
| 156 | 8 / 10 | 9 / 8 | the main road has as many buses as the timetable; three short trips Bohdalice – Vyškov run one way only |
| 602 | 13 / 9 | 12 / 8 | one short each way between Rousínov and Bučovice (9 and 10 real, 8 and 9 typed); a line of its own would take a bus |
| 630 | 17 / 18 | 11 / 11 | short hops around Slavkov, Křenovice and Lovčičky; no stretch is more than one short each way (Slavkov, MEZ – Cutisín 10 and 11 real, 9 and 9 typed: the round Slavkov – Němčany 13:56 / 14:12) |
| 632 | 2 / 2 | 1 / 2 | Bučovice, u školy 13:29 has no slot, one way only |
| 983 | 2 / 1 | 1 / 1 | Vyškov 16:50 has no slot, one way only; 753 runs the same road every hour |

Single trips on side roads without a slot, every stop on another line: 640, 641 and 644 by Bučovice, zdravotní středisko and from u školy, 753 by Medlovice, 754 by Chvalkovice na Hané, 166 to Brankovice, motorest.

## Audit flags

- `audit-step4.md`, `audit-claims.txt` 1, and the flags of the redesigned lines in `audit-passing.txt`: slots of the interval lines more than 3 minutes from a real departure, and the real trips between them. That is the bent form; the tables above give its size, and the counts each way hold. The 630 and 156 slots are on To check since 18 Dec.
- `audit-claims.txt` 2: five real trips under two slots: 730 EDP 18:20 and 732 Kroužek 13:45 (one bus, two rows), 754 Vyškov 13:18, which also passes Ivanovice in a slot of 754, 620 14:24 and 16:40 (the joined line and the hourly line).
- `audit-path.txt`: 1 slot, 631 Slavkov 13:37: it goes by Nouzka instead of nemocnice in Vyškov.
- `audit-branch.txt`: 631 as before; 651, whose stretch to Brankovice the Střílky trips use too (they have their own line); "beyond" on 650 Nesovice and 741 + 742: trips that run on to Bohdalice and to Pustiměřská, which another line of the card carries; and on 640: the 13:36 starts at Bučovice, u školy, 5 minutes before the bus station.
- `audit-passing.txt`: 630, 602 and 156 are as before (lines not redesigned).

## Thin places corrected

After the audit of thin stretches (`registers/JMK/2026-12-22/thin_audit.md`). For the lines named here this section replaces what the sections above say (the rows "156", "602", "632" and "983" of "Lines left as they are" no longer hold). Counts are the buses of this page on the stretch, 12:00-20:00, there / back. The 227 trips of 156, 602, 620, 631, 632, 640 and 983 were compared with the export of 11 Dec, stop by stop: all the same.

Simutrans lines 60 → 62, buses 86 → 87.

| Gap | Stretch | Real | Typed before | Typed now | Done | Buses |
|---|---|---|---|---|---|---|
| 20 | Kučerov - Hlubočany | 10 / 8 | 8 / 9 | 10 / 12 | 156 every 45 instead of every 60 | 0 |
| 22 | Slavkov - Nížkovice | 10 / 8 | 9 / 8 | 11 / 10 | new line 631 Kobeřice | +1 |
| 22 | Nížkovice - Kobeřice | 10 / 7 | 9 / 8 | 11 / 10 | the same line | |
| 31 | Letonice - Dražovice | 9 / 10 | 8 / 9 | 10 / 11 | new line 602 Rousínov | +1 |
| 32 | Křižanovice - Hodějice | 2 / 2 | 1 / 2 | 2 / 3 | 632 with two trips each way | -1 |
| section 3 | Slavkov, railway station - bus station | 21 / 17 | 17 / 17 | 27 / 19 | 620 back by the railway station, as its 19:40 | 0 |
| section 3 | Bučovice, zdravotní středisko - jatky | 5 / 2 | 0 / 0 | 8 / 8 | 640 by zdravotní středisko both ways, as its 12:19 and 12:45 | 0 |
| one short | Rybníček - Medlovice, rozcestí | 11 / 7 | 10 / 9 | 11 / 10 | 983 also at Vyškov 16:50 | 0 |

Why this form:

- 156: every 60 with its real minutes and a line for the three buses from Bohdalice needs 3 buses; every 45 has eleven trips each way with the 2 it has. The bus stands only 2 and 3 minutes at the ends (41 + 44 minutes in 90): the tightest line of the page. Mean wait Hlubočany → Vyškov 28 → 22 minutes (really 30); Vyškov → Bohdalice, with 166, 15 → 17 (really 29), as it leaves 2 minutes before 166 three times in the afternoon; no other offset is better by more than a minute, and :05 keeps the most real minutes.
- 602 Rousínov: Bučovice 13:32 and 15:30, Rousínov 14:01 and 20:59 (725602/72, 727602/34, 725602/75, 725602/83), all real. The road and the 28 minutes to Rousínov are those of the 13:32: without Bučovice, zdravotní středisko and Podbřežice, village, where the longer trips call (727602/22 and /28, 34 to 35 minutes, which would miss the 14:01). Both keep more buses than in reality (640; 602 every hour). The turn at Rousínov 14:00 → 14:01 is the real bus's: the IDS JMK feed of 28 Sep gives the 13:27 a departure at 14:01 at its last stop.
- 631 Kobeřice: Slavkov 13:51 (728631/60), Kobeřice 6:18 and 19:38 (727631/131, 728631/31) are real. Slavkov 15:29 is the real 15:27 (728631/20, through from Vyškov 14:44) 2 minutes later: 631 Slavkov arrives at 15:27, and here people change. 631 Slavkov lengthened to Nížkovice would stay at 1 bus, but its way back would leave Slavkov 4 to 14 minutes before the hourly 631.
- 632: 14:50 → 14:52 at Slavkov, so one bus does both trips.

What stays short, `oneway_check.py` 53 → 31 rows:

| Rows | Reason |
|---|---|
| Brno - Rousínov - Vyškov (5 rows, one to five short) | the 107 that stay at Vyškov (card) |
| Bučovice, u školy → dům mládeže, 11 → 8 | school buses start at the bus station here (To check) |
| Vyškov, Tyršova → Marchanice, 4 → 1 | three shift buses around 14:00 (To check) |
| Dědice, náměstí Svobody → kasárna, 23 → 21 | 750 leaves Vyškov 18 times as in reality; one real bus left before noon, one of ours passes after 20:00 |
| 610 Bohumilice, 2 → 0 | 541 (Left out) |
| 630 between Slavkov, poliklinika and Hodějice (4 rows) and Křenovice → Šaratice, 640 Křižanovice → Rašovice, 651 Brankovice, škola 14:03 | one bus short, named in To check |
| Šaratice → Hostěrádky, 11 → 10 | the 630 of 15:56, off the pattern (card of 630) |
| 750 Rychtářov → Studnice, 6 → 5 | the first real one left Vyškov before noon |
| the other rows | single trips on side roads: 641 by the garages 12:30 and 12:48; 166 from motorest 12:31; 167 Senetářov 12:41; 602 from u školy 12:57; 753 Pačlavice 12:59 (2 rows) and Vyškov 14:09; 754 Orlovice 15:30 (2 rows); 644 13:38 by u školy; 650 Nesovice 16:39; 731 Olšany 18:07 |

`thin_both.py` lists nothing. `settle_check.py`: the 107 rows, 610 at Klobouky, and 750 at Dědice (the check leaves out the buses that call at stops of Vyškov again after Dědice; all three 750 lines pass it, 18 each way). `spacing_check.py`: 630 + 610 Lovčičky (the wait is shorter than the real one) and 167 + 157 (Blanensko; no shift shortens it by 3 minutes), both as before. `double_check.py`: nothing on this page. `simplify_check.py` against the published page: over the limit 0, stops lost 0; nine trips of 156 are 12 to 20 minutes from a trip now, the price of every 45.

## 754 by Chvalkovice na Hané (23 Dec 2026)
Two real buses call at Chvalkovice na Hané (754/503 at 13:48, 754/10 at 15:57), one was typed (audit/share_check.py). 754 every 60 now ends its way back with the round of 754/10: Ivanovice, aut.st. – Chvalkovice – aut.st., 7 minutes. Orlovice moves from :05 to :55 (54), round 19 + 5 + 26 + 10 = 60, 1 bus as before; the exact 17:05 goes. Ivanovice :31 stays.

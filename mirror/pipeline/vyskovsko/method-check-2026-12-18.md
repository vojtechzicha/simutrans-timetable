# Method check, Vyškovsko, 18 Dec 2026 (bus schedule method v4, joined-lines rule of 18 Dec 2026)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026 (the town lines 815741 – 815744 are in the bus export too). Every licence of `scope.json` was read from the version valid on the day; each line's trips (all its licences: IDS JMK lines are run by up to five operators, one licence each) equal `scope.json`. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00. A line with no repeating minute in the afternoon is typed as its real trips on one 480-minute cycle (Step 8: a one-bus sequence becomes a circuit on a period that holds it; every slot of the afternoon a real trip). Where an hourly pattern would type a slot with no bus, or a trip a joined line types, the line is typed as its real trips the same way, except 630 and 156, whose every-60 patterns pass Step 4 with fewer or the same buses: their no-bus slots are on To check (review of 18 Dec).

## Summary

- 34 lines: 32 cards with Simutrans lines, 732 and 742 on the cards of 731 and 741. 47 Simutrans lines, 73 buses; 41 of them are typed as real trips on a 480 cycle.
- 219 timed legs: 219 pass Step 4, none fails.
- Claims check (`scripts/claims_check.py`, `audit-claims.txt`): typed slots 13:00 – 19:00 with no real trip within 3 min: 5 (630 Hodějice 17:47, Lovčičky 13:44 and 17:44; 156 18:05 and 18:06: the To check items; 630 Hodějice 18:47 is on To check too, its Šaratice slot 19:31 being a bus that starts at Slavkov); real trips typed by two legs: 0.
- Coverage: 308 stops served 13:00-19:00, 306 on a line here; Holubice, nadjezd, Klobouky u Brna, Bohumilice are on lines 106 and 541 of the Břeclavsko · Hodonínsko sheet (see 602, 610).
- branch_check: 1 flag (631); path_check: 1 slots (752); passing_check: EACH WAY on 750, 753, 610, 630, 640, 167; ONE WAY on 602, 107, 166, 156. Each is explained under its line.
- The longest stop list has 250 entries (750; the limit is 255).
- To check (owner checks): 630 and 156 slots with no bus, each with its other option. Every other choice is settled by a rule.

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 107 | 480 | 5 | 3 | 8 (from 14:10) | 42 |
| 602 + 730 + 107 | 480 | 3 | 1.5 | 4.5 (from 13:40) | 35 |
| 730 + 107 | 480 | 2 | 1.62 | 4.5 (from 13:40) | 40 |
| 730 EDP | 480 | 1 | 0.25 | 4.5 (from 13:40) | 4 |
| 602 | 60 | 3 | 2 | 4.5 (from 13:40) | 70 |
| 631 | 60 | 3 | 2 | 6 (from 13:00) | 63 |
| 631 + 602 | 480 | 1 | 0.38 | 6 (from 13:00) | 30 |
| 631 + 601 | 480 | 1 | 0.62 | 6 (from 13:00) | 63 |
| 601 | 480 | 2 | 1.5 | 2.5 (from 13:00) | 33 |
| 601 + 632 | 480 | 1 | 0.38 | 2.5 (from 13:00) | 45 |
| 632 | 480 | 1 | 0.25 | 1.5 (from 13:00) | 21 |
| 630 + 620 | 480 | 1 | 1.12 | 2.5 (from 13:30) | 25 |
| 620 + 630 | 480 | 1 | 0.62 | 2.5 (from 13:30) | 27 |
| 630 | 60 | 3 | 2 | 8 (from 13:10) | 71 |
| 630 + 611 | 480 | 2 | 0.88 | 8 (from 13:10) | 17 |
| 611 | 480 | 2 | 1.62 | 4 (from 14:00) | 30 |
| 610 | 60 | 2 | 2 | 7 (from 14:00) | 35 |
| 610 :56 | 480 | 2 | 0.75 | 7 (from 14:00) | 35 |
| 720 | 60 | 1 | 2 | 2 (from 13:00) | 14 |
| 731 + 732 | 480 | 1 | 2.12 | 4 (from 13:00) | 20 |
| 731 Olšany | 480 | 1 | 1 | 4 (from 13:00) | 26 |
| 750 | 480 | 2 | 2.25 | 6 (from 15:40) | 47 |
| 756 | 480 | 1 | 1 | 2.5 (from 13:00) | 41 |
| 756 + 750 | 480 | 1 | 0.88 | 2.5 (from 13:00) | 40 |
| 957 | 480 | 1 | 0.38 | 0.5 (from 13:00) | 27 |
| 751 | 480 | 1 | 1 | 2 (from 13:40) | 20 |
| 752 | 480 | 2 | 1.25 | 3 (from 13:50) | 28 |
| 753 + 754 | 480 | 2 | 1.38 | 5 (from 13:40) | 38 |
| 754 | 480 | 2 | 1.5 | 4 (from 13:50) | 19 |
| 754 Vyškov | 480 | 1 | 0.25 | 4 (from 13:50) | 52 |
| 983 | 480 | 1 | 0.25 | 1 (from 13:00) | 29 |
| 156 | 60 | 2 | 2 | 3.5 (from 13:00) | 44 |
| 166 | 480 | 1 | 0.5 | 3 (from 14:00) | 53 |
| 156 + 166 | 480 | 1 | 0.5 | 3 (from 14:00) | 29 |
| 167 | 480 | 3 | 1 | 3.5 (from 13:20) | 65 |
| 640 | 480 | 1 | 1 | 3.5 (from 14:00) | 20 |
| 641 | 480 | 1 | 1 | 2 (from 13:40) | 13 |
| 644 | 480 | 1 | 1 | 2 (from 13:10) | 19 |
| 643 | 480 | 1 | 1 | 2.5 (from 13:10) | 53 |
| 643 Nesovice | 480 | 1 | 0.75 | 2.5 (from 13:10) | 45 |
| 651 + 650 | 480 | 1 | 1 | 3 (from 13:00) | 50 |
| 650 | 480 | 1 | 1 | 3 (from 13:00) | 45 |
| 651 | 480 | 1 | 1 | 2.5 (from 13:00) | 28 |
| 741 + 742 | 480 | 1 | 1 | 2 (from 14:30) | 28 |
| 741 + 742 B | 480 | 1 | 0.88 | 2 (from 14:30) | 29 |
| 743 | 480 | 2 | 1.25 | 3 (from 14:30) | 22 |
| 744 | 480 | 1 | 1 | 2.5 (from 14:00) | 22 |

## Buses that change line

IDS JMK's JDF `Navaznosti.txt` rows carry no target (type M / m, trip and stop only, empty text), so they show no continuation. The evidence is the 28 Sep 2026 IDS JMK GTFS `block_id` (the 18 Dec feed has no trips.txt): every block with a trip of a line of this sheet, workdays, the second trip leaving 12:00 – 20:00, compared trip by trip with 15 Dec (same trip numbers, the same minutes at the joining stop, the same ends): all were the same. Bus records (seznam-autobusu.cz 1 – 18 Dec, `registers/JMK/2026-12-18`) came after the design: buses on two of these lines the same day are 730/3 with 750/3, courses 166/2 with 756/1 and 741/1 with 744/2 (no times; none of these turns is modelled). No switching turn here rests on them: each joined one saves a bus.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 730 → 107 | Rousínov, autobusová stanice | blocks: 730 Vyškov 13:56, 14:30, 15:30, 16:30 → 107 14:30, 15:00, 16:00, 17:00 (3-min wait) | through: 602 + 730 + 107 (3 rounds) and the 13:56 in 730 + 107 (the 730 line, empty back from Brno) |
| 602 → 730 | Rousínov, autobusová stanice | blocks: 602 Brno 14:21, 15:21, 16:21 → 730 15:00, 16:00, 17:00 | through: 602 + 730 + 107 |
| 107 → 602 | Brno, ÚAN Zvonařka | switching: 107 arrives :23, 602 leaves :21 an hour later | joined: 3 + 1 buses against 2 + 3 apart |
| 631 → 602 | Komořany, EDP | block: 631 Vyškov 14:56 → 602 15:07 → Bučovice 15:30 | through: 631 + 602, empty back, 1 bus |
| 631 → 601 | Slavkov u Brna, autobusová stanice | block: 631 Kobeřice 14:53 → 601 15:13 → Brno | through: 631 + 601 (with the 631 13:44 and the 601 16:21 of the same bus), 1 bus |
| 601 → 632 | Slavkov u Brna, autobusová stanice | block: 601 Brno 14:51 → 632 15:25 → Bučovice | through: 601 + 632, empty back, 1 bus |
| 630 → 611, 611 → 630 | Hostěrádky-Rešov, Šaratice | blocks: 630 Slavkov 13:56, 14:56 → 611 14:22, 15:22 → Sokolnice; 611 Sokolnice 14:56, 15:56 → 630 15:08, 16:08 → Slavkov | through: 630 + 611, 2 rounds, 2 buses |
| 630 → 620 | Slavkov u Brna, autobusová stanice | block: 630 Hodějice 14:10 → 620 14:24 → Křenovice | through: 630 + 620 with that bus's 620 afternoon, 1 bus |
| 620 → 630 | Slavkov u Brna, železniční stanice | block: 620 Křenovice 18:40 → 630 18:58 → Hodějice | through: 620 + 630 with that bus's 620 trips from 16:40, 1 bus |
| 156 → 166 | Bohdalice | block: 156 Vyškov 14:35 → 166 14:58 → Brankovice, železniční stanice | through: 156 + 166 with the bus's 166 return to Vyškov, 1 bus |
| 651 → 650 | Nesovice, železniční stanice | block: 651 Brankovice 13:05 → 650 13:22 → Koryčany, závod | through: 651 + 650 with the bus's 650 afternoon, 1 bus |
| 753 → 754 | Medlovice, rozcestí 1.0 | block: 753 Vyškov 15:04 → 754 15:25 → Orlovice | through: in 753 + 754 (the 753 line, empty back) |
| 756 → 750 | Vyškov, Dědice, kasárna | block: 756 Podivice 15:57 → 750 16:25 → Vyškov | through: 756 + 750 with that bus's 756 afternoon, 1 bus |
| 741 ⇄ 742 | poliklinika, Fritzmeier, Pustiměřská, Remagg | town lines that only run one way each | switching: joined, 1 + 1 buses against 2 + 2 apart |
| 731 → 732 → 731 | Rousínov, autobusová stanice | the 731 Vítovice bus stands 13:27 – 14:05 and 15:27 – 16:05 while 732 runs 13:40 – 14:00 and 15:45 – 15:55; same operator, no other bus | switching: joined, 1 bus against 2 |
| 151 → 610 | Sokolnice, železniční stanice | block: 151 Brno, Jírova 13:15 → Sokolnice 13:50 → 610 13:56 → Dambořice 14:31 | apart: the 151 trip is a slot of the every-60 151 (Brno-venkov), so the run-on cannot leave its line; 610 13:56 typed here, both cards name it |
| 73 → 610 | Sokolnice, železniční stanice | block: 73 Brno, Areál Slatina 15:21 → Sokolnice 15:47 → 610 15:56 → Lovčičky 16:13 | partner: Brno buses sheet (13 stops, 8) |
| 73 → 611 | Sokolnice, železniční stanice | block: 73 Areál Slatina 14:06 → Sokolnice 14:24 → 611 14:26 → Otnice, zdravotní středisko 14:56 | partner: Brno buses sheet (13 and 13 stops: a tie; with the other 73 block) |
| 166 → 156, 957 → 631 → 602, 602 → 631 → 751, 602 → 730 | Bohdalice, Vyškov, Rousínov | blocks with the second trip leaving 20:58, 21:16, 22:23, 21:00 | not modelled (outside 12:00 – 20:00) |
| 602 → 602, 630 → 630 (several), 611 → 611 | | blocks within one line (a trip split in two) | read as one trip of the line |

## Line by line

### 107 Vyškov - Rousínov - Brno

Vyškov → Brno at :16 / :46 (12:46 – 19:16; no 13:16, no 18:46; extra 14:31); Brno → Vyškov every 15 13:34 – 16:04 (no 13:19), then every 20, then 18:34, 19:34. 13:00 – 19:00 19 buses leave Brno for Vyškov against 11 back on 107 and 4 by Luleč (730 → 107 at Rousínov): timed at the rate from Vyškov (outstation rule; the reason is the counts). Every 30 would type Vyškov 13:16 and 18:46 (no bus) and Brno 16:34, 17:34 (10 min from the real buses), so the line is its real trips: one 480 line with both ends twice, Vyškov :46 with Brno :04 and Vyškov :16 with Brno :34 (16:24, 17:24 in the 20-minute hours). Off the pattern: Vyškov 14:31, Brno 13:49, 14:19, 14:49, 15:19, 15:49, 16:44, 17:44, 19:34 (passing check ONE WAY at Vyškov, garáže ČSAD). 5 buses (every 30 would need 4 with the four wrong slots).

- **107**, every 480, 5 buses, window 12:30-19:30
  - Vyškov, autobusové nádraží → Brno, ÚAN Zvonařka: ok; slots 12:46 13:46 14:46 15:46 16:46 17:46, real 12:46 13:46 14:46 15:46 16:46 17:46; exact / within 3 / all 6 / 6 / 6; 42 min; typed 45 225 285 345 405 465
  - Brno, ÚAN Zvonařka → Vyškov, autobusové nádraží: ok; slots 13:04 14:04 15:04 16:04 17:04 18:04, real 13:04 14:04 15:04 16:04 17:04 18:04; exact / within 3 / all 6 / 6 / 6; 42 min; typed 3 63 243 303 363 423
  - Vyškov, autobusové nádraží → Brno, ÚAN Zvonařka: ok; slots 14:16 15:16 16:16 17:16 18:16 19:16, real 14:16 15:16 16:16 17:16 18:16 19:16; exact / within 3 / all 6 / 6 / 6; 42 min; typed 15 75 135 315 375 435
  - Brno, ÚAN Zvonařka → Vyškov, autobusové nádraží: ok; slots 13:34 14:34 15:34 16:24 17:24 18:34, real 13:34 14:34 15:34 16:24 17:24 18:34; exact / within 3 / all 6 / 6 / 6; 42 min; typed 23 93 273 333 393 443

### 730 Vyškov - Luleč - Nemojany - Tučapy - Komořany - Rousínov

Vyškov ↔ Rousínov by Luleč about every 30. Blocks (28 Sep, same trips on 15 Dec): 730 Vyškov 13:56, 14:30, 15:30, 16:30 → 107 at Rousínov; 602 Brno 14:21, 15:21, 16:21 → 730 at Rousínov. The three 602 → 730 rounds and the 730 → 107 rounds 14:30 – 16:30 form one circuit with a switching turn at Brno (107 arrives :23, 602 leaves :21 an hour later): 3 buses joined, 2 + 3 apart, so kept. The 13:56 → 107 bus and the other 730 trips (Vyškov 13:26, 15:00, 17:00, 17:30, 18:00; Rousínov 13:00, 14:00, 15:30, 17:30, 18:30) are one line of two buses as they run, with an empty run Brno → Vyškov after the 14:53 (review of 18 Dec: as two lines they needed 3). Rousínov, EDP (only 730 serves it) gets its 14:35 / 14:45 round as a 1-bus line; the 18:15 out is off the pattern and its bus comes back as the 18:30. Through legs at Rousínov are timed (3 – 4 min wait).

- **602 + 730 + 107**, every 480, 3 buses, window 14:00-17:30
  - Brno, ÚAN Zvonařka → Rousínov, autobusová stanice (as 602): ok; slots 14:21 15:21 16:21, real 14:21 15:21 16:21; exact / within 3 / all 3 / 3 / 3; 35 min; typed 320 380 440
  - Rousínov, autobusová stanice → Vyškov, autobusové nádraží: ok; slots 15:00 16:00 17:00, real 15:00 16:00 17:00; exact / within 3 / all 3 / 3 / 3; 27 min; typed 359 419 479
  - Vyškov, autobusové nádraží → Rousínov, autobusová stanice: ok; slots 14:30 15:30 16:30, real 14:30 15:30 16:30; exact / within 3 / all 3 / 3 / 3; 27 min; typed 329 389 449
  - Rousínov, autobusová stanice → Brno, ÚAN Zvonařka (as 107): ok; slots 15:00 16:00 17:00, real 15:00 16:00 17:00; exact / within 3 / all 3 / 3 / 3; 23 min; typed 359 419 479
- **730 + 107**, every 480, 2 buses, window 12:00-19:30
  - Rousínov, autobusová stanice → Vyškov, autobusové nádraží: ok; slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 1; 27 min; typed 239
  - Vyškov, autobusové nádraží → Rousínov, autobusová stanice: ok; slots 13:56, real 13:56; exact / within 3 / all 1 / 1 / 1; 31 min; typed 295
  - Rousínov, autobusová stanice → Brno, ÚAN Zvonařka (as 107): ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 1; 23 min; typed 329
  - Brno, ÚAN Zvonařka → Vyškov, autobusové nádraží: not timed (empty, no passengers), 40 min
  - Vyškov, autobusové nádraží → Rousínov, autobusová stanice: ok; slots 17:00, real 17:00; exact / within 3 / all 1 / 1 / 1; 27 min; typed 479
  - Rousínov, autobusová stanice → Vyškov, autobusové nádraží: ok; slots 17:30, real 17:30; exact / within 3 / all 1 / 1 / 1; 27 min; typed 29
  - Vyškov, autobusové nádraží → Rousínov, autobusová stanice: ok; slots 18:00, real 18:00; exact / within 3 / all 1 / 1 / 1; 27 min; typed 59
  - Rousínov, autobusová stanice → Vyškov, autobusové nádraží: ok; slots 18:30, real 18:30; exact / within 3 / all 1 / 1 / 1; 27 min; typed 89
  - Vyškov, autobusové nádraží → Rousínov, autobusová stanice: ok; slots 13:26, real 13:26; exact / within 3 / all 1 / 1 / 1; 31 min; typed 265
  - Rousínov, autobusová stanice → Vyškov, autobusové nádraží: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 1; 27 min; typed 299
  - Vyškov, autobusové nádraží → Rousínov, autobusová stanice: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 1; 27 min; typed 359
  - Rousínov, autobusová stanice → Vyškov, autobusové nádraží: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 1; 27 min; typed 389
  - Vyškov, autobusové nádraží → Rousínov, autobusová stanice: ok; slots 17:30, real 17:30; exact / within 3 / all 1 / 1 / 1; 27 min; typed 29
- **730 EDP**, every 480, 1 bus, window 12:00-19:30
  - Rousínov, autobusová stanice → Rousínov, EDP: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 4 min; typed 334
  - Rousínov, EDP → Rousínov, autobusová stanice: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 1; 4 min; typed 344

### 602 Brno - Velešovice - Rousínov - Komořany - Podbřežice - Letonice - Bučovice

Brno → Bučovice :51 hourly (13:51 – 18:51), Bučovice → Brno :02 read at the bus station (13:02 and 14:00 start at u školy). Every 60, 3 buses. Approximate (on the card): the 18:02 ends at Rousínov (the game bus goes on to Brno), 19:02 has no bus. Brno – Rousínov shorts are on 730; Komořany 15:07 → Bučovice is 631 + 602. Passing check ONE WAY at Bučovice, dům mládeže: the u školy starts (12:57, 13:27, 13:50). Holubice, nadjezd (only the 12:57 of 602 here, by Velešovice, u hřiště) is on line 106 of the Břeclavsko · Hodonínsko sheet, 18 buses 13:00 – 19:00; the shared coverage check cannot read that sheet, so the stop carries that reason.

- **602**, every 60, 3 buses, window 15:30-17:30
  - Brno, ÚAN Zvonařka → Bučovice, autobusová stanice: ok; slots 15:51 16:51, real 15:51 16:51; exact / within 3 / all 10 / 10 / 14; 70 min; typed 50
  - Bučovice, autobusová stanice → Brno, ÚAN Zvonařka: ok; slots 16:02 17:02, real 16:02 17:02; exact / within 3 / all 8 / 11 / 16; 70 min; typed 1

### 631 Kobeřice - Nížkovice - Heršpice - Slavkov u Brna - Rousínov - Vyškov

Vyškov :14 hourly and Kobeřice → Vyškov passing Slavkov, autobusová stanice at :13 (read at that knot): every 60, 3 buses. Approximate (on the card): Kobeřice 17:48 has no bus (the 18:13 starts at Slavkov), the 19:14 is the 19:15 that ends at Slavkov. Blocks: Vyškov 14:56 → Komořany → 602 → Bučovice (631 + 602, empty back, 1 bus) and Kobeřice 14:53 → Slavkov → 601 15:13 → Brno; that bus comes as the 13:44 from Vyškov and goes back as the next 601 (Brno 16:21), then empty to Vyškov (631 + 601, 1 bus). Off: Vyškov 14:44 (Kobeřice 13:00 – 19:00: 8 arrive, 5 leave for Vyškov, 1 for Slavkov) and the shorts at Slavkov. Branch check: the 13:37 from Slavkov, poliklinika read at the knot (a short).

- **631**, every 60, 3 buses, window 13:30-15:30
  - Vyškov, autobusové nádraží → Kobeřice, pohostinství: ok; slots 14:14 15:14, real 14:14 14:44 15:14; exact / within 3 / all 9 / 11 / 14; 63 min; typed 13
  - Kobeřice, pohostinství → Vyškov, autobusové nádraží: ok; slots 13:48 14:48, real 13:48 14:48; exact / within 3 / all 12 / 12 / 17; 58 min; typed 47
- **631 + 602**, every 480, 1 bus, window 12:00-19:30
  - Vyškov, autobusové nádraží → Komořany, EDP: ok; slots 14:56, real 14:56; exact / within 3 / all 1 / 1 / 1; 11 min; typed 355
  - Komořany, EDP → Bučovice, autobusová stanice: not timed (on at once from Komořany), 23 min
  - Bučovice, autobusová stanice → Vyškov, autobusové nádraží: not timed (empty, no passengers), 30 min
- **631 + 601**, every 480, 1 bus, window 12:00-19:30
  - Vyškov, autobusové nádraží → Kobeřice, pohostinství: ok; slots 13:44, real 13:44; exact / within 3 / all 1 / 1 / 1; 63 min; typed 283
  - Kobeřice, pohostinství → Slavkov u Brna, autobusová stanice: ok; slots 14:53, real 14:53; exact / within 3 / all 1 / 1 / 1; 14 min; typed 352
  - Slavkov u Brna, autobusová stanice → Brno, ÚAN Zvonařka (as 601): ok; slots 15:13, real 15:13; exact / within 3 / all 1 / 1 / 1; 33 min; typed 372
  - Brno, ÚAN Zvonařka → Slavkov u Brna, poliklinika (as 601): ok; slots 16:21, real 16:21; exact / within 3 / all 1 / 1 / 1; 35 min; typed 440
  - Slavkov u Brna, poliklinika → Vyškov, autobusové nádraží: not timed (empty, no passengers), 30 min

### 601 Slavkov u Brna - Holubice - Brno

Slavkov → Brno :13 (12:13 – 17:13, 18:43), Brno → Slavkov :21 (12:21, 13:11, 14:21, 15:21, 17:21, 18:21). The 15:13 is the 631 + 601 bus and the 16:21 its way back, the 14:51 runs on as 632: every 60 would type them twice, so the rest is typed as it runs (Step 5, the variant takes its hour): 6 and 6, 2 buses, exact.

- **601**, every 480, 2 buses, window 12:00-19:30
  - Slavkov u Brna, autobusová stanice → Brno, ÚAN Zvonařka: ok; slots 12:13 13:13 14:13 16:13 17:13 18:43, real 12:13 13:13 14:13 16:13 17:13 18:43; exact / within 3 / all 6 / 6 / 6; 33 min; typed 12 102 192 252 312 432
  - Brno, ÚAN Zvonařka → Slavkov u Brna, autobusová stanice: ok; slots 12:21 13:11 14:21 15:21 17:21 18:21, real 12:21 13:11 14:21 15:21 17:21 18:21; exact / within 3 / all 6 / 6 / 6; 33 min; typed 20 80 200 250 320 380
- **601 + 632**, every 480, 1 bus, window 12:00-19:30
  - Brno, ÚAN Zvonařka → Slavkov u Brna, autobusová stanice: ok; slots 14:51, real 14:51; exact / within 3 / all 1 / 1 / 1; 33 min; typed 350
  - Slavkov u Brna, autobusová stanice → Bučovice, autobusová stanice: not timed (on at once from Slavkov), 21 min
  - Bučovice, autobusová stanice → Brno, ÚAN Zvonařka: not timed (empty, no passengers), 45 min

### 632 Bučovice - Slavkov u Brna

Six trips a day; afternoon Bučovice 14:29 → Slavkov 14:50 → back 14:50 (0-min turn, real), one bus, 480. The 15:25 is the 601 bus (601 + 632: Brno 14:51 → Slavkov 15:24 → Bučovice 15:46, empty back to Brno, 1 bus). 13:29 from u školy off (stops on the line).

- **632**, every 480, 1 bus, window 12:00-19:30
  - Bučovice, autobusová stanice → Slavkov u Brna, autobusová stanice: ok; slots 14:29, real 14:29; exact / within 3 / all 1 / 1 / 1; 21 min; typed 328
  - Slavkov u Brna, autobusová stanice → Bučovice, autobusová stanice: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 1; 21 min; typed 349

### 620 Slavkov u Brna - Vážany nad Litavou - Křenovice

Křenovice → Slavkov :40 hourly (13:40 – 18:40), Slavkov → Křenovice :24 until 15:24 then :36. Blocks: 630 Hodějice 14:10 → Slavkov 14:22 → 620 14:24, and 620 Křenovice 18:40 → Slavkov, železniční stanice 18:55 → 630 18:58 → Hodějice. The 14:24 bus then runs 620 all afternoon (0-min turns at Křenovice 14:40, 15:40); the second bus starts at Křenovice 16:40 and ends as the 18:58 to Hodějice. Each bus is one Simutrans line (630 + 620, 620 + 630), 2 buses. Typed apart (620 as its trips plus the two joins with empty returns) it needed 3 + 1. Off: Slavkov, poliklinika 13:31 and Křenovice 13:40.

- **630 + 620**, every 480, 1 bus, window 12:00-19:30
  - Hodějice, točna → Slavkov u Brna, autobusová stanice (as 630): ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 1; 12 min; typed 309
  - Slavkov u Brna, autobusová stanice → Křenovice, horní železniční stanice: ok; slots 14:24, real 14:24; exact / within 3 / all 1 / 1 / 1; 16 min; typed 323
  - Křenovice, horní železniční stanice → Slavkov u Brna, autobusová stanice: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 1; 15 min; typed 339
  - Slavkov u Brna, autobusová stanice → Křenovice, horní železniční stanice: ok; slots 15:24, real 15:24; exact / within 3 / all 1 / 1 / 1; 16 min; typed 383
  - Křenovice, horní železniční stanice → Slavkov u Brna, autobusová stanice: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 1; 15 min; typed 399
  - Slavkov u Brna, autobusová stanice → Křenovice, horní železniční stanice: ok; slots 16:36, real 16:36; exact / within 3 / all 1 / 1 / 1; 16 min; typed 455
  - Křenovice, horní železniční stanice → Slavkov u Brna, autobusová stanice: ok; slots 17:40, real 17:40; exact / within 3 / all 1 / 1 / 1; 14 min; typed 39
  - Slavkov u Brna, autobusová stanice → Křenovice, horní železniční stanice: ok; slots 18:36, real 18:36; exact / within 3 / all 1 / 1 / 1; 16 min; typed 95
  - Křenovice, horní železniční stanice → Hodějice, točna: not timed (empty, no passengers), 25 min
- **620 + 630**, every 480, 1 bus, window 12:00-19:30
  - Křenovice, horní železniční stanice → Slavkov u Brna, autobusová stanice: ok; slots 16:40, real 16:40; exact / within 3 / all 1 / 1 / 1; 14 min; typed 459
  - Slavkov u Brna, autobusová stanice → Křenovice, horní železniční stanice: ok; slots 17:36, real 17:36; exact / within 3 / all 1 / 1 / 1; 16 min; typed 35
  - Křenovice, horní železniční stanice → Slavkov u Brna, železniční stanice: ok; slots 18:40, real 18:40; exact / within 3 / all 1 / 1 / 1; 15 min; typed 99
  - Slavkov u Brna, železniční stanice → Hodějice, točna (as 630): ok; slots 18:58, real 18:58; exact / within 3 / all 1 / 1 / 1; 27 min; typed 117
  - Hodějice, točna → Křenovice, horní železniční stanice: not timed (empty, no passengers), 25 min

### 630 Hodějice - Němčany - Slavkov u Brna - Otnice - Lovčičky

Hourly through Šaratice towards Lovčičky (:31) and Otnice towards Hodějice (:50): every 60 at those timing stops passes Step 4 (review of 18 Dec), 3 buses. Slots with no bus: Šaratice 18:31 (Hodějice 17:47), Hodějice 18:47 (last real 17:58; the 19:31 at Šaratice starts at Slavkov 19:16), Otnice 13:50 and 17:50 (Lovčičky 13:44, 17:44): on To check, with the exact 480 typing (4 buses) as the other option. Southbound stop list as the 16:47 runs (straight through Slavkov; only the 12:42 and 13:37 go round the railway station loop, the 14:58 skips Němčany), Hodějice 44 min before Šaratice. Approximate at the ends (on the card): Hodějice :47 (real 12:42, 13:37, 14:58, 15:47, 16:47), 14:58 and 15:47 end at Otnice, Lovčičky 16:44 has no bus (start Otnice 16:50), 18:44 ends at Slavkov. Blocks: 630 + 611 (two rounds, 2 buses); 630 → 620 and 620 → 630 on the card of 620. Passing check EACH WAY at Slavkov, železniční stanice: the Slavkov – Němčany – Hodějice shuttles, Křenovice – Šaratice shorts, Hostěrádky 15:56 / 16:24 and the untimed through legs at Šaratice.

- **630**, every 60, 3 buses, window 13:50-15:50
  - Hodějice, točna → Lovčičky: ok; slots 14:47 15:47, real 14:47 15:47; exact / within 3 / all 11 / 11 / 13; 56 min; typed 46
  - Lovčičky → Hodějice, točna: ok; slots 14:44 15:44, real 14:44 15:44; exact / within 3 / all 9 / 9 / 12; 71 min; typed 43
- **630 + 611**, every 480, 2 buses, window 12:00-19:30
  - Slavkov u Brna, autobusová stanice → Hostěrádky-Rešov: ok; slots 13:56 14:56, real 13:56 14:56; exact / within 3 / all 2 / 2 / 2; 17 min; typed 295 355
  - Hostěrádky-Rešov → Sokolnice, železniční stanice (as 611): ok; slots 14:22 15:22, real 14:22 15:22; exact / within 3 / all 2 / 2 / 2; 9 min; typed 321 381
  - Sokolnice, železniční stanice → Šaratice (as 611): ok; slots 14:56 15:56, real 14:56 15:56; exact / within 3 / all 2 / 2 / 2; 12 min; typed 355 415
  - Šaratice → Slavkov u Brna, autobusová stanice: not timed (on at once from Šaratice), 16 min

### 611 Sokolnice - Šaratice - Milešovice - Otnice - Lovčičky

Sokolnice → Milešovice :26 hourly (14:26 and 15:26 on to Otnice), back from Milešovice :39 (Otnice 13:31, 15:31, 16:31 start there). Typed with their real ends (review of 18 Dec): one line of two buses, with an 8-min empty run Milešovice → Otnice to the 15:31; stop lists as each trip runs. The 14:26 is the Brno line 73 block (on the Brno buses sheet); the 13:31 from Otnice is off the pattern (it would need a third bus).

- **611**, every 480, 2 buses, window 13:00-20:00
  - Sokolnice, železniční stanice → Milešovice, hostinec Laštůvka: ok; slots 13:26, real 13:26; exact / within 3 / all 1 / 1 / 1; 22 min; typed 265
  - Milešovice, hostinec Laštůvka → Sokolnice, železniční stanice: ok; slots 14:39, real 14:39; exact / within 3 / all 1 / 1 / 1; 22 min; typed 338
  - Sokolnice, železniční stanice → Otnice, zdravotní středisko: ok; slots 15:26, real 15:26; exact / within 3 / all 1 / 1 / 1; 30 min; typed 385
  - Otnice, zdravotní středisko → Sokolnice, železniční stanice: ok; slots 16:31, real 16:31; exact / within 3 / all 1 / 1 / 1; 30 min; typed 450
  - Sokolnice, železniční stanice → Milešovice, hostinec Laštůvka: ok; slots 17:26, real 17:26; exact / within 3 / all 1 / 1 / 1; 22 min; typed 25
  - Milešovice, hostinec Laštůvka → Sokolnice, železniční stanice: ok; slots 18:39, real 18:39; exact / within 3 / all 1 / 1 / 1; 22 min; typed 98
  - Sokolnice, železniční stanice → Milešovice, hostinec Laštůvka: ok; slots 19:26, real 19:26; exact / within 3 / all 1 / 1 / 1; 22 min; typed 145
  - Milešovice, hostinec Laštůvka → Otnice, zdravotní středisko: not timed (empty, no passengers), 8 min
  - Otnice, zdravotní středisko → Sokolnice, železniční stanice: ok; slots 15:31, real 15:31; exact / within 3 / all 1 / 1 / 1; 30 min; typed 390
  - Sokolnice, železniční stanice → Milešovice, hostinec Laštůvka: ok; slots 16:26, real 16:26; exact / within 3 / all 1 / 1 / 1; 22 min; typed 445
  - Milešovice, hostinec Laštůvka → Sokolnice, železniční stanice: ok; slots 17:39, real 17:39; exact / within 3 / all 1 / 1 / 1; 22 min; typed 38
  - Sokolnice, železniční stanice → Milešovice, hostinec Laštůvka: ok; slots 18:26, real 18:26; exact / within 3 / all 1 / 1 / 1; 22 min; typed 85
  - Milešovice, hostinec Laštůvka → Sokolnice, železniční stanice: ok; slots 19:39, real 19:39; exact / within 3 / all 1 / 1 / 1; 22 min; typed 158

### 610 Sokolnice - Otnice - Dambořice

Sokolnice ↔ Dambořice hourly at :26 all day: every 60, 2 buses. Buses at :56: Sokolnice 13:56, 14:56, 16:56, Dambořice 14:56, 15:56, 17:56, typed as they run (2 buses). The 13:56 is the 151 bus from Brno, Jírova 13:15 (block); 151 runs every 60 on Brno-venkov and that trip is one of its slots, so the run-on cannot leave its line and stays apart (18 Dec rule): typed here as its own trip, the through bus named on the card. Off: Sokolnice 15:56 (by Bohumilice), 17:56, 18:56. The :56 Sokolnice leg is typed by the direct road (13:56 and 14:56; only 15:56 and 16:56 go round Klobouky u Brna, Bohumilice, which is on line 541 of the Břeclavsko · Hodonínsko sheet). Partner: 73 Areál Slatina 15:21 → 610 15:56 → Lovčičky (Brno buses). Lovčičky shorts off (no repeating minute out; Lovčičky on 630): passing check EACH WAY at Lovčičky.

- **610**, every 60, 2 buses, window 14:30-16:30
  - Sokolnice, železniční stanice → Dambořice: ok; slots 15:26 16:26, real 15:26 16:26; exact / within 3 / all 15 / 15 / 20; 35 min; typed 25
  - Dambořice → Sokolnice, železniční stanice: ok; slots 15:26 16:26, real 15:26 16:26; exact / within 3 / all 16 / 16 / 17; 35 min; typed 25
- **610 :56**, every 480, 2 buses, window 12:00-19:30
  - Sokolnice, železniční stanice → Dambořice: ok; slots 13:56 14:56 16:56, real 13:56 14:56 16:56; exact / within 3 / all 3 / 3 / 3; 35 min; typed 295 355 475
  - Dambořice → Sokolnice, železniční stanice: ok; slots 14:56 15:56 17:56, real 14:56 15:56 17:56; exact / within 3 / all 3 / 3 / 3; 35 min; typed 55 355 415

### 720 Holubice - Pozořice

Pozořice :28 → Holubice, železniční stanice and back :46, hourly 13:28 – 19:46 (and 5:28 – 8:46), one bus, exact. No bus 8:46 – 13:28: the game line runs all day (on the card).

- **720**, every 60, 1 bus, window 15:30-17:30
  - Pozořice, náměstí → Holubice, železniční stanice: ok; slots 16:28 17:28, real 16:28 17:28; exact / within 3 / all 11 / 11 / 11; 14 min; typed 27
  - Holubice, železniční stanice → Pozořice, náměstí: ok; slots 15:46 16:46, real 15:46 16:46; exact / within 3 / all 9 / 10 / 11; 14 min; typed 45

### 731 Olšany - Habrovany - Rousínov

Two buses. The first runs Rousínov – Vítovice hourly (:05 / :17) to 16:17, then Rousínov – Olšany by Vítovice (16:35, 17:07, 17:35, 18:07). It stands at the bus station 13:27 – 14:05 and 15:27 – 16:05 while 732 runs its two loops (13:40 – 14:00, 15:45 – 15:55; same operator, no other bus): a switching join, 1 bus joined against 2 apart, so 731 + 732 is one line. The second bus runs from Olšany (13:07 and 15:17 round Rousínov, škola to Slavíkovice, 14:17 / 14:35 and 16:17 to Rousínov). No repeating minute: both typed as they run, 1 bus each. Off: 19:17 and later.

- **731 + 732**, every 480, 1 bus, window 12:00-19:30
  - Rousínov, autobusová stanice → Rousínov, Vítovice: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 1; 10 min; typed 244
  - Rousínov, Vítovice → Rousínov, autobusová stanice: ok; slots 13:17, real 13:17; exact / within 3 / all 1 / 1 / 1; 10 min; typed 256
  - Rousínov, autobusová stanice → Rousínov, Kroužek (as 732): ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 1; 5 min; typed 279
  - Rousínov, Kroužek → Rousínov, Čechyně, náves (as 732): ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 1; 10 min; typed 284
  - Rousínov, Čechyně, náves → Rousínov, autobusová stanice (as 732): ok; slots 13:55, real 13:55; exact / within 3 / all 1 / 1 / 1; 5 min; typed 294
  - Rousínov, autobusová stanice → Rousínov, Vítovice: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 1; 10 min; typed 304
  - Rousínov, Vítovice → Rousínov, autobusová stanice: ok; slots 14:17, real 14:17; exact / within 3 / all 1 / 1 / 1; 10 min; typed 316
  - Rousínov, autobusová stanice → Rousínov, Vítovice: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 1; 10 min; typed 364
  - Rousínov, Vítovice → Rousínov, autobusová stanice: ok; slots 15:17, real 15:17; exact / within 3 / all 1 / 1 / 1; 10 min; typed 376
  - Rousínov, autobusová stanice → Rousínov, Kroužek (as 732): ok; slots 15:45, real 15:45; exact / within 3 / all 1 / 1 / 1; 5 min; typed 404
  - Rousínov, Kroužek → Rousínov, autobusová stanice (as 732): ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 1; 5 min; typed 409
  - Rousínov, autobusová stanice → Rousínov, Vítovice: ok; slots 16:05, real 16:05; exact / within 3 / all 1 / 1 / 1; 10 min; typed 424
  - Rousínov, Vítovice → Rousínov, autobusová stanice: ok; slots 16:17, real 16:17; exact / within 3 / all 1 / 1 / 1; 10 min; typed 436
  - Rousínov, autobusová stanice → Olšany: ok; slots 16:35, real 16:35; exact / within 3 / all 1 / 1 / 1; 20 min; typed 454
  - Olšany → Rousínov, autobusová stanice: ok; slots 17:07, real 17:07; exact / within 3 / all 1 / 1 / 1; 10 min; typed 6
  - Rousínov, autobusová stanice → Olšany: ok; slots 17:35, real 17:35; exact / within 3 / all 1 / 1 / 1; 20 min; typed 34
  - Olšany → Rousínov, autobusová stanice: ok; slots 18:07, real 18:07; exact / within 3 / all 1 / 1 / 1; 20 min; typed 66
- **731 Olšany**, every 480, 1 bus, window 12:00-19:30
  - Olšany → Rousínov, Slavíkovice: ok; slots 13:07, real 13:07; exact / within 3 / all 1 / 1 / 1; 15 min; typed 246
  - Rousínov, Slavíkovice → Olšany: ok; slots 13:24, real 13:24; exact / within 3 / all 1 / 1 / 1; 26 min; typed 263
  - Olšany → Rousínov, autobusová stanice: ok; slots 14:17, real 14:17; exact / within 3 / all 1 / 1 / 1; 10 min; typed 316
  - Rousínov, autobusová stanice → Olšany: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 10 min; typed 334
  - Olšany → Rousínov, Slavíkovice: ok; slots 15:17, real 15:17; exact / within 3 / all 1 / 1 / 1; 15 min; typed 376
  - Rousínov, Slavíkovice → Olšany: ok; slots 15:34, real 15:34; exact / within 3 / all 1 / 1 / 1; 16 min; typed 393
  - Olšany → Rousínov, autobusová stanice: ok; slots 16:17, real 16:17; exact / within 3 / all 1 / 1 / 1; 10 min; typed 436
  - Rousínov, autobusová stanice → Olšany: not timed (empty to Olšany for the next round), 10 min

### 732 Rousínov, Čechyně, náves - Rousínov, aut.st. - Rousínov, Kroužek

Town loop Rousínov bus station – Rousínovec – Kroužek – Čechyně, náves; only bus there. Afternoon 13:40 loop and 15:45 Kroužek and back: on the card of 731 (731 + 732).


### 750 Vyškov - Studnice - Nové Sady

Opatovice (Vyškov 13:10, 14:10, 15:30, 16:30, 17:50; back 13:40, 14:28, 15:55, 16:55, 18:25) and Nové Sady (Vyškov 13:30, 14:55, 16:50, 18:20; back 12:33, 14:18, 15:44, 17:33). Five operators share the line: one line with all 18 trips paired into two buses, each starting the day of the other in the next cycle, no empty runs, 2 buses (as two lines 3; review of 18 Dec). 250 schedule entries (limit 255). Each Nové Sady trip keeps its own road (13:30 and 18:20 round Opatovice). Passing check EACH WAY at Dědice, náměstí Svobody: the Dědice, Rychtářov and Studnice shorts (stops on the line) and the untimed 16:25 of 756 + 750.

- **750**, every 480, 2 buses, window 12:00-19:30
  - Vyškov, autobusové nádraží → Vyškov, Opatovice, náves: ok; slots 13:10, real 13:10; exact / within 3 / all 1 / 1 / 1; 18 min; typed 249
  - Vyškov, Opatovice, náves → Vyškov, autobusové nádraží: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 1; 15 min; typed 279
  - Vyškov, autobusové nádraží → Vyškov, Opatovice, náves: ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 1; 18 min; typed 309
  - Vyškov, Opatovice, náves → Vyškov, autobusové nádraží: ok; slots 14:28, real 14:28; exact / within 3 / all 1 / 1 / 1; 15 min; typed 327
  - Vyškov, autobusové nádraží → Nové Sady: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 1 / 1; 42 min; typed 354
  - Nové Sady → Vyškov, autobusové nádraží: ok; slots 15:44, real 15:44; exact / within 3 / all 1 / 1 / 1; 41 min; typed 403
  - Vyškov, autobusové nádraží → Nové Sady: ok; slots 16:50, real 16:50; exact / within 3 / all 1 / 1 / 1; 42 min; typed 469
  - Nové Sady → Vyškov, autobusové nádraží: ok; slots 17:33, real 17:33; exact / within 3 / all 1 / 1 / 1; 41 min; typed 32
  - Vyškov, autobusové nádraží → Nové Sady: ok; slots 18:20, real 18:20; exact / within 3 / all 1 / 1 / 1; 45 min; typed 79
  - Nové Sady → Vyškov, autobusové nádraží: ok; slots 12:33, real 12:33; exact / within 3 / all 1 / 1 / 1; 42 min; typed 212
  - Vyškov, autobusové nádraží → Nové Sady: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 1; 47 min; typed 269
  - Nové Sady → Vyškov, autobusové nádraží: ok; slots 14:18, real 14:18; exact / within 3 / all 1 / 1 / 1; 42 min; typed 317
  - Vyškov, autobusové nádraží → Vyškov, Opatovice, náves: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 1; 18 min; typed 389
  - Vyškov, Opatovice, náves → Vyškov, autobusové nádraží: ok; slots 15:55, real 15:55; exact / within 3 / all 1 / 1 / 1; 15 min; typed 414
  - Vyškov, autobusové nádraží → Vyškov, Opatovice, náves: ok; slots 16:30, real 16:30; exact / within 3 / all 1 / 1 / 1; 18 min; typed 449
  - Vyškov, Opatovice, náves → Vyškov, autobusové nádraží: ok; slots 16:55, real 16:55; exact / within 3 / all 1 / 1 / 1; 15 min; typed 474
  - Vyškov, autobusové nádraží → Vyškov, Opatovice, náves: ok; slots 17:50, real 17:50; exact / within 3 / all 1 / 1 / 1; 15 min; typed 49
  - Vyškov, Opatovice, náves → Vyškov, autobusové nádraží: ok; slots 18:25, real 18:25; exact / within 3 / all 1 / 1 / 1; 15 min; typed 84

### 756 Vyškov - Pustiměř - Radslavice - Podivice

Vyškov ↔ Podivice / Radslavičky at no repeating minute (out 13:07, 14:07, 15:02, 15:17, 16:17; back 13:04, 13:51, 14:35, 15:57, 18:04). Block: Podivice 15:57 round Radslavice and sídliště V. Nejedlého → Dědice, kasárna 16:25 → 750 → Vyškov 16:35 (through, at once). Each of the two buses is typed as it runs; the 756 + 750 bus starts at Podivice 13:04 and its 480 cycle repeats there at 21:04 (a real trip). Empty runs: Radslavičky → Vyškov after the 15:02 and Podivice → Vyškov after 18:58 (the real bus has no trip there).

- **756**, every 480, 1 bus, window 12:00-19:30
  - Vyškov, autobusové nádraží → Podivice: ok; slots 13:07, real 13:07; exact / within 3 / all 1 / 1 / 1; 41 min; typed 246
  - Podivice → Vyškov, autobusové nádraží: ok; slots 13:51, real 13:51; exact / within 3 / all 1 / 1 / 1; 33 min; typed 290
  - Vyškov, autobusové nádraží → Radslavice, Radslavičky: ok; slots 15:02, real 15:02; exact / within 3 / all 1 / 1 / 1; 25 min; typed 361
  - Radslavice, Radslavičky → Vyškov, autobusové nádraží: not timed (empty, no passengers), 20 min
  - Vyškov, autobusové nádraží → Podivice: ok; slots 16:17, real 16:17; exact / within 3 / all 1 / 1 / 1; 41 min; typed 436
  - Podivice → Vyškov, Dědice, kasárna: ok; slots 18:04, real 18:04; exact / within 3 / all 1 / 1 / 1; 26 min; typed 63
  - Vyškov, Dědice, kasárna → Podivice: ok; slots 18:32, real 18:32; exact / within 3 / all 1 / 1 / 1; 26 min; typed 91
  - Podivice → Vyškov, autobusové nádraží: not timed (empty, no passengers), 30 min
- **756 + 750**, every 480, 1 bus, window 12:00-19:30
  - Podivice → Vyškov, autobusové nádraží: ok; slots 13:04, real 13:04; exact / within 3 / all 1 / 1 / 1; 40 min; typed 243
  - Vyškov, autobusové nádraží → Radslavice, Radslavičky: ok; slots 14:07, real 14:07; exact / within 3 / all 1 / 1 / 1; 25 min; typed 306
  - Radslavice, Radslavičky → Vyškov, autobusové nádraží: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 24 min; typed 334
  - Vyškov, autobusové nádraží → Podivice: ok; slots 15:17, real 15:17; exact / within 3 / all 1 / 1 / 1; 33 min; typed 376
  - Podivice → Vyškov, Dědice, kasárna: ok; slots 15:57, real 15:57; exact / within 3 / all 1 / 1 / 1; 28 min; typed 416
  - Vyškov, Dědice, kasárna → Vyškov, autobusové nádraží: not timed (on at once from Dědice), 10 min
  - Vyškov, autobusové nádraží → Podivice: not timed (empty, no passengers), 35 min

### 957 Vyškov - Pustiměř - Drysice - Želeč - Prostějov

Afternoon: Vyškov 14:32 → Pustiměř, ZŠ; Pustiměř 16:35 → Drysice → Želeč; evening Vyškov 20:17 → Želeč, Želeč 20:47 → Vyškov. One line of the 14:32, 16:35 and 20:47, 1 bus; the cycle repeats the 20:47 at 12:47 with no bus (on the card). The line is split by licence: 780957 (Prostějovsko, a paused design that types nothing yet) runs the same road, so the card says these stops are on it too and that this becomes a listed variant once it is modelled.

- **957**, every 480, 1 bus, window 14:00-21:00
  - Vyškov, autobusové nádraží → Pustiměř, ZŠ: ok; slots 14:32, real 14:32; exact / within 3 / all 1 / 1 / 1; 18 min; typed 331
  - Pustiměř, ZŠ → Želeč: ok; slots 16:35, real 16:35; exact / within 3 / all 1 / 1 / 1; 12 min; typed 454
  - Želeč → Vyškov, autobusové nádraží: ok; slots 20:47, real 20:47; exact / within 3 / all 1 / 1 / 1; 27 min; typed 226

### 751 Vyškov - Lysovice

Vyškov 14:05, 15:05, 16:35, 18:35; Lysovice 13:05, 14:35, 15:35, 16:55 (0-min turn at 16:55). No repeating minute (hourly 14:05 – 15:35 only); typed as it runs, 1 bus.

- **751**, every 480, 1 bus, window 12:00-19:30
  - Vyškov, autobusové nádraží → Lysovice, obecní úřad: ok; slots 14:05 15:05 16:35 18:35, real 14:05 15:05 16:35 18:35; exact / within 3 / all 4 / 4 / 4; 20 min; typed 94 304 364 454
  - Lysovice, obecní úřad → Vyškov, autobusové nádraží: ok; slots 13:05 14:35 15:35 16:55, real 13:05 14:35 15:35 16:55; exact / within 3 / all 4 / 4 / 4; 20 min; typed 244 334 394 474

### 752 Vyškov - Topolany - Vážany

Vyškov 14:08, 14:41, 15:11, 16:36, 18:26; Vážany 13:02, 14:43, 15:09 (0-min turn), 15:43, 17:13. Two buses 14:40 – 15:30. Typed as they run, 2 buses. Path check: the 14:08 goes round Palánek and Tyršova (on 753 and 754); the line types the usual road.

- **752**, every 480, 2 buses, window 12:00-19:30
  - Vyškov, autobusové nádraží → Vážany: ok; slots 14:08 14:41 15:11 16:36 18:26, real 14:08 14:41 15:11 16:36 18:26; exact / within 3 / all 5 / 5 / 5; 28 min; typed 85 307 340 370 455
  - Vážany → Vyškov, autobusové nádraží: ok; slots 13:02 14:43 15:09 15:43 17:13, real 13:02 14:43 15:09 15:43 17:13; exact / within 3 / all 5 / 5 / 5; 22 min; typed 12 241 342 368 402

### 753 Vyškov - Ivanovice na Hané - Pačlavice - Morkovice-Slížany

Vyškov → Pačlavice 14:41, 16:16, 17:21, 18:21; Pačlavice → Vyškov 12:59, 15:34, 17:04, 19:09; block Vyškov 15:04 → Medlovice 15:25 → 754 → Orlovice 15:34. One line of two buses as they run (the second runs the 15:04 through, empty back from Orlovice, then the 17:21): 2 buses (as two lines 3; review of 18 Dec). Passing check EACH WAY at Švábenice: Dětkovice and Ivanovice – Pačlavice shorts and the Morkovice 15:21 / 16:28 (stops on 753, 754, 983).

- **753 + 754**, every 480, 2 buses, window 12:00-19:30
  - Pačlavice → Vyškov, autobusové nádraží: ok; slots 12:59, real 12:59; exact / within 3 / all 1 / 1 / 1; 38 min; typed 238
  - Vyškov, autobusové nádraží → Pačlavice: ok; slots 14:41, real 14:41; exact / within 3 / all 1 / 1 / 1; 30 min; typed 340
  - Pačlavice → Vyškov, autobusové nádraží: ok; slots 15:34, real 15:34; exact / within 3 / all 1 / 1 / 1; 30 min; typed 393
  - Vyškov, autobusové nádraží → Pačlavice: ok; slots 16:16, real 16:16; exact / within 3 / all 1 / 1 / 1; 30 min; typed 435
  - Pačlavice → Vyškov, autobusové nádraží: ok; slots 17:04, real 17:04; exact / within 3 / all 1 / 1 / 1; 30 min; typed 3
  - Vyškov, autobusové nádraží → Pačlavice: ok; slots 18:21, real 18:21; exact / within 3 / all 1 / 1 / 1; 30 min; typed 80
  - Pačlavice → Vyškov, autobusové nádraží: ok; slots 19:09, real 19:09; exact / within 3 / all 1 / 1 / 1; 30 min; typed 128
  - Vyškov, autobusové nádraží → Medlovice, rozcestí 1.0: ok; slots 15:04, real 15:04; exact / within 3 / all 1 / 1 / 1; 21 min; typed 363
  - Medlovice, rozcestí 1.0 → Orlovice: not timed (on at once from Medlovice), 9 min
  - Orlovice → Vyškov, autobusové nádraží: not timed (empty, no passengers), 30 min
  - Vyškov, autobusové nádraží → Pačlavice: ok; slots 17:21, real 17:21; exact / within 3 / all 1 / 1 / 1; 30 min; typed 20

### 754 Vyškov - Ivanovice na Hané - Orlovice

Ivanovice → Orlovice 14:21, 14:51, 15:31, 16:26, 17:31, 18:31; Orlovice → Ivanovice 13:00, 14:50, 15:30, 17:05, 17:30, 19:10: no repeating minute, 6 + 6 as they run, 2 buses. Vyškov 13:18 → Orlovice (round Chvalkovice na Hané, the only afternoon bus there) and Orlovice 14:20 → Vyškov: 754 Vyškov, 1 bus. Medlovice 15:25 → Orlovice is the 753 bus; Orlovice 15:45 → Moravské Málkovice off.

- **754**, every 480, 2 buses, window 12:00-19:30
  - Ivanovice na Hané, autobusová stanice → Orlovice: ok; slots 14:21 14:51 15:31 16:26 17:31 18:31, real 14:21 14:51 15:31 16:26 17:31 18:31; exact / within 3 / all 6 / 6 / 6; 19 min; typed 30 90 320 350 390 445
  - Orlovice → Ivanovice na Hané, autobusová stanice: ok; slots 13:00 14:50 15:30 17:05 17:30 19:10, real 13:00 14:50 15:30 17:05 17:30 19:10; exact / within 3 / all 6 / 6 / 6; 19 min; typed 4 29 129 239 349 389
- **754 Vyškov**, every 480, 1 bus, window 12:00-19:30
  - Vyškov, autobusové nádraží → Orlovice: ok; slots 13:18, real 13:18; exact / within 3 / all 1 / 1 / 1; 52 min; typed 257
  - Orlovice → Vyškov, autobusové nádraží: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 1; 38 min; typed 319

### 983 Morkovice-Slížany-Pačlavice-Vyškov-Brno

Licence 771983 (Zlínský kraj, Z-Group bus), named Morkovice – Vyškov – Brno; on 15 Dec only Morkovice ↔ Vyškov (13:35, 16:50 from Vyškov; 14:44 from Morkovice). The 13:35 / 14:44 pair, 1 bus; the 16:50 off. Morkovice is also served by 771280 (Kroměřížsko) and 780934 (Prostějovsko), paused designs: kept for now, the card says it becomes a listed variant once those sheets are modelled.

- **983**, every 480, 1 bus, window 12:00-19:30
  - Vyškov, autobusové nádraží → Morkovice-Slížany, Morkovice, náměstí: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 1 / 1; 28 min; typed 274
  - Morkovice-Slížany, Morkovice, náměstí → Vyškov, autobusové nádraží: ok; slots 14:44, real 14:44; exact / within 3 / all 1 / 1 / 1; 29 min; typed 343

### 156 Vyškov - Hlubočany - Bohdalice-Pavlovice - Bučovice

Vyškov :05 (12:05 – 17:05, then 18:35), Bučovice :06 (12:06 – 17:06, then 19:08): every 60 passes Step 4, 2 buses. Slots with no bus 18:05 / 18:06 on To check (other option: the real trips on a 480 cycle, same 2 buses); 18:35 and 19:08 off the pattern. Block 156 14:35 → 166 on the card of 166. Passing check ONE WAY at Vyškov, železniční stanice: Bohdalice shorts.

- **156**, every 60, 2 buses, window 14:00-16:00
  - Vyškov, autobusové nádraží → Bučovice, autobusová stanice: ok; slots 14:05 15:05, real 14:05 15:05; exact / within 3 / all 9 / 9 / 13; 41 min; typed 4
  - Bučovice, autobusová stanice → Vyškov, autobusové nádraží: ok; slots 14:06 15:06, real 14:06 15:06; exact / within 3 / all 7 / 10 / 12; 44 min; typed 5

### 166 Vyškov - Bohdalice-Pavlovice - Hvězdlice - Nemochovice - Brankovice

Vyškov 13:02 → Brankovice, škola, back 14:03; Vyškov 16:02 → Brankovice, železniční stanice, back 16:59: one bus, typed as it runs. Block: 156 Vyškov 14:35 → Bohdalice → 166 → Brankovice, železniční stanice 15:25 (through, at once), and the same bus back 15:27 to Bohdalice and 15:58 by Pavlovice to Vyškov (all 166): one line 156 + 166, 1 bus, no empty run. Passing check ONE WAY at Bohdalice: the Vyškov – Bohdalice shorts (14:32, 15:02, 16:37) and Bohdalice 17:28 / Vyškov 18:32 to Brankovice, motorest (stops on the lines; motorest is on 643).

- **166**, every 480, 1 bus, window 12:00-19:30
  - Vyškov, autobusové nádraží → Brankovice, škola: ok; slots 13:02, real 13:02; exact / within 3 / all 1 / 1 / 1; 51 min; typed 241
  - Brankovice, škola → Vyškov, autobusové nádraží: ok; slots 14:03, real 14:03; exact / within 3 / all 1 / 1 / 1; 49 min; typed 302
  - Vyškov, autobusové nádraží → Brankovice, železniční stanice: ok; slots 16:02, real 16:02; exact / within 3 / all 1 / 1 / 1; 53 min; typed 421
  - Brankovice, železniční stanice → Vyškov, autobusové nádraží: ok; slots 16:59, real 16:59; exact / within 3 / all 1 / 1 / 1; 53 min; typed 478
- **156 + 166**, every 480, 1 bus, window 12:00-19:30
  - Vyškov, autobusové nádraží → Bohdalice-Pavlovice, Bohdalice (as 156): ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 22 min; typed 334
  - Bohdalice-Pavlovice, Bohdalice → Brankovice, železniční stanice: not timed (on at once from Bohdalice), 27 min
  - Brankovice, železniční stanice → Bohdalice-Pavlovice, Bohdalice: ok; slots 15:27, real 15:27; exact / within 3 / all 1 / 1 / 1; 29 min; typed 386
  - Bohdalice-Pavlovice, Bohdalice → Vyškov, autobusové nádraží: ok; slots 15:58, real 15:58; exact / within 3 / all 1 / 1 / 1; 24 min; typed 417

### 167 Blansko - Jedovnice - Senetářov - Ruprechtov - Vyškov

Vyškov → Blansko 12:45, 13:45, 14:45, 15:45; Blansko → Vyškov 13:37, 14:37, 15:13, 16:15, 17:13: more come back than go out; typed at the outgoing rate, 4 + 4 as they run (the 13:37 off, the others pair with the Vyškov departures one hour earlier), 3 buses. Passing check EACH WAY at Vyškov, nemocnice: Senetářov and Krásensko shorts (stops on the line).

- **167**, every 480, 3 buses, window 12:00-19:30
  - Vyškov, autobusové nádraží → Blansko, autobusová stanice: ok; slots 12:45 13:45 14:45 15:45, real 12:45 13:45 14:45 15:45; exact / within 3 / all 4 / 4 / 4; 65 min; typed 224 284 344 404
  - Blansko, autobusová stanice → Vyškov, autobusové nádraží: ok; slots 14:37 15:13 16:15 17:13, real 14:37 15:13 16:15 17:13; exact / within 3 / all 4 / 4 / 4; 60 min; typed 12 336 372 434

### 640 Bučovice - Rašovice

Bučovice → Rašovice 13:41 (from u školy 13:36), 14:29, 16:21, 17:51; Rašovice → Bučovice 12:45, 14:00 (0-min turn), 15:50, 17:20: typed as they run, 1 bus. Between them the bus runs Rašovice – Křižanovice, železniční stanice shorts (passing check EACH WAY at Rašovice): every stop is on the line.

- **640**, every 480, 1 bus, window 12:00-19:30
  - Bučovice, autobusová stanice → Rašovice, škola: ok; slots 13:41 14:29 16:21 17:51, real 13:41 14:29 16:21 17:51; exact / within 3 / all 4 / 4 / 4; 19 min; typed 50 280 328 440
  - Rašovice, škola → Bučovice, autobusová stanice: ok; slots 12:45 14:00 15:50 17:20, real 12:45 14:00 15:50 17:20; exact / within 3 / all 4 / 4 / 4; 20 min; typed 19 224 299 409

### 641 Bučovice - Mouřínov

Bučovice 14:10 (from u školy 14:05), 15:20, 16:10, 18:10 → Mouřínov, back 14:38, 15:38, 16:38, 18:38: every 60 at Mouřínov but not at Bučovice; typed as it runs, 1 bus.

- **641**, every 480, 1 bus, window 12:00-19:30
  - Bučovice, autobusová stanice → Mouřínov: ok; slots 14:10 15:20 16:10 18:10, real 14:10 15:20 16:10 18:10; exact / within 3 / all 4 / 4 / 4; 13 min; typed 69 309 379 429
  - Mouřínov → Bučovice, autobusová stanice: ok; slots 14:38 15:38 16:38 18:38, real 14:38 15:38 16:38 18:38; exact / within 3 / all 4 / 4 / 4; 12 min; typed 97 337 397 457

### 644 Bučovice - Kojátky

Bučovice 13:38, 14:38, 16:08, 18:08 → Kojátky, back 12:32, 14:02, 15:02, 16:32: hourly only 13:38 – 15:02; typed as it runs, 1 bus.

- **644**, every 480, 1 bus, window 12:00-19:30
  - Bučovice, autobusová stanice → Kojátky, Šardičky: ok; slots 13:38 14:38 16:08 18:08, real 13:38 14:38 16:08 18:08; exact / within 3 / all 4 / 4 / 4; 19 min; typed 67 277 337 427
  - Kojátky, Šardičky → Bučovice, autobusová stanice: ok; slots 12:32 14:02 15:02 16:32, real 12:32 14:02 15:02 16:32; exact / within 3 / all 4 / 4 / 4; 17 min; typed 211 301 361 451

### 643 Bučovice - Nesovice - Hvězdlice - Nemochovice - Brankovice

School-day line at no repeating minute; two afternoon buses typed as they run (6 and 5 real trips), 1 bus each; every afternoon trip is typed, the empty runs are Nesovice → Bučovice and Brankovice, motorest → škola. Brankovice, motorest gets its only modelled bus from the 18:06.

- **643**, every 480, 1 bus, window 12:00-19:30
  - Brankovice, škola → Bučovice, u školy: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 1; 49 min; typed 244
  - Bučovice, u školy → Brankovice, škola: ok; slots 14:01, real 14:01; exact / within 3 / all 1 / 1 / 1; 53 min; typed 300
  - Brankovice, škola → Bučovice, autobusová stanice: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 1; 49 min; typed 359
  - Bučovice, autobusová stanice → Hvězdlice, Nové Hvězdlice: ok; slots 16:06, real 16:06; exact / within 3 / all 1 / 1 / 1; 33 min; typed 425
  - Hvězdlice, Nové Hvězdlice → Nesovice, železniční stanice: ok; slots 16:55, real 16:55; exact / within 3 / all 1 / 1 / 1; 14 min; typed 474
  - Nesovice, železniční stanice → Bučovice, autobusová stanice: not timed (empty, no passengers), 12 min
  - Bučovice, autobusová stanice → Brankovice, motorest: ok; slots 18:06, real 18:06; exact / within 3 / all 1 / 1 / 1; 49 min; typed 65
  - Brankovice, motorest → Brankovice, škola: not timed (empty, no passengers), 3 min
- **643 Nesovice**, every 480, 1 bus, window 12:00-19:30
  - Bučovice, u školy → Nesovice, železniční stanice: ok; slots 13:25, real 13:25; exact / within 3 / all 1 / 1 / 1; 19 min; typed 264
  - Nesovice, železniční stanice → Bučovice, u školy: ok; slots 14:42, real 14:42; exact / within 3 / all 1 / 1 / 1; 17 min; typed 341
  - Bučovice, u školy → Chvalkovice: ok; slots 15:01, real 15:01; exact / within 3 / all 1 / 1 / 1; 45 min; typed 360
  - Chvalkovice → Nesovice, železniční stanice: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 1; 19 min; typed 409
  - Nesovice, železniční stanice → Bučovice, autobusová stanice: ok; slots 18:35, real 18:35; exact / within 3 / all 1 / 1 / 1; 14 min; typed 94
  - Bučovice, autobusová stanice → Bučovice, u školy: not timed (empty, no passengers), 3 min

### 650 Bohdalice-Pavlovice - Nesovice - Nemotice - Koryčany

Two afternoon buses, typed as they run. The block Brankovice, škola 13:05 → Nesovice 13:19 → 650 13:22 → Koryčany, závod 13:44 starts one of them (651 + 650: then 14:17, 14:56, 16:00, 16:22, 17:20, empty back to Brankovice); the other runs 13:20, Nemotice 14:22 / 14:32 (0-min turn), 16:39, 16:56 and Nemotice 18:20 / 18:31 (empty Bohdalice → Nesovice after the 13:20). 1 bus each.

- **651 + 650**, every 480, 1 bus, window 12:00-19:30
  - Brankovice, škola → Nesovice, železniční stanice (as 651): ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 1; 14 min; typed 244
  - Nesovice, železniční stanice → Koryčany, závod: ok; slots 13:22, real 13:22; exact / within 3 / all 1 / 1 / 1; 22 min; typed 261
  - Koryčany, závod → Bohdalice-Pavlovice, Bohdalice: ok; slots 14:17, real 14:17; exact / within 3 / all 1 / 1 / 1; 38 min; typed 316
  - Bohdalice-Pavlovice, Bohdalice → Koryčany, náměstí: ok; slots 14:56, real 14:56; exact / within 3 / all 1 / 1 / 1; 50 min; typed 355
  - Koryčany, náměstí → Nesovice, železniční stanice: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 1; 19 min; typed 419
  - Nesovice, železniční stanice → Koryčany, náměstí: ok; slots 16:22, real 16:22; exact / within 3 / all 1 / 1 / 1; 19 min; typed 441
  - Koryčany, náměstí → Nesovice, železniční stanice: ok; slots 17:20, real 17:20; exact / within 3 / all 1 / 1 / 1; 19 min; typed 19
  - Nesovice, železniční stanice → Brankovice, škola: not timed (empty, no passengers), 10 min
- **650**, every 480, 1 bus, window 12:00-19:30
  - Koryčany, náměstí → Bohdalice-Pavlovice, Bohdalice: ok; slots 13:20, real 13:20; exact / within 3 / all 1 / 1 / 1; 44 min; typed 259
  - Bohdalice-Pavlovice, Bohdalice → Nesovice, železniční stanice: not timed (empty, no passengers), 16 min
  - Nesovice, železniční stanice → Nemotice: ok; slots 14:22, real 14:22; exact / within 3 / all 1 / 1 / 1; 10 min; typed 321
  - Nemotice → Nesovice, železniční stanice: ok; slots 14:32, real 14:32; exact / within 3 / all 1 / 1 / 1; 10 min; typed 331
  - Nesovice, železniční stanice → Bohdalice-Pavlovice, Bohdalice: ok; slots 16:39, real 16:39; exact / within 3 / all 1 / 1 / 1; 16 min; typed 458
  - Bohdalice-Pavlovice, Bohdalice → Koryčany, náměstí: ok; slots 16:56, real 16:56; exact / within 3 / all 1 / 1 / 1; 45 min; typed 475
  - Koryčany, náměstí → Nemotice, železniční stanice: ok; slots 18:20, real 18:20; exact / within 3 / all 1 / 1 / 1; 10 min; typed 79
  - Nemotice, železniční stanice → Koryčany, náměstí: ok; slots 18:31, real 18:31; exact / within 3 / all 1 / 1 / 1; 10 min; typed 90

### 651 Nesovice - Brankovice - Kožušice - Střílky

One afternoon bus: Nesovice 13:49 → Střílky, 14:57 back; 15:29 → Kožušice, 15:55 back; 16:24 → Střílky (empty back); 17:19 → Kožušice, 18:05 back: typed as it runs, 1 bus. The 13:05 from Brankovice is 651 + 650; Nesovice 13:44 → Brankovice and 14:03 back off (stops on 643 and on this line).

- **651**, every 480, 1 bus, window 12:00-19:30
  - Nesovice, železniční stanice → Střílky, náměstí: ok; slots 13:49, real 13:49; exact / within 3 / all 1 / 1 / 1; 28 min; typed 288
  - Střílky, náměstí → Nesovice, železniční stanice: ok; slots 14:57, real 14:57; exact / within 3 / all 1 / 1 / 1; 27 min; typed 356
  - Nesovice, železniční stanice → Kožušice, točna: ok; slots 15:29, real 15:29; exact / within 3 / all 1 / 1 / 1; 24 min; typed 388
  - Kožušice, točna → Nesovice, železniční stanice: ok; slots 15:55, real 15:55; exact / within 3 / all 1 / 1 / 1; 19 min; typed 414
  - Nesovice, železniční stanice → Střílky, náměstí: ok; slots 16:24, real 16:24; exact / within 3 / all 1 / 1 / 1; 25 min; typed 443
  - Střílky, náměstí → Nesovice, železniční stanice: not timed (empty, no passengers), 25 min
  - Nesovice, železniční stanice → Kožušice, točna: ok; slots 17:19, real 17:19; exact / within 3 / all 1 / 1 / 1; 20 min; typed 18
  - Kožušice, točna → Nesovice, železniční stanice: ok; slots 18:05, real 18:05; exact / within 3 / all 1 / 1 / 1; 19 min; typed 64

### MHD Vyškov 741 Vyškov: Poliklinika- Autobusové nádraží- Palánek- Pustiměřská

741 (poliklinika → bus station → Palánek → Tyršova → Fritzmeier) and 742 (Fritzmeier → Na vyhlídce → Agrodům → poliklinika) are the two halves of one round; neither runs back on its own, so apart they need empty returns: 2 + 2 buses against 1 + 1 joined (switching at both ends). Hourly with one bus in the morning; in the afternoon two buses at no repeating minute, each typed as it runs (poliklinika 13:15 → Pustiměřská, 14:40, 15:40 → Fritzmeier, 17:15 → Remagg; bus station 13:40 → Pustiměřská, poliklinika 15:10, 16:20 → Fritzmeier; back 14:12, 14:25, 15:10, 15:40, 16:10, 17:10, 17:42).

- **741 + 742**, every 480, 1 bus, window 12:00-19:30
  - Vyškov, poliklinika → Vyškov, Pustiměřská: ok; slots 13:15, real 13:15; exact / within 3 / all 1 / 1 / 1; 28 min; typed 254
  - Vyškov, Pustiměřská → Vyškov, poliklinika (as 742): ok; slots 14:12, real 14:12; exact / within 3 / all 1 / 1 / 1; 19 min; typed 311
  - Vyškov, poliklinika → Vyškov, Fritzmeier: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 1; 26 min; typed 339
  - Vyškov, Fritzmeier → Vyškov, poliklinika (as 742): ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 1; 27 min; typed 369
  - Vyškov, poliklinika → Vyškov, Fritzmeier: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 1; 26 min; typed 399
  - Vyškov, Fritzmeier → Vyškov, poliklinika (as 742): ok; slots 16:10, real 16:10; exact / within 3 / all 1 / 1 / 1; 27 min; typed 429
  - Vyškov, poliklinika → Vyškov, Remagg: ok; slots 17:15, real 17:15; exact / within 3 / all 1 / 1 / 1; 24 min; typed 14
  - Vyškov, Remagg → Vyškov, poliklinika (as 742): ok; slots 17:42, real 17:42; exact / within 3 / all 1 / 1 / 1; 24 min; typed 41
- **741 + 742 B**, every 480, 1 bus, window 12:00-19:30
  - Vyškov, autobusové nádraží → Vyškov, Pustiměřská: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 1; 12 min; typed 279
  - Vyškov, Pustiměřská → Vyškov, poliklinika (as 742): ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 1; 29 min; typed 324
  - Vyškov, poliklinika → Vyškov, Fritzmeier: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 1; 26 min; typed 369
  - Vyškov, Fritzmeier → Vyškov, poliklinika (as 742): ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 1; 27 min; typed 399
  - Vyškov, poliklinika → Vyškov, Fritzmeier: ok; slots 16:20, real 16:20; exact / within 3 / all 1 / 1 / 1; 26 min; typed 439
  - Vyškov, Fritzmeier → Vyškov, poliklinika (as 742): ok; slots 17:10, real 17:10; exact / within 3 / all 1 / 1 / 1; 27 min; typed 9
  - Vyškov, poliklinika → Vyškov, autobusové nádraží: not timed (empty, no passengers), 5 min

### MHD Vyškov 742 Vyškov: Pustiměřská- Remagg- Agrodům- Autobusové nádraží- Poliklinika

The second half of the 741 round: on the card of 741.


### MHD Vyškov 743 Vyškov: Autobusové nádraží- sídl. Osvobození- Poliklinika

Bus station → poliklinika 13:14, 14:04, 14:54, 15:44, 16:24 and back 13:40, 14:30, 15:20, 16:10, 16:50: one bus every 50 min, no game interval; typed as they run, 2 buses (the 16:24 / 16:50 round is a second bus). 17:24 and 18:24 off.

- **743**, every 480, 2 buses, window 12:00-19:30
  - Vyškov, autobusové nádraží → Vyškov, poliklinika: ok; slots 13:14 14:04 14:54 15:44 16:24, real 13:14 14:04 14:54 15:44 16:24; exact / within 3 / all 5 / 5 / 5; 22 min; typed 253 303 353 403 443
  - Vyškov, poliklinika → Vyškov, autobusové nádraží: ok; slots 13:40 14:30 15:20 16:10 16:50, real 13:40 14:30 15:20 16:10 16:50; exact / within 3 / all 5 / 5 / 5; 20 min; typed 279 329 379 429 469

### MHD Vyškov 744 Vyškov: VTÚPV-Dědice,kasárna- Autobusové nádraží- Na Vyhlídce- Fritzmeier

One bus: Na vyhlídce 13:00 → Dědice, kasárna, 13:25 → Fritzmeier, 14:10 → Dědice, 14:35 → Na vyhlídce, 15:05 → VTÚPV (only bus there), 15:30 back, 15:50 → Dědice (0-min turn), 16:10 back. Typed as it runs, 1 bus (every 240 would hold it but repeat at 17:00 – 20:10 with no bus).

- **744**, every 480, 1 bus, window 12:00-19:30
  - Vyškov, Na vyhlídce → Vyškov, Dědice, kasárna: ok; slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 1; 16 min; typed 239
  - Vyškov, Dědice, kasárna → Vyškov, Fritzmeier: ok; slots 13:25, real 13:25; exact / within 3 / all 1 / 1 / 1; 21 min; typed 264
  - Vyškov, Fritzmeier → Vyškov, Dědice, kasárna: ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 1; 22 min; typed 309
  - Vyškov, Dědice, kasárna → Vyškov, Na vyhlídce: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 17 min; typed 334
  - Vyškov, Na vyhlídce → Vyškov, VTÚPV: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 1; 22 min; typed 364
  - Vyškov, VTÚPV → Vyškov, Na vyhlídce: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 1; 20 min; typed 389
  - Vyškov, Na vyhlídce → Vyškov, Dědice, kasárna: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 1; 16 min; typed 409
  - Vyškov, Dědice, kasárna → Vyškov, Na vyhlídce: ok; slots 16:10, real 16:10; exact / within 3 / all 1 / 1 / 1; 17 min; typed 429

## Found in the data

- 728641 (641) has two versions valid 13 Dec 2026 – 11 Dec 2027 (12174.zip, 2148.zip); they differ only in a morning trip (10:18 or 10:23 from Mouřínov). The shared rule reads 12174.zip.
- IDS JMK lines carry one licence per operator: 750 (five), 602 and 631 (five), 730 (four), 107 and 620 (three) and others two; each line's trips are read together.
- 983 is a Zlínský kraj licence (771983, Z-Group bus) named "Morkovice-Slížany-Pačlavice-Vyškov-Brno", with no trip beyond Vyškov on 15 Dec.
- 957 reaches Prostějov (Olomoucký kraj) only in the morning (5:32 out, 6:31 back).

## Not checked

- Vehicles: the JMK records arrived after the design and are not matched to the lines here (the coordinator hands out buses); outstation reasons are counts only.
- Guaranteed connections and timed hubs; stands.
- The sheet page: 04_roster and 06_render were not run.

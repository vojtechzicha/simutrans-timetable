# Method check, Znojemsko, 18 Dec 2026 (bus schedule method v4, joined-lines rule of 18 Dec 2026)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. All 69 licences were read from the version valid on the day (164 and 727446 from their diversion versions, the only ones valid); the trips of each line's licences together equal `scope.json`. Every licence, the Znojmo town lines included, is in the bus export. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00. On a joint line every 480 the audit counts every real departure between the leg's ends, also those typed by the card's other Simutrans lines, so FEWER there is expected and explained per line.

## Summary

- 38 timetable lines with a card (40 in the plan; 835808 and 836 not modelled, 444 on the card of 811) as 71 Simutrans lines, 103 buses.
- After the confirming review (18 Dec): MHD Znojmo 804 typed by the vehicle chains, all 55 trips 12:50-18:00 (7 → 8 buses, 7 Simutrans lines); 816 + 830 Štítary new and 816 + 830 Šumná + 831 extended (816 / 830 / 831: 9 → 10); 812 + 443 Horní Kounice split in two, no invented hop (812: 4 → 5); 432 grouped by the chains (6 → 5); 802 lay 0 at Oblekovice (stays 3, the card said 2); 809 typed at 13:17 / 14:17; card texts of 811, 444, 450, 820, 835, 815, 812 + 443 corrected. 101 → 103 buses.
- 244 timed legs: 211 pass Step 4, 33 do not: 158 + 443 (FEWER), 164 + 446 (FEWER), 432 + 810 (FEWER), 443 (FEWER), 812 (FEWER), 812 + 443 (FEWER), 812 + 443 Horní Kounice (EMPTY), 812 + 443 Horní Kounice (FEWER), 815 Pavlice (FEWER), 816 + 830 Štítary (FEWER), 816 + 830 Šumná + 831 (FEWER), 816 Vranov (FEWER), 820 Jaroslavice (FEWER), 821 (FEWER), 821 + 820 Hevlín (FEWER), 821 + 820 Velký Karlov (FEWER), 830 + 816 (FEWER), 831 + 816 (FEWER), MHD Moravský Krumlov (FEWER), MHD Znojmo 804 Nesachleby 12:54 + točna 13:16 (FEWER), MHD Znojmo 804 hřbitov 13:11 + 807 (FEWER). Each is explained under its line.
- Coverage: 472 stops served 13:00-19:00, 470 on a line; exceptions (owner check): Hrušovany nad Jevišovkou, Pastviny, Dobelice, obecní úřad.
- branch_check: 158 "beyond" both ways (ends past Horní Dunajovice and Břežany); 811 + 444 and 835 read at a midpoint, ok. path_check: 812 13:01 (Stupešice), 443 13:14 (Dobelice, Petrovice): other roads of slot trips, explained. passing_check EACH WAY: 803, 804, 801, 445, 164 (816 is now ONE WAY: the 13:02, 14:02 and 16:02 are typed); all explained under their lines. Reviewer scripts (review-znojemsko): dup.py finds no doubled departure, analyse2.py no trip claimed twice; every empty slot it lists is named on its card.
- The longest stop list has 239 entries (the limit is 255).

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 813 | 120 | 2 | 1 | 1.5 (from 13:00) | 59 |
| 817 | 120 | 1 | 1 | 2.5 (from 13:20) | 38 |
| 818 | 60 | 1 | 2 | 2 (from 13:00) | 32 |
| 819 | 480 | 1 | 1.25 | 2.5 (from 13:10) | 30 |
| 822 | 60 | 3 | 2 | 3 (from 13:00) | 76 |
| 822 DAPO | 480 | 1 | 0.25 | 3 (from 13:00) | 5 |
| 825 | 480 | 2 | 0.75 | 2 (from 13:00) | 36 |
| 825 Plenkovice | 480 | 1 | 0.5 | 2 (from 13:00) | 32 |
| 815 | 60 | 2 | 2 | 3 (from 13:10) | 48 |
| 815 Pavlice | 480 | 1 | 0.25 | 3 (from 13:10) | 36 |
| 183102 | 480 | 1 | 0.25 | 0.5 (from 13:00) | 195 |
| 814 | 120 | 1 | 1 | 2 (from 13:30) | 53 |
| 814 Pulkov | 480 | 1 | 0.25 | 2 (from 13:30) | 56 |
| 108 | 30 | 6 | 4 | 7.5 (from 13:30) | 75 |
| 108 + 158 Miroslav | 480 | 1 | 1.38 | 7.5 (from 13:30) | 61 |
| 108 + 158 Miroslav 14:40 | 480 | 1 | 0.38 | 7.5 (from 13:30) | 53 |
| 158 | 480 | 3 | 1.5 | 4.5 (from 13:10) | 69 |
| 158 + 443 | 480 | 1 | 0.5 | 4.5 (from 13:10) | 56 |
| 820 | 480 | 2 | 1 | 5 (from 13:10) | 50 |
| 820 Jaroslavice | 480 | 1 | 0.25 | 5 (from 13:10) | 41 |
| 821 | 480 | 1 | 0.75 | 4 (from 13:20) | 42 |
| 821 Božice | 480 | 1 | 0.25 | 4 (from 13:20) | 50 |
| 821 + 820 Velký Karlov | 480 | 1 | 0.62 | 4 (from 13:20) | 40 |
| 821 + 820 Hevlín | 480 | 1 | 0.62 | 4 (from 13:20) | 49 |
| 811 + 444 | 60 | 3 | 4 | 2 (from 13:00) | 58 |
| 812 | 480 | 1 | 0.5 | 3 (from 13:00) | 54 |
| 812 Rouchovany | 480 | 1 | 0.25 | 3 (from 13:00) | 72 |
| 812 + 443 | 480 | 1 | 0.62 | 3 (from 13:00) | 61 |
| 812 + 443 Horní Kounice | 480 | 1 | 0.5 | 3 (from 13:00) | 60 |
| 812 + 443 Horní Kounice 16:45 | 480 | 1 | 0.5 | 3 (from 13:00) | 58 |
| 432 | 480 | 2 | 1.25 | 4 (from 13:00) | 76 |
| 432 Moravský Krumlov | 480 | 1 | 0.25 | 4 (from 13:00) | 24 |
| 432 Moravský Krumlov 12:49 | 480 | 1 | 0.5 | 4 (from 13:00) | 76 |
| 432 + 810 | 480 | 1 | 1.12 | 4 (from 13:00) | 76 |
| 810 | 480 | 2 | 0.5 | 2.5 (from 13:20) | 36 |
| 816 Vratěnín | 480 | 2 | 0.75 | 5 (from 13:00) | 80 |
| 816 Vranov | 480 | 1 | 0.5 | 5 (from 13:00) | 34 |
| 816 + 830 Dešná | 480 | 1 | 0.5 | 5 (from 13:00) | 80 |
| 816 + 831 Podhradí | 480 | 1 | 0.5 | 5 (from 13:00) | 33 |
| 816 + 830 Šumná + 831 | 480 | 1 | 0.88 | 5 (from 13:00) | 71 |
| 816 + 830 Štítary | 480 | 1 | 0.62 | 5 (from 13:00) | 46 |
| 830 | 480 | 1 | 0.5 | 4 (from 13:00) | 53 |
| 830 + 816 | 480 | 1 | 0.75 | 4 (from 13:00) | 44 |
| 831 + 816 | 480 | 1 | 0.75 | 1.5 (from 13:40) | 33 |
| 443 | 480 | 2 | 0.75 | 2 (from 13:00) | 49 |
| 441 EDU | 480 | 1 | 0.5 | 2 (from 13:40) | 36 |
| 441 Hrotovice | 480 | 1 | 0.5 | 2 (from 13:40) | 46 |
| 442 Hrotovice | 480 | 1 | 0.5 | 3 (from 14:20) | 54 |
| 442 Rouchovany | 480 | 2 | 0.5 | 3 (from 14:20) | 34 |
| MHD Moravský Krumlov | 480 | 1 | 1 | 2 (from 15:50) | 30 |
| 445 | 60 | 1 | 2 | 4.5 (from 13:50) | 29 |
| 450 | 480 | 1 | 0.75 | 2 (from 13:00) | 39 |
| 104 | 60 | 4 | 2 | 3.5 (from 13:00) | 93 |
| 164 | 480 | 2 | 1 | 4.5 (from 13:40) | 59 |
| 164 + 446 | 480 | 1 | 1 | 4.5 (from 13:40) | 17 |
| 446 | 480 | 1 | 0.5 | 2.5 (from 13:50) | 26 |
| 835 | 480 | 1 | 0.75 | 2.5 (from 13:10) | 25 |
| MHD Znojmo 801 | 480 | 3 | 2 | 5 (from 13:40) | 18 |
| MHD Znojmo 802 | 480 | 3 | 2 | 4 (from 13:30) | 27 |
| MHD Znojmo 803 | 480 | 4 | 2 | 7 (from 13:10) | 30 |
| MHD Znojmo 804 hřbitov 13:01 | 480 | 1 | 0.75 | 12.5 (from 13:10) | 32 |
| MHD Znojmo 804 točna 13:06 | 480 | 1 | 0.75 | 12.5 (from 13:10) | 30 |
| MHD Znojmo 804 hřbitov 13:17 | 480 | 1 | 1 | 12.5 (from 13:10) | 30 |
| MHD Znojmo 804 točna 13:26 | 480 | 1 | 1 | 12.5 (from 13:10) | 35 |
| MHD Znojmo 804 Nesachleby 12:54 + točna 13:16 | 480 | 2 | 1.75 | 12.5 (from 13:10) | 34 |
| MHD Znojmo 804 hřbitov 13:11 + 807 | 480 | 1 | 1.25 | 12.5 (from 13:10) | 34 |
| MHD Znojmo 804 točna 13:46 | 480 | 1 | 1 | 12.5 (from 13:10) | 34 |
| MHD Znojmo 806 | 60 | 1 | 2 | 2 (from 13:00) | 25 |
| MHD Znojmo 807 | 480 | 1 | 1.25 | 5 (from 15:30) | 22 |
| MHD Znojmo 807 nádraží | 480 | 1 | 1.25 | 5 (from 15:30) | 22 |
| MHD Znojmo 809 | 480 | 1 | 1.5 | 2 (from 13:00) | 19 |

## Buses that change line

Through evidence: the IDS JMK GTFS of 28 Sep 2026 (block_id; the 18 Dec feed has no trips.txt). A block pair counts where on 15 Dec a trip of the first line still ends at the joining stop within 3 minutes of its September arrival and a trip of the second line still leaves there within 3 minutes of its September departure (scratch `blocks3.py`), the second leaving 12:00-20:00. The export's Navaznosti.txt has 5,542 M/m rows for these licences, all without a target line (connections; 11 are "vyčká" waits), so they are no evidence; GTFS transfers.txt is all type 2 and does not mark run-ons (tested against the blocks). Switching candidates were counted with 05_schedule both ways in sandbox copies (scratch `alt/count.py`). Vehicle chains: the 28 Sep GTFS gives a trip's departure time at its last stop as the vehicle's next departure (review-blanensko `nextdep.py`); matched to 15 Dec by line, trip number and minute (scratch `chains/chains.py`), they group the trips of 812, 443, 821, 807, 820, 158, 822 and 809 the way the buses run. Bus records (seznam-autobusu.cz, `registers/JMK/2026-12-18/same_day_lines.txt`, 1-18 Dec): a bus on two lines the same day only for 821 + 822 (ten days), 814 + 822, 814 + 821, 811 + 812, 445 + 810, 442 + 822, 441 + 822, 158 + 811, 108 + 818 (once each); none of them is an afternoon turn of this timetable, and none names 444, 816, 830 or 831.

No switching turn is kept on bus-record evidence: the records name no afternoon turn of this timetable.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 108 ⇄ 158 | Miroslav, rozcestí 4.0 | blocks: 108 13:40, 14:40, 16:40, 18:55 → 158 (14:25, 15:25, 17:25, 19:40); 158 14:48, 17:47 → 108 (15:00, 17:55). Unchanged. | Through: 108 + 158 Miroslav, every 180, 1 bus. |
| 821 ⇄ 820 | Dyjákovice, škola | blocks: 821 13:04 → 820 13:44; 820 13:54 → 821 14:00; 821 14:44 → 820 15:24. Unchanged. | Through: 821 + 820 Velký Karlov, 821 + 820 Hevlín, 1 bus each. |
| 811 ⇄ 444 | Trstěnice, Višňové | blocks: 811 → 444 at Trstěnice 14:56, 15:56/15:59, 16:56/16:59, 17:56/17:59, 19:50; 444 → 811 at Višňové 16:02/16:03. | Through both ways: 811 + 444 circuit every 60, 3 buses. |
| 812 → 443 | Tavíkovice, hostinec | blocks: 812 11:17 → 443 12:24 (12:18/12:24), 812 18:21 → 443 19:16; 812/41 15:21 → 443/112 16:24 (block 537, Sep 16:19; the bus still meets: through). | Through: 812 + 443 (11:17, on as 443 to 16:10, empty back 58 min), 812 + 443 Horní Kounice (15:21, back with the 3:53 / 4:05 block), 812 + 443 Horní Kounice 16:45 (16:45, 18:21 on as 443, empty Horní Kounice → Tavíkovice 11 min), 1 bus each. |
| 158 → 443 | Tavíkovice | block 158/112 13:18 → 443/64 14:24; on 15 Dec 443/64 leaves 14:14 to Moravský Krumlov (route extended); the same trip numbers, the bus meets (14:10/14:14). | Through (review rule): 158 + 443, 1 bus. |
| 164 ⇄ 446 | Loděnice | blocks: 164 13:39 → 446 13:55/13:57 (now 13:55/13:55), 446 14:03 → 164 14:10 (moved 2-3 min), 164 18:44 → 446 19:00, 446 20:15 → 164 20:24. | Through: 164 + 446, every 480, 1 bus. |
| 446 → 164 | Loděnice, škola | 446 arrives 13:03, 164 leaves 13:05 to Moravský Krumlov; no block. | Switching: the 446 12:16 round joined 5, apart 5: apart, not modelled. |
| 432 → 810 | Hostěradice, náměstí | block 432 16:38 → 810 17:26, unchanged; the 28 Sep chain runs the bus as the Moravský Krumlov shorts 13:29-15:29 first. | Through: 432 + 810 (12:58, the shorts 13:29-15:29, 16:38 on as 810), every 480, 1 bus, empty return. |
| 406 → 432 | Ivančice, náměstí | block 406 Bohunice 12:19 → Ivančice 12:57 → 432 12:58 to Moravský Krumlov 13:21; unchanged on 15 Dec. | Apart: that 406 trip is a slot of Brno-venkov's every-15 line and cannot leave it (18 Dec rule); 432 types its 12:58, the card names the through bus. |
| 816 ⇄ 830 | Vratěnín, Lesná | blocks: 816 11:02 → 830 12:40 (Dešná) and 830 13:07 → 816 13:28; 816 13:55 → 830 14:25, 830 14:51 → 816 14:55; 830 13:43 → 816 13:55; 816 14:55 → 830 15:25. 830 19:12 → 816 20:15 (after 20:00). | Through: 816 + 830 Dešná, 816 + 830 Šumná, 830 + 816, 1 bus each. |
| 816 ⇄ 831 | Vranov nad Dyjí | blocks: 816 12:02 → 831 12:35, 831 12:53 → 816 13:15, 831 16:42 → 816 17:15. | Through: 816 + 831 Podhradí, 831 + 816, 1 bus each. |
| 831 → 816 | Vranov | 831 arrives 15:14, 816 leaves 15:15; no block. | Switching, apart 1 / joined 2: apart. |
| 816 → 831, 830 | Vranov | the same trip numbers, no block, no chain: 816/11 13:36 → 831/11 14:05, 816/183 14:34 → 830/183 14:45, 816/15 16:34 → 831/15 17:35 (816/15 is the chained next trip of the Šumná bus). | Switching, every real trip typed: all apart 12, joined 10 (816/183 → 830/183 and 816/15 → 831/15 save one bus each: 816 + 830 Štítary, 816 + 830 Šumná + 831); 816/11 → 831/11 ties (10 either way): apart, named. |
| 444 → 811 | Višňové | block 444 → 811 13:03/13:33 in Sep; on 15 Dec 444 arrives 13:27. | Switching, apart 3 / joined 4: apart. |
| 444 → 811 | Višňové | 444 14:30 arrives 15:02, 811 leaves 15:03; 444 16:30 arrives 17:02, 811 leaves 17:13; no block. | Inside the 811 + 444 circuit (accepted): named on the card as approximate. |
| 804 ⇄ 807 | Znojmo, Přímětice, hřbitov | blocks: 804 16:44 → 807 17:11, 807 17:26 → 804 17:36, unchanged. | Through: on MHD Znojmo 804 hřbitov 13:11 + 807. |
| 108 ⇄ 158 (all four) | Miroslav, rozcestí 4.0 | blocks 28 Sep and 6 Oct: 108 13:40, 14:40, 16:40, 18:55 → 158; 158 14:48, 17:47 → 108. | Through: 108 + 158 Miroslav (13:40, 14:48, 16:40, 17:47, 18:55 → Hostěradice) and 108 + 158 Miroslav 14:40, 1 bus each. |
| interline scan | Znojmo, nádraží; Brno ÚAN; Ivančice | 822 → 816, 814, 818, 432; 817 → 432; 726153 → 432; Brno lines → 108: steady waits at hubs, different operators, no block. | No: connections. |

## Line by line

### 813 Znojmo - Plaveč - Rudlice - Jevišovice - Boskovštejn - Hostim

Hostim :00 even and Znojmo :52 even, exact 14:00-18:52. Every 120, two buses as in the timetable. The 12:52 slot has no real bus (named on the card). The Hostim – Jevišovice shorts (12:00, 13:32) are off the pattern on the line's road.

- **813**, every 120, 2 buses, window 15:30-17:30
  - Hostim, náměstí → Znojmo, nádraží: ok; slots 16:00, real 16:00; exact / within 3 / all 3 / 3 / 5; 59 min; typed 59
  - Znojmo, nádraží → Hostim, náměstí: ok; slots 16:52, real 16:52; exact / within 3 / all 4 / 4 / 5; 59 min; typed 111

### 817 Znojmo - Mašovice - Bezkov - Horní Břečkov - Vranov nad Dyjí

Every 120 (Znojmo :00 odd, Čížov :12 even), exact 14:12-19:00; the 13:00 slot has no real bus (the 13:30), named on the card. One bus. The 13:30 / 14:30 / 15:12 are a second early-afternoon bus, off the pattern.

- **817**, every 120, 1 bus, window 14:30-16:30
  - Znojmo, nádraží → Horní Břečkov, Čížov: ok; slots 15:00, real 14:30 15:00; exact / within 3 / all 4 / 4 / 10; 37 min; typed 119
  - Horní Břečkov, Čížov → Znojmo, nádraží: ok; slots 16:12, real 15:12 16:12; exact / within 3 / all 7 / 7 / 10; 38 min; typed 71

### 818 Znojmo - Havraníky - Hnanice - Šatov

Znojmo :00 and Šatov :21, hourly 13:00-17:21, exact; the 18:00 and 18:21 slots have no real bus (named). One bus with the real 0-minute turn at Šatov.

- **818**, every 60, 1 bus, window 15:30-17:30
  - Znojmo, nádraží → Šatov, obecní úřad: ok; slots 16:00 17:00, real 16:00 17:00; exact / within 3 / all 7 / 7 / 11; 21 min; typed 59
  - Šatov, obecní úřad → Znojmo, nádraží: ok; slots 16:21 17:21, real 16:21 17:21; exact / within 3 / all 7 / 8 / 10; 32 min; typed 20

### 819 Znojmo - Vrbovec - Dyjákovičky - Chvalovice

One bus all afternoon, alternating Chvalovice village and FREEPORT: the ten trips 13:18 to 17:55 typed as they run, every 480 (the every-120 version had an 18:00 slot with no bus). Off the pattern: 12:20/12:54, 19:00/19:32.

- **819**, every 480, 1 bus, window 13:00-18:00
  - Znojmo, nádraží → Chvalovice: ok; slots 13:18, real 13:18; exact / within 3 / all 1 / 1 / 3; 25 min; typed 257
  - Chvalovice → Znojmo, nádraží: ok; slots 13:44, real 13:44; exact / within 3 / all 1 / 1 / 3; 11 min; typed 283
  - Znojmo, nádraží → Chvalovice: ok; slots 14:18, real 14:18; exact / within 3 / all 1 / 1 / 2; 17 min; typed 317
  - Chvalovice → Znojmo, nádraží: ok; slots 14:39, real 14:39; exact / within 3 / all 1 / 1 / 1; 11 min; typed 338
  - Znojmo, nádraží → Chvalovice, Hatě, FREEPORT: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 4; 30 min; typed 359
  - Chvalovice, Hatě, FREEPORT → Znojmo, nádraží: ok; slots 15:32, real 15:32; exact / within 3 / all 1 / 1 / 4; 23 min; typed 391
  - Znojmo, nádraží → Chvalovice: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 1; 17 min; typed 419
  - Chvalovice → Znojmo, nádraží: ok; slots 16:34, real 16:34; exact / within 3 / all 1 / 1 / 1; 18 min; typed 453
  - Znojmo, nádraží → Chvalovice, Hatě, FREEPORT: ok; slots 17:00, real 17:00; exact / within 3 / all 2 / 2 / 4; 30 min; typed 479
  - Chvalovice, Hatě, FREEPORT → Znojmo, nádraží: ok; slots 17:32, real 17:32; exact / within 3 / all 1 / 1 / 4; 23 min; typed 31

### 822 Znojmo - Práče - Lechovice - Božice - Hrušovany nad Jevišovkou

Znojmo :07 hourly, Hrušovany :30 hourly, exact 13:07-17:07 and 13:30-16:30; three buses (28 Sep vehicle chains: each bus turns about 10 minutes at Hrušovany and 20 at Znojmo). Named empty slots: Znojmo 18:07 (to Božice only), Hrušovany 12:30, 17:30, 18:30. DAPO (factory, two shift trips a day) every 480, one bus.

- **822**, every 60, 3 buses, window 14:20-16:20
  - Znojmo, nádraží → Hrušovany nad Jevišovkou, železniční stanice: ok; slots 15:07 16:07, real 15:07 16:07; exact / within 3 / all 8 / 8 / 9; 73 min; typed 6
  - Hrušovany nad Jevišovkou, železniční stanice → Znojmo, nádraží: ok; slots 14:30 15:30, real 14:30 15:30; exact / within 3 / all 6 / 6 / 6; 76 min; typed 29
- **822 DAPO**, every 480, 1 bus, window 14:00-15:00
  - Hrušovany nad Jevišovkou, Lidická VÚPP → Hrušovany nad Jevišovkou, DAPO: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 2; 5 min; typed 324
  - Hrušovany nad Jevišovkou, DAPO → Hrušovany nad Jevišovkou, Lidická VÚPP: ok; slots 14:31, real 14:31; exact / within 3 / all 1 / 1 / 2; 5 min; typed 330

### 825 Znojmo - Kravsko - Plenkovice - Hluboké Mašůvky

Two roads, each its own line at its real minutes (review): through Kasárna to Hluboké Mašůvky 12:01, 13:21, 14:21 / 12:39, 13:59, 14:59 (two buses), and through Přímětice, Plenkovická and Mramotice, u hřbitova to Plenkovice 15:21, 17:21 / 16:03, 18:03 (one bus); the 16:21 stays at Plenkovice. The old reason ("Hluboké Mašůvky has no other bus") was wrong: 814 serves it.

- **825**, every 480, 2 buses, window 12:00-15:30
  - Znojmo, nádraží → Hluboké Mašůvky, hostinec: ok; slots 12:01 13:21 14:21, real 12:01 13:21 14:21; exact / within 3 / all 4 / 4 / 4; 33 min; typed 180 260 320
  - Hluboké Mašůvky, hostinec → Znojmo, nádraží: ok; slots 12:39 13:59 14:59, real 12:39 13:59 14:59; exact / within 3 / all 4 / 4 / 4; 36 min; typed 218 298 358
- **825 Plenkovice**, every 480, 1 bus, window 15:00-18:30
  - Znojmo, nádraží → Plenkovice, u rybníka: ok; slots 15:21 17:21, real 15:21 16:21 17:21; exact / within 3 / all 2 / 2 / 6; 29 min; typed 20 380
  - Plenkovice, u rybníka → Znojmo, nádraží: ok; slots 16:03 18:03, real 16:03 18:03; exact / within 3 / all 2 / 2 / 6; 32 min; typed 62 422

### 815 Znojmo - Vranovská Ves - Moravské Budějovice

Two licences of IDS JMK line 815 (728815 PSOTA, 795815 TRADO-BUS); no trip is in both. Moravské Budějovice :04, Znojmo :10, hourly, two buses; named empty slots 13:04, 17:04, 18:10 (the card named them twice; now once, 18 Dec fix). Kravsko, škola is only on the Blanné shorts and the Pavlice trip: the round Znojmo 14:40 – Pavlice 15:16 / 15:51 – Znojmo, one bus every 480.

- **815**, every 60, 2 buses, window 14:00-16:00
  - Moravské Budějovice, autobusové nádraží → Znojmo, nádraží: ok; slots 14:04 15:04, real 14:04 15:04; exact / within 3 / all 7 / 7 / 10; 48 min; typed 3
  - Znojmo, nádraží → Moravské Budějovice, autobusové nádraží: ok; slots 14:10 15:10, real 14:10 15:10; exact / within 3 / all 8 / 8 / 11; 48 min; typed 9
- **815 Pavlice**, every 480, 1 bus, window 14:30-16:30
  - Znojmo, nádraží → Pavlice, na kopci: FEWER; slots 14:40, real 14:40 15:10 16:10; exact / within 3 / all 1 / 2 / 15; 36 min; typed 339
  - Pavlice, na kopci → Znojmo, nádraží: FEWER; slots 15:51, real 15:21 15:51 16:21; exact / within 3 / all 1 / 1 / 14; 31 min; typed 410

### Coach Praha – Znojmo Praha – Jihlava – Znojmo

RegioJet Praha – Jihlava – Moravské Budějovice – Znojmo, all stops in Czechia. Znojmo 6:30, 13:00, 16:30, Praha 8:00, 12:00, 18:00. One coach runs Praha 12:00 → Znojmo 15:10 and back 16:30: every 480 with those two, one coach. The other four are off the pattern. On this sheet as its end away from Praha.

- **183102**, every 480, 1 bus, window 11:00-17:00
  - Praha, ÚAN Florenc → Znojmo, nádraží: ok; slots 12:00, real 12:00; exact / within 3 / all 1 / 1 / 3; 190 min; typed 179
  - Znojmo, nádraží → Praha, ÚAN Florenc: ok; slots 16:30, real 13:00 16:30; exact / within 3 / all 1 / 1 / 3; 195 min; typed 449

### 814 Znojmo - Hluboké Mašůvky - Jevišovice - Slatina - Biskupice-Pulkov

Znojmo :01 hourly. Every 120 Znojmo :01 odd – Biskupice and back :58 (13:58 is the Pulkov bus passing Biskupice), all exact, one bus. The even-hour bus runs 14:01 to Pulkov and back 15:25: Pulkov has no other bus, own line every 480, one bus. 16:01 and 19:01 end at Slatina and do not come back (out 6, back 4 at Slatina 13-19): off the pattern.

- **814**, every 120, 1 bus, window 15:30-17:30
  - Znojmo, nádraží → Biskupice-Pulkov, Biskupice: ok; slots 17:01, real 17:01; exact / within 3 / all 3 / 3 / 5; 52 min; typed 0
  - Biskupice-Pulkov, Biskupice → Znojmo, nádraží: ok; slots 15:58, real 15:58; exact / within 3 / all 3 / 3 / 6; 53 min; typed 57
- **814 Pulkov**, every 480, 1 bus, window 13:30-16:30
  - Znojmo, nádraží → Biskupice-Pulkov, Pulkov: ok; slots 14:01, real 14:01; exact / within 3 / all 1 / 1 / 3; 55 min; typed 300
  - Biskupice-Pulkov, Pulkov → Znojmo, nádraží: ok; slots 15:25, real 13:55 15:25; exact / within 3 / all 1 / 1 / 3; 56 min; typed 384

### 108 Brno - Modřice - Pohořelice - Lechovice - Znojmo

All-stops every 30, Brno :25/:55, Znojmo :12/:42, six buses; window 14:00-16:00 exact; named empty slots 12:42, 16:42, 17:42. Express trips listed (no stop of their own). All four Brno – Miroslav, rozcestí shorts run on as 158 (blocks of 28 Sep and 6 Oct, unchanged): 13:40 and 16:40 with the backs 14:48 and 17:47 and the 18:55 to Hostěradice (where the bus sleeps) are one bus, every 480, closed by a 61-minute empty run back (158 + 108 running times); the 14:40 to the bus station 15:33 is a second bus, closed by a 53-minute empty run. The old line typed 14:47 and left the 14:40 and 18:55 out.

- **108**, every 30, 6 buses, window 14:00-16:00
  - Brno, ÚAN Zvonařka → Znojmo, nádraží: ok; slots 14:25 14:55 15:25 15:55, real 14:25 14:55 15:25 15:55; exact / within 3 / all 21 / 21 / 24; 75 min; typed 24
  - Znojmo, nádraží → Brno, ÚAN Zvonařka: ok; slots 14:12 14:42 15:12 15:42, real 14:12 14:42 15:12 15:42; exact / within 3 / all 24 / 24 / 24; 73 min; typed 11
- **108 + 158 Miroslav**, every 480, 1 bus, window 13:30-20:00
  - Brno, ÚAN Zvonařka → Miroslav, rozcestí 4.0: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 3; 45 min; typed 279
  - Miroslav, rozcestí 4.0 → Miroslav, autobusová stanice: not timed (the bus runs on as 158)
  - Miroslav, autobusová stanice → Miroslav, rozcestí 4.0: ok; slots 14:48, real 14:48; exact / within 3 / all 1 / 1 / 3; 12 min; typed 347
  - Miroslav, rozcestí 4.0 → Brno, ÚAN Zvonařka: not timed (the bus runs on as 108)
  - Brno, ÚAN Zvonařka → Miroslav, rozcestí 4.0: ok; slots 16:40, real 16:40; exact / within 3 / all 1 / 1 / 1; 45 min; typed 459
  - Miroslav, rozcestí 4.0 → Miroslav, autobusová stanice: not timed (the bus runs on as 158)
  - Miroslav, autobusová stanice → Miroslav, rozcestí 4.0: ok; slots 17:47, real 17:47; exact / within 3 / all 1 / 1 / 2; 8 min; typed 46
  - Miroslav, rozcestí 4.0 → Brno, ÚAN Zvonařka: not timed (the bus runs on as 108)
  - Brno, ÚAN Zvonařka → Miroslav, rozcestí 4.0: ok; slots 18:55, real 18:55; exact / within 3 / all 1 / 1 / 1; 45 min; typed 114
  - Miroslav, rozcestí 4.0 → Hostěradice, náměstí: not timed (the bus runs on as 158)
  - Hostěradice, náměstí → Brno, ÚAN Zvonařka: not timed (empty, no stops on the way)
- **108 + 158 Miroslav 14:40**, every 480, 1 bus, window 14:00-16:00
  - Brno, ÚAN Zvonařka → Miroslav, rozcestí 4.0: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 1; 45 min; typed 339
  - Miroslav, rozcestí 4.0 → Miroslav, autobusová stanice: not timed (the bus runs on as 158)
  - Miroslav, autobusová stanice → Brno, ÚAN Zvonařka: not timed (empty, no stops on the way)

### 158 Tavíkovice - Horní Dunajovice - Hostěradice - Miroslav - Jiřice u Miroslavi - Břežany - Hrušovany nad Jevišovkou

Read at the Miroslav bus station, typed as they run every 480: towards Břežany 11:32, 13:32-17:32, towards Horní Dunajovice 12:18, 14:18-18:18; three buses (28 Sep chains confirm the turns of 25-30 minutes at Břežany and Horní Dunajovice). The 13:18 Miroslav – Tavíkovice runs on as 443 at 14:14 (same trip numbers as the block 158/112 → 443/64, the bus still meets; 443's route was extended to Moravský Krumlov since September): through, line 158 + 443, which stays a 443 bus for the 15:42 back and returns to Miroslav empty (52 minutes, 158's running time). branch_check "beyond" both ways: ends at Tavíkovice and Hrušovany, covered by 443, 812, 822.

- **158**, every 480, 3 buses, window 11:30-18:30
  - Horní Dunajovice, obecní úřad → Břežany, u hostince: ok; slots 13:06 14:06 15:06 16:06 17:06, real 13:06 14:06 15:06 16:06 17:06; exact / within 3 / all 7 / 7 / 8; 69 min; typed 5 125 245 305 365 425
  - Břežany, u hostince → Horní Dunajovice, obecní úřad: ok; slots 11:42 13:42 14:42 15:42 16:42 17:42, real 11:42 12:42 13:42 14:42 15:42 16:42 17:42; exact / within 3 / all 9 / 9 / 11; 60 min; typed 41 161 281 341 401 461
- **158 + 443**, every 480, 1 bus, window 13:00-17:00
  - Miroslav, autobusová stanice → Tavíkovice, hostinec: ok; slots 13:18, real 13:18 15:18; exact / within 3 / all 1 / 1 / 3; 52 min; typed 257
  - Tavíkovice, hostinec → Moravský Krumlov, železniční stanice: FEWER; slots 14:14, real 13:14 14:14 15:24; exact / within 3 / all 1 / 1 / 9; 56 min; typed 313
  - Moravský Krumlov, železniční stanice → Tavíkovice, hostinec: FEWER; slots 15:42, real 13:42 14:42 15:42; exact / within 3 / all 1 / 1 / 10; 47 min; typed 401
  - Tavíkovice, hostinec → Miroslav, autobusová stanice: not timed (empty, no stops on the way)

### 820 Znojmo - Strachotice - Jaroslavice - Dyjákovice - Hevlín

Znojmo 14:00-17:00 and Hevlín 11:59, 14:59, 15:59, 16:59 typed as they run every 480 (the old hourly line had 13:59 doubled with the real 13:54 of 821 + 820, and empty 18:00); two buses, as the 28 Sep chains show (each bus turns at Hevlín in 5-9 minutes). The 11:59 and 14:59 run through Hrádek, škola; the line takes the road of the 15:59. Hrádek, škola is served by 821 + 820 Hevlín (the 821 13:38 from Velký Karlov), not a coverage exception (card corrected 18 Dec). Jaroslavice round 13:30 / 14:12 (Vrbovec, Načeratice, křižovatka, Oleksovičky, u mostu) every 480, one bus.

- **820**, every 480, 2 buses, window 13:30-17:30
  - Znojmo, nádraží → Hevlín, škola: ok; slots 14:00 15:00 16:00 17:00, real 14:00 15:00 16:00 17:00; exact / within 3 / all 4 / 4 / 6; 50 min; typed 299 359 419 479
  - Hevlín, škola → Znojmo, nádraží: ok; slots 14:59 15:59 16:59, real 14:59 15:59 16:59; exact / within 3 / all 4 / 4 / 8; 49 min; typed 178 358 418 478
- **820 Jaroslavice**, every 480, 1 bus, window 13:00-15:00
  - Znojmo, nádraží → Jaroslavice: FEWER; slots 13:30, real 13:30 14:00 14:30; exact / within 3 / all 1 / 1 / 14; 41 min; typed 269
  - Jaroslavice → Znojmo, nádraží: ok; slots 14:12, real 13:32 14:12; exact / within 3 / all 1 / 1 / 14; 36 min; typed 311

### 821 Znojmo - Tasovice - Hodonice - Dyjákovice - Velký Karlov - Božice

Grouped by the 28 Sep vehicle chains (unchanged on 15 Dec): 821/11 11:10 → 821/18 12:30; 821/63 12:30 → 821/64 13:38 → 821/65 14:44 → 820 Hevlín (block); 821/15 13:04 → 820 → 820/82 → 821/19 → 821/30 16:00 (blocks); 821/21 14:07 → 821/28 15:10 (Božice); 821/27 16:10 → 821/32 17:38; 821/83 13:45 → 821/86 14:22 (Formosa). Lines: 821 (one bus: 11:10, 12:30, Formosa 13:45/14:22, 16:10, 17:38 - the Formosa round is fitted in the 13:10-16:10 wait of the same 821 bus, no change of number), 821 + 820 Hevlín (one bus: 12:30, 13:38, 14:44 on to Hevlín, back empty 49 min), 821 + 820 Velký Karlov (one bus), 821 Božice (one bus; Božice, železniční stanice has no other bus). Four buses, was six. The 15:10, 17:10, 19:10 stay at Velký Karlov (out 6, back 4 at Velký Karlov 11-19). Records: a bus on 821 and 822 the same day on ten days (course 3 / 5); no 821 / 822 turn is in the afternoon timetable, so no line.

- **821**, every 480, 1 bus, window 11:00-18:30
  - Znojmo, nádraží → Velký Karlov: ok; slots 11:10, real 11:10; exact / within 3 / all 2 / 2 / 2; 39 min; typed 129
  - Velký Karlov → Znojmo, nádraží: ok; slots 12:30, real 12:30; exact / within 3 / all 1 / 1 / 2; 40 min; typed 209
  - Znojmo, nádraží → Valtrovice, Formosa: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 2; 31 min; typed 284
  - Valtrovice, Formosa → Znojmo, nádraží: ok; slots 14:22, real 14:22; exact / within 3 / all 1 / 1 / 2; 31 min; typed 321
  - Znojmo, nádraží → Velký Karlov: FEWER; slots 16:10, real 15:10 16:10 17:10; exact / within 3 / all 1 / 1 / 6; 39 min; typed 429
  - Velký Karlov → Znojmo, nádraží: ok; slots 17:38, real 17:38; exact / within 3 / all 1 / 1 / 2; 42 min; typed 37
- **821 Božice**, every 480, 1 bus, window 14:00-16:30
  - Znojmo, nádraží → Božice, škola: ok; slots 14:07, real 14:07; exact / within 3 / all 1 / 1 / 2; 50 min; typed 306
  - Božice, škola → Znojmo, nádraží: ok; slots 15:10, real 15:10; exact / within 3 / all 2 / 2 / 2; 50 min; typed 369
- **821 + 820 Velký Karlov**, every 480, 1 bus, window 13:00-17:00
  - Znojmo, nádraží → Dyjákovice, škola: ok; slots 13:04, real 13:04; exact / within 3 / all 1 / 1 / 5; 40 min; typed 243
  - Dyjákovice, škola → Hevlín, škola: not timed (the bus runs on as 820)
  - Hevlín, škola → Dyjákovice, škola: FEWER; slots 13:54, real 13:54 14:59 15:59 16:59; exact / within 3 / all 1 / 1 / 10; 6 min; typed 293
  - Dyjákovice, škola → Velký Karlov: not timed (the bus runs on as 821)
  - Velký Karlov → Znojmo, nádraží: ok; slots 16:00, real 15:18 16:00; exact / within 3 / all 1 / 1 / 4; 40 min; typed 419
- **821 + 820 Hevlín**, every 480, 1 bus, window 12:00-16:00
  - Znojmo, nádraží → Velký Karlov: ok; slots 12:30, real 12:30; exact / within 3 / all 1 / 1 / 2; 42 min; typed 209
  - Velký Karlov → Znojmo, nádraží: ok; slots 13:38, real 13:38; exact / within 3 / all 1 / 1 / 3; 48 min; typed 277
  - Znojmo, nádraží → Dyjákovice, škola: FEWER; slots 14:44, real 14:07 14:44 15:10; exact / within 3 / all 1 / 1 / 9; 40 min; typed 343
  - Dyjákovice, škola → Hevlín, škola: not timed (the bus runs on as 820)
  - Hevlín, škola → Znojmo, nádraží: not timed (empty, no stops on the way)

### 811 Znojmo - Tvořihráz - Žerotice - Horní Dunajovice - Višňové - Trstěnice

Every 811 that reaches Trstěnice runs on as 444 (blocks 28 Sep and 6 Oct: 14:56, 15:56/15:59, 16:56/16:59, 17:56/17:59, 19:50) and the 444 15:30 runs on at Višňové as 811 16:03 (block, both days). Both directions through, so one circuit every 60, Znojmo :58, Trstěnice :59 (timed), Moravský Krumlov :30, Višňové untimed; three buses; kept as one line (review accepted). The Višňové turns 15:02 → 15:03 (444 14:30 → 811 8) and 17:02 → 17:13 (444 16:30 → 811 36) have no block (only 444/7 → 811/10 16:02/16:03 has one): named on the card as approximations, the line's turns, not known from the timetable. Trstěnice leg typed by the 15:59/17:59 road through Rybníky; the 14:56 goes through Dobelice, obecní úřad (coverage exception). Named empty slots: Znojmo 12:58, 13:58 (13:51), 17:58, Trstěnice 12:59, Moravský Krumlov 12:30, 13:30 (12:55), 17:30, 18:30 (18:55).

- **811 + 444**, every 60, 3 buses, window 15:30-17:30
  - Znojmo, nádraží → Trstěnice: ok; slots 15:58 16:58, real 15:58 16:58; exact / within 3 / all 7 / 7 / 11; 58 min; typed 57
  - Trstěnice → Moravský Krumlov, autobusové nádraží: ok; slots 15:59 16:59, real 15:59 16:59; exact / within 3 / all 6 / 7 / 10; 27 min; typed 58
  - Moravský Krumlov, autobusové nádraží → Višňové, náměstí: ok; slots 15:30 16:30, real 15:30 16:30; exact / within 3 / all 3 / 3 / 8; 32 min; typed 29
  - Višňové, náměstí → Znojmo, nádraží: not timed (the bus runs on as 811)

### 444 Moravský Krumlov - Vémyslice - Trstěnice - Višňové

On the card of 811 (one circuit). Card corrected 18 Dec: the 444 trips from Trstěnice are 811 buses running on (blocks), the 15:30 runs on as 811 16:03 (block), the 14:30 and 16:30 are taken on as 811 15:03 and 17:13 with no evidence (approximate), and the 12:20 and 13:50 start at Višňové, škola (off the pattern), so not every 444 bus comes from or runs on as 811.


### 812 Znojmo - Plaveč - Běhařovice - Tavíkovice - Rouchovany - Dukovany

Grouped by the 28 Sep chains: 812/72 11:45 → 812/71 13:01 → 812/74 14:50 (then 16:21) is one bus (812); 812/5 14:21 → 812/6 15:36 (Rouchovany, one bus); 812/29 11:17 → 443/92 12:24 (block) and on as 443 13:42 → 15:24 (chain 443/61 → 443/66), back empty 58 min by the direct road (443 station → Kavalírka 6 min, then 432's road to Znojmo 52; was 101 min via Tavíkovice). The 13:10 → 13:42 turn at the station is in no chain (in September 443/92 ended at Rešice and ran on as 447/43, and 443/61 came from 442/37, block): named on the card as approximate. 812/41 15:21 → 443/112 16:24 to Horní Kounice (block 537, 16:18/16:24: through) is now its own line with the 3:53 / 4:05 block back (443/111 → 812/42, block 535; typed at the 19:53 / 20:05 repeats), closed at Znojmo with no empty run. 812/28 16:45 → 812/31 18:21 → 443/94 19:16 (chain and block 534) to Horní Kounice is a second line, closed by an 11-minute empty run Horní Kounice → Tavíkovice (443's running time; the real Horní Kounice → Tavíkovice is 11 min, the old line's 10-minute hop would have missed the 16:45). Two buses sleep at Horní Kounice and the timetable does not show which takes the morning trips (said on the card); this pairing needs 11 empty minutes, the other (3:53 / 4:05 on the 16:45 line) 123 (69 + 54), same two buses. Five buses, was four. Off: Tavíkovice 13:00, Plaveč shorts.

- **812**, every 480, 1 bus, window 11:30-17:30
  - Znojmo, nádraží → Tavíkovice, hostinec: ok; slots 13:01 16:21, real 13:01 16:21; exact / within 3 / all 2 / 2 / 4; 54 min; typed 240 440
  - Tavíkovice, hostinec → Znojmo, nádraží: FEWER; slots 11:45 14:50, real 11:45 13:00 14:50 15:47; exact / within 3 / all 2 / 2 / 7; 54 min; typed 164 349
- **812 Rouchovany**, every 480, 1 bus, window 14:00-17:00
  - Znojmo, nádraží → Rouchovany: ok; slots 14:21, real 14:21; exact / within 3 / all 1 / 1 / 2; 72 min; typed 320
  - Rouchovany → Znojmo, nádraží: ok; slots 15:36, real 15:36; exact / within 3 / all 1 / 1 / 3; 69 min; typed 395
- **812 + 443**, every 480, 1 bus, window 11:00-16:30
  - Znojmo, nádraží → Tavíkovice, hostinec: ok; slots 11:17, real 11:17; exact / within 3 / all 1 / 1 / 1; 61 min; typed 136
  - Tavíkovice, hostinec → Moravský Krumlov, železniční stanice: ok; slots 12:24, real 12:24 13:14; exact / within 3 / all 1 / 1 / 3; 46 min; typed 203
  - Moravský Krumlov, železniční stanice → Tavíkovice, hostinec: FEWER; slots 13:42, real 11:42 12:42 13:42 14:42 15:42; exact / within 3 / all 2 / 2 / 10; 47 min; typed 281
  - Tavíkovice, hostinec → Moravský Krumlov, železniční stanice: ok; slots 15:24, real 14:14 15:24; exact / within 3 / all 2 / 2 / 6; 46 min; typed 383
  - Moravský Krumlov, železniční stanice → Znojmo, nádraží: not timed (empty, no stops on the way)
- **812 + 443 Horní Kounice**, every 480, 1 bus, window 15:00-21:00
  - Znojmo, nádraží → Tavíkovice, hostinec: ok; slots 15:21, real 15:21; exact / within 3 / all 1 / 1 / 3; 57 min; typed 380
  - Tavíkovice, hostinec → Horní Kounice: FEWER; slots 16:24, real 15:24 16:24 17:24 18:24 19:16; exact / within 3 / all 1 / 1 / 12; 11 min; typed 443
  - Horní Kounice → Tavíkovice, hostinec: EMPTY; slots 19:53(-), real 15:20 16:18 18:18 20:18; exact / within 3 / all 0 / 0 / 12; 11 min; typed 172
  - Tavíkovice, hostinec → Znojmo, nádraží: not timed (the bus runs on as 812)
- **812 + 443 Horní Kounice 16:45**, every 480, 1 bus, window 16:30-20:00
  - Tavíkovice, hostinec → Znojmo, nádraží: ok; slots 16:45, real 16:45; exact / within 3 / all 1 / 1 / 2; 58 min; typed 464
  - Znojmo, nádraží → Tavíkovice, hostinec: ok; slots 18:21, real 18:21; exact / within 3 / all 1 / 1 / 1; 54 min; typed 80
  - Tavíkovice, hostinec → Horní Kounice: not timed (the bus runs on as 443)
  - Horní Kounice → Tavíkovice, hostinec: not timed (empty, no stops on the way)

### 432 Ivančice - Moravský Krumlov - Hostěradice - Prosiměřice - Suchohrdly - Znojmo

Grouped by the 28 Sep vehicle chains (the same trip numbers and minutes on 15 Dec): 432/12 13:29 → 17 → 14 → 19 → 50 15:29 → 432/49 16:38 → 810/94 17:26 (block) is one bus, which also takes 432/45 12:58 (the 406 through bus, its chain ends at Moravský Krumlov 13:21; free join at the chain break, 8 min), back empty 76 min (432's running time); 432/96 12:49 → 432/93 13:38 → Znojmo 14:53, then 432/16 14:56 → 432/21 16:58 to Moravský Krumlov (free join at Znojmo, 3 min; both chains end / start there), one bus; 432/301 15:58 → 432/302 16:29 (chain), one bus; the long trips left (Ivančice 11:38, 12:38, 14:38, 15:38, 17:38, Znojmo 12:56, 13:56, 15:56, 16:56, 18:56) two buses. Five buses; the trips typed by kind (long every 480, shorts every 480, 432 + 810) needed six (the short line needed two, not the one its card said). 406 Bohunice 12:19 → Ivančice 12:57 runs on as 432 12:58 (block): it stays apart because that 406 trip is a slot of Brno-venkov's every-15 line and cannot leave it (18 Dec rule); the 12:58 is typed here. The 12:49 is now typed by its own trip (round the town by Polánka), so the old path_check finding is gone. The long leg towards Znojmo takes its stop list from the 12:38 (via Petrovice, as the 12:38, 15:38 and 17:38 run; it was the 14:38's via Kadov); the 11:38 and 14:38 via Kadov are named on the card (Kadov is on the 13:38, Petrovice on 445), as is the 15:56's extra stop Ivančice, Budkovice.

- **432**, every 480, 2 buses, window 11:30-19:00
  - Ivančice, náměstí → Znojmo, nádraží: ok; slots 11:38 12:38 14:38 15:38 17:38, real 11:38 12:38 14:38 15:38 17:38; exact / within 3 / all 6 / 6 / 8; 75 min; typed 37 157 217 337 397
  - Znojmo, nádraží → Ivančice, náměstí: ok; slots 12:56 13:56 15:56 16:56 18:56, real 12:56 13:56 15:56 16:56 18:56; exact / within 3 / all 7 / 7 / 8; 76 min; typed 115 235 295 415 475
- **432 Moravský Krumlov**, every 480, 1 bus, window 15:30-17:30
  - Ivančice, náměstí → Moravský Krumlov, autobusové nádraží: ok; slots 15:58, real 15:38 15:58; exact / within 3 / all 1 / 1 / 4; 23 min; typed 417
  - Moravský Krumlov, autobusové nádraží → Ivančice, náměstí: ok; slots 16:29, real 16:29 16:49; exact / within 3 / all 1 / 1 / 5; 24 min; typed 448
- **432 Moravský Krumlov 12:49**, every 480, 1 bus, window 12:30-17:30
  - Moravský Krumlov, autobusové nádraží → Ivančice, náměstí: ok; slots 12:49, real 12:49; exact / within 3 / all 1 / 1 / 5; 23 min; typed 228
  - Ivančice, náměstí → Znojmo, nádraží: ok; slots 13:38, real 13:38; exact / within 3 / all 1 / 1 / 1; 75 min; typed 277
  - Znojmo, nádraží → Ivančice, náměstí: ok; slots 14:56, real 14:56; exact / within 3 / all 1 / 1 / 1; 76 min; typed 355
  - Ivančice, náměstí → Moravský Krumlov, autobusové nádraží: ok; slots 16:58, real 16:38 16:58; exact / within 3 / all 2 / 2 / 7; 23 min; typed 477
- **432 + 810**, every 480, 1 bus, window 12:30-18:30
  - Ivančice, náměstí → Moravský Krumlov, autobusové nádraží: ok; slots 12:58, real 12:38 12:58; exact / within 3 / all 1 / 1 / 7; 23 min; typed 237
  - Moravský Krumlov, autobusové nádraží → Ivančice, náměstí: ok; slots 13:29, real 13:29 13:49; exact / within 3 / all 1 / 1 / 4; 24 min; typed 268
  - Ivančice, náměstí → Moravský Krumlov, autobusové nádraží: ok; slots 13:58, real 13:38 13:58; exact / within 3 / all 1 / 1 / 4; 23 min; typed 297
  - Moravský Krumlov, autobusové nádraží → Ivančice, náměstí: ok; slots 14:29, real 14:29 14:49; exact / within 3 / all 1 / 1 / 4; 24 min; typed 328
  - Ivančice, náměstí → Moravský Krumlov, autobusové nádraží: ok; slots 14:58, real 14:38 14:58; exact / within 3 / all 1 / 1 / 4; 23 min; typed 357
  - Moravský Krumlov, autobusové nádraží → Ivančice, náměstí: ok; slots 15:29, real 15:29 15:49; exact / within 3 / all 1 / 1 / 4; 24 min; typed 388
  - Ivančice, náměstí → Hostěradice, náměstí: FEWER; slots 16:38, real 12:38 13:38 14:38 15:38 16:38 17:38; exact / within 3 / all 1 / 1 / 10; 46 min; typed 457
  - Hostěradice, náměstí → Znojmo, nádraží: ok; slots 17:26, real 17:26; exact / within 3 / all 1 / 2 / 7; 42 min; typed 25
  - Znojmo, nádraží → Ivančice, náměstí: not timed (empty, no stops on the way)

### 810 Znojmo - Bantice - Oleksovice - Hostěradice - Miroslav

Znojmo 11:42, 12:42, 13:42, 14:52, 15:12, 16:42, 17:32; back 13:28, 14:18, 15:26, 17:26 (through 432). No afternoon bus comes back from Miroslav or Hostěradice (Miroslav out 3, back 0 13-19): buses going home, off the pattern. The line is the two exact Oleksovice rounds (12:42/13:28, 13:42/14:18; the second turns in 0 minutes), every 480, two buses. Passing check ONE WAY at Znojmo: these going-home buses.

- **810**, every 480, 2 buses, window 12:30-14:30
  - Znojmo, nádraží → Oleksovice, hostinec: ok; slots 12:42 13:42, real 12:42 13:42; exact / within 3 / all 2 / 2 / 2; 36 min; typed 221 281
  - Oleksovice, hostinec → Znojmo, nádraží: ok; slots 13:28 14:18, real 13:28 14:18; exact / within 3 / all 2 / 2 / 9; 32 min; typed 267 317

### 816 Znojmo - Vranov nad Dyjí - Lančov - Vratěnín

The Znojmo – Lesná – Vranov road: out of Znojmo 11:02-19:02 about hourly, back through Vranov 12:15-18:15 hourly. Typed by variants (Step 5): Vratěnín (13:32, 15:02, 17:02 / 11:28, 15:28, 17:28), the Vranov round 14:32 / 15:15 with the 13:02, and the through rounds of the blocks (Dešná, Podhradí, Šumná, 830 + 816, 831 + 816). Now typed too: Znojmo 13:02, 14:02 and 16:02 to Vranov and their continuations 830 14:45, 15:13, 16:25 and 831 17:35. The chains confirm only 816/96 → 816/15 (the Šumná bus's next trip is the 16:02) and 830/183 → 184 → 185; 816/11 → 831/11, 816/183 → 830/183 and 816/15 → 831/15 have the same trip numbers but no block and no chain (816/183 ends its chain at Vranov 14:34), so they are switching. Counted with 05_schedule in sandbox copies (scratch fin/variant.py), every real trip typed: all apart 12 buses on the 816 / 830 / 831 lines (each one-way trip closed by an empty run at real running time), 13:02 joined to 831 + 816 10, as typed now 10. 816/183 → 830/183 saves a bus (816 + 830 Štítary, empty Štítary → Znojmo 46 min = 830 11 + 816 35); 816/15 → 831/15 saves a bus (816 + 830 Šumná + 831, empty Uherčice → Znojmo 71 min as the Vratěnín trips run); 816/11 → 831/11 is a tie (the 13:02 sits on 816 Vranov with an empty run Vranov → Znojmo 33 min, or on 831 + 816 with the same empty run after 18:34): apart, the turn named on the cards of 816 and 831. Off the pattern: the 19:02 (going home). Passing check ONE WAY at náměstí Svobody: the untimed through legs.

- **816 Vratěnín**, every 480, 2 buses, window 13:00-19:00
  - Znojmo, nádraží → Vratěnín: ok; slots 13:32 15:02 17:02, real 13:32 15:02 17:02; exact / within 3 / all 4 / 4 / 6; 78 min; typed 1 271 361
  - Vratěnín → Znojmo, nádraží: ok; slots 15:28 17:28, real 13:28 15:28 17:28; exact / within 3 / all 5 / 5 / 8; 80 min; typed 27 147 387
- **816 Vranov**, every 480, 1 bus, window 12:30-16:00
  - Znojmo, nádraží → Vranov nad Dyjí, Zámecký hotel: ok; slots 13:02, real 13:02 13:32; exact / within 3 / all 1 / 1 / 3; 34 min; typed 241
  - Vranov nad Dyjí, Zámecký hotel → Znojmo, nádraží: not timed (empty, no stops on the way)
  - Znojmo, nádraží → Vranov nad Dyjí, Zámecký hotel: ok; slots 14:32, real 14:32 15:02; exact / within 3 / all 1 / 1 / 3; 34 min; typed 331
  - Vranov nad Dyjí, Zámecký hotel → Znojmo, nádraží: FEWER; slots 15:15, real 13:15 14:12 15:15; exact / within 3 / all 1 / 1 / 14; 33 min; typed 374
- **816 + 830 Dešná**, every 480, 1 bus, window 11:00-15:00
  - Znojmo, nádraží → Vratěnín: ok; slots 11:02, real 11:02; exact / within 3 / all 2 / 2 / 2; 78 min; typed 121
  - Vratěnín → Dešná: ok; slots 12:40, real 12:40; exact / within 3 / all 1 / 1 / 1; 22 min; typed 219
  - Dešná → Vratěnín: ok; slots 13:07, real 13:07; exact / within 3 / all 1 / 1 / 1; 21 min; typed 246
  - Vratěnín → Znojmo, nádraží: not timed (the bus runs on as 816)
- **816 + 831 Podhradí**, every 480, 1 bus, window 12:00-14:00
  - Znojmo, nádraží → Vranov nad Dyjí, Zámecký hotel: ok; slots 12:02, real 12:02; exact / within 3 / all 1 / 1 / 4; 32 min; typed 181
  - Vranov nad Dyjí, Zámecký hotel → Podhradí nad Dyjí: not timed (the bus runs on as 831)
  - Podhradí nad Dyjí → Vranov nad Dyjí, Zámecký hotel: ok; slots 12:53, real 12:53; exact / within 3 / all 1 / 1 / 6; 21 min; typed 232
  - Vranov nad Dyjí, Zámecký hotel → Znojmo, nádraží: not timed (the bus runs on as 816)
- **816 + 830 Šumná + 831**, every 480, 1 bus, window 13:30-18:30
  - Znojmo, nádraží → Lesná, penzion: FEWER; slots 13:55, real 13:32 13:55 14:02 14:32 14:55 15:02 16:02 17:02 18:02; exact / within 3 / all 1 / 1 / 19; 29 min; typed 294
  - Lesná, penzion → Šumná, obecní úřad: not timed (the bus runs on as 830)
  - Šumná, obecní úřad → Lesná, penzion: FEWER; slots 14:51, real 13:51 14:21 14:51 15:21 16:21 18:21; exact / within 3 / all 1 / 1 / 14; 3 min; typed 350
  - Lesná, penzion → Znojmo, nádraží: not timed (the bus runs on as 816)
  - Znojmo, nádraží → Vranov nad Dyjí, Zámecký hotel: ok; slots 16:02, real 16:02 17:02; exact / within 3 / all 1 / 1 / 4; 32 min; typed 421
  - Vranov nad Dyjí, Zámecký hotel → Uherčice, u parku: FEWER; slots 17:35, real 14:05 15:35 17:35; exact / within 3 / all 1 / 1 / 6; 31 min; typed 34
  - Uherčice, u parku → Znojmo, nádraží: not timed (empty, no stops on the way)
- **816 + 830 Štítary**, every 480, 1 bus, window 13:30-17:30
  - Znojmo, nádraží → Vranov nad Dyjí, Zámecký hotel: ok; slots 14:02, real 14:02; exact / within 3 / all 2 / 2 / 2; 32 min; typed 301
  - Vranov nad Dyjí, Zámecký hotel → Štítary, obecní úřad: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 2; 22 min; typed 344
  - Štítary, obecní úřad → Lesná, penzion: FEWER; slots 15:13, real 13:43 14:13 15:13 16:13; exact / within 3 / all 1 / 1 / 13; 11 min; typed 372
  - Lesná, penzion → Štítary, obecní úřad: FEWER; slots 16:25, real 14:25 14:55 15:25 16:25 17:25; exact / within 3 / all 1 / 1 / 13; 12 min; typed 444
  - Štítary, obecní úřad → Znojmo, nádraží: not timed (empty, no stops on the way)

### 830 Vranov nad Dyjí - Lesná - Šumná - Bítov - Lubnice - Dešná

Lesná – Lubnice bus typed as it runs every 480: Lesná 12:25, 14:25, Lubnice 13:21, 15:31 (the every-120 line typed 16:25, 18:25 and Lubnice 17:31, which have no such trip); one bus. The second bus (830 + 816) as before, all legs real. Vranov 14:45 – Štítary, 15:13 – Lesná and 16:25 – Štítary are now typed on 816 + 830 Štítary (card of 816). Off: Bítov 12:53, Lesná 17:25, 19:25, Lubnice 19:12.

- **830**, every 480, 1 bus, window 12:00-16:30
  - Lesná, penzion → Lubnice, škola: ok; slots 12:25 14:25, real 12:25 14:25; exact / within 3 / all 2 / 2 / 4; 50 min; typed 204 324
  - Lubnice, škola → Lesná, penzion: ok; slots 13:21 15:31, real 13:21 15:31; exact / within 3 / all 2 / 2 / 4; 53 min; typed 260 390
- **830 + 816**, every 480, 1 bus, window 13:00-18:30
  - Lesná, penzion → Štítary, obecní úřad: FEWER; slots 13:25, real 13:25 14:25 14:55 15:25 16:25 17:25; exact / within 3 / all 1 / 1 / 13; 12 min; typed 264
  - Štítary, obecní úřad → Lesná, penzion: FEWER; slots 13:43, real 13:13 13:43 14:13 15:13 16:13 18:13; exact / within 3 / all 1 / 1 / 13; 11 min; typed 282
  - Lesná, penzion → Znojmo, nádraží: not timed (the bus runs on as 816)
  - Znojmo, nádraží → Lesná, penzion: FEWER; slots 14:55, real 13:02 13:32 13:55 14:02 14:32 14:55 15:02 16:02 17:02 18:02; exact / within 3 / all 1 / 1 / 19; 29 min; typed 354
  - Lesná, penzion → Bítov, náměstí: not timed (the bus runs on as 830)
  - Bítov, náměstí → Lesná, penzion: FEWER; slots 17:53, real 13:42 15:53 17:53; exact / within 3 / all 1 / 1 / 9; 31 min; typed 52

### 831 Vranov nad Dyjí - Podhradí nad Dyjí - Uherčice

The bus of 14:05 as it runs: Uherčice twice, 16:42 on as 816 to Znojmo 17:48 (block), back on the real 816 18:02 to Vranov. One bus. Its 13:02 from Znojmo (816/11 → 831/11, no block) is not joined: a tie (card of 816). The 17:35 is typed on 816 + 830 Šumná + 831 (816/15 → 831/15, joined as it saves a bus); the 19:35 stays at Uherčice. 831 14:42 → 816 15:15: switching, apart 1 / joined 2: apart.

- **831 + 816**, every 480, 1 bus, window 14:00-18:30
  - Vranov nad Dyjí, Zámecký hotel → Uherčice, u parku: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 3; 31 min; typed 304
  - Uherčice, u parku → Vranov nad Dyjí, Zámecký hotel: ok; slots 14:42, real 14:42; exact / within 3 / all 1 / 1 / 3; 32 min; typed 341
  - Vranov nad Dyjí, Zámecký hotel → Uherčice, u parku: ok; slots 15:35, real 15:35 17:35; exact / within 3 / all 1 / 1 / 3; 31 min; typed 394
  - Uherčice, u parku → Vranov nad Dyjí, Zámecký hotel: ok; slots 16:42, real 16:42; exact / within 3 / all 1 / 1 / 2; 32 min; typed 461
  - Vranov nad Dyjí, Zámecký hotel → Znojmo, nádraží: not timed (the bus runs on as 816)
  - Znojmo, nádraží → Vranov nad Dyjí, Zámecký hotel: FEWER; slots 18:02, real 14:02 14:32 15:02 16:02 17:02 18:02; exact / within 3 / all 1 / 1 / 16; 32 min; typed 61

### 443 Moravský Krumlov - Vémyslice - Tulešice - Horní Kounice - Tavíkovice

The buses that come from 812 and 158 at Tavíkovice run most of 443 (12:24, 13:42, 15:24 and 14:14, 15:42, and the Horní Kounice trips 16:24, 19:16). The rest typed as it runs every 480: Moravský Krumlov 11:42, 12:42, 14:42, Tavíkovice 13:14, 17:24, 18:24; two buses, was four. The 17:42 stays at Tavíkovice. Path check: the 13:14 goes by Dobelice, obecní úřad (coverage exception) and Petrovice (445).

- **443**, every 480, 2 buses, window 11:30-19:00
  - Moravský Krumlov, železniční stanice → Tavíkovice, hostinec: FEWER; slots 11:42 12:42 14:42, real 11:42 12:42 13:42 14:42 15:42 17:42; exact / within 3 / all 4 / 4 / 10; 49 min; typed 161 221 341
  - Tavíkovice, hostinec → Moravský Krumlov, železniční stanice: FEWER; slots 13:14 17:24 18:24, real 12:24 13:14 14:14 15:24 17:24 18:24; exact / within 3 / all 4 / 4 / 9; 46 min; typed 23 83 253

### 441 Moravský Krumlov - Jamolice - Dukovany - Rouchovany - Hrotovice

Moravský Krumlov, železniční stanice :42 hourly to Dukovany, with three ends: EDU (14:42, 16:42; back 15:38, 17:38), Hrotovice through Slavětice (15:42, 18:42; back 16:28, 19:28) and the village (13:42, 19:42; back 12:43, 14:15). Step 5: EDU and Hrotovice are each one bus and its own line every 480, exact; the village trips are off the pattern (their stops are on both). The Hrotovice bus turns in 0 minutes (lay 0).

- **441 EDU**, every 480, 1 bus, window 14:30-18:30
  - Moravský Krumlov, železniční stanice → Dukovany, EDU: ok; slots 14:42 16:42, real 14:42 16:42; exact / within 3 / all 2 / 2 / 4; 36 min; typed 341 461
  - Dukovany, EDU → Moravský Krumlov, železniční stanice: ok; slots 15:38 17:38, real 15:38 17:38; exact / within 3 / all 2 / 2 / 2; 34 min; typed 37 397
- **441 Hrotovice**, every 480, 1 bus, window 15:30-19:30
  - Moravský Krumlov, železniční stanice → Hrotovice, autobusové nádraží: ok; slots 15:42 18:42, real 15:42 18:42; exact / within 3 / all 2 / 2 / 3; 46 min; typed 101 401
  - Hrotovice, autobusové nádraží → Moravský Krumlov, železniční stanice: ok; slots 16:28 19:28, real 16:28 19:28; exact / within 3 / all 2 / 2 / 3; 44 min; typed 147 447

### 442 Moravský Krumlov - Dolní Dubňany - Rouchovany - Hrotovice

Hrotovice: Moravský Krumlov 11:42, 14:42 and Hrotovice 13:10, 16:10, one bus, every 480 exact. Rouchovany: out 13:42 (railway station, 13:50 at the bus station), 14:30, 16:42, 18:42; back 14:24, 15:12. Out 4, back 2: the 16:42 and 18:42 stay at Rouchovany (morning trips start there): off the pattern. Every 480 from the bus station, two buses (0-minute turn 14:24/14:24). Passing check ONE WAY at the railway station: those going-home buses.

- **442 Hrotovice**, every 480, 1 bus, window 11:30-17:30
  - Moravský Krumlov, železniční stanice → Hrotovice, autobusové nádraží: ok; slots 11:42 14:42, real 11:42 14:42; exact / within 3 / all 2 / 2 / 3; 51 min; typed 161 341
  - Hrotovice, autobusové nádraží → Moravský Krumlov, železniční stanice: ok; slots 13:10 16:10, real 13:10 16:10; exact / within 3 / all 2 / 2 / 3; 54 min; typed 249 429
- **442 Rouchovany**, every 480, 2 buses, window 13:30-15:30
  - Moravský Krumlov, autobusové nádraží → Rouchovany: ok; slots 13:50 14:30, real 13:50 14:30; exact / within 3 / all 2 / 2 / 6; 34 min; typed 289 329
  - Rouchovany → Moravský Krumlov, autobusové nádraží: ok; slots 14:24 15:12, real 14:24 15:12; exact / within 3 / all 2 / 2 / 6; 34 min; typed 323 371

### 440 Moravský Krumlov,,průmyslová zóna - Moravský Krumlov,,žel.st. - Moravský Krumlov,,nám. - Moravský Krumlov,Rakšice - Moravský Krumlov,,žel.st. - Moravský Krumlov,,průmyslová zóna

ADOSA town line, one bus all afternoon: 11:42 station – Rakšice, 13:14 Rakšice – průmyslová zóna, 14:09 průmyslová zóna – station, loops 15:12, 16:12, 16:42, 17:12, 17:42. One circuit every 480, all eight entries exact; the industrial zone has no other bus. 18:12 / 19:49 off. Step 4 FEWER on the first leg: the window holds the loops, which are later legs of the same circuit.

- **MHD Moravský Krumlov**, every 480, 1 bus, window 11:30-18:30
  - Moravský Krumlov, železniční stanice → Moravský Krumlov, Rakšice, restaurace: FEWER; slots 11:42, real 11:42 15:12 16:12 16:42 17:12 17:42 18:12; exact / within 3 / all 1 / 1 / 15; 19 min; typed 161
  - Moravský Krumlov, Rakšice, restaurace → Moravský Krumlov, průmyslová zóna: ok; slots 13:14, real 13:14; exact / within 3 / all 1 / 1 / 3; 24 min; typed 253
  - Moravský Krumlov, průmyslová zóna → Moravský Krumlov, železniční stanice: ok; slots 14:09, real 14:09; exact / within 3 / all 1 / 2 / 3; 30 min; typed 308
  - Moravský Krumlov, železniční stanice → Moravský Krumlov, železniční stanice: ok; slots 15:12, real 14:13 15:12; exact / within 3 / all 2 / 2 / 9; 27 min; typed 371
  - Moravský Krumlov, železniční stanice → Moravský Krumlov, železniční stanice: ok; slots 16:12, real 16:12; exact / within 3 / all 1 / 1 / 1; 27 min; typed 431
  - Moravský Krumlov, železniční stanice → Moravský Krumlov, železniční stanice: ok; slots 16:42, real 16:42; exact / within 3 / all 2 / 2 / 2; 27 min; typed 461
  - Moravský Krumlov, železniční stanice → Moravský Krumlov, železniční stanice: ok; slots 17:12, real 17:12; exact / within 3 / all 1 / 1 / 1; 27 min; typed 11
  - Moravský Krumlov, železniční stanice → Moravský Krumlov, železniční stanice: ok; slots 17:42, real 17:42; exact / within 3 / all 1 / 1 / 1; 27 min; typed 41

### 445 Moravský Krumlov - Petrovice - Miroslavské Knínice - Miroslav

Hourly :57 / :27, one bus (1-minute turn at Miroslav); named empty slots 12:57, 14:57, 14:27. The second early-afternoon bus is off the pattern. The Kadov shorts are listed (Step 8): Kadov is on 432 (review; the old "Kadov has no other bus" was wrong, -1 bus). Passing check EACH WAY at Miroslav, kostel: these Kadov shorts.

- **445**, every 60, 1 bus, window 15:30-17:30
  - Moravský Krumlov, autobusové nádraží → Miroslav, autobusová stanice: ok; slots 15:57 16:57, real 15:57 16:57; exact / within 3 / all 10 / 10 / 14; 29 min; typed 56
  - Miroslav, autobusová stanice → Moravský Krumlov, autobusové nádraží: ok; slots 16:27 17:27, real 16:27 17:27; exact / within 3 / all 8 / 8 / 12; 28 min; typed 26

### 450 Miroslav - Olbramovice - Branišovice - Jiřice u Miroslavi

One bus as it runs, every 480: Miroslav 13:10, 14:46, 16:46, Jiřice 14:06, 15:36, 17:36 (the 28 Sep chains run the bus the same way). The 18:46 stays at Jiřice; off the pattern: Miroslav 12:10 and 15:46, Jiřice 12:01 and 13:01. Card corrected 18 Dec (it was garbled and listed the typed 13:10 and 14:06 as off the pattern).

- **450**, every 480, 1 bus, window 13:00-18:30
  - Miroslav, autobusová stanice → Jiřice u Miroslavi: ok; slots 13:10 14:46 16:46, real 13:10 14:46 15:46 16:46; exact / within 3 / all 3 / 3 / 10; 39 min; typed 249 345 465
  - Jiřice u Miroslavi → Miroslav, autobusová stanice: ok; slots 14:06 15:36 17:36, real 13:01 14:06 15:36 17:36; exact / within 3 / all 3 / 3 / 8; 39 min; typed 35 305 395

### 104 Brno - Pohořelice - Vlasatice - Hrušovany nad Jevišovkou - Hevlín

Brno :10 – Hevlín hourly, Hevlín :07 – Brno 14:07-16:07, four buses; named empty slots Hevlín 13:07, 17:07, 18:07 and Brno 18:10 (18:15). From 16:59 the Hevlín buses run :59 only to Pohořelice (going home). The JDF ends at Hevlín (GTFS to Laa an der Thaya). Pastviny: coverage exception.

- **104**, every 60, 4 buses, window 14:00-16:00
  - Brno, ÚAN Zvonařka → Hevlín, škola: ok; slots 14:10 15:10, real 14:10 15:10; exact / within 3 / all 6 / 6 / 10; 93 min; typed 9
  - Hevlín, škola → Brno, ÚAN Zvonařka: ok; slots 14:07 15:07, real 14:07 15:07; exact / within 3 / all 3 / 6 / 8; 93 min; typed 6

### 164 Pohořelice - Loděnice - Olbramovice - Moravský Krumlov

Pohořelice 14:39-17:39 and Moravský Krumlov 14:34-17:41 typed as they run every 480 (the every-60 line also left Pohořelice at 13:39, which is the through bus to 446: two buses where one runs); two buses. 164 + 446 through rounds as before (blocks both days).

- **164**, every 480, 2 buses, window 14:00-18:00
  - Pohořelice, náměstí → Moravský Krumlov, autobusové nádraží: ok; slots 14:39 15:39 16:39 17:39, real 14:09 14:39 15:39 16:39 17:39; exact / within 3 / all 5 / 5 / 13; 50 min; typed 38 338 398 458
  - Moravský Krumlov, autobusové nádraží → Pohořelice, náměstí: ok; slots 14:34 15:34 16:34 17:41, real 14:34 15:34 16:34 17:41; exact / within 3 / all 4 / 5 / 9; 59 min; typed 40 333 393 453
- **164 + 446**, every 480, 1 bus, window 13:00-21:00
  - Pohořelice, náměstí → Loděnice, škola: FEWER; slots 13:39, real 13:39 14:09 14:39 15:39 16:10 16:39 17:39 18:44 20:05; exact / within 3 / all 1 / 1 / 16; 16 min; typed 278
  - Loděnice, škola → Jezeřany-Maršovice, točna: not timed (the bus runs on as 446)
  - Jezeřany-Maršovice, točna → Loděnice, obecní úřad: FEWER; slots 14:03, real 14:03 15:05 15:45 17:05; exact / within 3 / all 1 / 1 / 7; 7 min; typed 302
  - Loděnice, obecní úřad → Pohořelice, náměstí: not timed (the bus runs on as 164)
  - Pohořelice, náměstí → Loděnice, obecní úřad: FEWER; slots 18:44, real 14:09 14:39 15:39 16:10 16:39 17:39 18:44 20:05; exact / within 3 / all 1 / 1 / 15; 16 min; typed 103
  - Loděnice, obecní úřad → Jezeřany-Maršovice, točna: not timed (the bus runs on as 446)
  - Jezeřany-Maršovice, točna → Loděnice, obecní úřad: ok; slots 20:15, real 20:15; exact / within 3 / all 1 / 1 / 4; 7 min; typed 194
  - Loděnice, obecní úřad → Pohořelice, náměstí: FEWER; slots 20:24, real 13:34 14:10 15:16 16:16 17:16 18:14 19:38 20:24; exact / within 3 / all 1 / 1 / 14; 17 min; typed 203

### 446 Moravský Krumlov - Loděnice

Diversion timetable (727446). One bus to and fro: its exact round Moravský Krumlov 14:46 – Loděnice – Jezeřany – Loděnice – Moravský Krumlov 16:25 is the line, every 480. The 12:16 round goes back as 164 at Loděnice 13:05 (no block: switching, counted, 446 + 164 joined 5 / apart 5 with the round modelled, 3 without it): not modelled, off the pattern.

- **446**, every 480, 1 bus, window 14:30-16:30
  - Moravský Krumlov, autobusové nádraží → Loděnice, obecní úřad: ok; slots 14:46, real 14:46; exact / within 3 / all 1 / 1 / 5; 26 min; typed 345
  - Loděnice, obecní úřad → Jezeřany-Maršovice, točna: ok; slots 15:20, real 15:20 16:00; exact / within 3 / all 1 / 1 / 10; 7 min; typed 379
  - Jezeřany-Maršovice, točna → Loděnice, obecní úřad: ok; slots 15:45, real 15:05 15:45; exact / within 3 / all 1 / 1 / 11; 7 min; typed 404
  - Loděnice, obecní úřad → Moravský Krumlov, autobusové nádraží: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 3; 25 min; typed 419

### 835 Lechovice - Práče - Prosiměřice - Žerotice - Želetice

One bus as it runs every 480: Lechovice 14:00, 15:00, 17:00, Žerotice 14:31, 15:31, 17:31 (read at Prosiměřice, where the 17:31 ends); the every-60 line had slots at 13:00, 16:00, 18:00 with no bus. Card corrected 18 Dec: the typed 17:31 is no longer listed as off the pattern.

- **835**, every 480, 1 bus, window 13:30-18:00
  - Lechovice, zámek → Žerotice, požární zbrojnice: ok; slots 14:00 15:00 17:00, real 14:00 15:00 17:00; exact / within 3 / all 3 / 3 / 4; 25 min; typed 299 359 479
  - Žerotice, požární zbrojnice → Lechovice, zámek: ok; slots 14:31 15:31 17:31, real 14:31 15:31 17:31; exact / within 3 / all 4 / 4 / 6; 24 min; typed 30 330 390

### MHD Znojmo 801 Hradiště – Nádraží – Suchohrdly – Kuchařovice- Nemocnice

Kuchařovice – station typed as they run every 480, eight each way 13:41-17:41 and 13:51-17:03 (the every-30 line had about ten empty slots; the hourly alternative was not exact either, so no owner check). Three buses. Passing check EACH WAY at Komenského: the continuations to Hradiště (817, 803 serve it).

- **MHD Znojmo 801**, every 480, 3 buses, window 13:30-18:00
  - Kuchařovice, točna → Znojmo, nádraží: ok; slots 13:41 14:19 14:41 15:11 15:39 16:11 16:41 17:41, real 13:41 14:19 14:41 15:11 15:39 16:11 16:41 17:41; exact / within 3 / all 10 / 13 / 22; 17 min; typed 40 280 318 340 370 398 430 460
  - Znojmo, nádraží → Kuchařovice, točna: ok; slots 13:51 14:13 14:43 15:03 15:23 15:53 16:23 17:03, real 13:51 14:13 14:43 15:03 15:23 15:53 16:23 17:03 17:53; exact / within 3 / all 10 / 11 / 22; 18 min; typed 2 290 312 342 362 382 412 442

### MHD Znojmo 802 Nemocnice-Nádraží- Nový Šaldorf- Oblekovice

Oblekovice :19/:59 and hospital :26/:46 typed as they run every 480 (12:59-16:19, 12:56-16:46; the every-60 line had a 13:26 slot with no bus). The hospital 12:56 reaches Oblekovice at 13:19 and leaves at 13:19: lay 0 at Oblekovice now, as at the hospital. Still three buses (pipeline slot_need and review need.py agree): Oblekovice has three departures 12:59, 13:19, 13:59 and only that one arrival between them, so two buses must already be there (the 28 Sep chains: 802/21 → 802/32 12:59, 802/23 → 13:19, and the 13:59 a third bus). Card now says three.

- **MHD Znojmo 802**, every 480, 3 buses, window 12:30-17:00
  - Znojmo, Oblekovice, U Řeky → Znojmo, Nemocnice: ok; slots 12:59 13:19 13:59 14:19 14:59 15:19 15:59 16:19, real 12:59 13:19 13:59 14:19 14:59 15:19 15:59 16:19; exact / within 3 / all 9 / 12 / 20; 27 min; typed 238 258 298 318 358 378 418 438
  - Znojmo, Nemocnice → Znojmo, Oblekovice, U Řeky: ok; slots 12:56 13:46 14:26 14:46 15:26 15:46 16:26 16:46, real 12:56 13:46 14:26 14:46 15:26 15:46 16:26 16:46; exact / within 3 / all 13 / 13 / 21; 23 min; typed 235 285 325 345 385 405 445 465

### MHD Znojmo 803 Nemocnice- Pražská-Nádraží- Dobšice

Hospital 13:13-15:53 and Dobšice 13:27-16:09 typed as they run every 480 (the every-20 line had 13:33 and 15:49 slots with no such trip); the way out goes round Dobšice, MŠ as the 15:13 and 15:53 (+2 minutes), so that coverage exception is gone; four buses. Passing check EACH WAY at the station: the alternation with Pod Soudním vrchem after 16:00.

- **MHD Znojmo 803**, every 480, 4 buses, window 13:00-16:30
  - Znojmo, Nemocnice → Dobšice, požární zbrojnice: ok; slots 13:13 13:53 14:13 14:33 14:53 15:13 15:33 15:53, real 13:13 13:53 14:13 14:33 14:53 15:13 15:33 15:53 16:08; exact / within 3 / all 10 / 10 / 22; 30 min; typed 252 292 312 332 352 372 392 412
  - Dobšice, požární zbrojnice → Znojmo, Nemocnice: ok; slots 13:27 13:49 14:09 14:29 14:49 15:09 15:29 16:09, real 13:27 13:49 14:09 14:29 14:49 15:09 15:29 16:09; exact / within 3 / all 11 / 13 / 21; 27 min; typed 266 288 308 328 348 368 388 428

### MHD Znojmo 804 Znojmo: Oblekovice – Nádraží – Nemocnice – Přímětice

Typed by the 28 Sep vehicle chains (the same trip numbers and minutes on 15 Dec): all 55 trips between točna, hřbitov, Nesachleby and K Suchopádu 12:50-18:00, plus 144 (K Suchopádu 18:19, the next trip of the 17:31) and 147 (točna 18:16, the next trip after the 807 run) to close two buses. Chain fragments end and start at the termini where the GTFS gives no next trip; there the bus takes the next trip from that end that has no other bus (scratch fin/cover804.py: bipartite cover, chains forced, turns >= 3 min, >= 5 at hřbitov except the 807 through bus). With every chain link kept, also 84 (station 12:51 → točna 13:00, waiting to the 14:56), the trips need nine buses; with the 14:56 given to the 13:16 bus (its chain ends at točna 14:16) eight; seven only by breaking several chain links (the old greedy regroup). Eight buses: hřbitov 13:01 (to 16:21), točna 13:06 (with 17:31 / 18:19), hřbitov 13:17, točna 13:26, hřbitov 13:11 + 807 (with 147), točna 13:46 (closed by an empty run hřbitov → točna 25 min, no real trip), and Nesachleby 12:54 + točna 13:16 as one line of two buses (the first ends at točna, the second at Nesachleby, so each takes the other's afternoon next round; 239 entries). Not too fragmented to type (seven lines, as before), so no every-N alternative is put to the owner. Off the pattern: 12:51 from the station, 17:17 from Oblekovice, U Řeky, the trips before 12:50 and after the closures. Passing check EACH WAY: those.

- **MHD Znojmo 804 hřbitov 13:01**, every 480, 1 bus, window 12:30-19:00
  - Znojmo, Přímětice, hřbitov → Znojmo, Nesachleby: ok; slots 13:01, real 13:01; exact / within 3 / all 2 / 2 / 4; 29 min; typed 240
  - Znojmo, Nesachleby → Znojmo, Přímětice, hřbitov: ok; slots 13:34, real 13:34; exact / within 3 / all 2 / 2 / 2; 32 min; typed 273
  - Znojmo, Přímětice, hřbitov → Znojmo, Nesachleby: ok; slots 14:11, real 14:11; exact / within 3 / all 1 / 1 / 2; 29 min; typed 310
  - Znojmo, Nesachleby → Znojmo, Přímětice, hřbitov: ok; slots 14:44, real 14:44; exact / within 3 / all 1 / 1 / 2; 32 min; typed 343
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: ok; slots 15:21, real 15:21; exact / within 3 / all 2 / 2 / 4; 25 min; typed 380
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 15:56, real 15:56; exact / within 3 / all 2 / 2 / 2; 25 min; typed 415
- **MHD Znojmo 804 točna 13:06**, every 480, 1 bus, window 12:30-19:00
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 13:06, real 12:41 13:06; exact / within 3 / all 2 / 2 / 8; 25 min; typed 245
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: ok; slots 13:41, real 13:41; exact / within 3 / all 2 / 2 / 3; 25 min; typed 280
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 14:26, real 14:26; exact / within 3 / all 2 / 2 / 2; 25 min; typed 325
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: ok; slots 15:01, real 15:01; exact / within 3 / all 2 / 2 / 2; 25 min; typed 360
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, K Suchopádu: ok; slots 17:31, real 17:31; exact / within 3 / all 1 / 1 / 1; 30 min; typed 30
  - Znojmo, Přímětice, K Suchopádu → Znojmo, Oblekovice, točna: ok; slots 18:19, real 18:19; exact / within 3 / all 1 / 1 / 1; 27 min; typed 78
- **MHD Znojmo 804 hřbitov 13:17**, every 480, 1 bus, window 12:30-19:00
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: ok; slots 13:17, real 13:17; exact / within 3 / all 1 / 1 / 2; 30 min; typed 256
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 14:16, real 14:16; exact / within 3 / all 3 / 3 / 3; 30 min; typed 315
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: ok; slots 14:51, real 14:51; exact / within 3 / all 2 / 2 / 2; 25 min; typed 350
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 15:26, real 15:26; exact / within 3 / all 1 / 1 / 3; 25 min; typed 385
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: ok; slots 16:01, real 16:01; exact / within 3 / all 1 / 1 / 1; 25 min; typed 420
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 16:36, real 16:36 17:01; exact / within 3 / all 1 / 1 / 4; 25 min; typed 455
  - Znojmo, Přímětice, hřbitov → Znojmo, Nesachleby: ok; slots 17:21, real 17:21 18:02; exact / within 3 / all 1 / 1 / 6; 29 min; typed 20
  - Znojmo, Nesachleby → Znojmo, Přímětice, hřbitov: ok; slots 17:59, real 17:59; exact / within 3 / all 1 / 1 / 4; 27 min; typed 58
- **MHD Znojmo 804 točna 13:26**, every 480, 1 bus, window 12:30-19:00
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 13:26, real 13:26; exact / within 3 / all 2 / 2 / 3; 25 min; typed 265
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: ok; slots 13:57, real 13:57; exact / within 3 / all 1 / 1 / 2; 30 min; typed 296
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 14:36, real 14:36; exact / within 3 / all 1 / 1 / 2; 25 min; typed 335
  - Znojmo, Přímětice, hřbitov → Znojmo, Nesachleby: ok; slots 15:07, real 15:07; exact / within 3 / all 1 / 1 / 2; 34 min; typed 366
  - Znojmo, Nesachleby → Znojmo, Přímětice, hřbitov: ok; slots 15:44, real 15:44; exact / within 3 / all 1 / 1 / 1; 32 min; typed 403
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: ok; slots 16:21, real 16:21; exact / within 3 / all 1 / 1 / 3; 25 min; typed 440
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, K Suchopádu: ok; slots 17:01, real 17:01; exact / within 3 / all 1 / 1 / 1; 35 min; typed 0
  - Znojmo, Přímětice, K Suchopádu → Znojmo, Oblekovice, točna: ok; slots 17:49, real 17:49; exact / within 3 / all 1 / 1 / 1; 27 min; typed 48
- **MHD Znojmo 804 Nesachleby 12:54 + točna 13:16**, every 480, 2 buses, window 12:30-19:00
  - Znojmo, Nesachleby → Znojmo, Přímětice, hřbitov: ok; slots 12:54, real 12:54; exact / within 3 / all 1 / 1 / 4; 27 min; typed 233
  - Znojmo, Přímětice, hřbitov → Znojmo, Nesachleby: ok; slots 13:31, real 13:31; exact / within 3 / all 2 / 2 / 2; 29 min; typed 270
  - Znojmo, Nesachleby → Znojmo, Přímětice, hřbitov: ok; slots 14:04, real 14:04; exact / within 3 / all 2 / 2 / 2; 27 min; typed 303
  - Znojmo, Přímětice, hřbitov → Znojmo, Nesachleby: ok; slots 14:37, real 14:37; exact / within 3 / all 1 / 1 / 1; 34 min; typed 336
  - Znojmo, Nesachleby → Znojmo, Přímětice, hřbitov: ok; slots 15:14, real 15:14; exact / within 3 / all 1 / 1 / 3; 32 min; typed 373
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: ok; slots 15:51, real 15:51; exact / within 3 / all 1 / 1 / 2; 25 min; typed 410
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 16:26, real 16:26; exact / within 3 / all 1 / 1 / 1; 25 min; typed 445
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: FEWER; slots 17:01, real 17:01 17:36 17:51 18:21 18:37; exact / within 3 / all 1 / 1 / 11; 30 min; typed 0
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 13:16, real 13:16; exact / within 3 / all 2 / 2 / 2; 30 min; typed 255
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: ok; slots 13:51, real 13:51; exact / within 3 / all 2 / 2 / 2; 25 min; typed 290
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 14:56, real 14:56; exact / within 3 / all 2 / 3 / 4; 25 min; typed 355
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: ok; slots 15:31, real 15:31; exact / within 3 / all 1 / 1 / 2; 25 min; typed 390
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 16:06, real 16:06; exact / within 3 / all 1 / 1 / 2; 25 min; typed 425
  - Znojmo, Přímětice, hřbitov → Znojmo, Nesachleby: ok; slots 16:36, real 16:36; exact / within 3 / all 1 / 1 / 1; 29 min; typed 455
- **MHD Znojmo 804 hřbitov 13:11 + 807**, every 480, 1 bus, window 12:30-19:00
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: ok; slots 13:11, real 12:46 13:11; exact / within 3 / all 2 / 2 / 12; 25 min; typed 250
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 13:56, real 13:46 13:56; exact / within 3 / all 2 / 2 / 4; 25 min; typed 295
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: ok; slots 14:31, real 14:21 14:31; exact / within 3 / all 2 / 2 / 5; 25 min; typed 330
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 15:36, real 15:36; exact / within 3 / all 1 / 1 / 2; 25 min; typed 395
  - Znojmo, Přímětice, hřbitov → Znojmo, Nesachleby: ok; slots 16:07, real 16:07; exact / within 3 / all 1 / 1 / 1; 34 min; typed 426
  - Znojmo, Nesachleby → Znojmo, Přímětice, hřbitov: ok; slots 16:44, real 16:44; exact / within 3 / all 1 / 1 / 2; 27 min; typed 463
  - Znojmo, Přímětice, hřbitov → Znojmo, Mramotice, u čekárny: not timed (the bus runs on as 807)
  - Znojmo, Mramotice, u čekárny → Znojmo, Přímětice, hřbitov: ok; slots 17:26, real 17:26; exact / within 3 / all 1 / 1 / 1; 10 min; typed 25
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: not timed (the bus runs on as 804)
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: FEWER; slots 18:16, real 18:16 18:36 18:56; exact / within 3 / all 1 / 1 / 8; 30 min; typed 75
- **MHD Znojmo 804 točna 13:46**, every 480, 1 bus, window 12:30-19:00
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, K Suchopádu: ok; slots 13:46, real 13:46; exact / within 3 / all 1 / 1 / 2; 30 min; typed 285
  - Znojmo, Přímětice, K Suchopádu → Znojmo, Oblekovice, točna: ok; slots 14:19, real 14:19; exact / within 3 / all 1 / 1 / 2; 27 min; typed 318
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 15:06, real 15:06; exact / within 3 / all 1 / 1 / 1; 25 min; typed 365
  - Znojmo, Přímětice, hřbitov → Znojmo, Nesachleby: ok; slots 15:37, real 15:37; exact / within 3 / all 1 / 1 / 1; 34 min; typed 396
  - Znojmo, Nesachleby → Znojmo, Přímětice, hřbitov: ok; slots 16:14, real 16:14; exact / within 3 / all 1 / 1 / 1; 32 min; typed 433
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: ok; slots 16:51, real 16:51; exact / within 3 / all 1 / 1 / 2; 25 min; typed 470
  - Znojmo, Oblekovice, točna → Znojmo, Přímětice, hřbitov: ok; slots 17:46, real 17:31 17:46; exact / within 3 / all 1 / 1 / 4; 25 min; typed 45
  - Znojmo, Přímětice, hřbitov → Znojmo, Oblekovice, točna: not timed (empty, no stops on the way)

### MHD Znojmo 806 Znojmo: Cínová hora- Horní náměstí- Vančurova, DPS

Cínová hora :41, Vančurova :05, hourly 12:41-18:41, exact, one bus.

- **MHD Znojmo 806**, every 60, 1 bus, window 15:30-17:30
  - Znojmo, Cínová hora točna → Znojmo, Vančurova DPS: ok; slots 15:41 16:41, real 15:41 16:41; exact / within 3 / all 9 / 9 / 10; 22 min; typed 40
  - Znojmo, Vančurova DPS → Znojmo, Cínová hora točna: ok; slots 16:05 17:05, real 16:05 17:05; exact / within 3 / all 7 / 7 / 8; 25 min; typed 4

### MHD Znojmo 807 Znojmo: Přímětice- Horní náměstí- Koželužská

Two buses as the 28 Sep vehicle chains run them (unchanged on 15 Dec): one hourly Přímětice :49 / Koželužská :26 (12:49-17:26, every 480 at the real minutes), the other alternating the station and Koželužská (ten legs 13:19-17:58). The old every-30 line and the station line both left Přímětice at 13:19, 16:19, 17:19 (doubles).

- **MHD Znojmo 807**, every 480, 1 bus, window 12:30-17:30
  - Znojmo, Přímětice, točna → Znojmo, Koželužská u mostu: ok; slots 12:49 13:49 14:49 15:49 16:49, real 12:49 13:49 14:49 15:49 16:49; exact / within 3 / all 5 / 5 / 13; 22 min; typed 228 288 348 408 468
  - Znojmo, Koželužská u mostu → Znojmo, Přímětice, točna: ok; slots 13:26 14:26 15:26 16:26 17:26, real 12:41 13:26 14:26 15:26 16:26 17:26; exact / within 3 / all 5 / 5 / 12; 21 min; typed 25 265 325 385 445
- **MHD Znojmo 807 nádraží**, every 480, 1 bus, window 13:00-18:30
  - Znojmo, Přímětice, točna → Znojmo, nádraží: ok; slots 13:19, real 13:19; exact / within 3 / all 1 / 1 / 1; 20 min; typed 258
  - Znojmo, nádraží → Znojmo, Přímětice, točna: ok; slots 13:58, real 13:58; exact / within 3 / all 1 / 1 / 1; 19 min; typed 297
  - Znojmo, Přímětice, točna → Znojmo, Koželužská u mostu: ok; slots 14:19, real 14:19; exact / within 3 / all 1 / 1 / 1; 22 min; typed 318
  - Znojmo, Koželužská u mostu → Znojmo, Přímětice, točna: ok; slots 14:56, real 14:56; exact / within 3 / all 1 / 1 / 2; 21 min; typed 355
  - Znojmo, Přímětice, točna → Znojmo, Koželužská u mostu: ok; slots 15:19, real 15:19; exact / within 3 / all 1 / 1 / 2; 22 min; typed 378
  - Znojmo, Koželužská u mostu → Znojmo, Přímětice, točna: ok; slots 15:56, real 15:56; exact / within 3 / all 1 / 1 / 2; 21 min; typed 415
  - Znojmo, Přímětice, točna → Znojmo, nádraží: ok; slots 16:19, real 16:19; exact / within 3 / all 1 / 1 / 1; 20 min; typed 438
  - Znojmo, nádraží → Znojmo, Přímětice, točna: ok; slots 16:58, real 16:58; exact / within 3 / all 1 / 1 / 1; 19 min; typed 477
  - Znojmo, Přímětice, točna → Znojmo, nádraží: ok; slots 17:19, real 17:19; exact / within 3 / all 1 / 1 / 2; 20 min; typed 18
  - Znojmo, nádraží → Znojmo, Přímětice, točna: ok; slots 17:58, real 17:58; exact / within 3 / all 1 / 1 / 2; 19 min; typed 57

### MHD Znojmo 809 Nádraží- Konice- Popice

One bus as it runs every 480: station 13:17, 14:17, 15:17, 16:17, 17:27, 18:27, Popice 13:35-18:45 (the 13:17 and 14:17 start at náměstí Komenského 13:13 / 14:13 and leave the station at :17; they were typed 13:15 / 14:15, set values now 256 / 316). The 28 Sep chains show the same bus turning at Popice in 0 minutes.

- **MHD Znojmo 809**, every 480, 1 bus, window 13:00-19:00
  - Znojmo, nádraží → Znojmo, Popice, u kostela: ok; slots 13:17 14:17 15:17 16:17 17:27 18:27, real 13:17 14:17 15:17 16:17 17:27 18:27; exact / within 3 / all 8 / 8 / 12; 18 min; typed 26 86 256 316 376 436
  - Znojmo, Popice, u kostela → Znojmo, nádraží: ok; slots 13:35 14:35 15:35 16:35 17:45 18:45, real 13:35 14:35 15:35 16:35 17:45 18:45; exact / within 3 / all 6 / 8 / 12; 19 min; typed 44 104 274 334 394 454

### MHD Znojmo 808

MHD Znojmo 808: one trip a day, at 5:46 from the station through Přímětice, Mramotice and Kasárna to Hradiště; its stops have 801, 804, 807, 815, 817 and 825.

### 836

Hodonice – Tasovice – Lechovice, five trips in the late afternoon (Lechovice 16:58, 17:58, 18:58, Hodonice 17:12, 18:12): every stop has 821 or 822 and 835, so it is listed, not a line (Step 8). Its every-60 line had no real trip for half the afternoon (review); -1 bus.

## Found in the data

- 815 is one IDS JMK line under two licences of two kraje (728815 PSOTA, 795815 TRADO-BUS); the plan lists them as two lines. One card here.
- 104: the CIS JŘ line ends at Hevlín; the IDS JMK GTFS runs some 104 trips on to Laa an der Thaya. No licence here has a stop outside Czechia, so nothing was cut.
- 164 (all three licences) and 727446 run diversion timetables 13 Dec 2026 - 31 Mar 2027 with the same stops; the regular ones return on 1 Apr 2027.
- The Navaznosti.txt rows of this export name no target line, so through running here rests on the 28 Sep GTFS blocks alone.

## Not checked

- Plates in the bus records were read as same-day line pairs only (no turn times).
- Stands and timed hubs.
- The sheet page: 04_roster and 06_render were not run.

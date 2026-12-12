# Method check, Orlickoústecko, 11 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. Every licence of `scope.json` was read from the version valid on the day; the trip counts equal `scope.json`. 700917 and 700968 have no version after 12 Dec 2026. 680910 (910, Svitavsko) is read for its through buses only. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 49 lines of the sheet: 43 with Simutrans lines, 871, 907 and 960 on the cards of 870, 904 and 963, unmodelled 241, 866, 915 (every stop on a modelled line). 59 Simutrans lines, 87 buses. 910 (Svitavsko) is drawn here as 910 + 870.
- 154 timed legs: 153 pass Step 4, 1 do not: 870 910 + 870 Lanškroun, autobusové nádraží.
- Coverage: 753 stops served 13:00-19:00, 736 on a line here, 17 on Svitavsko lines (910 Luková, 805, 808, 921, 814, 830), uncovered: none.
- branch_check: 0 flags. path_check: 913 (913: the 16:36 by the short road, explained under 913). passing_check: EACH WAY on 964, 923; ONE WAY on 962, 871, 910, 870, 903, 971, 972, 705100, 930. Each is explained under its line.
- 31 timed legs have no slot in their window (the every-240 and every-480 rows), so Step 4 and path_check say nothing about them; every typed slot of the day was compared by hand with the stops of the real trip it stands for, and each trip on another road is named on its card (870 18:45, 902, 904, 906, 913, 924, 927, 931, 940, 971).
- The longest stop list has 95 entries (950 + 980; the limit is 255).
- No owner checks: every choice below is settled by a rule.
- 1 timed leg fails Step 4 in the window on the sheet (910 + 870 from Lanškroun: no 910 after 15:20). Read in each line's own model hour (no hand anchor or window), 13 legs do not; they are approximate and listed here, each explained under its line:
  - 870 910 + 870, from Svitavy, autobusové nádraží: window 15:30-17:30, slots 16:05 17:05(-), real 16:05
  - 870 910 + 870, from Lanškroun, autobusové nádraží: window 15:30-17:30, slots 16:20(-) 17:20(-), real none
  - 904 904 + 907, from Ústí nad Orlicí, autobusové nádraží: window 15:30-17:30, slots 15:38(-) 16:38, real 16:38
  - 913 913 Dolní Čermná, from Lanškroun, autobusové nádraží: window 15:30-17:30, slots 16:36(-), real none
  - 913 913 Dolní Čermná, from Dolní Čermná, náměstí: window 15:30-17:30, slots 17:05(-), real none
  - 970 970, from Letohrad, autobusové nádraží: window 13:30-15:30, slots 13:36 14:06 14:36(-) 15:06, real 13:36 14:06 15:06
  - 972 972, from Ústí nad Orlicí, autobusové nádraží: window 13:40-15:40, slots 14:51(-), real 14:46
  - 972 972 Žampach, from Letohrad, autobusové nádraží: window 13:40-15:40, slots 14:32(-), real 14:37
  - 900 900, from Ústí nad Orlicí, autobusové nádraží: window 15:30-17:30, slots 15:48 16:18(-) 16:48(-) 17:18(-), real 15:48 16:23 16:53
  - 905 905, from Ústí nad Orlicí, autobusové nádraží: window 15:30-17:30, slots 16:16(-), real none
  - 932 932 Řetůvka, from Česká Třebová, Terminál Jana Pernera: window 15:30-17:30, slots 17:20(-), real none
  - 940 940 Sloupnice, from Choceň, kino: window 15:30-17:30, slots 16:25(-), real none
  - 940 940 Sloupnice, from Sloupnice, autobusová stanice: window 15:30-17:30, slots 17:04(-), real none

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 910 + 870 | 60 | 4 | 4 | 3.5 (from 13:20) | 55 |
| 870 Tatenice + 871 | 480 | 1 | 0.75 | 3.5 (from 13:20) | 34 |
| 860 | 480 | 2 | 1.75 | 2.5 (from 13:00) | 40 |
| 860 Rychnov horní | 480 | 1 | 0.25 | 2.5 (from 13:00) | 40 |
| 904 + 907 | 60 | 3 | 4 | 2 (from 13:00) | 34 |
| 906 | 480 | 1 | 0.5 | 1.5 (from 13:10) | 24 |
| 911 | 60 | 2 | 2 | 2 (from 13:00) | 46 |
| 912 | 60 | 3 | 2 | 2 (from 13:00) | 38 |
| 913 | 60 | 2 | 2 | 3.5 (from 14:00) | 41 |
| 913 Dolní Čermná | 120 | 1 | 1 | 3.5 (from 14:00) | 17 |
| 934 | 120 | 2 | 2 | 2.5 (from 13:40) | 38 |
| 935 | 60 | 1 | 2 | 2 (from 13:10) | 20 |
| 964 | 480 | 1 | 0.75 | 5 (from 13:10) | 33 |
| 964 Jablonné | 120 | 1 | 1 | 5 (from 13:10) | 24 |
| 950 + 980 | 60 | 4 | 4 | 3.5 (from 13:00) | 60 |
| 950 Štíty | 480 | 1 | 0.25 | 3.5 (from 13:00) | 32 |
| 950 Albrechtice | 480 | 1 | 0.25 | 3.5 (from 13:00) | 12 |
| 980 Dolní Morava | 480 | 1 | 0.62 | 4 (from 13:50) | 20 |
| 951 | 240 | 1 | 0.5 | 1 (from 14:10) | 33 |
| 953 | 240 | 1 | 0.75 | 2 (from 14:40) | 25 |
| 954 + 950 | 240 | 1 | 1.5 | 2 (from 13:20) | 42 |
| 961 | 90 | 1 | 1.33 | 2 (from 15:10) | 15 |
| 962 | 120 | 1 | 1.5 | 3 (from 14:00) | 30 |
| 963 + 960 | 60 | 2 | 4 | 2 (from 13:00) | 30 |
| 970 | 30 | 2 | 4 | 5 (from 13:00) | 17 |
| 971 | 120 | 1 | 1 | 3 (from 13:40) | 52 |
| 971 Nekoř | 480 | 1 | 0.25 | 3 (from 13:40) | 15 |
| 972 | 120 | 1 | 1 | 3 (from 13:40) | 35 |
| 972 Žampach | 120 | 1 | 1 | 3 (from 13:40) | 48 |
| 973 | 60 | 2 | 2 | 2 (from 13:00) | 23 |
| 982 | 480 | 1 | 0.25 | 1 (from 13:50) | 41 |
| 243 | 480 | 1 | 0.5 | 2 (from 13:10) | 39 |
| 902 | 60 | 3 | 2 | 2.5 (from 16:00) | 77 |
| 900 | 30 | 3 | 4 | 4 (from 13:00) | 39 |
| 903 | 120 | 2 | 1 | 2 (from 13:40) | 91 |
| 905 | 120 | 1 | 1 | 1 (from 13:00) | 40 |
| 920 | 480 | 2 | 0.75 | 1.5 (from 14:20) | 46 |
| 930 | 60 | 2 | 2 | 3.5 (from 13:30) | 24 |
| 930 :40 | 120 | 1 | 1 | 3.5 (from 13:30) | 24 |
| 930 Svinná | 480 | 1 | 0.25 | 3.5 (from 13:30) | 30 |
| 931 | 480 | 1 | 0.25 | 1.5 (from 13:20) | 73 |
| 931 Česká Třebová | 240 | 1 | 0.5 | 1.5 (from 13:20) | 83 |
| 932 | 120 | 2 | 1 | 3 (from 13:00) | 67 |
| 932 Řetůvka | 120 | 1 | 1 | 3 (from 13:00) | 21 |
| 932 Sloupnice | 120 | 1 | 1 | 3 (from 13:00) | 28 |
| 933 | 120 | 1 | 1 | 1.5 (from 13:20) | 38 |
| 991 | 480 | 1 | 0.38 | 1 (from 13:10) | 85 |
| MHD Ústí nad Orlicí, bus station first | 240 | 1 | 1.25 | 3 (from 13:00) | 42 |
| MHD Ústí nad Orlicí, Hylváty first | 240 | 1 | 1.25 | 3 (from 13:00) | 36 |
| 940 | 180 | 2 | 0.67 | 2 (from 13:50) | 51 |
| 940 Sloupnice | 120 | 1 | 1 | 2 (from 13:50) | 31 |
| 943 | 240 | 1 | 1 | 1.5 (from 14:50) | 43 |
| 922 | 480 | 1 | 0.75 | 2 (from 14:20) | 47 |
| 923 | 480 | 2 | 0.5 | 3 (from 13:00) | 49 |
| 923 Javorník | 480 | 1 | 0.25 | 3 (from 13:00) | 44 |
| 924 | 480 | 1 | 0.5 | 1 (from 13:00) | 50 |
| 925 | 240 | 1 | 1.5 | 2.5 (from 14:50) | 34 |
| 926 | 480 | 2 | 0.75 | 2.5 (from 14:20) | 39 |
| 927 | 240 | 1 | 1 | 2 (from 13:40) | 42 |

## Buses that change line

Every terminus was read: Navaznosti.txt "M" rows of every licence (also those of other sheets that name a line here), arrivals of one line followed by departures of another, the national list `cr-plan/data/derived/interline.txt`, and stops where one line only arrives and another only leaves. Lanškroun, Ústí nad Orlicí, Jablonné, Letohrad, Žamberk and Králíky are hubs where many lines turn within 15 minutes; there a pair counts only with an M row or if no other line fits as well.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 904 ⇄ 907 | Ústí nad Orlicí, autobusové nádraží | M rows both ways all day: 907 → 904 10 times (afternoon 13:46, 14:46, 15:46, 16:46, 17:36), 904 → 907 8 times (13:01, 16:01, 17:01). Waits 5 to 6 min. | Yes: 904 + 907 every 60, 3 buses; apart 4. |
| 950 ⇄ 980 | Králíky, autobusová stanice | M rows: 950 12:37, 14:37, 15:37 → 980 13:38, 15:38, 16:38; 980 13:32, 14:32, 15:32, 17:32 → 950 14:22, 15:22, 16:22, 18:22 (and morning). Waits 3 to 4 min. | Yes: 950 + 980 every 60, 4 buses, as apart. |
| 910 → 870 | Lanškroun | M rows: 910 15:05, 16:05, 18:05 → 870 15:45, 16:45, 18:45. Back only 870 5:30 → 910 6:20. 910 is on the Svitavsko sheet; 870 has more stops. | Yes: 910 + 870 every 60, all three through; back on the real 870 and 910 legs; 4 buses; partner licence 680910 in `scope.json`. |
| 870 ⇄ 871 | Tatenice, točna | M rows: 870 12:00 → 871 12:14, 870 15:00 → 871 15:14, 871 13:44 → 870 14:19, 871 6:44 → 870 7:14. | Yes: 870 Tatenice + 871, its 12:00 – 14:35 round, every 180, 1 bus. |
| 954 ⇄ 950 (short trips) | Červená Voda, obecní úřad; Moravský Karlov | M row 954 12:41 → 950 13:04. At Moravský Karlov in the afternoon only 950 arrives (13:38) and 954 leaves (14:31), and 954 arrives (15:58) and 950 leaves (16:01). | Yes: 954 + 950 every 240, 1 bus. |
| 964 at Výprachtice | Výprachtice, škola | M rows inside 964: 12:20 → 12:41, 14:30 → 14:51 (and morning). One trip cut in two. | The loop is one Simutrans line; Výprachtice untimed. |
| 903 ⇄ 940 | Choceň, železniční stanice | M rows: 903 15:17 → 940 16:30 (Sloupnice), 940 15:04 → 903 15:32 (Brandýs); morning 903 6:02 → 940 6:30. Once each way in the afternoon; the 903 15:17 is off the pattern. | No: sentence on the card of 903. |
| 870 → 860 | Třebařov, škola | The 870 13:45 ends there 14:11; the only departure afterwards is the 860 14:21 to Lanškroun. No M row. Once a day. | No: sentence on the card of 870. |
| 950 ⇄ 964 | Horní Heřmanice, křižovatka | M rows 964 4:41, 8:21, 20:36 → 950; 950 4:33, 10:22 → 964. None in the afternoon. | No. |
| 913 → 972, 907 → 991, 934 → 900, 661240 → 243 | Letohrad, Ústí, Česká Třebová, Bartošovice | M rows, morning only (6:36, 5:26, 6:35, 661240 to the 243 7:00). | No. |
| Zábřežsko 932273, 932274, 932283, 932286, 932287 → 950 | Štíty | "navazuje" rows without "přímý vůz": 932273 trip 5 would continue the 950 that left Lanškroun at 12:37, and 950 trip 1 would be continued from two buses (964 4:41 too). Connections. | No. |
| 912 / 911 / 913 | Lanškroun | 912 arrives :30, 911 and 913 leave :36 (interline: 6 of 6 and 5 of 6, 6 min); 911 arrives :22 and 913 :20, 912 leaves :29 (5 of 5 and 7 of 8, 7 and 9 min). Both fit every afternoon round equally (neither has a 17:36); no M row, so no evidence of a pair. 912 alone needs 3 buses. | No: a pair without evidence stays apart. |
| 963 ⇄ 960 | Jablonné, autobusová stanice | 963 arrives :02, 960 leaves :10; 960 arrives :48, 963 leaves :56, in all five afternoon rounds (13:02 – 17:56). 912 (arrives :05, leaves :52) misses the 13:10 and the 13:53. No M row. | Yes: 963 + 960 every 60, 2 buses; apart 3 (as Svitavsko 880 + 882). |
| 870 → 911, 913, 934, 950 | Lanškroun | 870 arrives :30; 934 leaves :35, 911 and 913 :36, 950 :37. One way, several fit. | No. |
| 963, 970, 661202 → 980 | Žamberk | 963 arrives :26, 970 :23 / :53, 661202 (Rychnovsko); 980 leaves :32. Several fit; 980 runs with 950 by M rows. | No. |
| 661240 → 902 | Rokytnice v Orlických horách, železniční stanice | 661240 (Rychnovsko) arrives 5 min before 902 leaves, 4 of 5. 902 turns there on its own in 8 min. No M row. | No. |
| MHD Ústí nad Orlicí | Ústí nad Orlicí | The 45 trips are two buses (odd and even trip numbers) going round in opposite directions; each sequence chains with 0 to 23 min waits. | Each bus is its own Simutrans line. |

## Line by line

### 870 Lanškroun-Tatenice-Třebařov-Moravská Třebová

Lanškroun → Moravská Třebová 12:30, 14:30, 15:10 (by Žichlínek), 15:45, 16:45, 17:45, 18:45 (by Koruna); Moravská Třebová → Lanškroun :35 from 12:40 to 16:35 by Koruna, then 17:45 and 18:45 straight. 910 by Rudoltice is hourly: Svitavy 14:05, 15:05, 16:05, 18:05, Lanškroun 13:20, 14:20, 15:20 (after that only the 16:40 by Luková). Navaznosti M: the 910 at 15:05, 16:05 and 18:05 runs on as the 870 at 15:45, 16:45 and 18:45; the other way only 870 5:30 → 910 6:20. 870 has more stops (23 to 28) than 910 (12), so the joint line is here. Through vehicles are always modelled, so all three run through: one Simutrans line every 60, Svitavy :05 → Lanškroun :45 → Moravská Třebová. The way back is not in the timetable for the afternoon (the buses reach Moravská Třebová at 16:27, 17:27 and 19:37; 880 leaves there for Svitavy at 17:20 and 18:27, and the 15:05 bus could make the 910 at 18:05 that way, but 880 runs with 882 on the Svitavsko sheet). By the rule the round is closed the way the real bus gets back where such legs exist: as 870 by Koruna at :35 (real until 16:35) and as 910 by Rudoltice at :20 (real until 15:20; 13:20, 14:20, 15:20 are exact), so the line carries all of 910 by Rudoltice and all of 870 at :45 / :35. Lanškroun is timed both ways because the bus stands there (5 minutes out, 50 back), as Svitavsko times 880 + 882 at Moravská Třebová. 4 buses, as apart (910 by Rudoltice hourly 2, 870 hourly 2). Approximate: Svitavy has no 17:05, Lanškroun no 16:20 or 17:20, Moravská Třebová has 17:45 instead of 17:35; the leg from Lanškroun fails Step 4 in the window (no 910 after 15:20); no slower pattern keeps every through bus. Off the pattern: Lanškroun 12:30, 14:30 (the early-afternoon :30) and 15:10 (its Žichlínek stops are on 860); the 18:45 goes round Koruna but is a slot. Short trips Lanškroun 12:00 and 15:00 to Tatenice run on as 871 (M rows), and the 871 13:44 runs on as 870 14:19 to Lanškroun: one bus. Its 12:00 – 14:35 round is one Simutrans line every 480, all six entries exact; the 15:00 round runs other minutes and does not come back to Lanškroun. Passing check ONE WAY at Třebařov, horní: the 12:30, 14:30 and 15:10 from Lanškroun.

- **910 + 870**, every 60, 4 buses, window 15:00-17:00
  - Svitavy, autobusové nádraží → Lanškroun, autobusové nádraží: ok; slots 15:05 16:05, real 15:05 16:05; exact / within 3 / all 6 / 6 / 6; 35 min; typed 4
  - Lanškroun, autobusové nádraží → Moravská Třebová, autobusové nádraží: ok; slots 15:45 16:45, real 15:45 16:45; exact / within 3 / all 6 / 6 / 12; 42 min; typed 44
  - Moravská Třebová, autobusové nádraží → Lanškroun, autobusové nádraží: ok; slots 15:35 16:35, real 15:35 16:35; exact / within 3 / all 4 / 4 / 6; 55 min; typed 34
  - Lanškroun, autobusové nádraží → Svitavy, autobusové nádraží: EMPTY; slots 15:20 16:20(-), real 15:20; exact / within 3 / all 5 / 5 / 5; 35 min; typed 19
- **870 Tatenice + 871**, every 480, 1 bus, window 15:30-17:30
  - Lanškroun, autobusové nádraží → Tatenice, točna: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 13 min; typed 179. Stands for the real 12:00
  - Tatenice, točna → Cotkytle, Herbortice, točna: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 24 min; typed 193. Stands for the real 12:14
  - Cotkytle, Herbortice, točna → Tatenice, točna: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 34 min; typed 218. Stands for the real 12:39
  - Tatenice, točna → Cotkytle, Herbortice, točna: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 24 min; typed 258. Stands for the real 13:19
  - Cotkytle, Herbortice, točna → Tatenice, točna: ok; slots no slot, real 15:49; exact / within 3 / all 1 / 1 / 3; 34 min; typed 283. Stands for the real 13:44
  - Tatenice, točna → Lanškroun, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 16 min; typed 318. Stands for the real 14:19

### 871 Cotkytle-Strážná-Tatenice

On the card of 870 (870 Tatenice + 871, every 480). The round 12:00 – 14:35 is exact; the second round (Tatenice 15:14, Herbortice 15:49, Tatenice 16:14 to Cotkytle, Cotkytle 16:59, Tatenice 18:04) is off the pattern on the same road (passing check ONE WAY at Tatenice).


### 910 Svitavy-Opatov-Damníkov-Lanškroun

Card on the Svitavsko sheet. All of 910 by Rudoltice (Svitavy :05, Lanškroun :20, every hour) is on the line 910 + 870 here; 910 by Luková stays on Svitavsko (the passing check EACH WAY at Svitavy, železniční stanice is those trips).


### 860 Lanškroun-Rychnov-Moravská Třebová

Lanškroun :40 (12:40, 13:40, 14:40, 15:40, 16:40, 18:35), Moravská Třebová :45 (12:45, 13:40, 14:45, 15:45, 16:45, 18:45); 2 buses for hourly. Rychnov na Moravě, horní and zbrojnice are served only by 860: Lanškroun 12:40 and 14:40, Moravská Třebová 13:40, all by one bus, none after 15:20. Every second bus by Rychnov, horní (every 120) fails Step 4 in the model hour (16:40 goes straight). So Step 5 (Ex4): the straight line every 480 with seven hourly slots, and the run by Rychnov, horní every 480 in the eighth (Lanškroun 12:40, Moravská Třebová 13:40, exact). Together hourly both ways, no hour twice; 3 buses (2 + 1), one more than every 120 alternating. The 14:40 by Rychnov, horní is off the pattern.

- **860**, every 480, 2 buses, window 15:00-17:00
  - Lanškroun, autobusové nádraží → Moravská Třebová, autobusové nádraží: ok; slots 15:40 16:40, real 15:40 16:40; exact / within 3 / all 4 / 4 / 7; 35 min; typed 39 99 159 279 339 399 459
  - Moravská Třebová, autobusové nádraží → Lanškroun, autobusové nádraží: ok; slots 15:45 16:45, real 15:45 16:45; exact / within 3 / all 7 / 7 / 9; 40 min; typed 44 104 164 224 344 404 464
- **860 Rychnov horní**, every 480, 1 bus, window 15:00-17:00
  - Lanškroun, autobusové nádraží → Moravská Třebová, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 40 min; typed 219. Stands for the real 4:40, 12:40
  - Moravská Třebová, autobusové nádraží → Lanškroun, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 40 min; typed 279. Stands for the real 13:40

### 904 Ústí n.Orl.-Dolní Dobrouč-Dolní Čermná

Navaznosti M, all day: every 907 Lanškroun → Ústí runs on as 904 to Dolní Čermná (13:46, 14:46, 15:46, 16:46, 17:36 in the afternoon), and the 904 from Dolní Čermná at 5:01 – 13:01 and 16:01, 17:01 run on as 907. Waits at Ústí, autobusové nádraží 5 to 6 minutes. 904 is hourly :01 / :25, 907 is :46 from Lanškroun and :38 from Ústí (no 15:38). One Simutrans line every 60 with Ústí timed both ways: 3 buses; apart 4 (2 each). Window 13:30 – 15:30, where 907 runs every hour both ways (the 15:38 gap would make 15:30 – 17:30 fail). Paths: 907 by Ostrov out of Lanškroun and back by Skleněný vrch, as the window trips; the Rudoltice trips (11:36, 11:38, 17:36, 17:38) are off the pattern, their stops on 911. Approximate in its own model hour 15:30 – 17:30 (the 15:38 slot empty); kept hourly at the real rate, as Svitavsko keeps 036 hourly: no other pattern keeps every 907 bus running through, and 907 apart would have the same empty slot. The 17:38 from Ústí goes by Rudoltice (on 911) instead of Skleněný vrch: on the card.

- **904 + 907**, every 60, 3 buses, window 13:30-15:30
  - Dolní Čermná, náměstí → Ústí nad Orlicí, autobusové nádraží: ok; slots 14:01 15:01, real 14:01 15:01; exact / within 3 / all 10 / 10 / 10; 32 min; typed 0
  - Ústí nad Orlicí, autobusové nádraží → Lanškroun, autobusové nádraží: ok; slots 13:38 14:38, real 13:38 14:38; exact / within 3 / all 9 / 9 / 9; 34 min; typed 37
  - Lanškroun, autobusové nádraží → Ústí nad Orlicí, autobusové nádraží: ok; slots 13:46 14:46, real 13:46 14:46; exact / within 3 / all 6 / 6 / 11; 33 min; typed 45
  - Ústí nad Orlicí, autobusové nádraží → Dolní Čermná, náměstí: ok; slots 14:25 15:25, real 14:25 15:25; exact / within 3 / all 10 / 10 / 10; 30 min; typed 24

### 907 Lanškroun-Ústí n.Orl.

On the card of 904.


### 906 Ústí n.Orl.-Knapovec-Dolní Dobrouč-Ostrov-Lanškroun

Ústí 12:50, 14:30 to Dolní Houžovec, back 13:20, 15:00, one bus (also 6:45, 10:10). No interval up to 240 hits both pairs; exact every 480 with two slots. The 15:40 and 18:40 Ústí → Lanškroun (and 4:25 back) run one way; their stops past Dolní Houžovec are on 911 and 904 + 907. The 13:20 goes back by Rieter, the hospital and Letohradská, the 15:00 by the town railway stop: the line takes the 15:00 road; the card says so.

- **906**, every 480, 1 bus, window 15:30-17:30
  - Ústí nad Orlicí, autobusové nádraží → Ústí nad Orlicí, Dolní Houžovec: ok; slots no slot, real 15:40; exact / within 3 / all 2 / 2 / 7; 24 min; typed 229 329. Stands for the real 12:50, 14:30
  - Ústí nad Orlicí, Dolní Houžovec → Ústí nad Orlicí, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 4; 17 min; typed 259 359. Stands for the real 13:20, 15:00

### 911 Lanškroun-Rudoltice-Ostrov-Dolní Dobrouč-Letohrad

:36 from both ends, exact all afternoon except no 17:36 at either end; 46 minutes. Every 60, 2 buses.

- **911**, every 60, 2 buses, window 15:30-17:30
  - Lanškroun, autobusové nádraží → Letohrad, autobusové nádraží: ok; slots 15:36 16:36, real 15:36 16:36; exact / within 3 / all 9 / 9 / 11; 46 min; typed 35
  - Letohrad, autobusové nádraží → Lanškroun, autobusové nádraží: ok; slots 15:36 16:36, real 15:36 16:36; exact / within 3 / all 8 / 8 / 11; 46 min; typed 35

### 912 Lanškroun-Horní Čermná-Bystřec-Jablonné n.Orl.

Lanškroun :29, Jablonné :52, exact. The bus is back in Lanškroun at :30, one minute after the next :29, so alone it needs 3 buses. At Lanškroun 911 and 913 both fit the 912 waits (see the pair table): no pair, 3 buses.

- **912**, every 60, 3 buses, window 15:30-17:30
  - Lanškroun, autobusové nádraží → Jablonné nad Orlicí, autobusová stanice: ok; slots 16:29 17:29, real 16:29 17:29; exact / within 3 / all 9 / 9 / 10; 36 min; typed 28
  - Jablonné nad Orlicí, autobusová stanice → Lanškroun, autobusové nádraží: ok; slots 15:52 16:52, real 15:52 16:52; exact / within 3 / all 7 / 7 / 10; 38 min; typed 51

### 913 Lanškroun-Dolní Čermná-Verměřovice-Letohrad

Lanškroun :36 to Letohrad (12:36, 13:36 to OEZ), Letohrad :41 (13:29 and 14:29 start at OEZ). Every 60, 2 buses. The 16:36 runs by the short road past the brewery to Dolní Čermná and on to Letohrad (path check: its four stops are on 913 Dolní Čermná). The second bus Lanškroun 12:36 / 14:36 → Dolní Čermná and back 13:05 / 15:05 is its own line every 120 (the trips are 120 minutes apart), window 12:30 – 15:30; there is no trip after 15:20. The 15:59 to Jablonné and 17:41 from Letohrad by Horní Třešňovec are off the pattern; Horní Třešňovec is on 912.

- **913**, every 60, 2 buses, window 15:30-17:30
  - Lanškroun, autobusové nádraží → Letohrad, autobusové nádraží: ok; slots 15:36 16:36, real 15:36 16:36; exact / within 3 / all 9 / 10 / 11; 41 min; typed 35
  - Letohrad, autobusové nádraží → Lanškroun, autobusové nádraží: ok; slots 15:41 16:41, real 15:41 16:41; exact / within 3 / all 7 / 7 / 10; 39 min; typed 40
- **913 Dolní Čermná**, every 120, 1 bus, window 12:30-15:30
  - Lanškroun, autobusové nádraží → Dolní Čermná, náměstí: ok; slots 12:36 14:36, real 12:36 14:36; exact / within 3 / all 2 / 2 / 2; 17 min; typed 95
  - Dolní Čermná, náměstí → Lanškroun, autobusové nádraží: ok; slots 13:05 15:05, real 13:05 15:05; exact / within 3 / all 2 / 2 / 4; 15 min; typed 4

### 934 Lanškroun-Luková-Třebovice-Česká Třebová

Lanškroun 12:35, 13:40, 14:40, 15:35, 16:40, 18:35; Česká Třebová :37 every hour (12:32 once). Hourly at :40 fails Step 4 (15:40 is 5 minutes from 15:35). The passing pattern with the most exact trips is every 120 with :35 in odd and :40 in even hours (15:35, 14:40, 16:40 exact); 2 buses as hourly. The 17:35 / 17:53 Česká Třebová – Třebovice, pila by Rybník: same stops as the line, off the pattern.

- **934**, every 120, 2 buses, window 15:30-17:30
  - Lanškroun, autobusové nádraží → Česká Třebová, Terminál Jana Pernera: ok; slots 15:35 16:40, real 15:35 16:40; exact / within 3 / all 4 / 4 / 10; 38 min; typed 34 99
  - Česká Třebová, Terminál Jana Pernera → Lanškroun, autobusové nádraží: ok; slots 15:37 16:37, real 15:37 16:37; exact / within 3 / all 5 / 9 / 10; 38 min; typed 36 96

### 935 Česká Třebová-Skuhrov-Ostrov-Lanškroun

Česká Třebová 13:33, 14:33, 16:33 to Ostrov, pošta, back 14:06, 15:06, 17:06; the 18:33 runs on to Lanškroun. Every 60, one bus, window 13:30 – 15:30 where it is hourly (no 15:33).

- **935**, every 60, 1 bus, window 13:30-15:30
  - Česká Třebová, Terminál Jana Pernera → Ostrov, pošta: ok; slots 13:33 14:33, real 13:33 14:33; exact / within 3 / all 7 / 7 / 7; 19 min; typed 32
  - Ostrov, pošta → Česká Třebová, Terminál Jana Pernera: ok; slots 14:06 15:06, real 14:06 15:06; exact / within 3 / all 7 / 7 / 7; 20 min; typed 5

### 964 Lanškroun-Výprachtice-Horní Heřmanice-Orličky-Bystřec-Jablonné n.Orl.

Two groups. From Lanškroun to Horní Heřmanice through Výprachtice about every two hours (Lanškroun 12:21, 14:31, 16:21, Horní Heřmanice 12:56, 15:06, 17:01): every 120 is 5 to 10 minutes off in the model hour, so every 480 with the three real trips each way, exact, 1 bus. From Jablonné: the loop Jablonné – Bystřec – Výprachtice – Orličky – Jablonné at 12:20 and 14:30 (the timetable cuts it at Výprachtice, an M row inside 964, so Výprachtice is not timed), every 120 at :30 even, window 13:30 – 15:30, 1 bus; the 12:20 is 10 minutes off. Passing check EACH WAY at Orličky: the Lanškroun – Výprachtice short trips (13:36, 14:06), the Jablonné – Orličky – Výprachtice trips (13:10, 14:01, 17:30) and the through trips Jablonné 15:30 → Lanškroun, Lanškroun 15:46 → Jablonné. All run on the two modelled roads at other minutes; no branch.

- **964**, every 480, 1 bus, window 15:30-17:30
  - Lanškroun, autobusové nádraží → Horní Heřmanice, křižovatka: ok; slots 16:21, real 16:21; exact / within 3 / all 4 / 4 / 6; 32 min; typed 200 330 440
  - Horní Heřmanice, křižovatka → Lanškroun, autobusové nádraží: ok; slots 17:01, real 17:01; exact / within 3 / all 3 / 3 / 5; 33 min; typed 0 235 365
- **964 Jablonné**, every 120, 1 bus, window 13:30-15:30
  - Jablonné nad Orlicí, autobusová stanice → Výprachtice, škola: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 2; 19 min; typed 89
  - Výprachtice, škola → Jablonné nad Orlicí, autobusová stanice: not timed

### 950 Lanškroun-Štíty-Králíky

Lanškroun :37, Králíky :22 to Lanškroun (13:22 and 17:22 are short trips). Navaznosti M: 950 12:37, 14:37, 15:37 → 980 13:38, 15:38, 16:38; 980 13:32, 14:32, 15:32, 17:32 → 950 14:22, 15:22, 16:22, 18:22. One Simutrans line 950 + 980 every 60, Králíky timed both ways (3 to 4 minutes there), window 14:00 – 16:00 (17:22 is a short trip). 4 buses, as apart. Králíky – Štíty, závod 12:57 / 14:03 (also 4:57 / 5:28, 21:22 / 22:03): Štíty, závod and nový závod have no other bus: own line every 480, exact. Lanškroun – Albrechtice 13:47 / 14:00: Albrechtice, bytovky and horní konec have no other bus: own line every 480, exact, 2-minute turn. The Králíky – Červená Voda – Moravský Karlov short trips are on the card of 954. 980 has 22 or 23 stops, 950 27: the joint card is here; 95 entries.

- **950 + 980**, every 60, 4 buses, window 14:00-16:00
  - Lanškroun, autobusové nádraží → Králíky, autobusová stanice: ok; slots 14:37 15:37, real 14:37 15:37; exact / within 3 / all 8 / 8 / 8; 58 min; typed 36
  - Králíky, autobusová stanice → Žamberk, autobusové nádraží: ok; slots 14:38 15:38, real 14:38 15:38; exact / within 3 / all 10 / 10 / 11; 48 min; typed 37
  - Žamberk, autobusové nádraží → Králíky, autobusová stanice: ok; slots 14:32 15:32, real 14:32 15:32; exact / within 3 / all 12 / 12 / 12; 46 min; typed 31
  - Králíky, autobusová stanice → Lanškroun, autobusové nádraží: ok; slots 14:22 15:22, real 14:22 15:22; exact / within 3 / all 8 / 8 / 8; 60 min; typed 21
- **950 Štíty**, every 480, 1 bus, window 15:30-17:30
  - Králíky, autobusová stanice → Štíty, závod: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 29 min; typed 236. Stands for the real 4:57, 12:57
  - Štíty, závod → Králíky, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 3; 32 min; typed 302. Stands for the real 14:03, 22:03
- **950 Albrechtice**, every 480, 1 bus, window 15:30-17:30
  - Lanškroun, autobusové nádraží → Albrechtice, horní konec: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 11 min; typed 286. Stands for the real 13:47
  - Albrechtice, horní konec → Lanškroun, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 12 min; typed 299. Stands for the real 14:00

### 980 Dolní Morava-Králíky-Pastviny-Klášterec n.Orl.-Žamberk

Žamberk :32, Králíky :38: on the card of 950. Králíky – Dolní Morava, Velká Morava: Králíky 12:49 and 17:49 from the railway station, 14:23 and 15:23 from the bus station; back from Dolní Morava 13:18 (to the bus station), 14:48, 15:48 (to the railway station; the 18:18 runs on to Žamberk). Every 60 leaves 16:23 empty in the model hour: every 480 with the real 14:23, 15:23 / 14:48, 15:48, the bus station timed, then the hop from the railway station to the bus station untimed, as the 12:49 runs; 1 bus.

- **980 Dolní Morava**, every 480, 1 bus, window 14:20-16:20
  - Králíky, autobusová stanice → Dolní Morava, Velká Morava, konečná: ok; slots 14:23 15:23, real 14:23 15:23; exact / within 3 / all 2 / 2 / 7; 14 min; typed 322 382
  - Dolní Morava, Velká Morava, konečná → Králíky, železniční stanice: ok; slots 14:48 15:48, real 14:48 15:48; exact / within 3 / all 2 / 2 / 3; 20 min; typed 347 407
  - Králíky, železniční stanice → Králíky, autobusová stanice: not timed

### 951 Králíky-Hanušovice

Králíky, železniční stanice 7:19, 11:19, 15:19 to Hanušovice, back 8:06, 12:06, 16:06: exactly every 240, 1 bus. Malá Morava has no other line.

- **951**, every 240, 1 bus, window 15:30-17:30
  - Králíky, železniční stanice → Hanušovice, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 3 / 3 / 3; 33 min; typed 138. Stands for the real 7:19, 11:19, 15:19
  - Hanušovice, železniční stanice → Králíky, železniční stanice: ok; slots 16:06, real 16:06; exact / within 3 / all 3 / 3 / 3; 32 min; typed 185

### 953 Králíky,Horní Lipka-Králíky-Králíky,Dolní Hedeč

A few town trips; in the afternoon one bus 13:43 → Dolní Hedeč → (13:53, through Králíky) → Horní Lipka → 14:21 → Králíky. One circuit every 240, all exact; the 12:06, 16:19 and 16:21 trips run on the same roads and are off the pattern.

- **953**, every 240, 1 bus, window 15:30-17:30
  - Králíky, autobusová stanice → Králíky, Dolní Hedeč, klášter: ok; slots no slot, real 16:23; exact / within 3 / all 1 / 1 / 3; 9 min; typed 42. Stands for the real 13:43
  - Králíky, Dolní Hedeč, klášter → Králíky, Horní Lipka, konečná: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 25 min; typed 52. Stands for the real 13:53
  - Králíky, Horní Lipka, konečná → Králíky, autobusová stanice: ok; slots no slot, real 16:36; exact / within 3 / all 1 / 1 / 5; 13 min; typed 80. Stands for the real 14:21

### 954 Králíky-Boříkovice-Červená Voda,Moravský Karlov

One bus runs 954 and the short 950 trips: 12:41 954 to Červená Voda, obecní úřad → 13:04 950 back (M row); 13:22 950 to Moravský Karlov → 14:31 954 back through Boříkovice (at Moravský Karlov only 950 arrives and only 954 leaves); 15:16 954 through Heřmanice → 15:58 Moravský Karlov → 16:01 950 back. One circuit every 240 (12:41 – 16:20), all six entries exact, window 12:30 – 16:30. The 13:46 to Dolní Lipka, horní and back runs on the circuit's road.

- **954 + 950**, every 240, 1 bus, window 12:30-16:30
  - Králíky, autobusová stanice → Červená Voda, obecní úřad: ok; slots 12:41, real 12:41 15:16; exact / within 3 / all 1 / 1 / 4; 19 min; typed 220
  - Červená Voda, obecní úřad → Králíky, autobusová stanice: ok; slots 13:04, real 13:04; exact / within 3 / all 1 / 1 / 2; 11 min; typed 3
  - Králíky, autobusová stanice → Červená Voda, Moravský Karlov, točna: ok; slots 13:22, real 13:22; exact / within 3 / all 1 / 1 / 1; 16 min; typed 21
  - Červená Voda, Moravský Karlov, točna → Králíky, autobusová stanice: ok; slots 14:31, real 14:31; exact / within 3 / all 1 / 1 / 2; 28 min; typed 90
  - Králíky, autobusová stanice → Červená Voda, Moravský Karlov, točna: ok; slots 15:16, real 15:16; exact / within 3 / all 1 / 1 / 3; 42 min; typed 135
  - Červená Voda, Moravský Karlov, točna → Králíky, autobusová stanice: ok; slots 16:01, real 16:01; exact / within 3 / all 1 / 1 / 2; 19 min; typed 180

### 960 Jablonné n.Orl.-Mistrovice-Letohrad

On the card of 963.


### 961 Jablonné n.Orl.-Jamné n.Orl.

Jablonné 13:20, 15:20, 16:50, 18:20, back 15 minutes later. Every 90 hits 15:20, 16:50 and 18:20 exactly (and all four back); every 120 hits two. Every 90, 1 bus; the 13:20 / 13:35 is 30 minutes off.

- **961**, every 90, 1 bus, window 15:30-17:30
  - Jablonné nad Orlicí, autobusová stanice → Jamné nad Orlicí, Na brodě: ok; slots 16:50, real 16:50; exact / within 3 / all 3 / 3 / 8; 14 min; typed 49
  - Jamné nad Orlicí, Na brodě → Jablonné nad Orlicí, autobusová stanice: ok; slots 15:35 17:05, real 15:35 17:05; exact / within 3 / all 4 / 4 / 8; 15 min; typed 64

### 962 Jablonné n.Orl.-Těchonín-Sobkovice-Jablonné n.Orl.

One bus in turn to Sobkovice and back (13:25, 14:20, 15:25, 17:20) and round Těchonín (12:45, 14:50, 15:50, 18:25). Every 120 with both: Sobkovice :25 odd, loop :50 even; 13:25, 15:25, 14:50 exact. Passing check ONE WAY at Jablonné: the 14:20 / 14:30, 17:30 Sobkovice trips and the 12:45, 15:50, 18:25 loops at other minutes, on the same roads.

- **962**, every 120, 1 bus, window 14:20-16:20
  - Jablonné nad Orlicí, autobusová stanice → Sobkovice, kostel: ok; slots 15:25, real 14:20 15:25; exact / within 3 / all 2 / 2 / 6; 9 min; typed 24
  - Sobkovice, kostel → Jablonné nad Orlicí, autobusová stanice: ok; slots 15:35, real 14:30 15:35; exact / within 3 / all 2 / 2 / 6; 10 min; typed 34
  - Jablonné nad Orlicí, autobusová stanice → Jablonné nad Orlicí, autobusová stanice: ok; slots 14:50, real 14:50 15:50; exact / within 3 / all 1 / 1 / 6; 30 min; typed 109

### 963 Jablonné n.Orl.-Nekoř-Líšnice-Žamberk

Žamberk :35, Jablonné :56, exact all afternoon; 960 Jablonné :10, Letohrad :32. Every 963 that reaches Jablonné at :02 (13:02 – 17:02) is followed by the 960 at :10, and every 960 back at :48 (13:53 – 17:48) by the 963 at :56: in all five afternoon rounds the 963 bus runs the 960 round in its 54-minute wait. 912 fits only from 14:10 (it reaches Jablonné at 13:15, after the 13:10). One Simutrans line 963 + 960 every 60, Jablonné timed both ways: 2 buses; apart 3.

- **963 + 960**, every 60, 2 buses, window 15:30-17:30
  - Žamberk, autobusové nádraží → Jablonné nad Orlicí, autobusová stanice: ok; slots 15:35 16:35, real 15:35 16:35; exact / within 3 / all 10 / 10 / 11; 27 min; typed 34
  - Jablonné nad Orlicí, autobusová stanice → Letohrad, autobusové nádraží: ok; slots 16:10 17:10, real 16:10 17:10; exact / within 3 / all 6 / 6 / 10; 16 min; typed 9
  - Letohrad, autobusové nádraží → Jablonné nad Orlicí, autobusová stanice: ok; slots 15:32 16:32, real 15:32 16:32; exact / within 3 / all 6 / 6 / 11; 16 min; typed 31
  - Jablonné nad Orlicí, autobusová stanice → Žamberk, autobusové nádraží: ok; slots 15:56 16:56, real 15:56 16:56; exact / within 3 / all 9 / 9 / 10; 30 min; typed 55

### 970 Letohrad-Žamberk

Letohrad :06 and :36, Žamberk :05 and :35, every 30; the 13:05, 13:30 and 14:08 / 14:31 trips by Letohrad, OEZ are 2 to 5 minutes off. Model hour 15:30 (15:00 – 17:00 is regular; the busiest two hours hold the OEZ trips). 2 buses. Approximate in its own model hour 13:30 – 15:30: the 14:36 slot stands for the 14:31 by OEZ, 5 minutes off; every 30 is the real rate and no even pattern hits the 14:31.

- **970**, every 30, 2 buses, window 15:00-17:00
  - Letohrad, autobusové nádraží → Žamberk, autobusové nádraží: ok; slots 15:06 15:36 16:06 16:36, real 15:06 15:36 16:06 16:36; exact / within 3 / all 20 / 20 / 21; 17 min; typed 5
  - Žamberk, autobusové nádraží → Letohrad, autobusové nádraží: ok; slots 15:05 15:35 16:05 16:35, real 15:05 15:35 16:05 16:35; exact / within 3 / all 18 / 18 / 19; 17 min; typed 4

### 971 Letohrad-Nekoř-Pastviny-Klášterec n.Orl.-České Petrovice

One bus every two hours: České Petrovice 14:34 → Letohrad, kulturní dům 15:23 → 15:30 → České Petrovice 16:22 → 16:34. Every 120 exact. Off the pattern: Letohrad 12:10 and 18:10 to České Petrovice and the 12:59 back (25 minutes from the slots), and 14:35, 16:35 to Klášterec, which end there (at Klášterec 2 out, none back). Nekoř, rozcestí U Lehků has only the 14:16 Nekoř → Letohrad: the Letohrad 14:00 → Nekoř 14:15 / 14:16 → Letohrad short is its own line every 480, 1 bus. Passing check ONE WAY at Šedivec: these trips.

- **971**, every 120, 1 bus, window 14:00-16:00
  - Letohrad, kulturní dům → České Petrovice, křižovatka na Adam: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 1; 52 min; typed 29
  - České Petrovice, křižovatka na Adam → Letohrad, kulturní dům: ok; slots 14:34, real 14:34; exact / within 3 / all 2 / 2 / 4; 49 min; typed 93
- **971 Nekoř**, every 480, 1 bus, window 14:00-16:00
  - Letohrad, autobusové nádraží → Nekoř, náměstíčko: ok; slots 14:00, real 14:00 14:35; exact / within 3 / all 1 / 1 / 5; 15 min; typed 299
  - Nekoř, náměstíčko → Letohrad, autobusové nádraží: ok; slots 14:16, real 14:16; exact / within 3 / all 1 / 1 / 5; 14 min; typed 315

### 972 Letohrad-Písečná-Hnátnice-Ústí n.Orl.

Letohrad :32 from 15:32 (12:42, 13:42, 14:37 before), Ústí :51 (12:51, 16:51, 17:51, 18:51; 14:46), and 13:41, 15:36 round Žampach, Hlavná (only those). Two buses, each every 120: Ústí :51 even with Letohrad :32 odd, and Ústí :36 odd by Žampach with Letohrad :32 even. Model hour 16:00. Passing check ONE WAY at Černovír: the early-afternoon :42 / :37 from Letohrad. Approximate in its own model hour 13:40 – 15:40: Ústí 14:51 against the real 14:46 and Letohrad 14:32 against 14:37; the real minutes move to :32 / :51 at 15:00, and no single minute fits both.

- **972**, every 120, 1 bus, window 15:30-17:30
  - Ústí nad Orlicí, autobusové nádraží → Letohrad, autobusové nádraží: ok; slots 16:51, real 16:51; exact / within 3 / all 6 / 6 / 10; 33 min; typed 110
  - Letohrad, autobusové nádraží → Ústí nad Orlicí, autobusové nádraží: ok; slots 15:32, real 15:32; exact / within 3 / all 2 / 2 / 4; 35 min; typed 31
- **972 Žampach**, every 120, 1 bus, window 15:30-17:30
  - Ústí nad Orlicí, autobusové nádraží → Letohrad, autobusové nádraží: ok; slots 15:36, real 15:36; exact / within 3 / all 1 / 1 / 2; 48 min; typed 35
  - Letohrad, autobusové nádraží → Ústí nad Orlicí, autobusové nádraží: ok; slots 16:32, real 16:32; exact / within 3 / all 5 / 5 / 8; 35 min; typed 91

### 973 Letohrad-Lanšperk-Ústí n.Orl.

Ústí 13:41, 14:41, 15:41, Letohrad 13:59, 14:59: every 60, window 13:30 – 15:30. 2 buses, as in the timetable (the Letohrad 13:59 leaves before the Ústí 13:41 bus arrives).

- **973**, every 60, 2 buses, window 13:30-15:30
  - Ústí nad Orlicí, autobusové nádraží → Letohrad, autobusové nádraží: ok; slots 13:41 14:41, real 13:41 14:41; exact / within 3 / all 4 / 4 / 4; 20 min; typed 40
  - Letohrad, autobusové nádraží → Ústí nad Orlicí, autobusové nádraží: ok; slots 13:59 14:59, real 13:59 14:59; exact / within 3 / all 4 / 4 / 5; 23 min; typed 58

### 982 Žamberk-Dlouhoňovice-Česká Rybná-Rybná n.Zdob.-Slatina n.Zdob.

One bus: Žamberk 12:25 to Záchlumí, back 12:50; 15:00 to Slatina, back 15:47; 18:35 to Česká Rybná, back 19:00. The Slatina trip passes every stop of the short ones: exact every 480, 1 bus.

- **982**, every 480, 1 bus, window 15:30-17:30
  - Žamberk, autobusové nádraží → Slatina nad Zdobnicí, škola: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 40 min; typed 359. Stands for the real 15:00
  - Slatina nad Zdobnicí, škola → Žamberk, autobusové nádraží: ok; slots 15:47, real 15:47; exact / within 3 / all 1 / 1 / 2; 41 min; typed 406

### 243 243 Bartošovice v Orl.h.-Kunvald-Žamberk

Transdev. One bus all afternoon: Bartošovice, obecní úřad 13:34 → Kunvald 13:44, 13:49 → Neratov 14:10, 14:15 → Žamberk, divadlo 14:54, 15:07 → Bartošovice, obecní úřad 15:29. The four real trips as one circuit every 480, all exact, 1 bus. 661240 (Rychnovsko) runs on as 243 at 7:00 (M row), morning only.

- **243**, every 480, 1 bus, window 13:30-15:30
  - Bartošovice v Orlických horách, obecní úřad → Kunvald, Kampelička: ok; slots 13:34, real 13:34 14:30; exact / within 3 / all 1 / 1 / 3; 10 min; typed 273
  - Kunvald, Kampelička → Bartošovice v Orlických horách, Neratov: ok; slots 13:49, real 13:49; exact / within 3 / all 1 / 1 / 2; 21 min; typed 288
  - Bartošovice v Orlických horách, Neratov → Žamberk, divadlo: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 1; 39 min; typed 314
  - Žamberk, divadlo → Bartošovice v Orlických horách, obecní úřad: ok; slots 15:07, real 15:07; exact / within 3 / all 1 / 1 / 2; 22 min; typed 366

### 902 Ústí n.Orl.-Libchavy-Žamberk-Rokytnice v Orl.h.-Říčky v Orl.h.

Ústí, železniční stanice :41 to Rokytnice (16:41 only to Kunvald), Rokytnice :00 (17:00 ends at Ústí, autobusové nádraží). Every 60 read at Kunvald and at the Ústí bus station, 3 buses. From 15:00 the Rokytnice buses go round Česká Rybná: the way back takes that road (and Žamberk, železniční přejezd, as the 15:00).

- **902**, every 60, 3 buses, window 15:30-17:30
  - Ústí nad Orlicí, železniční stanice → Rokytnice v Orlických horách, železniční stanice: ok; slots 15:41 16:41, real 15:41 16:41; exact / within 3 / all 7 / 7 / 7; 71 min; typed 40
  - Rokytnice v Orlických horách, železniční stanice → Ústí nad Orlicí, železniční stanice: ok; slots 16:00 17:00, real 16:00 17:00; exact / within 3 / all 5 / 5 / 5; 77 min; typed 59

### 900 Česká Třebová-Dlouhá Třebová-Ústí n.Orl.

Česká Třebová :02 / :32 all afternoon; Ústí :18 / :48 to 15:48, then 16:23, 16:53, 17:53, 18:53. Every 30, model hour 14:00 (13:30 – 15:30), 3 buses. The later Ústí departures are 5 minutes later or hourly: off the pattern. Approximate in its own model hour 15:30 – 17:30: from 16:23 the Ústí minutes move to :23 / :53 and after 17:00 Ústí has one bus an hour while Česká Třebová keeps two until 17:32; no even pattern fits both halves, so the line is timed at 13:30 – 15:30 where it is exact.

- **900**, every 30, 3 buses, window 13:30-15:30
  - Česká Třebová, Terminál Jana Pernera → Ústí nad Orlicí, autobusové nádraží: ok; slots 13:32 14:02 14:32 15:02, real 13:32 14:02 14:32 15:02; exact / within 3 / all 24 / 24 / 25; 36 min; typed 1
  - Ústí nad Orlicí, autobusové nádraží → Česká Třebová, Terminál Jana Pernera: ok; slots 13:48 14:18 14:48 15:18, real 13:48 14:18 14:48 15:18; exact / within 3 / all 14 / 14 / 24; 39 min; typed 17

### 903 Ústí n.Orl.-Sudslava-Brandýs n.Orl.-Choceň-Vysoké Mýto

Vysoké Mýto :15 even (12:15, 14:15, 16:15), Ústí 12:17, 14:17 to Vysoké Mýto; 15:17, 16:17 and 17:17 only to Choceň (none come back except the 18:32 from Choceň). Every 120, the Ústí leg read at Choceň, kino (where the 16:17 ends), 2 buses. M rows: 903 15:17 → 940 16:30 at Choceň (to Sloupnice) and 940 15:04 → 903 15:32 (to Brandýs), once each way: a sentence on the card. Passing check ONE WAY at Ústí: the 15:17, 17:17 to Choceň and the 18:37 Rviště short.

- **903**, every 120, 2 buses, window 15:30-17:30
  - Vysoké Mýto, autobusové nádraží → Ústí nad Orlicí, autobusové nádraží: ok; slots 16:15, real 16:15; exact / within 3 / all 3 / 3 / 4; 91 min; typed 74
  - Ústí nad Orlicí, autobusové nádraží → Vysoké Mýto, autobusové nádraží: ok; slots 16:17, real 16:17 17:17; exact / within 3 / all 3 / 3 / 7; 90 min; typed 76

### 905 Ústí n.Orl.-Svatý Jiří-Brandýs n.Orl.

Ústí 12:16, 14:16 to Brandýs, splav, back 13:04, 15:04 and 17:04 (from the railway station 17:02): 120 minutes apart, so every 120 (Step 8: the interval the trips already have), 1 bus, window 12:00 – 16:00. Ústí has no 16:16: in the 15:30 – 17:30 window that slot is empty.

- **905**, every 120, 1 bus, window 12:00-16:00
  - Ústí nad Orlicí, autobusové nádraží → Brandýs nad Orlicí, splav: ok; slots 12:16 14:16, real 12:16 14:16; exact / within 3 / all 3 / 3 / 4; 40 min; typed 75
  - Brandýs nad Orlicí, splav → Ústí nad Orlicí, autobusové nádraží: ok; slots 13:04 15:04, real 13:04 15:04; exact / within 3 / all 3 / 3 / 4; 39 min; typed 3

### 920 Vysoké Mýto-Zálší-Svatý Jiří-Ústí n.Orl.

Vysoké Mýto 12:20, 14:20, 16:20; Ústí 12:56, 14:51, 16:16. Ústí has no repeating minute (every 120 at :51 is 5 and 35 minutes off): exact every 480 with three slots each way, 2 buses.

- **920**, every 480, 2 buses, window 15:30-17:30
  - Vysoké Mýto, autobusové nádraží → Ústí nad Orlicí, autobusové nádraží: ok; slots 16:20, real 16:20; exact / within 3 / all 3 / 3 / 5; 44 min; typed 199 319 439
  - Ústí nad Orlicí, autobusové nádraží → Vysoké Mýto, autobusové nádraží: ok; slots 16:16, real 16:16; exact / within 3 / all 4 / 4 / 4; 46 min; typed 235 350 435

### 930 Česká Třebová-Němčice-Litomyšl

Česká Třebová 13:10, 14:13, 14:58 (by Svinná), 15:10, 15:40, 16:10, 17:10, 17:40, 18:10; Litomyšl 13:38, 14:28, 14:58, 15:28, 16:30, 17:08, 17:23, 18:28. Hourly Česká Třebová :10 / Litomyšl :28 (2 buses) plus Česká Třebová :40 odd / Litomyšl :58 even (1 bus), both on the straight road as their trips. Svinná has only the 14:58 from Česká Třebová and the 4:43 and 7:00 from Litomyšl: its own line every 480 at 14:58 and 4:43, both exact, 1 bus. Passing check ONE WAY: Litomyšl 13:38, 17:08, 17:23 off the pattern.

- **930**, every 60, 2 buses, window 14:50-16:50
  - Česká Třebová, Terminál Jana Pernera → Litomyšl, autobusové nádraží: ok; slots 15:10 16:10, real 15:10 16:10; exact / within 3 / all 7 / 10 / 18; 22 min; typed 9
  - Litomyšl, autobusové nádraží → Česká Třebová, Terminál Jana Pernera: ok; slots 15:28 16:28, real 15:28 16:30; exact / within 3 / all 5 / 9 / 17; 24 min; typed 27
- **930 :40**, every 120, 1 bus, window 14:50-16:50
  - Česká Třebová, Terminál Jana Pernera → Litomyšl, autobusové nádraží: ok; slots 15:40, real 15:40; exact / within 3 / all 3 / 3 / 3; 22 min; typed 39
  - Litomyšl, autobusové nádraží → Česká Třebová, Terminál Jana Pernera: ok; slots 14:58, real 14:58; exact / within 3 / all 1 / 2 / 3; 24 min; typed 117
- **930 Svinná**, every 480, 1 bus, window 14:50-16:50
  - Česká Třebová, Terminál Jana Pernera → Litomyšl, autobusové nádraží: ok; slots 14:58, real 14:58; exact / within 3 / all 1 / 1 / 2; 30 min; typed 357
  - Litomyšl, autobusové nádraží → Česká Třebová, Terminál Jana Pernera: ok; slots no slot, real none; exact / within 3 / all 0 / 0 / 1; 29 min; typed 222. Stands for the real 4:43

### 931 Litomyšl-Česká Třebová-Ústí n.Orl.-Rychnov n.Kněž.-Kvasiny

Shift buses for Škoda Kvasiny: Ústí 4:21, 12:26, 20:26 to Kvasiny, Kvasiny 6:22, 14:22, 22:22 back: every 480 exact (4:21 five minutes off), 1 bus. Daytime Česká Třebová 8:22, 13:22, 17:22 to Rychnov, nemocnice, back 10:19, 15:14, 18:44: every 240 at 13:22 / 15:14, 1 bus; 17:22 exact, 18:44 30 minutes off. The 5:32 Kvasiny → Litomyšl runs on 930's road; the stops of the 17:40 Vamberk → Ústí by Potštejn are on the 931 lines. The 20:26 and 22:22 go by Doudleby (on 931 Česká Třebová) instead of Záměl, železniční zastávka and Vamberk, sokolovna: on the card.

- **931**, every 480, 1 bus, window 13:20-15:20
  - Ústí nad Orlicí, autobusové nádraží → Kvasiny, Škoda Auto: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 3; 58 min; typed 205. Stands for the real 12:26, 20:26
  - Kvasiny, Škoda Auto → Ústí nad Orlicí, autobusové nádraží: ok; slots 14:22, real 14:22; exact / within 3 / all 3 / 3 / 4; 73 min; typed 321
- **931 Česká Třebová**, every 240, 1 bus, window 13:20-15:20
  - Česká Třebová, Terminál Jana Pernera → Rychnov nad Kněžnou, nemocnice: ok; slots 13:22, real 13:22; exact / within 3 / all 2 / 2 / 3; 71 min; typed 21
  - Rychnov nad Kněžnou, nemocnice → Česká Třebová, Terminál Jana Pernera: ok; slots 15:14, real 15:14; exact / within 3 / all 1 / 1 / 4; 83 min; typed 133

### 932 Česká Třebová-Sloupnice-Vysoké Mýto

Česká Třebová :21 even (12:21, 14:21, 16:21) to Vysoké Mýto, Vysoké Mýto :33 even back: every 120 exact, 2 buses. Short workings at 120 minutes: Česká Třebová – Řetůvka 13:20, 15:20 / 13:50, 15:50 (every 120, window 13:00 – 17:00, no trip after 15:50) and Vysoké Mýto – Sloupnice 13:33, 15:33 / 14:03, 16:03 (every 120; its 17:33 has no real trip, the 18:35 ends at Sloupnice), 1 bus each.

- **932**, every 120, 2 buses, window 15:30-17:30
  - Česká Třebová, Terminál Jana Pernera → Vysoké Mýto, autobusové nádraží: ok; slots 16:21, real 16:21; exact / within 3 / all 4 / 5 / 5; 67 min; typed 80
  - Vysoké Mýto, autobusové nádraží → Česká Třebová, Terminál Jana Pernera: ok; slots 16:33, real 16:33; exact / within 3 / all 3 / 4 / 5; 66 min; typed 92
- **932 Řetůvka**, every 120, 1 bus, window 13:00-17:00
  - Česká Třebová, Terminál Jana Pernera → Řetůvka, křižovatka: ok; slots 13:20 15:20, real 13:20 15:20; exact / within 3 / all 2 / 2 / 2; 21 min; typed 19
  - Řetůvka, křižovatka → Česká Třebová, Terminál Jana Pernera: ok; slots 13:50 15:50, real 13:50 15:50; exact / within 3 / all 2 / 2 / 2; 21 min; typed 49
- **932 Sloupnice**, every 120, 1 bus, window 15:30-17:30
  - Vysoké Mýto, autobusové nádraží → Sloupnice, autobusová stanice: ok; slots 15:33, real 15:33; exact / within 3 / all 2 / 3 / 5; 28 min; typed 32
  - Sloupnice, autobusová stanice → Vysoké Mýto, autobusové nádraží: ok; slots 16:03, real 16:03; exact / within 3 / all 2 / 2 / 4; 25 min; typed 62

### 933 Česká Třebová-Semanín-Litomyšl

Litomyšl 12:35, 14:20, 16:20, 18:20; Česká Třebová 13:20, 15:10, 17:10, 19:10. Every 120 at 16:20 / 17:10, 1 bus; 12:35 and 13:20 are 10 to 15 minutes off.

- **933**, every 120, 1 bus, window 15:30-17:30
  - Litomyšl, autobusové nádraží → Česká Třebová, Terminál Jana Pernera: ok; slots 16:20, real 16:20; exact / within 3 / all 3 / 3 / 7; 38 min; typed 79
  - Česká Třebová, Terminál Jana Pernera → Litomyšl, autobusové nádraží: ok; slots 17:10, real 17:10; exact / within 3 / all 3 / 3 / 7; 36 min; typed 9

### 991 Ústí n.Orl.-Rychnov n.Kněž.-Kostelec n.Orl.-Hradec Králové

Four trips: Ústí 6:00 → Hradec Králové (fed by 907 M row), Hradec Králové 9:30 → Rychnov, Rychnov 13:15 → Hradec Králové, Hradec Králové 15:05 → Vamberk. Most stops are in okres Rychnov and Hradec Králové; they have no other line on any sheet yet. Every 480 with the afternoon pair, exact, and back from Vamberk to Rychnov, nemocnice without passengers (the next run starts there), 1 bus.

- **991**, every 480, 1 bus, window 15:30-17:30
  - Rychnov nad Kněžnou, nemocnice → Hradec Králové, Terminál HD: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 85 min; typed 254. Stands for the real 13:15
  - Hradec Králové, Terminál HD → Vamberk, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 68 min; typed 364. Stands for the real 15:05
  - Vamberk, náměstí → Rychnov nad Kněžnou, nemocnice: not timed

### MHD Ústí nad Orlicí Ústí nad Orlicí,Kerhartice-Ústí nad Orlicí,autobusové nádraží-sídliště Štěpnice-Hylváty-sídliště Dukla-Ústí nad Orlicí,Kerhartice

Two buses all day in opposite directions round Ústí (odd trip numbers by the bus station first, even ones by Hylváty first), with runs to Kerhartice. Each bus's afternoon 14:25 – 18:17 is one circuit, repeated every 240 (the real next round starts 18:19, 6 minutes early), one Simutrans line and 1 bus each, all five entries exact. Before 14:25 the same roads at other minutes (passing check ONE WAY at hřbitov: 12:43, 12:50, 13:38).

- **MHD Ústí nad Orlicí, bus station first**, every 240, 1 bus, window 14:00-18:00
  - Ústí nad Orlicí, železniční stanice → Ústí nad Orlicí, železniční stanice: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 2; 28 min; typed 84
  - Ústí nad Orlicí, železniční stanice → Ústí nad Orlicí, železniční stanice: ok; slots 14:53, real 14:53; exact / within 3 / all 1 / 1 / 1; 31 min; typed 112
  - Ústí nad Orlicí, železniční stanice → Ústí nad Orlicí, Kerhartice, splav: ok; slots 15:47, real 15:47; exact / within 3 / all 1 / 1 / 7; 35 min; typed 166
  - Ústí nad Orlicí, Kerhartice, splav → Ústí nad Orlicí, Kerhartice, splav: ok; slots 16:41, real 16:41; exact / within 3 / all 1 / 2 / 4; 42 min; typed 220
  - Ústí nad Orlicí, Kerhartice, splav → Ústí nad Orlicí, železniční stanice: ok; slots 17:39, real 16:41 17:39; exact / within 3 / all 1 / 2 / 8; 38 min; typed 38
- **MHD Ústí nad Orlicí, Hylváty first**, every 240, 1 bus, window 14:00-18:00
  - Ústí nad Orlicí, železniční stanice → Ústí nad Orlicí, železniční stanice: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 8; 30 min; typed 84
  - Ústí nad Orlicí, železniční stanice → Ústí nad Orlicí, železniční stanice: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 1 / 1; 31 min; typed 114
  - Ústí nad Orlicí, železniční stanice → Ústí nad Orlicí, Kerhartice, splav: ok; slots 15:47, real 15:47 16:47; exact / within 3 / all 2 / 2 / 5; 36 min; typed 166
  - Ústí nad Orlicí, Kerhartice, splav → Ústí nad Orlicí, železniční stanice: ok; slots 16:41, real 16:41 17:39; exact / within 3 / all 1 / 1 / 5; 36 min; typed 220
  - Ústí nad Orlicí, železniční stanice → Ústí nad Orlicí, železniční stanice: ok; slots 17:47, real 17:47; exact / within 3 / all 1 / 3 / 5; 30 min; typed 46

### 940 Vysoké Mýto-Choceň-Svatý Jiří-Ústí n.Orl.

Vysoké Mýto 13:15, 15:15, 18:15 to Ústí, Ústí 15:46, 18:46 (17:26 only to Choceň). Every 180 at 15:15 / 15:46 is exact on four of five, 2 buses; every 120 leaves 17:15 and 17:46 empty. Choceň – Voděrady – Sloupnice: Choceň 12:25, 14:25 (16:30 from the railway station), Sloupnice 13:04, 15:04: 120 minutes apart, every 120, window 12:00 – 16:00, 1 bus, read at Choceň, železniční stanice (the 15:04 ends there and runs on as 903).

- **940**, every 180, 2 buses, window 15:30-17:30
  - Vysoké Mýto, autobusové nádraží → Ústí nad Orlicí, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 4; 49 min; typed 134. Stands for the real 15:15, 18:15
  - Ústí nad Orlicí, autobusové nádraží → Vysoké Mýto, autobusové nádraží: ok; slots 15:46, real 15:46; exact / within 3 / all 2 / 2 / 5; 51 min; typed 165
- **940 Sloupnice**, every 120, 1 bus, window 12:00-16:00
  - Choceň, kino → Sloupnice, autobusová stanice: ok; slots 12:25 14:25, real 12:25 14:25; exact / within 3 / all 2 / 2 / 2; 31 min; typed 84
  - Sloupnice, autobusová stanice → Choceň, kino: ok; slots 13:04 15:04, real 13:04 15:04; exact / within 3 / all 2 / 2 / 3; 31 min; typed 3

### 943 Choceň-Skořenice-Kostelecké Horky-Borohrádek

One bus: Choceň 12:40 → Kostelecké Horky → 13:05 → Choceň 13:20; 15:00 → Borohrádek → 15:45 → Choceň 16:20; 16:40 → Kostelecké Horky → 17:05. One circuit every 240, all exact; the 16:40 is the next round.

- **943**, every 240, 1 bus, window 12:30-16:30
  - Choceň, železniční stanice → Kostelecké Horky: ok; slots 12:40, real 12:40 15:00; exact / within 3 / all 2 / 2 / 5; 24 min; typed 219
  - Kostelecké Horky → Choceň, železniční stanice: ok; slots 13:05, real 13:05; exact / within 3 / all 2 / 2 / 4; 15 min; typed 4
  - Choceň, železniční stanice → Borohrádek, autobusová stanice: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 1; 43 min; typed 119
  - Borohrádek, autobusová stanice → Choceň, železniční stanice: ok; slots 15:45, real 15:45; exact / within 3 / all 1 / 1 / 2; 35 min; typed 164

### 922 Nové Hrady-Příluka-Cerekvice n. Loučnou-Vysoké Mýto

Vysoké Mýto 12:30, 13:45, 15:00, 16:10, 17:30 to Nové Hrady, back 14:33 and 15:40 (one bus 13:45 – 16:05 with 1 to 2 minute turns). Outstation: at Nové Hrady 5 out, 2 back. Three roads out: the 13:45 by Džbánov, Hrušová and Cerekvice (47 minutes), the 15:00 by Voštice, Hrušová and Cerekvice (38), the 12:30 and 17:30 by Džbánov and Javorník, křižovatka (48 and 32). Each row follows the road of its own trip. Javorník, křižovatka has no other bus, so the same circuit also runs the 17:30 and goes back empty (no empty return just for frequency, but this one serves a stop nobody else does). Every 480, all five timed entries exact, 1 bus. Passing check ONE WAY at Suchá Lhota: the 12:30 and 16:10.

- **922**, every 480, 1 bus, window 15:30-17:30
  - Vysoké Mýto, autobusové nádraží → Nové Hrady, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 47 min; typed 284. Stands for the real 13:45
  - Nové Hrady, náměstí → Vysoké Mýto, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 25 min; typed 332. Stands for the real 14:33
  - Vysoké Mýto, autobusové nádraží → Nové Hrady, náměstí: ok; slots no slot, real 16:10; exact / within 3 / all 1 / 1 / 3; 38 min; typed 359. Stands for the real 15:00
  - Nové Hrady, náměstí → Vysoké Mýto, autobusové nádraží: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 2; 25 min; typed 399
  - Vysoké Mýto, autobusové nádraží → Nové Hrady, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 32 min; typed 29. Stands for the real 17:30
  - Nové Hrady, náměstí → Vysoké Mýto, autobusové nádraží: not timed

### 923 Vysoké Mýto-Zádolí-Nové Hrady-Proseč

Two roads Vysoké Mýto – Nové Hrady. Through Zádolí: Vysoké Mýto 13:55, 15:24 (17:15), Proseč 12:50, 14:45, 16:35. Through Džbánov and Javorník: Vysoké Mýto 14:45 (back 15:40 by Zádolí). No even interval fits. Exact every 480: 923 with 13:55, 15:24 / 14:45, 16:35 (2 buses), 923 Javorník with 14:45 / 15:40 (1 bus). Passing check EACH WAY at Nové Hrady: the Nové Hrady – Proseč shorts, Nové Hrady 13:53 and 16:50 to Vysoké Mýto, Vysoké Mýto 16:05 to Nové Hrady, 12:50, 17:15 and Luže 18:20: on the two roads at other minutes.

- **923**, every 480, 2 buses, window 15:30-17:30
  - Vysoké Mýto, autobusové nádraží → Proseč, náměstí: ok; slots no slot, real 17:15; exact / within 3 / all 2 / 2 / 6; 44 min; typed 294 383. Stands for the real 13:55, 15:24
  - Proseč, náměstí → Vysoké Mýto, autobusové nádraží: ok; slots 16:35, real 16:35; exact / within 3 / all 2 / 2 / 5; 49 min; typed 344 454
- **923 Javorník**, every 480, 1 bus, window 15:30-17:30
  - Vysoké Mýto, autobusové nádraží → Proseč, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 37 min; typed 344. Stands for the real 14:45
  - Proseč, náměstí → Vysoké Mýto, autobusové nádraží: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 1; 44 min; typed 399

### 924 Vysoké Mýto-Střemošice-Luže-Skuteč

Vysoké Mýto 12:30, 14:30 to Skuteč, Skuteč 13:20, 15:30 back, 17:15 to Luže. No trip to Skuteč in 15:30 – 17:30: every 480 with the real four, exact, 1 bus. The 12:30 and 13:20 go by Vysoké Mýto, Vanice, the 14:30 and 15:30 (the road the line takes) by Lhůta, Knířov and Vanice, náves: on the card.

- **924**, every 480, 1 bus, window 15:30-17:30
  - Vysoké Mýto, autobusové nádraží → Skuteč, náměstí: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 3; 49 min; typed 209 329. Stands for the real 12:30, 14:30
  - Skuteč, náměstí → Vysoké Mýto, autobusové nádraží: ok; slots 15:30, real 15:30; exact / within 3 / all 2 / 2 / 4; 50 min; typed 259 389

### 925 Vysoké Mýto-Luže

Detour timetable to 30 Jun 2027 (same stops as the regular one; only the 5:29 differs). One bus: Vysoké Mýto 13:30 → Luže → 14:20 → Vysoké Mýto 14:53 → 14:55 Popovec → 15:10 by Svařeň and Vanice → 15:26 → 15:30 → Luže → 16:20 → 16:53. That sequence is one circuit every 240 (the next 13:30 is 17:30, real 17:35), all six entries exact, 0-minute turn at Popovec as in the timetable, 1 bus. Řepníky, Popovec and Vysoké Mýto, Svařeň have no other bus. The 16:45 to Luže is off the pattern.

- **925**, every 240, 1 bus, window 13:00-17:00
  - Vysoké Mýto, autobusové nádraží → Luže, autobusová stanice: ok; slots 13:30, real 13:30 16:45; exact / within 3 / all 1 / 1 / 5; 34 min; typed 29
  - Luže, autobusová stanice → Vysoké Mýto, autobusové nádraží: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 4; 33 min; typed 79
  - Vysoké Mýto, autobusové nádraží → Řepníky, Popovec: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 1 / 1; 15 min; typed 114
  - Řepníky, Popovec → Vysoké Mýto, autobusové nádraží: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 1; 16 min; typed 129
  - Vysoké Mýto, autobusové nádraží → Luže, autobusová stanice: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 1; 32 min; typed 149
  - Luže, autobusová stanice → Vysoké Mýto, autobusové nádraží: ok; slots 16:20, real 16:20; exact / within 3 / all 1 / 1 / 1; 33 min; typed 199

### 926 Vysoké Mýto-Týnišťko-Sruby-Choceň

Vysoké Mýto → Choceň on the short road 14:40, 15:40, 16:15, 17:35; Choceň → Vysoké Mýto by Sruby 15:07, 16:00, 17:55 (before noon the other way round). No even interval passes (every 60 leaves 16:40 and 17:00 empty). Exact every 480 with three slots each way, 2 buses.

- **926**, every 480, 2 buses, window 15:30-17:30
  - Vysoké Mýto, autobusové nádraží → Choceň, kino: ok; slots 15:40 16:15, real 15:40 16:15; exact / within 3 / all 3 / 3 / 4; 17 min; typed 339 399 434
  - Choceň, kino → Vysoké Mýto, autobusové nádraží: ok; slots 16:00, real 16:00; exact / within 3 / all 3 / 3 / 4; 39 min; typed 54 366 419

### 927 Vysoké Mýto-Vinary-Jenišovice-Luže

Detour timetable to 30 Jun 2027 (same stops as the regular one; only the 5:40 differs). One bus: Vysoké Mýto 12:05 → Jenišovice → 12:45, 14:05 → Vraclav → 14:15, 14:45 → Luže → 15:30, 16:10 → Jenišovice → 16:38, 18:20 → Luže. Every 240: 14:45 / 15:30 and 16:10 / 16:38 exact; 12:05 and 12:45 are 5 to 7 minutes off; the Vraclav short and the 18:20 are off the pattern. The Luže leg takes the road of the 18:20, which also serves Vysoké Mýto, Domoradice, horní.

- **927**, every 240, 1 bus, window 14:30-18:30
  - Vysoké Mýto, autobusové nádraží → Luže, autobusová stanice: ok; slots 14:45, real 14:45 18:20; exact / within 3 / all 1 / 1 / 4; 42 min; typed 104
  - Luže, autobusová stanice → Vysoké Mýto, autobusové nádraží: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 3; 36 min; typed 149
  - Vysoké Mýto, autobusové nádraží → Jenišovice, obecní úřad: ok; slots 16:10, real 16:10; exact / within 3 / all 1 / 1 / 2; 27 min; typed 189
  - Jenišovice, obecní úřad → Vysoké Mýto, autobusové nádraží: ok; slots 16:38, real 16:38; exact / within 3 / all 1 / 1 / 2; 22 min; typed 217

### Not modelled

- 241: One morning trip, Žamberk 7:22 to Rokytnice through Kunvald; every stop is on 902.
- 866: One evening trip, Lanškroun 22:30 to Rychnov na Moravě through Luková and Trpík; its stops are on 934, 860 and on 910 Luková of the Svitavsko sheet (Trpík).
- 915: Two afternoon trips, Lanškroun 14:46 to Bystřec through Horní and Dolní Čermná, back 15:25; every stop is on 913 and 912.

## Found in the data

- 700917 (Horní Heřmanice – Cotkytle – Tatenice – Lanškroun) and 700968 (Jablonné – Sobkovice) end on 12 Dec 2026. From 13 Dec Cotkytle and Strážná are on 871 (with 870 on to Lanškroun), the Horní Heřmanice stops on 950 and 964, Sobkovice on 962; Sázava, SZP has no bus at all.
- 925 and 927 are read from detour versions valid 13 Dec 2026 - 30 Jun 2027 (they win by the version rule). They serve the same stops as the regular versions; only one early-morning trip each has other times (925 5:29 from Luže, 927 5:40 from Vysoké Mýto).
- The town line 705100 writes its stops as the regional lines do ("Ústí n.Orl.,Hylváty,Dukla"); no stop is merged (`terminus_alias` is empty).
- 71 trips list one stop twice in a row (a detour row); the local reader keeps it once.

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Plates: there is no vehicle source yet. Worth checking first: 963 + 960 at Jablonné (timing only), whether 912 runs with 911 or 913 at Lanškroun, and where the 910 + 870 buses go after Moravská Třebová.
- Guaranteed connections and timed hubs; stands.
- The sheet page: 04_roster and 06_render were not run.

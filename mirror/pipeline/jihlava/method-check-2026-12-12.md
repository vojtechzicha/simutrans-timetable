# Method check, Jihlava, 12 Dec 2026 (bus schedule method v4, city rules)

Timetable: CIS JŘ bus and city-transport exports of 9 Dec 2026, Tue 15 Dec 2026. The bus lines 765002-765052 are in the bus export, the trolleybus lines 765101-765112 only in the city-transport export (traction T). Every licence of `scope.json` was read from the version valid on the day (all from 14 Dec 2026 except 765111 and 765112, whose only versions run to 31 Dec 2026); the trip counts equal `scope.json` once twin trips are counted. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 23 lines: 14 with Simutrans lines, 10 and 12 on the cards of 7 and 2, not modelled Bus 31, Bus 32, Bus 42, Bus š1, Bus š2, Trolleybus T, Trolleybus 112. 23 Simutrans lines: 27 trolleybuses, 12 buses.
- 88 timed legs: 85 pass Step 4, 3 do not: 765101 A from Hlavní nádraží (FEWER), 765107 D from Poliklinika (FEWER), 765107 D from Hlavní nádraží (FEWER). A: depot pull-ins; D: the Step 5 split. Each is explained under its line.
- Coverage: 123 stops served 13:00-19:00, 122 on a line here, uncovered: Jihlava, Škola Jungmannova (A school stop served only by the school line š2 (school days…).
- branch_check: 1 flag (BRANCH E:): E read at Masarykovo náměstí horní also sees two pull-outs from Brtnická ulice. path_check: none. passing_check: EACH WAY on 765109, 765102, 765101, 765004, 765010, 765105, 765110; ONE WAY on none. Each is explained under its line.
- Claims check (`scripts/claims_check.py`, audit-claims.txt): 0 trips typed twice; 1 slot without a real trip inside its line's window (G Horní Kosov 17:22: the 17:23 runs only to BOSCH Pávov; on the card). The slots outside each line's window are the pattern repeating through the day.
- The longest Simutrans line has 165 schedule entries (2 + 12 (bus 2)); the limit is 255.
- No owner checks: every choice below is settled by a rule.
- Read in each line's own model hour (no hand anchor or window), 14 legs do not pass; the hand anchors and windows are explained under each line:
  - 765101 A, from Hlavní nádraží: window 15:30-17:30, slots 15:40 15:55 16:10 16:25 16:40 16:55 17:10 17:25, real 15:35 15:40 15:55 16:10 16:25 16:40 16:55 17:05 17:10 17:25
  - 765107 D, from Poliklinika: window 14:00-16:00, slots 14:27 15:27(-), real 14:27
  - 765107 D Březinova konečná, from Březinova konečná: window 14:00-16:00, slots 14:37(-) 15:37, real 15:37
  - 765105 E, from V Ráji: window 13:20-15:20, slots 13:45(-) 14:15(-) 14:45 15:15, real 13:28 14:45 15:15
  - 765105 E, from Motorpal hala: window 13:20-15:20, slots 13:45(-) 14:15 14:45(-) 15:15, real 13:55 14:12 15:15
  - 765109 G Kaufland, from Horní Kosov: window 13:00-15:00, slots 13:12(-) 13:32(-) 13:52(-) 14:12(-) 14:32(-) 14:52, real 14:52
  - 765109 G Kaufland, from Kaufland: window 13:00-15:00, slots 13:12(-) 13:32(-) 13:52(-) 14:12(-) 14:32(-) 14:52(-), real none
  - 765110 H, from Poliklinika: window 14:20-16:20, slots 14:20(-) 14:40(-) 15:00 15:20 15:40 16:00, real 14:27 14:47 15:00 15:20 15:40 16:00
  - 765007 7 + 10, from Masarykovo náměstí: window 15:30-17:30, slots 16:01(-) 17:13(-), real none
  - 765007 7 + 10, from Kosov: window 15:30-17:30, slots 16:18(-), real 15:40 16:31
  - 765007 7 + 10, from Popice: window 15:30-17:30, slots 15:37 16:49(-), real 15:35 16:55
  - 765008 8, from Masarykovo náměstí: window 15:30-17:30, slots 17:10(-), real none
  - 765008 8, from Masarykovo náměstí: window 15:30-17:30, slots 16:20(-), real 16:15
  - 765008 8, from Hybrálec: window 15:30-17:30, slots 16:45(-), real 16:40

## Vehicles and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Vehicles | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| A | 15 | 2 | 8 | 11.5 (from 15:30) | 13 |
| B | 15 | 4 | 8 | 8.5 (from 13:20) | 29 |
| C | 15 | 5 | 8 | 8.5 (from 13:00) | 27 |
| D | 60 | 1 | 2 | 4 (from 13:00) | 27 |
| D Březinova konečná | 60 | 1 | 2 | 4 (from 13:00) | 20 |
| E | 30 | 2 | 4 | 7.5 (from 13:00) | 20 |
| F | 30 | 2 | 4 | 4.5 (from 13:00) | 22 |
| G | 20 | 4 | 6 | 13.5 (from 13:00) | 37 |
| G Kaufland | 20 | 2 | 6 | 13.5 (from 13:00) | 17 |
| G + E | 60 | 1 | 4 | 13.5 (from 13:00) | 19 |
| H | 20 | 3 | 6 | 7 (from 13:00) | 24 |
| 7 + 10 | 72 | 1 | 4.17 | 2 (from 13:40) | 18 |
| 8 | 120 | 1 | 3 | 2.5 (from 14:20) | 23 |
| 9 | 480 | 1 | 0.75 | 1.5 (from 13:50) | 9 |
| 41 | 480 | 1 | 0.38 | 1 (from 13:00) | 35 |
| 4 Heroltice + Henčov | 480 | 1 | 0.88 | 8.5 (from 13:20) | 24 |
| 4 Heroltice | 480 | 1 | 0.75 | 8.5 (from 13:20) | 25 |
| 4 V Ráji | 480 | 1 | 1.12 | 8.5 (from 13:20) | 28 |
| 2 + 12 (bus 1) | 480 | 1 | 1 | 5.5 (from 13:00) | 48 |
| 2 + 12 (bus 2) | 480 | 1 | 1.38 | 5.5 (from 13:00) | 43 |
| 2 + 12 (bus 3) | 480 | 1 | 1.25 | 5.5 (from 13:00) | 45 |
| 2 (bus 4) | 480 | 1 | 0.75 | 5.5 (from 13:00) | 34 |
| 2 (bus 5) | 480 | 1 | 0.5 | 5.5 (from 13:00) | 29 |

## Vehicles that change line

Every terminus and every stop where a trip ends was read: the JDF of DPMJ has no Navaznosti and no course numbers, and the national list `cr-plan/data/derived/interline.txt` has no 765 line, so the evidence is trips of one line ending where another starts in the same minute or a few minutes later, stops where one line only arrives and the other only leaves, and chains a line cannot run on its own. Trolleybus and bus handovers in the same minute are chance (4 → A at Hlavní nádraží, 8 → A at Dům kultury). No DPMJ vehicle runs a regional line (other operators), so no pair crosses into another sheet.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| G → E → G | Chlumova, Romana Havelky | G ends at Chlumova 13:27, 14:07, 14:27 and E leaves there the same minute; E ends at Romana Havelky 13:50, 14:30, 14:50 and G leaves the same minute. | Yes: G + E every 60, the 13:12 / 14:12 round, 1 trolleybus. |
| 10 ⇄ 7 | Masarykovo náměstí dolní | 10 arrives 12:55, 14:04, 15:14 and 7 leaves 12:55, 14:05, 15:15; 7 arrives 13:33, 14:43 and 10 leaves 13:38, 14:46; the alternation goes on 16:30-19:10. | Yes: 7 + 10 every 72, 1 bus. |
| 2 ⇄ 12 | Velký Beranov, Masarykovo náměstí, Malý Beranov | 2 arrives 12:51, 13:37 and 12 leaves 13:00, 13:44; 12 arrives 14:58, 15:32 and 2 leaves 15:20, 15:48; 2 ends at Masarykovo náměstí horní 15:00 and 12 leaves the square 15:10; 2 ends at Malý Beranov 16:40 and 12 leaves 17:08. | Yes: 2 + 12, three of the five bus circuits switch. |
| 41 / 42 → 4 → 41 / 42 | Swoboda-Stamping, Moravské kovárny | 41 and 42 end 13:36 / 13:37; short 4 trips 13:37-14:08; 41 and 42 leave Moravské kovárny 14:10. Once a shift, either bus fits. | No: sentence on the cards of 41 and 4. |
| 42 → 4 | Znojemská ulice, Na Helenínské | 4 13:43 V Ráji - Znojemská ulice, 42 13:47 - Na Helenínské, 4 13:57 to Henčov. Once a day. | No: sentence on the card of 4. |
| F → A | Dopravní podnik | F ends 17:27, 17:47, 18:27 and A leaves 17:27, 17:48 (to the depot), 18:27: evening, as F thins out. | No: sentence on the card of A and F. |
| B → A, C/D/E/G/2 → A, A → G/E/4/D | Hlavní nádraží, Dům kultury, Chlumova, Gorkého, Brtnická ulice | Pull-ins and pull-outs on A's licence. | No: depot runs. |
| E → T → E | Masarykovo náměstí horní, Městské nádraží | E ends 14:23, T 14:25 to Městské nádraží, T 15:46 back, E 15:54. A trolleybus parked between peaks. | No: T not modelled; the 15:54 E counts for its slot. |
| C ⇄ G | Horní Kosov | C arrives :20 / :50 and G leaves :22 / :52; G arrives :59 / :29 and C leaves :00 / :30 (10 and 9 times). But C every 15 and G every 20 also turn on their own at a constant 10 and 3 minutes, nothing is saved and no round fits only the swap. | No: a pair without evidence stays apart. |
| D ⇄ H | Poliklinika | D arrives :57, H leaves :00. Poliklinika is a loop where each leaves in the minute it arrives. | No. |
| 12 → 2 | Velký Beranov 16:20 | 12 arrives and 2 leaves in the same minute, once; the school-day twins put the 16:20 2 on the bus from Zborná. | Not as a pair (the 12 bus goes on as 12 at 16:54). |

## Line by line

### Trolleybus A Dopravní podnik - Masarykovo náměstí - Hlavní nádraží (765101)

Dopravní podnik :12 :27 :42 :57 and Hlavní nádraží :10 :25 :40 :55 all day, 13 minutes each way: exact every 15. At Hlavní nádraží the arrival and the departure are in the same minute (a loop): `lay: 0`, so 2 trolleybuses (with a 15-minute stand there it would be 3; nothing in the data shows a stand). A's licence also carries the depot moves of the other lines: 33 trips Dopravní podnik – Brtnická ulice (pull-outs; at Brtnická ulice G, E, 4 and D start the same minute) and the trips from Dům kultury, Chlumova and Gorkého into Dopravní podnik (pull-ins of the other trolleybus lines). Depot runs are never modelled. The extra departures from Hlavní nádraží (15:35, 17:05, 18:20, 18:45, 18:50) are B trolleybuses going in (B arrives 15:32 and 17:02): they make the Step 4 FEWER flag (10 real against 8 slots in 15:30-17:30) and the passing-check EACH WAY at Tylova; both are depot runs.

- **A**, every 15, 2 vehicles, window 15:30-17:30
  - Jihlava, Dopravní podnik → Jihlava, Hlavní nádraží: ok; slots 15:42 15:57 16:12 16:27 16:42 16:57 17:12 17:27, real 15:42 15:57 16:12 16:27 16:42 16:57 17:12 17:27; exact / within 3 / all 56 / 58 / 66; 13 min; typed 11
  - Jihlava, Hlavní nádraží → Jihlava, Dopravní podnik: FEWER; slots 15:40 15:55 16:10 16:25 16:40 16:55 17:10 17:25, real 15:35 15:40 15:55 16:10 16:25 16:40 16:55 17:05 17:10 17:25; exact / within 3 / all 57 / 62 / 74; 13 min; typed 9

### Trolleybus B Hlavní nádraží - Masarykovo náměstí - Na Dolech - (Motorpal Hala) (765102)

Hlavní nádraží :04 :19 :34 :49, Na Dolech :04 :19 :34 :49, 28-29 minutes, exact every 15, 4 trolleybuses (1-2 minutes at Na Dolech, 2 at Hlavní nádraží). About hourly a trip runs one stop on to Motorpal hala (from Hlavní nádraží 13:04, 13:34, 15:04, 17:19, 18:34; from Motorpal hala 13:46, 14:16, 15:46, 18:01, passing Na Dolech in its :49 / :19 slot, so the leg reads them there). Motorpal hala is on E every 30 minutes and on 8, so this variant has no stop of its own (Step 8: listed), and in 15:00-18:00 it has 3 trips, short of the branch rule. The passing check's EACH WAY at Motorpal hala is this variant.

- **B**, every 15, 4 vehicles, window 15:30-17:30
  - Jihlava, Hlavní nádraží → Jihlava, Na Dolech: ok; slots 15:34 15:49 16:04 16:19 16:34 16:49 17:04 17:19, real 15:34 15:49 16:04 16:19 16:34 16:49 17:04 17:19; exact / within 3 / all 54 / 61 / 65; 29 min; typed 3
  - Jihlava, Na Dolech → Jihlava, Hlavní nádraží: ok; slots 15:34 15:49 16:04 16:19 16:34 16:49 17:04 17:19, real 15:34 15:49 16:04 16:19 16:34 16:49 17:04 17:19; exact / within 3 / all 55 / 61 / 67; 28 min; typed 3

### Trolleybus C Horní Kosov -  Masarykovo náměstí - Březinova - Městské nádraží (765104)

Horní Kosov :00 :15 :30 :45, Městské nádraží :09 :24 :39 :54, exact every 15 from 12:00 to 17:45, 5 trolleybuses (10 minutes at Horní Kosov, 12 at Městské nádraží). Short trips to Dům kultury, Masarykovo náměstí horní and Březinova konečná (2 a day) are on this line's path or on D. C and G both turn at Horní Kosov (see the table of buses that change line): no evidence that they swap.

- **C**, every 15, 5 vehicles, window 15:30-17:30
  - Jihlava, Horní Kosov → Jihlava, Městské nádraží: ok; slots 15:30 15:45 16:00 16:15 16:30 16:45 17:00 17:15, real 15:30 15:45 16:00 16:15 16:30 16:45 17:00 17:15; exact / within 3 / all 51 / 55 / 62; 27 min; typed 14
  - Jihlava, Městské nádraží → Jihlava, Horní Kosov: ok; slots 15:39 15:54 16:09 16:24 16:39 16:54 17:09 17:24, real 15:39 15:54 16:09 16:24 16:39 16:54 17:09 17:24; exact / within 3 / all 50 / 59 / 62; 26 min; typed 8

### Trolleybus D (Hlavní nádraží) - Březinova - Masarykovo nám.- Seifertova - Poliklinika (765107)

Until 15:00 every 30 minutes Poliklinika (:27 :57) – Hlavní nádraží (:00 :30); from 15:00 hourly-ish Poliklinika (14:57, 15:57, 16:57, 17:42, 18:27) – Březinova konečná (15:37, 16:37, 17:22, 18:07), a stop no other line serves. Its busiest two hours are 14:00-16:00 by the anchor rule, but the two destinations never run at once. Step 5 (Ex4): each destination its own hourly Simutrans line, set so that together they leave Poliklinika every 30 minutes as D does: Hlavní nádraží at :27 (window 12:30-15:00), Březinova konečná at :57 (window 15:00-17:00, exact). The :57 trips to Hlavní nádraží (12:57, 13:57) and the :30 from Hlavní nádraží are off the pattern; that is the Step 4 FEWER on both legs of D (4 real against 2 slots). Keeping D to Hlavní nádraží every 30 would put two trolleybuses on Poliklinika :57 (the Březinova line's minute), which Step 5 forbids. 1 + 1 trolleybuses, as the 2 real ones. At Poliklinika the trolleybus leaves in the minute it arrives (a loop): `lay: 0`.

- **D**, every 60, 1 vehicle, window 12:30-15:00
  - Jihlava, Poliklinika → Jihlava, Hlavní nádraží: FEWER; slots 13:27 14:27, real 12:57 13:27 13:57 14:27; exact / within 3 / all 4 / 4 / 8; 24 min; typed 26
  - Jihlava, Hlavní nádraží → Jihlava, Poliklinika: FEWER; slots 13:00 14:00, real 13:00 13:30 14:00 14:30; exact / within 3 / all 5 / 5 / 9; 27 min; typed 59
- **D Březinova konečná**, every 60, 1 vehicle, window 15:00-17:00
  - Jihlava, Poliklinika → Jihlava, Březinova konečná: ok; slots 15:57 16:57, real 15:57 16:57; exact / within 3 / all 8 / 8 / 13; 19 min; typed 56
  - Jihlava, Březinova konečná → Jihlava, Poliklinika: ok; slots 15:37 16:37, real 15:37 16:37; exact / within 3 / all 7 / 8 / 14; 20 min; typed 36

### Trolleybus E V Ráji - Masarykovo náměstí - Motorpal hala (765105)

V Ráji :15 :45, Motorpal hala :15 :45, 18-20 minutes, exact all midday; 2 trolleybuses. Between 13:15 and 15:15 the trolleybuses run peak pieces (G + E, depot moves, the T positioning to Městské nádraží), so the hand anchor is 16:00. In 15:30-17:30 the V Ráji leg is read at the knot Masarykovo náměstí horní (knot_at :23 :53, 8 minutes): the 15:54 starts there instead of V Ráji (a trolleybus that waited at Městské nádraží since 14:30). The way back is read to Dům kultury: the 16:15 ends there (into the depot). Both legs pass Step 4. branch_check: the knot reading also sees two pull-outs from Brtnická ulice (13:32, 17:50) - depot runs. passing_check EACH WAY at Staré Hory: the G + E pieces and depot moves listed on the card.

- **E**, every 30, 2 vehicles, window 15:30-17:30
  - Jihlava, V Ráji → Jihlava, Motorpal hala: ok; slots 15:45 16:15 16:45 17:15, real 15:46 16:15 16:45 17:15; exact / within 3 / all 17 / 23 / 33; 20 min; typed 14
  - Jihlava, Motorpal hala → Jihlava, V Ráji: ok; slots 15:45 16:15 16:45 17:15, real 15:45 16:15 16:45 17:15; exact / within 3 / all 21 / 24 / 35; 18 min; typed 14

### Trolleybus F Dopravní podnik - Masarykovo náměstí - Purmerendská (765108)

Dopravní podnik :05 :35, Purmerendská :27 :57 (a loop: the trolleybus leaves in the minute it arrives, `lay: 0`), 20-22 minutes, exact every 30 12:05-17:05; 2 trolleybuses. After 17:00 hourly; the F trolleybuses then go on as A at Dopravní podnik (17:27, 18:27): evening, not modelled.

- **F**, every 30, 2 vehicles, window 15:30-17:30
  - Jihlava, Dopravní podnik → Jihlava, Purmerendská: ok; slots 15:35 16:05 16:35 17:05, real 15:35 16:05 16:35 17:05; exact / within 3 / all 22 / 22 / 25; 22 min; typed 4
  - Jihlava, Purmerendská → Jihlava, Dopravní podnik: ok; slots 15:57 16:27 16:57 17:27, real 15:57 16:27 16:57 17:07 17:27; exact / within 3 / all 22 / 22 / 26; 20 min; typed 26

### Trolleybus G Horní Kosov - Masarykovo náměstí - Antonínův Důl (765109)

Main pattern Horní Kosov :02 :22 :42 – Antonínův Důl :03 :23 :43 every 20 (from 15:00 the Antonínův Důl minutes are :00 :20 :43 and then :04 :24 :44, within 3 of the slots but two). Some trips stop at BOSCH Pávov on the way (12:42, 13:22, 15:00, 15:02, 15:20, 16:42, 17:01) or loop through Střítež, Jipocar (13:02, 14:05); they count for the main slots, the stop list is the straight one. Its busiest two hours are 13:00-15:00 because of the shift-change trips to BOSCH Pávov, all on stops of G and H, so the hand anchor is 16:00 (method v4: model hour by hand). Short workings Horní Kosov – Kaufland run between the main trolleybuses from 14:52 to 16:12 (out 14:52, 15:12, 15:32, 15:52; back 15:12, 15:32, 15:52 to Chlumova, 16:12): a peak short working by the city rule (3 or more trips 15:00-17:59, a 16:xx departure, no depot end, alongside the main pattern), so G Kaufland, every 20 at :12 :32 :52, read in its own hour 15:00-16:00, the way back read to Chlumova. G + E: G trolleybuses run Horní Kosov 13:12, 13:52, 14:12 to Chlumova and on as E to Motorpal hala in the same minute (13:27, 14:07, 14:27), and E trolleybuses from Motorpal hala 13:47, 14:27, 14:47 run to Romana Havelky and on as G in the same minute (13:50, 14:30, 14:50): one trolleybus does the round 13:12 and 14:12, another once at 13:52. Through vehicles are always modelled: one Simutrans line every 60 at the 13:12 / 14:12 round (1 trolleybus), Chlumova and Romana Havelky untimed (no wait), the 13:52 round off the pattern. passing_check EACH WAY at BOSCH Pávov: the BOSCH trips and shift extras above. Claims check: the slot Horní Kosov 17:22 has no trip to Antonínův Důl (the 17:23 runs only to BOSCH Pávov); it is on the card.

- **G**, every 20, 4 vehicles, window 15:30-17:30
  - Jihlava, Horní Kosov → Jihlava, Antonínův Důl: ok; slots 15:42 16:02 16:22 16:42 17:02 17:22(-), real 15:42 16:02 16:22 16:42 17:03; exact / within 3 / all 27 / 34 / 35; 37 min; typed 1
  - Jihlava, Antonínův Důl → Jihlava, Horní Kosov: ok; slots 15:43 16:03 16:23 16:43 17:03 17:23, real 15:43 16:04 16:24 16:44 17:01 17:25; exact / within 3 / all 17 / 34 / 35; 36 min; typed 2
- **G Kaufland**, every 20, 2 vehicles, window 15:00-16:00
  - Jihlava, Horní Kosov → Jihlava, Kaufland: ok; slots 15:12 15:32 15:52, real 15:12 15:32 15:52; exact / within 3 / all 6 / 6 / 6; 17 min; typed 11
  - Jihlava, Kaufland → Jihlava, Horní Kosov: ok; slots 15:12 15:32 15:52, real 15:12 15:32 15:52; exact / within 3 / all 5 / 5 / 5; 17 min; typed 11
- **G + E**, every 60, 1 vehicle, window 13:00-15:00
  - Jihlava, Horní Kosov → Jihlava, Chlumova: ok; slots 13:12 14:12, real 13:12 13:52 14:12; exact / within 3 / all 3 / 3 / 6; 15 min; typed 11
  - Jihlava, Chlumova → Jihlava, Motorpal hala: not timed (the trolleybus runs on as E)
  - Jihlava, Motorpal hala → Jihlava, Romana Havelky: ok; slots 13:47 14:47, real 13:47 14:27 14:47; exact / within 3 / all 3 / 3 / 6; 3 min; typed 46
  - Jihlava, Romana Havelky → Jihlava, Horní Kosov: not timed (the trolleybus runs on as G)

### Trolleybus H BOSCH Pávov - Poliklinika - BOSCH Pávov (765110)

Poliklinika :00 :20 :40 (a loop, `lay: 0`), BOSCH Pávov :18 :38 :58, 22-24 minutes, every 20, 3 trolleybuses. Some trolleybuses turn at Zadní Bedřichov, one stop short: the way out is read to Zadní Bedřichov (core_to) and the way back at Zadní Bedřichov (knot_at :01 :21 :41, 3 minutes after BOSCH Pávov), so they count for their slots; the Simutrans line runs every trip to BOSCH Pávov (branch_check: ok). Between 14:05 and 14:47 the minutes move (Poliklinika 14:27, 14:47; BOSCH Pávov 14:05, 14:25) around the shift change, so the hand anchor is 16:00; those trips are off the pattern (passing_check EACH WAY at Škola Bedřichov).

- **H**, every 20, 3 vehicles, window 15:30-17:30
  - Jihlava, Poliklinika → Jihlava, BOSCH Pávov: ok; slots 15:40 16:00 16:20 16:40 17:00 17:20, real 15:40 16:00 16:20 16:40 17:00 17:19; exact / within 3 / all 28 / 37 / 44; 24 min; typed 19
  - Jihlava, BOSCH Pávov → Jihlava, Poliklinika: ok; slots 15:38 15:58 16:18 16:38 16:58 17:18, real 15:38 15:58 16:18 16:38 16:59 17:19; exact / within 3 / all 29 / 40 / 46; 22 min; typed 17

### Bus 7 Popice - Vysoká - Masarykovo náměstí dolní (765007)

One bus runs 10 and 7 in turn: 10 Masarykovo náměstí 12:35, 13:38, 14:46 to Kosov, back 12:45, 13:55, 15:03 to Masarykovo náměstí dolní, where 7 leaves in the same minute or the next (12:55, 14:05, 15:15) to Popice, back 13:15, 14:25, 15:35; 7 arrives 13:33 and 14:43 and 10 leaves 13:38 and 14:46. From 16:30 the alternation goes on with a slower round (7 16:30, 10 17:25, 7 18:00, 10 18:50); a second bus runs 10 at 15:25 and 16:20. Switching buses are always modelled: one Simutrans line 7 + 10, card on 7 (10 stops against 7). The round is 68 minutes; every 70 does not divide 1440, so every 72 (one bus), the 10 slots set at 13:37 / 13:54 so that 12:35 - 15:03 are within 3 minutes (the 13:37 slot runs 1 minute before the real 13:38). 10 by Demlova (the slots' trips) out, straight back by Zoologická zahrada. All legs pass Step 4 in 12:30-16:00. The evening and the second bus's 10 trips (15:25 to 18:50) are off the pattern: passing_check EACH WAY at Zoologická zahrada.

- **7 + 10**, every 72, 1 vehicle, window 12:30-16:00
  - Jihlava, Masarykovo náměstí → Jihlava, Kosov: ok; slots 13:37 14:49, real 13:38 14:46; exact / within 3 / all 0 / 2 / 2; 16 min; typed 36
  - Jihlava, Kosov → Jihlava, Masarykovo náměstí dolní: ok; slots 12:42 13:54 15:06, real 12:45 13:55 15:03 15:40; exact / within 3 / all 0 / 4 / 12; 9 min; typed 53
  - Jihlava, Masarykovo náměstí dolní → Jihlava, Popice: ok; slots 12:53 14:05 15:17, real 12:55 14:05 15:15; exact / within 3 / all 2 / 7 / 13; 18 min; typed 64
  - Jihlava, Popice → Jihlava, Masarykovo náměstí dolní: ok; slots 13:13 14:25 15:37, real 13:15 14:25 15:35; exact / within 3 / all 1 / 5 / 12; 18 min; typed 12
  - Jihlava, Masarykovo náměstí dolní → Jihlava, Masarykovo náměstí dolní: not timed (a few metres across the square, no stop)

### Bus 10 Kosov - Masarykovo náměstí (765010)

On the card of 7 (7 + 10).


### Bus 8 Hybrálec - Masarykovo náměstí (765008)

One bus, Masarykovo náměstí 13:10, 14:20, 15:10, 16:15, 18:35, Hybrálec 13:35, 14:45, 15:35, 16:40, 18:50: 70 and 50 minutes apart in turn. Every 120 with both ends twice in the schedule (odd hours :10 / :35, even hours :20 / :45) is exact on 6 of the 8 trips 13:10-16:40 (16:15 and 16:40 5 minutes off); every 60 or 72 have empty slots. Out by Škola Rošického, Horní Kosov and Škola Jarní (all afternoon trips); back straight at :35, by Motorpal hala at :45. The :35 leg is read to Dům kultury: the 15:35 ends there (branch_check ok). The bus runs this pattern 13:10-16:40 and then pauses until 18:35, so the hand anchor is 14:30; in the default window (15:30-17:30) the 17:10 slot has no trip.

- **8**, every 120, 1 vehicle, window 14:00-16:00
  - Jihlava, Masarykovo náměstí → Hybrálec: ok; slots 15:10, real 15:10; exact / within 3 / all 2 / 2 / 3; 23 min; typed 9
  - Hybrálec → Jihlava, Masarykovo náměstí horní: ok; slots 15:35, real 14:45 15:35; exact / within 3 / all 2 / 2 / 7; 16 min; typed 34
  - Jihlava, Masarykovo náměstí horní → Jihlava, Masarykovo náměstí: not timed (a few metres across the square, no stop)
  - Jihlava, Masarykovo náměstí → Hybrálec: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 4; 23 min; typed 79
  - Hybrálec → Jihlava, Masarykovo náměstí horní: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 6; 19 min; typed 104
  - Jihlava, Masarykovo náměstí horní → Jihlava, Masarykovo náměstí: not timed (a few metres across the square, no stop)

### Bus 9 Chlumova - Masarykovo nám.dolní - NC AVENTIN (765009)

Masarykovo náměstí dolní 8:40, 10:50, 13:50, 15:40, 18:10, NC AVENTIN 8:55, 11:05, 14:03, 15:50, 18:25, 20:17. NC AVENTIN has no other line. The gaps (130, 180, 110, 150 minutes) have no repeating interval: every 120 hits one trip, every 240 two; so the three afternoon trips each way are typed as they are on every 480 (Step 8, exact; repeats 5:50, 7:40, 10:10 and 21:50). 1 bus.

- **9**, every 480, 1 vehicle, window 15:30-17:30
  - Jihlava, Masarykovo náměstí dolní → Jihlava, NC AVENTIN: ok; slots 15:40, real 15:40; exact / within 3 / all 3 / 3 / 5; 9 min; typed 69 289 399
  - Jihlava, NC AVENTIN → Jihlava, Masarykovo náměstí dolní: ok; slots 15:50, real 15:50; exact / within 3 / all 3 / 3 / 6; 9 min; typed 84 302 409

### Bus 41 Dopravní podnik - S.K. Neumanna - Swoboda Stamping (765041)

Shift line, every 480 all day: Dopravní podnik 5:02 and 13:02, Fibichova 21:07 (5 minutes after the 21:02 repeat, on the same road), back from Moravské kovárny 6:10 and 14:10 to Dopravní podnik and 22:10 to Masarykovo náměstí dolní. Fritzova is on no other line, so it gets a line; the out trip ends at Swoboda-Stamping and the way back starts at Moravské kovárny (one-way stops): an empty move between them. Between the shifts the 41 and 42 buses run short 4 trips in the factory area (13:37 Moravské kovárny – Masarykovo náměstí horní, 13:45 – Doornite – Hlavní nádraží, 13:58 and 14:04 back, both meeting the 14:10 departures of 41 and 42): once a shift and the two buses fit them equally, so they are off the pattern.

- **41**, every 480, 1 vehicle, window 13:00-15:00
  - Jihlava, Dopravní podnik → Jihlava, Swoboda-Stamping: ok; slots 13:02, real 13:02; exact / within 3 / all 2 / 2 / 2; 34 min; typed 241
  - Jihlava, Swoboda-Stamping → Jihlava, Moravské kovárny: not timed (empty, no stops on the way)
  - Jihlava, Moravské kovárny → Jihlava, Dopravní podnik: ok; slots 14:10, real 14:10; exact / within 3 / all 2 / 2 / 2; 35 min; typed 309

### Bus 4 Heroltice - Henčov - Masarykovo náměstí - V Ráji (765004)

About every 30 minutes past Hruškové Dvory each way, but every trip has other ends (Masarykovo náměstí horní, V Ráji, Hlavní nádraží; Heroltice, Henčov, Moravské kovárny) and roads (by Hlavní nádraží or Polenská ulice; through the Swoboda area or by Moravské kovárny). Read by bus (trips chained end to start, waits up to 65 minutes, the longest at V Ráji by the depot): bus 1 Heroltice 13:31 - 16:51 Henčov, bus 2 Masarykovo náměstí horní 14:51 - 18:02 (three Heroltice rounds), bus 3 V Ráji 14:15 - 19:25. Repeating patterns tried on the Heroltice trips: no interval up to 120 passes Step 4 (every 180 passes only with one slot in the window and hits 2 of 7 trips). Its Simutrans lines are each one bus's real afternoon as a circuit every 480 (Step 8: a one-bus sequence of several trips; the period also keeps the repeats out of 13:00-19:00). No shorter interval fits: the bus's trips have no repeating minute and their ends change every trip, so every typed departure is a real trip at its real minute, by its own road; each leg is held to its own road with `notvia`, so Step 4 reads it against the trips of that road only, and every leg passes. Off the pattern: the 12:58 - 14:23 trips of the shift buses and pull-outs, 14:12 Henčov - V Ráji, 17:12 into the depot, 18:21, 18:38 and the evening (passing_check EACH WAY at Masarykovo náměstí horní).

- **4 Heroltice + Henčov**, every 480, 1 vehicle, window 13:00-19:00
  - Jihlava, Heroltice → Jihlava, Masarykovo náměstí horní: ok; slots 13:31, real 13:31; exact / within 3 / all 1 / 1 / 5; 19 min; typed 270
  - Jihlava, Masarykovo náměstí horní → Jihlava, Heroltice: ok; slots 14:00, real 13:02 14:00; exact / within 3 / all 1 / 1 / 5; 18 min; typed 299
  - Jihlava, Heroltice → Jihlava, Masarykovo náměstí horní: ok; slots 14:46, real 14:46; exact / within 3 / all 1 / 1 / 2; 24 min; typed 345
  - Jihlava, Masarykovo náměstí horní → Jihlava, Henčov: ok; slots 15:15, real 15:15 15:53; exact / within 3 / all 1 / 1 / 5; 20 min; typed 374
  - Jihlava, Henčov → Jihlava, Masarykovo náměstí horní: ok; slots 15:42, real 15:42; exact / within 3 / all 1 / 1 / 2; 21 min; typed 401
  - Jihlava, Masarykovo náměstí horní → Jihlava, Henčov: ok; slots 16:51, real 16:51 18:21; exact / within 3 / all 1 / 1 / 3; 20 min; typed 470
  - Jihlava, Henčov → Jihlava, Heroltice: not timed (empty, no stops on the way)
- **4 Heroltice**, every 480, 1 vehicle, window 13:00-19:00
  - Jihlava, Masarykovo náměstí horní → Jihlava, Heroltice: ok; slots 14:51, real 14:51; exact / within 3 / all 1 / 1 / 3; 23 min; typed 350
  - Jihlava, Heroltice → Jihlava, Masarykovo náměstí horní: ok; slots 15:16, real 15:16; exact / within 3 / all 1 / 1 / 1; 23 min; typed 375
  - Jihlava, Masarykovo náměstí horní → Jihlava, Heroltice: ok; slots 16:16, real 16:16; exact / within 3 / all 1 / 1 / 2; 20 min; typed 435
  - Jihlava, Heroltice → Jihlava, Masarykovo náměstí horní: ok; slots 16:40, real 16:40; exact / within 3 / all 1 / 1 / 2; 23 min; typed 459
  - Jihlava, Masarykovo náměstí horní → Jihlava, Heroltice: ok; slots 17:21, real 17:21; exact / within 3 / all 1 / 2 / 4; 25 min; typed 20
  - Jihlava, Heroltice → Jihlava, Masarykovo náměstí horní: ok; slots 17:47, real 17:47; exact / within 3 / all 1 / 2 / 2; 15 min; typed 46
- **4 V Ráji**, every 480, 1 vehicle, window 13:00-19:00
  - Jihlava, V Ráji → Jihlava, Moravské kovárny: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 4; 19 min; typed 314
  - Jihlava, Moravské kovárny → Jihlava, V Ráji: ok; slots 14:34, real 14:34; exact / within 3 / all 1 / 1 / 4; 25 min; typed 333
  - Jihlava, V Ráji → Jihlava, Henčov: ok; slots 15:45, real 15:45; exact / within 3 / all 2 / 2 / 3; 24 min; typed 404
  - Jihlava, Henčov → Jihlava, V Ráji: ok; slots 16:12, real 14:12 16:12; exact / within 3 / all 1 / 1 / 3; 28 min; typed 431
  - Jihlava, V Ráji → Jihlava, Moravské kovárny: ok; slots 17:45, real 17:45; exact / within 3 / all 1 / 1 / 1; 19 min; typed 44
  - Jihlava, Moravské kovárny → Jihlava, Hlavní nádraží: ok; slots 18:10, real 18:10; exact / within 3 / all 1 / 1 / 2; 10 min; typed 69
  - Jihlava, Hlavní nádraží → Jihlava, V Ráji: not timed (empty, no stops on the way)
  - Jihlava, V Ráji → Jihlava, Moravské kovárny: ok; slots 18:45, real 18:45; exact / within 3 / all 1 / 1 / 1; 21 min; typed 104
  - Jihlava, Moravské kovárny → Jihlava, V Ráji: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 19 min; typed 125

### Bus 2 Velký Beranov, obec - Masarykovo náměstí - Zborná (765002)

Zborná is left about every hour at :30 and Smrčenská at :50, but the buses go on to different ends each time (Malý Beranov, Helenín, Velký Beranov, Masarykovo náměstí), and they also run 12: at Velký Beranov the 2 arriving 12:51 and 13:37 leaves as 12 at 13:00 and 13:44, the 12 arriving 14:58 and 15:32 leaves as 2 at 15:20 and 15:48; the 12 from Antonínův Důl at 15:35 comes from a bus that arrived there as 12 from the square (15:10), which came as 2 from Smrčenská (14:50). After the 12 arrivals at 14:58 and 15:32 no 12 leaves Velký Beranov until 16:54. Switching buses are always modelled, so 2 and 12 are read together by bus (chains with waits 0-30 minutes; where two fit, the one the school-day twins follow: the twins of 14:31, 14:56, 15:30, 16:20, 16:50, 17:40 are one second bus, so those six are one bus). Five buses 13:00-19:00. Its Simutrans lines are each one bus's real afternoon as a circuit every 480 (Step 8: a one-bus sequence of several trips; the period also keeps the repeats out of 13:00-19:00). No shorter interval fits: the bus's trips have no repeating minute and their ends change every trip, so every typed departure is a real trip at its real minute, by its own road; each leg is held to its own road with `notvia`, so Step 4 reads it against the trips of that road only, and every leg passes. The joint lines are on the card of 2, the line with most of the trips. Off the pattern: 12:04-12:40, 15:12 Helenín - Masarykovo náměstí dolní, the bus from Kaufland 17:07 (17:22, 18:13), 12's 18:05 to Masarykovo náměstí horní and the evening.

- **2 + 12 (bus 1)**, every 480, 1 vehicle, window 13:00-19:00
  - Velký Beranov, Obec → Jihlava, Antonínův Důl: ok; slots 13:00, real 13:00; exact / within 3 / all 3 / 3 / 3; 48 min; typed 239
  - Jihlava, Antonínův Důl → Velký Beranov, Obec: ok; slots 14:15, real 14:15; exact / within 3 / all 2 / 2 / 3; 43 min; typed 314
  - Velký Beranov, Obec → Jihlava, Smrčenská: ok; slots 15:20, real 15:20; exact / within 3 / all 2 / 2 / 2; 30 min; typed 379
  - Jihlava, Smrčenská → Jihlava, Masarykovo náměstí horní: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 2; 10 min; typed 409
  - Jihlava, Masarykovo náměstí horní → Jihlava, Masarykovo náměstí dolní: not timed (empty, a few metres, no stop)
  - Jihlava, Masarykovo náměstí dolní → Jihlava, Malý Beranov: ok; slots 16:31, real 16:31; exact / within 3 / all 1 / 1 / 3; 9 min; typed 450
  - Jihlava, Malý Beranov → Jihlava, Antonínův Důl: ok; slots 17:08, real 13:08 17:08; exact / within 3 / all 1 / 1 / 5; 40 min; typed 7
  - Jihlava, Antonínův Důl → Velký Beranov, Obec: ok; slots 18:07, real 18:07; exact / within 3 / all 1 / 1 / 1; 43 min; typed 66
- **2 + 12 (bus 2)**, every 480, 1 vehicle, window 13:00-19:00
  - Jihlava, Masarykovo náměstí dolní → Velký Beranov, Obec: ok; slots 13:21, real 13:21; exact / within 3 / all 1 / 1 / 7; 16 min; typed 260
  - Velký Beranov, Obec → Jihlava, Antonínův Důl: ok; slots 13:44, real 13:44; exact / within 3 / all 1 / 1 / 2; 37 min; typed 283
  - Jihlava, Antonínův Důl → Velký Beranov, Obec: ok; slots 14:49, real 14:49; exact / within 3 / all 1 / 1 / 1; 43 min; typed 348
  - Velký Beranov, Obec → Jihlava, Zborná: ok; slots 15:48, real 15:48; exact / within 3 / all 1 / 1 / 4; 37 min; typed 407
  - Jihlava, Zborná → Jihlava, Masarykovo náměstí horní: ok; slots 16:30, real 16:30; exact / within 3 / all 1 / 1 / 6; 17 min; typed 449
  - Jihlava, Masarykovo náměstí horní → Jihlava, Masarykovo náměstí: not timed (empty, a few metres, no stop)
  - Jihlava, Masarykovo náměstí → Jihlava, Zborná: ok; slots 17:08, real 17:08; exact / within 3 / all 1 / 1 / 7; 17 min; typed 7
  - Jihlava, Zborná → Velký Beranov, Obec: ok; slots 17:30, real 17:30; exact / within 3 / all 1 / 1 / 1; 34 min; typed 29
  - Velký Beranov, Obec → Jihlava, Zborná: ok; slots 18:20, real 18:20; exact / within 3 / all 1 / 1 / 4; 37 min; typed 79
  - Jihlava, Zborná → Jihlava, Chlumova: ok; slots 18:58, real 18:13 18:58; exact / within 3 / all 1 / 1 / 5; 14 min; typed 117
  - Jihlava, Chlumova → Jihlava, Masarykovo náměstí dolní: not timed (empty, no stops on the way)
- **2 + 12 (bus 3)**, every 480, 1 vehicle, window 13:00-19:00
  - Jihlava, Malý Beranov → Jihlava, Smrčenská: ok; slots 13:28, real 13:28; exact / within 3 / all 1 / 1 / 1; 22 min; typed 267
  - Jihlava, Smrčenská → Velký Beranov, Obec: ok; slots 13:50, real 13:50; exact / within 3 / all 1 / 1 / 1; 27 min; typed 289
  - Velký Beranov, Obec → Jihlava, Smrčenská: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 1; 30 min; typed 319
  - Jihlava, Smrčenská → Jihlava, Masarykovo náměstí horní: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 1; 10 min; typed 349
  - Jihlava, Masarykovo náměstí horní → Jihlava, Masarykovo náměstí: not timed (empty, a few metres, no stop)
  - Jihlava, Masarykovo náměstí → Jihlava, Antonínův Důl: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 1; 21 min; typed 369
  - Jihlava, Antonínův Důl → Velký Beranov, Obec: ok; slots 15:35, real 15:35; exact / within 3 / all 1 / 1 / 2; 45 min; typed 394
  - Velký Beranov, Obec → Jihlava, Antonínův Důl: ok; slots 16:54, real 16:54; exact / within 3 / all 1 / 1 / 1; 44 min; typed 473
  - Jihlava, Antonínův Důl → Velký Beranov, Obec: ok; slots 18:37, real 18:37; exact / within 3 / all 1 / 1 / 1; 43 min; typed 96
  - Velký Beranov, Obec → Jihlava, Malý Beranov: not timed (empty, no stops on the way)
- **2 (bus 4)**, every 480, 1 vehicle, window 13:00-19:00
  - Jihlava, Masarykovo náměstí dolní → Jihlava, Malý Beranov: ok; slots 14:31, real 13:48 14:31; exact / within 3 / all 1 / 1 / 4; 9 min; typed 330
  - Jihlava, Malý Beranov → Jihlava, Zborná: ok; slots 14:56, real 14:56; exact / within 3 / all 1 / 1 / 2; 29 min; typed 355
  - Jihlava, Zborná → Velký Beranov, Obec: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 2; 34 min; typed 389
  - Velký Beranov, Obec → Jihlava, Smrčenská: ok; slots 16:20, real 16:20; exact / within 3 / all 1 / 1 / 1; 30 min; typed 439
  - Jihlava, Smrčenská → Velký Beranov, Obec: ok; slots 16:50, real 16:50; exact / within 3 / all 1 / 1 / 1; 27 min; typed 469
  - Velký Beranov, Obec → Jihlava, Masarykovo náměstí dolní: ok; slots 17:40, real 17:40; exact / within 3 / all 1 / 1 / 3; 20 min; typed 39
- **2 (bus 5)**, every 480, 1 vehicle, window 13:00-19:00
  - Jihlava, Helenín → Jihlava, Zborná: ok; slots 13:00, real 13:00 17:22; exact / within 3 / all 1 / 1 / 3; 25 min; typed 239
  - Jihlava, Zborná → Jihlava, Malý Beranov: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 4; 27 min; typed 269
  - Jihlava, Malý Beranov → Jihlava, Zborná: ok; slots 14:03, real 14:03; exact / within 3 / all 1 / 1 / 2; 29 min; typed 302
  - Jihlava, Zborná → Jihlava, Helenín: ok; slots 14:33, real 14:33; exact / within 3 / all 1 / 1 / 4; 24 min; typed 332

### Bus 12 Velký Beranov, obec - Masarykovo náměstí - Antonínův Důl (765012)

On the card of 2 (2 + 12).


### Not modelled

- Bus 31 (765031): Shift line Dopravní podnik – BOSCH Pávov (13:07, back 14:10 and 14:18): every stop is on B, F, G or H.
- Bus 32 (765032): Shift line Dopravní podnik – BOSCH Pávov (13:08, back 14:15, 14:28 from Královský vršek): every stop is on A, C, E or H.
- Bus 42 (765042): Shift line Dopravní podnik – Swoboda-Stamping (13:14, back 14:10 from Moravské kovárny): every stop is on C or 4.
- Bus š1 (765051): School line š1 Škola Rošického – Škola Jarní (7:50, 8:40, back 15:00), school days: both stops are on 8.
- Bus š2 (765052): School line š2 Masarykovo náměstí – Škola Jungmannova (7:30, back 13:40), school days only.
- Trolleybus T (765111): Trolleybus T: four positioning trips a day (5:00 from the depot to Městské nádraží, 14:25 and 15:46 between Masarykovo náměstí horní and Městské nádraží, 21:35 back to the depot); every stop is on C, E or A.
- Trolleybus 112 (765112): Not running: a trolleybus line of the summer 2026 works (Hlavní nádraží – Demlova from 13 July 2026, while B did not reach Hlavní nádraží). Since 1 September 2026 B runs Hlavní nádraží – Demlova every 15 minutes on the same stops; the old version was never withdrawn from the export.

## Found in the data

- 765112 (Hlavní nádraží – Demlova, no line designation) has one version, from 13 Jul 2026, the day C was cut back to Demlova for the summer works. From 1 Sep 2026 B runs Hlavní nádraží – Demlova again every 15 minutes on the same stops (B 89.zip, 15 Sep), and 765112's departures 13:00, 14:00 and 15:00 are D's minute for minute. It is a works line whose version was never withdrawn: not running, not modelled (a plan correction for the coordinator).
- 765111 (T) and 765112 have no version from 14 Dec 2026; T's 1 Sep 2026 version is read.
- 765101, 765105 and 765110 each have two versions valid 14 Dec 2026 - 31 Dec 2027, filed the same day; 765101's are identical, the others differ by one minute at U Soudu or Kaufland in six trips. `config.jdf.prefer_inner` fixes the first.
- 24 pairs of twin trips (same stops, same minutes): a school-days-only trip next to an every-workday one (line 2 14:31-17:40, 4, 9, 12) or two vehicles leaving together (A 13:14 and 18:45 depot moves, line 2 evening). Each is one departure; the every-workday trip is kept.
- Hybrálec, Velký Beranov and Střítež are their own municipalities (the regional timetables write them so); every other stop is in Jihlava.
- Regional lines on this sheet (the Prague rules): none. No DPMJ vehicle runs a regional line (through or pooled is impossible), and the regional lines that share a stretch of 7 or more stops with a city line (603194, 842182, 764182, 764184, 764470) run 1-2 trips an hour on their way out of the city, not set into a city line's gaps.

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Vehicles: there is no vehicle source yet. Worth checking first: whether C and G swap at Horní Kosov, the 2 / 12 bus chains, and whether A turns at Hlavní nádraží in the same minute or stands 15 minutes (2 or 3 trolleybuses).
- Whether the owner's save already has Jihlava city lines: the built register has no Jihlava city sheet and the working folder holds no save line list for buses, so every line is treated as new.
- Stands, timed hubs; the page: 04_roster and 06_render were not run.

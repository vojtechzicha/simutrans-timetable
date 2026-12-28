# Method check, Žďársko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026 (`cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip`), Tue 15 Dec 2026. Every licence of `scope.json` was read from the version valid on the day; the trip counts equal `scope.json`. Every trip running on the 15th runs on all five days 14-18 Dec (checked by trip number per licence). Written by `authoring/write_method_check.py` from `data/derived/schedule.json` and the audit files.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 39 cards for 42 licences: 34 with Simutrans lines; 845009, 845102, 845103 and 845105 are on the cards of 4 and 1; 118 has a card but no line (every stop on other lines); 842101 and 844109 belong to the Velkomeziříčsko sheet; 845104 runs only in the morning. 39 Simutrans lines, 56 buses.
- 105 timed legs: all pass Step 4 in the window on the sheet.
- Coverage: 406 stops served 13:00-19:00, 376 on a line here, 30 not, each with its reason in `config.coverage_exceptions` (842101 and 844109 stops, three 110 stops, Radostín škola, Jimramov GAMA and Trhonice odbočka, the 138 Mitrov / Bukov run, Pořežín).
- branch_check: 158 (the 14:43 ends at Pořežín, explained under 158). path_check: 136 (the 17:02 by Petrovice) and 145 (the 16:47 by Petrovice and Řečice), both named on the cards. passing_check: EACH WAY on 110 and 119 (single runs, no repeating minute); ONE WAY on 118 (not modelled), 185 (Hřiště shuttles), 136 (Zubří shuttles), 139 (through trips to 119, 18:33 going home). Each is explained under its line.
- Every timed leg has a slot in its window (the every-240, 360 and 480 circuits have hand windows that hold all their legs).
- The longest stop list has 128 entries (MHD Žďár 4 + 9); the limit is 255.
- Owner check: 151 (every hour with the 17:00 empty, or every two hours). Every other choice is settled by a rule.

## Guard checks

- A real trip within 3 min of a slot on two legs (typed twice): none.
- Legs of one Simutrans line with different slot counts: none.
- Window slots with no real departure within 3 min: none.
- Read in each line's own model hour (lib.line_anchor, no hand anchor or window), 3 legs fail; each is explained under its line:
  - 136 136, from Žďár nad Sázavou, autobusové nádraží: window 13:10-15:10, slots 13:26(-) 14:26, real 13:16 14:26
  - 136 136, from Zubří: window 13:10-15:10, slots 13:56 14:56(-), real 13:56 15:06
  - 151 151, from Hamry nad Sázavou, Šlakhamry: window 15:30-17:30, slots 16:00 17:00(-), real 16:00
- Typed slots 13:00-19:00 with no real trip of the leg within 3 min (approximate; each is named on its card):
  - 136 136, from Žďár nad Sázavou, autobusové nádraží: 13:26, 18:26
  - 136 136, from Zubří: 14:56, 18:56
  - 117 117, from Žďár nad Sázavou, autobusové nádraží: 14:37, 17:37
  - 117 117, from Velké Meziříčí, autobusové nádraží: 17:32
  - 119 119, from Mirošov: 13:26, 17:26
  - 143 143 Lhotka, from Žďár nad Sázavou, autobusové nádraží: 17:43
  - 143 143 Lhotka, from Lhotka: 18:02
  - 143 143 Krásné, from Žďár nad Sázavou, autobusové nádraží: 18:43
  - 143 143 Krásné, from Krásné: 18:19
  - 150 150, from Svratka, autobusová stanice: 18:35
  - 151 151, from Žďár nad Sázavou, autobusové nádraží: 13:40, 18:40
  - 151 151, from Hamry nad Sázavou, Šlakhamry: 14:00, 17:00
  - 155 155, from Žďár nad Sázavou, autobusové nádraží: 18:41
  - 155 155, from Měřín, náměstí: 13:51
  - 157 157, from Žďár nad Sázavou, autobusové nádraží: 18:40
  - 157 157, from Přibyslav, Bechyňovo náměstí: 17:30
  - 157 157 Velká Losenice + 158, from Žďár nad Sázavou, autobusové nádraží: 17:40
  - 157 157 Velká Losenice + 158, from Velká Losenice: 18:05
  - 158 158, from Přibyslav, Bechyňovo náměstí: 14:21
  - 185 185 Přibyslav, from Žďár nad Sázavou, autobusové nádraží: 18:42
  - 185 185 Přibyslav, from Přibyslav, Hřiště: 14:15, 18:15
  - 185 185 Poděšín, from Žďár nad Sázavou, autobusové nádraží: 17:42
  - 185 185 Poděšín, from Poděšín: 18:05
  - 135 135, from Nové Město na Moravě, centrum: 13:05, 17:05
  - 135 135, from Polička, autobusová stanice: 15:43, 17:43, 18:43
  - 138 138, from Nové Město na Moravě, Dopravní terminál: 13:05
  - 138 138, from Strážek: 14:19
  - 139 139 Jiříkovice, from Nové Město na Moravě, centrum: 18:23
  - 139 139 Jiříkovice, from Nové Město na Moravě, Jiříkovice: 18:35
  - 140 140, from Nové Město na Moravě, centrum: 18:05
  - 140 140, from Svratka, autobusová stanice: 18:15
  - 142 142, from Sněžné, hotel Záložna: 18:23
  - 144 144, from Nové Město na Moravě, Dopravní terminál: 15:30, 17:30
  - 144 144, from Fryšava, u Peňázů: 16:02, 18:02
  - 845005 MHD Žďár 5, from Žďár nad Sázavou, autobusové nádraží: 18:13
  - 845101 MHD Nové Město 1 + 2 + 3 + 5, from Nové Město na Moravě, Dopravní terminál: 18:40
  - 845101 MHD Nové Město 1 + 2 + 3 + 5, from Nové Město na Moravě, Dopravní terminál: 18:55

## Stop names

No `terminus_alias`. Names merged by `stop_name_expansions` (one stop written two ways): the town lines of Žďár write "Autobusové nádraží", "Zámek", "Jihlavská, HETTICH", "Jihlavská, ZDAR", "Strojírenská, u Hajčmanů", "Strojírenská, ŽĎAS", "Bezručova, stadion", "Bezručova, u pily" where the regional lines write "aut.nádr.", "zámek" and the same names without the comma; 844109 writes "Měřín [ZR]" etc. (okres tag dropped). Kept apart: TOKOZ (town lines) and Tokoz, Tokoz I (regional lines), three names with no positions in the export; Polička, železniční stanice and autobusová stanice (135 arrives at one and leaves from the other). The Nové Město town lines write "Nové Město na Mor.,…" and get no town in front.

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min | Entries |
|---|---|---|---|---|---|---|
| 130 | 60 | 2 | 2 | 5.5 (from 13:40) | 53 | 34 |
| 130 Jihlavská | 480 | 2 | 0.75 | 5.5 (from 13:40) | 45 | 32 |
| 136 | 60 | 3 | 2 | 3.5 (from 13:00) | 38 | 24 |
| 110 | 120 | 2 | 1 | 4 (from 13:00) | 73 | 58 |
| 117 | 60 | 2 | 2 | 2 (from 13:00) | 51 | 40 |
| 119 | 120 | 1 | 1 | 3 (from 13:00) | 53 | 35 |
| 143 Lhotka | 120 | 1 | 1 | 3 (from 13:20) | 17 | 14 |
| 143 Krásné | 120 | 2 | 1 | 3 (from 13:20) | 59 | 41 |
| 150 | 60 | 2 | 2 | 2.5 (from 13:00) | 42 | 36 |
| 151 | 60 | 1 | 2 | 2.5 (from 13:50) | 18 | 20 |
| 154 + 156 | 480 | 1 | 0.75 | 1.5 (from 13:00) | 42 | 72 |
| 155 | 120 | 1 | 1 | 1.5 (from 14:00) | 50 | 41 |
| 156 | 480 | 1 | 0.5 | 2 (from 13:00) | 18 | 16 |
| 157 | 120 | 1 | 1 | 2.5 (from 13:00) | 37 | 28 |
| 157 Velká Losenice + 158 | 240 | 1 | 1 | 2.5 (from 13:00) | 39 | 47 |
| 158 | 120 | 2 | 1 | 2 (from 13:00) | 57 | 42 |
| 159 | 480 | 1 | 0.38 | 1.5 (from 13:00) | 18 | 19 |
| 180 | 120 | 2 | 1 | 2 (from 14:20) | 66 | 58 |
| 185 Přibyslav | 120 | 2 | 1 | 3 (from 13:00) | 63 | 38 |
| 185 Poděšín | 120 | 1 | 1 | 3 (from 13:00) | 23 | 20 |
| 200 | 60 | 3 | 2 | 2.5 (from 13:00) | 53 | 34 |
| 135 | 60 | 3 | 2 | 3 (from 13:00) | 71 | 56 |
| 138 | 120 | 1 | 1 | 1.5 (from 13:10) | 36 | 24 |
| 139 Jiříkovice | 120 | 1 | 1 | 2.5 (from 13:30) | 10 | 5 |
| 139 Bobrová | 480 | 1 | 0.25 | 2.5 (from 13:30) | 26 | 18 |
| 140 | 60 | 2 | 2 | 2 (from 13:00) | 40 | 47 |
| 142 | 240 | 1 | 1 | 1.5 (from 13:40) | 20 | 24 |
| 144 | 60 | 1 | 2 | 2 (from 13:00) | 27 | 26 |
| 145 | 480 | 2 | 0.5 | 2 (from 14:10) | 67 | 52 |
| MHD Žďár 2 | 60 | 1 | 2 | 2 (from 13:00) | 18 | 23 |
| MHD Žďár 4 + 9 | 480 | 1 | 1 | 1 (from 13:00) | 27 | 128 |
| MHD Žďár 5 | 60 | 1 | 1 | 1 (from 13:00) | 34 | 19 |
| MHD Žďár 8 | 60 | 1 | 1 | 1 (from 13:00) | 30 | 16 |
| MHD Žďár 3 | 480 | 1 | 0.5 | 1 (from 13:00) | 37 | 92 |
| MHD Žďár 7 | 480 | 1 | 0.25 | 1 (from 13:00) | 10 | 16 |
| MHD Žďár 1 + 6 | 480 | 1 | 0.38 | 1 (from 13:00) | 32 | 41 |
| MHD Žďár 6 | 480 | 1 | 0.5 | 1.5 (from 13:00) | 32 | 84 |
| MHD Nové Město 1 + 2 + 3 + 5 | 360 | 1 | 2.33 | 1 (from 13:10) | 22 | 125 |
| 843168 | 480 | 1 | 0.25 | 0.5 (from 13:00) | 130 | 28 |

## Buses that change line

Every terminus was read: Navaznosti.txt "M" rows of every licence (also those of other sheets that name a line here), arrivals of one line followed by departures of another, the national list `cr-plan/data/derived/interline.txt`, and stops where one line only arrives and another only leaves. ZDAR writes "(bez přestupu)" on a through bus; plain "navazuje" rows are connections. No vehicle source exists for the sheet yet (no plates).

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 845004 → 845009 | Žďár, bus station | M rows bez přestupu: 4 at 4:55, 12:50, 20:50 → 9 at 5:23, 13:23, 21:23 (every 480). | Yes: MHD Žďár 4 + 9, every 480, 1 bus. |
| 154 → 156 → 154 | Nové Veselí | M rows: 154 13:00 → 156 13:34 (bez přestupu), 156 13:44 → 154 13:55 (přes Sázavu). | Yes: 154 + 156, every 480 with the rings, 1 bus. |
| 157 → 158 | Velká Losenice | M row 157 15:40 → 158 16:03 (přes Vepřovou); 158 3 → 157 6 morning. | Yes: 157 Velká Losenice + 158, every 240, 1 bus. |
| 845001 → 845006 | TOKOZ | 1 arrives 14:49, 6 leaves 14:50; 1 only arrives and 6 only leaves there in the afternoon. No M row. | Yes: MHD Žďár 1 + 6, every 480, 1 bus. |
| MHD Nové Město 1, 2, 3, 5 | Dopravní terminál | The trips chain end to end 12:40-18:10 (waits 0-9 min, 16:10-17:00 idle): one bus. | Yes: one line every 360, 1 bus. |
| 139 → 119 | Dolní Bobrová | M rows bez přestupu: 139 13:45 → 119 14:12 (to Žďár), 139 16:05 → 119 16:35 (to Moravec). Different ends, no way back. | No: once each; sentences on 139 and 119. |
| 119 → 118 | Radešínská Svratka | M row bez přestupu: 119 15:42 → 118 16:11 (to Nové Město). Once. | No: sentence on 119 and 118 (118 has no line). |
| 118 → 110 | Ostrov nad Oslavou | 118 arrives 14:12, 110 leaves 14:16 to Žďár; only arrival / only departure. No M row; once. | No: sentence on 110 and 118. |
| 200 ⇄ 130 | Žďár, bus station | M rows bez přestupu: 200 14:09 → 130 15:02 (afternoon, once); 200 4:35 → 130 5:10, 130 6:05 → 200 6:58 (mornings). | No: once in the afternoon; sentence on 130 and 200. |
| 136 → 130 | Nové Město, centrum | M row bez přestupu 136 7:03 → 130 7:18 (morning). | No. |
| 142 → 140, 143 → 142 | Sněžné | M rows bez přestupu, mornings (6:57 / 7:00, 6:12 / 6:15). | No. |
| 140 ⇄ 143 (trips 151-156 / 101-114), 841126 → 119 (101-105), 180 ⇄ 185 (103-110) | Sněžné, Moravec, Poděšín | M rows bez přestupu on trips that do not run on 15 Dec. | No. |
| 180 ⇄ 185 | Poděšín | M rows 180 22:32 → 185 23:00 and 185 20:38 → 180 20:50 (evening). | No. |
| 141 (Svitavsko) ⇄ 150 | Svratka | 141 arrives 13:33, 15:33, 17:33, 150 leaves 2 min later; 150 arrives :23, 141 leaves 12:29, 14:27, 16:29. M rows "navazuje" (connections), 150 turns in 12 min alone, 140 turns there too. | No: a pair without evidence stays apart. |
| 150 / 180 / 603160 (Havlíčkobrodsko) → 200 | Žďár, bus station | interline.txt: they arrive :17, 200 leaves :28; 200 arrives :32, they leave :42. Several lines fit each round, no M row. | No. |
| 135 → 841129 (Velkomeziříčsko) | Jimramov | 135 15:43 from Polička ends 16:15, 841129 leaves 16:17 (M row "navazuje"); 841129 arrived 15:42 itself; 135 buses start at Jimramov next morning. | No. |
| 845008 → 845005 → 845004 | Žďár, bus station | 8 arrives :10, 5 leaves :13; 5 arrives :47, 4 leaves :50, all day. No M row; each line runs alone with one bus; a swap saves nothing. | No. |
| 844109 → 761100, 761100 → 844109 / 841109 | Měřín | M rows "navazuje" (connections) of the Jihlava - Brno line. | No (844109 is on Velkomeziříčsko). |

## Line by line

### 130 Bystřice nad Pernštejnem-Nové Město na Moravě-Žďár nad Sázavou

Read at Žďár, AN and Bystřice, AN, 5:00-23:00. Two roads: by Strojírenská and Žižkova (50-53 min) and by Jihlavská ZDAR (45 min). By Strojírenská both ends run :05 every hour from 8:05 to 18:05 (Žďár 13:02, 14:02, 15:02 three minutes early): every 60, 2 buses. By Jihlavská the trips are Žďár 5:40, 6:40, 7:40, 13:40, 14:40, 15:40 and Bystřice 4:35, 6:35, 7:35, 12:35, 14:35, 15:35 (5:35 too): three hourly runs repeating every 480, typed so (Step 8: the interval the trips have), exact, 2 buses. Hourly at :40 would type 16:40 and 17:40 with no bus. Shorts 13:52, 14:30 Žďár - Nové Město, 13:58 back, the 16:35 Bystřice - Nové Město and the 20:35 / 22:20 by Slavkovice are off the pattern; their stops are on 130 or 136. Navaznosti M "bez přestupu": 200 14:09 Jihlava -> 130 15:02 (once in the afternoon), 200 4:35 -> 130 5:10 and 130 6:05 -> 200 6:58 (mornings), 136 7:03 -> 130 7:18 (morning): single runs, a sentence on the card. "navazuje" rows to 127 at Bystřice (Velkomeziříčsko) are connections.

- **130**, every 60, 2 buses, window 13:50-15:50, 34 entries
  - Žďár nad Sázavou, autobusové nádraží → Bystřice nad Pernštejnem, autobusové nádraží: passes (2 slots, 2 real, 0 empty); slots 14:05 15:05, real 14:02 15:02; exact / within 3 / all 10 / 13 / 14; 53 min; typed 4
  - Bystřice nad Pernštejnem, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (2 slots, 2 real, 0 empty); slots 14:05 15:05, real 14:05 15:05; exact / within 3 / all 14 / 14 / 14; 50 min; typed 4
- **130 Jihlavská**, every 480, 2 buses, window 13:50-15:50, 32 entries
  - Žďár nad Sázavou, autobusové nádraží → Bystřice nad Pernštejnem, autobusové nádraží: passes (2 slots, 2 real, 0 empty); slots 14:40 15:40, real 14:40 15:40; exact / within 3 / all 6 / 6 / 8; 45 min; typed 279 339 399
  - Bystřice nad Pernštejnem, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (2 slots, 2 real, 0 empty); slots 14:35 15:35, real 14:35 15:35; exact / within 3 / all 6 / 6 / 7; 45 min; typed 214 334 394

### 136 Žďár nad Sázavou-Nové Město na Moravě,Slavkovice-Nové Město na Moravě-Zubří

Read at Žďár, AN, Nové Město, Dopravní terminál and Zubří. Žďár :26 every hour 7:26-17:26 (13:16 and the 14:18 from Strojírenská ŽĎAS earlier), towards Žďár from the terminal :02 (13:02, 16:02, 17:02, 18:02; from Zubří 13:56 and 15:06). Out by Petrovice, back by the hospital (13:02 and 17:02 by Petrovice: path check, named on the card). Zubří has no other line; Žďár trips go on to Zubří at 12:26, 13:16, 14:18, 15:26, 17:26 and come back as Zubří - Nové Město shuttles or to Žďár. A shuttle line Dopravní terminál - Zubří would type the same trips again, so the line runs on to Zubří every time and is timed back at the terminal (knot :02); the bus waits at Zubří, 3 buses (2 if it turned at the terminal). Anchor 16:00 by hand: 13:00-15:00 is the busiest only by the Zubří and Petrovice, LOU shuttles (v4 rule "Model hour set by hand"); in 15:30-17:30 both legs are exact. In the auto window 13:10-15:10 the 13:26 and 14:56 slots are 10 minutes off (approximate, on the card).

- **136**, every 60, 3 buses, window 15:30-17:30, 24 entries
  - Žďár nad Sázavou, autobusové nádraží → Zubří: passes (2 slots, 2 real, 0 empty); slots 16:26 17:26, real 16:26 17:26; exact / within 3 / all 10 / 11 / 12; 38 min; typed 25
  - Zubří → Žďár nad Sázavou, autobusové nádraží: passes (2 slots, 2 real, 0 empty); slots 15:56 16:56, real 15:56 16:56; exact / within 3 / all 11 / 11 / 12; 38 min; typed 55

### 110 Žďár nad Sázavou-Bohdalec-Bobrová-Moravec-Křižanov-Velká Bíteš-Brno

Read at Žďár, Bohdalec, Moravec, Křižanov and Velká Bíteš. Velká Bíteš -> Žďár every 120 at :10 (6:05, 8:10 ... 20:10), Žďár -> Velká Bíteš every 120 at :38 (6:33 ... 18:38): every 120, 2 buses, exact. Odd hours from Žďár: 15:38 to Křižanov and 17:38 to Moravec; read at Křižanov out 4 (14:38, 15:38, 16:38, 18:38), back 3 (the :10 trips), at Moravec out 5, back 3; the 4:21 Křižanov and 5:38 Moravec start there: buses going home (no plates). The 13:18 / 13:51 Dolní Bobrová and 13:58 / 14:16 Hodíškov rounds are one bus between 13:00 and 14:30 (passing check EACH WAY at Žďár: 4 out, 4 back, no repeating minute: not a branch). The 14:16 Ostrov -> Žďár follows the 118 that ends at Ostrov 14:12 (4 min, Ostrov only arrival / only departure, no M row, once): a sentence. Brno trip once each way (5:43, 14:30); its Brno and Přibyslavice stops are on other sheets (coverage exceptions), Ostrov nad Oslavou, hájenka only on 110 trips off the pattern (exception).

- **110**, every 120, 2 buses, window 13:50-15:50, 58 entries
  - Žďár nad Sázavou, autobusové nádraží → Velká Bíteš, náměstí: passes (1 slots, 1 real, 0 empty); slots 14:38, real 14:38; exact / within 3 / all 6 / 6 / 8; 72 min; typed 97
  - Velká Bíteš, náměstí → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 2 real, 0 empty); slots 14:10, real 14:10 15:10; exact / within 3 / all 7 / 7 / 9; 73 min; typed 69

### 117 Žďár nad Sázavou-Ostrov nad Oslavou-Radostín nad Oslavou-Bory-Velké Meziříčí

Read at Žďár, Ostrov nad Oslavou, Radostín and Velké Meziříčí. Velké Meziříčí :32 every hour 13:32-18:32 except 17:32; Žďár :37 (13:37, 15:37, 16:37, 18:37) with 12:32 and 14:32 by Radostín nad Oslavou, škola (5 min early). Every 60, exact 8 of 9 / 10 of 11 within 3 min, 2 buses; 14:37 (real 14:32) and 17:37 / 17:32 named on the card. The škola stop is on the 12:32 / 14:32 only (a second Simutrans line every 120 would cost a bus for one stop); 841104 of Velkomeziříčsko serves it all afternoon (coverage exception). Velké Meziříčí is on the Velkomeziříčsko sheet; 117 stays here by its licence. M row 117 20:37 -> 841101 at Velké Meziříčí: a connection.

- **117**, every 60, 2 buses, window 15:30-17:30, 40 entries
  - Žďár nad Sázavou, autobusové nádraží → Velké Meziříčí, autobusové nádraží: passes (2 slots, 2 real, 0 empty); slots 15:37 16:37, real 15:37 16:37; exact / within 3 / all 8 / 8 / 9; 50 min; typed 36
  - Velké Meziříčí, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (2 slots, 2 real, 0 empty); slots 15:32 16:32, real 15:32 16:32; exact / within 3 / all 10 / 10 / 11; 51 min; typed 31

### 119 Žďár nad Sázavou-Jámy-Radešínská Svratka-Mirošov-Moravec

Read at Žďár, Jámy, Radešínská Svratka, Dolní Bobrová and Mirošov. Žďár :42 in even hours all day (10:42, 12:42, 14:42, 16:42, 18:42; Mirošov or Dolní Bobrová), Mirošov 11:26 (to Dolní Bobrová), 15:26, 17:36 (6:32, 4:32 mornings). Every 120 with Mirošov :26 passes Step 4 (window 13:30-15:30); every 240 with Mirošov 15:26 and 17:36 would be exact at 17:36 but its 13:36 slot is empty in the window, so it fails: every 120, 17:36 ten minutes off, 13:26 empty (on the card). 1 bus. Single runs 13:22 Jámy / 13:40, 14:02 Dolní Bobrová, 15:42 Radešínská Svratka, 13:32 Dolní Bobrová by Olešinky, 14:12 Dolní Bobrová: passing check EACH WAY at Žďár (3 / 3), no repeating minute, three different ends: not a branch. M rows "bez přestupu": 139 13:45 -> 119 14:12 and 139 16:05 -> 119 16:35 (Dolní Bobrová), 119 15:42 -> 118 16:11 (Radešínská Svratka): each once a day with different continuations, no return; a sentence on the cards. 841126 101/103/105 -> 119 at Moravec do not run on 15 Dec.

- **119**, every 120, 1 bus, window 13:30-15:30, 35 entries
  - Žďár nad Sázavou, autobusové nádraží → Mirošov: passes (1 slots, 2 real, 0 empty); slots 14:42, real 14:02 14:42; exact / within 3 / all 5 / 5 / 9; 43 min; typed 101
  - Mirošov → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 15:26, real 15:26; exact / within 3 / all 1 / 1 / 4; 53 min; typed 25

### 143 Žďár nad Sázavou-Tři Studně-Fryšava-Sněžné-Spělkov

Read at Žďár, Vysoké, Lhotka, Fryšava, Sněžné and Krásné. Lhotka: Žďár 11:43, 13:43, 15:43 (p. Počítky) and 14:58, Lhotka 12:02, 14:02, 16:02 and 15:17: every 120 exact (Žďár odd :43, Lhotka even :02), 1 bus; the 14:58 / 15:17 round is an extra (balanced, 1 each way). Krásné: Žďár 12:43, 14:43, 16:43, Krásné 14:19, 16:19: every 120 exact, 2 buses (59 min each way). The two interleave to one bus an hour at :43. Spělkov - Sněžné, Daňkovice and Kadov shuttles are mornings and evenings. M rows 143 5 -> 142 3 (morning, bez přestupu) and 140 / 143 1xx trips (not on 15 Dec).

- **143 Lhotka**, every 120, 1 bus, window 15:30-17:30, 14 entries
  - Žďár nad Sázavou, autobusové nádraží → Lhotka: passes (1 slots, 1 real, 0 empty); slots 15:43, real 15:43; exact / within 3 / all 3 / 3 / 6; 17 min; typed 42
  - Lhotka → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 16:02, real 16:02; exact / within 3 / all 3 / 3 / 7; 16 min; typed 61
- **143 Krásné**, every 120, 2 buses, window 15:30-17:30, 41 entries
  - Žďár nad Sázavou, autobusové nádraží → Krásné: passes (1 slots, 1 real, 0 empty); slots 16:43, real 16:43; exact / within 3 / all 3 / 3 / 3; 59 min; typed 102
  - Krásné → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 16:19, real 16:19; exact / within 3 / all 2 / 3 / 4; 59 min; typed 78

### 150 Žďár nad Sázavou-Herálec-Svratka

Read at Žďár, Herálec and Svratka. Žďár :42 every hour 11:42-18:42, Svratka :35 12:35-17:35: every 60, exact, 2 buses. 14:12 from Žďár is an extra out (1 trip). At Svratka 141 (Polička, Svitavsko) arrives 13:33, 15:33, 17:33 and 150 leaves 2 minutes later; 150 arrives :23 and 141 leaves 12:29, 14:27, 16:29. The M rows are "navazuje ... do Žďáru / do Poličky" without "bez přestupu" (connections), 150 turns at Svratka in 12 minutes on its own, and 140 (:45 / :15) turns there too: no evidence of a pair; apart. Interline 150 / 200 at Žďár (arrive :17, 200 leaves :28): one of several lines at the hub (180 and 603160 fit the same), no M row: apart.

- **150**, every 60, 2 buses, window 15:30-17:30, 36 entries
  - Žďár nad Sázavou, autobusové nádraží → Svratka, autobusová stanice: passes (2 slots, 2 real, 0 empty); slots 15:42 16:42, real 15:42 16:42; exact / within 3 / all 10 / 10 / 14; 41 min; typed 41
  - Svratka, autobusová stanice → Žďár nad Sázavou, autobusové nádraží: passes (2 slots, 2 real, 0 empty); slots 15:35 16:35, real 15:35 16:35; exact / within 3 / all 9 / 9 / 13; 42 min; typed 34

### 151 Žďár nad Sázavou-Hamry nad Sázavou-Hamry nad Sázavou,Šlakhamry

Read at Žďár and Šlakhamry. One bus every hour 12:40-16:58: Žďár 12:40, 13:55, 14:40, 15:40, 16:40; Šlakhamry 13:00, 14:15, 15:00, 16:00; the 16:40 bus stays at Šlakhamry; 17:40 / 18:00 and the evening are another bus. Afternoon counts 5 out / 5 back: the inbound rate is hourly. In the auto model hour (15:30-17:30) the 17:00 slot is empty, so every 60 fails there, and every 120 (Žďár odd :40, Šlakhamry even :00) passes but leaves 3 each way at :40 / :00 off the pattern (passing check EACH WAY), which is the same hourly bus. Every 60 with anchor 15:00 (13:00-17:00 equally busy) is exact in its window; the 17:00 slot is named on the card and the every-120 option is the owner check.

- **151**, every 60, 1 bus, window 14:30-16:30, 20 entries
  - Žďár nad Sázavou, autobusové nádraží → Hamry nad Sázavou, Šlakhamry: passes (2 slots, 2 real, 0 empty); slots 14:40 15:40, real 14:40 15:40; exact / within 3 / all 9 / 9 / 13; 18 min; typed 39
  - Hamry nad Sázavou, Šlakhamry → Žďár nad Sázavou, autobusové nádraží: passes (2 slots, 2 real, 0 empty); slots 15:00 16:00, real 15:00 16:00; exact / within 3 / all 10 / 10 / 13; 18 min; typed 59

### 154 Žďár nad Sázavou-Sázava-Matějov-Nové Veselí-Žďár nad Sázavou

Read at Žďár, Sázava, Matějov and Nové Veselí. A ring in both directions: Žďár 6:22 and 14:50 through Sázava first, 10:42 and 18:20 through Nové Veselí first, 13:00 to Nové Veselí, 16:20 to Rosička, 4:57 from Rosička. M rows "bez přestupu": 154 13:00 -> 156 13:34 to Kotlasy, and 156 13:44 -> 154 13:55 back through Sázava: the 13:00 bus goes round Kotlasy. One bus runs 13:00-15:32 and the rings: one Simutrans line every 480 with all six legs typed at their real minutes, exact, 1 bus. 16:20 to Rosička: Rosička 4:57 is the morning start: a bus going home. Rosička, Česká Mez, Matějov and Nové Veselí, rozcestí Újezd have no other line on this sheet.

- **154 + 156**, every 480, 1 bus, window 12:30-19:00, 72 entries
  - Žďár nad Sázavou, autobusové nádraží → Nové Veselí: passes (1 slots, 1 real, 0 empty); slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 1; 32 min; typed 239
  - Nové Veselí → Kotlasy: passes (1 slots, 1 real, 0 empty); slots 13:34, real 13:34; exact / within 3 / all 1 / 1 / 1; 9 min; typed 273
  - Kotlasy → Nové Veselí: passes (1 slots, 1 real, 0 empty); slots 13:44, real 13:44; exact / within 3 / all 1 / 1 / 1; 10 min; typed 283
  - Nové Veselí → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 13:55, real 13:55; exact / within 3 / all 1 / 1 / 1; 27 min; typed 294
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 2; 42 min; typed 349
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 18:20, real 18:20; exact / within 3 / all 1 / 1 / 2; 36 min; typed 79

### 155 Žďár nad Sázavou-Nové Veselí-Bohdalov-Pavlov-Měřín

Read at Žďár, Nové Veselí, Bohdalov, Pavlov and Měřín. Žďár 11:41, 14:41, 16:41, 18:54 to Měřín and 15:41 to Pavlov, Měřín 12:31, 15:51, 17:51. Out more than back; Pavlov 5:41 and Měřín 4:25 start the morning: 15:41 and 18:54 go home. At the inbound rate: every 120, Žďár :41 even, Měřín :51 odd, exact 4, 1 bus. Two roads between Nové Veselí and Pokojov (by Bohdalov, by Březí nad Oslavou): out by Březí (16:41), back by Bohdalov (15:51), both stop sets on the line; 14:41 goes by Bohdalov (card). M rows inside 155 are waits for other lines (m), none through.

- **155**, every 120, 1 bus, window 15:30-17:30, 41 entries
  - Žďár nad Sázavou, autobusové nádraží → Měřín, náměstí: passes (1 slots, 1 real, 0 empty); slots 16:41, real 16:41; exact / within 3 / all 2 / 2 / 7; 50 min; typed 100
  - Měřín, náměstí → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 15:51, real 15:51; exact / within 3 / all 2 / 2 / 4; 47 min; typed 50

### 156 Žďár nad Sázavou-Nové Veselí-Kotlasy

Read at Žďár and Kotlasy. Žďár 12:40, 14:50, 17:40; Kotlasy 13:01, 15:11 (and 4:53, 6:43, 10:01 mornings). 17:40 goes home (Kotlasy morning starts). Every 120 passes Step 4 at 14:50 / 15:11 but types 12:50 / 13:11 and 16:50 / 17:11; every 480 with both real pairs (12:40, 14:50 / 13:01, 15:11) is exact on 4 trips, the most exact passing fit (Step 4 rule 3): every 480, 1 bus. The 13:34 / 13:44 Nové Veselí - Kotlasy runs are the 154 bus (M rows), on the 154 + 156 line.

- **156**, every 480, 1 bus, window 13:30-15:30, 16 entries
  - Žďár nad Sázavou, autobusové nádraží → Kotlasy: passes (1 slots, 1 real, 0 empty); slots 14:50, real 14:50; exact / within 3 / all 2 / 2 / 5; 17 min; typed 219 349
  - Kotlasy → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 15:11, real 15:11; exact / within 3 / all 2 / 2 / 4; 18 min; typed 240 370

### 157 Žďár nad Sázavou-Sázava-Velká Losenice-Přibyslav

Read at Žďár, Sázava, Velká Losenice and Přibyslav. To Přibyslav: Žďár 14:15 (fast road), 14:40, 16:40, 17:40, 19:40; Přibyslav 12:40, 13:30, 15:30, 17:25, 19:25. Every 120 Žďár :40 even, Přibyslav :30 odd, 1 bus. Velká Losenice runs: Žďár 13:40 and 15:40; back 14:05 (157) and, by the M row "přes Vepřovou", the 15:40 runs on at Velká Losenice 16:03 as 158 back by Vepřová: one bus, one Simutrans line every 240 with the four trips at their real minutes (the through bus modelled), exact; its repeats 17:40 and 19:40 stand for the real 17:40 / 19:40 to Přibyslav (card), no second typing (the every-120 line has no slot there). 158 3 -> 157 6 (morning, přes Sázavu): not in the afternoon.

- **157**, every 120, 1 bus, window 14:00-16:00, 28 entries
  - Žďár nad Sázavou, autobusové nádraží → Přibyslav, Bechyňovo náměstí: passes (1 slots, 2 real, 0 empty); slots 14:40, real 14:15 14:40; exact / within 3 / all 2 / 2 / 9; 37 min; typed 99
  - Přibyslav, Bechyňovo náměstí → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 15:30, real 15:30; exact / within 3 / all 2 / 2 / 9; 36 min; typed 29
- **157 Velká Losenice + 158**, every 240, 1 bus, window 13:30-16:30, 47 entries
  - Žďár nad Sázavou, autobusové nádraží → Velká Losenice: passes (1 slots, 1 real, 0 empty); slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 1; 22 min; typed 39
  - Velká Losenice → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 2; 24 min; typed 64
  - Žďár nad Sázavou, autobusové nádraží → Velká Losenice: passes (1 slots, 1 real, 0 empty); slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 2; 22 min; typed 159
  - Velká Losenice → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 2 real, 0 empty); slots 16:03, real 13:46 16:03; exact / within 3 / all 1 / 1 / 2; 39 min; typed 182

### 158 Žďár nad Sázavou-Polnička-Vepřová-Velká Losenice-Přibyslav

Read at Žďár, Polnička, Vepřová, Velká Losenice and Přibyslav. Žďár :43 in even hours (8:43 ... 18:43: Přibyslav, Velká Losenice or Pořežín) and 13:43 by the short road; Přibyslav 9:21, 12:21, 14:36, 16:21, 18:21, 20:28; Velká Losenice 13:46 (by Stržanov) and 16:03 (the 157 bus). Every 120 at Žďár :43 even (read at Velká Losenice, škola, all three ends counted), Přibyslav :21 even, 2 buses. branch_check flags the 14:43 ending at Pořežín (one trip; a hamlet of Velká Losenice; coverage exception). 14:36 is 15 min after its slot.

- **158**, every 120, 2 buses, window 15:30-17:30, 42 entries
  - Žďár nad Sázavou, autobusové nádraží → Přibyslav, Bechyňovo náměstí: passes (1 slots, 1 real, 0 empty); slots 16:43, real 16:43; exact / within 3 / all 6 / 6 / 9; 56 min; typed 102
  - Přibyslav, Bechyňovo náměstí → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 16:21, real 16:21; exact / within 3 / all 3 / 3 / 7; 57 min; typed 80

### 159 Žďár nad Sázavou-Polnička-Škrdlovice-Světnov

Read at Žďár, Polnička, Škrdlovice and Světnov. Shift trips: 13:28 and 21:28 Žďár - Polnička (480 apart), 14:05 Polnička - Škrdlovice - Světnov, 14:17 Světnov - Žďár, 22:08 Polnička - Žďár; mornings 6:45 / 7:04. One bus round every 480, exact; Škrdlovice and Karlov have no other line in the afternoon (coach 843168 passes Škrdlovice).

- **159**, every 480, 1 bus, window 13:20-15:20, 19 entries
  - Žďár nad Sázavou, autobusové nádraží → Polnička, Obecní úřad: passes (1 slots, 1 real, 0 empty); slots 13:28, real 13:28; exact / within 3 / all 2 / 2 / 2; 15 min; typed 267
  - Polnička, Obecní úřad → Světnov, u mostu: passes (1 slots, 1 real, 0 empty); slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 1; 11 min; typed 304
  - Světnov, u mostu → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 14:17, real 14:17; exact / within 3 / all 1 / 1 / 2; 18 min; typed 316

### 180 Žďár nad Sázavou-Nížkov-Polná-Jihlava

Read at Žďár, Sázava, Nížkov, Polná and Jihlava. Žďár :42 5:42-17:42 in odd hours all day plus 6:32, 14:42 and 18:42 (Polná); Jihlava :11 in odd hours 5:11-19:11 plus 12:11 and 16:11. 842182 (Jihlavsko, Bosch road beyond Polná) runs Žďár 12:27, 16:32 and Jihlava 14:05, 18:08 in the gaps. In the model hour (15:30-17:30) every 60 has an empty 16:42; every 120 in odd hours passes and is exact on 15 trips: every 120, 2 buses; 14:42, 12:11, 16:11 off the pattern. 842182 stays on Jihlavsko (licence; another road; no through bus). M rows with 185 at Poděšín are in the evening (20:49 / 20:50, 22:57 / 23:00) or not on 15 Dec.

- **180**, every 120, 2 buses, window 15:30-17:30, 58 entries
  - Žďár nad Sázavou, autobusové nádraží → Jihlava, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 15:42, real 15:42; exact / within 3 / all 7 / 7 / 9; 65 min; typed 41
  - Jihlava, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 2 real, 0 empty); slots 17:11, real 16:11 17:11; exact / within 3 / all 8 / 8 / 10; 66 min; typed 10

### 185 Žďár nad Sázavou-Nové Veselí-Nížkov-Přibyslav-Hřiště

Read at Žďár, Nové Veselí, Poděšín, Nížkov, Přibyslav and Hřiště. Žďár :42 every hour from 13:42: odd hours to Poděšín (13:42, 15:42, 18:42), even to Přibyslav (12:27, 14:42 on to Hřiště, 16:42). Back: Poděšín 14:05, 16:05, 19:03; Přibyslav 12:25, 14:40, 16:25. Two Simutrans lines every 120 interleaved at Žďár (Ex4): Poděšín exact, 1 bus; Přibyslav to Hřiště, timed back at Přibyslav :25 (knot, the bus waits at Hřiště; the real one waits at Přibyslav), 14:40 fifteen minutes off, 1 bus. Hřiště has no other line on this sheet. Shuttles Přibyslav - Hřiště 13:40 / 13:50 and 15:40 off the pattern (passing check ONE WAY at Přibyslav, explained).

- **185 Přibyslav**, every 120, 2 buses, window 15:30-17:30, 38 entries
  - Žďár nad Sázavou, autobusové nádraží → Přibyslav, Hřiště: passes (1 slots, 1 real, 0 empty); slots 16:42, real 16:42; exact / within 3 / all 2 / 2 / 5; 58 min; typed 101
  - Přibyslav, Hřiště → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 16:15, real 16:15; exact / within 3 / all 2 / 2 / 5; 63 min; typed 74
- **185 Poděšín**, every 120, 1 bus, window 15:30-17:30, 20 entries
  - Žďár nad Sázavou, autobusové nádraží → Poděšín: passes (1 slots, 1 real, 0 empty); slots 15:42, real 15:42; exact / within 3 / all 2 / 2 / 4; 21 min; typed 41
  - Poděšín → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 16:05, real 16:05; exact / within 3 / all 2 / 2 / 4; 23 min; typed 64

### 200 Žďár nad Sázavou-Bohdalov-Jamné-Jihlava

Read at Žďár, Nové Veselí, Bohdalov, Jamné and Jihlava. Žďár :28 every hour 5:28-18:28, Jihlava :39 5:39-18:39 (9:28 / 9:39 and 11:28 / 11:39 missing): every 60, exact 13 of 14 and 14 of 15, 3 buses. 14:09 from Jihlava is an extra that runs on at Žďár as 130 15:02 (M row "bez přestupu", once). Interline at Žďár with 150, 180 and 603160 (arrive :17, 200 leaves :28; 200 arrives :32, they leave :42): several lines fit equally, no M row: apart.

- **200**, every 60, 3 buses, window 15:30-17:30, 34 entries
  - Žďár nad Sázavou, autobusové nádraží → Jihlava, autobusové nádraží: passes (2 slots, 2 real, 0 empty); slots 16:28 17:28, real 16:28 17:28; exact / within 3 / all 13 / 13 / 14; 52 min; typed 27
  - Jihlava, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (2 slots, 2 real, 0 empty); slots 15:39 16:39, real 15:39 16:39; exact / within 3 / all 14 / 14 / 15; 53 min; typed 38

### 135 Nové Město na Moravě-Jimramov-Polička

Read at Nové Město, centrum, Věcov, Jimramov and Polička. Nové Město :05 (12:05, 14:05, 15:05, 16:05, 18:03; 15:05 and 18:03 by Trhonice), Polička AS :43 (12:43, 13:43, 14:43, 16:43; 15:43, 17:43, 18:55 only to Jimramov, where 3 buses sleep and start at 3:52, 4:23, 5:20). Every 60 passes Step 4 in 13:10-15:10 and hits more real trips exactly over the day than every 120 (Step 4 rule 3): 3 buses. Empty slots 13:05, 17:05 and 18:43; the 15:43 / 17:43 run on to Nové Město here (card). Polička: buses arrive at the railway station and leave from the bus station, two stops, both on the stop list, no alias. Jimramov: 135 meets 841129, 841133 and 142 (M rows "navazuje", connections); after 15:43 the 135 buses end there and 841129 leaves 2 min later, but 841129 turns there on its own (arrives 15:42) and the 135 buses start there next morning: no pair.

- **135**, every 60, 3 buses, window 13:10-15:10, 56 entries
  - Nové Město na Moravě, centrum → Polička, železniční stanice: passes (2 slots, 2 real, 0 empty); slots 14:05 15:05, real 14:05 15:05; exact / within 3 / all 7 / 8 / 9; 71 min; typed 4
  - Polička, autobusová stanice → Nové Město na Moravě, centrum: passes (2 slots, 2 real, 0 empty); slots 13:43 14:43, real 13:43 14:43; exact / within 3 / all 7 / 7 / 7; 70 min; typed 42

### 138 Nové Město na Moravě-Křídla-Dolní Rožínka-Strážek

Read at Nové Město, Dopravní terminál, Křídla, Dolní Rožínka and Strážek. Nové Město 9:05, 13:35, 15:05, 17:05, 19:05; Strážek 10:17, 14:13 (by Mitrov and Bukov), 16:19, 18:19. Every 120 Nové Město :05 odd, Strážek :19 even, 1 bus, exact 4 in the afternoon. Mitrov, Bukov and Dolní Rožínka, dílny are on 841126 (Velkomeziříčsko) all afternoon (coverage exception). M rows with 841126 at Dolní Rožínka are connections.

- **138**, every 120, 1 bus, window 15:30-17:30, 24 entries
  - Nové Město na Moravě, Dopravní terminál → Strážek: passes (1 slots, 1 real, 0 empty); slots 17:05, real 17:05; exact / within 3 / all 4 / 4 / 6; 34 min; typed 4
  - Strážek → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 16:19, real 16:19; exact / within 3 / all 2 / 3 / 5; 36 min; typed 78

### 139 Nové Město na Moravě,Jiříkovice-Nové Město na Moravě-Dlouhé-Bobrová-Bobrůvka

Read at Nové Město, Jiříkovice, Dlouhé and Dolní Bobrová. Jiříkovice shuttle: 10:01, 14:23, 16:23 out, 14:35, 16:35 back: every 120 exact, 1 bus. Dolní Bobrová: 13:45, 14:55, 16:05 out, 12:35, 15:20 back; 13:45 and 16:05 run on as 119 (M rows bez přestupu, different ends, once each), so the branch's own round is 14:55 / 15:20: every 480, exact, 1 bus (window 14:30-16:30). 18:33 to Bobrůvka: Bobrůvka 4:33 starts the morning: going home. Račice, Dlouhé and Radňovice, na návsi have no other line on this sheet.

- **139 Jiříkovice**, every 120, 1 bus, window 15:30-17:30, 5 entries
  - Nové Město na Moravě, centrum → Nové Město na Moravě, Jiříkovice: passes (1 slots, 1 real, 0 empty); slots 16:23, real 16:23; exact / within 3 / all 2 / 2 / 5; 10 min; typed 82
  - Nové Město na Moravě, Jiříkovice → Nové Město na Moravě, centrum: passes (1 slots, 1 real, 0 empty); slots 16:35, real 16:35; exact / within 3 / all 2 / 2 / 5; 9 min; typed 94
- **139 Bobrová**, every 480, 1 bus, window 14:30-16:30, 18 entries
  - Nové Město na Moravě, centrum → Bobrová, Dolní Bobrová: passes (1 slots, 2 real, 0 empty); slots 14:55, real 14:55 16:10; exact / within 3 / all 1 / 1 / 6; 22 min; typed 354
  - Bobrová, Dolní Bobrová → Nové Město na Moravě, centrum: passes (1 slots, 1 real, 0 empty); slots 15:20, real 15:20; exact / within 3 / all 1 / 1 / 3; 26 min; typed 379

### 140 Nové Město na Moravě-Sněžné-Svratka

Read at Nové Město, centrum, Sněžné and Svratka. Nové Město :05 every hour 12:05-17:05 (10:05; 19:07), Svratka :15 13:15-17:15 (9:15, 11:15): every 60, exact, 2 buses. M rows 140 / 143 trips 151-156 at Sněžné do not run on 15 Dec; 142 4 -> 140 8 is a morning trip.

- **140**, every 60, 2 buses, window 15:30-17:30, 47 entries
  - Nové Město na Moravě, centrum → Svratka, autobusová stanice: passes (2 slots, 2 real, 0 empty); slots 16:05 17:05, real 16:05 17:05; exact / within 3 / all 9 / 10 / 11; 40 min; typed 4
  - Svratka, autobusová stanice → Nové Město na Moravě, centrum: passes (2 slots, 2 real, 0 empty); slots 16:15 17:15, real 16:15 17:15; exact / within 3 / all 8 / 10 / 10; 40 min; typed 14

### 142 Sněžné-Líšná-Javorek-Jimramov

Read at Sněžné and Jimramov. Sněžné 10:23, 12:23, 14:23, 15:38; Jimramov 11:17, 13:12, 15:17, 17:17 (12:23 / 13:12 at GAMA). One bus. Every 120 (Sněžné :23 even, Jimramov :17 odd) types 16:23 with no bus and leaves 15:38 off; every 240 with both afternoon pairs is exact on more trips (10:23 and 11:17 too) and passes: every 240, 1 bus, 18:23 the only empty slot. M rows "navazuje" to 135 at Jimramov are connections.

- **142**, every 240, 1 bus, window 15:30-17:30, 24 entries
  - Sněžné, hotel Záložna → Jimramov, Obecní úřad: passes (1 slots, 1 real, 0 empty); slots 15:38, real 15:38; exact / within 3 / all 3 / 3 / 5; 20 min; typed 82 157
  - Jimramov, Obecní úřad → Sněžné, hotel Záložna: passes (1 slots, 1 real, 0 empty); slots 17:17, real 17:17; exact / within 3 / all 4 / 4 / 6; 20 min; typed 16 136

### 144 Nové Město na Moravě-Vlachovice-Tři Studně-Fryšava-Sněžné

Read at Nové Město, Dopravní terminál and Fryšava. One bus: Nové Město 12:30, 13:30, 14:30, 16:30, 18:30, Fryšava 13:02, 14:02, 15:02, 17:02. Every 60 passes (13:30-15:30) and hits more real trips exactly than every 120 (which would be exact on the even-hour runs only): every 60, 1 bus (1-min turn at the terminal, as real); empty 15:30, 16:02, 17:30, 18:02 named on the card. Some trips end at centrum (core_to).

- **144**, every 60, 1 bus, window 13:30-15:30, 26 entries
  - Nové Město na Moravě, Dopravní terminál → Fryšava, u Peňázů: passes (2 slots, 2 real, 0 empty); slots 13:30 14:30, real 13:30 14:30; exact / within 3 / all 5 / 5 / 5; 27 min; typed 29
  - Fryšava, u Peňázů → Nové Město na Moravě, Dopravní terminál: passes (2 slots, 2 real, 0 empty); slots 14:02 15:02, real 14:02 15:02; exact / within 3 / all 5 / 5 / 6; 27 min; typed 1

### 145 Velké Meziříčí-Dobrá Voda-Křižanov-Bobrůvka-Bobrová-Nové Město na Moravě

Read at Velké Meziříčí, Křižanov, Bobrůvka, Dolní Bobrová and Nové Město. Velké Meziříčí 6:00, 8:05, 12:05, 15:05, 16:05, 18:05 (Dolní Bobrová); Nové Město 5:47, 8:47, 12:42, 14:50, 16:47; buses sleep at both ends. Every 120 would type 14:05 and 18:05 at Velké Meziříčí with no bus and leave 15:05 off; every 480 with both afternoon pairs (15:05, 16:05 / 14:50, 16:47) is exact on 6 trips (8:05 and 8:47 too), the most exact passing fit: every 480, 2 buses. Path check: the 16:47 goes by Petrovice and Řečice, the line by Nová Ves and Pusty as the 14:50 (both on the card). Velké Meziříčí is on the Velkomeziříčsko sheet.

- **145**, every 480, 2 buses, window 15:30-17:30, 52 entries
  - Velké Meziříčí, autobusové nádraží → Nové Město na Moravě, centrum: passes (1 slots, 1 real, 0 empty); slots 16:05, real 16:05; exact / within 3 / all 3 / 3 / 5; 67 min; typed 364 424
  - Nové Město na Moravě, centrum → Velké Meziříčí, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 16:47, real 16:47; exact / within 3 / all 3 / 3 / 5; 65 min; typed 349 466

### 118 Nové Město na Moravě-Hodíškov-Ostrov nad Oslavou-Bohdalec

Read at Nové Město, Radešínská Svratka, Hodíškov, Ostrov and Bohdalec. Afternoon: 13:40 Nové Město - Ostrov (the bus goes on at Ostrov as 110 14:16 to Žďár, no M row), 15:05 / 15:40 Bohdalec round, 16:11 Radešínská Svratka - Nové Město (the 119 15:42 run on, M row bez přestupu), 18:23 to Ostrov (sleeps; 4:30 Ostrov). No repeating pattern; every stop is on 110, 119, 136 or 145 (Nová Ves u N. Města, rozcestí and Pusty on the 145 leg typed by the 14:50). Step 8: listed, no line. Passing check ONE WAY at Řečice is these trips.


### MHD Žďár nad Sázavou 2 linka č. 2  nádraží - náměstí - Studentská - ZR 5 - Zámek - Pilská nádrž

MHD Žďár 2: bus station :40 every hour 7:40-20:40, Pilská nádrž :00: every 60, exact all day, 1 bus.

- **MHD Žďár 2**, every 60, 1 bus, window 15:30-17:30, 23 entries
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, Pilská nádrž: passes (2 slots, 2 real, 0 empty); slots 15:40 16:40, real 15:40 16:40; exact / within 3 / all 14 / 14 / 14; 18 min; typed 39
  - Žďár nad Sázavou, Pilská nádrž → Žďár nad Sázavou, autobusové nádraží: passes (2 slots, 2 real, 0 empty); slots 16:00 17:00, real 16:00 17:00; exact / within 3 / all 14 / 14 / 14; 18 min; typed 59

### MHD Žďár nad Sázavou 4 linka č. 4 nádraží - Vodojem - ZR 4 - Libušín - ZR 3 - nádraží

MHD Žďár 4: loop :50 every hour 5:50-18:50 and 20:50 (4:55, 5:10, 7:30 extra; no 19:50). M rows "bez přestupu": 4 at 4:55, 12:50 and 20:50 runs on as 9 at 5:23, 13:23, 21:23 (the short loop round Jamská and HETTICH): every 480, so one Simutrans line every 480 with the 12:50 loop, the 9 loop and the 4 loops 13:50-18:50 as separate legs, each typed at its real minute: 1 bus, exact; the morning repeats 4:50, 5:23, 5:50-10:50 (11:50 not typed). 128 entries, the longest on the sheet.

- **MHD Žďár 4 + 9**, every 480, 1 bus, window 12:30-19:00, 128 entries
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 12:50, real 12:50; exact / within 3 / all 2 / 2 / 4; 27 min; typed 229
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 2 real, 0 empty); slots 13:23, real 13:23 14:08; exact / within 3 / all 3 / 3 / 6; 15 min; typed 262
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 13:50, real 13:50; exact / within 3 / all 2 / 2 / 2; 27 min; typed 289
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 14:50, real 14:50; exact / within 3 / all 2 / 2 / 2; 27 min; typed 349
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 15:50, real 15:50; exact / within 3 / all 2 / 2 / 3; 27 min; typed 409
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 16:50, real 16:50; exact / within 3 / all 2 / 2 / 2; 27 min; typed 469
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 17:50, real 17:50; exact / within 3 / all 2 / 2 / 2; 27 min; typed 49
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 18:50, real 18:50; exact / within 3 / all 2 / 2 / 2; 27 min; typed 109

### MHD Žďár nad Sázavou 9 linka č. 9  nádraží - ZR 3 - nádraží - HETTICH - Jamská - nádraží

MHD Žďár 9: 5:23, 13:23, 21:23 short loop (the 4 bus, on 4 + 9) and 6:08, 14:08, 22:08 long loop through Okružní; the long loop's stops are all on 3, 4 and 8: listed (Step 8).


### MHD Žďár nad Sázavou 5 linka č. 5  nádraží - náměstí - Studentská - ZR 5 - ZR 2 - Libušín - náměstí - nádraží

MHD Žďár 5: loop :13 every hour 6:13-17:13: every 60 exact, 1 bus.

- **MHD Žďár 5**, every 60, 1 bus, window 15:30-17:30, 19 entries
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (2 slots, 2 real, 0 empty); slots 16:13 17:13, real 16:13 17:13; exact / within 3 / all 12 / 12 / 12; 34 min; typed 12

### MHD Žďár nad Sázavou 8 linka č. 8  nádraží - ZR 3 - Klafar - Libušín - ZR 4- Vodojem- nádraží

MHD Žďár 8: loop :40 every hour 4:40-19:40: every 60 exact, 1 bus. At the bus station 8 arrives :10 and 5 leaves :13, 5 arrives :47 and 4 leaves :50: each line runs alone with one bus all day, no M row, a swap saves nothing: apart.

- **MHD Žďár 8**, every 60, 1 bus, window 15:30-17:30, 16 entries
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (2 slots, 2 real, 0 empty); slots 15:40 16:40, real 15:40 16:40; exact / within 3 / all 15 / 15 / 15; 30 min; typed 39

### MHD Žďár nad Sázavou 3 linka č. 3  nádraží - Klafar - ZR 2 - ZR 5 - Studentská - Jamská - HETTICH - nádraží

MHD Žďár 3: loops 5:09, 13:09, 21:18 one way and 6:10, 14:10, 22:10 the other (shift changes, every 480), plus 15:10 and 18:10. One Simutrans line every 480 with the four afternoon loops at their real minutes, 1 bus, exact. M row 3 4 -> 3 3 at Bezručova u pily is a morning trip split in two.

- **MHD Žďár 3**, every 480, 1 bus, window 13:00-18:30, 92 entries
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 13:09, real 13:09; exact / within 3 / all 2 / 2 / 3; 37 min; typed 248
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 14:10, real 14:10; exact / within 3 / all 2 / 2 / 2; 30 min; typed 309
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 1; 30 min; typed 369
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 18:10, real 18:10; exact / within 3 / all 1 / 1 / 1; 30 min; typed 69

### MHD Žďár nad Sázavou 7 linka č. 7  nádraží - ZR 3 - Studentská - ZR 5 - TOKOZ

MHD Žďár 7: shift runs to TOKOZ, 4:35 / 4:50, 5:23 / 6:00, 6:40 / 7:20, 13:27 / 14:00, 21:20 / 22:00: every 480 at 13:27 / 14:00 (6:00 and 22:00 exact, 5:23 and 21:20 four and seven minutes off), 1 bus.

- **MHD Žďár 7**, every 480, 1 bus, window 13:20-15:20, 16 entries
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, TOKOZ: passes (1 slots, 1 real, 0 empty); slots 13:27, real 13:27; exact / within 3 / all 1 / 1 / 4; 10 min; typed 266
  - Žďár nad Sázavou, TOKOZ → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 14:00, real 14:00; exact / within 3 / all 3 / 3 / 4; 10 min; typed 299

### MHD Žďár nad Sázavou 1 linka č. 1  (HETTICH) - nádraží - (ŽĎAS) - ZR 3 - Studentská - ZR 5 - TOKOZ

MHD Žďár 1: 5:20, 5:44, 7:00 and the afternoon 14:05 bus station - HETTICH, 14:17 HETTICH - TOKOZ (arrives 14:49). 6 leaves TOKOZ at 14:50, the only 6 trip starting there besides 13:55: TOKOZ is a stop where 1 only arrives and 6 only leaves, 1 min (no M row). One bus: the 1 + 6 line every 480, exact, 1 bus. Its stops are all on other lines, but the through bus is modelled.

- **MHD Žďár 1 + 6**, every 480, 1 bus, window 14:00-16:00, 41 entries
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, Jihlavská HETTICH: passes (1 slots, 1 real, 0 empty); slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 2; 3 min; typed 304
  - Žďár nad Sázavou, Jihlavská HETTICH → Žďár nad Sázavou, TOKOZ: passes (1 slots, 1 real, 0 empty); slots 14:17, real 14:17; exact / within 3 / all 1 / 1 / 1; 32 min; typed 316
  - Žďár nad Sázavou, TOKOZ → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 2; 32 min; typed 349

### MHD Žďár nad Sázavou 6 linka č. 6  nádraží - ZR 3 - náměstí - Vodojem - ZR 5 - Zelená hora,hřbitov - (TOKOZ)

MHD Žďár 6: Zelená hora rounds 7:50, 9:10, 11:10, 16:10 (back 8:20, 10:20, 11:40, 16:40), TOKOZ 13:00 / 13:55, and the 14:50 from TOKOZ (the 1 bus). One Simutrans line every 480 with 13:00, 13:55, 16:10, 16:40, exact, 1 bus; Zelená hora, cemetery has no other line. TOKOZ (town lines) and Tokoz / Tokoz I (regional lines 150, 158, 159) are kept as three stops: the names differ and the export gives no position.

- **MHD Žďár 6**, every 480, 1 bus, window 12:30-17:00, 84 entries
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, TOKOZ: passes (1 slots, 1 real, 0 empty); slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 1; 32 min; typed 239
  - Žďár nad Sázavou, TOKOZ → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 2 real, 0 empty); slots 13:55, real 13:55 14:50; exact / within 3 / all 1 / 1 / 2; 32 min; typed 294
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, Zelená hora, hřbitov: passes (1 slots, 1 real, 0 empty); slots 16:10, real 16:10; exact / within 3 / all 1 / 1 / 4; 27 min; typed 429
  - Žďár nad Sázavou, Zelená hora, hřbitov → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 16:40, real 16:40; exact / within 3 / all 1 / 1 / 4; 27 min; typed 459

### MHD Nové Město na Moravě 1 Linka č. 1 Dopravní terminál-Bělisko-nemocnice-BILLA-centrum-Dopravní terminál

MHD Nové Město: one bus runs 2 12:40, 3 12:55, 1 13:10, 2 13:30, 3 13:50, 2 14:00, 2 14:30, 1 15:05, 2 15:30, 3 15:55, 2 17:00, 5 17:18, 2 17:30, 2 17:50, each from the Dopravní terminál, ending 0-9 min before the next (13:10 -> 13:10 is a 0-minute turn, lay 0). One Simutrans line every 360 with 14 legs at their real minutes, 1 bus, exact; the morning repeat from 6:40 is close to the real 7:00-11:22 service. Timetables are the detour versions (1 Oct - 31 Dec 2026), a long detour, modelled as run; they differ from the regular versions by a few minutes and line 2's rounds by MEDIN.

- **MHD Nové Město 1 + 2 + 3 + 5**, every 360, 1 bus, window 12:30-18:30, 125 entries
  - Nové Město na Moravě, Dopravní terminál → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 12:40, real 12:40; exact / within 3 / all 1 / 1 / 2; 14 min; typed 339
  - Nové Město na Moravě, Dopravní terminál → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 12:55, real 12:55; exact / within 3 / all 1 / 1 / 2; 15 min; typed 354
  - Nové Město na Moravě, Dopravní terminál → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 13:10, real 13:10; exact / within 3 / all 1 / 1 / 3; 18 min; typed 9
  - Nové Město na Moravě, Dopravní terminál → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 1; 18 min; typed 29
  - Nové Město na Moravě, Dopravní terminál → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 13:50, real 13:50; exact / within 3 / all 2 / 2 / 2; 8 min; typed 49
  - Nové Město na Moravě, Dopravní terminál → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 1; 21 min; typed 59
  - Nové Město na Moravě, Dopravní terminál → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 2; 14 min; typed 89
  - Nové Město na Moravě, Dopravní terminál → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 3; 22 min; typed 124
  - Nové Město na Moravě, Dopravní terminál → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 2; 21 min; typed 149
  - Nové Město na Moravě, Dopravní terminál → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 15:55, real 15:55; exact / within 3 / all 1 / 1 / 2; 15 min; typed 174
  - Nové Město na Moravě, Dopravní terminál → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 17:00, real 17:00; exact / within 3 / all 1 / 1 / 2; 17 min; typed 239
  - Nové Město na Moravě, Dopravní terminál → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 17:18, real 17:18; exact / within 3 / all 1 / 1 / 1; 11 min; typed 257
  - Nové Město na Moravě, Dopravní terminál → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 17:30, real 17:30; exact / within 3 / all 1 / 1 / 1; 17 min; typed 269
  - Nové Město na Moravě, Dopravní terminál → Nové Město na Moravě, Dopravní terminál: passes (1 slots, 1 real, 0 empty); slots 17:50, real 17:50; exact / within 3 / all 1 / 1 / 1; 20 min; typed 289

### MHD Nové Město na Moravě 2 Linka č. 2 Dopravní terminál-Kulturní dům-nemocnice-centrum-Dopravní terminál

MHD Nové Město 2: on the 1 + 2 + 3 + 5 line. 18:55 / 19:04 centrum - MEDIN off the pattern.


### MHD Nové Město na Moravě 3 Linka č. 3 Dopravní terminál-Maršovská-Dopravní terminál

MHD Nové Město 3: on the 1 + 2 + 3 + 5 line.


### MHD Nové Město na Moravě 5 Linka č. 5 Dopravní terminál-Sporten-Pohledec-Dopravní terminál

MHD Nové Město 5: one trip, 17:18, on the 1 + 2 + 3 + 5 line (its stops are on 135 too).


### 843168 Žďár nad Sázavou – Ždírec nad Doubravou – Pardubice – Hradec Králové

Coach Žďár 5:50 - Hradec Králové 8:00, back 14:00 - 16:10 (ICOM). Typed both ways every 480 the two departures fall 10 minutes apart in the cycle, which takes 2 coaches; the afternoon trip (14:00 from Hradec Králové) is timed and the way out leaves on arrival (as Svitavsko 830): 1 coach.

- **843168**, every 480, 1 bus, window 13:30-14:30, 28 entries
  - Hradec Králové, Terminál HD → Žďár nad Sázavou, autobusové nádraží: passes (1 slots, 1 real, 0 empty); slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 1; 130 min; typed 299
  - Žďár nad Sázavou, autobusové nádraží → Hradec Králové, Terminál HD: not timed

### Not modelled

- 118: Four afternoon trips, each a single run or a bus going home; every stop is on 110, 119, 136 or 145.
- 842101: Two trips (7:11 and 14:11) of the Velké Meziříčí town line, run under a ZDAR licence; the line is 841101 on the Velkomeziříčsko sheet.
- 844109: Four loops Měřín – Blízkov – Netín – Stránecká Zhoř (6:10, 7:11, 9:41, 15:23), run under a second licence; the line is 841109 on the Velkomeziříčsko sheet, which runs the other trips (13:20, 14:52, 16:47).
- 845009: Its 13:23 loop is the 4 bus (on the card of 4); the 14:08 loop has no stop of its own (3, 4, 8).
- 845104: One morning trip (6:23 hospital – Petrovice – centrum); its stops are on 136.

## Found in the data

- 842101 and 844109 are second licences of lines on the Velkomeziříčsko sheet: 842101 runs two trips (7:11, 14:11) of the Velké Meziříčí town line 841101 (its trip numbers fill 841101's gaps), 844109 runs four loops Měřín - Blízkov - Netín - Stránecká Zhoř (6:10, 7:11, 9:41, 15:23) of 841109 (13:20, 14:52, 16:47). The plan put them here by the licence prefix; they belong with their twins.
- 844109 has two versions valid on the same dates (10029.zip, 7226.zip); they are identical.
- The MHD Nové Město versions read are detours (1 Oct / 17 Oct - 31 Dec 2026); the regular versions valid the same year differ by a few minutes, no 12:47 / 13:02 on 1, and line 2 adds MEDIN rounds. All Žďár and Nové Město town versions end 31 Dec 2026: the export has no town timetable from 1 Jan 2027.
- 845009 is flagged as a detour version but is the only version, valid all year.
- 43 trips list one stop twice in a row (a terminal's two rows); the local reader keeps it once. No trip is out of tariff order.

## Not checked

- Plates: there is no vehicle source yet. Worth checking first: the 1 + 6 shift run at TOKOZ, the 154 + 156 Kotlasy round, whether one bus runs all Nové Město town lines, and 141 / 150 at Svratka.
- Guaranteed connections and timed hubs; stands.
- The sheet page: 04_roster and 06_render were not run.

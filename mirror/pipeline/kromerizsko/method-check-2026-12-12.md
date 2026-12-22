# Method check, Kroměřížsko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. Every licence of `scope.json` was read from the version valid on the day; the trip counts equal `scope.json` (summed over the licences of one line). Every trip that runs on Tuesday 15 Dec also runs on Monday 14 – Friday 18 Dec 2026 (all 1148 checked), and no licence has two versions valid on the same dates. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 38 lines of the sheet: 36 with Simutrans lines (265 is drawn as 250 + 265 on its card and as 161 + 265 on the card of 161), unmodelled 253, 775001 (every stop on a modelled line). 52 Simutrans lines, 77 buses (each Simutrans line sized on its own; real buses swap lines, so the operators run fewer).
- 122 timed legs: 112 pass Step 4 in the window on the sheet, 10 do not: 150 150 from Zlín, autobusové nádraží (EMPTY); 250 250 from Kroměříž, autobusové nádraží (FEWER); 250 250 Holešov from Bystřice pod Hostýnem, autobusová stanice (FEWER); 250 250 Holešov from Holešov, železniční stanice (FEWER); 161 161 + 265 from Kvasice, náměstí (FEWER); 265 250 + 265 from Holešov, železniční stanice (FEWER); 265 250 + 265 from Hulín, náměstí (FEWER); 270 270 from Kroměříž, autobusové nádraží (FEWER); 290 290 from Kroměříž, autobusové nádraží (EMPTY); 290 290 from Záříčí, obecní úřad (EMPTY). Each is explained under its line.
- Coverage: 492 stops served 13:00-19:00, 474 on a line here; 18 coverage exceptions, each with its reason in `config.json`, all on one owner check: Bystřice pod Hostýnem, ZŠ Bratrství, Hulín, TOS, Vrbka, Tabarky, Rataje, Litenčice, Strabenice, Dřínov, rozcestí Vlčí Doly, Bezměrov, náves, Chropyně, náměstí u ulice Míru, Lipová, samoobsluha, Rymice, Přerovská, Býškovice, Obecní dům, Ivanovice na Hané, Fischer, Kojetín, Popůvky, firma Hanák, Vlčková, zast., Vlčková, most, Vlčková, točna, Holešov, prům.zóna střed, Valašské Meziříčí, Křižná ul.rozcestí.
- branch_check: 0 flags. path_check: 13 slots (250, 250, 251, 141, 942 Přerov, 155, 270, 270, 981, 280, 280, 946, MHD Kroměříž 2): each is a typed trip on another road, named on its card. passing_check: EACH WAY on 240, 272, 280, 150, 254, 940, 290, 273, 775005, 251, 775008, 945; ONE WAY on 270, 125, 250, 950, 981, 775006, 775004. Each is explained under its line.
- No real trip is typed by two slots. Slots 13:00-19:00 with no real trip of their leg within 3 min (the pattern repeating into hours the line does not run, or an approximate row): 150 3 (autobusové nádraží 17:25, autobusové nádraží 14:55, autobusové nádraží 15:25); 250 4 (autobusová stanice 16:35, autobusová stanice 17:35, autobusová stanice 18:35, autobusové nádraží 18:05); 251 4 (železniční stanice 13:25, železniční stanice 15:25, autobusová stanice 13:15, autobusová stanice 14:15); 242 4 (železniční stanice 17:02, železniční stanice 18:02, Hostýn 17:35, Hostýn 18:35); 240 7 (Hlinsko pod Hostýnem 14:27, Hlinsko pod Hostýnem 18:27, u mostu 14:50, u mostu 18:50, Hlinsko pod Hostýnem 13:27, Hořansko 13:42 …); 125 6 (autobusová stanice 13:40, autobusová stanice 14:40, autobusová stanice 18:40, autobusová stanice 13:35, autobusová stanice 15:35, autobusová stanice 18:35); 942 3 (železniční stanice 13:30, náves 15:00, náves 18:00); 254 Žopy 7 (železniční stanice 13:30, železniční stanice 14:30, železniční stanice 18:30, točna 13:41, točna 14:41, točna 17:41 …); 931 5 (autobusové nádraží 16:15, autobusové nádraží 17:35, autobusové nádraží 18:55, železniční stanice 16:45, železniční stanice 18:05); 290 9 (autobusové nádraží 13:50, autobusové nádraží 16:50, autobusové nádraží 17:50, autobusové nádraží 18:50, obecní úřad 13:15, obecní úřad 14:15 …); 283 Blišice 4 (náměstí 16:30, náměstí 18:30, Blišice 16:35, Blišice 18:35); 945 10 (železniční stanice 13:12, železniční stanice 17:12, Košovy 13:25, Košovy 17:25, železniční stanice 17:42, Rosošná 13:50 …); MHD Kroměříž 4 3 (Nádraží 16:30, Nádraží 17:30, Nádraží 18:30); MHD Kroměříž 4 Vážany 4 (Nádraží 13:00, Nádraží 16:00, Nádraží 17:00, Nádraží 18:00); MHD Kroměříž 6 5 (Nádraží 13:20, Nádraží 14:15, Nádraží 15:20, Nádraží 17:50, Nádraží 18:15); MHD Kroměříž 3 8 (Nádraží 15:10, Nádraží 16:10, Nádraží 17:10, Nádraží 18:10, za přejezdem 15:35, za přejezdem 16:35 …); MHD Kroměříž 5 2 (Nádraží 17:42, točna 14:07).
- 81 timed legs are on every-240 / every-480 rows. For each, every interval up to 180 with 1-4 slots was tried in the line's own model hour: none passes Step 4 there with more exact hits over the day than the row as set, except these, kept for the reason given: 254 254 Bořenovice from Holešov, železniční stanice (as set 1 exact; every 120 0:08 0:58 2 exact): the two directions pass at different intervals (120 and 90) with two slots each, and the 17:30 / 17:41 they add take a road that needs a second bus; 254 254 Bořenovice from Bořenovice, točna (as set 1 exact; every 90 0:18 0:55 3 exact): the two directions pass at different intervals (120 and 90) with two slots each, and the 17:30 / 17:41 they add take a road that needs a second bus; 161 161 + 265 from Kvasice, náměstí (as set 1 exact; every 120 0:03 1:14 2 exact): the extra hits are the second 161 bus (14:03, 15:14), which is its own line 161 Bělov; 265 250 + 265 from Holešov, železniční stanice (as set 1 exact; every 120 1:55 3 exact): the extra hits are 250's own Kroměříž buses passing Holešov and Hulín, typed on the line 250; 265 250 + 265 from Hulín, náměstí (as set 1 exact; every 90 0:44 1:14 9 exact): the extra hits are 250's own Kroměříž buses passing Holešov and Hulín, typed on the line 250; 272 272 from Kroměříž, autobusové nádraží (as set 1 exact; every 120 0:20 0:55 2 exact): only the 15:39 comes back from Divoky to Kroměříž; the 13:30 and 16:20 end at Zdounky; 280 280 + 931 from Kroměříž, autobusové nádraží (as set 2 exact; every 120 0:00 0:50 3 exact): the extra hit is the 280 14:50 to Dřínov passing Bojanovice, typed on no line (off the pattern of 280); 933 933 + 272 from Morkovice-Slížany, Morkovice, náměstí (as set 1 exact; every 120 0:15 1:25 2 exact): a one-bus circuit of thirteen entries; its other entries have no such interval; 775002 MHD Kroměříž 2 from Kroměříž, Bílany, točna (as set 2 exact; every 144 0:01 1:24 3 exact): every 144 is no interval that reads well, and the 15:48 it adds takes the short road that needs a second bus.
- The longest stop list has 80 entries (the limit is 255).
- One owner check: the stops left as coverage exceptions, with the cheaper options.
- Read in each line's own model hour (no hand anchor or window), 24 legs fail Step 4; they are listed here, each explained under its line (most are every-480 rows whose slots lie outside that hour, or lines that stop before it):
  - 150 150, from Zlín, autobusové nádraží: window 15:30-17:30, slots 15:55 16:25 16:55 17:25(-), real 15:55 16:25 16:55
  - 250 250, from Kroměříž, autobusové nádraží: window 13:30-15:30, slots 14:05 15:05, real 13:45 14:05 14:35 15:05
  - 250 250 Holešov, from Bystřice pod Hostýnem, autobusová stanice: window 13:30-15:30, slots 14:05 15:05, real 13:35 14:05 14:35 15:05
  - 250 250 Holešov, from Holešov, železniční stanice: window 13:30-15:30, slots 14:05 15:05, real 13:35 14:08 14:35 15:05
  - 251 251, from Holešov, železniční stanice: window 13:40-15:40, slots 14:25 15:25(-), real 13:55 14:25 14:55 15:30
  - 251 251, from Bystřice pod Hostýnem, autobusová stanice: window 13:40-15:40, slots 14:15(-) 15:15, real 13:55 14:45 15:15
  - 242 242, from Bystřice pod Hostýnem, železniční stanice: window 15:30-17:30, slots 16:02 17:02(-), real 16:02
  - 240 240, from Bystřice pod Hostýnem, Hlinsko pod Hostýnem: window 14:30-16:30, slots 16:27, real 14:57 15:27 16:27
  - 240 240, from Rusava, Ráztoka, u mostu: window 14:30-16:30, slots 14:50(-), real 14:30 15:20 15:50
  - 240 240, from Bystřice pod Hostýnem, Hlinsko pod Hostýnem: window 14:30-16:30, slots 15:27, real 14:57 15:27 15:57 16:27
  - 240 240, from Rusava, Hořansko: window 14:30-16:30, slots 15:42(-), real 14:37 15:27 15:57
  - 125 125, from Valašské Meziříčí, autobusová stanice: window 13:00-15:00, slots 13:40(-) 14:40(-), real 13:35 14:45
  - 125 125, from Bystřice pod Hostýnem, autobusová stanice: window 13:00-15:00, slots 13:35(-) 14:35, real 13:40 14:35
  - 942 942, from Holešov, železniční stanice: window 14:00-16:00, slots 14:30 15:30, real 14:03 14:30 15:00 15:33
  - 942 942, from Němčice, náves: window 14:00-16:00, slots 14:00 15:00(-), real 14:00 14:24 15:15
  - 254 254 Žopy, from Holešov, železniční stanice: window 13:50-15:50, slots 14:30(-) 15:30, real 13:50 15:30
  - 254 254 Žopy, from Holešov, Žopy, točna: window 13:50-15:50, slots 14:41(-) 15:41, real 14:01 15:41
  - 161 161 + 265, from Kvasice, náměstí: window 13:40-15:40, slots none, real 14:03 15:14
  - 265 250 + 265, from Hulín, náměstí: window 15:30-17:30, slots none, real 15:44 16:14 17:14
  - 290 290, from Záříčí, obecní úřad: window 14:00-16:00, slots 14:15(-) 15:15(-), real 15:20
  - 945 945, from Podhradní Lhota, železniční stanice: window 14:20-16:20, slots 15:42, real 14:20 14:42 15:42
  - 775004 MHD Kroměříž 4, from Kroměříž, Nádraží: window 15:30-17:30, slots 15:30 16:30(-), real 15:30 16:45
  - 775004 MHD Kroměříž 4 Vážany, from Kroměříž, Nádraží: window 15:30-17:30, slots 16:00(-) 17:00(-), real none
  - 775005 MHD Kroměříž 5, from Kroměříž, Horní Zahrady, točna: window 13:50-15:50, slots 14:07(-), real 13:59

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 150 | 30 | 6 | 4 | 4 (from 13:00) | 63 |
| 250 | 60 | 3 | 2 | 5.5 (from 13:30) | 47 |
| 250 Holešov | 60 | 2 | 2 | 5.5 (from 13:30) | 17 |
| 251 | 60 | 2 | 2 | 3.5 (from 13:20) | 44 |
| 242 | 60 | 1 | 2 | 2 (from 13:00) | 23 |
| 240 | 120 | 1 | 2 | 4 (from 14:00) | 21 |
| 141 | 480 | 2 | 0.5 | 3.5 (from 13:00) | 70 |
| 141 Chvalčov | 120 | 1 | 1 | 3.5 (from 13:00) | 10 |
| 125 | 60 | 2 | 2 | 3 (from 13:00) | 50 |
| 941 | 480 | 2 | 0.5 | 2 (from 13:00) | 100 |
| 941 Rychlov | 480 | 1 | 0.25 | 2 (from 13:00) | 6 |
| 942 | 60 | 1 | 2 | 3.5 (from 13:20) | 25 |
| 942 Přerov | 480 | 2 | 0.5 | 3.5 (from 13:20) | 43 |
| 254 Žopy | 60 | 1 | 2 | 3.5 (from 13:50) | 10 |
| 254 Bořenovice | 480 | 1 | 0.25 | 3.5 (from 13:50) | 16 |
| 155 | 480 | 1 | 0.5 | 3.5 (from 13:00) | 30 |
| 155 Otrokovice | 480 | 1 | 0.25 | 3.5 (from 13:00) | 48 |
| 161 + 265 | 480 | 1 | 0.75 | 3 (from 13:10) | 44 |
| 161 Bělov | 480 | 1 | 0.25 | 3 (from 13:10) | 27 |
| 250 + 265 | 480 | 1 | 0.5 | 1.5 (from 13:50) | 21 |
| 263 | 480 | 2 | 1 | 2.5 (from 13:00) | 31 |
| 263 + 264 | 480 | 1 | 0.5 | 2 (from 13:00) | 41 |
| 271 | 480 | 1 | 0.75 | 2 (from 15:40) | 28 |
| 270 | 480 | 3 | 1 | 3 (from 13:50) | 54 |
| 272 | 480 | 1 | 0.25 | 5.5 (from 13:00) | 36 |
| 272 Morkovice | 480 | 1 | 0.25 | 5.5 (from 13:00) | 26 |
| 273 Rataje | 480 | 1 | 0.75 | 5.5 (from 14:10) | 17 |
| 273 | 480 | 1 | 0.25 | 5.5 (from 14:10) | 68 |
| 981 | 480 | 2 | 1 | 2 (from 13:50) | 55 |
| 931 | 80 | 1 | 1.5 | 4.5 (from 13:30) | 26 |
| 931 Prostějov | 480 | 1 | 0.25 | 4.5 (from 13:30) | 60 |
| 290 | 60 | 1 | 2 | 3.5 (from 13:00) | 23 |
| 290 Plučisko | 480 | 1 | 0.5 | 3.5 (from 13:00) | 28 |
| 940 | 480 | 2 | 0.5 | 3.5 (from 14:10) | 38 |
| 940 Chropyně | 480 | 1 | 0.25 | 3.5 (from 14:10) | 32 |
| 283 | 480 | 1 | 0.25 | 2 (from 13:00) | 50 |
| 283 Blišice | 120 | 1 | 1 | 2 (from 13:00) | 4 |
| 280 | 480 | 3 | 1 | 7 (from 13:30) | 50 |
| 280 Morkovice | 480 | 3 | 1 | 7 (from 13:30) | 34 |
| 280 + 931 | 480 | 1 | 0.5 | 7 (from 13:30) | 20 |
| 933 + 272 | 480 | 1 | 1.62 | 2.5 (from 13:00) | 22 |
| 945 | 120 | 1 | 3 | 4.5 (from 14:20) | 18 |
| 946 | 480 | 1 | 0.5 | 1.5 (from 14:10) | 34 |
| 950 | 480 | 2 | 0.5 | 2.5 (from 14:30) | 40 |
| MHD Kroměříž 4 | 60 | 1 | 1 | 2.5 (from 14:00) | 30 |
| MHD Kroměříž 4 Vážany | 60 | 1 | 1 | 2.5 (from 14:00) | 41 |
| MHD Kroměříž 6 | 120 | 2 | 2 | 2.5 (from 13:10) | 30 |
| MHD Kroměříž 7 | 480 | 2 | 1.5 | 3.5 (from 13:30) | 22 |
| MHD Kroměříž 2 | 480 | 1 | 0.5 | 2 (from 13:00) | 13 |
| MHD Kroměříž 3 | 60 | 1 | 2 | 2 (from 13:00) | 28 |
| MHD Kroměříž 5 | 120 | 1 | 1 | 3.5 (from 13:20) | 11 |
| MHD Kroměříž 8 | 480 | 1 | 1 | 3.5 (from 13:50) | 8 |

## Buses that change line

Every terminus was read: Navaznosti.txt "M" rows of every licence (and rows of other sheets' licences that name a line here, from `cr-plan/data/derived/interline.json`), arrivals of one line followed by departures of another, and stops where one line only arrives and another only leaves, 12:00-20:30. Kroměříž, autobusové nádraží, Bystřice, Holešov and the Kroměříž town station are hubs where many lines turn within 15 minutes; there a pair counts only with an M row that the minutes allow, or if no other line fits as well. In this export an "M" row is not proof of one bus: 771931 has one to a train (vlak 14211).

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 263 → 264, 264 → 263 | Karolín, točna; Kvasice, náměstí | Karolín: 263 only arrives (14:23, 17:27, 19:19) and 264 leaves at 14:24 and 19:20; Kvasice: 264 arrives 16:45 and 19:00, 263 leaves 17:05 and 19:04. Same operator. | Yes: 263 + 264 (card of 264), its 13:42 – 15:50 round, every 480, 1 bus; the 13:42 is the only bus through Trávnické zahrádky. |
| 161 → 265 | Kvasice, náměstí | 161 arrives 15:32 (and 15:34), 265 leaves 15:45 and is back 16:28; no other bus reaches Kvasice before 15:45. | Yes: 161 + 265, every 480, 1 bus. |
| 250 ⇄ 265 | Hulín, náměstí | 250 from Holešov arrives 13:49, 265 leaves 13:50 to Záhlinice, is back 14:06, 250 leaves 14:10 to Holešov; no other bus there. | Yes: 250 + 265 (card of 265), every 480, 1 bus. |
| 280 → 931 | Zlobice, Bojanovice | 280 only arrives (13:28, 14:20), 931 only leaves (13:32, 14:25); in the morning the other way (931 6:20, 7:02 out, 280 6:40, 7:23 back). | Yes: 280 + 931 (card of 280), every 480, 1 bus. |
| 933 → 272 | Dřínov | 933 arrives 14:32 and 16:07, 272 leaves 14:32 (to Srnov) and 16:08 (to Počenice). | Yes: 933 + 272, one circuit every 480, 1 bus. |
| 272 → 280 | Morkovice, náměstí | M row 272 14:25 (Zdounky, arrives 14:47) → 280 14:50 to Pačlavice, Lhota; the minutes allow it, same operator. Once a day. | No: one trip; a sentence on the card of 280. |
| 280 → 753 (Vyškovsko) | Pačlavice | M rows 280 6:10, 7:50, 8:50, 10:05, 12:35, 15:40, 17:15, 18:20 → 753 (BDS-BUS, another operator). The minutes do not allow one bus: the 753 trip 28 leaves Morkovice 16:28 while the 280 bus is at Pačlavice 16:27 / Lhota 16:30; the 753 at 19:09 leaves Pačlavice before the 280 reaches Lhota at 19:10; the way back is written as waits ("vyčká"), i.e. connections. | No: connections; a sentence on the card. |
| 771931, 771940, 771240, 777250, 947125, 948125 M rows | Kroměříž, Brusné, Holešov, Bystřice, Valašské Meziříčí | Morning only (5:42, 6:35, 6:40, 6:50, 5:55, 6:07) or one afternoon trip (931 17:50 → 150 18:55; 947125 14:35 → 947620 at Valašské Meziříčí, Valašsko); 931 2 names a train. | No. |
| 801900 → 270, 771160 → 161 | Koryčany, Otrokovice | One M row each, other sheets (Slovácko, Zlínsko). | No. |
| 823152 → 251 | Holešov, železniční stanice | interline T: 5 of 8 arrivals of the Zlínsko line 823152, 251 leaves 7 min later; nothing back. 250 arrives 3 min before 251 leaves as well. | No: several lines fit. |
| 250 ⇄ 251, 942, 254 | Holešov, železniční stanice | 250 arrives :22, 251 leaves :25, 942 :30, 254 :29 / :30; 251 arrives :58, 250 leaves :05. No M row; three lines fit the same minutes. | No: plates would tell. |
| 823153, 823955, 823150 → 823152; 728156 → 981 | Zlín, Vyškov | interline T candidates at the two big bus stations (5 to 17 min, 4 to 6 of 7 or 9). | No: chance at a hub. |
| MHD Kroměříž 2-8 | Kroměříž, Nádraží | All lines leave from the station; arrivals of one are followed by departures of others at every wait (4 → 6 15 times, 6 → 4 11 times …). Five buses are out at 15:45. No M row. | No: each line is its own Simutrans line; pooling is the owner's option. |

## Lines shared with Olomoucký kraj

931, 940, 941, 942 and 950 are each one public line run under a Zlínský licence (here) and an Olomoucký one: 780931 (Prostějovsko), 920940, 920941, 920942 and 920950 (Přerovsko). Each sheet models its own licence's trips, so on the shared road the frequency is the sum of two sheets. Line 941 here also holds the Vsetín – Bystřice – Přerov trips of 943941 / 947941 (Vsetín district licences), which the plan grouped with 771941 by number.

## Line by line

### 150 Zlín-Fryšták-Holešov-Kroměříž

Every 30 minutes all afternoon from both ends at :25 / :55 (Zlín 25 of 26 trips within 3 minutes over the day, Kroměříž 20 of 26). Zlín has no 17:25 and Kroměříž no 15:25, so one slot each way stands empty (Step 4 EMPTY from Zlín in the window); kept every 30 at the real rate, as Svitavsko kept 880 and 881. 6 buses: 63 minutes each way and 27 minutes at each end. The Havlíčkova točna trips (Zlín 12:25, 13:25, 16:55; back 14:47, 18:42) end beyond the bus station and are off the pattern; that stop is on MHD 4, 6 and 7. Path: the line takes the road of the trips from 15:55; 13 trips also go through the Holešov industrial zone (coverage exception; passing check EACH WAY there is those trips).

- **150**, every 30, 6 buses, window 15:30-17:30
  - Zlín, autobusové nádraží → Kroměříž, autobusové nádraží: EMPTY; slots 15:55 16:25 16:55 17:25(-), real 15:55 16:25 16:55; exact / within 3 / all 22 / 22 / 25; 63 min; typed 24
  - Kroměříž, autobusové nádraží → Zlín, autobusové nádraží: ok; slots 15:55 16:25 16:55 17:25, real 15:55 16:25 16:55 17:25; exact / within 3 / all 19 / 20 / 26; 63 min; typed 24

### 250 Bystřice p.Host.-Holešov-Kroměříž

Bystřice – Holešov every 30 all afternoon; until 15:35 every bus from Bystřice goes on to Kroměříž, later all turn at Holešov. From Kroměříž :05 to 17:05 and from Havlíčkova točna 14:15, 15:22. 13:00-19:00 five buses go to Kroměříž and eight come back: the buses sleep in Bystřice (the morning runs from Bystřice). So the Kroměříž line runs at the rate towards Kroměříž (hourly, Bystřice :35, Kroměříž :05; model hour set to 14:00, where that line runs) and the extra buses home are off the pattern (13:45, 14:15, 15:22, 16:05, 17:05 from Kroměříž; Step 4 FEWER from Kroměříž). The second line, Bystřice :05 – Holešov :05, gives with it every 30 on the shared section; after 15:35 the :35 trips from Bystřice also end at Holešov, so in 16:00-18:00 they are carried by the :35 slot of the Kroměříž line (Step 4 FEWER on 250 Holešov, both ways). The 13:05 and 14:05 from Bystřice run on to Havlíčkova točna: the 250 Holešov :05 slot stands for them as far as Holešov (passing check ONE WAY at Třebětice). The Hulín shorts (13:30 / 14:10) are on the line 250 + 265 (card of 265). Path check: the 13:35 goes by Rymice and Količín, the 14:05 back by Hulín, TOS; both named on the card.

- **250**, every 60, 3 buses, window 13:30-15:30
  - Bystřice pod Hostýnem, autobusová stanice → Kroměříž, autobusové nádraží: ok; slots 13:35 14:35, real 13:35 14:05 14:35; exact / within 3 / all 6 / 8 / 13; 45 min; typed 34
  - Kroměříž, autobusové nádraží → Bystřice pod Hostýnem, autobusová stanice: FEWER; slots 14:05 15:05, real 13:45 14:05 14:35 15:05; exact / within 3 / all 7 / 7 / 15; 47 min; typed 4
- **250 Holešov**, every 60, 2 buses, window 16:00-18:00
  - Bystřice pod Hostýnem, autobusová stanice → Holešov, železniční stanice: FEWER; slots 16:05 17:05, real 16:05 16:35 17:05 17:35; exact / within 3 / all 9 / 10 / 27; 17 min; typed 4
  - Holešov, železniční stanice → Bystřice pod Hostýnem, autobusová stanice: FEWER; slots 16:05 17:05, real 16:05 16:35 17:05 17:35; exact / within 3 / all 14 / 15 / 28; 17 min; typed 4

### 251 Holešov-Prusinovice-Brusné-Bystřice p.Host.

Holešov :25 exact at 14:25, 16:25, 17:25, 18:25 (15:30 five minutes late); Bystřice :15 exact 15:15 – 18:15. Before 15:15 school extras at other minutes (12:45, 13:20, 13:55, 14:45 from Bystřice; 12:55, 13:45, 14:55 from Holešov): passing check EACH WAY at Prusinovice is those, the same road at other minutes. Model hour set to 16:30, where the hourly pattern runs (in its own model hour 13:40-15:40 those extras make it fail). Hourly, 2 buses. Towards Bystřice the buses go by Pacetluky; the 17:15 back does too (path check, named).

- **251**, every 60, 2 buses, window 16:00-18:00
  - Holešov, železniční stanice → Bystřice pod Hostýnem, autobusová stanice: ok; slots 16:25 17:25, real 16:25 17:25; exact / within 3 / all 11 / 11 / 15; 36 min; typed 24
  - Bystřice pod Hostýnem, autobusová stanice → Holešov, železniční stanice: ok; slots 16:15 17:15, real 16:15 17:15; exact / within 3 / all 9 / 9 / 15; 44 min; typed 14

### 242 Bystřice p.Host.-Hostýn

Railway station :02, Hostýn :35, all nine round trips exact (8:02 – 16:35). One bus. Model hour 14:30 (it stops at 16:35).

- **242**, every 60, 1 bus, window 14:00-16:00
  - Bystřice pod Hostýnem, železniční stanice → Bystřice pod Hostýnem, Hostýn: ok; slots 14:02 15:02, real 14:02 15:02; exact / within 3 / all 9 / 9 / 9; 23 min; typed 1
  - Bystřice pod Hostýnem, Hostýn → Bystřice pod Hostýnem, železniční stanice: ok; slots 14:35 15:35, real 14:35 15:35; exact / within 3 / all 9 / 9 / 9; 16 min; typed 34

### 240 Bystřice p.Host.-Bystřice p. Host.-Hlinsko-Rusava

From 15:00 the buses start at Hlinsko pod Hostýnem: Hlinsko :27 every hour (15:27, 16:27 to Ráztoka; 15:57, 17:27, 18:27 to Hořansko), back from Ráztoka 15:50, 16:50 and Hořansko 17:42, 18:42. Before 15:00 they run from the bus station to Ráztoka at other minutes. Both Rusava ends have no other bus. One line every 120 with Hlinsko twice (Plzeň 4 form): Ráztoka in even hours, Hořansko in odd hours, all four window slots exact (window 16:00-18:00; its own model hour 14:30-16:30 holds the bus-station trips), one bus. Passing check EACH WAY at Rusava, u lomu: the bus-station trips before 15:00 and the 15:57 / 18:42 at other minutes.

- **240**, every 120, 1 bus, window 16:00-18:00
  - Bystřice pod Hostýnem, Hlinsko pod Hostýnem → Rusava, Ráztoka, u mostu: ok; slots 16:27, real 16:27; exact / within 3 / all 2 / 3 / 9; 21 min; typed 86
  - Rusava, Ráztoka, u mostu → Bystřice pod Hostýnem, Hlinsko pod Hostýnem: ok; slots 16:50, real 16:50; exact / within 3 / all 1 / 1 / 8; 20 min; typed 109
  - Bystřice pod Hostýnem, Hlinsko pod Hostýnem → Rusava, Hořansko: ok; slots 17:27, real 16:27 17:27; exact / within 3 / all 2 / 2 / 17; 13 min; typed 26
  - Rusava, Hořansko → Bystřice pod Hostýnem, Hlinsko pod Hostýnem: ok; slots 17:42, real 17:42; exact / within 3 / all 1 / 1 / 15; 12 min; typed 41

### 141 Zlín-Držková-Chvalčov-Bystřice p.Host.

Two parts under one number. Zlín – Bystřice: Zlín 12:40, 13:15, 14:30, Bystřice 12:00, 14:00, 16:35: no repeating minute. Exact every 480 with two slots each way (Zlín 12:40, 14:30; Bystřice 14:00, 16:35): two buses, each a real round trip (the 12:40 bus is back from Bystřice at 14:00); the 13:15 is off the pattern. Every 120 / 180 hit fewer trips exactly. The 14:30 goes round Vlčková (path check; coverage exception for its three stops). Chvalčov shuttle: Bystřice :05 in odd hours (13:05, 15:05, 17:02 from the railway station, 19:02) and Chvalčov :15, exact every 120; the 14:35 / 14:46 extra off the pattern. Its five Chvalčov stops are also on the long trips, but ≥ 3 each way at a repeating minute make it a line.

- **141**, every 480, 2 buses, window 12:30-17:00
  - Zlín, autobusové nádraží → Bystřice pod Hostýnem, autobusová stanice: ok; slots 12:40 14:30, real 12:40 13:15 14:30; exact / within 3 / all 2 / 2 / 6; 67 min; typed 219 329
  - Bystřice pod Hostýnem, autobusová stanice → Zlín, autobusové nádraží: ok; slots 14:00 16:35, real 14:00 16:35; exact / within 3 / all 2 / 2 / 5; 70 min; typed 299 454
- **141 Chvalčov**, every 120, 1 bus, window 14:00-16:00
  - Bystřice pod Hostýnem, autobusová stanice → Chvalčov, hotel Říka: ok; slots 15:05, real 14:35 15:05; exact / within 3 / all 6 / 6 / 13; 9 min; typed 4
  - Chvalčov, hotel Říka → Bystřice pod Hostýnem, autobusová stanice: ok; slots 15:15, real 14:46 15:16; exact / within 3 / all 5 / 6 / 13; 10 min; typed 14

### 125 Valašské Meziříčí-Podhradní Lhota-Bystřice p.Host.

Valašské Meziříčí :40 (15:40, 16:40, 17:40 exact; 13:35 and 14:45 five minutes off) and Bystřice :35 (14:35, 16:35, 17:35; 13:40 and 15:40 five minutes late). Model hour 16:30, all window slots exact. Hourly, 2 buses. The trips alternate between two roads in Valašské Meziříčí (by Křižná and by the railway station): the line takes the station road (coverage exception for Křižná; passing check ONE WAY). The Podhradní Lhota shorts (13:05 / 13:20) are off the pattern; their stops are on the line.

- **125**, every 60, 2 buses, window 16:00-18:00
  - Valašské Meziříčí, autobusová stanice → Bystřice pod Hostýnem, autobusová stanice: ok; slots 16:40 17:40, real 16:40 17:40; exact / within 3 / all 5 / 5 / 10; 48 min; typed 39
  - Bystřice pod Hostýnem, autobusová stanice → Valašské Meziříčí, autobusová stanice: ok; slots 16:35 17:35, real 16:35 17:35; exact / within 3 / all 6 / 6 / 10; 50 min; typed 34

### 941 Bystřice p.Host.-Bystřice p.Host.,Rychlov-Lipová

Two parts. The long Vsetín – Bystřice – Přerov trips: Vsetín 5:40, 9:35, 14:40, 17:35 (to Bystřice only), Přerov 9:50, 15:25, 17:35. Every 480 with two slots each way: Vsetín 9:35 and 14:40 (in the game the 9:35 repeats at 17:35, where the real bus runs to Bystřice; the leg is read at Bystřice so that trip counts), Přerov 15:25 and 17:35. Two buses as in the timetable. The 943941 / 947941 trips are Arriva and Transdev Morava, the local ones Z-Group. Rychlov: Bystřice 14:10 to Rychlov, točna and back 14:21 (also 5:18 / 5:25, 7:10 / 7:15): Rychlov, točna, Amerika, Lidrukov and TON have no other bus, so an every-480 line; Lipová, samoobsluha (two school trips) is a coverage exception.

- **941**, every 480, 2 buses, window 14:00-19:00
  - Vsetín, dopravní terminál → Přerov, autobusové nádraží: ok; slots 14:40 17:35, real 14:40 17:35; exact / within 3 / all 3 / 3 / 4; 100 min; typed 34 339
  - Přerov, autobusové nádraží → Vsetín, dopravní terminál: ok; slots 15:25 17:35, real 15:25 17:35; exact / within 3 / all 2 / 2 / 3; 98 min; typed 34 384
- **941 Rychlov**, every 480, 1 bus, window 13:30-15:30
  - Bystřice pod Hostýnem, autobusová stanice → Bystřice pod Hostýnem, Rychlov, točna: ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 5; 6 min; typed 309
  - Bystřice pod Hostýnem, Rychlov, točna → Bystřice pod Hostýnem, autobusová stanice: ok; slots 14:21, real 14:21; exact / within 3 / all 1 / 1 / 5; 6 min; typed 320

### 942 Holešov-Kostelec u Holešova-Přerov

Holešov – Kostelec – Němčice: Holešov :30 (12:30, 13:35, 14:30, 15:33, 16:30, 17:30, 18:30), Němčice :00 (13:00, 14:00, 15:15, 16:00, 17:00, 19:00); hourly, one bus; model hour set to 16:00, window exact (in 14:00-16:00 the Přerov trips at 14:03 and 15:00 and the late 15:15 fall between the slots). The Přerov trips: Holešov 14:03, 15:00, 17:30, Přerov 14:00, 17:10, 18:25, no repeating minute; exact every 480 with 14:03, 15:00 / 14:00, 17:10. The Holešov 17:30 is the hourly :30 slot (it runs on to Přerov; card), so it is typed once; the 18:25 is off the pattern. Path check: the 17:10 goes by Rymice, Přerovská (named). Přerovsko's 920942 (Přerov – Stará Ves – Kostelec) runs on the same road under the Olomoucký kraj licence.

- **942**, every 60, 1 bus, window 15:30-17:30
  - Holešov, železniční stanice → Němčice, náves: ok; slots 15:30 16:30, real 15:33 16:30; exact / within 3 / all 9 / 10 / 15; 25 min; typed 29
  - Němčice, náves → Holešov, železniční stanice: ok; slots 16:00 17:00, real 16:00 17:00; exact / within 3 / all 8 / 8 / 13; 23 min; typed 59
- **942 Přerov**, every 480, 2 buses, window 13:30-17:30
  - Holešov, železniční stanice → Přerov, autobusové nádraží: ok; slots 14:03 15:00, real 14:03 15:00; exact / within 3 / all 2 / 2 / 6; 43 min; typed 302 359
  - Přerov, autobusové nádraží → Holešov, železniční stanice: ok; slots 14:00 17:10, real 14:00 17:10; exact / within 3 / all 2 / 2 / 6; 43 min; typed 9 299

### 254 Holešov,Žopy,točna-Holešov,,žel.st.-Holešov,Sfinx-Bořenovice,,točna

One bus around Holešov: Žopy at :30 (15:30, 16:29, 17:30; 13:05 and 13:50 earlier), back :41 (15:41, 16:41; 13:16), Bořenovice 14:58 and 17:30, back 14:25, 15:18, 17:41, and two Žopy – Bořenovice trips. Žopy hourly (window 15:00-17:00 exact; its own model hour 13:50-15:50 holds the 13:50 and the Bořenovice trips), one bus; Bořenovice every 480 at the real 14:58 / 15:18, one bus (with the 17:30 / 17:41 it would need two, because the 17:30 takes a 9-minute road and the 14:58 an 18-minute one). Passing check EACH WAY at the railway station: the trips at other minutes. Pooling the two into one bus is the owner's option.

- **254 Žopy**, every 60, 1 bus, window 15:00-17:00
  - Holešov, železniční stanice → Holešov, Žopy, točna: ok; slots 15:30 16:30, real 15:30 16:29; exact / within 3 / all 2 / 3 / 11; 10 min; typed 29
  - Holešov, Žopy, točna → Holešov, železniční stanice: ok; slots 15:41 16:41, real 15:41 16:41; exact / within 3 / all 2 / 2 / 11; 8 min; typed 40
- **254 Bořenovice**, every 480, 1 bus, window 14:30-15:45
  - Holešov, železniční stanice → Bořenovice, točna: ok; slots 14:58, real 14:58; exact / within 3 / all 1 / 1 / 8; 16 min; typed 357
  - Bořenovice, točna → Holešov, železniční stanice: ok; slots 15:18, real 15:18; exact / within 3 / all 1 / 2 / 8; 10 min; typed 377

### 155 Holešov-Ludslavice-Lechotice-Otrokovice

Holešov – Lechotice 14:35, 16:20 (19:05), back 15:25, 16:51 (19:35); Otrokovice 13:10 (to the tyre works) and 13:55 (to Baťov), back 14:22 and 14:25. Lechotice every 480, exact, one bus (the 16:20 arrives 16:50 and leaves 16:51). Otrokovice: the 14:25 from Baťov is the only afternoon bus through Kvítkovice, Zlín-Malenovice, Tečovice, Sazovice and Hostišová, so the line takes it; out at 13:10 by Tlumačov to the tyre works. One bus; the 13:55 and 14:22 off the pattern (their stops on the line). Path check: the 15:25 from Lechotice takes the short road by Zahnašovice, Kameňák (named).

- **155**, every 480, 1 bus, window 14:00-17:30
  - Holešov, železniční stanice → Lechotice: ok; slots 14:35 16:20, real 14:35 16:20; exact / within 3 / all 2 / 2 / 4; 30 min; typed 334 439
  - Lechotice → Holešov, železniční stanice: ok; slots 15:25 16:51, real 15:25 16:51; exact / within 3 / all 2 / 2 / 4; 29 min; typed 384 470
- **155 Otrokovice**, every 480, 1 bus, window 13:00-15:00
  - Holešov, železniční stanice → Otrokovice, pneumatikárna: ok; slots 13:10, real 13:10; exact / within 3 / all 1 / 2 / 2; 39 min; typed 249
  - Otrokovice, Baťov, autobusové nádraží → Holešov, železniční stanice: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 2; 48 min; typed 324

### 161 Velké Těšany-Nová Dědina-Kvasice-Otrokovice

Nearly every trip its own road. The terminus scan shows two buses: (1) Kvasice 13:10 – Nová Dědina 13:19 / 13:20 – Otrokovice, železniční stanice 13:55 / 14:25 – Velké Těšany 15:09 / 15:20 – Kvasice 15:32, and that bus leaves Kvasice 15:45 as 265 to Hulín and back (16:10): at Kvasice 161 only arrives and 265 only leaves. One line 161 + 265 every 480, all exact. (2) Otrokovice, Baťov 13:45 – Nová Dědina 14:13 / 14:15 – Baťov 14:42 / 15:02 – Nová Dědina 15:22 / 15:25 – Kvasice: the 14:15 and 15:02 (the only bus to Bělov) as 161 Bělov every 480, one bus. Step 4 FEWER on Kvasice → Nová Dědina: the 14:03 and 15:14 are the second bus passing Kvasice.

- **161 + 265**, every 480, 1 bus, window 13:00-16:30
  - Kvasice, náměstí → Nová Dědina, točna: FEWER; slots 13:10, real 13:10 14:03 15:14; exact / within 3 / all 1 / 1 / 7; 9 min; typed 249
  - Nová Dědina, točna → Otrokovice, železniční stanice: ok; slots 13:20, real 13:20; exact / within 3 / all 1 / 1 / 1; 35 min; typed 259
  - Otrokovice, železniční stanice → Bařice-Vel.Těšany, Vel.Těšany, točna: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 1; 44 min; typed 324
  - Bařice-Vel.Těšany, Vel.Těšany, točna → Kvasice, náměstí: ok; slots 15:20, real 15:20; exact / within 3 / all 1 / 1 / 1; 12 min; typed 379
  - Kvasice, náměstí → Hulín, náměstí: ok; slots 15:45, real 15:45; exact / within 3 / all 1 / 1 / 1; 21 min; typed 404
  - Hulín, náměstí → Kvasice, náměstí: ok; slots 16:10, real 16:10; exact / within 3 / all 1 / 1 / 1; 18 min; typed 429
- **161 Bělov**, every 480, 1 bus, window 14:00-15:30
  - Nová Dědina, točna → Otrokovice, Baťov, autobusové nádraží: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 2; 27 min; typed 314
  - Otrokovice, Baťov, autobusové nádraží → Nová Dědina, točna: ok; slots 15:02, real 15:02; exact / within 3 / all 1 / 1 / 2; 20 min; typed 361

### 265 Kroměříž-Hulín-Míškovice-Tlumačov-Kvasice

In the afternoon Hulín – Záhlinice and back (13:50 / 14:00) and Kvasice – Hulín and back (15:45 / 16:10). At Hulín the 250 short from Holešov arrives 13:49 and goes back 14:10; 265 leaves 13:50 and is back 14:06: the 250 bus runs it. One line 250 + 265 every 480, one bus, all exact. Step 4 FEWER on its 250 legs: the other trips there are 250's own Kroměříž buses. The Kvasice trips are on the card of 161.

- **250 + 265**, every 480, 1 bus, window 13:00-14:30
  - Holešov, železniční stanice → Hulín, náměstí: FEWER; slots 13:30, real 13:25 13:30 13:55 14:25; exact / within 3 / all 1 / 1 / 14; 19 min; typed 269
  - Hulín, náměstí → Hulín, Záhlinice, rest.: ok; slots 13:50, real 13:50; exact / within 3 / all 1 / 1 / 3; 9 min; typed 289
  - Hulín, Záhlinice, rest. → Hulín, náměstí: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 2; 6 min; typed 299
  - Hulín, náměstí → Holešov, železniční stanice: FEWER; slots 14:10, real 13:14 13:54 14:10 14:14; exact / within 3 / all 1 / 1 / 16; 21 min; typed 309

### 253 Kostelec u Holešova-Hulín-Kroměříž

Not modelled: ten trips a day, in the afternoon 14:45 / 15:24 and 16:10; every stop is on 150, 250 and 942.


### 263 Kroměříž-Bařice-Velké Těšany-Lubná

Kroměříž 13:00, 13:50, 15:10, 16:10, 17:37; Lubná 13:36, 14:25, 15:47, 18:11: about hourly, no repeating minute (every 60 fails in every two-hour window; every 80 hits two trips). Exact every 480, four slots each way, two buses as in the timetable. The 13:42 Kroměříž – Trávnické zahrádky – Karolín is the 264 bus (card of 264); the Kvasice – Karolín trips 17:05 and 19:04 are the same bus.

- **263**, every 480, 2 buses, window 12:50-18:30
  - Kroměříž, autobusové nádraží → Lubná: ok; slots 13:00 13:50 15:10 16:10, real 13:00 13:50 15:10 16:10 17:37; exact / within 3 / all 4 / 4 / 11; 31 min; typed 239 289 369 429
  - Lubná → Kroměříž, autobusové nádraží: ok; slots 13:36 14:25 15:47 18:11, real 13:36 14:25 15:47 18:11; exact / within 3 / all 4 / 4 / 9; 26 min; typed 70 275 324 406

### 264 Kroměříž-Kvasice-Bělov-Karolín-Lubná

Karolín: 263 only arrives (14:23, 17:27, 19:19) and 264 leaves one minute later (14:24, 19:20); at Kvasice 264 arrives 16:45 and 19:00 and 263 leaves 17:05 and 19:04. One bus runs both. One line 263 + 264 every 480: Kroměříž 13:42 (263, through Jiráskova and Trávnické zahrádky, which only it serves), Karolín 14:24, Kroměříž 14:55, Karolín 15:22 — the bus back in Kroměříž at 15:50. One bus, all exact. The 16:10 and the Kvasice trips are off the pattern.

- **263 + 264**, every 480, 1 bus, window 13:30-16:00
  - Kroměříž, autobusové nádraží → Karolín, točna: ok; slots 13:42, real 13:42; exact / within 3 / all 1 / 1 / 1; 41 min; typed 281
  - Karolín, točna → Kroměříž, autobusové nádraží: ok; slots 14:24, real 14:24; exact / within 3 / all 1 / 1 / 3; 28 min; typed 323
  - Kroměříž, autobusové nádraží → Karolín, točna: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 1 / 4; 25 min; typed 354
  - Karolín, točna → Kroměříž, autobusové nádraží: ok; slots 15:22, real 15:22; exact / within 3 / all 1 / 1 / 2; 28 min; typed 381

### 271 Kroměříž-Kostelany

Kroměříž 13:45, 15:00, 16:00, 17:05, Kostelany 14:20, 16:30, 17:35: 4 out, 3 back. One bus runs 13:45 / 14:20 / 15:00 / 16:30 / 17:05 / 17:35 (it waits at Kostelany 15:30-16:30); the 16:00 is a second bus that stays there. Exact every 480 with three slots each way, one bus.

- **271**, every 480, 1 bus, window 13:30-18:00
  - Kroměříž, autobusové nádraží → Kostelany: ok; slots 13:45 15:00 17:05, real 13:45 15:00 16:00 17:05; exact / within 3 / all 3 / 3 / 9; 28 min; typed 4 284 359
  - Kostelany → Kroměříž, autobusové nádraží: ok; slots 14:20 16:30 17:35, real 14:20 16:30 17:35; exact / within 3 / all 3 / 3 / 8; 26 min; typed 34 319 449

### 270 Kroměříž-Zdounky-Střílky-Koryčany

Kroměříž 13:00, 14:08, 15:05, 15:45, 16:50, 17:50, Koryčany 14:25, 15:08, 16:30, 17:28: six out, four back — buses going home to Koryčany. At the rate towards Kroměříž: four each way, every 480, exact. The two dropped from Kroměříž are the 15:05 and 17:50 (with them out the waits need a fourth bus). Step 4 FEWER from Kroměříž is those two. Paths: out by Soběsuky, Olšina and Chvalnov, škola as the 15:45 and 16:50 (the 13:00 by Milovice, the 14:08 straight); back straight (the 17:28 by Soběsuky). Three buses.

- **270**, every 480, 3 buses, window 12:50-18:00
  - Kroměříž, autobusové nádraží → Koryčany, náměstí: FEWER; slots 13:00 14:08 15:45 16:50, real 13:00 14:08 15:05 15:45 16:50 17:50; exact / within 3 / all 5 / 5 / 15; 54 min; typed 239 307 404 469
  - Koryčany, náměstí → Kroměříž, autobusové nádraží: ok; slots 14:25 15:08 16:30 17:28, real 14:25 15:08 16:30 17:28; exact / within 3 / all 4 / 5 / 14; 54 min; typed 27 324 367 449

### 272 Kroměříž-Zdounky-Zborovice-Morkovice-Slížany

Kroměříž – Zdounky – Divoky 13:30, 14:55, 16:20; only the 15:39 comes back from Divoky to Kroměříž, the 14:07 and 16:56 end at Zdounky. The 14:55 / 15:39 round trip every 480, one bus. The local trips: Morkovice 13:12 – Medlov – Zborovice – Zdounky and Zdounky 14:25 back to Morkovice (the only afternoon bus through Medlov) as 272 Morkovice every 480, one bus. The Zdounky 14:25 bus reaches Morkovice 14:47 and runs on at 14:50 as 280 to Pačlavice (M row): once a day, a sentence on the card of 280. Dřínov – Srnov and Dřínov – Počenice are run by the 933 bus (card of 933). Passing check EACH WAY at Zdounky: the other school trips (13:40, 14:07, 15:30, 16:00, 16:25), no repeating minute.

- **272**, every 480, 1 bus, window 14:30-16:30
  - Kroměříž, autobusové nádraží → Zdounky, Divoky: ok; slots 14:55, real 14:55 16:20; exact / within 3 / all 1 / 1 / 5; 36 min; typed 354
  - Zdounky, Divoky → Kroměříž, autobusové nádraží: ok; slots 15:39, real 15:39; exact / within 3 / all 1 / 1 / 2; 32 min; typed 398
- **272 Morkovice**, every 480, 1 bus, window 13:00-15:00
  - Zdounky, náměstí → Morkovice-Slížany, Morkovice, náměstí: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 2; 22 min; typed 324
  - Morkovice-Slížany, Morkovice, náměstí → Zdounky, náměstí: ok; slots 13:12, real 13:12; exact / within 3 / all 1 / 1 / 2; 26 min; typed 251

### 273 Kroměříž-Rataje-Litenčice-Kunkovice

Kroměříž – Rataje 13:50, 14:30, 17:40, back 14:13, 15:10, 18:00: one bus, exact every 480 (the 14:30 leaves the minute the 14:13 arrives). The long road to Zdounky, Troubky, Litenčice, Nítkovice and Kunkovice: out 14:52, 15:05, 15:55, 16:45, 18:30, back 14:27, 15:37, 17:05 from three different villages; the Kroměříž 15:55 / Kunkovice 17:05 round covers every stop, every 480. Passing check EACH WAY at Zdounky, Nětčice: the other school trips, ending at Zdounky, Zdislavice, Nítkovice and Zborovice, no repeating minute. Rataje (village) and Litenčice, Strabenice are coverage exceptions.

- **273 Rataje**, every 480, 1 bus, window 13:30-18:30
  - Kroměříž, autobusové nádraží → Rataje, točna: ok; slots 13:50 14:30 17:40, real 13:50 14:30 17:40; exact / within 3 / all 3 / 3 / 4; 17 min; typed 39 289 329
  - Rataje, točna → Kroměříž, autobusové nádraží: ok; slots 14:13 15:10 18:00, real 14:13 15:10 18:00; exact / within 3 / all 4 / 4 / 4; 17 min; typed 59 312 369
- **273**, every 480, 1 bus, window 15:30-18:00
  - Kroměříž, autobusové nádraží → Kunkovice: ok; slots 15:55, real 15:55; exact / within 3 / all 1 / 1 / 4; 68 min; typed 414
  - Kunkovice → Kroměříž, autobusové nádraží: ok; slots 17:05, real 17:05; exact / within 3 / all 1 / 1 / 5; 50 min; typed 4

### 981 Kroměříž-Vyškov-Brno

Two buses, each about every 90 minutes: Kroměříž 12:45, 14:10, 15:45, 16:45, Vyškov 12:55, 14:25, 15:25, 16:55, 17:55. From Kroměříž every 60 at :45 would pass alone, but no hourly minute passes from Vyškov; exact every 480 with four slots each way (6 exact over the day each way), two buses. The 14:25 and 15:25 from Vyškov also call at Ivanovice, Fischer and Kojetín, Popůvky (path check; coverage exceptions).

- **981**, every 480, 2 buses, window 12:30-18:30
  - Kroměříž, autobusové nádraží → Vyškov, autobusové nádraží: ok; slots 12:45 14:10 15:45 16:45, real 12:45 14:10 15:45 16:45; exact / within 3 / all 6 / 6 / 13; 55 min; typed 224 309 404 464
  - Vyškov, autobusové nádraží → Kroměříž, autobusové nádraží: ok; slots 14:25 15:25 16:55 17:55, real 12:55 14:25 15:25 16:55 17:55; exact / within 3 / all 6 / 6 / 14; 51 min; typed 54 324 384 474

### 931 Kroměříž-Kojetín-Prostějov

Kroměříž – Kojetín 13:35 and 14:55, back 14:05 and 15:22: 80 minutes apart, so every 80 (window exact, one bus). Prostějov 14:40 out, 17:50 back (Prostějovsko's 780931 runs the same road): every 480, one bus. The Bojanovice trips back (13:32, 14:25) are the 280 buses (card of 280). Bezměrov, náves (school trips 14:05 / 14:25) is a coverage exception.

- **931**, every 80, 1 bus, window 13:30-15:30
  - Kroměříž, autobusové nádraží → Kojetín, železniční stanice: ok; slots 13:35 14:55, real 13:35 14:55; exact / within 3 / all 2 / 2 / 5; 26 min; typed 34
  - Kojetín, železniční stanice → Kroměříž, autobusové nádraží: ok; slots 14:05 15:25, real 14:05 15:22; exact / within 3 / all 1 / 2 / 5; 25 min; typed 64
- **931 Prostějov**, every 480, 1 bus, window 14:00-19:00
  - Kroměříž, autobusové nádraží → Prostějov, autobusová stanice: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 3; 60 min; typed 339
  - Prostějov, autobusová stanice → Kroměříž, autobusové nádraží: ok; slots 17:50, real 17:50; exact / within 3 / all 1 / 1 / 3; 57 min; typed 49

### 290 Kroměříž-Chropyně-Záříčí

One bus going round every 50 to 60 minutes: Kroměříž 14:50, 15:50, 16:45, 17:35, 18:30; Záříčí 15:20, 16:15, 17:10, 18:00, 19:10. No interval passes Step 4 with an exact minute; hourly at the real rate, Kroměříž :50 and Záříčí :15 (window 15:00-17:00), approximate: the 16:45 and 17:10 are 5 minutes off (Step 4 EMPTY both ways). Every 480 with the five real round trips would be exact, but uses the longest interval where the trips run hourly. Passing check EACH WAY at Záříčí: the 13:00 / 13:25 and the drifted evening trips. Plučisko (only 290): the 12:10 / 12:40 and 14:05 / 14:32, exact every 480, one bus.

- **290**, every 60, 1 bus, window 15:00-17:00
  - Kroměříž, autobusové nádraží → Záříčí, obecní úřad: EMPTY; slots 15:50 16:50(-), real 15:15 15:50 16:45; exact / within 3 / all 2 / 2 / 13; 23 min; typed 49
  - Záříčí, obecní úřad → Kroměříž, autobusové nádraží: EMPTY; slots 15:15(-) 16:15, real 15:20 16:15; exact / within 3 / all 2 / 3 / 12; 22 min; typed 14
- **290 Plučisko**, every 480, 1 bus, window 12:00-15:00
  - Kroměříž, autobusové nádraží → Záříčí, Plučisko: ok; slots 12:10 14:05, real 12:10 14:05; exact / within 3 / all 2 / 2 / 3; 26 min; typed 189 304
  - Záříčí, Plučisko → Kroměříž, autobusové nádraží: ok; slots 12:40 14:32, real 12:40 14:32; exact / within 3 / all 2 / 2 / 3; 28 min; typed 219 331

### 940 Kroměříž-Kyselovice-Chropyně-Přerov

Kroměříž – Přerov 12:15, 15:15, back 12:45, 15:05, 16:05: exact every 480 with 12:15, 15:15 / 12:45, 16:05, two buses; the 15:05 off. Chropyně school trips 13:40, 14:45, 16:30, back 14:13: the 13:40 / 14:13 pair covers Kyselovice, Chropyňská and Chropyně, hájovna (only 940), every 480, one bus. The evening Kyselovice shorts (17:30, 18:30, 19:45; back 17:50, 18:55) stop only where the Přerov line does: listed (Step 8). Passing check EACH WAY at Žalkovice: those shorts and the Přerov 13:15 / 14:15. Přerovsko's 920940 runs Přerov – Chropyně – Kojetín under the Olomoucký kraj licence.

- **940**, every 480, 2 buses, window 12:00-16:45
  - Kroměříž, autobusové nádraží → Přerov, autobusové nádraží: ok; slots 12:15 15:15, real 12:15 15:15; exact / within 3 / all 2 / 2 / 3; 34 min; typed 194 374
  - Přerov, autobusové nádraží → Kroměříž, autobusové nádraží: ok; slots 12:45 16:05, real 12:45 15:05 16:05; exact / within 3 / all 2 / 2 / 4; 38 min; typed 224 424
- **940 Chropyně**, every 480, 1 bus, window 13:15-15:00
  - Kroměříž, autobusové nádraží → Chropyně, ZŠ Fučíkova: ok; slots 13:40, real 13:40 14:45; exact / within 3 / all 1 / 1 / 5; 32 min; typed 279
  - Chropyně, ZŠ Fučíkova → Kroměříž, autobusové nádraží: ok; slots 14:13, real 14:13; exact / within 3 / all 1 / 1 / 2; 32 min; typed 312

### 283 Morkovice-Slížany-Střílky-Koryčany

Morkovice 14:15 to Koryčany, závod, Koryčany 15:35 back to Morkovice (one bus; the 16:50 ends at Střílky). Every 480, exact. Koryčany – Blišice: 12:30 / 12:35 and the 14:20 from Střílky through Koryčany at 14:28 to Blišice, back 14:35: every 120, the interval of the two trips, one bus.

- **283**, every 480, 1 bus, window 14:00-16:30
  - Morkovice-Slížany, Morkovice, železniční stanice → Koryčany, závod: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 1; 50 min; typed 314
  - Koryčany, náměstí → Morkovice-Slížany, Morkovice, železniční stanice: ok; slots 15:35, real 15:35; exact / within 3 / all 1 / 1 / 1; 49 min; typed 394
- **283 Blišice**, every 120, 1 bus, window 12:00-15:00
  - Koryčany, náměstí → Koryčany, Blišice: ok; slots 12:30 14:30, real 12:30 14:28; exact / within 3 / all 1 / 2 / 5; 4 min; typed 89
  - Koryčany, Blišice → Koryčany, náměstí: ok; slots 12:35 14:35, real 12:35 14:35; exact / within 3 / all 2 / 2 / 6; 4 min; typed 94

### 280 Kroměříž-Věžky-Morkovice-Slížany-Pačlavice

Kroměříž – Morkovice shorts 13:40, 14:10, 14:40, 16:40, back 14:07, 14:28, 15:26, 17:20: exact every 480 with four slots each way (three buses). To Pačlavice, Lhota: out 15:05, 15:40, 16:00, 17:15, 18:20, back 16:00, 16:43, 18:05, 19:10: at the rate back, four each way, exact every 480, three buses; the 15:40 off. Kroměříž – Zlobice, Bojanovice: 280 only arrives (13:28, 14:20) and 931 only leaves (13:32, 14:25): one bus, the line 280 + 931 every 480. Morkovice – Pačlavice shuttles (12:50, 13:32, 13:55, 14:15, 14:50, 15:12) and the 12:55 / 14:50 Dřínov trips: no repeating minute, stops on the lines (passing check EACH WAY at Prasklice). Path check: the 16:00 goes round by Zlobice, škola and Bojanovice, the 16:43 back by Osíčany and Prasklice (named). Step 4 FEWER on the Lhota leg: the 15:40.

- **280**, every 480, 3 buses, window 14:30-19:30
  - Kroměříž, autobusové nádraží → Pačlavice, Lhota: ok; slots 15:05 16:00 17:15 18:20, real 15:05 15:40 16:00 17:15 18:20; exact / within 3 / all 4 / 4 / 12; 50 min; typed 14 79 364 419
  - Pačlavice, Lhota → Kroměříž, autobusové nádraží: ok; slots 16:00 16:43 18:05 19:10, real 16:00 16:43 18:05 19:10; exact / within 3 / all 5 / 5 / 9; 40 min; typed 64 129 419 462
- **280 Morkovice**, every 480, 3 buses, window 13:30-17:30
  - Kroměříž, autobusové nádraží → Morkovice-Slížany, Morkovice, náměstí: ok; slots 13:40 14:10 14:40 16:40, real 13:40 14:10 14:40 16:40; exact / within 3 / all 5 / 5 / 8; 34 min; typed 279 309 339 459
  - Morkovice-Slížany, Morkovice, náměstí → Kroměříž, autobusové nádraží: ok; slots 14:07 14:28 15:26 17:20, real 14:07 14:28 15:26 17:20; exact / within 3 / all 4 / 4 / 9; 28 min; typed 19 306 327 385
- **280 + 931**, every 480, 1 bus, window 13:00-15:00
  - Kroměříž, autobusové nádraží → Zlobice, Bojanovice: ok; slots 13:10 14:00, real 13:10 14:00 14:50; exact / within 3 / all 2 / 2 / 4; 20 min; typed 249 299
  - Zlobice, Bojanovice → Kroměříž, autobusové nádraží: ok; slots 13:32 14:25, real 13:32 14:25; exact / within 3 / all 2 / 2 / 3; 20 min; typed 271 324

### 933 Morkovice-Slížany-Dřínov-Věžky,Vlčí Doly

One bus around Morkovice: 13:25 to Uhřice and back 13:32, 13:44 to Slížany and back 13:50, 14:15 to Dřínov (14:32), where it leaves the same minute as 272 to Dřínov, dvůr Srnov and back (14:43 / 14:52); 15:45 to Dřínov (16:07), on at 16:08 as 272 to Počenice (16:20); 16:37 to Uhřice and back 16:45. At Dřínov 933 only arrives and 272 leaves at 0 and 1 minutes, twice. One circuit every 480 with all its real trips; the two runs back to Morkovice (Dřínov 14:52 → 15:45 and Počenice 16:20 → 16:37) are empty, as the timetable has nothing for them. The other reading (the bus waits at Dřínov and leaves at 15:30 as 272 to Zdounky, and the 15:45 is the 280 bus from Pačlavice 15:25) fits the minutes as well; plates would tell.

- **933 + 272**, every 480, 1 bus, window 13:00-17:00
  - Morkovice-Slížany, Morkovice, náměstí → Uhřice: ok; slots 13:25, real 13:25 14:15; exact / within 3 / all 1 / 1 / 3; 7 min; typed 264
  - Uhřice → Morkovice-Slížany, Morkovice, náměstí: ok; slots 13:32, real 13:32; exact / within 3 / all 1 / 1 / 4; 8 min; typed 271
  - Morkovice-Slížany, Morkovice, náměstí → Morkovice-Slížany, Slížany, točna: ok; slots 13:44, real 13:44 15:45; exact / within 3 / all 1 / 1 / 4; 5 min; typed 283
  - Morkovice-Slížany, Slížany, točna → Morkovice-Slížany, Morkovice, náměstí: ok; slots 13:50, real 13:50; exact / within 3 / all 1 / 1 / 5; 5 min; typed 289
  - Morkovice-Slížany, Morkovice, náměstí → Dřínov: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 2; 17 min; typed 314
  - Dřínov → Dřínov, dvůr Srnov točna: not timed (the bus runs on as 272)
  - Dřínov, dvůr Srnov točna → Dřínov: ok; slots 14:43, real 14:43 16:31; exact / within 3 / all 1 / 1 / 4; 9 min; typed 342
  - Dřínov → Morkovice-Slížany, Morkovice, náměstí: not timed (empty, no stops on the way)
  - Morkovice-Slížany, Morkovice, náměstí → Dřínov: ok; slots 15:45, real 15:45; exact / within 3 / all 1 / 1 / 2; 22 min; typed 404
  - Dřínov → Počenice-Tetětice, Počenice: not timed (the bus runs on as 272)
  - Počenice-Tetětice, Počenice → Morkovice-Slížany, Morkovice, náměstí: not timed (empty, no stops on the way)
  - Morkovice-Slížany, Morkovice, náměstí → Uhřice: ok; slots 16:37, real 15:45 16:37; exact / within 3 / all 1 / 1 / 3; 7 min; typed 456
  - Uhřice → Morkovice-Slížany, Morkovice, železniční stanice: ok; slots 16:45, real 13:32 16:45; exact / within 3 / all 1 / 1 / 5; 4 min; typed 464

### 945 Rajnochovice-Podhradní Lhota-Všechovice

One bus all day in the Rajnochovice valley. Its 15:12 – 16:55 sequence (Košovy, Rosošná, Všechovice and back) as one circuit every 120, all six entries exact, one bus. Passing check EACH WAY at Rajnochovice, u kapličky: the bus's other rounds at other minutes.

- **945**, every 120, 1 bus, window 15:00-17:00
  - Podhradní Lhota, železniční stanice → Rajnochovice, Košovy: ok; slots 15:12, real 15:12; exact / within 3 / all 1 / 1 / 7; 13 min; typed 11
  - Rajnochovice, Košovy → Podhradní Lhota, železniční stanice: ok; slots 15:25, real 15:25; exact / within 3 / all 1 / 1 / 7; 12 min; typed 24
  - Podhradní Lhota, železniční stanice → Rajnochovice, Rosošná: ok; slots 15:42, real 15:42; exact / within 3 / all 2 / 2 / 10; 8 min; typed 41
  - Rajnochovice, Rosošná → Všechovice, autobusová stanice: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 3; 18 min; typed 49
  - Všechovice, autobusová stanice → Rajnochovice, Rosošná: ok; slots 16:10, real 16:10; exact / within 3 / all 1 / 1 / 4; 16 min; typed 69
  - Rajnochovice, Rosošná → Podhradní Lhota, železniční stanice: ok; slots 16:47, real 16:47; exact / within 3 / all 1 / 3 / 9; 8 min; typed 106

### 946 Bystřice p.Host.-Všechovice-Kelč

Bystřice 12:25 and 15:00 to Kelč, back 13:00 and 15:40 (and 16:00 to Provodovice): one bus; exact every 480, two slots each way. The 12:25 goes round by Býškovice (path check, named).

- **946**, every 480, 1 bus, window 12:00-16:00
  - Bystřice pod Hostýnem, autobusová stanice → Kelč, autobusová stanice: ok; slots 12:25 15:00, real 12:25 15:00; exact / within 3 / all 2 / 2 / 3; 34 min; typed 204 359
  - Kelč, autobusová stanice → Bystřice pod Hostýnem, autobusová stanice: ok; slots 13:00 15:40, real 13:00 15:40; exact / within 3 / all 2 / 2 / 3; 31 min; typed 239 399

### 950 Bystřice p.Host.-Býškovice-Hranice

Read from the detour version (13 Dec 2026 – 30 Apr 2027). Bystřice 14:40 (14:37 from the railway station) and 15:05 to Hranice, back 15:25 and 17:10: two buses (the 15:05 bus does Hranice – Býškovice and back in between). Exact every 480. Přerovsko's 920950 runs Hranice – Bystřice under the Olomoucký kraj licence.

- **950**, every 480, 2 buses, window 14:30-17:30
  - Bystřice pod Hostýnem, autobusová stanice → Hranice, autobusová stanice: ok; slots 14:40 15:05, real 14:40 15:05; exact / within 3 / all 2 / 2 / 3; 40 min; typed 339 364
  - Hranice, autobusová stanice → Bystřice pod Hostýnem, autobusová stanice: ok; slots 15:25 17:10, real 15:25 17:10; exact / within 3 / all 2 / 2 / 3; 39 min; typed 9 384

### MHD Kroměříž 4 Linka č.4: Nádraží - Oskol,Spáčilova - Slovan,Vrobelova - Nemocnice,parkoviště - Lindovka - Milíčovo náměstí - Nádraží

In 12:00-16:00 the loop runs on the hour round by Vážany, Kazimíra Rudého and Lutopecká (41 minutes) and at half past straight (30 minutes); from 15:55 the minutes drift (15:55, 16:20, 16:45, 17:05, 17:46). Each its own line every 60 with one bus (as one line the 0-minute change at 15:00 would need three); window 13:30-16:00, all exact. Kazimíra Rudého and Lutopecká are only on 4 and 6.

- **MHD Kroměříž 4**, every 60, 1 bus, window 13:30-16:00
  - Kroměříž, Nádraží → Kroměříž, Nádraží: ok; slots 13:30 14:30 15:30, real 13:30 14:30 15:30; exact / within 3 / all 4 / 5 / 15; 30 min; typed 29
- **MHD Kroměříž 4 Vážany**, every 60, 1 bus, window 13:30-16:00
  - Kroměříž, Nádraží → Kroměříž, Nádraží: ok; slots 14:00 15:00, real 14:00 15:00; exact / within 3 / all 2 / 3 / 3; 41 min; typed 59

### MHD Kroměříž 6 Linka č.6: Nádraží - Milíčovo náměstí - Lindovka - Nemocnice,parkoviště - Slovan,Vrobelova - Oskol,Spáčilova - Nádraží

About every 30 (12:20 – 18:56) at drifting minutes. No every-30 minute passes Step 4 with an exact hit; every 120 with four slots at the real 15:50, 16:15, 16:45, 17:20 is exact in the window (and at 13:50, 14:45); two buses. The 17:00 and the trips round by Vážany are off the pattern (passing check ONE WAY at Vážany).

- **MHD Kroměříž 6**, every 120, 2 buses, window 15:30-17:30
  - Kroměříž, Nádraží → Kroměříž, Nádraží: ok; slots 15:50 16:15 16:45 17:20, real 15:50 16:15 16:45 17:00 17:20; exact / within 3 / all 10 / 11 / 35; 30 min; typed 19 49 74 104

### MHD Kroměříž 7 Linka č.7: Nádraží - Milíčovo náměstí - Slovan,Vrobelova - Nemocnice - Výzkumný ústav

Station 12:53, 13:41, 14:21, 14:50, 15:21, 16:00; Výzkumný ústav 13:15, 14:05, 14:44, 15:14, 15:50, 16:23; nothing later. No interval fits; the six real round trips exact every 480, two buses. Every 30 at :20 / :50 fails (16:00).

- **MHD Kroměříž 7**, every 480, 2 buses, window 12:30-16:30
  - Kroměříž, Nádraží → Kroměříž, Výzkumný ústav: ok; slots 12:53 13:41 14:21 14:50 15:21 16:00, real 12:53 13:41 14:21 14:50 15:21 16:00; exact / within 3 / all 6 / 7 / 11; 19 min; typed 232 280 320 349 380 419
  - Kroměříž, Výzkumný ústav → Kroměříž, Nádraží: ok; slots 13:15 14:05 14:44 15:14 15:50 16:23, real 13:15 14:05 14:44 15:14 15:50 16:23; exact / within 3 / all 6 / 6 / 13; 22 min; typed 254 304 343 373 409 442

### MHD Kroměříž 1 Linka č.1: Nádraží - Milíčovo náměstí - Nemocnice - Výzkumný ústav

Not modelled: four morning trips only; stops on 7, 4 and 6.


### MHD Kroměříž 2 Linka č.2: Nádraží - Dolní Zahrady,Ovocná - Bílany,točna

Station 13:19, 14:01, 15:40, Bílany 13:35, 14:25, 15:48. Bílany, točna and Jožky Silného have only this line. The 13:19 / 13:35 and 14:01 / 14:25 exact every 480, one bus; the 15:40 / 15:48 take the short road and would need a second bus. The 14:25 goes back round by Dolní Zahrady (path check, named).

- **MHD Kroměříž 2**, every 480, 1 bus, window 13:00-15:00
  - Kroměříž, Nádraží → Kroměříž, Bílany, točna: ok; slots 13:19 14:01, real 13:19 14:01; exact / within 3 / all 2 / 2 / 4; 13 min; typed 258 300
  - Kroměříž, Bílany, točna → Kroměříž, Nádraží: ok; slots 13:35 14:25, real 13:35 14:25; exact / within 3 / all 2 / 2 / 4; 10 min; typed 274 324

### MHD Kroměříž 3 Linka č.3: Nádraží - Oskol,Spáčilova - Milíčovo náměstí - Nemocnice,parkoviště - Vážany,za přejezdem

Station 13:10, 14:10, Vážany 13:35, 14:37: hourly, nothing after 14:37 (also 5:14 – 11:00). Hourly in 13:00-15:00, exact, one bus. Bělidla, Kotojedská and Vážany, domov důchodců and za přejezdem have only this line.

- **MHD Kroměříž 3**, every 60, 1 bus, window 13:00-15:00
  - Kroměříž, Nádraží → Kroměříž, Vážany, za přejezdem: ok; slots 13:10 14:10, real 13:10 14:10; exact / within 3 / all 3 / 3 / 5; 24 min; typed 9
  - Kroměříž, Vážany, za přejezdem → Kroměříž, Nádraží: ok; slots 13:35 14:35, real 13:35 14:37; exact / within 3 / all 1 / 4 / 5; 28 min; typed 34

### MHD Kroměříž 5 Linka č.5: Nádraží - Hulínská,Magneton - Kaplanova,Plastika - Horní Zahrady,točna

Horní Zahrady every two hours (station 13:44, 15:42, 17:57; back 13:59, 16:07, 18:10) and short trips to Kaplanova, Plastika and Na Sádkách. Every 120 at the real 15:42 / 16:07, one bus. Passing check EACH WAY at the station: the short trips, whose stops are on the line or on 290.

- **MHD Kroměříž 5**, every 120, 1 bus, window 15:00-17:00
  - Kroměříž, Nádraží → Kroměříž, Horní Zahrady, točna: ok; slots 15:42, real 15:42; exact / within 3 / all 1 / 2 / 7; 9 min; typed 41
  - Kroměříž, Horní Zahrady, točna → Kroměříž, Nádraží: ok; slots 16:07, real 16:07; exact / within 3 / all 1 / 3 / 7; 11 min; typed 66

### MHD Kroměříž 8 Linka č.8: Nádraží - Dolní Zahrady,Ovocná - Dolní Zahrady,točna

To the točna 13:38, 14:28, 16:37, 18:34 (back 13:52, 14:42, 16:56, 18:48) and to Ovocná 12:40, 15:07, 15:41, 16:15, 17:32, 19:30. One bus. The točna trips exact every 480; the Ovocná shorts stop only where the line does (Step 8, listed; passing check EACH WAY at Tržiště).

- **MHD Kroměříž 8**, every 480, 1 bus, window 13:00-19:00
  - Kroměříž, Nádraží → Kroměříž, Dolní Zahrady, točna: ok; slots 13:38 14:28 16:37 18:34, real 13:38 14:28 16:37 18:34; exact / within 3 / all 4 / 5 / 8; 7 min; typed 93 277 327 456
  - Kroměříž, Dolní Zahrady, točna → Kroměříž, Nádraží: ok; slots 13:52 14:42 16:56 18:48, real 13:52 14:42 16:56 18:48; exact / within 3 / all 4 / 4 / 8; 8 min; typed 107 291 341 475

### Not modelled

- 253: Ten trips a day Kroměříž – Hulín – Pravčice – Němčice – Kostelec u Holešova – Roštění (afternoon: Kroměříž, Milíčovo náměstí 14:45, back 15:24; Kroměříž 16:10 to Roštění). Every stop is on 150 and 250 (Kroměříž – Hulín – Pravčice) and on 942 (Němčice – Kostelec – Roštění).
- 775001: MHD Kroměříž 1: four morning trips (5:20 to 7:02), none in the afternoon; every stop is on lines 7, 4 and 6.
- Short trips listed under their lines (Step 8): 940 Kroměříž – Kyselovice (evening), MHD 8 to Ovocná, MHD 5 to Kaplanova and Na Sádkách, 125 to Podhradní Lhota.

## Found in the data

- Several lines are run by two to four operators, each under its own licence with its own trips: 250 (Z-Group, Arriva, Transdev Morava), 251, 942, 141, 150 (Z-Group, Arriva), 125 (Z-Group, Transdev Morava, TQM), 941 (Z-Group, Arriva, Transdev Morava). Each is one line here.
- Three stops are spelled differently in the town and the regional JDFs and are merged as one stop (`stop_name_fixed`): Kroměříž, Havlíčkova točna; Kroměříž, Hulínská Magneton; Kroměříž, Vážany, hotel Hvězda. `terminus_alias` is empty: the town station (Kroměříž, Nádraží) and the bus station (Kroměříž, autobusové nádraží) stay two stops.
- 950 is read from its detour version (to 30 Apr 2027), which wins by the version rule. The Kroměříž town lines' versions run to 31 Mar 2027.
- 771983 Morkovice – Pačlavice – Vyškov (Z-Group, 4 trips on 15 Dec) is on the Vyškovsko sheet in the plan (32 of its stop calls in okres Vyškov, 16 here).

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Plates: there is no vehicle source yet. Worth checking first: which bus runs 933 after Dřínov 14:52, the Morkovice – Pačlavice shuttle, and whether the Holešov 250 / 251 / 942 / 254 buses swap at the railway station.
- Whether any bus line here is already in the save: `data/built.json` has no Kroměřížsko sheet, and the save export of 2 Dec 2026 in the working folder lists rail lines only.
- Guaranteed connections and timed hubs; stands.
- The sheet page: 04_roster and 06_render were not run.

# Method check, Velkomeziříčsko · Bystřicko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. Every licence of `scope.json` was read from the version valid on the day; the trip counts equal `scope.json` (116 = 841116 + 842116, 133 = 841133 + 842133 counted together). 841109 has two versions valid on the same dates: 7706.zip is read (`config.jdf.prefer_inner`; 13321.zip is the same without the school trip 3). Read with the lines here although the plan has them on Žďársko: 842101 (ZDAR half of the town line 101) and 844109 (ČSAD AUTOBUSY České Budějovice half of 109). 849124 (Blanensko) is read for the through buses of 124 (`scope.json` partner). Every trip of the day also runs on Mon 14 – Fri 18 Dec and on 12 – 13 Jan 2027 (no day-specific trip). Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 29 lines of the sheet: 26 with Simutrans lines; 111, 121 and 132 are on the cards of 112, 124 / 125 and 131. 37 Simutrans lines, 40 buses. Nothing is in the save (no sheet had these lines; `data/built.json`).
- 122 timed legs: 119 pass Step 4 in their window, 3 do not (FEWER, explained under their lines): 841101 MHD Velké Meziříčí from Velké Meziříčí, Průmyslová II, 112 112 + 111 + 116 from Křižanov, náměstí, 122 122 from Nedvědice, železniční stanice.
- Coverage: 406 stops served 13:00-19:00, 401 on a line here, 5 on Třebíčsko / Žďársko lines (Dobrá Voda, Rudíkov, škola, Trnava, Trnava, rozcestí, Trnava, zahradnictví), uncovered: none.
- branch_check: SLOT-BRANCH 133:. path_check: 133. passing_check: EACH WAY on 104; ONE WAY on 116, 122, 124. Each is explained under its line.
- No real trip is typed by two Simutrans lines.
- The longest stop list has 126 entries (115 + 103; the limit is 255).
- Owner checks: 1 (114). Everything else is settled by a rule.
- Typed departures 12:00 – 20:00 with no real trip of their own within 3 minutes (approximate; each is named on its card or under its line). Most are a repeat after the real service has ended:
  - MHD Velké Meziříčí from Velké Meziříčí, autobusové nádraží: 17:02
  - MHD Velké Meziříčí from Velké Meziříčí, Průmyslová II: 17:46
  - MHD Velké Meziříčí from Velké Meziříčí, Průmyslová II: 18:41
  - MHD Velké Meziříčí from Velké Meziříčí, Průmyslová II: 19:41
  - MHD Bystřice nad Pernštejnem from Bystřice nad Pernštejnem, Domanínek: 17:00
  - MHD Bystřice nad Pernštejnem from Bystřice nad Pernštejnem, železniční stanice: 17:12
  - MHD Bystřice nad Pernštejnem from Bystřice nad Pernštejnem, Domanínek: 17:25
  - MHD Bystřice nad Pernštejnem from Bystřice nad Pernštejnem, železniční stanice: 17:45
  - MHD Bystřice nad Pernštejnem from Bystřice nad Pernštejnem, Domanínek: 18:00
  - MHD Bystřice nad Pernštejnem from Bystřice nad Pernštejnem, železniční stanice: 18:30
  - MHD Bystřice nad Pernštejnem from Bystřice nad Pernštejnem, Domanínek: 18:45
  - MHD Bystřice nad Pernštejnem from Bystřice nad Pernštejnem, Domanínek: 19:10
  - MHD Bystřice nad Pernštejnem from Bystřice nad Pernštejnem, železniční stanice: 19:30
  - MHD Bystřice nad Pernštejnem from Bystřice nad Pernštejnem, Domanín: 12:00
  - 102 from Velké Meziříčí, autobusové nádraží: 18:35
  - 102 from Hodov: 19:13
  - 104 from Velké Meziříčí, autobusové nádraží: 14:12
  - 104 from Radostín nad Oslavou: 15:03, 19:03
  - 106 from Velké Meziříčí, Zámecké schody: 17:35, 19:35
  - 106 from Tasov: 12:02, 18:02, 19:02
  - 107 from Velké Meziříčí, autobusové nádraží: 12:05
  - 107 from Měřín, náměstí: 19:19
  - 108 from Velké Meziříčí, autobusové nádraží: 19:15
  - 108 from Velké Meziříčí, autobusové nádraží: 12:15
  - 109 from Měřín, náměstí: 17:20
  - 109 from Měřín, náměstí: 18:52
  - 109 from Měřín, náměstí: 19:23
  - 109 from Měřín, náměstí: 12:47
  - 114 from Velké Meziříčí, autobusové nádraží: 14:52
  - 114 from Bory, Dolní Bory, škola: 15:22
  - 460 from Velké Meziříčí, autobusové nádraží: 14:37, 17:37, 19:37
  - 460 from Třebíč, autobusové nádraží: 17:38, 19:38
  - 115 from Bystřice nad Pernštejnem, autobusové nádraží: 18:13
  - 116 from Křižanov, náměstí: 16:30
  - 116 from Bory, Horní Bory: 16:58
  - 116 from Křižanov, náměstí: 17:30
  - 116 from Bory, Cyrilov: 17:59
  - 124 + 849124 from Bystřice nad Pernštejnem, autobusové nádraží: 18:02
  - 124 + 849124 from Olešnice, náměstí: 17:13, 19:13
  - 124 + 122 + 121 from Bystřice nad Pernštejnem, autobusové nádraží: 17:02, 19:02
  - 124 + 122 + 121 from Prosetín: 17:26, 19:26
  - 124 + 122 + 121 from Štěpánov nad Svratkou, škola: 17:43, 19:43
  - 124 + 122 + 121 from Nedvědice, železniční stanice: 12:09, 16:09, 18:09
  - 126 from Bystřice nad Pernštejnem, autobusové nádraží: 18:05
  - 126 from Radkov: 17:06, 19:06
  - 127 from Bystřice nad Pernštejnem, autobusové nádraží: 16:05, 17:35, 19:05
  - 128 from Bystřice nad Pernštejnem, autobusové nádraží: 17:03, 19:03
  - 128 from Lísek, Vojtěchov: 17:22, 19:22
  - 128 from Věcov, Jimramovské Pavlovice: 12:36, 18:36
  - 129 from Bystřice nad Pernštejnem, autobusové nádraží: 15:04, 17:04, 19:04
  - 129 from Jimramov, GAMA: 12:14, 16:14, 18:14
  - 129 Velké Janovice from Bystřice nad Pernštejnem, autobusové nádraží: 14:04, 18:04
  - 129 Velké Janovice from Jimramov, obecní úřad: 13:17, 19:17
  - 131 + 132 from Rovečné: 17:12
  - 131 + 132 from Věstín, Bolešín: 17:23
  - 131 + 132 from Rovečné: 17:35
  - 131 + 132 from Bystřice nad Pernštejnem, autobusové nádraží: 18:33
  - 131 + 132 from Rovečné: 19:07
  - 131 + 132 from Věstín, Bolešín: 19:18
  - 131 + 132 from Rovečné: 19:30
  - 133 from Rovečné: 18:02
  - 133 from Jimramov, obecní úřad: 12:45, 18:45
  - 334 from Bystřice nad Pernštejnem, autobusové nádraží: 17:05, 18:05, 19:05
  - 334 from Tišnov, železniční stanice: 12:09, 18:09, 19:09

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min | Entries |
|---|---|---|---|---|---|---|
| MHD Velké Meziříčí | 240 | 1 | 1.25 | 2.5 (from 13:00) | 43 | 84 |
| MHD Bystřice nad Pernštejnem | 240 | 1 | 3 | 4 (from 13:00) | 18 | 121 |
| 102 | 240 | 1 | 0.5 | 1.5 (from 13:40) | 42 | 40 |
| 103 | 480 | 1 | 0.25 | 1 (from 13:00) | 27 | 29 |
| 104 | 120 | 1 | 1 | 2 (from 13:00) | 45 | 37 |
| 106 | 480 | 1 | 1.75 | 2 (from 13:00) | 25 | 26 |
| 106 Lhotka | 480 | 1 | 0.25 | 2 (from 13:00) | 28 | 26 |
| 107 | 120 | 2 | 1 | 2 (from 13:10) | 46 | 37 |
| 107 Nová Zhoř | 480 | 1 | 0.25 | 2 (from 13:10) | 41 | 30 |
| 108 | 240 | 1 | 0.75 | 1 (from 13:00) | 39 | 55 |
| 109 | 240 | 1 | 1 | 1.5 (from 14:50) | 29 | 28 |
| 113 | 480 | 1 | 0.5 | 2 (from 13:00) | 50 | 72 |
| 113 Baliny – Křoví | 480 | 1 | 0.5 | 2 (from 13:00) | 64 | 80 |
| 114 | 480 | 1 | 0.25 | 0 (from 13:00) | 28 | 17 |
| 460 | 60 | 2 | 2 | 3 (from 13:00) | 42 | 36 |
| 115 | 240 | 1 | 0.5 | 2 (from 13:00) | 90 | 77 |
| 115 + 103 | 480 | 1 | 0.75 | 2 (from 13:00) | 87 | 126 |
| 112 + 111 | 480 | 1 | 0.62 | 1.5 (from 13:10) | 67 | 82 |
| 111 + 112 | 480 | 1 | 0.5 | 1.5 (from 13:10) | 53 | 57 |
| 112 + 111 + 116 | 480 | 1 | 0.38 | 1.5 (from 13:10) | 55 | 39 |
| 116 | 240 | 1 | 1 | 3.5 (from 15:00) | 31 | 36 |
| 116 Žďár | 480 | 1 | 0.5 | 3.5 (from 15:00) | 36 | 35 |
| 124 + 849124 | 120 | 1 | 2 | 3 (from 13:00) | 38 | 43 |
| 124 + 122 + 121 | 120 | 1 | 2 | 3 (from 13:00) | 31 | 41 |
| 122 | 480 | 1 | 0.62 | 2.5 (from 13:00) | 68 | 94 |
| 123 | 480 | 1 | 0.5 | 1.5 (from 14:10) | 16 | 10 |
| 125 + 121 | 480 | 1 | 0.75 | 1.5 (from 13:30) | 16 | 45 |
| 126 | 120 | 1 | 1 | 2 (from 13:00) | 49 | 40 |
| 126 Strážek | 480 | 1 | 0.5 | 2 (from 13:00) | 49 | 63 |
| 127 | 90 | 1 | 0.67 | 1 (from 13:00) | 42 | 20 |
| 128 | 120 | 1 | 2 | 2 (from 13:00) | 24 | 41 |
| 129 | 120 | 1 | 1 | 2.5 (from 14:10) | 45 | 33 |
| 129 Velké Janovice | 120 | 1 | 1 | 2.5 (from 14:10) | 38 | 29 |
| 131 + 132 | 240 | 1 | 2 | 2.5 (from 14:40) | 26 | 50 |
| 131 Olešnice | 480 | 1 | 0.5 | 2.5 (from 14:40) | 43 | 33 |
| 133 | 120 | 1 | 1 | 2 (from 13:30) | 41 | 23 |
| 334 | 60 | 2 | 2 | 2 (from 13:00) | 46 | 42 |

## Buses that change line

Every terminus was read: Navaznosti.txt "M" rows of every licence here and the M rows of every other Vysočina, South Moravian and coach licence that name a line here; arrivals of one line followed by departures of another; stops where one line only arrives and another only leaves; `cr-plan/data/derived/interline.txt`. In this export TRADO-BUS writes "(bez přestupu)" on the rows where the bus runs on; rows without it name connections (trains included).

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 124 ⇄ 849124 (Blanensko) | Prosetín | Same trip numbers, 1–2 min, both ways all day (5 of 5 each way); M rows 841124 #1, 5, 9, 13, 17. | Yes: 124 + 849124 every 120 here (124 has more stops); Prosetín untimed. |
| 124 → 122 (→ 121) | Štěpánov n. S., škola; Nedvědice | M "bez přestupu" 124 #22 → 122 #15 (13:36 → 13:43), #24 → #21 (15:36 → 15:43); the first round's bus returns as 121 14:09 (only way to Bystřice by 15:02). | Yes: 124 + 122 + 121 every 120. |
| 115 ⇄ 103 | VM, Novosady; VM bus station | M "bez přestupu" 115 #9 → 103 #3, 103 #4 → 115 #14, 115 #17 → 103 #7, 103 #8 → 115 #20. | Yes: 115 + 103 every 480. |
| 112 → 111, 111 → 112, 111 → 116 | Křižanov, škola / náměstí | M "bez přestupu" 112 #7 → 111 #5 (13:15 → 13:16); M 111 #7 → 112 #10 (13:52 → 13:54); M "bez přestupu" 111 #13 → 116 #28 (17:47 → 17:48). | Yes: 112 + 111, 111 + 112, 112 + 111 + 116, every 480. |
| 125 → 121 | Nedvědice, u zdravotního střediska | M "bez přestupu" 125 #9 → 121 #10 (15:35 → 15:36). | Yes: 125 + 121 every 480. |
| 131 ⇄ 132 | Rovečné | No M row; in both afternoon waits of the Rovečné bus 132 leaves 17 / 8 min after 131 arrives and is back 2 min before 131 leaves; no other bus at Rovečné then; 132 only runs Rovečné – Bolešín. | Yes: 131 + 132 every 240. |
| 101 → 761100, 103 → 761100, 112 → 761100 | VM, Velká Bíteš | M "bez přestupu" at 22:20, 6:46, 6:21. | No: not in the afternoon. |
| 115 → 116, 133 → 131, 111 → 112 | Křižanov, Rovečné | M rows at 8:34, 7:02, 6:44. | No: morning only. |
| 126 → 842119 (Žďársko) | Moravec | M "bez přestupu" 126 #101, #103, #105. | No: those trips do not run on Tue 15 Dec. |
| 129, 133 → 842135; 842135 → 129, 133 | Jimramov, obecní úřad | M "navazuje" without "bez přestupu"; 842135 is ZDAR and runs through Jimramov. | No: connections. |
| 842130 → 127, 842138 → 126, 842117 / 761100 → 101 | Bystřice, Dolní Rožínka, VM | M "navazuje", another operator or evening. | No: connections. |
| 122 ⇄ 131 | Vír | M rows naming two stops (rozcestí k Dalečínu, u mostu). | No: connections. |
| 460 → 423 (Třebíčsko), 126 → 126 / 138 | Rudíkov, Dolní Rožínka | Two trips onto one. | No: connections. |
| 334 → 729333, 729331 (Brnensko) | Tišnov | interline T, one way, 17 / 7 min; 334 turns there on its own every hour. | No: chance at a hub. |
| 124 ← 842130 (Žďársko) | Bystřice, bus station | interline T, 4 of 9 arrivals, 7 min; ZDAR to TRADO-BUS. | No: chance. |
| 121 → 123 → 125 | Nedvědice | 121 arrives 14:17, 123 leaves 14:20; 121 arrives 16:04, 123 leaves 16:05; no M row; the 13:53 arrival from Bor could equally run the 14:20. | No: no evidence which bus. |

## Line by line

### MHD Velké Meziříčí Velké Meziříčí: Průmyslová - aut.nádr. - Hornoměstská - aut.nádr. - Průmyslová

Town line, two licences (841101 TRADO-BUS, 842101 ZDAR; the plan has 842101 on Žďársko). Afternoon: bus station 13:02 and 13:44, Průmyslová II 13:46, 14:11 (ZDAR), 14:41, 15:41; nothing from 16:23 to 21:34. TRADO's bus chains 13:02 → 13:45 / 13:46 → 14:27, is at Průmyslová for 14:41 (no timetabled trip between) → 15:22 / 15:41 → 16:23. No interval fits; that sequence is one circuit every 240 with an empty run bus station → Průmyslová (the real bus's only way there), 1 bus. Off the pattern: the 13:44 Oslavická loop (a second bus) and the ZDAR 14:11; both run over stops of the circuit. Step 4 FEWER on the Průmyslová → bus station leg: the window also holds the 14:11 (ZDAR) and the 14:41, which is the circuit's own loop leg. Navaznosti: 841101 #11, #13 → 104 (morning, connections), #31 → 761100 #90 at 22:20 ("bez přestupu", evening only).

- **MHD Velké Meziříčí**, every 240, 1 bus, window 13:00-17:00, 84 entries
  - Velké Meziříčí, autobusové nádraží → Velké Meziříčí, Průmyslová II: ok; slots 13:02, real 13:02 14:49; exact / within 3 / all 1 / 3 / 6; 43 min; typed 1
  - Velké Meziříčí, Průmyslová II → Velké Meziříčí, autobusové nádraží: FEWER; slots 13:46, real 13:46 14:11 14:41; exact / within 3 / all 1 / 1 / 6; 41 min; typed 45
  - Velké Meziříčí, autobusové nádraží → Velké Meziříčí, Průmyslová II: not timed (empty, no stops on the way)
  - Velké Meziříčí, Průmyslová II → Velké Meziříčí, Průmyslová II: ok; slots 14:41, real 14:41; exact / within 3 / all 1 / 1 / 2; 41 min; typed 100
  - Velké Meziříčí, Průmyslová II → Velké Meziříčí, autobusové nádraží: ok; slots 15:41, real 15:41; exact / within 3 / all 1 / 1 / 1; 42 min; typed 160

### MHD Bystřice nad Pernštejnem Bystřice nad Pernštejnem: Domanín- Domanínek- Masarykovo nám.- Gymnázium- Železniční stanice

Zlatovánek, timetable valid 13 – 31 Dec 2026 (no later version in the export). One bus all day between Domanínek and the railway station with 0 to 15 minute turns, twice to Domanín, once round Bratrušín. In 13:00 – 17:00 the minutes are irregular (Domanínek 13:00, 13:25, 14:00, 14:45, 15:10; station 13:12, 13:45, 14:30, 15:30, 16:30), so its real 13:00 – 16:45 sequence is one circuit every 240, 12 legs, all exact; Bratrušín (14:45 → u mostu 14:55 → Domanínek 15:09) is two trips the bus runs straight through (u mostu untimed). The 15:10 departs one minute after the bus is back (lay 1, as in the timetable). Each leg has the stops of its own trip, so every variant stop (sídliště I, Výrobní, kotelna, Voldán, DPS, Novoměstská, Domanín, Bratrušín) is on the line. 1 bus.

- **MHD Bystřice nad Pernštejnem**, every 240, 1 bus, window 13:00-17:00, 121 entries
  - Bystřice nad Pernštejnem, Domanínek → Bystřice nad Pernštejnem, železniční stanice: ok; slots 13:00, real 13:00 16:06; exact / within 3 / all 2 / 2 / 7; 11 min; typed 239
  - Bystřice nad Pernštejnem, železniční stanice → Bystřice nad Pernštejnem, Domanínek: ok; slots 13:12, real 13:12; exact / within 3 / all 1 / 1 / 1; 12 min; typed 11
  - Bystřice nad Pernštejnem, Domanínek → Bystřice nad Pernštejnem, železniční stanice: ok; slots 13:25, real 13:25; exact / within 3 / all 1 / 1 / 2; 16 min; typed 24
  - Bystřice nad Pernštejnem, železniční stanice → Bystřice nad Pernštejnem, Domanínek: ok; slots 13:45, real 13:45; exact / within 3 / all 2 / 2 / 3; 14 min; typed 44
  - Bystřice nad Pernštejnem, Domanínek → Bystřice nad Pernštejnem, železniční stanice: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 3; 15 min; typed 59
  - Bystřice nad Pernštejnem, železniční stanice → Bystřice nad Pernštejnem, Domanínek: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 3 / 5; 14 min; typed 89
  - Bystřice nad Pernštejnem, Domanínek → Bystřice nad Pernštejnem, u mostu: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 2 / 2; 10 min; typed 104
  - Bystřice nad Pernštejnem, u mostu → Bystřice nad Pernštejnem, Domanínek: not timed (the bus runs straight on)
  - Bystřice nad Pernštejnem, Domanínek → Bystřice nad Pernštejnem, železniční stanice: ok; slots 15:10, real 15:10; exact / within 3 / all 3 / 3 / 3; 10 min; typed 129
  - Bystřice nad Pernštejnem, železniční stanice → Bystřice nad Pernštejnem, Domanín: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 3; 17 min; typed 149
  - Bystřice nad Pernštejnem, Domanín → Bystřice nad Pernštejnem, železniční stanice: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 3; 18 min; typed 179
  - Bystřice nad Pernštejnem, železniční stanice → Bystřice nad Pernštejnem, Domanínek: ok; slots 16:30, real 16:30; exact / within 3 / all 1 / 2 / 2; 15 min; typed 209

### 102 Velké Meziříčí - Rohy - Budišov - Hodov

VM 10:35, 12:15, 14:35, 15:35, 17:35; Hodov 11:13, 12:58, 15:13, 16:48 (only to Rohy). One bus turns at Hodov in 1 to 4 minutes. Outstation: at Hodov in 13:00 – 19:00 three out (14:35, 15:35, 17:35), one back (15:13); the first trips leave Rohy 4:35 and Hodov 4:38, 5:48. Timed both ways at the inbound rate: every 240 at 14:35 / 15:13, which also hits 10:35 / 11:13 exactly. Off: the 12:15 / 12:58 round, 15:35 and 17:35 (going home), 16:48 to Rohy. No plates to confirm (no vehicle source).

- **102**, every 240, 1 bus, window 14:00-16:00, 40 entries
  - Velké Meziříčí, autobusové nádraží → Hodov: ok; slots 14:35, real 14:35 15:35; exact / within 3 / all 2 / 2 / 7; 37 min; typed 94
  - Hodov → Velké Meziříčí, autobusové nádraží: ok; slots 15:13, real 15:13; exact / within 3 / all 2 / 2 / 6; 42 min; typed 132

### 103 Velké Meziříčí - Velká Bíteš

Novosady 5:13, 13:13, 17:13, 21:13; Velká Bíteš 6:17, 14:12, 18:12, 22:12: exactly every 240 (6:17 five minutes off). Navaznosti "bez přestupu": 115 #9 (Křižanov 12:47) → 103 #3 (13:13), 103 #4 (14:12) → 115 #14 (14:48 to Bystřice), 115 #17 (20:47) → 103 #7, 103 #8 → 115 #20 (22:41 to Křižanov). The 13:13 and 21:13 rounds are on 115 + 103 (every 480, it types 13:13 and its repeats 21:13 and 5:13); this card types the 17:13 round every 480. Together all four rounds are typed once each.

- **103**, every 480, 1 bus, window 16:00-20:00, 29 entries
  - Velké Meziříčí, Novosady → Velká Bíteš, PBS: ok; slots 17:13, real 17:13; exact / within 3 / all 1 / 1 / 4; 27 min; typed 12
  - Velká Bíteš, PBS → Velké Meziříčí, Novosady: ok; slots 18:12, real 18:12; exact / within 3 / all 1 / 1 / 2; 27 min; typed 71

### 104 Velké Meziříčí - Velké Meziříčí,Mostiště - Netín - Radostín nad Oslavou

VM 12:12, 13:47 (Olší), 14:32, 16:12, 17:32 (hospital), 18:12; Radostín 13:02, 15:07, 17:03; Olší 14:10, hospital 18:15. One bus. Every 120 VM :12 even / Radostín :03 odd: 12:12, 16:12, 18:12, 13:02, 17:03 within 1; 14:32 (20 min late after the Olší short) and 15:07 (4) approximate. Passing check EACH WAY at the bus station: the Olší short, the 14:32 / 15:07 round and the hospital short; three trips at three different ends and minutes, all on the line's stops: no branch. The way back takes the road through Znětínek (13:02, 15:07; the only service there), the window slot 13:02 runs it; the 17:03 skips Znětínek.

- **104**, every 120, 1 bus, window 12:00-14:00, 37 entries
  - Velké Meziříčí, autobusové nádraží → Radostín nad Oslavou: ok; slots 12:12, real 12:12; exact / within 3 / all 3 / 3 / 5; 41 min; typed 71
  - Radostín nad Oslavou → Velké Meziříčí, autobusové nádraží: ok; slots 13:03, real 13:02; exact / within 3 / all 1 / 2 / 4; 45 min; typed 2

### 106 Velké Meziříčí - Tasov - Ruda,Lhotka

Hourly VM :32 (Oslavická škola, to 14:32) / :35 (Zámecké schody), Tasov :00 / :02, one bus with 2 to 5 minute turns; the 15:35 runs on from Tasov to Ruda, Lhotka (16:01) and back 16:02. Lhotka has no other bus. Ex4: the hourly line every 480 with seven slots, Lhotka the eighth hour as its own line every 480 (Step 5); both read at Zámecké schody (the Oslavická trips pass it 3 minutes later). The real line has no 17:35 from town and nothing from Tasov before 13:00 or after 17:02; those slots are approximate. 2 buses (real 1: two Simutrans lines cannot share a bus).

- **106**, every 480, 1 bus, window 13:30-15:30, 26 entries
  - Velké Meziříčí, Zámecké schody → Tasov: ok; slots 13:35 14:35, real 13:35 14:35; exact / within 3 / all 7 / 7 / 7; 25 min; typed 34 94 154 214 274 334 454
  - Tasov → Velké Meziříčí, Zámecké schody: ok; slots 14:02 15:02, real 14:02 15:00; exact / within 3 / all 2 / 6 / 6; 25 min; typed 1 61 121 181 241 301 361
- **106 Lhotka**, every 480, 1 bus, window 15:00-17:00, 26 entries
  - Velké Meziříčí, Zámecké schody → Ruda, Lhotka: ok; slots 15:35, real 15:35; exact / within 3 / all 1 / 1 / 2; 26 min; typed 394
  - Ruda, Lhotka → Velké Meziříčí, Zámecké schody: ok; slots 16:02, real 16:02; exact / within 3 / all 1 / 1 / 2; 28 min; typed 421

### 107 Velké Meziříčí - Uhřínov - Otín - Měřín

VM 14:05, 15:05, 16:05, 18:05; Měřín 13:19, 14:05 (short way to Novosady through Nová Zhoř, rozcestí and Uhřínov, GP), 15:19, 17:19. Every 120 VM :05 even / Měřín :19 odd, exact on 14:05, 16:05, 18:05, 13:19, 15:19, 17:19. The bus arrives 16:05 for the 16:05: the model needs 3 minutes, so 2 buses (the timetable's 0-minute turn is not counted as one bus without plates). The remaining pair (Měřín 14:05 by Nová Zhoř, VM 15:05) balances at Měřín (4 out, 4 back) and Nová Zhoř, rozcestí 1.0 has no other afternoon bus: its own line every 480, read at Novosady, 1 bus.

- **107**, every 120, 2 buses, window 14:00-18:00, 37 entries
  - Velké Meziříčí, autobusové nádraží → Měřín, náměstí: ok; slots 14:05 16:05, real 14:05 15:05 16:05; exact / within 3 / all 3 / 3 / 9; 46 min; typed 64
  - Měřín, náměstí → Velké Meziříčí, autobusové nádraží: ok; slots 15:19 17:19, real 15:19 17:19; exact / within 3 / all 4 / 4 / 8; 46 min; typed 18
- **107 Nová Zhoř**, every 480, 1 bus, window 13:30-15:30, 30 entries
  - Měřín, náměstí → Velké Meziříčí, Novosady: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 1; 27 min; typed 304
  - Velké Meziříčí, Novosady → Měřín, náměstí: ok; slots 15:08, real 14:08 15:08; exact / within 3 / all 1 / 1 / 7; 41 min; typed 367

### 108 Velké Meziříčí - Svařenov - Lavičky - Velké Meziříčí

Loop from the bus station: 13:18 (from Novosady) and 15:15 Svařenov first, 14:15, 16:15, 18:15 Lavičky first; the 14:15 also through Frankův Zhořec (its only afternoon bus). No 17:15. One circuit every 240 of the three afternoon loops, each on its own road, 1 bus; 18:15 is the 14:15 slot four hours later (exact time; the real one skips Frankův Zhořec).

- **108**, every 240, 1 bus, window 14:00-17:00, 55 entries
  - Velké Meziříčí, autobusové nádraží → Velké Meziříčí, autobusové nádraží: ok; slots 14:15, real 14:15; exact / within 3 / all 3 / 3 / 3; 39 min; typed 74
  - Velké Meziříčí, autobusové nádraží → Velké Meziříčí, autobusové nádraží: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 2; 33 min; typed 134
  - Velké Meziříčí, autobusové nádraží → Velké Meziříčí, autobusové nádraží: ok; slots 16:15, real 16:15; exact / within 3 / all 1 / 1 / 1; 33 min; typed 194

### 109 Měřín - Netín - Blízkov - Měřín

A loop both ways round Měřín – Blízkov – Netín – Stránecká Zhoř. Two licences: 841109 (TRADO-BUS; two versions valid on the same dates, 7706.zip read: the same trips plus the school trip 3, 13321.zip lacks it), 844109 (ČSAD AUTOBUSY České Budějovice; the plan has it on Žďársko; its stops carry "[ZR]", stripped). Afternoon 13:20 (TRADO), 14:52, 15:23 (ČSAD), 16:47: one circuit every 240, all exact, 1 bus. 844109 #3 7:11 duplicates 841109 #3 (morning).

- **109**, every 240, 1 bus, window 13:00-17:00, 28 entries
  - Měřín, náměstí → Měřín, náměstí: ok; slots 13:20, real 13:20; exact / within 3 / all 1 / 1 / 2; 29 min; typed 19
  - Měřín, náměstí → Měřín, náměstí: ok; slots 14:52, real 14:52; exact / within 3 / all 1 / 1 / 2; 23 min; typed 111
  - Měřín, náměstí → Měřín, náměstí: ok; slots 15:23, real 15:23; exact / within 3 / all 1 / 1 / 3; 29 min; typed 142
  - Měřín, náměstí → Měřín, náměstí: ok; slots 16:47, real 16:47; exact / within 3 / all 1 / 1 / 1; 23 min; typed 226

### 113 Baliny - Velké Meziříčí - Ořechov - Osová Bítýška - Křoví

VM → Osová Bítýška / Křoví: 13:05 (Oslavická škola, Zámecké schody 13:07, to Křoví), 14:42 (from Baliny 14:31, to Křoví), 16:07, 17:37; back 12:47, 14:01 (Křoví), 15:36 (Křoví, on to Baliny), 16:47; VM → Baliny 14:00 (round Osové); Baliny → VM 16:41. Two buses: 13:07 → 14:01 → 16:07 → 16:47 (→ 17:37 home to Osová Bítýška, first trips 4:47, 5:47) and the through bus 14:00 Baliny → 14:31 Křoví → 15:36 Baliny → 16:41. The trunk is every 90 or so but the ends differ (Křoví, Osová, Baliny); each bus is one circuit every 480, all exact. Off: 11:37 / 12:47, 17:37.

- **113**, every 480, 1 bus, window 12:30-17:30, 72 entries
  - Velké Meziříčí, Zámecké schody → Křoví, II: ok; slots 13:07, real 13:07 14:42; exact / within 3 / all 1 / 1 / 3; 50 min; typed 246
  - Křoví, II → Velké Meziříčí, Zámecké schody: ok; slots 14:01, real 14:01 15:36; exact / within 3 / all 1 / 1 / 3; 44 min; typed 300
  - Velké Meziříčí, Zámecké schody → Osová Bítýška, u kostela: ok; slots 16:07, real 16:07; exact / within 3 / all 1 / 1 / 4; 28 min; typed 426
  - Osová Bítýška, u kostela → Velké Meziříčí, Zámecké schody: ok; slots 16:47, real 16:47; exact / within 3 / all 1 / 1 / 2; 28 min; typed 466
- **113 Baliny – Křoví**, every 480, 1 bus, window 13:30-17:30, 80 entries
  - Velké Meziříčí, autobusové nádraží → Baliny: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 2; 28 min; typed 299
  - Baliny → Křoví, II: ok; slots 14:31, real 14:31; exact / within 3 / all 1 / 1 / 1; 61 min; typed 330
  - Křoví, II → Baliny: ok; slots 15:36, real 15:36; exact / within 3 / all 1 / 1 / 1; 64 min; typed 395
  - Baliny → Velké Meziříčí, autobusové nádraží: ok; slots 16:41, real 16:41; exact / within 3 / all 1 / 1 / 2; 15 min; typed 460

### 114 Velké Meziříčí - Vídeň - Bory

Two morning school trips: VM 6:52 → Dolní Bory, 7:22 back. Bory, Dolní Bory, rozcestí 0.5 has no other bus (Vídeň and Mostiště have 117 / 145 of Žďársko, Cyrilov and Horní Bory 116). By Step 8 (a place's only service) every 480, exact, 1 bus; its afternoon repeat 14:52 / 15:22 is approximate. Owner check: leave it out (the stop is 500 m from Dolní Bory, škola).

- **114**, every 480, 1 bus, window 6:30-8:00, 17 entries
  - Velké Meziříčí, autobusové nádraží → Bory, Dolní Bory, škola: ok; slots 6:52, real 6:52; exact / within 3 / all 1 / 1 / 1; 28 min; typed 351
  - Bory, Dolní Bory, škola → Velké Meziříčí, autobusové nádraží: ok; slots 7:22, real 7:22; exact / within 3 / all 1 / 1 / 1; 17 min; typed 381

### 460 Velké Meziříčí - Rudíkov - Třebíč

Hourly VM :37, Třebíč :38 all day (2 buses). Some trips go round by Trnava (VM 14:37, 17:37; Třebíč 17:38), the 12:38 through Rudíkov, škola; the line takes the road of the window trips 15:37 / 16:38 and lists the others; Trnava and Rudíkov, škola are on Třebíčsko 105 / 423. Fast one-way trips Třebíč 13:20 and 14:20 to VM (main road, stops on the line) are off the pattern. M rows 460 → 423 at Rudíkov: connections (two trips onto one).

- **460**, every 60, 2 buses, window 15:30-17:30, 36 entries
  - Velké Meziříčí, autobusové nádraží → Třebíč, autobusové nádraží: ok; slots 15:37 16:37, real 15:37 16:37; exact / within 3 / all 7 / 7 / 9; 42 min; typed 36
  - Třebíč, autobusové nádraží → Velké Meziříčí, autobusové nádraží: ok; slots 15:38 16:38, real 15:38 16:38; exact / within 3 / all 7 / 7 / 9; 42 min; typed 37

### 115 Bystřice nad Pernštejnem - Dolní Rožínka - Dolní Libochová - Křižanov - Martinice - Velké Meziříčí

VM 12:48, 14:48, 16:48; Bystřice 12:15, 14:13, 17:01; Křižanov – VM shorts 12:47, 19:48 (and 20:47, 22:41 at night); VM 14:13 – Dobrá Voda – Křižanov short. The through bus with 103 (Navaznosti "bez přestupu", see 103) as one Simutrans line every 480: Křižanov 12:47, Novosady 13:13, PBS 14:12, VM 14:48 to Bystřice, back 17:01, VM 19:48 to Křižanov; the legs after 16:15 are the only trips that bring a bus from Bystřice to Křižanov for the evening 20:47, which by the M rows is this bus. Its repeat 8 hours later is exact at 20:47, 21:13 and 22:12; 22:48 VM → Bystřice is approximate (the real 22:41 runs only to Křižanov). The rest of 115 every 240: VM :48 (12:48, 16:48), Bystřice 14:13; 2 legs, 1 bus. Off: Bystřice 12:15, the Dobrá Voda short (Dobrá Voda, Mostiště on Žďársko 145 / 117). Total 2 buses.

- **115**, every 240, 1 bus, window 14:00-18:00, 77 entries
  - Velké Meziříčí, autobusové nádraží → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 16:48, real 16:48; exact / within 3 / all 2 / 2 / 3; 75 min; typed 227
  - Bystřice nad Pernštejnem, autobusové nádraží → Velké Meziříčí, autobusové nádraží: ok; slots 14:13, real 14:13; exact / within 3 / all 1 / 1 / 4; 90 min; typed 72
- **115 + 103**, every 480, 1 bus, window 12:30-20:30, 126 entries
  - Křižanov, náměstí → Velké Meziříčí, Novosady: ok; slots 12:47, real 12:47; exact / within 3 / all 2 / 2 / 2; 20 min; typed 226
  - Velké Meziříčí, Novosady → Velká Bíteš, PBS: ok; slots 13:13, real 13:13 17:13; exact / within 3 / all 3 / 3 / 4; 27 min; typed 252
  - Velká Bíteš, PBS → Velké Meziříčí, autobusové nádraží: ok; slots 14:12, real 14:12; exact / within 3 / all 1 / 1 / 2; 29 min; typed 311
  - Velké Meziříčí, autobusové nádraží → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 14:48, real 14:48; exact / within 3 / all 1 / 1 / 2; 87 min; typed 347
  - Bystřice nad Pernštejnem, autobusové nádraží → Velké Meziříčí, autobusové nádraží: ok; slots 17:01, real 17:01; exact / within 3 / all 1 / 1 / 1; 84 min; typed 0
  - Velké Meziříčí, autobusové nádraží → Křižanov, náměstí: ok; slots 19:48, real 14:13 19:48; exact / within 3 / all 1 / 1 / 3; 23 min; typed 167

### 111 Velká Bíteš - Osová Bítýška - Skřinářov - Křižanov - Sviny

On the card of 112 (the same buses).


### 112 Velká Bíteš - Osová Bítýška - Březí - Vidonín - Heřmanov - Křižanov

Afternoon 111: VB 13:12, Košíkov 14:15 (to Sviny), VB 17:12; Sviny 13:23, 15:23. 112: VB 12:17, 14:42, 16:12 / 18:12 (Milešín), Křižanov 13:54 (škola), 15:06 (station), 17:10 (to Vidonín). Navaznosti: 112 #7 → 111 #5 at Křižanov, škola (13:15 → 13:16, "bez přestupu"); 111 #7 → 112 #10 (13:52 → 13:54, M row); 111 #13 → 116 #28 (17:47 → 17:48, "bez přestupu"). Chaining the rest by the timetable gives three buses: (1) 12:17 → 13:16 Sviny → 13:23 → 14:15 → 15:23 → VB 16:10; (2) 13:12 → 13:54 → 14:42 → Křižanov 15:35; (3) station 15:06 → VB 16:01 → 17:12 → 17:48 station. No interval fits; each is one Simutrans line every 480, typed as it runs. Bus (2) has no trip back to Velká Bíteš (the real bus stays at Křižanov and goes home to Vidonín at 17:10): empty return. Going home, off the pattern: 16:12 and 18:12 to Milešín (at Milešín 2 in, 0 out in 13:00 – 19:00; first trips leave 4:51, 5:41), 17:10 to Vidonín (first trip 4:25), 18:06 Křižanov – Rousměrov (first trip 5:28). The station shuttles of 116 are off the pattern (see 116). Step 4 FEWER on (3)'s Křižanov, náměstí → station leg: the window also holds the 116 shuttles 15:48 and 16:48.

- **112 + 111**, every 480, 1 bus, window 12:00-16:30, 82 entries
  - Velká Bíteš, náměstí → Křižanov, škola: ok; slots 12:17, real 12:17; exact / within 3 / all 1 / 1 / 2; 58 min; typed 196
  - Křižanov, škola → Sviny: ok; slots 13:16, real 13:16 15:16; exact / within 3 / all 1 / 1 / 2; 6 min; typed 255
  - Sviny → Velká Bíteš, průmyslová zóna Košíkov: ok; slots 13:23, real 13:23; exact / within 3 / all 1 / 1 / 1; 51 min; typed 262
  - Velká Bíteš, průmyslová zóna Košíkov → Sviny: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 1; 67 min; typed 314
  - Sviny → Velká Bíteš, náměstí: ok; slots 15:23, real 13:23 15:23; exact / within 3 / all 1 / 1 / 2; 47 min; typed 382
- **111 + 112**, every 480, 1 bus, window 13:00-16:00, 57 entries
  - Velká Bíteš, náměstí → Křižanov, škola: ok; slots 13:12, real 13:12 14:32; exact / within 3 / all 1 / 1 / 3; 40 min; typed 251
  - Křižanov, škola → Velká Bíteš, náměstí: ok; slots 13:54, real 13:54 15:12; exact / within 3 / all 1 / 1 / 2; 43 min; typed 293
  - Velká Bíteš, náměstí → Křižanov, náměstí: ok; slots 14:42, real 14:42; exact / within 3 / all 1 / 1 / 4; 53 min; typed 341
  - Křižanov, náměstí → Velká Bíteš, náměstí: not timed (empty, no stops on the way)
- **112 + 111 + 116**, every 480, 1 bus, window 15:00-18:00, 39 entries
  - Křižanov, železniční stanice → Velká Bíteš, náměstí: ok; slots 15:06, real 15:06; exact / within 3 / all 1 / 1 / 2; 55 min; typed 365
  - Velká Bíteš, náměstí → Křižanov, náměstí: ok; slots 17:12, real 17:12; exact / within 3 / all 1 / 1 / 4; 35 min; typed 11
  - Křižanov, náměstí → Křižanov, železniční stanice: FEWER; slots 17:48, real 15:48 16:48 17:48; exact / within 3 / all 2 / 2 / 6; 5 min; typed 47

### 116 Křižanov - Jívoví - Rousměrov - Ostrov n.Osl. - Žďár nad Sázavou

Two licences. TRADO-BUS: Křižanov 12:30 → Horní Bory, 12:58 back, 13:30 → Cyrilov, 13:59 back, 16:30 → Ostrov, 16:57 back, station shuttles 14:48, 15:48, 16:48 (nám → station) and 16:06 (back), 18:06 station → Rousměrov (the 111 bus going home). ZDAR: Žďár 14:17 → Horní Bory, 15:03 → Křižanov, 15:35 → Žďár. TRADO's Bory pair is a circuit every 240, all exact; its repeat 16:30 / 16:58 matches the Ostrov trips in time but they run to Ostrov (stops on the ZDAR line). ZDAR's bus is a circuit every 480 with an empty run Žďár bus station → Strojírenská (8 min). Passing check ONE WAY at Křižanov, náměstí: the station shuttles (train feeders, stops on 112 + 111 + 116), the Ostrov pair and the 18:06.

- **116**, every 240, 1 bus, window 12:00-14:30, 36 entries
  - Křižanov, náměstí → Bory, Horní Bory: ok; slots 12:30, real 12:30; exact / within 3 / all 1 / 1 / 1; 24 min; typed 209
  - Bory, Horní Bory → Křižanov, náměstí: ok; slots 12:58, real 12:58; exact / within 3 / all 1 / 1 / 2; 27 min; typed 237
  - Křižanov, náměstí → Bory, Cyrilov: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 1; 28 min; typed 29
  - Bory, Cyrilov → Křižanov, náměstí: ok; slots 13:59, real 13:59; exact / within 3 / all 1 / 1 / 1; 31 min; typed 58
- **116 Žďár**, every 480, 1 bus, window 14:00-16:00, 35 entries
  - Žďár nad Sázavou, Strojírenská ŽĎAS → Bory, Horní Bory: ok; slots 14:17, real 14:17; exact / within 3 / all 1 / 1 / 1; 32 min; typed 316
  - Bory, Horní Bory → Křižanov, náměstí: ok; slots 15:03, real 14:03 15:03; exact / within 3 / all 1 / 1 / 3; 27 min; typed 362
  - Křižanov, náměstí → Žďár nad Sázavou, autobusové nádraží: ok; slots 15:35, real 15:35; exact / within 3 / all 1 / 1 / 2; 36 min; typed 394
  - Žďár nad Sázavou, autobusové nádraží → Žďár nad Sázavou, Strojírenská ŽĎAS: not timed (empty, no stops on the way)

### 124 Bystřice nad Pernštejnem - Štěpánov nad Svratkou - Prosetín - Olešnice

124 BnP :02 every hour 12:02 – 16:02: even hours via the Pivonice loop and Koroužné to Prosetín and on as 849124 to Olešnice (Blanensko sheet's licence, the same trip numbers, 1–2 minutes at Prosetín, both ways all day: 5 of 5); odd hours (13:02, 15:02) through Brťoví to Prosetín, back at :26 to Štěpánov, škola and on as 122 at :43 to Nedvědice ("bez přestupu" both times). The first round's bus is back at Bystřice by the 121 14:09 (the only trip that reaches Bystřice before 15:02). Two Simutrans lines every 120: 124 + 849124 (the joint card here: 124 has 18 stops, 849124 six) and 124 + 122 + 121; the 16:09 slot of the latter has no real trip (approximate). Passing check ONE WAY at Štěpánov, závod, rozcestí: the Olešnice buses' Prosetín → Bystřice part, which is the untimed through leg here.

- **124 + 849124**, every 120, 1 bus, window 13:00-15:00, 43 entries
  - Bystřice nad Pernštejnem, autobusové nádraží → Prosetín: ok; slots 14:02, real 14:02; exact / within 3 / all 3 / 3 / 5; 38 min; typed 61
  - Prosetín → Olešnice, náměstí: not timed (the bus runs on as 849124)
  - Olešnice, náměstí → Prosetín: ok; slots 13:13, real 13:13; exact / within 3 / all 2 / 2 / 5; 9 min; typed 12
  - Prosetín → Bystřice nad Pernštejnem, autobusové nádraží: not timed (the bus runs on as 124)
- **124 + 122 + 121**, every 120, 1 bus, window 13:00-15:00, 41 entries
  - Bystřice nad Pernštejnem, autobusové nádraží → Prosetín: ok; slots 13:02, real 13:02; exact / within 3 / all 2 / 2 / 4; 23 min; typed 1
  - Prosetín → Štěpánov nad Svratkou, škola: ok; slots 13:26, real 13:26; exact / within 3 / all 2 / 2 / 2; 10 min; typed 25
  - Štěpánov nad Svratkou, škola → Nedvědice, železniční stanice: ok; slots 13:43, real 13:43; exact / within 3 / all 2 / 2 / 2; 20 min; typed 42
  - Nedvědice, železniční stanice → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 14:09, real 14:09; exact / within 3 / all 1 / 1 / 2; 31 min; typed 68

### 122 Dalečín - Vír - Štěpánov nad Svratkou - Nedvědice

Nedvědice :05 hourly 12:05 – 16:05 (12:05, 14:05 to Dalečín), 18:05, 20:05; Vír → Nedvědice 12:17, 14:12, 17:21, 19:25; Dalečín → Vír 13:38, 15:33; Štěpánov – Nedvědice 13:43, 15:43 (the 124 bus). Outstation: in 13:00 – 19:00 six buses arrive at Vír, two leave; the first trips leave Vír 4:21, 5:21, 6:16. The shuttling bus as one circuit every 480 (12:05 Dalečín, 13:38, 14:12, 15:05, 17:21), all exact, 1 bus; 13:05, 14:05 (Dalečín), 16:05 go home to Vír, 18:05 / 19:25 / 20:05 are the same bus's evening. Step 4 FEWER on Nedvědice → Vír (the going-home 13:05 and 16:05 in the window). Passing check ONE WAY at Štěpánov, škola: those trips. Navaznosti 122 #7 → 131, 131 → 122 #12, #16 at Vír: connections between two stops (rozcestí k Dalečínu / u mostu).

- **122**, every 480, 1 bus, window 12:00-18:00, 94 entries
  - Nedvědice, železniční stanice → Dalečín, náves: ok; slots 12:05, real 12:05 14:05; exact / within 3 / all 1 / 1 / 3; 68 min; typed 184
  - Dalečín, náves → Vír, rozcestí k Dalečínu: ok; slots 13:38, real 13:38 15:33; exact / within 3 / all 1 / 1 / 3; 23 min; typed 277
  - Vír, rozcestí k Dalečínu → Nedvědice, železniční stanice: ok; slots 14:12, real 12:17 14:12; exact / within 3 / all 1 / 1 / 5; 31 min; typed 311
  - Nedvědice, železniční stanice → Vír, rozcestí k Dalečínu: FEWER; slots 15:05, real 13:05 15:05 16:05; exact / within 3 / all 1 / 1 / 6; 34 min; typed 364
  - Vír, rozcestí k Dalečínu → Nedvědice, železniční stanice: ok; slots 17:21, real 17:21; exact / within 3 / all 2 / 2 / 3; 32 min; typed 20

### 121 Bystřice nad Pernštejnem - Rožná - Nedvědice

BnP 13:50 → Nedvědice (one way; stops on the 14:09), Nedvědice 14:09 → BnP (on 124 + 122 + 121), u zdravotního střediska 15:36 → Rožná → 15:50 back (on 125 + 121).


### 123 Skorotice - Nedvědice

Nedvědice 14:20, 16:05; Skorotice 14:37, 16:22 (also 5:27, 6:54 mornings). 105 minutes apart; every 120 is 15 minutes off. Every 480 with two slots each way, exact, 1 bus.

- **123**, every 480, 1 bus, window 14:00-17:00, 10 entries
  - Nedvědice, železniční stanice → Skorotice: ok; slots 14:20 16:05, real 14:20 16:05; exact / within 3 / all 2 / 2 / 3; 16 min; typed 319 424
  - Skorotice → Nedvědice, železniční stanice: ok; slots 14:37 16:22, real 14:37 16:22; exact / within 3 / all 2 / 2 / 2; 6 min; typed 336 441

### 125 Sejřek,Bor - Nedvědice

Nedvědice 13:05, 15:05, 17:05; Bor 13:37, 15:22 (to u zdravotního střediska, then on as 121 15:36 to Rožná and 15:50 back, "bez přestupu"). One bus, one circuit every 480, all exact; 17:05 goes home (Bor first trip 4:34). Every 120 fails (15:22 is 15 minutes off :37).

- **125 + 121**, every 480, 1 bus, window 13:00-16:30, 45 entries
  - Nedvědice, železniční stanice → Sejřek, Bor: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 2; 16 min; typed 244
  - Sejřek, Bor → Nedvědice, železniční stanice: ok; slots 13:37, real 13:37; exact / within 3 / all 1 / 1 / 1; 16 min; typed 276
  - Nedvědice, železniční stanice → Sejřek, Bor: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 2; 16 min; typed 364
  - Sejřek, Bor → Nedvědice, u zdravotního střediska: ok; slots 15:22, real 15:22; exact / within 3 / all 1 / 1 / 2; 13 min; typed 381
  - Nedvědice, u zdravotního střediska → Rožná, železniční stanice: ok; slots 15:36, real 14:12 15:36; exact / within 3 / all 1 / 1 / 4; 13 min; typed 395
  - Rožná, železniční stanice → Nedvědice, železniční stanice: ok; slots 15:50, real 14:03 15:50; exact / within 3 / all 1 / 1 / 3; 14 min; typed 409

### 126 Bystřice nad Pernštejnem - Rožná - Dolní Rožínka - Strážek - Moravec - Bobrová,Dolní Bobrová

BnP :05 hourly 12:05 – 16:05 and 18:05: even hours to Radkov (through Moravec), odd hours through Josefov, Bukov, Mitrov to Strážek (15:05 on to Moravec). Radkov :06 odd (17:06 only to Strážek), Strážek 14:01, 18:39. Radkov every 120, exact, 1 bus. Strážek: buses sleep there (first trips 4:13, 5:21, 6:01, 7:20); 13:00 – 19:00 four arrive, two leave. Timed at the inbound rate: 13:05 / 14:01 and 18:05 / 18:39, every 480, all exact, 1 bus. 15:05 (on to Moravec, back by Radkov at 16:19 to Strážek) and 17:06 go home. M rows 126 #101, #103, #105 → 842119 at Moravec ("bez přestupu"): those trips do not run on Tue 15 Dec.

- **126**, every 120, 1 bus, window 14:00-16:00, 40 entries
  - Bystřice nad Pernštejnem, autobusové nádraží → Radkov: ok; slots 14:05, real 14:05; exact / within 3 / all 4 / 4 / 5; 47 min; typed 64
  - Radkov → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 15:06, real 15:06; exact / within 3 / all 3 / 3 / 4; 49 min; typed 5
- **126 Strážek**, every 480, 1 bus, window 12:30-19:30, 63 entries
  - Bystřice nad Pernštejnem, autobusové nádraží → Strážek: ok; slots 13:05, real 13:05 15:05; exact / within 3 / all 1 / 1 / 3; 38 min; typed 244
  - Strážek → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 14:01, real 14:01; exact / within 3 / all 2 / 2 / 4; 49 min; typed 300
  - Bystřice nad Pernštejnem, autobusové nádraží → Strážek: ok; slots 18:05, real 18:05; exact / within 3 / all 1 / 1 / 1; 33 min; typed 64
  - Strážek → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 18:39, real 18:39; exact / within 3 / all 1 / 1 / 1; 26 min; typed 98

### 127 Bystřice nad Pernštejnem - Rozsochy,Kundratice - Bystřice nad Pernštejnem

Loop BnP – Rodkov – Rozsochy – Kundratice – Domanínek – BnP at 13:05 and 14:35 (the 14:35 also at Výrobní), 16:05 half the loop to Kundratice, where the bus sleeps (4:50). Every 90 at 13:05 / 14:35, exact; the 16:05 slot is approximate (the real bus ends at Kundratice). 1 bus. 842130 → 127 M rows at Bystřice (ZDAR to TRADO): connections.

- **127**, every 90, 1 bus, window 13:00-15:00, 20 entries
  - Bystřice nad Pernštejnem, autobusové nádraží → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 13:05 14:35, real 13:05 14:35; exact / within 3 / all 2 / 2 / 5; 42 min; typed 4

### 128 Bystřice nad Pernštejnem - Lísek - Věcov,Jimramovské Pavlovice

One bus: BnP 13:03 → Lísek, Vojtěchov 13:21 → 13:22 → bus station 13:40 (→ station 13:46) → 13:50 station → bus station 14:03 → Věcov 14:27 → 14:36 → 14:59 → 15:03, the same from 15:03 (gymnasium instead of station). Read at the bus station, every 120, four legs within 1 minute, 1 bus.

- **128**, every 120, 1 bus, window 13:00-17:00, 41 entries
  - Bystřice nad Pernštejnem, autobusové nádraží → Lísek, Vojtěchov: ok; slots 13:03 15:03, real 13:03 15:03; exact / within 3 / all 2 / 2 / 4; 18 min; typed 2
  - Lísek, Vojtěchov → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 13:22 15:22, real 13:22 15:23; exact / within 3 / all 1 / 2 / 4; 18 min; typed 21
  - Bystřice nad Pernštejnem, autobusové nádraží → Věcov, Jimramovské Pavlovice: ok; slots 14:03 16:03, real 14:03 16:03; exact / within 3 / all 5 / 5 / 6; 24 min; typed 62
  - Věcov, Jimramovské Pavlovice → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 14:36 16:36, real 14:36 16:36; exact / within 3 / all 2 / 2 / 5; 23 min; typed 95

### 129 Bystřice nad Pernštejnem - Písečné - Dalečín - Jimramov

BnP 12:02 (GAMA), 13:04 (GAMA), 14:32 (from Výrobní 14:18), 15:04, 16:04, 18:00; Jimramov 13:07 (GAMA 13:04), 14:17 (GAMA 14:14), 15:17, 16:17, 17:17, 19:29. Two buses alternate: one 13:04 → 14:14 (GAMA) and 15:04 → 16:17, the other 14:18 → 15:17 → 16:04 → 17:17. Two Simutrans lines every 120 together hourly: 129 (odd :04 / even :14, typed to GAMA as its window trips 13:04 / 14:14; GAMA has no other bus on a modelled line) and 129 Velké Janovice (even :04 / odd :17, window 15:00 – 17:00). Approximate: 15:04 / 16:14 of 129 (the real buses turn at Jimramov, obecní úřad, 3 minutes short), 14:04 and 13:17 of 129 Velké Janovice (the 14:18 from Výrobní is at the bus station 14:32; the 13:07 leaves 10 minutes earlier). M rows 129 → 842135 at Jimramov: connections (ZDAR, it runs through Jimramov).

- **129**, every 120, 1 bus, window 13:00-15:00, 33 entries
  - Bystřice nad Pernštejnem, autobusové nádraží → Jimramov, GAMA: ok; slots 13:04, real 13:04; exact / within 3 / all 2 / 2 / 4; 45 min; typed 3
  - Jimramov, GAMA → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 14:14, real 13:04 14:14; exact / within 3 / all 2 / 2 / 5; 41 min; typed 73
- **129 Velké Janovice**, every 120, 1 bus, window 15:00-17:00, 29 entries
  - Bystřice nad Pernštejnem, autobusové nádraží → Jimramov, obecní úřad: ok; slots 16:04, real 15:04 16:04; exact / within 3 / all 3 / 5 / 12; 38 min; typed 63
  - Jimramov, obecní úřad → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 15:17, real 15:17 16:17; exact / within 3 / all 4 / 4 / 12; 38 min; typed 16

### 131 Bystřice nad Pernštejnem - Vír - Rovečné - Olešnice

At the bus station hourly :33: even hours to Rovečné (12:33, 14:33 from Výrobní, 16:33), odd hours to Olešnice (13:33 from Výrobní, 15:33; 18:03). Back: Rovečné 13:35, 15:30, Olešnice 14:45, 16:15 (19:15 only to Rovečné). The Rovečné bus runs 132 in both its afternoon waits at Rovečné (131 arrives 12:55 / 14:59, 132 leaves 13:12 / 15:07, back 13:33 / 15:28, 131 leaves 13:35 / 15:30; no other bus is at Rovečné then; no M row): 131 + 132 every 240, 8 legs, all exact, its next round is the real 16:33. Olešnice every 480 with two slots each way (bus station 120 apart, Olešnice 90 apart: no common interval), exact, 1 bus. 16:33 and 18:03 / 19:15 go home to Rovečné.

- **131 + 132**, every 240, 1 bus, window 12:30-16:30, 50 entries
  - Bystřice nad Pernštejnem, autobusové nádraží → Rovečné: ok; slots 12:33, real 12:33; exact / within 3 / all 2 / 2 / 5; 22 min; typed 212
  - Rovečné → Věstín, Bolešín: ok; slots 13:12, real 13:12; exact / within 3 / all 1 / 1 / 1; 9 min; typed 11
  - Věstín, Bolešín → Rovečné: ok; slots 13:23, real 13:23; exact / within 3 / all 1 / 1 / 1; 10 min; typed 22
  - Rovečné → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 1 / 5; 23 min; typed 34
  - Bystřice nad Pernštejnem, autobusové nádraží → Rovečné: ok; slots 14:33, real 14:33; exact / within 3 / all 1 / 1 / 3; 26 min; typed 92
  - Rovečné → Věstín, Bolešín: ok; slots 15:07, real 15:07; exact / within 3 / all 1 / 1 / 2; 9 min; typed 126
  - Věstín, Bolešín → Rovečné: ok; slots 15:18, real 15:18; exact / within 3 / all 1 / 1 / 2; 10 min; typed 137
  - Rovečné → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 15:30, real 12:30 15:30; exact / within 3 / all 1 / 1 / 3; 26 min; typed 149
- **131 Olešnice**, every 480, 1 bus, window 13:00-17:00, 33 entries
  - Bystřice nad Pernštejnem, autobusové nádraží → Olešnice, náměstí: ok; slots 13:33 15:33, real 13:33 15:33; exact / within 3 / all 2 / 2 / 4; 41 min; typed 272 392
  - Olešnice, náměstí → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 14:45 16:15, real 14:45 16:15; exact / within 3 / all 3 / 3 / 3; 43 min; typed 344 434

### 132 Rovečné - Věstín,Bolešín

On the card of 131.


### 133 Rovečné - Bystré - Ubušínek - Jimramov

Rovečné 12:02 (GAMA), 14:02, 16:02; Jimramov 13:15 (GAMA), 14:45 (to Bystré, then Sulkovec, Polom, Rovečné 15:40: three trips the bus runs straight through), 16:45. Every 120 Rovečné :02 even / Jimramov :45 even, 1 bus; read at Nyklovice, u kapličky so the 14:45 counts. branch_check SLOT-BRANCH and path_check: the 14:45 slot trip ends at Bystré, městský úřad (the chain goes on to Rovečné); the line types the 16:45's straight road. 12:45 is approximate (the real 13:15 from GAMA). M row 133 #4 → 131 #8 at Rovečné ("bez přestupu", 7:02, morning only).

- **133**, every 120, 1 bus, window 14:00-17:00, 23 entries
  - Rovečné → Jimramov, obecní úřad: ok; slots 14:02 16:02, real 14:02 16:02; exact / within 3 / all 3 / 3 / 5; 41 min; typed 61
  - Jimramov, obecní úřad → Rovečné: ok; slots 14:45 16:45, real 14:45 16:45; exact / within 3 / all 3 / 3 / 6; 28 min; typed 104

### 334 Bystřice nad Pernštejnem - Nedvědice - Tišnov

Hourly BnP :05 (to 16:05; 18:05 only to Nedvědice), Tišnov :09 (to 17:09), 2 buses. Tišnov (Jihomoravský kraj) is the end of the line; interline.txt lists 334 → 729333 / 729331 at Tišnov (5 and 4 of 5 arrivals, 17 and 7 min, one way): 334 turns on its own every hour there, so these are connections.

- **334**, every 60, 2 buses, window 14:00-16:00, 42 entries
  - Bystřice nad Pernštejnem, autobusové nádraží → Tišnov, železniční stanice: ok; slots 14:05 15:05, real 14:05 15:05; exact / within 3 / all 9 / 9 / 9; 45 min; typed 4
  - Tišnov, železniční stanice → Bystřice nad Pernštejnem, autobusové nádraží: ok; slots 14:09 15:09, real 14:09 15:09; exact / within 3 / all 8 / 8 / 9; 46 min; typed 8

## Found in the data

- Plan: 842101 (ZDAR) is half of the Velké Meziříčí town line 101 and 844109 (ČSAD AUTOBUSY České Budějovice) half of 109; the plan puts both on Žďársko. They are read and typed here; the coordinator moves them (Žďársko reads them but does not model them).
- 846001 (MHD Bystřice nad Pernštejnem) has a timetable valid 13 – 31 Dec 2026 only; the export holds no later version.
- 841109 has two versions valid 13 Dec 2026 – 11 Dec 2027 (7706.zip, 13321.zip); 7706.zip is the full one.
- 844109 writes its stops with "[ZR]" ("Měřín [ZR],nám."); the tag is stripped. 844109 #3 and 841109 #3 are the same 7:11 school trip.
- 20 trips list a stop twice in a row (a detour row); the local reader keeps it once.
- Coverage leans on two neighbouring sheets designed at the same time (`config.other_sheets`): Třebíčsko 105 (Trnava) and 423 (Rudíkov, škola), Žďársko 145 (Dobrá Voda). Rerun when they change.

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Plates: there is no vehicle source yet. Worth checking first: 131 + 132 (no M row), the 121 14:09 on 124 + 122 + 121, the 115 + 103 legs after 16:15, the 116 station shuttles, and which buses go home to Vír, Strážek, Hodov and Milešín.
- Guaranteed connections and timed hubs; stands.
- The sheet page and buses: 04_roster and 06_render were not run.

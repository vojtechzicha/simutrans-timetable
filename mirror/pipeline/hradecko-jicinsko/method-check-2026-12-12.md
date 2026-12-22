# Method check, Hradecko · Jičínsko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. Every licence of `scope.json` was read from the version valid on the day; the trip counts equal `scope.json` except 611106 (17 against 18: its 13 – 20 Dec diversion version is too short to model, the regular one is read). Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 53 lines of the sheet: 52 with Simutrans lines; 315 has its own line and its through buses on the card of 107; 100412 (PID 412) is on the PID sheet Mladoboleslavsko. 73 Simutrans lines, 107 buses.
- 168 timed legs: 168 pass Step 4 in the window on the sheet, 0 do not.
- Coverage: 890 stops served 13:00-19:00, 865 on a line here, 11 on the PID 412 card (Mladoboleslavsko), 14 listed with reasons (`coverage_exceptions`, one owner check): Máslojedy, obec, Kozojedy, odbočka Volanice, Nový Bydžov, Zábědov, prům.zóna, Šárovcova Lhota, truhlárna, Jičín, Popovice, cihelna, Kacákova Lhota, Náchodsko, Kacákova Lhota, odbočka Náchodsko, Zelenecká Lhota, hostinec, Staré Hrady, rozcestí, Jaroměř, Josefov, škola, Hradec Králové, Slatina, zastávka, Hradec Králové, Slatina, zahrádky, Hradec Králové, Sněžka, Hradec Králové, Stoletá.
- branch_check: 2 flags (551: 551's two Sobotka ends, joined by a hop without passengers). path_check: 5 slots on another road (103, 112, 112, 151, 508), each named on its card: 103 14:40 by Stará Voda and Káranice; 112 13:10 and 14:08 by Josefov, škola, Divec and Slatina; 151 14:57 by Otmarka and Vysočany; 508 15:45 by Kacákova Lhota, Náchodsko. Every one is a slot of a row whose stop list is the road most of its own slots run.
- passing_check: EACH WAY on 100412 (PID 412, not modelled here); ONE WAY on 101, 105, 107, 507, 536, 315, 503, 530. Each is the off-pattern trips or the untimed through legs, named under the line.
- 36 timed legs have no slot in their window (every-240 and every-480 rows, and the trips typed at their eight-hour repeat), so Step 4 and path_check say nothing about them; every typed slot was compared by hand with the real trip it stands for (named on its card).
- The longest stop list has 100 entries (108; the limit is 255).
- One owner check: the stops listed for coverage (each place a line of its own or not). Every other choice below is settled by a rule.
- Every timed leg passes Step 4 in the window on the sheet. Read in each line's own model hour (no hand anchor or window), 23 legs do not; they are approximate or are trips typed at their repeat, listed here and named on their cards:
  - 101 101, from Hradec Králové, Terminál HD: window 13:50-15:50, slots 14:05 15:05, real 14:05 14:45 15:05 15:45
  - 101 101, from Nový Bydžov, Terminál HD: window 13:50-15:50, slots 14:05 15:05(-), real 14:05 14:50 15:25
  - 101 101 Měník, from Měník, Libeň: window 13:50-15:50, slots 14:51(-), real none
  - 101 101 Přím, from Nechanice, náměstí: window 13:50-15:50, slots 15:05(-), real none
  - 102 102, from Nový Bydžov, Terminál HD: window 15:30-17:30, slots 16:15 17:15(-), real 16:15
  - 105 105 Řehoty, from Králíky, Řehoty: window 14:30-16:30, slots 15:13(-), real none
  - 112 112, from Hradec Králové, Terminál HD: window 15:30-17:30, slots 15:50 16:50(-), real 15:50 16:45
  - 112 112, from Jaroměř, pod náměstím: window 15:30-17:30, slots 16:08 17:08(-), real 16:06
  - 150 150, from Nový Bydžov, Terminál HD: window 15:30-17:30, slots 16:05 17:05(-), real 16:05
  - 151 151 Vysočany, from Mlékosrby, prodejna: window 14:10-16:10, slots 15:15(-), real none
  - 152 152, from Nový Bydžov, Terminál HD: window 15:30-17:30, slots 16:00(-), real none
  - 152 152, from Chlumec n.Cidl., železniční stanice: window 15:30-17:30, slots 16:45(-), real none
  - 155 155, from Nový Bydžov, Terminál HD: window 15:30-17:30, slots 17:05(-), real none
  - 370 370, from Liberec, autobusové nádraží: window 15:30-17:30, slots 17:25(-), real none
  - 370 370, from Hradec Králové, Terminál HD: window 15:30-17:30, slots 16:25(-), real 16:30
  - 530 530, from Špindlerův Mlýn, autobusová stanice: window 15:30-17:30, slots 17:13(-), real none
  - 530 530 Nová Paka, from Nová Paka, autobusová stanice: window 15:30-17:30, slots 17:10(-), real 16:11
  - 585 585 Keteň, from Kopidlno, náměstí: window 15:30-17:30, slots 16:00(-), real none
  - 514 514, from Ostroměř, škola: window 15:30-17:30, slots 17:00(-), real none
  - 520 520, from Miletín, náměstí: window 15:30-17:30, slots 17:15(-), real 16:55
  - 521 521, from Hořice, autobusová stanice: window 15:30-17:30, slots 17:10(-), real none
  - 538 538 + 536, from Nová Paka, autobusová stanice: window 15:30-17:30, slots 17:15(-), real none
  - 635001 MHD Nová Paka, from Nová Paka, J.Grafka: window 15:30-17:30, slots 15:36(-) 17:15(-), real none

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 101 | 60 | 2 | 2 | 4.5 (from 13:00) | 48 |
| 101 Měník | 480 | 1 | 0.25 | 4.5 (from 13:00) | 27 |
| 101 Přím | 480 | 2 | 0.25 | 4.5 (from 13:00) | 30 |
| 102 | 60 | 3 | 2 | 2 (from 13:00) | 63 |
| 103 | 60 | 3 | 2 | 2 (from 13:50) | 67 |
| 104 | 480 | 1 | 0.5 | 1.5 (from 14:40) | 51 |
| 105 | 480 | 1 | 0.25 | 3 (from 13:10) | 65 |
| 105 Skřivany | 480 | 1 | 0.25 | 3 (from 13:10) | 65 |
| 105 Nerošov | 480 | 2 | 0.25 | 3 (from 13:10) | 82 |
| 105 Řehoty | 480 | 1 | 0.25 | 3 (from 13:10) | 11 |
| 106 | 60 | 2 | 2 | 2.5 (from 13:10) | 39 |
| 107 | 480 | 2 | 0.5 | 2.5 (from 13:20) | 75 |
| 315 + 107 | 480 | 1 | 0.62 | 2.5 (from 13:20) | 46 |
| 107 + 315 | 480 | 1 | 0.62 | 2.5 (from 13:20) | 54 |
| 315 | 480 | 1 | 0.5 | 2.5 (from 13:40) | 54 |
| 108 | 480 | 2 | 0.75 | 2 (from 13:00) | 46 |
| 109 | 60 | 2 | 2 | 2 (from 13:40) | 53 |
| 110 | 480 | 1 | 0.5 | 3 (from 13:00) | 64 |
| 110 Třebechovice | 480 | 1 | 0.5 | 3 (from 13:00) | 41 |
| 112 | 60 | 3 | 2 | 2.5 (from 14:50) | 65 |
| 112 Divec | 480 | 1 | 0.25 | 2.5 (from 14:50) | 30 |
| 311 | 60 | 3 | 2 | 2 (from 13:00) | 67 |
| 150 | 60 | 3 | 2 | 2 (from 13:00) | 65 |
| 151 | 60 | 1 | 2 | 2.5 (from 13:00) | 24 |
| 151 Vysočany | 480 | 1 | 0.25 | 2.5 (from 13:00) | 18 |
| 152 | 120 | 1 | 1 | 1 (from 13:00) | 42 |
| 154 | 480 | 1 | 0.5 | 1 (from 13:10) | 54 |
| 155 | 120 | 2 | 1 | 2.5 (from 13:00) | 70 |
| 155 Vysoké Veselí | 120 | 1 | 1 | 2.5 (from 13:00) | 28 |
| 156 | 480 | 1 | 0.25 | 1 (from 13:30) | 30 |
| 173 | 480 | 1 | 0.25 | 1 (from 13:00) | 25 |
| 853 | 480 | 1 | 0.5 | 1 (from 13:00) | 49 |
| 370 | 120 | 3 | 1 | 1 (from 13:00) | 130 |
| 504 | 480 | 3 | 0.5 | 3 (from 13:10) | 60 |
| 504 fast | 120 | 2 | 1 | 3 (from 13:10) | 60 |
| 530 | 120 | 3 | 1 | 3 (from 15:10) | 132 |
| 530 Nová Paka | 120 | 2 | 1 | 3 (from 15:10) | 70 |
| 610001 | 480 | 2 | 0.25 | 0 (from 13:00) | 310 |
| 503 | 480 | 1 | 0.5 | 2.5 (from 13:40) | 33 |
| 503 Dětenice | 120 | 1 | 1 | 2.5 (from 13:40) | 43 |
| 507 | 120 | 1 | 1 | 4 (from 13:50) | 35 |
| 507 Lužany | 120 | 1 | 1 | 4 (from 13:50) | 35 |
| 508 | 60 | 2 | 2 | 3 (from 13:00) | 38 |
| 508 Řeheč | 480 | 1 | 0.25 | 3 (from 13:00) | 18 |
| 509 | 480 | 1 | 0.25 | 3 (from 14:20) | 40 |
| 509 Libáň | 480 | 1 | 0.25 | 3 (from 14:20) | 61 |
| 510 | 480 | 1 | 1 | 2 (from 13:30) | 17 |
| 511 | 480 | 1 | 0.5 | 2 (from 13:20) | 25 |
| 512 | 120 | 1 | 1 | 1 (from 13:00) | 36 |
| 511 + 512 | 480 | 1 | 0.38 | 1 (from 13:00) | 28 |
| 513 | 240 | 1 | 2 | 2.5 (from 14:10) | 36 |
| 515 | 480 | 3 | 0.75 | 1.5 (from 13:00) | 73 |
| 571 | 480 | 1 | 0.12 | 0.5 (from 13:30) | 13 |
| 585 | 180 | 2 | 0.67 | 2 (from 13:00) | 65 |
| 585 Chroustov | 480 | 1 | 0.25 | 2 (from 13:00) | 42 |
| 585 Keteň | 480 | 1 | 0.5 | 2 (from 13:00) | 67 |
| MHD Jičín | 120 | 1 | 1 | 1 (from 13:00) | 36 |
| 723 | 120 | 2 | 1 | 1.5 (from 13:00) | 60 |
| 735 | 480 | 1 | 0.25 | 1.5 (from 13:10) | 55 |
| 551 | 480 | 1 | 0.62 | 1 (from 13:00) | 52 |
| 514 | 120 | 1 | 1 | 1 (from 15:00) | 56 |
| 520 | 240 | 1 | 2 | 2.5 (from 13:00) | 39 |
| 521 | 120 | 1 | 1 | 1 (from 13:00) | 55 |
| 523 | 480 | 1 | 0.25 | 1.5 (from 13:20) | 27 |
| 524 | 480 | 1 | 0.5 | 1 (from 13:00) | 37 |
| 525 | 480 | 1 | 0.25 | 0 (from 13:00) | 15 |
| 536 | 120 | 3 | 2 | 2.5 (from 13:00) | 58 |
| 536 Přibyslav | 480 | 1 | 0.38 | 2.5 (from 13:00) | 42 |
| 538 + 536 | 120 | 1 | 1 | 0.5 (from 13:00) | 23 |
| 535 | 480 | 1 | 0.62 | 1 (from 13:10) | 50 |
| 537 | 480 | 1 | 0.38 | 1.5 (from 13:10) | 20 |
| 539 | 240 | 1 | 1 | 1.5 (from 13:20) | 34 |
| MHD Nová Paka | 480 | 1 | 0.5 | 0 (from 13:00) | 32 |

## Buses that change line

Every terminus was read: Navaznosti.txt "M" rows of every licence here and of the licences of other sheets that name a line here (a row counts as a through bus only with "přímý vůz"; "navazuje" alone is a connection), the national list `cr-plan/data/derived/interline.json`, and constant waits at the termini.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 107 ⇄ 315 | Hořiněves, hospoda U Šáfrů | M rows: 107 14:29 → 315 14:35, 107 16:29 → 315 16:30, 107 17:56 → 315 17:58; 315 14:34 → 107 14:35, 315 16:29 → 107 16:30 (and 9:25, 9:39, 4:39, 5:21 in the morning). Every short 107 trip runs through. | Yes: 315 + 107 and 107 + 315, every 480, 1 bus each; 17:56 → Habřina off. |
| 538 → 536 | Pecka, náměstí | M rows 13:38 → 13:43 and 15:38 → 15:43, both afternoon 538 trips. | Yes: 538 + 536 every 120, 1 bus. |
| 511 → 512 | Mladějov, knihovna | M row 18:03 → 18:05, the only afternoon bus to Hubojedy and Libošovice. | Yes: 511 + 512 every 480 (the place's only service). |
| 312 → 315 (→ 107) | Velichovky, Hustířany | M row 662312 13:52 → 662315 13:54 (Náchodsko 312, once a day). | No as a joint line (once); the empty run of 315 + 107 follows its road. Reported to Náchodsko. |
| 306 → 315 | Jaroměř, Husova | M row 662306 14:35 → 662315 14:39 (Náchodsko, once). | No: sentence on the card of 315. Reported. |
| 112 ⇄ 330 | Jaroměř, Terminál HD | M rows 112 15:48 → 330 15:50, 330 18:04 → 112 18:06 (Náchodsko, once each way). | No: sentence on the card. Reported. |
| 536 ⇄ 535 | Nová Paka, autobusová stanice | M rows 536 8:57 → 535 9:10, 535 10:53 → 536 11:03, 536 14:57 → 535 15:05 (once in the afternoon). | No: sentence on the cards of 535 and 536. |
| 108 → 107 | Velký Vřešťov | M row 17:25 HK → VV 18:04 → 107 18:05 to Dvůr Králové (once). | No: sentence on the card of 108. |
| 311 → 312, 314 | Jaroměř | M rows 19:21 → 19:25 and 9:15 → 9:22 (Náchodsko), outside the afternoon. | No. Reported. |
| 106 → 104 | Nechanice | M row 19:57 → 20:00, evening. | No. |
| 151 → 152, 152 → 173, 607 → 151 | Chlumec, železniční stanice | M rows 6:16, 7:04, 7:09 (607 is Pardubicko's), morning. | No. |
| 520 ⇄ 522, 520 → 507, 454 → 530 | Miletín, Lázně Bělohrad, Vrchlabí | M rows 7:23, 10:15, 6:50, 7:25 (522 and 454 are Trutnovsko's), morning. | No. Reported. |
| 670501, 670350, 671501, 670370, 671370 → 412, 504, 370, 690405 | Jičín, autobusová stanice | "navazuje" rows without "přímý vůz": guaranteed connections. | No. |
| 662111 → 105 | Hradec Králové, Terminál HD | interline: 4 of 5 arrivals 2 minutes before 105 leaves; Transdev (111) against BusLine (105), no M row. | No: chance at a hub. |
| 503 → 515, 503 → 412 | Jičín, autobusová stanice | interline: 4 of 6 arrivals 17 minutes before; one way, no M row; several lines fit at Jičín. | No. |
| 723 → MB 34 | Mladá Boleslav | interline 15 minutes; another operator (city line). | No. |
| Lines inside one licence | 503, 508, 509, 513, 524 | M rows joining trips of the same line at Vysoké Veselí, Markvartice, Zelenecká Lhota, Kyje, Železnice, Sadová. | The turns are kept as in the timetable. |

## Line by line

### 101 Hradec Králové-Dolní Přím-Nechanice-Nový Bydžov

Hradec Králové → Nový Bydžov :05 all day (13:05 to 19:05), Nový Bydžov → Hradec Králové :05 except 15:05 (14:50 and 15:25 instead). Every 60 at :05 both ways, exact 11 and 9 times; window 16:00 – 18:00, the line's own peak (default window 13:30 – 15:30 has the empty Nový Bydžov 15:05, listed below). Fast trips 13:45, 14:45, 15:45 (36 minutes, a subset of the stops): Step 8, stops on the line, listed. 14:55 to Nechanice through Horní and Nový Přím, back only 7:05: those two settlements have no other bus, so 101 Přím every 480 with both real trips (7:05 typed at its repeat 15:05), 2 buses because the 15:05 leaves before the 14:55 arrives. 13:55 Nový Bydžov – Měník, Libeň through Zdechovice and its only return 6:51: 101 Měník every 480, 1 bus.

- **101**, every 60, 2 buses, window 16:00-18:00
  - Hradec Králové, Terminál HD → Nový Bydžov, Terminál HD: ok; slots 16:05 17:05, real 16:05 17:05; exact / within 3 / all 11 / 11 / 18; 48 min; typed 4
  - Nový Bydžov, Terminál HD → Hradec Králové, Terminál HD: ok; slots 16:05 17:05, real 16:05 17:05; exact / within 3 / all 9 / 9 / 18; 48 min; typed 4
- **101 Měník**, every 480, 1 bus, window 6:30-14:30
  - Nový Bydžov, Terminál HD → Měník, Libeň: ok; slots 13:55, real 13:55; exact / within 3 / all 1 / 1 / 1; 13 min; typed 294
  - Měník, Libeň → Nový Bydžov, Terminál HD: ok; slots 6:51, real 6:51; exact / within 3 / all 1 / 1 / 1; 27 min; typed 350
- **101 Přím**, every 480, 2 buses, window 7:00-15:00
  - Hradec Králové, Terminál HD → Nechanice, náměstí: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 1 / 1; 30 min; typed 354
  - Nechanice, náměstí → Hradec Králové, Terminál HD: ok; slots 7:05, real 7:05; exact / within 3 / all 1 / 1 / 1; 30 min; typed 364

### 102 Hradec Králové-Libčany-Boharyně-Nový Bydžov

Hradec Králové :45 13:45 – 16:45 (12:50, 18:45 off), Nový Bydžov :15 13:15, 15:15, 16:15 (14:10 by Těchlovice off, 12:15, 18:15). Every 60, 3 buses (49 + 41 + 63 + 27 = 180 minutes round). Stop lists: out the road of the 16:45 (Radostov, Boharyně, hospoda, Zvíkov), back of the 15:15 (Kosičky, Kosice), both the commonest of their own slots.

- **102**, every 60, 3 buses, window 14:30-16:30
  - Hradec Králové, Terminál HD → Nový Bydžov, Terminál HD: ok; slots 14:45 15:45, real 14:45 15:45; exact / within 3 / all 7 / 7 / 11; 57 min; typed 44
  - Nový Bydžov, Terminál HD → Hradec Králové, Terminál HD: ok; slots 15:15 16:15, real 15:15 16:15; exact / within 3 / all 6 / 7 / 10; 63 min; typed 14

### 103 Hradec Králové-Urbanice-Roudnice-Obědovice-Mlékosrby-Chlumec n.Cidl.

Hradec Králové :20 13:20 – 17:20 (16:20 ends at Kosice, read with core_to Kosice; 19:20 to Chlumec, náměstí), Chlumec :40 14:40 – 16:40, 18:40 (12:55 off). Every 60, window 14:00 – 16:00, 3 buses. Out by the road of the 14:20 (Libčany, pošta; 3 of 5 slots), back by the 15:40 (3 of 4); the 14:40 round Stará Voda and Káranice is named.

- **103**, every 60, 3 buses, window 14:00-16:00
  - Hradec Králové, Terminál HD → Chlumec n.Cidl., železniční stanice: ok; slots 14:20 15:20, real 14:20 15:20; exact / within 3 / all 6 / 7 / 7; 67 min; typed 19
  - Chlumec n.Cidl., železniční stanice → Hradec Králové, Terminál HD: ok; slots 14:40 15:40, real 14:40 15:40; exact / within 3 / all 5 / 5 / 8; 61 min; typed 39

### 104 Hradec Králové-Libčany-Roudnice-Boharyně-Nechanice

Hradec Králové 12:25, 15:00, 18:20, Nechanice 13:05, 15:27 (short road by Želí), 16:35. N 13:05 → HK 13:50, HK 15:00 → N 15:51, N 16:35 → HK 17:16, HK 18:20 → N 19:08 follow each other: one circuit every 480, four legs each with its own trip's stops (this covers Libčany, jídelna and sklad and Radíkovice, ZD), 1 bus. 12:25 and 15:27 off.

- **104**, every 480, 1 bus, window 15:30-17:30
  - Nechanice, náměstí → Hradec Králové, Terminál HD: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 45 min; typed 244. Stands for the real 13:05
  - Hradec Králové, Terminál HD → Nechanice, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 51 min; typed 359. Stands for the real 15:00
  - Nechanice, náměstí → Hradec Králové, Terminál HD: ok; slots 16:35, real 16:35; exact / within 3 / all 1 / 1 / 4; 41 min; typed 454
  - Hradec Králové, Terminál HD → Nechanice, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 48 min; typed 79. Stands for the real 18:20

### 105 Hradec Králové-Hrádek-Nechanice-Myštěves-Králíky-Nový Bydžov

Seven afternoon trips, no interval: Hradec Králové 12:37, 14:25 (by Nerošov, Stračov, Pšánky), 15:25, 17:25, 19:25, 16:25 to Myštěves; Nový Bydžov 13:20, 15:05 (Sloupno, Skřivany), 15:45 (Řehoty), 17:25. The buses that chain: HK 15:25 → NB 16:29, NB 17:25 → HK; NB 15:05 → HK 16:10, HK 17:25 → NB: 105 and 105 Skřivany, every 480, 1 bus each, each leg on its own road. Nerošov and Řehoty have no other bus: 105 Nerošov (HK 14:25, with the only return 6:03 at its repeat 14:03; 2 buses) and 105 Řehoty (NB 13:32, back 7:13 at its repeat 15:13; 1 bus). 12:37, 13:20, 15:45, 16:25, 19:25 off; Králíky short 14:30 / 14:39 off.

- **105**, every 480, 1 bus, window 14:30-16:30
  - Hradec Králové, Terminál HD → Nový Bydžov, Terminál HD: ok; slots 15:25, real 15:25; exact / within 3 / all 1 / 1 / 6; 64 min; typed 384
  - Nový Bydžov, Terminál HD → Hradec Králové, Terminál HD: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 65 min; typed 24. Stands for the real 17:25
- **105 Skřivany**, every 480, 1 bus, window 14:30-16:30
  - Nový Bydžov, Terminál HD → Hradec Králové, Terminál HD: ok; slots 15:05, real 15:05 15:45; exact / within 3 / all 1 / 1 / 5; 65 min; typed 364
  - Hradec Králové, Terminál HD → Nový Bydžov, Terminál HD: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 64 min; typed 24. Stands for the real 17:25
- **105 Nerošov**, every 480, 2 buses, window 14:10-14:40
  - Hradec Králové, Terminál HD → Nový Bydžov, Terminál HD: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 2; 73 min; typed 324
  - Nový Bydžov, Terminál HD → Hradec Králové, Terminál HD: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 82 min; typed 302. Stands for the real 6:03
- **105 Řehoty**, every 480, 1 bus, window 13:00-14:00
  - Nový Bydžov, Terminál HD → Králíky, Řehoty: ok; slots 13:32, real 13:32; exact / within 3 / all 1 / 1 / 3; 11 min; typed 271
  - Králíky, Řehoty → Nový Bydžov, Terminál HD: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 10 min; typed 372. Stands for the real 7:13

### 106 Hradec Králové-Třesovice-Nechanice

Hradec Králové 13:17, 14:17, 15:20, 17:20, 19:20; Nechanice 13:15, 14:02, 15:02, 16:02. Every 60 HK :20 (14:17 within 3), Nechanice :02, window 14:00 – 16:00, 2 buses; the bus turns at Nechanice in 1 to 3 minutes as in the timetable. 13:15 and 13:17 off. Short diversion version (13 – 20 Dec) not used.

- **106**, every 60, 2 buses, window 14:00-16:00
  - Hradec Králové, Terminál HD → Nechanice, náměstí: ok; slots 14:20 15:20, real 14:17 15:20; exact / within 3 / all 5 / 7 / 9; 39 min; typed 19
  - Nechanice, náměstí → Hradec Králové, Terminál HD: ok; slots 14:02 15:02, real 14:02 15:02; exact / within 3 / all 3 / 3 / 7; 38 min; typed 1

### 107 Hradec Králové-Hořiněves-Velký Vřešťov-Dubenec-Dvůr Králové n.L.

Two groups. BusLine to Dvůr Králové: HK 13:00 (Plotiště, Předměřice), 15:05; DK 12:40, 14:45 (Dubenec, Lanžov), 16:40, every bus on another road: every 480 with the real 13:00 / 15:05 and 14:45 / 16:40, exact, 2 buses; DK 12:40 off. Transdev and BusLine short trips HK – Hořiněves: every one runs through Hořiněves as 315 by Navaznosti M rows (14:29 → 14:35, 16:29 → 16:30, 17:56 → 17:58 one way, 14:34 → 14:35, 16:29 → 16:30 the other), so they are two through lines with 315: 315 + 107 (Hustířany 13:54 → HK 15:00, HK 16:05 → Jaroměř 17:16) and 107 + 315 (HK 14:00 → Velichovky 15:21, Jaroměř 15:35 → HK 16:55), 1 bus each, Hořiněves untimed (0 to 6 minutes there). Each closes its round without passengers: Jaroměř → Hustířany follows the real bus of the 13:54, which comes as 312 from Jaroměř 13:23 (M row 662312 → 662315); Velichovky → Jaroměř has no evidence (the bus's next trip is not in the timetable). HK 15:15 to Sendražice and 17:30 to Habřina off.

- **107**, every 480, 2 buses, window 15:30-17:30
  - Hradec Králové, Terminál HD → Dvůr Králové nad Labem, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 5; 67 min; typed 239 364. Stands for the real 13:00, 15:05
  - Dvůr Králové nad Labem, autobusová stanice → Hradec Králové, Terminál HD: ok; slots 16:40, real 16:40; exact / within 3 / all 2 / 2 / 5; 75 min; typed 344 459
- **315 + 107**, every 480, 1 bus, window 15:30-17:30
  - Velichovky, Hustířany, točna → Hořiněves, hospoda U Šáfrů: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 40 min; typed 293. Stands for the real 13:54
  - Hořiněves, hospoda U Šáfrů → Hradec Králové, Terminál HD: not timed (the bus runs on as 107)
  - Hradec Králové, Terminál HD → Hořiněves, hospoda U Šáfrů: ok; slots 16:05, real 16:05; exact / within 3 / all 1 / 1 / 4; 24 min; typed 424
  - Hořiněves, hospoda U Šáfrů → Jaroměř, Terminál HD: not timed (the bus runs on as 315)
  - Jaroměř, Terminál HD → Velichovky, Hustířany, točna: not timed (empty, no stops on the way)
- **107 + 315**, every 480, 1 bus, window 15:30-17:30
  - Hradec Králové, Terminál HD → Hořiněves, hospoda U Šáfrů: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 7; 29 min; typed 299. Stands for the real 14:00
  - Hořiněves, hospoda U Šáfrů → Velichovky, točna: not timed (the bus runs on as 315)
  - Velichovky, točna → Jaroměř, Husova: not timed (empty, no stops on the way)
  - Jaroměř, Husova → Hořiněves, hospoda U Šáfrů: ok; slots 15:35, real 15:35; exact / within 3 / all 1 / 1 / 4; 54 min; typed 394
  - Hořiněves, hospoda U Šáfrů → Hradec Králové, Terminál HD: not timed (the bus runs on as 107)

### 315 Jaroměř-Habřina-Smiřice-Hořiněves

Jaroměř 12:30 (pod náměstím), 14:39 (Husova, the bus of 306 from Náchod, M row once), 15:35 (Husova, through to 107); Hořiněves 13:35, 15:35 (own), 14:35 and 16:30 (from 107), 17:58 to Habřina. The own turns: every 480 Jaroměř [12:30, 14:39] read at Husova (knot), Hořiněves [13:35, 15:35], exact, 1 bus; out by the road of the 14:39 (Černožice, Račice, váha), back through Lužany. The through trips are on 107.

- **315**, every 480, 1 bus, window 13:50-15:50
  - Jaroměř, pod náměstím → Hořiněves, hospoda U Šáfrů: ok; slots 14:37, real 14:37 15:33; exact / within 3 / all 1 / 2 / 4; 52 min; typed 208 336
  - Hořiněves, hospoda U Šáfrů → Jaroměř, pod náměstím: ok; slots 15:35, real 15:35; exact / within 3 / all 2 / 2 / 5; 54 min; typed 274 394

### 108 Hradec Králové-Všestary-Máslojedy-Hořiněves-Velký Vřešťov-Boháňka

HK 12:40, 14:50, 16:15 → Cerekvice, back 13:22, 15:40, 16:58, each 4 to 12 minutes after arrival; three roads back. No even interval; every 480 with six legs each on its own trip's road (Světí, střed is on the 13:22), 2 buses (the 16:15 leaves before the 15:40 is back). The 17:25 runs on at Velký Vřešťov as 107 to Dvůr Králové (M row, once): named. Short trip to Hořiněves, odbočka železniční zastávka 13:55 / 14:33 off.

- **108**, every 480, 2 buses, window 15:30-17:30
  - Hradec Králové, Terminál HD → Cerekvice n.Bystř., náves: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 38 min; typed 219. Stands for the real 12:40
  - Cerekvice n.Bystř., náves → Hradec Králové, Terminál HD: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 46 min; typed 261. Stands for the real 13:22
  - Hradec Králové, Terminál HD → Cerekvice n.Bystř., náves: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 38 min; typed 349. Stands for the real 14:50
  - Cerekvice n.Bystř., náves → Hradec Králové, Terminál HD: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 2; 45 min; typed 399
  - Hradec Králové, Terminál HD → Cerekvice n.Bystř., náves: ok; slots 16:15, real 16:15; exact / within 3 / all 1 / 1 / 2; 34 min; typed 434
  - Cerekvice n.Bystř., náves → Hradec Králové, Terminál HD: ok; slots 16:58, real 16:58; exact / within 3 / all 1 / 1 / 2; 37 min; typed 477

### 109 Hradec Králové-Osice-Křičeň-Lázně Bohdaneč-Pardubice

HK :35 14:35 – 17:35, Lázně Bohdaneč :38 14:38 – 16:38; exact every 60, window 15:00 – 17:00, 2 buses. 12:30 both ways and 18:55 off; one morning trip to Pardubice.

- **109**, every 60, 2 buses, window 15:00-17:00
  - Hradec Králové, Terminál HD → Lázně Bohdaneč, autobusové nádraží: ok; slots 15:35 16:35, real 15:35 16:35; exact / within 3 / all 5 / 5 / 9; 53 min; typed 34
  - Lázně Bohdaneč, autobusové nádraží → Hradec Králové, Terminál HD: ok; slots 15:38 16:38, real 15:38 16:38; exact / within 3 / all 5 / 5 / 9; 44 min; typed 37

### 110 110 Hradec Králové-Třebechovice p.Oreb.-Opočno-Dobruška

Transdev 110, mostly in okres Rychnov: HK 12:25 → Dobruška 13:29, Dobruška 13:40 → Třebechovice, Masarykovo nám. 14:18, 14:33 → Jeníkovice 14:39, 14:40 → HK 15:20 (the trips join with 6 to 15 minutes): one circuit every 480, 1 bus. Dobruška 14:53 / 16:38 → Třebechovice, Třebechovice 15:50 / 17:32 → Dobruška or Jílovice (core_to Jílovice): 110 Třebechovice every 480, 1 bus. HK 14:04, 19:38, Dobruška 19:23 and Třebechovice 12:47 off.

- **110**, every 480, 1 bus, window 12:00-16:00
  - Hradec Králové, Terminál HD → Dobruška, autobusová stanice: ok; slots 12:25, real 12:25 14:04; exact / within 3 / all 1 / 1 / 4; 64 min; typed 204
  - Dobruška, autobusová stanice → Třebechovice pod Orebem, Masarykovo náměstí: ok; slots 13:40, real 13:40 14:53; exact / within 3 / all 1 / 1 / 7; 38 min; typed 279
  - Třebechovice pod Orebem, Masarykovo náměstí → Jeníkovice, kostel: ok; slots 14:33, real 12:50 14:33; exact / within 3 / all 1 / 1 / 5; 6 min; typed 332
  - Jeníkovice, kostel → Hradec Králové, Terminál HD: ok; slots 14:40, real 13:08 14:40; exact / within 3 / all 1 / 1 / 2; 40 min; typed 339
- **110 Třebechovice**, every 480, 1 bus, window 13:00-15:00
  - Dobruška, autobusová stanice → Třebechovice pod Orebem, železniční stanice: ok; slots 14:53, real 14:53; exact / within 3 / all 2 / 2 / 3; 41 min; typed 352 457
  - Třebechovice pod Orebem, železniční stanice → Dobruška, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 2; 41 min; typed 31 409. Stands for the real 15:50, 17:32

### 112 112 Jaroměř-Josefov-Libřice-Černilov-Hradec Králové

HK :50 13:50 – 15:50 (12:45, 16:45, 18:47 off), Jaroměř, pod náměstím :08 (13:10, 14:08, 16:06, 18:06; 15:24 from Husova off). Every 60, window 13:00 – 15:00 (in the default 15:30 – 17:30 the 16:50 and 17:08 slots are empty, listed), 3 buses. Both ways through Černilov and Pouchov (the commonest of the slots); the 14:08 by Divec and Slatina is named. Divec has no other bus: 112 Divec every 480 with HK 6:45 through Divec (typed at its repeat 14:45) and Černilov 12:42 back, 1 bus. Navaznosti M: 112 15:48 → 330 15:50 and 330 18:04 → 112 18:06 at Jaroměř, once each way: sentence on the card, reported to Náchodsko.

- **112**, every 60, 3 buses, window 13:00-15:00
  - Hradec Králové, Terminál HD → Jaroměř, pod náměstím: ok; slots 13:50 14:50, real 13:50 14:50; exact / within 3 / all 4 / 5 / 9; 65 min; typed 49
  - Jaroměř, pod náměstím → Hradec Králové, Terminál HD: ok; slots 13:08 14:08, real 13:10 14:08; exact / within 3 / all 1 / 5 / 5; 64 min; typed 7
- **112 Divec**, every 480, 1 bus, window 12:30-13:30
  - Hradec Králové, Terminál HD → Černilov, kino: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 22 min; typed 344. Stands for the real 6:45
  - Černilov, kino → Hradec Králové, Terminál HD: ok; slots 12:42, real 12:42; exact / within 3 / all 1 / 1 / 2; 30 min; typed 221

### 311 311 Jaroměř-Josefov-Vlkov-Smiřice-Skalice-Hradec Králové

HK :20 (14:25, 18:25 five later), Jaroměř :37 (14:37, 15:37, 18:37; 16:33, 17:42; 13:22 off). Every 60, window 14:30 – 16:30, back read at Husova (pod náměstím trips pass it), 3 buses. M rows 311 → 314 (9:15) and → 312 (19:21) at Jaroměř: outside the afternoon, reported.

- **311**, every 60, 3 buses, window 14:30-16:30
  - Hradec Králové, Terminál HD → Jaroměř, pod náměstím: ok; slots 15:20 16:20, real 15:20 16:20; exact / within 3 / all 8 / 9 / 11; 63 min; typed 19
  - Jaroměř, pod náměstím → Hradec Králové, Terminál HD: ok; slots 14:36 15:36, real 14:36 15:36; exact / within 3 / all 2 / 5 / 9; 67 min; typed 35

### 150 Nový Bydžov-Hlušice-Kozojedy-Vysoké Veselí-Slatiny-Jičín

NB :05 13:05 – 16:05, Jičín :40 13:40 – 16:40; exact every 60, window 14:30 – 16:30, 3 buses. Out through Slavhostice (13:05 – 15:05); the 16:05 by Kozojedy, odbočka Volanice is named, the stop listed. Evening trips end at Kozojedy.

- **150**, every 60, 3 buses, window 14:30-16:30
  - Nový Bydžov, Terminál HD → Jičín, autobusová stanice: ok; slots 15:05 16:05, real 15:05 16:05; exact / within 3 / all 5 / 5 / 9; 65 min; typed 4
  - Jičín, autobusová stanice → Nový Bydžov, Terminál HD: ok; slots 14:40 15:40, real 14:40 15:40; exact / within 3 / all 7 / 7 / 9; 64 min; typed 39

### 151 Nový Bydžov-Nepolisy-Chlumec n.Cidl

NB 12:57, 14:00, 14:57, 16:00, 17:00, 19:00; Chlumec :36 13:36 – 17:36. Every 60 NB :00 (12:57, 14:57 within 3), Chlumec :36; the slots chain with 1 to 12 minutes, 1 bus. Out straight through Zábědov (3 of 5 slots); the 12:57 / 14:57 / 13:36 by Otmarka and Vysočany named. Vysočany has no other bus: 151 Vysočany every 480 with the 7:15 Mlékosrby – Nový Bydžov at its repeat, empty back, 1 bus.

- **151**, every 60, 1 bus, window 15:00-17:00
  - Nový Bydžov, Terminál HD → Chlumec n.Cidl., sokolovna: ok; slots 15:00 16:00, real 16:00; exact / within 3 / all 6 / 9 / 10; 24 min; typed 59
  - Chlumec n.Cidl., sokolovna → Nový Bydžov, Terminál HD: ok; slots 15:36 16:36, real 15:36 16:36; exact / within 3 / all 7 / 7 / 9; 23 min; typed 35
- **151 Vysočany**, every 480, 1 bus, window 7:00-8:00
  - Mlékosrby, prodejna → Nový Bydžov, Terminál HD: ok; slots 7:15, real 7:15; exact / within 3 / all 1 / 1 / 2; 18 min; typed 374
  - Nový Bydžov, Terminál HD → Mlékosrby, prodejna: not timed (empty, no stops on the way)

### 152 Chlumec n.Cidl.-Převýšov-Lovčice-Lužec n.Cidl.-Nový Bydžov

Chlumec 12:43, 14:45; NB 14:00 (16:00 only to Běrunice). Every 120 NB :00 even, Chlumec :45 even, 1 bus; 12:43 within 2. The 16:00 Běrunice short off.

- **152**, every 120, 1 bus, window 13:30-15:30
  - Nový Bydžov, Terminál HD → Chlumec n.Cidl., železniční stanice: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 3; 40 min; typed 59
  - Chlumec n.Cidl., železniční stanice → Nový Bydžov, Terminál HD: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 2 / 5; 42 min; typed 104

### 154 Nový Bydžov-Smidary-Žlunice-Kozojedy-Kopidlno

NB 12:14, 15:03; Kopidlno, železniční stanice 13:15, 17:05; no interval (12:14 → 15:03 is 169 minutes). Every 480 with all four, exact, 1 bus. 18:05 to Kozojedy off.

- **154**, every 480, 1 bus, window 15:30-17:30
  - Nový Bydžov, Terminál HD → Kopidlno, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 3; 54 min; typed 193 362. Stands for the real 12:14, 15:03
  - Kopidlno, železniční stanice → Nový Bydžov, Terminál HD: ok; slots 17:05, real 17:05; exact / within 3 / all 2 / 2 / 4; 47 min; typed 4 254

### 155 Nový Bydžov-Smidary-Vysoké Veselí-Chomutice-Ostroměř-Hořice

Detour version for the whole year. Through: Hořice 12:49, 14:49, 16:49 (exactly every 120), NB 13:02, 15:05 (none after). Every 120 NB :05 odd, Hořice :49 even, 2 buses; the NB 17:05 slot has no bus (approximate in the default window 15:30 – 17:30, listed). VV shorts NB 14:05, 16:02 / VV 14:33, 16:30: every 120, 1 bus; 17:02 and 19:02 off.

- **155**, every 120, 2 buses, window 14:30-16:30
  - Nový Bydžov, Terminál HD → Hořice, autobusová stanice: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 3 / 4; 70 min; typed 4
  - Hořice, autobusová stanice → Nový Bydžov, Terminál HD: ok; slots 14:49, real 14:49; exact / within 3 / all 3 / 4 / 5; 69 min; typed 108
- **155 Vysoké Veselí**, every 120, 1 bus, window 14:30-16:30
  - Nový Bydžov, Terminál HD → Vysoké Veselí, náměstí: ok; slots 16:02, real 16:02; exact / within 3 / all 1 / 2 / 6; 27 min; typed 61
  - Vysoké Veselí, náměstí → Nový Bydžov, Terminál HD: ok; slots 14:30, real 14:33; exact / within 3 / all 2 / 3 / 4; 28 min; typed 89

### 156 Hořice-Bašnice-Sukorady-Myštěves-Králíky-Nový Bydžov

Afternoon: NB 12:22 → Hořice, Hořice 14:52 → Smidary 15:22 → 15:25 → Hořice 15:55, Hořice 17:20 → Šaplava. The Smidary round every 480, exact, 1 bus; the others off (stops on 155 and 105).

- **156**, every 480, 1 bus, window 15:30-17:30
  - Hořice, autobusová stanice → Smidary: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 4; 30 min; typed 351. Stands for the real 14:52
  - Smidary → Hořice, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 30 min; typed 384. Stands for the real 15:25

### 173 Chlumec n.Cidl.-Stará Voda-Káranice

One afternoon round Chlumec 13:45 → Káranice 14:10, 14:12 → Chlumec 14:30 (M row 611152 → 611173 at 7:04, morning). Every 480, exact, 1 bus; Káranice, železniční stanice has no other bus.

- **173**, every 480, 1 bus, window 13:40-15:40
  - Chlumec n.Cidl., železniční stanice → Káranice, železniční stanice: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 2; 25 min; typed 284
  - Káranice, železniční stanice → Chlumec n.Cidl., železniční stanice: ok; slots 14:12, real 14:12; exact / within 3 / all 1 / 1 / 2; 18 min; typed 311

### 853 Nový Bydžov-Městec Králové

MK 13:00, 15:05 (round Hlušice), NB 14:25 (straight), 17:02 (round Hlušice); the four chain. Every 480, four legs each on its own road, 1 bus.

- **853**, every 480, 1 bus, window 15:30-17:30
  - Městec Králové, náměstí → Nový Bydžov, Terminál HD: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 49 min; typed 239. Stands for the real 13:00
  - Nový Bydžov, Terminál HD → Městec Králové, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 33 min; typed 324. Stands for the real 14:25
  - Městec Králové, náměstí → Nový Bydžov, Terminál HD: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 49 min; typed 364. Stands for the real 15:05
  - Nový Bydžov, Terminál HD → Městec Králové, náměstí: ok; slots 17:02, real 17:02; exact / within 3 / all 1 / 1 / 2; 43 min; typed 1

### 370 Liberec-Turnov-Jičín-Hořice-Hradec Králové

Liberec :25 odd 13:25, 15:25 (17:30), HK :25 even 12:25, 14:25 (16:30, 18:30): two operators alternate. Every 120, window 13:00 – 15:00, 3 buses; from 16:30 five minutes later (default window 15:30 – 17:30 approximate, listed). Out through Hodkovice as the 15:25. Jičín M rows from 370 to 690405 and from 670501 are connections ("navazuje", no through coach): rejected.

- **370**, every 120, 3 buses, window 13:00-15:00
  - Liberec, autobusové nádraží → Hradec Králové, Terminál HD: ok; slots 13:25, real 13:25; exact / within 3 / all 2 / 2 / 8; 130 min; typed 24
  - Hradec Králové, Terminál HD → Liberec, autobusové nádraží: ok; slots 14:25, real 14:25; exact / within 3 / all 2 / 2 / 8; 125 min; typed 84

### 504 Jičín-Hořice-Hradec Králové

HK → Jičín: old road :00 13:00 – 16:00, main road :23 odd 13:25, 15:23, 17:23; Jičín → HK all on the old road 13:37, 14:00, 15:00, 15:37, 17:37 (7 out of HK, 5 back: outstation). Timed at the rate back: 504 fast every 120 :23 / :37, exact, 2 buses; 504 every 480 HK 13:00, 14:00 / Jičín 14:00, 15:00, exact, 3 buses; HK 15:00, 16:00 off. 19:33 Jičín – Hořice off.

- **504**, every 480, 3 buses, window 14:00-16:00
  - Hradec Králové, Terminál HD → Jičín, autobusová stanice: ok; slots 14:00, real 14:00 15:00; exact / within 3 / all 2 / 2 / 10; 60 min; typed 239 299
  - Jičín, autobusová stanice → Hradec Králové, Terminál HD: ok; slots 14:00 15:00, real 14:00 15:00; exact / within 3 / all 2 / 2 / 4; 60 min; typed 299 359
- **504 fast**, every 120, 2 buses, window 14:00-16:00
  - Hradec Králové, Terminál HD → Jičín, autobusová stanice: ok; slots 15:23, real 15:23; exact / within 3 / all 2 / 3 / 4; 60 min; typed 22
  - Jičín, autobusová stanice → Hradec Králové, Terminál HD: ok; slots 15:37, real 15:37; exact / within 3 / all 4 / 6 / 8; 60 min; typed 36

### 530 Špindlerův Mlýn-Vrchlabí-Nová Paka-Hořice-Hradec Králové

Through HK :40 even 12:40, 14:40, 16:40 to Špindlerův Mlýn; from the north Vrchlabí :39 odd 11:39, 13:39 and Špindl 15:11 (Vrchlabí 15:36): read at the knot Vrchlabí, every 120, 3 buses. Short HK :45 odd → Nová Paka 13:45, 15:45, 17:45, NP :10 odd 13:10, 15:10: every 120, 2 buses. Two roads between Lázně Bělohrad and Nová Paka (Pecka, Bělá or Valdov), named. LB – NP shorts, NP – Hořice 17:10 / 18:10, Špindl – Vrchlabí 17:05 off. M row 454 → 530 at Vrchlabí (7:25) morning only, reported.

- **530**, every 120, 3 buses, window 13:30-15:30
  - Hradec Králové, Terminál HD → Špindlerův Mlýn, autobusová stanice: ok; slots 14:40, real 14:40; exact / within 3 / all 4 / 4 / 4; 132 min; typed 99
  - Špindlerův Mlýn, autobusová stanice → Hradec Králové, Terminál HD: ok; slots 15:13, real 15:13; exact / within 3 / all 3 / 3 / 4; 128 min; typed 12
- **530 Nová Paka**, every 120, 2 buses, window 13:30-15:30
  - Hradec Králové, Terminál HD → Nová Paka, autobusová stanice: ok; slots 13:45, real 13:45 14:40; exact / within 3 / all 3 / 3 / 9; 70 min; typed 44
  - Nová Paka, autobusová stanice → Hradec Králové, Terminál HD: ok; slots 15:10, real 14:13 15:10; exact / within 3 / all 3 / 4 / 9; 70 min; typed 9

### 100412 Praha,Černý Most - Mladá Boleslav - Jičín

PID 412. Its card is on the PID sheet Mladoboleslavsko (pid-regional, modelled Praha – Jičín every 120). Not modelled here; the 11 afternoon stops it alone serves here are on that card's modelled stops (checked). Plan correction reported.


### 610001 Hradec Králové-Pelhřimov-České Budějovice

Coach, one trip each way: HK 5:25, České Budějovice 12:45 (about 5 h 10 min). Every 480 with both, window 5:00 – 13:00, 2 coaches (the 480 repeat needs two for one real coach).

- **610001**, every 480, 2 buses, window 5:00-13:00
  - Hradec Králové, Terminál HD → České Budějovice, autobusové nádraží: ok; slots 5:25, real 5:25; exact / within 3 / all 1 / 1 / 1; 300 min; typed 264
  - České Budějovice, autobusové nádraží → Hradec Králové, Terminál HD: ok; slots 12:45, real 12:45; exact / within 3 / all 1 / 1 / 1; 310 min; typed 224

### 503 Jičín-Libáň-Kopidlno/Dětenice

Jičín :45 every hour: Libáň in odd hours (13:45, 15:45), Dětenice in even hours (14:45 Brodek, 16:45, 18:45 náves; 17:45 off). Libáň back 12:45, 13:45, 14:32, 16:45 (no interval); Dětenice back 15:35 (Brodek), 17:37, 19:24. 503 every 480 exact [13:45, 15:45] / [14:32, 16:45], 1 bus; 503 Dětenice every 120 Jičín :45 even, back read at Dětenice, náves :37 odd, 1 bus. Detour version to 30 Jun 2027.

- **503**, every 480, 1 bus, window 15:30-17:30
  - Jičín, autobusová stanice → Libáň, autobusová stanice: ok; slots 15:45, real 15:45; exact / within 3 / all 3 / 3 / 8; 31 min; typed 284 404
  - Libáň, autobusová stanice → Jičín, autobusová stanice: ok; slots 16:45, real 16:45; exact / within 3 / all 3 / 4 / 7; 33 min; typed 331 464
- **503 Dětenice**, every 120, 1 bus, window 15:30-17:30
  - Jičín, autobusová stanice → Dětenice, Brodek: ok; slots 16:45, real 16:45; exact / within 3 / all 3 / 3 / 5; 41 min; typed 104
  - Dětenice, Brodek → Jičín, autobusová stanice: ok; slots 15:35, real 15:35; exact / within 3 / all 2 / 2 / 5; 43 min; typed 34

### 507 Jičín-Mlázovice-Lázně Bělohrad-Pecka

Jičín :45 14:45 – 18:45, LB :40 14:40 – 17:40. Two buses each back 20 minutes after arriving, so one keeps the even-hour departures (through Pyrám and Dřevěnice), the other the odd ones (through Lužany): 507 and 507 Lužany, every 120, 1 bus each, each on its own road. 13:25, 14:10, 12:53, 14:05 and the Pecka round off. M row 520 → 507 at Lázně Bělohrad 6:50, morning: reported.

- **507**, every 120, 1 bus, window 15:00-17:00
  - Jičín, autobusová stanice → Lázně Bělohrad, náměstí: ok; slots 16:45, real 16:45; exact / within 3 / all 3 / 3 / 7; 35 min; typed 104
  - Lázně Bělohrad, náměstí → Jičín, autobusová stanice: ok; slots 15:40, real 15:40; exact / within 3 / all 2 / 2 / 5; 35 min; typed 39
- **507 Lužany**, every 120, 1 bus, window 15:00-17:00
  - Jičín, autobusová stanice → Lázně Bělohrad, náměstí: ok; slots 15:45, real 15:45; exact / within 3 / all 3 / 3 / 6; 35 min; typed 44
  - Lázně Bělohrad, náměstí → Jičín, autobusová stanice: ok; slots 16:40, real 16:40; exact / within 3 / all 4 / 5 / 7; 35 min; typed 99

### 508 Jičín-Kacákova Lhota-Vysoké Veselí-Volanice-Kozojedy

Jičín :45 12:45 – 16:45, VV :35 13:35 – 17:35; exact every 60, window 15:00 – 17:00, 2 buses, both ways by Robousy and Kacákova Lhota (the commonest). The 15:45 by Kacákova Lhota, Náchodsko and the 14:35 by Popovice named (their stops listed, Náchodsko has only that slot). Řeheč round 14:20 / 14:35: Řeheč has no other bus, 508 Řeheč every 480, 1 bus.

- **508**, every 60, 2 buses, window 15:00-17:00
  - Jičín, autobusová stanice → Vysoké Veselí, náměstí: ok; slots 15:45 16:45, real 15:45 16:45; exact / within 3 / all 7 / 7 / 10; 35 min; typed 44
  - Vysoké Veselí, náměstí → Jičín, autobusová stanice: ok; slots 15:35 16:35, real 15:35 16:35; exact / within 3 / all 7 / 7 / 9; 38 min; typed 34
- **508 Řeheč**, every 480, 1 bus, window 15:00-17:00
  - Jičín, autobusová stanice → Úlibice, Řeheč: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 14 min; typed 319. Stands for the real 14:20
  - Úlibice, Řeheč → Jičín, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 18 min; typed 334. Stands for the real 14:35

### 509 Jičín-Podhradí-Chyjice-Střevač-Markvartice-Libáň

Jičín 12:58 → Markvartice → 13:40; Jičín 14:40 → Libáň (Zelenecká Lhota, Milkovice) → 15:44 back by Podhradí; 15:40, 17:40 and the Podhradí shorts. 509 every 480 (12:58 / 13:40) and 509 Libáň every 480 (14:40 / 15:44), exact, 1 bus each. M rows inside 509 (13:38 → 13:40 at Markvartice, 12:40 → 12:41) confirm the turns. Detour version.

- **509**, every 480, 1 bus, window 12:30-14:30
  - Jičín, autobusová stanice → Markvartice, pošta: ok; slots 12:58, real 12:58; exact / within 3 / all 1 / 1 / 4; 40 min; typed 237
  - Markvartice, pošta → Jičín, autobusová stanice: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 3; 37 min; typed 279
- **509 Libáň**, every 480, 1 bus, window 14:40-16:40
  - Jičín, autobusová stanice → Libáň, autobusová stanice: ok; slots 14:40, real 14:40 15:40; exact / within 3 / all 1 / 1 / 2; 61 min; typed 339
  - Libáň, autobusová stanice → Jičín, autobusová stanice: ok; slots 15:44, real 15:44; exact / within 3 / all 1 / 1 / 1; 47 min; typed 403

### 510 Jičín-Holín-Prachovské skály-Pařezská Lhota-Mladějov-Sobotka-Podkost

Afternoon only shorts to Pařezská Lhota, odbočka: Jičín 12:45, 13:45, 15:10, 16:40, 17:40, back 13:03, 14:03, 15:28, 17:03. No even interval holds them (hourly would leave 14:45, 15:45, 16:45 empty): every 480 with the four rounds, exact, 1 bus; 17:40 off.

- **510**, every 480, 1 bus, window 15:30-17:30
  - Jičín, autobusová stanice → Holín, Pařezská Lhota, odbočka Pařez: ok; slots 16:40, real 16:40; exact / within 3 / all 4 / 4 / 7; 17 min; typed 224 284 369 459
  - Holín, Pařezská Lhota, odbočka Pařez → Jičín, autobusová stanice: ok; slots 17:03, real 17:03; exact / within 3 / all 4 / 4 / 6; 17 min; typed 2 242 302 387

### 511 Jičín-Podůlší-Jinolice-Hrdoňovice-Mladějov

Jičín 12:35, 13:35 → Hrdoňovice, back 13:01, 14:01, then nothing there; Mladějov trips 15:10, 17:35 out, 15:12 back. Every 480 with the two rounds, exact, 1 bus. The 17:35 runs on at Mladějov as 512 to Libošovice (M row 631511 → 631512): on 512 as 511 + 512. 15:10 / 15:12 off.

- **511**, every 480, 1 bus, window 13:30-15:30
  - Jičín, autobusová stanice → Újezd p.Tr., Hrdoňovice: ok; slots 13:35, real 13:35; exact / within 3 / all 2 / 2 / 3; 24 min; typed 214 274
  - Újezd p.Tr., Hrdoňovice → Jičín, autobusová stanice: ok; slots 14:01, real 14:01 15:15; exact / within 3 / all 2 / 2 / 4; 25 min; typed 240 300

### 512 Jičín-Ostružno-Mladějov-Újezd p.Tr.-Sobotka

Jičín, železniční stanice :35 even 12:35, 14:35, 16:35, Mladějov :53 odd 13:53, 15:53: exact every 120, 1 bus, out by Hubojedy as the 14:35. 511 + 512: the only afternoon bus to Hubojedy and Libošovice (Jičín 17:35 as 511, on at Mladějov 18:05 as 512, M row), every 480, empty back, 1 bus.

- **512**, every 120, 1 bus, window 14:30-16:30
  - Jičín, železniční stanice → Mladějov, knihovna: ok; slots 14:35, real 14:35; exact / within 3 / all 3 / 3 / 4; 36 min; typed 94
  - Mladějov, knihovna → Jičín, železniční stanice: ok; slots 15:53, real 15:53; exact / within 3 / all 2 / 2 / 3; 32 min; typed 52
- **511 + 512**, every 480, 1 bus, window 14:30-16:30
  - Jičín, autobusová stanice → Mladějov, knihovna: ok; slots no slot, real 15:10; exact / within 3 / all 1 / 1 / 2; 28 min; typed 34. Stands for the real 17:35
  - Mladějov, knihovna → Libošovice, náves: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 9 min; typed 64. Stands for the real 18:05
  - Libošovice, náves → Jičín, autobusová stanice: not timed (empty, no stops on the way)

### 513 Jičín-Valdice-Dřevěnice-Soběraz-Železnice-Kyje

One bus, the timetable joining each trip to the next (M rows 13:11 → 13:12 Kyje, 14:07 → 14:11 Železnice, 15:16 → 15:17 Kyje, 16:00 → 16:01 Dřevěnice, 17:08 → 17:09 Soběraz): Jičín 13:40 Železnice, 14:40 Kyje, 15:45 Dřevěnice, 16:50 Soběraz. One circuit every 240, eight legs, exact, 1 bus; 12:35 Kyje round and 17:45 off.

- **513**, every 240, 1 bus, window 13:30-17:30
  - Jičín, autobusová stanice → Železnice, škola: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 4; 27 min; typed 39
  - Železnice, škola → Jičín, autobusová stanice: ok; slots 14:11, real 14:11; exact / within 3 / all 1 / 1 / 4; 14 min; typed 70
  - Jičín, autobusová stanice → Kyje, obecní úřad: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 3; 36 min; typed 99
  - Kyje, obecní úřad → Jičín, autobusová stanice: ok; slots 15:17, real 15:17; exact / within 3 / all 1 / 1 / 3; 21 min; typed 136
  - Jičín, autobusová stanice → Dřevěnice: ok; slots 15:45, real 15:45; exact / within 3 / all 1 / 1 / 2; 15 min; typed 164
  - Dřevěnice → Jičín, autobusová stanice: ok; slots 16:01, real 16:01; exact / within 3 / all 1 / 1 / 2; 14 min; typed 180
  - Jičín, autobusová stanice → Soběraz: ok; slots 16:50, real 13:40 16:50; exact / within 3 / all 1 / 1 / 2; 18 min; typed 229
  - Soběraz → Jičín, autobusová stanice: ok; slots 17:09, real 17:09; exact / within 3 / all 1 / 1 / 2; 11 min; typed 8

### 515 Jičín-Lužany-Chomutice-Hořice

Detour version (Konecchlumí, MŠ). Jičín 12:09, 13:35, 14:35, 16:35; Hořice 12:41, 14:25, 16:00; no interval. Every 480 with three each way, exact, 3 buses. 18:00 / 18:35 to Chomutice off. Interline: 503 arrives Jičín 17 minutes before 515 leaves 4 times, one way, no M row: rejected.

- **515**, every 480, 3 buses, window 15:30-17:30
  - Jičín, autobusová stanice → Hořice, autobusová stanice: ok; slots 16:35, real 16:35; exact / within 3 / all 3 / 3 / 6; 73 min; typed 274 334 454
  - Hořice, autobusová stanice → Jičín, autobusová stanice: ok; slots 16:00, real 16:00; exact / within 3 / all 3 / 3 / 6; 70 min; typed 220 324 419

### 571 Vysoké Veselí-Vrbice-Žeretice-Vysoké Veselí

Loop from Vysoké Veselí 6:17, 7:37, 15:21: every 480 with the 15:21 (its repeat 7:21 stands for the 7:37, 16 minutes), 1 bus; Stříbrnice and Hradíšťko have no other bus.

- **571**, every 480, 1 bus, window 15:30-17:30
  - Vysoké Veselí, náměstí → Vysoké Veselí, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 13 min; typed 380. Stands for the real 15:21

### 585 Jičín-Vršce-Kopidlno-Chroustov/Budčeves-Poděbrady

Jičín → Poděbrady 13:35 (by Keteň), 16:35; Poděbrady 13:23, 16:23: exact every 180, 2 buses, by Vršce (the commonest). Kopidlno shorts 12:35, 15:35 / 13:02 off. Chroustov round 14:35 / 15:16: Chroustov and Židovice have no other bus, every 480, 1 bus. Keteň and Pševes: their other trips are mornings (Poděbrady 6:08, Jičín 7:20, Kopidlno 8:00): 585 Keteň every 480 at their repeats, empty Jičín – Poděbrady, 1 bus. Detour versions to 30 Jun 2027 (both licences).

- **585**, every 180, 2 buses, window 15:30-17:30
  - Jičín, autobusová stanice → Poděbrady, železniční stanice: ok; slots 16:35, real 16:35; exact / within 3 / all 2 / 2 / 4; 60 min; typed 34
  - Poděbrady, železniční stanice → Jičín, autobusová stanice: ok; slots 16:23, real 16:23; exact / within 3 / all 3 / 3 / 4; 65 min; typed 22
- **585 Chroustov**, every 480, 1 bus, window 15:30-17:30
  - Jičín, autobusová stanice → Chroustov: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 39 min; typed 334. Stands for the real 14:35
  - Chroustov → Jičín, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 42 min; typed 375. Stands for the real 15:16
- **585 Keteň**, every 480, 1 bus, window 6:00-8:30
  - Poděbrady, železniční stanice → Jičín, autobusová stanice: ok; slots 6:08, real 6:08; exact / within 3 / all 1 / 1 / 1; 67 min; typed 307
  - Jičín, autobusová stanice → Kopidlno, náměstí: ok; slots 7:20, real 7:20; exact / within 3 / all 1 / 1 / 1; 25 min; typed 379
  - Kopidlno, náměstí → Jičín, autobusová stanice: ok; slots 8:00, real 8:00; exact / within 3 / all 1 / 1 / 1; 28 min; typed 419
  - Jičín, autobusová stanice → Poděbrady, železniční stanice: not timed (empty, no stops on the way)

### MHD Jičín Jičín-Jičín,aut.st.-Jičín,Nové Město-Jičín,Čeřovka-Jičín,aut.st.

Hourly loops from the bus station at :30 11:30 – 16:30; odd hours the short loop (33 minutes), even hours the long one by the railway station and C.S.CARGO (36; 12:30 a third variant). Every 120 with two legs, exact, 1 bus.

- **MHD Jičín**, every 120, 1 bus, window 14:00-16:00
  - Jičín, autobusová stanice → Jičín, autobusová stanice: ok; slots 15:30, real 15:30; exact / within 3 / all 4 / 4 / 5; 33 min; typed 29
  - Jičín, autobusová stanice → Jičín, autobusová stanice: ok; slots 14:30, real 14:30; exact / within 3 / all 5 / 5 / 6; 36 min; typed 89

### 723 Kopidlno-Libáň-Březno-Mladá Boleslav

Kopidlno 13:15, 15:15, 17:15 (every 120; 12:15 off), Mladá Boleslav 14:35, 16:40, 18:40 (13:40 off). Every 120 K :15 odd, MB :40 even (14:35 is 5 minutes early), window 15:30 – 17:30, 2 buses. Interline 723 → MB city line 34 (Sahara) at Mladá Boleslav: other operator, rejected.

- **723**, every 120, 2 buses, window 15:30-17:30
  - Kopidlno, náměstí → Mladá Boleslav, autobusová stanice: ok; slots 17:15, real 17:15; exact / within 3 / all 4 / 4 / 8; 60 min; typed 14
  - Mladá Boleslav, autobusová stanice → Kopidlno, náměstí: ok; slots 16:40, real 16:40; exact / within 3 / all 4 / 4 / 9; 60 min; typed 99

### 735 Kopidlno-Libáň-Dolní Bousov

DB 13:10 → K 13:59, K 14:05 → DB 15:00, DB 15:04 → K 15:56, K 16:10 → Dětenice, Brodek. The round 14:05 / 15:04 (4 minutes at Dolní Bousov) every 480, exact, 1 bus; 13:10 and 16:10 off.

- **735**, every 480, 1 bus, window 15:30-17:30
  - Kopidlno, náměstí → Dolní Bousov, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 55 min; typed 304. Stands for the real 14:05
  - Dolní Bousov, náměstí → Kopidlno, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 52 min; typed 363. Stands for the real 15:04

### 551 Lomnice n.P.-Libuň-Mladějov-Sobotka

Lomnice 13:05 (to Sobotka, škola), 15:05 (to Sobotka, železniční stanice); Sobotka 14:05 (škola), 16:12 (žst). Lomnice is every 120 but Sobotka is not (127 minutes, two stops): every 480 with both pairs, read at Sobotka, náměstí, the hop žst → škola without passengers, 1 bus.

- **551**, every 480, 1 bus, window 15:30-17:30
  - Lomnice n.Pop., autobusové nádraží → Sobotka, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 3; 49 min; typed 244 364. Stands for the real 13:05, 15:05
  - Sobotka, železniční stanice → Sobotka, škola: not timed (empty, no stops on the way)
  - Sobotka, škola → Lomnice n.Pop., autobusové nádraží: ok; slots 16:09, real 16:09; exact / within 3 / all 2 / 2 / 3; 52 min; typed 304 428

### 514 Hořice-Ostroměř-Chomutice-Hořice-Ostroměř

Detour version. Afternoon Ostroměř, škola 13:00 and 15:00 round the loop to Hořice, Hořice 16:55 round the loop; no trip back to Ostroměř. Chomutice, Obora, Nové Smrkovice and Domoslavice have no other bus on the detour: every 120 at :00 odd with an empty return (allowed for stops with no other service), 1 bus. 16:55 off.

- **514**, every 120, 1 bus, window 13:30-15:30
  - Ostroměř, škola → Hořice, autobusová stanice: ok; slots 15:00, real 15:00; exact / within 3 / all 2 / 2 / 2; 56 min; typed 119
  - Hořice, autobusová stanice → Ostroměř, škola: not timed (empty, no stops on the way)

### 520 Lázně Bělohrad-Vřesník-Borek-Miletín-Zdobín

One bus, each trip leaving 1 to 2 minutes after the one before arrives: Miletín 13:15 → Úhlejov → Zdobín → LB 14:22, 14:24 → Miletín, 14:52 → LB, 15:34 → Zdobín, 16:01 → LB, 16:38 → Miletín. One circuit every 240, the turns at Úhlejov and Zdobín untimed, 1 bus; 16:55 Úhlejov round off (17:15 slot stands for it, 20 minutes). M rows 520 ⇄ 522 at Miletín (7:23, 10:15) morning: reported to Trutnovsko.

- **520**, every 240, 1 bus, window 13:00-17:00
  - Miletín, náměstí → Úhlejov, Chroustov: ok; slots 13:15, real 13:15 16:55; exact / within 3 / all 1 / 1 / 2; 11 min; typed 14
  - Úhlejov, Chroustov → Zdobín: not timed
  - Zdobín → Lázně Bělohrad, náměstí: not timed
  - Lázně Bělohrad, náměstí → Miletín, náměstí: ok; slots 14:24, real 14:24; exact / within 3 / all 1 / 2 / 3; 14 min; typed 83
  - Miletín, náměstí → Lázně Bělohrad, náměstí: ok; slots 14:52, real 14:52; exact / within 3 / all 1 / 1 / 4; 34 min; typed 111
  - Lázně Bělohrad, náměstí → Zdobín: ok; slots 15:34, real 15:34; exact / within 3 / all 1 / 1 / 2; 26 min; typed 153
  - Zdobín → Lázně Bělohrad, náměstí: ok; slots 16:01, real 13:43 16:01; exact / within 3 / all 1 / 1 / 2; 35 min; typed 180
  - Lázně Bělohrad, náměstí → Miletín, náměstí: ok; slots 16:38, real 15:34 16:38; exact / within 3 / all 1 / 1 / 3; 14 min; typed 217

### 521 Hořice-Stračov-Petrovice-Sadová

Hořice :10 odd 13:10, 15:10, Sadová :28 even 14:28, 16:28: exact every 120, 1 bus. 17:20 to Pšánky off.

- **521**, every 120, 1 bus, window 13:30-15:30
  - Hořice, autobusová stanice → Sadová, železniční stanice: ok; slots 15:10, real 15:10; exact / within 3 / all 2 / 2 / 3; 55 min; typed 9
  - Sadová, železniční stanice → Hořice, autobusová stanice: ok; slots 14:28, real 14:28; exact / within 3 / all 2 / 2 / 3; 25 min; typed 87

### 523 Hořice-Ostroměř-Mlázovice

Detour version. Hořice 13:25 → Mlázovice → 13:54; 15:12 one way. Every 480, exact, 1 bus.

- **523**, every 480, 1 bus, window 13:20-15:20
  - Hořice, autobusová stanice → Mlázovice, náměstí: ok; slots 13:25, real 13:25 15:12; exact / within 3 / all 1 / 1 / 2; 27 min; typed 264
  - Mlázovice, náměstí → Hořice, autobusová stanice: ok; slots 13:54, real 13:54; exact / within 3 / all 1 / 1 / 2; 25 min; typed 293

### 524 Hořice-Jeřice-Cerekvice n.Bystř.-Sadová

Hořice 12:45, 14:57, Sadová 13:30, 15:35 (M rows 13:27 → 13:30, 15:34 → 15:35 at Sadová). No interval (132 / 125 minutes): every 480, exact, 1 bus. 17:20 off.

- **524**, every 480, 1 bus, window 15:30-17:30
  - Hořice, autobusová stanice → Sadová, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 3; 37 min; typed 224 356. Stands for the real 12:45, 14:57
  - Sadová, železniční stanice → Hořice, autobusová stanice: ok; slots 15:35, real 15:35; exact / within 3 / all 2 / 2 / 3; 37 min; typed 269 394

### 525 Hořice-Holovousy-Bílsko-Hořice

Two morning loops (6:20, 7:25), no afternoon trip: modelled at its daytime pattern, every 480, exact, 1 bus (Hrachovec, Chlum and Chodovice have no other bus).

- **525**, every 480, 1 bus, window 6:00-8:00
  - Hořice, autobusová stanice → Hořice, autobusová stanice: ok; slots 6:20 7:25, real 6:20 7:25; exact / within 3 / all 2 / 2 / 2; 15 min; typed 319 384

### 536 Dvůr Králové n.L.-Mostek-Pecka-Nová Paka-Stará Paka

DK 12:00, 14:00, 16:05, 18:00 → Nová Paka; back from Stará Paka, železniční stanice :43 even (14:43 from Ústí 14:35), waiting about 10 minutes at Nová Paka (:03). Every 120. Dvůr Králové at :03: :00 is exact three times but its 16:00 slot has the 16:05 5 minutes away, so it fails Step 4 in the line's model hour (15:30 – 17:30); :03 passes there and is exact once (10:03), so by Step 4 rule 3 it is the choice (worst 3). The buses from DK end at Nová Paka; the line runs on untimed to Stará Paka for the way back (3 buses). Přibyslav and Radkyně have no other bus: 536 Přibyslav every 480 (NP 16:03 to Bílá Třemešná; Pecka 7:20 back at its repeat, empty Bílá Třemešná – Pecka), 1 bus. M rows 536 ⇄ 535 at Nová Paka (8:57 → 9:10, 10:53 → 11:03, 14:57 → 15:05): once in the afternoon, not one line; named. Shorts round Nová Paka off.

- **536**, every 120, 3 buses, window 15:30-17:30
  - Dvůr Králové nad Labem, autobusová stanice → Nová Paka, autobusová stanice: ok; slots 16:03, real 16:05; exact / within 3 / all 1 / 7 / 7; 55 min; typed 62
  - Nová Paka, autobusová stanice → Stará Paka, železniční stanice: not timed
  - Stará Paka, železniční stanice → Nová Paka, autobusová stanice: ok; slots 16:43, real 16:43; exact / within 3 / all 4 / 4 / 7; 20 min; typed 102
  - Nová Paka, autobusová stanice → Dvůr Králové nad Labem, autobusová stanice: ok; slots 17:03, real 17:03; exact / within 3 / all 4 / 4 / 6; 58 min; typed 2
- **536 Přibyslav**, every 480, 1 bus, window 16:00-17:00
  - Nová Paka, autobusová stanice → Bílá Třemešná, u kostela: ok; slots 16:03, real 16:03; exact / within 3 / all 1 / 1 / 1; 42 min; typed 422
  - Bílá Třemešná, u kostela → Pecka, náměstí: not timed (empty, no stops on the way)
  - Pecka, náměstí → Nová Paka, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 15 min; typed 379. Stands for the real 7:20

### 538 Nová Paka-Vidochov-Pecka

NP 13:15, 15:15 → Vidochov → Pecka; M rows: 538 13:38 → 536 13:43 (to Ústí through Nová Paka), 538 15:38 → 536 15:43 (to Nová Paka). Through running both afternoon trips: 538 + 536 every 120, Pecka timed (5 minutes wait), 1 bus. 17:15 to Vidochov, Stupná off.

- **538 + 536**, every 120, 1 bus, window 12:30-14:30
  - Nová Paka, autobusová stanice → Pecka, náměstí: ok; slots 13:15, real 13:15; exact / within 3 / all 2 / 2 / 2; 23 min; typed 14
  - Pecka, náměstí → Nová Paka, autobusová stanice: ok; slots 13:43, real 13:43; exact / within 3 / all 3 / 3 / 5; 14 min; typed 42

### 535 Nová Paka-Stará Paka-Levínská Olešnice-Horka u St.Paky-Nová Paka

Afternoon: loops NP 13:30 (Vidochov, Horka, Levínská Olešnice) and 15:05 (Stará Paka, Roškopov, Ústí), NP 17:10 → Žďár, Karlov 17:45 → NP. Their stops have no other afternoon bus: one circuit every 480, the hop Žďár – Karlov without passengers, 1 bus. The 15:05 is really the bus of 536 (M row 14:57 → 15:05, once): named.

- **535**, every 480, 1 bus, window 13:00-18:00
  - Nová Paka, autobusová stanice → Nová Paka, autobusová stanice: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 1; 40 min; typed 269
  - Nová Paka, autobusová stanice → Nová Paka, autobusová stanice: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 1; 50 min; typed 364
  - Nová Paka, autobusová stanice → Levínská Olešnice, Žďár: ok; slots 17:10, real 17:10; exact / within 3 / all 2 / 2 / 2; 31 min; typed 9
  - Levínská Olešnice, Žďár → Stará Paka, Karlov, horní: not timed (empty, no stops on the way)
  - Stará Paka, Karlov, horní → Nová Paka, autobusová stanice: ok; slots 17:45, real 17:45; exact / within 3 / all 1 / 1 / 2; 13 min; typed 44

### 537 Staňkov-Pecka-Bukovina u Pecky-Kal-Pecka

Afternoon round Pecka 14:55 → Staňkov 15:00 → Pecka 15:05, 15:07 loop to Bukovina and Kal. Every 480, exact, 0-minute turn at Staňkov as in the timetable, 1 bus; Staňkov, Bukovina and Kal have no other bus.

- **537**, every 480, 1 bus, window 15:30-17:30
  - Pecka, náměstí → Pecka, Staňkov: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 5 min; typed 354. Stands for the real 14:55
  - Pecka, Staňkov → Pecka, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 5 min; typed 359. Stands for the real 15:00
  - Pecka, náměstí → Pecka, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 20 min; typed 366. Stands for the real 15:07

### 539 Nová Paka-Úbislavice-Zboží-Krsmol-Nová Paka

Loops from Nová Paka 13:35, 14:20, 15:15, 16:07, 18:05, never overlapping: one circuit every 240 with the four loops 13:35 – 16:36, each on its own road, 1 bus; 18:05 off.

- **539**, every 240, 1 bus, window 13:30-16:30
  - Nová Paka, autobusová stanice → Nová Paka, autobusová stanice: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 2 / 2; 34 min; typed 34
  - Nová Paka, autobusová stanice → Nová Paka, autobusová stanice: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 2; 30 min; typed 79
  - Nová Paka, autobusová stanice → Nová Paka, autobusová stanice: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 3; 32 min; typed 134
  - Nová Paka, autobusová stanice → Nová Paka, autobusová stanice: ok; slots 16:07, real 16:07; exact / within 3 / all 1 / 1 / 1; 29 min; typed 186

### MHD Nová Paka MD Městská doprava Nová Paka

MHD Nová Paka, mornings only, its runs varying by weekday (the local reader keeps its Tuesday trips; config day_specific_keep). Every workday a bus leaves J. Grafka at 6:56, 7:36, 9:15 and 10:55: every 480 with the four, each by the loop of the 6:56 (the run that is the same every day), window 6:30 – 11:30, 1 bus.

- **MHD Nová Paka**, every 480, 1 bus, window 6:30-11:30
  - Nová Paka, J.Grafka → Nová Paka, J.Grafka: ok; slots 6:56 7:36 9:15 10:55, real 6:56 7:36 9:15 10:55; exact / within 3 / all 4 / 4 / 4; 32 min; typed 14 114 355 395

## Found in the data

- 611155, 631514, 631515 and 631523 each have a regular and a diversion version valid on the same dates (13 Dec 2026 - 11 Dec 2027); the diversion is read for all four (`prefer_inner`): 631514's regular version has one trip, on 14 Dec only, and the four share the detour round Ostroměř and Konecchlumí. 610001 has two identical versions.
- Long diversions read as they run: 107, 108 (to 31 Aug 2027), 503, 509, 512, 585 (to 30 Jun 2027), 536 (to 31 Aug 2027). 106: a diversion 13 - 20 Dec only, the regular timetable is read (`regular_not_diversion`).
- MHD Nová Paka (635001) runs other variants of its morning runs on other weekdays; its Tuesday trips are kept (`day_specific_keep`). The local reader leaves out any other trip that runs on fewer than four workdays of the week: none on this sheet.
- Licences of these okresy with no workday trip in the week of 14 Dec, so on no sheet: 611530 (530 on Saturdays), 611491, 611193, 642495, and Hradec Králové town lines 615022, 615033, 615053, 615054 (Saturdays).
- 670551 is in this sheet's `scope.json` (structure.json), but `dry-run-lines.tsv` lists it under Semilsko.
- 100412 (PID 412) is planned here and also has a card on PID Mladoboleslavsko; its 11 afternoon stops not on lines here are all on that card.

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Plates: there is no vehicle source yet; every "one bus" on a card is the Simutrans count, and real bus chains are claimed only where an M row or a 0 - 2 minute turn shows them.
- Guaranteed connections and timed hubs; stands.
- The sheet page: 04_roster and 06_render were not run.

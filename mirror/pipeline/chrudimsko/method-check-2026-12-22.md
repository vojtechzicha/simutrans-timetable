# Method check, Chrudimsko, 22 Dec 2026

Timetable: CIS JŘ export of 9 Dec 2026 on Tue 15 Dec 2026. Real trips are those that leave between 12:00 and 20:00; all of them run on all five workdays of that week (the day-specific trips of these licences leave before 12:00, or are not in the Tuesday). Written by `authoring/write_method_check.py`; the 12 Dec design and its method check are in `_snapshots/pak-2026-12-22/chrudimsko/`.

## Summary

- Public lines 46 (47 licences), Simutrans lines 53 → 57, rows 188 → 145, typed values 247 → 184, every-480 lines 45 → 18, buses 70 → 69.
- Rows a line: 1: 2, 2: 36, 3: 5, 4: 14. The longest line has 133 stop entries.
- Interval: the nearest one that gives at least the real number; hourly where the real buses run hourly for five trips or more in a row and no more buses are needed (703, 781). A long interval is halved where the same bus fits (704, 715, 731, 755 Dědová, 774: every 240; 651 + 652: every 160).
- Minutes were chosen for the whole sheet at once: distance of the real trips from the slots plus the mean wait on every road two or more rows share, both ways; then set by hand to the real minutes most trips keep.
- Joins: `through-links.tsv` (4 → 3 in Chrudim). Switching lines, each in three or four rows and each one bus fewer than apart: 754 + 750, 708 + 706, 651 + 652; the town ring two fewer.

## Every line

Busiest stretch of the line served both ways: real and typed departures 12:00-20:00 each way, all Simutrans lines that run the number together.

| Line | Now | Stretch | Real | Typed | Buses 12 Dec → now |
|---|---|---|---|---|---|
| MHD Chrudim 3 | 3 + 5 + 1 e60 2b; 3 + 5 + 4 e60 2b | – | – | – | 4 → 4 |
| MHD Chrudim 1 | on another card | – | – | – | 0 → 0 |
| MHD Chrudim 4 | on another card | – | – | – | 0 → 0 |
| MHD Chrudim 5 | on another card | – | – | – | 0 → 0 |
| MHD Chrudim 6 | on another card | – | – | – | 0 → 0 |
| MHD Chrudim 2 | 2 e480 1b | Chrudim, nemocnice – Chrudim, sportovní areály | 1 / 3 | 3 / 3 | 1 → 1 |
| 037 | 037 e480 1b | Nasavrky, Nová Ves, křižovatka – Nasavrky, náměstí | 3 / 2 | 2 / 2 | 1 → 1 |
| 750 | 750 e120 2b | Hlinsko, kostel – Vysočina, Rváčov | 5 / 6 | 7 / 7 | 2 → 2 |
| 754 | 754 + 750 e480 1b; 754 Údavy e120 1b | Trhová Kamenice, náměstí – Trhová Kamenice, odbočka Kameničky | 3 / 3 | 3 / 3 | 1 → 2 |
| 702 | 702 e120 3b; 702 Lukavička e480 1b | Lukavice – Slatiňany, Kunčí, odbočka | 9 / 8 | 9 / 9 | 5 → 4 |
| 705 | 705 e480 1b | Slatiňany, Sokolovo – Slatiňany, střed | 3 / 3 | 4 / 4 | 1 → 1 |
| 730 | 730 e480 1b; 730 Miřetice e480 1b | Lukavice – Lukavice, Lukavička | 3 / 2 | 3 / 3 | 2 → 2 |
| 731 | 731 e240 1b | Hodonín – Nasavrky, náměstí | 2 / 2 | 4 / 2 | 0 → 1 |
| 704 | 704 e240 1b | Kočí, hlavní silnice – Kočí, kostel | 4 / 3 | 4 / 4 | 1 → 1 |
| 709 | 709 e480 1b; 709 Vejvanovice e480 1b | Chrudim, Tovární – Chrudim, Vestec | 3 / 4 | 4 / 4 | 1 → 2 |
| 706 | 706 e120 1b | Křižanovice, hasičská zbrojnice – Křižanovice, obecní úřad | 4 / 4 | 4 / 4 | 1 → 1 |
| 707 | 707 e240 1b; 707 Proseč e240 1b | Liboměřice, Pohořalka, odbočka – Mladoňovice, Petříkovice | 3 / 2 | 4 / 6 | 1 → 2 |
| 708 | 708 + 706 e120 1b | Sobětuchy – Stolany, Na paloučku | 4 / 3 | 4 / 4 | 1 → 1 |
| 710 | 710 e90 2b | Heřmanův Městec, nádraží – Stojice, hlavní silnice | 5 / 5 | 6 / 5 | 3 → 2 |
| 711 | 711 e480 1b | Dřenice – Třibřichy | 1 / 2 | 1 / 2 | 1 → 1 |
| 713 | 713 e120 1b; 713 Stolany e120 1b | Heřmanův Městec, Nový Dvůr – Heřmanův Městec, bažantnice | 8 / 7 | 8 / 8 | 3 → 2 |
| 712 | 712 e480 1b | Kněžice – Kněžice, bytovky | 3 / 3 | 3 / 3 | 0 → 1 |
| 714 | 714 e80 2b; 714 Ronov e480 1b | Třemošnice, Podhradí, odbočka – Třemošnice, čerpací stanice | 6 / 6 | 6 / 8 | 2 → 3 |
| 715 | 715 e240 1b | Seč, Kraskov – Seč, Žďárec u Seče, odbočka | 3 / 3 | 4 / 4 | 1 → 1 |
| 720 | 720 e120 1b | Heřmanův Městec, Konopáč – Heřmanův Městec, hřbitov | 5 / 4 | 8 / 4 | 1 → 1 |
| 606 | 606 e60 3b | Jezbořice – Čepí, prodejna | 8 / 8 | 8 / 8 | 6 → 3 |
| 604 | 604 e80 2b | Heřmanův Městec, Nová Doubrava – Rozhovice, Doubrava | 5 / 6 | 6 / 6 | 1 → 2 |
| 751 | 751 e120 1b | Hlinsko, nádraží – Hlinsko, škola Resslova | 6 / 5 | 8 / 8 | 1 → 1 |
| 755 | 755 e120 1b; 755 Dědová e240 1b | Jeníkov – Jeníkov, bytovka | 6 / 7 | 8 / 8 | 4 → 2 |
| 758 | 758 e90 1b | Hlinsko, odbočka Studnice – Studnice | 5 / 5 | 6 / 5 | 1 → 1 |
| 777 | 777 e80 1b | Skuteč, Vítězslava Nováka – Skuteč, Žďárec u Skutče, prodejna | 5 / 6 | 6 / 6 | 1 → 1 |
| 778 | 778 e90 1b | Prosetín, lom Mikšov – Prosetín, škola | 5 / 5 | 5 / 5 | 2 → 1 |
| 832 | 832 e90 2b | Borová, pletárna – Krouna, Františky | 4 / 5 | 6 / 6 | 1 → 2 |
| 831 | 831 e60 2b; 831 Miřetín e120 1b | Předhradí – Skuteč, Lažany | 11 / 11 | 12 / 12 | 4 → 3 |
| 238 | 238 e480 1b | Skuteč, Vítězslava Nováka – Skuteč, gymnázium | 2 / 2 | 2 / 2 | 1 → 1 |
| 770 | 770 e120 1b | Krouna, kampelička – Krouna, železniční přejezd | 4 / 4 | 4 / 4 | 1 → 1 |
| 771 | 771 e480 1b | Prosetín, lom Mikšov – Prosetín, škola | 2 / 2 | 2 / 2 | 1 → 1 |
| 774 | 774 e240 1b | Skuteč, Lhota u Skutče, Oborský Mlýn – Skuteč, Zhoř | 3 / 2 | 4 / 4 | 1 → 1 |
| 780 | 780 e120 1b; 780 Nová Ves e120 1b; 780 Slatiňany e480 1b | Chrast, náměstí – Chrast, sokolovna | 7 / 9 | 11 / 11 | 4 → 3 |
| 781 | 781 e120 1b | Horka – Horka, železniční zastávka | 5 / 4 | 8 / 8 | 1 → 1 |
| 782 | 782 e90 1b | Chrast, náměstí – Chrast, obecní domy | 5 / 4 | 5 / 5 | 1 → 1 |
| 783 | 783 e480 1b | Bořice, Podbor – Hrochův Týnec, náměstí | 1 / 1 | 2 / 2 | 1 → 1 |
| 785 | 785 e60 1b; 785 Střemošice e480 1b | Chrast, Tylova – Chrast, rail. st. | 6 / 6 | 9 / 8 | 1 → 2 |
| 651 | 651 e120 1b; 651 + 652 e160 1b | Chroustovice, Pošívalka – Jenišovice, Zalažany | 5 / 5 | 7 / 7 | 1 → 2 |
| 652 | on another card | – | – | – | 0 → 0 |
| 703 | 703 e120 1b; 703 Blížňovice e120 1b; 703 Poděčely e480 1b | Vysoké Mýto, bus st. – Vysoké Mýto, rail. st. | 5 / 6 | 9 / 9 | 3 → 3 |

## Shared roads

All lines of the sheet together, departures 12:00-20:00 at the first place, real → typed.

| Road | Out | Back |
|---|---|---|
| Chrudim – Slatiňany | 23 → 25 | 21 → 25 |
| Chrudim – Kočí | 10 → 13 | 8 → 13 |
| Chrudim – Rabštejnská Lhota | 7 → 10 | 6 → 10 |
| Chrudim – Sobětuchy | 10 → 10 | 7 → 10 |
| Chrudim – Bylany | 15 → 17 | 16 → 18 |
| Chrudim – Heřmanův Městec | 18 → 20 | 17 → 21 |
| Chrudim – Chrast | 13 → 15 | 10 → 15 |
| Heřmanův Městec, nádraží – Kostelec u Heřmanova Městce | 11 → 12 | 9 → 12 |
| Heřmanův Městec, nádraží – Třemošnice | 14 → 16 | 12 → 16 |
| Heřmanův Městec, nádraží – Načešice | 7 → 12 | 4 → 8 |
| Heřmanův Městec, nádraží – Vápenný Podol | 6 → 8 | 6 → 8 |
| Heřmanův Městec, nádraží – Míčov-Sušice | 5 → 8 | 5 → 8 |
| Heřmanův Městec, nádraží – Pardubice | 13 → 14 | 14 → 14 |
| Hlinsko – Holetín | 11 → 14 | 8 → 14 |
| Hlinsko – Raná | 9 → 12 | 8 → 11 |
| Hlinsko – Kladno | 10 → 11 | 9 → 10 |
| Hlinsko – Krouna | 8 → 9 | 6 → 10 |
| Hlinsko – Kameničky | 7 → 8 | 6 → 8 |
| Hlinsko – Studnice | 5 → 6 | 5 → 5 |
| Hlinsko – Trhová Kamenice | 8 → 13 | 9 → 13 |
| Hlinsko – Vítanov | 4 → 4 | 3 → 4 |
| Luže – Chroustovice | 4 → 7 | 5 → 7 |
| Luže – Skuteč | 5 → 9 | 6 → 9 |
| Luže – Chrast | 5 → 9 | 8 → 9 |
| Skuteč – Předhradí | 16 → 20 | 18 → 20 |
| Skuteč – Prosetín | 9 → 9 | 9 → 9 |
| Skuteč – Miřetice | 2 → 2 | 2 → 2 |
| Chrast – Rosice | 8 → 11 | 8 → 10 |
| Chrast – Miřetice | 5 → 8 | 4 → 8 |

## Line by line

### MHD Chrudim 3

The town ring: 3 out to Markovice, 5 back round the town, 1 or 4 from the terminal to Na Větrníku. 13 trips each of 3 and 5, so every 30 (16); every 40 gives 12. The export marks 4 → 3 at Na Větrníku as a run-on (:31 / :32, five times 12:00–20:00): one Simutrans line, "3 + 5 + 4". 5 and 1 are switching: joined 4 buses; apart 3 + 5 with an empty run back (105 minutes, 4 buses) and 1 and 4 with one bus each: 6. Turn of 1 minute at Na Větrníku: the marked 16:31 / 16:32. Loop checked by hand: Na Větrníku :02 → Markovice :40, :42 → terminal :33, :48 → Na Větrníku :00.

- Real trips 13: Chrudim, Na Větrníku → Chrudim, Markovice, hřiště 12:02 12:32 13:02 13:32 14:02 14:32 15:02 15:32 16:02 16:32 17:12 18:12 19:30.
- **MHD Chrudim 3 + 5 + 1**, every 60: Chrudim, Na Větrníku → Chrudim, Markovice, hřiště, 38 min: 12:02 13:02 14:02 15:02 16:02 17:02 18:02 19:02
- **MHD Chrudim 3 + 5 + 4**, every 60: Chrudim, Na Větrníku → Chrudim, Markovice, hřiště, 38 min: 12:32 13:32 14:32 15:32 16:32 17:32 18:32 19:32
- All within 15 minutes of a slot.

### MHD Chrudim 1

On the card of 3.

- Real trips 5: terminál → Chrudim, Na Větrníku 12:48 13:48 14:48 15:48 16:48.
- **MHD Chrudim 3 + 5 + 1**, every 60: terminál → Chrudim, Na Větrníku, 12 min: 12:48 13:48 14:48 15:48 16:48 17:48 18:48 19:48
- All within 15 minutes of a slot.

### MHD Chrudim 4

On the card of 3.

- Real trips 6: terminál → Chrudim, Na Větrníku 12:17 13:17 14:17 15:17 16:17 17:17.
- **MHD Chrudim 3 + 5 + 4**, every 60: terminál → Chrudim, Na Větrníku, 14 min: 12:17 13:17 14:17 15:17 16:17 17:17 18:17 19:17
- All within 15 minutes of a slot.

### MHD Chrudim 5

On the card of 3. The two run-ons of 5 (5:08 on as 2, 6:40 on as 6) are single morning trips: dropped, one sentence on the card. Strojařů has one trip (12:40 from Markovice, 12:49): not typed.

- Real trips 13: Chrudim, Markovice, hřiště → terminál 12:12 12:40 13:12 13:42 14:12 14:42 15:12 15:42 16:12 16:42 17:12 18:12; Chrudim, Markovice, hřiště → Chrudim, Na Větrníku 19:07.
- **MHD Chrudim 3 + 5 + 1**, every 60: Chrudim, Markovice, hřiště → terminál, 51 min: 12:42 13:42 14:42 15:42 16:42 17:42 18:42 19:42
- **MHD Chrudim 3 + 5 + 4**, every 60: Chrudim, Markovice, hřiště → terminál, 51 min: 12:12 13:12 14:12 15:12 16:12 17:12 18:12 19:12
- All within 15 minutes of a slot.

### MHD Chrudim 6

Left out: its stops are on 3, 5 and 704. Topol gets four buses from the town instead of five (704 at 12:57, 15:07, 16:53, 18:52 and 6 at 14:04), back four for three.

- Real trips 2: Chrudim, Obce Ležáků → Chrudim, Topol 13:47; Chrudim, Topol → terminál 14:05.

### MHD Chrudim 2

Three trips out of the terminal, one back. All start at Průmyslová II here, so the 17:53 and 19:00 are typed too; the empty run terminal – Průmyslová II is the road of the morning 5:25.

- Real trips 4: terminál → Chrudim, Na Větrníku 17:53 19:00; Chrudim, Průmyslová II → Chrudim, Na Větrníku 14:25; Chrudim, Na Větrníku → terminál 14:53.
- **MHD Chrudim 2**, every 480: Chrudim, Průmyslová II → Chrudim, Na Větrníku, 26 min: 14:25 17:43 18:50
- **MHD Chrudim 2**, every 480: Chrudim, Na Větrníku → terminál, 17 min: 14:53 18:11 19:18
- All within 15 minutes of a slot.

### 037 Hlinsko – Chrudim – Pardubice

Exact, unchanged. Hlinsko 11:45 is typed because its trip runs Trhová Kamenice – Pardubice after 12:00; its repeat at 19:45 passes Nasavrky after 20:00. The 13:10 Trhová Kamenice – Chrudim: 750 leaves at 13:05.

- Real trips 4: Pardubice, Hlavní nádraží → Hlinsko, nádraží 13:40 17:25; Trhová Kamenice, náměstí → Chrudim, bus st. 13:10; Hlinsko, nádraží → Pardubice, Hlavní nádraží 15:20.
- **037**, every 480: Pardubice, Hlavní nádraží → Hlinsko, nádraží, 67 min: 13:40 17:25
- **037**, every 480: Hlinsko, nádraží → Pardubice, Hlavní nádraží, 72 min: 15:20 19:45
- More than 15 minutes from a slot, or on another number's line: 13:10 Trhová Kamenice, náměstí → Chrudim, bus st..

### 750 Hlinsko – Trhová Kamenice – Nasavrky – Slatiňany – Chrudim – Pardubice

Chrudim – Trhová Kamenice needs four out, Trhová Kamenice – Hlinsko six: every 120 end to end (four each way) and three shuttles each way that run on as 754. Out and back by Veselý Kopec (six real trips take it). Hlinsko :42 is the real 14:42 at nádraží. Pardubice :25 in even hours (review: at the real 12:08 it left Trhová Kamenice for Hlinsko in the minute of 754 Údavy all afternoon; mean wait there real 30, before 34, now 25 minutes).

- Real trips 15: Hlinsko, nádraží → Trhová Kamenice, náměstí 12:10 17:10; Trhová Kamenice, náměstí → Hlinsko, škola Smetanova 13:10 14:11; Chrudim, bus st. → Hlinsko, nádraží 14:45 18:33; Pardubice, Hlavní nádraží → Hlinsko, nádraží 15:15 19:50; Chrudim, bus st. → Trhová Kamenice, náměstí 12:03; Pardubice, Hlavní nádraží → Chrudim, bus st. 12:08; Hlinsko, škola Smetanova → Trhová Kamenice, náměstí 13:45; Chrudim, bus st. → Pardubice, Hlavní nádraží 14:26; Hlinsko, škola Smetanova → Chrudim, bus st. 14:35; Trhová Kamenice, náměstí → Hlinsko, nádraží 16:50; Hlinsko, nádraží → Pardubice, Hlavní nádraží 18:10.
- **750**, every 120: Pardubice, Hlavní nádraží → Hlinsko, nádraží, 91 min: 12:25 14:25 16:25 18:25
- **750**, every 120: Hlinsko, nádraží → Pardubice, Hlavní nádraží, 77 min: 12:42 14:42 16:42 18:42
- **754 + 750**, every 480: Hlinsko, nádraží → Trhová Kamenice, náměstí, 25 min: 12:10 13:50 17:10
- **754 + 750**, every 480: Trhová Kamenice, náměstí → Hlinsko, nádraží, 14 min: 13:10 16:50 19:05
- More than 15 minutes from a slot, or on another number's line: 12:03 Chrudim, bus st. → Trhová Kamenice, náměstí; 12:08 Pardubice, Hlavní nádraží → Chrudim, bus st.; 13:10 Trhová Kamenice, náměstí → Hlinsko, škola Smetanova; 14:11 Trhová Kamenice, náměstí → Hlinsko, škola Smetanova; 14:26 Chrudim, bus st. → Pardubice, Hlavní nádraží; 15:15 Pardubice, Hlavní nádraží → Hlinsko, nádraží; 18:10 Hlinsko, nádraží → Pardubice, Hlavní nádraží; 18:33 Chrudim, bus st. → Hlinsko, nádraží; 19:50 Pardubice, Hlavní nádraží → Hlinsko, nádraží.

### 754 Horní Bradlo – Trhová Kamenice – Údavy – Hlinsko

Switching at Trhová Kamenice (750 in 12:35 / 754 out 12:36; 17:35 / 17:36): joined 1 bus, apart 1 for the 750 shuttles and 1 for Vršov: 2. Four rows, every time real, with the real turns of 1 minute at Trhová Kamenice; only Vršov 17:53 has no real bus (the 17:36 turns at Horní Bradlo). The 13:50 from Hlinsko takes the road by Veselý Kopec, 7 minutes longer. The road by Údavy every 120 at the real :35 and :10: four each way because Vítanov has four real buses from Hlinsko, one of them the short 778 of 13:45.

- Real trips 11: Hlinsko, škola Smetanova → Trhová Kamenice, náměstí 12:35 14:35; Trhová Kamenice, náměstí → Horní Bradlo, Vršov 12:36 15:22; Horní Bradlo, Vršov → Trhová Kamenice, náměstí 12:53 15:40; Trhová Kamenice, náměstí → Hlinsko, škola Smetanova 13:10; Hlinsko, škola Smetanova → Ždírec nad Doubravou, Údavy 16:35; Ždírec nad Doubravou, Údavy → Hlinsko, nádraží 17:20; Trhová Kamenice, náměstí → Horní Bradlo, bus st. 17:36; Horní Bradlo, bus st. → Trhová Kamenice, náměstí 17:47.
- **754 + 750**, every 480: Trhová Kamenice, náměstí → Horní Bradlo, Vršov, 15 min: 12:36 15:22 17:36
- **754 + 750**, every 480: Horní Bradlo, Vršov → Trhová Kamenice, náměstí, 15 min: 12:53 15:40 17:53
- **754 Údavy**, every 120: Hlinsko, škola Smetanova → Trhová Kamenice, náměstí, 32 min: 12:35 14:35 16:35 18:35
- **754 Údavy**, every 120: Trhová Kamenice, náměstí → Hlinsko, škola Smetanova, 30 min: 13:10 15:10 17:10 19:10
- All within 15 minutes of a slot.

### 702 Hlinsko – Miřetice – Chrudim

Seven each way on Miřetice – Chrudim, so every 60. Out by Lukavice, škola (the 13:21) and Smrček (the 15:21) and by Tisovec, back by Tisovec and by Dolní Babákov in turn: each of the three has its bus in every direction it really has one. Four rows, 3 buses, as two rows would need. Lukavička: the only bus of the stop Lukavice, Výsonín.

- Real trips 21: Hlinsko, nádraží → Chrudim, bus st. 12:22 14:20 15:47 16:31 17:28; Chrudim, bus st. → Hlinsko, Srní 12:25 13:21 15:21 16:35; Hlinsko, Srní → Hlinsko, nádraží 13:45 14:38 16:38; Hlinsko, nádraží → Miřetice, bus st. 13:23 18:15; Chrudim, bus st. → Miřetice, bus st. 17:35 18:40; Bítovany, u rybníčka → Chrudim, bus st. 13:02; Chrudim, bus st. → Lukavice, Lukavička 13:51; Miřetice, bus st. → Chrudim, bus st. 14:10; Lukavice, Lukavička → Chrudim, bus st. 14:15; Chrudim, bus st. → Hlinsko, nádraží 14:21.
- **702**, every 120: Chrudim, bus st. → Hlinsko, Srní, 77 min: 13:21 15:21 17:21 19:21
- **702**, every 120: Hlinsko, Srní → Chrudim, bus st., 83 min: 12:42 14:42 16:42 18:42
- **702**, every 120: Chrudim, bus st. → Hlinsko, Srní, 75 min: 12:21 14:21 16:21 18:21
- **702**, every 120: Hlinsko, Srní → Chrudim, bus st., 73 min: 13:42 15:42 17:42 19:42
- **702 Lukavička**, every 480: Chrudim, bus st. → Lukavice, Lukavička, 23 min: 13:51
- **702 Lukavička**, every 480: Lukavice, Lukavička → Chrudim, bus st., 18 min: 14:15
- More than 15 minutes from a slot, or on another number's line: 12:22 Hlinsko, nádraží → Chrudim, bus st.; 13:02 Bítovany, u rybníčka → Chrudim, bus st.; 13:23 Hlinsko, nádraží → Miřetice, bus st.; 14:20 Hlinsko, nádraží → Chrudim, bus st.; 16:31 Hlinsko, nádraží → Chrudim, bus st.; 17:28 Hlinsko, nádraží → Chrudim, bus st.; 18:15 Hlinsko, nádraží → Miřetice, bus st.; 18:40 Chrudim, bus st. → Miřetice, bus st..

### 705 Licibořice,Šiškovice – Svídnice – Slatiňany – Chrudim

Four slots because the 11:35 passes Svídnice and Práčov at 12:00: Svídnice has four buses. Out by the road of the 16:05 (nemocnice, Presy, Škrovád, Na Mýtě, 36 minutes), which 11:35, 14:45 and 16:05 take to Škrovád; Lukavice, škola has 702 four times and 702 Lukavička once for four real buses, the stop Lukavice 12 from Slatiňany for 13 (the village 20 for 18). Turns of 1 minute at Šiškovice (the real 14:10 / 14:10 is 0). Back the 14:10 as far as Trpišov and the 12:10 from there, the only one through Kunčí, rybník.

- Real trips 6: Chrudim, bus st. → Licibořice, Šiškovice 13:35 14:45 16:05; Licibořice, Šiškovice → Chrudim, bus st. 14:10 15:36; Slatiňany, Trpišov → Chrudim, bus st. 12:10.
- **705**, every 480: Chrudim, bus st. → Licibořice, Šiškovice, 36 min: 13:35 14:45 16:05 19:35
- **705**, every 480: Licibořice, Šiškovice → Chrudim, bus st., 29 min: 12:12 14:12 15:34 16:43
- All within 15 minutes of a slot.

### 730 Nasavrky – Ctětín – Miřetice – Podlíšťany – Chrudim

730 every 480 in four rows: Chrudim – Nasavrky and the round Nasavrky – Miřetice, the same number, one bus (on lines apart 2). 15:35 → 15:32 and 16:20 → 16:24 close the turn at Chrudim. 730 Miřetice: the 13:20 through Miřetice and the 14:51. The old switching line 730 + 731 is cut: apart 3 buses with every trip typed, joined at least 8 rows.

- Real trips 7: Chrudim, bus st. → Nasavrky, náměstí 13:20 14:51 16:20; Nasavrky, náměstí → Chrudim, bus st. 13:20 15:35; Nasavrky, náměstí → Miřetice, bus st. 14:48; Miřetice, bus st. → Nasavrky, náměstí 15:05.
- **730**, every 480: Chrudim, bus st. → Nasavrky, náměstí, 45 min: 13:20 16:24
- **730**, every 480: Nasavrky, náměstí → Miřetice, bus st., 11 min: 14:48 17:11
- **730**, every 480: Miřetice, bus st. → Nasavrky, náměstí, 14 min: 15:05 17:28
- **730**, every 480: Nasavrky, náměstí → Chrudim, bus st., 50 min: 15:32 19:18
- **730 Miřetice**, every 480: Nasavrky, náměstí → Chrudim, bus st., 60 min: 13:20
- **730 Miřetice**, every 480: Chrudim, bus st. → Nasavrky, náměstí, 43 min: 14:51
- All within 15 minutes of a slot.

### 731 Krásné,Chlum – Krásné – Nasavrky

Two roads out: by Hodonín and by Vedralka (no other bus). Every 240 instead of 480 with the same bus keeps two buses to Hodonín.

- Real trips 5: Nasavrky, náměstí → Krásné, Chlum, zvonice 14:05 15:35; Krásné, Chlum, zvonice → Nasavrky, náměstí 14:30; Nasavrky, náměstí → Hodonín 15:20; Hodonín → Nasavrky, náměstí 15:23.
- **731**, every 240: Nasavrky, náměstí → Krásné, Chlum, zvonice, 25 min: 14:05 18:05
- **731**, every 240: Krásné, Chlum, zvonice → Nasavrky, náměstí, 15 min: 14:32 18:32
- **731**, every 240: Nasavrky, náměstí → Krásné, Chlum, zvonice, 23 min: 15:35 19:35
- **731**, every 240: Krásné, Chlum, zvonice → Nasavrky, náměstí, 15 min: 12:00 16:00
- More than 15 minutes from a slot, or on another number's line: 15:20 Nasavrky, náměstí → Hodonín; 15:23 Hodonín → Nasavrky, náměstí.

### 704 Chrudim – Kočí – Trojovice – Chrast

Four out, three back, three roads: two rounds every 240 with one bus. Back in the first round the 17:38 as far as Kočí, OSEVA and the 13:45 from there (Topol).

- Real trips 7: Chrudim, bus st. → Chrast, náměstí 12:40 14:50 16:40 18:40; Chrast, náměstí → Chrudim, bus st. 13:45 15:50 17:38.
- **704**, every 240: Chrudim, bus st. → Chrast, náměstí, 42 min: 12:40 16:40
- **704**, every 240: Chrast, náměstí → Chrudim, bus st., 36 min: 13:38 17:38
- **704**, every 240: Chrudim, bus st. → Chrast, náměstí, 46 min: 14:50 18:50
- **704**, every 240: Chrast, náměstí → Chrudim, bus st., 40 min: 15:50 19:50
- All within 15 minutes of a slot.

### 709 Chrudim – Tuněchody – Hrochův Týnec – Bořice,Podbor

Exact on two lines, 2 buses. One line with all four trips on to Vejvanovice (1 bus) passes Tuněchody ten minutes late on the way back; the coordinator chose the exact form.

- Real trips 7: Tuněchody → Chrudim, bus st. 12:01 14:03 16:01; Chrudim, bus st. → Tuněchody 13:49 15:47; Chrudim, bus st. → Vejvanovice 14:47; Vejvanovice → Chrudim, bus st. 15:13.
- **709**, every 480: Chrudim, bus st. → Tuněchody, 12 min: 13:49 15:47 19:47
- **709**, every 480: Tuněchody → Chrudim, bus st., 12 min: 12:01 14:03 16:01
- **709 Vejvanovice**, every 480: Chrudim, bus st. → Vejvanovice, 17 min: 14:47
- **709 Vejvanovice**, every 480: Vejvanovice → Chrudim, bus st., 17 min: 15:13
- All within 15 minutes of a slot.

### 706 Chrudim – Rabštejnská Lhota – Křižanovice – Bojanov – Seč

Unchanged. The short trips Bojanov – Kovářov are on 708.

- Real trips 9: Chrudim, bus st. → Seč, náměstí 12:38 14:43 16:38 18:15; Seč, náměstí → Chrudim, bus st. 13:35 15:35 16:41; Bojanov, kostel → Bojanov, Kovářov, muzeum 13:38 15:33.
- **706**, every 120: Chrudim, bus st. → Seč, náměstí, 47 min: 12:38 14:38 16:38 18:38
- **706**, every 120: Seč, náměstí → Chrudim, bus st., 53 min: 13:35 15:35 17:35 19:35
- **708 + 706**, every 120: Bojanov, kostel → Bojanov, Kovářov, muzeum, 10 min: 13:38 15:38 17:38 19:38
- More than 15 minutes from a slot, or on another number's line: 16:41 Seč, náměstí → Chrudim, bus st.; 18:15 Chrudim, bus st. → Seč, náměstí.

### 707 Chrudim – Mladoňovice – Bojanov – Seč – Běstvina

Three out to Seč, one round by Mladoňovice. Every 180 by one road takes the dam or Padrťský mlýn away; two lines every 240, the round through Mladoňovice (62 minutes) in the same bus as the one by Padrťský mlýn.

- Real trips 8: Seč, náměstí → Běstvina, zámek 12:35 15:32; Chrudim, bus st. → Seč, náměstí 14:38 17:35; Běstvina, zámek → Chrudim, bus st. 12:52; Běstvina, zámek → Seč, náměstí 15:45; Chrudim, bus st. → Bojanov, kostel 15:45; Bojanov, kostel → Chrudim, bus st. 16:17.
- **707**, every 240: Chrudim, bus st. → Běstvina, zámek, 61 min: 13:35 17:35
- **707**, every 240: Běstvina, zámek → Chrudim, bus st., 59 min: 14:38 18:38
- **707**, every 240: Chrudim, bus st. → Bojanov, kostel, 32 min: 15:45 19:45
- **707**, every 240: Bojanov, kostel → Chrudim, bus st., 26 min: 12:19 16:19
- **707 Proseč**, every 240: Chrudim, bus st. → Běstvina, zámek, 67 min: 14:38 18:38
- **707 Proseč**, every 240: Běstvina, zámek → Chrudim, bus st., 59 min: 12:52 16:52
- More than 15 minutes from a slot, or on another number's line: 12:35 Seč, náměstí → Běstvina, zámek; 15:45 Běstvina, zámek → Seč, náměstí.

### 708 Chrudim – Morašice – Hrbokov – Bojanov

Switching at Bojanov, kostel (708 in 13:32 / 706 out 13:38 / 708 out 13:49 at Kovářov): joined 1 bus (102 of 120 minutes), apart 1 for 708 and 1 for the 706 trips: 2.

- Real trips 7: Bojanov, Kovářov, muzeum → Chrudim, bus st. 13:49 15:44 17:28; Chrudim, bus st. → Bojanov, kostel 12:46 14:42; Chrudim, bus st. → Bojanov, Kovářov, muzeum 16:46; Chrudim, bus st. → Bojanov, Kovářov, dolní 18:37.
- **708 + 706**, every 120: Chrudim, bus st. → Bojanov, kostel, 50 min: 12:46 14:46 16:46 18:46
- **708 + 706**, every 120: Bojanov, Kovářov, muzeum → Chrudim, bus st., 36 min: 13:49 15:49 17:49 19:49
- More than 15 minutes from a slot, or on another number's line: 17:28 Bojanov, Kovářov, muzeum → Chrudim, bus st.. Near a slot whose row ends elsewhere: 18:37 Chrudim, bus st. → Bojanov, Kovářov, dolní.

### 710 Chrudim – Heřmanův Městec – Čáslav

Five each way. Every 60 (12 Dec) typed eight with 3 buses; every 90 with 2 keeps the 14:42, 17:42, 14:18 and 17:18.

- Real trips 10: Čáslav, rail. st. → Chrudim, bus st. 12:18 14:18 15:18 17:18 19:18; Chrudim, bus st. → Čáslav, rail. st. 13:42 14:42 15:42 17:42; Chrudim, bus st. → Heřmanův Městec, nádraží 12:42.
- **710**, every 90: Chrudim, bus st. → Čáslav, rail. st., 60 min: 13:12 14:42 16:12 17:42 19:12
- **710**, every 90: Čáslav, rail. st. → Chrudim, bus st., 59 min: 12:48 14:18 15:48 17:18 18:48
- More than 15 minutes from a slot, or on another number's line: 12:18 Čáslav, rail. st. → Chrudim, bus st.; 12:42 Chrudim, bus st. → Heřmanův Městec, nádraží; 13:42 Chrudim, bus st. → Čáslav, rail. st.; 15:18 Čáslav, rail. st. → Chrudim, bus st.; 15:42 Chrudim, bus st. → Čáslav, rail. st.; 19:18 Čáslav, rail. st. → Chrudim, bus st..

### 711 Chrudim – Sobětuchy – Rozhovice – Čepí – Heřmanův Městec

Unchanged but for Heřmanův Městec 15:17, now with a time (the bus arrives 15:15).

- Real trips 4: Chrudim, bus st. → Dřenice 13:20; Dřenice → Chrudim, bus st. 13:36; Chrudim, bus st. → Heřmanův Městec, nádraží 14:45; Heřmanův Městec, nádraží → Chrudim, bus st. 15:05.
- **711**, every 480: Chrudim, bus st. → Dřenice, 15 min: 13:20
- **711**, every 480: Dřenice → Chrudim, bus st., 13 min: 13:36
- **711**, every 480: Chrudim, bus st. → Heřmanův Městec, nádraží, 30 min: 14:45
- **711**, every 480: Heřmanův Městec, nádraží → Chrudim, bus st., 23 min: 15:17
- All within 15 minutes of a slot.

### 713 Chrudim – Morašice – Heřmanův Městec – Načešice – Podhořany u Ronova n.D. – Ronov n.Doubr.

Seven each way between Chrudim and Heřmanův Městec, by two roads in turn: 12:44 and 14:44 by Lány, 13:46 and 15:46 by Stolany. Two lines every 120, both to Ronov. Back by Stolany: the 16:47 to Heřmanův Městec and the 14:52 from there. The switching lines 713 + 712, + 714 + 715 and + 720 are cut.

- Real trips 15: Chrudim, bus st. → Ronov nad Doubravou, náměstí 12:44 14:44 15:46 17:49 19:33; Heřmanův Městec, nádraží → Chrudim, bus st. 12:52 14:52 18:15 19:00; Ronov nad Doubravou, náměstí → Chrudim, bus st. 13:36 15:50 16:47; Chrudim, bus st. → Heřmanův Městec, nádraží 13:46 18:36; Ronov nad Doubravou, náměstí → Heřmanův Městec, nádraží 17:26.
- **713**, every 120: Chrudim, bus st. → Ronov nad Doubravou, náměstí, 57 min: 12:44 14:44 16:44 18:44
- **713**, every 120: Ronov nad Doubravou, náměstí → Chrudim, bus st., 50 min: 13:43 15:43 17:43 19:43
- **713 Stolany**, every 120: Chrudim, bus st. → Ronov nad Doubravou, náměstí, 54 min: 13:46 15:46 17:46 19:46
- **713 Stolany**, every 120: Ronov nad Doubravou, náměstí → Chrudim, bus st., 54 min: 12:47 14:47 16:47 18:47
- More than 15 minutes from a slot, or on another number's line: 12:52 Heřmanův Městec, nádraží → Chrudim, bus st.; 14:52 Heřmanův Městec, nádraží → Chrudim, bus st.; 17:26 Ronov nad Doubravou, náměstí → Heřmanův Městec, nádraží; 19:00 Heřmanův Městec, nádraží → Chrudim, bus st..

### 712 Ronov n.Doubr. – Biskupice – Kněžice – Ronov n.Doubr.,Moravany – Třemošnice

The two halves are one trip of the same number: one row, a loop.

- Real trips 6: Ronov nad Doubravou, náměstí → Ronov nad Doubravou, Moravany 12:42 13:40 15:45; Ronov nad Doubravou, Moravany → Ronov nad Doubravou, náměstí 12:55 13:58 16:04.
- **712**, every 480: Ronov nad Doubravou, náměstí → Ronov nad Doubravou, náměstí, 26 min: 12:42 13:40 15:45
- All within 15 minutes of a slot.

### 714 Chrudim – Heřmanův Městec – Prachovice – Třemošnice – Ronov n.Doubr.

Five to seven each way; Heřmanův Městec – Třemošnice needs eleven out with 604: every 80 on both. By the works and Skoranov here (14:20, 15:15, 15:38 and 16:30 run by Skoranov, 14:16 by the works), by hájovna on 604. Between ZŠ and Třemošnice the row takes the road of the 604 at 14:54 and 14:28, the only trips by both. The 16:35 is the only one through Lány and Morašice (713 stops there). 714 Ronov: Žlebské Chvalovice has no other line of this sheet; the empty run is the road of 604 from the works.

- Real trips 15: Chrudim, bus st. → Třemošnice, bus st. 13:10 14:20 15:38 16:35; Třemošnice, bus st. → Chrudim, bus st. 13:35 14:16 15:15 16:30; Heřmanův Městec, nádraží → Třemošnice, bus st. 12:02; Ronov nad Doubravou, náměstí → Prachovice, závod 14:07; Třemošnice, bus st. → Ronov nad Doubravou, náměstí 15:45; Třemošnice, bus st. → Heřmanův Městec, nádraží 17:35; Chrudim, bus st. → Heřmanův Městec, nádraží 18:40; Heřmanův Městec, nádraží → Ronov nad Doubravou, náměstí 19:00; Ronov nad Doubravou, náměstí → Třemošnice, bus st. 19:35.
- **714**, every 80: Chrudim, bus st. → Třemošnice, bus st., 50 min: 13:00 14:20 15:40 17:00 18:20 19:40
- **714**, every 80: Třemošnice, bus st. → Chrudim, bus st., 50 min: 12:56 14:16 15:36 16:56 18:16 19:36
- **714 Ronov**, every 480: Ronov nad Doubravou, náměstí → Prachovice, závod, 23 min: 14:07 18:45
- **714 Ronov**, every 480: Třemošnice, bus st. → Ronov nad Doubravou, náměstí, 5 min: 15:45 19:21
- More than 15 minutes from a slot, or on another number's line: 13:35 Třemošnice, bus st. → Chrudim, bus st.; 15:15 Třemošnice, bus st. → Chrudim, bus st.; 16:30 Třemošnice, bus st. → Chrudim, bus st.; 16:35 Chrudim, bus st. → Třemošnice, bus st.; 17:35 Třemošnice, bus st. → Heřmanův Městec, nádraží; 18:40 Chrudim, bus st. → Heřmanův Městec, nádraží; 19:00 Heřmanův Městec, nádraží → Ronov nad Doubravou, náměstí; 19:35 Ronov nad Doubravou, náměstí → Třemošnice, bus st..

### 715 Seč – Třemošnice – Prachovice

The four trips of one bus in their real order (12:55, 14:31, 15:18, 19:55), every 240 with the same bus: Seč – Starý Dvůr four each way for three.

- Real trips 7: Seč, náměstí → Prachovice, závod 12:55; Prachovice, závod → Seč, náměstí 13:16; Prachovice, závod → Seč, Hoješín 14:31; Seč, Hoješín → Třemošnice, bus st. 15:18; Seč, náměstí → Třemošnice, Starý Dvůr 16:00; Třemošnice, Starý Dvůr → Seč, náměstí 16:20; Třemošnice, bus st. → Seč, náměstí 19:55.
- **715**, every 240: Seč, náměstí → Prachovice, závod, 21 min: 12:55 16:55
- **715**, every 240: Prachovice, závod → Seč, Hoješín, 31 min: 14:31 18:31
- **715**, every 240: Seč, Hoješín → Třemošnice, bus st., 25 min: 15:18 19:18
- **715**, every 240: Třemošnice, bus st. → Seč, náměstí, 14 min: 15:55 19:55
- More than 15 minutes from a slot, or on another number's line: 13:16 Prachovice, závod → Seč, náměstí; 16:00 Seč, náměstí → Třemošnice, Starý Dvůr; 16:20 Třemošnice, Starý Dvůr → Seč, náměstí.

### 720 Ronov n.Doubr. – Třemošnice – Míčov – Sušice – Heřmanův Městec

Five each way to Míčov, three on to Třemošnice. Every 120 with four rows (111 of 120 minutes): Slavkovice needs four, Vlastějov has only the 14:13. Out by the road of the 13:15, 15:15 and 16:05 (Slavkovice, Jetonice, Míčov), on to Ronov as the 18:02; Sušice is on the short round; back the 714 of 19:35 as far as Třemošnice.

- Real trips 10: Třemošnice, bus st. → Heřmanův Městec, nádraží 12:07 14:30 17:10; Heřmanův Městec, nádraží → Třemošnice, bus st. 13:15 16:05; Heřmanův Městec, nádraží → Míčov-Sušice, Míčov, točna 14:13 15:15; Míčov-Sušice, Míčov, točna → Heřmanův Městec, nádraží 14:25 15:34; Heřmanův Městec, nádraží → Ronov nad Doubravou, náměstí 18:02.
- **720**, every 120: Heřmanův Městec, nádraží → Ronov nad Doubravou, náměstí, 40 min: 13:15 15:15 17:15 19:15
- **720**, every 120: Ronov nad Doubravou, náměstí → Heřmanův Městec, nádraží, 36 min: 12:05 14:05 16:05 18:05
- **720**, every 120: Heřmanův Městec, nádraží → Míčov-Sušice, Míčov, točna, 12 min: 12:43 14:43 16:43 18:43
- **720**, every 120: Míčov-Sušice, Míčov, točna → Heřmanův Městec, nádraží, 15 min: 12:57 14:57 16:57 18:57
- More than 15 minutes from a slot, or on another number's line: 14:13 Heřmanův Městec, nádraží → Míčov-Sušice, Míčov, točna; 14:30 Třemošnice, bus st. → Heřmanův Městec, nádraží; 15:34 Míčov-Sušice, Míčov, točna → Heřmanův Městec, nádraží; 16:05 Heřmanův Městec, nádraží → Třemošnice, bus st.; 17:10 Třemošnice, bus st. → Heřmanův Městec, nádraží; 18:02 Heřmanův Městec, nádraží → Ronov nad Doubravou, náměstí.

### 606 Pardubice – Čepí – Heřmanův Městec – Vápenný Podol – Seč

Eight from Pardubice at about :20, eight back at Heřmanův Městec. All to Seč: 3 buses, the same as a second line for the short trips.

- Real trips 19: Pardubice, Hlavní nádraží → Seč, náměstí 14:20 15:20 17:20 18:28 19:37; Heřmanův Městec, nádraží → Pardubice, Hlavní nádraží 12:05 13:32 15:32 17:02; Seč, náměstí → Pardubice, Hlavní nádraží 12:33 13:33 15:35 18:31; Pardubice, Hlavní nádraží → Heřmanův Městec, nádraží 12:26 13:20 16:22; Heřmanův Městec, nádraží → Vápenný Podol 13:47; Vápenný Podol → Heřmanův Městec, nádraží 14:14; Seč, náměstí → Heřmanův Městec, nádraží 16:40.
- **606**, every 60: Pardubice, Hlavní nádraží → Seč, náměstí, 69 min: 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20
- **606**, every 60: Seč, náměstí → Pardubice, Hlavní nádraží, 60 min: 12:33 13:33 14:33 15:33 16:33 17:33 18:33 19:33
- More than 15 minutes from a slot, or on another number's line: 13:32 Heřmanův Městec, nádraží → Pardubice, Hlavní nádraží; 14:14 Vápenný Podol → Heřmanův Městec, nádraží; 15:32 Heřmanův Městec, nádraží → Pardubice, Hlavní nádraží; 19:37 Pardubice, Hlavní nádraží → Seč, náměstí.

### 604 Pardubice – Heřmanův Městec – Prachovice – Seč – Třemošnice – Běstvina

Six from Pardubice, five on: every 80. By hájovna, as 12:33, 13:02, 16:01, 18:30 and 19:25 run; the works and Skoranov have 714. Out at the afternoon pace: 36 minutes to Heřmanův Městec (12:54, 13:54, 15:54; 30 only from 17:25), 23 on to Třemošnice, 8 to Běstvina: 67, so Běstvina leaves at 16:04 for the real 16:01. 134 of 160 minutes.

- Real trips 14: Pardubice, Hlavní nádraží → Heřmanův Městec, nádraží 12:54 13:54 15:54; Třemošnice, bus st. → Pardubice, Hlavní nádraží 12:33 14:28; Heřmanův Městec, nádraží → Třemošnice, bus st. 13:02 14:02; Pardubice, Hlavní nádraží → Třemošnice, bus st. 14:54 19:25; Běstvina, zámek → Pardubice, Hlavní nádraží 16:01 18:30; Třemošnice, bus st. → Běstvina, zámek 14:56; Pardubice, Hlavní nádraží → Běstvina, zámek 17:25; Heřmanův Městec, nádraží → Pardubice, Hlavní nádraží 18:02.
- **604**, every 80: Pardubice, Hlavní nádraží → Běstvina, zámek, 67 min: 12:14 13:34 14:54 16:14 17:34 18:54
- **604**, every 80: Běstvina, zámek → Pardubice, Hlavní nádraží, 63 min: 12:04 13:24 14:44 16:04 17:24 18:44
- More than 15 minutes from a slot, or on another number's line: 12:33 Třemošnice, bus st. → Pardubice, Hlavní nádraží; 12:54 Pardubice, Hlavní nádraží → Heřmanův Městec, nádraží; 13:54 Pardubice, Hlavní nádraží → Heřmanův Městec, nádraží; 14:28 Třemošnice, bus st. → Pardubice, Hlavní nádraží; 14:56 Třemošnice, bus st. → Běstvina, zámek; 15:54 Pardubice, Hlavní nádraží → Heřmanův Městec, nádraží; 19:25 Pardubice, Hlavní nádraží → Třemošnice, bus st..

### 751 Hlinsko – Herálec

Unchanged: hourly, all real minutes; four rows of one value.

- Real trips 11: Hlinsko, nádraží → Herálec 13:10 15:10 17:10 18:10; Herálec → Hlinsko, nádraží 13:40 15:35 17:35; Hlinsko, nádraží → Vortová, točna 14:10 16:10; Vortová, točna → Hlinsko, nádraží 14:40 16:40.
- **751**, every 120: Hlinsko, nádraží → Herálec, 22 min: 13:10 15:10 17:10 19:10
- **751**, every 120: Herálec → Hlinsko, nádraží, 25 min: 13:35 15:35 17:35 19:35
- **751**, every 120: Hlinsko, nádraží → Vortová, točna, 20 min: 12:10 14:10 16:10 18:10
- **751**, every 120: Vortová, točna → Hlinsko, nádraží, 15 min: 12:40 14:40 16:40 18:40
- More than 15 minutes from a slot, or on another number's line: 18:10 Hlinsko, nádraží → Herálec.

### 755 Hlinsko – Svratka – Krouna

Seven from Hlinsko to Kameničky, six to Svratka. Every 120 to Krouna at the real 14:20 and 16:20; every 240 the round to Dědová (14:45 / 15:15) and the road Dědová – Svratka of the 17:10, from Kameničky, pošta by Chlumětín as the 13:06, on to Svratouch, back by Filipov as the 13:00. Krejcar and the stop Kameničky (one bus, 17:41) are given up for it: Chlumětín has six buses from Hlinsko for five.

- Real trips 13: Svratouch, horní → Hlinsko, nádraží 13:00 17:10 19:20; Hlinsko, nádraží → Krouna, kampelička 13:06 14:20 15:28; Krouna, kampelička → Hlinsko, nádraží 14:10 15:35; Hlinsko, nádraží → Svratouch, horní 16:20 18:10; Hlinsko, nádraží → Dědová 14:45; Dědová → Hlinsko, nádraží 15:15; Hlinsko, nádraží → Svratka, bus st. 17:10.
- **755**, every 120: Hlinsko, nádraží → Krouna, kampelička, 47 min: 12:20 14:20 16:20 18:20
- **755**, every 120: Krouna, kampelička → Hlinsko, nádraží, 45 min: 13:09 15:09 17:09 19:09
- **755 Dědová**, every 240: Hlinsko, nádraží → Dědová, 30 min: 14:45 18:45
- **755 Dědová**, every 240: Dědová → Hlinsko, nádraží, 20 min: 15:17 19:17
- **755 Dědová**, every 240: Hlinsko, nádraží → Svratouch, horní, 47 min: 13:10 17:10
- **755 Dědová**, every 240: Svratouch, horní → Hlinsko, nádraží, 43 min: 13:59 17:59
- More than 15 minutes from a slot, or on another number's line: 13:00 Svratouch, horní → Hlinsko, nádraží; 14:10 Krouna, kampelička → Hlinsko, nádraží; 15:28 Hlinsko, nádraží → Krouna, kampelička; 15:35 Krouna, kampelička → Hlinsko, nádraží. Near a slot whose row ends elsewhere: 13:06 Hlinsko, nádraží → Krouna, kampelička.

### 758 Hlinsko – Studnice – Vojnův Městec – Krucemburk

Five each way at Studnice with the short round: every 90; every 120 is one short. By škola Smetanova and pošta the 12:10 takes 24 minutes and the 14:35 30: the row has 30, Krucemburk leaves at 12:42 and every 90 (the real 17:15 at 17:12).

- Real trips 10: Hlinsko, nádraží → Krucemburk, náměstí Jana Zrzavého 12:10 14:35 16:22 18:22; Krucemburk, náměstí Jana Zrzavého → Hlinsko, nádraží 12:35 15:18 17:15 19:40; Hlinsko, škola Smetanova → Studnice 14:15; Studnice → Hlinsko, nádraží 14:23.
- **758**, every 90: Hlinsko, nádraží → Krucemburk, náměstí Jana Zrzavého, 30 min: 12:10 13:40 15:10 16:40 18:10 19:40
- **758**, every 90: Krucemburk, náměstí Jana Zrzavého → Hlinsko, nádraží, 25 min: 12:42 14:12 15:42 17:12 18:42
- More than 15 minutes from a slot, or on another number's line: 14:15 Hlinsko, škola Smetanova → Studnice; 14:35 Hlinsko, nádraží → Krucemburk, náměstí Jana Zrzavého; 15:18 Krucemburk, náměstí Jana Zrzavého → Hlinsko, nádraží; 16:22 Hlinsko, nádraží → Krucemburk, náměstí Jana Zrzavého; 19:40 Krucemburk, náměstí Jana Zrzavého → Hlinsko, nádraží.

### 777 Skuteč – Hlinsko

Five and six on Skuteč – Pokřikov, four and three from end to end: every 80 with one bus instead of two lines.

- Real trips 11: Hlinsko, nádraží → Skuteč, náměstí 12:40 15:00 17:20 18:35; Skuteč, náměstí → Hlinsko, nádraží 13:05 15:45 18:03; Pokřikov → Skuteč, náměstí 12:40 14:40; Skuteč, U Špitálku → Pokřikov 12:10; Skuteč, náměstí → Pokřikov 14:18.
- **777**, every 80: Hlinsko, nádraží → Skuteč, náměstí, 30 min: 12:20 13:40 15:00 16:20 17:40 19:00
- **777**, every 80: Skuteč, náměstí → Hlinsko, nádraží, 33 min: 13:05 14:25 15:45 17:05 18:25 19:45
- More than 15 minutes from a slot, or on another number's line: 12:10 Skuteč, U Špitálku → Pokřikov; 12:40 Hlinsko, nádraží → Skuteč, náměstí; 14:40 Pokřikov → Skuteč, náměstí; 17:20 Hlinsko, nádraží → Skuteč, náměstí; 18:03 Skuteč, náměstí → Hlinsko, nádraží; 18:35 Hlinsko, nádraží → Skuteč, náměstí.

### 778 Vítanov – Hlinsko – Mrákotín – Skuteč

Five each way: every 90. The Skuteč minutes are moved off 832, which shares Kladno – Hlinsko (30 to 60 minutes apart).

- Real trips 12: Skuteč, náměstí → Hlinsko, nádraží 12:03 13:03 14:28 15:50 17:12; Hlinsko, nádraží → Skuteč, náměstí 12:25 13:45 14:33 16:35 18:15; Hlinsko, nádraží → Vítanov 13:45; Vítanov → Hlinsko, nádraží 14:10.
- **778**, every 90: Hlinsko, nádraží → Skuteč, náměstí, 35 min: 12:15 13:45 15:15 16:45 18:15 19:45
- **778**, every 90: Skuteč, náměstí → Hlinsko, nádraží, 40 min: 12:58 14:28 15:58 17:28 18:58
- More than 15 minutes from a slot, or on another number's line: 12:03 Skuteč, náměstí → Hlinsko, nádraží; 13:45 Hlinsko, nádraží → Vítanov; 14:10 Vítanov → Hlinsko, nádraží; 14:33 Hlinsko, nádraží → Skuteč, náměstí; 17:12 Skuteč, náměstí → Hlinsko, nádraží.

### 832 Polička – Borová – Krouna – Hlinsko

Five out, four back: every 90. Out by Otradov (two real trips) and Rychnov; back by Čachnov, Pec and Kladno (the 12:50), the only bus from there to Hlinsko.

- Real trips 9: Polička, bus st. → Hlinsko, nádraží 12:50 14:08 16:13; Hlinsko, nádraží → Polička, bus st. 13:10 15:10 18:10; Hlinsko, nádraží → Borová, rail. st. 14:20 16:10; Borová, rail. st. → Hlinsko, nádraží 15:20.
- **832**, every 90: Hlinsko, nádraží → Polička, bus st., 59 min: 13:10 14:40 16:10 17:40 19:10
- **832**, every 90: Polička, bus st. → Hlinsko, nádraží, 56 min: 13:20 14:50 16:20 17:50 19:20
- More than 15 minutes from a slot, or on another number's line: 12:50 Polička, bus st. → Hlinsko, nádraží; 14:08 Polička, bus st. → Hlinsko, nádraží; 14:20 Hlinsko, nádraží → Borová, rail. st.; 15:10 Hlinsko, nádraží → Polička, bus st.; 18:10 Hlinsko, nádraží → Polička, bus st..

### 831 Polička – Borová – Proseč – Zderaz – Skuteč

Every 60 as before, 2 buses instead of 3: 51 and 50 minutes driven, the real waits at Borová, Proseč and Skuteč (10 and 9 minutes) left out, Žďárec :00 as the real 18:00 and 19:00 instead of :53. All trips of Polička keep their minute, those of Žďárec are at most 7 off; Proseč towards Polička :24 for the real :20 and :25. Miřetín: four each way, every 120 at :05 and :20, 20 to 25 minutes after the main line between Skuteč and Předhradí.

- Real trips 24: Polička, bus st. → Skuteč, Žďárec u Skutče, rail. st. 12:05 14:05 15:05 16:05 17:05 19:05; Skuteč, Žďárec u Skutče, rail. st. → Polička, bus st. 12:53 13:53 14:53 15:53 16:53; Skuteč, náměstí → Proseč, náměstí 12:05 14:20 16:10 17:10; Proseč, náměstí → Skuteč, náměstí 12:45 13:40 15:05 16:45; Skuteč, Žďárec u Skutče, rail. st. → Proseč, náměstí 18:00 19:00; Skuteč, náměstí → Skuteč, Žďárec u Skutče, rail. st. 14:06; Polička, bus st. → Proseč, náměstí 18:05; Proseč, náměstí → Skuteč, Žďárec u Skutče, rail. st. 18:35.
- **831**, every 60: Polička, bus st. → Skuteč, Žďárec u Skutče, rail. st., 51 min: 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05
- **831**, every 60: Skuteč, Žďárec u Skutče, rail. st. → Polička, bus st., 50 min: 12:00 13:00 14:00 15:00 16:00 17:00 18:00 19:00
- **831 Miřetín**, every 120: Proseč, náměstí → Skuteč, náměstí, 21 min: 13:05 15:05 17:05 19:05
- **831 Miřetín**, every 120: Skuteč, náměstí → Proseč, náměstí, 21 min: 12:20 14:20 16:20 18:20
- More than 15 minutes from a slot, or on another number's line: 12:45 Proseč, náměstí → Skuteč, náměstí; 13:40 Proseč, náměstí → Skuteč, náměstí; 16:45 Proseč, náměstí → Skuteč, náměstí; 17:10 Skuteč, náměstí → Proseč, náměstí.

### 238 Skuteč – Prosetín – Mrákotín – Skuteč

Two real trips: exact (12 Dec: every 120).

- Real trips 2: Skuteč, náměstí → Skuteč, náměstí 13:46 15:46.
- **238**, every 480: Skuteč, náměstí → Skuteč, náměstí, 22 min: 13:46 15:46
- All within 15 minutes of a slot.

### 770 Skuteč – Krouna – Pustá Kamenice – Krouna,Čachnov

Four each way to Krouna, two to Čachnov: every 120 to the end at the real 13:07 and 13:45.

- Real trips 8: Krouna, kampelička → Skuteč, náměstí 12:45 16:30; Krouna, Čachnov, rail. st. → Skuteč, náměstí 13:45 15:27; Skuteč, KB → Krouna, kampelička 17:30 18:15; Skuteč, KB → Krouna, Čachnov, rail. st. 13:08; Skuteč, náměstí → Krouna, Čachnov, rail. st. 14:53.
- **770**, every 120: Skuteč, náměstí → Krouna, Čachnov, rail. st., 29 min: 13:07 15:07 17:07 19:07
- **770**, every 120: Krouna, Čachnov, rail. st. → Skuteč, náměstí, 31 min: 13:45 15:45 17:45 19:45
- More than 15 minutes from a slot, or on another number's line: 12:45 Krouna, kampelička → Skuteč, náměstí; 15:27 Krouna, Čachnov, rail. st. → Skuteč, náměstí; 16:30 Krouna, kampelička → Skuteč, náměstí; 17:30 Skuteč, KB → Krouna, kampelička; 18:15 Skuteč, KB → Krouna, kampelička.

### 771 Miřetice – Skuteč

Unchanged.

- Real trips 4: Skuteč, náměstí → Miřetice, bus st. 12:48 14:28; Miřetice, bus st. → Skuteč, náměstí 13:20 15:01.
- **771**, every 480: Skuteč, náměstí → Miřetice, bus st., 25 min: 12:48 14:28
- **771**, every 480: Miřetice, bus st. → Skuteč, náměstí, 25 min: 13:20 15:01
- All within 15 minutes of a slot.

### 774 Luže – Hluboká – Perálec – Hněvětice – Skuteč

Three out, two back. Every 480 was one short outbound; every 240 with the same bus is not.

- Real trips 5: Skuteč, KB → Hluboká, Střítež 13:25; Hluboká, Střítež → Skuteč, KB 14:01; Skuteč, KB → Luže, kostel 15:15; Skuteč, KB → Luže, bus st. 16:50; Luže, kostel → Skuteč, KB 16:55.
- **774**, every 240: Skuteč, KB → Hluboká, Střítež, 34 min: 13:25 17:25
- **774**, every 240: Hluboká, Střítež → Skuteč, KB, 21 min: 14:01 18:01
- **774**, every 240: Skuteč, KB → Luže, kostel, 45 min: 15:15 19:15
- **774**, every 240: Luže, kostel → Skuteč, KB, 32 min: 12:50 16:50
- More than 15 minutes from a slot, or on another number's line: 16:50 Skuteč, KB → Luže, bus st..

### 780 Skuteč – Chrast – Chrudim

Seven and six between Chrudim and Chrast by Vlčnov: hourly at the real :08, by Chacholice in even and by Nová Ves in odd hours. Skuteč :03 is what the 63 minutes by Bítovany leave (turns of 2 minutes). Slatiňany: the three real trips; the 12:38 goes on to Chrast.

- Real trips 17: Chrudim, bus st. → Skuteč, náměstí 12:08 13:08 14:08 15:08 17:08; Skuteč, náměstí → Chrudim, bus st. 13:20 14:14 15:10 17:05 18:16; Chrudim, bus st. → Chrast, náměstí 13:55 15:38 18:38; Chrast, náměstí → Chrudim, bus st. 14:55 16:28; Chrudim, bus st. → Bítovany, u rybníčka 12:38; Chrudim, bus st. → Skuteč, KB 16:10.
- **780**, every 120: Chrudim, bus st. → Skuteč, náměstí, 53 min: 12:08 14:08 16:08 18:08
- **780**, every 120: Skuteč, náměstí → Chrudim, bus st., 63 min: 13:03 15:03 17:03 19:03
- **780 Nová Ves**, every 120: Chrudim, bus st. → Skuteč, náměstí, 37 min: 13:08 15:08 17:08 19:08
- **780 Nová Ves**, every 120: Skuteč, náměstí → Chrudim, bus st., 39 min: 12:14 14:14 16:14 18:14
- **780 Slatiňany**, every 480: Chrudim, bus st. → Chrast, náměstí, 22 min: 12:38 13:55 15:38
- **780 Slatiňany**, every 480: Chrast, náměstí → Chrudim, bus st., 32 min: 13:05 14:55 16:28
- More than 15 minutes from a slot, or on another number's line: 13:20 Skuteč, náměstí → Chrudim, bus st.; 18:38 Chrudim, bus st. → Chrast, náměstí. Near a slot whose row ends elsewhere: 12:38 Chrudim, bus st. → Bítovany, u rybníčka; 16:10 Chrudim, bus st. → Skuteč, KB.

### 781 Chrast – Miřetice

Hourly in reality from 12:35 to 16:40, so hourly here, 1 bus; every 90 is nearer in number (five) but moves half of the trips by 30 minutes. The odd-hour row out takes the road of 14:38, 15:40 and 16:40 (railway station and Smrček); the 12:35 and the 13:04 roads keep Osady Ležáků and Smrček – Chrast.

- Real trips 9: Chrast, náměstí → Miřetice, bus st. 12:35 13:38 14:38 15:40 16:40; Miřetice, bus st. → Chrast, náměstí 13:04 14:06 15:07 16:06.
- **781**, every 120: Chrast, náměstí → Miřetice, bus st., 23 min: 13:38 15:38 17:38 19:38
- **781**, every 120: Miřetice, bus st. → Chrast, náměstí, 19 min: 12:06 14:06 16:06 18:06
- **781**, every 120: Chrast, náměstí → Miřetice, bus st., 23 min: 12:38 14:38 16:38 18:38
- **781**, every 120: Miřetice, bus st. → Chrast, náměstí, 13 min: 13:06 15:06 17:06 19:06
- All within 15 minutes of a slot.

### 782 Chrast – Chroustovice – Uhersko

Five on Chrast – Rosice, four to Chroustovice, two or three to Uhersko: every 90 with one bus. Back by the road of the 7:00, the only one with both Bor and Brčekoly (the 15:36 starts at Bor).

- Real trips 10: Chrast, náměstí → Chroustovice, náměstí 12:40 19:02; Chrast, náměstí → Uhersko, rail. st. 14:08 16:15; Uhersko, rail. st. → Chrast, náměstí 15:15 17:13; Chroustovice, náměstí → Uhersko, rail. st. 12:30; Chroustovice, náměstí → Chrast, náměstí 13:22; Chrast, náměstí → Rosice, Bor u Chroustovic 15:21; Rosice, Bor u Chroustovic → Chrast, náměstí 15:36.
- **782**, every 90: Chrast, náměstí → Uhersko, rail. st., 34 min: 12:40 14:10 15:40 17:10 18:40
- **782**, every 90: Uhersko, rail. st. → Chrast, náměstí, 33 min: 12:05 13:35 15:05 16:35 18:05 19:35
- More than 15 minutes from a slot, or on another number's line: 12:30 Chroustovice, náměstí → Uhersko, rail. st.; 13:22 Chroustovice, náměstí → Chrast, náměstí; 15:21 Chrast, náměstí → Rosice, Bor u Chroustovic; 16:15 Chrast, náměstí → Uhersko, rail. st.; 17:13 Uhersko, rail. st. → Chrast, náměstí; 19:02 Chrast, náměstí → Chroustovice, náměstí.

### 783 Chrast – Hrochův Týnec – Chrast

The loop 14:45 is typed in its two halves with Podbor in between; two rounds, one bus. 12 Dec: five rows.

- Real trips 4: Hrochův Týnec, náměstí → Bořice, Podbor 12:57; Bořice, Podbor → Hrochův Týnec, náměstí 13:02; Hrochův Týnec, náměstí → Chrast, náměstí 13:20; Chrast, náměstí → Chrast, náměstí 14:45.
- **783**, every 480: Chrast, náměstí → Bořice, Podbor, 24 min: 12:36 14:45
- **783**, every 480: Bořice, Podbor → Chrast, náměstí, 27 min: 13:16 15:11
- All within 15 minutes of a slot.

### 785 Chrast – Luže – Střemošice

Eight from Chrast to Luže: every 60 at :35 and :01. Střemošice: the only 785 there.

- Real trips 15: Chrast, rail. st. → Luže, bus st. 13:35 14:30 15:39 16:35 17:39 18:32; Luže, bus st. → Chrast, rail. st. 15:00 16:01 17:51; Chrast, náměstí → Chrast, rail. st. 14:09 16:48; Chrast, náměstí → Střemošice 12:32; Střemošice → Chrast, rail. st. 12:56; Luže, bus st. → Chrast, náměstí 14:04; Chrast, náměstí → Luže, bus st. 19:20.
- **785**, every 60: Chrast, rail. st. → Luže, bus st., 20 min: 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35
- **785**, every 60: Luže, bus st. → Chrast, rail. st., 27 min: 12:01 13:01 14:01 15:01 16:01 17:01 18:01 19:01
- **785 Střemošice**, every 480: Chrast, náměstí → Střemošice, 23 min: 12:32
- **785 Střemošice**, every 480: Střemošice → Chrast, rail. st., 29 min: 12:56
- More than 15 minutes from a slot, or on another number's line: 16:48 Chrast, náměstí → Chrast, rail. st.; 19:20 Chrast, náměstí → Luže, bus st..

### 651 Dašice – Uhersko – Chroustovice – Jenišovice – Luže – Skuteč

Four to five each way at Luže. Uhersko every 120; Dašice every 160 with the round of 652. Switching at Dašice (651 in 13:14 / 652 out 13:40, back 14:01 / 651 out 14:05): joined 1 bus (151 of 160 minutes), apart 2. From Dašice by Turov and Slepotice, křižovatka, which have only the 15:30.

- Real trips 11: Skuteč, náměstí → Dašice, náměstí 12:13 14:05; Uhersko, rail. st. → Luže, bus st. 16:13 19:13; Uhersko, rail. st. → Skuteč, náměstí 13:13; Dašice, náměstí → Skuteč, náměstí 14:05; Dašice, náměstí → Uhersko, rail. st. 15:30; Skuteč, náměstí → Chroustovice, náměstí 16:05; Chroustovice, náměstí → Skuteč, náměstí 17:18; Luže, bus st. → Skuteč, náměstí 18:02; Skuteč, náměstí → Uhersko, rail. st. 18:17.
- **651**, every 120: Skuteč, náměstí → Uhersko, rail. st., 45 min: 12:05 14:05 16:05 18:05
- **651**, every 120: Uhersko, rail. st. → Skuteč, náměstí, 45 min: 13:13 15:13 17:13 19:13
- **651 + 652**, every 160: Skuteč, náměstí → Dašice, náměstí, 61 min: 14:15 16:55 19:35
- **651 + 652**, every 160: Dašice, náměstí → Skuteč, náměstí, 61 min: 13:05 15:45 18:25
- More than 15 minutes from a slot, or on another number's line: 14:05 Dašice, náměstí → Skuteč, náměstí; 18:02 Luže, bus st. → Skuteč, náměstí. Near a slot whose row ends elsewhere: 12:13 Skuteč, náměstí → Dašice, náměstí; 14:05 Skuteč, náměstí → Dašice, náměstí; 15:30 Dašice, náměstí → Uhersko, rail. st..

### 652 Dašice – Kostěnice – Pardubice,Hostovice

On the card of 651.

- Real trips 4: Dašice, náměstí → Pardubice, Hostovice 13:40 15:08; Pardubice, Hostovice → Dašice, náměstí 13:53 15:21.
- **651 + 652**, every 160: Dašice, náměstí → Pardubice, Hostovice, 13 min: 12:40 15:20 18:00
- **651 + 652**, every 160: Pardubice, Hostovice → Dašice, náměstí, 8 min: 12:55 15:35 18:15
- More than 15 minutes from a slot, or on another number's line: 13:40 Dašice, náměstí → Pardubice, Hostovice; 13:53 Pardubice, Hostovice → Dašice, náměstí.

### 703 Vysoké Mýto – Chroustovice – Hrochův Týnec – Chrudim

Hourly in reality from 12:36 to 17:36: two lines every 120, because Blížňovice (out only) and Dolní Bezděkov (both ways) do not fit one bus of 120 minutes. Poděčely and Mentour: one trip each way that overlap (14:24 – 15:26, 14:40 – 15:50); with the first at 13:30 one bus runs both. 12 Dec: 3 buses for eight trips.

- Real trips 12: Chrudim, bus st. → Vysoké Mýto, bus st. 12:36 13:36 14:40 15:36 16:36 17:36; Vysoké Mýto, bus st. → Chrudim, bus st. 12:27 13:27 14:24 16:35; Vysoké Mýto, bus st. → Hrochův Týnec, náměstí 14:50; Hrochův Týnec, náměstí → Chrudim, bus st. 16:05.
- **703**, every 120: Chrudim, bus st. → Vysoké Mýto, bus st., 56 min: 13:36 15:36 17:36 19:36
- **703**, every 120: Vysoké Mýto, bus st. → Chrudim, bus st., 59 min: 12:35 14:35 16:35 18:35
- **703 Blížňovice**, every 120: Chrudim, bus st. → Vysoké Mýto, bus st., 62 min: 12:36 14:36 16:36 18:36
- **703 Blížňovice**, every 120: Vysoké Mýto, bus st. → Chrudim, bus st., 53 min: 13:40 15:40 17:40 19:40
- **703 Poděčely**, every 480: Chrudim, bus st. → Vysoké Mýto, bus st., 70 min: 14:40
- **703 Poděčely**, every 480: Vysoké Mýto, bus st. → Chrudim, bus st., 62 min: 13:30
- All within 15 minutes of a slot.

## Checks

- Coverage: 594 stops served 13:00-19:00, 592 on a line here, 2 without. Counted over 12:00-20:00 with every call: 15 of 596 stops have fewer calls than really. Chrudim, Strojařů (one trip of 5), Kameničky and Chlumětín, Krejcar (one afternoon trip of 755) have none; Polička, bus station and Moravany count the arrival and the departure of one bus as two; the rest is a second stop or a second road in a place with enough buses (Řestoky prodejna, Trojovice hřiště, Svobodné Hamry odbočka, odbočka Martinice, Žďárec u Seče, Jetonice, Tylovo náměstí, Pokřikov odbočka) and Lány.
- `simplify_check.py`: LIMIT 0. STOPS: Kameničky and Chlumětín, Krejcar, given up for Chlumětín and paseky (755). SWITCH: the lines above.
- `village_check.py` over the four sheets: Kněžice only. 712 is typed as the loop it is, so a bus that passes Kněžice out and back counts once; really its two halves are two trips.
- `settle_check.py --min 1` over the four sheets: Lány to Chrudim 5 → 4 (the fifth is the 11:16 from Ronov, at Lány at 12:00) and Chotěnice, Morašice from / to Heřmanův Městec 9 → 8 (the 11:46 from Chrudim, there at 12:01); Lány, Morašice and Chotěnice to Třemošnice, Prachovice and Kostelec 1 → 0 (714 of 16:35: now 713 and a change at Heřmanův Městec); Žlebské Chvalovice from Heřmanův Městec 1 → 0 (19:00: change at Třemošnice); Uhersko from Dašice 1 → 0 (651 of 15:30: change at Chroustovice). Artefacts: Honbice and Libanice from Chrast (the second half of the loop of 783), Skuteč from Předhradí (the check reads Skuteč, Lešany, which 770 passes before Předhradí). Other pages: Perálec, Zderaz and Proseč from Pardubice and Chrudim at 12:03 (830), Luže and Bílý Kůň to Nové Hrady (923), Uhersko to Dašice (616).
- `oneway_check.py`: 33 stretches. All but Lány and Chotěnice (above) are pairs of stops joined by a second road or a stop passed by some trips only: Václavská-nemocnice – Presy or autoservis – hřebčín between Kalábrie and Slatiňany (23 real, 25 typed over both; autoservis – hřebčín 8 → 7 and hřebčín – střed 5 → 4 since 705 takes the hospital road), 755 with and without Dědová, 651 with and without Jenišovice, 754 + 750 and 750 between Trhová Kamenice and Petrkov, 604 / 714 between Prachovice, ZŠ and Starý Dvůr, 777 with and without Pokřikov.
- `thin_both.py`: 714 at Prachovice, ZŠ – hájovna (604 takes that road, 6 each way), 750 between Hlinsko, nádraží and pošta (its school-side starts; 754 Údavy, 702, 777, 778 and 832 run there).
- `double_check.py` and `spacing_check.py` over the four sheets: no pair with a line of this sheet. By hand: 750 and 754 Údavy at Trhová Kamenice (two roads), 832 and 778, 608 with 782 and 783 at Chrast, 782 with 651 and 703 at Chroustovice: the mean wait is shorter than really in every direction. Before the review 832 and 778 were moved apart at Kladno (they had left together five times), 714 off 604 between Heřmanův Městec and Rozhovice, 831 Miřetín off 831.
- `audit-step4.md`: Timed legs: 143; ok 80, EMPTY 59, MORE 0, FEWER 4; failing legs FIXABLE 52, IRREGULAR 11. EMPTY is an interval slot with no real bus within 3 minutes, or a typed trip of an every-480 line that brings the bus back (705, 730, MHD 2, 709); FEWER: rows whose other real trips run on a second line of the number (754 + 750 beside 750).
- `audit-path.txt`: 11 slots whose real trip takes another road than the row: 754 + 750 13:10 (by Veselý Kopec), 705 13:35 and 14:45 (by Lukavice, škola) and 15:34, 713 Stolany 16:47 (by Lány), 604 14:54 (by the works and Skoranov), 780 Nová Ves 15:08 (by Chacholice), 780 Slatiňany 12:38 and 16:28, 783 14:45 (the loop), 703 Poděčely 13:30 (nearest the 13:27 by Ostrov) and the like: other rows or lines serve those stops.
- `audit-branch.txt`: legs read at a midpoint; every trip that turns earlier or starts on a side road is named on its card.
- `audit-passing.txt`: 6 lines EACH WAY, 10 ONE WAY. It lists real trips more than 3 minutes from a slot, which an interval has by design; the counts above decide.
- Turns: at least 2 minutes; 1 where the real bus turns in 0 or 1: Na Větrníku, Trhová Kamenice (754), Šiškovice, Kovářov, Lukavička, Dřenice, Střemošice. Running times checked against the trips of 12:00–18:00: only 604 and 758 had a time from outside the afternoon pace that hid a tight turn (mended); 750 back is the 18:10 (77 minutes, 85 at the pace of 14:35 and 14:26) and still has 18 minutes at Pardubice; 606 has 64 to 66 driven, its 69 to 73 hold a wait at Heřmanův Městec. Full lines: 780 (120 of 120 minutes), 703 and 703 Blížňovice (119), 720 (111), 831 (105 of 120 for each of 2).

## Pairs across pages (not typed)

- 608 + 782 at Chrast (14:05 / 14:08, 16:11 / 16:15): 608 has 3 buses on its real minutes (Chrast in :05 and :07, out :50), 782 needs 1. The round Chrast – Uhersko (71 minutes) does not fit the 43 to 45 minutes the 608 stands at Chrast, so joined it is 4 as well, and 782 only every 120.
- 627 + 604 and 605 + 604 at Heřmanův Městec: 604 has 26 of 160 minutes to spare, a round of 627 takes 136 and one of 605 over 100: joined no bus fewer.

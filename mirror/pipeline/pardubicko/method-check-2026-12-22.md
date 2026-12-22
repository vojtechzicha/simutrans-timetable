# Method check, Pardubicko, 22 Dec 2026

Timetable: CIS JŘ export of 11 Dec 2026 on Tuesday 15 Dec 2026, 37 licences. Real trips are those that leave between 12:00 and 20:00. Written by `authoring/write_method_check.py`. The design of 12 Dec is in `_snapshots/pak-2026-12-22/pardubicko/`.

## Summary

| | 12 Dec | now |
|---|---|---|
| Simutrans lines | 43 | 47 |
| rows with a time | 164 | 107 |
| empty runs | 10 | 0 |
| typed values | 177 | 113 |
| lines every 480 | 23 | 15 |
| most rows on one line | 13 | 4 |
| buses | 57 | 60 |

- The 12 Dec counts hold 604 and 782 legs that are now Chrudimsko's; 650604, 620782 and 650652 are out of scope.json, and so is coach 000273 (Ostrava buses).
- The real afternoon trips of these lines need at least 49 buses at one moment, if every bus could change lines freely, turn at once and drive empty where it has to.
- One Simutrans line changes number (612 out, 615 back). Every number change of the 12 Dec design was counted apart first (Joins below).
- Minutes were chosen by road, both directions together: 200, 610 and 603 between Pardubice and Sezemice; 620, 621, 622 and 628 between Přelouč and Břehy; 610 and 615 between Holice and Horní Jelení; 650 and 603 between Holice and Býšť; 607 and 635 at Lázně Bohdaneč.

## Every line

Busiest stretch of the line served both ways: real and typed departures 12:00–20:00 each way, all Simutrans lines of the number.

| Line | Now | Stretch | Real | Typed | Buses 12 Dec → now |
|---|---|---|---|---|---|
| 600 | 600 every 60, 2 b. | Opatovice nad Labem, obecní úřad – Čeperka, odbočka | 7 / 8 | 8 / 8 | 2 → 2 |
| 601 | 601 every 60, 3 b. | Hradec Králové – Hradec Králové, Šimkova | 6 / 7 | 8 / 8 | 3 → 3 |
| 602 | 602 every 120, 1 b. | Srch, obecní úřad – Stéblová, odbočka | 5 / 4 | 4 / 4 | 1 → 1 |
| 617 | 617 every 480, 1 b. | Hradec Králové – Hradec Králové, Veterinární škola | 2 / 2 | 2 / 2 | 1 → 1 |
| 700 | 700 every 20, 3 b. | Chrudim, Medlešice – Mikulovice | 17 / 17 | 24 / 24 | 2 → 3 |
| 701 | 701 every 240, 1 b. | Chrudim, Medlešice – Mikulovice | 2 / 2 | 2 / 2 | 1 → 1 |
| 716 | 716 every 480, 1 b. | Chrudim, Medlešice – Mikulovice | 1 / 1 | 1 / 1 | 1 → 1 |
| 200 | 200 every 120, 2 b. | Rychnov nad Kněžnou, střed – Rychnov nad Kněžnou, rail. st. | 5 / 4 | 4 / 4 | 2 → 2 |
| 610 | 610 every 60, 2 b.; 610 Holice every 120, 1 b. | Pardubice, Dubina, centrum – Pardubice, Na Drážce | 9 / 11 | 12 / 12 | 4 → 3 |
| 603 | 603 every 120, 1 b.; 603 Bělečko every 120, 1 b.; 603 Bukovina every 480, 1 b. | Býšť, hostinec – Býšť, střed | 7 / 7 | 9 / 9 | 3 → 3 |
| 680 | 680 every 60, 1 b. | Sezemice, Počaply, Chalupy – Sezemice, zámostí | 5 / 5 | 8 / 8 | 0 → 1 |
| 650 | 650 every 120, 2 b.; 650 Bělečko every 120, 1 b. | Chvojenec, obecní úřad – Holice, bus st. | 7 / 6 | 8 / 8 | 3 → 3 |
| 609 | 609 every 60, 2 b. | Pardubice – Pardubice, Hlaváčova | 7 / 6 | 8 / 8 | 3 → 2 |
| 608 | 608 every 120, 3 b. | Pardubice – Pardubice, Hlaváčova | 6 / 5 | 8 / 8 | 4 → 3 |
| 611 | 611 every 480, 1 b. | Ostřetín, bytovky – Ostřetín, u Vosáhlů | 3 / 1 | 2 / 2 | 0 → 1 |
| 612 | 612 every 480, 1 b.; 612 Koudelka every 480, 1 b. | Holice, Na Trandě – Holice, Staroholická | 3 / 2 | 3 / 2 | 1 → 2 |
| 613 | 613 every 60, 1 b. | Holice, Kamenec – Poběžovice u Holic, závodiště | 5 / 5 | 8 / 8 | 1 → 1 |
| 614 | 614 every 480, 1 b. | Jaroslav, náves – Horní Jelení, náměstí | 3 / 2 | 1 / 1 | 1 → 1 |
| 615 | 615 every 120, 1 b. | Horní Jelení, Dolní Jelení, Rousínov – Újezd u Chocně, Prochody, rybník | 3 / 3 | 4 / 4 | 1 → 1 |
| 616 | 616 every 90, 1 b.; 616 Čeradice every 480, 1 b. | Dolní Roveň, obecní úřad – Dolní Roveň, škola | 4 / 4 | 6 / 6 | 2 → 2 |
| 607 | 607 every 60, 3 b. | Rohovládova Bělá, BUS terminál – Rohovládova Bělá, odbočka k Vlčí Habřině | 7 / 8 | 8 / 8 | 3 → 3 |
| 635 | 635 every 120, 1 b. | Kasalice – Pravy | 3 / 4 | 4 / 4 | 1 → 1 |
| 620 | 620 every 120, 1 b.; 620 Lohenice every 120, 1 b.; 620 Mělice every 480, 1 b. | Přelouč, bus st. – Přelouč, rail. st. | 6 / 7 | 8 / 8 | 3 → 3 |
| 628 | 628 every 80, 1 b. | Sopřeč, hřiště – Žáravice | 6 / 5 | 6 / 6 | 1 → 1 |
| 605 | 605 every 120, 1 b.; 605 Heřmanův Městec every 120, 1 b. | Choltice, náměstí – Choltice, škola | 7 / 7 | 8 / 8 | 3 → 2 |
| 627 | 627 every 160, 1 b. | Choltice, Cyklos – Svinčany | 5 / 5 | 6 / 6 | 1 → 1 |
| 621 | 621 Bílé Vchynice every 120, 1 b.; 621 Labské Chrčice every 120, 1 b. | Břehy, obecní úřad – Semín, Vyhnálov | 7 / 7 | 8 / 8 | 2 → 2 |
| 622 | 622 every 90, 1 b.; 622 Káranice every 480, 1 b. | Strašov, Na Rozkoši – Strašov, křižovatka | 5 / 5 | 6 / 5 | 2 → 2 |
| 623 | 623 every 120, 1 b.; 623 Staré Čívice every 480, 1 b. | Zdechovice – Zdechovice, Spytovice | 3 / 5 | 5 / 5 | 1 → 2 |
| 624 | 624 every 480, 1 b. | Brloh, Benešovice – Přelouč, bus st. | 1 / 1 | 1 / 1 | 0 → 1 |
| 625 | 625 every 120, 1 b.; 625 Semtěš every 480, 1 b.; 625 Lipoltice every 480, 1 b. | Přelouč, bus st. – Přelouč, rail. st. | 5 / 9 | 10 / 12 | 2 → 3 |
| MHD Přelouč | MHD Přelouč every 60, 1 b. | Přelouč, Račanská – Přelouč, rail. st. | 13 / 13 | 16 / 16 | 1 → 1 |
| 000174 | 000174 every 480, 1 b. | morning coach | – | – | 1 → 1 |

12 Dec buses of joint lines are counted at the line whose card they were on (603 + 680 at 603, 610 + 613 + 611 and 610 + 615 at 610, 625 + 624 at 625, 602 + 635 at 602, 609 + 611 at 609, 612 + 615 at 612, 604 + 605 at 605, 627 + 605 + 604 at 627, 608 + 782 at 608).

## Line by line

### 600

- 600: Pardubice → Hradec Králové, 47 min, every 60: 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35
- 600: Hradec Králové → Pardubice, 46 min, every 60: 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40
- Real (15): Pardubice → Hradec Králové 12:35 13:35 14:05 14:35 15:35 16:50 17:35 18:35; Hradec Králové → Pardubice 14:10 14:42 15:10 15:40 16:40 17:40 19:45.
- More than 15 minutes from every slot, or on no row (3): 14:05 Pardubice → Hradec Králové; 14:10 Hradec Králové → Pardubice; 15:10 Hradec Králové → Pardubice.
- Unchanged: a plain hourly line at the real minutes. The three peak extras (14:05 out, 14:10 and 15:10 back) are off; eight are typed each way against eight and seven.

### 601

- 601: Pardubice → Hradec Králové, 65 min, every 60: 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35
- 601: Hradec Králové → Pardubice, 66 min, every 60: 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45
- Real (13): Hradec Králové → Pardubice 12:30 13:25 14:45 15:45 16:35 18:35; Pardubice → Hradec Králové 12:35 13:35 14:32 15:35 16:40 17:30 18:37.
- More than 15 minutes from every slot, or on no row (1): 13:25 Hradec Králové → Pardubice.
- Hourly as before, now on the road of the 16:40 (through Staré Hradiště, hostinec and Kunětice) and back as the 14:45, so Kunětice has its bus back. Three buses: 65 + 66 minutes. It leaves Pardubice in the same minute as 600, as the real buses do (12:35, 13:35, 14:32 / 14:35, 15:35); the two only share four stops.

### 602

- 602: Pardubice → Dobřenice, bytovky, 46 min, every 120: 13:20 15:20 17:20 19:20
- 602: Dobřenice, bytovky → Pardubice, 49 min, every 120: 12:29 14:29 16:29 18:29
- Real (8): Dobřenice, bytovky → Pardubice 12:33 14:35; Pardubice → Dobřenice, bytovky 13:40; Pardubice → Syrovátka, rail. st. Dobřenice 15:16 17:10; Syrovátka, rail. st. Dobřenice → Pardubice 17:00; Pardubice → Stéblová, obecní úřad 18:45; Stéblová, obecní úřad → Pardubice 19:05.
- More than 15 minutes from every slot, or on no row (3): 13:40 Pardubice → Dobřenice, bytovky; 17:00 Syrovátka, rail. st. Dobřenice → Pardubice; 18:45 Pardubice → Stéblová, obecní úřad.
- Four each way: every 120. Out by Staré Hradiště, hostinec, the road of the 11:45 and of four of the five real trips; Ohrazenice has city lines 13, 17 and 30. The real sequence 602 + 635 in one line had ten rows; joined every 120 it needs two buses, as many as apart.

### 617

- 617: Hradec Králové → Čeperka, obecní úřad, 30 min, every 480: 13:25 15:10
- 617: Čeperka, obecní úřad → Hradec Králové, 30 min, every 480: 14:00 15:46
- Real (4): Hradec Králové → Čeperka, obecní úřad 13:25; Čeperka, obecní úřad → Hradec Králové 14:00; Hradec Králové → Opatovice nad Labem, obecní úřad 15:10; Opatovice nad Labem, obecní úřad → Hradec Králové 15:52.
- More than 15 minutes from every slot, or on no row (0): none.
- Two each way: exact. The 15:10 is taken on to Čeperka in the 17 minutes it stands at Opatovice, so that two rows are enough.

### 700

- 700: Pardubice → Chrudim, bus st., 27 min, every 20: 12:10 12:30 12:50 13:10 13:30 13:50 14:10 14:30 14:50 15:10 15:30 15:50 16:10 16:30 16:50 17:10 17:30 17:50 18:10 18:30 18:50 19:10 19:30 19:50
- 700: Chrudim, bus st. → Pardubice, 25 min, every 20: 12:00 12:20 12:40 13:00 13:20 13:40 14:00 14:20 14:40 15:00 15:20 15:40 16:00 16:20 16:40 17:00 17:20 17:40 18:00 18:20 18:40 19:00 19:20 19:40
- Real (34): Chrudim, bus st. → Pardubice 12:05 13:35 13:50 14:02 14:14 14:33 14:38 14:50 15:05 15:35 16:05 16:20 16:40 17:05 17:35 18:05 18:30; Pardubice → Chrudim, bus st. 12:32 13:00 13:15 13:30 13:45 14:00 14:45 15:10 15:30 15:50 16:10 16:35 17:05 17:38 18:02 18:32 19:37.
- More than 15 minutes from every slot, or on no row (0): none.
- Seventeen each way: every 30 gives 16, so every 20. Pardubice :10 / :30 / :50 are the real minutes of 15:10 to 16:10; Chrudim :00 / :20 / :40 closes the round with three buses. 716 and 701 on the same road are typed apart.

### 701

- 701: Chrudim, bus st. → Pardubice, zdravotnická škola, 23 min, every 240: 13:18 17:18
- 701: Pardubice, zdravotnická škola → Chrudim, bus st., 27 min, every 240: 14:16 18:16
- Real (4): Chrudim, bus st. → Pardubice, zdravotnická škola 13:18 17:18; Pardubice, zdravotnická škola → Chrudim, bus st. 14:16 18:16.
- More than 15 minutes from every slot, or on no row (0): none.
- Unchanged.

### 716

- 716: Chrudim, bus st. → Rybitví, Uma, 35 min, every 480: 13:05
- 716: Rybitví, Uma → Chrudim, bus st., 39 min, every 480: 14:16
- Real (2): Chrudim, bus st. → Rybitví, Uma 13:05; Rybitví, Uma → Chrudim, bus st. 14:16.
- More than 15 minutes from every slot, or on no row (0): none.
- Unchanged: exact, one round trip in the afternoon.

### 200

- 200: Pardubice → Rychnov nad Kněžnou, nemocnice, 107 min, every 120: 12:07 14:07 16:07 18:07
- 200: Rychnov nad Kněžnou, nemocnice → Pardubice, 113 min, every 120: 12:02 14:02 16:02 18:02
- Real (9): Rychnov nad Kněžnou, nemocnice → Pardubice 12:02 14:02 16:02 18:09; Pardubice → Rychnov nad Kněžnou, nemocnice 12:05 14:07 16:10; Rychnov nad Kněžnou, nemocnice → Borohrádek, bus st. 17:02; Pardubice → Rychnov nad Kněžnou, střed 18:07.
- More than 15 minutes from every slot, or on no row (1): 17:02 Rychnov nad Kněžnou, nemocnice → Borohrádek, bus st..
- Every 120 with two buses as before; Pardubice moved from :10 to :07, the middle of the real 12:05, 14:07, 16:10 and 18:07.

### 610

- 610: Pardubice → Horní Jelení, náměstí, 56 min, every 60: 12:32 13:32 14:32 15:32 16:32 17:32 18:32 19:32
- 610: Horní Jelení, náměstí → Pardubice, 56 min, every 60: 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30
- 610 Holice: Pardubice → Holice, bus st., 43 min, every 120: 13:02 15:02 17:02 19:02
- 610 Holice: Holice, bus st. → Pardubice, 39 min, every 120: 12:17 14:17 16:17 18:17
- Real (20): Holice, bus st. → Pardubice 12:17 13:47 14:17 15:49 16:20 16:50; Horní Jelení, náměstí → Pardubice 12:30 14:30 18:04; Pardubice → Holice, bus st. 12:32 13:32 14:32 17:07; Pardubice → Horní Jelení, náměstí 13:02 15:02 15:32 16:32 17:37 18:37 19:40.
- More than 15 minutes from every slot, or on no row (1): 18:04 Horní Jelení, náměstí → Pardubice.
- The real buses leave Pardubice at :32 every hour and at :02 in odd hours, and Holice at :47 every hour and at :17 in even hours: 610 and 610 Holice are these two patterns, with their roads (Časy out / Choteč back and the reverse). 610 goes to Horní Jelení, where seven of the eleven end. 200 fills the :07 of even hours. The number changes to 611, 613 and 615 at Holice and Horní Jelení are apart: the 610 buses have 8 minutes of rest in two hours.

### 603

- 603: Pardubice → Vysoké Chvojno, Soběslavova, 55 min, every 120: 13:20 15:20 17:20 19:20
- 603: Vysoké Chvojno, Soběslavova → Pardubice, 50 min, every 120: 12:25 14:25 16:25 18:25
- 603 Bělečko: Pardubice → Býšť, Bělečko, 41 min, every 120: 12:20 14:20 16:20 18:20
- 603 Bělečko: Býšť, Bělečko → Pardubice, 44 min, every 120: 13:27 15:27 17:27 19:27
- 603 Bukovina: Sezemice, zámostí → Bukovina nad Labem, 15 min, every 480: 13:10
- 603 Bukovina: Bukovina nad Labem → Sezemice, pošta, 12 min, every 480: 13:27
- 603 Bukovina: Sezemice, Havlíčkova → Býšť, škola, 28 min, every 480: 13:40
- 603 Bukovina: Býšť, škola → Sezemice, Havlíčkova, 25 min, every 480: 14:11
- Real (21): Vysoké Chvojno, Soběslavova → Sezemice, pošta 12:10; Pardubice → Býšť, škola 12:22; Sezemice, zámostí → Bukovina nad Labem 13:10; Býšť, škola → Sezemice, pošta 13:12; Bukovina nad Labem → Sezemice, pošta 13:27; Sezemice, Havlíčkova → Býšť, škola 13:40; Pardubice → Vysoké Chvojno, Soběslavova 13:47; Sezemice, pošta → Pardubice 14:10 16:03; Býšť, škola → Sezemice, Havlíčkova 14:11; Pardubice → Býšť, Bělečko 14:50 16:18; Vysoké Chvojno, Soběslavova → Sezemice, Havlíčkova 14:55; Sezemice, zámostí → Pardubice 15:07 18:05; Pardubice → Holice, bus st. 15:20 17:22; Býšť, Bělečko → Pardubice 15:48; Býšť, Bělečko → Sezemice, pošta 17:08; Pardubice → Býšť, hostinec 18:22; Býšť, hostinec → Sezemice, pošta 18:55.
- More than 15 minutes from every slot, or on no row (8): 13:12 Býšť, škola → Sezemice, pošta; 13:47 Pardubice → Vysoké Chvojno, Soběslavova; 14:10 Sezemice, pošta → Pardubice; 14:50 Pardubice → Býšť, Bělečko; 14:55 Vysoké Chvojno, Soběslavova → Sezemice, Havlíčkova; 15:48 Býšť, Bělečko → Pardubice; 17:08 Býšť, Bělečko → Sezemice, pošta; 18:55 Býšť, hostinec → Sezemice, pošta.
- Seven real buses out on six different roads: two lines every 120, one bus each, hourly together. 603 (odd hours) goes out by Lukovna, as the 15:20 and the 17:22, and from Rokytno by Borek, as the 13:47; 603 Bělečko (even hours) by Severní and Choteč, odbočka, as the 14:50, 16:18 and 18:22. 610 Holice takes Severní in odd hours, so pošta and Severní have a bus every hour. The school pairs Sezemice – Bukovina and Sezemice – Býšť, škola are exact: four rows, one bus.

### 680

- 680: Sezemice, pošta → Sezemice, pošta, 26 min, every 60: 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40
- Real (5): Sezemice, pošta → Sezemice, zámostí 12:50 17:42; Sezemice, pošta → Sezemice, pošta 13:40 15:35; Sezemice, Havlíčkova → Sezemice, zámostí 14:40.
- More than 15 minutes from every slot, or on no row (0): none.
- Five real loops at 12:50, 13:40, 14:40, 15:35 and 17:42: hourly to within ten minutes, so every 60 and not every 90; one bus either way. By škola as three of the five. It was strung with 603 in three lines of 10 rows.

### 650

- 650: Dašice, náměstí → Hradec Králové, 73 min, every 120: 13:28 15:28 17:28 19:28
- 650: Hradec Králové → Dašice, náměstí, 65 min, every 120: 12:21 14:21 16:21 18:21
- 650 Bělečko: Holice, bus st. → Hradec Králové, 65 min, every 120: 12:37 14:37 16:37 18:37
- 650 Bělečko: Hradec Králové → Holice, bus st., 48 min, every 120: 13:44 15:44 17:44 19:44
- Real (14): Hradec Králové → Dašice, náměstí 12:25 18:25; Holice, bus st. → Hradec Králové 12:45 14:45 15:45 18:35; Holice, bus st. → Býšť, Koliba, vysílač 13:45; Hradec Králové → Holice, bus st. 14:25 15:35 16:25; Býšť, Koliba, vysílač → Holice, bus st. 14:25; Holice, bus st. → Dašice, náměstí 15:30; Holice, bus st. → Býšť, hostinec 16:35; Býšť, hostinec → Holice, bus st. 17:00.
- More than 15 minutes from every slot, or on no row (2): 14:25 Býšť, Koliba, vysílač → Holice, bus st.; 15:30 Holice, bus st. → Dašice, náměstí.
- Six out and five to seven back at Vysoké Chvojno: two lines every 120. The straight one runs from Dašice, because three real buses go from Holice to Dašice, two of them from Hradec Králové; towards Dašice it goes by Prachovice as the 15:30, the only bus of that stop in that direction. The other one goes out by Bělečko as the 12:45, 13:45 and 18:35. Three buses as before.

### 609

- 609: Pardubice → Horní Jelení, náměstí, 59 min, every 60: 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35
- 609: Horní Jelení, náměstí → Pardubice, 56 min, every 60: 12:36 13:36 14:36 15:36 16:36 17:36 18:36 19:36
- Real (14): Pardubice → Jaroslav, náves 12:35 13:35 18:37; Horní Jelení, náměstí → Pardubice 12:40 14:38 16:32 18:32; Dašice, náměstí → Pardubice 13:40 16:27; Pardubice → Horní Jelení, náměstí 14:40 16:35; Pardubice → Ostřetín, Vysoká u Holic, motorest 15:35; Jaroslav, náves → Pardubice 19:35; Pardubice → Dašice, náměstí 19:37.
- More than 15 minutes from every slot, or on no row (2): 13:40 Dašice, náměstí → Pardubice; 16:27 Dašice, náměstí → Pardubice.
- Seven each way at Dašice: every 60 with two buses, all to Horní Jelení (59 + 56 minutes). Out by Prachovice as the 13:35 and the 15:35, back by Horní Roveň, škola as the 12:40 and the 14:38. The 609 buses that go on as 611 to Holice are apart; the 12 Dec line 609 + 611 with its empty return is gone.

### 608

- 608: Pardubice → Chrast, náměstí, 57 min, every 120: 12:10 14:10 16:10 18:10
- 608: Chrast, náměstí → Pardubice, 61 min, every 120: 13:50 15:50 17:50 19:50
- 608: Pardubice → Chrast, náměstí, 55 min, every 120: 13:10 15:10 17:10 19:10
- 608: Chrast, náměstí → Pardubice, 58 min, every 120: 12:50 14:50 16:50 18:50
- Real (11): Pardubice → Hrochův Týnec, náměstí 12:10; Chrast, náměstí → Pardubice 12:50 13:50 14:50 16:52 19:10; Pardubice → Chrast, náměstí 13:10 14:10 15:10 16:10 18:10.
- More than 15 minutes from every slot, or on no row (1): 19:10 Chrast, náměstí → Pardubice.
- Six out, five back on two roads: every 120 on each, hourly together, at the real :10 and :50. As one line of four rows (out by one road, back by the other) it takes three buses; two lines there and back would need four at these minutes, or two with every trip 8 to 10 minutes off. Really three buses are out at once. The number change to 782 at Chrast saves nothing.

### 611

- 611: Holice, bus st. → Vysoké Mýto, bus st., 27 min, every 480: 13:45 15:16
- 611: Vysoké Mýto, bus st. → Holice, bus st., 28 min, every 480: 14:14 15:46
- Real (4): Jaroslav, náves → Holice, bus st. 14:29; Holice, bus st. → Vysoké Mýto, bus st. 15:16; Vysoké Mýto, bus st. → Holice, bus st. 15:46; Ostřetín, Vysoká u Holic, motorest → Holice, bus st. 16:25.
- More than 15 minutes from every slot, or on no row (1): 16:25 Ostřetín, Vysoká u Holic, motorest → Holice, bus st..
- One out, three towards Holice. Exact; the 14:29 from Jaroslav is typed from Vysoké Mýto, and the 13:45 brings the bus. The 16:25 from Ostřetín, motorest is a 609 bus on its way to Holice.

### 612

- 612: Holice, bus st. → Horní Jelení, náměstí, 69 min, every 480: 13:46
- 612: Horní Jelení, náměstí → Holice, bus st., 15 min, every 480: 15:00
- 612: Holice, bus st. → Borohrádek, rail. st., 25 min, every 480: 15:46
- 612: Borohrádek, rail. st. → Holice, bus st., 21 min, every 480: 16:22
- 612 Koudelka: Holice, bus st. → Holice, Koudelka, 11 min, every 480: 12:16
- 612 Koudelka: Holice, Koudelka → Holice, bus st., 10 min, every 480: 12:33
- Real (5): Holice, bus st. → Holice, Koudelka 12:16; Holice, Koudelka → Holice, bus st. 12:33; Holice, bus st. → Horní Jelení, náměstí 13:46; Holice, bus st. → Borohrádek, rail. st. 15:46; Borohrádek, rail. st. → Holice, bus st. 16:22.
- More than 15 minutes from every slot, or on no row (0): none.
- The real afternoon of one bus in four rows: Holice – Horní Jelení, back as 615 at 15:00, Holice – Borohrádek and back. The 12:16 / 12:33 to Koudelka is a line of its own with one bus: with it the first line would have six rows.

### 613

- 613: Holice, bus st. → Poběžovice u Holic, točna, 11 min, every 60: 12:18 13:18 14:18 15:18 16:18 17:18 18:18 19:18
- 613: Poběžovice u Holic, točna → Holice, bus st., 9 min, every 60: 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35
- Real (10): Holice, bus st. → Poběžovice u Holic, točna 13:15 14:18 15:22 16:20 17:18; Poběžovice u Holic, točna → Holice, bus st. 13:30 14:35 15:33 16:35 17:35.
- More than 15 minutes from every slot, or on no row (0): none.
- Five each way at 13:15, 14:18, 15:22, 16:20 and 17:18: hourly to within 5 minutes, so every 60 and not every 90; one bus either way.

### 614

- 614: Horní Jelení, náměstí → Radhošť, Sedlíšťka, 24 min, every 480: 14:02
- 614: Radhošť, Sedlíšťka → Horní Jelení, náměstí, 11 min, every 480: 14:26
- Real (5): Jaroslav, náves → Horní Jelení, náměstí 13:57 16:06; Horní Jelení, náměstí → Radhošť, Sedlíšťka 14:02; Radhošť, Sedlíšťka → Horní Jelení, náměstí 14:26; Horní Jelení, náměstí → Jaroslav, náves 15:58.
- More than 15 minutes from every slot, or on no row (3): 13:57 Jaroslav, náves → Horní Jelení, náměstí; 15:58 Horní Jelení, náměstí → Jaroslav, náves; 16:06 Jaroslav, náves → Horní Jelení, náměstí.
- Exact: Radhošť has no other line in the whole export. The short trips by Jaroslav count with 609 (2 + 2 out, 3 + 4 back, typed eight each way). Two versions of the timetable are valid on the day; both have this round trip. In one of them the short trips differ, and on Tuesdays a bus also runs from Horní Jelení to Radhošť (16:09) and back.

### 615

- 615: Holice, bus st. → Choceň, rail. st., 43 min, every 120: 12:45 14:45 16:45 18:45
- 615: Choceň, rail. st. → Holice, bus st., 43 min, every 120: 13:35 15:35 17:35 19:35
- Real (9): Holice, bus st. → Choceň, rail. st. 12:50 14:45; Choceň, rail. st. → Holice, bus st. 13:45 15:35; Horní Jelení, náměstí → Holice, bus st. 15:00 17:34 19:35; Horní Jelení, náměstí → Choceň, rail. st. 16:31; Choceň, rail. st. → Horní Jelení, náměstí 17:30.
- More than 15 minutes from every slot, or on no row (4): 15:00 Horní Jelení, náměstí → Holice, bus st.; 16:31 Horní Jelení, náměstí → Choceň, rail. st.; 17:34 Horní Jelení, náměstí → Holice, bus st.; 19:35 Horní Jelení, náměstí → Holice, bus st..
- Unchanged. Three each way beyond Horní Jelení, four typed. Between Holice and Horní Jelení 610 and 615 together have twelve each way against nine and eight.

### 616

- 616: Holice, bus st. → Trusnov, 30 min, every 90: 13:20 14:50 16:20 17:50 19:20
- 616: Trusnov → Holice, bus st., 22 min, every 90: 12:22 13:52 15:22 16:52 18:22 19:52
- 616 Čeradice: Holice, bus st. → Moravany, Čeradice, 40 min, every 480: 12:20
- 616 Čeradice: Moravany, Čeradice → Holice, bus st., 26 min, every 480: 13:03
- Real (9): Holice, bus st. → Moravany, Čeradice 12:20; Moravany, Čeradice → Holice, bus st. 13:03; Uhersko, rail. st. → Holice, bus st. 13:18; Holice, bus st. → Trusnov 13:20 14:50; Trusnov → Holice, bus st. 13:50 15:23; Holice, bus st. → Uhersko 16:20; Uhersko → Dašice, náměstí 16:41.
- More than 15 minutes from every slot, or on no row (1): 16:41 Uhersko → Dašice, náměstí.
- Unchanged rows; the way back now takes the road of the 13:50 with all stops of Dolní Roveň. Four each way at Uhersko, five or six typed. Čeradice keeps its noon trip.

### 607

- 607: Pardubice → Chlumec nad Cidlinou, rail. st., 66 min, every 60: 12:10 13:10 14:10 15:10 16:10 17:10 18:10 19:10
- 607: Chlumec nad Cidlinou, rail. st. → Pardubice, 65 min, every 60: 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45
- Real (15): Pardubice → Chlumec nad Cidlinou, rail. st. 12:08 14:10 15:10 16:13 17:13 19:20; Rohovládova Bělá, BUS terminál → Lázně Bohdaneč, bus st. 12:14; Chlumec nad Cidlinou, rail. st. → Pardubice 12:45 14:45 15:45 17:45; Pardubice → Vápno 13:13; Vápno → Pardubice 14:07; Chlumec nad Cidlinou, rail. st. → Rohovládova Bělá, BUS terminál 16:45; Chlumec nad Cidlinou, rail. st. → Lázně Bohdaneč, bus st. 18:40.
- More than 15 minutes from every slot, or on no row (0): none.
- Unchanged: hourly at the real minutes, three buses.

### 635

- 635: Lázně Bohdaneč, bus st. → Syrovátka, rail. st. Dobřenice, 36 min, every 120: 12:40 14:40 16:40 18:40
- 635: Syrovátka, rail. st. Dobřenice → Lázně Bohdaneč, bus st., 36 min, every 120: 12:02 14:02 16:02 18:02
- Real (7): Lázně Bohdaneč, bus st. → Dobřenice, škola 12:40; Dobřenice, škola → Lázně Bohdaneč, bus st. 13:16; Lázně Bohdaneč, bus st. → Syrovátka, rail. st. Dobřenice 14:36; Syrovátka, rail. st. Dobřenice → Rohovládova Bělá, BUS terminál 15:12 15:57 18:00; Rohovládova Bělá, BUS terminál → Syrovátka, rail. st. Dobřenice 16:48.
- More than 15 minutes from every slot, or on no row (3): 13:16 Dobřenice, škola → Lázně Bohdaneč, bus st.; 15:12 Syrovátka, rail. st. Dobřenice → Rohovládova Bělá, BUS terminál; 16:48 Rohovládova Bělá, BUS terminál → Syrovátka, rail. st. Dobřenice.
- Three and four trips between Rohovládova Bělá and Syrovátka, two and one beyond: every 120 with one bus.

### 620

- 620: Přelouč, bus st. → Hradec Králové, 61 min, every 120: 12:40 14:40 16:40 18:40
- 620: Hradec Králové → Přelouč, bus st., 54 min, every 120: 13:43 15:43 17:43 19:43
- 620 Lohenice: Přelouč, bus st. → Hradec Králové, 56 min, every 120: 13:40 15:40 17:40 19:40
- 620 Lohenice: Hradec Králové → Přelouč, bus st., 60 min, every 120: 12:38 14:38 16:38 18:38
- 620 Mělice: Přelouč, bus st. → Přelouč, Mělice, 7 min, every 480: 12:50 14:14
- 620 Mělice: Přelouč, Mělice → Přelouč, rail. st., 8 min, every 480: 12:58 14:21
- Real (14): Hradec Králové → Přelouč, Jaselská 12:35; Přelouč, bus st. → Hradec Králové 12:40 15:25 16:40 18:30; Přelouč, Jaselská → Lázně Bohdaneč, bus st. 13:38; Přelouč, Jaselská → Přelouč, Mělice 14:10; Přelouč, Mělice → Přelouč, rail. st. 14:21; Lázně Bohdaneč, bus st. → Přelouč, bus st. 14:23; Přelouč, Jaselská → Hradec Králové 14:33; Hradec Králové → Přelouč, bus st. 14:40 15:45 16:40; Hradec Králové → Přelouč, rail. st. 18:45.
- More than 15 minutes from every slot, or on no row (0): none.
- Five each way and one more to Lázně Bohdaneč: two lines every 120, hourly together at the real :40. Out by Přelovice and by Mělice by turns; back all by Břehy, one of them by Přelovice. One bus each only because the rounds are 119 and 120 minutes long. The way back from Mělice exists only as short trips (620 and the town line): exact, one bus.

### 628

- 628: Přelouč, bus st. → Rohovládova Bělá, BUS terminál, 23 min, every 80: 13:10 14:30 15:50 17:10 18:30 19:50
- 628: Rohovládova Bělá, BUS terminál → Přelouč, bus st., 29 min, every 80: 12:39 13:59 15:19 16:39 17:59 19:19
- Real (11): Přelouč, bus st. → Rohovládova Bělá, BUS terminál 12:20 15:20; Rohovládova Bělá, BUS terminál → Přelouč, Jaselská 13:06; Přelouč, rail. st. → Rohovládova Bělá, BUS terminál 14:30 17:22 19:30; Rohovládova Bělá, BUS terminál → Přelouč, bus st. 14:56; Rohovládova Bělá, BUS terminál → Sopřeč, socha svatého Václava 15:48 18:05; Sopřeč, socha svatého Václava → Rohovládova Bělá, BUS terminál 16:07; Rohovládova Bělá, BUS terminál → Přelouč, rail. st. 16:48.
- More than 15 minutes from every slot, or on no row (6): 12:20 Přelouč, bus st. → Rohovládova Bělá, BUS terminál; 13:06 Rohovládova Bělá, BUS terminál → Přelouč, Jaselská; 14:56 Rohovládova Bělá, BUS terminál → Přelouč, bus st.; 15:20 Přelouč, bus st. → Rohovládova Bělá, BUS terminál; 15:48 Rohovládova Bělá, BUS terminál → Sopřeč, socha svatého Václava; 19:30 Přelouč, rail. st. → Rohovládova Bělá, BUS terminál.
- Five out, five back, six at Sopřeč towards Rohovládova Bělá: every 80 with one bus, by the road of four of the five real trips. Strašov then has 622 alone, five each way against six and five; the sixth is the 19:30 of 628.

### 605

- 605: Pardubice → Sovolusky, 66 min, every 120: 12:37 14:37 16:37 18:37
- 605: Sovolusky → Pardubice, 35 min, every 120: 13:47 15:47 17:47 19:47
- 605 Heřmanův Městec: Pardubice → Heřmanův Městec, náměstí, 57 min, every 120: 13:40 15:40 17:40 19:40
- 605 Heřmanův Městec: Heřmanův Městec, náměstí → Pardubice, 55 min, every 120: 12:40 14:40 16:40 18:40
- Real (16): Choltice, náměstí → Heřmanův Městec, nádraží 12:20; Heřmanův Městec, náměstí → Pardubice 12:50; Pardubice → Sovolusky 13:05 14:37 17:15; Choltice, náměstí → Svojšice 13:51; Svojšice → Choltice, náměstí 14:00; Sovolusky → Pardubice 14:03 16:38; Heřmanův Městec, nádraží → Pardubice 14:32; Pardubice → Heřmanův Městec, náměstí 15:40; Sovolusky → Choltice, náměstí 15:47; Choltice, náměstí → Sovolusky 16:16; Heřmanův Městec, nádraží → Choltice, náměstí 16:35; Pardubice → Choltice, náměstí 19:09; Choltice, náměstí → Pardubice 19:45.
- More than 15 minutes from every slot, or on no row (8): 13:05 Pardubice → Sovolusky; 13:51 Choltice, náměstí → Svojšice; 14:00 Svojšice → Choltice, náměstí; 14:03 Sovolusky → Pardubice; 16:16 Choltice, náměstí → Sovolusky; 16:38 Sovolusky → Pardubice; 17:15 Pardubice → Sovolusky; 19:09 Pardubice → Choltice, náměstí.
- Five each way at Pardubice: two lines every 120, one to each end. Out as the 14:37 (Svojšice, Turkovice) and the 15:40, back as the 16:38 and the 12:50 (Jeníkovice). 604 is no longer here; 604 and 605 in one line would not save a bus.

### 627

- 627: Přelouč, bus st. → Heřmanův Městec, náměstí, 34 min, every 160: 14:26 17:06 19:46
- 627: Heřmanův Městec, náměstí → Přelouč, bus st., 33 min, every 160: 12:34 15:14 17:54
- 627: Přelouč, bus st. → Heřmanův Městec, náměstí, 30 min, every 160: 13:21 16:01 18:41
- 627: Heřmanův Městec, náměstí → Přelouč, bus st., 31 min, every 160: 13:53 16:33 19:13
- Real (12): Heřmanův Městec, náměstí → Choltice, náměstí 12:02; Přelouč, bus st. → Heřmanův Městec, náměstí 12:28 14:26 16:01; Heřmanův Městec, náměstí → Přelouč, bus st. 13:00 15:14 17:02; Přelouč, bus st. → Choltice, náměstí 13:35; Choltice, náměstí → Přelouč, bus st. 14:07; Přelouč, bus st. → Heřmanův Městec, nádraží 17:30 19:30; Heřmanův Městec, nádraží → Přelouč, bus st. 19:02.
- More than 15 minutes from every slot, or on no row (6): 12:02 Heřmanův Městec, náměstí → Choltice, náměstí; 12:28 Přelouč, bus st. → Heřmanův Městec, náměstí; 13:00 Heřmanův Městec, náměstí → Přelouč, bus st.; 17:02 Heřmanův Městec, náměstí → Přelouč, bus st.; 17:30 Přelouč, bus st. → Heřmanův Městec, nádraží; 19:30 Přelouč, bus st. → Heřmanův Městec, nádraží.
- Six out, five or six back on two roads: one bus every 160 through both roads both ways, four rows with one value each. Two two-row lines would need a second bus.

### 621

- 621 Bílé Vchynice: Přelouč, bus st. → Kladruby nad Labem, Bílé Vchynice, točna, 35 min, every 120: 12:25 14:25 16:25 18:25
- 621 Bílé Vchynice: Kladruby nad Labem, Bílé Vchynice, točna → Přelouč, bus st., 38 min, every 120: 13:07 15:07 17:07 19:07
- 621 Labské Chrčice: Přelouč, bus st. → Labské Chrčice, 35 min, every 120: 13:25 15:25 17:25 19:25
- 621 Labské Chrčice: Labské Chrčice → Přelouč, bus st., 34 min, every 120: 12:12 14:12 16:12 18:12
- Real (19): Přelouč, bus st. → Řečany nad Labem, křižovatka 12:16; Labské Chrčice → Řečany nad Labem, křižovatka 12:25; Řečany nad Labem, křižovatka → Kladruby nad Labem, Bílé Vchynice, točna 12:40; Kladruby nad Labem, Bílé Vchynice, točna → Přelouč, Jaselská 13:07; Řečany nad Labem, křižovatka → Selmice 13:40; Selmice → Řečany nad Labem, křižovatka 14:10; Přelouč, Jaselská → Kladruby nad Labem, Bílé Vchynice, točna 14:25; Řečany nad Labem, křižovatka → Labské Chrčice 14:40; Labské Chrčice → Přelouč, rail. st. 14:54 17:54; Kladruby nad Labem, Bílé Vchynice, točna → Přelouč, bus st. 15:07 17:00; Přelouč, rail. st. → Labské Chrčice 15:21 17:25 19:40; Labské Chrčice → Přelouč, bus st. 16:12; Přelouč, rail. st. → Kladruby nad Labem, Bílé Vchynice, točna 16:25; Přelouč, rail. st. → Hlavečník 18:25; Hlavečník → Přelouč, rail. st. 19:15.
- More than 15 minutes from every slot, or on no row (3): 14:40 Řečany nad Labem, křižovatka → Labské Chrčice; 14:54 Labské Chrčice → Přelouč, rail. st.; 17:54 Labské Chrčice → Přelouč, rail. st..
- Seven each way, by turns to two ends: as before every 120 each. Now by the railway station both ways, 2 minutes later than the real :25. Back from Labské Chrčice by Řečany, for the trips Labské Chrčice – Řečany and Selmice – Řečany.

### 622

- 622: Přelouč, bus st. → Chlumec nad Cidlinou, rail. st., 41 min, every 90: 12:45 14:15 15:45 17:15 18:45
- 622: Chlumec nad Cidlinou, rail. st. → Přelouč, bus st., 44 min, every 90: 13:29 14:59 16:29 17:59 19:29
- 622 Káranice: Chlumec nad Cidlinou, rail. st. → Káranice, rail. st., 19 min, every 480: 15:37
- 622 Káranice: Káranice, rail. st. → Chlumec nad Cidlinou, rail. st., 21 min, every 480: 16:04
- Real (12): Přelouč, bus st. → Chlumec nad Cidlinou, rail. st. 12:40 14:46; Chlumec nad Cidlinou, rail. st. → Přelouč, Jaselská 12:40 13:40; Přelouč, Jaselská → Chlumec nad Cidlinou, rail. st. 13:40; Chlumec nad Cidlinou, rail. st. → Přelouč, bus st. 14:40; Chlumec nad Cidlinou, rail. st. → Káranice, rail. st. 15:37; Přelouč, bus st. → Újezd u Přelouče 15:46 17:42; Káranice, rail. st. → Chlumec nad Cidlinou, rail. st. 16:04; Újezd u Přelouče → Strašov, křižovatka 16:11; Chlumec nad Cidlinou, rail. st. → Přelouč, rail. st. 16:40.
- More than 15 minutes from every slot, or on no row (6): 12:40 Chlumec nad Cidlinou, rail. st. → Přelouč, Jaselská; 13:40 Přelouč, Jaselská → Chlumec nad Cidlinou, rail. st.; 14:40 Chlumec nad Cidlinou, rail. st. → Přelouč, bus st.; 14:46 Přelouč, bus st. → Chlumec nad Cidlinou, rail. st.; 16:11 Újezd u Přelouče → Strašov, křižovatka; 17:42 Přelouč, bus st. → Újezd u Přelouče.
- Five each way: every 90 with one bus (41 + 44 minutes) instead of two buses every 60. Káranice: the real round trip, exact.

### 623

- 623: Přelouč, rail. st. → Řečany nad Labem, křižovatka, 42 min, every 120: 12:25 14:25 16:25 18:25
- 623: Řečany nad Labem, křižovatka → Přelouč, rail. st., 32 min, every 120: 13:30 15:30 17:30 19:30
- 623 Staré Čívice: Řečany nad Labem, křižovatka → Pardubice, Staré Čívice, Průmyslová zóna, 59 min, every 480: 12:43
- 623 Staré Čívice: Pardubice, Staré Čívice, Průmyslová zóna → Řečany nad Labem, křižovatka, 73 min, every 480: 14:12
- Real (9): Přelouč, rail. st. → Řečany nad Labem, křižovatka 12:00; Řečany nad Labem, křižovatka → Pardubice, Staré Čívice, Průmyslová zóna 12:43; Pardubice, Staré Čívice, Průmyslová zóna → Řečany nad Labem, křižovatka 14:12; Řečany nad Labem, křižovatka → Zdechovice 14:24; Zdechovice → Řečany nad Labem, křižovatka 14:31; Řečany nad Labem, křižovatka → Přelouč, rail. st. 15:30; Přelouč, rail. st. → Chvaletice, u parkoviště 16:25 18:25; Chvaletice, u parkoviště → Přelouč, rail. st. 18:52.
- More than 15 minutes from every slot, or on no row (3): 12:00 Přelouč, rail. st. → Řečany nad Labem, křižovatka; 14:24 Řečany nad Labem, křižovatka → Zdechovice; 18:52 Chvaletice, u parkoviště → Přelouč, rail. st..
- The shift trips to Staré Čívice exact, with Kojice. The rest every 120 with one bus: three out, two back, and a short round Řečany – Zdechovice. It was one bus with six rows.

### 624

- 624: Přelouč, bus st. → Brloh, Benešovice, 6 min, every 480: 13:50
- 624: Brloh, Benešovice → Přelouč, bus st., 8 min, every 480: 13:57
- 624: Přelouč, bus st. → Valy, Veselská, 12 min, every 480: 15:00
- 624: Valy, Veselská → Přelouč, rail. st., 5 min, every 480: 15:12
- Real (4): Přelouč, bus st. → Brloh, Benešovice 13:50; Brloh, Benešovice → Přelouč, bus st. 13:57; Přelouč, bus st. → Valy, Veselská 15:00; Valy, Veselská → Přelouč, rail. st. 15:12.
- More than 15 minutes from every slot, or on no row (0): none.
- Exact: Benešovice and Valy, Veselská have no other bus. Four rows with one bus; two lines would be two buses.

### 625

- 625: Přelouč, rail. st. → Přelouč, rail. st., 52 min, every 120: 12:25 14:25 16:25 18:25
- 625: Přelouč, rail. st. → Přelouč, rail. st., 53 min, every 120: 13:25 15:25 17:25 19:25
- 625 Semtěš: Přelouč, rail. st. → Urbanice, 21 min, every 480: 12:56
- 625 Semtěš: Urbanice → Přelouč, Jaselská, 21 min, every 480: 13:17
- 625 Semtěš: Přelouč, Jaselská → Semtěš, za křižovatkou, 29 min, every 480: 14:10
- 625 Semtěš: Semtěš, za křižovatkou → Přelouč, bus st., 17 min, every 480: 14:40
- 625 Lipoltice: Přelouč, Jaselská → Přelouč, rail. st., 48 min, every 480: 14:22
- 625 Lipoltice: Přelouč, rail. st. → Lipoltice, stará hasičská zbrojnice, 16 min, every 480: 15:25
- 625 Lipoltice: Lipoltice, stará hasičská zbrojnice → Přelouč, rail. st., 16 min, every 480: 15:42
- Real (14): Přelouč, rail. st. → Podhořany u Ronova, Nový Dvůr 12:55 15:23 18:25; Přelouč, rail. st. → Urbanice 12:56; Urbanice → Přelouč, Jaselská 13:17; Podhořany u Ronova, Nový Dvůr → Přelouč, Jaselská 13:22; Přelouč, Jaselská → Semtěš, za křižovatkou 14:10; Přelouč, Jaselská → Přelouč, rail. st. 14:22; Semtěš, za křižovatkou → Přelouč, bus st. 14:40; Přelouč, rail. st. → Lipoltice, stará hasičská zbrojnice 15:25; Lipoltice, stará hasičská zbrojnice → Přelouč, rail. st. 15:42; Podhořany u Ronova, Nový Dvůr → Přelouč, rail. st. 15:52; Přelouč, rail. st. → Přelouč, rail. st. 16:25 17:25.
- More than 15 minutes from every slot, or on no row (3): 12:55 Přelouč, rail. st. → Podhořany u Ronova, Nový Dvůr; 13:22 Podhořany u Ronova, Nový Dvůr → Přelouč, Jaselská; 15:23 Přelouč, rail. st. → Podhořany u Ronova, Nový Dvůr.
- The two loops fit one bus every 120 and give four buses each way on both roads: out by Lipiny as the 12:55, 15:23 and 18:25, by Podhořany, home by Pelechov and Brloh; and the 17:25 the other way round. 625 Semtěš and 625 Lipoltice are exact. The 14:22 loop is on 625 Lipoltice, because its bus is free then: otherwise two buses would leave at 15:25 for one real one while the 14:22 had no slot. Škudly and Kozašice keep the 14:10 of their two buses.

### MHD Přelouč

- MHD Přelouč: Přelouč, rail. st. → Přelouč, Lipiny, 14 min, every 60: 12:08 13:08 14:08 15:08 16:08 17:08 18:08 19:08
- MHD Přelouč: Přelouč, Lipiny → Přelouč, Štěpánov, 19 min, every 60: 12:25 13:25 14:25 15:25 16:25 17:25 18:25 19:25
- MHD Přelouč: Přelouč, Štěpánov → Přelouč, rail. st., 20 min, every 60: 12:46 13:46 14:46 15:46 16:46 17:46 18:46 19:46
- Real (24): Přelouč, rail. st. → Přelouč, Lipiny 12:08 13:08 15:08 16:08 17:08 18:08 19:08; Přelouč, Lipiny → Přelouč, rail. st. 12:33 16:25 17:33 18:33 19:33; Přelouč, rail. st. → Přelouč, Mělice 12:48; Přelouč, Mělice → Přelouč, rail. st. 12:58; Přelouč, Lipiny → Přelouč, hřbitov 13:25; Přelouč, hřbitov → Přelouč, rail. st. 14:03; Přelouč, Jaselská → Přelouč, Jihlavská 14:24; Přelouč, Jihlavská → Přelouč, rail. st. 14:37; Přelouč, rail. st. → Přelouč, rail. st. 14:54 18:54; Přelouč, Lipiny → Přelouč, Štěpánov 15:25; Přelouč, Štěpánov → Přelouč, rail. st. 15:46 16:46; Přelouč, rail. st. → Přelouč, Štěpánov 16:39.
- More than 15 minutes from every slot, or on no row (3): 12:48 Přelouč, rail. st. → Přelouč, Mělice; 12:58 Přelouč, Mělice → Přelouč, rail. st.; 14:24 Přelouč, Jaselská → Přelouč, Jihlavská.
- One bus, every 60, three rows instead of three without Štěpánov: the real 15:25, 15:46 and 16:08. The marked run-on 14:36 / 14:37 at Jihlavská is one trip of the town line in two parts (Jaselská 14:24 to the railway station 14:49); it is the :08 to Lipiny and back here.

### 000174

- 000174: Pardubice → Praha, ÚAN Florenc, 150 min, every 480: 14:00
- 000174: Praha, ÚAN Florenc → Pardubice, 160 min, every 480: 16:30
- Real (0): .
- More than 15 minutes from every slot, or on no row (0): none.
- Unchanged. It runs on Tuesdays, Thursdays and Saturdays: fewer than four workdays, kept as a coach.

## Joins

| Pair | Joined | Apart | Now |
|---|---|---|---|
| 603 → 680 → 603 at Sezemice | 603 and 603 Bělečko fill 116 and 98 of 120 minutes, the loop is 26: no bus less | 4 (603 two, 603 Bukovina, 680) | apart |
| 610 → 615 / 613 / 611 at Horní Jelení and Holice | 610 fills 120 minutes of every 120: no bus less | 610 three, 611, 613, 615 one each | apart |
| 609 → 611 at Jaroslav and Ostřetín | 609 fills 119 of 120 minutes: no bus less | 609 two, 611 one | apart |
| 612 → 615 at Horní Jelení (14:55 / 15:00) | 1, four rows | 1 with an empty run back, and the 15:00 on no line | joined: the only line that changes number |
| 602 → 635 at Syrovátka | 2 every 120 (179 minutes and the turns) | 1 + 1 | apart: a tie |
| 625 → 624 at Přelouč | 1 with eight rows | 2 (624 four rows, 625 Semtěš four rows) | apart: over the limit of rows |
| 627 → 605 at Choltice | 627 fills 136 of 160 minutes: no bus less | 627 one, 605 two | apart |
| 650 → 609 at Dašice (13:35 / 13:40) | 650 runs both ways to Dašice now | 3 + 2 | apart |
| town line 14:36 / 14:37 at Jihlavská | – | – | one trip of 655101 in two parts, not a join |

Across pages, not typed: 608 + 782 at Chrast (the 608 buses stand there 43 to 45 minutes; 782 to Uhersko and back takes over 60: no bus less), 604 + 605 at Heřmanův Městec (605 Heřmanův Městec closes its round with one bus in 116 of 120 minutes; out as one line and back as the other needs one bus a round too), 627 + 604 (627 has 24 free minutes in 160, Heřmanův Městec – Pardubice and back takes over 60: 2 buses, apart 1 + 1). None saves a bus.

## Left off

- 649 and 653: only morning trips and the 11:57 (Left out on the page).
- 200: Rychnov 17:02 → Borohrádek. 616: Uhersko 16:41 → Dašice and Uhersko, railway station 13:18 → Holice. 611: Ostřetín 16:25 → Holice. 605: Choltice 12:20 → Heřmanův Městec by Lipoltice. 623: Řečany 14:24 → Zdechovice and back.
- Short trips on the road of another line: 614 at 13:57, 15:58 and 16:06 (609); 615 at 17:34 and 19:35 (610); 601, 603, 605, 609, 621, 622, 628 and 635 short trips count with the line they lie on.
- Stops on no line: Pardubice, Ohrazenice, škola – Three trips from Pardubice (601 at 13:35 and 15:35, 602 at 13:40). City lines 13 and 17 stop there all afternoon.; Staré Hradiště, Na Hledíku – Three trips from Pardubice (601 at 13:35 and 15:35, 602 at 13:40). City line 30 stops there; Staré Hradiště, hostinec has 600, 601 and 602.; Staré Hradiště, obecní úřad – Three trips from Pardubice (601 at 13:35 and 15:35, 602 at 13:40). City line 30 stops there; Staré Hradiště, hostinec has 600, 601 and 602.; Dašice, Mrazírny – Three trips of 609 (14:40 and 19:37 from Pardubice, 16:27 from Dašice). 814 (Svitavsko) stops there; the other stops in Dašice are on 609.; Uhersko, železniční stanice – One trip of 616 (13:18), the only bus from there to Holice. 651 and 782 (Chrudimsko) stop there, but do not go to Holice.

## Checks

- **simplify_check:** LIMIT 0 (before 10), SWITCH 1 (612 with the 615 back). STOPS: 22, of which 19 of 604 and 782, which moved to Chrudimsko, and three on the Ohrazenice road, served by the city lines. THIN by number: 614 alone, whose short trips count with 609 on the same road.
- **thin_both:** 6 rows at gap 1 or 2: 609 Dašice, Mrazírny ⇄ Dašice, náměstí; 614 Horní Jelení, náměstí ⇄ Horní Jelení, škola; 620 Přelouč, Jaselská ⇄ Přelouč, železniční stanice; 621 Přelouč, Jaselská ⇄ Přelouč, železniční stanice; 622 Přelouč, Jaselská ⇄ Přelouč, železniční stanice; 655101 Přelouč, Jaselská ⇄ Přelouč, železniční stanice. The Jaselská rows: school-time trips start or end one stop beyond the railway station. 609: Dašice, Mrazírny: two out, one back, the other road through Dašice; 814 stops there. 614: Its short trips are on the road of 609.
- **village_check** (four pages): no village of this page. **double_check:** 600 + 601 leave Pardubice at :35 together, as the real buses do; both stay on their real minute. **spacing_check** (Pardubicko, Chrudimsko, Svitavsko, Orlickoústecko): no shift for a line of this page. The loops (680, 625, the town line) were measured by hand: they share no road with another interval line for four stops. The mean wait was measured on 35 roads, real against typed: longer than really only from Pardubice to Srch (602, 53 minutes against 49).
- **step4:** the interval rows with bent minutes come out EMPTY (a slot of the model window with no real trip within 3 minutes) and two rows FEWER (600 at Hradec Králové: the 14:10 and 15:10 extras; 612 at Horní Jelení: a real bus more in the two hours read). Expected in the interval form; the slots and the real trips are listed above. **branch:** 603 (trips of the other 603 roads are read at Býšť), and five rows whose trips start or end one stop beyond the terminal (Jaselská, 625 loops). **path:** 601 (the 15:35 itself goes by Ohrazenice). Not flagged but true: the 16:25 of 625 itself goes by Škudly. **passing:** EACH WAY for 700, 605, 622 and 628: trips more than a few minutes from a bent slot; none is a branch without a slot.
- **settle_check** (each settlement towards and from every hub, `--min 1`, four pages as they are now): 26 rows with a trip of this page, every one with its reason; at `--min 2` 3 of them. 4 more rows of our places are trips of the other pages.
  - Borek to Choteč: 2 → 0; Borek from Choteč: 1 → 0; Býšť to Choteč: 5 → 4; Choteč from Býšť: 5 → 4; Rokytno to Choteč: 5 → 4; Vysoké Chvojno to Choteč: 1 → 0; Vysoké Chvojno from Choteč: 1 → 0; Újezd u Sezemic to Choteč: 2 → 0; Újezd u Sezemic from Choteč: 1 → 0. Choteč, odbočka is a crossroads stop next to Sezemice. 603 passes it by the Lukovna road both ways, 603 Bělečko calls there both ways; Sezemice, Rokytno and Býšť have their real number.
  - Borek to Holice: 1 → 0; Pardubice to Holice: 19 → 18; Pardubice - Dubina to Holice: 17 → 16; Rokytno - Bohumileč to Holice: 2 → 0; Sezemice to Holice: 17 → 16; Újezd u Sezemic to Holice: 1 → 0. 603 at 15:20 and 17:22 end at Holice: two buses that go home (none back in the afternoon, three from Holice in the morning). 610, 200 and 650 run to Holice 16 and 8 times.
  - Hlavečník to Přelouč: 1 → 0; Hlavečník to Břehy: 1 → 0. The 19:15 starts at Hlavečník; here the bus from Přelouč goes on to Bílé Vchynice and turns there, 5 minutes later it is on its way back.
  - Lipoltice to Heřmanův Městec: 1 → 0; Poběžovice u Přelouče to Heřmanův Městec: 1 → 0. 605 at 12:20 from Choltice, one trip a day.
  - Strašov to Rohovládova Bělá: 1 → 0; Strašov from Přelouč: 6 → 5; Strašov from Břehy: 6 → 5. 628 at 19:30 goes by Strašov once a day; 622 has its five each way.
  - Stéblová from Pardubice: 5 → 4; Stéblová from Staré Hradiště: 5 → 4. The 11:45 from Pardubice passes at 12:01. Four leave Pardubice between 12:00 and 20:00 and four are typed.
  - Uhersko to Dašice: 1 → 0. 616 at 16:41, the end of the 16:20 from Holice, one trip a day.
  - Veselí to Pardubice: 1 → 0. 605 at 14:32 from Heřmanův Městec goes by Veselí, one trip a day; Veselí has 627.
- **oneway_check:** 50 stretches with fewer typed than real buses one way (193 before), real / typed:
  - Přelouč, železniční stanice -> Přelouč, Jaselská 16 / 8; Přelouč, Jaselská -> Přelouč, železniční stanice 13 / 6; Přelouč, Jaselská -> Přelouč, hřbitov 1 / 0; Přelouč, hřbitov -> Přelouč, Jaselská 1 / 0; Přelouč, Pardubická-centrum -> Přelouč, Jihlavská 1 / 0; Přelouč, Štěpánov -> Přelouč, Jaselská 1 / 0; Přelouč, Jaselská -> Přelouč, Štěpánov 4 / 3. Stops inside Přelouč. School-time trips start or end at Jaselská, hřbitov or Lipiny; the town line, 627 and 625 Semtěš serve them.
  - Pardubice, Poděbradská -> Staré Hradiště, obecní úřad 3 / 0; Pardubice, Terminál Univerzita -> Pardubice, Poděbradská 10 / 8; Staré Hradiště, obecní úřad -> Staré Hradiště, Psinek 2 / 0; Staré Hradiště, obecní úřad -> Staré Hradiště, Hradiště na Písku 1 / 0. Three trips go out by Ohrazenice (601 at 13:35 and 15:35, 602 at 13:40), where city lines 13, 17 and 30 run; the others by Staré Hradiště, hostinec, as here.
  - Rokytno, Bohumileč, hřiště -> Choteč, odbočka 2 / 0; Sezemice, zámostí -> Sezemice, Havlíčkova 14 / 13; Sezemice, škola -> Sezemice, Lukovna 3 / 2; Rokytno, střed -> Rokytno, les 5 / 4; Sezemice, Severní -> Choteč, odbočka 9 / 8; Sezemice, Havlíčkova -> Sezemice, Severní 1 / 0; Sezemice, Počaply, rozcestí -> Sezemice, Havlíčkova 1 / 0; Rokytno, Bohumileč, hřiště -> Rokytno, střed 1 / 0. Roads of single 603 and 610 trips between Sezemice and Býšť, and stops inside Sezemice; every village on them has its real number.
  - Sovolusky -> Litošice 2 / 0; Lipoltice, stará hasičská zbrojnice -> Chrtníky, zvonička 1 / 0; Lipoltice, hřbitov -> Přelouč, Tupesy, Podvrdy 1 / 0; Přelouč, Tupesy, Podvrdy -> Mokošín 2 / 1. Links of single 625 and 605 trips between the villages south of Přelouč.
  - Dašice, Zminný -> Dašice, náměstí 2 / 0; Dašice, náměstí -> Dašice, Zminný 1 / 0. Dašice, Mrazírny and Prachovice towards Holice: roads of single trips; all other stops of Dašice are on 609.
  - Pardubice, 17. listopadu -> Barchov, Veselá 2 / 0; Starý Mateřov, odbočka -> Starý Mateřov, náves 1 / 0. 605 at 17:15 and 19:09 take the main road past Staré Jesenčany and Dubany; here every bus out goes through them. The stops on that road in Pardubice have city buses.
  - Srch, obecní úřad -> Stéblová, obecní úřad 5 / 4. The 11:45 of 602 passes at 12:00.
  - Moravany, Moravanský -> Chroustovice, náměstí 1 / 0. 649 at 11:57, left out.
  - Rychnov nad Kněžnou, nemocnice -> Zdelov, obecní úřad 5 / 4; Zdelov, obecní úřad -> Borohrádek, Šachov 6 / 5; Borohrádek, Šachov -> Borohrádek, autobusová stanice 6 / 5. 200 at 17:02 from Rychnov ends at Borohrádek and does not come back: five that way, four the other.
  - Hrochův Týnec, Stíčany, odbočka železniční stanice -> Hrochův Týnec, náměstí 1 / 0; Dolní Bezděkov -> Hrochův Týnec, městský úřad 1 / 0. Two ways through Hrochův Týnec, one trip each.
  - Choltice, škola -> Lipoltice, stará hasičská zbrojnice 5 / 4. 605 at 12:20 from Choltice, one trip a day.
  - Uhersko, železniční stanice-přejezd -> Uhersko 2 / 1; Uhersko, železniční stanice -> Uhersko, železniční stanice-přejezd 1 / 0; Uhersko -> Dašice, náměstí 1 / 0. 616: the 13:18 from the railway station and the 16:41 to Dašice, one trip a day each.
  - Semín, obecní úřad -> Strašov, křižovatka 1 / 0; Břehy, obecní úřad -> Strašov, křižovatka 6 / 5; Strašov, křižovatka -> Sopřeč, socha svatého Václava 1 / 0. One trip each by Strašov: 628 at 19:30, 622 at 13:40 by Semín.
  - Přelouč, Škudly -> Jankovice, rozcestí Kozašice 2 / 1; Přelouč, Pražská -> Přelouč, Škudly 2 / 1. Two trips of 625 leave the town by Škudly and Kozašice, three by Lipiny; the loop takes Lipiny, the 14:10 to Semtěš Škudly.
  - Býšť, Koliba, vysílač -> Býšť, škola 1 / 0. 650 at 14:25 goes back from Koliba by škola, one trip.
  - Chvojenec, obecní úřad -> Holice, autobusové nádraží 9 / 8. Nine to Holice, two of them 603 buses going home; eight typed.
  - Veselí, pomník -> Bezděkov, Luhy 1 / 0. 605 at 14:32, one trip a day.
  - Horní Jelení, Miroslavská -> Ostřetín, Vysoká u Holic, motorest 1 / 0. 609 at 14:38 leaves by Miroslavská, one trip.
  - Ostřetín, Vysoká u Holic, motorest -> Ostřetín, bytovky 1 / 0. 611 at 16:25, the 609 bus on its way to Holice.
  - Chvaletice, u parkoviště -> Chvaletice, u městského úřadu 1 / 0. The 18:52 starts at parkoviště, one minute from the next stop.
  - Tetov, hostinec -> Kladruby nad Labem, Kolesa 1 / 0. The 19:15 from Hlavečník.

## Hand decisions

- Every 60 instead of every 90 for 613 and 680: the real buses are hourly to within 5 and 10 minutes, and it is one bus either way.
- Every 90 for 622 and every 80 for 628: the nearest interval that is not thinner, one bus each.
- 608 at its real minutes with three buses, one line of four rows.
- 610 Holice ends at Holice, although the 13:02 and 15:02 go on: Horní Jelení already has 610 every hour and 615.
- 650 every second bus from Dašice, for the three trips Holice – Dašice and the two from Hradec Králové.
- 612 Koudelka as a line of its own (one bus) for the 12:16 and the 12:33.
- 625 Lipoltice (one bus) for the stops that only the 15:42 serves, with the 14:22 loop as a third row.
- 620 Mělice also stands for the 12:48 / 12:58 of the town line: same road, same stops.
- The roads of 603, 603 Bělečko, 608 (first row), 609, 620, 621, 623, 625, 627, 628 back, 635 back, 650 and 680 are put together from two or three real trips that meet at a stop.
- 614: the version of the timetable whose trips run every workday.

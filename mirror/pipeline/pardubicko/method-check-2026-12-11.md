# Method check, Pardubicko, 11 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. All 41 licences of `scope.json` (the 37 of the plan, plus 655101, 620782 and 650604 as partners of Chrudimsko, and coach 000174) were read from the version valid on that day (none is a diversion); the trip counts equal `scope.json`. They make 39 lines: 200 (650200 + 661200) and 607 (650607 + 611607) are each one IREDO line run by two operators. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00. Circuits on 180-480 that follow one bus's real trips have one slot per leg, so a leg that shares its stops with other trips reads FEWER; that is said under each line.

## Summary

- 39 lines: 35 on 43 Simutrans lines with 57 buses (680, 624, 611, 782 and 604 on the lines of 603, 625, 610, 608, 605 and 627), 4 not modelled here: 652 (with 650651 on the Chrudimsko sheet), 653 and 649 (morning or midday trips over stops of other lines), 000273 (coach that calls in Czechia only at Ostrava, Olomouc, Brno and Praha).
- 164 timed legs: 133 pass Step 4, 31 do not (22 of them legs of one-bus circuits on 180-480, the rest on approximate lines); each is explained under its line.
- Approximate (Step 4 fails, no passing pattern at one rate for both ends): 600 (Hradec Králové side), 601, 650, 620, 700 (Chrudim side), MHD Přelouč (Lipiny 17:25 against 17:33). Exact only in a window set by hand, approximate in the automatic one: 615, 621 Labské Chrčice (and 700, whose model hour is set to 17:00).
- Coverage: 515 stops served 13:00-19:00, 493 on a line here, 1 on another sheet's line; exceptions: Brno, ÚAN Zvonařka (Coach 000273, not modelled on this sheet.); Olomouc, autobusové nádraží (Coach 000273, not modelled on this sheet.); Heřmanův Městec, Pokorného (On 650604 of the Chrudimsko sheet.); Kostelec u Heřm.Městce, pila (On 650604 of the Chrudimsko sheet.); Kostelec u Heřm.Městce, obecní úřad (On 650604 of the Chrudimsko sheet.); Kostelec u Heřm.Městce, železniční zastávka (On 650604 of the Chrudimsko sheet.); Kostelec u Heřm.Městce, Tasovice (On 650604 of the Chrudimsko sheet.); Prachovice, ZŠ (On 650604 of the Chrudimsko sheet.); Prachovice, hájovna (On 650604 of the Chrudimsko sheet.); Třemošnice, Starý Dvůr (On 650604 of the Chrudimsko sheet.); Třemošnice, Podhradí, odbočka (On 650604 of the Chrudimsko sheet.); Třemošnice, čerpací stanice (On 650604 of the Chrudimsko sheet.); Třemošnice, autobusová stanice (On 650604 of the Chrudimsko sheet.); Prachovice, záv. (On 650604 of the Chrudimsko sheet.); Třemošnice, Skoranov (On 650604 of the Chrudimsko sheet.); Třemošnice, Kubíkovy Duby, Skalka (On 650604 of the Chrudimsko sheet.); Třemošnice, Kubíkovy Duby, Křížovka (On 650604 of the Chrudimsko sheet.); Běstvina, zámek (On 650604 of the Chrudimsko sheet.); Dašice, Mrazírny (A Dašice stop on the 14:40 to Horní Jelení and the 16:27 from Dašice, which take another road through the town than the typed 609 trips; the other Dašice stops are on 609.); Kostěnice, obecní úřad (On 652, which is modelled with 650651 on the Chrudimsko sheet.); Kostěnice, železniční stanice (On 652, which is modelled with 650651 on the Chrudimsko sheet.).
- Audits: branch_check 1 leg read at a midpoint (607, ok); path_check 5 slots whose trip leaves the modelled road; passing_check 5 EACH WAY, 4 ONE WAY. All explained under their lines.
- The longest stop list of a Simutrans line has 139 entries (the limit is 255).
- Stops served only outside 13:00-19:00 and on no line: Řestoky, prodejna (608), Staré Ždánice, ZD (620), Řečany nad Labem, Labětín, odbočka (623).

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 600 | 60 | 2 | 2 | 3.5 (from 13:50) | 47 |
| 601 | 60 | 3 | 2 | 2 (from 13:00) | 66 |
| 617 | 480 | 1 | 0.5 | 1.5 (from 13:20) | 30 |
| 700 | 30 | 2 | 4 | 6.5 (from 13:00) | 26 |
| 701 | 240 | 1 | 0.5 | 1 (from 13:00) | 27 |
| 716 | 480 | 1 | 0.25 | 1 (from 13:00) | 39 |
| 200 | 120 | 2 | 1 | 1.5 (from 15:10) | 113 |
| 603 + 680 | 480 | 1 | 1.38 | 5 (from 13:10) | 57 |
| 603 + 680 Bukovina | 480 | 1 | 1.12 | 5 (from 13:10) | 53 |
| 603 + 680 Býšť | 480 | 1 | 1 | 5 (from 13:10) | 53 |
| 608 | 120 | 2 | 1 | 2 (from 13:00) | 58 |
| 608 + 782 | 480 | 2 | 0.88 | 2 (from 13:00) | 55 |
| 609 | 120 | 2 | 1 | 2.5 (from 14:40) | 58 |
| 609 + 611 | 120 | 1 | 1.5 | 2.5 (from 14:40) | 49 |
| 610 + 613 + 611 | 480 | 1 | 1 | 3 (from 13:00) | 41 |
| 610 Horní Jelení | 480 | 2 | 0.5 | 3 (from 13:00) | 58 |
| 610 + 615 | 480 | 1 | 0.62 | 3 (from 13:00) | 56 |
| 612 + 615 | 480 | 1 | 0.5 | 1 (from 14:30) | 69 |
| 613 | 480 | 1 | 1 | 2.5 (from 15:20) | 11 |
| 614 | 480 | 1 | 0.5 | 1.5 (from 13:00) | 24 |
| 615 | 120 | 1 | 1 | 2 (from 13:40) | 44 |
| 616 | 90 | 1 | 1.33 | 2.5 (from 13:00) | 30 |
| 616 Čeradice | 480 | 1 | 0.25 | 2.5 (from 13:00) | 40 |
| 650 | 60 | 3 | 2 | 3 (from 13:40) | 53 |
| 602 + 635 | 480 | 1 | 1 | 1.5 (from 13:20) | 54 |
| 635 | 480 | 1 | 0.62 | 1.5 (from 14:00) | 36 |
| 605 | 160 | 1 | 1.5 | 3.5 (from 13:50) | 66 |
| 605 Heřmanův Městec | 240 | 1 | 0.5 | 3.5 (from 13:50) | 57 |
| 604 + 605 | 480 | 1 | 0.62 | 3.5 (from 13:50) | 58 |
| 607 | 60 | 3 | 2 | 2.5 (from 13:50) | 66 |
| 620 | 60 | 2 | 2 | 3.5 (from 13:30) | 56 |
| 620 Lázně Bohdaneč | 480 | 1 | 0.25 | 3.5 (from 13:30) | 19 |
| 621 Bílé Vchynice | 120 | 1 | 1 | 3.5 (from 13:30) | 38 |
| 621 Labské Chrčice | 120 | 1 | 1 | 3.5 (from 13:30) | 33 |
| 622 | 480 | 1 | 0.75 | 3 (from 14:20) | 43 |
| 622 Jaselská | 480 | 1 | 0.5 | 3 (from 14:20) | 46 |
| 623 | 480 | 1 | 0.75 | 2 (from 13:40) | 73 |
| 625 | 180 | 1 | 1.33 | 3.5 (from 14:00) | 53 |
| 625 + 624 | 480 | 1 | 1.25 | 3.5 (from 14:00) | 24 |
| 627 + 605 + 604 | 480 | 1 | 1.62 | 2 (from 13:00) | 39 |
| 628 | 180 | 1 | 2 | 2.5 (from 14:10) | 29 |
| MHD Přelouč | 60 | 1 | 3 | 4 (from 14:50) | 14 |
| 000174 | 480 | 1 | 0.25 | 0 (from 13:00) | 160 |

## Buses that change line

Read at every terminus of the sheet's lines (Přelouč's three stops as one place), with every bus line of the national export that ends or starts there: Navaznosti.txt "M" rows (all versions scanned; one row names these licences), arrival of one line followed by a departure of another of the same operator at the same stop, one to one, and stops where one line only arrives and the other only leaves. The national list (`cr-plan/data/derived/interline.txt`) had only 611607 -> 611151. Pardubice, Hlavní nádraží is a hub where every operator's lines arrive and leave within minutes; a pair there counts only with more than that.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 602 <-> 635 | Syrovátka, železniční stanice Dobřenice | Every 602 trip to or from Syrovátka runs on as 635, one to one: 602 arr 15:56 / 635 dep 15:57, 635 arr 16:59 / 602 dep 17:00, 602 arr 17:51 / 635 dep 18:00; morning 4:55 / 5:00 and 6:50 / 6:53. Neither line has another trip there. Same operator (UMBRELLA). | Yes: "602 + 635", 1 bus, the real 11:45-17:39 sequence. |
| 603 <-> 680 | Sezemice, pošta / Havlíčkova / zámostí | Every 680 afternoon trip is between two 603 trips: 603 arr 12:35 / 680 12:50, 680 13:08 / 603 13:10, 603 13:39 / 680 13:40, 680 14:06 / 603 14:10, 603 14:36 / 680 14:40, 680 14:59 / 603 15:07, 603 15:29 / 680 15:35, 680 15:58 / 603 16:03, 603 17:30 / 680 17:42, 680 17:59 / 603 18:05. Same operator (CAR - TOUR). | Yes: three circuits, one per bus, 3 buses. |
| 609 -> 611 | Jaroslav, Ostřetín | 609 arr Jaroslav 14:27 / 611 dep 14:29; 609 arr Ostřetín, motorest 16:24 / 611 dep 16:25; morning 611 -> 609 5:08 / 5:09, 5:34 / 5:35. Both afternoon odd-hour 609 buses. | Yes: "609 + 611", 1 bus, empty back from Holice (no real trip back). |
| 612 -> 615 | Horní Jelení | 612 arr 14:55 / 615 dep 15:00, the 612 bus's way back to Holice, once a day. | Yes, at no cost: "612 + 615", the bus's own afternoon. |
| 627 -> 605 -> 627 | Choltice | 627 arr 13:50 / 605 13:51 to Svojšice, 605 back 14:06 / 627 14:07; also 627 12:19 / 605 12:20 at midday. | Yes, at no cost: in the "627 + 605" circuit (same bus). |
| 625 -> 624 -> 625 | Přelouč | 625 arr bus station 14:57 / 624 15:00 to Valy, 624 arr railway station 15:17 / 625 15:23. Once. | 624 is fitted into the "625 + 624" circuit (its only afternoon trips), at no extra bus. |
| 652 <-> 650651 | Dašice | 650651 arr 13:14, 652 13:40 to Hostovice, back 14:01 / 650651 14:05; 650651 arr 15:07 / 652 15:08, back 15:29 / 650651 15:30. Every 652 trip. Same operator (ARRIVA). | On the Chrudimsko sheet: 650651 has more stops (Dašice - Uhersko - Chroustovice - Luže - Skuteč). 652 is not modelled here. |
| 621 <-> 623 | Řečany nad Labem | 621 arr 14:18 / 623 14:24 (Zdechovice), 623 arr 14:36 / 621 14:40; 623 7:10 / 621 7:12, 621 20:54 / 623 20:55, 623 22:55 / 621 22:56. Once in the afternoon. | No: sentences on 621 and 623. |
| 610 -> 615 | Horní Jelení | 610 arr 16:30 / 615 16:31, 17:30 / 17:34, 19:30 / 19:35 (three rounds; the 17:34 and 19:35 end at Holice, the 16:31 goes to Choceň and back 17:30 / 610 18:04). | Yes: 610 + 615 every 480 (16:32 / 17:34, 18:37 / 19:35, empty back), 1 bus; the Choceň round once a day, a sentence. |
| 610 -> 609, 614 -> 609, 610 -> 614 | Horní Jelení | 610 16:30 / 609 16:32, 18:30 / 18:32; 614 14:37 / 609 14:38, 16:22 / 16:32; 610 14:00 / 614 14:02. Two rounds at most, and 609 has its own buses back every 120. | No: sentences. |
| 610 -> 613 -> 610 -> 611 -> 610 | Holice | 610 arr 13:13 / 613 13:15, 613 arr 13:39 / 610 13:47; 610 arr 15:13 / 611 15:16, 611 arr 16:14 / 610 16:20. One bus chain read from the minutes (14:13 / 14:18 and 15:42 / 15:49 also fit, but 15:13 is taken by 611 and the 14:47 at Holice is a Horní Jelení bus). | Yes: 610 + 613 + 611 every 480, 1 bus; the other 613 rounds on their own line. |
| 608 -> 782 | Chrast | 608 arr 14:05 / 782 14:08 and 16:11 / 16:15 to Uhersko, back at Chrast 15:46 and 17:41; 608 19:02 / 782 19:02; 782 13:43 / 608 13:50. Same operator (CAR - TOUR); 783, 785 and 780 arrive or leave at Chrast in some of the same minutes. | Yes: 608 + 782 here (608 has more stops), 2 buses; the 19:02 and 13:50 pairs are sentences. |
| 622 bus -> Káranice | Chlumec | 622 arr 15:27 / Káranice round 15:37, 16:04 / 622 16:40. | Yes: in the 622 circuit. |
| 616 -> 610, 613 -> 650, 650 -> 613, 611 -> 650, 611 -> 616 | Holice | 616 13:40 / 610 13:47, 14:12 / 14:17, 15:43 / 15:49; 613 / 650 and 650 / 613 three rounds (see 610); 611 14:42 / 650 14:45, 16:34 / 16:35; 611 14:42 / 616 14:50, 16:14 / 16:20. Holice is CAR - TOUR's garage. 616 -> 610: the 616 bus is needed for its own next trips (14:50, 16:20), which a run to Pardubice would miss. | No (613 with 650: owner check). |
| Přelouč lines | Přelouč, autobusové nádraží, železniční stanice, Jaselská read as one place | Pairs of two or more rounds within 15 min: 620 -> 622 (4), 625 -> 624, 625 -> 620, 625 -> 621, 628 -> 625, 622 -> 627, 622 -> 620, 621 -> 625, 621 -> 620, 624 -> 625 (3 each), and fifteen pairs of 2. Every Přelouč line arrives and leaves within minutes of the others; no pair repeats with a steady wait except those inside the circuits above (625 -> 624 -> 625). | No, beyond 625 + 624. |
| 701 -> 700, 700 <-> 716 | Chrudim | 701 14:43 / 700 14:50; 700 12:57 / 716 13:05; 716 14:55 / 700 15:05. Once each. | No: sentences on 701 and 716. |
| 650604 -> 605 | Heřmanův Městec, nádraží | 604 arr 14:30 / 605 14:32 to Pardubice, 16:30 / 16:35 to Choltice: the Pardubice 13:54 and 15:54 buses, every second hour. | Yes: "604 + 605" here (605 part 31 stops, 604 part 28), 1 bus. |
| 627 -> 650604 | Heřmanův Městec, nádraží | 627 arr 17:57 / 604 18:02 to Pardubice. Once. | Yes, at no extra bus: in the "627 + 605 + 604" circuit. |
| 650604 <-> 602 | Pardubice | 604 11:34 / 602 11:45, 18:34 / 18:45, 602 19:23 / 604 19:25. Once each in the afternoon, at the hub. | No: sentence on 602. |
| 635 -> 628 | Rohovládova Bělá | 635 15:25 / 628 15:48 (23 min); morning 628 6:45 / 635 6:48, 635 7:08 / 628 7:11. | No. |
| 650 -> 609, 649 <-> 609, 649 -> 620782 | Dašice, Chroustovice | 650 13:35 / 609 13:40; 649 7:20 / 609 7:20, 609 11:56 / 649 11:57; 649 12:20 / 620782 12:30. Once each, 649 has no afternoon trip. | No: sentences; 649 is not modelled (Step 8). |
| 611607 -> 611151 | Chlumec nad Cidlinou | Navaznosti M row ("přímý vůz"): 611607 trip 2, Pardubice 6:00, on at 7:10 to Nový Bydžov. Morning, once. | No: sentence on 607. |
| 661208 -> 200 | Rychnov nad Kněžnou, nemocnice | 661208 16:57 / 200 17:02 (the short trip to Borohrádek). Once. | No: sentence on 200. |
| 600 / 601 / 650 | Hradec Králové | 601 11:31 / 600 11:40, 600 14:22 / 650 14:25, 650 6:29 / 600 6:40, 650 7:34 / 601 7:35. No repeat; each line turns on its own as well. | No. |

## Line by line

### 600 Pardubice-Hrobice-Hradec Králové

Pardubice :35 exact at 10:35, 12:35, 13:35, 14:35, 15:35, 17:35, 18:35; Hradec Králové :40 exact seven times (5:40 to 17:40), 14:42 two off. Hourly, 2 buses. Step 4 FEWER at Hradec Králové: the window (14:00-16:00) holds the peak extras 14:10 and 15:10 (and 14:05 from Pardubice). Every 30 at :10/:40 passes at Hradec Králové only; at Pardubice it leaves 15:05 empty, and both ends must run at one rate, so hourly stays, approximate by the two extras. The 14:05 and 17:35 take the faster road without Březhrad and Pohřebačka (on the card). 16:50 instead of 16:35.

- **600**, every 60, 2 buses, window 14:00-16:00
  - Pardubice, Hlavní nádraží → Hradec Králové, Terminál HD: ok; slots 14:35 15:35, real 14:05 14:35 15:35; exact / within 3 / all 7 / 7 / 13; 47 min; typed 34
  - Hradec Králové, Terminál HD → Pardubice, Hlavní nádraží: FEWER; slots 14:40 15:40, real 14:10 14:42 15:10 15:40; exact / within 3 / all 7 / 8 / 15; 46 min; typed 39

### 601 Pardubice-Dříteč-Borek-Vysoká n.L.-Hradec Králové

No repeating minute: Pardubice 12:35, 13:35, 14:32, 15:35, 16:40, 17:30, 18:37; Hradec Králové 12:30, 13:25, 14:45, 15:45, 16:35, 18:35. Hourly at the real rate, Pardubice :35 (3 exact, 5 within 3 of 12 a day) and Hradec Králové :45 (3 of 11). Both legs EMPTY in the window (16:40 and 16:35 are 5 and 10 min off); the only passing candidates are every 180 with two slots. Approximate, kept hourly. The stop lists are those of the trips at the typed minutes (15:35 out through Ohrazenice and Staré Hradiště, obecní úřad; 15:45 back through Borek and Bohumileč). Passing check EACH WAY at Staré Hradiště, hostinec: the trips by the other road (12:30, 13:25, 14:32, 16:35, 16:40, 17:30, 18:37); their stops are on the line in one direction or on 600.

- **601**, every 60, 3 buses, window 15:30-17:30
  - Pardubice, Hlavní nádraží → Hradec Králové, Terminál HD: EMPTY; slots 15:35 16:35(-), real 15:35 16:40; exact / within 3 / all 3 / 5 / 12; 66 min; typed 34
  - Hradec Králové, Terminál HD → Pardubice, Hlavní nádraží: EMPTY; slots 15:45 16:45(-), real 15:45 16:35; exact / within 3 / all 3 / 3 / 11; 61 min; typed 44

### 617 Čeperka-Opatovice n.L.-Libišany-Hradec Králové

Four afternoon trips of one bus: Hradec Králové 13:25 to Čeperka, 14:00 back, 15:10 to Opatovice, 15:52 back. One circuit every 480 (every 240 would add 17:25 / 18:00 runs that do not exist), all four exact.

- **617**, every 480, 1 bus, window 13:20-16:20
  - Hradec Králové, Terminál HD → Čeperka, obecní úřad: ok; slots 13:25, real 13:25; exact / within 3 / all 1 / 1 / 1; 30 min; typed 264
  - Čeperka, obecní úřad → Hradec Králové, Terminál HD: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 1; 30 min; typed 299
  - Hradec Králové, Terminál HD → Opatovice nad Labem, obecní úřad: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 1; 25 min; typed 369
  - Opatovice nad Labem, obecní úřad → Hradec Králové, Terminál HD: ok; slots 15:52, real 15:52; exact / within 3 / all 1 / 2 / 2; 24 min; typed 411

### 700 Chrudim-Pardubice

Pardubice 15 departures and Chrudim 16 in 13:00-19:00; school extras make 13:00-15:00 busiest (Pardubice every 15 min 13:00-14:00, Chrudim five 14:00-15:00). After 16:30 both ends run :05/:35 (Chrudim exact 15:05, 15:35, 16:05, 17:05, 17:35, 18:05). Model hour set to 17:00 (window 16:30-18:30), the line's own pattern after the school trips (the 282 precedent). Every 30, 2 buses. Pardubice passes; Chrudim reads EMPTY at 16:35 (real 16:40). No interval passes both ends in any window: approximate. Passing check EACH WAY at Zborovské náměstí lists the school extras and the 20-min spacing 15:10-16:10: off the pattern, on the card. Pairs 701 -> 700 (14:43 / 14:50) and 716 <-> 700 at Chrudim are single.

- **700**, every 30, 2 buses, window 16:30-18:30
  - Pardubice, Hlavní nádraží → Chrudim, autobusová stanice: ok; slots 16:35 17:05 17:35 18:05, real 16:35 17:05 17:38 18:02; exact / within 3 / all 6 / 20 / 34; 26 min; typed 4
  - Chrudim, autobusová stanice → Pardubice, Hlavní nádraží: EMPTY; slots 16:35(-) 17:05 17:35 18:05, real 16:40 17:05 17:35 18:05; exact / within 3 / all 15 / 20 / 33; 25 min; typed 4

### 701 Chrudim-Ostřešany-Pardubice

Chrudim 13:18, 17:18, 21:18 and Pardubice, zdravotnická škola 14:16, 18:16, 22:16: exactly every 240 (also 5:18 / 6:16). One bus, all exact.

- **701**, every 240, 1 bus, window 13:10-15:10
  - Chrudim, autobusová stanice → Pardubice, zdravotnická škola: ok; slots 13:18, real 13:18; exact / within 3 / all 4 / 4 / 5; 23 min; typed 17
  - Pardubice, zdravotnická škola → Chrudim, autobusová stanice: ok; slots 14:16, real 14:16; exact / within 3 / all 4 / 4 / 5; 27 min; typed 75

### 716 Chrudim-Pardubice-Rybitví

One afternoon round: Chrudim 13:05, Rybitví 14:16. Every 480 at the real minutes, 1 bus. The bus comes as 700 (arr 12:57) and leaves as 700 (15:05): a single pair, a sentence on the card.

- **716**, every 480, 1 bus, window 13:00-15:00
  - Chrudim, autobusová stanice → Rybitví, Uma: ok; slots 13:05, real 13:05; exact / within 3 / all 2 / 2 / 2; 35 min; typed 244
  - Rybitví, Uma → Chrudim, autobusová stanice: ok; slots 14:16, real 14:16; exact / within 3 / all 1 / 1 / 2; 39 min; typed 315

### 200 Pardubice-Holice-Borohrádek-Kostelec n.O.-Rychnov n.Kněž.

One IREDO line run by two operators, every second trip each: 650200 (CAR - TOUR) and 661200 (Transdev). Together every 120: Pardubice 12:05, 14:07, 16:10, 18:07, Rychnov nemocnice 12:02, 14:02, 16:02, 18:09. Typed Pardubice :10 with the stops and 107 min of the CAR - TOUR 16:10, and Rychnov :02 with the Transdev 16:02 (113 min), so 2 buses keep time (the Transdev 14:07 takes 118 min, the CAR - TOUR 14:02 back 117). The 17:02 Rychnov - Borohrádek short trip follows a 661208 arrival (16:57): single, a sentence.

- **200**, every 120, 2 buses, window 15:30-17:30
  - Pardubice, Hlavní nádraží → Rychnov nad Kněžnou, nemocnice: ok; slots 16:10, real 16:10; exact / within 3 / all 3 / 4 / 6; 107 min; typed 69
  - Rychnov nad Kněžnou, nemocnice → Pardubice, Hlavní nádraží: ok; slots 16:02, real 16:02; exact / within 3 / all 5 / 5 / 6; 113 min; typed 61

### 603 Pardubice-Sezemice-Rokytno-Býšť-Vysoké Chvojno-Holice

Through running with 680 (see Buses that change line). The afternoon is three bus sequences, read from the minutes: each leaves Pardubice for Býšť or its villages, comes back to Sezemice, runs the 680 loop, then returns to Pardubice. Each sequence is its own Simutrans line every 480 with every leg at its real minute (one bus each); the trunk has no repeating minute (Pardubice 12:22, 13:47, 14:50, 15:20, 16:18, 17:22, 18:22) and an hourly approximation failed Step 4 on all four legs. Step 4 FEWER on several legs: a circuit leg holds one slot and the trips of the other two sequences read on the same pair of stops. Passing check: no flag after the three sequences. The 680 short loops go out to Počaply, Chalupy and back to Sezemice, zámostí, so zámostí is twice in their stop list (real). In "603 + 680 Býšť" the bus arrives at Sezemice, pošta (13:35) and leaves from Havlíčkova (13:40), one stop on: the stop list shows the gap. Each circuit closes with an empty run (no stops): Sezemice -> Pardubice after 18:55, Holice -> Sezemice after 18:05, Holice -> Pardubice after 16:13.

- **603 + 680**, every 480, 1 bus, window 13:40-19:10
  - Pardubice, Hlavní nádraží → Vysoké Chvojno, Soběslavova: ok; slots 13:47, real 13:47 17:22; exact / within 3 / all 1 / 1 / 3; 57 min; typed 286
  - Vysoké Chvojno, Soběslavova → Sezemice, pošta: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 1 / 2; 32 min; typed 354
  - Sezemice, pošta → Sezemice, pošta: ok; slots 15:35, real 15:35; exact / within 3 / all 1 / 1 / 2; 23 min; typed 394
  - Sezemice, pošta → Pardubice, Hlavní nádraží: ok; slots 16:03, real 16:03 16:24; exact / within 3 / all 1 / 1 / 6; 15 min; typed 422
  - Pardubice, Hlavní nádraží → Býšť, Bělečko: ok; slots 16:18, real 16:18; exact / within 3 / all 1 / 1 / 1; 50 min; typed 437
  - Býšť, Bělečko → Sezemice, pošta: ok; slots 17:08, real 15:48 17:08; exact / within 3 / all 1 / 1 / 3; 22 min; typed 7
  - Sezemice, pošta → Sezemice, zámostí: ok; slots 17:42, real 15:35 17:42; exact / within 3 / all 1 / 1 / 2; 17 min; typed 41
  - Sezemice, zámostí → Pardubice, Hlavní nádraží: ok; slots 18:05, real 18:05; exact / within 3 / all 1 / 1 / 2; 11 min; typed 64
  - Pardubice, Hlavní nádraží → Býšť, hostinec: FEWER; slots 18:22, real 13:47 14:50 15:20 16:18 18:22; exact / within 3 / all 1 / 1 / 7; 31 min; typed 81
  - Býšť, hostinec → Sezemice, pošta: FEWER; slots 18:55, real 14:12 15:04 15:58 17:14 18:55; exact / within 3 / all 1 / 1 / 12; 15 min; typed 114
  - Sezemice, pošta → Pardubice, Hlavní nádraží: not timed (empty, no stops on the way)
- **603 + 680 Bukovina**, every 480, 1 bus, window 12:45-18:05
  - Sezemice, pošta → Sezemice, zámostí: ok; slots 12:50, real 12:50 13:40; exact / within 3 / all 1 / 1 / 5; 18 min; typed 229
  - Sezemice, zámostí → Bukovina nad Labem: ok; slots 13:10, real 13:10; exact / within 3 / all 1 / 1 / 1; 15 min; typed 249
  - Bukovina nad Labem → Sezemice, pošta: ok; slots 13:27, real 13:27; exact / within 3 / all 1 / 1 / 1; 12 min; typed 266
  - Sezemice, pošta → Sezemice, pošta: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 3; 26 min; typed 279
  - Sezemice, pošta → Pardubice, Hlavní nádraží: ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 2; 18 min; typed 309
  - Pardubice, Hlavní nádraží → Býšť, Bělečko: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 1; 47 min; typed 349
  - Býšť, Bělečko → Pardubice, Hlavní nádraží: ok; slots 15:48, real 15:48; exact / within 3 / all 1 / 1 / 1; 53 min; typed 407
  - Pardubice, Hlavní nádraží → Holice, autobusové nádraží: ok; slots 17:22, real 17:22; exact / within 3 / all 1 / 1 / 1; 43 min; typed 21
  - Holice, autobusové nádraží → Sezemice, pošta: not timed (empty, no stops on the way)
- **603 + 680 Býšť**, every 480, 1 bus, window 12:20-16:15
  - Pardubice, Hlavní nádraží → Býšť, škola: FEWER; slots 12:22, real 12:22 13:47 15:20; exact / within 3 / all 1 / 1 / 5; 36 min; typed 201
  - Býšť, škola → Sezemice, pošta: FEWER; slots 13:12, real 13:12 14:11 15:03 15:53; exact / within 3 / all 1 / 1 / 8; 23 min; typed 251
  - Sezemice, Havlíčkova → Býšť, škola: ok; slots 13:40, real 12:38 13:40; exact / within 3 / all 1 / 1 / 2; 28 min; typed 279
  - Býšť, škola → Sezemice, Havlíčkova: ok; slots 14:11, real 14:11 15:03; exact / within 3 / all 1 / 1 / 2; 25 min; typed 310
  - Sezemice, Havlíčkova → Sezemice, zámostí: FEWER; slots 14:40, real 12:51 14:40 15:36; exact / within 3 / all 1 / 1 / 4; 19 min; typed 339
  - Sezemice, zámostí → Pardubice, Hlavní nádraží: ok; slots 15:07, real 14:12 15:07; exact / within 3 / all 1 / 1 / 7; 12 min; typed 366
  - Pardubice, Hlavní nádraží → Holice, autobusové nádraží: ok; slots 15:20, real 15:20; exact / within 3 / all 1 / 1 / 1; 53 min; typed 379
  - Holice, autobusové nádraží → Pardubice, Hlavní nádraží: not timed (empty, no stops on the way)

### 680 Sezemice-Veská-Počaply-Sezemice

On the card of 603: every 680 afternoon trip (12:50, 13:40, 14:40, 15:35, 17:42) is between two 603 trips of the same bus.


### 608 Pardubice-Hrochův Týnec-Rosice-Chrast

Pardubice :10 hourly 13:10-16:10 and 18:10, Chrast :50 (12:50, 13:50, 14:50, 16:52). The odd-hour buses go on at Chrast as 782 (CAR - TOUR, Chrudimsko) to Uhersko and back: 608 arr 14:05 / 782 14:08, 16:11 / 16:15, back 782 15:46 and 17:41; also 608 19:02 / 782 19:02 (to Chroustovice) and 782 13:43 / 608 13:50 (783 and 785 also arrive or leave then). By the through rule 608 + 782 is drawn here (608 has more stops), with 620782 in scope as partner of Chrudimsko. "608" every 120: the even-hour trips Pardubice 14:10, 16:10, 18:10 and Chrast 12:50, 14:50, 16:52, exact, 2 buses. "608 + 782" every 480: Pardubice 13:10 and 15:10, 782 14:08 / 16:15 to Uhersko and 15:15 / 17:13 back, empty to Pardubice, all exact, 2 buses. Off the pattern: Chrast 13:50 and 19:10. Path check: the 16:10 also goes through Rosice, škola and pošta (on the card).

- **608**, every 120, 2 buses, window 15:30-17:30
  - Pardubice, Hlavní nádraží → Chrast, náměstí: ok; slots 16:10, real 16:10; exact / within 3 / all 4 / 4 / 8; 57 min; typed 69
  - Chrast, náměstí → Pardubice, Hlavní nádraží: ok; slots 16:50, real 16:52; exact / within 3 / all 2 / 5 / 10; 58 min; typed 109
- **608 + 782**, every 480, 2 buses, window 13:00-17:50
  - Pardubice, Hlavní nádraží → Chrast, náměstí: ok; slots 13:10 15:10, real 13:10 15:10; exact / within 3 / all 2 / 2 / 4; 55 min; typed 249 369
  - Chrast, náměstí → Uhersko, železniční stanice: ok; slots 14:08 16:15, real 14:08 16:15; exact / within 3 / all 2 / 3 / 5; 33 min; typed 307 434
  - Uhersko, železniční stanice → Chrast, náměstí: ok; slots 15:15 17:13, real 15:15 17:13; exact / within 3 / all 3 / 3 / 5; 28 min; typed 12 374
  - Chrast, náměstí → Pardubice, Hlavní nádraží: not timed (empty, no stops on the way)

### 782 Chrast-Chroustovice-Uhersko

On the card of 608: its Uhersko round (14:08, 15:15, 16:15, 17:13) is run by the 608 buses; its other trips (Chrast 12:40, 15:21, 19:02, Chroustovice 12:30, 13:22, Rosice 15:36) stay on the Chrudimsko sheet.


### 609 Pardubice-Dašice-Horní Jelení

Out of Pardubice hourly at :35 (12:35-16:35 and 18:37; 14:40 five late), back from Horní Jelení every 120 (12:40, 14:38, 16:32, 18:32). Of the even-hour trips only 14:40 and 16:35 reach Horní Jelení, 12:35 and 18:37 end at Jaroslav; back, 12:40 and 14:38 are 8 and 6 min off :32 (all on the card). The odd-hour buses go on at Jaroslav / Ostřetín as 611 to Holice (14:27 / 14:29, 16:24 / 16:25; morning 611 -> 609 5:08 / 5:09, 5:34 / 5:35). "609" every 120 even hours with the stops of the typed 16:35 (through Lány u Dašic), 2 buses. "609 + 611" every 120 odd hours: Pardubice -> Ostřetín, motorest, on as 611 to Holice, empty back, 1 bus. Dašice, Mrazírny (only the 14:40 out and the 16:27 short trip) is a coverage exception. Passing check ONE WAY: the Dašice short trips 13:40 and 16:27, and 12:40 and 14:40.

- **609**, every 120, 2 buses, window 15:30-17:30
  - Pardubice, Hlavní nádraží → Horní Jelení, náměstí: ok; slots 16:35, real 16:35; exact / within 3 / all 1 / 4 / 6; 58 min; typed 94
  - Horní Jelení, náměstí → Pardubice, Hlavní nádraží: ok; slots 16:32, real 16:32; exact / within 3 / all 3 / 3 / 5; 53 min; typed 91
- **609 + 611**, every 120, 1 bus, window 15:30-17:30
  - Pardubice, Hlavní nádraží → Ostřetín, Vysoká u Holic, motorest: ok; slots 15:35, real 15:35; exact / within 3 / all 2 / 2 / 6; 49 min; typed 34
  - Ostřetín, Vysoká u Holic, motorest → Holice, autobusové nádraží: ok; slots 16:25, real 16:25; exact / within 3 / all 1 / 1 / 1; 9 min; typed 84
  - Holice, autobusové nádraží → Pardubice, Hlavní nádraží: not timed (empty, no stops on the way)

### 610 Pardubice-Sezemice-Holice-Horní Jelení

Real 610, 12:30-18:40: Pardubice to Holice 12:32, 13:32, 14:32, 17:07, to Horní Jelení 13:02, 15:02, 15:32, 16:32, 17:37, 18:37; Holice to Pardubice 13:47, 14:17, 15:49, 16:20, 16:50; Horní Jelení to Pardubice 12:30, 14:30, 18:04. No minute repeats per end. Each real trip is typed at most once: (1) "610 + 613 + 611" every 480, one bus chain read from the minutes: 12:32 to Holice, 613 13:15 / 13:30, Holice 13:47, Pardubice 14:32, 611 to Vysoké Mýto 15:16 / 15:46 (the bus arrives 15:13), Holice 16:20 to Pardubice; (2) "610 Horní Jelení" every 480 with the real 13:02, 15:02 and 12:30, 14:30, 2 buses; (3) "610 + 615" every 480: 16:32 and 18:37 to Horní Jelení, on as 615 at 17:34 and 19:35 to Holice (610 arr 17:30, 19:30), empty back, 1 bus (run time typed 56, the real 58 and 53). All exact. Off the pattern: 13:32, 15:32, 17:07, 17:37 out, 14:17, 15:49, 16:50, 18:04 back (passing check EACH WAY at Sezemice, zámostí lists them); their stops are on these lines. The 15:32 -> 615 16:31 to Choceň -> 17:30 back -> 610 18:04 is one closed round a day, a sentence. Path check: the 18:37 goes through Havlíčkova and Časy, the line through pošta (on the card).

- **610 + 613 + 611**, every 480, 1 bus, window 12:30-17:00
  - Pardubice, Hlavní nádraží → Holice, autobusové nádraží: FEWER; slots 12:32, real 12:32 13:02 13:32; exact / within 3 / all 1 / 1 / 11; 41 min; typed 211
  - Holice, autobusové nádraží → Poběžovice u Holic, točna: FEWER; slots 13:15, real 13:15 14:18 15:22 16:20; exact / within 3 / all 1 / 1 / 8; 11 min; typed 254
  - Poběžovice u Holic, točna → Holice, autobusové nádraží: FEWER; slots 13:30, real 13:30 14:35 15:33 16:35; exact / within 3 / all 1 / 1 / 9; 9 min; typed 269
  - Holice, autobusové nádraží → Pardubice, Hlavní nádraží: FEWER; slots 13:47, real 12:47 13:47 14:17 14:47; exact / within 3 / all 2 / 2 / 11; 39 min; typed 286
  - Pardubice, Hlavní nádraží → Holice, autobusové nádraží: FEWER; slots 14:32, real 14:32 15:02 15:32 16:32; exact / within 3 / all 1 / 2 / 10; 41 min; typed 331
  - Holice, autobusové nádraží → Vysoké Mýto, autobusové nádraží: ok; slots 15:16, real 15:16; exact / within 3 / all 1 / 1 / 1; 27 min; typed 375
  - Vysoké Mýto, autobusové nádraží → Holice, autobusové nádraží: ok; slots 15:46, real 15:46; exact / within 3 / all 1 / 1 / 1; 28 min; typed 405
  - Holice, autobusové nádraží → Pardubice, Hlavní nádraží: FEWER; slots 16:20, real 15:49 16:20 16:50; exact / within 3 / all 1 / 1 / 7; 36 min; typed 439
- **610 Horní Jelení**, every 480, 2 buses, window 12:30-15:30
  - Pardubice, Hlavní nádraží → Horní Jelení, náměstí: ok; slots 13:02 15:02, real 13:02 15:02; exact / within 3 / all 2 / 2 / 6; 58 min; typed 241 361
  - Horní Jelení, náměstí → Pardubice, Hlavní nádraží: ok; slots 12:30 14:30, real 12:30 14:30; exact / within 3 / all 2 / 2 / 8; 56 min; typed 209 329
- **610 + 615**, every 480, 1 bus, window 16:30-19:50
  - Pardubice, Hlavní nádraží → Horní Jelení, náměstí: FEWER; slots 16:32 18:37, real 16:32 17:37 18:37 19:40; exact / within 3 / all 2 / 2 / 6; 56 min; typed 96 451
  - Horní Jelení, náměstí → Holice, autobusové nádraží: ok; slots 17:34 19:35, real 17:34 19:35; exact / within 3 / all 2 / 2 / 9; 13 min; typed 33 154
  - Holice, autobusové nádraží → Pardubice, Hlavní nádraží: not timed (empty, no stops on the way)

### 611 Holice-Vysoké Mýto

On the cards of 610 (Holice 15:16 to Vysoké Mýto, 15:46 back, run by the 610 bus that arrives at 15:13) and 609 (Jaroslav 14:29 and Ostřetín 16:25 to Holice).


### 612 Holice-Borohrádek-Horní Jelení

One afternoon bus: 13:46 Holice -> Horní Jelení through Čermná (the only service of Čermná, Zdelov and Borohrádek, škola), 15:00 back as 615, 15:46 to Borohrádek, železniční stanice, 16:22 back. The 612 -> 615 change (14:55 / 15:00) is once a day, but it is this bus's own way back and costs nothing: one circuit every 480, all exact.

- **612 + 615**, every 480, 1 bus, window 15:30-17:30
  - Holice, autobusové nádraží → Horní Jelení, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 69 min; typed 285. Stands for the real 13:46
  - Horní Jelení, náměstí → Holice, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 14 min; typed 359. Stands for the real 15:00
  - Holice, autobusové nádraží → Borohrádek, železniční stanice: ok; slots 15:46, real 15:46; exact / within 3 / all 1 / 1 / 2; 25 min; typed 405
  - Borohrádek, železniční stanice → Holice, autobusové nádraží: ok; slots 16:22, real 16:22; exact / within 3 / all 1 / 1 / 2; 21 min; typed 441

### 613 Holice-Poběžovice u Holic

Holice 13:15, 14:18, 15:22, 16:20, 17:18, Poběžovice 13:30, 14:35, 15:33, 16:35, 17:35. The 13:15 round is on "610 + 613 + 611"; the other four are one line every 480 at their real minutes, 1 bus (0-min turn at 15:33 as in the timetable). 650 fits some rounds too (650 15:13 / 613 15:22, 613 15:42 / 650 15:45): no line pairs with 613 in three rounds once the 610 chain is taken. Path check: the 15:33 serves Podlesí and Pod Homolí, the line follows the trips back that skip them.

- **613**, every 480, 1 bus, window 14:15-17:45
  - Holice, autobusové nádraží → Poběžovice u Holic, točna: ok; slots 14:18 15:22 16:20 17:18, real 14:18 15:22 16:20 17:18; exact / within 3 / all 4 / 5 / 8; 11 min; typed 17 317 381 439
  - Poběžovice u Holic, točna → Holice, autobusové nádraží: ok; slots 14:35 15:33 16:35 17:35, real 14:35 15:33 16:35 17:35; exact / within 3 / all 4 / 5 / 9; 7 min; typed 34 334 392 454

### 614 Radhošť,Sedlíšťka-Radhošť-Horní Jelení

Two versions of 650614 are valid on the same dates; 9490.zip runs both afternoon rounds every workday, 31.zip the second one on Tuesdays only (to Radhošť): 9490.zip is read (config.jdf.prefer_inner). One bus 14:02-16:13 from Horní Jelení: Sedlíšťka and back (14:02, 14:26 with an 11-min run and a 0-min turn), Jaroslav and back (15:58, 16:06). One circuit every 480, exact (every 240 would add 18:02 / 18:26). The bus comes as 610 (14:00) and leaves as 609 (14:38): single pairs, sentences.

- **614**, every 480, 1 bus, window 15:30-17:30
  - Horní Jelení, náměstí → Radhošť, Sedlíšťka: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 24 min; typed 301. Stands for the real 14:02
  - Radhošť, Sedlíšťka → Horní Jelení, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 11 min; typed 325. Stands for the real 14:26
  - Horní Jelení, náměstí → Jaroslav, náves: ok; slots 15:58, real 15:58; exact / within 3 / all 1 / 1 / 2; 7 min; typed 417
  - Jaroslav, náves → Horní Jelení, náměstí: ok; slots 16:06, real 16:06; exact / within 3 / all 1 / 1 / 4; 7 min; typed 425

### 615 Holice-Horní Jelení-Choceň

Holice 12:50, 14:45, Choceň 13:45, 15:35, 17:30 (ends at Horní Jelení). Every 120 at the exact 14:45 / 15:35, 1 bus, window 13:40-15:40 (in the automatic window 15:30-17:30 the 16:45 slot has no real trip: approximate there). The Horní Jelení short trips are buses of 610, 609 and 612 changing number: off the pattern. Passing check ONE WAY at Horní Jelení: those trips.

- **615**, every 120, 1 bus, window 13:40-15:40
  - Holice, autobusové nádraží → Choceň, železniční stanice: ok; slots 14:45, real 14:45; exact / within 3 / all 2 / 2 / 4; 40 min; typed 104
  - Choceň, železniční stanice → Holice, autobusové nádraží: ok; slots 15:35, real 13:45 15:35; exact / within 3 / all 1 / 1 / 6; 44 min; typed 34

### 616 Holice-Uhersko-Trusnov

Holice 13:20, 14:50 to Trusnov and 15:23, 13:50 back: every 90, 1 bus, exact 14:50 / 15:23 (13:50 three off). Out as the 14:50 (through Roveňsko, which only the outbound trips serve). Čeradice (12:20 / 13:03) has no other service: own line every 480, exact. Uhersko, železniční stanice: one trip starts there (13:18); 620782 (Chrudimsko) serves it all afternoon: coverage exception.

- **616**, every 90, 1 bus, window 13:00-15:00
  - Holice, autobusové nádraží → Trusnov: ok; slots 13:20 14:50, real 13:20 14:50; exact / within 3 / all 2 / 2 / 5; 30 min; typed 19
  - Trusnov → Holice, autobusové nádraží: ok; slots 13:53, real 13:50; exact / within 3 / all 1 / 2 / 3; 21 min; typed 52
- **616 Čeradice**, every 480, 1 bus, window 13:00-15:00
  - Holice, autobusové nádraží → Moravany, Čeradice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 40 min; typed 199. Stands for the real 12:20
  - Moravany, Čeradice → Holice, autobusové nádraží: ok; slots 13:03, real 13:03; exact / within 3 / all 1 / 1 / 2; 26 min; typed 242

### 650 Dašice-Holice-Býšť-Hradec Králové

Holice 12:45, 14:45, 15:45 (13:45 to Býšť, Koliba), Hradec Králové 14:25, 15:35, 16:25; Dašice trips 12:25 and 18:25 from Hradec Králové. Hourly :45 / :25, 3 buses. Both legs EMPTY in the window (no 16:45 / 17:25): approximate. Stops as the typed 15:45 (Holice, ZŠ and Nový Hradec Králové included; the 14:45 skips Nový Hradec Králové); the Bělečko round of the 12:45 is on 603. The 650 -> 609 at Dašice (13:35 / 13:40) is single. Passing check ONE WAY at Holice: the Býšť and Dašice short trips, the 15:35 and the 18:35.

- **650**, every 60, 3 buses, window 15:30-17:30
  - Holice, autobusové nádraží → Hradec Králové, Terminál HD: EMPTY; slots 15:45 16:45(-), real 15:45; exact / within 3 / all 3 / 3 / 7; 53 min; typed 44
  - Hradec Králové, Terminál HD → Holice, autobusové nádraží: EMPTY; slots 16:25 17:25(-), real 15:35 16:25; exact / within 3 / all 5 / 5 / 7; 48 min; typed 24

### 602 Pardubice-Stéblová-Staré Ždánice-Osice-Dobřenice

Through running with 635 (see Buses that change line). One bus runs 11:45-17:39: Dobřenice twice (11:45 / 12:33, 13:40 / 14:35), then Pardubice 15:16 -> Syrovátka, on as 635 to Rohovládova Bělá (15:57), back 16:48 as 635, on from Syrovátka 17:00 as 602. One circuit every 480, all exact (rt from each real trip; 0-1 min turns as in the timetable). Step 4 FEWER on Pardubice -> Syrovátka: the Dobřenice trips pass Syrovátka and read on that pair too; the 17:10 (a second bus that ends at Rohovládova Bělá as 635) is off the pattern. The 18:45 Stéblová short trip is off the pattern; its stops are on the line.

- **602 + 635**, every 480, 1 bus, window 11:40-17:40
  - Pardubice, Hlavní nádraží → Dobřenice, bytovky: ok; slots 11:45, real 11:45; exact / within 3 / all 1 / 1 / 1; 46 min; typed 164
  - Dobřenice, bytovky → Pardubice, Hlavní nádraží: ok; slots 12:33, real 12:33; exact / within 3 / all 1 / 1 / 1; 49 min; typed 212
  - Pardubice, Hlavní nádraží → Dobřenice, bytovky: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 1; 54 min; typed 279
  - Dobřenice, bytovky → Pardubice, Hlavní nádraží: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 39 min; typed 334
  - Pardubice, Hlavní nádraží → Syrovátka, železniční stanice Dobřenice: FEWER; slots 15:16, real 11:45 13:40 15:16 17:10; exact / within 3 / all 1 / 1 / 5; 40 min; typed 375
  - Syrovátka, železniční stanice Dobřenice → Rohovládova Bělá, BUS terminál: ok; slots 15:57, real 15:12 15:57; exact / within 3 / all 1 / 1 / 4; 13 min; typed 416
  - Rohovládova Bělá, BUS terminál → Syrovátka, železniční stanice Dobřenice: ok; slots 16:48, real 15:00 16:48; exact / within 3 / all 1 / 1 / 3; 11 min; typed 467
  - Syrovátka, železniční stanice Dobřenice → Pardubice, Hlavní nádraží: ok; slots 17:00, real 12:37 17:00; exact / within 3 / all 1 / 1 / 4; 39 min; typed 479

### 635 Přelouč-Lázně Bohdaneč-Přelovice-Rohovládova Bělá-Dobřenice-Syrovátka

One bus at midday: Lázně Bohdaneč 12:40 -> Dobřenice, škola, 13:16 back, 14:36 -> Syrovátka, 15:12 -> Rohovládova Bělá (0-min turn). Neratov, Kasalice and Pravy have only this line. Every 480, exact, then empty back to Lázně Bohdaneč (no real trip; the real bus goes on as 628 at 15:48, 23 min later, a single pair). The other 635 trips are 602 buses: on the card of 602.

- **635**, every 480, 1 bus, window 12:30-15:30
  - Lázně Bohdaneč, autobusové nádraží → Dobřenice, škola: ok; slots 12:40, real 12:40 14:36; exact / within 3 / all 1 / 1 / 3; 35 min; typed 219
  - Dobřenice, škola → Lázně Bohdaneč, autobusové nádraží: ok; slots 13:16, real 13:16; exact / within 3 / all 1 / 1 / 1; 34 min; typed 255
  - Lázně Bohdaneč, autobusové nádraží → Syrovátka, železniční stanice Dobřenice: ok; slots 14:36, real 14:36; exact / within 3 / all 1 / 1 / 2; 36 min; typed 335
  - Syrovátka, železniční stanice Dobřenice → Rohovládova Bělá, BUS terminál: ok; slots 15:12, real 15:12; exact / within 3 / all 1 / 1 / 4; 13 min; typed 371
  - Rohovládova Bělá, BUS terminál → Lázně Bohdaneč, autobusové nádraží: not timed (empty, no stops on the way)

### 605 Pardubice-Choltice-Heřmanův Městec-Sovolusky

Pardubice 13:05, 14:37, 17:15 to Sovolusky, 15:40 to Heřmanův Městec; back 12:50, 14:32 from Heřmanův Městec, 14:03, 16:38 from Sovolusky; Choltice shorts 15:47, 16:16, 16:35. One bus runs 14:37 -> Sovolusky, 15:47 -> Choltice, 16:16 -> Sovolusky, 16:38 -> Pardubice and leaves again at 17:15: every 160 (17:17 against the real 17:15), exact in the window. The Heřmanův Městec road (Stojice only there) is its own line every 240 with the real 15:40 out and 12:50 back (the only trip back through Teplého). The 14:32 and 16:35 from Heřmanův Městec, nádraží are run by 650604 buses from Pardubice (Chrudimsko): 604 arr 14:30 / 605 14:32, 16:30 / 16:35, every second hour. By the through rule one line, on the sheet of the part with more stops: 605 has 22 + 9 = 31 stops, 604 14 + 14 = 28, so "604 + 605" is here (650604 in scope as partner of Chrudimsko): Pardubice 13:54 and 15:54 as 604, on as 605 at 14:32 to Pardubice and 16:35 to Choltice, then empty to Pardubice; every 480, all exact, 1 bus. The 13:51 Svojšice shuttle is a 627 bus: on 627.

- **605**, every 160, 1 bus, window 14:30-17:15
  - Pardubice, Hlavní nádraží → Sovolusky: ok; slots 14:37, real 14:37; exact / within 3 / all 1 / 2 / 5; 66 min; typed 16
  - Sovolusky → Choltice, náměstí: ok; slots 15:47, real 15:47 16:38; exact / within 3 / all 1 / 1 / 5; 12 min; typed 86
  - Choltice, náměstí → Sovolusky: ok; slots 16:16, real 15:13 16:16; exact / within 3 / all 1 / 1 / 6; 13 min; typed 115
  - Sovolusky → Pardubice, Hlavní nádraží: ok; slots 16:38, real 16:38; exact / within 3 / all 1 / 1 / 4; 35 min; typed 137
- **605 Heřmanův Městec**, every 240, 1 bus, window 12:40-16:40
  - Pardubice, Hlavní nádraží → Heřmanův Městec, náměstí: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 3; 57 min; typed 159
  - Heřmanův Městec, náměstí → Pardubice, Hlavní nádraží: ok; slots 12:50, real 12:50; exact / within 3 / all 1 / 1 / 2; 55 min; typed 229
- **604 + 605**, every 480, 1 bus, window 13:50-17:15
  - Pardubice, Hlavní nádraží → Heřmanův Městec, nádraží: ok; slots 13:54, real 13:54 14:54; exact / within 3 / all 1 / 1 / 6; 36 min; typed 293
  - Heřmanův Městec, nádraží → Pardubice, Hlavní nádraží: ok; slots 14:32, real 14:32; exact / within 3 / all 1 / 1 / 3; 58 min; typed 331
  - Pardubice, Hlavní nádraží → Heřmanův Městec, nádraží: ok; slots 15:54, real 15:54; exact / within 3 / all 1 / 1 / 5; 36 min; typed 413
  - Heřmanův Městec, nádraží → Choltice, náměstí: ok; slots 16:35, real 14:32 16:35; exact / within 3 / all 1 / 2 / 4; 14 min; typed 454
  - Choltice, náměstí → Pardubice, Hlavní nádraží: not timed (empty, no stops on the way)

### 604 Pardubice-Heřmanův Městec-Prachovice-Seč-Třemošnice-Běstvina

On the cards of 605 ("604 + 605": Pardubice 13:54 and 15:54) and 627 (Heřmanův Městec 18:02). Its other trips stay on the Chrudimsko sheet; their stops that no line here runs are coverage exceptions. Passing check EACH WAY at Třibřichy, hostinec lists those Chrudimsko trips: not modelled here by design.


### 607 Chlumec nad Cidlinou-Rohovládova Bělá-Lázně Bohdaneč-Pardubice

One IREDO line run by UMBRELLA (650607) and BusLine KHK (611607); trip numbers repeat across the two licences, so trips are named by licence and number. Pardubice :10-:13 (14:10, 15:10, 16:13, 17:13), Chlumec :45 (12:45, 14:45, 15:45, 16:45 to Rohovládova Bělá, 17:45). Hourly, 3 buses; the way back is read at Rohovládova Bělá, so the 16:45 that ends there counts (branch check ok: the bus runs the whole way every hour, on the card). Out through Křičeň and Bukovka, Habřinka as the 17:13 (only some trips go there). Navaznosti M: 611607 trip 2 (Pardubice 6:00) runs on at Chlumec as 611151 to Nový Bydžov (7:10): morning, once, a sentence.

- **607**, every 60, 3 buses, window 15:30-17:30
  - Pardubice, Hlavní nádraží → Chlumec nad Cidlinou, železniční stanice: ok; slots 16:10 17:10, real 16:13 17:13; exact / within 3 / all 2 / 6 / 9; 66 min; typed 9
  - Chlumec nad Cidlinou, železniční stanice → Pardubice, Hlavní nádraží: ok; slots 15:45 16:45, real 15:45 16:45; exact / within 3 / all 6 / 6 / 10; 65 min; typed 44

### 620 Přelouč-Lázně Bohdaneč-Dolany-Staré Ždánice-Hradec Králové

Přelouč 12:40, 14:33, 15:25, 16:40, 18:30; Hradec Králové 12:35, 14:40, 15:45, 16:40, 18:45: no repeating minute. Hourly at :40 from both ends, 2 buses; both legs EMPTY in the window: approximate. Out through Mělice and Lohenice (only the 15:25 and 16:40), back through Břehy and Přelovice, hájovna. The short trips 13:38 (from Jaselská, timed at the bus station 13:44) / 14:23 to Lázně Bohdaneč and back carry Živanice, Dědek: own line every 480, exact. Path check: the 14:33 counted on the 14:40 goes through Břehy and Přelovice (on the card). Přelovice itself is on 635. Passing check ONE WAY at the railway station: the Mělice shuttle (14:10 / 14:21) and the 15:25, 15:45 and 18:30, off the pattern; Mělice and Lohenice are on the line out.

- **620**, every 60, 2 buses, window 14:10-16:10
  - Přelouč, autobusové nádraží → Hradec Králové, Terminál HD: EMPTY; slots 14:40 15:40(-), real 14:41 15:25; exact / within 3 / all 2 / 3 / 8; 56 min; typed 39
  - Hradec Králové, Terminál HD → Přelouč, autobusové nádraží: EMPTY; slots 14:40 15:40(-), real 14:40 15:45; exact / within 3 / all 2 / 2 / 9; 54 min; typed 39
- **620 Lázně Bohdaneč**, every 480, 1 bus, window 13:30-14:45
  - Přelouč, autobusové nádraží → Lázně Bohdaneč, autobusové nádraží: ok; slots 13:44, real 13:44 14:41; exact / within 3 / all 1 / 1 / 11; 15 min; typed 283
  - Lázně Bohdaneč, autobusové nádraží → Přelouč, autobusové nádraží: ok; slots 14:23, real 14:23; exact / within 3 / all 1 / 1 / 12; 19 min; typed 322

### 621 Přelouč-Kladruby n.L.-Hlavečník-Kladruby n.L.,Bílé Vchynice

From Přelouč 14:25, 16:25 to Bílé Vchynice and 15:21, 17:25 to Labské Chrčice; back 13:07, 15:07, 17:00 and 14:54, 16:12, 17:54. Passing check EACH WAY at the railway station: the lines start at the bus station, after the railway station, so the slot trips (14:25, 15:21) show there too; the others (16:25, 17:25, 18:25, 14:54, 17:00, 17:54) are off the pattern. Each end is its own line every 120 with 1 bus: Bílé Vchynice 14:32 from the bus station (the trip starts at Jaselská at 14:25) / 15:07, Labské Chrčice 15:23 from the bus station (the trip starts at the railway station at 15:21) / 16:12, so both circuits start where they end. Labské Chrčice has its window set to 15:15-17:15; in the automatic one the 14:12 slot has no trip (approximate there). Passing check ONE WAY at Kladruby, hřebčín: 14:54, 17:00, 17:25, 17:54 and the Řečany shorts, off the pattern. The Řečany - Selmice shuttles are run between 623 trips (621 14:18 / 623 14:24, 623 14:36 / 621 14:40; also 7:10 / 7:12, 20:54 / 20:55, 22:55 / 22:56): once each in the afternoon, sentences.

- **621 Bílé Vchynice**, every 120, 1 bus, window 13:40-15:40
  - Přelouč, autobusové nádraží → Kladruby nad Labem, Bílé Vchynice, točna: ok; slots 14:32, real 14:32; exact / within 3 / all 1 / 1 / 3; 33 min; typed 91
  - Kladruby nad Labem, Bílé Vchynice, točna → Přelouč, autobusové nádraží: ok; slots 15:07, real 15:07; exact / within 3 / all 2 / 2 / 4; 38 min; typed 6
- **621 Labské Chrčice**, every 120, 1 bus, window 15:15-17:15
  - Přelouč, autobusové nádraží → Labské Chrčice: ok; slots 15:23, real 15:23; exact / within 3 / all 1 / 1 / 4; 33 min; typed 22
  - Labské Chrčice → Přelouč, autobusové nádraží: ok; slots 16:12, real 16:12; exact / within 3 / all 1 / 1 / 3; 26 min; typed 71

### 622 Přelouč-Újezd u Přelouče-Chlumec n.Cidl.

Two buses in turn, read from the minutes: one runs Přelouč 12:40, Chlumec 13:40, Přelouč 14:46, the Káranice round from Chlumec (15:37 / 16:04; Nové Město, Stará Voda, Chudeřice only there) and Chlumec 16:40; the other Chlumec 12:40, Jaselská 13:40, Chlumec 14:40. Each is a circuit every 480 at the real minutes (the second closes with an empty run Přelouč -> Chlumec), 2 buses. No Chlumec 15:40 and no separate Káranice bus. Later only short trips to Újezd u Přelouče (15:46, 17:42), off the pattern.

- **622**, every 480, 1 bus, window 12:35-17:25
  - Přelouč, autobusové nádraží → Chlumec nad Cidlinou, železniční stanice: ok; slots 12:40, real 12:40; exact / within 3 / all 1 / 1 / 1; 43 min; typed 219
  - Chlumec nad Cidlinou, železniční stanice → Přelouč, autobusové nádraží: ok; slots 13:40, real 12:40 13:40; exact / within 3 / all 1 / 1 / 3; 42 min; typed 279
  - Přelouč, autobusové nádraží → Chlumec nad Cidlinou, železniční stanice: ok; slots 14:46, real 13:45 14:46; exact / within 3 / all 1 / 1 / 3; 41 min; typed 345
  - Chlumec nad Cidlinou, železniční stanice → Káranice, železniční stanice: ok; slots 15:37, real 15:37; exact / within 3 / all 1 / 1 / 1; 19 min; typed 396
  - Káranice, železniční stanice → Chlumec nad Cidlinou, železniční stanice: ok; slots 16:04, real 16:04; exact / within 3 / all 1 / 1 / 1; 21 min; typed 423
  - Chlumec nad Cidlinou, železniční stanice → Přelouč, autobusové nádraží: ok; slots 16:40, real 16:40; exact / within 3 / all 1 / 1 / 2; 42 min; typed 459
- **622 Jaselská**, every 480, 1 bus, window 12:35-15:25
  - Chlumec nad Cidlinou, železniční stanice → Přelouč, Jaselská: ok; slots 12:40, real 12:40 13:40; exact / within 3 / all 1 / 1 / 2; 46 min; typed 219
  - Přelouč, Jaselská → Chlumec nad Cidlinou, železniční stanice: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 2; 41 min; typed 279
  - Chlumec nad Cidlinou, železniční stanice → Přelouč, autobusové nádraží: ok; slots 14:40, real 14:40; exact / within 3 / all 2 / 2 / 2; 44 min; typed 339
  - Přelouč, autobusové nádraží → Chlumec nad Cidlinou, železniční stanice: not timed (empty, no stops on the way)

### 623 Řečany n.L.-Chvaletice-Zdechovice-Přelouč-Pardubice,Staré Čívice

One bus 12:00-16:57: Přelouč 12:00 -> Řečany, 12:43 -> Pardubice, Staré Čívice (industrial zone), 14:12 -> Řečany through Kojice, 15:30 -> Přelouč, 16:25 -> Chvaletice; Chvaletice 18:52 -> Přelouč. One circuit every 480 with the real minutes; the bus waits at Chvaletice until 18:52. Step 4 FEWER on Přelouč -> Chvaletice: 14:30 is the 14:12 passing Přelouč, 18:25 a second bus. Covers the shift-trip stops (Kokešov, Staré Čívice, Valy, Pardubická, Kojice, Trnávka, Chvaletice, elektrárna).

- **623**, every 480, 1 bus, window 12:00-19:20
  - Přelouč, železniční stanice → Řečany nad Labem, křižovatka: ok; slots 12:00, real 12:00 14:30; exact / within 3 / all 1 / 1 / 5; 33 min; typed 179
  - Řečany nad Labem, křižovatka → Pardubice, Staré Čívice, Průmyslová zóna: ok; slots 12:43, real 12:43; exact / within 3 / all 1 / 1 / 2; 59 min; typed 222
  - Pardubice, Staré Čívice, Průmyslová zóna → Řečany nad Labem, křižovatka: ok; slots 14:12, real 14:12; exact / within 3 / all 1 / 2 / 2; 73 min; typed 311
  - Řečany nad Labem, křižovatka → Přelouč, železniční stanice: ok; slots 15:30, real 12:43 15:30; exact / within 3 / all 2 / 2 / 4; 32 min; typed 389
  - Přelouč, železniční stanice → Chvaletice, u parkoviště: FEWER; slots 16:25, real 14:30 16:25 18:25; exact / within 3 / all 1 / 1 / 5; 32 min; typed 444
  - Chvaletice, u parkoviště → Přelouč, železniční stanice: ok; slots 18:52, real 18:52; exact / within 3 / all 1 / 1 / 2; 23 min; typed 111

### 625 Přelouč-Jankovice-Semtěš-Podhořany u Ronova n.D.-Lipoltice-Přelouč

From the railway station at :25 hourly from 15:23 one bus runs Podhořany and back, a loop (16:25), the loop the other way (17:25), Podhořany (18:25): every 180, exact (18:23 against 18:25). The other afternoon trips (Urbanice, Semtěš, Lipoltice and the two 624 rounds) fit one bus as a second circuit every 480, exact; the real buses share them differently (the Semtěš bus goes on as 624 at 15:00 and as 625 at 15:23). Urbanice, Litošice, Krasnice, Poběžovice u Přelouče and Jedousov, Loděnice are only on these trips. Off the pattern: 12:55 to Podhořany and the 14:22 long loop (stops on the lines).

- **625**, every 180, 1 bus, window 15:20-18:20
  - Přelouč, železniční stanice → Podhořany u Ronova, Nový Dvůr: ok; slots 15:23, real 15:23 17:25; exact / within 3 / all 1 / 2 / 9; 28 min; typed 142
  - Podhořany u Ronova, Nový Dvůr → Přelouč, železniční stanice: ok; slots 15:52, real 15:52 17:51; exact / within 3 / all 1 / 2 / 7; 22 min; typed 171
  - Přelouč, železniční stanice → Přelouč, železniční stanice: ok; slots 16:25, real 16:25; exact / within 3 / all 1 / 1 / 2; 44 min; typed 24
  - Přelouč, železniční stanice → Přelouč, železniční stanice: ok; slots 17:25, real 17:25; exact / within 3 / all 1 / 2 / 5; 53 min; typed 84
- **625 + 624**, every 480, 1 bus, window 12:50-16:00
  - Přelouč, železniční stanice → Urbanice: ok; slots 12:56, real 12:56; exact / within 3 / all 1 / 1 / 1; 21 min; typed 235
  - Urbanice → Přelouč, autobusové nádraží: ok; slots 13:17, real 13:17; exact / within 3 / all 1 / 1 / 1; 18 min; typed 256
  - Přelouč, autobusové nádraží → Brloh, Benešovice: ok; slots 13:50, real 13:50; exact / within 3 / all 1 / 1 / 2; 6 min; typed 289
  - Brloh, Benešovice → Přelouč, autobusové nádraží: ok; slots 13:57, real 13:57; exact / within 3 / all 1 / 1 / 2; 8 min; typed 296
  - Přelouč, autobusové nádraží → Semtěš, za křižovatkou: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 2 / 4; 24 min; typed 314
  - Semtěš, za křižovatkou → Přelouč, autobusové nádraží: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 2; 17 min; typed 339
  - Přelouč, autobusové nádraží → Valy, Veselská: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 1; 12 min; typed 359
  - Valy, Veselská → Přelouč, železniční stanice: ok; slots 15:12, real 15:12; exact / within 3 / all 1 / 1 / 1; 5 min; typed 371
  - Přelouč, železniční stanice → Lipoltice, stará hasičská zbrojnice: ok; slots 15:25, real 15:25; exact / within 3 / all 1 / 1 / 3; 16 min; typed 384
  - Lipoltice, stará hasičská zbrojnice → Přelouč, železniční stanice: ok; slots 15:42, real 15:42; exact / within 3 / all 1 / 1 / 2; 16 min; typed 401

### 624 Přelouč-Valy

On the card of 625: Brloh, Benešovice (13:50 / 13:57) and Valy (15:00 / 15:12) run between 625 trips; the 15:00 by the bus that came from Semtěš at 14:57 (625 -> 624 -> 625 at 14:57 / 15:00 and 15:17 / 15:23).


### 627 Přelouč-Jedousov-Choltice-Svinčany-Heřmanův Městec

One bus 12:28-18:34: Heřmanův Městec four times, Přelouč 13:35 -> Choltice, where it runs to Svojšice and back as 605 (13:51 / 14:00) and returns at 14:07, and after the 17:30 to Heřmanův Městec, nádraží (17:57) on at 18:02 as 650604 to Pardubice. Both changes are once a day and cost no bus (the same bus), so they are in the circuit, which closes with an empty run Pardubice -> Přelouč. Every 480, all exact. Step 4 FEWER on four legs: the Choltice legs count the Heřmanův Městec trips that pass Choltice.

- **627 + 605 + 604**, every 480, 1 bus, window 12:20-18:40
  - Přelouč, autobusové nádraží → Heřmanův Městec, náměstí: ok; slots 12:28, real 12:28; exact / within 3 / all 1 / 1 / 2; 30 min; typed 207
  - Heřmanův Městec, náměstí → Přelouč, autobusové nádraží: ok; slots 13:00, real 13:00; exact / within 3 / all 1 / 2 / 3; 33 min; typed 239
  - Přelouč, autobusové nádraží → Choltice, náměstí: FEWER; slots 13:35, real 12:28 13:35 14:26 16:01 17:30; exact / within 3 / all 1 / 1 / 11; 15 min; typed 274
  - Choltice, náměstí → Svojšice: FEWER; slots 13:51, real 12:20 13:51 15:13 16:17 17:46; exact / within 3 / all 1 / 1 / 7; 8 min; typed 290
  - Svojšice → Choltice, náměstí: FEWER; slots 14:00, real 13:00 14:00 14:40 16:43; exact / within 3 / all 1 / 1 / 7; 6 min; typed 299
  - Choltice, náměstí → Přelouč, autobusové nádraží: FEWER; slots 14:07, real 13:16 14:07 15:31 17:16; exact / within 3 / all 1 / 1 / 11; 14 min; typed 306
  - Přelouč, autobusové nádraží → Heřmanův Městec, náměstí: ok; slots 14:26, real 14:26; exact / within 3 / all 1 / 1 / 2; 39 min; typed 325
  - Heřmanův Městec, náměstí → Přelouč, autobusové nádraží: ok; slots 15:14, real 15:14; exact / within 3 / all 1 / 1 / 2; 34 min; typed 373
  - Přelouč, autobusové nádraží → Heřmanův Městec, náměstí: ok; slots 16:01, real 16:01; exact / within 3 / all 1 / 1 / 2; 30 min; typed 420
  - Heřmanův Městec, náměstí → Přelouč, autobusové nádraží: ok; slots 17:02, real 17:02; exact / within 3 / all 2 / 2 / 2; 28 min; typed 1
  - Přelouč, autobusové nádraží → Heřmanův Městec, nádraží: FEWER; slots 17:30, real 12:28 14:26 16:01 17:30; exact / within 3 / all 1 / 1 / 8; 27 min; typed 29
  - Heřmanův Městec, nádraží → Pardubice, Hlavní nádraží: FEWER; slots 18:02, real 13:02 15:05 16:32 18:02; exact / within 3 / all 1 / 1 / 11; 32 min; typed 61
  - Pardubice, Hlavní nádraží → Přelouč, autobusové nádraží: not timed (empty, no stops on the way)

### 628 Přelouč-Újezd u Přelouče-Strašov-Rohovládova Bělá

One bus 14:30-18:20 between Přelouč, Rohovládova Bělá and Sopřeč. Circuit every 180 from Rohovládova Bělá: 14:56, 15:20, 15:48 (Sopřeč), 16:07, 16:48, 17:22, all exact. Step 4 FEWER on the Sopřeč legs: the Přelouč trips pass Sopřeč too. Vlčí Habřina is on the 15:48 and 16:48. 635 -> 628 at Rohovládova Bělá (15:25 / 15:48) and the morning pairs are single.

- **628**, every 180, 1 bus, window 14:50-17:50
  - Rohovládova Bělá, BUS terminál → Přelouč, autobusové nádraží: ok; slots 14:56, real 14:56 16:48; exact / within 3 / all 1 / 1 / 8; 22 min; typed 115
  - Přelouč, autobusové nádraží → Rohovládova Bělá, BUS terminál: ok; slots 15:20, real 15:20 17:24; exact / within 3 / all 2 / 3 / 9; 23 min; typed 139
  - Rohovládova Bělá, BUS terminál → Sopřeč, socha svatého Václava: FEWER; slots 15:48, real 14:56 15:48 16:48; exact / within 3 / all 1 / 1 / 10; 17 min; typed 167
  - Sopřeč, socha svatého Václava → Rohovládova Bělá, BUS terminál: FEWER; slots 16:07, real 15:33 16:07 17:33; exact / within 3 / all 1 / 1 / 10; 10 min; typed 6
  - Rohovládova Bělá, BUS terminál → Přelouč, železniční stanice: ok; slots 16:48, real 14:56 16:48; exact / within 3 / all 1 / 1 / 8; 29 min; typed 47
  - Přelouč, železniční stanice → Rohovládova Bělá, BUS terminál: ok; slots 17:22, real 15:23 17:22; exact / within 3 / all 1 / 1 / 8; 21 min; typed 81

### 655101 Přelouč-Mělice-Lohenice-Štěpánov-Přelouč

Přelouč town line (ARRIVA), added to this sheet: the plan had it on the Pardubice city sheet, which does not carry it; Jihlavská, Kladenská škola, náměstí 17. listopadu and Čáslavská have no other line. One bus all day: hourly railway station :08 to Lipiny (13:08-19:08 exact), Lipiny :25 back (13:25, 15:25, 16:25; :33 at 12:33, 17:33, 18:33), :54 a round through the centre (14:54, 15:54, 16:54, 18:54). Every 60 with three legs, 1 bus. Lipiny EMPTY at 17:25 (real 17:33): approximate. Off the pattern: the Štěpánov, hřbitov and Mělice trips (passing check ONE WAY at the railway station).

- **MHD Přelouč**, every 60, 1 bus, window 15:30-17:30
  - Přelouč, železniční stanice → Přelouč, Lipiny: ok; slots 16:08 17:08, real 16:08 17:08; exact / within 3 / all 12 / 12 / 14; 14 min; typed 7
  - Přelouč, Lipiny → Přelouč, železniční stanice: EMPTY; slots 16:25 17:25(-), real 16:25; exact / within 3 / all 4 / 4 / 13; 14 min; typed 24
  - Přelouč, železniční stanice → Přelouč, železniční stanice: ok; slots 15:54 16:54, real 15:54 16:54; exact / within 3 / all 6 / 6 / 9; 12 min; typed 53

### 000174 Praha-Kraków-Chmilnik

Coach Praha - Hradec Králové - Pardubice - Poland - Ukraine (VOVA AD); its Czech end away from Praha is Pardubice, so it is on this sheet. The reader cuts its trips to Czechia: Pardubice 6:00 - Hradec Králové - Praha, Černý Most - Florenc 8:30, and Florenc 8:30 - Pardubice 11:10. No afternoon trip: every 480 at the real minutes, window 6:00-11:30, 1 coach (0-min turn at Florenc).

- **000174**, every 480, 1 bus, window 6:00-11:30
  - Pardubice, Hlavní nádraží → Praha, ÚAN Florenc: ok; slots 6:00, real 6:00; exact / within 3 / all 1 / 1 / 1; 150 min; typed 299
  - Praha, ÚAN Florenc → Pardubice, Hlavní nádraží: ok; slots 8:30, real 8:30; exact / within 3 / all 1 / 1 / 1; 160 min; typed 449

## Found in the data

- 000273 Charkov - Pardubice: in the version valid on 15 Dec (from 14 Jun 2026) no trip calls at Pardubice, Hradec Králové or Mladá Boleslav, although they are in its stop list; its Czech stops are Ostrava, Svinov, Olomouc, Brno and Praha (the reader cuts its two-day trips to the part in Czechia, customs points left out). By the coach rule it belongs to the sheet of its Czech end away from Praha (Ostrava). Not modelled here.
- 611607 and 661200 are in `scope.json` (from `structure.json`), but `cr-plan/data/dry-run-lines.tsv` lists them on Hradecko · Jičínsko and Rychnovsko.
- 650601, 650603, 650608, 650620, 650628 and 650635 have diversion versions that ended on 12 Dec; on 15 Dec every line runs its regular version.
- 650614 has two versions valid 13 Dec 2026 - 11 Dec 2027 (31.zip, 9490.zip); 9490.zip is read (every-workday trips).
- 81 trips list a stop twice in a row (the arrival and departure rows of a terminal); kept once.

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Vehicles: there is no vehicle record for these lines yet; every pairing above is read from the timetable alone.
- Guaranteed connections and timed hubs; stands.
- The sheet page: the buses and 06_render were not run.

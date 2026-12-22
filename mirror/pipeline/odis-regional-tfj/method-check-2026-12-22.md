# Method check, 22 Dec 2026: Frýdek-Místek, Třinec, Frýdecko · Těšínsko

The 15 Dec 2026 state (`states/2026-12-15/`) redesigned under the rules of 18, 19 and 22 Dec 2026 (`kb/rules/bus-sheets.md`: "Simplified cards", "Through or
switching", "Real frequency and real ends"). Lines: `authoring/lines_2026_12_22.py`; card texts: `authoring/notes_2026_12_22.py`. None of these lines is built in the
game (save export of 22 Dec: pre-fork lines 800xxx without times), so there is no old -> new list; 383 and 387 have an "In the game" entry.
Timetable: CIS JŘ export of 11 Dec 2026, Tue 15 Dec 2026. Every trip that leaves 11:30-20:30 runs on all of 14-18 Dec (checked per trip, 0 exceptions).

## How each line was decided
1. Trips of 12:00-20:00 by pair of ends; short variants on a longer line's road count as its departures.
2. Four or more trips each way: a plain interval (30, 40, 60, 80, 90, 120), at least the real number of departures and the nearest to it, at the minutes most trips keep, with no
   more buses than exact times need. Offsets were compared by total distance to the real departures for the same number of buses. A sparser interval that still covers the real number
   wins unless clearly fewer trips keep a slot within 10 minutes (next section; 734 by decision).
3. Three or fewer, and shift, works and school trips: every 480 with the real departures. Where one end has a departure less, the row is filled with the line's real
   departure at another hour of the day (same minute mod 480), named under To check as "real at 5:03", or with a plain way back.
4. A side line every 480 only for an end or a stop the main line does not serve (302 Tesco, 301 Řepiště, 351 Místek, 702 + 704, 745 Hnojník), for shift, works and school trips, or for a real peak bus
   (712, 750, 754).
5. Turns are 2 min or more, except where one bus really does it: 706 Kojkovice (15:59/16:00), 712 Tyra (17:08/17:08), 739 Horní Tošanovice (18:10/18:10), 743 Řeka (13:35/13:35),
   781 Šance (17:29/17:30), 788 Lísky (15:19/15:20): the same bus on both trips on the live map of 20 Oct 2026, or the only bus there. 724 turns at the cemetery in a minute, as the real bus did on 20 Oct.

## How dense
Real trips each way, then trips with a slot within 10 min at the best offsets of each interval (same number of buses unless said).

| Line | Real | Every 60 | Sparser | Typed |
|---|---|---|---|---|
| 345 | 6 / 6 | 7 of 12 | 80: 8 of 12 | 80 |
| 383 | 5 / 6 | 8 of 11 | 80: 7 of 11 | 80 |
| 308 Záhoří | 4 / 4 | 5 of 8, 105 min off in all | 120: 4 of 8, 135 min | 60 |
| 734 | 4 / 2 | 6 of 6 | 120: 3 of 6 | 120 |
| 985 (both lines) | 9 / 6 | 60 + 120: 5 buses | 90 + 120: 12 of 15 within 10 min, 4 buses | 90 + 120 |
| 752 | 4 / 2 | 5 of 6, 2 buses | 90: 4 of 6, 1 bus without a spare minute | 480, all six, 2 buses |
| 733 | 6 / 5 | 9 of 11 | 80: 6 of 11 | 60 |
| 747 | 4 / 5 | 9 of 9 | 80 or 90: 4 of 9 | 60 |
| 764 | 6 | 5 of 6 | 80: 3 of 6 | 60 |
| 769 | 6 / 5 | 11 of 11 | 80: 6 of 11 | 60 |
| 771 | 8 / 7 | 11 of 15 | 80: thinner | 60 |
| 714 | 4 / 3 | 7 of 7 | 80 to 120: 4 of 7 | 60 |
| 787 Košařiska | 6 / 4 | 6 of 10 | 80: 5 of 10 | 60 |
| 343, 347, 736 | 7 one way | – | 80 gives 6: thinner | 60 |

724 every 80: its own two rounds and the four circles of 721 and 722 that call at the cemetery, six in all, with the one bus of 724.

## Shared roads
Mean wait of a passenger 12:00-20:00 on the road two lines share, with the real minutes to each stop (`audit/spacing_check.py` over the seven designs of the kraj). A line moves only where
the wait gets 3 min or more shorter, no bus is added, every turn keeps 2 min and its own minutes get no clearly worse.

| Line | Offsets | Road | Real | Before | Now |
|---|---|---|---|---|---|
| 712 | 32 / 4 -> 38 / 10 | Třinec, bus station - Oldřichovice | 23.5 | 23.7 | 19.5 |
| | | Oldřichovice - Třinec, bus station | 21.2 | 19.2 | 16.1 |
| 783 Písečná | back 44 -> 49 | Jablunkov, Žihla - Návsí | 22.7 | 23.0 | 19.7 |

712 one minute later would leave the Třinec bus station together with 701 eight times. 783 Písečná: only the way back, by five minutes; 12 would make
the wait 12 min but is 20 min away from its own real departures on average.
Left as they are: 721 with 724 (721 by +15 cuts the wait by 4.4 min, but it is already no longer than the real one, and 721's circle goes from 8.0 to 11.8 min off its ten real trips; the
audit's own fit leaves out trips that end where they start), 985 Rožnov with 980 (18 / 37 lengthens the wait on eight of ten stretches, by up to 1.9 min), 770 with 771 (-2.7 min at best, already 11 min
shorter than real), 736 with 738 (-1.8), 304 with 980 (-1.5), 303 Hodoňovice with 314 (-1.3), 301 Pavlíkova with 303 (a minute apart in reality too), 302 with 306 (:15/:45 and :18/:48, as in reality).

## Every line
Notation: name: every, slots per row (0 = empty run), buses. "Typed each way" counts the rows a line's trips ride on, odd / even trip numbers (871783 and 861783 number the
two directions the other way round, so 783's two columns mix them). 365, 371 and 662 left these pages; 355, 383 and 387 came.

| Line | 12 Dec (every × rows, buses) | Now (name, every, rows × slots, buses) | Real each way 12–20 | Typed each way | No slot within 10 min |
|---|---|---|---|---|---|
| 301 | 301 Pavlíkova: 30, 1+1, 3; 301: 60, 2+2, 3 = 6 | 301: 30, 1+1, 3; 301 Pavlíkova: 30, 1+1, 3; 301 Řepiště: 480, 5+5, 1 = 7 | 27 / 25 | 32 / 32 | – |
| 302 | 302: 30, 1+1, 3; 302 Tesco: 480, 3+3, 1 = 4 | 302: 30, 1+1, 3; 302 Tesco: 480, 7+7, 1 = 4 | 17 / 17 | 16 / 16 | – |
| 303 | 303: 60, 1+1, 2; 303 Hodoňovice: 60, 1+1, 2 = 4 | 303: 60, 1+1, 2; 303 Hodoňovice: 60, 1+1, 2 = 4 | 13 / 13 | 16 / 16 | – |
| 304 | 304: 60, 1+1, 2; 304 Měrkovice: 480, 1+1, 1 = 3 | 304: 60, 1+1, 2 = 2 | 9 / 8 | 8 / 8 | 8 |
| 305 | 305: 60, 1+1, 2 = 2 | 305: 60, 1+1, 2 = 2 | 8 / 7 | 8 / 8 | 2 |
| 306 | 306: 30, 1+1, 2 = 2 | 306: 30, 1+1, 2 = 2 | 15 / 15 | 16 / 16 | – |
| 307 | 307: 60, 1+1, 2 = 2 | 307: 30, 1+1, 3 = 3 | 9 / 11 | 16 / 16 | – |
| 308 | 308 Mitrovice: 480, 1+1, 1 = 1 | 308 Záhoří: 60, 1+1, 1; 308 Mitrovice: 480, 3+3, 1 = 2 | 7 / 5 | 11 / 11 | 4 |
| 309 | 309: 90, 3, 2 = 2 | 309: 30, 1, 1 = 1 | 12 / 0 | 16 / 0 | 3 |
| 310 | 310: 30, 1, 1 = 1 | 310: 30, 1, 1 = 1 | 9 / 0 | 16 / 0 | 3 |
| 311 | 311: 60, 2+2, 3 = 3 | 311: 30, 1+1, 3 = 3 | 12 / 14 | 16 / 16 | – |
| 312 | 312: 96, 2+2, 2 = 2 | 312: 30, 1+1, 4 = 4 | 12 / 11 | 16 / 16 | 3 |
| 313 | 313: 120, 1+1, 1 = 1 | 313: 480, 2+2, 1; 313 Sviadnov: 480, 1+1, 1 = 2 | 5 / 4 | 4 / 4 | 1 |
| 314 | 314: 120, 2+2, 2 = 2 | 314: 60, 1+1, 2 = 2 | 7 / 8 | 8 / 8 | 8 |
| 315 | – | on 316 | 3 / 0 | 3 / 0 | – |
| 316 | 316: 480, 3+3, 1 = 1 | 316: 480, 3+3, 1 = 1 | 3 / 0 | 3 / 0 | – |
| 318 | 318: 240, 2+2, 2 = 2 | 318: 60, 1+1, 2 = 2 | 8 / 7 | 8 / 8 | 7 |
| 340 | 340: 480, 1+1, 1 = 1 | 340 + 351: 480, 1+1+0, 1; 340: 480, 2+2, 2 = 3 | 2 / 3 | 3 / 3 | – |
| 341 | 341: 120, 1+1, 1 = 1 | 341 + 346: 90, 1+1, 1 = 1 | 4 / 6 | 6 / 5 | 3 |
| 342 | 342: 120, 1+1, 1 = 1 | 342: 480, 3+3, 1 = 1 | 3 / 3 | 3 / 3 | – |
| 343 | 343: 80, 1+1, 1; 343 Podolánky: 480, 1+1, 1 = 2 | 343: 60, 1+1, 2 = 2 | 6 / 7 | 8 / 8 | 7 |
| 344 | 344: 120, 2+2, 2 = 2 | 344: 60, 1+1, 2; 344 Hyundai: 480, 1+1, 1 = 3 | 9 / 8 | 9 / 9 | 5 |
| 345 | 345: 60, 1+1, 1 = 1 | 345: 80, 1+1, 1 = 1 | 7 / 6 | 6 / 6 | 5 |
| 346 | 346: 90, 1, 1; 346 Paseky: 480, 2, 1 = 2 | 346 Paseky: 480, 2, 1 = 1 | 5 / 2 | 5 / 2 | – |
| 347 | 347: 120, 2+2, 1 = 1 | 347: 60, 1+1, 1 = 1 | 6 / 7 | 8 / 8 | 6 |
| 348 | 348: 120, 2+2, 3 = 3 | 348 + 349: 60, 1+1, 2 = 2 | 7 / 7 | 8 / 8 | 7 |
| 349 | 349: 90, 1+1, 1 = 1 | on 348 | 4 / 4 | 8 / 8 | – |
| 351 | 351: 120, 1+1, 2; 351 Bebek: 180, 1+1, 2 = 4 | 351: 60, 1+1, 4; 351 Frýdek: 480, 3+3, 1; 351 Místek: 480, 3+3, 1 = 6 | 16 / 9 | 15 / 14 | 5 |
| 352 | – | 352: 480, 2+2, 2 = 2 | 2 / 1 | 2 / 2 | – |
| 354 | 354: 480, 1+1, 1 = 1 | 354: 480, 1+1, 1 = 1 | 0 / 1 | 0 / 1 | – |
| 355 | 355: 480, 1+1, 1 = 1 | 355: 480, 1+1, 1 = 1 | 1 / 1 | 1 / 1 | – |
| 357 | 357: 480, 1+1+1, 2 = 2 | 357 + 358: 480, 2+2, 2; 357 Raškovice: 120, 1+1, 1 = 3 | 6 / 4 | 6 / 6 | 3 |
| 358 | 358 Steel: 480, 1+1, 1 = 1 | 358: 480, 1+1, 1; 358 Steel: 480, 1+1, 1; 358 Frýdek: 480, 2+2, 1 = 3 | 2 / 5 | 2 / 6 | – |
| 383 | – | 383: 80, 1+1, 2; 383 + 387: 480, 1+1, 1 = 3 | 6 / 5 | 7 / 7 | 2 |
| 385 | – | 385: 480, 2+2, 2 = 2 | 2 / 2 | 2 / 2 | – |
| 386 | – | 386: 480, 2+2, 2 = 2 | 1 / 2 | 2 / 2 | – |
| 387 | – | 387: 480, 2+2, 2 = 2 | 1 / 3 | 3 / 3 | – |
| 701 | 701: 30, 1, 2 = 2 | 701: 30, 1, 2 = 2 | 15 / 0 | 16 / 0 | 3 |
| 702 | 702: 90, 4+4, 2 = 2 | 702: 30, 1+1, 1; 702 + 704: 480, 2+2, 1 = 2 | 9 / 13 | 16 / 18 | 7 |
| 703 | 703: 480, 2+2, 2 = 2 | 703: 480, 4+4, 2; 703 Kamionka: 480, 1+1, 1 = 3 | 5 / 5 | 5 / 5 | – |
| 704 | 704: 120, 4+4, 2 = 2 | 704: 30, 1+1, 2 = 2 | 12 / 10 | 18 / 18 | 4 |
| 705 | – | 705: 480, 5, 1 = 1 | 5 / 0 | 5 / 0 | – |
| 706 | 706: 120, 2+2, 1; 706 Osůvky: 120, 2+2, 1 = 2 | 706: 60, 1+1, 1; 706 Osůvky: 480, 3+3, 1 = 2 | 11 / 10 | 11 / 11 | – |
| 707 | 707: 60, 1, 1 = 1 | 707: 60, 1, 1; 707 Dolní Líštná: 480, 2, 1 = 2 | 9 / 0 | 10 / 0 | – |
| 708 | 708: 30, 1+1, 2 = 2 | 708: 30, 1+1, 2 = 2 | 8 / 6 | 16 / 16 | – |
| 709 | 709: 480, 1+1, 1 = 1 | 709: 480, 2+2+0, 2; 709 Kamionka: 480, 2+0, 1; 709 Kanada: 480, 3+0, 1 = 4 | 3 / 9 | 2 / 7 | 3 |
| 710 | – | 710: 480, 1+0, 1 = 1 | 0 / 3 | 0 / 1 | 2 |
| 711 | – | 711: 480, 1+0, 1 = 1 | 0 / 1 | 0 / 1 | – |
| 712 | 712: 120, 2+2, 2; 712 Kozinec: 240, 1+1, 1 = 3 | 712: 60, 1+1, 1; 712 peak: 480, 2+2, 1; 712 Kozinec: 480, 1+1, 1 = 3 | 10 / 9 | 11 / 11 | 2 |
| 713 | 713: 60, 1+1, 1 = 1 | 713: 60, 1+1, 1 = 1 | 7 / 7 | 8 / 8 | – |
| 714 | 714: 120, 2+2, 1 = 1 | 714: 60, 1+1, 1 = 1 | 4 / 4 | 8 / 8 | – |
| 715 | 715: 60, 2, 2 = 2 | 715: 60, 2, 2 = 2 | 17 / 0 | 16 / 0 | 4 |
| 716 | 716: 480, 1+1, 1 = 1 | 716: 480, 1+1, 1 = 1 | 1 / 1 | 1 / 1 | – |
| 721 | 721: 120, 3, 2; 721 Mosty: 144, 2+2+0, 1 = 3 | 721: 40, 1, 1; 721 Mosty: 60, 1+1+0, 1 = 2 | 21 / 0 | 28 / 0 | 7 |
| 722 | 722: 180, 5, 2 = 2 | 722: 40, 1, 1 = 1 | 12 / 0 | 12 / 0 | 3 |
| 723 | 723: 60, 1+1, 1 = 1 | 723: 60, 1+1, 1 = 1 | 7 / 8 | 8 / 8 | 4 |
| 724 | 724: 480, 1+1, 1 = 1 | 724: 80, 1+1, 1 = 1 | 2 / 2 | 6 / 6 | 2 |
| 725 | – | 725: 480, 1+1, 1 = 1 | 1 / 1 | 1 / 0 | – |
| 730 | – | 730: 480, 1+1, 2 = 2 | 0 / 1 | 0 / 1 | – |
| 731 | 731: 180, 1+1, 1 = 1 | 731: 480, 1+1, 1; 731 Darkov: 480, 1+1, 1 = 2 | 2 / 2 | 2 / 2 | – |
| 732 | 732: 120, 4+4, 6 = 6 | 732 + 783: 60, 1+1, 4; 732: 60, 1+1, 3 = 7 | 15 / 14 | 16 / 16 | 4 |
| 733 | 733: 180, 2+2, 1 = 1 | 733: 60, 1+1, 1 = 1 | 6 / 5 | 8 / 8 | 3 |
| 734 | 734: 120, 1+1, 1 = 1 | 734: 120, 1+1, 1 = 1 | 4 / 2 | 4 / 4 | 3 |
| 735 | 735: 120, 2+2, 2 = 2 | 735: 60, 1+1, 2; 735 Třinec: 480, 1+1, 1; 735 + 751: 480, 1+0, 1 = 4 | 9 / 9 | 9 / 10 | 5 |
| 736 | 736: 80, 2+2, 2 = 2 | 736: 60, 1+1, 1 = 1 | 7 / 7 | 8 / 8 | 6 |
| 738 | 738: 90, 4+4, 4 = 4 | 738: 30, 1+1, 3; 738 Jäkl: 480, 1+1, 1 = 4 | 15 / 16 | 17 / 17 | 2 |
| 739 | 739: 240, 1+1, 1 = 1 | 739: 480, 1+1, 1; 739 Tošanovice: 480, 2+2, 1 = 2 | 3 / 2 | 3 / 3 | – |
| 740 | – | 740: 480, 1+1, 1 = 1 | 1 / 1 | 1 / 1 | – |
| 741 | – | 741: 480, 1+1, 1 = 1 | 1 / 1 | 1 / 1 | – |
| 743 | 743: 480, 1+1, 1; 743 Střítež: 480, 7+7, 1 = 2 | 743: 60, 1+1, 1; 743 Hnojník: 480, 2+2, 1 = 2 | 8 / 8 | 10 / 10 | – |
| 745 | 745 Třanovice: 120, 2+2, 2 = 2 | 745: 60, 1+1, 1; 745 Hnojník: 480, 3+3, 1 = 2 | 8 / 10 | 11 / 11 | 1 |
| 747 | 747: 60, 1+1, 1 = 1 | 747: 60, 1+1, 1 = 1 | 4 / 5 | 8 / 8 | 2 |
| 748 | – | 748: 480, 1+1, 1 = 1 | 1 / 1 | 1 / 1 | – |
| 750 | 750: 60, 1+1, 3 = 3 | 750: 60, 1+1, 2; 750 peak: 480, 1+1, 1 = 3 | 8 / 9 | 9 / 9 | 5 |
| 751 | – | 751: 480, 3+3, 2 = 2 | 3 / 3 | 3 / 4 | – |
| 752 | – | 752: 480, 4+4, 2 = 2 | 2 / 4 | 4 / 4 | – |
| 754 | 754: 120, 3+3, 3 = 3 | 754: 60, 1+1, 2; 754 peak: 480, 1+1, 1 = 3 | 9 / 9 | 9 / 9 | 2 |
| 763 | – | 763 + 766: 480, 3+3, 1 = 1 | 3 / 0 | 3 / 0 | – |
| 764 | 764: 180, 2, 1 = 1 | 764: 60, 1, 1 = 1 | 6 / 0 | 8 / 0 | 1 |
| 766 | 766: 120, 1, 1 = 1 | 766: 480, 2, 1 = 1 | 5 / 0 | 5 / 0 | – |
| 768 | 768: 480, 1+1, 1 = 1 | 768: 480, 2+2, 1 = 1 | 2 / 2 | 2 / 2 | 1 |
| 769 | 769: 60, 1+1, 1 = 1 | 769: 60, 1+1, 1 = 1 | 6 / 6 | 8 / 8 | 1 |
| 770 | 770: 180, 2+2, 2 = 2 | 770: 60, 1+1, 2 = 2 | 7 / 7 | 8 / 8 | 6 |
| 771 | 771: 120, 1+1, 1; 771 Hluchová: 480, 1+1, 1 = 2 | 771: 60, 1+1, 1; 771 Hluchová: 480, 2+2, 1 = 2 | 8 / 8 | 10 / 10 | 2 |
| 772 | 772: 180, 1+1, 1 = 1 | 772: 480, 3+3, 2 = 2 | 3 / 4 | 3 / 3 | 2 |
| 773 | 773: 480, 1+1, 1 = 1 | 773: 480, 2+2, 1 = 1 | 2 / 2 | 2 / 2 | – |
| 776 | – | 776: 480, 1+1, 1 = 1 | 1 / 1 | 1 / 1 | – |
| 781 | 781: 120, 2+2, 2; 781 Hrčava: 180, 1+1, 1 = 3 | 781: 60, 1+1, 1; 781 Hrčava: 480, 3+3, 2 = 3 | 10 / 10 | 11 / 11 | 2 |
| 782 | 782: 480, 1+1+0, 1 = 1 | 782: 480, 1+1+0, 1 = 1 | 1 / 1 | 1 / 1 | – |
| 783 | 783: 180, 3+3, 3; 783 Písečná: 90, 1+1, 1; 783 Ski areál: 480, 1+0, 1 = 5 | 783: 60, 1+1, 3; 783 Návsí: 60, 1+1, 1; 783 Písečná: 60, 1+1, 1; 783 Ski areál: 480, 1+1+1+0, 1 = 6 | 23 / 25 | 50 / 51 | 12 |
| 784 | 784: 180, 2+2, 2 = 2 | 784: 60, 1+1, 2 = 2 | 8 / 8 | 8 / 8 | – |
| 786 | 786: 480, 1+1, 2 = 2 | 786: 480, 1+1, 2; 786 + 787: 480, 1+0+1+1, 1 = 3 | 1 / 3 | 1 / 3 | – |
| 787 | 787: 240, 1+1, 1; 787 Košařiska: 480, 3+3, 2 = 3 | 787: 60, 1+1, 2; 787 Košařiska: 60, 1+1, 1 = 3 | 14 / 11 | 18 / 16 | 8 |
| 788 | 788: 240, 1+1, 1 = 1 | 788: 480, 1+1, 1 = 1 | 1 / 2 | 1 / 1 | 1 |
| 980 | 980: 30, 1+1, 7 = 7 | 980: 30, 1+1, 7 = 7 | 12 / 13 | 16 / 16 | 5 |
| 985 | 985: 480, 2+2, 2; 985B: 480, 2+0, 2; 985 Rožnov: 180, 1+1, 2 = 6 | 985 Frenštát: 90, 1+1, 2; 985 Rožnov: 120, 1+1, 2 = 4 | 9 / 6 | 10 / 9 | 3 |

Buses (12 Dec -> now): Frýdek-Místek 38 -> 42, Třinec 22 -> 30, Frýdecko · Těšínsko 104 -> 131 (355, 383 and 387 counted in both; the lines the draft left out here need 19,
705, 710 and 711 in Třinec 3). More than twice the draft's buses only where the draft left real trips out: 340 (1 -> 3: the 14:15 from Ostrava, the 14:20 from Místek and the 14:26 from
Frýdlant are three buses on the road together), 358 (1 -> 3: works buses from three places at 12:53, 12:58 and 15:57), 709 (1 -> 4: shift-end trips at 14:06, 14:15, 14:15 and 14:15).

## Joined lines
A run-on ("bez přestupu") is one Simutrans line where it is regular, where one of its two parts has no other line, or where two whole lines meet and the joined trips are close to the real ones
(the owner's guideline of 22 Dec); otherwise both trips are typed on their own lines and the link is named on both cards.
- **348 + 349:** 348 -> 349 at Bílá, zámeček 13:08, 15:26, 16:36, 19:06 and 349 -> 348 at 12:01, 16:06, 17:06, 20:02: regular both ways. Every 60, two rows, two buses (three and one before).
- **732 + 783** (Třinec, bus station): Havířov 16:27 -> Jablunkov 18:07 and Jablunkov 11:57, 12:57, 19:02 -> Havířov in the afternoon, three more from Havířov in the morning. 732 every 30 is two
  hourly lines now: the one from Havířov at :57 runs on to Jablunkov and takes over the short trips of 783; 732 alone leaves Třinec at :35 and Havířov at :27. The joined bus passes Třinec at about :03 both
  ways, as 732 and 783 did apart (:05). From Jablunkov at :38: the real through trips are 19-24 min away, the real short ones (:32) 6 min; the 16:27 from Havířov is 30 min away. With Havířov at :27 it would
  be exact, but then the bus rides from Třinec to Jablunkov with 784 (:31) eight times of eight, and with 764 and 787. Turns after the longest run (98 min, 66 + 32): 3 min at Jablunkov, 51 at Havířov.
  7 buses for both, 6 before.
- **341 + 346** (Frýdlant, zahradnictví 14:17): 341 back and the loop by Nová Dědina, every 90, one bus. The 14:00 is the real link; at 12:30, 17:00 and 18:30 a real 341 and a real loop leave within
  a few minutes of each other too, only the 15:30 has no real 341. The loop the other way round is 346 Paseky, 13:50 and 15:24, one bus. Two buses, as before.
- **340 + 351** (Revoluční 15:00): the only 340 from Ostrava, and the only afternoon bus from Kunčice to Frýdek and Morávka; 351 has no slot near 15:00.
- **357 + 358** (Nošovice 14:50): 357's only trip to Frýdek in the afternoon.
- **383 + 387** (Kaňovice 19:07 out, Sedliště 20:38 back): the only evening trips of 387, both ways.
- **735 + 751** (Třanovice 14:25): the only 735 from Podlesí, a school trip; 751 has no slot near it.
- **702 + 704** (Třinec, bus station 12:50, 13:35): twice the same way, and the only buses from základní škola to the station on these lines; back as 704, on to the school (1TE3305 ran the 13:27
  round on 20 Oct).
- **786 + 787** (Jasení 14:48, Milíkov 15:49): out as 786 and back as 787, twice; the only trips of 786 that turn back before Třinec.
- **763 + 766** and **316** (315 out, 316 back): one bus turns at Záolší and at Palkovice (three rounds each), everybody gets off; two lines would need two buses.
- **313 Sviadnov:** 313 12:38 and 13:00, and 14:23 and 15:00, were one bus each on 20 Oct (1TP3089, 1TX6211), so the two halves are one trip.
- **Typed apart, change there:** 340 -> 348 (14:53), 348 -> 340 (15:06), 344 -> 348 (13:43), 352 -> 351 (18:00), 745 -> 739 (13:55), 750 -> 745 (15:36), 769 -> 763
  (15:06), 752 -> 783 (14:05, 16:20), 651 -> 985 (14:42), 703 -> 702 (12:40), 704 -> 702 (18:20). The second trip has
  a slot within 15 min, except the 14:42 of 985 (next 15:37), the 18:00 of 351 (change at the bus station to the 17:43 from Ostrava) and the 18:20 of 702, a hop of 4 min that is only named.
- **Why these stay apart:** 752 -> 783: a line of its own would leave Třinec together with a typed bus both times, the 14:05 with 732 + 783 and the 16:20 with 783 to Bukovec. 340 -> 348: the
  14:53 from Frýdlant is a slot of 348 + 349, so two buses would leave together; the 348 -> 340 alone would be a line one way with a bus of its own. 344 + 348 as whole lines: 15 through trips every
  afternoon where really one runs, and three line numbers on one bus.
- `authoring/through_trips.py` also finds links whose trip number no longer runs: the export still sends five trips of 732 on to spoj 2-10 of 783, which are 102-114 since 13 Dec
  (5:30, 6:05, 10:33, 11:33 and 17:33 at Třinec). The whole export was searched for links from lines not loaded here: 651/10 -> 985/62 is the only one.

## Stop lists
`kraj/tfj_stops.py` takes the road most of the row's own trips use. A tie goes to the road whose trip takes the row's running time, then to the one with fewer stops (22 Dec; "more stops" had put
the detour of the 18:18 by Písečná on 783). Rows decided by a tie: 314 out (by Pržno), 343 out, 347 out, 709 Kamionka, 709 Kanada, 771 Hluchová out, 772 back, 781 Hrčava out, 784 out,
787 back. Roads named in the config (`road`), because the vote falls on another trip than the typed one or loses a stop: 314 back 12:40, 344 back 12:16 (by Pržno), 341 + 346 back (341 to zahradnictví, then the 12:47 of 346), 346 Paseky 13:50, 351 out 14:43,
351 Místek 12:34, 383 back 15:47, 704 by the vote, 707 15:35, 712 back 15:01, 712 peak 12:30, 709 back 14:15 with the bus station (as the 14:45 from Podlesí), 714 14:30, 715 12:10, 721 14:51 (kpt. Jaroše), 745 Hnojník back 13:04 (Polish school), 763 12:37, 768 12:41, 783 15:13,
346 Paseky 13:50, 985 Frenštát 14:33 / 12:47, 985 Rožnov out 13:13.

## Vehicles
Every line has exactly the buses it needs from the kraj-wide handout `registers/MSK/2026-12-22/roster.json` (`kraj/tfj_buses.py`): seen on the live map on 22 Dec or 20 Oct 2026, free buses of the
same operator, or extra ones.

## Checks
- `kraj/tfj_check.py`: 94 cards, 266 rows, 255 stop lists compared with `tfj_stops.json` (each row's stops, first to last, in the printed order), values as in the state, buses as in
  `registers/MSK`: all good.
  1191 real trips 12:00-20:00, 200 with no slot within 10 min, each named on its page. A slot counts as used only by a trip that runs its direction and road. Fewer typed than real by the strict
  count, all of them hops or part rounds named there: 302 (Baška trips), 304, 313, 341 (Pržno - Beskyd), 345, 351 (Raškovice 12:32), 709 and 710 (shift end: several buses within minutes), 715 (two
  part rounds), 725 (counting only), 772, 788.
- `kraj/tfj_stops.py`: every stop these lines serve 13:00-19:00 is on a stop list. Stops that lose a direction are listed on the page ("Stops served one way only"). Not on these
  pages: the stops of 365 (Karvinsko) and 379, 655, 662 (Novojičínsko).
- `audit/thin_both.py`: 346, 732 and 783 (their joined rows are not read by the audit), 305, 314, 701, 702 (inner-town ends of single trips), 313 (part round), 344 (Pržno, passed twice by a trip), 712 (ves is on the way out only, as in reality), 721 and 722
  (cemetery: on 724), 980 (Paskov: on 351, and on 985 towards Ostrava; towards Frýdek-Místek 14 real buses and 11 typed, named under To check).
- `audit/simplify_check.py` (against the 12 Dec state): LIMIT 0; SWITCH lists the eleven joined lines above; THIN: 304, 313, 345 (12 typed for 13, one of them a hop), 788, 346, 348, 349 and 732 (joined trips,
  not read by the audit), 365 and 662 (other pages).
- Step 4 (`audit/step4_regional.py`): 255 timed legs, 132 ok, 113 EMPTY, 10 FEWER. The failing legs are the plain intervals: a slot without a real departure within 3 min is what rule 2 accepts;
  each is on its page under To check with its hours.
- Branch check: three flags. 347 (evening trips end at Tomis, two stops short), 787 and 787 Košařiska (some trips end at the Bystřice station or run on to Třinec): short variants on
  the line's road, named.
- Path check: 10 slots whose trip takes another road: 304 15:35 and 16:35 back (the two trips that do not go by Měrkovice; four of six do), 344 Hyundai, 704 16:35 and 17:05 back (by Kanada, školy),
  712 peak 15:15 (by ves), 714 13:37 (by náměstí T. G. Masaryka), 723 16:00 (by Svibice, škola), 787 14:25 (ends at the Bystřice station), 980 13:35 (by Paskov).
- Passing check: 23 lines "each way" (27 on 20 Oct): the same trips as under To check, minutes bent to a plain interval, no branch without a line. 348 reads as unmodelled there because the
  audit does not know the joined trips.
- The 20 Oct state (`config.json`, `data/`) is untouched.

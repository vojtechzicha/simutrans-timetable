# Method check, 15 Dec 2026 (timetable change of 13 Dec 2026)

Replaced on 22 Dec 2026 by `method-check-2026-12-22.md`: this is the record of the 12 Dec draft.

The 15 Dec state (`states/2026-12-15/`, written by `authoring/new_state_2026_12_15.py` from `authoring/new_state_lines.py`) puts the sheet on
the CIS JŘ bus JDF export of 11 Dec 2026, Tue 15 Dec 2026. Every licence of the sheet has a version from 13 Dec 2026; every trip used runs on
all five workdays of 14–18 Dec (one exception, 863358's 6:18 back, Tue–Fri: not a typed trip). The 20 Oct state (`config.json`) still
rebuilds the published sheet byte-identical (checked on a copy, 12 Dec). Method: `../bus-schedule-method.md` v4; the same checks as on 25 Oct.

## What changed on 13 Dec
- Trips of 87 of the 117 licences changed (30 identical). Afternoon trips (13:00–19:00) moved on most Českotěšínsko lines (871: every
  licence), on the Frýdek-Místek town network (new termini: 301 to Pavlíkova točna, 302 to Letná, točna, 306 poliklinika – station, 307 via
  Sviadnov, 303 via the poliklinika and Letná, 316 without the Pavlíkova shorts), on 351, 357, 358, 340, 343, 345, 346, 770–787 and on the
  Třinec lines 704 and 716 (both diversions ended).
- New licences: 871730 (express, one round), 871746 (two morning trips), 871783 (783's Jablunkov – Třinec shorts); 863331, 863379, 863621,
  863670, 863690, 863698 (other per-kraj pages). Gone: 865317, 864398 (no version on 15 Dec).
- Diversions: 721 / 722 (Český Těšín, via Nová Tovární) to 30 Apr 2027, modelled as they run (the two versions valid on 15 Dec, to 8 Jan and
  to 30 Apr, have the same trips); 770, 786, 787, 315, 316, 704, 716 and 731's ended.
- Lines the per-kraj plan puts on Frýdecko · Těšínsko read here with their other licences: 365 (912365), 371 (883371, 884371), 662 (883662).

## Lines re-set (every timed leg; window slots / real departures in the model window; exact / within 3 / all day; Step 4 class; buses)

| Line | Simutrans line | Every | Entry | Slots (real) | Window | Hits | Step 4 | Need |
|---|---|---|---|---|---|---|---|---|
| 301 | 301 Pavlíkova | 30 | Místek, Pavlíkova točna → Lískovec, Marlenka | :07 (typed 6) | 14:00–16:00: 14:07 14:37 15:07 15:37 / real 14:07 14:37 15:07 15:37 | 18/19/23 | ok | 3 |
| 301 | 301 Pavlíkova | 30 | Lískovec, Marlenka → Místek, Pavlíkova točna | :03 (typed 2) | 14:00–16:00: 14:03 14:33 15:03 15:33 / real 14:03 14:33 15:03 15:33 | 18/18/22 | ok | 3 |
| 301 | 301 | 60 | Místek, Riviéra → Lískovec, Marlenka | :03 :33 (typed 2, 32) | 14:00–16:00: 14:03 14:33 15:03 15:33 / real 14:03 14:33 15:03 15:33 | 17/17/32 | ok | 3 |
| 301 | 301 | 60 | Lískovec, Marlenka → Místek, Riviéra | :23 :43 (typed 22, 42) | 14:00–16:00: 14:23 14:43 15:23 15:43 / real 14:23 14:43 15:23 15:43 | 14/18/33 | ok | 3 |
| 302 | 302 | 30 | Nové Dvory, Frýdecká skládka → Místek, Letná, točna | :08 (typed 7) | 15:00–17:00: 15:08 15:38 16:08 16:38 / real 15:08 15:38 16:08 16:38 | 17/19/21 | ok | 3 |
| 302 | 302 | 30 | Místek, Letná, točna → Nové Dvory, Frýdecká skládka | :28 (typed 27) | 15:00–17:00: 15:28 15:58 16:28 16:58 / real 15:28 15:58 16:28 16:58 | 18/19/20 | ok | 3 |
| 302 | 302 Tesco | 480 | Místek, Myslivečka → Místek, Tesco | 5:41 6:11 6:41 (typed 280, 310, 340) | 13:30–15:30: 13:41 14:11 14:41 / real 13:41 14:11 14:41 | 3/6/15 | ok | 1 |
| 302 | 302 Tesco | 480 | Místek, Tesco → Místek, Myslivečka | 5:55 6:25 6:55 (typed 294, 324, 354) | 13:30–15:30: 13:55 14:25 14:55 / real 13:55 14:25 14:55 | 3/3/14 | ok | 1 |
| 303 | 303 | 60 | VÚHŽ parkoviště → Obecní úřad | :31 (typed 30) | 14:00–16:00: 14:31 15:31 / real 14:31 15:31 | 9/9/14 | ok | 2 |
| 303 | 303 | 60 | Obecní úřad → VÚHŽ parkoviště | :35 (typed 34) | 14:00–16:00: 14:35 15:35 / real 14:35 15:35 | 9/9/14 | ok | 2 |
| 303 | 303 Hodoňovice | 60 | Frýdek, Dobrovského → Hodoňovice, Kamenec | :05 (typed 4) | 14:00–16:00: 14:05 15:05 / real 14:05 15:05 | 10/10/10 | ok | 2 |
| 303 | 303 Hodoňovice | 60 | Hodoňovice, Kamenec → Frýdek, Dobrovského | :00 (typed 59) | 14:00–16:00: 14:00 15:00 / real 14:00 15:00 | 7/7/9 | ok | 2 |
| 304 | 304 | 60 | Frýdek, železniční stanice → garáž ČSAD | :32 (typed 31) | 15:30–17:30: 15:32 16:32 / real 15:32 16:32 | 5/5/8 | ok | 2 |
| 304 | 304 | 60 | garáž ČSAD → Frýdek, železniční stanice | :37 (typed 36) | 15:30–17:30: 15:37 16:37 / real 15:37 16:37 | 2/2/2 | ok | 2 |
| 304 | 304 Měrkovice | 480 | garáž ČSAD → Měrkovice, transformátor | 7:02 (typed 361) | 14:45–16:45: 15:02 / real 15:02 | 1/1/5 | ok | 1 |
| 304 | 304 Měrkovice | 480 | Měrkovice, transformátor → garáž ČSAD | 7:17 (typed 376) | 14:45–16:45: 15:17 / real 15:17 | 1/1/3 | ok | 1 |
| 305 | 305 | 60 | Frýdek, železniční stanice → Horní Sklenov, restaurace | :13 (typed 12) | 15:30–17:30: 16:13 17:13 / real 16:13 17:13 | 3/3/11 | ok | 2 |
| 305 | 305 | 60 | Horní Sklenov, restaurace → Frýdek, železniční stanice | :59 (typed 58) | 15:30–17:30: 15:59 16:59 / real 15:59 16:59 | 6/7/12 | ok | 2 |
| 306 | 306 | 30 | Místek, poliklinika → Frýdek, železniční stanice | :00 (typed 29) | 15:30–17:30: 15:30 16:00 16:30 17:00 / real 15:30 16:00 16:30 17:00 | 30/32/32 | ok | 2 |
| 306 | 306 | 30 | Frýdek, železniční stanice → Místek, poliklinika | :03 (typed 2) | 15:30–17:30: 15:33 16:03 16:33 17:03 / real 15:33 16:03 16:33 17:03 | 27/27/29 | ok | 2 |
| 307 | 307 | 60 | Frýdek, železniční stanice → Místek, poliklinika | :46 (typed 45) | 16:00–18:00: 16:46 17:46 / real 16:46 17:46 | 8/8/21 | ok | 2 |
| 307 | 307 | 60 | Místek, poliklinika → Frýdek, železniční stanice | :03 (typed 2) | 16:00–18:00: 16:03 17:03 / real 16:03 17:03 | 14/14/16 | ok | 2 |
| 308 | 308 Mitrovice | 480 | Místek, poliklinika → Nová Bělá, Mitrovice | 5:19 (typed 258) | 13:00–15:00: 13:19 / real 13:19 | 1/1/3 | ok | 1 |
| 308 | 308 Mitrovice | 480 | Nová Bělá, Mitrovice → Místek, poliklinika | 6:01 (typed 300) | 13:00–15:00: 14:01 / real 14:01 | 1/1/4 | ok | 1 |
| 309 | 309 | 90 | Místek, poliklinika → Místek, poliklinika | 0:00 0:45 1:15 (typed 14, 29, 74) | 15:30–17:30: 15:45 16:15 16:30 17:15 / real 15:45 16:15 16:30 17:15 | 11/12/21 | ok | 2 |
| 314 | 314 | 120 | Frýdek, Revoluční → konečná | 0:26 0:57 (typed 85, 116) | 14:10–16:10: 14:26 14:57 / real 14:26 14:57 16:07 | 2/4/13 | ok | 2 |
| 314 | 314 | 120 | konečná → Frýdek, Revoluční | 0:11 1:36 (typed 35, 70) | 14:10–16:10: 14:11 15:36 / real 14:11 14:56 15:36 | 2/2/15 | ok | 2 |
| 316 | 316 | 480 | Místek, poliklinika → centrum | 4:53 5:53 7:43 (typed 232, 292, 402) | 12:45–16:45: 12:53 13:53 15:43 / real 12:53 13:53 15:43 | 3/3/9 | ok | 1 |
| 316 | 316 | 480 | centrum → Místek, poliklinika | 0:08 5:18 6:18 (typed 257, 317, 427) | 12:45–16:45: 13:18 14:18 16:08 / real 13:18 14:18 16:08 | 3/3/5 | ok | 1 |
| 340 | 340 | 480 | železniční stanice → Mor.Ostrava, Náměstí Republiky | 4:06 (typed 185) | 14:10–16:10:  / real  | 1/2/2 | ok | 1 |
| 340 | 340 | 480 | Mor.Ostrava, Náměstí Republiky → železniční stanice | 6:15 (typed 314) | 14:10–16:10: 14:15 / real 14:15 | 1/1/1 | ok | 1 |
| 343 | 343 | 80 | železniční stanice → restaurace Kněhyně | 0:50 (typed 69) | 13:30–15:30: 14:10 / real 14:10 | 2/2/4 | ok | 1 |
| 343 | 343 | 80 | restaurace Kněhyně → železniční stanice | 1:15 (typed 14) | 13:30–15:30: 14:35 / real 14:35 | 1/2/5 | ok | 1 |
| 343 | 343 Podolánky | 480 | železniční stanice → Podolánky, Plucnarka | 4:20 (typed 199) | 12:00–14:00: 12:20 / real 12:20 | 1/1/3 | ok | 1 |
| 343 | 343 Podolánky | 480 | Podolánky, Plucnarka → železniční stanice | 4:55 (typed 234) | 12:00–14:00: 12:55 / real 12:55 | 1/1/2 | ok | 1 |
| 345 | 345 | 60 | železniční stanice → parkoviště | :55 (typed 54) | 15:30–17:30: 15:55 16:55 / real 15:55 16:55 | 4/4/15 | ok | 1 |
| 345 | 345 | 60 | parkoviště → železniční stanice | :25 (typed 24) | 15:30–17:30: 16:25 17:25 / real 16:25 17:25 | 3/4/16 | ok | 1 |
| 346 | 346 | 90 | železniční stanice → železniční stanice | 0:52 (typed 81) | 15:00–17:00: 15:52 / real 15:52 | 3/6/11 | ok | 1 |
| 346 | 346 Paseky | 480 | železniční stanice → železniční stanice | 5:50 7:24 (typed 289, 383) | 13:30–15:30: 13:50 15:24 / real 13:50 15:24 | 2/2/4 | ok | 1 |
| 351 | 351 | 120 | Mor.Ostrava, Náměstí Republiky → Lipové | 1:43 (typed 42) | 15:30–17:30: 15:43 / real 15:43 16:43 | 2/2/10 | ok | 2 |
| 351 | 351 | 120 | Lipové → Mor.Ostrava, Náměstí Republiky | 0:25 (typed 84) | 15:30–17:30: 16:25 / real 16:25 | 3/3/7 | ok | 2 |
| 351 | 351 Bebek | 180 | Mor.Ostrava, Náměstí Republiky → Bebek | 2:44 (typed 103) | 15:30–17:30:  / real  | 2/2/6 | ok | 2 |
| 351 | 351 Bebek | 180 | Bebek → Mor.Ostrava, Náměstí Republiky | 0:17 (typed 136) | 15:30–17:30:  / real  | 1/2/6 | ok | 2 |
| 355 | 355 | 480 | Frýdek, autobusové nádraží → Airport nádraží | 4:44 (typed 223) | 12:30–14:30: 12:44 / real 12:44 | 1/1/2 | ok | 1 |
| 355 | 355 | 480 | Airport nádraží → Frýdek, autobusové nádraží | 6:15 (typed 314) | 12:30–14:30: 14:15 / real 14:15 | 3/3/3 | ok | 1 |
| 357 | 357 | 480 | Frýdek, autobusové nádraží → křižovatka k Dobraticím | 6:25 (typed 324) | 14:00–16:00: 14:25 / real 14:25 | 1/1/5 | ok | 2 |
| 357 | 357 | 480 | křižovatka k Dobraticím → střed | 6:32 (typed 331) | 14:00–16:00: 14:32 / real 14:32 | 1/1/4 | ok | 2 |
| 357 | 357 | 480 | střed → Frýdek, autobusové nádraží | 6:50 (typed 349) | 14:00–16:00: 14:50 / real 14:50 | 1/1/1 | ok | 2 |
| 358 | 358 Steel | 480 | Místek, Riviéra → PZ Hyundai Steel | 4:53 (typed 232) | 12:30–14:30: 12:53 / real 12:53 | 2/2/2 | ok | 1 |
| 358 | 358 Steel | 480 | PZ IZS → Místek, Riviéra | 6:17 (typed 316) | 12:30–14:30: 14:17 / real 14:17 | 1/1/1 | ok | 1 |
| 365 | 365 | 80 | Místek, Anenská → Podlesí, autobusové nádraží | 0:30 (typed 49) | 16:00–18:00: 16:30 17:50 / real 16:30 17:50 | 3/4/8 | ok | 2 |
| 365 | 365 | 80 | Podlesí, autobusové nádraží → Podlesí, Těšínská | untimed | | | | 2 |
| 365 | 365 | 80 | Podlesí, Těšínská → Místek, Anenská | 0:45 (typed 64) | 16:00–18:00: 16:45 / real 16:45 17:24 | 2/2/7 | ok | 2 |
| 371 | 371 | 120 | Dubina → střed | 0:58 (typed 117) | 15:30–17:30: 16:58 / real 15:55 16:55 | 0/2/10 | ok | 1 |
| 371 | 371 | 120 | střed → Dubina | 0:12 (typed 71) | 15:30–17:30: 16:12 / real 16:15 | 0/2/12 | ok | 1 |
| 662 | 662 | 120 | autobusové nádraží → Frýdek, autobusové nádraží | 0:47 (typed 106) | 13:10–15:10: 14:47 / real 13:17 14:47 | 1/1/6 | ok | 1 |
| 662 | 662 | 120 | Frýdek, autobusové nádraží → autobusové nádraží | 0:03 (typed 62) | 13:10–15:10: 14:03 / real 14:03 14:38 | 2/2/6 | ok | 1 |
| 704 | 704 | 120 | autobusová stanice → Konská, Podlesí konečná | 0:20 0:45 1:10 1:35 (typed 9, 34, 79, 104) | 15:30–17:30: 15:35 16:20 16:45 17:10 / real 15:35 16:20 16:45 17:10 | 8/9/17 | ok | 2 |
| 704 | 704 | 120 | Konská, Podlesí konečná → autobusová stanice | 0:37 1:04 1:27 1:54 (typed 3, 26, 53, 96) | 15:30–17:30: 15:54 16:37 17:04 17:27 / real 15:54 16:37 17:04 17:27 | 4/9/18 | ok | 2 |
| 716 | 716 | 480 | autobusová stanice → Guty, konečná | 6:25 (typed 324) | 14:00–16:00: 14:25 / real 14:25 | 1/1/3 | ok | 1 |
| 716 | 716 | 480 | Guty, konečná → autobusová stanice | 7:00 (typed 359) | 14:00–16:00: 15:00 / real 15:00 | 1/1/4 | ok | 1 |
| 721 | 721 | 120 | železniční stanice → železniční stanice | 0:20 0:51 1:31 (typed 30, 79, 110) | 13:40–15:40: 14:20 14:51 15:31 / real 14:20 14:51 15:31 | 3/4/17 | ok | 2 |
| 721 | 721 Mosty | 144 | železniční stanice → Mosty, osada Antoníček | 0:36 1:55 (typed 54, 119) | 13:40–15:40: 13:55 15:00 / real 13:55 15:00 | 2/3/7 | ok | 1 |
| 721 | 721 Mosty | 144 | Mosty, osada Antoníček → Nová Tovární točna | 1:00 2:19 (typed 78, 143) | 13:40–15:40: 14:19 15:24 / real 14:19 15:24 | 2/4/6 | ok | 1 |
| 721 | 721 Mosty | 144 | Nová Tovární točna → železniční stanice | untimed | | | | 1 |
| 732 | 732 | 120 | autobusová stanice → Město, železniční stanice | 0:10 0:25 1:00 1:35 (typed 34, 69, 84, 119) | 13:00–15:00: 13:00 13:35 14:10 14:25 / real 13:00 13:35 14:10 14:25 | 5/5/13 | ok | 6 |
| 732 | 732 | 120 | Město, železniční stanice → autobusová stanice | 0:27 0:57 1:22 1:57 (typed 21, 56, 86, 116) | 13:00–15:00: 13:22 13:57 14:27 14:57 / real 13:22 13:57 14:27 14:57 | 9/9/15 | ok | 6 |
| 733 | 733 | 180 | autobusová stanice → Hradiště, U Stonávky | 0:31 1:31 (typed 30, 150) | 15:30–17:30: 15:31 16:31 / real 15:31 16:31 | 2/2/9 | ok | 1 |
| 733 | 733 | 180 | Hradiště, U Stonávky → autobusová stanice | 0:59 1:54 (typed 53, 178) | 15:30–17:30: 15:59 16:54 / real 15:59 16:54 | 4/4/8 | ok | 1 |
| 734 | 734 | 120 | autobusová stanice → autobusová stanice | 1:30 (typed 29) | 15:30–17:30: 15:30 / real 15:30 | 1/1/6 | ok | 1 |
| 734 | 734 | 120 | autobusová stanice → autobusová stanice | 0:20 (typed 79) | 15:30–17:30: 16:20 / real 16:20 | 3/3/10 | ok | 1 |
| 735 | 735 | 120 | autobusová stanice → střed | 0:51 1:51 (typed 50, 110) | 15:30–17:30: 15:51 16:51 / real 15:51 16:51 | 5/6/15 | ok | 2 |
| 735 | 735 | 120 | střed → autobusová stanice | 0:49 1:54 (typed 53, 108) | 15:30–17:30: 15:54 16:49 / real 15:54 16:49 | 4/4/14 | ok | 2 |
| 736 | 736 | 80 | autobusová stanice → hájenka | 0:17 1:07 (typed 6, 36) | 13:30–15:30: 13:37 14:27 14:57 / real 13:37 14:27 14:57 | 6/6/12 | ok | 2 |
| 736 | 736 | 80 | hájenka → autobusová stanice | 0:08 0:38 (typed 27, 57) | 13:30–15:30: 13:58 14:48 15:18 / real 13:58 14:48 15:18 | 5/6/13 | ok | 2 |
| 738 | 738 | 90 | Svibice, Slovenská → Fryštát, autobusové nádraží | 0:22 0:47 1:07 1:27 (typed 6, 26, 51, 76) | 13:50–15:50: 13:52 14:17 14:37 14:57 15:22 15:47 / real 13:52 14:17 14:37 14:57 15:22 15:47 | 12/13/25 | ok | 4 |
| 738 | 738 | 90 | Fryštát, autobusové nádraží → Svibice, Slovenská | 0:12 0:34 1:04 1:22 (typed 3, 21, 41, 63) | 13:50–15:50: 14:04 14:34 14:52 15:12 15:34 / real 13:57 14:34 14:52 15:12 15:34 | 5/14/28 | ok | 4 |
| 743 | 743 | 480 | škola polská → konečná | 5:16 (typed 255) | 12:45–14:45: 13:16 / real 13:16 14:16 | 1/1/2 | ok | 1 |
| 743 | 743 | 480 | konečná → škola polská | 5:35 (typed 274) | 12:45–14:45: 13:35 / real 13:35 | 1/1/2 | ok | 1 |
| 743 | 743 Střítež | 480 | Obecní úřad → konečná | 0:05 1:05 2:05 3:05 4:05 6:05 7:05 (typed 4, 64, 124, 184, 304, 364, 424) | 15:30–17:30: 16:05 17:05 / real 16:05 17:05 | 7/7/8 | ok | 1 |
| 743 | 743 Střítež | 480 | konečná → Obecní úřad | 0:35 1:35 2:35 3:35 4:35 6:35 7:35 (typed 34, 94, 154, 214, 334, 394, 454) | 15:30–17:30: 15:35 16:35 / real 15:35 16:35 | 11/11/12 | ok | 1 |
| 745 | 745 Třanovice | 120 | konečná → křižovatka | 0:47 1:37 (typed 36, 106) | 14:10–16:10: 14:47 15:37 / real 14:47 15:37 | 5/5/13 | ok | 2 |
| 745 | 745 Třanovice | 120 | křižovatka → konečná | 0:05 1:05 (typed 4, 64) | 14:10–16:10: 15:05 16:05 / real 15:05 16:05 | 9/9/11 | ok | 2 |
| 747 | 747 | 60 | autobusová stanice → Obecní úřad | :35 (typed 34) | 15:30–17:30: 15:35 16:35 / real 15:35 16:35 | 3/3/7 | ok | 1 |
| 747 | 747 | 60 | Obecní úřad → autobusová stanice | :10 (typed 9) | 15:30–17:30: 16:10 17:10 / real 16:10 17:10 | 4/4/9 | ok | 1 |
| 750 | 750 | 60 | autobusová stanice → Frýdek, autobusové nádraží | :35 (typed 34) | 16:00–18:00: 16:35 17:35 / real 16:35 17:35 | 7/7/15 | ok | 3 |
| 750 | 750 | 60 | Frýdek, autobusové nádraží → autobusová stanice | :30 (typed 29) | 16:00–18:00: 16:30 17:30 / real 16:30 17:30 | 9/9/16 | ok | 3 |
| 754 | 754 | 120 | autobusová stanice → autobusová stanice | 0:06 0:21 1:36 (typed 35, 65, 80) | 13:30–15:30: 13:36 14:06 14:21 / real 13:36 14:06 14:21 15:26 | 10/10/19 | ok | 3 |
| 754 | 754 | 120 | autobusová stanice → autobusová stanice | 0:25 1:25 1:45 (typed 24, 44, 84) | 13:30–15:30: 13:45 14:25 15:25 / real 13:45 14:25 15:25 | 12/12/18 | ok | 3 |
| 773 | 773 | 480 | železniční stanice → Střelmá | 4:25 (typed 204) | 12:15–14:15: 12:25 / real 12:25 | 1/1/4 | ok | 1 |
| 773 | 773 | 480 | Střelmá → železniční stanice | 4:45 (typed 224) | 12:15–14:15: 12:45 / real 12:45 | 1/1/2 | ok | 1 |
| 783 | 783 | 180 | autobusová stanice → škola | 0:13 1:28 2:16 (typed 27, 75, 132) | 13:20–15:20: 13:28 14:16 15:13 / real 13:28 14:16 14:35 15:13 | 3/4/16 | ok | 3 |
| 783 | 783 | 180 | škola → autobusová stanice | 0:17 1:32 2:17 (typed 31, 76, 136) | 13:20–15:20: 13:32 14:17 15:17 / real 13:32 14:17 15:17 | 3/3/13 | ok | 3 |
| 783 | 783 Písečná | 90 | železniční stanice → točna Písečná | 0:35 (typed 64) | 13:20–15:20: 14:05 / real 14:05 14:52 | 2/2/10 | ok | 1 |
| 783 | 783 Písečná | 90 | točna Písečná → železniční stanice | 0:15 (typed 44) | 13:20–15:20: 13:45 15:15 / real 13:45 15:15 | 3/3/8 | ok | 1 |
| 783 | 783 Ski areál | 480 | autobusová stanice → Ski areál - Kempaland | 6:00 (typed 299) | 13:20–15:20: 14:00 / real 14:00 14:35 | 1/1/5 | ok | 1 |
| 783 | 783 Ski areál | 480 | Ski areál - Kempaland → autobusová stanice | untimed | | | | 1 |
| 786 | 786 | 480 | autobusová stanice → autobusová stanice | 5:38 (typed 277) | 13:30–15:30: 13:38 / real 13:38 | 1/1/1 | ok | 2 |
| 786 | 786 | 480 | autobusová stanice → autobusová stanice | 6:33 (typed 332) | 13:30–15:30: 14:33 / real 14:33 | 1/1/2 | ok | 2 |
| 787 | 787 | 240 | autobusová stanice → autobusová stanice | 1:25 (typed 24) | 13:00–17:00: 13:25 / real 13:25 14:15 15:40 | 1/1/10 | FEWER | 1 |
| 787 | 787 | 240 | autobusová stanice → autobusová stanice | 2:55 (typed 114) | 13:00–17:00: 14:55 / real 14:55 | 1/1/7 | ok | 1 |
| 787 | 787 Košařiska | 480 | železniční stanice → Milíř | 0:49 6:51 7:14 (typed 350, 373, 468) | 14:30–18:00: 14:51 15:14 16:49 / real 14:51 15:14 15:54 16:49 | 3/3/12 | ok | 2 |
| 787 | 787 Košařiska | 480 | Milíř → železniční stanice | 1:38 7:23 7:38 (typed 37, 382, 397) | 14:30–18:00: 15:23 15:38 17:38 / real 15:23 15:38 17:38 | 3/3/10 | ok | 2 |

The reasons, off-pattern trips and variants of each line are in its card note (`authoring/new_state_lines.py` NOTES). Every other line keeps
its 20 Oct values: its window departures and exact hits are the same on 15 Dec (compared leg by leg, not by typed value).

## Audits (all on `states/2026-12-15`)
- Step 4 (`../audit/step4_regional.py`): 186 timed legs, 184 ok (every-480 rows have their own `window`, so the test reads their slots). 787 out of Třinec FEWER by design (buses going to Jablunkov: Třinec 12:35,
  13:25, 14:15, 15:40, 18:30 out, Jablunkov 12:40, 14:55 back; every 240 at the rate back). 980 out of Ostrava EMPTY as before (owner check).
- Coverage: 903 afternoon stops, 808 on this sheet's lines, 95 on other sheets', 0 uncovered; and 0 on the per-kraj stop lists
  (`../kraj/tfj_stops.py`).
- Branch check: one flag, 371 Dubina 15:55 to Horní Sklenov (a branch trip off the 16:58 slot; as on the Novojičínsko sheet).
- Path check: 9 flags. New since 20 Oct: 704 16:37 / 17:04 (via Kanada, školy; named on the card) and 787 Košařiska's 17:38 (runs on from
  Bystřice to Třinec; named on the card). The rest as on 20 Oct (314's 15:36 ends at the station, 340's 14:15 at Revoluční, 980's 13:35,
  348's 15:16, 714's 13:37, 723's 16:00: variants named on their cards).
- Passing check (`../audit/passing_check.py`, PID rule): 25 lines EACH WAY (27 on 20 Oct). New: 343 (Čeladná station – Kněhyně shorts on the
  line's own road) and 365 (irregular line). 787 Košařiska and the 783 short-working sentence answer the Bystřice / Košařiska and Jablunkov
  flags; the rest are short workings and off-pattern trips named on their cards.
- Step 8 applied sheet-wide: 308's Záhoří trips (every stop on 318) and 358's Krytý bazén – Hyundai trips (every stop on 358 Steel) are
  listed, not lines; 748 (one round) listed.

## Through and switching buses
- Evidence read: Navaznosti `M` rows of the 11 Dec export, constant waits at every terminus (a trip ending where another line's starts within
  5 min, 12:30–19:00), the live map of 20 Oct (plates on two lines), `cr-plan/data/derived/interline.txt`.
- Modelled: 315 + 316 (one round, as before); 357 → 358 (Vojkovice 14:32 → Nošovice, střed 14:49, on as 358 14:50 to Frýdek: 357's
  way back, Nošovice timed like a terminus).
- 743 and 743 Střítež share the Řeka 13:35 hour in the Step 5 form: 743 Střítež every 480 with seven slots (14:05–20:05, 14:35–20:35), the
  school round (škola polská 13:16, Řeka 13:35) the eighth, so no real trip is typed twice.
- Regular but not yet one line: **348 + 349** at Bílá, zámeček (Navaznosti, timetable and the live map agree: 349's rounds are run by 348
  buses that come in from Frýdlant and leave as 348 to Ostravice). To be designed as one Simutrans line.
- One a day: 340 14:15 → 351 15:00 at Frýdek, Revoluční; 352 17:27 → 351 18:00.
- Not regular: 701 / 715 at Sosna nemocnice (8 swaps on 20 Oct, most buses stayed on one line), 721 / 722 / 723 at Český Těšín station
  (one pool), 732 / 754, 733 / 734, 786 / 787 (a few swaps each); constant-wait coincidences at the Třinec and Frýdek-Místek hubs.
- Into other sheets: 365 with 366 / 369 (Havířov), 371 with 374 / 376 (Novojičínsko); passenger connections only otherwise.

## Open
- **348 + 349 as one Simutrans line:** the 349 detour sits in 348 rounds that end at three different places (Frýdlant early, Ostravice
  late, Bílá in the evening), so no repeating circuit keeps every 348 stop served both ways; left as two lines with the switching named on
  both cards, to be designed with the coordinator.
- **Plan:** 8001 (S1 Ostrava-Svinov – Ostrava-Kunčice) and 8006's S6 Valašské Meziříčí / S6 Frenštát are on Frýdecko · Těšínsko only by the
  plan's service-number tie (no S1 station is in the area). 365 is also on `kraj/sheets/karvinsko.json`, 371 and 662 on `novojicinsko.json`.
  355 (plan: Novojičínsko) is on no page.

## Buses
Kept from the 20 Oct live map: its trips are mapped to the 15 Dec trips of the same licence and ends, nearest departure
(`data/raw/2026-10-20/trips_frozen.json`: 2200 mapped, 420 lost), and the 25 Oct roster is kept (`keep_roster`). 365, 371, 662: their buses
are on the Havířovsko and Novojičínsko rosters, so here they get designed buses until the coordinator moves them.

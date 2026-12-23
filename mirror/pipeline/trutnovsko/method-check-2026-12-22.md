# Method check, Trutnovsko, 22 Dec 2026

Timetable: export of 22 Dec 2026, Tue 12 Jan 2027 (every licence of a number; 10 numbers have two or three). Rules: `kb/rules/bus-sheets.md` "Simplified cards", `registers/HKK/briefs/BRIEF.md`. Draft = `_snapshots/hkk-2026-12-22/trutnovsko` (12 Dec).

## Summary

- Simutrans lines 58 → 61, timed rows 157 → 132, every-480 lines 36 → 24, buses 90 → 82. The draft held 425 and 405 too (8 buses, 2 lines), and not 408 to Adršpach.
- Run-ons marked "přímý vůz" (`registers/HKK/through.tsv`): 22 with the second trip 12:00-20:00, each in `through-links.tsv`: typed 301 + 421 (5 links), 407 + 451 (2), 423 + 424 (2), the same number going on (402, 417, 460: 5 links); 371 + 408 (6) typed on Náchodsko; two single links dropped. The three joins run every 120, so they add no every-480 line.
- Second round, 22 Dec, 22:30, after the independent review (`registers/HKK/2026-12-22/reports/review-trutnovsko.md`) and `briefs/RULINGS.md`: every exact row on its own real road (422, 417, 401 Křenov), 414 as the real round, 406 by Stav, 460 to the railway station, 401, 413 and 301 as one line each (3 buses less), 404, MHD Trutnov 7 and MHD Dvůr Králové 2 exact, 403 by Janské Lázně and 407 every hour (1 bus more each). Buses 83 → 82.
- Third round, 22:40, after the confirm report: 457 on a card of its own (1 bus), 975 back by Bukovina u Čisté and the Martinice railway station, four sentences. Buses 82 → 83. After it: Smiřice, Trotina on 410, and one sentence on 301 under To check.
- 23 Dec, 0:30, after the mended `settle_check.py` and `far_check.py` (`registers/PLK`): 423 runs on to Tmavý Důl every two hours again (1 bus more), three real trips named on 410 and 460. Buses 83 → 84.
- 23 Dec, 1:00: the coach 330801 is left out (last recorded on 26 August 2021, 3 records in all; `kb/rules/bus-sheets.md`: no record for a year or more). Its card and 2 buses are gone, no other value changed. Buses 84 → 82.
- The draft joins without a mark went apart: 453 + 410 (Pec 13:08 → 13:18, 15:08 → 15:18), 403 + 453 (Malá Úpa, 4 to 20 minutes), 452 + 413 (Vrchlabí 15:47 → 15:50, once), MHD Trutnov 1 + 5 (1 minute, three times, three places). Apart they need no more buses than joined with every trip typed: 453 + 410 every 120 would take 4 buses for 5, but the three trips of 453 to and from Malá Úpa then need a line of their own (a tie, so apart).
- Every licence of every number is read (406, 408 three; 301, 407, 410, 419, 451, 460, 522, 975 two or three). 691422, a second licence of 422 (Úpice – Trutnov), runs only from June 2027.
- Season: every licence was read for seven Tuesdays from January to November 2027. Only 169223 differs (16:45 from Pec in January to March and July, August; 17:10 otherwise), and the five Špindlerův Mlýn town and ski lines end in March.

## Busiest stretch of every line

Departures 12:00-20:00 on the stretch, each way (there / back), all Simutrans lines that run the number together.

| Line | Stretch | Real | Typed | Simutrans lines | Buses draft → now |
|---|---|---|---|---|---|
| 169223 | Kuks, odbočka – Trutnov, bus st. | 3 / 4 | 2 / 2 | 169223 e480 | 2 → 2 |
| 169230 | Vrchlabí, Herlíkovice – Špindlerův Mlýn, Volský Důl Kukačka | 1 / 1 | 1 / 1 | 169230 e480 | 1 → 1 |
| 330801 | Kopidlno, náměstí – Jičín, bus st. | 0 / 1 | 0 / 0 | – | 2 → 0 |
| 406 | Hostinné, bus st. – Hostinné, rail. st. | 10 / 11 | 11 / 11 | 406 e90; 406 Nová Paka e480 | 4 → 4 |
| 522 | Miletín, náměstí – Červená Třemešná, Jahodná | 7 / 8 | 8 / 8 | 522 e120; 522 Lanžov e120 | 4 → 2 |
| 408 | Radvanice, bus st. – Radvanice, rail. st. | 4 / 5 | 1 / 1 | 408 Jívka e480 | 1 → 1 |
| 301 | Úpice, most F. L. Riegra – Úpice, Veselka | 6 / 8 | 8 / 8 | 301 e120; 301 + 421 e120 | 5 → 3 |
| 421 | Havlovice, obecní úřad – Havlovice, lávka | 9 / 10 | 4 / 4 | – | 0 → 0 |
| 422 | Hajnice, rozcestí Maršov – Hajnice, Kyje | 2 / 2 | 2 / 2 | 422 e480 | 1 → 1 |
| 423 | Úpice, most F. L. Riegra – Úpice, most II. odboje | 6 / 7 | 8 / 12 | 423 e120; 423 Tmavý Důl e120; 423 + 424 e120 | 1 → 3 |
| 424 | Úpice, Sychrov – Úpice, most II. odboje | 4 / 3 | 3 / 3 | 424 e480 | 0 → 1 |
| 451 | Choustníkovo Hradiště – Dvůr Králové, Zboží | 3 / 4 | 4 / 4 | – | 3 → 0 |
| 975 | Jilemnice, bus st. – Jilemnice, pod rail. st. | 3 / 4 | 4 / 4 | 975 e240; 975 Souvrať e240 | 2 → 2 |
| 690101 | Trutnov, bus st. – Mladé Buky, železniční zastávka | 3 / 2 | 2 / 2 | 690101 e480 | 3 → 3 |
| 690102 | Trutnov, bus st. – Pilníkov, náměstí | 0 / 2 | 2 / 2 | 690102 e480 | 2 → 3 |
| 400 | Vrchlabí, bus st. – Lánov, bus st. | 7 / 6 | 8 / 8 | 400 e120; 400 Mladé Buky e120 | 2 → 2 |
| 401 | Trutnov, rail. st. – Trutnov, bus st. | 15 / 15 | 16 / 16 | 401 e120; 401 Křenov e480 | 5 → 4 |
| 402 | Vlčice, železniční zastávka – Vlčice, hostinec | 6 / 6 | 10 / 10 | 402 e90 | 1 → 1 |
| 403 | Svoboda nad Úpou, náměstí – Janské Lázně, kolonáda | 4 / 4 | 6 / 6 | 403 e480 | 2 → 2 |
| 404 | Svoboda nad Úpou, bus st. – Svoboda nad Úpou, náměstí | 4 / 2 | 3 / 3 | 404 e480 | 0 → 1 |
| 407 | Hajnice, Horní Žďár, odbočka Hajnice – Hajnice, u rybníka | 7 / 6 | 8 / 8 | 407 + 451 e120; 407 e120 | 2 → 4 |
| 410 | Trutnov, bus st. – Trutnov, rail. st. | 8 / 8 | 8 / 8 | 410 e120; 410 Dvůr Králové e120 | 1 → 4 |
| 413 | Vrchlabí, bus st. – Lánov, bus st. | 7 / 5 | 8 / 8 | 413 e120 | 2 → 2 |
| 419 | Kohoutov, obecní úřad – Kohoutov, pekárna | 3 / 4 | 5 / 5 | 419 e90 | 1 → 1 |
| 452 | Hostinné, bus st. – Hostinné, Husitská | 2 / 1 | 2 / 2 | 452 e480 | 1 → 1 |
| 453 | Pec pod Sněžkou, Velká Úpa, Vavřincův Důl – Pec pod Sněžkou, Velká Úpa, Barrandov | 6 / 6 | 8 / 8 | 453 e120; 453 Svoboda e480 | 4 → 3 |
| 454 | Dolní Dvůr, náměstí – Dolní Dvůr, odbočka Hádek | 5 / 5 | 8 / 8 | 454 e60 | 1 → 1 |
| 455 | Dolní Kalná, bus st. – Dolní Kalná, střed | 3 / 4 | 4 / 4 | 455 e120 | 1 → 1 |
| 456 | Vrchlabí, bus st. – Vrchlabí, náměstí T. G. Masaryka | 3 / 3 | 3 / 3 | 456 e480 | 1 → 1 |
| 460 | Hostinné, bus st. – Rudník, Arnultovice, tenisové kurty | 9 / 8 | 11 / 11 | 460 e60; 460 Čermná e90; 460 AKWEL e480; 460 Lázně Fořt e480 | 3 → 4 |
| 414 | Dvůr Králové, pošta – Dvůr Králové, bus st. | 7 / 7 | 8 / 8 | 414 e240 | 1 → 1 |
| 415 | Dvůr Králové, bus st. – Dvůr Králové, 5. května | 5 / 4 | 5 / 5 | 415 e180 | 1 → 1 |
| 417 | Dvůr Králové, nad železniční stanicí – Dvůr Králové, rail. st. | 2 / 3 | 2 / 2 | 417 e480 | 1 → 1 |
| 457 | Borovnice, Walraven – Borovnice, škola | 1 / 1 | 2 / 2 | 457 e480 | 0 → 1 |
| 462 | Mostek, bus st. – Mostek, Debrné, studánka | 1 / 2 | 2 / 2 | 462 e480 | 2 → 2 |
| 695211 | Trutnov, Polská – Trutnov, rail. st. | 20 / 18 | 24 / 24 | MHD Trutnov 1 e20 | 3 → 3 |
| 695212 | Trutnov, Horní Staré Město, hřiště – Trutnov, Horní Staré Město, Zelená Louka | 4 / 3 | 4 / 4 | MHD Trutnov 2 e120 | 1 → 1 |
| 695213 | Trutnov, bus st. – Trutnov, rail. st. | 1 / 1 | 0 / 0 | – | 0 → 0 |
| 695214 | Trutnov, Poříčí, viadukty – Trutnov, Poříčí, elektrárna | 8 / 8 | 8 / 8 | MHD Trutnov 4 e60 | 2 → 2 |
| 695215 | Trutnov, Voletiny, točna – Trutnov, Poříčí, rail. st. střed | 1 / 2 | 2 / 0 | MHD Trutnov 5 e480 | 1 → 1 |
| 695216 | Trutnov, Horní Staré Město, hřiště – Trutnov, Horní Staré Město, Zelená Louka | 8 / 8 | 8 / 8 | MHD Trutnov 6 e60 | 3 → 1 |
| 695217 | Trutnov, Bojiště – Trutnov, hřbitov | 5 / 4 | 5 / 5 | MHD Trutnov 7 e480 | 1 → 1 |
| 695481 | Dvůr Králové, Vánoční ozdoby – Dvůr Králové, Poděbradova | 9 / 9 | 12 / 12 | MHD Dvůr Králové 1 e40 | 1 → 1 |
| 695482 | Dvůr Králové, pošta – Dvůr Králové, oční škola | 4 / 4 | 6 / 6 | MHD Dvůr Králové 2 e480 | 1 → 1 |
| 695901 | Špindlerův Mlýn, centrum - Lomnice – Špindlerův Mlýn, Svatý Petr, skiareál | 7 / 7 | 11 / 11 | Skibus 2 e45 | 1 → 1 |
| 695902 | Špindlerův Mlýn, parkovací terminál – Špindlerův Mlýn, Bedřichov, Jánošík | 7 / 7 | 16 / 16 | Skibus 3 e60 | 1 → 1 |
| 696001 | Špindlerův Mlýn, Parkoviště P2 - Hromovka a Svatý Petr – Špindlerův Mlýn, zotavovna Grand | 5 / 6 | 8 / 8 | 696001 e60 | 1 → 1 |
| 696002 | Špindlerův Mlýn, Bedřichov, Montana – Špindlerův Mlýn, Bedřichov, Harmony | 0 / 0 | 0 / 0 | – | 0 → 0 |
| 696003 | Špindlerův Mlýn, Parkoviště P2 - Hromovka a Svatý Petr – Špindlerův Mlýn, Bedřichov, Montana | 4 / 4 | 6 / 6 | Skibus 1 e80 | 1 → 1 |
| 696480 | Vrchlabí, Penzion pro seniory – Vrchlabí, Nerudova | 9 / 8 | 8 / 9 | MHD Vrchlabí e90; MHD Vrchlabí Herlíkovice e480; MHD Vrchlabí Střelnice e480 | 2 → 3 |

## Line by line

### 169223

Rate of the way back: three coaches to Praha in the afternoon, two from it. 13:17 and 16:15 typed, 16:45 (30 minutes later, winter) left off: with a third pair (the 10:55 from Praha, which would come back at 18:55 as a ghost) 4 buses instead of 2. The 12:40 road with all stops, 178 minutes; the 16:20 takes 153.

- Draft: 169223 (every 480, 2 rows, 2 b).
- **169223**, every 480, 2 buses: Praha, Černý Most → Pec pod Sněžkou, bus st. 12:40 16:20 (typed 219 439), 178 min; Pec pod Sněžkou, bus st. → Praha, Černý Most 13:17 16:15 (typed 256 434), 163 min.
- Real trips that leave 12:00-20:00 (5): 12:40 Černý Most → bus st.; 13:17 bus st. → Černý Most; 16:15 bus st. → Černý Most; 16:20 Černý Most → bus st.; 16:45 bus st. → Černý Most.

### 169230

Once each way, exact.

- Draft: 169230 (every 480, 2 rows, 1 b).
- **169230**, every 480, 1 bus: Praha, Černý Most → Špindlerův Mlýn, bus st. 17:45 (typed 44), 145 min; Špindlerův Mlýn, bus st. → Praha, Černý Most 13:05 (typed 244), 160 min.
- Real trips that leave 12:00-20:00 (1): 13:05 bus st. → Černý Most.

### 330801



- Draft: 330801 (every 480, 2 rows, 2 b).
- Real trips that leave 12:00-20:00 (1): 15:30 Pomezní Boudy → Hlavní nádraží.

### 406

Every 120 needs 3 buses as well and gives 4 of 5 trips; every 90 gives 5 or 6 with 3 buses, and its minutes at Nová Paka (:00 / :30) are the real 13:30, 15:00, 18:00. From Jičín on the road of the 12:32 by Úbislavice, Stav (107 minutes, 9 to turn): Stav has 8 for 5. Nová Paka – Jičín needs 9 out and 8 back: three exact pairs beside it, also by Stav. Lužany (one real trip) is served by 507.

- Draft: 406 (every 120, 2 rows, 3 b); 406 Nová Paka (every 480, 2 rows, 1 b).
- **406**, every 90, 3 buses: Trutnov, bus st. → Jičín, bus st. 12:10 13:40 15:10 16:40 18:10 19:40 (typed 39), 103 min; Jičín, bus st. → Trutnov, bus st. 12:32 14:02 15:32 17:02 18:32 (typed 61), 107 min.
- **406 Nová Paka**, every 480, 1 bus: Nová Paka, bus st. → Jičín, bus st. 13:00 14:30 17:00 (typed 239 329 479), 27 min; Jičín, bus st. → Nová Paka, bus st. 13:34 15:04 17:32 (typed 31 273 363), 26 min.
- Real trips that leave 12:00-20:00 (17): 12:32 bus st. → bus st.; 12:40 bus st. → bus st.; 13:00 bus st. → bus st.; 13:30 bus st. → bus st.; 13:34 bus st. → bus st.; 13:40 bus st. → bus st.; 14:04 bus st. → bus st.; 14:30 bus st. → bus st.; 14:32 bus st. → bus st.; 14:38 bus st. → bus st.; 15:04 bus st. → bus st.; 15:32 bus st. → bus st.; 16:32 bus st. → bus st.; 16:40 bus st. → bus st.; 17:00 bus st. → bus st.; 17:32 bus st. → bus st.; 18:10 bus st. → bus st..

### 522

Every 60 fits the real :35 and holds the short trips to Miletín. Lanžov has stops of its own: the hourly line alternates (two lines every 120, 1 bus each), which costs no bus; each line goes by Lanžov one way, so that both real Lanžov trips are typed (12:30 as 12:35 from Dvůr Králové, 14:35 exact from Hořice). The straight road has 4 departures for 5 real ones from Dvůr Králové and 4 for 4 from Hořice. Turns 9 to 17 minutes. Lanžov on its real minutes beside an hourly line: 3 buses.

- Draft: 522 (every 480, 2 rows, 3 b); 522 Lanžov (every 480, 2 rows, 1 b).
- **522**, every 120, 1 bus: Dvůr Králové, bus st. → Hořice, bus st. 13:35 15:35 17:35 19:35 (typed 34), 43 min; Hořice, bus st. → Dvůr Králové, bus st. 12:35 14:35 16:35 18:35 (typed 94), 51 min.
- **522 Lanžov**, every 120, 1 bus: Dvůr Králové, bus st. → Hořice, bus st. 12:35 14:35 16:35 18:35 (typed 94), 48 min; Hořice, bus st. → Dvůr Králové, bus st. 13:35 15:35 17:35 19:35 (typed 34), 45 min.
- Real trips that leave 12:00-20:00 (15): 12:30 bus st. → bus st.; 12:35 bus st. → bus st.; 13:35 bus st. → bus st.; 13:35 bus st. → bus st.; 14:10 bus st. → náměstí; 14:27 náměstí → bus st.; 14:35 bus st. → bus st.; 14:35 bus st. → bus st.; 15:35 bus st. → bus st.; 15:35 bus st. → bus st.; 16:35 bus st. → bus st.; 16:35 bus st. → bus st.; 17:23 bus st. → náměstí; 17:35 bus st. → bus st.; 18:23 bus st. → náměstí.

### 408

Three trips each way go on as 371 and 371 as 408: typed on Náchodsko (every 120, Trutnov :38 in even hours, which also covers the 18:35 to Horní Vernéřovice). Read in its schedule on 22 Dec 21:25. Left for this page: the Jívka factory trip, exact.

- Draft: 408 Jívka (every 480, 2 rows, 1 b).
- **408 Jívka**, every 480, 1 bus: Trutnov, bus st. → Jívka, SKJ 13:35 (typed 274), 35 min; Jívka, SKJ → Trutnov, bus st. 14:12 (typed 311), 35 min.
- Real trips that leave 12:00-20:00 (9): 12:30 železniční zastávka → bus st.; 12:35 bus st. → železniční zastávka; 13:35 bus st. → SKJ; 14:12 SKJ → bus st.; 14:32 bus st. → železniční zastávka; 14:35 železniční zastávka → bus st.; 16:30 železniční zastávka → bus st.; 16:40 bus st. → železniční zastávka; 18:35 bus st. → bus st..

### 301

Real 8 from Trutnov to Úpice, 6 back. One trip each way runs through to Náchod and needs 2 buses whether once in 480 or every 120. Every 120 they also have the time for the short round Náchod – Červený Kostelec between (Náchod 15:58 → 16:05, 16:25 → 16:35, 16:55 → 17:05, all real minutes): one line of four rows, 2 buses (apart 3), turns 7 to 10 minutes. In the hours between 301 + 421 (Trutnov :35, exact 15:35; Maršov :31, exact 12:31 and 16:31), 1 bus. 300 (Náchodsko) runs hourly on the same road Úpice – Náchod at the other half hour. Dropped: 301 14:15 → 422 14:43 (one link, would need a third line from Trutnov) and 300 18:55 → 301 19:00 (one link).

- Draft: 301 (every 480, 2 rows, 2 b); 301 Náchod (every 480, 2 rows, 1 b); 301 Úpice (every 480, 2 rows, 1 b); 301 + 421 (every 480, 4 rows, 1 b).
- **301**, every 120, 2 buses: Trutnov, bus st. → Náchod, bus st. 12:40 14:40 16:40 18:40 (typed 99), 78 min; Náchod, bus st. → Červený Kostelec, bus st. 12:05 14:05 16:05 18:05 (typed 64), 20 min; Červený Kostelec, bus st. → Náchod, bus st. 12:35 14:35 16:35 18:35 (typed 94), 20 min; Náchod, bus st. → Trutnov, bus st. 13:05 15:05 17:05 19:05 (typed 4), 85 min.
- **301 + 421**, every 120, 1 bus: Trutnov, bus st. → Úpice, most F. L. Riegra 13:35 15:35 17:35 19:35 (typed 34), 26 min; Úpice, most F. L. Riegra → Maršov u Úpice, garáž without a time, as 421, 17 min; Maršov u Úpice, garáž → Úpice, most F. L. Riegra 12:31 14:31 16:31 18:31 (typed 90), 19 min; Úpice, most F. L. Riegra → Trutnov, bus st. without a time, as 301, 28 min.
- Real trips that leave 12:00-20:00 (24): 12:35 bus st. → most F. L. Riegra; 12:35 bus st. → bus st.; 12:57 most F. L. Riegra → bus st.; 13:05 bus st. → bus st.; 13:35 bus st. → bus st.; 13:40 bus st. → most II. odboje; 13:42 most F. L. Riegra → bus st.; 14:05 bus st. → bus st.; 14:15 bus st. → most F. L. Riegra; 14:15 most II. odboje → bus st.; 14:30 bus st. → bus st.; 14:40 bus st. → bus st.; 14:53 bus st. → bus st.; 15:05 bus st. → bus st.; 15:35 bus st. → most F. L. Riegra; 16:05 bus st. → bus st.; 16:35 bus st. → most II. odboje; 16:35 bus st. → bus st.; 16:52 most F. L. Riegra → bus st.; 17:35 bus st. → most II. odboje; 18:05 bus st. → bus st.; 19:00 bus st. → bus st.; 19:05 bus st. → most II. odboje; 19:55 bus st. → bus st..

### 421

Only Úpice – Maršov u Úpice, garáž is ours: 642421/9, 11, 15 out and 10, 48, 16 back (3 / 3), typed 4 / 4 as 301 + 421. The rest is on Náchodsko (421 and 421 Světlá, together hourly at :35 / :37), its 18:37 by Maršov included.

- Real trips that leave 12:00-20:00 (22): 12:03 náměstí → rail. st.; 12:05 most F. L. Riegra → garáž; 12:31 garáž → most F. L. Riegra; 12:35 most F. L. Riegra → náměstí; 12:37 rail. st. → most F. L. Riegra; 13:02 most F. L. Riegra → garáž; 13:21 garáž → most F. L. Riegra; 13:35 most F. L. Riegra → rail. st.; 13:37 rail. st. → most F. L. Riegra; 14:35 most F. L. Riegra → rail. st.; 14:37 rail. st. → most F. L. Riegra; 15:00 náměstí → náměstí; 15:15 náměstí → náměstí; 15:35 most F. L. Riegra → rail. st.; 15:38 rail. st. → most F. L. Riegra; 16:05 most F. L. Riegra → garáž; 16:31 garáž → most F. L. Riegra; 16:35 most F. L. Riegra → rail. st.; 16:37 rail. st. → most F. L. Riegra; 17:35 most F. L. Riegra → obecní úřad; 18:37 most F. L. Riegra → rail. st.; 18:39 rail. st. → most F. L. Riegra.

### 422

Two rounds, exact, four rows: back at 14:17 through Radeč (its only bus there), at 15:09 through Maršov.

- Draft: 422 (every 480, 2 rows, 1 b).
- **422**, every 480, 1 bus: Úpice, most F. L. Riegra → Hajnice, obecní úřad 13:52 (typed 291), 23 min; Hajnice, obecní úřad → Úpice, most F. L. Riegra 14:17 (typed 316), 16 min; Úpice, most F. L. Riegra → Hajnice, obecní úřad 14:43 (typed 342), 24 min; Hajnice, obecní úřad → Úpice, most F. L. Riegra 15:09 (typed 368), 24 min.
- Real trips that leave 12:00-20:00 (4): 13:52 most F. L. Riegra → obecní úřad; 14:17 obecní úřad → most F. L. Riegra; 14:43 most F. L. Riegra → obecní úřad; 15:09 obecní úřad → most F. L. Riegra.

### 423

Malé Svatoňovice :05 and Úpice :38 hourly is what 423 and 424 give together (7 / 7). In odd hours the bus goes on to Odolov and Tmavý Důl, exact at Úpice 13:38, 15:38, 17:38 and at Malé Svatoňovice 15:05, 17:05, 19:05 back; in even hours it turns at Malé Svatoňovice. Two lines every 120, 1 bus each; one hourly line to Malé Svatoňovice took 1 bus, but Úpice and Batňovice had no straight bus to Petrovice, Strážkovice, Odolov and Tmavý Důl (3 real). The real wait of 12 to 15 minutes at Malé Svatoňovice is left out (29 minutes for 41 and 44). The round Tmavý Důl 14:19 → 15:32 with its two marked run-ons is one Simutrans line, every 120. Velké Svatoňovice, pomník has 3 direct buses to Úpice for 4 real ones; Velké Svatoňovice, Valy has the hourly 423.

- Draft: 423 + 424 (every 480, 7 rows, 1 b).
- **423**, every 120, 1 bus: Malé Svatoňovice, rail. st. → Suchovršice, hasičská zbrojnice 12:05 14:05 16:05 18:05 (typed 64), 16 min; Suchovršice, hasičská zbrojnice → Malé Svatoňovice, rail. st. 12:33 14:33 16:33 18:33 (typed 92), 17 min.
- **423 Tmavý Důl**, every 120, 1 bus: Suchovršice, hasičská zbrojnice → Rtyně v Podkrkonoší, Tmavý Důl 13:33 15:33 17:33 19:33 (typed 32), 29 min; Rtyně v Podkrkonoší, Tmavý Důl → Suchovršice, hasičská zbrojnice 12:52 14:52 16:52 18:52 (typed 111), 29 min.
- **423 + 424**, every 120, 1 bus: Rtyně v Podkrkonoší, Tmavý Důl → Úpice, most F. L. Riegra 12:19 14:19 16:19 18:19 (typed 78), 26 min; Úpice, most F. L. Riegra → Malé Svatoňovice, rail. st. without a time, as 424, 32 min; Malé Svatoňovice, rail. st. → Rtyně v Podkrkonoší, Tmavý Důl without a time, as 423, 12 min.
- Real trips that leave 12:00-20:00 (15): 13:05 rail. st. → hasičská zbrojnice; 13:33 hasičská zbrojnice → Tmavý Důl; 14:19 Tmavý Důl → most F. L. Riegra; 14:37 Veselka → rail. st.; 15:05 rail. st. → hasičská zbrojnice; 15:20 rail. st. → Tmavý Důl; 15:26 hasičská zbrojnice → most F. L. Riegra; 15:38 most F. L. Riegra → Odolov; 15:40 Tmavý Důl → hasičská zbrojnice; 16:30 hasičská zbrojnice → rail. st.; 16:43 Odolov → hasičská zbrojnice; 17:37 Veselka → Tmavý Důl; 18:05 rail. st. → Veselka; 18:37 Veselka → rail. st.; 18:42 Tmavý Důl → most F. L. Riegra.

### 424

What the round leaves: 12:33 and 15:33 out, 13:06 and 16:00 back, exact, and a third pair for the 17:42 round (Úpice 17:30, Bohuslavice 18:00).

- **424**, every 480, 1 bus: Úpice, most F. L. Riegra → Trutnov, Bohuslavice 12:33 15:33 17:30 (typed 29 212 392), 26 min; Trutnov, Bohuslavice → Úpice, most F. L. Riegra 13:06 16:00 18:00 (typed 59 245 419), 26 min.
- Real trips that leave 12:00-20:00 (6): 12:32 Veselka → Bohuslavice; 13:06 Bohuslavice → most F. L. Riegra; 14:47 most F. L. Riegra → rail. st.; 15:33 most F. L. Riegra → Bohuslavice; 16:00 Bohuslavice → Veselka; 17:42 most II. odboje → most F. L. Riegra.

### 451

Runs with 407 (two marked run-ons 12:00-20:00, one more at 20:49). Dvůr Králové – Jaroměř 4 / 4 for 3 / 2 real. The 12:50 Hradec Králové – Vrchlabí (left Vrchlabí 5:32) is a bus going home: Hradec Králové – Dvůr Králové 7 out, 3 back with 410.

- Draft: 451 + 407 (every 480, 4 rows, 3 b).
- Real trips that leave 12:00-20:00 (7): 12:50 Terminál HD → bus st.; 13:40 17. listopadu → parkoviště; 14:10 bus st. → Terminál HD; 15:25 Terminál HD → bus st.; 16:20 bus st. → Terminál HD; 17:31 Terminál HD → bus st.; 18:55 bus st. → Terminál HD.

### 975

Every 120 with 2 buses. The road by Souvrať has the 15:33 back only, Horní Brusnice the 13:38 and 17:33: two lines every 240, 1 bus each, keep both without a bus more. The 975 back has the stops of the 17:33 (Studenec, u Trojice and Bukovina u Čisté) with the Martinice railway station put in as on the 5:36, 78 minutes for 76; no other line on the pages serves that station.

- Draft: 975 (every 120, 2 rows, 2 b).
- **975**, every 240, 1 bus: Dvůr Králové, bus st. → Jilemnice, bus st. 15:21 19:21 (typed 140), 68 min; Jilemnice, bus st. → Dvůr Králové, bus st. 13:33 17:33 (typed 32), 78 min.
- **975 Souvrať**, every 240, 1 bus: Dvůr Králové, bus st. → Jilemnice, bus st. 13:13 17:13 (typed 12), 68 min; Jilemnice, bus st. → Dvůr Králové, bus st. 15:33 19:33 (typed 152), 73 min.
- Real trips that leave 12:00-20:00 (7): 13:13 bus st. → bus st.; 13:38 bus st. → bus st.; 15:21 bus st. → bus st.; 15:33 bus st. → bus st.; 17:13 bus st. → bus st.; 17:33 bus st. → bus st.; 19:28 bus st. → bus st..

### 690101

Two each way, exact, 3 buses.

- Draft: 690101 (every 480, 2 rows, 3 b).
- **690101**, every 480, 3 buses: Pec pod Sněžkou, bus st. → Praha, Černý Most 12:05 14:10 (typed 184 309), 180 min; Praha, Černý Most → Pec pod Sněžkou, bus st. 14:45 16:50 (typed 344 469), 175 min.
- Real trips that leave 12:00-20:00 (4): 12:05 bus st. → Černý Most; 14:10 bus st. → Černý Most; 14:45 Černý Most → bus st.; 16:50 Černý Most → bus st..

### 690102

Two each way, exact, 3 buses; the way to Praha is in the morning, so it shows again at 14:55 and 17:55 (no other way with two coaches).

- Draft: 690102 (every 480, 2 rows, 2 b).
- **690102**, every 480, 3 buses: Trutnov, bus st. → Praha, Černý Most 14:55 17:55 (typed 54 354), 132 min; Praha, Černý Most → Trutnov, bus st. 15:55 18:05 (typed 64 414), 134 min.
- Real trips that leave 12:00-20:00 (2): 15:55 Černý Most → bus st.; 18:05 Černý Most → bus st..

### 400

Every 60 with 2 buses, split by road, because each road has stops of its own: each bus out by one road and back by the other. The real 13:33 to 16:37 do the same; the 16:30 and 18:30 from Trutnov and the 12:37 and 18:37 from Vrchlabí go through the town, so the 18:30 has its town stops an hour from a slot.

- Draft: 400 (every 120, 2 rows, 1 b); 400 Mladé Buky (every 120, 2 rows, 1 b).
- **400**, every 120, 1 bus: Trutnov, bus st. → Vrchlabí, bus st. 12:30 14:30 16:30 18:30 (typed 89), 50 min; Vrchlabí, bus st. → Trutnov, bus st. 13:35 15:35 17:35 19:35 (typed 34), 49 min.
- **400 Mladé Buky**, every 120, 1 bus: Trutnov, bus st. → Vrchlabí, bus st. 13:30 15:30 17:30 19:30 (typed 29), 50 min; Vrchlabí, bus st. → Trutnov, bus st. 12:37 14:37 16:37 18:37 (typed 96), 49 min.
- Real trips that leave 12:00-20:00 (13): 12:30 bus st. → bus st.; 12:37 bus st. → bus st.; 13:33 bus st. → bus st.; 13:33 bus st. → bus st.; 14:30 bus st. → bus st.; 14:37 bus st. → bus st.; 15:30 bus st. → bus st.; 15:40 bus st. → bus st.; 16:30 bus st. → bus st.; 16:37 bus st. → bus st.; 17:37 bus st. → pošta; 18:30 bus st. → bus st.; 18:37 bus st. → bus st..

### 401

Real minutes: buses that arrive through Poříčí at :27 leave the other way round at :33, those that arrive at :48 leave at :13. So one line every 120 with four rows and 3 buses (three lines took 4): turns of 6 and 25 minutes with the usual 74 and 75 minutes; the 12:13 really takes 79 minutes and would have 1 minute (the real one leaves at 13:38). The way round by Babí alternates Královec / Lampertice, exact but 18:45. Křenov: the two real rounds, four rows, exact: the second out by Lampertice to Bernartice, náměstí. Lampertice → Bernartice 5 for 6 (the sixth is the 11:33 from Trutnov, there after 12:00), Královec 5 for 5. Left off: 15:07 Žacléř – Trutnov by Královec, then straight to Trutnov, not by Poříčí; Žacléř → Trutnov 14 real, 16 typed. It could be a fifth row of 401 Křenov without a bus; left named, because no village gets thinner.

- Draft: 401 (every 60, 1 rows, 2 b); 401 Babí, Lampertice (every 120, 1 rows, 1 b); 401 Babí, Královec (every 120, 1 rows, 1 b); 401 Křenov (every 480, 2 rows, 1 b).
- **401**, every 120, 3 buses: Trutnov, bus st. → Trutnov, bus st. 12:13 14:13 16:13 18:13 (typed 72), 74 min; Trutnov, bus st. → Trutnov, bus st. 13:33 15:33 17:33 19:33 (typed 32), 75 min; Trutnov, bus st. → Trutnov, bus st. 13:13 15:13 17:13 19:13 (typed 12), 74 min; Trutnov, bus st. → Trutnov, bus st. 12:33 14:33 16:33 18:33 (typed 92), 75 min.
- **401 Křenov**, every 480, 1 bus: Žacléř, náměstí → Bernartice, Křenov 13:02 (typed 241), 25 min; Bernartice, Křenov → Žacléř, náměstí 13:33 (typed 272), 24 min; Žacléř, náměstí → Bernartice, náměstí 14:12 (typed 311), 16 min; Bernartice, náměstí → Žacléř, náměstí 14:40 (typed 339), 17 min.
- Real trips that leave 12:00-20:00 (20): 12:13 bus st. → bus st.; 12:33 bus st. → bus st.; 13:02 náměstí → Křenov; 13:13 bus st. → bus st.; 13:33 Křenov → náměstí; 13:38 bus st. → bus st.; 14:10 bus st. → bus st.; 14:12 náměstí → náměstí; 14:33 bus st. → bus st.; 14:40 náměstí → náměstí; 15:07 náměstí → bus st.; 15:13 bus st. → bus st.; 15:33 bus st. → bus st.; 16:13 bus st. → bus st.; 16:33 bus st. → bus st.; 17:13 bus st. → náměstí; 17:33 bus st. → bus st.; 18:13 bus st. → bus st.; 18:45 bus st. → bus st.; 19:33 bus st. → bus st..

### 402

Four each way. Every 120 and every 90 both take 1 bus; every 90 keeps 14:30, 16:05 and 17:35. All to Pilníkov, the end of two of the four; the two that turn at Horní Staré Buky are 11 minutes shorter.

- Draft: 402 (every 90, 2 rows, 1 b).
- **402**, every 90, 1 bus: Trutnov, bus st. → Pilníkov, náměstí 13:05 14:35 16:05 17:35 19:05 (typed 4), 41 min; Pilníkov, náměstí → Trutnov, bus st. 12:18 13:48 15:18 16:48 18:18 19:48 (typed 47), 43 min.
- Real trips that leave 12:00-20:00 (8): 12:05 bus st. → náměstí; 12:47 náměstí → bus st.; 14:30 bus st. → náměstí; 15:12 náměstí → bus st.; 16:05 bus st. → točna; 16:38 točna → bus st.; 17:35 bus st. → točna; 18:08 točna → bus st..

### 403

Three out, two back (the third bus goes on as 453, 16:21, everyone changes): exact, on the road by Janské Lázně of the 14:55 and 17:15, 2 buses. On the road of the 12:50 with a bent 17:55 it would be 1 bus, but nobody could ride from Janské Lázně, kolonáda to Malá Úpa. The 15:20 from Malá Úpa is the way back of the third bus.

- Draft: 403 + 453 (every 480, 4 rows, 2 b).
- **403**, every 480, 2 buses: Trutnov, bus st. → Malá Úpa, Pomezní Boudy 12:50 14:55 17:15 (typed 14 229 354), 66 min; Malá Úpa, Pomezní Boudy → Trutnov, bus st. 13:45 15:20 17:55 (typed 54 284 379), 66 min.
- Real trips that leave 12:00-20:00 (5): 12:50 bus st. → Pomezní Boudy; 13:45 Pomezní Boudy → bus st.; 14:55 bus st. → Pomezní Boudy; 17:15 bus st. → Pomezní Boudy; 17:55 Pomezní Boudy → bus st..

### 404

Two real runs of its own from Trutnov (13:50 to Pec, 19:15), two short ones from Svoboda (12:48, 16:48), back 13:05 (to Svoboda) and 16:55: exact, three pairs, 1 bus. The 13:50 to Pec is the slot 13:50 of 410, which leaves out Dolní Staré Město and Kalná Voda: Kalná Voda → Horní Maršov 3 for 4.

- **404**, every 480, 1 bus: Trutnov, bus st. → Janské Lázně, kolonáda 12:24 16:24 19:15 (typed 134 203 443), 30 min; Janské Lázně, kolonáda → Trutnov, bus st. 13:05 16:55 19:50 (typed 169 244 474), 30 min.
- Real trips that leave 12:00-20:00 (6): 12:48 bus st. → kolonáda; 13:05 kolonáda → bus st.; 13:50 bus st. → bus st.; 16:48 bus st. → kolonáda; 16:55 kolonáda → bus st.; 19:15 bus st. → kolonáda.

### 407

Trutnov – Dvůr Králové 5 / 6 real, typed 8 / 8, every hour: 407 + 451 every 120 (13:35, 15:35 and Jaroměř 15:25 exact) and 407 alone every 120 in the other hours (14:35, 18:45; 12:40, 14:43, 16:43). 4 buses; every 240 alone it was 1 bus less, but the 14:43 from Dvůr Králové had nothing within 50 minutes.

- Draft: 407 (every 480, 2 rows, 2 b).
- **407 + 451**, every 120, 2 buses: Trutnov, bus st. → Dvůr Králové, bus st. 13:35 15:35 17:35 19:35 (typed 34), 41 min; Dvůr Králové, bus st. → Jaroměř, Terminál HD without a time, as 451, 28 min; Jaroměř, Terminál HD → Dvůr Králové, bus st. 13:25 15:25 17:25 19:25 (typed 24), 24 min; Dvůr Králové, bus st. → Trutnov, bus st. without a time, as 407, 44 min.
- **407**, every 120, 2 buses: Trutnov, bus st. → Dvůr Králové, bus st. 12:35 14:35 16:35 18:35 (typed 94), 41 min; Dvůr Králové, bus st. → Trutnov, bus st. 12:43 14:43 16:43 18:43 (typed 102), 47 min.
- Real trips that leave 12:00-20:00 (11): 12:40 17. listopadu → bus st.; 13:35 bus st. → bus st.; 13:40 bus st. → bus st.; 14:35 bus st. → bus st.; 14:43 17. listopadu → bus st.; 15:35 bus st. → bus st.; 15:53 bus st. → bus st.; 16:43 bus st. → bus st.; 16:50 bus st. → bus st.; 17:55 bus st. → bus st.; 18:45 bus st. → bus st..

### 410

To Pec two real trips each way and one more back; through to Trutnov four out and three back. Every 120 all the way, 3 buses; it takes in 404 13:50 (Trutnov – Pec), 410 18:03 on to Svoboda and 18:15 Trutnov – Dvůr Králové. Left off as buses going home: 13:40 and 16:55 from Hradec Králové. The short line is exact. Towards Hradec Králové 410 also stops at Smiřice, Trotina, 2 minutes after Holohlavy, where really only 306 stops twice (6:08, 7:14): 150 minutes for 149, 39 minutes left at Hradec Králové before, 38 now.

- Draft: 410 Dvůr Králové (every 120, 2 rows, 1 b).
- **410**, every 120, 3 buses: Hradec Králové, Terminál HD → Pec pod Sněžkou, bus st. 12:26 14:26 16:26 18:26 (typed 85), 132 min; Pec pod Sněžkou, bus st. → Hradec Králové, Terminál HD 13:18 15:18 17:18 19:18 (typed 17), 150 min.
- **410 Dvůr Králové**, every 120, 1 bus: Trutnov, bus st. → Dvůr Králové, rail. st. 13:10 15:10 17:10 19:10 (typed 9), 40 min; Dvůr Králové, rail. st. → Trutnov, bus st. 12:03 14:03 16:03 18:03 (typed 62), 47 min.
- Real trips that leave 12:00-20:00 (18): 12:03 rail. st. → bus st.; 12:26 Terminál HD → bus st.; 13:10 bus st. → rail. st.; 13:18 bus st. → Terminál HD; 13:40 Terminál HD → bus st.; 14:03 rail. st. → bus st.; 14:26 Terminál HD → bus st.; 15:10 bus st. → rail. st.; 15:18 bus st. → Terminál HD; 16:03 rail. st. → bus st.; 16:26 Terminál HD → bus st.; 16:55 Terminál HD → pošta; 17:13 bus st. → rail. st.; 17:32 bus st. → bus st.; 18:03 rail. st. → bus st.; 18:15 bus st. → bus st.; 18:33 Terminál HD → bus st.; 19:13 bus st. → rail. st..

### 413

Every 120 exact, and the short trips to Hostinné in the hours between: one line of four rows, 2 buses (apart 3), turns 14, 33, 5 and 3 minutes. Vrchlabí – Hostinné 8 / 8 for 7 / 6 real with 451. Hostinné at :15, not at the real 15:45, saves a bus and stands for the 14:10 of 451. 18:35 by Dolní Dvůr: 454 passes at 18:35.

- Draft: 413 (every 120, 2 rows, 2 b).
- **413**, every 120, 2 buses: Vrchlabí, bus st. → Dvůr Králové, rail. st. 12:45 14:45 16:45 18:45 (typed 104), 64 min; Dvůr Králové, rail. st. → Vrchlabí, bus st. 12:03 14:03 16:03 18:03 (typed 62), 69 min; Vrchlabí, bus st. → Hostinné, bus st. 13:45 15:45 17:45 19:45 (typed 44), 25 min; Hostinné, bus st. → Vrchlabí, bus st. 12:15 14:15 16:15 18:15 (typed 74), 27 min.
- Real trips that leave 12:00-20:00 (12): 12:03 rail. st. → bus st.; 12:45 bus st. → rail. st.; 13:45 bus st. → bus st.; 14:03 rail. st. → bus st.; 14:45 bus st. → rail. st.; 15:45 bus st. → bus st.; 15:50 bus st. → bus st.; 16:03 rail. st. → bus st.; 16:45 bus st. → rail. st.; 17:45 bus st. → bus st.; 18:03 rail. st. → bus st.; 18:35 bus st. → rail. st..

### 419

Four out, three back. Every 90 keeps 14:33, 16:05, 17:35 and 14:55, 16:25, 1 bus; all to Kladruby.

- Draft: 419 (every 480, 2 rows, 1 b).
- **419**, every 90, 1 bus: Dvůr Králové, bus st. → Kohoutov, Kladruby 13:03 14:33 16:03 17:33 19:03 (typed 2), 21 min; Kohoutov, Kladruby → Dvůr Králové, bus st. 13:26 14:56 16:26 17:56 19:26 (typed 25), 20 min.
- Real trips that leave 12:00-20:00 (7): 12:43 bus st. → Kladruby; 13:07 Kladruby → bus st.; 14:33 bus st. → Kladruby; 14:55 Kladruby → bus st.; 16:05 17. listopadu → obecní úřad; 16:25 obecní úřad → bus st.; 17:35 bus st. → obecní úřad.

### 452

Two and one, exact. The real way back of the second is 413 15:50, which the short row of 413 types; here an extra 16:05.

- Draft: 452 + 413 (every 480, 4 rows, 1 b).
- **452**, every 480, 1 bus: Hostinné, bus st. → Vrchlabí, bus st. 13:00 15:20 (typed 239 379), 27 min; Vrchlabí, bus st. → Vrchlabí, Bucharova without a time, empty, 8 min; Vrchlabí, Bucharova → Hostinné, bus st. 14:05 16:05 (typed 304 424), 37 min.
- Real trips that leave 12:00-20:00 (3): 13:00 bus st. → bus st.; 14:05 Bucharova → bus st.; 15:20 bus st. → bus st..

### 453

Vrchlabí and Malá Úpa exact. A line that turns at Pec needs 2 buses too and stands there 103 minutes; on to Malá Úpa it stands 45. Malá Úpa: 4 of 453 and 3 of 403 each way for 4 / 4 real. The Svoboda shorts (14:42, 19:23; 14:01) are a peak bus: 6 / 5 real between Vrchlabí and Svoboda. The start of the 14:10 at Špindlerův Mlýn (13:40) is left off: from there to Vrchlabí 405 has four, 530 one, 169230 one trip.

- Draft: 453 + 410 (every 480, 4 rows, 4 b).
- **453**, every 120, 2 buses: Vrchlabí, bus st. → Malá Úpa, Pomezní Boudy 12:10 14:10 16:10 18:10 (typed 69), 86 min; Malá Úpa, Pomezní Boudy → Vrchlabí, bus st. 12:21 14:21 16:21 18:21 (typed 80), 88 min.
- **453 Svoboda**, every 480, 1 bus: Vrchlabí, bus st. → Svoboda nad Úpou, bus st. 14:42 19:23 (typed 142 341), 33 min; Svoboda nad Úpou, bus st. → Vrchlabí, bus st. 14:01 16:15 (typed 300 434), 34 min.
- Real trips that leave 12:00-20:00 (12): 12:10 bus st. → bus st.; 12:51 bus st. → bus st.; 13:40 bus st. → bus st.; 14:01 bus st. → bus st.; 14:42 bus st. → bus st.; 14:51 bus st. → bus st.; 16:10 bus st. → Pomezní Boudy; 16:21 Pomezní Boudy → bus st.; 18:10 bus st. → bus st.; 18:21 Pomezní Boudy → bus st.; 19:23 bus st. → bus st.; 19:35 bus st. → kolonáda.

### 454

Five each way and 413 18:35: every 60 and every 90 take 1 bus, every 60 keeps 12:35, 13:35, 14:35, 15:40, 18:35.

- Draft: 454 (every 60, 2 rows, 1 b).
- **454**, every 60, 1 bus: Vrchlabí, bus st. → Dolní Dvůr, hotel Morava 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 (typed 34), 15 min; Dolní Dvůr, hotel Morava → Vrchlabí, bus st. 12:56 13:56 14:56 15:56 16:56 17:56 18:56 19:56 (typed 55), 16 min.
- Real trips that leave 12:00-20:00 (10): 12:35 bus st. → hotel Morava; 13:06 hotel Morava → bus st.; 13:35 bus st. → náměstí; 13:55 náměstí → bus st.; 14:35 bus st. → hotel Morava; 14:56 hotel Morava → bus st.; 15:40 bus st. → hotel Morava; 16:06 hotel Morava → bus st.; 17:00 bus st. → náměstí; 17:18 náměstí → bus st..

### 455

Four and three. Every 120 to Zadní Ždírnice, 1 bus; exact with the real ends (Zadní Ždírnice and Dolní Kalná apart) 2.

- Draft: 455 (every 480, 6 rows, 1 b).
- **455**, every 120, 1 bus: Vrchlabí, bus st. → Horní Olešnice, Zadní Ždírnice 12:30 14:30 16:30 18:30 (typed 89), 50 min; Horní Olešnice, Zadní Ždírnice → Vrchlabí, bus st. 13:37 15:37 17:37 19:37 (typed 36), 41 min.
- Real trips that leave 12:00-20:00 (7): 12:35 bus st. → Zadní Ždírnice; 13:37 Zadní Ždírnice → bus st.; 14:30 bus st. → Zadní Ždírnice; 15:22 Zadní Ždírnice → bus st.; 16:00 bus st. → bus st.; 16:30 bus st. → bus st.; 17:35 bus st. → bus st..

### 456

Three rounds, exact.

- Draft: 456 (every 480, 2 rows, 1 b).
- **456**, every 480, 1 bus: Vrchlabí, bus st. → Strážné, náměstí 12:40 14:45 16:35 (typed 219 344 454), 19 min; Strážné, náměstí → Vrchlabí, bus st. 13:02 15:07 16:57 (typed 241 366 476), 19 min.
- Real trips that leave 12:00-20:00 (6): 12:40 bus st. → náměstí; 13:02 náměstí → bus st.; 14:45 bus st. → náměstí; 15:07 náměstí → bus st.; 16:35 bus st. → náměstí; 16:57 náměstí → bus st..

### 460

Rudník every 60 to and from the Hostinné railway station, as the 12:43, 16:43, 18:43 and the 16:02, 19:02 really run; at the bus station :45, exact but the 13:33 (AKWEL). Back always by AKWEL: 5 minutes more, the same bus, two rows instead of four. The shift trips 13:33, 14:17 and 14:30 exact. Čermná every 90 keeps 13:16, 14:45, 16:06 and 15:08 with 1 bus. 15:23 – 15:50 by Lázně Fořt on to Vrchlabí in one row, back the real 20:40.

- Draft: 460 (every 120, 4 rows, 1 b); 460 Čermná (every 480, 8 rows, 1 b); 460 Fořt (every 480, 2 rows, 1 b).
- **460**, every 60, 1 bus: Hostinné, rail. st. → Rudník, pošta 12:43 13:43 14:43 15:43 16:43 17:43 18:43 19:43 (typed 42), 13 min; Rudník, pošta → Hostinné, rail. st. 12:02 13:02 14:02 15:02 16:02 17:02 18:02 19:02 (typed 1), 18 min.
- **460 Čermná**, every 90, 1 bus: Hostinné, bus st. → Čermná, konečná 13:16 14:46 16:16 17:46 19:16 (typed 15), 20 min; Čermná, konečná → Hostinné, bus st. 12:08 13:38 15:08 16:38 18:08 19:38 (typed 37), 12 min.
- **460 AKWEL**, every 480, 1 bus: Hostinné, bus st. → Rudník, AKWEL 13:33 14:17 (typed 272 316), 11 min; Rudník, AKWEL → Hostinné, bus st. 13:46 14:30 (typed 285 329), 11 min.
- **460 Lázně Fořt**, every 480, 1 bus: Hostinné, bus st. → Vrchlabí, bus st. 15:23 (typed 382), 41 min; Vrchlabí, bus st. → Hostinné, bus st. 12:40 (typed 219), 23 min.
- Real trips that leave 12:00-20:00 (25): 12:43 rail. st. → pošta; 13:01 pošta → obecní úřad; 13:33 obecní úřad → bus st.; 13:33 bus st. → pošta; 14:08 pošta → bus st.; 14:17 bus st. → AKWEL; 14:30 AKWEL → bus st.; 14:45 bus st. → pošta; 14:45 bus st. → konečná; 15:02 pošta → bus st.; 15:08 konečná → bus st.; 15:23 bus st. → Lázně Fořt; 15:45 bus st. → pošta; 15:50 Lázně Fořt → bus st.; 16:02 pošta → rail. st.; 16:06 bus st. → obecní úřad; 16:23 obecní úřad → bus st.; 16:43 rail. st. → pošta; 17:01 pošta → bus st.; 17:45 bus st. → pošta; 18:01 pošta → bus st.; 18:18 bus st. → obecní úřad; 18:34 obecní úřad → rail. st.; 18:43 rail. st. → pošta; 19:02 pošta → rail. st..

### 414

The real afternoon of the one bus, every 240, five rows with one value each: 12:35 round by Verdek first, 13:38 and 15:38 round by Kocbeře first, 14:39 / 15:07 Starobucké Debrné and back; turns 16, 14, 1 (real), 5 and 10 minutes. Verdek → Nemojov 6 for 6 with 413 (the 451 of 12:50 is going home), Kocbeře → Vítězná 6 for 6, back 4 for 4. One row over the limit, by the coordinator.

- Draft: 414 (every 120, 3 rows, 1 b).
- **414**, every 240, 1 bus: Dvůr Králové, bus st. → Dvůr Králové, bus st. 12:35 16:35 (typed 214), 47 min; Dvůr Králové, bus st. → Dvůr Králové, bus st. 13:38 17:38 (typed 37), 47 min; Dvůr Králové, bus st. → Nemojov, Starobucké Debrné 14:39 18:39 (typed 98), 27 min; Nemojov, Starobucké Debrné → Dvůr Králové, bus st. 15:07 19:07 (typed 126), 26 min; Dvůr Králové, bus st. → Dvůr Králové, bus st. 15:38 19:38 (typed 157), 47 min.
- Real trips that leave 12:00-20:00 (10): 12:35 bus st. → bus st.; 13:38 bus st. → bus st.; 14:39 bus st. → Starobucké Debrné; 15:07 Starobucké Debrné → bus st.; 15:38 bus st. → bus st.; 16:38 bus st. → kašna; 17:01 kašna → bus st.; 17:43 bus st. → bus st.; 18:38 bus st. → kašna; 19:00 kašna → bus st..

### 415

Two and three rounds in the two directions by one bus: every 180 each, 14:20 and 15:20 exact.

- Draft: 415 (every 480, 4 rows, 1 b).
- **415**, every 180, 1 bus: Dvůr Králové, bus st. → Dvůr Králové, bus st. 12:20 15:20 18:20 (typed 139), 53 min; Dvůr Králové, bus st. → Dvůr Králové, bus st. 14:20 17:20 (typed 79), 48 min.
- Real trips that leave 12:00-20:00 (5): 12:30 bus st. → bus st.; 14:20 bus st. → bus st.; 15:20 bus st. → bus st.; 16:50 bus st. → bus st.; 18:05 bus st. → koupaliště.

### 417

The two real rounds, exact, each row on its own real road (four rows, 1 bus; the 1-minute turns at Libotov are marked run-ons). The 16:00 (by Malý Libotov and Libotov to Dubenec) is a bus going home: three out, two back. Dvůr Králové → Dubenec 6 for 7 with 107, Libotov → Hřibojedy → Dubenec 1 for 2.

- Draft: 417 (every 480, 5 rows, 1 b).
- **417**, every 480, 1 bus: Dvůr Králové, bus st. → Libotov 12:05 (typed 184), 52 min; Libotov → Dvůr Králové, bus st. 12:58 (typed 237), 47 min; Dvůr Králové, bus st. → Libotov 14:20 (typed 319), 54 min; Libotov → Dvůr Králové, bus st. 15:15 (typed 374), 35 min.
- Real trips that leave 12:00-20:00 (6): 12:05 bus st. → škola; 12:50 škola → Libotov; 12:58 Libotov → bus st.; 14:20 bus st. → Libotov; 15:15 Libotov → bus st.; 16:00 bus st. → kovárna.

### 457

The one real round a day, exact, 1 bus: Nová Paka 6:00 by Borovnička 6:19 / 6:20 to Pecka 6:40, Pecka 15:30 by Borovnička 15:47 / 15:55 to Nová Paka 16:15. The road Pecka – Borovnice has no other line on any page, and no other bus goes straight from Borovnička to Nová Paka. The two trip numbers of each way are one run of the same number.

- **457**, every 480, 1 bus: Nová Paka, bus st. → Pecka, náměstí 14:00 (typed 299), 40 min; Pecka, náměstí → Nová Paka, bus st. 15:30 (typed 389), 45 min.
- Real trips that leave 12:00-20:00 (2): 15:30 náměstí → železniční zastávka; 15:55 železniční zastávka → bus st..

### 462

Two and one, exact, 2 buses that meet on the road. The 16:45 is typed through to Dvůr Králové.

- Draft: 462 (every 480, 2 rows, 2 b).
- **462**, every 480, 2 buses: Hostinné, bus st. → Dvůr Králové, bus st. 14:45 16:45 (typed 344 464), 46 min; Dvůr Králové, bus st. → Hostinné, bus st. 14:52 17:40 (typed 39 351), 45 min.
- Real trips that leave 12:00-20:00 (3): 14:45 bus st. → bus st.; 14:52 bus st. → bus st.; 16:45 bus st. → bus st..

### 695211

Every 20 both ways: 16 from Horní Staré Město and 19 back in reality; every 30 would leave three back without a bus. 3 buses.

- Draft: MHD Trutnov 1 (every 60, 2 rows, 3 b).
- **MHD Trutnov 1**, every 20, 3 buses: Trutnov, Horní Staré Město, hřiště → Trutnov, Poříčí, Petříkovická 12:10 12:30 12:50 13:10 13:30 13:50 14:10 14:30 14:50 15:10 15:30 15:50 16:10 16:30 16:50 17:10 17:30 17:50 18:10 18:30 18:50 19:10 19:30 19:50 (typed 9), 23 min; Trutnov, Poříčí, Petříkovická → Trutnov, Horní Staré Město, hřiště 12:00 12:20 12:40 13:00 13:20 13:40 14:00 14:20 14:40 15:00 15:20 15:40 16:00 16:20 16:40 17:00 17:20 17:40 18:00 18:20 18:40 19:00 19:20 19:40 (typed 19), 23 min.
- Real trips that leave 12:00-20:00 (36): 12:20 Petříkovická → hřiště; 12:30 hřiště → náměstí; 12:45 Petříkovická → hřiště; 12:50 hřiště → Petříkovická; 13:20 hřiště → Petříkovická; 13:20 náměstí → hřiště; 13:30 Petříkovická → hřiště; 13:45 hřiště → Petříkovická; 14:00 Petříkovická → hřiště; 14:00 bus st. → Benešova; 14:10 Petříkovická → hřiště; 14:20 hřiště → Petříkovická; 14:30 náměstí → hřiště; 14:30 hřiště → Petříkovická; 14:45 Petříkovická → hřiště; 14:50 hřiště → náměstí; 15:00 Petříkovická → hřiště; 15:15 hřiště → Petříkovická; 15:25 náměstí → hřiště; 15:30 hřiště → náměstí; 15:40 Petříkovická → hřiště; 15:50 hřiště → Petříkovická; 16:05 náměstí → hřiště; 16:15 Petříkovická → hřiště; 16:15 hřiště → Petříkovická; 16:30 hřiště → náměstí; 16:35 náměstí → hřiště; 16:50 hřiště → Petříkovická; 16:55 Petříkovická → hřiště; 17:20 Petříkovická → hřiště; 17:20 hřiště → Porfix; 17:45 náměstí → hřiště; 18:10 Porfix → Rýchorská; 18:15 hřiště → Petříkovická; 18:40 hřiště → Petříkovická; 19:02 Petříkovická → hřiště.

### 695212

Every 120 keeps 13:30, 17:25, 14:04 and 18:13 (at the průmyslová zóna).

- Draft: MHD Trutnov 2 (every 480, 2 rows, 1 b).
- **MHD Trutnov 2**, every 120, 1 bus: Trutnov, Horní Staré Město, hřiště → Trutnov, Dolce točna 13:30 15:30 17:30 19:30 (typed 29), 24 min; Trutnov, Dolce točna → Trutnov, Horní Staré Město, hřiště 12:04 14:04 16:04 18:04 (typed 63), 32 min.
- Real trips that leave 12:00-20:00 (7): 13:25 hřiště → Průmyslová; 13:30 hřiště → Dolce točna; 14:04 Dolce točna → Rýchorská; 15:05 hřiště → Dolce točna; 15:34 Dolce točna → hřiště; 17:25 hřiště → průmyslová zóna; 18:13 průmyslová zóna → hřiště.

### 695213

Left out as a line: its one afternoon loop, 17:10, is a slot of MHD Trutnov 7.

- Real trips that leave 12:00-20:00 (1): 17:10 bus st. → bus st..

### 695214

Exact every 60 to Lhota. Petříkovická has MHD Trutnov 1 every 20.

- Draft: MHD Trutnov 4 (every 60, 2 rows, 2 b).
- **MHD Trutnov 4**, every 60, 2 buses: Trutnov, Horní Staré Město, hřiště → Trutnov, Lhota, točna 12:10 13:10 14:10 15:10 16:10 17:10 18:10 19:10 (typed 9), 44 min; Trutnov, Lhota, točna → Trutnov, Horní Staré Město, hřiště 12:14 13:14 14:14 15:14 16:14 17:14 18:14 19:14 (typed 13), 47 min.
- Real trips that leave 12:00-20:00 (17): 12:10 hřiště → Petříkovická; 12:18 Petříkovická → hřiště; 13:10 hřiště → točna; 13:14 točna → Rýchorská; 14:06 Rýchorská → točna; 14:14 točna → hřiště; 14:50 točna → Petříkovická; 15:10 hřiště → točna; 15:18 Petříkovická → hřiště; 16:10 hřiště → točna; 16:14 točna → hřiště; 17:10 hřiště → točna; 17:14 točna → hřiště; 18:00 hřiště → točna; 18:14 točna → hřiště; 19:05 hřiště → Petříkovická; 19:23 Petříkovická → hřiště.

### 695215

The real pieces are linked to lines 1 and 6 by 1-minute turns without a mark: everyone changes. Two whole trips each way on the roads of the 7:03 and the 7:16 serve every stop of the line, two rows.

- Draft: MHD Trutnov 1 + 5 (every 480, 4 rows, 1 b).
- **MHD Trutnov 5**, every 480, 1 bus: Trutnov, bus st. → Trutnov, Libeč, točna 14:00 16:25 (typed 299 444), 12 min; Trutnov, Libeč, točna → Trutnov, bus st. 14:20 16:40 (typed 319 459), 22 min.
- Real trips that leave 12:00-20:00 (4): 13:00 Benešova → bus st.; 14:10 Benešova → točna; 14:20 točna → náměstí; 16:25 bus st. → náměstí.

### 695216

Every 60, 1 bus, for 8 / 8 bunched trips on the road of MHD Trutnov 1.

- Draft: MHD Trutnov 6 (every 120, 2 rows, 3 b).
- **MHD Trutnov 6**, every 60, 1 bus: Trutnov, bus st. → Trutnov, Horní Staré Město, hřiště 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 (typed 4), 8 min; Trutnov, Horní Staré Město, hřiště → Trutnov, bus st. 12:55 13:55 14:55 15:55 16:55 17:55 18:55 19:55 (typed 54), 8 min.
- Real trips that leave 12:00-20:00 (16): 13:15 bus st. → hřiště; 13:55 hřiště → bus st.; 14:05 bus st. → hřiště; 14:56 Rýchorská → bus st.; 15:25 bus st. → hřiště; 15:35 hřiště → bus st.; 15:45 bus st. → hřiště; 16:00 hřiště → bus st.; 16:05 bus st. → hřiště; 16:40 hřiště → bus st.; 17:00 bus st. → hřiště; 17:00 hřiště → bus st.; 17:25 bus st. → hřiště; 19:25 hřiště → bus st.; 19:35 bus st. → hřiště; 19:45 hřiště → bus st..

### 695217

The four real loops, exact, and at 17:10 the loop of line 3 (all its stops, on the longer road of 7).

- Draft: MHD Trutnov 7 (every 60, 1 rows, 1 b).
- **MHD Trutnov 7**, every 480, 1 bus: Trutnov, bus st. → Trutnov, bus st. 12:55 13:55 14:55 15:55 17:10 (typed 9 234 294 354 414), 50 min.
- Real trips that leave 12:00-20:00 (4): 12:55 bus st. → bus st.; 13:55 bus st. → bus st.; 14:55 bus st. → bus st.; 15:55 bus st. → bus st..

### 695481

The real pattern is every 40 from 14:03 (14:40, 15:23, 16:03 …) with changing ends; every bus to Strž.

- Draft: MHD Dvůr Králové 1 (every 120, 6 rows, 1 b).
- **MHD Dvůr Králové 1**, every 40, 1 bus: Dvůr Králové, rail. st. → Dvůr Králové, Strž 12:03 12:43 13:23 14:03 14:43 15:23 16:03 16:43 17:23 18:03 18:43 19:23 (typed 22), 11 min; Dvůr Králové, Strž → Dvůr Králové, rail. st. 12:17 12:57 13:37 14:17 14:57 15:37 16:17 16:57 17:37 18:17 18:57 19:37 (typed 36), 13 min.
- Real trips that leave 12:00-20:00 (18): 12:03 rail. st. → kostel; 13:38 kostel → rail. st.; 14:03 rail. st. → Strž; 14:17 Strž → rail. st.; 14:40 rail. st. → kostel; 15:00 kostel → rail. st.; 15:23 rail. st. → ZOO; 15:35 ZOO → rail. st.; 16:03 rail. st. → Strž; 16:17 Strž → rail. st.; 16:40 rail. st. → kostel; 17:02 kostel → rail. st.; 17:23 rail. st. → Strž; 17:35 Strž → rail. st.; 18:03 rail. st. → nemocnice; 18:16 nemocnice → rail. st.; 18:40 rail. st. → kostel; 18:50 kostel → bus st..

### 695482

The three real loops from Žireč exact; 13:03, 17:04 and 17:49 hold the real pieces: 13:35 bus station – Žireč, 17:14 from 17. listopadu round to Žireč, 17:49 Žireč – bus station. 1 bus.

- Draft: MHD Dvůr Králové 2 (every 60, 1 rows, 1 b).
- **MHD Dvůr Králové 2**, every 480, 1 bus: Dvůr Králové, Žireč → Dvůr Králové, Žireč 13:03 14:03 15:03 16:03 17:04 17:49 (typed 3 48 242 302 362 422), 42 min.
- Real trips that leave 12:00-20:00 (6): 13:35 bus st. → Žireč; 14:03 Žireč → Žireč; 15:03 Žireč → Žireč; 16:03 Žireč → bus st.; 17:13 bus st. → Žireč; 17:49 Žireč → bus st..

### 695901

Every 45 keeps 12:45, 13:30, 14:15, 15:45, 16:25.

- Draft: Skibus 2 (every 480, 1 rows, 1 b).
- **Skibus 2**, every 45, 1 bus: Špindlerův Mlýn, Parkoviště P3 - Medvědín → Špindlerův Mlýn, Parkoviště P3 - Medvědín 12:00 12:45 13:30 14:15 15:00 15:45 16:30 17:15 18:00 18:45 19:30 (typed 29), 29 min.
- Real trips that leave 12:00-20:00 (7): 12:45 Parkoviště P3 - Medvědín → Parkoviště P3 - Medvědín; 13:30 Parkoviště P3 - Medvědín → Parkoviště P3 - Medvědín; 14:15 Parkoviště P3 - Medvědín → Parkoviště P3 - Medvědín; 15:10 Parkoviště P3 - Medvědín → Parkoviště P3 - Medvědín; 15:45 Parkoviště P3 - Medvědín → Parkoviště P3 - Medvědín; 16:25 Parkoviště P3 - Medvědín → Parkoviště P3 - Medvědín; 17:00 Parkoviště P3 - Medvědín → centrum - Lomnice.

### 695902

Every 60 keeps 12:50, 13:55, 14:55, 13:20, 14:25, 15:30.

- Draft: Skibus 3 (every 480, 2 rows, 1 b).
- **Skibus 3**, every 60, 1 bus: Špindlerův Mlýn, Labská → Špindlerův Mlýn, parkovací terminál 12:55 13:55 14:55 15:55 16:55 17:55 18:55 19:55 (typed 54), 24 min; Špindlerův Mlýn, parkovací terminál → Špindlerův Mlýn, Labská 12:25 13:25 14:25 15:25 16:25 17:25 18:25 19:25 (typed 24), 24 min.
- Real trips that leave 12:00-20:00 (7): 12:50 Labská → parkovací terminál; 13:20 parkovací terminál → Labská; 13:55 Labská → parkovací terminál; 14:25 parkovací terminál → Labská; 14:55 Labská → parkovací terminál; 15:30 parkovací terminál → Labská; 16:05 Labská → Labská.

### 696001

Exact, every 60.

- Draft: 696001 (every 60, 2 rows, 1 b).
- **696001**, every 60, 1 bus: Špindlerův Mlýn, Parkoviště P2 - Hromovka a Svatý Petr → Špindlerův Mlýn, Špindlerova bouda 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30 (typed 29), 22 min; Špindlerův Mlýn, Špindlerova bouda → Špindlerův Mlýn, Parkoviště P2 - Hromovka a Svatý Petr 12:00 13:00 14:00 15:00 16:00 17:00 18:00 19:00 (typed 59), 17 min.
- Real trips that leave 12:00-20:00 (11): 12:00 Špindlerova bouda → Parkoviště P2 - Hromovka a Svatý Petr; 12:30 Parkoviště P2 - Hromovka a Svatý Petr → Špindlerova bouda; 13:00 Špindlerova bouda → Parkoviště P2 - Hromovka a Svatý Petr; 13:30 Parkoviště P2 - Hromovka a Svatý Petr → Špindlerova bouda; 14:00 Špindlerova bouda → Parkoviště P2 - Hromovka a Svatý Petr; 14:30 Parkoviště P2 - Hromovka a Svatý Petr → Špindlerova bouda; 15:00 Špindlerova bouda → Parkoviště P2 - Hromovka a Svatý Petr; 15:30 Parkoviště P2 - Hromovka a Svatý Petr → Špindlerova bouda; 16:00 Špindlerova bouda → Parkoviště P2 - Hromovka a Svatý Petr; 16:30 Parkoviště P2 - Hromovka a Svatý Petr → Špindlerova bouda; 17:00 Špindlerova bouda → Parkoviště P2 - Hromovka a Svatý Petr.

### 696002

Left out: two morning trips.

- Real trips that leave 12:00-20:00 (0): .

### 696003

The real 75 minutes do not divide the day; every 80, at most 10 minutes off.

- Draft: Skibus 1 (every 480, 1 rows, 1 b).
- **Skibus 1**, every 80, 1 bus: Špindlerův Mlýn, Parkoviště P2 - Hromovka a Svatý Petr → Špindlerův Mlýn, Parkoviště P2 - Hromovka a Svatý Petr 12:40 14:00 15:20 16:40 18:00 19:20 (typed 59), 70 min.
- Real trips that leave 12:00-20:00 (4): 12:45 Parkoviště P2 - Hromovka a Svatý Petr → Parkoviště P2 - Hromovka a Svatý Petr; 14:00 Parkoviště P2 - Hromovka a Svatý Petr → Parkoviště P2 - Hromovka a Svatý Petr; 15:15 Parkoviště P2 - Hromovka a Svatý Petr → Parkoviště P2 - Hromovka a Svatý Petr; 16:30 Parkoviště P2 - Hromovka a Svatý Petr → Parkoviště P2 - Hromovka a Svatý Petr.

### 696480

No repeating minute, two buses. To odbočka Strážné every 90 (five trips each way), 13:30, 18:00, 14:00 and 18:30 exact; Herlíkovice twice each way (Berlín, Valteřická) and Střelnice once, exact, both with stops of their own. 8 / 8 for 7 / 7 real.

- Draft: MHD Vrchlabí (every 480, 7 rows, 1 b); MHD Vrchlabí Herlíkovice (every 480, 6 rows, 1 b).
- **MHD Vrchlabí**, every 90, 1 bus: Vrchlabí, Harta → Vrchlabí, odbočka Strážné 12:00 13:30 15:00 16:30 18:00 19:30 (typed 29), 27 min; Vrchlabí, odbočka Strážné → Vrchlabí, Harta 12:30 14:00 15:30 17:00 18:30 (typed 59), 32 min.
- **MHD Vrchlabí Herlíkovice**, every 480, 1 bus: Vrchlabí, Harta → Vrchlabí, Herlíkovice 12:21 15:23 (typed 200 382), 36 min; Vrchlabí, Herlíkovice → Vrchlabí, Harta 13:00 16:00 (typed 239 419), 39 min.
- **MHD Vrchlabí Střelnice**, every 480, 1 bus: Vrchlabí, Harta → Vrchlabí, Střelnice 14:40 (typed 339), 26 min; Vrchlabí, Střelnice → Vrchlabí, Harta 15:20 (typed 379), 26 min.
- Real trips that leave 12:00-20:00 (17): 12:30 bus st. → Herlíkovice; 13:00 Herlíkovice → Harta; 13:20 bus st. → Harta; 13:30 Harta → odbočka Strážné; 14:00 odbočka Strážné → Harta; 14:10 Harta → odbočka Strážné; 14:40 Harta → Střelnice; 14:50 odbočka Strážné → Harta; 15:20 Střelnice → Harta; 15:23 Harta → Herlíkovice; 16:00 Harta → odbočka Strážné; 16:00 Herlíkovice → Harta; 16:35 odbočka Strážné → bus st.; 16:40 Harta → odbočka Strážné; 17:15 odbočka Strážné → Harta; 18:00 Harta → odbočka Strážné; 18:30 odbočka Strážné → bus st..

## Checks

- `simplify_check.py` (against the draft): LIMIT 0 (its limit is about every-480 lines; 414 every 240 has five rows), SWITCH 3, all marked run-ons, THIN 417 (4 slots for 6 trip numbers: the 12:05 and the 12:50 are one run, the 16:00 is going home). STOPS lists 16: Mladá Boleslav, Sobotka, Jičín, Lidické náměstí, Městec Králové, Nový Bydžov (405 and 425, other pages), Lužany (2) and Úlibice, hostinec (507), Velké Svatoňovice, Horní Valy (on the round; the tool skips rows without a time) and names that are only spelled differently now.
- `places_check.py`: no settlement of this page without a line. Two stops: Dvůr Králové, Raisova garáže (one trip, 6:55) and Kuks, parkoviště (one trip each way), both with a reason. The Martinice railway station is on 975 now.
- `far_check.py --min 45` over the five pages: nothing of 457 and 975 any more. What is left of this page is named on the cards (400 18:30, 401 15:07, 406 14:30, 414 16:38, 421 at Maršov, 424 12:33) or a bus going home (410 13:40, 455 17:35), left Trutnov or Pec before 12:00, or is the tool, which reads the parts of 423 + 424 apart.
- `thin_both.py`: 408 and 421 (typed on Náchodsko); 695214 at Petříkovická (MHD Trutnov 1 every 20).
- `oneway_check.py`: what is left is named on the lines above: buses going home from Hradec Králové (3) and Dvůr Králové (417 16:00), Velké Svatoňovice, pomník 3 for 5, trips that left before 12:00, and single roads inside towns.
- `village_check.py` over the four regional pages: no village.
- `spacing_check.py` with Náchodsko, Hradecko · Jičínsko and Rychnovsko: no pair of this page. By hand (rings and joined lines): Trutnov – Dvůr Králové 410 at :10 and :18, 407 at :35; back 410 at :12 and :15, 407 at :43 and :49; Trutnov – Úpice :35 / :40 in turn, 300 at :05; Úpice – Trutnov 301 :50 and :01, 300 :31; 401 against 400 as in reality (:33 / :30).
- `double_check.py`: four pairs, one to four doubled minutes each, at an every-60 to every-120 line with a town line or a coach; no real trip is lost by them.
- One bus followed round every changed line: the smallest turns are 1 minute where the real bus does it (417 at Libotov, 414 at Starobucké Debrné, 404 at Janské Lázně), 2 on 422, 3 on 413 and MHD Dvůr Králové 2, 6 on 401, 7 on 301.
- `branch_check.py` and `path_check.py`: 8 slots of interval lines whose real trip takes another road, named on the cards. `step4`: 36 of 134 rows with a slot without a real bus in their two hours, the price of the plain intervals.

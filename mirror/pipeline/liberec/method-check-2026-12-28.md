# Method check, Liberec (city page), 28 Dec 2026

The record of the design in `authoring/set_lines.py`. Timetable: CIS JŘ export of 25 Dec 2026, trips of Tue 12 Jan 2027, those of 57 of the term day Tue 2 March 2027 (49 lines with trips, 2,343 trips). Rules: `kb/rules/city-fleet-sheets.md` and the brief’s "The city page": each line at its own busiest two hours of 13:00–18:00, 15:00–17:00 where that is within one departure (trams 2 and 3 to and from Rybníček not counted); both ends at one rate; plain intervals, the nearest one that gives at least the real number of departures; every terminus a loop, typed = real − 61, mod the interval; depot, school and single extra trips listed. Written by `authoring/write_method_check.py`.

## Totals

29 cards with a schedule, 40 Simutrans lines, 80 rows with a timetable, 90 typed values, 2 lines every 480 (31, 38).
Vehicles: 19 trams, 69 buses, 88 in all.

On the road at once from 14:00 to 17:00, without the waits at the ends: up to 17 trams, up to 58 buses.

## Every row

| Simutrans line | Every | Entry → end | Real minutes | Typed (Offset, Also at) | Running time | Vehicles | Model window: real / typed |
|---|---|---|---|---|---|---|---|
| 2 | 12 | Dolní Hanychov → Lidové sady-ZOO | :07 :19 :31 :43 … | 6 | 20 | 5 | 10 / 10 (15:00–17:00) |
|  |  | Lidové sady-ZOO → Dolní Hanychov | :02 :14 :26 :38 … | 1 | 20 |  | 10 / 10 (15:00–17:00) |
| 3 | 12 | Horní Hanychov → Lidové sady-ZOO | :08 :20 :32 :44 … | 7 | 25 | 6 | 9 / 10 (15:00–17:00) |
|  |  | Lidové sady-ZOO → Horní Hanychov | :08 :20 :32 :44 … | 7 | 25 |  | 10 / 10 (15:00–17:00) |
| 5 | 15 | Rybníček → Vratislavice nad Nisou, výhybna | :06 :21 :36 :51 | 5 | 15 | 3 | 8 / 8 (15:00–17:00) |
|  |  | Vratislavice nad Nisou, výhybna → Rybníček | :00 :15 :30 :45 | 14 | 14 |  | 8 / 8 (15:00–17:00) |
| 11 | 15 | Viadukt → Jablonec nad Nisou, Tyršovy sady | :11 :26 :41 :56 | 10 | 34 | 5 | 8 / 8 (15:00–17:00) |
|  |  | Jablonec nad Nisou, Tyršovy sady → Viadukt | :08 :23 :38 :53 | 7 | 31 |  | 6 / 8 (15:00–17:00) |
| 12 | 10 | Zelené Údolí → Pavlovice, Letná | :05 :15 :25 :35 … | 4 | 24 | 6 | 9 / 12 (15:00–17:00) |
|  |  | Pavlovice, Letná → Zelené Údolí | :02 :12 :22 :32 … | 1 | 24 |  | 10 / 12 (15:00–17:00) |
| 12 Broumovská | 60 | Broumovská → Pavlovice, Letná | :07 | 6 | 27 | 1 | 4 / 6 (13:00–19:00) |
|  |  | Pavlovice, Letná → Broumovská | :37 | 36 | 28 |  | 6 / 6 (13:00–19:00) |
| 13 | 24 | Doubí, sídliště → Škola Kateřinky | 14:20 | 7 | 39 | 4 | 2 / 5 (14:20–16:20) |
|  |  | Škola Kateřinky → Doubí, sídliště | 14:01 | 12 | 40 |  | 4 / 5 (14:20–16:20) |
| 14 | 30 | Fügnerova → Růžodol I, Globus | :18 :48 | 17 | 26 | 2 | 3 / 4 (13:10–15:10) |
|  |  | Růžodol I, Globus → Fügnerova | :18 :48 | 17 | 28 |  | 3 / 4 (13:10–15:10) |
| 15 | 60 | Fügnerova → Harcov, kostel | :15 :30 :45 | 14, 29, 44 | 12 | 2 | 5 / 6 (13:20–15:20) |
|  |  | Harcov, kostel → Fügnerova | :00 :30 :45 | 29, 44, 59 | 13 |  | 5 / 6 (13:20–15:20) |
| 15 Myslivna | 60 | Fügnerova → Harcov, Myslivna | :00 | 59 | 15 | 1 | 6 / 6 (13:00–19:00) |
|  |  | Harcov, Myslivna → Fügnerova | :17 | 16 | 17 |  | 5 / 6 (13:00–19:00) |
| 16 | 60 | Fügnerova → Kryštofovo Údolí, Novina | :25 | 24 | 35 | 2 | 2 / 2 (15:10–17:10) |
|  |  | Kryštofovo Údolí, Novina → Fügnerova | :05 | 4 | 36 |  | 2 / 2 (15:10–17:10) |
|  |  | Fügnerova → Karlov pod Ještědem | :44 | 43 | 18 |  | 1 / 2 (15:10–17:10) |
|  |  | Karlov pod Ještědem → Fügnerova | :04 | 3 | 19 |  | 1 / 2 (15:10–17:10) |
| 16 Machnín | 60 | Fügnerova → Machnín, železniční zastávka | :05 | 4 | 22 | 1 | 2 / 2 (15:10–17:10) |
|  |  | Machnín, železniční zastávka → Fügnerova | :40 | 39 | 23 |  | 3 / 2 (15:10–17:10) |
| 17 | 30 | Fügnerova → Fügnerova | :00 :30 | 29 | 16 | 1 | 4 / 4 (15:00–17:00) |
| 18 | 60 | Fügnerova → Bedřichov, stadion | :35 | 34 | 28 | 2 | 2 / 2 (14:40–16:40) |
|  |  | Bedřichov, stadion → Fügnerova | :17 | 16 | 28 |  | 2 / 2 (14:40–16:40) |
|  |  | Fügnerova → Škola Kateřinky | :55 | 54 | 17 |  | 1 / 2 (14:40–16:40) |
|  |  | Škola Kateřinky → Fügnerova | :15 | 14 | 18 |  | 1 / 2 (14:40–16:40) |
| 18 Škola Kateřinky | 60 | Fügnerova → Škola Kateřinky | :15 | 14 | 17 | 1 | 2 / 2 (14:40–16:40) |
|  |  | Škola Kateřinky → Fügnerova | :47 | 46 | 18 |  | 6 / 2 (14:40–16:40) |
| 19 | 30 | Fügnerova → Starý Harcov, střelnice | :19 :49 | 18 | 12 | 1 | 4 / 4 (15:00–17:00) |
|  |  | Starý Harcov, střelnice → Fügnerova | :03 :33 | 2 | 14 |  | 3 / 4 (15:00–17:00) |
| 19 + 18 | 90 | Fügnerova → Rudolfov, Česká chalupa | 14:34 | 3 | 17 | 1 | 3 / 5 (12:00–20:00) |
|  |  | Rudolfov, Česká chalupa → Fügnerova | on arrival, as 18 | no timetable | 22 |  |  |
|  |  | Fügnerova → Rudolfov, Česká chalupa | 15:19 | 48 | 22 |  | 2 / 6 (12:00–20:00) |
|  |  | Rudolfov, Česká chalupa → Fügnerova | on arrival, as 19 | no timetable | 21 |  |  |
| 20 | 60 | Fügnerova → Šimonovice | :05 :45 | 4, 44 | 24 | 2 | 4 / 4 (15:00–17:00) |
|  |  | Šimonovice → Fügnerova | :13 :33 | 12, 32 | 25 |  | 4 / 4 (15:00–17:00) |
| 20 Doubí, UCT | 60 | Fügnerova → Šimonovice | :25 | 24 | 25 | 1 | 1 / 6 (13:00–19:00) |
|  |  | Šimonovice → Fügnerova | :53 | 52 | 29 |  | 1 / 6 (13:00–19:00) |
| 21 | 10 | Králův Háj → Králův Háj | :03 :13 :23 :33 … | 2 | 16 | 2 | 10 / 12 (14:00–16:00) |
| 22 Kunratická sídliště | 24 | Fügnerova → Kunratická sídliště | 14:22 | 9 | 10 | 1 | 6 / 5 (14:10–16:10) |
|  |  | Kunratická sídliště → Fügnerova | 14:10 | 21 | 10 |  | 5 / 5 (14:10–16:10) |
| 22 Mšenská | 24 | Fügnerova → Kunratice, Mšenská | 14:10 | 21 | 13 | 2 | 4 / 5 (14:10–16:10) |
|  |  | Kunratice, Mšenská → Fügnerova | 14:18 | 5 | 14 |  | 4 / 5 (14:10–16:10) |
| 22 Průmyslová zóna Jih | 60 | Fügnerova → Průmyslová zóna Jih | :15 :55 | 14, 54 | 22 | 2 | 2 / 12 (13:00–19:00) |
|  |  | Průmyslová zóna Jih → Fügnerova | :30 :50 | 29, 49 | 22 |  | 7 / 12 (13:00–19:00) |
| 22 OC NISA | 60 | Fügnerova → OC NISA | :35 | 34 | 21 | 1 | 3 / 6 (13:00–19:00) |
|  |  | OC NISA → Fügnerova | :11 | 10 | 21 |  | 1 / 6 (13:00–19:00) |
| 24 | 12 | Doubí, sídliště → Pavlovice, křižovatka | :02 :14 :26 :38 … | 1 | 28 | 6 | 8 / 10 (13:50–15:50) |
|  |  | Pavlovice, křižovatka → Doubí, sídliště | :06 :18 :30 :42 … | 5 | 29 |  | 9 / 10 (13:50–15:50) |
| 24 Radčice | 90 | Doubí, sídliště → Radčice | 15:23 | 52 | 37 | 1 | 4 / 4 (13:00–19:00) |
|  |  | Radčice → Doubí, sídliště | 14:37 | 6 | 37 |  | 3 / 4 (13:00–19:00) |
| 25 | 8 | Broumovská → Ruprechtice, sídliště | 14:04 | 7 | 24 | 7 | 14 / 15 (14:00–16:00) |
|  |  | Ruprechtice, sídliště → Broumovská | 14:06 | 1 | 24 |  | 14 / 15 (14:00–16:00) |
| 26 | 24 | Doubí, sídliště → Krásná Studánka | 14:08 | 19 | 33 | 3 | 4 / 5 (13:20–15:20) |
|  |  | Krásná Studánka → Doubí, sídliště | 14:19 | 6 | 34 |  | 4 / 5 (13:20–15:20) |
| 26 Stráž nad Nisou | 90 | Doubí, sídliště → Stráž nad Nisou | 14:53 | 22 | 38 | 1 | 3 / 4 (13:00–19:00) |
|  |  | Stráž nad Nisou → Doubí, sídliště | 14:11 | 70 | 39 |  | 3 / 4 (13:00–19:00) |
| 27 | 30 | Fügnerova → Růžodol I, Průmyslová zóna SEVER | :25 :55 | 24 | 15 | 2 | 6 / 4 (13:20–15:20) |
|  |  | Růžodol I, Průmyslová zóna SEVER → Fügnerova | :15 :45 | 14 | 14 |  | 6 / 4 (13:20–15:20) |
| 28 | 60 | Fügnerova → Radčice | :50 | 49 | 23 | 1 | 2 / 2 (14:00–16:00) |
|  |  | Radčice → Fügnerova | :15 | 14 | 21 |  | 2 / 2 (14:00–16:00) |
| 29 | 40 | Fügnerova → Kunratická sídliště | 14:05 | 24 | 15 | 1 | 3 / 3 (14:30–16:30) |
|  |  | Kunratická sídliště → Fügnerova | 14:27 | 6 | 15 |  | 3 / 3 (14:30–16:30) |
| 30 | 45 | Fügnerova → Stráž nad Nisou | 14:35 | 4 | 16 | 1 | 3 / 3 (15:00–17:00) |
|  |  | Stráž nad Nisou → Fügnerova | 14:10 | 24 | 17 |  | 2 / 2 (15:00–17:00) |
| 31 | 480 | Fügnerova → Průmyslová zóna Jih | 13:15 13:25 | 254, 264 | 14 | 2 | 2 / 2 (12:00–20:00) |
|  |  | Průmyslová zóna Jih → Fügnerova | 14:09 14:18 | 308, 317 | 15 |  | 4 / 2 (12:00–20:00) |
| 38 | 480 | Fügnerova → U Krematoria | 15:00 | 359 | 5 | 1 | 1 / 1 (12:00–20:00) |
|  |  | U Krematoria → Fügnerova | 15:25 | 384 | 5 |  | 1 / 1 (12:00–20:00) |
| 40 | 20 | Fügnerova → Fügnerova | :00 :20 :40 | 19 | 11 | 1 | 6 / 6 (15:00–17:00) |
| 57 | 15 | Fügnerova → Harcov, kostel | :08 :23 :38 :53 | 7 | 12 | 2 | 1 / 8 (15:00–17:00) |
|  |  | Harcov, kostel → Fügnerova | :08 :23 :38 :53 | 7 | 13 |  | 1 / 8 (15:00–17:00) |
| 59 | 60 | Vratislavice nad Nisou, škola → Vratislavice nad Nisou, škola | :15 | 14 | 20 | 1 | 2 / 2 (12:00–14:15) |
| 500 | 30 | Fügnerova → OC NISA | :25 :55 | 24 | 7 | 1 | 4 / 4 (15:00–17:00) |
|  |  | OC NISA → Fügnerova | :13 :43 | 12 | 10 |  | 4 / 4 (15:00–17:00) |
| 600 | 20 | Fügnerova → Růžodol I, Bauhaus | :10 :30 :50 | 9 | 15 | 2 | 2 / 6 (15:00–17:00) |
|  |  | Růžodol I, Bauhaus → Fügnerova | :10 :30 :50 | 9 | 17 |  | 2 / 6 (15:00–17:00) |

Trips that start or end short of a row’s end are in the next table, not in this one. The pattern of the busiest hours runs all day in the game, so most lines run more often than really outside them.

## Each public line on its busiest pair of stops, 12:00–20:00, 13:00–19:00 and 15:00–17:00

| Line | Between | 12–20 real / typed | 13–19 real / typed | 15–17 real / typed |
|---|---|---|---|---|
| 2 | Krkonošská → Viadukt | 31 / 40 | 27 / 30 | 10 / 10 |
|  | Rybníček → nádraží | 30 / 40 | 26 / 30 | 10 / 10 |
| 3 | Dolní Hanychov → Kubelíkova | 36 / 40 | 29 / 30 | 10 / 10 |
|  | Lidové sady-ZOO → Riegrova | 38 / 40 | 28 / 30 | 11 / 10 |
| 5 | Vratislavice nad Nisou, Pivovarská → Vratislavice nad Nisou, lékárna | 24 / 32 | 24 / 24 | 8 / 8 |
|  | Vratislavice nad Nisou, výhybna → Vratislavice nad Nisou, kostel | 24 / 32 | 23 / 24 | 8 / 8 |
| 11 | Rybníček → Fügnerova | 31 / 32 | 24 / 24 | 8 / 8 |
|  | Jablonec nad Nisou, Tyršovy sady → Jablonec nad Nisou, Liberecká | 32 / 32 | 24 / 24 | 8 / 8 |
| 12 | Fügnerova → Košická | 51 / 56 | 42 / 42 | 15 / 14 |
|  | U Močálu → Košická | 48 / 56 | 40 / 42 | 15 / 14 |
| 13 | Kateřinky, Lesní správa → Kateřinky, Zlatá ulička | 14 / 20 | 13 / 15 | 5 / 5 |
|  | Janův Most → Nad Pianovkou | 14 / 20 | 12 / 15 | 4 / 5 |
| 14 | Polní → Pavlovice, stadion | 10 / 16 | 8 / 12 | 2 / 4 |
|  | Fügnerova → Šaldovo náměstí | 11 / 16 | 8 / 12 | 3 / 4 |
| 15 | Fügnerova → Šaldovo náměstí | 23 / 32 | 19 / 24 | 5 / 8 |
|  | Technická univerzita → Husova | 23 / 32 | 19 / 24 | 7 / 8 |
| 16 | Karlinky → Ostašov, slévárna | 19 / 24 | 16 / 18 | 6 / 6 |
|  | Františkov, škola → Viadukt | 19 / 24 | 16 / 18 | 6 / 6 |
| 17 | Fügnerova → Košická | 15 / 16 | 12 / 12 | 4 / 4 |
| 18 | U Pramenů → U Trianglu | 28 / 30 | 24 / 22 | 8 / 8 |
|  | Fügnerova → Šaldovo náměstí | 22 / 30 | 18 / 22 | 6 / 8 |
| 19 | Fügnerova → Šaldovo náměstí | 14 / 21 | 10 / 16 | 4 / 5 |
|  | Starý Harcov, střelnice → Harcov, Zahrádky | 12 / 21 | 9 / 16 | 3 / 5 |
| 20 | Pilínkov → Pilínkov, křižovatka | 20 / 24 | 17 / 18 | 6 / 6 |
|  | Fügnerova → Košická | 15 / 24 | 12 / 18 | 5 / 6 |
| 21 | Králův Háj → U Vodárny | 31 / 48 | 25 / 36 | 9 / 12 |
|  | Fügnerova → Šaldovo náměstí | 30 / 48 | 24 / 36 | 9 / 12 |
| 22 | Fügnerova → Textilana | 32 / 40 | 27 / 30 | 10 / 10 |
|  | Kunratická sídliště → Východní | 28 / 40 | 23 / 30 | 7 / 10 |
| 24 | Fügnerova → Košická | 28 / 45 | 23 / 34 | 7 / 11 |
|  | U Dvora → Dopravní hřiště | 26 / 45 | 21 / 34 | 7 / 11 |
| 25 | Ruprechtice, Hlávkova → Ruprechtice, sídliště | 47 / 60 | 39 / 45 | 13 / 15 |
|  | Ruprechtice, sídliště → Ruprechtice, Hlávkova | 45 / 60 | 37 / 45 | 14 / 15 |
| 26 | Fügnerova → Šaldovo náměstí | 14 / 26 | 12 / 19 | 4 / 7 |
|  | Krásná Studánka → Krásná Studánka, Švestková | 14 / 25 | 12 / 19 | 4 / 6 |
| 27 | Růžodol I, Průmyslová zóna SEVER → Růžodol I, Obchodní | 13 / 16 | 12 / 12 | 4 / 4 |
|  | Růžodol I, Úvozní → Růžodol I, Ostašovská | 12 / 16 | 11 / 12 | 3 / 4 |
| 28 | Růžodol I → Růžodol I, Mlýn | 4 / 8 | 4 / 6 | 1 / 2 |
|  | Radčice → Radčice, Jedlová | 3 / 8 | 3 / 6 | 2 / 2 |
| 29 | Husova → Technická univerzita | 6 / 12 | 5 / 9 | 2 / 3 |
|  | Kunratická sídliště → Východní | 6 / 12 | 5 / 9 | 2 / 3 |
| 30 | nádraží → Babylon | 11 / 11 | 9 / 8 | 3 / 3 |
|  | Fügnerova → Babylon | 10 / 11 | 8 / 8 | 3 / 3 |
| 31 | Banskobystrická → Kavkazská | 6 / 2 | 6 / 2 | 1 / 0 |
|  | Fügnerova → Košická | 2 / 2 | 2 / 2 | 0 / 0 |
| 38 | Fügnerova → U Krematoria | 1 / 1 | 1 / 1 | 1 / 1 |
|  | U Krematoria → Fügnerova | 1 / 1 | 1 / 1 | 1 / 1 |
| 40 | Fügnerova → Šaldovo náměstí | 19 / 24 | 14 / 18 | 6 / 6 |
| 57 | Fügnerova → Šaldovo náměstí | 17 / 32 | 14 / 24 | 7 / 8 |
|  | Univerzitní koleje → Technická univerzita | 18 / 32 | 14 / 24 | 6 / 8 |
| 59 | Vratislavice nad Nisou, Vinařská → Vratislavice nad Nisou, Tulipánová | 3 / 8 | 2 / 6 | 0 / 2 |
| 500 | OC NISA → OC NISA kino | 14 / 16 | 12 / 12 | 4 / 4 |
|  | Fügnerova → OC NISA | 13 / 16 | 11 / 12 | 4 / 4 |
| 600 | Fügnerova → Šaldovo náměstí | 24 / 24 | 18 / 18 | 6 / 6 |
|  | Šaldovo náměstí → Fügnerova | 24 / 24 | 18 / 18 | 6 / 6 |

## The passenger’s side: waits at every pair of stops

`scripts/08_waits.py`: the mean wait of somebody who comes at any minute (60 at most), all lines of the page together, real / typed.

| Hours | Pairs of stops | Mean wait, min | Departures | Pairs that wait 3 min or more longer |
|---|---|---|---|---|
| 15:00–17:00 | 445 | 15.3 / 11.4 | 4302 / 5032 | Kavkazská → Garáže ČSAD 31 → 60; U Slunného potoka → Banskobystrická 32 → 60; Banskobystrická → U Slunného potoka 43 → 60; Růžodol I, Globus → Šaldovo náměstí 16 → 60; Průmyslová → Banskobystrická 36 → 60; Doubí, Obilná → Pilínkov, křižovatka 11 → 16 |
| 14:00–16:00 | 454 | 14.2 / 12.1 | 4756 / 5043 | Banskobystrická → U Slunného potoka 32 → 60; U Slunného potoka → Banskobystrická 30 → 60; Kavkazská → Garáže ČSAD 29 → 60; Růžodol I, Globus → Šaldovo náměstí 16 → 60; Doubí, sídliště → Doubí, pošta 26 → 60; Průmyslová → Banskobystrická 26 → 60; Rochlice → Vesec, samoobsluha 29 → 60; Košická → Čechova 31 → 60; Garáže ČSAD → Kamenická 37 → 60; Doubí, Obilná → Pilínkov, křižovatka 9 → 16; Stráž nad Nisou, Kateřinská → Pavlovice, křižovatka 23 → 30; Stráž nad Nisou, Neumannova → Stráž nad Nisou, Kateřinská 23 → 30; Stráž nad Nisou, Oblouková → Stráž nad Nisou, Neumannova 23 → 30; Ševčíkova → Krejčího 23 → 30; U Slunného potoka → Průmyslová 11 → 16; Růžodol I → Růžodol I, Mlýn 12 → 16; Sokolská → Dožínková 26 → 30; Růžodol I, Mlýn → Stráž nad Nisou, Oblouková 12 → 16; Průmyslová zóna Jih → U Slunného potoka 10 → 14; Pilínkov, křižovatka → Doubí, Obilná 13 → 16; Banskobystrická → Kavkazská 20 → 23 |
| 13:00–18:00 | 465 | 17.3 / 13.3 | 10547 / 12610 | Banskobystrická → U Slunného potoka 27 → 60; U Slunného potoka → Banskobystrická 36 → 60; Kavkazská → Garáže ČSAD 35 → 60; Růžodol I, Globus → Šaldovo náměstí 16 → 60; Průmyslová → Banskobystrická 38 → 60; Doubí, sídliště → Doubí, pošta 39 → 60; Rochlice → Vesec, samoobsluha 40 → 60; Košická → Čechova 41 → 60; Pavlovice, křižovatka → Pavlovice, Letná 48 → 60 |

The pairs that wait longer, with the reason:
- *Růžodol I, Globus → Šaldovo náměstí*: only the way of the 600s that turn at Globus; all 600s go by NC Géčko here, so the pair reads as unserved. *Banskobystrická ↔ U Slunného potoka*, *Průmyslová → Banskobystrická*: 22 goes by České mládeže here, both ways. *Pavlovice, křižovatka → Pavlovice, Letná*: the few 12s that go one stop beyond Letná. *Rochlice → Vesec*, *Košická → Čechova*, *Doubí, sídliště → Doubí, pošta*: the road of 60.
- *Kavkazská → Garáže ČSAD*, *U Slunného potoka → Banskobystrická*, *Garáže ČSAD → Kamenická*: shift buses 31, 33, 34 and 35.
- *Doubí, Obilná ↔ Pilínkov, křižovatka*: one 20 in three goes by Doubí, UCT.
- *Stráž nad Nisou, Oblouková – Kateřinská*, *Sokolská → Dožínková*: 28 once an hour for three uneven trips in two hours. *Ševčíkova → Krejčího*: 12 Broumovská once an hour.
- *Průmyslová zóna Jih → U Slunného potoka → Průmyslová*: the end of the shift, 22 under To check, 31 with two of its trips.

## One line for two ends, or two lines

The timetable marks no run-ons of DPMLJ (`through.tsv`: none of a licence 545…) and there is no live map with its buses, so joins are decided by the turns of the timetable at Fügnerova and Rudolfov and by the buses each form needs.

| Line | Evidence | One line | Apart | Decision |
|---|---|---|---|---|
| 16 Novina / Karlov at Fügnerova | Arrivals 15:35, 15:58, 16:19, 16:43 and 17:04, departures 15:45, 16:05, 16:25, 16:45 and 17:05: every bus goes on after 1 to 10 minutes to another end than it came from (16:43 from Novina → 16:45 to Karlov, 16:19 from Ostašov → 16:25 to Novina). | 2 | 2 + 1 | One line, Fügnerova twice; 3 buses with 16 Machnín, as many as the real line needs |
| 16 Machnín | It closes its round in 60 minutes alone. | – | 1 | A line of its own |
| 18 Bedřichov / Škola Kateřinky at Fügnerova | 15:45 from Bedřichov → 15:55, 15:34 from the school → 15:35 to Bedřichov. | 2 | 2 + 1 at the real minutes | One line; the second bus an hour to the school is a line of its own (1 bus) |
| 15 Harcov, kostel / Myslivna | The buses mix, a round to each end closes in the hour. | 3 | 2 + 1 | A tie, two plain lines |
| 22 east / west at Fügnerova | East every 12 minutes, west every 20; nine trips a day of 13:00–19:00 run through one way and four the other. | – | 3 + 3 | Two halves with a rate each; the card says that some buses run through |
| 20 straight / by Doubí, UCT | 60 minutes a round either way. | 3 | 2 + 1 | A tie, two plain lines |
| 12 Zelené Údolí / Broumovská | One in six or seven to Broumovská, no fixed order. | – | 6 + 1 | Two lines |
| 13, 24, 26 at Doubí and Pavlovice | One bus in turn every 6 to 8 minutes; which bus goes where is not visible. | – | 4 + 6 + 3, branches 1 + 1 | One plain line each |
| 19 / 18 at Rudolfov, Česká chalupa | On 12 January eleven buses come in there and eleven leave, each in the same minute and always under the other number (after noon 14:52, twice 17:50, 19:36 and 19:37). The September files show it without the double minute: 18 in and 19 out 17:47, 19 in and 18 out 17:53. | 1 | 1 + 1 | One line, 19 + 18: out as 19 and back as 18, then the other way round; two timed rows every 90; `through-links.tsv` has the five links 12:00–20:00 |
| 57 Univerzitní koleje / Harcov, kostel | 11 of 14 trips of 13:00–19:00 turn at Univerzitní koleje, three go on, each way. | – | 2 + 1; all to Harcov, kostel: 2 | All to Harcov, kostel |

## Hand decisions, line by line

- **Windows.** The rule's window for every line; by hand: 59 the hours of its trips; 31 and 38 (every 480) 12:00–20:00; the branch lines with one to two trips an hour (12 Broumovská, 15 Myslivna, 20 Doubí, UCT, 22 Průmyslová zóna Jih, 22 OC NISA, 24 Radčice, 26 Stráž nad Nisou) 13:00–19:00, 19 + 18 12:00–20:00.
- **2 and 3**: every departure from 12:55 to 16:44 exactly, 6 minutes apart as really. Trips to and from Rybníček are the first and last runs of the trams.
- **5 and 11**: 5 exact. 11 from Viadukt 1 minute after the real one: the real trams come in at :39 and leave at :40. With 16 minutes to wait the line would need 6 trams. Between Fügnerova and Vratislavice 7 and 8 minutes apart as really.
- **12**: from Zelené Údolí at :05 (mod 10) as from 14:05 to 15:45, from Letná at :02 so that the round closes in 60 minutes; Broumovská in the middle between two of them (5 minutes at Dobiášova and at Pavlovice, both ways). Trunk Fügnerova – Dobiášova 15:00–17:00: 14 each way for really 15 and 14.
- **13, 24, 26** were set together on the real pattern of 13:50–15:30, one bus every 6 minutes, in turn 24, 13, 24, 26: from Doubí 24 at :02 :14 :26 :38 :50, 13 at 14:20 and 14:44, 26 at 14:32 (all real departures); from Pavlovice, křižovatka 24 at :06 :18 :30 …, 13 and 26 at :00 :12 :24 …. Each line has five (13, 26) or ten (24) in two hours, what its own busiest two hours have.
  The two branches run in the gaps, 3 minutes after another bus, each every 90 with 1 bus: 24 Radčice from Doubí 13:53, 16:53 and 18:23 (real 13:51, 17:08 and 18:20; 16:14 lies between two), Radčice 14:37 and 17:37 (real 14:34 and 17:57); 26 Stráž nad Nisou from Doubí 13:23, 14:53 and 17:53 (real 13:20, 14:58 and 17:56), back 14:11, 15:41 and 18:41 (real 14:02, 15:41 and 18:43). Every 120 needs a bus each too, but gave Radčice fewer buses than really and left three trips to Stráž nad Nisou about an hour from any typed one. Taking a slot of the main line instead would cost one more bus each. With 28 Radčice has ten buses each way from 13:00 to 19:00, really seven and six.
- **13** all to Škola Kateřinky (really six of twelve): 4 buses either way.
- **14**: uneven, every 30 as in its busiest hours (13:10–15:10: 4 and 3); 13:19, 14:18, 13:18, 13:52 and 14:49 are met within 4 minutes. Every 40 would need as many buses.
- **15, 19, 29 and 57** share the road Fügnerova – Husova – Technická univerzita: 15 at :00 :15 :30 :45, 57 at :08 :23 :38 :53, 19 at :19 and :49 and 19 + 18 as 19 at :04 or :34, each in the middle between a 15 and a 57; 29 keeps its real minutes and leaves with a 15 once in two hours. Mean wait there from 14:00 to 17:00 2.4 minutes out and 2.8 back, really 3.2 and 3.8. 16 has no stop in common with 57 but Fügnerova, 18 only Fügnerova and Šaldovo náměstí, where a bus leaves every 1 to 2 minutes: nothing to move.
- **15**: :00 (Myslivna), :15, :30 and :45 as from 14:00 to 15:15. Every 20 as later would need as many buses.
- **16**: Fügnerova :05, :25 and :44, one minute off so that Karlov has time to turn; back from Novina :05 for :07, from Machnín :40 for :41. Ostašov is three stops before Karlov.
- **18**: out exactly every 20 minutes as from 14:55 to 16:55. Back :15 (school, real 15:16) and :17 (Bedřichov, exact); the third one :47, 10 minutes after the real :37, because at U Pramenů it would otherwise follow the Bedřichov bus and leave a gap of 38 minutes.
- **19**: every 30, a round closes in 30 minutes with 2 minutes at each end. **19 + 18** every 90: Fügnerova 14:34 as 19 (17 minutes), on from Rudolfov at 14:51 as 18 (22), back at 15:13; Fügnerova 15:19 as 18 (22), on from Rudolfov at 15:41 as 19 (21), back at 16:02; turns of 6 and 2 minutes, 1 bus. Real 14:35, 17:33 and 19:19 as 19 (typed 14:34, 17:34 and 19:04), 17:28 and 19:15 as 18 (typed 16:49, 18:19 and 19:49); every real trip has a typed one within 39 minutes. At Starý Harcov the second round comes in the middle between two 19s. At Škola Kateřinky the first one leaves at 14:55 in the longest gap of 18 and, on every second round (16:25), 2 minutes before the 18 from Bedřichov. Every 120 would match the number better, but leave the 17:33 an hour off.
- **57**: read from Tue 2 March 2027 (`scripts/02b_term.py`; no trip on 12 January). It runs on 140 of the workdays from 4 January to 10 December 2027, on 107 of them with 54 trips, on 26, nearly all of them Fridays, with 38. 15:00–17:00: seven out and six back; every 15 (8) and every 20 (6) need two buses each, towards the city the 57 of :23 follows the 15 from Myslivna (:21 at Harcov, kostel) after 2 minutes, once an hour; a form with four rows for both ends avoids that with six rows in all and the same 2 buses. Every 15 fits the gaps of 15. :08 is the minute of the real 14:23 and 15:53.
- **20 and 60**: from 13:00 to 19:00 18 leave Fügnerova (12 as 20, 6 as 60) and 16 come back, all as 20: every 20 minutes. One in three by Doubí, UCT, a stop without another bus (really two out, four back), at no extra bus. All to Šimonovice: 11 of 18 really.
- **21**: every 10 with the 2 buses that every 15 would need too.
- **22**: east every 12 at :10 (mod 12), every real departure from Fügnerova from 14:10 to 17:10 exactly, as two lines every 24: Kunratická sídliště 15:10 (1 bus) and Mšenská 15:22 (2 buses). The real Mšenská trips 15:22, 15:46, 16:34 and 17:25 are met, the 14:22 and the 14:46 lie 12 minutes beside one; 13:00–19:00 15 for 8 out and 9 back. West :15, :35 and :55, exact from 14:35 to 16:55; the way back chosen between the three 16s an hour on the road Františkov – Fügnerova (9 to 11 minutes apart).
- **25**: Broumovská exact from 14:04 to 15:08. From Ruprechtice 2 minutes after the real departure, because the real buses turn in 0 or 8 minutes there.
- **27**: every 30 with the real minutes; the 13:20, 13:25 and one of two 14:15 are shift extras.
- **28**: 14:50 and 15:15 exact, once an hour; three rounds from 13:00 to 19:00 really.
- **29** every 40, **30** every 45 (exact from 14:35 to 17:35).
- **31**: every 480, exact, for Garáže ČSAD, which no other line here serves. The shifts change every 8 hours, so 5:15, 13:15 and 21:15 are real too.
- **38**: every 480, exact, the only bus of U Krematoria (three rounds a day).
- **59**: hourly at :15 for the rounds 12:15, 13:15 and 14:15; an exact row every 480 would need the same bus.
- **500** exact. **600**: at Fügnerova :10, :30 and :50 exact; all to Bauhaus, because the two buses that the real pattern needs can do that too.

## Left out

- **23, 32, 33, 34, 35, 36, 37, 51, 52, 53, 55, 56, 60** and the night buses **91–94, 97–99**: the page says why, with their minutes. 39 and 58 run at weekends, 54 on Fridays; 902 and 903 ended on 23 December.
- Stops with no line here: Pekárny (12 and 23 before 7:30 and after 21:00), U Soudu and Jungmannova (two morning rounds of 36), základní škola Jabloňová (51) and základní škola Vrchlického (55, 92), Liplastec (one 22 at 22:06).

## Stop names

DPMLJ's file writes the stops of other municipalities with their own name in front (Jablonec nad Nisou, Stráž nad Nisou, Bedřichov, Šimonovice, Kryštofovo Údolí); `config.towns` keeps them, so they equal those of the regional pages. Vratislavice nad Nisou, Radčice, Machnín and Krásná Studánka are parts of Liberec.

## Timetable versions, works

- Trams (`works_2027.md`, part 2): nothing is closed on 12 January, all four lines are typed over their whole road. 2 and 3 run beyond Fügnerova again since 23 December 2026 (the track on Masarykova třída was closed from 20 June); their files of 2 January – 30 June 2027 are the regular service. The track Jánská – Rybníček – Žitavská is to be rebuilt from the middle of March 2027 for about 11 months, which touches 2, 3, 5 and 11: no timetable yet, look again in March. 5 and 11 have one file (1 September 2026 – 11 December 2027).
- 19: the file valid on 12 January (6022.zip, 22 December – 30 January) is read, not the lasting one (1081.zip): only it fits the 18 valid since 20 December, bus by bus at Rudolfov (19 out 9:28 as the 18 comes in, 19 in 14:52 as the 18 leaves).
- 15, 19, 21, 29 and 57 go by Klášterní and poliklinika towards Fügnerova since 1 December 2026, in files valid to 11 December 2027: read as they run.
- 57: term days until 8 January, from the middle of February to 21 May and from 20 September to the end of the file (11 December 2027).

## Not settled

- Turns: no recording of DPMLJ's buses exists. The changes of end at Fügnerova (16, 18), the change of number at Rudolfov (19 + 18) and the 1-minute turn of 11 at Viadukt rest on the timetable alone; whether passengers stay on at Rudolfov it doesn't say.
- Trams run as single cars: solo is the usual form in the register, which has no day records for Liberec.

## Checks

- Step 4 (every slot of the model window against the real trips between the same ends within 3 minutes): 80 rows, 26 pass, 54 do not. Slots with no real trip within 3 minutes:
  - 11: Jablonec nad Nisou, Tyršovy sady → Viadukt EMPTY 16:38 16:53.
  - 12: Zelené Údolí → Letná EMPTY 15:05 16:15 16:35 16:45; Pavlovice, Letná → Zelené Údolí EMPTY 15:02 15:42 16:02 16:22 16:32 16:52.
  - 12 Broumovská: Broumovská → Letná EMPTY 13:07 14:07 15:07 16:07 17:07 18:07; Pavlovice, Letná → Broumovská EMPTY 14:37 16:37 17:37.
  - 13: Doubí, sídliště → Škola Kateřinky EMPTY 14:44 15:08 15:56; Škola Kateřinky → sídliště EMPTY 14:49 15:37 16:01.
  - 14: Fügnerova → Globus EMPTY 13:48 14:48; Růžodol I, Globus → Fügnerova EMPTY 13:48 14:18.
  - 15: Fügnerova → kostel EMPTY 13:45 14:30 14:45; Harcov, kostel → Fügnerova EMPTY 13:45 14:00 14:30 14:45.
  - 15 Myslivna: Harcov, Myslivna → Fügnerova EMPTY 13:17 15:17 17:17.
  - 16: Fügnerova → Karlov pod Ještědem EMPTY 15:44; Karlov pod Ještědem → Fügnerova EMPTY 16:04.
  - 16 Machnín: Machnín, železniční zastávka → Fügnerova EMPTY 15:40.
  - 18: Fügnerova → Škola Kateřinky EMPTY 15:55; Škola Kateřinky → Fügnerova EMPTY 16:15.
  - 18 Škola Kateřinky: Škola Kateřinky → Fügnerova EMPTY 15:47.
  - 19: Fügnerova → střelnice EMPTY 15:19 15:49 16:19 16:49; Starý Harcov, střelnice → Fügnerova EMPTY 15:03 15:33 16:33.
  - 19 + 18: Fügnerova → Česká chalupa EMPTY 13:04 16:04 19:04; Fügnerova → Česká chalupa EMPTY 12:19 13:49 15:19 16:49 18:19 19:49.
  - 20: Fügnerova → Šimonovice EMPTY 15:45 16:05; Šimonovice → Fügnerova EMPTY 15:13 15:33 16:13 16:33.
  - 20 Doubí, UCT: Fügnerova → Šimonovice EMPTY 13:25 14:25 15:25 16:25 17:25 18:25; Šimonovice → Fügnerova EMPTY 13:53 14:53 15:53 16:53 17:53 18:53.
  - 21: Králův Háj → Králův Háj EMPTY 14:23 15:23 15:33 15:53.
  - 22 Kunratická sídliště: Fügnerova → Kunratická sídliště EMPTY 14:22 14:46; Kunratická sídliště → Fügnerova EMPTY 14:34 15:46.
  - 22 Mšenská: Fügnerova → Mšenská EMPTY 14:10 14:34 14:58; Kunratice, Mšenská → Fügnerova EMPTY 14:18 15:30 15:54.
  - 22 Průmyslová zóna Jih: Fügnerova → Průmyslová zóna Jih EMPTY 13:15 13:55 14:15 14:55 15:15 15:55 16:55 17:55 18:15 18:55; Průmyslová zóna Jih → Fügnerova EMPTY 13:50 14:30 14:50 15:30 15:50 16:30 16:50 17:30 17:50 18:30 18:50.
  - 22 OC NISA: Fügnerova → OC NISA EMPTY 13:35 16:35 17:35 18:35; OC NISA → Fügnerova EMPTY 13:11 14:11 15:11 16:11 17:11 18:11.
  - 24: Doubí, sídliště → křižovatka EMPTY 13:50 14:02 15:02; Pavlovice, křižovatka → sídliště EMPTY 14:30 14:42 14:54 15:18.
  - 24 Radčice: Doubí, sídliště → Radčice EMPTY 15:23 16:53; Radčice → sídliště EMPTY 13:07 16:07 17:37.
  - 26: Doubí, sídliště → Krásná Studánka EMPTY 13:20 14:08 14:56; Krásná Studánka → sídliště EMPTY 13:31 13:55 14:19 15:07.
  - 26 Stráž nad Nisou: Doubí, sídliště → Stráž nad Nisou EMPTY 14:53 16:23; Stráž nad Nisou → sídliště EMPTY 14:11 17:11.
  - 27: Fügnerova → Průmyslová zóna SEVER EMPTY 13:55; Růžodol I, Průmyslová zóna SEVER → Fügnerova EMPTY 13:45.
  - 28: Fügnerova → Radčice EMPTY 15:50; Radčice → Fügnerova EMPTY 14:15.
  - 29: Fügnerova → Kunratická sídliště EMPTY 14:45; Kunratická sídliště → Fügnerova EMPTY 15:07.
  - 31: Průmyslová zóna Jih → Fügnerova FEWER.
  - 57: Fügnerova → kostel EMPTY 15:23 15:38 15:53 16:08 16:23 16:38 16:53; Harcov, kostel → Fügnerova EMPTY 15:08 15:23 15:38 15:53 16:08 16:23 16:38 16:53.
  - 600: Fügnerova → Bauhaus EMPTY 15:10 15:30 16:10 16:30; Růžodol I, Bauhaus → Fügnerova EMPTY 15:30 15:50 16:30 16:50.
- `branch_check`: no row is read at a midpoint. `path_check`: total 1. `passing_check`: 18 lines EACH WAY and 3 ONE WAY (545018, 545015, 545012, 545024, 545019, 545057, 545005, 545013, 545022, 545014, 545016, 545027, 545020, 545026, 545025, 545003, 545030, 545029, 545002, 545028, 545031): trips outside the hours of the pattern, and the trips named on the cards.
- Coverage: 222 stops served 13:00–19:00, all on a line here but základní škola Vrchlického (named on the page).
- Stops of the lines not modelled that no line here has: 23: Pekárny; 36: Jungmannova, U Soudu; 51: základní škola Jabloňová; 55: základní škola Vrchlického; 92: základní škola Vrchlického.
- Turns: the shortest is 2 minutes (11 Viadukt, 12 Broumovská Broumovská, 14 Fügnerova, 15 Fügnerova, 15 Myslivna Harcov, Myslivna, 16 Fügnerova (1), 16 Karlov pod Ještědem (4), 16 Machnín Fügnerova, 18 Fügnerova (1), 19 Fügnerova, 19 Starý Harcov, střelnice, 19 + 18 Fügnerova (1), 22 Kunratická sídliště Fügnerova, 22 Kunratická sídliště Kunratická sídliště, 22 Mšenská Fügnerova, 25 Ruprechtice, sídliště, 26 Krásná Studánka, 28 Radčice, 500 Fügnerova, 57 Fügnerova). Every interval divides 1440, at most 8 values a row, every typed value = (real − 61) mod the interval: checked for every row. Longest stop list of one Simutrans line: (72, '16').
- Vehicles, running times and minutes written on the cards are those of the output, and every row has the stops and the running time of one real trip (checked by this script).

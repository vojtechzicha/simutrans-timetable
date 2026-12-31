# Method check, Plzeň (city page), 22 Dec 2026

The record of the design in `authoring/set_lines.py`. Timetable: PMDP’s own feed of 18 Dec 2026, trips of Tue 12 Jan 2027 (45 lines, 4,715 trips), and DOREZA’s 440070 from the CIS JŘ export of 22 Dec 2026 (20 trips). Rules: `kb/rules/city-fleet-sheets.md` and the brief’s "The city page": each line at its own busiest two hours of 13:00–18:00, 15:00–17:00 where that is within one departure (trips to and from Karlov, Cínová, Zátiší and Vozovna Slovany not counted); both ends at one rate; plain intervals, the nearest one that gives at least the real number of departures; every terminus a loop, typed = real − 61, mod the interval; depot, school and single extra trips listed. Written by `authoring/write_method_check.py`.

## Totals

39 cards with a schedule (33 and 40 share one), 47 Simutrans lines, 102 rows with a timetable, 128 typed values, 6 lines every 480 (12 Letkov, 17, 22 Jasmínová, 23, 56, 58).
Vehicles: 42 trams, 66 trolleybuses, 76 buses, 184 in all.

On the road at once from 14:00 to 17:00, without the waits at the ends: up to 38 trams, up to 62 trolleybuses, up to 59 buses.

## Every row

| Simutrans line | Every | Entry → end | Real minutes | Typed (Offset, Also at) | Running time | Vehicles | Model window: real / typed |
|---|---|---|---|---|---|---|---|
| 1 | 5 | Slovany → Bolevec | :04 :09 :14 :19 … | 3 | 23 | 11 | 24 / 24 (13:50–15:50) |
|  |  | Bolevec → Slovany | :01 :06 :11 :16 … | 0 | 24 |  | 24 / 24 (13:50–15:50) |
| 2 | 5 | Skvrňany → Světovar | :02 :07 :12 :17 … | 1 | 28 | 12 | 24 / 24 (14:30–16:30) |
|  |  | Světovar → Skvrňany | :03 :08 :13 :18 … | 2 | 26 |  | 23 / 24 (14:30–16:30) |
| 4 | 6 | Košutka → Univerzita | :04 :10 :16 :22 … | 3 | 25 | 19 | 18 / 20 (14:10–16:10) |
|  |  | Univerzita → Košutka | :02 :08 :14 :20 … | 1 | 24 |  | 20 / 20 (14:10–16:10) |
|  |  | Košutka → Bory | :01 :07 :13 :19 … | 0 | 23 |  | 22 / 20 (14:10–16:10) |
|  |  | Bory → Košutka | :01 :07 :13 :19 … | 0 | 22 |  | 21 / 20 (14:10–16:10) |
| 10 | 12 | Tylova → Černice | :08 :20 :32 :44 … | 7 | 23 | 5 | 6 / 10 (15:00–17:00) |
|  |  | Černice → Tylova | :06 :18 :30 :42 … | 5 | 24 |  | 6 / 10 (15:00–17:00) |
| 11 | 30 | Ústřední hřbitov → Křimice | :12 :42 | 11 | 32 | 5 | 4 / 4 (15:00–17:00) |
|  |  | Křimice → Ústřední hřbitov | :18 :48 | 17 | 33 |  | 4 / 4 (15:00–17:00) |
|  |  | Ústřední hřbitov → Malesice | :27 :57 | 26 | 31 |  | 4 / 4 (15:00–17:00) |
|  |  | Malesice → Ústřední hřbitov | :05 :35 | 4 | 31 |  | 4 / 4 (15:00–17:00) |
| 12 | 5 | Nová Hospoda → Božkov | :00 :05 :10 :15 … | 4 | 30 | 13 | 22 / 24 (14:00–16:00) |
|  |  | Božkov → Nová Hospoda | :02 :07 :12 :17 … | 1 | 30 |  | 20 / 24 (14:00–16:00) |
| 12 Letkov | 480 | Nová Hospoda → Letkov, V Podlesí | 12:53 14:18 | 232, 317 | 38 | 1 | 2 / 2 (12:00–20:00) |
|  |  | Letkov, V Podlesí → Nová Hospoda | 13:40 15:13 | 279, 372 | 36 |  | 2 / 2 (12:00–20:00) |
| 13 | 12 | Na Dlouhých → NC Černice | :05 :17 :29 :41 … | 4 | 37 | 7 | 9 / 10 (15:00–17:00) |
|  |  | NC Černice → Na Dlouhých | :09 :21 :33 :45 … | 8 | 36 |  | 10 / 10 (15:00–17:00) |
| 14 | 30 | Pařížská → Sídliště Bory | :28 :58 | 27 | 18 | 2 | 4 / 4 (13:30–15:30) |
|  |  | Sídliště Bory → Pařížská | :06 :36 | 5 | 20 |  | 4 / 4 (13:30–15:30) |
| 15 | 10 | Lobzy → Borská pole | :02 :12 :22 :32 … | 1 | 29 | 7 | 11 / 12 (14:00–16:00) |
|  |  | Borská pole → Lobzy | :07 :17 :27 :37 … | 6 | 29 |  | 11 / 12 (14:00–16:00) |
| 15 Nová Hospoda | 40 | Lobzy → Nová Hospoda | 14:27 | 6 | 31 | 2 | 6 / 7 (13:30–18:00) |
|  |  | Nová Hospoda → Lobzy | 14:30 | 9 | 32 |  | 4 / 7 (13:30–18:00) |
| 16 | 5 | Doubravka → Sídliště Bory | :04 :09 :14 :19 … | 3 | 28 | 13 | 22 / 24 (15:00–17:00) |
|  |  | Sídliště Bory → Doubravka | :00 :05 :10 :15 … | 4 | 31 |  | 21 / 24 (15:00–17:00) |
| 17 | 480 | Doubravka → Nová Hospoda | 17:12 13:11 13:39 15:20 | 11, 250, 278, 379 | 30 | 2 | 4 / 4 (12:00–20:00) |
|  |  | Nová Hospoda → Doubravka | 16:10 18:07 14:06 14:18 | 66, 305, 317, 429 | 36 |  | 5 / 4 (12:00–20:00) |
| 18 | 60 | CAN Husova → Borská pole | :30 | 29 | 16 | 1 | 4 / 4 (14:00–18:00) |
|  |  | Borská pole → CAN Husova | :05 | 4 | 15 |  | 5 / 4 (14:00–18:00) |
| 22 | 30 | Koterov → Malvíny | :11 :41 | 10 | 32 | 5 | 6 / 4 (14:10–16:10) |
|  |  | Malvíny → Koterov | :18 :48 | 17 | 33 |  | 6 / 4 (14:10–16:10) |
|  |  | Koterov → Škoda VIII. brána | :26 :56 | 25 | 34 |  | 1 / 4 (14:10–16:10) |
|  |  | Škoda VIII. brána → Koterov | :09 :39 | 8 | 30 |  | 3 / 4 (14:10–16:10) |
| 22 Jasmínová | 480 | Malvíny → Jasmínová | 13:30 | 269 | 25 | 1 | 1 / 1 (12:00–20:00) |
|  |  | Jasmínová → Malvíny | 14:05 | 304 | 28 |  | 1 / 1 (12:00–20:00) |
| 49 | 30 | Hlavní nádraží → Areál FN | :15 :45 | 14 | 15 | 2 | 4 / 4 (15:00–17:00) |
|  |  | Areál FN → Hlavní nádraží | :02 :32 | 1 | 19 |  | 4 / 4 (15:00–17:00) |
| 20 | 15 | Mrakodrap → Bílá Hora | :00 :15 :30 :45 | 14 | 15 | 3 | 8 / 8 (15:00–17:00) |
|  |  | Bílá Hora → Mrakodrap | :02 :17 :32 :47 | 1 | 15 |  | 8 / 8 (15:00–17:00) |
| 21 | 15 | Bory → Litice | :10 :25 :40 :55 | 9 | 10 | 2 | 8 / 8 (14:20–16:20) |
|  |  | Litice → Bory | :07 :22 :37 :52 | 6 | 10 |  | 8 / 8 (14:20–16:20) |
| 23 | 480 | Bory → Slovany | 15:20 | 379 | 23 | 1 | 0 / 1 (12:00–20:00) |
|  |  | Slovany → Bory | 14:00 | 299 | 22 |  | 1 / 1 (12:00–20:00) |
| 24 | 30 | Bory → Bolevec | :17 :47 | 16 | 40 | 3 | 4 / 4 (13:00–15:00) |
|  |  | Bolevec → Bory | :29 :59 | 28 | 39 |  | 2 / 4 (13:00–15:00) |
| 25 | 30 | Bory → Bolevec | :07 :37 | 6 | 37 | 3 | 3 / 4 (14:20–16:20) |
|  |  | Bolevec → Bory | :17 :47 | 16 | 36 |  | 2 / 4 (14:20–16:20) |
| 26 | 60 | Bory → Lhota | :20 :40 | 19, 39 | 16 | 2 | 3 / 4 (15:00–17:00) |
|  |  | Lhota → Bory | :04 :44 | 3, 43 | 16 |  | 4 / 4 (15:00–17:00) |
| 26 Nová Ves | 60 | Bory → Nová Ves [PJ] | :00 | 59 | 17 | 1 | 2 / 2 (15:00–17:00) |
|  |  | Nová Ves [PJ] → Bory | :23 | 22 | 13 |  | 2 / 2 (15:00–17:00) |
| 27 | 30 | Mrakodrap → Sídliště Košutka | :01 :31 | 0 | 16 | 2 | 4 / 4 (15:00–17:00) |
|  |  | Sídliště Košutka → Mrakodrap | :12 :42 | 11 | 16 |  | 4 / 4 (15:00–17:00) |
| 28 | 30 | CAN Husova → Papírna Bukovec | :03 :33 | 2 | 30 | 5 | 4 / 4 (15:00–17:00) |
|  |  | Papírna Bukovec → CAN Husova | :11 :41 | 10 | 30 |  | 4 / 4 (15:00–17:00) |
|  |  | CAN Husova → Bukovec | :18 :48 | 17 | 26 |  | 4 / 4 (15:00–17:00) |
|  |  | Bukovec → CAN Husova | :00 :30 | 29 | 26 |  | 4 / 4 (15:00–17:00) |
| 29 | 15 | Borská pole → Doubravka | :04 :19 :34 :49 | 3 | 31 | 6 | 7 / 8 (15:00–17:00) |
|  |  | Doubravka → Borská pole | :04 :19 :34 :49 | 3 | 31 |  | 8 / 8 (15:00–17:00) |
| 30 | 15 | Bory → Sídliště Košutka | :08 :23 :38 :53 | 7 | 51 | 7 | 3 / 8 (14:10–16:10) |
|  |  | Sídliště Košutka → Bory | :06 :21 :36 :51 | 5 | 45 |  | 8 / 8 (14:10–16:10) |
| 30 Borská pole | 15 | Borská pole → Sídliště Košutka | :08 :23 :38 :53 | 7 | 54 | 8 | 7 / 8 (14:10–16:10) |
|  |  | Sídliště Košutka → Borská pole | :10 :25 :40 :55 | 9 | 55 |  | 5 / 8 (14:10–16:10) |
| 31 | 60 | Slovany → Hradiště | :30 | 29 | 6 | 1 | 2 / 2 (15:00–17:00) |
|  |  | Hradiště → Slovany | :38 | 37 | 6 |  | 2 / 2 (15:00–17:00) |
| 32 | 60 | Bory → NC Černice | :00 :40 | 39, 59 | 18 | 2 | 3 / 4 (15:00–17:00) |
|  |  | NC Černice → Bory | :02 :22 | 1, 21 | 18 |  | 5 / 4 (15:00–17:00) |
| 32 Škoda VIII. brána | 60 | Škoda VIII. brána → NC Černice | :13 | 12 | 25 | 1 | 4 / 3 (13:30–16:30) |
|  |  | NC Černice → Škoda VIII. brána | :42 | 41 | 23 |  | 3 / 3 (13:30–16:30) |
| 33 + 40 | 15 | Hlavní nádraží → Sídliště Košutka | :11 :26 :41 :56 | 10 | 25 | 4 | 8 / 8 (14:40–16:40) |
|  |  | Sídliště Košutka → Hlavní nádraží | :10 :25 :40 :55 | 9 | 22 |  | 6 / 8 (14:40–16:40) |
| 40 + 33 | 15 | Hlavní nádraží → Sídliště Košutka | :04 :19 :34 :49 | 3 | 22 | 4 | 8 / 8 (14:40–16:40) |
|  |  | Sídliště Košutka → Hlavní nádraží | :02 :17 :32 :47 | 1 | 25 |  | 10 / 8 (14:40–16:40) |
| 34 | 15 | Orlík → Okounová | :10 :25 :40 :55 | 9 | 6 | 1 | 7 / 8 (14:10–16:10) |
|  |  | Okounová → Orlík | :03 :18 :33 :48 | 2 | 5 |  | 7 / 8 (14:10–16:10) |
| 35 | 30 | Dolní Vlkýš → Malesice | :25 :55 | 24 | 3 | 1 | 5 / 4 (15:00–17:00) |
|  |  | Malesice → Dolní Vlkýš | :04 :34 | 3 | 3 |  | 5 / 4 (15:00–17:00) |
| 36 | 30 | Bory → Sídliště Litice | :17 :47 | 16 | 11 | 1 | 4 / 4 (13:00–15:00) |
|  |  | Sídliště Litice → Bory | :00 :30 | 29 | 10 |  | 4 / 4 (13:00–15:00) |
| 38 | 20 | Doubravka → Červený Hrádek | :00 :20 :40 | 19 | 6 | 1 | 6 / 6 (13:50–15:50) |
|  |  | Červený Hrádek → Doubravka | :08 :28 :48 | 7 | 6 |  | 6 / 6 (13:50–15:50) |
| 39 | 30 | Bory → Bory | :26 :56 | 25 | 18 | 1 | 3 / 4 (15:00–17:00) |
| 41 | 20 | Vinice → CAN Husova | :07 :12 :17 :27 … | 6, 11, 16 | 15 | 6 | 17 / 18 (15:10–17:10) |
|  |  | CAN Husova → Vinice | :05 :10 :15 :25 … | 4, 9, 14 | 15 |  | 15 / 18 (15:10–17:10) |
| 41 Křimice | 20 | Vinice → Křimice | :02 :22 :42 | 1 | 25 | 3 | 5 / 6 (15:10–17:10) |
|  |  | Křimice → Vinice | :10 :30 :50 | 9 | 25 |  | 7 / 6 (15:10–17:10) |
| 42 | 20 | Bory → Lhota | :10 :30 :50 | 9 | 16 | 2 | 6 / 6 (14:50–16:50) |
|  |  | Lhota → Bory | :12 :32 :52 | 11 | 16 |  | 6 / 6 (14:50–16:50) |
| 43 | 60 | Zátiší → Zadní Skvrňany | :15 | 14 | 11 | 1 | 3 / 3 (12:00–15:00) |
|  |  | Zadní Skvrňany → Zátiší | :40 | 39 | 11 |  | 3 / 3 (12:00–15:00) |
| 51 | 60 | Slovany → Starý Plzenec, Vilová čtvrť | :45 | 44 | 27 | 1 | 1 / 2 (15:00–17:00) |
|  |  | Starý Plzenec, Vilová čtvrť → Slovany | :14 | 13 | 19 |  | 2 / 2 (15:00–17:00) |
| 56 | 480 | Vinice → Město Touškov, centrum | 17:18 19:20 12:48 14:03 | 17, 139, 227, 302 | 35 | 1 | 4 / 4 (12:00–20:00) |
|  |  | Město Touškov, centrum → Vinice | 17:59 12:06 13:25 14:43 | 58, 185, 264, 342 | 36 |  | 3 / 4 (12:00–20:00) |
| 58 | 480 | Okounová → Nádraží Bílá Hora | 12:05 13:05 14:05 | 184, 244, 304 | 23 | 1 | 3 / 3 (12:00–14:30) |
|  |  | Nádraží Bílá Hora → Okounová | 12:33 13:33 14:33 | 212, 272, 332 | 23 |  | 2 / 2 (12:00–14:30) |
| NC Karlovarská | 120 | NC Karlovarská → NC Karlovarská | 14:00 | 59 | 53 | 1 | 3 / 3 (12:00–18:00) |
|  |  | NC Karlovarská → Okounová | 15:00 | 119 | 23 |  | 3 / 3 (12:00–18:00) |
|  |  | Okounová → NC Karlovarská | 15:25 | 24 | 14 |  | 3 / 3 (12:00–18:00) |

Trips that start or end short of a row’s end are in the next table, not in this one. The pattern of the busiest hours runs all day in the game, so most lines run more often than really outside them.

## Each public line on its busiest pair of stops, 12:00–20:00, 13:00–19:00 and 15:00–17:00

| Line | Between | 12–20 real / typed | 13–19 real / typed | 15–17 real / typed |
|---|---|---|---|---|
| 1 | Bolevec → Okounová | 80 / 96 | 64 / 72 | 23 / 24 |
|  | Vřesová → Olšová | 79 / 96 | 64 / 72 | 23 / 24 |
| 2 | Skvrňany → Terezie Brzkové | 78 / 96 | 63 / 72 | 23 / 24 |
|  | Hlavní nádraží → Anglické nábřeží | 78 / 96 | 63 / 72 | 22 / 24 |
| 4 | Košutka → Plzeňka | 132 / 160 | 106 / 120 | 38 / 40 |
|  | Zoologická zahrada → Boženy Němcové | 131 / 160 | 106 / 120 | 38 / 40 |
| 10 | Zimní stadion → U Radbuzy | 33 / 40 | 29 / 30 | 10 / 10 |
|  | U Plynárny → Samaritská | 30 / 40 | 26 / 30 | 10 / 10 |
| 11 | Tylova → CAN Husova | 31 / 32 | 25 / 24 | 8 / 8 |
|  | Hlavní nádraží → Pařížská | 32 / 32 | 25 / 24 | 8 / 8 |
| 12 | Stadion Lokomotivy → Petrohrad | 70 / 98 | 59 / 74 | 20 / 25 |
|  | U Duhy → Petrohrad | 70 / 98 | 58 / 74 | 21 / 24 |
| 13 | Slovany → Vodárna | 38 / 40 | 30 / 30 | 10 / 10 |
|  | Gambrinus → Stavební stroje | 38 / 40 | 30 / 30 | 10 / 10 |
| 14 | U Radbuzy → Zimní stadion | 12 / 16 | 9 / 12 | 2 / 4 |
|  | Tyršův most → Révová | 11 / 16 | 9 / 12 | 3 / 4 |
| 15 | Hlavní nádraží → Pařížská | 58 / 60 | 47 / 45 | 15 / 15 |
|  | U Nové Hospody → U Panasoniku | 55 / 60 | 46 / 45 | 15 / 15 |
| 16 | Stavební stroje → Gambrinus | 79 / 96 | 63 / 72 | 22 / 24 |
|  | Poliklinika Doubravka → Habrmannovo náměstí | 77 / 96 | 61 / 72 | 22 / 24 |
| 17 | Mrakodrap → U Práce | 6 / 4 | 6 / 4 | 1 / 1 |
|  | Karlov → Ke Karlovu | 6 / 4 | 6 / 4 | 1 / 1 |
| 18 | Cínová → Techmania | 8 / 8 | 8 / 6 | 2 / 2 |
|  | CAN Husova → CAN Tylova | 8 / 8 | 8 / 6 | 2 / 2 |
| 22 | Světovar → Vozovna Slovany | 22 / 33 | 20 / 25 | 8 / 8 |
|  | Slovany → Vozovna Slovany | 22 / 33 | 19 / 25 | 8 / 8 |
| 49 | U Práce → Mrakodrap | 14 / 16 | 12 / 12 | 4 / 4 |
|  | Hlavní nádraží → Pařížská | 14 / 16 | 12 / 12 | 4 / 4 |
| 20 | Mrakodrap → U Práce | 26 / 32 | 22 / 24 | 8 / 8 |
|  | Bílá Hora → U Kondrů | 26 / 32 | 22 / 24 | 8 / 8 |
| 21 | Litice → Náves Litice | 24 / 32 | 20 / 24 | 7 / 8 |
|  | Bory → Borský park | 23 / 32 | 19 / 24 | 7 / 8 |
| 23 | Nad Úhlavou → Podhájí | 1 / 2 | 1 / 2 | 0 / 1 |
| 24 | Zadní Skvrňany → Lábkova | 13 / 16 | 11 / 12 | 4 / 4 |
|  | Bory → U Darebáka | 11 / 16 | 9 / 12 | 3 / 4 |
| 25 | K Nemocnici → Nemocnice Lochotín | 18 / 32 | 16 / 24 | 7 / 8 |
|  | Obchodní rondel → Obchodní | 12 / 16 | 10 / 12 | 4 / 4 |
| 26 | Bory → U Darebáka | 18 / 24 | 14 / 18 | 5 / 6 |
|  | U Prodejny → Nádraží Valcha | 18 / 24 | 14 / 18 | 5 / 6 |
| 27 | Sady Pětatřicátníků → Rondel | 13 / 16 | 11 / 12 | 4 / 4 |
|  | Sídliště Košutka → NC Úněšovská | 13 / 16 | 11 / 12 | 4 / 4 |
| 28 | Na Rychtářce → Prazdroj | 26 / 32 | 22 / 24 | 8 / 8 |
|  | Bukovec → Rozcestí Újezd | 26 / 32 | 22 / 24 | 8 / 8 |
| 29 | Opavská → Poliklinika Doubravka | 20 / 32 | 18 / 24 | 8 / 8 |
|  | Doudlevce ETZ → Poliklinika Bory | 20 / 32 | 17 / 24 | 8 / 8 |
| 30 | Mlýnské nábřeží → Tyršův most | 54 / 64 | 46 / 48 | 16 / 16 |
|  | U Astry → U Pietasu | 52 / 64 | 44 / 48 | 15 / 16 |
| 31 | Slovany → U Školky | 6 / 8 | 6 / 6 | 2 / 2 |
|  | Hradiště → K Řečišti | 6 / 8 | 6 / 6 | 2 / 2 |
| 32 | Bory → Borský park | 17 / 24 | 15 / 18 | 6 / 6 |
|  | Radobyčice → V Zahradách | 16 / 24 | 14 / 18 | 6 / 6 |
| 33 | K Nemocnici → Nemocnice Lochotín | 69 / 64 | 53 / 48 | 17 / 16 |
|  | Nemocnice Lochotín → Lékařská fakulta | 36 / 32 | 28 / 24 | 9 / 8 |
| 40 | Goethova → Náměstí Republiky | 13 / 32 | 13 / 24 | 8 / 8 |
|  | Sídliště Košutka → Krašovská | 14 / 32 | 13 / 24 | 7 / 8 |
| 34 | Okounová → Bolevec | 11 / 32 | 11 / 24 | 5 / 8 |
|  | Orlík → Bolevec | 11 / 32 | 11 / 24 | 4 / 8 |
| 35 | Malesice → Dolní Vlkýš | 13 / 16 | 11 / 12 | 5 / 4 |
|  | Dolní Vlkýš → Malesice | 13 / 16 | 11 / 12 | 5 / 4 |
| 36 | Bory → Borský park | 6 / 16 | 4 / 12 | 0 / 4 |
|  | Sídliště Litice → Náves Litice | 6 / 16 | 4 / 12 | 0 / 4 |
| 38 | Doubravka → Ejpovická | 15 / 24 | 11 / 18 | 3 / 6 |
|  | Červený Hrádek → Na Rozcestí | 15 / 24 | 11 / 18 | 3 / 6 |
| 39 | Bory → Borský park | 11 / 16 | 9 / 12 | 3 / 4 |
| 41 | Vinice → Slupská | 63 / 96 | 54 / 72 | 22 / 24 |
|  | Rondel → Zoologická zahrada | 65 / 96 | 54 / 72 | 20 / 24 |
| 42 | Bory → U Darebáka | 10 / 24 | 10 / 18 | 5 / 6 |
|  | Lhota → Náves Lhota | 10 / 24 | 10 / 18 | 5 / 6 |
| 43 | Zátiší → Hřbitov Zátiší | 3 / 8 | 2 / 6 | 0 / 2 |
|  | Zadní Skvrňany → Lábkova | 3 / 8 | 2 / 6 | 0 / 2 |
| 51 | Slovany → Vozovna Slovany | 8 / 8 | 6 / 6 | 2 / 2 |
|  | Starý Plzenec, Vilová čtvrť → Starý Plzenec, Nad tratí | 7 / 8 | 6 / 6 | 2 / 2 |
| 56 | Divadlo J. K. Tyla → CAN Husova | 4 / 4 | 3 / 3 | 0 / 0 |
|  | Město Touškov, centrum → Kozolupy, I | 3 / 4 | 3 / 3 | 0 / 0 |
| 58 | Okounová → Bolevec | 3 / 3 | 2 / 2 | 0 / 0 |
|  | Zruč-Senec, V koutě → Zruč-Senec, U pomníku | 2 / 3 | 1 / 2 | 0 / 0 |
| NC Karlovarská | Okounová → Bolevecká náves | 8 / 8 | 6 / 6 | 2 / 2 |
|  | NC Karlovarská → Hodonínská | 8 / 8 | 6 / 6 | 2 / 2 |

## The passenger’s side: waits at every pair of stops

`scripts/08_waits.py`: the mean wait of somebody who comes at any minute (60 at most), all lines of the page together, real / typed.

| Hours | Pairs of stops | Mean wait, min | Departures | Pairs that wait 3 min or more longer |
|---|---|---|---|---|
| 15:00–17:00 | 663 | 9.3 / 7.3 | 10781 / 11673 | Hokejová hala → Zadní Skvrňany 28 → 60; U Práce → Náměstí Republiky 46 → 60; U Nové Hospody → Nová Hospoda rondel 13 → 17; Malvíny → U Panasoniku 11 → 14 |
| 14:00–16:00 | 671 | 8.7 / 7.9 | 11463 / 11798 | Nad Úhlavou → Podhájí 41 → 60; Podhájí → Kruhová 40 → 60; Hodonínská → Ke Kovářce 33 → 60; Bory → Goldscheiderova 23 → 30; Goldscheiderova → Bory 23 → 30; Ke Karlovu → Goldscheiderova 23 → 30; Škoda VIII. brána → Ke Karlovu 23 → 30; Goldscheiderova → Ke Karlovu 24 → 30; Ke Karlovu → Škoda VIII. brána 24 → 30; Koterov → Barvínková 7 → 11; NC Borská pole → Malvíny 9 → 13; Malvíny → U Panasoniku 11 → 14; Starý Plzenec, Vilová čtvrť → Starý Plzenec, Nad tratí 26 → 30 |
| 13:00–18:00 | 711 | 12.9 / 10.8 | 26230 / 29405 | Božkov → K Bukové 51 → 60; K Bukové → Letkov, V Podlesí 51 → 60; Třemošná, u pošty → Třemošná, Pod Luhovou 51 → 60; Třemošná, sídliště → Třemošná, u pošty 54 → 60; Zruč-Senec, V koutě → U Kondrů 50 → 60; Letkov, V Podlesí → K Bukové 49 → 60; K Bukové → Božkov 49 → 60; Nad Úhlavou → Podhájí 48 → 60; Podhájí → Kruhová 48 → 60; U Kondrů → Zruč-Senec, V koutě 55 → 60; Třemošná, Pod Luhovou → Třemošná, u pošty 54 → 60; Hokejová hala → Zadní Skvrňany 38 → 60; Hodonínská → Ke Kovářce 41 → 60; U Luny → Bory 49 → 60; Mrakodrap → Goethova 50 → 60; Třemošná, Pod Luhovou → Zruč-Senec, rozcestí 51 → 60; Náves Litice → U Prodejny 51 → 60; Třemošná, ves → Třemošná, sídliště 53 → 60; U Nové Hospody → Nová Hospoda rondel 13 → 17 |

The pairs that wait longer, with the reason: Hokejová hala → Zadní Skvrňany and Hodonínská → Ke Kovářce are the straight 24 and the 25 by Radčice (24 always by Radčice, 25 always straight here); U Práce → Náměstí Republiky and Mrakodrap → Goethova are depot runs; Nová Hospoda ↔ U Nové Hospody has 15 every 40 minutes and the four 17s for 2.6 uneven real trips an hour;
Goldscheiderova and Škoda VIII. brána have three real 32s from 14:00 to 16:00 and one an hour later; Koterov → Barvínková is only the straight way (every second 22 goes by U Přivaděče); Malvíny has five uneven 22s in two hours against every 30; Letkov, Zruč-Senec, Podhájí and Třemošná: single trips at their real times, so the measure (60 at most) says nothing.

## One line for two ends, or two lines

PMDP's feed has no vehicle duties and no run-on marks, so a join is a *switching* one. Decided by the turns of the timetable, by the number of duties logged on 18 Sep 2026 (seznam-autobusu.cz, `../plzen-trolleybus/data/derived/vypravenost_2026-09-18.json`, `../plzen/…`) and by the vehicles each form needs; a tie goes apart unless the timetable itself shows that the vehicles change ends.

| Line | Evidence | One line | Apart | Decision |
|---|---|---|---|---|
| 4 Univerzita / Bory at Košutka | A tram leaves every 3 minutes, 3 to 5 after another came in from either end; first in, first out gives 31 + 28 changes of end against 12 + 11 stays (14:00–19:00). Map, 22 Dec 23:31: tram 336 from Univerzita → 23:37 to Bory. | 19 | 10 + 10 with 3 minutes to turn (9 + 9 with 2) | One line, Košutka twice |
| 10 Čechurov / Černice at Tylova | From 14:08 to 17:08 one leaves in the very minute one comes in: the real trolleybuses go straight on (6 duties logged, 7 needed with a wait). Čechurov lies on the road to Černice. | 5 with four rows every 24; Černice then has 5 in two hours for really 6 | 5 with every one to Černice, two rows every 12 | Every one to Černice (coordinator, review): never thinner, two rows |
| 11 Křimice / Malesice at Ústřední hřbitov | 6 minutes at Ústřední hřbitov, always on to the other end. | 5 | 3 + 3 | One line |
| 22 Malvíny / Škoda VIII. brána at Koterov | First in, first out (5–6 minutes): 6 + 6 changes, 3 stays from 13:00 to 19:00. | 5 | 3 + 3 | One line |
| 28 Bukovec / Papírna Bukovec at CAN Husova | 7 minutes, 9 + 9 changes, 2 stays. | 5 | 3 + 3 | One line |
| 15 Borská pole / Nová Hospoda at Lobzy | They mix (5 of 6 go to Borská pole), they do not alternate; one line would need a row for every departure of the hour (12 rows) and save one trolleybus. | 8 | 7 + 2 | Two lines |
| 13, 14 | One pair of ends in the peak. | – | – | – |
| 30 Bory / Borská pole at Sídliště Košutka | Two rows every 15 minutes to each end need no more buses than the four rows of 15:30–17:30. | – | 7 + 8 | Two lines |
| 41 CAN Husova / Křimice at Vinice | Buses wait 12–20 minutes at Vinice, two or three at a time, so the timetable does not show who goes where; three of four go to CAN Husova. | – | 6 + 3 | Two lines |
| 26 Lhota / Nová Ves, and 42, at Bory | A bus comes in and leaves every 10 minutes. 42 had no duty of its own on 18 Sep, 26 had five, just what both lines need together: probably one pool. | 5 (eight rows) | 2 + 1 + 2 | Three plain lines; one sentence on 26 |
| 33 + 40 at both ends | No duty of 40 has been logged since 1 Sep 2026; 33 has ten, what both need, so the buses change between the numbers. Which way a bus goes on is open: at Hlavní nádraží first in, first out changes the number every time (7–9 minutes), at Sídliště Košutka it does not (11 and 14 minutes), but 4 and 6 minutes would be enough to change there too. | 4 + 4 (out as one, back as the other) at the real minutes | 5 + 4 at the real minutes; 4 + 4 only with 33 leaving Sídliště Košutka 3 minutes off (:14 for :02 / :17) all afternoon | Two pairs of two rows: they save a bus at the real minutes |
| 24 straight / by Radčice, 25 straight / by Radčice at Bory and Bolevec | One way both kinds alternate. | 3 (four rows) | 3 + 3 for 24 and 25 with one road each | One road each: 24 by Radčice, 25 straight |
| 32 Škoda VIII. brána / Bory at NC Černice | The hourly bus from Škoda VIII. brána closes its round in 60 minutes alone. | 3 | 2 + 1 | A tie, two plain lines |
| 51 by Sedlec / straight | Really three and three. | 1 with a turn of one minute | – | All by Sedlec, two rows |
| 34 with 58 at Okounová, 21 + 36 + 26 + 39 at Bory | Shared terminus, nothing in the timetable ties them. | – | – | Apart |

`scripts/07_turns.py [date] --from 13:00 --to 18:00 [--line 33,40] [--types]` reads the turns from the map log (trip ids looked up in the whole feed, so the holiday days work too).

## Hand decisions, line by line

- **Windows.** The rule's window for every line, with these by hand: 15 Nová Hospoda 13:30–18:00 and 32 Škoda VIII. brána 13:30–16:30 (branches with one or two trips an hour); 33 + 40 together (33 alone is densest from 13:00 to 15:00, when 40 does not run yet: 13 buses from Nemocnice Lochotín to the centre for 8 typed, under To check); 17 its afternoon trips; 18 14:00–18:00
  (the two pairs of 13:22 / 13:30 and 14:08 / 14:18 are the shift change, then it is hourly); 31 15:00–17:00 (hourly; 14:45 and 15:30 fall into one window by chance); 56, 58, 23, 12 Letkov and 22 Jasmínová the hours of their trips.
- **Every 5 and every 6 minutes.** 12 (23 and 21 real departures in two hours), 16 (22 and 21) and 41 (22 and 22) have a real headway of 5.5 minutes. Every 5 gives 24, every 6 gives 20: the nearest interval that is not thinner is 5. Under To check with the other form (11, 11 and 7 vehicles instead of 13, 13 and 9).
- **1, 2**: 1 at its exact peak minutes. 2 from Skvrňany at :02 (mod 5), its real minute from 15:22 to 16:22; it is at Hlavní nádraží at :04, 3 minutes after 1 and 2 before the next. From Světovar at :03, its real minute from 14:43 to 15:43. Turns 3 minutes at both ends. Towards the centre 2 is at Hlavní nádraží 1 minute after 1, as really from 14:52 to 15:52 (before that in the same minute, from 15:58 on 2 to 3 minutes after it); towards Světovar 3 minutes after it, really 2 until 15:33, then 3.
- **10 and 13** share the road U Radbuzy – Černice: 13 every 12 minutes at its real minutes, 10 between them. Tylova real :08 (mod 12), every real departure from 14:08 to 17:08 exactly; Černice :06, 2 minutes before the real :08, so that there are 2 minutes at Tylova. 23 + 11 + 24 + 2 = 60, 5 trolleybuses. The wait is 2.4 to 2.8 minutes from Slovany to Čechurov (really 2.4 to 2.5) and 2.5 to 2.7 from there to Černice (really 3.7). From 15:00 to 17:00 Černice has 20 of both lines for really 16.
- **Turns of 0 or 1 minute in the timetable** (Areál FN, Bílá Hora, Litice, Sídliště Litice, Pařížská, Tylova, Bolevec for 25, Hradiště, Okounová on NC Karlovarská): the vehicle goes straight on, usually through a loop. Typed 1 or 2 minutes later than really (at Tylova the trolleybus comes in 2 minutes earlier), so that it can keep its time; that costs no vehicle. Evidence for the short turns: duties logged on 18 Sep (49 two, 20 three, 21 two, 14 two), fewer than a wait at both ends would need.
- **12 Letkov, 22 Jasmínová, 23, 56, 58**: every 480, two rows each, one vehicle each, because stops of theirs have no other line of the page (Letkov, V Podlesí; K Bukové also has the regional 336, on the Plzeň-sever page; Jasmínová; Chválenická, and with 32 Podhájí, Kruhová and Nad Úhlavou; Vochov to Město Touškov; Třemošná, Pod Luhovou to U Kondrů). 12 Letkov: 13:40 for the real 13:47 and 14:18 for 14:15, so one trolleybus does both rounds.
  56: 12:48 and 13:25 for 12:50 and 13:35, so one bus does all four rounds. 58: exact; the third way back has no real bus.
- **15**: Borská pole every 10 (11 real trips each way from 14:00 to 16:00, 12 typed), Nová Hospoda every 40, in the gaps: 9 each way from 13:00 to 19:00, really 9 from Lobzy or Hlavní nádraží and 8 back. From Lobzy that is about one an hour more than really (15:00–17:00: 15 for 13), from Hlavní nádraží to Borská pole and back one an hour fewer from 14:00 to 16:00 (15 for 17 each way). The short trips Hlavní nádraží – Borská pole (six out, five back from 13:00 to 19:00) are no branch: from 15:00 to 17:59 there are two out and none back.
- **17**: shift trips, so exact, every 480: Doubravka 13:11, 13:39, 15:20 and 17:12, Nová Hospoda 14:06, 14:18, 16:10 and 18:07 (really only to Hlavní nádraží, then to the depot), 2 trolleybuses. Left out: from Nová Hospoda 13:30 and 14:11 (both ends need the same number; 16 and 15 leave Doubravka's road and Borská pole within 10 minutes) and the 12:57 from Hlavní nádraží. 15 and 16 have its stops. From Nová Hospoda 15 and 17 together leave 11 times from 13:00 to 18:00, really 13.
- **18**: rows at the hourly minutes, :30 and :05.
- **22**: at Koterov within 7 minutes of every real departure from 14:11 to 17:12, 13 typed for 13 real; in its densest two hours (14:10–16:10) 8 for 10, under To check. Of the 10, four go to Škoda VIII. brána (14:26, 15:05, 15:43 and 16:09); the table of rows counts only the 14:26 there, because it alone goes by U Přivaděče. Malvíny at :18 / :48 is up to 15 minutes from the real 15:06, 15:33, 16:08 and 16:35; at :05 / :35 the line would need 6 trolleybuses. The way by U Přivaděče (14:26, 15:26 and 16:26, the stop has no other afternoon service) is taken by every trip to Škoda VIII. brána.
- **24, 25**: from 13:00 to 19:00 Náves Radčice – Ke Kovářce has 24s and 25s: really 11 towards Bolevec and 9 back, typed 12 and 12. 24 starts at :17, 25 at :07, as from 15:07 to 15:47.
- **26 / 42**: Bory a bus every 10 minutes from 14:00 to 15:50, as typed. Lhota 42 at :12 for the real :14: 2 buses instead of 3.
- **30**: at Bory towards Košutka a bus every 7 to 8 minutes from 14:01 to 17:55, every second one by NC Úněšovská, exactly as typed (from Borská pole 8 for 12 from 14:10 to 16:10, under To check); only the starting point changes (from 13:29 to 15:16 Borská pole, later Bory for three of four). Four an hour from Borská pole is the mean of 13:00–19:00 (23 from it, 18 to it; typed 24 each way).
- **32**: at Bory and at NC Černice every 20 minutes, one an hour from and to Škoda VIII. brána. The way by Podhájí (eight trips a day, one after 13:00) is on 23.
- **33, 40**: every 15 as from 14:40 to 16:40, all four rows at the real minutes: 33 leaves Sídliště Košutka at :02, :17, :32 and :47 from 14:47 to 16:32. 25 + 4 + 22 + 9 = 60 and 22 + 6 + 25 + 7 = 60.
- **35**: every 30, a connection with 11 at Malesice (11 comes in at :28 and :58, 35 leaves at :34 and :04).
- **36**: ends at 14:58, so its hours are 13:00–15:00. In the gaps of 21. **38**: really every 15 until 14:43 (with turns of one minute), then every 30; 6 trips in two hours, so every 20. **39**: one round, every 30 as until 15:56.
- **440070 NC Karlovarská**: DOREZA's shopping bus, one bus, three rows every 120 minutes.

## Left out

- **19, 37, 48**: one or two trips a day, every stop on another line. **N1, N2, N3, N7**: night lines; Sladová and U Světovaru are stops of N2 only. **43** has no trip on 12 January and its licence ended on 31 Dec 2026, as that of **111** (445111, CAN – NC Studentská, not in PMDP's feed); **50, N4, N5, N6, N11, N12** run at weekends and on holidays.
- Named on the cards and not typed: trips to and from the depots (Karlov, Cínová, Zátiší, Vozovna Slovany), the short trips of 11, 12, 13, 14, 15, 20, 22, 24, 25, 26, 27, 28, 29, 30, 33, 34, 40, 41 and 51, three 17s, the 51s that go straight. Every trip of 12:00–20:00 between other ends than those typed is named with its minute or its hours.

## Trolleybuses without a wire

From the September reading of the overhead wire (OpenStreetMap, stops more than 60 m from a wire): 11 beyond CAN Husova, 12 beyond Božkov, 13 beyond U Staré Kovárny, 22 from Vodárna to Koterov (Jasmínová too), 49 beyond U Práce. 26 Tr 565–582, all 26 TrNU and all 27 TrNU have a battery: the numbers 565 to 626. Needed on these lines: 5 + 1 + 7 + 6 + 2 = 21 of 62.

## Stop names

The end of 56 is "Město Touškov, centrum" since 4 January 2027 (`registers/PLK/2026-12-22/works_2027.md`; the feed still has "Město Touškov"), as on the regional page. PMDP writes its stops without the town. Three names were mended in `authoring/set_config.py` ("Plzeň, Plzeňka", "Plzeň, Náměstí Generála Píky", "Plzeň, Náměstí Českých bratří"). Out of town the names equal those of the regional pages (Třemošná, Zruč-Senec, Starý Plzenec, Vochov, Kozolupy). "Plzeň, Orlík" and "Třemošná, Orlík" are two stops, 750 m apart. "CAN Husova", "CAN Tylova", "NC Černice" and "Areál FN" are the names on PMDP's signs; "Nová Ves [PJ]" is the village by Lhota.

## Works and changes of January 2027

From `registers/PLK/2026-12-22/works_2027.md`, part 2: the feed holds the changes of 4 January (line 48 on school days, tram 4 from Košutka 14:07, 14:10 and 14:13). Letkov, Plzeňská street: closed to about 30 June 2027, 12 typed as it runs (the feed has no other road for it). Slovanská alej: only stop posts move (22, 29, 30, 51 at Slovany towards Světovar). No tram closure is published for January.

## Not settled

- The turns 33 / 40 and 26 / 42 and at Vinice (41): when this was written the map log held only the night from 22 to 23 Dec. After the afternoon of 23 Dec: `python3 -I -X utf8 scripts/07_turns.py 2026-12-23 --from 13:00 --to 18:00 --line 33,40` (and 26,42; 41; 4; 10).
- The duties of 18 Sep 2026 belong to the September timetable; as far as the September sheet shows them, the minutes of 10, 11, 28, 33, 40 and 49 around 16:00 are the same; the others were not compared.

## Checks

- Step 4 (every slot of the model window against the real trips between the same ends within 3 minutes): 102 rows, 55 pass, 47 do not. Slots with no real trip within 3 minutes:
  - 4: Košutka → Univerzita MORE; Košutka → Bory FEWER.
  - 10: Tylova → Černice EMPTY 15:32 15:56 16:20 16:56; Černice → Tylova EMPTY 15:18 15:42 16:18 16:42.
  - 12: Nová Hospoda → Božkov MORE 14:15; Božkov → Nová Hospoda MORE 15:22.
  - 12 Letkov: Letkov, V Podlesí → Nová Hospoda EMPTY 13:40.
  - 14: Pařížská → Sídliště Bory EMPTY 13:58 15:28; Sídliště Bory → Pařížská EMPTY 13:36.
  - 15: Lobzy → Borská pole EMPTY 14:22 15:42 15:52; Borská pole → Lobzy EMPTY 14:07 14:17 14:27 14:37 15:47.
  - 15 Nová Hospoda: Lobzy → Nová Hospoda EMPTY 13:47 14:27 15:07 16:27 17:07; Nová Hospoda → Lobzy EMPTY 13:50 14:30 15:10 15:50 16:30 17:10 17:50.
  - 16: Doubravka → Sídliště Bory MORE; Sídliště Bory → Doubravka MORE.
  - 17: Nová Hospoda → Doubravka EMPTY 18:07.
  - 18: CAN Husova → Borská pole EMPTY 17:30.
  - 22: Koterov → Malvíny EMPTY 15:11 15:41; Malvíny → Koterov EMPTY 14:18 15:18; Koterov → Škoda VIII. brána EMPTY 14:56 15:26 15:56; Škoda VIII. brána → Koterov EMPTY 15:09 15:39 16:09.
  - 23: Bory → Slovany EMPTY 15:20.
  - 24: Bory → Bolevec EMPTY 14:17 14:47; Bolevec → Bory EMPTY 13:29 13:59 14:29 14:59.
  - 25: Bory → Bolevec EMPTY 14:37; Bolevec → Bory EMPTY 14:47 15:17.
  - 26: Bory → Lhota EMPTY 16:20 16:40; Lhota → Bory EMPTY 16:44.
  - 30: Bory → Sídliště Košutka EMPTY 14:23 14:38 14:53 15:08 15:23.
  - 30 Borská pole: Borská pole → Sídliště Košutka EMPTY 15:23 15:53; Sídliště Košutka → Borská pole EMPTY 14:40 15:10 15:40.
  - 32: Bory → NC Černice EMPTY 15:00.
  - 32 Škoda VIII. brána: NC Černice → Škoda VIII. brána EMPTY 13:42.
  - 33 + 40: Sídliště Košutka → Hlavní nádraží EMPTY 14:40 14:55.
  - 40 + 33: Sídliště Košutka → Hlavní nádraží FEWER.
  - 36: Bory → Sídliště Litice EMPTY 13:17 13:47; Sídliště Litice → Bory EMPTY 13:00 13:30 14:00.
  - 38: Doubravka → Červený Hrádek EMPTY 14:00 14:40 15:20 15:40; Červený Hrádek → Doubravka EMPTY 14:08 14:48 15:28 15:48.
  - 39: Bory → Bory EMPTY 16:26.
  - 41: CAN Husova → Vinice EMPTY 15:15 15:25 15:55 16:10 16:25.
  - 41 Křimice: Vinice → Křimice EMPTY 15:42 16:22 16:42; Křimice → Vinice EMPTY 15:10 15:50 16:10 16:50.
  - 42: Bory → Lhota EMPTY 16:10 16:30.
  - 51: Slovany → Vilová čtvrť EMPTY 15:45; Starý Plzenec, Vilová čtvrť → Slovany EMPTY 16:14.
  - 56: Město Touškov, centrum → Vinice EMPTY 12:06 13:25.
- `branch_check`: no row is read at a midpoint. `path_check`: total 0. `passing_check`: 20 lines EACH WAY and 4 ONE WAY (41, 33, 21, 30, 4, 22, 25, 38, 15, 16, 13, 12, 10, 1, 24, 26, 40, 14, 18, 29, 32, 42, 28, 51): trips outside the hours of the pattern, and the trips named on the cards.
- Coverage: 304 stops served 13:00–19:00, all on a line here.
- Stops of the lines not modelled that no line here has: N2: Sladová, U Světovaru.
- Turns: the shortest is 2 minutes (10 Tylova, 12 Božkov, 12 Letkov Nová Hospoda, 14 Pařížská, 20 Bílá Hora, 21 Litice, 22 Koterov (1), 24 Bolevec, 30 Bory, 31 Hradiště, 34 Okounová, 34 Orlík, 36 Sídliště Litice, 38 Červený Hrádek, 42 Bory, 49 Areál FN, 51 Starý Plzenec, Vilová čtvrť, 56 Město Touškov, centrum, 56 Vinice, NC Karlovarská Okounová (3)). Every interval divides 1440, at most 8 values a row, every typed value = (real − 61) mod the interval: checked for every row. Longest stop list of one Simutrans line: (90, '22').
- Vehicles, running times and minutes written on the cards are those of the output, and every row has the stops and the running time of one real trip (checked by this script).

# Step 4 audit, ODIS regional sheets

Timed legs: 164; ok 133, EMPTY 8, MORE 0, FEWER 23; failing legs FIXABLE 31, IRREGULAR 0. (-) = window slot without a real departure within 3 min.

## pardubicko: 164 timed legs, 133 ok, 8 EMPTY, 0 MORE, 23 FEWER (0 auto, 164 hand); failing: 31 FIXABLE, 0 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 600 | 600 | 60 | Hradec Králové, Terminál HD → Hlavní nádraží | FEWER | hand | 14:40 15:40 | 14:10 14:42 15:10 15:40 | FIXABLE: every 30 :10 (11 exact over the day) |
| 601 | 601 | 60 | Pardubice, Hlavní nádraží → Terminál HD | EMPTY | hand | 15:35 16:35(-) | 15:35 16:40 | FIXABLE: every 180 0:35 1:40 (3 exact over the day) |
| 601 | 601 | 60 | Hradec Králové, Terminál HD → Hlavní nádraží | EMPTY | hand | 15:45 16:45(-) | 15:45 16:35 | FIXABLE: every 180 0:45 1:35 (4 exact over the day) |
| 700 | 700 | 30 | Chrudim, autobusová stanice → Hlavní nádraží | EMPTY | hand | 16:35(-) 17:05 17:35 18:05 | 16:40 17:05 17:35 18:05 | FIXABLE: every 120 0:05 0:40 1:05 1:35 (15 exact over the day) |
| 603 | 603 + 680 | 480 | Pardubice, Hlavní nádraží → hostinec | FEWER | hand | 18:22 | 13:47 14:50 15:20 16:18 18:22 | FIXABLE: every 360 0:22 1:47 2:50 3:20 4:18 (6 exact over the day) |
| 603 | 603 + 680 | 480 | Býšť, hostinec → pošta | FEWER | hand | 18:55 | 14:12 15:04 15:58 17:14 18:55 | FIXABLE: every 480 1:14 2:55 6:12 7:04 7:58 (5 exact over the day) |
| 603 | 603 + 680 Býšť | 480 | Pardubice, Hlavní nádraží → škola | FEWER | hand | 12:22 | 12:22 13:47 15:20 | FIXABLE: every 180 0:20 0:22 (3 exact over the day) |
| 603 | 603 + 680 Býšť | 480 | Býšť, škola → pošta | FEWER | hand | 13:12 | 13:12 14:11 15:03 15:53 | FIXABLE: every 240 1:12 2:11 3:03 3:53 (4 exact over the day) |
| 603 | 603 + 680 Býšť | 480 | Sezemice, Havlíčkova → zámostí | FEWER | hand | 14:40 | 12:51 14:40 15:36 | FIXABLE: every 480 4:51 6:40 7:36 (3 exact over the day) |
| 610 | 610 + 613 + 611 | 480 | Pardubice, Hlavní nádraží → autobusové nádraží | FEWER | hand | 12:32 | 12:32 13:02 13:32 | FIXABLE: every 480 4:32 5:02 5:32 (3 exact over the day) |
| 610 | 610 + 613 + 611 | 480 | Holice, autobusové nádraží → točna | FEWER | hand | 13:15 | 13:15 14:18 15:22 16:20 | FIXABLE: every 480 0:20 5:15 6:18 7:22 (4 exact over the day) |
| 610 | 610 + 613 + 611 | 480 | Poběžovice u Holic, točna → autobusové nádraží | FEWER | hand | 13:30 | 13:30 14:35 15:33 16:35 | FIXABLE: every 480 0:35 5:30 6:35 7:33 (4 exact over the day) |
| 610 | 610 + 613 + 611 | 480 | Holice, autobusové nádraží → Hlavní nádraží | FEWER | hand | 13:47 | 12:47 13:47 14:17 14:47 | FIXABLE: every 480 4:47 5:47 6:17 6:47 (5 exact over the day) |
| 610 | 610 + 613 + 611 | 480 | Pardubice, Hlavní nádraží → autobusové nádraží | FEWER | hand | 14:32 | 14:32 15:02 15:32 16:32 | FIXABLE: every 288 0:08 0:38 1:08 2:08 (4 exact over the day) |
| 610 | 610 + 613 + 611 | 480 | Holice, autobusové nádraží → Hlavní nádraží | FEWER | hand | 16:20 | 15:49 16:20 16:50 | FIXABLE: every 480 0:20 0:50 7:49 (3 exact over the day) |
| 610 | 610 + 615 | 480 | Pardubice, Hlavní nádraží → náměstí | FEWER | hand | 16:32 18:37 | 16:32 17:37 18:37 19:40 | FIXABLE: every 480 0:32 1:37 2:37 3:40 (4 exact over the day) |
| 650 | 650 | 60 | Holice, autobusové nádraží → Terminál HD | EMPTY | hand | 15:45 16:45(-) | 15:45 | FIXABLE: every 180 0:45 (2 exact over the day) |
| 650 | 650 | 60 | Hradec Králové, Terminál HD → autobusové nádraží | EMPTY | hand | 16:25 17:25(-) | 15:35 16:25 | FIXABLE: every 120 0:25 1:35 (5 exact over the day) |
| 602 | 602 + 635 | 480 | Pardubice, Hlavní nádraží → železniční stanice Dobřenice | FEWER | hand | 15:16 | 11:45 13:40 15:16 17:10 | FIXABLE: every 480 1:10 3:45 5:40 7:16 (4 exact over the day) |
| 620 | 620 | 60 | Přelouč, autobusové nádraží → Terminál HD | EMPTY | hand | 14:40 15:40(-) | 14:41 15:25 | FIXABLE: every 120 0:41 1:25 (2 exact over the day) |
| 620 | 620 | 60 | Hradec Králové, Terminál HD → autobusové nádraží | EMPTY | hand | 14:40 15:40(-) | 14:40 15:45 | FIXABLE: every 180 0:45 2:40 (3 exact over the day) |
| 623 | 623 | 480 | Přelouč, železniční stanice → u parkoviště | FEWER | hand | 16:25 | 14:30 16:25 18:25 | FIXABLE: every 480 0:25 2:25 6:30 (3 exact over the day) |
| 627 | 627 + 605 + 604 | 480 | Přelouč, autobusové nádraží → náměstí | FEWER | hand | 13:35 | 12:28 13:35 14:26 16:01 17:30 | FIXABLE: every 480 0:01 1:30 4:28 5:35 6:26 (5 exact over the day) |
| 627 | 627 + 605 + 604 | 480 | Choltice, náměstí → Svojšice | FEWER | hand | 13:51 | 12:20 13:51 15:13 16:17 17:46 | FIXABLE: every 480 0:17 1:46 4:20 5:51 7:13 (5 exact over the day) |
| 627 | 627 + 605 + 604 | 480 | Svojšice → náměstí | FEWER | hand | 14:00 | 13:00 14:00 14:40 16:43 | FIXABLE: every 480 0:43 5:00 6:00 6:40 (4 exact over the day) |
| 627 | 627 + 605 + 604 | 480 | Choltice, náměstí → autobusové nádraží | FEWER | hand | 14:07 | 13:16 14:07 15:31 17:16 | FIXABLE: every 360 1:16 2:07 3:31 5:16 (7 exact over the day) |
| 627 | 627 + 605 + 604 | 480 | Přelouč, autobusové nádraží → nádraží | FEWER | hand | 17:30 | 12:28 14:26 16:01 17:30 | FIXABLE: every 480 0:01 1:30 4:28 6:26 (4 exact over the day) |
| 627 | 627 + 605 + 604 | 480 | Heřmanův Městec, nádraží → Hlavní nádraží | FEWER | hand | 18:02 | 13:02 15:05 16:32 18:02 | FIXABLE: every 360 0:02 1:02 3:05 4:32 (6 exact over the day) |
| 628 | 628 | 180 | Rohovládova Bělá, BUS terminál → socha svatého Václava | FEWER | hand | 15:48 | 14:56 15:48 16:48 | FIXABLE: every 288 0:32 1:24 2:24 (3 exact over the day) |
| 628 | 628 | 180 | Sopřeč, socha svatého Václava → BUS terminál | FEWER | hand | 16:07 | 15:33 16:07 17:33 | FIXABLE: every 180 0:33 1:07 2:33 (4 exact over the day) |
| 655101 | MHD Přelouč | 60 | Přelouč, Lipiny → železniční stanice | EMPTY | hand | 16:25 17:25(-) | 16:25 | FIXABLE: every 180 1:25 (2 exact over the day) |

# Step 4 audit, ODIS regional sheets

Timed legs: 107; ok 68, EMPTY 37, MORE 0, FEWER 2; failing legs FIXABLE 34, IRREGULAR 5. (-) = window slot without a real departure within 3 min.

## pardubicko: 107 timed legs, 68 ok, 37 EMPTY, 0 MORE, 2 FEWER (0 auto, 107 hand); failing: 34 FIXABLE, 5 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 600 | 600 | 60 | Hradec Králové, Terminál HD → Hlavní nádraží | FEWER | hand | 14:40 15:40 | 14:10 14:42 15:10 15:40 | FIXABLE: every 30 :10 (11 exact over the day) |
| 601 | 601 | 60 | Pardubice, Hlavní nádraží → Terminál HD | EMPTY | hand | 15:35 16:35(-) | 15:35 16:40 | FIXABLE: every 180 0:35 1:40 (3 exact over the day) |
| 601 | 601 | 60 | Hradec Králové, Terminál HD → Hlavní nádraží | EMPTY | hand | 15:45 16:45(-) | 15:45 16:35 | FIXABLE: every 180 0:45 1:35 (4 exact over the day) |
| 602 | 602 | 120 | Pardubice, Hlavní nádraží → bytovky | EMPTY | hand | 15:20(-) | 13:40 15:16 | FIXABLE: every 96 0:52 (2 exact over the day) |
| 700 | 700 | 20 | Pardubice, Hlavní nádraží → autobusová stanice | EMPTY | hand | 13:50(-) 14:10(-) 14:30(-) 14:50(-) 15:10 15:30 | 13:45 14:00 14:45 15:10 15:30 | FIXABLE: every 90 0:10 0:30 1:15 (6 exact over the day) |
| 700 | 700 | 20 | Chrudim, autobusová stanice → Hlavní nádraží | EMPTY | hand | 13:40(-) 14:00 14:20(-) 14:40 15:00(-) 15:20(-) | 13:50 14:02 14:14 14:33 14:38 14:50 15:05 15:35 | FIXABLE: every 90 0:05 0:20 0:35 0:44 1:03 1:08 1:20 (19 exact over the day) |
| 610 | 610 | 60 | Pardubice, Hlavní nádraží → náměstí | EMPTY | hand | 15:32 16:32(-) | 15:32 | FIXABLE: every 180 0:32 (2 exact over the day) |
| 610 | 610 Holice | 120 | Pardubice, Hlavní nádraží → autobusové nádraží | EMPTY | hand | 17:02(-) | 16:32 17:07 | FIXABLE: every 120 0:32 1:07 (4 exact over the day) |
| 603 | 603 | 120 | Pardubice, Hlavní nádraží → Soběslavova | EMPTY | hand | 13:20(-) | 13:47 | FIXABLE: every 480 5:47 (1 exact over the day) |
| 603 | 603 | 120 | Vysoké Chvojno, Soběslavova → Hlavní nádraží | EMPTY | hand | 14:25(-) | 14:03 14:55 | FIXABLE: every 480 6:03 6:55 (2 exact over the day) |
| 603 | 603 Bělečko | 120 | Pardubice, Hlavní nádraží → Bělečko | EMPTY | hand | 14:20(-) | 14:50 | FIXABLE: every 480 6:50 (1 exact over the day) |
| 603 | 603 Bělečko | 120 | Býšť, Bělečko → Hlavní nádraží | EMPTY | hand | 13:27(-) |  | IRREGULAR |
| 650 | 650 | 120 | Dašice, náměstí → Terminál HD | EMPTY | hand | 17:28(-) | 16:15 | FIXABLE: every 480 0:15 (1 exact over the day) |
| 650 | 650 | 120 | Hradec Králové, Terminál HD → náměstí | EMPTY | hand | 16:21(-) | 16:25 | FIXABLE: every 120 0:25 (4 exact over the day) |
| 650 | 650 Bělečko | 120 | Holice, autobusové nádraží → Terminál HD | EMPTY | hand | 16:37(-) | 15:45 | FIXABLE: every 180 0:45 (2 exact over the day) |
| 650 | 650 Bělečko | 120 | Hradec Králové, Terminál HD → autobusové nádraží | EMPTY | hand | 15:44(-) | 15:35 | FIXABLE: every 480 7:35 (1 exact over the day) |
| 609 | 609 | 60 | Horní Jelení, náměstí → Hlavní nádraží | EMPTY | hand | 15:36(-) 16:36(-) | 15:54 16:32 | FIXABLE: every 120 0:32 1:54 (5 exact over the day) |
| 608 | 608 | 120 | Chrast, náměstí → Hlavní nádraží | EMPTY | hand | 15:50(-) |  | IRREGULAR |
| 608 | 608 | 120 | Pardubice, Hlavní nádraží → náměstí | EMPTY | hand | 17:10(-) |  | IRREGULAR |
| 611 | 611 | 480 | Holice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:45(-) 15:16 | 15:16 | FIXABLE: every 480 7:16 (1 exact over the day) |
| 612 | 612 | 480 | Horní Jelení, náměstí → autobusové nádraží | FEWER | hand | 15:00 | 14:15 15:00 16:03 | FIXABLE: every 360 2:15 3:00 4:03 (4 exact over the day) |
| 615 | 615 | 120 | Holice, autobusové nádraží → železniční stanice | EMPTY | hand | 16:45(-) | 16:15 | FIXABLE: every 90 1:15 (2 exact over the day) |
| 616 | 616 | 90 | Holice, autobusové nádraží → Trusnov | EMPTY | hand | 13:20(-) 14:50 | 14:50 | FIXABLE: every 480 6:50 (1 exact over the day) |
| 635 | 635 | 120 | Lázně Bohdaneč, autobusové nádraží → železniční stanice Dobřenice | EMPTY | hand | 16:40(-) |  | IRREGULAR |
| 635 | 635 | 120 | Syrovátka, železniční stanice Dobřenice → autobusové nádraží | EMPTY | hand | 16:02(-) | 15:57 | FIXABLE: every 480 7:57 (1 exact over the day) |
| 620 | 620 Lohenice | 120 | Přelouč, autobusové nádraží → Terminál HD | EMPTY | hand | 15:40(-) | 15:25 | FIXABLE: every 480 7:25 (1 exact over the day) |
| 620 | 620 Mělice | 480 | Přelouč, autobusové nádraží → Mělice | EMPTY | hand | 12:50(-) 14:14 | 14:14 | FIXABLE: every 480 6:14 (1 exact over the day) |
| 620 | 620 Mělice | 480 | Přelouč, Mělice → železniční stanice | EMPTY | hand | 12:58(-) 14:21 | 14:21 | FIXABLE: every 480 6:21 (1 exact over the day) |
| 628 | 628 | 80 | Přelouč, autobusové nádraží → BUS terminál | EMPTY | hand | 15:50(-) 17:10(-) | 17:24 | FIXABLE: every 480 1:24 (1 exact over the day) |
| 628 | 628 | 80 | Rohovládova Bělá, BUS terminál → autobusové nádraží | EMPTY | hand | 16:39(-) | 15:48 16:48 | FIXABLE: every 288 1:24 2:24 (2 exact over the day) |
| 605 | 605 | 120 | Sovolusky → Hlavní nádraží | EMPTY | hand | 15:47(-) | 14:03 | FIXABLE: every 480 6:03 (1 exact over the day) |
| 605 | 605 Heřmanův Městec | 120 | Heřmanův Městec, náměstí → Hlavní nádraží | EMPTY | hand | 14:40(-) | 14:30 | FIXABLE: every 480 6:30 (1 exact over the day) |
| 621 | 621 Bílé Vchynice | 120 | Přelouč, autobusové nádraží → točna | EMPTY | hand | 14:25(-) | 14:32 | FIXABLE: every 480 6:32 (2 exact over the day) |
| 621 | 621 Labské Chrčice | 120 | Labské Chrčice → autobusové nádraží | EMPTY | hand | 14:12(-) | 14:54 | FIXABLE: every 180 2:54 (2 exact over the day) |
| 622 | 622 | 90 | Přelouč, autobusové nádraží → železniční stanice | EMPTY | hand | 15:45 17:15(-) | 15:46 | FIXABLE: every 120 1:46 (1 exact over the day) |
| 622 | 622 | 90 | Chlumec nad Cidlinou, železniční stanice → autobusové nádraží | EMPTY | hand | 16:29(-) | 15:52 16:40 | FIXABLE: every 120 0:40 1:52 (4 exact over the day) |
| 623 | 623 | 120 | Přelouč, železniční stanice → křižovatka | EMPTY | hand | 14:25(-) |  | IRREGULAR |
| 625 | 625 | 120 | Přelouč, železniční stanice → železniční stanice | EMPTY | hand | 14:25(-) | 14:12 15:23 | FIXABLE: every 480 6:12 7:23 (2 exact over the day) |
| 655101 | MHD Přelouč | 60 | Přelouč, Lipiny → Štěpánov | EMPTY | hand | 16:25 17:25(-) | 16:25 | FIXABLE: every 180 1:25 (2 exact over the day) |

# Step 4 audit, ODIS regional sheets

Timed legs: 103; ok 58, EMPTY 38, MORE 0, FEWER 7; failing legs FIXABLE 34, IRREGULAR 11. (-) = window slot without a real departure within 3 min.

## jablonecko: 103 timed legs, 58 ok, 38 EMPTY, 0 MORE, 7 FEWER (0 auto, 103 hand); failing: 34 FIXABLE, 11 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 115 | 115 | 60 | Jablonec nad Nisou, autobusové nádraží → nádraží | EMPTY | hand | 16:00 17:00(-) | 15:30 16:01 16:31 | FIXABLE: every 120 0:01 0:31 1:30 (4 exact over the day) |
| 115 | 115 | 60 | Rychnov u Jablonce nad Nisou, nádraží → autobusové nádraží | EMPTY | hand | 15:43 16:43(-) | 15:45 16:15 17:15 | FIXABLE: every 120 0:15 1:15 1:45 (8 exact over the day) |
| 341 | 341 Voděrady | 120 | Turnov, Na Lukách → autobusové nádraží | EMPTY | hand | 13:33(-) | 14:03 | FIXABLE: every 480 6:03 (2 exact over the day) |
| 341 | 341 Frýdštejn | 480 | Turnov, Na Lukách → náves | FEWER | hand | 13:03 | 12:33 13:03 13:33 14:03 14:33 15:03 15:33 16:33 17:33 18:43 | FIXABLE: every 360 0:33 1:33 2:03 2:33 3:03 3:33 4:33 5:33 (13 exact over the day) |
| 341 | 341 Frýdštejn | 480 | Turnov, Na Lukách → autobusové nádraží | FEWER | hand | 14:03 | 12:33 13:33 14:03 14:33 15:33 16:33 17:33 18:43 | FIXABLE: every 480 0:33 1:33 2:43 4:33 5:33 6:03 6:33 7:33 (13 exact over the day) |
| 341 | 341 Frýdštejn | 480 | Jablonec nad Nisou, autobusové nádraží → Na Lukách | FEWER | hand | 15:06 | 12:36 13:36 14:36 15:06 15:36 16:36 17:36 18:48 | FIXABLE: every 480 0:36 1:36 2:48 4:36 5:36 6:36 7:06 7:36 (11 exact over the day) |
| 141 | 141 | 30 | Liberec, autobusové nádraží → autobusové nádraží | EMPTY | hand | 15:55(-) 16:25(-) 16:55(-) 17:25(-) | 15:50 16:20 16:50 17:20 | FIXABLE: every 160 0:20 0:50 1:20 2:30 (6 exact over the day) |
| 141 | 141 Jablonex | 60 | Liberec, Fügnerova → autobusové nádraží | EMPTY | hand | 16:20 17:20(-) | 15:50 16:20 | FIXABLE: every 180 0:50 1:20 (4 exact over the day) |
| 741 | 741 | 120 | Desná, odbočka → autobusové nádraží | EMPTY | hand | 15:04(-) | 14:04 | FIXABLE: every 480 6:04 (1 exact over the day) |
| 741 | 741 Rýnovice | 480 | Tanvald, centrum → autobusové nádraží | EMPTY | hand | 12:58(-) |  | IRREGULAR |
| 742 | 742 Harrachov | 240 | Jablonec nad Nisou, hlavní nádraží → autobusové nádraží | EMPTY | hand | 12:34(-) 16:34(-) | 12:22 | FIXABLE: every 480 4:22 (1 exact over the day) |
| 742 | 742 Horní Ves | 240 | Jablonec nad Nisou, hlavní nádraží → autobusové nádraží | EMPTY | hand | 14:34 18:34(-) | 12:22 14:34 15:34 16:34 | FIXABLE: every 480 0:34 4:22 6:34 7:34 (4 exact over the day) |
| 742 | 742 Horní Ves | 240 | Harrachov, autobusové nádraží → hlavní nádraží | EMPTY | hand | 12:10 16:10(-) | 12:10 16:15 | FIXABLE: every 480 0:15 4:10 (2 exact over the day) |
| 744 | 744 | 480 | Tanvald, centrum → Terminál u železniční stanice | EMPTY | hand | 14:15 16:30(-) 18:35 | 12:35 14:15 15:05 16:40 18:35 | FIXABLE: every 360 0:35 2:15 3:05 4:40 (5 exact over the day) |
| 744 | 744 | 480 | Tanvald, Terminál u železniční stanice → centrum | EMPTY | hand | 12:32 15:02 17:10(-) | 12:32 14:20 15:02 16:43 18:38 | FIXABLE: every 480 0:43 2:38 4:32 6:20 7:02 (5 exact over the day) |
| 744 | 744 Josefův Důl | 480 | Tanvald, centrum → železniční stanice | EMPTY | hand | 17:30(-) 19:30(-) |  | IRREGULAR |
| 744 | 744 Josefův Důl | 480 | Josefův Důl, železniční stanice → centrum | EMPTY | hand | 17:56(-) 19:56(-) |  | IRREGULAR |
| 747 | 747 | 60 | Vysoké nad Jizerou, náměstí → centrum | EMPTY | hand | 16:02(-) 17:02(-) |  | IRREGULAR |
| 748 | 748 | 60 | Tanvald, centrum → otočka | EMPTY | hand | 15:40(-) 16:40(-) | 15:45 | FIXABLE: every 480 7:45 (1 exact over the day) |
| 748 | 748 | 60 | Desná, otočka → centrum | EMPTY | hand | 16:05 17:05(-) | 16:07 | FIXABLE: every 480 0:07 (1 exact over the day) |
| 841 | 841 | 60 | Železný Brod, Terminál u železniční stanice → autobusové nádraží | EMPTY | hand | 16:05(-) 17:05 | 16:10 17:05 | FIXABLE: every 120 0:10 1:05 (9 exact over the day) |
| 842 | 842 | 60 | Železný Brod, Terminál u železniční stanice → autobusové nádraží | EMPTY | hand | 15:37(-) 16:37(-) | 15:32 16:32 | FIXABLE: every 60 :32 (3 exact over the day) |
| 851 | 851 | 80 | Jablonec nad Nisou, autobusové nádraží → Terminál u železniční stanice | EMPTY | hand | 13:50(-) 15:10(-) | 13:45 15:30 | FIXABLE: every 480 5:45 7:30 (2 exact over the day) |
| 851 | 851 | 80 | Železný Brod, Terminál u železniční stanice → autobusové nádraží | EMPTY | hand | 13:40(-) 15:00(-) | 15:28 | FIXABLE: every 480 7:28 (1 exact over the day) |
| 851 | 851 Na Hutích | 480 | Železný Brod, Terminál u železniční stanice → autobusové nádraží | EMPTY | hand | 13:10(-) |  | IRREGULAR |
| 851 | 851 Horská Kamenice | 120 | Železný Brod, Terminál u železniční stanice → Terminál u železniční stanice | EMPTY | hand | 13:50(-) |  | IRREGULAR |
| 852 | 852 | 60 | Zásada, škola → Terminál u železniční stanice | EMPTY | hand | 16:05(-) 17:05 | 16:10 17:05 | FIXABLE: every 120 0:10 1:05 (4 exact over the day) |
| 853 | 853 | 120 | Vlastiboř [JN] → Terminál u železniční stanice | EMPTY | hand | 17:11(-) |  | IRREGULAR |
| 853 | 853 | 120 | Vlastiboř [JN] → Terminál u železniční stanice | EMPTY | hand | 16:11(-) |  | IRREGULAR |
| 535101 | MHD Jablonec nad Nisou 101 | 60 | Janov nad Nisou, samoobsluha → nádraží | FEWER | hand | 16:20 17:20 | 15:50 16:20 16:50 17:20 | FIXABLE: every 30 :20 (33 exact over the day) |
| 535101 | MHD Jablonec nad Nisou 101 | 60 | Rychnov u Jablonce nad Nisou, nádraží → samoobsluha | FEWER | hand | 15:51 16:51 | 15:51 16:21 16:51 17:21 | FIXABLE: every 30 :21 (30 exact over the day) |
| 535126 | MHD Jablonec nad Nisou 126 | 90 | Janov nad Nisou, samoobsluha → kaplička | EMPTY | hand | 16:10(-) | 16:40 | FIXABLE: every 120 0:40 (2 exact over the day) |
| 535126 | MHD Jablonec nad Nisou 126 | 90 | Janov nad Nisou, Hrabětice, kaplička → samoobsluha | EMPTY | hand | 16:33(-) | 15:33 17:03 | FIXABLE: every 120 1:03 1:33 (4 exact over the day) |
| 535103 | MHD Jablonec nad Nisou 103 + 102 | 60 | Jablonec nad Nisou, Proseč nad Nisou, Horní Proseč → ELP | EMPTY | hand | 15:55(-) 16:55(-) |  | IRREGULAR |
| 535103 | MHD Jablonec nad Nisou 103 Jindřichov | 480 | Jablonec nad Nisou, Jablonecké Paseky, ELP → konečná | EMPTY | hand | 15:08(-) |  | IRREGULAR |
| 535103 | MHD Jablonec nad Nisou 103 Jindřichov | 480 | Lučany nad Nisou, Jindřichov, konečná → ELP | EMPTY | hand | 15:18(-) |  | IRREGULAR |
| 535104 | MHD Jablonec nad Nisou 104 | 60 | Jablonec nad Nisou, Rýnovice, průmyslová zóna → kostel | EMPTY | hand | 16:01(-) 17:01 | 17:01 | FIXABLE: every 180 2:01 (5 exact over the day) |
| 535104 | MHD Jablonec nad Nisou 104 | 60 | Jablonec nad Nisou, Lukášov, Koruna → škola | FEWER | hand | 16:29 17:29 | 15:32 15:59 16:29 17:29 | FIXABLE: every 120 0:29 1:29 1:32 1:59 (17 exact over the day) |
| 535104 | MHD Jablonec nad Nisou 104 | 60 | Lučany nad Nisou, škola → průmyslová zóna | FEWER | hand | 16:26 17:26 | 15:56 16:26 16:56 17:26 | FIXABLE: every 30 :26 (26 exact over the day) |
| 535105 | MHD Jablonec nad Nisou 105 | 30 | Jablonec nad Nisou, Kokonín, IMP → Horní Proseč | EMPTY | hand | 15:45 16:15 16:45 17:15(-) | 15:45 16:15 16:45 | FIXABLE: every 120 0:15 0:45 1:45 (9 exact over the day) |
| 535108 | MHD Jablonec nad Nisou 108 | 60 | Jablonec nad Nisou, Žižkův vrch → autobusové nádraží | EMPTY | hand | 16:04 17:04(-) | 15:34 16:04 16:34 | FIXABLE: every 90 0:04 1:04 (10 exact over the day) |
| 535108 | MHD Jablonec nad Nisou 108 | 60 | Jablonec nad Nisou, autobusové nádraží → Žižkův vrch | EMPTY | hand | 16:15 17:15(-) | 15:45 16:15 16:45 | FIXABLE: every 90 0:15 1:15 (9 exact over the day) |
| 535109 | MHD Jablonec nad Nisou 109 | 480 | Jablonec nad Nisou, Jablonecké Paseky, nádraží → průmyslová zóna | EMPTY | hand | 13:24(-) 14:26 | 14:26 | FIXABLE: every 480 6:26 (1 exact over the day) |
| 535112 | MHD Jablonec nad Nisou 112 | 60 | Jablonec nad Nisou, Rýnovice, průmyslová zóna → průmyslová zóna | EMPTY | hand | 13:13(-) 14:13 | 13:17 13:47 14:13 14:47 | FIXABLE: every 90 0:17 0:43 1:17 (5 exact over the day) |
| 535113 | MHD Jablonec nad Nisou 113 | 40 | Jablonec nad Nisou, autobusové nádraží → pošta | EMPTY | hand | 14:55(-) 15:35(-) 16:15 | 14:45 15:15 15:45 16:15 | FIXABLE: every 30 :15 (7 exact over the day) |

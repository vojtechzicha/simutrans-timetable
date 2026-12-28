# Step 4 audit, ODIS regional sheets

Timed legs: 98; ok 52, EMPTY 41, MORE 0, FEWER 5; failing legs FIXABLE 40, IRREGULAR 6. (-) = window slot without a real departure within 3 min.

## chebsko: 98 timed legs, 52 ok, 41 EMPTY, 0 MORE, 5 FEWER (0 auto, 98 hand); failing: 40 FIXABLE, 6 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 100 | 100 | 240 | Aš, sídliště → terminál | EMPTY | hand | 13:50 17:50(-) | 13:50 18:00 | FIXABLE: every 480 2:00 5:50 (2 exact over the day) |
| 100 | 100 | 240 | Karlovy Vary, terminál → sídliště | EMPTY | hand | 12:00 16:00(-) | 12:00 16:10 | FIXABLE: every 480 0:10 4:00 (2 exact over the day) |
| 101 | 101 | 480 | Cheb, autobusové nádraží → železniční stanice | EMPTY | hand | 12:55(-) 16:50 18:52(-) | 16:50 18:40 | FIXABLE: every 360 4:50 (2 exact over the day) |
| 101 | 101 | 480 | Hazlov, železniční stanice → autobusové nádraží | EMPTY | hand | 16:08 18:10 19:35(-) | 16:10 18:10 | FIXABLE: every 480 0:10 2:10 (3 exact over the day) |
| 101 | 101 Klest | 480 | Cheb, autobusové nádraží → železniční stanice | EMPTY | hand | 13:10 14:57(-) | 13:10 14:50 | FIXABLE: every 480 5:10 6:50 (2 exact over the day) |
| 101 | 101 Klest | 480 | Hazlov, železniční stanice → autobusové nádraží | EMPTY | hand | 14:10 17:10(-) | 14:10 | FIXABLE: every 480 6:10 (1 exact over the day) |
| 103 | 103 | 90 | Aš, Doubrava → autobusové nádraží | EMPTY | hand | 15:19(-) |  | IRREGULAR |
| 104 | 104 | 90 | Hranice, pod školou → autobusové nádraží | EMPTY | hand | 14:28(-) |  | IRREGULAR |
| 104 | 104 Trojmezí | 480 | Hranice, Trojmezí, restaurace → železniční stanice | EMPTY | hand | 14:05 17:00(-) 19:00(-) | 14:05 | FIXABLE: every 480 6:05 (1 exact over the day) |
| 105 | 105 | 90 | Aš, hřbitov točna → hřbitov točna | EMPTY | hand | 16:30(-) | 16:00 | FIXABLE: every 240 0:00 (2 exact over the day) |
| 106 | 106 železniční stanice | 60 | Cheb, autobusové nádraží → železniční stanice | EMPTY | hand | 15:35 16:35(-) | 15:35 16:30 | FIXABLE: every 120 0:30 1:35 (9 exact over the day) |
| 106 | 106 železniční stanice | 60 | Františkovy Lázně, železniční stanice → autobusové nádraží | EMPTY | hand | 16:00 17:00(-) | 16:00 17:05 | FIXABLE: every 120 0:00 1:05 (7 exact over the day) |
| 107 | 107 | 60 | Cheb, autobusové nádraží → Lomnička | EMPTY | hand | 14:10(-) 15:10 | 14:00 14:40 15:12 15:45 | FIXABLE: every 160 0:40 1:20 1:52 2:25 (5 exact over the day) |
| 107 | 107 | 60 | Plesná, Lomnička → autobusové nádraží | EMPTY | hand | 14:12(-) 15:12(-) | 14:35 | FIXABLE: every 120 0:35 (1 exact over the day) |
| 107 | 107 Luby | 120 | Luby → Průmyslový park II | EMPTY | hand | 14:20(-) |  | IRREGULAR |
| 107 | 107 Hrzín | 480 | Luby → Skalná | EMPTY | hand | 15:35 19:50(-) | 15:35 | FIXABLE: every 480 7:35 (1 exact over the day) |
| 108 | 108 Milhostov | 480 | Milhostov → autobusové nádraží | EMPTY | hand | 13:21(-) | 14:16 | FIXABLE: every 480 6:16 (1 exact over the day) |
| 108 | 108 Třebeň | 480 | Františkovy Lázně, městské sady → městské sady | FEWER | hand | 13:46 | 12:53 13:46 14:10 | FIXABLE: every 480 4:53 5:46 6:10 (3 exact over the day) |
| 108 | 108 Třebeň | 480 | Františkovy Lázně, městské sady → autobusové nádraží | FEWER | hand | 15:20 | 15:20 15:30 17:22 | FIXABLE: every 480 1:22 7:20 7:30 (3 exact over the day) |
| 109 | 109 Dolní Lipina | 480 | Cheb, autobusové nádraží → Palič | EMPTY | hand | 19:05(-) |  | IRREGULAR |
| 110 | 110 | 480 | Cheb, autobusové nádraží → autobusová stanice | EMPTY | hand | 14:00 15:20 16:25(-) | 14:00 15:20 16:10 | FIXABLE: every 480 0:10 6:00 7:20 (3 exact over the day) |
| 110 | 110 Sokolov | 480 | Odrava → autobusové nádraží | FEWER | hand | 14:23 | 12:35 14:22 14:33 14:54 15:59 16:24 18:53 | FIXABLE: every 480 0:24 2:53 4:35 6:22 6:33 6:54 7:59 (7 exact over the day) |
| 111 | 111 | 90 | Cheb, autobusové nádraží → autobusová stanice | EMPTY | hand | 15:05(-) 16:35(-) | 14:40 16:10 | FIXABLE: every 160 0:10 1:20 (3 exact over the day) |
| 111 | 111 | 90 | Mariánské Lázně, autobusová stanice → autobusové nádraží | EMPTY | hand | 15:05(-) 16:35(-) | 14:50 15:35 | FIXABLE: every 120 0:50 1:35 (3 exact over the day) |
| 112 | 112 | 480 | Milíkov, Mokřina → autobusová stanice | EMPTY | hand | 13:20 14:54(-) 17:37(-) | 13:20 14:50 | FIXABLE: every 480 5:20 6:50 (2 exact over the day) |
| 113 | 113 | 120 | Lázně Kynžvart, autobusová stanice → autobusová stanice | EMPTY | hand | 16:10(-) | 15:45 16:05 16:35 | FIXABLE: every 180 0:45 1:05 1:35 (4 exact over the day) |
| 114 | 114 Tři Sekery | 90 | Mariánské Lázně, autobusová stanice → Krásné | EMPTY | hand | 15:45(-) 17:15 | 15:40 17:15 | FIXABLE: every 180 0:40 2:15 (4 exact over the day) |
| 114 | 114 Tři Sekery | 90 | Tři Sekery, Krásné → autobusová stanice | EMPTY | hand | 16:31(-) | 15:29 16:20 | FIXABLE: every 90 1:20 (2 exact over the day) |
| 114 | 114 Trstěnice | 480 | Mariánské Lázně, autobusová stanice → Horní Ves | EMPTY | hand | 13:10(-) 14:05(-) 15:25(-) 17:10(-) | 15:30 17:15 | FIXABLE: every 480 1:15 7:30 (2 exact over the day) |
| 114 | 114 Trstěnice | 480 | Trstěnice, Horní Ves → autobusová stanice | EMPTY | hand | 13:42 14:37 15:57(-) 17:42(-) | 13:40 14:35 15:50 17:35 | FIXABLE: every 480 1:35 5:40 6:35 7:50 (4 exact over the day) |
| 115 | 115 | 80 | Mariánské Lázně, autobusová stanice → autobusová stanice | EMPTY | hand | 15:40(-) 17:00(-) | 16:00 | FIXABLE: every 180 1:00 (2 exact over the day) |
| 115 | 115 | 80 | Mnichov, autobusová stanice → autobusová stanice | EMPTY | hand | 16:12(-) | 16:30 | FIXABLE: every 180 1:30 (2 exact over the day) |
| 116 | 116 | 480 | Mariánské Lázně, Úšovice, škola → Prameny | EMPTY | hand | 14:05 17:13(-) | 14:05 | FIXABLE: every 480 6:05 (1 exact over the day) |
| 415001 | MHD Aš 1 | 480 | Aš, garáže → železniční stanice | EMPTY | hand | 15:23(-) |  | IRREGULAR |
| 415003 | MHD Aš 3 | 480 | Aš, garáže → garáže | EMPTY | hand | 14:30 16:06(-) | 14:30 | FIXABLE: every 480 6:30 (1 exact over the day) |
| 416003 | MHD Cheb 3 Průmyslový park | 480 | Cheb, autobusové nádraží → Dolní Dvory | FEWER | hand | 13:15 13:25 | 12:44 13:15 13:25 14:19 15:19 16:19 17:20 | FIXABLE: every 480 0:19 1:20 4:44 5:15 5:25 6:19 7:19 (9 exact over the day) |
| 416003 | MHD Cheb 3 Průmyslový park | 480 | Cheb, Dolní Dvory → autobusové nádraží | EMPTY | hand | 14:11 14:19(-) | 12:05 13:08 13:40 14:13 14:38 15:40 16:40 17:40 | FIXABLE: every 480 0:40 1:40 4:05 5:08 5:40 6:13 6:38 7:40 (11 exact over the day) |
| 416004 | MHD Cheb 4 | 60 | Cheb, autobusové nádraží → autobusové nádraží | EMPTY | hand | 16:20 17:20(-) | 15:35 15:50 16:20 16:50 | FIXABLE: every 120 0:20 0:50 1:35 1:50 (8 exact over the day) |
| 416007 | MHD Cheb 7 | 480 | Cheb, autobusové nádraží → Hrozňatov | EMPTY | hand | 13:45 14:40(-) 16:35 18:35 | 13:45 14:35 16:35 18:35 | FIXABLE: every 480 0:35 2:35 5:45 6:35 (7 exact over the day) |
| 416007 | MHD Cheb 7 | 480 | Cheb, Hrozňatov → autobusové nádraží | EMPTY | hand | 14:15 15:10(-) 17:05 19:05 | 14:15 15:05 17:05 19:05 | FIXABLE: every 480 1:05 3:05 6:15 7:05 (6 exact over the day) |
| 416008 | MHD Cheb 8 | 30 | Cheb, autobusové nádraží → autobusové nádraží | EMPTY | hand | 15:35 16:05(-) 16:35 17:05 | 15:35 16:00 16:35 17:05 | FIXABLE: every 120 0:00 0:35 1:05 1:35 (18 exact over the day) |
| 417003 | MHD Mariánské Lázně 3 | 40 | Mariánské Lázně, Antoníčkův pramen → Antoníčkův pramen | FEWER | hand | 14:24 15:04 15:44 | 14:24 14:44 15:04 15:24 15:44 16:05 | FIXABLE: every 180 0:04 0:24 0:44 1:05 2:24 2:44 (8 exact over the day) |
| 417006 | MHD Mariánské Lázně 6 | 40 | Mariánské Lázně, City service → City service | EMPTY | hand | 15:40(-) 16:20(-) 17:00(-) | 15:32 16:00 16:42 17:15 | FIXABLE: every 72 0:27 1:06 (5 exact over the day) |
| 417010 | MHD Mariánské Lázně 10 | 80 | Mariánské Lázně, Hamrníky → Hamrníky | EMPTY | hand | 15:35(-) 16:55(-) | 15:31 16:40 | FIXABLE: every 72 1:04 1:07 (2 exact over the day) |
| 417013 | MHD Mariánské Lázně 13 | 80 | Mariánské Lázně, Hamrníky → Krakonoš | EMPTY | hand | 16:30(-) |  | IRREGULAR |
| 417013 | MHD Mariánské Lázně 13 | 80 | Mariánské Lázně, Krakonoš → Hamrníky | EMPTY | hand | 15:37(-) 16:57(-) | 16:02 | FIXABLE: every 480 0:02 (1 exact over the day) |

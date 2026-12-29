# Step 4 audit, ODIS regional sheets

Timed legs: 133; ok 58, EMPTY 68, MORE 0, FEWER 7; failing legs FIXABLE 59, IRREGULAR 16. (-) = window slot without a real departure within 3 min.

## jindrichohradecko: 133 timed legs, 58 ok, 68 EMPTY, 0 MORE, 7 FEWER (0 auto, 133 hand); failing: 59 FIXABLE, 16 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 300 | 300 | 120 | České Budějovice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 16:00(-) | 16:06 | FIXABLE: every 120 0:06 (3 exact over the day) |
| 300 | 300 Třeboň | 480 | Třeboň, autobusové nádraží → autobusové nádraží | FEWER | hand | 14:38 15:38 16:33 17:38 | 12:18 13:18 14:18 14:38 15:18 15:38 16:18 16:33 17:18 17:38 18:18 19:18 | FIXABLE: every 120 0:18 1:18 1:38 (18 exact over the day) |
| 300 | 300 Třeboň | 480 | České Budějovice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:31 14:31(-) 15:31 16:31 | 12:06 13:01 13:31 14:01 15:06 15:31 16:06 16:31 17:01 18:06 19:01 | FIXABLE: every 180 0:06 1:01 1:31 2:01 (14 exact over the day) |
| 305 | 101 + 305 | 60 | Jindřichův Hradec, autobusové nádraží → náměstí Míru | EMPTY | hand | 16:27 17:27(-) | 16:27 | FIXABLE: every 120 0:27 (4 exact over the day) |
| 335 | 335 | 80 | Třeboň, autobusové nádraží → náměstí Míru | EMPTY | hand | 16:26(-) | 16:06 | FIXABLE: every 120 0:06 (2 exact over the day) |
| 335 | 335 | 80 | Lišov, náměstí Míru → autobusové nádraží | EMPTY | hand | 15:35(-) 16:55(-) | 16:48 17:28 | FIXABLE: every 120 0:48 1:28 (4 exact over the day) |
| 340 | 340 | 90 | Frahelž, obec → autobusové nádraží | EMPTY | hand | 14:30(-) 16:00 | 14:15 16:00 | FIXABLE: every 480 0:00 6:15 (2 exact over the day) |
| 342 | 342 | 480 | Smržov [JH] → náměstí | EMPTY | hand | 12:28 13:33(-) 15:28 19:20(-) | 12:28 15:28 | FIXABLE: every 480 4:28 7:28 (2 exact over the day) |
| 342 | 342 | 480 | Ševětín, náměstí → Václavské náměstí | EMPTY | hand | 13:10 14:10 16:50 19:50(-) | 13:10 14:10 16:50 | FIXABLE: every 480 0:50 5:10 6:10 (3 exact over the day) |
| 342 | 342 | 480 | Lomnice nad Lužnicí, Václavské náměstí → Smržov [JH] | EMPTY | hand | 12:06 13:26(-) 14:51 17:06 | 12:06 14:51 17:06 | FIXABLE: every 480 1:06 4:06 6:51 (3 exact over the day) |
| 343 | 343 | 60 | Třeboň, autobusové nádraží → Novosedly nad Nežárkou | EMPTY | hand | 15:37(-) 16:37(-) | 15:52 | FIXABLE: every 480 7:52 (1 exact over the day) |
| 343 | 343 | 60 | Novosedly nad Nežárkou → autobusové nádraží | EMPTY | hand | 16:07(-) 17:07(-) | 16:17 | FIXABLE: every 120 0:17 (2 exact over the day) |
| 345 | 345 + 359 | 480 | Majdalena, železniční stanice → železniční stanice | EMPTY | hand | 13:40(-) 14:50(-) 17:30(-) 19:40(-) |  | IRREGULAR |
| 345 | 345 + 359 | 480 | Majdalena, železniční stanice → garáže ČSAD | EMPTY | hand | 12:00(-) 14:00 15:15 17:50 | 12:25 13:30 14:00 14:35 15:15 17:30 17:50 | FIXABLE: every 360 0:25 2:00 2:35 3:15 5:30 5:50 (7 exact over the day) |
| 345 | 345 Třeboň | 480 | Třeboň, autobusové nádraží → Staňkov | EMPTY | hand | 13:10 17:05(-) | 13:10 | FIXABLE: every 480 5:10 (1 exact over the day) |
| 345 | 345 Třeboň | 480 | Staňkov → autobusové nádraží | EMPTY | hand | 12:25(-) 15:05(-) |  | IRREGULAR |
| 345 | 345 Staňkov | 480 | Chlum u Třeboně, garáže ČSAD → Staňkov | FEWER | hand | 14:45 15:30 16:45 18:45 | 13:40 14:45 15:30 16:45 17:45 18:45 | FIXABLE: every 480 0:45 1:45 2:45 5:40 6:45 7:30 (6 exact over the day) |
| 345 | 345 Staňkov | 480 | Staňkov → garáže ČSAD | FEWER | hand | 14:55 15:40 16:55 18:55 | 13:50 14:55 15:40 16:55 17:55 18:55 | FIXABLE: every 480 0:55 1:55 2:55 5:50 6:55 7:40 (6 exact over the day) |
| 353 | 353 | 480 | Suchdol nad Lužnicí, město → kaplička | EMPTY | hand | 13:07 14:48 17:42(-) | 13:07 14:47 | FIXABLE: every 480 5:07 6:47 (2 exact over the day) |
| 353 | 353 | 480 | Hranice, kaplička → město | EMPTY | hand | 14:04 16:19 18:40(-) | 14:04 16:19 | FIXABLE: every 480 0:19 6:04 (2 exact over the day) |
| 930 | 930 | 480 | České Velenice, hotel Konzul → Průmyslová | EMPTY | hand | 14:18(-) |  | IRREGULAR |
| 312 | 312 | 120 | Deštná, náměstí → náměstí | EMPTY | hand | 17:14(-) |  | IRREGULAR |
| 920 | 920 | 480 | Jindřichův Hradec, autobusové nádraží → autobusové nádraží | EMPTY | hand | 17:15 19:15(-) | 17:15 | FIXABLE: every 360 5:15 (2 exact over the day) |
| 920 | 920 | 480 | Pacov, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:15 19:15(-) | 13:15 | FIXABLE: every 480 5:15 (1 exact over the day) |
| 920 | 920 Mnich | 120 | Mnich, kulturní dům → autobusové nádraží | EMPTY | hand | 17:01(-) | 15:57 | FIXABLE: every 120 1:57 (5 exact over the day) |
| 325 | 325 | 120 | Jindřichův Hradec, autobusové nádraží → autobusové nádraží | EMPTY | hand | 16:07(-) | 14:12 | FIXABLE: every 480 6:12 (2 exact over the day) |
| 326 | 326 | 80 | Nová Bystřice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 15:36(-) 16:56(-) | 17:02 | FIXABLE: every 120 1:02 (6 exact over the day) |
| 369 | 369 | 480 | Strmilov, autobusová stanice → autobusové nádraží | EMPTY | hand | 15:24 18:14(-) | 15:24 | FIXABLE: every 480 7:24 (1 exact over the day) |
| 369 | 362 + 369 | 480 | Kunžak, náměstí → Popelín | EMPTY | hand | 13:32(-) 19:02(-) |  | IRREGULAR |
| 369 | 362 + 369 | 480 | Popelín → autobusová stanice | EMPTY | hand | 12:25(-) 14:00 | 14:00 14:40 17:40 | FIXABLE: every 360 2:00 2:40 5:40 (4 exact over the day) |
| 362 | 362 | 480 | Popelín → autobusové nádraží | EMPTY | hand | 17:57(-) | 17:40 | FIXABLE: every 480 1:40 (1 exact over the day) |
| 362 | 317 + 362 | 480 | Jindřichův Hradec, Pravdova → Popelín | FEWER | hand | 14:08 | 13:08 14:08 15:08 17:08 19:08 | FIXABLE: every 240 1:08 2:08 3:08 (6 exact over the day) |
| 373 | 373 | 120 | Kunžak, náměstí → autobusové nádraží | EMPTY | hand | 17:07(-) |  | IRREGULAR |
| 373 | 373 | 120 | Nová Bystřice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 15:55(-) |  | IRREGULAR |
| 377 | 377 | 480 | Nová Bystřice, Mýtinky → Lásenice | EMPTY | hand | 12:56(-) 15:26 | 15:26 | FIXABLE: every 480 7:26 (1 exact over the day) |
| 377 | 377 | 480 | Nová Bystřice, autobusové nádraží → Mýtinky | EMPTY | hand | 15:10 17:10(-) | 15:10 | FIXABLE: every 480 7:10 (2 exact over the day) |
| 908 | 908 Strmilov | 120 | Strmilov, autobusová stanice → Pravdova | EMPTY | hand | 17:02(-) | 16:01 | FIXABLE: every 120 0:01 (5 exact over the day) |
| 320 | 320 | 120 | Jindřichův Hradec, autobusové nádraží → Strojírenská | EMPTY | hand | 16:25(-) 17:10(-) |  | IRREGULAR |
| 320 | 320 | 120 | Dačice, Strojírenská → autobusové nádraží | EMPTY | hand | 15:42(-) 16:27(-) | 15:37 16:22 | FIXABLE: every 120 0:22 1:37 (4 exact over the day) |
| 360 | 360 Staré Hobzí | 120 | Dačice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 16:19(-) | 16:11 | FIXABLE: every 480 0:11 (1 exact over the day) |
| 360 | 360 Staré Hobzí | 120 | Slavonice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 17:08(-) |  | IRREGULAR |
| 361 | 361 | 90 | Dačice, autobusové nádraží → Markvarec | EMPTY | hand | 15:31 17:01(-) | 15:31 | FIXABLE: every 120 1:31 (4 exact over the day) |
| 361 | 361 | 90 | Český Rudolec, Markvarec → autobusové nádraží | EMPTY | hand | 16:18(-) | 16:03 | FIXABLE: every 120 0:03 (4 exact over the day) |
| 363 | 363 | 60 | Dačice, autobusové nádraží → autobusová stanice | EMPTY | hand | 16:25(-) 17:25 | 17:25 | FIXABLE: every 120 1:25 (3 exact over the day) |
| 363 | 363 | 60 | Studená, ulice 1. máje, autobusová stanice → autobusové nádraží | EMPTY | hand | 16:06(-) 17:06 | 16:01 17:06 | FIXABLE: every 120 0:01 1:06 (7 exact over the day) |
| 364 | 364 | 480 | Dačice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 15:27(-) |  | IRREGULAR |
| 367 | 367 | 480 | Studená, ulice 1. máje, autobusová stanice → autobusové nádraží | EMPTY | hand | 13:34 15:10(-) | 13:34 15:04 | FIXABLE: every 480 5:34 7:04 (2 exact over the day) |
| 367 | 367 Skrýchov | 120 | Studená, ulice 1. máje, autobusová stanice → Skrýchov | EMPTY | hand | 17:08(-) |  | IRREGULAR |
| 367 | 367 Skrýchov | 120 | Studená, Skrýchov → autobusová stanice | EMPTY | hand | 17:14(-) |  | IRREGULAR |
| 915 | 915 + 912 | 480 | Dačice, autobusové nádraží → Budíškovice | FEWER | hand | 15:12 | 12:12 14:12 15:12 16:12 18:12 | FIXABLE: every 240 0:12 2:12 3:12 (6 exact over the day) |
| 915 | 915 + 912 | 480 | Budíškovice → autobusové nádraží | FEWER | hand | 15:30 | 13:15 14:15 15:30 15:45 17:15 18:45 | FIXABLE: every 360 0:45 2:15 3:30 3:45 5:15 (7 exact over the day) |
| 916 | 917 + 916 | 480 | Dačice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:26 15:26 18:46(-) | 13:26 14:21 15:26 | FIXABLE: every 480 5:26 6:21 7:26 (3 exact over the day) |
| 916 | 916 | 480 | Dačice, autobusové nádraží → Vratěnín | EMPTY | hand | 14:21 19:26(-) | 14:21 | FIXABLE: every 480 6:21 (1 exact over the day) |
| 916 | 916 Vratěnín | 480 | Vratěnín → autobusové nádraží | EMPTY | hand | 17:07 19:07(-) | 12:37 15:32 17:07 | FIXABLE: every 480 1:07 4:37 7:32 (4 exact over the day) |
| 917 | 917 | 480 | Dačice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:31 14:32(-) 17:26 | 12:31 14:26 17:26 | FIXABLE: every 480 1:26 4:31 6:26 (3 exact over the day) |
| 917 | 917 | 480 | Jemnice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 14:11 15:20(-) 18:45(-) | 13:16 14:11 16:11 | FIXABLE: every 480 0:11 5:16 6:11 (3 exact over the day) |
| 919 | 919 | 90 | Slavonice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 16:38(-) | 16:30 | FIXABLE: every 80 0:30 (3 exact over the day) |
| 919 | 919 | 90 | Jemnice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 16:05(-) |  | IRREGULAR |
| 345061 | MHD Jindřichův Hradec 61 | 40 | Jindřichův Hradec, Radouňka → Otín-točna | EMPTY | hand | 14:19(-) 14:59 15:39(-) | 13:59 14:59 | FIXABLE: every 60 :59 (11 exact over the day) |
| 345061 | MHD Jindřichův Hradec 61 | 40 | Jindřichův Hradec, Otín-točna → Radouňka | EMPTY | hand | 14:24 15:04(-) 15:44(-) | 14:24 15:24 | FIXABLE: every 60 :24 (7 exact over the day) |
| 345062 | MHD Jindřichův Hradec 62 + 63 | 60 | Jindřichův Hradec, Dolní Skrýchov, točna → autobusové nádraží | EMPTY | hand | 15:43 16:43(-) | 15:43 | FIXABLE: every 180 0:43 (1 exact over the day) |
| 345062 | MHD Jindřichův Hradec 62 + 63 | 60 | Jindřichův Hradec, Jitka Bobelovka → sídliště Vajgar-bazén | FEWER | hand | 16:14 17:14 | 15:51 16:12 16:55 17:12 | FIXABLE: every 120 0:12 0:55 1:12 1:51 (6 exact over the day) |
| 345062 | MHD Jindřichův Hradec 62 + 65 | 60 | Jindřichův Hradec, Ke Kanclovu → sídliště U nádraží | EMPTY | hand | 16:19 17:19(-) | 16:19 | FIXABLE: every 480 0:19 (1 exact over the day) |
| 345062 | MHD Jindřichův Hradec 62 + 65 | 60 | Jindřichův Hradec, Jitka Bobelovka → autobusové nádraží | EMPTY | hand | 15:52(-) 16:52 | 16:12 16:55 | FIXABLE: every 144 0:07 1:48 (2 exact over the day) |
| 345065 | MHD Jindřichův Hradec 65 + 71 | 60 | Jindřichův Hradec, autobusové nádraží → Fruko | EMPTY | hand | 14:14(-) 15:14(-) | 14:27 15:27 | FIXABLE: every 96 0:03 1:03 (3 exact over the day) |
| 345066 | MHD Jindřichův Hradec 66 | 60 | Jindřichův Hradec, Otín-točna → OC Hvězdárna | EMPTY | hand | 14:31(-) 15:31(-) |  | IRREGULAR |
| 345066 | MHD Jindřichův Hradec 66 | 60 | Jindřichův Hradec, OC Hvězdárna → Otín-točna | EMPTY | hand | 14:05(-) 15:05(-) |  | IRREGULAR |
| 345067 | MHD Jindřichův Hradec 67 | 60 | Jindřichův Hradec, autobusové nádraží → OC Hvězdárna | EMPTY | hand | 16:12 17:12(-) | 16:13 17:07 | FIXABLE: every 120 0:13 1:07 (5 exact over the day) |
| 345067 | MHD Jindřichův Hradec 67 | 60 | Jindřichův Hradec, OC Hvězdárna → autobusové nádraží | EMPTY | hand | 15:46(-) 16:46(-) | 16:15 | FIXABLE: every 480 0:15 (1 exact over the day) |
| 345071 | MHD Jindřichův Hradec 71 | 40 | Jindřichův Hradec, autobusové nádraží → OC Hvězdárna | EMPTY | hand | 15:40(-) 16:20(-) 17:00(-) | 16:26 17:26 | FIXABLE: every 60 :26 (2 exact over the day) |
| 345071 | MHD Jindřichův Hradec 71 | 40 | Jindřichův Hradec, OC Hvězdárna → autobusové nádraží | EMPTY | hand | 16:01(-) 16:41(-) 17:21(-) |  | IRREGULAR |
| 345072 | MHD Jindřichův Hradec 72 | 60 | Jindřichův Hradec, Jitka Bobelovka → OC Hvězdárna | EMPTY | hand | 15:43(-) 16:43 | 16:43 | FIXABLE: every 180 1:43 (2 exact over the day) |
| 345072 | MHD Jindřichův Hradec 72 | 60 | Jindřichův Hradec, OC Hvězdárna → Jitka Bobelovka | EMPTY | hand | 16:14(-) 17:14(-) | 16:32 | FIXABLE: every 480 0:32 (1 exact over the day) |
| 345073 | MHD Jindřichův Hradec 73 | 480 | Jindřichův Hradec, autobusové nádraží → Políkno | EMPTY | hand | 15:42 17:53(-) 19:15 | 15:42 19:15 | FIXABLE: every 480 3:15 7:42 (2 exact over the day) |
| 345073 | MHD Jindřichův Hradec 73 | 480 | Jindřichův Hradec, Políkno → autobusové nádraží | EMPTY | hand | 16:05 18:18 19:41(-) | 16:05 18:18 | FIXABLE: every 480 0:05 2:18 (2 exact over the day) |

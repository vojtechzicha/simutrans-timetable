# Step 4 audit, ODIS regional sheets

Timed legs: 105; ok 71, EMPTY 34, MORE 0, FEWER 0; failing legs FIXABLE 29, IRREGULAR 5. (-) = window slot without a real departure within 3 min.

## teplicko-mostecko: 105 timed legs, 71 ok, 34 EMPTY, 0 MORE, 0 FEWER (0 auto, 105 hand); failing: 29 FIXABLE, 5 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 480 | 480 | 60 | Chlumec → Krušnohorská | EMPTY | hand | 15:00 16:00(-) | 15:03 16:04 | FIXABLE: every 120 0:04 1:03 (2 exact over the day) |
| 481 | 481 Bořislav | 120 | Proboštov, Přítkov → Bořislav | EMPTY | hand | 12:29(-) 14:29 16:29 18:29 | 14:29 15:29 16:29 17:31 18:31 | FIXABLE: every 480 0:29 1:31 2:31 6:29 7:29 (6 exact over the day) |
| 481 | 481 Bořislav | 120 | Bořislav → Přítkov | EMPTY | hand | 13:27 15:27(-) 17:27(-) 19:27(-) | 13:27 14:28 15:42 16:43 17:44 | FIXABLE: every 480 0:43 1:44 5:27 6:28 7:42 (5 exact over the day) |
| 481 | 481 Žim | 120 | Proboštov, Přítkov → Žim | EMPTY | hand | 13:29(-) 15:29 17:29(-) 19:29(-) | 15:29 | FIXABLE: every 480 7:29 (1 exact over the day) |
| 481 | 481 Žim | 120 | Žim → Přítkov | EMPTY | hand | 12:36(-) 14:36(-) 16:36 18:36(-) | 14:21 16:36 | FIXABLE: every 480 0:36 6:21 (2 exact over the day) |
| 482 | 482 | 60 | Proboštov, Přítkov → náměstí | EMPTY | hand | 14:59(-) 15:59(-) |  | IRREGULAR |
| 484 | 484 | 120 | Duchcov, nemocnice → Fojtovice | EMPTY | hand | 13:29 15:29 17:29 19:29(-) | 13:29 15:29 17:31 | FIXABLE: every 240 1:29 1:31 (4 exact over the day) |
| 484 | 484 | 120 | Krupka, Fojtovice → nemocnice | EMPTY | hand | 13:06 15:06(-) 17:06(-) 19:06(-) | 13:06 15:12 17:11 | FIXABLE: every 480 1:11 5:06 7:12 (4 exact over the day) |
| 484 | 484 | 120 | Duchcov, nemocnice → Husitská | EMPTY | hand | 12:29 14:29 16:29 18:29(-) | 12:29 14:29 16:29 | FIXABLE: every 480 0:29 4:29 6:29 (3 exact over the day) |
| 484 | 484 | 120 | Krupka, Husitská → nemocnice | EMPTY | hand | 12:17(-) 14:17 16:17(-) 18:17(-) | 14:17 16:23 18:22 | FIXABLE: every 480 0:23 2:22 6:17 (3 exact over the day) |
| 106 | MHD Teplice 106 | 30 | Teplice, Anger → Nová Ves | EMPTY | hand | 14:46(-) 15:16 15:46 16:16 | 15:16 15:46 16:16 | FIXABLE: every 90 0:16 0:46 (13 exact over the day) |
| 106 | MHD Teplice 106 Proboštov | 120 | Kladruby, náves → Přítkov | EMPTY | hand | 12:49(-) 14:49(-) 16:49(-) 18:49(-) | 12:34 13:34 | FIXABLE: every 480 4:34 5:34 (2 exact over the day) |
| 106 | MHD Teplice 106 Proboštov | 120 | Proboštov, Přítkov → náves | EMPTY | hand | 13:56(-) 15:56(-) 17:56(-) 19:56(-) | 13:41 14:41 | FIXABLE: every 480 5:41 6:41 (2 exact over the day) |
| 503 | 503 | 60 | Teplice, Hlavní nádraží → autobusové nádraží | EMPTY | hand | 14:45(-) 15:45 | 14:55 15:45 | FIXABLE: every 120 0:55 1:45 (3 exact over the day) |
| 504 | 504 | 60 | Louny, autobusové nádraží → Hlavní nádraží | EMPTY | hand | 15:27 16:27(-) | 15:27 | FIXABLE: every 480 7:27 (1 exact over the day) |
| 506 | 506 | 120 | Kostomlaty pod Milešovkou, náměstí → Měrunice | EMPTY | hand | 12:07(-) 14:07 16:07 18:07 | 12:28 13:07 14:10 15:07 16:07 18:07 | FIXABLE: every 480 0:07 2:07 4:28 5:07 6:10 7:07 (7 exact over the day) |
| 506 | 506 | 120 | Měrunice → náměstí | EMPTY | hand | 13:00(-) 15:00 17:00 19:00(-) | 12:00 15:00 17:02 | FIXABLE: every 480 1:02 4:00 7:00 (3 exact over the day) |
| 506 | 506 Žichov | 120 | Kostomlaty pod Milešovkou, náměstí → rozcestí | EMPTY | hand | 13:07 15:07 17:07(-) 19:07(-) | 12:28 13:07 14:10 15:07 16:07 18:07 | FIXABLE: every 480 0:07 2:07 4:28 5:07 6:10 7:07 (7 exact over the day) |
| 506 | 506 Žichov | 120 | Měrunice, rozcestí → náměstí | EMPTY | hand | 12:00(-) 14:00 16:00 18:00(-) | 14:00 16:00 | FIXABLE: every 480 0:00 6:00 (2 exact over the day) |
| 508 | 508 | 60 | Bílina, autobusové nádraží → Lukov | EMPTY | hand | 15:03 16:03(-) | 15:05 | FIXABLE: every 480 7:05 (1 exact over the day) |
| 587283 | MHD Bílina 283 | 60 | Bílina, VMG I → VMG I | EMPTY | hand | 15:25(-) 16:25(-) |  | IRREGULAR |
| 521 | 521 | 60 | Brandov, Na Čáře → nádraží | EMPTY | hand | 15:20(-) 16:20(-) |  | IRREGULAR |
| 523 | 523 | 120 | Český Jiřetín → nádraží | EMPTY | hand | 13:48 15:48 17:48 19:48(-) | 13:48 15:48 17:48 | FIXABLE: every 360 3:48 5:48 (4 exact over the day) |
| 524 | 524 + 501 | 60 | Litvínov, nádraží → autobusové nádraží | EMPTY | hand | 14:38(-) 15:38(-) | 14:45 15:45 16:24 | FIXABLE: every 120 0:24 0:45 1:45 (5 exact over the day) |
| 524 | 524 + 501 | 60 | Bílina, autobusové nádraží → nádraží | EMPTY | hand | 15:28(-) 16:28(-) | 15:23 16:24 | FIXABLE: every 120 0:24 1:23 (5 exact over the day) |
| 525 | 525 | 60 | Braňany, závod → nádraží | EMPTY | hand | 15:05 16:05(-) | 15:05 16:00 | FIXABLE: every 180 0:05 1:00 (4 exact over the day) |
| 543 | 543 | 480 | Most, nádraží → Triangle-východ | EMPTY | hand | 13:07(-) 17:10 | 17:07 | FIXABLE: every 360 5:07 (2 exact over the day) |
| 545 | 545 | 120 | Bečov → Elna | EMPTY | hand | 12:32 14:32 16:32(-) 18:32(-) | 12:32 14:32 17:35 19:34 | FIXABLE: every 480 1:35 3:34 4:32 6:32 (4 exact over the day) |
| 545 | 545 | 120 | Výškov, Počerady, Elna → Bečov | EMPTY | hand | 13:34 15:34(-) 17:34(-) 19:34(-) | 12:36 13:34 14:34 18:40 | FIXABLE: every 480 2:40 4:36 5:34 6:34 (4 exact over the day) |
| 545 | 545 Odolice | 120 | Bělušice, Odolice, osada → Elna | EMPTY | hand | 13:38 15:38 17:38(-) 19:38(-) | 13:38 15:37 | FIXABLE: every 480 5:38 7:37 (2 exact over the day) |
| 545 | 545 Odolice | 120 | Výškov, Počerady, Elna → osada | EMPTY | hand | 12:34 14:34 16:34(-) 18:34(-) | 12:36 14:34 | FIXABLE: every 480 4:36 6:34 (2 exact over the day) |
| 157710 | 157710 | 60 | Litvínov, nádraží → Nádraží Holešovice | EMPTY | hand | 15:40 16:40(-) | 15:40 | FIXABLE: every 180 0:40 (3 exact over the day) |
| 000481 | 000481 | 480 | Teplice, Celní → Benešova třída hotel GRAND | EMPTY | hand | 5:25 13:25(-) | 5:25 | IRREGULAR |
| 000481 | 000481 | 480 | Brno, Benešova třída hotel GRAND → Celní | EMPTY | hand | 7:10(-) 15:10 | 15:10 | IRREGULAR |

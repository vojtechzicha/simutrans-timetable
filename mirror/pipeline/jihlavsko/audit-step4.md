# Step 4 audit, ODIS regional sheets

Timed legs: 120; ok 42, EMPTY 74, MORE 0, FEWER 4; failing legs FIXABLE 76, IRREGULAR 2. (-) = window slot without a real departure within 3 min.

## jihlavsko: 120 timed legs, 42 ok, 74 EMPTY, 0 MORE, 4 FEWER (0 auto, 120 hand); failing: 76 FIXABLE, 2 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 263 | 259 + 263 | 480 | Humpolec, Kuchařov → Mysletín | EMPTY | hand | 14:29 19:29(-) | 13:29 14:29 17:29 | FIXABLE: every 480 1:29 5:29 6:29 (4 exact over the day) |
| 263 | 259 + 263 | 480 | Mysletín → Kuchařov | EMPTY | hand | 14:02 16:02(-) | 14:02 18:02 | FIXABLE: every 240 2:02 (3 exact over the day) |
| 195 | 195 | 480 | Štoky, Petrovice → autobusové nádraží | EMPTY | hand | 14:01 15:01 18:01 19:01(-) | 14:01 15:01 16:01 18:01 | FIXABLE: every 480 0:01 2:01 6:01 7:01 (4 exact over the day) |
| 181 | 181 | 60 | Jihlava, autobusové nádraží → železniční stanice | EMPTY | hand | 12:41 13:41 14:41 15:41 16:41 17:41(-) 18:41 19:41(-) | 12:41 13:41 14:41 15:41 16:41 18:41 | FIXABLE: every 360 0:41 1:41 2:41 3:41 4:41 (7 exact over the day) |
| 181 | 181 | 60 | Přibyslav [HB], železniční stanice → autobusové nádraží | EMPTY | hand | 12:16 13:16(-) 14:16 15:16 16:16 17:16(-) 18:16 19:16(-) | 12:16 14:16 15:16 16:16 18:16 | FIXABLE: every 180 0:16 2:16 (6 exact over the day) |
| 182 | 182 | 240 | Žďár nad Sázavou, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:27 16:27(-) | 12:27 16:32 | FIXABLE: every 480 0:32 4:27 (2 exact over the day) |
| 182 | 182 | 240 | Jihlava, autobusové nádraží → autobusové nádraží | EMPTY | hand | 14:05 18:05(-) | 14:05 | FIXABLE: every 480 6:05 (2 exact over the day) |
| 182 | 182 Polná | 480 | Polná, autobusová stanice → autobusové nádraží | FEWER | hand | 14:45 | 13:07 14:45 17:10 | FIXABLE: every 240 1:07 1:10 (3 exact over the day) |
| 182 | 182 Polná | 480 | Jihlava, autobusové nádraží → autobusová stanice | FEWER | hand | 15:25 | 14:05 15:25 18:08 | FIXABLE: every 240 2:05 2:08 (4 exact over the day) |
| 183 | 183 | 480 | Polná, autobusová stanice → autobusová stanice | EMPTY | hand | 13:46 16:46(-) | 13:46 | FIXABLE: every 480 5:46 (1 exact over the day) |
| 184 | 184 | 480 | Jihlava, autobusové nádraží → škola | EMPTY | hand | 13:33(-) 14:35(-) 16:10(-) |  | IRREGULAR |
| 186 | 186 | 120 | Polná, autobusová stanice → Kyjov | EMPTY | hand | 12:22 14:22 16:22 18:22(-) | 12:22 14:22 16:22 | FIXABLE: every 480 0:22 4:22 6:22 (3 exact over the day) |
| 186 | 186 | 120 | Kyjov → autobusová stanice | EMPTY | hand | 13:00 15:00 17:00(-) 19:00(-) | 13:00 15:00 | FIXABLE: every 480 5:00 7:00 (2 exact over the day) |
| 201 | 201 | 120 | Měřín, náměstí → autobusová stanice | EMPTY | hand | 12:53 14:53 16:53(-) 18:53(-) | 12:53 14:53 16:58 | FIXABLE: every 480 0:58 4:53 6:53 (3 exact over the day) |
| 201 | 201 | 120 | Polná, autobusová stanice → náměstí | EMPTY | hand | 13:49 15:49 17:49 19:49(-) | 13:49 15:49 17:49 | FIXABLE: every 480 1:49 5:49 7:49 (3 exact over the day) |
| 202 | 202 | 60 | Jihlava, autobusové nádraží → Arnolec | EMPTY | hand | 12:40 13:40 14:40 15:40 16:40 17:40(-) 18:40 19:40(-) | 12:40 13:40 14:40 15:40 16:40 18:40 | FIXABLE: every 360 0:40 1:40 2:40 3:40 4:40 (8 exact over the day) |
| 202 | 202 | 60 | Arnolec → autobusové nádraží | EMPTY | hand | 12:32 13:32 14:32(-) 15:32 16:32(-) 17:32 18:32(-) 19:32(-) | 12:32 13:32 15:32 17:32 | FIXABLE: every 480 1:32 4:32 5:32 7:32 (5 exact over the day) |
| 261 | 261 | 80 | Jihlava, autobusové nádraží → Dudín | EMPTY | hand | 13:10 14:30(-) 15:50(-) 17:10(-) 18:30(-) 19:50(-) | 13:10 14:10 15:10 16:10 17:40 | FIXABLE: every 480 0:10 1:40 5:10 6:10 7:10 (7 exact over the day) |
| 261 | 261 | 80 | Dudín → autobusové nádraží | EMPTY | hand | 13:10 14:30(-) 15:50(-) 17:10 18:30(-) 19:50(-) | 13:10 14:10 15:10 16:10 17:10 | FIXABLE: every 480 0:10 1:10 5:10 6:10 7:10 (5 exact over the day) |
| 262 | 262 | 60 | Jihlava, autobusové nádraží → Nový Rychnov | EMPTY | hand | 12:40 13:40 14:40 15:40 16:40 17:40(-) 18:40 19:40(-) | 12:40 13:40 14:40 15:40 16:40 18:40 | FIXABLE: every 480 0:40 2:40 4:40 5:40 6:40 7:40 (10 exact over the day) |
| 262 | 262 | 60 | Nový Rychnov → autobusové nádraží | EMPTY | hand | 12:35 13:35(-) 14:35 15:35(-) 16:35 17:35(-) 18:35(-) 19:35(-) | 12:35 13:40 14:35 15:40 16:35 | FIXABLE: every 480 0:35 4:35 5:40 6:35 7:40 (8 exact over the day) |
| 330 | 330 | 60 | Jihlava, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:02(-) 13:02 14:02 15:02 16:02 17:02 18:02 19:02(-) | 13:02 14:02 14:32 15:02 16:02 17:02 18:02 19:32 | FIXABLE: every 480 0:02 1:02 2:02 3:32 5:02 6:02 6:32 7:02 (14 exact over the day) |
| 330 | 330 | 60 | Telč, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:07 13:07 14:07(-) 15:07 16:07 17:07 18:07 19:07(-) | 12:07 12:37 13:07 15:07 16:07 17:07 18:07 | FIXABLE: every 480 0:07 1:07 2:07 4:07 4:37 5:07 7:07 (11 exact over the day) |
| 311 | 311 | 120 | Počátky, autobusové nádraží → náměstí | EMPTY | hand | 13:20 15:20 17:20 19:20(-) | 13:20 15:20 17:20 | FIXABLE: every 480 1:20 5:20 7:20 (3 exact over the day) |
| 311 | 311 | 120 | Třešť, náměstí → autobusové nádraží | EMPTY | hand | 12:42 14:42 16:42 18:42(-) | 12:45 14:42 16:45 | FIXABLE: every 480 0:45 4:45 6:42 (3 exact over the day) |
| 311 | 311 | 120 | Počátky, autobusové nádraží → náměstí | EMPTY | hand | 12:00(-) 14:00 16:00 18:00(-) | 14:00 16:00 | FIXABLE: every 480 0:00 6:00 (2 exact over the day) |
| 311 | 311 | 120 | Třešť, náměstí → autobusové nádraží | EMPTY | hand | 13:45 15:45 17:45 19:45(-) | 13:45 15:45 17:45 | FIXABLE: every 360 3:45 5:45 (5 exact over the day) |
| 331 | 331 | 120 | Batelov, náměstí → autobusové nádraží | EMPTY | hand | 13:05(-) 15:05 17:05 19:05(-) | 15:05 17:05 | FIXABLE: every 360 3:05 5:05 (3 exact over the day) |
| 331 | 331 Lovětín | 120 | Jihlava, autobusové nádraží → Lovětín | EMPTY | hand | 13:05 15:05 17:05(-) 19:05(-) | 13:05 14:40 15:05 | FIXABLE: every 480 5:05 6:40 7:05 (3 exact over the day) |
| 331 | 331 Lovětín | 120 | Batelov, Lovětín → autobusové nádraží | EMPTY | hand | 12:06(-) 14:06 16:06(-) 18:06(-) | 14:05 15:55 | FIXABLE: every 480 6:05 7:55 (3 exact over the day) |
| 333 | 333 | 180 | Třešť, náměstí → autobusové nádraží | EMPTY | hand | 14:05(-) 17:05(-) | 14:35 16:35 | FIXABLE: every 480 0:35 6:35 (2 exact over the day) |
| 333 | 333 | 180 | Telč, autobusové nádraží → náměstí | EMPTY | hand | 14:45 17:45(-) | 14:45 17:51 | FIXABLE: every 480 1:51 6:45 (2 exact over the day) |
| 333 | 333 | 180 | Třešť, náměstí → autobusové nádraží | EMPTY | hand | 12:35(-) 15:35 18:35 | 13:35 15:35 18:35 | FIXABLE: every 480 2:35 5:35 7:35 (3 exact over the day) |
| 333 | 333 | 180 | Telč, autobusové nádraží → náměstí | EMPTY | hand | 13:20(-) 16:20(-) 19:20(-) | 13:45 15:51 | FIXABLE: every 480 5:45 7:51 (2 exact over the day) |
| 336 | 336 | 90 | Třešť, náměstí → obecní úřad | EMPTY | hand | 13:05(-) 14:35 16:05 17:35 19:05(-) | 13:00 14:35 16:05 17:35 | FIXABLE: every 360 1:00 2:35 4:05 5:35 (5 exact over the day) |
| 336 | 336 | 90 | Dlouhá Brtnice, obecní úřad → náměstí | EMPTY | hand | 12:02 13:32 15:02 16:32(-) 18:02(-) 19:32(-) | 12:00 13:30 15:00 17:00 | FIXABLE: every 480 1:00 4:00 5:30 7:00 (4 exact over the day) |
| 337 | 337 | 120 | Třešť, náměstí → Radonín | EMPTY | hand | 12:05 14:05 16:05 18:05(-) | 12:05 14:05 15:05 16:05 | FIXABLE: every 360 0:05 2:05 3:05 4:05 (5 exact over the day) |
| 337 | 337 | 120 | Radonín → náměstí | EMPTY | hand | 13:05 15:05 17:05 19:05(-) | 13:05 15:05 17:05 | FIXABLE: every 480 1:05 5:05 7:05 (4 exact over the day) |
| 338 | 338 | 90 | Třešť, náměstí → Růžená | EMPTY | hand | 12:05(-) 13:35 15:05(-) 16:35 18:05(-) 19:35(-) | 13:35 14:35 15:35 16:35 18:35 | FIXABLE: every 360 0:35 2:35 3:35 4:35 (5 exact over the day) |
| 338 | 338 | 90 | Růžená → náměstí | EMPTY | hand | 12:15(-) 13:45 15:15(-) 16:45 18:15(-) 19:45(-) | 13:45 14:45 15:45 16:45 | FIXABLE: every 360 1:45 2:45 3:45 4:45 (5 exact over the day) |
| 402 | 402 | 80 | Jihlava, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:10(-) 13:30 14:50(-) 16:10(-) 17:30(-) 18:50(-) | 13:30 14:30 15:30 16:30 | FIXABLE: every 480 0:30 5:30 6:30 7:30 (4 exact over the day) |
| 402 | 402 | 80 | Telč, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:20(-) 13:40 15:00(-) 16:20(-) 17:40(-) 19:00(-) | 13:40 14:40 15:40 | FIXABLE: every 480 5:40 6:40 7:40 (5 exact over the day) |
| 403 | 403 | 480 | Jihlava, autobusové nádraží → náměstí | EMPTY | hand | 13:50 14:50 16:50 18:50(-) | 13:50 14:50 16:50 | FIXABLE: every 360 2:50 4:50 (4 exact over the day) |
| 403 | 403 | 480 | Nová Říše, náměstí → autobusové nádraží | EMPTY | hand | 12:52 14:54 16:52(-) 18:22(-) | 12:52 14:52 | FIXABLE: every 480 4:52 6:52 (2 exact over the day) |
| 409 | 409 | 480 | Vílanec, Loučky → autobusové nádraží | EMPTY | hand | 12:11 14:57 16:32(-) | 12:11 14:56 | FIXABLE: every 480 4:11 6:56 (2 exact over the day) |
| 410 | 410 | 80 | Jihlava, autobusové nádraží → Želetava | EMPTY | hand | 13:15(-) 14:35(-) 15:55 17:15(-) 18:35(-) 19:55(-) | 13:55 14:55 15:55 16:55 18:55 | FIXABLE: every 480 0:55 2:55 5:55 6:55 7:55 (8 exact over the day) |
| 410 | 410 | 80 | Želetava → autobusové nádraží | EMPTY | hand | 12:05 13:25(-) 14:45(-) 16:05 17:25(-) 18:45(-) | 12:05 13:00 15:05 16:05 | FIXABLE: every 480 0:05 4:05 5:00 7:05 (6 exact over the day) |
| 412 | 412 | 180 | Jihlava, autobusové nádraží → II | EMPTY | hand | 13:25 16:25 19:25(-) | 13:25 16:25 | FIXABLE: every 480 0:25 5:25 (2 exact over the day) |
| 412 | 412 | 180 | Brtnice, Přímělkov, II → autobusové nádraží | EMPTY | hand | 14:04 17:04(-) | 14:04 | FIXABLE: every 480 6:04 (1 exact over the day) |
| 412 | 412 | 180 | Jihlava, autobusové nádraží → II | EMPTY | hand | 14:55(-) 17:55 | 14:25 15:25 17:55 | FIXABLE: every 360 2:25 3:25 5:55 (4 exact over the day) |
| 412 | 412 | 180 | Brtnice, Přímělkov, II → autobusové nádraží | EMPTY | hand | 12:30(-) 15:30(-) 18:30(-) | 15:08 16:04 18:24 | FIXABLE: every 480 0:04 2:24 7:08 (3 exact over the day) |
| 413 | 413 | 90 | Brtnice, Uhřínovice, obec → Dolní Smrčné | EMPTY | hand | 12:01(-) 13:31 15:01(-) 16:31 18:01(-) 19:31(-) | 12:31 13:31 14:31 16:31 | FIXABLE: every 480 0:31 4:31 5:31 6:31 (4 exact over the day) |
| 413 | 413 | 90 | Brtnice, Dolní Smrčné → obec | EMPTY | hand | 12:39(-) 14:09 15:39(-) 17:09 18:39(-) | 13:08 14:08 15:43 17:08 | FIXABLE: every 480 1:08 5:08 6:08 7:43 (4 exact over the day) |
| 420 | 420 | 60 | Třebíč, autobusové nádraží → BOSCH Pávov | EMPTY | hand | 12:35(-) 13:35(-) 14:35 15:35 16:35(-) 17:35 18:35 19:35(-) | 12:25 13:28 14:35 15:35 16:25 17:35 18:35 | FIXABLE: every 480 0:25 1:35 2:35 4:25 5:28 6:35 7:35 (12 exact over the day) |
| 420 | 420 | 60 | Jihlava, BOSCH Pávov → autobusové nádraží | FEWER | hand | 12:13 13:13 14:13 15:13 16:13 17:13 18:13 19:13(-) | 12:13 13:13 13:53 14:13 14:23 15:13 16:13 17:13 18:13 19:25 | FIXABLE: every 240 0:13 1:13 2:13 2:23 3:13 (14 exact over the day) |
| 400 | 400 | 120 | Jihlava, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:35 15:35 17:35 19:35(-) | 13:35 15:35 17:32 | FIXABLE: every 480 1:32 5:35 7:35 (4 exact over the day) |
| 400 | 400 | 120 | Moravské Budějovice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:25 15:25 17:25 19:25(-) | 13:25 15:25 17:25 | FIXABLE: every 480 1:25 5:25 7:25 (3 exact over the day) |
| 400 | 400 Suchá | 120 | Moravské Budějovice, autobusové nádraží → BOSCH Pávov | EMPTY | hand | 12:25(-) 14:25 16:25 18:25 | 12:12 14:25 16:25 18:25 | FIXABLE: every 480 0:25 2:25 4:12 6:25 (6 exact over the day) |
| 931 | 931 | 480 | Studená, ulice 1. máje, autobusová stanice → autobusové nádraží | EMPTY | hand | 12:57 19:07(-) | 12:57 | FIXABLE: every 480 4:57 (1 exact over the day) |
| 932 | 932 | 480 | Telč, autobusové nádraží → Krasonice | FEWER | hand | 14:05 17:00 | 12:07 14:05 15:00 17:00 | FIXABLE: every 480 1:00 4:07 6:05 7:00 (4 exact over the day) |
| 932 | 932 | 480 | Krasonice → autobusové nádraží | EMPTY | hand | 14:33 17:25(-) | 12:50 14:33 16:00 | FIXABLE: every 480 0:00 4:50 6:33 (3 exact over the day) |
| 933 | 933 | 480 | Jemnice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:28(-) |  | IRREGULAR |
| 911 | 911 | 120 | Dačice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:20 14:20 16:20 18:20(-) | 12:20 14:20 16:20 | FIXABLE: every 480 0:20 4:20 6:20 (3 exact over the day) |
| 911 | 911 | 120 | Telč, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:00 15:00 17:00 19:00(-) | 13:00 15:00 17:00 | FIXABLE: every 480 1:00 5:00 7:00 (4 exact over the day) |
| 470 | 470 | 120 | Jihlava, autobusové nádraží → náměstí | EMPTY | hand | 13:13 15:13 17:13(-) 19:13(-) | 13:13 15:13 16:43 17:43 | FIXABLE: every 480 0:43 1:43 5:13 7:13 (6 exact over the day) |
| 470 | 470 | 120 | Jihlava, autobusové nádraží → náměstí | EMPTY | hand | 12:13 14:13 16:13 18:13(-) | 12:13 14:13 16:13 | FIXABLE: every 360 2:13 4:13 (4 exact over the day) |
| 470 | 470 | 120 | Měřín, náměstí → autobusové nádraží | EMPTY | hand | 13:54 15:54 17:54 19:54(-) | 13:54 15:54 17:54 | FIXABLE: every 480 1:54 5:54 7:54 (3 exact over the day) |
| 470 | 470 JIPOCAR | 240 | Kamenice, Kamenička → JIPOCAR | EMPTY | hand | 12:28 16:28(-) | 12:28 16:36 | FIXABLE: every 480 0:36 4:28 (2 exact over the day) |
| 470 | 470 + 471 | 120 | Jihlava, autobusové nádraží → náměstí | EMPTY | hand | 13:43 15:43 17:43(-) 19:43(-) | 13:43 15:43 | FIXABLE: every 480 5:43 7:43 (2 exact over the day) |
| 470 | 470 + 471 | 120 | Třebíč, autobusové nádraží → náměstí | EMPTY | hand | 13:50 15:50(-) 17:50(-) 19:50(-) | 13:50 14:40 15:40 16:40 18:40 | FIXABLE: every 480 0:40 2:40 5:50 6:40 7:40 (5 exact over the day) |
| 470 | 470 + 471 | 120 | Kamenice, náměstí → autobusové nádraží | EMPTY | hand | 12:40(-) 14:40 16:40(-) 18:40(-) | 14:40 | FIXABLE: every 480 6:40 (1 exact over the day) |
| 472 | 472 + 471 | 120 | Jihlava, autobusové nádraží → škola | EMPTY | hand | 12:55 14:55 16:55(-) 18:55(-) | 12:55 14:55 | FIXABLE: every 480 4:55 6:55 (2 exact over the day) |
| 472 | 472 + 471 | 120 | Třebíč, autobusové nádraží → škola | EMPTY | hand | 12:40(-) 14:40 16:40 18:40 | 14:40 15:40 16:40 18:40 | FIXABLE: every 480 0:40 2:40 6:40 7:40 (4 exact over the day) |
| 472 | 472 + 471 | 120 | Kamenice, škola → autobusové nádraží | EMPTY | hand | 13:30(-) 15:30 17:30(-) 19:30(-) | 15:30 | FIXABLE: every 480 7:30 (1 exact over the day) |
| 100 | 100 Měřín | 120 | Brno, ÚAN Zvonařka → náměstí | EMPTY | hand | 12:55 14:55 16:55(-) 18:55(-) | 12:55 13:55 14:55 17:25 | FIXABLE: every 480 1:25 4:55 5:55 6:55 (4 exact over the day) |
| 100 | 100 Měřín | 120 | Měřín, náměstí → ÚAN Zvonařka | EMPTY | hand | 12:43 14:43 16:43(-) 18:43(-) | 12:43 13:43 14:43 15:43 | FIXABLE: every 480 4:43 5:43 6:43 7:43 (4 exact over the day) |
| 100 | 100 rychlík | 60 | Jihlava, autobusové nádraží → ÚAN Zvonařka | EMPTY | hand | 12:30(-) 13:30 14:30 15:30 16:30 17:30(-) 18:30(-) 19:30(-) | 13:30 14:30 15:30 16:30 | FIXABLE: every 480 0:30 5:30 6:30 7:30 (7 exact over the day) |
| 100 | 100 rychlík | 60 | Brno, ÚAN Zvonařka → autobusové nádraží | EMPTY | hand | 12:03(-) 13:03 14:03 15:03 16:03 17:03 18:03 19:03(-) | 13:05 14:05 15:05 16:05 17:05 18:05 | FIXABLE: every 480 0:05 1:05 2:05 5:05 6:05 7:05 (7 exact over the day) |

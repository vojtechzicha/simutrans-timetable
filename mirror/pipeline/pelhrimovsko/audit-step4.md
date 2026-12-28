# Step 4 audit, ODIS regional sheets

Timed legs: 119; ok 71, EMPTY 37, MORE 0, FEWER 11; failing legs FIXABLE 40, IRREGULAR 8. (-) = window slot without a real departure within 3 min.

## pelhrimovsko: 119 timed legs, 71 ok, 37 EMPTY, 0 MORE, 11 FEWER (0 auto, 119 hand); failing: 40 FIXABLE, 8 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 355001 | 1 | 120 | Pelhřimov, silo → Táborská | EMPTY | hand | 12:40(-) 14:40 16:40(-) 18:40(-) | 14:00 14:40 15:45 16:15 16:35 | FIXABLE: every 480 0:15 0:35 6:00 6:40 7:45 (5 exact over the day) |
| 355001 | 1 | 120 | Pelhřimov, Táborská → silo | EMPTY | hand | 13:30(-) 15:30 17:30(-) 19:30(-) | 13:25 13:38 14:25 14:49 15:30 16:18 17:40 | FIXABLE: every 480 0:18 1:40 5:25 5:38 6:25 6:49 7:30 (7 exact over the day) |
| 355001 | 1 | 120 | Pelhřimov, silo → Starý Pelhřimov | EMPTY | hand | 13:45(-) 15:45 17:45(-) 19:45(-) | 14:20 15:45 | FIXABLE: every 480 6:20 7:45 (2 exact over the day) |
| 355001 | 1 | 120 | Pelhřimov, Starý Pelhřimov → silo | EMPTY | hand | 12:15(-) 14:15(-) 16:15 18:15(-) | 13:35 14:45 16:15 | FIXABLE: every 480 0:15 5:35 6:45 (3 exact over the day) |
| 355002 | 2 | 240 | Pelhřimov, silo → Táborská | EMPTY | hand | 14:15 18:15(-) | 13:00 14:15 | FIXABLE: every 480 5:00 6:15 (3 exact over the day) |
| 355002 | 2 | 240 | Pelhřimov, Táborská → silo | EMPTY | hand | 14:45(-) 18:45(-) |  | IRREGULAR |
| 355003 | 3 via nádraží | 180 | Pelhřimov, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:15(-) 13:50(-) 16:15 16:50 19:15(-) 19:50(-) | 14:05 16:15 16:50 18:25 | FIXABLE: every 480 0:15 0:50 2:25 6:05 (5 exact over the day) |
| 355003 | 3 via Pod Floriánem | 240 | Pelhřimov, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:57 15:45 16:57 19:45(-) | 12:05 12:57 14:55 15:15 15:45 16:57 17:30 | FIXABLE: every 480 0:57 1:30 4:05 4:57 6:55 7:15 7:45 (7 exact over the day) |
| 250 | 250 Humpolec | 120 | Pelhřimov, autobusové nádraží → Poliklinika | FEWER | hand | 15:13 | 13:53 14:23 14:43 15:13 15:43 | FIXABLE: every 120 0:23 0:43 1:13 1:43 1:53 (14 exact over the day) |
| 250 | 250 Humpolec | 120 | Humpolec, Poliklinika → autobusové nádraží | FEWER | hand | 14:07 | 14:07 14:44 15:44 | FIXABLE: every 120 0:07 0:44 1:44 (15 exact over the day) |
| 254 | 254 | 480 | Dolní Město, pošta → autobusové nádraží | EMPTY | hand | 15:33 19:03(-) | 15:33 | FIXABLE: every 480 7:33 (1 exact over the day) |
| 256 | 256 | 120 | Humpolec, autobusové nádraží → Budíkov | EMPTY | hand | 14:25(-) | 13:55 14:55 | FIXABLE: every 90 1:25 (2 exact over the day) |
| 256 | 256 | 120 | Budíkov → obecní úřad | EMPTY | hand | 14:54(-) | 14:39 | FIXABLE: every 120 0:39 (4 exact over the day) |
| 256 | 256 | 120 | Senožaty, obecní úřad → pošta | EMPTY | hand | 15:32(-) | 15:27 | FIXABLE: every 480 7:27 (1 exact over the day) |
| 259 | 259 | 240 | Humpolec, autobusové nádraží → autobusové nádraží | FEWER | hand |  | 14:32 15:32 | FIXABLE: every 60 :32 (7 exact over the day) |
| 270 | 270 | 240 | Světlá nad Sázavou, železniční stanice → autobusové nádraží | EMPTY | hand | 15:01(-) | 14:51 15:51 | FIXABLE: every 60 :51 (6 exact over the day) |
| 270 | 270 Lesná | 240 | Pacov, autobusové nádraží → železniční stanice | EMPTY | hand | 15:50(-) | 14:30 15:30 | FIXABLE: every 60 :30 (9 exact over the day) |
| 270 | 270 Lesná | 240 | Světlá nad Sázavou, železniční stanice → autobusové nádraží | FEWER | hand |  | 14:51 15:51 | FIXABLE: every 60 :51 (8 exact over the day) |
| 305 | 305 | 120 | Pacov, autobusové nádraží → náměstí | EMPTY | hand | 17:18(-) |  | IRREGULAR |
| 258 | 258 | 120 | Pelhřimov, autobusové nádraží → Lhotice | EMPTY | hand | 16:37(-) |  | IRREGULAR |
| 280 | 280 Nová Cerekev | 480 | Pelhřimov, autobusové nádraží → náměstí | FEWER | hand | 13:38 15:38 | 12:38 13:38 14:38 15:38 16:38 18:38 | FIXABLE: every 360 0:38 1:38 2:38 3:38 4:38 (9 exact over the day) |
| 280 | 280 Nová Cerekev | 480 | Nová Cerekev, náměstí → autobusové nádraží | FEWER | hand | 14:00 16:00 | 13:00 14:00 15:00 16:00 17:00 | FIXABLE: every 480 0:00 1:00 5:00 6:00 7:00 (8 exact over the day) |
| 304 | 304 | 120 | Černovice, náměstí → strojírny | EMPTY | hand | 17:25(-) |  | IRREGULAR |
| 281 | 281 + 287 | 120 | Pelhřimov, autobusové nádraží → Mnich | EMPTY | hand | 15:01(-) | 14:57 | FIXABLE: every 120 0:57 (3 exact over the day) |
| 281 | 281 + 287 | 120 | Mnich → autobusové nádraží | EMPTY | hand | 16:01(-) | 15:05 16:05 | FIXABLE: every 60 :05 (9 exact over the day) |
| 281 | 281 Libkova Voda | 480 | Pelhřimov, autobusové nádraží → Libkova Voda | EMPTY | hand | 13:40 14:40(-) 15:40 | 13:40 14:57 15:40 16:57 | FIXABLE: every 360 1:40 2:57 3:40 4:57 (5 exact over the day) |
| 281 | 281 Libkova Voda | 480 | Libkova Voda → autobusové nádraží | EMPTY | hand | 14:07 15:01(-) 16:01 | 14:07 16:01 | FIXABLE: every 480 0:01 6:07 (2 exact over the day) |
| 287 | 287 | 480 | Mnich → železniční stanice | FEWER | hand | 15:05 | 12:05 14:05 15:05 16:05 18:05 | FIXABLE: every 240 0:05 2:05 3:05 (8 exact over the day) |
| 285 | 285 | 120 | Kamenice nad Lipou, autobusové nádraží → náměstí | EMPTY | hand | 17:21(-) |  | IRREGULAR |
| 286 | 286 | 480 | Kamenice nad Lipou, železniční stanice → náměstí | EMPTY | hand | 14:17 16:17 19:42(-) | 14:17 16:17 | FIXABLE: every 480 0:17 6:17 (2 exact over the day) |
| 286 | 286 | 480 | Černovice, náměstí → železniční stanice | EMPTY | hand | 12:20(-) 15:12 17:00(-) | 15:12 | FIXABLE: every 480 7:12 (1 exact over the day) |
| 924 | 924 14:18 | 480 | Kamenice nad Lipou, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:50(-) |  | IRREGULAR |
| 292 | 292 | 120 | Kamenice nad Lipou, železniční stanice → železniční stanice | EMPTY | hand | 16:27(-) |  | IRREGULAR |
| 310 | 310 | 60 | Horní Cerekev, náměstí → železniční stanice | EMPTY | hand | 16:25(-) 17:25 | 17:25 | FIXABLE: every 120 1:25 (7 exact over the day) |
| 310 | 310 | 60 | Kamenice nad Lipou, železniční stanice → náměstí | EMPTY | hand | 15:37(-) 16:37(-) | 15:47 | FIXABLE: every 120 1:47 (7 exact over the day) |
| 905 | 905 Nová Včelnice | 60 | Jindřichův Hradec, Pravdova → náměstí | EMPTY | hand | 16:27(-) 17:27 | 16:12 16:32 17:07 17:27 | FIXABLE: every 120 0:12 0:32 1:07 1:27 (14 exact over the day) |
| 905 | 905 Nová Včelnice | 60 | Nová Včelnice, náměstí → Pravdova | FEWER | hand | 16:02 17:02 | 16:02 16:32 17:02 17:22 | FIXABLE: every 120 0:02 0:32 1:02 1:22 (22 exact over the day) |
| 290 | 290 | 120 | Pelhřimov, autobusové nádraží → autobusové nádraží | EMPTY | hand | 16:34(-) |  | IRREGULAR |
| 928 | 928 Kamenný Malíkov | 480 | Nová Včelnice, TEBO a.s. → TEBO a.s. | FEWER | hand | 12:53 | 12:53 14:38 16:38 | FIXABLE: every 480 0:38 4:53 6:38 (3 exact over the day) |
| 300 | 300 | 60 | Pacov, autobusové nádraží → autobusové nádraží | EMPTY | hand | 14:47(-) 15:47 | 15:47 | FIXABLE: every 480 7:47 (1 exact over the day) |
| 300 | 300 rychlík | 120 | Jihlava, autobusové nádraží → autobusové nádraží | FEWER | hand | 15:10 | 14:10 14:40 15:10 15:40 | FIXABLE: every 30 :10 (19 exact over the day) |
| 300 | 300 rychlík | 120 | Pelhřimov, autobusové nádraží → autobusové nádraží | FEWER | hand | 14:04 | 14:04 14:34 15:34 | FIXABLE: every 120 0:04 0:34 1:34 (13 exact over the day) |
| 321 | 321 | 480 | Nový Rychnov → autobusové nádraží | EMPTY | hand | 12:55 14:55 16:25(-) | 12:55 14:55 | FIXABLE: every 480 4:55 6:55 (2 exact over the day) |
| 323 | 323 | 480 | Horní Cerekev, náměstí → Nový Rychnov | EMPTY | hand | 12:40 15:15 16:15(-) | 12:40 15:15 | FIXABLE: every 480 4:40 7:15 (2 exact over the day) |
| 323 | 323 | 480 | Nový Rychnov → náměstí | EMPTY | hand | 12:25 14:28(-) 15:30 | 12:25 15:30 | FIXABLE: every 480 4:25 7:30 (2 exact over the day) |
| 324 | 324 | 480 | Horní Cerekev, železniční stanice → autobusové nádraží | EMPTY | hand | 13:32 15:32 18:32(-) | 13:32 15:32 | FIXABLE: every 480 5:32 7:32 (2 exact over the day) |
| 325 | 325 | 480 | Horní Cerekev, náměstí → autobusové nádraží | EMPTY | hand | 15:59 17:05(-) | 15:59 | FIXABLE: every 480 7:59 (1 exact over the day) |
| 326 | 326 | 480 | Žirov → autobusové nádraží | EMPTY | hand | 15:15 17:05(-) | 15:15 | FIXABLE: every 480 7:15 (1 exact over the day) |

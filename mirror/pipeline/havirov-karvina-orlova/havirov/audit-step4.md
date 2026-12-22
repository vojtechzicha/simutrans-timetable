# Step 4 audit, ODIS regional sheets

Timed legs: 54; ok 36, EMPTY 16, MORE 1, FEWER 1; failing legs FIXABLE 17, IRREGULAR 1. (-) = window slot without a real departure within 3 min.

## havirov-karvina-orlova/havirov: 54 timed legs, 36 ok, 16 EMPTY, 1 MORE, 1 FEWER (0 auto, 54 hand); failing: 17 FIXABLE, 1 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 402 | 402 Stonava | 480 | Havířov, Šumbark, točna Lidická → sídliště Nový svět | EMPTY | hand | 12:23 12:53 19:23(-) | 12:23 12:53 | FIXABLE: every 480 4:23 4:53 (2 exact over the day) |
| 403 | 403 | 30 | Havířov, Podlesí, autobusové nádraží → Březiny | EMPTY | hand | 14:16 14:46 15:16 15:46 16:16 16:46(-) 17:16 17:46(-) | 14:16 14:46 15:16 15:46 16:16 17:16 | FIXABLE: every 180 0:16 0:46 1:16 2:16 2:46 (20 exact over the day) |
| 404 | 404 | 15 | Havířov, Podlesí, autobusové nádraží → točna Lidická | MORE | hand | 14:12 14:27 14:42 14:57 15:12 15:27 15:42 15:57 16:12 16:27 16:42 16:57 17:12 17:27(-) 17:42(-) 17:57(-) | 14:12 14:27 14:42 14:57 15:12 15:27 15:42 15:57 16:12 16:27 16:42 16:57 17:12 17:35 | FIXABLE: every 120 0:12 0:27 0:42 0:57 1:12 1:27 1:42 (39 exact over the day) |
| 405 | 405 | 60 | Havířov, Podlesí, lesopark → točna 2. etapa | EMPTY | hand | 14:22(-) 15:22 16:22 17:22 | 14:18 15:22 16:22 17:24 | FIXABLE: every 240 0:22 1:24 2:18 3:22 (7 exact over the day) |
| 405 | 405 Podlesí | 480 | Havířov, Šumbark, točna 2. etapa → autobusové nádraží | EMPTY | hand | 12:05(-) 19:07 | 18:36 19:07 | FIXABLE: every 480 2:36 3:07 (2 exact over the day) |
| 409 | 409 | 480 | Havířov, Šumbark, točna Petřvaldská → autobusové nádraží | EMPTY | hand | 16:52(-) 17:52 18:52 | 17:52 18:52 | FIXABLE: every 480 1:52 2:52 (4 exact over the day) |
| 410 | 410 | 60 | Havířov, Šumbark, točna Lidická → točna Josefa Kotase | EMPTY | hand | 14:09(-) 15:09 16:09 17:09 | 15:09 16:09 17:09 17:58 | FIXABLE: every 240 0:09 1:09 1:58 3:09 (9 exact over the day) |
| 410 | 410 Podlesí | 60 | Havířov, Podlesí, Těšínská → točna Josefa Kotase | EMPTY | hand | 12:12(-) 13:12 14:12 15:12 | 12:05 13:10 14:10 15:15 | FIXABLE: every 360 0:05 1:10 2:10 3:15 (6 exact over the day) |
| 410 | 410 Podlesí | 60 | Havířov, Dolní Datyně, točna Josefa Kotase → autobusové nádraží | EMPTY | hand | 12:38(-) 13:38 14:38(-) 15:38(-) | 13:35 15:32 | FIXABLE: every 480 5:35 7:32 (2 exact over the day) |
| 410 | 410 pošta | 480 | Havířov, Dolní Datyně, točna Josefa Kotase → točna Lidická | EMPTY | hand | 15:06(-) |  | IRREGULAR |
| 411 | 411 | 480 | Horní Bludovice, Adámek → autobusové nádraží | EMPTY | hand | 12:21(-) 14:38 15:33 17:21 | 12:16 14:38 15:33 17:21 | FIXABLE: every 480 1:21 4:16 6:38 7:33 (4 exact over the day) |
| 417 | 417 | 60 | Havířov, Šumbark, točna Petřvaldská → obecní úřad | EMPTY | hand | 13:01(-) 14:01 15:01 16:01 | 12:56 14:01 15:01 16:01 | FIXABLE: every 360 0:56 2:01 3:01 4:01 (7 exact over the day) |
| 417 | 417 Podlesí | 480 | Těrlicko, obecní úřad → autobusové nádraží | FEWER | hand | 15:00 16:00 19:48 | 15:00 16:00 17:51 18:51 19:48 | FIXABLE: every 480 0:00 1:51 2:51 3:48 7:00 (5 exact over the day) |
| 418 | 418 | 90 | Havířov, Město, železniční stanice → autobusové nádraží | EMPTY | hand | 12:15(-) 13:45(-) 15:15 16:45(-) 18:15(-) | 12:45 13:30 15:15 16:50 18:10 | FIXABLE: every 480 0:50 2:10 4:45 5:30 7:15 (6 exact over the day) |
| 418 | 418 | 90 | Havířov, Podlesí, autobusové nádraží → železniční stanice | EMPTY | hand | 12:55(-) 14:25(-) 15:55(-) 17:25(-) 18:55(-) | 14:18 19:29 | FIXABLE: every 480 3:29 6:18 (2 exact over the day) |
| 419 | 419 | 60 | Havířov, Šumbark, točna 2. etapa → obchodní dům | EMPTY | hand | 12:15 13:15 14:15(-) 15:15(-) 16:15(-) | 12:15 13:15 14:10 15:30 16:20 | FIXABLE: every 480 0:20 4:15 5:15 6:10 7:30 (5 exact over the day) |
| 419 | 419 | 60 | Havířov, Město, obchodní dům → točna 2. etapa | EMPTY | hand | 12:50(-) 13:50 14:50 15:50 16:50(-) | 12:30 13:50 14:50 15:50 17:00 | FIXABLE: every 360 0:30 1:50 2:50 3:50 5:00 (7 exact over the day) |
| 420 | 420 | 480 | Těrlicko, Zelené Město U Goduly → autobusové nádraží | EMPTY | hand | 13:03 15:38 17:57(-) | 13:03 15:38 | FIXABLE: every 480 5:03 7:38 (2 exact over the day) |

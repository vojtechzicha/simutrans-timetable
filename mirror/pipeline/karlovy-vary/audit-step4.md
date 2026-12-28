# Step 4 audit, ODIS regional sheets

Timed legs: 50; ok 23, EMPTY 25, MORE 0, FEWER 2; failing legs FIXABLE 25, IRREGULAR 2. (-) = window slot without a real departure within 3 min.

## karlovy-vary: 50 timed legs, 23 ok, 25 EMPTY, 0 MORE, 2 FEWER (0 auto, 50 hand); failing: 25 FIXABLE, 2 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 425001 | 1 + 16 | 72 | Karlovy Vary, Lázně III → Globus | EMPTY | hand | 14:01 15:13(-) 16:25 | 14:01 15:18 16:25 | FIXABLE: every 144 0:54 2:01 (3 exact over the day) |
| 425001 | 1 + 16 | 72 | Jenišov, Pod Vrchem → Globus | EMPTY | hand | 14:37(-) 15:49(-) | 15:01 | FIXABLE: every 480 7:01 (1 exact over the day) |
| 425001 | 1 Tašovice | 72 | Karlovy Vary, Lázně III → Globus | EMPTY | hand | 14:25 15:37 16:49(-) | 14:25 15:37 | FIXABLE: every 480 6:25 7:37 (2 exact over the day) |
| 425001 | 1 Tašovice | 72 | Jenišov, Globus → Lázně III | EMPTY | hand | 15:04(-) 16:16 | 16:16 | FIXABLE: every 480 0:16 (1 exact over the day) |
| 425001 | 1 Jenišov | 72 | Jenišov → Lázně III | EMPTY | hand | 14:12(-) 15:24(-) 16:36(-) | 14:35 15:47 16:59 | FIXABLE: every 180 0:47 1:59 2:35 (4 exact over the day) |
| 425004 | 4 | 60 | Karlovy Vary, Lázně III → Křižíkova | EMPTY | hand | 15:30 16:30(-) 17:30 | 15:30 17:30 | FIXABLE: every 180 0:30 2:30 (3 exact over the day) |
| 425004 | 4 | 60 | Karlovy Vary, Křižíkova → Lázně III | EMPTY | hand | 15:07 16:07(-) 17:07 18:07(-) | 15:10 17:07 18:12 | FIXABLE: every 480 1:07 2:12 7:10 (3 exact over the day) |
| 425019 | 19 | 24 | Karlovy Vary, Garáže MHD → u Kovárny | EMPTY | hand | 14:00 14:24(-) 14:48(-) 15:12(-) 15:36(-) | 14:02 | FIXABLE: every 480 6:02 (1 exact over the day) |
| 425019 | 19 | 24 | Otovice, u Kovárny → Garáže MHD | EMPTY | hand | 14:22 14:46(-) 15:10(-) 15:34(-) 15:58(-) | 14:23 | FIXABLE: every 144 2:23 (2 exact over the day) |
| 425019 | 19 Sedlec | 480 | Otovice, u Kovárny → Tržnice | EMPTY | hand | 18:30(-) | 13:55 14:23 18:26 | FIXABLE: every 480 2:26 5:55 6:23 (3 exact over the day) |
| 425019 | 19 Sedlec | 480 | Karlovy Vary, Tržnice → pošta | EMPTY | hand | 14:42(-) |  | IRREGULAR |
| 425019 | 19 Sedlec | 480 | Otovice, pošta → Garáže MHD | EMPTY | hand | 14:56(-) | 12:26 12:56 13:26 15:08 15:30 16:21 16:47 17:14 17:47 19:33 | FIXABLE: every 288 0:21 0:44 1:06 1:57 2:23 2:50 3:20 (8 exact over the day) |
| 425006 | 6 | 72 | Karlovy Vary, Stará Kysibelská → Doubí | EMPTY | hand | 15:21(-) 16:09(-) 16:33 | 15:45 16:33 | FIXABLE: every 180 0:45 1:33 (4 exact over the day) |
| 425010 | 10 | 72 | Karlovy Vary, Stará Kysibelská → Doubí | EMPTY | hand | 14:33(-) 15:45(-) 16:57(-) | 14:09 14:57 | FIXABLE: every 180 2:57 (2 exact over the day) |
| 425010 | 10 | 72 | Karlovy Vary, Doubí → Stará Kysibelská | EMPTY | hand | 15:03 16:15(-) 17:27(-) | 15:01 16:10 17:05 | FIXABLE: every 480 0:10 1:05 7:01 (4 exact over the day) |
| 425008 | 8 | 120 | Karlovy Vary, Tržnice → Letiště | EMPTY | hand | 13:38(-) 15:38 17:38 | 13:43 15:38 17:38 | FIXABLE: every 480 1:38 5:43 7:38 (3 exact over the day) |
| 425008 | 8 | 120 | Karlovy Vary, Letiště → Tržnice | EMPTY | hand | 14:04(-) 16:04 18:04 | 14:08 16:03 18:03 | FIXABLE: every 480 0:03 2:03 6:08 (3 exact over the day) |
| 425012 | 12 | 24 | Karlovy Vary, terminál → Čankovská | EMPTY | hand | 15:21(-) 15:45 16:09 16:33(-) 16:57(-) | 15:46 16:09 | FIXABLE: every 96 0:09 1:22 (3 exact over the day) |
| 425012 | 12 | 24 | Karlovy Vary, Čankovská → terminál | EMPTY | hand | 15:12 15:36 16:00(-) 16:24 16:48(-) | 15:10 15:34 16:22 16:57 | FIXABLE: every 144 0:09 0:46 1:10 1:58 (5 exact over the day) |
| 425013 | 13 | 72 | Karlovy Vary, Lanovka Imperial → sídliště | FEWER | hand | 14:56 | 14:08 14:56 15:20 15:44 | FIXABLE: every 24 :08 (9 exact over the day) |
| 425013 | 13 Letná | 72 | Karlovy Vary, Lanovka Imperial → Letná - Dykova | EMPTY | hand | 14:32 15:44(-) | 14:32 | FIXABLE: every 120 0:32 (2 exact over the day) |
| 425013 | 13 + 11 | 72 | Karlovy Vary, Stará Role, sídliště → Horní nádraží | FEWER | hand | 14:40 15:52 | 14:16 14:40 15:28 15:52 | FIXABLE: every 24 :16 (8 exact over the day) |
| 425013 | 13 + 11 | 72 | Karlovy Vary, Divadelní náměstí → Lanovka Imperial | EMPTY | hand | 14:01(-) 15:13 | 14:25 15:13 | FIXABLE: every 48 :01 (2 exact over the day) |
| 425016 | 16 | 480 | Hory, restaurace → Tržnice | EMPTY | hand | 15:16(-) |  | IRREGULAR |
| 425022 | 22 | 60 | Karlovy Vary, Tržnice → restaurace | EMPTY | hand | 14:47(-) 15:47(-) 16:47 | 14:42 16:47 | FIXABLE: every 240 0:47 2:42 (2 exact over the day) |
| 425017 | 17 | 40 | Karlovy Vary, terminál → Dalovice | EMPTY | hand | 14:24(-) 15:04 15:44(-) 16:24(-) | 15:04 16:28 | FIXABLE: every 288 0:40 2:04 (3 exact over the day) |
| 425017 | 17 | 40 | Dalovice → terminál | EMPTY | hand | 14:06(-) 14:46 15:26(-) 16:06 16:46(-) | 14:47 16:09 | FIXABLE: every 144 0:23 1:45 (2 exact over the day) |

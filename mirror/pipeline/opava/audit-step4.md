# Step 4 audit, ODIS regional sheets

Timed legs: 40; ok 18, EMPTY 19, MORE 0, FEWER 3; failing legs FIXABLE 18, IRREGULAR 4. (-) = window slot without a real departure within 3 min.

## opava: 40 timed legs, 18 ok, 19 EMPTY, 0 MORE, 3 FEWER (0 auto, 40 hand); failing: 18 FIXABLE, 4 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 211 | 211 | 60 | Opava, Praskova → Podvihov Na Nové | EMPTY | hand | 16:27(-) 17:27 | 17:28 | FIXABLE: every 240 1:28 (1 exact over the day) |
| 211 | 211 špička | 480 | Opava, Praskova → Podvihov Na Nové | FEWER | hand | 14:45 | 12:19 13:27 14:28 14:45 15:27 16:26 17:28 18:43 | FIXABLE: every 480 0:26 1:28 2:43 4:19 5:27 6:28 6:45 7:27 (8 exact over the day) |
| 212 | 212 | 40 | Opava, Divadlo → Vlaštovičky | EMPTY | hand | 15:34 16:14(-) 16:54(-) | 15:37 16:02 | FIXABLE: every 90 1:02 (2 exact over the day) |
| 212 | 212 | 40 | Opava, Vlaštovičky → Divadlo | EMPTY | hand | 15:46(-) 16:26 17:06(-) | 16:27 16:39 | FIXABLE: every 96 0:27 0:39 (3 exact over the day) |
| 214 | 214 | 480 | Opava, Komárov, TEVA 2 → Praskova | EMPTY | hand | 14:15(-) |  | IRREGULAR |
| 215 | 215 | 40 | Opava, Liliová → Globus | EMPTY | hand | 16:06(-) 16:46 17:26(-) | 16:45 | FIXABLE: every 480 0:45 (1 exact over the day) |
| 215 | 215 | 40 | Opava, Globus → Liliová | EMPTY | hand | 15:36(-) 16:16 16:56(-) | 16:14 | FIXABLE: every 160 0:14 (2 exact over the day) |
| 216 | 216 | 30 | Opava, Dolní náměstí → Držkovice | EMPTY | hand | 14:27(-) 14:57(-) 15:27(-) 15:57(-) |  | IRREGULAR |
| 216 | 216 | 30 | Opava, Vávrovice, Držkovice → Dolní náměstí | EMPTY | hand | 14:02 14:32(-) 15:02 15:32(-) | 14:00 14:26 15:01 15:24 | FIXABLE: every 180 0:01 0:24 2:00 2:26 (5 exact over the day) |
| 217 | 217 | 60 | Opava, Koupaliště → Slavkov | EMPTY | hand | 15:04(-) 16:04(-) |  | IRREGULAR |
| 217 | 217 | 60 | Slavkov → Koupaliště | EMPTY | hand | 15:25(-) 16:25 | 16:28 | FIXABLE: every 480 0:28 (1 exact over the day) |
| 217 | 217 Divadlo | 480 | Opava, Divadlo → Slavkov | FEWER | hand | 12:44 14:38 15:43 | 12:10 12:44 13:57 14:38 15:43 16:13 17:10 18:10 19:10 | FIXABLE: every 480 0:13 1:10 2:10 3:10 4:10 4:44 5:57 6:38 (12 exact over the day) |
| 217 | 217 Divadlo | 480 | Slavkov → Divadlo | FEWER | hand | 13:00 14:53 15:58 | 12:25 13:00 14:53 15:25 15:58 16:28 17:25 18:25 19:25 | FIXABLE: every 480 0:28 1:25 2:25 3:25 4:25 5:00 6:53 7:25 (12 exact over the day) |
| 217 | 217 Otice | 480 | Opava, Divadlo → Slavkov | EMPTY | hand | 15:25(-) | 15:10 | FIXABLE: every 480 7:10 (2 exact over the day) |
| 218 | 218 | 40 | Opava, Koupaliště → Chvalíkovice | EMPTY | hand | 15:51(-) 16:31(-) 17:11 | 15:38 16:19 17:10 | FIXABLE: every 120 0:19 1:10 1:38 (3 exact over the day) |
| 218 | 218 | 40 | Chvalíkovice → Koupaliště | EMPTY | hand | 15:49 16:29(-) 17:09(-) | 15:46 16:10 | FIXABLE: every 180 0:46 1:10 (2 exact over the day) |
| 218 | 218 Dolní náměstí | 80 | Opava, Koupaliště → Dolní náměstí | EMPTY | hand | 15:31(-) 16:51(-) | 15:38 16:19 16:39 17:10 17:29 | FIXABLE: every 90 0:09 0:38 0:59 1:19 (6 exact over the day) |
| 218 | 218 Dolní náměstí | 80 | Opava, Dolní náměstí → Koupaliště | EMPTY | hand | 15:50(-) 17:10(-) | 15:40 16:07 16:31 16:54 | FIXABLE: every 90 0:01 0:24 0:40 1:07 (6 exact over the day) |
| 219 | 219 | 30 | Opava, Malé Hoštice → kaple | EMPTY | hand | 15:46 16:16 16:46(-) 17:16(-) | 15:46 16:16 16:42 17:12 | FIXABLE: every 120 0:16 0:42 1:12 1:46 (7 exact over the day) |
| 219 | 219 | 30 | Otice, kaple → Malé Hoštice | EMPTY | hand | 15:42 16:12 16:42 17:12(-) | 15:42 16:12 16:42 17:08 | FIXABLE: every 120 0:12 0:42 1:08 1:42 (10 exact over the day) |
| 222 | 222 | 480 | Opava, Podvihov Na Nové → škola | EMPTY | hand | 13:48 15:00(-) | 13:48 | FIXABLE: every 480 5:48 (1 exact over the day) |
| 223 | 223 | 480 | Opava, Praskova → TEVA 2 | EMPTY | hand | 13:27(-) |  | IRREGULAR |

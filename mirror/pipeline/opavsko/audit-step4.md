# Step 4 audit, ODIS regional sheets

Timed legs: 171; ok 78, EMPTY 69, MORE 0, FEWER 24; failing legs FIXABLE 77, IRREGULAR 16. (-) = window slot without a real departure within 3 min.

## opavsko: 171 timed legs, 78 ok, 69 EMPTY, 0 MORE, 24 FEWER (0 auto, 171 hand); failing: 77 FIXABLE, 16 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 075 | 075 | 20 | Hlučín, sídliště OKD → Studentská | FEWER | hand | 13:52 14:12 14:32 14:52 15:12 15:32 | 13:42 13:52 14:02 14:12 14:32 14:52 15:12 15:32 | FIXABLE: every 60 :02 :12 :32 :52 (32 exact over the day) |
| 232 | 232 | 480 | Vítkov, autobusová stanice → autobusová stanice | EMPTY | hand | 13:30(-) 14:00(-) |  | IRREGULAR |
| 232 | 232 | 480 | Odry, autobusová stanice → autobusová stanice | EMPTY | hand | 12:48(-) 14:37 | 14:37 | FIXABLE: every 480 6:37 (1 exact over the day) |
| 233 | 233 | 480 | Melč, střed → autobusová stanice | FEWER | hand | 13:00 14:01 15:45 | 13:00 14:01 15:02 15:45 19:15 | FIXABLE: every 480 3:15 5:00 6:01 7:02 7:45 (5 exact over the day) |
| 234 | 234 | 480 | Vítkov, autobusová stanice → škola | EMPTY | hand | 12:11(-) 14:45 16:20(-) | 14:45 | FIXABLE: every 480 6:45 (1 exact over the day) |
| 234 | 234 + 261 | 480 | Březová, škola → železniční stanice | FEWER | hand | 13:14 | 12:49 13:14 13:49 14:59 16:09 16:59 19:49 | FIXABLE: every 480 0:09 0:59 3:49 4:49 5:14 5:49 6:59 (7 exact over the day) |
| 234 | 234 + 261 | 480 | Fulnek, železniční stanice → škola | EMPTY | hand | 13:35(-) | 12:18 14:58 16:58 18:58 | FIXABLE: every 480 0:58 2:58 4:18 6:58 (4 exact over the day) |
| 234 | 234 + 261 | 480 | Březová, škola → autobusová stanice | EMPTY | hand | 14:00(-) |  | IRREGULAR |
| 235 | 235 | 80 | Vítkov, autobusová stanice → autobusová stanice | EMPTY | hand | 15:45 17:05(-) | 15:45 16:55 | FIXABLE: every 160 0:55 2:25 (3 exact over the day) |
| 236 | 236 | 80 | Vítkov, autobusová stanice → autobusová stanice | EMPTY | hand | 16:15(-) | 16:20 17:25 | FIXABLE: every 90 1:20 (4 exact over the day) |
| 236 | 236 | 80 | Budišov n.Bud., autobusová stanice → autobusová stanice | EMPTY | hand | 15:30(-) 16:50 | 15:40 16:50 | FIXABLE: every 160 0:50 2:20 (4 exact over the day) |
| 236 | 236 Podlesí | 480 | Budišov n.Bud., Podlesí, točna → autobusová stanice | EMPTY | hand | 13:06 15:31(-) | 13:06 | FIXABLE: every 480 5:06 (1 exact over the day) |
| 236 | 236 + 237 | 480 | Dvorce, náměstí → autobusová stanice | FEWER | hand | 17:13 | 12:35 15:20 17:13 | FIXABLE: every 480 1:13 4:35 7:20 (3 exact over the day) |
| 237 | 237 Dvorce | 480 | Budišov n.Bud., autobusová stanice → náměstí | EMPTY | hand | 14:57 19:57(-) | 14:57 16:17 | FIXABLE: every 480 0:17 6:57 (2 exact over the day) |
| 238 | 238 | 90 | Vítkov, autobusová stanice → autobusová stanice | EMPTY | hand | 14:20(-) | 15:23 | FIXABLE: every 480 7:23 (1 exact over the day) |
| 238 | 238 | 90 | Odry, autobusová stanice → autobusová stanice | EMPTY | hand | 15:03(-) | 13:40 14:40 | FIXABLE: every 90 1:10 (2 exact over the day) |
| 238 | 238 + 235 | 480 | Odry, autobusová stanice → restaurace | FEWER | hand | 15:10 | 13:40 15:10 16:10 | FIXABLE: every 480 0:10 5:40 7:10 (3 exact over the day) |
| 240 | 240 | 80 | Opava, Bílovecká TQM → autobusová stanice | EMPTY | hand | 14:45(-) | 14:06 14:58 | FIXABLE: every 96 0:34 (2 exact over the day) |
| 240 | 240 + 233 | 480 | Opava, Bílovecká TQM → střed | FEWER | hand | 14:24 | 14:06 14:24 14:58 16:34 | FIXABLE: every 480 0:34 6:06 6:24 6:58 (4 exact over the day) |
| 240 | 240 + 233 | 480 | Vítkov, autobusová stanice → střed | FEWER | hand | 18:35 | 12:00 14:45 16:15 18:35 | FIXABLE: every 480 0:15 2:35 4:00 6:45 (4 exact over the day) |
| 241 | 241 | 80 | Opava, Bílovecká TQM → autobusová stanice | EMPTY | hand | 14:13 15:33(-) | 14:14 | FIXABLE: every 480 6:14 (1 exact over the day) |
| 241 | 241 Lipina | 480 | Štáblovice, Lipina, střed → Bílovecká TQM | EMPTY | hand | 15:01 16:34(-) | 15:01 | FIXABLE: every 480 7:01 (1 exact over the day) |
| 242 | 242 | 60 | Opava, Bílovecká TQM → autobusová stanice | FEWER | hand | 14:33 15:33 | 14:35 14:45 15:30 16:25 | FIXABLE: every 360 2:35 2:45 3:30 4:25 (5 exact over the day) |
| 243 | 243 | 480 | Budišov n.Bud., autobusová stanice → Bílovecká TQM | EMPTY | hand | 12:10 14:35(-) | 12:10 | FIXABLE: every 480 4:10 (1 exact over the day) |
| 244 | 244 | 480 | Opava, Východní nádraží → továrna | EMPTY | hand | 12:54(-) |  | IRREGULAR |
| 245 | 245 + 262 | 480 | Hradec n.Moravicí, Benkovice, střed → továrna | FEWER | hand | 14:05 | 14:05 14:35 15:55 | FIXABLE: every 480 6:05 6:35 7:55 (3 exact over the day) |
| 246 | 246 | 60 | Opava, Bílovecká TQM → točna | EMPTY | hand | 13:33(-) 14:33(-) | 13:20 14:43 | FIXABLE: every 80 0:00 (2 exact over the day) |
| 246 | 246 | 60 | Jakartovice, Hoř.Kunčice, točna → Bílovecká TQM | EMPTY | hand | 13:35(-) 14:35 | 14:35 | FIXABLE: every 480 6:35 (1 exact over the day) |
| 246 | 246 Dolní Životice | 480 | Opava, Bílovecká TQM → hor.konec | FEWER | hand | 13:18 14:18 | 12:50 13:18 14:18 14:49 15:51 16:30 18:35 19:23 | FIXABLE: every 480 0:30 2:35 3:23 4:50 5:18 6:18 6:49 7:51 (9 exact over the day) |
| 246 | 246 Dolní Životice | 480 | Dolní Životice, hor.konec → Bílovecká TQM | FEWER | hand | 13:47 14:47 | 13:47 14:47 16:08 18:04 | FIXABLE: every 480 0:08 2:04 5:47 6:47 (4 exact over the day) |
| 247 | 247 | 480 | Opava, Bílovecká TQM → Proletář | EMPTY | hand | 15:00(-) 18:40 | 18:40 | FIXABLE: every 480 2:40 (1 exact over the day) |
| 247 | 247 | 480 | Kružberk, Proletář → Bílovecká TQM | EMPTY | hand | 12:25(-) 16:46(-) |  | IRREGULAR |
| 247 | 247 + 233 | 480 | Litultovice, točna → střed | FEWER | hand | 13:30 | 12:34 13:30 15:44 17:34 19:17 | FIXABLE: every 480 1:34 3:17 4:34 5:30 7:44 (5 exact over the day) |
| 247 | 247 + 233 | 480 | Moravice, střed → střed | FEWER | hand | 13:45 | 12:31 13:45 15:20 16:50 19:06 | FIXABLE: every 480 0:50 3:06 4:31 5:45 7:20 (5 exact over the day) |
| 247 | 247 + 233 | 480 | Opava, Bílovecká TQM → střed | EMPTY | hand | 19:55(-) | 15:00 17:00 18:40 | FIXABLE: every 480 1:00 2:40 7:00 (3 exact over the day) |
| 248 | 248 | 60 | Svobodné Heřmanice, rozcestí → Bílovecká TQM | EMPTY | hand | 13:47(-) 14:47 | 14:45 | FIXABLE: every 180 2:45 (2 exact over the day) |
| 248 | 248 + 249 Stěbořice | 480 | Stěbořice, Nový Dvůr, ARBORETUM → škola | FEWER | hand | 13:30 | 12:47 13:30 15:02 16:02 18:10 | FIXABLE: every 480 0:02 2:10 4:47 5:30 7:02 (5 exact over the day) |
| 248 | 248 + 249 Stěbořice | 480 | Stěbořice, škola → škola | FEWER | hand | 13:55 | 12:04 13:55 15:14 | FIXABLE: every 480 4:04 5:55 7:14 (3 exact over the day) |
| 249 | 249 | 90 | Opava, Bílovecká TQM → autobusová stanice | EMPTY | hand | 13:32(-) 15:02 | 15:02 | FIXABLE: every 480 7:02 (1 exact over the day) |
| 249 | 249 | 90 | Velké Heraltice, autobusová stanice → Bílovecká TQM | EMPTY | hand | 14:22(-) | 14:07 | FIXABLE: every 480 6:07 (1 exact over the day) |
| 249 | 249 + 260 školní | 480 | Neplachovice, škola → střed | FEWER | hand | 13:07 | 13:07 14:20 15:40 | FIXABLE: every 480 5:07 6:20 7:40 (3 exact over the day) |
| 251 | 251 | 60 | Opava, Bílovecká TQM → točna | EMPTY | hand | 15:33(-) 16:33 | 16:35 | FIXABLE: every 120 0:35 (4 exact over the day) |
| 252 | 252 + 255 | 120 | Opava, Bílovecká TQM → autobusová stanice | EMPTY | hand | 14:35(-) | 14:50 | FIXABLE: every 96 0:26 (1 exact over the day) |
| 252 | 252 + 255 | 120 | Chuchelná, rehabilitační ústav → autobusová stanice | EMPTY | hand | 13:48(-) | 14:18 | FIXABLE: every 120 0:18 (4 exact over the day) |
| 252 | 252 | 90 | Kobeřice, autobusová stanice → Bílovecká TQM | EMPTY | hand | 15:05(-) | 13:45 14:45 | FIXABLE: every 60 :45 (8 exact over the day) |
| 253 | 253 Vrbka | 80 | Opava, Bílovecká TQM → točna | EMPTY | hand | 14:20 15:40(-) | 14:20 15:20 | FIXABLE: every 60 :20 (4 exact over the day) |
| 253 | 253 Vrbka | 80 | Služovice, Vrbka, točna → Bílovecká TQM | EMPTY | hand | 15:04(-) | 15:00 | FIXABLE: every 480 7:00 (2 exact over the day) |
| 254 | 254 | 60 | Opava, Bílovecká TQM → rehabilitační ústav | EMPTY | hand | 15:28(-) 16:28 | 14:38 15:18 16:28 | FIXABLE: every 120 0:28 0:38 1:18 (5 exact over the day) |
| 254 | 254 | 60 | Chuchelná, rehabilitační ústav → Bílovecká TQM | EMPTY | hand | 14:30 15:30(-) | 14:30 | FIXABLE: every 180 2:30 (3 exact over the day) |
| 257 | 257 | 480 | Kravaře, Kouty, Olšinky → Bílovecká TQM | EMPTY | hand | 12:45 16:05(-) | 12:45 | FIXABLE: every 480 4:45 (1 exact over the day) |
| 257 | 257 + 285 + 270 | 480 | Opava, Bílovecká TQM → škola | FEWER | hand | 12:37 | 12:00 12:37 14:10 | FIXABLE: every 480 4:00 4:37 6:10 (3 exact over the day) |
| 257 | 257 + 285 + 270 | 480 | Ostrava, Poruba, Dílny DP Ostrava → restaurace | FEWER | hand | 15:49 | 13:09 14:09 15:09 15:49 | FIXABLE: every 360 1:09 2:09 3:09 3:49 (5 exact over the day) |
| 259 | 259 | 480 | Mladecko, točna → kostel | FEWER | hand | 13:15 | 12:25 13:15 15:23 | FIXABLE: every 480 4:25 5:15 7:23 (3 exact over the day) |
| 259 | 259 Hlavnice | 480 | Litultovice, kostel → střed | FEWER | hand | 12:44 | 12:44 13:25 15:35 | FIXABLE: every 480 4:44 5:25 7:35 (3 exact over the day) |
| 259 | 259 Hlavnice | 480 | Hlavnice, střed → točna | FEWER | hand | 12:51 | 12:51 13:52 15:06 | FIXABLE: every 480 4:51 5:52 7:06 (3 exact over the day) |
| 260 | 260 | 90 | Opava, Bílovecká TQM → autobusová stanice | EMPTY | hand | 13:52(-) 15:22(-) |  | IRREGULAR |
| 260 | 260 | 90 | Bruntál, autobusová stanice → Bílovecká TQM | EMPTY | hand | 13:50(-) 15:20(-) |  | IRREGULAR |
| 260 | 260 + 920 | 480 | Opava, Bílovecká TQM → železniční stanice | FEWER | hand | 15:06 | 12:10 15:06 18:37 | FIXABLE: every 480 2:37 4:10 7:06 (3 exact over the day) |
| 261 | 261 | 80 | Opava, Bílovecká TQM → autobusové nádraží | EMPTY | hand | 16:15(-) | 16:25 | FIXABLE: every 480 0:25 (1 exact over the day) |
| 261 | 261 | 80 | Nový Jičín, autobusové nádraží → Bílovecká TQM | EMPTY | hand | 16:15(-) | 16:35 | FIXABLE: every 120 0:35 (2 exact over the day) |
| 262 | 262 | 60 | Opava, Bílovecká TQM → železniční stanice | EMPTY | hand | 14:40 15:40(-) | 14:15 14:43 | FIXABLE: every 240 2:15 2:43 (3 exact over the day) |
| 262 | 262 | 60 | Bílovec, železniční stanice → Bílovecká TQM | EMPTY | hand | 14:22(-) 15:22(-) | 14:45 15:45 | FIXABLE: every 160 1:25 2:25 (3 exact over the day) |
| 263 | 263 | 90 | Opava, Bílovecká TQM → střed | EMPTY | hand | 16:44(-) |  | IRREGULAR |
| 263 | 263 | 90 | Těškovice, střed → Bílovecká TQM | EMPTY | hand | 16:35(-) |  | IRREGULAR |
| 264 | 264 | 480 | Těškovice, střed → Bílovecká TQM | EMPTY | hand | 13:30 15:30(-) 16:03 | 13:30 16:03 | FIXABLE: every 480 0:03 5:30 (2 exact over the day) |
| 264 | 264 Suché Lazce | 480 | Opava, Bílovecká TQM → střed | EMPTY | hand | 14:11(-) |  | IRREGULAR |
| 275 | 275 | 480 | Opava, Bílovecká TQM → autobusové nádraží | EMPTY | hand | 12:20 14:33 15:33(-) | 12:20 14:33 15:21 | FIXABLE: every 480 4:20 6:33 7:21 (3 exact over the day) |
| 275 | 275 | 480 | Hlučín, autobusové nádraží → Bílovecká TQM | EMPTY | hand | 12:47(-) 14:47 18:57(-) | 14:47 | FIXABLE: every 480 6:47 (2 exact over the day) |
| 678 | 678 | 80 | Ostrava, Svinov, nádraží → autobusová stanice | EMPTY | hand | 14:05(-) | 13:05 14:45 | FIXABLE: every 480 5:05 6:45 (2 exact over the day) |
| 678 | 678 | 80 | Vítkov, autobusová stanice → nádraží | EMPTY | hand | 13:01(-) 14:21(-) | 14:45 | FIXABLE: every 480 6:45 (1 exact over the day) |
| 678 | 678 Fulnek | 480 | Ostrava, Svinov, nádraží → náměstí | EMPTY | hand | 13:15(-) 15:55 | 13:05 14:15 14:45 15:25 15:55 16:35 18:55 | FIXABLE: every 480 0:35 2:55 5:05 6:15 6:45 7:25 7:55 (9 exact over the day) |
| 678 | 678 Fulnek | 480 | Fulnek, náměstí → nádraží | EMPTY | hand | 14:20 17:55(-) | 13:30 14:20 15:14 16:54 17:49 | FIXABLE: every 480 0:54 1:49 5:30 6:20 7:14 (5 exact over the day) |
| 920 | 920 | 90 | Ostrava, Svinov, nádraží → autobusová stanice | EMPTY | hand | 16:33(-) | 16:47 | FIXABLE: every 90 0:17 (3 exact over the day) |
| 920 | 920 | 90 | Rýmařov, autobusová stanice → nádraží | EMPTY | hand | 15:48(-) 17:18(-) | 15:32 | FIXABLE: every 120 1:32 (8 exact over the day) |
| 920 | 920 Šumperk | 480 | Ostrava, Svinov, nádraží → autobusová stanice | EMPTY | hand | 14:17 16:47 18:17(-) | 14:17 16:47 | FIXABLE: every 480 0:47 6:17 (3 exact over the day) |
| 281 | 281 Kobeřice | 120 | Ostrava, Mor.Ostrava, Muglinovská → autobusová stanice | FEWER | hand | 14:48 | 14:15 14:45 15:15 15:45 | FIXABLE: every 30 :15 (6 exact over the day) |
| 281 | 281 Kobeřice | 120 | Kobeřice, autobusová stanice → sad B.Němcové | EMPTY | hand | 15:47(-) | 14:11 15:16 | FIXABLE: every 120 0:11 1:16 (3 exact over the day) |
| 281 | 281 + 254 | 480 | Strahovice, kaple → náměstí | EMPTY | hand | 12:58(-) |  | IRREGULAR |
| 282 | 282 | 160 | Píšť, kostel → sad B.Němcové | EMPTY | hand | 13:15(-) |  | IRREGULAR |
| 282 | 282 Hlučín | 90 | Hlučín, autobusové nádraží → kostel | EMPTY | hand | 14:28(-) | 14:35 | FIXABLE: every 96 0:11 (1 exact over the day) |
| 282 | 282 Hlučín | 90 | Píšť, kostel → autobusové nádraží | EMPTY | hand | 13:55(-) |  | IRREGULAR |
| 283 | 283 | 480 | Ostrava, Mor.Ostrava, Muglinovská → autobusová stanice | EMPTY | hand | 13:05(-) |  | IRREGULAR |
| 284 | 284 | 90 | Hlučín, autobusové nádraží → Svoboda | EMPTY | hand | 16:05(-) | 16:15 17:28 | FIXABLE: every 90 1:15 (2 exact over the day) |
| 284 | 284 | 90 | Štěpánkovice, Svoboda → autobusové nádraží | EMPTY | hand | 16:36(-) | 16:24 | FIXABLE: every 480 0:24 (1 exact over the day) |
| 285 | 285 | 60 | Ostrava, Poruba, Dílny DP Ostrava → škola | EMPTY | hand | 16:09(-) 17:09(-) |  | IRREGULAR |
| 285 | 285 | 60 | Štítina, škola → Dílny DP Ostrava | EMPTY | hand | 15:50 16:50(-) | 15:50 | FIXABLE: every 480 7:50 (1 exact over the day) |
| 292 | 292 Strahovice | 160 | Strahovice, kaple → sad B.Němcové | EMPTY | hand | 15:36(-) |  | IRREGULAR |
| 292 | 292 B | 160 | Ostrava, Mor.Ostrava, Muglinovská → kaple | FEWER | hand |  | 14:30 15:50 | FIXABLE: every 180 0:50 2:30 (2 exact over the day) |
| 292 | 292 B | 160 | Strahovice, kaple → sad B.Němcové | EMPTY | hand | 14:57(-) |  | IRREGULAR |
| 292 | 292 Hlučín | 480 | Hlučín, autobusové nádraží → kaple | EMPTY | hand | 14:00(-) 14:30(-) 18:10(-) | 12:50 14:50 16:10 19:07 | FIXABLE: every 480 0:10 3:07 4:50 6:50 (4 exact over the day) |
| 292 | 292 Hlučín | 480 | Strahovice, kaple → autobusové nádraží | EMPTY | hand | 13:36(-) 16:43 19:53 | 16:43 18:53 19:53 | FIXABLE: every 480 0:43 2:53 3:53 (3 exact over the day) |
| 293 | 293 | 120 | Hlučín, autobusové nádraží → autobusová stanice | EMPTY | hand | 15:55(-) | 17:05 | FIXABLE: every 240 1:05 (2 exact over the day) |
| 293 | 293 | 120 | Bohumín, Nový Bohumín, autobusová stanice → autobusové nádraží | EMPTY | hand | 16:47(-) | 16:22 | FIXABLE: every 80 0:22 (2 exact over the day) |

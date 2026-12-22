# Step 4 audit, ODIS regional sheets

Timed legs: 183; ok 49, EMPTY 125, MORE 0, FEWER 9; failing legs FIXABLE 115, IRREGULAR 19. (-) = window slot without a real departure within 3 min.

## olomoucko: 183 timed legs, 49 ok, 125 EMPTY, 0 MORE, 9 FEWER (0 auto, 183 hand); failing: 115 FIXABLE, 19 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 302 | 302 | 40 | Olomouc, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:00 12:40 13:20(-) 14:00(-) 14:40 15:20 16:00(-) 16:40(-) 17:20(-) 18:00(-) 18:40(-) 19:20(-) | 12:00 12:42 13:10 14:10 14:40 15:20 15:40 15:55 16:25 17:10 18:20 19:25 | FIXABLE: every 288 0:13 0:16 0:56 1:16 1:31 2:01 2:24 2:46 (8 exact over the day) |
| 302 | 302 | 40 | Litovel, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:12(-) 12:52 13:32 14:12 14:52(-) 15:32(-) 16:12(-) 16:52(-) 17:32(-) 18:12(-) 18:52(-) 19:32(-) | 12:00 12:50 13:30 14:15 15:05 15:20 16:00 17:10 18:20 19:20 | FIXABLE: every 288 0:41 0:56 1:36 3:14 3:54 3:56 (6 exact over the day) |
| 302 | 302 Tržnice | 90 | Olomouc, tržnice → autobusové nádraží | EMPTY | hand | 12:45(-) 14:15 15:45 17:15(-) 18:45(-) | 13:49 14:15 14:45 15:45 16:05 | FIXABLE: every 480 0:05 5:49 6:15 6:45 7:45 (5 exact over the day) |
| 302 | 302 Tržnice | 90 | Litovel, autobusové nádraží → tržnice | EMPTY | hand | 12:05(-) 13:35 15:05 16:35(-) 18:05(-) 19:35(-) | 12:55 13:35 14:05 14:50 15:05 | FIXABLE: every 480 4:55 5:35 6:05 6:50 7:05 (5 exact over the day) |
| 303 | 303 | 80 | Litovel, autobusové nádraží → náměstí | EMPTY | hand | 12:00(-) 13:20(-) 14:40(-) 16:00(-) 17:20 18:40(-) | 13:30 14:25 15:25 16:15 17:20 18:35 | FIXABLE: every 480 0:15 1:20 2:35 5:30 6:25 7:25 (7 exact over the day) |
| 303 | 303 | 80 | Bouzov, náměstí → autobusové nádraží | EMPTY | hand | 12:37(-) 13:57(-) 15:17 16:37(-) 17:57(-) 19:17(-) | 13:10 15:20 16:33 17:20 | FIXABLE: every 480 0:33 1:20 5:10 7:20 (5 exact over the day) |
| 304 | 304 | 80 | Červenka, železniční stanice → autobusová stanice | EMPTY | hand | 12:54(-) 14:14 15:34(-) 16:54(-) 18:14(-) 19:34(-) | 14:14 | FIXABLE: every 480 6:14 (1 exact over the day) |
| 304 | 304 | 80 | Konice, autobusová stanice → železniční stanice | EMPTY | hand | 12:45(-) 14:05(-) 15:25(-) 16:45(-) 18:05(-) 19:25(-) |  | IRREGULAR |
| 305 | 305 | 480 | Konice, autobusová stanice → autobusové nádraží | EMPTY | hand | 16:05 19:55(-) | 16:05 | FIXABLE: every 480 0:05 (1 exact over the day) |
| 306 | 306 | 480 | Bouzov, náměstí → náměstí | EMPTY | hand | 14:50 16:00(-) | 14:50 | FIXABLE: every 480 6:50 (1 exact over the day) |
| 307 | 307 | 480 | Mladeč, Nové Zámky, křižovatka → autobusové nádraží | EMPTY | hand | 13:20(-) 15:35 19:00 | 15:35 19:00 | FIXABLE: every 480 3:00 7:35 (2 exact over the day) |
| 307 | 307 Bílá Lhota | 480 | Litovel, autobusové nádraží → náměstí | EMPTY | hand | 12:20 14:45(-) | 12:20 | FIXABLE: every 480 4:20 (1 exact over the day) |
| 307 | 307 Bílá Lhota | 480 | Bílá Lhota, náměstí → autobusové nádraží | EMPTY | hand | 12:36 15:01(-) | 12:35 | FIXABLE: every 480 4:35 (1 exact over the day) |
| 307 | 307 Bílá Lhota | 480 | Litovel, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:55(-) 15:23(-) |  | IRREGULAR |
| 310 | 310 | 480 | Litovel, autobusové nádraží → obchod | EMPTY | hand | 14:32(-) |  | IRREGULAR |
| 310 | 310 | 480 | Náklo, obchod → autobusové nádraží | EMPTY | hand | 15:04(-) | 15:13 | FIXABLE: every 480 7:13 (1 exact over the day) |
| 312 | 312 | 480 | Medlov, Králová, náves → Palackého | EMPTY | hand | 14:59(-) | 13:23 | FIXABLE: every 480 5:23 (1 exact over the day) |
| 313 | 313 | 120 | Litovel, Palackého → Dvorská | EMPTY | hand | 13:20(-) 15:20(-) 17:20 19:20(-) | 15:35 17:20 | FIXABLE: every 480 1:20 7:35 (2 exact over the day) |
| 313 | 313 | 120 | Šternberk, Dvorská → Palackého | EMPTY | hand | 12:28(-) 14:28(-) 16:28 18:28(-) | 14:40 16:28 | FIXABLE: every 480 0:28 6:40 (2 exact over the day) |
| 313 | 313 Hnojice | 480 | Šternberk, Dvorská → náměstí | FEWER | hand | 14:02 | 12:10 14:02 14:40 16:28 18:16 | FIXABLE: every 480 0:28 2:16 4:10 6:02 6:40 (5 exact over the day) |
| 313 | 313 Hnojice | 480 | Hnojice, náměstí → Dvorská | FEWER | hand | 14:23 | 13:31 14:23 16:02 17:44 | FIXABLE: every 480 0:02 1:44 5:31 6:23 (4 exact over the day) |
| 321 | 321 | 60 | Uničov, UNEX → konečná | EMPTY | hand | 12:43(-) 13:43(-) 14:43 15:43(-) 16:43(-) 17:43(-) 18:43(-) 19:43(-) | 14:45 16:18 | FIXABLE: every 480 0:18 6:45 (2 exact over the day) |
| 321 | 321 | 60 | Oskava, Bedřichov, konečná → UNEX | EMPTY | hand | 12:40(-) 13:40(-) 14:40(-) 15:40(-) 16:40(-) 17:40(-) 18:40(-) 19:40(-) | 12:33 | FIXABLE: every 480 4:33 (1 exact over the day) |
| 323 | 323 | 120 | Uničov, UNEX → náměstí | EMPTY | hand | 12:45(-) 14:45 16:45(-) 18:45(-) | 14:45 18:26 | FIXABLE: every 480 2:26 6:45 (2 exact over the day) |
| 323 | 323 | 120 | Úsov, náměstí → UNEX | EMPTY | hand | 13:35(-) 15:35(-) 17:35(-) 19:35(-) | 12:55 17:53 | FIXABLE: every 480 1:53 4:55 (2 exact over the day) |
| 323 | 323 Medlov | 480 | Uničov, železniční stanice → náves | EMPTY | hand | 13:50 15:28(-) 16:27 | 13:50 16:27 17:17 18:32 | FIXABLE: every 480 0:27 1:17 2:32 5:50 (4 exact over the day) |
| 323 | 323 Medlov | 480 | Medlov, Králová, náves → železniční stanice | EMPTY | hand | 14:21(-) 15:59(-) 17:00(-) | 13:04 15:44 | FIXABLE: every 480 5:04 7:44 (2 exact over the day) |
| 325 | 325 | 80 | Uničov, UNEX → náměstí 1. máje | EMPTY | hand | 12:05(-) 13:25(-) 14:45 16:05(-) 17:25(-) 18:45(-) | 14:45 | FIXABLE: every 480 6:45 (1 exact over the day) |
| 325 | 325 | 80 | Libina, náměstí 1. máje → UNEX | EMPTY | hand | 13:00(-) 14:20(-) 15:40(-) 17:00(-) 18:20(-) 19:40(-) | 12:40 | FIXABLE: every 480 4:40 (1 exact over the day) |
| 326 | 326 | 240 | Uničov, autobusová stanice → restaurace Jednota | EMPTY | hand | 14:05(-) 18:05(-) | 14:00 14:43 14:50 18:40 | FIXABLE: every 480 2:40 6:00 6:43 6:50 (4 exact over the day) |
| 326 | 326 | 240 | Újezd, restaurace Jednota → autobusová stanice | EMPTY | hand | 14:58(-) 18:58(-) | 14:08 15:29 19:14 | FIXABLE: every 480 3:14 6:08 7:29 (3 exact over the day) |
| 326 | 326 | 240 | Uničov, autobusová stanice → restaurace Jednota | EMPTY | hand | 12:05(-) 16:05 | 16:05 19:55 | FIXABLE: every 480 0:05 3:55 (2 exact over the day) |
| 326 | 326 | 240 | Újezd, restaurace Jednota → autobusová stanice | EMPTY | hand | 12:58(-) 16:58(-) | 17:10 | FIXABLE: every 480 1:10 (1 exact over the day) |
| 326 | 326 Paseka | 480 | Uničov, UNEX → horní konec | EMPTY | hand | 12:37(-) 14:22 16:27(-) | 13:01 14:22 16:45 | FIXABLE: every 480 0:45 5:01 6:22 (3 exact over the day) |
| 326 | 326 Paseka | 480 | Paseka, horní konec → autobusová stanice | EMPTY | hand | 13:30 15:14 17:19(-) | 13:30 15:12 | FIXABLE: every 480 5:30 7:12 (2 exact over the day) |
| 335 | 335 | 40 | Uničov, autobusová stanice → průmyslová zóna | EMPTY | hand | 12:25(-) 13:05(-) 13:45 14:25(-) 15:05(-) 15:45(-) 16:25(-) 17:05(-) 17:45 18:25(-) 19:05(-) 19:45(-) | 13:25 13:48 17:43 | FIXABLE: every 480 1:43 5:25 5:48 (4 exact over the day) |
| 335 | 335 | 40 | Litovel, Nasobůrky, průmyslová zóna → autobusová stanice | EMPTY | hand | 12:15(-) 12:55(-) 13:35(-) 14:15 14:55(-) 15:35 16:15(-) 16:55(-) 17:35(-) 18:15(-) 18:55(-) 19:35(-) | 14:15 15:10 15:35 18:07 | FIXABLE: every 480 2:07 6:15 7:10 7:35 (4 exact over the day) |
| 335 | 335 Dětřichov | 480 | Uničov, autobusová stanice → autobusové nádraží | EMPTY | hand | 14:30(-) |  | IRREGULAR |
| 335 | 335 Dětřichov | 480 | Litovel, autobusové nádraží → autobusová stanice | EMPTY | hand | 16:05(-) | 12:55 13:30 14:11 14:25 15:17 15:42 16:44 17:17 18:13 18:55 | FIXABLE: every 360 0:13 0:55 1:30 2:11 2:25 3:17 3:42 5:17 (10 exact over the day) |
| 335 | 335 Dětřichov | 480 | Uničov, autobusová stanice → autobusové nádraží | FEWER | hand | 16:28 | 12:30 13:25 13:48 14:30 15:45 16:28 17:43 18:30 | FIXABLE: every 480 0:28 1:43 2:30 4:30 5:25 5:48 6:30 7:45 (9 exact over the day) |
| 336 | 336 | 80 | Uničov, sídliště Pionýrů → železniční stanice | EMPTY | hand | 12:55(-) 14:15(-) 15:35 16:55(-) 18:15(-) 19:35(-) | 12:02 13:02 13:22 15:35 16:34 | FIXABLE: every 480 0:34 4:02 5:02 5:22 7:35 (6 exact over the day) |
| 336 | 336 | 80 | Uničov, železniční stanice → sídliště Pionýrů | EMPTY | hand | 12:23(-) 13:43(-) 15:03(-) 16:23 17:43(-) 19:03(-) | 15:25 16:23 17:33 | FIXABLE: every 480 0:23 1:33 7:25 (3 exact over the day) |
| 922 | 922 | 480 | Uničov, autobusová stanice → RD dopravní závod | EMPTY | hand | 12:30(-) |  | IRREGULAR |
| 328 | 328 | 480 | Šternberk, Dvorská → restaurace | EMPTY | hand | 14:00(-) 15:29(-) 17:30(-) 19:55(-) | 15:25 | FIXABLE: every 480 7:25 (1 exact over the day) |
| 328 | 328 | 480 | Hraničné Petrovice, restaurace → Dvorská | EMPTY | hand | 12:59(-) 14:47(-) 16:35 18:20(-) | 16:35 | FIXABLE: every 288 2:11 (1 exact over the day) |
| 329 | 329 | 90 | Šternberk, Dvorská → Benátky | EMPTY | hand | 13:10(-) 14:40(-) 16:10(-) 17:40(-) 19:10(-) | 12:45 14:50 17:35 | FIXABLE: every 480 1:35 4:45 6:50 (3 exact over the day) |
| 329 | 329 | 90 | Štěpánov, Moravská Huzová, Benátky → Dvorská | EMPTY | hand | 12:17(-) 13:47(-) 15:17(-) 16:47(-) 18:17(-) 19:47(-) | 13:25 15:30 | FIXABLE: every 480 5:25 7:30 (2 exact over the day) |
| 331 | 331 | 120 | Šternberk, autobusová stanice → náměstí | EMPTY | hand | 13:15(-) 15:15(-) 17:15(-) 19:15(-) | 13:00 14:15 15:25 | FIXABLE: every 480 5:00 6:15 7:25 (3 exact over the day) |
| 331 | 331 | 120 | Moravský Beroun, náměstí → autobusová stanice | EMPTY | hand | 12:20(-) 14:20(-) 16:20(-) 18:20(-) | 15:00 16:13 | FIXABLE: every 480 0:13 7:00 (2 exact over the day) |
| 332 | 332 | 480 | Šternberk, Dvorská → sanatorium | EMPTY | hand | 12:50(-) 15:10 | 15:10 | FIXABLE: every 480 7:10 (1 exact over the day) |
| 332 | 332 | 480 | Paseka, sanatorium → Dvorská | EMPTY | hand | 13:29(-) 15:49 | 15:48 | FIXABLE: every 480 7:48 (1 exact over the day) |
| 332 | 332 | 480 | Šternberk, Dvorská → farma | EMPTY | hand | 14:05 17:15(-) | 14:05 | FIXABLE: every 480 6:05 (1 exact over the day) |
| 332 | 332 | 480 | Mladějovice, farma → Dvorská | EMPTY | hand | 14:43 17:53(-) | 14:42 | FIXABLE: every 480 6:42 (1 exact over the day) |
| 333 | 333 | 480 | Šternberk, Dvorská → křižovatka | EMPTY | hand | 14:20(-) 15:38(-) 17:15(-) | 14:25 | FIXABLE: every 480 6:25 (1 exact over the day) |
| 333 | 333 | 480 | Norberčany, Stará Libavá, křižovatka → Dvorská | EMPTY | hand | 15:58(-) 17:33(-) 19:45(-) |  | IRREGULAR |
| 333 | 333 Město Libavá | 480 | Město Libavá, náměstí → železniční stanice | FEWER | hand | 19:10 | 12:00 15:50 17:21 19:10 | FIXABLE: every 480 1:21 3:10 4:00 7:50 (4 exact over the day) |
| 333 | 333 Město Libavá | 480 | Domašov nad Bystřicí, železniční stanice → náměstí | FEWER | hand | 19:50 | 15:05 16:25 17:55 19:50 | FIXABLE: every 480 0:25 1:55 3:50 7:05 (4 exact over the day) |
| 334 | 334 | 480 | Moravský Beroun, železniční stanice → náměstí | EMPTY | hand | 14:04(-) 16:15 18:15 | 16:15 18:15 | FIXABLE: every 480 0:15 2:15 (2 exact over the day) |
| 334 | 334 | 480 | Město Libavá, náměstí → železniční stanice | EMPTY | hand | 14:35 16:45(-) 18:45(-) | 14:35 | FIXABLE: every 480 6:35 (1 exact over the day) |
| 334 | 334 | 480 | Moravský Beroun, železniční stanice → točna | EMPTY | hand | 15:07 17:12(-) 19:12(-) | 15:07 | FIXABLE: every 480 7:07 (1 exact over the day) |
| 334 | 334 | 480 | Moravský Beroun, Nové Valteřice, točna → železniční stanice | EMPTY | hand | 15:26 17:31(-) 19:31(-) | 15:25 | FIXABLE: every 480 7:25 (1 exact over the day) |
| 921 | 921 | 480 | Olomouc, autobusové nádraží → autobusová stanice | EMPTY | hand | 13:00 14:48(-) | 13:00 | FIXABLE: every 480 5:00 (1 exact over the day) |
| 921 | 921 | 480 | Rýmařov, autobusová stanice → autobusové nádraží | EMPTY | hand | 15:07(-) 16:55(-) |  | IRREGULAR |
| 921 | 921 Chabičov | 480 | Šternberk, autobusová stanice → Chabičov | FEWER | hand | 13:45 14:55 | 13:44 13:45 14:55 15:28 | FIXABLE: every 480 5:44 5:45 6:55 7:28 (4 exact over the day) |
| 923 | 923 | 480 | Olomouc, autobusové nádraží → Východní nádraží | EMPTY | hand | 15:00(-) |  | IRREGULAR |
| 923 | 923 | 480 | Opava, Východní nádraží → autobusové nádraží | EMPTY | hand | 19:35(-) |  | IRREGULAR |
| 923 | 923 Moravský Beroun | 480 | Moravský Beroun, náměstí → autobusové nádraží | EMPTY | hand | 13:50(-) 16:55(-) 19:35(-) | 12:40 18:45 | FIXABLE: every 480 2:45 4:40 (2 exact over the day) |
| 923 | 923 Moravský Beroun | 480 | Olomouc, autobusové nádraží → náměstí | EMPTY | hand | 12:47(-) 15:54(-) 18:25(-) | 14:30 | FIXABLE: every 480 6:30 (1 exact over the day) |
| 340 | 340 | 40 | Olomouc, autobusové nádraží → garáž | EMPTY | hand | 12:15(-) 12:55 13:35(-) 14:15(-) 14:55(-) 15:35(-) 16:15(-) 16:55(-) 17:35(-) 18:15(-) 18:55(-) 19:35(-) | 12:55 13:45 14:45 15:10 15:45 16:25 17:10 18:35 19:10 | FIXABLE: every 480 0:25 1:10 2:35 3:10 4:55 5:45 6:45 7:10 (9 exact over the day) |
| 340 | 340 | 40 | Bělkovice-Lašťany, Lašťany, garáž → autobusové nádraží | EMPTY | hand | 12:18(-) 12:58 13:38(-) 14:18(-) 14:58(-) 15:38(-) 16:18(-) 16:58(-) 17:38(-) 18:18(-) 18:58(-) 19:38 | 12:55 13:30 14:25 15:25 15:50 16:30 17:50 19:40 | FIXABLE: every 480 0:30 1:50 3:40 4:55 5:30 6:25 7:25 7:50 (8 exact over the day) |
| 341 | 341 | 80 | Olomouc, autobusové nádraží → horní konec | EMPTY | hand | 12:35(-) 13:55(-) 15:15 16:35(-) 17:55(-) 19:15(-) | 13:47 15:15 17:50 | FIXABLE: every 480 1:50 5:47 7:15 (4 exact over the day) |
| 341 | 341 | 80 | Dolany, Pohořany, horní konec → autobusové nádraží | EMPTY | hand | 13:17(-) 14:37 15:57(-) 17:17(-) 18:37(-) 19:57(-) | 14:35 17:00 | FIXABLE: every 480 1:00 6:35 (2 exact over the day) |
| 341 | 341 Jívová | 480 | Jívová, náměstí → autobusové nádraží | EMPTY | hand | 13:15(-) |  | IRREGULAR |
| 343 | 343 | 90 | Olomouc, hlavní nádraží → MORA | EMPTY | hand | 12:10(-) 13:40(-) 15:10 16:40(-) 18:10(-) 19:40(-) | 13:00 13:24 14:05 15:10 15:29 17:15 | FIXABLE: every 480 1:15 5:00 5:24 6:05 7:10 7:29 (6 exact over the day) |
| 343 | 343 | 90 | Hlubočky, Mariánské Údolí, MORA → hlavní nádraží | EMPTY | hand | 13:05(-) 14:35 16:05 17:35(-) 19:05(-) | 12:30 14:35 14:35 14:35 15:35 16:05 | FIXABLE: every 480 0:05 4:30 6:35 7:35 (4 exact over the day) |
| 343 | 343 + 340 | 480 | Hlubočky, Domov důchodců → hlavní nádraží | EMPTY | hand | 13:44(-) 18:03(-) | 12:06 | FIXABLE: every 480 4:06 (1 exact over the day) |
| 343 | 343 + 340 | 480 | Olomouc, hlavní nádraží → garáž | FEWER | hand | 15:18 19:15 | 12:02 13:02 13:53 14:54 15:18 15:52 16:31 17:17 18:42 19:17 | FIXABLE: every 288 0:05 0:30 0:54 1:28 2:07 4:17 4:18 (7 exact over the day) |
| 343 | 343 + 340 | 480 | Bělkovice-Lašťany, Lašťany, garáž → hlavní nádraží | EMPTY | hand | 16:38(-) 19:40 | 12:55 13:30 14:25 15:25 15:50 16:30 17:50 19:40 | FIXABLE: every 480 0:30 1:50 3:40 4:55 5:30 6:25 7:25 7:50 (8 exact over the day) |
| 343 | 343 Bukovany | 480 | Velká Bystřice, radnice → rozcestí | EMPTY | hand | 12:40(-) 13:35(-) |  | IRREGULAR |
| 344 | 344 | 120 | Olomouc, autobusové nádraží → autobusová stanice | EMPTY | hand | 12:00(-) 14:00(-) 16:00(-) 18:00(-) | 15:40 | FIXABLE: every 480 7:40 (1 exact over the day) |
| 344 | 344 | 120 | Potštát, autobusová stanice → autobusové nádraží | EMPTY | hand | 12:57(-) 14:57(-) 16:57(-) 18:57(-) | 16:30 | FIXABLE: every 480 0:30 (1 exact over the day) |
| 345 | 345 | 80 | Olomouc, autobusové nádraží → autobusová stanice | EMPTY | hand | 12:20(-) 13:40(-) 15:00(-) 16:20 17:40(-) 19:00(-) | 12:30 15:05 16:20 17:15 | FIXABLE: every 360 0:30 3:05 4:20 5:15 (5 exact over the day) |
| 345 | 345 | 80 | Lipník nad Bečvou, autobusová stanice → autobusové nádraží | EMPTY | hand | 12:30(-) 13:50(-) 15:10(-) 16:30(-) 17:50 19:10(-) | 12:15 12:40 14:08 15:00 15:55 17:05 17:50 | FIXABLE: every 480 1:05 1:50 4:15 4:40 6:08 7:00 7:55 (7 exact over the day) |
| 345 | 345 Hranice | 240 | Olomouc, autobusové nádraží → autobusová stanice | EMPTY | hand | 12:50(-) 16:50(-) | 12:30 | FIXABLE: every 480 4:30 (1 exact over the day) |
| 345 | 345 Hranice | 240 | Hranice, autobusová stanice → autobusové nádraží | EMPTY | hand | 14:35 18:35(-) | 13:40 14:35 | FIXABLE: every 480 5:40 6:35 (2 exact over the day) |
| 346 | 346 | 120 | Olomouc, hlavní nádraží → náměstí | EMPTY | hand | 12:31(-) 14:31 16:31(-) 18:31 | 13:26 14:31 15:00 18:31 | FIXABLE: every 480 2:31 5:26 6:31 7:00 (4 exact over the day) |
| 346 | 346 | 120 | Tršice, náměstí → hlavní nádraží | EMPTY | hand | 13:46(-) 15:46(-) 17:46(-) 19:46(-) | 12:55 14:35 | FIXABLE: every 480 4:55 6:35 (2 exact over the day) |
| 347 | 347 | 80 | Olomouc, hlavní nádraží → náměstí | EMPTY | hand | 12:25(-) 13:45(-) 15:05 16:25(-) 17:45(-) 19:05(-) | 15:05 15:32 19:00 | FIXABLE: every 480 3:00 7:05 7:32 (3 exact over the day) |
| 347 | 347 | 80 | Tršice, náměstí → hlavní nádraží | EMPTY | hand | 13:16(-) 14:36(-) 15:56(-) 17:16(-) 18:36(-) 19:56(-) | 16:10 | FIXABLE: every 480 0:10 (1 exact over the day) |
| 347 | 347 Svésedlice | 480 | Tršice, náměstí → hlavní nádraží | EMPTY | hand | 12:50 15:35 18:00(-) | 12:50 15:35 | FIXABLE: every 480 4:50 7:35 (2 exact over the day) |
| 347 | 347 Svésedlice | 480 | Olomouc, hlavní nádraží → náměstí | EMPTY | hand | 12:00(-) 14:25(-) 17:05(-) |  | IRREGULAR |
| 348 | 348 | 480 | Hlubočky, Mariánské Údolí, MORA → autobusové nádraží | EMPTY | hand | 14:54(-) |  | IRREGULAR |
| 350 | 350 | 120 | Hlubočky, Mariánské Údolí, MORA → náves | EMPTY | hand | 12:40(-) 14:40 16:40(-) 18:40(-) | 14:40 | FIXABLE: every 480 6:40 (1 exact over the day) |
| 350 | 350 | 120 | Lazníky, náves → MORA | EMPTY | hand | 13:20 15:20(-) 17:20(-) 19:20(-) | 13:19 | FIXABLE: every 480 5:19 (1 exact over the day) |
| 351 | 351 | 120 | Olomouc, autobusové nádraží → restaurace U Dohnalů | EMPTY | hand | 13:05(-) 15:05 17:05(-) 19:05(-) | 13:50 15:05 16:25 18:55 | FIXABLE: every 480 0:25 2:55 5:50 7:05 (4 exact over the day) |
| 351 | 351 | 120 | Kokory, restaurace U Dohnalů → autobusové nádraží | EMPTY | hand | 12:28(-) 14:28 16:28(-) 18:28(-) | 12:45 14:30 15:45 17:30 | FIXABLE: every 180 0:45 2:30 (5 exact over the day) |
| 364 | 364 + 346 | 120 | Tršice, náměstí → hlavní nádraží | EMPTY | hand | 12:55 14:55(-) 16:55(-) 18:55(-) | 12:55 14:35 | FIXABLE: every 480 4:55 6:35 (2 exact over the day) |
| 364 | 364 + 346 | 120 | Žerotín, u kaple → hlavní nádraží | EMPTY | hand | 12:40(-) 14:40(-) 16:40 18:40 | 12:35 13:40 14:57 16:40 18:42 | FIXABLE: every 480 0:40 2:42 4:35 5:40 6:57 (5 exact over the day) |
| 364 | 364 | 96 | Olomouc, autobusové nádraží → autobusová stanice | EMPTY | hand | 12:10(-) 13:46(-) 15:22(-) 16:58 18:34 | 13:58 15:05 17:00 18:35 19:45 | FIXABLE: every 480 1:00 2:35 3:45 5:58 7:05 (5 exact over the day) |
| 364 | 364 | 96 | Uničov, autobusová stanice → autobusové nádraží | EMPTY | hand | 13:19(-) 14:55(-) 16:31(-) 18:07(-) 19:43(-) | 14:35 15:00 16:45 18:20 | FIXABLE: every 480 0:45 2:20 6:35 7:00 (4 exact over the day) |
| 364 | 364 | 96 | Olomouc, autobusové nádraží → autobusová stanice | EMPTY | hand | 12:52(-) 14:28(-) 16:04(-) 17:40(-) 19:16(-) | 16:10 | FIXABLE: every 480 0:10 (1 exact over the day) |
| 364 | 364 | 96 | Uničov, autobusová stanice → autobusové nádraží | EMPTY | hand | 12:31(-) 14:07(-) 15:43(-) 17:19(-) 18:55(-) | 12:50 | FIXABLE: every 480 4:50 (1 exact over the day) |
| 364 | 364 Štěpánov | 96 | Olomouc, autobusové nádraží → Novoveská | EMPTY | hand | 13:19(-) 14:55(-) 16:31(-) 18:07(-) 19:43(-) | 13:58 14:40 15:05 16:10 17:35 18:35 | FIXABLE: every 480 0:10 1:35 2:35 5:58 6:40 7:05 (6 exact over the day) |
| 364 | 364 Štěpánov | 96 | Štěpánov, Novoveská → autobusové nádraží | EMPTY | hand | 12:31(-) 14:07(-) 15:43(-) 17:19(-) 18:55(-) | 13:15 15:20 16:45 17:06 18:28 | FIXABLE: every 480 0:45 1:06 2:28 5:15 7:20 (5 exact over the day) |
| 370 | 370 | 40 | Olomouc, autobusové nádraží → lázně | EMPTY | hand | 12:12(-) 12:52 13:32 14:12(-) 14:52(-) 15:32(-) 16:12(-) 16:52(-) 17:32(-) 18:12 18:52(-) 19:32(-) | 12:00 12:55 13:32 14:00 15:00 16:20 16:40 17:03 18:15 19:20 | FIXABLE: every 180 0:00 1:20 2:00 2:03 (7 exact over the day) |
| 370 | 370 | 40 | Slatinice, lázně → autobusové nádraží | EMPTY | hand | 12:00(-) 12:40 13:20(-) 14:00 14:40(-) 15:20(-) 16:00(-) 16:40(-) 17:20(-) 18:00 18:40(-) 19:20(-) | 12:40 13:00 14:00 14:35 15:30 16:05 17:10 18:00 19:15 | FIXABLE: every 480 0:05 1:10 2:00 3:15 4:40 5:00 6:00 6:35 (8 exact over the day) |
| 370 | 370 Sigma | 480 | Lutín, Sigma → autobusové nádraží | FEWER | hand | 14:18 15:25 | 12:07 13:45 14:18 15:25 | FIXABLE: every 480 4:07 5:45 6:18 7:25 (4 exact over the day) |
| 371 | 371 | 80 | Olomouc, Tržnice plocha → Sigma | EMPTY | hand | 12:15(-) 13:35(-) 14:55 16:15(-) 17:35(-) 18:55(-) | 13:00 13:45 14:55 15:25 | FIXABLE: every 480 5:00 5:45 6:55 7:25 (4 exact over the day) |
| 371 | 371 | 80 | Lutín, Sigma → Tržnice plocha | EMPTY | hand | 12:53(-) 14:13(-) 15:33 16:53(-) 18:13(-) 19:33(-) | 15:31 | FIXABLE: every 480 7:31 (1 exact over the day) |
| 373 | 373 | 480 | Luká, náměstí → Sigma | EMPTY | hand | 12:40(-) |  | IRREGULAR |
| 374 | 374 | 120 | Lutín, Sigma → náves | EMPTY | hand | 12:30(-) 14:30 16:30(-) 18:30(-) | 14:30 14:30 | FIXABLE: every 480 6:30 (1 exact over the day) |
| 374 | 374 | 120 | Loučka, náves → Sigma | EMPTY | hand | 13:37(-) 15:37(-) 17:37(-) 19:37(-) | 12:55 | FIXABLE: every 480 4:55 (1 exact over the day) |
| 374 | 374 Senice | 480 | Senice na Hané, železniční stanice → náves | FEWER | hand | 14:25 16:10 17:20 | 13:24 14:25 14:55 15:06 16:10 17:20 18:30 | FIXABLE: every 480 0:10 1:20 2:30 5:24 6:25 6:55 7:06 (7 exact over the day) |
| 374 | 374 Senice | 480 | Loučka, náves → železniční stanice | EMPTY | hand | 13:55 15:20(-) 16:38(-) | 13:55 15:38 16:20 | FIXABLE: every 480 0:20 5:55 7:38 (3 exact over the day) |
| 374 | 374 Cholina | 480 | Lutín, Sigma → náves | EMPTY | hand | 12:45 14:34(-) | 12:45 | FIXABLE: every 480 4:45 (1 exact over the day) |
| 374 | 374 Cholina | 480 | Loučka, náves → Sigma | EMPTY | hand | 13:57(-) 15:46(-) | 13:50 | FIXABLE: every 480 5:50 (1 exact over the day) |
| 375 | 375 | 480 | Olomouc, autobusové nádraží → náves | EMPTY | hand | 13:50(-) 15:03 18:45 | 15:03 18:45 | FIXABLE: every 480 2:45 7:03 (2 exact over the day) |
| 377 | 377 | 120 | Olomouc, autobusové nádraží → čekárna | EMPTY | hand | 12:40(-) 14:40(-) 16:40(-) 18:40(-) | 15:00 16:00 17:10 | FIXABLE: every 480 0:00 1:10 7:00 (3 exact over the day) |
| 377 | 377 | 120 | Olbramice, čekárna → autobusové nádraží | EMPTY | hand | 13:35(-) 15:35(-) 17:35(-) 19:35(-) |  | IRREGULAR |
| 378 | 378 | 480 | Drahanovice, Na Nové → železniční stanice | EMPTY | hand | 12:37 16:01(-) | 12:37 | FIXABLE: every 480 4:37 (1 exact over the day) |
| 392 | 392 | 80 | Olomouc, autobusové nádraží → restaurace | EMPTY | hand | 12:27(-) 13:47(-) 15:07 16:27(-) 17:47(-) 19:07(-) | 13:40 15:10 17:05 18:50 | FIXABLE: every 480 1:05 2:50 5:40 7:10 (4 exact over the day) |
| 392 | 392 | 80 | Příkazy, Hynkov, restaurace → autobusové nádraží | EMPTY | hand | 12:03(-) 13:23(-) 14:43(-) 16:03(-) 17:23(-) 18:43(-) | 12:50 17:10 17:55 | FIXABLE: every 480 1:10 1:55 4:50 (3 exact over the day) |
| 392 | 392 | 80 | Olomouc, autobusové nádraží → náves | EMPTY | hand | 12:44 14:04(-) 15:24(-) 16:44(-) 18:04(-) 19:24(-) | 12:45 13:40 13:55 15:10 17:05 18:50 | FIXABLE: every 480 1:05 2:50 4:45 5:40 5:55 7:10 (6 exact over the day) |
| 392 | 392 | 80 | Křelov-Břuchotín, Břuchotín, náves → autobusové nádraží | EMPTY | hand | 13:17 14:37(-) 15:57(-) 17:17(-) 18:37(-) 19:57(-) | 13:02 13:20 16:10 17:22 18:07 | FIXABLE: every 480 0:10 1:22 2:07 5:02 5:20 (5 exact over the day) |
| 411 | 411 | 80 | Olomouc, Tržnice plocha → Sigma | EMPTY | hand | 12:02(-) 13:22 14:42(-) 16:02(-) 17:22(-) 18:42(-) | 13:20 | FIXABLE: every 480 5:20 (1 exact over the day) |
| 411 | 411 | 80 | Lutín, Sigma → Tržnice plocha | EMPTY | hand | 12:45(-) 14:05(-) 15:25(-) 16:45(-) 18:05(-) 19:25(-) | 12:15 14:15 | FIXABLE: every 480 4:15 6:15 (2 exact over the day) |
| 500 | 500 | 60 | Olomouc, autobusové nádraží → autobusová stanice | EMPTY | hand | 12:15(-) 13:15(-) 14:15(-) 15:15(-) 16:15(-) 17:15(-) 18:15(-) 19:15(-) | 12:55 13:50 14:30 15:00 15:20 15:45 16:10 17:05 18:20 | FIXABLE: every 360 0:20 1:50 2:30 3:00 3:20 3:45 4:10 5:05 (12 exact over the day) |
| 500 | 500 | 60 | Tovačov, autobusová stanice → autobusové nádraží | EMPTY | hand | 12:13(-) 13:13(-) 14:13(-) 15:13 16:13(-) 17:13(-) 18:13 19:13 | 12:35 12:55 14:30 14:45 15:10 16:05 16:54 18:10 19:15 | FIXABLE: every 480 0:05 0:54 2:10 3:15 4:35 4:55 6:30 6:45 (9 exact over the day) |
| 332001 | 332001 | 480 | Tábor, autobusové nádraží → Tržnice plocha | EMPTY | hand | 14:20(-) |  | IRREGULAR |
| 332001 | 332001 Pelhřimov | 480 | Olomouc, Tržnice plocha → Říčanského III | EMPTY | hand | 19:46(-) | 14:00 | FIXABLE: every 480 6:00 (1 exact over the day) |
| 332001 | 332001 Pelhřimov | 480 | Pelhřimov, Říčanského III → Tržnice plocha | EMPTY | hand | 16:15(-) | 16:30 | FIXABLE: every 480 0:30 (1 exact over the day) |
| 332001 | 332001 České Budějovice | 480 | Prostějov, autobusová stanice → autobusové nádraží | EMPTY | hand | 14:00(-) |  | IRREGULAR |
| 940831 | 940831 | 480 | Olomouc, Tržnice plocha → Úzká | EMPTY | hand | 13:05(-) |  | IRREGULAR |
| 940831 | 940831 | 480 | Brno, Úzká → Tržnice plocha | EMPTY | hand | 14:35(-) |  | IRREGULAR |

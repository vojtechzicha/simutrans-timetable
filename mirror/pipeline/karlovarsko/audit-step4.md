# Step 4 audit, ODIS regional sheets

Timed legs: 136; ok 57, EMPTY 70, MORE 0, FEWER 9; failing legs FIXABLE 54, IRREGULAR 25. (-) = window slot without a real departure within 3 min.

## karlovarsko: 136 timed legs, 57 ok, 70 EMPTY, 0 MORE, 9 FEWER (0 auto, 136 hand); failing: 54 FIXABLE, 25 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 222 | 222 | 240 | Karlovy Vary, terminál → sídliště | FEWER | hand | 14:30 15:30 16:00 | 14:15 14:30 15:00 15:15 15:30 16:00 | FIXABLE: every 60 :00 :15 :30 (25 exact over the day) |
| 222 | 222 | 240 | Chodov, sídliště → terminál | EMPTY | hand | 14:30 15:00(-) 16:00 | 14:30 14:55 15:18 15:30 16:00 | FIXABLE: every 120 0:00 0:30 0:55 1:18 1:30 (19 exact over the day) |
| 202 | 202 + 222 | 480 | Karlovy Vary, terminál → autobusová stanice | EMPTY | hand | 15:00(-) |  | IRREGULAR |
| 202 | 202 + 222 | 480 | Kraslice, autobusová stanice → terminál | EMPTY | hand | 17:00(-) |  | IRREGULAR |
| 202 | 202 + 222 Vintířov | 480 | Karlovy Vary, terminál → autobusová stanice | EMPTY | hand | 12:55(-) |  | IRREGULAR |
| 202 | 202 + 222 Vintířov | 480 | Kraslice, autobusová stanice → terminál | EMPTY | hand | 16:35(-) |  | IRREGULAR |
| 202 | 202 + 222 Vintířov | 480 | Karlovy Vary, terminál → autobusová stanice | EMPTY | hand | 18:00(-) |  | IRREGULAR |
| 202 | 202 + 222 Vřesová | 480 | Karlovy Vary, terminál → kombinát | EMPTY | hand | 14:15(-) |  | IRREGULAR |
| 202 | 202 + 222 Vřesová | 480 | Vřesová, kombinát → terminál | EMPTY | hand | 15:10(-) |  | IRREGULAR |
| 300 | 300 | 80 | Karlovy Vary, terminál → autobusová stanice | EMPTY | hand | 13:40 15:00(-) | 13:40 15:30 | FIXABLE: every 160 0:20 2:10 (3 exact over the day) |
| 300 | 300 | 80 | Nejdek, autobusová stanice → terminál | EMPTY | hand | 14:20(-) | 14:10 14:45 15:35 | FIXABLE: every 160 0:50 1:25 2:15 (5 exact over the day) |
| 300 | 300 Otovice | 120 | Karlovy Vary, terminál → autobusová stanice | EMPTY | hand | 14:30(-) | 14:40 | FIXABLE: every 120 0:40 (3 exact over the day) |
| 300 | 300 Otovice | 120 | Nejdek, autobusová stanice → terminál | EMPTY | hand | 15:12(-) |  | IRREGULAR |
| 306 | 306 | 80 | Karlovy Vary, terminál → autobusové nádraží | EMPTY | hand | 15:55(-) 17:15(-) | 16:50 17:25 | FIXABLE: every 90 0:20 (3 exact over the day) |
| 306 | 306 | 80 | Chodov, autobusové nádraží → terminál | EMPTY | hand | 16:38(-) |  | IRREGULAR |
| 306 | 306 Jimlíkov | 80 | Karlovy Vary, terminál → autobusové nádraží | EMPTY | hand | 16:45(-) | 15:35 16:10 16:50 17:25 | FIXABLE: every 180 0:35 1:10 1:50 2:25 (7 exact over the day) |
| 306 | 306 Jimlíkov | 80 | Chodov, autobusové nádraží → terminál | EMPTY | hand | 16:02(-) 17:22(-) |  | IRREGULAR |
| 301 | 301 | 480 | Nejdek, sídliště → autobusové nádraží | EMPTY | hand | 12:40 14:20(-) | 12:40 | FIXABLE: every 480 4:40 (1 exact over the day) |
| 301 | 301 | 480 | Chodov, autobusové nádraží → sídliště | EMPTY | hand | 13:10(-) 15:00(-) |  | IRREGULAR |
| 304 | 304 | 480 | Ostrov, náměstí → METALIS | EMPTY | hand | 13:00 14:05 15:35(-) | 13:00 14:05 | FIXABLE: every 480 5:00 6:05 (2 exact over the day) |
| 304 | 304 | 480 | Nejdek, METALIS → náměstí | EMPTY | hand | 12:10(-) 13:00 14:30 | 13:00 14:30 | FIXABLE: every 480 5:00 6:30 (2 exact over the day) |
| 307 | 307 | 80 | Ostrov, náměstí → kombinát | EMPTY | hand | 14:35(-) | 13:40 15:10 15:35 | FIXABLE: every 180 0:10 0:35 1:40 (4 exact over the day) |
| 307 | 307 | 80 | Vřesová, kombinát → náměstí | EMPTY | hand | 14:48(-) | 14:44 | FIXABLE: every 480 6:44 (1 exact over the day) |
| 308 | 308 | 80 | Karlovy Vary, terminál → náměstí | EMPTY | hand | 14:35(-) | 13:45 13:50 14:25 14:45 15:30 | FIXABLE: every 180 0:30 1:45 1:50 2:25 2:45 (11 exact over the day) |
| 308 | 308 | 80 | Ostrov, náměstí → terminál | EMPTY | hand | 13:55(-) 15:15(-) | 14:10 15:10 | FIXABLE: every 60 :10 (4 exact over the day) |
| 308 | 308 Boží Dar | 90 | Karlovy Vary, terminál → celnice | EMPTY | hand | 15:02(-) | 14:45 | FIXABLE: every 72 0:21 (1 exact over the day) |
| 308 | 308 Boží Dar | 90 | Boží Dar, celnice → terminál | EMPTY | hand | 14:00(-) 15:30(-) | 13:55 | FIXABLE: every 480 5:55 (1 exact over the day) |
| 309 | 309 | 60 | Karlovy Vary, terminál → radnice | EMPTY | hand | 14:05(-) 15:05(-) | 13:25 14:10 14:35 15:15 | FIXABLE: every 180 0:15 1:25 2:10 2:35 (6 exact over the day) |
| 309 | 309 | 60 | Jáchymov, radnice → terminál | EMPTY | hand | 13:50(-) 14:50(-) | 13:45 14:40 15:05 | FIXABLE: every 120 0:40 1:05 1:45 (4 exact over the day) |
| 309 | 309 Ostrov | 60 | Karlovy Vary, terminál → náměstí | EMPTY | hand | 13:20(-) 14:20(-) | 13:25 14:10 14:35 14:35 15:00 15:15 | FIXABLE: every 180 0:00 0:15 1:25 2:10 2:35 (10 exact over the day) |
| 309 | 309 Ostrov | 60 | Ostrov, náměstí → terminál | EMPTY | hand | 13:47(-) 14:47(-) | 13:30 13:40 14:04 14:05 14:40 14:59 | FIXABLE: every 120 0:04 0:05 0:40 0:59 1:30 1:40 (10 exact over the day) |
| 309 | 309 Potůčky | 120 | Karlovy Vary, terminál → paneláky | EMPTY | hand | 14:48(-) | 14:35 | FIXABLE: every 480 6:35 (1 exact over the day) |
| 309 | 309 Potůčky | 120 | Potůčky, paneláky → terminál | EMPTY | hand | 14:22(-) |  | IRREGULAR |
| 310 | 310 | 120 | Karlovy Vary, terminál → náměstí | EMPTY | hand | 14:44(-) | 14:55 16:35 | FIXABLE: every 360 2:55 4:35 (3 exact over the day) |
| 310 | 310 | 120 | Abertamy, náměstí → terminál | EMPTY | hand | 15:47(-) | 15:05 16:30 | FIXABLE: every 480 0:30 7:05 (2 exact over the day) |
| 310 | 310 Hroznětín | 480 | Karlovy Vary, terminál → náměstí | FEWER | hand | 14:48 | 14:48 14:55 16:35 18:05 | FIXABLE: every 360 0:05 2:48 2:55 4:35 (5 exact over the day) |
| 310 | 310 Hroznětín | 480 | Hroznětín, náměstí → terminál | FEWER | hand | 15:25 | 15:25 15:33 16:57 | FIXABLE: every 480 0:57 7:25 7:33 (3 exact over the day) |
| 312 | 312 | 480 | Sadov, Stráň → terminál | EMPTY | hand | 13:50(-) 17:20(-) |  | IRREGULAR |
| 313 | 313 | 120 | Vojkovice, Jakubov, škola → terminál | EMPTY | hand | 16:10(-) | 16:05 16:40 | FIXABLE: every 90 0:10 1:05 (4 exact over the day) |
| 313 | 313 Šemnice | 480 | Vojkovice, Jakubov, škola → most | EMPTY | hand | 12:52(-) | 14:24 16:05 16:40 18:10 19:55 | FIXABLE: every 480 0:05 0:40 2:10 3:55 6:24 (5 exact over the day) |
| 313 | 313 Šemnice | 480 | Šemnice, most → škola | EMPTY | hand | 13:20(-) | 13:49 15:34 17:33 19:27 | FIXABLE: every 480 1:33 3:27 5:49 7:34 (4 exact over the day) |
| 314 | 314 | 90 | Ostrov, náměstí → Lučiny | EMPTY | hand | 16:55(-) | 16:30 | FIXABLE: every 90 0:00 (2 exact over the day) |
| 314 | 314 | 90 | Doupovské Hradiště, Lučiny → náměstí | EMPTY | hand | 16:15(-) | 15:56 | FIXABLE: every 480 7:56 (1 exact over the day) |
| 315 | 315 | 90 | Ostrov, náměstí → kino | EMPTY | hand | 15:50(-) 17:20(-) |  | IRREGULAR |
| 315 | 315 | 90 | Perštejn, kino → náměstí | EMPTY | hand | 16:35(-) |  | IRREGULAR |
| 401 | 401 | 120 | Karlovy Vary, terminál → železniční stanice | EMPTY | hand | 16:00(-) | 16:05 | FIXABLE: every 90 1:05 (2 exact over the day) |
| 401 | 401 | 120 | Žlutice, železniční stanice → terminál | EMPTY | hand | 17:00(-) | 17:10 | FIXABLE: every 360 5:10 (2 exact over the day) |
| 401 | 401 Bražec | 120 | Žlutice, železniční stanice → terminál | EMPTY | hand | 16:00(-) | 16:10 | FIXABLE: every 480 0:10 (2 exact over the day) |
| 401 | 401 Čichalov | 480 | Žlutice, železniční stanice → náměstí | FEWER | hand | 12:45 | 12:30 12:45 13:50 15:15 16:10 17:10 | FIXABLE: every 480 0:10 1:10 4:30 4:45 5:50 7:15 (7 exact over the day) |
| 402 | 402 + 403 | 480 | Valeč → železniční stanice | EMPTY | hand | 13:46(-) 15:20 | 14:20 15:19 | FIXABLE: every 480 6:20 7:19 (2 exact over the day) |
| 402 | 402 Radošov | 480 | Bochov, náměstí → náměstí | EMPTY | hand | 12:15(-) |  | IRREGULAR |
| 402 | 402 Radošov | 480 | Bochov, náměstí → náměstí | EMPTY | hand | 15:20(-) |  | IRREGULAR |
| 403 | 403 | 480 | Lubenec, Karlovarská → Bošov | EMPTY | hand | 16:50(-) | 13:57 16:05 | FIXABLE: every 480 0:05 5:57 (2 exact over the day) |
| 404 | 404 | 480 | Žlutice, železniční stanice → železniční stanice | EMPTY | hand | 15:15 16:05(-) 18:00 | 15:15 18:00 | FIXABLE: every 480 2:00 7:15 (2 exact over the day) |
| 405 | 405 | 480 | Toužim, autobusová stanice → hostinec Zlaté hrábě | EMPTY | hand | 13:45(-) 15:15(-) 17:10 | 17:10 | FIXABLE: every 480 1:10 (1 exact over the day) |
| 405 | 405 | 480 | Žlutice, hostinec Zlaté hrábě → autobusová stanice | EMPTY | hand | 14:42(-) 16:26(-) 18:30(-) |  | IRREGULAR |
| 405 | 405 Prohoř | 480 | Toužim, autobusová stanice → železniční stanice | FEWER | hand | 14:30 | 13:45 14:30 15:15 17:10 | FIXABLE: every 480 1:10 5:45 6:30 7:15 (4 exact over the day) |
| 405 | 405 Prohoř | 480 | Žlutice, železniční stanice → Brložec | FEWER | hand | 15:20 | 12:39 15:20 16:30 | FIXABLE: every 480 0:30 4:39 7:20 (3 exact over the day) |
| 405 | 405 Prohoř | 480 | Štědrá, Brložec → hostinec Zlaté hrábě | EMPTY | hand | 16:00(-) | 17:19 | FIXABLE: every 480 1:19 (1 exact over the day) |
| 409 | 409 Sovolusky | 120 | Bochov, náměstí → autobusová stanice | EMPTY | hand | 16:10(-) | 16:17 | FIXABLE: every 480 0:17 (1 exact over the day) |
| 415 | 415 | 120 | Toužim, autobusová stanice → autobusová stanice | EMPTY | hand | 15:10(-) | 13:50 14:33 | FIXABLE: every 480 5:50 6:33 (2 exact over the day) |
| 415 | 415 Teplá | 120 | Toužim, autobusová stanice → železniční stanice | EMPTY | hand | 14:10(-) | 13:50 14:33 15:45 | FIXABLE: every 180 0:45 1:50 2:33 (4 exact over the day) |
| 408 | 408 | 480 | Toužim, autobusová stanice → železniční stanice | EMPTY | hand | 18:50(-) | 14:10 | FIXABLE: every 480 6:10 (1 exact over the day) |
| 408 | 408 | 480 | Toužim, autobusová stanice → Louka | EMPTY | hand | 14:10(-) |  | IRREGULAR |
| 408 | 408 | 480 | Nová Ves u Bečova, Louka → autobusová stanice | EMPTY | hand | 15:15(-) |  | IRREGULAR |
| 408 | 408 Otročín | 480 | Toužim, autobusová stanice → autobusová stanice | EMPTY | hand | 16:25(-) |  | IRREGULAR |
| 408 | 408 Otročín | 480 | Toužim, autobusová stanice → autobusová stanice | EMPTY | hand | 18:30(-) |  | IRREGULAR |
| 411 | 411 | 240 | Pila, restaurace → terminál | EMPTY | hand | 14:00(-) | 13:50 15:49 | FIXABLE: every 180 0:49 1:50 (2 exact over the day) |
| 411 | 411 | 240 | Karlovy Vary, terminál → Javorná | EMPTY | hand | 14:37(-) | 14:30 | FIXABLE: every 240 2:30 (2 exact over the day) |
| 411 | 411 | 240 | Bochov, Javorná → terminál | EMPTY | hand | 15:35(-) | 15:30 | FIXABLE: every 480 7:30 (1 exact over the day) |
| 412 | 410 + 412 | 480 | Karlovy Vary, terminál → Hlinky | FEWER | hand | 14:10 | 13:00 14:10 15:10 17:10 19:10 | FIXABLE: every 360 1:00 2:10 3:10 5:10 (7 exact over the day) |
| 412 | 410 + 412 | 480 | Stanovice, Hlinky → terminál | FEWER | hand | 15:20 | 12:46 14:26 15:20 16:20 18:20 | FIXABLE: every 480 0:20 2:20 4:46 6:26 7:20 (5 exact over the day) |
| 414 | 414 | 480 | Bochov, náměstí → náměstí | EMPTY | hand | 13:19(-) |  | IRREGULAR |
| 414 | 414 | 480 | Bochov, náměstí → náměstí | EMPTY | hand | 14:10(-) |  | IRREGULAR |
| 414 | 414 Těšetice | 480 | Bochov, náměstí → náměstí | EMPTY | hand | 14:05(-) 16:06(-) |  | IRREGULAR |
| 414 | 414 Těšetice | 480 | Bochov, náměstí → náměstí | EMPTY | hand | 14:40 16:40(-) | 14:40 | FIXABLE: every 480 6:40 (2 exact over the day) |
| 426001 | MHD Ostrov 1 | 80 | Ostrov, Nemocnice → Průmyslová zóna II | EMPTY | hand | 13:45(-) 15:05 | 13:30 15:06 | FIXABLE: every 96 0:42 (2 exact over the day) |
| 426001 | MHD Ostrov 1 | 80 | Ostrov, Průmyslová zóna II → Nemocnice | EMPTY | hand | 14:08(-) 15:28(-) | 14:13 15:19 | FIXABLE: every 240 2:13 3:19 (3 exact over the day) |
| 427001 | MHD Jáchymov 1 | 480 | Jáchymov, Škola → radnice | FEWER | hand | 12:10 14:00 | 12:10 13:21 14:00 14:48 | FIXABLE: every 480 4:10 5:21 6:00 6:48 (4 exact over the day) |

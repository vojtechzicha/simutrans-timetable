# Step 4 audit, ODIS regional sheets

Timed legs: 139; ok 44, EMPTY 93, MORE 1, FEWER 1; failing legs FIXABLE 88, IRREGULAR 7. (-) = window slot without a real departure within 3 min.

## slovacko: 139 timed legs, 44 ok, 93 EMPTY, 1 MORE, 1 FEWER (0 auto, 139 hand); failing: 88 FIXABLE, 7 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 805303 | MHD Uherské Hradiště 3 | 30 | Uherské Hradiště, Na Rybníku → obchodní zóna | EMPTY | hand | 13:05(-) 13:35 14:05 14:35 15:05 15:35 16:05(-) 16:35(-) 17:05 17:35 18:05(-) 18:35 | 13:35 14:05 14:35 15:05 15:35 16:12 16:42 17:05 17:35 18:10 18:35 | FIXABLE: every 240 0:12 0:42 1:05 1:35 2:05 2:35 3:05 3:35 (16 exact over the day) |
| 805304 | MHD Uherské Hradiště 4 | 30 | Uherské Hradiště, Štěpnice, Za Alejí → náves | MORE | hand | 13:02(-) 13:32 14:02 14:32 15:02 15:32 16:02 16:32 17:02 17:32 18:02(-) 18:32 | 13:32 14:05 14:32 15:02 15:32 16:02 16:32 17:02 17:32 18:32 | FIXABLE: every 180 0:32 1:32 2:02 2:05 2:32 (20 exact over the day) |
| 805314 | MHD Uherské Hradiště 14 | 480 | Uherské Hradiště, Jarošov, náves → Let | EMPTY | hand | 13:10(-) |  | IRREGULAR |
| 300 | 300 | 60 | Staré Město, železniční stanice → Petříkovec | FEWER | hand | 13:05 14:05 15:05 16:05 17:05 18:05 | 13:05 14:05 15:05 16:05 17:05 17:35 18:05 18:35 | FIXABLE: every 180 0:05 1:05 2:05 2:35 (15 exact over the day) |
| 300 | 300 | 60 | Staré Město, železniční stanice → střed | EMPTY | hand | 13:35 14:35 15:35 16:35 17:35(-) 18:35(-) | 13:35 14:35 15:35 16:35 | FIXABLE: every 480 0:35 5:35 6:35 7:35 (4 exact over the day) |
| 374 | 374 | 90 | Uherské Hradiště, autobusové nádraží → Jalubí | EMPTY | hand | 13:25(-) 14:55(-) 16:25 17:55(-) | 13:10 13:40 15:10 16:25 17:10 18:20 | FIXABLE: every 480 0:25 1:10 2:20 5:10 5:40 7:10 (6 exact over the day) |
| 374 | 374 | 90 | Jalubí → autobusové nádraží | EMPTY | hand | 13:05(-) 14:35(-) 16:05(-) 17:35(-) | 14:00 14:25 14:50 15:20 15:50 | FIXABLE: every 480 6:00 6:25 6:50 7:20 7:50 (7 exact over the day) |
| 374 | 374 Tovární | 90 | Uherské Hradiště, autobusové nádraží → Jalubí | EMPTY | hand | 13:58(-) 15:28 16:58(-) 18:28(-) | 14:25 14:50 15:30 | FIXABLE: every 480 6:25 6:50 7:30 (3 exact over the day) |
| 374 | 374 Tovární | 90 | Jalubí → autobusové nádraží | EMPTY | hand | 13:36 15:06(-) 16:36(-) 18:06(-) | 13:35 15:20 16:45 17:35 18:45 | FIXABLE: every 240 0:45 1:35 2:45 3:20 (5 exact over the day) |
| 374 | 374 Let | 480 | Kunovice, Let → Jalubí | EMPTY | hand | 13:25 14:45 16:55(-) | 13:25 14:45 | FIXABLE: every 480 5:25 6:45 (2 exact over the day) |
| 374 | 374 Let | 480 | Jalubí → Let | EMPTY | hand | 12:53 14:00(-) 15:50 | 12:53 15:50 | FIXABLE: every 480 4:53 7:50 (2 exact over the day) |
| 375 | 375 | 60 | Uherské Hradiště, autobusové nádraží → točna | EMPTY | hand | 13:30(-) 14:30(-) 15:30(-) 16:30(-) 17:30(-) 18:30(-) | 13:50 14:45 15:35 16:25 17:25 18:20 | FIXABLE: every 480 0:25 1:25 2:20 5:50 6:45 7:35 (7 exact over the day) |
| 375 | 375 | 60 | Salaš, točna → autobusové nádraží | EMPTY | hand | 13:30(-) 14:30 15:30(-) 16:30 17:30(-) 18:30(-) | 14:30 15:35 16:30 18:05 18:55 | FIXABLE: every 480 0:30 2:05 2:55 6:30 7:35 (6 exact over the day) |
| 376 | 376 | 80 | Uherské Hradiště, autobusové nádraží → hájenka | EMPTY | hand | 13:15 14:35(-) 15:55(-) 17:15(-) 18:35 | 13:15 15:00 16:25 18:35 | FIXABLE: every 480 0:25 2:35 5:15 7:00 (4 exact over the day) |
| 376 | 376 | 80 | Kudlovice, Dolina, hájenka → autobusové nádraží | EMPTY | hand | 14:10 15:30(-) 16:50 18:10(-) | 13:15 14:10 15:35 16:50 | FIXABLE: every 480 0:50 5:15 6:10 7:35 (4 exact over the day) |
| 377 | 377 | 60 | Uherské Hradiště, autobusové nádraží → horní konec | EMPTY | hand | 13:20(-) 14:20(-) 15:20(-) 16:20(-) 17:20 18:20(-) | 13:35 14:40 15:10 16:25 17:20 | FIXABLE: every 480 0:25 1:20 5:35 6:40 7:10 (5 exact over the day) |
| 377 | 377 | 60 | Jankovice, horní konec → autobusové nádraží | EMPTY | hand | 13:56(-) 14:56(-) 15:56(-) 16:56(-) 17:56(-) 18:56(-) | 14:20 15:47 16:45 | FIXABLE: every 480 0:45 6:20 7:47 (3 exact over the day) |
| 361 | 361 | 60 | Uherské Hradiště, autobusové nádraží → náměstí | EMPTY | hand | 13:25(-) 14:25(-) 15:25(-) 16:25(-) 17:25(-) 18:25 | 13:30 14:10 15:10 15:35 16:40 17:30 18:25 | FIXABLE: every 360 0:25 1:30 2:10 3:10 3:35 4:40 5:30 (10 exact over the day) |
| 361 | 361 | 60 | Buchlovice, náměstí → autobusové nádraží | EMPTY | hand | 13:57(-) 14:57 15:57(-) 16:57(-) 17:57(-) 18:57 | 13:25 14:15 15:00 16:30 17:15 18:10 | FIXABLE: every 360 0:10 1:25 2:15 3:00 4:30 5:15 (8 exact over the day) |
| 360 | 360 + 361 | 480 | Uherské Hradiště, autobusové nádraží → náměstí | EMPTY | hand | 13:05(-) |  | IRREGULAR |
| 360 | 360 + 361 | 480 | Střílky, náměstí → autobusové nádraží | EMPTY | hand | 12:10(-) |  | IRREGULAR |
| 365 | 365 | 40 | Uherské Hradiště, autobusové nádraží → Ořechov | EMPTY | hand | 13:09(-) 13:49 14:29 15:09(-) 15:49(-) 16:29 17:09(-) 17:49(-) 18:29 | 13:52 14:20 14:30 14:45 15:05 15:30 16:30 17:30 18:30 | FIXABLE: every 480 0:30 1:30 2:30 5:52 6:20 6:30 6:45 7:30 (11 exact over the day) |
| 365 | 365 | 40 | Ořechov → autobusové nádraží | EMPTY | hand | 13:10(-) 13:50(-) 14:30(-) 15:10(-) 15:50(-) 16:30(-) 17:10 17:50(-) 18:30(-) | 13:40 14:25 15:15 15:40 17:10 18:12 | FIXABLE: every 480 1:10 2:12 5:40 6:25 7:15 7:40 (6 exact over the day) |
| 366 | 366 | 40 | Uherské Hradiště, autobusové nádraží → Osvětimany | EMPTY | hand | 13:20(-) 14:00(-) 14:40 15:20(-) 16:00(-) 16:40(-) 17:20 18:00(-) 18:40(-) | 13:30 14:25 14:40 14:50 16:25 17:20 18:25 | FIXABLE: every 480 0:25 1:20 2:25 5:30 6:25 6:40 6:50 (8 exact over the day) |
| 366 | 366 | 40 | Osvětimany → autobusové nádraží | EMPTY | hand | 13:20(-) 14:00(-) 14:40(-) 15:20(-) 16:00(-) 16:40(-) 17:20(-) 18:00(-) 18:40(-) | 13:05 14:06 15:07 15:40 17:10 18:07 | FIXABLE: every 480 1:10 2:07 5:05 6:06 7:07 7:40 (6 exact over the day) |
| 366 | 366 Hostějov | 480 | Osvětimany → autobusové nádraží | EMPTY | hand | 13:55(-) |  | IRREGULAR |
| 180 | 180 | 30 | Uherské Hradiště, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:10(-) 13:40(-) 14:10(-) 14:40(-) 15:10(-) 15:40(-) 16:10(-) 16:40(-) 17:10(-) 17:40(-) 18:10 18:40(-) | 13:05 13:30 14:15 14:45 15:50 16:25 18:10 | FIXABLE: every 480 0:25 2:10 5:05 5:30 6:15 6:45 7:50 (8 exact over the day) |
| 180 | 180 | 30 | Zlín, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:10(-) 13:40(-) 14:10 14:40(-) 15:10 15:40(-) 16:10 16:40(-) 17:10(-) 17:40(-) 18:10(-) 18:40(-) | 13:30 14:10 14:35 15:10 15:45 16:10 16:50 17:20 18:15 | FIXABLE: every 360 0:15 1:30 2:10 2:35 3:10 3:45 4:10 4:50 (9 exact over the day) |
| 185 | 185 | 80 | Uherské Hradiště, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:35 14:55(-) 16:15(-) 17:35(-) 18:55(-) | 13:35 14:45 16:10 | FIXABLE: every 360 1:35 2:45 4:10 (4 exact over the day) |
| 185 | 185 | 80 | Otrokovice, Baťov, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:40(-) 15:00 16:20(-) 17:40(-) | 13:55 14:15 15:00 17:05 18:05 | FIXABLE: every 480 1:05 2:05 5:55 6:15 7:00 (5 exact over the day) |
| 385 | 385 + 185 | 120 | Velký Ořechov, autobusová stanice → Bílovice | EMPTY | hand | 14:52(-) 16:52(-) 18:52(-) | 16:05 16:45 | FIXABLE: every 480 0:05 0:45 (2 exact over the day) |
| 385 | 385 + 185 | 120 | Otrokovice, Baťov, autobusové nádraží → Bílovice | EMPTY | hand | 13:56 15:56(-) 17:56(-) | 13:55 14:15 15:00 17:05 18:05 | FIXABLE: every 480 1:05 2:05 5:55 6:15 7:00 (5 exact over the day) |
| 380 | 380 | 80 | Uherské Hradiště, autobusové nádraží → Zlámanec | EMPTY | hand | 13:25(-) 14:45(-) 16:05 17:25(-) 18:45(-) | 14:35 15:10 16:05 17:15 | FIXABLE: every 480 0:05 1:15 6:35 7:10 (4 exact over the day) |
| 380 | 380 | 80 | Zlámanec → autobusové nádraží | EMPTY | hand | 14:08(-) 15:28(-) 16:48(-) 18:08 | 15:20 15:50 18:10 | FIXABLE: every 288 0:56 1:26 (3 exact over the day) |
| 381 | 381 | 120 | Uherské Hradiště, autobusové nádraží → Zlámanec | EMPTY | hand | 13:32(-) 15:32(-) 17:32(-) | 15:40 18:10 | FIXABLE: every 480 2:10 7:40 (2 exact over the day) |
| 381 | 381 | 120 | Zlámanec → autobusové nádraží | EMPTY | hand | 14:20 16:20(-) 18:20(-) | 14:20 | FIXABLE: every 480 6:20 (1 exact over the day) |
| 382 | 382 + 381 | 480 | Uherský Brod, dopravní terminál → točna | EMPTY | hand | 13:25 16:05(-) | 13:25 | FIXABLE: every 480 5:25 (1 exact over the day) |
| 382 | 382 + 381 | 480 | Uherské Hradiště, autobusové nádraží → dopravní terminál | EMPTY | hand | 15:00 17:25(-) | 15:00 | FIXABLE: every 480 7:00 (1 exact over the day) |
| 382 | 382 + 185 | 480 | Uherský Brod, dopravní terminál → Bílovice | EMPTY | hand | 15:05 17:55(-) | 15:05 | FIXABLE: every 480 7:05 (1 exact over the day) |
| 382 | 382 + 185 | 480 | Otrokovice, Baťov, autobusové nádraží → Bílovice | EMPTY | hand | 16:10(-) 19:05 | 19:05 | FIXABLE: every 480 3:05 (1 exact over the day) |
| 350 | 350 | 480 | Uherský Brod, dopravní terminál → autobusové nádraží | EMPTY | hand | 13:05(-) 15:00 | 15:00 | FIXABLE: every 480 7:00 (1 exact over the day) |
| 351 | 351 | 90 | Uherské Hradiště, autobusové nádraží → horní konec | EMPTY | hand | 13:30(-) 15:00(-) 16:30 18:00(-) | 14:45 15:50 16:30 18:15 | FIXABLE: every 480 0:30 2:15 6:45 7:50 (4 exact over the day) |
| 351 | 351 | 90 | Vlčnov, horní konec → autobusové nádraží | EMPTY | hand | 14:19(-) 15:49(-) 17:19 18:49(-) | 15:40 17:20 | FIXABLE: every 480 1:20 7:40 (2 exact over the day) |
| 351 | 351 Uherský Brod | 480 | Uherský Brod, dopravní terminál → autobusové nádraží | EMPTY | hand | 14:20 17:05(-) | 14:20 | FIXABLE: every 480 6:20 (1 exact over the day) |
| 351 | 351 + 356 | 480 | Uherské Hradiště, autobusové nádraží → Popovice | EMPTY | hand | 13:55 15:00 16:02(-) | 13:55 15:00 | FIXABLE: every 480 5:55 7:00 (2 exact over the day) |
| 351 | 351 + 356 | 480 | Popovice → Let | EMPTY | hand | 14:25 15:30 16:29(-) | 14:25 15:30 | FIXABLE: every 480 6:25 7:30 (2 exact over the day) |
| 353 | 353 | 60 | Uherský Brod, dopravní terminál → sokolovna | EMPTY | hand | 13:46(-) 14:46(-) 15:46(-) 16:46(-) 17:46(-) 18:46(-) | 14:15 14:50 15:33 16:35 17:15 18:25 | FIXABLE: every 288 0:26 1:09 2:11 2:51 4:01 4:39 (6 exact over the day) |
| 353 | 353 | 60 | Vlčnov, sokolovna → dopravní terminál | EMPTY | hand | 13:20(-) 14:20(-) 15:20(-) 16:20(-) 17:20(-) 18:20(-) | 13:01 | FIXABLE: every 480 5:01 (1 exact over the day) |
| 353 | 353 + 351 | 480 | Uherský Brod, dopravní terminál → křižovatka | EMPTY | hand | 13:35(-) 14:47(-) |  | IRREGULAR |
| 353 | 353 Hluk | 480 | Hluk, hostinec → dopravní terminál | EMPTY | hand | 13:02 15:45(-) | 13:02 | FIXABLE: every 480 5:02 (1 exact over the day) |
| 346 | 346 + 353 | 480 | Uherský Brod, dopravní terminál → hostinec | EMPTY | hand | 13:55 14:56(-) | 13:55 | FIXABLE: every 480 5:55 (1 exact over the day) |
| 352 | 352 | 80 | Uherské Hradiště, autobusové nádraží → Květná | EMPTY | hand | 13:10(-) 14:30(-) 15:50(-) 17:10(-) 18:30(-) | 13:40 14:15 15:30 15:55 18:25 | FIXABLE: every 360 0:25 1:40 2:15 3:30 3:55 (6 exact over the day) |
| 352 | 352 | 80 | Strání, Květná → autobusové nádraží | EMPTY | hand | 13:25 14:45(-) 16:05(-) 17:25(-) 18:45(-) | 13:25 | FIXABLE: every 480 5:25 (1 exact over the day) |
| 355 | 355 | 60 | Uherské Hradiště, autobusové nádraží → pošta | EMPTY | hand | 13:22(-) 14:22 15:22(-) 16:22(-) 17:22(-) 18:22(-) | 13:45 14:20 14:50 16:15 16:30 17:15 | FIXABLE: every 480 0:15 0:30 1:15 5:45 6:20 6:50 (7 exact over the day) |
| 355 | 355 | 60 | Boršice u Blatnice, pošta → autobusové nádraží | EMPTY | hand | 13:20(-) 14:20(-) 15:20(-) 16:20 17:20 18:20(-) | 14:15 14:55 16:22 17:20 | FIXABLE: every 480 0:22 1:20 6:15 6:55 (4 exact over the day) |
| 356 | 356 | 60 | Uherské Hradiště, autobusové nádraží → Autopal | EMPTY | hand | 13:10(-) 14:10(-) 15:10(-) 16:10(-) 17:10(-) 18:10(-) | 13:15 14:25 15:00 15:25 16:15 17:45 | FIXABLE: every 360 1:15 2:25 3:00 3:25 4:15 5:45 (8 exact over the day) |
| 356 | 356 | 60 | Hluk, Autopal → autobusové nádraží | EMPTY | hand | 13:10(-) 14:10 15:10(-) 16:10(-) 17:10(-) 18:10(-) | 14:10 15:15 | FIXABLE: every 480 6:10 7:15 (2 exact over the day) |
| 956 | 956 | 40 | Uherské Hradiště, autobusové nádraží → železniční stanice | EMPTY | hand | 13:20(-) 14:00(-) 14:40(-) 15:20 16:00(-) 16:40(-) 17:20 18:00(-) 18:40(-) | 13:40 14:25 15:20 16:15 17:20 18:10 | FIXABLE: every 360 0:10 1:40 2:25 3:20 4:15 5:20 (7 exact over the day) |
| 956 | 956 | 40 | Veselí nad Moravou, železniční stanice → autobusové nádraží | EMPTY | hand | 13:21(-) 14:01(-) 14:41(-) 15:21(-) 16:01(-) 16:41(-) 17:21(-) 18:01(-) 18:41(-) | 13:30 14:25 15:25 16:25 17:25 | FIXABLE: every 480 0:25 1:25 5:30 6:25 7:25 (5 exact over the day) |
| 900 | 900 | 120 | Staré Hutě, Obecní úřad → autobusová stanice | EMPTY | hand | 13:30 15:30(-) 17:30(-) | 13:30 15:45 17:05 | FIXABLE: every 480 1:05 5:30 7:45 (3 exact over the day) |
| 900 | 900 | 120 | Kyjov, autobusová stanice → Obecní úřad | EMPTY | hand | 14:35 16:35(-) 18:35(-) | 14:35 16:25 18:30 | FIXABLE: every 480 0:25 2:30 6:35 (5 exact over the day) |
| 900 | 900 Koryčany | 90 | Koryčany, u hřiště → autobusová stanice | EMPTY | hand | 14:03 15:33(-) 17:03(-) 18:33(-) | 13:00 13:43 14:03 15:57 17:20 | FIXABLE: every 480 1:20 5:00 5:43 6:03 7:57 (5 exact over the day) |
| 900 | 900 Koryčany | 90 | Kyjov, autobusová stanice → u hřiště | EMPTY | hand | 13:15(-) 14:45 16:15(-) 17:45(-) | 13:35 14:35 14:45 15:45 16:25 17:05 18:30 | FIXABLE: every 480 0:25 1:05 2:30 5:35 6:35 6:45 7:45 (11 exact over the day) |
| 320 | 320 | 60 | Uherský Brod, Újezdec, železniční stanice → Havřice | EMPTY | hand | 13:49(-) 14:49(-) 15:49 16:49(-) 17:49(-) 18:49(-) | 13:10 14:15 14:55 15:50 16:40 17:45 18:45 | FIXABLE: every 360 0:45 1:10 2:15 2:55 3:50 4:40 5:45 (8 exact over the day) |
| 320 | 320 | 60 | Uherský Brod, Havřice → železniční stanice | EMPTY | hand | 13:25(-) 14:25(-) 15:25 16:25(-) 17:25(-) 18:25 | 14:30 15:25 16:15 17:05 18:25 | FIXABLE: every 288 0:06 1:01 1:51 2:41 4:01 (5 exact over the day) |
| 321 | 321 | 60 | Uherský Brod, dopravní terminál → Slovácké strojírny | EMPTY | hand | 13:05 14:05(-) 15:05(-) 16:05(-) 17:05(-) 18:05(-) | 13:05 | FIXABLE: every 480 5:05 (1 exact over the day) |
| 321 | 321 | 60 | Uherský Brod, Slovácké strojírny → dopravní terminál | EMPTY | hand | 13:41 14:41 15:41(-) 16:41(-) 17:41(-) 18:41(-) | 13:43 14:38 15:35 | FIXABLE: every 288 0:14 1:11 (3 exact over the day) |
| 323 | 323 + 322 | 480 | Uherský Brod, dopravní terminál → dopravní terminál | EMPTY | hand | 15:05(-) |  | IRREGULAR |
| 330 | 330 | 80 | Uherský Brod, dopravní terminál → Vyškovec | EMPTY | hand | 13:32(-) 14:52(-) 16:12 17:32(-) 18:52(-) | 13:45 15:00 15:45 16:15 18:30 | FIXABLE: every 480 0:15 2:30 5:45 7:00 7:45 (6 exact over the day) |
| 330 | 330 | 80 | Vyškovec → dopravní terminál | EMPTY | hand | 14:11(-) 15:31(-) 16:51(-) 18:11(-) | 14:30 15:54 | FIXABLE: every 480 6:30 7:54 (2 exact over the day) |
| 330 | 330 Vápenice | 480 | Starý Hrozenkov, kulturní dům → točna | EMPTY | hand | 12:38 15:33 18:10(-) | 12:38 15:33 | FIXABLE: every 480 4:38 7:33 (2 exact over the day) |
| 330 | 330 Vápenice | 480 | Vápenice, točna → kulturní dům | EMPTY | hand | 12:47 15:40 18:17(-) | 12:47 15:40 | FIXABLE: every 480 4:47 7:40 (2 exact over the day) |
| 331 | 331 | 80 | Uherský Brod, dopravní terminál → Olšovec | EMPTY | hand | 13:45(-) 15:05 16:25(-) 17:45(-) | 15:05 17:25 | FIXABLE: every 240 3:05 (2 exact over the day) |
| 331 | 331 | 80 | Březová, Olšovec → dopravní terminál | EMPTY | hand | 13:10(-) 14:30(-) 15:50(-) 17:10(-) 18:30 | 15:55 18:30 | FIXABLE: every 480 2:30 7:55 (2 exact over the day) |
| 341 | 341 | 480 | Uherský Brod, dopravní terminál → Olšovec | EMPTY | hand | 13:49(-) 15:00 | 15:00 | FIXABLE: every 480 7:00 (1 exact over the day) |
| 341 | 341 | 480 | Březová, Olšovec → dopravní terminál | EMPTY | hand | 13:10 14:26(-) | 13:10 | FIXABLE: every 480 5:10 (1 exact over the day) |
| 333 | 333 + 343 | 60 | Uherský Brod, dopravní terminál → Volenov | EMPTY | hand | 13:05(-) 14:05(-) 15:05(-) 16:05(-) 17:05(-) 18:05(-) | 13:55 14:30 15:10 16:15 17:18 | FIXABLE: every 288 0:06 0:46 1:51 2:54 4:19 (5 exact over the day) |
| 333 | 333 + 343 | 60 | Suchá Loz, Volenov → dopravní terminál | EMPTY | hand | 13:35(-) 14:35 15:35 16:35(-) 17:35(-) 18:35(-) | 14:34 15:35 16:04 | FIXABLE: every 480 0:04 6:34 7:35 (3 exact over the day) |
| 333 | 333 + 343 Nivnice | 480 | Uherský Brod, dopravní terminál → dopravní terminál | EMPTY | hand | 15:45(-) |  | IRREGULAR |
| 340 | 340 | 40 | Uherský Brod, dopravní terminál → Květná | EMPTY | hand | 13:20(-) 14:00(-) 14:40 15:20 16:00(-) 16:40(-) 17:20 18:00(-) 18:40(-) | 13:50 14:40 15:05 15:20 16:20 17:22 18:25 | FIXABLE: every 480 0:20 1:22 2:25 5:50 6:40 7:05 7:20 (8 exact over the day) |
| 340 | 340 | 40 | Strání, Květná → dopravní terminál | EMPTY | hand | 13:20(-) 14:00(-) 14:40(-) 15:20(-) 16:00(-) 16:40(-) 17:20(-) 18:00(-) 18:40(-) | 14:15 | FIXABLE: every 480 6:15 (1 exact over the day) |
| 342 | 342 | 90 | Uherský Brod, dopravní terminál → Květná | EMPTY | hand | 13:30 15:00(-) 16:30 18:00(-) | 13:33 15:05 16:30 17:30 | FIXABLE: every 360 1:33 3:05 4:30 5:30 (6 exact over the day) |
| 342 | 342 | 90 | Strání, Květná → dopravní terminál | EMPTY | hand | 14:12(-) 15:42(-) 17:12(-) 18:42(-) | 13:50 15:50 18:10 | FIXABLE: every 480 2:10 5:50 7:50 (3 exact over the day) |
| 345 | 345 | 80 | Uherský Brod, dopravní terminál → točna | EMPTY | hand | 13:10(-) 14:30(-) 15:50 17:10(-) 18:30 | 13:33 14:40 15:50 18:30 | FIXABLE: every 360 0:30 1:33 2:40 3:50 (5 exact over the day) |
| 345 | 345 | 80 | Horní Němčí, točna → dopravní terminál | EMPTY | hand | 13:50(-) 15:10(-) 16:30(-) 17:50(-) | 14:13 15:15 16:25 | FIXABLE: every 288 0:51 2:01 4:37 (3 exact over the day) |
| 390 | 390 | 120 | Uherský Brod, dopravní terminál → Zeveta | EMPTY | hand | 13:05(-) 15:05 17:05(-) | 13:35 15:05 17:20 | FIXABLE: every 480 1:20 5:35 7:05 (3 exact over the day) |
| 390 | 390 | 120 | Bojkovice, Zeveta → dopravní terminál | EMPTY | hand | 14:01(-) 16:01(-) 18:01(-) | 13:55 14:20 16:08 | FIXABLE: every 480 0:08 5:55 6:20 (3 exact over the day) |
| 391 | 391 | 90 | Bojkovice, Zeveta → autobusová stanice | EMPTY | hand | 14:11(-) 15:41(-) 17:11(-) 18:41(-) | 13:40 14:30 16:35 17:20 | FIXABLE: every 480 0:35 1:20 5:40 6:30 (5 exact over the day) |
| 391 | 391 | 90 | Luhačovice, autobusová stanice → Zeveta | EMPTY | hand | 13:40(-) 15:10(-) 16:40(-) 18:10(-) | 13:50 15:40 18:17 | FIXABLE: every 480 2:17 5:50 7:40 (3 exact over the day) |
| 395 | 395 | 80 | Bojkovice, Zeveta → točna | EMPTY | hand | 13:30(-) 14:50(-) 16:10(-) 17:30 18:50(-) | 13:37 14:37 15:20 16:28 17:30 18:40 | FIXABLE: every 360 0:40 1:37 2:37 3:20 4:28 5:30 (8 exact over the day) |
| 395 | 395 | 80 | Komňa, točna → Zeveta | EMPTY | hand | 14:15(-) 15:35(-) 16:55(-) 18:15 | 13:15 14:05 15:55 17:14 18:15 | FIXABLE: every 480 1:14 2:15 5:15 6:05 7:55 (6 exact over the day) |
| 395 | 395 Hribovny | 480 | Bojkovice, Zeveta → točna | EMPTY | hand | 15:05(-) 16:28 19:34(-) | 16:28 | FIXABLE: every 480 0:28 (1 exact over the day) |
| 397 | 397 | 90 | Bojkovice, železniční stanice → kulturní dům | EMPTY | hand | 13:12(-) 14:42 16:12(-) 17:42(-) | 14:40 16:33 17:35 | FIXABLE: every 480 0:33 1:35 6:40 (3 exact over the day) |
| 397 | 397 | 90 | Starý Hrozenkov, kulturní dům → železniční stanice | EMPTY | hand | 13:57(-) 15:27(-) 16:57(-) 18:27(-) | 15:40 | FIXABLE: every 360 3:40 (2 exact over the day) |
| 397 | 397 Bzová | 480 | Bojkovice, Zeveta → střed | EMPTY | hand | 13:00 13:40 15:21(-) | 13:00 13:40 | FIXABLE: every 480 5:00 5:40 (2 exact over the day) |

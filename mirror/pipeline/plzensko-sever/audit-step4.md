# Step 4 audit, ODIS regional sheets

Timed legs: 213; ok 121, EMPTY 80, MORE 0, FEWER 12; failing legs FIXABLE 70, IRREGULAR 22. (-) = window slot without a real departure within 3 min.

## plzensko-sever: 213 timed legs, 121 ok, 80 EMPTY, 0 MORE, 12 FEWER (0 auto, 213 hand); failing: 70 FIXABLE, 22 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 055 | 055 | 40 | Plzeň, CAN → konečná | EMPTY | hand | 15:30(-) 16:10 16:50(-) | 15:45 16:10 16:40 17:00 | FIXABLE: every 160 0:10 0:40 1:00 2:25 (11 exact over the day) |
| 055 | 055 | 40 | Tlučná, konečná → CAN | EMPTY | hand | 16:00(-) 16:40 17:20(-) | 15:45 16:15 16:40 17:10 17:27 | FIXABLE: every 160 0:15 0:40 1:10 1:27 2:25 (8 exact over the day) |
| 066 | 066 | 40 | Plzeň, CAN → U hřiště | EMPTY | hand | 15:50(-) 16:30(-) 17:10(-) | 15:30 16:25 17:25 | FIXABLE: every 160 0:25 1:25 2:10 (5 exact over the day) |
| 066 | 066 | 40 | Vejprnice, U hřiště → CAN | EMPTY | hand | 15:48(-) 16:28(-) 17:08(-) | 15:59 16:49 | FIXABLE: every 160 0:49 2:39 (3 exact over the day) |
| 531 | 531 | 480 | Plzeň, CAN → Heřmanova Huť | FEWER | hand | 13:45 16:45 18:45 | 12:50 13:45 15:05 16:45 18:45 | FIXABLE: every 480 0:45 2:45 4:50 5:45 7:05 (6 exact over the day) |
| 531 | 531 | 480 | Heřmanova Huť → CAN | EMPTY | hand | 15:35 17:41(-) 19:45(-) | 15:35 | FIXABLE: every 480 7:35 (1 exact over the day) |
| 531 | 531 Kostelec | 480 | Plzeň, CAN → Přehýšov | FEWER | hand | 15:07 | 13:45 15:05 16:45 | FIXABLE: every 480 0:45 5:45 7:05 (3 exact over the day) |
| 532 | 532 | 480 | Plzeň, CAN → Myslinka | FEWER | hand | 13:30 15:30 | 13:30 14:25 15:30 16:25 | FIXABLE: every 480 0:25 5:30 6:25 7:30 (4 exact over the day) |
| 532 | 532 | 480 | Nýřany, Doubrava → CAN | EMPTY | hand | 14:55 16:55(-) | 14:55 | FIXABLE: every 480 6:55 (1 exact over the day) |
| 533 | 533 + 537 | 480 | Nýřany, DIOSS → nádraží | FEWER | hand | 16:10 | 12:05 16:10 18:10 | FIXABLE: every 480 0:10 2:10 4:05 (3 exact over the day) |
| 533 | 533 Doubrava | 480 | Nýřany, Doubrava → nádraží | FEWER | hand | 17:05 | 13:10 15:34 17:05 | FIXABLE: every 480 1:05 5:10 7:34 (4 exact over the day) |
| 537 | 537 | 480 | Nýřany, nádraží → autobusová stanice | EMPTY | hand | 17:40(-) 19:40(-) |  | IRREGULAR |
| 537 | 537 | 480 | Stříbro, autobusová stanice → nádraží | EMPTY | hand | 17:30(-) 19:37(-) |  | IRREGULAR |
| 521 | 521 DIOSS | 480 | Plzeň, Bory → náměstí | FEWER | hand | 15:40 | 13:10 14:25 14:45 15:20 15:40 16:20 17:20 18:20 | FIXABLE: every 480 0:20 1:20 2:20 5:10 6:25 6:45 7:20 7:40 (8 exact over the day) |
| 521 | 521 DIOSS | 480 | Zbůch, náměstí → Bory | FEWER | hand | 16:06 | 12:59 14:43 15:11 15:21 16:06 16:21 17:21 18:21 19:26 | FIXABLE: every 480 0:06 0:21 1:21 2:21 3:26 4:59 6:43 7:11 (9 exact over the day) |
| 369 | 371 + 369 | 480 | Město Touškov, centrum → CAN | FEWER | hand | 16:20 | 13:04 14:20 15:04 16:04 16:20 17:04 18:04 18:30 19:04 | FIXABLE: every 480 0:04 0:20 1:04 2:04 2:30 3:04 5:04 6:20 (11 exact over the day) |
| 368 | 368 | 180 | Plzeň, CAN → Pernarec | EMPTY | hand | 15:45(-) | 15:00 16:00 | FIXABLE: every 60 :00 (3 exact over the day) |
| 368 | 368 | 180 | Pernarec → CAN | EMPTY | hand | 16:40(-) | 16:00 | FIXABLE: every 480 0:00 (1 exact over the day) |
| 361 | 361 | 240 | Plzeň, Terminál Hlavní nádraží → sídliště | EMPTY | hand | 13:10(-) 17:10 | 16:10 17:10 | FIXABLE: every 480 0:10 1:10 (2 exact over the day) |
| 361 | 361 | 240 | Úterý, sídliště → Terminál Hlavní nádraží | EMPTY | hand | 15:44(-) 19:44(-) | 12:04 | FIXABLE: every 480 4:04 (1 exact over the day) |
| 361 | 361 Chrančovice | 240 | Úterý, sídliště → Terminál Hlavní nádraží | EMPTY | hand | 13:44(-) 17:44 | 17:44 | FIXABLE: every 480 1:44 (1 exact over the day) |
| 361 | 361 Krsy | 480 | Krsy → Terminál Hlavní nádraží | FEWER | hand | 14:15 | 12:15 14:15 17:55 | FIXABLE: every 480 1:55 4:15 6:15 (3 exact over the day) |
| 363 | 363 | 60 | Zahrádka, Hůrky → Nemocnice Lochotín | EMPTY | hand | 15:40 16:40(-) | 15:40 16:49 | FIXABLE: every 480 0:49 7:40 (2 exact over the day) |
| 364 | 364 | 480 | Všeruby (okres Plzeň-sever) → sídliště | EMPTY | hand | 12:59(-) 14:59(-) |  | IRREGULAR |
| 362 | 362 | 60 | Plzeň, Nemocnice Lochotín → Horní Bělá | EMPTY | hand | 16:16 17:16(-) | 16:16 | FIXABLE: every 120 0:16 (2 exact over the day) |
| 362 | 362 Třemošná | 480 | Ledce, kulturní dům → Nemocnice Lochotín | EMPTY | hand | 13:39(-) |  | IRREGULAR |
| 322 | 322 + 367 | 60 | Nečtiny, Plachtín → náměstí | EMPTY | hand | 15:02(-) 16:02(-) | 15:55 | FIXABLE: every 480 7:55 (1 exact over the day) |
| 322 | 322 Horní Bělá | 120 | Horní Bělá → CAN | EMPTY | hand | 16:58(-) |  | IRREGULAR |
| 321 | 321 Kožlany | 120 | Kožlany, u školy → CAN | EMPTY | hand | 15:37(-) |  | IRREGULAR |
| 341 | 341 | 120 | Plasy, Babinská → Kopidlo | EMPTY | hand | 17:07(-) |  | IRREGULAR |
| 341 | 341 | 120 | Kopidlo → Babinská | EMPTY | hand | 16:16(-) | 15:44 16:30 | FIXABLE: every 480 0:30 7:44 (2 exact over the day) |
| 342 | 342 | 90 | Plasy, železniční stanice → Kralovice | EMPTY | hand | 16:55(-) |  | IRREGULAR |
| 342 | 342 | 90 | Kralovice → železniční stanice | EMPTY | hand | 16:06(-) |  | IRREGULAR |
| 344 | 344 | 90 | Plasy, železniční stanice → náměstí | EMPTY | hand | 16:57(-) |  | IRREGULAR |
| 344 | 344 | 90 | Manětín, náměstí → železniční stanice | EMPTY | hand | 16:23(-) | 16:07 | FIXABLE: every 480 0:07 (1 exact over the day) |
| 345 | 345 Mladotice | 120 | Mladotice, Chrášťovice → železniční stanice | EMPTY | hand | 17:17(-) | 16:22 | FIXABLE: every 120 0:22 (2 exact over the day) |
| 351 | 351 | 480 | Liblín → Kralovice | EMPTY | hand | 12:50 16:23(-) | 12:50 | FIXABLE: every 480 4:50 (1 exact over the day) |
| 351 | 351 | 480 | Liblín → Kralovice | EMPTY | hand | 14:42(-) 17:45(-) |  | IRREGULAR |
| 352 | 352 | 160 | Kralovice → Slatina (okres Plzeň-sever) | EMPTY | hand | 16:20(-) | 15:40 16:40 | FIXABLE: every 60 :40 (4 exact over the day) |
| 352 | 352 | 160 | Slatina (okres Plzeň-sever) → Kralovice | EMPTY | hand | 16:59(-) | 16:17 17:18 | FIXABLE: every 90 1:17 (2 exact over the day) |
| 352 | 352 | 160 | Kralovice → Kralovice | FEWER | hand |  | 15:40 16:40 | FIXABLE: every 60 :40 (4 exact over the day) |
| 354 | 354 | 120 | Manětín, náměstí → Kralovice | EMPTY | hand | 17:05(-) |  | IRREGULAR |
| 354 | 354 Rabštejn | 480 | Manětín, náměstí → náves | EMPTY | hand | 13:50 15:50(-) | 13:50 15:05 | FIXABLE: every 480 5:50 7:05 (2 exact over the day) |
| 354 | 354 Rabštejn | 480 | Štichovice, náves → Rabštejn nad Střelou | EMPTY | hand | 14:07 16:07(-) | 14:07 | FIXABLE: every 480 6:07 (1 exact over the day) |
| 355 | 355 | 480 | Žihle, železniční stanice → Kralovice | EMPTY | hand | 13:03 15:05 17:05 18:50(-) | 13:03 15:05 17:05 | FIXABLE: every 480 1:05 5:03 7:05 (4 exact over the day) |
| 332 | 332 Chotiná | 120 | Hromnice, Chotiná, u mostu → Terminál Hlavní nádraží | EMPTY | hand | 15:33(-) | 15:07 16:07 | FIXABLE: every 60 :07 (2 exact over the day) |
| 253 | 253 | 60 | Plzeň, Doubravka → Nová Huť | EMPTY | hand | 15:40(-) 16:40(-) |  | IRREGULAR |
| 253 | 253 | 60 | Dýšina, Nová Huť → Doubravka | EMPTY | hand | 16:11 17:11(-) | 16:11 | FIXABLE: every 120 0:11 (4 exact over the day) |
| 253 | 253 Kyšice | 480 | Kyšice, obecní úřad → Doubravka | FEWER | hand | 15:40 16:40 17:40 | 12:12 12:58 14:40 15:20 15:40 16:20 16:40 17:40 18:20 19:20 | FIXABLE: every 360 0:12 0:20 2:40 3:20 3:40 4:20 4:40 5:40 (10 exact over the day) |
| 336 | 336 | 90 | Lhůta → Terminál Hlavní nádraží | EMPTY | hand | 15:35(-) 17:05 | 17:05 | FIXABLE: every 120 1:05 (2 exact over the day) |
| 336 | 336 Tymákov | 90 | Plzeň, Terminál Hlavní nádraží → garáž ČSAD konečná | EMPTY | hand | 15:30(-) 17:00(-) | 15:45 16:15 16:45 17:15 | FIXABLE: every 30 :15 (15 exact over the day) |
| 336 | 336 Tymákov | 90 | Tymákov, garáž ČSAD konečná → Terminál Hlavní nádraží | EMPTY | hand | 16:27(-) | 16:17 16:42 | FIXABLE: every 180 1:17 1:42 (4 exact over the day) |
| 231 | 231 Bušovice | 480 | Bušovice, konečná → Terminál Hlavní nádraží | EMPTY | hand | 15:02(-) 16:00 17:08(-) 18:18 | 16:00 18:18 | FIXABLE: every 480 0:00 2:18 (2 exact over the day) |
| 232 | 232 | 60 | Osek, Lidový dům → autobusové nádraží | EMPTY | hand | 16:02(-) 17:02(-) |  | IRREGULAR |
| 232 | 232 + 231 | 480 | Smědčice → Sokolovna | EMPTY | hand | 13:39 15:45(-) | 13:36 15:28 17:36 | FIXABLE: every 480 1:36 5:36 7:28 (3 exact over the day) |
| 223 | 223 | 120 | Rokycany, autobusové nádraží → Zvíkovec | EMPTY | hand | 15:40(-) | 15:35 | FIXABLE: every 180 0:35 (2 exact over the day) |
| 223 | 223 Radnice | 120 | Radnice, náměstí → autobusové nádraží | EMPTY | hand | 15:56(-) | 15:45 16:51 | FIXABLE: every 120 0:51 1:45 (3 exact over the day) |
| 224 | 224 | 60 | Rokycany, autobusové nádraží → náměstí | EMPTY | hand | 15:35(-) 16:35 | 15:30 16:35 | FIXABLE: every 180 0:30 1:35 (4 exact over the day) |
| 224 | 224 | 60 | Zbiroh, náměstí → autobusové nádraží | EMPTY | hand | 15:46(-) 16:46(-) | 15:50 16:35 | FIXABLE: every 80 0:35 (3 exact over the day) |
| 222 | 222 | 120 | Cheznovice, obecní úřad → Terminál Hlavní nádraží | EMPTY | hand | 17:15(-) |  | IRREGULAR |
| 222 | 222 Rokycany | 120 | Rokycany, autobusové nádraží → obecní úřad | EMPTY | hand | 16:11(-) | 17:12 | FIXABLE: every 120 1:12 (2 exact over the day) |
| 222 | 222 Rokycany | 120 | Cheznovice, obecní úřad → autobusové nádraží | EMPTY | hand | 16:52(-) | 16:15 | FIXABLE: every 90 1:15 (2 exact over the day) |
| 233 | 233 | 480 | Radnice, ZŠ → Třímany | EMPTY | hand | 12:13 15:13 17:13(-) | 12:13 15:13 | FIXABLE: every 480 4:13 7:13 (2 exact over the day) |
| 233 | 233 | 480 | Kladruby (okres Rokycany), Třímany → ZŠ | EMPTY | hand | 12:47(-) 15:47(-) 17:47(-) | 15:41 | FIXABLE: every 480 7:41 (1 exact over the day) |
| 234 | 234 | 120 | Radnice, ZŠ → Liblín | EMPTY | hand | 16:12(-) |  | IRREGULAR |
| 234 | 234 | 120 | Liblín → náměstí | EMPTY | hand | 16:48(-) | 15:45 16:27 | FIXABLE: every 144 1:21 2:03 (2 exact over the day) |
| 234 | 234 | 120 | Liblín → ZŠ | EMPTY | hand | 15:43(-) |  | IRREGULAR |
| 235 | 235 | 480 | Břasy, Stupno, železniční stanice → Darová | EMPTY | hand | 13:15 14:52 15:57(-) | 13:15 14:52 | FIXABLE: every 480 5:15 6:52 (2 exact over the day) |
| 236 | 236 | 480 | Radnice, ZŠ → Skomelno | EMPTY | hand | 12:13 13:13 15:13(-) 16:10(-) | 12:13 13:13 | FIXABLE: every 480 4:13 5:13 (2 exact over the day) |
| 238 | 238 | 120 | Rokycany, základní škola Jižní předměstí → autobusové nádraží | EMPTY | hand | 15:45(-) |  | IRREGULAR |
| 245 | 245 | 60 | Rokycany, autobusové nádraží → Nevid | EMPTY | hand | 14:10 15:10(-) | 14:10 15:15 | FIXABLE: every 480 6:10 7:15 (3 exact over the day) |
| 245 | 245 | 60 | Nevid → autobusové nádraží | EMPTY | hand | 14:27 15:27(-) | 14:27 15:32 | FIXABLE: every 480 6:27 7:32 (2 exact over the day) |
| 240 | 240 + 241 | 480 | Cekov → železniční zastávka | EMPTY | hand | 12:43(-) 15:15(-) | 13:15 15:41 | FIXABLE: every 480 5:15 7:41 (2 exact over the day) |
| 240 | 240 + 241 | 480 | Zvíkovec → železniční zastávka | EMPTY | hand | 13:56 16:29(-) | 13:56 | FIXABLE: every 480 5:56 (1 exact over the day) |
| 240 | 240 + 241 Chříč | 480 | Chříč → železniční zastávka | EMPTY | hand | 13:15 15:45 18:25(-) | 13:15 15:45 | FIXABLE: every 480 5:15 7:45 (2 exact over the day) |
| 240 | 240 + 241 Chříč | 480 | Cekov → železniční zastávka | EMPTY | hand | 14:15(-) 17:15(-) 19:20(-) | 14:41 | FIXABLE: every 480 6:41 (1 exact over the day) |
| 241 | 241 | 60 | Líšná → železniční zastávka | EMPTY | hand | 15:03(-) 16:03(-) | 15:16 15:42 | FIXABLE: every 120 1:16 1:42 (6 exact over the day) |
| 241 | 241 | 60 | Kařez, železniční zastávka → Líšná | EMPTY | hand | 14:42(-) 15:42(-) | 14:50 15:50 16:22 | FIXABLE: every 120 0:22 0:50 1:50 (8 exact over the day) |
| 239 | 239 | 480 | Holoubkov → Nová Huť | EMPTY | hand | 13:51(-) 15:45 | 13:55 15:45 | FIXABLE: every 480 5:55 7:45 (2 exact over the day) |
| 239 | 239 | 480 | Hrádek (okres Rokycany), Nová Huť → Holoubkov | EMPTY | hand | 14:17 16:11(-) | 14:17 | FIXABLE: every 480 6:17 (1 exact over the day) |
| 242 | 242 | 480 | Holoubkov → náměstí | EMPTY | hand | 12:57 14:50 15:45(-) | 12:57 14:50 | FIXABLE: every 480 4:57 6:50 (2 exact over the day) |
| 243 | 243 | 480 | Zvíkovec → ves | EMPTY | hand | 15:12(-) |  | IRREGULAR |
| 243 | 243 | 480 | Hradiště (okres Rokycany), ves → Mlečice | EMPTY | hand | 15:25(-) |  | IRREGULAR |
| 247 | 247 | 480 | Mýto, ZŠ → osada | EMPTY | hand | 15:28(-) |  | IRREGULAR |
| 247 | 247 | 480 | Mýto, Kařízek, osada → ZŠ | EMPTY | hand | 15:40(-) |  | IRREGULAR |
| 244 | 244 | 180 | Rokycany, autobusové nádraží → Borovno | EMPTY | hand | 16:45(-) | 17:10 | FIXABLE: every 180 2:10 (2 exact over the day) |
| 244 | 244 Příkosice | 180 | Borovno → autobusové nádraží | EMPTY | hand | 16:50(-) | 16:11 | FIXABLE: every 480 0:11 (1 exact over the day) |
| 437 | 437 | 480 | Rokycany, autobusové nádraží → železniční stanice | EMPTY | hand | 12:45 14:50 18:05(-) | 12:45 14:50 | FIXABLE: every 480 4:45 6:50 (2 exact over the day) |
| 437 | 437 | 480 | Blovice, železniční stanice → autobusové nádraží | EMPTY | hand | 13:55 15:55(-) 19:42(-) | 13:55 | FIXABLE: every 480 5:55 (1 exact over the day) |
| 437 | 437 Lipnice | 480 | Spálené Poříčí, Lipnice, železniční stanice → železniční stanice | FEWER | hand | 16:18 | 13:27 15:23 16:18 | FIXABLE: every 480 0:18 5:27 7:23 (3 exact over the day) |
| 475211 | MHD Rokycany 211 | 60 | Rokycany, autobusové nádraží → nemocnice | EMPTY | hand | 13:50(-) 14:50(-) | 13:30 13:55 14:25 14:45 | FIXABLE: every 90 0:00 0:25 0:55 1:15 (6 exact over the day) |
| 475211 | MHD Rokycany 211 | 60 | Rokycany, nemocnice → autobusové nádraží | EMPTY | hand | 13:30(-) 14:30(-) | 13:24 13:49 14:15 14:35 15:15 | FIXABLE: every 160 0:04 0:29 0:55 1:15 1:55 (6 exact over the day) |

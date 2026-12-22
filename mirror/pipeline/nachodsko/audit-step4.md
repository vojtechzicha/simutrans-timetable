# Step 4 audit, ODIS regional sheets

Timed legs: 121; ok 81, EMPTY 35, MORE 0, FEWER 5; failing legs FIXABLE 35, IRREGULAR 5. (-) = window slot without a real departure within 3 min.

## nachodsko: 121 timed legs, 81 ok, 35 EMPTY, 0 MORE, 5 FEWER (0 auto, 121 hand); failing: 35 FIXABLE, 5 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 375 | 375 | 60 | Náchod, autobusová stanice → železniční stanice | FEWER | hand | 13:25 14:25 | 13:25 13:45 14:10 14:25 14:55 | FIXABLE: every 90 0:15 0:40 0:55 1:25 (11 exact over the day) |
| 305 | 305 | 120 | Praha, Černý Most → železniční stanice | FEWER | hand | 16:15 | 15:45 16:15 16:45 17:15 | FIXABLE: every 30 :15 (15 exact over the day) |
| 305 | 305 České Meziříčí | 120 | Hradec Králové, Terminál HD → železniční stanice | EMPTY | hand | 16:40(-) | 16:10 | FIXABLE: every 160 0:10 (2 exact over the day) |
| 305 | 305 České Meziříčí | 120 | Broumov, železniční stanice → Terminál HD | EMPTY | hand | 17:05(-) | 16:05 | FIXABLE: every 120 0:05 (6 exact over the day) |
| 351 | 351 Jívka | 480 | Hronov, autobusová stanice → SKJ | EMPTY | hand | 13:08(-) |  | IRREGULAR |
| 352 | 352 ATAS | 480 | Hronov, autobusová stanice → ATAS | EMPTY | hand | 13:42(-) | 13:21 18:21 | FIXABLE: every 480 2:21 5:21 (2 exact over the day) |
| 352 | 352 ATAS | 480 | Velké Poříčí, ATAS → autobusová stanice | EMPTY | hand | 18:47(-) | 14:07 | FIXABLE: every 480 6:07 (1 exact over the day) |
| 303 | 303 | 80 | Náchod, autobusová stanice → autobusová stanice | EMPTY | hand | 15:30(-) 16:50 | 15:50 16:50 | FIXABLE: every 60 :50 (2 exact over the day) |
| 302 | 302 | 80 | Náchod, autobusová stanice → náměstí | EMPTY | hand | 16:00(-) 17:20 | 16:20 17:20 | FIXABLE: every 60 :20 (5 exact over the day) |
| 302 | 302 | 80 | Česká Skalice, náměstí → autobusová stanice | EMPTY | hand | 16:40(-) | 15:45 | FIXABLE: every 480 7:45 (1 exact over the day) |
| 411 | 411 | 80 | Náchod, autobusová stanice → autobusová stanice | EMPTY | hand | 15:00(-) | 14:30 15:45 | FIXABLE: every 180 0:45 2:30 (3 exact over the day) |
| 411 | 411 | 80 | Dvůr Králové nad Labem, autobusová stanice → autobusová stanice | EMPTY | hand | 15:18(-) | 14:26 15:26 | FIXABLE: every 60 :26 (3 exact over the day) |
| 361 | 361 | 120 | Police nad Metují, autobusová stanice → Bělý | EMPTY | hand | 14:20(-) |  | IRREGULAR |
| 361 | 361 | 120 | Machov, Bělý → autobusová stanice | EMPTY | hand | 14:52(-) | 14:16 14:31 15:16 15:31 | FIXABLE: every 60 :16 :31 (9 exact over the day) |
| 361 | 361 Velké Petrovice | 480 | Police nad Metují, autobusová stanice → Machovská Lhota | FEWER | hand | 14:50 | 14:20 14:50 15:20 | FIXABLE: every 120 0:20 0:50 1:20 (10 exact over the day) |
| 371 | 371 + 408 | 120 | Broumov, železniční stanice → železniční zastávka | EMPTY | hand | 13:30 15:30(-) | 13:30 15:25 | FIXABLE: every 360 1:30 3:25 (3 exact over the day) |
| 371 | 371 + 408 | 120 | Trutnov, autobusová stanice → železniční zastávka | EMPTY | hand | 12:38 14:38(-) | 12:35 14:32 | FIXABLE: every 120 0:35 (3 exact over the day) |
| 372 | 372 | 60 | Broumov, železniční stanice → horní | EMPTY | hand | 14:08 15:08(-) | 14:05 14:35 15:15 | FIXABLE: every 120 0:05 0:35 1:15 (6 exact over the day) |
| 372 | 372 | 60 | Božanov, horní → železniční stanice | EMPTY | hand | 13:39(-) 14:39(-) | 13:25 15:19 | FIXABLE: every 240 1:25 3:19 (3 exact over the day) |
| 372 | 372 Otovice | 90 | Broumov, železniční stanice → točna | EMPTY | hand | 13:30 15:00(-) | 13:30 14:48 | FIXABLE: every 480 5:30 6:48 (2 exact over the day) |
| 374 | 374 | 80 | Broumov, železniční stanice → konečná | EMPTY | hand | 16:10(-) | 16:05 17:10 | FIXABLE: every 480 0:05 1:10 (2 exact over the day) |
| 376 | 376 | 60 | Křinice, konečná → točna | EMPTY | hand | 14:41(-) 15:41 | 14:46 15:41 | FIXABLE: every 180 0:41 2:46 (5 exact over the day) |
| 376 | 376 | 60 | Heřmánkovice, točna → konečná | EMPTY | hand | 14:11(-) 15:11(-) | 14:31 15:15 16:08 | FIXABLE: every 180 0:15 1:08 2:31 (5 exact over the day) |
| 364 | 364 + 366 | 90 | Meziměstí, železniční stanice → točna | EMPTY | hand | 13:55(-) 15:25 | 15:25 | FIXABLE: every 480 7:25 (1 exact over the day) |
| 364 | 364 + 366 | 90 | Meziměstí, Ruprechtice, točna → železniční stanice | EMPTY | hand | 14:06(-) 15:36 | 14:19 15:35 | FIXABLE: every 288 1:11 4:43 (2 exact over the day) |
| 364 | 364 + 366 | 90 | Meziměstí, železniční stanice → konečná | EMPTY | hand | 14:20(-) | 14:30 15:00 | FIXABLE: every 80 1:10 (2 exact over the day) |
| 364 | 364 + 366 | 90 | Meziměstí, Vižňov, konečná → železniční stanice | EMPTY | hand | 14:30(-) | 14:40 15:10 | FIXABLE: every 288 0:16 0:46 (2 exact over the day) |
| 364 | 364 Broumov | 480 | Meziměstí, Ruprechtice, točna → železniční stanice | EMPTY | hand | 14:20(-) | 14:00 | FIXABLE: every 480 6:00 (1 exact over the day) |
| 320 | 320 Červený Kostelec | 480 | Červený Kostelec, autobusová stanice → náměstí | EMPTY | hand | 13:30 17:10(-) | 13:30 | FIXABLE: every 480 5:30 (1 exact over the day) |
| 308 | 308 | 60 | Náchod, autobusová stanice → železniční stanice | FEWER | hand | 13:20 14:20 | 13:20 14:05 14:20 14:50 | FIXABLE: every 120 0:05 0:20 0:50 1:20 (15 exact over the day) |
| 332 | 332 | 90 | Dobřany → železniční stanice | EMPTY | hand | 15:48(-) 17:18(-) |  | IRREGULAR |
| 333 | 333 Říkov | 480 | Nové Město nad Metují, náměstí Republiky → železniční stanice | EMPTY | hand | 14:25(-) | 14:12 | FIXABLE: every 480 6:12 (1 exact over the day) |
| 334 | 334 | 120 | Nové Město nad Metují, náměstí Republiky → autobusová stanice | EMPTY | hand | 15:15(-) |  | IRREGULAR |
| 337 | 337 | 90 | Nové Město nad Metují, náměstí Republiky → autobusová stanice | FEWER | hand | 15:10 | 14:13 15:10 16:08 | FIXABLE: every 480 0:08 6:13 7:10 (3 exact over the day) |
| 337 | 337 | 90 | Dobruška, autobusová stanice → náměstí Republiky | EMPTY | hand | 14:30(-) 16:00(-) | 14:10 14:41 15:55 | FIXABLE: every 480 6:10 6:41 7:55 (4 exact over the day) |
| 312 | 312 | 120 | Jaroměř, Terminál HD → hostinec | EMPTY | hand | 15:30(-) | 16:30 | FIXABLE: every 360 4:30 (2 exact over the day) |
| 316 | 316 | 120 | Jaroměř, pod náměstím → Městec | EMPTY | hand | 16:15(-) |  | IRREGULAR |
| 381 | MHD Náchod 381 | 80 | Náchod, Pavlišov, točna → točna | EMPTY | hand | 16:35(-) | 16:25 | FIXABLE: every 90 1:25 (2 exact over the day) |
| 383 | MHD Náchod 383 | 90 | Náchod, autobusová stanice → Skalka | EMPTY | hand | 12:50 14:20(-) 15:50(-) | 12:50 13:50 14:35 | FIXABLE: every 240 0:50 1:50 2:35 (5 exact over the day) |
| 383 | MHD Náchod 383 | 90 | Náchod, Staré Město, Skalka → autobusová stanice | EMPTY | hand | 12:00 13:30(-) 15:00 | 12:00 13:00 14:00 15:00 | FIXABLE: every 60 :00 (8 exact over the day) |

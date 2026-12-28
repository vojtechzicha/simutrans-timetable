# Step 4 audit, ODIS regional sheets

Timed legs: 120; ok 35, EMPTY 80, MORE 0, FEWER 5; failing legs FIXABLE 79, IRREGULAR 6. (-) = window slot without a real departure within 3 min.

## plzen-jih: 120 timed legs, 35 ok, 80 EMPTY, 0 MORE, 5 FEWER (0 auto, 120 hand); failing: 79 FIXABLE, 6 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 422 | 422 | 60 | Plzeň, Terminál Hlavní nádraží → železniční stanice | EMPTY | hand | 12:10(-) 13:10(-) 14:10 15:10 16:10 17:10(-) 18:10 19:10(-) | 12:40 14:10 15:10 16:10 18:10 18:50 | FIXABLE: every 480 0:10 2:10 2:50 4:40 6:10 7:10 (6 exact over the day) |
| 422 | 422 | 60 | Blovice, náměstí → Terminál Hlavní nádraží | EMPTY | hand | 12:40(-) 13:40 14:40(-) 15:40(-) 16:40(-) 17:40(-) 18:40(-) 19:40(-) | 12:00 12:48 13:40 14:53 | FIXABLE: every 480 4:00 4:48 5:40 6:53 (4 exact over the day) |
| 432 | 432 | 120 | Plzeň, Terminál Hlavní nádraží → náměstí | EMPTY | hand | 13:40(-) 15:40(-) 17:40 19:40(-) | 15:35 16:40 17:40 | FIXABLE: every 360 3:35 4:40 5:40 (4 exact over the day) |
| 432 | 432 | 120 | Plánice, náměstí → Terminál Hlavní nádraží | EMPTY | hand | 13:08 15:08 17:08 19:08(-) | 13:08 15:08 17:09 | FIXABLE: every 480 1:09 5:08 7:08 (3 exact over the day) |
| 432 | 432 Blovice | 120 | Blovice, železniční stanice → Neurazy | EMPTY | hand | 13:25(-) 15:25 17:25(-) 19:25(-) | 13:42 15:25 19:42 | FIXABLE: every 360 1:42 3:25 (3 exact over the day) |
| 432 | 432 Blovice | 120 | Neurazy → železniční stanice | EMPTY | hand | 12:25(-) 14:25(-) 16:25 18:25(-) | 16:25 18:45 | FIXABLE: every 480 0:25 2:45 (2 exact over the day) |
| 421 | 421 | 60 | Plzeň, Terminál Hlavní nádraží → železniční stanice | EMPTY | hand | 12:30 13:30(-) 14:30(-) 15:30 16:30 17:30(-) 18:30(-) 19:30(-) | 12:30 14:35 15:30 16:30 18:35 | FIXABLE: every 240 0:30 2:35 3:30 (5 exact over the day) |
| 421 | 421 | 60 | Přeštice, železniční stanice → Terminál Hlavní nádraží | EMPTY | hand | 12:33(-) 13:33(-) 14:33(-) 15:33(-) 16:33(-) 17:33(-) 18:33(-) 19:33(-) | 12:08 15:23 16:25 | FIXABLE: every 480 0:25 4:08 7:23 (3 exact over the day) |
| 421 | 421 Netunice | 120 | Plzeň, Terminál Hlavní nádraží → Předenice | EMPTY | hand | 12:00(-) 14:00 16:00 18:00 | 14:00 16:00 18:00 19:30 | FIXABLE: every 480 0:00 2:00 3:30 6:00 (4 exact over the day) |
| 421 | 421 Netunice | 120 | Předenice → Terminál Hlavní nádraží | EMPTY | hand | 13:01(-) 15:01 17:01(-) 19:01(-) | 12:27 13:46 15:04 15:39 16:39 | FIXABLE: every 480 0:39 4:27 5:46 7:04 7:39 (5 exact over the day) |
| 421 | 421 + 433 | 120 | Plzeň, Terminál Hlavní nádraží → Netunice | EMPTY | hand | 13:00 15:00(-) 17:00 19:00(-) | 13:00 15:05 17:00 18:35 | FIXABLE: every 480 1:00 2:35 5:00 7:05 (5 exact over the day) |
| 421 | 421 + 433 | 120 | Řenče, u školy → Netunice | EMPTY | hand | 13:55 15:55(-) 17:55(-) 19:55(-) | 13:55 | FIXABLE: every 480 5:55 (1 exact over the day) |
| 431 | 431 | 120 | Plzeň, Bory → lázně | EMPTY | hand | 12:20 14:20 16:20 18:20(-) | 12:20 14:20 16:20 18:40 | FIXABLE: every 480 0:20 2:40 4:20 6:20 (4 exact over the day) |
| 431 | 431 | 120 | Letiny, lázně → Bory | EMPTY | hand | 13:05 15:05 17:05(-) 19:05(-) | 13:05 15:05 17:10 | FIXABLE: every 480 1:10 5:05 7:05 (3 exact over the day) |
| 431 | 431 Osek | 120 | Plzeň, Bory → lázně | EMPTY | hand | 13:08(-) 15:08 17:08(-) 19:08(-) | 13:20 15:08 17:20 | FIXABLE: every 480 1:20 5:20 7:08 (3 exact over the day) |
| 431 | 431 Osek | 120 | Letiny, lázně → Bory | EMPTY | hand | 12:05(-) 14:05 16:05 18:05(-) | 14:05 16:05 | FIXABLE: every 480 0:05 6:05 (2 exact over the day) |
| 433 | 433 | 90 | Přeštice, železniční stanice → Plevňov | EMPTY | hand | 12:10(-) 13:40 15:10 16:40(-) 18:10(-) 19:40(-) | 13:38 15:10 16:10 | FIXABLE: every 480 0:10 5:38 7:10 (3 exact over the day) |
| 433 | 433 | 90 | Řenče, Plevňov → železniční stanice | EMPTY | hand | 12:45(-) 14:15 15:45(-) 17:15(-) 18:45(-) | 14:15 | FIXABLE: every 480 6:15 (1 exact over the day) |
| 434 | 434 | 120 | Přeštice, železniční stanice → železniční stanice | EMPTY | hand | 12:10 14:10 16:10(-) 18:10 | 12:12 14:10 16:15 18:10 | FIXABLE: every 480 0:15 2:10 4:12 6:10 (4 exact over the day) |
| 434 | 434 | 120 | Nepomuk, železniční stanice → železniční stanice | EMPTY | hand | 13:40 15:40 17:40(-) 19:40(-) | 13:40 15:40 16:38 | FIXABLE: every 480 0:38 5:40 7:40 (3 exact over the day) |
| 434 | 434 Březí | 120 | Přeštice, železniční stanice → Březí | EMPTY | hand | 13:10(-) 15:10 17:10 19:10 | 15:10 17:10 19:10 | FIXABLE: every 480 1:10 3:10 7:10 (3 exact over the day) |
| 434 | 434 Březí | 120 | Žinkovy, Březí → železniční stanice | EMPTY | hand | 13:49(-) 15:49(-) 17:49(-) 19:49(-) | 12:10 14:10 16:10 17:08 | FIXABLE: every 360 0:10 2:10 4:10 5:08 (5 exact over the day) |
| 434 | 434 Vitouň | 480 | Přeštice, železniční stanice → železniční stanice | FEWER | hand | 13:34 | 12:12 13:34 14:10 15:10 16:15 17:10 18:10 19:10 | FIXABLE: every 480 0:15 1:10 2:10 3:10 4:12 5:34 6:10 7:10 (8 exact over the day) |
| 435 | 435 | 60 | Přeštice, železniční stanice → Petrovice | EMPTY | hand | 12:12(-) 13:12(-) 14:12(-) 15:12 16:12 17:12 18:12 19:12(-) | 13:35 15:12 16:12 17:12 18:12 | FIXABLE: every 360 0:12 3:12 4:12 5:12 (5 exact over the day) |
| 435 | 435 | 60 | Měčín, Petrovice → železniční stanice | EMPTY | hand | 12:44(-) 13:44(-) 14:44(-) 15:44 16:44 17:44(-) 18:44(-) 19:44(-) | 12:15 14:15 15:44 16:44 18:55 | FIXABLE: every 360 0:55 2:15 3:44 4:44 (5 exact over the day) |
| 436 | 436 | 120 | Blovice, železniční stanice → Skašov | EMPTY | hand | 13:40 15:40 17:40 19:40(-) | 13:40 15:40 17:42 | FIXABLE: every 480 1:42 5:40 7:40 (4 exact over the day) |
| 436 | 436 | 120 | Skašov → železniční stanice | EMPTY | hand | 12:52 14:52 16:52 18:52(-) | 12:52 14:55 16:52 18:03 | FIXABLE: every 480 0:52 2:03 4:52 6:55 (4 exact over the day) |
| 436 | 436 Letiny | 480 | Blovice, železniční stanice → lázně | FEWER | hand | 13:50 | 13:40 13:50 15:40 17:42 | FIXABLE: every 480 1:42 5:40 5:50 7:40 (5 exact over the day) |
| 436 | 436 Letiny | 480 | Letiny, lázně → železniční stanice | FEWER | hand | 14:05 | 12:59 14:05 15:02 16:57 18:08 | FIXABLE: every 480 0:57 2:08 4:59 6:05 7:02 (5 exact over the day) |
| 440 | 440 | 480 | Blovice, železniční stanice → Slovany | EMPTY | hand | 13:05(-) |  | IRREGULAR |
| 444 | 444 | 120 | Blovice, železniční stanice → železniční stanice | EMPTY | hand | 13:45 15:45 17:45 19:45(-) | 13:45 15:45 16:45 17:45 18:45 | FIXABLE: every 480 0:45 1:45 2:45 5:45 7:45 (6 exact over the day) |
| 444 | 444 | 120 | Nepomuk, železniční stanice → železniční stanice | EMPTY | hand | 12:37 14:37 16:37 18:37(-) | 12:37 14:37 16:37 | FIXABLE: every 360 2:37 4:37 (3 exact over the day) |
| 445 | 445 | 120 | Blovice, železniční stanice → Čížkov | EMPTY | hand | 13:42 15:42 17:42(-) 19:42 | 13:42 15:42 17:00 19:40 | FIXABLE: every 480 1:00 3:40 5:42 7:42 (5 exact over the day) |
| 445 | 445 | 120 | Čížkov → železniční stanice | EMPTY | hand | 12:25 14:25 16:25 18:25(-) | 12:25 14:25 16:25 17:45 | FIXABLE: every 360 0:25 2:25 4:25 5:45 (5 exact over the day) |
| 441 | 441 | 120 | Nezvěstice, železniční stanice → Mladý Smolivec | EMPTY | hand | 13:16(-) 15:16 17:16(-) 19:16(-) | 15:16 16:50 18:50 | FIXABLE: every 480 0:50 2:50 7:16 (3 exact over the day) |
| 441 | 441 | 120 | Mladý Smolivec → železniční stanice | EMPTY | hand | 12:21 14:21(-) 16:21 18:21(-) | 12:21 16:23 | FIXABLE: every 480 0:23 4:21 (2 exact over the day) |
| 443 | 443 | 120 | Nezvěstice, železniční stanice → Nové Mitrovice | EMPTY | hand | 13:33(-) 15:33 17:33 19:33 | 13:45 14:50 15:35 17:35 19:32 | FIXABLE: every 360 1:32 2:50 3:35 5:35 (6 exact over the day) |
| 443 | 443 | 120 | Nové Mitrovice → železniční stanice | EMPTY | hand | 12:07 14:07(-) 16:07 18:07 | 12:04 16:07 18:04 19:58 | FIXABLE: every 360 0:04 1:58 4:07 (4 exact over the day) |
| 523 | 523 Šťáhlavice | 120 | Plzeň, Slovany → Šťáhlavice | EMPTY | hand | 13:25 15:25(-) 17:25(-) 19:25(-) | 13:25 15:20 17:34 19:33 | FIXABLE: every 480 1:34 3:33 5:25 7:20 (5 exact over the day) |
| 523 | 523 Šťáhlavice | 120 | Šťáhlavy, Šťáhlavice → Slovany | EMPTY | hand | 12:05(-) 14:05 16:05(-) 18:05(-) | 12:10 14:05 15:59 17:59 | FIXABLE: every 480 1:59 4:10 6:05 7:59 (4 exact over the day) |
| 446 | 446 Blatná | 480 | Nepomuk, město → železniční stanice | EMPTY | hand | 16:27 18:44(-) | 16:27 | FIXABLE: every 360 4:27 (2 exact over the day) |
| 448 | 448 | 90 | Nepomuk, železniční stanice → náměstí | EMPTY | hand | 12:55 14:25(-) 15:55 17:25(-) 18:55(-) | 12:57 14:55 15:55 17:55 | FIXABLE: every 480 1:55 4:57 6:55 7:55 (4 exact over the day) |
| 448 | 448 | 90 | Plánice, náměstí → železniční stanice | EMPTY | hand | 12:10(-) 13:40(-) 15:10 16:40(-) 18:10(-) 19:40(-) | 12:05 15:10 | FIXABLE: every 480 4:05 7:10 (2 exact over the day) |
| 449 | 449 | 480 | Kasejovice, náměstí → náměstí | EMPTY | hand | 13:30(-) 15:30(-) 16:53(-) | 13:42 15:42 17:05 | FIXABLE: every 480 1:05 5:42 7:42 (3 exact over the day) |
| 449 | 449 Chanovice | 480 | Chanovice, závod → náměstí | EMPTY | hand | 15:55(-) |  | IRREGULAR |
| 454 | 454 | 480 | Nepomuk, železniční stanice → železniční stanice | FEWER | hand | 15:50 | 13:52 15:50 16:35 | FIXABLE: every 360 3:50 4:35 (3 exact over the day) |
| 455 | 455 | 480 | Polánka → železniční stanice | EMPTY | hand | 13:30 15:35 19:30(-) | 13:30 15:35 | FIXABLE: every 480 5:30 7:35 (2 exact over the day) |
| 460 | 460 | 120 | Nepomuk, město → náměstí | EMPTY | hand | 13:50 15:50(-) 17:50 19:50(-) | 13:50 17:50 | FIXABLE: every 360 5:50 (2 exact over the day) |
| 460 | 460 | 120 | Kasejovice, náměstí → město | EMPTY | hand | 12:50(-) 14:50(-) 16:50(-) 18:50(-) | 13:55 15:15 | FIXABLE: every 480 5:55 7:15 (2 exact over the day) |
| 550 | 550 | 480 | Stod, železniční stanice → železniční stanice | EMPTY | hand | 15:05 17:01(-) | 15:05 16:50 | FIXABLE: every 480 0:50 7:05 (2 exact over the day) |
| 551 | 551 | 60 | Stod, železniční stanice → Buková | EMPTY | hand | 12:55 13:55(-) 14:55 15:55 16:55(-) 17:55 18:55(-) 19:55 | 12:55 14:55 15:55 17:00 17:55 19:55 | FIXABLE: every 480 1:00 1:55 3:55 4:55 6:55 7:55 (6 exact over the day) |
| 551 | 551 | 60 | Buková → železniční stanice | EMPTY | hand | 12:35(-) 13:35 14:35(-) 15:35 16:35 17:35 18:35(-) 19:35(-) | 13:32 15:35 16:35 17:35 | FIXABLE: every 360 1:32 3:35 4:35 5:35 (4 exact over the day) |
| 552 | 552 | 480 | Stod, železniční stanice → Hradišťany | EMPTY | hand | 13:55 15:55 17:55 19:55(-) | 13:55 15:55 17:55 | FIXABLE: every 360 3:55 5:55 (3 exact over the day) |
| 552 | 552 | 480 | Honezovice, Hradišťany → železniční stanice | EMPTY | hand | 12:42(-) 14:16 16:42 18:16(-) | 14:16 16:42 | FIXABLE: every 480 0:42 6:16 (2 exact over the day) |
| 554 | 554 | 480 | Stod, železniční stanice → Losina | EMPTY | hand | 14:55(-) |  | IRREGULAR |
| 554 | 554 | 480 | Chotěšov, Losina → železniční stanice | EMPTY | hand | 15:07(-) |  | IRREGULAR |
| 554 | 554 | 480 | Stod, železniční stanice → Hoříkovice | EMPTY | hand | 15:37(-) |  | IRREGULAR |
| 554 | 554 | 480 | Chotěšov, Hoříkovice → železniční stanice | EMPTY | hand | 15:48(-) |  | IRREGULAR |
| 555 | 555 | 480 | Honezovice → železniční stanice | EMPTY | hand | 13:38 15:15(-) | 13:38 | FIXABLE: every 480 5:38 (1 exact over the day) |
| 841 | 841 | 120 | Holýšov, železniční stanice → Černovice | EMPTY | hand | 12:02 14:02 16:02 18:02(-) | 12:02 14:02 16:02 18:10 | FIXABLE: every 480 0:02 2:10 4:02 6:02 (4 exact over the day) |
| 841 | 841 | 120 | Černovice → železniční stanice | EMPTY | hand | 12:38 14:38 16:38(-) 18:38(-) | 12:38 14:36 | FIXABLE: every 480 4:38 6:36 (2 exact over the day) |
| 841 | 841 | 120 | Holýšov, železniční stanice → Černovice | EMPTY | hand | 13:05 15:05 17:05 19:05(-) | 13:02 15:05 17:05 | FIXABLE: every 480 1:05 5:02 7:05 (3 exact over the day) |
| 841 | 841 | 120 | Černovice → železniční stanice | EMPTY | hand | 13:31(-) 15:31 17:31 19:31(-) | 13:41 15:32 17:29 | FIXABLE: every 480 1:29 5:41 7:32 (3 exact over the day) |
| 843 | 843 | 480 | Holýšov, železniční stanice → železniční stanice | EMPTY | hand | 13:22(-) 15:25 | 15:25 | FIXABLE: every 480 7:25 (1 exact over the day) |
| 561 | 561 | 120 | Plzeň, Bory → Merklín | EMPTY | hand | 12:15 14:15(-) 16:15 18:15(-) | 12:15 14:20 16:15 18:25 | FIXABLE: every 480 0:15 2:25 4:15 6:20 (4 exact over the day) |
| 561 | 561 | 120 | Merklín → Bory | EMPTY | hand | 13:05(-) 15:05 17:05 19:05(-) | 12:55 15:05 17:08 | FIXABLE: every 480 1:08 4:55 7:05 (4 exact over the day) |
| 561 | 561 léčebna | 120 | Plzeň, Bory → Merklín | EMPTY | hand | 13:15 15:15 17:15 19:15(-) | 13:15 15:15 17:15 | FIXABLE: every 480 1:15 5:15 7:15 (3 exact over the day) |
| 561 | 561 léčebna | 120 | Merklín → Bory | EMPTY | hand | 12:07(-) 14:07(-) 16:07 18:07 | 14:00 16:07 18:08 | FIXABLE: every 480 0:07 2:08 6:00 (4 exact over the day) |
| 561 | 561 + 566 | 480 | Plzeň, Bory → u čerpací stanice | FEWER | hand | 13:45 14:50 15:45 | 12:15 13:15 13:45 14:20 14:50 15:15 15:45 16:15 17:15 18:25 | FIXABLE: every 360 0:15 0:25 2:20 2:50 3:15 3:45 4:15 5:15 (11 exact over the day) |
| 561 | 561 + 566 | 480 | Dobřany, u čerpací stanice → Bory | EMPTY | hand | 14:03 15:03 16:03(-) | 14:03 15:03 | FIXABLE: every 480 6:03 7:03 (2 exact over the day) |
| 562 | 562 | 120 | Plzeň, Bory → Oplot | EMPTY | hand | 13:15(-) 15:15 17:15 19:15(-) | 14:30 15:15 16:15 17:15 | FIXABLE: every 480 0:15 1:15 6:30 7:15 (4 exact over the day) |
| 562 | 562 | 120 | Oplot → Bory | EMPTY | hand | 12:12(-) 14:12(-) 16:12 18:12 | 15:14 16:12 18:14 | FIXABLE: every 480 0:12 2:14 7:14 (3 exact over the day) |
| 563 | 563 | 60 | Dobřany, železniční stanice → Bayer důl | EMPTY | hand | 12:08 13:08 14:08(-) 15:08 16:08 17:08(-) 18:08(-) 19:08(-) | 12:08 13:08 14:01 15:08 16:08 17:01 18:01 19:01 | FIXABLE: every 480 0:08 1:01 2:01 3:01 4:08 5:08 6:01 7:08 (9 exact over the day) |
| 564 | 564 | 60 | Stod, železniční stanice → Dobřanská | EMPTY | hand | 12:10(-) 13:10(-) 14:10 15:10 16:10 17:10 18:10(-) 19:10(-) | 12:30 14:13 15:10 16:10 17:10 | FIXABLE: every 480 0:10 1:10 4:30 6:13 7:10 (5 exact over the day) |
| 564 | 564 | 60 | Chlumčany, Dobřanská → železniční stanice | EMPTY | hand | 12:40(-) 13:40(-) 14:40 15:40 16:40(-) 17:40(-) 18:40(-) 19:40(-) | 14:40 15:40 | FIXABLE: every 480 6:40 7:40 (2 exact over the day) |
| 565 | 565 | 480 | Přeštice, náměstí → u čerpací stanice | EMPTY | hand | 13:30 14:35 15:50(-) 16:30 | 13:30 14:35 16:30 | FIXABLE: every 480 0:30 5:30 6:35 (3 exact over the day) |
| 565 | 565 | 480 | Dobřany, u čerpací stanice → náměstí | EMPTY | hand | 13:50(-) 15:10 16:10 16:50(-) | 15:10 16:10 | FIXABLE: every 360 3:10 4:10 (3 exact over the day) |
| 571 | 571 | 120 | Přeštice, železniční stanice → Černotín | EMPTY | hand | 12:07(-) 14:07 16:07(-) 18:07(-) | 12:12 13:12 14:07 15:12 16:12 18:12 | FIXABLE: every 360 0:12 1:12 2:07 3:12 4:12 (6 exact over the day) |
| 571 | 571 | 120 | Dnešice, Černotín → náměstí | EMPTY | hand | 12:42(-) 14:42 16:42(-) 18:42(-) | 12:35 14:42 16:55 18:55 | FIXABLE: every 480 0:55 2:55 4:35 6:42 (4 exact over the day) |
| 571 | 571 | 120 | Přeštice, náměstí → Černotín | EMPTY | hand | 13:10 15:10 17:10(-) 19:10(-) | 12:10 13:10 14:11 15:10 16:10 18:10 | FIXABLE: every 360 0:10 1:10 2:11 3:10 4:10 (6 exact over the day) |
| 571 | 571 | 120 | Dnešice, Černotín → náměstí | EMPTY | hand | 13:35 15:35(-) 17:35(-) 19:35(-) | 13:35 | FIXABLE: every 480 5:35 (1 exact over the day) |
| 572 | 572 | 90 | Přeštice, železniční stanice → Újezdec | EMPTY | hand | 12:45(-) 14:15 15:45(-) 17:15(-) 18:45(-) | 12:18 14:15 15:15 16:15 18:15 | FIXABLE: every 480 0:15 2:15 4:18 6:15 7:15 (6 exact over the day) |
| 572 | 572 | 90 | Ptenín, Újezdec → železniční stanice | EMPTY | hand | 13:20(-) 14:50(-) 16:20(-) 17:50(-) 19:20(-) | 13:14 15:15 15:47 17:20 19:00 | FIXABLE: every 480 1:20 3:00 5:14 7:15 7:47 (5 exact over the day) |
| 573 | 573 | 90 | Přeštice, železniční stanice → vodní nádrž | EMPTY | hand | 12:08(-) 13:38 15:08(-) 16:38 18:08(-) 19:38(-) | 12:15 13:38 16:38 | FIXABLE: every 480 0:38 4:15 5:38 (3 exact over the day) |
| 573 | 573 | 90 | Biřkov, vodní nádrž → železniční stanice | EMPTY | hand | 12:35(-) 14:05(-) 15:35(-) 17:05(-) 18:35(-) | 13:00 16:02 | FIXABLE: every 480 0:02 5:00 (2 exact over the day) |

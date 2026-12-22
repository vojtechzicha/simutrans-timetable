# Step 4 audit, ODIS regional sheets

Timed legs: 200; ok 134, EMPTY 61, MORE 0, FEWER 5; failing legs FIXABLE 57, IRREGULAR 9. (-) = window slot without a real departure within 3 min.

## karvinsko: 200 timed legs, 134 ok, 61 EMPTY, 0 MORE, 5 FEWER (0 auto, 200 hand); failing: 57 FIXABLE, 9 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 512 | 512 | 40 | Karviná, Fryštát, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:10 12:50 13:30 14:10(-) 14:50 15:30(-) 16:10 16:50 17:30(-) | 12:10 12:50 13:10 13:30 13:50 14:50 15:50 16:10 16:50 17:25 | FIXABLE: every 180 0:50 1:10 1:30 1:50 2:50 (17 exact over the day) |
| 514 | 514 | 60 | Karviná, Fryštát, autobusové nádraží → státní hranice | EMPTY | hand | 12:10 13:10(-) 14:10(-) 15:10 16:10 17:10 18:10 19:10 | 12:10 12:46 13:05 13:55 14:24 15:10 16:10 17:10 18:10 19:10 | FIXABLE: every 360 0:10 0:46 1:05 2:24 3:10 4:10 5:10 (11 exact over the day) |
| 514 | 514 | 60 | Karviná, Ráj, státní hranice → autobusové nádraží | EMPTY | hand | 12:30 13:30(-) 14:30(-) 15:30 16:30 17:30 18:30 19:30 | 12:30 13:22 15:30 16:30 17:30 18:30 19:30 | FIXABLE: every 480 0:30 1:30 2:30 3:30 4:30 5:22 7:30 (12 exact over the day) |
| 515 | 515 Důl Darkov | 480 | Karviná, Fryštát, autobusové nádraží → Důl Darkov | EMPTY | hand | 13:11(-) |  | IRREGULAR |
| 518 | 518 | 40 | Karviná, Fryštát, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:30 13:10(-) 13:50(-) 14:30 15:10 15:50(-) 16:30 17:10(-) 17:50(-) | 12:30 14:10 14:30 15:10 15:30 16:30 17:30 | FIXABLE: every 240 0:30 1:30 2:10 2:30 3:10 3:30 (13 exact over the day) |
| 520 | 514 + 520 | 60 | Karviná, Staré Město, konečná → autobusové nádraží | EMPTY | hand | 15:30 16:30(-) 17:30 18:30(-) 19:30 | 15:30 17:30 18:12 19:30 | FIXABLE: every 120 0:12 1:30 (6 exact over the day) |
| 501 | 501 | 480 | Orlová, Lutyně, autobusové nádraží → u Kornase | EMPTY | hand | 12:30(-) 16:30 | 16:30 | FIXABLE: every 480 0:30 (1 exact over the day) |
| 501 | 501 Elektrárna | 480 | Orlová, Lazy, u Kornase → autobusová stanice | EMPTY | hand | 19:00(-) |  | IRREGULAR |
| 503 | 503 | 480 | Orlová, Město, Mezilesí → u Kornase | EMPTY | hand | 12:37(-) |  | IRREGULAR |
| 504 | 504 | 120 | Orlová, Lazy, u Kornase → autobusové nádraží | EMPTY | hand | 12:00 14:00(-) 16:00 18:00 | 12:00 15:00 16:03 18:03 18:56 | FIXABLE: every 360 0:00 0:03 3:00 4:03 (5 exact over the day) |
| 504 | 504 Dětmarovice | 480 | Dětmarovice, železniční stanice → u Kornase | EMPTY | hand | 16:18(-) 19:20 | 19:20 | FIXABLE: every 480 3:20 (1 exact over the day) |
| 505 | 505 Dolní Lutyně | 480 | Orlová, Lutyně, pošta → obecní úřad | EMPTY | hand | 14:38 19:25(-) | 14:38 | FIXABLE: every 480 6:38 (1 exact over the day) |
| 365 | 365 | 80 | Havířov, Podlesí, Těšínská → Anenská | EMPTY | hand | 12:25 13:45(-) 15:05(-) 16:25(-) 17:45(-) | 12:25 14:05 15:00 16:45 17:24 | FIXABLE: every 480 0:45 1:24 4:25 6:05 7:00 (5 exact over the day) |
| 365 | 365 | 80 | Frýdek-Místek, Místek, Anenská → autobusové nádraží | EMPTY | hand | 12:20(-) 13:40(-) 15:00 16:20(-) 17:40(-) | 15:00 16:30 17:50 | FIXABLE: every 480 0:30 1:50 7:00 (4 exact over the day) |
| 366 | 366 | 60 | Frýdek-Místek, Místek, Anenská → autobusové nádraží | EMPTY | hand | 13:10(-) 14:10(-) 15:10 16:10 17:10(-) 18:10(-) 19:10(-) | 13:20 14:30 15:10 16:10 16:58 18:58 | FIXABLE: every 480 0:10 0:58 2:58 5:20 6:30 7:10 (6 exact over the day) |
| 366 | 366 | 60 | Havířov, Podlesí, Těšínská → Anenská | EMPTY | hand | 13:20(-) 14:20(-) 15:20(-) 16:20 17:20(-) 18:20(-) | 15:30 16:20 | FIXABLE: every 480 0:20 7:30 (2 exact over the day) |
| 369 | 369 | 60 | Frýdek-Místek, Místek, Anenská → autobusové nádraží | EMPTY | hand | 12:30 13:30 14:30(-) 15:30(-) 16:30 17:30 18:30 | 12:30 13:30 14:45 15:40 16:30 17:30 18:30 | FIXABLE: every 240 0:30 1:30 2:30 3:40 (10 exact over the day) |
| 369 | 369 | 60 | Havířov, Podlesí, Těšínská → Anenská | EMPTY | hand | 12:45 13:45(-) 14:45(-) 15:45(-) 16:45(-) 17:45 18:45 | 12:45 14:10 16:40 17:45 18:45 | FIXABLE: every 480 0:40 1:45 2:45 4:45 6:10 (6 exact over the day) |
| 465 | 465 | 480 | Třanovice, křižovatka → autobusové nádraží | EMPTY | hand | 12:11(-) 13:16 14:16 16:06 | 13:16 14:16 16:06 | FIXABLE: every 480 0:06 5:16 6:16 (3 exact over the day) |
| 440 | 440 | 30 | Havířov, Šumbark, točna 2. etapa → Hranečník | EMPTY | hand | 14:27 14:57 15:27 15:57 16:27 16:57(-) 17:27 17:57(-) | 14:27 14:57 15:27 15:57 16:27 16:47 17:27 | FIXABLE: every 180 0:27 0:57 1:27 1:47 2:27 2:57 (11 exact over the day) |
| 440 | 440 Bartovice | 120 | Havířov, Šumbark, točna 2. etapa → Hranečník | EMPTY | hand | 12:46 14:46(-) 16:46 | 12:45 16:47 | FIXABLE: every 480 0:47 4:45 (2 exact over the day) |
| 440 | 440 Bartovice | 120 | Ostrava, Hranečník → točna 2. etapa | EMPTY | hand | 13:58(-) 15:58(-) 17:58(-) | 13:48 14:13 14:28 17:43 | FIXABLE: every 480 1:43 5:48 6:13 6:28 (5 exact over the day) |
| 441 | 441 | 60 | Havířov, Podlesí, autobusové nádraží → Hranečník | FEWER | hand | 13:32 14:32 15:32 16:32 17:32 18:32 | 13:32 13:47 14:17 14:32 14:47 15:17 15:32 15:47 16:17 16:32 17:32 18:02 18:32 | FIXABLE: every 240 0:17 0:32 1:32 1:47 2:02 2:32 3:17 3:32 (13 exact over the day) |
| 441 | 441 B | 480 | Havířov, Podlesí, autobusové nádraží → Hranečník | EMPTY | hand | 12:53(-) 18:40(-) 19:48 | 12:04 19:46 | FIXABLE: every 480 3:46 4:04 (2 exact over the day) |
| 442 | 442 + 441 | 60 | Havířov, Podlesí, autobusové nádraží → Hranečník | FEWER | hand | 14:47 15:17 15:47 16:17 16:47(-) | 14:32 14:47 15:17 15:32 15:47 16:17 16:32 | FIXABLE: every 60 :17 :32 :47 (15 exact over the day) |
| 444 | 444 Hrabová | 480 | Havířov, Podlesí, autobusové nádraží → PZ jih | EMPTY | hand | 12:40(-) 12:47 | 12:47 | FIXABLE: every 480 4:47 (1 exact over the day) |
| 445 | 445 | 80 | Ostrava, Poruba, Opavská → autobusové nádraží | EMPTY | hand | 12:45 14:05(-) 15:25(-) 16:45(-) 18:05(-) | 12:44 14:14 15:32 16:32 18:10 | FIXABLE: every 360 0:10 0:44 2:14 3:32 4:32 (6 exact over the day) |
| 445 | 445 | 80 | Havířov, Podlesí, autobusové nádraží → Opavská | EMPTY | hand | 12:45(-) 14:05(-) 15:25(-) 16:45 18:05(-) | 12:57 14:12 15:12 16:47 | FIXABLE: every 480 0:47 4:57 6:12 7:12 (4 exact over the day) |
| 446 | 446 | 480 | Šenov, bytovky → autobusové nádraží | EMPTY | hand | 15:10(-) |  | IRREGULAR |
| 448 | 448 Kartonážka | 480 | Havířov, Podlesí, autobusové nádraží → Poliklinika | EMPTY | hand | 13:03 15:05(-) 17:03 | 13:03 17:03 | FIXABLE: every 240 1:03 (4 exact over the day) |
| 448 | 448 Kartonážka | 480 | Ostrava, Hrabůvka, Poliklinika → autobusové nádraží | EMPTY | hand | 14:00 15:55(-) 18:05 | 14:00 18:05 | FIXABLE: every 480 2:05 6:00 (3 exact over the day) |
| 448 | 448 + 445 | 480 | Ostrava, Poruba, Opavská → AVION | EMPTY | hand | 12:57(-) |  | IRREGULAR |
| 451 | 451 | 30 | Havířov, Podlesí, autobusové nádraží → autobusové nádraží | EMPTY | hand | 14:00 14:30(-) 15:00 15:30 16:00 16:30 17:00(-) 17:30 | 14:00 14:15 14:35 15:00 15:30 16:00 16:30 17:30 | FIXABLE: every 240 0:00 0:30 1:30 2:00 2:15 2:35 3:00 3:30 (24 exact over the day) |
| 451 | 451 | 30 | Orlová, Lutyně, autobusové nádraží → autobusové nádraží | EMPTY | hand | 14:16(-) 14:46(-) 15:16(-) 15:46 16:16 16:46(-) 17:16 17:46 | 14:06 14:20 15:01 15:20 15:46 16:16 17:18 17:48 | FIXABLE: every 240 0:16 1:18 1:48 2:06 2:20 3:01 3:20 3:46 (15 exact over the day) |
| 455 | 455 | 480 | Havířov, Podlesí, autobusové nádraží → Důl Darkov | EMPTY | hand | 13:20(-) |  | IRREGULAR |
| 532 | 532 | 60 | Karviná, Fryštát, autobusové nádraží → Náměstí Republiky | EMPTY | hand | 13:38 14:38 15:38(-) 16:38(-) | 13:03 13:38 14:38 15:20 16:20 16:51 | FIXABLE: every 480 0:20 0:51 5:03 5:38 6:38 7:20 (7 exact over the day) |
| 533 | 533 | 60 | Havířov, Podlesí, autobusové nádraží → autobusové nádraží | EMPTY | hand | 14:05(-) 14:40 15:05 15:40 16:05 16:40 17:05 17:40(-) | 14:00 14:25 14:40 15:05 15:40 16:05 16:40 17:05 17:50 | FIXABLE: every 160 0:05 0:40 1:05 1:20 1:45 2:20 (14 exact over the day) |
| 534 | 534 | 60 | Ostrava, Hranečník → autobusové nádraží | FEWER | hand | 13:55 14:55 15:55 16:55 17:55 | 13:25 13:55 14:25 14:55 15:25 15:55 16:55 17:55 | FIXABLE: every 240 0:55 1:25 1:55 2:25 2:55 3:25 3:55 (14 exact over the day) |
| 535 | 535 | 60 | Ostrava, Hranečník → autobusové nádraží | FEWER | hand | 13:25 14:25 15:25 16:25 17:25 18:25 | 13:25 13:55 14:25 14:55 15:25 15:55 16:25 16:55 17:25 17:55 18:25 | FIXABLE: every 30 :25 (19 exact over the day) |
| 535 | 535 | 60 | Karviná, Fryštát, autobusové nádraží → Hranečník | EMPTY | hand | 13:01 14:01(-) 15:01(-) 16:01 17:01 18:01(-) | 13:01 13:51 16:01 17:01 | FIXABLE: every 288 1:37 2:37 3:25 4:15 (5 exact over the day) |
| 537 | 537 | 480 | Karviná, Fryštát, autobusové nádraží → konečná | FEWER | hand | 12:37 13:37 15:37 18:37 | 12:37 13:34 14:37 15:37 17:37 18:37 | FIXABLE: every 360 0:37 1:34 2:37 3:37 5:37 (7 exact over the day) |
| 537 | 537 | 480 | Petrovice u Karviné, Závada, konečná → autobusové nádraží | EMPTY | hand | 12:05(-) 13:05 14:05 17:00(-) | 12:10 13:05 14:05 15:21 16:21 18:21 | FIXABLE: every 480 0:21 2:21 4:10 5:05 6:05 7:21 (6 exact over the day) |
| 538 | 538 | 60 | Petrovice u Karviné, Prstná, konečná → autobusové nádraží | EMPTY | hand | 12:08 13:08(-) 14:08(-) 15:08 16:08 17:08 | 12:08 13:03 14:23 15:08 16:08 17:08 | FIXABLE: every 240 0:08 1:08 2:23 3:08 (9 exact over the day) |
| 538 | 538 | 60 | Karviná, Fryštát, autobusové nádraží → konečná | EMPTY | hand | 12:35 13:35(-) 14:35(-) 15:35(-) 16:35(-) | 12:35 13:29 14:40 15:40 16:29 17:29 | FIXABLE: every 360 0:35 1:29 2:40 3:40 4:29 5:29 (7 exact over the day) |
| 541 | 541 | 480 | Karviná, Fryštát, autobusové nádraží → Důl ČSM-Jih | EMPTY | hand | 13:05(-) |  | IRREGULAR |
| 582 | 582 | 60 | Horní Suchá, škola → autobusové nádraží | EMPTY | hand | 13:30(-) 14:30 15:30 16:30(-) | 14:30 15:30 16:25 | FIXABLE: every 480 0:25 6:30 7:30 (3 exact over the day) |
| 582 | 582 škola | 480 | Stonava, PZKO → škola | EMPTY | hand | 15:21(-) |  | IRREGULAR |
| 583 | 583 Podlesí | 480 | Havířov, Podlesí, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:22(-) 18:22 19:22 | 12:15 18:20 19:20 | FIXABLE: every 480 2:20 3:20 4:15 (3 exact over the day) |
| 543 | 543 | 60 | Dětmarovice, železniční stanice → hlavní nádraží | EMPTY | hand | 13:04 14:04(-) 15:04 16:04(-) | 13:04 15:04 | FIXABLE: every 120 1:04 (4 exact over the day) |
| 546 | 546 | 60 | Karviná, Fryštát, autobusové nádraží → železniční stanice | EMPTY | hand | 14:15(-) 15:15(-) 16:15 17:15(-) 18:15 | 14:25 16:15 18:15 | FIXABLE: every 480 0:15 2:15 6:25 (3 exact over the day) |
| 546 | 546 | 60 | Bohumín, Nový Bohumín, železniční stanice → autobusové nádraží | EMPTY | hand | 14:50(-) 15:50(-) 16:50(-) 17:50(-) 18:50 | 18:50 | FIXABLE: every 360 0:50 (2 exact over the day) |
| 552 | 552 | 480 | Orlová, Lutyně, autobusové nádraží → Náměstí Republiky | EMPTY | hand | 12:40 13:40 14:45 17:30(-) | 12:40 13:40 14:45 | FIXABLE: every 480 4:40 5:40 6:45 (4 exact over the day) |
| 553 | 553 Lutyně | 60 | Ostrava, hlavní nádraží → autobusové nádraží | EMPTY | hand | 14:02(-) 15:02(-) 16:02(-) 17:02 18:02 19:02 | 14:52 15:52 17:02 18:02 19:02 | FIXABLE: every 480 1:02 2:02 3:02 6:52 7:52 (5 exact over the day) |
| 553 | 553 Lutyně | 60 | Orlová, Lutyně, autobusové nádraží → hlavní nádraží | EMPTY | hand | 14:01(-) 15:01(-) 16:01 17:01(-) 18:01(-) 19:01(-) | 14:21 16:01 19:21 | FIXABLE: every 360 1:21 2:21 4:01 (3 exact over the day) |
| 555 | 555 Mírová | 60 | Bohumín, Starý Bohumín, náměstí Svobody → Náměstí Republiky | EMPTY | hand | 15:00 16:00 17:00 18:00(-) | 15:00 16:00 17:00 18:15 | FIXABLE: every 288 0:36 1:36 2:36 3:51 (4 exact over the day) |
| 557 | 557 | 80 | Orlová, Lutyně, autobusové nádraží → železniční stanice | EMPTY | hand | 12:03(-) 13:23(-) 14:43 16:03(-) 17:23(-) 18:43(-) | 12:57 14:40 15:42 | FIXABLE: every 480 4:57 6:40 7:42 (3 exact over the day) |
| 557 | 557 | 80 | Bohumín, Nový Bohumín, železniční stanice → autobusové nádraží | EMPTY | hand | 12:46(-) 14:06(-) 15:26(-) 16:46(-) 18:06(-) 19:26(-) | 13:14 14:18 14:58 19:14 | FIXABLE: every 480 3:14 5:14 6:18 6:58 (5 exact over the day) |
| 558 | 558 | 60 | Orlová, Lutyně, autobusové nádraží → železniční stanice | EMPTY | hand | 14:02(-) 15:02 16:02 17:02 18:02(-) | 14:12 15:02 16:02 17:02 | FIXABLE: every 240 0:02 1:02 2:12 3:02 (9 exact over the day) |
| 558 | 558 | 60 | Bohumín, Nový Bohumín, železniční stanice → autobusové nádraží | EMPTY | hand | 14:16(-) 15:16 16:16(-) 17:16 18:16 | 15:16 15:50 17:16 18:16 | FIXABLE: every 180 0:16 0:50 2:16 (5 exact over the day) |
| 559 | 559 | 60 | Orlová, Lutyně, autobusové nádraží → autobusová stanice | EMPTY | hand | 12:15(-) 13:15(-) 14:15(-) 15:15 16:15(-) 17:15(-) 18:15(-) 19:15(-) | 14:00 15:15 16:55 19:00 | FIXABLE: every 480 0:55 3:00 6:00 7:15 (4 exact over the day) |
| 559 | 559 | 60 | Bohumín, Nový Bohumín, autobusová stanice → autobusové nádraží | EMPTY | hand | 12:50(-) 13:50(-) 14:50(-) 15:50(-) 16:50 17:50(-) 18:50 19:50 | 12:20 13:05 14:05 15:40 16:50 17:20 18:50 19:50 | FIXABLE: every 480 0:50 1:20 2:50 3:50 4:20 5:05 6:05 7:40 (9 exact over the day) |
| 560 | 560 | 60 | Orlová, Lutyně, autobusové nádraží → autobusová stanice | EMPTY | hand | 12:40 13:40(-) 14:40 15:40(-) 16:40(-) 17:40(-) | 12:40 14:40 15:45 17:50 | FIXABLE: every 480 1:50 4:40 6:40 7:45 (4 exact over the day) |
| 560 | 560 | 60 | Bohumín, Nový Bohumín, autobusová stanice → autobusové nádraží | EMPTY | hand | 13:10(-) 14:10(-) 15:10 16:10(-) 17:10(-) | 13:31 14:35 15:10 16:00 17:50 | FIXABLE: every 288 0:11 0:46 1:36 3:26 3:55 (5 exact over the day) |
| 560 | 560 Elektrárna | 480 | Bohumín, Nový Bohumín, autobusová stanice → autobusová stanice | EMPTY | hand | 13:30(-) |  | IRREGULAR |
| 564 | 564 škola | 480 | Orlová, Lutyně, věžáky → restaurace | EMPTY | hand | 13:40 14:50(-) | 13:40 | FIXABLE: every 480 5:40 (1 exact over the day) |
| 565 | 565 Kopytov | 480 | Bohumín, Kopytov, točna → autobusová stanice | EMPTY | hand | 13:25 15:07(-) | 13:25 | FIXABLE: every 480 5:25 (1 exact over the day) |

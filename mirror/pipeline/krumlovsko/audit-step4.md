# Step 4 audit, ODIS regional sheets

Timed legs: 68; ok 49, EMPTY 17, MORE 0, FEWER 2; failing legs FIXABLE 15, IRREGULAR 4. (-) = window slot without a real departure within 3 min.

## krumlovsko: 68 timed legs, 49 ok, 17 EMPTY, 0 MORE, 2 FEWER (0 auto, 68 hand); failing: 15 FIXABLE, 4 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 535 | 535 | 60 | České Budějovice, autobusové nádraží → Horní Planá | EMPTY | hand | 16:05(-) 17:05(-) | 16:10 17:10 | FIXABLE: every 60 :10 (4 exact over the day) |
| 535 | 535 | 60 | Horní Planá → autobusové nádraží | EMPTY | hand | 15:37(-) 16:37(-) | 16:30 | FIXABLE: every 120 0:30 (2 exact over the day) |
| 540 | 540 | 60 | Kaplice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 15:31(-) 16:31 | 16:03 16:30 | FIXABLE: every 120 0:03 0:30 (9 exact over the day) |
| 540 | 540 Velešín | 120 | České Budějovice, autobusové nádraží → autobusové nádraží | FEWER | hand | 16:00 | 15:30 16:00 16:30 17:00 | FIXABLE: every 30 :00 (20 exact over the day) |
| 540 | 540 Velešín | 120 | Velešín, autobusové nádraží → autobusové nádraží | EMPTY | hand | 16:35(-) | 15:50 16:23 16:55 | FIXABLE: every 120 0:23 0:55 1:50 (10 exact over the day) |
| 503 | 503 Zlatá Koruna | 480 | Velešín, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:05(-) |  | IRREGULAR |
| 503 | 503 Zlatá Koruna | 480 | Velešín, autobusové nádraží → autobusové nádraží | EMPTY | hand | 14:05(-) |  | IRREGULAR |
| 503 | 503 Zlatá Koruna | 480 | Velešín, autobusové nádraží → autobusové nádraží | EMPTY | hand | 17:31(-) |  | IRREGULAR |
| 520 | 520 | 480 | Český Krumlov, autobusové nádraží → Ktiš | EMPTY | hand | 14:40 16:10 19:50(-) | 14:40 16:10 | FIXABLE: every 480 0:10 6:40 (2 exact over the day) |
| 522 | 522 | 480 | Český Krumlov, autobusové nádraží → Nová Ves [CK] | EMPTY | hand | 13:15 15:15 16:56(-) 18:45 | 13:15 15:15 16:50 18:45 | FIXABLE: every 480 0:50 2:45 5:15 7:15 (4 exact over the day) |
| 522 | 522 Borová | 480 | Nová Ves [CK] → Tovární točna | EMPTY | hand | 15:15(-) | 12:25 | FIXABLE: every 480 4:25 (2 exact over the day) |
| 525 | 525 Holubov | 480 | Křemže, Chlum, rozcestí 0.3 → Holubov | FEWER | hand | 14:10 | 14:10 14:54 18:04 | FIXABLE: every 480 2:04 6:10 6:54 (3 exact over the day) |
| 525 | 525 Holubov | 480 | Holubov → rozcestí 0.3 | EMPTY | hand | 15:23(-) |  | IRREGULAR |
| 542 | 542 | 480 | Soběnov → autobusové nádraží | EMPTY | hand | 13:30 15:28(-) 16:50 | 13:30 16:48 | FIXABLE: every 480 0:48 5:30 (2 exact over the day) |
| 546 | 546 | 480 | Dolní Dvořiště, Tichá → autobusové nádraží | EMPTY | hand | 13:55 15:55 17:10(-) 19:10(-) | 13:55 15:55 | FIXABLE: every 480 5:55 7:55 (2 exact over the day) |
| 548 | 548 | 480 | Loučovice → autobusové nádraží | EMPTY | hand | 12:42(-) 15:00 17:05 18:38 19:10(-) | 12:30 15:00 17:05 18:40 | FIXABLE: every 480 1:05 2:40 4:30 7:00 (4 exact over the day) |
| 549 | 549 | 60 | Kaplice, autobusové nádraží → Rožmitál na Šumavě | EMPTY | hand | 15:30 16:30(-) | 15:30 16:45 | FIXABLE: every 180 0:30 1:45 (5 exact over the day) |
| 549 | 549 | 60 | Rožmitál na Šumavě → autobusové nádraží | EMPTY | hand | 15:55(-) 16:55(-) | 16:00 | FIXABLE: every 120 0:00 (4 exact over the day) |
| 335075 | MHD Český Krumlov 75 | 60 | Český Krumlov, U Supermarketu → Kemp | EMPTY | hand | 15:53(-) 16:53(-) | 15:41 16:58 | FIXABLE: every 288 1:17 2:34 (3 exact over the day) |

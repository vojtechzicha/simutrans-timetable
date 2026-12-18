# Step 4 audit, ODIS regional sheets

Timed legs: 217; ok 210, EMPTY 1, MORE 0, FEWER 6; failing legs FIXABLE 7, IRREGULAR 0. (-) = window slot without a real departure within 3 min.

## breclavsko-hodoninsko: 217 timed legs, 210 ok, 1 EMPTY, 0 MORE, 6 FEWER (0 auto, 217 hand); failing: 7 FIXABLE, 0 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 542 | 542 | 60 | Břeclav, autobusové nádraží → autobusové nádraží | FEWER | hand | 15:14 16:14 | 14:24 14:44 15:14 16:14 | FIXABLE: every 120 0:14 0:24 0:44 1:14 (16 exact over the day) |
| 573 | 573 | 120 | Břeclav, autobusové nádraží → obecní úřad | FEWER | hand | 14:21 | 13:46 14:21 15:21 | FIXABLE: every 120 0:21 1:21 1:46 (9 exact over the day) |
| 642 | 642 Ždánice | 480 | Kyjov, autobusová stanice → Ždánice | FEWER | hand | 13:41 14:41 15:41 | 12:41 13:41 14:41 15:41 16:11 | FIXABLE: every 240 0:11 0:41 1:41 2:41 3:41 (8 exact over the day) |
| 662 | 662 Čejč | 480 | Kyjov, autobusová stanice → náměstí | FEWER | hand | 13:39 14:09 16:39 | 13:39 14:09 15:09 16:09 16:39 | FIXABLE: every 240 0:09 0:39 1:39 2:09 3:09 (8 exact over the day) |
| 663 | 663 | 480 | Hodonín, autobusové nádraží → autobusová stanice | FEWER | hand | 13:17 13:47 14:47 15:17 15:32 16:17 16:47 17:22 | 13:17 13:32 13:47 14:02 14:32 14:47 15:17 15:32 16:17 16:47 17:22 | FIXABLE: every 240 0:17 0:47 1:17 1:22 1:32 2:02 2:47 3:17 (17 exact over the day) |
| 663 | 663 | 480 | Kyjov, autobusová stanice → autobusové nádraží | FEWER | hand | 13:05 13:40 14:10 14:40 15:10 15:40 16:10 17:10 | 13:05 13:25 13:40 13:55 14:10 14:25 14:40 15:10 15:40 16:10 17:10 | FIXABLE: every 240 0:10 1:05 1:10 1:40 1:55 2:10 2:25 3:10 (18 exact over the day) |
| 668 | 668 | 60 | Čeložnice → autobusová stanice | EMPTY | hand | 16:23 17:23(-) | 16:23 17:13 | FIXABLE: every 90 1:23 (4 exact over the day) |

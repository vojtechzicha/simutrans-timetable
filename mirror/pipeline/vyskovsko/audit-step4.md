# Step 4 audit, ODIS regional sheets

Timed legs: 135; ok 99, EMPTY 33, MORE 0, FEWER 3; failing legs FIXABLE 32, IRREGULAR 4. (-) = window slot without a real departure within 3 min.

## vyskovsko: 135 timed legs, 99 ok, 33 EMPTY, 0 MORE, 3 FEWER (0 auto, 135 hand); failing: 32 FIXABLE, 4 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 107 | 107 | 30 | Brno, ÚAN Zvonařka → autobusové nádraží | FEWER | hand | 14:32 15:02 15:32 16:02 | 14:34 14:49 15:04 15:19 15:34 15:49 16:04 16:24 | FIXABLE: every 15 :04 (27 exact over the day) |
| 730 | 730 | 60 | Vyškov, autobusové nádraží → autobusová stanice | EMPTY | hand | 14:00(-) 15:00 | 15:00 | FIXABLE: every 120 1:00 (6 exact over the day) |
| 730 | 730 | 60 | Rousínov, autobusová stanice → autobusové nádraží | EMPTY | hand | 14:30(-) 15:30 | 14:00 15:30 | FIXABLE: every 120 0:00 1:30 (8 exact over the day) |
| 620 | 620 | 60 | Slavkov u Brna, poliklinika → horní železniční stanice | EMPTY | hand | 16:17(-) 17:17(-) | 16:31 | FIXABLE: every 120 0:31 (7 exact over the day) |
| 620 | 620 | 60 | Křenovice, horní železniční stanice → poliklinika | EMPTY | hand | 15:40 16:40(-) | 15:40 | FIXABLE: every 120 1:40 (7 exact over the day) |
| 610 | 610 | 30 | Dambořice → železniční stanice | EMPTY | hand | 14:49(-) 15:19(-) 15:49(-) 16:19(-) | 14:56 15:26 15:56 16:26 | FIXABLE: every 30 :26 (20 exact over the day) |
| 610 | 610 Lovčičky | 120 | Sokolnice, železniční stanice → Lovčičky | FEWER | hand | 16:26 | 14:56 15:30 15:56 16:26 | FIXABLE: every 160 0:26 1:36 2:10 2:36 (6 exact over the day) |
| 731 | 731 Vítovice | 60 | Rousínov, autobusová stanice → Vítovice | EMPTY | hand | 16:05 17:05(-) | 16:05 | FIXABLE: every 120 0:05 (3 exact over the day) |
| 731 | 731 Vítovice | 60 | Rousínov, Vítovice → autobusová stanice | EMPTY | hand | 16:17 17:17(-) | 16:17 | FIXABLE: every 120 0:17 (7 exact over the day) |
| 750 | 750 | 90 | Nové Sady → autobusové nádraží | EMPTY | hand | 16:04(-) | 15:44 | FIXABLE: every 480 7:44 (1 exact over the day) |
| 750 | 750 Opatovice | 60 | Vyškov, autobusové nádraží → náves | EMPTY | hand | 16:10(-) 17:10(-) | 15:30 16:30 | FIXABLE: every 60 :30 (4 exact over the day) |
| 750 | 750 Rychtářov | 120 | Vyškov, autobusové nádraží → točna | EMPTY | hand | 16:30(-) |  | IRREGULAR |
| 750 | 750 Rychtářov | 120 | Vyškov, Rychtářov, točna → autobusové nádraží | EMPTY | hand | 17:15(-) | 16:00 | FIXABLE: every 480 0:00 (1 exact over the day) |
| 756 | 756 | 120 | Vyškov, autobusové nádraží → Podivice | EMPTY | hand | 16:07(-) | 16:17 | FIXABLE: every 120 0:17 (2 exact over the day) |
| 756 | 756 | 120 | Podivice → autobusové nádraží | EMPTY | hand | 17:04(-) |  | IRREGULAR |
| 751 | 751 | 60 | Vyškov, autobusové nádraží → obecní úřad | EMPTY | hand | 16:05(-) 17:05(-) | 16:35 | FIXABLE: every 90 0:05 (3 exact over the day) |
| 751 | 751 | 60 | Lysovice, obecní úřad → autobusové nádraží | EMPTY | hand | 15:35 16:35(-) | 15:35 16:55 | FIXABLE: every 80 0:55 (3 exact over the day) |
| 752 | 752 | 60 | Vyškov, autobusové nádraží → Vážany | EMPTY | hand | 15:11 16:11(-) | 14:41 15:11 16:36 | FIXABLE: every 180 0:11 1:36 2:41 (4 exact over the day) |
| 753 | 753 | 60 | Vyškov, autobusové nádraží → náměstí | EMPTY | hand | 14:21(-) 15:21 | 13:54 14:09 14:41 15:21 | FIXABLE: every 180 0:21 1:54 2:09 2:41 (5 exact over the day) |
| 753 | 753 Ivanovice | 120 | Ivanovice na Hané, autobusová stanice → Pačlavice | EMPTY | hand | 14:21(-) | 13:46 | FIXABLE: every 360 1:46 (2 exact over the day) |
| 753 | 753 Ivanovice | 120 | Pačlavice → autobusová stanice | EMPTY | hand | 14:04(-) | 13:54 14:34 | FIXABLE: every 480 5:54 6:34 (2 exact over the day) |
| 754 | 754 | 60 | Ivanovice na Hané, autobusová stanice → Orlovice | EMPTY | hand | 14:31(-) 15:31 | 14:21 14:51 15:31 | FIXABLE: every 120 0:21 0:51 1:31 (6 exact over the day) |
| 754 | 754 | 60 | Orlovice → autobusová stanice | EMPTY | hand | 15:05(-) 16:05(-) | 14:20 14:50 15:30 | FIXABLE: every 160 1:00 1:30 2:10 (4 exact over the day) |
| 166 | 166 | 60 | Vyškov, autobusové nádraží → železniční stanice | EMPTY | hand | 16:02 17:02(-) | 16:02 16:37 | FIXABLE: every 90 0:07 1:02 (4 exact over the day) |
| 166 | 166 | 60 | Brankovice, železniční stanice → autobusové nádraží | EMPTY | hand | 15:59(-) 16:59 | 16:57 | FIXABLE: every 90 0:27 (3 exact over the day) |
| 167 | 167 | 60 | Blansko, autobusová stanice → autobusové nádraží | FEWER | hand | 15:13 16:13 | 14:21 14:36 15:13 16:14 | FIXABLE: every 144 0:12 0:49 1:50 2:21 (5 exact over the day) |
| 640 | 640 | 60 | Bučovice, autobusová stanice → škola | EMPTY | hand | 16:21 17:21(-) | 16:21 16:51 | FIXABLE: every 120 0:21 0:51 (6 exact over the day) |
| 641 | 641 | 60 | Bučovice, autobusová stanice → Mouřínov | EMPTY | hand | 16:10 17:10(-) | 16:10 | FIXABLE: every 120 0:10 (3 exact over the day) |
| 643 | 643 | 60 | Bučovice, u školy → škola | EMPTY | hand | 16:01 17:01(-) | 16:01 | FIXABLE: every 120 0:01 (5 exact over the day) |
| 643 | 643 | 60 | Brankovice, škola → u školy | EMPTY | hand | 16:05(-) 17:05(-) |  | IRREGULAR |
| 650 | 650 | 120 | Koryčany, náměstí → Bohdalice | EMPTY | hand | 14:00(-) | 13:20 14:20 | FIXABLE: every 60 :20 (4 exact over the day) |
| 651 | 651 | 60 | Nesovice, železniční stanice → točna | EMPTY | hand | 14:19(-) 15:19(-) | 13:49 15:29 | FIXABLE: every 180 0:29 1:49 (4 exact over the day) |
| 651 | 651 | 60 | Kožušice, točna → železniční stanice | EMPTY | hand | 13:55(-) 14:55(-) |  | IRREGULAR |
| 741 | 741 + 742 | 60 | Vyškov, poliklinika → Fritzmeier | EMPTY | hand | 16:10(-) 17:10(-) | 15:40 16:20 17:15 | FIXABLE: every 240 0:20 1:15 3:40 (5 exact over the day) |
| 741 | 741 + 742 | 60 | Vyškov, Fritzmeier → poliklinika | EMPTY | hand | 15:40 16:40(-) | 15:40 16:10 17:10 | FIXABLE: every 90 0:40 1:10 (7 exact over the day) |
| 743 | 743 | 60 | Vyškov, poliklinika → autobusové nádraží | EMPTY | hand | 15:50(-) 16:50 | 16:10 16:50 | FIXABLE: every 120 0:10 0:50 (6 exact over the day) |

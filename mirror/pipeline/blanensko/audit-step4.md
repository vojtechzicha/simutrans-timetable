# Step 4 audit, ODIS regional sheets

Timed legs: 200; ok 155, EMPTY 39, MORE 0, FEWER 6; failing legs FIXABLE 38, IRREGULAR 7. (-) = window slot without a real departure within 3 min.

## blanensko: 200 timed legs, 155 ok, 39 EMPTY, 0 MORE, 6 FEWER (0 auto, 200 hand); failing: 38 FIXABLE, 7 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 215 | 215 | 30 | Adamov, Horka točna → III točna | EMPTY | hand | 15:43(-) 16:13 16:43 17:13 | 15:54 16:14 16:45 17:10 | FIXABLE: every 120 0:14 0:45 1:10 1:54 (8 exact over the day) |
| 222 | 222 | 60 | Blansko, autobusové stanoviště → Zborovce | EMPTY | hand | 14:03(-) 15:03 | 13:40 13:45 14:16 14:49 15:03 | FIXABLE: every 120 0:16 0:49 1:03 1:40 1:45 (10 exact over the day) |
| 222 | 222 | 60 | Blansko, Zborovce → autobusové stanoviště | EMPTY | hand | 13:31 14:31(-) | 13:30 14:25 14:43 15:09 | FIXABLE: every 144 0:01 0:19 0:45 1:30 (5 exact over the day) |
| 222 | 222 Horní Lhota | 60 | Blansko, autobusové stanoviště → autobusové stanoviště | EMPTY | hand | 13:45 14:45(-) | 13:45 14:49 | FIXABLE: every 288 0:25 4:09 (2 exact over the day) |
| 223 | 223 | 60 | Blansko, autobusové stanoviště → Těchov | EMPTY | hand | 15:36(-) 16:36 | 16:36 | FIXABLE: every 120 0:36 (2 exact over the day) |
| 230 | 230 | 60 | Olomučany, točna → autobusové stanoviště | EMPTY | hand | 14:09 15:09(-) | 14:09 14:50 15:25 | FIXABLE: every 120 0:09 0:50 1:25 (5 exact over the day) |
| 231 | 231 | 60 | Blansko, autobusové stanoviště → Studnice | EMPTY | hand | 14:43 15:43(-) | 14:41 14:43 15:47 | FIXABLE: every 120 0:41 0:43 1:47 (11 exact over the day) |
| 231 | 231 Lipovec | 120 | Blansko, autobusové stanoviště → točna | FEWER | hand | 15:15 | 15:17 15:39 16:15 | FIXABLE: every 480 0:15 7:17 7:39 (3 exact over the day) |
| 231 | 231 Lipovec | 120 | Lipovec, točna → autobusové stanoviště | EMPTY | hand | 16:10(-) |  | IRREGULAR |
| 232 | 232 | 60 | Blansko, autobusové stanoviště → Vysočany | EMPTY | hand | 13:40(-) 14:40 | 14:40 | FIXABLE: every 180 2:40 (3 exact over the day) |
| 233 | 233 | 60 | Blansko, autobusové stanoviště → Benešov | FEWER | hand | 14:39 15:39 | 14:35 14:39 15:11 15:39 | FIXABLE: every 120 0:35 0:39 1:11 1:39 (16 exact over the day) |
| 233 | 233 | 60 | Benešov → autobusové stanoviště | EMPTY | hand | 15:22 16:22(-) | 14:50 15:22 15:46 | FIXABLE: every 120 0:50 1:22 1:46 (7 exact over the day) |
| 234 | 234 | 60 | Blansko, autobusové stanoviště → 17. listopadu | FEWER | hand | 13:55 14:55 | 13:55 14:10 14:40 14:55 | FIXABLE: every 120 0:10 0:40 0:55 1:55 (11 exact over the day) |
| 234 | 234 | 60 | Boskovice, 17. listopadu → autobusové stanoviště | FEWER | hand | 13:53 14:53 | 13:38 13:53 14:08 14:38 14:53 | FIXABLE: every 60 :08 :38 :53 (18 exact over the day) |
| 235 | 235 | 60 | Blansko, autobusové stanoviště → škola | FEWER | hand | 14:25 15:25 | 14:23 14:25 14:55 15:25 | FIXABLE: every 120 0:23 0:25 0:55 1:25 (12 exact over the day) |
| 235 | 235 | 60 | Lomnice, škola → autobusové stanoviště | EMPTY | hand | 14:34(-) 15:34 | 15:34 | FIXABLE: every 180 0:34 (2 exact over the day) |
| 240 | 240 | 60 | Sloup → železniční stanice | EMPTY | hand | 13:38 14:38(-) | 13:36 14:19 15:19 | FIXABLE: every 180 0:19 1:36 2:19 (4 exact over the day) |
| 250 | 250 + 301 | 60 | Brno, Královo Pole, nádraží → náměstí | EMPTY | hand | 16:01 17:01(-) | 16:01 | FIXABLE: every 480 0:01 (1 exact over the day) |
| 250 | 250 + 301 | 60 | Boskovice, Kosmonautů → náměstí | EMPTY | hand | 16:19 17:19(-) | 15:47 16:19 | FIXABLE: every 288 1:23 1:55 (3 exact over the day) |
| 250 | 250 + 301 | 60 | Černá Hora, náměstí → nádraží | EMPTY | hand | 15:55(-) 16:55 | 16:25 16:55 | FIXABLE: every 90 0:25 1:25 (4 exact over the day) |
| 301 | 301 | 60 | Brno, Královo Pole, nádraží → náměstí | EMPTY | hand | 16:16 17:16(-) | 16:16 16:31 17:26 | FIXABLE: every 120 0:16 0:31 1:26 (7 exact over the day) |
| 301 | 301 | 60 | Kunštát, náměstí → nádraží | EMPTY | hand | 16:13(-) 17:13(-) | 15:43 16:43 | FIXABLE: every 60 :43 (5 exact over the day) |
| 301 | 301 Olešnice | 120 | Olešnice, náměstí → nádraží | EMPTY | hand | 16:25(-) | 15:53 | FIXABLE: every 480 7:53 (1 exact over the day) |
| 251 | 251 | 60 | Boskovice, autobusové stanoviště → náměstí | EMPTY | hand | 13:48(-) 14:48(-) | 13:18 | FIXABLE: every 480 5:18 (1 exact over the day) |
| 251 | 251 | 60 | Jevíčko, náměstí → autobusové stanoviště | EMPTY | hand | 13:35(-) 14:35(-) |  | IRREGULAR |
| 254 | 254 | 120 | Boskovice, 17. listopadu → železniční stanice | EMPTY | hand | 16:13(-) |  | IRREGULAR |
| 254 | 254 | 120 | Boskovice, 17. listopadu → železniční stanice | EMPTY | hand | 15:15(-) |  | IRREGULAR |
| 255 | 255 | 60 | Letovice, železniční stanice → 17. listopadu | EMPTY | hand | 13:33 14:33(-) | 13:34 14:00 15:23 | FIXABLE: every 120 0:00 1:23 1:34 (5 exact over the day) |
| 256 | 256 | 60 | Olešnice, náměstí → 17. listopadu | EMPTY | hand | 14:13 15:13(-) | 14:13 15:26 | FIXABLE: every 120 0:13 1:26 (5 exact over the day) |
| 256 | 256 Rozseč | 120 | Olešnice, náměstí → 17. listopadu | EMPTY | hand | 14:11(-) | 14:46 | FIXABLE: every 480 6:46 (1 exact over the day) |
| 257 | 257 | 120 | Boskovice, 17. listopadu → náměstí | EMPTY | hand | 17:16(-) |  | IRREGULAR |
| 257 | 257 Lysice | 480 | Boskovice, 17. listopadu → pohostinství | FEWER | hand |  | 15:40 16:13 17:10 | FIXABLE: every 60 :10 :13 (5 exact over the day) |
| 260 | 260 | 90 | Šošůvka, Na bráně → autobusové stanoviště | EMPTY | hand | 15:56(-) 17:26(-) | 16:51 | FIXABLE: every 120 0:51 (2 exact over the day) |
| 262 | 262 | 60 | Kořenec, točna → autobusové stanoviště | EMPTY | hand | 14:12 15:12(-) | 14:11 15:18 | FIXABLE: every 160 0:51 1:58 (2 exact over the day) |
| 961 | 961 | 240 | Protivanov → autobusové stanoviště | EMPTY | hand | 15:10(-) |  | IRREGULAR |
| 271 | 271 | 90 | Velké Opatovice, závod → Kochov | EMPTY | hand | 16:12(-) | 16:04 | FIXABLE: every 480 0:04 (1 exact over the day) |
| 273 | 273 | 60 | Březová nad Svitavou, náměstí → náměstí | EMPTY | hand | 16:20 17:20(-) | 16:20 17:26 | FIXABLE: every 120 0:20 1:26 (9 exact over the day) |
| 274 | 274 | 60 | Bohuňov, náves → železniční stanice | EMPTY | hand | 15:37(-) 16:37(-) | 16:30 | FIXABLE: every 144 2:06 (2 exact over the day) |
| 276 | 276 | 90 | Letovice, železniční stanice → Hluboké u Kunštátu | EMPTY | hand | 16:36(-) | 16:06 17:06 | FIXABLE: every 60 :06 (6 exact over the day) |
| 276 | 276 | 90 | Kunštát, Hluboké u Kunštátu → železniční stanice | EMPTY | hand | 15:42(-) 17:12 | 16:12 17:12 | FIXABLE: every 60 :12 (7 exact over the day) |
| 245 | 245 | 480 | Kunice → pohostinství | EMPTY | hand | 16:28(-) |  | IRREGULAR |
| 157 | 157 Adamov | 90 | Adamov, železniční stanice → Bukovinka | EMPTY | hand | 14:22(-) | 13:30 14:55 | FIXABLE: every 120 0:55 1:30 (6 exact over the day) |
| 157 | 157 Adamov | 90 | Bukovinka → železniční stanice | EMPTY | hand | 13:34(-) | 13:06 14:36 | FIXABLE: every 120 0:36 1:06 (4 exact over the day) |
| 201 | 201 Křtiny | 60 | Brno, Židenice, nádraží → náměstí | EMPTY | hand | 16:25 17:25(-) | 15:54 16:25 16:54 | FIXABLE: every 120 0:25 0:54 1:54 (6 exact over the day) |
| 201 | 201 Křtiny | 60 | Křtiny, náměstí → nádraží | EMPTY | hand | 16:07 17:07(-) | 15:36 16:06 | FIXABLE: every 288 1:12 1:42 (3 exact over the day) |

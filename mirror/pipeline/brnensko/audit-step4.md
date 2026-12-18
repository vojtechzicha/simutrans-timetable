# Step 4 audit, ODIS regional sheets

Timed legs: 341; ok 279, EMPTY 2, MORE 0, FEWER 60; failing legs FIXABLE 62, IRREGULAR 0. (-) = window slot without a real departure within 3 min.

## brnensko: 341 timed legs, 279 ok, 2 EMPTY, 0 MORE, 60 FEWER (0 auto, 341 hand); failing: 62 FIXABLE, 0 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 402 | 402 Říčany | 480 | Brno, Nemocnice Bohunice → Říčany | FEWER | hand | 14:32 | 13:07 13:32 14:02 14:32 15:02 | FIXABLE: every 480 5:07 5:32 6:02 6:32 7:02 (6 exact over the day) |
| 402 | 402 Říčany | 480 | Říčany → Nemocnice Bohunice | FEWER | hand | 14:58 | 13:28 14:28 14:58 15:28 | FIXABLE: every 360 1:28 2:28 2:58 3:28 (5 exact over the day) |
| 402 | 402 Veverské Knínice | 480 | Brno, Nemocnice Bohunice → Říčany | FEWER | hand | 16:32 | 16:32 17:02 17:32 | FIXABLE: every 480 0:32 1:02 1:32 (3 exact over the day) |
| 404 | 404 + 510 | 60 | Radostice, kostel → Olympia | FEWER | hand | 14:00 15:00 16:00 17:00 | 14:00 14:30 15:00 15:30 16:00 17:00 | FIXABLE: every 30 :00 (17 exact over the day) |
| 404 | 404 + 510 | 60 | Modřice, Olympia → kostel | FEWER | hand | 14:47 15:47 16:47 | 14:17 14:47 15:17 15:47 16:47 | FIXABLE: every 180 0:17 0:47 1:47 2:17 2:47 (16 exact over the day) |
| 510 | 510 | 60 | Modřice, Olympia → Jeřábkova | FEWER | hand | 13:17 14:17 15:17 16:17 | 13:17 13:47 14:17 14:47 15:17 15:47 16:17 16:47 | FIXABLE: every 30 :17 (26 exact over the day) |
| 510 | 510 | 60 | Ořechov, Jeřábkova → Olympia | FEWER | hand | 13:41 14:41 15:41 16:41 | 13:11 13:41 14:11 14:41 15:11 15:41 16:11 16:41 | FIXABLE: every 30 :11 (22 exact over the day) |
| 406 | 406 | 30 | Brno, Nemocnice Bohunice → náměstí | FEWER | hand | 13:59 14:29 14:59 15:29 15:59 16:29 16:59 17:29 17:59 18:29 | 13:59 14:29 14:44 14:59 15:29 15:59 16:14 16:29 16:44 16:59 17:29 17:59 18:29 | FIXABLE: every 90 0:29 0:59 1:14 1:29 (21 exact over the day) |
| 423 | 423 + 401 | 480 | Brno, Nemocnice Bohunice → Domašov | FEWER | hand | 15:12 16:12 | 15:12 16:12 17:12 18:12 | FIXABLE: every 480 0:12 1:12 2:12 7:12 (5 exact over the day) |
| 423 | 423 Mohelno | 480 | Brno, Nemocnice Bohunice → Domašov | FEWER | hand | 17:12 | 13:42 14:12 14:42 15:12 15:42 16:12 16:42 17:12 17:42 18:12 | FIXABLE: every 30 :12 (18 exact over the day) |
| 423 | 423 Javůrek | 480 | Javůrek → Domašov | FEWER | hand | 17:35 | 17:35 18:35 19:11 | FIXABLE: every 480 1:35 2:35 3:11 (4 exact over the day) |
| 423 | 423 Javůrek | 480 | Domašov → Javůrek | FEWER | hand | 18:06 | 14:06 15:06 16:06 17:06 18:06 19:06 | FIXABLE: every 60 :06 (10 exact over the day) |
| 423 | 423 Tetčice | 480 | Rosice, Kamínky → Mohelno | FEWER | hand | 15:05 | 15:05 16:05 17:05 | FIXABLE: every 480 0:05 1:05 7:05 (5 exact over the day) |
| 423 | 401 + 423 Litostrov | 480 | Domašov → Litostrov | FEWER | hand | 14:14 | 14:14 15:14 15:39 16:39 | FIXABLE: every 240 0:39 2:14 3:14 3:39 (8 exact over the day) |
| 423 | 401 + 423 Litostrov | 480 | Litostrov → Domašov | FEWER | hand | 14:30 | 14:00 14:30 15:00 16:00 17:00 | FIXABLE: every 120 0:00 0:30 1:00 (11 exact over the day) |
| 423 | 401 + 423 Litostrov | 480 | Tetčice, železniční stanice → Kamínky | FEWER | hand | 16:12 | 15:42 16:12 16:42 | FIXABLE: every 480 0:12 0:42 7:42 (6 exact over the day) |
| 423 | 401 + 423 Litostrov | 480 | Rosice, Kamínky → železniční stanice | FEWER | hand | 16:35 | 13:35 14:05 15:05 15:35 16:05 16:35 17:05 | FIXABLE: every 30 :05 (20 exact over the day) |
| 501 | 501 Nebovidy | 60 | Brno, Ústřední hřbitov → dolní konec | FEWER | hand | 13:52 14:52 15:52 16:52 | 13:52 14:17 14:52 15:07 15:52 16:07 16:52 17:07 | FIXABLE: every 240 0:07 0:52 1:07 1:52 2:17 2:52 3:07 3:52 (10 exact over the day) |
| 501 | 501 Nebovidy | 60 | Nebovidy, dolní konec → Ústřední hřbitov | FEWER | hand | 13:04 14:04 15:04 16:04 17:04 | 13:04 14:04 14:44 15:04 15:54 16:04 16:44 17:04 17:24 | FIXABLE: every 120 0:04 0:44 1:04 1:24 (10 exact over the day) |
| 502 | 502 Ostopovice | 60 | Ostopovice, smyčka → Nemocnice Bohunice | EMPTY | hand | 14:56 15:56 16:56(-) 17:56 | 14:56 15:56 16:51 17:56 | FIXABLE: every 180 0:56 1:51 2:56 (4 exact over the day) |
| 421 | 421 | 480 | Zastávka, železniční stanice → točna | FEWER | hand | 14:19 15:49 16:49 19:19 | 13:19 14:19 14:49 15:19 15:49 16:49 17:49 19:19 | FIXABLE: every 480 0:49 1:49 3:19 5:19 6:19 6:49 7:19 7:49 (14 exact over the day) |
| 421 | 421 | 480 | Lukovany, točna → železniční stanice | FEWER | hand | 13:15 15:15 16:15 18:15 | 13:15 14:15 14:45 15:15 16:15 16:45 18:15 19:15 | FIXABLE: every 240 0:15 0:45 1:15 2:15 3:15 (13 exact over the day) |
| 420 | 420 Velká Bíteš | 480 | Zastávka, železniční stanice → Zálesná Zhoř | FEWER | hand | 17:19 | 12:49 15:19 17:19 | FIXABLE: every 480 1:19 4:49 7:19 (3 exact over the day) |
| 430 | 430 | 60 | Ivančice, náměstí → železniční stanice | EMPTY | hand | 13:49(-) 14:49(-) 15:49 16:49 | 13:41 14:41 15:49 16:49 | FIXABLE: every 240 0:49 1:41 2:41 3:49 (7 exact over the day) |
| 411 | 411 | 480 | Svatoslav, obecní úřad → Pod cihelnou | FEWER | hand | 13:13 | 13:13 15:13 15:43 16:43 | FIXABLE: every 480 0:43 5:13 7:13 7:43 (4 exact over the day) |
| 411 | 411 | 480 | Deblín, Pod cihelnou → obecní úřad | FEWER | hand | 13:51 | 13:51 15:01 15:21 16:01 | FIXABLE: every 480 0:01 5:51 7:01 7:21 (4 exact over the day) |
| 411 | 411 Velká Bíteš | 480 | Svatoslav, obecní úřad → Pod cihelnou | FEWER | hand | 15:13 | 12:43 13:13 15:13 | FIXABLE: every 480 4:43 5:13 7:13 (3 exact over the day) |
| 153 | 153 Zastávka | 480 | Tišnov, železniční stanice → železniční stanice | FEWER | hand | 16:06 | 14:06 15:16 16:06 | FIXABLE: every 480 0:06 6:06 7:16 (3 exact over the day) |
| 153 | 153 Zastávka | 480 | Zastávka, železniční stanice → náměstí | FEWER | hand | 18:19 | 14:19 15:19 15:49 16:19 17:19 18:19 | FIXABLE: every 120 0:19 1:19 1:49 (17 exact over the day) |
| 512 | 512 Dolní Kounice | 60 | Modřice, železniční stanice → Masarykovo náměstí | FEWER | hand | 15:00 16:00 17:00 18:00 | 14:30 14:45 15:00 15:30 15:45 16:00 16:30 17:00 17:30 18:00 | FIXABLE: every 180 0:00 0:30 0:45 1:00 1:30 2:00 2:30 2:45 (23 exact over the day) |
| 105 | 105 | 480 | Brno, ÚAN Zvonařka → železniční stanice | FEWER | hand | 13:15 14:05 15:05 16:35 17:35 18:35 | 13:15 14:05 14:35 15:05 15:35 16:35 17:35 18:35 | FIXABLE: every 480 0:35 1:35 2:35 5:15 6:05 6:35 7:05 7:35 (9 exact over the day) |
| 105 | 105 | 480 | Mikulov, železniční stanice → ÚAN Zvonařka | FEWER | hand | 13:40 14:45 15:25 17:10 18:10 20:35 | 13:40 14:15 14:45 15:25 16:10 17:10 18:10 20:35 | FIXABLE: every 480 0:10 1:10 2:10 4:35 5:40 6:15 6:45 7:25 (9 exact over the day) |
| 165 | 165 Velké Němčice | 480 | Vranovice, železniční stanice → autobusové nádraží | FEWER | hand | 12:45 | 12:45 13:45 14:45 | FIXABLE: every 60 :45 (12 exact over the day) |
| 151 | 151 | 480 | Židlochovice, železniční stanice → obchodní středisko | FEWER | hand | 15:31 | 14:56 15:31 16:56 | FIXABLE: every 288 0:32 1:07 2:32 (3 exact over the day) |
| 151 | 151 Měnín | 480 | Brno, Jírova → obchodní středisko | FEWER | hand | 15:15 | 12:15 14:15 15:15 | FIXABLE: every 180 0:15 2:15 (6 exact over the day) |
| 151 | 151 + 610 | 480 | Brno, Jírova → železniční stanice | FEWER | hand | 13:15 | 13:15 14:15 15:15 | FIXABLE: every 60 :15 (7 exact over the day) |
| 151 | 151 + 610 | 480 | Sokolnice, železniční stanice → Dambořice | FEWER | hand | 13:56 | 13:26 13:56 14:26 15:26 15:56 | FIXABLE: every 30 :26 (20 exact over the day) |
| 151 | 151 + 610 | 480 | Dambořice → železniční stanice | FEWER | hand | 14:56 | 13:26 14:26 14:56 15:26 | FIXABLE: every 180 0:26 1:26 2:26 2:56 (18 exact over the day) |
| 304 | 304 Prefa | 480 | Brno, NC Královo Pole → TOS | FEWER | hand | 18:08 | 13:03 13:38 14:08 14:38 15:08 15:38 16:08 16:38 17:08 17:38 18:08 18:58 | FIXABLE: every 30 :08 (10 exact over the day) |
| 304 | 304 Královo Pole | 480 | Kuřim, Podlesí → nádraží | FEWER | hand | 17:36 | 14:33 15:06 15:38 16:06 16:38 17:06 17:36 18:03 | FIXABLE: every 240 0:06 0:38 1:06 1:36 2:03 2:33 3:06 3:38 (9 exact over the day) |
| 312 | 312 Lažánky | 60 | Kuřim, železniční stanice → Lažánky | FEWER | hand | 14:53 15:53 16:53 17:53 | 14:23 14:53 15:23 15:53 16:23 16:53 17:23 17:53 | FIXABLE: every 30 :23 (21 exact over the day) |
| 312 | 312 Lažánky | 60 | Lažánky → železniční stanice | FEWER | hand | 14:36 15:36 16:36 17:36 | 14:03 14:36 15:06 15:36 16:03 16:36 17:06 17:36 | FIXABLE: every 180 0:06 0:36 1:03 1:36 2:06 2:36 (13 exact over the day) |
| 331 | 331 | 480 | Tišnov, železniční stanice → Pejškov | FEWER | hand | 14:57 | 13:57 14:57 15:57 | FIXABLE: every 480 5:57 6:57 7:57 (4 exact over the day) |
| 333 | 333 Lomnice | 480 | Lomnice, náměstí → železniční stanice | FEWER | hand | 14:05 15:05 16:00 17:30 | 13:30 14:05 15:05 16:00 17:00 17:30 | FIXABLE: every 240 0:00 1:00 1:30 2:05 3:05 (8 exact over the day) |
| 335 | 335 | 480 | Tišnov, železniční stanice → Drahonín | FEWER | hand | 15:36 | 13:06 14:36 15:36 16:36 | FIXABLE: every 480 0:36 5:06 6:36 7:36 (5 exact over the day) |
| 335 | 335 | 480 | Drahonín → železniční stanice | FEWER | hand | 16:04 | 13:54 16:04 18:54 | FIXABLE: every 360 0:54 1:54 4:04 (5 exact over the day) |
| 340 | 340 + 333 | 480 | Lomnice, náměstí → železniční stanice | FEWER | hand | 12:19 | 12:19 12:30 13:30 14:05 | FIXABLE: every 480 4:19 4:30 5:30 6:05 (5 exact over the day) |
| 340 | 340 + 333 | 480 | Tišnov, železniční stanice → náměstí | FEWER | hand | 12:37 | 12:07 12:37 13:07 13:37 14:07 14:37 15:07 | FIXABLE: every 480 4:07 4:37 5:07 5:37 6:07 6:37 7:07 (10 exact over the day) |
| 340 | 340 + 333 | 480 | Běleč, Křeptov → náměstí | FEWER | hand | 16:12 | 12:02 15:12 16:12 | FIXABLE: every 480 0:12 4:02 7:12 (3 exact over the day) |
| 340 | 340 + 333 | 480 | Běleč, Křeptov → náměstí | FEWER | hand | 16:50 | 15:12 16:12 16:50 | FIXABLE: every 480 0:12 0:50 7:12 (3 exact over the day) |
| 340 | 340 + 333 | 480 | Lomnice, náměstí → železniční stanice | FEWER | hand | 17:00 | 14:40 15:05 15:30 16:00 16:30 17:00 17:30 18:00 | FIXABLE: every 480 0:00 0:30 1:00 1:30 2:00 6:40 7:05 7:30 (10 exact over the day) |
| 340 | 340 + 333 | 480 | Tišnov, železniční stanice → náměstí | FEWER | hand | 18:07 | 15:37 16:07 17:07 18:07 18:39 | FIXABLE: every 480 0:07 1:07 2:07 2:39 7:37 (7 exact over the day) |
| 340 | 340 + 333 | 480 | Lomnice, náměstí → Křeptov | FEWER | hand | 18:30 | 13:30 15:30 16:30 18:30 | FIXABLE: every 480 0:30 2:30 5:30 7:30 (5 exact over the day) |
| 701 | 701 Hostěnice | 480 | Brno, Úzká → chaty | FEWER | hand | 15:36 | 15:06 15:36 16:06 16:36 | FIXABLE: every 480 0:06 0:36 7:06 7:36 (6 exact over the day) |
| 701 | 701 Hostěnice | 480 | Brno, Úzká → chaty | FEWER | hand | 18:08 | 17:06 17:36 18:08 18:38 | FIXABLE: every 480 1:06 1:36 2:08 2:38 (5 exact over the day) |
| 701 | 701 Hostěnice B | 480 | Hostěnice, chaty → Úzká | FEWER | hand | 15:20 | 15:02 15:20 15:50 | FIXABLE: every 480 7:02 7:20 7:50 (4 exact over the day) |
| 701 | 701 Mokrá | 480 | Mokrá-Horákov, lom → Úzká | FEWER | hand | 14:25 | 13:40 14:13 14:25 14:40 | FIXABLE: every 480 5:40 6:13 6:25 6:40 (6 exact over the day) |
| 701 | 701 Mokrá | 480 | Brno, Úzká → lom | FEWER | hand | 15:21 | 15:06 15:21 15:36 | FIXABLE: every 480 7:06 7:21 7:36 (4 exact over the day) |
| 701 | 701 Mokrá | 480 | Brno, Úzká → lom | FEWER | hand | 16:51 | 16:36 16:51 17:06 17:36 18:08 18:38 | FIXABLE: every 480 0:36 0:51 1:06 1:36 2:08 2:38 (8 exact over the day) |
| 701 | 701 Pozořice | 480 | Pozořice, náměstí → Úzká | FEWER | hand | 14:51 | 13:54 14:51 15:39 | FIXABLE: every 360 1:54 2:51 3:39 (4 exact over the day) |
| 701 | 701 Pozořice | 480 | Brno, Úzká → náměstí | FEWER | hand | 16:06 | 16:06 16:36 17:06 17:36 | FIXABLE: every 480 0:06 0:36 1:06 1:36 (5 exact over the day) |
| 701 | 702 + 701 | 480 | Pozořice, škola → Úzká | FEWER | hand | 13:52 | 13:52 14:49 15:37 | FIXABLE: every 480 5:52 6:49 7:37 (3 exact over the day) |

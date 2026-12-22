# Step 4 audit, ODIS regional sheets

Timed legs: 222; ok 158, EMPTY 51, MORE 0, FEWER 13; failing legs FIXABLE 63, IRREGULAR 1. (-) = window slot without a real departure within 3 min.

## brnensko: 222 timed legs, 158 ok, 51 EMPTY, 0 MORE, 13 FEWER (0 auto, 222 hand); failing: 63 FIXABLE, 1 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 402 | 402 | 60 | Veverské Knínice, horní konec → Nemocnice Bohunice | EMPTY | hand | 14:17 15:17 16:17(-) 17:17(-) | 14:17 15:17 15:47 | FIXABLE: every 240 2:17 3:17 3:47 (3 exact over the day) |
| 402 | 402 Říčany | 60 | Říčany → Nemocnice Bohunice | EMPTY | hand | 14:58 15:58(-) 16:58(-) 17:58(-) 18:58 | 14:58 16:28 17:28 18:58 | FIXABLE: every 240 0:28 1:28 2:58 (5 exact over the day) |
| 404 | 404 + 510 | 60 | Radostice, kostel → Olympia | FEWER | hand | 14:00 15:00 16:00 17:00 | 14:00 14:30 15:00 15:30 16:00 17:00 | FIXABLE: every 30 :00 (17 exact over the day) |
| 404 | 404 + 510 | 60 | Modřice, Olympia → kostel | FEWER | hand | 14:47 15:47 16:47 | 14:17 14:47 15:17 15:47 16:47 | FIXABLE: every 180 0:17 0:47 1:47 2:17 2:47 (16 exact over the day) |
| 510 | 510 | 60 | Modřice, Olympia → kostel | FEWER | hand | 13:17 14:17 15:17 16:17 | 13:17 13:47 14:17 14:47 15:17 15:47 16:17 16:47 | FIXABLE: every 30 :17 (26 exact over the day) |
| 510 | 510 | 60 | Radostice, kostel → Olympia | FEWER | hand | 13:30 14:30 15:30 16:30 | 13:00 13:30 14:00 14:30 15:00 15:30 16:00 16:30 | FIXABLE: every 30 :00 (22 exact over the day) |
| 406 | 406 | 30 | Brno, Nemocnice Bohunice → náměstí | FEWER | hand | 13:59 14:29 14:59 15:29 15:59 16:29 16:59 17:29 17:59 18:29 | 13:59 14:29 14:44 14:59 15:29 15:59 16:14 16:29 16:44 16:59 17:29 17:59 18:29 | FIXABLE: every 90 0:29 0:59 1:14 1:29 (21 exact over the day) |
| 401 | 401 Javůrek | 480 | Brno, Nemocnice Bohunice → Javůrek | FEWER | hand | 14:12 17:12 18:12 | 13:42 14:12 15:12 16:12 17:12 18:12 | FIXABLE: every 360 0:12 1:42 2:12 3:12 4:12 5:12 (9 exact over the day) |
| 401 | 401 Javůrek | 480 | Javůrek → Nemocnice Bohunice | EMPTY | hand | 13:15 16:15 17:41(-) | 13:15 14:15 15:15 16:15 | FIXABLE: every 480 0:15 5:15 6:15 7:15 (4 exact over the day) |
| 423 | 423 + 401 | 480 | Brno, Nemocnice Bohunice → Domašov | FEWER | hand | 15:12 16:12 | 15:12 16:12 17:12 18:12 | FIXABLE: every 480 0:12 1:12 2:12 7:12 (5 exact over the day) |
| 423 | 423 + 401 | 480 | Javůrek → Nemocnice Bohunice | FEWER | hand | 14:15 15:15 | 13:15 14:15 15:15 16:15 | FIXABLE: every 480 0:15 5:15 6:15 7:15 (4 exact over the day) |
| 423 | 423 | 90 | Javůrek → Mohelno | EMPTY | hand | 13:05(-) 14:35 16:05(-) 17:35(-) 19:05(-) | 12:35 13:35 14:35 15:35 16:35 18:35 | FIXABLE: every 480 0:35 2:35 4:35 5:35 6:35 7:35 (10 exact over the day) |
| 423 | 423 | 90 | Mohelno → Javůrek | EMPTY | hand | 12:44(-) 14:14(-) 15:44(-) 17:14(-) 18:44(-) | 14:39 15:39 17:39 | FIXABLE: every 360 2:39 3:39 5:39 (4 exact over the day) |
| 423 | 423 Tetčice | 90 | Javůrek → železniční stanice | EMPTY | hand | 12:11(-) 13:41(-) 15:11 16:41(-) 18:11(-) 19:41(-) | 13:11 15:11 17:36 19:11 | FIXABLE: every 360 1:11 3:11 5:36 (5 exact over the day) |
| 423 | 423 Tetčice | 90 | Tetčice, železniční stanice → Javůrek | EMPTY | hand | 12:44(-) 14:14 15:44(-) 17:14 18:44(-) | 14:12 16:12 17:12 18:12 19:12 | FIXABLE: every 180 1:12 2:12 (5 exact over the day) |
| 501 | 501 Nebovidy | 30 | Brno, Ústřední hřbitov → dolní konec | EMPTY | hand | 13:52 14:22(-) 14:52 15:22(-) 15:52 16:22(-) 16:52 17:22(-) | 13:52 14:17 14:52 15:07 15:52 16:07 16:52 17:07 | FIXABLE: every 60 :07 :52 (10 exact over the day) |
| 501 | 501 Nebovidy | 30 | Nebovidy, dolní konec → Ústřední hřbitov | EMPTY | hand | 14:04 14:34(-) 15:04 15:34(-) 16:04 16:34(-) 17:04 | 14:04 14:44 15:04 15:54 16:04 16:44 17:04 17:24 | FIXABLE: every 120 0:04 0:44 1:04 1:24 (10 exact over the day) |
| 502 | 502 Ostopovice | 60 | Ostopovice, smyčka → Nemocnice Bohunice | EMPTY | hand | 14:56 15:56 16:56(-) 17:56 | 14:56 15:56 16:51 17:56 | FIXABLE: every 180 0:56 1:51 2:56 (4 exact over the day) |
| 420 | 420 Zálesná Zhoř | 90 | Zastávka, železniční stanice → Zálesná Zhoř | EMPTY | hand | 12:49(-) 14:19 15:49(-) 17:19 18:49(-) | 14:19 17:19 19:19 | FIXABLE: every 480 1:19 3:19 6:19 (3 exact over the day) |
| 420 | 420 Zálesná Zhoř | 90 | Zálesná Zhoř → železniční stanice | EMPTY | hand | 12:05(-) 13:35(-) 15:05(-) 16:35(-) 18:05 19:35(-) | 12:01 14:54 18:05 | FIXABLE: every 480 2:05 4:01 6:54 (3 exact over the day) |
| 430 | 430 | 60 | Ivančice, náměstí → železniční stanice | EMPTY | hand | 13:49(-) 14:49(-) 15:49 16:49 | 13:41 14:41 15:49 16:49 | FIXABLE: every 240 0:49 1:41 2:41 3:49 (7 exact over the day) |
| 411 | 411 | 60 | Svatoslav, obecní úřad → Pod cihelnou | EMPTY | hand | 12:43 13:43(-) 14:43(-) 15:43 16:43 17:43(-) 18:43(-) | 12:43 13:13 15:13 15:43 16:43 | FIXABLE: every 480 0:43 4:43 5:13 7:13 7:43 (5 exact over the day) |
| 411 | 411 | 60 | Deblín, Pod cihelnou → obecní úřad | EMPTY | hand | 13:01 14:01(-) 15:01 16:01 17:01(-) 18:01(-) 19:01 | 13:01 13:51 15:01 15:21 16:01 19:01 | FIXABLE: every 360 1:01 1:51 3:01 3:21 4:01 (6 exact over the day) |
| 163 | 163 | 60 | Velká Bíteš, náměstí → železniční stanice | EMPTY | hand | 13:30(-) 14:30(-) 15:30 16:30 17:30(-) 18:30(-) | 14:25 15:30 16:30 18:25 | FIXABLE: every 240 0:30 2:25 3:30 (4 exact over the day) |
| 153 | 153 | 60 | Tišnov, železniční stanice → náměstí | EMPTY | hand | 12:06(-) 13:06(-) 14:06 15:06(-) 16:06 17:06(-) 18:06(-) 19:06(-) | 13:16 14:06 15:16 16:06 | FIXABLE: every 480 0:06 5:16 6:06 7:16 (4 exact over the day) |
| 153 | 153 Říčany | 480 | Ivančice, náměstí → Říčany | EMPTY | hand | 14:30 16:30(-) | 14:30 | FIXABLE: every 480 6:30 (1 exact over the day) |
| 512 | 512 Dolní Kounice | 60 | Modřice, železniční stanice → Masarykovo náměstí | FEWER | hand | 15:00 16:00 17:00 18:00 | 14:30 14:45 15:00 16:00 16:30 17:00 17:30 18:00 | FIXABLE: every 30 :00 (20 exact over the day) |
| 105 | 105 | 60 | Mikulov, železniční stanice → ÚAN Zvonařka | EMPTY | hand | 15:10(-) 16:10 17:10 18:10 | 14:45 15:25 16:10 17:10 18:10 | FIXABLE: every 480 0:10 1:10 2:10 6:45 7:25 (6 exact over the day) |
| 105 | 105 Pohořelice | 480 | Brno, ÚAN Zvonařka → průmyslová zóna jih | EMPTY | hand | 13:05 15:12(-) | 13:05 | FIXABLE: every 480 5:05 (1 exact over the day) |
| 105 | 105 Pohořelice | 480 | Pohořelice, průmyslová zóna jih → ÚAN Zvonařka | EMPTY | hand | 14:37 16:07(-) | 14:37 | FIXABLE: every 480 6:37 (1 exact over the day) |
| 511 | 511 | 480 | Modřice, Bobrava, střed → železniční stanice | EMPTY | hand | 13:18 14:18 16:18 18:18(-) | 13:18 14:18 16:18 | FIXABLE: every 480 0:18 5:18 6:18 (4 exact over the day) |
| 528 | 528 | 30 | Židlochovice, železniční stanice → náměstí | EMPTY | hand | 14:28 14:58(-) 15:28(-) 15:58 16:28 16:58 17:28 | 14:28 15:58 16:28 16:58 17:28 | FIXABLE: every 180 0:58 1:28 1:58 2:28 (5 exact over the day) |
| 528 | 528 | 30 | Blučina, náměstí → železniční stanice | EMPTY | hand | 14:17 14:47 15:17(-) 15:47(-) 16:17 16:47 17:17 | 14:17 14:47 16:17 16:47 17:17 | FIXABLE: every 120 0:17 0:47 1:17 (5 exact over the day) |
| 151 | 151 | 60 | Brno, Jírova → železniční stanice | EMPTY | hand | 12:15 13:15(-) 14:15 15:15 16:15(-) 17:15 18:15 | 12:15 14:15 15:15 17:15 18:15 | FIXABLE: every 180 0:15 2:15 (8 exact over the day) |
| 151 | 151 | 60 | Židlochovice, železniční stanice → Jírova | EMPTY | hand | 12:56(-) 13:56 14:56 15:56(-) 16:56 17:56(-) 18:56(-) | 13:56 14:56 15:31 16:56 | FIXABLE: every 480 0:56 5:56 6:56 7:31 (5 exact over the day) |
| 151 | 151 + 610 | 480 | Sokolnice, železniční stanice → Dambořice | FEWER | hand | 13:56 | 13:26 13:56 14:26 15:26 15:56 | FIXABLE: every 30 :26 (20 exact over the day) |
| 151 | 151 + 610 | 480 | Dambořice → železniční stanice | FEWER | hand | 14:56 | 13:26 14:26 14:56 15:26 | FIXABLE: every 180 0:26 1:26 2:26 2:56 (18 exact over the day) |
| 303 | 303 Hvozdec | 120 | Brno, Zoologická zahrada → náměstí | EMPTY | hand | 13:13(-) 15:13 17:13 | 15:13 17:13 | FIXABLE: every 360 3:13 5:13 (4 exact over the day) |
| 303 | 303 Hvozdec | 120 | Veverská Bítýška, náměstí → Zoologická zahrada | EMPTY | hand | 12:45 14:45(-) 16:45(-) | 12:15 12:45 17:15 | FIXABLE: every 360 0:15 0:45 5:15 (6 exact over the day) |
| 312 | 312 Lažánky | 60 | Braníškov → železniční stanice | EMPTY | hand | 14:29 15:29(-) 16:29 17:29 | 14:28 16:28 17:28 | FIXABLE: every 240 0:28 1:28 2:28 (3 exact over the day) |
| 331 | 331 | 60 | Tišnov, Pejškov → železniční stanice | EMPTY | hand | 13:20(-) 14:20(-) 15:20(-) 16:20(-) 17:20 18:20 | 13:10 15:40 17:20 18:20 | FIXABLE: every 480 1:20 2:20 5:10 7:40 (5 exact over the day) |
| 332 | 332 | 90 | Tišnov, železniční stanice → hostinec | EMPTY | hand | 12:06(-) 13:36 15:06(-) 16:36 18:06 19:36(-) | 13:36 14:36 15:36 16:36 18:06 | FIXABLE: every 360 0:06 2:36 3:36 4:36 (6 exact over the day) |
| 332 | 332 | 90 | Rašov, hostinec → železniční stanice | EMPTY | hand | 12:52(-) 14:22(-) 15:52 17:22(-) 18:52 | 15:55 18:55 | FIXABLE: every 480 2:55 7:55 (2 exact over the day) |
| 333 | 333 Lomnice | 480 | Lomnice, náměstí → železniční stanice | FEWER | hand | 14:05 15:05 16:00 17:30 | 13:30 14:05 15:05 16:00 17:00 17:30 | FIXABLE: every 240 0:00 1:00 1:30 2:05 3:05 (8 exact over the day) |
| 335 | 335 | 60 | Tišnov, železniční stanice → autobusová stanice | EMPTY | hand | 12:36(-) 13:36(-) 14:36 15:36 16:36 17:36 18:36 | 13:06 14:36 15:36 16:36 17:36 18:36 | FIXABLE: every 360 0:36 1:06 2:36 3:36 4:36 5:36 (9 exact over the day) |
| 335 | 335 | 60 | Dolní Rožínka, autobusová stanice → železniční stanice | EMPTY | hand | 12:35 13:35 14:35 15:35(-) 16:35(-) 17:35(-) 18:35 | 12:35 13:35 14:35 16:28 18:35 | FIXABLE: every 240 0:28 1:35 2:35 (5 exact over the day) |
| 336 | 336 | 90 | Tišnov, železniční stanice → Strážek | EMPTY | hand | 13:08 14:38 16:08(-) 17:38(-) 19:08(-) | 13:08 14:38 16:38 18:38 19:38 | FIXABLE: every 480 0:38 2:38 3:38 5:08 6:38 (7 exact over the day) |
| 336 | 336 | 90 | Strážek → železniční stanice | EMPTY | hand | 12:21(-) 13:51(-) 15:21(-) 16:51(-) 18:21(-) 19:51(-) | 12:41 14:41 15:41 19:41 | FIXABLE: every 480 3:41 4:41 6:41 7:41 (4 exact over the day) |
| 336 | 336 Skryje | 120 | Tišnov, železniční stanice → Skryje | EMPTY | hand | 13:38 15:38 17:38 19:38(-) | 13:38 15:38 17:38 | FIXABLE: every 480 1:38 5:38 7:38 (3 exact over the day) |
| 336 | 336 Skryje | 120 | Skryje → železniční stanice | EMPTY | hand | 12:04(-) 14:04 16:04(-) 18:04(-) | 14:02 16:37 | FIXABLE: every 480 0:37 6:02 (2 exact over the day) |
| 340 | 340 + 333 | 120 | Běleč, Křeptov → náměstí | EMPTY | hand | 12:42(-) 14:42(-) 16:42(-) 18:42(-) | 12:02 16:12 16:50 18:50 | FIXABLE: every 288 1:48 2:26 4:26 (4 exact over the day) |
| 340 | 340 + 333 | 120 | Lomnice, náměstí → železniční stanice | EMPTY | hand | 13:00(-) 15:00(-) 17:00 19:00 | 12:19 13:30 14:05 15:05 16:00 17:00 17:30 19:00 | FIXABLE: every 480 0:00 1:00 1:30 3:00 4:19 5:30 6:05 7:05 (10 exact over the day) |
| 340 | 340 + 333 | 120 | Tišnov, železniční stanice → náměstí | EMPTY | hand | 13:59(-) 15:59(-) 17:59(-) 19:59(-) | 12:07 12:37 13:37 14:37 15:37 17:07 18:07 19:39 | FIXABLE: every 480 1:07 2:07 3:39 4:07 4:37 5:37 6:37 7:37 (11 exact over the day) |
| 340 | 340 + 333 | 120 | Lomnice, náměstí → Křeptov | EMPTY | hand | 12:22(-) 14:22(-) 16:22(-) 18:22(-) | 15:30 16:30 18:30 | FIXABLE: every 480 0:30 2:30 7:30 (3 exact over the day) |
| 350 | 350 | 90 | Řikonín, železniční stanice → Milešín | EMPTY | hand | 13:05 14:35(-) 16:05(-) 17:35(-) 19:05(-) | 13:05 14:55 15:45 17:45 | FIXABLE: every 480 1:45 5:05 6:55 7:45 (4 exact over the day) |
| 350 | 350 | 90 | Milešín → železniční stanice | EMPTY | hand | 12:20(-) 13:50 15:20(-) 16:50(-) 18:20(-) 19:50(-) | 12:31 13:48 16:38 | FIXABLE: every 480 0:38 4:31 5:48 (3 exact over the day) |
| 701 | 701 Mokrá | 60 | Brno, Úzká → lom | EMPTY | hand | 14:51 15:51 16:51 17:51(-) | 14:51 15:21 15:51 16:21 16:51 | FIXABLE: every 480 0:21 0:51 6:51 7:21 7:51 (5 exact over the day) |
| 701 | 701 Mokrá | 60 | Mokrá-Horákov, lom → Úzká | EMPTY | hand | 15:10(-) 16:10 17:10 18:10 | 14:58 15:43 16:10 16:28 17:10 18:10 | FIXABLE: every 480 0:10 0:28 1:10 2:10 6:58 7:43 (7 exact over the day) |
| 701 | 701 Hostěnice | 60 | Brno, Úzká → chaty | EMPTY | hand | 12:36 13:36(-) 14:36 15:36 16:36(-) | 12:36 13:21 14:36 15:36 | FIXABLE: every 180 0:36 1:21 2:36 (6 exact over the day) |
| 701 | 701 Hostěnice | 60 | Hostěnice, chaty → Úzká | EMPTY | hand | 12:32(-) 13:32 14:32 15:32(-) 16:32 | 13:32 14:32 15:20 16:35 | FIXABLE: every 480 0:35 5:32 6:32 7:20 (5 exact over the day) |
| 701 | 701 Pozořice | 60 | Brno, Úzká → škola | EMPTY | hand | 14:06(-) 15:06(-) 16:06 17:06 18:06(-) | 13:56 16:06 16:36 17:06 17:36 18:38 | FIXABLE: every 480 0:06 0:36 1:06 1:36 2:38 5:56 (7 exact over the day) |
| 701 | 701 Pozořice | 60 | Pozořice, škola → Úzká | EMPTY | hand | 14:03(-) 15:03(-) 16:03(-) 17:03(-) 18:03(-) | 13:52 14:49 15:37 17:19 | FIXABLE: every 360 1:52 2:49 3:37 5:19 (6 exact over the day) |
| 701 | 702 + 701 | 480 | Pozořice, škola → Úzká | FEWER | hand | 13:52 | 13:52 14:49 15:37 | FIXABLE: every 480 5:52 6:49 7:37 (3 exact over the day) |
| 721330 | 330 Ivančice | 480 | Ivančice, náměstí → ÚAN Florenc | EMPTY | hand | 12:55(-) |  | IRREGULAR |

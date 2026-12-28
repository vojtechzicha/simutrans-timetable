# Step 4 audit, ODIS regional sheets

Timed legs: 126; ok 74, EMPTY 49, MORE 0, FEWER 3; failing legs FIXABLE 51, IRREGULAR 1. (-) = window slot without a real departure within 3 min.

## liberecko: 126 timed legs, 74 ok, 49 EMPTY, 0 MORE, 3 FEWER (0 auto, 126 hand); failing: 51 FIXABLE, 1 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 070 | 070 | 30 | Chrastava, autobusové nádraží → autobusové nádraží | EMPTY | hand | 14:25 14:55 15:25(-) 15:55 | 14:25 14:55 15:55 | FIXABLE: every 120 0:25 0:55 1:55 (17 exact over the day) |
| 071 | 071 | 60 | Liberec, autobusové nádraží → železniční stanice | EMPTY | hand | 16:10(-) 17:10(-) | 16:18 | FIXABLE: every 180 1:18 (3 exact over the day) |
| 071 | 071 | 60 | Chrastava, železniční stanice → autobusové nádraží | EMPTY | hand | 15:58(-) 16:58(-) | 15:50 16:50 | FIXABLE: every 60 :50 (9 exact over the day) |
| 073 | 073 | 160 | Hrádek nad Nisou, autobusové nádraží → železniční stanice | EMPTY | hand | 12:15(-) 14:55(-) 17:35(-) | 15:10 | FIXABLE: every 480 7:10 (1 exact over the day) |
| 073 | 073 | 160 | Chrastava, železniční stanice → autobusové nádraží | EMPTY | hand | 12:52(-) 15:32(-) 18:12(-) | 15:52 | FIXABLE: every 480 7:52 (1 exact over the day) |
| 073 | 073 | 160 | Hrádek nad Nisou, autobusové nádraží → železniční stanice | EMPTY | hand | 13:35(-) 16:15(-) 18:55(-) | 13:15 14:05 16:20 18:25 | FIXABLE: every 480 0:20 2:25 5:15 6:05 (4 exact over the day) |
| 073 | 073 | 160 | Chrastava, železniční stanice → autobusové nádraží | EMPTY | hand | 14:12(-) 16:52(-) 19:32(-) | 13:52 19:25 | FIXABLE: every 480 3:25 5:52 (2 exact over the day) |
| 074 | 074 | 120 | Liberec, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:20(-) 14:20 16:20(-) 18:20(-) | 12:50 14:20 14:45 15:20 16:05 17:05 18:05 18:55 | FIXABLE: every 480 0:05 1:05 2:05 2:55 4:50 6:20 6:45 7:20 (8 exact over the day) |
| 074 | 074 | 120 | Hrádek nad Nisou, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:17(-) 15:17(-) 17:17(-) 19:17(-) | 15:32 17:32 | FIXABLE: every 480 1:32 7:32 (2 exact over the day) |
| 075 | 075 + 074 | 480 | Hrádek nad Nisou, autobusové nádraží → autobusové nádraží | FEWER | hand | 13:05 | 13:05 15:32 17:32 | FIXABLE: every 480 1:32 5:05 7:32 (3 exact over the day) |
| 076 | 076 | 60 | Jablonné v Podještědí, železniční stanice → autobusové nádraží | EMPTY | hand | 15:58(-) 16:58 | 16:58 | FIXABLE: every 120 0:58 (6 exact over the day) |
| 080 | 080 | 90 | Liberec, autobusové nádraží → náměstí | EMPTY | hand | 12:45(-) 14:15(-) 15:45 17:15(-) 18:45(-) | 14:45 15:45 17:45 | FIXABLE: every 480 1:45 6:45 7:45 (3 exact over the day) |
| 080 | 080 | 90 | Český Dub, náměstí → autobusové nádraží | EMPTY | hand | 12:00(-) 13:30(-) 15:00(-) 16:30(-) 18:00(-) 19:30(-) | 14:42 16:15 19:45 | FIXABLE: every 480 0:15 3:45 6:42 (3 exact over the day) |
| 080 | 080 Rozstání | 480 | Liberec, autobusové nádraží → náměstí | EMPTY | hand | 13:45 14:45(-) 16:45 | 13:45 16:45 | FIXABLE: every 480 0:45 5:45 (2 exact over the day) |
| 086 | 086 | 120 | Liberec, autobusové nádraží → kostel | EMPTY | hand | 12:28(-) 14:28 16:28 18:28 | 12:00 14:28 16:28 18:28 | FIXABLE: every 480 0:28 2:28 4:00 6:28 (4 exact over the day) |
| 086 | 086 | 120 | Zdislava, kostel → autobusové nádraží | EMPTY | hand | 13:38(-) 15:38(-) 17:38(-) 19:38(-) | 13:45 15:55 17:20 | FIXABLE: every 480 1:20 5:45 7:55 (3 exact over the day) |
| 271 | 271 | 60 | Ralsko, Náhlov → náměstí | EMPTY | hand | 16:08 17:08(-) | 16:08 | FIXABLE: every 180 1:08 (2 exact over the day) |
| 272 | 272 | 120 | Jablonné v Podještědí, Petrovice → autobusová stanice | EMPTY | hand | 13:00 15:00 17:00 19:00(-) | 12:58 14:58 16:58 | FIXABLE: every 480 0:58 4:58 6:58 (3 exact over the day) |
| 272 | 272 Petrovice | 120 | Jablonné v Podještědí, železniční stanice → Petrovice | EMPTY | hand | 13:45 15:45 17:45(-) 19:45(-) | 13:45 14:45 15:45 16:45 18:45 | FIXABLE: every 480 0:45 2:45 5:45 6:45 7:45 (7 exact over the day) |
| 272 | 272 Petrovice | 120 | Jablonné v Podještědí, Petrovice → železniční stanice | EMPTY | hand | 12:00(-) 14:00 16:00 18:00(-) | 14:00 15:00 16:00 17:00 18:55 | FIXABLE: every 360 0:55 2:00 3:00 4:00 5:00 (7 exact over the day) |
| 273 | 273 | 120 | Stráž pod Ralskem, autobusová stanice → restaurace | EMPTY | hand | 13:35 15:35 17:35(-) 19:35(-) | 13:35 15:35 | FIXABLE: every 480 5:35 7:35 (2 exact over the day) |
| 273 | 273 | 120 | Jablonné v Podještědí, Heřmanice, restaurace → železniční stanice | EMPTY | hand | 12:25 14:25 16:25 18:25(-) | 12:25 14:25 16:25 | FIXABLE: every 480 0:25 4:25 6:25 (3 exact over the day) |
| 273 | 273 | 120 | Jablonné v Podještědí, železniční stanice → autobusová stanice | EMPTY | hand | 13:50 15:50 17:50(-) 19:50(-) | 13:50 15:50 | FIXABLE: every 480 5:50 7:50 (2 exact over the day) |
| 273 | 273 Heřmanice | 120 | Jablonné v Podještědí, škola → restaurace | EMPTY | hand | 13:10 15:10 17:10(-) 19:10(-) | 12:10 13:10 14:10 15:10 16:10 | FIXABLE: every 480 0:10 4:10 5:10 6:10 7:10 (5 exact over the day) |
| 273 | 273 Heřmanice | 120 | Jablonné v Podještědí, Heřmanice, restaurace → škola | EMPTY | hand | 13:25 15:25 17:25(-) 19:25(-) | 13:25 15:25 17:50 | FIXABLE: every 480 1:50 5:25 7:25 (4 exact over the day) |
| 081 | 081 Bílá | 90 | Liberec, autobusové nádraží → náměstí | EMPTY | hand | 13:15(-) 14:45(-) 16:15(-) 17:45(-) 19:15(-) | 13:00 13:50 14:50 17:20 18:30 | FIXABLE: every 480 1:20 2:30 5:00 5:50 6:50 (6 exact over the day) |
| 081 | 081 Bílá | 90 | Český Dub, náměstí → autobusové nádraží | EMPTY | hand | 12:30 14:00(-) 15:30 17:00(-) 18:30(-) | 12:30 15:30 16:40 17:35 | FIXABLE: every 360 0:30 3:30 4:40 5:35 (5 exact over the day) |
| 081 | 081 Vlčetín | 90 | Liberec, autobusové nádraží → náměstí | EMPTY | hand | 12:45(-) 14:15(-) 15:45(-) 17:15(-) 18:45(-) | 14:30 15:50 18:30 | FIXABLE: every 480 2:30 6:30 7:50 (4 exact over the day) |
| 081 | 081 Vlčetín | 90 | Český Dub, náměstí → autobusové nádraží | EMPTY | hand | 12:05(-) 13:35(-) 15:05(-) 16:35 18:05(-) 19:35(-) | 12:45 14:45 15:32 16:32 19:10 | FIXABLE: every 480 0:32 3:10 4:45 6:45 7:32 (5 exact over the day) |
| 340 | 340 | 60 | Turnov, Na Lukách → autobusové nádraží | EMPTY | hand | 15:30(-) 16:30 | 16:30 | FIXABLE: every 120 0:30 (5 exact over the day) |
| 362 | 362 | 120 | Turnov, Na Lukách → náměstí | EMPTY | hand | 12:35 14:35 16:35(-) 18:35(-) | 12:35 14:35 17:35 | FIXABLE: every 180 2:35 (4 exact over the day) |
| 366 | 362 + 366 | 240 | Turnov, Na Lukách → Nechálov | EMPTY | hand | 13:35(-) 17:35 | 17:35 18:35 | FIXABLE: every 480 1:35 2:35 (2 exact over the day) |
| 366 | 362 + 366 | 240 | Turnov, Na Lukách → Nechálov | EMPTY | hand | 15:35 19:35(-) | 12:35 13:35 14:35 15:35 16:35 | FIXABLE: every 480 0:35 4:35 5:35 6:35 7:35 (6 exact over the day) |
| 100 | 100 | 120 | Liberec, autobusové nádraží → Černý Most | EMPTY | hand | 13:30 15:30 17:30 19:30(-) | 13:30 15:30 17:30 | FIXABLE: every 480 1:30 5:30 7:30 (5 exact over the day) |
| 100 | 100 | 120 | Praha, Černý Most → autobusové nádraží | FEWER | hand | 13:15 15:15 17:15 19:15 | 13:15 15:15 17:15 17:45 18:45 19:15 | FIXABLE: every 360 0:45 1:15 3:15 5:15 5:45 (8 exact over the day) |
| 640 | 640 Dětřichov | 480 | Dětřichov → autobusové nádraží | FEWER | hand | 16:06 | 14:46 15:46 16:06 | FIXABLE: every 480 0:06 6:46 7:46 (3 exact over the day) |
| 640 | 640 Dětřichov | 480 | Frýdlant, autobusové nádraží → autobusové nádraží | EMPTY | hand | 16:25(-) |  | IRREGULAR |
| 650 | 650 | 120 | Frýdlant, autobusové nádraží → u Krakonoše | EMPTY | hand | 13:13 15:13 17:13 19:13(-) | 13:13 14:25 15:13 17:13 | FIXABLE: every 480 1:13 5:13 6:25 7:13 (5 exact over the day) |
| 650 | 650 | 120 | Bílý Potok, u Krakonoše → autobusové nádraží | EMPTY | hand | 12:06(-) 14:06 16:06 18:06 | 14:06 15:06 16:03 18:06 | FIXABLE: every 360 0:06 2:06 3:06 4:03 (6 exact over the day) |
| 650 | 650 + 651 | 120 | Hejnice, autobusová stanice → u Krakonoše | EMPTY | hand | 12:43 14:43(-) 16:43(-) 18:43(-) | 12:43 16:38 | FIXABLE: every 480 0:38 4:43 (2 exact over the day) |
| 650 | 650 + 651 | 120 | Bílý Potok, u Krakonoše → autobusová stanice | EMPTY | hand | 13:03 15:03(-) 17:03(-) 19:03(-) | 12:30 13:03 17:23 | FIXABLE: every 480 1:23 4:30 5:03 (4 exact over the day) |
| 650 | 650 + 651 | 120 | Hejnice, autobusová stanice → náměstí | EMPTY | hand | 13:38 15:38(-) 17:38(-) 19:38(-) | 13:38 | FIXABLE: every 480 5:38 (1 exact over the day) |
| 651 | 651 | 120 | Nové Město pod Smrkem, náměstí → autobusové nádraží | EMPTY | hand | 13:00 15:00(-) 17:00 19:00 | 13:00 14:23 15:23 16:23 17:00 19:00 | FIXABLE: every 360 1:00 2:23 3:23 4:23 5:00 (7 exact over the day) |
| 652 | 652 + 651 | 120 | Frýdlant, autobusové nádraží → náměstí | EMPTY | hand | 13:45 15:45 17:45(-) 19:45(-) | 13:45 15:44 16:44 | FIXABLE: every 480 0:44 5:45 7:44 (3 exact over the day) |
| 652 | 652 + 651 | 120 | Nové Město pod Smrkem, náměstí → autobusové nádraží | EMPTY | hand | 12:23(-) 14:23 16:23 18:23(-) | 13:00 14:23 15:23 16:23 17:00 19:00 | FIXABLE: every 360 1:00 2:23 3:23 4:23 5:00 (7 exact over the day) |
| 660 | 660 | 60 | Habartice, škola → železniční stanice | EMPTY | hand | 14:04(-) 15:04 | 14:09 15:04 | FIXABLE: every 480 6:09 7:04 (2 exact over the day) |
| 661 | 661 | 120 | Frýdlant, autobusové nádraží → statek | EMPTY | hand | 13:38 15:38 17:38(-) 19:38(-) | 13:38 15:41 17:45 | FIXABLE: every 480 1:45 5:38 7:41 (3 exact over the day) |
| 661 | 661 | 120 | Bulovka, Dolní Oldřiš, statek → autobusové nádraží | EMPTY | hand | 12:12(-) 14:12 16:12(-) 18:12(-) | 14:12 16:16 18:16 | FIXABLE: every 480 0:16 2:16 6:12 (3 exact over the day) |
| 662 | 662 | 90 | Frýdlant, nemocnice → Andělka | EMPTY | hand | 13:08 14:38(-) 16:08(-) 17:38(-) 19:08(-) | 13:08 14:02 14:52 | FIXABLE: every 480 5:08 6:02 6:52 (3 exact over the day) |
| 662 | 662 | 90 | Višňová, Andělka → nemocnice | EMPTY | hand | 12:18(-) 13:48 15:18(-) 16:48(-) 18:18(-) 19:48(-) | 13:48 14:48 16:10 | FIXABLE: every 480 0:10 5:48 6:48 (3 exact over the day) |
| 670 | 670 | 60 | Frýdlant, železniční stanice → obecní úřad | EMPTY | hand | 16:10 17:10(-) | 16:10 17:15 | FIXABLE: every 180 1:10 2:15 (3 exact over the day) |
| 670 | 670 | 60 | Jindřichovice pod Smrkem, obecní úřad → železniční stanice | EMPTY | hand | 16:08(-) 17:08 | 16:14 17:08 | FIXABLE: every 180 1:14 2:08 (5 exact over the day) |

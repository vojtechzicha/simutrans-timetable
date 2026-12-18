# Step 4 audit, ODIS regional sheets

Timed legs: 244; ok 211, EMPTY 1, MORE 0, FEWER 32; failing legs FIXABLE 33, IRREGULAR 0. (-) = window slot without a real departure within 3 min.

## znojemsko: 244 timed legs, 211 ok, 1 EMPTY, 0 MORE, 32 FEWER (0 auto, 244 hand); failing: 33 FIXABLE, 0 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 815 | 815 Pavlice | 480 | Znojmo, nádraží → na kopci | FEWER | hand | 14:40 | 14:40 15:10 16:10 | FIXABLE: every 120 0:10 0:40 1:10 (10 exact over the day) |
| 815 | 815 Pavlice | 480 | Pavlice, na kopci → nádraží | FEWER | hand | 15:51 | 15:21 15:51 16:21 | FIXABLE: every 120 0:21 1:21 1:51 (9 exact over the day) |
| 158 | 158 + 443 | 480 | Tavíkovice, hostinec → železniční stanice | FEWER | hand | 14:14 | 13:14 14:14 15:24 | FIXABLE: every 180 0:24 2:14 (6 exact over the day) |
| 158 | 158 + 443 | 480 | Moravský Krumlov, železniční stanice → hostinec | FEWER | hand | 15:42 | 13:42 14:42 15:42 | FIXABLE: every 240 1:42 2:42 3:42 (8 exact over the day) |
| 820 | 820 Jaroslavice | 480 | Znojmo, nádraží → Jaroslavice | FEWER | hand | 13:30 | 13:30 14:00 14:30 | FIXABLE: every 90 0:00 0:30 (4 exact over the day) |
| 821 | 821 | 480 | Znojmo, nádraží → Velký Karlov | FEWER | hand | 16:10 | 15:10 16:10 17:10 | FIXABLE: every 480 0:10 1:10 7:10 (4 exact over the day) |
| 821 | 821 + 820 Velký Karlov | 480 | Hevlín, škola → škola | FEWER | hand | 13:54 | 13:54 14:59 15:59 16:59 | FIXABLE: every 360 1:54 2:59 3:59 4:59 (5 exact over the day) |
| 821 | 821 + 820 Hevlín | 480 | Znojmo, nádraží → škola | FEWER | hand | 14:44 | 14:07 14:44 15:10 | FIXABLE: every 360 2:07 2:44 3:10 (4 exact over the day) |
| 812 | 812 | 480 | Tavíkovice, hostinec → nádraží | FEWER | hand | 11:45 14:50 | 11:45 13:00 14:50 15:47 | FIXABLE: every 480 3:45 5:00 6:50 7:47 (4 exact over the day) |
| 812 | 812 + 443 | 480 | Moravský Krumlov, železniční stanice → hostinec | FEWER | hand | 13:42 | 11:42 12:42 13:42 14:42 15:42 | FIXABLE: every 60 :42 (9 exact over the day) |
| 812 | 812 + 443 Horní Kounice | 480 | Tavíkovice, hostinec → Horní Kounice | FEWER | hand | 16:24 | 15:24 16:24 17:24 18:24 19:16 | FIXABLE: every 360 0:24 1:16 3:24 4:24 5:24 (8 exact over the day) |
| 812 | 812 + 443 Horní Kounice | 480 | Horní Kounice → hostinec | EMPTY | hand | 19:53(-) | 15:20 16:18 18:18 20:18 | FIXABLE: every 240 0:18 2:18 3:20 (8 exact over the day) |
| 432 | 432 + 810 | 480 | Ivančice, náměstí → náměstí | FEWER | hand | 16:38 | 12:38 13:38 14:38 15:38 16:38 17:38 | FIXABLE: every 60 :38 (8 exact over the day) |
| 816 | 816 Vranov | 480 | Vranov nad Dyjí, Zámecký hotel → nádraží | FEWER | hand | 15:15 | 13:15 14:12 15:15 | FIXABLE: every 60 :15 (9 exact over the day) |
| 816 | 816 + 830 Šumná + 831 | 480 | Znojmo, nádraží → penzion | FEWER | hand | 13:55 | 13:32 13:55 14:02 14:32 14:55 15:02 16:02 17:02 18:02 | FIXABLE: every 240 0:02 1:02 1:32 1:55 2:02 2:32 3:02 (14 exact over the day) |
| 816 | 816 + 830 Šumná + 831 | 480 | Šumná, obecní úřad → penzion | FEWER | hand | 14:51 | 13:51 14:21 14:51 15:21 16:21 18:21 | FIXABLE: every 240 0:21 1:51 2:21 2:51 3:21 (8 exact over the day) |
| 816 | 816 + 830 Šumná + 831 | 480 | Vranov nad Dyjí, Zámecký hotel → u parku | FEWER | hand | 17:35 | 14:05 15:35 17:35 | FIXABLE: every 360 2:05 3:35 5:35 (4 exact over the day) |
| 816 | 816 + 830 Štítary | 480 | Štítary, obecní úřad → penzion | FEWER | hand | 15:13 | 13:43 14:13 15:13 16:13 | FIXABLE: every 240 0:13 1:43 2:13 3:13 (7 exact over the day) |
| 816 | 816 + 830 Štítary | 480 | Lesná, penzion → obecní úřad | FEWER | hand | 16:25 | 14:25 14:55 15:25 16:25 17:25 | FIXABLE: every 120 0:25 0:55 1:25 (10 exact over the day) |
| 830 | 830 + 816 | 480 | Lesná, penzion → obecní úřad | FEWER | hand | 13:25 | 13:25 14:25 14:55 15:25 16:25 17:25 | FIXABLE: every 240 0:25 1:25 2:25 2:55 3:25 (10 exact over the day) |
| 830 | 830 + 816 | 480 | Štítary, obecní úřad → penzion | FEWER | hand | 13:43 | 13:13 13:43 14:13 15:13 16:13 18:13 | FIXABLE: every 360 0:13 1:13 1:43 2:13 3:13 4:13 (8 exact over the day) |
| 830 | 830 + 816 | 480 | Znojmo, nádraží → penzion | FEWER | hand | 14:55 | 13:02 13:32 13:55 14:02 14:32 14:55 15:02 16:02 17:02 18:02 | FIXABLE: every 240 0:02 1:02 1:32 1:55 2:02 2:32 3:02 (14 exact over the day) |
| 830 | 830 + 816 | 480 | Bítov, náměstí → penzion | FEWER | hand | 17:53 | 13:42 15:53 17:53 | FIXABLE: every 360 1:42 3:53 5:53 (5 exact over the day) |
| 831 | 831 + 816 | 480 | Znojmo, nádraží → Zámecký hotel | FEWER | hand | 18:02 | 14:02 14:32 15:02 16:02 17:02 18:02 | FIXABLE: every 120 0:02 0:32 1:02 (12 exact over the day) |
| 443 | 443 | 480 | Moravský Krumlov, železniční stanice → hostinec | FEWER | hand | 11:42 12:42 14:42 | 11:42 12:42 13:42 14:42 15:42 17:42 | FIXABLE: every 360 0:42 1:42 2:42 3:42 5:42 (9 exact over the day) |
| 443 | 443 | 480 | Tavíkovice, hostinec → železniční stanice | FEWER | hand | 13:14 17:24 18:24 | 12:24 13:14 14:14 15:24 17:24 18:24 | FIXABLE: every 360 0:24 1:14 2:14 3:24 5:24 (8 exact over the day) |
| 440 | MHD Moravský Krumlov | 480 | Moravský Krumlov, železniční stanice → restaurace | FEWER | hand | 11:42 | 11:42 15:12 16:12 16:42 17:12 17:42 18:12 | FIXABLE: every 480 0:12 0:42 1:12 1:42 2:12 3:42 7:12 (10 exact over the day) |
| 164 | 164 + 446 | 480 | Pohořelice, náměstí → škola | FEWER | hand | 13:39 | 13:39 14:09 14:39 15:39 16:10 16:39 17:39 18:44 20:05 | FIXABLE: every 480 0:10 0:39 1:39 2:44 4:05 5:39 6:09 6:39 (9 exact over the day) |
| 164 | 164 + 446 | 480 | Jezeřany-Maršovice, točna → obecní úřad | FEWER | hand | 14:03 | 14:03 15:05 15:45 17:05 | FIXABLE: every 480 1:05 6:03 7:05 7:45 (4 exact over the day) |
| 164 | 164 + 446 | 480 | Pohořelice, náměstí → obecní úřad | FEWER | hand | 18:44 | 14:09 14:39 15:39 16:10 16:39 17:39 18:44 20:05 | FIXABLE: every 480 0:10 0:39 1:39 2:44 4:05 6:09 6:39 7:39 (9 exact over the day) |
| 164 | 164 + 446 | 480 | Loděnice, obecní úřad → náměstí | FEWER | hand | 20:24 | 13:34 14:10 15:16 16:16 17:16 18:14 19:38 20:24 | FIXABLE: every 480 0:16 1:16 2:14 3:38 4:24 5:34 6:10 7:16 (8 exact over the day) |
| 835804 | MHD Znojmo 804 Nesachleby 12:54 + točna 13:16 | 480 | Znojmo, Přímětice, hřbitov → točna | FEWER | hand | 17:01 | 17:01 17:36 17:51 18:21 18:37 | FIXABLE: every 480 1:01 1:36 1:51 2:21 2:37 (5 exact over the day) |
| 835804 | MHD Znojmo 804 hřbitov 13:11 + 807 | 480 | Znojmo, Oblekovice, točna → hřbitov | FEWER | hand | 18:16 | 18:16 18:36 18:56 | FIXABLE: every 480 2:16 2:36 2:56 (4 exact over the day) |

# Step 4 audit, ODIS regional sheets

Timed legs: 90; ok 31, EMPTY 58, MORE 0, FEWER 1; failing legs FIXABLE 47, IRREGULAR 12. (-) = window slot without a real departure within 3 min.

## sokolovsko: 90 timed legs, 31 ok, 58 EMPTY, 0 MORE, 1 FEWER (0 auto, 90 hand); failing: 47 FIXABLE, 12 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 201 | 201 | 120 | Kraslice, autobusová stanice → autobusová stanice | EMPTY | hand | 16:13(-) |  | IRREGULAR |
| 201 | 201 | 120 | Rotava, autobusová stanice → autobusová stanice | EMPTY | hand | 17:22(-) |  | IRREGULAR |
| 206 | 206 | 180 | Kraslice, autobusová stanice → Terminál | EMPTY | hand | 17:23(-) |  | IRREGULAR |
| 206 | 206 Háj | 180 | Sokolov, Terminál → autobusová stanice | EMPTY | hand | 17:00(-) | 16:55 | FIXABLE: every 480 0:55 (1 exact over the day) |
| 302 | 302 | 480 | Nejdek, METALIS → autobusová stanice | EMPTY | hand | 12:10 14:15 15:02(-) | 12:10 14:15 | FIXABLE: every 480 4:10 6:15 (2 exact over the day) |
| 302 | 302 | 480 | Kraslice, autobusová stanice → METALIS | EMPTY | hand | 12:58 13:50(-) 16:50(-) | 12:58 | FIXABLE: every 480 4:58 (1 exact over the day) |
| 207 | 207 | 60 | Sokolov, Terminál → autobusová stanice | FEWER | hand | 14:45 15:45 | 14:00 14:15 14:45 15:15 15:45 | FIXABLE: every 60 :00 :15 :45 (7 exact over the day) |
| 207 | 207 | 60 | Kynšperk nad Ohří, autobusová stanice → Terminál | EMPTY | hand | 14:45(-) 15:45(-) | 14:35 14:50 15:23 15:50 | FIXABLE: every 90 0:23 0:50 1:05 1:20 (7 exact over the day) |
| 207 | 207 Kolová + 208 Chotíkov | 480 | Kynšperk nad Ohří, autobusová stanice → Kolová | EMPTY | hand | 13:15(-) 15:30 | 15:30 | FIXABLE: every 480 7:30 (1 exact over the day) |
| 207 | 207 Kolová + 208 Chotíkov | 480 | Kynšperk nad Ohří, Kolová → autobusová stanice | EMPTY | hand | 13:24(-) 15:40 | 15:40 | FIXABLE: every 480 7:40 (1 exact over the day) |
| 207 | 207 Kolová + 208 Chotíkov | 480 | Kynšperk nad Ohří, autobusová stanice → Chotíkov | EMPTY | hand | 13:40(-) 16:00(-) |  | IRREGULAR |
| 207 | 207 Kolová + 208 Chotíkov | 480 | Kynšperk nad Ohří, Chotíkov → autobusová stanice | EMPTY | hand | 13:52(-) 16:12(-) |  | IRREGULAR |
| 208 | 208 | 90 | Sokolov, Terminál → autobusová stanice | EMPTY | hand | 16:55(-) |  | IRREGULAR |
| 208 | 208 | 90 | Kynšperk nad Ohří, autobusová stanice → Terminál | EMPTY | hand | 16:09(-) | 16:20 | FIXABLE: every 90 1:20 (2 exact over the day) |
| 210 | 210 | 90 | Sokolov, Terminál → autobusová stanice | EMPTY | hand | 14:40(-) | 13:40 14:50 | FIXABLE: every 160 0:20 1:30 (3 exact over the day) |
| 210 | 210 | 90 | Habartov, autobusová stanice → Terminál | EMPTY | hand | 14:05 15:35(-) | 14:05 14:50 | FIXABLE: every 480 6:05 6:50 (3 exact over the day) |
| 209 | 209 | 40 | Sokolov, Terminál → Lítov | EMPTY | hand | 13:35(-) 14:15(-) 14:55(-) | 13:20 13:40 14:05 14:30 15:00 | FIXABLE: every 80 0:20 0:45 1:10 (8 exact over the day) |
| 209 | 209 | 40 | Habartov, Lítov → Terminál | EMPTY | hand | 13:40(-) 14:20(-) 15:00(-) | 14:30 | FIXABLE: every 90 1:00 (3 exact over the day) |
| 209 | 209 Kynšperk | 480 | Libavské Údolí → autobusová stanice | EMPTY | hand | 14:40 16:30(-) | 14:40 | FIXABLE: every 480 6:40 (1 exact over the day) |
| 211 | 211 | 90 | Oloví, Studenec → Terminál | EMPTY | hand | 14:15(-) 15:45 | 15:45 | FIXABLE: every 480 7:45 (1 exact over the day) |
| 211 | 211 Habartov | 480 | Krajková, Květná → autobusová stanice | EMPTY | hand | 14:05(-) |  | IRREGULAR |
| 211 | 211 Habartov | 480 | Habartov, autobusová stanice → sklárna | EMPTY | hand | 14:27(-) | 14:15 | FIXABLE: every 480 6:15 (1 exact over the day) |
| 211 | 211 Habartov | 480 | Krajková, sklárna → Terminál | EMPTY | hand | 14:45(-) | 14:35 | FIXABLE: every 480 6:35 (1 exact over the day) |
| 212 | 212 Vřesová | 480 | Těšovice → kombinát | EMPTY | hand | 12:50 13:45(-) 16:15(-) | 12:50 | FIXABLE: every 480 4:50 (1 exact over the day) |
| 214 | 214 | 80 | Sokolov, Terminál → kombinát | EMPTY | hand | 16:30(-) | 16:35 | FIXABLE: every 480 0:35 (1 exact over the day) |
| 214 | 214 | 80 | Vřesová, kombinát → Terminál | EMPTY | hand | 15:30(-) 16:50(-) |  | IRREGULAR |
| 216 | 216 | 60 | Vintířov, velkolom Jiří → sídliště | EMPTY | hand | 13:15(-) 14:15(-) | 13:40 14:25 14:30 | FIXABLE: every 96 0:01 0:06 0:52 (4 exact over the day) |
| 216 | 216 | 60 | Nová Role, sídliště → velkolom Jiří | EMPTY | hand | 13:45(-) 14:45(-) | 13:15 14:38 14:55 | FIXABLE: every 480 5:15 6:38 6:55 (3 exact over the day) |
| 216 | 216 Vřesová | 60 | Chodov, autobusové nádraží → obecní úřad | EMPTY | hand | 13:45(-) 14:45 | 13:00 13:30 13:50 14:45 | FIXABLE: every 160 0:10 0:30 1:25 2:20 (7 exact over the day) |
| 216 | 216 Vřesová | 60 | Vřesová, obecní úřad → autobusové nádraží | EMPTY | hand | 13:05(-) 14:05(-) | 13:18 14:00 14:10 | FIXABLE: every 144 1:18 2:00 2:10 (3 exact over the day) |
| 217 | 217 | 480 | Horní Slavkov, sídliště → velkolom Jiří | EMPTY | hand | 12:45 15:30 16:35 18:10(-) | 12:45 15:30 16:35 | FIXABLE: every 480 0:35 4:45 7:30 (3 exact over the day) |
| 217 | 217 | 480 | Vintířov, velkolom Jiří → sídliště | EMPTY | hand | 14:35 15:10(-) 16:55(-) 18:35 | 14:35 18:35 | FIXABLE: every 240 2:35 (2 exact over the day) |
| 316 | 316 | 480 | Chodov, sídliště → terminál | EMPTY | hand | 14:05 16:45(-) 19:35(-) | 14:05 | FIXABLE: every 480 6:05 (1 exact over the day) |
| 218 | 218 + 221 | 60 | Sokolov, Terminál → sídliště | EMPTY | hand | 15:45 16:45(-) | 15:45 16:25 17:20 | FIXABLE: every 180 0:45 1:25 2:20 (7 exact over the day) |
| 218 | 218 + 221 | 60 | Bečov nad Teplou, železniční stanice → sídliště | EMPTY | hand | 15:45(-) 16:45(-) |  | IRREGULAR |
| 218 | 218 Nadlesí + 215 | 480 | Horní Slavkov, sídliště → Loket | EMPTY | hand | 15:00(-) | 13:05 14:05 15:05 15:50 16:04 17:49 18:15 | FIXABLE: every 480 0:04 1:49 2:15 5:05 6:05 7:05 7:50 (9 exact over the day) |
| 218 | 218 Nadlesí + 215 | 480 | Loket → sídliště | EMPTY | hand | 15:30(-) |  | IRREGULAR |
| 218 | 218 Nadlesí + 215 | 480 | Loket, sídliště → Loket | EMPTY | hand | 15:42(-) |  | IRREGULAR |
| 221 | 221 Háje | 480 | Krásno, Háje → sídliště | EMPTY | hand | 12:25 14:20(-) | 12:25 | FIXABLE: every 480 4:25 (1 exact over the day) |
| 221 | 221 Nová Ves | 480 | Horní Slavkov, sídliště → Louka | EMPTY | hand | 15:45 17:54(-) | 15:45 | FIXABLE: every 480 7:45 (1 exact over the day) |
| 221 | 221 Nová Ves | 480 | Nová Ves u Bečova, Louka → sídliště | EMPTY | hand | 16:30 18:31(-) | 16:30 | FIXABLE: every 480 0:30 (1 exact over the day) |
| 221 | 221 Ležnice | 90 | Horní Slavkov, sídliště → rozcestí | EMPTY | hand | 15:40(-) 17:10(-) | 16:00 | FIXABLE: every 96 0:00 (1 exact over the day) |
| 221 | 221 Ležnice | 90 | Horní Slavkov, Ležnice, rozcestí → sídliště | EMPTY | hand | 15:50(-) 17:20(-) | 15:33 16:07 | FIXABLE: every 480 0:07 7:33 (2 exact over the day) |
| 219 | 219 | 60 | Horní Slavkov, sídliště → terminál | EMPTY | hand | 14:50 15:50(-) | 14:30 14:50 15:55 | FIXABLE: every 480 6:30 6:50 7:55 (4 exact over the day) |
| 219 | 219 | 60 | Karlovy Vary, terminál → sídliště | EMPTY | hand | 14:50 15:50(-) | 14:50 16:00 | FIXABLE: every 72 0:24 (2 exact over the day) |
| 304 | 304 Karlovy Vary – Sokolov | 60 | Karlovy Vary, terminál → Terminál | EMPTY | hand | 16:25(-) 17:25(-) | 15:40 16:30 | FIXABLE: every 160 0:30 2:20 (4 exact over the day) |
| 304 | 304 Karlovy Vary – Sokolov | 60 | Sokolov, Terminál → terminál | EMPTY | hand | 16:15(-) 17:15 | 16:30 17:15 | FIXABLE: every 480 0:30 1:15 (2 exact over the day) |
| 220 | 220 | 160 | Sokolov, Terminál → Rovná | EMPTY | hand | 16:55(-) | 17:00 | FIXABLE: every 90 0:30 (3 exact over the day) |
| 485001 | MHD Sokolov 1 | 60 | Březová [SO], autobusová stanice → autobusová stanice | EMPTY | hand | 14:05(-) 15:05 | 13:52 14:15 15:05 | FIXABLE: every 120 0:15 1:05 1:52 (5 exact over the day) |
| 485001 | MHD Sokolov 1 Vítězná II | 60 | Březová [SO], autobusová stanice → autobusová stanice | EMPTY | hand | 13:35(-) 14:35(-) | 13:30 14:40 | FIXABLE: every 120 0:40 1:30 (4 exact over the day) |
| 485002 | MHD Sokolov 2 | 60 | Lomnice, Týn → Terminál | EMPTY | hand | 14:55(-) 15:55 | 14:20 14:50 15:55 | FIXABLE: every 180 0:55 2:20 2:50 (4 exact over the day) |
| 485003 | MHD Sokolov 3 | 20 | Sokolov, Závodu míru → Terminál | EMPTY | hand | 15:38(-) 15:58(-) 16:18(-) 16:38(-) 16:58(-) 17:18(-) | 15:51 16:05 16:24 16:32 16:48 17:03 17:10 | FIXABLE: every 180 0:51 1:05 1:24 1:32 1:48 2:03 2:10 (10 exact over the day) |
| 485003 | MHD Sokolov 3 | 20 | Sokolov, Terminál → Závodu míru | EMPTY | hand | 15:40(-) 16:00(-) 16:20(-) 16:40(-) 17:00(-) 17:20(-) | 15:31 15:35 16:10 16:32 16:44 17:08 17:15 | FIXABLE: every 160 0:10 0:32 0:44 1:08 1:15 2:11 2:15 (13 exact over the day) |
| 485003 | MHD Sokolov 3 u kláštera | 120 | Sokolov, Závodu míru → u kláštera | EMPTY | hand | 16:48(-) | 16:32 | FIXABLE: every 480 0:32 (1 exact over the day) |
| 485003 | MHD Sokolov 3 u kláštera | 120 | Sokolov, u kláštera → Závodu míru | EMPTY | hand | 17:22(-) | 17:08 | FIXABLE: every 480 1:08 (1 exact over the day) |
| 485003 | MHD Sokolov 3 Tisová | 120 | Sokolov, Hrušková → ETI | EMPTY | hand | 17:02(-) | 15:45 | FIXABLE: every 480 7:45 (1 exact over the day) |
| 485003 | MHD Sokolov 3 Tisová | 120 | Březová [SO], Tisová, ETI → Hrušková | EMPTY | hand | 16:15(-) |  | IRREGULAR |
| 485033 | MHD Sokolov 33 + 6 | 60 | Sokolov, Terminál → sídliště Michal škola | EMPTY | hand | 15:30(-) 16:30(-) | 15:35 16:12 | FIXABLE: every 96 0:12 (2 exact over the day) |
| 485033 | MHD Sokolov 33 + 6 | 60 | Sokolov, sídliště Michal škola → sídliště Michal škola | EMPTY | hand | 15:45(-) 16:45(-) | 15:50 16:30 17:00 | FIXABLE: every 160 0:30 1:00 2:30 (4 exact over the day) |

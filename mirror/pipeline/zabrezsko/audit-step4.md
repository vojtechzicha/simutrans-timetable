# Step 4 audit, ODIS regional sheets

Timed legs: 113; ok 64, EMPTY 37, MORE 0, FEWER 12; failing legs FIXABLE 43, IRREGULAR 6. (-) = window slot without a real departure within 3 min.

## zabrezsko: 113 timed legs, 64 ok, 37 EMPTY, 0 MORE, 12 FEWER (0 auto, 113 hand); failing: 43 FIXABLE, 6 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 246 | 246 Mohelnice | 60 | Mohelnice, autobusová stanice → autobusová stanice | EMPTY | hand | 15:51 16:51(-) | 15:51 16:21 17:21 | FIXABLE: every 120 0:21 1:21 1:51 (8 exact over the day) |
| 246 | 246 Zábřeh | 480 | Zábřeh, poliklinika → autobusová stanice | FEWER | hand | 14:25 15:35 | 12:25 12:55 13:25 13:33 14:15 14:25 14:55 14:55 15:35 15:52 16:25 16:55 17:25 17:55 18:55 | FIXABLE: every 180 0:52 0:55 1:25 2:15 2:25 2:55 (14 exact over the day) |
| 207 | 207 | 80 | Šumperk, autobusová stanice → železniční stanice | EMPTY | hand | 14:40(-) 16:00(-) | 14:50 15:40 16:05 | FIXABLE: every 180 0:40 1:05 2:50 (4 exact over the day) |
| 212 | 212 | 480 | Brníčko, rozcestí → autobusová stanice | FEWER | hand | 13:10 14:35 17:05 | 13:10 14:17 14:35 15:27 17:05 18:55 | FIXABLE: every 480 1:05 2:55 5:10 6:17 6:35 7:27 (6 exact over the day) |
| 212 | 212 Zábřeh | 480 | Šumperk, autobusová stanice → železniční stanice | EMPTY | hand | 15:05 19:35(-) | 15:05 | FIXABLE: every 480 7:05 (1 exact over the day) |
| 212 | 212 Benkov | 480 | Brníčko, rozcestí → náves | FEWER | hand | 12:35 | 12:35 13:10 14:17 15:27 17:05 18:55 | FIXABLE: every 480 1:05 2:55 4:35 5:10 6:17 7:27 (6 exact over the day) |
| 212 | 212 Benkov | 480 | Hrabišín, náves → železniční stanice | FEWER | hand | 13:00 | 12:42 13:00 14:16 15:17 16:42 18:42 | FIXABLE: every 360 0:42 1:00 2:16 3:17 4:42 (6 exact over the day) |
| 280 | 280 | 480 | Šumperk, autobusová stanice → železniční stanice | EMPTY | hand | 13:13 14:37(-) | 13:13 14:20 | FIXABLE: every 480 5:13 6:20 (2 exact over the day) |
| 275 | 275 | 90 | Zábřeh, autobusová stanice → autobusová stanice | EMPTY | hand | 14:20(-) 15:50(-) | 14:45 16:00 | FIXABLE: every 180 1:00 2:45 (4 exact over the day) |
| 275 | 275 | 90 | Mohelnice, autobusová stanice → autobusová stanice | EMPTY | hand | 14:27 15:57(-) | 14:25 16:10 | FIXABLE: every 120 0:10 0:25 (3 exact over the day) |
| 271 | 271 | 120 | Zábřeh, autobusová stanice → ŽD | EMPTY | hand | 17:10(-) | 16:45 | FIXABLE: every 120 0:45 (2 exact over the day) |
| 271 | 271 | 120 | Kamenná, ŽD → autobusová stanice | EMPTY | hand | 16:20(-) | 16:05 | FIXABLE: every 480 0:05 (1 exact over the day) |
| 284 | 284 Úsov | 480 | Kamenná, ŽD → náměstí | FEWER | hand | 12:25 16:05 | 12:25 14:15 16:05 19:29 | FIXABLE: every 480 0:05 3:29 4:25 6:15 (4 exact over the day) |
| 273 | 273 Písařov | 480 | Písařov, škola → náměstí | EMPTY | hand | 12:50 13:50 19:10(-) | 12:50 13:50 16:56 | FIXABLE: every 480 0:56 4:50 5:50 (3 exact over the day) |
| 286 | 286 | 120 | Zábřeh, NH → závod | EMPTY | hand | 17:05(-) |  | IRREGULAR |
| 286 | 286 | 120 | Štíty, závod → NH | EMPTY | hand | 16:07(-) | 16:52 | FIXABLE: every 90 0:22 (2 exact over the day) |
| 274 | 274 | 90 | Zábřeh, železniční stanice → náměstí | EMPTY | hand | 15:10(-) | 14:40 15:22 | FIXABLE: every 144 0:16 0:58 (3 exact over the day) |
| 274 | 274 | 90 | Štíty, náměstí → železniční stanice | EMPTY | hand | 15:55(-) | 15:25 16:20 | FIXABLE: every 90 0:25 (2 exact over the day) |
| 287 | 287 | 480 | Štíty, závod → železniční stanice | EMPTY | hand | 14:10 17:40(-) | 14:10 | FIXABLE: every 480 6:10 (1 exact over the day) |
| 276 | 276 | 90 | Zábřeh, Hněvkov, obchod → točna | EMPTY | hand | 14:00(-) 15:30 | 14:55 15:30 | FIXABLE: every 480 6:55 7:30 (3 exact over the day) |
| 276 | 276 | 90 | Maletín, točna → obchod | EMPTY | hand | 14:29(-) 15:59 | 15:59 | FIXABLE: every 480 7:59 (1 exact over the day) |
| 277 | 277 | 96 | Zábřeh, železniční stanice → Dlouhá Ves | EMPTY | hand | 13:46(-) 15:22(-) | 13:54 14:56 15:37 | FIXABLE: every 288 0:32 1:13 4:18 (4 exact over the day) |
| 277 | 277 | 96 | Hynčina, Dlouhá Ves → železniční stanice | EMPTY | hand | 14:36(-) | 14:45 | FIXABLE: every 480 6:45 (1 exact over the day) |
| 289 | 289 + 275 | 480 | Dubicko, škola → autobusová stanice | FEWER | hand | 14:31 | 13:11 14:31 15:04 16:44 18:51 | FIXABLE: every 480 0:44 2:51 5:11 6:31 7:04 (5 exact over the day) |
| 241 | 241 | 120 | Mohelnice, SIEMENS autobusová stanice → točna | EMPTY | hand | 16:30(-) |  | IRREGULAR |
| 241 | 241 | 120 | Borušov, Svojanov, točna → SIEMENS autobusová stanice | EMPTY | hand | 17:12(-) | 16:56 | FIXABLE: every 160 0:56 (1 exact over the day) |
| 241 | 241 Řepová | 480 | Mohelnice, Řepová, rozcestí Mírov → SIEMENS autobusová stanice | FEWER | hand | 13:53 | 13:23 13:53 15:15 17:35 | FIXABLE: every 480 1:35 5:23 5:53 7:15 (4 exact over the day) |
| 243 | 243 | 120 | Mohelnice, SIEMENS autobusová stanice → restaurace | EMPTY | hand | 16:30(-) | 16:03 | FIXABLE: every 480 0:03 (1 exact over the day) |
| 243 | 243 | 120 | Pavlov, Veselí, restaurace → SIEMENS autobusová stanice | EMPTY | hand | 17:15(-) | 17:00 | FIXABLE: every 360 5:00 (3 exact over the day) |
| 244 | 244 | 480 | Mohelnice, SIEMENS autobusová stanice → Papcel | FEWER | hand | 12:05 13:15 | 12:05 13:15 14:25 16:08 17:35 | FIXABLE: every 480 0:08 1:35 4:05 5:15 6:25 (5 exact over the day) |
| 244 | 244 | 480 | Litovel, Papcel → SIEMENS autobusová stanice | FEWER | hand | 12:55 14:15 | 12:55 14:15 15:34 17:38 | FIXABLE: every 480 1:38 4:55 6:15 7:34 (4 exact over the day) |
| 244 | 244 | 480 | Litovel, autobusové nádraží → SIEMENS autobusová stanice | FEWER | hand | 12:00 15:40 | 12:00 13:00 14:20 15:40 | FIXABLE: every 480 4:00 5:00 6:20 7:40 (4 exact over the day) |
| 245 | 245 | 120 | Mohelnice, SIEMENS autobusová stanice → Vranová | EMPTY | hand | 16:25(-) |  | IRREGULAR |
| 245 | 245 | 120 | Vranová Lhota, Vranová → SIEMENS autobusová stanice | EMPTY | hand | 17:12(-) | 15:37 | FIXABLE: every 480 7:37 (1 exact over the day) |
| 248 | 248 | 120 | Mohelnice, SIEMENS autobusová stanice → Radnice | EMPTY | hand | 16:30(-) |  | IRREGULAR |
| 248 | 248 | 120 | Pavlov, Radnice → SIEMENS autobusová stanice | EMPTY | hand | 17:10(-) | 16:50 | FIXABLE: every 96 0:50 (1 exact over the day) |
| 249 | 249 | 480 | Mohelnice, autobusová stanice → Bohuslavice | EMPTY | hand | 14:20 19:20(-) | 14:20 | FIXABLE: every 480 6:20 (1 exact over the day) |
| 249 | 249 Bouzov | 480 | Bouzov, náměstí → autobusová stanice | FEWER | hand | 19:35 | 13:15 16:55 19:35 | FIXABLE: every 480 0:55 3:35 5:15 (3 exact over the day) |
| 250 | 250 | 480 | Bílá Lhota, Hradečná, náves → autobusová stanice | EMPTY | hand | 13:15 16:45 18:55(-) | 13:15 16:45 | FIXABLE: every 480 0:45 5:15 (2 exact over the day) |
| 250 | 250 Měrotín | 480 | Mohelnice, autobusová stanice → most | EMPTY | hand | 14:03(-) | 12:40 14:30 16:00 18:15 | FIXABLE: every 480 0:00 2:15 4:40 6:30 (4 exact over the day) |
| 250 | 250 Měrotín | 480 | Moravičany, most → autobusová stanice | FEWER | hand | 14:17 | 13:34 14:19 15:34 17:09 | FIXABLE: every 360 1:34 2:19 3:34 5:09 (4 exact over the day) |
| 251 | 251 Líšnice | 480 | Mohelnice, SIEMENS autobusová stanice → autobusová stanice | EMPTY | hand | 12:55(-) 14:25 15:40(-) 17:15(-) 18:10 | 14:25 18:10 | FIXABLE: every 480 2:10 6:25 (3 exact over the day) |
| 252 | 252 | 90 | Mohelnice, autobusová stanice → Zvole | EMPTY | hand | 14:30(-) 16:00(-) | 14:25 16:15 | FIXABLE: every 480 0:15 6:25 (2 exact over the day) |
| 252 | 252 | 90 | Zvole → autobusová stanice | EMPTY | hand | 15:20(-) | 16:10 | FIXABLE: every 480 0:10 (1 exact over the day) |
| 253 | 253 | 90 | Mohelnice, železniční stanice → Mírov | EMPTY | hand | 16:05(-) | 15:30 | FIXABLE: every 480 7:30 (1 exact over the day) |
| 253 | 253 | 90 | Mírov → železniční stanice | EMPTY | hand | 16:34(-) |  | IRREGULAR |
| 936001 | MHD Zábřeh 1 | 60 | Zábřeh, Skalička, rozcestí → rozcestí | EMPTY | hand | 15:51 16:51(-) | 15:53 | FIXABLE: every 180 0:53 (3 exact over the day) |
| 936002 | MHD Zábřeh 2 | 120 | Zábřeh, Skalička, rozcestí → rozcestí | EMPTY | hand | 16:21(-) | 17:20 | FIXABLE: every 180 2:20 (1 exact over the day) |
| 936002 | MHD Zábřeh 2 | 120 | Zábřeh, Skalička, rozcestí → rozcestí | EMPTY | hand | 17:21(-) |  | IRREGULAR |

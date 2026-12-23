# Step 4 audit, ODIS regional sheets

Timed legs: 117; ok 60, EMPTY 56, MORE 0, FEWER 1; failing legs FIXABLE 43, IRREGULAR 14. (-) = window slot without a real departure within 3 min.

## kromerizsko: 117 timed legs, 60 ok, 56 EMPTY, 0 MORE, 1 FEWER (0 auto, 117 hand); failing: 43 FIXABLE, 14 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 150 | 150 | 30 | Zlín, autobusové nádraží → Havlíčkova točna | EMPTY | hand | 15:55 16:25 16:55 17:25(-) | 15:55 16:25 16:55 | FIXABLE: every 120 0:25 0:55 1:55 (16 exact over the day) |
| 250 | 250 | 60 | Kroměříž, Havlíčkova točna → autobusová stanice | EMPTY | hand | 15:58(-) 16:58(-) |  | IRREGULAR |
| 250 | 250 Holešov | 60 | Holešov, železniční stanice → autobusová stanice | FEWER | hand | 16:05 17:05 | 15:35 16:05 16:35 17:05 | FIXABLE: every 30 :05 (25 exact over the day) |
| 251 | 251 | 40 | Holešov, železniční stanice → autobusová stanice | EMPTY | hand | 15:48(-) 16:28 17:08(-) | 15:30 16:25 17:25 | FIXABLE: every 120 0:25 1:25 1:30 (12 exact over the day) |
| 251 | 251 | 40 | Bystřice pod Hostýnem, autobusová stanice → železniční stanice | EMPTY | hand | 15:49(-) 16:29(-) 17:09(-) | 16:15 17:15 | FIXABLE: every 60 :15 (9 exact over the day) |
| 240 | 240 | 80 | Bystřice pod Hostýnem, autobusová stanice → u mostu | EMPTY | hand | 16:40(-) |  | IRREGULAR |
| 240 | 240 | 80 | Rusava, Ráztoka, u mostu → autobusová stanice | EMPTY | hand | 15:50 17:10(-) | 15:50 16:50 | FIXABLE: every 60 :50 (3 exact over the day) |
| 240 | 240 Hořansko | 120 | Bystřice pod Hostýnem, Hlinsko pod Hostýnem → Hořansko | EMPTY | hand | 16:27(-) | 15:57 17:27 | FIXABLE: every 160 1:27 2:37 (3 exact over the day) |
| 240 | 240 Hořansko | 120 | Rusava, Hořansko → Hlinsko pod Hostýnem | EMPTY | hand | 16:57(-) |  | IRREGULAR |
| 141 | 141 | 120 | Zlín, autobusové nádraží → autobusová stanice | EMPTY | hand | 14:40(-) | 14:30 | FIXABLE: every 480 6:30 (1 exact over the day) |
| 125 | 125 | 60 | Bystřice pod Hostýnem, autobusová stanice → autobusová stanice | EMPTY | hand | 15:35(-) 16:35 | 15:40 16:35 | FIXABLE: every 120 0:35 1:40 (5 exact over the day) |
| 941 | 941 | 480 | Vsetín, dopravní terminál → autobusové nádraží | EMPTY | hand | 14:40 17:35(-) | 14:40 | FIXABLE: every 480 6:40 (1 exact over the day) |
| 941 | 941 Lipová | 480 | Bystřice pod Hostýnem, ZŠ Bratrství → kaple | EMPTY | hand | 12:55 14:05(-) | 12:55 | FIXABLE: every 480 4:55 (1 exact over the day) |
| 941 | 941 Lipová | 480 | Lipová, kaple → ZŠ Bratrství | EMPTY | hand | 13:12 14:22(-) | 13:12 15:54 17:58 | FIXABLE: every 480 1:58 5:12 7:54 (3 exact over the day) |
| 942 | 942 Přerov | 120 | Holešov, železniční stanice → autobusové nádraží | EMPTY | hand | 17:00(-) |  | IRREGULAR |
| 942 | 942 Přerov | 120 | Přerov, autobusové nádraží → železniční stanice | EMPTY | hand | 16:00(-) | 17:10 | FIXABLE: every 480 1:10 (1 exact over the day) |
| 254 | 254 | 80 | Holešov, Žopy, točna → točna | EMPTY | hand | 15:21(-) | 15:41 | FIXABLE: every 144 1:17 (1 exact over the day) |
| 254 | 254 | 80 | Bořenovice, točna → točna | EMPTY | hand | 14:58(-) 16:18(-) | 15:18 | FIXABLE: every 72 0:54 (1 exact over the day) |
| 161 | 161 | 480 | Otrokovice, Baťov, autobusové nádraží → točna | EMPTY | hand | 13:45 15:02 19:54(-) | 13:45 15:02 | FIXABLE: every 480 5:45 7:02 (2 exact over the day) |
| 265 | 265 | 480 | Kvasice, náměstí → náměstí | EMPTY | hand | 12:55(-) 15:45 | 15:45 | FIXABLE: every 480 7:45 (1 exact over the day) |
| 253 | 253 | 480 | Kostelec u Holešova, Karlovice, rest. → autobusové nádraží | EMPTY | hand | 15:24 18:49(-) | 15:24 | FIXABLE: every 480 7:24 (1 exact over the day) |
| 263 | 263 Trávnické zahrádky | 480 | Karolín, točna → autobusové nádraží | EMPTY | hand | 14:50(-) |  | IRREGULAR |
| 264 | 264 | 80 | Kroměříž, autobusové nádraží → točna | EMPTY | hand | 14:50(-) 16:10 | 14:55 16:10 | FIXABLE: every 480 0:10 6:55 (2 exact over the day) |
| 271 | 271 | 90 | Kostelany → autobusové nádraží | EMPTY | hand | 15:50(-) |  | IRREGULAR |
| 270 | 270 | 120 | Kroměříž, autobusové nádraží → náměstí | EMPTY | hand | 14:45(-) | 15:05 15:45 | FIXABLE: every 90 0:05 0:45 (4 exact over the day) |
| 270 | 270 | 120 | Koryčany, náměstí → autobusové nádraží | EMPTY | hand | 15:42(-) | 15:08 | FIXABLE: every 480 7:08 (1 exact over the day) |
| 270 | 270 Soběsuky | 120 | Kroměříž, autobusové nádraží → náměstí | EMPTY | hand | 15:45(-) |  | IRREGULAR |
| 270 | 270 Soběsuky | 120 | Koryčany, náměstí → autobusové nádraží | EMPTY | hand | 14:45(-) |  | IRREGULAR |
| 272 | 272 | 80 | Kroměříž, autobusové nádraží → Divoky | EMPTY | hand | 14:55 16:15(-) | 14:55 15:45 16:20 | FIXABLE: every 144 0:31 1:21 1:56 (3 exact over the day) |
| 272 | 272 Morkovice | 90 | Zdounky, náměstí → náměstí | EMPTY | hand | 14:30(-) 16:00 | 16:00 16:07 | FIXABLE: every 480 0:00 0:07 (2 exact over the day) |
| 272 | 272 Morkovice | 90 | Morkovice-Slížany, Morkovice, náměstí → náměstí | EMPTY | hand | 15:10(-) |  | IRREGULAR |
| 273 | 273 | 80 | Kroměříž, autobusové nádraží → Kunkovice | EMPTY | hand | 15:50(-) 17:10(-) | 15:55 | FIXABLE: every 480 7:55 (1 exact over the day) |
| 273 | 273 | 80 | Kunkovice → autobusové nádraží | EMPTY | hand | 15:45(-) 17:05 | 17:05 | FIXABLE: every 160 1:05 (2 exact over the day) |
| 273 | 273 Zborovice | 120 | Zborovice, závod → autobusové nádraží | EMPTY | hand | 17:20(-) |  | IRREGULAR |
| 981 | 981 | 80 | Kroměříž, autobusové nádraží → autobusové nádraží | EMPTY | hand | 15:25(-) | 15:45 | FIXABLE: every 80 1:05 (4 exact over the day) |
| 981 | 981 | 80 | Vyškov, autobusové nádraží → autobusové nádraží | EMPTY | hand | 15:35(-) | 15:25 | FIXABLE: every 90 0:25 (4 exact over the day) |
| 931 | 931 | 480 | Kroměříž, autobusové nádraží → železniční stanice | EMPTY | hand | 12:30(-) 13:35 14:55 | 13:35 14:55 | FIXABLE: every 480 5:35 6:55 (2 exact over the day) |
| 931 | 931 | 480 | Kojetín, železniční stanice → autobusové nádraží | EMPTY | hand | 13:05(-) 14:05 15:22 | 14:05 15:22 | FIXABLE: every 480 6:05 7:22 (2 exact over the day) |
| 290 | 290 | 40 | Kroměříž, autobusové nádraží → Plučisko | EMPTY | hand | 14:45(-) 15:25(-) 16:05(-) | 14:50 15:15 15:50 | FIXABLE: every 90 0:15 0:50 (6 exact over the day) |
| 290 | 290 | 40 | Záříčí, Plučisko → autobusové nádraží | EMPTY | hand | 14:36(-) 15:16(-) 15:56(-) | 14:32 | FIXABLE: every 480 6:32 (1 exact over the day) |
| 940 | 940 | 120 | Kroměříž, autobusové nádraží → autobusové nádraží | EMPTY | hand | 16:15(-) | 15:15 | FIXABLE: every 180 0:15 (2 exact over the day) |
| 940 | 940 Kroměříž – Chropyně | 120 | Kroměříž, autobusové nádraží → ZŠ Fučíkova | EMPTY | hand | 15:40(-) | 14:45 | FIXABLE: every 480 6:45 (1 exact over the day) |
| 940 | 940 Kroměříž – Chropyně | 120 | Chropyně, ZŠ Fučíkova → autobusové nádraží | EMPTY | hand | 16:13(-) |  | IRREGULAR |
| 280 | 280 | 40 | Kroměříž, autobusové nádraží → Lhota | EMPTY | hand | 15:40 16:20(-) 17:00(-) | 15:40 16:00 16:40 17:15 | FIXABLE: every 120 0:00 0:40 1:15 1:40 (7 exact over the day) |
| 280 | 280 | 40 | Pačlavice, Lhota → autobusové nádraží | EMPTY | hand | 16:05(-) 16:45 17:25(-) | 16:00 16:43 | FIXABLE: every 96 0:00 0:43 (3 exact over the day) |
| 280 | 280 Dřínov | 480 | Dřínov → autobusové nádraží | EMPTY | hand | 13:50(-) |  | IRREGULAR |
| 933 | 933 | 120 | Dřínov → náměstí | EMPTY | hand | 14:36(-) |  | IRREGULAR |
| 945 | 945 | 60 | Rajnochovice, Košovy → železniční stanice | EMPTY | hand | 14:58(-) 15:58(-) | 15:25 | FIXABLE: every 72 1:01 (1 exact over the day) |
| 946 | 946 | 120 | Kelč, autobusová stanice → autobusová stanice | EMPTY | hand | 13:40(-) |  | IRREGULAR |
| 775006 | MHD Kroměříž 6 Vážany | 60 | Kroměříž, Nádraží → Nádraží | EMPTY | hand | 14:10(-) 15:10(-) | 15:05 | FIXABLE: every 120 1:05 (2 exact over the day) |
| 775007 | MHD Kroměříž 7 | 60 | Kroměříž, Nádraží → Výzkumný ústav | EMPTY | hand | 14:40(-) 15:40(-) | 14:21 14:50 15:21 | FIXABLE: every 120 0:21 0:50 1:21 (5 exact over the day) |
| 775007 | MHD Kroměříž 7 | 60 | Kroměříž, Výzkumný ústav → Nádraží | EMPTY | hand | 14:05 15:05(-) | 14:05 14:44 15:14 15:50 | FIXABLE: every 120 0:05 0:44 1:14 1:50 (4 exact over the day) |
| 775002 | MHD Kroměříž 2 | 480 | Kroměříž, Bílany, točna → Nádraží | EMPTY | hand | 13:35 14:25 15:55(-) | 13:35 14:25 15:48 | FIXABLE: every 480 5:35 6:25 7:48 (3 exact over the day) |
| 775005 | MHD Kroměříž 5 | 60 | Kroměříž, Nádraží → točna | EMPTY | hand | 14:42(-) 15:42 | 14:35 15:13 15:42 | FIXABLE: every 90 0:13 0:42 (3 exact over the day) |
| 775005 | MHD Kroměříž 5 | 60 | Kroměříž, Horní Zahrady, točna → Nádraží | EMPTY | hand | 15:07(-) 16:07 | 16:07 | FIXABLE: every 120 0:07 (1 exact over the day) |
| 775008 | MHD Kroměříž 8 | 40 | Kroměříž, Nádraží → točna | EMPTY | hand | 14:37(-) 15:17(-) 15:57(-) | 15:07 15:41 16:15 | FIXABLE: every 90 0:07 0:41 (3 exact over the day) |
| 775008 | MHD Kroměříž 8 | 40 | Kroměříž, Dolní Zahrady, točna → Nádraží | EMPTY | hand | 14:54(-) 15:34(-) 16:14(-) | 14:42 | FIXABLE: every 480 6:42 (1 exact over the day) |

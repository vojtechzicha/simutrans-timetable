# Step 4 audit, ODIS regional sheets

Timed legs: 143; ok 101, EMPTY 42, MORE 0, FEWER 0; failing legs FIXABLE 30, IRREGULAR 12. (-) = window slot without a real departure within 3 min.

## hradecko-jicinsko: 143 timed legs, 101 ok, 42 EMPTY, 0 MORE, 0 FEWER (0 auto, 143 hand); failing: 30 FIXABLE, 12 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 101 | 101 fast | 60 | Hradec Králové, Terminál HD → Terminál HD | EMPTY | hand | 16:45(-) 17:45(-) |  | IRREGULAR |
| 101 | 101 fast | 60 | Nový Bydžov, Terminál HD → Terminál HD | EMPTY | hand | 16:35(-) 17:35(-) |  | IRREGULAR |
| 101 | 101 Přím | 480 | Nechanice, náměstí → Terminál HD | EMPTY | hand | 15:27(-) |  | IRREGULAR |
| 102 | 102 | 80 | Hradec Králové, Terminál HD → Terminál HD | EMPTY | hand | 15:40(-) | 14:45 15:45 | FIXABLE: every 60 :45 (7 exact over the day) |
| 102 | 102 | 80 | Nový Bydžov, Terminál HD → Terminál HD | EMPTY | hand | 15:25(-) | 15:15 16:15 | FIXABLE: every 60 :15 (6 exact over the day) |
| 103 | 103 | 80 | Hradec Králové, Terminál HD → železniční stanice | EMPTY | hand | 14:40(-) | 14:20 15:20 | FIXABLE: every 60 :20 (6 exact over the day) |
| 104 | 104 | 160 | Nechanice, náměstí → Terminál HD | EMPTY | hand | 15:53(-) | 16:35 | FIXABLE: every 480 0:35 (1 exact over the day) |
| 106 | 106 | 90 | Hradec Králové, Terminál HD → náměstí | EMPTY | hand | 14:47(-) | 14:17 15:20 | FIXABLE: every 60 :20 (5 exact over the day) |
| 106 | 106 | 90 | Nechanice, náměstí → Terminál HD | EMPTY | hand | 14:03 15:33(-) | 14:02 15:02 | FIXABLE: every 60 :02 (3 exact over the day) |
| 107 | 107 | 240 | Hradec Králové, Terminál HD → autobusová stanice | EMPTY | hand | 17:05(-) |  | IRREGULAR |
| 107 | 107 + 315 | 90 | Hradec Králové, Terminál HD → hospoda U Šáfrů | EMPTY | hand | 15:30(-) 17:00(-) | 16:05 | FIXABLE: every 480 0:05 (1 exact over the day) |
| 107 | 107 + 315 | 90 | Jaroměř, pod náměstím → hospoda U Šáfrů | EMPTY | hand | 15:33 17:03(-) | 15:33 | FIXABLE: every 480 7:33 (1 exact over the day) |
| 108 | 108 | 180 | Cerekvice nad Bystřicí, náves → Terminál HD | EMPTY | hand | 16:07(-) | 15:40 16:58 | FIXABLE: every 480 0:58 7:40 (2 exact over the day) |
| 108 | 108 | 180 | Hradec Králové, Terminál HD → náves | EMPTY | hand | 16:57(-) | 16:15 17:25 | FIXABLE: every 180 1:15 2:25 (3 exact over the day) |
| 110 | 110 | 120 | Třebechovice pod Orebem, železniční stanice → kostel | EMPTY | hand | 14:30(-) |  | IRREGULAR |
| 110 | 110 | 120 | Jeníkovice, kostel → Terminál HD | EMPTY | hand | 14:48(-) | 13:08 14:40 | FIXABLE: every 480 5:08 6:40 (2 exact over the day) |
| 150 | 150 | 90 | Nový Bydžov, Terminál HD → autobusová stanice | EMPTY | hand | 14:35(-) 16:05 | 15:05 16:05 | FIXABLE: every 60 :05 (6 exact over the day) |
| 150 | 150 | 90 | Jičín, autobusová stanice → Terminál HD | EMPTY | hand | 14:40 16:10(-) | 14:40 15:40 | FIXABLE: every 60 :40 (7 exact over the day) |
| 151 | 151 | 120 | Nový Bydžov, Terminál HD → sokolovna | EMPTY | hand | 16:05(-) | 16:00 | FIXABLE: every 120 0:00 (3 exact over the day) |
| 151 | 151 | 120 | Chlumec nad Cidlinou, sokolovna → Terminál HD | EMPTY | hand | 15:36(-) |  | IRREGULAR |
| 530 | 530 Valdov | 480 | Lázně Bělohrad, náměstí → autobusová stanice | EMPTY | hand | 14:05(-) |  | IRREGULAR |
| 530 | 530 Valdov | 480 | Nová Paka, autobusová stanice → náměstí | EMPTY | hand | 13:30(-) 15:10 | 14:13 15:10 | FIXABLE: every 60 :10 (5 exact over the day) |
| 508 | 508 | 80 | Jičín, autobusová stanice → náměstí | EMPTY | hand | 16:05(-) | 15:45 16:45 | FIXABLE: every 60 :45 (7 exact over the day) |
| 508 | 508 | 80 | Vysoké Veselí, náměstí → autobusová stanice | EMPTY | hand | 15:24(-) 16:44(-) | 15:35 16:35 | FIXABLE: every 60 :35 (7 exact over the day) |
| 509 | 509 | 120 | Jičín, autobusová stanice → autobusová stanice | EMPTY | hand | 15:00(-) | 14:40 15:40 | FIXABLE: every 60 :40 (4 exact over the day) |
| 509 | 509 | 120 | Libáň, autobusová stanice → autobusová stanice | EMPTY | hand | 16:04(-) | 15:44 | FIXABLE: every 480 7:44 (1 exact over the day) |
| 509 | 509 Podhradí | 120 | Jičín, autobusová stanice → odbočka Veliš | EMPTY | hand | 16:35(-) | 16:16 | FIXABLE: every 480 0:16 (1 exact over the day) |
| 510 | 510 | 90 | Jičín, autobusová stanice → odbočka Pařez | EMPTY | hand | 16:45(-) | 16:40 | FIXABLE: every 90 0:10 (2 exact over the day) |
| 510 | 510 | 90 | Holín, Pařezská Lhota, odbočka Pařez → autobusová stanice | EMPTY | hand | 15:33(-) 17:03 | 17:03 | FIXABLE: every 240 1:03 (2 exact over the day) |
| 511 | 511 + 512 | 90 | Jičín, autobusová stanice → knihovna | EMPTY | hand | 14:35(-) | 13:35 15:10 | FIXABLE: every 240 1:35 3:10 (3 exact over the day) |
| 511 | 511 + 512 | 90 | Libošovice, náves → knihovna | EMPTY | hand | 13:52(-) 15:22(-) |  | IRREGULAR |
| 513 | 513 | 120 | Jičín, autobusová stanice → obecní úřad | EMPTY | hand | 16:35(-) | 16:50 | FIXABLE: every 480 0:50 (1 exact over the day) |
| 513 | 513 | 120 | Kyje, obecní úřad → autobusová stanice | EMPTY | hand | 17:12(-) |  | IRREGULAR |
| 513 | 513 | 120 | Železnice, škola → autobusová stanice | EMPTY | hand | 16:14(-) |  | IRREGULAR |
| 515 | 515 | 90 | Hořice, autobusová stanice → autobusová stanice | EMPTY | hand | 16:20(-) | 16:00 | FIXABLE: every 120 0:00 (2 exact over the day) |
| 520 | 520 | 90 | Lázně Bělohrad, náměstí → náměstí | EMPTY | hand | 15:34 17:04(-) | 15:34 16:38 | FIXABLE: every 180 0:34 1:38 (3 exact over the day) |
| 520 | 520 | 90 | Miletín, náměstí → Chroustov | EMPTY | hand | 15:52(-) 17:22(-) | 16:55 | FIXABLE: every 480 0:55 (1 exact over the day) |
| 520 | 520 | 90 | Úhlejov, Chroustov → Zdobín | EMPTY | hand | 16:05(-) | 17:08 | FIXABLE: every 120 1:08 (1 exact over the day) |
| 520 | 520 | 90 | Zdobín → náměstí | EMPTY | hand | 16:21(-) | 16:01 | FIXABLE: every 480 0:01 (1 exact over the day) |
| 536 | 536 + 535 | 120 | Nová Paka, autobusová stanice → autobusová stanice | EMPTY | hand | 17:05(-) | 17:10 | FIXABLE: every 480 1:10 (2 exact over the day) |
| 536 | 536 Pecka | 240 | Pecka, náměstí → autobusová stanice | EMPTY | hand | 16:20(-) |  | IRREGULAR |
| 539 | 539 | 160 | Nová Paka, autobusová stanice → autobusová stanice | EMPTY | hand | 16:15(-) |  | IRREGULAR |

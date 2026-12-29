# Step 4 audit, ODIS regional sheets

Timed legs: 94; ok 45, EMPTY 42, MORE 0, FEWER 7; failing legs FIXABLE 38, IRREGULAR 11. (-) = window slot without a real departure within 3 min.

## taborsko: 94 timed legs, 45 ok, 42 EMPTY, 0 MORE, 7 FEWER (0 auto, 94 hand); failing: 38 FIXABLE, 11 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 207 | 207 + 208 | 240 | Sezimovo Ústí, Kovosvit → Klečaty | EMPTY | hand | 12:35(-) 16:35 | 14:31 16:35 18:35 | FIXABLE: every 480 0:35 2:35 6:31 (3 exact over the day) |
| 207 | 207 + 208 | 240 | Zálší, Klečaty → Kovosvit | EMPTY | hand | 13:35 17:35(-) | 13:35 15:35 | FIXABLE: every 480 5:35 7:35 (2 exact over the day) |
| 207 | 207 + 208 | 240 | Sezimovo Ústí, Kovosvit → Želeč [TA] | EMPTY | hand | 14:28 18:28(-) | 13:33 14:28 15:33 17:33 19:33 | FIXABLE: every 240 1:33 2:28 3:33 (6 exact over the day) |
| 207 | 207 Tábor | 480 | Tábor, autobusové nádraží → Klečaty | EMPTY | hand | 14:23 18:23(-) | 14:23 | FIXABLE: every 480 6:23 (1 exact over the day) |
| 207 | 207 Tábor | 480 | Zálší, Klečaty → autobusové nádraží | EMPTY | hand | 12:30(-) 15:35(-) |  | IRREGULAR |
| 225 | 225 + 229 Budislav | 120 | Tábor, autobusové nádraží → Tučapy [TA] | EMPTY | hand | 17:12(-) | 17:22 | FIXABLE: every 480 1:22 (1 exact over the day) |
| 225 | 225 + 229 Budislav | 120 | Tučapy [TA] → autobusové nádraží | EMPTY | hand | 16:08(-) |  | IRREGULAR |
| 225 | 225 + 229 Samosoly | 120 | Pluhův Žďár, Samosoly → Tučapy [TA] | EMPTY | hand | 15:32(-) |  | IRREGULAR |
| 210 | 210 | 60 | Tábor, autobusové nádraží → autobusové nádraží | EMPTY | hand | 15:35(-) 16:35 | 15:45 16:35 | FIXABLE: every 120 0:35 1:45 (4 exact over the day) |
| 254 | 254 | 480 | Lom, kovošrot → náměstí | EMPTY | hand | 12:52(-) 13:52 14:52 15:52 | 13:52 14:52 15:52 | FIXABLE: every 480 5:52 6:52 7:52 (3 exact over the day) |
| 254 | 254 | 480 | Malšice, náměstí → Dobřejice | EMPTY | hand | 13:09(-) 14:09 15:09 16:09 | 14:12 15:09 16:09 | FIXABLE: every 480 0:09 6:12 7:09 (3 exact over the day) |
| 254 | 254 | 480 | Malšice, Dobřejice → kovošrot | EMPTY | hand | 13:30(-) 14:30(-) 15:30 16:30 | 14:25 15:30 16:30 | FIXABLE: every 480 0:30 6:25 7:30 (4 exact over the day) |
| 154 | 154 | 480 | Týn nad Vltavou, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:35 14:50 17:00 18:35(-) | 12:35 14:50 17:00 | FIXABLE: every 480 1:00 4:35 6:50 (4 exact over the day) |
| 250 | 250 | 60 | Bechyně, autobusové nádraží → autobusové stanoviště | EMPTY | hand | 16:02(-) 17:02(-) | 16:30 | FIXABLE: every 96 0:30 (1 exact over the day) |
| 250 | 250 | 60 | Milevsko, autobusové stanoviště → autobusové nádraží | EMPTY | hand | 16:00 17:00(-) | 16:00 | FIXABLE: every 120 0:00 (3 exact over the day) |
| 215 | 215 | 60 | Tábor, autobusové nádraží → náměstí | EMPTY | hand | 14:45(-) 15:45 | 14:55 15:45 | FIXABLE: every 180 0:45 2:55 (6 exact over the day) |
| 215 | 215 Opařany | 480 | Tábor, autobusové nádraží → Drhovice | FEWER | hand | 14:10 | 12:45 13:45 14:10 14:55 15:15 15:45 16:45 17:45 18:45 | FIXABLE: every 360 0:45 1:45 2:10 2:55 3:15 3:45 4:45 5:45 (12 exact over the day) |
| 215 | 215 Opařany | 480 | Drhovice → autobusové nádraží | FEWER | hand | 14:29 | 12:31 14:29 14:31 15:11 15:59 16:31 17:59 18:31 | FIXABLE: every 360 0:31 2:29 2:31 3:11 3:59 4:31 5:59 (11 exact over the day) |
| 215 | 215 Opařany | 480 | Opařany, autobusová stanice → autobusové nádraží | FEWER | hand | 16:11 | 12:11 14:11 14:51 15:51 16:11 17:51 18:11 | FIXABLE: every 360 0:11 2:11 2:51 3:51 4:11 5:51 (10 exact over the day) |
| 257 | 257 + 258 + 458 Smrkov | 240 | Borotín [TA] → Jistebnice | EMPTY | hand | 13:20 17:20(-) | 13:20 | FIXABLE: every 480 5:20 (1 exact over the day) |
| 257 | 257 + 258 + 458 Smrkov | 240 | Jistebnice → železniční stanice | EMPTY | hand | 14:50 18:50(-) | 14:50 | FIXABLE: every 480 6:50 (1 exact over the day) |
| 257 | 257 + 258 + 458 Smrkov | 240 | Jistebnice, Božejovice, železniční stanice → autobusová stanice | EMPTY | hand | 15:23 19:23(-) | 15:23 | FIXABLE: every 480 7:23 (1 exact over the day) |
| 257 | 257 + 258 + 458 Cunkov | 240 | Opařany, autobusová stanice → železniční stanice | EMPTY | hand | 14:12 18:12(-) | 14:12 | FIXABLE: every 480 6:12 (1 exact over the day) |
| 257 | 257 + 258 + 458 Cunkov | 240 | Jistebnice, Božejovice, železniční stanice → Jistebnice | EMPTY | hand | 14:33 18:33(-) | 14:33 | FIXABLE: every 480 6:33 (1 exact over the day) |
| 257 | 257 + 258 + 458 Cunkov | 240 | Borotín [TA] → Jistebnice | EMPTY | hand | 15:20 19:20(-) | 15:20 | FIXABLE: every 480 7:20 (1 exact over the day) |
| 257 | 257 + 258 + 458 Cunkov | 240 | Jistebnice → železniční stanice | EMPTY | hand | 12:05(-) 16:05 | 12:50 16:05 | FIXABLE: every 480 0:05 4:50 (2 exact over the day) |
| 216 | 216 | 120 | Borotín [TA] → autobusové nádraží | EMPTY | hand | 16:10(-) |  | IRREGULAR |
| 217 | 217 | 480 | Mladá Vožice, autobusové stanoviště → autobusové nádraží | EMPTY | hand | 12:47 14:31 15:47 18:33(-) | 12:47 14:33 15:47 | FIXABLE: every 360 2:33 3:47 (3 exact over the day) |
| 218 | 218 | 120 | Chýnov, Dobronice u Chýnova → Mostek | EMPTY | hand | 14:30(-) | 15:20 | FIXABLE: every 480 7:20 (1 exact over the day) |
| 218 | 218 Ratibořice | 480 | Ratibořské Hory → Ratibořice | FEWER | hand | 14:03 | 13:03 14:03 15:33 17:03 19:03 | FIXABLE: every 360 1:03 2:03 3:33 5:03 (6 exact over the day) |
| 218 | 218 Ratibořice | 480 | Ratibořské Hory, Ratibořice → škola | FEWER | hand | 14:24 | 14:24 16:24 17:54 | FIXABLE: every 480 0:24 1:54 6:24 (4 exact over the day) |
| 218 | 218 Ratibořice | 480 | Chýnov, škola → škola | EMPTY | hand | 15:10(-) |  | IRREGULAR |
| 220 | 220 Lažany | 120 | Tábor, autobusové nádraží → Choustník | EMPTY | hand | 16:42(-) |  | IRREGULAR |
| 224 | 224 | 90 | Sezimovo Ústí, Kovosvit → Pojbuky | EMPTY | hand | 13:50(-) 15:20(-) | 14:05 15:10 | FIXABLE: every 120 0:05 1:10 (5 exact over the day) |
| 224 | 224 | 90 | Pojbuky → Kovosvit | EMPTY | hand | 14:00 15:30(-) | 14:02 | FIXABLE: every 480 6:02 (1 exact over the day) |
| 260 | 260 | 60 | Mladá Vožice, autobusové stanoviště → železniční stanice | EMPTY | hand | 15:30(-) 16:30 | 15:50 16:30 | FIXABLE: every 120 0:30 1:50 (8 exact over the day) |
| 260 | 260 | 60 | Sudoměřice u Tábora, železniční stanice → autobusové stanoviště | EMPTY | hand | 15:57(-) 16:57 | 16:57 | FIXABLE: every 120 0:57 (6 exact over the day) |
| 900 | 900 | 60 | Tábor, autobusové nádraží → Mnich | EMPTY | hand | 16:10(-) 17:10 | 17:10 | FIXABLE: every 120 1:10 (7 exact over the day) |
| 900 | 900 | 60 | Mnich → autobusové nádraží | EMPTY | hand | 16:02 17:02(-) | 16:02 | FIXABLE: every 120 0:02 (6 exact over the day) |
| 239 | 239 Žíšov | 240 | Soběslav, náměstí hotel Slunce → autobusová stanice | EMPTY | hand | 14:17 18:17(-) | 13:17 14:17 15:17 17:17 | FIXABLE: every 480 1:17 5:17 6:17 7:17 (4 exact over the day) |
| 239 | 239 Žíšov | 240 | Veselí nad Lužnicí, autobusová stanice → autobusová stanice | EMPTY | hand | 12:37(-) 16:37(-) |  | IRREGULAR |
| 243 | 243 + 242 | 480 | Veselí nad Lužnicí, autobusová stanice → autobusová stanice | EMPTY | hand | 13:59(-) 15:59(-) 18:39(-) |  | IRREGULAR |
| 243 | 243 + 242 | 480 | Veselí nad Lužnicí, autobusová stanice → autobusová stanice | EMPTY | hand | 14:54(-) 17:54(-) 19:54(-) |  | IRREGULAR |
| 901 | 901 | 60 | Soběslav, autobusové nádraží → náměstí | EMPTY | hand | 16:20(-) 17:20 | 17:20 | FIXABLE: every 120 1:20 (7 exact over the day) |
| 901 | 901 | 60 | Černovice, náměstí → autobusové nádraží | EMPTY | hand | 16:24(-) 17:24(-) | 15:47 | FIXABLE: every 120 1:47 (5 exact over the day) |
| 901 | 901 + 205 | 480 | Soběslav, autobusové nádraží → u pošty | FEWER | hand | 15:20 | 13:20 14:20 15:20 17:20 19:20 | FIXABLE: every 240 1:20 2:20 3:20 (10 exact over the day) |
| 902 | 902 | 480 | Soběslav, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:20(-) 15:50(-) |  | IRREGULAR |
| 902 | 902 | 480 | Choustník → autobusové nádraží | FEWER | hand | 15:06 17:06 | 13:06 15:06 16:06 17:06 | FIXABLE: every 480 0:06 1:06 5:06 7:06 (6 exact over the day) |
| 903 | 903 | 120 | Mnich, kulturní dům → autobusové nádraží | EMPTY | hand | 16:01(-) |  | IRREGULAR |

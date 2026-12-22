# Step 4 audit, ODIS regional sheets

Timed legs: 134; ok 107, EMPTY 26, MORE 0, FEWER 1; failing legs FIXABLE 23, IRREGULAR 4. (-) = window slot without a real departure within 3 min.

## rychnovsko: 134 timed legs, 107 ok, 26 EMPTY, 0 MORE, 1 FEWER (0 auto, 134 hand); failing: 23 FIXABLE, 4 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 111 | 111 | 60 | Dobruška, autobusová stanice → Terminál HD | EMPTY | hand | 16:23 17:23(-) | 16:23 | FIXABLE: every 120 0:23 (5 exact over the day) |
| 263 | 263 | 120 | Česká Skalice, náměstí → autobusová stanice | EMPTY | hand | 14:37(-) | 14:41 | FIXABLE: every 480 6:41 (1 exact over the day) |
| 262 | 262 | 60 | Olešnice v Orlických horách, náměstí → autobusová stanice | EMPTY | hand | 15:31 16:31(-) | 15:31 | FIXABLE: every 120 1:31 (7 exact over the day) |
| 331 | 331 | 60 | Deštné v Orlických horách, Zákoutí hotel Orlice → železniční stanice | EMPTY | hand | 15:33 16:33(-) | 15:35 | FIXABLE: every 240 3:35 (3 exact over the day) |
| 309 | 309 | 40 | Rychnov nad Kněžnou, železniční stanice → autobusová stanice | EMPTY | hand | 16:03 16:43(-) 17:23(-) | 15:35 16:03 17:03 | FIXABLE: every 120 0:03 1:03 1:35 (7 exact over the day) |
| 309 | 309 | 40 | Náchod, autobusová stanice → železniční stanice | EMPTY | hand | 16:02(-) 16:42 17:22(-) | 15:40 16:40 | FIXABLE: every 60 :40 (10 exact over the day) |
| 202 | 202 | 90 | Rychnov nad Kněžnou, nemocnice → autobusové nádraží | EMPTY | hand | 15:57(-) | 14:42 15:42 | FIXABLE: every 60 :42 (4 exact over the day) |
| 202 | 202 | 90 | Žamberk, autobusové nádraží → nemocnice | EMPTY | hand | 15:12(-) | 14:38 15:35 | FIXABLE: every 60 :35 (5 exact over the day) |
| 204 | 204 + 225 | 120 | Rychnov nad Kněžnou, střed → železniční stanice | EMPTY | hand | 14:43(-) | 14:37 | FIXABLE: every 240 2:37 (2 exact over the day) |
| 204 | 204 + 225 | 120 | Rychnov nad Kněžnou, železniční stanice → Lomy | EMPTY | hand | 15:07(-) | 15:15 | FIXABLE: every 480 7:15 (1 exact over the day) |
| 207 | 207 | 160 | Rychnov nad Kněžnou, železniční stanice → železniční stanice | EMPTY | hand | 15:07(-) | 15:02 | FIXABLE: every 480 7:02 (1 exact over the day) |
| 207 | 207 | 160 | Častolovice, železniční stanice → železniční stanice | EMPTY | hand | 13:25(-) | 14:22 | FIXABLE: every 480 6:22 (1 exact over the day) |
| 208 | 208 | 120 | Rychnov nad Kněžnou, nemocnice → náměstí | EMPTY | hand | 17:02(-) |  | IRREGULAR |
| 260 | 260 | 120 | Dobruška, autobusová stanice → železniční stanice | EMPTY | hand | 14:40(-) | 15:12 | FIXABLE: every 480 7:12 (1 exact over the day) |
| 260 | 260 Rovné | 480 | Dobruška, autobusová stanice → autobusová stanice | EMPTY | hand | 14:50(-) | 15:12 | FIXABLE: every 480 7:12 (1 exact over the day) |
| 261 | 261 | 120 | Opočno, náměstí → železniční stanice | EMPTY | hand | 15:01(-) | 15:06 | FIXABLE: every 480 7:06 (1 exact over the day) |
| 261 | 261 Trnov + 266 | 480 | Dobruška, autobusová stanice → Zákoutí hotel Orlice | EMPTY | hand | 15:10(-) |  | IRREGULAR |
| 265 | 265 | 120 | Dobruška, autobusová stanice → železniční stanice | EMPTY | hand | 16:32(-) | 16:26 | FIXABLE: every 120 0:26 (3 exact over the day) |
| 265 | 265 Ježkovice | 120 | Rychnov nad Kněžnou, železniční stanice → autobusová stanice | EMPTY | hand | 16:31(-) | 16:35 | FIXABLE: every 480 0:35 (1 exact over the day) |
| 265 | 265 Ježkovice | 120 | Dobruška, autobusová stanice → železniční stanice | EMPTY | hand | 15:39(-) | 15:33 | FIXABLE: every 480 7:33 (1 exact over the day) |
| 223 | 223 | 480 | Čermná nad Orlicí, Velká Čermná, obecní úřad → náměstí | EMPTY | hand | 15:52(-) |  | IRREGULAR |
| 210 | 210 | 120 | Týniště nad Orlicí, železniční stanice → náměstí | EMPTY | hand | 17:00(-) | 17:15 | FIXABLE: every 480 1:15 (1 exact over the day) |
| 665282 | MHD Rychnov 665282 | 60 | Lukavice, horní → železniční stanice | EMPTY | hand | 15:55 16:55(-) | 15:55 16:51 | FIXABLE: every 360 3:55 4:51 (2 exact over the day) |
| 665283 | MHD Rychnov 665283 | 120 | Rychnov nad Kněžnou, nemocnice → nemocnice | FEWER | hand | 14:05 | 14:05 14:50 15:35 | FIXABLE: every 45 :35 (3 exact over the day) |
| 665021 | MHD Kostelec nad Orlicí | 480 | Kostelec nad Orlicí, Kozodry → náměstí | EMPTY | hand | 13:50 15:17(-) | 13:50 | FIXABLE: every 480 5:50 (1 exact over the day) |
| 665271 | MHD Týniště 271 + 273 | 480 | Týniště nad Orlicí, náměstí → škola | EMPTY | hand | 14:44(-) 15:40 | 15:40 | FIXABLE: every 480 7:40 (1 exact over the day) |
| 665271 | MHD Týniště 271 + 273 | 480 | Týniště nad Orlicí, Rašovice, škola → náměstí | EMPTY | hand | 15:02(-) 15:58(-) |  | IRREGULAR |

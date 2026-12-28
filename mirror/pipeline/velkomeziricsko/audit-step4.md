# Step 4 audit, ODIS regional sheets

Timed legs: 89; ok 53, EMPTY 35, MORE 0, FEWER 1; failing legs FIXABLE 21, IRREGULAR 15. (-) = window slot without a real departure within 3 min.

## velkomeziricsko: 89 timed legs, 53 ok, 35 EMPTY, 0 MORE, 1 FEWER (0 auto, 89 hand); failing: 21 FIXABLE, 15 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 841101 | MHD Velké Meziříčí | 60 | Velké Meziříčí, Průmyslová II → Průmyslová II | EMPTY | hand | 13:41(-) 14:41 | 13:46 14:11 14:41 | FIXABLE: every 90 0:16 0:41 (3 exact over the day) |
| 846120 | MHD Bystřice nad Pernštejnem | 60 | Bystřice nad Pernštejnem, Domanínek → Výrobní | EMPTY | hand | 13:12(-) 14:12(-) | 13:07 13:57 14:47 | FIXABLE: every 480 5:07 5:57 6:47 (6 exact over the day) |
| 846120 | MHD Bystřice nad Pernštejnem | 60 | Bystřice nad Pernštejnem, Výrobní → Domanínek | EMPTY | hand | 13:27(-) 14:27 | 13:37 14:27 | FIXABLE: every 120 0:27 1:37 (8 exact over the day) |
| 102 | 102 | 480 | Velké Meziříčí, autobusové nádraží → Hodov | EMPTY | hand | 12:15 14:35 15:53(-) 17:35 | 12:15 14:35 15:35 17:35 | FIXABLE: every 480 1:35 4:15 6:35 7:35 (4 exact over the day) |
| 102 | 102 | 480 | Hodov → autobusové nádraží | EMPTY | hand | 12:58 15:13 16:48 18:14(-) | 12:58 15:13 16:48 | FIXABLE: every 480 0:48 4:58 7:13 (4 exact over the day) |
| 104 | 104 | 120 | Velké Meziříčí, autobusové nádraží → Radostín nad Oslavou | EMPTY | hand | 14:12(-) | 14:32 | FIXABLE: every 480 6:32 (1 exact over the day) |
| 104 | 104 | 120 | Radostín nad Oslavou → autobusové nádraží | EMPTY | hand | 15:03(-) | 15:07 | FIXABLE: every 480 7:07 (1 exact over the day) |
| 107 | 107 Nová Zhoř | 480 | Velké Meziříčí, autobusové nádraží → náměstí | FEWER | hand | 15:05 | 14:05 15:05 16:05 18:05 | FIXABLE: every 480 0:05 2:05 6:05 7:05 (4 exact over the day) |
| 108 | 108 | 120 | Velké Meziříčí, autobusové nádraží → autobusové nádraží | EMPTY | hand | 17:15(-) |  | IRREGULAR |
| 113 | 113 | 90 | Křoví, II → Baliny | EMPTY | hand | 15:31(-) 17:01(-) | 15:36 16:31 | FIXABLE: every 240 0:31 3:36 (3 exact over the day) |
| 115 | 115 | 480 | Bystřice nad Pernštejnem, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:15 14:20(-) 17:01 | 12:15 14:13 17:01 | FIXABLE: every 480 1:01 4:15 6:13 (3 exact over the day) |
| 115 | 115 Dobrá Voda | 480 | Dobrá Voda → autobusové nádraží | EMPTY | hand | 12:41 14:50(-) | 12:41 | FIXABLE: every 480 4:41 (2 exact over the day) |
| 111 | 111 + 112 | 240 | Křižanov [ZR], železniční stanice → náměstí | EMPTY | hand | 13:57(-) | 13:48 15:06 | FIXABLE: every 480 5:48 7:06 (2 exact over the day) |
| 112 | 112 Osová Bítýška | 480 | Křižanov [ZR], železniční stanice → náměstí | EMPTY | hand | 19:10(-) | 15:06 | FIXABLE: every 480 7:06 (1 exact over the day) |
| 116 | 116 | 480 | Bory, Cyrilov → náměstí | EMPTY | hand | 12:59(-) 14:01 18:42(-) | 12:54 13:59 | FIXABLE: every 480 4:54 5:59 (2 exact over the day) |
| 116 | 116 Ostrov | 480 | Křižanov [ZR], železniční stanice → Ostrov nad Oslavou | EMPTY | hand | 16:24 19:29(-) | 15:29 16:24 | FIXABLE: every 480 0:24 7:29 (2 exact over the day) |
| 124 | 124 | 120 | Olešnice, náměstí → autobusové nádraží | EMPTY | hand | 17:13(-) | 17:17 | FIXABLE: every 480 1:17 (2 exact over the day) |
| 124 | 124 + 122 | 120 | Bystřice nad Pernštejnem, autobusové nádraží → Prosetín | EMPTY | hand | 17:02(-) |  | IRREGULAR |
| 124 | 124 + 122 | 120 | Prosetín → škola | EMPTY | hand | 17:26(-) |  | IRREGULAR |
| 124 | 124 + 122 | 120 | Nedvědice, železniční stanice → autobusové nádraží | EMPTY | hand | 16:09(-) |  | IRREGULAR |
| 122 | 122 | 120 | Nedvědice, železniční stanice → rozcestí k Dalečínu | EMPTY | hand | 17:05(-) |  | IRREGULAR |
| 122 | 122 | 120 | Vír, rozcestí k Dalečínu → železniční stanice | EMPTY | hand | 16:17(-) | 17:21 | FIXABLE: every 240 1:21 (3 exact over the day) |
| 122 | 122 Dalečín | 120 | Dalečín, náves → železniční stanice | EMPTY | hand | 17:07(-) | 15:33 | FIXABLE: every 480 7:33 (1 exact over the day) |
| 125 | 125 + 121 | 120 | Sejřek, Bor → u zdravotního střediska | EMPTY | hand | 17:22(-) |  | IRREGULAR |
| 125 | 125 + 121 | 120 | Bystřice nad Pernštejnem, autobusové nádraží → železniční stanice | EMPTY | hand | 16:06(-) |  | IRREGULAR |
| 126 | 126 | 120 | Radkov [ZR] → autobusové nádraží | EMPTY | hand | 17:06(-) |  | IRREGULAR |
| 126 | 126 Moravec | 120 | Bystřice nad Pernštejnem, autobusové nádraží → Moravec | EMPTY | hand | 17:05(-) |  | IRREGULAR |
| 126 | 126 Moravec | 120 | Moravec → autobusové nádraží | EMPTY | hand | 15:54(-) |  | IRREGULAR |
| 128 | 128 | 120 | Bystřice nad Pernštejnem, autobusové nádraží → Vojtěchov | EMPTY | hand | 17:03(-) |  | IRREGULAR |
| 128 | 128 | 120 | Lísek, Vojtěchov → železniční stanice | EMPTY | hand | 17:23(-) |  | IRREGULAR |
| 129 | 129 | 120 | Bystřice nad Pernštejnem, autobusové nádraží → GAMA | EMPTY | hand | 17:04(-) |  | IRREGULAR |
| 131 | 131 + 132 | 120 | Rovečné → Bolešín | EMPTY | hand | 17:12(-) |  | IRREGULAR |
| 131 | 131 + 132 | 120 | Věstín, Bolešín → Rovečné | EMPTY | hand | 17:23(-) |  | IRREGULAR |
| 131 | 131 + 132 | 120 | Rovečné → Výrobní | EMPTY | hand | 15:35(-) | 15:30 | FIXABLE: every 180 0:30 (2 exact over the day) |
| 131 | 131 Olešnice | 120 | Olešnice, náměstí → autobusové nádraží | EMPTY | hand | 16:30(-) | 16:15 | FIXABLE: every 90 1:15 (3 exact over the day) |
| 334 | 334 | 60 | Bystřice nad Pernštejnem, autobusové nádraží → železniční stanice | EMPTY | hand | 16:05 17:05(-) | 16:05 | FIXABLE: every 120 0:05 (7 exact over the day) |

# Step 4 audit, ODIS regional sheets

Timed legs: 110; ok 76, EMPTY 20, MORE 0, FEWER 14; failing legs FIXABLE 31, IRREGULAR 3. (-) = window slot without a real departure within 3 min.

## zdarsko: 110 timed legs, 76 ok, 20 EMPTY, 0 MORE, 14 FEWER (0 auto, 110 hand); failing: 31 FIXABLE, 3 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 136 | 136 nemocnice | 120 | Žďár nad Sázavou, autobusové nádraží → Zubří | EMPTY | hand | 13:22(-) | 13:16 | FIXABLE: every 480 5:16 (1 exact over the day) |
| 136 | 136 nemocnice | 120 | Zubří → autobusové nádraží | EMPTY | hand | 14:02(-) | 13:56 | FIXABLE: every 480 5:56 (2 exact over the day) |
| 110 | 110 Křižanov | 480 | Žďár nad Sázavou, autobusové nádraží → Dolní Bobrová | FEWER | hand | 13:18 | 12:38 13:18 14:38 | FIXABLE: every 480 4:38 5:18 6:38 (3 exact over the day) |
| 110 | 110 Křižanov | 480 | Bobrová, Dolní Bobrová → autobusové nádraží | FEWER | hand | 13:51 | 12:51 13:51 14:51 15:51 16:51 18:51 | FIXABLE: every 360 0:51 1:51 2:51 3:51 4:51 (8 exact over the day) |
| 110 | 110 Křižanov | 480 | Žďár nad Sázavou, autobusové nádraží → náměstí | FEWER | hand | 15:38 | 12:38 14:38 15:38 16:38 18:38 | FIXABLE: every 240 0:38 2:38 3:38 (7 exact over the day) |
| 110 | 110 Křižanov | 480 | Křižanov, náměstí → autobusové nádraží | EMPTY | hand | 17:31(-) | 12:31 14:31 15:31 16:31 18:31 | FIXABLE: every 240 0:31 2:31 3:31 (8 exact over the day) |
| 110 | 110 Hodíškov | 480 | Žďár nad Sázavou, autobusové nádraží → Hodíškov | FEWER | hand | 13:58 | 12:38 13:18 13:58 14:38 15:38 16:38 18:38 | FIXABLE: every 480 0:38 2:38 4:38 5:18 5:58 6:38 7:38 (9 exact over the day) |
| 110 | 110 Hodíškov | 480 | Hodíškov → autobusové nádraží | FEWER | hand | 14:16 | 13:06 14:16 15:06 17:06 19:06 | FIXABLE: every 240 1:06 2:16 3:06 (7 exact over the day) |
| 110 | 110 Brno | 480 | Žďár nad Sázavou, autobusové nádraží → ÚAN Zvonařka | FEWER | hand | 17:38 | 15:38 16:38 17:38 18:38 | FIXABLE: every 480 0:38 1:38 2:38 7:38 (6 exact over the day) |
| 119 | 119 Moravec | 480 | Žďár nad Sázavou, autobusové nádraží → Jámy | FEWER | hand | 13:22 | 12:42 13:22 14:02 14:42 15:42 16:42 18:42 | FIXABLE: every 360 0:42 1:22 2:02 2:42 3:42 4:42 (8 exact over the day) |
| 119 | 119 Moravec | 480 | Jámy → autobusové nádraží | FEWER | hand | 13:40 | 13:05 13:40 14:05 14:35 16:05 18:05 | FIXABLE: every 480 0:05 2:05 5:05 5:40 6:05 6:35 (7 exact over the day) |
| 139 | 139 + 119 + 118 | 480 | Bobrová, Dolní Bobrová → autobusové nádraží | FEWER | hand | 14:12 | 12:42 13:32 14:12 15:32 17:42 | FIXABLE: every 480 1:42 4:42 5:32 6:12 7:32 (6 exact over the day) |
| 139 | 139 + 119 + 118 | 480 | Žďár nad Sázavou, autobusové nádraží → Radešínská Svratka | FEWER | hand | 15:42 | 12:42 14:02 14:42 15:42 16:42 18:42 | FIXABLE: every 360 0:42 2:02 2:42 3:42 4:42 (7 exact over the day) |
| 139 | 139 | 480 | Bobrová, Dolní Bobrová → centrum | EMPTY | hand | 12:35 15:20 17:30(-) | 12:35 15:20 | FIXABLE: every 480 4:35 7:20 (2 exact over the day) |
| 118 | 118 | 480 | Bohdalec → centrum | EMPTY | hand | 14:21(-) 15:46(-) 19:04(-) | 15:40 | FIXABLE: every 480 7:40 (1 exact over the day) |
| 145 | 145 | 120 | Nové Město na Moravě, nemocnice → autobusové nádraží | EMPTY | hand | 16:42(-) |  | IRREGULAR |
| 135 | 135 Odranec | 480 | Nové Město na Moravě, centrum → Odranec | FEWER | hand | 13:00 | 13:00 14:05 15:05 16:05 18:03 | FIXABLE: every 480 0:05 2:03 5:00 6:05 7:05 (5 exact over the day) |
| 144 | 144 | 90 | Nové Město na Moravě, Dopravní terminál → u Peňázů | EMPTY | hand | 13:30 15:00(-) | 13:30 14:30 | FIXABLE: every 60 :30 (5 exact over the day) |
| 143 | 143 Sněžné | 480 | Sněžné, hotel Záložna → Spělkov | FEWER | hand | 12:09 | 12:09 13:39 15:29 17:29 | FIXABLE: every 480 1:29 4:09 5:39 7:29 (4 exact over the day) |
| 143 | 143 Sněžné | 480 | Spělkov → hotel Záložna | EMPTY | hand | 15:15(-) | 12:21 | FIXABLE: every 480 4:21 (1 exact over the day) |
| 157 | 157 | 80 | Žďár nad Sázavou, autobusové nádraží → Bechyňovo náměstí | EMPTY | hand | 14:29(-) 15:49(-) | 14:15 14:40 15:40 | FIXABLE: every 120 0:15 0:40 1:40 (9 exact over the day) |
| 157 | 157 | 80 | Přibyslav, Bechyňovo náměstí → autobusové nádraží | EMPTY | hand | 15:11(-) | 15:30 | FIXABLE: every 120 1:30 (2 exact over the day) |
| 158 | 158 | 80 | Žďár nad Sázavou, autobusové nádraží → Bechyňovo náměstí | EMPTY | hand | 16:30(-) | 16:43 | FIXABLE: every 120 0:43 (6 exact over the day) |
| 158 | 158 | 80 | Přibyslav, Bechyňovo náměstí → autobusové nádraží | EMPTY | hand | 16:08(-) 17:28(-) | 16:21 | FIXABLE: every 120 0:21 (3 exact over the day) |
| 158 | 158 Pořežín | 480 | Velká Losenice, Pořežín → autobusové nádraží | EMPTY | hand | 15:59(-) |  | IRREGULAR |
| 154 | 154 + 156 | 480 | Žďár nad Sázavou, autobusové nádraží → Nové Veselí | FEWER | hand | 13:00 | 13:00 14:50 16:20 18:20 | FIXABLE: every 480 0:20 2:20 5:00 6:50 (4 exact over the day) |
| 154 | 154 + 156 | 480 | Nové Veselí → autobusové nádraží | FEWER | hand | 13:55 | 13:55 14:59 18:29 | FIXABLE: every 480 2:29 5:55 6:59 (3 exact over the day) |
| 156 | 156 | 160 | Žďár nad Sázavou, autobusové nádraží → Kotlasy | EMPTY | hand | 15:05(-) | 14:50 | FIXABLE: every 480 6:50 (1 exact over the day) |
| 156 | 156 | 160 | Kotlasy → autobusové nádraží | EMPTY | hand | 15:26(-) | 15:11 | FIXABLE: every 480 7:11 (1 exact over the day) |
| 180 | 180 | 80 | Žďár nad Sázavou, autobusové nádraží → autobusové nádraží | EMPTY | hand | 16:05(-) 17:25(-) | 15:42 | FIXABLE: every 120 1:42 (7 exact over the day) |
| 180 | 180 | 80 | Jihlava, autobusové nádraží → autobusové nádraží | EMPTY | hand | 16:16(-) | 16:11 17:11 | FIXABLE: every 60 :11 (10 exact over the day) |
| 200 | 200 | 60 | Žďár nad Sázavou, autobusové nádraží → autobusové nádraží | EMPTY | hand | 15:32(-) 16:32(-) | 16:28 17:28 | FIXABLE: every 60 :28 (13 exact over the day) |
| 845006 | MHD Žďár 6 | 480 | Žďár nad Sázavou, Tokoz → autobusové nádraží | EMPTY | hand | 13:55 16:44(-) | 13:55 14:50 | FIXABLE: every 480 5:55 6:50 (2 exact over the day) |
| 843168 | Coach 843168 | 480 | Žďár nad Sázavou, autobusové nádraží → Terminál HD | EMPTY | hand | 13:50(-) |  | IRREGULAR |

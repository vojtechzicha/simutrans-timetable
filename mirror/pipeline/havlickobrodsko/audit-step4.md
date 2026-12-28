# Step 4 audit, ODIS regional sheets

Timed legs: 154; ok 105, EMPTY 42, MORE 0, FEWER 7; failing legs FIXABLE 42, IRREGULAR 7. (-) = window slot without a real departure within 3 min.

## havlickobrodsko: 154 timed legs, 105 ok, 42 EMPTY, 0 MORE, 7 FEWER (0 auto, 154 hand); failing: 42 FIXABLE, 7 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 191 | 191 | 120 | Boňkov → Dopravní terminál | EMPTY | hand | 17:06(-) |  | IRREGULAR |
| 192 | 192 | 90 | Havlíčkův Brod, Dopravní terminál → náměstí | EMPTY | hand | 16:43(-) | 16:13 | FIXABLE: every 120 0:13 (6 exact over the day) |
| 192 | 192 | 90 | Větrný Jeníkov, náměstí → Dopravní terminál | EMPTY | hand | 16:01(-) | 16:05 17:05 | FIXABLE: every 60 :05 (9 exact over the day) |
| 193 | 193 + 195 | 480 | Jihlava, autobusové nádraží → Smilov | FEWER | hand | 15:34 | 13:34 14:34 15:34 17:02 18:34 | FIXABLE: every 480 1:02 2:34 5:34 6:34 7:34 (5 exact over the day) |
| 193 | 193 + 195 | 480 | Štoky, Smilov → autobusové nádraží | FEWER | hand | 16:00 | 13:11 15:16 16:00 17:16 | FIXABLE: every 480 0:00 1:16 5:11 7:16 (5 exact over the day) |
| 210 | 210 | 80 | Havlíčkův Brod, Dopravní terminál → autobusová stanice | EMPTY | hand | 16:01(-) 17:21(-) | 16:11 17:11 | FIXABLE: every 60 :11 (9 exact over the day) |
| 210 | 210 | 80 | Polná, autobusová stanice → Dopravní terminál | EMPTY | hand | 16:46(-) | 16:16 | FIXABLE: every 120 0:16 (6 exact over the day) |
| 211 | 211 | 80 | Havlíčkův Brod, Stavební škola → železniční stanice | EMPTY | hand | 16:12(-) | 16:08 17:08 | FIXABLE: every 60 :08 (9 exact over the day) |
| 211 | 211 | 80 | Přibyslav [HB], železniční stanice → Stavební škola | EMPTY | hand | 15:38(-) 16:58(-) |  | IRREGULAR |
| 212 | 212 | 80 | Havlíčkův Brod, Dopravní terminál → železniční stanice | EMPTY | hand | 15:36(-) 16:56(-) | 15:32 16:32 | FIXABLE: every 60 :32 (6 exact over the day) |
| 212 | 212 | 80 | Přibyslav [HB], železniční stanice → Dopravní terminál | EMPTY | hand | 16:16(-) | 15:52 | FIXABLE: every 120 1:52 (5 exact over the day) |
| 213 | 213 | 90 | Chotěboř, náměstí TGM → Havlíčkova Borová | EMPTY | hand | 14:03(-) 15:33 | 14:33 15:33 | FIXABLE: every 60 :33 (5 exact over the day) |
| 214 | 214 + 215 | 120 | Havlíčkova Borová → Dopravní terminál | EMPTY | hand | 17:10(-) |  | IRREGULAR |
| 223 | 223 | 90 | Přibyslav [HB], železniční stanice → náměstí TGM | EMPTY | hand | 13:52 15:22(-) | 13:52 14:52 | FIXABLE: every 60 :52 (3 exact over the day) |
| 220 | 220 | 80 | Havlíčkův Brod, Dopravní terminál → železniční stanice | EMPTY | hand | 15:32(-) 16:52(-) | 16:10 17:10 | FIXABLE: every 60 :10 (9 exact over the day) |
| 222 | 222 | 120 | Chotěboř, železniční stanice → Dopravní terminál | EMPTY | hand | 15:40(-) | 17:15 | FIXABLE: every 480 1:15 (1 exact over the day) |
| 224 | 224 | 120 | Habry, autobusová stanice → železniční stanice | EMPTY | hand | 17:08(-) | 16:52 | FIXABLE: every 120 0:52 (5 exact over the day) |
| 225 | 225 | 60 | Habry, autobusová stanice → Dopravní terminál | EMPTY | hand | 14:11(-) 15:11 | 13:51 15:11 | FIXABLE: every 120 1:11 1:51 (7 exact over the day) |
| 225 | 225 Jilem | 480 | Havlíčkův Brod, Dopravní terminál → Jilem [HB] | EMPTY | hand | 13:33 15:33(-) | 13:33 | FIXABLE: every 480 5:33 (1 exact over the day) |
| 225 | 225 Jilem | 480 | Jilem [HB] → Dopravní terminál | EMPTY | hand | 14:16 16:16(-) | 14:16 | FIXABLE: every 480 6:16 (1 exact over the day) |
| 172 | 172 | 90 | Golčův Jeníkov, železniční zastávka → autobusová stanice | EMPTY | hand | 15:30 17:00(-) | 15:30 16:30 | FIXABLE: every 60 :30 (7 exact over the day) |
| 170 | 170 | 80 | Chotěboř, železniční stanice → železniční zastávka | EMPTY | hand | 16:33(-) | 15:53 16:53 | FIXABLE: every 60 :53 (9 exact over the day) |
| 170 | 170 | 80 | Golčův Jeníkov, železniční zastávka → železniční stanice | EMPTY | hand | 15:55(-) 17:15(-) | 15:30 16:30 | FIXABLE: every 60 :30 (7 exact over the day) |
| 171 | 173 + 171 | 120 | Golčův Jeníkov, náměstí TGM → náměstí TGM | EMPTY | hand | 17:00(-) |  | IRREGULAR |
| 171 | 173 + 171 | 120 | Golčův Jeníkov, náměstí TGM → autobusová stanice | EMPTY | hand | 17:27(-) |  | IRREGULAR |
| 171 | 173 + 171 | 120 | Třemošnice, autobusová stanice → náměstí TGM | EMPTY | hand | 16:11(-) | 16:01 | FIXABLE: every 120 0:01 (2 exact over the day) |
| 160 | 160 Ždírec | 120 | Žďár nad Sázavou, autobusové nádraží → železniční stanice | FEWER | hand | 13:45 | 13:45 14:15 14:45 | FIXABLE: every 120 0:15 0:45 1:45 (10 exact over the day) |
| 160 | 160 Ždírec | 120 | Ždírec nad Doubravou, železniční stanice → autobusové nádraží | EMPTY | hand | 15:02(-) | 14:34 | FIXABLE: every 120 0:34 (7 exact over the day) |
| 160 | 160 Radostín | 480 | Žďár nad Sázavou, autobusové nádraží → železniční stanice | FEWER | hand | 14:17 | 12:45 14:15 14:45 15:45 16:45 17:45 19:45 | FIXABLE: every 480 0:45 1:45 3:45 4:45 6:15 6:45 7:45 (9 exact over the day) |
| 161 | 161 | 120 | Přibyslav [HB], železniční stanice → železniční stanice | EMPTY | hand | 16:11(-) | 16:05 | FIXABLE: every 480 0:05 (1 exact over the day) |
| 161 | 161 Radostín | 480 | Radostín [ZR] → železniční stanice | EMPTY | hand | 15:22 17:24(-) | 15:22 | FIXABLE: every 480 7:22 (1 exact over the day) |
| 162 | 162 | 120 | Ždírec nad Doubravou, železniční stanice → náměstí TGM | EMPTY | hand | 14:45(-) | 13:37 14:57 | FIXABLE: every 80 0:17 (3 exact over the day) |
| 757 | 757 | 120 | Hlinsko, nádraží → Hluboká | EMPTY | hand | 14:32(-) | 14:05 14:50 | FIXABLE: every 480 6:05 6:50 (2 exact over the day) |
| 757 | 757 | 120 | Krucemburk, Hluboká → nádraží | EMPTY | hand | 15:17(-) | 15:25 | FIXABLE: every 480 7:25 (1 exact over the day) |
| 232 | 232 | 120 | Číhošť → železniční stanice | EMPTY | hand | 15:35(-) | 15:40 | FIXABLE: every 480 7:40 (1 exact over the day) |
| 242 | 242 | 60 | Světlá nad Sázavou, Komenského → Dopravní terminál | EMPTY | hand | 16:09 17:09(-) | 16:09 | FIXABLE: every 120 0:09 (3 exact over the day) |
| 244 | 244 | 480 | Lučice, II → Olešnice | EMPTY | hand | 12:42 15:23(-) | 12:42 | FIXABLE: every 480 4:42 (1 exact over the day) |
| 246 | 246 | 80 | Světlá nad Sázavou, železniční stanice → železniční stanice | EMPTY | hand | 15:38(-) 16:58(-) | 15:55 17:05 | FIXABLE: every 160 1:05 2:35 (3 exact over the day) |
| 248 | 248 | 120 | Ledeč nad Sázavou, Husovo náměstí → železniční stanice | EMPTY | hand | 15:44(-) | 15:36 | FIXABLE: every 120 1:36 (2 exact over the day) |
| 255 | 255 Jihlava | 480 | Humpolec, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:10(-) 14:10 | 14:10 | FIXABLE: every 480 6:10 (1 exact over the day) |
| 251 | 251 | 120 | Humpolec, autobusové nádraží → Mikulášov | EMPTY | hand | 16:24(-) | 16:13 | FIXABLE: every 480 0:13 (2 exact over the day) |
| 251 | 251 | 120 | Herálec, Mikulášov → autobusové nádraží | EMPTY | hand | 17:09(-) |  | IRREGULAR |
| 605003 | MHD Havlíčkův Brod 3 | 80 | Havlíčkův Brod, Dopravní terminál → Vršovice | EMPTY | hand | 16:17(-) | 15:47 16:50 | FIXABLE: every 480 0:50 7:47 (2 exact over the day) |
| 605003 | MHD Havlíčkův Brod 3 | 80 | Havlíčkův Brod, Vršovice → Dopravní terminál | EMPTY | hand | 16:33(-) |  | IRREGULAR |
| 605005 | MHD Havlíčkův Brod 5 | 480 | Havlíčkův Brod, Dopravní terminál → Mírovka | FEWER | hand | 14:32 18:03 | 14:32 15:10 17:07 18:03 | FIXABLE: every 480 1:07 2:03 6:32 7:10 (4 exact over the day) |
| 605005 | MHD Havlíčkův Brod 5 | 480 | Havlíčkův Brod, Mírovka → Dopravní terminál | EMPTY | hand | 14:45 18:46(-) | 14:45 | FIXABLE: every 480 6:45 (1 exact over the day) |
| 605005 | MHD Havlíčkův Brod 5 Průmyslová | 480 | Havlíčkův Brod, Dopravní terminál → Futaba | FEWER | hand | 13:57 15:10 17:07 | 13:57 14:32 15:10 17:07 18:03 | FIXABLE: every 480 1:07 2:03 5:57 6:32 7:10 (5 exact over the day) |
| 605005 | MHD Havlíčkův Brod 5 Průmyslová | 480 | Havlíčkův Brod, Futaba → Dopravní terminál | EMPTY | hand | 14:06(-) 15:20 17:16 | 14:49 15:20 17:16 18:50 | FIXABLE: every 480 1:16 2:50 6:49 7:20 (4 exact over the day) |
| 169 | MHD Chotěboř 169 | 60 | Chotěboř, železniční stanice → železniční stanice | FEWER | hand | 13:35 14:35 | 13:20 13:35 14:35 14:35 | FIXABLE: every 120 0:35 1:20 1:35 (17 exact over the day) |

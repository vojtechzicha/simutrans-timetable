# Step 4 audit, ODIS regional sheets

Timed legs: 117; ok 62, EMPTY 48, MORE 0, FEWER 7; failing legs FIXABLE 51, IRREGULAR 4. (-) = window slot without a real departure within 3 min.

## semilsko: 117 timed legs, 62 ok, 48 EMPTY, 0 MORE, 7 FEWER (0 auto, 117 hand); failing: 51 FIXABLE, 4 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 301 | 301 | 480 | Kacanovy, Kulturní dům → Terminál u železniční stanice | EMPTY | hand | 13:28 14:58 15:58 18:06(-) | 13:28 14:58 15:58 | FIXABLE: every 480 5:28 6:58 7:58 (4 exact over the day) |
| 310 | 310 | 60 | Ohrazenice, Pyrám → Pyrám | EMPTY | hand | 16:23(-) 17:23(-) |  | IRREGULAR |
| 311 | 311 | 480 | Turnov, nemocnice → Bukovina | EMPTY | hand | 13:31(-) 14:38 15:45(-) 19:35(-) | 13:35 14:35 15:35 | FIXABLE: every 360 2:35 3:35 (3 exact over the day) |
| 311 | 311 | 480 | Turnov, Bukovina → nemocnice | EMPTY | hand | 12:10 14:03(-) 15:10 16:17(-) | 12:10 15:07 | FIXABLE: every 480 4:10 7:07 (2 exact over the day) |
| 350 | 350 | 480 | Jičín, autobusová stanice → autobusové nádraží | EMPTY | hand | 12:25(-) 14:40 16:37 | 14:40 16:37 | FIXABLE: every 480 0:37 6:40 (2 exact over the day) |
| 546 | 546 | 480 | Semily, Terminál → Valdštejnsko | EMPTY | hand | 13:07 18:26(-) | 13:07 | FIXABLE: every 480 5:07 (1 exact over the day) |
| 546 | 546 | 480 | Turnov, Valdštejnsko → Terminál | EMPTY | hand | 14:50 19:33(-) | 14:50 | FIXABLE: every 480 6:50 (1 exact over the day) |
| 355 | 355 | 60 | Vyskeř → Na Lukách | EMPTY | hand | 16:05(-) 17:05(-) | 16:00 17:00 | FIXABLE: every 60 :00 (8 exact over the day) |
| 364 | 364 | 90 | Turnov, Na Lukách → obec | EMPTY | hand | 12:20(-) 13:50 15:20(-) 16:50(-) 18:20(-) 19:50(-) | 13:15 13:50 15:05 15:40 18:35 | FIXABLE: every 480 2:35 5:15 5:50 7:05 7:40 (6 exact over the day) |
| 364 | 364 | 90 | Svijany, obec → Na Lukách | EMPTY | hand | 13:10(-) 14:40 16:10(-) 17:40(-) 19:10(-) | 14:40 15:35 16:05 | FIXABLE: every 480 0:05 6:40 7:35 (3 exact over the day) |
| 365 | 365 | 480 | Turnov, Na Lukách → náměstí | EMPTY | hand | 14:25 17:35 19:35(-) | 14:25 17:35 | FIXABLE: every 360 2:25 5:35 (3 exact over the day) |
| 365 | 365 | 480 | Sobotka, náměstí → Na Lukách | EMPTY | hand | 13:10 16:10 18:30(-) | 13:10 16:10 | FIXABLE: every 480 0:10 5:10 (2 exact over the day) |
| 501 | 501 Pohoří | 60 | Semily, Terminál → autobusová stanice | EMPTY | hand | 15:03 16:03(-) | 15:03 | FIXABLE: every 90 0:03 (3 exact over the day) |
| 501 | 501 Pohoří | 60 | Jičín, autobusová stanice → Terminál | EMPTY | hand | 15:04 16:04(-) | 15:04 | FIXABLE: every 120 1:04 (2 exact over the day) |
| 502 | 502 | 480 | Semily, Terminál → autobusová stanice | EMPTY | hand | 14:15(-) 19:30(-) |  | IRREGULAR |
| 543 | 541 + 543 | 480 | Semily, Terminál → na Špici | FEWER | hand | 13:48 | 13:48 15:35 17:33 | FIXABLE: every 360 3:35 5:33 (3 exact over the day) |
| 543 | 541 + 543 | 480 | Mírová pod Kozákovem, Loktuše, na Špici → Luční | FEWER | hand | 14:19 | 14:18 16:01 18:03 | FIXABLE: every 480 0:01 2:03 6:18 (3 exact over the day) |
| 505 | 505 | 480 | Semily, Spálov → Řeky | EMPTY | hand | 13:57 15:31 16:51(-) | 13:57 15:30 | FIXABLE: every 480 5:57 7:30 (2 exact over the day) |
| 505 | 505 Benešov | 480 | Semily, Řeky → škola | EMPTY | hand | 14:37 15:52 17:23 19:53(-) | 14:37 15:52 17:23 | FIXABLE: every 360 2:37 3:52 5:23 (3 exact over the day) |
| 505 | 505 Benešov | 480 | Benešov u Semil, škola → Řeky | EMPTY | hand | 12:16(-) 15:00 16:18 17:44(-) | 12:11 15:00 16:18 | FIXABLE: every 480 0:18 4:11 7:00 (3 exact over the day) |
| 861 | 861 | 60 | Semily, Terminál → sokolovna | EMPTY | hand | 15:35(-) 16:35 | 16:35 | FIXABLE: every 120 0:35 (4 exact over the day) |
| 861 | 861 | 60 | Železný Brod, sokolovna → Terminál | EMPTY | hand | 16:00 17:00(-) | 16:00 17:15 | FIXABLE: every 180 1:00 2:15 (4 exact over the day) |
| 862 | 862 | 480 | Turnov, Terminál u železniční stanice → sokolovna | EMPTY | hand | 13:05 14:40 16:10 17:31(-) | 13:05 14:40 16:10 | FIXABLE: every 480 0:10 5:05 6:40 (3 exact over the day) |
| 864 | 864 | 120 | Turnov, Terminál u železniční stanice → sokolovna | EMPTY | hand | 12:45 14:45 16:45(-) 18:45(-) | 12:45 14:45 16:40 18:40 | FIXABLE: every 480 0:40 2:40 4:45 6:45 (4 exact over the day) |
| 864 | 864 | 120 | Železný Brod, sokolovna → Terminál u železniční stanice | EMPTY | hand | 13:55(-) 15:55 17:55 19:55(-) | 13:40 15:55 17:55 | FIXABLE: every 480 1:55 5:40 7:55 (3 exact over the day) |
| 951 | 951 | 60 | Jablonec nad Jizerou, náměstí → Terminál | EMPTY | hand | 15:35 16:35(-) | 15:35 | FIXABLE: every 120 1:35 (4 exact over the day) |
| 953 | 953 | 120 | Tanvald, Terminál u železniční stanice → autobusové nádraží | EMPTY | hand | 13:06 15:06 17:06 19:06(-) | 13:06 15:06 16:06 17:06 18:06 | FIXABLE: every 360 0:06 3:06 4:06 5:06 (5 exact over the day) |
| 953 | 953 | 120 | Jilemnice, autobusové nádraží → Terminál u železniční stanice | EMPTY | hand | 12:45(-) 14:45 16:45(-) 18:45(-) | 12:53 14:45 16:50 | FIXABLE: every 480 0:50 4:53 6:45 (3 exact over the day) |
| 953 | 953 | 120 | Tanvald, Terminál u železniční stanice → autobusové nádraží | EMPTY | hand | 12:06(-) 14:06 16:06(-) 18:06(-) | 14:06 | FIXABLE: every 480 6:06 (1 exact over the day) |
| 953 | 953 | 120 | Jilemnice, autobusové nádraží → Terminál u železniční stanice | EMPTY | hand | 13:45(-) 15:45 17:45(-) 19:45(-) | 15:45 | FIXABLE: every 480 7:45 (1 exact over the day) |
| 960 | 960 | 120 | Liberec, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:05 15:05(-) 17:05(-) 19:05(-) | 13:05 15:00 17:10 19:10 | FIXABLE: every 480 1:10 3:10 5:05 7:00 (6 exact over the day) |
| 960 | 960 | 120 | Jilemnice, autobusové nádraží → autobusové nádraží | FEWER | hand | 12:47 14:47 16:47 18:47 | 12:47 13:47 14:47 15:48 16:48 17:50 18:48 | FIXABLE: every 360 0:48 1:47 2:47 3:48 4:48 5:50 (9 exact over the day) |
| 960 | 960 Vrchlabí | 120 | Liberec, autobusové nádraží → autobusová stanice | EMPTY | hand | 12:00(-) 14:00 16:00(-) 18:00(-) | 14:00 | FIXABLE: every 480 6:00 (1 exact over the day) |
| 960 | 960 Vrchlabí | 120 | Vrchlabí, autobusová stanice → autobusové nádraží | EMPTY | hand | 13:30(-) 15:30 17:30(-) 19:30(-) | 15:30 | FIXABLE: every 288 1:06 (1 exact over the day) |
| 900 | 900 Jablonec | 120 | Jablonec nad Nisou, autobusové nádraží → Černý Most | EMPTY | hand | 13:20 15:20 17:20 19:20(-) | 13:20 15:20 17:20 | FIXABLE: every 480 1:20 5:20 7:20 (4 exact over the day) |
| 900 | 900 Jablonec | 120 | Praha, Černý Most → autobusové nádraží | EMPTY | hand | 13:30 15:30 17:30 19:30(-) | 13:30 15:30 17:00 17:30 19:25 | FIXABLE: every 360 1:25 3:30 5:00 5:30 (6 exact over the day) |
| 940 | 940 | 480 | Jilemnice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:40(-) |  | IRREGULAR |
| 941 | 941 | 120 | Vrchlabí, autobusová stanice → Horní Rokytnice | EMPTY | hand | 13:54 15:54 17:54 19:54(-) | 13:55 15:55 17:55 | FIXABLE: every 480 1:55 5:55 7:55 (6 exact over the day) |
| 944 | 944 | 480 | Paseky nad Jizerou, střed → Horní Rokytnice | EMPTY | hand | 14:09 17:44(-) | 14:07 17:35 | FIXABLE: every 360 2:07 5:35 (2 exact over the day) |
| 946 | 946 | 480 | Jilemnice, autobusové nádraží → autobusové nádraží | FEWER | hand | 12:38 14:38 16:38 | 12:38 13:43 14:38 15:43 16:38 17:23 | FIXABLE: every 480 0:38 1:23 4:38 5:43 6:38 7:43 (6 exact over the day) |
| 946 | 946 | 480 | Jilemnice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:43 15:43 17:28(-) | 12:38 13:43 14:38 15:43 16:38 17:23 | FIXABLE: every 480 0:38 1:23 4:38 5:43 6:38 7:43 (6 exact over the day) |
| 947 | 947 | 120 | Martinice v Krkonoších, železniční stanice → Horní Mísečky | EMPTY | hand | 13:10 15:10 17:10 19:10(-) | 13:10 15:10 17:10 | FIXABLE: every 360 3:10 5:10 (4 exact over the day) |
| 947 | 947 Jilemnice | 480 | Jilemnice, autobusové nádraží → Horní Mísečky | FEWER | hand | 14:20 | 13:20 14:20 15:20 17:20 | FIXABLE: every 360 1:20 2:20 3:20 5:20 (6 exact over the day) |
| 947 | 947 Jilemnice | 480 | Vítkovice, Horní Mísečky → autobusové nádraží | FEWER | hand | 15:30 | 12:00 14:00 15:30 16:00 18:00 | FIXABLE: every 240 0:00 2:00 3:30 (6 exact over the day) |
| 949 | 949 + 948 | 120 | Jilemnice, autobusové nádraží → autobusová stanice | EMPTY | hand | 12:40(-) 14:40 16:40 18:40(-) | 14:37 16:42 18:45 | FIXABLE: every 480 0:42 2:45 6:37 (4 exact over the day) |
| 949 | 949 + 948 | 120 | Vrchlabí, autobusová stanice → autobusové nádraží | EMPTY | hand | 12:38(-) 14:38 16:38 18:38 | 14:38 16:38 18:38 | FIXABLE: every 480 0:38 2:38 6:38 (3 exact over the day) |
| 949 | 949 + 948 | 120 | Jilemnice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:45 15:45 17:45 19:45(-) | 13:45 15:45 17:45 | FIXABLE: every 480 1:45 5:45 7:45 (3 exact over the day) |
| 963 | 963 + 966 | 120 | Vrchlabí, autobusová stanice → autobusové nádraží | EMPTY | hand | 12:55 14:55(-) 16:55 18:55(-) | 12:55 14:17 14:50 16:55 | FIXABLE: every 480 0:55 4:55 6:17 6:50 (6 exact over the day) |
| 963 | 963 + 966 | 120 | Jilemnice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:18 15:18 17:18 19:18(-) | 13:18 14:18 15:18 16:18 17:18 | FIXABLE: every 360 1:18 2:18 3:18 4:18 5:18 (7 exact over the day) |
| 966 | 966 | 480 | Jilemnice, autobusové nádraží → autobusové nádraží | FEWER | hand | 14:18 16:18 | 13:18 14:18 15:18 16:18 17:18 | FIXABLE: every 360 1:18 2:18 3:18 4:18 5:18 (7 exact over the day) |
| 966 | 966 | 480 | Lomnice nad Popelkou, autobusové nádraží → autobusové nádraží | EMPTY | hand | 15:02 17:02(-) | 12:02 14:02 15:02 16:02 18:02 | FIXABLE: every 240 0:02 2:02 3:02 (8 exact over the day) |
| 965 | 965 + 963 | 480 | Jilemnice, autobusové nádraží → Škoda Auto | EMPTY | hand | 13:10(-) |  | IRREGULAR |
| 964 | 964 Studenec | 480 | Jilemnice, autobusové nádraží → obecní úřad | EMPTY | hand | 19:57(-) | 13:03 14:57 | FIXABLE: every 480 5:03 6:57 (2 exact over the day) |
| 968 | 968 | 120 | Jilemnice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:47 14:47 16:47 18:47(-) | 12:47 14:47 16:47 | FIXABLE: every 480 0:47 4:47 6:47 (3 exact over the day) |
| 968 | 968 | 120 | Jilemnice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:48(-) 15:48 17:48 19:48(-) | 15:48 17:48 | FIXABLE: every 480 1:48 7:48 (2 exact over the day) |

# Step 4 audit, ODIS regional sheets

Timed legs: 172; ok 86, EMPTY 77, MORE 0, FEWER 9; failing legs FIXABLE 68, IRREGULAR 18. (-) = window slot without a real departure within 3 min.

## klatovsko: 172 timed legs, 86 ok, 77 EMPTY, 0 MORE, 9 FEWER (0 auto, 172 hand); failing: 68 FIXABLE, 18 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 424 | 424 Přeštice | 120 | Plzeň, Bory → náměstí | FEWER | hand | 13:50 | 13:50 14:20 14:50 15:05 15:20 | FIXABLE: every 60 :05 :20 :50 (12 exact over the day) |
| 424 | 424 Přeštice | 120 | Přeštice, náměstí → Bory | FEWER | hand | 14:10 | 13:45 14:10 14:25 15:25 15:25 | FIXABLE: every 120 0:10 0:25 1:25 1:45 (16 exact over the day) |
| 851 | 851 | 480 | Švihov, železniční stanice → obecní úřad | EMPTY | hand | 13:35 15:23(-) | 13:35 | FIXABLE: every 480 5:35 (1 exact over the day) |
| 851 | 851 | 480 | Kbel, obecní úřad → železniční stanice | EMPTY | hand | 14:24 16:15(-) | 14:24 | FIXABLE: every 480 6:24 (1 exact over the day) |
| 852 | 852 | 480 | Chudenice, náměstí → železniční stanice | EMPTY | hand | 14:28 18:15(-) | 14:28 16:18 | FIXABLE: every 480 0:18 6:28 (2 exact over the day) |
| 852 | 852 Klatovy | 480 | Chudenice, náměstí → Terminál-nádraží | FEWER | hand | 16:18 | 13:24 14:28 16:18 | FIXABLE: every 480 0:18 5:24 6:28 (3 exact over the day) |
| 853 | 853 | 120 | Klatovy, Terminál-nádraží → Přetín | EMPTY | hand | 17:15(-) |  | IRREGULAR |
| 853 | 853 | 120 | Křenice, Přetín → Terminál-nádraží | EMPTY | hand | 16:06(-) |  | IRREGULAR |
| 858 | 853 + 858 | 480 | Biřkov, kaplička → železniční stanice | FEWER | hand | 13:03 | 13:03 14:21 16:10 | FIXABLE: every 480 0:10 5:03 6:21 (3 exact over the day) |
| 854 | 854 | 480 | Klatovy, Terminál-nádraží → Bezděkov (okres Klatovy) | EMPTY | hand | 12:30(-) 15:10 17:10(-) | 15:10 | FIXABLE: every 480 7:10 (1 exact over the day) |
| 854 | 854 | 480 | Bezděkov (okres Klatovy) → Terminál-nádraží | EMPTY | hand | 12:57(-) 15:37 17:37(-) | 15:37 | FIXABLE: every 480 7:37 (1 exact over the day) |
| 855 | 855 | 480 | Klatovy, Terminál-nádraží → náměstí | EMPTY | hand | 15:05 17:05(-) 19:45(-) | 15:05 | FIXABLE: every 480 7:05 (1 exact over the day) |
| 855 | 855 | 480 | Janovice nad Úhlavou, náměstí → Terminál-nádraží | EMPTY | hand | 14:20 16:15 17:52(-) | 14:20 16:15 | FIXABLE: every 480 0:15 6:20 (2 exact over the day) |
| 940 | 940 | 480 | Kbel, Malinec → Terminál-nádraží | EMPTY | hand | 13:22(-) 15:59(-) 18:00(-) |  | IRREGULAR |
| 941 | 941 | 480 | Klatovy, Terminál-nádraží → Žinkovy | EMPTY | hand | 14:55 16:45(-) 19:50(-) | 14:55 | FIXABLE: every 480 6:55 (1 exact over the day) |
| 941 | 941 | 480 | Žinkovy → u školy | EMPTY | hand | 12:37 15:42 17:32(-) | 12:34 15:40 | FIXABLE: every 480 4:34 7:40 (2 exact over the day) |
| 941 | 941 | 480 | Měčín, u školy → Terminál-nádraží | EMPTY | hand | 13:40 15:54(-) 17:44(-) | 13:40 15:49 | FIXABLE: every 480 5:40 7:49 (2 exact over the day) |
| 942 | 942 | 480 | Klatovy, Habartice, garáž ČSAD → Terminál-nádraží | EMPTY | hand | 13:56(-) 15:58 17:23 | 15:58 17:23 | FIXABLE: every 480 1:23 7:58 (2 exact over the day) |
| 944 | 944 | 480 | Klatovy, Terminál-nádraží → náměstí | EMPTY | hand | 12:00 15:18 17:18(-) | 12:00 15:18 | FIXABLE: every 480 4:00 7:18 (2 exact over the day) |
| 944 | 944 | 480 | Plánice, náměstí → Terminál-nádraží | EMPTY | hand | 13:30(-) 16:16 18:17(-) | 16:15 | FIXABLE: every 480 0:15 (1 exact over the day) |
| 945 | 945 | 480 | Chlistov → Terminál-nádraží | EMPTY | hand | 15:30 17:23(-) | 15:30 | FIXABLE: every 480 7:30 (1 exact over the day) |
| 960 | 960 | 60 | Klatovy, Terminál-nádraží → Komenského | EMPTY | hand | 16:02 17:02(-) | 16:02 | FIXABLE: every 96 0:02 (2 exact over the day) |
| 960 | 960 | 60 | Nýrsko, Komenského → Terminál-nádraží | EMPTY | hand | 16:20 17:20(-) | 16:20 | FIXABLE: every 180 1:20 (2 exact over the day) |
| 961 | 961 | 60 | Klatovy, Terminál-nádraží → Strážov | EMPTY | hand | 15:35 16:35(-) | 15:35 16:53 | FIXABLE: every 180 0:35 1:53 (3 exact over the day) |
| 961 | 961 | 60 | Strážov → Terminál-nádraží | EMPTY | hand | 15:58(-) 16:58(-) | 16:08 | FIXABLE: every 480 0:08 (1 exact over the day) |
| 967 | 967 | 480 | Klatovy, Terminál-nádraží → náměstí | EMPTY | hand | 12:37 15:17 17:17(-) | 12:37 15:17 | FIXABLE: every 480 4:37 7:17 (2 exact over the day) |
| 967 | 967 | 480 | Janovice nad Úhlavou, náměstí → Terminál-nádraží | EMPTY | hand | 14:24 16:24 18:00(-) | 14:24 16:24 | FIXABLE: every 480 0:24 6:24 (2 exact over the day) |
| 962 | 962 | 120 | Nýrsko, Komenského → státní hranice | EMPTY | hand | 16:31(-) | 16:45 | FIXABLE: every 120 0:45 (2 exact over the day) |
| 962 | 962 | 120 | Železná Ruda, Alžbětín, státní hranice → Komenského | EMPTY | hand | 17:21(-) |  | IRREGULAR |
| 964 | 964 | 480 | Nýrsko, vlakové nádraží → vlakové nádraží | EMPTY | hand | 14:30(-) 15:08(-) 16:37(-) |  | IRREGULAR |
| 965 | 965 | 480 | Nýrsko, vlakové nádraží → Hodousice | EMPTY | hand | 13:31(-) |  | IRREGULAR |
| 965 | 965 | 480 | Nýrsko, vlakové nádraží → Hadrava | EMPTY | hand | 14:16(-) |  | IRREGULAR |
| 921 | 921 | 120 | Klatovy, Terminál-nádraží → předměstí železniční stanice | EMPTY | hand | 15:32(-) | 15:40 | FIXABLE: every 180 0:40 (2 exact over the day) |
| 921 | 921 Plánice | 120 | Klatovy, Terminál-nádraží → náměstí | EMPTY | hand | 16:32(-) | 15:40 16:40 | FIXABLE: every 60 :40 (4 exact over the day) |
| 921 | 921 Plánice | 120 | Plánice, náměstí → Terminál-nádraží | EMPTY | hand | 17:10(-) | 16:08 | FIXABLE: every 180 1:08 (2 exact over the day) |
| 951 | 951 | 120 | Klatovy, Terminál-nádraží → železniční stanice | EMPTY | hand | 14:37(-) | 14:12 15:08 16:08 | FIXABLE: every 240 0:08 2:12 3:08 (4 exact over the day) |
| 951 | 951 | 120 | Horažďovice, železniční stanice → Terminál-nádraží | EMPTY | hand | 15:38(-) | 14:57 | FIXABLE: every 480 6:57 (1 exact over the day) |
| 931 | 931 Těchonice | 480 | Nalžovské Hory, Těchonice → Nalžovské Hory | EMPTY | hand | 15:35 17:54(-) | 13:47 15:35 | FIXABLE: every 480 5:47 7:35 (2 exact over the day) |
| 933 | 933 | 60 | Plánice, náměstí → Zdebořice | EMPTY | hand | 14:25(-) 15:25 | 13:30 14:32 15:26 | FIXABLE: every 480 5:30 6:32 7:26 (3 exact over the day) |
| 933 | 933 | 60 | Plánice, Zdebořice → náměstí | EMPTY | hand | 13:52(-) 14:52 | 13:46 14:50 | FIXABLE: every 480 5:46 6:50 (2 exact over the day) |
| 934 | 934 | 480 | Oselce, Kotouň, železniční stanice → železniční stanice | EMPTY | hand | 12:50 15:44 17:30(-) 19:06(-) | 12:50 15:44 | FIXABLE: every 480 4:50 7:44 (2 exact over the day) |
| 950 | 950 + 934 | 480 | Horažďovice, předměstí železniční stanice → Oselce | EMPTY | hand | 19:18(-) |  | IRREGULAR |
| 950 | 950 + 934 | 480 | Horažďovice, předměstí železniční stanice → závod | FEWER | hand | 13:18 | 13:18 15:18 17:18 | FIXABLE: every 360 3:18 5:18 (3 exact over the day) |
| 950 | 950 | 480 | Kasejovice, náměstí → závod | EMPTY | hand | 15:45(-) |  | IRREGULAR |
| 935 | 935 Pačejov | 480 | Pačejov, u školy → náměstí | EMPTY | hand | 12:54 15:09 18:00(-) | 12:54 15:09 | FIXABLE: every 480 4:54 7:09 (2 exact over the day) |
| 935 | 935 Horažďovice | 480 | Pačejov, Pačejov-nádraží → železniční stanice | EMPTY | hand | 14:15 15:20(-) | 14:15 | FIXABLE: every 480 6:15 (1 exact over the day) |
| 936 | 936 | 60 | Horažďovice, předměstí železniční stanice → Pačejov-nádraží | EMPTY | hand | 16:10(-) 17:10(-) | 17:15 | FIXABLE: every 480 1:15 (1 exact over the day) |
| 936 | 936 | 60 | Pačejov, Pačejov-nádraží → předměstí železniční stanice | EMPTY | hand | 15:39(-) 16:39 | 15:47 16:38 | FIXABLE: every 480 0:38 7:47 (2 exact over the day) |
| 938 | 938 | 480 | Nezamyslice → železniční stanice | EMPTY | hand | 13:15 15:42 17:20(-) | 13:15 15:39 | FIXABLE: every 480 5:15 7:39 (2 exact over the day) |
| 939 | 939 | 60 | Rabí, náměstí → náves | EMPTY | hand | 16:00 17:00(-) | 16:00 17:05 | FIXABLE: every 120 0:00 1:05 (3 exact over the day) |
| 939 | 939 | 60 | Hradešice, náves → náměstí | EMPTY | hand | 15:40(-) 16:40 | 15:45 16:40 | FIXABLE: every 120 0:40 1:45 (3 exact over the day) |
| 952 | 952 | 60 | Sušice, nábřeží → železniční stanice | EMPTY | hand | 15:47(-) 16:47 | 15:42 16:47 | FIXABLE: every 120 0:47 1:42 (5 exact over the day) |
| 956 | 956 | 80 | Horažďovice, železniční stanice → Záboří | EMPTY | hand | 16:07(-) 17:27(-) | 15:55 17:15 | FIXABLE: every 80 1:15 (3 exact over the day) |
| 956 | 956 | 80 | Záboří → železniční stanice | EMPTY | hand | 16:42(-) | 15:47 16:30 | FIXABLE: every 480 0:30 7:47 (2 exact over the day) |
| 922 | 922 | 120 | Sušice, nábřeží → Terminál-nádraží | EMPTY | hand | 15:00(-) | 14:50 | FIXABLE: every 480 6:50 (1 exact over the day) |
| 947 | 947 | 480 | Nalžovské Hory → nábřeží | EMPTY | hand | 13:40 15:50 17:10(-) | 13:40 15:50 | FIXABLE: every 480 5:40 7:50 (2 exact over the day) |
| 948 | 948 | 480 | Nezamyslice → nábřeží | EMPTY | hand | 13:16 15:40 17:20(-) | 13:16 15:40 | FIXABLE: every 480 5:16 7:40 (2 exact over the day) |
| 970 | 970 | 120 | Klatovy, Terminál-nádraží → železniční stanice | EMPTY | hand | 17:10(-) | 17:05 | FIXABLE: every 480 1:05 (1 exact over the day) |
| 970 | 970 | 120 | Sušice, železniční stanice → Terminál-nádraží | EMPTY | hand | 15:57(-) |  | IRREGULAR |
| 970 | 970 Petrovice | 120 | Klatovy, Terminál-nádraží → rozcestí 2.0 | EMPTY | hand | 16:04(-) | 16:10 17:05 | FIXABLE: every 180 1:10 2:05 (3 exact over the day) |
| 970 | 970 Petrovice | 120 | Petrovice u Sušice, Trsice, rozcestí 2.0 → Terminál-nádraží | EMPTY | hand | 17:08(-) | 16:08 | FIXABLE: every 120 0:08 (2 exact over the day) |
| 968 | 968 | 120 | Klatovy, Terminál-nádraží → prodejna | EMPTY | hand | 17:00(-) |  | IRREGULAR |
| 968 | 968 | 120 | Čachrov, Javorná, prodejna → Terminál-nádraží | EMPTY | hand | 16:07(-) |  | IRREGULAR |
| 969 | 969 | 480 | Strážov → železniční stanice | EMPTY | hand | 13:06 14:06 15:06 17:02(-) | 13:06 14:06 15:06 | FIXABLE: every 480 5:06 6:06 7:06 (3 exact over the day) |
| 969 | 969 | 480 | Běšiny, železniční stanice → Strážov | EMPTY | hand | 13:34 14:24 15:37 17:16(-) | 13:34 14:24 15:37 | FIXABLE: every 480 5:34 6:24 7:37 (3 exact over the day) |
| 969 | 969 Klatovy | 480 | Strážov → Terminál-nádraží | EMPTY | hand | 16:50(-) |  | IRREGULAR |
| 911 | 911 | 40 | Sušice, železniční stanice → sídliště Vojtěška | EMPTY | hand | 15:50(-) 16:30 17:10(-) | 15:21 15:45 16:30 17:06 | FIXABLE: every 120 0:30 1:06 1:21 1:45 (10 exact over the day) |
| 911 | 911 | 40 | Sušice, sídliště Vojtěška → železniční stanice | EMPTY | hand | 15:28(-) 16:08 16:48 | 15:34 16:08 16:48 17:16 | FIXABLE: every 120 0:08 0:48 1:16 1:34 (9 exact over the day) |
| 971 | 971 | 480 | Velhartice → nábřeží | EMPTY | hand | 14:28 16:22 18:10(-) | 14:28 16:22 | FIXABLE: every 480 0:22 6:28 (2 exact over the day) |
| 972 | 972 | 480 | Sušice, železniční stanice → Hartmanice | FEWER | hand | 13:45 17:42 18:42 | 13:45 14:45 16:54 17:42 18:42 | FIXABLE: every 480 0:54 1:42 2:42 5:45 6:45 (5 exact over the day) |
| 972 | 972 | 480 | Hartmanice → železniční stanice | FEWER | hand | 12:50 14:20 18:12 | 12:50 14:20 15:30 16:20 18:12 | FIXABLE: every 480 0:20 2:12 4:50 6:20 7:30 (5 exact over the day) |
| 973 | 973 + 972 | 480 | Železná Ruda → železniční stanice | EMPTY | hand | 18:10(-) |  | IRREGULAR |
| 974 | 974 | 480 | Modrava, Filipova Huť → železniční stanice | EMPTY | hand | 12:10(-) 15:03 | 15:03 | FIXABLE: every 480 7:03 (1 exact over the day) |
| 974 | 974 | 480 | Modrava, Filipova Huť → železniční stanice | EMPTY | hand | 16:53 18:57(-) | 16:53 | FIXABLE: every 480 0:53 (1 exact over the day) |
| 975 | 975 | 480 | Kašperské Hory → železniční stanice | EMPTY | hand | 14:18 18:15(-) | 14:18 14:42 16:42 | FIXABLE: every 480 0:42 6:18 6:42 (3 exact over the day) |
| 975 | 975 Stachy | 480 | Kašperské Hory → autobusová stanice | EMPTY | hand | 14:07 16:09(-) | 14:10 16:03 | FIXABLE: every 480 0:03 6:10 (2 exact over the day) |
| 976 | 976 | 120 | Sušice, železniční stanice → Strašín | EMPTY | hand | 16:50(-) | 16:45 | FIXABLE: every 240 0:45 (2 exact over the day) |
| 976 | 976 | 120 | Strašín → železniční stanice | EMPTY | hand | 15:34(-) |  | IRREGULAR |
| 977 | 977 | 480 | Nezdice na Šumavě, Pohorsko → železniční stanice | EMPTY | hand | 12:58(-) 16:30(-) |  | IRREGULAR |
| 977 | 977 Žihobce | 480 | Sušice, železniční stanice → Žihobce | FEWER | hand | 14:23 15:40 17:40 | 14:23 15:05 15:40 16:45 17:40 18:45 | FIXABLE: every 360 0:45 2:23 3:05 3:40 4:45 5:40 (8 exact over the day) |
| 977 | 977 Žihobce | 480 | Žihobce → železniční stanice | EMPTY | hand | 14:58 16:41 18:13(-) | 13:32 14:58 16:09 16:41 | FIXABLE: every 480 0:09 0:41 5:32 6:58 (4 exact over the day) |
| 977 | 977 Kašperské Hory | 480 | Sušice, železniční stanice → Kašperské Hory | FEWER | hand | 16:45 | 15:05 16:45 18:45 | FIXABLE: every 480 0:45 2:45 7:05 (3 exact over the day) |
| 822 | 822 | 120 | Staňkov, železniční stanice → Terminál-nádraží | EMPTY | hand | 15:34(-) | 16:19 17:26 | FIXABLE: every 144 0:38 1:55 (2 exact over the day) |
| 822 | 822 Poleň | 120 | Holýšov, železniční stanice → Terminál-nádraží | EMPTY | hand | 16:09(-) | 16:04 | FIXABLE: every 480 0:04 (1 exact over the day) |
| 201 | 201 Skibus | 120 | Železná Ruda, Hojsova Stráž, rozcestí k železniční stanici → Gerlova Huť | EMPTY | hand | 17:00(-) |  | IRREGULAR |
| 436001 | MHD Klatovy 1 | 60 | Klatovy, Městské lázně → u drůbežárny | EMPTY | hand | 15:31(-) 16:31(-) |  | IRREGULAR |

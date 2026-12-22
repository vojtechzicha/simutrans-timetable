# Step 4 audit, ODIS regional sheets

Timed legs: 151; ok 62, EMPTY 88, MORE 0, FEWER 1; failing legs FIXABLE 72, IRREGULAR 17. (-) = window slot without a real departure within 3 min.

## prerovsko: 151 timed legs, 62 ok, 88 EMPTY, 0 MORE, 1 FEWER (0 auto, 151 hand); failing: 72 FIXABLE, 17 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 925101 | 101 Kozlovice | 60 | Přerov, Kozlovice, točna → škola | EMPTY | hand | 15:32(-) 16:32 | 16:34 | FIXABLE: every 120 0:34 (6 exact over the day) |
| 925101 | 101 nemocnice | 60 | Přerov, Předmostí, škola → nemocnice brána | EMPTY | hand | 15:30(-) 16:30(-) |  | IRREGULAR |
| 925101 | 101 nemocnice | 60 | Přerov, nemocnice brána → škola | EMPTY | hand | 15:58(-) 16:58(-) | 15:36 15:50 | FIXABLE: every 180 0:36 0:50 (4 exact over the day) |
| 925108 | 108 | 80 | Přerov, Předmostí, škola → nemocnice brána | EMPTY | hand | 14:10(-) | 13:35 14:15 | FIXABLE: every 480 5:35 6:15 (2 exact over the day) |
| 925108 | 108 | 80 | Přerov, nemocnice brána → škola | EMPTY | hand | 13:23 14:43(-) | 13:21 14:13 15:06 | FIXABLE: every 120 0:13 1:06 1:21 (4 exact over the day) |
| 925102 | 102 | 60 | Přerov, Vinary, restaurace → autobusové nádraží | EMPTY | hand | 15:40(-) 16:40(-) | 15:30 16:00 16:15 16:30 16:45 17:05 | FIXABLE: every 90 0:00 0:15 0:35 1:00 1:15 (11 exact over the day) |
| 925102 | 102 | 60 | Přerov, autobusové nádraží → restaurace | FEWER | hand | 16:08 17:08 | 15:44 16:05 16:25 16:40 17:05 | FIXABLE: every 120 0:05 0:25 0:40 1:05 1:44 (11 exact over the day) |
| 925102 | 102 strojírny | 60 | Přerov, Vinary, restaurace → strojírny | EMPTY | hand | 16:10(-) 17:10(-) |  | IRREGULAR |
| 925102 | 102 strojírny | 60 | Přerov, strojírny → restaurace | EMPTY | hand | 15:40 16:40(-) | 15:40 | FIXABLE: every 120 1:40 (2 exact over the day) |
| 925103 | 103 | 80 | Přerov, Lověšice, točna → autobusové nádraží | EMPTY | hand | 13:25(-) 14:45(-) | 13:10 14:00 14:40 15:00 | FIXABLE: every 90 0:00 0:30 1:10 (9 exact over the day) |
| 925103 | 103 | 80 | Přerov, autobusové nádraží → točna | EMPTY | hand | 14:04(-) | 13:40 14:17 14:42 | FIXABLE: every 90 0:10 0:47 (8 exact over the day) |
| 925103 | 103 Henčlov | 80 | Přerov, Lověšice, točna → náves | EMPTY | hand | 14:05(-) | 14:00 14:40 | FIXABLE: every 96 0:16 1:12 (3 exact over the day) |
| 925103 | 103 Henčlov | 80 | Přerov, Henčlov, náves → točna | EMPTY | hand | 13:14(-) 14:34(-) | 14:05 14:30 15:05 | FIXABLE: every 90 0:35 1:00 (4 exact over the day) |
| 925104 | 104 | 30 | Přerov, HZS → výstaviště | EMPTY | hand | 15:35 16:05 16:35(-) 17:05 | 15:35 16:05 16:40 17:05 | FIXABLE: every 120 0:05 0:40 1:05 1:35 (20 exact over the day) |
| 925106 | 106 | 80 | Přerov, autobusové nádraží → výstaviště | EMPTY | hand | 14:00 15:20(-) | 14:00 14:30 15:00 15:30 | FIXABLE: every 30 :00 (11 exact over the day) |
| 925106 | 106 | 80 | Přerov, Kopaniny, výstaviště → autobusové nádraží | EMPTY | hand | 14:12 15:32(-) | 14:10 14:40 15:10 15:40 | FIXABLE: every 30 :10 (11 exact over the day) |
| 925107 | 107 | 60 | Přerov, autobusové nádraží → náves | EMPTY | hand | 15:50(-) 16:50(-) | 16:00 | FIXABLE: every 480 0:00 (1 exact over the day) |
| 925107 | 107 | 60 | Přerov, Žeravice, náves → autobusové nádraží | EMPTY | hand | 16:22 17:22(-) | 15:30 16:25 | FIXABLE: every 480 0:25 7:30 (2 exact over the day) |
| 925112 | 112 | 120 | Přerov, Vinary, restaurace → točna | EMPTY | hand | 15:55(-) |  | IRREGULAR |
| 925112 | 112 | 120 | Přerov, Lověšice, točna → restaurace | EMPTY | hand | 16:53(-) |  | IRREGULAR |
| 926002 | MHD Hranice 2 | 80 | Hranice, Lhotka, náves → Zbrašov | EMPTY | hand | 16:17(-) |  | IRREGULAR |
| 926002 | MHD Hranice 2 | 80 | Teplice nad Bečvou, Zbrašov → náves | EMPTY | hand | 15:41(-) 17:01 | 15:30 17:01 | FIXABLE: every 480 1:01 7:30 (2 exact over the day) |
| 926003 | MHD Hranice 3 | 60 | Hranice, Schäfer → škola | EMPTY | hand | 14:10 15:10(-) | 14:10 15:38 | FIXABLE: every 180 0:38 2:10 (2 exact over the day) |
| 926003 | MHD Hranice 3 | 60 | Hranice, Slavíč, škola → Schäfer | EMPTY | hand | 14:35 15:35(-) | 14:35 16:02 | FIXABLE: every 180 1:02 2:35 (3 exact over the day) |
| 926004 | MHD Hranice 4 | 120 | Hranice, Schäfer → domov seniorů | EMPTY | hand | 16:24(-) | 16:28 | FIXABLE: every 480 0:28 (1 exact over the day) |
| 926004 | MHD Hranice 4 | 120 | Hranice, domov seniorů → Schäfer | EMPTY | hand | 15:58(-) |  | IRREGULAR |
| 926008 | MHD Hranice 8 | 120 | Hranice, autobusová stanice → Albert hypermarket | EMPTY | hand | 17:07(-) |  | IRREGULAR |
| 403 | 403 | 90 | Přerov, autobusové nádraží → autobusová stanice | EMPTY | hand | 15:40(-) 17:10 | 17:10 | FIXABLE: every 160 1:10 (2 exact over the day) |
| 403 | 403 | 90 | Prostějov, autobusová stanice → autobusové nádraží | EMPTY | hand | 15:40(-) 17:10(-) | 16:45 | FIXABLE: every 120 0:45 (3 exact over the day) |
| 501 | 501 | 60 | Přerov, autobusové nádraží → železniční stanice | EMPTY | hand | 15:21(-) 16:21(-) | 14:30 16:25 | FIXABLE: every 160 0:25 1:10 (4 exact over the day) |
| 501 | 501 | 60 | Kojetín, železniční stanice → autobusové nádraží | EMPTY | hand | 15:24(-) 16:24(-) | 14:47 16:15 | FIXABLE: every 240 0:15 2:47 (3 exact over the day) |
| 502 | 502 | 80 | Přerov, autobusové nádraží → náves | EMPTY | hand | 16:20(-) | 16:15 | FIXABLE: every 480 0:15 (1 exact over the day) |
| 503 | 503 | 60 | Přerov, autobusové nádraží → rozcestí | EMPTY | hand | 14:45(-) 15:45(-) | 14:40 14:50 16:00 | FIXABLE: every 80 0:00 0:10 (6 exact over the day) |
| 503 | 503 | 60 | Horní Nětčice, rozcestí → autobusové nádraží | EMPTY | hand | 14:48(-) 15:48(-) | 15:00 16:01 | FIXABLE: every 120 0:01 1:00 (3 exact over the day) |
| 510 | 510 | 60 | Tršice, náměstí → autobusové nádraží | EMPTY | hand | 15:58 16:58(-) | 15:55 16:50 | FIXABLE: every 180 0:55 1:50 (2 exact over the day) |
| 511 | 511 | 160 | Brodek u Přerova, škola → autobusové nádraží | EMPTY | hand | 15:21(-) | 15:27 | FIXABLE: every 480 7:27 (1 exact over the day) |
| 513 | 513 | 80 | Přerov, autobusové nádraží → náves | EMPTY | hand | 16:03 17:23(-) | 16:00 17:15 | FIXABLE: every 360 4:00 5:15 (3 exact over the day) |
| 513 | 513 | 80 | Tršice, Lipňany, náves → autobusové nádraží | EMPTY | hand | 16:47(-) | 16:39 | FIXABLE: every 80 0:39 (2 exact over the day) |
| 514 | 514 | 90 | Zábeštní Lhota, restaurace → autobusové nádraží | EMPTY | hand | 16:52(-) | 16:46 | FIXABLE: every 90 0:16 (1 exact over the day) |
| 515 | 515 | 90 | Přerov, autobusové nádraží → autobusová stanice | EMPTY | hand | 14:50 16:20(-) | 14:35 14:50 | FIXABLE: every 160 1:15 1:30 (3 exact over the day) |
| 515 | 515 | 90 | Velký Újezd, autobusová stanice → autobusové nádraží | EMPTY | hand | 15:35(-) | 16:05 | FIXABLE: every 120 0:05 (2 exact over the day) |
| 516 | 516 | 60 | Přerov, autobusové nádraží → restaurace | EMPTY | hand | 15:15(-) 16:15 | 14:50 14:55 16:15 | FIXABLE: every 144 0:26 0:31 1:51 (3 exact over the day) |
| 516 | 516 | 60 | Dolní Újezd, Staměřice, restaurace → autobusové nádraží | EMPTY | hand | 15:05(-) 16:05 | 15:24 16:05 | FIXABLE: every 120 0:05 1:24 (3 exact over the day) |
| 518 | 518 | 90 | Přerov, autobusové nádraží → autobusová stanice | EMPTY | hand | 14:15(-) | 13:45 14:40 | FIXABLE: every 80 0:00 (2 exact over the day) |
| 522 | 522 | 120 | Lipník nad Bečvou, železniční stanice → autobusové nádraží | EMPTY | hand | 16:12(-) | 15:45 16:45 | FIXABLE: every 60 :45 (3 exact over the day) |
| 522 | 522 Lhota | 80 | Lipník nad Bečvou, železniční stanice → náves | EMPTY | hand | 16:05(-) 17:25(-) | 15:45 17:15 | FIXABLE: every 90 0:45 (3 exact over the day) |
| 522 | 522 Lhota | 80 | Lhota, náves → železniční stanice | EMPTY | hand | 16:34(-) | 17:27 | FIXABLE: every 480 1:27 (1 exact over the day) |
| 523 | 523 | 480 | Přerov, autobusové nádraží → Prusinky | EMPTY | hand | 13:40(-) 14:40 | 14:40 | FIXABLE: every 90 1:10 (2 exact over the day) |
| 523 | 523 | 480 | Pavlovice u Přerova, Prusinky → autobusové nádraží | EMPTY | hand | 14:07(-) 15:15 | 15:15 | FIXABLE: every 480 7:15 (1 exact over the day) |
| 941 | 941 | 60 | Přerov, autobusové nádraží → autobusová stanice | EMPTY | hand | 13:50(-) 14:50 | 13:40 13:45 14:50 | FIXABLE: every 180 1:40 1:45 2:50 (5 exact over the day) |
| 941 | 941 | 60 | Bystřice pod Hostýnem, autobusová stanice → autobusové nádraží | EMPTY | hand | 14:38(-) 15:38(-) | 13:50 13:51 14:45 | FIXABLE: every 144 0:21 1:50 1:51 (4 exact over the day) |
| 942 | 942 | 120 | Přerov, autobusové nádraží → restaurace | EMPTY | hand | 16:28(-) | 16:15 | FIXABLE: every 90 1:15 (3 exact over the day) |
| 942 | 942 | 120 | Kostelec u Holešova, Karlovice, restaurace → autobusové nádraží | EMPTY | hand | 15:50(-) | 17:05 | FIXABLE: every 120 1:05 (2 exact over the day) |
| 943 | 943 | 240 | Přerov, autobusové nádraží → autobusová stanice | EMPTY | hand | 15:42(-) | 14:50 16:05 | FIXABLE: every 480 0:05 6:50 (2 exact over the day) |
| 943 | 943 Turovice | 480 | Turovice, náves → autobusové nádraží | EMPTY | hand | 15:24(-) | 15:18 | FIXABLE: every 480 7:18 (1 exact over the day) |
| 940 | 940 Vlkoš | 90 | Přerov, autobusové nádraží → u kostela | EMPTY | hand | 13:30(-) 15:00(-) | 13:50 14:40 | FIXABLE: every 160 0:30 1:20 (3 exact over the day) |
| 940 | 940 Vlkoš | 90 | Vlkoš, u kostela → autobusové nádraží | EMPTY | hand | 13:54(-) | 14:08 | FIXABLE: every 144 2:08 (1 exact over the day) |
| 940 | 940 Stříbrnice | 120 | Kojetín, železniční stanice → restaurace | EMPTY | hand | 15:00(-) | 13:35 14:45 | FIXABLE: every 72 0:23 (2 exact over the day) |
| 940 | 940 Stříbrnice | 120 | Stříbrnice, restaurace → železniční stanice | EMPTY | hand | 13:50(-) | 13:20 14:00 15:08 | FIXABLE: every 180 0:08 1:20 2:00 (5 exact over the day) |
| 940 | 940 Chropyně | 480 | Chropyně, závod → železniční stanice | EMPTY | hand | 13:30 14:23(-) | 13:30 | FIXABLE: every 480 5:30 (1 exact over the day) |
| 517 | 517 | 120 | Lipník nad Bečvou, autobusová stanice → náves | EMPTY | hand | 16:45(-) | 16:30 | FIXABLE: every 480 0:30 (1 exact over the day) |
| 519 | 519 | 60 | Lipník nad Bečvou, železniční stanice → kostel | EMPTY | hand | 16:04(-) 17:04(-) |  | IRREGULAR |
| 519 | 519 | 60 | Dolní Újezd, kostel → železniční stanice | EMPTY | hand | 15:33(-) 16:33(-) |  | IRREGULAR |
| 519 | 519 Slavkov | 480 | Kozlov, Slavkov, konečná → železniční stanice | EMPTY | hand | 16:32(-) |  | IRREGULAR |
| 520 | 520 | 480 | Lipník nad Bečvou, železniční stanice → železniční stanice | EMPTY | hand | 15:55(-) 16:53 | 16:53 | FIXABLE: every 480 0:53 (1 exact over the day) |
| 944 | 944 | 80 | Lipník nad Bečvou, železniční stanice → autobusová stanice | EMPTY | hand | 14:30(-) 15:50(-) | 14:10 14:40 | FIXABLE: every 480 6:10 6:40 (2 exact over the day) |
| 944 | 944 | 80 | Bystřice pod Hostýnem, autobusová stanice → železniční stanice | EMPTY | hand | 14:48(-) | 14:34 | FIXABLE: every 120 0:34 (1 exact over the day) |
| 532 | 532 | 90 | Hranice, autobusová stanice → točna | EMPTY | hand | 16:45(-) | 16:50 | FIXABLE: every 120 0:50 (2 exact over the day) |
| 532 | 532 | 90 | Radíkov, točna → autobusová stanice | EMPTY | hand | 15:52(-) 17:22 | 15:45 17:20 | FIXABLE: every 480 1:20 7:45 (2 exact over the day) |
| 533 | 533 Boškov | 120 | Potštát, Boškov, točna → autobusová stanice | EMPTY | hand | 17:27(-) | 15:55 17:15 | FIXABLE: every 80 1:15 (2 exact over the day) |
| 533 | 533 Luboměř | 120 | Hranice, autobusová stanice → Luboměř pod Strážnou | EMPTY | hand | 17:18(-) |  | IRREGULAR |
| 533 | 533 Luboměř | 120 | Luboměř pod Strážnou → autobusová stanice | EMPTY | hand | 16:12(-) |  | IRREGULAR |
| 535 | 535 | 120 | Hranice, autobusová stanice → točna | EMPTY | hand | 14:47(-) | 14:38 | FIXABLE: every 480 6:38 (1 exact over the day) |
| 535 | 535 | 120 | Hustopeče nad Bečvou, Vysoká, točna → autobusová stanice | EMPTY | hand | 15:41(-) |  | IRREGULAR |
| 536 | 536 | 120 | Hranice, autobusová stanice → točna | EMPTY | hand | 15:03(-) | 13:25 13:45 14:50 | FIXABLE: every 480 5:25 5:45 6:50 (4 exact over the day) |
| 536 | 536 | 120 | Hustopeče nad Bečvou, Vysoká, točna → autobusová stanice | EMPTY | hand | 14:07(-) | 14:24 | FIXABLE: every 480 6:24 (1 exact over the day) |
| 536 | 536 Skalička | 480 | Milotice nad Bečvou, E-TECHNIK → točna | EMPTY | hand | 14:15(-) |  | IRREGULAR |
| 537 | 537 | 80 | Provodovice, rozcestí → autobusová stanice | EMPTY | hand | 14:33(-) 15:53 | 15:55 | FIXABLE: every 480 7:55 (1 exact over the day) |
| 538 | 538 | 90 | Horní Újezd, točna → autobusová stanice | EMPTY | hand | 13:57 15:27(-) | 13:59 14:51 15:39 | FIXABLE: every 160 0:39 1:31 2:19 (3 exact over the day) |
| 539 | 539 | 120 | Hranice, autobusová stanice → kostel | EMPTY | hand | 14:50(-) | 14:30 14:45 15:55 | FIXABLE: every 144 0:06 0:21 1:31 (3 exact over the day) |
| 539 | 539 Býškovice | 120 | Hranice, autobusová stanice → kostel | EMPTY | hand | 15:50(-) | 15:55 | FIXABLE: every 480 7:55 (1 exact over the day) |
| 539 | 539 Býškovice | 120 | Soběchleby, kostel → autobusová stanice | EMPTY | hand | 14:55(-) |  | IRREGULAR |
| 928 | 928 | 120 | Hranice, autobusová stanice → obecní úřad | EMPTY | hand | 16:05(-) | 16:10 16:50 | FIXABLE: every 90 0:20 1:10 (5 exact over the day) |
| 928 | 928 | 120 | Spálov, obecní úřad → autobusová stanice | EMPTY | hand | 17:05(-) |  | IRREGULAR |
| 928 | 928 Luboměř | 120 | Hranice, autobusová stanice → obecní úřad | EMPTY | hand | 17:05(-) | 16:50 | FIXABLE: every 480 0:50 (1 exact over the day) |
| 928 | 928 Luboměř | 120 | Spálov, obecní úřad → autobusová stanice | EMPTY | hand | 16:05(-) | 16:10 16:18 | FIXABLE: every 90 1:10 1:18 (3 exact over the day) |
| 949 | 949 | 90 | Hranice, autobusová stanice → Obecní úřad | EMPTY | hand | 14:50(-) 16:20(-) | 14:45 16:25 | FIXABLE: every 160 0:25 1:25 (3 exact over the day) |
| 950 | 950 | 120 | Hranice, autobusová stanice → autobusová stanice | EMPTY | hand | 16:59(-) |  | IRREGULAR |
| 950 | 950 | 120 | Bystřice pod Hostýnem, autobusová stanice → autobusová stanice | EMPTY | hand | 16:08(-) | 16:53 | FIXABLE: every 480 0:53 (1 exact over the day) |

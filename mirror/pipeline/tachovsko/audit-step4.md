# Step 4 audit, ODIS regional sheets

Timed legs: 129; ok 66, EMPTY 52, MORE 0, FEWER 11; failing legs FIXABLE 51, IRREGULAR 12. (-) = window slot without a real departure within 3 min.

## tachovsko: 129 timed legs, 66 ok, 52 EMPTY, 0 MORE, 11 FEWER (0 auto, 129 hand); failing: 51 FIXABLE, 12 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 722 | 722 | 60 | Tachov, autobusové nádraží → Terminál Hlavní nádraží | EMPTY | hand | 16:10(-) 17:10(-) | 15:50 16:25 17:20 | FIXABLE: every 120 0:25 1:20 1:50 (8 exact over the day) |
| 722 | 722 | 60 | Plzeň, Terminál Hlavní nádraží → autobusové nádraží | EMPTY | hand | 16:24 17:24(-) | 16:27 | FIXABLE: every 60 :27 (6 exact over the day) |
| 722 | 722 Stříbro | 480 | Stříbro, železniční stanice → autobusové nádraží | EMPTY | hand | 13:45(-) 16:52(-) | 13:40 16:45 | FIXABLE: every 480 0:45 5:40 (2 exact over the day) |
| 722 | 722 Stříbro | 480 | Tachov, autobusové nádraží → železniční stanice | EMPTY | hand | 12:28(-) 15:50(-) | 16:25 17:20 | FIXABLE: every 480 0:25 1:20 (2 exact over the day) |
| 722 | 722 Nová Hospoda | 480 | Tachov, autobusové nádraží → autobusová stanice | EMPTY | hand | 13:20(-) |  | IRREGULAR |
| 722 | 722 Nová Hospoda | 480 | Bor, autobusová stanice → autobusové nádraží | FEWER | hand | 14:15 | 12:41 13:41 14:12 14:30 14:41 15:41 16:41 17:13 17:41 19:40 | FIXABLE: every 180 0:41 1:41 2:13 2:41 (10 exact over the day) |
| 731 | 731 | 120 | Úterý, Na točně → autobusová stanice | EMPTY | hand | 17:15(-) |  | IRREGULAR |
| 731 | 731 Cebiv | 120 | Úterý, Na točně → autobusová stanice | EMPTY | hand | 16:15(-) | 16:20 | FIXABLE: every 120 0:20 (3 exact over the day) |
| 731 | 731 Poloučany | 480 | Stříbro, železniční stanice → autobusová stanice | EMPTY | hand | 14:35 18:15(-) | 12:40 14:35 | FIXABLE: every 480 4:40 6:35 (2 exact over the day) |
| 731 | 731 Poloučany | 480 | Bezdružice, autobusová stanice → železniční stanice | EMPTY | hand | 16:55(-) 19:55(-) | 13:25 18:30 | FIXABLE: every 480 2:30 5:25 (2 exact over the day) |
| 732 | 732 | 480 | Stříbro, autobusová stanice → Milíkov | EMPTY | hand | 15:26(-) |  | IRREGULAR |
| 732 | 732 | 480 | Stříbro, Milíkov → autobusová stanice | EMPTY | hand | 15:36(-) |  | IRREGULAR |
| 733 | 733 | 480 | Pernarec → autobusová stanice | EMPTY | hand | 14:50(-) 16:50 19:20(-) | 14:33 16:50 | FIXABLE: every 480 0:50 6:33 (2 exact over the day) |
| 733 | 733 Kšice | 480 | Pernarec → autobusová stanice | EMPTY | hand | 13:46(-) 15:00 18:51(-) | 15:00 18:47 | FIXABLE: every 480 2:47 7:00 (2 exact over the day) |
| 733 | 733 Budeč | 480 | Ostrov u Bezdružic → autobusová stanice | EMPTY | hand | 17:11(-) | 14:14 | FIXABLE: every 480 6:14 (1 exact over the day) |
| 735 | 735 | 60 | Planá, železniční stanice → autobusová stanice | EMPTY | hand | 14:29(-) 15:29(-) |  | IRREGULAR |
| 736 | 736 | 480 | Stříbro, autobusová stanice → Zadní | EMPTY | hand | 19:15(-) | 14:11 14:40 15:40 | FIXABLE: every 480 6:11 6:40 7:40 (3 exact over the day) |
| 736 | 736 | 480 | Kladruby (okres Tachov), Zadní → autobusová stanice | FEWER | hand | 13:20 | 13:20 14:24 15:23 16:00 | FIXABLE: every 480 0:00 5:20 6:24 7:23 (4 exact over the day) |
| 738 | 738 | 480 | Velký Malahov → autobusová stanice | EMPTY | hand | 13:20 16:50 18:12(-) | 13:20 16:50 | FIXABLE: every 480 0:50 5:20 (2 exact over the day) |
| 739 | 739 | 480 | Stříbro, autobusová stanice → Skapce | EMPTY | hand | 12:42 15:15 17:15 18:42(-) | 12:42 15:15 17:15 | FIXABLE: every 480 1:15 4:42 7:15 (3 exact over the day) |
| 739 | 739 | 480 | Skapce → autobusová stanice | EMPTY | hand | 14:10 16:00 17:59(-) 19:45(-) | 14:10 16:00 | FIXABLE: every 480 0:00 6:10 (2 exact over the day) |
| 739 | 739 + 736 | 480 | Skapce → Zadní | FEWER | hand | 14:12 | 14:10 14:12 16:00 | FIXABLE: every 480 0:00 6:10 6:12 (3 exact over the day) |
| 739 | 739 + 736 | 480 | Stříbro, autobusová stanice → Zadní | FEWER | hand | 15:40 | 14:11 14:40 15:40 | FIXABLE: every 480 6:11 6:40 7:40 (3 exact over the day) |
| 739 | 739 + 736 | 480 | Kladruby (okres Tachov), Zadní → autobusová stanice | FEWER | hand | 16:00 | 13:20 14:24 15:23 16:00 | FIXABLE: every 480 0:00 5:20 6:24 7:23 (4 exact over the day) |
| 740 | 740 | 480 | Kladruby (okres Tachov), Zadní → Prostiboř | EMPTY | hand | 12:52 15:30 17:28 19:52(-) | 12:52 15:30 17:28 | FIXABLE: every 480 1:28 4:52 7:30 (3 exact over the day) |
| 740 | 740 | 480 | Prostiboř → Zadní | EMPTY | hand | 12:12 13:06 16:05 17:45(-) | 12:12 13:06 16:05 | FIXABLE: every 480 0:05 4:12 5:06 (3 exact over the day) |
| 760 | 760 | 480 | Stříbro, autobusová stanice → u nemocnice | EMPTY | hand | 15:10 19:00(-) | 15:10 | FIXABLE: every 480 7:10 (1 exact over the day) |
| 760 | 760 | 480 | Stod, u nemocnice → autobusová stanice | EMPTY | hand | 17:53(-) 19:55(-) |  | IRREGULAR |
| 760 | 760 Heřmanova Huť | 480 | Heřmanova Huť → autobusová stanice | EMPTY | hand | 16:40 19:02(-) | 16:40 | FIXABLE: every 480 0:40 (1 exact over the day) |
| 741 | 741 | 480 | Bezdružice, Zhořec → Lomy | EMPTY | hand | 14:21(-) | 13:50 15:07 | FIXABLE: every 480 5:50 7:07 (2 exact over the day) |
| 741 | 741 | 480 | Konstantinovy Lázně, Okrouhlé Hradiště → Zhořec | EMPTY | hand | 13:26(-) | 15:27 | FIXABLE: every 480 7:27 (1 exact over the day) |
| 761 | 761 | 480 | Bor, autobusová stanice → Olbramov | EMPTY | hand | 14:28 16:24(-) | 14:28 16:18 | FIXABLE: every 480 0:18 6:28 (2 exact over the day) |
| 761 | 761 | 480 | Olbramov → Černošín | EMPTY | hand | 15:08 17:05(-) | 15:08 | FIXABLE: every 480 7:08 (1 exact over the day) |
| 746 | 746 | 90 | Planá, železniční stanice → autobusová stanice | EMPTY | hand | 15:30(-) 17:00(-) |  | IRREGULAR |
| 746 | 746 | 90 | Bezdružice, autobusová stanice → železniční stanice | EMPTY | hand | 16:15(-) | 15:50 | FIXABLE: every 120 1:50 (2 exact over the day) |
| 742 | 742 | 480 | Planá, autobusová stanice → autobusová stanice | EMPTY | hand | 13:58 15:35 16:53(-) 19:05(-) | 14:00 15:35 16:35 | FIXABLE: every 480 0:35 6:00 7:35 (3 exact over the day) |
| 742 | 742 | 480 | Bor, autobusová stanice → autobusová stanice | EMPTY | hand | 14:34(-) 16:15 18:15 19:45(-) | 14:15 16:15 18:15 | FIXABLE: every 480 0:15 2:15 6:15 (3 exact over the day) |
| 743 | 743 | 480 | Staré Sedlo, Darmyšl → autobusová stanice | EMPTY | hand | 13:11(-) 15:11 | 13:06 15:10 | FIXABLE: every 480 5:06 7:10 (2 exact over the day) |
| 743 | 743 Lužná | 480 | Staré Sedlo, Darmyšl → autobusová stanice | EMPTY | hand | 17:02(-) |  | IRREGULAR |
| 745 | 745 | 90 | Rozvadov, horní zastávka → autobusová stanice | EMPTY | hand | 16:17(-) | 15:50 16:25 | FIXABLE: every 480 0:25 7:50 (2 exact over the day) |
| 745 | 745 Přimda | 480 | Bor, autobusová stanice → Přimda | EMPTY | hand | 13:35 15:40 17:35(-) | 13:35 14:55 15:40 16:52 17:50 18:40 | FIXABLE: every 480 0:52 1:50 2:40 5:35 6:55 7:40 (6 exact over the day) |
| 745 | 745 Přimda | 480 | Přimda → autobusová stanice | FEWER | hand | 14:15 17:10 18:05 | 13:14 14:15 16:04 16:39 17:10 18:05 19:24 | FIXABLE: every 480 0:04 0:39 1:10 2:05 3:24 5:14 6:15 (7 exact over the day) |
| 749 | 749 | 120 | Tachov, autobusové nádraží → Dlouhý Újezd | EMPTY | hand | 15:10(-) | 13:54 15:20 | FIXABLE: every 480 5:54 7:20 (2 exact over the day) |
| 749 | 749 | 120 | Dlouhý Újezd → autobusové nádraží | EMPTY | hand | 15:21(-) | 14:03 15:31 | FIXABLE: every 180 0:31 2:03 (2 exact over the day) |
| 755 | 749 + 755 | 480 | Tachov, autobusové nádraží → Dlouhý Újezd | FEWER | hand | 13:54 | 13:10 13:54 15:20 17:10 | FIXABLE: every 480 1:10 5:10 5:54 7:20 (4 exact over the day) |
| 755 | 749 + 755 | 480 | Dlouhý Újezd → u Rybeny | FEWER | hand | 14:03 | 13:21 14:03 15:31 17:21 | FIXABLE: every 480 1:21 5:21 6:03 7:31 (4 exact over the day) |
| 750 | 750 | 60 | Lesná → autobusové nádraží | EMPTY | hand | 15:37(-) 16:37 | 15:50 16:40 | FIXABLE: every 160 0:40 2:30 (2 exact over the day) |
| 753 | 753 | 480 | Třemešné, Pavlíkov → autobusové nádraží | EMPTY | hand | 13:55(-) |  | IRREGULAR |
| 753 | 753 Třemešné | 480 | Tachov, autobusové nádraží → Třemešné | FEWER | hand | 15:50 | 12:50 14:55 15:50 | FIXABLE: every 480 4:50 6:55 7:50 (3 exact over the day) |
| 753 | 753 Třemešné | 480 | Třemešné → autobusové nádraží | EMPTY | hand | 16:46(-) | 16:13 | FIXABLE: every 480 0:13 (1 exact over the day) |
| 753 | 753 Tisová | 480 | Tachov, autobusové nádraží → Přimda | FEWER | hand | 16:50 | 14:55 15:50 16:50 | FIXABLE: every 480 0:50 6:55 7:50 (3 exact over the day) |
| 753 | 753 Tisová | 480 | Přimda → autobusové nádraží | EMPTY | hand | 17:28(-) | 16:25 | FIXABLE: every 480 0:25 (1 exact over the day) |
| 754 | 754 | 120 | Tachov, Urbanity Campus → Branka | EMPTY | hand | 16:06(-) |  | IRREGULAR |
| 754 | 754 | 120 | Halže, Branka → u Rybeny | EMPTY | hand | 16:42(-) |  | IRREGULAR |
| 754 | 754 | 120 | Halže → Urbanity Campus | EMPTY | hand | 15:30(-) | 15:40 16:40 17:25 | FIXABLE: every 360 3:40 4:40 5:25 (4 exact over the day) |
| 757 | 757 | 240 | Tachov, u Rybeny → autobusová stanice | EMPTY | hand | 15:26(-) 19:26(-) |  | IRREGULAR |
| 757 | 757 | 240 | Planá, autobusová stanice → u Rybeny | EMPTY | hand | 12:05(-) 16:05 | 16:05 | FIXABLE: every 480 0:05 (1 exact over the day) |
| 764 | 764 | 480 | Tachov, autobusové nádraží → Branka | EMPTY | hand | 16:00 19:00(-) | 16:00 | FIXABLE: every 480 0:00 (2 exact over the day) |
| 758 | 758 | 480 | Chodová Planá, Boněnov → autobusová stanice | EMPTY | hand | 15:05 16:05 17:04(-) | 15:05 16:05 17:00 | FIXABLE: every 480 0:05 1:00 7:05 (3 exact over the day) |
| 495712 | MHD Tachov | 60 | Tachov, sídliště západ → točna | EMPTY | hand | 15:00(-) 16:00 | 14:10 15:10 16:00 | FIXABLE: every 120 0:00 0:10 1:10 (7 exact over the day) |
| 495712 | MHD Tachov | 60 | Tachov, Oldřichov, točna → sídliště západ | EMPTY | hand | 14:32(-) 15:32(-) | 15:39 | FIXABLE: every 160 2:19 (1 exact over the day) |
| 495712 | MHD Tachov Rotarex | 480 | Tachov, sídliště západ → točna | EMPTY | hand | 13:05(-) 14:47(-) | 12:00 13:10 16:00 17:15 18:10 | FIXABLE: every 480 0:00 1:15 2:10 4:00 5:10 (6 exact over the day) |
| 495712 | MHD Tachov Rotarex | 480 | Tachov, Oldřichov, točna → sídliště západ | FEWER | hand | 14:07 15:39 | 12:35 14:07 15:39 16:35 17:40 18:35 | FIXABLE: every 360 0:35 2:07 3:39 4:35 5:40 (6 exact over the day) |

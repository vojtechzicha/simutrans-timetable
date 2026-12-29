# Step 4 audit, ODIS regional sheets

Timed legs: 104; ok 43, EMPTY 54, MORE 0, FEWER 7; failing legs FIXABLE 48, IRREGULAR 13. (-) = window slot without a real departure within 3 min.

## pisecko: 104 timed legs, 43 ok, 54 EMPTY, 0 MORE, 7 FEWER (0 auto, 104 hand); failing: 48 FIXABLE, 13 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 805 | 805 | 120 | Písek, Dobešice, SNOP → autobusové nádraží | EMPTY | hand | 16:02(-) |  | IRREGULAR |
| 805 | 805 Maletice | 120 | Písek, autobusové nádraží → autobusové nádraží | EMPTY | hand | 17:01(-) | 15:42 16:12 16:30 17:12 | FIXABLE: every 120 0:12 0:30 1:12 1:42 (11 exact over the day) |
| 899 | 899 | 240 | Písek, autobusové nádraží → autobusové nádraží | EMPTY | hand | 14:20(-) 18:20(-) |  | IRREGULAR |
| 899 | 899 | 240 | České Budějovice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 12:20(-) 16:20 | 15:20 16:20 | FIXABLE: every 480 0:20 7:20 (2 exact over the day) |
| 871 | 871 Milenovice | 480 | Protivín, železniční stanice → železniční stanice | EMPTY | hand | 13:46(-) |  | IRREGULAR |
| 871 | 871 Milenovice | 480 | Protivín, železniční stanice → autobusové nádraží | FEWER | hand | 14:10 | 12:05 13:00 14:05 14:10 15:00 16:05 17:05 | FIXABLE: every 480 0:05 1:05 4:05 5:00 6:05 6:10 7:00 (8 exact over the day) |
| 807 | 807 Bavorov | 480 | Písek, autobusové nádraží → náměstí | EMPTY | hand | 16:40 19:30(-) | 16:40 | FIXABLE: every 480 0:40 (1 exact over the day) |
| 807 | 807 Bavorov | 480 | Bavorov, náměstí → autobusové nádraží | EMPTY | hand | 12:37 17:45(-) | 12:37 | FIXABLE: every 480 4:37 (1 exact over the day) |
| 828 | 828 SNOP | 480 | Písek, autobusové nádraží → Albrechtice nad Vltavou | EMPTY | hand | 15:47(-) | 15:40 | FIXABLE: every 480 7:40 (1 exact over the day) |
| 808 | 808 | 60 | Písek, autobusové nádraží → náměstí | EMPTY | hand | 16:10(-) 17:10(-) | 16:40 | FIXABLE: every 90 0:10 (3 exact over the day) |
| 808 | 808 | 60 | Štěkeň, náměstí → autobusové nádraží | EMPTY | hand | 15:40(-) 16:40(-) | 16:08 | FIXABLE: every 480 0:08 (1 exact over the day) |
| 810 | 810 | 80 | Písek, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:35 14:55(-) | 13:35 15:20 | FIXABLE: every 120 1:20 1:35 (3 exact over the day) |
| 810 | 810 | 80 | Strakonice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 14:39(-) | 14:35 15:00 | FIXABLE: every 120 0:35 1:00 (3 exact over the day) |
| 810 | 810 Oldřichov | 120 | Písek, autobusové nádraží → autobusové nádraží | EMPTY | hand | 15:10(-) | 14:05 14:50 | FIXABLE: every 240 2:05 2:50 (3 exact over the day) |
| 810 | 810 Oldřichov | 120 | Strakonice, autobusové nádraží → autobusové nádraží | EMPTY | hand | 14:14(-) | 13:40 | FIXABLE: every 480 5:40 (1 exact over the day) |
| 815 | 815 | 60 | Blatná, železniční stanice → autobusové nádraží | EMPTY | hand | 16:00 17:00(-) | 16:00 | FIXABLE: every 90 1:00 (4 exact over the day) |
| 816 | 816 | 90 | Písek, autobusové nádraží → náměstí | EMPTY | hand | 16:45(-) | 17:25 | FIXABLE: every 480 1:25 (1 exact over the day) |
| 816 | 816 | 90 | Mirovice, náměstí → autobusové nádraží | EMPTY | hand | 16:25(-) | 15:43 16:30 | FIXABLE: every 480 0:30 7:43 (2 exact over the day) |
| 817 | 817 | 480 | Písek, autobusové nádraží → U rybníka | EMPTY | hand | 17:30(-) |  | IRREGULAR |
| 817 | 817 Zlivice | 480 | Písek, autobusové nádraží → Zlivice | FEWER | hand | 14:15 | 14:15 15:15 17:30 | FIXABLE: every 480 1:30 6:15 7:15 (3 exact over the day) |
| 817 | 817 Zlivice | 480 | Kostelec nad Vltavou, U rybníka → autobusové nádraží | EMPTY | hand | 17:00(-) |  | IRREGULAR |
| 818 | 818 | 120 | Písek [PI], železniční stanice → Zvíkovské Podhradí | EMPTY | hand | 17:22(-) | 17:12 | FIXABLE: every 480 1:12 (1 exact over the day) |
| 818 | 818 | 120 | Zvíkovské Podhradí → železniční stanice | EMPTY | hand | 16:05(-) | 16:10 | FIXABLE: every 120 0:10 (2 exact over the day) |
| 818 | 818 Vojníkov | 480 | Písek, autobusové nádraží → autobusové nádraží | EMPTY | hand | 14:35(-) |  | IRREGULAR |
| 820 | 820 | 60 | Písek, autobusové nádraží → autobusové stanoviště | EMPTY | hand | 14:05(-) 15:05 | 14:00 15:03 | FIXABLE: every 60 :00 (3 exact over the day) |
| 820 | 820 + 866 | 480 | Bernartice [PI], náměstí → rozcestí 0.3 | FEWER | hand | 13:00 | 13:00 15:13 17:16 | FIXABLE: every 480 1:16 5:00 7:13 (3 exact over the day) |
| 820 | 820 + 866 | 480 | Písek, autobusové nádraží → rozcestí 0.3 | FEWER | hand | 14:40 | 12:15 13:00 14:00 14:40 15:03 16:20 17:10 | FIXABLE: every 480 0:20 1:10 4:15 5:00 6:00 6:40 7:03 (8 exact over the day) |
| 825 | 825 | 80 | Písek, autobusové nádraží → autobusové nádraží | EMPTY | hand | 14:00(-) 15:20(-) | 14:15 15:40 | FIXABLE: every 480 6:15 7:40 (3 exact over the day) |
| 825 | 825 | 80 | Týn nad Vltavou, autobusové nádraží → autobusové nádraží | EMPTY | hand | 13:55(-) 15:15(-) | 14:50 15:35 | FIXABLE: every 180 0:35 2:50 (3 exact over the day) |
| 825 | 825 Újezd | 480 | Albrechtice nad Vltavou → autobusové nádraží | EMPTY | hand | 15:13(-) |  | IRREGULAR |
| 825 | 825 Újezd | 480 | Týn nad Vltavou, autobusové nádraží → Albrechtice nad Vltavou | EMPTY | hand | 17:15(-) |  | IRREGULAR |
| 840 | 840 | 120 | Temelín, ETE autobusová stanice → autobusové stanoviště | EMPTY | hand | 17:25(-) |  | IRREGULAR |
| 842 | 842 Zvíkov | 480 | Milevsko, autobusové stanoviště → Zvíkovské Podhradí | FEWER | hand | 13:33 | 13:33 15:12 17:12 | FIXABLE: every 480 1:12 5:33 7:12 (4 exact over the day) |
| 842 | 842 Zvíkov | 480 | Zvíkovské Podhradí → autobusové stanoviště | FEWER | hand | 14:05 | 13:03 14:05 16:38 | FIXABLE: every 480 0:38 5:03 6:05 (4 exact over the day) |
| 844 | 844 | 120 | Kovářov → autobusové stanoviště | EMPTY | hand | 16:05(-) | 15:55 | FIXABLE: every 480 7:55 (1 exact over the day) |
| 845 | 845 | 480 | Mirovice, náměstí → autobusové stanoviště | EMPTY | hand | 13:20 16:05 18:35(-) | 13:20 16:05 | FIXABLE: every 480 0:05 5:20 (2 exact over the day) |
| 851 | 851 | 480 | Kovářov → Kovářov | EMPTY | hand | 13:30 15:55(-) 18:05(-) | 13:30 | FIXABLE: every 480 5:30 (1 exact over the day) |
| 853 | 853 + 856 | 90 | Milevsko, autobusové stanoviště → pošta | EMPTY | hand | 16:50(-) | 17:15 | FIXABLE: every 480 1:15 (1 exact over the day) |
| 853 | 853 + 856 | 90 | Chyšky, pošta → autobusové stanoviště | EMPTY | hand | 16:03(-) | 15:55 | FIXABLE: every 480 7:55 (1 exact over the day) |
| 858 | 858 Staňkův dvůr | 480 | Milevsko, autobusové stanoviště → Nadějkov | EMPTY | hand | 13:55(-) |  | IRREGULAR |
| 858 | 858 Staňkův dvůr | 480 | Nadějkov → autobusové stanoviště | EMPTY | hand | 14:50(-) | 12:35 14:00 16:00 | FIXABLE: every 480 0:00 4:35 6:00 (3 exact over the day) |
| 865 | 865 | 90 | Bernartice [PI], náměstí → autobusové nádraží | EMPTY | hand | 14:50(-) | 14:55 15:48 | FIXABLE: every 480 6:55 7:48 (2 exact over the day) |
| 865 | 865 | 90 | Bechyně, autobusové nádraží → náměstí | EMPTY | hand | 14:10 15:40(-) | 14:10 15:20 | FIXABLE: every 180 0:20 2:10 (3 exact over the day) |
| 868 | 868 | 480 | Bernartice [PI], náměstí → Rataje [TA] | EMPTY | hand | 13:00 14:55 16:52(-) | 13:00 14:55 | FIXABLE: every 480 5:00 6:55 (2 exact over the day) |
| 868 | 868 | 480 | Rataje [TA] → náměstí | EMPTY | hand | 13:09 15:04 17:01(-) | 13:09 15:04 | FIXABLE: every 480 5:09 7:04 (2 exact over the day) |
| 868 | 868 | 480 | Bernartice [PI], náměstí → náměstí | EMPTY | hand | 13:45 15:55 17:11(-) | 13:45 15:55 17:00 | FIXABLE: every 480 1:00 5:45 7:55 (3 exact over the day) |
| 868 | 868 | 480 | Stádlec, náměstí → náměstí | EMPTY | hand | 14:10 16:25 17:38(-) | 14:10 16:25 | FIXABLE: every 480 0:25 6:10 (2 exact over the day) |
| 874 | 874 | 480 | Mirovice, náměstí → náměstí | EMPTY | hand | 15:20(-) |  | IRREGULAR |
| 875 | 876 + 875 | 120 | Blatná, Sádlov → náměstí | EMPTY | hand | 17:17(-) |  | IRREGULAR |
| 875 | 876 + 875 | 120 | Mirovice, náměstí → náměstí | EMPTY | hand | 16:10(-) |  | IRREGULAR |
| 875 | 875 | 480 | Mirovice, náměstí → Sádlov | FEWER | hand | 13:15 15:20 | 12:40 13:15 15:20 16:20 18:30 | FIXABLE: every 480 0:20 2:30 4:40 5:15 7:20 (5 exact over the day) |
| 875 | 875 | 480 | Blatná, Sádlov → náměstí | EMPTY | hand | 14:18 15:55(-) | 14:18 | FIXABLE: every 480 6:18 (1 exact over the day) |
| 878 | 878 | 480 | Kožlí u Orlíka → u kostela | EMPTY | hand | 13:47(-) 15:45 | 15:45 | FIXABLE: every 480 7:45 (1 exact over the day) |
| 365090 | MHD Písek 90 | 60 | Písek [PI], železniční stanice → železniční stanice | EMPTY | hand | 16:20 17:20(-) | 16:20 | FIXABLE: every 120 0:20 (3 exact over the day) |
| 365093 | MHD Písek 93 | 90 | Písek, Dobešice → Hradiště | EMPTY | hand | 15:43(-) 17:13 | 16:16 17:14 | FIXABLE: every 60 :14 (4 exact over the day) |
| 365095 | MHD Písek 95 | 80 | Písek, Smrkovice → Dobešice | EMPTY | hand | 15:55(-) 17:15(-) | 15:47 16:52 17:23 | FIXABLE: every 144 0:04 0:35 1:23 (4 exact over the day) |
| 365095 | MHD Písek 95 | 80 | Písek, Dobešice → Smrkovice | EMPTY | hand | 16:35(-) | 16:18 | FIXABLE: every 72 0:42 (1 exact over the day) |
| 365096 | MHD Písek 96 | 90 | Písek, Hradiště → Nezamyslova | EMPTY | hand | 13:37(-) 15:07(-) | 13:27 14:36 | FIXABLE: every 480 5:27 6:36 (2 exact over the day) |
| 365096 | MHD Písek 96 | 90 | Písek, Nezamyslova → Hradiště | EMPTY | hand | 14:25(-) | 13:59 15:08 | FIXABLE: every 480 5:59 7:08 (2 exact over the day) |
| 366850 | MHD Milevsko 850 | 60 | Milevsko, autobusové stanoviště → Nádraží ČD | EMPTY | hand | 15:06(-) 16:06(-) | 14:52 15:15 16:00 16:36 | FIXABLE: every 120 0:00 0:36 0:52 1:15 (5 exact over the day) |
| 366850 | MHD Milevsko 850 | 60 | Milevsko, Nádraží ČD → autobusové stanoviště | EMPTY | hand | 15:35 16:35(-) | 15:07 15:35 16:25 | FIXABLE: every 120 0:25 1:07 1:35 (6 exact over the day) |

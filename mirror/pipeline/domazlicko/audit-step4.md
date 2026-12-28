# Step 4 audit, ODIS regional sheets

Timed legs: 108; ok 52, EMPTY 49, MORE 0, FEWER 7; failing legs FIXABLE 52, IRREGULAR 4. (-) = window slot without a real departure within 3 min.

## domazlicko: 108 timed legs, 52 ok, 49 EMPTY, 0 MORE, 7 FEWER (0 auto, 108 hand); failing: 52 FIXABLE, 4 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 621 | 621 | 60 | Plzeň, Terminál Hlavní nádraží → Poděbradova | EMPTY | hand | 13:30(-) 14:30(-) | 13:35 14:40 | FIXABLE: every 120 0:40 1:35 (5 exact over the day) |
| 631 | 631 + 648 | 480 | Horšovský Týn, Horní Metelsko, kaplička → Vlakové nádraží | FEWER | hand | 14:00 | 14:00 14:44 15:33 16:44 | FIXABLE: every 480 0:44 6:00 6:44 7:33 (5 exact over the day) |
| 648 | 648 | 480 | Horšovský Týn, Pivovarská ulice → Tasnovice | EMPTY | hand | 14:20 15:15 16:18(-) | 14:20 15:15 | FIXABLE: every 480 6:20 7:15 (2 exact over the day) |
| 648 | 648 | 480 | Horšovský Týn, Tasnovice → Pivovarská ulice | EMPTY | hand | 14:40 15:35(-) 16:38 | 14:38 16:38 | FIXABLE: every 480 0:38 6:38 (2 exact over the day) |
| 642 | 642 | 90 | Horšovský Týn, Pivovarská ulice → Babice | EMPTY | hand | 15:40(-) 17:10(-) | 17:25 | FIXABLE: every 480 1:25 (1 exact over the day) |
| 642 | 642 | 90 | Hostouň, Babice → Pivovarská ulice | EMPTY | hand | 16:31(-) | 16:11 | FIXABLE: every 480 0:11 (1 exact over the day) |
| 644 | 644 | 480 | Horšovský Týn, Oplotec → Pivovarská ulice | EMPTY | hand | 14:35(-) 16:00 | 14:30 15:58 | FIXABLE: every 480 6:30 7:58 (3 exact over the day) |
| 644 | 644 Horní Metelsko | 480 | Horšovský Týn, Oplotec → Pivovarská ulice | EMPTY | hand | 13:30 17:46(-) | 13:30 | FIXABLE: every 480 5:30 (1 exact over the day) |
| 645 | 645 | 480 | Horšovský Týn, Pivovarská ulice → Ostromeč | EMPTY | hand | 12:45 13:52 16:20 17:27(-) | 12:45 13:52 16:20 17:17 | FIXABLE: every 480 0:20 1:17 4:45 5:52 (4 exact over the day) |
| 645 | 645 | 480 | Velký Malahov, Ostromeč → Pivovarská ulice | EMPTY | hand | 13:35 14:51 17:11(-) 18:18(-) | 13:35 14:51 | FIXABLE: every 480 5:35 6:51 (2 exact over the day) |
| 645 | 645 Velký Malahov | 480 | Horšovský Týn, Pivovarská ulice → Velký Malahov | FEWER | hand | 15:20 | 12:45 13:52 15:20 16:20 17:17 | FIXABLE: every 480 0:20 1:17 4:45 5:52 7:20 (5 exact over the day) |
| 646 | 646 | 480 | Staňkov, železniční stanice → Pivovarská ulice | EMPTY | hand | 14:10 15:05 16:01(-) 16:53 19:53(-) | 14:10 15:05 16:50 | FIXABLE: every 480 0:50 6:10 7:05 (3 exact over the day) |
| 647 | 647 | 480 | Horšovský Týn, Pivovarská ulice → Lštění | FEWER | hand | 12:25 16:10 | 12:25 14:58 16:10 17:00 | FIXABLE: every 480 0:10 1:00 4:25 6:58 (4 exact over the day) |
| 647 | 647 | 480 | Blížejov, Lštění → Pivovarská ulice | EMPTY | hand | 12:59 16:35(-) | 12:59 | FIXABLE: every 480 4:59 (1 exact over the day) |
| 647 | 647 | 480 | Horšovský Týn, Pivovarská ulice → Hradiště u Domažlic | EMPTY | hand | 14:58 17:15(-) | 14:58 17:00 | FIXABLE: every 480 1:00 6:58 (2 exact over the day) |
| 647 | 647 | 480 | Hradiště u Domažlic → Pivovarská ulice | EMPTY | hand | 15:40 17:57(-) | 15:40 | FIXABLE: every 480 7:40 (1 exact over the day) |
| 842 | 842 | 480 | Domažlice, Poděbradova → železniční stanice | EMPTY | hand | 12:25(-) 13:25 18:15 | 13:25 18:15 | FIXABLE: every 480 2:15 5:25 (2 exact over the day) |
| 842 | 842 | 480 | Holýšov, železniční stanice → Poděbradova | EMPTY | hand | 13:44 15:00 19:15(-) | 13:44 15:00 19:05 | FIXABLE: every 480 3:05 5:44 7:00 (3 exact over the day) |
| 576 | 576 | 120 | Staňkov, železniční stanice → II | EMPTY | hand | 16:35(-) | 16:12 17:00 | FIXABLE: every 48 :12 (2 exact over the day) |
| 576 | 576 | 120 | Staňkov, Krchleby, II → železniční stanice | EMPTY | hand | 16:45(-) | 16:40 17:17 | FIXABLE: every 480 0:40 1:17 (2 exact over the day) |
| 821 | 821 | 60 | Domažlice, Poděbradova → Terminál-nádraží | EMPTY | hand | 13:03(-) 14:03(-) | 13:31 | FIXABLE: every 240 1:31 (2 exact over the day) |
| 821 | 821 | 60 | Klatovy, Terminál-nádraží → Poděbradova | EMPTY | hand | 13:00(-) 14:00(-) | 13:33 14:33 | FIXABLE: every 144 0:09 1:33 (2 exact over the day) |
| 821 | 821 Kdyně | 60 | Domažlice, Poděbradova → autobusová stanice | FEWER | hand | 13:33 14:33 | 13:03 13:31 13:53 14:13 14:33 | FIXABLE: every 60 :03 :31 :33 (18 exact over the day) |
| 821 | 821 Kdyně | 60 | Kdyně, autobusová stanice → Poděbradova | EMPTY | hand | 13:05(-) 14:05(-) | 13:00 13:25 13:45 14:13 14:25 | FIXABLE: every 160 0:05 0:25 0:53 1:05 2:20 (7 exact over the day) |
| 821 | 821 Zahořany | 240 | Domažlice, Poděbradova → autobusová stanice | EMPTY | hand | 13:53 17:53(-) | 13:53 18:03 | FIXABLE: every 480 2:03 5:53 (2 exact over the day) |
| 821 | 821 Zahořany | 240 | Kdyně, autobusová stanice → Poděbradova | EMPTY | hand | 14:25 18:25(-) | 14:25 | FIXABLE: every 480 6:25 (1 exact over the day) |
| 833 | 833 | 60 | Domažlice, Poděbradova → Poděbradova | FEWER | hand | 15:38 16:38 | 15:38 16:08 16:38 17:12 | FIXABLE: every 120 0:08 0:38 1:12 1:38 (7 exact over the day) |
| 833 | 833 Všeruby | 480 | Domažlice, Poděbradova → Všeruby (okres Domažlice) | EMPTY | hand | 12:12(-) 15:12 17:12 | 15:12 17:12 | FIXABLE: every 480 1:12 7:12 (2 exact over the day) |
| 833 | 833 Všeruby | 480 | Všeruby (okres Domažlice) → Poděbradova | EMPTY | hand | 12:51 15:51 17:51(-) | 12:48 15:50 | FIXABLE: every 480 4:48 7:50 (2 exact over the day) |
| 831 | 831 | 90 | Domažlice, Vlakové nádraží → celnice | EMPTY | hand | 15:45(-) 17:15(-) | 16:15 | FIXABLE: every 480 0:15 (1 exact over the day) |
| 831 | 831 | 90 | Česká Kubice, Folmava, celnice → Vlakové nádraží | EMPTY | hand | 16:20(-) | 16:47 | FIXABLE: every 480 0:47 (1 exact over the day) |
| 861 | 861 | 90 | Domažlice, Poděbradova → škola | EMPTY | hand | 16:35(-) | 16:45 | FIXABLE: every 90 0:15 (2 exact over the day) |
| 861 | 861 | 90 | Koloveč, škola → Poděbradova | EMPTY | hand | 15:40(-) 17:10(-) |  | IRREGULAR |
| 862 | 862 | 480 | Domažlice, Poděbradova → škola | EMPTY | hand | 14:35 19:45(-) | 14:35 | FIXABLE: every 480 6:35 (1 exact over the day) |
| 862 | 862 | 480 | Koloveč → Poděbradova | EMPTY | hand | 12:35(-) 15:50 | 13:10 15:50 | FIXABLE: every 480 5:10 7:50 (2 exact over the day) |
| 863 | 863 | 60 | Zahořany, Oprechtice, náves → Poděbradova | EMPTY | hand | 15:37(-) 16:37(-) | 16:29 | FIXABLE: every 120 0:29 (2 exact over the day) |
| 834 | 834 | 480 | Kdyně, autobusová stanice → Mlýneček | EMPTY | hand | 12:13 15:27(-) | 12:13 14:41 15:13 | FIXABLE: every 480 4:13 6:41 7:13 (3 exact over the day) |
| 834 | 834 | 480 | Kdyně, autobusová stanice → Mlýneček | EMPTY | hand | 14:30(-) 17:10 | 17:10 | FIXABLE: every 480 1:10 (1 exact over the day) |
| 834 | 834 | 480 | Mrákov, Mlýneček → autobusová stanice | EMPTY | hand | 14:57(-) 17:37(-) |  | IRREGULAR |
| 835 | 835 | 480 | Kdyně, autobusová stanice → Hyršov | EMPTY | hand | 14:25 15:32(-) 18:40 | 14:25 15:25 18:40 | FIXABLE: every 480 2:40 6:25 7:25 (3 exact over the day) |
| 835 | 835 | 480 | Všeruby (okres Domažlice), Hyršov → autobusová stanice | EMPTY | hand | 13:04(-) 15:05 16:07 | 15:05 16:07 | FIXABLE: every 480 0:07 7:05 (2 exact over the day) |
| 871 | 871 | 480 | Černíkov → autobusová stanice | EMPTY | hand | 13:04 15:44(-) | 13:02 | FIXABLE: every 480 5:02 (1 exact over the day) |
| 872 | 872 | 480 | Černíkov → autobusová stanice | EMPTY | hand | 13:16(-) 15:45 17:42(-) | 15:45 | FIXABLE: every 480 7:45 (1 exact over the day) |
| 874 | 874 | 480 | Pocinovice, Orlovice → autobusová stanice | EMPTY | hand | 15:35(-) |  | IRREGULAR |
| 634 | 634 | 60 | Domažlice, Vlakové nádraží → obecní úřad | EMPTY | hand | 15:36(-) 16:36(-) | 16:41 | FIXABLE: every 480 0:41 (1 exact over the day) |
| 634 | 634 | 60 | Díly, obecní úřad → Vlakové nádraží | EMPTY | hand | 15:40(-) 16:40(-) | 15:50 16:50 | FIXABLE: every 90 0:20 (2 exact over the day) |
| 641 | 641 | 60 | Klenčí pod Čerchovem, škola → Pec | EMPTY | hand | 16:00(-) 17:00(-) |  | IRREGULAR |
| 641 | 641 | 60 | Pec → škola | EMPTY | hand | 15:40(-) 16:40(-) | 15:45 16:45 | FIXABLE: every 60 :45 (3 exact over the day) |
| 639 | 639 | 480 | Nemanice, Novosedelské Hutě → nádraží | EMPTY | hand | 12:28 14:37 16:35 18:31(-) | 12:28 14:37 16:35 | FIXABLE: every 480 0:35 4:28 6:37 (3 exact over the day) |
| 635 | 633 + 635 | 480 | Domažlice, Vlakové nádraží → bytovky | FEWER | hand | 12:03 | 12:03 13:35 14:36 15:35 16:40 17:32 | FIXABLE: every 360 0:03 2:36 3:35 4:40 5:32 (6 exact over the day) |
| 637 | 637 | 120 | Poběžovice, železniční stanice → Vranov | EMPTY | hand | 16:52(-) | 17:26 | FIXABLE: every 480 1:26 (1 exact over the day) |
| 637 | 637 | 120 | Mnichov, Vranov → železniční stanice | EMPTY | hand | 17:08(-) | 16:32 | FIXABLE: every 480 0:32 (1 exact over the day) |
| 632 | 632 | 480 | Bělá nad Radbuzou, město → Hostouň | EMPTY | hand | 15:17 17:40(-) | 15:17 | FIXABLE: every 480 7:17 (1 exact over the day) |
| 632 | 632 | 480 | Hostouň → město | EMPTY | hand | 15:48 18:02(-) | 15:48 | FIXABLE: every 480 7:48 (1 exact over the day) |
| 405611 | MHD Domažlice 611 | 60 | Domažlice, nová nemocnice → závodiště | FEWER | hand | 14:10 15:10 | 13:45 14:10 15:10 15:28 | FIXABLE: every 144 0:46 1:04 1:45 2:10 (4 exact over the day) |
| 405611 | MHD Domažlice 611 | 60 | Domažlice, Cihlářská, závodiště → nová nemocnice | EMPTY | hand | 13:40(-) 14:40 | 14:40 15:35 | FIXABLE: every 288 0:16 1:11 (3 exact over the day) |

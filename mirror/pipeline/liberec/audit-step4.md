# Step 4 audit, ODIS regional sheets

Timed legs: 80; ok 26, EMPTY 53, MORE 0, FEWER 1; failing legs FIXABLE 54, IRREGULAR 0. (-) = window slot without a real departure within 3 min.

## liberec: 80 timed legs, 26 ok, 53 EMPTY, 0 MORE, 1 FEWER (0 auto, 80 hand); failing: 54 FIXABLE, 0 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 545011 | 11 | 15 | Jablonec nad Nisou, Tyršovy sady → Viadukt | EMPTY | hand | 15:08 15:23 15:38 15:53 16:08 16:23 16:38(-) 16:53(-) | 15:08 15:23 15:38 15:53 16:08 16:23 | FIXABLE: every 90 0:23 0:38 0:53 1:08 1:23 (44 exact over the day) |
| 545012 | 12 | 10 | Liberec, Zelené Údolí → Letná | EMPTY | hand | 15:05(-) 15:15 15:25 15:35 15:45 15:55 16:05 16:15(-) 16:25 16:35(-) 16:45(-) 16:55 | 15:15 15:25 15:35 15:45 15:56 16:08 16:24 16:40 16:56 | FIXABLE: every 96 0:08 0:24 0:40 0:56 1:01 1:11 1:21 1:32 (28 exact over the day) |
| 545012 | 12 | 10 | Liberec, Pavlovice, Letná → Zelené Údolí | EMPTY | hand | 15:02(-) 15:12 15:22 15:32 15:42(-) 15:52 16:02(-) 16:12 16:22(-) 16:32(-) 16:42 16:52(-) | 15:06 15:14 15:22 15:30 15:46 15:54 16:10 16:26 16:42 16:58 | FIXABLE: every 80 0:10 0:26 0:42 0:50 0:58 1:06 1:14 (16 exact over the day) |
| 545012 | 12 Broumovská | 60 | Liberec, Broumovská → Letná | EMPTY | hand | 13:07(-) 14:07(-) 15:07(-) 16:07(-) 17:07(-) 18:07(-) | 13:41 14:12 15:02 18:45 | FIXABLE: every 360 0:45 1:41 2:12 3:02 (5 exact over the day) |
| 545012 | 12 Broumovská | 60 | Liberec, Pavlovice, Letná → Broumovská | EMPTY | hand | 13:37 14:37(-) 15:37 16:37(-) 17:37(-) 18:37 | 13:03 13:39 14:26 15:38 18:02 18:35 | FIXABLE: every 360 0:02 0:35 1:03 1:39 2:26 3:38 (7 exact over the day) |
| 545013 | 13 | 24 | Liberec, Doubí, sídliště → Škola Kateřinky | EMPTY | hand | 14:20 14:44(-) 15:08(-) 15:32 15:56(-) | 14:20 15:33 | FIXABLE: every 96 1:09 (2 exact over the day) |
| 545013 | 13 | 24 | Liberec, Škola Kateřinky → sídliště | EMPTY | hand | 14:25 14:49(-) 15:13 15:37(-) 16:01(-) | 14:25 14:43 15:13 16:19 | FIXABLE: every 144 0:01 0:19 0:49 1:55 (4 exact over the day) |
| 545014 | 14 | 30 | Liberec, Fügnerova → Globus | EMPTY | hand | 13:18 13:48(-) 14:18 14:48(-) | 13:19 14:18 15:05 | FIXABLE: every 160 0:58 1:45 2:39 (3 exact over the day) |
| 545014 | 14 | 30 | Liberec, Růžodol I, Globus → Fügnerova | EMPTY | hand | 13:18 13:48(-) 14:18(-) 14:48 | 13:18 13:52 14:49 | FIXABLE: every 288 0:25 3:42 4:16 (4 exact over the day) |
| 545015 | 15 | 60 | Liberec, Fügnerova → kostel | EMPTY | hand | 13:30 13:45(-) 14:15 14:30(-) 14:45(-) 15:15 | 13:30 14:15 14:40 14:50 15:15 | FIXABLE: every 120 0:15 0:40 0:50 1:15 1:30 (10 exact over the day) |
| 545015 | 15 | 60 | Liberec, Harcov, kostel → Fügnerova | EMPTY | hand | 13:30 13:45(-) 14:00(-) 14:30(-) 14:45(-) 15:00 | 13:27 13:53 14:39 15:00 15:15 | FIXABLE: every 120 0:39 1:00 1:15 1:27 1:53 (8 exact over the day) |
| 545015 | 15 Myslivna | 60 | Liberec, Harcov, Myslivna → Fügnerova | EMPTY | hand | 13:17(-) 14:17 15:17(-) 16:17 17:17(-) 18:17 | 13:35 14:16 16:16 17:26 18:15 | FIXABLE: every 360 0:15 1:35 2:16 4:16 5:26 (5 exact over the day) |
| 545016 | 16 | 60 | Liberec, Fügnerova → Karlov pod Ještědem | EMPTY | hand | 15:44(-) 16:44 | 16:45 | FIXABLE: every 480 0:45 (1 exact over the day) |
| 545016 | 16 | 60 | Liberec, Karlov pod Ještědem → Fügnerova | EMPTY | hand | 16:04(-) 17:04 | 17:04 | FIXABLE: every 480 1:04 (1 exact over the day) |
| 545016 | 16 Machnín | 60 | Liberec, Machnín, železniční zastávka → Fügnerova | EMPTY | hand | 15:40(-) 16:40 | 15:12 15:35 16:41 | FIXABLE: every 160 0:41 1:52 2:15 (3 exact over the day) |
| 545018 | 18 | 60 | Liberec, Fügnerova → Škola Kateřinky | EMPTY | hand | 14:55 15:55(-) | 14:55 | FIXABLE: every 480 6:55 (1 exact over the day) |
| 545018 | 18 | 60 | Liberec, Škola Kateřinky → Fügnerova | EMPTY | hand | 15:15 16:15(-) | 15:16 | FIXABLE: every 480 7:16 (1 exact over the day) |
| 545018 | 18 Škola Kateřinky | 60 | Liberec, Škola Kateřinky → Fügnerova | EMPTY | hand | 14:47 15:47(-) | 14:42 14:42 14:45 15:37 15:37 16:37 | FIXABLE: every 480 0:37 6:42 6:45 7:37 (4 exact over the day) |
| 545019 | 19 | 30 | Liberec, Fügnerova → střelnice | EMPTY | hand | 15:19(-) 15:49(-) 16:19(-) 16:49(-) | 15:04 15:45 16:25 16:55 | FIXABLE: every 160 0:25 0:55 1:44 2:25 (6 exact over the day) |
| 545019 | 19 | 30 | Liberec, Starý Harcov, střelnice → Fügnerova | EMPTY | hand | 15:03(-) 15:33(-) 16:03 16:33(-) | 15:17 16:04 16:44 | FIXABLE: every 144 0:53 1:40 2:20 (5 exact over the day) |
| 545019 | 19 + 18 | 90 | Liberec, Fügnerova → Česká chalupa | EMPTY | hand | 13:04(-) 14:34 16:04(-) 17:34 19:04(-) | 14:35 17:33 19:19 | FIXABLE: every 480 1:33 3:19 6:35 (3 exact over the day) |
| 545019 | 19 + 18 | 90 | Liberec, Fügnerova → Česká chalupa | EMPTY | hand | 12:19(-) 13:49(-) 15:19(-) 16:49(-) 18:19(-) 19:49(-) | 17:28 19:15 | FIXABLE: every 480 1:28 3:15 (2 exact over the day) |
| 545020 | 20 | 60 | Liberec, Fügnerova → Šimonovice | EMPTY | hand | 15:05 15:45(-) 16:05(-) 16:45 | 15:05 15:56 16:20 16:45 | FIXABLE: every 120 0:20 0:45 1:05 1:56 (7 exact over the day) |
| 545020 | 20 | 60 | Šimonovice → Fügnerova | EMPTY | hand | 15:13(-) 15:33(-) 16:13(-) 16:33(-) | 15:37 16:00 16:29 16:52 | FIXABLE: every 120 0:00 0:29 0:52 1:37 (7 exact over the day) |
| 545020 | 20 Doubí, UCT | 60 | Liberec, Fügnerova → Šimonovice | EMPTY | hand | 13:25(-) 14:25(-) 15:25(-) 16:25(-) 17:25(-) 18:25(-) | 17:14 | FIXABLE: every 480 1:14 (1 exact over the day) |
| 545020 | 20 Doubí, UCT | 60 | Šimonovice → Fügnerova | EMPTY | hand | 13:53(-) 14:53(-) 15:53(-) 16:53(-) 17:53(-) 18:53(-) | 15:13 | FIXABLE: every 480 7:13 (1 exact over the day) |
| 545021 | 21 | 10 | Liberec, Králův Háj → Králův Háj | EMPTY | hand | 14:03 14:13 14:23(-) 14:33 14:43 14:53 15:03 15:13 15:23(-) 15:33(-) 15:43 15:53(-) | 14:03 14:13 14:33 14:43 14:53 15:03 15:15 15:27 15:42 15:57 | FIXABLE: every 60 :03 :13 :33 :43 :53 (31 exact over the day) |
| 545022 | 22 Kunratická sídliště | 24 | Liberec, Fügnerova → Kunratická sídliště | EMPTY | hand | 14:22(-) 14:46(-) 15:10 15:34 15:58 | 14:10 14:34 14:58 15:10 15:34 15:58 | FIXABLE: every 60 :10 :34 :58 (11 exact over the day) |
| 545022 | 22 Kunratická sídliště | 24 | Liberec, Kunratická sídliště → Fügnerova | EMPTY | hand | 14:10 14:34(-) 14:58 15:22 15:46(-) | 14:13 14:25 14:55 15:25 15:58 | FIXABLE: every 60 :13 :55 :58 (9 exact over the day) |
| 545022 | 22 Mšenská | 24 | Liberec, Fügnerova → Mšenská | EMPTY | hand | 14:10(-) 14:34(-) 14:58(-) 15:22 15:46 | 14:22 14:46 15:22 15:46 | FIXABLE: every 144 0:22 0:58 1:22 2:22 (6 exact over the day) |
| 545022 | 22 Mšenská | 24 | Liberec, Kunratice, Mšenská → Fügnerova | EMPTY | hand | 14:18(-) 14:42 15:06 15:30(-) 15:54(-) | 14:39 15:03 15:41 16:09 | FIXABLE: every 90 0:03 0:41 1:09 (7 exact over the day) |
| 545022 | 22 Průmyslová zóna Jih | 60 | Liberec, Fügnerova → Průmyslová zóna Jih | EMPTY | hand | 13:15(-) 13:55(-) 14:15(-) 14:55(-) 15:15(-) 15:55(-) 16:15 16:55(-) 17:15 17:55(-) 18:15(-) 18:55(-) | 16:15 17:18 | FIXABLE: every 480 0:15 1:18 (2 exact over the day) |
| 545022 | 22 Průmyslová zóna Jih | 60 | Liberec, Průmyslová zóna Jih → Fügnerova | EMPTY | hand | 13:30 13:50(-) 14:30(-) 14:50(-) 15:30(-) 15:50(-) 16:30(-) 16:50(-) 17:30(-) 17:50(-) 18:30(-) 18:50(-) | 13:28 13:41 14:07 14:17 15:18 15:34 18:02 | FIXABLE: every 480 2:02 5:28 5:41 6:07 6:17 7:18 7:34 (8 exact over the day) |
| 545022 | 22 OC NISA | 60 | Liberec, Fügnerova → OC NISA | EMPTY | hand | 13:35(-) 14:35 15:35 16:35(-) 17:35(-) 18:35(-) | 14:35 15:35 18:47 | FIXABLE: every 480 2:47 6:35 7:35 (3 exact over the day) |
| 545022 | 22 OC NISA | 60 | Liberec, OC NISA → Fügnerova | EMPTY | hand | 13:11(-) 14:11(-) 15:11(-) 16:11(-) 17:11(-) 18:11(-) | 15:06 | FIXABLE: every 480 7:06 (1 exact over the day) |
| 545024 | 24 | 12 | Liberec, Doubí, sídliště → křižovatka | EMPTY | hand | 13:50(-) 14:02(-) 14:14 14:26 14:38 14:50 15:02(-) 15:14 15:26 15:38 | 14:09 14:14 14:26 14:38 14:51 15:12 15:26 15:41 | FIXABLE: every 120 0:09 0:14 0:26 0:38 0:51 1:12 1:26 1:41 (10 exact over the day) |
| 545024 | 24 | 12 | Liberec, Pavlovice, křižovatka → sídliště | EMPTY | hand | 13:54 14:06 14:18 14:30(-) 14:42(-) 14:54(-) 15:06 15:18(-) 15:30 15:42 | 13:54 14:06 14:18 14:24 15:00 15:06 15:12 15:30 15:43 | FIXABLE: every 96 0:00 0:36 0:42 0:48 1:06 1:18 1:30 (10 exact over the day) |
| 545024 | 24 Radčice | 90 | Liberec, Doubí, sídliště → Radčice | EMPTY | hand | 13:53 15:23(-) 16:53(-) 18:23 | 13:51 16:14 17:08 18:20 | FIXABLE: every 480 0:14 1:08 2:20 5:51 (4 exact over the day) |
| 545024 | 24 Radčice | 90 | Liberec, Radčice → sídliště | EMPTY | hand | 13:07(-) 14:37 16:07(-) 17:37(-) | 14:34 16:59 17:57 | FIXABLE: every 360 2:34 4:59 5:57 (4 exact over the day) |
| 545026 | 26 | 24 | Liberec, Doubí, sídliště → Krásná Studánka | EMPTY | hand | 13:20(-) 13:44 14:08(-) 14:32 14:56(-) | 13:44 14:03 14:32 15:19 | FIXABLE: every 120 0:03 0:32 1:19 1:44 (4 exact over the day) |
| 545026 | 26 | 24 | Liberec, Krásná Studánka → sídliště | EMPTY | hand | 13:31(-) 13:55(-) 14:19(-) 14:43 15:07(-) | 13:36 14:25 14:43 15:13 | FIXABLE: every 120 0:25 0:43 1:13 1:36 (5 exact over the day) |
| 545026 | 26 Stráž nad Nisou | 90 | Liberec, Doubí, sídliště → Stráž nad Nisou | EMPTY | hand | 13:23 14:53(-) 16:23(-) 17:53 | 13:20 14:58 17:56 | FIXABLE: every 480 1:56 5:20 6:58 (3 exact over the day) |
| 545026 | 26 Stráž nad Nisou | 90 | Stráž nad Nisou → sídliště | EMPTY | hand | 14:11(-) 15:41 17:11(-) 18:41 | 14:02 15:41 18:43 | FIXABLE: every 480 2:43 6:02 7:41 (3 exact over the day) |
| 545027 | 27 | 30 | Liberec, Fügnerova → Průmyslová zóna SEVER | EMPTY | hand | 13:25 13:55(-) 14:25 14:55 | 13:20 13:25 13:30 14:02 14:25 14:55 | FIXABLE: every 120 0:02 0:25 0:55 1:20 1:25 1:30 (14 exact over the day) |
| 545027 | 27 | 30 | Liberec, Růžodol I, Průmyslová zóna SEVER → Fügnerova | EMPTY | hand | 13:45(-) 14:15 14:45 15:15 | 13:40 14:15 14:15 14:25 14:45 15:15 | FIXABLE: every 120 0:15 0:25 0:45 1:15 1:40 (13 exact over the day) |
| 545028 | 28 | 60 | Liberec, Fügnerova → Radčice | EMPTY | hand | 14:50 15:50(-) | 14:50 15:44 | FIXABLE: every 80 0:10 (2 exact over the day) |
| 545028 | 28 | 60 | Liberec, Radčice → Fügnerova | EMPTY | hand | 14:15(-) 15:15 | 14:00 15:15 | FIXABLE: every 480 6:00 7:15 (2 exact over the day) |
| 545029 | 29 | 40 | Liberec, Fügnerova → Kunratická sídliště | EMPTY | hand | 14:45(-) 15:25 16:05 | 14:30 15:25 16:05 | FIXABLE: every 180 0:25 1:05 2:30 (4 exact over the day) |
| 545029 | 29 | 40 | Liberec, Kunratická sídliště → Fügnerova | EMPTY | hand | 15:07(-) 15:47 16:27 | 14:50 15:48 16:27 | FIXABLE: every 180 0:48 1:27 2:50 (4 exact over the day) |
| 545031 | 31 | 480 | Liberec, Průmyslová zóna Jih → Fügnerova | FEWER | hand | 14:09 14:18 | 14:09 14:18 14:30 16:45 | FIXABLE: every 480 0:45 6:09 6:18 6:30 (6 exact over the day) |
| 545057 | 57 | 15 | Liberec, Fügnerova → kostel | EMPTY | hand | 15:08 15:23(-) 15:38(-) 15:53(-) 16:08(-) 16:23(-) 16:38(-) 16:53(-) | 15:10 | FIXABLE: every 480 7:10 (1 exact over the day) |
| 545057 | 57 | 15 | Liberec, Harcov, kostel → Fügnerova | EMPTY | hand | 15:08(-) 15:23(-) 15:38(-) 15:53(-) 16:08(-) 16:23(-) 16:38(-) 16:53(-) | 15:31 | FIXABLE: every 480 7:31 (1 exact over the day) |
| 545600 | 600 | 20 | Liberec, Fügnerova → Bauhaus | EMPTY | hand | 15:10(-) 15:30(-) 15:50 16:10(-) 16:30(-) 16:50 | 15:50 16:50 | FIXABLE: every 60 :50 (11 exact over the day) |
| 545600 | 600 | 20 | Liberec, Růžodol I, Bauhaus → Fügnerova | EMPTY | hand | 15:10 15:30(-) 15:50(-) 16:10 16:30(-) 16:50(-) | 15:10 16:10 | FIXABLE: every 60 :10 (11 exact over the day) |

# Step 4 audit, ODIS regional sheets

Timed legs: 102; ok 55, EMPTY 40, MORE 5, FEWER 2; failing legs FIXABLE 37, IRREGULAR 10. (-) = window slot without a real departure within 3 min.

## plzen-city: 102 timed legs, 55 ok, 40 EMPTY, 5 MORE, 2 FEWER (0 auto, 102 hand); failing: 37 FIXABLE, 10 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 4 | 4 | 6 | Plzeň, Košutka → Univerzita | MORE | hand | 14:10 14:16 14:22 14:28 14:34 14:40 14:46 14:52 14:58 15:04 15:10 15:16 15:22 15:28 15:34 15:40 15:46 15:52 15:58 16:04 | 14:13 14:19 14:28 14:37 14:46 14:52 14:55 15:01 15:04 15:10 15:13 15:22 15:31 15:40 15:46 15:52 15:58 16:04 | IRREGULAR |
| 4 | 4 | 6 | Plzeň, Košutka → Bory | FEWER | hand | 14:13 14:19 14:25 14:31 14:37 14:43 14:49 14:55 15:01 15:07 15:13 15:19 15:25 15:31 15:37 15:43 15:49 15:55 16:01 16:07 | 14:10 14:16 14:22 14:25 14:31 14:34 14:40 14:43 14:49 14:58 15:07 15:16 15:19 15:25 15:28 15:34 15:37 15:43 15:49 15:55 16:01 16:08 | IRREGULAR |
| 10 | 10 | 12 | Plzeň, Tylova → Černice | EMPTY | hand | 15:08 15:20 15:32(-) 15:44 15:56(-) 16:08 16:20(-) 16:32 16:44 16:56(-) | 15:08 15:20 15:44 16:08 16:32 16:44 | FIXABLE: every 60 :08 :20 :44 (8 exact over the day) |
| 10 | 10 | 12 | Plzeň, Černice → Tylova | EMPTY | hand | 15:06 15:18(-) 15:30 15:42(-) 15:54 16:06 16:18(-) 16:30 16:42(-) 16:54 | 15:08 15:32 15:56 16:08 16:32 16:56 | FIXABLE: every 60 :08 :32 :56 (7 exact over the day) |
| 12 | 12 | 5 | Plzeň, Nová Hospoda → Božkov | MORE | hand | 14:00 14:05 14:10 14:15(-) 14:20 14:25 14:30 14:35 14:40 14:45 14:50 14:55 15:00 15:05 15:10 15:15 15:20 15:25 15:30 15:35 15:40 15:45 15:50 15:55 | 14:01 14:06 14:11 14:20 14:25 14:30 14:35 14:40 14:45 14:50 14:55 15:00 15:05 15:10 15:15 15:20 15:26 15:32 15:38 15:44 15:50 15:56 | IRREGULAR |
| 12 | 12 | 5 | Plzeň, Božkov → Nová Hospoda | MORE | hand | 14:02 14:07 14:12 14:17 14:22 14:27 14:32 14:37 14:42 14:47 14:52 14:57 15:02 15:07 15:12 15:17 15:22(-) 15:27 15:32 15:37 15:42 15:47 15:52 15:57 | 14:00 14:06 14:11 14:16 14:21 14:27 14:33 14:39 14:45 14:51 14:57 15:03 15:09 15:15 15:27 15:33 15:39 15:45 15:52 15:59 | IRREGULAR |
| 12 | 12 Letkov | 480 | Letkov, V Podlesí → Nová Hospoda | EMPTY | hand | 13:40(-) 15:13 | 13:47 15:13 | FIXABLE: every 480 5:47 7:13 (2 exact over the day) |
| 14 | 14 | 30 | Plzeň, Pařížská → Sídliště Bory | EMPTY | hand | 13:58(-) 14:28 14:58 15:28(-) | 13:35 14:06 14:26 14:56 | FIXABLE: every 90 0:05 0:36 0:56 1:26 (8 exact over the day) |
| 14 | 14 | 30 | Plzeň, Sídliště Bory → Pařížská | EMPTY | hand | 13:36(-) 14:06 14:36 15:06 | 13:46 14:06 14:36 15:08 | FIXABLE: every 120 0:06 0:36 1:08 1:46 (4 exact over the day) |
| 15 | 15 | 10 | Plzeň, Lobzy → Borská pole | EMPTY | hand | 14:02 14:12 14:22(-) 14:32 14:42 14:52 15:02 15:12 15:22 15:32 15:42(-) 15:52(-) | 14:02 14:12 14:32 14:42 14:52 15:02 15:12 15:20 15:30 15:38 15:56 | IRREGULAR |
| 15 | 15 | 10 | Plzeň, Borská pole → Lobzy | EMPTY | hand | 14:07(-) 14:17(-) 14:27(-) 14:37(-) 14:47 14:57 15:07 15:17 15:27 15:37 15:47(-) 15:57 | 14:02 14:11 14:22 14:33 14:47 14:57 15:07 15:17 15:27 15:37 15:57 | IRREGULAR |
| 15 | 15 Nová Hospoda | 40 | Plzeň, Lobzy → Nová Hospoda | EMPTY | hand | 13:47(-) 14:27(-) 15:07(-) 15:47 16:27(-) 17:07(-) 17:47 | 13:52 14:22 15:48 16:14 16:44 17:44 | FIXABLE: every 360 1:52 2:22 3:48 4:14 4:44 5:44 (8 exact over the day) |
| 15 | 15 Nová Hospoda | 40 | Plzeň, Nová Hospoda → Lobzy | EMPTY | hand | 13:50(-) 14:30(-) 15:10(-) 15:50(-) 16:30(-) 17:10(-) 17:50(-) | 14:37 15:44 16:34 17:35 | FIXABLE: every 288 0:13 1:20 2:10 3:11 (4 exact over the day) |
| 16 | 16 | 5 | Plzeň, Doubravka → Sídliště Bory | MORE | hand | 15:04 15:09 15:14 15:19 15:24 15:29 15:34 15:39 15:44 15:49 15:54 15:59 16:04 16:09 16:14 16:19 16:24 16:29 16:34 16:39 16:44 16:49 16:54 16:59 | 15:01 15:07 15:13 15:18 15:23 15:29 15:34 15:39 15:44 15:49 15:54 16:00 16:05 16:11 16:16 16:22 16:28 16:34 16:40 16:46 16:52 16:57 | IRREGULAR |
| 16 | 16 | 5 | Plzeň, Sídliště Bory → Doubravka | MORE | hand | 15:00 15:05 15:10 15:15 15:20 15:25 15:30 15:35 15:40 15:45 15:50 15:55 16:00 16:05 16:10 16:15 16:20 16:25 16:30 16:35 16:40 16:45 16:50 16:55 | 15:01 15:07 15:12 15:18 15:23 15:29 15:34 15:40 15:46 15:51 15:57 16:02 16:08 16:13 16:18 16:24 16:29 16:35 16:41 16:47 16:54 | IRREGULAR |
| 17 | 17 | 480 | Plzeň, Nová Hospoda → Doubravka | EMPTY | hand | 14:06 14:18 16:10 18:07(-) | 13:30 14:06 14:11 14:18 16:10 | FIXABLE: every 480 0:10 5:30 6:06 6:11 6:18 (7 exact over the day) |
| 18 | 18 | 60 | Plzeň, CAN Husova → Borská pole | EMPTY | hand | 14:30 15:30 16:30 17:30(-) | 14:30 15:30 16:30 17:55 | FIXABLE: every 360 2:30 3:30 4:30 5:55 (5 exact over the day) |
| 22 | 22 | 30 | Plzeň, Koterov → Malvíny | EMPTY | hand | 14:11 14:41 15:11(-) 15:41(-) | 14:11 14:41 14:53 15:17 15:26 15:56 | FIXABLE: every 180 0:17 0:26 0:56 2:11 2:41 2:53 (6 exact over the day) |
| 22 | 22 | 30 | Plzeň, Malvíny → Koterov | EMPTY | hand | 14:18(-) 14:48 15:18(-) 15:48 | 14:26 14:48 15:06 15:33 15:50 16:08 | FIXABLE: every 120 0:08 0:26 0:48 1:06 1:33 1:50 (8 exact over the day) |
| 22 | 22 | 30 | Plzeň, Koterov → Škoda VIII. brána | EMPTY | hand | 14:26 14:56(-) 15:26(-) 15:56(-) | 14:26 | FIXABLE: every 120 0:26 (2 exact over the day) |
| 22 | 22 | 30 | Plzeň, Škoda VIII. brána → Koterov | EMPTY | hand | 14:39 15:09(-) 15:39(-) 16:09(-) | 14:17 14:41 15:22 | FIXABLE: every 288 0:17 0:58 4:41 (4 exact over the day) |
| 23 | 23 | 480 | Plzeň, Bory → Slovany | EMPTY | hand | 15:20(-) |  | IRREGULAR |
| 24 | 24 | 30 | Plzeň, Bory → Bolevec | EMPTY | hand | 13:17 13:47 14:17(-) 14:47(-) | 13:17 13:47 14:12 14:42 | FIXABLE: every 144 0:18 1:17 1:47 2:12 (5 exact over the day) |
| 24 | 24 | 30 | Plzeň, Bolevec → Bory | EMPTY | hand | 13:29(-) 13:59(-) 14:29(-) 14:59(-) | 13:06 14:11 | FIXABLE: every 360 1:06 2:11 (3 exact over the day) |
| 25 | 25 | 30 | Plzeň, Bory → Bolevec | EMPTY | hand | 14:37(-) 15:07 15:37 16:07 | 15:07 15:37 16:07 | FIXABLE: every 160 0:07 1:47 2:17 (5 exact over the day) |
| 25 | 25 | 30 | Plzeň, Bolevec → Bory | EMPTY | hand | 14:47(-) 15:17(-) 15:47 16:17 | 15:45 16:15 | FIXABLE: every 480 0:15 7:45 (2 exact over the day) |
| 26 | 26 | 60 | Plzeň, Bory → Lhota | EMPTY | hand | 15:20 15:40 16:20(-) 16:40(-) | 15:20 15:40 16:30 | FIXABLE: every 180 0:20 0:40 1:30 (4 exact over the day) |
| 26 | 26 | 60 | Plzeň, Lhota → Bory | EMPTY | hand | 15:04 15:44 16:04 16:44(-) | 15:04 15:44 16:04 16:54 | FIXABLE: every 180 0:04 0:44 1:04 1:54 (6 exact over the day) |
| 30 | 30 | 15 | Plzeň, Bory → Sídliště Košutka | EMPTY | hand | 14:23(-) 14:38(-) 14:53(-) 15:08(-) 15:23(-) 15:38 15:53 16:08 | 15:38 15:53 16:08 | FIXABLE: every 120 0:08 1:38 1:53 (5 exact over the day) |
| 30 | 30 Borská pole | 15 | Plzeň, Borská pole → Sídliště Košutka | EMPTY | hand | 14:23 14:38 14:53 15:08 15:23(-) 15:38 15:53(-) 16:08 | 14:12 14:22 14:38 14:53 15:08 15:38 16:08 | FIXABLE: every 120 0:08 0:12 0:22 0:38 0:53 1:08 1:38 (10 exact over the day) |
| 30 | 30 Borská pole | 15 | Plzeň, Sídliště Košutka → Borská pole | EMPTY | hand | 14:10 14:25 14:40(-) 14:55 15:10(-) 15:25 15:40(-) 15:55 | 14:10 14:25 14:55 15:25 15:55 | FIXABLE: every 90 0:25 0:40 0:55 1:25 (9 exact over the day) |
| 32 | 32 | 60 | Plzeň, Bory → NC Černice | EMPTY | hand | 15:00(-) 15:40 16:00 16:40 | 15:38 16:00 16:40 | FIXABLE: every 60 :38 :40 (6 exact over the day) |
| 32 | 32 Škoda VIII. brána | 60 | Plzeň, NC Černice → Škoda VIII. brána | EMPTY | hand | 13:42(-) 14:42 15:42 | 14:22 14:42 15:42 | FIXABLE: every 480 6:22 6:42 7:42 (3 exact over the day) |
| 33 | 33 + 40 | 15 | Plzeň, Sídliště Košutka → Hlavní nádraží | EMPTY | hand | 14:40(-) 14:55(-) 15:10 15:25 15:40 15:55 16:10 16:25 | 15:10 15:25 15:40 15:55 16:10 16:25 | FIXABLE: every 90 0:10 0:25 0:40 0:55 1:10 (18 exact over the day) |
| 33 | 40 + 33 | 15 | Plzeň, Sídliště Košutka → Hlavní nádraží | FEWER | hand | 14:47 15:02 15:17 15:32 15:47 16:02 16:17 16:32 | 14:40 14:47 14:55 15:02 15:17 15:32 15:47 16:02 16:17 16:32 | FIXABLE: every 60 :02 :17 :32 :40 :47 (26 exact over the day) |
| 36 | 36 | 30 | Plzeň, Bory → Sídliště Litice | EMPTY | hand | 13:17(-) 13:47(-) 14:17 14:47 | 13:00 13:40 14:17 14:47 | FIXABLE: every 480 5:00 5:40 6:17 6:47 (4 exact over the day) |
| 36 | 36 | 30 | Plzeň, Sídliště Litice → Bory | EMPTY | hand | 13:00(-) 13:30(-) 14:00(-) 14:30 | 13:11 13:52 14:28 14:58 | FIXABLE: every 160 0:32 1:08 1:38 2:31 (4 exact over the day) |
| 38 | 38 | 20 | Plzeň, Doubravka → Červený Hrádek | EMPTY | hand | 14:00(-) 14:20 14:40(-) 15:00 15:20(-) 15:40(-) | 13:50 14:05 14:20 14:35 15:00 15:30 | FIXABLE: every 120 0:05 0:20 0:35 1:00 1:30 1:50 (10 exact over the day) |
| 38 | 38 | 20 | Plzeň, Červený Hrádek → Doubravka | EMPTY | hand | 14:08(-) 14:28 14:48(-) 15:08 15:28(-) 15:48(-) | 13:58 14:13 14:28 14:43 15:08 15:38 | FIXABLE: every 180 0:08 0:38 1:58 2:13 2:28 2:43 (7 exact over the day) |
| 39 | 39 | 30 | Plzeň, Bory → Bory | EMPTY | hand | 15:26 15:56 16:26(-) 16:56 | 15:26 15:56 16:56 | FIXABLE: every 120 0:56 1:26 1:56 (13 exact over the day) |
| 41 | 41 | 20 | Plzeň, CAN Husova → Vinice | EMPTY | hand | 15:10 15:15(-) 15:25(-) 15:30 15:35 15:45 15:50 15:55(-) 16:05 16:10(-) 16:15 16:25(-) 16:30 16:35 16:45 16:50 16:55 17:05 | 15:10 15:20 15:30 15:35 15:45 15:50 16:00 16:06 16:18 16:30 16:36 16:48 16:54 17:00 17:06 | IRREGULAR |
| 41 | 41 Křimice | 20 | Plzeň, Vinice → Křimice | EMPTY | hand | 15:22 15:42(-) 16:02 16:22(-) 16:42(-) 17:02 | 15:22 15:37 16:02 16:30 17:00 | FIXABLE: every 60 :00 :02 :30 (12 exact over the day) |
| 41 | 41 Křimice | 20 | Plzeň, Křimice → Vinice | EMPTY | hand | 15:10(-) 15:30 15:50(-) 16:10(-) 16:30 16:50(-) | 15:15 15:30 15:45 16:02 16:14 16:32 17:02 | FIXABLE: every 90 0:02 0:15 0:32 0:45 1:02 1:14 (15 exact over the day) |
| 42 | 42 | 20 | Plzeň, Bory → Lhota | EMPTY | hand | 14:50 15:10 15:30 15:50 16:10(-) 16:30(-) | 14:50 15:10 15:30 15:50 16:15 16:45 | FIXABLE: every 90 0:15 0:30 0:50 1:15 (10 exact over the day) |
| 51 | 51 | 60 | Plzeň, Slovany → Vilová čtvrť | EMPTY | hand | 15:45(-) 16:45 | 16:45 | FIXABLE: every 180 1:45 (2 exact over the day) |
| 51 | 51 | 60 | Starý Plzenec, Vilová čtvrť → Slovany | EMPTY | hand | 15:14 16:14(-) | 15:14 16:06 | FIXABLE: every 180 0:14 1:06 (4 exact over the day) |
| 56 | 56 | 480 | Město Touškov, centrum → Vinice | EMPTY | hand | 12:06(-) 13:25(-) 14:43 17:59 | 13:35 14:43 17:59 | FIXABLE: every 480 1:59 5:35 6:43 (3 exact over the day) |

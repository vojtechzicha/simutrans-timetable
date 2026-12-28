# Step 4 audit, ODIS regional sheets

Timed legs: 52; ok 37, EMPTY 11, MORE 0, FEWER 4; failing legs FIXABLE 15, IRREGULAR 0. (-) = window slot without a real departure within 3 min.

## most: 52 timed legs, 37 ok, 11 EMPTY, 0 MORE, 4 FEWER (0 auto, 52 hand); failing: 15 FIXABLE, 0 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 001 | Tram 1 | 60 | Most, Dopravní podnik → nádraží | FEWER | hand | 13:08 14:08 | 13:08 13:23 13:38 13:53 14:08 14:23 14:38 14:53 | FIXABLE: every 15 :08 (10 exact over the day) |
| 001 | Tram 1 | 60 | Litvínov, nádraží → Dopravní podnik | EMPTY | hand | 13:37(-) 14:37 | 13:05 13:20 14:05 14:20 14:35 14:50 | FIXABLE: every 120 0:05 0:20 0:35 0:50 1:05 1:20 (12 exact over the day) |
| NAD | Tram bus Litvínov 4 | 15 | Litvínov, nádraží → Citadela | FEWER | hand | 15:01 15:16 15:31 15:46 16:01 16:16 16:31 16:46 | 15:05 15:14 15:20 15:29 15:44 15:59 16:14 16:29 16:44 16:59 | FIXABLE: every 45 :05 :14 :29 :44 (62 exact over the day) |
| NAD | Tram bus Litvínov 1 | 60 | Litvínov, Citadela → nádraží | EMPTY | hand | 13:27(-) 14:27 | 14:27 | FIXABLE: every 480 6:27 (2 exact over the day) |
| 009 | MHD Most 9 | 45 | Most, Dopravní podnik → Dopravní podnik | EMPTY | hand | 14:01 14:46 15:31(-) 16:16 17:01 17:46(-) | 14:01 14:46 15:46 16:16 17:01 | FIXABLE: every 240 0:16 1:01 2:01 2:46 3:46 (9 exact over the day) |
| 010 | MHD Most 10 Zlatníky | 60 | Most, nádraží → sídliště | EMPTY | hand | 12:26(-) 13:26 14:26 15:26(-) 16:26 17:26(-) 18:26 19:26 | 13:26 14:26 16:26 18:26 19:26 | FIXABLE: every 360 0:26 1:26 2:26 4:26 (7 exact over the day) |
| 010 | MHD Most 10 Zlatníky | 60 | Obrnice, sídliště → nádraží | EMPTY | hand | 12:48(-) 13:48 14:48(-) 15:48(-) 16:48(-) 17:48(-) 18:48 19:48 | 13:48 14:44 16:53 18:50 19:46 | FIXABLE: every 480 0:53 2:50 3:46 5:48 6:44 (5 exact over the day) |
| 010 | MHD Most 10 Rudolice | 30 | Most, nádraží → sídliště | EMPTY | hand | 12:11 12:41(-) 13:11(-) 13:41 14:11 14:41 15:11 15:41 16:11(-) 16:41(-) 17:11 17:41(-) 18:11(-) 18:41(-) 19:11(-) 19:41(-) | 12:11 12:56 13:41 14:11 14:41 15:11 15:41 15:56 17:11 17:56 18:56 | FIXABLE: every 360 0:11 0:56 1:41 2:11 2:41 3:11 5:11 5:56 (14 exact over the day) |
| 010 | MHD Most 10 Rudolice | 30 | Obrnice, sídliště → nádraží | EMPTY | hand | 12:04(-) 12:34(-) 13:04(-) 13:34(-) 14:04(-) 14:34(-) 15:04(-) 15:34 16:04(-) 16:34(-) 17:04(-) 17:34 18:04(-) 18:34(-) 19:04(-) 19:34(-) | 12:38 13:19 14:08 14:23 15:08 15:34 16:08 16:29 17:34 18:23 19:21 | FIXABLE: every 360 0:23 0:38 1:19 1:21 2:08 2:23 3:34 5:34 (10 exact over the day) |
| 012 | MHD Most 12 | 30 | Most, nádraží → CHEMOPETROL | EMPTY | hand | 14:08(-) 14:38 15:08 15:38(-) | 13:58 14:38 15:08 | FIXABLE: every 72 0:44 0:46 (4 exact over the day) |
| 012 | MHD Most 12 | 30 | Litvínov, Záluží, CHEMOPETROL → nádraží | EMPTY | hand | 14:21(-) 14:51 15:21 15:51 | 14:26 14:51 15:21 15:51 | FIXABLE: every 288 0:02 0:27 0:57 1:27 (7 exact over the day) |
| 031 | MHD Most 31 | 120 | Most, nádraží → JOSEPH II | EMPTY | hand | 13:05 15:05(-) 17:05 19:05(-) | 13:05 14:05 16:05 17:05 | FIXABLE: every 480 0:05 1:05 5:05 6:05 (6 exact over the day) |
| 031 | MHD Most 31 | 120 | Havraň, JOSEPH II → nádraží | EMPTY | hand | 12:18(-) 14:18(-) 16:18(-) 18:18 | 14:13 14:37 16:39 18:18 | FIXABLE: every 480 0:39 2:18 6:13 6:37 (5 exact over the day) |
| 013 | MHD Litvínov 13 Křížatky | 60 | Lom, Loučná, Libkovická → Křížatky | FEWER | hand | 13:57 14:57 15:57 16:57 17:57 18:57 | 13:42 13:57 14:57 15:57 16:12 16:57 17:12 17:42 17:57 18:42 18:57 | FIXABLE: every 240 0:12 0:57 1:12 1:42 1:57 2:57 3:57 (16 exact over the day) |
| 013 | MHD Litvínov 13 Křížatky | 60 | Litvínov, Křížatky → Libkovická | FEWER | hand | 13:47 14:47 15:47 16:47 17:47 18:47(-) | 13:47 14:47 15:02 15:47 16:02 16:32 16:47 17:32 17:47 18:02 18:32 | FIXABLE: every 240 0:02 0:32 0:47 1:47 2:32 2:47 3:02 3:47 (17 exact over the day) |

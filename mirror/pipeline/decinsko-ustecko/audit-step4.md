# Step 4 audit, ODIS regional sheets

Timed legs: 106; ok 76, EMPTY 29, MORE 0, FEWER 1; failing legs FIXABLE 27, IRREGULAR 3. (-) = window slot without a real departure within 3 min.

## decinsko-ustecko: 106 timed legs, 76 ok, 29 EMPTY, 0 MORE, 1 FEWER (0 auto, 106 hand); failing: 27 FIXABLE, 3 IRREGULAR

| Line | Simutrans line | Every | Entry | Class | Fit | Window slots | Real in window | Passing candidate |
|---|---|---|---|---|---|---|---|---|
| 202 | MHD Děčín 202 | 20 | Děčín, Bynov → Staré Město | EMPTY | hand | 14:36 14:56(-) 15:16(-) 15:36 15:56 16:16 | 14:36 15:06 15:36 15:46 15:56 16:16 16:26 | FIXABLE: every 120 0:16 0:26 0:36 1:06 1:36 1:46 1:56 (15 exact over the day) |
| 202 | MHD Děčín 202 | 20 | Děčín, Staré Město → Bynov | FEWER | hand | 14:30 14:50(-) 15:10 15:30 15:50 16:10 | 14:30 15:00 15:10 15:30 15:40 15:50 16:10 16:20 | FIXABLE: every 40 :10 :20 :30 (25 exact over the day) |
| 202 | MHD Děčín 202 | 20 | Děčín, Bynov → Staré Město | EMPTY | hand | 14:46 15:06(-) 15:26 15:46(-) 16:06 16:26(-) | 14:46 14:56 15:16 15:26 16:06 | FIXABLE: every 144 0:22 0:32 0:52 1:02 1:42 (10 exact over the day) |
| 202 | MHD Děčín 202 | 20 | Děčín, Staré Město → Bynov | EMPTY | hand | 14:40 15:00(-) 15:20 15:40(-) 16:00 16:20(-) | 14:40 14:50 15:20 16:00 | FIXABLE: every 80 0:00 0:10 0:40 (8 exact over the day) |
| 209 | MHD Děčín 209 | 40 | Děčín, autobusové nádraží → konečná | EMPTY | hand | 15:07(-) 15:47 16:27(-) | 14:37 14:47 15:24 15:47 15:56 | FIXABLE: every 80 0:44 1:07 1:16 1:17 (7 exact over the day) |
| 209 | MHD Děčín 209 | 40 | Děčín, Nebočady → autobusové nádraží | EMPTY | hand | 14:57(-) 15:37(-) 16:17(-) | 14:41 14:51 15:01 15:08 15:41 15:56 | FIXABLE: every 160 1:21 1:31 1:41 1:48 2:21 2:36 (10 exact over the day) |
| 209 | MHD Děčín 209 | 40 | Děčín, autobusové nádraží → konečná | EMPTY | hand | 14:47(-) 15:27(-) 16:07 | 15:07 16:07 | FIXABLE: every 160 0:07 1:47 (4 exact over the day) |
| 209 | MHD Děčín 209 | 40 | Děčín, Nebočady → autobusové nádraží | EMPTY | hand | 14:37(-) 15:17(-) 15:57(-) | 15:21 16:21 | FIXABLE: every 60 :21 (3 exact over the day) |
| 212 | MHD Děčín 212 | 30 | Děčín, Bělá → Folknáře | EMPTY | hand | 14:35(-) 15:05 15:35 16:05 | 14:39 15:05 15:35 16:07 | FIXABLE: every 120 0:07 0:39 1:05 1:35 (6 exact over the day) |
| 212 | MHD Děčín 212 | 30 | Děčín, Folknáře → Bělá | EMPTY | hand | 14:33 15:03 15:33(-) 16:03(-) | 14:33 15:05 | FIXABLE: every 120 0:33 1:05 (3 exact over the day) |
| 214 | MHD Děčín 214 | 45 | Děčín, Škrabky → Podskalí | EMPTY | hand | 14:40 15:25(-) 16:10(-) | 14:38 15:07 15:32 16:00 | FIXABLE: every 120 0:00 0:38 1:07 1:32 (5 exact over the day) |
| 214 | MHD Děčín 214 | 45 | Děčín, Podskalí → Škrabky | EMPTY | hand | 14:52(-) 15:37 16:22(-) | 15:37 | FIXABLE: every 72 0:01 (1 exact over the day) |
| 237 | MHD Děčín 237 | 60 | Děčín, Chrochvice → autobusové nádraží | EMPTY | hand | 14:35(-) 15:35(-) | 15:01 15:31 | FIXABLE: every 90 0:01 0:31 (4 exact over the day) |
| 237 | MHD Děčín 237 | 60 | Děčín, hlavní nádraží → Chrochvice | EMPTY | hand | 15:10 16:10(-) | 14:40 15:10 | FIXABLE: every 120 0:40 1:10 (4 exact over the day) |
| 404 | 404 | 120 | Rumburk, Bytex 01 → obecní úřad | EMPTY | hand | 15:31(-) |  | IRREGULAR |
| 404 | 404 | 120 | Doubice, obecní úřad → Bytex 01 | EMPTY | hand | 14:41(-) | 15:08 | FIXABLE: every 160 1:48 (1 exact over the day) |
| 407 | 407 | 60 | Staré Křečany, Brtníky, Na růžku → TOS | EMPTY | hand | 14:43(-) 15:43 | 14:38 15:43 | FIXABLE: every 180 0:43 2:38 (4 exact over the day) |
| 409 | 409 Horní Podluží | 480 | Horní Podluží, železniční zastávka → Bytex 01 | EMPTY | hand | 14:04 15:03 16:03(-) | 14:04 15:02 | FIXABLE: every 480 6:04 7:02 (2 exact over the day) |
| 410 | 410 Rumburk | 480 | Rumburk, železniční stanice → autobusové nádraží | EMPTY | hand | 13:49(-) 14:33 14:53 | 14:33 14:53 | FIXABLE: every 480 6:33 6:53 (2 exact over the day) |
| 421 | 421 | 120 | Česká Kamenice, Pražská → křižovatka | EMPTY | hand | 16:05(-) | 15:05 16:15 | FIXABLE: every 480 0:15 7:05 (2 exact over the day) |
| 421 | 421 | 120 | Srbská Kamenice, křižovatka → Pražská | EMPTY | hand | 16:22(-) | 15:22 | FIXABLE: every 72 0:58 (1 exact over the day) |
| 424 | 424 | 80 | Benešov nad Ploučnicí, železniční stanice → konečná | EMPTY | hand | 15:44(-) | 14:39 15:29 | FIXABLE: every 144 0:15 1:05 (2 exact over the day) |
| 436 | 436 | 90 | Děčín, autobusové nádraží → restaurace | EMPTY | hand | 15:10(-) | 14:40 15:50 | FIXABLE: every 120 0:40 1:50 (4 exact over the day) |
| 436 | 436 | 90 | Jetřichovice, Vysoká Lípa, restaurace → autobusové nádraží | EMPTY | hand | 15:17(-) | 14:47 15:47 | FIXABLE: every 60 :47 (4 exact over the day) |
| 437 | 437 | 60 | Verneřice, Rychnov → hlavní nádraží | EMPTY | hand | 15:22(-) 16:22 | 16:22 | FIXABLE: every 120 0:22 (7 exact over the day) |
| 451 | 451 | 120 | Petrovice, Krásný Les, konečná → Suletice | EMPTY | hand | 15:02(-) |  | IRREGULAR |
| 451 | 451 + 452 + 459 | 480 | Petrovice, Krásný Les, konečná → škola | EMPTY | hand | 15:40(-) |  | IRREGULAR |
| 453 | 453 | 60 | Malečov, Rýdeč → obecní úřad | EMPTY | hand | 14:30(-) 15:30 | 14:36 15:30 | FIXABLE: every 180 0:30 2:36 (5 exact over the day) |
| 455 | 455 | 480 | Povrly, Český Bukov → Divadlo | EMPTY | hand | 13:03(-) 14:54 17:58(-) | 12:21 14:54 17:46 | FIXABLE: every 480 1:46 4:21 6:54 (3 exact over the day) |
| 456 | 456 | 60 | Stebno, Chvalov → hlavní nádraží | EMPTY | hand | 16:26(-) 17:26(-) | 15:42 16:32 17:22 | FIXABLE: every 180 0:42 1:32 2:22 (4 exact over the day) |

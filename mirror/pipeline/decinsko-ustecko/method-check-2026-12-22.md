# Method check, Děčínsko · Ústecko, 22 – 28 Dec 2026

Timetable: CIS JŘ bus export of 22 Dec 2026, design day Tue 12 Jan 2027. All 47 lines of `scope.json` (50 licences) are read but 400 (100400 + 104400), which is on Mělnicko; the trip counts equal the scope. There was no draft. Changed on 28 Dec after the review: 202 (roads back), 237 (to the bus station), 456 (from Chvalov 6 minutes earlier), the names of the town lines, sentences.
The lines are set in `authoring/set_lines.py`, the lists of the page in `authoring/texts.py`, the general part in `authoring/set_config.py`.

## 1. Totals

49 Simutrans lines, 106 timed rows (4 untimed), 124 typed departures (Offset + Also at), 98 buses, 6 every-480 lines (MHD Varnsdorf 191, 409 Horní Podluží, 410 Rumburk, 470, 451 + 452 + 459, 455). The real trips of 11:30 – 20:30, chained line by line at the same stop or in the same centre, need 107 buses at once.

## 2. Choices made by hand

- **Versions** (works.md): 001401 5033, 001452 7655, 512191 177, 512403 4117, 512407 4768 (Varnsdorf by pošta, to 30 June 2027), 515201 7182, 515237 1807 (regular since 19 December), 593454 6011, 593458 3841. 592450, 592451 and 001452 carry the detour mark for the whole year and have no regular version.
- **Names:** the town lines carry the town: MHD Děčín 201 …, MHD Varnsdorf 191.
- **Two licences, one card:** 454 = 592454 + 593454, 458 = 592458 + 593458 (one trip, in the morning).
- **Form:** an interval where a line has 4 or more real trips a direction 12:00 – 20:00, else the real departures every 480. The network is a clock-face one: where most real buses run at one minute every hour, that minute was kept every 60, even with 5 to 7 real trips (MHD Děčín 204 sídliště, 408, 431, 437, 454, 456, 472; 5 to 8 a direction).
  Not every 60 because the hour is not kept: 208 and 424 every 80, 436, 439 and 457 every 90, 214 every 45, 404, 406, 421, 422 every 120.
- **Three trips or fewer on an interval all the same:** 423 every 180, 434 every 180, 438 every 120: every real departure is exact, two values instead of three to six, the same buses. 191, 409 Horní Podluží, 410 Rumburk, 455 and 470 stay every 480: three trips or fewer each way, and school buses, are typed at their real times. Every 120 is possible for all five; for 410 Rumburk it saves a bus (1 instead of 2) and is named under To check.
- **Four rows, one line** (one bus goes by one road or to one end, then the other): 202 every 20 (7 buses; as two lines 8; back by Kaufland and Horní Oldřichov and straight by Březová, because 8 of the 11 real buses that go by Horní Oldřichov pass Kaufland), 209 every 40 (3; as two lines 4), 432 every 60 (5, the real round Libouchec – Labská Stráň – Jílové – Janov – Libouchec; as two lines the bus to Libouchec would come 30 minutes later, together with 472), 451 every 120 (3; as two lines 4).
- **432, evening:** the real buses run every hour Jílové – Děčín after 17:00; the hourly rows go on.
- **451:** real buses to Zadní Telnice 4 each way, to Krásný Les 1 and 2. The parity with Krásný Les at 13:02, 15:02, 17:02 was taken: the 17:02, the 16:51 there, the 16:09, 18:09 and the 15:44, 17:44 are exact, and the through line brings the bus that is there at 13:55. The other parity has one hit less and doubles the 13:55. Every bus to Suletice; towards Ústí the row to Krásný Les starts at :32 instead of :38, because it goes round by Bláhov and Haslice as the real 13:27; from Homole (:42) on it is on the real minute.
- **Bent for a bus less:** 401 from Varnsdorf, Žitavská :31 instead of :28 (it comes in at :29 and needs 2 minutes; 2 buses instead of 3; the real bus spends the time in Großschönau). 209 on 3 buses: the bus station on real minutes, Nebočady 10 minutes or less from them; at the real :01, :21, :41 there it needs 4. 456 leaves Chvalov at :26 instead of the real :32: it goes round by Suchá and is at Divadlo at :04, where the timetable guarantees the change to 455 (:05); 2 buses both ways.
- **Extra trips after school:** 410 Rumburk exact on 2 buses, as really. 409 Horní Podluží on one bus as really; the 15:18 from Krásná Lípa passes a minute later, because the bus comes to Horní Podluží at 15:01 and needs 2 minutes.
- **Longer than the real bus, at no extra bus:** 201 to Pod Nemocnicí (1 minute), 407 to TOS (5), 408 to Rožany (5), 410 to Severní (3), 437 to Rychnov (11; 3 buses as really, with 2 the round is one minute too long), 237 by Kotva (3) and on to the bus station (2, as 7 of the 10 real ones), 212 by Čechy (4), 424 by Blankartice (12), 436 by Brložec (2).
- **On call** (`registers/ULK/2026-12-22/ondemand.tsv`): no whole trip, only stops. On the road or 1 to 4 minutes from it, so every bus calls: Žďár (453), Knínice and Týniště (452), Vlachovka and Chuderovec (454), Neznabohy (472), Čermná (470, its only line). A detour of 6 minutes: Čeřeniště (453), Brozánky, Hliňany and Habří (457); no other bus goes there, a line of its own would cost a bus, the detour costs none, so every bus of the one direction calls. 457 with four rows every 180, half of them straight, also needs 1 bus; the two rows every 90 are less to type and stay. Suchá (456) is a regular stop on the way out. Touchořiny (452, one bus) is on 636 + 631 of Litoměřicko.
- **Saxony:** only the Czech stops of 001401 and 001452 are typed. The running times between Jiříkov and Rumburk and between Rumburk and Varnsdorf are the real ones; on the second stretch the bus goes through Seifhennersdorf.
- **Night lines:** 801, 232 and 233 run between 23:58 and 4:22 only and have no stop of their own by day; not typed.
- **Turns of 1 minute, as in the timetable:** 191 at Kaufland (14:27 / 14:28), 403 at Krásné Pole (13:09 / 13:10), 408 at Rožany (14:58 / 14:59), 439 at Sněžník (12:57 / 12:58), 470 at Čermná (12:57 / 12:58).
- **Ústí nad Labem:** 456, 457, 458 and 472 end at the railway station and start at Mírové náměstí: everyone gets off, 4 minutes at least between them. At Nebočady (209) the same between konečná and Nebočady, in Děčín (237) between the bus station and the railway station.
- **Stop lists joined from two real trips:** 404 out, 422 both ways, 437 back, 451 Suletice – Krásný Les, 455 back, 436 out (Brložec), 452 to Verneřice (Týniště and Knínice in one bus). Every neighbouring pair of stops on every row is run by a real bus in that direction, and no running time is below the sum of the shortest real ones.
- **Run-ons:** `through-links.tsv`. 459 has no other line, so the school bus Ústí – Tisá – Petrovice – Krásný Les is typed as one line of six rows, 451 + 452 + 459. Its run on as 451 at 14:02 is dropped.
  Not typed as joins, everyone changes here: 421 ⇄ 422 at Česká Kamenice (15:35 / 15:38, 16:11 / 16:15), 421 → 436 at Srbská Kamenice (18:24 / 18:26) and 439 → 432 at Jílové, papírny (18:12) have a "navazuje" note in the timetable, which is a connection; 423 → 437 at Verneřice (16:56 / 16:57) has no word there.

## 3. Shared roads, by hand

No line was moved away from another one: each stands on the minutes its own real buses keep. Where the real buses run together (201 with 212 and 204 in the centre, 456 and 457 at 15:43, 404 and 407 into Krásná Lípa, 458 and 486 at Krupka), so do ours.

- **Děčín, railway station – Myslbekova:** 201 :05 and 202 :00 every 10 minutes, 5 minutes apart both ways, as really. 209 at :10, :30, :50.
- **Děčín – Boletice:** 209 towards Nebočady passes Křešice škola at :05/:10, :25/:30, :45/:50, 450 at :15; back 209 at :05, :25, :45 and 450 at :42, 3 minutes before it, as really at 13:42 / 13:45.
- **Děčín – Ludvíkovice:** 432 :12 and :42, 402 :51 from Děčín, škola; back 432 :14 and :44, 402 :06.
- **Děčín – Hřensko:** 438 12:07, 14:07, 16:07, 18:07 and 434 12:12, 15:12, 18:12. The 12:07 and the 18:12 have no real bus and run 5 minutes from the other line; the real ones are spread as in the timetable.
- **Varnsdorf – Rumburk:** from the bus station 410 :17 by Studánka and 401 :42 by Seifhennersdorf, 410 Rumburk 13:02, 14:11, 14:36; back from Rumburk, Bytex 401 :03, 410 :26, 410 Rumburk 13:51, 14:35, 14:55.
- **Krásná Lípa – Rumburk:** 409 :48, 409 Horní Podluží 14:20, 15:19, 16:19; back 409 :00, the other 13:30, 14:35, 15:35. 404 goes by Staré Křečany and leaves Krásná Lípa at :00, 12 minutes after 409.
- **Ústí – Velké Březno:** 450 :06, 450 Děčín :36 every second hour, 451 :43, 452 :23 from the railway station; on the real minutes.
- **Ústí – Předlice – Chabařovice:** 458 :08 and :38, 454 :23, 450 :53 from Divadlo; on the real minutes.
- **Ústí – Trmice:** 456 :39, 457 at 12:43, 14:13, 15:43, 17:13, 18:43 from Mírové náměstí: every third bus of 457 4 minutes behind 456, as really at 15:43 and 19:43. Towards Ústí 456 passes Nové Předlice at :58, 1 minute after 450 (:57), as the real 13:32 from Chvalov does, and every third bus 1 minute before 457 (13:59, 16:59, 19:59).
- **Libouchec – Jílové:** 432 :05, 472 :33; back 472 :16, 432 :41.

## 4. Line by line

Real trips leaving 12:00 – 20:00; behind a departure the minutes to the nearest slot of the line in its direction, at the trip's own first stop or, where no row serves that, at the first stop both serve (+ typed later, – typed earlier), nothing = exact. The 13:26 of 409 shows +27, because 409 Horní Podluží begins one stop later, at Bytex, and is exact there. The 17:05 and the 19:05 of 432 are exact at Libouchec, but go to Labská Stráň here, not to Janov.

| Line | Simutrans lines | buses | real out / back | typed out / back | real departures out | back |
|---|---|---|---|---|---|---|
| MHD Varnsdorf 191 | MHD Varnsdorf 191 every 480 | 1 | 2 / 2 | 2 / 2 | 14:07 15:07 | 13:28 14:28 |
| MHD Děčín 201 | MHD Děčín 201 every 10 | 7 | 39 / 40 | 48 / 48 | 12:08 12:23 (-5) 12:25 (+3) 12:38 12:48 12:58 13:08 13:18 13:28 13:38 13:48 13:58 14:08 14:18 14:28 14:38 14:48 14:58 15:08 15:18 15:28 15:38 15:48 15:58 16:08 16:18 16:28 16:38 16:53 (-5) 17:08 17:23 (-5) 17:38 17:53 (-5) 18:08 18:23 (-5) 18:41 (-3) 19:01 (-3) 19:21 (-3) 19:53 (-5) | 12:02 (+1) 12:10 (+3) 12:17 (-4) 12:32 (+1) 12:42 (+1) 12:50 (+1) 13:02 (+1) 13:12 (+1) 13:22 (+1) 13:32 (+1) 13:42 (+1) 13:52 (+1) 14:02 (+1) 14:10 (+1) 14:22 (+1) 14:30 (+1) 14:40 (+1) 14:52 (+1) 15:00 (+1) 15:12 (+1) 15:22 (+1) 15:32 (+1) 15:42 (+1) 15:52 (+1) 16:02 (+1) 16:12 (+1) 16:20 (+1) 16:32 (+1) 16:42 (+1) 16:52 (+1) 17:07 (-4) 17:22 (+1) 17:37 (-4) 17:52 (+1) 18:07 (-4) 18:22 (+1) 18:38 (-5) 18:58 (-5) 19:22 (+1) 19:46 (-3) |
| MHD Děčín 202 | MHD Děčín 202 every 20 | 7 | 39 / 39 | 48 / 48 | 12:05 (+1) 12:20 (-4) 12:35 (+1) 12:46 12:56 13:06 13:16 13:26 13:36 13:46 13:56 14:06 14:16 14:26 14:36 14:46 14:56 15:06 15:16 15:26 15:36 15:46 15:56 16:06 16:16 16:26 16:36 16:51 (+5) 17:05 (+1) 17:20 (-4) 17:35 (+1) 17:50 (-4) 18:05 (+1) 18:20 (-4) 18:35 (+1) 18:50 (-4) 19:09 (-3) 19:27 (-1) 19:34 (+2) | 12:13 (-3) 12:28 (+2) 12:40 12:50 13:00 13:10 13:20 13:30 13:40 13:50 14:00 14:10 14:20 14:30 14:40 14:50 15:00 15:10 15:20 15:30 15:40 15:50 16:00 16:10 16:20 16:30 16:40 16:50 17:00 17:13 (-3) 17:28 (+2) 17:43 (-3) 17:58 (+2) 18:13 (-3) 18:28 (+2) 18:43 (-3) 18:58 (+2) 19:17 (+3) 19:37 (+3) |
| MHD Děčín 204 | MHD Děčín 204 every 30; MHD Děčín 204 sídliště every 60 | 2; 1 | 22 / 21 | 24 / 24 | 12:13 (-15) 12:21 (-15) 12:58 13:06 13:36 13:58 14:06 14:16 (-10) 14:36 14:58 15:06 15:36 15:58 16:06 16:36 17:06 17:36 18:06 18:37 (-1) 19:07 (-1) 19:27 (+9) 19:42 (+1) | 12:21 (+14) 12:35 (-15) 12:50 (-15) 13:20 13:37 13:37 (-2) 14:05 14:20 14:35 15:05 15:20 15:35 16:05 16:20 16:35 17:05 17:31 (+4) 18:05 18:35 19:05 19:34 (+1) |
| MHD Děčín 208 | MHD Děčín 208 every 80 | 1 | 5 / 5 | 6 / 6 | 13:11 (+24) 14:55 16:15 17:35 19:20 (-25) | 13:50 (+21) 15:31 16:51 18:11 19:55 (-24) |
| MHD Děčín 209 | MHD Děčín 209 every 40 | 3 | 24 / 24 | 24 / 24 | 12:16 (-9) 12:37 (-10) 13:06 (+1) 13:21 (+6) 13:36 (-9) 13:52 (-5) 14:06 (+1) 14:24 (+8) 14:27 14:37 (-10) 14:47 15:07 15:24 (+3) 15:47 15:56 (-9) 16:07 16:33 (-6) 17:12 (-5) 17:25 (+2) 17:47 18:26 (+1) 18:47 19:17 (-10) 19:45 (+2) | 12:21 (-4) 12:46 (-9) 13:10 (+7) 13:38 (-1) 13:53 (+4) 14:04 (-7) 14:22 (-5) 14:41 (-4) 14:51 (+6) 15:01 (-4) 15:08 (+9) 15:21 (-4) 15:41 (-4) 15:56 (+1) 16:21 (-4) 16:32 (+5) 16:46 (-9) 17:07 (-10) 17:46 (-9) 17:55 (+2) 18:21 (-4) 18:56 (+1) 19:19 (-2) 19:47 (-10) |
| MHD Děčín 210 | MHD Děčín 210 Jalůvčí every 60; MHD Děčín 210 Maxičky every 60 | 1; 1 | 18 / 15 | 16 / 16 | 12:49 (+15) 13:28 (-15) 13:45 (-6) 13:59 (+5) 14:05 (-15) 14:34 (+5) 15:04 15:39 16:04 16:39 17:04 17:16 (-3) 17:30 (+9) 17:50 18:07 (-3) 18:37 (+27) 18:55 (+9) 19:32 (+7) | 12:20 (+10) 13:20 (+10) 13:40 (-10) 14:15 (+5) 14:25 (-20) 15:05 15:30 16:05 16:30 17:05 17:30 18:05 18:30 19:10 (+20) 19:57 (+8) |
| MHD Děčín 212 | MHD Děčín 212 every 30 | 2 | 14 / 14 | 16 / 16 | 12:00 (+5) 13:05 13:30 (+5) 14:05 14:39 (-4) 15:05 15:33 (+10) 15:35 16:07 (-2) 16:30 (+5) 17:05 17:40 (-5) 18:40 (-5) 19:55 (+10) | 12:30 (+3) 13:13 (+3) 13:33 14:10 (-7) 14:33 15:05 (-2) 15:48 (-15) 15:52 (-4) 16:13 (+3) 16:33 17:28 (-12) 17:31 (+2) 18:12 (-9) 19:27 (+6) |
| MHD Děčín 214 | MHD Děčín 214 every 45 | 2 | 11 / 12 | 11 / 10 | 12:25 12:46 (-11) 13:25 (-15) 14:38 (+2) 15:07 (+18) 15:17 (+18) 15:32 (-7) 16:00 (+10) 16:59 (-4) 17:27 (+13) 18:34 (-9) | 12:05 (-10) 13:05 (+20) 14:02 (+5) 14:28 (-8) 14:55 (+10) 15:22 (-17) 15:37 16:37 (-15) 17:15 (+5) 17:51 (+1) 18:20 (-15) 19:01 (+21) |
| MHD Děčín 218 | MHD Děčín 218 every 60 | 1 | 6 / 7 | 8 / 8 | 12:38 13:38 14:38 15:38 16:38 17:38 | 12:00 13:00 14:00 15:00 16:00 17:00 18:00 |
| MHD Děčín 232 | not typed | – | 0 / 0 | 0 / 0 | – | – |
| MHD Děčín 233 | not typed | – | 0 / 0 | 0 / 0 | – | – |
| MHD Děčín 237 | MHD Děčín 237 every 60 | 1 | 10 / 7 | 8 / 8 | 13:00 (-25) 13:35 14:01 (-26) 14:15 (+28) 14:35 (+8) 15:01 (-26) 15:31 (+4) 16:30 (+5) 17:35 18:05 (-30) | 12:58 (-3) 13:32 (-22) 14:10 14:40 (-30) 15:10 17:10 18:10 |
| 401 | 401 every 60 | 2 | 8 / 8 | 8 / 8 | 12:38 13:38 14:38 15:38 16:38 17:38 18:38 19:38 | 12:28 (+3) 13:28 (+3) 14:28 (+3) 15:28 (+3) 16:28 (+3) 17:28 (+3) 18:28 (+3) 19:28 (+3) |
| 402 | 402 every 60 | 4 | 8 / 8 | 8 / 8 | 12:55 13:55 14:55 15:55 16:55 17:55 18:55 19:55 | 12:38 13:38 14:38 15:38 16:38 17:38 18:38 19:38 |
| 403 | 403 every 120; 403 Rybniště every 120 | 1; 1 | 6 / 6 | 8 / 8 | 12:20 13:20 14:20 15:20 16:20 17:20 | 13:10 14:02 (+2) 15:10 16:04 17:10 18:04 |
| 404 | 404 every 120 | 1 | 3 / 4 | 4 / 4 | 13:31 16:15 (-33) 17:36 (-5) | 12:48 (+12) 15:27 (-27) 16:49 (-8) 18:58 (+2) |
| 406 | 406 every 120 | 1 | 3 / 4 | 4 / 4 | 13:30 14:30 (-60) 15:30 | 12:16 14:16 15:16 (-60) 16:16 |
| 407 | 407 every 60 | 2 | 7 / 6 | 8 / 8 | 12:43 13:59 14:38 (+5) 15:43 16:43 17:43 18:59 | 13:33 14:28 15:28 16:33 17:33 18:33 |
| 408 | 408 every 60 | 1 | 5 / 5 | 8 / 8 | 13:34 14:34 15:34 16:34 17:34 | 13:04 14:12 14:59 16:04 17:04 |
| 409 | 409 every 60; 409 Horní Podluží every 480 | 3; 1 | 10 / 11 | 11 / 11 | 12:33 13:33 14:04 14:33 15:18 (+1) 15:33 16:33 17:33 18:33 19:33 | 12:07 13:07 13:26 (+27) 14:07 14:35 15:07 15:35 16:07 17:07 18:07 19:07 |
| 410 | 410 every 60; 410 Rumburk every 480 | 3; 2 | 11 / 10 | 11 / 11 | 12:09 13:02 13:09 14:07 (+2) 14:11 14:36 15:09 16:09 17:09 18:09 19:09 | 12:33 13:33 14:30 14:33 14:53 15:33 16:30 17:44 18:33 19:44 |
| 421 | 421 every 120 | 1 | 4 / 3 | 4 / 4 | 14:05 15:05 (-60) 16:15 (-10) 18:10 (-5) | 14:22 15:22 (-60) 16:32 (-10) |
| 422 | 422 every 120 | 1 | 5 / 5 | 4 / 4 | 12:34 13:34 (-60) 14:10 15:38 (-56) 17:54 (+40) | 12:09 (-50) 13:05 15:25 (-3) 15:55 (-50) 17:42 (-20) |
| 423 | 423 Verneřice every 180 | 1 | 2 / 1 | 3 / 2 | 13:07 16:07 | 14:54 |
| 424 | 424 every 80 | 1 | 4 / 4 | 6 / 6 | 13:04 14:39 (-15) 15:29 (+15) 17:04 | 13:35 (+10) 15:05 16:25 17:25 (+20) |
| 431 | 431 every 60 | 1 | 5 / 5 | 8 / 8 | 12:48 (-20) 14:28 15:28 16:28 18:38 (-10) | 13:19 (-20) 14:59 15:59 17:01 19:09 (-10) |
| 432 | 432 every 60 | 5 | 14 / 13 | 16 / 16 | 12:05 12:44 13:05 13:44 14:05 14:44 15:05 15:44 16:05 16:44 17:05 18:05 18:12 (+4) 19:05 | 12:46 12:47 13:21 13:46 14:21 14:46 15:21 15:46 16:21 16:46 17:51 (-30) 18:46 19:21 |
| 434 | 434 every 180 | 2 | 2 / 2 | 3 / 3 | 12:12 15:12 | 12:01 15:01 |
| 436 | 436 every 90 | 2 | 6 / 5 | 6 / 6 | 13:40 14:40 (+30) 15:54 (-40) 16:44 18:26 (+27) 18:40 (-30) | 12:17 14:47 (+30) 15:56 (-30) 16:56 17:47 (+30) |
| 437 | 437 every 60 | 3 | 10 / 9 | 8 / 8 | 12:35 13:35 14:05 (-30) 14:35 15:35 16:35 16:57 (+25) 17:35 18:35 19:35 | 12:00 13:00 13:17 (+5) 14:33 15:35 (-13) 16:33 17:17 (+5) 17:33 18:33 |
| 438 | 438 every 120 | 1 | 3 / 3 | 4 / 4 | 14:07 16:07 18:07 | 15:05 17:05 19:05 |
| 439 | 439 every 90 | 1 | 4 / 4 | 5 / 5 | 12:44 14:44 (-30) 15:44 17:44 (-30) | 12:58 14:58 (-30) 15:58 17:58 (-30) |
| 450 | 450 every 60; 450 Děčín every 120 | 3; 1 | 10 / 8 | 12 / 12 | 12:03 12:43 13:33 13:43 14:43 15:33 (-30) 15:43 16:43 17:43 18:43 | 12:59 14:02 14:32 15:02 16:02 17:02 19:01 (-10) 19:29 (-30) |
| 451 | 451 every 120; 451 + 452 + 459 every 480 | 3; 1 | 8 / 8 | 8 / 9 | 12:56 (+5) 13:06 (-57) 14:02 (-60) 15:09 (-60) 16:09 17:02 18:09 19:22 (-10) | 12:38 12:56 13:27 (-49) 14:38 15:38 (-6) 16:42 17:38 (-6) 19:28 (+4) |
| 452 | 451 + 452 + 459 every 480; 452 every 60 | 1; 4 | 11 / 9 | 9 / 9 | 12:44 (+1) 13:17 (+28) 13:37 13:47 (-2) 14:18 (+13) 14:47 (-2) 15:47 (-2) 16:45 17:47 (-2) 18:47 (-2) 19:47 (-2) | 12:37 (-2) 13:26 (-20) 13:35 14:35 15:35 16:37 (-2) 17:35 18:37 (-2) 19:39 (-4) |
| 453 | 453 every 60 | 3 | 8 / 9 | 8 / 8 | 12:43 (+1) 13:06 14:05 (+1) 15:06 16:05 (+1) 17:06 18:13 19:13 | 12:04 12:30 13:36 (-6) 14:36 (-6) 15:30 16:36 (-6) 17:36 (-6) 18:36 (-6) 19:36 (-6) |
| 454 | 454 every 60 | 2 | 7 / 8 | 8 / 8 | 13:11 14:06 (+2) 15:06 (+2) 16:08 17:08 18:11 19:08 | 12:54 (-20) 13:03 14:03 15:03 16:03 17:03 18:03 19:03 |
| 455 | 455 every 480 | 1 | 3 / 3 | 3 / 3 | 12:15 14:05 17:10 | 12:44 (+42) 14:54 17:54 (+12) |
| 456 | 456 every 60 | 2 | 7 / 5 | 8 / 8 | 12:39 13:19 (+20) 14:59 (-20) 15:39 16:39 18:09 (-30) 19:39 | 12:16 (+10) 13:32 (-6) 15:42 (-16) 16:32 (-6) 17:22 (+4) |
| 457 | 457 every 90 | 1 | 5 / 4 | 5 / 5 | 12:23 (+20) 14:13 15:43 17:43 (-30) 19:43 (+30) | 13:10 (+17) 14:57 16:27 18:37 (-40) |
| 458 | 458 every 30 | 3 | 13 / 13 | 16 / 16 | 12:34 13:04 13:34 14:04 14:34 15:04 15:34 16:04 16:34 17:04 17:34 18:34 19:34 | 12:48 13:18 13:48 14:18 14:48 15:18 15:48 16:18 16:48 17:18 17:48 18:48 19:48 |
| 459 | 451 + 452 + 459 every 480 | 1 | 0 / 1 | 1 / 1 | – | 13:46 (-1) |
| 470 | 470 every 480 | 1 | 3 / 3 | 3 / 3 | 12:50 13:50 14:50 | 12:58 13:58 14:58 |
| 472 | 472 every 60 | 2 | 8 / 7 | 8 / 8 | 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 | 13:10 14:10 15:10 16:10 17:10 18:10 19:10 |
| 801 | not typed | – | 0 / 0 | 0 / 0 | – | – |

## 5. Stops on no line

- Lovečkovice, Touchořiny (452): One bus on call, the 17:57 of 452 to Verneřice. 636 + 631 (Litoměřicko page) goes there every two hours both ways.

## 6. Checks

- `run.py --audits`: scope 47 of 47 lines, all versions valid on 12 January 2027, trip counts equal. 653 afternoon stops, 652 on a line, 1 with a reason. Step 4: 76 of 106 rows pass, 29 have a window slot without a real bus and one row of 202 has fewer slots than real buses take its road: intervals denser than the real buses or bent minutes, each under To check.
- `path_check`: one slot, 212 at 15:05, whose real bus ends at the bus station. `branch_check`: 212, 214, 237, 432 and 451, rows read at a midpoint on purpose; the other end has its own row or is on the card. `passing_check`: 202, 209, 214, 201, 210, 212, 436, 456 (bent minutes or the other road), 237, 421, 422 one way.
- `simplify_check` against an empty design: LIMIT 0, SWITCH 1 (451 + 452 + 459, the through line), STOPS 0.
- `share_check`: 0 rows; with `--stops` only Touchořiny. `village_check`: 0 of 80 villages thin. `places_check` (a copy with this page): every settlement on a line but Ústí, Krajský soud, one bus at 22:33 (458).
- `thin_both`: Kaufland – Oblouková, 24 typed for 26 and 30 (202 goes there every second time; 209 also stops at Kaufland).
- `settle_check --min 2`: Janov and Růžová from Libouchec and Jílové, Kamenec (2 to 0: the evening buses of 432 that go through; here one changes at Jílové, náměstí), Libouchec from Ústí (18 to 16) and Lovečkovice to Verneřice (10 to 8): one of the two is the edge of the window (12:00, 19:58), the other the short trip named on 452.
- `far_check --min 45` (with Litoměřicko): twelve trips: 406 14:30, 15:16; 421 15:05, 15:22; 422 12:09, 13:34, 15:38, 15:55; 451 14:02 from Krásný Les; 431 17:01 from Javory, 408 13:34 by Vilémov, 452 at Touchořiny. All on the card or under To check. The trips of 451 to and from Zadní Telnice an hour off are not listed, because the hourly line passes the crossroads 3 minutes away.
- `oneway_check`: 29 stretches, 22 of them short by one bus. By more: Kaufland (above), 237 between Dopravní podnik and Desta (the two trips from the garage), Verneřice – Lovečkovice (above), 408 by the straight road back (16:04, 17:04: every bus goes by Vilémov here), and Bynov – Horní Oldřichov, two evening buses of 202 (19:06, 19:31 there; 218 runs there from the centre).
- `fast_check`: two single trips, 436 15:56 by Ludvíkovice and 437 15:35 past Verneřice; both on the card or here.
- `spacing_check`, `spacing6` with Litoměřicko and Teplicko · Mostecko: 404 + 407 at Krásná Lípa leave together every second hour; the wait there is 29 minutes, really 36, and 404 meets 407 to Varnsdorf there: left. 458 + 486 at Krupka: both on their real minutes. I also compared every single row at every shared stop: nothing else is worse than really.
- `double_check`: eight pairs, all in the centre of Děčín or on real minutes.
- `audit/real_minutes.py`: 12 of 106 rows have no real bus in their minute at the first stop. Six of them stand on real minutes all the same: 214 from Škrabky (12:25) and 407 from Brtníky (:43), whose real buses end before the typed end, 437 (Verneřice :33), 451 by Bláhov (Homole :42), 451 from Krásný Les (17:02) and 459 (7:40). Bent, each named above or under To check: 201 back (1 minute), 209 at Nebočady (two rows), 401 (3 minutes), 404 back, 456 from Chvalov (6 minutes).
- Own proof: 110 rows, every offset is (real – 61) mod the interval; every pair of neighbouring stops is run by a real bus of that direction; every row starts where the one before ends, but for the empty runs named above; bus counts equal in a simulation of each round; no name twice on the page or on Litoměřicko, Lounsko · Chomutovsko, Chomutov · Jirkov and Teplicko · Mostecko; under 256 entries.
- `kraj_check` was not run: it needs the vehicle rosters.

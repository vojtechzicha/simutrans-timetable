# Method check, Chomutov · Jirkov, 22 Dec 2026

Timetable: CIS JŘ bus and city exports of 22 Dec 2026, read for Tuesday 12 January 2027. All 20 licences of `scope.json` are read, every trip runs on all five workdays, and the trip counts equal the plan's.
Versions: 525303 `6260.zip`, 525314 `5024.zip`, 525317 `7743.zip` (13 Dec 2026 – 11 Dec 2027). Their other versions (`5086`, `5344`, `3221`, to 31 December) have the same trips without the stop Riegrova, 303 up to 4 minutes later on its way; the works ended on 22 December (`works.md`). `3607.zip` of 525303 (from 13 July 2026, no Jezero) is a dead version: the January timetables of 303 and 314 both run to Jezero.
There was no draft. No line of the save has a time here, so every line was free. The lines are set in `authoring/set_lines.py`; `authoring/measure.py` measures the shared roads.

## 1. Totals

| | before | now |
|---|---|---|
| Simutrans lines | 0 | 18 |
| rows | 0 | 39 |
| typed departures (Offset + Also at) | 0 | 39 |
| every-480 lines | 0 | 1 |
| vehicles | 0 | 29 (trolleybuses 11, buses 18) |

At the busiest minute of the afternoon (14:43) 24 real vehicles are on the road at once, 3 minutes of turn counted: 9 trolleybuses (14:13) and 16 buses (14:55), not counting those that wait longer at a terminal. The trolleybuses' own timetable needs 11 with its waits.

## 2. Hand decisions

1. **Trolleybuses on their real minutes.** Between 13:00 and 18:00 all six are exact clock-face lines that pass Kamenná every 7 or 8 minutes towards the centre and every 5 to 10 back. 350 and 351 have six trips each way, so every 80 would be nearer in number; they stay every 60, because any other interval breaks that spacing.
2. **350 + 351 and 352 + 353 are one Simutrans line each.** The shared need count (`slot_need`, turns of 2 minutes) gives 2 trolleybuses for each of the four lines alone, because each waits 24 to 46 minutes at both ends: 8. In pairs they need 3 + 3 = 6. The export names no run-on, so this is switching: everyone gets off at Písečná. The whole day's trips chained first in, first out at the terminals also give 6 vehicles, which change between 352 and 353 or 350 and 351 at Písečná at most turns. Four rows, one value each.
3. **340 and 350 / 352 stay apart at poliklinika**, where every trolleybus waits 24 minutes: no exchange of numbers there saves one.
4. **Rings:** 341 (Jirkov, Horník), 307 (Vodní) and 314 (poliklinika) start and end at one stop, the arrival-only last stop has the same name, and the network map of the city's transport plan 2026–2030 draws one terminal and calls them okružní. One row each, nobody has to get off.
5. **307 every 45.** Nine real rounds: every 60 types eight, every 40 needs a second bus, because the round by Železárny and V Loužích takes 39 minutes.
6. **309 Nové Spořice is a circuit of four rows, every 120.** Really six buses out and five back, four and three of them at Masokombinát and two and two at Vodní. Two rows to Vodní every 60 would take the direct bus from Masokombinát and leave Masokombinát one departure short; the circuit gives both ends their number with the same one bus. Its minutes are the real 14:40, 15:16, 15:45 and 16:14.
7. **314 every 90 (after the review; every 60 before).** Four real rounds between 14:30 and 17:05. Every 90 types five, none of the real ones more than 35 minutes from a slot, with 1 bus. Every 120 types four but leaves the 15:25 55 minutes off; every 60 types eight. Every 60 stands under To check.
8. **Every bus goes the longer way** where only some do and it costs no bus: 303 to Jezero by SD aréna and Aquasvět, 306 to Globus (on the way out by Povodí Ohře, as the real 14:40; back straight, as the 16:00), 307 by Železárny and V Loužích (as the 14:34), 308 by Průmyslová zóna I (as the 13:30 and the 14:10), 309 from Černovice by PZ Nové Spořice (as the 14:11), 313 by Březenec (as the 15:40 and the 15:19), 317 to Přečaply by Průmyslová zóna II.
9. **317 by Průmyslová zóna II both ways** joins two roads: the 14:00 and the 14:20 to Přečaply with the 12:50 and the 13:22, which turn at the zone. Dukelská II – zone (2 minutes) is run by 317, Důl Jana Žižky – zone (1 minute) by 312; from the zone to Důl Jana Žižky no real bus runs. The other way would be one more every-480 line and one more bus for two trips.
10. **Names:** the numbers 301–353 stand on no other line of the kraj, so the lines carry no town.

## 3. Every public line

"Real" and "typed" are departures 12:00–20:00, first direction / second; short trips count. The minutes are real minutes; the typed Offset is 61 less, mod the interval.

| Line | Simutrans line | Every | Minutes (running time) | Vehicles | Real | Typed |
|---|---|---|---|---|---|---|
| 340 | 340 | 30 | Jirkov AN :17 :47 (32 min); poliklinika :13 :43 (31 min) | 3 | 14 / 14 | 16 / 16 |
| 341 | 341 | 30 | Jirkov, Horník :03 :33 (57 min) | 2 | 13 (ring) | 16 |
| 350 | 350 + 351 | 60 | Písečná :32 (24 min); poliklinika :20 (26 min) | 3 | 6 / 6 | 8 / 8 |
| 351 | 350 + 351 | 60 | Písečná :02 (26 min); bus station :52 (25 min) | 3 | 6 / 6 | 8 / 8 |
| 352 | 352 + 353 | 60 | Písečná :47 (24 min); poliklinika :35 (26 min) | 3 | 8 / 8 | 8 / 8 |
| 353 | 352 + 353 | 60 | Písečná :17 (26 min); bus station :09 (25 min) | 3 | 8 / 8 | 8 / 8 |
| 301 | 301 | 30 | Jirkov AN :05 :35 (35 min); Globus :25 :55 (32 min) | 3 | 14 / 16 | 16 / 16 |
| 302 | 302 | 60 | bus station :20 (26 min); Jirkov, Kaufland :50 (26 min) | 1 | 8 / 8 | 8 / 8 |
| 303 | 303 | 30 | Povodí Ohře :20 :50 (24 min); Jezero :22 :52 (25 min) | 2 | 13 / 13 | 16 / 16 |
| 304 | 304 | 60 | Podhorská :32 (19 min); poliklinika :10 (19 min) | 1 | 7 / 7 | 8 / 8 |
| 306 | 306 | 120 | poliklinika 12:40 14:40 16:40 18:40 (30 min); Globus 12:00 14:00 16:00 18:00 (26 min) | 1 | 4 / 4 | 4 / 4 |
| 307 | 307 | 45 | Vodní 12:10 12:55 13:40 14:25 15:10 15:55 16:40 17:25 18:10 18:55 19:40 (39 min) | 1 | 9 (ring) | 11 |
| 308 | 308 | 40 | Okály 12:25 13:05 13:45 14:25 15:05 15:45 16:25 17:05 17:45 18:25 19:05 19:45 (23 min); Droužkovice 12:28 13:08 13:48 14:28 15:08 15:48 16:28 17:08 17:48 18:28 19:08 19:48 (23 min) | 2 | 11 / 10 | 12 / 12 |
| 309 | 309 Černovice and 309 Nové Spořice | 60 / 120 | Masokombinát :44 (19 min); Černovice :11 (21 min); Nové Spořice 12:40 14:40 16:40 18:40 (14 min); Vodní 13:16 15:16 17:16 19:16 (14 min); Nové Spořice 13:45 15:45 17:45 19:45 (15 min); Masokombinát 12:14 14:14 16:14 18:14 (16 min) | 1 + 1 | 13 / 12 | 16 / 16 |
| 310 | left out | – | – | – | 0 | 0 |
| 312 | 312 | 480 | Okály 13:30 (16 min); Důl Jana Žižky 14:12 (16 min) | 1 | 1 / 1 | 1 / 1 |
| 313 | 313 | 60 | Jirkov AN :47 (27 min); Jirkov, Kaufland :19 (25 min) | 1 | 8 / 8 | 8 / 8 |
| 314 | 314 | 90 | poliklinika 13:00 14:30 16:00 17:30 19:00 (37 min) | 1 | 4 (ring) | 5 |
| 316 | 316 | 60 | Jirkov AN :00 (25 min); bus station :30 (24 min) | 1 | 8 / 8 | 8 / 8 |
| 317 | 317 | 90 | bus station 13:00 14:30 16:00 17:30 19:00 (19 min); Přečaply 13:26 14:56 16:26 17:56 19:26 (20 min) | 1 | 5 / 5 | 5 / 5 |

350 and 351 share 3 trolleybuses, 352 and 353 share 3.

**340.** Real: Jirkov AN – poliklinika 12:28, 12:47, 13:17, 13:47, 14:17, 14:47, 15:17, 15:47, 16:17, 16:47, 17:17, 17:47, 18:32, 19:33; poliklinika – Jirkov AN 12:43, 13:13, 13:43, 14:13, 14:43, 15:13, 15:43, 16:13, 16:43, 17:13, 17:43, 18:13, 18:43, 19:56. Exact but for the 12:28 and the hourly evening. Every 40 would type 12 of 14.

**341.** Real: Jirkov, Horník – Jirkov, Horník 12:03, 13:03, 13:33, 14:03, 14:33, 15:03, 15:33, 16:03, 16:33, 17:03, 17:33, 18:03, 19:03. All 13 real rounds are exact; 12:33, 18:33 and 19:33 are extra. Its way back to Jirkov (Lipská I – Horník) is 15 minutes behind 340 and between 350 and 352.

**350.** Real: Písečná – poliklinika 13:32, 14:32, 15:32, 16:32, 17:32, 18:25; poliklinika – Písečná 14:20, 15:20, 16:20, 17:20, 18:20, 19:00. See decision 1 and 2. The 18:25 and the 19:00 are bent (7 and 20 minutes).

**351.** Real: Písečná – bus station 13:02, 14:02, 15:02, 16:02, 17:02, 18:02; bus station – Písečná 13:52, 14:52, 15:52, 16:52, 17:52, 18:52. All 12 real trips exact. On the card of 350.

**352.** Real: poliklinika – Písečná 12:35, 13:35, 14:35, 15:35, 16:35, 17:35, 18:35, 19:43; Písečná – poliklinika 12:47, 13:47, 14:47, 15:47, 16:47, 17:47, 18:59, 19:53. See decision 2. 13 of 16 real trips exact, the others 6 to 12 minutes.

**353.** Real: bus station – Písečná 12:17, 13:09, 14:09, 15:09, 16:09, 17:09, 18:09, 19:13; Písečná – bus station 12:25, 13:17, 14:17, 15:17, 16:17, 17:17, 18:17, 19:25. 12 of 16 exact, the others 4 to 8 minutes. On the card of 352.

**301.** Real: Jirkov AN – Globus 12:00, 12:30, 13:00, 13:30, 14:10, 14:40, 15:10, 15:35, 16:00, 16:45, 17:20, 18:20, 19:10, 19:50; Globus – Jirkov AN 12:10, 12:40, 13:10, 13:50, 14:10, 14:55, 15:25, 15:50, 16:25, 16:40, 17:25, 18:25, 19:05, 19:25; Kadaňská kaplička – Jirkov AN 13:50, 14:55. Every 30 is the plainest interval with at least 14. Globus :25/:55 are the real minutes of six buses. Jirkov :05/:35: ten of 14 real buses within 5 minutes, and 8 minutes ahead of 302 towards Kostnická (Březenecká I :56 and :04); at :10/:40 (four exact) 302 would follow 3 minutes behind all afternoon, at :00/:30 (five exact) 301 would ride with 341 from Dvořákova to Březenecká I. The 13:50 and the 14:55 from Kadaňská kaplička run 2 minutes ahead of the bus from Globus and are left to its slot: 16 typed for 16 real.

**302.** Real: bus station – Jirkov, Kaufland 12:20, 13:20, 14:20, 15:20, 16:20, 17:20, 18:20, 19:20; Jirkov, Kaufland – bus station 12:50, 13:50, 14:50, 15:50, 16:50, 17:50, 18:50, 19:50. Exact.

**303.** Real: Jezero – Povodí Ohře 12:02, 14:55, 15:27, 17:22, 18:47; Povodí Ohře – Aquasvět 12:10, 13:20, 13:50, 16:20, 17:20, 19:20; Povodí Ohře – Jezero 12:45, 14:25, 14:55, 16:50, 18:20; SD aréna – Povodí Ohře 12:56, 13:46, 14:26, 16:51, 18:06, 19:56; Povodí Ohře – Zadní Vinohrady 15:25, 16:00; Zadní Vinohrady – Povodí Ohře 15:55, 16:25. Every 40 would type 12 for 13. All in one line, 2 buses; the real ends Aquasvět, SD aréna and Zadní Vinohrady lie on the way.

**304.** Real: poliklinika – Podhorská 12:15, 14:10, 15:10, 16:00, 17:00, 18:10, 19:30; Podhorská – poliklinika 12:55, 14:32, 15:32, 16:26, 17:26, 18:35, 19:55. Podhorská :32 and poliklinika :10 are the real 14:32, 15:32, 14:10, 15:10 and 18:10.

**306.** Real: Autoškola – poliklinika 12:15, 13:30, 17:15; poliklinika – Lipská II 12:50, 16:37; poliklinika – Globus 14:40, 18:15; Globus – poliklinika 16:00. Four each way: every 120. The bus stands 50 minutes at Globus, as the real one does from 15:10 to 16:00.

**307.** Real: Vodní – Vodní 12:14, 12:55, 13:35, 14:34, 15:24, 16:14, 17:14, 18:05, 19:19. See decision 5. V Loužích and Železárny have no other bus.

**308.** Real: Okály – Droužkovice 12:25, 13:05, 13:30, 14:08, 14:40, 15:40, 16:35, 17:07, 18:15, 19:40; Droužkovice – Okály 13:08, 13:35, 14:10, 14:32, 15:10, 16:38, 17:05, 17:32, 18:37; Okály – u pekárny 15:05; Pražská – Okály 16:10. Ten to Droužkovice and nine back: every 40 (12). The 15:05 to u pekárny and the 16:10 from Pražská are slots. The morning buses to Březno have no slot; 565 stops there.

**309.** Real: Vodní – Černovice 12:00, 12:54; Černovice – Vodní 12:33, 19:13; Černovice – Masokombinát 13:14, 14:11, 15:13, 16:08, 17:13; Masokombinát – Černovice 13:44, 14:49, 15:34, 16:39, 18:14; Masokombinát – Nové Spořice 14:19, 16:14, 17:09, 17:41; Nové Spořice – Vodní 14:40, 18:10; Vodní – Nové Spořice 15:16, 19:09; Nové Spořice – Masokombinát 15:45, 16:35, 17:35. See decision 6. Černovice every 60 (8 for 7). From Masokombinát 12 for 9, to it 12 for 8, Vodní 4 for 4 each way. Not kept: the direct bus between Černovice and Vodní (two each way).

**310.** Real: none in the afternoon. One morning trip, left out.

**312.** Real: Okály – Důl Jana Žižky 13:30; Důl Jana Žižky – Okály 14:12. Two trips: exact, every 480. The repeats fall on the real 5:30 and near the 21:20, 6:10 and 22:15.

**313.** Real: Jirkov, Kaufland – Jirkov AN 12:19, 13:19, 14:19, 15:19, 16:19, 17:19, 18:19, 19:19; Jirkov AN – Jirkov, Kaufland 12:47, 13:40, 14:47, 15:40, 16:47, 17:47, 18:47, 19:47. With Březenec the round takes 27 + 25 minutes and still fits the real minutes of both ends (:47, :19) with 1 bus. Back in Jirkov it runs 10 minutes ahead of 316 (really 17): the wait there is 21 minutes instead of 18; a line on its real minutes stays.

**314.** Real: poliklinika – poliklinika 14:30, 15:25, 16:25, 17:05. See decision 7. At Mostecká it is 7 minutes behind 303; on the minutes of the real 15:25 and 16:25 it would leave together with it.

**316.** Real: Jirkov AN – bus station 12:00, 13:00, 14:00, 15:00, 16:00, 17:00, 18:00, 19:00; bus station – Jirkov AN 12:30, 13:30, 14:30, 15:30, 16:30, 17:30, 18:30, 19:30. Exact.

**317.** Real: bus station – Průmyslová zóna II 12:50; Průmyslová zóna II – bus station 13:22; bus station – Přečaply 14:00; Přečaply – bus station 14:20; bus station – Údlice, náměstí 14:41, 16:00, 17:30; Údlice, náměstí – bus station 15:00, 17:00, 18:00. Every 90 gives five or six for five. The 16:00, 17:30, 15:00 and 18:00 are exact.

## 4. Shared roads

`authoring/measure.py`: 2,898 ordered pairs of stops have a direct town bus 12:00–20:00. The mean wait over all of them (weighted by the square root of the real departures) is 28.0 minutes really and 21.4 as typed. 2,384 pairs are shorter; nine are 3 to 4 minutes longer, all of them 306 between Severka and Autoškola, where a fifth real trip is the end of the 11:50.
22 pairs lose their direct bus: Spořice and the bus station to Železárny and u hřbitova (307 calls there at the start of its round; stay on at Vodní), and Černovice to Vodní and Křivá and back (change at Palackého: 4 to 19 minutes on the way out, 5 to 9 on the way back).
With the real trips of the regional lines of Lounsko · Chomutovsko on both sides (343 shared pairs) no pair is worse by more than 2 minutes. 317 leaves Údlice at :00 and :30, 2 minutes ahead of the real 732 (:02) and 569 (:32), as the real 317 does at 15:00, 17:00 and 18:00.
| Stop, direction | minutes past the hour |
|---|---|
| Kamenná to the centre | 340 :32 :02, 351 :09, 341 :17 :47, 353 :24, 350 :39, 352 :54; 301 :21 :51, 302 :59 |
| Kamenná to Jirkov / Písečná | 340 :03 :33, 351 :11, 341 :18 :48, 353 :28, 350 :40, 352 :55; 301 :44 :14, 302 :37 |
| Březenecká I to Kostnická | 302 :04, 301 :26 :56 |
| Severka to Palackého | 303 :25 :55; 308 every 40 (12:29, 13:09 …) |
| Mostecká to Zadní Vinohrady | 303 :34 :04, 314 13:11, 14:41, 16:11 … |
| u pekárny to Kadaňská | 309 Černovice :48, 309 Nové Spořice :18 |

## 5. Checks

- `run.py --audits`: Step 4 has 8 rows ok, 29 EMPTY and 2 MORE: an interval that is a little denser than the real buses always has slots without one; no row has fewer slots than real buses. `branch_check` and `path_check` each flag one slot, 309 Černovice 19:11: the real 19:13 ends at Vodní (named under To check). `passing_check` lists the trips more than 3 minutes from a slot of the bent lines 301, 303, 304, 307, 308, 309 and 317; all are counted in the table above.
- `simplify_check` against the design before the review: only 314 changed; 0 lines over the limit, 2 SWITCH (350 + 351 and 352 + 353, decision 2), 0 stops lost; LOST names 314's 15:25 and 16:25, now 35 and 25 minutes from a slot (decision 7).
- `thin_both`: none. `village_check`: 0 of 7. `far_check`: none. `share_check`: 0 rows. `registers/PLK/settle_check.py --min 2`: 0 rows for this page alone; with Lounsko · Chomutovsko eight rows have a trip of this page, all Údlice – Chomutov, where 317 types five and six buses for four real ones and the buses missing are regional ones (389 among them, which that page does not type). `oneway_check`: four stretches with one bus less than really (17 / 16, 17 / 16, 17 / 16, 5 / 4): 301's extra buses, and trips of 352 and 306 that pass just inside the edge of the window.
- `spacing_check`: 2 pairs, `spacing6.py`: 11 pairs, all left out by the tool because the wait is no longer than really. With a trolleybus every 5 to 10 minutes a bus cannot keep 6 minutes from all of them.
- `fast_check`: no fast bus. `double_check`: 301 and 316 pass Moravská 2 minutes apart for Jirkov, on different roads.
- By hand: all 115 afternoon stops and every stop served 12:00–20:00 are on a line.

## 6. Left out

- 310: one bus on schoolday mornings. 311: 24 and 31 December only (its licence 525311 is not in the plan).
- 308's two morning buses to Březno and 309's 8:26 to Globus, 312's morning buses at 6:30 and 7:30.
- 301's two buses from Kadaňská kaplička.

## 7. Not settled

- Whether the real trolleybuses change between 350 and 351 and between 352 and 353 at Písečná is read from the turn times only; the operator publishes no vehicle positions.
- Whether a bus can drive from Průmyslová zóna II straight to Důl Jana Žižky (only the other way is in the timetable).
- The spacing with the draft lines of Lounsko · Chomutovsko: `spacing6.py` over both pages names no pair with a line of this page. Run it again when that page is final.

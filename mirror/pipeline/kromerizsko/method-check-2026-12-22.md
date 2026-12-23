# Method check, Kroměřížsko, 22 Dec 2026

Timetable: CIS JŘ bus export of 11 Dec 2026, service day Tue 15 Dec 2026; every licence of the plan (48) is read, and the trip counts equal `scope.json`. The coach 910144 + two trips of 721380 (added after the review) runs on Fridays only and is read on Fri 18 Dec 2026. The draft of 12 Dec
(`method-check-2026-12-12.md`, snapshot `_snapshots/zlk-2026-12-22/kromerizsko`) was redone by the rules of 18–22 Dec 2026 (`registers/ZLK/briefs/BRIEF.md`). No bus line of this page has a time in the save of
22 Dec, so every line was free. The lines are set in `authoring/set_lines.py`. On 23 Dec four lines were mended after the check of every settlement and hub (150, 251, 270, 931: section 3; the rows that stay: section 5).

## 1. Totals

| | 12 Dec | 23 Dec |
|---|---|---|
| Simutrans lines | 52 | 60 |
| timed rows | 122 | 117 |
| typed departures (Offset + Also at) | 199 | 148 |
| every-480 lines | 33 | 20 |
| most rows on an every-480 line | 13 legs (933 + 272) | 4 (161 Velké Těšany) |
| buses | 77 | 75 (one of them the Friday coach) |

At 14:25, the busiest minute of the afternoon, 67 real trips of these lines run at once (3 minutes of turn counted): the page has about the real number of buses.

## 2. How the choices were made

- **Form:** an interval where a line's road has 4 or more real trips each way in 12:00–20:00, short trips counted; else the real departures every 480. The interval is the plainest one with at least the real number that is nearest to it.
  Kept at 60 although 80 or 90 would be nearer in number: 242 and 942 (the real buses keep the minute of the hour) and MHD 7 (the same bus; at 80 it stood idle half the time and half the afternoon buses were missing).
- **Minutes:** first the pairs of offsets that need the fewest buses (real running times, a turn of 2 minutes or more), of these the one with the most real departures on the minute, then within 3 minutes, then the smallest mean distance.
- **Turns of 1 minute** (as the timetable turns the bus; no other way without a second bus): 161 Velké Těšany at Nová Dědina 13:19/13:20, 283 Blišice 12:34/12:35, MHD 3 at Vážany 13:34/13:35. All other turns are 2 minutes or more.
- **Stops:** the list of a row is a real trip's. Rows whose list joins two or more real trips, because the buses of that road split between them: 250 (Pravčice, autobusová stanice both ways, as 3 of 6 real buses to Kroměříž and 1 of 10 back),
  942 to Němčice (Holešov, 3.ZŠ of the 13:35), 942 Přerov back (Karlovice and křižovatka of the 12:00 in the road of the 18:25), 125 to Bystřice (Křižná ul.rozcestí, 3 of 6), 253 (Hulín, TOS of its trips at 5:35, 5:55 and 6:25), 254 (Žopy – station and station – Bořenovice, each a real trip),
  265 back (both roads by Záhlinice, see there), 270 (na Příhoně and škola at Chvalnov, both ways), 270 Soběsuky out (Olšina, where these buses really stop only towards Kroměříž), 150 (the way between the bus station and Havlíčkova točna of its five trips there), 272 Morkovice (the loop by Vlčí Doly and Dřínov, both ways), 933 back (Slížany of the 6:30), 941 Lipová (bus station – school of the 12:46), 946 to Kelč (Provodovice of the 15:00 and 16:00).
  Every neighbouring pair of stops on every row is run by a real bus, but for Chvalnov, na Příhoně – škola and Soběsuky, Olšina – Skržice, which are only run the other way (13:50, 12:42 and 17:28 from Koryčany). The running times are at least the sum of the shortest real stop-to-stop times.
- **Spacing by hand, at the real passing minutes** (rings and joined lines are not read by `spacing_check.py`): MHD 6 Vážany first left at :55 and met line 4 at Vážany, točna every hour within a minute (mean wait there 26 minutes, really 17) and line 6 between Slovan and the station every second hour. At :10 the wait at Vážany is 17 and
  on no stretch of the two lines more than 2 minutes longer than really. MHD 7 at :50 left Milíčovo náměstí for the hospital with 250 every hour (mean wait 19, really 16); at :40 / :05 it is 10 minutes before 250 there and the wait is 16. The one place where the two still meet is the last stop Nemocnice – Havlíčkova točna (:55 / :56; since 23 Dec 150 runs there every 30 minutes too, wait 11, really 22); over all pairs of stops of line 7 no other minutes tried (thirteen pairs) make the waits less longer than really. 280 + 931: 20 minutes from 280 on the way out; on the way back within 3 minutes of 981 between Hradisko and Kroměříž at 13:38 and 17:38 only, mean wait 26 against 31 really: left. 254: no other line on its road. 144 + 380: Fridays only.
- **Run-ons:** of the Tuesday trips one link leaves in the afternoon, 125 → 620 at Valašské Meziříčí (15:29 / 15:33). Dropped and named on the card of 125: `through-links.tsv`. In the morning the same bus chain runs 620 5:30 Rožnov – 125 5:55 – 250 6:50 – 152 7:10 Holešov – Zlín.
  The licences 780931, 780933, 920940, 920941, 920942 and 920950 of the Olomoucký pages have no run-on into this page's licences (their Caskody and Navaznosti read too).
  The coach 910144 runs on as 721380 at Hulín and back (12:39 / 12:40, 15:43 / 15:44): typed, 144 + 380.
- **Switching joins of the draft, judged again:** 161 + 265 (6 legs) and 933 + 272 (13 legs) go: over the row limit. 250 + 265 goes: 265 alone needs the same 1 bus, and the 250 trips beside it are slots of 250 and 150. 263 + 264 goes: with its own morning trip (Karolín 6:50) 263 makes
  the round by Trávnické zahrádky without changing its number, 1 bus either way, and 264 has its interval. 280 + 931 stays, now every 120 with two rows: 280 only goes out to Bojanovice and 931 only comes back, so apart each would need an empty way back (2 buses instead of 1).

## 3. Line by line

"*" after a minute: no real trip leaves then (named on the card).

### 380 (licence 721380)

Real trips leaving 12:00–20:00: 2.
  Hulín, náměstí – Brno, ÚAN Zvonařka 12:40; Brno, ÚAN Zvonařka – Hulín, náměstí 14:44.

Buses: 0 (none) → 0 (none).

Decided by hand: only the two Friday trips of the card 144 + 380 are read here (`scope.json`, `only`).

### 155 (licence 771155)

Real trips leaving 12:00–20:00: 12.
  Holešov – Otrokovice, pneumatikárna 13:10; Holešov – Otrokovice, Baťov 13:55; Holešov – Ludslavice 14:05; Ludslavice – Holešov 14:18; Otrokovice, pneumatikárna – Holešov 14:22; Otrokovice, Baťov – Holešov 14:25; Holešov – Lechotice 14:35, 16:20, 19:05; Lechotice – Holešov 15:25, 16:51, 19:35.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 155 Lechotice | 120 | Holešov → Lechotice | 12:19 … | 30 | 1 |
|  |  | Lechotice → Holešov | 12:51 … | 29 |  |
| 155 Otrokovice | 480 | Holešov → Otrokovice, pneumatikárna | 13:10 | 39 | 1 |
|  |  | Otrokovice, pneumatikárna → Holešov | 14:22 | 39 |  |
| 155 Tečovice | 480 | Holešov → Otrokovice, Baťov | 13:55 | 25 | 1 |
|  |  | Otrokovice, Baťov → Holešov | 14:25 | 48 |  |

Counted 12:00–20:00, there / back, this line only: Holešov – Ludslavice 6 / 4 real, 6 / 5 typed; Holešov – Lechotice 3 / 3 real, 4 / 4 typed; Holešov – Otrokovice, Baťov 2 / 2 real, 2 / 2 typed.
Buses: 2 (155 every 480, 155 Otrokovice every 480) → 3 (155 Lechotice every 120, 155 Otrokovice every 480, 155 Tečovice every 480).

Decided by hand: Holešov – Ludslavice – Lechotice: 4 / 4 with the short 14:05 / 14:18 → every 120, on the 16:20 / 16:51 round. The two Otrokovice trips are two real buses at the same time and go to different ends, so two lines of two rows; the draft had joined the 13:10 out with the 14:25 back and left the other two off.

### 161 (licence 771161)

Real trips leaving 12:00–20:00: 9.
  Nová Dědina, točna – Kvasice, náměstí 12:35, 15:25; Kvasice, náměstí – Nová Dědina, točna 13:10; Nová Dědina, točna – Otrokovice 13:20; Otrokovice, Baťov – Nová Dědina, točna 13:45, 15:02; Nová Dědina, točna – Otrokovice, Baťov 14:15; Otrokovice – Bařice-Vel.Těšany, Vel.Těšany, točna 14:25; Bařice-Vel.Těšany, Vel.Těšany, točna – Kvasice, náměstí 15:20.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 161 | 480 | Nová Dědina, točna → Otrokovice, Baťov | 12:35 14:15 15:25 | 27 | 1 |
|  |  | Otrokovice, Baťov → Nová Dědina, točna | 13:45 15:02 11:54 | 20 |  |
| 161 Velké Těšany | 480 | Kvasice, náměstí → Nová Dědina, točna | 13:10 | 9 | 1 |
|  |  | Nová Dědina, točna → Otrokovice | 13:20 | 35 |  |
|  |  | Otrokovice → Bařice-Vel.Těšany, Vel.Těšany, točna | 14:25 | 44 |  |
|  |  | Bařice-Vel.Těšany, Vel.Těšany, točna → Kvasice, náměstí | 15:20 | 12 |  |

Counted 12:00–20:00, there / back, this line only: Kvasice, náměstí – Nová Dědina, točna 4 / 4 real, 4 / 4 typed; Kvasice, náměstí – Otrokovice, Baťov 2 / 3 real, 4 / 4 typed.
Buses: 2 (161 + 265 every 480, 161 Bělov every 480) → 2 (161 every 480, 161 Velké Těšany every 480).

Decided by hand: school and works trips, exact. 161: Nová Dědina – Otrokovice, Baťov, 3 real departures each way (Baťov 11:54 is the slot of 19:54), 1 bus. 161 Velké Těšany: one real bus round of four trips; four rows, because no two of them join up without the others. Of the nine real trips every one is typed at its minute.

### 240 (licence 771240)

Real trips leaving 12:00–20:00: 21.
  Hlinsko pod Hostýnem – Rusava, Hořansko 12:27, 15:57, 17:27, 18:27; Bystřice – Rusava, Ráztoka, u mostu 12:50, 13:47, 14:50, 15:20; Rusava, Hořansko – Bystřice 12:57; Rusava, Ráztoka, u mostu – Bystřice 13:20, 14:30; Bystřice – Hlinsko pod Hostýnem 14:25; Hlinsko pod Hostýnem – Bystřice 14:42; Rusava, Ráztoka, u mostu – Hlinsko pod Hostýnem 15:20, 15:50, 16:50, 19:40; Hlinsko pod Hostýnem – Rusava, Ráztoka, u mostu 16:27, 19:22; Rusava, Hořansko – Hlinsko pod Hostýnem 17:42, 18:42.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 240 | 80 | Bystřice → Rusava, Ráztoka, u mostu | 12:40 … | 28 | 1 |
|  |  | Rusava, Ráztoka, u mostu → Bystřice | 13:10 … | 26 |  |
| 240 Hořansko | 120 | Hlinsko pod Hostýnem → Rusava, Hořansko | 12:27 … | 14 | 1 |
|  |  | Rusava, Hořansko → Hlinsko pod Hostýnem | 12:57 … | 13 |  |

Counted 12:00–20:00, there / back, this line only: Hlinsko pod Hostýnem – Rusava, Hořansko 10 / 7 real, 10 / 10 typed; Chomýž – Rusava, Ráztoka, u mostu 6 / 6 real, 6 / 6 typed.
Buses: 1 (240 every 120) → 2 (240 every 80, 240 Hořansko every 120).

Decided by hand: two pairs of ends: Ráztoka 6 / 6 → every 80, Hořansko 4 / 3 (with the Ráztoka buses 10 / 9) → every 120. The draft typed half the real trips. Every 40 to Ráztoka would be one line with the same 2 buses, but twice the real buses there. The offsets keep the two lines 20 minutes apart at Hlinsko and Hořansko. Ráztoka runs from Bystřice (4 of 6 really do), 1 bus either way. The 13:47 by Slavkov and the 14:25 Bystřice – Slavkov – Chomýž – Bystřice: their villages are on 251.

### 242 (licence 771242)

Real trips leaving 12:00–20:00: 10.
  Bystřice pod Hostýnem – Hostýn 12:02, 13:02, 14:02, 15:02, 16:02; Hostýn – Bystřice pod Hostýnem 12:35, 13:35, 14:35, 15:35, 16:35.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 242 | 60 | Bystřice pod Hostýnem → Hostýn | :02 | 23 | 1 |
|  |  | Hostýn → Bystřice pod Hostýnem | :35 | 16 |  |

Counted 12:00–20:00, there / back, this line only: Bystřice – Hostýn 5 / 5 real, 8 / 8 typed.
Buses: 1 (242 every 60) → 1 (242 every 60).

Decided by hand: every real trip is exact; 1 bus.

### 250 (licences 771250, 773250, 777250)

Real trips leaving 12:00–20:00: 32.
  Holešov – Bystřice 12:05, 12:35, 17:05, 18:05, 19:05; Bystřice – Holešov 12:05, 15:05, 16:05, 16:35, 17:05, 17:35, 18:05, 18:35, 19:35; Bystřice – Kroměříž 12:35, 13:35, 14:35, 15:35; Kroměříž – Bystřice 12:35, 13:05, 14:05, 15:05, 16:05, 17:05; Bystřice – Kroměříž, Havlíčkova točna 13:05, 14:05; Holešov – Hulín, náměstí 13:30; Kroměříž – Bystřice pod Hostýnem 13:45; Hulín, náměstí – Holešov 14:10; Kroměříž, Havlíčkova točna – Bystřice 14:15, 15:22; Holešov – Bystřice pod Hostýnem 18:35.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 250 | 60 | Bystřice → Kroměříž, Havlíčkova točna | :05 | 51 | 2 |
|  |  | Kroměříž, Havlíčkova točna → Bystřice | :58 | 60 |  |
| 250 Holešov | 60 | Bystřice → Holešov | :35 | 17 | 1 |
|  |  | Holešov → Bystřice | :05 | 17 |  |

Counted 12:00–20:00, there / back, this line only: Bystřice – Holešov 15 / 15 real, 16 / 16 typed; Holešov – Hulín, náměstí 7 / 10 real, 8 / 8 typed.
Buses: 5 (250 every 60, 250 Holešov every 60) → 3 (250 every 60, 250 Holešov every 60).

Decided by hand: the draft ran the Kroměříž line at Bystřice :35 / Kroměříž :05 with 5 buses. With Bystřice :05 to Kroměříž the same service needs 3: 250 turns in 2 minutes at Havlíčkova točna and in 7 at Bystřice, 250 Holešov makes :35 / :05 with one bus. The real buses at Kroměříž are split between :05 (5) and :35 (3). All go on to Havlíčkova točna, because 4 real ones do (and 5 of 150) and it costs no bus. The shift trips by Hulín, TOS are not typed exactly: both real buses are on the road at the same time, so two lone trips would need 2 buses; 253 calls at TOS instead. HO – Kroměříž: 250 + 150 24 / 24 typed, 21 / 25 real (one of 25 fewer to Holešov).

### 251 (licences 771251, 773251)

Real trips leaving 12:00–20:00: 19.
  Bystřice – Holešov 12:10, 12:45, 13:20, 13:55, 14:45, 15:15, 16:15, 17:15, 18:15; Holešov – Bystřice 12:25, 12:55, 14:25, 14:55, 15:30, 16:25, 17:25, 18:25, 19:25; Holešov, 3.ZŠ – Bystřice 13:45.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 251 | 40 | Holešov → Bystřice | 12:28 … | 36 | 2 |
|  |  | Bystřice → Holešov | 12:29 … | 37 |  |

Counted 12:00–20:00, there / back, this line only: Holešov – Prusinovice 10 / 9 real, 12 / 12 typed.
Buses: 2 (251 every 60) → 2 (251 every 40).

Decided by hand: 10 / 9 real, so every 60 (8) is too thin and every 40 is the nearest. Holešov :25 and Bystřice :35 (mod 40) hit the most real minutes and need 3 buses; bent by a few minutes at each end 2 are enough. 23 Dec: the way back goes by Pacetluky too, as the real 12:10 and 17:15: the village had no bus towards Holešov. It is the whole real 12:10, 37 minutes instead of 34 (the real nine take 34 to 47, some stand 8 to 10 minutes at Hlinsko); Bystřice leaves 3 minutes earlier, turns 5 and 2 minutes, 2 buses as before.

### 253 (licence 771253)

Real trips leaving 12:00–20:00: 3.
  Kroměříž, Milíčovo náměstí – Kostelec u Holešova, Karlovice, rest. 14:45; Kostelec u Holešova, Karlovice, rest. – Kroměříž 15:24; Kroměříž – Roštění 16:10.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 253 | 480 | Kroměříž → Kostelec u Holešova, Karlovice, rest. | 14:50 16:10 | 31 | 1 |
|  |  | Kostelec u Holešova, Karlovice, rest. → Kroměříž | 15:24 18:49* | 33 |  |

Counted 12:00–20:00, there / back, this line only: Hulín, náměstí – Kostelec u Holešova, náměstí 2 / 1 real, 2 / 2 typed.
Buses: 0 (none) → 1 (253 every 480).

Decided by hand: typed now, as its own road Pravčice – Němčice has no other bus: the three afternoon trips and the 10:55 from Kostelec, 1 bus. The 7 minutes the 14:45 stands at Kostelec are left out of the running time; so the 1-minute turn at Karlovice becomes 3 minutes although it goes by TOS.

### 254 (licence 771254)

Real trips leaving 12:00–20:00: 17.
  Holešov – Holešov, Žopy, točna 13:05, 13:50, 15:30, 16:29, 17:30; Holešov, Žopy, točna – Holešov 13:16, 15:41, 16:41, 19:54; Holešov, Žopy, točna – Bořenovice, točna 14:01, 17:45; Bořenovice, točna – Holešov 14:25, 15:18, 17:41; Holešov – Bořenovice, točna 14:58, 17:30; Bořenovice, točna – Holešov, Žopy, točna 18:55.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 254 | 80 | Holešov, Žopy, točna → Bořenovice, točna | 12:41 … | 27 | 1 |
|  |  | Bořenovice, točna → Holešov, Žopy, točna | 12:18 … | 19 |  |

Counted 12:00–20:00, there / back, this line only: Holešov – Holešov, Žopy, točna 6 / 6 real, 6 / 6 typed; Holešov, náměstí – Bořenovice, točna 4 / 4 real, 6 / 6 typed.
Buses: 2 (254 Žopy every 60, 254 Bořenovice every 480) → 1 (254 every 80).

Decided by hand: three of the 17 trips run from end to end, so one line Žopy – Bořenovice every 80 (Žopy 6 / 6, Bořenovice 4 / 4 real), 1 bus instead of 2. Out by the town loop as the 14:58 does. From Bořenovice it leaves at 12:18 (14:58), not at 14:31 as the review proposed: with the same bus six of the 17 trips are then within 3 minutes of a slot instead of two (Bořenovice 17:41, 18:55, Holešov – Žopy 13:50, 16:29).

### 263 (licence 771263)

Real trips leaving 12:00–20:00: 14.
  Lubná – Kroměříž 12:35, 13:36, 14:25, 15:47, 18:11; Kroměříž – Lubná 13:00, 13:50, 15:10, 16:10, 17:37, 19:45; Kroměříž – Karolín, točna 13:42; Kvasice, náměstí – Karolín, točna 17:05, 19:04.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 263 | 80 | Kroměříž → Lubná | 12:30 … | 31 | 1 |
|  |  | Lubná → Kroměříž | 13:05 … | 27 |  |
| 263 Trávnické zahrádky | 480 | Kroměříž → Karolín, točna | 13:42 | 41 | 1 |
|  |  | Karolín, točna → Kroměříž | 6:50 | 44 |  |
| 263 Nová Dědina | 480 | Kvasice, náměstí → Karolín, točna | 17:05 19:04 | 22 | 1 |
|  |  | Karolín, točna → Kvasice, náměstí | empty | 10 |  |

Counted 12:00–20:00, there / back, this line only: Kroměříž – Lubná 6 / 5 real, 6 / 6 typed.
Buses: 2 (263 every 480) → 3 (263 every 80, 263 Trávnické zahrádky every 480, 263 Nová Dědina every 480).

Decided by hand: Lubná 6 / 5 → every 80, 1 bus (draft: 4 / 4 exact, 2 buses). Trávnické zahrádky: its only bus, out 13:42, back in the morning 6:50. Nová Dědina: Kvasice 17:05 and 19:04 on to Karolín, the only afternoon buses at Vrbka, Tabarky; empty back, as no 263 leaves Karolín then.

### 264 (licence 771264)

Real trips leaving 12:00–20:00: 10.
  Karolín, točna – Kvasice, náměstí 12:37, 16:35; Kvasice, náměstí – Karolín, točna 13:10; Karolín, točna – Kroměříž 13:19, 14:24, 15:22, 19:20; Kroměříž – Karolín, točna 14:55, 16:10; Kroměříž – Kvasice, náměstí 18:40.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 264 | 80 | Kroměříž → Karolín, točna | 12:10 … | 24 | 1 |
|  |  | Karolín, točna → Kroměříž | 12:40 … | 28 |  |

Counted 12:00–20:00, there / back, this line only: Karolín, točna – Kvasice, náměstí 6 / 4 real, 6 / 6 typed; Kroměříž – Kvasice, náměstí 3 / 4 real, 6 / 6 typed.
Buses: 1 (263 + 264 every 480) → 1 (264 every 80).

Decided by hand: at Karolín 6 trips each way pass with the 263 ones → every 80, 1 bus. The offsets fit the cluster of four real buses from Karolín (12:37, 15:22, 16:35, 19:20).

### 265 (licence 771265)

Real trips leaving 12:00–20:00: 4.
  Hulín, náměstí – Hulín, Záhlinice, rest. 13:50; Hulín, Záhlinice, rest. – Hulín, náměstí 14:00; Kvasice, náměstí – Hulín, náměstí 15:45; Hulín, náměstí – Kvasice, náměstí 16:10.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 265 | 480 | Hulín, náměstí → Kvasice, náměstí | 13:50 16:10 | 18 | 1 |
|  |  | Kvasice, náměstí → Hulín, náměstí | 4:55 15:45 | 23 |  |

Counted 12:00–20:00, there / back, this line only: Hulín, náměstí – Hulín, cukrovar 2 / 2 real, 2 / 2 typed.
Buses: 1 (250 + 265 every 480) → 1 (265 every 480).

Decided by hand: two round trips of one bus instead of two joins. The 13:50 runs on to Kvasice, because back from Záhlinice at 14:00 it would need a line of its own. Back towards Hulín the real buses have two roads: Záhlinice, u přejezdu – Chrášťany – cukrovar (15:45, the only afternoon bus of these two stops in that direction, 15:54 and 15:55) and Záhlinice, rest. – u štěrkoviště – cukrovar (14:00 and 4:55). The row takes both: u přejezdu – Chrášťany (15:45) – rest. (as the 13:50 and 16:10 run) – u štěrkoviště – cukrovar (14:00), 23 minutes from the shortest real stop-to-stop times, turn of 2 minutes at Hulín 16:08. With the road of the 4:55 alone, as the review proposed, Chrášťany and u přejezdu would lose their only afternoon bus to Hulín.

### 270 (licence 771270)

Real trips leaving 12:00–20:00: 14.
  Koryčany, náměstí – Kroměříž 12:42, 14:25, 15:08, 16:30, 17:28; Kroměříž – Koryčany, náměstí 12:45, 13:00, 14:08, 15:05, 15:45, 16:50, 17:50, 19:40; Koryčany, náměstí – Zdounky, náměstí 13:50.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 270 | 120 | Kroměříž → Koryčany, náměstí | 12:45 … | 54 | 1 |
|  |  | Koryčany, náměstí → Kroměříž | 13:42 … | 51 |  |
| 270 Soběsuky | 120 | Kroměříž → Koryčany, náměstí | 13:45 … | 57 | 1 |
|  |  | Koryčany, náměstí → Kroměříž | 12:45 … | 55 |  |

Counted 12:00–20:00, there / back, this line only: Kroměříž – Zdounky, náměstí 8 / 6 real, 8 / 8 typed; Střílky, náměstí – Koryčany, náměstí 8 / 6 real, 8 / 8 typed.
Buses: 3 (270 every 480) → 2 (270 every 120, 270 Soběsuky every 120).

Decided by hand: 8 / 6 → every 60. With both ends at their most frequent minutes (Kroměříž :50, Koryčany :28) it needs 3 buses, with :45 / :42, both real minutes, 2. All straight by Olšina, both ways by Chvalnov, škola (back as the 13:50; the bus arrives at :33 and leaves at :45). 23 Dec: two lines every 120 an hour apart instead of one every 60, 1 bus each as before: 270 on the straight road at its old minutes, 270 Soběsuky both ways by Skržice, Milovice and Cvrčovice (3 out, 2 back really; whole real trips 13:00 and 12:42) at Kroměříž :45, Koryčany :45, 57 and 55 minutes, turns 3 and 5. Before, these places had no bus to Střílky and Koryčany. Chvalnov, škola 4 / 4 (really 3 / 1). 272 stays every 80.

### 271 (licence 771271)

Real trips leaving 12:00–20:00: 9.
  Kostelany – Kroměříž 12:40, 14:20, 16:30, 17:35; Kroměříž – Kostelany 13:45, 15:00, 16:00, 17:05, 19:10.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 271 | 90 | Kroměříž → Kostelany | 12:00 … | 30 | 1 |
|  |  | Kostelany → Kroměříž | 12:50 … | 25 |  |

Counted 12:00–20:00, there / back, this line only: Kroměříž – Kostelany 5 / 4 real, 6 / 5 typed.
Buses: 1 (271 every 480) → 1 (271 every 90).

Decided by hand: 5 / 4 → every 90, 1 bus.

### 272 (licence 771272)

Real trips leaving 12:00–20:00: 22.
  Morkovice, náměstí – Zdounky, náměstí 13:12; Kroměříž – Zdounky, Divoky 13:30, 14:55, 16:20; Zdounky, náměstí – Zborovice, závod 13:40; Kroměříž – Zdounky, náměstí 13:55; Zdounky, Divoky – Zdounky, náměstí 14:07, 16:56; Zborovice, závod – Kroměříž 14:07, 17:20; Zdounky, náměstí – Morkovice, náměstí 14:25; Zdounky, náměstí – Kroměříž 14:30; Dřínov – Dřínov, dvůr Srnov točna 14:32; Dřínov, dvůr Srnov točna – Dřínov 14:43; Dřínov – Zdounky, náměstí 15:30; Zdounky, Divoky – Kroměříž 15:39; Kroměříž – Zborovice, Medlov 15:45; Zdounky, náměstí – Dřínov, dvůr Srnov točna 16:00; Dřínov – Počenice-Tetětice, Počenice 16:08; Zborovice, Medlov – Zdounky 16:25; Dřínov, dvůr Srnov točna – Zborovice, závod 17:05; Zborovice, závod – Dřínov 17:15.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 272 | 80 | Kroměříž → Zdounky, Divoky | 12:15 … | 36 | 1 |
|  |  | Zdounky, Divoky → Kroměříž | 12:59 … | 32 |  |
| 272 Morkovice | 90 | Zdounky, náměstí → Morkovice, náměstí | 13:00 … | 38 | 1 |
|  |  | Morkovice, náměstí → Zdounky, náměstí | 12:10 … | 42 |  |

Counted 12:00–20:00, there / back, this line only: Kroměříž – Zdounky, náměstí 5 / 4 real, 6 / 6 typed; Zdounky, náměstí – Zborovice, závod 4 / 4 real, 5 / 6 typed; Zdounky, Divoky – Zdounky, náměstí 3 / 3 real, 6 / 6 typed.
Buses: 2 (272 every 480, 272 Morkovice every 480) → 2 (272 every 80, 272 Morkovice every 90).

Decided by hand: the local bus of the area, 22 trips between 14 pairs of ends. Kroměříž – Zdounky 5 / 4 and Soběsuky 6 / 4 with 270 → every 80 to Divoky on the real 14:55 / 15:39 round. Zdounky – Zborovice – Morkovice every 90, both ways by Vlčí Doly and Dřínov, 1 bus; that is 16 minutes longer to Morkovice than the real bus, named on the card.

### 273 (licence 771273)

Real trips leaving 12:00–20:00: 22.
  Kunkovice – Kroměříž 12:05, 17:05, 19:45; Kroměříž – Zdounky, náměstí 12:50; Kroměříž – Rataje, točna 13:50, 14:30, 17:40; Rataje, točna – Kroměříž 14:13, 15:10, 18:00; Zdounky, náměstí – Kroměříž 14:27; Zdounky, náměstí – Nítkovice 14:35; Kroměříž – Troubky-Zdislavice, Zdislavice 14:52; Kroměříž – Nítkovice 15:05, 19:45; Nítkovice – Troubky-Zdislavice, Zdislavice 15:06; Troubky-Zdislavice, Zdislavice – Kroměříž 15:37; Kroměříž – Kunkovice 15:55, 18:30; Nítkovice – Litenčice 16:03; Litenčice – Litenčice 16:18; Kroměříž – Zborovice, závod 16:45.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 273 | 80 | Kroměříž → Kunkovice | 13:10 … | 64 | 2 |
|  |  | Kunkovice → Kroměříž | 13:05 … | 75 |  |
| 273 Zborovice | 120 | Kroměříž → Zborovice, závod | 12:45 … | 26 | 1 |
|  |  | Zborovice, závod → Kroměříž | 13:20 … | 37 |  |

Counted 12:00–20:00, there / back, this line only: Kroměříž – Rataje, točna 10 / 7 real, 10 / 10 typed; Rataje, točna – Zdounky, Nětčice 6 / 4 real, 10 / 10 typed; Troubky-Zdislavice, Zdislavice – Litenčice 4 / 4 real, 6 / 6 typed.
Buses: 2 (273 Rataje every 480, 273 every 480) → 3 (273 every 80, 273 Zborovice every 120).

Decided by hand: Kroměříž – Rataje 10 / 7, beyond Rataje 7 / 4, Zborovice 4 direct buses from Kroměříž and 2 back. 273 every 80 to Kunkovice (2 buses) and 273 Zborovice every 120 (1 bus): 10 / 10 to Rataje and beyond, 6 / 6 at Litenčice, 4 / 4 at Zborovice. Before the review: every 60 and an every-480 line to Rataje, 4 buses, and no bus Kroměříž – Zborovice. The way back from Kunkovice follows the 12:05 (by Nítkovice and Strabenice), so Strabenice needs no line of its own.

### 280 (licence 771280)

Real trips leaving 12:00–20:00: 33.
  Morkovice, náměstí – Kroměříž 12:00, 12:43, 14:07, 14:28, 15:26, 17:20; Pačlavice, Lhota – Morkovice, náměstí 12:05, 12:50; Kroměříž – Morkovice, náměstí 12:20, 12:55, 13:40, 14:10, 14:40, 16:40; Morkovice, náměstí – Pačlavice, Lhota 12:35, 13:32, 14:50; Kroměříž – Zlobice, Bojanovice 13:10, 14:00; Pačlavice, Lhota – Morkovice 13:55; Morkovice – Pačlavice 14:15; Kroměříž – Dřínov 14:50; Kroměříž – Pačlavice, Lhota 15:05, 15:40, 16:00, 17:15, 18:20, 19:45; Pačlavice – Morkovice, náměstí 15:12; Pačlavice, Lhota – Kroměříž 16:00, 16:43, 18:05, 19:10.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 280 | 40 | Kroměříž → Pačlavice, Lhota | 12:20 … | 50 | 3 |
|  |  | Pačlavice, Lhota → Kroměříž | 12:05 … | 46 |  |
| 280 Dřínov | 480 | Kroměříž → Dřínov | 14:50 | 40 | 1 |
|  |  | Dřínov → Kroměříž | 5:50 | 28 |  |
| 280 + 931 | 120 | Kroměříž → Zlobice, Bojanovice | 12:00 … | 20 | 1 |
|  |  | Zlobice, Bojanovice → Kroměříž | 13:32 … | 21 |  |

Counted 12:00–20:00, there / back, this line only: Kroměříž – Věžky 13 / 10 real, 13 / 13 typed; Kroměříž – Morkovice, náměstí 12 / 10 real, 12 / 12 typed; Morkovice, náměstí – Pačlavice 9 / 8 real, 12 / 12 typed; Kroměříž – Zlobice, Bojanovice 4 / 0 real, 5 / 0 typed.
Buses: 7 (280 every 480, 280 Morkovice every 480, 280 + 931 every 480) → 5 (280 every 40, 280 Dřínov every 480, 280 + 931 every 120).

Decided by hand: to Morkovice 12 / 10, Morkovice – Pačlavice 9 / 8 → one line every 40 all the way, 3 buses instead of 7 with the two every-480 lines. 280 Dřínov: the 14:50 to its real end (and 13 real buses out against 12 slots). 280 + 931: Bojanovice 4 out by 280, 3 back by 931 → every 120, 1 bus. The 12:20 and the 12:55 by Dřínov: 272 Morkovice and 933 stop there.

### 283 (licence 771283)

Real trips leaving 12:00–20:00: 9.
  Koryčany, náměstí – Koryčany, Blišice 12:30; Koryčany, Blišice – Koryčany, náměstí 12:35, 14:35; Koryčany, náměstí – Morkovice, náměstí 12:42; Koryčany, náměstí – Střílky, náměstí 13:20; Morkovice – Koryčany, závod 14:15; Střílky, náměstí – Koryčany, Blišice 14:20; Koryčany, náměstí – Morkovice 15:35; Morkovice – Střílky, náměstí 16:50.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 283 | 480 | Morkovice → Koryčany, závod | 14:15 16:50 | 50 | 1 |
|  |  | Koryčany, náměstí → Morkovice | 12:42 15:35 | 49 |  |
| 283 Blišice | 480 | Koryčany, náměstí → Koryčany, Blišice | 12:30 14:28 | 4 | 1 |
|  |  | Koryčany, Blišice → Koryčany, náměstí | 12:35 14:35 | 4 |  |

Counted 12:00–20:00, there / back, this line only: Litenčice – Střílky, náměstí 2 / 2 real, 2 / 2 typed; Koryčany, náměstí – Koryčany, Blišice 2 / 2 real, 2 / 2 typed.
Buses: 2 (283 every 480, 283 Blišice every 120) → 2 (283 every 480, 283 Blišice every 480).

Decided by hand: 2 / 2 and 2 / 2: exact, 1 bus each. The 16:50 runs on from Střílky to Koryčany. Blišice was every 120 in the draft for 2 / 2.

### 290 (licence 771290)

Real trips leaving 12:00–20:00: 20.
  Kroměříž – Záříčí, Plučisko 12:10, 14:05; Záříčí, Plučisko – Kroměříž 12:40, 14:32; Kroměříž – Záříčí, obecní úřad 13:00, 14:50, 15:15, 15:50, 16:45, 17:35, 18:30, 19:45; Záříčí, obecní úřad – Kroměříž 13:25, 15:20, 16:15, 17:10, 18:00, 19:10; Kroměříž – Chropyně, ZŠ Fučíkova 13:35; Chropyně, ZŠ Fučíkova – Kroměříž 14:16.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 290 | 40 | Kroměříž → Záříčí, Plučisko | 12:05 … | 28 | 2 |
|  |  | Záříčí, Plučisko → Kroměříž | 12:36 … | 25 |  |

Counted 12:00–20:00, there / back, this line only: Kroměříž – Chropyně, náměstí 11 / 9 real, 12 / 12 typed.
Buses: 2 (290 every 60, 290 Plučisko every 480) → 2 (290 every 40).

Decided by hand: 11 / 9 → every 40, 2 buses. Plučisko (2 / 2) is 4 minutes beyond Záříčí and costs nothing, so its own line of the draft goes.

### 931 (licence 771931)

Real trips leaving 12:00–20:00: 10.
  Zlobice, Bojanovice – Kroměříž 13:32, 14:25; Kroměříž – Kojetín 13:35, 14:55; Kojetín – Kroměříž 14:05, 15:22; Kroměříž – Bezměrov, náves 14:05; Bezměrov, náves – Kroměříž 14:25; Kroměříž – Prostějov 14:40; Prostějov – Kroměříž 17:50.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 931 | 480 | Kroměříž → Kojetín | 12:30* 13:35 14:55 | 25 | 1 |
|  |  | Kojetín → Kroměříž | 13:05* 14:05 15:22 | 22 |  |
| 931 Prostějov | 480 | Kroměříž → Prostějov | 14:40 | 60 | 1 |
|  |  | Prostějov → Kroměříž | 17:50 | 57 |  |

Counted 12:00–20:00, there / back, this line only: Kroměříž – Kojetín, náměstí 3 / 4 real, 4 / 4 typed.
Buses: 2 (931 every 80, 931 Prostějov every 480) → 2 (931 every 480, 931 Prostějov every 480).

Decided by hand: 2 / 2 and 1 / 1: exact (draft: every 80). 23 Dec: a third round trip on the same bus, Kroměříž 12:30 – Kojetín 12:55 / 13:05 – Kroměříž 13:27, 8 minutes before the 13:35. The real 12:30 is the 11:30 from Zlín to Prostějov (780931/10, Prostějovsko, which has no bus for it); the 13:05 stands for the 12:10 from Kojetín (Prostějov 11:35). With both pages Kroměříž – Kojetín is 5 / 5 for 5 / 5 real (was 4 / 4). At Kojetín 931 of Prostějovsko comes at 13:00 and leaves at 13:02. The 15:22 from Kojetín really goes by Bojanovice; here straight, 280 + 931 has a bus at Bojanovice 15:32. The school trip to Bezměrov, náves is left off: one stop, one direction, 1 bus.

### 933 (licence 771933)

Real trips leaving 12:00–20:00: 10.
  Morkovice, náměstí – Slížany, točna 12:25, 13:44; Slížany, točna – Morkovice, náměstí 12:30, 13:50; Morkovice, náměstí – Uhřice 13:25, 16:37; Uhřice – Morkovice, náměstí 13:32; Morkovice, náměstí – Dřínov 14:15, 15:45; Uhřice – Morkovice 16:45.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 933 | 120 | Morkovice, náměstí → Dřínov | 13:45 … | 22 | 1 |
|  |  | Dřínov → Morkovice, náměstí | 12:36 … | 23 |  |

Counted 12:00–20:00, there / back, this line only: Morkovice – Uhřice 4 / 2 real, 4 / 4 typed; Uhřice – Dřínov 2 / 0 real, 4 / 4 typed.
Buses: 1 (933 + 272 every 480) → 1 (933 every 120).

Decided by hand: Uhřice 4 / 2, Slížany 3 / 2, Dřínov 2 / 0 → one line every 120 on the road of the 15:45, which has all three; back as the 7:00 from Dřínov and, from Morkovice, železniční stanice, as the 6:30 by Slížany to the square, 23 minutes. 1 bus, two rows instead of 13 legs.

### 940 (licence 771940)

Real trips leaving 12:00–20:00: 17.
  Kroměříž – Přerov 12:15, 15:15; Přerov – Kroměříž 12:45, 15:05, 16:05; Přerov – Chropyně, náměstí u ulice Míru 13:15; Kroměříž – Chropyně, ZŠ Fučíkova 13:40, 14:45, 16:30; Chropyně, ZŠ Fučíkova – Kroměříž 14:13; Chropyně, náměstí u ulice Míru – Přerov 14:15; Záříčí, obecní úřad – Kroměříž 15:44; Kroměříž – Kyselovice, rest. 17:30, 18:30, 19:45; Kyselovice, rest. – Kroměříž 17:50, 18:55.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 940 | 120 | Kroměříž → Přerov | 12:15 … | 34 | 1 |
|  |  | Přerov → Kroměříž | 13:05 … | 35 |  |
| 940 Kroměříž – Chropyně | 120 | Kroměříž → Chropyně, ZŠ Fučíkova | 13:40 … | 31 | 1 |
|  |  | Chropyně, ZŠ Fučíkova → Kroměříž | 12:13 … | 32 |  |
| 940 Přerov – Chropyně | 480 | Přerov → Chropyně, náměstí u ulice Míru | 13:15 | 21 | 1 |
|  |  | Chropyně, náměstí u ulice Míru → Přerov | 14:15 | 25 |  |

Counted 12:00–20:00, there / back, this line only: Kroměříž – Kyselovice, rest. 8 / 7 real, 8 / 8 typed; Kyselovice, rest. – Přerov 2 / 3 real, 4 / 4 typed; Kyselovice, rest. – Chropyně, ZŠ Fučíkova 3 / 1 real, 4 / 4 typed.
Buses: 3 (940 every 480, 940 Chropyně every 480) → 3 (940 every 120, 940 Kroměříž – Chropyně every 120, 940 Přerov – Chropyně every 480).

Decided by hand: Kroměříž – Kyselovice 8 / 7 → two lines every 120, to Přerov and to Chropyně, about an hour apart (Kyselovice to Kroměříž exactly 60 minutes, from Kroměříž 85 and 35). Přerov 2 / 3 there and back. 940 Přerov – Chropyně: the 13:15 (771940/18) and the 14:15 back (771940/17) at their real minutes, 1 bus; with the two of Přerovsko that is 3 / 3 direct buses Přerov – Chropyně, as really. They don't fit the bus of 940 Kroměříž – Chropyně, which leaves Kroměříž at 13:40 and Chropyně at 14:13, and sending 940 round by Chropyně would make every bus Kroměříž – Přerov about 10 minutes longer; Chropyně 3 / 2. Exact forms: at least 5 buses in five lines.

### 941 (licences 771941, 943941, 947941)

Real trips leaving 12:00–20:00: 9.
  Bystřice – ZŠ Bratrství 12:46; ZŠ Bratrství – Lipová, kaple 12:55; Lipová, kaple – Bystřice 13:12; Bystřice – Rychlov, točna 14:10; Rychlov, točna – Bystřice 14:21; Vsetín, dopravní terminál – Přerov 14:40; Přerov – Vsetín, dopravní terminál 15:25, 17:35; Vsetín, dopravní terminál – Bystřice 17:35.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 941 | 480 | Vsetín, dopravní terminál → Přerov | 14:40 9:35 | 100 | 2 |
|  |  | Přerov → Vsetín, dopravní terminál | 15:25 17:35 | 97 |  |
| 941 Lipová | 480 | ZŠ Bratrství → Lipová, kaple | 12:55 14:05* | 15 | 1 |
|  |  | Lipová, kaple → ZŠ Bratrství | 13:12 14:22* | 14 |  |

Counted 12:00–20:00, there / back, this line only: Bystřice – Vsetín, dopravní terminál 2 / 2 real, 2 / 2 typed; Bystřice – Rychlov, točna 2 / 2 real, 2 / 2 typed.
Buses: 3 (941 every 480, 941 Rychlov every 480) → 3 (941 every 480, 941 Lipová every 480).

Decided by hand: exact: the slot 9:35 covers the real 17:35, which ends at Bystřice. The school trips (Bystřice 12:46 and the school 12:55 to Lipová 13:10 / 13:12 back; 14:10 Rychlov / 14:21 back) are two rounds school – Lipová, so that one line of two rows serves ZŠ Bratrství, Rychlov and Lipová; before, ZŠ Bratrství had no line.

### 942 (licences 771942, 773942)

Real trips leaving 12:00–20:00: 19.
  Přerov – Holešov 12:00, 14:00, 17:10, 18:25; Holešov – Němčice, náves 12:30, 13:35, 14:30, 15:33, 16:30, 18:30; Němčice, náves – Holešov 13:00, 14:00, 15:15, 16:00, 17:00, 19:00; Holešov – Přerov 14:03, 15:00, 17:30.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 942 | 60 | Holešov → Němčice, náves | :30 | 29 | 1 |
|  |  | Němčice, náves → Holešov | :01 | 23 |  |
| 942 Přerov | 120 | Holešov → Přerov | 13:00 … | 43 | 1 |
|  |  | Přerov → Holešov | 12:00 … | 47 |  |

Counted 12:00–20:00, there / back, this line only: Holešov – Kostelec u Holešova, náměstí 9 / 10 real, 12 / 12 typed; Němčice, rozcestí – Přerov 3 / 4 real, 4 / 4 typed.
Buses: 3 (942 every 60, 942 Přerov every 480) → 2 (942 every 60, 942 Přerov every 120).

Decided by hand: 9 / 10 real on the road to Kostelec: 942 every 60 on the real minutes (6 / 6 trips without the Přerov ones) and Přerov 3 / 4 → every 120, 1 bus; the real Přerov departures need 3 buses. The two lines leave 30 minutes apart. From Přerov the road of the 18:25 with Karlovice and křižovatka of the 12:00 (the only bus from there to Holešov): 47 minutes, the turn at Holešov is 13. The draft typed the 17:30 on the hourly line only.

### 945 (licence 771945)

Real trips leaving 12:00–20:00: 22.
  Podhradní Lhota – Rajnochovice, Rosošná 12:20, 13:42, 14:20, 14:42, 15:42, 17:19; Rajnochovice, Rosošná – Komárno 12:27; Komárno – Rajnochovice, Košovy 12:40; Rajnochovice, Košovy – Podhradní Lhota 12:58, 15:25, 19:43; Rajnochovice, Rosošná – Podhradní Lhota 13:56, 14:30, 14:50, 16:47; Podhradní Lhota – Rajnochovice, Košovy 15:12; Rajnochovice, Rosošná – Všechovice 15:50, 17:27, 18:25; Všechovice – Rajnochovice, Rosošná 16:10, 17:51; Všechovice – Rajnochovice, Košovy 19:05.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 945 | 60 | Podhradní Lhota → Rajnochovice, Košovy | :42 | 13 | 1 |
|  |  | Rajnochovice, Košovy → Podhradní Lhota | :58 | 12 |  |
| 945 Všechovice | 480 | Rajnochovice, Rosošná → Všechovice | 15:50 17:27 18:25 | 18 | 1 |
|  |  | Všechovice → Rajnochovice, Rosošná | 16:10 17:51 19:05 | 16 |  |

Counted 12:00–20:00, there / back, this line only: Podhradní Lhota – Rajnochovice, Rosošná 11 / 11 real, 11 / 11 typed; Komárno – Všechovice 3 / 3 real, 3 / 3 typed.
Buses: 1 (945 every 120) → 2 (945 every 60, 945 Všechovice every 480).

Decided by hand: 11 / 11 on the main road: three each way go on to Všechovice (exact), the other 8 → every 60, all to Košovy (3 / 3 really), which costs no bus. The real line has one bus all day; the Všechovice trips fit between its other trips only as one long round, so 2 buses here.

### 946 (licence 771946)

Real trips leaving 12:00–20:00: 5.
  Bystřice – Kelč 12:25, 15:00; Kelč – Bystřice 13:00, 15:40; Bystřice – Provodovice, rozcestí 16:00.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 946 | 120 | Bystřice → Kelč | 13:00 … | 35 | 1 |
|  |  | Kelč → Bystřice | 13:40 … | 39 |  |

Counted 12:00–20:00, there / back, this line only: Bystřice – Všechovice 3 / 2 real, 4 / 4 typed.
Buses: 1 (946 every 480) → 1 (946 every 120).

Decided by hand: Bystřice – Všechovice 4 out with the 18:15 of 950, 3 / 2 on 946 itself → every 120, 1 bus. Every 160 hit three real minutes but had one bus fewer out than the timetable. Out by Vítonice and Býškovice (2 of 3), back by Loukov. The minutes are set by the spacing with 943 of Přerovsko (final there, every 120): at Bystřice 12:20 / Kelč 13:00 the 946 followed it by 3 to 5 minutes all four times from Býškovice to Všechovice (mean wait 52 minutes, really 35); 40 minutes later (Bystřice 15:00 and Kelč 15:40, both real) the wait is 30, Bystřice – Býškovice 24 instead of 33 with the two 950, Horní Újezd – Všechovice 22 instead of 32; on no road it shares with another line it grows by more than 2 minutes.

### 950 (licence 771950)

Real trips leaving 12:00–20:00: 9.
  Bystřice – Býškovice, DESTA 13:05; Býškovice, DESTA – Bystřice 13:20; Bystřice pod Hostýnem – Hranice 14:37; Bystřice – Hranice 15:05; Hranice – Bystřice 15:25; Hranice – Býškovice, DESTA 15:50; Býškovice, DESTA – Hranice 16:25; Hranice – Bystřice pod Hostýnem 17:10; Bystřice pod Hostýnem – Všechovice 18:02.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 950 | 120 | Bystřice → Hranice | 12:40 … | 40 | 1 |
|  |  | Hranice → Bystřice | 13:25 … | 38 |  |

Counted 12:00–20:00, there / back, this line only: Bystřice – Býškovice, DESTA 4 / 3 real, 4 / 4 typed; Býškovice, DESTA – Hranice 3 / 3 real, 4 / 4 typed.
Buses: 2 (950 every 480) → 1 (950 every 120).

Decided by hand: Bystřice – Býškovice 4 / 3, Býškovice – Hranice 3 / 3 → every 120 on the real 14:40 / 15:25 round, 1 bus; the four real Hranice departures alone need 2.

### 981 (licence 771981)

Real trips leaving 12:00–20:00: 11.
  Kroměříž – Vyškov 12:45, 14:10, 15:45, 16:45; Vyškov – Kroměříž 12:55, 14:25, 15:25, 16:55, 17:55; Kroměříž – Nezamyslice 18:45; Nezamyslice – Kroměříž 19:45.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 981 | 80 | Kroměříž → Vyškov | 12:45 … | 55 | 2 |
|  |  | Vyškov → Kroměříž | 12:55 … | 53 |  |

Counted 12:00–20:00, there / back, this line only: Kroměříž – Nezamyslice 4 / 5 real, 6 / 6 typed; Kroměříž – Vyškov 4 / 5 real, 6 / 6 typed.
Buses: 2 (981 every 480) → 2 (981 every 80).

Decided by hand: 5 / 5, to Nezamyslice 5 / 6 → every 80, 2 buses, as the real line. Out by Ivanovice, Fischer (as the 12:45), back by Fischer and Popůvky, firma Hanák (as the 14:25). The 18:45 to Nezamyslice, železniční stanice and 19:45 back: the station is served by 406 and 934 on Prostějovsko.

### MHD Kroměříž 1 (licence 775001)

Real trips leaving 12:00–20:00: 0.

Buses: 0 (none) → 0 (none).

Decided by hand: four trips before 7:02; no Simutrans line.

### MHD Kroměříž 2 (licence 775002)

Real trips leaving 12:00–20:00: 6.
  Station – Kroměříž, Bílany, točna 13:19, 14:01, 15:40; Kroměříž, Bílany, točna – Station 13:35, 14:25, 15:48.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| MHD Kroměříž 2 | 480 | Station → Kroměříž, Bílany, točna | 13:19 14:01 15:40 | 13 | 1 |
|  |  | Kroměříž, Bílany, točna → Station | 13:35 14:25 15:55* | 14 |  |

Counted 12:00–20:00, there / back, this line only: Station – Kroměříž, Bílany, točna 3 / 3 real, 3 / 3 typed.
Buses: 1 (MHD Kroměříž 2 every 480) → 1 (MHD Kroměříž 2 every 480).

Decided by hand: 3 / 3: exact, but Bílany 15:55 for 15:48. All by Dolní Zahrady and Jožky Silného, which only this line serves.

### MHD Kroměříž 3 (licence 775003)

Real trips leaving 12:00–20:00: 4.
  Station – Kroměříž, Vážany, za přejezdem 13:10, 14:10; Kroměříž, Vážany, za přejezdem – Station 13:35, 14:37.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| MHD Kroměříž 3 | 480 | Station → Kroměříž, Vážany, za přejezdem | 13:10 14:10 | 24 | 1 |
|  |  | Kroměříž, Vážany, za přejezdem → Station | 13:35 14:37 | 28 |  |

Counted 12:00–20:00, there / back, this line only: Station – Kroměříž, Vážany, za přejezdem 2 / 2 real, 2 / 2 typed.
Buses: 1 (MHD Kroměříž 3 every 60) → 1 (MHD Kroměříž 3 every 480).

Decided by hand: 2 / 2: exact (draft: every 60).

### MHD Kroměříž 4 (licence 775004)

Real trips leaving 12:00–20:00: 16.
  Station – Station 12:00, 12:30, 12:55, 13:30, 14:00, 14:30, 15:00, 15:30, 15:55, 16:20, 16:45, 17:05, 17:46, 18:22, 19:00, 19:32.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| MHD Kroměříž 4 | 60 | Station → Station | :30 | 30 | 1 |
| MHD Kroměříž 4 Vážany | 60 | Station → Station | :00 | 41 | 1 |

Counted 12:00–20:00, there / back, this line only: ring 16 real, 16 typed.
Buses: 2 (MHD Kroměříž 4 every 60, MHD Kroměříž 4 Vážany every 60) → 2 (MHD Kroměříž 4 every 60, MHD Kroměříž 4 Vážany every 60).

Decided by hand: the operator runs the two rings in turn every 30 minutes until 15:30; both typed, 1 bus each. End: the arrival-only last stop Nádraží, where the round began.

### MHD Kroměříž 5 (licence 775005)

Real trips leaving 12:00–20:00: 14.
  Station – Kroměříž, Kaplanova Plastika 12:37; Kroměříž, Kaplanova Plastika – Station 12:39, 13:09, 13:59; Station – Kroměříž, Horní Zahrady, točna 13:44, 15:42, 17:57; Kroměříž, Horní Zahrady, točna – Station 13:59, 16:07, 18:10; Station – Kroměříž, Na Sádkách 14:35, 15:13; Kroměříž, Na Sádkách – Station 14:38, 15:16.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| MHD Kroměříž 5 | 60 | Station → Kroměříž, Horní Zahrady, točna | :42 | 9 | 1 |
|  |  | Kroměříž, Horní Zahrady, točna → Station | :07 | 11 |  |

Counted 12:00–20:00, there / back, this line only: Station – Kroměříž, Kaplanova Plastika 4 / 8 real, 8 / 8 typed.
Buses: 1 (MHD Kroměříž 5 every 120) → 1 (MHD Kroměříž 5 every 60).

Decided by hand: 6 / 8 → every 60, all to Horní Zahrady, 1 bus.

### MHD Kroměříž 6 (licence 775006)

Real trips leaving 12:00–20:00: 17.
  Station – Station 12:20, 12:45, 13:15, 13:50, 14:05, 14:45, 15:05, 15:25, 15:50, 16:15, 16:45, 17:00, 17:20, 18:00, 18:45, 18:56, 19:52.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| MHD Kroměříž 6 | 40 | Station → Station | 12:05 … | 29 | 1 |
| MHD Kroměříž 6 Vážany | 60 | Station → Station | :10 | 37 | 1 |

Counted 12:00–20:00, there / back, this line only: ring 17 real, 20 typed.
Buses: 2 (MHD Kroměříž 6 every 120) → 2 (MHD Kroměříž 6 every 40, MHD Kroměříž 6 Vážany every 60).

Decided by hand: 17 real departures: short ring 10 → every 40, by Vážany 7 → every 60, 1 bus each. One line every 30 needs 2 buses too and has 16. 6 Vážany leaves at :10 for the spacing (section 2); its real departures have no fixed minute (12:45, 13:50, 15:25, 16:15, 17:20, 18:00, 18:56). End as on line 4.

### MHD Kroměříž 7 (licence 775007)

Real trips leaving 12:00–20:00: 12.
  Station – Kroměříž, Výzkumný ústav 12:53, 13:41, 14:21, 14:50, 15:21, 16:00; Kroměříž, Výzkumný ústav – Station 13:15, 14:05, 14:44, 15:14, 15:50, 16:23.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| MHD Kroměříž 7 | 60 | Station → Kroměříž, Výzkumný ústav | :40 | 19 | 1 |
|  |  | Kroměříž, Výzkumný ústav → Station | :05 | 22 |  |

Counted 12:00–20:00, there / back, this line only: Station – Kroměříž, Výzkumný ústav 6 / 6 real, 8 / 8 typed.
Buses: 2 (MHD Kroměříž 7 every 480) → 1 (MHD Kroměříž 7 every 60).

Decided by hand: 6 / 6 between 12:53 and 16:23 → every 60, 1 bus. Every 80 is nearer in number, but needs the same bus and has three of the six afternoon buses. Station :40 and Výzkumný ústav :05 for the spacing with 250 (section 2); the 14:05 is exact, the 13:41 1 minute off, the others up to 21 minutes from a slot.

### MHD Kroměříž 8 (licence 775008)

Real trips leaving 12:00–20:00: 20.
  Kroměříž, Dolní Zahrady, točna – Station 12:12, 13:52, 14:42, 16:56, 18:48; Station – Kroměříž, Dolní Zahrady, Ovocná 12:40, 15:07, 15:41, 16:15, 17:32, 19:30; Kroměříž, Dolní Zahrady, Ovocná – Station 12:46, 15:13, 15:47, 17:39, 19:36; Station – Kroměříž, Dolní Zahrady, točna 13:38, 14:28, 16:37, 18:34.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| MHD Kroměříž 8 | 40 | Station → Kroměříž, Dolní Zahrady, točna | 12:37 … | 7 | 1 |
|  |  | Kroměříž, Dolní Zahrady, točna → Station | 12:14 … | 8 |  |

Counted 12:00–20:00, there / back, this line only: Station – Kroměříž, Dolní Zahrady, Ovocná 10 / 10 real, 12 / 12 typed.
Buses: 1 (MHD Kroměříž 8 every 480) → 1 (MHD Kroměříž 8 every 40).

Decided by hand: 10 / 10 → every 40, all to the turning loop, 1 bus. The real trips end at Ovocná or at the loop; the farther one is taken.

### 141 (licences 821141, 823141)

Real trips leaving 12:00–20:00: 17.
  Bystřice – Zlín 12:00, 14:00, 16:35; Zlín – Bystřice 12:40, 13:15, 14:30; Bystřice – Chvalčov, hotel Říka 13:05, 14:35, 15:05; Chvalčov, hotel Říka – Bystřice 13:15, 14:46, 15:16, 17:15, 19:15; Bystřice – Držková 15:40; Bystřice pod Hostýnem – Chvalčov, hotel Říka 17:02, 19:02.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 141 | 120 | Zlín → Bystřice | 12:40 … | 67 | 2 |
|  |  | Bystřice → Zlín | 12:00 … | 70 |  |
| 141 Chvalčov | 90 | Bystřice → Chvalčov, hotel Říka | 13:05 … | 9 | 1 |
|  |  | Chvalčov, hotel Říka → Bystřice | 13:16 … | 10 |  |

Counted 12:00–20:00, there / back, this line only: Držková – Chvalčov, hotel Říka 4 / 4 real, 4 / 4 typed; Chvalčov, hotel Říka – Bystřice 9 / 9 real, 9 / 9 typed.
Buses: 3 (141 every 480, 141 Chvalčov every 120) → 3 (141 every 120, 141 Chvalčov every 90).

Decided by hand: between Držková and Chvalčov 4 / 4 (the Zlín 11:40 passes after noon) → every 120, 2 buses; the real departures every 480 would need 3, and 1 for Držková. Chvalčov 5 / 5 beside the long line and 941 → every 90, 1 bus. The 14:30 by Vlčková: served by 440 and 443 on Zlínsko.

### 150 (licences 821150, 823150)

Real trips leaving 12:00–20:00: 28.
  Kroměříž – Zlín 12:25, 12:55, 13:25, 13:55, 14:25, 15:55, 16:25, 16:55, 17:25, 17:55, 18:25, 19:30; Zlín – Kroměříž, Havlíčkova točna 12:25, 13:25, 16:55; Zlín – Kroměříž 12:55, 13:55, 14:25, 14:55, 15:25, 15:55, 16:25, 17:55, 18:25, 18:55, 19:25; Kroměříž, Havlíčkova točna – Zlín 14:47, 18:42.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 150 | 30 | Zlín → Kroměříž, Havlíčkova točna | :25 :55 | 69 | 6 |
|  |  | Kroměříž, Havlíčkova točna → Zlín | :12 :42 | 76 |  |

Counted 12:00–20:00, there / back, this line only: Holešov – Hulín, náměstí 14 / 15 real, 16 / 16 typed.
Buses: 6 (150 every 30) → 6 (150 every 30).

Decided by hand: exact as in the draft; the road now goes through Holešov, prům.zóna střed both ways (the real 13:32 – 15:38 and 13:24 – 15:54 do, 4 and 5 buses, with the same running time). The turn is 27 minutes at Zlín, as really. 23 Dec: every bus runs on by Milíčovo náměstí and Nemocnice to Havlíčkova točna, as 3 real ones do and 2 back. The bus station keeps :25 / :55 both ways, the turn of 27 minutes there becomes 6 + 13 minutes of road and 8 minutes of turn: 6 buses as before. Every second bus only would be two lines every 60 (3 + 3 buses) and 2 more values. The way back is read at the bus station (19 of 26 real departures on the minute). Pravčice, autobusová stanice (3 / 2 of its buses) is on 250.

### 144 + 380 (licence 910144)

Real trips leaving 12:00–20:00: 1.
  Hulín, náměstí – Nový Jičín 15:44.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 144 + 380 | 480 | Nový Jičín → Hulín, náměstí | 11:15 | 84 | 1 |
|  |  | Hulín, náměstí → Brno, ÚAN Zvonařka | runs on | 61 |  |
|  |  | Brno, ÚAN Zvonařka → Hulín, náměstí | 14:44 | 59 |  |
|  |  | Hulín, náměstí → Nový Jičín | runs on | 87 |  |

Buses: 0 (none) → 1 (144 + 380 every 480).

Decided by hand: Fridays only, on no page before the review. The coach 910144/1 runs on at Hulín as 721380/6 to Brno, 721380/1 from Brno as 910144/2, both "bez přestupu": one line of two timed rows, 1 coach (Brno 13:40 / 14:44, Nový Jičín 17:10 / 19:15). The other trips of 721380 are on the card 380 + 811 of Zlínsko.

### 125 (licences 941125, 947125, 948125)

Real trips leaving 12:00–20:00: 15.
  Bystřice – Valašské Meziříčí 12:35, 13:40, 14:35, 15:40, 16:35, 17:35, 19:35; Bystřice – Podhradní Lhota 13:05; Podhradní Lhota – Bystřice 13:20; Valašské Meziříčí – Bystřice 13:35, 14:45, 15:40, 16:40, 17:40, 19:40.

| Simutrans line | Every | From | Minutes | Run | Buses |
|---|---|---|---|---|---|
| 125 | 60 | Valašské Meziříčí → Bystřice | :40 | 52 | 2 |
|  |  | Bystřice → Valašské Meziříčí | :35 | 55 |  |

Counted 12:00–20:00, there / back, this line only: Podhradní Lhota – Bystřice 7 / 8 real, 8 / 8 typed; Valašské Meziříčí – Podhradní Lhota 6 / 7 real, 8 / 8 typed.
Buses: 2 (125 every 60) → 2 (125 every 60).

Decided by hand: every 60 at the real minutes. Loukov, Benzina (one trip each way, 13:35 and 13:40, a works stop with no other bus) is on the road of every bus: 3 minutes, no bus more. Bystřice :35 kept for the run-on to 620.

## 4. Checks

- **simplify_check** (`audit-simplify.txt`, before = 12 Dec): LIMIT 0, STOPS 0, SWITCH 2 (280 + 931, a switching pair that saves a bus; 144 + 380, a run-on). THIN 283: 10 → 8 typed, because Blišice was every 120 for two real trips. THIN 254: 12 typed for 17, because a trip from end to end counts once; to Žopy and to Bořenovice it is
  6 / 6 for 6 / 6 and 4 / 4. The LOST list (101) is the interval lines: a real trip more than 10 minutes from a slot.
- **thin_both**: three rows, none a thin road. 150 Pravčice, autobusová stanice (3 / 2): 250 stops there 8 / 8. 250 Hulín, TOS: 253 stops there 2 / 2. MHD 6 at Havlíčkova točna and Nemocnice: 150, 250, 7 and 3 run there.
- **village_check**: 0 of 147 villages thin, with Přerovsko 0 of 242. Přerov – Chropyně, both pages together: 3 / 3 real, 3 / 3 typed.
- **spacing_check**: no pair of interval lines leaves together 4 times or more, alone and with Zlínsko, Vsetínsko · Valašsko, Uherskohradišťsko, Přerovsko, Prostějovsko and Vyškovsko as they stood on 23 Dec, 0:45. With a window of 6 minutes instead of 2 no pair with a line of this page waits longer than really. Rings and joined lines by hand: section 2. At the real passing minutes 20 of 742 stretches have a longer mean wait than really by 3 minutes or more:
  141 with 941 between Bystřice and Hošťálková (8 to 9 minutes: 141 at 16:00 and 18:00 stands on its real minutes, 941 is exact), 240 (4), Zástřizly – Chvalnov, na Příhoně (5: 270 goes by the school first; with it 8 buses for 7), and four town and Tlumačov stretches that other lines of the road serve.
- **Coverage**: 491 of 495 afternoon stops are on a line here. The other four: Vlčková, zast., most and točna (141 14:30; 440 and 443 on Zlínsko serve them); Rataje, the stop in the village (273, one trip each way; three other stops of Rataje are on 273).
- **branch_check**: 941 Lipová reads two Vsetín trips that pass Lipová (they are on 941); 253 the 16:10 to Roštění (named); 272 the 15:45 to Zborovice (named, on 272 Morkovice and 273 Zborovice); 950 the 17:10 that runs on to the railway station (242 is there every hour).
- **path_check**: 3 slots whose own trip takes another road: 161 13:45 (by Tlumačov), 253 16:10 (Roštění), 946 15:00 (by Loukov). Each is named on its card.
- **passing_check**: 19 lines EACH WAY and 5 ONE WAY: real trips more than its tolerance from a slot of an interval line. No line has fewer departures for it; the numbers are in section 3.
- **step4**: 60 of 117 legs pass. The other 57 are interval rows with bent minutes or a slot in an hour the line does not run, and every-480 rows whose second real departure is in the morning. An interval was preferred to the exact form there (section 2).
- **settle_check** (Zlínsko, Kroměřížsko, Uherskohradišťsko, Vsetínsko · Valašsko, `--min 2`): rows with a line of this page 58 in 16 groups before 23 Dec, now 9 in 4 groups; with the three neighbour pages of the Olomoucký and Jihomoravský kraj and Zlín, every row from 1 bus: 2540 before, 2456 now, none new and none worse. The four groups that stay are in section 5.
- **share_check** (the five Zlínský pages): Polkovice and Uhřičice 3 → 2 each way (931). They are places of Prostějovsko; with that page they have 14 buses for 11 real ones, each way.
- **far_check** (45 minutes): the four rows of Pacetluky and the two of 931 Kroměříž 12:30 are gone; the Kojetín 12:10 is 55 minutes from the 13:05.
- **Own check, every stretch between two neighbouring stops, all lines of the page together** (12:00–20:00): no stretch with a real bus is without one, but for the skipped-stop variants. Up to two departures fewer than really: Holešov, Sfinx – železniční stanice 38 for 40 (one way), Kroměříž, autobusové nádraží – Husovo náměstí 11 for 13,
  Hulín – Holešov 24 for 25, Bystřice – Loukov 8 for 9, Koryčany 8 for 10 (the two are the 11:15 and 11:55 from Kroměříž, which arrive after noon).
- **Own check of the values**: every Offset and Also at equals (real − 61) mod every; every bus count was followed round the slots a second time with another script; longest stop list of a line 82 entries.

## 5. Left out

Rows of settle_check that stay (23 Dec):

- Hulín, náměstí → Holešov, 27 → 25 (two rows): 250 runs every 60 for ten real buses, three of them at the shift change of TOS within 20 minutes (13:54, 14:10, 14:14). 150 and 250 leave Hulín three times an hour; every 40 needs one bus more.
- Zborovice – Jarohněvice and Vážany, 2 → 0 (272 14:07 and 17:20 run through at Zdounky): a change at Zdounky, as from the other real 272 from Zborovice; to Kroměříž itself 273 Zborovice runs four times.
- Přerov, Stará Ves … – Holešov, Količín, 2 → 0 (942 12:00 and 14:00 by Rymice, náves; the 17:10 and 18:25 by Rymice, Přerovská): one bus every 120 can take one road. By Količín the stop Rymice, Přerovská would have no bus at all; Količín has 942 every 60, with a change at Kostelec.

Trips:

- MHD Kroměříž 1 (775001): four trips 5:20–7:02, no afternoon; every stop is on 7, 4 and 6.
- 931 Kroměříž 14:05 – Bezměrov, náves, back 14:25 (school): one stop served one way more; 1 bus.
- 981 Kroměříž 18:45 – Nezamyslice, železniční stanice, back 19:45: the station is on 406 and 934 (Prostějovsko).
- 250 Bystřice 13:35 by Holešov, 3.ZŠ, Rymice, Količín and Hulín, TOS and Kroměříž 14:05 by TOS as trips of their own: under To check with the exact form (2 buses, one more every-480 line).
- 141 Zlín 14:30 round by Vlčková. 240 Bystřice 14:25 – Slavkov – Chomýž – Bystřice.
- The run-on 125 → 620.

## 6. Not settled

- Hulín, TOS has a bus of 253 at 15:02, 16:22 and 15:45, not at the shift change (real 13:37, 14:17, 14:24).
- No bus of this page was seen on a real turn: the live map of 22 Dec starts at 19:31. The 1-minute turns rest on the timetable alone.
- 950 with the Přerovsko half: Bystřice – Hranice 4 / 5 real, 8 / 8 typed on the two pages together, each every 120.
- `registers/ZLK/through.py` reads only the prefixes 77, 80, 82 and 94, so the two links of 910144 are not in `through.tsv`; they are in `through-links.tsv`.

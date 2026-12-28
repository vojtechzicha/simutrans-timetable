# Method check, Velkomeziříčsko · Bystřicko, 22 Dec 2026

Timetable: CIS JŘ export of 22 Dec 2026, service day Tue 12 Jan 2027. Real trips: every trip that leaves its first stop 12:00-20:00. Typed: the departures in the same eight hours. "Now" is the slot nearest to the trip on the road they share (minutes later +, earlier -). The draft of 12 Dec is in `_snapshots/vys-2026-12-22/velkomeziricsko`; its method check is `method-check-2026-12-12.md`.

## Totals

| | Draft of 12 Dec | Now |
|---|---|---|
| Simutrans lines | 37 | 40 |
| Rows | 128 | 94 |
| Typed values | 138 | 113 |
| Buses | 40 | 43 |

### MHD Velké Meziříčí – 841101, 842101

Seven rounds at the bus station (12:07, 13:02, 13:44, 13:54, 14:19, 14:49, 15:49), on five different roads: one round an hour (eight) that calls everywhere. Minute :41 at Průmyslová keeps 14:41 and 15:41 and is 5 minutes from 13:46; the 14:11 (842101) lies 30 minutes off. The road joins the 15:41 (to the bus station) and the end of the 13:02 (bus station – Průmyslová). Rule 5: no line of its own for the 14:11, the shift of 14:00 also has the 14:41.

Buses 1 → 1. **MHD Velké Meziříčí** every 60, 1 bus: Velké Meziříčí, Průmyslová II 12:41 13:41 14:41 15:41 16:41 17:41 18:41 19:41 → Velké Meziříčí, Průmyslová II (50 min).

| Real trip | Now |
|---|---|
| 12:07 Velké Meziříčí, AN → Velké Meziříčí, AN 12:42 | MHD Velké Meziříčí: Velké Meziříčí, Průmyslová II 11:41, -18 |
| 13:02 Velké Meziříčí, AN → Velké Meziříčí, Průmyslová II 13:45 | MHD Velké Meziříčí: Velké Meziříčí, Průmyslová II 12:41, -13 |
| 13:44 Velké Meziříčí, AN → Velké Meziříčí, AN 14:02 | MHD Velké Meziříčí: Velké Meziříčí, Průmyslová II 13:41, +5 |
| 13:46 Velké Meziříčí, Průmyslová II → Velké Meziříčí, AN 14:27 | MHD Velké Meziříčí: Velké Meziříčí, Průmyslová II 13:41, -5 |
| 14:11 Velké Meziříčí, Průmyslová II → Velké Meziříčí, AN 14:44 | MHD Velké Meziříčí: Velké Meziříčí, Průmyslová II 13:41, -30 |
| 14:41 Velké Meziříčí, Průmyslová II → Velké Meziříčí, Průmyslová II 15:22 | MHD Velké Meziříčí: Velké Meziříčí, Průmyslová II 14:41, +0 |
| 15:41 Velké Meziříčí, Průmyslová II → Velké Meziříčí, AN 16:23 | MHD Velké Meziříčí: Velké Meziříčí, Průmyslová II 15:41, +0 |

Slots no real trip of the line is nearest to: MHD Velké Meziříčí Velké Meziříčí, Průmyslová II 16:41, MHD Velké Meziříčí Velké Meziříčí, Průmyslová II 17:41, MHD Velké Meziříčí Velké Meziříčí, Průmyslová II 18:41, MHD Velké Meziříčí Velké Meziříčí, Průmyslová II 19:41.

### MHD Bystřice nad Pernštejnem – 846120

At DPS nine each way: seven from and to Domanínek, two short ones. Every 60 at :12 / :27 keeps 12:12, 15:12, 16:12, 17:12 and 12:30, 14:30, 15:30, 16:30, 17:30 exactly and gives eight; with the round by Bratrušín nine, as really. Every 45 with one bus would give ten or eleven, but only two real minutes, and the way by Bratrušín would skip the polyclinic. Bratrušín has no other afternoon bus.

Buses 1 → 2. **MHD Bystřice nad Pernštejnem** every 60, 1 bus: Bystřice nad Pernštejnem, Domanínek 12:12 13:12 14:12 15:12 16:12 17:12 18:12 19:12 → Bystřice nad Pernštejnem, Výrobní (13 min); Bystřice nad Pernštejnem, Výrobní 12:27 13:27 14:27 15:27 16:27 17:27 18:27 19:27 → Bystřice nad Pernštejnem, Domanínek (18 min). **MHD Bystřice nad Pernštejnem Bratrušín** every 480, 1 bus: Bystřice nad Pernštejnem, Domanínek 14:47 → Bystřice nad Pernštejnem, sídliště I (9 min).

| Real trip | Now |
|---|---|
| 12:12 Bystřice nad Pernštejnem, Domanínek → Bystřice nad Pernštejnem, žst 12:23 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Domanínek 12:12, +0 |
| 12:30 Bystřice nad Pernštejnem, žst → Bystřice nad Pernštejnem, Domanínek 12:45 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Výrobní 12:27, +0 |
| 13:07 Bystřice nad Pernštejnem, Domanínek → Bystřice nad Pernštejnem, žst 13:18 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Domanínek 13:12, +5 |
| 13:19 Bystřice nad Pernštejnem, žst → Bystřice nad Pernštejnem, DPS 13:27 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Výrobní 13:27, +11 |
| 13:28 Bystřice nad Pernštejnem, DPS → Bystřice nad Pernštejnem, Výrobní 13:37 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Domanínek 13:12, -13 |
| 13:37 Bystřice nad Pernštejnem, Výrobní → Bystřice nad Pernštejnem, Domanínek 13:55 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Výrobní 13:27, -10 |
| 13:57 Bystřice nad Pernštejnem, Domanínek → Bystřice nad Pernštejnem, Výrobní 14:09 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Domanínek 14:12, +15 |
| 14:10 Bystřice nad Pernštejnem, Výrobní → Bystřice nad Pernštejnem, DPS 14:19 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Výrobní 14:27, +17 |
| 14:20 Bystřice nad Pernštejnem, DPS → Bystřice nad Pernštejnem, žst 14:28 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Domanínek 14:12, -5 |
| 14:30 Bystřice nad Pernštejnem, žst → Bystřice nad Pernštejnem, Domanínek 14:45 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Výrobní 14:27, +0 |
| 14:47 Bystřice nad Pernštejnem, Domanínek → Bystřice nad Pernštejnem, sídliště I 14:56 | MHD Bystřice nad Pernštejnem Bratrušín: Bystřice nad Pernštejnem, Domanínek 14:47, +0 |
| 14:56 Bystřice nad Pernštejnem, sídliště I → Bystřice nad Pernštejnem, Domanínek 15:10 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Výrobní 14:27, -22 |
| 15:12 Bystřice nad Pernštejnem, Domanínek → Bystřice nad Pernštejnem, Výrobní 15:25 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Domanínek 15:12, +0 |
| 15:27 Bystřice nad Pernštejnem, Výrobní → Bystřice nad Pernštejnem, Domanínek 15:45 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Výrobní 15:27, +0 |
| 16:12 Bystřice nad Pernštejnem, Domanínek → Bystřice nad Pernštejnem, Výrobní 16:25 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Domanínek 16:12, +0 |
| 16:27 Bystřice nad Pernštejnem, Výrobní → Bystřice nad Pernštejnem, Domanínek 16:45 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Výrobní 16:27, +0 |
| 17:12 Bystřice nad Pernštejnem, Domanínek → Bystřice nad Pernštejnem, Výrobní 17:25 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Domanínek 17:12, +0 |
| 17:27 Bystřice nad Pernštejnem, Výrobní → Bystřice nad Pernštejnem, Domanínek 17:45 | MHD Bystřice nad Pernštejnem: Bystřice nad Pernštejnem, Výrobní 17:27, +0 |

Slots no real trip of the line is nearest to: MHD Bystřice nad Pernštejnem Bystřice nad Pernštejnem, Domanínek 18:12, MHD Bystřice nad Pernštejnem Bystřice nad Pernštejnem, Domanínek 19:12, MHD Bystřice nad Pernštejnem Bystřice nad Pernštejnem, Výrobní 18:27, MHD Bystřice nad Pernštejnem Bystřice nad Pernštejnem, Výrobní 19:27.

### 102 – 841102

Four out, two back to Velké Meziříčí and one to Rohy. Every 120 (1 bus) would leave the 15:35 and the 17:35 an hour off. The real minutes with one bus move the 15:35 by 18 minutes, inside the 20 of rule 2: the real 15:13 from Hodov takes 42 minutes because it waits at Budišov from 15:20 to 15:25; the row has the 37 minutes of the other trips, comes in at 15:50 and leaves at 15:53. On its own minute the 15:35 needs a second bus.

Buses 1 → 1. **102** every 480, 1 bus: Velké Meziříčí, AN 12:15 14:35 15:53 17:35 → Hodov (37 min); Hodov 12:58 15:13 16:48 18:14 → Velké Meziříčí, AN (37 min).

| Real trip | Now |
|---|---|
| 12:15 Velké Meziříčí, AN → Hodov 12:54 | 102: Velké Meziříčí, AN 12:15, +0 |
| 12:58 Hodov → Velké Meziříčí, AN 13:35 | 102: Hodov 12:58, +0 |
| 14:35 Velké Meziříčí, AN → Hodov 15:12 | 102: Velké Meziříčí, AN 14:35, +0 |
| 15:13 Hodov → Velké Meziříčí, AN 15:55 | 102: Hodov 15:13, +0 |
| 15:35 Velké Meziříčí, AN → Hodov 16:12 | 102: Velké Meziříčí, AN 15:53, +18 |
| 16:48 Hodov → Rohy 17:15 | 102: Hodov 16:48, +0 |
| 17:35 Velké Meziříčí, AN → Hodov 18:12 | 102: Velké Meziříčí, AN 17:35, +0 |

Slots no real trip of the line is nearest to: 102 Hodov 18:14.

### 103 – 841103

5:13, 13:13, 17:13, 21:13 and 6:17, 14:12, 18:12, 22:12: an interval of 240, 1 bus, all four real minutes of the afternoon. The run-ons to and from 115 are dropped (owner: a one-off with nasty side effects goes): as one line they took six rows every 480 and cut 103 and 115 into four lines of 14 rows for the same 4 buses.

Buses 1 → 1. **103** every 240, 1 bus: Velké Meziříčí, Novosady 13:13 17:13 → Velká Bíteš, PBS (27 min); Velká Bíteš, PBS 14:12 18:12 → Velké Meziříčí, Novosady (27 min).

| Real trip | Now |
|---|---|
| 13:13 Velké Meziříčí, Novosady → Velká Bíteš, PBS 13:40 | 103: Velké Meziříčí, Novosady 13:13, +0 |
| 14:12 Velká Bíteš, PBS → Velké Meziříčí, AN 14:41 | 103: Velká Bíteš, PBS 14:12, +0, ends on the way |
| 17:13 Velké Meziříčí, Novosady → Velká Bíteš, PBS 17:40 | 103: Velké Meziříčí, Novosady 17:13, +0 |
| 18:12 Velká Bíteš, PBS → Velké Meziříčí, Novosady 18:39 | 103: Velká Bíteš, PBS 18:12, +0 |

### 104 – 841104

Read at the hospital: six each way (the 12:15 from there and the 17:32 to there turn at it), Olší 5 / 4, Radostín 4 / 3. Every 120 to Radostín fits one bus (41 + 45 minutes) and keeps 12:12, 16:12, 18:12, 17:03 exactly; the short line every 240 makes the hospital 6 / 6.

Buses 1 → 2. **104** every 120, 1 bus: Velké Meziříčí, AN 12:12 14:12 16:12 18:12 → Radostín nad Oslavou (41 min); Radostín nad Oslavou 13:03 15:03 17:03 19:03 → Velké Meziříčí, AN (45 min). **104 Olší** every 240, 1 bus: Velké Meziříčí, AN 13:47 17:47 → Velké Meziříčí, Olší nad Oslavou (17 min); Velké Meziříčí, Olší nad Oslavou 14:10 18:10 → Velké Meziříčí, AN (17 min).

| Real trip | Now |
|---|---|
| 12:12 Velké Meziříčí, AN → Radostín nad Oslavou 12:53 | 104: Velké Meziříčí, AN 12:12, +0 |
| 12:15 Velké Meziříčí, Mostiště, nemocnice → Velké Meziříčí, AN 12:27 | left off |
| 13:02 Radostín nad Oslavou → Velké Meziříčí, AN 13:47 | 104: Radostín nad Oslavou 13:03, +1 |
| 13:47 Velké Meziříčí, AN → Velké Meziříčí, Olší nad Oslavou 14:04 | 104 Olší: Velké Meziříčí, AN 13:47, +0 |
| 14:10 Velké Meziříčí, Olší nad Oslavou → Velké Meziříčí, AN 14:27 | 104 Olší: Velké Meziříčí, Olší nad Oslavou 14:10, +0 |
| 14:32 Velké Meziříčí, AN → Radostín nad Oslavou 15:05 | 104: Velké Meziříčí, AN 14:12, -20 |
| 15:07 Radostín nad Oslavou → Velké Meziříčí, AN 15:52 | 104: Radostín nad Oslavou 15:03, -4 |
| 16:12 Velké Meziříčí, AN → Radostín nad Oslavou 16:53 | 104: Velké Meziříčí, AN 16:12, +0 |
| 17:03 Radostín nad Oslavou → Velké Meziříčí, AN 17:43 | 104: Radostín nad Oslavou 17:03, +0 |
| 17:32 Velké Meziříčí, AN → Velké Meziříčí, Mostiště, nemocnice 17:44 | 104 Olší: Velké Meziříčí, AN 17:47, +15 |
| 18:12 Velké Meziříčí, AN → Radostín nad Oslavou 18:53 | 104: Velké Meziříčí, AN 18:12, +0 |
| 18:15 Velké Meziříčí, Mostiště, nemocnice → Velké Meziříčí, AN 18:27 | 104 Olší: Velké Meziříčí, Olší nad Oslavou 18:10, +0 |

Slots no real trip of the line is nearest to: 104 Radostín nad Oslavou 19:03.

### 106 – 841106

Hourly at :35 with two gaps. Four rows with one value each, because the road forks: Oslava with the mill (from town 13:32, 16:35, 18:35, back 13:00, 15:00, 16:02) and the straight road by Tasov, domky (12:32, 14:32, 15:35, back 14:02, 17:02). Even hours by Oslava both ways, odd hours straight and on to Lhotka: three of the five real trips back have their own road. A pair of rows to Lhotka every 60 would leave Tasov, domky with no bus.

Buses 2 → 1. **106** every 120, 1 bus: Velké Meziříčí, Zámecké schody 12:35 14:35 16:35 18:35 → Tasov (25 min); Tasov 13:02 15:02 17:02 19:02 → Velké Meziříčí, Zámecké schody (25 min); Velké Meziříčí, Zámecké schody 13:35 15:35 17:35 19:35 → Ruda, Lhotka (26 min); Ruda, Lhotka 12:02 14:02 16:02 18:02 → Velké Meziříčí, Zámecké schody (26 min).

| Real trip | Now |
|---|---|
| 12:32 Velké Meziříčí, Oslavická škola → Tasov 12:58 | 106: Velké Meziříčí, Zámecké schody 12:35, +0 |
| 13:00 Tasov → Velké Meziříčí, Oslavická škola 13:27 | 106: Tasov 13:02, +2, ends on the way |
| 13:32 Velké Meziříčí, Oslavická škola → Tasov 14:00 | 106: Velké Meziříčí, Zámecké schody 13:35, +0 |
| 14:02 Tasov → Velké Meziříčí, Oslavická škola 14:27 | 106: Ruda, Lhotka 14:02, +12, ends on the way |
| 14:32 Velké Meziříčí, Oslavická škola → Tasov 14:58 | 106: Velké Meziříčí, Zámecké schody 14:35, +0 |
| 15:00 Tasov → Velké Meziříčí, Zámecké schody 15:25 | 106: Tasov 15:02, +2 |
| 15:35 Velké Meziříčí, Zámecké schody → Ruda, Lhotka 16:01 | 106: Velké Meziříčí, Zámecké schody 15:35, +0 |
| 16:02 Ruda, Lhotka → Velké Meziříčí, Zámecké schody 16:30 | 106: Ruda, Lhotka 16:02, +0 |
| 16:35 Velké Meziříčí, Zámecké schody → Tasov 17:00 | 106: Velké Meziříčí, Zámecké schody 16:35, +0 |
| 17:02 Tasov → Velké Meziříčí, Zámecké schody 17:25 | 106: Tasov 17:02, +0 |
| 18:35 Velké Meziříčí, Zámecké schody → Tasov 19:00 | 106: Velké Meziříčí, Zámecké schody 18:35, +0 |

Slots no real trip of the line is nearest to: 106 Ruda, Lhotka 12:02, 106 Ruda, Lhotka 18:02, 106 Tasov 19:02, 106 Velké Meziříčí, Zámecké schody 17:35, 106 Velké Meziříčí, Zámecké schody 19:35.

### 107 – 841107

Four each way. Every 120 has 14:05, 16:05, 18:05 exactly and :17 for :19 at Měřín (the real bus turns at Velké Meziříčí in 0 minutes, 16:05 / 16:05). The other two trips, 14:05 from Měřín and 15:05 back, are a real peak bus on a road of its own (GP, turn-off to Nová Zhoř). Nová Zhoř itself has one bus on a workday, 7:33; the 15:05 runs by it on the road of the 6:45, 6 minutes longer.

Buses 3 → 2. **107** every 120, 1 bus: Velké Meziříčí, AN 12:05 14:05 16:05 18:05 → Měřín, nám. (46 min); Měřín, nám. 13:17 15:17 17:17 19:17 → Velké Meziříčí, AN (46 min). **107 Nová Zhoř** every 480, 1 bus: Měřín, nám. 14:05 → Velké Meziříčí, AN (30 min); Velké Meziříčí, AN 15:05 → Měřín, nám. (50 min).

| Real trip | Now |
|---|---|
| 13:19 Měřín, nám. → Velké Meziříčí, AN 14:05 | 107: Měřín, nám. 13:17, -2 |
| 14:05 Velké Meziříčí, AN → Měřín, nám. 14:51 | 107: Velké Meziříčí, AN 14:05, +0 |
| 14:05 Měřín, nám. → Velké Meziříčí, Novosady 14:32 | 107 Nová Zhoř: Měřín, nám. 14:05, +0 |
| 15:05 Velké Meziříčí, AN → Měřín, nám. 15:49 | 107 Nová Zhoř: Velké Meziříčí, AN 15:05, +0 |
| 15:19 Měřín, nám. → Velké Meziříčí, AN 16:05 | 107: Měřín, nám. 15:17, -2 |
| 16:05 Velké Meziříčí, AN → Měřín, nám. 16:51 | 107: Velké Meziříčí, AN 16:05, +0 |
| 17:19 Měřín, nám. → Velké Meziříčí, AN 18:02 | 107: Měřín, nám. 17:17, -2 |
| 18:05 Velké Meziříčí, AN → Měřín, nám. 18:45 | 107: Velké Meziříčí, AN 18:05, +0 |

Slots no real trip of the line is nearest to: 107 Měřín, nám. 19:17, 107 Velké Meziříčí, AN 12:05.

### 108 – 841108

Five rounds: by Lavičky first 14:15, 16:15, 18:15, by Svařenov first 13:18, 15:15. The real minutes keep an interval of 120 in each direction: two rows, one value each, 1 bus; three rounds more than really.

Buses 1 → 1. **108** every 120, 1 bus: Velké Meziříčí, AN 12:15 14:15 16:15 18:15 → Velké Meziříčí, AN (39 min); Velké Meziříčí, AN 13:15 15:15 17:15 19:15 → Velké Meziříčí, AN (33 min).

| Real trip | Now |
|---|---|
| 13:18 Velké Meziříčí, Novosady → Velké Meziříčí, AN 13:44 | 108: Velké Meziříčí, AN 13:15, +0 |
| 14:15 Velké Meziříčí, AN → Velké Meziříčí, AN 14:54 | 108: Velké Meziříčí, AN 14:15, +0 |
| 15:15 Velké Meziříčí, AN → Velké Meziříčí, AN 15:48 | 108: Velké Meziříčí, AN 15:15, +0 |
| 16:15 Velké Meziříčí, AN → Velké Meziříčí, AN 16:48 | 108: Velké Meziříčí, AN 16:15, +0 |
| 18:15 Velké Meziříčí, AN → Velké Meziříčí, AN 18:44 | 108: Velké Meziříčí, AN 18:15, +0 |

Slots no real trip of the line is nearest to: 108 Velké Meziříčí, AN 12:15, 108 Velké Meziříčí, AN 17:15, 108 Velké Meziříčí, AN 19:15.

### 109 – 841109, 844109

Two rounds in each direction, exact. Two files of 841109 are valid on the day; the one without the 7:11 is read, because the 7:11 is a trip of 844109 too.

Buses 1 → 1. **109** every 480, 1 bus: Měřín, nám. 13:20 15:23 → Měřín, nám. (29 min); Měřín, nám. 14:52 16:47 → Měřín, nám. (23 min).

| Real trip | Now |
|---|---|
| 13:20 Měřín, nám. → Měřín, nám. 13:49 | 109: Měřín, nám. 13:20, +0 |
| 14:52 Měřín, nám. → Měřín, nám. 15:15 | 109: Měřín, nám. 14:52, +0 |
| 15:23 Měřín, nám. → Měřín, nám. 15:52 | 109: Měřín, nám. 15:23, +0 |
| 16:47 Měřín, nám. → Měřín, nám. 17:10 | 109: Měřín, nám. 16:47, +0 |

### 113 – 841113

At Osová Bítýška 4 / 4. Every 90 from Zámecké schody at :07 / :37 hits 11:37, 13:07, 16:07 and 17:37 exactly and the 14:42 by 5 minutes; every 120 would be up to 65 minutes off with the same 2 buses. The whole road Baliny – Křoví is that of the 14:31 and the 15:36.

Buses 2 → 2. **113** every 90, 2 buses: Baliny 12:56 14:26 15:56 17:26 18:56 → Křoví, II (61 min); Křoví, II 12:31 14:01 15:31 17:01 18:31 → Baliny (64 min).

| Real trip | Now |
|---|---|
| 12:47 Osová Bítýška, u kostela → Velké Meziříčí, Novosady 13:14 | 113: Křoví, II 12:31, +0 |
| 13:05 Velké Meziříčí, Oslavická škola → Křoví, II 13:57 | 113: Baliny 12:56, +0 |
| 14:00 Velké Meziříčí, AN → Baliny 14:28 | 113: Křoví, II 14:01, +41 |
| 14:01 Křoví, II → Velké Meziříčí, Zámecké schody 14:45 | 113: Křoví, II 14:01, +0 |
| 14:31 Baliny → Křoví, II 15:32 | 113: Baliny 14:26, -5 |
| 15:36 Křoví, II → Baliny 16:40 | 113: Křoví, II 15:31, -5 |
| 16:07 Velké Meziříčí, Zámecké schody → Osová Bítýška, u kostela 16:35 | 113: Baliny 15:56, +0 |
| 16:41 Baliny → Velké Meziříčí, AN 16:56 | 113: Baliny 15:56, -45, ends on the way |
| 16:47 Osová Bítýška, u kostela → Velké Meziříčí, Zámecké schody 17:15 | 113: Křoví, II 17:01, +30 |
| 17:37 Velké Meziříčí, Zámecké schody → Osová Bítýška, u kostela 18:05 | 113: Baliny 17:26, +0 |

Slots no real trip of the line is nearest to: 113 Baliny 18:56, 113 Křoví, II 18:31.

### 460 – 841460

Hourly from both ends, eight real each way without the fast ones, two of them out and one back by Trnava. Two lines every 120 with 1 bus each instead of one every 60 with 2: no bus more, and Trnava keeps its direct buses. Out and back by Trnava in odd hours, because 105 (Třebíčsko) has Trnava at the minutes of the even ones and leaves the gaps the real 17:37 and 17:38 fill. The two fast buses from Třebíč (13:20, 14:20) fit only every 60, which would type eight for two: named (rule 6).

Buses 2 → 2. **460** every 120, 1 bus: Velké Meziříčí, AN 12:37 14:37 16:37 18:37 → Třebíč, AN (42 min); Třebíč, AN 13:38 15:38 17:38 19:38 → Velké Meziříčí, AN (46 min). **460 Trnava** every 120, 1 bus: Velké Meziříčí, AN 13:37 15:37 17:37 19:37 → Třebíč, AN (46 min); Třebíč, AN 12:38 14:38 16:38 18:38 → Velké Meziříčí, AN (42 min).

| Real trip | Now |
|---|---|
| 12:37 Velké Meziříčí, AN → Třebíč, AN 13:19 | 460: Velké Meziříčí, AN 12:37, +0 |
| 12:38 Třebíč, AN → Velké Meziříčí, AN 13:24 | 460 Trnava: Třebíč, AN 12:38, +0 |
| 13:20 Třebíč, AN → Velké Meziříčí, AN 13:54 | 460: Třebíč, AN 13:38, +18 |
| 13:37 Velké Meziříčí, AN → Třebíč, AN 14:19 | 460 Trnava: Velké Meziříčí, AN 13:37, +0 |
| 13:38 Třebíč, AN → Velké Meziříčí, AN 14:20 | 460: Třebíč, AN 13:38, +0 |
| 14:20 Třebíč, AN → Velké Meziříčí, AN 14:54 | 460 Trnava: Třebíč, AN 14:38, +18 |
| 14:37 Velké Meziříčí, AN → Třebíč, AN 15:23 | 460: Velké Meziříčí, AN 14:37, +0 |
| 14:38 Třebíč, AN → Velké Meziříčí, AN 15:20 | 460 Trnava: Třebíč, AN 14:38, +0 |
| 15:37 Velké Meziříčí, AN → Třebíč, AN 16:19 | 460 Trnava: Velké Meziříčí, AN 15:37, +0 |
| 15:38 Třebíč, AN → Velké Meziříčí, AN 16:20 | 460: Třebíč, AN 15:38, +0 |
| 16:37 Velké Meziříčí, AN → Třebíč, AN 17:19 | 460: Velké Meziříčí, AN 16:37, +0 |
| 16:38 Třebíč, AN → Velké Meziříčí, AN 17:20 | 460 Trnava: Třebíč, AN 16:38, +0 |
| 17:37 Velké Meziříčí, AN → Třebíč, AN 18:23 | 460 Trnava: Velké Meziříčí, AN 17:37, +0 |
| 17:38 Třebíč, AN → Velké Meziříčí, AN 18:24 | 460: Třebíč, AN 17:38, +0 |
| 18:37 Velké Meziříčí, AN → Třebíč, AN 19:19 | 460: Velké Meziříčí, AN 18:37, +0 |
| 18:38 Třebíč, AN → Velké Meziříčí, AN 19:20 | 460 Trnava: Třebíč, AN 18:38, +0 |

Slots no real trip of the line is nearest to: 460 Třebíč, AN 19:38, 460 Trnava Velké Meziříčí, AN 19:37.

### 115 – 841115

To and from Bystřice three each way, exact, 2 buses with the 14:20 for the 14:13 (3 without). The short trips (12:47 from Křižanov, 19:48 to it) and the school trip 14:13 – 14:48 / 14:50 are one line to and from Dobrá Voda with 1 bus. Without the join to 103, one road for all trips each way: that of the 12:48 (Rožná, Diamo, Výrobní, Křižanov, railway station) and of the 14:13 (Moravecké Janovice, Výrobní), the slowest ones.

Buses 2 → 3. **115** every 480, 2 buses: Velké Meziříčí, AN 12:48 14:48 16:48 → Bystřice nad Pernštejnem, AN (90 min); Bystřice nad Pernštejnem, AN 12:15 14:20 17:01 → Velké Meziříčí, AN (90 min). **115 Dobrá Voda** every 480, 1 bus: Velké Meziříčí, AN 14:13 19:48 → Dobrá Voda (okres Žďár nad Sázavou) (35 min); Dobrá Voda (okres Žďár nad Sázavou) 12:41 14:50 → Velké Meziříčí, AN (29 min).

| Real trip | Now |
|---|---|
| 12:15 Bystřice nad Pernštejnem, AN → Velké Meziříčí, AN 13:43 | 115: Bystřice nad Pernštejnem, AN 12:15, +0 |
| 12:47 Křižanov, nám. → Velké Meziříčí, Novosady 13:07 | 115 Dobrá Voda: Dobrá Voda (okres Žďár nad Sázavou) 12:41, +0 |
| 12:48 Velké Meziříčí, AN → Bystřice nad Pernštejnem, AN 14:18 | 115: Velké Meziříčí, AN 12:48, +0 |
| 14:13 Velké Meziříčí, AN → Dobrá Voda (okres Žďár nad Sázavou) 14:48 | 115 Dobrá Voda: Velké Meziříčí, AN 14:13, +0 |
| 14:13 Bystřice nad Pernštejnem, AN → Velké Meziříčí, AN 15:43 | 115: Bystřice nad Pernštejnem, AN 14:20, +7 |
| 14:48 Velké Meziříčí, AN → Bystřice nad Pernštejnem, AN 16:15 | 115: Velké Meziříčí, AN 14:48, +0 |
| 14:50 Dobrá Voda (okres Žďár nad Sázavou) → Křižanov, nám. 14:56 | 115 Dobrá Voda: Dobrá Voda (okres Žďár nad Sázavou) 14:50, +0 |
| 16:48 Velké Meziříčí, AN → Bystřice nad Pernštejnem, AN 18:03 | 115: Velké Meziříčí, AN 16:48, +0 |
| 17:01 Bystřice nad Pernštejnem, AN → Velké Meziříčí, AN 18:25 | 115: Bystřice nad Pernštejnem, AN 17:01, +0 |
| 19:48 Velké Meziříčí, AN → Křižanov, nám. 20:11 | 115 Dobrá Voda: Velké Meziříčí, AN 19:48, +0 |

### 111 – 841111

From Velká Bíteš 13:12, 14:32, 17:12, to it 13:23 and 15:23 from Sviny. 13:12 and 17:12 are an interval of 240; the real bus of the 13:12 goes back as 112 at 13:54, so the pair is one line of two timed rows (apart each half would come back empty). It turns at the railway station, so that the run-on 17:47 / 17:48 as 116 is there. The sheet has no 111 line of its own left.

Buses 0 → 1. **111 + 112** every 240, 1 bus: Velká Bíteš, nám. 13:12 17:12 → Křižanov, nám. (38 min); Křižanov, žst 13:57 17:57 → Velká Bíteš, nám. (49 min).

| Real trip | Now |
|---|---|
| 13:12 Velká Bíteš, nám. → Křižanov, škola 13:52 | 111 + 112: Velká Bíteš, nám. 13:12, +0, ends on the way |
| 13:16 Křižanov, škola → Sviny 13:22 | left off |
| 13:23 Sviny → Velká Bíteš, průmyslová zóna Košíkov 14:14 | 112 + 111 Sviny: Sviny 13:23, +0 |
| 14:15 Velká Bíteš, průmyslová zóna Košíkov → Sviny 15:22 | 112 + 111 Sviny: Velká Bíteš, průmyslová zóna Košíkov 14:15, +0 |
| 15:23 Sviny → Velká Bíteš, nám. 16:10 | 112 + 111 Sviny: Sviny 15:23, +0 |
| 17:12 Velká Bíteš, nám. → Křižanov, nám. 17:47 | 111 + 112: Velká Bíteš, nám. 17:12, +0 |

### 112 – 841112

From Velká Bíteš four (12:17, 14:42, 16:12, 18:12), back two and one as far as Vidonín. All exact and each on its own road: by Březské 16:12 and 18:12, by Osová Bítýška 12:17 and 14:42. The 14:42 on the line of the other two would take the same 2 buses, but leave the road Osová Bítýška – Vidonín with one bus of two. 112 + 111 Sviny is the real chain of one bus, five rows, four of them timed.

Buses 3 → 3. **112** every 480, 1 bus: Velká Bíteš, nám. 16:12 18:12 → Křižanov, žst (56 min); Křižanov, žst 15:06 17:10 → Velká Bíteš, nám. (55 min). **112 Osová Bítýška** every 480, 1 bus: Velká Bíteš, nám. 14:42 → Křižanov, žst (58 min); Křižanov, žst 19:10 → Velká Bíteš, nám. (55 min). **112 + 111 Sviny** every 480, 1 bus: Velká Bíteš, nám. 12:17 → Křižanov, škola (58 min); Sviny 13:23 → Velká Bíteš, průmyslová zóna Košíkov (51 min); Velká Bíteš, průmyslová zóna Košíkov 14:15 → Sviny (67 min); Sviny 15:23 → Velká Bíteš, nám. (47 min).

| Real trip | Now |
|---|---|
| 12:17 Velká Bíteš, nám. → Křižanov, škola 13:15 | 112 + 111 Sviny: Velká Bíteš, nám. 12:17, +0 |
| 13:54 Křižanov, škola → Velká Bíteš, nám. 14:37 | 111 + 112: Křižanov, žst 13:57, +9 |
| 14:42 Velká Bíteš, nám. → Křižanov, nám. 15:35 | 112 Osová Bítýška: Velká Bíteš, nám. 14:42, +0 |
| 15:06 Křižanov, žst → Velká Bíteš, nám. 16:01 | 112: Křižanov, žst 15:06, +0 |
| 16:12 Velká Bíteš, nám. → Milešín 16:53 | 112: Velká Bíteš, nám. 16:12, +0 |
| 17:10 Křižanov, žst → Vidonín 17:35 | 112: Křižanov, žst 17:10, +0 |
| 18:12 Velká Bíteš, nám. → Milešín 18:53 | 112: Velká Bíteš, nám. 18:12, +0 |

Slots no real trip of the line is nearest to: 112 Osová Bítýška Křižanov, žst 19:10.

### 116 – 841116, 842116

From Křižanov five (12:30, 13:30, 15:35, 16:30, 18:12), back five with the one that passes Ostrov at 12:02. Three ends, three plain lines, each trip to its real end or beyond; 3 buses where really 2 run. The 12:02 from Ostrov costs no bus. The shuttles to the railway station: from náměstí seven buses of 111, 112 and 115 for six real ones; the 16:06 from the station would have had none within an hour, so 116 Ostrov starts and ends at the station (16:24), no bus and no row more.

Buses 2 → 3. **116** every 480, 1 bus: Křižanov, nám. 12:30 13:32 18:12 → Bory, Cyrilov (28 min); Bory, Cyrilov 12:59 14:01 18:42 → Křižanov, nám. (31 min). **116 Ostrov** every 480, 1 bus: Křižanov, žst 16:24 19:29 → Ostrov nad Oslavou (29 min); Ostrov nad Oslavou 12:02 16:57 → Křižanov, žst (28 min). **116 Žďár** every 480, 1 bus: Žďár nad Sázavou, Strojírenská ŽĎAS 14:17 → Bory, Horní Bory (32 min); Bory, Horní Bory 15:03 → Křižanov, nám. (27 min); Křižanov, nám. 15:35 → Žďár nad Sázavou, AN (36 min).

| Real trip | Now |
|---|---|
| 12:06 Křižanov, žst → Křižanov, nám. 12:11 | left off |
| 12:30 Křižanov, nám. → Bory, Horní Bory 12:54 | 116: Křižanov, nám. 12:30, +0 |
| 12:58 Bory, Horní Bory → Křižanov, nám. 13:25 | 116: Bory, Cyrilov 12:59, +5 |
| 13:30 Křižanov, nám. → Bory, Cyrilov 13:58 | 116: Křižanov, nám. 13:32, +2 |
| 13:59 Bory, Cyrilov → Křižanov, nám. 14:30 | 116: Bory, Cyrilov 14:01, +2 |
| 14:17 Žďár nad Sázavou, Strojírenská ŽĎAS → Bory, Horní Bory 14:49 | 116 Žďár: Žďár nad Sázavou, Strojírenská ŽĎAS 14:17, +0 |
| 14:48 Křižanov, nám. → Křižanov, žst 14:53 | left off |
| 15:03 Bory, Horní Bory → Křižanov, nám. 15:30 | 116 Žďár: Bory, Horní Bory 15:03, +0 |
| 15:35 Křižanov, nám. → Žďár nad Sázavou, AN 16:11 | 116 Žďár: Křižanov, nám. 15:35, +0 |
| 15:48 Křižanov, nám. → Křižanov, žst 15:53 | left off |
| 16:06 Křižanov, žst → Křižanov, nám. 16:11 | 116 Ostrov: Křižanov, žst 16:24, +18 |
| 16:30 Křižanov, nám. → Ostrov nad Oslavou 16:53 | 116 Ostrov: Křižanov, žst 16:24, -1 |
| 16:48 Křižanov, nám. → Křižanov, žst 16:53 | 116 Ostrov: Ostrov nad Oslavou 16:57, +32 |
| 16:57 Ostrov nad Oslavou → Křižanov, nám. 17:20 | 116 Ostrov: Ostrov nad Oslavou 16:57, +0 |
| 17:48 Křižanov, nám. → Křižanov, žst 17:53 | 116 Ostrov: Ostrov nad Oslavou 16:57, -28 |
| 18:06 Křižanov, žst → Rousměrov 18:29 | 116: Křižanov, nám. 18:12, +0 |

Slots no real trip of the line is nearest to: 116 Bory, Cyrilov 18:42, 116 Ostrov Křižanov, žst 19:29.

### 124 – 841124, 849124

Six each way at Štěpánov, hourly at :02; to Olešnice every two hours as 849124. The odd-hour bus is the run-on to 122. It comes back as 121 at 14:09, the real trip; without it the round would close empty.

Buses 2 → 2. **124** every 120, 1 bus: Bystřice nad Pernštejnem, AN 12:02 14:02 16:02 18:02 → Olešnice, nám. (51 min); Olešnice, nám. 13:13 15:13 17:13 19:13 → Bystřice nad Pernštejnem, AN (45 min). **124 + 122** every 120, 1 bus: Bystřice nad Pernštejnem, AN 13:02 15:02 17:02 19:02 → Prosetín (23 min); Prosetín 13:26 15:26 17:26 19:26 → Štěpánov nad Svratkou, škola (10 min); Štěpánov nad Svratkou, škola 13:43 15:43 17:43 19:43 → Nedvědice, žst (20 min); Nedvědice, žst 12:09 14:09 16:09 18:09 → Bystřice nad Pernštejnem, AN (31 min).

| Real trip | Now |
|---|---|
| 12:02 Bystřice nad Pernštejnem, AN → Prosetín 12:40 | 124: Bystřice nad Pernštejnem, AN 12:02, +0 |
| 12:42 Prosetín → Olešnice, nám. 12:53 | 124: Bystřice nad Pernštejnem, AN 12:02, +0 |
| 13:02 Bystřice nad Pernštejnem, AN → Prosetín 13:25 | 124 + 122: Bystřice nad Pernštejnem, AN 13:02, +0 |
| 13:13 Olešnice, nám. → Prosetín 13:22 | 124: Olešnice, nám. 13:13, +0 |
| 13:23 Prosetín → Bystřice nad Pernštejnem, AN 13:58 | 124: Olešnice, nám. 13:13, -1 |
| 13:26 Prosetín → Štěpánov nad Svratkou, škola 13:36 | 124 + 122: Prosetín 13:26, +0 |
| 14:02 Bystřice nad Pernštejnem, AN → Prosetín 14:40 | 124: Bystřice nad Pernštejnem, AN 14:02, +0 |
| 14:42 Prosetín → Olešnice, nám. 14:53 | 124: Bystřice nad Pernštejnem, AN 14:02, +0 |
| 15:02 Bystřice nad Pernštejnem, AN → Prosetín 15:25 | 124 + 122: Bystřice nad Pernštejnem, AN 15:02, +0 |
| 15:13 Olešnice, nám. → Prosetín 15:22 | 124: Olešnice, nám. 15:13, +0 |
| 15:23 Prosetín → Bystřice nad Pernštejnem, AN 15:50 | 124: Olešnice, nám. 15:13, -1 |
| 15:26 Prosetín → Štěpánov nad Svratkou, škola 15:36 | 124 + 122: Prosetín 15:26, +0 |
| 16:02 Bystřice nad Pernštejnem, AN → Prosetín 16:40 | 124: Bystřice nad Pernštejnem, AN 16:02, +0 |
| 16:42 Prosetín → Olešnice, nám. 16:53 | 124: Bystřice nad Pernštejnem, AN 16:02, +0 |
| 17:17 Olešnice, nám. → Prosetín 17:26 | 124: Olešnice, nám. 17:13, -4 |
| 17:27 Prosetín → Bystřice nad Pernštejnem, AN 17:50 | 124 + 122: Prosetín 17:26, -1, ends on the way |
| 18:07 Bystřice nad Pernštejnem, AN → Prosetín 18:32 | 124: Bystřice nad Pernštejnem, AN 18:02, -5 |

Slots no real trip of the line is nearest to: 124 Olešnice, nám. 19:13, 124 + 122 Bystřice nad Pernštejnem, AN 17:02, 124 + 122 Bystřice nad Pernštejnem, AN 19:02, 124 + 122 Prosetín 19:26.

### 122 – 841122

From Nedvědice six (12:05 – 16:05, 18:05), to it four from Vír; two each way go on to Dalečín. Two lines every 120, 1 bus each, give the hour at :05 and at Vír :17 / :30 (real 12:17, 14:12, 17:21, 19:25). The real 12:05 takes 68 minutes to Dalečín because it stands at Vír from 12:39 to 12:50; the row has the 57 minutes without that wait. A line of the real minutes from Dalečín needs one bus more.

Buses 1 → 2. **122** every 120, 1 bus: Nedvědice, žst 13:05 15:05 17:05 19:05 → Vír, rozc. k Dalečínu (34 min); Vír, rozc. k Dalečínu 12:17 14:17 16:17 18:17 → Nedvědice, žst (32 min). **122 Dalečín** every 120, 1 bus: Nedvědice, žst 12:05 14:05 16:05 18:05 → Dalečín, náves (57 min); Dalečín, náves 13:07 15:07 17:07 19:07 → Nedvědice, žst (55 min).

| Real trip | Now |
|---|---|
| 12:05 Nedvědice, žst → Dalečín, náves 13:13 | 122 Dalečín: Nedvědice, žst 12:05, +0 |
| 12:17 Vír, rozc. k Dalečínu → Nedvědice, žst 12:48 | 122: Vír, rozc. k Dalečínu 12:17, +0 |
| 13:05 Nedvědice, žst → Vír, rozc. k Dalečínu 13:39 | 122: Nedvědice, žst 13:05, +0 |
| 13:38 Dalečín, náves → Vír, rozc. k Dalečínu 14:01 | 122 Dalečín: Dalečín, náves 13:07, -31 |
| 13:43 Štěpánov nad Svratkou, škola → Nedvědice, žst 14:03 | 124 + 122: Štěpánov nad Svratkou, škola 13:43, +0 |
| 14:05 Nedvědice, žst → Dalečín, náves 15:13 | 122 Dalečín: Nedvědice, žst 14:05, +0 |
| 14:12 Vír, rozc. k Dalečínu → Nedvědice, žst 14:43 | 122: Vír, rozc. k Dalečínu 14:17, +5 |
| 15:05 Nedvědice, žst → Vír, rozc. k Dalečínu 15:39 | 122: Nedvědice, žst 15:05, +0 |
| 15:33 Dalečín, náves → Vír, rozc. k Dalečínu 15:56 | 122 Dalečín: Dalečín, náves 15:07, -26 |
| 15:43 Štěpánov nad Svratkou, škola → Nedvědice, žst 16:03 | 124 + 122: Štěpánov nad Svratkou, škola 15:43, +0 |
| 16:05 Nedvědice, žst → Vír, rozc. k Dalečínu 16:39 | 122 Dalečín: Nedvědice, žst 16:05, +0 |
| 17:21 Vír, rozc. k Dalečínu → Nedvědice, žst 17:53 | 122 Dalečín: Dalečín, náves 17:07, +9 |
| 18:05 Nedvědice, žst → Vír, rozc. k Dalečínu 18:35 | 122 Dalečín: Nedvědice, žst 18:05, +0 |
| 19:25 Vír, rozc. k Dalečínu → Nedvědice, žst 19:53 | 122 Dalečín: Dalečín, náves 19:07, +5 |

Slots no real trip of the line is nearest to: 122 Nedvědice, žst 17:05, 122 Nedvědice, žst 19:05, 122 Vír, rozc. k Dalečínu 16:17, 122 Vír, rozc. k Dalečínu 18:17.

### 121 – 841121

Four trips. The 14:09 to Bystřice is on 124 + 122, the 15:36 to Rožná on 125 + 121, which runs on to Bystřice and comes back at 14:06 for the real 13:50 and 15:50.

Buses 0 → 0. 

| Real trip | Now |
|---|---|
| 13:50 Bystřice nad Pernštejnem, AN → Nedvědice, žst 14:17 | 125 + 121: Bystřice nad Pernštejnem, AN 14:06, +16 |
| 14:09 Nedvědice, žst → Bystřice nad Pernštejnem, AN 14:40 | 124 + 122: Nedvědice, žst 14:09, +0 |
| 15:36 Nedvědice, u zdravotního střediska → Rožná, žst 15:49 | 124 + 122: Nedvědice, žst 16:09, +36 |
| 15:50 Rožná, žst → Nedvědice, žst 16:04 | 125 + 121: Bystřice nad Pernštejnem, AN 16:06, +30 |

### 123 – 841123

Two each way, exact.

Buses 1 → 1. **123** every 480, 1 bus: Nedvědice, žst 14:20 16:05 → Skorotice (16 min); Skorotice 14:37 16:22 → Nedvědice, žst (6 min).

| Real trip | Now |
|---|---|
| 14:20 Nedvědice, žst → Skorotice 14:36 | 123: Nedvědice, žst 14:20, +0 |
| 14:37 Skorotice → Nedvědice, žst 14:43 | 123: Skorotice 14:37, +0 |
| 16:05 Nedvědice, žst → Skorotice 16:21 | 123: Nedvědice, žst 16:05, +0 |
| 16:22 Skorotice → Nedvědice, žst 16:28 | 123: Skorotice 16:22, +0 |

### 125 – 841125

Three out (:05), two back. Every 120 keeps all three and the 15:22 with its run-on as 121 (15:36). The bus has an hour until its next trip, so it runs on from Rožná to Bystřice and back: Věžná and Jabloňov keep their two buses from Bystřice (16 minutes after the 13:50) with no bus and no row more.

Buses 1 → 1. **125 + 121** every 120, 1 bus: Nedvědice, žst 13:05 15:05 17:05 19:05 → Sejřek, Bor (16 min); Sejřek, Bor 13:22 15:22 17:22 19:22 → Nedvědice, u zdravotního střediska (13 min); Bystřice nad Pernštejnem, AN 12:06 14:06 16:06 18:06 → Nedvědice, žst (27 min).

| Real trip | Now |
|---|---|
| 13:05 Nedvědice, žst → Sejřek, Bor 13:21 | 125 + 121: Nedvědice, žst 13:05, +0 |
| 13:37 Sejřek, Bor → Nedvědice, žst 13:53 | 125 + 121: Sejřek, Bor 13:22, -15, ends on the way |
| 15:05 Nedvědice, žst → Sejřek, Bor 15:21 | 125 + 121: Nedvědice, žst 15:05, +0 |
| 15:22 Sejřek, Bor → Nedvědice, u zdravotního střediska 15:35 | 125 + 121: Sejřek, Bor 15:22, +0 |
| 17:05 Nedvědice, žst → Sejřek, Bor 17:21 | 125 + 121: Nedvědice, žst 17:05, +0 |

Slots no real trip of the line is nearest to: 125 + 121 Nedvědice, žst 19:05, 125 + 121 Sejřek, Bor 17:22, 125 + 121 Sejřek, Bor 19:22.

### 126 – 841126

Hourly at :05, six real out, four back. By the straight road to Radkov every 120, by Bukov to Moravec every 120, 1 bus each. By Bukov the 13:05 and 15:05 are real; the 18:05 falls on the straight road, because its own minute would send two buses out together.

Buses 2 → 2. **126** every 120, 1 bus: Bystřice nad Pernštejnem, AN 12:05 14:05 16:05 18:05 → Radkov (okres Žďár nad Sázavou) (47 min); Radkov (okres Žďár nad Sázavou) 13:06 15:06 17:06 19:06 → Bystřice nad Pernštejnem, AN (49 min). **126 Moravec** every 120, 1 bus: Bystřice nad Pernštejnem, AN 13:05 15:05 17:05 19:05 → Moravec (45 min); Moravec 13:54 15:54 17:54 19:54 → Bystřice nad Pernštejnem, AN (56 min).

| Real trip | Now |
|---|---|
| 12:05 Bystřice nad Pernštejnem, AN → Radkov (okres Žďár nad Sázavou) 12:52 | 126: Bystřice nad Pernštejnem, AN 12:05, +0 |
| 13:05 Bystřice nad Pernštejnem, AN → Strážek 13:43 | 126 Moravec: Bystřice nad Pernštejnem, AN 13:05, +0 |
| 13:06 Radkov (okres Žďár nad Sázavou) → Bystřice nad Pernštejnem, AN 13:55 | 126: Radkov (okres Žďár nad Sázavou) 13:06, +0 |
| 14:01 Strážek → Bystřice nad Pernštejnem, AN 14:50 | 126 Moravec: Moravec 13:54, +0 |
| 14:05 Bystřice nad Pernštejnem, AN → Radkov (okres Žďár nad Sázavou) 14:52 | 126: Bystřice nad Pernštejnem, AN 14:05, +0 |
| 15:05 Bystřice nad Pernštejnem, AN → Moravec 15:50 | 126 Moravec: Bystřice nad Pernštejnem, AN 15:05, +0 |
| 15:06 Radkov (okres Žďár nad Sázavou) → Bystřice nad Pernštejnem, AN 15:55 | 126: Radkov (okres Žďár nad Sázavou) 15:06, +0 |
| 16:05 Bystřice nad Pernštejnem, AN → Radkov (okres Žďár nad Sázavou) 16:52 | 126: Bystřice nad Pernštejnem, AN 16:05, +0 |
| 16:19 Moravec → Strážek 16:35 | 126: Bystřice nad Pernštejnem, AN 16:05, +26, ends on the way |
| 17:06 Radkov (okres Žďár nad Sázavou) → Strážek 17:25 | 126: Radkov (okres Žďár nad Sázavou) 17:06, +0 |
| 18:05 Bystřice nad Pernštejnem, AN → Strážek 18:38 | 126: Bystřice nad Pernštejnem, AN 18:05, +0 |
| 18:39 Strážek → Bystřice nad Pernštejnem, AN 19:05 | 126 Moravec: Moravec 17:54, -38 |

Slots no real trip of the line is nearest to: 126 Radkov (okres Žďár nad Sázavou) 19:06, 126 Moravec Bystřice nad Pernštejnem, AN 17:05, 126 Moravec Bystřice nad Pernštejnem, AN 19:05, 126 Moravec Moravec 15:54, 126 Moravec Moravec 19:54.

### 127 – 841127

Three rounds exactly 90 minutes apart: every 90, 1 bus.

Buses 1 → 1. **127** every 90, 1 bus: Bystřice nad Pernštejnem, AN 13:05 14:35 16:05 17:35 19:05 → Bystřice nad Pernštejnem, AN (42 min).

| Real trip | Now |
|---|---|
| 13:05 Bystřice nad Pernštejnem, AN → Bystřice nad Pernštejnem, AN 13:47 | 127: Bystřice nad Pernštejnem, AN 13:05, +0 |
| 14:35 Bystřice nad Pernštejnem, AN → Bystřice nad Pernštejnem, AN 15:19 | 127: Bystřice nad Pernštejnem, AN 14:35, +0 |
| 16:05 Bystřice nad Pernštejnem, AN → Rozsochy, Kundratice 16:32 | 127: Bystřice nad Pernštejnem, AN 16:05, +0 |

Slots no real trip of the line is nearest to: 127 Bystřice nad Pernštejnem, AN 17:35, 127 Bystřice nad Pernštejnem, AN 19:05.

### 128 – 841128

Six out, five back, alternating Věcov and Vojtěchov: one bus, four rows with one value each every 120. Two lines would take 2 buses. From Věcov by Janovičky as the 12:32 (26 minutes), so the buses leave at :34, 2 minutes from the three real ones. The bus from Vojtěchov stands at Bystřice from :44 to :03, long enough for the railway station and back, as the real 13:46 / 13:50.

Buses 1 → 1. **128** every 120, 1 bus: Bystřice nad Pernštejnem, žst 13:55 15:55 17:55 19:55 → Věcov, Jimramovské Pavlovice (32 min); Věcov, Jimramovské Pavlovice 12:34 14:34 16:34 18:34 → Bystřice nad Pernštejnem, AN (26 min); Bystřice nad Pernštejnem, AN 13:03 15:03 17:03 19:03 → Lísek, Vojtěchov (18 min); Lísek, Vojtěchov 13:23 15:23 17:23 19:23 → Bystřice nad Pernštejnem, žst (27 min).

| Real trip | Now |
|---|---|
| 12:03 Bystřice nad Pernštejnem, AN → Věcov, Jimramovské Pavlovice 12:27 | 128: Bystřice nad Pernštejnem, žst 11:55, -1 |
| 12:32 Věcov, Jimramovské Pavlovice → Bystřice nad Pernštejnem, AN 12:58 | 128: Věcov, Jimramovské Pavlovice 12:34, +2 |
| 13:03 Bystřice nad Pernštejnem, AN → Lísek, Vojtěchov 13:21 | 128: Bystřice nad Pernštejnem, AN 13:03, +0 |
| 13:22 Lísek, Vojtěchov → Bystřice nad Pernštejnem, žst 13:46 | 128: Lísek, Vojtěchov 13:23, +1 |
| 13:50 Bystřice nad Pernštejnem, žst → Věcov, Jimramovské Pavlovice 14:27 | 128: Bystřice nad Pernštejnem, žst 13:55, +5 |
| 14:36 Věcov, Jimramovské Pavlovice → Bystřice nad Pernštejnem, AN 14:59 | 128: Věcov, Jimramovské Pavlovice 14:34, -2 |
| 15:03 Bystřice nad Pernštejnem, AN → Lísek, Vojtěchov 15:21 | 128: Bystřice nad Pernštejnem, AN 15:03, +0 |
| 15:23 Lísek, Vojtěchov → Bystřice nad Pernštejnem, gymnázium 15:48 | 128: Lísek, Vojtěchov 15:23, +0, ends on the way |
| 15:52 Bystřice nad Pernštejnem, gymnázium → Věcov, Jimramovské Pavlovice 16:27 | 128: Bystřice nad Pernštejnem, žst 15:55, +4 |
| 16:36 Věcov, Jimramovské Pavlovice → Bystřice nad Pernštejnem, AN 16:59 | 128: Věcov, Jimramovské Pavlovice 16:34, -2 |
| 18:03 Bystřice nad Pernštejnem, AN → Věcov, Jimramovské Pavlovice 18:27 | 128: Bystřice nad Pernštejnem, žst 17:55, -1 |

Slots no real trip of the line is nearest to: 128 Bystřice nad Pernštejnem, AN 17:03, 128 Bystřice nad Pernštejnem, AN 19:03, 128 Bystřice nad Pernštejnem, žst 19:55, 128 Lísek, Vojtěchov 17:23, 128 Lísek, Vojtěchov 19:23, 128 Věcov, Jimramovské Pavlovice 18:34.

### 129 – 841129

Six each way: every 60 with 2 buses, as two lines every 120, because the villages beside the road differ (Karasín from Bystřice 3, back 1; Velké Janovice 4 and 1). Each row is a real trip (13:04, 14:14, 12:02, 15:17); the 12:02 also calls at Novoměstská.

Buses 2 → 2. **129** every 120, 1 bus: Bystřice nad Pernštejnem, AN 13:04 15:04 17:04 19:04 → Jimramov, GAMA (45 min); Jimramov, GAMA 12:14 14:14 16:14 18:14 → Bystřice nad Pernštejnem, AN (41 min). **129 Velké Janovice** every 120, 1 bus: Bystřice nad Pernštejnem, AN 12:04 14:04 16:04 18:04 → Jimramov, obecní úřad (40 min); Jimramov, obecní úřad 13:17 15:17 17:17 19:17 → Bystřice nad Pernštejnem, AN (38 min).

| Real trip | Now |
|---|---|
| 12:02 Bystřice nad Pernštejnem, AN → Jimramov, GAMA 12:44 | 129 Velké Janovice: Bystřice nad Pernštejnem, AN 12:04, +2, ends on the way |
| 13:04 Bystřice nad Pernštejnem, AN → Jimramov, GAMA 13:49 | 129: Bystřice nad Pernštejnem, AN 13:04, +0 |
| 13:04 Jimramov, GAMA → Bystřice nad Pernštejnem, Výrobní 13:47 | 129 Velké Janovice: Jimramov, obecní úřad 13:17, +10, ends on the way |
| 14:14 Jimramov, GAMA → Bystřice nad Pernštejnem, AN 14:55 | 129: Jimramov, GAMA 14:14, +0 |
| 14:18 Bystřice nad Pernštejnem, Výrobní → Jimramov, obecní úřad 15:12 | 129 Velké Janovice: Bystřice nad Pernštejnem, AN 14:04, -28 |
| 15:04 Bystřice nad Pernštejnem, AN → Jimramov, obecní úřad 15:42 | 129: Bystřice nad Pernštejnem, AN 15:04, +0 |
| 15:17 Jimramov, obecní úřad → Bystřice nad Pernštejnem, AN 15:55 | 129 Velké Janovice: Jimramov, obecní úřad 15:17, +0 |
| 16:04 Bystřice nad Pernštejnem, AN → Jimramov, obecní úřad 16:42 | 129 Velké Janovice: Bystřice nad Pernštejnem, AN 16:04, +0 |
| 16:17 Jimramov, obecní úřad → Bystřice nad Pernštejnem, AN 16:43 | 129: Jimramov, GAMA 16:14, +0 |
| 17:17 Jimramov, obecní úřad → Bystřice nad Pernštejnem, AN 17:50 | 129 Velké Janovice: Jimramov, obecní úřad 17:17, +0 |
| 18:00 Bystřice nad Pernštejnem, AN → Jimramov, obecní úřad 18:35 | 129 Velké Janovice: Bystřice nad Pernštejnem, AN 18:04, +4 |
| 19:29 Jimramov, obecní úřad → Bystřice nad Pernštejnem, AN 20:02 | 129 Velké Janovice: Jimramov, obecní úřad 19:17, -12 |

Slots no real trip of the line is nearest to: 129 Bystřice nad Pernštejnem, AN 17:04, 129 Bystřice nad Pernštejnem, AN 19:04, 129 Jimramov, GAMA 12:14, 129 Jimramov, GAMA 18:14.

### 131 – 841131

To Rovečné six (three go on to Olešnice), from it five. Hourly at :33 out, 12:33 to 16:33 real. The bus to Rovečné runs every 120 with 132 in its wait: one bus for both, as really (13:12, 13:23, 13:35). It stands at Bystřice from :01 to :33, long enough for Výrobní and back. To Olešnice every 120 with 1 bus (42 + 43 minutes); from there :30 in even hours, the middle between the real 14:45 and 16:15, which also gives Rovečné a bus at 12:50 for the real 12:30.

Buses 2 → 2. **131 + 132** every 120, 1 bus: Bystřice nad Pernštejnem, Výrobní 12:23 14:23 16:23 18:23 → Rovečné (36 min); Rovečné 13:12 15:12 17:12 19:12 → Věstín, Bolešín (9 min); Věstín, Bolešín 13:23 15:23 17:23 19:23 → Rovečné (10 min); Rovečné 13:35 15:35 17:35 19:35 → Bystřice nad Pernštejnem, Výrobní (35 min). **131 Olešnice** every 120, 1 bus: Bystřice nad Pernštejnem, AN 13:33 15:33 17:33 19:33 → Olešnice, nám. (42 min); Olešnice, nám. 12:30 14:30 16:30 18:30 → Bystřice nad Pernštejnem, AN (43 min).

| Real trip | Now |
|---|---|
| 12:30 Rovečné → Bystřice nad Pernštejnem, Výrobní 13:12 | 131 Olešnice: Olešnice, nám. 12:30, +18, ends on the way |
| 12:33 Bystřice nad Pernštejnem, AN → Rovečné 12:55 | 131 + 132: Bystřice nad Pernštejnem, Výrobní 12:23, +0 |
| 13:16 Bystřice nad Pernštejnem, Výrobní → Olešnice, nám. 14:15 | 131 Olešnice: Bystřice nad Pernštejnem, AN 13:33, +0 |
| 13:35 Rovečné → Bystřice nad Pernštejnem, AN 13:58 | 131 + 132: Rovečné 13:35, +0 |
| 14:16 Bystřice nad Pernštejnem, Výrobní → Rovečné 14:59 | 131 + 132: Bystřice nad Pernštejnem, Výrobní 14:23, +7 |
| 14:45 Olešnice, nám. → Bystřice nad Pernštejnem, AN 15:28 | 131 Olešnice: Olešnice, nám. 14:30, -15 |
| 15:30 Rovečné → Bystřice nad Pernštejnem, AN 15:56 | 131 + 132: Rovečné 15:35, +5 |
| 15:33 Bystřice nad Pernštejnem, AN → Olešnice, nám. 16:14 | 131 Olešnice: Bystřice nad Pernštejnem, AN 15:33, +0 |
| 16:15 Olešnice, nám. → Bystřice nad Pernštejnem, AN 16:58 | 131 Olešnice: Olešnice, nám. 16:30, +15 |
| 16:33 Bystřice nad Pernštejnem, AN → Rovečné 16:59 | 131 + 132: Bystřice nad Pernštejnem, Výrobní 16:23, +0 |
| 18:03 Bystřice nad Pernštejnem, AN → Olešnice, nám. 18:44 | 131 Olešnice: Olešnice, nám. 18:30, +4, ends on the way |
| 19:15 Olešnice, nám. → Rovečné 19:32 | 131 Olešnice: Olešnice, nám. 18:30, -45 |

Slots no real trip of the line is nearest to: 131 + 132 Bystřice nad Pernštejnem, Výrobní 18:23, 131 + 132 Rovečné 17:35, 131 + 132 Rovečné 19:35, 131 Olešnice Bystřice nad Pernštejnem, AN 17:33, 131 Olešnice Bystřice nad Pernštejnem, AN 19:33.

### 132 – 841132

Two rounds, run by the bus of 131.

Buses 0 → 0. 

| Real trip | Now |
|---|---|
| 13:12 Rovečné → Věstín, Bolešín 13:21 | 131 + 132: Rovečné 13:12, +0 |
| 13:23 Věstín, Bolešín → Rovečné 13:33 | 131 + 132: Věstín, Bolešín 13:23, +0 |
| 15:07 Rovečné → Věstín, Bolešín 15:16 | 131 + 132: Rovečné 15:12, +5 |
| 15:18 Věstín, Bolešín → Rovečné 15:28 | 131 + 132: Věstín, Bolešín 15:23, +5 |

### 133 – 841133, 842133

At Sulkovec four each way with the 15:13 from Bystré: every 120, 1 bus. Back by the road of the 6:18 from Jimramov, which calls at Polom and Bystré (44 minutes): the real 15:26 from Polom to Rovečné then has a bus at 15:05. The six exact trips every 480 would need 1 bus too, but leave Sulkovec with six of eight.

Buses 1 → 1. **133** every 120, 1 bus: Rovečné 12:02 14:02 16:02 18:02 → Jimramov, obecní úřad (41 min); Jimramov, obecní úřad 12:45 14:45 16:45 18:45 → Rovečné (44 min).

| Real trip | Now |
|---|---|
| 12:02 Rovečné → Jimramov, GAMA 12:45 | 133: Rovečné 12:02, +0, ends on the way |
| 13:15 Jimramov, GAMA → Rovečné 13:56 | 133: Jimramov, obecní úřad 12:45, -33 |
| 14:02 Rovečné → Jimramov, obecní úřad 14:43 | 133: Rovečné 14:02, +0 |
| 14:45 Jimramov, obecní úřad → Bystré, městský úřad 15:12 | 133: Jimramov, obecní úřad 14:45, +0 |
| 15:13 Bystré, městský úřad → Sulkovec, Polom 15:25 | 133: Rovečné 16:02, +59 |
| 15:26 Sulkovec, Polom → Rovečné 15:40 | 133: Jimramov, obecní úřad 14:45, -22 |
| 16:02 Rovečné → Jimramov, obecní úřad 16:40 | 133: Rovečné 16:02, +0 |
| 16:45 Jimramov, obecní úřad → Rovečné 17:13 | 133: Jimramov, obecní úřad 16:45, +0 |

Slots no real trip of the line is nearest to: 133 Jimramov, obecní úřad 18:45, 133 Rovečné 18:02.

### 334 – 841334

Hourly at :05 and :09, five each way to Tišnov and the 18:05 to Nedvědice: every 60, 2 buses. Every 90 would take 2 buses as well.

Buses 2 → 2. **334** every 60, 2 buses: Bystřice nad Pernštejnem, AN 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Tišnov, žst (45 min); Tišnov, žst 12:09 13:09 14:09 15:09 16:09 17:09 18:09 19:09 → Bystřice nad Pernštejnem, AN (46 min).

| Real trip | Now |
|---|---|
| 12:05 Bystřice nad Pernštejnem, AN → Tišnov, žst 12:50 | 334: Bystřice nad Pernštejnem, AN 12:05, +0 |
| 13:05 Bystřice nad Pernštejnem, AN → Tišnov, žst 13:50 | 334: Bystřice nad Pernštejnem, AN 13:05, +0 |
| 13:09 Tišnov, žst → Bystřice nad Pernštejnem, AN 13:55 | 334: Tišnov, žst 13:09, +0 |
| 14:05 Bystřice nad Pernštejnem, AN → Tišnov, žst 14:50 | 334: Bystřice nad Pernštejnem, AN 14:05, +0 |
| 14:09 Tišnov, žst → Bystřice nad Pernštejnem, AN 14:55 | 334: Tišnov, žst 14:09, +0 |
| 15:05 Bystřice nad Pernštejnem, AN → Tišnov, žst 15:50 | 334: Bystřice nad Pernštejnem, AN 15:05, +0 |
| 15:09 Tišnov, žst → Bystřice nad Pernštejnem, AN 15:55 | 334: Tišnov, žst 15:09, +0 |
| 16:05 Bystřice nad Pernštejnem, AN → Tišnov, žst 16:50 | 334: Bystřice nad Pernštejnem, AN 16:05, +0 |
| 16:09 Tišnov, žst → Bystřice nad Pernštejnem, AN 16:55 | 334: Tišnov, žst 16:09, +0 |
| 17:09 Tišnov, žst → Bystřice nad Pernštejnem, AN 17:55 | 334: Tišnov, žst 17:09, +0 |
| 18:05 Bystřice nad Pernštejnem, AN → Nedvědice, žst 18:26 | 334: Bystřice nad Pernštejnem, AN 18:05, +0, ends on the way |

Slots no real trip of the line is nearest to: 334 Bystřice nad Pernštejnem, AN 17:05, 334 Bystřice nad Pernštejnem, AN 19:05, 334 Tišnov, žst 12:09, 334 Tišnov, žst 18:09, 334 Tišnov, žst 19:09.

## Left out: 114

Two school trips in the morning (6:52, 7:22). Its villages have 116, 117 or 145; the turn-off Bory, Dolní Bory, rozcestí 0.5 needs no line of its own.

## Joins

Marked links ("bez přestupu") whose second trip leaves 12:00-20:00: seven, `through-links.tsv`. Typed five: 124 → 122 (two), 125 → 121, 112 → 111, 111 → 116. Dropped two: 115 → 103 and 103 → 115, named on both cards.
Without a mark, one line only because it saves a bus: 111 → 112 at Křižanov (13:52 / 13:54), 122 → 121 at Nedvědice (14:03 / 14:09), 131 → 132 at Rovečné (13:12 / 13:33, 15:07 / 15:28).

## Checks

- `authoring/check_design.py`: no real trip typed twice; every line runs six days with its buses. RUN names 102 (the real 15:13 with its wait at Budišov) and 122 Dalečín (the real 12:05 with its wait at Vír): one trip's wait put on every departure. Turns of one minute, each the real turn: 102 Hodov, 106 Lhotka, 112 + 111 at Sviny and Košíkov, 116 Cyrilov, 123 Skorotice, 124 + 122 Prosetín, 125 + 121 Bor.
- `audit/share_check.py`: no place of this page.
- `registers/PLK/settle_check.py --min 2`: Velké Meziříčí from Třebíč 10 → 8 (the two fast buses of 460, named). No other row of this page.
- `registers/PLK/far_check.py`: 106 13:32 and 16:02 (Oslava), 112 17:10 (Kadolec), 113 16:41 (Baliny), 116 11:50, 124 17:27 (Čtyři Dvory), 126 18:05 (Bukov, Mitrov), 129 18:00 (Karasín), 131 19:15, 133 15:13, 460 14:37 (Trnava): each is named on its card or under To check.
- `registers/VYS/places_check.py`: Bystřice, kulturní dům (7:16, a stop in the town), and two stops of served places (Dolní Bory, turn-off; Velké Meziříčí, Bezděkov).
- `audit/fast_check.py`: the two fast buses of 460, named; the 16:45 of 133 only leaves out Bystré and Polom. `audit/spacing_check.py`: none of this page.
- `audit/double_check.py`: 104 at 14:12 with the 14:13 of 115 inside Velké Meziříčí (as far as Motorpal; the real 104 leaves at 14:32); 124 and 124 + 122 together from Prosetín at 17:24 and 19:24, as really at 13:23 / 13:26 and 15:23 / 15:26.
- `audit-step4`: the rows with an interval fail by design (departures with no real bus, bent minutes); `audit-passing`, `audit-path`, `audit-branch`: trips and ends named on the cards.

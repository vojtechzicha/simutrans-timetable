# Method check, Žďársko, 22 Dec 2026

Timetable: CIS JŘ export of 22 Dec 2026, service day Tue 12 Jan 2027; the town lines 845001-845009 and 845101-845105 as on Tue 15 Dec 2026. Real trips: every trip that leaves its first stop 12:00-20:00. Typed: the slots in the same eight hours.
"Typed as" is the slot nearest to the trip on the road they share (minutes later +, earlier -). The draft of 12 Dec is in `_snapshots/vys-2026-12-22/zdarsko`, its method check is `method-check-2026-12-12.md`; it was used for stop names only.
Counts below are real out / real back, short trips on the same road counted in. An interval where 4 or more run (one or both ways), the real minutes every 480 where 3 or fewer do. Bus counts of the other form: the real trips chained at the same stop, repeated every 480.

Town versions: 845101-845103 the files valid from 13 Dec 2026 (no closure mark). 845104 and 845105 have a closure version (from 1 Oct and 1 Sep 2026) and a regular one of 1 Jan 2026; the closure versions run on 15 Dec and are read. 845105's has run for four months, so it counts as a long closure.
It matters only for the rounds to Pohledec (17:18, or 12:50 and 17:05); both lie on 135, so line 5 is not typed either way. Žďár 845001-845009: the timetable of 2027 came out on 22 Dec and has the same times (`registers/VYS/2026-12-22/works_2027.md`, 3.1). 845101 trip 25 carries a date of 2006 in the export (6:23, reads as running); no effect in the afternoon.

## Totals

| | Draft of 12 Dec | This design |
|---|---|---|
| Simutrans lines | 39 | 52 |
| of them every 480 | 12 | 24 |
| Rows | 106 | 110 |
| Typed values | 115 | 135 |
| Buses | 56 | 67 |

## Line by line

### 130 – 842130

Žďár – Nové Město 13 / 11, Nové Město – Bystřice 11 / 11. Hourly at :05 in reality (three from Žďár at :02) and three peak buses at exact minutes on their own road (Jihlavská): 11 / 11. Every 40 for all would take 3 buses instead of 4, but loses the hourly minutes and the second road. The two direct trips to Nové Město (13:52, 14:30) have no stop of their own; 136 adds 8 / 8 on that stretch (real 19 / 17, typed 19 / 19).

Buses 4 → 4. **130** every 60, 2 buses: Žďár, AN 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Bystřice, AN (53 min); Bystřice, AN 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Žďár, AN (50 min). **130 Jihlavská** every 480, 2 buses: Žďár, AN 13:40 14:40 15:40 → Bystřice, AN (45 min); Bystřice, AN 12:35 14:35 15:35 → Žďár, AN (45 min).

| Real trip | Typed as |
|---|---|
| 12:05 Bystřice, AN → Žďár, AN 12:55 | 130: Bystřice, AN 12:05, +0 |
| 12:05 Žďár, AN → Bystřice, AN 12:55 | 130: Žďár, AN 12:05, +0 |
| 12:35 Bystřice, AN → Žďár, AN 13:20 | 130 Jihlavská: Bystřice, AN 12:35, +0 |
| 13:02 Žďár, AN → Bystřice, AN 13:55 | 130: Žďár, AN 13:05, +3 |
| 13:05 Bystřice, AN → Žďár, AN 13:55 | 130: Bystřice, AN 13:05, +0 |
| 13:40 Žďár, AN → Bystřice, AN 14:25 | 130 Jihlavská: Žďár, AN 13:40, +0 |
| 13:52 Žďár, AN → Nové Město, centrum 14:18 | 130: Žďár, AN 14:05, +13 |
| 13:58 Nové Město, centrum → Žďár, AN 14:20 | 130: Bystřice, AN 13:05, -30 |
| 14:02 Žďár, AN → Bystřice, AN 14:55 | 130: Žďár, AN 14:05, +3 |
| 14:05 Bystřice, AN → Žďár, AN 14:55 | 130: Bystřice, AN 14:05, +0 |
| 14:30 Žďár, AN → Nové Město, centrum 14:48 | 130 Jihlavská: Žďár, AN 14:40, +10 |
| 14:35 Bystřice, AN → Žďár, AN 15:20 | 130 Jihlavská: Bystřice, AN 14:35, +0 |
| 14:40 Žďár, AN → Bystřice, AN 15:25 | 130 Jihlavská: Žďár, AN 14:40, +0 |
| 15:02 Žďár, AN → Bystřice, AN 15:55 | 130: Žďár, AN 15:05, +3 |
| 15:05 Bystřice, AN → Žďár, AN 15:55 | 130: Bystřice, AN 15:05, +0 |
| 15:35 Bystřice, AN → Žďár, AN 16:20 | 130 Jihlavská: Bystřice, AN 15:35, +0 |
| 15:40 Žďár, AN → Bystřice, AN 16:25 | 130 Jihlavská: Žďár, AN 15:40, +0 |
| 16:05 Bystřice, AN → Žďár, AN 16:55 | 130: Bystřice, AN 16:05, +0 |
| 16:05 Žďár, AN → Bystřice, AN 16:55 | 130: Žďár, AN 16:05, +0 |
| 16:35 Bystřice, AN → Nové Město, centrum 16:55 | 130: Bystřice, AN 16:05, -30 |
| 17:05 Žďár, AN → Bystřice, AN 17:55 | 130: Žďár, AN 17:05, +0 |
| 17:05 Bystřice, AN → Žďár, AN 17:55 | 130: Bystřice, AN 17:05, +0 |
| 18:05 Žďár, AN → Bystřice, AN 18:55 | 130: Žďár, AN 18:05, +0 |
| 18:05 Bystřice, AN → Žďár, AN 18:55 | 130: Bystřice, AN 18:05, +0 |
| 19:45 Žďár, AN → Bystřice, AN 20:28 | 130: Žďár, AN 19:05, -40 |

Slots no real trip of the line is nearest to: 130 Bystřice, AN 19:05.

### 136 – 842136

6 / 6 between Žďár and Nové Město (7 / 6 at Slavkovice with the 19:45 of 130), Zubří 5 / 5. Every 80 would be nearest in number (6) with 1 bus only if both turns are 2 minutes, and the 12:26 takes 43 instead of 38 minutes; it also loses the shift at ŽĎAS (in 13:37, out 14:18). Every 60 at the real hour pattern takes 2 buses. Real roads: out Petrovice four, hospital two; back hospital four, Petrovice two. So two lines every 120, each with one road both ways: Petrovice has 8 of 6 buses from the centre (with 145) and 4 of 4 from Slavkovice, the hospital 15 of 15 towards Žďár. The even hours get Petrovice because the 14:18 from ŽĎAS runs that way. Real minutes 14:18, 14:26, 15:06 kept; the hospital line at :22 / :02 instead of :26 / :56, so that one bus turns (4 and 6 minutes off).

Buses 3 → 2. **136 Petrovice** every 120, 1 bus: Žďár, Strojírenská ŽĎAS 12:18 14:18 16:18 18:18 → Zubří (46 min); Zubří 13:06 15:06 17:06 19:06 → Žďár, Strojírenská ŽĎAS (41 min). **136 nemocnice** every 120, 1 bus: Žďár, AN 13:22 15:22 17:22 19:22 → Zubří (38 min); Zubří 12:02 14:02 16:02 18:02 → Žďár, AN (38 min).

| Real trip | Typed as |
|---|---|
| 12:26 Žďár, AN → Zubří 13:09 | 136 Petrovice: Žďár, Strojírenská ŽĎAS 12:18, -2 |
| 13:02 Nové Město, Dopravní terminál → Žďár, Strojírenská ŽĎAS 13:37 | 136 Petrovice: Zubří 13:06, +10 |
| 13:11 Zubří → Nové Město, centrum 13:20 | 136 Petrovice: Zubří 13:06, -5 |
| 13:16 Žďár, AN → Zubří 13:54 | 136 nemocnice: Žďár, AN 13:22, +6 |
| 13:38 Nové Město, centrum → Nové Město, Petrovice, LOU 13:43 | 136 Petrovice: Zubří 13:06, -20 |
| 13:47 Nové Město, Petrovice, LOU → Nové Město, centrum 13:52 | 136 Petrovice: Žďár, Strojírenská ŽĎAS 14:18, +58 |
| 13:56 Zubří → Žďár, AN 14:34 | 136 nemocnice: Zubří 14:02, +6 |
| 14:18 Žďár, Strojírenská ŽĎAS → Zubří 15:04 | 136 Petrovice: Žďár, Strojírenská ŽĎAS 14:18, +0 |
| 15:06 Zubří → Žďár, AN 15:44 | 136 Petrovice: Zubří 15:06, +0 |
| 15:26 Žďár, AN → Zubří 16:04 | 136 nemocnice: Žďár, AN 15:22, -4 |
| 16:02 Nové Město, Dopravní terminál → Žďár, AN 16:34 | 136 nemocnice: Zubří 16:02, +6 |
| 16:11 Zubří → Nové Město, centrum 16:20 | 136 nemocnice: Zubří 16:02, -9 |
| 16:26 Žďár, AN → Nové Město, Dopravní terminál 16:58 | 136 Petrovice: Žďár, Strojírenská ŽĎAS 16:18, -2 |
| 17:02 Nové Město, Dopravní terminál → Žďár, AN 17:34 | 136 Petrovice: Zubří 17:06, +10 |
| 17:26 Žďár, AN → Zubří 18:04 | 136 nemocnice: Žďár, AN 17:22, -4 |
| 18:02 Nové Město, Dopravní terminál → Žďár, AN 18:34 | 136 nemocnice: Zubří 18:02, +6 |
| 18:11 Zubří → Nové Město, centrum 18:20 | 136 nemocnice: Zubří 18:02, -9 |

Slots no real trip of the line is nearest to: 136 Petrovice Zubří 19:06, 136 Petrovice Žďár, Strojírenská ŽĎAS 18:18, 136 nemocnice Zubří 12:02, 136 nemocnice Žďár, AN 19:22.

### 110 – 842110

Žďár – Dolní Bobrová 7 / 6, Hodíškov 7 / 5, Moravec 6 / 5, Křižanov 5 / 5, Velká Bíteš 4 / 5, Brno 0 / 1 (5:43 out). Every 120 is exact for Velká Bíteš. The 13:18 and 15:38 with the 13:51 back make one bus with four rows; two rows are not possible, because the ends differ (Dolní Bobrová, Křižanov). The round 13:58 / 14:16 to Hodíškov overlaps it, so it has two rows and a bus of its own; with it the 13:51 keeps its real road by Ostrov nad Oslavou. Brno is a real end, so the 14:30 is typed; its way out is the real 17:38 (as far as Moravec) run on. Typed 7 / 7 at Dolní Bobrová, 7 / 6 at Hodíškov, 6 / 6 at Křižanov, 7 / 7 at Moravec with 119 (real 8 / 6).

Buses 2 → 5. **110** every 120, 2 buses: Žďár, AN 12:38 14:38 16:38 18:38 → Velká Bíteš, nám. (72 min); Velká Bíteš, nám. 12:10 14:10 16:10 18:10 → Žďár, AN (73 min). **110 Křižanov** every 480, 1 bus: Žďár, AN 13:18 → Bobrová, Dolní Bobrová (30 min); Bobrová, Dolní Bobrová 13:51 → Žďár, AN (27 min); Žďár, AN 15:38 → Křižanov, nám. (51 min); Křižanov, nám. 17:31 → Žďár, AN (52 min). **110 Hodíškov** every 480, 1 bus: Žďár, AN 13:58 → Hodíškov (16 min); Hodíškov 14:16 → Žďár, AN (17 min). **110 Brno** every 480, 1 bus: Žďár, AN 17:38 → Brno, ÚAN Zvonařka (107 min); Brno, ÚAN Zvonařka 14:30 → Žďár, AN (108 min).

| Real trip | Typed as |
|---|---|
| 12:10 Velká Bíteš, nám. → Žďár, AN 13:23 | 110: Velká Bíteš, nám. 12:10, +0 |
| 12:38 Žďár, AN → Velká Bíteš, nám. 13:50 | 110: Žďár, AN 12:38, +0 |
| 13:18 Žďár, AN → Bobrová, Dolní Bobrová 13:48 | 110 Křižanov: Žďár, AN 13:18, +0 |
| 13:51 Bobrová, Dolní Bobrová → Žďár, AN 14:18 | 110 Křižanov: Bobrová, Dolní Bobrová 13:51, +0 |
| 13:58 Žďár, AN → Hodíškov 14:14 | 110 Hodíškov: Žďár, AN 13:58, +0 |
| 14:10 Velká Bíteš, nám. → Žďár, AN 15:23 | 110: Velká Bíteš, nám. 14:10, +0 |
| 14:16 Hodíškov → Žďár, AN 14:33 | 110 Hodíškov: Hodíškov 14:16, +0 |
| 14:16 Ostrov nad Oslavou → Žďár, AN 14:28 | 110 Hodíškov: Hodíškov 14:16, +6 |
| 14:30 Brno, ÚAN Zvonařka → Žďár, AN 16:18 | 110 Brno: Brno, ÚAN Zvonařka 14:30, +0 |
| 14:38 Žďár, AN → Velká Bíteš, nám. 15:50 | 110: Žďár, AN 14:38, +0 |
| 15:38 Žďár, AN → Křižanov, nám. 16:29 | 110 Křižanov: Žďár, AN 15:38, +0 |
| 16:10 Velká Bíteš, nám. → Žďár, AN 17:23 | 110: Velká Bíteš, nám. 16:10, +0 |
| 16:38 Žďár, AN → Velká Bíteš, nám. 17:50 | 110: Žďár, AN 16:38, +0 |
| 17:38 Žďár, AN → Moravec 18:11 | 110 Brno: Žďár, AN 17:38, +0 |
| 18:10 Velká Bíteš, nám. → Žďár, AN 19:23 | 110: Velká Bíteš, nám. 18:10, +0 |
| 18:38 Žďár, AN → Velká Bíteš, nám. 19:50 | 110: Žďár, AN 18:38, +0 |

Slots no real trip of the line is nearest to: 110 Křižanov Křižanov, nám. 17:31.

### 117 – 842117

6 / 6. Hourly at real minutes; every 80 gives 6 as well with the same 2 buses but bends all of them. With the 55 minutes by the school the round still closes (Velké Meziříčí 14:32 – 15:28, next 15:37).

Buses 2 → 2. **117** every 60, 2 buses: Žďár, AN 12:37 13:37 14:37 15:37 16:37 17:37 18:37 19:37 → Velké Meziříčí, AN (50 min); Velké Meziříčí, AN 12:32 13:32 14:32 15:32 16:32 17:32 18:32 19:32 → Žďár, AN (51 min).

| Real trip | Typed as |
|---|---|
| 12:26 Velké Meziříčí, AN → Žďár, Strojírenská ŽĎAS 13:25 | 117: Velké Meziříčí, AN 12:32, +6, ends on the way |
| 12:32 Žďár, AN → Velké Meziříčí, AN 13:27 | 117: Žďár, AN 12:37, +5 |
| 13:32 Velké Meziříčí, AN → Žďár, AN 14:23 | 117: Velké Meziříčí, AN 13:32, +0 |
| 13:37 Žďár, AN → Velké Meziříčí, AN 14:27 | 117: Žďár, AN 13:37, +0 |
| 14:32 Žďár, AN → Velké Meziříčí, AN 15:27 | 117: Žďár, AN 14:37, +5 |
| 14:32 Velké Meziříčí, AN → Žďár, AN 15:28 | 117: Velké Meziříčí, AN 14:32, +0 |
| 15:32 Velké Meziříčí, AN → Žďár, AN 16:23 | 117: Velké Meziříčí, AN 15:32, +0 |
| 15:37 Žďár, AN → Velké Meziříčí, AN 16:27 | 117: Žďár, AN 15:37, +0 |
| 16:32 Velké Meziříčí, AN → Žďár, AN 17:23 | 117: Velké Meziříčí, AN 16:32, +0 |
| 16:37 Žďár, AN → Velké Meziříčí, AN 17:27 | 117: Žďár, AN 16:37, +0 |
| 18:32 Velké Meziříčí, AN → Žďár, AN 19:23 | 117: Velké Meziříčí, AN 18:32, +0 |
| 18:37 Žďár, AN → Velké Meziříčí, AN 19:27 | 117: Žďár, AN 18:37, +0 |

Slots no real trip of the line is nearest to: 117 Velké Meziříčí, AN 17:32, 117 Velké Meziříčí, AN 19:32, 117 Žďár, AN 17:37, 117 Žďár, AN 19:37.

### 119 – 842119

Žďár – Jámy 7 / 6, Radešínská Svratka 6 / 5, Dolní Bobrová 5 / 5, Mirošov 2 / 3. Every 120 gives 4 / 4 on 1 bus; every 96 would fit 5 but only without Olešinky (53 minutes back). The other trips are one real bus: Moravec 12:30 – Žďár 13:19 – Jámy – Žďár – Dolní Bobrová 14:37 (turns 3, 4 and 8 minutes, all real), four rows; its last row runs on to Moravec for the next round. With the joined line: Jámy 7 / 7, Radešínská Svratka 6 / 6, Dolní Bobrová 5 / 6. Mirošov :28 instead of :26 gives 3 minutes to turn (real 1).

Buses 1 → 2. **119** every 120, 1 bus: Žďár, AN 12:42 14:42 16:42 18:42 → Mirošov (43 min); Mirošov 13:28 15:28 17:28 19:28 → Žďár, AN (53 min). **119 Moravec** every 480, 1 bus: Moravec 12:30 → Žďár, AN (49 min); Žďár, AN 13:22 → Jámy (14 min); Jámy 13:40 → Žďár, AN (14 min); Žďár, AN 14:02 → Moravec (42 min).

| Real trip | Typed as |
|---|---|
| 12:20 Bobrová, Dolní Bobrová → Moravec 12:26 | left off |
| 12:30 Moravec → Žďár, AN 13:19 | 119 Moravec: Moravec 12:30, +0 |
| 12:42 Žďár, AN → Bobrová, Dolní Bobrová 13:19 | 119: Žďár, AN 12:42, +0 |
| 13:22 Žďár, AN → Jámy 13:36 | 119 Moravec: Žďár, AN 13:22, +0 |
| 13:32 Bobrová, Dolní Bobrová → Žďár, AN 14:19 | 119: Mirošov 13:28, +2 |
| 13:40 Jámy → Žďár, AN 13:54 | 119 Moravec: Jámy 13:40, +0 |
| 14:02 Žďár, AN → Bobrová, Dolní Bobrová 14:37 | 119 Moravec: Žďár, AN 14:02, +0 |
| 14:12 Bobrová, Dolní Bobrová → Žďár, AN 14:49 | 139 + 119 + 118: Bobrová, Dolní Bobrová 14:12, +0 |
| 14:42 Žďár, AN → Mirošov 15:25 | 119: Žďár, AN 14:42, +0 |
| 15:26 Mirošov → Žďár, AN 16:19 | 119: Mirošov 15:28, +2 |
| 15:42 Žďár, AN → Radešínská Svratka 16:09 | 139 + 119 + 118: Žďár, AN 15:42, +0 |
| 16:35 Bobrová, Dolní Bobrová → Moravec 16:41 | left off |
| 16:42 Žďár, AN → Mirošov 17:25 | 119: Žďár, AN 16:42, +0 |
| 17:36 Mirošov → Žďár, AN 18:19 | 119: Mirošov 17:28, -8 |
| 18:42 Žďár, AN → Bobrová, Dolní Bobrová 19:19 | 119: Žďár, AN 18:42, +0 |

Slots no real trip of the line is nearest to: 119 Mirošov 19:28.

### 139 – 842139

Dlouhé, Račice 4 / 2, Jiříkovice 2 / 2. The 13:45 is the first part of the joined line. The rest (14:55, 16:05, 18:33 out, 12:35, 15:20 back) fits one bus with one made-up run back at 17:30; without it the 18:33 would need a second bus. The way back takes the road of the 12:35 by Křídla (4 minutes more than the 15:20), because it has every stop of the other. Two rows each.

Buses 2 → 3. **139 + 119 + 118** every 480, 1 bus: Nové Město, centrum 13:45 → Bobrová, Dolní Bobrová (22 min); Bobrová, Dolní Bobrová 14:12 → Žďár, AN (37 min); Žďár, AN 15:42 → Radešínská Svratka (27 min); Radešínská Svratka 16:11 → Nové Město, centrum (11 min). **139** every 480, 1 bus: Nové Město, centrum 14:55 16:10 18:40 → Bobrová, Dolní Bobrová (22 min); Bobrová, Dolní Bobrová 12:35 15:20 17:30 → Nové Město, centrum (30 min). **139 Jiříkovice** every 480, 1 bus: Nové Město, centrum 14:23 16:23 → Nové Město, Jiříkovice (10 min); Nové Město, Jiříkovice 14:35 16:35 → Nové Město, centrum (9 min).

| Real trip | Typed as |
|---|---|
| 12:35 Bobrová, Dolní Bobrová → Nové Město, centrum 13:05 | 139: Bobrová, Dolní Bobrová 12:35, +0 |
| 13:45 Nové Město, centrum → Bobrová, Dolní Bobrová 14:07 | 139 + 119 + 118: Nové Město, centrum 13:45, +0 |
| 14:23 Nové Město, centrum → Nové Město, Jiříkovice 14:33 | 139 Jiříkovice: Nové Město, centrum 14:23, +0 |
| 14:35 Nové Město, Jiříkovice → Nové Město, centrum 14:44 | 139 Jiříkovice: Nové Město, Jiříkovice 14:35, +0 |
| 14:55 Nové Město, centrum → Bobrová, Dolní Bobrová 15:17 | 139: Nové Město, centrum 14:55, +0 |
| 15:20 Bobrová, Dolní Bobrová → Nové Město, Dopravní terminál 15:49 | 139: Bobrová, Dolní Bobrová 15:20, +0, ends on the way |
| 16:05 Nové Město, Dopravní terminál → Bobrová, Dolní Bobrová 16:32 | 139: Nové Město, centrum 16:10, +0 |
| 16:23 Nové Město, centrum → Nové Město, Jiříkovice 16:33 | 139 Jiříkovice: Nové Město, centrum 16:23, +0 |
| 16:35 Nové Město, Jiříkovice → Nové Město, centrum 16:44 | 139 Jiříkovice: Nové Město, Jiříkovice 16:35, +0 |
| 18:33 Nové Město, nemocnice → Bobrůvka 19:11 | 139: Nové Město, centrum 18:40, +0, ends on the way |

Slots no real trip of the line is nearest to: 139 Bobrová, Dolní Bobrová 17:30.

### 118 – 842118

3 / 1. Out always to Bohdalec, on the road of the 13:40 and 18:23 (Nová Ves, Pusty) and the last part of the 15:05; 39 minutes. One bus; the two extra runs back cost nothing. Hlinné has no other bus to Nové Město.

Buses 0 → 1. **118** every 480, 1 bus: Nové Město, centrum 13:40 15:05 18:23 → Bohdalec (39 min); Bohdalec 14:21 15:46 19:04 → Nové Město, centrum (19 min).

| Real trip | Typed as |
|---|---|
| 13:40 Nové Město, centrum → Ostrov nad Oslavou 14:12 | 118: Nové Město, centrum 13:40, +0 |
| 15:05 Nové Město, centrum → Bohdalec 15:38 | 118: Nové Město, centrum 15:05, +0 |
| 15:40 Bohdalec → Nové Město, centrum 15:59 | 118: Bohdalec 15:46, +6 |
| 16:11 Radešínská Svratka → Nové Město, centrum 16:22 | 139 + 119 + 118: Radešínská Svratka 16:11, +0 |
| 18:23 Nové Město, centrum → Ostrov nad Oslavou 18:55 | 118: Nové Město, centrum 18:23, +0 |

Slots no real trip of the line is nearest to: 118 Bohdalec 14:21, 118 Bohdalec 19:04.

### 145 – 842145

Velké Meziříčí – Dolní Bobrová 4 / 3, to Nové Město 3 / 3 and the 14:41 from Dolní Bobrová. Every 120 from and to the hospital, 4 / 4 with 2 buses (12:05 – 13:16, 14:42 – 15:55, 16:05). Real minutes: 12:05, 16:05, 18:05 and 12:42, 16:42; the 14:50 leaves the centre at 14:47, the 15:05 moves by 60 minutes. The 14:05 also serves Dolní Bobrová at 14:51 for the real 14:41. The exact form takes 2 buses too, but leaves the 14:41 out and needs eight values.

Buses 2 → 2. **145** every 120, 2 buses: Velké Meziříčí, AN 12:05 14:05 16:05 18:05 → Nové Město, nemocnice (71 min); Nové Město, nemocnice 12:42 14:42 16:42 18:42 → Velké Meziříčí, AN (73 min).

| Real trip | Typed as |
|---|---|
| 12:05 Velké Meziříčí, AN → Nové Město, centrum 13:12 | 145: Velké Meziříčí, AN 12:05, +0 |
| 12:42 Nové Město, nemocnice → Velké Meziříčí, AN 13:55 | 145: Nové Město, nemocnice 12:42, +0 |
| 14:41 Bobrová, Dolní Bobrová → Nové Město, centrum 15:01 | 145: Velké Meziříčí, AN 14:05, +14 |
| 14:50 Nové Město, centrum → Velké Meziříčí, AN 15:55 | 145: Nové Město, nemocnice 14:42, -3 |
| 15:05 Velké Meziříčí, AN → Nové Město, centrum 16:12 | 145: Velké Meziříčí, AN 14:05, -60 |
| 16:05 Velké Meziříčí, AN → Nové Město, nemocnice 17:16 | 145: Velké Meziříčí, AN 16:05, +0 |
| 16:47 Nové Město, centrum → Velké Meziříčí, AN 17:55 | 145: Nové Město, nemocnice 16:42, +0 |
| 18:05 Velké Meziříčí, AN → Bobrová, Dolní Bobrová 18:51 | 145: Velké Meziříčí, AN 18:05, +0 |

Slots no real trip of the line is nearest to: 145 Nové Město, nemocnice 18:42.

### 138 – 842138

4 / 3, one of the three by Mitrov and Bukov. Every 120 with 1 bus; the two roads back in turn, so every 240 with four rows. Straight back every time would leave Bukov and Mitrov without a bus to Nové Město.

Buses 1 → 1. **138** every 240, 1 bus: Nové Město, Dopravní terminál 13:05 17:05 → Strážek (34 min); Strážek 14:13 18:13 → Nové Město, Dopravní terminál (42 min); Nové Město, Dopravní terminál 15:05 19:05 → Strážek (34 min); Strážek 12:19 16:19 → Nové Město, Dopravní terminál (36 min).

| Real trip | Typed as |
|---|---|
| 13:35 Nové Město, Dopravní terminál → Strážek 14:09 | 138: Nové Město, Dopravní terminál 13:05, -30 |
| 14:13 Strážek → Nové Město, Dopravní terminál 14:55 | 138: Strážek 14:13, +0 |
| 15:05 Nové Město, Dopravní terminál → Strážek 15:39 | 138: Nové Město, Dopravní terminál 15:05, +0 |
| 16:19 Strážek → Nové Město, Dopravní terminál 16:55 | 138: Strážek 16:19, +0 |
| 17:05 Nové Město, Dopravní terminál → Strážek 17:39 | 138: Nové Město, Dopravní terminál 17:05, +0 |
| 18:19 Strážek → Nové Město, Dopravní terminál 18:55 | 138: Strážek 18:13, -6 |
| 19:05 Nové Město, Dopravní terminál → Strážek 19:39 | 138: Nové Město, Dopravní terminál 19:05, +0 |

Slots no real trip of the line is nearest to: 138 Strážek 12:19.

### 135 – 842135

Nové Město – Odranec 6 / 1, Věcov – Jimramov 5 / 4, Jimramov – Polička 6 / 7. The real minutes are hourly (:05, :43). Every 60 gives 8; every 80 gives 6, one fewer than the 7 from Polička, so it is no choice. The 13:00 / 13:23 to Odranec is the only bus from Odranec back, so it has a line of its own.

Buses 3 → 4. **135** every 60, 3 buses: Nové Město, centrum 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Polička, žst (71 min); Polička, AS 12:43 13:43 14:43 15:43 16:43 17:43 18:43 19:43 → Nové Město, centrum (70 min). **135 Odranec** every 480, 1 bus: Nové Město, centrum 13:00 → Věcov, Odranec (22 min); Věcov, Odranec 13:23 → Nové Město, centrum (17 min).

| Real trip | Typed as |
|---|---|
| 12:05 Nové Město, centrum → Polička, žst 13:16 | 135: Nové Město, centrum 12:05, +0 |
| 12:43 Polička, AS → Nové Město, centrum 13:53 | 135: Polička, AS 12:43, +0 |
| 13:00 Nové Město, centrum → Věcov, Odranec 13:22 | 135 Odranec: Nové Město, centrum 13:00, +0 |
| 13:12 Jimramov, GAMA → Polička, žst 13:46 | 135: Nové Město, centrum 12:05, -30 |
| 13:23 Věcov, Odranec → Nové Město, centrum 13:40 | 135 Odranec: Věcov, Odranec 13:23, +0 |
| 13:43 Polička, AS → Nové Město, centrum 14:53 | 135: Polička, AS 13:43, +0 |
| 14:05 Nové Město, centrum → Polička, žst 15:16 | 135: Nové Město, centrum 14:05, +0 |
| 14:43 Polička, AS → Nové Město, centrum 15:53 | 135: Polička, AS 14:43, +0 |
| 15:05 Nové Město, centrum → Polička, žst 16:03 | 135: Nové Město, centrum 15:05, +0 |
| 15:43 Polička, AS → Jimramov, obecní úřad 16:15 | 135: Polička, AS 15:43, +0 |
| 16:05 Nové Město, centrum → Polička, žst 17:16 | 135: Nové Město, centrum 16:05, +0 |
| 16:43 Polička, AS → Nové Město, centrum 17:53 | 135: Polička, AS 16:43, +0 |
| 17:43 Polička, AS → Jimramov, obecní úřad 18:15 | 135: Polička, AS 17:43, +0 |
| 18:03 Nové Město, centrum → Polička, žst 18:53 | 135: Nové Město, centrum 18:05, +2 |
| 18:55 Polička, AS → Jimramov, obecní úřad 19:26 | 135: Polička, AS 18:43, -12 |

Slots no real trip of the line is nearest to: 135 Nové Město, centrum 13:05, 135 Nové Město, centrum 17:05, 135 Nové Město, centrum 19:05, 135 Polička, AS 19:43.

### 140 – 842140

7 / 5, hourly at the real minutes. 80 minutes of driving leave no turn in every 80, every 90 gives 5 or 6.

Buses 2 → 2. **140** every 60, 2 buses: Nové Město, centrum 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 → Svratka, AS (40 min); Svratka, AS 12:15 13:15 14:15 15:15 16:15 17:15 18:15 19:15 → Nové Město, centrum (40 min).

| Real trip | Typed as |
|---|---|
| 12:05 Nové Město, centrum → Svratka, AS 12:45 | 140: Nové Město, centrum 12:05, +0 |
| 13:05 Nové Město, centrum → Svratka, AS 13:45 | 140: Nové Město, centrum 13:05, +0 |
| 13:15 Svratka, AS → Nové Město, centrum 13:55 | 140: Svratka, AS 13:15, +0 |
| 14:05 Nové Město, centrum → Svratka, AS 14:45 | 140: Nové Město, centrum 14:05, +0 |
| 14:15 Svratka, AS → Nové Město, centrum 14:55 | 140: Svratka, AS 14:15, +0 |
| 15:05 Nové Město, centrum → Svratka, AS 15:45 | 140: Nové Město, centrum 15:05, +0 |
| 15:15 Svratka, AS → Nové Město, centrum 15:55 | 140: Svratka, AS 15:15, +0 |
| 16:05 Nové Město, centrum → Svratka, AS 16:45 | 140: Nové Město, centrum 16:05, +0 |
| 16:15 Svratka, AS → Nové Město, centrum 16:55 | 140: Svratka, AS 16:15, +0 |
| 17:05 Nové Město, centrum → Svratka, AS 17:45 | 140: Nové Město, centrum 17:05, +0 |
| 17:15 Svratka, AS → Nové Město, centrum 17:55 | 140: Svratka, AS 17:15, +0 |
| 19:07 Nové Město, centrum → Svratka, AS 19:47 | 140: Nové Město, centrum 19:05, -2 |

Slots no real trip of the line is nearest to: 140 Nové Město, centrum 18:05, 140 Svratka, AS 12:15, 140 Svratka, AS 18:15, 140 Svratka, AS 19:15.

### 142 – 842142

3 / 3, exact, 1 bus. All rows to GAMA (5 minutes further): no bus more, and GAMA keeps its two buses.

Buses 1 → 1. **142** every 480, 1 bus: Sněžné, hotel Záložna 12:23 14:23 15:38 → Jimramov, GAMA (22 min); Jimramov, GAMA 13:12 15:12 17:12 → Sněžné, hotel Záložna (25 min).

| Real trip | Typed as |
|---|---|
| 12:23 Sněžné, hotel Záložna → Jimramov, GAMA 12:45 | 142: Sněžné, hotel Záložna 12:23, +0 |
| 13:12 Jimramov, GAMA → Sněžné, hotel Záložna 13:37 | 142: Jimramov, GAMA 13:12, +0 |
| 14:23 Sněžné, hotel Záložna → Jimramov, obecní úřad 14:43 | 142: Sněžné, hotel Záložna 14:23, +0 |
| 15:17 Jimramov, obecní úřad → Sněžné, hotel Záložna 15:37 | 142: Jimramov, GAMA 15:12, -2 |
| 15:38 Sněžné, hotel Záložna → Jimramov, obecní úřad 15:58 | 142: Sněžné, hotel Záložna 15:38, +0 |
| 17:17 Jimramov, obecní úřad → Sněžné, hotel Záložna 17:37 | 142: Jimramov, GAMA 17:12, -2 |

### 144 – 842144

5 / 4. Every 90 gives 6 / 5 and is nearer than every 60 (8 / 8). Phase chosen by the smallest distance (30 minutes at most); the 13:30 and 14:02 are real.

Buses 1 → 1. **144** every 90, 1 bus: Nové Město, Dopravní terminál 12:00 13:30 15:00 16:30 18:00 19:30 → Fryšava, u Peňázů (27 min); Fryšava, u Peňázů 12:32 14:02 15:32 17:02 18:32 → Nové Město, Dopravní terminál (27 min).

| Real trip | Typed as |
|---|---|
| 12:30 Nové Město, Dopravní terminál → Fryšava, u Peňázů 12:57 | 144: Nové Město, Dopravní terminál 12:00, -30 |
| 13:02 Fryšava, u Peňázů → Nové Město, centrum 13:26 | 144: Fryšava, u Peňázů 12:32, -30 |
| 13:30 Nové Město, Dopravní terminál → Fryšava, u Peňázů 13:57 | 144: Nové Město, Dopravní terminál 13:30, +0 |
| 14:02 Fryšava, u Peňázů → Nové Město, Dopravní terminál 14:29 | 144: Fryšava, u Peňázů 14:02, +0 |
| 14:30 Nové Město, Dopravní terminál → Fryšava, u Peňázů 14:57 | 144: Nové Město, Dopravní terminál 15:00, +30 |
| 15:02 Fryšava, u Peňázů → Nové Město, Dopravní terminál 15:29 | 144: Fryšava, u Peňázů 15:32, +30 |
| 16:30 Nové Město, Dopravní terminál → Fryšava, u Peňázů 16:57 | 144: Nové Město, Dopravní terminál 16:30, +0 |
| 17:02 Fryšava, u Peňázů → Nové Město, Dopravní terminál 17:29 | 144: Fryšava, u Peňázů 17:02, +0 |
| 18:30 Nové Město, Dopravní terminál → Fryšava, u Peňázů 18:57 | 144: Nové Město, Dopravní terminál 18:00, -30 |

Slots no real trip of the line is nearest to: 144 Fryšava, u Peňázů 18:32, 144 Nové Město, Dopravní terminál 19:30.

### 143 – 842143

Krásné 3 out and one to Daňkovice, 3 back: every 120, exact but 5 minutes on the 12:21. 59 + 59 minutes do not fit into 120 with turns, so 2 buses. Lhotka 4 / 4: every 120 with 1 bus (18 + 16 minutes), offset by an hour, so Žďár – Vysoké has a bus every hour. Sněžné 12:09 to Spělkov: a school trip, 81 minutes from the next slot, so it has its own two rows; the way back is the real 7:15.

Buses 3 → 4. **143 Krásné** every 120, 2 buses: Žďár, AN 12:43 14:43 16:43 18:43 → Krásné (59 min); Krásné 12:19 14:19 16:19 18:19 → Žďár, AN (59 min). **143 Lhotka** every 120, 1 bus: Žďár, AN 13:43 15:43 17:43 19:43 → Lhotka (okres Žďár) (18 min); Lhotka (okres Žďár) 12:02 14:02 16:02 18:02 → Žďár, AN (16 min). **143 Sněžné** every 480, 1 bus: Sněžné, hotel Záložna 12:09 → Spělkov (10 min); Spělkov 15:15 → Sněžné, hotel Záložna (15 min).

| Real trip | Typed as |
|---|---|
| 12:02 Lhotka (okres Žďár) → Žďár, AN 12:18 | 143 Lhotka: Lhotka (okres Žďár) 12:02, +0 |
| 12:09 Sněžné, hotel Záložna → Spělkov 12:19 | 143 Sněžné: Sněžné, hotel Záložna 12:09, +0 |
| 12:21 Spělkov → Žďár, AN 13:18 | 143 Krásné: Krásné 12:19, -5 |
| 12:43 Žďár, AN → Krásné 13:52 | 143 Krásné: Žďár, AN 12:43, +0 |
| 13:43 Žďár, AN → Lhotka (okres Žďár) 14:01 | 143 Lhotka: Žďár, AN 13:43, +0 |
| 14:02 Lhotka (okres Žďár) → Žďár, AN 14:18 | 143 Lhotka: Lhotka (okres Žďár) 14:02, +0 |
| 14:19 Krásné → Žďár, AN 15:18 | 143 Krásné: Krásné 14:19, +0 |
| 14:43 Žďár, AN → Krásné 15:42 | 143 Krásné: Žďár, AN 14:43, +0 |
| 14:58 Žďár, AN → Lhotka (okres Žďár) 15:14 | 143 Krásné: Žďár, AN 14:43, -15, ends on the way |
| 15:17 Lhotka (okres Žďár) → Žďár, AN 15:33 | 143 Krásné: Krásné 14:19, -14 |
| 15:43 Žďár, AN → Lhotka (okres Žďár) 16:01 | 143 Lhotka: Žďár, AN 15:43, +0 |
| 16:02 Lhotka (okres Žďár) → Žďár, AN 16:18 | 143 Lhotka: Lhotka (okres Žďár) 16:02, +0 |
| 16:19 Krásné → Žďár, AN 17:18 | 143 Krásné: Krásné 16:19, +0 |
| 16:43 Žďár, AN → Krásné 17:42 | 143 Krásné: Žďár, AN 16:43, +0 |
| 18:43 Žďár, AN → Daňkovice 19:34 | 143 Krásné: Žďár, AN 18:43, +0 |

Slots no real trip of the line is nearest to: 143 Krásné Krásné 18:19, 143 Lhotka Lhotka (okres Žďár) 18:02, 143 Lhotka Žďár, AN 17:43, 143 Lhotka Žďár, AN 19:43, 143 Sněžné Spělkov 15:15.

### 150 – 842150

8 / 6 (and one to Herálec), hourly at the real minutes. The 14:12 is counted in.

Buses 2 → 2. **150** every 60, 2 buses: Žďár, AN 12:42 13:42 14:42 15:42 16:42 17:42 18:42 19:42 → Svratka, AS (41 min); Svratka, AS 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 → Žďár, AN (42 min).

| Real trip | Typed as |
|---|---|
| 12:35 Svratka, AS → Žďár, AN 13:17 | 150: Svratka, AS 12:35, +0 |
| 12:42 Žďár, AN → Svratka, AS 13:23 | 150: Žďár, AN 12:42, +0 |
| 13:35 Svratka, AS → Žďár, AN 14:17 | 150: Svratka, AS 13:35, +0 |
| 13:42 Žďár, AN → Svratka, AS 14:23 | 150: Žďár, AN 13:42, +0 |
| 14:12 Žďár, AN → Svratka, AS 14:53 | 150: Žďár, AN 13:42, -30 |
| 14:35 Svratka, AS → Žďár, AN 15:17 | 150: Svratka, AS 14:35, +0 |
| 14:42 Žďár, AN → Svratka, AS 15:23 | 150: Žďár, AN 14:42, +0 |
| 15:35 Svratka, AS → Žďár, AN 16:17 | 150: Svratka, AS 15:35, +0 |
| 15:42 Žďár, AN → Svratka, AS 16:23 | 150: Žďár, AN 15:42, +0 |
| 16:35 Svratka, AS → Žďár, AN 17:17 | 150: Svratka, AS 16:35, +0 |
| 16:42 Žďár, AN → Svratka, AS 17:23 | 150: Žďár, AN 16:42, +0 |
| 17:35 Svratka, AS → Žďár, AN 18:17 | 150: Svratka, AS 17:35, +0 |
| 17:42 Žďár, AN → Svratka, AS 18:23 | 150: Žďár, AN 17:42, +0 |
| 17:55 Svratka, AS → Herálec (okres Žďár) 18:05 | 150: Svratka, AS 17:35, -20 |
| 18:42 Žďár, AN → Svratka, AS 19:23 | 150: Žďár, AN 18:42, +0 |

Slots no real trip of the line is nearest to: 150 Svratka, AS 18:35, 150 Svratka, AS 19:35, 150 Žďár, AN 19:42.

### 151 – 842151

7 / 6, hourly at the real minutes, 1 bus.

Buses 1 → 1. **151** every 60, 1 bus: Žďár, AN 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 → Hamry nad Sázavou, Šlakhamry (18 min); Hamry nad Sázavou, Šlakhamry 12:00 13:00 14:00 15:00 16:00 17:00 18:00 19:00 → Žďár, AN (18 min).

| Real trip | Typed as |
|---|---|
| 12:00 Hamry nad Sázavou, Šlakhamry → Žďár, AN 12:18 | 151: Hamry nad Sázavou, Šlakhamry 12:00, +0 |
| 12:40 Žďár, AN → Hamry nad Sázavou, Šlakhamry 12:58 | 151: Žďár, AN 12:40, +0 |
| 13:00 Hamry nad Sázavou, Šlakhamry → Žďár, AN 13:18 | 151: Hamry nad Sázavou, Šlakhamry 13:00, +0 |
| 13:55 Žďár, AN → Hamry nad Sázavou, Šlakhamry 14:13 | 151: Žďár, AN 13:40, -15 |
| 14:15 Hamry nad Sázavou, Šlakhamry → Žďár, AN 14:33 | 151: Hamry nad Sázavou, Šlakhamry 14:00, -15 |
| 14:40 Žďár, AN → Hamry nad Sázavou, Šlakhamry 14:58 | 151: Žďár, AN 14:40, +0 |
| 15:00 Hamry nad Sázavou, Šlakhamry → Žďár, AN 15:18 | 151: Hamry nad Sázavou, Šlakhamry 15:00, +0 |
| 15:40 Žďár, AN → Hamry nad Sázavou, Šlakhamry 15:58 | 151: Žďár, AN 15:40, +0 |
| 16:00 Hamry nad Sázavou, Šlakhamry → Žďár, AN 16:18 | 151: Hamry nad Sázavou, Šlakhamry 16:00, +0 |
| 16:40 Žďár, AN → Hamry nad Sázavou, Šlakhamry 16:58 | 151: Žďár, AN 16:40, +0 |
| 17:40 Žďár, AN → Hamry nad Sázavou, Šlakhamry 17:58 | 151: Žďár, AN 17:40, +0 |
| 18:00 Hamry nad Sázavou, Šlakhamry → Žďár, AN 18:18 | 151: Hamry nad Sázavou, Šlakhamry 18:00, +0 |
| 19:40 Žďár, AN → Hamry nad Sázavou, Šlakhamry 19:58 | 151: Žďár, AN 19:40, +0 |

Slots no real trip of the line is nearest to: 151 Hamry nad Sázavou, Šlakhamry 17:00, 151 Hamry nad Sázavou, Šlakhamry 19:00, 151 Žďár, AN 18:40.

### 157 – 842157

Přibyslav 5 / 5, Velká Losenice 6 / 6, Sázava 7 / 6. Every 80 with 1 bus (37 + 36 minutes and 7 minutes of turns): 6 / 6. The minutes of 157, 158 and 180 were chosen together: distance to the real trips against the mean wait on the shared roads (157 with 158 at Přibyslav and Velká Losenice, 158 with 160 to Polnička, 180 with 182 and 185 at Nížkov, 157 with 180 at Sázava).

Buses 2 → 1. **157** every 80, 1 bus: Žďár, AN 13:09 14:29 15:49 17:09 18:29 19:49 → Přibyslav, Bechyňovo nám. (37 min); Přibyslav, Bechyňovo nám. 12:31 13:51 15:11 16:31 17:51 19:11 → Žďár, AN (36 min).

| Real trip | Typed as |
|---|---|
| 12:40 Přibyslav, Bechyňovo nám. → Žďár, AN 13:16 | 157: Přibyslav, Bechyňovo nám. 12:31, -9 |
| 13:30 Přibyslav, Bechyňovo nám. → Žďár, AN 14:06 | 157: Přibyslav, Bechyňovo nám. 13:51, +21 |
| 13:40 Žďár, AN → Velká Losenice 14:02 | 157: Žďár, AN 13:09, -31 |
| 14:05 Velká Losenice → Žďár, AN 14:29 | 157: Přibyslav, Bechyňovo nám. 13:51, +1 |
| 14:15 Žďár, AN → Přibyslav, Bechyňovo nám. 14:46 | 157: Žďár, AN 14:29, +14 |
| 14:40 Žďár, AN → Přibyslav, Bechyňovo nám. 15:17 | 157: Žďár, AN 14:29, -11 |
| 15:30 Přibyslav, Bechyňovo nám. → Žďár, AN 16:06 | 157: Přibyslav, Bechyňovo nám. 15:11, -19 |
| 15:40 Žďár, AN → Velká Losenice 16:02 | 157: Žďár, AN 15:49, +9 |
| 16:40 Žďár, AN → Přibyslav, Bechyňovo nám. 17:17 | 157: Žďár, AN 17:09, +29 |
| 17:25 Přibyslav, Bechyňovo nám. → Žďár, AN 18:01 | 157: Přibyslav, Bechyňovo nám. 17:51, +26 |
| 17:40 Žďár, AN → Přibyslav, Bechyňovo nám. 18:17 | 157: Žďár, AN 17:09, -31 |
| 19:25 Přibyslav, Bechyňovo nám. → Žďár, AN 20:01 | 157: Přibyslav, Bechyňovo nám. 19:11, -14 |
| 19:40 Žďár, AN → Přibyslav, Bechyňovo nám. 20:17 | 157: Žďár, AN 19:49, +9 |

Slots no real trip of the line is nearest to: 157 Přibyslav, Bechyňovo nám. 16:31, 157 Žďár, AN 18:29.

### 158 – 842158

Vepřová 5 / 6, Velká Losenice 4 / 6, Přibyslav 2 / 4. Every 80 with 2 buses: 6 / 6. Pořežín is a named part of Velká Losenice with one bus each way a day (out 14:43, back 4:33), so it has a line; its way back leaves at 15:59, so that it is the real 16:03 from Velká Losenice.

Buses 2 → 3. **158** every 80, 2 buses: Žďár, AN 12:30 13:50 15:10 16:30 17:50 19:10 → Přibyslav, Bechyňovo nám. (56 min); Přibyslav, Bechyňovo nám. 12:08 13:28 14:48 16:08 17:28 18:48 → Žďár, AN (57 min). **158 Pořežín** every 480, 1 bus: Žďár, AN 14:43 → Velká Losenice, Pořežín (43 min); Velká Losenice, Pořežín 15:59 → Žďár, AN (45 min).

| Real trip | Typed as |
|---|---|
| 12:21 Přibyslav, Bechyňovo nám. → Žďár, AN 13:18 | 158: Přibyslav, Bechyňovo nám. 12:08, -13 |
| 12:43 Žďár, AN → Velká Losenice 13:23 | 158: Žďár, AN 12:30, -13 |
| 13:43 Žďár, AN → Přibyslav, Bechyňovo nám. 14:24 | 158: Žďár, AN 13:50, +7 |
| 13:46 Velká Losenice → Žďár, AN 14:29 | 158: Přibyslav, Bechyňovo nám. 13:28, -3 |
| 14:36 Přibyslav, Bechyňovo nám. → Žďár, AN 15:33 | 158: Přibyslav, Bechyňovo nám. 14:48, +12 |
| 14:43 Žďár, AN → Velká Losenice, Pořežín 15:26 | 158 Pořežín: Žďár, AN 14:43, +0 |
| 16:03 Velká Losenice → Žďár, AN 16:42 | 158 Pořežín: Velká Losenice, Pořežín 15:59, -1 |
| 16:21 Přibyslav, Bechyňovo nám. → Žďár, AN 17:18 | 158: Přibyslav, Bechyňovo nám. 16:08, -13 |
| 16:43 Žďár, AN → Přibyslav, Bechyňovo nám. 17:39 | 158: Žďár, AN 16:30, -13 |
| 18:21 Přibyslav, Bechyňovo nám. → Žďár, AN 19:18 | 158: Přibyslav, Bechyňovo nám. 18:48, +27 |
| 18:43 Žďár, AN → Velká Losenice 19:23 | 158: Žďár, AN 19:10, +27 |

Slots no real trip of the line is nearest to: 158 Přibyslav, Bechyňovo nám. 17:28, 158 Žďár, AN 15:10, 158 Žďár, AN 17:50.

### 159 – 842159

One bus at the real minutes, two rows: Polnička – Světnov 14:16 and Světnov 14:17 – Žďár are run as one.

Buses 1 → 1. **159** every 480, 1 bus: Žďár, AN 13:28 → Polnička, obecní úřad (15 min); Polnička, obecní úřad 14:05 → Žďár, AN (30 min).

| Real trip | Typed as |
|---|---|
| 13:28 Žďár, AN → Polnička, obecní úřad 13:43 | 159: Žďár, AN 13:28, +0 |
| 14:05 Polnička, obecní úřad → Světnov, u mostu 14:16 | 159: Polnička, obecní úřad 14:05, +0 |
| 14:17 Světnov, u mostu → Žďár, AN 14:35 | 159: Polnička, obecní úřad 14:05, -1 |

### 154 – 842154

Matějov 4 / 3, Rosička 4 / 3. The marked run-on 154 – 156 at Nové Veselí 13:32 / 13:34 and its way back (13:43 / 13:44, 13:54 / 13:55) make four rows. The rounds 14:50 and 18:20 and the 16:20 to Rosička are one row on a bus of its own; on the joined line they would make six or seven rows. The road of the 14:50 by Česká Mez is taken for all three, because it is the only bus from there to Žďár.

Buses 1 → 2. **154 + 156** every 480, 1 bus: Žďár, AN 13:00 → Nové Veselí (32 min); Nové Veselí 13:34 → Kotlasy (9 min); Kotlasy 13:44 → Nové Veselí (10 min); Nové Veselí 13:55 → Žďár, AN (27 min). **154** every 480, 1 bus: Žďár, AN 14:50 16:20 18:20 → Žďár, AN (42 min).

| Real trip | Typed as |
|---|---|
| 13:00 Žďár, AN → Nové Veselí 13:32 | 154 + 156: Žďár, AN 13:00, +0 |
| 13:55 Nové Veselí → Žďár, AN 14:22 | 154 + 156: Nové Veselí 13:55, +0 |
| 14:50 Žďár, AN → Žďár, AN 15:32 | 154: Žďár, AN 14:50, +0 |
| 16:20 Žďár, AN → Rosička 16:37 | 154: Žďár, AN 16:20, +0 |
| 18:20 Žďár, AN → Žďár, AN 18:56 | 154: Žďár, AN 18:20, +0 |

### 155 – 842155

4 / 3, passing Pavlov 5 / 3. Every 120 gives 4 / 4 on 1 bus; the exact form gives 3 / 3 on 1 bus and leaves the 15:41 out.

Buses 1 → 1. **155** every 120, 1 bus: Žďár, AN 12:41 14:41 16:41 18:41 → Měřín, nám. (50 min); Měřín, nám. 13:51 15:51 17:51 19:51 → Žďár, AN (47 min).

| Real trip | Typed as |
|---|---|
| 12:31 Měřín, nám. → Žďár, AN 13:21 | 155: Žďár, AN 12:41, -2, ends on the way |
| 14:41 Žďár, AN → Měřín, nám. 15:27 | 155: Žďár, AN 14:41, +0 |
| 15:41 Žďár, AN → Pavlov (okres Žďár), I 16:13 | 155: Žďár, AN 14:41, -60 |
| 15:51 Měřín, nám. → Žďár, AN 16:38 | 155: Měřín, nám. 15:51, +0 |
| 16:41 Žďár, AN → Měřín, nám. 17:31 | 155: Žďár, AN 16:41, +0 |
| 17:51 Měřín, nám. → Žďár, AN 18:38 | 155: Měřín, nám. 17:51, +0 |
| 18:54 Žďár, AN → Měřín, nám. 19:44 | 155: Žďár, AN 18:41, -13 |

Slots no real trip of the line is nearest to: 155 Měřín, nám. 13:51, 155 Měřín, nám. 19:51.

### 156 – 842156

4 / 3 with the trip on the joined line. Every 160 with 1 bus, 3 / 3, at most 15 minutes off; it also parts the 12:25 from the 12:41 of 155.

Buses 1 → 1. **156** every 160, 1 bus: Žďár, AN 12:25 15:05 17:45 → Kotlasy (17 min); Kotlasy 12:46 15:26 18:06 → Žďár, AN (18 min).

| Real trip | Typed as |
|---|---|
| 12:40 Žďár, AN → Kotlasy 12:57 | 156: Žďár, AN 12:25, -15 |
| 13:01 Kotlasy → Žďár, AN 13:19 | 156: Kotlasy 12:46, -15 |
| 13:34 Nové Veselí → Kotlasy 13:43 | 154 + 156: Nové Veselí 13:34, +0 |
| 13:44 Kotlasy → Nové Veselí 13:54 | 154 + 156: Kotlasy 13:44, +0 |
| 14:50 Žďár, AN → Kotlasy 15:07 | 156: Žďár, AN 15:05, +15 |
| 15:11 Kotlasy → Žďár, AN 15:29 | 156: Kotlasy 15:26, +15 |
| 17:40 Žďár, AN → Kotlasy 17:57 | 156: Žďár, AN 17:45, +5 |

Slots no real trip of the line is nearest to: 156 Kotlasy 18:06.

### 180 – 842180

5 / 6, with 182 of Jihlavsko 7 / 8. Every 80 gives 6 / 6 with 2 buses, every 60 8 / 8 with 3, the exact form 6 / 6 with 3.

Buses 2 → 2. **180** every 80, 2 buses: Žďár, AN 12:05 13:25 14:45 16:05 17:25 18:45 → Jihlava, AN (65 min); Jihlava, AN 12:16 13:36 14:56 16:16 17:36 18:56 → Žďár, AN (66 min).

| Real trip | Typed as |
|---|---|
| 12:11 Jihlava, AN → Žďár, AN 13:17 | 180: Jihlava, AN 12:16, +5 |
| 13:11 Jihlava, AN → Žďár, AN 14:17 | 180: Jihlava, AN 13:36, +25 |
| 13:42 Žďár, AN → Jihlava, AN 14:47 | 180: Žďár, AN 13:25, -17 |
| 14:42 Žďár, AN → Jihlava, AN 15:47 | 180: Žďár, AN 14:45, +3 |
| 15:11 Jihlava, AN → Žďár, AN 16:17 | 180: Jihlava, AN 14:56, -15 |
| 15:42 Žďár, AN → Jihlava, AN 16:47 | 180: Žďár, AN 16:05, +23 |
| 16:11 Jihlava, AN → Žďár, AN 17:17 | 180: Jihlava, AN 16:16, +5 |
| 17:11 Jihlava, AN → Žďár, AN 18:17 | 180: Jihlava, AN 17:36, +25 |
| 17:42 Žďár, AN → Jihlava, AN 18:47 | 180: Žďár, AN 17:25, -17 |
| 18:42 Žďár, AN → Polná, AS 19:18 | 180: Žďár, AN 18:45, +3 |
| 19:11 Jihlava, AN → Žďár, AN 20:17 | 180: Jihlava, AN 18:56, -15 |

Slots no real trip of the line is nearest to: 180 Žďár, AN 12:05.

### 185 – 842185

Žďár – Poděšín 6 / 6 (7 to Nové Veselí), Přibyslav 3 / 3, Hřiště 2 / 2. Every 120 to Hřiště in even hours and every 120 to Poděšín in odd hours: 8 / 8 with 2 + 1 buses, the same as the exact form; 15 minutes off at most on the long line (back at the :25 that two of the three real buses keep at Přibyslav), the 19:03 from Poděšín is the 18:55 of the bus from Hřiště. A turn of 2 minutes at both ends of the long line would need 1 bus, but then it leaves Přibyslav at :47 in odd hours, 38 to 53 minutes from the real ones.

Buses 3 → 3. **185** every 120, 2 buses: Žďár, AN 12:42 14:42 16:42 18:42 → Přibyslav, Hřiště (58 min); Přibyslav, Hřiště 12:20 14:20 16:20 18:20 → Žďár, AN (58 min). **185 Poděšín** every 120, 1 bus: Žďár, AN 13:42 15:42 17:42 19:42 → Poděšín (21 min); Poděšín 12:05 14:05 16:05 18:05 → Žďár, AN (23 min).

| Real trip | Typed as |
|---|---|
| 12:25 Přibyslav, Bechyňovo nám. → Žďár, AN 13:18 | 185: Přibyslav, Hřiště 12:20, +0 |
| 12:27 Žďár, AN → Přibyslav, Bechyňovo nám. 13:19 | 185: Žďár, AN 12:42, +15 |
| 13:40 Přibyslav, Bechyňovo nám. → Přibyslav, Hřiště 13:45 | 185: Žďár, AN 12:42, -8 |
| 13:42 Žďár, AN → Poděšín 14:03 | 185 Poděšín: Žďár, AN 13:42, +0 |
| 13:50 Přibyslav, Hřiště → Přibyslav, Bechyňovo nám. 13:55 | 185: Přibyslav, Hřiště 14:20, +30 |
| 14:05 Poděšín → Žďár, AN 14:28 | 185 Poděšín: Poděšín 14:05, +0 |
| 14:40 Přibyslav, Bechyňovo nám. → Žďár, AN 15:33 | 185: Přibyslav, Hřiště 14:20, -15 |
| 14:42 Žďár, AN → Přibyslav, Hřiště 15:40 | 185: Žďár, AN 14:42, +0 |
| 15:40 Přibyslav, Hřiště → Přibyslav, Bechyňovo nám. 15:45 | 185: Přibyslav, Hřiště 16:20, +40 |
| 15:42 Žďár, AN → Poděšín 16:03 | 185 Poděšín: Žďár, AN 15:42, +0 |
| 16:05 Poděšín → Žďár, AN 16:28 | 185 Poděšín: Poděšín 16:05, +0 |
| 16:25 Přibyslav, Bechyňovo nám. → Žďár, AN 17:18 | 185: Přibyslav, Hřiště 16:20, +0 |
| 16:42 Žďár, AN → Přibyslav, Bechyňovo nám. 17:29 | 185: Žďár, AN 16:42, +0 |
| 18:42 Žďár, AN → Poděšín 19:03 | 185: Žďár, AN 18:42, +0 |
| 19:03 Poděšín → Žďár, AN 19:26 | 185: Přibyslav, Hřiště 18:20, -6 |
| 19:42 Žďár, AN → Nové Veselí 19:51 | 185 Poděšín: Žďár, AN 19:42, +0 |

Slots no real trip of the line is nearest to: 185 Poděšín Poděšín 12:05, 185 Poděšín Poděšín 18:05, 185 Poděšín Žďár, AN 17:42.

### 200 – 842200

7 / 8. Every 60. At the real minutes the bus comes in at Žďár 4 minutes after the departure and waits 56, so 3 buses; :32 and :37 save one. The one fast trip (14:09, 9 of 18 stops) is counted in.

Buses 3 → 2. **200** every 60, 2 buses: Žďár, AN 12:32 13:32 14:32 15:32 16:32 17:32 18:32 19:32 → Jihlava, AN (52 min); Jihlava, AN 12:37 13:37 14:37 15:37 16:37 17:37 18:37 19:37 → Žďár, AN (53 min).

| Real trip | Typed as |
|---|---|
| 12:28 Žďár, AN → Jihlava, AN 13:20 | 200: Žďár, AN 12:32, +4 |
| 12:39 Jihlava, AN → Žďár, AN 13:32 | 200: Jihlava, AN 12:37, -2 |
| 13:28 Žďár, AN → Jihlava, AN 14:20 | 200: Žďár, AN 13:32, +4 |
| 13:39 Jihlava, AN → Žďár, AN 14:32 | 200: Jihlava, AN 13:37, -2 |
| 14:09 Jihlava, AN → Žďár, AN 14:56 | 200: Jihlava, AN 14:37, +28 |
| 14:28 Žďár, AN → Jihlava, AN 15:20 | 200: Žďár, AN 14:32, +4 |
| 14:39 Jihlava, AN → Žďár, AN 15:32 | 200: Jihlava, AN 14:37, -2 |
| 15:28 Žďár, AN → Jihlava, AN 16:20 | 200: Žďár, AN 15:32, +4 |
| 15:39 Jihlava, AN → Žďár, AN 16:32 | 200: Jihlava, AN 15:37, -2 |
| 16:28 Žďár, AN → Jihlava, AN 17:20 | 200: Žďár, AN 16:32, +4 |
| 16:39 Jihlava, AN → Žďár, AN 17:32 | 200: Jihlava, AN 16:37, -2 |
| 17:28 Žďár, AN → Jihlava, AN 18:20 | 200: Žďár, AN 17:32, +4 |
| 17:39 Jihlava, AN → Žďár, AN 18:32 | 200: Jihlava, AN 17:37, -2 |
| 18:28 Žďár, AN → Jihlava, AN 19:20 | 200: Žďár, AN 18:32, +4 |
| 18:39 Jihlava, AN → Žďár, AN 19:32 | 200: Jihlava, AN 18:37, -2 |

Slots no real trip of the line is nearest to: 200 Jihlava, AN 19:37, 200 Žďár, AN 19:32.

### MHD Žďár 1 – 845001

The 14:50 of line 6 is the way back of line 1 (0 to 1 minute later at the same stop). Joined 1 bus with three rows; apart line 1 needs an empty way back and line 6 a second bus: 3 buses for the two lines instead of 2.

Buses 1 → 1. **MHD Žďár 1 + 6** every 480, 1 bus: Žďár, AN 14:05 → Žďár, Jihlavská HETTICH (3 min); Žďár, Jihlavská HETTICH 14:17 → Žďár, Tokoz (32 min); Žďár, Tokoz 14:50 → Žďár, AN (32 min).

| Real trip | Typed as |
|---|---|
| 14:05 Žďár, AN → Žďár, Jihlavská HETTICH 14:08 | MHD Žďár 1 + 6: Žďár, AN 14:05, +0 |
| 14:17 Žďár, Jihlavská HETTICH → Žďár, Tokoz 14:49 | MHD Žďár 1 + 6: Žďár, Jihlavská HETTICH 14:17, +0 |

### MHD Žďár 2 – 845002

8 / 8, exact.

Buses 1 → 1. **MHD Žďár 2** every 60, 1 bus: Žďár, AN 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 → Žďár, Pilská nádrž (18 min); Žďár, Pilská nádrž 12:00 13:00 14:00 15:00 16:00 17:00 18:00 19:00 → Žďár, AN (18 min).

| Real trip | Typed as |
|---|---|
| 12:00 Žďár, Pilská nádrž → Žďár, AN 12:18 | MHD Žďár 2: Žďár, Pilská nádrž 12:00, +0 |
| 12:40 Žďár, AN → Žďár, Pilská nádrž 12:58 | MHD Žďár 2: Žďár, AN 12:40, +0 |
| 13:00 Žďár, Pilská nádrž → Žďár, AN 13:18 | MHD Žďár 2: Žďár, Pilská nádrž 13:00, +0 |
| 13:40 Žďár, AN → Žďár, Pilská nádrž 13:58 | MHD Žďár 2: Žďár, AN 13:40, +0 |
| 14:00 Žďár, Pilská nádrž → Žďár, AN 14:18 | MHD Žďár 2: Žďár, Pilská nádrž 14:00, +0 |
| 14:40 Žďár, AN → Žďár, Pilská nádrž 14:58 | MHD Žďár 2: Žďár, AN 14:40, +0 |
| 15:00 Žďár, Pilská nádrž → Žďár, AN 15:18 | MHD Žďár 2: Žďár, Pilská nádrž 15:00, +0 |
| 15:40 Žďár, AN → Žďár, Pilská nádrž 15:58 | MHD Žďár 2: Žďár, AN 15:40, +0 |
| 16:00 Žďár, Pilská nádrž → Žďár, AN 16:18 | MHD Žďár 2: Žďár, Pilská nádrž 16:00, +0 |
| 16:40 Žďár, AN → Žďár, Pilská nádrž 16:58 | MHD Žďár 2: Žďár, AN 16:40, +0 |
| 17:00 Žďár, Pilská nádrž → Žďár, AN 17:18 | MHD Žďár 2: Žďár, Pilská nádrž 17:00, +0 |
| 17:40 Žďár, AN → Žďár, Pilská nádrž 17:58 | MHD Žďár 2: Žďár, AN 17:40, +0 |
| 18:00 Žďár, Pilská nádrž → Žďár, AN 18:18 | MHD Žďár 2: Žďár, Pilská nádrž 18:00, +0 |
| 18:40 Žďár, AN → Žďár, Pilská nádrž 18:58 | MHD Žďár 2: Žďár, AN 18:40, +0 |
| 19:00 Žďár, Pilská nádrž → Žďár, AN 19:18 | MHD Žďár 2: Žďár, Pilská nádrž 19:00, +0 |
| 19:40 Žďár, AN → Žďár, Pilská nádrž 19:58 | MHD Žďár 2: Žďár, AN 19:40, +0 |

### MHD Žďár 3 – 845003

One round one way, three the other: four rows of one round each, 1 bus, exact. By the operator's notes the 15:10 and 18:10 leave out HETTICH, though the minutes are printed; the 13:09 ends there, but its bus has to come back to the bus station (13:46 in the same file), so the row runs on.

Buses 1 → 1. **MHD Žďár 3** every 480, 1 bus: Žďár, AN 13:09 → Žďár, AN (37 min); Žďár, AN 14:10 → Žďár, AN (30 min); Žďár, AN 15:10 → Žďár, AN (30 min); Žďár, AN 18:10 → Žďár, AN (30 min).

| Real trip | Typed as |
|---|---|
| 13:09 Žďár, AN → Žďár, AN 13:46 | MHD Žďár 3: Žďár, AN 13:09, +0 |
| 14:10 Žďár, AN → Žďár, AN 14:40 | MHD Žďár 3: Žďár, AN 14:10, +0 |
| 15:10 Žďár, AN → Žďár, AN 15:40 | MHD Žďár 3: Žďár, AN 15:10, +0 |
| 18:10 Žďár, AN → Žďár, AN 18:40 | MHD Žďár 3: Žďár, AN 18:10, +0 |

### MHD Žďár 4 – 845004

7, hourly. Its 12:50 runs on as the 13:23 of 9 with a mark; dropped, see Run-ons.

Buses 1 → 1. **MHD Žďár 4** every 60, 1 bus: Žďár, AN 12:50 13:50 14:50 15:50 16:50 17:50 18:50 19:50 → Žďár, AN (27 min).

| Real trip | Typed as |
|---|---|
| 12:50 Žďár, AN → Žďár, AN 13:17 | MHD Žďár 4: Žďár, AN 12:50, +0 |
| 13:50 Žďár, AN → Žďár, AN 14:17 | MHD Žďár 4: Žďár, AN 13:50, +0 |
| 14:50 Žďár, AN → Žďár, AN 15:17 | MHD Žďár 4: Žďár, AN 14:50, +0 |
| 15:50 Žďár, AN → Žďár, AN 16:17 | MHD Žďár 4: Žďár, AN 15:50, +0 |
| 16:50 Žďár, AN → Žďár, AN 17:17 | MHD Žďár 4: Žďár, AN 16:50, +0 |
| 17:50 Žďár, AN → Žďár, AN 18:17 | MHD Žďár 4: Žďár, AN 17:50, +0 |
| 18:50 Žďár, AN → Žďár, AN 19:17 | MHD Žďár 4: Žďár, AN 18:50, +0 |

Slots no real trip of the line is nearest to: MHD Žďár 4 Žďár, AN 19:50.

### MHD Žďár 5 – 845005

6, hourly; none after 17:13.

Buses 1 → 1. **MHD Žďár 5** every 60, 1 bus: Žďár, AN 12:13 13:13 14:13 15:13 16:13 17:13 18:13 19:13 → Žďár, AN (34 min).

| Real trip | Typed as |
|---|---|
| 12:13 Žďár, AN → Žďár, AN 12:47 | MHD Žďár 5: Žďár, AN 12:13, +0 |
| 13:13 Žďár, AN → Žďár, AN 13:47 | MHD Žďár 5: Žďár, AN 13:13, +0 |
| 14:13 Žďár, AN → Žďár, AN 14:47 | MHD Žďár 5: Žďár, AN 14:13, +0 |
| 15:13 Žďár, AN → Žďár, AN 15:47 | MHD Žďár 5: Žďár, AN 15:13, +0 |
| 16:13 Žďár, AN → Žďár, AN 16:47 | MHD Žďár 5: Žďár, AN 16:13, +0 |
| 17:13 Žďár, AN → Žďár, AN 17:47 | MHD Žďár 5: Žďár, AN 17:13, +0 |

Slots no real trip of the line is nearest to: MHD Žďár 5 Žďár, AN 18:13, MHD Žďár 5 Žďár, AN 19:13.

### MHD Žďár 6 – 845006

2 / 2 beside the 14:50. Both to Tokoz, two rows, 1 bus.

Buses 1 → 1. **MHD Žďár 6** every 480, 1 bus: Žďár, AN 13:00 16:10 → Žďár, Tokoz (32 min); Žďár, Tokoz 13:55 16:44 → Žďár, AN (32 min).

| Real trip | Typed as |
|---|---|
| 13:00 Žďár, AN → Žďár, Tokoz 13:32 | MHD Žďár 6: Žďár, AN 13:00, +0 |
| 13:55 Žďár, Tokoz → Žďár, AN 14:27 | MHD Žďár 6: Žďár, Tokoz 13:55, +0 |
| 14:50 Žďár, Tokoz → Žďár, AN 15:22 | MHD Žďár 1 + 6: Žďár, Tokoz 14:50, +0 |
| 16:10 Žďár, AN → Žďár, Zelená hora, hřbitov 16:37 | MHD Žďár 6: Žďár, AN 16:10, +0 |
| 16:40 Žďár, Zelená hora, hřbitov → Žďár, AN 17:07 | MHD Žďár 6: Žďár, Tokoz 16:44, +9 |

### MHD Žďár 7 – 845007

1 / 1, exact.

Buses 1 → 1. **MHD Žďár 7** every 480, 1 bus: Žďár, AN 13:27 → Žďár, Tokoz (10 min); Žďár, Tokoz 14:00 → Žďár, AN (10 min).

| Real trip | Typed as |
|---|---|
| 13:27 Žďár, AN → Žďár, Tokoz 13:37 | MHD Žďár 7: Žďár, AN 13:27, +0 |
| 14:00 Žďár, Tokoz → Žďár, AN 14:10 | MHD Žďár 7: Žďár, Tokoz 14:00, +0 |

### MHD Žďár 8 – 845008

8, exact.

Buses 1 → 1. **MHD Žďár 8** every 60, 1 bus: Žďár, AN 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 → Žďár, AN (30 min).

| Real trip | Typed as |
|---|---|
| 12:40 Žďár, AN → Žďár, AN 13:10 | MHD Žďár 8: Žďár, AN 12:40, +0 |
| 13:40 Žďár, AN → Žďár, AN 14:10 | MHD Žďár 8: Žďár, AN 13:40, +0 |
| 14:40 Žďár, AN → Žďár, AN 15:10 | MHD Žďár 8: Žďár, AN 14:40, +0 |
| 15:40 Žďár, AN → Žďár, AN 16:10 | MHD Žďár 8: Žďár, AN 15:40, +0 |
| 16:40 Žďár, AN → Žďár, AN 17:10 | MHD Žďár 8: Žďár, AN 16:40, +0 |
| 17:40 Žďár, AN → Žďár, AN 18:10 | MHD Žďár 8: Žďár, AN 17:40, +0 |
| 18:40 Žďár, AN → Žďár, AN 19:10 | MHD Žďár 8: Žďár, AN 18:40, +0 |
| 19:40 Žďár, AN → Žďár, AN 20:10 | MHD Žďár 8: Žďár, AN 19:40, +0 |

### MHD Žďár 9 – 845009

Two rounds on two roads at the shift change, exact. HETTICH and Jamská are on line 3 too, but a shift trip keeps its minute.

Buses 0 → 1. **MHD Žďár 9** every 480, 1 bus: Žďár, AN 13:23 → Žďár, AN (15 min); Žďár, AN 14:08 → Žďár, AN (27 min).

| Real trip | Typed as |
|---|---|
| 13:23 Žďár, AN → Žďár, AN 13:38 | MHD Žďár 9: Žďár, AN 13:23, +0 |
| 14:08 Žďár, AN → Žďár, AN 14:35 | MHD Žďár 9: Žďár, AN 14:08, +0 |

### MHD Nové Město 1 – 845101

2, exact. The draft had lines 1, 2, 3 and 5 on one bus with 14 rows.

Buses 1 → 1. **MHD Nové Město 1** every 480, 1 bus: Nové Město, Dopravní terminál 13:10 15:05 → Nové Město, Dopravní terminál (22 min).

| Real trip | Typed as |
|---|---|
| 13:10 Nové Město, Dopravní terminál → Nové Město, Dopravní terminál 13:28 | MHD Nové Město 1: Nové Město, Dopravní terminál 13:10, +0 |
| 15:05 Nové Město, Dopravní terminál → Nové Město, Dopravní terminál 15:27 | MHD Nové Město 1: Nové Město, Dopravní terminál 15:05, +0 |

### MHD Nové Město 2 – 845102

8 rounds and a trip to MEDIN and back: every 60 at :30, the minute of four of them. The road of the 15:30, which has every stop but Německého and Blažíčkova (on line 1).

Buses 0 → 1. **MHD Nové Město 2** every 60, 1 bus: Nové Město, Dopravní terminál 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30 → Nové Město, Dopravní terminál (21 min).

| Real trip | Typed as |
|---|---|
| 12:40 Nové Město, Dopravní terminál → Nové Město, Dopravní terminál 12:54 | MHD Nové Město 2: Nové Město, Dopravní terminál 12:30, -10 |
| 13:30 Nové Město, Dopravní terminál → Nové Město, Dopravní terminál 13:48 | MHD Nové Město 2: Nové Město, Dopravní terminál 13:30, +0 |
| 14:00 Nové Město, Dopravní terminál → Nové Město, Dopravní terminál 14:21 | MHD Nové Město 2: Nové Město, Dopravní terminál 13:30, -30 |
| 14:30 Nové Město, Dopravní terminál → Nové Město, Dopravní terminál 14:44 | MHD Nové Město 2: Nové Město, Dopravní terminál 14:30, +0 |
| 15:30 Nové Město, Dopravní terminál → Nové Město, Dopravní terminál 15:51 | MHD Nové Město 2: Nové Město, Dopravní terminál 15:30, +0 |
| 17:00 Nové Město, Dopravní terminál → Nové Město, Dopravní terminál 17:17 | MHD Nové Město 2: Nové Město, Dopravní terminál 16:30, -30 |
| 17:30 Nové Město, Dopravní terminál → Nové Město, Dopravní terminál 17:47 | MHD Nové Město 2: Nové Město, Dopravní terminál 17:30, +0 |
| 17:50 Nové Město, Dopravní terminál → Nové Město, Dopravní terminál 18:10 | MHD Nové Město 2: Nové Město, Dopravní terminál 17:30, -20 |
| 18:48 Nové Město, centrum → Nové Město, MEDIN 18:55 | left off |
| 18:58 Nové Město, MEDIN → Nové Město, centrum 19:04 | MHD Nové Město 2: Nové Město, Dopravní terminál 18:30, -20 |

Slots no real trip of the line is nearest to: MHD Nové Město 2 Nové Město, Dopravní terminál 19:30.

### MHD Nové Město 3 – 845103

3, exact. The road by Polní, which no other line serves.

Buses 0 → 1. **MHD Nové Město 3** every 480, 1 bus: Nové Město, Dopravní terminál 12:55 13:50 15:55 → Nové Město, Dopravní terminál (15 min).

| Real trip | Typed as |
|---|---|
| 12:55 Nové Město, Dopravní terminál → Nové Město, Dopravní terminál 13:10 | MHD Nové Město 3: Nové Město, Dopravní terminál 12:55, +0 |
| 13:50 Nové Město, Dopravní terminál → Nové Město, Dopravní terminál 13:58 | MHD Nové Město 3: Nové Město, Dopravní terminál 13:50, +0 |
| 15:55 Nové Město, Dopravní terminál → Nové Město, Dopravní terminál 16:10 | MHD Nové Město 3: Nové Město, Dopravní terminál 15:55, +0 |

### Coach 843168 – 843168

0 / 1 in the afternoon, 5:50 out in the morning. Both rows at the real minutes, as 610001 on Hradecko · Jičínsko.

Buses 1 → 2. **Coach 843168** every 480, 2 buses: Žďár, AN 13:50 → Hradec Králové, Terminál HD (130 min); Hradec Králové, Terminál HD 14:00 → Žďár, AN (130 min).

| Real trip | Typed as |
|---|---|
| 14:00 Hradec Králové, Terminál HD → Žďár, AN 16:10 | Coach 843168: Hradec Králové, Terminál HD 14:00, +0 |

Slots no real trip of the line is nearest to: Coach 843168 Žďár, AN 13:50.

## Run-ons

`through-links.tsv` has the six links whose second trip leaves 12:00-20:00.

- **139 + 119 + 118, typed.** The three marked trips close into one round: Nové Město 13:45 (139), Dolní Bobrová 14:12 (119), Žďár 15:42 (119), Radešínská Svratka 16:11 (118), Nové Město 16:22. Four rows, 1 bus, every minute real. Apart, the 13:45 fits on no other bus of 139 and the 14:12 and 15:42 need a bus on 119.
- **139 to 119 at 16:35, dropped.** It ends at Moravec, 6 minutes beyond Dolní Bobrová. On the round above it would make more than six rows, and the bus is in Nové Město at 16:22, after the 16:05. On line 139 it needs two more rows and a second bus: the bus of the 14:55 leaves Dolní Bobrová at 15:20, 3 minutes after it comes in.
- **154 + 156, typed**, four rows, 1 bus.
- **200 to 130 at 15:02, dropped.** One link in the afternoon between two hourly lines; joined it is a new every-480 line beside them, with a second bus leaving at :05.
- **MHD Žďár 4 to 9 at 13:23, dropped.** Marked "bez přestupu" once in the afternoon (and at 5:22 and 21:17). Line 4 is hourly, so the join would be a new every-480 line beside it.

Without a mark, one line: MHD Žďár 1 + 6 (A out, B back, saves a bus). Not joined: 118 13:40 to Ostrov 14:12 and 110 from there at 14:16; 157 to Velká Losenice 16:02 and 158 from there at 16:03; MHD Nové Město 1, 2, 3 and 5.

## Checks

- `authoring/check_design.py`: no real trip typed twice, every line runs six days with its buses and no slot is left empty, no stop pair that no real trip makes, typed values (real − 61) mod every, at the four points where the number changes (real − 60). Turns of 1 minute, all as the real bus does: 135 Odranec 13:22 / 13:23, 142 Sněžné 15:37 / 15:38, 143 Lhotka 14:01 / 14:02, 156 Kotlasy 13:43 / 13:44, 154 Nové Veselí 13:54 / 13:55, MHD Žďár 1 + 6 Tokoz 14:49 / 14:50.
- `audit/share_check.py` over the seven pages: no place on our lines loses a third.
- `registers/PLK/settle_check.py --min 2` over the seven pages, Chrudimsko, Svitavsko and Brno-venkov: of our trips only the turn-off to Trhonice (exception) and Přibyslavice / Velká Bíteš from Brno (our one trip is typed, 100 and 401 are short). Short by one, each with its sentence: Pavlov, Znětínek (155, 11:41 and 15:41), Újezd to Měřín and Březí from Měřín (155, roads), Moravec from Dolní Bobrová (119), Lhotka (143), Spělkov to Žďár (143), Svratka, Herálec, Cikháj, Světnov (150, 14:12), Česká Mez (157), Nová Ves (145, 14:50), Podolí to Nové Město (145), Petrovice to Hodíškov (118), Veselíčko to Bystřice (130, 19:45). Jihlava – Polná 17 for 18: 181 of Jihlavsko.
- `registers/PLK/far_check.py`: 118/7, 119/25, 135/29 and /33 (Trhonice), 136/19 and /23, 143/18, /19, /24, /25, 145/15 and /21, 155/5, /7, /9, /10. Each is on its card or under To check.
- `registers/VYS/places_check.py`: no place without a line; the two stops are the Trhonice turn-off and "Bobrůvka" (4:33 and 19:11 of 139) beside Bobrůvka, obecní úřad on 145.
- `audit/fast_check.py`: three single trips (130 13:52, 135 18:03, 200 14:09); the first two only take a short road, the third is named on its card.
- `registers/PAK/oneway_check.py`: 155 at Bohdalov (4 for 6, two of them leave before noon or go by the other road), 117 by the Radostín school, the short road of 135, HETTICH – Jihlavská ZDAR (MHD Žďár 3 by the operator's notes), hospital – Tyršova (MHD Nové Město 2, 8 for 10 with an evening trip and one of 136).
- `audit/double_check.py`: 110 with 117 at 12:38 / 14:38 (both real minutes, :38 and :37), 110 Brno with 117 at 17:38 (117 has no real 17:37).
- `audit/spacing_check.py`: no pair of this page. By hand, mean wait at every stretch: longer by 3 minutes or more only Jihlava – Henčov (17 to 21, 180 with 181), Bohdalov – zdravotní středisko (51 to 60, 155), HETTICH – Jihlavská ZDAR (the operator's notes), and two artefacts of rings that pass a stop twice (154 at Matějov, MHD Žďár 5 at Havlíčkovo náměstí).
- `audit-step4`, `audit-branch`, `audit-path`, `audit-passing`: the interval rows with bent minutes fail Step 4 by design (145, 155, 156, 157, 158, 180, 185, 144, 136); the exact rows with a made-up way back show EMPTY. The other flags are the trips listed above line by line.

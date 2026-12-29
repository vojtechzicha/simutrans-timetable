# Strakonicko: what was typed and why (timetable of Tue 12 Jan 2027)

Timetable: CIS JŘ export of 25 Dec 2026. Nothing was designed here before and no line is built. Lines of other pages that share the roads: 472, 477, 496 (Příbramsko), 446, 460 (Plzeň-jih), 934, 938, 950, 956, 977 (Klatovsko), 805, 807, 808, 810, 815, 871, 875 (Písecko), 625, 757 (Prachaticko), 151, 755, 899 (Českobudějovicko and Písecko).
Two stops had two names: the town line 83 writes "Střela" and the town lines "ul.5.května", the regional lines "Strakonice,Střela" and "Strakonice,5.května". Both are one stop here (stop_name_fixed in set_config.py).
No run-on of the timetable leaves between 12:00 and 20:00, so through-links.tsv holds its header only.

## Totals

37 public lines with a card, 44 Simutrans lines, 94 timed rows, 198 typed values, 52 buses, 26 lines every 480. 

## Line by line

### 705 – Strakonice-Vodňany-Číčenice

6 / 8, S :35 or :40, Číčenice :35 or :40 but for the 18:50: hourly with 2 buses, as many as the exact form, S :35 and Číčenice :40 at most 5 and 10 minutes off. All by the school in Vodňany and the stop PT (5 of 6 out, 6 of 8 back). The turn-off to Křtětice (1 / 2) needs no line: the village is on 871 (Písecko, 8 typed calls, 6 real). Two lines every 120 with one of them by the turn-off cost no bus, but take half the buses from the school (5 and 6 real, 4 typed). The way back runs the road of the 19:40, 43 minutes like the 12:35, 13:40 and 14:35, because it also calls at Povážská škola and Volyňská, as four of the eight do. With the slowest trips (48 out, 53 back) 17 and 2 minutes are left.

- **705** every 60, 2 buses: Strakonice, autobusové nádraží 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 → Číčenice, žst (42 min); Číčenice, žst 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 → Strakonice, autobusové nádraží (43 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 14 | 12:35 Číčenice, žst → Strakonice, autobusové nádraží 13:18 | 705: Číčenice, žst 12:40, +5 min |
| 15 | 12:40 Strakonice, autobusové nádraží → Číčenice, žst 13:22 | 705: Strakonice, autobusové nádraží 12:35, -5 min |
| 17 | 13:35 Strakonice, autobusové nádraží → Číčenice, žst 14:17 | 705: Strakonice, autobusové nádraží 13:35, +0 min |
| 16 | 13:40 Číčenice, žst → Strakonice, autobusové nádraží 14:23 | 705: Číčenice, žst 13:40, +0 min |
| 18 | 14:35 Číčenice, žst → Strakonice, autobusové nádraží 15:18 | 705: Číčenice, žst 14:40, +5 min |
| 19 | 14:40 Strakonice, autobusové nádraží → Číčenice, žst 15:28 | 705: Strakonice, autobusové nádraží 14:35, -5 min |
| 21 | 15:35 Strakonice, autobusové nádraží → Číčenice, žst 16:17 | 705: Strakonice, autobusové nádraží 15:35, +0 min |
| 20 | 15:40 Číčenice, žst → Strakonice, autobusové nádraží 16:33 | 705: Číčenice, žst 15:40, +0 min |
| 22 | 16:35 Číčenice, žst → Strakonice, autobusové nádraží 17:26 | 705: Číčenice, žst 16:40, +5 min |
| 23 | 16:39 Strakonice, autobusové nádraží → Číčenice, žst 17:22 | 705: Strakonice, autobusové nádraží 16:35, -4 min |
| 24 | 17:40 Číčenice, žst → Strakonice, autobusové nádraží 18:24 | 705: Číčenice, žst 17:40, +0 min |
| 25 | 18:40 Strakonice, autobusové nádraží → Číčenice, žst 19:22 | 705: Strakonice, autobusové nádraží 18:35, -5 min |
| 26 | 18:50 Číčenice, žst → Strakonice, autobusové nádraží 19:35 | 705: Číčenice, žst 18:40, -10 min |
| 28 | 19:40 Číčenice, žst → Strakonice, autobusové nádraží 20:23 | 705: Číčenice, žst 19:40, +0 min |

Typed departures no real trip is nearest to: 705 Strakonice, autobusové nádraží 17:35, 705 Strakonice, autobusové nádraží 19:35.

### 706 – Strakonice-Paračov-Bavorov

2 / 2 exact, one bus. Named with what it costs beyond Čepřovice. The 11:19 from S comes round at 19:19, when the one bus is at Bavorov (19:16), so it needs a second bus.

- **706** every 480, 1 bus: Strakonice, autobusové nádraží 14:55 18:20 → Bavorov, nám. (56 min); Bavorov, nám. 12:15 16:15 → Strakonice, autobusové nádraží (55 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 8 | 12:15 Bavorov, nám. → Strakonice, autobusové nádraží 13:10 | 706: Bavorov, nám. 12:15, +0 min |
| 5 | 14:55 Strakonice, autobusové nádraží → Bavorov, nám. 15:51 | 706: Strakonice, autobusové nádraží 14:55, +0 min |
| 10 | 16:15 Bavorov, nám. → Strakonice, autobusové nádraží 17:10 | 706: Bavorov, nám. 16:15, +0 min |
| 7 | 18:20 Strakonice, autobusové nádraží → Bavorov, nám. 19:15 | 706: Strakonice, autobusové nádraží 18:20, +0 min |

### 707 – Strakonice-Paračov-Cehnice

3 / 2, exact with one bus. Every 120 would send a 707 out at 18:20 together with 706 for Paračov. The third way back is the 11:45, 12 minutes early (19:33), so that the bus is at S for the 12:20.

- **707** every 480, 1 bus: Strakonice, autobusové nádraží 12:20 14:20 16:20 → Cehnice (24 min); Cehnice 13:10 15:08 19:33 → Strakonice, autobusové nádraží (42 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 5 | 12:20 Strakonice, autobusové nádraží → Cehnice 12:45 | 707: Strakonice, autobusové nádraží 12:20, +0 min |
| 6 | 13:10 Cehnice → Strakonice, autobusové nádraží 13:51 | 707: Cehnice 13:10, +0 min |
| 7 | 14:20 Strakonice, autobusové nádraží → Cehnice 14:44 | 707: Strakonice, autobusové nádraží 14:20, +0 min |
| 8 | 15:08 Cehnice → Strakonice, autobusové nádraží 15:50 | 707: Cehnice 15:08, +0 min |
| 9 | 16:20 Strakonice, autobusové nádraží → Cehnice 16:45 | 707: Strakonice, autobusové nádraží 16:20, +0 min |

Typed departures no real trip is nearest to: 707 Cehnice 19:33.

### 709 – Strakonice-Hoštice-Volyně-Litochovice-Předslavice

From S 2 and the 11:40; to S 2 from Předslavice and the 14:04 from Volyně. Exact, three each way. The 14:04 is typed from Předslavice at 13:40 (its Volyně minute is kept): one pair of ends and two rows; a line of its own S – Volyně needs the second bus too. Every 120 with one bus (S :40 even, Předslavice :40 odd) loses the 12:40 by an hour: 709 is the only line of Hoštice, Milejovice and Litochovice.

- **709** every 480, 2 buses: Strakonice, autobusové nádraží 14:40 16:40 19:40 → Předslavice (55 min); Předslavice 12:40 13:40 15:40 → Strakonice, autobusové nádraží (55 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 10 | 12:40 Předslavice → Strakonice, autobusové nádraží 13:35 | 709: Předslavice 12:40, +0 min |
| 12 | 14:04 Volyně, nám. → Strakonice, autobusové nádraží 14:35 | 709: Předslavice 13:40, +2 min |
| 9 | 14:40 Strakonice, autobusové nádraží → Předslavice 15:35 | 709: Strakonice, autobusové nádraží 14:40, +0 min |
| 14 | 15:40 Předslavice → Strakonice, autobusové nádraží 16:35 | 709: Předslavice 15:40, +0 min |
| 11 | 16:40 Strakonice, autobusové nádraží → Předslavice 17:35 | 709: Strakonice, autobusové nádraží 16:40, +0 min |

Typed departures no real trip is nearest to: 709 Strakonice, autobusové nádraží 19:40.

### 710 – Strakonice-Volyně-Čkyně-Vimperk

4 / 3. Every 120, one bus, nothing more than 10 minutes away. S :15 and :20 are twice each; Vimperk :10 lies between 13:00, 15:20 and 17:05. Out on the road of the 5:35 (50 minutes, its own time): Malenice has no other bus of the day. The bus has 18 minutes left at S and 5 at Vimperk, also with it.

- **710** every 120, 1 bus: Strakonice, autobusové nádraží 12:15 14:15 16:15 18:15 → Vimperk, autobusové nádraží (50 min); Vimperk, autobusové nádraží 13:10 15:10 17:10 19:10 → Strakonice, autobusové nádraží (47 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 5 | 12:15 Strakonice, autobusové nádraží → Vimperk, autobusové nádraží 12:59 | 710: Strakonice, autobusové nádraží 12:15, +0 min |
| 8 | 13:00 Vimperk, autobusové nádraží → Strakonice, autobusové nádraží 13:47 | 710: Vimperk, autobusové nádraží 13:10, +10 min |
| 7 | 14:20 Strakonice, autobusové nádraží → Vimperk, autobusové nádraží 15:04 | 710: Strakonice, autobusové nádraží 14:15, -5 min |
| 10 | 15:20 Vimperk, autobusové nádraží → Strakonice, autobusové nádraží 16:04 | 710: Vimperk, autobusové nádraží 15:10, -10 min |
| 9 | 16:15 Strakonice, autobusové nádraží → Vimperk, autobusové nádraží 16:59 | 710: Strakonice, autobusové nádraží 16:15, +0 min |
| 12 | 17:05 Vimperk, autobusové nádraží → Strakonice, autobusové nádraží 17:52 | 710: Vimperk, autobusové nádraží 17:10, +5 min |
| 11 | 18:20 Strakonice, autobusové nádraží → Vimperk, autobusové nádraží 19:04 | 710: Strakonice, autobusové nádraží 18:15, -5 min |

Typed departures no real trip is nearest to: 710 Vimperk, autobusové nádraží 19:10.

### 715 – Strakonice-Volyně

8 / 7, all at :35 from S. Hourly with one bus; exact it needs 2 (12:55 and 13:15 from Volyně). The 13:35 by the village of Radošovice is on the straight road here: its turn-off has the bus at the same minute, and typed a second time it would leave S together with the hourly one.

- **715** every 60, 1 bus: Strakonice, autobusové nádraží 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 → Volyně, nám. (18 min); Volyně, nám. 12:10 13:10 14:10 15:10 16:10 17:10 18:10 19:10 → Strakonice, autobusové nádraží (18 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 13 | 12:35 Strakonice, autobusové nádraží → Volyně, nám. 12:53 | 715: Strakonice, autobusové nádraží 12:35, +0 min |
| 12 | 12:55 Volyně, nám. → Strakonice, autobusové nádraží 13:13 | 715: Volyně, nám. 13:10, +15 min |
| 14 | 13:15 Volyně, nám. → Strakonice, autobusové nádraží 13:31 | 715: Volyně, nám. 13:10, -5 min |
| 15 | 13:35 Strakonice, autobusové nádraží → Volyně, nám. 13:58 | 715: Strakonice, autobusové nádraží 13:35, +0 min |
| 16 | 14:10 Volyně, nám. → Strakonice, autobusové nádraží 14:28 | 715: Volyně, nám. 14:10, +0 min |
| 17 | 14:35 Strakonice, autobusové nádraží → Volyně, nám. 14:53 | 715: Strakonice, autobusové nádraží 14:35, +0 min |
| 18 | 15:12 Volyně, nám. → Strakonice, autobusové nádraží 15:30 | 715: Volyně, nám. 15:10, -2 min |
| 19 | 15:35 Strakonice, autobusové nádraží → Volyně, nám. 15:53 | 715: Strakonice, autobusové nádraží 15:35, +0 min |
| 20 | 16:10 Volyně, nám. → Strakonice, autobusové nádraží 16:26 | 715: Volyně, nám. 16:10, +0 min |
| 21 | 16:35 Strakonice, autobusové nádraží → Volyně, nám. 16:53 | 715: Strakonice, autobusové nádraží 16:35, +0 min |
| 22 | 17:10 Volyně, nám. → Strakonice, autobusové nádraží 17:28 | 715: Volyně, nám. 17:10, +0 min |
| 23 | 17:35 Strakonice, autobusové nádraží → Volyně, nám. 17:53 | 715: Strakonice, autobusové nádraží 17:35, +0 min |
| 24 | 18:10 Volyně, nám. → Strakonice, autobusové nádraží 18:28 | 715: Volyně, nám. 18:10, +0 min |
| 25 | 18:35 Strakonice, autobusové nádraží → Volyně, nám. 18:53 | 715: Strakonice, autobusové nádraží 18:35, +0 min |
| 27 | 19:40 Strakonice, autobusové nádraží → Volyně, nám. 19:58 | 715: Strakonice, autobusové nádraží 19:35, -5 min |

Typed departures no real trip is nearest to: 715 Volyně, nám. 12:10, 715 Volyně, nám. 19:10.

### 719 – Volyně-Vacovice-Čestice

4 / 3, exact with one bus; every 120 with one bus leaves the 17:35 at 18:10. The fourth way back is the real 10:45.

- **719** every 480, 1 bus: Volyně, nám. 12:10 14:15 16:02 17:35 → Čestice (34 min); Čestice 13:00 14:55 16:55 18:45 → Volyně, nám. (34 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 7 | 12:10 Volyně, nám. → Čestice 12:44 | 719: Volyně, nám. 12:10, +0 min |
| 8 | 13:00 Čestice → Volyně, nám. 13:34 | 719: Čestice 13:00, +0 min |
| 9 | 14:15 Volyně, nám. → Čestice 14:49 | 719: Volyně, nám. 14:15, +0 min |
| 10 | 14:55 Čestice → Volyně, nám. 15:29 | 719: Čestice 14:55, +0 min |
| 11 | 16:02 Volyně, nám. → Čestice 16:36 | 719: Volyně, nám. 16:02, +0 min |
| 12 | 16:55 Čestice → Volyně, nám. 17:29 | 719: Čestice 16:55, +0 min |
| 13 | 17:35 Volyně, nám. → Čestice 18:09 | 719: Volyně, nám. 17:35, +0 min |

Typed departures no real trip is nearest to: 719 Čestice 18:45.

### 723 – Čestice-Hoslovice-Nová Ves,Lhota p. Kůstrým

3 / 2. Every 160 with one bus: 3, 0 and 10 minutes off, 1 and 0 back.

- **723** every 160, 1 bus: Čestice 12:25 15:05 17:45 → Nová Ves, Lhota pod Kůstrým (25 min); Nová Ves, Lhota pod Kůstrým 12:55 15:35 18:15 → Čestice (23 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 3 | 12:28 Čestice → Nová Ves, Lhota pod Kůstrým 12:53 | 723: Čestice 12:25, -3 min |
| 6 | 12:54 Nová Ves, Lhota pod Kůstrým → Čestice 13:17 | 723: Nová Ves, Lhota pod Kůstrým 12:55, +1 min |
| 5 | 15:05 Čestice → Nová Ves, Lhota pod Kůstrým 15:30 | 723: Čestice 15:05, +0 min |
| 8 | 15:35 Nová Ves, Lhota pod Kůstrým → Čestice 15:58 | 723: Nová Ves, Lhota pod Kůstrým 15:35, +0 min |
| 7 | 17:55 Čestice → Nová Ves, Lhota pod Kůstrým 18:21 | 723: Čestice 17:45, -10 min |

Typed departures no real trip is nearest to: 723 Nová Ves, Lhota pod Kůstrým 18:15.

### 725 – Strakonice-Čestice-Vacov

To Dřešín 7 / 6, by Drážov 4 / 4, by Přečín 3 / 2. Two roads, each every 120 with one bus, so hourly to Dřešín, the two real buses. Exact 1 + 2 buses (12:00 and 19:15 from S are 45 minutes apart in a round of eight hours). S :15 odd and :30 even are the minutes of 5 of 7. Přečín row by Nihošovice, lom as the 13:15.

- **725** every 120, 1 bus: Strakonice, autobusové nádraží 13:15 15:15 17:15 19:15 → Vacov, AS (37 min); Vacov, AS 12:20 14:20 16:20 18:20 → Strakonice, autobusové nádraží (37 min)
- **725 Drážov** every 120, 1 bus: Strakonice, autobusové nádraží 12:30 14:30 16:30 18:30 → Vacov, AS (48 min); Vacov, AS 13:20 15:20 17:20 19:20 → Strakonice, autobusové nádraží (46 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 11 | 12:00 Strakonice, autobusové nádraží → Vacov, AS 12:48 | 725 Drážov: Strakonice, autobusové nádraží 12:30, +30 min |
| 16 | 12:58 Vacov, AS → Strakonice, autobusové nádraží 13:44 | 725 Drážov: Vacov, AS 13:20, +22 min |
| 13 | 13:15 Strakonice, autobusové nádraží → Vacov, AS 13:52 | 725: Strakonice, autobusové nádraží 13:15, +0 min |
| 18 | 14:25 Vacov, AS → Strakonice, autobusové nádraží 15:02 | 725: Vacov, AS 14:20, -5 min |
| 15 | 14:30 Strakonice, autobusové nádraží → Vacov, AS 15:18 | 725 Drážov: Strakonice, autobusové nádraží 14:30, +0 min |
| 17 | 15:15 Strakonice, autobusové nádraží → Vacov, AS 15:52 | 725: Strakonice, autobusové nádraží 15:15, +0 min |
| 20 | 15:25 Vacov, AS → Strakonice, autobusové nádraží 16:10 | 725 Drážov: Vacov, AS 15:20, -5 min |
| 22 | 16:15 Vacov, AS → Strakonice, autobusové nádraží 16:52 | 725: Vacov, AS 16:20, +5 min |
| 19 | 16:30 Strakonice, autobusové nádraží → Vacov, AS 17:18 | 725 Drážov: Strakonice, autobusové nádraží 16:30, +0 min |
| 21 | 17:15 Strakonice, autobusové nádraží → Vacov, AS 17:52 | 725: Strakonice, autobusové nádraží 17:15, +0 min |
| 24 | 17:20 Vacov, AS → Strakonice, autobusové nádraží 18:06 | 725 Drážov: Vacov, AS 17:20, +0 min |
| 26 | 18:10 Vacov, AS → Strakonice, autobusové nádraží 18:56 | 725: Vacov, AS 18:20, +10 min |
| 23 | 19:15 Strakonice, autobusové nádraží → Vacov, AS 20:03 | 725: Strakonice, autobusové nádraží 19:15, +0 min |

Typed departures no real trip is nearest to: 725 Vacov, AS 12:20, 725 Drážov Strakonice, autobusové nádraží 18:30, 725 Drážov Vacov, AS 19:20.

### 727 – Strakonice-Sousedovice-Němčice

To Sousedovice 5 / 4, to Němčice 3 / 2, one bus in reality. Every 90 with one bus to Němčice on S :00 / :30, three of five within 5 minutes, Němčice 0 and 5. Exact two lines, 2 buses. Every 80 leaves the 16:35 at 35 minutes and the 16:00 at 35.

- **727** every 90, 1 bus: Strakonice, autobusové nádraží 12:00 13:30 15:00 16:30 18:00 19:30 → Němčice [ST] (31 min); Němčice [ST] 12:55 14:25 15:55 17:25 18:55 → Strakonice, autobusové nádraží (33 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 7 | 12:00 Strakonice, autobusové nádraží → Němčice [ST] 12:31 | 727: Strakonice, autobusové nádraží 12:00, +0 min |
| 10 | 12:55 Němčice [ST] → Strakonice, autobusové nádraží 13:28 | 727: Němčice [ST] 12:55, +0 min |
| 9 | 13:30 Strakonice, autobusové nádraží → Sousedovice 13:41 | 727: Strakonice, autobusové nádraží 13:30, +0 min |
| 12 | 13:45 Sousedovice → Strakonice, autobusové nádraží 13:57 | 727: Němčice [ST] 12:55, -28 min |
| 11 | 14:35 Strakonice, autobusové nádraží → Němčice [ST] 15:06 | 727: Strakonice, autobusové nádraží 15:00, +25 min |
| 14 | 16:00 Němčice [ST] → Strakonice, autobusové nádraží 16:33 | 727: Němčice [ST] 15:55, -5 min |
| 13 | 16:35 Strakonice, autobusové nádraží → Sousedovice 16:46 | 727: Strakonice, autobusové nádraží 16:30, -5 min |
| 16 | 16:50 Sousedovice → Strakonice, autobusové nádraží 17:01 | 727: Němčice [ST] 15:55, -33 min |
| 15 | 17:25 Strakonice, autobusové nádraží → Němčice [ST] 17:56 | 727: Strakonice, autobusové nádraží 18:00, +35 min |

Typed departures no real trip is nearest to: 727 Němčice [ST] 14:25, 727 Němčice [ST] 17:25, 727 Němčice [ST] 18:55, 727 Strakonice, autobusové nádraží 19:30.

### 728 – Strakonice-Drachkov-Kraselov-Hoslovice,Hodějov

4 / 3, exact with one bus as in reality. The road by the school of Katovice out for all (two of four): the pupils of Kraselov and Hodějov have no other bus from there. It takes 10 minutes more, so the 17:10 back leaves at 17:17 and the 17:50 out at 17:59. By the school both ways the bus would be 26 minutes late at the end. The 12:52 back loses its call at the school (13:17), named on the card. The fourth way back (19:00) brings the bus home for 20:00.

- **728** every 480, 1 bus: Strakonice, autobusové nádraží 12:00 14:45 16:25 17:59 → Hoslovice, Hodějov (50 min); Hoslovice, Hodějov 12:52 15:40 17:17 19:00 → Strakonice, autobusové nádraží (40 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 7 | 12:00 Strakonice, autobusové nádraží → Hoslovice, Hodějov 12:50 | 728: Strakonice, autobusové nádraží 12:00, +0 min |
| 10 | 12:52 Hoslovice, Hodějov → Strakonice, autobusové nádraží 13:42 | 728: Hoslovice, Hodějov 12:52, +0 min |
| 9 | 14:45 Strakonice, autobusové nádraží → Hoslovice, Hodějov 15:35 | 728: Strakonice, autobusové nádraží 14:45, +0 min |
| 12 | 15:40 Hoslovice, Hodějov → Strakonice, autobusové nádraží 16:20 | 728: Hoslovice, Hodějov 15:40, +0 min |
| 11 | 16:25 Strakonice, autobusové nádraží → Hoslovice, Hodějov 17:05 | 728: Strakonice, autobusové nádraží 16:25, +0 min |
| 14 | 17:10 Hoslovice, Hodějov → Strakonice, autobusové nádraží 17:49 | 728: Hoslovice, Hodějov 17:17, +7 min |
| 13 | 17:50 Strakonice, autobusové nádraží → Hoslovice, Hodějov 18:30 | 728: Strakonice, autobusové nádraží 17:59, +9 min |

Typed departures no real trip is nearest to: 728 Hoslovice, Hodějov 19:00.

### 729 – Strakonice-Katovice-Krty-Mnichov

Krty and Mnichov 3 / 2, one of three from S. Exact from and to S with one bus and two rows; with the real ends it takes four rows and 2 buses. The road S – Katovice has 955, 954 and 83 too.

- **729** every 480, 1 bus: Strakonice, autobusové nádraží 12:52 14:35 16:46 → Mnichov [ST] (24 min); Mnichov [ST] 13:17 15:11 17:39 → Strakonice, autobusové nádraží (25 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 5 | 13:06 Katovice, škola → Mnichov [ST] 13:16 | 729: Strakonice, autobusové nádraží 12:52, +0 min |
| 10 | 13:17 Mnichov [ST] → Katovice 13:24 | 729: Mnichov [ST] 13:17, +0 min |
| 7 | 14:35 Strakonice, autobusové nádraží → Mnichov [ST] 14:59 | 729: Strakonice, autobusové nádraží 14:35, +0 min |
| 12 | 15:11 Mnichov [ST] → Katovice 15:18 | 729: Mnichov [ST] 15:11, +0 min |
| 9 | 17:02 Katovice → Mnichov [ST] 17:09 | 729: Strakonice, autobusové nádraží 16:46, +0 min |

Typed departures no real trip is nearest to: 729 Mnichov [ST] 17:39.

### 731 – Volenice-Zvotoky

5 / 4, exact with one bus, because it meets 954 at Volenice (954 at 12:16, 14:23, 15:20, 17:08, 18:58, 731 two to seven minutes later); every 90 with the same bus breaks four of five meetings.

- **731** every 480, 1 bus: Volenice 12:18 14:25 15:27 17:10 19:00 → Zvotoky (13 min); Zvotoky 12:32 14:55 15:50 17:35 19:30 → Volenice (16 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 3 | 12:18 Volenice → Zvotoky 12:31 | 731: Volenice 12:18, +0 min |
| 6 | 12:32 Zvotoky → Volenice 12:48 | 731: Zvotoky 12:32, +0 min |
| 5 | 14:25 Volenice → Zvotoky 14:38 | 731: Volenice 14:25, +0 min |
| 8 | 14:55 Zvotoky → Volenice 15:11 | 731: Zvotoky 14:55, +0 min |
| 7 | 15:27 Volenice → Zvotoky 15:40 | 731: Volenice 15:27, +0 min |
| 10 | 15:50 Zvotoky → Volenice 16:06 | 731: Zvotoky 15:50, +0 min |
| 9 | 17:10 Volenice → Zvotoky 17:23 | 731: Volenice 17:10, +0 min |
| 12 | 17:35 Zvotoky → Volenice 17:51 | 731: Zvotoky 17:35, +0 min |
| 11 | 19:00 Volenice → Zvotoky 19:13 | 731: Volenice 19:00, +0 min |

Typed departures no real trip is nearest to: 731 Zvotoky 19:30.

### 732 – Volenice-Strašice

As 731.

- **732** every 480, 1 bus: Volenice 12:18 14:25 15:25 17:10 19:00 → Strašice (18 min); Strašice 12:43 14:50 15:50 17:30 19:30 → Volenice (20 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 3 | 12:18 Volenice → Strašice 12:36 | 732: Volenice 12:18, +0 min |
| 6 | 12:43 Strašice → Volenice 13:03 | 732: Strašice 12:43, +0 min |
| 5 | 14:25 Volenice → Strašice 14:43 | 732: Volenice 14:25, +0 min |
| 8 | 14:50 Strašice → Volenice 15:10 | 732: Strašice 14:50, +0 min |
| 7 | 15:25 Volenice → Strašice 15:43 | 732: Volenice 15:25, +0 min |
| 10 | 15:50 Strašice → Volenice 16:10 | 732: Strašice 15:50, +0 min |
| 9 | 17:10 Volenice → Strašice 17:28 | 732: Volenice 17:10, +0 min |
| 12 | 17:30 Strašice → Volenice 17:50 | 732: Strašice 17:30, +0 min |
| 11 | 19:00 Volenice → Strašice 19:18 | 732: Volenice 19:00, +0 min |

Typed departures no real trip is nearest to: 732 Strašice 19:30.

### 735 – Strakonice-Chrášťovice-Třebohostice-Záboří-Blatná

To B 7 (5 by Mečichov, 2 by Leskovice); back 5 to S (all by Mečichov, 2 of them by Leskovice and Klínovice) and 2 to Záboří. Hourly on S :33 with 2 buses (real 3 to 4) needs 52 + 64 or 57 + 53 minutes and four turns of 2 to 3, so the two roads take turns: out straight and back by Leskovice (64, the time of the 13:35 and the 14:40), out by Leskovice and back straight. The second row out joins two real trips at Třebohostice (13:33 and 14:41): the real way out by Leskovice misses Mečichov, which would have 4 buses for 5 from S; it is the road of the 13:35 back, the other way round. From B :33 with the 58 minutes of the 12:40 the bus is at S at :31. Two lines more for Leskovice at the real minutes: 4 buses.

- **735** every 120, 1 bus: Strakonice, autobusové nádraží 12:33 14:33 16:33 18:33 → Blatná, žst (52 min); Blatná, žst 13:27 15:27 17:27 19:27 → Strakonice, autobusové nádraží (64 min)
- **735 Leskovice** every 120, 1 bus: Strakonice, autobusové nádraží 13:33 15:33 17:33 19:33 → Blatná, žst (57 min); Blatná, žst 12:33 14:33 16:33 18:33 → Strakonice, autobusové nádraží (53 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 12 | 12:00 Blatná, žst → Záboří [ST] 12:15 | 958: Blatná, žst 12:03, +3 min, change on the way to the end |
| 11 | 12:33 Strakonice, autobusové nádraží → Blatná, žst 13:25 | 735: Strakonice, autobusové nádraží 12:33, +0 min |
| 14 | 12:40 Blatná, žst → Strakonice, autobusové nádraží 13:38 | 735 Leskovice: Blatná, žst 12:33, -7 min |
| 13 | 13:33 Strakonice, autobusové nádraží → Blatná, žst 14:26 | 735 Leskovice: Strakonice, autobusové nádraží 13:33, +0 min |
| 16 | 13:35 Blatná, žst → Strakonice, autobusové nádraží 14:39 | 735: Blatná, žst 13:27, -8 min |
| 18 | 14:40 Blatná, žst → Strakonice, autobusové nádraží 15:44 | 735 Leskovice: Blatná, žst 14:33, -7 min |
| 15 | 14:41 Strakonice, autobusové nádraží → Blatná, žst 15:33 | 735: Strakonice, autobusové nádraží 14:33, -8 min |
| 17 | 15:31 Strakonice, autobusové nádraží → Blatná, žst 16:24 | 735 Leskovice: Strakonice, autobusové nádraží 15:33, +2 min |
| 20 | 15:40 Blatná, žst → Strakonice, autobusové nádraží 16:33 | 735: Blatná, žst 15:27, -13 min |
| 19 | 16:33 Strakonice, autobusové nádraží → Blatná, žst 17:25 | 735: Strakonice, autobusové nádraží 16:33, +0 min |
| 21 | 17:33 Strakonice, autobusové nádraží → Blatná, žst 18:25 | 735 Leskovice: Strakonice, autobusové nádraží 17:33, +0 min |
| 22 | 17:35 Blatná, žst → Strakonice, autobusové nádraží 18:28 | 735: Blatná, žst 17:27, -8 min |
| 23 | 18:33 Strakonice, autobusové nádraží → Blatná, žst 19:25 | 735: Strakonice, autobusové nádraží 18:33, +0 min |
| 24 | 18:33 Blatná, žst → Záboří [ST] 18:48 | 735 Leskovice: Blatná, žst 18:33, +0 min |

Typed departures no real trip is nearest to: 735 Blatná, žst 19:27, 735 Leskovice Blatná, žst 16:33, 735 Leskovice Strakonice, autobusové nádraží 19:33.

### 737 – Strakonice-Doubravice-Blatná

5 / 4, all on S :45 (or :40) and B :40. Hourly with 2 buses, as many as the exact form. 735 leaves S 12 minutes earlier; the real two do the same (12:33 / 12:45, 14:41 / 14:45, 15:31 / 15:45).

- **737** every 60, 2 buses: Strakonice, autobusové nádraží 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45 → Blatná, žst (48 min); Blatná, žst 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 → Strakonice, autobusové nádraží (48 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 7 | 12:45 Strakonice, autobusové nádraží → Blatná, žst 13:33 | 737: Strakonice, autobusové nádraží 12:45, +0 min |
| 12 | 13:40 Blatná, žst → Strakonice, autobusové nádraží 14:28 | 737: Blatná, žst 13:40, +0 min |
| 14 | 14:40 Blatná, žst → Strakonice, autobusové nádraží 15:28 | 737: Blatná, žst 14:40, +0 min |
| 9 | 14:45 Strakonice, autobusové nádraží → Blatná, žst 15:33 | 737: Strakonice, autobusové nádraží 14:45, +0 min |
| 16 | 15:40 Blatná, žst → Strakonice, autobusové nádraží 16:28 | 737: Blatná, žst 15:40, +0 min |
| 11 | 15:45 Strakonice, autobusové nádraží → Blatná, žst 16:33 | 737: Strakonice, autobusové nádraží 15:45, +0 min |
| 13 | 16:40 Strakonice, autobusové nádraží → Blatná, žst 17:28 | 737: Strakonice, autobusové nádraží 16:45, +5 min |
| 18 | 17:40 Blatná, žst → Strakonice, autobusové nádraží 18:28 | 737: Blatná, žst 17:40, +0 min |
| 15 | 18:40 Strakonice, autobusové nádraží → Blatná, žst 19:28 | 737: Strakonice, autobusové nádraží 18:45, +5 min |

Typed departures no real trip is nearest to: 737 Blatná, žst 12:40, 737 Blatná, žst 16:40, 737 Blatná, žst 18:40, 737 Blatná, žst 19:40, 737 Strakonice, autobusové nádraží 13:45, 737 Strakonice, autobusové nádraží 17:45, 737 Strakonice, autobusové nádraží 19:45.

### 740 – Strakonice-Radomyšl-Sedlice-Blatná,Sádlov

From S 5 (3 by Osek, 2 by Rojice and Láz), back 4, all by Osek. The 12:55 and the 14:15 are the shift bus of Sádlov (also 4:50, 6:10, 20:00 and 22:15), typed exact. The other four and three need 3 buses exact, 2 hourly. Hourly all by Osek leaves Láz one bus of two, so the two roads take turns, at no extra bus: Rojice 12:45, 14:45, Osek 13:45, 15:45. 472 also runs by Rojice at 14:43.

- **740** every 120, 1 bus: Strakonice, autobusové nádraží 13:45 15:45 17:45 19:45 → Blatná, žst (45 min); Blatná, žst 12:45 14:45 16:45 18:45 → Strakonice, autobusové nádraží (45 min)
- **740 Rojice** every 120, 1 bus: Strakonice, autobusové nádraží 12:45 14:45 16:45 18:45 → Blatná, žst (45 min); Blatná, žst 13:45 15:45 17:45 19:45 → Strakonice, autobusové nádraží (45 min)
- **740 Sádlov** every 480, 1 bus: Strakonice, autobusové nádraží 12:55 → Blatná, Sádlov (43 min); Blatná, Sádlov 14:15 → Strakonice, autobusové nádraží (55 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 16 | 12:45 Blatná, žst → Strakonice, autobusové nádraží 13:30 | 740: Blatná, žst 12:45, +0 min |
| 13 | 12:55 Strakonice, autobusové nádraží → Blatná, Sádlov 13:38 | 740 Sádlov: Strakonice, autobusové nádraží 12:55, +0 min |
| 15 | 13:45 Strakonice, autobusové nádraží → Blatná, žst 14:30 | 740: Strakonice, autobusové nádraží 13:45, +0 min |
| 18 | 14:15 Blatná, Sádlov → Strakonice, autobusové nádraží 15:10 | 740 Sádlov: Blatná, Sádlov 14:15, +0 min |
| 17 | 14:35 Strakonice, autobusové nádraží → Blatná, žst 15:20 | 740 Rojice: Strakonice, autobusové nádraží 14:45, +10 min |
| 19 | 15:45 Strakonice, autobusové nádraží → Blatná, žst 16:30 | 740: Strakonice, autobusové nádraží 15:45, +0 min |
| 20 | 15:45 Blatná, žst → Strakonice, autobusové nádraží 16:30 | 740 Rojice: Blatná, žst 15:45, +0 min |
| 21 | 16:40 Strakonice, autobusové nádraží → Blatná, žst 17:30 | 740 Rojice: Strakonice, autobusové nádraží 16:45, +5 min |
| 22 | 16:40 Blatná, žst → Strakonice, autobusové nádraží 17:25 | 740: Blatná, žst 16:45, +5 min |

Typed departures no real trip is nearest to: 740 Blatná, žst 14:45, 740 Blatná, žst 18:45, 740 Strakonice, autobusové nádraží 17:45, 740 Strakonice, autobusové nádraží 19:45, 740 Rojice Blatná, žst 13:45, 740 Rojice Blatná, žst 17:45, 740 Rojice Blatná, žst 19:45, 740 Rojice Strakonice, autobusové nádraží 12:45, 740 Rojice Strakonice, autobusové nádraží 18:45.

### 742 – Strakonice-Rovná-Osek-Radomyšl

3 / 2. Every 160 with one bus, 10, 10 and 0 off, back exact.

- **742** every 160, 1 bus: Strakonice, autobusové nádraží 12:10 14:50 17:30 → Radomyšl, nákupní středisko (39 min); Radomyšl, nákupní středisko 13:00 15:40 18:20 → Strakonice, autobusové nádraží (39 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 3 | 12:00 Strakonice, autobusové nádraží → Radomyšl, nákupní středisko 12:39 | 742: Strakonice, autobusové nádraží 12:10, +10 min |
| 8 | 13:00 Radomyšl, nákupní středisko → Strakonice, autobusové nádraží 13:39 | 742: Radomyšl, nákupní středisko 13:00, +0 min |
| 5 | 15:00 Strakonice, autobusové nádraží → Radomyšl, nákupní středisko 15:39 | 742: Strakonice, autobusové nádraží 14:50, -10 min |
| 10 | 15:40 Radomyšl, nákupní středisko → Strakonice, autobusové nádraží 16:19 | 742: Radomyšl, nákupní středisko 15:40, +0 min |
| 7 | 17:30 Strakonice, autobusové nádraží → Radomyšl, nákupní středisko 18:09 | 742: Strakonice, autobusové nádraží 17:30, +0 min |

Typed departures no real trip is nearest to: 742 Radomyšl, nákupní středisko 18:20.

### 745 – Strakonice-Štěkeň-Písek

1 / 1, a shift line every eight hours. Exact.

- **745** every 480, 1 bus: Strakonice, autobusové nádraží 12:55 → Písek, autobusové nádraží (56 min); Písek, autobusové nádraží 14:05 → Strakonice, autobusové nádraží (56 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 3 | 12:55 Strakonice, autobusové nádraží → Písek, autobusové nádraží 13:51 | 745: Strakonice, autobusové nádraží 12:55, +0 min |
| 2 | 14:05 Písek, autobusové nádraží → Strakonice, autobusové nádraží 15:01 | 745: Písek, autobusové nádraží 14:05, +0 min |

### 747 – Strakonice-Slaník-Štěkeň-Čejetice,Mladějovice

From S 5, to S 6, Mladějovice 7 arrivals and 6 departures. Hourly with 2 buses; exact with six times each way 2 too; every 80 with one bus is one short and leaves the 13:40 at 40 minutes. Out by Sudoměř for all, 5 minutes longer. 808 at Štěkeň is in at :32 and out at :40 (typed); marked connections in the timetable. S :15 and Mladějovice :20 would hold all four, but the 13:40 from S is then 25 minutes off; no hourly minute at Mladějovice keeps every trip nearer than 23, so the minutes stay and the card names the two changes that fail.

- **747** every 60, 2 buses: Strakonice, autobusové nádraží 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20 → Čejetice, Mladějovice (40 min); Čejetice, Mladějovice 12:15 13:15 14:15 15:15 16:15 17:15 18:15 19:15 → Strakonice, autobusové nádraží (35 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 10 | 12:15 Čejetice, Mladějovice → Strakonice, autobusové nádraží 12:50 | 747: Čejetice, Mladějovice 12:15, +0 min |
| 9 | 12:31 Štěkeň, nám. → Čejetice, Mladějovice 12:50 | 747: Strakonice, autobusové nádraží 12:20, +10 min |
| 12 | 13:00 Čejetice, Mladějovice → Štěkeň, nám. 13:14 | 747: Čejetice, Mladějovice 13:15, +15 min |
| 14 | 13:34 Štěkeň, nám. → Strakonice, autobusové nádraží 13:55 | 747: Čejetice, Mladějovice 13:15, -5 min |
| 11 | 13:40 Strakonice, autobusové nádraží → Čejetice, Mladějovice 14:20 | 747: Strakonice, autobusové nádraží 13:20, -20 min |
| 13 | 14:20 Strakonice, autobusové nádraží → Čejetice, Mladějovice 15:00 | 747: Strakonice, autobusové nádraží 14:20, +0 min |
| 16 | 14:30 Čejetice, Mladějovice → Strakonice, autobusové nádraží 15:05 | 747: Čejetice, Mladějovice 14:15, -15 min |
| 15 | 15:20 Strakonice, autobusové nádraží → Čejetice, Mladějovice 16:00 | 747: Strakonice, autobusové nádraží 15:20, +0 min |
| 18 | 16:15 Čejetice, Mladějovice → Strakonice, autobusové nádraží 16:50 | 747: Čejetice, Mladějovice 16:15, +0 min |
| 17 | 17:10 Strakonice, autobusové nádraží → Čejetice, Mladějovice 17:45 | 747: Strakonice, autobusové nádraží 17:20, +10 min |
| 20 | 17:45 Čejetice, Mladějovice → Strakonice, autobusové nádraží 18:20 | 747: Čejetice, Mladějovice 17:15, -30 min |
| 19 | 18:30 Strakonice, autobusové nádraží → Čejetice, Mladějovice 19:05 | 747: Strakonice, autobusové nádraží 18:20, -10 min |
| 22 | 19:10 Čejetice, Mladějovice → Strakonice, autobusové nádraží 19:45 | 747: Čejetice, Mladějovice 19:15, +5 min |

Typed departures no real trip is nearest to: 747 Strakonice, autobusové nádraží 16:20, 747 Strakonice, autobusové nádraží 19:20, 747 Čejetice, Mladějovice 15:15, 747 Čejetice, Mladějovice 18:15.

### 749 – Strakonice-Čejetice,Sedlíkovice-Štěkeň

3 / 3 exact, one bus. Regular timetable (3459.zip), closure to 30 April 2027.

- **749** every 480, 1 bus: Strakonice, autobusové nádraží 13:10 15:48 16:50 → Štěkeň, nám. (16 min); Štěkeň, nám. 13:35 16:10 17:10 → Strakonice, autobusové nádraží (16 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 5 | 13:10 Strakonice, autobusové nádraží → Štěkeň, nám. 13:28 | 749: Strakonice, autobusové nádraží 13:10, +0 min |
| 6 | 13:35 Štěkeň, nám. → Strakonice, autobusové nádraží 13:55 | 749: Štěkeň, nám. 13:35, +0 min |
| 7 | 15:48 Strakonice, autobusové nádraží → Štěkeň, nám. 16:04 | 749: Strakonice, autobusové nádraží 15:48, +0 min |
| 8 | 16:10 Štěkeň, nám. → Strakonice, autobusové nádraží 16:26 | 749: Štěkeň, nám. 16:10, +0 min |
| 9 | 16:50 Strakonice, autobusové nádraží → Štěkeň, nám. 17:06 | 749: Strakonice, autobusové nádraží 16:50, +0 min |
| 10 | 17:10 Štěkeň, nám. → Strakonice, autobusové nádraží 17:26 | 749: Štěkeň, nám. 17:10, +0 min |

### 750 – Vodňany-Libějovice-Malovice-České Budějovice

7 / 7, hourly, 3 buses as really. V :20 seven of seven; České Budějovice :35 three times, :40 four. Back by Hlavatce (60 minutes, the 14:35). Regular timetable (4791.zip).

- **750** every 60, 3 buses: Vodňany, autobusové nádraží 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20 → České Budějovice, autobusové nádraží (52 min); České Budějovice, autobusové nádraží 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 → Vodňany, autobusové nádraží (60 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 11 | 12:20 Vodňany, autobusové nádraží → České Budějovice, autobusové nádraží 13:12 | 750: Vodňany, autobusové nádraží 12:20, +0 min |
| 6 | 12:40 České Budějovice, autobusové nádraží → Vodňany, autobusové nádraží 13:40 | 750: České Budějovice, autobusové nádraží 12:35, -5 min |
| 13 | 13:20 Vodňany, autobusové nádraží → České Budějovice, autobusové nádraží 14:12 | 750: Vodňany, autobusové nádraží 13:20, +0 min |
| 8 | 13:40 České Budějovice, autobusové nádraží → Vodňany, autobusové nádraží 14:35 | 750: České Budějovice, autobusové nádraží 13:35, -5 min |
| 15 | 14:20 Vodňany, autobusové nádraží → České Budějovice, autobusové nádraží 15:12 | 750: Vodňany, autobusové nádraží 14:20, +0 min |
| 10 | 14:35 České Budějovice, autobusové nádraží → Vodňany, autobusové nádraží 15:35 | 750: České Budějovice, autobusové nádraží 14:35, +0 min |
| 17 | 15:20 Vodňany, autobusové nádraží → České Budějovice, autobusové nádraží 16:12 | 750: Vodňany, autobusové nádraží 15:20, +0 min |
| 12 | 15:35 České Budějovice, autobusové nádraží → Vodňany, autobusové nádraží 16:35 | 750: České Budějovice, autobusové nádraží 15:35, +0 min |
| 19 | 16:20 Vodňany, autobusové nádraží → České Budějovice, autobusové nádraží 17:12 | 750: Vodňany, autobusové nádraží 16:20, +0 min |
| 14 | 16:35 České Budějovice, autobusové nádraží → Vodňany, autobusové nádraží 17:35 | 750: České Budějovice, autobusové nádraží 16:35, +0 min |
| 21 | 17:20 Vodňany, autobusové nádraží → České Budějovice, autobusové nádraží 18:12 | 750: Vodňany, autobusové nádraží 17:20, +0 min |
| 16 | 17:40 České Budějovice, autobusové nádraží → Vodňany, autobusové nádraží 18:35 | 750: České Budějovice, autobusové nádraží 17:35, -5 min |
| 23 | 18:25 Vodňany, autobusové nádraží → České Budějovice, autobusové nádraží 19:17 | 750: Vodňany, autobusové nádraží 18:20, -5 min |
| 18 | 18:40 České Budějovice, autobusové nádraží → Vodňany, autobusové nádraží 19:35 | 750: České Budějovice, autobusové nádraží 18:35, -5 min |

Typed departures no real trip is nearest to: 750 Vodňany, autobusové nádraží 19:20, 750 České Budějovice, autobusové nádraží 19:35.

### 752 – Vodňany-Prachatice

3 / 3 exact, one bus.

- **752** every 480, 1 bus: Vodňany, autobusové nádraží 12:15 14:35 17:15 → Prachatice, autobusové nádraží (40 min); Prachatice, autobusové nádraží 13:20 15:20 18:00 → Vodňany, autobusové nádraží (39 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 9 | 12:15 Vodňany, autobusové nádraží → Prachatice, autobusové nádraží 12:55 | 752: Vodňany, autobusové nádraží 12:15, +0 min |
| 10 | 13:20 Prachatice, autobusové nádraží → Vodňany, autobusové nádraží 13:59 | 752: Prachatice, autobusové nádraží 13:20, +0 min |
| 13 | 14:35 Vodňany, autobusové nádraží → Prachatice, autobusové nádraží 15:15 | 752: Vodňany, autobusové nádraží 14:35, +0 min |
| 14 | 15:20 Prachatice, autobusové nádraží → Vodňany, autobusové nádraží 15:59 | 752: Prachatice, autobusové nádraží 15:20, +0 min |
| 15 | 17:15 Vodňany, autobusové nádraží → Prachatice, autobusové nádraží 17:55 | 752: Vodňany, autobusové nádraží 17:15, +0 min |
| 16 | 18:00 Prachatice, autobusové nádraží → Vodňany, autobusové nádraží 18:40 | 752: Prachatice, autobusové nádraží 18:00, +0 min |

### 753 – Vodňany-Bavorov-Paračov-Cehnice

V – Bavorov 5 / 5, Bavorov – Cehnice 4 / 4, by Drahonice 3 / 1, by Paračov 1 / 3. The 14:30, 16:25 and the 12:45 from Bavorov out by Drahonice with the 13:25, 15:25 and 17:20 back by Paračov are one bus, exact. The rest (13:15, 15:25, 18:20 out, 13:36, 15:41, 16:50 back) is one more bus when the three out run by Čichtice and Paračov to Cehnice and come back by Drahonice: so Radějovice and Netonice keep a bus from V and Bavorov, and Čichtice too. The two pieces of its road are real trips (13:15 and 18:20; 16:50 and 13:36); the 6:45 from Cehnice runs the whole way back (55 minutes). With the real ends 3 buses.

- **753** every 480, 1 bus: Vodňany, autobusové nádraží 12:30 14:30 16:25 → Cehnice (49 min); Cehnice 13:25 15:25 17:20 → Vodňany, autobusové nádraží (57 min)
- **753 Radějovice** every 480, 1 bus: Vodňany, autobusové nádraží 13:15 15:25 18:20 → Cehnice (55 min); Cehnice 12:25 14:25 16:50 → Vodňany, autobusové nádraží (46 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 9 | 12:45 Bavorov, nám. → Cehnice 13:19 | 753: Vodňany, autobusové nádraží 12:30, +1 min |
| 11 | 13:15 Vodňany, autobusové nádraží → Bavorov, nám. 13:35 | 753 Radějovice: Vodňany, autobusové nádraží 13:15, +0 min |
| 14 | 13:25 Cehnice → Vodňany, autobusové nádraží 14:28 | 753: Cehnice 13:25, +0 min |
| 12 | 13:36 Bavorov, nám. → Vodňany, autobusové nádraží 13:52 | 753: Cehnice 13:25, +25 min |
| 13 | 14:30 Vodňany, autobusové nádraží → Cehnice 15:19 | 753: Vodňany, autobusové nádraží 14:30, +0 min |
| 15 | 15:25 Vodňany, autobusové nádraží → Bavorov, nám. 15:40 | 753 Radějovice: Vodňany, autobusové nádraží 15:25, +0 min |
| 18 | 15:25 Cehnice → Vodňany, autobusové nádraží 16:22 | 753: Cehnice 15:25, +0 min |
| 16 | 15:41 Bavorov, nám. → Vodňany, autobusové nádraží 16:00 | 753: Cehnice 15:25, +20 min |
| 17 | 16:25 Vodňany, autobusové nádraží → Cehnice 17:14 | 753: Vodňany, autobusové nádraží 16:25, +0 min |
| 20 | 16:50 Cehnice → Bavorov, nám. 17:20 | 753 Radějovice: Cehnice 16:50, +0 min |
| 22 | 17:20 Cehnice → Vodňany, autobusové nádraží 18:11 | 753: Cehnice 17:20, +0 min |
| 19 | 18:20 Vodňany, autobusové nádraží → Cehnice 19:12 | 753 Radějovice: Vodňany, autobusové nádraží 18:20, +0 min |

Typed departures no real trip is nearest to: 753 Radějovice Cehnice 12:25, 753 Radějovice Cehnice 14:25.

### 758 – Číčenice-Vodňany-Chelčice-Netolice

4 / 4, within 8 minutes with one bus. All from and to the station of Číčenice: 14:50 and 16:03 for the 15:00 and 16:00 from Vodňany. Netolice exact: the 15:25 and 17:25 wait for 660 (in at 15:22 and 17:22, real and typed). In at Číčenice 18:01 for 17:55, before the trains of 18:23 and 18:25. The 16:25 at Netolice comes at 16:32: 660 at 16:35 holds, 663 at 16:27 does not. The way back by Hradiště and Holečkov (no other line) for all, two of four really.

- **758** every 480, 1 bus: Číčenice, žst 12:50 14:50 16:03 18:03 → Netolice, nám. (29 min); Netolice, nám. 13:30 15:25 17:25 18:35 → Číčenice, žst (36 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 7 | 12:50 Číčenice, žst → Netolice, nám. 13:19 | 758: Číčenice, žst 12:50, +0 min |
| 10 | 13:30 Netolice, nám. → Vodňany, autobusové nádraží 14:00 | 758: Netolice, nám. 13:30, +0 min |
| 9 | 15:00 Vodňany, autobusové nádraží → Netolice, nám. 15:24 | 758: Číčenice, žst 14:50, -3 min |
| 12 | 15:25 Netolice, nám. → Vodňany, autobusové nádraží 15:55 | 758: Netolice, nám. 15:25, +0 min |
| 11 | 16:00 Vodňany, autobusové nádraží → Netolice, nám. 16:25 | 758: Číčenice, žst 16:03, +10 min |
| 14 | 17:25 Netolice, nám. → Číčenice, žst 17:55 | 758: Netolice, nám. 17:25, +0 min |
| 13 | 18:00 Číčenice, žst → Netolice, nám. 18:29 | 758: Číčenice, žst 18:03, +3 min |
| 16 | 18:35 Netolice, nám. → Truskovice 18:46 | 758: Netolice, nám. 18:35, +0 min |

### 761 – Blatná-Škvořetice-Lom-Sedlice

3 / 3. The 12:05 from Sedlice and the 12:13 from Blatná meet on the way: 2 buses, as really. Strážovice needs a line (6:00 and 6:23 only): the bus of the 12:05 has the time for it, so the second line is three real trips and one empty way. The way out ends at the school (2 minutes on the road of 761 trip 3), where the way back starts.

- **761** every 480, 1 bus: Blatná, žst 12:13 14:35 17:05 → Sedlice, škola (40 min); Sedlice, škola 13:05 15:20 18:05 → Blatná, žst (39 min)
- **761 Mirotice** every 480, 1 bus: Sedlice, nám. 12:05 → Blatná, žst (37 min); empty → Sedlice, nám. (20 min); Sedlice, nám. 14:00 → Mirotice (19 min); Mirotice 14:23 → Sedlice, nám. (27 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 10 | 12:05 Sedlice, nám. → Blatná, žst 12:42 | 761 Mirotice: Sedlice, nám. 12:05, +0 min |
| 9 | 12:13 Blatná, žst → Sedlice, nám. 12:51 | 761: Blatná, žst 12:13, +0 min |
| 12 | 13:05 Sedlice, škola → Blatná, žst 13:44 | 761: Sedlice, škola 13:05, +0 min |
| 11 | 14:35 Blatná, žst → Sedlice, nám. 15:13 | 761: Blatná, žst 14:35, +0 min |
| 14 | 15:20 Sedlice, škola → Blatná, žst 15:59 | 761: Sedlice, škola 15:20, +0 min |
| 13 | 17:05 Blatná, žst → Sedlice, nám. 17:43 | 761: Blatná, žst 17:05, +0 min |

Typed departures no real trip is nearest to: 761 Sedlice, škola 18:05, 761 Mirotice Mirotice 14:23, 761 Mirotice Sedlice, nám. 14:00.

### 766 – Blatná-Uzeničky

2 / 2 exact.

- **766** every 480, 1 bus: Blatná, žst 14:25 16:15 → Uzeničky (26 min); Uzeničky 14:55 16:45 → Blatná, žst (26 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 5 | 14:25 Blatná, žst → Uzeničky 14:51 | 766: Blatná, žst 14:25, +0 min |
| 6 | 14:55 Uzeničky → Blatná, žst 15:21 | 766: Uzeničky 14:55, +0 min |
| 7 | 16:15 Blatná, žst → Uzeničky 16:41 | 766: Blatná, žst 16:15, +0 min |
| 8 | 16:45 Uzeničky → Blatná, žst 17:11 | 766: Uzeničky 16:45, +0 min |

### 768 – Blatná-Buzice

3 / 3 exact; turns of 0 minutes at Buzice are 2 here.

- **768** every 480, 1 bus: Blatná, žst 13:15 14:20 16:20 → Buzice (10 min); Buzice 13:30 14:32 16:32 → Blatná, žst (10 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 7 | 13:15 Blatná, žst → Buzice 13:25 | 768: Blatná, žst 13:15, +0 min |
| 8 | 13:30 Buzice → Blatná, žst 13:40 | 768: Buzice 13:30, +0 min |
| 9 | 14:20 Blatná, žst → Buzice 14:30 | 768: Blatná, žst 14:20, +0 min |
| 10 | 14:30 Buzice → Blatná, žst 14:40 | 768: Buzice 14:32, +2 min |
| 11 | 16:20 Blatná, žst → Buzice 16:30 | 768: Blatná, žst 16:20, +0 min |
| 12 | 16:30 Buzice → Blatná, žst 16:40 | 768: Buzice 16:32, +2 min |

### 954 – Strakonice-Volenice-Soběšice

S – Soběšice 5 (with the 11:45) / 4, exact with the 2 real buses. Every 120 with one bus is thinner than reality at Volenice and moves the 13:50, the 12:45 and the 14:51 by an hour. At 14:45 it takes 60 minutes (15:45, back 15:51). Katovice – Volenice: the pair 12:51 / 13:30 is a school run; the 13:30 is 41 minutes from the next bus at Štěchovice, so it is typed. Its road back is the 7:02 from Katovice, škola, so that the bus ends and starts at one stop.

- **954** every 480, 2 buses: Strakonice, autobusové nádraží 13:50 14:45 16:40 18:30 19:45 → Soběšice (53 min); Soběšice 12:45 14:51 15:51 17:35 19:30 → Strakonice, autobusové nádraží (48 min)
- **954 Katovice** every 480, 1 bus: Volenice 12:51 → Katovice, škola (14 min); Katovice, škola 13:27 → Volenice (18 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 10 | 12:45 Soběšice → Strakonice, autobusové nádraží 13:36 | 954: Soběšice 12:45, +0 min |
| 12 | 12:51 Volenice → Katovice, škola 13:05 | 954 Katovice: Volenice 12:51, +0 min |
| 9 | 13:30 Katovice → Volenice 13:42 | 954 Katovice: Katovice, škola 13:27, -2 min |
| 11 | 13:50 Strakonice, autobusové nádraží → Soběšice 14:48 | 954: Strakonice, autobusové nádraží 13:50, +0 min |
| 13 | 14:45 Strakonice, autobusové nádraží → Soběšice 15:45 | 954: Strakonice, autobusové nádraží 14:45, +0 min |
| 14 | 14:51 Soběšice → Strakonice, autobusové nádraží 15:39 | 954: Soběšice 14:51, +0 min |
| 16 | 15:51 Soběšice → Strakonice, autobusové nádraží 16:39 | 954: Soběšice 15:51, +0 min |
| 15 | 16:40 Strakonice, autobusové nádraží → Soběšice 17:33 | 954: Strakonice, autobusové nádraží 16:40, +0 min |
| 18 | 17:35 Soběšice → Strakonice, autobusové nádraží 18:23 | 954: Soběšice 17:35, +0 min |
| 17 | 18:30 Strakonice, autobusové nádraží → Soběšice 19:23 | 954: Strakonice, autobusové nádraží 18:30, +0 min |

Typed departures no real trip is nearest to: 954 Soběšice 19:30, 954 Strakonice, autobusové nádraží 19:45.

### 955 – Strakonice-Střelské Hoštice-Horažďovice

To Horažďovice 6 / 8, all back at :20 but one. Hourly with 2 buses; exact 2 too. S :10 is real three times, the others 5, 10 and 20 off. The row runs the 40 minutes of the 14:05, 15:10 and 16:00. Sedlo 3 / 2 exact, one bus, half an hour from the hourly ones; the third back is the 9:40.

- **955** every 60, 2 buses: Strakonice, autobusové nádraží 12:10 13:10 14:10 15:10 16:10 17:10 18:10 19:10 → Horažďovice, žst (40 min); Horažďovice, žst 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20 → Strakonice, autobusové nádraží (32 min)
- **955 Sedlo** every 480, 1 bus: Strakonice, autobusové nádraží 12:40 14:45 16:45 → Střelské Hoštice, Sedlo (26 min); Střelské Hoštice, Sedlo 13:07 15:45 17:40 → Strakonice, autobusové nádraží (29 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 11 | 12:10 Strakonice, autobusové nádraží → Horažďovice, žst 12:39 | 955: Strakonice, autobusové nádraží 12:10, +0 min |
| 12 | 12:20 Horažďovice, žst → Strakonice, autobusové nádraží 12:49 | 955: Horažďovice, žst 12:20, +0 min |
| 13 | 12:40 Strakonice, autobusové nádraží → Střelské Hoštice, Sedlo 13:06 | 955 Sedlo: Strakonice, autobusové nádraží 12:40, +0 min |
| 16 | 13:07 Střelské Hoštice, Sedlo → Strakonice, autobusové nádraží 13:36 | 955 Sedlo: Střelské Hoštice, Sedlo 13:07, +0 min |
| 14 | 13:10 Horažďovice, žst → Strakonice, autobusové nádraží 13:39 | 955 Sedlo: Střelské Hoštice, Sedlo 13:07, -3 min |
| 15 | 14:05 Strakonice, autobusové nádraží → Horažďovice, žst 14:45 | 955: Strakonice, autobusové nádraží 14:10, +5 min |
| 18 | 14:20 Horažďovice, žst → Strakonice, autobusové nádraží 14:52 | 955: Horažďovice, žst 14:20, +0 min |
| 17 | 14:45 Strakonice, autobusové nádraží → Střelské Hoštice, Sedlo 15:11 | 955 Sedlo: Strakonice, autobusové nádraží 14:45, +0 min |
| 19 | 15:10 Strakonice, autobusové nádraží → Horažďovice, žst 15:50 | 955: Strakonice, autobusové nádraží 15:10, +0 min |
| 20 | 15:20 Horažďovice, žst → Strakonice, autobusové nádraží 15:49 | 955: Horažďovice, žst 15:20, +0 min |
| 22 | 15:45 Střelské Hoštice, Sedlo → Strakonice, autobusové nádraží 16:14 | 955 Sedlo: Střelské Hoštice, Sedlo 15:45, +0 min |
| 21 | 16:00 Strakonice, autobusové nádraží → Horažďovice, žst 16:40 | 955: Strakonice, autobusové nádraží 16:10, +10 min |
| 24 | 16:20 Horažďovice, žst → Strakonice, autobusové nádraží 16:49 | 955: Horažďovice, žst 16:20, +0 min |
| 23 | 16:45 Strakonice, autobusové nádraží → Střelské Hoštice, Sedlo 17:11 | 955 Sedlo: Strakonice, autobusové nádraží 16:45, +0 min |
| 25 | 17:10 Strakonice, autobusové nádraží → Horažďovice, žst 17:36 | 955: Strakonice, autobusové nádraží 17:10, +0 min |
| 26 | 17:20 Horažďovice, žst → Strakonice, autobusové nádraží 17:46 | 955: Horažďovice, žst 17:20, +0 min |
| 28 | 18:20 Horažďovice, žst → Strakonice, autobusové nádraží 18:46 | 955: Horažďovice, žst 18:20, +0 min |
| 27 | 18:30 Strakonice, autobusové nádraží → Horažďovice, žst 18:56 | 955: Strakonice, autobusové nádraží 18:10, -20 min |
| 30 | 19:20 Horažďovice, žst → Strakonice, autobusové nádraží 19:46 | 955: Horažďovice, žst 19:20, +0 min |

Typed departures no real trip is nearest to: 955 Horažďovice, žst 13:20, 955 Strakonice, autobusové nádraží 13:10, 955 Strakonice, autobusové nádraží 19:10, 955 Sedlo Střelské Hoštice, Sedlo 17:40.

### 958 – Blatná-Kadov-Svéradice-Horažďovice

3 / 3, the first only to Svéradice. All to Horažďovice with one bus: 12:03 for 12:08, Svéradice 12:57 for 12:40, Kadov 13:10 for 12:54.

- **958** every 480, 1 bus: Blatná, žst 12:03 15:02 17:05 → Horažďovice, žst (42 min); Horažďovice, žst 12:47 15:50 18:10 → Blatná, žst (45 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 5 | 12:08 Blatná, žst → Svéradice 12:39 | 958: Blatná, žst 12:03, -5 min |
| 6 | 12:40 Svéradice → Blatná, žst 13:13 | 958: Horažďovice, žst 12:47, +18 min |
| 7 | 15:02 Blatná, žst → Horažďovice, žst 15:44 | 958: Blatná, žst 15:02, +0 min |
| 8 | 15:50 Horažďovice, žst → Blatná, žst 16:35 | 958: Horažďovice, žst 15:50, +0 min |
| 9 | 17:05 Blatná, žst → Horažďovice, žst 17:49 | 958: Blatná, žst 17:05, +0 min |
| 10 | 18:10 Horažďovice, žst → Blatná, žst 18:55 | 958: Horažďovice, žst 18:10, +0 min |

### 959 – Blatná-Lnáře-Předmíř-Mladý Smolivec

5 / 5. Mladý Smolivec 13:45, 17:20, 19:00 / 14:30, 18:18, Předmíř 15:40 / 16:15, Radošice 15:10 (and 11:58) / 12:48, 16:25. Two pairs of ends, each exact with one bus; the Předmíř pair fits the bus of Mladý Smolivec when it runs on there.

- **959** every 480, 1 bus: Blatná, Palackého 13:45 15:40 17:20 19:00 → Mladý Smolivec (41 min); Mladý Smolivec 12:18 14:30 16:23 18:18 → Blatná, Palackého (37 min)
- **959 Radošice** every 480, 1 bus: Blatná, Palackého 15:10 19:58 → Mladý Smolivec, Radošice (51 min); Mladý Smolivec, Radošice 12:51 16:25 → Blatná, Palackého (45 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 10 | 12:48 Mladý Smolivec, Radošice → Blatná, Palackého 13:33 | 959 Radošice: Mladý Smolivec, Radošice 12:51, +3 min |
| 9 | 13:45 Blatná, Palackého → Mladý Smolivec 14:26 | 959: Blatná, Palackého 13:45, +0 min |
| 12 | 14:30 Mladý Smolivec → Blatná, Palackého 15:07 | 959: Mladý Smolivec 14:30, +0 min |
| 11 | 15:10 Blatná, Palackého → Mladý Smolivec, Radošice 16:01 | 959 Radošice: Blatná, Palackého 15:10, +0 min |
| 13 | 15:40 Blatná, Palackého → Předmíř 16:12 | 959: Blatná, Palackého 15:40, +0 min |
| 14 | 16:15 Předmíř → Blatná, Palackého 16:45 | 959: Mladý Smolivec 16:23, +15 min |
| 16 | 16:25 Mladý Smolivec, Radošice → Blatná, Palackého 17:10 | 959 Radošice: Mladý Smolivec, Radošice 16:25, +0 min |
| 15 | 17:20 Blatná, Palackého → Mladý Smolivec 17:56 | 959: Blatná, Palackého 17:20, +0 min |
| 18 | 18:18 Mladý Smolivec → Blatná, Palackého 18:55 | 959: Mladý Smolivec 18:18, +0 min |
| 17 | 19:00 Blatná, Palackého → Mladý Smolivec 19:39 | 959: Blatná, Palackého 19:00, +0 min |

Typed departures no real trip is nearest to: 959 Mladý Smolivec 12:18, 959 Radošice Blatná, Palackého 19:58.

### 385081 – Strakonice,,aut.nádr.-Strakonice,,Sídliště-Strakonice,Starý Dražejov,

The five licences are the strings of three or four buses. Bus station – Sídliště or Starý Dražejov over all of them 10 / 10: by Radomyšlská 6 / 5, by Mírová 2 / 3, by the hospital 2 / 2. 82 + 85 carries 4 / 4 of them, this line the rest: by Radomyšlská and by Mírová every 120 each, one bus on four rows. The round by Podsrp-prodejna is part of the real 15:12 (also 17:25). Two lines of two rows need 2 buses.

- **MHD Strakonice 81** every 120, 1 bus: Strakonice, autobusové nádraží 12:40 14:40 16:40 18:40 → Strakonice, Starý Dražejov (28 min); Strakonice, Starý Dražejov 13:12 15:12 17:12 19:12 → Strakonice, autobusové nádraží (33 min); Strakonice, autobusové nádraží 13:55 15:55 17:55 19:55 → Strakonice, Starý Dražejov (22 min); Strakonice, Starý Dražejov 12:20 14:20 16:20 18:20 → Strakonice, autobusové nádraží (17 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 9 | 12:25 Strakonice, autobusové nádraží → Strakonice, Starý Dražejov 12:50 | MHD Strakonice 81: Strakonice, autobusové nádraží 12:40, +15 min |
| 10 | 12:55 Strakonice, Starý Dražejov → Strakonice, autobusové nádraží 13:20 | MHD Strakonice 81: Strakonice, Starý Dražejov 13:12, +17 min |
| 11 | 13:35 Strakonice, autobusové nádraží → Strakonice, Starý Dražejov 13:57 | MHD Strakonice 82 + 85: Strakonice, Modlešovice 12:55, -20 min |
| 13 | 13:55 Strakonice, autobusové nádraží → Strakonice, Sídliště 14:07 | MHD Strakonice 81: Strakonice, autobusové nádraží 13:55, +0 min |
| 14 | 14:10 Strakonice, Starý Dražejov → Strakonice, autobusové nádraží 14:27 | MHD Strakonice 81: Strakonice, Starý Dražejov 14:20, +10 min |
| 12 | 14:12 Strakonice, Sídliště → Strakonice, autobusové nádraží 14:28 | MHD Strakonice 81: Strakonice, Starý Dražejov 14:20, +13 min |
| 15 | 14:37 Strakonice, autobusové nádraží → Strakonice, Starý Dražejov 15:05 | MHD Strakonice 81: Strakonice, autobusové nádraží 14:40, +3 min |
| 16 | 15:12 Strakonice, Starý Dražejov → Strakonice, autobusové nádraží 15:45 | MHD Strakonice 81: Strakonice, Starý Dražejov 15:12, +0 min |
| 4 | 17:25 Strakonice, autobusové nádraží → Strakonice, autobusové nádraží 17:35 | MHD Strakonice 81: Strakonice, Starý Dražejov 17:12, +9 min |

Typed departures no real trip is nearest to: MHD Strakonice 81 Strakonice, Starý Dražejov 12:20, MHD Strakonice 81 Strakonice, Starý Dražejov 16:20, MHD Strakonice 81 Strakonice, Starý Dražejov 19:12, MHD Strakonice 81 Strakonice, autobusové nádraží 15:55, MHD Strakonice 81 Strakonice, autobusové nádraží 16:40, MHD Strakonice 81 Strakonice, autobusové nádraží 18:40, MHD Strakonice 81 Strakonice, autobusové nádraží 19:55.

### 385082 – Strakonice,Modlešovice,-Strakonice,,aut.nádr.-Strakonice,,Sídliště-Strakonice,Starý Dražejov

Modlešovice 4 / 4 (12:20, 14:30, 16:23, 18:40 from the bus station; 12:40, 15:05, 16:55, 19:05 back), in turn as 82 and 85, one chain without a gap: 15:55, 16:43 / 16:55, 17:40 / 17:45, 18:55 / 19:05, 19:50 / 19:55. Every 240 on four rows with one bus; 82 every 120 and 85 apart need 2 and leave Starý Dražejov together at 14:00. The number changes only at the two ends. The 12:55 and the 16:55 back run on the road of the 9:00 (45 minutes, the time of the 16:55), so that Hajská has a bus towards the town.

- **MHD Strakonice 82 + 85** every 240, 1 bus: Strakonice, Starý Dražejov 15:55 19:55 → Strakonice, Modlešovice (48 min); Strakonice, Modlešovice 12:55 16:55 → Strakonice, Starý Dražejov (45 min); Strakonice, Starý Dražejov 13:50 17:50 → Strakonice, Modlešovice (48 min); Strakonice, Modlešovice 15:05 19:05 → Strakonice, Starý Dražejov (45 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 21 | 12:40 Strakonice, Modlešovice → Strakonice, autobusové nádraží 13:00 | MHD Strakonice 82 + 85: Strakonice, Modlešovice 12:55, +15 min |
| 26 | 13:20 Strakonice, autobusové nádraží → Strakonice, Podsrp - hájenka 13:32 | MHD Strakonice 81: Strakonice, Starý Dražejov 13:12, +14 min, change on the way to the end |
| 23 | 13:35 Strakonice, Podsrp - hájenka → Strakonice, Starý Dražejov 14:09 | MHD Strakonice 81: Strakonice, autobusové nádraží 13:55, +8 min |
| 27 | 15:05 Strakonice, Modlešovice → Strakonice, Starý Dražejov 15:48 | MHD Strakonice 82 + 85: Strakonice, Modlešovice 15:05, +0 min |
| 32 | 15:55 Strakonice, Starý Dražejov → Strakonice, Modlešovice 16:43 | MHD Strakonice 82 + 85: Strakonice, Starý Dražejov 15:55, +0 min |
| 52 | 16:00 Strakonice, Sídliště → Strakonice, autobusové nádraží 16:18 | MHD Strakonice 82 + 85: Strakonice, Starý Dražejov 15:55, +3 min |
| 29 | 16:55 Strakonice, Modlešovice → Strakonice, Starý Dražejov 17:40 | MHD Strakonice 82 + 85: Strakonice, Modlešovice 16:55, +0 min |
| 47 | 17:55 Strakonice, autobusové nádraží → Strakonice, Starý Dražejov 18:17 | MHD Strakonice 81: Strakonice, autobusové nádraží 17:55, +0 min |
| 54 | 18:20 Strakonice, Starý Dražejov → Strakonice, autobusové nádraží 18:35 | MHD Strakonice 81: Strakonice, Starý Dražejov 18:20, +0 min |
| 42 | 19:55 Strakonice, Starý Dražejov → Strakonice, Podsrp-prodejna 20:32 | MHD Strakonice 82 + 85: Strakonice, Starý Dražejov 19:55, +0 min |

### 385083 – Strakonice,,aut.nádr.-Strakonice, Nový Dražejov-Katovice

3 / 3 exact. 84 runs once in the afternoon (14:20, back at 14:42, the 14:45 of 83 follows); its rounds of 8:02 (the 7:50 after its loop by Podsrp-prodejna) and 10:00 fit the same bus, so the third row has three departures and nothing is invented.

- **MHD Strakonice 83 + 84** every 480, 1 bus: Strakonice, autobusové nádraží 12:35 14:45 16:35 → Katovice, U Trčků (20 min); Katovice, U Trčků 13:00 15:20 17:00 → Strakonice, autobusové nádraží (20 min); Strakonice, autobusové nádraží 14:20 16:02 18:00 → Strakonice, autobusové nádraží (22 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 15 | 12:35 Strakonice, autobusové nádraží → Katovice 12:53 | MHD Strakonice 83 + 84: Strakonice, autobusové nádraží 12:35, +0 min, change on the way to the end |
| 16 | 13:00 Katovice → Strakonice, autobusové nádraží 13:18 | MHD Strakonice 83 + 84: Katovice, U Trčků 13:00, +1 min |
| 19 | 14:45 Strakonice, autobusové nádraží → Katovice, U Trčků 15:05 | MHD Strakonice 83 + 84: Strakonice, autobusové nádraží 14:45, +0 min |
| 18 | 15:20 Katovice, U Trčků → Strakonice, autobusové nádraží 15:40 | MHD Strakonice 83 + 84: Katovice, U Trčků 15:20, +0 min |
| 21 | 16:35 Strakonice, autobusové nádraží → Katovice, U Trčků 16:55 | MHD Strakonice 83 + 84: Strakonice, autobusové nádraží 16:35, +0 min |
| 22 | 17:00 Katovice, U Trčků → Strakonice, autobusové nádraží 17:20 | MHD Strakonice 83 + 84: Katovice, U Trčků 17:00, +0 min |

Typed departures no real trip is nearest to: MHD Strakonice 83 + 84 Strakonice, autobusové nádraží 16:02, MHD Strakonice 83 + 84 Strakonice, autobusové nádraží 18:00.

### 385084 – Strakonice,,aut.nádr.-Strakonice,,Velké nám.-Strakonice,,Raisova-Strakonice,,aut.nádr.

On the card of 83.


| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 7 | 14:20 Strakonice, autobusové nádraží → Strakonice, autobusové nádraží 14:42 | MHD Strakonice 83 + 84: Strakonice, autobusové nádraží 14:20, +0 min |

### 385085 – Strakonice,Modlešovice-Strakonice,,aut.nádr.-Strakonice,,Raisova-Strakonice,,Sídliště-Strakonice,Starý Dražejov

On the card of 82.


| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 8 | 14:00 Strakonice, Starý Dražejov → Strakonice, Modlešovice 14:48 | MHD Strakonice 82 + 85: Strakonice, Starý Dražejov 13:50, -10 min |
| 11 | 15:40 Strakonice, autobusové nádraží → Strakonice, Sídliště 15:55 | MHD Strakonice 82 + 85: Strakonice, Modlešovice 15:05, -21 min |
| 12 | 17:45 Strakonice, Starý Dražejov → Strakonice, autobusové nádraží 18:10 | MHD Strakonice 82 + 85: Strakonice, Starý Dražejov 17:50, +5 min |
| 16 | 18:40 Strakonice, autobusové nádraží → Strakonice, Modlešovice 18:55 | MHD Strakonice 82 + 85: Strakonice, Starý Dražejov 17:50, -22 min |
| 13 | 19:05 Strakonice, Modlešovice → Strakonice, Starý Dražejov 19:50 | MHD Strakonice 82 + 85: Strakonice, Modlešovice 19:05, +0 min |

## Checks

- Coverage: 440 of 442 afternoon stops are on a line; Vodňany, rybářská škola is on Písecko's 805 and 871, and the turn-off to Křtětice (705) is an exception with its reason. Places: none without a line (Čečelovice, Slivonice and Komušín are on 956, Klatovsko; the village of Křtětice on 871).
- branch: 959 to Radošice is the line 959 Radošice. path: 735 Leskovice's joined road, on its card.
- step4 fails 45 of 94 rows and passing lists 8 lines: plain intervals over uneven real minutes, and third or fourth departures that are the real morning ones; every trip more than 10 minutes off is under To check or named on the card.
- settle_check over the nine pages with plzen-jih and klatovsko, 2 or more short: Třebohostické Chalupy to Záboří 2 to 0 (the two buses of 735 by Leskovice; 737 stops there), on the card of 735; Křtětice to Strakonice 2 to 0 and from Číčenice and Vodňany 6 to 4 (the turn-off of 705), on the card of 705. One short: 706 (the 11:19), 728 (the call at the school of Katovice at 13:17), both on the card.
- far_check: 705 at the turn-off to Křtětice (16:55, 17:09, 17:53), 706 11:19, 725 18:10 and 19:15, 728 12:52 (the school), 735 14:40, 740 16:40: each under To check or on its card.

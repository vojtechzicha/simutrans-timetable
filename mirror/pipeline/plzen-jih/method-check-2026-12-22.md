# Method check, Plzeň-jih, 22 Dec 2026

Timetable: CIS JŘ export of 22 Dec 2026, service day Tue 12 Jan 2027, with the changes of 4 January put in by `scripts/02b_january.py`. Real trips: every trip that leaves its first stop 12:00-20:00. Typed: the departures in the same eight hours.
"Nearest typed departure" may be one of another line of this page on the same road; the minutes say how much later (+) or earlier (-) the bus passes. Nothing was designed for this page before, and no line of ours is in the game.

## Totals

43 public lines with a card, 55 Simutrans lines, 120 timed rows, 157 typed values, 61 buses, 25 lines every 480. The real trips 12:00-20:00 need 56 buses when every bus may run every line, 95 when each line has its own.

## Line by line

### 432 – Plánice-Chocenice-Losiná-Plzeň

Plzeň – Plánice with 462: 4 / 4, so an interval: every 120. Plánice :08 in odd hours is exact three times; :40 in odd hours from Plzeň puts 432 and 462 (14:40) halfway between the buses of 422. The exact form needs 3 buses for three rounds (own calculation, every 480). Blovice – Neurazy 3 / 2: exact it needs 2 buses that stand for hours, every 120 one bus; :25 instead of :42 keeps it 20 minutes from 444 (:45), on the same road to Chocenice. It runs the road by Partoltice, Radochovy and Vojovice (3 real out, none back in the afternoon). Jarov – Žinkovy out 9 typed, 7 real; back 9 and 5.

- **432** every 120, 2 buses: Plzeň TH 13:40 15:40 17:40 19:40 → Plánice, nám. (76 min); Plánice, nám. 13:08 15:08 17:08 19:08 → Plzeň TH (81 min)
- **432 Blovice** every 120, 1 bus: Blovice, žst 13:25 15:25 17:25 19:25 → Neurazy (35 min); Neurazy 12:25 14:25 16:25 18:25 → Blovice, žst (31 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 11 | 13:08 Plánice, nám. → Plzeň TH 14:29 | 432: Plánice, nám. 13:08, +0 min |
| 12 | 13:42 Blovice, žst → Plánice, nám. 14:36 | 432 Blovice: Blovice, žst 13:25, -17 min, change on the way to the end |
| 13 | 15:08 Plánice, nám. → Plzeň TH 16:29 | 432: Plánice, nám. 15:08, +0 min |
| 10 | 15:25 Blovice, žst → Neurazy 16:00 | 432 Blovice: Blovice, žst 15:25, +0 min |
| 14 | 15:35 Plzeň TH → Plánice, nám. 16:51 | 432: Plzeň TH 15:40, +5 min |
| 15 | 16:25 Neurazy → Blovice, žst 16:56 | 432 Blovice: Neurazy 16:25, +0 min |
| 16 | 16:40 Plzeň TH → Plánice, nám. 18:00 | 432 Blovice: Blovice, žst 17:25, +13 min, change on the way to the end |
| 17 | 17:09 Plánice, nám. → Plzeň TH 18:29 | 432: Plánice, nám. 17:08, -1 min |
| 18 | 17:40 Plzeň TH → Plánice, nám. 18:54 | 432: Plzeň TH 17:40, +0 min |
| 19 | 18:45 Neurazy → Blovice, žst 19:16 | 432 Blovice: Neurazy 18:25, -20 min |
| 20 | 19:42 Blovice, žst → Neurazy 20:10 | 432 Blovice: Blovice, žst 19:25, -17 min |

Typed departures no real trip is nearest to: 432 Blovice Neurazy 12:25, 432 Blovice Neurazy 14:25.

### 439 – Plzeň-Štěnovice-Chlum-Nebílovy

Two exact rounds, 1 bus; real turns of one minute at Nebílovy (14:14 / 14:15, 15:51 / 15:52). Only line at Netunice, náves and between Nebílovy and Losiná.

- **439** every 480, 1 bus: Plzeň TH 13:15 14:52 → Nebílovy (59 min); Nebílovy 14:15 15:52 → Plzeň TH (30 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 5 | 13:15 Plzeň TH → Nebílovy 14:14 | 439: Plzeň TH 13:15, +0 min |
| 6 | 14:15 Nebílovy → Plzeň, Slovany 14:35 | 439: Nebílovy 14:15, +0 min |
| 3 | 15:00 Plzeň, Slovany → Nebílovy 15:51 | 439: Plzeň TH 14:52, +0 min |
| 4 | 15:52 Nebílovy → Plzeň TH 16:22 | 439: Nebílovy 15:52, +0 min |

### 462 – Plzeň-Sušice-Kvilda

1 / 1. The two morning and evening trips of the every-480 pattern fall on real ones too (22:40, really 22:47). The Kvilda trips run in July and August and at weekends from May to October.

- **462** every 480, 1 bus: Plzeň TH 14:40 → Sušice, nábřeží (109 min); Sušice, nábřeží 19:20 → Plzeň TH (111 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 3 | 14:40 Plzeň TH → Sušice, nábřeží 16:29 | 462: Plzeň TH 14:40, +0 min |
| 4 | 19:55 Plánice, nám. → Plzeň TH 21:11 | 462: Sušice, nábřeží 19:20, -3 min |

### 523 – Plzeň-Spálené Poříčí-Rožmitál pod Třemšínem

Příbramsko types Plzeň – Rožmitál every 120 (Plzeň :27 in odd hours, Rožmitál :10 in odd hours), on the timetable of the works: out by Kozel and Šťáhlavice, back by Žákava and Šťáhlavy, not by Šťáhlavice. So Šťáhlavice needs 4 back here (12:10, 14:05, 15:59, 17:59) and 2 out: every 120, one bus. Slovany :25 in odd hours and Šťáhlavice :05 in even hours: all six real departures within 6 minutes (13:25 and 14:05 exact). It leaves Slovany 9 minutes before the other line, as the real 13:25 and 13:37 do. Ride from Spálené Poříčí and Nezvěstice to Šťáhlavice without a change: really 15:42 and 17:42, here none (named on the card). The 20:35 trips (24 and 29) are on neither page and leave after 20:00 (named).

- **523 Šťáhlavice** every 120, 1 bus: Plzeň, Slovany 13:25 15:25 17:25 19:25 → Šťáhlavy, Šťáhlavice (24 min); Šťáhlavy, Šťáhlavice 12:05 14:05 16:05 18:05 → Plzeň, Slovany (29 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 18 | 12:10 Šťáhlavy, Šťáhlavice → Plzeň, Slovany 12:38 | 523 Šťáhlavice: Šťáhlavy, Šťáhlavice 12:05, -5 min |
| 20 | 13:04 Rožmitál pod Třemšínem, AS → Plzeň TH 14:27 | 523 Šťáhlavice: Šťáhlavy, Šťáhlavice 14:05, +11 min, change on the way to the end |
| 15 | 13:25 Plzeň, Slovany → Šťáhlavy, Šťáhlavice 13:49 | 523 Šťáhlavice: Plzeň, Slovany 13:25, +0 min |
| 17 | 13:27 Plzeň TH → Rožmitál pod Třemšínem, AS 14:46 | 523 Šťáhlavice: Plzeň, Slovany 13:25, -12 min, change on the way to the end |
| 22 | 14:05 Šťáhlavy, Šťáhlavice → Plzeň, Slovany 14:34 | 523 Šťáhlavice: Šťáhlavy, Šťáhlavice 14:05, +0 min |
| 26 | 15:10 Rožmitál pod Třemšínem, AS → Plzeň TH 16:32 | 523 Šťáhlavice: Šťáhlavy, Šťáhlavice 16:05, +6 min, change on the way to the end |
| 19 | 15:20 Plzeň, Slovany → Šťáhlavy, Šťáhlavice 15:44 | 523 Šťáhlavice: Plzeň, Slovany 15:25, +5 min |
| 21 | 15:27 Plzeň TH → Rožmitál pod Třemšínem, AS 16:38 | 523 Šťáhlavice: Plzeň, Slovany 15:25, -12 min, change on the way to the end |
| 28 | 17:10 Rožmitál pod Třemšínem, AS → Plzeň TH 18:32 | 523 Šťáhlavice: Šťáhlavy, Šťáhlavice 18:05, +6 min, change on the way to the end |
| 23 | 17:27 Plzeň TH → Rožmitál pod Třemšínem, AS 18:45 | 523 Šťáhlavice: Plzeň, Slovany 17:25, -9 min, change on the way to the end |
| 25 | 19:27 Plzeň TH → Rožmitál pod Třemšínem, AS 20:42 | 523 Šťáhlavice: Plzeň, Slovany 19:25, -8 min, change on the way to the end |

### 411 – Nepomuk,město-Nepomuk,žel.st.

One bus each way after 18:00; every stop has typed buses within 18 minutes. Left out.

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 7 | 18:50 Nepomuk, město → Nepomuk, žst 18:59 | 446 Blatná: Nepomuk, město 18:44, -6 min |
| 8 | 19:55 Nepomuk, žst → Nepomuk, město 20:01 | 434: Nepomuk, žst 19:40, -15 min |

### 421 – Přeštice-Předenice-Štěnovice-Plzeň

At Čižice 13 out, 10 back. Two hourly patterns :00 and :30 as really from Plzeň: 16 / 16. Borek – Nebílovy: 8 out / 6 back real, 8 / 8 typed; Přeštice 5 / 5 real, 8 / 8 typed. Every 90 to Přeštice needs the same 2 buses and loses the real minutes. The :00 pattern is split by the run-on with 433 (two links, typed): in odd hours to Řenče, in even hours to Předenice, 1 bus each; with one real joined round every 480 and seven other departures it would take 3 buses. Running time: 59 out (trip 30), 53 back (43); turns 4 and 4. Spacing at Čižice to Plzeň :18 and :56.

- **421** every 60, 2 buses: Plzeň TH 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30 → Přeštice, žst (59 min); Přeštice, žst 12:33 13:33 14:33 15:33 16:33 17:33 18:33 19:33 → Plzeň TH (53 min)
- **421 Netunice** every 120, 1 bus: Plzeň TH 12:00 14:00 16:00 18:00 → Předenice (55 min); Předenice 13:01 15:01 17:01 19:01 → Plzeň TH (50 min)
- **421 + 433** every 120, 1 bus: Plzeň TH 13:00 15:00 17:00 19:00 → Netunice (44 min); on as 433 → Řenče, u školy (9 min); Řenče, u školy 13:55 15:55 17:55 19:55 → Netunice (8 min); on as 421 → Plzeň TH (44 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 23 | 12:08 Přeštice, žst → Plzeň TH 13:17 | 421: Přeštice, žst 12:33, +25 min |
| 22 | 12:30 Plzeň TH → Přeštice, nám. 13:25 | 421: Plzeň TH 12:30, +0 min |
| 20 | 13:00 Plzeň TH → Netunice 13:44 | 421 + 433: Plzeň TH 13:00, +0 min |
| 25 | 13:30 Přeštice, nám. → Plzeň TH 14:23 | 421: Přeštice, žst 13:33, +5 min |
| 24 | 14:00 Plzeň TH → Předenice 14:55 | 421 Netunice: Plzeň TH 14:00, +0 min |
| 41 | 14:04 Netunice → Plzeň TH 14:48 | 421 + 433: Netunice 14:03, -1 min |
| 28 | 14:35 Plzeň TH → Přeštice, nám. 15:29 | 421: Plzeň TH 14:30, -5 min |
| 29 | 15:04 Předenice → Plzeň TH 15:52 | 421 Netunice: Předenice 15:01, -3 min |
| 26 | 15:05 Plzeň TH → Netunice 15:53 | 421 + 433: Plzeň TH 15:00, -5 min |
| 43 | 15:23 Přeštice, žst → Plzeň TH 16:16 | 421: Přeštice, žst 15:33, +10 min |
| 30 | 15:30 Plzeň TH → Přeštice, žst 16:29 | 421: Plzeň TH 15:30, +0 min |
| 32 | 16:00 Plzeň TH → Štěnovický Borek, Nebílovský Borek 16:40 | 421 Netunice: Plzeň TH 16:00, +0 min |
| 31 | 16:04 Netunice → Plzeň TH 16:48 | 421 + 433: Netunice 16:03, -1 min |
| 33 | 16:25 Přeštice, žst → Plzeň TH 17:16 | 421: Přeštice, žst 16:33, +8 min |
| 34 | 16:30 Plzeň TH → Přeštice, nám. 17:24 | 421: Plzeň TH 16:30, +0 min |
| 36 | 17:00 Plzeň TH → Předenice 17:49 | 421 + 433: Plzeň TH 17:00, +0 min, change on the way to the end |
| 27 | 17:13 Štěnovický Borek, Nebílovský Borek → Plzeň TH 17:47 | 421 Netunice: Předenice 17:01, +0 min |
| 46 | 17:30 Plzeň TH → Čižice 18:01 | 421: Plzeň TH 17:30, +0 min |
| 50 | 18:00 Plzeň TH → Štěnovický Borek, Nebílovský Borek 18:37 | 421 Netunice: Plzeň TH 18:00, +0 min |
| 45 | 18:02 Čižice → Plzeň TH 18:28 | 421: Přeštice, žst 17:33, -7 min |
| 38 | 18:35 Plzeň TH → Přeštice, žst 19:36 | 421: Plzeň TH 18:30, -5 min |
| 35 | 18:43 Štěnovický Borek, Nebílovský Borek → Plzeň TH 19:20 | 421: Přeštice, žst 18:33, +6 min |
| 42 | 19:30 Plzeň TH → Štěnovický Borek, Nebílovský Borek 20:02 | 421: Plzeň TH 19:30, +0 min, change on the way to the end |

Typed departures no real trip is nearest to: 421 Přeštice, žst 19:33, 421 + 433 Plzeň TH 19:00, 421 + 433 Řenče, u školy 15:55, 421 + 433 Řenče, u školy 17:55, 421 + 433 Řenče, u školy 19:55, 421 Netunice Plzeň TH 12:00, 421 Netunice Předenice 13:01, 421 Netunice Předenice 19:01.

### 422 – Blovice-Chlum-Plzeň

At Losiná from Plzeň 15 real (422 nine, 432 three, 462, 439 two), typed 15; towards Plzeň 11, typed 15. Every 60 at :10 keeps five of nine real minutes; every 80 (2 buses) would give 13 at Losiná. All by Únětice (3 of 6 each way really), its only line. The empty run Blovice žst – náměstí is the real one: the real buses end at the station, four of six start at náměstí.

- **422** every 60, 3 buses: Plzeň TH 12:10 13:10 14:10 15:10 16:10 17:10 18:10 19:10 → Blovice, žst (68 min); empty → Blovice, nám. (5 min); Blovice, nám. 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 → Plzeň TH (72 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 15 | 12:00 Blovice, nám. → Plzeň TH 13:06 | 422: Blovice, nám. 11:40, -20 min |
| 18 | 12:40 Plzeň TH → Blovice, žst 13:37 | 422: Plzeň TH 12:10, -30 min |
| 17 | 12:48 Blovice, nám. → Plzeň TH 13:52 | 422: Blovice, nám. 12:40, -8 min |
| 20 | 13:35 Plzeň TH → Chválenice, požární nádrž 14:00 | 432: Plzeň TH 13:40, +5 min, change on the way to the end |
| 19 | 13:40 Blovice, nám. → Plzeň TH 14:52 | 422: Blovice, nám. 13:40, +0 min |
| 24 | 14:10 Plzeň TH → Blovice, žst 15:12 | 422: Plzeň TH 14:10, +0 min |
| 21 | 14:53 Blovice, nám. → Plzeň TH 15:57 | 422: Blovice, nám. 14:40, -13 min |
| 26 | 15:10 Plzeň TH → Blovice, žst 16:18 | 422: Plzeň TH 15:10, +0 min |
| 23 | 15:45 Blovice, žst → Plzeň TH 16:49 | 422: Blovice, nám. 15:40, +0 min |
| 28 | 16:10 Plzeň TH → Blovice, žst 17:18 | 422: Plzeň TH 16:10, +0 min |
| 25 | 16:53 Blovice, žst → Plzeň TH 17:49 | 422: Blovice, nám. 16:40, -8 min |
| 30 | 17:10 Plzeň TH → Chlum (okres Plzeň-jih) 17:49 | 422: Plzeň TH 17:10, +0 min |
| 32 | 18:10 Plzeň TH → Blovice, žst 19:05 | 422: Plzeň TH 18:10, +0 min |
| 34 | 18:50 Plzeň TH → Blovice, žst 19:43 | 422: Plzeň TH 19:10, +20 min |
| 36 | 19:35 Plzeň TH → Chválenice, požární nádrž 19:55 | 432: Plzeň TH 19:40, +5 min, change on the way to the end |
| 27 | 19:56 Chválenice, obecní úřad → Plzeň TH 20:27 | 432: Plánice, nám. 19:08, +6 min |

Typed departures no real trip is nearest to: 422 Blovice, nám. 17:40, 422 Blovice, nám. 18:40, 422 Blovice, nám. 19:40, 422 Plzeň TH 13:10.

### 431 – Letiny-Řenče-Dolní Lukavice-Plzeň

7 out, 5 back between Bory and Letiny. Hourly on two roads, because from Plzeň Řenče has 3 and Osek with Hradčany 4 real buses and no real trip serves both. Same 2 buses as one line every 60. Bory 15:08 exact, 13:08 and 17:08 for 13:20 and 17:20.

- **431** every 120, 1 bus: Plzeň, Bory 12:20 14:20 16:20 18:20 → Letiny, lázně (38 min); Letiny, lázně 13:05 15:05 17:05 19:05 → Plzeň, Bory (37 min)
- **431 Osek** every 120, 1 bus: Plzeň, Bory 13:08 15:08 17:08 19:08 → Letiny, lázně (46 min); Letiny, lázně 12:05 14:05 16:05 18:05 → Plzeň, Bory (37 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 12 | 12:20 Plzeň, Bory → Letiny, lázně 12:58 | 431: Plzeň, Bory 12:20, +0 min |
| 13 | 13:05 Letiny, lázně → Plzeň, Bory 13:42 | 431: Letiny, lázně 13:05, +0 min |
| 14 | 13:20 Plzeň, Bory → Letiny, lázně 13:59 | 431 Osek: Plzeň, Bory 13:08, -12 min |
| 15 | 14:05 Letiny, lázně → Plzeň, Bory 14:42 | 431 Osek: Letiny, lázně 14:05, +0 min |
| 16 | 14:12 Přeštice, žst → Dolní Lukavice, Snopoušovy 14:26 | 421: Přeštice, žst 14:33, +21 min |
| 18 | 14:20 Plzeň, Bory → Letiny, lázně 14:59 | 431: Plzeň, Bory 14:20, +0 min |
| 19 | 14:30 Dolní Lukavice, Snopoušovy → Přeštice, nám. 14:41 | 421: Plzeň TH 13:30, -15 min |
| 21 | 15:05 Letiny, lázně → Plzeň, Bory 15:42 | 431: Letiny, lázně 15:05, +0 min |
| 20 | 15:08 Plzeň, Bory → Letiny, lázně 15:54 | 431 Osek: Plzeň, Bory 15:08, +0 min |
| 25 | 16:05 Letiny, lázně → Plzeň, Bory 16:42 | 431 Osek: Letiny, lázně 16:05, +0 min |
| 22 | 16:20 Plzeň, Bory → Letiny, lázně 17:06 | 431: Plzeň, Bory 16:20, +0 min |
| 23 | 17:10 Letiny, lázně → Plzeň, Bory 17:47 | 431: Letiny, lázně 17:05, -5 min |
| 4 | 17:12 Přeštice, žst → Řenče, Libákovice 17:32 | 431 Osek: Plzeň, Bory 17:08, +11 min |
| 24 | 17:20 Plzeň, Bory → Letiny, lázně 18:01 | 431 Osek: Plzeň, Bory 17:08, -12 min |
| 26 | 18:40 Plzeň, Bory → Letiny, lázně 19:28 | 431: Plzeň, Bory 18:20, -20 min |

Typed departures no real trip is nearest to: 431 Letiny, lázně 19:05, 431 Osek Letiny, lázně 12:05, 431 Osek Plzeň, Bory 19:08.

### 433 – Přeštice-Řenče,Plevňov/Netunice

3 out / 4 back on its own, with the 17:12 of 431 4 / 4 at Řenče. Every 90, one bus, two rows. Exact, the buses would have three ends (Řenče, Libákovice, Plevňov), four rows. Road out: trip 7 to Libákovice, trip 11 on to Plevňov (without its detour by Na Jordáně).

- **433** every 90, 1 bus: Přeštice, žst 12:10 13:40 15:10 16:40 18:10 19:40 → Řenče, Plevňov (28 min); Řenče, Plevňov 12:45 14:15 15:45 17:15 18:45 → Přeštice, žst (29 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 10 | 12:55 Řenče, Libákovice → Přeštice, žst 13:19 | 433: Řenče, Plevňov 12:45, -5 min |
| 11 | 13:38 Přeštice, žst → Řenče, Plevňov 14:13 | 433: Přeštice, žst 13:40, +2 min |
| 9 | 13:45 Netunice → Řenče, u školy 13:54 | 421 + 433: Netunice 13:44, -1 min |
| 12 | 13:55 Řenče, u školy → Netunice 14:03 | 421 + 433: Řenče, u školy 13:55, +0 min |
| 14 | 14:15 Řenče, Plevňov → Přeštice, žst 14:44 | 433: Řenče, Plevňov 14:15, +0 min |
| 13 | 15:10 Přeštice, žst → Řenče, u školy 15:27 | 433: Přeštice, žst 15:10, +0 min |
| 16 | 15:32 Řenče, u školy → Přeštice, žst 15:52 | 433: Řenče, Plevňov 15:45, +21 min |
| 17 | 16:10 Přeštice, žst → Řenče, Libákovice 16:30 | 433: Přeštice, žst 16:40, +30 min |
| 22 | 16:32 Řenče, Libákovice → Přeštice, žst 16:52 | 431 Osek: Letiny, lázně 16:05, -20 min, change on the way to the end |

Typed departures no real trip is nearest to: 433 Přeštice, žst 12:10, 433 Přeštice, žst 18:10, 433 Přeštice, žst 19:40, 433 Řenče, Plevňov 17:15, 433 Řenče, Plevňov 18:45.

### 434 – Nepomuk-Skašov-Horšice-Přeštice

From Přeštice 8 (one of them the loop), to Přeštice 6 with the loop; Nepomuk 2 out, 3 back. Hourly :10 = seven of eight real minutes. Nepomuk every 120 (2 buses: 68 + 69 minutes) at 14:10 and 13:40, 15:40 real; Březí every 120. The way back from Březí goes by Vitouň (12:55 and 15:40 really do), with the road and the 34 minutes of trip 25, the one from Nepomuk by Dolce, so both roads have at least the real number: Dolce 5 real, 5 typed; Vitouň 2, 4. It passes Skašov at :58 in odd hours, so from Nepomuk to Vitouň there is no useful change. The loop 13:34 is the only bus out to Vitouň. Skašov to Přeštice :19 and :58: the bus of the Březí line has to be back for :10, no better place exists.

- **434** every 120, 2 buses: Přeštice, žst 12:10 14:10 16:10 18:10 → Nepomuk, žst (68 min); Nepomuk, žst 13:40 15:40 17:40 19:40 → Přeštice, žst (69 min)
- **434 Březí** every 120, 1 bus: Přeštice, žst 13:10 15:10 17:10 19:10 → Žinkovy, Březí (37 min); Žinkovy, Březí 13:49 15:49 17:49 19:49 → Přeštice, žst (34 min)
- **434 Vitouň** every 480, 1 bus: Přeštice, žst 13:34 → Přeštice, žst (37 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 16 | 12:12 Přeštice, žst → Skašov 12:45 | 434: Přeštice, žst 12:10, -2 min |
| 19 | 12:55 Skašov → Přeštice, žst 13:22 | 434: Nepomuk, žst 11:40, -39 min |
| 18 | 13:34 Přeštice, žst → Horšice 13:55 | 434 Vitouň: Přeštice, žst 13:34, +0 min |
| 23 | 13:40 Nepomuk, žst → Přeštice, žst 14:49 | 434: Nepomuk, žst 13:40, +0 min |
| 21 | 13:56 Horšice → Přeštice, nám. 14:08 | 434 Vitouň: Přeštice, žst 13:34, -2 min |
| 20 | 14:10 Přeštice, žst → Nepomuk, žst 15:18 | 434: Přeštice, žst 14:10, +0 min |
| 24 | 15:10 Přeštice, žst → Nepomuk, žst 16:17 | 434 Březí: Přeštice, žst 15:10, +0 min, change on the way to the end |
| 25 | 15:40 Nepomuk, žst → Přeštice, žst 16:44 | 434: Nepomuk, žst 15:40, +0 min |
| 26 | 16:15 Přeštice, žst → Žinkovy, Březí 16:52 | 434: Přeštice, žst 16:10, -5 min |
| 27 | 16:38 Nepomuk, žst → Přeštice, žst 17:42 | 444: Nepomuk, žst 16:37, -1 min, change on the way to the end |
| 28 | 17:10 Přeštice, žst → Skašov 17:42 | 434 Březí: Přeštice, žst 17:10, +0 min |
| 29 | 18:10 Skašov → Přeštice, žst 18:40 | 434: Nepomuk, žst 17:40, +6 min |
| 30 | 18:10 Přeštice, žst → Žinkovy, Březí 18:45 | 434: Přeštice, žst 18:10, +0 min |
| 32 | 19:10 Přeštice, žst → Žinkovy, Březí 19:45 | 434 Březí: Přeštice, žst 19:10, +0 min |

Typed departures no real trip is nearest to: 434 Březí Přeštice, žst 13:10, 434 Březí Žinkovy, Březí 13:49, 434 Březí Žinkovy, Březí 15:49, 434 Březí Žinkovy, Březí 17:49, 434 Březí Žinkovy, Březí 19:49.

### 435 – Přeštice-Měčín-Měčín,Petrovice

6 / 6. Every 60 with one bus on the real turns of one minute (15:43 / 15:44, 16:11 / 16:12, 16:43 / 16:44, 17:11 / 17:12); five of six real departures from Přeštice exact. The 12:15 and the 14:15 take 29 minutes back instead of 27; no real bus of that length leaves again at once. Every 80 with one bus: 5 of 12 real trips 20 to 31 minutes off.

- **435** every 60, 1 bus: Přeštice, žst 12:12 13:12 14:12 15:12 16:12 17:12 18:12 19:12 → Měčín, Petrovice (31 min); Měčín, Petrovice 12:44 13:44 14:44 15:44 16:44 17:44 18:44 19:44 → Přeštice, žst (27 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 12 | 12:15 Měčín, Petrovice → Přeštice, žst 12:44 | 435: Měčín, Petrovice 12:44, +29 min |
| 9 | 13:35 Přeštice, žst → Měčín, Petrovice 14:13 | 435: Přeštice, žst 13:12, -23 min |
| 14 | 14:15 Měčín, Petrovice → Přeštice, žst 14:44 | 435: Měčín, Petrovice 14:44, +29 min |
| 11 | 15:12 Přeštice, žst → Měčín, Petrovice 15:43 | 435: Přeštice, žst 15:12, +0 min |
| 16 | 15:44 Měčín, Petrovice → Přeštice, žst 16:11 | 435: Měčín, Petrovice 15:44, +0 min |
| 13 | 16:12 Přeštice, žst → Měčín, Petrovice 16:43 | 435: Přeštice, žst 16:12, +0 min |
| 18 | 16:44 Měčín, Petrovice → Přeštice, žst 17:11 | 435: Měčín, Petrovice 16:44, +0 min |
| 15 | 17:12 Přeštice, žst → Měčín, Petrovice 17:43 | 435: Přeštice, žst 17:12, +0 min |
| 17 | 18:12 Přeštice, žst → Měčín, Petrovice 18:43 | 435: Přeštice, žst 18:12, +0 min |
| 22 | 18:55 Měčín, Petrovice → Přeštice, nám. 19:21 | 435: Měčín, Petrovice 18:44, -11 min |
| 19 | 19:12 Přeštice, žst → Měčín, náves 19:39 | 435: Přeštice, žst 19:12, +0 min |
| 20 | 19:40 Měčín, náves → Přeštice, žst 20:01 | 435: Měčín, Petrovice 19:44, +8 min |

Typed departures no real trip is nearest to: 435 Měčín, Petrovice 13:44, 435 Měčín, Petrovice 17:44, 435 Přeštice, žst 12:12, 435 Přeštice, žst 14:12.

### 436 – Blovice-Letiny-Skašov

4 out, 5 back, of them one school pair Blovice – Letiny 13:50 / 14:05. Without it 3 / 4: every 120, exact but for the 18:03. The school pair is a peak bus with its own real minutes (13:40 and 13:50 are two buses really).

- **436** every 120, 1 bus: Blovice, žst 13:40 15:40 17:40 19:40 → Skašov (36 min); Skašov 12:52 14:52 16:52 18:52 → Blovice, žst (40 min)
- **436 Letiny** every 480, 1 bus: Blovice, žst 13:50 → Letiny, lázně (14 min); Letiny, lázně 14:05 → Blovice, žst (30 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 14 | 12:52 Skašov → Blovice, žst 13:27 | 436: Skašov 12:52, +0 min |
| 13 | 13:40 Blovice, žst → Skašov 14:16 | 436: Blovice, žst 13:40, +0 min |
| 19 | 13:50 Blovice, žst → Letiny, lázně 14:04 | 436 Letiny: Blovice, žst 13:50, +0 min |
| 22 | 14:05 Letiny, lázně → Blovice, žst 14:35 | 436 Letiny: Letiny, lázně 14:05, +0 min |
| 18 | 14:55 Skašov → Blovice, žst 15:35 | 436: Skašov 14:52, -3 min |
| 15 | 15:40 Blovice, žst → Skašov 16:16 | 436: Blovice, žst 15:40, +0 min |
| 20 | 16:52 Skašov → Blovice, žst 17:14 | 436: Skašov 16:52, +0 min |
| 17 | 17:42 Blovice, žst → Skašov 18:02 | 436: Blovice, žst 17:40, -2 min |
| 26 | 18:03 Skašov → Blovice, žst 18:25 | 431 Osek: Letiny, lázně 18:05, -3 min, change on the way to the end |

Typed departures no real trip is nearest to: 436 Blovice, žst 19:40, 436 Skašov 18:52.

### 440 – Blovice-Šťáhlavy-Plzeň

One real trip in the afternoon, the only line at Zdemyslice and Blovice, Kamensko. The way back is the real 5:05 (every 480 = 13:05). The empty run Slovany – Starý Plzenec, nádraží is estimated at 13 minutes from the trips of 523.

- **440** every 480, 1 bus: Starý Plzenec, nádraží 14:10 → Blovice, žst (31 min); Blovice, žst 13:05 → Plzeň, Slovany (45 min); empty → Starý Plzenec, nádraží (13 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 16 | 14:10 Starý Plzenec, nádraží → Blovice, žst 14:41 | 440: Starý Plzenec, nádraží 14:10, +0 min |

Typed departures no real trip is nearest to: 440 Blovice, žst 13:05.

### 441 – Mladý Smolivec-Spálené Poříčí-Nezvěstice

Spálené Poříčí – Nové Mitrovice 4 out / 3 back with the run-on of 443: every 120, 1 bus. Offsets with 443 and 523 on the road Nezvěstice – Spálené Poříčí: out :02 (523), :16 (441), :33 (443); to Nezvěstice :30 (443), :55 (441), :42 the other hour (523). Mean wait out 27 real, 28 typed; back 25 and 20.

- **441** every 120, 1 bus: Nezvěstice, žst 13:16 15:16 17:16 19:16 → Mladý Smolivec (52 min); Mladý Smolivec 12:21 14:21 16:21 18:21 → Nezvěstice, žst (46 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 11 | 12:21 Mladý Smolivec → Nezvěstice, žst 13:07 | 441: Mladý Smolivec 12:21, +0 min |
| 140 | 14:12 Spálené Poříčí → Čížkov, Chynín 14:31 | 443: Nezvěstice, žst 13:33, -17 min, change on the way to the end |
| 8 | 15:16 Nezvěstice, žst → Mladý Smolivec 16:08 | 441: Nezvěstice, žst 15:16, +0 min |
| 15 | 16:23 Mladý Smolivec → Nezvěstice, žst 17:04 | 441: Mladý Smolivec 16:21, -2 min |
| 10 | 16:50 Nezvěstice, žst → Mladý Smolivec 17:42 | 441: Nezvěstice, žst 17:16, +26 min |
| 12 | 18:50 Nezvěstice, žst → Mladý Smolivec 19:33 | 441: Nezvěstice, žst 19:16, +26 min |

Typed departures no real trip is nearest to: 441 Mladý Smolivec 18:21, 441 Nezvěstice, žst 13:16.

### 442 – Nezvěstice-Chválenice-Nezvěstice

One school round, exact. The 15:33 runs on Tuesdays and Thursdays.

- **442** every 480, 1 bus: Nezvěstice, požární zbrojnice 13:55 → Nezvěstice, požární zbrojnice (27 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 2 | 13:55 Nezvěstice, požární zbrojnice → Nezvěstice, žst 14:20 | 442: Nezvěstice, požární zbrojnice 13:55, +0 min |

### 443 – Čížkov,Chynín-Míšov-Nezvěstice

Nezvěstice – Spálené Poříčí 5 out, 6 back; Milínov 4 / 4. Every 120, 1 bus. Out by the road of trip 20 (Žákava, Milínov, Hořehledy): with 441 and 523 Žákava has 12 buses out, really 10; by the road of 17:35 it would have 8. Varta Milínovská is left with the buses back.

- **443** every 120, 1 bus: Nezvěstice, žst 13:33 15:33 17:33 19:33 → Nové Mitrovice (32 min); Nové Mitrovice 12:07 14:07 16:07 18:07 → Nezvěstice, žst (40 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 15 | 12:04 Nové Mitrovice → Nezvěstice, žst 12:44 | 443: Nové Mitrovice 12:07, +3 min |
| 14 | 13:45 Nezvěstice, žst → Spálené Poříčí 14:10 | 443: Nezvěstice, žst 13:33, -12 min |
| 17 | 14:10 Spálené Poříčí → Nezvěstice, žst 14:24 | 443: Nové Mitrovice 14:07, +19 min |
| 71 | 14:33 Čížkov, Chynín → Nezvěstice, žst 15:13 | 441: Mladý Smolivec 14:21, +0 min |
| 16 | 14:50 Nezvěstice, žst → Spálené Poříčí 15:05 | 441: Nezvěstice, žst 15:16, +26 min |
| 19 | 15:10 Spálené Poříčí → Nezvěstice, žst 15:27 | 441: Mladý Smolivec 14:21, -15 min |
| 20 | 15:35 Nezvěstice, žst → Nové Mitrovice 16:07 | 443: Nezvěstice, žst 15:33, -2 min |
| 23 | 16:07 Nové Mitrovice → Nezvěstice, žst 16:47 | 443: Nové Mitrovice 16:07, +0 min |
| 26 | 17:35 Nezvěstice, žst → Nové Mitrovice 18:03 | 443: Nezvěstice, žst 17:33, -2 min |
| 25 | 18:04 Nové Mitrovice → Nezvěstice, žst 18:44 | 443: Nové Mitrovice 18:07, +3 min |
| 28 | 19:32 Nezvěstice, žst → Nové Mitrovice 19:57 | 443: Nezvěstice, žst 19:33, +1 min |
| 73 | 19:58 Nové Mitrovice → Spálené Poříčí 20:21 | 443: Nové Mitrovice 20:07, +9 min |

### 444 – Nepomuk-Chocenice-Blovice

5 out, 3 back: timed at the rate of the way back (every 120, all three exact); 16:45 and 18:45 are listed as buses going home. Every 90 would give 5 with the same bus but bend most minutes by 30.

- **444** every 120, 1 bus: Blovice, žst 13:45 15:45 17:45 19:45 → Nepomuk, žst (36 min); Nepomuk, žst 12:37 14:37 16:37 18:37 → Blovice, žst (37 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 13 | 12:37 Nepomuk, žst → Blovice, žst 13:14 | 444: Nepomuk, žst 12:37, +0 min |
| 12 | 13:45 Blovice, žst → Nepomuk, žst 14:21 | 444: Blovice, žst 13:45, +0 min |
| 15 | 14:37 Nepomuk, žst → Blovice, žst 15:14 | 444: Nepomuk, žst 14:37, +0 min |
| 14 | 15:45 Blovice, žst → Nepomuk, žst 16:21 | 444: Blovice, žst 15:45, +0 min |
| 21 | 16:37 Nepomuk, žst → Blovice, žst 17:13 | 444: Nepomuk, žst 16:37, +0 min |
| 16 | 16:45 Blovice, žst → Nepomuk, žst 17:21 | 448: Plánice, nám. 16:40, +0 min |
| 18 | 17:45 Blovice, žst → Nepomuk, žst 18:21 | 444: Blovice, žst 17:45, +0 min |
| 20 | 18:45 Blovice, žst → Nepomuk, žst 19:21 | 434: Přeštice, žst 18:10, -4 min |

Typed departures no real trip is nearest to: 444 Blovice, žst 19:45, 444 Nepomuk, žst 18:37.

### 445 – Čížkov-Blovice

4 / 4: every 120, one bus.

- **445** every 120, 1 bus: Blovice, žst 13:42 15:42 17:42 19:42 → Čížkov (38 min); Čížkov 12:25 14:25 16:25 18:25 → Blovice, žst (23 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 11 | 12:25 Čížkov → Blovice, žst 12:48 | 445: Čížkov 12:25, +0 min |
| 18 | 13:42 Blovice, žst → Čížkov 14:20 | 445: Blovice, žst 13:42, +0 min |
| 13 | 14:25 Čížkov → Blovice, žst 14:48 | 445: Čížkov 14:25, +0 min |
| 12 | 15:42 Blovice, žst → Čížkov 16:20 | 445: Blovice, žst 15:42, +0 min |
| 17 | 16:25 Čížkov → Blovice, žst 16:48 | 445: Čížkov 16:25, +0 min |
| 14 | 17:00 Blovice, žst → Čížkov 17:31 | 445: Blovice, žst 17:42, +42 min |
| 15 | 17:45 Čížkov → Blovice, žst 18:08 | 445: Čížkov 18:25, +40 min |
| 16 | 19:40 Blovice, žst → Čížkov 20:11 | 445: Blovice, žst 19:42, +2 min |

### 446 – Nepomuk-Kasejovice-Blatná

446 out 3 (13:00, 14:54, 16:35), back 4 (12:45, 14:10, 15:26, 17:45). One bus runs 13:00 – 14:10 – 451 – 14:54 – 15:26 – 451, the other the two from Blatná and the 16:35. The second departure to Blatná is fitted to the return of 18:41 (18:44; the real 10:35 leaves the station, here 10:52).

- **446 + 451** every 480, 1 bus: Nepomuk, město 13:00 → Lnáře, střed (29 min); Lnáře, střed 14:10 → Kasejovice, nám. (6 min); on as 451 → Nepomuk, ZŠ (35 min); Nepomuk, ZŠ 14:54 → Lnáře, střed (27 min); Lnáře, střed 15:26 → Kasejovice, nám. (6 min); on as 451 → Nepomuk, město (25 min)
- **446 Blatná** every 480, 1 bus: Nepomuk, město 16:27 18:44 → Blatná, žst (44 min); Blatná, žst 12:45 17:45 → Nepomuk, město (56 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 8 | 12:45 Blatná, žst → Nepomuk, žst 13:23 | 446 Blatná: Blatná, žst 12:45, +0 min |
| 5 | 13:00 Nepomuk, město → Lnáře, střed 13:29 | 446 + 451: Nepomuk, město 13:00, +0 min |
| 10 | 14:10 Lnáře, střed → Kasejovice, nám. 14:16 | 446 + 451: Lnáře, střed 14:10, +0 min |
| 7 | 14:54 Nepomuk, ZŠ → Lnáře, střed 15:21 | 446 + 451: Nepomuk, ZŠ 14:54, +0 min |
| 12 | 15:26 Lnáře, střed → Kasejovice, nám. 15:32 | 446 + 451: Lnáře, střed 15:26, +0 min |
| 9 | 16:35 Nepomuk, žst → Blatná, žst 17:11 | 446 Blatná: Nepomuk, město 16:27, +1 min |
| 14 | 17:45 Blatná, žst → Nepomuk, město 18:41 | 446 Blatná: Blatná, žst 17:45, +0 min |

### 448 – Nepomuk-Neurazy-Plánice

4 / 3: every 90, one bus (39 + 41 minutes and 10 minutes of turns). Every 120 has the 14:55 or the 15:55 an hour off.

- **448** every 90, 1 bus: Nepomuk, žst 12:55 14:25 15:55 17:25 18:55 → Plánice, nám. (39 min); Plánice, nám. 12:10 13:40 15:10 16:40 18:10 19:40 → Nepomuk, žst (41 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 8 | 12:05 Plánice, nám. → Nepomuk, žst 12:49 | 448: Plánice, nám. 12:10, +5 min |
| 5 | 12:57 Nepomuk, žst → Plánice, nám. 13:36 | 448: Nepomuk, žst 12:55, -2 min |
| 7 | 14:55 Nepomuk, žst → Neurazy 15:17 | 456: Nepomuk, žst 15:00, +5 min, change on the way to the end |
| 10 | 15:10 Plánice, nám. → Nepomuk, žst 15:51 | 448: Plánice, nám. 15:10, +0 min |
| 9 | 15:55 Nepomuk, žst → Neurazy 16:17 | 448: Nepomuk, žst 15:55, +0 min |
| 12 | 17:25 Neurazy → Nepomuk, žst 17:46 | 448: Plánice, nám. 16:40, -30 min |
| 11 | 17:55 Nepomuk, žst → Neurazy 18:15 | 448: Nepomuk, žst 17:25, -30 min |

Typed departures no real trip is nearest to: 448 Nepomuk, žst 14:25, 448 Nepomuk, žst 18:55, 448 Plánice, nám. 13:40, 448 Plánice, nám. 18:10, 448 Plánice, nám. 19:40.

### 449 – Kasejovice,Chloumek-Kasejovice-Chanovice

Out 4 to Řesanice / Chanovice, back 2, Chloumek 1 / 1 (the way back on order only). The ring with Chloumek in front keeps all three real minutes at Kasejovice; Chloumek costs no bus. Chanovice, závod: 14:41 and the real 7:55 back.

- **449** every 480, 1 bus: Kasejovice, nám. 13:30 15:30 16:53 → Kasejovice, nám. (38 min)
- **449 Chanovice** every 480, 1 bus: Kasejovice, nám. 14:41 → Chanovice, závod (15 min); Chanovice, závod 15:55 → Kasejovice, nám. (15 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 14 | 13:30 Kasejovice, nám. → Kasejovice, Chloumek 13:35 | 449: Kasejovice, nám. 13:30, +0 min |
| 13 | 13:37 Kasejovice, Chloumek → Kasejovice, nám. 13:41 | 449: Kasejovice, nám. 13:30, -2 min |
| 11 | 13:42 Kasejovice, nám. → Kasejovice, Řesanice 13:59 | 449: Kasejovice, nám. 13:30, -12 min |
| 18 | 14:00 Kasejovice, Řesanice → Kasejovice, nám. 14:08 | 449: Kasejovice, nám. 13:30, -1 min |
| 15 | 14:41 Kasejovice, nám. → Chanovice, závod 14:56 | 449 Chanovice: Kasejovice, nám. 14:41, +0 min |
| 17 | 15:42 Kasejovice, nám. → Kasejovice, Řesanice 15:59 | 449: Kasejovice, nám. 15:30, -12 min |
| 20 | 16:00 Kasejovice, Řesanice → Kasejovice, nám. 16:08 | 449: Kasejovice, nám. 15:30, -1 min |
| 19 | 17:05 Kasejovice, nám. → Kasejovice, Řesanice 17:19 | 449: Kasejovice, nám. 16:53, -12 min |

Typed departures no real trip is nearest to: 449 Chanovice Chanovice, závod 15:55.

### 451 – Nepomuk-Oselce-Kasejovice

See 446.

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 4 | 14:17 Kasejovice, nám. → Nepomuk, ZŠ 14:52 | 446 + 451: Kasejovice, nám. 14:16, -1 min |
| 6 | 15:33 Kasejovice, nám. → Nepomuk, žst 15:52 | 446 + 451: Kasejovice, nám. 15:32, -1 min |

### 452 – Ždírec,Smederov-Blovice

2 / 2 exact, 1 bus. Trips 1 and 6 (early morning) run on order only and are not typed.

- **452** every 480, 1 bus: Blovice, žst 12:56 15:05 → Ždírec, Smederov (16 min); Ždírec, Smederov 13:15 15:25 → Blovice, žst (16 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 14 | 12:56 Blovice, žst → Ždírec, Smederov 13:12 | 452: Blovice, žst 12:56, +0 min |
| 13 | 13:15 Ždírec, Smederov → Blovice, žst 13:31 | 452: Ždírec, Smederov 13:15, +0 min |
| 18 | 15:05 Blovice, žst → Ždírec, Smederov 15:21 | 452: Blovice, žst 15:05, +0 min |
| 15 | 15:25 Ždírec, Smederov → Blovice, žst 15:41 | 452: Ždírec, Smederov 15:25, +0 min |

### 454 – Kasejovice,Kladrubce-Nepomuk

3 / 2, all exact with 1 bus on four rows and an empty run: 13:37 from the town (34 minutes with the stand at the station), 14:20 back to the station, 15:50 – Mohelnice – 16:13 as one round (trips 8 and 9), 16:35 to Kladrubce. Trips 4 and 5 run on order only.

- **454** every 480, 1 bus: Nepomuk, město 13:37 → Kasejovice, Kladrubce (34 min); Kasejovice, Kladrubce 14:20 → Nepomuk, žst (18 min); Nepomuk, žst 15:50 → Nepomuk, žst (23 min); Nepomuk, žst 16:35 → Kasejovice, Kladrubce (19 min); empty → Nepomuk, město (24 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 6 | 13:37 Nepomuk, město → Kasejovice, Kladrubce 14:11 | 454: Nepomuk, město 13:37, +0 min |
| 7 | 14:20 Kasejovice, Kladrubce → Nepomuk, žst 14:38 | 454: Kasejovice, Kladrubce 14:20, +0 min |
| 8 | 15:50 Nepomuk, žst → Mohelnice 16:00 | 454: Nepomuk, žst 15:50, +0 min |
| 9 | 16:01 Mohelnice → Nepomuk, žst 16:13 | 454: Nepomuk, žst 15:50, -1 min |
| 10 | 16:35 Nepomuk, žst → Kasejovice, Kladrubce 16:54 | 454: Nepomuk, žst 16:35, +0 min |

### 455 – Polánka-Myslív-Nepomuk

3 / 2 exact, the third way back is the real 11:30. Real turns of one minute at Polánka.

- **455** every 480, 1 bus: Nepomuk, žst 12:55 15:00 16:55 → Polánka (34 min); Polánka 13:30 15:35 19:30 → Nepomuk, žst (32 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 6 | 12:55 Nepomuk, žst → Polánka 13:29 | 455: Nepomuk, žst 12:55, +0 min |
| 9 | 13:30 Polánka → Nepomuk, žst 14:02 | 455: Polánka 13:30, +0 min |
| 12 | 15:00 Nepomuk, žst → Polánka 15:34 | 455: Nepomuk, žst 15:00, +0 min |
| 11 | 15:35 Polánka → Nepomuk, žst 15:59 | 455: Polánka 15:35, +0 min |
| 14 | 16:55 Nepomuk, žst → Polánka 17:26 | 455: Nepomuk, žst 16:55, +0 min |

Typed departures no real trip is nearest to: 455 Polánka 19:30.

### 456 – Nepomuk-Chlumy

2 / 2 exact. The first real trip takes 35 minutes, the second 30; the row has 30, the turn at Chlumy (14:40 / 14:41) holds with 35.

- **456** every 480, 1 bus: Nepomuk, žst 14:05 15:00 → Chlumy (30 min); Chlumy 14:41 15:31 → Nepomuk, žst (14 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 7 | 14:05 Nepomuk, žst → Chlumy 14:40 | 456: Nepomuk, žst 14:05, +0 min |
| 8 | 14:41 Chlumy → Nepomuk, žst 14:55 | 456: Chlumy 14:41, +0 min |
| 9 | 15:00 Nepomuk, žst → Chlumy 15:30 | 456: Nepomuk, žst 15:00, +0 min |
| 10 | 15:31 Chlumy → Nepomuk, žst 15:45 | 456: Chlumy 15:31, +0 min |

### 458 – Srby-Nepomuk

2 / 2 exact. The 15:19 leaves the station one minute earlier (15:18) to keep a minute at Srby.

- **458** every 480, 1 bus: Nepomuk, město 12:55 15:09 → Srby, točna u kapličky (20 min); Srby, točna u kapličky 13:16 15:30 → Nepomuk, město (10 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 6 | 12:55 Nepomuk, město → Srby, točna u kapličky 13:15 | 458: Nepomuk, město 12:55, +0 min |
| 5 | 13:16 Srby, točna u kapličky → Nepomuk, žst 13:20 | 458: Srby, točna u kapličky 13:16, +0 min |
| 2 | 15:19 Nepomuk, žst → Srby, točna u kapličky 15:29 | 458: Nepomuk, město 15:09, +0 min |
| 1 | 15:30 Srby, točna u kapličky → Nepomuk, žst 15:34 | 458: Srby, točna u kapličky 15:30, +0 min |

### 460 – Nepomuk-Čížkov-Mladý Smolivec-Kasejovice

3 / 3: every 120, one bus (55 + 56 minutes, turns 4 and 5). Exact it needs 2 buses. With Kasejovice, railway station as the end the round is over 120 minutes. Liškov only on the way out (14:22 real, 16:53 on order).

- **460** every 120, 1 bus: Nepomuk, město 13:50 15:50 17:50 19:50 → Kasejovice, nám. (55 min); Kasejovice, nám. 12:50 14:50 16:50 18:50 → Nepomuk, město (56 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 15 | 13:50 Nepomuk, město → Kasejovice, žst 14:48 | 460: Nepomuk, město 13:50, +0 min, change on the way to the end |
| 16 | 13:50 Kasejovice, žst → Nepomuk, žst 14:45 | 441: Mladý Smolivec 14:21, +17 min, change on the way to the end |
| 20 | 15:10 Kasejovice, žst → Nepomuk, žst 16:02 | 460: Kasejovice, nám. 14:50, -25 min |
| 19 | 16:33 Nepomuk, žst → Mladý Smolivec 17:07 | 460: Nepomuk, město 15:50, -34 min |
| 22 | 17:08 Mladý Smolivec → Nepomuk, město 17:43 | 460: Kasejovice, nám. 16:50, -9 min |
| 21 | 17:50 Nepomuk, město → Mladý Smolivec 18:29 | 460: Nepomuk, město 17:50, +0 min |

Typed departures no real trip is nearest to: 460 Kasejovice, nám. 12:50, 460 Kasejovice, nám. 18:50, 460 Nepomuk, město 19:50.

### 550 – Stod-Holýšov

2 / 2, stops of 621. Exact it needs 2 buses; the 16:50 moved by 11 minutes needs one.

- **550** every 480, 1 bus: Stod, žst 15:05 17:01 → Holýšov, žst (10 min); Holýšov, žst 16:49 17:44 → Stod, žst (10 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 1 | 15:05 Stod, žst → Holýšov, žst 15:15 | 550: Stod, žst 15:05, +0 min |
| 4 | 16:50 Holýšov, u Obuvi → Stod, žst 16:59 | 550: Holýšov, žst 16:49, +0 min |
| 5 | 16:50 Stod, žst → Holýšov, žst 17:00 | 550: Stod, žst 17:01, +11 min |
| 6 | 17:45 Holýšov, u Obuvi → Stod, žst 17:54 | 550: Holýšov, žst 17:44, +0 min |

### 551 – Stod-Merklín-Merklín,Lhota

6 / 5: every 60 at :55 and :35 with 2 buses, as the real afternoon needs; the real trips are 0 to 5 minutes off (every 80 with one bus: 17 on average, 40 at worst).

- **551** every 60, 2 buses: Stod, žst 12:55 13:55 14:55 15:55 16:55 17:55 18:55 19:55 → Buková (28 min); Buková 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 → Stod, žst (31 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 16 | 12:41 Merklín → Stod, žst 13:03 | 551: Buková 12:35, +1 min |
| 13 | 12:55 Stod, žst → Buková 13:23 | 551: Stod, žst 12:55, +0 min |
| 18 | 13:32 Buková → Stod, žst 14:03 | 551: Buková 13:35, +3 min |
| 15 | 14:55 Stod, žst → Buková 15:23 | 551: Stod, žst 14:55, +0 min |
| 20 | 15:35 Buková → Stod, žst 16:03 | 551: Buková 15:35, +0 min |
| 17 | 15:55 Stod, žst → Buková 16:23 | 551: Stod, žst 15:55, +0 min |
| 22 | 16:35 Buková → Stod, žst 17:03 | 551: Buková 16:35, +0 min |
| 19 | 17:00 Stod, žst → Buková 17:28 | 551: Stod, žst 16:55, -5 min |
| 24 | 17:35 Buková → Stod, žst 18:03 | 551: Buková 17:35, +0 min |
| 21 | 17:55 Stod, žst → Merklín 18:16 | 551: Stod, žst 17:55, +0 min |
| 23 | 19:55 Stod, žst → Buková 20:22 | 551: Stod, žst 19:55, +0 min |

Typed departures no real trip is nearest to: 551 Buková 14:35, 551 Buková 18:35, 551 Buková 19:35, 551 Stod, žst 13:55, 551 Stod, žst 18:55.

### 552 – Stod-Honezovice,Hradišťany

3 / 3 besides the 15:14, which is on 555: exact, every 480, 1 bus (12:12 / 12:42, 13:00 / 13:55, 14:12 / 14:16, 14:34 / 15:55, 16:12 / 16:42, 17:00 / 17:55, 18:12 / 18:16). The 11:55 from Stod is real, only the 18:16 back is not. Mířovice and Ves Touškov are 55 minutes from a departure at 15:18.

- **552** every 480, 1 bus: Stod, žst 13:55 15:55 17:55 19:55 → Honezovice, Hradišťany (17 min); Honezovice, Hradišťany 12:42 14:16 16:42 18:16 → Stod, žst (18 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 8 | 12:45 Honezovice → Stod, žst 13:00 | 552: Honezovice, Hradišťany 12:42, +0 min |
| 7 | 13:55 Stod, žst → Honezovice, Hradišťany 14:12 | 552: Stod, žst 13:55, +0 min |
| 10 | 14:16 Honezovice, Hradišťany → Stod, Nádražní 14:32 | 552: Honezovice, Hradišťany 14:16, +0 min |
| 18 | 15:14 Honezovice → Stod, žst 15:29 | 555: Honezovice 15:15, +1 min |
| 9 | 15:55 Stod, žst → Honezovice, Hradišťany 16:12 | 552: Stod, žst 15:55, +0 min |
| 12 | 16:42 Honezovice, Hradišťany → Stod, žst 17:00 | 552: Honezovice, Hradišťany 16:42, +0 min |
| 11 | 17:55 Stod, žst → Honezovice 18:08 | 552: Stod, žst 17:55, +0 min |

Typed departures no real trip is nearest to: 552 Honezovice, Hradišťany 18:16, 552 Stod, žst 19:55.

### 553 – Stod-Heřmanova Huť-Kostelec

13:14 / 14:10 Kostelec exact. 14:04, 14:25, 15:20 and the round 16:00 – Lochousice – 16:26: exact, one bus, four rows and an empty run; it stands at Heřmanova Huť from 15:39 to 16:00, as really.

- **553** every 480, 1 bus: Stod, žst 14:04 → Heřmanova Huť (19 min); Heřmanova Huť 14:25 → Stod, žst (21 min); Stod, žst 15:20 → Heřmanova Huť (19 min); Heřmanova Huť 16:00 → Heřmanova Huť (26 min); empty → Stod, žst (19 min)
- **553 Kostelec** every 480, 1 bus: Stod, žst 13:14 → Kostelec (31 min); Kostelec 14:10 → Stod, žst (34 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 7 | 13:14 Stod, žst → Kostelec 13:45 | 553 Kostelec: Stod, žst 13:14, +0 min |
| 9 | 14:04 Stod, žst → Heřmanova Huť 14:23 | 553: Stod, žst 14:04, +0 min |
| 14 | 14:10 Kostelec → Stod, žst 14:44 | 553 Kostelec: Kostelec 14:10, +0 min |
| 12 | 14:25 Heřmanova Huť → Stod, žst 14:46 | 553: Heřmanova Huť 14:25, +0 min |
| 11 | 15:20 Stod, žst → Heřmanova Huť 15:39 | 553: Stod, žst 15:20, +0 min |
| 16 | 16:00 Heřmanova Huť → Lochousice 16:13 | 553: Heřmanova Huť 16:00, +0 min |
| 3 | 16:15 Lochousice → Heřmanova Huť 16:26 | 553: Heřmanova Huť 16:00, -1 min |

### 554 – Stod-Chotěšov,Losina

One real round in the afternoon (Týnec). Mantov, Losina and Hoříkovice have buses only in the morning (trips 1 – 4) and no other line: one bus runs the morning round, moved so that its first round is the 14:55.

- **554** every 480, 1 bus: Stod, žst 14:55 → Chotěšov, Losina (11 min); Chotěšov, Losina 15:07 → Stod, žst (28 min); Stod, žst 15:37 → Chotěšov, Hoříkovice (10 min); Chotěšov, Hoříkovice 15:48 → Stod, žst (11 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 5 | 14:55 Stod, žst → Chotěšov, Týnec 15:07 | none |
| 6 | 15:08 Chotěšov, Týnec → Stod, žst 15:17 | 554: Chotěšov, Losina 15:07, +13 min |

Typed departures no real trip is nearest to: 554 Chotěšov, Hoříkovice 15:48, 554 Stod, žst 14:55, 554 Stod, žst 15:37.

### 555 – Stod-Lisov-Honezovice

2 / 1 and the 15:14 of 552: two exact rounds.

- **555** every 480, 1 bus: Stod, žst 13:20 14:55 → Honezovice (17 min); Honezovice 13:38 15:15 → Stod, žst (16 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 5 | 13:20 Stod, žst → Honezovice 13:37 | 555: Stod, žst 13:20, +0 min |
| 6 | 13:38 Honezovice → Stod, žst 13:54 | 555: Honezovice 13:38, +0 min |
| 7 | 14:55 Stod, žst → Honezovice 15:13 | 555: Stod, žst 14:55, +0 min |

### 560 – Přeštice-Dobřany-Plzeň

Night trips only (22:59, 23:45).

| Trip | Real | Nearest typed departure on its road |
|---|---|---|

### 561 – Merklín-Dobřany-Plzeň

Bory – Merklín 7 out / 6 back, with the short trips and 566 10 / 9 at Dobřany. Hourly on two roads, each every 120 with 1 bus: Šlovice with 562 7 / 8 real, 8 / 8 typed; Chlumčany, osada 4 / 5 real, 4 / 8 typed; Přestavlky with 562 6 / 3 real, 8 / 8 typed. Short trips 13:45, 14:50, 15:45 out and 566 back 14:03, 15:03: one bus instead of two lines with empty ways back.

- **561** every 120, 1 bus: Plzeň, Bory 12:15 14:15 16:15 18:15 → Merklín (47 min); Merklín 13:05 15:05 17:05 19:05 → Plzeň, Bory (51 min)
- **561 léčebna** every 120, 1 bus: Plzeň, Bory 13:15 15:15 17:15 19:15 → Merklín (41 min); Merklín 12:07 14:07 16:07 18:07 → Plzeň, Bory (42 min)
- **561 + 566** every 480, 1 bus: Plzeň, Bory 13:45 14:50 15:45 → Dobřany, čerp. st. (12 min); Dobřany, čerp. st. 14:03 15:03 16:03 → Plzeň, Bory (19 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 16 | 12:15 Plzeň, Bory → Merklín 13:09 | 561: Plzeň, Bory 12:15, +0 min |
| 17 | 12:50 Dobřany, čerp. st. → Plzeň, Bory 13:08 | 562: Oplot 12:12, -16 min |
| 19 | 12:55 Merklín → Plzeň, Bory 13:49 | 561: Merklín 13:05, +10 min |
| 18 | 13:15 Plzeň, Bory → Merklín 14:00 | 561 léčebna: Plzeň, Bory 13:15, +0 min |
| 42 | 13:45 Plzeň, Bory → Dobřany, čerp. st. 13:57 | 561 + 566: Plzeň, Bory 13:45, +0 min |
| 21 | 14:00 Merklín → Plzeň, Bory 14:59 | 561 léčebna: Merklín 14:07, +7 min |
| 20 | 14:20 Plzeň, Bory → Merklín 15:01 | 561: Plzeň, Bory 14:15, -5 min |
| 38 | 14:50 Plzeň, Bory → Dobřany, čerp. st. 15:02 | 561 + 566: Plzeň, Bory 14:50, +0 min |
| 25 | 15:05 Merklín → Plzeň, Bory 15:49 | 561: Merklín 15:05, +0 min |
| 22 | 15:15 Plzeň, Bory → Merklín 16:00 | 561 léčebna: Plzeň, Bory 15:15, +0 min |
| 44 | 15:45 Plzeň, Bory → Dobřany, čerp. st. 15:57 | 561 + 566: Plzeň, Bory 15:45, +0 min |
| 27 | 16:07 Merklín → Plzeň, Bory 16:49 | 561 léčebna: Merklín 16:07, +0 min |
| 24 | 16:15 Plzeň, Bory → Merklín 16:56 | 561: Plzeň, Bory 16:15, +0 min |
| 29 | 17:08 Merklín → Plzeň, Bory 17:53 | 561: Merklín 17:05, -3 min |
| 26 | 17:15 Plzeň, Bory → Merklín 17:56 | 561 léčebna: Plzeň, Bory 17:15, +0 min |
| 39 | 18:08 Merklín → Plzeň TH 18:59 | 561 léčebna: Merklín 18:07, -1 min, change on the way to the end |
| 28 | 18:25 Plzeň, Bory → Merklín 19:12 | 561: Plzeň, Bory 18:15, -10 min |

Typed departures no real trip is nearest to: 561 Merklín 19:05, 561 + 566 Dobřany, čerp. st. 16:03, 561 léčebna Merklín 12:07, 561 léčebna Plzeň, Bory 19:15.

### 562 – Oplot-Chlumčany-Plzeň

4 / 4: every 120, one bus, in the hour in which 561 does not go by Šlovice. It shares minutes with 561 léčebna at Bory and Dnešice, as the real buses do (15:15, 16:15, 17:15). Way back: trip 13 to Chlumčany (Přestavlky), trip 7 on (Hradčany).

- **562** every 120, 1 bus: Plzeň, Bory 13:15 15:15 17:15 19:15 → Oplot (36 min); Oplot 12:12 14:12 16:12 18:12 → Plzeň, Bory (40 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 9 | 14:19 Chlumčany, Dobřanská → Plzeň, Bory 14:44 | 562: Oplot 14:12, +5 min |
| 8 | 14:30 Plzeň, Bory → Oplot 15:04 | 561: Plzeň, Bory 14:15, -15 min, change on the way to the end |
| 7 | 15:14 Oplot → Plzeň, Bory 15:52 | 561: Merklín 15:05, +2 min |
| 10 | 15:15 Plzeň, Bory → Oplot 15:51 | 562: Plzeň, Bory 15:15, +0 min |
| 13 | 16:12 Oplot → Plzeň, Bory 16:47 | 562: Oplot 16:12, +0 min |
| 12 | 16:15 Plzeň, Bory → Oplot 16:51 | 561: Plzeň, Bory 16:15, +0 min, change on the way to the end |
| 14 | 17:15 Plzeň, Bory → Oplot 17:51 | 562: Plzeň, Bory 17:15, +0 min |
| 19 | 18:14 Oplot → Plzeň, Bory 18:47 | 562: Oplot 18:12, -2 min |

Typed departures no real trip is nearest to: 562 Plzeň, Bory 13:15, 562 Plzeň, Bory 19:15.

### 563 – Vstiš-Dobřany

8 / 7: every 60.

- **563** every 60, 1 bus: Dobřany, žst 12:08 13:08 14:08 15:08 16:08 17:08 18:08 19:08 → Vstiš, Bayer důl (14 min); Vstiš, Bayer důl 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45 → Dobřany, žst (13 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 12 | 12:08 Dobřany, žst → Vstiš, Bayer důl 12:22 | 563: Dobřany, žst 12:08, +0 min |
| 13 | 12:45 Vstiš, Bayer důl → Dobřany, žst 12:58 | 563: Vstiš, Bayer důl 12:45, +0 min |
| 14 | 13:08 Dobřany, žst → Vstiš, Bayer důl 13:22 | 563: Dobřany, žst 13:08, +0 min |
| 15 | 13:45 Vstiš, Bayer důl → Dobřany, žst 13:58 | 563: Vstiš, Bayer důl 13:45, +0 min |
| 16 | 14:01 Dobřany, žst → Vstiš, Bayer důl 14:15 | 563: Dobřany, žst 14:08, +7 min |
| 17 | 14:45 Vstiš, Bayer důl → Dobřany, žst 14:58 | 563: Vstiš, Bayer důl 14:45, +0 min |
| 18 | 15:08 Dobřany, žst → Vstiš, Bayer důl 15:22 | 563: Dobřany, žst 15:08, +0 min |
| 19 | 15:45 Vstiš, Bayer důl → Dobřany, žst 15:58 | 563: Vstiš, Bayer důl 15:45, +0 min |
| 20 | 16:08 Dobřany, žst → Vstiš, Bayer důl 16:22 | 563: Dobřany, žst 16:08, +0 min |
| 21 | 16:45 Vstiš, Bayer důl → Dobřany, žst 16:58 | 563: Vstiš, Bayer důl 16:45, +0 min |
| 22 | 17:01 Dobřany, žst → Vstiš, Bayer důl 17:15 | 563: Dobřany, žst 17:08, +7 min |
| 23 | 17:45 Vstiš, Bayer důl → Dobřany, žst 17:58 | 563: Vstiš, Bayer důl 17:45, +0 min |
| 24 | 18:01 Dobřany, žst → Vstiš, Bayer důl 18:15 | 563: Dobřany, žst 18:08, +7 min |
| 25 | 18:45 Vstiš, Bayer důl → Dobřany, žst 18:58 | 563: Vstiš, Bayer důl 18:45, +0 min |
| 26 | 19:01 Dobřany, žst → Vstiš, Bayer důl 19:12 | 563: Dobřany, žst 19:08, +7 min |

Typed departures no real trip is nearest to: 563 Vstiš, Bayer důl 19:45.

### 564 – Stod-Dobřany-Chlumčany

5 / 6: every 60 with the bus of every 80.

- **564** every 60, 1 bus: Stod, žst 12:10 13:10 14:10 15:10 16:10 17:10 18:10 19:10 → Chlumčany, Dobřanská (21 min); Chlumčany, Dobřanská 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 → Stod, žst (20 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 8 | 12:00 Dobřany, žst → Stod, žst 12:17 | 564: Chlumčany, Dobřanská 11:40, -16 min |
| 9 | 12:30 Stod, žst → Dobřany, žst 12:48 | 564: Stod, žst 12:10, -20 min, change on the way to the end |
| 10 | 13:32 Dobřany, žst → Stod, žst 13:49 | 564: Chlumčany, Dobřanská 13:40, +12 min |
| 11 | 14:13 Stod, žst → Chlumčany, Dobřanská 14:34 | 564: Stod, žst 14:10, -3 min |
| 17 | 14:13 Dobřany, čerp. st. → Chlumčany, Dobřanská 14:19 | 564: Stod, žst 14:10, +12 min |
| 12 | 14:40 Chlumčany, Dobřanská → Stod, žst 15:00 | 564: Chlumčany, Dobřanská 14:40, +0 min |
| 13 | 15:10 Stod, žst → Chlumčany, Dobřanská 15:31 | 564: Stod, žst 15:10, +0 min |
| 14 | 15:40 Chlumčany, Dobřanská → Stod, žst 16:00 | 564: Chlumčany, Dobřanská 15:40, +0 min |
| 15 | 16:10 Stod, žst → Dobřany, čerp. st. 16:26 | 564: Stod, žst 16:10, +0 min |
| 16 | 16:30 Dobřany, čerp. st. → Stod, žst 16:45 | 564: Chlumčany, Dobřanská 16:40, +16 min |
| 19 | 17:10 Stod, žst → Dobřany, čerp. st. 17:26 | 564: Stod, žst 17:10, +0 min |
| 18 | 17:30 Dobřany, čerp. st. → Stod, žst 17:45 | 564: Chlumčany, Dobřanská 17:40, +16 min |

Typed departures no real trip is nearest to: 564 Chlumčany, Dobřanská 12:40, 564 Chlumčany, Dobřanská 18:40, 564 Chlumčany, Dobřanská 19:40, 564 Stod, žst 13:10, 564 Stod, žst 18:10, 564 Stod, žst 19:10.

### 565 – Přeštice-Dobřany

3 / 2: all five at their real minutes; with one departure more out and two more back one bus runs them (13:30, 13:50, 14:35, 15:10, 15:50, 16:10, 16:30, 16:50), without them 2 buses. Every 90 would also take one bus, but with 11 departures for 5, three of them within 5 minutes of a real one.

- **565** every 480, 1 bus: Přeštice, nám. 13:30 14:35 15:50 16:30 → Dobřany, čerp. st. (15 min); Dobřany, čerp. st. 13:50 15:10 16:10 16:50 → Přeštice, nám. (15 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 1 | 13:30 Přeštice, nám. → Dobřany, čerp. st. 13:45 | 565: Přeštice, nám. 13:30, +0 min |
| 5 | 14:35 Přeštice, nám. → Dobřany, čerp. st. 14:50 | 565: Přeštice, nám. 14:35, +0 min |
| 6 | 15:10 Dobřany, čerp. st. → Přeštice, nám. 15:25 | 565: Dobřany, čerp. st. 15:10, +0 min |
| 4 | 16:10 Dobřany, čerp. st. → Přeštice, nám. 16:25 | 565: Dobřany, čerp. st. 16:10, +0 min |
| 3 | 16:30 Přeštice, nám. → Dobřany, čerp. st. 16:45 | 565: Přeštice, nám. 16:30, +0 min |

Typed departures no real trip is nearest to: 565 Dobřany, čerp. st. 13:50, 565 Dobřany, čerp. st. 16:50, 565 Přeštice, nám. 15:50.

### 566 – Dobřany-Plzeň,Lhota-Plzeň

See 561. The trips to Lhota are out from 4 January.

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 7 | 14:03 Dobřany, čerp. st. → Plzeň, Bory 14:22 | 561 + 566: Dobřany, čerp. st. 14:03, +0 min |
| 9 | 15:03 Dobřany, čerp. st. → Plzeň, Bory 15:22 | 561 + 566: Dobřany, čerp. st. 15:03, +0 min |

### 571 – Přeštice-Dnešice,Černotín-Dobřany

6 / 6: one bus on four rows every 120, an hourly line on two roads: the road of trip 11 by Na Jordáně and Zastávka (the only bus there) in even hours, that of the other trips by the station in odd hours. From Přeštice all six real departures within a minute at náměstí, from Černotín 0, 0, 7, 13, 13. The leg Černotín – Chlumčany, Dobřanská (15:30 / 15:42) is left out: Dnešice – Chlumčany has 561 and 562 (12 typed, 10 real).

- **571** every 120, 1 bus: Přeštice, žst 12:07 14:07 16:07 18:07 → Dnešice, Černotín (34 min); Dnešice, Černotín 12:42 14:42 16:42 18:42 → Přeštice, nám. (23 min); Přeštice, nám. 13:10 15:10 17:10 19:10 → Dnešice, Černotín (23 min); Dnešice, Černotín 13:35 15:35 17:35 19:35 → Přeštice, nám. (23 min); empty → Přeštice, žst (3 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 7 | 12:10 Přeštice, nám. → Dnešice, Černotín 12:33 | 571: Přeštice, žst 12:07, -1 min |
| 14 | 12:35 Dnešice, Černotín → Přeštice, nám. 12:58 | 571: Dnešice, Černotín 12:42, +7 min |
| 9 | 13:10 Přeštice, nám. → Dnešice, Černotín 13:33 | 571: Přeštice, nám. 13:10, +0 min |
| 12 | 13:35 Dnešice, Černotín → Přeštice, nám. 13:58 | 571: Dnešice, Černotín 13:35, +0 min |
| 11 | 14:07 Přeštice, žst → Dnešice, Černotín 14:41 | 571: Přeštice, žst 14:07, +0 min |
| 16 | 14:42 Dnešice, Černotín → Přeštice, nám. 15:05 | 571: Dnešice, Černotín 14:42, +0 min |
| 15 | 15:10 Přeštice, nám. → Chlumčany, Dobřanská 15:41 | 571: Přeštice, nám. 15:10, +0 min, change on the way to the end |
| 18 | 15:42 Chlumčany, Dobřanská → Přeštice, nám. 16:07 | 571: Dnešice, Černotín 15:35, -6 min |
| 19 | 16:10 Přeštice, nám. → Dnešice, Černotín 16:34 | 571: Přeštice, žst 16:07, -1 min |
| 20 | 16:55 Dnešice, Černotín → Přeštice, nám. 17:15 | 571: Dnešice, Černotín 16:42, -13 min |
| 21 | 18:10 Přeštice, nám. → Dnešice, Černotín 18:33 | 571: Přeštice, žst 18:07, -1 min |
| 22 | 18:55 Dnešice, Černotín → Přeštice, nám. 19:18 | 571: Dnešice, Černotín 18:42, -13 min |

Typed departures no real trip is nearest to: 571 Dnešice, Černotín 17:35, 571 Dnešice, Černotín 19:35, 571 Přeštice, nám. 17:10, 571 Přeštice, nám. 19:10.

### 572 – Přeštice-Merklín-Ptenín,Újezdec

5 / 5: every 90, one bus. At :45 it runs 37 and 53 minutes from 573 at Skočice out, 36 and 54 back; at :15, the best minutes for 572 alone, the two would follow each other within 7 minutes all afternoon. The real 573 leaves 3, 37 and 23 minutes from the nearest 572, so the real two do not run together. All five each way at their minutes need 2 buses.

- **572** every 90, 1 bus: Přeštice, žst 12:45 14:15 15:45 17:15 18:45 → Ptenín, Újezdec (31 min); Ptenín, Újezdec 13:20 14:50 16:20 17:50 19:20 → Přeštice, žst (32 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 7 | 12:18 Přeštice, žst → Ptenín, Újezdec 12:59 | 572: Přeštice, žst 12:45, +27 min |
| 12 | 13:14 Ptenín, Újezdec → Přeštice, žst 13:46 | 572: Ptenín, Újezdec 13:20, +6 min |
| 9 | 14:15 Přeštice, žst → Ptenín, Újezdec 14:43 | 572: Přeštice, žst 14:15, +0 min |
| 13 | 15:15 Přeštice, žst → Ptenín, Újezdec 15:46 | 572: Přeštice, žst 15:45, +30 min |
| 14 | 15:15 Ptenín, Újezdec → Přeštice, žst 15:40 | 572: Ptenín, Újezdec 14:50, -25 min |
| 16 | 15:47 Ptenín, Újezdec → Přeštice, žst 16:11 | 435: Měčín, Petrovice 15:44, +0 min |
| 17 | 16:15 Přeštice, žst → Ptenín, Újezdec 16:46 | 572: Přeštice, žst 15:45, -30 min |
| 20 | 17:20 Ptenín, Újezdec → Přeštice, žst 17:43 | 572: Ptenín, Újezdec 17:50, +30 min |
| 19 | 18:15 Přeštice, žst → Ptenín, Újezdec 18:40 | 572: Přeštice, žst 18:45, +30 min |
| 22 | 19:00 Ptenín, Újezdec → Přeštice, žst 19:24 | 572: Ptenín, Újezdec 19:20, +20 min |

Typed departures no real trip is nearest to: 572 Ptenín, Újezdec 16:20, 572 Přeštice, žst 17:15.

### 573 – Přeštice-Biřkov

4 / 4: every 90, one bus, five of eight within 3 minutes at Bolkov.

- **573** every 90, 1 bus: Přeštice, žst 12:08 13:38 15:08 16:38 18:08 19:38 → Biřkov, vodní nádrž (23 min); Biřkov, vodní nádrž 12:35 14:05 15:35 17:05 18:35 → Přeštice, žst (23 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 5 | 12:15 Přeštice, žst → Biřkov, vodní nádrž 12:38 | 573: Přeštice, žst 12:08, -7 min |
| 8 | 13:00 Biřkov, vodní nádrž → Přeštice, žst 13:23 | 573: Biřkov, vodní nádrž 12:35, -25 min |
| 11 | 13:38 Přeštice, žst → Bolkov 14:04 | 573: Přeštice, žst 13:38, +0 min |
| 12 | 14:05 Bolkov → Přeštice, nám. 14:22 | 573: Biřkov, vodní nádrž 14:05, +3 min |
| 13 | 15:40 Přeštice, nám. → Biřkov, vodní nádrž 16:02 | 573: Přeštice, žst 15:08, -30 min |
| 14 | 16:02 Biřkov, vodní nádrž → Přeštice, žst 16:25 | 573: Biřkov, vodní nádrž 15:35, -27 min |
| 15 | 16:38 Přeštice, žst → Bolkov 16:59 | 573: Přeštice, žst 16:38, +0 min |
| 16 | 17:05 Bolkov → Přeštice, žst 17:25 | 573: Biřkov, vodní nádrž 17:05, +3 min |

Typed departures no real trip is nearest to: 573 Biřkov, vodní nádrž 18:35, 573 Přeštice, žst 18:08, 573 Přeštice, žst 19:38.

### 575 – Přeštice-Lužany,Dlouhá Louka-Nezdice

2 / 2 exact, four rows for two ends.

- **575** every 480, 1 bus: Přeštice, žst 13:35 → Nezdice (21 min); Nezdice 13:57 → Přeštice, žst (10 min); Přeštice, žst 15:40 → Lužany, Dlouhá Louka (11 min); Lužany, Dlouhá Louka 15:52 → Přeštice, žst (11 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 3 | 13:35 Přeštice, žst → Nezdice 13:56 | 575: Přeštice, žst 13:35, +0 min |
| 4 | 13:57 Nezdice → Přeštice, žst 14:07 | 575: Nezdice 13:57, +0 min |
| 5 | 15:40 Přeštice, žst → Lužany, Dlouhá Louka 15:51 | 575: Přeštice, žst 15:40, +0 min |
| 6 | 15:52 Lužany, Dlouhá Louka → Přeštice, žst 16:03 | 575: Lužany, Dlouhá Louka 15:52, +0 min |

### 841 – Holýšov-Černovice

7 out, 6 back: every hour with the one real bus on four rows every 120 (34 + 25 + 23 + 20 minutes, turns 2, 2, 3 and 11). Čečovice 5 / 3 real, 8 / 4 typed; Bukovec 4 / 3 real, 4 / 4 typed.

- **841** every 120, 1 bus: Holýšov, žst 12:02 14:02 16:02 18:02 → Černovice (34 min); Černovice 12:38 14:38 16:38 18:38 → Holýšov, žst (25 min); Holýšov, žst 13:05 15:05 17:05 19:05 → Černovice (23 min); Černovice 13:31 15:31 17:31 19:31 → Holýšov, žst (20 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 13 | 12:02 Holýšov, žst → Černovice 12:36 | 841: Holýšov, žst 12:02, +0 min |
| 18 | 12:38 Černovice → Holýšov, žst 12:58 | 841: Černovice 12:38, +0 min |
| 17 | 13:02 Holýšov, žst → Černovice 13:40 | 841: Holýšov, žst 13:05, +3 min |
| 20 | 13:41 Černovice → Holýšov, žst 14:01 | 841: Černovice 13:31, -10 min |
| 21 | 14:02 Holýšov, žst → Černovice 14:35 | 841: Holýšov, žst 14:02, +0 min |
| 22 | 14:36 Černovice → Holýšov, žst 15:01 | 841: Černovice 14:38, +2 min |
| 25 | 15:05 Holýšov, žst → Černovice 15:31 | 841: Holýšov, žst 15:05, +0 min |
| 24 | 15:32 Černovice → Holýšov, žst 16:01 | 841: Černovice 15:31, -1 min |
| 35 | 16:02 Holýšov, žst → Bukovec 16:29 | 841: Holýšov, žst 16:02, +0 min |
| 30 | 16:33 Bukovec → Holýšov, u Obuvi 16:50 | 841: Černovice 16:38, +9 min |
| 31 | 17:05 Holýšov, žst → Černovice 17:28 | 841: Holýšov, žst 17:05, +0 min |
| 28 | 17:29 Černovice → Holýšov, u Obuvi 17:45 | 841: Černovice 17:31, +2 min |
| 33 | 18:10 Holýšov, žst → Černovice 18:40 | 841: Holýšov, žst 18:02, -8 min |

Typed departures no real trip is nearest to: 841 Holýšov, žst 19:05, 841 Černovice 18:38, 841 Černovice 19:31.

### 843 – Holýšov-Holýšov,Kasárenská-Holýšov

Two rounds, exact at the school (13:25) and at the station (15:25).

- **843** every 480, 1 bus: Holýšov, žst 13:22 15:25 → Holýšov, žst (17 min)

| Trip | Real | Nearest typed departure on its road |
|---|---|---|
| 3 | 13:25 Holýšov, škola → Holýšov, žst 13:39 | 843: Holýšov, žst 13:22, +0 min |
| 5 | 15:25 Holýšov, žst → Holýšov, žst 15:40 | 843: Holýšov, žst 15:25, +0 min |

## Run-ons

`through-links.tsv`: nine links with the second trip 12:00-20:00. Typed: 421 + 433 (two), 446 + 451 (two), 434 in two pieces. Dropped: 434 → 424, 435 → 424, 443 → 441, 564 → 562; each is named on the cards of both lines (424 is on klatovsko).
Without a mark, one bus on two lines: 561 out and 566 back (the 14:50 arrives 15:02, 566 leaves 15:03); 440 back as the real 5:05.

## On order only (coordinator, 22 Dec)

449 trip 13 (13:37 from Chloumek) is the way back of the typed 13:30; 452 trips 1 and 6 and 454 trips 4 and 5 run in the morning and are not typed. Čížkov, Liškov on 460 trip 19 is a stop on order.

## Checks

- `authoring/check_design.py`: every typed value is (real − 61) mod every, rows meet, no stop pair without a real trip, bus counts as on the cards. Turns of one minute only where the timetable has them: 439, 421 + 433, 435, 436 Letiny, 455, 456, 458, 554, 555, 571 at Černotín (14:41), 575 and 561 + 566 at Dobřany. 421 + 433: the 13:00, which runs on to Řenče, takes 44 minutes to Netunice; the 15:05 takes 48 and ends there.
- `registers/PLK/settle_check.py --min 2` over the five regional pages: what is left counts the trips of 523 that Příbramsko types (Borovno, Nezvěstice, Spálené Poříčí with Vlkov, Hvížďalka, Hořehledy and Číčov, Šťáhlavy, Žákava), Borovno and Nové Mitrovice from Spálené Poříčí (244 on plzensko-sever, and 523), Nebílovy, Netunice and Štěnovický Borek to Přeštice (card 421, change at Předenice), and Žinkovy, Čepinec, Partoltice and Radochovy to Plánice (card 432, change at Neurazy).
- `registers/PLK/far_check.py`: 421 trips 18, 23, 38 (Nebílovy – Přeštice) and 36; 431 trips 22 and 26; 432 trips 12 and 16; 434 trips 19 and 25 (Vitouň), 24 and 27; 436 trips 10 and 26; 441 trip 6 (a turn-off, before noon); 443 trips 17 (Vlkov) and 71; 444 trips 16 and 20; 445 trip 14; 448 trip 8 (Klikařov and Vojovice, on 432); 460 trip 16; 552 trip 18; 554 trip 5 (Týnec, reached through Losina); 561 trip 21 (Horušany); 562 trips 7, 8 and 12 (Hradčany, 45 to 60 minutes); 841 trip 24. Each has its sentence on the page.
- `registers/PLK/places_check.py`: no place of this page without a typed line; Věšín, Míšov and Rožmitál are on 523 of Příbramsko.
- `fast_check`: no group of three or more; 436 (16:52, 18:03), 455 (15:35) and 460 (17:08) only leave out villages. No fast bus on this page: 462 stops as 432 does.
- Lines that share a road: 572 stands between the buses of 573 and 432 Blovice 20 minutes from 444, because the real ones do not run together either (573 leaves 3, 37 and 23 minutes from the nearest 572, 432 Blovice 3, 20 and 57 from 444). 523 Šťáhlavice leaves close to the 523 of Příbramsko, as the real two do.
- `audit/share_check.py` over the five pages: of this page only Nezvěstice, where 523 of Příbramsko is not counted.
- `village_check` over the five pages: Borovno and Nezvěstice, where the 523 of Příbramsko is not counted.
- `oneway_check`: roads of single trips; the stops at Přeštice, Na Jordáně (card 575), Varta Milínovská (card 443) and Černovice, DPS (card 841) are named.
- `simplify_check` compares with an older design and has none here. By hand: 25 lines every 480, two rows each but 446 + 451 (4 and two run-ons), 454 and 553 (4 and an empty run), 554 and 575 (4), 440 (2 and an empty run) and the one-row rounds 434 Vitouň, 442, 449, 843. 841 and 571 have 4 rows every 120, 571 with an empty run of 3 minutes to the station.
- `audit-step4`: the interval rows fail by design (bent minutes, a two-hour window).
- Buses: 61; the real afternoon needs 56 with every bus free to run every line, 95 with each line on its own.

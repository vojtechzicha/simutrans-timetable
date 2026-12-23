# Method check, Hradecko · Jičínsko, 22 Dec 2026

Timetable: export of 22 Dec 2026, Tue 12 Jan 2027. Real and typed departures are counted 12:00–20:00.

## Summary

- Simutrans lines 73 → 59, rows 184 → 151, every 480 42 → 19, buses 107 → 83 (draft without 585, 723, 735 and 853, which are on other pages: 99).
- Form: 4 or more real trips each way: the interval nearest to the real number that is not below it; every 60 only on the real minutes and at no extra bus. Three or fewer: the real minutes; every 160 where the real minutes need a second bus (104).
- Two rounds of one line on one bus where the timetable shows the same bus doing both and it saves a bus: 151, 155, 513, 530, 635007.
- Recomputation (83 buses): 536 + 535 runs to and from Ústí, 538 + 536 ends at Nová Paka; 536 Pecka also takes the real 13:35 from Ústí, reached by an empty run; Pecka (43), Nová Paka as 535 (5), Třebechovice (90) and Jeníkovice (108) on 110, Miletín (82) and Úhlejov (5) on 520, Kyje (12) and Železnice (74) on 513, Sadová (270, 395, 65) on 524 are timing points on the way, real − 60 (`scripts/05c_timing.py`).
- Fast buses (owner, 22 Dec; 83 buses): 101 fast every 60 instead of three rounds every 480; the three fast morning buses of 504 are named on its card.
- Second confirm round (83 buses): 511 + 512 on the minute of its real run-on, 509 twenty minutes later, 507 Pecka added, 156 Doubravka to Nový Bydžov.
- Confirm round and far_check.py (82 buses): 156 four rows and the 10:20 by Kouty, 503 one line every 60, 511 + 512 and 520 every 90 instead of 120, 530 calls at Vrchovina.
- Fix round after the review and the rulings of 22:05 (82 buses, 78 before): 101 fast three rounds, 107 on two lines, 108 back by two roads, 112 moved by 2 to 4 minutes, 151 Zábědov, 152, 154 by Osek, 156 with Doubravka, 503 Čejkovice, 514 and 551 exact, 530 Valdov, 536 Pecka, MHD Nová Paka exact.

## Lines

| Line | Real there / back | Typed | Buses draft → now | Simutrans lines |
|---|---|---|---|---|
| 101 | 10 / 12 | 18 / 18 | 5 → 6 | 101 every 60, 2 b; 101 fast every 60, 2 b; 101 Měník every 480, 1 b; 101 Přím every 480, 1 b |
| 102 | 6 / 6 | 6 / 6 | 3 → 2 | 102 every 80, 2 b |
| 103 | 5 / 6 | 6 / 6 | 3 → 2 | 103 every 80, 2 b |
| 104 | 3 / 3 | 3 / 3 | 1 → 1 | 104 every 160, 1 b |
| 105 | 6 / 7 | 6 / 6 | 5 → 3 | 105 every 120, 2 b; 105 Nerošov every 240, 1 b |
| 106 | 5 / 4 | 5 / 5 | 2 → 1 | 106 every 90, 1 b |
| 107 | 7 / 8 | 9 / 9 | 4 → 4 | 107 every 240, 1 b; 107 Vilantice every 240, 1 b; 107 + 315 every 90, 2 b |
| 108 | 4 / 6 | 5 / 6 | 2 → 1 | 108 every 180, 1 b |
| 109 | 6 / 5 | 8 / 8 | 2 → 2 | 109 every 60, 2 b |
| 110 | 6 / 7 | 4 / 12 | 2 → 2 | 110 every 120, 2 b |
| 112 | 6 / 6 | 6 / 6 | 4 → 2 | 112 every 80, 2 b |
| 150 | 5 / 5 | 5 / 5 | 3 → 2 | 150 every 90, 2 b |
| 151 | 6 / 6 | 9 / 9 | 2 → 2 | 151 every 120, 1 b; 151 Zábědov every 480, 1 b |
| 152 | 2 / 2 | 2 / 2 | 1 → 1 | 152 every 480, 1 b |
| 154 | 2 / 3 | 3 / 3 | 1 → 1 | 154 every 480, 1 b |
| 155 | 7 / 5 | 8 / 8 | 3 → 2 | 155 every 120, 2 b |
| 156 | 2 / 2 | 4 / 3 | 1 → 2 | 156 every 480, 1 b; 156 Doubravka every 480, 1 b |
| 173 | 1 / 1 | 1 / 1 | 1 → 1 | 173 every 480, 1 b |
| 311 | 7 / 7 | 8 / 8 | 3 → 3 | 311 every 60, 3 b |
| 315 | 5 / 5 | 5 / 5 | 1 → 0 | 107 + 315 every 90, 2 b |
| 370 | 3 / 4 | 4 / 4 | 3 → 3 | 370 every 120, 3 b |
| 503 | 8 / 7 | 8 / 8 | 2 → 2 | 503 every 60, 2 b |
| 504 | 8 / 6 | 8 / 8 | 5 → 3 | 504 every 120, 3 b |
| 507 | 8 / 7 | 9 / 9 | 2 → 3 | 507 every 120, 1 b; 507 Dřevěnice every 120, 1 b; 507 Pecka every 480, 1 b |
| 508 | 7 / 7 | 7 / 7 | 3 → 2 | 508 every 80, 1 b; 508 Řeheč every 480, 1 b |
| 509 | 9 / 3 | 12 / 4 | 2 → 2 | 509 every 120, 1 b; 509 Podhradí every 120, 1 b |
| 510 | 5 / 4 | 6 / 5 | 1 → 1 | 510 every 90, 1 b |
| 511 | 3 / 4 | 5 / 5 | 1 → 1 | 511 + 512 every 90, 1 b |
| 512 | 2 / 4 | 10 / 10 | 2 → 1 | 511 + 512 every 90, 1 b; 512 every 120, 1 b |
| 513 | 6 / 5 | 8 / 8 | 1 → 1 | 513 every 120, 1 b |
| 514 | 2 / 1 | 2 / 1 | 1 → 1 | 514 every 480, 1 b |
| 515 | 4 / 5 | 5 / 6 | 3 → 2 | 515 every 90, 2 b |
| 520 | 6 / 5 | 10 / 10 | 1 → 1 | 520 every 90, 1 b |
| 521 | 3 / 2 | 4 / 4 | 1 → 1 | 521 every 120, 1 b |
| 523 | 2 / 1 | 2 / 2 | 1 → 1 | 523 every 480, 1 b |
| 524 | 2 / 3 | 3 / 3 | 1 → 1 | 524 every 480, 1 b |
| 525 | 0 / 0 | 0 / 0 | 1 → 0 | none (morning only) |
| 530 | 8 / 7 | 12 / 12 | 5 → 5 | 530 every 120, 4 b; 530 Valdov every 480, 1 b |
| 535 | 3 / 1 | 4 / 0 | 1 → 0 | 536 + 535 every 120, 2 b |
| 536 | 7 / 10 | 8 / 16 | 4 → 3 | 536 + 535 every 120, 2 b; 536 Pecka every 240, 1 b; 538 + 536 every 120, 1 b |
| 537 | 3 / 0 | 3 / 0 | 1 → 1 | 537 every 480, 1 b |
| 538 | 3 / 0 | 4 / 0 | 1 → 1 | 538 + 536 every 120, 1 b |
| 539 | 2 / 3 | 3 / 3 | 1 → 1 | 539 every 160, 1 b |
| 551 | 2 / 2 | 2 / 2 | 1 → 1 | 551 every 480, 1 b |
| 571 | 1 / 0 | 1 / 0 | 1 → 1 | 571 every 480, 1 b |
| 610001 | 0 / 1 | 1 / 1 | 2 → 2 | 610001 every 480, 2 b |
| 635001 | 0 / 0 | 4 / 0 | 1 → 1 | MHD Nová Paka every 480, 1 b |
| 635007 | 3 / 2 | 4 / 4 | 1 → 1 | MHD Jičín every 120, 1 b |

The two directions follow the order of the longest trip of the line; short trips, loops and run-ons count where they start.

## Line by line

### 101

Hourly :05 both ways, exact. HK → NB 11 real trips, back 9. The fast line runs every 60 (2 buses: 36 + 14 + 48 + 22): the three real fast buses (13:45, 14:45, 15:45) exact, back at :35, half an hour from the hourly line, 15 and 10 minutes from the real 14:50 and 15:25; any minute from :23 to :55 needs the same 2 buses. Real fast buses back only at 5:30 and 6:25. Libeň, Zdechovice and Horní / Nový Přím have no other bus: a two-row line each. 7:05 from Nechanice typed at 15:27 instead of its repeat 15:05, which would need a second bus.

- **101**, every 60, 2 bus(es): Hradec Králové → Nový Bydžov 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 (typed 4), 48 min; Nový Bydžov → Hradec Králové 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 (typed 4), 48 min.
- **101 fast**, every 60, 2 bus(es): Hradec Králové → Nový Bydžov 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45 (typed 44), 36 min; Nový Bydžov → Hradec Králové 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 (typed 34), 48 min.
- **101 Měník**, every 480, 1 bus(es): Nový Bydžov → Měník, Libeň 13:55 (typed 294), 13 min; Měník, Libeň → Nový Bydžov 14:51 (typed 350), 27 min.
- **101 Přím**, every 480, 1 bus(es): Hradec Králové → Nechanice 14:55 (typed 354), 30 min; Nechanice → Hradec Králové 15:27 (typed 386), 30 min.
- Real trips: 22; within 10 minutes of a slot 21: 12:05 Hradec Králové → Nový Bydžov; 12:05 Nový Bydžov → Hradec Králové; 13:05 Hradec Králové → Nový Bydžov; 13:05 Nový Bydžov → Hradec Králové; 13:45 Hradec Králové → Nový Bydžov; 13:55 Nový Bydžov → Měník, Libeň; 14:05 Hradec Králové → Nový Bydžov; 14:05 Nový Bydžov → Hradec Králové; 14:45 Hradec Králové → Nový Bydžov; 14:55 Hradec Králové → Nechanice; 15:05 Hradec Králové → Nový Bydžov; 15:25 Nový Bydžov → Hradec Králové (10 min); 15:45 Hradec Králové → Nový Bydžov; 16:05 Hradec Králové → Nový Bydžov; 16:05 Nový Bydžov → Hradec Králové; 17:05 Hradec Králové → Nový Bydžov; 17:05 Nový Bydžov → Hradec Králové; 18:05 Hradec Králové → Nový Bydžov; 18:05 Nový Bydžov → Hradec Králové; 19:05 Hradec Králové → Nový Bydžov; 19:05 Nový Bydžov → Hradec Králové. Further away: 14:50 Nový Bydžov → Hradec Králové (15 min).

### 102

6 / 6 real: every 80 is the nearest interval with six departures; every 90 gives five, every 60 eight and a third bus. HK 13:00 – 14:20 – 15:40 lies half way between the slots of 104 (15:00). Out by Radostov, hospoda and Zvíkov (road of the 16:45), back by Kosice (three of five trips).

- **102**, every 80, 2 bus(es): Hradec Králové → Nový Bydžov 13:00 14:20 15:40 17:00 18:20 19:40 (typed 79), 57 min; Nový Bydžov → Hradec Králové 12:45 14:05 15:25 16:45 18:05 19:25 (typed 64), 63 min.
- Real trips: 12; within 10 minutes of a slot 5: 12:50 Hradec Králové → Nový Bydžov (10 min); 14:10 Nový Bydžov → Hradec Králové (5 min); 15:15 Nový Bydžov → Hradec Králové (10 min); 15:45 Hradec Králové → Nový Bydžov (5 min); 18:15 Nový Bydžov → Hradec Králové (10 min). Further away: 12:15 Nový Bydžov → Hradec Králové (30 min); 13:15 Nový Bydžov → Hradec Králové (30 min); 13:45 Hradec Králové → Nový Bydžov (35 min); 14:45 Hradec Králové → Nový Bydžov (25 min); 16:15 Nový Bydžov → Hradec Králové (30 min); 16:45 Hradec Králové → Nový Bydžov (15 min); 18:45 Hradec Králové → Nový Bydžov (25 min).

### 103

6 / 5 real: every 80, 2 buses. Out by Libčany, pošta (four of six real trips), back by the road of the 14:40 (Stará Voda, Chudeřice, Mramorit), which holds every stop of the others.

- **103**, every 80, 2 bus(es): Hradec Králové → Chlumec nad Cidlinou rail. st. 12:00 13:20 14:40 16:00 17:20 18:40 (typed 19), 67 min; Chlumec nad Cidlinou rail. st. → Hradec Králové 12:00 13:20 14:40 16:00 17:20 18:40 (typed 19), 74 min.
- Real trips: 11; within 10 minutes of a slot 4: 13:20 Hradec Králové → Chlumec nad Cidlinou rail. st.; 14:40 Chlumec nad Cidlinou rail. st. → Hradec Králové; 17:20 Hradec Králové → Chlumec nad Cidlinou rail. st.; 18:40 Chlumec nad Cidlinou rail. st. → Hradec Králové. Further away: 12:55 Chlumec nad Cidlinou rail. st. → Hradec Králové (25 min); 14:20 Hradec Králové → Chlumec nad Cidlinou rail. st. (20 min); 15:20 Hradec Králové → Chlumec nad Cidlinou rail. st. (40 min); 15:40 Chlumec nad Cidlinou rail. st. → Hradec Králové (20 min); 16:20 Hradec Králové → Kosice (20 min); 16:40 Chlumec nad Cidlinou rail. st. → Hradec Králové (40 min); 19:20 Hradec Králové → Chlumec nad Cidlinou (40 min).

### 104

3 / 3 real. Exact needs 2 buses, every 160 gives the same three departures with 1. HK 15:00 exact.

- **104**, every 160, 1 bus(es): Hradec Králové → Nechanice 12:20 15:00 17:40 (typed 39), 51 min; Nechanice → Hradec Králové 13:13 15:53 18:33 (typed 92), 45 min.
- Real trips: 6; within 10 minutes of a slot 3: 12:25 Hradec Králové → Nechanice (5 min); 13:05 Nechanice → Hradec Králové (8 min); 15:00 Hradec Králové → Nechanice. Further away: 15:27 Nechanice → Hradec Králové (26 min); 16:35 Nechanice → Hradec Králové (42 min); 18:20 Hradec Králové → Nechanice (40 min).

### 105

6 / 4 real on three roads. Every 120 by Tůně (4 real) and every 240 by Nerošov (2 real): each road has its real number of buses from HK. Back round by Řehoty (its afternoon buses) and by Skřivany. The draft had four every-480 lines.

- **105**, every 120, 2 bus(es): Hradec Králové → Nový Bydžov 13:25 15:25 17:25 19:25 (typed 24), 64 min; Nový Bydžov → Hradec Králové 13:45 15:45 17:45 19:45 (typed 44), 70 min.
- **105 Nerošov**, every 240, 1 bus(es): Hradec Králové → Nový Bydžov 14:25 18:25 (typed 84), 73 min; Nový Bydžov → Hradec Králové 13:15 17:15 (typed 14), 65 min.
- Real trips: 13; within 10 minutes of a slot 7: 13:20 Nový Bydžov → Hradec Králové (5 min); 14:25 Hradec Králové → Nový Bydžov; 15:25 Hradec Králové → Nový Bydžov; 15:45 Nový Bydžov → Hradec Králové; 17:25 Hradec Králové → Nový Bydžov; 17:25 Nový Bydžov → Hradec Králové (10 min); 19:25 Hradec Králové → Nový Bydžov. Further away: 12:37 Hradec Králové → Nový Bydžov (48 min); 13:32 Nový Bydžov → Králíky, Řehoty (13 min); 14:30 Nový Bydžov → Králíky, náves (45 min); 14:39 Králíky, náves → Nový Bydžov (18 min); 15:05 Nový Bydžov → Hradec Králové (40 min); 16:25 Hradec Králové → Myštěves (60 min).

### 106

5 / 4 real: every 90 with 1 bus (44 + 2 + 41 + 3). The newest file (to 19 March) is the regular timetable plus one morning trip; it is read.

- **106**, every 90, 1 bus(es): Hradec Králové → Nechanice 13:17 14:47 16:17 17:47 19:17 (typed 16), 44 min; Nechanice → Hradec Králové 12:33 14:03 15:33 17:03 18:33 (typed 62), 41 min.
- Real trips: 9; within 10 minutes of a slot 3: 13:17 Hradec Králové → Nechanice; 14:02 Nechanice → Hradec Králové; 19:20 Hradec Králové → Nechanice. Further away: 13:15 Nechanice → Hradec Králové (42 min); 14:17 Hradec Králové → Nechanice (30 min); 15:02 Nechanice → Hradec Králové (31 min); 15:20 Hradec Králové → Nechanice (33 min); 16:02 Nechanice → Hradec Králové (29 min); 17:20 Hradec Králové → Nechanice (27 min).

### 107

To Dvůr Králové 4 / 4 on two lines every 240, 1 bus each, because the real buses come back by two roads: Lanžov, Miřejov (12:40, 14:45) and Vilantice (16:40, 18:40); as one line of four rows it needs 3 buses. 107 + 315: five run-ons 12:00–20:00 (through.tsv), typed as one line every 90: Hořiněves – Habřina has 5 real buses each way and 5 typed.

- **107**, every 240, 1 bus(es): Hradec Králové → Dvůr Králové nad Labem bus st. 13:05 17:05 (typed 4), 62 min; Dvůr Králové nad Labem bus st. → Hradec Králové 14:40 18:40 (typed 99), 75 min.
- **107 Vilantice**, every 240, 1 bus(es): Hradec Králové → Dvůr Králové nad Labem bus st. 15:05 19:05 (typed 124), 62 min; Dvůr Králové nad Labem bus st. → Hradec Králové 12:40 16:40 (typed 219), 75 min.
- **107 + 315**, every 90, 2 bus(es): Hradec Králové → Hořiněves, hospoda U Šáfrů 12:30 14:00 15:30 17:00 18:30 (typed 59), 29 min; Hořiněves, hospoda U Šáfrů → Jaroměř, pod náměstím runs on, 54 min; Jaroměř, pod náměstím → Hořiněves, hospoda U Šáfrů 12:33 14:03 15:33 17:03 18:33 (typed 62), 55 min; Hořiněves, hospoda U Šáfrů → Hradec Králové runs on, 25 min.
- Real trips: 15; within 10 minutes of a slot 10: 12:40 Dvůr Králové nad Labem bus st. → Hradec Králové; 13:00 Hradec Králové → Dvůr Králové nad Labem bus st. (5 min); 14:00 Hradec Králové → Hořiněves, hospoda U Šáfrů; 14:45 Dvůr Králové nad Labem bus st. → Hradec Králové (5 min); 15:05 Hradec Králové → Dvůr Králové nad Labem bus st.; 15:15 Hradec Králové → Sendražice, hostinec (10 min); 16:30 Hořiněves, hospoda U Šáfrů → Hradec Králové; 16:40 Dvůr Králové nad Labem bus st. → Hradec Králové; 18:40 Dvůr Králové nad Labem bus st. → Velký Vřešťov; 19:15 Hradec Králové → Velký Vřešťov (10 min). Further away: 12:18 Velký Vřešťov → Hradec Králové (32 min); 14:35 Hořiněves, hospoda U Šáfrů → Hradec Králové (23 min); 16:05 Hradec Králové → Hořiněves, hospoda U Šáfrů (35 min); 17:30 Hradec Králové → Hořiněves, hospoda U Šáfrů (25 min); 18:05 Velký Vřešťov → Dvůr Králové nad Labem bus st. (22 min).

### 108

6 / 4 real. One bus on two rounds of 90 minutes, every 180: back by Všestary, railway station and Bříza (road of the 15:40, 45 min) and by Světí, střed (road of the 13:22, 46 min), so both roads keep their buses into HK. The two extra trips out (17:25 → 107, 19:10 to Boháňka) do not come back: timed at the inbound rate.

- **108**, every 180, 1 bus(es): Hradec Králové → Cerekvice nad Bystřicí, náves 12:27 15:27 18:27 (typed 146), 38 min; Cerekvice nad Bystřicí, náves → Hradec Králové 13:07 16:07 19:07 (typed 6), 45 min; Hradec Králové → Cerekvice nad Bystřicí, náves 13:57 16:57 19:57 (typed 56), 38 min; Cerekvice nad Bystřicí, náves → Hradec Králové 14:37 17:37 (typed 96), 46 min.
- Real trips: 10; within 10 minutes of a slot 1: 13:55 Hradec Králové → Hořiněves, odbočka železniční zastávka. Further away: 12:40 Hradec Králové → Cerekvice nad Bystřicí, náves (13 min); 13:22 Cerekvice nad Bystřicí, náves → Hradec Králové (15 min); 14:33 Hořiněves, odbočka železniční zastávka → Hradec Králové (12 min); 14:50 Hradec Králové → Cerekvice nad Bystřicí, náves (37 min); 15:40 Cerekvice nad Bystřicí, náves → Hradec Králové (27 min); 16:15 Hradec Králové → Cerekvice nad Bystřicí, náves (42 min); 16:58 Cerekvice nad Bystřicí, náves → Hradec Králové (39 min); 17:25 Hradec Králové → Velký Vřešťov (28 min); 19:10 Hradec Králové → Boháňka, obecní úřad (43 min).

### 109

6 / 5 real, hourly at :35 / :38 from 14:35: every 60 on the real minutes, 2 buses, as every 80 or 90 would need. Back by Krásnice (road of the 4:33), which otherwise had no bus to HK.

- **109**, every 60, 2 bus(es): Hradec Králové → Lázně Bohdaneč bus st. 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 (typed 34), 53 min; Lázně Bohdaneč bus st. → Hradec Králové 12:38 13:38 14:38 15:38 16:38 17:38 18:38 19:38 (typed 37), 48 min.
- Real trips: 11; within 10 minutes of a slot 10: 12:30 Hradec Králové → Lázně Bohdaneč bus st. (5 min); 12:30 Lázně Bohdaneč bus st. → Hradec Králové (8 min); 14:35 Hradec Králové → Lázně Bohdaneč bus st.; 14:38 Lázně Bohdaneč bus st. → Hradec Králové; 15:35 Hradec Králové → Lázně Bohdaneč bus st.; 15:38 Lázně Bohdaneč bus st. → Hradec Králové; 16:35 Hradec Králové → Lázně Bohdaneč bus st.; 16:38 Lázně Bohdaneč bus st. → Hradec Králové; 17:35 Hradec Králové → Lázně Bohdaneč bus st.; 19:35 Hradec Králové → Rohoznice, křižovatka. Further away: 18:55 Lázně Bohdaneč bus st. → Hradec Králové (17 min).

### 110

The real bus goes HK – Dobruška – Třebechovice – Jeníkovice – HK; that round every 120 with 2 buses. A plain HK – Dobruška line needs 2 as well and leaves Štěnkov (only on the trips from Jeníkovice) and Mokré (only on the trips that end at Třebechovice) without a bus back.

- **110**, every 120, 2 bus(es): Hradec Králové → Dobruška bus st. 12:05 14:05 16:05 18:05 (typed 64), 64 min; Dobruška bus st. → Třebechovice pod Orebem rail. st. 13:40 15:40 17:40 19:40 (typed 39), 41 min; Třebechovice pod Orebem rail. st. → Jeníkovice, kostel 12:30 14:30 16:30 18:30 (typed 90), 16 min; Jeníkovice, kostel → Hradec Králové 12:48 14:48 16:48 18:48 (typed 108), 40 min.
- Real trips: 13; within 10 minutes of a slot 4: 13:40 Dobruška bus st. → Třebechovice pod Orebem, Masarykovo náměstí; 14:04 Hradec Králové → Dobruška bus st.; 14:33 Třebechovice pod Orebem, Masarykovo náměstí → Jeníkovice, kostel; 14:40 Jeníkovice, kostel → Hradec Králové (8 min). Further away: 12:25 Hradec Králové → Dobruška bus st. (20 min); 12:47 Třebechovice pod Orebem rail. st. → Jeníkovice, kostel (17 min); 13:08 Jeníkovice, kostel → Hradec Králové (20 min); 14:53 Dobruška bus st. → Třebechovice pod Orebem rail. st. (47 min); 15:50 Třebechovice pod Orebem rail. st. → Dobruška bus st. (38 min); 16:38 Dobruška bus st. → Třebechovice pod Orebem rail. st. (58 min); 17:32 Třebechovice pod Orebem rail. st. → Jílovice (58 min); 19:23 Dobruška bus st. → Hradec Králové (17 min); 19:38 Hradec Králové → Dobruška bus st. (27 min).

### 112

6 / 6 real: every 80, 2 buses. HK 12:32 …, Jaroměř 18:06 exact, so that the 17:55 of 330 from Zvole (in at 18:04) meets it. Divec: 111 (Rychnovsko) at the turn-off and town line 5; no line of its own. 112 → 330 (15:48) and 330 → 112 (18:06): náchodsko types 330 Zvole, the trips here are slots of 112.

- **112**, every 80, 2 bus(es): Hradec Králové → Jaroměř, pod náměstím 12:32 13:52 15:12 16:32 17:52 19:12 (typed 51), 65 min; Jaroměř, pod náměstím → Hradec Králové 12:46 14:06 15:26 16:46 18:06 19:26 (typed 65), 64 min.
- Real trips: 12; within 10 minutes of a slot 4: 13:50 Hradec Králové → Jaroměř, Terminál HD; 14:08 Jaroměř, pod náměstím → Hradec Králové; 15:24 Jaroměř, Husova → Hradec Králové (4 min); 18:06 Jaroměř, pod náměstím → Hradec Králové. Further away: 12:42 Černilov, kino → Hradec Králové (38 min); 12:45 Hradec Králové → Jaroměř, pod náměstím (13 min); 13:10 Jaroměř, pod náměstím → Hradec Králové (24 min); 14:50 Hradec Králové → Jaroměř, Terminál HD (22 min); 15:50 Hradec Králové → Jaroměř, Terminál HD (38 min); 16:06 Jaroměř, pod náměstím → Hradec Králové (40 min); 16:45 Hradec Králové → Jaroměř, pod náměstím (13 min); 18:47 Hradec Králové → Jaroměř, pod náměstím (25 min).

### 150

5 / 5 real: every 90 gives five, 2 buses instead of 3.

- **150**, every 90, 2 bus(es): Nový Bydžov → Jičín bus st. 13:05 14:35 16:05 17:35 19:05 (typed 4), 65 min; Jičín bus st. → Nový Bydžov 13:10 14:40 16:10 17:40 19:10 (typed 9), 64 min.
- Real trips: 10; within 10 minutes of a slot 4: 13:05 Nový Bydžov → Jičín bus st.; 14:40 Jičín bus st. → Nový Bydžov; 16:05 Nový Bydžov → Jičín bus st.; 19:05 Nový Bydžov → Kozojedy, obecní úřad. Further away: 13:40 Jičín bus st. → Nový Bydžov (30 min); 14:05 Nový Bydžov → Jičín bus st. (30 min); 15:05 Nový Bydžov → Jičín bus st. (30 min); 15:40 Jičín bus st. → Nový Bydžov (30 min); 16:40 Jičín bus st. → Nový Bydžov (30 min); 18:45 Jičín bus st. → Kozojedy, obecní úřad (25 min).

### 151

Hourly, one bus, on two roads: both roads typed as two rounds every 120, so Vysočany needs no line of its own. 1-minute turns at Nový Bydžov: real (16:59 → 17:00). The industrial zone in Zábědov (shift buses 5:25, 5:27, 6:12, 14:11, 14:14) has a line of its own on the real 14:00 and 14:14, which also gives Zábědov its fifth bus back.

- **151**, every 120, 1 bus(es): Nový Bydžov → Chlumec nad Cidlinou, sokolovna 12:05 14:05 16:05 18:05 (typed 64), 24 min; Chlumec nad Cidlinou, sokolovna → Nový Bydžov 12:36 14:36 16:36 18:36 (typed 95), 23 min; Nový Bydžov → Chlumec nad Cidlinou, sokolovna 13:00 15:00 17:00 19:00 (typed 119), 31 min; Chlumec nad Cidlinou, sokolovna → Nový Bydžov 13:36 15:36 17:36 19:36 (typed 35), 28 min.
- **151 Zábědov**, every 480, 1 bus(es): Nový Bydžov → Nový Bydžov, Zábědov, průmyslová zóna 14:00 (typed 299), 11 min; Nový Bydžov, Zábědov, průmyslová zóna → Nový Bydžov 14:14 (typed 313), 8 min.
- Real trips: 12; within 10 minutes of a slot 12: 12:57 Nový Bydžov → Chlumec nad Cidlinou, sokolovna; 13:36 Chlumec nad Cidlinou, sokolovna → Nový Bydžov; 14:00 Nový Bydžov → Chlumec nad Cidlinou, sokolovna; 14:14 Nový Bydžov, Zábědov, průmyslová zóna → Nový Bydžov; 14:36 Chlumec nad Cidlinou, sokolovna → Nový Bydžov; 14:57 Nový Bydžov → Chlumec nad Cidlinou, sokolovna; 15:36 Chlumec nad Cidlinou, sokolovna → Nový Bydžov; 16:00 Nový Bydžov → Chlumec nad Cidlinou, sokolovna (5 min); 16:36 Chlumec nad Cidlinou, sokolovna → Nový Bydžov; 17:00 Nový Bydžov → Chlumec nad Cidlinou, sokolovna; 17:36 Chlumec nad Cidlinou, sokolovna → Nový Bydžov; 19:00 Nový Bydžov → Chlumec nad Cidlinou, sokolovna.

### 152

2 / 2 real, exact on their own roads, four rows. The real 16:00 ends at Vlkov; the bus goes on to Chlumec with passengers by the road of the 14:00.

- **152**, every 480, 1 bus(es): Chlumec nad Cidlinou rail. st. → Nový Bydžov 12:43 (typed 222), 47 min; Nový Bydžov → Chlumec nad Cidlinou rail. st. 14:00 (typed 299), 40 min; Chlumec nad Cidlinou rail. st. → Nový Bydžov 14:45 (typed 344), 42 min; Nový Bydžov → Chlumec nad Cidlinou rail. st. 16:00 (typed 419), 46 min.
- Real trips: 4; within 10 minutes of a slot 4: 12:43 Chlumec nad Cidlinou rail. st. → Nový Bydžov; 14:00 Nový Bydžov → Chlumec nad Cidlinou rail. st.; 14:45 Chlumec nad Cidlinou rail. st. → Nový Bydžov; 16:00 Nový Bydžov → Běrunice, Vlkov nad Lesy.

### 154

3 / 2 real, exact; a third return without a real bus so that the 18:05 can be typed, no bus more. Out by Kněžice, Osek (road of the 15:03; places_check), Slavhostice has 150.

- **154**, every 480, 1 bus(es): Nový Bydžov → Kopidlno rail. st. 18:05 12:14 15:03 (typed 64, 193, 362), 54 min; Kopidlno rail. st. → Nový Bydžov 17:05 19:05 13:15 (typed 4, 124, 254), 47 min.
- Real trips: 5; within 10 minutes of a slot 5: 12:14 Nový Bydžov → Kopidlno rail. st.; 13:15 Kopidlno rail. st. → Nový Bydžov; 15:03 Nový Bydžov → Kopidlno rail. st.; 17:05 Kopidlno rail. st. → Nový Bydžov; 18:05 Nový Bydžov → Kozojedy, obecní úřad.

### 155

NB – Hořice 2 (then to Vysoké Veselí only) and NB – Vysoké Veselí: the timetable shows two buses doing both in turn (14:01 → 14:05 → 14:32 → 14:33 → 15:01 → 15:05). One line, two rounds, every 120, 2 buses; apart 3. 1-minute turn at Vysoké Veselí: real.

- **155**, every 120, 2 bus(es): Nový Bydžov → Hořice bus st. 13:05 15:05 17:05 19:05 (typed 4), 70 min; Hořice bus st. → Nový Bydžov 12:49 14:49 16:49 18:49 (typed 108), 69 min; Nový Bydžov → Vysoké Veselí 12:02 14:02 16:02 18:02 (typed 61), 27 min; Vysoké Veselí → Nový Bydžov 12:30 14:30 16:30 18:30 (typed 89), 28 min.
- Real trips: 12; within 10 minutes of a slot 11: 12:49 Hořice bus st. → Nový Bydžov; 13:02 Nový Bydžov → Hořice bus st.; 14:05 Nový Bydžov → Vysoké Veselí; 14:33 Vysoké Veselí → Nový Bydžov; 14:49 Hořice bus st. → Nový Bydžov; 15:05 Nový Bydžov → Hořice bus st.; 16:02 Nový Bydžov → Vysoké Veselí; 16:30 Vysoké Veselí → Nový Bydžov; 16:49 Hořice bus st. → Nový Bydžov; 17:02 Nový Bydžov → Vysoké Veselí; 19:02 Nový Bydžov → Vysoké Veselí. Further away: 14:32 Nový Bydžov → Smidary (30 min).

### 156

2 / 2 real, exact, each on its own road, four rows: the 12:22 from Nový Bydžov for its whole length, the 17:20 on from Šaplava to Nový Bydžov, where it starts. 156 Doubravka: the school run 7:19 / 7:29 (school and hospital, no other bus) and the 10:20 by Kouty to Nový Bydžov (Kouty has mornings only; the 14:52 and 17:20 do not pass it), 1 bus; no line at Hořice stands there at that time.

- **156**, every 480, 1 bus(es): Hořice bus st. → Smidary 14:52 (typed 351), 30 min; Smidary → Hořice bus st. 15:25 (typed 384), 30 min; Hořice bus st. → Nový Bydžov 17:20 (typed 19), 42 min; Nový Bydžov → Hořice bus st. 12:22 (typed 201), 41 min.
- **156 Doubravka**, every 480, 1 bus(es): Hořice rail. st. → Hořice, Doubravka 15:19 (typed 378), 9 min; Hořice, Doubravka → Hořice bus st. 15:29 (typed 388), 6 min; Hořice bus st. → Nový Bydžov 18:20 (typed 79), 38 min; Nový Bydžov → Hořice rail. st. runs on, 40 min.
- Real trips: 4; within 10 minutes of a slot 4: 12:22 Nový Bydžov → Hořice bus st.; 14:52 Hořice bus st. → Smidary; 15:25 Smidary → Hořice bus st.; 17:20 Hořice bus st. → Šaplava, točna.

### 173

1 / 1 real, exact. Káranice, railway station has 622 (Pardubicko) once more.

- **173**, every 480, 1 bus(es): Chlumec nad Cidlinou rail. st. → Káranice rail. st. 13:45 (typed 284), 25 min; Káranice rail. st. → Chlumec nad Cidlinou rail. st. 14:12 (typed 311), 18 min.
- Real trips: 2; within 10 minutes of a slot 2: 13:45 Chlumec nad Cidlinou rail. st. → Káranice rail. st.; 14:12 Káranice rail. st. → Chlumec nad Cidlinou rail. st..

### 311

7 / 7 real, hourly: every 60, 3 buses, exact.

- **311**, every 60, 3 bus(es): Hradec Králové → Jaroměř, pod náměstím 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20 (typed 19), 63 min; Jaroměř, pod náměstím → Hradec Králové 12:36 13:36 14:36 15:36 16:36 17:36 18:36 19:36 (typed 35), 67 min.
- Real trips: 14; within 10 minutes of a slot 13: 12:20 Hradec Králové → Jaroměř, Husova; 12:27 Jaroměř, pod náměstím → Hradec Králové (9 min); 13:20 Hradec Králové → Jaroměř, Terminál HD; 14:25 Hradec Králové → Jaroměř, pod náměstím (5 min); 14:37 Jaroměř, Husova → Hradec Králové; 15:20 Hradec Králové → Jaroměř, Terminál HD; 15:37 Jaroměř, Husova → Hradec Králové; 16:20 Hradec Králové → Jaroměř, pod náměstím; 16:33 Jaroměř, pod náměstím → Hradec Králové; 17:20 Hradec Králové → Jaroměř, Terminál HD; 17:42 Jaroměř, Terminál HD → Hradec Králové; 18:25 Hradec Králové → Jaroměř, Terminál HD (5 min); 18:37 Jaroměř, pod náměstím → Hradec Králové. Further away: 13:22 Jaroměř, pod náměstím → Hradec Králové (14 min).

### 315

All on 107 + 315 (card 107). Out by Lužany as all real buses, back by Lužany as one of four (it would lose its way back otherwise). Černožice, kombinát put on the road Jaroměř – Hořiněves: the 14:39 calls there in the same 6 minutes Semonice – Rožnov, and Černožice has no other stop.

- Real trips: 10; within 10 minutes of a slot 4: 12:30 Jaroměř, pod náměstím → Hořiněves, hospoda U Šáfrů; 14:35 Hořiněves, hospoda U Šáfrů → Velichovky, točna (6 min); 15:35 Jaroměř, Husova → Hořiněves, hospoda U Šáfrů; 18:30 Jaroměř, pod náměstím → Habřina, střed. Further away: 13:35 Hořiněves, hospoda U Šáfrů → Jaroměř, Terminál HD (36 min); 13:54 Velichovky, Hustířany, točna → Hořiněves, hospoda U Šáfrů (13 min); 14:39 Jaroměř, Husova → Hořiněves, hospoda U Šáfrů (34 min); 15:35 Hořiněves, hospoda U Šáfrů → Jaroměř, pod náměstím (24 min); 16:30 Hořiněves, hospoda U Šáfrů → Jaroměř, Terminál HD (31 min); 17:58 Hořiněves, hospoda U Šáfrů → Habřina, střed (29 min).

### 370

4 / 4 real, every 120, exact until 14:25 / 15:25, 3 buses. Čímyšl put on the road between Libuň and Újezd, hlavní silnice: two morning trips call there in the same minutes.

- **370**, every 120, 3 bus(es): Liberec bus st. → Hradec Králové 13:25 15:25 17:25 19:25 (typed 24), 130 min; Hradec Králové → Liberec bus st. 12:25 14:25 16:25 18:25 (typed 84), 130 min.
- Real trips: 7; within 10 minutes of a slot 7: 12:25 Hradec Králové → Liberec bus st.; 13:25 Liberec bus st. → Hradec Králové; 14:25 Hradec Králové → Liberec bus st.; 15:25 Liberec bus st. → Hradec Králové; 16:30 Hradec Králové → Liberec bus st. (5 min); 17:30 Liberec bus st. → Hradec Králové (5 min); 18:30 Hradec Králové → Liberec bus st. (5 min).

### 503

Jičín :45, Libáň :45 hourly, exact: one line every 60 to Dětenice, 2 buses, two rows. Two lines every 120 (every second bus only to Libáň) need 2 buses as well and leave the real 17:45 to Dětenice an hour from a slot. Dětenice 4 / 3 real, 8 typed. Road of the 9:45. Křešice and Psinice: 723.

- **503**, every 60, 2 bus(es): Jičín bus st. → Dětenice, Brodek 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45 (typed 44), 41 min; Dětenice, Brodek → Jičín bus st. 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 (typed 34), 43 min.
- Real trips: 15; within 10 minutes of a slot 11: 12:45 Libáň bus st. → Jičín bus st.; 13:45 Jičín bus st. → Libáň bus st.; 13:45 Libáň bus st. → Jičín bus st.; 14:45 Jičín bus st. → Dětenice, Brodek; 15:35 Dětenice, Brodek → Jičín bus st.; 15:45 Jičín bus st. → Libáň bus st.; 16:45 Jičín bus st. → Dětenice, náves; 16:45 Libáň bus st. → Jičín bus st.; 17:37 Dětenice, náves → Jičín bus st.; 17:45 Jičín bus st. → Dětenice, náves; 18:45 Jičín bus st. → Dětenice, náves. Further away: 12:50 Libáň bus st. → Libáň, Křešice (none); 12:58 Libáň, Křešice → Libáň bus st. (none); 14:32 Libáň bus st. → Jičín bus st. (13 min); 19:24 Dětenice, náves → Jičín bus st. (13 min).

### 504

8 / 6 real. One line every 120 with two times at each end: six of the eight and five of the six real minutes, away from 370 (HK :25, Jičín :35 in even hours). 3 buses; the draft needed 5 for two lines, exact needs 6.

- **504**, every 120, 3 bus(es): Hradec Králové → Jičín bus st. 12:00 14:00 16:00 18:00 13:23 15:23 17:23 19:23 (typed 22, 59), 60 min; Jičín bus st. → Hradec Králové 12:57 14:57 16:57 18:57 13:37 15:37 17:37 19:37 (typed 36, 116), 60 min.
- Real trips: 14; within 10 minutes of a slot 11: 13:25 Hradec Králové → Jičín bus st.; 13:37 Jičín bus st. → Hradec Králové; 14:00 Hradec Králové → Jičín bus st.; 15:00 Jičín bus st. → Hradec Králové; 15:23 Hradec Králové → Jičín bus st.; 15:37 Jičín bus st. → Hradec Králové; 16:00 Hradec Králové → Jičín bus st.; 17:23 Hradec Králové → Jičín bus st.; 17:37 Jičín bus st. → Hradec Králové; 19:25 Hradec Králové → Jičín bus st.; 19:33 Jičín bus st. → Hořice bus st. (4 min). Further away: 13:00 Hradec Králové → Jičín bus st. (23 min); 14:00 Jičín bus st. → Hradec Králové (23 min); 15:00 Hradec Králové → Jičín bus st. (23 min).

### 507

Jičín :45 / Lázně Bělohrad :40 hourly, exact, 2 buses, one on each road; back by Dřevěnice on the road of the 12:53, which also calls at Šárovcova Lhota, truhlárna. 507 Pecka: the real round 14:18 / 14:38, exact, every 480, 1 bus. 537 leaves Pecka at 14:55, two minutes after it ends, but the timetable shows no run-on, so they stay apart.

- **507**, every 120, 1 bus(es): Jičín bus st. → Lázně Bělohrad 13:45 15:45 17:45 19:45 (typed 44), 35 min; Lázně Bělohrad → Jičín bus st. 12:40 14:40 16:40 18:40 (typed 99), 35 min.
- **507 Dřevěnice**, every 120, 1 bus(es): Jičín bus st. → Lázně Bělohrad 12:45 14:45 16:45 18:45 (typed 104), 35 min; Lázně Bělohrad → Jičín bus st. 13:40 15:40 17:40 19:40 (typed 39), 37 min.
- **507 Pecka**, every 480, 1 bus(es): Pecka → Lázně Bělohrad 14:18 (typed 317), 14 min; Lázně Bělohrad → Pecka 14:38 (typed 337), 15 min.
- Real trips: 15; within 10 minutes of a slot 11: 14:18 Pecka → Lázně Bělohrad; 14:38 Lázně Bělohrad → Pecka; 14:40 Lázně Bělohrad → Jičín bus st.; 14:45 Jičín bus st. → Lázně Bělohrad; 15:40 Lázně Bělohrad → Jičín bus st.; 15:45 Jičín bus st. → Lázně Bělohrad; 16:40 Lázně Bělohrad → Jičín bus st.; 16:45 Jičín bus st. → Lázně Bělohrad; 17:40 Lázně Bělohrad → Jičín bus st.; 17:45 Jičín bus st. → Lázně Bělohrad; 18:45 Jičín bus st. → Lázně Bělohrad. Further away: 12:53 Lázně Bělohrad → Jičín bus st. (13 min); 13:25 Jičín bus st. → Lázně Bělohrad (20 min); 14:05 Lázně Bělohrad → Jičín bus st. (25 min); 14:10 Jičín bus st. → Lázně Bělohrad (25 min).

### 508

6 / 5 real: every 80 fits one bus (35 + 4 + 38 + 3); every 60 needs 2. Řeheč exact, two rows.

- **508**, every 80, 1 bus(es): Jičín bus st. → Vysoké Veselí 12:05 13:25 14:45 16:05 17:25 18:45 (typed 24), 35 min; Vysoké Veselí → Jičín bus st. 12:44 14:04 15:24 16:44 18:04 19:24 (typed 63), 38 min.
- **508 Řeheč**, every 480, 1 bus(es): Jičín bus st. → Úlibice, Řeheč 14:20 (typed 319), 14 min; Úlibice, Řeheč → Jičín bus st. 14:35 (typed 334), 18 min.
- Real trips: 14; within 10 minutes of a slot 6: 14:20 Jičín bus st. → Úlibice, Řeheč; 14:35 Úlibice, Řeheč → Jičín bus st.; 14:45 Jičín bus st. → Vysoké Veselí; 16:35 Vysoké Veselí → Jičín bus st. (9 min); 18:45 Jičín bus st. → Vysoké Veselí; 19:16 Vysoké Veselí → Volanice (8 min). Further away: 12:45 Jičín bus st. → Vysoké Veselí (40 min); 13:35 Vysoké Veselí → Jičín bus st. (29 min); 13:45 Jičín bus st. → Vysoké Veselí (20 min); 14:35 Vysoké Veselí → Jičín bus st. (31 min); 15:35 Vysoké Veselí → Jičín bus st. (11 min); 15:45 Jičín bus st. → Vysoké Veselí (20 min); 16:45 Jičín bus st. → Vysoké Veselí (40 min); 17:35 Vysoké Veselí → Jičín bus st. (29 min).

### 509

4 / 2 real to Markvartice or Libáň: every 120, 1 bus (61 + 3 + 53 + 3), Jičín :00 odd: the 12:58 within 2 minutes, no trip from Jičín more than 40 away; at :40 even the 15:40 and 17:40 were an hour away. Back by Chyjice (road of the 13:40 from Markvartice), because Chyjice has no other bus to Jičín. Podhradí – Šlikova Ves: 2 / 3 real, every 120 with 1 bus; exact needs 2 for the third.

- **509**, every 120, 1 bus(es): Jičín bus st. → Libáň bus st. 13:00 15:00 17:00 19:00 (typed 119), 61 min; Libáň bus st. → Jičín bus st. 12:04 14:04 16:04 18:04 (typed 63), 53 min.
- **509 Podhradí**, every 120, 1 bus(es): Jičín bus st. → Podhradí, odbočka Veliš 12:35 14:35 16:35 18:35 (typed 94), 16 min; Podhradí, odbočka Veliš → Jičín bus st. 12:53 14:53 16:53 18:53 (typed 112), 14 min.
- Real trips: 12; within 10 minutes of a slot 3: 12:58 Jičín bus st. → Markvartice, pošta; 14:35 Jičín bus st. → Podhradí, odbočka Veliš; 14:53 Podhradí, odbočka Veliš → Jičín bus st.. Further away: 12:30 Libáň bus st. → Zelenecká Lhota, rozcestí (26 min); 12:41 Zelenecká Lhota, rozcestí → Libáň bus st. (70 min); 13:40 Markvartice, pošta → Jičín bus st. (40 min); 14:40 Jičín bus st. → Libáň bus st. (20 min); 15:40 Jičín bus st. → Libáň bus st. (40 min); 15:44 Libáň bus st. → Jičín bus st. (20 min); 16:16 Jičín bus st. → Podhradí, odbočka Veliš (19 min); 16:33 Podhradí, odbočka Veliš → Jičín bus st. (20 min); 17:40 Jičín bus st. → Markvartice, pošta (40 min).

### 510

5 / 4 real: every 90, 1 bus.

- **510**, every 90, 1 bus(es): Jičín bus st. → Holín, Pařezská Lhota, odbočka Pařez 12:15 13:45 15:15 16:45 18:15 19:45 (typed 44), 17 min; Holín, Pařezská Lhota, odbočka Pařez → Jičín bus st. 12:33 14:03 15:33 17:03 18:33 (typed 62), 17 min.
- Real trips: 9; within 10 minutes of a slot 6: 13:45 Jičín bus st. → Holín, Pařezská Lhota, odbočka Pařez; 14:03 Holín, Pařezská Lhota, odbočka Pařez → Jičín bus st.; 15:10 Jičín bus st. → Holín, Pařezská Lhota, odbočka Pařez (5 min); 15:28 Holín, Pařezská Lhota, odbočka Pařez → Jičín bus st. (5 min); 16:40 Jičín bus st. → Holín, Pařezská Lhota, odbočka Pařez (5 min); 17:03 Holín, Pařezská Lhota, odbočka Pařez → Jičín bus st.. Further away: 12:45 Jičín bus st. → Holín, Pařezská Lhota, odbočka Pařez (30 min); 13:03 Holín, Pařezská Lhota, odbočka Pařez → Jičín bus st. (30 min); 17:40 Jičín bus st. → Holín, Pařezská Lhota, odbočka Pařez (35 min).

### 511

4 / 3 real: every 90, 1 bus (28 + 9 + 10 + 11 + 28 + 4), set on the 17:35 that runs on; every 120 needs the same bus and leaves the 12:35 an hour from a slot. 511 → 512 at Mladějov (18:03 → 18:05, one link) is clean on this line: no new line, no bus more; Libošovice, horní has no other bus.

- **511 + 512**, every 90, 1 bus(es): Jičín bus st. → Mladějov, knihovna 13:05 14:35 16:05 17:35 19:05 (typed 4), 28 min; Mladějov, knihovna → Libošovice, náves runs on, 9 min; Libošovice, náves → Mladějov, knihovna 12:22 13:52 15:22 16:52 18:22 19:52 (typed 51), 11 min; Mladějov, knihovna → Jičín bus st. runs on, 28 min.
- Real trips: 7; within 10 minutes of a slot 2: 14:01 Újezd pod Troskami, Hrdoňovice → Jičín bus st. (5 min); 17:35 Jičín bus st. → Mladějov, knihovna. Further away: 12:35 Jičín bus st. → Újezd pod Troskami, Hrdoňovice (30 min); 13:01 Újezd pod Troskami, Hrdoňovice → Jičín bus st. (25 min); 13:35 Jičín bus st. → Újezd pod Troskami, Hrdoňovice (30 min); 15:10 Jičín bus st. → Mladějov, knihovna (35 min); 15:12 Mladějov, knihovna → Jičín bus st. (21 min).

### 512

3 / 2 real, exactly every 120: typed so, 1 bus.

- **512**, every 120, 1 bus(es): Jičín rail. st. → Mladějov, knihovna 12:35 14:35 16:35 18:35 (typed 94), 36 min; Mladějov, knihovna → Jičín rail. st. 13:53 15:53 17:53 19:53 (typed 52), 32 min.
- Real trips: 6; within 10 minutes of a slot 6: 12:35 Jičín rail. st. → Mladějov, knihovna; 13:53 Mladějov, knihovna → Jičín rail. st.; 14:35 Jičín rail. st. → Mladějov, knihovna; 15:53 Mladějov, knihovna → Jičín rail. st.; 16:35 Jičín rail. st. → Mladějov, knihovna; 18:05 Mladějov, knihovna → Libošovice, náves.

### 513

6 / 5 real: the bus runs out and back all afternoon to four places, passengers may stay on at each (through.tsv). Two rounds every 120: Kyje and Železnice by the factory stop Soběraz, haly. 1 bus.

- **513**, every 120, 1 bus(es): Jičín bus st. → Kyje, obecní úřad 12:35 14:35 16:35 18:35 (typed 94), 36 min; Kyje, obecní úřad → Jičín bus st. 13:12 15:12 17:12 19:12 (typed 12), 29 min; Jičín bus st. → Železnice, škola 13:45 15:45 17:45 19:45 (typed 44), 27 min; Železnice, škola → Jičín bus st. 12:14 14:14 16:14 18:14 (typed 74), 14 min.
- Real trips: 11; within 10 minutes of a slot 8: 12:35 Jičín bus st. → Kyje, obecní úřad; 13:12 Kyje, obecní úřad → Jičín bus st.; 13:40 Jičín bus st. → Železnice, škola (5 min); 14:11 Železnice, škola → Jičín bus st.; 14:40 Jičín bus st. → Kyje, obecní úřad (5 min); 15:17 Kyje, obecní úřad → Jičín bus st. (5 min); 15:45 Jičín bus st. → Dřevěnice; 17:45 Jičín bus st. → Dřevěnice. Further away: 16:01 Dřevěnice → Jičín bus st. (16 min); 16:50 Jičín bus st. → Soběraz (15 min); 17:09 Soběraz → Jičín bus st. (13 min).

### 514

3 real loops, exact: Ostroměř 13:00 and 15:00, Hořice 16:55 the other way round. 1 bus, three timed rows and two empty runs Hořice – Ostroměř: over the limit of four rows, but only three are typed with a time.

- **514**, every 480, 1 bus(es): Ostroměř, škola → Hořice bus st. 13:00 (typed 239), 56 min; Hořice bus st. → Ostroměř, škola runs on, 15 min; Ostroměř, škola → Hořice bus st. 15:00 (typed 359), 56 min; Hořice bus st. → Hořice bus st. 16:55 (typed 474), 41 min; Hořice bus st. → Ostroměř, škola runs on, 15 min.
- Real trips: 3; within 10 minutes of a slot 3: 13:00 Ostroměř, škola → Hořice bus st.; 15:00 Ostroměř, škola → Hořice bus st.; 16:55 Hořice bus st. → Hořice bus st..

### 515

5 / 4 real: every 90, 2 buses instead of 3.

- **515**, every 90, 2 bus(es): Jičín bus st. → Hořice bus st. 12:05 13:35 15:05 16:35 18:05 19:35 (typed 34), 73 min; Hořice bus st. → Jičín bus st. 13:20 14:50 16:20 17:50 19:20 (typed 19), 73 min.
- Real trips: 9; within 10 minutes of a slot 4: 12:09 Jičín bus st. → Hořice bus st. (4 min); 13:35 Jičín bus st. → Hořice bus st.; 16:35 Jičín bus st. → Hořice bus st.; 18:00 Hořice bus st. → Chomutice (10 min). Further away: 12:41 Hořice bus st. → Jičín bus st. (39 min); 14:25 Hořice bus st. → Jičín bus st. (25 min); 14:35 Jičín bus st. → Hořice bus st. (30 min); 16:00 Hořice bus st. → Jičín bus st. (20 min); 18:35 Jičín bus st. → Chomutice (30 min).

### 520

The real round 12:34 – 14:22 (Miletín, Úhlejov, Zdobín, back by Borek), every 90 with 1 bus (78 min and 12 of turns); every 120 was exact on the first round but an hour from the 14:52 and the 15:34. The draft had one bus on eight rows.

- **520**, every 90, 1 bus(es): Lázně Bělohrad → Miletín 12:34 14:04 15:34 17:04 18:34 (typed 63), 14 min; Miletín → Úhlejov, Chroustov 12:52 14:22 15:52 17:22 18:52 (typed 82), 11 min; Úhlejov, Chroustov → Zdobín 13:05 14:35 16:05 17:35 19:05 (typed 5), 14 min; Zdobín → Lázně Bělohrad 13:21 14:51 16:21 17:51 19:21 (typed 20), 39 min.
- Real trips: 11; within 10 minutes of a slot 5: 12:34 Lázně Bělohrad → Miletín; 14:24 Lázně Bělohrad → Miletín (6 min); 14:52 Miletín → Lázně Bělohrad (5 min); 15:34 Lázně Bělohrad → Zdobín; 17:08 Úhlejov, Chroustov → Miletín. Further away: 13:15 Miletín → Úhlejov, Chroustov (12 min); 13:28 Úhlejov, Chroustov → Zdobín (23 min); 13:43 Zdobín → Lázně Bělohrad (22 min); 16:01 Zdobín → Lázně Bělohrad (14 min); 16:38 Lázně Bělohrad → Miletín (26 min); 16:55 Miletín → Úhlejov, Chroustov (27 min).

### 521

3 / 2 real, every 120 on the real minutes.

- **521**, every 120, 1 bus(es): Hořice bus st. → Sadová rail. st. 13:10 15:10 17:10 19:10 (typed 9), 60 min; Sadová rail. st. → Hořice bus st. 12:28 14:28 16:28 18:28 (typed 87), 29 min.
- Real trips: 5; within 10 minutes of a slot 5: 13:10 Hořice bus st. → Sadová rail. st.; 14:28 Sadová rail. st. → Hořice bus st.; 15:10 Hořice bus st. → Sadová rail. st.; 16:28 Sadová rail. st. → Hořice bus st.; 17:20 Hořice bus st. → Pšánky, obecní úřad (10 min).

### 523

2 / 1 real, exact; the second return has no real bus.

- **523**, every 480, 1 bus(es): Hořice bus st. → Mlázovice 13:25 15:12 (typed 264, 371), 27 min; Mlázovice → Hořice bus st. 13:54 15:41 (typed 293, 400), 25 min.
- Real trips: 3; within 10 minutes of a slot 3: 13:25 Hořice bus st. → Mlázovice; 13:54 Mlázovice → Hořice bus st.; 15:12 Hořice bus st. → Mlázovice.

### 524

3 / 2 real, exact; the bus turns at Sadová with passengers on (through.tsv).

- **524**, every 480, 1 bus(es): Hořice bus st. → Sadová rail. st. 17:20 12:45 14:57 (typed 19, 224, 356), 37 min; Sadová rail. st. → Hořice bus st. 18:05 13:30 15:35 (typed 65, 270, 395), 37 min.
- Real trips: 5; within 10 minutes of a slot 5: 12:45 Hořice bus st. → Sadová rail. st.; 13:30 Sadová rail. st. → Hořice bus st.; 14:57 Hořice bus st. → Sadová rail. st.; 15:35 Sadová rail. st. → Hořice bus st.; 17:20 Hořice bus st. → Cerekvice nad Bystřicí, Třebovětice.

### 530

HK :40 (even) to Špindlerův Mlýn and :45 (odd) to Nová Paka, both exact every 120. One bus does both in turn: 132 + 19 + 128 + 26 + 70 + 15 + 67 + 23 = 480, 4 buses; apart 3 + 2. Out: long by Bělá, short by Valdov. Back: long by Valdov (whole trip of the 15:11, with Vrchovina, where the 11:39 and 13:39 call), short by Bělá. 530 Valdov: the real 13:05, 15:50 and 17:30 and the 15:10 back, with the runs between them, 1 bus; the 17:30 (16:40 from Hradec Králové) and the 15:10 go by Bělá on the main line.

- **530**, every 120, 4 bus(es): Hradec Králové → Špindlerův Mlýn bus st. 12:40 14:40 16:40 18:40 (typed 99), 132 min; Špindlerův Mlýn bus st. → Hradec Králové 13:11 15:11 17:11 19:11 (typed 10), 128 min; Hradec Králové → Nová Paka bus st. 13:45 15:45 17:45 19:45 (typed 44), 70 min; Nová Paka bus st. → Hradec Králové 13:10 15:10 17:10 19:10 (typed 9), 67 min.
- **530 Valdov**, every 480, 1 bus(es): Lázně Bělohrad → Nová Paka bus st. 17:30 13:05 14:05 15:50 (typed 29, 244, 304, 409), 20 min; Nová Paka bus st. → Lázně Bělohrad 17:05 19:10 13:30 15:10 (typed 4, 129, 269, 369), 21 min.
- Real trips: 15; within 10 minutes of a slot 15: 12:40 Hradec Králové → Špindlerův Mlýn bus st.; 13:05 Lázně Bělohrad → Nová Paka bus st.; 13:10 Nová Paka bus st. → Hradec Králové; 13:39 Vrchlabí bus st. → Hradec Králové; 13:45 Hradec Králové → Nová Paka bus st.; 14:40 Hradec Králové → Špindlerův Mlýn bus st.; 15:10 Nová Paka bus st. → Hradec Králové; 15:11 Špindlerův Mlýn bus st. → Hradec Králové; 15:45 Hradec Králové → Nová Paka bus st.; 15:50 Lázně Bělohrad → Nová Paka bus st.; 16:40 Hradec Králové → Špindlerův Mlýn bus st.; 17:05 Špindlerův Mlýn bus st. → Vrchlabí bus st. (6 min); 17:10 Nová Paka bus st. → Hořice bus st.; 17:45 Hradec Králové → Nová Paka bus st.; 18:10 Nová Paka bus st. → Hořice bus st..

### 535

On 536 + 535.

- Real trips: 4; within 10 minutes of a slot 2: 15:05 Nová Paka bus st. → Nová Paka bus st.; 17:10 Nová Paka bus st. → Levínská Olešnice, Žďár (5 min). Further away: 13:30 Nová Paka bus st. → Nová Paka bus st. (25 min); 17:45 Stará Paka, Karlov, horní → Nová Paka bus st. (none).

### 536

Nová Paka – Pecka hourly at :03 (7 real), every second bus on to Dvůr Králové. 536 → 535 at Nová Paka (14:57 → 15:05, twice more in the morning): the real round Ústí 14:35 – Dvůr Králové – Nová Paka – loop 535 – Ústí (14:05 → 14:22) fits 240 minutes, 2 buses, and 535 needs no line of its own. It ran to the railway station only, while 538 + 536 took the 13:43 on to Ústí, six minutes before it: one real bus typed twice. 536 Pecka, every 240, four timed rows and an empty run, 1 bus: from Ústí 13:35 by Štikov as the real trip (14:03 and 18:03 at Nová Paka exact), by Radkyně at 12:03 and 16:03 (the real 16:03). Štikov to Pecka 6 for 6.

- **536 + 535**, every 120, 2 bus(es): Stará Paka, Ústí, točna → Dvůr Králové nad Labem bus st. 12:35 14:35 16:35 18:35 (typed 94), 86 min; Dvůr Králové nad Labem bus st. → Nová Paka bus st. 12:05 14:05 16:05 18:05 (typed 64), 57 min; Nová Paka bus st. → Nová Paka bus st. 13:05 15:05 17:05 19:05 (typed 5), 50 min; Nová Paka bus st. → Stará Paka, Ústí, točna 12:05 14:05 16:05 18:05 (typed 64), 17 min.
- **536 Pecka**, every 240, 1 bus(es): Stará Paka, Ústí, točna → Pecka 13:35 17:35 (typed 34), 41 min; Pecka → Nová Paka bus st. 14:20 18:20 (typed 79), 14 min; Nová Paka bus st. → Pecka 12:03 16:03 (typed 182), 14 min; Pecka → Nová Paka bus st. 12:20 16:20 (typed 199), 15 min; Nová Paka bus st. → Stará Paka, Ústí, točna runs on, 17 min.
- Real trips: 17; within 10 minutes of a slot 16: 12:00 Dvůr Králové nad Labem bus st. → Nová Paka bus st. (5 min); 12:03 Nová Paka bus st. → Pecka; 12:05 Nová Paka bus st. → Stará Paka rail. st.; 12:18 Pecka → Nová Paka bus st.; 12:43 Stará Paka rail. st. → Dvůr Králové nad Labem bus st.; 13:35 Stará Paka, Ústí, točna → Pecka; 13:43 Pecka → Stará Paka, Ústí, točna; 14:00 Dvůr Králové nad Labem bus st. → Nová Paka bus st. (5 min); 14:35 Stará Paka, Ústí, točna → Dvůr Králové nad Labem bus st.; 15:43 Pecka → Nová Paka bus st.; 16:03 Nová Paka bus st. → Bílá Třemešná, u kostela; 16:05 Nová Paka bus st. → Stará Paka rail. st.; 16:05 Dvůr Králové nad Labem bus st. → Nová Paka bus st.; 16:43 Stará Paka rail. st. → Dvůr Králové nad Labem bus st.; 18:00 Dvůr Králové nad Labem bus st. → Nová Paka bus st. (5 min); 18:03 Nová Paka bus st. → Pecka. Further away: 13:05 Nová Paka bus st. → Stará Paka, Ústí, točna (60 min).

### 537

1 round of three short trips, exact, three rows.

- **537**, every 480, 1 bus(es): Pecka → Pecka, Staňkov 14:55 (typed 354), 5 min; Pecka, Staňkov → Pecka 15:00 (typed 359), 5 min; Pecka → Pecka 15:07 (typed 366), 20 min.
- Real trips: 3; within 10 minutes of a slot 3: 14:55 Pecka → Pecka, Staňkov; 15:00 Pecka, Staňkov → Pecka; 15:07 Pecka → Pecka.

### 538

538 → 536 at Pecka twice (13:38 → 13:43, 15:38 → 15:43): one line 538 + 536, back to Nová Paka as the real 15:43. 1 bus. The 13:43 on to Ústí is the 14:05 of 536 + 535.

- **538 + 536**, every 120, 1 bus(es): Nová Paka bus st. → Pecka 13:15 15:15 17:15 19:15 (typed 14), 23 min; Pecka → Nová Paka bus st. 13:43 15:43 17:43 19:43 (typed 43), 14 min.
- Real trips: 3; within 10 minutes of a slot 3: 13:15 Nová Paka bus st. → Pecka; 15:15 Nová Paka bus st. → Pecka; 17:15 Nová Paka bus st. → Vidochov, Stupná, točna.

### 539

2 loops one way, 3 the other: every 160 gives three each, 1 bus; exact needs 2.

- **539**, every 160, 1 bus(es): Nová Paka bus st. → Nová Paka bus st. 13:35 16:15 18:55 (typed 114), 34 min; Nová Paka bus st. → Nová Paka bus st. 12:35 15:15 17:55 (typed 54), 32 min.
- Real trips: 5; within 10 minutes of a slot 4: 13:35 Nová Paka bus st. → Nová Paka bus st.; 15:15 Nová Paka bus st. → Nová Paka bus st.; 16:07 Nová Paka bus st. → Nová Paka bus st. (8 min); 18:05 Nová Paka bus st. → Nová Paka bus st. (10 min). Further away: 14:20 Nová Paka bus st. → Nová Paka bus st. (45 min).

### 551

2 / 2 real, exact, each to its own end (school 13:52 / 14:05, railway station 15:54 / 16:12), four rows, 1 bus.

- **551**, every 480, 1 bus(es): Lomnice nad Popelkou bus st. → Sobotka, škola 13:05 (typed 244), 47 min; Sobotka, škola → Lomnice nad Popelkou bus st. 14:05 (typed 304), 52 min; Lomnice nad Popelkou bus st. → Sobotka rail. st. 15:05 (typed 364), 49 min; Sobotka rail. st. → Lomnice nad Popelkou bus st. 16:12 (typed 431), 45 min.
- Real trips: 4; within 10 minutes of a slot 4: 13:05 Lomnice nad Popelkou bus st. → Sobotka, škola; 14:05 Sobotka, škola → Lomnice nad Popelkou bus st.; 15:05 Lomnice nad Popelkou bus st. → Sobotka rail. st.; 16:12 Sobotka rail. st. → Lomnice nad Popelkou bus st..

### 571

One loop, exact.

- **571**, every 480, 1 bus(es): Vysoké Veselí → Vysoké Veselí 15:21 (typed 380), 13 min.
- Real trips: 1; within 10 minutes of a slot 1: 15:21 Vysoké Veselí → Vysoké Veselí.

### 610001

1 / 1 a day. The 480 repeat needs 2 coaches.

- **610001**, every 480, 2 bus(es): Hradec Králové → České Budějovice bus st. 13:25 (typed 264), 300 min; České Budějovice bus st. → Hradec Králové 12:45 (typed 224), 310 min.
- Real trips: 1; within 10 minutes of a slot 1: 12:45 České Budějovice bus st. → Hradec Králové.

### 635001

Typed by the coverage rule: J. Grafka, U Studénky, U Penny, U Smeťáku, U Kapličky and Masarykovo náměstí have no other line. Every 480 at the four real minutes, on the road of the 6:56 (32 min), so one bus is enough (the 39 min of the Tuesday 9:15 leave 1 min at 7:35). Na Vyhlídce and Na Habeši have a bus on some days only.

- **MHD Nová Paka**, every 480, 1 bus(es): Nová Paka, J.Grafka → Nová Paka, J.Grafka 17:15 18:55 14:56 15:36 (typed 14, 114, 355, 395), 32 min.

### 635007

Hourly at :30 on two rounds, exact.

- **MHD Jičín**, every 120, 1 bus(es): Jičín bus st. → Jičín bus st. 13:30 15:30 17:30 19:30 (typed 29), 33 min; Jičín bus st. → Jičín bus st. 12:30 14:30 16:30 18:30 (typed 89), 36 min.
- Real trips: 5; within 10 minutes of a slot 5: 12:30 Jičín bus st. → Jičín bus st.; 13:30 Jičín bus st. → Jičín bus st.; 14:30 Jičín bus st. → Jičín bus st.; 15:30 Jičín bus st. → Jičín bus st.; 16:30 Jičín bus st. → Jičín bus st..

## Run-ons

Every link of the page whose second trip leaves 12:00–20:00 is in `through-links.tsv`. Typed between two numbers: 107 + 315 (5 links), 538 + 536 (2), 536 + 535 (1, twice more in the morning), 511 + 512 (1). They add no every-480 line.

## Checks

- `simplify_check.py`: LIMIT 1 (514: three timed rows and two empty ones), SWITCH 4 (the four run-ons). `places_check.py`: every place of this page without a line here is served by a line on another page or is a turn-off; each has its reason in `coverage_exceptions`. `thin_both.py`: no line. `village_check.py` over the four regional pages: no village of this page.
- `audit-path.txt`: total 4; each is a slot whose real trip takes a side road that another row or line has: 107 + 315 15:33 (Lužany instead of Rodov, Obecní dům), 112 14:06 (the real one by Divec and Slatina), 530 15:10 (Valdov is on the other round), 507 Dřevěnice 15:40 (Lužany is on 507).
- `audit-step4.md`: the legs marked EMPTY are the interval lines whose slots lie between the real trips on purpose; each has its entry under To check.
- `double_check.py`: 102 + 104 at Boharyně, Homyle, kříž (they meet only at that stop and part at once: 102 by Libčany, 104 by Roudnice).
- `spacing_check.py` with the other three pages: no pair of this page.
- `far_check.py` (mended, registers/PLK): 76 rows of this page; each is a trip named on its card or under To check, a side road whose places other lines serve, a bus going home, a ride for which one stays on the bus (520), or the 19:23 of 110 from Dobruška, which here reaches Hradec Králové 70 minutes later.
- `scripts/oneway_check.py`: what is left is one real bus more on 108 out of Hradec Králové (6 against 5, two of the six do not come back) and single trips by a side road; no village has a bus one way only that really has both.
- Turns under 2 minutes, all real: 151 Nový Bydžov, 155 Vysoké Veselí, 508 Řeheč, 510 Pařezská Lhota, 513 Kyje, 524 Sadová, 156 Doubravka; 537 Staňkov turns at once.

# Method check, Svitavsko, 11 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. All 46 licences were read from the version valid from 13 Dec 2026; the trip counts equal `scope.json`. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 46 lines as 53 Simutrans lines, 70 buses. None is unmodelled.
- 119 timed legs: 109 pass Step 4, 10 do not; each is explained under its line.
- Coverage: 638 stops served 13:00-19:00, 637 on a line; exception: Choceň, kino.
- branch_check: one BRANCH flag (851), one "beyond" (816 Desná). path_check: 805, 840, 861 and 910 Luková, one slot each. passing_check: EACH WAY on 808, 816 and 921. All explained under their lines.
- The longest stop list has 141 entries (the limit is 255).

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 036 | 60 | 4 | 2 | 2 (from 13:00) | 109 |
| 800 | 60 | 3 | 2 | 3.5 (from 13:20) | 64 |
| 800 Biskupice | 480 | 1 | 0.25 | 3.5 (from 13:20) | 13 |
| 801 | 60 | 2 | 2 | 3 (from 13:10) | 36 |
| 802 | 480 | 1 | 0.75 | 1.5 (from 14:40) | 32 |
| 803 | 480 | 1 | 0.75 | 1 (from 13:00) | 18 |
| 804 | 480 | 1 | 0.5 | 1 (from 13:50) | 41 |
| 805 | 120 | 1 | 1 | 1 (from 13:10) | 45 |
| 808 | 90 | 1 | 1.33 | 2 (from 13:00) | 26 |
| 809 | 180 | 1 | 0.67 | 1.5 (from 14:20) | 43 |
| 811 | 120 | 3 | 2 | 3 (from 13:00) | 55 |
| 851 + 850 | 120 | 1 | 1 | 2 (from 14:20) | 42 |
| 850 + 851 | 120 | 1 | 1 | 2 (from 14:20) | 40 |
| 852 | 180 | 1 | 0.67 | 2 (from 14:20) | 13 |
| 853 | 480 | 1 | 0.5 | 1.5 (from 13:00) | 48 |
| 880 + 882 | 60 | 2 | 3 | 2 (from 13:00) | 38 |
| 910 | 120 | 1 | 1 | 3 (from 13:10) | 35 |
| 910 Luková | 120 | 1 | 1 | 3 (from 13:10) | 55 |
| 814 | 480 | 1 | 0.25 | 1 (from 13:00) | 88 |
| 814 Holice | 480 | 1 | 0.5 | 1 (from 13:00) | 27 |
| 816 | 60 | 2 | 2 | 4 (from 13:10) | 36 |
| 816 Desná | 120 | 1 | 1 | 4 (from 13:10) | 32 |
| 818 | 60 | 2 | 2 | 2 (from 13:00) | 35 |
| 819 | 120 | 1 | 1 | 2 (from 13:30) | 67 |
| 819 Haberka | 120 | 1 | 1 | 2 (from 13:30) | 49 |
| 901 | 60 | 3 | 2 | 3 (from 13:00) | 53 |
| 901 Vlčkov | 120 | 1 | 1 | 3 (from 13:00) | 15 |
| 921 | 120 | 1 | 1 | 2 (from 14:20) | 31 |
| 921 Nová Sídla | 480 | 1 | 0.5 | 2 (from 14:20) | 45 |
| 824 + 827 | 240 | 1 | 1 | 1.5 (from 14:50) | 50 |
| 825 | 60 | 1 | 2 | 2.5 (from 13:10) | 21 |
| 827 + 824 | 120 | 1 | 1 | 3.5 (from 13:00) | 53 |
| 827 Střítež | 240 | 1 | 0.5 | 3.5 (from 13:00) | 47 |
| 828 | 60 | 3 | 4 | 4 (from 13:00) | 36 |
| 830 | 480 | 1 | 0.25 | 0.5 (from 13:00) | 169 |
| 833 | 120 | 1 | 1 | 1 (from 13:00) | 22 |
| 834 | 120 | 1 | 1 | 1 (from 13:50) | 62 |
| 835 | 90 | 1 | 1.33 | 2 (from 13:00) | 27 |
| 839 | 120 | 1 | 1 | 2 (from 13:50) | 33 |
| 840 | 60 | 2 | 2 | 2 (from 13:50) | 44 |
| 141 | 120 | 2 | 1 | 1 (from 13:00) | 56 |
| 861 Velké Opatovice | 120 | 1 | 1 | 3 (from 14:40) | 48 |
| 861 přehrada | 120 | 1 | 1 | 3 (from 14:40) | 40 |
| 862 | 240 | 1 | 0.5 | 1.5 (from 13:30) | 34 |
| 864 | 120 | 1 | 1 | 2 (from 14:20) | 38 |
| 864 + 861 | 480 | 1 | 0.62 | 2 (from 14:20) | 67 |
| 865 | 120 | 1 | 1 | 2.5 (from 13:20) | 39 |
| 881 | 60 | 1 | 2 | 2 (from 13:10) | 17 |
| 883 | 480 | 1 | 0.5 | 2 (from 14:20) | 30 |
| 884 | 120 | 1 | 2 | 2 (from 13:40) | 11 |
| MHD Polička 1 + 2 + 3 | 480 | 1 | 0.5 | 0.5 (from 13:00) | 30 |
| MHD Litomyšl | 360 | 1 | 0.67 | 1.5 (from 13:00) | 107 |
| 721852 | 480 | 1 | 0.25 | 0 (from 13:00) | 170 |

## Buses that change line

Every terminus was read: Navaznosti.txt "M" rows, arrivals of one line followed by departures of another, and the balance of arrivals and departures, 13:00-19:00 and over the day. Svitavy, Litomyšl, Moravská Třebová and Polička work as hubs: many lines arrive and leave within 15 minutes, so every pair has a steady wait. There a pair counts only if no other line fits as well.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 824 ⇄ 827 | Litomyšl, Polička | Over the whole day every 824 that arrives at Litomyšl is followed by an 827 (7:35/7:40, 13:40/13:45, 15:40/15:45, 17:25/17:45, 19:45/19:50) and every 824 that leaves follows an 827 (12:22/12:50, 14:47/14:50, 17:22/17:30). Same operator, same two ends. | Yes: 824 + 827 and 827 + 824, 1 bus each; with 827 Střítež 3 buses, as many as apart. |
| MHD Polička 1, 2, 3 | Polička | The 14 trips of the three lines never overlap: 1 even runs its 9:50 loop inside a 50-minute stop of 2 at Penny, and 2 goes on from there. One bus. | Yes: one line, 1 bus; apart 3. |
| 910 → 870 | Lanškroun | Navaznosti M: the 15:05, 16:05 and 18:05 from Svitavy run on to Moravská Třebová at 15:45, 16:45, 18:45. Back only in the morning (870 6:15 / 910 6:20). | No: 870 belongs to Orlickoústecko and has more stops (23-28 against 15), so the through line goes there; a sentence on the card of 910. |
| 913 → 910 | Lanškroun | 13:20/13:20, 14:20/14:20, 15:20/15:20 (five arrivals, three departures). No M row, although 910, 870 and 913 all have M rows for their other through buses; nothing the other way. | No. |
| 818 → 661222 | Choceň | 4 min every hour, but different operators (BusLine Pardubicko and IČO 15040500): a connection. | No. |
| 036 / 828 | Svitavy | Afternoon 036 → 828 at the railway station 15:54/16:15, 17:54/18:15, 18:54/19:15; the other way only 13:46/14:05. 828 alone fits as well (15:46/16:15, 17:46/18:15). 036 brings two buses more than it takes away 13-19: buses going home. | No: not regular. |
| 880 with 882, 881 or 860 | Moravská Třebová | 880 :41 then 860 :45, 881 :47-:50, 882 :48; before 880 :20 come 860 :15 and 882 :16. 882 fits best (its 28-minute loop fills the wait of 880; one line would need 2 buses instead of 3), but 860 fits as well. | No: plates would tell. |
| 801 / 818 | Litomyšl | 801 → 818 at 5 to 7 min seven times a day (13:50/13:55, 14:49/14:54, 16:49/16:55), 818 → 801 at 0 to 10 min (13:10, 14:10, 15:10, 16:10, 17:10). One line would need 3 buses instead of 4. 811, 816 and 901 fit the same minutes. | No: plates would tell. |
| 800 / 880 / 910 (805, 811) | Svitavy | All arrive :54-:58 and leave :03-:05. | No: every pair fits. |
| 827 / 840, 828 / 840, 839 / 827 | Polička | Waits of 10 to 20 min, each line turns on its own as well. | No. |
| 861 / 884 | Jevíčko | 14:25/14:30 and 14:45/14:48 once, 15:28/15:30 one way. | No: one trip. |
| 901 / 907 | Ústí nad Orlicí | 9 to 12 and 4 to 7 min, but the M rows of 907 send its buses on to 904. | No. |

## Line by line

### 036 Svitavy-Litomyšl-Vysoké Mýto-Holice-Hradec Králové

Hourly at :05 at both ends all day (whole day 10 of 12 exact each way); from Svitavy 13:05, 14:05, 15:05, 17:05, none at 16:05. Hourly kept at the real rate; the 16:05 slot is the one empty one and makes the Svitavy leg fail Step 4. The only passing pattern is every 120 (2 buses instead of 4): owner check.

- **036**, every 60, 4 buses, window 15:30-17:30
  - Svitavy, železniční stanice → Hradec Králové, Terminál HD: EMPTY; slots 16:05(-) 17:05, real 17:05; exact / within 3 / all 10 / 10 / 11; 108 min; typed 4
  - Hradec Králové, Terminál HD → Svitavy, železniční stanice: ok; slots 16:05 17:05, real 16:05 17:05; exact / within 3 / all 10 / 10 / 12; 109 min; typed 4

### 800 Svitavy-Moravská Třebová-Městečko Trnávka-Jevíčko

Jevíčko :50 is exact seven times a day (7:50 to 17:50); 14:48, 15:55 and 18:53 drift 2 to 5 min. Svitavy :05 exact ten times. The window holds 15:50 against the real 15:55, 5 min off, so the leg reads EMPTY; :53 would pass but hits one trip exactly instead of six, so the real minute stays (Step 4: exact minutes first). Biskupice obecní úřad, Flintor and Zálesí are served only by the 15:03 / 15:14 (and 7:13 / 7:26): own line every 480, 0-minute turn at Zálesí (lay 0, timetable only, a dead end).

- **800**, every 60, 3 buses, window 15:30-17:30
  - Jevíčko, náměstí → Svitavy, autobusové nádraží: EMPTY; slots 15:50(-) 16:50, real 15:55 16:50; exact / within 3 / all 6 / 11 / 13; 64 min; typed 49
  - Svitavy, autobusové nádraží → Jevíčko, náměstí: ok; slots 16:05 17:05, real 16:05 17:05; exact / within 3 / all 10 / 11 / 13; 64 min; typed 4
- **800 Biskupice**, every 480, 1 bus, window 15:30-17:30
  - Jevíčko, náměstí → Biskupice, Zálesí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 11 min; typed 362. Stands for the real 15:03
  - Biskupice, Zálesí → Jevíčko, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 13 min; typed 373. Stands for the real 15:14

### 801 Svitavy-Strakov-Litomyšl

Out of Svitavy clean at :12 from the railway station (14:12, 16:12, 17:12, 18:12). Out of Litomyšl no minute repeats: 13:10, 14:10, 14:35, 15:20, 15:35, 16:20, 17:15, 18:40 (8 in, 6 out 13-19). :20 hits 15:20 and 16:20 (and 4:20, 8:20) exactly; 17:20 is 5 min from the 17:15, so the leg reads EMPTY. :17 or :18 would pass with no exact trip. Hourly both ways, 2 buses; read at the bus station because some trips end there.

- **801**, every 60, 2 buses, window 15:30-17:30
  - Litomyšl, autobusové nádraží → Svitavy, železniční stanice: EMPTY; slots 16:20 17:20(-), real 15:35 16:20 17:15; exact / within 3 / all 3 / 3 / 15; 36 min; typed 19
  - Svitavy, železniční stanice → Litomyšl, autobusové nádraží: ok; slots 16:12 17:12, real 16:12 17:12; exact / within 3 / all 6 / 7 / 10; 35 min; typed 11

### 802 Svitavy-Hradec n.Svit.-Radiměř

3 trips each way 13-19, gaps of 85 to 130 min; one bus runs all six (15:39 / 15:43, 16:14 / 16:35, 17:07 / 17:08). Every 120 and 90 miss by 29 min or more. Exact every 480 with three slots, 1 bus. Running time 32 min out and 31 back: the road without the railway station stop, so the 16:35 makes the 17:08 as in reality.

- **802**, every 480, 1 bus, window 15:30-17:30
  - Radiměř, točna → Svitavy, autobusové nádraží: ok; slots 15:43 17:08, real 15:43 17:08; exact / within 3 / all 3 / 3 / 8; 31 min; typed 7 272 402
  - Svitavy, autobusové nádraží → Radiměř, točna: ok; slots 16:35, real 16:35; exact / within 3 / all 3 / 3 / 8; 32 min; typed 78 363 454

### 803 Svitavy-Kamenná Horka

13:05, 15:15, 17:35 and back 13:25, 15:35, 17:55: one bus, gaps 130 and 140 min. Every 120 fails at 17:15 in the window (20 min). Exact every 480, three slots.

- **803**, every 480, 1 bus, window 15:30-17:30
  - Svitavy, autobusové nádraží → Kamenná Horka, horní: ok; slots no slot, real none; exact / within 3 / all 3 / 3 / 4; 18 min; typed 34 244 374. Stands for the real 13:05, 15:15, 17:35
  - Kamenná Horka, horní → Svitavy, autobusové nádraží: ok; slots 15:35, real 15:35; exact / within 3 / all 3 / 3 / 4; 18 min; typed 54 264 394

### 804 Svitavy-Hradec n.Svit.-Vítějeves-Bohuňov

14:45, 17:14 and back 15:44, 18:14 (plus 12:49 back and 19:30 out): one bus. Exact every 480, two slots. Every 144 would also pass, within 8 min, but is no interval that reads well.

- **804**, every 480, 1 bus, window 15:30-17:30
  - Svitavy, autobusové nádraží → Bohuňov, náves: ok; slots 17:14, real 17:14; exact / within 3 / all 2 / 2 / 6; 41 min; typed 13 344
  - Bohuňov, náves → Svitavy, autobusové nádraží: ok; slots 15:44, real 15:44; exact / within 3 / all 2 / 2 / 6; 40 min; typed 73 403

### 805 Svitavy-Opatov-Česká Třebová

Svitavy 15:05, 17:05; Česká Třebová 14:10, 16:20, 18:15. Every 120 at 15:05 / 16:20 passes; 14:10 and 18:15 are 10 and 5 min off. Out by Třebovice (only the 12:05 and 15:05 stop there), so Třebovice is on a line. Path check: the 17:05 goes by Opatovec, which 808 serves.

- **805**, every 120, 1 bus, window 15:30-17:30
  - Svitavy, autobusové nádraží → Česká Třebová, Terminál Jana Pernera: ok; slots 17:05, real 17:05; exact / within 3 / all 2 / 2 / 5; 45 min; typed 4
  - Česká Třebová, Terminál Jana Pernera → Svitavy, autobusové nádraží: ok; slots 16:20, real 16:20; exact / within 3 / all 1 / 1 / 6; 40 min; typed 79

### 808 Svitavy-Dětřichov

4 out, 5 back 13-19, one bus turning at Dětřichov in 1 min. Hourly to 15:01, then 90 and 120 min gaps. Every 90 passes and gives the real number of trips. Passing check EACH WAY (13:35 / 14:01, 18:05 / 18:31): the same road at other minutes, no branch.

- **808**, every 90, 1 bus, window 15:30-17:30
  - Svitavy, autobusové nádraží → Dětřichov, Víska: ok; slots 16:08, real 16:08; exact / within 3 / all 1 / 2 / 8; 25 min; typed 7
  - Dětřichov, Víska → Svitavy, autobusové nádraží: ok; slots 16:34, real 16:34; exact / within 3 / all 1 / 2 / 8; 26 min; typed 33

### 809 Svitavy-Hradec n.Svit.-Radiměř-Rohozná-Svojanov

14:39, 16:19, 17:42 out; 15:27, 16:47, 18:37 back: two buses. Every 180 at 14:39 / 15:27 stands within 10 min of four of the six with one bus; every 120 needs 2 and is 20 to 40 min off on three. The line takes the Radiměř, obecní úřad road; the Banín stops are on 804.

- **809**, every 180, 1 bus, window 15:30-17:30
  - Svitavy, autobusové nádraží → Svojanov, rozcestí: ok; slots no slot, real 16:19; exact / within 3 / all 1 / 2 / 9; 43 min; typed 98. Stands for the real 14:39, 17:42
  - Svojanov, rozcestí → Svitavy, autobusové nádraží: ok; slots no slot, real 16:47; exact / within 3 / all 1 / 1 / 8; 40 min; typed 146. Stands for the real 15:27

### 811 Svitavy-Vendolí-Trstěnice-Litomyšl

The busiest two hours (14:10-16:10) hold the Čistá short trips, so the model hour is set to 16:00: Litomyšl 16:00, 17:00, Svitavy 16:20, 17:20, all exact. Vendolí, točna / dolní / kříž u bytovky are served only by the 15:15 and Trstěnice, škola only by the 14:20 and the 14:55, so every second bus takes those roads (the Plzeň 4 form) at no extra bus: hourly needs 3 either way.

- **811**, every 120, 3 buses, window 15:30-17:30
  - Svitavy, autobusové nádraží → Litomyšl, autobusové nádraží: ok; slots 16:20, real 16:20; exact / within 3 / all 3 / 4 / 7; 54 min; typed 79
  - Litomyšl, autobusové nádraží → Svitavy, autobusové nádraží: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 4; 48 min; typed 59
  - Svitavy, autobusové nádraží → Litomyšl, autobusové nádraží: ok; slots 17:20, real 17:20; exact / within 3 / all 1 / 1 / 5; 55 min; typed 19
  - Litomyšl, autobusové nádraží → Svitavy, autobusové nádraží: ok; slots 17:00, real 17:00; exact / within 3 / all 1 / 1 / 6; 52 min; typed 119

### 850 Svitavy-Hradec n.Svit.-Brněnec,Mor.Chrastová

Runs with 851 (three buses recorded on both): out as one, back as the other, two lines every 120 with one bus each. Read at Březová; the 13:30, 15:32 and 16:32 of 851 really end there.

- **851 + 850**, every 120, 1 bus, window 15:00-17:00
  - Svitavy, autobusové nádraží → Brněnec, Moravská Chrastová, pošta: FEWER; slots 15:32, real 15:10 15:32 16:32; exact / within 3 / all 1 / 2 / 10; 42 min; typed 31
  - Brněnec, Moravská Chrastová, pošta → Svitavy, autobusové nádraží: ok; slots 16:18, real 16:18; exact / within 3 / all 1 / 1 / 4; 39 min; typed 77
- **850 + 851**, every 120, 1 bus, window 15:00-17:00
  - Svitavy, autobusové nádraží → Brněnec, Moravská Chrastová, pošta: ok; slots 15:37, real 15:37; exact / within 3 / all 1 / 1 / 5; 37 min; typed 36
  - Brněnec, Moravská Chrastová, pošta → Svitavy, autobusové nádraží: ok; slots 16:55, real 16:55; exact / within 3 / all 1 / 1 / 6; 40 min; typed 114

### 851 Svitavy-Hradec n.Svit.-Pohledy-Březová n.Svit.-Brněnec,Mor.Chrastová

On the card of 850.


### 852 Březová n.Svit.-Brněnec-Chrastavec-Študlov

14:45, 15:45, 18:30 out, 15:00, 16:10 back. Every 180 at 15:45 / 16:10 passes and its other slots are 15 to 25 min from real trips.

- **852**, every 180, 1 bus, window 15:30-17:30
  - Brněnec, Moravská Chrastová, pošta → Študlov, točna: ok; slots 15:45, real 15:45; exact / within 3 / all 1 / 1 / 6; 13 min; typed 164
  - Študlov, točna → Brněnec, Moravská Chrastová, pošta: ok; slots 16:10, real 16:10; exact / within 3 / all 1 / 1 / 5; 13 min; typed 9

### 853 Březová n.Svit.-Brněnec-Bělá n.Svit.-Lavičné-Banín-Vítějeves-Svojanov-Bohuňov

4 out, 2 back 13-19. Bělá prodejna, dolní and Amerika have no other line. Exact every 480 (14:40, 17:30 / 15:50, 12:45) with one bus; every 120 from the 14:40 misses the 16:20 by 20 min.

- **853**, every 480, 1 bus, window 15:30-17:30
  - Březová nad Svitavou, náměstí → Bohuňov, náves: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 4; 48 min; typed 29 339. Stands for the real 14:40, 17:30
  - Bohuňov, náves → Březová nad Svitavou, náměstí: ok; slots 15:50, real 15:50; exact / within 3 / all 2 / 2 / 3; 33 min; typed 224 409

### 880 Svitavy-Koclířov-Moravská Třebová

Hourly :03 / :20, joined with the Borušov loop 882: in :41, loop :48 to :16, out :20, in all four afternoon rounds. Two buses instead of three. Svitavy has no 17:03, so that slot is empty; hourly kept.

- **880 + 882**, every 60, 2 buses, window 15:30-17:30
  - Svitavy, autobusové nádraží → Moravská Třebová, autobusové nádraží: EMPTY; slots 16:03 17:03(-), real 16:03; exact / within 3 / all 9 / 10 / 12; 38 min; typed 2
  - Moravská Třebová, autobusové nádraží → Moravská Třebová, autobusové nádraží: ok; slots 15:48 16:48, real 15:48 16:48; exact / within 3 / all 4 / 4 / 8; 28 min; typed 47
  - Moravská Třebová, autobusové nádraží → Svitavy, autobusové nádraží: ok; slots 16:20 17:20, real 16:20 17:20; exact / within 3 / all 6 / 8 / 12; 38 min; typed 19

### 910 Svitavy-Opatov-Damníkov-Lanškroun

Split by road (Step 5). By Rudoltice 4 out and 3 back 13-19, by Luková 2 and 2. Model hour 14:30, inside the busiest two hours (13:20-15:20). At the usual window (15:30-17:30) the Rudoltice line would have no real bus back from Lanškroun at 17:20. Rudoltice at 16:05 / 15:20 and Luková at 15:35 / 14:30, each every 120 with one bus. The 15:35 ends at Anenská Studánka (read there); the 13:35 runs the whole road.

- **910**, every 120, 1 bus, window 14:00-16:00
  - Svitavy, autobusové nádraží → Lanškroun, autobusové nádraží: ok; slots 14:05, real 14:05 15:05; exact / within 3 / all 4 / 4 / 6; 35 min; typed 64
  - Lanškroun, autobusové nádraží → Svitavy, autobusové nádraží: ok; slots 15:20, real 14:20 15:20; exact / within 3 / all 3 / 3 / 5; 35 min; typed 19
- **910 Luková**, every 120, 1 bus, window 14:00-16:00
  - Svitavy, autobusové nádraží → Lanškroun, autobusové nádraží: ok; slots 15:35, real 15:35; exact / within 3 / all 2 / 2 / 5; 45 min; typed 34
  - Lanškroun, autobusové nádraží → Svitavy, autobusové nádraží: ok; slots 14:30, real 14:30; exact / within 3 / all 3 / 3 / 4; 55 min; typed 89

### 814 Litomyšl-Vysoké Mýto-Holice-Pardubice

One afternoon trip to Pardubice and two back: every 480 at 14:25 / 17:18, 1 bus (the 15:53 would need a second). The Holice short trips are exact every 480 (13:48, 18:48 / 17:50, 12:45) with one bus.

- **814**, every 480, 1 bus, window 15:30-17:30
  - Litomyšl, autobusové nádraží → Pardubice, Hlavní nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 88 min; typed 324. Stands for the real 14:25
  - Pardubice, Hlavní nádraží → Litomyšl, autobusové nádraží: ok; slots 17:18, real 15:53 17:18; exact / within 3 / all 2 / 2 / 3; 77 min; typed 17
- **814 Holice**, every 480, 1 bus, window 15:30-17:30
  - Vysoké Mýto, autobusové nádraží → Holice, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 4; 27 min; typed 49 224. Stands for the real 4:45, 12:45, 17:50
  - Holice, autobusové nádraží → Vysoké Mýto, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 5; 26 min; typed 107 287. Stands for the real 13:48, 18:48

### 816 Litomyšl-Proseč-Skuteč,Žďárec u Sk.

10 out and 9 back 13-19 at no fixed minute. Proseč :35 is exact at 13:35, 16:35, 17:35, 18:35 and 19:35; Litomyšl :50 at 15:50 and 18:50. Both 816 legs read EMPTY because one window slot each is 5 min off (15:35 / 15:40, 16:50 / 16:55); :38 and :53 would pass with no exact trip. Desná: 7 pass it outbound and 3 inbound 13-19, so it is a line of its own, every 120, out by Desná to Poříčí and back by Jiříkov and Václavky (only this line). Its window is the hour it stands for; FEWER is the Proseč buses that also pass Desná. Passing check EACH WAY: the same roads at other minutes.

- **816**, every 60, 2 buses, window 15:30-17:30
  - Litomyšl, autobusové nádraží → Proseč, náměstí: EMPTY; slots 15:50 16:50(-), real 15:50 16:55; exact / within 3 / all 2 / 2 / 14; 35 min; typed 49
  - Proseč, náměstí → Litomyšl, autobusové nádraží: EMPTY; slots 15:35(-) 16:35, real 15:40 16:35; exact / within 3 / all 8 / 9 / 13; 36 min; typed 34
- **816 Desná**, every 120, 1 bus, window 14:30-16:30
  - Litomyšl, autobusové nádraží → Poříčí u Litomyšle: FEWER; slots 15:23, real 15:00 15:23 16:20; exact / within 3 / all 1 / 1 / 11; 22 min; typed 22
  - Poříčí u Litomyšle → Litomyšl, autobusové nádraží: ok; slots 15:53, real 15:53; exact / within 3 / all 1 / 1 / 2; 32 min; typed 52

### 818 Litomyšl-České Heřmanice-Choceň

Hourly :55 / :36, passes. Choceň, kino (17:32, 18:31) would cost a third bus, because the 18:31 leaves before the hourly bus can be there, and six lines of other okresy (903, 926, 940, 943, 615, 222) serve it 13:00-19:00: coverage exception.

- **818**, every 60, 2 buses, window 15:30-17:30
  - Litomyšl, autobusové nádraží → Choceň, železniční stanice: ok; slots 15:55 16:55, real 15:54 16:55; exact / within 3 / all 5 / 7 / 10; 35 min; typed 54
  - Choceň, železniční stanice → Litomyšl, autobusové nádraží: ok; slots 15:36 16:36, real 15:36 16:36; exact / within 3 / all 6 / 7 / 11; 34 min; typed 35

### 819 Litomyšl-Morašice-Nové Hrady

Two buses, seen in the minutes: Litomyšl 14:25 and 16:25 come back as 15:25 and 17:20 by Makov, Haberka; 15:20 and 17:20 come back as 16:32 by Vidlatá Seč. Two Simutrans lines every 120, one bus each; all slots in the window exact. The 15:20 goes by Újezdec and the 17:20 by Suchá Lhota; the line takes both (67 min) and still turns in time.

- **819**, every 120, 1 bus, window 15:30-17:30
  - Litomyšl, autobusové nádraží → Nové Hrady, náměstí: ok; slots 17:20, real 17:20; exact / within 3 / all 3 / 3 / 5; 67 min; typed 19
  - Nové Hrady, náměstí → Litomyšl, autobusové nádraží: ok; slots 16:32, real 16:32; exact / within 3 / all 2 / 2 / 5; 44 min; typed 91
- **819 Haberka**, every 120, 1 bus, window 15:30-17:30
  - Litomyšl, autobusové nádraží → Nové Hrady, náměstí: ok; slots 16:25, real 16:25; exact / within 3 / all 2 / 2 / 6; 49 min; typed 84
  - Nové Hrady, náměstí → Litomyšl, autobusové nádraží: ok; slots 17:20, real 17:20; exact / within 3 / all 1 / 1 / 4; 28 min; typed 19

### 901 Litomyšl-Sloupnice-Ústí n.Orl.

Read from the detour timetable, valid 13 Dec 2026 - 31 May 2027 (it wins over the regular one by the version rule, and 5 months is long). Ústí :28, Litomyšl :41, within 4 min all afternoon. The 17:25 ends at Sloupnice (read there). Vlčkov 13:45 / 14:00 and 15:45 / 16:00 exact every 120, 0-minute turn (lay 0, timetable only, a dead end).

- **901**, every 60, 3 buses, window 15:30-17:30
  - Ústí nad Orlicí, autobusové nádraží → Litomyšl, autobusové nádraží: ok; slots 16:28 17:28, real 16:31 17:25; exact / within 3 / all 4 / 9 / 11; 52 min; typed 27
  - Litomyšl, autobusové nádraží → Ústí nad Orlicí, autobusové nádraží: ok; slots 15:41 16:41, real 15:41 16:40; exact / within 3 / all 2 / 6 / 12; 53 min; typed 40
- **901 Vlčkov**, every 120, 1 bus, window 15:30-17:30
  - Litomyšl, autobusové nádraží → Vlčkov: ok; slots 15:45, real 15:45; exact / within 3 / all 2 / 2 / 3; 15 min; typed 44
  - Vlčkov → Litomyšl, autobusové nádraží: ok; slots 16:00, real 16:00; exact / within 3 / all 2 / 2 / 3; 15 min; typed 59

### 921 Vysoké Mýto-Cerekvice n.Loučnou-Litomyšl

Split by road. By Řídký 3 out of Litomyšl and 1 back 13-19, every 120 at 16:18 / 17:18. By Nová Sídla 3 each way at 135-min gaps: exact every 480 (15:10, 17:25 / 15:55, 19:05), one bus. Horky and Tržek are on the 15:55, Morašice on the 15:10. Passing check EACH WAY: the same roads at other minutes.

- **921**, every 120, 1 bus, window 15:30-17:30
  - Vysoké Mýto, autobusové nádraží → Litomyšl, autobusové nádraží: ok; slots 17:18, real 17:18; exact / within 3 / all 1 / 1 / 4; 28 min; typed 17
  - Litomyšl, autobusové nádraží → Vysoké Mýto, autobusové nádraží: ok; slots 16:18, real 16:18; exact / within 3 / all 1 / 1 / 6; 31 min; typed 77
- **921 Nová Sídla**, every 480, 1 bus, window 15:30-17:30
  - Vysoké Mýto, autobusové nádraží → Litomyšl, autobusové nádraží: ok; slots 15:55, real 15:55; exact / within 3 / all 2 / 2 / 8; 45 min; typed 124 414
  - Litomyšl, autobusové nádraží → Vysoké Mýto, autobusové nádraží: ok; slots 17:25, real 17:25; exact / within 3 / all 2 / 2 / 7; 41 min; typed 24 369

### 824 Polička-Sebranice-Poříčí u Litomyšle-Dolní Újezd-Litomyšl

Through line with 827 (see Buses that change line): out as 824, back as 827, one bus, every 240. The 14:50 goes by Lubná and Desná and the 16:45 by Krásnoves (only there), so each is its own entry; back 15:45 and 17:45 by Flídr. All four exact.

- **824 + 827**, every 240, 1 bus, window 14:50-16:50
  - Polička, autobusová stanice → Litomyšl, autobusové nádraží: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 4; 50 min; typed 109
  - Litomyšl, autobusové nádraží → Polička, autobusová stanice: ok; slots 15:45, real 15:45; exact / within 3 / all 1 / 1 / 6; 35 min; typed 164
  - Polička, autobusová stanice → Litomyšl, autobusové nádraží: ok; slots 16:45, real 16:45; exact / within 3 / all 1 / 1 / 2; 40 min; typed 224
  - Litomyšl, autobusové nádraží → Polička, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 3 / 3 / 8; 40 min; typed 44. Stands for the real 9:45, 13:45, 17:45

### 825 Polička-Litomyšl

:35 / :03 exact at 13:35, 14:35, 15:35, 14:03, 15:03; model hour 14:20 (its busiest two hours). One bus turns in 60 min.

- **825**, every 60, 1 bus, window 13:50-15:50
  - Polička, autobusová stanice → Litomyšl, autobusové nádraží: ok; slots 14:35 15:35, real 13:55 14:35 15:35; exact / within 3 / all 5 / 5 / 7; 21 min; typed 34
  - Litomyšl, autobusové nádraží → Polička, autobusová stanice: ok; slots 14:03 15:03, real 14:03 15:03; exact / within 3 / all 4 / 4 / 6; 21 min; typed 2

### 827 Polička-Sebranice-Litomyšl

Through line with 824: out as 827 at 15:45, back as 824 at 14:50, every 120, one bus. The Střítež road (one stop only there) is its own line every 240, Polička 16:35 and Litomyšl 14:45, with the window 14:40-16:40 that holds both.

- **827 + 824**, every 120, 1 bus, window 14:00-16:00
  - Polička, autobusová stanice → Litomyšl, autobusové nádraží: ok; slots 15:45, real 14:05 15:45; exact / within 3 / all 1 / 1 / 7; 37 min; typed 44
  - Litomyšl, autobusové nádraží → Polička, autobusová stanice: ok; slots 14:50, real 14:50; exact / within 3 / all 3 / 3 / 6; 53 min; typed 109
- **827 Střítež**, every 240, 1 bus, window 14:40-16:40
  - Polička, autobusová stanice → Litomyšl, autobusové nádraží: ok; slots 16:35, real 16:35; exact / within 3 / all 2 / 2 / 5; 47 min; typed 214
  - Litomyšl, autobusové nádraží → Polička, autobusová stanice: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 5; 40 min; typed 104

### 828 Polička-Svitavy

Model hour 14:10: Polička :10 / :40, Svitavy :20 / :55, all exact. As one line 3 buses, as two lines 4. Three trips each way run on to or from the Svitavy railway station at a repeating minute (13:10, 15:10, 17:10; 14:15, 16:15, 18:15): the Pomezí buses go there, at no extra bus.

- **828**, every 60, 3 buses, window 13:40-15:40
  - Polička, autobusová stanice → Svitavy, železniční stanice: ok; slots 14:10 15:10, real 14:10 15:10; exact / within 3 / all 8 / 8 / 9; 36 min; typed 9
  - Svitavy, autobusové nádraží → Polička, autobusová stanice: ok; slots 13:55 14:55, real 13:55 14:55; exact / within 3 / all 3 / 3 / 9; 21 min; typed 54
  - Polička, autobusová stanice → Svitavy, železniční stanice: ok; slots 13:40 14:40, real 13:40 14:40; exact / within 3 / all 4 / 4 / 6; 27 min; typed 39
  - Svitavy, železniční stanice → Polička, autobusová stanice: ok; slots 14:15 15:15, real 14:15 15:15; exact / within 3 / all 6 / 6 / 8; 33 min; typed 14

### 830 Polička-Proseč-Chrast-Chrudim-Pardubice-Hradec Králové

One afternoon trip, Hradec Králové 13:25. Every 480 with an untimed return, 1 bus; timing the return at its real 4:40 would need 2.

- **830**, every 480, 1 bus, window 15:30-17:30
  - Hradec Králové, Terminál HD → Polička, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 169 min; typed 264. Stands for the real 13:25
  - Polička, autobusová stanice → Hradec Králové, Terminál HD: not timed

### 833 Polička-Sádek-Telecí

Every 120, all four afternoon trips exact.

- **833**, every 120, 1 bus, window 15:30-17:30
  - Polička, autobusová stanice → Telecí, Lukásova lípa: ok; slots 15:37, real 15:37; exact / within 3 / all 3 / 3 / 4; 22 min; typed 36
  - Telecí, Lukásova lípa → Polička, autobusová stanice: ok; slots 16:00, real 16:00; exact / within 3 / all 3 / 3 / 4; 20 min; typed 59

### 834 Polička-Jedlová-Bystré-Svojanov-Bohuňov

Polička 12:40, 14:40, 16:40 exact every 120; Bohuňov 15:45. One bus as in reality (15:42 / 15:45).

- **834**, every 120, 1 bus, window 15:30-17:30
  - Polička, autobusová stanice → Bohuňov, náves: ok; slots 16:40, real 16:40; exact / within 3 / all 3 / 3 / 6; 62 min; typed 99
  - Bohuňov, náves → Polička, autobusová stanice: ok; slots 15:45, real 15:45; exact / within 3 / all 1 / 1 / 5; 50 min; typed 44

### 835 Polička-Korouhev-Nedvězí-Bystré

Model hour 13:30 (its busiest two hours). Every 90: 13:23, 14:53, 14:23 exact, one bus. The 16:53 ends at Nedvězí.

- **835**, every 90, 1 bus, window 13:00-15:00
  - Polička, autobusová stanice → Bystré, městský úřad: ok; slots 13:23 14:53, real 13:23 14:53; exact / within 3 / all 2 / 2 / 4; 27 min; typed 22
  - Bystré, městský úřad → Polička, autobusová stanice: ok; slots 14:23, real 13:08 14:23; exact / within 3 / all 1 / 1 / 5; 24 min; typed 82

### 839 Polička-Stašov-Rohozná-Svojanov-Bohuňov

3 out, 4 back 13-19. Every 120 at 16:45 / 15:40 passes with one bus; hourly fails at Rohozná. The one Bohuňov trip each way is off the pattern, its stops are on 834, 853 and 809.

- **839**, every 120, 1 bus, window 15:30-17:30
  - Polička, autobusová stanice → Rohozná, škola: ok; slots 16:45, real 15:45 16:45; exact / within 3 / all 2 / 2 / 9; 33 min; typed 104
  - Rohozná, škola → Polička, autobusová stanice: ok; slots 15:40, real 15:40 17:15; exact / within 3 / all 1 / 1 / 8; 24 min; typed 39

### 840 Polička-Jedlová-Bystré-Hartmanice-Olešnice

Polička :35, exact six times 13-20. Back read at Bystré (13:07, 15:14, 16:07, 17:04, 18:04). The line runs to Olešnice every hour; two of five real trips turn at Bystré and one at Trpín. Same 2 buses. The village of Kněževes is only on the 14:44, so the way back goes through it.

- **840**, every 60, 2 buses, window 15:30-17:30
  - Polička, autobusová stanice → Olešnice, náměstí: ok; slots 15:35 16:35, real 15:35 16:35; exact / within 3 / all 9 / 9 / 11; 44 min; typed 34
  - Olešnice, náměstí → Polička, autobusová stanice: ok; slots 15:44 16:44, real 15:44 16:41; exact / within 3 / all 2 / 9 / 11; 42 min; typed 43

### 141 Svratka-Březiny-Telecí-Polička

Moved here from Žďársko (73 % of its stops are in okres Svitavy). Every 120, 14:37 / 16:37 and 12:29 / 16:29 exact, two buses. Krásné only out, as the 14:37 and 16:37 run.

- **141**, every 120, 2 buses, window 15:30-17:30
  - Polička, autobusová stanice → Svratka, autobusová stanice: ok; slots 16:37, real 16:37; exact / within 3 / all 3 / 6 / 7; 56 min; typed 96
  - Svratka, autobusová stanice → Polička, autobusová stanice: ok; slots 16:29, real 16:29; exact / within 3 / all 4 / 5 / 6; 50 min; typed 88

### 861 Moravská Třebová-Křenov-Velké Opatovice-Jevíčko

Jevíčko :48, Moravská Třebová :35, all window slots exact. Slatina, důl Anna, the dam and Velké Opatovice each have only this line, so every second bus takes each road: two lines every 120, one bus each. Path check: the real 16:48 goes by the dam, the line at that minute by Velké Opatovice.

- **861 Velké Opatovice**, every 120, 1 bus, window 15:30-17:30
  - Moravská Třebová, autobusové nádraží → Jevíčko, náměstí: ok; slots 15:35, real 15:35; exact / within 3 / all 2 / 2 / 5; 48 min; typed 34
  - Jevíčko, náměstí → Moravská Třebová, autobusové nádraží: ok; slots 16:48, real 16:48; exact / within 3 / all 5 / 6 / 7; 40 min; typed 107
- **861 přehrada**, every 120, 1 bus, window 15:30-17:30
  - Moravská Třebová, autobusové nádraží → Jevíčko, náměstí: ok; slots 16:35, real 16:35; exact / within 3 / all 2 / 2 / 6; 40 min; typed 94
  - Jevíčko, náměstí → Moravská Třebová, autobusové nádraží: ok; slots 15:48, real 15:48; exact / within 3 / all 2 / 2 / 4; 37 min; typed 47

### 862 Jevíčko-Chornice-Kladky

3 out, 1 back 13-19 (19:10 next): no plates exist. Every 240 at the inbound rate, 15:20 / 16:00 exact.

- **862**, every 240, 1 bus, window 15:30-17:30
  - Jevíčko, náměstí → Kladky, ZŠ: ok; slots no slot, real 17:15; exact / within 3 / all 1 / 1 / 5; 34 min; typed 139. Stands for the real 15:20
  - Kladky, ZŠ → Jevíčko, náměstí: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 4; 30 min; typed 179

### 864 Jevíčko-Městečko Trnávka-Křenov-Březová n.Svit.

Brněnec 17:00 and Městečko Trnávka 16:15 exact every 120, one bus. Želivsko, Petrůvka and the Chornice station are only on the Jevíčko trips: own line every 480 at 13:35 / 14:47, with its own window. The Jevíčko bus also does the 15:55 through to Jevíčko as 861 from Křenov (M row), and goes back empty.

- **864**, every 120, 1 bus, window 15:30-17:30
  - Brněnec, Moravská Chrastová, pošta → Městečko Trnávka, kulturní dům: ok; slots 17:00, real 17:00; exact / within 3 / all 1 / 1 / 2; 33 min; typed 119
  - Městečko Trnávka, kulturní dům → Brněnec, Moravská Chrastová, pošta: ok; slots 16:15, real 16:15; exact / within 3 / all 1 / 1 / 2; 38 min; typed 74
- **864 + 861**, every 480, 1 bus, window 13:00-17:00
  - Brněnec, Moravská Chrastová, pošta → Jevíčko, náměstí: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 1 / 2; 67 min; typed 274
  - Jevíčko, náměstí → Brněnec, Moravská Chrastová, pošta: ok; slots 14:47, real 14:47; exact / within 3 / all 1 / 1 / 1; 63 min; typed 346
  - Brněnec, Moravská Chrastová, pošta → Křenov, pošta: FEWER; slots 15:55, real 13:35 15:20 15:55; exact / within 3 / all 1 / 1 / 5; 18 min; typed 414
  - Křenov, pošta → Jevíčko, náměstí: not timed
  - Jevíčko, náměstí → Brněnec, Moravská Chrastová, pošta: not timed

### 865 Vranová Lhota-Bezděčí u Trnávky-Městečko Trnávka

The busiest two hours are the Stará Roveň shuttles (13:30 / 13:46), whose stops the line serves, so the model hour is 16:00: 17:15 / 16:21 exact every 120.

- **865**, every 120, 1 bus, window 15:30-17:30
  - Městečko Trnávka, kulturní dům → Vranová Lhota, obecní úřad: ok; slots 17:15, real 17:15; exact / within 3 / all 3 / 4 / 7; 39 min; typed 14
  - Vranová Lhota, obecní úřad → Městečko Trnávka, kulturní dům: ok; slots 16:21, real 16:21; exact / within 3 / all 1 / 2 / 6; 21 min; typed 80

### 881 Moravská Třebová-Kunčina,Nová Ves

Moravská Třebová :50, Nová Ves :08; no 17:08 at Nová Ves, so that slot is empty. Hourly with one bus either way.

- **881**, every 60, 1 bus, window 15:30-17:30
  - Moravská Třebová, autobusové nádraží → Kunčina, Nová Ves, točna: ok; slots 15:50 16:50, real 15:50 16:50; exact / within 3 / all 3 / 5 / 10; 17 min; typed 49
  - Kunčina, Nová Ves, točna → Moravská Třebová, autobusové nádraží: EMPTY; slots 16:08 17:08(-), real 16:08; exact / within 3 / all 2 / 4 / 9; 16 min; typed 7

### 882 Moravská Třebová-Staré Město-Borušov-Moravská Třebová

On the card of 880.


### 883 Moravská Třebová-Gruna-Rozstání-Malíkov-Městečko Trnávka

14:35, 15:50 out, 13:35, 15:15 back, exact every 480 with one bus. The 15:50 ends at Malíkov (read there). Every 120 misses the 15:50 by 45 min.

- **883**, every 480, 1 bus, window 15:30-17:30
  - Moravská Třebová, autobusové nádraží → Městečko Trnávka, kulturní dům: ok; slots 15:50, real 15:50; exact / within 3 / all 2 / 2 / 7; 30 min; typed 334 409
  - Městečko Trnávka, kulturní dům → Moravská Třebová, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 4; 30 min; typed 274 374. Stands for the real 13:35, 15:15

### 884 Jevíčko-Jevíčko,Zadní Arnoštov

The bus alternates: 14:30 to the sanatorium, 15:30 to Zadní Arnoštov. One line every 120 with Jevíčko twice, all exact. 0-minute turn at Zadní Arnoštov (lay 0, timetable only, a dead end).

- **884**, every 120, 1 bus, window 14:30-16:30
  - Jevíčko, náměstí → Jevíčko, léčebna: ok; slots 14:30, real 14:30; exact / within 3 / all 2 / 2 / 6; 5 min; typed 89
  - Jevíčko, léčebna → Jevíčko, náměstí: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 6; 5 min; typed 99
  - Jevíčko, náměstí → Jevíčko, Zadní Arnoštov: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 3; 8 min; typed 29
  - Jevíčko, Zadní Arnoštov → Jevíčko, náměstí: ok; slots 15:38, real 15:38; exact / within 3 / all 1 / 1 / 3; 11 min; typed 37

### MHD Polička 1 MHD Polička:aut.st.-sídliště-Střítež-aut.st.

One bus runs all three town lines (see Buses that change line): one Simutrans line every 480 with the four afternoon loops 13:10 (1), 13:45 (2), 15:05 (3) and 15:30 (1), all exact.

- **MHD Polička 1 + 2 + 3**, every 480, 1 bus, window 13:00-16:00
  - Polička, autobusová stanice → Polička, autobusová stanice: ok; slots 13:10, real 13:10; exact / within 3 / all 1 / 1 / 1; 20 min; typed 249
  - Polička, autobusová stanice → Polička, autobusová stanice: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 4; 30 min; typed 284
  - Polička, autobusová stanice → Polička, autobusová stanice: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 2; 20 min; typed 364
  - Polička, autobusová stanice → Polička, autobusová stanice: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 3; 20 min; typed 389

### MHD Polička 2 MHD Polička: aut.st.-sídliště-JIP-prodejna-Penzion-aut.st.

On the line of 685001.


### MHD Polička 3 MHD Polička:aut.st.-Penzion-přehrada-Modřec-aut.st.

On the line of 685001.


### MHD Litomyšl Autobusové nádraží-Zámek-Trstěnická-Poliklinika-Nedošín-Smetanovo nám.-Autobusové nádraží

One bus runs 12:15 - 17:32 almost without a stop. Its sequence is one circuit with four timed entries; 360 min is the shortest interval that holds it besides the odd 288 without the first ring. The stops of the 12:15, 15:25 and 16:30 legs are written out by hand, because the trips pass the bus station on the way.

- **MHD Litomyšl**, every 360, 1 bus, window 15:30-17:30
  - Litomyšl, autobusové nádraží → Litomyšl, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 5; 107 min; typed 314. Stands for the real 12:15
  - Litomyšl, autobusové nádraží → Litomyšl, Pazucha: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 69 min; typed 74. Stands for the real 14:15
  - Litomyšl, Pazucha → Litomyšl, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 45 min; typed 144. Stands for the real 15:25
  - Litomyšl, autobusové nádraží → Litomyšl, autobusové nádraží: ok; slots 16:30, real 16:30; exact / within 3 / all 1 / 1 / 4; 62 min; typed 209

### 721852 Veselí nad Moravou - Zlín - Olomouc - Hradec Králové - Praha

Every trip of this version runs Olomouc - Hradec Králové; on 15 Dec 7:35 and 11:40. Every 480, one coach, window 7:00-13:00 because no trip starts in the afternoon.

- **721852**, every 480, 1 bus, window 7:00-13:00
  - Olomouc, Tržnice plocha → Hradec Králové, Terminál HD: ok; slots 7:35, real 7:35; exact / within 3 / all 1 / 1 / 1; 165 min; typed 394
  - Hradec Králové, Terminál HD → Olomouc, Tržnice plocha: ok; slots 11:40, real 11:40; exact / within 3 / all 1 / 1 / 1; 170 min; typed 159

## Found in the data

- 901 has two versions from 13 Dec: the detour (to 31 May 2027) is used, the regular one is not. On the detour Nedošín, Rybářství and Teroz and Kornice lose 901 but have other lines; Kornice, Končiny has none.
- 721852: nothing in this version runs to Veselí nad Moravou, Zlín or Praha.
- 680075 Polička - Praha (Fridays and weekends) and 680885 Moravská Třebová - Mohelnice (Sundays) do not run on 15 Dec and are not in the scope.

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Plates: there is no vehicle source yet. The pairs 880 / 882 and 801 / 818 are the two to check first.
- Guaranteed connections and timed hubs; stands.
- The sheet page: 04_roster and 06_render were not run.

# Method check, Vsetínsko · Valašsko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. 79 licences of 56 lines (scope.json), each read from its version valid on the day; the trip counts equal scope.json. Three lines run detour versions valid 13 Dec 2026 - 12 Jun 2027 (101, 100, 502), chosen by the version rule (latest valid-from, then shortest validity) and modelled as they run. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 49 lines as 62 Simutrans lines, 91 buses. Not modelled (listed on the sheet): 627, 652, 940831, 945608, 945609, 945611, 946008.
- 160 timed legs: 154 pass Step 4, 6 do not; each is explained under its line.
- Coverage: 569 stops served 13:00-19:00, 559 on a line; exception: Bratřejov, Obecní úřad, Bratřejov, točna, Vsetín, průmyslová zóna II, Valašské Meziříčí, Škola Křižná, Vlčková, zast., Vlčková, most, Vlčková, točna, Jarcová, obecní úřad, Valašská Bystřice, Žáry, Valašská Bystřice, u Mičků.
- branch_check: one SLOT-BRANCH flag (650 Koryčanské paseky: the 17:20 ends at u náměstí, read at 1.máje). path_check: MHD 3 15:15 (by Palackého), 650 Koryčanské paseky 17:17, 651 17:00 (by Veselá), 979 16:35 (by Bacov); each named on its card. passing_check: EACH WAY on 101, MHD 1, MHD 3, 651, 631, 626, 653, 110, 650, 140, 632, 979, 640, all the same roads at other minutes, or a listed variant whose stops are on other lines; explained under each line. Step 4: FEWER on the one-bus circuits (MHD 6, MHD 7, 625 + 632, 649), which repeat one real sequence while the line has other trips between the same points.
- The longest stop list has 144 entries (the limit is 255).

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 601 Jasenice | 60 | 1 | 2 | 4.5 (from 14:10) | 23 |
| 601 Červenka | 60 | 1 | 2 | 4.5 (from 14:10) | 25 |
| 602 | 30 | 1 | 4 | 4 (from 14:10) | 12 |
| 603 | 60 | 1 | 2 | 2.5 (from 14:00) | 25 |
| 604 | 60 | 1 | 2 | 2 (from 14:10) | 18 |
| 606 | 30 | 1 | 2 | 2.5 (from 14:30) | 24 |
| 607 | 30 | 1 | 4 | 4.5 (from 14:40) | 9 |
| MHD 1 Krhová | 60 | 1 | 2 | 5 (from 14:10) | 15 |
| MHD 3 | 80 | 2 | 3 | 5 (from 13:20) | 32 |
| MHD 5 | 60 | 1 | 2 | 1.5 (from 13:00) | 19 |
| MHD 6 | 360 | 1 | 1.83 | 3 (from 14:50) | 42 |
| MHD 7 | 240 | 1 | 1.5 | 1.5 (from 13:00) | 53 |
| MHD 10 | 144 | 1 | 1.67 | 2 (from 14:00) | 33 |
| 650 Dolní Paseky | 72 | 1 | 1.67 | 4 (from 13:00) | 24 |
| 650 Koryčanské paseky | 60 | 1 | 2 | 4 (from 13:00) | 12 |
| 651 | 60 | 1 | 2 | 5.5 (from 14:10) | 23 |
| 653 | 120 | 1 | 0.5 | 4.5 (from 13:00) | 39 |
| 653 lesní závod | 480 | 1 | 0.25 | 4.5 (from 13:00) | 15 |
| 654 | 60 | 1 | 1 | 1.5 (from 13:40) | 35 |
| 661 | 60 | 2 | 2 | 2 (from 13:00) | 44 |
| 662 Pustevny | 60 | 2 | 2 | 4.5 (from 14:10) | 44 |
| 662 Kněhyně | 60 | 1 | 2 | 4.5 (from 14:10) | 28 |
| 663 | 240 | 1 | 0.5 | 1.5 (from 13:30) | 52 |
| 979 | 480 | 2 | 1.75 | 4.5 (from 13:40) | 32 |
| 979 Bílá | 480 | 1 | 0.25 | 4.5 (from 13:40) | 58 |
| 626 | 120 | 2 | 3 | 4 (from 13:20) | 25 |
| 621 | 120 | 2 | 1 | 2 (from 13:00) | 60 |
| 120 | 30 | 9 | 4 | 5.5 (from 13:30) | 118 |
| 620 | 30 | 5 | 4 | 6 (from 14:10) | 57 |
| 622 | 60 | 1 | 2 | 2.5 (from 15:00) | 20 |
| 623 | 120 | 1 | 3 | 3 (from 13:00) | 26 |
| 624 | 60 | 1 | 2 | 2 (from 15:00) | 9 |
| 625 + 632 | 240 | 1 | 1.5 | 1.5 (from 13:00) | 31 |
| 628 | 30 | 1 | 4 | 5 (from 13:40) | 12 |
| 630 | 60 | 2 | 2 | 3 (from 13:50) | 37 |
| 631 | 120 | 2 | 1 | 5 (from 13:30) | 51 |
| 631 Lázy | 120 | 1 | 1 | 5 (from 13:30) | 12 |
| 632 | 120 | 2 | 1 | 3.5 (from 13:00) | 40 |
| 633 | 120 | 1 | 2 | 3 (from 13:00) | 16 |
| 633 Lešná | 120 | 1 | 1 | 3 (from 13:00) | 28 |
| 101 Valašská Senice | 120 | 1 | 1 | 6 (from 13:10) | 55 |
| 101 Střelná | 60 | 2 | 2 | 6 (from 13:10) | 38 |
| 110 Zlín | 120 | 2 | 1 | 3 (from 13:00) | 65 |
| 110 Vizovice | 120 | 2 | 1 | 3 (from 13:00) | 48 |
| 110 Pozděchov | 480 | 1 | 0.25 | 3 (from 13:00) | 30 |
| 140 | 60 | 2 | 2 | 4.5 (from 13:10) | 29 |
| 140 Zlín | 120 | 2 | 1 | 4.5 (from 13:10) | 74 |
| 640 | 60 | 3 | 2 | 3.5 (from 14:00) | 59 |
| 641 | 240 | 1 | 1.5 | 5 (from 13:00) | 20 |
| 643 | 480 | 1 | 0.75 | 2 (from 13:20) | 31 |
| 644 | 240 | 1 | 1.5 | 2 (from 13:10) | 46 |
| 645 | 60 | 1 | 2 | 2 (from 13:20) | 34 |
| 646 | 60 | 1 | 2 | 3.5 (from 13:20) | 12 |
| 646 Dinotice | 90 | 1 | 1.33 | 3.5 (from 13:20) | 9 |
| 647 | 480 | 1 | 0.75 | 2.5 (from 13:40) | 16 |
| 648 | 60 | 1 | 2 | 3.5 (from 14:40) | 14 |
| 648 Miloňov | 240 | 1 | 0.5 | 3.5 (from 14:40) | 9 |
| 649 | 240 | 1 | 1.25 | 2.5 (from 15:00) | 52 |
| 100 | 480 | 1 | 0.25 | 1 (from 14:40) | 60 |
| 102 | 120 | 1 | 1 | 1 (from 13:00) | 15 |
| 502 | 180 | 1 | 1.33 | 2.5 (from 13:40) | 12 |
| 001101 | 240 | 2 | 0.5 | 1 (from 14:20) | 36 |

## Buses that change line

Every terminus was read: Navaznosti.txt "M" rows of the day (sorted by whether the second trip starts at that stop, i.e. the same bus, or passes it, i.e. a connection), arrivals of one line followed by departures of another at a constant wait (cr-plan interline.json), and the balance of arrivals and departures. Only a pair that the same buses run regularly in the afternoon is modelled together; once-a-day pairs are a sentence on the card or here.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 625 ⇄ 632 | Valašské Meziříčí | M both ways, same bus: 625 13:00 / 17:00 from Velká Lhota -> 632 13:30 / 17:30 to Lhotka; 632 14:10 / 18:10 -> 625 14:30 / 18:30 (also 4:55 / 5:30, 9:15 / 9:38, 6:10 / 6:22, 10:12 / 10:30). Every four hours. | Yes: 625 + 632, one circuit every 240, 1 bus. |
| 640 / 140 -> 641 -> 640 / 140 | Vsetín, dopravní terminál | M: 640 arr 13:22 -> 641 13:24 to Jasenice, 641 14:13 -> 640 14:35; 140 arr 13:30 -> 641 13:31, 641 14:08 -> 140 14:25 (and 4:43-6:25, 20:20-22:30). Once in the afternoon. | No: a sentence on 641. |
| 620 -> 623 / 627, 623 -> 620, 624 -> 623 | Bystřička, railway station | M, same bus, once each: 620 12:35 -> 623 12:50, 620 14:35 -> 627 14:55, 623 12:59 -> 620 13:10, 624 14:25 -> 623 14:52. The M rows 624 -> 120 / 620 (6:30, 9:08, 18:08, 20:07, 21:07) are connections: those trips start at Rožnov. | No. |
| 630 ⇄ 632 | Choryně, rozcestí Lhota | M: 630 13:50 -> 632 14:11, 632 15:30 -> 630 15:42 (also 5:10, 7:10). Once each in the afternoon. | No: sentence on 630. |
| 628 -> 140 | Ratiboř, kino | M: 628 13:20 -> 140 13:45 (and 4:46, 7:00; 140 5:30 -> 628). Once in the afternoon. | No. |
| 640 ⇄ 648, 646 -> 647, 648 -> 661, 661 -> 649 | Nový Hrozenkov, Halenkov, Soláň | M, once each in the afternoon: 640 14:30 -> 648 15:03, 648 12:42 -> 640 12:56, 646 15:10 -> 647 15:20, 648 15:30 -> 661 15:40, 661 14:35 -> 649 15:22. | No: sentences on 648. |
| 650 -> 662 / 626, 663 -> 650 | Rožnov | M once each: 650 13:13 -> 662 13:30, 650 13:15 -> 626 13:30, 663 14:10 -> 650 14:20. | No. |
| 101 -> 502, 102 -> 101 | Horní Lideč | M once each in the afternoon: 101 16:20 -> 502 16:58, 102 17:50 -> 101 18:03 (and 101 21:35 -> 502 22:06). | No. |
| 945607 -> 945601, 945601 -> 945604 | Vsetín | M "bez přestupu": 607 14:43 -> 601 14:49 at Dolní náměstí; 601 20:58 -> 604 21:10. Once each. | No. |
| 945602 / 945607 -> 945606 | Vsetín, dopravní terminál | T: 602 arrives :20 / :50 and 607 :17 / :47, 606 leaves :24 / :54: a pulse; each line also turns on its own (602 6 min, 607 12 min). No M row. | No. |
| 979 / 662, 120 -> 979 / 662 / 661 | Rožnov, autobusová stanice | T at a hub: 979 :22 -> 662 :30, 662 :25 -> 979 :35, 120 :25 / :55 -> three lines; each line turns on its own as well. No M row in the afternoon (662 -> 979 6:10, 979 -> 662 7:40 at Kněhyně). | No. |
| MHD Valašské Meziříčí 3 / 5 / 10, 6 / 7 | Valašské Meziříčí | Chains that fit: 003 arr žst 14:13 -> 010 14:15, 010 16:30 -> 003 16:35, 005 14:18 -> 003 14:25, 010 18:08 -> 005 18:10; 007 hands Hrachovec to 006 at 16:05. Each once; no M row. | No: one-off chains; MHD 6 and 7 are each one bus's real afternoon. |
| Other sheets | | 110 17:15 -> 824500 at Pozděchov, obec: a connection (824500 spoj 17 starts at Valašské Klobouky 17:15). 947125 (Kroměřížsko) spoj 8 Bystřice pod Hostýnem 14:35 -> Valašské Meziříčí 15:29 -> 620 15:33 to Rožnov: same bus, once; 620 5:30 -> 947125 5:55 and 948125 spoj 72 -> 620 7:07 in the morning. 864348 (Frýdecko) 5:32 Frýdlant -> Bílá -> 979 6:32 (morning). 620 22:03 -> 827130 (Zlínsko) 23:01 at Vsetín (evening). T only: 863985 -> 620 and 120 -> 863980 at Rožnov (10-20 min, hub). | No: none regular in the afternoon. |

## Line by line

### MHD Vsetín 1 Jasenice-Dopravní terminál-Trávníky,točna

Two ends, each run by its own bus all afternoon: TES :44 / Jasenice XV :08 (exact 15:44, 16:44, 15:08, 16:08, 17:08) and TES :14 / Červenka :38. The Červenka bus starts at Trávníky, točna at :12 when it comes from there (15:12, 16:12, 18:12), so that leg is timed at Trávníky, točna and read at TES (knot :14); back it runs on to Trávníky, točna as the 5:08 does, because the stop has no other bus. Window 15:00-17:00 (model hour 15:30): the 17:14 goes only to Jasenice, točna, so 15:30-17:30 has no Červenka bus at 17:12. Early-afternoon trips to Trávníky, točna and Jasenice, točna are off the pattern.

- **601 Jasenice**, every 60, 1 bus, window 15:00-17:00
  - Vsetín, TES → Vsetín, Jasenice, XV: ok; slots 15:44 16:44, real 15:44 16:44; exact / within 3 / all 7 / 8 / 15; 22 min; typed 43
  - Vsetín, Jasenice, XV → Vsetín, TES: ok; slots 15:08 16:08, real 15:08 16:08; exact / within 3 / all 9 / 9 / 15; 23 min; typed 7
- **601 Červenka**, every 60, 1 bus, window 15:00-17:00
  - Vsetín, Trávníky, točna → Vsetín, Červenka: ok; slots 15:12 16:12, real 15:12 16:12; exact / within 3 / all 6 / 6 / 7; 25 min; typed 11
  - Vsetín, Červenka → Vsetín, Trávníky, točna: ok; slots 15:38 16:38, real 15:38 16:38; exact / within 3 / all 4 / 4 / 9; 25 min; typed 37

### MHD Vsetín 2 Dopravní terminál-Jasenka

Every 30 from 14:26 to 16:56, all exact (:26 / :56, :08 / :38); hourly before and after. Model hour 15:20 = its busiest two hours (14:26-16:38). One bus with 6 minutes at the terminal.

- **602**, every 30, 1 bus, window 14:50-16:50
  - Vsetín, dopravní terminál → Vsetín, Horní Jasenka: ok; slots 14:56 15:26 15:56 16:26, real 14:56 15:26 15:56 16:26; exact / within 3 / all 18 / 18 / 20; 11 min; typed 25
  - Vsetín, Horní Jasenka → Vsetín, dopravní terminál: ok; slots 15:08 15:38 16:08 16:38, real 15:08 15:38 16:08 16:38; exact / within 3 / all 17 / 17 / 18; 12 min; typed 7

### MHD Vsetín 3 Ohrada-Dopravní terminál-Semetín

Hourly :31 / :59, exact 14 and 12 times a day. The 14:18, 14:36 and 15:03 are off; the 14:18 and 15:03 run past průmyslová zóna II (coverage exception).

- **603**, every 60, 1 bus, window 15:30-17:30
  - Vsetín, Ohrada, sportovní areál → Vsetín, Semetín: ok; slots 15:31 16:31, real 15:31 16:31; exact / within 3 / all 14 / 14 / 16; 25 min; typed 30
  - Vsetín, Semetín → Vsetín, Ohrada, sportovní areál: ok; slots 15:59 16:59, real 15:59 16:59; exact / within 3 / all 12 / 12 / 15; 24 min; typed 58

### MHD Vsetín 4 Ohrada-Dopravní terminál-Rokytnice-Janišov

Hourly :08 / :45, exact in 15:00-17:00 (model hour 15:30, inside its busiest hours); the 17:23 and 18:23 from Ohrada are 15 minutes later.

- **604**, every 60, 1 bus, window 15:00-17:00
  - Vsetín, Ohrada, sportovní areál → Vsetín, Janišov: ok; slots 15:08 16:08, real 15:08 16:08; exact / within 3 / all 5 / 7 / 10; 18 min; typed 7
  - Vsetín, Janišov → Vsetín, Ohrada, sportovní areál: ok; slots 15:45 16:45, real 15:45 16:45; exact / within 3 / all 7 / 10 / 11; 18 min; typed 44

### MHD Vsetín 6 Dopravní terminál-Sychrov-Rokytnice-Dopravní terminál

The loop every 30 at :24 / :54, exact 20 times a day; model hour 15:20 because it turns hourly after 16:54.

- **606**, every 30, 1 bus, window 14:50-16:50
  - Vsetín, dopravní terminál → Vsetín, dopravní terminál: ok; slots 14:54 15:24 15:54 16:24, real 14:54 15:24 15:54 16:24; exact / within 3 / all 20 / 20 / 23; 24 min; typed 23

### MHD Vsetín 7 Dopravní terminál-Rybníky

Every 30, :29 / :59 and :08 / :38, exact; 0-minute turn at Rybníky (lay 0, the real turn, timetable only).

- **607**, every 30, 1 bus, window 14:50-16:50
  - Vsetín, dopravní terminál → Vsetín, Rybníky: ok; slots 14:59 15:29 15:59 16:29, real 14:59 15:29 15:59 16:29; exact / within 3 / all 13 / 15 / 19; 9 min; typed 28
  - Vsetín, Rybníky → Vsetín, dopravní terminál: ok; slots 15:08 15:38 16:08 16:38, real 15:08 15:38 16:08 16:38; exact / within 3 / all 13 / 16 / 21; 9 min; typed 7

### MHD Valašské Meziříčí 1 Krhová - stan.MHD u náměstí - Poličná

No repeating minute: from town 13:00, 15:50, 16:44, 17:27, 18:30, from Krhová 14:40, 15:08, 16:07, 17:10, 17:48. :47 / :08 is the only hourly pair with every window slot within 3 minutes (15:50, 16:44 / 16:07, 17:10); no slot is exact more than once. The Poličná trips (EACH WAY at the town stop, with the through trips Krhová - Poličná) are listed: Poličná točna, střed, škola and za drahou are on 630 and 631, sokolovna on 622 and 625.

- **MHD 1 Krhová**, every 60, 1 bus, window 15:30-17:30
  - Valašské Meziříčí, Stan.MHD u náměstí → Krhová, točna: ok; slots 15:47 16:47, real 15:50 16:44 17:27; exact / within 3 / all 0 / 4 / 17; 14 min; typed 46
  - Krhová, točna → Valašské Meziříčí, Stan.MHD u náměstí: ok; slots 16:08 17:08, real 16:07 17:10; exact / within 3 / all 1 / 4 / 18; 15 min; typed 7

### MHD Valašské Meziříčí 3 Podlesí - Valašské Meziříčí stan.MHD u náměstí- Bynina

Two buses, Bynina and Podlesí about every 40 minutes 13:00-16:00 at no repeating minute. Every 40 failed (5-10 min off); every 80 with two slots at each end is exact on all four window slots (Bynina 14:42, 15:14; Podlesí 14:45, 15:15) and gives the real rate. The back leg lists the stops of the 14:45 (by the hospital); the 15:15 goes by Palackého (path check), whose stops are on 620 and MHD 10. Škola Křižná (school trips 12:43-13:26) is a coverage exception.

- **MHD 3**, every 80, 2 buses, window 14:00-16:00
  - Valašské Meziříčí, Bynina, točna → Valašské Meziříčí, Podlesí, točna: ok; slots 14:42 15:14, real 14:42 15:14 15:56; exact / within 3 / all 2 / 3 / 10; 32 min; typed 21 53
  - Valašské Meziříčí, Podlesí, točna → Valašské Meziříčí, Bynina, točna: ok; slots 14:45 15:15, real 14:45 15:15; exact / within 3 / all 4 / 7 / 16; 28 min; typed 24 54

### MHD Valašské Meziříčí 5 Juřinka - Valašské Meziříčí stan.MHD u náměstí - Juřinka

One bus, loops at no repeating minute. Read at the station (core_to) so the Juřinka - station trips count: Juřinka :07 is within 3 of 14:04 and 15:10, town :35 exact at 13:35 and 15:35 (14:32 within 3). The 5:07 loop passes both read points and is counted on both legs (outside the afternoon).

- **MHD 5**, every 60, 1 bus, window 13:30-15:30
  - Valašské Meziříčí, Juřinka, točna → Valašské Meziříčí, Stan.MHD u náměstí: ok; slots 14:07 15:07, real 14:04 15:10; exact / within 3 / all 1 / 3 / 12; 19 min; typed 6
  - Valašské Meziříčí, Stan.MHD u náměstí → Valašské Meziříčí, Juřinka, točna: ok; slots 13:35 14:35, real 13:36 14:35; exact / within 3 / all 1 / 3 / 12; 13 min; typed 34

### MHD Valašské Meziříčí 6 Hrachovec - Na Štěpánově - nemocnice - žel.st.

One bus all afternoon (13:11-18:14) with no repeating minute: loops, hospital trips and the evening Hrachovec trips. Typed as its real sequence, one circuit every 360 (the shortest interval that holds 5 hours); 7 timed entries, the 1-2 minute turns untimed. FEWER on three legs: the line has other trips between the same points that the one circuit does not repeat.

- **MHD 6**, every 360, 1 bus, window 13:00-18:00
  - Valašské Meziříčí, železniční stanice → Valašské Meziříčí, Na Štěpánově točna: FEWER; slots 13:11, real 13:11 13:46 14:25 15:38 16:13 17:24; exact / within 3 / all 1 / 2 / 15; 12 min; typed 10
  - Valašské Meziříčí, Na Štěpánově točna → Valašské Meziříčí, Na Štěpánově točna: ok; slots 13:27, real 13:27 14:06; exact / within 3 / all 1 / 1 / 3; 38 min; typed 26
  - Valašské Meziříčí, Na Štěpánově točna → Valašské Meziříčí, Na Štěpánově točna: not timed
  - Valašské Meziříčí, Na Štěpánově točna → Valašské Meziříčí, Nemocnice: FEWER; slots 14:53, real 13:27 14:06 14:53 15:53 16:59; exact / within 3 / all 1 / 1 / 14; 32 min; typed 112
  - Valašské Meziříčí, Nemocnice → Valašské Meziříčí, Stan.MHD u náměstí: not timed
  - Valašské Meziříčí, Stan.MHD u náměstí → Valašské Meziříčí, Na Štěpánově točna: not timed
  - Valašské Meziříčí, Na Štěpánově točna → Valašské Meziříčí, Stan.MHD u náměstí: FEWER; slots 15:53, real 13:27 14:06 14:53 15:53 16:59; exact / within 3 / all 1 / 1 / 14; 9 min; typed 172
  - Valašské Meziříčí, Stan.MHD u náměstí → Valašské Meziříčí, Hrachovec, lom: ok; slots 16:05, real 16:05 17:31; exact / within 3 / all 1 / 1 / 4; 40 min; typed 184
  - Valašské Meziříčí, Hrachovec, lom → Valašské Meziříčí, železniční stanice: ok; slots 16:49, real 16:49; exact / within 3 / all 1 / 1 / 1; 23 min; typed 228
  - Valašské Meziříčí, železniční stanice → Valašské Meziříčí, Hrachovec, lom: ok; slots 17:24, real 16:13 17:24; exact / within 3 / all 1 / 1 / 4; 30 min; typed 263
  - Valašské Meziříčí, Hrachovec, lom → Valašské Meziříčí, železniční stanice: ok; slots 17:57, real 17:57; exact / within 3 / all 1 / 1 / 2; 17 min; typed 296

### MHD Valašské Meziříčí 7 Hrachovec - Valašské Meziříčí, žel.st. - Hrachovec

One bus 13:05-16:13: Hrachovec and two loops, typed as its real sequence every 240; the 2-minute and 1-minute turns untimed. FEWER on Hrachovec - town: the loops also pass that way. After 16:05 MHD 6 serves Hrachovec.

- **MHD 7**, every 240, 1 bus, window 13:00-16:30
  - Valašské Meziříčí, Stan.MHD u náměstí → Valašské Meziříčí, Hrachovec, lom: ok; slots 13:05, real 13:05 13:48; exact / within 3 / all 1 / 1 / 5; 10 min; typed 4
  - Valašské Meziříčí, Hrachovec, lom → Valašské Meziříčí, Hrachovec, lom: ok; slots 13:18, real 13:18 14:07; exact / within 3 / all 1 / 1 / 4; 47 min; typed 17
  - Valašské Meziříčí, Hrachovec, lom → Valašské Meziříčí, Hrachovec, lom: not timed
  - Valašské Meziříčí, Hrachovec, lom → Valašské Meziříčí, Stan.MHD u náměstí: FEWER; slots 15:06, real 13:18 14:07 15:06 16:03; exact / within 3 / all 1 / 1 / 11; 11 min; typed 125
  - Valašské Meziříčí, Stan.MHD u náměstí → Valašské Meziříčí, Hrachovec, lom: ok; slots 15:44, real 14:42 15:44; exact / within 3 / all 1 / 1 / 5; 18 min; typed 163
  - Valašské Meziříčí, Hrachovec, lom → Valašské Meziříčí, Stan.MHD u náměstí: not timed

### MHD Valašské Meziříčí 10 Valašské Meziříčí,žel.st. - Valašské Meziříčí,žel.st.

One bus going round the ring each way in turn, about every 35 minutes. Every 68 does not divide 1440; every 144 holds the four real rings 14:15, 14:50, 15:24, 15:57 exactly (0-minute turn at 15:57, lay 0, the real turn). Every 72 with two rings was 5-16 minutes off.

- **MHD 10**, every 144, 1 bus, window 14:10-16:10
  - Valašské Meziříčí, železniční stanice → Valašské Meziříčí, železniční stanice: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 2 / 5; 33 min; typed 74
  - Valašské Meziříčí, železniční stanice → Valašské Meziříčí, železniční stanice: ok; slots 14:50, real 14:50; exact / within 3 / all 2 / 2 / 5; 33 min; typed 109
  - Valašské Meziříčí, železniční stanice → Valašské Meziříčí, železniční stanice: ok; slots 15:24, real 15:24; exact / within 3 / all 1 / 1 / 4; 33 min; typed 143
  - Valašské Meziříčí, železniční stanice → Valašské Meziříčí, železniční stanice: ok; slots 15:57, real 15:57; exact / within 3 / all 1 / 2 / 5; 33 min; typed 32

### 650 Rožnov p.Radh.,Dolní Paseky-Rožnov p.Radh.,u náměstí

Two branches from u náměstí. Dolní Paseky every 60 failed (empty at :50 / :10); every 72 at the real 14:55 / 15:20 passes in its busiest two hours (14:20-16:20) and gives the real rate (~70 min). The 14:55 goes round by Koryčanské paseky, so its stop list does. Koryčanské paseky :40 / :17 hourly from 15:40; back read at 1.máje so the 17:20 to u náměstí counts (path check: it ends at u náměstí). EACH WAY at zemědělská škola: the same two roads at other minutes.

- **650 Dolní Paseky**, every 72, 1 bus, window 14:20-16:20
  - Rožnov pod Radhoštěm, u náměstí → Rožnov pod Radhoštěm, Dolní Paseky, točna: ok; slots 14:55 16:07, real 14:55 16:05; exact / within 3 / all 1 / 3 / 8; 24 min; typed 42
  - Rožnov pod Radhoštěm, Dolní Paseky, točna → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 15:20, real 15:20 16:18; exact / within 3 / all 1 / 2 / 8; 11 min; typed 67
- **650 Koryčanské paseky**, every 60, 1 bus, window 15:30-17:30
  - Rožnov pod Radhoštěm, u náměstí → Rožnov pod Radhoštěm, Koryčanské paseky: ok; slots 15:40 16:40, real 15:40 16:40; exact / within 3 / all 6 / 6 / 8; 12 min; typed 39
  - Rožnov pod Radhoštěm, Koryčanské paseky → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 16:17 17:17, real 16:17 17:20; exact / within 3 / all 2 / 6 / 9; 8 min; typed 16

### 651 Rožnov pod Radhoštěm-Vidče-Zašová-Valašské Meziříčí

Valašské Meziříčí :35 exact 7 times; Zašová back :00 exact at 17:00 and 18:00 (window 16:30-18:30; in 14:20-16:20 the real 15:15 is 15 min off and 16:00 goes to Rožnov): owner check. The out leg takes the road by Zašová, Veselá (as the :35 trips); the 17:00 back also does (path check). Zašová - Rožnov and the Vidče trips (EACH WAY at Zašová, železniční stanice) are listed: their stops are on 620, 120 and 654.

- **651**, every 60, 1 bus, window 16:30-18:30
  - Valašské Meziříčí, autobusová stanice → Zašová, konečná: ok; slots 16:35 17:35, real 16:35 17:35; exact / within 3 / all 7 / 7 / 12; 23 min; typed 34
  - Zašová, konečná → Valašské Meziříčí, autobusová stanice: ok; slots 17:00 18:00, real 17:00 18:00; exact / within 3 / all 5 / 5 / 11; 17 min; typed 59

### 653 Rožnov pod Radhoštěm-Zubří-Rožnov pod Radhoštěm

The loop is every 120 at :35 over the day (10:35, 18:35, 20:35 exact); its busiest two hours are short trips to Staré Zubří, whose stops are on the loop, so the model hour is 18:00 (method v4, model hour set by hand). Klub, výzkumný ústav and Střítež, lesní závod have only 5:35 / 5:55 and 13:45 / 14:00: own line every 480 at 13:45 / 14:00, the shorter interval the trips have.

- **653**, every 120, 1 bus, window 17:30-19:30
  - Rožnov pod Radhoštěm, autobusová stanice → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 18:35, real 18:35; exact / within 3 / all 3 / 3 / 10; 39 min; typed 94
- **653 lesní závod**, every 480, 1 bus, window 13:00-15:00
  - Rožnov pod Radhoštěm, autobusová stanice → Střítež n.Bečvou, lesní záv.: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 3; 10 min; typed 284
  - Střítež n.Bečvou, lesní záv. → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 2; 15 min; typed 299

### 654 Rožnov pod Radhoštěm-Střítež nad Bečvou-Rožnov pod Radhoštěm

The loop hourly at :35 (15:35, 16:35 exact); 14:20 and 14:45 are off.

- **654**, every 60, 1 bus, window 15:30-17:30
  - Rožnov pod Radhoštěm, autobusová stanice → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 15:35 16:35, real 15:35 16:35; exact / within 3 / all 4 / 4 / 8; 35 min; typed 34

### 661 Rožnov pod Radhoštěm-Velké Karlovice

Rožnov :35 exact all day (12/12). Soláň back :36 over the day but :40 at 15:40 and 16:40; :40 is the only minute that passes in the model hour, so :40. Trips to Podťaté, Světlá are read at Soláň (they pass it).

- **661**, every 60, 2 buses, window 15:30-17:30
  - Rožnov pod Radhoštěm, autobusová stanice → Velké Karlovice, rozcestí Soláň: ok; slots 15:35 16:35, real 15:35 16:35; exact / within 3 / all 12 / 12 / 12; 44 min; typed 34
  - Velké Karlovice, rozcestí Soláň → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 15:40 16:40, real 15:40 16:40; exact / within 3 / all 2 / 2 / 11; 42 min; typed 39

### 662 Rožnov pod Radhoštěm-Hutisko-Solanec-Prostřední Bečva,Pustevny

Pustevny :30 / :45 exact (8/9). Kněhyně, Skokan at :00 / :28 (15:00, 16:00, 15:28, 16:28), window 15:00-17:00, 0-minute turn at Skokan (lay 0, the real turn). From 17:30 the :30 goes only to Skokan; off the pattern.

- **662 Pustevny**, every 60, 2 buses, window 15:30-17:30
  - Rožnov pod Radhoštěm, autobusová stanice → Prostřední Bečva, Pustevny konečná: ok; slots 15:30 16:30, real 15:30 16:30; exact / within 3 / all 8 / 8 / 9; 44 min; typed 29
  - Prostřední Bečva, Pustevny konečná → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 15:45 16:45, real 15:45 16:45; exact / within 3 / all 8 / 8 / 9; 40 min; typed 44
- **662 Kněhyně**, every 60, 1 bus, window 15:00-17:00
  - Rožnov pod Radhoštěm, autobusová stanice → Prostřední Bečva, Kněhyně, Skokan: ok; slots 15:00 16:00, real 15:00 16:00; exact / within 3 / all 2 / 2 / 14; 28 min; typed 59
  - Prostřední Bečva, Kněhyně, Skokan → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 15:28 16:28, real 15:28 16:28; exact / within 3 / all 2 / 2 / 13; 27 min; typed 27

### 663 Rožnov pod Radhoštěm-Hutisko-Solanec-Dolní Bečva,Rozpité-Rožnov pod Radhoštěm

One bus a few times a day. Every 240 at the real 12:40 (Rožnov round the loop to Koryčanské paseky) and 15:23 (Koryčanské paseky round the loop the other way), window 12:30-16:30 that holds both; the 16:40 slot is a real loop the other way round, named on the card. Covers Dolní Bečva, Rozpité, which has no other bus.

- **663**, every 240, 1 bus, window 12:30-16:30
  - Rožnov pod Radhoštěm, autobusová stanice → Rožnov pod Radhoštěm, Koryčanské paseky: ok; slots 12:40, real 12:40 14:10; exact / within 3 / all 1 / 1 / 3; 51 min; typed 219
  - Rožnov pod Radhoštěm, Koryčanské paseky → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 15:23, real 13:45 15:23; exact / within 3 / all 1 / 1 / 3; 52 min; typed 142

### 979 Rožnov pod Radhoštěm-Dolní Bečva-Horní Bečva-Bílá

Hourly :35 / :50; once in the afternoon the :35 is the Bílá bus (14:35, back 15:35 which passes Horní Bečva at :50). Main line every 480 with seven slots, Bílá the eighth (the 2019 Ex4 rule in bus-sheets.md). Bílá runs about every three hours until 15:35, none after. The 14:15 and 16:05 and the Horní Bečva, obecní úřad shorts are off (EACH WAY at U eroplánu: the same road). Some :35 go round by Bacov (path check); Bacov is on the Bílá trips.

- **979**, every 480, 2 buses, window 15:30-17:30
  - Rožnov pod Radhoštěm, autobusová stanice → Horní Bečva, restaurace Na Bečvici: ok; slots 15:35 16:35, real 15:35 16:05 16:35; exact / within 3 / all 9 / 9 / 17; 31 min; typed 34 94 154 214 274 394 454
  - Horní Bečva, restaurace Na Bečvici → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 16:50, real 16:50; exact / within 3 / all 8 / 8 / 16; 32 min; typed 49 109 169 229 289 349 469
- **979 Bílá**, every 480, 1 bus, window 14:00-16:00
  - Rožnov pod Radhoštěm, autobusová stanice → Bílá, autobusová stanice: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 4; 58 min; typed 334
  - Bílá, autobusová stanice → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 15:35, real 15:35; exact / within 3 / all 1 / 1 / 4; 47 min; typed 394

### 626 Rožnov pod Radhoštěm-Valašská Bystřice

Every 30 from 13:00 to 14:35, every 120 otherwise (Rožnov :30, Kelnar :00 exact all day). Every 60 with two slots failed (14:30 vs 14:35); every 120 with three slots at each end, 13:00-14:25, is exact (method v4: an exact multi-slot row beats a simpler interval that fails). 0-minute turn at Kelnar 13:25 (lay 0, the real turn). The Hajdůšky shorts (EACH WAY at u Petruželů) are listed: stops on 621.

- **626**, every 120, 2 buses, window 13:00-15:00
  - Rožnov pod Radhoštěm, autobusová stanice → Valašská Bystřice, Kelnar: ok; slots 13:00 13:30 14:00, real 13:00 13:30 14:00 14:35; exact / within 3 / all 9 / 9 / 14; 25 min; typed 29 59 119
  - Valašská Bystřice, Kelnar → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 13:25 14:00 14:25, real 13:25 14:00 14:25; exact / within 3 / all 9 / 9 / 13; 25 min; typed 24 59 84

### 621 Vsetín-Malá Bystřice-Rožnov pod Radhoštěm

Every 120, Vsetín :28 / Rožnov :30, exact 6/8 each way. The 14:30 back is by Na horách and Spina (only this line), so the back leg lists them.

- **621**, every 120, 2 buses, window 13:00-15:00
  - Vsetín, dopravní terminál → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 14:28, real 14:28; exact / within 3 / all 6 / 6 / 8; 60 min; typed 87
  - Rožnov pod Radhoštěm, autobusová stanice → Vsetín, dopravní terminál: ok; slots 14:30, real 14:30; exact / within 3 / all 6 / 6 / 8; 59 min; typed 89

### 120 Rožnov pod Radhoštěm-Valašské Meziříčí-Vsetín-Zlín

Every 30. Rožnov :03 / :33 read at Vsetín (core_to), 22 of 23 exact. From Zlín the real minutes alternate :00 / :30 and :25 / :55; :28 / :58 is the only pair that passes Step 4 in the model hour (13:30-15:30), none exact: owner check with the real :00 / :30. Trips starting at Vsetín are read there (core_to). The extra Zlín - Rožnov buses after 16:00 (more in than out at Rožnov) are off the pattern; the T-pairs 120 -> 979 / 662 / 661 at Rožnov are a hub with no M row.

- **120**, every 30, 9 buses, window 13:30-15:30
  - Rožnov pod Radhoštěm, autobusová stanice → Zlín, autobusové nádraží: ok; slots 13:33 14:03 14:33 15:03, real 13:33 14:00 14:33 15:03; exact / within 3 / all 22 / 23 / 23; 115 min; typed 2
  - Zlín, autobusové nádraží → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 13:58 14:28 14:58 15:28, real 13:30 13:55 14:25 15:00 15:25; exact / within 3 / all 0 / 27 / 28; 118 min; typed 27

### 620 Vsetín-Valašské Meziříčí-Rožnov pod Radhoštěm

Every 30, Rožnov :18 / :48, Vsetín :14 / :44, exact 17 and 14 times. The hourly :03 by Sychrov and the short trips are off. Jarcová, obecní úřad (the 14:44) is a coverage exception.

- **620**, every 30, 5 buses, window 15:30-17:30
  - Rožnov pod Radhoštěm, autobusová stanice → Vsetín, dopravní terminál: ok; slots 15:48 16:18 16:48 17:18, real 15:48 16:03 16:18 16:48 17:18; exact / within 3 / all 17 / 18 / 30; 57 min; typed 17
  - Vsetín, dopravní terminál → Rožnov pod Radhoštěm, autobusová stanice: ok; slots 15:44 16:14 16:44 17:14, real 15:44 16:14 16:44 17:14; exact / within 3 / all 14 / 16 / 25; 56 min; typed 13

### 622 Valašské Meziříčí-Malá Bystřice

Bystřička :41 / Malá Bystřice :58 hourly, exact; every four hours the bus starts or ends at Valašské Meziříčí (read at the core points).

- **622**, every 60, 1 bus, window 15:30-17:30
  - Bystřička, železniční stanice → Malá Bystřice, revír: ok; slots 15:41 16:41, real 15:41 16:41; exact / within 3 / all 4 / 6 / 7; 16 min; typed 40
  - Malá Bystřice, revír → Bystřička, železniční stanice: ok; slots 15:58 16:58, real 15:58 16:58; exact / within 3 / all 5 / 5 / 6; 20 min; typed 57

### 623 Růžďka-Oznice

From 15:50 one bus every hour round Oznice and Růžďka, alternating Holešov and the depot: one line every 120 with Bystřička twice (Plzeň 4 form), all six slots exact. 0-minute turns at Oznice and Holešov (lay 0, real turns).

- **623**, every 120, 1 bus, window 15:45-17:45
  - Bystřička, železniční stanice → Oznice, konečná: ok; slots 15:50, real 15:50; exact / within 3 / all 2 / 2 / 2; 9 min; typed 49
  - Oznice, konečná → Růžďka, Holešov: ok; slots 15:59, real 15:59; exact / within 3 / all 2 / 2 / 3; 26 min; typed 58
  - Růžďka, Holešov → Bystřička, železniční stanice: ok; slots 16:25, real 16:25; exact / within 3 / all 5 / 5 / 8; 13 min; typed 84
  - Bystřička, železniční stanice → Oznice, konečná: ok; slots 16:50, real 16:50; exact / within 3 / all 7 / 7 / 7; 9 min; typed 109
  - Oznice, konečná → Růžďka, vozovna ČSAD: ok; slots 16:59, real 16:59; exact / within 3 / all 4 / 4 / 4; 25 min; typed 118
  - Růžďka, vozovna ČSAD → Bystřička, železniční stanice: ok; slots 17:26, real 17:26; exact / within 3 / all 5 / 6 / 11; 12 min; typed 25

### 624 Vsetín-Mikulůvka

Bystřička :50 / Mikulůvka :59 hourly, exact 9/9; 0-minute turn (lay 0, the real turn). The M rows to 120 / 620 at Bystřička are connections (those trips start at Rožnov), not the same bus.

- **624**, every 60, 1 bus, window 16:00-18:00
  - Bystřička, železniční stanice → Mikulůvka, hájenka: ok; slots 16:50 17:50, real 16:50 17:50; exact / within 3 / all 9 / 13 / 17; 9 min; typed 49
  - Mikulůvka, hájenka → Bystřička, železniční stanice: ok; slots 16:59 17:59, real 16:59 17:59; exact / within 3 / all 9 / 12 / 16; 9 min; typed 58

### 625 Valašské Meziříčí-Velká Lhota

Navaznosti M both ways: 625 13:00 / 17:00 -> 632 13:30 / 17:30, 632 14:10 / 18:10 -> 625 14:30 / 18:30. One circuit every 240 with six legs, all exact. FEWER on Lhotka -> Valašské Meziříčí: 632 has other Lhotka trips.

- **625 + 632**, every 240, 1 bus, window 14:00-18:00
  - Valašské Meziříčí, autobusová stanice → Velká Lhota, točna: ok; slots 14:30, real 14:30; exact / within 3 / all 3 / 3 / 5; 31 min; typed 89
  - Velká Lhota, točna → Valašské Meziříčí, autobusová stanice: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 3; 23 min; typed 134
  - Valašské Meziříčí, autobusová stanice → Velká Lhota, točna: ok; slots 16:20, real 16:20; exact / within 3 / all 1 / 1 / 3; 30 min; typed 199
  - Velká Lhota, točna → Valašské Meziříčí, autobusová stanice: ok; slots 17:00, real 14:00 17:00; exact / within 3 / all 2 / 2 / 4; 27 min; typed 239
  - Valašské Meziříčí, autobusová stanice → Lešná, Lhotka n.Bečvou, prům.zóna: ok; slots 17:30, real 14:10 17:30; exact / within 3 / all 3 / 3 / 8; 11 min; typed 29
  - Lešná, Lhotka n.Bečvou, prům.zóna → Valašské Meziříčí, autobusová stanice: FEWER; slots 14:10, real 14:10 14:19 14:34 17:17; exact / within 3 / all 4 / 5 / 11; 12 min; typed 69

### 628 Hošťálková-Kateřinice-Valašské Meziříčí

Every 30, Jablůnka :22 / :52 (exact 16/16), Kateřinice :05 / :35 read at the quarry (knot :07 / :37), exact 16/16. One minute at Kateřinice as in the timetable.

- **628**, every 30, 1 bus, window 14:20-16:20
  - Jablůnka, rozcestí Ratiboř → Kateřinice, pod Vrtaným: ok; slots 14:22 14:52 15:22 15:52, real 14:22 14:52 15:22 15:52; exact / within 3 / all 16 / 16 / 18; 12 min; typed 21
  - Kateřinice, pod Vrtaným → Jablůnka, rozcestí Ratiboř: ok; slots 14:35 15:05 15:35 16:05, real 14:35 15:05 15:35 16:05; exact / within 3 / all 16 / 16 / 17; 12 min; typed 4

### 630 Valašské Meziříčí-Choryně-Kladeruby-Kelč

Hourly :35 / :50, model hour 14:50 = its busiest two hours (14:50-16:50); exact 6 and 12 times. Choryně shorts with 632 (M rows 13:50/14:11, 15:30/15:42) once each.

- **630**, every 60, 2 buses, window 14:20-16:20
  - Valašské Meziříčí, autobusová stanice → Kelč, autobusová stanice: ok; slots 14:35 15:35, real 14:35 15:35; exact / within 3 / all 6 / 6 / 15; 37 min; typed 34
  - Kelč, autobusová stanice → Valašské Meziříčí, autobusová stanice: ok; slots 14:50 15:50, real 14:50 15:50; exact / within 3 / all 12 / 12 / 14; 34 min; typed 49

### 631 Valašské Meziříčí-Kunovice-Všechovice-Kelč

No repeating minute, about every 90. Every 120 at the real 14:40 (by Všechovice, which has no other afternoon bus) and 15:15; the Kunovice - Lázy shorts every 120 at 17:07 / 16:45 (Kunovice, railway station, Loučka, Podolí and Lázy have no other bus). EACH WAY at Kunovice, obecní úřad: the same roads at other minutes.

- **631**, every 120, 2 buses, window 14:30-16:30
  - Valašské Meziříčí, autobusová stanice → Kelč, autobusová stanice: ok; slots 14:40, real 14:40 15:25; exact / within 3 / all 3 / 3 / 7; 51 min; typed 99
  - Kelč, autobusová stanice → Valašské Meziříčí, autobusová stanice: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 9; 49 min; typed 14
- **631 Lázy**, every 120, 1 bus, window 16:30-18:30
  - Kunovice, železniční stanice → Loučka, Lázy, obecní úřad: ok; slots 17:07, real 17:07; exact / within 3 / all 1 / 1 / 4; 12 min; typed 6
  - Loučka, Lázy, obecní úřad → Kunovice, železniční stanice: ok; slots 16:45, real 16:45 17:45; exact / within 3 / all 1 / 2 / 7; 12 min; typed 104

### 632 Valašské Meziříčí-Lešná-Choryně-Kelč

Every 120 at the real 14:10 (by Lhotka, Choryně; its stop list) and 14:15, window 13:00-15:00. The Lhotka shorts are on 625 + 632.

- **632**, every 120, 2 buses, window 13:00-15:00
  - Valašské Meziříčí, autobusová stanice → Kelč, autobusová stanice: ok; slots 14:10, real 13:35 14:10; exact / within 3 / all 2 / 2 / 9; 40 min; typed 69
  - Kelč, autobusová stanice → Valašské Meziříčí, autobusová stanice: ok; slots 14:15, real 13:00 14:15; exact / within 3 / all 1 / 1 / 6; 31 min; typed 74

### 633 Valašské Meziříčí-Lešná,Jasenice

Hourly at :35 from Valašské Meziříčí, by Vysoká in odd hours, straight in even hours. Two lines every 120: straight with the 16:53 / 17:01 Vysoká loop and the 17:08 back (all exact), and by Lešná and Vysoká at 13:35 with the 14:04 back. Lešná village and Vysoká have no other bus.

- **633**, every 120, 1 bus, window 16:00-18:00
  - Valašské Meziříčí, autobusová stanice → Lešná, Jasenice, točna: ok; slots 16:35, real 16:35; exact / within 3 / all 4 / 4 / 9; 16 min; typed 94
  - Lešná, Jasenice, točna → Lešná, Vysoká, točna: ok; slots 16:53, real 16:53; exact / within 3 / all 1 / 4 / 8; 7 min; typed 112
  - Lešná, Vysoká, točna → Lešná, Jasenice, točna: ok; slots 17:01, real 17:01; exact / within 3 / all 2 / 2 / 5; 6 min; typed 0
  - Lešná, Jasenice, točna → Valašské Meziříčí, autobusová stanice: ok; slots 17:08, real 17:08; exact / within 3 / all 1 / 2 / 3; 16 min; typed 7
- **633 Lešná**, every 120, 1 bus, window 13:00-15:00
  - Valašské Meziříčí, autobusová stanice → Lešná, Jasenice, točna: ok; slots 13:35, real 13:35 14:55; exact / within 3 / all 1 / 1 / 3; 28 min; typed 34
  - Lešná, Jasenice, točna → Valašské Meziříčí, autobusová stanice: ok; slots 14:04, real 14:04; exact / within 3 / all 1 / 1 / 1; 16 min; typed 63

### 101 Vsetín-Horní Lideč-Valašská Senice

Detour timetable to 12 Jun 2027 (version rule; long). Valašská Senice about every 75 minutes, Střelná about hourly, no repeating minute. Senice every 120 at 13:15 / 14:20 (exact). Střelná every 60 at :00 / :05 read to Horní Lideč (core_to) and without Senice trips: exact 14:00, 15:00, 14:05, 15:05 in 13:40-15:40; in 13:10-15:10 it is FEWER: owner check. EACH WAY at Horní Lideč: the same roads at other minutes.

- **101 Valašská Senice**, every 120, 1 bus, window 13:10-15:10
  - Vsetín, dopravní terminál → Valašská Senice, konečná: ok; slots 13:15, real 13:15 14:30; exact / within 3 / all 2 / 2 / 11; 55 min; typed 14
  - Valašská Senice, konečná → Vsetín, dopravní terminál: ok; slots 14:20, real 13:25 14:20; exact / within 3 / all 1 / 1 / 8; 52 min; typed 79
- **101 Střelná**, every 60, 2 buses, window 13:40-15:40
  - Vsetín, dopravní terminál → Střelná, Jednota: ok; slots 14:00 15:00, real 14:00 14:49 15:00; exact / within 3 / all 4 / 5 / 20; 38 min; typed 59
  - Střelná, Jednota → Vsetín, dopravní terminál: ok; slots 14:05 15:05, real 14:05 15:05; exact / within 3 / all 3 / 3 / 15; 38 min; typed 4

### 110 Vsetín-Valašská Polanka-Vizovice-Zlín

Three ends. Zlín every 120 at the real 16:45 / 16:20; Vizovice every 120 at 15:20 / 16:05 (16:05 exact five times a day); Pozděchov, točna every 480 at the real 17:15 / 17:50 (12:05 / 13:05 is no interval apart). The M row at Pozděchov to 824500 is a connection: that trip starts at Valašské Klobouky 17:15. Bratřejov, točna and obecní úřad (one trip, Vizovice 15:45) are coverage exceptions.

- **110 Zlín**, every 120, 2 buses, window 15:30-17:30
  - Vsetín, dopravní terminál → Zlín, autobusové nádraží: ok; slots 16:45, real 16:45; exact / within 3 / all 1 / 1 / 7; 65 min; typed 104
  - Zlín, autobusové nádraží → Vsetín, dopravní terminál: ok; slots 16:20, real 16:20; exact / within 3 / all 2 / 2 / 6; 65 min; typed 79
- **110 Vizovice**, every 120, 2 buses, window 15:00-17:00
  - Vsetín, dopravní terminál → Vizovice, náměstí: ok; slots 15:20, real 15:20; exact / within 3 / all 2 / 2 / 7; 48 min; typed 19
  - Vizovice, náměstí → Vsetín, dopravní terminál: ok; slots 16:05, real 16:05; exact / within 3 / all 5 / 5 / 9; 40 min; typed 64
- **110 Pozděchov**, every 480, 1 bus, window 17:00-18:00
  - Vsetín, dopravní terminál → Pozděchov, točna: ok; slots 17:15, real 17:15; exact / within 3 / all 1 / 1 / 7; 30 min; typed 14
  - Pozděchov, točna → Vsetín, dopravní terminál: ok; slots 17:50, real 17:50; exact / within 3 / all 1 / 1 / 5; 28 min; typed 49

### 140 Vsetín-Hošťálková-Zlín

Hošťálková hourly :10 / :01 without the Zlín trips (notvia), exact. The Zlín trips pass Pod horou, which made 15:32 and 16:32 look like extra departures there. Zlín every 120 as one real bus: Vsetín 14:25, Zlín 15:46. Vlčková village (7:00, 13:10 only) is a coverage exception.

- **140**, every 60, 2 buses, window 15:00-17:00
  - Vsetín, dopravní terminál → Hošťálková, Pod horou: ok; slots 15:10 16:10, real 15:10 16:10; exact / within 3 / all 7 / 7 / 14; 29 min; typed 9
  - Hošťálková, Pod horou → Vsetín, dopravní terminál: ok; slots 15:01 16:01, real 15:01 16:01; exact / within 3 / all 6 / 6 / 12; 29 min; typed 0
- **140 Zlín**, every 120, 2 buses, window 14:00-16:00
  - Vsetín, dopravní terminál → Zlín, autobusové nádraží: ok; slots 14:25, real 14:25 15:40; exact / within 3 / all 2 / 2 / 7; 71 min; typed 84
  - Zlín, autobusové nádraží → Vsetín, dopravní terminál: ok; slots 15:46, real 14:46 15:46; exact / within 3 / all 1 / 1 / 8; 74 min; typed 45

### 640 Vsetín-Velké Karlovice-Bílá,Bumbálka

Hourly :35 / :20, exact 13 and 16 times. Short trips to Halenkov and Nový Hrozenkov off (EACH WAY at Ústí, rozcestí: the same road). M rows 640 -> 641 13:24 and 641 -> 640 14:35, 640 -> 648 15:03 and 648 -> 640 12:56: once each in the afternoon.

- **640**, every 60, 3 buses, window 15:30-17:30
  - Vsetín, dopravní terminál → Velké Karlovice, Leskové, Pod Javorem: ok; slots 15:35 16:35, real 15:35 16:35; exact / within 3 / all 13 / 13 / 16; 59 min; typed 34
  - Velké Karlovice, Leskové, Pod Javorem → Vsetín, dopravní terminál: ok; slots 16:20 17:20, real 16:20 17:20; exact / within 3 / all 16 / 16 / 16; 59 min; typed 19

### 641 Vsetín-Ústí,točna

One bus does Seninka (16:35, 17:00, 18:35, 19:00) and Jasenice XV (17:30, 18:08) in turn: one circuit every 240, all exact. Jasenice, I has no other bus. The midday Jasenice trips are run by 640 and 140 buses (M rows, once each).

- **641**, every 240, 1 bus, window 16:30-19:30
  - Vsetín, dopravní terminál → Seninka, Hořansko: ok; slots 16:35, real 16:35; exact / within 3 / all 3 / 3 / 7; 19 min; typed 214
  - Seninka, Hořansko → Vsetín, dopravní terminál: ok; slots 17:00, real 17:00; exact / within 3 / all 3 / 3 / 7; 20 min; typed 239
  - Vsetín, dopravní terminál → Vsetín, Jasenice, XV: ok; slots 17:30, real 17:30; exact / within 3 / all 2 / 3 / 11; 10 min; typed 29
  - Vsetín, Jasenice, XV → Vsetín, dopravní terminál: ok; slots 18:08, real 18:08; exact / within 3 / all 6 / 7 / 11; 10 min; typed 67
  - Vsetín, dopravní terminál → Seninka, Hořansko: ok; slots 18:35, real 18:35; exact / within 3 / all 2 / 2 / 5; 19 min; typed 94
  - Seninka, Hořansko → Vsetín, dopravní terminál: ok; slots 19:00, real 19:00; exact / within 3 / all 2 / 2 / 4; 20 min; typed 119

### 643 Vsetín-Ústí,točna-Hovězí,Hovízky-Hovězí,Hořansko

One bus, its afternoon 12:52-16:01 as one circuit every 480, all six slots exact. Hořansko, Hovízky and Janová, Řečiska have no other bus.

- **643**, every 480, 1 bus, window 12:30-16:30
  - Hovězí, Hořansko, točna → Vsetín, dopravní terminál: ok; slots 12:52, real 12:52; exact / within 3 / all 1 / 1 / 2; 31 min; typed 231
  - Vsetín, dopravní terminál → Janová, Řečiska: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 2; 17 min; typed 284
  - Janová, Řečiska → Vsetín, dopravní terminál: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 2; 8 min; typed 304
  - Vsetín, dopravní terminál → Hovězí, Hořansko, točna: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 3; 29 min; typed 344
  - Hovězí, Hořansko, točna → Hovězí, obec: ok; slots 15:15, real 12:52 15:15; exact / within 3 / all 1 / 1 / 4; 19 min; typed 374
  - Hovězí, obec → Hovězí, Hořansko, točna: ok; slots 15:47, real 14:56 15:47; exact / within 3 / all 1 / 1 / 6; 14 min; typed 406

### 644 Jablůnka-Vsetín-Zděchov

Hourly with one bus; every fourth Zděchov departure runs through Vsetín to Jablůnka, závod and back (17:00 / 18:10, 240 apart, also 21:00 / 22:10). One circuit every 240 of the real 15:37-19:26, all six slots exact.

- **644**, every 240, 1 bus, window 15:30-19:30
  - Vsetín, dopravní terminál → Zděchov, hotel: ok; slots 15:37, real 15:37 18:32; exact / within 3 / all 1 / 1 / 6; 24 min; typed 156
  - Zděchov, hotel → Vsetín, dopravní terminál: ok; slots 16:04, real 16:04 17:00; exact / within 3 / all 1 / 1 / 5; 26 min; typed 183
  - Vsetín, dopravní terminál → Zděchov, hotel: ok; slots 16:32, real 16:32; exact / within 3 / all 3 / 3 / 6; 24 min; typed 211
  - Zděchov, hotel → Jablůnka, záv.: ok; slots 17:00, real 17:00; exact / within 3 / all 2 / 2 / 3; 46 min; typed 239
  - Jablůnka, záv. → Zděchov, hotel: ok; slots 18:10, real 18:10; exact / within 3 / all 3 / 4 / 4; 46 min; typed 69
  - Zděchov, hotel → Vsetín, dopravní terminál: ok; slots 19:00, real 19:00; exact / within 3 / all 3 / 3 / 6; 25 min; typed 119

### 645 Huslenky,Uherská-Halenkov,Černé

One bus, about every 65 minutes at no repeating minute. Hourly at :34 / :10 is within 3 of every window trip (14:31, 15:37 / 14:07, 15:13), none exact; hourly at the real :32 / :07 fails. One bus as in reality.

- **645**, every 60, 1 bus, window 14:00-16:00
  - Huslenky, Uherská, konečná → Halenkov, Černé, konečná: ok; slots 14:34 15:34, real 14:31 15:37; exact / within 3 / all 0 / 5 / 6; 34 min; typed 33
  - Halenkov, Černé, konečná → Huslenky, Uherská, konečná: ok; slots 14:10 15:10, real 14:07 15:13; exact / within 3 / all 0 / 3 / 5; 21 min; typed 9

### 646 Huslenky,Kychová-Huslenky,žel.st.-Halenkov,Dinotice

Kychová about hourly at no repeating minute: station :55 exact at 14:55 and 15:55, Kychová :16 within 3 of 14:13, 15:19, 16:13. Dinotice every 90 at the real 13:30 / 13:39 and 15:00 / 15:10, both exact (window 13:00-15:30).

- **646**, every 60, 1 bus, window 14:00-16:00
  - Huslenky, železniční stanice → Huslenky, Kychová, ozdravovna: ok; slots 14:55 15:55, real 14:55 15:55; exact / within 3 / all 2 / 2 / 10; 11 min; typed 54
  - Huslenky, Kychová, ozdravovna → Huslenky, železniční stanice: ok; slots 14:16 15:16, real 14:13 15:19; exact / within 3 / all 0 / 3 / 11; 12 min; typed 15
- **646 Dinotice**, every 90, 1 bus, window 13:00-15:30
  - Halenkov, střed → Halenkov, Dinotice, u Svrčinů: ok; slots 13:30 15:00, real 13:30 15:00; exact / within 3 / all 3 / 3 / 7; 8 min; typed 29
  - Halenkov, Dinotice, u Svrčinů → Halenkov, střed: ok; slots 13:39 15:09, real 13:39 15:10; exact / within 3 / all 2 / 3 / 7; 9 min; typed 38

### 647 Halenkov,střed-Nový Hrozenkov,Břežitá-Halenkov,Lušová

One bus 12:44-15:40. The 13:20 goes by Břežitá (no other bus). One circuit every 480 of the real 13:20-15:40 (three rounds, all exact).

- **647**, every 480, 1 bus, window 13:00-16:00
  - Halenkov, střed → Halenkov, Lušová, revír: ok; slots 13:20, real 13:20; exact / within 3 / all 1 / 1 / 2; 16 min; typed 259
  - Halenkov, Lušová, revír → Halenkov, střed: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 2; 10 min; typed 279
  - Halenkov, střed → Halenkov, Lušová, revír: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 2; 9 min; typed 319
  - Halenkov, Lušová, revír → Halenkov, střed: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 1; 10 min; typed 329
  - Halenkov, střed → Halenkov, Lušová, revír: ok; slots 15:20, real 15:20; exact / within 3 / all 1 / 1 / 1; 9 min; typed 379
  - Halenkov, Lušová, revír → Halenkov, střed: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 2; 10 min; typed 389

### 648 Nový Hrozenkov,Vranča-Velké Karlovice,Miloňov

Vranča hourly :08 / :30, exact. Miloňov every 240 at 15:20 / 15:30 (11:20 / 11:30 also exact); the 15:30 bus runs on as 661 (M row, once).

- **648**, every 60, 1 bus, window 15:30-17:30
  - Nový Hrozenkov, točna → Nový Hrozenkov, Vranča, konečná: ok; slots 16:08 17:08, real 16:08 17:08; exact / within 3 / all 6 / 7 / 13; 11 min; typed 7
  - Nový Hrozenkov, Vranča, konečná → Nový Hrozenkov, točna: ok; slots 15:30 16:30, real 15:30 16:30; exact / within 3 / all 7 / 7 / 10; 14 min; typed 29
- **648 Miloňov**, every 240, 1 bus, window 15:00-16:00
  - Velké Karlovice, rozcestí Soláň → Velké Karlovice, Miloňov, hotel: ok; slots 15:20, real 15:20; exact / within 3 / all 2 / 2 / 3; 9 min; typed 139
  - Velké Karlovice, Miloňov, hotel → Velké Karlovice, rozcestí Soláň: ok; slots 15:30, real 15:30; exact / within 3 / all 2 / 2 / 3; 9 min; typed 149

### 649 Karolinka, Stanovnice-Velké Karlovice, Pluskovec-Velké Karlovice, Tísňavy

One bus, a different road each time; its afternoon 12:42-16:15 as one circuit every 240, all five slots exact. The second bus (15:22, 16:22, 16:58) is off (FEWER on Soláň -> Světlá).

- **649**, every 240, 1 bus, window 12:30-16:30
  - Velké Karlovice, rozcestí Soláň → Velké Karlovice, Podťaté, Světlá: FEWER; slots 12:42, real 12:42 14:20 15:22 16:22; exact / within 3 / all 1 / 1 / 7; 36 min; typed 221
  - Velké Karlovice, Podťaté, Světlá → Karolinka, Stanovnice, Spálená: ok; slots 13:23, real 13:23; exact / within 3 / all 1 / 1 / 1; 33 min; typed 22
  - Karolinka, Stanovnice, Spálená → Velké Karlovice, Podťaté, Světlá: ok; slots 14:00, real 14:00; exact / within 3 / all 2 / 2 / 3; 44 min; typed 59
  - Velké Karlovice, Podťaté, Světlá → Karolinka, Stanovnice, Spálená: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 1; 52 min; typed 119
  - Karolinka, Stanovnice, Spálená → Velké Karlovice, rozcestí Soláň: ok; slots 15:55, real 14:00 15:55; exact / within 3 / all 1 / 1 / 4; 20 min; typed 174

### 100 Valašské Klobouky-Horní Lideč-Vsetín

Detour timetable to 12 Jun 2027. One afternoon round, Vsetín 14:45 / Valašské Klobouky 16:30, every 480; no shorter interval fits both ends. Študlov has no other afternoon bus.

- **100**, every 480, 1 bus, window 14:30-16:45
  - Vsetín, dopravní terminál → Valašské Klobouky, autobusová stanice: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 2; 60 min; typed 344
  - Valašské Klobouky, autobusová stanice → Vsetín, dopravní terminál: ok; slots 16:30, real 16:30; exact / within 3 / all 1 / 1 / 5; 55 min; typed 449

### 102 Valašské Klobouky-Horní Lideč-Francova Lhota,Pulčín

Every 120: Pulčín 13:35, 15:35 exact; towards Pulčín the buses from Valašské Klobouky pass Horní Lideč at 13:12 and 15:10. Model hour 14:00 (13:00-15:00), its busiest hours.

- **102**, every 120, 1 bus, window 13:30-15:30
  - Horní Lideč, u železniční stanice → Francova Lhota, Pulčín: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 2 / 5; 15 min; typed 9
  - Francova Lhota, Pulčín → Horní Lideč, u železniční stanice: ok; slots 13:35, real 13:35; exact / within 3 / all 2 / 2 / 5; 14 min; typed 34

### 502 Valašské Klobouky-Horní Lideč-Lačnov

Detour timetable to 12 Jun 2027. About hourly at no repeating minute; every 180 with two slots (14:45, 15:35 / 15:00, 16:00) is exact in 14:00-16:00 and exact 4 and 3 times a day; hourly :48 / :02 failed.

- **502**, every 180, 1 bus, window 14:00-16:00
  - Horní Lideč, železniční stanice → Lačnov, Kozinec: ok; slots 14:45 15:35, real 14:45 15:35; exact / within 3 / all 4 / 6 / 10; 12 min; typed 104 154
  - Lačnov, Kozinec → Horní Lideč, železniční stanice: ok; slots 15:00, real 14:04 15:00; exact / within 3 / all 3 / 6 / 13; 11 min; typed 119 179

### 001101 Vsetín-Horní Lideč-Střelná-Púchov

Coach to Púchov, Czech part (Vsetín - Střelná, 9 stops). Every 240: Vsetín 12:00, 16:00 exact; Střelná 16:12 exact, 20:11 and 12:02 within 1 and 10. Two coaches, as the real ones turn in Slovakia.

- **001101**, every 240, 2 buses, window 15:30-17:30
  - Vsetín, dopravní terminál → Střelná, Jednota: ok; slots 16:00, real 16:00; exact / within 3 / all 2 / 2 / 4; 36 min; typed 179
  - Střelná, Jednota → Vsetín, dopravní terminál: ok; slots 16:12, real 16:12; exact / within 3 / all 1 / 2 / 4; 36 min; typed 191

## Found in the data

- 940831 (RETROBUS, named Horní Bečva - Rožnov - Brno) runs on Tuesdays only Olomouc 21:05 - Brno and back 22:35, with no stop in okres Vsetín: not on this sheet (plan correction).
- 001101 Vsetín - Púchov has no customs stop in the export; the trips are cut at the last Czech stop (Střelná) by the stop country. One trip (582) lists two Valašská Polanka stops a minute out of tariff order; the reader now starts a new day only when the clock falls by more than 12 hours.
- The town lines spell some regional stops another way; `stop_name_fixed` gives them one name: Valašské Meziříčí, Žel.st. / Za drahou / Sokolovna / Rozc.k nem., Vsetín, Jasenice VIII / XV. Krhová and Poličná on MHD 1 are their own municipalities and keep their names.
- Every line is new on this sheet: the plan has no card and the built register no entry for it.
- Several lines have two or three licences for one line number (947120 + 948120 + 943120 is 120); their trips are read together.

## Not checked

- Plates: there is no vehicle source yet; the one-off M-row pairs above and the Valašské Meziříčí town-line chains are the first to check.
- Whether the export holds every trip: scope.json counts come from the same export.
- Guaranteed connections, timed hubs and stands.
- The sheet page: 04_roster and 06_render were not run.

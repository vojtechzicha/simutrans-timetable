# Method check, Mladá Boleslav (city), 17 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026 (`cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip`; the city-transport export holds none of the 23 DPMB licences), Tue 15 Dec 2026. Each licence was read from its version valid that day (265131, 265141, 265161, 265162: the version from 5 Oct 2026, the later "valid from"); the trip counts equal `scope.json`. Every trip of 15 Dec runs on every school workday checked (14-18 Dec 2026, 12 Jan 2027); 34, 62 and some trips of 33, 60, 71, 20, 40 do not run in the school holidays (29 Oct, 23 Dec), which are not ordinary workdays. Written by `authoring/write_method_check.py`.

Mladá Boleslav is a small-town network: every line is read over the whole day at its core points (bus schedule method v4). A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 23 licences. 19 lines are modelled on 16 cards as 20 Simutrans lines, 25 buses; 31, 73, 80 and H are left out (Left out on the page).
- 63 timed legs: 62 pass Step 4, 1 do not: 62 FEWER (62: its two counter-direction loops, a variant in the other stop order, listed on the card); explained under the lines.
- Model hours: every line runs at its rule anchor (lib.line_anchor) except where noted: 60 (anchor 16:00 set by hand, the part-trips rule) and the every-480 circuits (61, 62, 42, 33, 30, 40 + 41, 41, 70 + 72, 20 + 70, 20 + 70 Škoda), whose window is the circuit itself. The first design's hand windows on C, 71, 50, RA and RA Albert Radouč are gone (review of 17 Dec): C and 71 changed, the others kept their values.
- How a pattern is chosen (second review of 17 Dec, the same for every line): where a single-slot interval passes Step 4 at the rule window with every window slot exact and is an interval the trips keep, it is typed (bus-sheets.md: a multi-slot row on a long interval only where no simpler interval passes; never every 480 where the trips have a shorter interval): A, B, C (every 60 at :25), RA, RA Albert Radouč, 34, 50 (every 60), 60 (every 45); RB's two slots an hour are its real :05 / :45 and :10 / :30. Where none does, the bus is typed as it runs, every 480: every real departure of the leg in the model window is on a slot (62: not its two loops the other way round, a variant), no slot 13:00-19:00 is without a bus, the row needs no more buses than the real line, and among such rows the most exact over the day wins (71, 61, 62, 42, 33, 30 and the joint circuits). For 61, 62, 42, 33 and 30 a single-slot interval exact in the window exists only because the window holds one or two of their departures; none is an interval the trips keep: at most 4 of a leg's trips of the day are on it (61 every 80 at :05 out, 4 of 12, with 13:25 and 14:45 empty; 61 back nothing beyond 1 of 11; 62 2, 42 and 33 1), against 14 of 20 for C and 8 of 12 out and 5 of 6 back for 50, the same interval exact both ways.
- Coverage: 121 stops served 13:00-19:00, 120 on a line; exception: Mladá Boleslav, zimní stadion (only H, ice-hockey match days).
- branch_check: two legs read at a midpoint (50 core_to Vinec, dolní část; 33 core_to Na výstavišti), both ok. path_check: 50 (12:59), 61 (13:10, 14:15). passing_check: ONE WAY on 60 and 30. All explained under their lines.
- Claims check (`audit-claims.txt`): no real trip within 3 min of two typed slots; no typed slot 13:00-19:00 without a real trip inside its line's window; 18 such slots outside the windows (the pattern repeating beyond the hours it stands for). The page's To check list names those from 12:30 to 18:30; the later ones (50 18:59) are the same patterns an hour on.
- The longest stop list has 206 entries (40 + 41; the limit is 255).

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| A | 30 | 3 | 4 | 4 (from 13:00) | 40 |
| B | 60 | 2 | 2 | 1 (from 13:00) | 69 |
| C | 60 | 1 | 2 | 2 (from 13:00) | 26 |
| RA | 60 | 1 | 2 | 4 (from 13:00) | 17 |
| RA Albert Radouč | 60 | 1 | 2 | 4 (from 13:00) | 17 |
| RB | 60 | 2 | 4 | 4 (from 13:00) | 25 |
| 34 | 60 | 1 | 2 | 2 (from 13:00) | 25 |
| 71 | 360 | 2 | 1.33 | 2 (from 13:30) | 56 |
| 50 | 60 | 1 | 2 | 2 (from 13:00) | 26 |
| 60 | 45 | 1 | 1.33 | 2.5 (from 14:30) | 37 |
| 61 | 480 | 1 | 1.5 | 2.5 (from 14:10) | 16 |
| 62 | 480 | 1 | 0.88 | 1.5 (from 13:00) | 41 |
| 42 | 480 | 1 | 1 | 2 (from 14:00) | 32 |
| 33 | 480 | 1 | 0.75 | 1.5 (from 13:00) | 17 |
| 30 | 480 | 1 | 0.38 | 1.5 (from 15:10) | 67 |
| 40 + 41 | 480 | 1 | 1.62 | 2.5 (from 13:40) | 46 |
| 41 | 480 | 1 | 0.5 | 2.5 (from 13:40) | 24 |
| 70 + 72 | 480 | 1 | 1 | 2.5 (from 15:30) | 40 |
| 20 + 70 | 480 | 1 | 1 | 2.5 (from 15:30) | 26 |
| 20 + 70 Škoda | 480 | 1 | 0.88 | 2.5 (from 15:30) | 44 |

All lines are run by Dopravní podnik Mladá Boleslav (DPMB). No vehicle source was read (DPMB is not on the PID live map; the 15 and 16 Dec poll folders are empty); the buses are left to the coordinator (`kraj/roster.py`).

## Buses that change line

Evidence available: no DPMB version has a Navaznosti table, there is no course number and no vehicle record, so only the timetable minutes: arrivals of one line followed by departures of another where the first line does not leave that stop again within 30 min (a stop where A only arrives and B only leaves), and the balance of arrivals and departures per line at every terminus (autobusové stanoviště and Václava Klementa counted as one), 12:00-19:30 and over the day.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 70 → 72 → 70 | Hrdlořezy, u kapličky | 70 arrives 12:49, 72 leaves 12:52 and 70 has no departure there until 15:02; 72 arrives 14:47, 70 leaves 15:02. Evening the same (70 in 20:44, 72 out 20:47), morning 72 → 70 at 5:42/5:47 and 6:12/6:15. Each shift change, every 480. | Yes: 70 + 72, 1 bus. |
| 70 ⇄ 20 | Josefův Důl | 70 arrives 13:56 and 16:46, 20 leaves 13:57 and 16:47 (70 next leaves 17:20, 20 had no bus there); 20 arrives 17:20, 70 leaves 17:20 (and 5:20/5:20 in the morning). Both ways in the afternoon. | Yes: 20 + 70 and 20 + 70 Škoda, 1 bus each; which of the two takes which trip is a choice, the trips are each typed once. |
| 40 → 41 → 40 | autobusové stanoviště / Václava Klementa | 40 arrives 12:18, 41 leaves 12:20 (40 next leaves 13:47, 41 had arrived last at 8:20); evening 20:16 / 20:20; 41 back 15:20, 40 leaves Václava Klementa 15:32. Every shift change. | Yes: 40 + 41, 1 bus. |
| B → 34 | autobusové stanoviště | B arrives :24 and 34 leaves :30, 7 of 7 (national scan: 6 of 6). The first afternoon 34 (12:30) has no 34 arrival before it, only B at 12:24, and the last 34 (18:30) ends at Sahara náměstí. But 34's own bus also arrives at :24 for every later :30, and B's two buses wait :24 to :15 all morning when 34 does not run; the bus count is 3 either way (B 2 + 34 1, or one every-60 circuit B + 34 of 3). | No, two lines; B + 34 as one circuit is on the page's To check (review of 17 Dec): nothing shows which bus takes the :30. |
| B → 62 | autobusové stanoviště | 12:24/12:25, 13:24/13:25: 62 has its own bus back at 12:57 and 13:06. | No: two trips, chance. |
| 31 → 62, 33 → 62, 73 → 34, 41 → 34, 20 → 61 | autobusové stanoviště | One or two trips each, at the :24-:30 pulse. | No. |
| 20 ⇄ 60 | Městský stadion | 20 in 17:06, 60 out 17:12; 60 turns its own bus (in 17:04, out 17:12). Morning 7:39/7:45, 10:29/10:30 only. | No. |
| RA → 50 | Radouč PARK | 22:20/22:25 only. | No. |
| B → 260467, B → 260775; 260712, 260731, 631723 → 34 | autobusové stanoviště (regional lines, Mladoboleslavsko, Mělnicko, Hradecko · Jičínsko sheets) | National scan: B in :24 then 260467 out 13:30, 15:30, 16:30, 18:30 and 260775 out 13:35, 15:35, 16:35, 17:35, 18:35; 260712 in 13:16, 15:16, 16:16, 17:16, 260731 in 13:15, 14:15, 16:15, 18:15, 631723 in 13:15, 14:15, 16:15, 18:15, then 34 out at :30. Other operators (ARRIVA STŘEDNÍ ČECHY, ČSAD Střední Čechy, BusLine KHK); DPMB runs no licence but these 23. | No: connections at the bus station, not one bus. |

## Line by line

### A A Kosmonosy,nemocnice-Hlavní nádraží

A: every 30 at both ends all day (Kosmonosy :00 :30, hlavní nádraží :15 :45; 28 of 28 and 27 of 28 exact 5:00-23:00). The window (15:30-17:30) is exact. Real gaps: no 12:30 and 18:30 from Kosmonosy, no 15:15 from hlavní nádraží; those slots are on the page's To check list. 40 min each way, 5-min turns: 3 buses.

- **A**, every 30, 3 buses, window 15:30-17:30
  - Kosmonosy, nemocnice → Mladá Boleslav, hlavní nádraží: ok; slots 15:30 16:00 16:30 17:00, real 15:30 16:00 16:30 17:00; exact / within 3 / all 28 / 28 / 28; 40 min; typed 29
  - Mladá Boleslav, hlavní nádraží → Kosmonosy, nemocnice: ok; slots 15:45 16:15 16:45 17:15, real 15:45 16:15 16:45 17:15; exact / within 3 / all 27 / 27 / 28; 40 min; typed 14

### B B Autobusové stanoviště-Olympia-Autobusové stanoviště

B: one trip an hour, Václava Klementa :15, a 69-minute loop to OLYMPIA ending at autobusové stanoviště :24 (18 of 19 exact; 21:45 is the evening extra). Every 60, 2 buses (69 + 2 empty + 49 wait). The loop starts and ends at two stops: both are in the stop list, the end is All off and the bus runs empty to Václava Klementa (no alias). Variants without Bazén Štěpánka, Electro World or Albert Jičínská + WDP Breno run only before 9:15 and from 21:15.

- **B**, every 60, 2 buses, window 15:30-17:30
  - Mladá Boleslav, Václava Klementa → Mladá Boleslav, autobusové stanoviště: ok; slots 16:15 17:15, real 16:15 17:15; exact / within 3 / all 18 / 18 / 19; 69 min; typed 14
  - Mladá Boleslav, autobusové stanoviště → Mladá Boleslav, Václava Klementa: not timed (empty, no stops on the way, 2 min)

### C C Komenského náměstí-Na Radouči-Komenského náměstí

C: Komenského náměstí 5:25-18:25 (12:25-15:25 every 30, then 16:25, 16:55, 17:25, 18:25; morning 5:25-7:25 every 30). The rule anchor is 16:00 (lib.line_anchor: 4 departures 13:50-15:50 against 3 in 15:00-17:00, within one), window 15:30-17:30 with 16:25, 16:55, 17:25. The first design set the window by hand to 12:30-15:30 for every 30; at the rule window every 30 fails Step 4 (15:55 has no bus, 3 of 4 = 75 %). Every 60 at :25 passes with both window slots exact (16:25, 17:25) and is the only one-minute interval that does: typed (see "How a pattern is chosen"). 14 of the 20 departures of the day are on it, 7 of the 11 of 12:00-19:00, no slot without a bus; off the pattern the :55 trips (12:55, 13:55, 14:55, 16:55; 5:55, 6:55). Full search, rule window, one real trip per slot: every 120 with :25 / :55 / 1:25 (:25 every hour, :55 in even hours) has 18 exact and no empty slot 12:30-18:30, 1 bus; every 240 with seven slots 20 exact but 17:55 without a bus; every 90 with two slots 13, 17:55 empty. The every 120 row is on To check as the other way (the second review of 17 Dec: bus-sheets.md allows a multi-slot row on a long interval only where no simpler interval passes, and every 60 passes). One bus: 26 min + 2 empty to Komenského náměstí + 2 min = 30, the real turn. The loop ends at 9. května u parkoviště, a different stop from where it starts: both listed, All off + empty run. No trip runs 9. května u parkoviště → Komenského náměstí, so the 2 min of the empty run are assumed (Na výstavišti → Komenského náměstí is 2 on 70). Checked 21 Dec 2026 against DPMB's line map (Schéma MHD, dpmlb.cz): it marks 9. května u parkoviště as the end of C and Komenského náměstí, next to it, as the start; the bus really runs empty between them.

- **C**, every 60, 1 bus, window 15:30-17:30
  - Mladá Boleslav, Komenského náměstí → Mladá Boleslav, 9. května u parkoviště: ok; slots 16:25 17:25, real 16:25 16:55 17:25; exact / within 3 / all 14 / 14 / 20; 26 min; typed 24
  - Mladá Boleslav, 9. května u parkoviště → Mladá Boleslav, Komenského náměstí: not timed (empty, no stops on the way, 2 min)

### RA RA Radouč Park-Na výstavišti-Hlavní nádraží

RA: two buses, each once an hour (hlavní nádraží :05 to Radouč PARK and back :45; :25 to Albert Radouč and back :05). Albert Radouč has only this line and its trips run 4 out and 4 back 13:00-19:00 at one minute: a branch of its own (rule: 3 each way). Each every 60, 1 bus, all window slots exact, at the rule window 15:30-17:30 (the hand window 15:00-17:00 of the first design is gone; no typed value changed). Every 60 is a single-slot interval exact on every window slot that the trips keep (18 of 28 and 17 of 27 exact over the day), so it is typed by the rule in "How a pattern is chosen"; the full search finds multi-slot rows with more exact hits (every 360 with eight slots, 24 and 22, taking in the Albert bus's trips to Radouč PARK), which that rule does not use (earlier notes said every 60 ranks first; by exact count it does not). The Albert bus runs to Radouč PARK from 12:25 to 14:05 and from 18:25: those trips (13:25, 18:25 out; 13:05, 14:05, 19:05 back) are off the RA slot (20 min) and on the To check list as empty Albert slots 13:05, 14:05, 13:25, 18:25.

- **RA**, every 60, 1 bus, window 15:30-17:30
  - Mladá Boleslav, hlavní nádraží → Mladá Boleslav, Radouč PARK: ok; slots 16:05 17:05, real 16:05 17:05; exact / within 3 / all 18 / 18 / 28; 17 min; typed 4
  - Mladá Boleslav, Radouč PARK → Mladá Boleslav, hlavní nádraží: ok; slots 15:45 16:45, real 15:45 16:45; exact / within 3 / all 17 / 17 / 27; 17 min; typed 44
- **RA Albert Radouč**, every 60, 1 bus, window 15:30-17:30
  - Mladá Boleslav, hlavní nádraží → Mladá Boleslav, Albert Radouč: ok; slots 16:25 17:25, real 16:25 17:25; exact / within 3 / all 8 / 8 / 8; 17 min; typed 24
  - Mladá Boleslav, Albert Radouč → Mladá Boleslav, hlavní nádraží: ok; slots 16:05 17:05, real 16:05 17:05; exact / within 3 / all 8 / 8 / 8; 17 min; typed 4

### RB RB Fórum-Na výstavišti-Olympia

RB: Forum :05 :45, OLYMPIA :10 :30 all day (35 of 35 exact each way). Two buses, each one round an hour with a 0-minute turn at OLYMPIA (lay 0, as the real timetable) and 10 min at Forum. Every 60 with two slots, 2 buses.

- **RB**, every 60, 2 buses, window 15:30-17:30
  - Mladá Boleslav, Forum → Mladá Boleslav, OLYMPIA: ok; slots 15:45 16:05 16:45 17:05, real 15:45 16:05 16:45 17:05; exact / within 3 / all 35 / 35 / 35; 25 min; typed 4 44
  - Mladá Boleslav, OLYMPIA → Mladá Boleslav, Forum: ok; slots 15:30 16:10 16:30 17:10, real 15:30 16:10 16:30 17:10; exact / within 3 / all 35 / 35 / 35; 25 min; typed 9 29

### 34 34 Sahara, náměstí - Bezděčín - Dubce - Autobusové stanoviště

34: hourly 12:30-18:30 (aut. st. :30, Sahara :00), all exact; the morning 6:45 and 7:45 are off the window. School days only (none of its trips runs on 29 Oct or 23 Dec). 1 bus, 6 and 5 min turns.

- **34**, every 60, 1 bus, window 15:30-17:30
  - Mladá Boleslav, autobusové stanoviště → Mladá Boleslav, Sahara náměstí: ok; slots 15:30 16:30, real 15:30 16:30; exact / within 3 / all 7 / 7 / 9; 25 min; typed 29
  - Mladá Boleslav, Sahara náměstí → Mladá Boleslav, autobusové stanoviště: ok; slots 16:00 17:00, real 16:00 17:00; exact / within 3 / all 6 / 6 / 8; 24 min; typed 59

### 71 71 Sídliště Na Slavoji-Bradlec-Sídliště Na Slavoji

71: a 56-minute one-way loop from sídliště Na Slavoji (the 14:14 61 min), all on one stop sequence. Afternoon 12:34, 13:36, 14:14, then every 30 14:54-16:24, then hourly 17:04, 18:04, 19:04 (14:54 and 15:54 school days only); hourly at :34 in the morning. Rule anchor 16:00 (4 departures 14:50-16:50 against 3 in 15:00-17:00, within one), window 15:30-17:30 with 15:54, 16:24, 17:04. The first design set the window by hand to 14:30-16:30 for every 30; at the rule window every 30 fails (16:54, 17:24 empty, 50 %), and so does every 60 at any minute (:24: 17:24 is 20 min from 17:04; :54, :04 likewise). The only one-minute interval that passes is every 72 at :16 / :18 (15:52 or 15:54 and 17:04 in the window), and it puts 1 departure of the day on its slot and leaves 13:28, 14:40, 18:16 without a bus: no interval the trips have, so the bus is typed as it runs (see "How a pattern is chosen"). Full search (every allowed interval, 1-8 slots drawn from the whole day's departures, rule window, one real trip per slot): every 480 with the eight loops 13:36-18:04 types every afternoon loop from 13:36 exact, no typed slot 13:00-19:00 without a bus, 8 exact over the day, 2 buses (13:36 and 14:14 overlap, as real). Patterns with more exact hits over the day gain them in the morning and lose the afternoon the pattern stands for: every 240 with eight slots (11 exact) leaves 5 to 8 slots 12:30-18:30 without a bus and needs 3 to 4 buses; every 360 with eight slots (10 exact, 6:04 and 6:34 among them, 2 buses) leaves the 17:04, a window departure, off and types 18:34 and 19:36 where no bus runs; every 160 with three slots (5 exact) leaves 13:14, 13:44, 14:24 without a bus. The same eight loops every 360 (third review, 18 Dec) type every window departure, leave no slot 13:00-19:00 without a bus (the repeats fall at 7:36-12:04 and 19:36-0:04), need the same 2 buses and are more exact over the day: 9 exact (6:04 is 18:04 less 12 hours, a school-day trip that runs that day) and 10 within 3 min, against 8 and 9 for every 480. Typed: every 360, the eight loops; 12:34 and 19:04 off the pattern. On To check as the cheaper option: every 72 (13:28, 14:40, 15:52, 17:04, 18:16), 1 bus, which passes Step 4 at the rule window (17:04 exact, 15:52 2 min before 15:54) but leaves 14:14, 14:54, 15:24, 16:24 and 18:04 without a slot. The evening loops from Na výstavišti (20:45 on) are a short form of the same loop.

- **71**, every 360, 2 buses, window 15:30-17:30
  - Mladá Boleslav, sídliště Na Slavoji → Mladá Boleslav, sídliště Na Slavoji: ok; slots 15:54 16:24 17:04, real 15:54 16:24 17:04; exact / within 3 / all 9 / 10 / 20; 56 min; typed 35 73 113 143 173 203 243 303

### 50 50 Radouč Park-Vinec,požární zbrojnice

50: Radouč PARK :28 and Vinec :59 hourly 12:28-14:28 (and 5:28, 6:28, 20:28, 21:28), then every two hours (15:58 to Vinec, dolní část, 17:58; back 16:32 from dolní část, 18:29). Rule anchor 13:50 (busiest two hours 13:20-15:20, 4 departures against 2 in 15:00-17:00), window 13:20-15:20 (the hand window 12:30-15:00 of the first design is gone). Every 60 :28 / :59 passes with every window slot exact and is the interval the trips have: typed (see "How a pattern is chosen"); 8 exact out and 5 back over the day, 1 bus. The two-hourly trips are off the pattern (30 min) and the empty slots 15:28-18:59 are on the To check list. Earlier notes said every 60 "ranks first" in the search; it does not by exact count (second review of 17 Dec): typed as it runs, every 480 (Radouč PARK 12:28, 13:28, 14:28, 15:58, 17:58, back 12:59, 13:59, 14:59, 16:32, 18:29) also passes, has 9 and 7 exact, no empty slot and 1 bus, but needs the dolní část road for 15:58 and 16:32: on To check as the other way. Read with core_to Vinec, dolní část so the 15:58 counts. path_check: the 12:59 goes back by Staroměstské náměstí (named on the card); those stops are on A, RA, 40, 42 and 60.

- **50**, every 60, 1 bus, window 13:20-15:20
  - Mladá Boleslav, Radouč PARK → Vinec, požární zbrojnice: ok; slots 13:28 14:28, real 13:28 14:28; exact / within 3 / all 8 / 9 / 12; 26 min; typed 27
  - Vinec, požární zbrojnice → Mladá Boleslav, Radouč PARK: ok; slots 13:59 14:59, real 13:59 14:59; exact / within 3 / all 5 / 5 / 6; 24 min; typed 58

### 60 60 Městský stadion-Čejetice-Podlázky-Městský stadion

60: from 15:42 a 37-minute loop from Městský stadion every 45 exactly (15:42, 16:27, 17:12; 18:40 and 19:27 within 2 and 0 of the slots). The busiest two hours (14:30-16:30) hold the Podlázky part-trips (12:47, 14:32, 15:22 out, 12:53, 15:02 back, a second bus at 12:47-13:13 and 15:22-15:48) and the 13:45 round to Václava Klementa, whose stops are all on the loop, so the model hour is set to 16:00 (rule: anchor where the line's own pattern runs). Every 45, 1 bus. The 16:27 runs the loop the other way (by Jaselská first): named on the card; Česana and náměstí Míru (on that road only) are on 50 and A. passing_check ONE WAY at Čejetice, hřiště: these part-trips, named on the card.

- **60**, every 45, 1 bus, window 15:30-17:30
  - Mladá Boleslav, Městský stadion → Mladá Boleslav, Městský stadion: ok; slots 15:42 16:27 17:12, real 15:42 16:27 17:12; exact / within 3 / all 6 / 8 / 15; 37 min; typed 26

### 61 61 Autobusové stanoviště-Michalovice

61: one bus, 6 trips each way 12:05-17:40 with gaps of 50 to 80 min. Every 60 fails Step 4 (:05 and :15 each leave a window slot 10 min off); every 480 with the six real minutes each way passes and is exact, 1 bus (14 min out, the 17:25 trip; 1-min turn at Michalovice 17:39/17:40 as real). path_check: the 13:10 and 14:15 go round by Debř, škola and u hřbitova (named on the card; those stops are on 62 and 20 + 70).

- **61**, every 480, 1 bus, window 12:00-18:00
  - Mladá Boleslav, autobusové stanoviště → Mladá Boleslav, Michalovice: ok; slots 12:05 13:10 14:15 15:15 16:05 17:25, real 12:05 13:10 14:15 15:15 16:05 17:25; exact / within 3 / all 6 / 7 / 12; 14 min; typed 24 184 249 314 374 424
  - Mladá Boleslav, Michalovice → Mladá Boleslav, autobusové stanoviště: ok; slots 12:22 13:38 14:44 15:41 16:31 17:40, real 12:22 13:38 14:44 15:41 16:31 17:40; exact / within 3 / all 6 / 6 / 11; 16 min; typed 39 201 277 343 400 450

### 62 62 Autobusové stanoviště-Podlázky-Michalovice-Debř

62: a 41-minute loop from autobusové stanoviště, 12:25, 13:25, 14:40, 15:35, 16:45, 17:55, 19:05, plus 12:15 and 14:05 the other way round on a second bus. School days only. No interval: every 72 fits 15:35-19:05 within 4 min but misses 13:25 and 14:40 by 16 and 19 min in the busiest two hours. Every 480 with the seven loops, exact, 1 bus. Step 4 FEWER: 7 slots against 9 real departures; the two missing are the counter-direction loops (same stops in reverse), listed on the card, not given a second bus (rule: a variant whose stops are all on a line gets no line).

- **62**, every 480, 1 bus, window 12:00-19:30
  - Mladá Boleslav, autobusové stanoviště → Mladá Boleslav, autobusové stanoviště: FEWER; slots 12:25 13:25 14:40 15:35 16:45 17:55 19:05, real 12:15 12:25 13:25 14:05 14:40 15:35 16:45 17:55 19:05; exact / within 3 / all 7 / 7 / 11; 41 min; typed 54 124 204 264 339 394 464

### 42 42 Havlíčkova, Foky-Nepřevázka, TI Auto

42: one bus all afternoon (13:00-18:39), 4 trips each way at no regular interval (out 13:00, 14:50, 15:55, 17:09: 110, 65 and 74 min apart; back 14:10, 15:26, 16:26, 18:08: 76, 60 and 102; only TI Auto 15:26 and 16:26 share a minute) and on three roads (by Industry Park and CTP at the shift change, straight, by CTP). Industry Park and CTP have no other modelled line (73 is left out). Every 480 as a circuit of the eight real trips, each on its own road; all exact; 13:00 + 8 h = 21:00 is a real trip too. 1 bus.

- **42**, every 480, 1 bus, window 13:00-18:40
  - Mladá Boleslav, Havlíčkova FOKY → Nepřevázka, TI Auto: ok; slots 13:00, real 13:00; exact / within 3 / all 3 / 3 / 3; 31 min; typed 239
  - Nepřevázka, TI Auto → Mladá Boleslav, Havlíčkova FOKY: ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 3; 32 min; typed 309
  - Mladá Boleslav, Havlíčkova FOKY → Nepřevázka, TI Auto: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 2; 26 min; typed 349
  - Nepřevázka, TI Auto → Mladá Boleslav, Havlíčkova FOKY: ok; slots 15:26, real 15:26; exact / within 3 / all 1 / 1 / 2; 27 min; typed 385
  - Mladá Boleslav, Havlíčkova FOKY → Nepřevázka, TI Auto: ok; slots 15:55, real 15:55; exact / within 3 / all 1 / 1 / 2; 26 min; typed 414
  - Nepřevázka, TI Auto → Mladá Boleslav, Havlíčkova FOKY: ok; slots 16:26, real 16:26; exact / within 3 / all 1 / 1 / 2; 27 min; typed 445
  - Mladá Boleslav, Havlíčkova FOKY → Nepřevázka, TI Auto: ok; slots 17:09, real 17:09; exact / within 3 / all 1 / 1 / 1; 31 min; typed 8
  - Nepřevázka, TI Auto → Mladá Boleslav, Havlíčkova FOKY: ok; slots 18:08, real 18:08; exact / within 3 / all 1 / 1 / 1; 31 min; typed 67

### 33 33 Autobusové stanoviště-Jemníky

33: one bus, 3 trips each way 12:58-16:27 (17 to 20 and 15 min). The 13:55 ends at Na výstavišti, one stop short (read with core_to). Every 480 with three slots each way, exact, 1 bus; the 13:38 arrives 13:55 and leaves at once, as real (lay 0, its own 17-min running time). The evening 19:28 / 19:45 are off the pattern. branch_check: the 13:55 is the "path" trip (ends one stop short), fine. Laurinova, u nadjezdu and Jemníky have only this line.

- **33**, every 480, 1 bus, window 12:30-16:30
  - Mladá Boleslav, autobusové stanoviště → Mladá Boleslav, Jemníky: ok; slots 12:58 13:38 15:53, real 12:58 13:38 15:53; exact / within 3 / all 3 / 3 / 7; 17 min; typed 237 277 412
  - Mladá Boleslav, Jemníky → Mladá Boleslav, autobusové stanoviště: ok; slots 13:19 13:55 16:12, real 13:19 13:55 16:12; exact / within 3 / all 3 / 3 / 7; 15 min; typed 258 294 431

### 30 30 Řepov-Na Radouči-Řepov

30: one bus runs the Dolní Stakory loop at 12:51, 14:01 and 15:19 (67, 70, 72 min; the 15:19 calls at ŠKODA Parts Center as well). The other afternoon trips are Řepov – town parts of the same loop (Václava Klementa 12:17 and 17:06, Řepov 16:40, 18:12, 19:12). No interval: every 72 or 80 misses by 4 to 8 min. Every 480 with the three loops, exact, 1 bus. passing_check ONE WAY at Parts Center: 15:19, 16:40, 18:12 (the stop is on 70 + 72).

- **30**, every 480, 1 bus, window 12:30-16:40
  - Dolní Stakory → Dolní Stakory: ok; slots 12:51 14:01 15:19, real 12:51 14:01 15:19; exact / within 3 / all 3 / 3 / 3; 67 min; typed 230 300 378

### 41 41 Zalužany-Sahara,náměstí

40 + 41, see Buses that change line. The bus of 40 runs 41 at the shift change, every 480 is the real period (12:20 and 20:20 out, 14:10 and 22:10 back at Škoda Hala M8; 40 at 11:32 and 19:32). Run apart (each line's own trips, real turns, empty runs between the town stops at real running times; the fewest chains that run them all), 40 and this 41 bus need 1 + 1 = 2 buses, together 1: the card says so. The second 41 bus (13:53 / 14:20, 15:38 / 16:04, 2 each way, school days only) runs exactly the stop sequences of the typed 41 legs (12:20 and 14:56), so it is that leg's own departures, not a variant: Step 4 failed (FEWER) on both 41 legs with it listed, and a passing pattern exists, so it is Simutrans line 41, every 480, 1 bus (method v4: if a passing pattern exists, use it); leaving it off (1 bus fewer) is on To check. 62's two counter-direction loops are different: they run the loop in the other stop order, a variant whose stops are all on 62. 40's 13:47 is a third bus (40 + 41 is at Škoda Hala M8 then): off the pattern, its stops all on 40 + 41.

- **40 + 41**, every 480, 1 bus, window 12:00-20:20
  - Mladá Boleslav, autobusové stanoviště → Mladá Boleslav, Sahara náměstí: ok; slots 12:20, real 12:20; exact / within 3 / all 2 / 2 / 2; 24 min; typed 199
  - Mladá Boleslav, Sahara náměstí → Kosmonosy, Škoda Hala M8: ok; slots 12:46, real 12:46; exact / within 3 / all 2 / 2 / 2; 44 min; typed 225
  - Kosmonosy, Škoda Hala M8 → Mladá Boleslav, Sahara náměstí: ok; slots 14:10, real 14:10; exact / within 3 / all 3 / 3 / 3; 44 min; typed 309
  - Mladá Boleslav, Sahara náměstí → Mladá Boleslav, autobusové stanoviště: ok; slots 14:56, real 14:56; exact / within 3 / all 1 / 1 / 2; 24 min; typed 355
  - Mladá Boleslav, autobusové stanoviště → Mladá Boleslav, Václava Klementa: not timed (empty, no stops on the way, 2 min)
  - Mladá Boleslav, Václava Klementa → Mladá Boleslav, autobusové stanoviště: ok; slots 15:32, real 13:47 15:32; exact / within 3 / all 1 / 1 / 3; 46 min; typed 391
  - Mladá Boleslav, autobusové stanoviště → Mladá Boleslav, Václava Klementa: not timed (empty, no stops on the way, 2 min)
  - Mladá Boleslav, Václava Klementa → Mladá Boleslav, Václava Klementa: ok; slots 16:24, real 16:24; exact / within 3 / all 1 / 1 / 1; 46 min; typed 443
  - Mladá Boleslav, Václava Klementa → Mladá Boleslav, autobusové stanoviště: ok; slots 17:12, real 17:12; exact / within 3 / all 1 / 1 / 3; 46 min; typed 11
  - Mladá Boleslav, autobusové stanoviště → Mladá Boleslav, Václava Klementa: not timed (empty, no stops on the way, 2 min)
  - Mladá Boleslav, Václava Klementa → Mladá Boleslav, autobusové stanoviště: ok; slots 18:32, real 18:32; exact / within 3 / all 2 / 2 / 2; 44 min; typed 91
  - Mladá Boleslav, autobusové stanoviště → Mladá Boleslav, Václava Klementa: not timed (empty, no stops on the way, 2 min)
  - Mladá Boleslav, Václava Klementa → Mladá Boleslav, autobusové stanoviště: ok; slots 19:32, real 19:32; exact / within 3 / all 2 / 2 / 2; 44 min; typed 151
- **41**, every 480, 1 bus, window 13:30-16:30
  - Mladá Boleslav, autobusové stanoviště → Mladá Boleslav, Sahara náměstí: ok; slots 13:53 15:38, real 13:53 15:38; exact / within 3 / all 2 / 2 / 3; 24 min; typed 292 397
  - Mladá Boleslav, Sahara náměstí → Mladá Boleslav, autobusové stanoviště: ok; slots 14:20 16:04, real 14:20 16:04; exact / within 3 / all 2 / 2 / 3; 24 min; typed 319 423

### 40 40 Autobusové stanoviště-Na Sahaře-Autobusové stanoviště

On the 40 + 41 card.


### 70 70 Komenského náměstí-Hrdlořezy,u kapličky

20 + 70 + 72, see Buses that change line. Three buses, each a 480 circuit of its real afternoon; every 20, 70 and 72 trip 12:15-18:50 is on one of them once (claims check: 0 doubles). Run apart, the same trips need 20: 2, 70: 2, 72: 1 = 5 buses (each line's own trips chained with real turns and empty runs between its own ends), against 3 together: the card says so. 70 + 72 and 20 + 70 Škoda repeat exactly into the real evening shift trips (20:15 / 20:47 / 22:08 and 20:30 / 20:50 / 22:10). Off: 70 at 19:05 and 19:42. The timetable does not say which of the two Josefův Důl buses takes which 20 trip; the split chosen needs the fewest empty runs and no tight turn: 20 + 70 waits at Městský stadion 14:16-15:18 and 15:55-17:02 and takes 15:18 / 15:36 and 17:02; 20 + 70 Škoda goes from autobusové stanoviště (15:14, All off) empty to Komenského náměstí (5 min: autobusové stanoviště → Na výstavišti 3 on 33, Na výstavišti → Komenského náměstí 2 on 70) for 16:20.

- **70 + 72**, every 480, 1 bus, window 12:00-18:15
  - Mladá Boleslav, Komenského náměstí → Hrdlořezy, u kapličky: ok; slots 12:15, real 12:15; exact / within 3 / all 2 / 2 / 3; 34 min; typed 194
  - Hrdlořezy, u kapličky → Mladá Boleslav, ŠKODA Parts Center: ok; slots 12:52, real 12:52; exact / within 3 / all 1 / 1 / 3; 40 min; typed 231
  - Mladá Boleslav, ŠKODA Parts Center → Hrdlořezy, u kapličky: ok; slots 14:08, real 14:08; exact / within 3 / all 3 / 3 / 3; 39 min; typed 307
  - Hrdlořezy, u kapličky → Mladá Boleslav, Komenského náměstí: ok; slots 15:02, real 15:02; exact / within 3 / all 1 / 1 / 4; 30 min; typed 361
  - Mladá Boleslav, Komenského náměstí → Hrdlořezy, u kapličky: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 3; 34 min; typed 399
  - Hrdlořezy, u kapličky → Mladá Boleslav, Komenského náměstí: ok; slots 16:22, real 16:22; exact / within 3 / all 1 / 1 / 2; 35 min; typed 441
  - Mladá Boleslav, Komenského náměstí → Hrdlořezy, u kapličky: ok; slots 17:05, real 17:05; exact / within 3 / all 1 / 1 / 1; 34 min; typed 4
  - Hrdlořezy, u kapličky → Mladá Boleslav, Komenského náměstí: ok; slots 17:42, real 17:42; exact / within 3 / all 1 / 1 / 2; 29 min; typed 41
- **20 + 70**, every 480, 1 bus, window 13:00-19:20
  - Mladá Boleslav, Komenského náměstí → Josefův Důl: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 2; 26 min; typed 269
  - Josefův Důl → Mladá Boleslav, Městský stadion: ok; slots 13:57, real 13:57; exact / within 3 / all 1 / 1 / 1; 19 min; typed 296
  - Mladá Boleslav, Městský stadion → Josefův Důl: ok; slots 15:18, real 15:18; exact / within 3 / all 1 / 1 / 2; 18 min; typed 377
  - Josefův Důl → Mladá Boleslav, Městský stadion: ok; slots 15:36, real 15:36; exact / within 3 / all 1 / 1 / 4; 19 min; typed 395
  - Mladá Boleslav, Městský stadion → Josefův Důl: ok; slots 17:02, real 17:02; exact / within 3 / all 1 / 1 / 2; 18 min; typed 1
  - Josefův Důl → Mladá Boleslav, Komenského náměstí: ok; slots 17:20, real 17:20; exact / within 3 / all 1 / 1 / 2; 26 min; typed 19
  - Mladá Boleslav, Komenského náměstí → Josefův Důl: ok; slots 18:20, real 18:20; exact / within 3 / all 1 / 1 / 3; 26 min; typed 79
  - Josefův Důl → Mladá Boleslav, Komenského náměstí: ok; slots 18:50, real 18:50; exact / within 3 / all 1 / 1 / 4; 26 min; typed 109
- **20 + 70 Škoda**, every 480, 1 bus, window 12:15-17:10
  - Mladá Boleslav, Městský stadion → Josefův Důl: ok; slots 12:30, real 12:30; exact / within 3 / all 2 / 2 / 3; 20 min; typed 209
  - Josefův Důl → Mladá Boleslav, Škoda Hala M5: ok; slots 12:50, real 12:50; exact / within 3 / all 2 / 2 / 2; 44 min; typed 229
  - Mladá Boleslav, Škoda Hala M5 → Josefův Důl: ok; slots 14:10, real 14:10; exact / within 3 / all 3 / 3 / 3; 41 min; typed 309
  - Josefův Důl → Mladá Boleslav, autobusové stanoviště: ok; slots 14:57, real 14:57; exact / within 3 / all 1 / 1 / 1; 17 min; typed 356
  - Mladá Boleslav, autobusové stanoviště → Mladá Boleslav, Komenského náměstí: not timed (empty, no stops on the way, 5 min)
  - Mladá Boleslav, Komenského náměstí → Josefův Důl: ok; slots 16:20, real 16:20; exact / within 3 / all 1 / 1 / 1; 26 min; typed 439
  - Josefův Důl → Mladá Boleslav, Městský stadion: ok; slots 16:47, real 16:47; exact / within 3 / all 1 / 1 / 2; 19 min; typed 466

### 20 20 Škoda Auto-Městský stadion-Josefův Důl

On the 20 + 70 + 72 card.


### 72 72 Škoda Parts Center-Hrdlořezy-Autobusové stanoviště

On the 20 + 70 + 72 card.


## Left out

- 31: Shift line to the Škoda plants, two buses at each shift change (Václava Klementa 13:04 to Kosmonosy, Škoda 14. brána and 13:11 to SAS Autosystemtechnik, back 14:05 and 14:13; the same at 5:00 and 21:00). Every stop is on 40 + 41 (Škoda Hala M8, 14. brána), 70 + 72 (SAS, Plazy, průmyslová, ŠKODA Parts Center), 30 and B.
- 73: Shift trips autobusové stanoviště 13:27 to Bezděčín, Industry Park, back 14:11 (also 5:10, 21:27, 22:10). Every stop is on 42 (Industry Park, CTP) and 40 + 41.
- 80: School trips, two in the morning (Havlíčkova FOKY 7:16 and 7:26 to Dukelská škola), school days only.
- H: Only on extraliga match days of the ice-hockey club (its own timetable note): Modrá hvězda 16:45 to the zimní stadion, back 10 minutes after the match. The zimní stadion stop has no other line.

## Found in the data

- H runs on every workday by its codes, but its own timetable note says it runs only on extraliga match days; it is treated as an event line.
- 80 carries school-holiday exceptions (29 Jun - 31 Aug 2026, 29-30 Oct, 16 Nov, 23-31 Dec ...): a school line, mornings only.
- The plan counted 21 lines; the scope has 23 (H and 80, two trips each, are the two extra). 19 are modelled: 20 and 72 as parts of 70's buses, 40 as part of 40 + 41.

## Review of 17 Dec, what changed

- C: every 30 (hand window 12:30-15:30) → every 120 with :25 / :55 / 1:25 at the rule window; every 60 at :25 on To check.
- 71: every 30, 2 buses (hand window 14:30-16:30) → every 480 with the eight loops 13:36-18:04, 2 buses; every 60 at :24, 1 bus, on To check.
- 41: the second 41 bus is its own Simutrans line 41 (every 480, 1 bus); leaving it off on To check.
- B + 34 as one circuit on To check (same 3 buses).
- Joint cards give both bus counts; their headers count the trips of every line on the card (60 trips 4:30-22:47; 29 trips 4:46-22:10).
- 50, RA, RA Albert Radouč: hand windows dropped, values unchanged.
- Wording: "end stop" for the loop rule (Terminal is a stop type that keeps the real minute); zimní stadion listed once, under H.

## Second review of 17 Dec, what changed

- C: every 120 with three slots → every 60 at :25 (1 bus, typed 24); every 120 with three slots on To check as the other way. The rule that decides is the one in "How a pattern is chosen"; the first fix had ranked by exact hits alone, which made C and 50 follow different rules.
- 50: values unchanged; its note no longer says every 60 ranks first by exact hits; typing it as it runs (every 480) is on To check as the other way.
- 71, 61, 62, 42 card text and the page's "Every 480" line: "no minute repeats" was untrue (71 has :54, :24 and :04 more than once, 61 :05 and :15, 62 :25, 42 :26); they now give the real spacing, the 71 card as 12:34, 13:36, 14:14, every 30 from 14:54 to 16:24, then hourly.
- This record: the search over every interval and slot set is written out per line (C, 71, 50), with the candidates that have more exact hits and why they lose. The reviewer's line that the typed choices are the best with no empty slot 12:30-18:30 and no extra bus holds for C's every 120 (the best such row, now the other way on To check) but not for 71: every 360 with eight slots has 10 exact, none empty 12:30-18:30 and 2 buses; it loses because it drops the 17:04 in the window and types 18:34 and 19:36 with no bus.

## Third review of 18 Dec, what changed

- 71: every 480 → every 360, the same eight loops 13:36-18:04 and 2 buses (more exact over the day: 9 against 8, see 71 above; the rule in "How a pattern is chosen" decides it). The other way on To check is now every 72 with 1 bus, which passes Step 4; every 60 at :24 did not.
- 42: its spacing written out (the old "65 to 74 min apart" was untrue).

## Not checked

- Buses: no vehicle source; the coordinator hands them out. A live map or register record of DPMB would settle the 20 / 70 split and B / 34.
- Whether the export holds every trip: `scope.json` counts come from the same export.
- Stands at autobusové stanoviště.

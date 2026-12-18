# Method check, Kladno town lines (Kladensko), 17 Dec 2026 (revised after the two independent reviews the same day)

Timetable: CIS JŘ bus export of 9 Dec 2026, versions valid on Tue 15 Dec 2026 (the diversion versions of 16 Nov for the Sítenský most works on 601, 603, 610, 612, 613; 25 Sep on 614; 31 Aug on 605). The lines are not in PID (no route 601–614 in the PID GTFS of 3 Dec 2026), so they are designed here with the bus schedule method v4 (Kladno is a small-town network like Havířov: whole day read at core points, repeating interval).

## Changes after the second review (17 Dec 2026)

- 601 Smečenská and 602 + 601 run the same road between náměstí Svobody and OAZA a minute or two apart once an hour: back from OAZA in even hours (:26 and :27; real 14:27 the 602 + 601 bus, spoj 601/311; 16:30 a Smečenská trip from Okrsek 0; 12:26 and 18:26 none), and, found with the widened check, towards OAZA in odd hours (602 + 601 out of náměstí Svobody :05 untimed, 601 Smečenská past it :06; real 13:05 and 15:05 the 602 + 601 bus, 601/308 and 316; 17:06 the Smečenská trip 601/260). One real bus at most each time. It follows from the two lines the rules require (601 Smečenská every 120 with its round to OAZA, 602 + 601 every 60 for the joined trips), so the design stays; both cards now say so (config.json lines.225601 / 225602 note; declared in config.json doubles). The claims check has a new rule 1b, two typed departures for one bus: two typed buses that pass the same stop on the same road within 3 min, 12:30-18:30, at every stop of every leg, untimed legs included, with fewer real departures than buses. It finds 6, all this pair, all declared; kraj/kladensko_check.py fails on an undeclared pair or a card that does not say it. Rule 1 (0) could not see it: 05_schedule gives each real trip to one leg only. The To check notes of the OAZA slots name the other line.
- Card 602, whole-day lists: the 15:52 from náměstí Svobody (M row 601/313 -> 602/129) is listed and counted under 602 + 601 (its :49, 3 min), no longer under 602 next to 15:53 (kraj/adapters/kladensko.py; schedule.json unchanged). Fit now: 602 + 601 from náměstí Svobody 0 of 14 on the minute, 6 within 3; 602 from náměstí Svobody 38 of 52, 43 within 3. The joined trips are tagged "on as 601" / "on from 601" in the lists.
- Whole-day lists of legs not read at a knot now say where a trip starts when it starts before the leg's first stop (604 náměstí Svobody: 14:53 from U zvonečku).
- The JDF Navaznosti M rows of all versions valid on 15 Dec were listed again: 601 ⇄ 602 (modelled), 612/18 -> 601/290 (15:43 > 15:44) and 601/293 -> 604/1 (náměstí Svobody 4:30 > 4:34, morning, once): the last is now named on card 604 and in the page's through-bus list. There are no others.
- The page's through-bus list (kraj/kladensko_lines.py) was checked against the PID live map of 2 and 3 Nov: 593 -> 595 13:45 > 13:50, 389 -> 580 17:12 > 17:18 and 580 -> 588 16:43 > 16:48 are the same bus once an afternoon (named only, fewer than three); 588 -> 580 only in the morning and at midday.

## Changes after the first review (17 Dec 2026)

- 602 + 601: the JDF Navaznosti M rows (601 batch 13003, 602 batch 7233) join one 602 bus an hour with the 601 short trips náměstí Svobody – OAZA, 13:00–16:00 (and 6:00–9:00). Through vehicles are modelled always (bus-sheets.md, 11 Dec 2026), so it is one Simutrans line, 602 + 601 every 60: Ronovka :46, náměstí Svobody untimed (in :04, out :05 as 601: the bus runs straight on), OAZA :27, náměstí Svobody :49 (in :45, it waits: timed like a terminus). 602 keeps four departures an hour each way. :49 rather than :48: the real departures are 13:48, 14:46, 15:52; :49 has all three within 3 min (Step 4 rule 2), :48 only two. The owner check is gone.
- 614: the :43 from Dříň runs to Belgická at 12:43, 13:43, 16:43, 18:43, to u Tesca at 14:45 and 15:43, to náměstí Svobody at 17:43; the row follows the Belgická road (city-fleet-sheets.md, every line lists its stops: the variant of the row's own minutes), lets everyone off there and runs empty to u Tesca for the :47 (fork-schedule.md, directions need not join up). In the window 15:30–17:30 it is one each; the card says so.
- Turns under 3 min with no record of the buses (602 at Ronovka, 605 at Okrsek 0): the usual 3 min (Step 10). The short turns of 603 hřbitovy, 612 and 614 are each the only bus there, so they stay.
- The "no real bus" test now takes real departures at the terminal, matched one to one (scripts/claims_check.py); slots of legs read at a knot whose trip starts at the knot are listed with the trip they meet there. The cards' whole-day lists of such legs give the real knot times (kraj/adapters/kladensko.py).
- The diversions are said on the cards: Kladno, C.Boudy has no bus during the works; 610 and 613 run via J.Hory instead of Central.
- 601 as one circuit over both west ends (Okrsek 0 twice) was sized: 5 buses, as the two lines apart (the east-end waits are the same); no vehicle record shows the buses swapping, so the two lines stay and the card says so.

## Checks before publishing (bus-schedule-method.md)

1. Whole day read at core points: yes, core points per line below (config lines.<L>.core).
2. Model hour: the line anchor (busiest 2 h of 13:00–18:00, or 16:00); set by hand on 603 (13:00, the hřbitovy trips stop at 17:00), 612 and 614 (16:00: the busiest 2 h are shift trips and short trips whose stops are on the line, 282 precedent). 602 + 601 has its own window, 13:00–16:00, the hours the round runs.
3. Intervals divide 1440 and are at most 480; offsets (real − 61) mod every (all termini loops); real times under every value.
4. Timetables only at terminals and where the bus waits on changing number (602 + 601 at náměstí Svobody :49); legs read at a knot (604 at náměstí Svobody, 603 hřbitovy at V.Lanny, 601 Smečenská at Okrsek 0, 614 at u Tesca) give the knot no timetable.
5. Ends at the same rate: every leg of a Simutrans line has the same number of slots per interval (kraj/kladensko_check.py).
6. Variants at a shared knot: 603 / 603 hřbitovy, 604 / 604 náměstí Svobody interleave, no shared minute; 614 runs its two kinds in one line.
7. Coverage: 100 stops served 13:00–19:00, 100 on these Simutrans lines, uncovered 0 (608 and 613, left out, have every stop on other lines).
8. Need from the pattern (pattern_need / slot_need of 05_schedule), 3 min at every terminal unless the timetable has only one bus there.
9. Off-pattern trips per row on the cards (whole-day lists, orange); doubtful rows on To check (601's timing hours, and every typed departure with no real bus leaving within 3 min: 5 in the hours a line is timed for, 76 outside them).
10. Step 4 audit (audit-step4.md): 31 timed legs, 30 ok, 1 EMPTY, 0 MORE, 0 FEWER (0 auto, 31 hand); failing: 1 FIXABLE, 0 IRREGULAR. The one EMPTY leg is 602 + 601 náměstí Svobody → Ronovka 15:49: its real bus is 15:52 (the M row from 601 15:51); 05_schedule gives that trip to 602's :53 slot because 15:53 also leaves, and the claims check pairs them one to one (15:52 to :49, 15:53 to :53). Branch audit: all legs read at a midpoint ok. Path audit: 0. Claims rule 1: no real trip given to two legs; rule 1b: one pair of Simutrans lines typing two buses for one (601 Smečenská and 602 + 601 between náměstí Svobody and OAZA, 6 times 12:30-18:30), declared and said on both cards.

## Passing audit (audit-passing.txt): verdicts

- 605 EACH WAY at u Kauflandu: the 13:01–15:46 trips are the same line ten minutes earlier (the pattern moves at 15:56); timed at 16:00, said on the card.
- 601 EACH WAY at náměstí Svobody: the 14:40–17:15 peak buses and the evening trips (on the card and To check); 14:05 náměstí Svobody → OAZA is the 602 + 601 bus (its untimed leg passes at :04); 15:44 → OAZA is a 612 bus, once.
- 604 EACH WAY at železniční zastávka město: 13:55, 14:45, 17:17, 17:55, 18:25, 18:55, the trips outside the 20-minute pattern (after 17:30 the line runs about hourly); same road, listed.
- 614 EACH WAY at ČSAD: the u Tesca – sokolovna short trips 13:02–15:02 (3 out, 2 back) and the 14:02 shift trip; stops on 614, timed at 16:00.
- 602 ONE WAY at Ronovka: 16:41 and 17:41 from náměstí Svobody (8 min before the 602 + 601 :49, which stands for the joined trip), 16:04 from Ronovka (4 min after :00), 12:45, 18:30, 18:35 at the ends of the afternoon; same road, listed.
- 612 ONE WAY at zdravotní středisko: the shift trips 13:17–15:20; timed at 16:00.

## Through running

- JDF Navaznosti M rows: 601 ⇄ 602 at náměstí Svobody (6 a day each way, 3 in the afternoon): modelled as 602 + 601. 612 → 601 once (15:43 > 15:44) and 601 → 604 once in the morning (4:30 > 4:34): named on the page.
- No other evidence (no block data for these lines; at náměstí Svobody the arrivals of 604 short, 612 and 601 short trips against the departures of 602, 604 and 612 show no constant wait).

## Lines

### MHD Kladno 601 (225601)

Core points: Kladno, Smečenská · Kladno, Rakovnická · Kladno, náměstí Svobody · Kladno, Okrsek 0 · Kladno, OAZA. Anchor: 16:00. Most of the day two buses run across the town, read at náměstí Svobody: west at :02 and :32, east at :19 and :51 (Rakovnická :13, Smečenská :44). From 14:40 to 17:15 the line is busiest and has no regular minute: from náměstí Svobody west 15:37, 15:57, 16:17, 16:25, 16:37, 16:47, 17:07, east 15:36, 15:51, 16:16, 16:34, 16:51, 17:06, 17:19. It is timed there (the busiest two hours), as it runs: each west end its own Simutrans line, every 120 with the real departures of the two hours. The east end changes from trip to trip: Smečenská trips run to OAZA (15:44, 16:44, 16:59; the 16:09 turns at Okrsek 0) and back from Okrsek 0 (15:40, 16:30, 16:50; the 16:04 starts at OAZA); they are read where they pass Okrsek 0, and the line runs round OAZA, as the 16:04, so Pražská and Meta keep a bus both ways. Rakovnická trips run Okrsek 0 – Rakovnická (16:00, 16:20; back 16:28, 17:13). The short trips náměstí Svobody – OAZA (13:05, 14:05, 15:05; back 13:27, 14:27, 15:30) are run by 602 buses: they are on card MHD Kladno 602, Simutrans line 602 + 601. The 15:44 to OAZA is a 612 bus, once a day. One circuit over both west ends (Okrsek 0 twice in the schedule) would need 5 buses too: the waits at the east end stay the same. 601 Smečenská and 602 + 601 run the same road between náměstí Svobody and OAZA a minute or two apart, once an hour: towards OAZA in odd hours (602 + 601 out of náměstí Svobody at :05, 601 Smečenská past it at :06; real: 13:05 and 15:05 the 602 + 601 bus, 17:06 the Smečenská trip), and back in even hours (601 Smečenská out of OAZA at :26, 602 + 601 at :27; real: 14:27 the 602 + 601 bus, 16:30 a Smečenská trip from Okrsek 0, 12:26 and 18:26 none). Each time the real timetable has one bus at most, so the two typed buses stand for one: 601 Smečenská keeps its round to OAZA, and 602 + 601 runs every hour. Diversion for the Sítenský most works (since 16 Nov): no stop at C.Boudy (between Sítná and gymnasium).

- **601 Smečenská**, every 120, 3 buses, window 15:30–17:30: Smečenská – Rozdělov – náměstí Svobody – Sítná – Okrsek 0 – Meta – OAZA, 25 minutes, and back from OAZA, 28 minutes; four departures each way in two hours, at the real minutes.
  - Kladno, Smečenská → Kladno, OAZA: real 1:09, 1:44, 1:59, 2:44; typed [43, 68, 103, 118]; 14 of 24 on the minute, 14 within 3, worst 19; window slots 4, real 4, empty []; off the pattern ['5:09', '5:51', '7:25', '8:24', '15:29', '18:14', '19:14', '19:54', '20:34', '21:14']
  - Kladno, OAZA → Kladno, Smečenská: real 1:04, 1:26, 1:46, 2:36; typed [35, 63, 85, 105]; 5 of 24 on the minute, 6 within 3, worst 25; window slots 4, real 4, empty []; off the pattern ['6:11', '6:55', '7:11', '7:56', '8:11', '9:11', '10:11', '11:11', '12:11', '13:11', '14:11', '14:56']
- **601 Rakovnická**, every 120, 2 buses, window 15:30–17:30: Okrsek 0 – Sítná – náměstí Svobody – Rozdělov – Rakovnická, 24 minutes, back 20 minutes; two departures each way in two hours, at the real minutes.
  - Kladno, Okrsek 0 → Kladno, Rakovnická: real 1:00, 1:20; typed [59, 79]; 2 of 18 on the minute, 2 within 3, worst 45; window slots 2, real 3, empty []; off the pattern ['5:39', '6:45', '7:49', '8:45', '9:45', '10:45', '11:45', '12:45', '13:45', '14:40', '17:15', '18:15']
  - Kladno, Rakovnická → Kladno, Okrsek 0: real 1:28, 2:13; typed [12, 87]; 6 of 17 on the minute, 6 within 3, worst 30; window slots 2, real 2, empty []; off the pattern ['6:13', '7:19', '8:16', '10:13', '12:13', '14:13', '18:43', '19:43', '20:13', '20:53', '21:43']

### MHD Kladno 602 (225602)

Core points: Kladno, náměstí Svobody · Kladno, Ronovka. Anchor: 16:00. Every 12 minutes all afternoon: náměstí Svobody :05 :17 :29 :41 :53, Ronovka :00 :12 :24 :36 :48, 18 minutes each way. One bus an hour runs as 602 and 601 in turn: from Ronovka :46 it comes in at náměstí Svobody at :04, goes on at :05 as 601 to OAZA, back from OAZA at :27 as 601 to náměstí Svobody (:45), and leaves there as 602 to Ronovka (13:48, 14:46, 15:52). The timetable joins these trips (13:04 > 13:05, 13:45 > 13:48; 14:04 > 14:05, 14:45 > 14:46; 15:04 > 15:05, 15:51 > 15:52; in the morning at 6:04, 7:04 and 8:04 too). That is the Simutrans line 602 + 601; the other four departures an hour each way are the Simutrans line 602. The joint line leaves náměstí Svobody at :49, within 3 minutes of all three. It needs 2 buses: its round takes two hours, so its bus waits 40 minutes at Ronovka (the real one goes on there with a 602 trip; the timetable does not say which). Giving the joint line one more 602 round (Ronovka :12, back from náměstí Svobody :17) would make it 3 buses and 602 3, 6 in all instead of 7. From 16:00 the round to OAZA has no real trip, and the real :41 from náměstí Svobody runs 8 minutes before the joint line's :49; Ronovka :48 is the joint line's :46. The joint line and 601 Smečenská (card MHD Kladno 601) run the same road between náměstí Svobody and OAZA a minute or two apart, once an hour: towards OAZA in odd hours (this bus out at :05, 601 Smečenská past at :06; real: 13:05 and 15:05 this bus, 17:06 a Smečenská trip) and back in even hours (601 Smečenská out of OAZA at :26, this bus at :27; real: 14:27 this bus, 16:30 a Smečenská trip from Okrsek 0, none at 12:27 and 18:27). Each time the real timetable has one bus at most, so the two typed buses stand for one. In the joint line's whole-day lists, "on as 601" and "on from 601" mark the joined trips; the other times are 602 trips nearest its minute.

- **602**, every 60, 5 buses, window 15:30–17:30: náměstí Svobody – autobusové nádraží – Havlíčkovo náměstí – Ronovka, 18 minutes each way; the four departures an hour of each end that run only as 602.
  - Kladno, náměstí Svobody → Kladno, Ronovka: real :05, :17, :29, :53; typed [4, 16, 28, 52]; 38 of 53 on the minute, 44 within 3, worst 6; window slots 8, real 9, empty []; off the pattern ['8:25', '9:25', '10:25', '11:25', '12:25', '18:35', '19:35', '20:35', '21:35']
  - Kladno, Ronovka → Kladno, náměstí Svobody: real :00, :12, :24, :36; typed [11, 23, 35, 59]; 17 of 57 on the minute, 47 within 3, worst 6; window slots 8, real 8, empty ['16:00']; off the pattern ['8:55', '9:55', '10:55', '11:55', '16:04', '18:30', '19:05', '20:05', '21:05', '22:05']
- **602 + 601**, every 60, 2 buses, window 13:00–16:00: Ronovka – náměstí Svobody, on as 601 to OAZA, back as 601 to náměstí Svobody, on as 602 to Ronovka: one bus, as the timetable joins the trips (13:00–16:00 and 6:00–9:00). It passes náměstí Svobody without a stop in the timetable when it changes to 601 (in at :04, out at :05) and waits there from :45 to :49 when it changes back to 602.
  - Kladno, Ronovka → Kladno, náměstí Svobody: real :46; typed [45]; 6 of 10 on the minute, 10 within 3, worst 2; window slots 3, real 3, empty []; off the pattern []
  - Kladno, náměstí Svobody → Kladno, OAZA: untimed
  - Kladno, OAZA → Kladno, náměstí Svobody: real :27; typed [26]; 4 of 6 on the minute, 6 within 3, worst 3; window slots 3, real 3, empty []; off the pattern []
  - Kladno, náměstí Svobody → Kladno, Ronovka: real :49; typed [48]; 0 of 13 on the minute, 5 within 3, worst 8; window slots 3, real 2, empty ['15:49']; off the pattern ['5:41', '7:43', '9:45', '10:45', '11:45', '12:45', '16:41', '17:41']

### MHD Kladno 603 (225603)

Core points: Kladno, OAZA · Kladno, náměstí Svobody · Kladno, V.Lanny · Kladno, Okrsek 4. Anchor: 13:00. Every 12 minutes from OAZA (:06 :18 :30 :42 :54) and from V.Lanny (:00 :12 :24 :36 :48) until 17:00; the :42 runs one stop on to hřbitovy, which has no other line, and comes back past V.Lanny at :12. Buses arrive at Okrsek 4 and leave from OAZA, the next stop, so the stop list ends at Okrsek 4 (everyone gets off) and starts again at OAZA. After 17:00 the hřbitovy trips stop and the :42 runs to V.Lanny. Diversion for the Sítenský most works (since 16 Nov): no stop at C.Boudy (between Sítná and gymnasium).

- **603**, every 60, 4 buses, window 12:30–14:30: OAZA – Sítná – náměstí Svobody – Ostrovec – V.Lanny, 25 minutes; back to Okrsek 4, 24 minutes. Four departures an hour from each end.
  - Kladno, OAZA → Kladno, V.Lanny: real :06, :18, :30, :54; typed [5, 17, 29, 53]; 51 of 60 on the minute, 56 within 3, worst 5; window slots 8, real 8, empty []; off the pattern ['5:26', '6:26', '20:23', '22:10']
  - Kladno, V.Lanny → Kladno, Okrsek 4: real :00, :24, :36, :48; typed [23, 35, 47, 59]; 40 of 59 on the minute, 54 within 3, worst 6; window slots 8, real 8, empty []; off the pattern ['5:04', '6:18', '19:20', '20:20', '21:20']
- **603 hřbitovy**, every 60, 1 bus, window 12:30–14:30: The fifth bus of the hour: OAZA :42 – V.Lanny – hřbitovy, 26 minutes; back from hřbitovy :10 to Okrsek 4, 26 minutes.
  - Kladno, OAZA → Kladno, hřbitovy: real :42; typed [41]; 11 of 13 on the minute, 11 within 3, worst 4; window slots 2, real 2, empty []; off the pattern ['5:46', '6:46']
  - Kladno, hřbitovy → Kladno, Okrsek 4: real :10; typed [9]; 11 of 12 on the minute, 12 within 3, worst 2; window slots 2, real 2, empty []; off the pattern []

### MHD Kladno 604 (225604)

Core points: Kladno, U zvonečku · Kladno, náměstí Svobody · Kladno, sokolovna · Kladno, Dvorská. Anchor: 16:00. Every 20 minutes between náměstí Svobody and Dvorská from 13:30 to 17:30 (náměstí Svobody :13 :33 :53, Dvorská :17 :37 :57), the trips in turn running on to U zvonečku or starting and ending at náměstí Svobody: each kind every 40 minutes. The 17:17 from Dvorská, in the slot of the short trips, runs on to U zvonečku. Off the pattern: U zvonečku 14:45 and 17:55, Dvorská 13:25, 13:55, 17:37 (to U zvonečku), 17:55. Once a day, in the morning, a 601 bus runs on as 604: in at náměstí Svobody 4:30 from Meta, out 4:34 to Dvorská; not modelled.

- **604**, every 40, 2 buses, window 15:30–17:30: U zvonečku – náměstí Svobody – Kročehlavy – sokolovna – Dvorská, 28 minutes each way.
  - Kladno, U zvonečku → Kladno, Dvorská: real :25; typed [4]; 15 of 25 on the minute, 16 within 3, worst 10; window slots 3, real 3, empty []; off the pattern ['8:55', '9:55', '10:55', '11:55', '12:55', '17:55', '18:55', '19:55', '20:55']
  - Kladno, Dvorská → Kladno, U zvonečku: real :17; typed [36]; 11 of 20 on the minute, 15 within 3, worst 8; window slots 3, real 3, empty []; off the pattern ['10:25', '12:25', '18:25', '20:25', '22:53']
- **604 náměstí Svobody**, every 40, 2 buses, window 15:30–17:30: náměstí Svobody – Kročehlavy – sokolovna – Dvorská, 20 minutes out, 21 back.
  - Kladno, náměstí Svobody → Kladno, Dvorská: real :13; typed [32]; 14 of 14 on the minute, 14 within 3, worst 0; window slots 3, real 3, empty []; off the pattern []
  - Kladno, Dvorská → Kladno, náměstí Svobody: real :37; typed [16]; 11 of 20 on the minute, 15 within 3, worst 8; window slots 3, real 3, empty []; off the pattern ['9:25', '11:25', '13:25', '19:25', '21:25']

### MHD Kladno 605 (225605)

Core points: Kladno, Okrsek 0 · Kladno, u Kauflandu · Kladno, náměstí Svobody · Kladno, aquapark. Anchor: 16:00. Every 15 minutes all afternoon. Until 15:46 Okrsek 0 :01 :16 :31 :46 and aquapark :04 :19 :34 :49; from 15:56 ten minutes later (Okrsek 0 :11 :26 :41 :56, aquapark :14 :29 :44 :59). The line is timed at 16:00, so the 13:01–15:46 departures are 5 minutes off. The buses come in at Okrsek 0 two minutes before they leave again; with nothing to show that the same bus turns so fast, the need counts the usual 3 minutes there.

- **605**, every 15, 5 buses, window 15:30–17:30: Okrsek 0 – Okrsek 2 – u Kauflandu – Svépomoc – Divadlo – náměstí Svobody – aquapark, 25 minutes; back through Pražská křižovatka, 25 minutes.
  - Kladno, Okrsek 0 → Kladno, aquapark: real :11; typed [10]; 6 of 58 on the minute, 27 within 3, worst 7; window slots 8, real 9, empty ['15:41']; off the pattern ['5:05', '6:46', '7:01', '7:16', '7:31', '7:46', '8:01', '8:16', '8:31', '8:46', '9:01', '9:34']
  - Kladno, aquapark → Kladno, Okrsek 0: real :14; typed [13]; 7 of 57 on the minute, 28 within 3, worst 7; window slots 8, real 9, empty []; off the pattern ['6:25', '6:37', '6:49', '7:04', '7:39', '7:49', '8:04', '8:19', '8:34', '8:49', '9:04', '9:19']

### MHD Kladno 606 (225606)

Core points: Kladno, OAZA · Kladno, náměstí Svobody · Kladno, Energie · Kladno, Okrsek 4. Anchor: 16:00. Every 12 minutes all afternoon: OAZA :00 :12 :24 :36 :48, Energie :08 :20 :32 :44 :56, 24 minutes out, 23 back. Buses arrive at Okrsek 4 and leave from OAZA, the next stop: the stop list ends at Okrsek 4 (everyone gets off) and starts again at OAZA.

- **606**, every 12, 5 buses, window 15:30–17:30: OAZA – Pražská křižovatka – Divadlo – náměstí Svobody – u kostela – Energie, back to Okrsek 4.
  - Kladno, OAZA → Kladno, Energie: real :00; typed [11]; 59 of 76 on the minute, 70 within 3, worst 6; window slots 10, real 10, empty []; off the pattern ['5:17', '6:18', '19:53', '20:43', '21:43', '22:43']
  - Kladno, Energie → Kladno, Okrsek 4: real :08; typed [7]; 60 of 76 on the minute, 69 within 3, worst 6; window slots 10, real 10, empty []; off the pattern ['5:28', '6:28', '6:48', '7:04', '19:50', '20:50', '21:40']

### MHD Kladno 609 (225609)

Core points: Kladno, Tylova · Kladno, náměstí Svobody · Kladno, Barré · Kladno, železniční zastávka město. Anchor: 16:00. Every 30 minutes: Tylova :24 :54, Barré :18 :48, 21 minutes there and 20 back. Buses arrive at železniční zastávka město and leave from Tylova, the stop after it: the stop list ends at železniční zastávka město (everyone gets off) and starts again at Tylova.

- **609**, every 30, 2 buses, window 15:30–17:30: Tylova – náměstí Svobody – autobusové nádraží – Poldi – Barré, back to železniční zastávka město.
  - Kladno, Tylova → Kladno, Barré: real :24; typed [23]; 25 of 26 on the minute, 25 within 3, worst 10; window slots 4, real 4, empty []; off the pattern ['22:04']
  - Kladno, Barré → Kladno, železniční zastávka město: real :18; typed [17]; 26 of 27 on the minute, 26 within 3, worst 10; window slots 4, real 4, empty []; off the pattern ['22:28']

### MHD Kladno 610 (225610)

Core points: Kladno, tržnice · Kladno, Sítná · Kladno, Zádušní. Anchor: 16:00. Every 30 minutes until 18:33: tržnice :05 :35, Zádušní :03 :33, 18 minutes there and 16 back. Diversion for the Sítenský most works (since 16 Nov): towards Zádušní the line runs Sítná – J.Hory – Vrbenského – náměstí Starosty Pavla instead of via C.Boudy, Central, Divadlo and autobusové nádraží (Central, Divadlo and autobusové nádraží keep 602 and 614; C.Boudy has no bus during the works).

- **610**, every 30, 2 buses, window 15:30–17:30: tržnice – Sítná – J.Hory – Zádušní, back through autobusové nádraží.
  - Kladno, tržnice → Kladno, Zádušní: real :05; typed [4]; 22 of 22 on the minute, 22 within 3, worst 0; window slots 4, real 4, empty []; off the pattern []
  - Kladno, Zádušní → Kladno, tržnice: real :03; typed [2]; 22 of 22 on the minute, 22 within 3, worst 0; window slots 4, real 4, empty []; off the pattern []

### MHD Kladno 612 (225612)

Core points: Kladno, náměstí Svobody · Kladno, Pražská křižovatka · Kladno, Belgická. Anchor: 16:00. Hourly from 15:57: náměstí Svobody :57 (15:57, 16:57, 18:00), Belgická :22 (16:22 to 19:22). Before that the trips follow the shifts of the industrial zone (náměstí Svobody 13:17, 14:27, 14:55; Belgická 14:02, 14:12, 15:02, 15:20); they are off the pattern, and the line is timed at 16:00. Diversion for the Sítenský most works (since 16 Nov): no stop at C.Boudy (between Sítná and gymnasium).

- **612**, every 60, 1 bus, window 15:30–17:30: náměstí Svobody – Sítná – Pražská křižovatka – Dr.Oetker – Billundská – Belgická, 23 minutes each way.
  - Kladno, náměstí Svobody → Kladno, Belgická: real :57; typed [56]; 2 of 14 on the minute, 7 within 3, worst 30; window slots 2, real 2, empty []; off the pattern ['5:20', '6:20', '8:32', '13:17', '14:27', '21:20', '22:09']
  - Kladno, Belgická → Kladno, náměstí Svobody: real :22; typed [21]; 4 of 16 on the minute, 8 within 3, worst 29; window slots 2, real 2, empty []; off the pattern ['5:26', '5:56', '6:53', '8:56', '14:02', '14:12', '15:02', '22:14']

### MHD Kladno 614 (225614)

Core points: Kladno, Dříň · Kladno, sokolovna · Kladno, náměstí Svobody · Kladno, u Tesca · Kladno, Belgická. Anchor: 16:00. Every 30 minutes from Dříň in the afternoon: at about :17 to Belgická (13:15, 14:19, 15:15, 16:17, 17:17, 18:17) and at :43, which runs to Belgická too (12:43, 13:43, 16:43, 18:43) except 14:45 and 15:43 (they end at u Tesca) and 17:43 (it ends at náměstí Svobody). Back hourly from Belgická at :07 (14:02; 13:42 and 14:42 extra) and from u Tesca at :47 (12:47, then from 15:47). So the :43 bus reaches Belgická at :16 and has no trip back from there: it lets everyone off and runs empty to u Tesca (5 minutes) for the :47. The buses turn at Dříň in 2 to 3 minutes (in from Belgická at :40, out at :43; in from u Tesca at :15, out at :17), so it is one Simutrans line with Dříň twice in its schedule. In the hours it is timed for (15:30–17:30) the :43 runs once each way, 15:43 to u Tesca and 16:43 to Belgická; over the afternoon (12:30–18:30) 4 of the 7 run to Belgická, so the line follows them. Before 15:00 the line also runs short trips u Tesca – sokolovna (13:02 to 15:02 hourly) and extra trips for the shifts at Belgická; their stops are on the line, so it is timed at 16:00.

- **614**, every 60, 3 buses, window 15:30–17:30: Dříň – sokolovna – autobusové nádraží – náměstí Svobody – u Tesca – Belgická, 33 minutes, and back, 33 minutes; again Dříň – Belgická (everyone gets off there), then empty to u Tesca and back from there to Dříň, 28 minutes.
  - Kladno, Dříň → Kladno, Belgická: real :17; typed [16]; 4 of 17 on the minute, 14 within 3, worst 13; window slots 2, real 2, empty []; off the pattern ['6:10', '6:25', '7:30']
  - Kladno, Belgická → Kladno, Dříň: real :07; typed [6]; 8 of 18 on the minute, 16 within 3, worst 17; window slots 2, real 2, empty []; off the pattern ['5:24', '14:02']
  - Kladno, Dříň → Kladno, Belgická: real :43; typed [42]; 12 of 15 on the minute, 14 within 3, worst 7; window slots 2, real 2, empty []; off the pattern ['7:50']
  - Kladno, u Tesca → Kladno, Dříň: real :47; typed [46]; 11 of 15 on the minute, 12 within 3, worst 15; window slots 2, real 2, empty []; off the pattern ['6:32', '6:58', '7:32']

## Left out

- MHD Kladno 613: Three round trips in the early afternoon (OAZA 13:18, 14:01, 14:54; sokolovna 14:09, 14:32, 15:25), on the diversion for the Sítenský most works (via J.Hory, no stop at C.Boudy or Central). Every stop is on 603, 605, 609, 610 or 614.
- MHD Kladno 608: Two trips a day (u Kauflandu 5:06 → Belgická, Belgická 22:24 → u Kauflandu), none in the afternoon. Its stops are on 603, 612 and 614.
- MHD Kladno 607: No trips from 14 to 21 December 2026 (the version valid then).
- MHD Kladno 611: No trips from 14 to 21 December 2026: the version valid then (31 Aug – 31 Dec 2026) runs on no date at all.

## To check

- MHD Kladno 601: 601 is timed at its busiest two hours (15:30–17:30), every 120 with the real departures: Smečenská 4 each way, Rakovnická 2 each way, exact. Other way: the pattern of the rest of the day: two Simutrans lines every 60 (Rakovnická :13, back past Okrsek 0 at :45; Smečenská :44, back past Okrsek 0 at :15), exact 9:00–14:30 and after 17:30, but 2 departures an hour each way where the busiest hours have 3 to 4; 2 buses.

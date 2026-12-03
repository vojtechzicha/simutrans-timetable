# Benešovsko: method check for the 13 Dec 2026 timetable (3 Dec 2026)

Service day Tue 15 Dec 2026 (PID GTFS of 3 Dec, feed 3–16 Dec), against the published design of 2 Nov. Group lists from
`update-2026-12-13.md`. Run: `run_oblast.py benesovsko` (no `--final`), clean: coverage 980 / 980, no uncovered stop, no
`_dead_2026_12_13` left, no plates CHECK, branch audit all ok, path audit only 759 (as on 2 Nov).

## First: the 3 Dec export lacks most weekday trips of the Votice lines

The Votice cluster (532, 550, 554, 564, 566, 569) did not lose its trips on 13 Dec and was not renumbered or merged. In the
GTFS of 3 Dec their weekday trips sit on calendars that end on 11 Dec (`1111100-8`) or skip 14–16 Dec (`1111100-21`), and only
2 trips per line are re-issued from 14 Dec (`1111100-14`, trip version 261214). No new route serves their stops (the routes
new in the feed are rail, Klatovy, Kladno and two night lines). pid.cz already publishes every one of these lines valid
from 13.12.2026 (line PDFs `JRPortalData/<line>/20261213…/<line>_linka.pdf`), with full weekday service. The PDFs were read
column by column with their calendar marks (school days / not in school holidays / holidays only).

| Line | 2 Nov feed | 15 Dec feed | 13 Dec timetable (pid.cz), school weekday | Verdict |
|---|---|---|---|---|
| 532 | 24 | 0 | 24, every trip as on 2 Nov | unchanged; feed gap |
| 550 | 25 | 10 | 25; Votice side as on 2 Nov, Vlašim side 4–7 min earlier, new route in Vlašim (Velíšská, Ovčiny, Dub) | changed (redesigned) |
| 553 | 15 | 15 | 15 as on 2 Nov: Odlochovice 13:30 / 15:30 on school days (13:36 / 15:36 only in school holidays) | feed and timetable disagree (below) |
| 554 | 34 | 4 | 31: the Smilkov trips run on to Heřmaničky, the Kaliště trips leave Votice at :00 | changed (redesigned) |
| 558 | 13 | 11 | 13 as on 2 Nov (the 2 missing are morning trips) | unchanged (group C) |
| 564 | 20 | 4 | 18 + 2 as on 2 Nov | unchanged; feed gap |
| 566 | 9 | 5 | 9, new minutes: Vojkov 14:15, Votice 15:35 | changed (redesigned) |
| 568 | 7 | 6 | 8; the afternoon circle :45 as on 2 Nov | unchanged (group C) |
| 569 | 14 | 4 | 10; no longer to Sedlec-Prčice (454 now runs Střezimíř – Červený Újezd – Sedlec-Prčice): Votice – Miličín and a Miličín circle by Ješetice, Střezimíř and Mezno | changed (redesigned) |
| 459 | 32 | 26 | 32 as on 2 Nov (the 6 missing are 4:15–11:10) | unchanged (group B) |

The other group A and B lines were checked the same way (school-day first-stop times of the 13 Dec PDF against the 15 Dec feed):
339, 337, 426, 455, 457, 753, 756, 791, 794, 795, 796, 798, MHD Benešov 1, 2, 4 agree; 406 (PDF 8:42 not in the feed) and 453
(PDF lists 7 more columns, every first-stop time in the feed) differ only outside the afternoon; 456 has no 13 Dec timetable
(latest valid from 23 Nov; differences 5:03–7:06 only); 408's multi-page PDF did not parse, so its afternoon was checked in the
feed only.
MHD Benešov 5 and 6 have no timetable valid from 13 Dec on pid.cz; MHD 4's 13 Dec timetable is the feed's. So the MHD changes
are real.

What I did with the gap: lines whose 13 Dec timetable equals 2 Nov (532, 553, 564) keep their published design; the changed
ones (550, 554, 566, 569) are designed from the 13 Dec timetable. Their legs run on the feed's few trips where those have the
leg's path; where the feed has no trip for a leg, `rt` and `stops` are set by hand from the PDF (554 Heřmaničky's way back,
569's circle). Consequences on this run, all from the gap: 532 prints "has no trips on the day" and is not in `schedule.json`
(its design stays in `lines`); 550, 554, 564, 566, 569 show EMPTY in the Step 4 audit and "SLOT WITHOUT A REAL TRIP"; 553's way
back shows EMPTY/FIXABLE "every 120 1:36". The feed's few re-issued trips do not always match the published timetable
either: 553's feed 13:36 runs via Popovice and arrives 14:29, while the timetable has 13:30 via Popovice (school days, arrives
14:23) and 13:36 without Popovice (holidays, arrives 14:23); 550's feed 15:14 from Vlašim, ZŠ Vorlina and 19:28 → 20:17 are
15:07 and 19:28 → 20:24 in the timetable. A later export that holds these lines' 13 Dec trips should be read before
publishing; with it the designs here should pass as they stand (to rerun and check, not assumed). Two stops of 569's circle,
Červený Újezd, Horní Borek and Zátiší, are not in `stop_okres.json` (no trip in the feed); they are in the hand stop list.

## Group A

**339** Budějovická – Týnec nad Sázavou. 13 Dec: the Týnec → Prague trips no longer loop through Kamenice, Všedobrovice /
Štiřín / Křížkový Újezdec, 69 → 61 min, and leave Týnec at :35 (14:35–18:35; 13:00) instead of :40. Prague → Týnec unchanged
(:20, 57 min). Simutrans line kept; Týnec 40 → 35. Step 4: Týnec → Budějovická now ok (was EMPTY); Budějovická → Týnec FEWER
as on 2 Nov (outstation: 15:50, 16:50 off). Off: Týnec 13:00, Budějovická 18:05; Kamenice and Sulice shorts listed (13:55 →
13:56). Passing EACH WAY at Vestec, Šátalka: as on 2 Nov, explained on the card (shorts, fewer than 3 each way).

**532** Votice – Jankov, Bedřichovice. 13 Dec timetable = 2 Nov (all 24 trips). Design unchanged (every 240, Votice 15:10,
Bedřichovice 15:57, 1 bus). Not in the schedule on this feed (no trips), so not moved to `unmodelled`: that would drop the only
service of Bedřichovice, Čestín, Skrýšov, Broumovice, Vlčkovice and Votice, Amerika.

**550** Vlašim – Votice, Beztahov. 13 Dec: Vlašim → Votice :17 (14:17, 16:17, 17:17, 18:17; 13:10 and 15:10 via Roudný) instead
of :14 / :21; Beztahov :53 unchanged; in Vlašim via Velíšská, Ovčiny and Dub (+4 min). Vlašim leg 21 → 17, rt 49 / 56 (the
feed's 14:14, 15:14, 18:17 and 15:53, 16:53 trips). Step 4: window 16:17, 17:17 have no feed trip (gap); against the PDF 16:17,
17:17 exact, Beztahov 15:53, 16:53 exact. Off: Vlašim 13:10, 15:10; Beztahov 18:28, 19:28. 3 buses.

**553** Benešov – Jankov, Odlochovice. The feed has Odlochovice 13:36 / 15:36 via Popovice (arrive Benešov 14:29 / 16:29); the
13 Dec timetable has 13:30 / 15:30 via Popovice on school days (as on 2 Nov) and 13:36 / 15:36 without Popovice in school
holidays. Feed and timetable disagree; undecided until a later export. Design kept at the timetable's school-day minutes
(Benešov 14:35, Odlochovice 15:30, every 120, 1 bus); if the feed is right the way back moves to 15:36.

**554** Votice – Kaliště / Heřmaničky. 13 Dec timetable (school day, afternoon): Votice :00 → Kaliště 13:00–17:00, Kaliště :14
13:14–17:14; Votice :05 → Smilkov → Heřmaničky, železniční stanice 14:05–18:05 (13:10), back :35 13:35–17:35; the Votice 13:10,
15:05, 17:05 run on to Velké Heřmanice (back 13:31, 15:31, 17:31). One bus runs all of it in 60 min. Structure kept (one
Simutrans line per end), the Smilkov line extended and renamed 554 Heřmaničky. 554: Votice :00 / Kaliště :14 (was :57 / :14),
rt 11. 554 Heřmaničky: Votice :05 / Heřmaničky :35, rt 15 (way back `rt` + `stops` by hand: the feed has no Heřmaničky →
Votice trip). Velké Heřmanice (4 min beyond, on 556 of the Příbramsko sheet) listed, not a line (Step 8). (Votice 14:20 → Smilkov and Smilkov 14:30 are weekend trips.) Step 4 against the PDF: every window slot a real departure, exact. 1 + 1 buses (one bus as a circuit;
named on the card).

**564** Benešov – Votice. 13 Dec timetable = 2 Nov. Design unchanged (:30 / :35, 2 buses); EMPTY rows are the gap.

**566** Votice – Vojkov. 13 Dec: afternoon Votice 13:05 → Vrchotovy Janovice, u sokolovny (school), on at 13:58 → Vojkov, then
Vojkov 14:15 → Votice 14:49 and Votice 15:35 → Vojkov 16:08 (the bus stays there). Old every 72 (13:40 / 14:15) no longer fits.
New: every 120, Votice 15:35, Vojkov 14:15, both exact, rt 33 / 34 (feed paths of 6:35 and 14:15), 1 bus. Off: Votice 13:05,
Vrchotovy Janovice 13:58. Only service of Vojkov, Sledovice, Minartice, Bezmíř (Vojkov itself is also on 519).

**569** (was DEAD). 13 Dec: no longer Miličín – Sedlec-Prčice (Sedlec's villages Záběhlice, Dvorce, Staré Mitrovice,
Přestavlky, Rohov and Červený Újezd [BN] are on 454, Příbramsko sheet). Now Votice – Miličín (5:30, 6:30, 9:00, 13:00) and a
32-min circle Miličín → Horní Borek → Zátiší → Deboreč → Ješetice → Radíč → Řikov → Nové Dvory → Červený Újezd → Milhostice →
Střezimíř → Mezno → Miličín at 9:15, 13:15 (the 13:00 from Votice running on), 15:15, 17:15. New design: one circle leg every
120 at Miličín 15:15 (`rt` 32 and `stops` from the PDF: the feed's two 569 morning trips run the circle the other way). Every
afternoon circle exact. Votice – Miličín part on 459. 454 (Příbramsko sheet) now runs Střezimíř – Červený Újezd [BN] – Milhostice – Sedlec-Prčice; only
Ješetice, Radíč and Červený Újezd's Horní Borek, Zátiší, Deboreč, rozcestí Řikov and Nové Dvory are 569's alone.
`_dead_2026_12_13` emptied and removed.

**794** Vlašim – Kácov. 13 Dec: Kácov 12:55, 14:45, 15:45, 17:45 (was 12:44, 14:44, 15:52, 17:42); Vlašim :45 unchanged.
Kácov 15:52 → 15:45, the Vlašim leg's `lay: 0` removed (the bus now arrives 16:42 and leaves 16:45). Step 4: Vlašim 16:45
exact; Kácov window 15:45, 17:45 exact. Need 1. Off: Kácov 12:55, 14:45; Vlašim 15:50 → Zdislavice, 18:15 → Trhový Štěpánov.

**795** Vlašim – Zruč nad Sázavou. The Zruč, Vlašimská works ended 12 Dec: 55 → 50 min, Zruč :35 → :40 (16:40–18:40).
Zruč 35 → 40. Step 4 ok both ways (Zruč was EMPTY). 3 buses. Passing EACH WAY at Vlašim, obchodní centrum: as on 2 Nov.

**849** Vlašim – Čechtice, Jeníkov – Pravonín. 13 Dec: the line now runs Chmelná → Jeníkov → Nakvasovice → Dobříkovice →
Pravonín (on 2 Nov the other way round, ending at Jeníkov), new stop Vlašim, Bolina. Afternoon Vlašim 14:45, 16:45 (18:50) →
Pravonín, Pravonín 15:29, 17:29 → Vlašim (3-min turn); Vlašim 12:45 → Jeníkov 13:19, back 13:21. New: Vlašim 16:45 →
Pravonín, Pravonín 15:29, every 120, rt 41 / 41, 1 bus. Fixes the slot, the EACH WAY at Jeníkov and the uncovered Nakvasovice
and Dobříkovice. Off: Vlašim 12:45 / Jeníkov 13:21, Vlašim 18:50.

**MHD Benešov 1**. 13 Dec adds short trips Terminál – Albert all day (Terminál :20, plus :00 at 5:00, 6:00, 12:00, 15:00, 16:00;
Albert :26, plus :46 at peaks), 5 out / 6 back in 13:00–19:00: a line of its own (passing EACH WAY at Terminál). New Simutrans
line MHD Benešov 1 Terminál, every 60, Terminál :20 / Albert :26, rt 13. Step 4 on its own trips (window 16:00–18:00): Terminál
16:00, 16:20, 17:20 vs slots 16:20, 17:20, Albert 16:26, 17:26 vs 16:26, 17:26: pass, exact. Tried :00 + :20 / :26 + :46 (one
bus with a 1-min turn): 17:00 and 16:46 have no trip, fails 80 %. The Step 4 audit shows FEWER because it also counts the U
Náhonu trips passing Terminál (:40 / :06), which are MHD Benešov 1. The builder needs 2 buses (53 / 41-min waits); the
real shorts are MHD Benešov 2's short-trip buses running on at Terminál (0–1 min), offered as a pooling option. Off:
Terminál 15:00, 16:00, Albert 15:46.

**MHD Benešov 4 / 5 / 6**. 13 Dec: line 4 runs what 6 ran (Terminál :21 even hours → Konopiště, informační centrum, :33 back,
8:21–18:33) and line 5's Křižíkova trips (5:21, 6:21, 13:21 out; 13:33, 14:33, 22:33 back). 5 and 6 have no trips. MHD
Benešov 4 designed as 6 was (every 120, 16:21 / 16:33, exact 6 / 6 each way, 1 bus); 205006 → `unmodelled` and 205005's
reason updated (both: no trips on 15 Dec, now run as 4). Konopiště, informační centrum covered again.

**750** (group B, treated as A). On 15 Dec the afternoon is Benešov – Louňovice pod Blaníkem only (Kamberk at 4:32–7:23), and
453 Vlašim now serves Kamberk, Předbořice, Smršťov and Louňovice, škola (the Kamberk works ended 13 Dec). The 2 Nov reason to
run every trip to Kamberk is gone: cut back to Louňovice. Benešov 16:35 → Louňovice, Louňovice 15:40 → Benešov, every 120,
rt 40 / 40, 1 bus, Step 4 window exact (was 48 min each way with a knot). Off: Benešov 14:05, 15:35; Louňovice 12:40.

**791** (B, treated as A: real minutes moved within 3 min). Uhlířské Janovice :07 → :10 (13:10–19:10), Čejkovice :33 → :34.
Typed rows moved to the real minutes; Benešov :45 unchanged. Exact again (UJ 4/4, Čejkovice 3/3). 2 + 2 buses; the Čejkovice
wait is 67 min (card).

**798** (B, treated as A). Benešov :18 → :15 (even hours), rt 69 → 72. Benešov 16:18 → 16:15; Sázava :31 unchanged. New
Benešov – Dlouhé Pole shorts 13:15 / 15:15 on 798's path (Boušice and Dlouhé Pole are on the modelled path), listed.

**848 Zdiměřice (group C, touched for coverage).** PID Haló 887 has a new loop Načeradec → Louňovice pod Blaníkem, Býkovice →
Načeradec (12 min; 9:55, 12:25, 14:10, 16:10, 17:10), Býkovice's only service. Added as an untimed leg of 848 Zdiměřice next
to the Novotinky loop (the owner's Haló rule; no extra bus). Coverage clean.

**Coverage of the Votice cluster.** The run's 980 / 980 counts only stops the feed serves 13–19, so the missing trips' stops
were checked separately: every 2 Nov afternoon stop of 532, 550, 554, 564, 566 and 569 in okres Benešov is on a modelled leg
of this run's schedule or on 532's design. 569's Sedlec-Prčice stops (okres Příbram) are on 454 of the Příbramsko sheet.

## Group B (card text)
- 337: Benešov 13:50 now on the :50 pattern; off Benešov 18:40 (was 13:40, 18:35); running time 84 → 76 min. Note updated.
- 406, 408, 426, 456, 457, 459, 796, MHD Benešov 2: text still true (stop changes not named on the cards; minutes checked).
- 453: 453 Vlašim runs via Šebířov and Kamberk (works ended), 73 → 70 min; off Vlašim 14:18 → 14:25. Card updated.
- 753: Benešov 14:30 → Neveklov 15:56 (was 15:51), Neveklov 15:57 → Benešov 17:25 (17:20), rt 86 / 88; Benešov → Netvořice
  18:35 → 18:30. Updated.
- 756: arrival at Nová Živohošť 14:51 (14:47), 39 min. Updated.
- 750, 791, 798: see group A.

## Drift check (coordinator follow-up)
`drift.py` (legs whose typed values stayed but exact hits dropped against 2 Nov):
- 337 Budějovická → Benešov: window no longer exact (real 15:37, 16:37; slot 15:35). Moved 15:35 → 15:37; card minutes updated
  (17:35 is 2 min off the folded :37). Now exact in the window.
- 796, 459, 483, MHD Benešov 1 (both legs): only the day count dropped, window still exact: left.
- 550, 553, 554, 564: the Votice cluster, designed from the pid.cz timetable; every cluster card (532, 550, 553, 554, 564, 566,
  569) now says its minutes are from the pid.cz timetable valid from 13 Dec because the export lacks those trips.

## Group C
Untouched except 848 (above). 382, 383 and 401 (built) untouched. 558, 568, 459 checked against the 13 Dec PDFs: afternoon as
on 2 Nov.

## Sheet texts
`notes`: 794 removed from the 0-minute-turn list; MHD Benešov 4 interlining reworded; Haló sentence names the Býkovice loop.
`sheet_options`: + "MHD Benešov 1 Terminál with MHD Benešov 2".

## Table (real minutes; every, slots, need)
| Line | Old | New |
|---|---|---|
| 337 | 120; Benešov 15:50, 16:50 / Budějovická 15:35, 16:37; 3 | 60; Benešov :50 / Budějovická :37; 3 |
| 339 | 60; Budějovická :20, Týnec :40; 3 | 60; :20, :35; 3 |
| 550 | 60; Vlašim :21, Beztahov :53; 3 | 60; :17, :53; 3 |
| 554 | 60; Votice :57, Kaliště :14; 1 | 60; :00, :14; 1 |
| 554 Smilkov → 554 Heřmaničky | 60; Votice :05, Smilkov :15; 1 | 60; Votice :05, Heřmaničky :35; 1 |
| 566 | 72; Votice 13:40, Vojkov 14:15; 1 | 180; Votice 15:35, Vojkov 14:15; 1 |
| 569 | 120; Miličín 15:15 → Sedlec 15:55; 1 | 120; Miličín circle 15:15; 1 |
| 750 | 120; Benešov 16:35 → Kamberk, Louňovice 15:40 (knot); 1 | 120; Benešov 16:35 → Louňovice, Louňovice 15:40; 1 |
| 791 | 120; Benešov :45 odd, UJ :07; 2 | 120; :45, :10; 2 |
| 791 Čejkovice | 120; :45 even, :33; 2 | 120; :45, :34; 2 |
| 794 | 120; Vlašim 16:45 (lay 0), Kácov 15:52; 1 | 120; 16:45, 15:45; 1 |
| 795 | 60; Vlašim :00, Zruč :35; 3 | 60; :00, :40; 3 |
| 798 | 120; Benešov 16:18, Sázava 15:31; 2 | 120; 16:15, 15:31; 2 |
| 849 | 120; Vlašim 16:50 → Jeníkov, Jeníkov 15:26; 1 | 120; Vlašim 16:45 → Pravonín, Pravonín 15:29; 1 |
| MHD Benešov 1 Terminál | – | 60; Terminál :20, Albert :26 (not via U Náhonu); 2 |
| MHD Benešov 4 | (not modelled) | 120; Terminál 16:21, Konopiště 16:33; 1 |
| MHD Benešov 6 | 120; 16:21, 16:33; 1 | not modelled (runs as 4) |
| 848 Zdiměřice | 480; + Novotinky loop | 480; + Novotinky and Býkovice loops; 1 |

Totals: 76 Simutrans lines, 140 buses on 2 Nov → 77 Simutrans lines, 142 buses with 532 (on this feed's schedule 76 and 141,
532 having no trips).

## Open questions
1. The Votice cluster needs an export that holds its 13 Dec weekday trips (coordinator). Until then 532 is missing from the
   schedule and 550, 553, 554, 564, 566, 569 cannot be audited on the feed.
2. 553: the feed's 13:36 / 15:36 via Popovice against the timetable's school-day 13:30 / 15:30 (via Popovice) and holiday
   13:36 / 15:36 (not via Popovice). Kept at 13:30 / 15:30; undecided until a later export.
3. MHD Benešov 1 Terminál: 2 buses by the builder; its real buses run on as MHD Benešov 2 at Terminál (pooling option on the
   sheet, bus count of the pooled line not worked out).

## Review reply (review-2026-12-03.md)
All five FIX rows applied; run clean (coverage 986 / 986 on the refreshed data, in which 532, 553 and 564 now carry their
2 Nov trips: all three pass Step 4 again, 553 exact at 13:30 / 15:30).
- 337: every 120 → every 60, Benešov :50, Budějovická :37 (typed values unchanged); note "Hourly … 17:35 is 2 min early", off
  "8 to 13 min off the hourly :37"; why rewritten. Sizing remark (3 buses on a 1-minute turn at Benešov, real buses wait an hour):
  left to the vehicle check, not changed.
- 554: note corrected. The reviewer is right: Heřmaničky 14:35 → Votice 14:50 → 15:00 Kaliště → 15:25, while the next Heřmaničky
  trip leaves 15:05, so two buses alternate; my "one bus" was wrong. Velké Heřmanice named on 556 (Příbramsko sheet).
- 566: every 120 → every 180 (Votice 15:35, Vojkov 14:15). Checked against the saved pid.cz timetable (school day): Votice 6:35,
  9:35, 15:35 sit on the 180 grid (9:35 ends at Vojkov, Sledovice 10:00, a stop of the line), Vojkov 14:15 exact; no window slot
  without a trip; 1 bus (33 + 67 + 34 + 46 = 180). Note says so.
- 756: `rt` 39 on Neveklov → Nová Živohošť (the slot trip's own time; need stays 1).
- MHD Benešov 1 Terminál: `notvia` Benešov, U Náhonu on both legs (now 15 / 16 trips of its own, no U Náhonu trips); note says
  Terminál 15:20, 16:20, 17:20 and Albert :26 (13:26–18:26, not 14:26), direct, not round Čerčanská; pooling option
  "2 buses instead of 3" on the card and in `sheet_options`.

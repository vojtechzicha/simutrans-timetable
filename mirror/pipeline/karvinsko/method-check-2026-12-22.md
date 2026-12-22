# Method check, 22 Dec 2026: Havířov and Karvinsko · Orlovsko · Havířovsko

Timetable of Tue 15 Dec 2026 (CIS JŘ export of 11 Dec; the 22 Dec export has the same trips). Replaces `method-check-2026-12-12.md`. Covers both
sheets: `karvinsko` (regional lines, Karviná and Orlová town lines) and `../havirov-karvina-orlova/havirov` (Havířov town lines). Numbers from
`../kraj/hko_check.py --table --trips` and the audits next to each config.json. State after two rounds of independent review on 22 Dec.

## How a line was set
1. Runs the timetable marks "bez přestupu" (JDF Navaznosti, `M` rows): one Simutrans line only where the run-on is regular or one part has no other line that
   carries it. The others are slots of their lines' own rows and are named in one sentence on both cards. A plain "navazuje" is only a guaranteed change of bus.
2. A change of line with everyone off: apart, unless one line of two to four rows needs fewer buses and the same buses really did it on 20 Oct 2026.
3. The plainest interval that gives at least the real number of departures each way 12:00–20:00 and is nearest to it. Three or fewer trips one way, or no
   interval in the minutes: the real minutes, every 480, two rows. Shift, factory, school and one-off trips: every 480.
4. A side line only for an end or a stop the main line does not serve, for shift and school trips, or for a real peak bus.
5. A one-way trip goes back empty (Every 0). In an every-480 row an extra slot is a real trip of another shift (eight hours earlier or later) where one
   fits, else the bus coming back ("f" slots in the authoring files). Both kinds are listed under To check.
6. Turns of at least 2 minutes; 1 minute only on 517 (Darkov, lázně), 537 (Závada) and 565 (Věřňovice), where one bus did it on 20 Oct 2026.
7. Podlesí, Těšínská and Podlesí, autobusové nádraží keep their names (no alias): the bus sets down at one and leaves from the other. 411 has 3 minutes from its
   arrival at autobusové nádraží (15:02) to its departure from Těšínská (15:05), as in the timetable.

## Result
1,167 real trips leave between 12:00 and 20:00. 1,063 have a typed departure of their line within 10 minutes that serves their first stop and reaches their last one, 85 within 30 minutes.
- **Five are further:** 405 18:36 (31), 418 14:40 (42) and 19:29 (34), 504 14:30 (57) and 18:56 (53).
- **Nine have a typed bus with another end:** 402 16:37 (garage), 441 12:04 (the 12:00 to Město), 502 14:30 (runs on to pošta), 535 18:55 (ends at Lutyně), 560 13:31 (the 13:30
  shift bus), 582 12:20 (Albrechtice, sídliště, which 581 serves) and 582 17:36, 18:36, 19:36 (Stonava, základní škola, which 581 and 583 serve).

- **Five have a bus near them that joins the road later:** 441 12:04 and 18:02 from Podlesí (583 + 441 comes in at Město), 553 13:06 from Karviná and 582 18:00 and 19:00 from Stonava, základní škola.

Every line has at least as many typed departures as real ones each way, except 418 (six and five against seven and four: its real runs are parts of the road), with 409 counted on 403, 414
on 410, 534 with 535, and 513, 514 and 520 together. All 529 stops served 13:00–19:00 are on a line. Žermanice, Zbytky is served one way only (367 to Havířov).
Counted at the stops, 12 have fewer typed than real buses 12:00–20:00, none on the Havířov page; the page lists them.

| Page | Simutrans lines | Buses, 12 Dec draft | Buses, first design | Buses now |
|---|---|---|---|---|
| Havířov | 25 | 49 | 57 | 53 |
| Karvinsko | 104 | 106 | 170 | 152 |

## Joined lines
| Line | Kind | Evidence, afternoon | Buses joined / apart |
|---|---|---|---|
| 583 + 441 | through | 5 each way "bez přestupu" (Karviná 12:21–16:21; Hranečník 13:00–17:00) | always joined (3) |
| 564 + 563 | through | 12:25 → 12:45, 14:07 → 14:46: both ways | always joined (1) |
| 448 + 445 | through | 18:50 → 445 19:35, 20:57 → 448 21:15: both ways, the only service of 448 to AVION | always joined (1) |
| 366 + 365 + 465 | through | 12:35 → 365 13:11 to Vidíkov, 465 13:35 → 366 13:47: the halves to Vidíkov fit no other row | always joined (1) |
| 401 + 406 | switching | 20 Oct 2026, after 12:00: 13 turns 406 → 401 at Pašůvka (2–4 min), 12 turns 401 → 406 at Prostřední Suchá (2–4 min, one 17); again on 22 Dec | 5 / 6 |
| 514 + 520 | switching | 20 Oct 2026: 15:11 → 15:30, 17:16 → 17:30, 19:16 → 19:25 at Staré Město | 2 / 3 |
| 442 + 441 | switching | 20 Oct 2026: 15:05 → 15:47, 14:40 → 15:17, 15:40 → 16:17 at Podlesí, 15:17 → 16:05 at Hranečník | 3 / 4 |

Inside 366 + 365 + 465 the turn at Vidíkov (13:21 → 13:35) is a switching one: apart, each half would need an empty way back (1 bus against 2).

## Run-ons named on the cards, not typed as a line
365 → 369 (11:50, 17:50), 365 → 366 (13:40), 366 → 369 (13:20, 16:58), 366 → 443 (18:58), 369 → 367 (14:45, 17:30), 369 → 368 (15:40), 369 → 365 (16:30), 369 → 465
(18:30), 465 → 369 (16:06), 465 → 366 (12:29). Each trip has a slot of its own in its line's rows; typed as lines of their own they took nine buses more and typed most trips twice.

**366 + 443 as one hourly line** (both every 60, both at Podlesí) was tried and left apart. The link is a single one, 18:58 → 19:46, and no 443 runs on as 366, in the timetable or on the live map of 20 Oct
and 22 Dec. With the usual running times the round takes 3 buses instead of 4, but with a 3-minute wait at Podlesí: the longest real 366 (50 minutes to Těšínská, 52 to the bus station) comes in after the 443 has left,
and it is 4 buses again. Three buses would hold only with 366 moved by 3 minutes. Of the eight joined trips 12:00–20:00 three are within 10 minutes of a real bus in both halves.

## Spacing on shared roads
`../audit/spacing_check.py` over all the sheets of the kraj (`--all`), and by hand for 369 / 442 + 441, 582 / 583 + 441, 535 / 546 and 581 / 514 / 519 (mean wait 12:00–20:00):
- **409** ran at the minutes of 403 over its whole road and has no stop or end of its own. The real 409 fills the hourly 403 of the evening up to every 30 minutes, which 403 does here
  all day, so 409 has no line: 16 typed against 15 and 16 real on that road.
- **No line moved.** Best whole-line shift within the limits (fit, other roads): 369 / 442 + 441 1.5 min, 582 / 583 + 441 2.3, 535 / 546 0.2, 581 / 514 0.6, 581 / 519 0.4: under 3 minutes each.
  553 Lutyně by −11 would save 4.4 min, but the wait there is already shorter than the real one (14.8 against 15.4 with 558, 14.9 against 19.0 with 543).

## Taken apart
| Pair | Why | Buses apart / joined |
|---|---|---|
| 405 out of 401 + 405 + 406 (12 rows in the draft) | switching, long circuit | 405 2 + 2; the ring of 401 and 406 stays |
| 402 / 404 / 412 | switching | 3, 4, 3 / 10 |
| 513, and 514 to Ráj, out of the 514 circuit | switching | 1, 1 + 1 + 1 / – |
| 501 / 503 / 504 | switching | 1, 1, 1 / 1 |
| 534 / 535 | no bus did it on 20 Oct (they go on as 531) | two plain hourly lines, 3 and 3 |
| 555 / 557–560, 534 / 533 | a guaranteed change only; no bus seen running through | – |
| 543 → 546 | switching, one way only | – |

## Interval lines with clearly more typed than real departures
- **442** and **442 + 441:** 40 to Havířov against 23: the pattern of 14:00–17:30, repeated outside those hours; on the card.
- **543** (8 and 8 against 5 and 2, 2 buses): from Ostrava the real buses keep :12 every hour, which needs two; the way back runs as 546 in reality.
- **546** (8 and 8 against 5 and 4, 3 buses), **553 Lutyně** (8 and 8 against 5 and 5), **560** (8 and 8 against 5 and 5, 1 bus), **537 Závada**, **552**, **452**, **557**: every 90 was tried. It is 30 to 36 minutes off on
  546, 553 and 560, and 560 has one bus either way, so these three stay hourly. 452, 537 and 552 have three or four trips each way and run at the real minutes instead. 557 runs every 80 with
  one bus, each real trip with a slot of its own, up to 28 minutes off (at the real minutes it needs three buses, or two with the 14:58 moved by 20).
- **501 and 502** (main lines) have one or two trips each way in eight hours and run at the real minutes.
- **366** (8 and 8 against 7 and 5), **440** (every 30, the real minute), **558**, **559**: the nearest interval that holds the busier direction.
- **More than twice the buses of the draft:** 505 (3 against 1: three real ends), 543 (3 against 1: the hourly service and the bus from Karviná), 583 (5 against 2: with the 441 half of the through line, 4 in the draft).

## Audit flags
**Step 4** (`audit-step4.md`): 254 timed legs, 170 pass.
- *Every 480 or 240 (EMPTY):* the flagged slot is a real trip of another shift, the bus coming back, or moved by a few minutes so that fewer buses are enough (410 pošta, 411, 420,
  441 B, 537, 583 Podlesí). 417 Podlesí and 537 (FEWER) leave real trips to another line of the card. All listed under To check.
- *Interval lines (EMPTY):* the real trips keep no minute (365, 366, 369, 418, 419, 440 Bartovice, 445, 518, 532, 538, 553 Lutyně, 557, 558, 559, 560), or the window reaches past the
  hours the pattern is exact in (403, 405, 410, 417, 440, 451, 504, 512, 514, 514 + 520, 533, 535, 543, 546, 555 Mírová, 582). The slots with no real bus are in each row's Fit column and under To check.
- *FEWER:* 441 and 442 + 441 share 441's departures from Podlesí, 534 and 535 the ones of Hranečník: together they are complete.  *MORE:* 404 after 17:12, when the real line thins out to every 30.

**Branch** (`audit-branch.txt`): 502 Lazy, the 14:30 ends at Lutyně, autobusové nádraží instead of pošta: on the card.
**Path** (`audit-path.txt`): 440 14:13 and 17:43 (Bartovice road, own line), 451 around 17:30 (Dukla, náměstí), 452 (four roads), 502 14:30, 535 at :25 (numbered 534, its road by Doubrava),
553 13:32 (power station): same ends, said on the cards.
**Passing** (`audit-passing.txt`): EACH WAY 366, 369, 445 and 555. 366, 369 and 445 keep no minute (up to 20, 25 and 13 minutes off); the early trips of 555 (12:30–14:03) come before the half-hourly
pattern, 12 to 20 minutes off. The ONE WAY lines are the approximate ones above.
**Thin** (`../audit/thin_both.py`): two side roads. 451 by Orlová, Město, náměstí (5 and 4 real) and 533 by Nové Město, Osvobození (3 and 2 real): other lines of the page stop there at least as often as all the real buses do.
**Simplify** (`audit-simplify.txt`): no every-480 line over the limit of rows. The script does not count legs without a timetable, so its LOST and THIN lines for 563 and 583 are the through legs;
the other LOST trips are interval lines within 30 minutes. SWITCH: the lines above; 535 only reads a second number's trips (534 at :25) and keeps one number on the card.

## Vehicles
Every Simutrans line has its buses from the kraj-wide handout `../registers/MSK/2026-12-22/roster.json` (live map of 22 Dec, then the poll of 20 Oct, then free buses of the garage).
`../kraj/hko_check.py` compares each line's buses on the page with the handout. No bus is carried from the October sheets any more. Every bus has its pak object.

## Coaches
`../kraj/karvinsko_coaches.py`, on the model of the Brno coach cards: two rows between the first and the last Czech stop, every 480 at the real minutes of Tuesday 15 Dec 2026, the coaches counted from
the round with at least 5 minutes at each end. 16 cards, 41 coaches. `../kraj/hko_check.py` counts values, need, stops, vehicles and objects again.
- **Days:** a trip belongs to the day of its first Czech call, not of its first stop abroad. 075 runs from Ostrava on Monday, Tuesday, Thursday and Friday and from Plzeň on Tuesday, Wednesday, Friday and Saturday.
- **107** (870107) runs every 180. The real departures from Brno are 10:10, 12:40 and 15:42, gaps of 150 and 182 minutes; at the real minutes it would need three coaches.
- **316:** two coaches a day each way reach Ostrava; the other four each way on a Tuesday run Brno – Wien and stop in Czechia only at Brno, so they are not typed.
- **No card:** 023 (no coach on a Tuesday), 145 (its only timetable ended on 12 Dec 2026, in both exports), 273 (its card is on Ostrava buses).
- **Vehicles** (`../kraj/data/karvinsko_coaches.txt`, seznam-autobusu.cz read on 22 Dec 2026): 7 are recorded on their line (107 two, 109 three, 414 two, the last of them in 2024 and 2021), 12 are coaches
  of the line's operator (TransTempo, NIKOLO, NIKOLO CZ), 22 are chosen. The register has no record at all of 033, 075, 112, 191, 249, 419, 447 and 510, and none that fits of 138, 167, 281, 287 and 316. The cards show the nearest
  object the game has where the coach's own is missing.
- **No coach is carded twice:** none of the 16 licences and none of the vehicles is on another page of the site or the working folder.
- 109 and 316 have new timetables from 11 Jan 2027: the minutes between Czech stops are the same (109 leaves Ostrov at 15:50 instead of 15:48).

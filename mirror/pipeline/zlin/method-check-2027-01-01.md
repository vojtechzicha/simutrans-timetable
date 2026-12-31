# Method check, Zlín · Otrokovice (city page), network of 1 January 2027

Written 31 Dec 2026. It covers what changed against `method-check-2026-12-22.md`; everything not named here still stands there (the lines 1, 2 + 6, 3, 4 + 5, 11, 12, 13, 15, 155 and all buses).
Timetable: CIS JŘ exports of 30 Dec 2026, trips of Tue 12 Jan 2027. Before: `pipeline/_snapshots/january-2026-12-31/zlin/`.

## Is it the lasting timetable
- 24 of the 39 DSZO licences have a version from 1 Jan to 30 Jun 2027. The other 15 keep the one of 13 Dec, also to 30 Jun: 825006, 012, 046, 047, 051, 052, 053, 090, 091, 092, 156, 826055, 056, 057, 093. No licence has a later version in this export.
- The trips of 12 Jan are the same on eleven January workdays (4 to 19 Jan) and on 9 Feb, 16 Mar, 20 Apr, 18 May, 15 and 30 Jun.
- The versions of 24 to 31 Dec are the holiday service: not modelled.
- 825046, 826055, 826056 and 826093 still have two versions with the same dates. The files read (`prefer_inner`) hold the same trips as those read in the export of 9 Dec. 825035 and 825036 have one version now.
- Own reader: stops and times of all 1,861 trips equal `trips.json`; the 1,572 other workday trips are shut out by their dates.

## Totals
| | 13 Dec | 1 Jan |
|---|---|---|
| Simutrans lines | 29 | 28 |
| Rows with a timetable | 58 | 56 |
| Typed offsets | 72 | 62 |
| Vehicles | 78 (52 + 26) | 76 (50 trolleybuses + 26 buses) |

Really moving at once 13:00–19:00: up to 43 trolleybuses (14:50) and 24 buses (15:20).

## What changed in reality, and the design
| Line | Real change | Every | Typed, old → new | Vehicles | 14:00–16:00 real / typed | 12:00–20:00 |
|---|---|---|---|---|---|---|
| 7 + 8 | 7 by náměstí Míru, no longer by the hospital (35 → 21 min). 8 is printed as 8 all the way, no longer as 1 | 12 | Univerzitní park 7 → 8; Valachův žleb 0 | 7 → 6 | 10 / 10 each way | 29, 30 / 40 |
| 9 | A ring Středová – Školní – Slovenská – hospital – Kúty – náměstí Míru – Středová; no 10 or 13 on it | 72 → 12 | one row, 0 | 4 + 1 → 4 | 10 / 10 | 30 / 40 |
| 10 | Only Malenovice – náměstí Míru, every 34 to 37 min instead of 17 to 20; the trips of 14:23, 14:59 and 15:36 are gone | 18 → 36 | 10 → 28 | 3 → 2 | 3 / 4 | 4 / 13 |
| 14 | By Školní and náměstí Míru, 28 min each way; other minutes | 24 | Středová 8 → 18; Filmové Ateliéry 5 → 4 | 2 → 3 | 5 / 5 each way | 16 / 20 |
| 16 | Other minutes | 24 | Prštné 21 → 2; Středová 20 → 6 | 2 | 6 and 4 / 5 | 12, 11 / 20 |

- **7 + 8** stays one card: 7 has trips only out and 8 only back, so the same trolleybuses run both. One round is 72 minutes.
- **9**: 41 minutes and 7 at Středová, as really (14:40 in, 14:49 out). Real 15:11 and 15:23 are 2 minutes before the slot, 15:52 is 3 after.
- **10**: 14:05 exact, 14:41 and 15:17 a minute off; 15:53 stands for 15:58, which ends at náměstí Práce. Two trolleybuses as really.
- **14 and 16** were set as a pair again: Středová :07 / :19 / :31 / :43 / :55, exact for both from 14:07 to 15:31, and 6 minutes from the 9s. 14 needs a third trolleybus: 28 + 6 + 28 + 10 = 72 minutes.
- **4 + 5**: same minutes, same road. The short round is printed 5 and 4 only. **13**, **1**: their own trips keep the values; only the pieces run by 9 and 8 left the numbers.
- Changes without a new value: 2 (depot trips), 15 (13:56 → 13:41), 11 (two morning trips), 3, 31, 32, 33, 35, 36, 38, 99 outside 12:00–20:00, 34 and 70 none on this day.
- 14 Středová – Sportovní hala (17:30, 18:08, 18:48, 19:28; back 18:08, 18:48, 19:28) is no branch by the rule: two trips back before 19:00, all after the peak. Named on the card.

## Shared roads, mean wait 14:00–16:00, real / typed (minutes)
Čepkov → Slunečná 1.7 / 1.6, back 2.2 / 2.5; Univerzitní park → Příluky 5.9 / 5.4, Pančava → Slovenská 5.7 / 5.7; Slovenská → Lesní Čtvrť 6.2 / 6.5, back 5.7 / 6.1; Podhoří → náměstí Práce 7.6 / 7.8, back 9.5 / 8.4;
Dlouhá → Kúty 2.6 / 3.0, back 2.6 / 2.8; Slovenská → Příční 4.6 / 4.9, back 3.0 / 3.5; Školní → Vršava 4.4 / 5.1.
- Slunečná → Čepkov: 8 and 9 come in the same minute every 12 minutes, 6 and 14 or 16 in the same minute 6 minutes later. This is the real timetable (14:04 to 15:10 without exception), so it stays.
- `spacing_check.py` lists 9 and 7 + 8 with 1, 11 and 12 on Školní – Slovenská – Příční. 9 and the Příluky trolleybuses really pass Slovenská a minute apart (14:01 / 14:02 to 15:13 / 15:14). Real minutes stay.

## Vehicles
- 462 (the 7 + 8 trolleybus with the fewest records of the type it has three of) and 217 (10) are not needed. 242 goes from 9 to 14: a 32 Tr with a battery, recorded on 14 on 17 Dec. 251 of the round line joins 9.
- 251 to 14 would be one move less, but no battery or generator is known for a 26 Tr.
- Fixed in `registers/ZLK/pin.json`. All 76 are recorded on their line. The records are from the old network (13–23 Dec).

## Checks
- Own simulation of the rounds: the same need on every line. ORIGIN, RANGE, FOLD, RATE: none.
- Step 4: 56 timed legs, 39 pass, 17 have a slot without a real trip within 3 minutes: the 16 of 22 Dec and 10 at 15:53. None fewer than real.
- Branch and path: only 12's 14:21, as before. `simplify_check.py`: no stop lost, 23 Simutrans lines unchanged.
- `thin_both.py`: 1 (13 / 13 against 8, after 17:00), 5 (its evening trips to Vršava are the long round of 4), 14 (the evening trips to Sportovní hala).
- Run-ons: `through-links.tsv`, 146 rows: 62 typed, 25 dropped, 13 depot runs, 46 turns. No new line every 480.
- Of 416 real pairs of neighbouring stops 13:00–19:00, 20 are on no line, all single trips or lines left out.

# PID regional: through buses (4 Dec 2026)

The owner: "now I know PID has some direct buses (at Dobříš and Příbram) - can you find them?" and then "model all based on
all modeling rules you know of". A through bus is one vehicle that runs a trip of line A and then, at the same stop, a trip of
line B (PID GTFS `block_id`). All pairs: `data/derived/transfer_plan_2026-12-03/through_pairs.json` (afternoon trips, turn
minutes, share of each line's trips at that stop, oblast of each line).

## The rules that decide (in kb/rules)
- `fork-schedule.md`: "Through-running is one line only if every vehicle runs through." A Simutrans line repeats all day both
  ways, so a through line needs the through running in both directions (3+ afternoon trips each way, the branch rule) and both
  ends at the same rate.
- `bus-sheets.md`: the regional method (Step 4, branches read where trips pass, Step 5b pairing, outstation rule, no empty
  returns just for frequency), one Simutrans line per real line unless the real buses run it as one, every slot a real trip.
- The Prague bus sheet models its companions the same way (`praha-bus/states/2026-12-13.json` → `regional.through`: "every
  trip of the regional line starts or ends at the minute a city trip ends or starts at the same stop: one through trip").
- Current timing / stand rules (supersede older ones in bus-sheets.md): hubs (`hubs.json`), every line of a hub's connections
  timed at its real minute; stands PID's own, split into bays where buses stand at once. You do not touch those: the
  coordinator reruns 08b / 08c after your change.

## To model (both ways, 3+ afternoon trips each way)
| Stop | Pair | Afternoon trips | Sheets |
|---|---|---|---|
| Horoušany, u rybníka | 343 ⇄ 344 | 8 / 7 | Praha-východ |
| Mochov | 354 ⇄ 662 | 6 / 6 | 354 Praha-východ, 662 Kolínsko |
| Roztoky, nádraží | 340 ⇄ 359 | 10 / 4 | Praha-západ (check the rates: 10 one way, 4 back) |
| Nižbor, u lípy | 631 ⇄ 649 | 4 / 4 | Berounsko (the card offers this as pooling "not applied") |
| Benešov, Terminál | MHD Benešov 2 ⇄ 4 | 4 / 4 | Benešovsko (town lines: every line number stays on the sheet) |
| Hořešovice | 389 ⇄ 589 | 3 / 3 | Kladensko |

For each: read how the two lines are modelled now (`oblasti/<id>/lines.json`, `schedule.json`, the readings with the 0–5 min chain
test and the 2 Nov bus chains), confirm the through running in the data (cite the trips and, where the live map has them, the
buses), and model the through running as one Simutrans line (A → stop → B and back) on the card of the line it belongs to most,
the other card saying so. Trips of either line that do not run through stay on their own Simutrans lines. Several of these
designs now use a 0-minute turn at the junction (`lay: 0`, 662, 344, 340): that was the 406 mistake (a lay 0 is only for a turn
the real bus makes; through running is the real form of it). Check every leg with Step 4 and the audits; the bus need follows
from the pattern.

Cross-sheet (354 / 662): find out whether one oblast's leg can read the other oblast's trips (`odis-regional-hko/scripts/
05_schedule.py`, how `other_sheets` works); if not, keep each line on its own sheet with the through running in both notes and
say so. Do not invent a mechanism that the scripts do not have.

## Not to model as a line (one way only): give them a sentence on the card
324→627 Smečno, 362→332 Jílové, 586→590 Nové Strašecí, 480→747 Všetaty, 304→404 Zličín, 734→733 Sezemice, 379→666 Brandýs,
591→590 Vraný, 390→440 Štěchovice, 781→741 Potěhy, 641→640 Zdice, 448→318 Řitka, MHD Benešov 1→3, and the two Příbram pairs
393→472 / 393→521 (afternoon out only; back only in the morning at another stop). For the Příbram pairs work out what a through
line Smíchov – Příbram – Březnice and – Rožmitál would cost in buses against today's design, for the owner's choice.

## Built lines and wording
Built: 337, 339, 382, 383, 401, 406 (`pnpm built`). None is in a pair above; if a change would touch one, stop and say so.
Card text short and plain (`kb/rules/sheet-wording.md`). Update stale text that offered these as pooling "not applied" or
"waiting for the December poll" (631 + 649, 389, 476 / 480 / 747 …).

## Running
Edit only the oblasts' `lines.json` and write `oblasti/<id>/through-2026-12-04.md`. Run `python3 -X utf8 pid-regional/scripts/
run_oblast.py <id>` (no --final) from the pipeline folder. Do not run 04_vehicles, 06_render, 08b or 08c. Final message: per pair
the old → new Simutrans lines (every, slots, need), the one-way notes added, the Příbram option with its bus cost, anything you
could not decide.

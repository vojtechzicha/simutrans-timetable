# Brief: simplify one regional bus sheet (Jihomoravský kraj, 22 Dec 2026)

The owner builds these cards by hand in Simutrans. They turned down cards with many timed rows every 480 ("I'm not doing that, simplify that";
"we found some new mistakes with many rowed 480 services"). Your job: redesign those lines of ONE sheet so every card is quick to type, without
making any line thinner or shorter than it really is.

Working folder (PIPE): `<working folder>/pipeline`. Your sheet: `PIPE/<sheet>/`.
Repo with the rules (read only for you): `<repo>`.

## Read first
1. `kb/rules/bus-sheets.md` in the repo: "Simplified cards", "Which pairs", "Through or switching", "Real frequency and real ends", "Apart means typed apart", "IDS JMK specifics".
2. `kb/rules/fork-schedule.md` (loops, directions need not join up) and `kb/rules/sheet-wording.md`.
3. `PIPE/mlada-boleslav/authoring/set_lines.py`, lines 20, 70, 72, 40, 41: the worked example of a simplified card.
4. `PIPE/<sheet>/authoring/set_lines.py` whole, and `PIPE/<sheet>/method-check-2026-12-18.md`.

## What to redesign
- Every every-480 Simutrans line with more than **4 rows** (more than 6 for a through join).
- Every switching join (number changes, passengers get off) of more than 4 rows: the lines go apart, each typed with its real trips.
  Correction (22 Dec, evening): a switching pair that saves buses and fits in two to four rows (A out, B back) is ONE line. Never two lines that each run back empty.
- Every public line cut into one-bus strings (names ending B, C, D …, or a time): regroup it by pairs of ends, not by bus. Leave the split only where
  each part already is a plain two-row line of its own pair of ends.
- Nothing else. A line within the limit keeps every value, stop and name exactly (its bus stays, and the owner may have built it).
  If a redesigned line needs a trip that an unchanged line types, leave the unchanged line alone and count its slot.

## How (per pair of ends; corrected 22 Dec, evening)
The owner's own four simplified cards (664, 462, Mladá Boleslav 70 and 40) all became a plain interval with one or two buses, with the minutes bent. So work out
both forms and compare them:
- **Interval form:** two rows, every 30, 60, 90, 120, 180 or 240. Take the longest interval that still gives at least as many departures each way 12:00–20:00 as the
  real line. Each end at the minute most real trips keep, or the one closest to all of them; then move the far end within a few minutes if that closes the round
  with one bus less.
- **Exact form:** two rows every 480 with the real departures (`X(...)`, Offset + Also at, at most 8 a row).
Take the **interval form** when a pair has 4 or more trips each way and it needs no more buses than the exact form. Take the exact form for 3 trips or fewer, for shift, factory,
school and only-service trips, and where the interval would need more buses.
Fold short variants: a short trip whose road is part of a longer line counts towards that line's number of departures; together the lines on a shared road must give at
least the real number of departures there. Don't give a short variant its own line only to repeat stops others already serve often enough.
Aim: about the real number of buses. If a public line needs more than twice the buses it had before, look for a better set of lines.
On the card: one sentence that it is simplified, and the real minutes stay visible in the card's own list of real departures. Under To check: one entry per line, not
one per trip.
- A branch or variant with stops of its own: a two-row line of its own (every 480, its real trips), or let the main line run by it if a real trip does.
  A variant whose stops the main line has: fold it in.
- Three or four rows only where the real round needs them (a triangle, a loop with two ends, a stop served in one direction, an empty return after an All off).
- **Through joins stay** (trips linked by the IDS JMK vehicle block, `block_id`; the current notes say which): A → number changes → B and back in at most 6 rows.
  If the present through line is part of a longer one-bus string, keep the through pair and cut the rest off into plain lines. Never cut a through pair,
  and never invent one.
- Shift, factory, school and only-service trips: exact, every 480, two rows.
- No empty returns just for frequency; one only where a real trip has no partner back (as Mladá Boleslav 40) or to close a one-way through run.
- A turn is at least 2 minutes unless the present design shows a shorter real one. No every 720 / 1440. No ½ minutes.

## Must hold (I check all of it)
- Per line and direction at least as many typed departures 12:00–20:00 as real ones; trips go to their real ends; every village and factory with an
  afternoon bus keeps one (coverage as before: no new uncovered stop).
- More buses are fine, up to what the plain lines need. Don't save a bus with a circuit.
- One Simutrans line name = one pair of ends. Names: the line number, plus the far place where a number has several (`257 Kunštát`), never a letter
  or a bus. Keep the present name for the main line where it stays the main line.

## Texts (they go on the owner's page: short, plain English, no method talk)
- `note` of the line: what the line does and when it runs; then one sentence what was simplified ("Simplified: the real buses run … ; before 22 Dec this was
  one bus every 480 with 12 rows"). Never write "on the owner's word".
- `why` of each Simutrans line: ends, times or minutes, running time, how many buses. No counts you did not check against the output.
- Correct every other sentence on the sheet (notes, `unmodelled`, `owner_checks`, `network_state`) that names a line you changed or removed.
- `owner_checks`: one entry per redesigned line that no longer types every real trip exactly: what is typed, the real trips with no slot, the slots with
  no real bus, and the other way with its bus count.

## Working
- Edit only `PIPE/<sheet>/authoring/` (and a new `PIPE/<sheet>/method-check-2026-12-22.md`). Do not touch: the repo, `PIPE/kraj/`, `PIPE/odis-regional-hko/`,
  `PIPE/registers/`, other sheets, `data/derived/roster.json`, anything of the pak. No git, no publishing, no browser, no subagents. Don't read `~/Models`.
  Use literal paths in shell commands (a hook blocks paths built from shell variables).
- Run: `cd PIPE/<sheet> && python3 scripts/run.py --audits` (2 seconds). Then `cd PIPE && python3 -X utf8 audit/simplify_check.py <sheet> --md <sheet>/audit-simplify.txt`.
  It compares with the snapshot of this morning (`PIPE/_snapshots/jmk-2026-12-22/<sheet>/`): LIMIT must be 0, SWITCH may list only through joins, THIN none,
  STOPS none. In the interval form LOST lists real trips more than 10 minutes from a slot: that is expected there; count them, don't explain each. The check is a floor: read each redesigned line yourself against the real trips.
- Audits (`audit-step4.md`, `audit-branch.txt`, `audit-path.txt`, `audit-passing.txt`): every new flag is fixed or explained.
- `method-check-2026-12-22.md`: per redesigned line the real trips 12:00–20:00 each way, what is typed, what is left off and why, buses before → after.

## Report back (your last message, plain text)
1. Table: public line | before (Simutrans lines, rows, buses) | now (name, every, rows, slots, buses) | real trips each way 12–20 | typed each way.
2. Through joins kept, with the block evidence. 3. LOST trips with reasons. 4. Buses before → after for the sheet. 5. Anything you are unsure of, plainly.

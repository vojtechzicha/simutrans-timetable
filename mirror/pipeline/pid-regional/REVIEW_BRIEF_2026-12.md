# PID regional sheets: line-by-line review of the 13 Dec 2026 changes

Written 3 Dec 2026. Designers moved every PID regional oblast onto the 13 Dec 2026 timetable (service day Tue 15 Dec 2026,
`DESIGN_BRIEF_2026-12.md`). You review their changes **independently**, line by line, against the data. Your job is to find what
the owner would catch before the owner sees it. Do not trust the designer's conclusions; check them.

## Read first
- Working folder `~/Documents/personal/transport fun/Simutrans-Timetable/pipeline`: `pid-regional/DESIGN_BRIEF_2026-12.md` (what
  the designers were asked), `pid-regional/REVIEW_BRIEF.md` (the November review brief: its checklist of 12 points applies in
  full), `pid-regional/README.md` (the last section, "The 13 Dec 2026 timetable"), `odis-regional-hko/README.md` "How a line is set".
- Repo `~/Developer/github-vojtechzicha/simutrans-timetable`: `kb/lessons.md` (all of it), `mirror/pipeline/bus-schedule-method.md`,
  `kb/rules/bus-sheets.md`, `kb/rules/fork-schedule.md`, `kb/rules/sheet-wording.md`.

## What to review, per oblast you were given
- `oblasti/<id>/review-list-2026-12-03.md`: every Simutrans line whose every / need / typed values / stops changed (old → new;
  typed values are minutes after 01:00 with the loop −1 applied, as the builder writes them). **Review each listed line.**
- The designer's `oblasti/<id>/method-check-2026-12-03.md` and `update-2026-12-13.md` (the groups).
- Data: `oblasti/<id>/data/derived/reading/<L>.txt` (every trip of 15 Dec at the core points), `schedule.json`, `audit-step4.md`,
  `audit-branch.txt`, `audit-path.txt`, `audit-passing.txt`, `audit-plates.txt`, `_coverage` in schedule.json.
- The 2 Nov state for comparison: `/private/tmp/claude-501/s/691185510269/scratchpad/pidreg-before/oblasti/<id>/` (lines.json,
  schedule.json, readings). Read only.
- The rendered sheet: working folder root `PID <Oblast>.html` (ASCII file name). Read the cards of the listed lines: notes and
  whys must be true for 15 Dec, short, plain, no abbreviations.

## Settled, do not re-open
- The November rules (REVIEW_BRIEF point 12), and: buses are the 2 Nov roster kept where possible (owner, 3 Dec: "The vehicles can
  remain from 2026 roster where possible, we'll do a sanity check once the buses are on the road"); do not review bus choices.
- Benešovsko 382, 383 and 401 are built in the owner's game and match the save: they must be unchanged.
- The Votice-area lines 532, 550, 553, 554, 564, 566, 569 (Benešovsko): the 3 Dec export lacks most of their weekday trips from
  14 Dec; 532, 553, 564 use their 2 Nov trips (pid.cz shows the same timetable), 550, 554, 566, 569 were set from the pid.cz
  timetables valid from 13 Dec. Their EMPTY Step 4 rows are expected. Check the design against the timetable the method check
  quotes, not against the feed.
- Long works are modelled as they run; short ones (ending within about two weeks of 13 Dec) as the regular timetable.

## Output
Write `pid-regional/oblasti/<id>/review-2026-12-03.md`: one row per listed line · verdict (PASS / FIX / ASK OWNER) · what is
wrong, with the real 15 Dec minutes as evidence · the concrete fix (the lines.json change). Then cross-line problems (bunching at
shared termini, coverage, pairing, a C line that should have changed). **Do not edit lines.json.**
Final message: per oblast the counts (PASS / FIX / ASK) and every FIX and ASK row in one line each.

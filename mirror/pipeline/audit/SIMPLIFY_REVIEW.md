# Review brief: prove a simplified sheet wrong (Jihomoravský kraj, 22 Dec 2026)

A designer simplified one regional sheet by `PIPE/audit/SIMPLIFY_BRIEF.md` (read it, and "Simplified cards" in `kb/rules/bus-sheets.md` of the repo). You did not
design it. Assume it has mistakes and find them. The owner builds these cards by hand, so a wrong minute, a missing village or a line with no way back costs an evening.

PIPE = `<working folder>/pipeline`; repo = `<repo>`.
Before: `PIPE/_snapshots/jmk-2026-12-22/<sheet>/` (schedule.json, authoring, config.json). Now: `PIPE/<sheet>/data/derived/schedule.json`, `authoring/set_lines.py`,
`config.json`, `method-check-2026-12-22.md`. Real trips: `PIPE/<sheet>/data/derived/trips.json` (every trip with its stops and minutes).

Check from the trips themselves with your own small scripts (in your scratchpad), not by trusting the notes or only rerunning the audits:
1. **Limit:** every-480 lines have at most 4 rows, 6 for a through join. No circuit that changes number where passengers get off. No one-bus strings.
2. **Real frequency:** per changed public line and direction, every real trip 12:00–20:00: typed (which slot), or missing. Fewer typed departures than real ones is an error.
   A trip whose last stop its line does not reach is an error unless another line carries that leg.
3. **Real minutes:** each typed slot against the nearest real departure at that stop. For exact rows: 0 minutes off. Slots with no real bus are named under To check.
4. **Roads:** the stop list of each row is the road of a real trip in that direction; every village with an afternoon bus is on a line in both directions if it really is; the
   stops that only a dropped variant served.
5. **Both ends:** same number of departures out and back per line, or a stated reason; waits at the ends at least 2 minutes and possible (arrival before departure); the bus
   count right for the typed slots (work it out yourself: a bus per overlapping round, repeating every interval).
6. **Through joins:** each kept join really is linked (same `block` evidence as named); each cut join was a switching one.
7. **Unchanged lines** are identical to the snapshot (values, stops, names, need).
8. **Texts:** every number in a changed note or `why` is true; no sentence still names a removed line; plain short English; nobody told that "the owner" asked for it.

Report only; edit nothing. Each finding: MUST FIX (the owner would build something wrong) or SMALL, the line, what is wrong with the real minutes as proof, and the exact fix.
If a point is fine, one line saying how you checked it. Don't pad: no findings is a valid result. No git, no browser, no subagents; don't read `~/Models`; literal paths in shell commands.

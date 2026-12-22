# Second pass: lines thinner than reality (Jihomoravský kraj, 22 Dec 2026)

The owner's rule of 19 Dec 2026: "Fix both so lines run on real frequency (when ever i wanted anything else)". A line runs in the game as often as the real one; don't ask, fix it.
`cd PIPE && python3 -X utf8 audit/thin_both.py <sheet>` lists the public lines that, on some stretch, type fewer departures 12:00–20:00 than the real ones in BOTH directions
(one-way peak extras, "buses going home", are already left out). Most are every-480 lines of 5 to 8 departures standing for 9 to 26 real ones: a row holds at most 8, so
they can never be right. This pass goes beyond "leave lines within the limit alone": every line on that list is yours to fix.

For each line on the list:
1. **Main road thin** (typed > 0, but fewer than real): the **interval form** of SIMPLIFY_BRIEF.md: two rows, every 15, 20, 30, 60, 90 or 120, at least the smaller real direction's
   number of departures on its busiest stretch. Several ends on one road: the main line on the interval to the end most trips reach; a branch of its own only for villages of its own.
   Count all lines on the shared road together.
2. **A side road thin** (typed 0 or 1): if at least 3 real trips each way take that road, send the main line by it (when the real trips do) or give it a two-row line. If the stops there are
   served as often as in reality by another public line on the same sheet, leave it and say so in the method check. 1 or 2 trips each way: leave it, unless a village has no other bus.
3. Running times and stops from a real trip. Count the buses: about what the old line had, more only where the frequency really needs it. Say the new number on the card.
4. If a listed gap is only an artefact (a stop named twice, a loop read in both directions), say so in one line in the method check and leave the line.

Everything else as in SIMPLIFY_BRIEF.md: at most 4 rows, through joins stay, texts short and true, unchanged lines identical. Afterwards `thin_both.py <sheet>` may list only lines you explained
in `method-check-2026-12-22.md`, and `simplify_check.py` must still show LIMIT 0, STOPS none.
Report: a table of the lines you fixed (every, minutes at both ends, real / typed each way on the busiest stretch, buses before → now), the ones you left with the reason, the bus total.

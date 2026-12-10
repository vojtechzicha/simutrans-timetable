# Praha-východ and 377 (Mělnicko): the timetable from 4 January 2027 (10 Dec 2026)

Owner, 10 Dec 2026: "can you make sure this is included in our sheets?" (PID's post on the permanent changes around Brandýs).
Source: PID's draft timetables (pid.cz article of 1 Dec 2026, PDFs in `data/raw/drafts/2027-01-04/`, read by
`scripts/02c_drafts.py`; `config.drafts`). Final timetables were up only for 302 and 378. Trip counts match the 15 Dec export on
every line where only minutes change (377 110, 379 46, 302 79, 669 40, 670 21).

| Line | Old (every, buses) | New (every, buses) | What changed |
|---|---|---|---|
| 302 | 302 60 ×2; 302 Vinořská 60 ×2 | 302 60 ×1; 302 Kocanda 60 ×2 | via Vinoř instead of Kbelský hřbitov; turns at Kocanda |
| 321 | 60 ×2 | 321 60 ×4; 321 Čelákovice 60 ×2 | on to Čelákovice; hourly short Brandýs – Čelákovice |
| 343 | 60 ×1; Zeleneč 480 ×1 | + 343 Mstětice 480 ×1 | the Horoušánky school trips come over from 353 |
| 346 | 30 ×2 (loop) | 346 60 ×1; 346 Benátky 60 ×2 | the old 667 path to Benátky; no more Brandýs loop |
| 353 | 60 ×1; Brandýs 60 ×2; Mstětice 480 ×1 | 30 ×4 | every afternoon trip to Brandýs, autobusové stanoviště |
| 367 | 30 ×3 | 30 ×2 (loop) | Brandýs loop by the hospital, no more Stará Boleslav |
| 375 | 15 ×7 | 15 ×7 | minutes |
| 379 | 30 ×2 | 30 ×2 | minutes |
| 655 | 60 ×2; Čelákovice 60 ×1 | 60 ×2 | ends in Čelákovice, Toušeňská |
| 666 | 60 ×1 | 60 ×1 | minutes |
| 667 | 60 ×2 | 90 ×1 | new: Brandýs – Mladá Boleslav, trial to 30 Jun 2027 |
| 669, 670 | | same values | 669 gets an articulated bus at peak: which one is not known yet |
| 377 | 120 ×3; Brázdim 120 ×3 | same, new minutes | |

Step 4: every changed leg ok except 346 Brandýs → Černý Most (FEWER: the trips at :46 are 346 Benátky's) and 343 Mstětice back
(its only trip is 7:24). Coverage: Přezletice, Panská pole is left to the school line 671 (exception). 376 is cancelled.
346's outer end is now in okres Mladá Boleslav; the line stays on this sheet with the other Brandýs lines.
Benátky, autobusové stanoviště: 346 gets 667's stands (2 towards Praha, Z the other way), assumed.

**Recheck** when PID's export covers a school weekday from 4 Jan: drop `config.drafts`, run 02_gtfs.py, compare exact hits.

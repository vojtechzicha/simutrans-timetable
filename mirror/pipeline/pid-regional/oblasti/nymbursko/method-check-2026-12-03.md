# Nymbursko: method check for the 13 Dec 2026 timetable (service day Tue 15 Dec 2026)

Designer session, 3 Dec 2026. Brief: `pid-regional/DESIGN_BRIEF_2026-12.md`; line list: `update-2026-12-13.md`.
Read against `data/derived/reading/<L>.txt` (15 Dec) and the 2 Nov copy in the scratchpad. `run_oblast.py nymbursko`
(no `--final`) runs clean: 31 lines designed, Step 4 81 timed legs all ok (was 2 EMPTY), coverage: 0 uncovered of the
okres; the 6 stops of other okresy (Charvatce on 499, Kolín stops on 705) and Jičín, železniční stanice as before.
Plates audit: no CHECK line.

## Why more lines than the list
The update list compares the published design run on both days. Every row here is hand-set, so its typed values cannot
change, and Step 4 tolerates ± 3 min: a line whose real minutes all moved by 1 – 3 min shows as "B" or "C". A sweep of
every leg (exact hits per day, old against new, and the signed deviation of each slot trip) found 11 such lines (463, 674, 705 and the 8 C lines below); each was
then confirmed trip by trip in the 15 Dec reading. Those are moved minute-only (interval, structure, anchor unchanged).

## Works
- Rožďalovice, náměstí (463, 542, 674), 20 Aug – 31 Dec 2026: stand A moved across the square, no diversion and no
  timetable change (pid.cz notice). Ran on both days; the 15 Dec minutes are timetable moves. Said on 542's card.
- Nymburk, Tyršova (433, 497) to 30 Jun 2027 and Milovice, Suchardova (432, 434, 497) to 19 Feb 2027: long, as run.
- Kolín, náměstí Republiky (679), from 16 Nov, long: 679 runs by Kolín, divadlo and poliklinika (not Družstevní dům /
  u Červených). Said on 679's card. Kolín renames checked by coordinates (old and new GTFS): u hřbitova → Centrální
  hřbitov and Družstevní dům → Legerova are renames (same position); 705's u Červených → divadlo is a real change of
  stop (450 m), not named on the card.

## Group A

### 436
Lipník back now alternates :22 / :17 (14:22, 15:17, 16:22, 17:17, 18:22); was :21 hourly. Every 60 at :21 fails
(17:21 against 17:17, 4 min); at :20 it passes within 3 but with no exact hit. Step 4 search: every 120 with :22 at even
and :17 at odd hours, 5 exact over the day. **436** every 120: Nymburk 15:20, 16:20 (hourly :20 as before) / Lipník
16:22, 17:17. Window exact both ways; day exact 6/14 and 5/11. 2 buses (as before; plates of 2 Nov fit: 8566 15:20 →
16:22, 8556 16:20 → 17:17 → 18:20). ONE WAY flag at Čachovice gone. Off the pattern: Nymburk 12:07, 13:07, 14:07;
Lipník 12:04, 14:45 (via Všejany), 13:13.

### 497
Nymburk :38 (was :40; 13:42), Milovice :27 (was :25), now a 2-min turn at Milovice (13:25 in → 13:27 out; was 0 min).
**497** :38 / :27 with `lay` 2 (the real turn; was `lay` 0), anchor 15:00 kept (at 16:00 the 17:27 slot has no trip).
Window exact; day 4/7 and 6/6. **497 Kamenné Zboží** 14:18 (was 14:19) / 14:33, 0-min turn kept. The need that went
2 → 3 and 1 → 2 in the coordinator's run came from the stale minutes (the bus arrived 1 – 2 min after its typed
departure); with the 15 Dec minutes both are back to 2 and 1.

### 542
Poděbrady :15 at even hours (unchanged); back Rožďalovice 12:44, 14:44, then 16:52 (was 16:44). The 10:15, 16:15 and
16:52 skip the Senice loop (Senice, Okřínek, hlavní silnice; 8 min); the 16:52 passes Pátek, Nové Mlýny at 17:32, the
same minute as the :44 trips (15:32, 13:32). Back leg now read at the knot Pátek, Nové Mlýny :32 (`knot_rt` 48, the
full path; `stops_via` Senice on both legs), typed Rožďalovice 16:44. Window exact; day 5/7 both ways. 2 buses. The audit's
own candidate (every 480 at 16:52, one exact) and every 120 at :52 (12:44 / 14:44 8 min off) were weaker. Core point
Pátek, Nové Mlýny added. Out leg also `stops_via` Senice (the 16:15 slot trip skips it; most trips run by Senice, and the
back leg's `knot_rt` is that path's).

### 463, 674, 705 (group B, treated as A: typed values were off)
- **463**: Městec :46 (was :45): 15:45 → 15:46. 89 min each way (was 90). Note minutes updated.
- **674**: Rožďalovice, náměstí :51 (železniční stanice :50; was :49 / :48): 15:49 → 15:51. Out 55 min (was 60), back 59.
- **705**: Poděbrady 15:41 (was 15:42), rt 140 / 142 (hand rt; were 139 / 141, checked against the 15:41 and 16:56).
  705 Kolín unchanged. Passing EACH WAY at Kutná Hora, Karlov as on 3 Nov.

## Group B (card text)
- 463, 674, 705: see above.
- 679: minutes unchanged; note gets one sentence on the Kolín diversion.

## Group C moved minute-only (each confirmed in the 15 Dec reading; need unchanged on every line)
| Line | Entry | Old → new typed real minute | Need |
|---|---|---|---|
| 430 | Lipník | :07 → :06 | 3 |
| 432 | Lysá / Mladá Boleslav | 16:01 / 16:03 → 16:03 / 16:01 | 2 |
| 434 | Nymburk / Benátky | :24 / :34 → :23 / :33 | 3 |
| 498 | Pečky | :15 → :17 | 2 |
| 585 | Poděbrady | 16:24 → 16:23 | 2 |
| 599 | Městec Králové | 16:10 → 16:12 | 1 |
| 678 | Pečky | 17:14 → 17:17 | 1 |
| 897 | Lysá / Kostomlaty | 15:47 / 16:50 → 15:48 / 16:49 | 1 |
Notes and whys of these lines updated to the 15 Dec minutes (430: off-pattern and short-trip lists, the Lipník chain
sentence; 434: the 57-min wait at Nymburk). Left: 540 (Poděbrady 13:08 – 16:08 still :08, later :09), 833 (mixed),
433 (afternoon exact).

## Sheet texts
`notes`: GTFS of 3 Dec, service day Tue 15 Dec; 497 at Milovice is no longer a 0-minute turn; chain minutes and counts
updated (433 → 434 :19 → :23, 497 / 434 at Nymburk :14 → :23 and :26 → :38, 538 → 541 3 of 10, 897 → 442 3 of 7,
497 ↔ 897 2 of 4). `sheet_options`, `sheet_good_to_know`, `owner_checks`, `coverage_exceptions`: still true.

## Table (Simutrans line: every, slots, need)
| Line | Old (2 Nov) | New (15 Dec) |
|---|---|---|
| 436 | 60, :20 / :21, 2 | 120, 15:20 16:20 / 16:22 17:17, 2 |
| 497 | 60, :40 / :25 (lay 0), 2 | 60, :38 / :27 (lay 2), 2 |
| 497 Kamenné Zboží | 480, 14:19 / 14:33, 1 | 480, 14:18 / 14:33, 1 |
| 542 | 120, 16:15 / 16:44, 2 | 120, 16:15 / 16:44 read at Pátek 17:32, 2 |
| 463 | 120, 15:45 / 16:05, 2 | 120, 15:46 / 16:05, 2 |
| 674 | 120, 16:05 / 15:49, 2 | 120, 16:05 / 15:51, 2 |
| 705 | 120, 15:42 / 16:56, 3 | 120, 15:41 / 16:56, 3 |
| C lines above | | minutes only, needs unchanged |

Totals: 37 Simutrans lines, 68 buses → 37 Simutrans lines, 68 buses.

## Open questions
- None for the owner. For the coordinator: the B/C split cannot see moves of ≤ 3 min on hand-set rows; other oblasts
  likely have the same (here 11 lines, in Kladensko 4: 414, 630, 307, 650).

## Review of 3 Dec applied (`review-2026-12-03.md`)
- **585 (FIX):** why gives the 15 Dec running times back (the 13:35 path 62 min, the 16:35 via Vršce 60 min).
- **463 (noted, not a FIX row):** why now "89 – 94 min" back (the row carries 92, the median with the 14:30).
- No row rejected. Rerun: Step 4 81 legs all ok; coverage unchanged; 37 lines, 68 buses.

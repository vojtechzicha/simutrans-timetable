# Berounsko: method check for the 13 Dec 2026 timetable (service day Tue 15 Dec 2026)

Designer session, 3 Dec 2026. Input: `update-2026-12-13.md` (group A 631, 634, 636, 639, 640, 641; B 384, 394, 642, 825;
C 18 lines; D X384). Each changed line was read trip by trip in `data/derived/trips.json` (15 Dec) against the 2 Nov state in
the scratchpad copy (`pidreg-before`), at the same core points. Final run: `run_oblast.py berounsko` clean, Step 4 83 of 83
timed legs ok, no uncovered stop of the okres without a reason, no audit flag the 2 Nov run did not have.

## What 13 Dec changed in this oblast
- **Všeradice:** the stops "Všeradice" and "Všeradice, železniční zastávka" are gone from the feed; 631 and 634 (and Praha-západ
  632) now end at **Všeradice, zámek**. That alone made 631 and 634 DEAD. 631 also changed its road (below).
- **Králův Dvůr / Zdice works ended:** X384 is gone; 384 and 394 run their regular road Počaply, Plzeňská – Levínský vršek –
  Levín – Zdice both ways (2 Nov: back via Zdice, škola – Zdice, Černín – Levín, farma). Those three stops are now served only by 641
  (and Zdice, škola by 640's first stop), so 641 had to take them.
- **641** out trips no longer run via Trubín and Svatá but via Levín, farma – Zdice, Černín – Zdice, škola; Beroun 13:00 → 13:07,
  16:00 → 16:07, 18:00 → 18:07.
- **639 Lštěň:** the Hostomice – Lštěň 13:10 / 13:14 shuttle is gone (only Lštěň 6:52 → Hostomice is left).
- **Renames:** Lochovice, ústav → Lochovice, lázně (642); Mořina, odbočka lom → Mořina, Trněný Újezd, rozcestí Kozolupy (825,
  same place, 1 min later).
- Works on the day: Beroun, Závodí (630/631, to 30 Apr 2027) is long and modelled as run, as on 2 Nov: 631's Beroun stops
  (U černého koně, Plzeňská brána, Plzeňka) are the same on both days. No other notice touches these lines.

## Group A

**631 Nižbor, Šnárová – Beroun – Králův Dvůr – Suchomasty – Všeradice, zámek** (DEAD, redesigned from `_dead_2026_12_13`).
- Old: Šnárová :32 → Beroun :00 → Všeradice :56 via Vinařice, Nesvačily, Liteň, Leč, Skuhrov, Podbrdy, Všeradice, železniční
  zastávka (84 min); back Všeradice :57 via Bykoš, 42 min.
- New (15 Dec): out direct Vinařice → Všeradice, zámek: Šnárová 14:32 / 15:32 / 16:32 → Beroun 15:00 / 16:00 / 17:03 → zámek
  15:42 / 16:35 / 17:45 (14:32 and 16:32 with the Málkov, Jednota spur); Beroun starts 13:00 (→ 13:35), 14:00 (→ 14:42).
  Back from zámek via Podbrdy, Vižina, Lážovice, Nové Dvory, Bykoš: 13:40, 14:45, 15:45 (via Málkov), 16:40, 18:10 → Beroun
  14:25, 15:30, 16:36, 17:25. Beroun → Šnárová 13:02, 15:02, 16:02, 17:03, 18:04 unchanged.
- Structure kept (one through circuit + 631 u lípy). Typed change: the Všeradice leg's minute :57 → :45, terminal name, rt
  84 → 70 and 42 → 45. Live map (2 Nov plates on 15 Dec trips): 9761 14:32 Šnárová → Všeradice → 17:03 Beroun → Šnárová; 9594
  15:32 → … ; 9610 16:32 → … : the three-bus circuit.
- Step 4 (window 14:30–16:30): knot Beroun :00 → 15:00, 16:00, real 15:00, 16:00, exact; zámek :45 → 14:45, 15:45, real
  14:45, 15:45, exact; Beroun :02 → 15:02, 16:02, exact. Whole day: zámek :45 hits 2 exact, 3 within 3 of 11.
- Off the pattern: zámek 13:40, 16:40 (5 min early), 18:10. Path audit: the 15:45 slot runs via Málkov (named in the why).
- 631 u lípy: trips unchanged (Beroun :28, u lípy :09; 13:25 / 14:21 from Králův Dvůr). Unchanged values.
- Need 3 + 2 (unchanged).

**634 Hostomice – Lážovice – Všeradice, zámek** (DEAD, redesigned).
- Same minutes as 2 Nov (Hostomice 13:20, 14:25, 16:25, 17:25; Všeradice 13:41, 14:44, 16:41, 17:41), only the terminal is
  now Všeradice, zámek and the way out runs on via Skuhrov, Drahlovice and Nesvačily (14 min, was 13); back via Podbrdy,
  Vižina, Osov 19 min (was 18). Arrival :39, departure :41: a real 2-minute turn (added to the sheet notes' list).
- Structure kept, every 60 at 16:30 (window 16:00–18:00): :25 → 16:25, 17:25 = real; :41 → 16:41, 17:41 = real; exact.
- 634 now carries Nesvačily and Skuhrov, Drahlovice, which 631 left. Need 1 (unchanged).
- At Všeradice, zámek 3 of 7 634 arrivals are followed by a 631 departure within 5 min; the live map shows 634's bus (9406)
  doing only 634 rounds, so no pairing.

**639 Hořovice – Hostomice (– Dobříš)** (DEAD only through 639 Lštěň).
- 639 Dobříš and 639 Hostomice: every afternoon trip as on 2 Nov (Hořovice :00 13:00–17:00, Dobříš 12:55, 14:35, 16:55 via
  Hostomice :25, Hostomice 14:35, 16:25). Restored unchanged; Step 4 passes (Dobříš window 14:30–16:30: 15:00 / knot 15:25,
  exact; Hostomice window 13:30–15:30: 14:00 / 14:35, exact).
- 639 Lštěň (every 480, 1 bus) removed: no afternoon trip to Hostomice, Lštěň on 15 Dec, so the stop is not in the 13:00–19:00
  coverage. Note says so.
- Added afterwards (coordinating designer's review): Hostomice, Lštěň is a stop only 639 serves, so dropping its line is a
  real choice and is now an **owner check**: not modelled (Hostomice, Lštěň, rozcestí is on 632, Praha-západ, all afternoon),
  or keep 639 Lštěň every 480 on the 6:52 trip with an untimed way out, +1 bus. Diff of the 13:00–19:00 stop sets 2 Nov →
  15 Dec found no other stop that lost its afternoon service (Všeradice, Všeradice, železniční zastávka → Všeradice, zámek;
  Lochovice, ústav → lázně; Mořina, odbočka lom → renamed; Králův Dvůr, škola had only X384).
- 631's note now says the Beroun, Závodí works (to 30 Apr 2027) are modelled as they run.

**641 Beroun – Zdice – Hořovice, nemocnice** (FLAGS: Zdice, škola; Zdice, Černín; Králův Dvůr, Levín, farma uncovered).
- Old: Beroun :09 (knot Zdice :28, direct road by hand-set stops), Hořovice :20.
- 15 Dec: Beroun → Hořovice 13:07, 14:02 (via Levín, farma, Černín, Zdice, škola), 15:07, 17:07 (via Levín); at Zdice 13:30,
  14:25, 15:25, 17:25. Hořovice :20 14:20, 15:20 (via Zdice, škola, Černín, farma), 16:20.
- Change: knot Zdice :28 → :25; the way out takes the farma – Černín – škola road (hand-set stops from the 14:02 trip,
  knot_rt 23, rt 51), so the three stops 384 / 394 left are on a modelled line. Typed Beroun :09 → :02 (real 14:02 exact; 15:07
  and 17:07 leave 5 min later and pass Zdice on :25). Chosen on the way out because 2 of 4 out trips (13:07, 14:02) and all the
  Beroun → Zdice, škola shorts use that road; on the way back only 15:20 (and 12:50) does.
- Step 4 (window 13:50–15:50): knot :25 → 14:25, 15:25, real 14:25, 15:25, exact; :20 → 14:20, 15:20, exact. Whole day out
  5 exact of 11 (was 1).
- Passing audit EACH WAY at Zdice, škola (as on 2 Nov): out 13:07 (5 min late at Zdice), 14:07, 16:07, 18:07 (end at Zdice,
  škola and run on as 640, 3 of 4); back 12:50, 14:32, 15:20, 17:52 pass škola 13:23, 14:33, 15:53, 17:53, no repeating
  minute and no return of the out shorts on that road. Verdict as on 3 Nov: not a branch; 15:20 is the :20 slot on a variant
  road (path audit, named in the why). Need 3 (unchanged).

**636 Loděnice – Železná** (FLAG: Hýskov, Náměstí 5.května uncovered). Caused only by 631 being out of the run; covered again by
631. Trips as on 2 Nov (Loděnice :45, Železná :22; Hýskov round 12:35 / 13:10; Chyňava shorts 14:25, 15:20, u Jonášů 14:45,
15:45). Text still true; values unchanged.

**640 Zdice – Hostomice – Jince** (FLAG: Zdice, škola uncovered). Every trip as on 2 Nov; Zdice, škola is now on 641. Note:
"641 Beroun – Trubín trips" → "641 Beroun – Levín, farma trips". Values unchanged.

## Group B (card text)
- **384:** the 13:00 works road via Zdice, škola is over. Why texts: Zličín :50 → Zdice via Levín 44 min (was 45); Zdice :48
  back the same way 47 min (was 49 via škola); Hořovice line 67 / 73 min (was 68 / 75), back via Levín. Note: Zdice → Hořovice
  shorts 15:55, 18:00 → 15:54, 17:59. Minutes and need unchanged.
- **394:** why: Nové Butovice → Zdice by the motorway and Levín 39 min (was 40), back the same way 45 min (was 47 via škola).
  Note still true (minutes unchanged).
- **642:** note: Lochovice, ústav → Lochovice, lázně (rename). Rest still true.
- **825:** 825 Mořina's hand-set way-back stop list named "Mořina, odbočka lom", which no longer exists; replaced by "Mořina,
  Trněný Újezd, rozcestí Kozolupy" (else that stop was uncovered). This is a value (the stop list), not only text. Note: Mořina
  13:14 (83 min) → 13:18 (79 min), Mořina trips (13:18, 16:28); why: Mořina 18:00, 81 min → 17:56, 77 min.

## Group C / D and sheet text
- **X384** (D): its entry `210384` removed from `lines` (no trips in the feed; the run had printed "210384 has no trips").
- No group C line changed.
- `notes`: X384 sentence removed; 0–2-minute turn list (631 Všeradice, 639 Lštěň, X384 Levín out; 634 Všeradice, zámek in);
  chain counts updated to 15 Dec (526 → 641 7 of 17, 642 → 639 3 of 4, 394 with 142 26 of 37, 384 with 306 20 of 29); 641 → 640
  road; totals 67 → 65 buses. `sheet_intro`: X384 sentence removed. `sheet_options` still true.
- Owner check (545, 825) and the Mezouň, Letník exception: the 8:33 Mořinka trip is now 8:37. "+27 min on each return" did not
  reproduce from either day's trips (by the Letník road Mořina → Loděnice 40 min on 2 Nov, 36 on 15 Dec, against 21 min by the
  direct road): now "+17 min" (Mořina → Popovice 84 min against 67). Still 0 buses (77 + 84 min plus turns stays within 240).

## Table (old → new)
| Line | Simutrans line | Old (every, slots, need) | New (every, slots, need) |
|---|---|---|---|
| 631 | 631 | 60; Beroun knot :00, Všeradice :57, Beroun :02; 3 | 60; Beroun knot :00, Všeradice, zámek :45, Beroun :02; 3 |
| 634 | 634 | 60; Hostomice :25, Všeradice, železniční zastávka :41; 1 | 60; Hostomice :25, Všeradice, zámek :41; 1 |
| 639 | 639 Lštěň | 480; Hostomice 13:10, Lštěň 13:14; 1 | removed |
| 641 | 641 | 60; Beroun :09 (Zdice :28), Hořovice :20; 3 | 60; Beroun :02 via Levín, farma – Zdice, škola (Zdice :25), Hořovice :20; 3 |
| X384 | X384 | 30; škola :00 / :30, Levín :08 / :38; 1 | gone from the feed |
| 825 | 825 Mořina | 120; 16:39 / 16:28; 2 | same minutes; way-back stop list renamed stop |

Unchanged values: 631 u lípy, 639 Dobříš, 639 Hostomice, 636, 640, 384, 384 Hořovice, 394, 642, 825 and all group C.
Totals: 41 → 39 Simutrans lines, 67 → 65 buses.

## Open questions / notes for the coordinator
- OneDrive: `oblasti/berounsko/data/derived/reading/861.txt` was a dataless placeholder whose download timed out, so
  `03_read.py` failed writing it (Errno 60). I deleted that derived file and the run rewrote it. A conflict copy
  `861-Vojtěch’s MacBook Pro.txt` sits in the same folder (not read by the scripts; left alone). Other designers may hit the
  same on their reading files.
- Owner checks: the existing 545 / 825 check and the new 639 Lštěň check (above).

## Review of 3 Dec applied (`review-2026-12-03.md`)
All four FIX rows applied (card text only; no value changed): 384 and 394 whys lose the 2 Nov waits (the Buses line prints
the real ones: 384 14 / 15, 394 24 / 12); 384 Hořovice loses its waits and the method wording ("No other hourly row fits:
…"); 634 note: Všeradice, zámek :41 (16:41, 17:41; 14:44 and 13:41 before). The reviewer's remark that the 639 Lštěň check
could join the near-stop check is left as two checks: Lštěň is the village's own stop, not a roadside stop near a served one.

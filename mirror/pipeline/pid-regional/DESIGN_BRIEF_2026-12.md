# PID regional sheets: bringing an oblast onto the 13 Dec 2026 timetable

Written 3 Dec 2026 by the coordinating session. The owner asked: "Yes, please prepare all regional PID sheets for the new
timetable with all the changes. You know which lines I built to mark changes from the last save game, most lines do not need
changes. The vehicles can remain from 2026 roster where possible, we'll do a sanity check once the buses are on the road."

The owner types every value by hand into their Simutrans fork, so a wrong minute or a missing stop costs them real work. The
script output is a draft; your judgement line by line is the product.

## What has been done for you
- The pipeline (`pid-regional`) now reads the PID GTFS of 3 Dec 2026 (feed 3–16 Dec), **service day Tue 15 Dec 2026**, a school
  weekday on the timetable valid from Sun 13 Dec (Wed 16 Dec has identical regional trips). Every oblast's `trips.json`,
  `line_class.json` and readings (`data/derived/reading/<L>.txt`) are the 15 Dec ones.
- The published design (`lines.json`) was run on both days and compared line by line. The result for your oblast is
  `oblasti/<id>/update-2026-12-13.md`: group **A** (design or review in full), **B** (the builder's values followed the feed by
  themselves: stops changed, minutes and need the same, no new audit flag), **C** (unchanged), **D** (gone).
- Designs whose legs no longer have any trip (DEAD) were moved out of `lines` into `lines.json` → `_dead_2026_12_13` (the old
  design plus the error), so the oblast runs. Start from that design.
- Buses come later from the 2 Nov live map, mapped onto the 15 Dec trips; a published bus stays on its Simutrans line up to its
  need. You do not assign buses. Bus remarks in notes ("on the 2 Nov live map 7925 …") stay true as they are: they describe 2 Nov.
- The old (2 Nov) state of your oblast, for comparison: `/private/tmp/claude-501/s/691185510269/scratchpad/pidreg-before/oblasti/<id>/`
  (`lines.json`, `data/derived/schedule.json`, `data/derived/reading/<L>.txt`). Read only.

## Read first
Repo `~/Developer/github-vojtechzicha/simutrans-timetable` (the knowledge base): `kb/rules/bus-sheets.md` (the PID regional
specifics in full), `kb/rules/in-game.md`, `kb/rules/sheet-wording.md`, `mirror/pipeline/bus-schedule-method.md` (v4, the
method), the last third of `kb/lessons.md` (from "## 2 Nov" on; skim the rest).
Working folder `~/Documents/personal/transport fun/Simutrans-Timetable/pipeline`: `pid-regional/DESIGN_BRIEF.md` (the November
brief: the lines.json format, the method points, "Learned on the pilot" — all of it still applies), `pid-regional/README.md`,
`odis-regional-hko/README.md` section "How a line is set (`config.lines[L]`)".

## Your scope
You edit only `oblasti/<id>/lines.json` and write `oblasti/<id>/method-check-2026-12-03.md`, for the oblast(s) you were given.
Not the scripts, not other oblasts, not the KB, not the repo. If a script is wrong, describe it in your method check and your
final message.

1. **Group A, every line, with the full method** (Step 4 per timed leg, branches read where trips pass, outstation rule, Step 5b,
   coverage). Start from the published design and change only what the 15 Dec trips require. Keep a line's Simutrans-line
   structure (its split into Simutrans lines and their names) when the new trips still fit it; change it when the real
   structure changed (a branch appears or disappears, a line is cut back or extended, a town network is renumbered).
   - DEAD lines: redesign from `_dead_2026_12_13`, then delete the entry from `_dead_2026_12_13` (the key must be empty or gone
     when you finish).
   - NEW lines: design them; a new line that replaces an old one (same places, new number) should say so in its note.
   - A designed line with no trips on 15 Dec (NOSCHED): move it to `unmodelled` with the reason ("no trips on the service day
     Tue 15 Dec 2026"; say if the timetable folded it into another line). An unmodelled line that now runs in the afternoon
     (unmodelled cls day→afternoon) is a line to design or to fold (Step 8) with a reason.
   - FLAGS: a flag the 2 Nov run did not have. Fix it in the design or explain it on the card, as the November brief says.
2. **Group B, every line: the card text only.** The builder's typed values follow the feed. Read the line's `note` and each sim
   line's `why` against the 15 Dec reading: route, real minutes, off-pattern trips, running times. Rewrite what is no longer
   true (a stop renamed, a route extended, a minute moved); leave what is still true. If you find that a B line's values are in
   fact wrong for 15 Dec (a branch now hidden, a slot that stands for a different trip), treat it as group A and say so.
3. **Group C: leave alone**, unless a group A change forces it (Step 5b pairing, a shared terminus, coverage of a stop an A line
   dropped). Then say which C line you touched and why. Notes of C lines may still quote real minutes: spot-check the ones that
   quote minutes against the 15 Dec reading only when you touch them.
4. `unmodelled` reasons, `coverage_exceptions`, `owner_checks`, `terminus_alias` and `sheet_intro` / `sheet_good_to_know` /
   `sheet_options` in lines.json: keep true for 15 Dec (a Step 8 reason naming a line that changed, a pooling option for a line
   that is gone, an intro naming lines that changed).

## Rules that matter here
- **Built lines** (`pnpm built` in the repo): PID Benešovsko 382, 383 and 401 are in the owner's save. They are all group C. Do
  not change their design. Every other PID regional line is "not built": free to redesign, but the owner said most need no change,
  so do not redesign what still fits.
- **Works (výluky):** the notices running on the service day are in `pid-regional/data/raw/notices/2026-12-03/vyluky.json`
  (title, link, dates, lines; read the page at its link if you need the detail). Long works are modelled as they run (they were
  on 2 Nov too: Slapy dam X390 to 31 Dec 2027, Kamenný Přívoz, Beroun Závodí, Kolín náměstí Republiky to Nov 2027, Sukorady
  7 Dec – 30 Jun …). A short diversion (ending within about two weeks of 13 Dec, e.g. Srbeč 588/628 to 18 Dec, Nový Knín 517
  to 20 Dec) gets the regular timetable: keep the 2 Nov design if the 15 Dec trips are the diversion, and say so on the card.
  Works that ended since 2 Nov: the 15 Dec trips are the regular state, follow them.
- **Stop renames** in the feed (Kolín has several: místní dráha → místní nádraží, u Kauflandu → U Kauflandu, Soja → nádraží
  Zálabí? — check in the readings which are renames and which are new stops): the legs use the 15 Dec names exactly as in the readings. Say in the line's note only if a stop really moved, not for a rename.
- **Wording** (`kb/rules/sheet-wording.md`, owner 2 Dec 2026): card text short and plain, no working notes, no abbreviations,
  full stop names. Real minutes in notes are the 15 Dec minutes.
- Run: `python3 -X utf8 pid-regional/scripts/run_oblast.py <id>` from the pipeline folder (no `--final`: other designers run at
  the same time). Never run `02_gtfs.py`, `02b_live_map.py`, `04_vehicles.py`, `06_render.py` or `final_build.py`.
- Every FLAG the run prints (SLOT WITHOUT A REAL TRIP, no slot in the window, Step 4 EMPTY/MORE/FEWER, branch, path, passing
  EACH WAY, plates CHECK, UNCOVERED here) for a group A line is fixed or explained on the card / in the method check.

## The method check (`method-check-2026-12-03.md`)
Per group A line: what changed on 13 Dec (old → new real pattern in minutes), the Simutrans lines chosen and why, the Step 4
result per leg, off-pattern trips, any owner check. Per group B line: one line ("note updated: …" or "text still true").
Then a table: line · old (every, slots, need) → new (every, slots, need), and a list of open questions.

## Done means
- `_dead_2026_12_13` empty or gone; every line of the oblast in `lines` or `unmodelled`; `run_oblast.py <id>` runs clean;
- every group A timed leg passes Step 4, or is an approximation on owner_checks with its slower option;
- no unexplained new audit flag; no uncovered stop of the okres without a reason;
- the method check is written. Final message: the table (old → new per changed line), totals (Simutrans lines, need), owner
  checks, C lines you touched, and anything you could not decide.

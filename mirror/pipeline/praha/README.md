# Praha (DPP trams): pipeline

Output: `Prague Tram Peak Fleet.html` in the project root (an input of the per-kraj page `Praha trams and trolleybuses.html`; the old artifact link is retired).
Maintained by session simutrans-timetable-9e. Shared rules: `../README.md`.

```
python scripts/run.py --state 2026-09-27            # rebuild from stored raw data
python scripts/run.py --state <new> --fetch         # download missing raw data first
```

## Sources

| What | URL | Stored in |
|---|---|---|
| Deployment records (vypravenost) per line and day | `https://seznam-autobusu.cz/vypravenost/pid/vypis?datum=YYYY-MM-DD&linka=N` | `data/raw/vypravenost/<date>/<line>.html` |
| Day overview (all lines) | `https://seznam-autobusu.cz/vypravenost/pid?datum=YYYY-MM-DD` | `data/raw/vypravenost/<date>/overview.html` |
| Coverage history of a line | `…/vypis?linka=N&since=YYYY-MM-DD` | `data/raw/vypravenost/history/<line>.html` |
| Fleet register per depot (type, paint, depot) | `https://seznam-autobusu.cz/seznam?page=N&iddopravce=106&trakce=tramvaj&depotId=<id>&prov=1&vcetneSluzebnich=1&onlyCurrentDepot=1` (100 per page; `page=`, not `strana=`) | `data/raw/register/<date>/l_<depot>_<page>.html` |
| Timetable | `https://data.pid.cz/PID_GTFS.zip` (ROPID; covers only about two weeks from its export date, so keep each export) | `data/raw/gtfs/<export date>/gtfs.zip` |

seznam-autobusu.cz needs no special headers; keep about 1 s between requests. Depot IDs: Hloubětín 904, Kobylisy 1227, Motol 905,
Pankrác 1314, Strašnice 1360, Střešovice 1867 (museum), Vokovice 907, Žižkov 1342. PID GTFS has no block_id or course numbers,
so courses come only from the deployment records.

## Steps (scripts/)

1. `01_fetch.py`: downloads what the state needs (missing files only).
2. `02_parse.py`: records → `data/derived/records_<date>.json`, line history → `history.json`, register → `vehicles_<date>.json` (type, paint, depot, state).
3. `03_timetable.py` (runs before the courses step, because the designed trams and the branch sizes need its counts): GTFS service date → routes (headway, runtime), Simutrans schedule per terminus (shared fit rule via `common.runfit`, loop −1 via `assets/termini.json`), not-modelled depot runs and short workings, and trams needed at 16:00 (`cycle_need` = runtime both ways + median turnaround at both ends, / headway; `chain16` = FIFO chaining, which overcounts where layovers are long) → `data/derived/<state>/timetable.json`.
4. `04_courses.py`: per course, the afternoon vehicle (split / swap / transfer rules in the script docstring), pools, transfers, `added_courses`, designed courses for `fill_to_cycle` lines, and branch labels for `splits` → `data/derived/<state>/courses.json`.
5. `05_render.py`: HTML from `assets/page.html`, `assets/types.json` (names, lengths, classes) and `assets/pak_map.json` (car type + paint → pak object).

## Assets

- `assets/termini.json`: terminus kind for the loop rule, from the Prague Tram Termini sheet with overrides: Hotel Golf and Nad Džbánem are loops; Bílá labuť (street stop after the Těšnov loop), Nádraží Holešovice (line-number change, no loop), Libuš and Pankrác (stubs) and Zvonařka (triangle) keep the timetable minute. Watch the word "no loop" when adding termini (it was once matched as a loop by mistake).
- `assets/pak_map.json`: first matching rule wins; `exact: false` marks a stand-in with its reason. Confirmed with the pak128 session (simutrans-custom-czech-pak128-77), pak128 main 340c936. `livery_words`, `multi_livery_types` and `carunits` drive the core names and the pak table.
- `assets/types.json`: full names, car lengths and the colour/summary classes.

## Manual decisions (state 2026-09-27)

- **Day:** the user chose Fri 25 Sep for vehicles (yesterday, Sun 27 Sep, has no peak and thin records) on the 27 Sep network.
- **Pools and moves:** lines 5 and 6 are one pool, recorded as line 5 (they run through each other at Nádraží Holešovice); 19 of 25 courses say "přejezd na linku 6". Course 22/42 "přejezd na linku 7" is shown on line 7 (the move time isn't recorded).
- **Swaps** (1/8, 3/13, 5/10, 11/13, 17/8, 20/17, 22/1, 22/3): all vehicles shown in order; the last one counts. 9328 ran 20/17 before 1/8. Courses 18/6 and 26/9 are "not counted", because their sets later replaced cars on 11/13 and 22/3.
- **Long line 2** (user: "prepare for the to-be network with long 2 and switched 23"): 25 Sep had courses 1–10 (short route); long-route days 9–11 Sep had 1–12. Added 2/11 = 8779 + 8442 (ran it on 11 Sep, free on 25 Sep); 2/12 = stand-in 9229 (Pankrác 15T3, free on 25 Sep; the cars that usually run 2/12 were busy).
- **Line 23:** already on the switched route on 25 Sep with its usual 4 courses: no change.
- **Designed trams** (user: "if real data do not have enough trams, design the additions yourself"; verified by the Brno session): the need per line is `cycle_need` from pipeline/brno (follow a tram round the line, taking the first departure at least `lay` min after each arrival; worst of both directions). `lay` is 3 by default; `turnaround_min` in the state lowers it where the timetable itself turns trams faster (31: 1 min at Vysočanská). `fill_to_cycle` adds designed courses up to the need, using cars from the line's history that were in service and not used anywhere on the vehicle day: 13/2–4 (8786, 8787, 8765) and 31/4–5 (8276, 8284). Every designed tram is marked "designed, not recorded", with its source dates.
- **Splits** (`splits` in the state; verified by the Brno session): 17 by course range (17/1–17 are bidirectional KT8D5.RN2P for the Libuš stub; 17/21–37 are single-direction sets for Vozovna Kobylisy – Levského), 15 needed on each branch. 22 has no range: both branches need 17, and the 40 courses are split evenly as a stated choice (1–17, 35–37 / 18–34, 41, 43, 44). Chaining shows no tram switching between the 22 branches, so they are two separate Simutrans lines.
- **Shared pool 5 + 6** (user: "shared tram pools are OKAY (and preferred for 5/6), just need to be marked throughout the document and timings must be designed for it"): one Simutrans line over the circulation Slivenec → Nádraží Holešovice → Kubánské náměstí → Nádraží Holešovice → Slivenec (`pools.5/6.simutrans.legs`). Sized by `pool_need` (the same method round the whole circulation): 24 needed, 25 recorded. It is a modelling choice: in reality 19 of 25 courses run through. Nádraží Holešovice keeps the real minute (through stop).
- **Short workings**: a short working is its own Simutrans line only if it has at least 3 trips in 15:00–17:59, no depot at either end, runs in the 16:00 hour, and runs alongside the main pattern rather than replacing it after the peak (shared rule). The user ruled on 28 Sep that 3 from Nádraží Braník (end of its midday branch, last 15:38), 9 from Hotel Golf (last 15:45) and 22 from Nad Džbánem (last 15:47) are not peak trips, so they are listed as not modelled.
- **Pak:** 14T "stříbrno-červená" = the pak's silver-red-black (exact); advert wraps get the nearest standard livery (≈); line-42 pre-war sets use Trabuko + Trabuko_vlek (≈).

## Change state 2026-10-12 (closure Nákladové nádraží Žižkov – Ohrada, 11 Oct – 18 Dec 2026)

User, 13 Oct: "regenerate the file, but be smart with the changes – I'll be redoing it in game, so reduce the workload. Mark which routes changed and how, the new lines in full; if a line only changed, mark which trams must change; the non-changed under the line, not primary visible."

- `python scripts/run.py --state 2026-10-12` (run.py swaps `04_courses.py` for `04b_rebase.py` when the state has a `changes` block). The template is `assets/page_changes.html` (made from `page.html`; keep both in step). `--state 2026-09-27` still rebuilds the old sheet unchanged.
- **Timetable:** GTFS export 2026-10-13, service date 20261020 (inside the long closure, after the short Na Knížecí – Smíchovské nádraží closure of 3–18 Oct, which is short-term and so stays regular).
- **No re-roster.** `04b_rebase.py` takes the 27 Sep courses (the trams already in the game) and applies only `changes.moves` / `changes.withdraw` / `changes.group_map`. Moves were chosen as the minimum (24 moves + 3 to the depot), matched by type and depot to the Mon 12 Oct records (`data/raw/vypravenost/2026-10-12`, lines 7, 9, 11, 26, 30, 37; 9/10 are recorded together as 9).
- **9/10:** GTFS block pairs show every 9 arriving at Nákladové nádraží Žižkov leaving as 10 in the same minute and vice versa, so two circles (`pools` 9/10 and 10/9, 25 trams each, cycle 97–98 min at 4 min). The old Simutrans lines 9 and 10 become the two circles and keep their trams; 8 T3 pairs leave 9 (to 30), 7 Motol 15T from 16 join 10. Nákladové nádraží Žižkov is `through` in `assets/termini.json`. `schedule_overrides` sets 9 from Sídliště Řepy to every 4 (the :09/:29/:49 slots start at Hotel Golf, pull-outs) and drops the Hotel Golf short workings of 9 and 10 as not modelled.
- **26** is listed as changed although not in this closure: the 27 Sep sheet had it on the diversion of the Olšanské náměstí – NNŽ closure (ended 10 Oct); now it is back via Olšanská – NNŽ – Mezi Hřbitovy, need 20 → 19.
- **Small edits:** new stop Hodkovičky on 3, 17, 20; 23 from Královka 1 min earlier. Route-order-only differences (13, 18, 31) count as unchanged.
- **Verification:** not yet sent to the Brno session.
- **NAD (user, 13 Oct: "add the NAD, if any, at the bottom, similar style to buses"):** `03c_nad.py` (state block `nad`) builds bus-sheet-style cards for the daytime tram replacement lines X9 (new, this closure) and X25 (Libeňský most, long-term, already on 29 Sep). It imports `pipeline/praha-bus` (its common.py and 04_courses.py) for the register, liveries, pak objects and the bus need rule (max of round trip and buses on the road, termini −1 min). Vehicles: records of Mon 12 Oct (`data/raw/vypravenost/2026-10-12/X9.html`, `X25.html`; 13 Oct as fill-in), surplus marked “not needed”. Night X lines and the short Smíchov closure's X12 are listed as not modelled.

## Change state 2026-12-22 (closure ended)

The closure Nákladové nádraží Žižkov – Ohrada ended on Fri 18 Dec 2026; trams run the normal routes from Sat 19 Dec. Owner, 18 Dec: "Undo the moves": fewest moves in the game. The sheet is a change sheet against state 2026-10-12, which is what the game runs (every closure card was marked built).

- Rerun: the five steps of `run.py --state 2026-12-22` (`run.py` picks `04b_rebase.py`), each isolated, as they read downloaded data. From `pipeline/praha/scripts`:
  `for s in 02_parse 03_timetable 03c_nad 04b_rebase 05_render; do PYTHONIOENCODING=utf-8 python3 -I -c "import sys, runpy; sys.path.insert(0, '.'); sys.argv = ['$s.py', '--state', '2026-12-22']; runpy.run_path('$s.py', run_name='__main__')" || break; done`
  Then the per-kraj page (`../kraj/README.md`, Praha trams + trolleybuses). Template `assets/page_reopen.html` (made from `page_changes.html`: header, What changed with To check and Not modelled, Line back; no Small edits section).
- **Timetable:** PID export of 18 Dec 2026 (`data/raw/gtfs/2026-12-18`, trips to Tue 29 Dec), service date Tue 22 Dec (Mon 21 Dec has the same tram trips; from Wed 23 Dec the holiday timetable runs). Only 7, 9, 10, 11 and 16 are read from it. Every other line keeps the 2026-10-12 rows word for word (`keep_lines`, new in `03_timetable.py`, with `src` per line = the export and day of the row), and so do the metro and ferry tables (`keep_lines.tables`: the summer ferries P4–P6 do not run in December). Result: the 15 cards that did not change are byte-identical to the 12 Oct sheet (same register hash).
- **No re-roster** (`04b_rebase.py`, base 2026-10-12): `group_map` 9/10 → 9 and 10/9 → 10 (the circles become plain lines; the 9 and 10 circle trams stay); `moves` put every tram that moved on 12 Oct back on its 27 Sep course (30/1–5 → 9, 37/1–2 → 7, 37/3–8, 10/21–27 and 11/14 → 16); `restore` (new) brings 16/8 and 16/16 back from the depot; `cancelled` 30 and 37 (`cancelled_label`: "Deleted"). A base withdrawal that is not restored (26/18) stays in the depot and is off the sheet. `notes_from` gives the moved trams their 27 Sep notes back. `compare_with` 2026-09-27 proves, at every run, that every line holds the same course → tram as on 27 Sep, except 9/19, 9/24, 9/29 and 26/18.
- **Needs on 22 Dec:** 7 = 17, 10 = 18, 11 = 12, 16 = 16: exactly the trams they get back. 9 needs 30, not 33: on 27 Sep it ran the Flora diversion of the Olšanské náměstí closure (ended 10 Oct); now it runs via Olšanská – Nákladové nádraží Žižkov, 56 min instead of 61. The three surplus are three of the eight T3 pairs leaving line 30 (30/6–8 = 9/19, 9/24, 9/29, to the depot), not three 15T off line 9: the spare rule would have dimmed 9/31–33, which costs three more moves.
- **Kept on purpose (To check on the sheet; city-fleet-sheets.md would move a line with a new timetable, but these predate the closure's end, are works, or would add a tram to a built line):** 3, 17 and 20 leave Levského 1 min earlier (already on 15 and 18 Dec, so not the closure's end; 3 would need 16 trams); 31 leaves Spojovací 1 min earlier on Mon 21 and Tue 22 Dec (Fri 18 Dec still :02; from 23 Dec the holiday timetable, every 10) and the timetable then turns its trams in the minute they arrive (5 trams with the card's values, 6 with the new ones); 23 on 21–22 Dec runs every 32 and goes round via Těšnov – Vltavská – Náměstí Republiky from Bílá labuť (4 cars; the round is in the timetable from 19 Dec and on the holiday timetable, after New Year not known); 13 still on the Zvonařka works route; 15 has one Barrandov departure a minute late (16:27), which would flip its fit to every 40. To follow any of these, drop the line from `keep_lines.lines` and rerun.
- **35 was first left out as "Mon 21 and Tue 22 Dec only"; added on 1 Jan 2027** (next section).
- **NAD:** X9 is gone; the `nad` block keeps X25 only (its card is unchanged; In the game column "no change" via `nad.lines[].todo`).
- **Trolleybuses (not this pipeline):** on 22 Dec 51, 52, 58 and 59 run the 15 Dec trips; 53 runs every 10 on Mon 21 and Tue 22 Dec (services valid those two days only, then the holiday timetable, also every 10; bus 143 to Strahov drops too). Fri 18 Dec is the same as 15 Dec. The trolleybus cards stay.
- **Card ids:** 9, 10 and 16 get `l9`, `l10`, `l16` again (as on the 27 Sep sheet); 30 and 37 become `x30`, `x37`. The register marks on `l9-10`, `l10-9`, `x16`, `l30`, `l37` and `nX9` lose their cards. Cards 3, 17, 20, 22, 23 and 26 change text only (their closure note is gone): nothing to type.
- `05_render.py`: the "Schedule before" line of a line that was a circle shows the circle's legs; "back from the depot" rows; `changes.to_check` and `changes.not_modelled` lists; a line label per change (`lines.<n>.label`, "Line back").
- `python scripts/run.py --state 2026-10-12` still writes the 12 Oct sheet byte-identical (checked 18 Dec 2026 after every edit above); rerun 2026-12-22 afterwards, as both write the same file.
- The per-kraj page "Praha: trams, trolleybuses, metro, ferries" draws the tram cards from this sheet and lists the change against the 12 Oct cards (`../kraj/README.md`).

## Line 35 and the Těšnov loop (1 Jan 2027, in state 2026-12-22)

35 Vozovna Žižkov – Bílá labuť runs on school days; the December export held only its last two days before the holidays. From 4 Jan 2027 it has the same 197 trips (export of 1 Jan, `data/raw/gtfs/2027-01-01`). Praha 3 expects it until the Seifertova works start in June 2027; PID gives no end date.

- **State:** `line_order` has 35, `changes.added` its five trams (new in `04b_rebase.py`; it stops if a car already runs elsewhere), `termini` sets Bílá labuť as a loop for this state only (new in `03_timetable.py`, so 2026-10-12 still rebuilds), `turnaround_min` 0 for 35, `schedule_overrides` 35 because one departure (16:21) is a minute off.
- **5 trams:** 5 courses recorded on 21 and 22 Dec; the timetable turns them in 0 min at Vozovna Žižkov and 2 min at Bílá labuť (38 + 2 = 40 min, every 8). The game drives each way about 3 min faster than the timetable (learned run times of 9, 11, 15, 23 and 26), about 37 min with both loops.
- **Trams:** 9535, 9533 (52T, newer than the September register) and 8080 + 8074 as recorded; 8015 + 8088, 9424 and 9450 run on built lines, so 8526 + 8574 and 9434 (not needed on 7 and 9) stand in.
- **The Těšnov loop** in the game (snapshot of 1 Jan): Hold stop at 2504,2048; 22 tiles from Bílá labuť eastbound, 11 tiles back to Bílá labuť westbound; six tiles to queue on, one track, no passing. In reality one track, six T-cars (prazsketramvaje.cz). Entering trams cross the westbound track of 3, 8 and 24.
  35 alone: one tram at a time. With 23 as built (every 30, Offset 21, 7–8 min stand): a simulation holds up a 35 on about 6 of 10 turns of 23, by up to 5 min; at most 3 trams in the loop.
- **23 since 19 Dec 2026** does not turn there: Bílá labuť – Těšnov – Štvanice – Vltavská – Strossmayerovo náměstí – Dlouhá třída – Náměstí Republiky – Masarykovo nádraží, every 32 (Královka real 17, Bílá labuť real 15 of 32), round 96 min = 3 trams when nothing is timed at Bílá labuť. All tracks for it exist in the game. Owner, 1 Jan 2027: yes, change the card (next section).
- **Other lines on 12 Jan 2027:** typed values differ only on 3, 13, 15, 17, 20, 23 and 31, all already so on 21 and 22 Dec and all under To check.
- `kraj/praha_koleje_stops.py` read the tram sheet through the site index and broke when that sheet was retired; it now reads the working folder.

## Line 23 on its real route (1 Jan 2027, in state 2026-12-22)

Owner, 1 Jan 2027, after the Těšnov question: "yes" to moving 23. Out of `keep_lines`, so it runs on the 22 Dec trips (the same on 12 Jan 2027).

- Every 32, timed at Královka only (real 17, typed 20). Bílá labuť is `untimed` in `schedule_overrides` (new: the row shows no values and its stop is not bold): a tram waiting there would stand on the running track of 3, 5, 8, 24 and 35. `turnaround_min` 0, round 96 min, the same 3 trams.
- In the game it drives the round in about 69 min and stands about 27 min at Královka, in a loop no other line uses. The long stand is safe: the engine never gives a used slot out again (`can_take_departure_slot`, read 1 Jan 2027).
- The change list compares with the game of 1 Jan 2027 (`kraj/data/tram-save-2027-01-01-l23.json`), not with the 12 Oct card: the game had Hold at Těšnov 30/21 and Královka 30/12. New stops: those of 12 (Těšnov to Strossmayerovo náměstí) and of 26 (Nábřeží Kapitána Jaroše to Náměstí Republiky).

## Method check 25 Oct 2026 (state 2026-10-12)

Every row was checked against the GTFS trips; the write-up is `method-check-2026-10-25.md` in this folder.

- `schedule_overrides` now also takes `"approx": true` on a terminus entry: every peak departure counts, the largest deviation is worked out and shown in the reason text, and no empty slots or extra departures are listed (`03_timetable.py`). Without it an override must hit real departures exactly, as before.
- **22 from Vypich**: every 8, real :02 (typed 5). The fit had taken the pre-peak pattern (every 40 with three slots, 14:42–16:10) because the every-8 run starts at 16:02 and overlaps runfit's 15:30–16:30 core by 28 min, 2 short of 30. Every 40 also sent 4.5 trams an hour against 7.5 from Nádraží Hostivař. The 15:14, 15:38, 15:54 slots start at Nad Džbánem (pull-outs from Vozovna Vokovice that join at Brusnice).
- **23**: every 30 from both ends (Královka real :12, typed 11; Bílá labuť real :22, typed 22), approximate, up to 4 min off; the timetable runs 2 an hour with 24–32 min gaps. Rejected: every 120 with four slots (exact for 5 departures, under 2 a slot) and every 32 (8 min off).
- 22 and 23 are `kind: minor` in `changes.lines` with the corrected values, so the owner sees them on the change sheet.
- `05_render.py`: a no-loop entry whose typed value differs from the timetable residue (every 8 after the 01:00-origin fix) now shows the real minute under it and the label "no loop · no 1-min shift" (5 and 6 at Nádraží Holešovice, 7 Bílá labuť, 13 Zvonařka, 17 Libuš, 19 Pankrác). Display only.
- Open, for the owner: metro C sends 25 an hour from Letňany (every 12, 5 slots) but 22.5 from Háje (every 8, 3 slots). 16:00–17:59 has 48 departures each way, so every 5 with 2 slots (24 an hour, like B) fits both ends; there is no override hook in the metro block yet.

## Metro summary

The state's `metro` block adds one summary table at the bottom (user, 28 Sep: "Prague needs also a metro mention. I need intervals, lines and number of trains"). It comes from the same GTFS (route_type 1): per line and pattern, the departures in the 16:00 hour (interval and trains per hour), the median runtime, and trains needed per branch by `cycle_need` for a reversing time of 3–5 min (`metro.reverse_min`; all metro termini reverse behind the station and the timetable does not show that time: arrival and next departure there are different trains) (line A = Depo Hostivař branch + Skalka branch). Patterns with under 30 % of the main pattern's trips (e.g. C to and from the Kačerov depot) are not counted. "Recorded" = metro courses entered on seznam-autobusu.cz for the vehicle day (the overview's `vlakden` rows), which are incomplete. Each branch is one row (line A: Depo Hostivař and Skalka separately, each with its own train count; user, 28 Sep). The Simutrans values (Departure every / Offset / Also at) are given for both directions: the shared `runfit` when its exact run covers the 16:00 hour (starting by 16:05 at the latest), otherwise an approximate pattern that keeps the real trains per hour (interval 4, 5, 6, 8, 10, 12, 15, 20, 30 or 60 min, the same set runfit uses; up to 8 slots, the 16:00-hour departures modulo the interval), labelled with its largest deviation. Metro termini reverse on stub tracks, so there is no loop shift. Train types are given in `metro.stock`. Calibration tried on 28 Sep (Brno's suggestion): cs.wikipedia "Metro v Praze" only gives a network total, "V ranní špičce se vypravuje 89 souprav" (morning peak, undated). That is below even the 3-minute total of 93 (24 + 36 + 33), so it looks out of date and gives no per-line figure. The 3–5 min range stays until a per-line peak count is published.


## Ferries summary

Added 29 Sep 2026 by session simutrans-timetable-5a. The user asked: "Keep the separate files bus only, add ferries to the tram/metro one". The state's `ferry` block adds a table after the metro one. It uses the same GTFS and service date, route_type 4, lines P1, P2, P4, P5 and P6.

Each direction gets one row, showing:
- the interval in 16:00–16:59,
- the median crossing time,
- the first and last departure,
- the Simutrans values from the shared `runfit` (core 16:00–17:00).

Piers are stub termini, because the boat reverses, so there is no loop shift.

Boats needed is `cycle_need` with `ferry.turn_min` = 0. The timetable turns the boat round in the minute it lands (P4: Dostihová 16:00 → Belárie 16:02, back 16:02), so every line needs 1 boat. Operators come from `route_sub_agencies.txt`: Pražské Benátky, and Pražská paroplavební společnost on P4.

`ferry.boats` holds the boat and pak object from the VZ pak session (VZ-Praha-water):
- P1 / P5 / P6: Naomi class (Břehule, Břehouš, Ledňáček)
- P2: Kazi class (Baba)
- P4: Holka 2

Each is marked "(requested)" until the object is in the pak build. seznam-autobusu.cz has no ferry records.

## How to update when the timetable changes

1. Download the new GTFS into `data/raw/gtfs/<export date>/gtfs.zip` (or set `gtfs.raw` to the new date and run `01_fetch.py`).
2. Copy `states/2026-09-27.json` to `states/<new date>.json`. Set `network_date`, `gtfs.raw` and `gtfs.service_date` (a normal weekday on the new network). If the vehicles should follow, set `vehicle_date` to the last weekday with good records (check the day overview: about 500 tram courses on a complete weekday) and `register.raw` to today, and run with `--fetch`.
3. Review the manual parts of the state: `pools`, `transfers`, `added_courses` (only for routes the vehicle day did not run), `fill_to_cycle`, `flags` (texts on the line cards), `course_notes`, `stop_aliases` for new loops, and new termini in `assets/termini.json`.
4. `python scripts/run.py --state <new date>`; check the printed counts and the schedule table; republish to the same artifact URL.

## Not needed (29 Sep 2026, session simutrans-timetable-5a)

Under the user's roster rule (`../README.md`, "Roster coverage and spares"), logged units beyond each Simutrans line's need at 16:00 are marked `uncertain = 'spare'`. A Simutrans line here is a line, a branch of `splits`, or a pool. The kept units cover every type on the line first (most frequent first), then recorded before added or designed, then the lowest course numbers. The spares are dimmed, and left out of counts, depots and pak totals. The code is at the end of `scripts/04_courses.py`, with the `'spare'` handling in `05_render.py`. Result on the 27 Sep state: 47 not needed, 380 counted. That includes 2/12, the designed Pankrác 15T: line 2 needs 11.

## Sheet wording

Sheet wording (2 Dec 2026, `kb/rules/sheet-wording.md` in the timetable repo): the page keeps a short intro, how to type the values, legends and facts to act on; how it was built lives here, not on the page. Done in `assets/page_changes.html` (the published 12 Oct change sheet) and the state's `changes.short_closure` / `changes.verification`; "How this was built" was dropped. `assets/page.html` (27 Sep state) still has the old long text.

# Mladá Boleslav (city): DPMB town buses

Per-kraj city sheet (Středočeský kraj), designed 17 Dec 2026. Page: `Mladá Boleslav.html` in the working folder, built by
`kraj/build.py mlada-boleslav` from `kraj/sheets/mlada-boleslav.json` (written by `kraj/mlada-boleslav_spec.py`; cards drawn by
`kraj/adapters/mlada-boleslav.py`; checked by `kraj/check.py mlada-boleslav` and `kraj/mlada-boleslav_check.py`, which checks the adapter cards).

## Data
- Scope: `scope.json` (from `cr-plan/scripts/scope.py mlada-boleslav`): the 23 licences 265101-265180 of Dopravní podnik Mladá Boleslav.
- Timetable: CIS JŘ bus export of 9 Dec 2026 (`cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip`), Tue 15 Dec 2026. The city-transport export has none
  of these licences. Where a licence has two versions on the day the later "valid from" wins (265131, 265141, 265161, 265162: 5 Oct 2026).
- Vehicles: DPMB is not on the PID live map. The buses come from the seznam-autobusu.cz records read in the owner's Chrome on 17 Dec 2026
  (`registers/STC/2026-12-17`): `python3 -I kraj/roster.py mlada-boleslav registers/STC/2026-12-17` → `data/derived/roster.json` (18 Dec 2026:
  25 needed, 25 recorded on their lines, none designed).

## Run
`python3 -X utf8 scripts/run.py --audits` (config, timetable with `-I`, line designs, the shared `odis-regional-hko` steps 03_read and 05_schedule
with `--base mlada-boleslav`, busy table, the four audits and the claims check), then `python3 -X utf8 authoring/write_method_check.py`, then the page.

## Hand-set lines
Every line is set by hand in `authoring/set_lines.py`; the reasoning per line is in `method-check-2026-12-17.md`. In short:
- Regular: A every 30, B every 60 (loop, All off at autobusové stanoviště), C every 60 at :25 (loop, All off at 9. května u parkoviště), RA and RA Albert
  Radouč every 60, RB every 60 with two slots, 34 every 60, 50 every 60, 60 every 45 (model hour 16:00).
- No regular interval, the real afternoon every 480: 61, 62, 42, 33, 30 (one bus each); 71 the same way every 360 (the eight loops 13:36-18:04, 2 buses: more exact over the day than every 480, third review of 18 Dec 2026).
- How a pattern is chosen (second review of 17 Dec 2026, the same for every line): one interval at one minute that passes Step 4 at the rule window with every
  window slot exact, and is an interval the trips keep, is typed (bus-sheets.md: a multi-slot row on a long interval only where no simpler interval passes).
  Where there is none, the bus is typed as it runs, every 480 (or a shorter interval holding the same afternoon slots: 71 every 360): every window departure
  on a slot, no slot 13:00-19:00 without a bus, no more buses than the real line, then the most exact over the day. C and 50 have such an interval, 71 does not (method check, under each line).
- Every line except 60 and the 480 circuits runs at its rule anchor (lib.line_anchor), with no hand window (review of 17 Dec 2026: C and 71 had hand
  windows that the anchor rule does not allow; at the rule window every 30 failed Step 4 on both).
- The second 41 bus (13:53 / 14:20, 15:38 / 16:04, school days) is Simutrans line 41 on the 41 card: the same road as the typed 41 legs, and
  Step 4 failed without it (review of 17 Dec 2026).
- To check (owner choices): C every 120 with three slots (:25 hourly, :55 in even hours); 50 typed as it runs (every 480); 71 every 72 with 1 bus; the second 41 bus left off; B + 34 as one circuit.
- 20, 70 and 72 typed apart, each a plain line (owner, 21 Dec 2026: "simplify that"): 70 every 60, 2 buses; 20 every 120 and 20 Škoda every 480, 1 bus each;
  72 every 480, 1 bus. The real buses change number at Hrdlořezy and Josefův Důl (method check); no longer modelled.
- 40 and 41 typed apart as well (owner, 21 Dec 2026): 40 every 60 at :32, All off at autobusové stanoviště, 1 bus; 41 Škoda every 480, 1 bus. The real
  bus of 40 runs 41 at the shift change (method check); no line on this sheet changes number now.
- Left out: 31 and 73 (shift trips, every stop on other lines), 80 (school trips, mornings), H (ice-hockey match days only).

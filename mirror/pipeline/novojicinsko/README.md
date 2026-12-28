# Novojičínsko (per-kraj page), timetable of Tue 15 Dec 2026

The bus lines of okres Nový Jičín and Bílovecko on the timetable valid on Tue 15 Dec 2026, for the page `Novojičínsko.html`
(`../kraj/sheets/novojicinsko.json`, cards by `../kraj/adapters/novojicinsko.py`). None of them is built in the game: they are designed freely.
The sheet of 20 Oct 2026 (`../odis-regional-novojicinsko`) is left as it is and still rebuilds.

- `authoring/new_state_2026_12_15.py`: config.json: sources, versions (diversion versions win, `jdf.pick` for duplicate exports), lines on other
  pages, left-out lines, stops with a gap.
- `authoring/set_lines.py`: **the lines** (22 Dec 2026): every card, every Simutrans line, its text. The rules are in its docstring.
- `scripts/run.py [--audits]`: config, `02_timetable.py` (shared step + Svitavsko reader fix), `set_lines.py`, shared `03_read`, `05_schedule`,
  `05c_slot_stops.py` (stop lists from the slot trips; rows with a road set by hand are left alone), `05_schedule` again, `06_slots.py`; audits into `audit-*`.
- `scripts/06_slots.py`: real trips against typed departures 12:00-20:00, one to one -> `page/slots.json` (the cards' notes and To check)
  and `audit-slots.txt`. This is the check that counts here: Step 4 and the passing check read an even interval as off the timetable.
- `authoring/vehicles.py`: the buses, from the kraj-wide handout `../registers/MSK/<date>/roster.json` (newest date; page key `novojicinsko`), and their pak objects
  (`../kraj/data/pak_MSK.json`, then `pak.rules` of config.json). A line that is missing there or short of buses stops the build with its name.
- `authoring/full_names.py`: the stop names written out for the page (the data keeps the timetable's own).
- `authoring/page_spec.py`: the spec with its sections. Trains from `../kraj/data/novojicinsko_rail.json`.
- **Page only, after a new handout** (from `..`): `python3 -X utf8 novojicinsko/authoring/page_spec.py && python3 kraj/build.py novojicinsko`.
  **Check:** `python3 -X utf8 novojicinsko/scripts/07_page_check.py && (cd kraj && python3 check.py novojicinsko)`.
- An untimed row carries `note`: `through` (the bus runs straight on as another number, passengers stay on) or `empty`. Minutes of empty runs are estimates.
- Method check: `method-check-2026-12-22.md` (that of 12 Dec is the draft's).

## Version 5, 28 Dec 2026
Only sentences (971, 975 and 929 name their pages) and one stop name (Hranice, Cement závod). To check on the page, not typed: 677 by Klimkovice, Josefovice.

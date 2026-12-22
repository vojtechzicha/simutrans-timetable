# Karvinsko · Orlovsko · Havířovsko: the bus lines of the per-kraj page (redesigned 22 Dec 2026)

The regional lines of Havířovsko (912), Karvinsko (873) and Orlovsko (874), with 365 (912365 + 863365), 555 (904555 + 874555, from Opavsko) and 440, 441, 442, 531,
534, 535 (from the old Ostrava bus sheet), and the town lines of Karviná (877) and Orlová (878). Timetable of Tue 15 Dec 2026. Page:
`Karvinsko - Orlovsko - Havířovsko.html` (`../kraj/karvinsko_spec.py`, `../kraj/adapters/karvinsko.py` + `hko_mhd.py`, checks `../kraj/hko_check.py`).
The Havířov town lines are the same kind of sheet in `../havirov-karvina-orlova/havirov` (page `Havířov.html`). The old regional sheet's folder is not touched.

- `authoring/set_config.py`: every line by hand (row / thru / empty / sim, helpers in `authoring/hko_lines.py`) -> `config.json`, `scope.json`, an empty
  `data/derived/roster.json`. A slot written `f18:40` is the bus coming back, not a real trip.
- Run: `authoring/set_config.py`, `02_timetable.py`, `authoring/set_config.py` again (stop lists taken from real trips need `trips.json`), `05_schedule.py`; the
  two scripts from `../odis-regional-hko/scripts` with `--base karvinsko`. After a change of the lines only: set_config and 05. Then
  `../kraj/karvinsko_spec.py`, `build.py karvinsko`, `hko_check.py`. 03, 04 and 06 are not used.
- Buses of both pages: the kraj-wide handout `../registers/MSK/<date>/roster.json` (newest date), read with the pak objects by `../kraj/hko_buses.py`. After a new handout only the pages are rebuilt (from `pipeline/`): `python3 kraj/havirov_spec.py && python3 kraj/build.py havirov && python3
  kraj/karvinsko_spec.py && python3 kraj/build.py karvinsko`, then `python3 kraj/hko_check.py`. A line without its buses stops the build.
- Reading, joined lines, audit flags: `method-check-2026-12-22.md` (that of 12 Dec is the draft's).
- Coaches: `python3 -I kraj/karvinsko_coaches.py` (cards set by hand in CARDS, the vehicles with their register pages in `../kraj/data/karvinsko_coaches.txt`), then the page as above.

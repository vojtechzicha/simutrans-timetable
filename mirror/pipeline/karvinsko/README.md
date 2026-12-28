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

## Version 5, 28 Dec 2026 (thin places and the fast 531)
- **531 rychlík**, every 60, 2 buses, Hranečník :53 and Karviná :46. The real ones (:40 and :01) take the place of a slow 531; the built 531 keeps :10 / :40 and :01 / :31. Not :55, the free slot of the audit: the built 534 leaves Hranečník at :55, and in the game the fast bus would stay behind it.
- **367** back by Žermanice, Zbytky, and **367 and 465** from Havířov, Město, železniční stanice (knot Podlesí, Těšínská; the bus goes there empty from Podlesí). **368** stays at two rows: with a row from Město it had five, and Město already has seven typed buses against five real ones.
- A row timed at a stop on the way (`knot`) shows its real departures at that stop (`kraj/adapters/hko_mhd.py`), not worked back to the terminal: the real trips do not all start there.
- Bruzovice, Zámostí has no bus here any more; 387 and 383 + 387 (Frýdecko · Těšínsko) stop there. `hko_check.py` reads that page's stop lists for such stops.
- To check on the page, not typed: 538 by Ráj and Mizerov.
- **Coaches:** the rule of 22 Dec (recorded since 1 Dec 2025 = a card, else Left out) is applied: 11 instead of 16. New 009, 046, 074, 211, 305, 424 and 513; out 033, 075, 112, 138, 167, 191, 281, 287, 414, 419, 447 and 510. FlixBus 046 and 316 and RegioJet 249 stay (`KEEP` in `kraj/karvinsko_coaches.py`): the register does not book them by licence.
  A coach recorded on the line whose car page nobody has read stands there with its plate and "type not known", with a stand-in object (`?` in `kraj/data/karvinsko_coaches.txt`). Eight were read on 28 Dec 2026 (`registers/_coordinate/register-pages/READ.md`), the two coaches of 220 on Bruntálsko among them; five are left: 9AH 6934 and 8AY 5563 (074), 9AK 8534, 1AI Z176 and 9AH 6935 (513).

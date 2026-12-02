## JR2027: Trains PID · Trains ODIS · Trains long distance (2 Dec 2026, current)

The owner merged every rail sheet into three sheets on JR2027 (valid from 13 Dec 2026): `python pipeline/local-rail/build_trains.py pid|odis|long|all`
writes `Trains PID.html`, `Trains ODIS.html`, `Trains long distance.html` in the project root. The 2026 sheets below are superseded; their
scripts still rebuild them byte-identical (JR2026 is the default year).

- **Data:** `../md-cr/scripts/01_parse.py --year 2027` → `../md-cr/data/derived/jr2027/trains.json` (JR2027.ZIP of 2 Dec 2026, sha256
  0ccad3d9…). `RAIL_YEAR=2027` switches the shared builder to it and to the week Mon–Fri 11–15 Jan 2027.
- **Parts:** each `jr27_*.py` script is one part (the shared builder, its own `load()` adjustments, its own process). `jr27_parts/*.json` lists
  the parts per sheet, and per new card the 2026 card it continues (`old`), the 2026 cards that disappear (`gone`), the save lines it stands for
  (`save`), owner additions kept (`save_keep`) and save lines to delete (`save_delete`). `build_trains.py all` stops if a 2026 card marked built
  (`built_2026-12-02.json`) is on no new card and not in `gone`. `build_trains.py part <script>` previews one part into `_logs/`.
- **Change list:** each sheet starts with "In the game": per line what to type into the save, from the save export of 2 Dec 2026
  (`data/raw/save/2026-12-02/`, read-only, pak session): stops, timed entries (paired by nearest offset), vehicles. `jr27_changes/<sheet>.json`
  says per card whether something is to be typed; the repo's `tools/carry-rail-marks.mjs` carries the built marks with it.
- **Tools:** `jr_diff.py <2026 script>` (what JR2027 does to each modelled 2026 train), `jr27_list.py --svc N --at Station` (JR2027 trains).
- **Vehicles:** vagonweb in the owner's Chrome (scripts get a JavaScript check since Dec 2026; one tab, slowly); 2027 where listed, else 2026.
- **Works:** ČD works timetables of 2027 in `data/raw/works/2026-12-02/` (S11/S12 buses all year, Ex5 Mondays to Děčín, short ones listed).

Per-part notes follow (from `jr27_notes/`).

# Related projects and sessions

The timetable work is one of three Simutrans projects on this machine. Work was coordinated between parallel Claude Code sessions
with SendMessage; session names change between days, so find the live ones with **ListAgents** before messaging.

## The game
- **Engine fork:** `~/Developer/github-vojtechzicha/simutrans-122.0` (Simutrans 122.0 fork with timetables, coupling, terminal stop type,
  departure boards…). Its `CLAUDE.md` documents the schedule features ("Coupling trains"). **Hands off:** never edit/commit it or run
  `steam-fork.sh`; ask an engine session (`simutrans-122-0-*`). Engine questions go there, not to the pak session.
  Claude memory: `~/.claude/projects/C--Users-vojte-Developer-simutrans-122-0/memory/`.
- **Pak:** `~/Developer/github-vojtechzicha/simutrans-custom-czech-pak128` (VZ vehicle families, signals, stations). Built objects:
  `build/VZ-<City>-<mode>/`. Requests go through the **fleet desk** session (see [rules/pak-objects.md](rules/pak-objects.md)).
  Claude memory: `~/.claude/projects/C--Users-vojte-Developer-simutrans-custom-czech-pak128/memory/`.
- **Save game:** `~/Library/CloudStorage/OneDrive-Personal/Documents/Simutrans/save/` — current save `FORK-CZR-VZ.sve` (~400 MB, migrated from the CZR pak to VZ
  objects by binary name rewrite). Only the engine's save session touches it.

## Services other sessions provide
- **Stop objects in the saves** (22 Dec 2026, owner's request, told by the session "Save"): that session alone places new station, bus stop and tram stop objects in the owner's two saves (`autosave-pak128.cs.sve` and
  `save/FORK-CZR-VZ.sve`), each one checked; no new tracks or towns. A region session sends it the name of a finished, installed set and `registers/<KRAJ>/stop_objects.tsv`: one row per stop
  (name in the save, waytype, object there now, tiles, new object, part, basis seen / rule / ask, note). Script to copy: `registers/PAK/stop_map.py` (Pardubický and Jihomoravský, 23 Dec 2026), with the kraj's own mapping rules. `stations.md` says what to draw and is not that list. Handling stops stay: objects named `Zast._MANB_…` / `Zast._MANT_…` and any other with capacity 0 get "keep", because a normal sign there would let passengers board. Both saves changed on 22 Dec at 23:38 (6,406 platform tiles at 677 stops; names, lines, timetables and platform numbers unchanged): exports from before that are out of date for platforms and stop objects only.
- **Save-game rename service** (engine session, announced 29 Sep as `simutrans-122-0-58`): send the path of a UTF-8 TSV
  `KIND<TAB>ID<TAB>OLD NAME<TAB>NEW NAME` (KIND = halt, line, convoy, player, city (X,Y), factory/marker (X,Y,Z); OLD `*` skips the
  check; `#` comments). It backs up and writes `NAME-renamed-<date>.sve`. Two stops can't share a name (swaps need a temp name).
  **Never run the rename tool yourself**, and never send a list the owner hasn't approved (Prague `07_halt_renames.py` TSV is
  prepared, not sent).
- **Save export / line inventory:** the fleet desk or an engine session can export the save headless when the game is closed
  (`rail_lines.md` with 161 rail lines on 14 Oct; 577 ODIS 800xxx lines on 22 Oct).
- **Coupling / engine behaviour tests:** engine sessions (the S4 Kralupy coupling was tested by `simutrans-122-0-36`).

## Former timetable sessions (for reading old transcripts)
Sheets were built by parallel sessions named `simutrans-timetable-<xx>` in the OneDrive project folder. Their transcripts live in
`~/.claude/projects/D--OneDrive-Documents-Personal-Transport-Fun-Simutrans-Timetable/` (one JSONL per session; the session id of
each publish is in `data/provenance.json`). Owners at the time: c6 Brno/Plzeň trams (Brno = the method reference), 9e Prague/Olomouc
trams, 10 Ostrava/Most trams, 3a Brno bus/trolleybus, 5a Prague trolleybus/bus, a2 smaller cities, f5/b5/0b Ostrava
trolleybus/bus, a4 Havířov/Karviná/Orlová, 6b ODIS regional, b2 MD-CR. All of that now lives in this repo's KB.

## Files outside the repo that matter
- `~/Documents/personal/transport fun/Simutrans-Timetable/` — the **working folder** (OneDrive): sheets + `pipeline/` with raw data.

## Only the Mac (since 2 Dec 2026)
The Windows PC is gone for good (owner, 2 Dec 2026). Paths written on it (`C:/Users/vojte/…`, `D:/OneDrive/…`) still sit in
pipeline configs and old notes. The pak repo path matters where a step reads the pak checkout (`00_pak_objects.py`, `04b_pak.py`,
`06_render.py`, `config.pak.repo`); point it at `~/Developer/github-vojtechzicha/simutrans-custom-czech-pak128` with
`os.path.expanduser` when you next run that pipeline (done: havirov-karvina-orlova). Still on `C:/` on 2 Dec: the five
odis-regional configs (and their `authoring/*_config.py`), pelhrimov, pid-regional, plzen-bus, plzen-trolleybus, brno-bus,
brno-trolleybus, olomouc-bus, most-litvinov-bus, pardubice and praha-bus. Sheets render unchanged from their stored
`pak_objects` files; only a pak refresh needs the path. Files written on Windows are CRLF; the same render on the Mac is LF.
- `~/Documents/personal/transport fun/Trains.md`, `Train Durations.md` — older personal notes on trains (not used by pipelines).

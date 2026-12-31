# PID regional buses: one sheet per oblast (okres) + "PID: all lines"

Owner, 1 Nov 2026: "Do the full PID. Divide it per "oblast" (like Mladoboleslavsko), all PID lines should be in. Then use Fable
and/or subagents to comb line by line, look at my usual notes (there seems to be lot of them usually) and make sure it is
polished." Built by session simutrans-timetable-4d (1–3 Nov 2026) with one designer subagent per oblast and an independent
line-by-line reviewer (Fable) per oblast.

Outputs (working folder root): `PID <Oblast>.html` × 12 (Benešovsko, Berounsko, Kladensko, Kolínsko, Kutnohorsko, Mělnicko,
Mladoboleslavsko, Nymbursko, Praha-východ, Praha-západ, Příbramsko, Rakovnicko) and `PID All Lines.html`. Artifact URLs are in
each `oblasti/<id>/lines.json` → `artifact_url` and in the repo's `data/catalog.json`.

## Scope and the division into oblasti
- **Every bus route of the PID GTFS** (`data/derived/lines.json`) is placed: a regional line on exactly one oblast sheet; the
  Prague city lines 100–299 are the Prague bus sheet's, and so are DPP's X lines, IKEA, AE, BB1 and BB2 (the index reads
  them from that sheet's derived data, config `index.prague_bus_lines`; owner, 5 and 18 Nov 2026); night lines, other
  replacement buses and PID Haló on-demand lines are listed with the reason on the index. Trams, metro, ferries, trolleybuses and
  trains are listed on the index with the sheet they are on (or "no sheet yet").
- **Oblast = okres.** The Středočeský kraj licenses each district's lines with its own prefix (first two digits of the
  six-digit licence): 20 Benešov, 21 Beroun, 22 Kladno, 23 Kolín, 24 Kutná Hora, 25 Mělník, 26 Mladá Boleslav, 27 Nymburk,
  28 Praha-východ, 29 Praha-západ, 30 Příbram, 31 Rakovník (third digits are sub-areas and town networks: 205 MHD Benešov,
  235 MHD Kolín, 289 MHD Říčany, 305 MHD Příbram, 287/297 …).
- **Lines licensed by Prague (100xxx–104xxx)** go to the okres of their **outer end**: from the end farthest from the centre
  of Prague (over the trips that reach Prague), the first stop in a Středočeský municipality. **Lines licensed by another
  kraj** (Tábor, Pelhřimov, Liberec, Jičín …) and lines with no Prague end go to the okres most of their Středočeský stops lie
  in. Each card says why its line is on that sheet.
- **A stop's okres** (`02_gtfs.py`): the municipality lists of cs.wikipedia ("Kategorie:Obce v okrese X", 12 lists in
  `data/raw/obce/<date>/`), matched on the GTFS town (abbreviations as word prefixes: "Brandýs n.L.-St.Bol."); only stops with
  GTFS `zone_region_type` 2 (Středočeský kraj) — Doksy, Slatina, Vrbice, Lety of other kraje share names with Středočeský
  municipalities; a name several okresy have (Lhota, Roztoky) goes by the district lines serving the place, else the okres
  whose uniquely named places are nearest. Places of one name more than 4 km apart are different places and get the save's
  style of tag ("Chrášťany [RA]", "Dalovice [MB]"). OSM boundaries were tried first; Overpass timed out.
- **The 13 regional companions on the Prague bus sheet** (301, 352, 396, 329, 312, 364, 366, 333, 318, 363, 325, 376, 378;
  read from `praha-bus/states/2026-09-29.json` → `regional`) are listed on their oblast's sheet with a link, not repeated.

## Sources
| What | Where | Stored in |
|---|---|---|
| Timetable | PID GTFS `https://data.pid.cz/PID_GTFS.zip`, downloaded Sun 1 Nov 2026 (feed 1–14 Nov); service day **Mon 2 Nov 2026** (a school weekday: 28 Oct was a holiday and 29–30 Oct autumn school holidays) | `data/raw/gtfs/2026-11-01/gtfs.zip` |
| Vehicles | PID live map `mapa.pid.cz` (getData.php every minute 12:00–20:00, every 3 min 5:00–12:00 and 20:00–23:00; getVehicleWindow.php once per bus and line: operator, type, course "#9513 na 737/64", seznam-autobusu car id), **Mon 2 and Tue 3 Nov 2026** | `data/raw/live/<date>/polls.jsonl`, `vehicles.jsonl` |
| Paint of a bus | praha-bus register pages of 29 Sep (ARRIVA City/Střední Čechy, ČSAD Střední Čechy/Benešov/Polkost, Martin Uher, Umbrella, …), joined by the car id | `../praha-bus/data/derived/vehicles_2026-09-29.json` |
| Save game | export of FORK-CZR-VZ.sve of 30 Oct 2026 (engine session), lines 100300–100960 | `../praha-bus/data/raw/game/2026-10-30-regional/lines.json` |
| Okres of a municipality | cs.wikipedia category lists | `data/raw/obce/2026-11-01/` |
| Pak objects | `simutrans-custom-czech-pak128/build/`: `VZ-Praha-bus` and `VZ-DPPraha-bus` (regional PID buses use these objects as they are), `VZ-PID-bus` (combinations those lack), the town packs `VZ-MHDBenesov-bus`, `VZ-MHDKolin-bus`, `VZ-MHDPribram-bus`, `VZ-MHDRicany-bus` (only the town's own paint) and the neighbouring regions' `VZ-DUK-bus`, `VZ-IDOL-bus`, `VZ-JIKORD-bus`, `VZ-IREDO-bus`; the exact basenames the fleet desk named are in `config.pak.objects` / `by_vehicle` | read on each run |

The owner first asked to pool the seznam-autobusu.cz records of every working day of Sep–Oct ("Use more than a sample day -
working day assumption holds from September to November"). Since 1 Nov 2026 that site answers every scripted request with a
JavaScript browser check (Websupport) that also fails in an automated Chrome tab; the pipeline does not try to get round it.
The PID live map observes every bus on every line instead, on two working days.

## Steps (`scripts/`, stdlib Python, run with `-X utf8` from the pipeline folder or here)
| Script | Does |
|---|---|
| `01_live_poll.py [--city] [--out DIR] <until>` | The live-map poller (start detached; asks Windows not to sleep, on the Mac runs `caffeinate -i -s`). `--city` (2 Dec 2026) also reads the vehicle window of buses on the Prague city lines 100–299 (type, operator, course) for the Prague bus sheet, and writes the few trams the map numbers to `trams.jsonl`. `keep_awake.py <until>` is a second guard on Windows that also keeps the display on (Modern Standby). Mac job: launchd agent `cz.vz.pid-live-poll` runs `~/Library/Application Support/pid-live-poll/run.sh` (copy: `scripts/run_live_poll_mac.sh`; launchd may not read OneDrive, so the poller runs from a copy there and copies each day to `data/raw/live/<day>/` at 23:05). Set up for Mon 14 – Thu 17 Dec 2026, the 13 Dec timetable. |
| `02_gtfs.py` | GTFS → `data/derived/lines.json` (every route, oblast and why), `ends.json`, `city_stops.json`, `stop_okres.json`, `stop_lines.json`; per oblast `oblasti/<id>/data/derived/trips.json`, `line_class.json`, `versions.json` in the ODIS regional schema. **Do not run while designers work** (it rewrites every trips.json). |
| `00_config.py <id> [--final]` | `oblasti/<id>/lines.json` (the hand design) + shared settings → `oblasti/<id>/config.json` for the ODIS scripts. `--final` adds every sibling sheet's coverage (only when no designer is running). |
| `03_read.py <id>` | The whole-day reading per line (`reading/<L>.txt`): core points, paths in full names, every trip at the core points, the stops only this line serves, the 0–5 min chain test at the ends, and (after the poll) each bus seen and the afternoon bus chains. |
| `run_oblast.py <id> [--draft] [--final]` | 00 → 03 → (`odis-regional-hko/scripts/03b_draft.py`) → `odis-regional-hko/scripts/05_schedule.py --base pid-regional/oblasti/<id>` → audits (`../audit/step4_regional.py`, `branch_check.py`, `path_check.py`, `passing_check.py` with `AUDIT_SHEETS`), `plates_check.py` (the live-map buses of the off-pattern trips: a "going home" card needs buses that end their day or run on; CHECK lines get a verdict, `plates-check-2026-11-03.md`), coverage split by okres, slots with no real trip. |
| `04_vehicles.py` | All oblasts at once: the buses of every Simutrans line from the live map by augmenting-path matching (one bus, one line, one sheet), starting from the published roster (`roster_published.json`, keep_roster), designed buses with reasons, pak objects (`config.pak.rules`, `by_vehicle`, `paint_by_vehicle`; a known non-PID paint is requested, never grey-red). |
| `05b_game.py <id>` | The save's lines against the sheet (missing / extra stops, buses, name fixes; "a line to build"). |
| `06_render.py <id>` | The sheet. `07_index.py`: "PID All Lines". `observed.py <line> <date>`: one line's trips with the buses seen (for the Prague session's 317/318). |

The schedule method is `../bus-schedule-method.md` (v4) in full: every PID regional line is a regional line, and the town
networks (MHD Benešov, Kolín, Příbram, Říčany, Vlašim, Beroun) are small towns. Designers work from `DESIGN_BRIEF.md`,
reviewers from `REVIEW_BRIEF.md`; each oblast keeps `method-check-2026-11-01.md` and `review-2026-11-01.md`. The 3 Nov
branch re-check (`BRANCH_BRIEF.md`) added `branch-check-2026-11-03.md` (designer) and `branch-review-2026-11-03.md` (reviewer)
per oblast, and `audit-passing-2026-11-03-before.txt` / `-after.txt` for the whole sheet set.

## Decisions
- **Owner, 2 Nov 2026 — "Yes, serve every place":** a stop no other modelled line serves gets a Simutrans line (at most
  every 480), also outside the Středočeský kraj (asked on 571 Rakovník – Slatina – Chříč, Plzeňský kraj).
- **Owner, 1 Nov 2026 — "I will swap them all, no issue":** the save's 500 regional lines carry 795 buses; the sheets assign
  buses from the live map and show the save's line only as a check (stops, buses, timetable), not rebased on it.
- **Owner, 2 Nov 2026 — PID Haló: "Yes, model a line":** villages whose only afternoon service is the on-demand PID Haló get
  a Simutrans line from their fixed trips (Benešovsko: folded into 848 Zdiměřice's round; Kolínsko: 889 Chotutice).
- **Bus replacement lines are modelled as they run** (X384, X390, X391): they run for months (X390, the Slapy dam closure,
  2 Mar 2026 – 31 Dec 2027; all were in the 29 Sep and the 1 Nov feeds); long works are modelled as run (shared rule). Rail
  replacement buses (XS…/XR…) stay listed: the rail sheets model the trains.
- **0-minute real turns** keep their real slots, with `lay: 0` on the departing leg (tested: 573 needs 1 bus, not 2). This
  assumes the fork's automatic "Leave up to" (half the gap) lets a bus arriving on the real minute leave although the loop
  rule typed the departure 1 min early; to confirm with an engine session.
- **owner_checks only for real choices** (the pilot's 13 were cut to 1 by the review: outstation rate, no empty returns,
  exact beats approximate, only-service lines, Step 5b and pooling are decided by the rules).
- **Owner, 3 Nov 2026 — "381 you haven't done the Zásmuky branch":** branches are read where the trips pass, never by trip
  ends; ≥ 3 each way 13:00–19:00 at a repeating minute is a line of its own; the outstation rule applies only to what is
  left. Re-check of all twelve sheets: 14 new Simutrans lines (381 Zásmuky, 865 Pacov, 631 u lípy, 342 Knovíz, 365 Unhošť,
  389 Chomutov, 306 Jeneč, 857 Minice, 466 Nelahozeves, 767 Krpy, 716 Sychrov, 390 Štěchovice, 340 Masarykova, 415 Žatec),
  6 changed (382 :50 → :20, 361 every 120 → 60, 369 second slot, 466 town end, 340 split, 659 path), 1155 → 1184 buses.
- **Republish keeps the published buses** (keep_roster; owner on the Prague sheet, 2 Nov: "do not move vehicles in lines not
  affected if possible"): copy `roster.json` → `roster_published.json` after each publish.
- **Pooling options go on the cards, never on owner_checks** (307, 631 + 649, 365, 389, 865 are named there
  with the buses seen doing it).
- Pilot lessons (Rakovnicko, 1–2 Nov) are in `DESIGN_BRIEF.md` → "Learned on the pilot".

## How to update
1. New timetable: download the GTFS into `data/raw/gtfs/<date>/`, set `config.gtfs` (a school weekday), run `02_gtfs.py`, then
   per oblast `run_oblast.py <id>` and read the changed lines' readings; adjust `oblasti/<id>/lines.json`.
2. New vehicles: run `01_live_poll.py` detached over a weekday (with `keep_awake.py` on Windows; on the Mac the poller holds
   `caffeinate` itself and `scripts/run_live_poll_mac.sh` + `cz.vz.pid-live-poll.plist` are the launchd job), set `config.live.days`, run
   `03_read.py` per oblast and `04_vehicles.py`.
3. `run_oblast.py <id> --final` for every oblast (cross-sheet coverage), `05b_game.py`, `06_render.py`, `07_index.py`.
4. Republish each sheet to its artifact URL; copy each `roster.json` to `roster_published.json`; `pnpm sync` in the repo; give the
   owner the in-game change list (old → new: typed values, buses in / out).

## The 13 Dec 2026 timetable (3 Dec 2026)
Owner, 3 Dec 2026: "prepare all regional PID sheets for the new timetable with all the changes … most lines do not need changes.
The vehicles can remain from 2026 roster where possible, we'll do a sanity check once the buses are on the road."
- **Feed and day:** PID GTFS of Thu 3 Dec 2026 (`data/raw/gtfs/2026-12-03/`, feed 3–16 Dec), service day **Tue 15 Dec 2026**
  (`config.gtfs`; the old one is `config.gtfs_previous`). Wed 16 Dec has identical regional trips; the Prague bus sheet uses the
  same day. Works notices of that day: `data/raw/notices/2026-12-03/` (pid.cz RSS `feed/rss-vyluky`, with line lists and dates).
- **Save check:** the export of 2 Dec 2026 (`config.game_regional`, the file the Prague bus sheet reads; `game_regional_label`
  names it on the page). It holds the owner's rebuilt 382, 383 and 401, which match the new cards: nothing to type for them.
- **How the lines were sorted:** the published design was run on both days and every line compared (typed values, need, stops,
  audit flags; `oblasti/<id>/update-2026-12-13.md`). Designs whose legs had no trip on 15 Dec were parked in `_dead_2026_12_13`
  and redesigned. Six designers (two oblasts each, `DESIGN_BRIEF_2026-12.md`) worked the lists; each oblast has
  `method-check-2026-12-03.md`. **The comparison missed 1–3 min shifts:** hand-set rows keep their typed values when the real
  minutes move, and Step 4 passes within 3 min. A second pass compared exact hits per leg with the 2 Nov run and moved every
  afternoon slot that was no longer on its real minute (about 40 lines across the oblasts). Compare exact hits, not only
  typed values, after a feed change.
- **Buses:** no new poll until 14–17 Dec. The polls of 2 and 3 Nov name trips of the 1 Nov feed: `scripts/02b_live_map.py`
  maps each to the 15 Dec trip of the same line with the same ends and the nearest departure (≤ 10 min; 94 % mapped), and
  03_read / 04_vehicles / plates_check read the polls through it (`config.live.trips_frozen`, frozen trips in
  `data/derived/trips_2026-11-02/`). `config.live.keep_published: "always"` keeps a published bus on its Simutrans line up to its
  need even where the new trips no longer carry its evidence. **After the 14–17 Dec poll:** set `live.days` to the new days,
  drop `live.trips_frozen`, set `keep_published` back to evidence (remove the key), rerun 03_read, 04_vehicles and render.
- **Feed gap, Votice:** the 3 Dec export has only ~2 weekday trips a day from 14 Dec on 532, 550, 553, 554, 564, 566 and 569,
  while pid.cz publishes their full timetables valid from 13 Dec. 532, 553 and 564 run as on 2 Nov: `config.gtfs.trips_from_frozen`
  takes their 2 Nov trips. 550, 554, 566 and 569 changed and were set by hand from the pid.cz timetables (their Step 4 rows show
  EMPTY; their cards name the source). Drop `trips_from_frozen` and recheck these four when an export holds their trips.
- **X399** (Kladno – Nádraží Veleslavín express, licence 103399, new on 13 Dec) is not flagged regional in the feed; 02_gtfs now
  places X lines with a regional number (X300–X999) by their outer end, so it is on the Kladensko sheet.
- **Sheet texts** (`sheet_intro`, `sheet_good_to_know`, `sheet_options`) live in `lines.json`; 00_config copies them (they were
  in the generated config.json, which a rebuild overwrote).
- The pak path is the Mac checkout (`~/Developer/github-vojtechzicha/simutrans-custom-czech-pak128`); the rebuild on 2 Nov
  data matched the published sheets except for pak objects the fleet desk added since (requested → exact, IDOL / DÚK / Příbram
  red-black paints).
- **Timing points on the way** (owner, 3 Dec 2026, Ostředek): `lines.json` `timed_stops` on a line (the stop must be in its
  `core`) gives each leg passing it a row at the real minute (slot + running time to the knot; 06_render `leg_rows`).
  406, 770 and 798 at Ostředek; the stand layout is asked of the village session.
- **Transfer stops** (`lines.json` `stations`, rendered as "Transfer stops"): stands per driving direction and the buses on them
  at the same time. Ostředek (7 stands) and Divišov, náměstí (5 stands + 2 waiting bays), counts from the village session
  (engine session simutrans-122-0-49, 3 Dec 2026); its Ostředek area export is in `data/raw/game/ostredek-2026-12-03/`.
  Owner, 3 Dec: one stop at a time, 406 first; no other PID transfer stop until the owner says go.
- Stand assignments at the transfer stops: per direction a row, 1 the stand reached last, the highest number the first (the
  owner's naming, relayed by the village session on 3 Dec 2026, which also gave the line for each stand). The labelled previews were taken off (owner, 3 Dec 2026);
  `stations` still supports `image` / `stand_list` and lines `stands` for when the marks come.
- **Only where a bus waits** (owner, 3 Dec 2026: "The waiting one should only count. Aka at least one line is waiting
  (different arrival / departure)"): `scripts/08a_waiting_timed.py` keeps a timed row only for a line that waits at a
  guaranteed-connection stop (arrival before departure on at least half its trips 13:00-19:00; `waiting_stops.json`): 44 stops,
  61 line-stop timing points (5 more are the line's terminal anyway). Held for the owner: 401 at Loket, u dálnice and Křelovice
  (built), 333 at Dolní Břežany, náměstí (Prague bus sheet). The stand layouts follow for these stops only.
- **Stands** (owner, 3 Dec 2026: "only waiting lines need custom stand, all others can share"): `scripts/08_stands.py` reads the
  village session's `stands_answer_waiting.json` (42 stops, its direction rows) and writes per direction one stand per waiting line
  and one shared stand, into each sheet's `stations` and every line's `stands` (Stand column). 401 (built) at Loket and Křelovice
  and 333 (Prague bus sheet, state 2026-12-13 `ingame`) are on the change lists.
- **Hubs** (owner, 4 Dec 2026, supersedes the two items above): `hubs.json` (35 stops: a bus waits on the timetable and another
  guaranteed line meets it in 3+ afternoon hours), `08b_hub_timed.py` (every bus line of a hub's guaranteed connections timed at
  its real minute; lines that end or start there are timed by their terminal row), `08c_real_stands.py` (PID's own stands:
  lines, buses at once, position; the Stand column). Run order after a design change: run_oblast (all, --final), 08b, run_oblast
  again, prune rows the cards do not show, 08c, 00_config, 06_render. 333 is timed on the Prague bus sheet (state `ingame`).
- **Bays** (owner, 4 Dec 2026): a stand bay holds one bus, so `08c_real_stands.py` splits a PID stand with buses at once into
  bays (interval colouring of its lines' calls; lines that never meet share a bay; 1 = the bay reached last). A stop with one PID
  stand (a turning point: Loket, Kněžmost, Žižice, Žehušice) is one row of bays. Ostředek and Divišov are hand-set (`hand: true`
  in benesovsko / kutnohorsko `stations`): the owner's tested marks, left alone by the script.

## The Brandýs changes of 4 January 2027 (10 Dec 2026)
Owner, 10 Dec 2026, on PID's post: "can you make sure this is included in our sheets?" PID's export reaches two weeks, so the lines
302, 321, 343, 346, 353, 367, 375, 377, 378, 379, 655, 666, 667, 669 and 670 run on PID's draft timetables (PDF):
- `config.drafts`: date, folder, lines per oblast, names, cancelled lines (376), hub stands. `scripts/02c_drafts.py` reads the PDFs
  by word position and replaces those lines' trips in trips.json. **Run it after every 02_gtfs.py** while the block is there, then
  `02b_live_map.py` (so the polled buses find the new trips). `08c_real_stands.py` leaves the old trips out.
- The design, old → new: `oblasti/praha-vychod/method-check-2027-01-04.md`.
- 376 (cancelled) and 378 are on the Prague bus sheet (`../praha-bus` state 2026-12-13, `01d_draft_feed.py`).
- **Recheck** when the export covers a school weekday from 4 Jan (about 21–23 Dec): remove `config.drafts`, run 02_gtfs.py, compare
  exact hits, and remove the Prague bus state's `2027-01-04-drafts` entry in favour of the export.

## Through pairs as joint lines (18 Dec 2026)
Owner, 17 Dec 2026: "All pairs before publishing" (rule bus-sheets.md "Through vehicles are modelled, always"). Every oblast's lines.json has
the joint lines its card notes describe; the pairs left apart are named on the cards and the kraj pages ("not one Simutrans line yet").
- 391 + 211: one line on the Prague bus sheet's card 211 (praha-bus state `regional.pooled`); 391's card here has `sim: []` and says so.
- A card whose trips are all on another card's line keeps its card with `sim: []` (344, 379, 391, 440, 866, 480, 692, 493, 538); 06_render says
  "0 Simutrans lines: its trips are typed on another card's Simutrans line". 586 and 591 are pointer cards too since the west review (18 Dec 2026), so their save lines get a row in "In the game"; 589 and 649 stay in Not modelled (no kraje.json entry).
- `lines[L].game_extra` {game line name: text} (06_render, 18 Dec 2026): a save line with buses whose PID line has no card gets its row in "In the game" under card L (100649 under 631, 100570 under 404).
- `lines[L].game_todo` {game line name: text}: what the In the game table says for a game line whose round is typed on another card
  (100662K → 354, 100772H → 821 Vavřinec).
- 335 + the 444 Těptín trips (east review, 18 Dec 2026): the Budějovická :05 buses go on at Kamenice as 444 at :59 (15:59–17:59 to Těptín); 335's line
  carries them as a through leg (`lines: ["444"]`, `fit`: 444's trips are Praha-západ data) and an `empty` run back to Kamenice. 303 Nehvizdy: the
  0-min changes at Horoušany, u rybníka are `through` (no time); its Křenice leg has hand-set `stops` (the 3–3 tie of the two Sibřina paths).
- `config.praha_bus.live_buses` + 4534 (on Praha buses' 312 all afternoon of 15 Dec): 04 never keeps it on 355.
- **Hand edits that 08c undoes** (`python3 -I scripts/08e_hand_rows.py .` after every `08c --merge` that regenerates these
  hubs and after `hub_refresh`, then run_oblast --final, 06, 07): Mochov (08c types 354 → Praha at the Kounice start :13, not :31 at Mochov, keeps
  "662 → Kounice", now 354's :27 from C2, "354 ends here", and "662 ends here" on B2: the Kounice trips run on as 354 from B3); Neveklov ("755 → Neveklov" with no times is 755's arrival); Beroun stand 2
  (640 Beroun :07 at even hours: 08c cannot see the line); Štěchovice, Sedlčany, Benešov Terminál, Žehušice škola (rows of 360 / 360
  Milevsko, 390 Štěchovice / 390 Masečín, 337 Nespeky and 783 written from the cards; 08c --merge keeps the stored entry there).
  354 has a hand-set `stands.Mochov.Kounice = "C2"`.
- **South fixes after the review (18 Dec 2026, south fixer):**
  - `scripts/02d_trip_patches.py` (run after every `02_gtfs.py`, before run_oblast): 553's two trips changed from 14 Dec (Jankov, Odlochovice
    13:36 and 15:36, `553_281/282_261214`) set from the export over the frozen 2 Nov trips (553 stays in `config.gtfs.trips_from_frozen`: those
    two are the export's only trips of the new timetable, so 02_gtfs.py writes 13:30 / 15:30 again; the "export lacks" note on 553 was wrong for
    those two minutes; pid.cz not rechecked).
  - `lines.json` `cross_trips {line: oblast}` → `config.cross_trips` (00_config) → `odis-regional-hko/scripts/05_schedule.py` matches a leg's
    `lines` with that oblast's trips (only for matching; never listed or covered). Benešovsko: `{"362": "praha-zapad"}` for 332 Neveklov (the leg key `fit` above only replaces the text; this reads the real trips), whose
    Budějovická row read "0 of 0 real departures". Without the key 05_schedule is unchanged for every other pipeline.
  - `06_render.py` `FIX_18DEC` (Benešovsko, Příbramsko, Praha-západ only): a timing row is timed from the slot's own trip, not the day's first
    trip that is 0 min off mod the interval, and never from a trip that ends at the stop (846 Loket 27 → 32, 361 Nový Knín 12 → 15); the stop
    list folds its values as the table does; an every-480 timing row shows all three clock
    times. The other oblasti keep the old pick: on them it would change Kladensko 365 / 619 / 625, Mělnicko 466, Mladoboleslavsko 315 / 718 /
    736, Nymbursko 430 / 434 and Rakovnicko 404 (315 is built) — add them to `FIX_18DEC` with change lists.
  - Designs: 332 Neveklov ends its way back at Jílové (All off) and runs empty to Budějovická (the trunk's :47 carries the passengers; no double
    trip); 360 every 480 on the real minutes both ways (08e's Štěchovice / Sedlčany rows follow); 393 Rožmitál every 120 (even hours) and 393
    Věšín every 120 (odd hours, back on 521's Věšín :55, empty from Příbram), replacing 521 Věšín (no double :34 / :36 bus Příbram → Rožmitál);
    865 + 866 also runs the Pacov town shuttle in its wait at Pacov (2 buses, 865 Pacov gone).
- **South fix 3 (18 Dec 2026): all pairs of Benešovsko, Příbramsko and Praha-západ.**
  - Run-on lines: every GTFS vehicle block of 15 Dec (and every poll link the same on 2 Nov, 3 Nov and 15 Dec) whose trips change line is one
    Simutrans line, every 480, its legs the real trips (`lines`, `rt`, a leg `window` on its own slots so the other trips of the relation are
    not listed as off), closed the way the real bus goes on or by an `empty` leg. A trip that was an explicit slot of a base line leaves it;
    a periodic base line that loses a trip either ends the run-on line before it (All off, as 332 Neveklov and 756 + 755) or is retyped on
    its real minutes (360, 309, 449, 525, 419 Mokropsy).
  - Pools: where the buses change line between almost every trip (ARRIVA Příbram / Březnice / Rožmitál: 472, 478, 495, 496, 511, 522, 524,
    567; 504 / 509 / 512; the Mníšek 447 / 449 buses; 9776 on 419 + 664; 7505, 7529), each bus's afternoon on the 15 Dec live map is one line
    (`course` in the south3 scratch scripts), trimmed to fit 480 min with its empty return (a gap the live map missed is filled with the timetable trip, marked * on the card);
    the pool lines' own Simutrans lines go. 521 is on its real minutes, and its buses 9587 and 9557 that run a 495 round at Rožmitál are lines of their own (521 + 495 Nepomuk / Pňovice). Where the lines run at one rate, the pool is one circuit:
    326 + 327 + 331 (Opatov, every 30) and 347 + 336 + 358 (Zličín, every 60, 336 keeps :33).
  - Merges at the lines' own interval: 455 + 453 (Mladá Vožice), 846 + 847 (Dolní Kralovice, 846 split into its two every-120 cycles; 847
    `sim: []`), 754 + 516 (Sedlčany).
  - Typed apart for now (open, named on the kraj pages): 426 → 842 / 848, 502 → 507, 565 → 507, 408 → 452, 338 → 440, 335 ⇄ 444 :29,
    842's swaps at Dolní Kralovice, 309 → 313, the Budějovická, Smíchov / Drkolnov and Dobříš pools; 318 ⇄ 449 and 308 are typed on the
    Praha: buses page.
  - `scripts/04c_pins.py` `pin_south`: 7859 back on 459 + 452 and 7838 on 756 + 755 (built; 04 moved them); free ČSAD Benešov / COMETT buses on the new lines 04 left short; 393 Březnice gets free
    Crossway LE LINE 14,5M buses (9913, 9908), the real buses' type. `scripts/06_render.py` reads `lines[L].game_none` (865's In the game row).
    `scripts/08e_hand_rows.py`: Štěchovice rows for the new 360 minutes and run-on lines, and 360 → Praha on its own bay B3 (it met 390 at
    B2 at 13:35 and 14:25). After a rebuild: `hub_refresh.py` for Štěchovice, Sedlčany, Nový Knín, Benešov Terminál, Neveklov and Loket,
    u dálnice, then 08e. 08e keeps the other lines' rows on those hubs as they were before south3 (SOUTH3_KEEP) and rewrites only the south3 lines' rows.
- **355's third bus is set by hand after 04** (no pin exists): 4544, the bus on 355 all day on 15 Dec (04 would pick 4141, a 326 / 327 / 331 bus).
  Every 04 run undoes it: `python3 -I scripts/04c_pins.py .` after 04, then 05b / 06 / 07.
- **349 + 369** (Mělnicko, review of 18 Dec): 369's :45 / :12 stream runs on 349 buses that change line at Ládví, Podolí and Mlazice (15 Dec poll),
  so 349 and the stream are one Simutrans line on card 369 (349 has `sim: []`). 04 keeps card 369's published buses in its own order;
  `04c_pins.py` also puts 8213 (Crossway 14.5, seen on a stream trip) on 349 + 369 and 8275 (Lion's City 18C, seen on 369 :30) on 369.
- **West fix 2 (18 Dec 2026, after the cross review):**
  - Opt-in leg keys (`odis-regional-hko/scripts/05_schedule.py`, `06_render.py`; without them nothing changes): `only` ['H:MM'] (the leg reads only
    the real trips leaving at these minutes: a joint line's own trips, so its checks and lists hold no other buses' trips), `skip` ['H:MM'] (the
    leg leaves out trips typed on another card's joint line), `window` ['H:MM', 'H:MM'] (the leg's own model window, for joint lines every 480 whose
    legs lie in different hours). A leg with `only` also gets timing rows at hubs from its other lines' trips (06_render). lines.json
    `timed_stops_keep` (08b): a hub a joint line of the card passes although the card's own line is not timed there (304 at Rakovník).
  - Rakovnicko: 305 is two lines every 480, 304 + 305 + 404 (the three 305 buses that come in on 304 and go home as 404: Zličín 14:05, 15:05,
    16:05; in on the 304 road from Rakovník 12:10, 13:50, 15:00) and 305 (the rest); 304 + 404 Kralovice (the third 304 → 404 bus, 8408; in on the
    13:10 from Rakovník, off 304's pattern, because 304 types the 16:00); 404 every 480 on its Kralovice trips (`via` Kralovice, `skip` 17:40);
    581 Nové Strašecí carries the Pecínov 14:07 on to Senomaty and back as 561 15:13; 581 Senomaty every 480 with 11:45 and 17:10.
  - Kladensko: 399 + X399 every 480 (Sítná 14:55, 16:55 → X399 15:35, 17:35; X399 14:30, 16:30 → 399 15:50, 17:50), 399 and X399 every 120 around it.
  - Berounsko: 640 Beroun starts at Hořovice (641 :20 at even hours → Beroun :11 → :07 → Zdice, škola → 640), empty back from Zdice to
    Hořovice; 641 every 120 at odd hours (no more :02 slots in even hours beside 640 Beroun's :07).
  - `08e_hand_rows.py`: Beroun stand 1 (640 Beroun in from Hořovice) and Rakovník stands 18, 12a, 30b (304 + 305 + 404, 304 + 404 Kralovice,
    304 + 404: 08c does not see legs that run another card's trips). Hub refresh after a change: Rakovník, Beroun, Hořovičky.
  - `04c_pins.py` `pin_west`: 1251 on X399, 1264 on 399 + X399, 9406 on 640 Beroun, 8371 on 304 + 404 (15 Dec 2026 poll; 04 reads 2 Nov).
    Run it after every 04, as pin_355.
- **06_render leg keys** (opt-in, lines.json legs): `board` (an untimed leg with passengers: 747 Všetaty → Kostelec; "numbered 480 from here"),
  `empty` (an untimed empty run: 679's Cerhenice → Kolín; "everyone gets off"), `fit` (a timed leg whose trips are on another oblast's
  sheet: 679's 675 leg, timed at Kolín :03 because the real bus waits 5 min there; no check row; Step 4 still counts it EMPTY, a false flag).
- **06_render stop 1** (`NORTH_STOP1`: Mělnicko, Mladoboleslavsko, Nymbursko; north review, 18 Dec 2026): where a round's last leg has another
  number than its first (443 after 493, 599 after 538, 694 after 692, 737 + 412 after 737), stop 1 of the stop list says "numbered X from here".
  The other oblasti keep the old list: on them it would change their joint lines' cards (built ones included); add them with change lists.
- **687 + 773** (Kutnohorsko, east fix of 18 Dec 2026): the 687 and 773 buses swap lines at Uhlířské Janovice (15 Dec poll: 7555 ran 773 → 687 → 773,
  7549 773 → 687; on 2 Nov 7546 and 7548 were seen on both lines), so card 687's Simutrans line 687 also carries the 773 round (legs with
  `lines: ["773"]`; 3 buses, as 2 + 1 apart); 773 has `sim: []` and a `game_todo` for 100773. 387 / 381 at Praha, Háje stay apart: a pool with no
  repeating sequence (387 → 381 after 30–60 min four times, 381 → 387 after 30, 100 and 190 min), named on the Kutnohorsko page.
- `04c_pins.py` `pin_303`: 344's published buses 8025 and 8020 go to 303 Nehvizdy, which carries 344's trips now (8063 and the designed 8071 out);
  04 moves a published bus only within its own PID line's Simutrans lines, and 344 has none. Run after every 04, like pin_355 / pin_369.
- **Recheck on the January poll** (the first full poll day of a school week after 4 Jan 2027): 302 → 378, 346 ⇄ 367, 666 → 367 and the joint
  line 379 + 666 rest on the 15 Dec poll and the drafts of 4 Jan. Read the new day with `kraj/kolinsko_through.py` (its `DAY` and `LIVE`), then
  redo the 379 + 666 line and the Praha-východ items "Buses that run on as another line" from it.

## PID-planned run-ons on every oblast; the merge (18 Dec 2026, owner session)
Owner, 18 Dec 2026: "planned blocks only" — every run-on in PID's own vehicle blocks (GTFS `block_id`, 3 Dec export, Tue 15 Dec, second line
leaving 12:00–20:00) is one Simutrans line; turns seen only on the live map stay named (repo `kb/rules/bus-sheets.md`). 99 candidate pairs were
designed by area (east, south, north, west, each in its own sandbox) and merged here; each card and kraj page says per pair: modelled, already
modelled, or why not (the receiving trip is a slot of a periodic line, a garage run, a line on no page).
- `scripts/04c_pins.py`: the areas' pin functions (`pin_east`, `pin_south4`, `pin_north_first`, `pin_north_restore`, `pin_north`, `pin_west2`) and,
  last, `pin_merge()` with `data/pins_merge_2026-12-18.json`: run together, 04 hands out the free buses in another order than each area saw, so
  that file gives the lines whose picks moved exactly the buses their area chose (and 732 + 737 / 739 + 714 free ARRIVA buses 9790 / 9608 that ran
  737 courses on 15 Dec; 714 Sobotka + 736 keeps 9512, which the owner built on 714 Sobotka on 18 Dec). After any 04: `04c_pins.py .`.
- `scripts/08e_hand_rows.py`: north's and west's Transfer-stop rows of joint lines 08c cannot see; after a rebuild `hub_refresh` for Kralupy, Nová Ves
  u dálnice, Milovice, Mnichovo Hradiště nám., Kněžmost nám., Bakov žel. zast., Rakovník, Hořovičky, Stochov Slovanka, Beroun, Žižice and Srbeč, then
  the steps hand / oblast / pins / game / render / index.
- `scripts/06_render.py`: `FIX_18DEC` on every oblast, with `FIX_18DEC_KEEP` = Mladoboleslavsko 315 (built that day on the old rows; both minutes are
  real for some trips); a timing row whose nearest slot trip ends at the stop takes the next trip of the same slot that passes it (846 + 847's
  Loket row from the 13:17 / 15:17, not the 17:17 that ends there).
- Built cards changed by the run-ons carry `ingame_changes` entries (Benešovsko, Praha-západ, Mladoboleslavsko 712 and 714, built by the owner
  during the session).
- Sandboxes for design work must hold real copies of `odis-regional-hko` and `audit`: run_oblast starts their scripts with cwd there and a relative
  `--base pid-regional/...`, which through a symlink resolves into the working folder (18 Dec 2026: sandbox runs rewrote schedule.json here).
- The PID sheets (`PID *.html`) left the site on 18 Dec 2026 (repo catalog status `retired`); they stay the inputs of the per-kraj pages.

## 28 Dec 2026: pins, 523 and types (session Coordinate)
- **After any `04_vehicles.py`: `python3 -I scripts/04c_pins.py .`** Its last function, `pin_2026_12_28` with `data/pins_2026-12-28.json`, holds the buses set by hand on 23 Dec (300 Kladno, 300 Libušín, 300 Hřebeč,
  805 Kutná Hora, 415 Nové Strašecí, 711 Třeboc) and the lines 04 changes because of them (300 + 322, 347 + 358, 417 + 628, 664, 304 + 305, 415, 711). Tested in a sandbox: 04 and then 04c give all 1,290 buses exactly as published.
  It pins nothing when one of these lines needs another number of buses: then make the data file new.
- **`oblasti/rakovnicko/hand_415_711.py`** runs after `05b_game.py rakovnicko` and before `06_render.py rakovnicko`: without it card 711 says "no line 711 in the save" and the passing times of 415 and 711 are wrong.
- **523 (Příbramsko):** PID's feed lacks the stop Spálené Poříčí, Hořehledy, rozcestí 1.1 on the way to Rožmitál; `scripts/02d_trip_patches.py` adds it, 1 minute after Hvížďalka (national export of 22 Dec). Recheck after 20 July 2027.
- **`config.pak.type_by_vehicle`:** types of buses that the polls of 2 and 3 Nov don't name (7965, 7966: Citaro C2 GÜ; 1466, 1468, 1469: Crossway LE LINE 12M; live map of 15 Dec). Příbramsko 317 and 319 are published with them.
  Praha-západ 340 is not rebuilt for 1469: the line is built, and the save has 1469 as a Crossway LE CITY, the same kind of bus. Its card gets the type with the page's next version, with nothing to type.
- **Built lines since these pins were written:** Mělnicko is being built since 27 Dec 2026. `pin_north` and `pin_north_first` call it "not built"; run `pnpm built` before a new recording goes in.
- **400 (Mělnicko), real frequency:** 12:00–20:00 really 12 buses leave Letňany and 8 come back; typed were 8 and 9, and between Nový Bor and Varnsdorf 4 and 5 of 8. Now 400 has two minutes at each end (Letňany :30 every hour; Nový Bor :25 in even and :55 in odd hours, the real 13:55), 6 buses;
  400 Varnsdorf is unchanged; 400 Rumburk also types the way back (Letňany 9:30, the real one); new 400 Nový Bor – Varnsdorf every 120 (13:05, 13:45), 1 bus. Nový Bor every 60 at :25 or :20 was turned down: towards Praha it would run 5 minutes behind the Varnsdorf bus or together with it, which the real buses never do.
  Two buses still leave together once in 8 hours: Letňany 9:30 / 17:30, Nový Bor 14:25, Varnsdorf 13:45 (400 Rumburk with another 400; named on the card).
  Buses: 1090, 1088, 1085 (400) and 1087 (short line), from the live map of 15 Dec, pinned in `data/pins_2026-12-28.json`.


## The timetable of January 2027 (31 Dec 2026)
PID's feed of 31 Dec (`data/raw/gtfs/2026-12-31/`, feed to 13 Jan) holds the full timetable of Tue 12 Jan 2027. All lines were tested against it, slot by slot; only the lines that changed for good read
their trips from it (`config.january`); every other line keeps its trips of 15 Dec, which are the same on 12 January.
- **Order after a new `02_gtfs.py`:** `02c_drafts.py`, `02d_trip_patches.py`, then `python3 -X utf8 data/_january_2027.py`, then per oblast run_oblast --final, 05b, 06. `data/_design_2027_01_12.py` wrote the designs, the change
  lists and the buses that moved between Simutrans lines (once; it stops when it has run). `oblasti/praha-zapad/hand_424.py` runs between 05b and 06: the save's "100424 Kolín-ždánice" is not PID 424.
- **After any `04_vehicles.py`** put back the buses of `data/pins_2027-01-12.json` (424, 445, 631 + 638, 631 Želkovice, 638, 662); `04c_pins.py` does not read that file yet.
- **Run the oblasti one after another with --final:** in parallel one reads another's half-written schedule.json.
- **05b_game.py melnicko** reads a halt that is spelt differently now and changes the built card 413: keep its game.json, or give 413 a change list entry.
- **Which version counts:** the national export marks each timetable (`Grafikony: PD: T… / V… / P…`: permanent, works, holidays). Final timetables of the Brandýs lines against the drafts of 10 Dec: 367, 378, 379, 666, 667 and
  670 are the same, 346, 353 and 669 differ in a few morning trips; 377 (Kostelec 3 min), 343 Zeleneč (5 min) and 655 (works at Záluží to December 2028, as run) moved; 321, 375 only off the typed slots; 302 runs its works timetable until further notice, the draft's regular road stays.
- **Not taken (works that end):** 480 and 482 (to 28 July 2027), 487 (16:53 → 17:03, to 30 Nov 2027), 450 (Počepice, to 18 Jan), 324, 300, 590, 616, 617, 627, 650 and X624 (road II/118 at Slaný, Kvíc closed from 11 Jan).
- **631 + 638** (Berounsko): the buses run on at Všeradice (vehicle blocks of 12 Jan). One line every 180 with two departures, 3 buses; 631 Želkovice every 180, 1 bus (it was 638 Liteň's 9794).
- **MHD Kladno** (`pipeline/kladensko`) reads the national export of 30 Dec on 12 Jan 2027: 601 Rakovnická 16:18 and 17:15.

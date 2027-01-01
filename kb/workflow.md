# Workflow: update, create, publish, sync

## Where things live
| What | Where | In git? |
|---|---|---|
| Working folder (pipelines run here, raw data 1.1 GB) | `~/Documents/personal/transport fun/Simutrans-Timetable/` (OneDrive) | no |
| Sheets as built | working folder root (active) and `archive/` | copied to `public/sheets/<slug>.html` |
| Pipeline code, configs, READMEs | working folder `pipeline/<x>/` | mirrored to `mirror/pipeline/` (no `data/`) |
| Per-sheet metadata (hand-written) | `data/catalog.json` | yes |
| Publish history mined from transcripts | `data/provenance.json` (`python -I tools/mine_transcripts.py`) | yes |
| What the app shows (generated) | `data/sheets.json` (`pnpm sync`) | yes |
| Rules, lessons, notes | `kb/` | yes |
| The owner's view of each sheet | this web app only (no claude.ai artifacts since 23 Nov 2026) | — |
| Lines built in the save (ticked by the owner on the site) | `data/built.json`, read with `pnpm built` | yes (the site commits it) |

The working folder is the source of truth for pipelines and data; this repo is the source of truth for rules and the catalogue.
**Sync is one-way: working folder → repo.** Never edit `public/sheets/*.html` or `mirror/` by hand; change the pipeline and rebuild.

## Sessions paused on 23 Dec 2026
How to go on: `pipeline/registers/_coordinate/resume/RESUME.md` in the working folder (overview, recorders, decisions, who waits for whom), `resume.sh` beside it (starts old or new sessions), one handover per session.

## Refresh an existing sheet ("make it up to date")
0. `git pull`, then `pnpm built <sheet>`: built lines get fewest moves and the in-game change list; lines not built on a recorded
   sheet are free to redesign; a sheet not recorded counts as all built ([rules/in-game.md](rules/in-game.md)).
1. Open the sheet in the app: check its **data day** (vehicle day / network date), sources and the pipeline's update recipe
   (`mirror/pipeline/<x>/README.md` → "How to update"). Decide what's stale: timetable (new GTFS/JDF/JR), vehicles (new peak
   day), or pak objects.
2. In the working folder, fetch into **new dated raw folders** (`run.py --fetch`, `01_fetch.py …`; live feeds must be polled *on*
   the vehicle day over the peak, machine kept awake).
3. Copy the state/config to a new state name (or update `config.json`), pointing at the new dates; set `compare_with` to the old one.
4. `python scripts/run.py --state <name>` (or the sheet's `build_*.py`). Stdlib-only Python; run from the pipeline folder.
5. Compare the "What changes" table and schedules against the previous state. For a sheet already in the game: **rebase, fewest
   moves** (`04b_rebase.py`), not a fresh roster.
6. Hand-review (bus sheets: every approximate row; coverage check; bunching scans), then publish:
   - `pnpm sync` here, check the report, commit, push → Vercel redeploys. That push **is** the publish: do it without asking.
   - No claude.ai artifacts (owner, 23 Nov 2026): never publish a sheet, report or anything else with the Artifact tool, and never
     link one from the site. Old artifact links inside sheets are rewritten to `/sheet/<slug>` by `pnpm sync` (it lists any it
     cannot map); old ones in the KB render as links to the sheet's page or as plain text.
7. Check the "Built in the game and changed since" block that `pnpm sync` prints. Every line in it goes on the change list, but it
   is only a floor: build the list from the sheet's diff, including parts outside the cards (stands, vehicle sections).
   Tell the owner what changed **and the in-game change list**: line, entry, old → new Every/Offset/Also at, vehicles in/out.
8. Update `data/catalog.json` (dataDay, status, notes) and, if a rule changed, `kb/rules/*` + an entry in `kb/lessons.md`.
   A publish made from a session in this repo is not mined (the miner skips this project folder): append it to the sheet's
   `publishes` list (`at` ISO time, `version`, `note`) so the board shows the new date and version.

Known refresh triggers:
- **January 2027 was processed on 31 Dec 2026** (all pages against the national export of 30 Dec, the PID feed of 31 Dec, the IDS JMK feed of 30 Dec, PMDP's of 31 Dec; working day Tue 12 Jan 2027). Brief, readers and results: `pipeline/registers/_coordinate/2026-12-31/`; pages before: `pipeline/_snapshots/january-2026-12-31/`.
  Look again: **February 2027** Brno trams 6 and 7 (the feed has them thinner from February, 7 with ragged gaps: probably an incomplete feed); Prague 170 (Budějovická detour "until further notice") and AE (every 30 again, it may go back to 20); **8 March 2027** BusAir (about hourly from then); **30 June 2027** the end of the Zlín timetables of January.
- **Which lines change after a sheet's day?** `python3 registers/_coordinate/new_versions_all.py --out FILE.json` compares every page from its own day with a newer national export at once (12 seconds; set `--new <export>:<day>`; it counts too much, then test the cards: `registers/_coordinate/2026-12-31/tools/cardtest.py`, `pidtest.py`). For single sheets `python3 registers/_coordinate/new_versions.py <sheet> --trips` (from `pipeline/`, working folder) compares the timetables valid on 15 Dec 2026 and 12 Jan 2027 in the national export. For a later date download both exports into a new `cr-plan/data/raw/jdf/<day>/` and change `NEW` in the script. A difference is no fault yet: the card may have the new or the regular timetable already.
- **13 Dec 2026** national timetable change (JR2027): most city feeds. The rail sheets are already on JR2027 (Trains PID / ODIS /
  long distance, 2 Dec 2026), the twelve PID regional sheets on the 13 Dec timetable since 3 Dec (Tue 15 Dec, buses of 2 Nov kept).
  When an export holds the Votice lines' weekday trips (532, 550, 553, 554, 564, 566, 569), recheck them (`pid-regional` README).
- **June 2027** (day not set) Seifertova works start in Prague: tram 35 ends, other trams between Hlavní nádraží and Lipanská change. 35 runs on school days only: read it on an ordinary school day.
- **31 Aug 2027** end of the Masarykovo nádraží works (PID 237441): S4 and S5 + S45 back to Masarykovo on Trains PID
  (`jr27_s4.py`, `jr27_s5.py`); check for a follow-on notice first.
- **About 21–23 Dec 2026** PID's export reaches Mon 4 Jan 2027 (Brandýs changes): the Praha-východ lines, 377 and 378 run on PID's
  draft PDFs until then. Drop `pid-regional` `config.drafts` and the Prague bus state's `2027-01-04-drafts`, compare exact hits,
  give 669 its articulated bus; PID promised details in the week of 14 Dec, read them first. 667's trial ends 30 Jun 2027.
- **18 Dec 2026** end of the Prague Nákladové nádraží Žižkov – Ohrada closure: done on 18 Dec (tram state `2026-12-22`, the moves of
  13 Oct undone; X9 gone, X25 still runs; 133 unchanged). The Prague bus and trolleybus sheets are on the 13 Dec timetable since 2 Dec.
- **Open: the PID recording of Tue 15 Dec 2026 is in no sheet yet** (the best day of the poll of 14–17 Dec, with holes 6:00–6:27, 11:30–12:11 and 16:34–17:22; `pid-regional/data/raw/live/2026-12-15`, Prague city buses too). Of the 1,290 buses on the twelve regional sheets 821 ran a line of their card that day, 312 another line, 157 none.
  To do: the Prague bus sheet's vehicles state, and the regional sheets' buses (undo `live.trips_frozen` and `keep_published` first). The pins are complete since 28 Dec 2026: `04_vehicles.py` and then `04c_pins.py` give all 1,290 buses as published (pid-regional README, "28 Dec 2026"). With a new recording pin the built lines first (`pnpm built`; Mělnicko and Nymbursko are being built since the pins were written); most of these lines are built and keep their buses, except where the bus is needed elsewhere and can't be replaced, or the line runs another kind of bus (`rules/in-game.md`, "A newly recorded bus on a built line"); only those go on a change list.
  Types the cards lacked: 7965 (317) and 7966 (319) are in since 28 Dec; 1469 (340 Masarykova, built) comes with the next version of Praha-západ, with nothing to type. A full workday after **4 Jan 2027** is wanted anyway (joint lines, "Recheck on the January poll" in the `pid-regional` README): take both days together.
- **Recordings of January 2027 are scheduled** (set up 27 Dec 2026): PID, Plzeňský and Ústecký from Mon 4 Jan, Hradec Králové and Ústecký again (its design day) on Tue 12 Jan. The next days, up to 7 and 14 Jan, are used only where a day was not complete.
  One launchd job, `cz.vz.live-recorders`, runs all of them; it restarts what stops, copies each day into the pipeline and removes itself after 14 Jan. Code, install and remove: `pipeline/registers/_live/` in the working folder. The Mac has to be plugged in, open and logged in.
  Afterwards: `live.py` of each kraj with the new day, then its roster; built lines by the rule above.
- **Open: where RegioJet's R9 waits in Brno** (from 13 Dec 2026; the sheet uses Brno odstavné nádraží until it is known). When the
  owner finds out, change both R9 cards that end in Brno (`jr27_ld_brno.py`).
- **Jihomoravský, January 2027: done on 28 Dec 2026** (Brno-venkov: 330 from and to Oslavany, 509, 511). A licence whose timetable changes after the day of its sheet is read from a later export through `config.jdf.later` (`brnensko/scripts/02_timetable.py`), and its card says from when. All other lines that the bus export of 25 Dec holds for the Jihomoravský and Pardubický pages keep their afternoon trips in January, but for 780 (no Bítovany until 30 April, regular road typed). The DPMB trams, trolleybuses and buses keep theirs too (IDS JMK feed of 23 Dec, which has its trips.txt again); 4 and 9 are typed on the regular timetable that came back on 24 Dec. **Trains S4 and S9** (Jihomoravský) have no 2027 formation on vagonweb yet (2026's typed). **1 Jul 2027** coach 101 (172101) starts
  one trip a day each way Praha – Brno.
- **Moravskoslezský** (22 Dec 2026): the ODIS live map of 22 and 23 Dec is in (27 Dec 2026): 751 of 792 buses recorded. Version 5 is live since 28 Dec 2026 (543 Simutrans lines, 794 buses: 752 recorded, 27 chosen, 15 extra). Another workday (`registers/MSK/live.py` with all poll days, then `roster.py`, then each page's build command) can replace more; built lines are in `pin.json`.
  **S7 / S21:** when the class 690 battery units run through Český Těšín (planned for 2027), S7 becomes one train. **Coaches** of Ostrava and Karviná: 11 cards since 28 Dec 2026, 22 left out because nobody has recorded them for a year; look again in spring (`kraj/data/coach_records.txt`). **S11** as a train again (after the works): Opava východ needs a sixth track first.
- **Zlínský** (22 Dec 2026; the closure Vsetín – Horní Lideč is followed, `registers/ZLK/2026-12-22/works.md`): The live map of 22 and 23 Dec is in (27 Dec 2026): 443 of 461 buses recorded. Another day: `live.py 2026-12-22 <all poll days>`, `fleet_build.py`, `registers/ZLK/pages.py 2026-12-22`, then write `published.json`.
  **31 Jan 2027** the diversion of the Uherské Hradiště town buses (Východ Větrná) ends. **9 Feb 2027** S2 runs Bylnice – Horní Lideč again ("S2 Bylnice 9 February – 12 June"), the 592 (Zlínsko) goes. **28 Feb 2027** 442 and 443 by Fryšták, náměstí again (typed that way already).
  **9 Apr 2027** Ex2 to Púchov again (its own change list). **30 Apr 2027** the detour of 950 to Hranice ends. **13 June 2027** the full S2 with more trains than before; 100, 101, 502 and 001101 get a new timetable, 101 rychlík ends: read all four anew.
- **20 Jul 2027** the closure timetable of 523 Plzeň – Rožmitál (Příbramsko) ends: Plzeň :27 → :35, 78 → 70 minutes, and the stop at Hořehledy changes. Take the 523 patch out of `pid-regional/scripts/02d_trip_patches.py` then.
- **Hradec Králové (city):** 68 of 74 vehicles recorded (map of 22 and 23 Dec 2026). 21 Dec – 3 Jan is holiday service: a workday after **12 Jan 2027** shows the rest (6, 8, 10 Industriální park, 18 Vysoká, 19). 10 and 11, 9 and 24 stay apart: on 23 Dec no bus changed between them at Terminál HD.
- **Olomoucký** (22 Dec 2026): MHD Hranice of 2027 is in (31 Dec 2026); **30 Apr 2027** its detour ends (regular road typed). **June 2027** ask again whether Přerov – Nezamyslice closes (one source says July 2027, newer ones 2028).
  **11 Aug – 30 Nov 2027** Olomouc – Blatec is closed: M1, M10 and R12 run differently, the pages keep the regular state. Until 11 Dec 2027 no train takes passengers at Věžky: M2 Vyškov runs through on the way out and stops as Hold on the way back, where it waits for the crossing. **12 Dec 2027** a regular stop both ways again (`make` and `types` in `jr27_prerovsko.py`).
  Build order after any change: the sheet's `scripts/run.py --audits`, `registers/OLK/roster.py 2026-12-22` (hand-picked buses in `choice.json`, fixed ones in `pin.json`), `registers/OLK/page_extra.py 2026-12-22`, `kraj/new_spec.py <id> --force`, `kraj/build.py <id>`.
- **Pardubický** (22 Dec 2026): **30 Apr 2027** 780 through Bítovany again (typed that way already; 702 stays on its detour until 30 April 2028, regular road typed). **31 May 2027** 901 through Nedošín and Kornice again. **30 June 2027** the detours of 703, 925 and 927 end: read all three anew.
  **Autumn 2027:** works at Česká Třebová close its passenger station (December 2027 in the approved plan, June 2028 in newer sources): recheck in autumn 2027 the trains that call there (010, 017, 260, 270, R18, R19). DPMP publishes each day's vehicles, so a newer workday can replace the 13 chosen ones (`registers/PAK/2026-12-22`, then `roster.py`, `page_extra.py`, `kraj/new_spec.py`, `build.py`).
- **Vysočina** (28 Dec 2026): The town timetable of Nové Město na Moravě of 2027 is in (31 Dec 2026). The town of Pelhřimov promised news on its lines. **30 Apr 2027** the bridge closure of 261 at Hlávkov ends, **31 Jul 2027** the closure of 221.
  **March 2027** the road Třebíč – Vladislav closes into 2028: read the buses of Třebíčsko that use it when the closure timetable is out. **21 Apr – 16 Nov 2027** buses instead of trains Horní Cerekev – Kostelec u Jihlavy (R11, 224). Recheck in March whether Jihlava – Jihlava město closes for five months. More: `registers/VYS/2026-12-22/works_2027.md`.
  Vehicles: a workday recording in January (`registers/VYS/live_poll.py`, then `live.py`, `live_pairs.py`, `roster.py`) would show the buses that stood still on 23 Dec, a school holiday.
- **S31** (Brno-venkov, with the shuttle Žďár – Nové Město): **1 March – 31 August 2027** buses Tišnov – Bystřice nad Pernštejnem, Nedvědice – Rožná until **1 November**: the works timetable was not published on 23 Dec 2026, read it when it is out.
- **Jihočeský** (29 Dec 2026): build order after any change: the page's `scripts/run.py --audits`, `kraj/jhc_coaches.py` with `registers/JHC/coach_check.py`, `registers/JHC/types_register.py` (operators' lists from `registers/_coordinate/register-pages/`), `registers/JHC/roster.py`, `registers/JHC/pages.py --draft`, `audit/kraj_check.py`, `registers/JHC/publish.py`. The published buses are pinned (`pin.json`, `choice.json`): a new recording changes only the sightings. Recordings of 4 and 12 January 2027: launchd job, kind `jhc`.
- **Karlovarský** (28 Dec 2026): build order after any change: the page's `scripts/run.py`, `kraj/kvk_coaches.py` (then `coaches` and `left` of `registers/KVK/2026-12-28/coaches_pages.json` into `pages.json`), `registers/KVK/records_city.py` (city records and fleet read from the register), `registers/KVK/roster.py`, `registers/KVK/pages.py <page>`; read back with `registers/KVK/tools/html_check.py`. No live map shows vehicles: only the city has records so far (`registers/KVK/records.tsv`).
  **31 Jan 2027** the diversion of 102 (Hazlov – Vojtanov) ends (typed is the regular timetable). **30 Mar – 26 June** no trains Nejdek – Potůčky. **About June** four electric MAN Lion's City for Karlovy Vary (ordered in April 2026); two electric SOR for Mariánské Lázně were ordered in 2025, no delivery found. **16 Aug** the bridge at Šemnice (313). **10 Dec 2027** the road at Čichalov: 401 and 413 back to the regular timetable.
- **Plzeňský** (28 Dec 2026): build order after any change: the page's `scripts/run.py`, `registers/PLK/roster.py` (all five regional pages) or `roster_city.py --day <day>`, then `registers/PLK/pages.py <page>`, which writes the card titles again after every `run.py`. Finished pages are read back with `registers/PLK/tools/html_check.py`.
  **After 4 January 2027:** `live.py` with the recorded school day, then both rosters: 53 regional buses are chosen from the known fleet, 33 are extra, 10 have no known type (Klatovy, Tachov, 055 and 066). The same day shows real turns on a school day (33 and 40, 26 and 42, 4, 41 in Plzeň).
  **18 Jan 2027** the railway Plzeň – Nýřany closes (to 5 Aug), then Nýřany – Chotěšov (to 31 Dec); Nýřany – Heřmanova Huť 18 Jan – 31 Dec: read the replacement timetable when it is out; the cards show the annual one. **31 Jan** 572 and 573 (Přeštice), 821, 861 and 863 (Zahořany), 533, 535 and 537 (Malesice – Chotíkov) run regularly again: typed that way already. **28 Feb** the same for 341 and 342 (Plasy – Nebřeziny; moved twice before).
  **14 Mar** the ski bus 201 of Železná Ruda ends. **About 30 Apr** 533 at the Nýřany roundabout: 2 minutes less. **30 June** 336 (Letkov – Tymákov), 237 and 240 (Drahoňův Újezd), 322 and 334 (Horní Bříza): read all five anew. **20 July** 244, 437, 441 and 443 (Lučiště – Borovno), with 523 on Příbramsko. **About October** 852, 853 and 822 (Chudenice). **30 Nov** Nalžovské Hory.
- **Ústecký** (28 Dec 2026): build order after any change: the page's `scripts/run.py --audits` (Teplicko and Lounsko: `authoring/measure.py` between two runs), `registers/ULK/fleet_build.py`, `roster.py`, `pak_map.py` (all with `2026-12-22`), then `registers/ULK/pages.py <page>` (`--draft` builds outside the working folder; all seven: `tools/build_all.sh`), `tools/html_check.py <folder>`. Never `kraj/build.py` alone: `pages.py` adds the final stop names (`names_decision.tsv`, put in while the designs are read), the lists of U12 and U14 and the card titles.
  **28 Feb 2027** Roudnice 682, 683, 686 on their regular road again (typed that way already). **11 Apr 2027** 545 runs through Bečov – Volevčice again: two halves become one line. **End of May 2027 at the latest** the Beneš bridge in Ústí opens: line 92 goes, 450–453 and many town lines change: read all of them anew. **30 June 2027** Varnsdorf 191, 403, 407 by poliklinika again. **Summer 2027** the trams run to Litvínov, Citadela again: the two tram buses go. **26 Sept 2027** bus 23 ends at poliklinika again.
  Railway works of 2027 stand on the pages; the longest are line 087 (6 Aug – 3 Nov) and Plasy – Žihle (31 Aug – 29 Oct).
- **Liberecký** (28 Dec 2026): **after 29 December, 4 and 12 January 2027** the IDOL recordings (`registers/LBK/live/`), then `roster.py`, `pak_map.py`, `pages.py`: 196 of 396 vehicles are chosen, 13 have no known type. **Mid-March 2027** the track Jánská – Rybníček – Žitavská in Liberec is rebuilt (about 11 months, trams 2, 3, 5, 11): look for the timetable.
  **About 31 March 2027** the diversion timetables of the road works at Rokytnice end (900, 941 – 952; typed is the regular one), new ones follow to the end of 2027. **30 Apr 2027** 267 through Mimoň, Hvězdovská again (new design of 267). **30 May 2027** 505 through Benešov u Semil, Podolí again.
  **1 July 2027** the rebuild of Turnov station begins; the lines into it close only in autumn 2028. **2 Sept – 1 Oct 2027** Stará Paka – Semily closed (L3, R14). **Summer 2028** the bus terminal of Jablonec: Kamenná and Mírové náměstí are served again by the town lines.
  Reread in February the 19 in Liberec (its file of 12 January ends on 30 January). More: `registers/LBK/2026-12-28/works_2027.md`.
- New pak objects installed (stand-ins `≈` can become exact): re-run the fleet/render steps.

## Create a new sheet
1. Read the rule set for the kind: [city fleet](rules/city-fleet-sheets.md), [bus](rules/bus-sheets.md) (+ `bus-schedule-method.md`
   for regional/small-town), [rail](rules/rail-sheets.md) (+ `rail-design-rules.md`), and [fork schedule](rules/fork-schedule.md).
2. Start from the nearest pipeline (`--base` reuse for ODIS; import libs read-only rather than copying). Follow the folder layout in
   `mirror/pipeline/README.md`: `README.md`, `states/` or `config.json`, numbered `scripts/` + `run.py`, `assets/`, `data/raw/<kind>/<date>/`,
   `data/derived/`.
3. Inventory first (every trip / every train / every stop), then design, size from the pattern, assign real vehicles, pak objects
   (ask the fleet desk), sticky header (fleet sheets) or plain tables (rail design pages).
4. Run the publish checklist below, add a `data/catalog.json` entry, `pnpm sync`, commit, push (no artifact).

## Publish checklist
- [ ] Every line/train/stop of the scope is modelled or listed under Not modelled with a reason.
- [ ] Both ends of every Simutrans line at the same rate; no ½ minutes; offsets < interval; ≤ 8 slots; evenly spaced slots folded.
- [ ] Loop −1 applied where (and only where) it should be, stated on the page, real minutes shown.
- [ ] Vehicle need sized from the suggested pattern; every line has vehicles (observed → other days → designed with real numbers).
- [ ] Every vehicle shows numbers · depot / full type · length / pak core; spares marked "not needed"; every roster type used.
- [ ] Approximate rows and owner choices listed in "To check" with the slower option.
- [ ] Bunching scan at shared termini, junctions and trunks (bus): only bunching that the real timetable does not have is a fault; engineering works checked (rail); track ends respected (rail).
- [ ] Every train card has its Line number block, and `boards.py --audit` has no unexplained `??` line for the page (rail).
- [ ] Sticky bar works at 390 px and 1400 px (fleet sheets).
- [ ] In-game change list prepared for every built line that changed (`pnpm built --changed`; a sheet not recorded counts as all built).

## The web app
- `pnpm dev` — local preview; `pnpm build` — static build (Next.js App Router, all pages prerendered).
- `pnpm sync` reads `~/Documents/personal/transport fun/Simutrans-Timetable` by default. The mirror then shows
  CRLF-only and mode-only changes (files written on the old Windows PC): `git add mirror` normalises them away. Never `git checkout -- mirror`, which also drops real changes.
- `pnpm sync` — copy sheets + pipeline code from the working folder, rebuild `data/sheets.json`; prints new/changed/removed sheets and
  sheets missing a catalogue entry. `SIMUTRANS_SOURCE=<path>` overrides the folder; `pnpm sync -- --dry` reports only.
  `pnpm sync -- --only "A.html,B.html" --drop "C.html"` publishes only the named sheets and keeps every other one as published (the
  working folder holds unfinished work on other sheets); `--drop` takes sheets off the site. A catalogue entry with status `retired`
  keeps its sheet off the site on every later sync, while its file stays in the working folder as a pipeline input.
- `node tools/carry-lineno-marks.mjs [--dry] [page …]` — after a sync: built train cards that only gained the Line number block stay green; cards with Board texts to type stay amber.
- **Train change lists against a newer save** (`pipeline/local-rail/`): put the day's `full_export.json` into `data/raw/save/<day>/`, `save_tsv.py <day>`, set `SAVE_DIR` in `build_trains.py`, `boards.py --save <full_export.json>`, look for lines with a new number in the save (`jr27_parts/*.json`, `save`), then
  `build_trains.py pid` and `long`. Marks: `node tools/carry-rail-save.mjs <working folder>` before the sync (train sheets), `node tools/carry-typed-marks.mjs <old commit> <slug> …` after it (regional pages that show the same cards). Then rebuild the regional pages with train cards.
- `node tools/carry-firststop-marks.mjs [--dry] <folder of new pages>` — BEFORE a sync: built cards that only gained the line number at stop 1 keep their mark (the save has the number there); then build again, because the change lists read the marks.
- `pnpm built [sheet] [--changed]` — what the owner has built in the save (`data/built.json`). The owner ticks lines on each
  sheet's page after signing in at `/owner`; each save is a commit on `main`, so `git pull` before reading or committing.
  Vercel needs `OWNER_PASSWORD` and `GITHUB_TOKEN` (fine-grained, this repo, Contents read and write) for that.
- `python -I tools/mine_transcripts.py` — refresh `data/provenance.json` (first/last publish, and the artifact URLs of the old publishes, used to map old links) from local transcripts;
  run before `pnpm sync` when sheets were published from another folder's sessions.
- Deploy: push to `main` on GitHub → Vercel builds automatically.
- The repo is **public**: never commit raw downloads, transcripts, user messages, credentials or the owner's email.

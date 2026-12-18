# Brno trolleybuses (DPMB)

The Brno trolleybus sheet is built from stored raw data by the scripts in this folder. It follows the tram sheet (`../brno`) and the shared rules in `../README.md`. The HTTP, GTFS, `cycle_need` and `runfit` helpers are imported from `../brno/scripts/common.py`, and so is the page style (`../brno/assets/style.css.html`). Only the paths, the state loading and the trolleybus additions live here.

| State file | Network | Vehicles | Output (project root) | Artifact |
|---|---|---|---|---|
| `states/2026-09-29.json` | from Tue 29 Sep 2026 (same as 25 Sep and 2 Oct) | Fri 25 Sep 2026 | Brno Trolleybus Peak Fleet.html | https://claude.ai/artifact/NdYdvPQK1v2sVZ8cGmoW81 |
| `states/2026-12-15.json` | Tue 15 Dec 2026 (timetable from 13 Dec) | Fri 25 Sep 2026 | `data/derived/2026-12-15/Brno trolleybuses 15 Dec.html` (working render; the page is `Brno trams and trolleybuses.html`) | – |

```
cd pipeline/brno-trolleybus/scripts
python run.py --state 2026-09-29
```

Python 3, standard library only. Maintained by session simutrans-timetable-3a (Prague trolleybuses: simutrans-timetable-5a; Ostrava trolleybuses: simutrans-timetable-f5).

## Sources

| What | URL | Stored in |
|---|---|---|
| Vehicle per kurz, one page per line (21, 25–27, 30–39) | `https://www.bmhd.cz/vypravenost/vypravenost.php?datum=YYYY-MM-DD&linka=N` | `data/raw/vypravenost/<date>/L<N>.html` |
| Depot register: Komín `k`, Husovice `h`, Slatina `s` | `https://www.bmhd.cz/evidence-dpmb/vozovna/{k,h,s}` | `data/raw/register/<date>/voz_*.html` |
| Exact type + livery per vehicle | the `vozp.php?...trakce=trolejbus` listings from the depot pages | `data/raw/register/<date>/types_*.html` |
| Types of buses seen on trolleybus kurzy | the Slatina `trakce=autobus` listings holding those numbers (`01_fetch.py --bus-types 7010 7082`) | `data/raw/register/<date>/bustypes_*.html` |
| Timetable | IDS JMK GTFS, `route_type` 800 = trolleybus. The feed is shared with the tram pipeline: `common.gtfs_path` reads `data/raw/gtfs/<date>/` here if present, else `../brno/data/raw/gtfs/<date>/`. | `../brno/data/raw/gtfs/2026-09-28/gtfs.zip` |
| Battery sections, terminus layouts, line pools | dpmb.cz, cs.wikipedia (Trolejbusová doprava v Brně; Seznam trolejbusových linek v Brně), BMHD wire map 6/2015, bmhd.cz articles 1723 and “Kurzy a nasazení”, jrbrno.cz | in the state file (`battery`, `termini`, `pool_text`) |
| Pak objects | local pak128 checkout `C:\Users\vojte\Developer\simutrans-custom-czech-pak128\build\VZ-DPBrno-trolleybus` and `...-bus` (main b84c15c), read only | `assets/pak.json` |

The bmhd.cz firewall rules are the same as for the trams: browser headers and 2 s between requests (`common.fetch`).

## Steps

1. `01_fetch.py`: `--vehicles <date>` (all 14 lines, or `--lines`), `--register`, `--bus-types <cars>`, `--gtfs`.
2. `02_parse.py`: vypravenost → `data/derived/vypravenost_<date>.json`. Each row keeps its traction from the row class (`car-on-line-trolley` / `car-on-line-bus`). The register → `vehicles_<date>.json`.
3. `03_timetable.py --state X`:
   - Takes the trolleybus trips of `service_date`, without depot runs, and builds the network table.
   - For each Simutrans line in `simutrans_lines`, fits every stop entry. All entries share one rate: each entry's plain `runfit` gives a rate, the most common one wins, and a tie goes to the lower. An entry at another rate is refitted with `common.runfit_rate`.
   - Adds designed slots and applies loop −1.
   - Sizes the line with `common.circuit_need`: `cycle_need` generalised to N legs. It uses `turnarounds()`, the terminus's own shorter turnaround where the timetable shows one, and `links` for empty runs.
   - The 25 + 26 circuit is longer than the peak, so it runs on the peak pattern repeated every 20 min (`period`).
4. `04_fleet.py --state X`: picks the afternoon vehicle per kurz, marks buses, and assigns kurzy to Simutrans lines (`records` + `kurzy`).
5. `05_render.py --state X`: writes the HTML into the project root.

## Decisions

- **Day:** vehicles from Fri 25 Sep 2026, the last weekday before 29 Sep (28 Sep was a holiday). The same day as the tram sheet. Thu 24 and Tue 29 Sep have the same record counts per line, so gaps in kurz numbers are DPMB's, not missing records.
- **Pools (DPMB practice, confirmed by sources):**
  - **25 + 26** is one Simutrans line. 25 kurzy work every 26 trip, and bmhd.cz has no weekday 26 records. The circuit is Osová → Jírova → Nemocnice Bohunice → Štefánikova čtvrť (25) → Kamenný vrch → Štefánikova čtvrť → Kamenný vrch (26) → empty to Nemocnice Bohunice (5 min, `links`) → Pálavské náměstí → Osová (25).
    - All legs run every 20 min. The feed has no blocks: the circuit follows from matching arrivals and departures. Kamenný vrch has 6 arrivals and 3 departures an hour, and Nemocnice Bohunice has 3 more departures than arrivals.
    - The two Štefánikova čtvrť → Kamenný vrch entries are told apart by minute (`{"mod": 20, "keep": [4]}` and `[14]`).
  - **35 + 38 + 39** is one Simutrans line. DPMB has only 39 kurzy. The circuit is Preslova → Komenského náměstí → Barvičova → Mendlovo náměstí → Barvičova → Komenského náměstí → Preslova, all every 15.
- **Splits (choices):**
  - **30:** Klarisky branch = kurzy 1–13, Sadová branch = 15–27 (29 is morning only).
  - **37:** Nemocnice Bohunice branch = kurzy 1, 3, 4, 6, 8, 9; Jírovcova branch = the afternoon-only kurzy 10–13.

  The records don't name branches. Sizes come from the cycle (30: 6 + 5 needed, 7 + 7 out; 37: 4 + 4 needed, 6 + 4 out).
- **Line 33, designed slot:** Hlavní nádraží sends 9 an hour to Slatina, sídliště, but only 6 come back in the feed. The :14, :34 and :54 departures return out of service. A third return slot at real :12 every 20 is designed and marked on the sheet (`designed_slots`).
- **Loop −1 everywhere:** every terminus is a loop or a turn around a block (Česká, Komenského náměstí, Pálavské náměstí). As on the Prague trolleybus sheet and the tram sheets, a block turn counts as a loop. `nonloop` is empty.
- **Buses on trolleybus kurzy:** 27/3 (7082 Iveco Urbanway 12M CNG) and 31/7 (7010 Irisbus Citelis 12M CNG). They are listed with a “bus” mark and are not counted as trolleybuses.
- **Battery sections:** only 21 (Řípská – Letiště Tuřany, since 18 May 2026) and 30 (beyond Královo Pole, nádraží, since 27 Apr 2024). The rest is under wire: Osová (reopened 27 Jun 2026), Kamenný vrch, Šlapanice, Slatina, sídliště, Jírovcova and Preslova are all wired (Wikipedia, BMHD wire map). The sheet now says only "Every other line runs under the wire from end to end" (`no_battery_note`). The pak objects are all `engine_type=electric` road vehicles, so battery sections are information only.
- **37N Mendlovo náměstí (hand-set 25 Oct 2026, `fit.overrides`, method check `pipeline/brno/method-check-2026-10-25.md`):** every 15 at :03 (exact 16:48–18:03), the form 37 runs after 16:33, so it alternates with 37J (:11 :26 :41 :56) as in reality. The plain fit had taken this branch's irregular pre-16:33 minutes (every 60, :07 :20 :33 :53), which bunched with 37J at Mendlovo náměstí.
- **Fit core:** 15:30–16:30, the Brno tram value. The Prague trolleybus sheet uses 16:00–17:00. Tried here, it made 32 worse and changed nothing else, so the tram value was kept.
- **Surplus:** 25 + 26 needs 19 by cycle and had 25 out, so 6 are marked not needed; 27 needs 4 and had 5 trolleybuses + 1 bus out, so the bus and 1 trolleybus are marked (see Spares).
- **Spares (user, 29 Sep):** where more vehicles were logged than a Simutrans line needs, exactly the need stays counted and the rest is marked "not needed" (`common.mark_spares` in brno-trolleybus): one of every vehicle type of the line is kept first (most frequent type first; a substitute bus on a trolleybus line is no type and goes first), then afternoon-only kurzy and the highest kurz numbers are dropped first. Not-needed vehicles are dimmed at the bottom of their card and left out of all counts, the depots and the pak totals. This replaces the earlier "operator's slack" rule.

## How to update

1. **New timetable:** refresh the GTFS in the tram pipeline (`../brno/scripts/01_fetch.py --gtfs`), or here with `01_fetch.py --gtfs`. Copy the state, set `gtfs_date` and a Friday `service_date`, and run `03_timetable.py`.
   - Check the printed rates and spans.
   - Check the 25 + 26 and 35 + 38 + 39 legs: a changed frequency breaks the circuit, and `circuit_need` then returns nothing.
   - Check the 33 imbalance (`designed_slots`).
2. **New vehicles:** run `01_fetch.py --vehicles <Friday> --register`. If `02_parse.py` reports non-trolley rows, add `--bus-types <cars>`.
   - Set `vehicles_date` and `register_date`.
   - Re-check the 30 and 37 kurz splits against the new kurz numbers.
3. `python run.py --state <new>`, then re-publish to the same artifact URL.
4. **Shortfalls:** if `04_fleet.py` ever leaves a Simutrans line short, design the missing vehicles by the user's roster rule (pipeline/README.md, "Roster coverage and spares"): take the line's history roster, first one free car of each type the used cars lack, then fill by recency. Show the leftover free history cars as "not needed" rows. On 29 Sep no line was short, so no vehicles were designed.

## State 2026-12-15 (18 Dec 2026, the per-kraj page "Brno: trams, trolleybuses"; review fixes the same day)

Written by `scripts/new_state_2026_12_15.py` (its docstring and notes are the record). Run: `new_state_2026_12_15.py`, `03_timetable.py --state
2026-12-15`, `counts_2026_12_15.py` (the counts the notes name -> `scripts/new_state_2026_12_15_counts.json`), `new_state_2026_12_15.py` again,
then `03_timetable.py`, `04_fleet.py`, `05_render.py --state 2026-12-15`. Timetable: the workday trips of the IDS JMK feed of 18 Dec
(`../brno/data/raw/gtfs/2026-12-18-workday`, see the tram README); the CIS JŘ export of 11 Dec has no DPMB trolleybus version valid on 15 Dec.

- **By 18 Dec** (the CIS JŘ versions end on 12 Dec): 30 is back on its route via Lísky and Podveská (1 Sep – 12 Dec diverted via Branka,
  Vozovna Komín, Hlavní: the route of the 29 Sep sheet), Černého departures 2 min later (30K :10, 30S :03), shorter running times; its garage
  runs start and end at Hlavní. 25 and 27 stop at Mutěnická towards Jírova (in the JDF versions too, not in the 28 Sep feed; times
  unchanged). The other lines have the same afternoon trips.
- **Sizing from the typed slots** (state key `size_from_pattern`, new in `03_timetable.py`; old states unaffected, proven by rebuilding
  2026-09-29 byte-identical): `common.pattern_need` follows a vehicle round the typed minutes with the real running times, at each terminus
  the shorter real turn where the timetable shows one but never under the game's 2-min minimum (`min_turn`), except at the stops of a line's
  `through` list, where the IDS JMK vehicle blocks of 28 Sep show the same vehicle going on (30S at Sadová: every afternoon round; those
  blocks are of the then diverted route, the December feed has none, and on 15 Dec the Sadová turn is still in the same minute).
  Empty runs (`links`; a line's own `links` replace the state's) count only where the next entry starts at another stop: the review of
  18 Dec found that 25 + 26 had been charged the Kamenný vrch → Nemocnice Bohunice run also where the trolleybus stays and leaves as 26
  (`circuit_need` takes the same rule only with `links_moving`, set by `size_from_pattern`). The real-trip count stays as `need_real`.
- **Needs** (`counts_2026_12_15.py`): 21 3, 25 + 26 20 (18 at the timetable's own turns), 27 4, 30K 6, 30S 5, 31 9 with the CNG bus 7010
  (8 at the 1-min turn at Šlapanice), 32 4, 33 5, 34 4, 36 6, 37N 4, 37J 3, 35 + 38 + 39 7. 3646 (25/8) is not needed on 25 + 26.
- **33:** the designed :12 return slot was a departure with no real trip. 33 runs the CIS JŘ timetable's 6 an hour each way (Hlavní
  nádraží :01 :07 every 20, `fit.overrides`; Slatina :05 :18): 5 trolleybuses, 33/12 and 33/14 (3657, 3647) not needed. The one-way
  14:34 to Slatina, sídliště is a trolleybus trip (licence 737033, trip 1118), off the pattern. The ten one-way trips 14:54–17:55 (:14 /
  :34 / :54) are buses (CIS JŘ bus licence 738033, vehicle type A, version of 29 Oct; not in 737033; only trolleybuses on 33's kurzy on
  25 Sep): the Brno buses page types them as 33B (coordinator, 18 Dec 2026). A 33X line with an
  empty return was on this page for a few hours on 18 Dec and is gone.
- **34:** typed on its own busiest two hours (14:38–16:37), every 10, **approximate** (override keys `approx`, `no_trip`, `off`; `05_render.py`
  shows the approximate chip for a row with `approx`, nothing else changes): Česká :08 (15:08 no trip, 16:28 for the real 16:30), Vychodilova
  :00 (14:50, 15:20, 16:20 no trip; 14:40 and 16:10 for the real 14:42 and 16:12), largest miss 2 min, 4 trolleybuses. The exact 4-an-hour
  pattern (16:18–18:00, 3) is on the page's To check.
- **36:** Česká hand-set every 30 at :06 :13 :25 (exact 16:25–17:55), the hours of Komín's plain fit (:10 :17 :29, 15:59–17:40): 6, as logged.
- **Pools (18 Dec 2026 switching rule):** 25 + 26 stays one line (20; apart 16 + 7 = 23 with the empty runs Štefánikova čtvrť → Nemocnice
  Bohunice and Kamenný vrch → Štefánikova čtvrť timed as the trips the other way; 21 against 18 at the timetable's turns); 35 + 38 + 39 stays
  one line (7; apart 3 + 3 + 3 = 9; no vehicle block shows the 0-min turns at Preslova and Barvičova, at which it would tie 6 against 2 + 2 + 2).
  No through trip (block_id, 28 Sep feed) joins two lines in the afternoon except 35 → 37 once (17:38 → 17:41) and garage runs (25 ⇄ 37).
- `splits_text` gives the 15 Dec needs (30: 6 + 5, 37: 4 + 3); the 25 + 26 `pool_text` says five 25 legs every 20 and 26 every 10.

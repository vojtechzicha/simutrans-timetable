# Brno city buses (DPMB and BDS-BUS)

The Brno bus sheet is built from stored raw data by the scripts in this folder. It follows the trolleybus pipeline (`../brno-trolleybus`), the tram pipeline (`../brno`) and the shared rules in `../README.md`.
- `scripts/common.py` imports every generic helper from `../brno-trolleybus/scripts/common.py`: fetch, GTFS, `runfit`, `runfit_rate`, `circuit_need`, `turnarounds`. Those in turn come partly from the tram pipeline.
- The page style is the tram sheet's, plus the trolleybus sheet's `extra.css.html` (sticky header, search).

| State file | Network | Vehicles | Output (project root) | Artifact |
|---|---|---|---|---|
| `states/2026-09-29.json` | from Tue 29 Sep 2026 (service day 29 Sep; same as 25 Sep) | Fri 25 Sep 2026 | Brno Bus Peak Fleet.html | https://claude.ai/artifact/Q1cS9fRTKPNHJYbmsNPv3T |
| `states/2026-12-15.json` | Tue 15 Dec 2026 (CIS JŘ export of 11 Dec; DPMB lines on their last version, read on Thu 10 Dec) | Fri 25 Sep 2026 | `data/derived/2026-12-15/Brno Bus Peak Fleet.html`, read by the per-kraj page "Brno: buses" (`../kraj/sheets/brno-bus.json` -> Brno buses.html) | – |

```
cd pipeline/brno-bus/scripts
python run.py --state 2026-09-29
```

Python 3, standard library only. Maintained by session simutrans-timetable-3a.

## Scope

All Brno city bus lines with afternoon-peak service: 40–84, the peak express lines E50, E56 and E75, and the replacement line x75.

Left out:
- night lines N89–N99;
- school lines š85, š86, š88;
- rail replacement buses (xR…, xS…) and regional replacements (x333, x442, x514);
- 73 (one trip in the peak) and 80 (none).

## Sources

| What | URL | Stored in |
|---|---|---|
| Vehicle per kurz, one page per line | `https://www.bmhd.cz/vypravenost/vypravenost.php?datum=YYYY-MM-DD&linka=N` | `data/raw/vypravenost/<date>/L<N>.html` |
| DPMB bus register: Medlánky `m`, Slatina `s` | `https://www.bmhd.cz/evidence-dpmb/vozovna/{m,s}` + `vozp.php?...trakce=autobus` listings | `data/raw/register/<date>/` |
| Buses of other operators (BDS-BUS on 48 and 74) | `https://seznam-autobusu.cz/vuz/<id>`, linked from their vypravenost rows (`01_fetch.py --external <date>`) | `data/raw/external/<id>.html` |
| Timetable | IDS JMK GTFS, `route_type` 3. Shared with the tram pipeline (`common.gtfs_path`). | `../brno/data/raw/gtfs/2026-09-28/gtfs.zip` |
| Pak objects | local pak128 checkout, `build/VZ-DPBrno-bus` (main b84c15c), read only | `assets/pak.json` |

## Steps

1. `01_fetch.py`: `--vehicles <date>`, `--register`, `--external <date>`.
2. `02_parse.py`: vypravenost (with traction) and register, plus the external vehicles, keyed by registration.
3. `propose.py` (not in `run.py`): a helper for writing the state.
   - The feed has no vehicle blocks and splits long workings at timing points.
   - It chains trips first-in-first-out at each stop, prints each leg's successors, and drafts circuits.
   - The `simutrans_lines` in the state were written from its output, with the manual decisions listed below.
4. `03_timetable.py --state X`: fits every entry at one rate per line, then applies turn −1 or keeps the through-stop minute.
   - One-way lines get an untimed far end (`empty_return`).
   - Each line is sized with `circuit_need`. Minute subsets get their own copies of the trips, and a round trip that waits longer than the line's interval (at least 30 min) is skipped.
5. `04_fleet.py --state X`: picks the afternoon bus per kurz and shares record lines out between their Simutrans lines by need. Shortfalls are listed.
6. `05_render.py --state X`: writes the HTML.

## Decisions

- **Day:** vehicles from Fri 25 Sep, network from 29 Sep (unchanged), as on the tram and trolleybus sheets.
- **Stop types:** every turning point gets turn −1. A timing point the bus passes without turning keeps the real minute. An entry counts as a turn when the previous leg came from the stop this one goes to. Force either with `through` / `turn` in the state.
- **Circuits and splits (from `propose.py`):**
  - **40** runs as one circuit: Tovární → Úzká → Tuřany → Úzká → Tovární.
  - **41** splits into three lines: 41V (Ivanovice ↔ Vranov) and 41L (Ivanovice ↔ Lelekovice), each hourly, told apart by minute (`mod 60`), and 41M, the Královo Pole – Mácova shuttle.
  - **49** splits into two separate circuits: 49M (Hlavní nádraží – Modřice) and 49P (Mariánské náměstí – Přízřenice).
  - **57 + 66** splits into three lines:
    - 57L, the Lesná loop, with the number changing at Halasovo náměstí and Poliklinika Lesná;
    - 57U, Haškova – Útěchov;
    - 57V, Maloměřický most – Vranov.
  - **58** splits into 58Z (Židenice) and 58N (Novolíšeňská).
  - **68** gets its Myslivna branch as 68M.
  - **72** splits into 72L (Lesná) and 72S (Areál Slatina).
  - **77** splits into three lines: 77S (Slatinka), 77L (Letiště), and 77A, the one-way Areál Slatina → Úzká peak line.
  - **78** splits into 78N (Novolíšeňská – Areál Slatina) and 78M (Židenice – Modřice).
- **One-way peak lines:** E50 (Kamechy → Areál Slatina → Říčanská), E75 and 77A. The far end has no timetable, and the empty run back is estimated from the reverse-direction timetable (E50: 20 min, a guess).
- **Not modelled:** 72 Technologický park → Královo Pole, nádraží. It starts at 16:48, when 72 stops serving Lesná, so it is the post-peak form of the line.
- **Fit (after the Prague trolleybus review, 29 Sep):**
  - A Simutrans line's rate is the number of real 16:00–16:59 departures that most entries share (on a tie the lower).
  - Every entry must reproduce the whole 16:00 hour. The fit tries the shared core, then the 16:00 hour, then the 16:xx minutes repeated hourly.
  - Where an end runs more buses than the line's rate (77L Letiště), the sheet says partial and lists the real minutes not modelled.
  - E50 turns at Areál Slatina (`turn`).
- **Hand-set rows (method check of 25 Oct 2026, `pipeline/brno/method-check-2026-10-25.md`), in `fit.overrides` (key `<line id>|<line>|<from>|<to>`):**
  - **48** every 30 at both ends (Úzká :13, Prace, točna :04). Every other hour the :43 / :34 trip starts or ends two stops further at Prace, Mohyla míru; an override's `passing` lists those departures (minutes after midnight) so they count for the match, not for sizing. 48 has `period: 60` so `circuit_need` closes its 90-min round (the real 17:43 runs on to Mohyla míru).
  - **72L** at 4 an hour (`rate: 4`; Lesná :15 :25, Technologický park :08 :18): the Lesná section runs 4 an hour until about 17:00; the 16:48 slot is the bus that runs to Královo Pole instead.
  - **75** at 4 an hour (`rate: 4`; Tomkovo náměstí :01, Slatina :14): its every-15 peak form, which needs the same 4 buses.
  - A hand-set row that reproduces its first–last stretch exactly is shown as "partial, exact <span>" (`stretch` in timetable.json).
- **Need = max(circuit need, on the road)** (the Prague/Ostrava bus rule, 29 Sep): the most trips of a record group holding a bus at once in 16:00–16:59, each until arrival + min(3, the terminus's shortest turnaround). The extra goes to the main line. Only 75 rises (3 → 4, 7 out). On the trolleybus sheet the on-road count never exceeds the cycle need, so nothing changes there.
- **Swaps:** 52/28 and 67/7 keep the bus from before the swap, because the replacement worked another kurz in the afternoon (`fleet.keep_before`).
- **Unrecorded lines and their kurzy:** bmhd.cz files several lines under other line numbers. The sources are the IDS JMK timetable PDFs ("jede jako linka …"), jrbrno.cz joint timetables and trip codes, and bmhd.cz.
  - 54 runs on 52 kurzy (joint 52 + 54 timetable).
  - E50 runs on 50 kurzy 21–32.
  - 55 runs on 58 kurzy ("jede jako linka 58").
  - 66 runs on 57 kurzy (57/66 number change at Halasovo náměstí and Poliklinika Lesná).
  - 70 runs on 42 kurzy (joint 42 + 70 timetable).
  - E56 has its own kurzy, filed as **56** (`01_fetch.py` fetches line 56).
  - Inferred from jrbrno.cz alone, which still carries the winter 2025/26 data: 46 on 57 kurzy, and afternoon E75 on 58 kurzy.
- **Line 63** starts on 1 Oct 2026, so it is not in the 29 Sep network (`not_peak`). The service day is therefore Tue 29 Sep itself (`service_date` 20260929), not a later Friday.
- **x75** is the long-term Fryčajova closure (1 Nov 2025 – 31 Oct 2027), modelled as it runs.
- **Kurz allocation:** the records never name a branch. Kurzy of one record line are shared out by timetable need (a choice), and the record line's own main line takes the rest (its surplus is then marked not needed, see Spares). Pooled lines take their need from the highest kurz numbers.
- **Spares (user, 29 Sep):** where more vehicles were logged than a Simutrans line needs, exactly the need stays counted and the rest is marked "not needed" (`common.mark_spares` in brno-trolleybus): one of every vehicle type of the line is kept first (most frequent type first; a substitute bus on a trolleybus line is no type and goes first), then afternoon-only kurzy and the highest kurz numbers are dropped first. Not-needed vehicles are dimmed at the bottom of their card and left out of all counts, the depots and the pak totals. This replaces the earlier "operator's slack" rule.

## How to update

1. New timetable: refresh the GTFS in `../brno`, then copy the state and set `gtfs_date` and `service_date`.
   - Run `propose.py` on the lines that changed, and update `simutrans_lines`.
   - Run `03_timetable.py` and check the rates, spans and `not modelled` list.
2. New vehicles: `01_fetch.py --vehicles <Friday> --register --external <Friday>`. Set the dates and re-check `keep_before` and the shortfalls.
3. `python run.py --state <new>`, then re-publish.
   If `04_fleet.py` reports a shortfall, design the missing vehicles by the user's roster rule (pipeline/README.md, "Roster coverage and spares"; Prague bus 04_courses.py): take the line's history roster, first one free car of each type the used cars lack, then fill by recency. Show the leftover free history cars as "not needed" rows. On 29 Sep no Brno line was short, so no vehicles were designed.
4. **BDS-BUS pak objects:** built and installed by the pak session (VZ-Brno-bus.pak, main fb42eb7, 29 Sep); names in `assets/pak.json` and `data/derived/2026-09-29/vz_installed_objects.txt`.

## State of 15 Dec 2026 (per-kraj page "Brno: buses", 18 Dec 2026; redone after the independent review the same evening)

```
cd pipeline/brno-bus/scripts
python3 new_state_2026_12_15.py              # states/2026-12-15.json from the 29 Sep state (also reads the 28 Sep feed's vehicle blocks)
python3 01c_feed_gtfs.py --state 2026-12-15  # trips of 15 Dec: data/raw/gtfs/feed-2026-12-15/gtfs.zip, data/derived/2026-12-15/feed_vs_jdf.json
python3 run.py --state 2026-12-15            # 02-05; the render goes to data/derived/2026-12-15/ (not published itself)
python3 check_feed_2026_12_18.py --state 2026-12-15   # self-check against the 18 Dec data: no line may move
cd ../../kraj; python3 -I brno_bus_stops.py; python3 -I brno_bus_coaches.py; python3 brno_bus_spec.py; python3 build.py brno-bus; python3 check.py brno-bus; python3 brno_bus_check.py
```

- **Timetable:** the IDS JMK data of 18 Dec (`brno/data/raw/gtfs/2026-12-18`: stop_times and api.txt, no trips.txt), its term-time workday copy
  (trip_id 36000-41999, DPMB workday numbers 100-399 / 1000-3999; a trip the group lacks because it also runs on other days is taken from its
  other copy). The CIS JŘ export of 11 Dec has no DPMB bus version for 15 Dec (all end 12 Dec); against DPMB's version of 10 Dec the group
  differs only on 41 (1-4 min earlier), 62 (gone) and 63 (a minute earlier), and it holds BDS-BUS 48 / 74's version of 13 Dec. Lines taken by
  trip number (`feed.by_number`): the bus trips of trolleybus 33 (licence 738033), 73, 211, and the 611 / 610 trips 73 runs on into.
  `01b_jdf_gtfs.py` (the JDF route of the first version) stays for reference.
- **Turns:** at least 2 min (state `min_turn`), except where the bus goes round a loop past the stop or the 28 Sep vehicle blocks show the real
  0-1 min turn (`short_turn_ok`, read by `new_state_2026_12_15.py`).
- **Joins:** through buses (28 Sep blocks, trips the same on 15 Dec), one line each. Where the bus runs straight on, the number-change stop is
  untimed (entry `{"untimed": true}`): 42 + 70, 58 + 78 (Novolíšeňská), 57 + 66 (Halasovo náměstí, Poliklinika Lesná), 73 + 611 (Sokolnice, 2 min),
  75 + 78 (Areál Slatina, 14:03 / 14:16). Where it waits, the stop is timed like a terminus at its real minute: 73 + 610 at Sokolnice (in 15:47, out
  15:56, every 480, Offset 416). Switching joins one line only
  where fewer buses, counted at the 2-min turn on the repeating peak (period 60): 55 + 58 joined (6 against 3 + 4); 52 + 54 (13 = 10 + 3),
  46 + 57 / 66 (8 against 4 + 3) and 78 + 58 (10 = 7 + 3) apart.
- **41** redesigned (from 13 Dec the Ivanovice buses arrive at Královo Pole after the Vranov / Lelekovice ones leave): 41I Ivanovice -
  Královo Pole - Mácova (4 buses against 3 + 2) and 41V Vranov / Lelekovice in turn (3 against 2 + 2). **62** has left the network.
- **47, 49P, 77L** typed in their busiest form (state `hour`, the anchor rule). **48M**, **63**, **33B** (bus trips of 33, one way), **211**.
- **302, 303:** designed on Brno-venkov with all operators' trips; pointer cards here. Their December DPMB buses 7539 and 2676 leave
  x75 and E50 (`fleet.give_away`); x75 and 78M get designed buses (7536, 2015).
- **Coaches:** `kraj/brno_bus_coaches.py` (reader of praha-bus_coaches.py; one card per Brno variant of a licence; interval with the fewest
  coaches); coaches are places "to be picked" (no record of these lines in the JMK records of 1-18 Dec). **Held back from the publish of 18 Dec**
  (coordinator, after the confirming review): `kraj/brno_bus_spec.py` renders no coach card, only the section "Coaches: to come" (each coach line,
  its ends, operator and run days as the coach data gives them; why: no real coach types yet, 370 not on a Tuesday, 380 Brno → Hulín Fridays only,
  157 of the 260 slots a day with no real coach). The script and `kraj/data/brno-bus_coaches*.json` stay for the later pass.
- **After the confirming review (18 Dec):** E50's Areál Slatina entry counts only its typed :17 / :47 (`mod 30`; with `period` 30 the off-pattern
  15:02 had made a :02 / :32 slot): 150-min round, 5 buses (the fifth is 2652, 50/22, the 50 bus marked not needed before). 57L: both Haškova
  departures are loop turns (4 and 6 min stand, typed −1), Halasovo náměstí and Poliklinika Lesná untimed; the round starts at Haškova. 47 is
  anchored at 14:32 (`hour` 872), so each end's hour holds only its every-15 minutes (Staré Černovice exact 14:42–15:27; 14:30 took in the 14:31
  trip and printed a false "real 16:xx" label). 03: an untimed row runs as often as the line's timed rows in `min_run` (73+611 read "≥ 2"),
  a row of a line with its own hour carries `h0`, and 05 prints its real departures as clock times; both only in states with `min_turn`
  or `hour`, so 29 Sep rebuilds unchanged.
- **Script additions (old state rebuilds byte-identical):** 03: `untimed` (state list or entry option), entry `turn` / `min_turn`, sl `need`,
  sl `hour`, `min_turn` + `short_turn_ok`, the on-the-road count leaves out legs typed in another record group; 04: `take`, `give_away`,
  `extra_vehicles`; 05: passenger untimed rows, `chip`, clock times for intervals over 60.

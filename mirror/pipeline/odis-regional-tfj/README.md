# ODIS Těšínsko, Třinecko, Frýdecko (regional + town buses, vypravenost sheet)

Output: `ODIS Tesinsko Trinecko Frydecko.html` in the project root, published at the URL in `config.json` → `artifact_url` (republish to the same URL). Built on 21 Oct 2026, when the owner asked: "Can we now in separate sheet do Českotěšínsko, Frýdeckomístecko (probably the names are slightly different), Třinecko and Jablunkovsko? With special sections for MHD Cesky Tesin, Frydek-Mistek and Trinec?"

This folder holds only the sheet's config and data. The scripts are the shared ones in `../odis-regional-hko/scripts/`, run with `--base odis-regional-tfj`. The method is `../bus-schedule-method.md` (v3 when built; v4 since the 25 Oct method check), the same as on the Havířovsko/Karvinsko/Orlovsko sheet; the three town networks are small towns and take the same method (as Havířov does).

## Scope

| Section | Licences | Operator | Fleet | Town pak |
|---|---|---|---|---|
| Českotěšínsko | 871xxx | Transdev Slezsko, provozovna Český Těšín | 73- | – |
| Frýdecko-Místecko | 863xxx | Transdev Slezsko, provozovna Frýdek-Místek | 33- | – |
| Frýdlantsko (added 21 Oct, owner: "do those next sheets") | 864xxx | Transdev Slezsko, provozovna Frýdek-Místek | 32- | – |
| Jablunkovsko–Třinecko (one contract area) | 861xxx | Transdev Slezsko, provozovna Jablunkov | 74- | – |
| MHD Český Těšín | 875xxx | ARRIVA autobusy (IČO 25945408), Třinec garage | no prefix | VZ-MHDCeskyTesin-bus |
| MHD Frýdek-Místek | 865xxx | Transdev Slezsko, provozovna Frýdek-Místek | – | VZ-MHDFrydekMistek-bus |
| MHD Třinec | 866xxx | ARRIVA autobusy, Třinec garage | 71- / plates | VZ-MHDTrinec-bus |

- 101 ODIS numbers. 80 are modelled as 98 Simutrans lines, 142 buses (138 seen on the live map, 4 designed). Frýdlantsko adds 10 lines, 12 Simutrans lines, 15 buses.
- Elsewhere: 383 and 387 (Frýdecko licences) are on the Ostrava sheet (section All lines at Hranečník); 365 Havířov – Frýdek-Místek (863365 + 912365) is on the Havířovsko/Karvinsko/Orlovsko regional sheet. 655 Frenštát – Trojanovice (863655 + 883655) is on the Novojičínsko/Bílovecko sheet since 21 Oct (883655 holds 41 of its 45 trips). Their stops count as covered and their buses stay there.
- Not modelled (`config.unmodelled`, with the reason): the Hyundai shift lines 385, 386, 741, 740, 776; the sparse lines 352, 751, 752, 763; the town shift and midday lines 705, 710, 711, 725, 317, 319; 315 (its afternoon trips are the out half of 316's round, see below); 320 and 398 (no Tuesday trips).
- Frýdlantsko: 340 is a shift line every 480 because Ostrava, Kunčice, nádraží Kunčice has no other afternoon line; 343 Podolánky and 345 Hutě are every-480 variants for places only they serve; 348 is hourly from Frýdlant in the afternoon (3 buses, as real), its Bílá – Ostravice evening short trips have no line of their own; 341, 347 run one bus on the real round (341: Frýdlant 16:34 / Janovice 17:00; 347: out :30, back :57).

## Sources

As the HKO sheet: CIS JŘ JDF of 20 Oct 2026 and the ODIS live map poll of Tue 20 Oct 2026 (both stored by the Havířov/Karviná/Orlová pipeline), the Transdev Slezsko register (`fleet.json`). New here:

- **ARRIVA's buses** are not in that register. `01b_plates.py` (on when `config.plate_lookup` is true) looks each unknown plate up on seznam-autobusu.cz and stores `data/raw/2026-10-20/plates.json`. Plates looked up once are kept, found or not (`--refresh` asks again for the ones not found). TESIN 001 and TESIN 004 (vanity plates) are in the register number first, "001 TESIN" / "004 TESIN" (Scania Citywide LF 10,9M, 2018, MHD Český Těšín white-yellow); since 22 Oct the lookup tries that spelling, and the old `plate_guess` is gone.
- **980 and 985's Z-Group trips (22 Oct):** both lines also hold licences of Z-Group's Novojičínsko Východ area (883980, 883985: Ostrava – Frenštát short trips). `jdf.extra_lics` reads them into this sheet's lines, and `live.carriers` includes Z-Group so their buses are seen (63-1005, 63-1011 on 985; 63-1308 on 980, looked up by plate). This sheet comes before Novojičínsko in the bus precedence, so those three buses are here and the Novojičínsko sheet refilled its lines from its own spare buses.
- **pak128**: `config.pak.packages` lists the four installed packages read for objects; `config.pak.rules` picks the object per bus (first match of area kind, type, paint; `~` = stand-in, listed in `pak_request.md`). A regional bus with the kraj logo on a town line keeps its VZ-ODIS-bus object.

## Decisions (21 Oct 2026)

- **Network state:** the diversion timetables that run to 12 Dec (770, 786, 787, 315, 316, 704, 716, 721, 722) are modelled as they run. 731's diversion (28 Aug – 30 Nov, the Stonava mines works, as 582 on the HKO sheet) is short, so `regular_not_diversion` keeps the regular route.
- **Variants without a stop of their own come off** (Step 8): 731's shift trips to Karviná, Důl Darkov and 783's trips via the Hraniční přechod (783 Ski areál serves those stops), and the whole of 740.
- **Shortest-round pairing** (both ends of an auto-fitted two-terminal line): at most a few minutes on frequent lines, a third of the interval on sparse ones, so one bus can work both ends. Since 21 Oct the minimum wait at an end is the real timetable's own turn where that is under 3 min, so a slot is no longer moved off a timetable that turns in 1 min (738 at Svibice; 303 Hodoňovice; 304). Moves are written on the card.
- **Hand-set after review** (`authoring/tfj_spec.py`):
  - 301 every 30 with two slots, :03 and :13, at both ends (four an hour, uneven).
  - 302 Tesco: the trunk trips that run on from Riviéra to Tesco at the shift changes are a Riviéra – Tesco shuttle every 480 (13:41, 14:11, 14:41; back 13:52, 14:22, 14:52), so the every-30 trunk is not doubled.
  - 316: one bus goes out as 315 (via Chlebovice) and back as 316 (via Zelinkovice); the Simutrans line 316 is that round, every 90, using both lines' trips. 316 Riviéra is hourly at the peak (:21 / :12).
  - 773 and 771 Hluchová: every 480 on their afternoon trips (773 timed at Nýdek, náměstí 12:33 with a knot).
  - 782 (Návsí – Radvanov – Jablunkov), 721 Mosty and 358 Steel: manual every 480 / 60 rounds from the real trips.
  - 985 (22 Oct, with the 883985 trips): the Frenštát short trips are an afternoon burst out of Ostrava every 30, 14:33 – 16:03. 985 = the two in-then-out rounds the live map shows (Frenštát 12:47 → Ostrava 14:33 out, 32-1002; Frenštát 14:42 → Ostrava 16:03 out, 63-1011), every 480; 985B = Ostrava 15:03 and 15:33 out only with an empty return (33-1015; 63-1005, which came in on 980 at 14:17), as 543B on the HKO sheet. Both legs `notvia` Rožnov, whose trips are 985 Rožnov's (unchanged).
- **Owner checks** on the page: 731 regular route; the 302 Tesco shuttle; 706 as two branch lines (as until 15:00) rather than the later combined trip; 985 as the burst (985 + 985B) rather than the old two-way every 90. Since 25 Oct also the cheaper option of every line that now needs a bus more (770, 738, 722, 702, 703, 708, 716, 301, 314), 358 listed with 358 Steel, and 980's passing every-120 row against the kept every 30. The 784 check (:19 instead of :25) is gone: 784 is exact at two buses.

## Method check, 25 Oct 2026 (bus schedule method v4)

After the Hlučínsko hand check the owner asked for every sheet to be checked at that level ("that's the point of you doing it, so you'll not produce incorrect results"). The Step 4 audit failed 88 of this sheet's 184 timed legs (scripted `at: 'auto'` rows and some hand rows). Every failing line was set by hand in `authoring/tfj_spec.py`, both directions together, with one rule for all lines. The rule, and per line the reading, the candidates tested, the typed values with their real times, the knots, the off-pattern trips and the need, are in `method-check-2026-10-25.md`. In short:
- each direction passes Step 4 and keeps the real 13:00–18:00 rate (lower bound);
- need is at most the published one where a passing option exists, then exactness, then the fewest typed values;
- variant trips come off the main rows (`via` / `notvia`);
- hand anchors only with a reason (302, 303, 343, 345, 708, 715; 316 has its own window);
- shift lines are every 480 (703, 358, 308 Mitrovice).

Now 180 of 184 legs pass. The four left are 980's out row (approximate on purpose) and 732, 745, 750 one direction each, FEWER by design (the extras are buses going on to other lines). Need is 143 → 150, and each +1 has its cheaper option on the owner checks. The in-game change list is at the end of the method-check file.

## Branch check, 25 Oct 2026 (after Opavsko 292)

Every leg read at a midpoint was checked for trips that end or start off its path (`../audit/branch-check-2026-10-25.md`):
- **314:** the town end is Frýdek, Revoluční, not the station (three of the four slots were Revoluční trips): Revoluční
  Offset 85, Also at 116 (real 14:26, 14:57); Janovice Offset 34, Also at 71 (real 14:12, 15:35); still 2 buses.
- **340:** the way out runs via Kunčice (as the 14:12 runs) and on via Baška – Janovice – Pržno (as the 22:05), not via
  Hrabůvka: the line is modelled for Ostrava, Kunčice, nádraží Kunčice, which the old way out skipped.
- 732's Havířov, Podlesí, Těšínská branch is listed, not modelled (its stops are on the Havířov town lines): owner's choice.
- The shared `04_roster` now keeps the published bus with the closest evidence where a line needs fewer: 732 keeps 73-0013,
  73-0031 goes to 735 in place of a designed bus, 783 keeps 74-1102. 724 stays one bus short in the held schedule.

## Roster

As the HKO sheet, plus:
- other sheets: the town sheet, the Ostrava cards and the HKO regional sheet's roster (one bus, one sheet; 162 plates);
- `designed_same_area`: a designed bus is first one that ran the same area's lines that day (ARRIVA's town buses have no fleet-number prefix to pick by); then the area fleet by `areas[].near` prefixes.

## Authoring and review tools (`authoring/`)

- `tfj_spec.py` writes `config.lines` (the line specs and notes from `tfj_notes.py`); it keeps the unmodelled reasons. `tfj_config.py` writes everything else (pak rules, texts, areas, network state, owner checks, reasons). Both are idempotent: rerun them after editing, then the pipeline.
- `dump.py [L,...]` and `review.py L,...` print each Simutrans line's slots, joint moves, fits and the afternoon/whole-day real departures, for the hand review.

## How to update

1. A new poll day: the Havířov/Karviná/Orlová poller must run 13:00–19:30 (whole region). Point `snapshot`, `vehicle_day`, labels, `jdf.zip`, `live.dir` at it (in `authoring/tfj_config.py` if you rebuild the config, else in `config.json`).
2. Re-check the diversions (`data/derived/versions.json`) and the network state.
3. From `../odis-regional-hko/scripts`: `python -X utf8 run.py --base odis-regional-tfj`.
4. Review the To check list and each changed line with `authoring/dump.py`; adjust `authoring/tfj_spec.py`, rerun it and the pipeline.
5. Run the HKO sheet first when both change: this sheet excludes its buses.
6. Republish to `artifact_url`.

## 15 Dec 2026 state (per-kraj pages; redesigned 22 Dec 2026)

`states/2026-12-15/` holds every line of the pages Frýdek-Místek, Třinec and Frýdecko · Těšínsko on the CIS JŘ export of 11 Dec 2026 (`../cr-plan/data/raw/jdf/2026-12-11`).
Edit `authoring/lines_2026_12_22.py` (the Simutrans lines) and `authoring/notes_2026_12_22.py` (card texts, lines left out, one-way stops, through buses), then from `..`:

1. `python3 -X utf8 kraj/tfj_build.py --lines`: the state's config, joined trips and live file (`authoring/new_state_2026_12_15.py`, `authoring/through_trips.py`), the schedule
   (`05_schedule.py --base`) and the stop lists (`kraj/tfj_stops.py`). After a new timetable run the whole `run.py --base odis-regional-tfj/states/2026-12-15` of `odis-regional-hko/scripts` first.
2. `python3 -I registers/MSK/roster.py <date>`: the buses of the whole kraj, one bus on one line (page key `tfj`). Needed whenever a line or its number of buses changed.
3. `python3 -X utf8 kraj/tfj_build.py`: the state's own page (`authoring/msk_buses.py`, `06_render.py`), the three pages, `kraj/check.py` and `kraj/tfj_check.py` (the real check: values, buses,
   stops, real trips against slots). This alone after a new roster.json; the newest `registers/MSK/<date>/` that has one is read.

Buses and pak objects: `kraj/tfj_buses.py` (`kraj/data/pak_MSK.json` first, then its own short list, then the rules in the state's config).
Both states write `ODIS Tesinsko Trinecko Frydecko.html`: run the 20 Oct state (`--base odis-regional-tfj`) first if you need it, the 15 Dec state last.
Reasons and counts per line: `method-check-2026-12-22.md` (`method-check-2026-12-15.md` is the 12 Dec draft, replaced).
On these pages: 355, 383 and 387 (383 and 387 keep their register place on the Ostrava bus sheet); not on them: 365 (Karvinsko), 371 and 662 (Novojičínsko).

### Version 5, 28 Dec 2026 (thin places)
- **787** by Košařiska, Milíř both ways: out put together from two real trips (12:35 to Milíkov, pila, then the 15:40), so that Třinec, Lyžbice, škola stays; back the road of the real 20:30, 55 minutes. **787 Košařiska** moved from :49 / :23 to :14 / :38, or it had followed 787 to Milíř five minutes behind all day.
- **985 Rožnov** out by Paskov and Sviadnov, the road of the 12:20. **783 Návsí** by the Ski areál both ways (4 of 14 real buses out and 3 of 12 back do).
- Run `kraj/tfj_build.py` from a real copy of the pipeline, never through linked folders: `05_schedule.py` finds its base from its own real path.

# Pelhřimov: MHD and VDV lines (vypravenost sheet)

Output: `MHD Pelhrimov.html` in the project root, published on the site (no artifact). Built on 23 Nov 2026 at the owner's
request: "create MHD Pelhřimov sheet with 250 VDV line extra"; the same evening widened to every VDV line serving Pelhřimov ("could we
model the other pelhřimov lines, please try to figure it out"). Small-town network + regional lines, so the whole sheet uses the bus
schedule method (`../bus-schedule-method.md`, v4).

## Scope

- **MHD Pelhřimov**: licences 355001–355004 (lines 1–4), ICOM transport a.s., provozovna Pelhřimov (JDF line type A, town).
  `config.jdf.line_numbers` maps them to 1–4 (the shared `02_timetable.py` would otherwise number them 001–004).
- **VDV lines**: every regional licence of ČSAD AUTOBUSY České Budějovice a.s. (IČO 26060451; VDV contract areas Humpolecko
  357xxx and Pelhřimovsko 358xxx) with a stop in Pelhřimov, plus its Jindřichův Hradec line 340905 (Jihočeský licence, numbered
  905 here): 250, 259, 280, 281, 290, 300, 301, 302, 305, 320, 321, 324, 325, 326, 905, 925. Read into one area `vdv` through
  `config.jdf.extra_lics` (the area's own prefix matches nothing), so the other 357/358 lines (Pacov, Kamenice, Počátky locals)
  stay out. Not here: 358401 (PID 401, on the PID Benešovsko sheet) and the other long-distance line to Praha, 350804.
- **ICOM 350410** (Počátky – Pelhřimov – Praha, Roztyly; from version 5, owner's request 30 Nov 2026): its own area `icom`, read
  through `config.jdf.extra_lics` and numbered 350410 (`config.jdf.line_numbers`). Designed in `authoring/set_longdistance.py`.
- Line designs: `authoring/set_vdv_lines.py` (VDV), `authoring/set_longdistance.py` (350410) and `config.json` (MHD); texts and pak
  rules: `authoring/set_texts.py` (run it before `set_longdistance.py`).

## Sources

| What | Where | Notes |
|---|---|---|
| Timetable | CIS JŘ bus JDF export of 23 Nov 2026, `data/raw/jdf/2026-11-23/JDF.zip` | Every version ends 12 Dec 2026 (JR2027 not yet in the export). MHD 3 and 4 have a diversion version 1 Oct – 30 Nov (same stops, some departures 1 min later): the regular version is modelled (`regular_not_diversion`). |
| Live vehicles | VDV live map `https://mapavdv.kr-vysocina.cz/` (Kraj Vysočina): `GET Ajax/GetPoints` (every vehicle: id, position, licence, final stop, delay; JSON, no key) and `GET Ajax/OpenInfoWindow?id=<id>` (HTML: "Linka / spoj 355003 / 16", "Číslo vozidla 3-4515") | No history: poll on the vehicle day. `scripts/01_live_poll.py` keeps every GetPoints answer (gzip) and the info window of every point on the sheet's licences. A ČSAD bus shows twice, once with its VDV number (64-10021) and once with its plate (7J84832), at the same place on the same trip: `01_live.py` pairs them. The ICOM town buses showed only the VDV number (3-4515) on 23 Nov. |
| Fleet register | seznam-autobusu.cz lists `seznam?iddopravce=602` (ICOM transport) and `232` (ČSAD AUTOBUSY ČB), read in the owner's Chrome on 23 Nov 2026 → `data/raw/register/2026-11-23/browser_read.json` | Scripts get HTTP 429 there (see `kb/sources.md`). Kept: the Pelhřimov depot of ICOM (39 buses; the four "MHD Pelhřimov" ones are Isuzu Novociti Life, blue with a white fade) and the Pelhřimov and Humpolec depots of ČSAD ČB (Iveco Crossway LE LINE 10,8M / 12M / 14,5M in VDV paint). Neither operator has fleet numbers in the register; the join is by plate. |
| Stands | IDOS departure boards (`idos.cz/vlakyautobusy/odjezdy/vysledky/?f=Pelhřimov,,aut.nádr.` and the MHD board `idos.cz/pelhrimov/odjezdy/...`), Mon 30 Nov, Sat 5 Dec, Sun 6 Dec 2026, read on 29 Nov → `data/raw/idos/2026-11-29/` (with the OSM geometry of the station) | The JDF export has no stand numbers (its stand field is empty in all 40 timetables). Each record carries `sStand`. |
| pak128 | `C:/Users/vojte/Developer/simutrans-custom-czech-pak128`, `build/VZ-VDV-bus`, `build/VZ-MHDPelhrimov-bus` | Crossway LE LINE 10,8M and 14,5M exist in VDV paint. The 12M in VDV paint and the Novociti Life in ICOM blue were drawn by the art session simutrans-122-0-c1 on 23 Nov 2026 (owner: "ask the art session, I saw you doing the nearest match"), pakset main 03e77e8, installed in pak128.cs. New types after a poll go there with plates and photo links. |

## Steps (`python -X utf8 scripts/run.py`)

Sheet-local: `01_live.py` (poll → `data/raw/<snapshot>/live_compact.json`, keyed by VDV vehicle number), `01c_fleet.py`
(register → `data/derived/fleet.json`, same keys), `06_render.py` (a copy of the HKO renderer with the VDV wording; presentation
only). The schedule, roster and coverage steps are the ODIS regional ones run unchanged with `--base pelhrimov`
(`odis-regional-hko/scripts`: `02_timetable`, `03_read`, `05_schedule`, `04_roster`). Hand-set texts, notes and pak rules:
`authoring/set_texts.py` (rerun after editing). The poller runs on its own:

`Start-Process python -ArgumentList '-X','utf8','01_live_poll.py','<end, e.g. 2026-11-24T20:00>' -WorkingDirectory <scripts> -WindowStyle Hidden -RedirectStandardOutput ..\data\raw\live\poll_<date>.log`
with `keep_awake.py <end>` beside it.

## Decisions (23 Nov 2026)

- **Line 1**: one Simutrans circuit every 120 following the real afternoon bus (silo 14:40 → Táborská, 15:30 → silo, 15:45 →
  Starý Pelhřimov, 16:15 → silo), exact on all four; 1 bus where separate Táborská and Starý Pelhřimov lines need 2. The
  14:00–14:45 shift extras and the short Táborská – bus station trips are off the pattern (no repeating minute).
- **Line 3**: a loop from the bus station run both ways; each way its own Simutrans line. First designed as one line every 60
  alternating the ways (:15 / :45), which failed Step 4; the passing patterns are used: via the railway station every 180 at
  16:15 / 16:50, via Pod Floriánem every 240 at 15:45 / 16:57. Paths: via Křemešnická and via Skrýšov, so every stop is on a line.
- **Lines 2 and 4** (owner: "i meant the mhd lines 2 and 4", 23 Nov 2026): modelled although their stops are on 1 and 3. 2 every
  240 (silo 14:15 → Táborská via the hospital, Táborská 14:45 → bus station), 4 one shift circuit every 480 (bus station 14:31 →
  silo, silo 14:40 → Osvobození I, Osvobození I 15:04 → bus station); one bus each, all slots exact.
- **250**: hourly, Pelhřimov :43 / Havlíčkův Brod :12, 3 buses. **250 Humpolec** (short trips to Humpolec, Poliklinika) is an
  outstation line at its inbound rate, every 240 (13:18 / 17:18 out, 14:07 / 18:07 back); it runs via Kojčice, Vadčice,
  Dehtáře and Velký Rybník, obec, village stops only detour trips serve (every place served).
- **The other VDV lines** (each line's reading is on its card and in `authoring/set_vdv_lines.py`): 300 split at Pelhřimov (Jihlava
  side hourly, Pacov side hourly; not every bus runs through Pacov → Jihlava); 925 as three Ex4 lines meeting at Počátky (Pelhřimov
  hourly; Stojčín and Popelín every 120); 280 and 281 as destination variants; 259 Mysletín, 321 Jankov, 302 and 905 Nová Včelnice
  are lines for places only they serve; 301, 320, 290, 258, 305, 324 every 120; 325 every 60 at its inbound rate; 326 every 480.
- Need 46 (MHD 5, VDV 41). Coverage: 332 afternoon stops, 331 on a line; Vyskytná, rozcestí is an exception (roadside stop of a
  covered village). Audits: `method-check-2026-11-23.md`.

## Bus station (29 Nov 2026)

Owner: "research Pelhřimov autobusové nádraží - what is the platform layout and which line departs from which?", then the station drawn "as compact as possible" and "looks like the pelhřimov autobusove nadrazi", "you are free to design fork changes ... design for the best", waiting bays "2 is a must", and option C ("if bus is in stand, it waits and other go around it").

- Real station: two roofed islands (terracotta canopy tops on blue steel), ICOM building on the west, stands 1–12, 14–18 and V (set-down); stands per line from IDOS.
- Game: **stand bays**, a fork feature built for it (engine e68afcf: 170ba39 stand bays, e169a1d set-down fix, pull-out past a standing bus). A bus loads parked in a bay beside its lane, the buses behind pass, and it pulls out when its way is clear. 2 lanes × 7 tiles plus the building (pak `VZ-BusStations-road`, ICOM1 objects).
- A stand bay takes a bus arriving in its own direction, so the bays follow the side each line comes from (south: 281, 290, 321, 324, 325, 905, 925 on lane A's east kerb; north: the rest on lane A's west kerb and lane B). The real stand numbers are kept; their order is not the real station's. Lane B is one-way on every tile.
- Shared stands 4, 2, 9 and 10 wait first in a lane B waiting bay (Hold ending 10 min before departure); every other line waits at its own stand. No V. Town lines 1–4 pass both ways: the other way they take the free bay on the other kerb of their tile or load in the lane.
- Checked in the engine session's harness with the real lines, sides and minutes (variant K): 49 of 50 departures 13:00–16:00 within 1 min, 0 wrong bays.
- `authoring/set_station.py` writes `config.json → bus_station`; `06_render.py` puts the stand on each card and the station section on the page. The renderer now writes the page and pak_request.md with CRLF and falls back to the Mac pak checkout, so a Mac rebuild changes nothing else.

## Lines by stand (1 Dec 2026, version 8)

Owner: "can you get the table (only the table) of pelhřimov AN to Pelhřimov sheet and also prepare the same for Pacov? No need for layout".

- `authoring/set_stand_tables.py` writes `config.json → stand_tables`; `06_render.py` shows them as "Lines by stand" after the bus station section (nav link "Stands").
- Pelhřimov: the "Lines by stand" table of the bus station plan page (29 Nov), copied as it is.
- Pacov, aut. nádr.: `scripts/01d_idos.py "Pacov,,aut.nádr." pacov 2026-12-07 2026-12-05 2026-12-06` → `data/raw/idos/2026-12-01/pacov_{mon,sat,sun}.json`
  (plain curl, pages through the day). Stands 1–5 and 8. The Towards texts are by hand; the counts are counted from the raw boards and every
  departure must fall in a row. Only 300 of the Pacov lines is on this sheet; 865 is the Pacov town shuttle (railway station – Jetřichovská).
- No layout for Pacov (owner). No line or timetable value changed.

## 350410 (30 Nov 2026, version 5)

- JDF version of 1 Jul 2026: on workdays four trips, all from and to Pelhřimov (5:55 and 13:05 to Praha, Roztyly; 8:15 and 16:10
  back, 90 min); Počátky only on Sundays. IDOS Monday board: 5:55 and 13:05 from stand 16.
- One bus, every 480 at the afternoon pair (13:05 / 16:10 exact; the morning pair 50 and 5 min off). The live map shows 3-4717 on
  all four trips on 24 Nov. No stand in the bus station plan (stand 16 was left out on 29 Nov).
- Version 5 was built with steps 02–06 only, so it named no buses; version 7 reads the poll in (see Vehicles).

## Vehicles

The poller ran all of Tue 24 Nov (05:00–20:00 every minute), but versions 1–6 named no buses: the sheet had only ever been
rebuilt without `01_live.py`, so `live_compact.json` was empty (the version notes that promised buses were wrong). Version 7
(30 Nov 2026, the owner, who had built none of the buses yet) reads the poll in: 46 of 47 Simutrans buses are real buses seen on
their line.

- The map names a bus by its VDV number; 60 of 91 were paired with a plate and so with the register. The ICOM buses never show a
  plate, and some ČSAD ones did not that day. `authoring/set_buses.py` types those 31 (`config.vdv_types`, read by `01c_fleet.py`),
  with the reason on each card: the four MHD buses as the Novociti Life (ICOM has exactly four, all of that type); the 350410
  coaches as the ICOM Setra S 415 LE business; ČSAD ČB VDV numbers as the Crossway LE LINE 12M (the whole Pelhřimov and Humpolec
  register is Crossway LE LINE in VDV paint; 64-18121 is 12M by its number series, the others' length is not known); the 905 buses
  from the Jindřichův Hradec depot (Busem, not in the register read) as the pak's ČSAD ČB Busem Crossway LINE 10,8M. The four
  choices are in "To check". `config.vdv_numbers` {VDV number: plate} wins once a plate is known.
- Line 4 has no bus: the real 3-4500 runs its 14:31 run between trips of 3 via nádraží, and ICOM has four MHD buses for five
  Simutrans lines. In the game it needs a fifth Novociti Life.

## How to update

1. On a weekday, start the poller before 05:00 (or before 13:00 for the afternoon only) with `keep_awake.py`.
2. Set `snapshot`, `vehicle_day` and the labels in `config.json`; refresh the JDF into a new dated folder and point `jdf.zip` at it.
3. `python -X utf8 scripts/run.py`; check the To check list, the audits (`audit/step4_regional.py pelhrimov`, and
   `AUDIT_SHEETS=pelhrimov` for `branch_check.py`, `path_check.py`, `passing_check.py`).
4. `pnpm sync` in the repo, commit and push (the site is where it is published).

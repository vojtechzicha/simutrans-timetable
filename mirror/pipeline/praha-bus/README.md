# Praha (city buses, PID 100–299): pipeline

Output: `Prague Bus Lines Check.html` in the project root, published at https://claude.ai/artifact/BvCHHf2Wb56SsjMuQgA9ZF. Built by session simutrans-timetable-5a on 29 Sep 2026. Shared rules: `../README.md`.

The user asked for three things. First, every Prague city bus line in the save game (numbered 100100–100299), with its buses and stops, checked against the current PID timetable, filterable to the lines to fix: no vehicles, or stops that don't match. Second, all PID bus lines, not only the broken ones. Third, the same line cards as the tram and trolleybus sheets, with other operators' lines treated exactly like DPP's. Trolleybus 275 is on the trolleybus sheet and the ferries are on the tram sheet, so this sheet is buses only.

```
python scripts/run.py --state 2026-09-29            # rebuild from stored raw data (also refreshes pak_objects.json from the pak checkout)
python scripts/run.py --state <new> --fetch         # download missing timetable, registers and deployment records first
```

## Sources

| What | Where | Stored in |
|---|---|---|
| Game lines | Export from the save-game session (simutrans-122-0-58): every line named 100100–100299 with its buses, entries, halts and waypoints | `data/raw/game/<date>/lines.json` |
| Timetable | `https://data.pid.cz/PID_GTFS.zip`. Lines come from `route_sub_agencies.txt` → `route_licence_number` 100100–100299 with route_type 3 | `data/raw/gtfs/<export date>/gtfs.zip` |
| Deployment records per line and day | `https://seznam-autobusu.cz/vypravenost/pid/vypis?datum=YYYY-MM-DD&linka=N` (car ids in `/vuz/<id>/vypravenost` links) | `data/raw/vypravenost/<date>/<line>.html` |
| Fleet registers (in-service buses, 100 a page) | `https://seznam-autobusu.cz/seznam?iddopravce=<id>&trakce=autobus&prov=1&vcetneSluzebnich=1&page=N`: DPP 106, Arriva City 89, Stenbus 77, About Me 209, ČSAD Střední Čechy 398, Martin Uher 64, ČSAD Polkost 459, Vega Tour 1224, Arriva Střední Čechy 1329, Umbrella City Lines 11174, ČSAD Benešov 27 | `data/raw/register/<date>/dpp_bus_N.html`, `op_<slug>_N.html` |
| Single cars missing from the lists | `https://seznam-autobusu.cz/vuz/<id>` (Aranea cars, new DPP electric buses) | `data/raw/register/<date>/vuz_<id>.html` |
| Timetable outside PID (BusAir) | CIS JŘ bus JDF export `ftp.cisjr.cz/pub/jdf/JDF.zip`: only line 332005 (Dinarica s.r.o.), copied out of the export of 23 Nov 2026 (inner file 11476.zip) | `data/raw/jdf/<date>/332005.zip` |
| Pak objects | pak checkout `C:\Users\vojte\Developer\simutrans-custom-czech-pak128\build\VZ-DPPraha-bus`, `VZ-Praha-bus`, `VZ-Praha-water` | `assets/pak_objects.json` (with the commit) |

seznam-autobusu.cz returns 403 to plain curl, so use `common.fetch` (full browser headers) and keep 2 s between requests. Garage codes in the register: Klí Klíčov, Kač Kačerov, Řep Řepy, Hos Hostivař, Vrš Vršovice, Stře Střešovice, Mal Malešice (Arriva City; the register's own count "Praha-Malešice"), BnL Brandýs nad Labem, Kla Kladno. Stenbus's "PID" is a division, not a garage, so it stays blank. The codes are per operator (21 Nov 2026, after the owner asked what "Kos" on the IKEA bus was): `bus_types.json` `garages_by_operator` holds each operator's own codes from its depot list (`dopravce_<slug>.html`, "Pracoviště dopravce"), which win over `garages` (Kla is Klatovy at Arriva Střední Čechy). On the sheet that expanded Kos Kosmonosy, MpB Mníšek pod Brdy, Vla Vlašim and Pra Praha. A code in neither map stays as is with a hover note, and 02_register and 05_render print a warning (unmapped on 29 Sep: DPP "A Host" and "TV", Arriva Střední Čechy "Zbi", none on a card). The date-range search on the records site is a POST form that keeps its state in the session; GET parameters for it return 403, so the pipeline asks per day.

## Steps (scripts/)

| Script | Does |
|---|---|
| `00_pak_objects.py` | Lists the object names in the Prague bus and ferry packages of the pak checkout into `assets/pak_objects.json`. |
| `01_fetch_sources.py` | Fetches the GTFS and the registers. With `--cars`, also the single car pages for record ids the lists lack. |
| `01_fetch_records.py` | Fetches deployment records for every line on `vehicle_date`. It also fetches `extra_days_non_dpp` for lines not run by DPP (for the pak session) and for lines with fewer courses logged than they need. |
| `02_gtfs_lines.py` | Per line: stop patterns, the main pattern per direction, headway, runtime, the Simutrans schedule (`runfit`, core 16:00–17:00, all termini −1 min) and the buses needed. |
| `02_register.py` | Registers and car pages → `data/derived/vehicles_<date>.json`, keyed by the register's car id. |
| `03_compare.py` | Game lines against PID: stops missing, extra, in place of another, order, and misspelt names. |
| `04_courses.py` | Courses → vehicles with livery and pak object. Fills in courses from other days, then designs any still missing. |
| `05_render.py` | The page. |
| `06_pak_request.py` | What the VZ pak session needs, in `data/derived/<state>/pak_request.json`. |
| `07_halt_renames.py` | Proposed game halt renames (misspellings of the PID name), in the save-game session's TSV format. Nothing is sent. |

## Decisions (state 2026-09-29)

- **Days:**
  - The timetable is PID's export of 29 Sep, service date Wed 30 Sep.
  - Lines that changed by 2 Nov use the 2 Nov export (service date Wed 4 Nov), the rest stay on 30 Sep (state `gtfs_lines_from`;
    owner, 2 Nov 2026: "You're okay for changed lines to move to 2 Nov network, do not move vehicles in lines not affected if possible").
    Moved: 112 and 234 (new timetables 2 Nov), 240 (the Dubeč – Běchovice diversion is over), 149, 158, 166 and 167 (the 30 Sep export
    left out stops the game lines serve). 131 and 176 left: from 2 Nov their trips run as trolleybuses 51 and 53. Kept: 101 (frozen),
    133 (tram closure to 18 Dec), 161 and 312 (312's temporary Tuchoměřice diversion), 209 (Druhanická closed for now), 232 (same trips,
    only the export now calls it a trolleybus). `02_gtfs_lines.py` swaps in the listed lines' trips; their cards say "timetable of 4 November".
  - Vehicles are from Fri 25 Sep. Records from 21–24 and 29 Sep fill in lines and courses nobody logged on the 25th; the card marks them "logged <day> Sep".
  - The game export is autosave04 of 29 Sep, 17:22.
- **Buses needed:**
  - The need is the larger of two counts.
    - `cycle_need`: the main terminus pair, with a 3-min layover.
    - Buses on the road: every trip of every pattern holds a bus from departure to arrival plus the terminus layover, taking the peak count in 16:00–16:59. The layover is min(3 min, the shortest timetabled turnaround at that terminus in 15:00–18:00), as in `cycle_need`; a flat 3 min overcounted lines that turn in 0–2 min (from the Ostrava bus session, 29 Sep: total 805 → 796).
  - The first count alone misses branches and short workings. Line 191 needs 6 by round trip but 15 on the road; 139 needs 8 against 16. These lines are listed in the card's need text.
  - Where more courses are logged than needed, all are shown. The records have no times, so courses that run only in the morning peak or on school trips can't be told apart.
- **Designed buses:** courses still missing after the other days are "designed, not recorded", always with a real car. User, 29 Sep: real car numbers, and the line's whole roster.
  - Other-day fill-ins, and every designed car, must be active in the register. They must also not be out anywhere in PID on the vehicle date; `data/raw/vypravenost/<date>/overview.html` (the seznam-autobusu.cz day overview) is the check.
  - Designed cars come from the line's own history, `vypis?linka=L&since=2026-09-01`, all pages, working days preferred.
  - A line with no September record falls back to the latest 3 pages since 2025-01-01 (`history_fallback_*` in the state).
  - The picks first cover every bus type in the line's history that the logged buses lack, so each roster type is represented. They then take the newest first.
  - The free history cars left over are listed on the card, dimmed, as "not needed". They are not counted.
  - When the history has too few free cars, free active buses of the line's own types come next, then the operator's usual city-line types, then any city-sized type. The garages of the line's cars go first. Line 226 needed the last step.
  - Result on 29 Sep: 18 designed from history, 27 from the operator's fleet, 33 "not needed". Eight lines have no record at all since 2025: 186, 203, 211, 220, 226, 235, 243, 248.
- **Logged surplus (user, 29 Sep, confirmed via the Brno session):** where more courses are logged than a line needs, exactly the need stays counted. One of every type among the line's buses is kept first (most frequent type first), then the lowest course numbers. The rest are marked "not needed", dimmed at the bottom of the card, and left out of the counts, garages and pak totals. On 29 Sep that is 213 buses, so 797 are counted. This replaces the earlier "keep the operator's slack" on this sheet.
- **Game check:**
  - A game halt matches a PID stop by any of its " / " names, ignoring "Praha," and the stand letter. Abbreviations and misspellings match fuzzily (similarity ≥ 0.85) and are listed as names to fix, without counting as a difference.
  - `halt_aliases` in the state covers names PID abbreviates: VÚ Běchovice.
  - Layover stands (a name containing "odstav") are skipped.
  - The round trip is split at the PID termini and each half is compared with the best PID pattern of that direction. Circular lines are compared whole.
  - Terminus hand-over is allowed: trips end at Letiště and start at Terminál 1.
  - "To fix" means any of: no vehicles, stops that differ, a line not in PID, or a PID line with peak trips and no game line.
- **Liveries** come from the register's current paint:
  - schéma PID šedá → `pidsedocervena`
  - schéma PID červeno-bílo-modrá → `pidcervenomodrobila`
  - městské schéma červeno-bílá → `dppcervenobila` for DPP, `mestskacervenobila` for other operators
  - Veolia → `veoliacervenoseda`
  - bílá → `bila`
  - DPP červená (coach red with the gold Praha skyline, Tourismo RHD 8002) → `dppcervena`.
- CVR Fashion Arena → `fashionarena`: the one advert wrap with its own objects (Vega Tour 8420 and 8421 on line 238; user, via the pak session, 29 Sep). Stenbus 1700 turquoise with a yellow stripe → `tyrkysovozluta`.
- The IKEA line's own bus, ARRIVA STŘEDNÍ ČECHY 9501 (Mercedes-Benz Conecto LF II, "CVR IKEA"), has its own object VZ-Praha-Conecto_LF-ikea-Conecto_LF (fleet desk, pak 918a438, 5 Nov 2026). The match is on type plus paint, so ARANEA 1482 (SOR NB 12, also an IKEA wrap) keeps its normal livery.
- DPP's 90-years paint ("bílo-fialová, výroční polep 90 let trolejbusů", 5025 and 5050) has its own objects, `bilofialova` (fleet desk, pak c6f4b44, 3 Nov 2026). Owner, 3 Nov 2026: "no advert wraps", so full wraps, rear-end wraps and DPP's recruitment graphic keep the normal livery.
- Advert wraps (CVR) and liveries the pak has no slug for get no object of their own; this is the pak session's rule. They take the most common normal livery of the same operator, type and year. Failing that, `pidsedocervena` for cars from 2020 on, else the operator's older scheme.
- **Pak objects:** named by the VZ pak session's scheme (29 Sep 2026, revised the same day).
  - DPP cars: `VZ-DPPraha-<Type>-<livery>-<id>` in VZ-DPPraha-bus.
  - Every other operator: `VZ-Praha-<Type>-<livery>-<id>` in one shared package, VZ-Praha-bus. The operator is not part of the name, and operators share an object per type and livery.
  - Articulated buses are `-A` + `-B`.
  - Type tokens reuse the DPP ones for the same model (`assets/pak_requested.json`). The id differs only for the DPP SOR objects: NB_12, NB_18, BN_12.
  - A name missing from `pak_objects.json` is shown as "requested". Stand-ins from DPP or other cities are not used (user, 29 Sep).
- **Vehicle cell:** number · garage (other operators: operator · garage) / full type · length / pak core. The livery is added where the type has more than one: in the pak (its package and type token), or among the sheet's own buses (owner, 1 Nov 2026: "117 1916 BMD Neocity does not say which livery (PID new or PID old)"; the render had counted only the sheet's buses, all grey-red).

## Hand-set schedule rows (method check 25 Oct 2026)

`schedule_overrides` in the state (`02_gtfs_lines.py` applies it, `05_render.py` shows it) replaces a line's terminus rows with hand-set ones: `rows` = list of `{o, d, every, real, why}` with optional `extra` (peak trips left out of the model, HH:MM) and `approx` (no exact run shown). The script works out each row's exact run and its largest deviation in 15:00–17:59 from the trips. Write-up: `../praha/method-check-2026-10-25.md`.

- Different rates at the two ends: 107 (every 4 both ends), 110 (every 15), 122 (hourly), 143 and 157 (every 15 with 2 slots), 189 (every 6), 211 (3 an hour), 232 (every 30; the 5 peak extras have no trip back).
- More slots than departures: 176 (every 15 with 2 slots, not every 60 with 7), 187 (every 90 with 8 slots, the timetable's own 90-min repeat), 207 (every 6).
- The card's two rows were the ends of two different routes: 102 (long line and short working interworked: one circuit line), 103, 111, 139, 226 (line plus its short working), 191 (three lines); all their rows are given.
- Branches with ≥ 3 peak trips get their own rows (user, 28 Oct 2026: "The Prague buses 109 does not have VU Bechovice branch. Is it reasonable?" → "do include - and also for the other lines"): 109, 113, 120, 138, 146, 160, 174, 177, 186, 197 and 221 carry their main rows unchanged plus a row pair per branch, the values proposed in the 25 Oct write-up, interleaved as the timetable runs them. 177's Chodov – Volha is a two-bus shuttle (the trip numbers chain); the save runs it as an extension of 100177, so splitting it off is the owner's choice. 174's Luka short working has no game line. Those rows are grouped into Simutrans lines (next point).
- Each Simutrans line on its own (owner, 28 Oct 2026: "Is it truly one line as you describe? Or are those two independent lines? Look at Ostrava, that shows it."; 30 Oct: "is 109 two lines or one? I am still unsure. In Ostrava, that was so clear." and "Never change lines 100-108"). `scripts/simlines.py` groups a branch card's rows (state `simlines.auto`: 110, 109, 111, 113, 120, 138, 139, 146, 160, 174, 186, 191, 197, 221, 226; 177 is one circuit since 8 Nov, below) into Simutrans lines with the Ostrava bus lib, read-only: separate branch lines, or circuits where they save at least 1 bus. Each line is sized from its own schedule, and the card's need is their sum. The card says up front how many Simutrans lines there are, which game line each one is typed into (a game line two circuits share, 113's 100113S, is named as not needed), and their buses. Each line's rows sit under its own heading, and the buses are split over the lines in course order. `simlines.game_label` overrides the game-line text (177: game line 100177 as the save runs it, with the Volha extension). 102 and 103 are not split (`simlines.circuit` stays empty): cards 100–108 stay as published on 28 Oct. `lib.circuitize` can give two jobs the same return slot (110: Čakovice :00 and :15 both back at :35). simlines.py moves a slot claimed twice to the row's next free slot, and falls back to separate lines if the slots still don't match the rows. The waits in a line's heading are listed origin first; dict order had varied from run to run.
- From 138 up, a circuit in place of two game lines must save a bus and give something more (owner, 3 Nov 2026: "if originally it was two lines and you suggest collapsing, do it when there is bus saved and something more (closer to reality, only one additional loop, limited spaces at terminal, etc.)"). 139, 197 and 226 save 1 bus each with a 4-entry circuit (one additional loop) and keep it; the state `simlines.merge_why` text goes on the card. `simlines.separate` (138, 161) runs the branches as separate lines: 138 saved 1 bus with an 8-entry circuit; 161 + 312 saved none (7 = 4 + 3), and the owner chose on 5 Nov to split them (161 → 100161P, 312 → 100312, 100161 not needed). 186 + 396 stays one through line (owner, 5 Nov). 318 and 363 extend one game line. Lines below 138 keep the ≥ 1 bus rule.
- DPP's X lines (owner, 5 Nov 2026: "All X lines are consider bprague buses (ignore existing lines)"): state `x_lines` takes every bus route of the `gtfs_lines_from` export whose name starts with X and whose licence is 101001–101999 (DPP's replacement lines) with trips on its service date: X9, X25, X94, X95, X98, X130 on Wed 4 Nov; `x_lines.also` adds named lines whatever their licence: IKEA (owner, 5 Nov 2026: "Do include the IKEA line"; Černý Most – IKEA Černý Most – Černý Most, ARRIVA STŘEDNÍ ČECHY, licence 103116). `common.xline` and `common.lkey` say which lines these are and sort them after the rest. Their buses add no livery word to another card. Their buses come from the records of `x_lines.days` (4 and 3 Nov; 01_fetch_records fetches those days for them), not 25 Sep; they design after every other card and take no surplus course of another line, so no existing card changes. Each card is a line to build (the save is not checked; the game check leaves them out). X25 is circular (Palmovka – Libeňský most – Palmovka). Regional X lines (X384, X390, X391) and the rail replacements (XS, XR) are not included. X lines are temporary: they leave when the export drops them.
- 195 + 158 as one line (owner, 7 Nov 2026: "I see 158 uses 195 buses - design these together then", then "I meant as one line"): on 25 Sep 21 of 195's 24 logged courses go over to 158, which has no record of its own. `regional.pooled["195"] = ["158"]` puts 158's trips on the 195 card (a city line pooled like a regional one; 03_compare puts game line 100158 on that card too), `simlines.circuit["195"]` makes the four rows one circuit (Sídliště Letňany → Jesenická → Sídliště Letňany → Letňany → Sídliště Letňany, in place of 100195 + 100158): 19 buses, 143 min round. Two separate lines also need 19 (195 14 + 158 5), so the from-138 rule alone would have kept them apart; the owner chose one line. 195 reads the 2 Nov export with 158 (`gtfs_lines_from.same`; its trips are identical in both exports). `simlines.keep_buses` keeps the five buses already on 100158 (courses 18–22) first, so the only bus parked is 5162 (195/16). A card's main route now prefers its own line's pattern over a pooled one (02_gtfs_lines).
- 161 + 312 on the 26 Oct timetables (owner, 7 Nov 2026: "yes, please, model these two properly"; v23): both move to the 2 Nov export, although 161 is diverted (its Bořislavka – Letiště route ends at Přední Kopanina) and 312 runs a Tuchoměřice diversion until further notice. 161: every 30 at :10/:20 both ways (15:40 out is 312's, 16:20 back does not run). 312 now runs hourly to Tuchoměřice,škola at :00 (back :50) and hourly to Tuchoměřice,Špejchar at :30 via škola and komerční zóna (back :09); 15:30 to Lichoceves, 15:40 the short way. `simlines.groups["161"]` with `simlines.group_modes` (new in simlines.py) keeps 161 its own line (owner, 5 Nov) and lets the auto rule size 312's two variants inside game line 100312: one circuit, 3 buses (180 min round), against 2 + 2 as two lines. Same 7 buses on the same lines as v22. 312 is not on any regional sheet (Praha-západ and the PID index only link here). The PID live map of 3 Nov shows buses 4531–4541 switching between 161 and 312.
- 177 as one Simutrans line (owner, 8 Nov 2026: "Could we make 177 one simutrans line? I like it more"; v24): `simlines.circuit["177"] = [0, 2, 3, 1]` runs Poliklinika Mazurská → Chodov → Volha → Chodov → Poliklinika Mazurská in game line 100177, which the save already runs that way (the Volha extension). 24 buses (180 min round), one more than the two lines it replaces (177A 21 + 177B 2); the card says so in its game label. In real life the Chodov – Volha shuttle has two buses of its own; the row note says the model differs. 177B "a line to build" is withdrawn; course 24 (6885) is counted again.
- The X lines and IKEA (published in v22, 7 Nov 2026): seznam-autobusu.cz refuses scripted requests since 1 Nov, so the 3–4 Nov records never came; X9, X25 and X130 run on designed buses (`x_lines.buses_note` says so on the page), and IKEA on its own bus 9501 from the PID live map (`observed_buses.IKEA`). Real X-line buses are in the 3 Nov live poll (pipeline/pid-regional/data/raw/live/2026-11-03) for a later pass.
- X9, X25 and X130 on 12 m buses (owner, 21 Nov 2026: "I'm pretty sure X130 is midibus not articulated", "X25 uses standard buses, not articulated", and for X9 a screenshot of game line 100009 with "please follow if possible - if not, use yours"; v27). The designed places had fallen back to DPP's most common type, the SOR NB 18, so all 14 were articulated. The PID live map of 2–3 Nov showed only 12 m buses on all three (SOR NB 12, Iveco Streetway 12M); on X130 SOR NB 12 all weekday, a Urbino 8,9 LE midibus only on Sunday evening 1 Nov, and the owner chose "Standard, as seen". `observed_buses` entries X9, X25, X130 with `prefer_types` [SOR NB 12, Iveco Streetway 12M]:
  - X9 follows the game: the five buses of game line 100009 (4058, 3723, 3672 Kačerov; 3959, 4157 Hostivař) counted, `src_label` "in game 100009", although each is also on a 25 Sep card (134, 244, 232, 133, 207), which stays as it is: the owner picked them, so the never-on-another-card rule (for places the sheet picks) does not apply. The timetable needs 6; the sixth is designed. `x_lines.in_game` makes the game block say "built since the export" (the export predates 100009, so it is not checked).
  - X25: of the 16 buses seen in 15:00–17:59 only 3739 (Mon) and 4103 (Tue, its own `day`) are on no other card; they count, 3 designed. X130: all four weekday buses (3854, 3825, 3824, 3742) are on other cards, so 3 designed.
  - The designed picks with `prefer_types` skip buses on a PID regional roster: the rosters name DPP "Dopravní podnik hl. m. Prahy", which the guard now maps to the register's "DPP" (it had never matched a DPP bus).
- 242 and 243 (owner, 21 Nov 2026: "i have in game 242 243 connected, why don't you?"). 243 has no records of its own; every recorded day (21–29 Sep) course 1 of 242 is logged going over to 243. v28 put them on one card as two lines; then the owner asked "so on 242/243 no bus switches lines, no continuation? if yes, split the cards": on the PID live map of 2–3 Nov 1108 runs 243 all day (04:40 – about 21:00, one late 242 trip on Monday) and 1106, 1109, 1912 only 242, and no trip continues, so v29 has separate cards again. State `records_move_first["242"] = ["1"]` (04_courses) releases course 1 first when 242 has more courses than it needs, and the přejezd rule moves it to 243 in place of a designed bus (the 30 Oct pair check had missed it because not every 242 course goes over, and course 3, 1106, had been "not needed" while 243 had two designed buses). State `game_pid` (`{"100242/243": "243"}`, 03_compare) checks the save's 100242/243 (Zbraslavské náměstí – Lipence – Kazín, 243's old route) on 243's card; 100242L stays on 242's. 242: 1910, 1106; 243: 1108 and designed 1908 (2 buses: 0-min timetabled turn at Kazín, against the 2-min game minimum).
- 232 one-way trips as their own line (owner, 21 Nov 2026: "can you without me losing faith in you explain, why 232 needs 5 buses?", then "could we model the one direction trips (by returning empty)?"; v30). The card said 5 buses: `common.cycle_need` follows a bus round the main terminus pair and counts every departure from the first terminus meanwhile, and 232's five one-way peak trips Smíchovské nádraží → Na Knížecí (15:01, 15:46, 16:01, 16:31, 17:01; no trip back) made that 5, although the schedule rows left them out. The regular 232 is one bus (every 30, 10 min each way; one course, 12, on every recorded day). Now `schedule_overrides["232"]` has two row pairs and `simlines.auto` + `separate` take 232: 232A the regular line (game line 100232, 1 bus) and 232B the one-way line, every 30 at :01 (asked: "Every 30 at :01"; adds 15:31, leaves out 15:46) with an empty return row from Na Knížecí at :14 (`approx`; the owner sets up the empty run: "I know how in my fork"), 1 bus (4059), `simlines.game_label` "a new line". State `hold_from_picks` keeps 232's former designed 3670 and 3676 out of other cards' picks, so X9 and X130 keep their buses (fewest moves). Other lines whose round-trip count exceeds the buses on the road by more than the 3-min layover explains are not yet checked (189: 7 against 4).
- 235 + 236 one line, and designed types from the live map (owner, 21 Nov 2026: "why would on 235 be a 18m bus?"; v31). 235 has no records of its own, so its places fell back to DPP's most common type (SOR NB 18). The PID live map of 2–3 Nov shows 235 and 236 as one pool: each of three Solaris Urbino 8,9 LE alternates a 236 round trip (Podhoří ⇄ Zámky) and a 235 round trip (Podhoří ⇄ Nemocnice Bohnice) all day; every 236 course is logged going over to 235. Asked, "One circuit line": `regional.pooled["236"] = ["235"]`, `simlines.auto` 236, and `schedule_overrides["236"]` as one line Zámky – Podhoří – Nemocnice Bohnice timed only at the ends (rows with `match` = the first leg's trips for the fit, read by 02_gtfs_lines, and `rt` = their running time, read by simlines: 14 + 1 + 17 = 32 and 14 + 1 + 13 = 28). Timed at Podhoří the circuit needed 5 buses, because the real 1-min change of line there is below the 2-min game minimum; untimed it is the same round, 90 min, 3 buses (2040, 2032, 2031), as real life. `simlines.game_label["236"]`: one line in place of 100236 + 100235. State `fallback_types` (04_courses) puts the types the live map showed first for lines with no history (asked, "Only the clear ones"): 378 SOR BN 12 / Iveco Streetway 12M (2 × NB 18 before; now 4524, 4526), 236 Urbino 8,9 LE, 243 Dekstra LF 38 then About Me's 12 m types (About Me's two Dekstras are on 194; now 1963 SOR NB 12 for the Isuzu 1908). A moved real bus now replaces a designed one not of those types first. 220 runs MAN Lion's City L on the live map, but all nine Arriva City ones are on cards (two as 211's designed buses), so 220 is unchanged; 146 and 211 left as they are (owner). `hold_from_picks` also holds 235's former 5033 and now only keeps held buses out of picks (they are still listed as "not needed": 232 shows 3670 again).
- 235 + 236 four rows (owner, 21 Nov 2026: "why does it not have four rows like all the other combine lines? WHYY"; v33). v31 had typed the circuit as one line timed only at Zámky and Nemocnice Bohnice (two rows). Now `simlines.circuit["236"]` with four rows like every combined line; the two Podhoří departures are 1 min after the timetable (235 :24 / :54, 236 :09 / :39), because the real 1-min change there is below the 2-min game minimum (exact minutes: 150-min round, 5 buses). Round 90 min, 3 buses. The row `match` / `rt` support stays for later use.
- 220 / 211 swap (owner, 21 Nov 2026: "swap 220/221", read as 220/211, the pair named in the question; v32). On the live map 220 runs only MAN NL 323 Lion's City L and 211 runs 12 m (SOR NS 12, MAN Lion's City 12C hybrid), but 211 had designed two Lion's City L while 220 got a NS 12 and two ICN 9.5. `fallback_types` 211 and 220 now take those types: 211 9191, 9152, 9484; 220 9287, 9289 and 9015 (no third free L). `hold_from_picks` holds 9016 so 146 and BB1 keep 9017 and 8712.
- 229 + 364 + 366 (owner, 21 Nov 2026: "since the vehicles are not shared it seems, split into separate cards" → the live map shows them shared, about ten buses switching at Depo Hostivař, peak included; asked, "Check if sharing saves buses"). Sized with slot matching (lib.slot_need logic): separate 3 + 3 + 3 = 9; 364 + 366 as one circuit (364 out, 364 back, 366 out, 366 back) with 229 apart 3 + 5 = 8; all three in one 8-entry circuit 8 (Depo Hostivař's shortest timetabled turn is 3 min). Real life has at most 8 out at once in the peak. v34 (owner, 21 Nov 2026: "229 still shows three curcites? WHY I ALWAYS HAVE TO REMIND YOU to finish your work?"): 229 on its own card (`regional.pooled` no longer has 229; `schedule_overrides["229"]` its two rows), 364 + 366 one circuit on the next card (`regional.interleaved["364"] = ["229"]` for the card place, `regional.pooled["364"] = ["366"]`, `simlines.circuit["364"]`, four rows: 364 :19 / :41, 366 :49 / :12; `terminus_alias["364"]` Mukařov → Doubek). New state `regional.own_card[R]` replaces the "proložené" callouts on both cards for a line that shares the city line's buses. The přejezd rule moves 229's courses 3–7 (4519, 4521, 4511, 4525, 4512) to 364; 229 keeps 4520, 4518 and 3752 (one of every type); 4515, 4514, 4513 not needed. 8 buses against 9.
- AE, BB1 and BB2 (owner, 18 Nov 2026: "yes, add AE and similar prague bus lines"; v25): the daytime Prague city bus lines of PID's 103xxx licence block that were on no sheet (AE Hlavní nádraží – Letiště, DPP, 103120; BB1 Budějovická – Delta, ARRIVA CITY, 103123; BB2 Budějovická – Filadelfie – Budějovická, ARRIVA CITY, 103103; IKEA 103116 was already in). Night lines 9xx stay out. They go through `x_lines.also` like IKEA (2 Nov export, Wed 4 Nov), but the save already has them as 100890 [AE], 100921 [BB1] and 100922 [BB2] (regional export of 30 Oct, no buses), so `x_lines.game_lines` (licence → line) makes 03_compare check them like the city lines and 05_render shows the normal game block. `common.lkey` sorts named lines by name after the X lines (AE, BB1, IKEA).
  - AE: every 30 both ways, exact; 4 buses. Its buses are the four DPP Crossway LE CITY 14.5M the PID live map showed on AE all day on Mon 2 Nov (4605, 4606, 4608, 4609; `observed_buses.AE`), 4607 (Tue 3 Nov) not needed.
  - BB1 + BB2 one circuit (owner, 18 Nov 2026, asked one line or two: "One line (circuit)"): one ARRIVA CITY bus switches between the shuttles all day on the live map (9043 Mon, 9016 Tue). `regional.pooled["BB1"] = ["BB2"]` (a city line pooled like 158) and `simlines.circuit["BB1"]` make Budějovická → Delta → Budějovická → Filadelfie → Budějovická in 100921 (100922 not needed). Both run every 7 min from about 15:45; 7 does not divide 1440, so every 48 with 7 slots, the three slot sets chosen together so each bus makes its next slot: 3 buses on a 21 min round, as the timetable; separately fitted rows needed 4, two lines 5–6. Approximate (within 1 min after 15:45, up to 3 min off the 10-min trips before); the simpler every 15 with 2 slots is up to 4 min off. Buses: 9043 seen (advert wrap, normal object); 9016 is already 220's designed +3, so it stays there; 9018 and 8712 (SOR ICN 9.5) designed; 8711 and 8713 are on the Kladensko sheet (858), so a November pick skips every bus on a PID regional roster. `observed_buses.BB1.prefer_types` makes the designed places take the types seen on the line first and lets a car of those types that was out on 25 Sep be picked (that day says nothing about November), never one on another card.
  - The PID index reads this sheet's derived lines (`pid-regional` config `index.prague_bus_lines`), so the X lines, IKEA, AE, BB1 and BB2 show as on this sheet.
- BusAir (owner, 29 Nov 2026: "can you add the other ae line?" / "it's in reality (see the new item in pakset), I want to bring it to the game"; v35): Dinarica's private airport line Hlavní nádraží – Hradčanská – Letiště from 26 Oct 2026, outside PID, the line the pak's red MAN Lion's Regio (commit a59a83b) was drawn for. State `jdf_lines.BusAir` makes `02_gtfs_lines.jdf_trips` read JDF line 332005 (officially Český Krumlov – Letiště) for Wed 4 Nov: fixed codes give the weekday, time codes the date, so only the Praha trips 101–116 run (8 each way, every 2 h; 201 and 301–306 run Fri–Sun to Český Krumlov, 501/502 only on 1 Jul). Stops take the PID names (Hlavní nádraží, Hradčanská, Terminál 1). The JDF names only the airport; BusAir boards at the PC Comfort parking stand, directly in front of Terminal 1, so the sheet uses Terminál 1, the halt the AE turns at in the game (owner, 29 Nov 2026, v36). `jdf_lines.BusAir.note` is shown in the card's game block (boarding stands, the Český Krumlov trips not modelled). It is in `x_lines.also`, so it sorts and designs with the extra lines and is a line to build.
  - Every 120 hand-set (`schedule_overrides.BusAir`): `runfit` searches intervals up to 60 only and fell back to "every 60". Hlavní nádraží 59 (real :00 at even hours), Letiště 119 (real :00 at odd hours); 1 bus, 120 min round.
  - Bus: `observed_buses.BusAir`, the Lion's Regio 8M5 2240 on every press photo (zdopravy.cz 25 Oct, busportal.cz and ekonomickydenik.cz 26 Oct). Dinarica is in no register, so the state describes the car (`vehicle`: type, length, pak object `VZ-Praha-Lions_Regio-cervena-Lions_Regio`) and `04_courses.given_car` uses it. The spare is not identified.
  - `05_render` leaves it out of the "PID bus lines" count and says it is outside PID. Every other card is byte-identical to v34.
- Cards 100–108 are put in from `assets/frozen_cards.json` (as published in v20, 2 Nov 2026) by 05_render, byte for byte (owner, 30 Oct 2026: "Never change lines 100-108"). The 90-years NB 18 objects of 3 Nov would otherwise have added a livery word to them.
- 110 Třeboradický hřbitov (owner, 30 Oct 2026: "The 110 line does not have a branch to Třebovice. Either model it as a real life or for it to use 1 vehicle"): the :30 Čakovice trip runs on past Obchodní centrum Čakovice about hourly from 13:00 to 19:00 (6 out, 5 back), so it is a regular afternoon branch (20 Oct rule). The 25 Oct check had counted only 15:00–17:59. Rows every 60: Čakovice out :00, :15, :45 and back :05, :35, :50; Třeboradice out :30 and back :12. simlines.py makes 110A (Čakovice :00/:15, 2 buses, 100110) and 110B (a circuit of Třeboradice :30/:12 plus Čakovice :45/:05, 2 buses, 100110T extended), 4 buses as before. A plain Třeboradice line would need 2 buses on its own: back at Hloubětín :37, it waits for the next :30.
- Not changed, for the owner: the school lines 251–280 (1–4 trips a day) still show an hourly fit.
- The card text now says how the 01:00 origin changes typed values where a row's interval does not divide 60 (116, 131, 187, 218).

## Buses logged going over to another line (owner, 30 Oct 2026)

"I see all 117 written as continues to 203 - isn't there something to consider?" Every 117 course is logged "přejezd na linku 203"
on all six days, and 203 has no record of its own, so the sheet had marked 7 of 117's real buses "not needed" and designed 4 buses
for 203. Pooling 117 and 203 into one Simutrans line saves nothing (7 buses either way: the turns at Poliklinika Budějovická do not
fit a shared circuit), so the schedules stay. `04_courses` now gives a line its designed buses from another line's surplus courses
logged going over to it first (course order), and marks those "counted on B" where they came from; no other line's picks move.
On 30 Sep data: 195 → 158 (5), 117 → 203 (4), 163 → 208 (3), 227 → 226 (3), 120 → 231 (2), 162 → 169, 236 → 235, 245 → 248 (1 each).
Lines whose courses all go over to another one on every day: 163 → 208, 210 → 221, 232 → 231 and 117 → 203 (90 %); 221 and 231 have
too few spare courses on the other side to move.

## Regional companions (owner, 30 Oct 2026)

"Now could you do the companion PID lines" / "Definitley include those that share buses so we have a full list. Also those that are
"proložené" like 113/333." / "I am 100% sure 301/352 are continuations of 174" / "Pool if they pool in real live" / "Include if they are
interleaved in the real timetiable". State `regional`:

- **through**: every trip of the regional line starts or ends at the minute a city trip ends or starts at the same stop (PID GTFS of
  30 Sep; 0 min, no exception): 174 → 301 and 352 at Luka (28 + 68 trips), 186 → 396 at Vinoř / Nádraží Satalice (35). `02_gtfs_lines`
  joins each pair into one trip, so the card models the through lines (352 Kukulova – Jinočany every 20, 301 Kukulova – Chýnice hourly,
  186B Černý Most – Přezletice hourly). 174's old "174A Luka, a line to build" is gone: those trips are 301 and 352, as the save runs them.
- **pooled**: the city line's courses also run the regional line (vehicle records of 25 Sep: 111 courses 2, 3, 4, 6, 7 → 329; 161
  courses 1, 2, 3, 5, 6 → 312; 229 courses 1–9 and 11 → 364 and 366). Its trips join the city line's card and Simutrans lines.
- **interleaved** (proložené): own buses, a shared stretch where its departures fall in the city line's gaps (real minutes): 113 / 333
  (Kačerov – Písnice, 13 stops), 129 / 318 (Smíchovské nádraží – Baně, 13), 122 / 363 (Opatov – Újezd u Průhonic, 10), 228 / 325
  (Benice – Nádraží Uhříněves, 8; 325 sits half-way between 228's departures), 182 and 209 / 376 and 378 (Kbely – Letňany, 7). Own card
  after the city line, with the shared stretch and the two lines' merged spacing per direction.
- Left out at the owner's choice: 157 / 327, 157 / 331, 215 / 326 and 161 / 355 (one bus on one day). Ruled out: 321 (Letňany – Brandýs),
  331 (Opatov), 302 / 182 (11 stops shared, not coordinated).
- How the set was found: there is no through-running data for these lines. The national JDF export (CIS JŘ, 20 Oct) has PID lines
  but their `Navaznosti.txt` rows are only timed waits and train connections; PID GTFS `block_id` is empty. Through lines: the
  0-minute trip-chain test over every city × regional pair (only 174/301, 174/352 and 186/396 chain at 100 %; the rest, under 45 %, are
  chance coincidences at hubs). Pooled: přejezd notes in the city lines' records. Interleaved: the longest shared run of peak
  patterns touching the regional line's end, ≥ 7 stops, with its departures in the city line's gaps.
- Hand-set rows (real minutes): 111 + 329 Škvorec hourly :04 / :23; 161 at :10/:20 and :06/:16 every 30 with 312 every 30 at :00 / :14;
  229 Královice every 30 :04 / :16, 364 hourly :19 / :41, 366 hourly :49 / :12 (its 15:04 and 16:04 start at Mukařov and leave Doubek at
  :12; terminus alias Mukařov → Doubek); 174 and 186 as above; 318 Jíloviště every 30 at :03 :10 :25 / :06 :21 :29 with Řitka (:48 / :28)
  and Trnová (:18 / :07) hourly; 363 Todice hourly :00 / :12, Čestlice :15 / :56 (back trips irregular, approximate), Chomutovice :30 /
  :12; 333 Oleško every 30 :19 / :23 and Zvole every 30 :04 / :14. 325, 376 and 378 fit by themselves (every 60).
- Game lines: a second export of the save (`data/raw/game/2026-10-30-regional/lines.json`, FORK-CZR-VZ.sve of 30 Oct, from the
  engine session; 500 lines 100300–100960, only the sheet's lines are read). `03_compare` puts a through or pooled line's game line on
  its city card and compares it with that line's own patterns (`via`). A Simutrans line typed into a regional game line is named by it
  (352, 301, 364, 366). `simlines.game_label` sets 186's lines (100186S; 100186 + 100396) and 229's two Doubek lines (by "o → d :mm").
- Vehicles: the interleaved lines' courses come from the day overview of 25 Sep (no per-line page was fetched: seznam-autobusu.cz
  answered 429 all afternoon). Lines with no record (318, 325, 378) get real active buses of the operator's most common type,
  numbered cars only, designed after every city line so no city card's picks move. `bus_types.json` gained lengths only for the
  types these cards use (Setra S 415 LE business, S 515 LE, Citaro C2 GÜ, Crossway LE LINE 12M, SOR ICN 10,5); a Solaris Urbino 12 III
  length had moved 226's designed bus, so it was left out. Five objects were requested from the fleet desk on 30 Oct.
- 111 + 329 (owner, 30 Oct 2026, after v12: "the 111 seems to stretched. Could we have two variants?" / "Is it really best for 329 to
  have its own circuit?"): every grouping of 111's three branches was sized. One circuit of all three needs 6 buses but runs 8 entries;
  Dubeč on its own + Koloděje with 329 needs 7 with no circuit over 4 entries (329 is the Koloděje branch extended, 22 shared stops);
  Dubeč + Koloděje with 329 alone also 7 but a 6-entry circuit; three plain lines 8. The owner chose the rule for 111 only
  (`simlines.groups`), so the other cards keep their published grouping. `simlines.bus_by_record` ["111"]: a course logged "přejezd
  na linku 329" goes on the line that runs 329's rows first, so 111B carries 329's SOR BN 12s (owner: "I don't think NB 12s are so used
  on 329"). Schedule rows carry `via` (the companion their trips come from) for this.
- 130 (owner, 2 Nov 2026: "is it fair to do the full run or not? … are there some stops without service"): the peak is the short turn
  Zličín – Řeporyjské náměstí (the run to Filmové ateliéry ends at 16:00, X130 runs Filmové ateliéry – Slivenec, licence 101130, off
  this sheet). Hand-set rows say to cut game line 100130 back (3 → 2 buses) and which game lines keep each dropped stop.
- 318's buses come from the PID live map (state `observed_buses`; owner, 1 Nov 2026: "I am sure 318 runs some articulated buses"):
  the PID regional session's poll of Mon 2 Nov (`pipeline/pid-regional/data/derived/318_observed_2026-11-02.json`). It shows the
  11 buses on 318 around 16:00, each on 318A (Jíloviště) or 318B (Trnová / Řitka) by the branch it ran most in the peak: 3 articulated
  (Citaro C2 GÜ 7955, 7958; Urbino 18 IV 1161), 8 Setras. The other 8 buses seen there are listed as not needed (7965 is not in the
  29 Sep register). Not pooled with 317: the buses carry 317 course numbers, but in the peak only 7952 went over to 317.
  `04_courses.py` reads the list; the Urbino 18 IV got its VZ-PID token and an 18.0 m length (no other card changed).
- 329 via Květnice (owner, 1 Nov 2026: "Is it the line going via Květnice or not. If not, is it okay not to have it modeled?" → "I agree
  with the way you modeled it", note asked for): the :04 row out is the 15:04 and 16:04 trips via Květnice + Dobročovice (54 min;
  13:49 via Květnice only, 17:49 direct); the :23 row back is direct (47 min), as every afternoon trip back is (Květnice back only
  06:17, 06:52). No own branch: 3 trips out, none back in 13:00–19:00. Game line 100329 runs the detour both ways; 111B keeps 4 buses.
- Cards 100–108 are byte-identical to v11 (owner: "Never change lines 100-108").

## State 2026-12-13 (the 13 Dec 2026 timetable, 2 Dec 2026)

`python scripts/run.py --state 2026-12-13` writes the published sheet (v39). It is 2026-09-29 plus `gtfs_lines_later`: a list of
later exports, each with the lines that move onto it, applied after `gtfs_lines_from` (so a line already on the 2 Nov export can
move on). The 2 Dec export (valid to 15 Dec), service date Tue 15 Dec. The rule is the same as on 2 Nov: a line moves when its
timetable changed and no works notice still running on 15 Dec causes it; the test is its typed values or bus need, not a trip diff.
- **Moved:** new timetables from 13 Dec 145, 210, 211, 221, 222, 242, 243, 248, 318; works that have ended since the data day
  (Euklidova a Edisonova to 27 Nov: 154, 240, 252, 254; K Vltavě to 22 Nov: 139, 246, 274); 159 every 10 and AE every 20 (no notice);
  191 (from 30 Nov its Dědina trips run on to Obchodní centrum Ruzyně: the Dědina and OC Ruzyně lines become one line every 20,
  `simlines.separate` keeps the Letiště line as it is, 6 + 10 buses as before); 161 and 312 (their 30 Sep trips again: the
  26 Oct timetables were temporary; 312 is one line every 30 to Tuchoměřice,Špejchar).
- **Hand-set rows re-read** on 15 Dec: 139, 161 (+ 312), 191, 211, 221, 318 (`schedule_overrides`; a moved line's override rows
  never follow the feed by themselves). 318 keeps its Řitka / Trnová circuit (`simlines.groups` + `group_modes` circuit): the
  auto rule would have made two plain lines and one bus more.
- **Stayed:** 117, 121, 203 (Sulická works 25 Nov 2026 – 30 Jun 2027; the owner may want them as run), 164 (the 15 Dec feed still
  has the Makovského detour, notice to 11 Dec), 133, X9, X25, X95, X98 (Žižkov tram closure to 18 Dec: they go with the tram
  reverse change sheet), 130 / X130 / 246's Zmrzlík detour (K Austisu, already on the data day), 180, 241, 245 (changed only
  outside their typed values), 100–108 (frozen).
- **Buses:** unchanged except: 145, 154, 159 count one more of their logged courses; AE counts 4607 (seen 3 Nov) as its fifth bus;
  242 needs 3, so it gets designed 1907 (an Erduman Sprinter, the type the live map showed on 242) and still gives course 1 (1108)
  to 243 (`records_move_first` courses never count towards their own line now, 04_courses.py).
- The "How this was built" section left the page (sheet wording rule); this README keeps the method.
- New buses: the PID live map poll of 14–17 Dec (`../pid-regional/scripts/01_live_poll.py --city`, launchd job on the Mac) reads the
  vehicle window of every bus on the city lines too: type, operator and course ("#4160 na 109/1"). That is the next vehicles state.
- **Game check and change list (v40, same evening):** `game_raw` and `regional.game_raw` are both `2026-12-02`, a read-only export
  by the pak session of FORK-CZR-VZ-regions.sve saved 19:49 (the owner's game still running). It holds the whole PID block
  100100–100999 (and the trolleybuses), so one file serves as both exports: `03_compare.py` keeps 100100–100299 for the city
  check and drops a line met twice (158, pooled into 195); `05_render.py` drops the second-export wording when both are the same.
  State `ingame` puts the change list on the sheet ("In the game: changes for 13 December", one entry `chg-<card id>` per amber
  line; the site opens an amber line there). It is written against the save, not the old card: 318 was mostly typed in already
  (Trnová back has 8, the card 7), 246 already ends at Poliklinika Modřany in the save, and 252, 254, 274 are not in the save.
  The new save also changes each card's own game block and, where the owner renamed game lines (100109A, 100110A, 100113A/B,
  100333Z, 197, 226, 235/236, 364/366, 111/329), its game-line labels: those 112 built marks were re-baselined in
  `data/built.json` (nothing to type); the 20 lines with values to type stay amber.
- **Game check fixes (v41, same evening; owner: 139's "extra in the game" listed the whole Komořany loop):** the save now runs
  many cards as one circuit (139, 109, 113, 177, 195/158, 197, 226, 318, 364/366, 235/236). Two halves split at the PID termini
  counted a whole loop as extra stops. `03_compare.py` now also splits the round at every timed entry and compares each leg with
  its best PID pattern, keeping that when it differs less (it also fixes 224 and 376, whose rounds started away from the PID
  origin); the old halves stay in `halves2` for the game-line labels on the Simutrans line headings. Stop names: an abbreviation
  across word boundaries ("Řitka, hlavní silnice" / "Řitka,hl.sil.", "rozcestí" / "rozc.") and the game repeating the town
  ("Brandýs n.L.-St.Bol., Brandýs n.Labem,Pekárny" / "…,pekárny") now match. A game line tagged `{X130}` (100130X) is checked
  against X130. Stops differ: 46 → 34. The 29 Sep state's Game check uses the same comparison now, so it no longer rebuilds v38
  byte for byte (cards and values do).
- **T stops and 100–108 (v42/v43, same evening):** the owner: Trnová (318) is right at :08 "Because it is T type, it uses real
  not offsetted departure". The fork's terminal stop type (`stop_type` 1 in the save export) departs at the real minute, no loop
  −1. `03_compare.py` lists each game line's timed T stops (`t_stops`) and `05_render.py` shows those card rows at the real
  minute ("T stop · real minute"); a hand-set row can also say `t_stop`. In the save: 101 Zentiva, 120L Pod Lochkovem, 216
  Sídliště Baba, 318 Trnová already have the real minute; 236 Nemocnice Bohnice (22 → 23), 238 Fashion Arena (19 → 20), 242
  Dolní Černošice (26 → 28) and 243 Radotínská lávka (0 → 27) go on the change list; 243 Kazín (13) is right.
  Cards 100–108 are no longer frozen (owner: the change detection superseded the 30 Oct rule): state `frozen_cards: false`
  renders them from the pipeline (101's T stop, 107's livery words; nothing to type), and 101 moves to the 2 Dec export (its
  14 Oct route is the one the save runs: stops now match).
  Game check, same pass: a timed layover stand (102's Kobylisy odstavné stání) splits the round at the stop before it; a leg
  prefers a PID pattern with its own two ends (103 Ládví → Ďáblice); a game line named for two lines (100235/236, 100111/329,
  100195/158, 100364/366) is compared with all the card's patterns. Stops differ: 31.
- **102 and 103 as the save runs them (v44; owner: "align 102 and 103"):** each is one circuit in the save with the cards' own
  values (100102: Šimůnkova → Sídliště Bohnice → Kobylisy stand → Sídliště Bohnice → Šimůnkova; 100103: Ládví → Březiněves →
  Ládví → Ďáblice → Ládví), so `simlines.circuit` shows them so, in the save's entry order. The 2-min turn rule would size them at
  5 and 7 buses (0-min turns at Kobylisy and Ládví); the owner keeps the real 4 and 5: `simlines.need` (new in 02_gtfs_lines.py)
  sets a Simutrans line's count and the heading gives both rounds.
- **312 (owner asked whether Špejchar only is right):** in 15:00–17:59 312 also runs 15:00 to Středokluky, 15:30 to Lichoceves and
  17:30 to the komerční zóna (back 15:39, 16:06, 18:22); 16:00–17:29 is all Špejchar. Owner: keep Špejchar if other lines cover
  those stops. Středokluky,u školy has 414, 342, 429 and Lichoceves 350, 356, 622; Tuchoměřice,komerční zóna has only 312.
  Owner: "Do it as real - komerční zóna must be served" (v45): new Simutrans line 312K Bořislavka ⇄ Tuchoměřice,komerční zóna
  (one stop past Špejchar; only 312 serves it), every 150: out 15:00 and 17:30, back 15:42 as the timetable (the 18:22 comes at
  18:12; the 16:12 from Lichoceves is left out), 1 bus (4534, 161's course 7). The 15:00 runs on to Středokluky and 15:30 to
  Lichoceves in reality: other lines serve those. New state keys: `simlines.names` (a line's name by its first entry) and rows
  with an interval that does not divide 60 show their real departures as clock times (also 187 every 90, BusAir every 120).

- **448 → 318 at Řitka as one line (owner, 17 Dec 2026; rule "Through vehicles are modelled, always"):** PID's `block_id` (2 Dec
  export, Tue 15 Dec) puts the three afternoon 448 short trips Mníšek p.Brdy,náměstí 13:14 / 14:14 / 15:15 → Řitka (blocks 448_352,
  448_353, 448_351) on the bus that goes on as 318 Řitka 13:24 / 14:24 / 15:26 → Smíchovské nádraží; 318B's old Řitka :26 row typed
  exactly those trips. New state key `regional.through_block` (`{"318": ["448"]}`): `02_gtfs_lines.py` joins a companion trip to the
  card trip of the same block at the same stop (wait up to 5 min) and leaves its other trips (448 Mníšek – Lety) on its own sheet
  (Praha-západ, pid-regional); no companion callout or anchor, the card's callout text is `regional.through_block_notes`. 448 is read
  from the 2 Dec export for its block ids (`gtfs_lines_later` lines; its licence is 290448 / 291448, so it is admitted by name).
  318B's Řitka rows became Smíchovské nádraží → Mníšek p.Brdy,náměstí (:48, fitted on the Řitka trips by row `match`) and Mníšek
  p.Brdy,náměstí → Smíchovské nádraží (:14). The way out from Řitka to Mníšek is **in service as 448**, not empty: blocks 318_776
  (06:40 → Řitka 07:22, on as 448 07:23 → Mníšek) and 318_792 (22:21 → 23:02, on 23:03 → 23:10) run it so; no afternoon block shows
  how the 448 buses reach Mníšek, and no empty run is seen anywhere. Řitka is untimed both ways (the number changes there). Still 4
  buses, 240-min round (rts 50 / 55 / 35 / 32). The Mníšek row is approximate (real 13:14, 14:14, 15:15 only; 16:14 and 17:14 stand
  for no trip); 318's own 16:59 from Řitka is not modelled. `03_compare` checks a through_block card's game lines only against the
  patterns of its own rows, the joined trips of the whole day included (`rec['through_block_patterns']`): 100318 now shows "stops
  differ", missing the 448 stops each way and Klínec, which is what the change list adds; once typed, the save matches. The change list (`ingame`, l318) is
  written against the save of 2 Dec 19:49 (entries 66–68 the same in the 4 Dec 08:24 export) and adds Klínec on the way back (the
  :14 trips run via Klínec).
- **161's 312K bus (owner, 17 Dec 2026):** the change list named 4534; the card has 3942 on 312K (course 8) and 4534 on 312 (course 7,
  also counted on Praha-západ's built 355). The l161 entry now says 3942 (from 100161, where the save runs it) and carries the
  correction as an item of its own.
- **186 → 396 at Nádraží Satalice (owner, 17 Dec 2026):** already in the owner's game; not modelled on the card.
- **Switching pools as one line (owner, 17 Dec 2026: "All pairs before publishing"; 18 Dec 2026):** the PID live poll of Tue 15 Dec 2026
  (`../pid-regional/data/raw/live/2026-12-15`, bus, trip and course label) shows where buses come in as one line and leave as another. The bar,
  one rule for every pair: in 13:00–19:00 at least 3 switches one way, by at least 2 buses, at one stop (600 m), the next trip 0–40 min after
  the arrival, and at least a quarter of the receiving line's departures there (the poll sees only part of the switches: 24 % of 195 → 158).
  Four pools pass and are one circuit each (`regional.pooled`, `schedule_overrides`, `simlines.circuit`, `game_label`; the merged card is
  gone): 163 + 208 (Depo Hostivař, 6 rows every 30, 9 buses as apart), 117 + 203 (Poliklinika Budějovická, 4 rows, 8 buses, 1 more than
  apart), 245 + 248 (Nádraží Radotín, two circles, 2 buses), 364 + 366 + 229 (Depo Hostivař, 8 rows every 60, 7 buses, 1 fewer than
  3 + 5; the order with 3-min turns: the buses on the map turned in half an hour, 9 buses, on To check). Every bus of each pool ran both
  lines on the poll. (130 ⇄ 246 at Zličín was first kept apart here for a reason that was false; see the review fixes below.) The 30 Oct (117 / 203) and 21 Nov (229 apart) rulings, which kept them apart because a
  joint line saved no bus, are superseded by the 11 Dec rule. Below the bar and listed on the page (Through buses): 129 ⇄ 241,
  130 → X130, IKEA → 412, 112 ⇄ 234, 188 → 199, 226 ⇄ 227 (most buses run only one of the lines; 169 → 162, 130 / 246 / 249 and 120 / 231 / 232 are
  one line since the review fixes below); with other pages 391 ⇄ 211,
  302 → 378, the 328 / 357 / 385 / 363 pool (Praha-východ) and 318 with the 317 course pool at Smíchovské nádraží (Praha-západ).
  New keys: `regional.pooled_records` (a pooled city line with records of its own brings its courses as `<line>/<course>`, 04_courses.py:
  364 ← 229); a schedule row's own `rt` (running time) is now used by circuits too (simlines.py: 245 + 248 share both ends, 364 + 366
  share them through the Mukařov alias). Buses, fewest moves: `simlines.keep_buses` for the five cards keeps the two old cards' counted
  buses; `hold_from_picks` gained the buses the old 203, 208, 248 and 364 cards had picked as designed before logged courses replaced them,
  so no other card's designed bus moves (checked: only the four joint cards change). The change list (`ingame`) is written against the
  save of 2 Dec 19:49 (the same entries in the 4 Dec 08:24 export). 18 Dec also: X9's note on 3672 (on 231, not 232) and the two state notes
  that still called 101 frozen.
- **211 + 391 at Nádraží Klánovice (18 Dec 2026, the integration of the through pairs):** the 391 buses (9466, 9187, 9186, 9122, courses 391/33–36)
  ran every 211 trip between their 391 rounds on the 15 Dec poll, so the two are one circuit on card 211: `regional.pooled["211"] = ["391"]`, 391 in
  `gtfs_lines_later`, 8 rows every 60 (391 out :07, back from OC Pražská :48 read at Úvaly,žel.st. with `match` and `rt`; 211 :28/:44, :58/:25,
  :37/:55), 3 buses. On card 211, not on 391 (more stops), because 100211 is built: fewest moves. Pooling 391 brings 391's line history into
  04_courses' designed picks and moved three other cards' buses, so `observed_buses["211"]` gives the card its game line's buses (9191, 9152,
  9484), as X9 follows its game line. pid-regional keeps 391's card on Praha-východ as a pointer (`sim: []`). Change list l211 against the save of
  2 Dec (100211's 15 entries, no T stops; 100391 in the save has no buses and older stops: delete it). The l161 correction no longer says 4534 is
  also on Praha-západ's 355 (it left 355: pid-regional `config.praha_bus.live_buses`).

- **Review fixes (18 Dec 2026, after the independent check of the pools):** the bar's share test (a quarter of the receiving line's departures,
  trips seen in at least 2 polls) had kept apart two pools where every bus runs both lines; the 15 Dec poll has a gap 16:34–17:22 and 10-min trips
  are often seen once. Now one circuit each, by the same evidence as 163 + 208 (`regional.pooled`, `schedule_overrides`, `simlines.circuit`,
  `game_label`, `keep_buses`; the merged cards are in the kraj `data/praha-bus_merged.json`):
  - **246 + 130 + 249 at Zličín** (`pooled_records["246"] = ["130", "249"]`): on 25 Sep 246 courses 1–5 and 10 are logged "přejezd na linky 130 a 249"
    (course 15 goes over to 274) and every 130 course goes over to 246; on 15 Dec the 130 :38 trips ran on 246 buses in at :15 (2057, 2054, 4177), the :08 ones on 2067 (246 course 5),
    and of the 246 departures from Zličín 15:23–19:23 only 17:23 came straight off a 246 trip. The earlier reason ("from 16:30 130 runs on its own
    bus") was false: 2067 ran only the :08 trips. 249 had its own bus 2091 (course 249/13) for most circles 15:15–18:51. Six rows every 30 in the
    order 246 out, 246 back, 249 :00, 130 out, 130 back, 249 :15: 240 min, 8 buses (as 100246 + 100130 + 100249 in the save, no bus moves); 2-min
    turns at Zličín after each 249 circle (the timetable's shortest turn there). 130 and 249 move to the 2 Dec export with 246 (`gtfs_lines_later`;
    their afternoon trips are the 30 Sep ones). To check: 246 + 130 one line and 249 on its own bus, as ran, 9 buses.
  - **162 + 169 at Kobylisy**: all four 162 courses "přejezd na linku 169" on 25 Sep, 169 has no record; on 15 Dec the same four buses ran both lines
    (6 changes each way 12:00–20:00). Four rows every 20 with the values of the two lines apart: 60 min, 3 buses (100162 keeps 3875, 3974, 4092;
    100169's 3901 and designed 4093 not needed; `hold_from_picks` keeps 4093 out of other picks). To check: as ran, 2 + 2 = 4.
  - **T stops on the every-30 joint lines** (fork-schedule.md, slot slips, 17 Dec 2026: a stand of at least the interval minus the automatic Leave up to,
    15 on every 30, is a T stop typed at the real minute; row key `t_stop`): 163 + 208 Depo Hostivař :11 (28 min) and :26 (20), 117 + 203 Poliklinika
    Budějovická :15 and :00 (21 each), 245 + 248 Nádraží Radotín :24 (22), 246 + 130 + 249 Zličín 249 :00 and :15 (15 each) and Řeporyjské náměstí
    :15 (21). The every-60 and every-20 joint lines stand less than that.
  - **202 / 159 (one bus, one card):** 2337 is logged on 25 Sep as 202 course 4 and 159 course 5; on 15 Dec it ran 159 all afternoon, and 159's change
    list adds it. `records_move_first["202"] = ["4"]` releases it on 202 (course 6, 3906, counts instead) and new `records_counted_on` (04_courses.py,
    05_render.py) shows it there as counted on 159 with its own note. The other buses counted on two cards (2081 on 104 and 216, 4121 on 161 and 225,
    5008 on 107 and 180, 2079 on 168 and 216, all from 25 Sep) are left for the poll job: on 15 Dec none of them ran either of its cards.
  - **211 + 391:** the 391 rows are exact at Úvaly,žel.st. (out :07 in at :39, back :52), where every afternoon trip turns; the OC Pražská loop (8 trips
    a day from OC Pražská and 5 to it from Nádraží Klánovice on Tue 15 Dec; 3 of them in the afternoon, 12:50, 13:50 and 16:18) is X391's, which serves it hourly on Praha-východ. Change list l211: Úvaly, železniční stanice Offset 51 (real :52).
  - **117 + 203** keep the 30 Sep route (Sulická works 25 Nov 2026 – 30 Jun 2027, temporary); the card note gives the detour and its 9 buses.
  - New state key `game_delete`: the Game check table says "to delete" for a game line whose round is on another card's joint line (208, 203, 248,
    229, 130, 249, 169, 391) instead of comparing it with that card.
  - The change lists name exact save entries (#n of the 2 Dec 19:49 export) and the stop-type changes.
- **Second review (18 Dec 2026, 04:00–05:00; scratch `pairs/praha/fix2`):**
  - **120 + 231 + 232 at Na Knížecí** (`regional.pooled["120"] = ["231", "232"]`, `pooled_records["120"] = ["232"]`): on 25 Sep 120 courses 1, 2, 3, 4, 5,
    8, 9 and 11 are logged "přejezd na linku 231" (1, 3, 5, 8 and 9 "na linky 231 a 232"), 231 has no record of its own and 232's only course (12) goes
    over to 231. On the 15 Dec poll the 7 of 23 231 trips seen in 13:00–19:00 all ran on 120 courses (120/3, 120/6, 120/10, 120/11; 15:08 → 15:22 and
    17:38 → 17:52 straight from Pod Lochkovem). 232: only 3 of its 29 afternoon trips were seen, all on 4016 (120/10), and 4189 went 120 → 232 at
    12:00 → 12:26 and 19:08 → 19:26 (in from Pod Lochkovem, the typed turn): 232's place in the pool rests mainly on the 25 Sep records. The first
    fix's claim that "7 of the ten 120 buses never ran 231" was wrong: the poll saw too few 231 trips to say which buses did not. `simlines.groups["120"]` with `group_modes` circuit / circuit / separate: 120A (Pod
    Lochkovem) + 232 out and back + the 231 circle at :22 = 150 min, 5 buses (as 3 + 1 + 1); 120B (Nádraží Radotín) + the 231 circle at :07 = 120 min,
    4 buses (as 3 + 1); 232B, the one-way peak line with its empty run, stays its own line (`simlines.names`). One circuit of all of it needs 9 too but
    merges 100120L into 100120, so the two keep their game lines (fewest moves; on To check). 232 at Na Knížecí is a T stop (18-min stand). Buses:
    `keep_buses["120"]` keeps the game lines' buses; 120's course 10 (a split course whose buses are counted on 149 and 129) is in
    `records_move_first` and `records_counted_on` (counted on 129), and new `history_line["120"] = "232"` (04_courses.py, 05_render.py) lets 232B keep
    its designed 4059 from 232's history (232's other history buses 3660, 3670 and 3678 are listed as not needed);
    `hold_from_picks` gets 3660 and 3678 (232's history), or X9 and X130 would move. X9's 3672 was "not needed" on card 231 and is on no other card now.
    `game_delete` takes a 6-digit key for one game line of a PID line (100232; 100232A stays). Change list l120 against the save of 2 Dec 19:49.
  - 05_render.py: the Game check's "to delete" rows show no PID stop count (they had the host card's); a card with a course counted on another card
    (`records_counted_on`, 202 and 120) counts it among the logged courses; a game line that `simlines.game_label` names or `game_delete` lists stays out
    of the "is then not needed" note.
  - Wording: change lists 162 (buses kept), 202 (3906's reason), 211 (Květnice, K Oboře and Úvaly, U Přeložky: no PID bus line uses them in the save
    exports of 2 and 4 Dec, build them first); Through buses "Once in 13:00–19:00" for 264 → 211, 318 → 449 and 449 → 318 (318 → 449 runs 4 times a day in the 3 Dec blocks, 449 → 318 and
    264 → 211 twice).

- **376 and 378 from 4 January 2027 (10 Dec):** 376 is cancelled and left `regional.interleaved`; 378 runs every 30 to Svémyslice
  (3 buses). PID's export does not reach January, so `01d_draft_feed.py` writes 378's draft timetable as a small export
  (`data/raw/gtfs/2027-01-04-drafts`), read by `gtfs_lines_later` (its `long_names` sets the new route name). Both are on the change
  list. Replace by PID's export once it covers a school weekday from 4 Jan.

## January 2027 (31 Dec 2026, same state file 2026-12-13)

Third entry in `gtfs_lines_later`: PID export of 31 Dec, Tue 12 Jan 2027 (the export ends on 13 Jan). Whether a change lasts was read from the trips of 4, 5, 8, 12 and 13 Jan,
the line versions with their dates in the national export of 30 Dec (a version identical to the one of 29 Aug that starts in January = exam weeks) and PID's notices (`pid.cz/zmeny/`,
`pid.cz/feed/rss-vyluky/`: the server answers curl with a browser User-Agent).
- **Moved:** AE, 110, 134, 141, 145, 159, 170, 185, 190, 204, 206, 224, 255, 259, 363, BB1 + BB2; 214 is gone (`gone` in the entry: no card, the game check says delete it). Reasons in the entry's `_why`.
- **Left:** 107 and 143 (exam weeks), 117 / 121 / 203 (Sulická works to 30 Jun 2027), 154, 181, 182, 183, 211, 216, 241 (single trips), 318 (the hourly Trnová row now has its real rate), 378 (the drafts are
  the export's trips, 64 of 64), BusAir (new version from 13 Dec: no trips 1–17 Jan, a few until 7 Mar, about hourly from 8 Mar).
- **110:** 110A plain with two slots, 110B the circuit with the Třeboradice trip, 2 + 3 buses; four departures 1 min off because the timetable turns at Depo Hostivař in 1 min (exact: 6 buses).
  **185:** both ends 1 min off because of a 0-min turn at Letňany (exact: 4 buses). **159** releases 2336, not 2337, so card 202 stays true.
- **New keys:** `replace_buses[L][course]` (04, 05: a line that runs another kind of bus now; 278), `gone` in a `gtfs_lines_later` entry (02, 05), `entered` on an `ingame` line: the owner has typed it, so
  `kraj/praha-bus_sections.py` drops it from the page's list. It stays in the state: the text of a card's hidden change box is part of the card's hash.
- Coach 000213 reads its version from 11 Jan (`kraj/praha-bus_coaches.py` JAN).
- `run.py` starts with `00_pak_objects.py`, which looks for the pak checkout of the old PC; this rebuild ran 02, 03, 04 and 05 by themselves.

## Pak session hand-off

`06_pak_request.py` writes, for the pak session (simutrans-custom-czech-pak128-bd):
- VZ-Praha: every type × livery seen on a city line on any recorded day, with car numbers, operators, the operators' fleet counts, and the cars mapped from wraps.
- VZ-DPPraha: the active DPP fleet types × liveries that have no object. The pak rule is that the whole active DPP fleet is in VZ.

When the pak session reports new objects, run `00_pak_objects.py` (or `run.py`) and the "requested" marks disappear on their own.

## How to update

1. Ask the save-game session for a new export → `data/raw/game/<date>/lines.json`, then set `game_raw`.
   Also ask for the regional lines (100300 and up) → `data/raw/game/<date>-regional/lines.json`, then set `regional.game_raw`.
2. New timetable: set `gtfs.raw` and `gtfs.service_date` (a normal weekday on the feed), or, for a built sheet, add an entry to
   `gtfs_lines_later` with only the lines that changed (state 2026-12-13) and re-read their `schedule_overrides` rows by hand.
3. New vehicles: set `vehicle_date`, `extra_days_non_dpp` and `register_raw`.
4. Run `python scripts/run.py --state <new> --fetch`.
5. Check the printed counts (courses by source, designed lines, requested objects), then `pnpm sync` in the repo, commit and push (no artifact, owner 23 Nov 2026).

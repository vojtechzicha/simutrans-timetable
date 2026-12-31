# City MHD fleet sheets (trams, trolleybuses, buses)

The per-vehicle "Peak Fleet" / "Vypravenost" sheets: for each real line, the Simutrans line(s), their schedule values, and the
actual cars (by fleet number) that ran it at the afternoon peak, plus depot lists and the pak128 objects to use.
The canonical shared text is `mirror/pipeline/README.md` ("Shared rules"); this page consolidates it with every later owner ruling.
Bus-specific rules (regional vs local, coverage, hand review) are in [bus-sheets.md](bus-sheets.md).

## What the owner originally asked for (Pardubice, 25 Sep 2026)
Model the weekday **afternoon peak**; if a line has no PM peak service but runs in the morning, use the morning times. Exclude
night, school-only and off-peak-only lines (but the flight-bound airport line 90 was wanted anyway). Show line stop patterns
both ways with variants distinguished, stops → lines, terminals with leaving frequency, headway + offsets ("every 15 at :02 :17"),
bus vs trolleybus, battery sections, přípoje / přímé spoje, výluky (long-term = model as it runs; short-term = regular state),
vehicle category per line. Accessibility is not wanted.

## Which day
- **Vehicles:** afternoon peak of the last weekday before the target date. If the city has no records that day, use the latest
  complete weekday (preferably a Friday) and say so on the sheet. "Yesterday's state" on a Sunday = vehicles from the last weekday,
  network as of yesterday (confirmed 28 Sep).
- **Network:** the timetable in force on the target date. Short-term closures → regular state; long-term → as they run.
- **Network changes after the data day** (owner, 2 Nov 2026: "You're okay for changed lines to move to 2 Nov network, do not move
  vehicles in lines not affected if possible"): move only the lines that changed, from the newer export (state `gtfs_lines_from`).
  Every other line, its cards and its buses stay as they were. A line counts as changed when PID gives it a new timetable
  or a permanent change, when a diversion ended, or when the older export had left out stops the game line already serves. A difference that
  comes from a temporary closure (even "do odvolání") stays on the older export. A line that left the network leaves the sheet, and
  the game check says to delete its game line.
  The owner can move a diverted line onto the newer timetable anyway: 161 and 312 (owner, 7 Nov 2026, "model these two properly")
  run as they do on the 26 Oct timetables, 161 cut back from Letiště to Přední Kopanina, 312 to Tuchoměřice,škola and Špejchar.
  When a card's line is on a diversion, say so on the card, so its game line (100161 to Letiště) doesn't look like a leftover.
  A second later export goes in `gtfs_lines_later` (a list, applied after `gtfs_lines_from`; Prague bus state 2026-12-13). The test
  is the typed values and bus need of the built card, not a trip diff; hand-set rows of a moved line are re-read by hand; a built
  line keeps its Simutrans-line structure unless the new one saves a bus. A feed that still carries a detour after the notice's end
  date is still on works (164 on 15 Dec 2026).
- **A changed line's vehicles when the deployment records have stopped** (Prague trolleybuses 51/53, 7 Nov 2026): the line drops
  its old-day records and takes the cars the PID live map showed on it on a working day, except cars an unaffected card already has
  (the 2 Nov rule protects that card). Fill the places left with the car the line already has in the game, then with free cars of
  the line's type seen in service that week (designed, real numbers). Cars newer than the register take their type from the map.
  The map drops vehicles for long stretches: compare trips seen with trips timetabled before reading a thin count as thin service
  (53 on 3 Nov: 58 of 230 trips seen, 1–3 cars at a time, against a need of 6).
- **Peak:** ~15:00–17:00, reference hour 16:00 — but each line is anchored at **its own busiest 2 h in 13:00–18:00**, unless
  15:00–17:00 is within one departure of it (owner, 20 Oct: Ostrava bus 23 "20 minutes is the most common afternoon pattern").
- Morning-only duties are left out and listed under "Not counted". Evening/night course groups are left out of type history.
- Swaps: notes carry no time — resolve from where cars turned up later that day, else list the replacement and name the replaced.

## Vehicle display (owner, 28 Sep 2026: "Don't use cryptic")
- Full type names, full stop and depot names; **no abbreviations anywhere**. The seznam-autobusu.cz register gives depots as short
  codes per operator ("Kos", "MpB"; "Kla" is Kladno at Arriva City but Klatovy at Arriva Střední Čechy): expand them from each
  operator's depot list, per operator, and make the build warn on any code left unexpanded (21 Nov 2026: "Kos" on the IKEA bus).
- **Every sheet with buses of several garages says which garage** (owner, 22 Nov 2026: "The PID files do not say which Arriva City -
  only arriva city. Look at prague local buses, do it everywhere"): number · operator · garage, as on the Prague bus sheet. The PID
  regional sheets read the garage at render time from the 29 Sep register by the live map's car id, only where the register's
  operator is the live map's (a sold bus keeps its old garage in the register); an operator the register does not cover says
  "garage not in the register", never a guess. The Operators section has one block per operator and garage.
- Coupled set = `A + B`, numbers and types in the same order. Never collapse a recorded coupled pair to a single.
- Every vehicle is a **3-line cell**: (1) numbers · depot, (2) full types · length, (3) pak core.
- The type must be **visible next to every vehicle** — never only in a tooltip or a summary count ("I can't tell the type from
  this", 28 Sep). Group vehicles under a visible type label if helpful.
- Full object names, section chains, liveries and car units appear **once**, in the "Pak128 objects" table.
- Owner preference (Ostrava bus, 20 Oct): collapse the "not needed" vehicles.

## Page header (owner, 29 Sep 2026)
Every fleet sheet has the Prague-tram-style **sticky bar**: line badges, depot links with counts + section links, and a vehicle
search (`#q`) highlighting every `[data-v]`. Anchors use `scroll-margin-top: var(--stick)` with `--stick` = bar height + 8 px set by
script on load/resize (a fixed margin hides headings on phones). Drop-in: `pipeline/brno/scripts/sticky.py`.
Verify in a real browser (Playwright, `channel='msedge'`) at 1400 px and 390 px.

## Every line lists its stops (owner, 11 Dec 2026)
"Your Olomouc sheet don't have the full stop list … I am building from it (because otherwise I would not know which variant you
choose)": every card of every sheet lists all its stops in the order they are typed, both ways, for the one route variant the
Simutrans line runs: the variant the row's own minutes belong to. The other variants are named with their times. Before a sheet
is built from, check that its timetable is still the one in force (the Olomouc buses were on September's, eight lines had moved).

## Sizing: how many vehicles a line needs
- **Size from the pattern the sheet suggests**, for every line (owner, 20 Oct: "You should always size it from the pattern you are
  suggesting - for all lines"). Follow a vehicle round the suggested slots with real running times and the minimum layover
  (`ostrava/scripts/lib.py` `pattern_need`). No "variant extra" vehicles for unmodelled variants.
  One-way trips break the round-trip count: it takes each departure as a bus that comes back (Prague 232: 5 one-way peak trips
  Smíchov → Na Knížecí made it 5 buses against 1). Either leave them out of the need with the rows, or, as the owner chose
  (21 Nov 2026: "could we model the one direction trips (by returning empty)?"), give them their own Simutrans line with an
  empty return row, sized on its own. When a card needs more buses than its rows' own sizing, find out why before publishing.
- **Designed buses take the line's real type**, never just the operator's most common one: with no history, use the types the live
  map showed on the line (state `fallback_types`; owner, 21 Nov 2026: "why would on 235 be a 18m bus?" — 235 runs 8.9 m midibuses;
  378 had 2 articulated on a 12 m line, 243 a 7.8 m one on a 12 m line). Before publishing, compare every designed type with the
  live map or the line's other buses. A line with no records may be one pool with another: 235 + 236 share three midibuses that
  change line at Podhoří every trip. A combined line always gets a row (a departure time) at every terminus, like every other
  circuit (owner, 21 Nov: "why does it not have four rows like all the other combine lines? WHYY"); where the real change is
  below the 2-min game minimum, set that departure 1 min later and say so, rather than dropping the row.
- Tram cities: `cycle_need` (`brno|plzen|praha|olomouc/scripts/common.py`): follow a vehicle leaving ~16:00 round its trip, taking
  at each end the first departure ≥ layover later (3 min default, or the terminus's own shorter turnaround, e.g. Prague 31 at
  Vysočanská 1 min). **Don't size by FIFO trip chaining** — depot pull-outs make it miscount (Brno 10: 7 instead of 4–5).
- Buses with branches: need = max(round-trip need, buses on the road 16:00–16:59 with the cycle layover)
  (Prague 191: 6 vs 15 on the road).
- Keep the operator's slack only when carrying a recorded surplus into a new timetable; otherwise the spares rule applies.
- **Vehicles that really run on as another line, or swap lines, are modelled as one line** (owner, 11 Dec 2026; [bus-sheets.md](bus-sheets.md)
  "Through vehicles are modelled, always"). It comes before the next rule and the Prague one below (bus saved and something more):
  those decide only where there is no evidence that the vehicles do it.
- **Shortest terminal wait by default** (owner, 18 Oct): don't model interworking/line swaps at the peak if each line turns faster on
  its own (Ostrava 1 + 2 stay separate). Model a cross-line circuit only when the weekday peak is observed doing it.
- Cross-branch circuits for star lines only where they save ≥ 1 vehicle ("where it significantly shortens wait, do it", 20 Oct).
- **Prague from line 138 up: two game lines become one circuit only for a saved bus *and* something more** (owner, 3 Nov: "if
  originally it was two lines and you suggest collapsing, do it when there is bus saved and something more (closer to reality, only
  one additional loop, limited spaces at terminal, etc.)"). A 4-entry circuit (each bus alternates the two branches) counts as one
  additional loop: 139, 197 and 226 keep theirs, and the card says what the merge gains. 138 (1 bus saved, 8 entries) and 161 + 312
  (no bus saved; pooled in real life, the owner chose on 5 Nov to split) went back to separate lines (state `simlines.separate`). A through
  line (186 → 396 at Vinoř, every trip, 0 min) is not a circuit and stays. Lines below 138 keep the 20 Oct rule.
  The owner can still ask for one line where real buses pool: 195 + 158 (owner, 7 Nov: "I see 158 uses 195 buses - design these
  together then", then "I meant as one line") is one circuit Sídliště Letňany → Jesenická → Sídliště Letňany → Letňany, 19 buses,
  the same as the two lines apart. When the owner says "together" for a pool, ask whether they mean one card or one line.
  The owner can also ask for one line where the save already runs it so: 177 (owner, 8 Nov: "Could we make 177 one simutrans line?
  I like it more") is one circuit Poliklinika Mazurská → Chodov → Volha → Chodov in game line 100177, 24 buses against 21 + 2, although
  the real Volha shuttle has two buses of its own. Do it, and say the cost and the difference from real life on the card.
- **Prague: DPP's X lines are city buses** (owner, 5 Nov: "All X lines are consider bprague buses (ignore existing lines)"). Every
  bus route named X… with a DPP licence 101001–101999 that runs on the current export's day gets a card after the others, as a line to
  build: no game check, buses from that week's deployment records, never moving a bus another card was given. Regional X lines and the
  ČD rail replacements (XS, XR) are not city lines. They are temporary; re-check them with every new export.
  With no readable records (since 1 Nov), an X line takes the buses the PID live map showed on it that no other card has, and its
  designed places take the **types seen on it**, never the operator's most common type (that gave 14 articulated buses to X9, X25
  and X130, which run 12 m buses; owner, 21 Nov 2026). Where the owner has built an X line, its card follows the game line's buses
  (X9 = 100009, owner, 21 Nov: "please follow if possible"), even when a 25 Sep card also lists them: the owner picked them, and
  the never-on-another-card rule is for places the sheet picks. The card says which other cards list them.
  The IKEA shuttle (Černý Most – IKEA – Černý Most, ARRIVA STŘEDNÍ ČECHY) is a city line too (owner, 5 Nov: "Do include the IKEA line").
- **Prague: AE, BB1 and BB2 are city buses too** (owner, 18 Nov 2026: "yes, add AE and similar prague bus lines"): every daytime
  bus line of PID's 103xxx licence block (AE Hlavní nádraží – Letiště 103120, BB1 103123, BB2 103103, IKEA 103116) has a card after
  the X lines. Night lines (9xx) stay out. Unlike the X lines, a line the save already has is checked against its game line, not
  shown as "a line to build" (AE → 100890, BB1 → 100921, BB2 → 100922; state `x_lines.game_lines`). Where no deployment record can be
  read, the buses are the ones the PID live map showed on the line. A designed place takes a type seen on the line first, and a
  November line may take a car that was out on the 25 Sep vehicle day, but never a car on another card or on a PID regional sheet (8711, 8713 are on 858). BB1 + BB2 is one circuit
  (asked, owner: "One line (circuit)"): one bus switches between the two shuttles all day. Before adding lines outside 100–299,
  list the PID licence blocks and say which lines count as "similar"; the PID index reads the bus sheet's lines, so it follows.
- **Prague: lines outside PID can be city lines too** (owner, 29 Nov 2026: "can you add the other ae line?" / "it's in reality
  (see the new item in pakset), I want to bring it to the game"): BusAir, Dinarica's private airport line Hlavní nádraží –
  Hradčanská – Letiště (since 26 Oct 2026), has a card after the 103xxx lines. Its timetable comes from the CIS JŘ bus JDF export
  (state `jdf_lines`: one line's files, the trips that run on the service date by fixed codes and time codes, PID stop names),
  its bus from what is known (no PID records or live map): a car the registers lack is described in the state
  (`observed_buses[L].buses[].vehicle`: type, length, pak object). It is a line to build; the "PID bus lines" count leaves it out.
  A new pak object with no sheet is a hint of what the owner is about to ask for: read the pak's newest commits first.
- **Intervals over 60 are hand-set.** `runfit` searches 1440-divisors up to 60 only; a line every 120 (BusAir) falls back to
  "every 60" (twice the service). Use `schedule_overrides` with every 120 and check (real − 60 − 1) mod 120.
- **A headway that divides neither 60 nor 1440** (BB1/BB2 every 7 min): use the 1440-divisor with ≤ 8 slots that stays closest
  (every 48 with 7 slots: within 1 min). On a circuit, pick the slot sets of all entries together, so each bus makes its next slot
  at the turn (separate fits put the one 6-min gap on Delta's 2-min turn and needed 4 buses for the timetable's 3).

## Splits, branches, pools
- Where course (kurz) numbers mark a branch, split by range (Brno 5S = kurzy 21–27; Prague 17 = 1–17 / 21–37).
- Otherwise size each branch by need and pick the cars — prefer peak-only courses — and say on the sheet that the pick is a choice.
- **Before splitting a line into branch lines, read its vehicles' trips** (owner, 7 Nov 2026, Prague trolleybus 52: "you say 52 has two
  branches, courses show three, timetable say one, I am dissapointed. Study buses"). Where a live map gives trip ids per vehicle, follow
  each vehicle through the peak and say on the card what they do. Then size both ways: one Simutrans line over both branches only where
  it needs fewer vehicles than one line per branch (owner, 7 Nov: "if it needs more, keep it as two lines - just it was not clear"): 58
  is one line (13 against 7 + 7), 52 stays two (5 + 3 against 9) although its trolleybuses alternate. Two lines are shown the bus-sheet
  way ("If two lines, look how buses do it"): "N Simutrans lines" box up front with each line's label, ends and count; a heading row per
  line over its schedule entries and over its vehicles; not-needed vehicles once at the bottom, never under a branch heading.
- Spares: keep on the main line when the other branch is a reinforcement (Brno 8); split evenly between two full branches (Prague 22).
- **Short workings** are their own line only if they are a *peak trip*: ≥ 3 trips 15:00–17:59, no depot at either end, at least one
  departure 16:00–16:59 (owner ruling 28 Sep: Prague 3/9/22 shorts ending 15:38–15:47 are not peak trips), and they run alongside the
  main pattern rather than replacing it after the peak. Otherwise list "not a peak trip, not modelled".
- Bus branches (Ostrava rule): ≥ 6 trips 15–18 h, a 16:xx departure, no garage end; regular afternoon branches (≥ 3 trips each way
  13:00–19:00) are modelled too (owner on 23 Záblatí, 20 Oct). That window applies to Prague too (owner on 110 Třeboradice,
  30 Oct): a check over 15:00–17:59 alone misses hourly afternoon branches.
- **A row whose trips run a variant route says so in its note**: which stops, the running time used, the other trips of the
  row's direction, and where the game line differs (owner, 1 Nov 2026, Prague 329 via Květnice: "please do put the note there, so
  I know"). A variant that fails the branch rule stays in its row; the note is how the owner sees it.
- **A branch that is its own Simutrans line gets its own rows** on the card, every time. "Own Simutrans line" without
  values is not done (owner, 28 Oct, Prague 109 VÚ Běchovice: "Is it reasonable?" → "do include - and also for the other
  lines"). Give each branch its Every / Offset / Also at, interleaved with the main rows, and say what the split costs:
  separate Simutrans lines can't interwork, so per-line needs can add up to more than the card's one count (109: 5 + 3 vs 7).
  A branch with no game line yet (Prague 174 Luka, 191 Dědina) goes on the in-game change list as a line to build.
- **Say how many Simutrans lines a card is, up front, as the Ostrava bus sheet does** (owner, 30 Oct, Prague: "is 109 two
  lines or one? I am still unsure. In Ostrava, that was so clear."; "113 - is that one line, two lines, three lines - I JUST
  DON'T KNOW"). Rows interleaved in one table are not enough. On every branch card, put at the top: "N Simutrans lines", then
  per line its label (109A/109B), ends, **which game line it is typed into** (plain line: its game line; circuit: "in place of
  X + Y" or "X, extended"; a game line it makes redundant: "not needed"; none: "a line to build"), and its own bus count.
  Under the schedule, give each line its own heading row with its entries, and its own group of vehicles. Each game line
  belongs to exactly one Simutrans line, never two. The bus need is per Simutrans line, summed (Ostrava rule: circuits where
  they save ≥ 1 bus). Check the card at 390 px: an extra counter box in the header squeezed the route text.
- **A line that runs in the afternoon stays, and runs all day** (owner, 31 Dec 2026, Zlín 10, really only 12:40–16:18 and early in the morning: "10 based on rules definitely remains and should remain all the time"). Never offer to
  drop such a line to save vehicles, not even when every stop of it has another line.
- **One card per real line, under its real number; a branch never gets a card or an invented number of its own** (owner, 31 Dec 2026, Pardubice
  "1D": "Is that real?" … "Why is it not a branch of 1? Like we do literally everywhere else?"). A branch is named after its end ("1 Dražkovice") inside
  the line's card. Coaches too (308 to Ostrava, Frýdek-Místek and Olomouc). The number is the one on the bus:
  a real number with a letter stays (11R in Hradec Králové, E50, x75). A bus that runs through two lines keeps its own card, named by both real numbers (58+78, 75+78). Where the
  source sheet has separate cards, `kraj/build.py` joins them: group key `join` (`kraj/README.md`). Joining changes no typed value, so a built line has nothing to type.
- **Prague bus cards 100–108 are no longer frozen** (owner, 2 Dec 2026: "100-108 are not frozen - you know have the change
  detection rule which superseded"). The 30 Oct freeze ("Never change lines 100-108") is replaced by the built-line register:
  they are rebuilt like every card (state `frozen_cards: false`), and a change to a built one goes on the change list.
  The 29 Sep state keeps the freeze so it still rebuilds its published sheet. 102 and 103 are one circuit each, as the save runs
  them, on the real 4 and 5 buses (owner, 2 Dec 2026): a bus count the owner sets over the 2-min turn rule goes in `simlines.need`
  and the card says what the rule would give.
- **Branches sharing a terminus must interleave** as the real timetable does (owner, 20 Oct: "if the real timetable interleaves, you
  should interleave. I thought that is the whole point?"). Fit them together on one interval; scan for bunching at shared termini
  **and** at junctions/intermediate stops (23 at Rychvald, rozcestí), and across different lines on shared trunks
  (`check_trunks.py`, `check_cross_lines.py`, `space_corridor.py` in ostrava-bus). Fix only model artefacts, not real bunching ([bus rules](bus-sheets.md), "Bunching that is real stays").
- **Regional companions of city lines** (owner, 30 Oct, Prague: "Definitley include those that share buses so we have a full list.
  Also those that are "proložené" like 113/333." / "Pool if they pool in real live" / "Include if they are interleaved in the real
  timetiable"). Three kinds, each decided from evidence, never guessed:
  - *through*: every trip of the regional line leaves a stop the minute a city trip ends there, and back (0 min, 100 % of trips): one
    through trip (Prague 174 → 301 / 352 at Luka, 186 → 396 at Vinoř). Test every city × regional pair; under ~50 % is chance at hubs.
  - *pooled*: the city line's courses also run the regional line in the vehicle records (several courses, not one bus on one day):
    its trips become rows of the city card and share its Simutrans lines (111 + 329, 161 + 312, 229 + 364 + 366).
  - *interleaved* (proložené): own buses, a long shared stretch (≥ 7 stops, touching the regional line's end) where its real departures
    fall in the city line's gaps: own card after the city line, with the merged spacing per stretch and direction.
  A pooled companion need not share one circuit with every branch: size every grouping of the card's branches and show the owner the
  options (buses against circuit length). Prague 111 + 329: the owner took 7 buses with two short lines over 6 with one 8-entry
  circuit ("too stretched"), for 111 only. Put the buses the records show on a companion (přejezd notes) on its Simutrans line.
  One bus on one day is not a companion (owner left 157/327, 157/331, 215/326, 161/355 out). Fit every row to the real minutes and
  give every regional peak branch its rows (333 Zvole). The owner knows their save: if they say a line continues another, look for
  the evidence that shows it rather than doubting it (301/352: "why don't you know?").
- **A line with no record of its own is often run by another line's courses** (přejezd notes). Before designing its buses, take the
  other line's surplus courses logged going over to it; never mark real buses "not needed" on one card while inventing buses on
  the next (owner, 30 Oct, Prague 117 → 203: "isn't there something to consider?"). Check whether pooling the two into one
  Simutrans line saves a bus; if not, keep the schedules and move only the buses.
  Check it per line, not per pair: every line with no records of its own, and any přejezd course going into it, even one
  course out of three (Prague 242 → 243 was missed because the 30 Oct check listed only pairs where every course went over;
  owner, 21 Nov: "i have in game 242 243 connected, why don't you?"). A game line named for two lines (`100242/243`) is a hint
  too. A course logged going over every day is not yet a shared pool: check the live map whether any bus actually switches lines
  or any trip continues. 242 → 243 is just 242's course 1 being the 243 bus all day, so the cards stay separate and only that
  bus moves (owner, 21 Nov: "no bus switches lines, no continuation? if yes, split the cards"; state `records_move_first`). The
  save's combined game line is checked on the card of the line whose route it mostly runs (state `game_pid`).
- **Shared pools** (one Simutrans line for two real lines, e.g. Prague 5 + 6; or two lines from one pool, Olomouc 3 + 5) are the
  owner's modelling choice: mark them, with the real share that runs through. Don't pool silently; offer it.

## Designed vehicles, spares, "never ship without vehicles"
- **Never publish a sheet without vehicles on its lines** (29 Sep: "you are missing the vehicle assignment to lines"). Fill every
  line in this order: observed data (even post-peak sightings, marked provisional) → other days' records → designed vehicles.
- **A line with no deployment record takes the buses seen on the PID live map** on a working day (state `observed_buses`; owner, 1 Nov
  2026, on 318: "I am sure 318 runs some articulated buses - either now or when you have evidence, tell it to rewrite"). Count the
  buses on the line around 16:00, each on the Simutrans line of the branch it ran most in 15:00–17:59, and list the rest of the buses
  seen there as not needed. A bus missing from the register is listed but not counted. Pool with the line whose course numbers
  the buses carry only if they actually swap between the lines in the peak.
- **Designed vehicles get real car numbers** ("fetch older records and use real car numbers"): from the line's own history, active,
  home depot, main type, and not out anywhere that day (check the day overview/live feed). Mark "designed, not recorded" with the
  date of the history record. If history runs out: free active cars of the line's own types, then the operator's usual types.
- **Roster coverage:** every vehicle type in the line's full roster (history + logged) must be represented among the vehicles used.
- **Spares "not needed"** (owner, 29 Sep, covers logged surplus too): keep exactly the need counted — one of every roster type first
  (most frequent first), then drop afternoon-only duties ("odpoledne"), then the highest kurz numbers. A substitute bus on a
  trolleybus line goes first. Show the rest dimmed at the bottom of the card as "not needed", excluded from all counts, depots and
  pak totals. Code: `brno-trolleybus/scripts/common.py` `mark_spares`; `praha-bus/scripts/04_courses.py`.
- **Fleet-wide coverage** when the whole roster is designed (Most–Litvínov bus): every fleet type **and livery** appears on some line,
  weekend-only cars marked "normally weekends only", articulated only on lines that already run articulated; per-line needed vs
  assigned table.
- Type history: leave out late-evening/night course groups and keep coupled pairs (owner, 18 Oct, Ostrava 7: "solo trams are not
  working on line 7"; "Make sure your research is correct"). Look at raw records by course group before trusting a type share.
- Owner type choices override observations when given (Ostrava bus `config.owner_types`: Urbino 10 on 50 and 40C).

## Changing a published sheet (the owner has already built it in the game)
- **Check what is built first**: `pnpm built <sheet>` ([in-game.md](in-game.md)). The rules below apply to built lines and to
  sheets that are not recorded. Lines the owner has not built may be redesigned freely.
- **Fewest moves.** Rebase on the published roster and swap only what's wrong (`ostrava/scripts/04b_rebase.py`,
  `praha/scripts/04b_rebase.py`). When needs drop, mark extras "not needed (park it)" rather than reshuffling.
- **Change sheets** for network changes (Prague, 13 Oct): keep the trams already in the game, move as few as possible, show what changed
  per line, new lines in full, only the trams that must change visible, everything else folded (`assets/page_changes.html`).
- **Always end with the list of in-game changes** (owner, 22 Oct): per line and terminus entry, old → new Departure every / Offset /
  Also at, and every vehicle to add/remove — including earlier changes in the session the owner may not have entered yet.

## Pak objects
See [pak-objects.md](pak-objects.md).

## Timetable data rules
- GTFS: use calendar + calendar_dates of the service day. Keep the feed's export date in the raw folder name.
- JDF (CIS JŘ): among line versions valid on the day, the latest "valid from" wins, ties go to the shortest validity.
- See [../sources.md](../sources.md) for every feed and its quirks.

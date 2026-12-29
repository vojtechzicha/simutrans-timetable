# Simutrans fork: schedule fields and how sheets fill them

Every sheet ends in values the owner types by hand into their own fork of Simutrans 122.0. There is no import.
These are the facts about the fork and the conversion rules every sheet (city, bus, rail) follows.

Source of the engine facts: the engine sessions (`simutrans-122-0-*`, repo `~/Developer/github-vojtechzicha/simutrans-122.0`,
its `CLAUDE.md` has the "Coupling trains" section). Engine questions go to an engine session, never to the pak session.

## The fields (per stop entry, Scheduling tab)

| Field | Meaning |
|---|---|
| **Departure every (min)** | The interval. `0` = no timetable at this entry. |
| **Offset (min)** | First slot; must be `< interval`. |
| **Also at (min)** | Up to **7** extra offsets → at most **8 departures per cycle**. Cannot change the route. |
| **Leave up to (min late)** | Default automatic (half the gap). Rail sheets use 30 at headways over 60. |
| **Line number** (Board tab) | Shown on boards and signs from this stop on, until a later stop sets its own; None = no number. `Ex1/R62` shows both in turn. Without any text the number comes from the line's name (`[M7]`). Train cards say what to type in their Line number block ([rail rules](rail-sheets.md)). |

- **Fewer than 256 entries in one line's schedule** (owner, 11 Dec 2026), both directions and waypoints counted. Check it on every long
  circuit and through line.
- Only works with the calendar on (`minutes_per_month`; the owner plays at 480).
- Whole calendar minutes only. Never show ½ minutes; round down like the printed timetable.
- Use an interval that divides 1440, or the pattern restarts at midnight. Prefer intervals dividing 60.
- Spacing within a line is automatic: each slot goes to one vehicle. No per-vehicle offsets.
- Lines do not coordinate with each other: interleave them by choosing offsets.
- JSON export of a save: `simutrans -load NAME -export FILE.json` (ask the engine / fleet desk session; the game must be closed).

## Offsets: where minute 0 is

- **Rail and every interval that does not divide 60:** offset = **(real time − 60) mod interval** — "odd hours first".
  With interval 120, offset 4 = L:04 (odd hours), offset 66 = S:06 (even hours). User-confirmed for 120 and 240 (8:08 → 188).
- `mirror/pipeline/README.md` still says offsets "count from midnight": that wording predates the owner's 3 Oct correction —
  **this page wins**.
- **The game itself counts from midnight; the owner counts from 01:00 on purpose** (owner, 4 Dec 2026: "I count differently
  than the game - you know this from rules"). So a departure board in the game shows every-120 / 240 / 480 slots an hour off the
  sheet's real-minute labels (Offset 2 every 120 = 00:02, 02:02 … on the board). That is expected: compare a save or a board
  with the sheet's typed values, never with its clock labels, and do not report the hour shift as a fault.
- City sheets with intervals dividing 60 are unaffected. A 20 Oct 2026 bug in the shared Ostrava `loop_shift` ignored the 01:00
  origin for intervals like 40/45/80/90/120 — check any sheet using such intervals.
- **Every city pipeline uses `(real − 60 − 1 at loops) mod interval`** (fixed 25 Oct 2026 in the Brno, Olomouc, Plzeň, Praha and
  Most–Litvínov copies, which still counted from midnight; the Prague metro / ferry rows too). After any change to a typed value,
  run `pipeline/audit/city_systemic.py`: it reports ORIGIN, RANGE (> 8 slots, out of range), FOLD and RATE (ends at different
  rates) for every city pipeline. Every flag must be fixed or explained. Known false flags: ORIGIN on entries marked
  `loop: false` (it assumes a loop; e.g. Ostrava bus 41 at Hrabůvka, Poliklinika), and its "approximate" counts include
  automatic fits that hand-set rows replace on the sheet (Ostrava bus `odis.json` fits, the town sheet's `line_overrides`).
- **The game was typed before that fix** on the Praha and Brno trams (counted from midnight; 19 Dec 2026 live snapshot). The owner
  keeps 01:00 everywhere: `kraj/tram_count.py` lists old → (old − 60) mod interval for every timed entry of a built tram line until it
  is retyped. Before changing how values are counted, compare the game itself (live viewer `localhost:13390/api/snapshot.json` or a
  save export) and put every built line whose typed value moves on the change list.
- **Fold evenly spaced slots:** never write "every 60, Offset 17, Also at 47" — it is "every 30, Offset 17". A shared interval
  from interleaving must be folded back per row before output.

## Loop termini (smyčka) — the −1 rule (owner, 28 Sep 2026)

- A vehicle departing a **loop** is set **1 minute before** the real departure, so it clears the loop on time.
  Offset and each Also at become `(real − 1) mod interval`; the interval is unchanged.
- **Stub and turn-back termini keep the real minute.** Through stops keep the real minute.
- **The game decides what is a loop, not reality.** Praha Lehovec, Náměstí Bratří Synků and Čechovo náměstí are loops in reality
  but not in the owner's game, so trams leave them on the real minute (owner, 19 Dec 2026; `praha/assets/termini.json` kind `other`).
- Every sheet says this visibly and shows the real minutes under the typed values ("real N" subtitles). Work the subtitle out
  from each typed value (+1 at loops), never by listing fit order — that mislabelled patterns wrapping past :00.
- Trolleybus sheets treat every terminus as a loop (block turns included). Bus sheets (Ostrava, ODIS): all termini −1.
  Rail termini keep the real minute.
- **T stop (the fork's terminal stop type) keeps the real minute** (owner, 2 Dec 2026, 318 Trnová: "Because it is T type, it
  uses real not offsetted departure"). The save export shows it as `stop_type` 1. A card row for such an entry gives the real
  minute ("T stop · real minute"; Prague bus: read from the save export's T stops, or a hand-set row's `t_stop`), and a change
  list compares it with the real minute. Only where the save has a T stop: other termini keep the −1 rule.
- Watch for text like "no loop" in source data — it once made the rule catch a through stop (Prague Nádraží Holešovice).

## Which entry carries the timetable

- The entry the vehicle **leaves from** (the boarding stop of a loop).
- Set timetables on termini and on timing points only.
- Buses: time the **terminal**, worked back from the knot (terminal departure = knot time − running time); the knot itself gets no
  timetable. Trains: time the stations where they wait (see [rail rules](rail-sheets.md)).

## Fitting real departures to the fields

- For each terminus and destination, take the longest stretch of the (line's own) afternoon peak that one interval + offset +
  Also-at set reproduces **exactly**. Clip to the pattern's first and last real departure; < 2 departures is never a fit.
- Prefer the simplest pattern (fewest slots, then shortest interval) among fits covering ≥ 80 % of the best.
  Prefer intervals dividing 60, then dividing 1440.
- De-duplicate candidate runs on (slots, start, end), not on the slot set alone (bug fixed 28 Sep in every `runfit` copy).
- Anything approximate is labelled with its largest deviation, and listed for the owner to check with the slower alternative.
- **Both ends at the same rate.** Unequal departures/hour at the two ends of a line cannot run in Simutrans (Ostrava 4, 18 Oct).
  Pair each A→B fit with its B→A fit; if rates differ, try every candidate rate on both ends (`ostrava/scripts/lib.py` `plans`).
- Merge near-duplicate slots 1–2 min apart (one drifting departure); a row needs ≥ 2 real departures per slot.
- Prefer the line's exact own pattern over an approximation caused by folded variants (`lib.exactify`).

## Separate lines, branches, short workings

- Short workings and branches are **separate Simutrans lines** (Also at can't change the route); their offsets interleave.
- Exception: a line whose vehicles alternate between branches is one line with the shared terminus in the schedule twice (Plzeň 4).
  This also covers a branch too thin for the branch rule (under 3 each way 13:00–19:00) when the one bus alternates: PID
  483 (owner, 4 Dec 2026, "half and half?"): Vranovská Lhota in odd hours, Chocerady only in even hours, every 120 — not every
  trip extended to the branch end. Closer to the real service, and the short hour gives the bus its slack.
- Path variants (one direction, two paths, alternating) → one circuit line out on one path, back on the other (`lib.path_variants`).
- **Depot runs are never modelled** (except rail depot ends the owner asked for, e.g. Praha/Brno odstavné nádraží 15 min).
- Through-running is one line only if every vehicle runs through.

- **The two directions of a line need not join up** (owner, 11 Dec 2026: "two halves btw do not have to join up - there is always
  possibility of no passengers change - I am open to it if it is realistic"): a bus may end at one stop, let everyone off and run empty
  to the stop it starts from (Olomouc 28 ends at Tržnice, plocha and starts at Tržnice). Use it where the real buses do so, and only
  if no stop loses its only service in one direction. The card's stop list marks the last stop "everyone gets off".
- **Check the operator's line map before calling a line a loop** (owner, 21 Dec 2026: "if it is real, go to C"). A line named
  "A – X – A" can still end one stop short: Mladá Boleslav C ends at 9. května u parkoviště and B at autobusové stanoviště, and DPMB's
  line map (dpmlb.cz, Schéma MHD) prints those as the ends, with the start stop next door. Real working wins: All off at the end, empty
  run to the start. Evidence: the arrival-only last stop in the JDF and the operator's own map, not the line's name.

## Daily lines: forbidden for regional buses

- Owner, 20 Oct 2026: "I don't like 1440 lines - in game that is not found. 8 hrs should be the very maximal interval (still not
  preferred)… we can bend the reality a bit." Never every 1440 or 720 on bus sheets; max 480.
- Rail sheets used 1440 + Also at for sparse lines in the archived MD-CR v3; avoid it in new work.

## Coupling (rail)

- The fork can couple trains: the **joining** line's entry says "Couple with X, wait up to N min"; trains part at the first stop
  where their next stops differ. Only the joining line carries "Couple with". Coupling ignores pak constraints.
- Reference designs: R18 + R18 Luhačovice (`local-rail/build_r18.py`), S4 Ústí + 2nd unit to Kralupy (`build_s4.py`). The unit
  line must list the same stops as the line it rides with (next-stop rule) and coupling offsets must match.
- **A train waits for its partner whenever it stands alone at a coupling entry**, whether or not one is due: the joining line at its
  own entry, and the other line at any entry at that station with the same next stop. So both lines get **the same interval**. Where
  one runs more often than the other, type its whole round over the longer interval and set "Couple with" only at the one entry where
  the partner really comes (018 Vysoké Mýto with 018 Litomyšl, both every 180). Read in the engine code on 11 Dec 2026, not yet
  tried in the game.
  A circuit that couples only on some of its rounds is split: the trains that couple get a line of their own with the partner's interval (210, 29 Dec 2026: two of six trains).
  **A circuit that calls twice at the coupling station with the same next stop carries the "Couple with" itself**, at the one entry where the partner comes. S8 and S88 both go on from Praha hl. n. to Praha-Vršovice: as the
  other line, the circuit would wait for the partner at its S88 entry too. The unit line then leads. **Tried on a copy of the save**
  (29 Dec 2026, 16 hours): coupled 5 of 5 times and left on time, parted 4 of 4 times, no wait at the S88 entry, no other line later. The leading unit left for the depot at once, although the other train stood behind it.
  Partner 22 min late: they leave together 4 min late; 40 min late: each goes alone, and the next pair is normal.
  **Exception, a once-a-day extra unit on an hourly line (JMK S2 and S3, 19 Dec 2026):** the hourly line carries "Couple with
  <unit line>, wait up to 1 min" at the one station, and the unit line (every 480, one train, its made-up legs labelled) is the
  primary and leads. The hourly trains then leave at most 1 min late in the hours without the unit and make it up at the next timed
  stop. The other way round (the unit joining) the hourly primary would leave alone every hour and hand its missed slot to the unit
  line (`add_missed_coupling`), the fault that sent R18/1 out late. Read in `simconvoi.cc` (`expects_partner` has no slot check);
  try it on a copy of the save until the trains have gone round twice before the owner types it.
- **Tried on a copy of the save** (15 Dec 2026, R10 Trutnov + R10 Hradec coaches, 21 game hours): the pair parts at Hradec Králové, the coaches wait there and
  leave with the next through train on time, although that train comes in from the other side and onto another track (the game moves the coaches behind
  it, so that track must hold both).
- **The primary always leads, the joining line always rides behind it**, in both directions (reversing at a terminus does not swap them). Wanted order
  "electric, its coaches, diesel, its coaches" = the electric line is the primary and the diesel line carries "Couple with" (R18).
- **R10 has that order since the engine build of 17 Dec 2026** (coupling fix 4677911, installed with 17eef53). Before it, with the diesel line joining at
  Hradec Králové, the returning train came in before the outgoing one had left, got another platform, and the two stood out the max wait and left
  separately; and once a primary had left alone, each next joining train took its missed slot and left at once beside a waiting partner. R10 Trutnov
  (R10/1) now carries "Couple with R10/1a" at Praha ONJ (wait 10) and at Hradec Králové towards Praha (wait 30); R10 Hradec coaches (R10/1a) leads.
- **"Leave up to" must be typed where a train waits long**: without it a slot stays open for half the interval (60 min on every 120). R10/1 reaches Jaroměř 38 min after
  a slot, took it and left after 1 min instead of 83; with 30 it waits (same test).
- In the game, all-stops trains run faster than reality: give long all-stops runs intermediate timing points at stations with
  passing tracks.

## Which slot a train takes (slot slips, 17 Dec 2026)

A slot is only "offset mod interval", so a train arriving at a timed stop cannot tell "5 min late for :33" from "25 min early for
:03". Where a planned stand is at least *interval − Leave up to* (S9 Milovice: 17 min on every 30 with the automatic 15), the train
leaves one slot early. The line then has a train too many for its slots, and somewhere a train stands a whole interval every lap
(S9: every train 30 min at Praha-Vysočany). The state is stable: it does not end on its own. Found map-wide (12-hour run, 17 Dec).

- The owner does not want a short "Leave up to" (a genuinely late train would skip its slot) and no new field to type.
- Engine fix approved by the owner on 17 Dec 2026, for every line type (buses too, they will get timing at both ends later),
  installed the same day (engine commit 4f9bcd5; 64 scenarios pass; checked on 12-hour runs of a copy of the save):
  - **Rule A:** a train never takes a slot that opens at or before its own slot at the previous timed stop (S99 Benešov,
    S45 Kladno, RJ2 Budapest).
  - **Rule B:** at a Terminal (T) stop, when the line's trains × interval exceed the shortest circuit its offsets give (a "hidden"
    interval, S9: 8 × 30 = 240 against 210), a train that arrives just after a slot without bringing that delay waits for the next
    slot. A line with no hidden interval keeps leaving late, as today (R41 Kolín).
  - **Rule B allows one minute more than the train's own delay** (`simline.cc`, `is_own_slot`: `at - slot > carried + 1`; read 28 Dec 2026). A train that comes in exactly one minute after a departure may still
    take it, turns at once and stands a whole interval too long at the other end, on every round. No departure is missed, so a check for missed departures does not show it (Ex7 České Budějovice: 2 h 41 min at
    Praha instead of 41). Where a card's train comes in 0 or 1 minute after a departure at a Terminal stop with a long stand, the card needs a start sentence: which train is put where, and when. "Also at" lines have
    no rule B. When such a line is changed while its trains run, it can settle a departure late; the card then says that the trains are placed again as at the start. Not a short "Leave up to": the owner does not want it
    (first point above), and on 270 Lanškroun it did not even hold (46 of 200 random starts still settled wrong; IDS JMK, Pardubice, 28 Dec 2026).
    Test of stands from any start: `registers/JHC/try_changes.py --starts`.
- Both need correct train counts: a line with more or fewer trains than its card still misbehaves (S65, S75, R41 on 17 Dec). That is
  the save, not the rule (owner: their misbehaving is proof the rule works; he corrects them in the game, so they are unmarked as
  built). The rules work from the first lap after loading: the anchor is saved since save 122.13.
- Sheets: long stands belong on T stops; a timed long stand on an ordinary stop is not covered by rule B.

## Terminal stop type

- The fork has a terminal stop type that lets one circuit line serve a long and a short line turning at the same station
  (cuts long main-station stays). Use only if the same vehicles really run both parts ([rail rules](rail-sheets.md)).

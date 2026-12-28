# Bus sheets: city, small-town and ODIS regional

Applies on top of [city-fleet-sheets.md](city-fleet-sheets.md). The step-by-step method for regional lines is
`mirror/pipeline/bus-schedule-method.md` (owner's method, 20 Oct 2026) — read it in full before any regional or small-town sheet;
its "Checks before publishing" list must pass. A worked example: `mirror/pipeline/ostrava-bus/method-check-odis-2026-10-20.md`.

## Two kinds of bus line — pick the rule set first

| | **Big-city local lines** | **Regional lines + small-town networks** |
|---|---|---|
| Where | Ostrava DPO, Prague, Olomouc, Brno, Plzeň, Pardubice (all trams/trolleybuses too) | ODIS regional (all `odis-regional-*` sheets), Havířov / Karviná / Orlová town lines, Pelhřimov (MHD + VDV lines) |
| Model | the afternoon peak + the line's unique stops | the whole day read at core points, repeating interval |
| Off-peak single trips | listed, **not** modelled (Ostrava 22 evening run "would be a mistake to model") | bent onto a repeating slot ≤ 480, or folded into the line they belong to |
| Exceptions | ask the owner, with trips, interval, bus cost and coverage effect (Ostrava 57 every 480 was an approved one-off) | — |

Owner, 20 Oct 2026: "Ostrava/Prague/Olomouc - these big cities don't use the method. Only smaller ones like Orlova/Karvina do use it."
If unsure whether a town is "small", ask. Before applying a rule forwarded by a peer session, check it is meant for this kind of line.
**Depot runs are never modelled**, in either kind.

## The regional method in brief (owner's "Ex4" method)
Owner, 20 Oct: "Look at how I did in the save game Ex4 — there is also a very irregular service, but I defined it in core points,
created a repeating interval and it suddenly made sense." (Ex4/1 every 240, Ex4/2 and Ex4/3 every 480, one line per destination,
timed only at core points.)
1. List every trip of the whole operating day (5–23).
2. Choose core points (termini, main knots).
3. Read each trip at the core points it passes, not its start/end.
4. Find the repeating interval at the main knot.
5. Give each destination variant its own Simutrans line on a longer interval (240/480), offset so they don't coincide. Where a variant
   takes one hour of an hourly line, the main line runs every 480 with seven slots and the variant takes the eighth.
6. Time the **terminals**, worked back from the knots: terminal departure = knot time − running time; the knot gets no timetable
   ("Time the Koukolná branch from the terminal, just calculate the departure so it is in correct time in the knot"). Buses, unlike
   trains, wait only at terminals.
7. Both ends at the same rate, balanced.
8. Fold sparse lines into the line they belong to (503 as 504's Důl Lazy leg; 513 carried by 514).
9. Every stop on a Simutrans line (coverage).
10. Size from the pattern.
11. Review by hand; list what is doubtful.
No every 1440 / 720 — max 480 ("we can bend the reality a bit"). Shift-change lines every 480.

## Stop coverage (owner, 20 Oct: "501 is the only line running to Dětmarovice, how can we not model that?")
- Before publishing any bus sheet, run a sheet-wide coverage check: every stop served 13:00–19:00 is on some **modelled** Simutrans
  line (the most common sequence of a scheduled direction — not just some trip of the line), or listed with its reason.
- Per card, list the trips that are on none of the line's Simutrans lines.
- Rotating buses, rings across two line numbers (401/406), sparse unique branches: hand-set circuits (`config.line_overrides`,
  Ostrava 41 precedent).
- One Simutrans line per real line; offer pooling as an option, never pool silently.

## Hand review (owner, 20 Oct: "Is the lines the best schedule that fits my intent (not necessarily the scripts)?")
- A scripted fit is a **draft**. Before publishing, dump each line's real peak departures per direction and how its buses chain
  trips, next to the suggested rows, and judge every approximate row.
- On a regional sheet, no `at: 'auto'` row ships without the Step 4 test per direction (window slots = real ±1, ≥ 80 % of
  slots with a real trip within 3 min), written into a dated method-check file (owner, 25 Oct 2026: "that's the point of you
  doing it, so you'll not produce incorrect results"). The Opavsko Hlučínsko lines 281/282/290/292 had all failed it.
- **Outstation lines:** where buses sleep at the far ends (Hať garage, Třebom, Strahovice…), the afternoon sends more buses
  out of the city than come back, and Step 5b can't pair them. Time the line both ways at the inbound rate and list the extra
  peak departures (buses going home) as off the pattern. **No empty-return lines just for frequency** (owner, 25 Oct 2026:
  "Unless those empty runs add something really needed and specific, don't add them just for frequency"): in the game a line
  repeats all day, so an empty return shuttles back every period. Add one only for something specific, e.g. a stop nobody
  else serves (387, 543B). Pick which departures fall off by the plates and by the waits (290: 16:19 off, not 14:59, needs
  4 buses instead of 5).
- **Read the inbound rate where the extra trips turn, with every trip that passes there** (owner, 3 Nov 2026: "381 you haven't
  done the Zásmuky branch. That is not off the pattern … I clearly see 381 runs Zásmuky/Čáslav switching"). 381's Háje :30
  trips to Zásmuky were filed as garage buses going home because only one trip *starts* at Zásmuky towards Prague; the
  Kutná Hora → Háje 13:40 and 14:40 pass Zásmuky at :21, so the branch runs 4 out and 3 back 13:00–19:00 and is its own line
  (381 Zásmuky every 60). The outstation rule applies only to what is left after this reading; ≥ 3 each way at a repeating
  minute is a branch (the 20/30 Oct rule). `pipeline/audit/passing_check.py` (run by PID `run_oblast.py`) lists, per line,
  the afternoon trips no slot passes, read at every stop; every EACH WAY flag gets a model change or a reason on the card.
- **"Buses going home" needs the counts and the plates** (3 Nov 2026, the owner asking about 402): write the reason as the
  counts at the turning point (out N, back M that no slot passes) plus what the buses did on the live map (they end their
  day there or run on to another line), never as where trips start. 402's Roztyly → Zruč trips are the true case (at Zruč 3
  out, 1 back; 7925, 7671 and 7672 left Zruč that morning and end their day there). Buses that come back empty for their
  next run are peak extras (340 :23 / :53, 371, 370): still off the pattern, but the card says so. PID: `scripts/plates_check.py`
  (run by `run_oblast.py`, `audit-plates.txt`); every CHECK line gets a verdict.
- **Forks past the reading point:** a leg read at a midpoint (`core_to` short of the terminal, or a `knot`) counts trips
  wherever they end, so Step 4 can pass on another branch's trips. 292 was read at Píšť, Mýto and its two Ostrava slots were
  Strahovice trips on a line that ended at Chuchelná (owner, 25 Oct 2026: "half of the services going to Chuchelná, half
  going to Strahovice, kaple - but you model as one line?"). One Simutrans line per end (Step 5, `notvia` for the other
  end); a knot may mix trips that start on the line's own path, never trips of another branch. Pick the town end the slot
  trips use (314: Revoluční, not the station). Run `pipeline/audit/branch_check.py` and `path_check.py` after any change;
  every flag is fixed or explained on the card (`pipeline/audit/branch-check-2026-10-25.md`).
- Whether a line is in the game is in `data/built.json` (`pnpm built <sheet>`, [in-game.md](in-game.md)). A sheet not recorded
  counts as all built.
- A sheet the owner may already have in the game is rebuilt with `keep_roster` (Ostrava bus; regional sheets' shared
  04_roster step 6): published buses stay on their line wherever they are still evidence for it.
- A hand anchor never hides an approximation (3 Nov 2026, 369): if the builder's own window shows an empty slot, the row is
  approximate and goes on owner_checks with its slower option, even when another window audits clean.
- A multi-slot row on a long interval (290: every 120, four slots each way) is fine when it is exact in the window and no
  simpler interval passes Step 4; put the simpler option on the owner checks.
- Label every typed value with its own real time, worked out from the value (+61 at loops), never by zipping two sorted lists.
- Seen artefacts: merged variant minutes made an exactly hourly line approximate; sparse-band fallback gave every 120 to hourly
  lines; a minimax slot rule moved :06 to :01; daily timetables for sporadic lines.
- Hand-set (`line_overrides` / `schedule_overrides`) where the main pair alone fits exactly or one bus runs a fixed sequence.
- Doubtful rows go to a "To check" list at the top of the sheet with the slower option and its bus cost. Never silently pick the
  busier pattern.

## Live observation (vehicle day)
- DPO (Ostrava) and the ODIS live map have **no history**: poll on the vehicle day over the peak, with the machine kept awake
  (`keep_awake.py`, start the poller detached). The 30 Sep Ostrava poll lost half its peak to sleep.
- Buses swap lines all afternoon: each bus fills one Simutrans line it was seen on, by augmenting-path matching (HKO `04_roster`).
- ODIS sheets must not double-count a bus: each later sheet excludes plates counted by earlier ones (build order:
  Ostrava Hranečník cards → Havířov/Karviná/Orlová → HKO regional → TFJ / Opavsko / Novojičínsko / Bruntálsko).

## ODIS regional sheets specifics
- Scope = kraj contract area by **licence prefix** (912 Havířovsko, 873 Karvinsko, 874 Orlovsko, 871/863/864/861 TFJ, 902/903/904 +
  905 MHD Opava, 883/882/884 + 886/887 Novojičínsko, 852/853/854 + 856/855 Bruntálsko). Lines shared between sheets are listed and
  linked, not repeated (see each README's "other_sheets").
- **Hub sections on the Ostrava sheet** ("All lines at <stop>"): Hranečník's ODIS lines are modelled there (20 Oct, before the
  regional sheets). For a hub added later (sad Boženy Němcové, 25 Oct 2026), lines a regional sheet already models are shown as
  that sheet sets them, read from its derived data, and linked; their buses stay counted there (`ostrava-bus/scripts/08_hubs.py`,
  `config.hubs`). Moving a line between sheets is the owner's call: it changes two sheets and the in-game lines.
- All five run on `odis-regional-hko/scripts` with `--base odis-regional-<x>`; each sheet's config is written by its
  `authoring/*_spec.py` + `*_config.py`. Edit those, rerun them, then the pipeline.
- Short diversions → regular timetable; long diversions (to Nov/Dec) are modelled as run, or put to the owner as a choice.
- The save's old ODIS lines (800xxx) predate the fork and **are wrong** ("The OLD lines ARE WRONG THO - I am redoing it"): the
  sheets are the target; don't fit to old convoys and don't apply "fewest moves" to them.
- Town lines use `VZ-MHD<Town>` objects only; regional (kraj livery) buses use `VZ-ODIS-bus`. `CZ-ODIS` / `CZR-ODIS` are only for
  the old save.

### ODIS, 22 Dec 2026: the whole Moravskoslezský kraj
- **Read every licence of a line number.** A line can have two or three operators, each with its own licence and trips: nine licences of Novojičínsko's own lines were on no page (379 had 7 and 5 real
  buses, the card said 4 and 3), because the scope went by the operator the old sheet had. Check over the kraj: every licence with a trip on the day is used by the page that has the line's card.
- **Run-ons "bez přestupu":** "Which run-ons are typed" below (owner, 22 Dec 2026). Never string leftovers of three or four lines onto one bus.
- **Interval:** the plainest one that gives at least the real number of departures each way and is nearest to it. Three or fewer trips each way: exact, every 480.
- **Side lines** (one bus, every 480) only for an end or stop the main line does not serve, for shift, factory and school trips, or a real peak bus. Not for minutes.
- **One bus, one line over the whole kraj:** `registers/MSK/roster.py` hands out buses to all pages at once from the live map (`live.py`). A bus seen on the line first, then a free one of the
  same garage, type and paint, then one more of the kind the line had. Prototypes, pool and stored buses stay out. Lines built in the game keep their buses (`pin.json`, GAME); the two exceptions are in [in-game.md](in-game.md), "A newly recorded bus on a built line".
  And over the other kraje (session ruling, 22 Dec 2026): five Olomoucký buses already stood on the Brno coach and Třinec pages. `registers/OLK/roster.py` drops every plate printed on another kraj's page before it hands out buses.

## PID regional sheets specifics (1–3 Nov 2026)
Owner, 1 Nov 2026: "Do the full PID. Divide it per "oblast" (like Mladoboleslavsko), all PID lines should be in." Pipeline
`pipeline/pid-regional` (README has every decision), one sheet per okres + "PID: all lines".
- **Oblast = okres by licence prefix** (20 Benešov … 31 Rakovník, first two digits). Prague-licensed lines (100xxx–104xxx) go to
  the okres of their outer end (first stop in a Středočeský municipality coming in from the far end); other kraje's lines and
  lines with no Prague end to the okres most of their Středočeský stops lie in. The card says why.
- **Same method as ODIS regional** (bus-schedule-method v4) for every line, the town networks (MHD Benešov, Kolín, Příbram,
  Říčany) included. The ODIS scheduler and audits run unchanged on PID data (`odis-regional-hko/scripts` with `--base`).
- **Every place is served, inside or outside the kraj** (owner, 2 Nov 2026, "Yes, serve every place"): a stop that no other
  modelled line serves gets a line, at most every 480, also when it lies in another kraj. A roadside stop of a village whose
  other stops are covered may be a coverage exception, all such stops collected in one owner check with their bus cost.
- **PID Haló-only places get a line** (owner, 2 Nov 2026, "Yes, model a line"): a village whose only afternoon service is
  the on-demand PID Haló gets a Simutrans line from its fixed trips, at most every 480.
- **owner_checks only for real choices** (the pilot's 13 were cut to 1): never re-ask what a rule decides (outstation rate,
  no empty returns, exact beats approximate, only-service lines, Step 5b, pooling as an option).
- **0-minute real turns** keep their real slots; `lay: 0` on the departing leg lets the need count them (assumes the fork's
  automatic "Leave up to"; to confirm with an engine session).
- **The save's regional lines are a check, not a base** (owner, 1 Nov: "I will swap them all, no issue"): 500 lines
  100300–100960 with 795 buses and almost no timetables; each card shows the save's line (missing/extra stops, buses).
- **Vehicles from the PID live map** (two working days polled), one matching across all twelve sheets; the Prague bus sheet's
  buses are excluded. Regional buses use the `VZ-Praha-bus` / `VZ-DPPraha-bus` objects as they are and `VZ-PID-bus` only for
  what those lack; a town line's bus in its town's own paint uses `VZ-MHD<Town>`, in PID paint the PID object
  (`rules/pak-objects.md`; `config.pak.rules` maps the live map's type text). An empty "Typ vozu" is the map's answer, not a
  failed window: the bus shows "?" until a later poll or the register names it. A bus whose register paint is no PID scheme
  (an operator's own colours, another region's livery, a full wrap) is requested, never put on the grey-red object (owner,
  3 Nov 2026, via the fleet desk: "If something exists in the real PID, it should be modeled... include more liveries where
  needed"); a bus with no paint in the register is assumed grey-red and listed for the fleet desk's photo check.
- **A republished sheet keeps its published buses** (keep_roster, 3 Nov 2026; owner, 2 Nov 2026 on the Prague bus sheet: "do
  not move vehicles in lines not affected if possible"): `04_vehicles.py` starts the matching from each sheet's
  `roster_published.json`. A published bus that is still evidence for its line never moves; a published designed bus is
  reserved for its line while it is free in the line's window. A published bus its changed line no longer holds goes first
  to that PID line's other Simutrans lines (340 split into 340 + 340 Masarykova: 340's two spare buses move across, nothing
  new is added). New or changed lines take free buses or designed ones. After
  each publish, copy `roster.json` to `roster_published.json`. v1 → v2 on 3 Nov: 2 bus moves on lines that already existed
  (340's two to 340 Masarykova).
- **A new timetable before the next poll** (13 Dec 2026, read on 3 Dec; owner: "The vehicles can remain from 2026 roster where
  possible, we'll do a sanity check once the buses are on the road"): the old polls name trip ids of the old feed, so every bus
  would lose its evidence. Freeze the old trips, map each to the new trip of the same line with the same ends and the nearest
  departure (`02b_live_map.py`, `config.live.trips_frozen`), and keep published buses up to each line's need even without
  evidence (`config.live.keep_published: "always"`, seen and designed alike). Test: no Simutrans line whose need is unchanged
  may change a bus. A line new since the poll shows how many buses are still to come. Undo both settings at the next poll.
- **A feed change is compared by exact hits, not only typed values.** Hand-set rows keep their typed values when the real
  minutes move 1–3 min, and Step 4 passes within 3 min, so a diff of typed values calls such a line unchanged (3 Dec 2026: about
  40 lines, from MHD Říčany 3 to 801 and 371). Compare each leg's exact real departures in the window with the old run and move
  every slot that left its real minute. Also check the export is complete: the 3 Dec export lacked most weekday trips of the
  Votice lines from 14 Dec while pid.cz had their full timetables; such lines are set from pid.cz and the card says so.
- **A change the export doesn't reach yet** (4 Jan 2027, Brandýs; read on 10 Dec): PID's article links draft timetable PDFs. Read them
  into the pipeline (`pid-regional` `config.drafts`, `02c_drafts.py`; Prague bus `01d_draft_feed.py`), say on the sheet which lines
  run on drafts, and put the recheck date in `workflow.md`. Compare the PDFs' trips with the export before trusting the
  announcement: 302 was announced as new times only, its timetable also has a new route.
- **A check that waits on vehicle evidence is settled by it:** when the live map confirms the sheet's choice (pooling 534+535,
  430+436, 433+434 on 2 Nov: run apart), the check becomes a sentence in the line's note naming the buses seen; it stays an
  owner check only if the evidence leaves a real choice, and a changed model is reported, never silent.
- **Work split:** one designer per oblast (`DESIGN_BRIEF.md`), then an independent line-by-line reviewer on Fable
  (`REVIEW_BRIEF.md`) against `kb/lessons.md`; designers run without `--final` in parallel, the cross-oblast coverage pass
  runs `--final` when all are done.


- **A transfer terminal on the way is a timing point** (owner, 3 Dec 2026, Ostředek: "a transfer terminal. I'd like to keep it in
  real game - aka have there scheduled stop"): the lines passing it get a timed entry there at the real minute (a through stop,
  no loop rule), worked from the slot plus the running time to it (`lines.json` `timed_stops`; the stop must be a core point).
  The card shows it as its own row; the stand layout comes from the village / engine session (stand bays, below).
- **Hubs, not dependencies** (owner, 4 Dec 2026, an intent rather than a rule: "use the 'anything timed' rule to just find the
  real hubs (not random dependencies) ... if we picked hub, all lines should be timed for there to be a chance for them to meet",
  "Don't hold later"): a stop is a hub where a bus waits on the timetable and another guaranteed line meets it in 3+ afternoon
  hours (35 in PID, `transfer_plan_2026-12-03/hubs.json`; dropped as random: Křelovice, Velvary, Mladá Boleslav, Jílové …).
  At a hub every bus line of its guaranteed connections gets a timed row at its real minute (`08b_hub_timed.py`). Stands are
  PID's own (owner: "we don't invent, but present the actual stand numbers and layout"): `08c_real_stands.py` lists each PID
  stand with its lines, the buses on it at once and where it lies; the cards' Stand column gives the line's PID stand. The
  earlier rules below (waiting lines only; own stand per waiting line) are superseded by this.
  **A bay holds one bus** (owner, 4 Dec 2026: "how can ostředek use 1 stand with multiple buses? That's why we had A1, A2 - I've
  tried"): a PID stand where buses stand at once becomes a row of bays (A → A1, A2; 2 → 2a, 2b; 1 = reached last, for the bus
  that comes in first); lines that never meet there share a bay. Judge each stop by what it is ("Loket is a točna, so no
  directions. Use your knowledge of the situation"): a turning loop with one PID stand is one row of bays; Ostředek and Divišov
  keep the owner's tested marks (hand-set `stations` entries with `hand`).
- **Only where a bus waits** (owner, 3 Dec 2026: "The waiting one should only count. Aka at least one line is waiting
  (different arrival / departure)"): a guaranteed connection alone is not a transfer stop. A line gets a timing point there only
  if it waits (arrival before departure on at least half its afternoon trips); a line passing on its minute gets none (524 at
  Hvožďany, 770 / 798 at Ostředek, 791 at Divišov). 44 of 195 connection stops qualify.
- **Only waiting lines get a stand of their own** (owner, 3 Dec 2026: "only waiting lines need custom stand, all others can
  share"): per direction, a stand for each line that waits there, then one shared stand for every line that only stops; the
  waiting lines take the low numbers (reached last), the shared stand the last. `pid-regional/scripts/08_stands.py` builds this
  from the village session's direction rows. Built lines that get a new timing point go on the sheet's change list (401 at
  Loket and Křelovice; 333 at Dolní Břežany on the Prague bus sheet).
- **Stands at a transfer stop** (owner, 3 Dec 2026): each card row at the stop names its stand, and the sheet lists every stand
  with its lines. Lines may share a stand only where they never meet there ("we can reuse those if they don't meet"); a
  terminating line waits in a layover bay, not on a stand ("the terminating lines have layover bay, so count with that"), and
  sets down on a stand that is free at that minute.

- **Through buses** (the 11 Dec 2026 rule "Through vehicles are modelled, always" below now comes first: one-way and two-sheet pairs are
  modelled too). As ruled before (owner, 4 Dec 2026: "model all based on all modeling rules you know of"): PID's GTFS `block_id` links the
  trips one bus runs; a trip of line A followed at the same stop by line B is a through bus
  (`transfer_plan_2026-12-03/through_pairs.json`). A through Simutrans line only where the buses run through both ways (3+
  afternoon trips each way) and every bus of that Simutrans line does: 340 ⇄ 359, 631 ⇄ 649, MHD Benešov 2 ⇄ 4 (343 ⇄ 344 and
  389 ⇄ 589 already were). One-way through running is a sentence on the card; a one-way through line would need empty runs
  back (Příbram 393 → 472 / 521: +4 to +7 buses), against "no empty returns". Lines on two sheets (354 ⇄ 662) stay two
  lines: a leg reads only its own oblast's trips. Hub chain after any design change: `scripts/08_hubs_all.py`.
  The stop where the number changes gets no time (`through`) when the bus runs straight on; where it waits there (switching, Svitavsko
  880 + 882, Orlickoústecko 904 + 907), the stop is timed like a terminus (11 Dec 2026), and a service with different roads out and back gets a route map
  and its stops in typing order on the card (`route_map`, `stop_list` in `lines.json`; owner, 10 Dec 2026, 340).

## Bus stations in the game (stand bays; owner, 29 Nov 2026)
- A road stand is one stop tile in one travel direction. A bus drives to the exact tile its schedule names, and only a choose
  sign moves it. Rows of plain through stands jam when many buses stand at once: a bus passes a standing bus only with the
  oncoming lane beside it clear. Bus stations with many stands at one time (a pulse) are built with the fork's **stand bays**
  (engine e68afcf): a bus loads parked in a bay beside its lane, the others pass, and it pulls out in front of a standing bus.
- A stand bay takes a bus arriving in its own direction (driving on the right). Put each line's stand on the kerb facing the
  side it comes from, read from the stops before and after the station; keep the real stand numbers (typed in the game) even
  where their order differs from the real station.
- Lines on one stand wait first in a waiting bay (Hold ending 10 min before departure); a line with its own stand waits in its
  bay. No set-down stop: passengers alight at the stand. A lane with stands on one kerb is one-way on every tile.
- Test the plan in the engine session's harness with the real lines, sides and minutes before the owner builds it (Pelhřimov:
  synthetic lines passed, the real ones first missed 5 of 49). Stand numbers and the bay plan go on the sheet.

## The whole country, per kraj (owner, 11 Dec 2026; plan in `kb/plan-per-kraj.md`)
- **Where the real bus comes from:** seznam-autobusu.cz read in the owner's Chrome (Claude in Chrome), wherever it has the line:
  `/vypravenost/cr` (regional lines of every kraj by licence), the town pages (`/vypravenost/mhd-…`) and the operators' fleet
  lists; then the live maps. Only a line with no record at all gets a designed bus.
- **A designed bus fits how busy its line is** (owner: "each transport agency has different length of bus; for the busy lines use
  the longest buses, etc. so it makes sense even if we do not now the real ones"): take the types and lengths the line's own operator
  really has (its garage there), and hand them out by line: the longest to the busiest lines, the shortest to the quiet
  ones. Busy is read from the afternoon peak (departures an hour, then the line's length and the towns it joins). A type seen on the
  line always wins, and a line keeps one length unless its records show several.
  **Who may stand in (Zlínský session's own rule, 22 Dec 2026):** the line's own operator first, only garages of this kraj, touring coaches only on coach lines, no low-entry or town bus on a coach line,
  the oldest types last, no bus that a published page of another kraj uses (`registers/ZLK/roster.py`, `fleet_build.py`). Then read the list of stand-ins line by line: a rule-true choice can still be absurd (a football team's coach on a village line).
  An object in another paint than the bus is a stand-in too: the page says "until then ≈", never shows it as exact.
- **No line name twice in a kraj (22 Dec 2026):** town lines carry the town ("MHD Uherské Hradiště 1"), and a number that two towns or two roads share gets its road ("940 Kroměříž – Chropyně"). `audit/kraj_check.py` point 4 lists them.
- **Through vehicles are modelled, always** (owner, 11 Dec 2026: "I am interested in přímé vozy across trains (splitting/uncoupling)
  and must be models, přímé vozy across buses (when one line changes the number) and these switching. Only limit - the number of stops
  must be less than 256"; before it: "\"arrive by 19, leave as 12\" is just the fun thing", "look across the republic where it makes
  sense"). Three kinds:
  - *trains* that split or join on the way, with through coaches: [rail-sheets.md](rail-sheets.md);
  - *through buses*: the bus runs on and only the line number changes (PID 340 / 359, Prague 186 / 396);
  - *switching*: buses come in as one line and leave as another (Olomouc 12 + 19, Prague 158 + 195).
  On every sheet, town or region, look for them at each terminus. Evidence: `Navaznosti.txt` `M` rows and GTFS `block_id` (the same bus
  runs on), arrivals of A followed by departures of B at a constant wait, a stop where A only arrives and B only leaves, "přejezd"
  notes, the same bus recorded on both lines on one day. National scan: `pipeline/audit/interline.py` (candidates; some are chance).
  Where the buses really do it, regularly in the afternoon, the lines become **one Simutrans line**. The bus count is not a limit any
  more, nor are two sheets (it goes on the sheet of the part with more stops); **the limit is fewer than 256 schedule entries in the
  Simutrans line**, waypoints included. A line over it is split at a stop where everyone changes anyway. The stop list says where the
  number changes, and the card gives both bus counts. Where only one direction does it, close the round the way the real bus gets
  back, if need be empty (fork-schedule.md, directions need not join up). A pair with no evidence stays apart: never invent one.
  Built lines: the change goes on the change list, never in silence.
  **Which pairs (owner, 18 Dec 2026):** every run-on in PID's own vehicle blocks (GTFS `block_id`; the second line leaving 12:00–20:00) is
  one Simutrans line. Turns seen only on the live map, even the same on every poll day, stay apart and are named on the cards (in PID
  there are about 300 of them, mostly pools at big termini). A planned run-on that cannot leave its line (the receiving line runs every 30,
  or on one circuit with another line) stays apart with that reason on the card. Count the pairs yourself before asking the owner: on
  18 Dec the per-area reports said "about 20 left" where the count was 99 planned and 406 in all.
  **Through or switching (owner, 18 Dec 2026, later the same day: "keep all through services (aka without passenger going off), but if
  you have combined lines with passenger going off, keep it only if it saves a bus (older rule), as always combined lines with passenger
  staying on should stay"):** a *through* join (PID links the two trips with `block_id`, so passengers stay on; PID sets it on about 5 %
  of bus trips, in pairs and threes, never whole vehicle days) is always one Simutrans line. A *switching* join (no PID link: everyone
  gets off, the bus leaves as another line) is one Simutrans line only where that needs fewer buses than the lines apart (the 30 Oct /
  21 Nov rule: 364 + 366 as one circuit, 8 instead of 9); otherwise the lines stay apart and the turn is named on the card. Judge it per
  switching join, by the bus counts both ways, never by eye.
  **Built lines: a tie keeps the game (owner, 18 Dec 2026: "if in real game it is split/join and splitting/joining is toss up, keep the
  existing state. If there is clear winner, do it as clear winner and mark as a change"):** where the lines are built, the same bus
  count joined and apart keeps them as the save has them (Prague 195 + 158: 19 either way, one line `100195/158` since 7 Nov, stays
  joined); fewer buses one way wins, with its in-game change list. Lines not built follow the rule above (a tie stays apart).
  **Real turns stay (owner, 18 Dec 2026: "look at the real world (if we are not inventing unnecessary services, keep)"):** a switching
  turn that only closes a round a through join already holds, where cutting saves no bus and only turns a passenger trip into an
  empty run, stays when the real bus makes that turn on the poll days (2 Nov, 3 Nov, 15 Dec: the same bus number on both trips);
  a turn no real bus makes is cut (324 + 627's return via Slaný, Rabasova: 3 → 2 buses). Separable rounds that tie still go apart.
  A joint line counts as built only if it was on the published sheet when the line was ticked: a mark on a card that has since
  been joined is for the separate lines (846 + 847 on 18 Dec: "how do you know i built 846 + 847? look at the running game").
  **Real frequency and real ends, always (owner, 19 Dec 2026: "Fix both so lines run on real frequency (when ever i wanted anything
  else)"):** a line runs in the game as often as the real one and its trips go to their real ends. A route variant or a run-on trip that
  the main pattern cannot hold is a line of its own (335 Radějovice: 335 out of Prague every 30 as in reality; 349 Mlazice: the :55 trips
  to Mlazice), whatever it costs in buses. Do not ask the owner whether to keep a thinner or shorter line.
  **Apart means typed apart, never dropped (owner, 19 Dec 2026, on 717: "717 used to be every 2hrs, now is every 4hrs why?" … "yes, you
  can split the line (some wait in Turnov, some run Vlastibořice)"):** "apart" counts the buses with every real trip of both lines typed:
  the trips the joint line carried go on lines of their own (a short every-480 line where they are few), never to "named" or "off the
  pattern". A joint line cut to its partner's real rounds must not thin the main line: 717 keeps every 2 hours as 717 (the two
  Vlastibořice rounds) plus 717 16:50 (the rounds that wait at Turnov). On 18 Dec "apart" was counted with the detached trips left out
  ("alone 1", "apart 0"), so ten cards lost real trips (717, 675, 692, 304 / 404, 430, 457, 338, 419, 447, 752); counted right, seven
  joins save a bus and came back (694 + 692, 497 + 897 with 430, 304 + 305 + 404, 457 + 454, 338 + 437, 447 + 449 16:46, 753 + 752) and
  three ties are typed apart (675 Cerhenice, 419 12:10, 717 16:50); 753 Netvořice also takes 753's Benešov 18:30, which the built
  753 every 240 ran and 753 + 752 does not. Buses against the 18 Dec pages: Kolínsko 70 → 71, Mladoboleslavsko 107 → 108, Praha-západ
  90 → 92, Rakovnicko 57 → 58 (717 needs 3 where the real line has 2: the owner chose the split; one 960-minute circuit could do it with 2). Check after a regrouping that no real departure of 12:00–20:00
  left the cards: count the typed slots per stop and minute before and after (a set hides a trip when another line leaves the same stop
  at the same minute: Mníšek 18:45), and key it on the destination too (a through leg cut off only shortens its row: 335 → Těptín).
  **Every Simutrans line has its buses:** a line short of buses cannot run in the game. `06_render.py` fails the build when a line has
  fewer pinned buses than it needs (594 + 595 was published with none on 18 Dec: the card split one real bus's afternoon over two
  lines). Regroup the trips the way the real buses run them (2 Nov, 3 Nov and 15 Dec polls), or give the line a designed bus.
- **Stop 1 of a stop list shows its line number** wherever the number changes in that list (owner, 28 Dec 2026: "only the stop list when line changes does not give the initial stop the proper line number and it should"): "(numbered 691 from here)" on the first stop too, also when the round comes back to the
  same number. Bus cards get no Line number block like trains; the list says it. In the shared code: `kraj/build.py`, `kraj/regional.py`, the adapters with a list of their own, `pid-regional/scripts/06_render.py` (`STOP1_ALWAYS`). A new adapter that prints its own list does the same.
- **Coaches:** every long-distance or international coach with more than one stop in Czechia is on a sheet; a customs point (CLO)
  is not a stop. A coach with one Czech stop stays out.
- **One bus, one sheet:** the buses of a kraj are handed out sheet by sheet (`kraj/roster.py <sheet> <register> --after <sheets done>`),
  so no bus is on two sheets. The register of a kraj (`pipeline/registers/<KRAJ>/<date>/records_cr.txt`, `fleet.txt`) is read in the
  owner's Chrome: the newest page of `vypravenost/cr/vypis?linka=<licence>` per line, then the car page of every bus seen.
- **The art list:** at the end one list of every bus type and livery the sheets use that the pak lacks, for the art session.
- **Simplified cards (22 Dec 2026; read from four cards the owner turned down on 19–21 Dec: 462, 664, Mladá Boleslav 20 + 70 + 72 and 40 + 41):**
  a card must be quick to type. The four refused cards were every-480 lines of 7 to 20 rows (one bus's day typed trip by trip, or a bus
  changing number at a turn where everyone gets off); of the 58 every-480 lines the owner has built, 56 have 6 rows or fewer. So:
  - *The limit:* an every-480 Simutrans line has two rows, four at most; a through join (below) six. The owner, 22 Dec 2026 (passed on by the
    Moravskoslezský session): "during the Mladá Boleslav and PID, we found some new mistakes with many rowed 480 services". Also too complicated:
    a public line cut into one-bus strings (257, 257 B … G). Lines the owner has already built stay as they are (`in-game.md`).
    The limit is about every-480 lines. An interval circuit with one value a row that really runs joined stays joined, however many rows: Brno trolleybuses 25 + 26 (8 rows) and
    35 + 38 + 39 (6 rows); split they have as many rows and need 3 and 2 more vehicles (owner, 22 Dec 2026: "keep as they are").
  - *Instead:* plain lines there and back, **two rows, one pair of ends**. Compare two forms and take the plainer one: an **interval** (30, 60, 90, 120, 180, 240) that gives
    at least the real number of departures, minutes bent to the ones most trips keep, as the owner's four cards all became; or **every 480 with the real departures**
    (Offset + Also at, up to 8 a row; 2 rows with 14 values were built without complaint). The interval wins with 4 or more trips each way unless it needs more buses;
    exact for 3 trips or fewer and for shift, factory, school and only-service trips. Short variants on a longer line's road count as its departures.
  - *Never thinner than reality, real ends* (owner, 19 Dec 2026): as many typed departures each way 12:00–20:00 as real ones, or more; every
    village and factory that had a bus keeps one. Shift, school and only-service trips stay exact, every 480, on a two-row line of their own.
  - *Through joins stay* (the bus is linked in the vehicle blocks and passengers stay on), as plain as they can be. None of the four split one.
  - *A switching pair stays one line* where it saves buses (18 Dec 2026, below) and fits in two to four rows: Vyškov 741 out, 742 back is one line of
    two rows, not two lines that each drive back empty. What goes is the long circuit, not the pair.
  - A few more buses are fine (the owner took 5 for 3 and 3 for 2); more than twice as many means a better set of lines exists. The note says in one sentence what is simplified, without
    the old design (`audit/history.py` cuts "before 22 Dec …"); the real trips with no slot and the slots with no real bus go under To check. Write "simplified", and "on the owner's word" only where the owner said it for that line.
  - *Checks:* `pipeline/audit/simplify_check.py <sheet> --before <folder>` (rows, number changes, lost trips, buses before and after), `thin_both.py <sheet>` (lines that type
    fewer departures than reality both ways: an every-480 row holds 8, so 9 to 26 real trips need an interval), `kraj_check.py <sheets>` (a bus twice, a line short of buses,
    a trip on two sheets), `village_check.py <all sheets of the kraj>` (villages with a quarter fewer buses than really, across the sheets: 810 had passed every line check because its
    gap had a "reason", while Bantice kept 5 of 11 buses). `double_check.py <sheets>` (two lines typed to leave together for one real bus
    while another real bus has no slot: trip counts cannot see it). Scripts miss roads: a reviewer reads every changed line's stops against the real trips (22 Dec: villages left with a bus one way only, a branch
    leaving in the same minute as the main line all day). `registers/PAK/settle_check.py <all sheets of the kraj> --min 2` counts per part of a village (Hrušovany, Sibiřská is not Hrušovany), per direction and per
    town the buses go to, and `oneway_check.py <sheets>` finds stretches served one way only: `village_check.py` adds both directions together and missed 38 places in Jihomoravský (22 Dec). `audit/share_check.py <all sheets>` finds the places too small for both: every place that loses a third or more of its buses, one of two included (23 Dec). A loop that passes a village twice counts once in all of them, so read those by hand. Briefs: `pipeline/audit/SIMPLIFY_BRIEF.md`, `THIN_BRIEF.md`, `SIMPLIFY_REVIEW.md`.
    `registers/HKK/far_check.py <all sheets of the kraj>` finds what all counts miss: a place with as many typed buses as real ones, but the only real one of 13:27 typed at 18:25 (220, Rychnovsko). It lists real trips with no typed bus within 45 minutes
    towards or from any big place; `registers/HKK/places_check.py` lists settlements with a bus on a workday that lie on no typed line. 122 such trips on the Královéhradecký drafts, 83 left at the end, each named or going home (22 Dec).
  - A two- to four-row every-480 line of real trips is not too complicated ("apart means typed apart" asks for it): leave it.
- **Fast buses are typed (owner, 22 Dec 2026, evening; every kraj):** "yes, rychlíks are good to add! that is general rule", then "but as always, I don't like the 480 cards unless necessary. Keep rychlík, when they can be made part of the pattern (similar to through buses)."
  A real fast bus (runs past most stops of its line: 108 Brno – Znojmo, 2 stops of 17, 52 minutes instead of 75) gets a Simutrans line of its own on a plain interval, on the card of its line: 108 rychlík every 60, 2 buses. How the sessions apply it (their reading): at least as many departures
  as in reality in the heavier direction, real minutes where they fit; the way back runs on the same interval even where the real buses come home as slow ones. Two or three fast trips a day that fit no interval stay named on the card, not typed as an every-480 line. "Serves no stop of its own" is no
  reason to leave a fast bus out. A trip that only skips a few villages or takes a short cut is no fast bus.
  `audit/fast_check.py <sheets of the kraj>` lists them: real trips with at most half of the stops, or a fifth faster, than the slower trips between the same ends, that no typed row runs. Read the list by hand; groups of three trips or more come first.
- **Which run-ons are typed (owner, 22 Dec 2026, evening; every kraj):** "I like these - they are fun to see in game, fun to balance. But yes, the mess of 480 lines it produces and the typing lessens the fan.
  So in general keep those that make sense, there's more evidence for it but if it is one off with nasty sideeffects, drop it." This is the guideline for the *through* joins of 18 Dec (passengers stay on, the
  number changes) on lines not built yet; built joins stay as the game has them. How the sessions apply it (their reading, not the owner's words):
  - *Type it* (one Simutrans line, six rows at most) where the pair of lines links two or more times 12:00–20:00, either way, or where one part has no other line.
  - *One link in the afternoon:* type it when it is clean: no new every-480 line beside an interval line, no leftover trips that then need lines of their own, no extra bus, no two buses leaving together. More links in the
    morning are more evidence: one small side effect is then acceptable, not two. Counting mornings as full evidence let in 47 of Zlínský's 69 pairs, the mess the owner means; 12:00–20:00 alone leaves 16.
  - *Drop the others:* both trips stay slots of their own lines, and one short sentence on the first line's card says it. A minute named on two cards is the same one: the minute at the stop where the number changes.
  - Keep a list of all links per sheet (`through-links.tsv`: trips, place, minutes, typed or dropped with the side effect that decided it).
  - *Where the timetable names them* (national JDF export): three marks, different by region, so look for all three before saying "none here": `Navaznosti.txt` rows with "(přímý vůz)" (Královéhradecký 261,
    Pardubický 69, Liberecký, Vysočina, Jihočeský), the same file with "(bez přestupu)" (Moravskoslezský, Vysočina, Zlínský), `Caskody.txt` type `p` "pokračuje na lince" (Jihočeský, Zlínský, Plzeňský, Karlovarský). Olomoucký has none. A `Navaznosti` row without these words is
    only a connection. The same line number running on into itself is one trip in two pieces: type it to its real far end. Ready reader: `registers/HKK/through.py` (22 Dec 2026).
    Three forms a reader misses easily (28 Dec 2026, Jihočeský): rows that say "přímý spoj" on a waiting mark, line numbers written short (three digits), and trip numbers from an older timetable, which are matched by place and time.
    Reader with all of them: `registers/JHC/through.py`.
- **Places of one name (all kraje, 23 Dec 2026; the form is the owner's own in the save).** Two stops in the game can't have the same name. So a place whose name exists twice gets its okres code behind the town: `Kojetice [ME], rozcestí`, `Krupá [RA]` (two capital letters, as the timetable
  data and 1,704 names in the save have them).
  - *When:* the full stop name already stands for another place on any page or in the save. Not every village that has a namesake somewhere.
  - *Which one:* a stop that is in the save keeps the name it has there. Otherwise the page made later marks its own; a published page changes only with its next version, never just for this.
  - *Not any more in new text:* `(okres …)` behind a name. Existing ones stay until their card changes anyway, because a changed name turns a built card amber.
  - *Two turn-offs of one village (28 Dec 2026, found by the Jihočeský session):* the pages drop the distance in `rozcestí 0.5`. Where a village has two different turn-offs, both would get one name, so there the distance stays, in brackets:
    `Drahotín, Bílovice, rozcestí (1.2 km)` and `(2.0 km)`. Before publishing compare the stop names of the kraj without the distance.
- **Bunching that is real stays (owner, 23 Dec 2026).** "Plzeň moved tram from real timetable! Someone also moved 415 line off real timetable! It did it to fix bunching - but the bunching was in real timetable. The rule about bunching was to help when you branch to not make the branch use the same
  slot, not to move the real timetable. If in reality buses move one after another, your timetable should show it."
  - *Meant:* a whole line is not moved away from another one when the real two run together. Count the real departures first (`audit/bunch_check.py`). A line that was moved so goes back to its real times (Plzeň trams 1 and 2).
  - *Not meant (owner, the same night, after every line had been put under this rule):* "this was only when the full line was moved!! not to break exceptions, think about the intent, not the wording, don't break the carefully designed existing lines!!" Intervals, approximations, exceptions,
    branches spaced on a shared road (Ostrava 56, 59), lines that only our typing had put together (614 / 691) and every built line stay as designed. No design is reworked, and no bus added, to put a row on an exact minute.
  - `audit/real_minutes.py` and `audit/real_fit.py` are information for a new design, not a gate and not a list of faults.
- **Spacing on a shared road (owner, 22 Dec 2026).** Lines on intervals that share a road must not leave together all afternoon when the real buses are spread out: 614 and 691, both every 60, left Fulnek for
  Odry within 2 minutes of each other 8 times of 8, on a road with 12 real departures. Trip, stop and village counts don't show it. Choose the offsets of lines on one road together from the first
  design, both directions at once.
  - *Close is as bad as together (22 Dec 2026):* the check lists lines within 2 minutes of each other; 946 followed the neighbour kraj's 943 by 3 – 5 minutes all afternoon (wait 52 minutes, really 35; 30 after a move by 40 minutes). Run it once with a window of 6 minutes too,
    over the kraj and its neighbours, and move a line where a road gains 3 minutes or more and none loses 3.
  - *Measure the wait, not the doubles:* `audit/spacing_check.py <all designs of the kraj>` gives the mean wait of a passenger who comes at any minute 12:00–20:00, real against typed, with the real running
    times, and tries every shift of a whole line. (`double_check.py` only counts departures within 2 minutes: moving a bus by 3 minutes mends that count and helps nobody.)
  - *Move a line* when the wait gets clearly shorter (3 minutes or more) and isn't already shorter than the real one, at no extra bus and with turn-rounds of 2 min or more. Move the one whose minutes are already
    bent. A line on its exact real minutes stays: that minute is usually a connection. Look at the line's every-480 through joins first, they may already hold the new minute.
  - Of 35 such pairs in Jihomoravský one was worth moving, of 64 in Moravskoslezský six. Leave the rest.
- **IDS JMK specifics (Jihomoravský kraj, 18 Dec 2026):**
  - *Through joins:* the IDS JMK GTFS (`kordis-jmk.cz/gtfs/gtfs.zip`; the 28 Sep feed is the one with trips) sets `block_id` on about
    14 % of trips, in pairs and threes: the linked trips are one bus with passengers staying on, so a through join as in PID. A trip's
    departure time at its last stop is the bus's next departure (held in all 2,056 block pairs, 94 % overall): use it as turn evidence.
    The 18 Dec feed has no `trips.txt`; its `api.txt` maps `line/trip = trip_id` (DPMB term-time workday trips are 36000–41999).
  - *A run-on whose trip is a slot of a periodic line stays apart* (406 → 432, 151 → 610, 530 → 174): the receiving sheet types the
    trip in its line's interval and both cards name the run-on. The trip before it is still typed, on a short line of its own (every 480, the
    bus back empty): owner, 19 Dec 2026, "apart means typed apart" (406 12:19, 153 Čebín, 512 15:45, 505 19:14, 174 19:45).
  - *Interval:* "Simplified cards" above holds since 22 Dec 2026 (it replaced "every slot of 12:00–20:00 is a real trip"). A turn is at least 2 min unless a loop pass
    point or the block evidence shows the real one. A join is *through* only where the block links the trips it types: 731 + 732's links were all morning trips.
  - *Records:* seznam-autobusu reads IDS JMK lines at `/vypravenost/ids-jmk` (POST since/to/route; the route is the licence's last
    three digits), 50 rows a page. DPMB buses are fleet numbers, not plates: `roster.py` spaces only plates of 7+ characters.
    An operator with no records page (ČAD Blansko) gets its in-service list from `/dopravce/<slug>/spz/autobusy` (class `zar`).
    `roster.py` (19 Dec 2026): a bus recorded on another sheet's licence is never a designed bus here (it stays for that sheet's
    line); a licence holder with no bus of its own in the register (SDS Opava on 732) first takes free buses recorded on its other
    lines, then made-up ones of the types seen there. A cross-border regional line (910 via Skalica, licence 001910) is not a coach:
    read its records.
  - *Coaches* (on the pages since 22 Dec 2026; they had been held back because "no coach is in the records"): the records are on the ČR page, `/vypravenost/cr/vypis?linka=<licence>`,
    not on the IDS JMK one. Plain lines as for buses. A coach with no record for a year or more seems not to run: left out, with that reason (721345, 721390).
    Used for every kraj since 22 Dec 2026, also for coaches the plan does not know because they don't run on its Tuesday (`registers/PAK/coach_sweep.py`, `registers/HKK/coach_days.py`): recorded within the last year = a card with its run days, else named under Left out.
    A coach line really driven with an 8-seat van keeps the van: 375 Brno – Opava, 310 Brno – Praha airport (owner, 22 Dec 2026).
    Look for the other half: `Navaznosti.txt` in the JDF export joins trips of two licences where passengers stay on (380 Brno – Hulín is 811 to Zlín and Vsetín: one line, one card).
    Run days: the code `+` is Sundays and holidays. A plate can move to another coach (BOBOSPED's 0BUS5): check the date of the last record against the coach's own page.
  - *Second licences:* one line number can have licences of several operators. Every licence with a trip on the data day must be read by the page that has the card, or end before that day (729511 and 729514 did).
  - *How far back to read:* from the first day of the timetable, not the last weeks. Reading 1 Sep – 22 Dec instead of 1–18 Dec gave a recorded bus to 53 more places and cut the made-up
    ("extra") buses from 65 to 9; whole town fleets (MHD Znojmo, Břeclav) appeared.
  - *Approximate:* `kraj/new_spec.py` lists every typed slot of 12:00–20:00 with no real bus within 3 min on the page.

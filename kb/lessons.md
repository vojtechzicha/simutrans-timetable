# Lessons: the owner's corrections, in order

Each entry is a mistake the owner caught (or a preference they stated) and the rule that came out of it. Quotes are verbatim.
The rules themselves are folded into `kb/rules/`; this log keeps the *why*. Detail per sheet is in `kb/notes/`.

## How the owner works (read first)
- They build every sheet in their live save game by hand, so **precision and the in-game consequence matter more than prose**.
  After a change, always list what to re-enter in the game.
- They check details against reality *and* memory, and will catch missing trains/stops. Do the research before presenting.
- They prefer **simple, functional game lines** over strict realism once both options are shown — but want the realistic one offered.
- They decide scope; for one-off workings decide yourself ("model what happens in reasonable matters"). Ask only real decisions,
  with the facts (trips, interval, vehicle cost, coverage).
- "Finish all, don't guess" (22 Oct): ask the session that knows (fleet desk, engine) instead of assuming.
- Archive, don't delete: old sheets go to `archive/` when the owner says "archive".

## September 2026 — city tram sheets
- **25 Sep (Pardubice):** first brief — afternoon peak, no night/school/off-peak lines, variants distinguished, výluky short vs long,
  vehicle category; accessibility not wanted.
- **28 Sep (Brno):** "I can't tell the type from this. Warn the others" → type visible next to every vehicle.
- **28 Sep (Prague):** "put it there in full… Don't use criptic. If coupled, use + with the same identifiers" → 3-line cell, full
  names, `A + B`, pak sync.
- **28 Sep:** "Ask the other simutrans code sessions to help you to convert it into ideal simutrans schedule (custom fork) settings.
  Like this can be every 7 mins at offset 6, this need 'Also at'" → fork schedule block on every sheet.
- **28 Sep:** "I want a time minute earlier if the tram must leave a smyčka (noted in all the HTMLs)" → loop −1 rule.
- **28 Sep:** "store how you did and process the data. When the timetable changes, I'll ask you to update… Not in memory or
  scratchpad, but in good format in the folder" → `pipeline/<city>/` with README + "How to update".
- **28 Sep:** "The 3,9,22 are not peak trips and should not be included" → short-working peak-trip test.
- **28 Sep:** Brno 8S — "I have it in Simutrans as two different lines, so I need a proper split" → splits sized by need.
- **28 Sep (Prague metro):** "I need intervals, lines and number of trains… The interval should also be in Simutrans units, the number
  of trains for A should be per branch."

## 29 Sep — trolleybuses, buses, rail v1
- "The Prague tram has this nice sticky header, but some newer artifacts don't… you're responsible for all of the files" → sticky bar.
- Ostrava bus shipped "vehicles pending": "you are missing the vehicle assignment to lines" → never ship without vehicles.
- "fetch older records and use real car numbers" → designed vehicles with real numbers; "show the not needed in marker… not to skip
  any type" → roster coverage + spares rule (also for trams/trolleybuses, and logged surplus).
- Most bus: "each type should be represented" → fleet-wide type × livery coverage.
- Prague bus: include **all** lines; non-DPP lines as good as DPP (no stand-ins); separate sheets stay single-mode (ferries on the tram
  sheet).
- MD-CR v1: "Make it more practical please. Do not focus on one hour, make a approximation of the common standard across peak."
  "Ex1 also goes to Warszawa." "Kysučan (R Žilina) goes every 4 hours. So why do you think every two hours?" → one headway from both
  ends, clock-face standard.

## Early October — rail method
- **3 Oct:** "don't fix, I like it uneven" (Nymburk) → don't even out combined headways.
- **3 Oct:** "odd is first, even is second (+60)" → odd-first offsets.
- **3 Oct:** "The 010s only run to svitavy, so why are we modelling to Letovice?… it is dear to me… do not extend 010 beyond
  Svitavy" → real structure, never extend past a terminus; model what the owner cares about.
- **3 Oct:** "Now we lovingly gotten in correct. Can you record all those rules? Because in MD-CR you did none of this careful
  planning" → `pipeline/rail-design-rules.md`. "I don't love MD-CR - keep it simple as you did here in chat" → plain pages.
- **3 Oct:** "count the number of trains based on the condition that only the first foreign station is included."
- **4 Oct:** "LE has to have short time on the Praha hl.n. - no more than 20 minutes"; add Přerov "where it has to rotate".
- **4 Oct:** "I wanted each station before Brno hl.n. to be timetabled, but any stay that should be in hl.n. should remain in hl.n."
- **4 Oct:** "Completely wrong… Do not invent dwell times, use real ones. From depot… dwell+travel is 15 minutes." Also: the LE delay
  came from the owner's own typo ("I may have errornously written them down") → check in-game entries before blaming offsets.
- **5 Oct:** "014 Aren't there peak trains to Uhlířská Janovice?… 235 Aren't there Kutná Hora only trains?" → find every train by
  every station.
- **5 Oct:** "it does? [vagonweb links]… I see řazení of these trains" → vagonweb works (zeme=ČD, cookie); share lines only if same
  vehicles. "now try to minimize the stays at the big main line stations."
- **8 Oct:** "Dobříš seems way too often - definitely not more than one vehicle"; "Why can't we use Also At for trains to Čisovice?";
  "I AM sure they are not standing at Praha hl.n. for more than 10-20 minutes"; then "I like the simplified lines before, restore the
  version before" → offer realism, accept the simpler choice.
- **8 Oct:** "R49 is clearly hourly between Praha hl.n. and Benešov… You know better about the holešovice mess" → frequency from the
  peak direction, don't make the owner ask twice.
- **9 Oct:** R18 — "I am sure we will model the situation with coupling trains" → fork coupling.
- **9 Oct:** "can you change the local trains to S49" → "nah, I mean Praha-Hostivař - Roztoky line" → ask on ambiguity; don't edit
  archived sheets.
- **10 Oct:** "1 hour at Praha hl.n. is too much… Praha-Libeň or Praha-Vršovice?"; "during peak the vehicle actually goes all the
  way to Malešice? If yes, model it so even if it requires extra vehicle"; "SHOW ME ONE TRAIN IN THE AFTERNOON PEAK GOING TO CASLAV"
  → verify claims with real trains before asserting.
- **11 Oct:** "add timetable at Liteň due to switching the cabin sides"; "R6 actually goes via S6 route… check again".
- **13 Oct:** "tracks end at Rokycany, Blatná and Čimelice"; "I'm missing trains to Rožmitál"; "If rožmitál has no weekday service, it
  should not be in" → junction check, no-workday branches out.
- **13 Oct (Prague closure):** "be smart with the changes - I'll be redoing it in game, so reduce the workload… if line only changed,
  mark which trams must change" → change sheets, fewest moves. "Can you add the NAD?"
- **14 Oct:** "don't they end at Praha-Bubny because of engineering works? Isn't some of this true for the other lines" → check
  výluky. "don't do those ending in early november, do include the Masarykovo one."
- **14 Oct:** "Bubny can have 4 trains max"; "R23 in reality goes back to západ to stable"; S4 coupling at Kralupy with an engine
  session. **15 Oct:** "S4 trains from Lovosice arrive way too early… add more waiting spots on the route" → timing points on
  all-stops runs. "why isn't there big table for S6 before the end of works?" → show works and final states in full.

## 18–22 Oct — Ostrava refinements, regional method
- **18 Oct:** "Prague trams had the real subtitles, I like them. Also if 1 and 2 interwork, it should be modelled" → real-minute
  subtitles; later ruling: shortest terminal wait by default.
- **18 Oct:** "how can it have less departures than arrivals?" → both ends same rate.
- **18 Oct:** "I am pretty sure solo trams are not working on line 7. WTF?" / "1359… highly likely it was 2 Varios coupled. Make sure
  your research is correct" → leave out evening courses, keep pairs; rebase with fewest swaps.
- **20 Oct:** "Model the 41 line as is at 14:00"; "can you collapse the not needed buses?"; "21/81 … shouldn't they be more aligned?";
  "why does the sheet still says every 40 minutes?"; "You should always size it from the pattern you are suggesting - for all lines."
- **20 Oct:** "looking at 23 you haven't scheduled the Záblatí střed, but it is a used branch in afternoon peak; just not at 16:00
  exactly" → model each line at its peak, regular afternoon branches. "if the real timetable interleaves, you should interleave. I
  thought that is the whole point?" "notice both 23 branches will depart at the same time from Rychvald rozcestí" → interleave at
  junctions too.
- **20 Oct:** "[screenshot] why is this not just departure every 30 minutes? Why is there so many errors?"; "31 does have uneven
  departures" → fold slots, hand-check approximations.
- **20 Oct (HKO):** "Do much better please - e.g. 501 is the only line running to Dětmarovice, how can we not model that?" → stop
  coverage. "Is the lines the best schedule that fits my intent (not necessarily the scripts)?" → hand review. "Look at how I did in
  the save game Ex4…" → core points + repeating interval. "Time the Koukolná branch from the terminal… write down this rule, so even
  lower models can do the regional lines files" → `bus-schedule-method.md`. "make sure you do not let the computer sleep."
- **20 Oct:** "I don't like 1440 lines - in game that is not found. 8 hrs should be the very maximal interval" → max 480.
- **20 Oct:** "these rules are for the regional lines, not for local lines… for local lines we model the afternoon peak and unique
  stops… depot runs are never modelled… line 57 [is] an exception to consider and ask" → regional vs local split.
- **20 Oct:** "Definitely 50, do not do 23 - do some from Poruba too" (Urbino 10 placement) → owner type choices.
- **21 Oct:** "Where is 534 and 535? Or have you skipped the Hranečník lines because they are at Ostrava's sheet? (if they are
  somewhere, I am fine with it)" → cross-sheet listing with links.
- **21 Oct:** "Can you verify… 59 line timings? So the two branches don't meet at Polanka at the same time?"; **22 Oct:** "39 and 35
  now is 10-minutes apart in the shared sections right?" → trunk and cross-line bunching scans.
- **22 Oct:** "if you did any changes recently, I'll need you to tell me which lines to check - they are already in game" → in-game
  change list after every change.
- **22 Oct:** "Do what needs to be done - ask the fleet session. Finish all, don't guess."
- **22 Oct:** "The OLD lines ARE WRONG THO - I am redoing it. They were created before the fork" → ODIS sheets are the target.
- **25 Oct:** "to the Ostrava sheet, similarly how we did the Hranečník, do the regional lines from Sad B.Němcové please. It will
  also show if you can use the kb well." → every ODIS line there was already on a regional sheet: hub section that reads them
  from their home sheet and links (no bus on two sheets).
- **25 Oct:** "Yes, I want you to check - that's the point of you doing it, so you'll not produce incorrect results." → scripted
  fits get the step-by-step method check before they ship; 281/282/290/292 rebuilt as outstation lines.
- **25 Oct:** "Unless those empty runs add something really needed and specific, don't add them just for frequency" → the
  281B/290B/292B empty-return lines (5 buses) were dropped; extra peak departures are listed, not modelled.
- **25 Oct:** "290 uses more buses, then verify all sheets with this level of detail" → full check of all 28 active sheets. Found:
  the 01:00 offset origin had only been fixed in the Ostrava pipelines; Brno, Olomouc, Plzeň, Praha and Most–Litvínov still
  counted from midnight on intervals not dividing 60 (and Pardubice was built before the 20 Oct fix). A rule fix must be applied
  to every copy of the shared code, then checked across all pipelines by script (`audit/city_systemic.py`), not sheet by sheet.
- **25 Oct:** "looking at 292 I see in peak half of the services going to Chuchelná, half going to Strahovice, kaple - but
  you model as one line?" → the 292 row was read at Píšť, Mýto, before the fork, so it "passed" Step 4 on two Strahovice
  trips while the line ended at Chuchelná; and its plates were read backwards. Now 292 + 292 Strahovice, each every 160.
  Then: "Unless you'll show me a good reason why you have not modelled this as two branches, do the check mentioned" →
  every leg read at a midpoint on the five regional sheets (`audit/branch_check.py`) and every slot's trip against the
  modelled path (`audit/path_check.py`): 314 (wrong town end), 340 (skipped the stop it exists for) and 246 (way back
  skipped its slot trips' stop) fixed; 51 path-variant slots listed for review. A Step 4 pass only says the minutes fit;
  check where each slot's trip actually goes.

## 28 Oct — Prague bus branches
- **28 Oct:** "The Prague buses 109 does not have VU Bechovice branch. Is it reasonable?" → no: the 25 Oct method check had
  left 11 lines (109, 113, 120, 138, 146, 160, 174, 177, 186, 197, 221) with branches marked "own Simutrans line" but no
  rows, as an open owner item. "Yes, do include - and also for the other lines" → every such branch gets its rows; an open
  item that only needs values is a gap, not a decision. Per-line bus needs and branches with no game line yet (174 Luka;
  177 Volha already runs as an extension of 100177) go on the change list.

## 30 Oct — Prague bus: how many Simutrans lines
- **28 Oct (later):** "Is it truly one line as you describe? Or are those two independent lines? Look at Ostrava, that shows
  it." → a session built `simlines.py` (each branch card split into Simutrans lines, Ostrava style) but never synced or
  published it, so the owner still saw v9. Unpublished pipeline work is invisible to the owner: finish and publish it, or
  say it is pending.
- **30 Oct:** "is 109 two lines or one? I am still unsure. In Ostrava, that was so clear." / "I don't care if one or two -
  just tell me if it is CLEAR OR NOT. I am asking about presentation." / "113 - is that one line, two lines, three lines - I
  JUST DON'T KNOW." → the question was about presentation, not bus counts. Answer that first. v10: each branch card starts
  with "N Simutrans lines" and, per line, its game line and buses. 113 had named 100113S under both of its circuits; now it
  is "not needed".
- **30 Oct:** "Never change lines 100-108" → the unpublished split had turned 102 into a circuit (4 → 5 buses). 102 and 103
  stay out of the split, and cards 100–108 are diffed against the published sheet before every publish.
- **30 Oct:** "The 110 line does not have a branch to Třebovice. Either model it as a real life or for it to use 1 vehicle" →
  Třeboradický hřbitov runs hourly 13:00–19:00 (6 out, 5 back) as the :30 Čakovice trip extended. The 25 Oct method check
  counted only 15:00–17:59 (2 each way) and called it "not a peak trip". Apply the 20 Oct afternoon-branch window (≥ 3 each
  way 13:00–19:00) to Prague as well. Modelled as in real life: 110B is a circuit that also takes the Čakovice :45, and 110
  still needs 4 buses.

## 30 Oct — Prague regional companions
- **30 Oct:** "Now could you do the companion PID lines to the local trains? I remember 111/321, 174/301/352, 113/331/333 (the PID
  number are my guess only)" → asked first what "companion" meant; "Definitley include those that share buses so we have a full
  list. Also those that are "proložené" like 113/333. Not the local train ones." Placement: on the Prague bus sheet.
- **30 Oct:** "I am 100% sure 301/352 are continuations of 174 - why don't you know? That might mean you are missing some
  Navaznosti.txt data." → JDF has no such data for PID and GTFS has no blocks; the evidence was in plain sight: every 301/352 trip
  leaves Luka the minute a 174 arrives. Run the 0-minute chain test before saying a pair is unproven. It also showed the published
  "174A Luka, a line to build" was wrong: those trips are 301/352, as the save already had them.
- **30 Oct:** "Pool if they pool in real live" / "Include if they are interleaved in the real timetiable. I HOPE you are not
  adjusting but trying to fit the real timetable." → pool only where the records show the city courses running the regional line;
  interleave only where the real departures sit in the gaps; rows always from real minutes.
- **30 Oct:** fleet desk: the "missing" regional buses already existed in `VZ-PID-bus`; look in every package before requesting.
- **30 Oct (after v12):** "the 111 seems to stretched. Could we have two variants? also looking at selected buses, it would be better
  (I don't think NB 12s are so used on 329)" → I started a hand-made split for 111; the owner stopped it: "This is specific for 111,
  decide smarter? Is it really best for 329 to have its own circuit?" Sizing every grouping showed 329 belongs with the Koloděje
  branch it extends (same 7 buses as its own line, shorter circuit). Offered the rule for every branch card with its effects; the owner
  chose "Only 111". Answer such a question with the options measured, not with the first fix that comes to mind. The records also
  showed 329 ran on 111's BN 12s, so those now sit on its line.
- **30 Oct:** "I see all 117 written as continues to 203 - isn't there something to consider?" → yes: 117's ten courses run 203
  too and 203 has no record, yet the sheet dimmed 7 of 117's buses and designed 4 for 203. Read the přejezd notes as data: the
  same fix found seven more pairs (195 → 158, 163 → 208, 227 → 226, 120 → 231, 162 → 169, 236 → 235, 245 → 248).
- **1 Nov:** "117 1916 BMD Neocity does not say which livery (PID new or PID old)" / "same for ABbout me SOR BN 9.5" → the
  Prague bus render counted only the liveries its own buses used, not the pak's objects, so a type whose sheet buses all share
  one livery hid it although the pak has two. The rule in `rules/pak-objects.md` was right; the code now counts both (v15:
  Neocity 8,5, SOR BN 9,5, SOR BN 12, Crossway LE Line 12M). Other city renders already read the installed pak objects.
- **1 Nov:** "I see that 329 has only one branch. Is it the line going via Květnice or not." → the :04 row out was the Květnice +
  Dobročovice trips and the :23 back the direct ones, but the card never said so. "yes, please do put the note there, so I know -
  otherwise I agree with the way you modeled it". When a row's trips run a variant route, name it in the row's note, with the
  running time used, and say where the game line differs.

## 1–3 Nov — PID regional, per oblast
- **1 Nov:** "Do the full PID. Divide it per "oblast" (like Mladoboleslavsko), all PID lines should be in. Then use Fable and/or
  subagents to comb line by line, look at my usual notes (there seems to be lot of them usually) and make sure it is polished."
  → twelve okres sheets by licence prefix plus an index of every PID route; a designer subagent per oblast and an independent
  Fable reviewer per oblast that checks every line against this file. The pilot review cut 13 owner checks to 1: the designer
  had re-asked what the rules decide. Ask only real choices.
- **1 Nov:** "Use more than a sample day - working day assumption holds from September to November" → seznam-autobusu.cz had
  put every scripted request behind a JavaScript browser check that day (it fails in an automated Chrome tab too); not
  circumvented. The PID live map (mapa.pid.cz, keyless) was polled on two working days instead: every bus on every line.
- **1 Nov:** "I will swap them all, no issue" (the save's 795 regional PID buses) → the save is a check column, not a base.
- **1 Nov:** "If you want me no to power down the computer, you must make sure you run caffeinate or something so it does not
  sleep" → the poller asks Windows for the system; a second guard (`keep_awake.py`) also holds the display, as Modern Standby
  can idle into standby with the screen off. Say which guards run whenever the owner must leave the machine on.
- **1 Nov:** "I am sure 318 runs some articulated buses" → it does (Citaro C2 GÜ 7952 seen on Sunday, all 318 buses run 317
  courses); passed to the Prague bus session with the evidence; the weekday mix from the 2 Nov poll.
- **2 Nov:** asked whether a line kept only for stops outside the Středočeský kraj (571 Rakovník – Slatina – Chříč) should be
  modelled: "Yes, serve every place" → the coverage rule has no kraj border.
- **2 Nov:** asked whether villages whose only afternoon service is PID Haló (on-demand, no timetable: 886 Bystřicko, 887
  Načeradecko, 888 Českobrodsko, 889 Pečecko) get a line: "Yes, model a line" → their fixed trips (often a school round)
  become a Simutrans line, at most every 480. "Serve every place" holds even where the afternoon service is on demand.
- **2 Nov:** fleet desk on the PID regional request: 20 of the "missing" types already existed in `VZ-Praha-bus` / `VZ-DPPraha-bus`;
  regional PID lines use those objects as they are, `VZ-PID-bus` holds only what they lack → `rules/pak-objects.md` corrected; search
  every pack before requesting.
- **2 Nov evening:** three pooling checks were written "if the 2 Nov live map shows…". The poll settled them before publishing:
  each pair ran on its own buses (534/535: 7628, 7616 / 7595, 7606; no 436–430–430–436 circuit; one 433 trip by a 434 bus), so
  the sheets' choice stood and the checks became notes. Settle evidence-bound checks when the evidence lands, before the owner
  reads them. Also: the live map leaves "Typ vozu" empty for some fleets (OAD Kolín, some Arriva City); a loader must let a later
  row with a type win over an earlier empty one (the first-row-wins loader hid nothing that day, but would have on day 2).

- **3 Nov:** "381 you haven't done the Zásmuky branch. That is not off the pattern, looking at all our rules in the timeframe, I
  clearly see 381 runs Zásmuky/Čáslav switching. This is weird. Verify specifically and then … you may have to correct
  everywhere." → the designer and the Fable reviewer had both read 381's Zásmuky trips by start and end: one trip starts at
  Zásmuky towards Prague, so the four Háje :30 trips looked like garage buses going home. Read at Zásmuky, the Kutná Hora →
  Háje 13:40 / 14:40 make it 4 out, 3 back, hourly; the 2 Nov live map shows buses switching between the ends at Háje. New
  line 381 Zásmuky (3 buses). The same reading was then run on every line of the twelve sheets (`audit/passing_check.py`,
  86 lines flagged for a verdict; `pid-regional/BRANCH_BRIEF.md`). A reviewer handed the designer's reading tends to confirm it:
  check outstation claims against the passing times, never the trip ends.
- **3 Nov:** the PID regional vehicle step had no keep_roster; a first v2 run moved 14 published buses (a chain 365 → 618 →
  600 → 628 to free one bus for a new line). Kept buses are now fixed and published designed buses reserved: 2 moves left.
  Run the change list (old → new) before publishing a sheet the owner may have built.
- **3 Nov:** a second Fable read of the five changes a reviewer (not a designer) had made agreed with all five patterns, but
  369's second slot had been made to pass Step 4 by a hand anchor (15:30); in the builder's window its back row has an empty
  17:12. Anchor removed, the row stays, the one-slot option (−3 buses) is an owner check. Changes made by a reviewer get a
  second reader too.
- **3 Nov (via the fleet desk):** "If something exists in the real PID, it should be modeled... include more liveries where
  needed" → no bus is out of scope for its paint (9034 Arriva City red included); the PID regional builder had put buses with a
  known non-PID paint (DÚK green, DPP city scheme, wraps) on the grey-red object, now they are requested.
- **3 Nov evening:** the owner asked about 402 after the branch re-check (Roztyly → Zruč 15:20, 17:35, 18:20, filed as buses
  going home). The verdict was right: read at Zruč 3 out and 1 back off the slot, and on the live map the three buses left Zruč
  that morning and end their day there. Designer and Fable reviewer both had the passing times at Zruč and two of the plates, but the reason
  they wrote was about where trips start ("Zruč starts 4:24, 6:29 only"), the 381 mistake in words, after the rule had been changed. A changed rule did not change
  how agents reason, so the check is now mechanical: `plates_check.py` looks up the next trip of each off-pattern trip's bus.
  Over the 39 "going home / sleep" cards it found no wrong model, but four cards described the buses wrongly (340, 370 and 371:
  the buses come back empty; 360: it is the :45 buses that go on as local lines, not the :15).

## 2 Nov — Prague 130, lines moved to the 2 Nov network
- **2 Nov:** "Decide based on the timetable - is it fair to do the full run or not? As always - are there some stops without
  service" → 130 runs to Filmové ateliéry only 05:10–08:05 and 12:35–16:00; from 15:38 it short-turns at Řeporyjské náměstí and
  X130 (licence 101130, outside the sheet's 100100–100299 range, so never seen by the pipeline) runs Filmové ateliéry – Slivenec.
  The 16:00 peak is the short turn, so the game line is cut back. Before cutting a game line, list who serves each stop it drops
  in the game (here 301, 352, 104, 120, 170 and 105 do) and check the save already turns buses at the new end (100174R does).
- **2 Nov:** "later, look at updated 131 and 176 timetables - maybe the trolleybuses need update as wwell?" → from 2 Nov 131 and 176
  run as trolleybuses 51 and 53 (PID permanent change). Then "You're okay for changed lines to move to 2 Nov network, do not move vehicles
  in lines not affected if possible" → a feed diff found 11 changed bus lines. Moved: 7 of them plus 131/176 gone. Kept: 133, 161/312 and 209
  (temporary closures), 232 (only the route type changed) and 101 (frozen). Check every difference against PID's notices first: the older
  export had itself left out stops that the game already serves (149, 158, 166, 167).
- **2 Nov:** 318 from the PID live map (Mon 2 Nov, polled by the PID regional session): 19 buses on 83 trips. 13 of the 48 peak trips
  ran articulated, so 3 of the 11 counted buses are (Citaro C2 GÜ 7955, 7958; Martin Uher Urbino 18 IV 1161), and the owner was
  right. The buses carry 317 course numbers, but in the peak only 7952 went over to 317, so 317 is not pooled even though
  pooling was pre-approved. The pak already had Urbino 18 IV in VZ-PID; only the type token and the length were missing.

## 3 Nov — Prague circuits from 138 up, the 90-years paint
- **3 Nov:** "Is there any advantage in 138 being one line?" → one bus (12 → 11), at the cost of an 8-entry circuit in place of two
  game lines. Then "for Prague update all lines 138 and above for this rule - if originally it was two lines and you suggest collapsing,
  do it when there is bus saved and something more" → of the cards from 138 up, only 138, 139, 161 + 312, 197 and 226 put two game lines
  into one circuit; 318 and 363 extend one game line. 139, 197 and 226 save 1 bus each with a 4-entry circuit and stay. 138 splits again.
  161 + 312 had been a circuit that saved nothing (7 = 4 + 3): the 20 Oct "≥ 1 bus" check had let it through. The owner chose to split
  it but keep the 186 → 396 through line, both of which had been their own 30 Oct calls, so ask before reversing an owner's earlier
  decision even when a new rule covers it. Size the separate alternative with the same code (patch `circuitize` out), never by hand.
- **3 Nov:** the fleet desk drew the DPP 90-years paint (5025, 5050, trolleybus 509). The second NB 18 livery in the pak made the
  render name the livery on every NB 18, including cards 100–108; those cards now come from `assets/frozen_cards.json` (v20, byte for
  byte), so a pak or render change can no longer reach them.

## 2–7 Nov — Prague trolleybuses 51/53 (the hand-off that never came)
- **7 Nov:** "The trolleybus are not pdated and are not in line with buses, why?" → the bus sheet dropped 131/176 on 2 Nov (v18),
  while the trolleybus half waited for a 51/53 vehicle file the PID regional session was to write on Tue 3 Nov evening. Its
  poller did record the trolleybuses, but the session stopped before writing the file, and nothing tracked the open point, so for
  five days 131/176's peak service was on neither sheet. When one sheet waits on another session, the waiting side reads the
  stored raw data itself once the day has passed, instead of waiting for the file, and both sheets say the point is open.
  Then "yes" → trolleybus v6: 51 1 → 8, 53 1 → 6 from the 3 Nov poll, with 52/58/59 byte-identical. DPP rotates its SNG 12Ts daily
  between 51, 52 and 53, so most of 53's real cars were already on the published 52 card. 53 got 2 of its own map cars, the 512
  it already had, and 3 free SNG 12Ts (designed).

## 7 Nov — Prague 195 + 158
- **7 Nov:** "I see 158 uses 195 buses - design these together then" → 21 of 195's 24 logged courses go over to 158, which has no
  record of its own. Built first as one card with two Simutrans lines (the alternating circuit saved no bus: 19 either way), then,
  asked, "I meant as one line - but ship and publish all" → one circuit in place of 100195 + 100158, keeping the five buses already
  on 100158 (only 5162 parked). "Together" meant one line, not one card. The same publish shipped the X lines and IKEA left
  unpublished on 5 Nov: their 3–4 Nov records never came (seznam-autobusu blocks scripts), so the page now says their buses are
  designed, and IKEA runs on its own bus 9501 from the live map.

## 7 Nov — Prague trolleybus 52 and 58 (study the vehicles)
- **7 Nov:** "STILL NOT GOOD - why? you say 52 has two branches, courses show three, timetable say one, I am dissapointed. Study buses"
  → the 29 Sep sheet had split 52 and 58 into branch lines with the courses divided in course order, "a stated choice" with no
  vehicle evidence, and the spare 52/10 printed a third branch heading. The 3 Nov live map had every trolleybus's trips: every 52
  trolleybus alternates Waltrovka and Jinonice, and the 58 trolleybuses mix Miškovice and Čakovice. v7: each is one line with four
  entries (52 9, 58 13). The same "split in course order, a choice" stands on other city sheets (Brno, Ostrava, Plzeň, Prague
  trams 17/22); check them against vehicle trips whenever a live source exists.
- **7 Nov, later:** "if it needs more, keep it as two lines - just it was not clear. If two lines, look how buses do it. Decide again"
  → v7 had made 52 one line at a cost of one trolleybus; the complaint was the unclear card, not the split. v8: 52 back to 52A
  (Jinonice, 5) + 52B (Waltrovka, 3), laid out like the bus sheet's branch cards, same values and trolleybuses as v6; 58 stays one
  line (13 < 14). Read what the owner objects to before changing the model.

## 7 Nov — Prague 161 and 312
- **7 Nov:** "Is there a reason 161 does not go to Letiště?" → answered "no Letiště trip in either export, the save's 100161 is probably
  left over from an older network". The owner's timetable showed 161 "Bořislavka – Letiště, změna trasy (diversion)": it was a
  diversion. Then "the sheet sends them to Tuchoměřice?" → the 312 rows sit on 161's card, and the game check had read 100161
  against 312's trips. Then "yes, please, model these two properly (and potentially remove them from the regional sheet)" → both on
  the 26 Oct timetables (v23): 161 every 30 at :10/:20; 312 one circuit, hourly to škola and to Špejchar, 3 buses; 312 was not on any
  regional sheet. Before explaining why a line skips a stop, check PID's notices for a diversion.

## 8 Nov — Prague 177 one line
- **8 Nov:** "Could we make 177 one simutrans line? I like it more" → since 28 Oct the card had 177A (Mazurská, 21 buses) and 177B
  (the Chodov – Volha shuttle, 2 buses, "a line to build") and called keeping the save's extension an owner choice. v24: one circuit
  in 100177, which the save already runs that way, at 24 buses (one more). A clear request with a known cost needs no question back:
  build it, and put the cost and the real-life difference (the shuttle's own two buses) on the card.

## 18 Nov — Prague AE, BB1, BB2
- **18 Nov:** "In prague bus, do we have the AE?" → no: the sheet takes PID licences 100100–100299 and the AE is 103120, so the
  pipeline never saw it; the PID index listed it as "not on the Prague bus sheet". Then "yes, add AE and similar prague bus lines"
  → "similar" read as the other daytime lines of the 103xxx block (BB1, BB2; IKEA was already in), not night lines. v25: the save
  already had all three as empty game lines (100890, 100921, 100922) in the regional export, so they are checked against it
  instead of copying the X lines' "a line to build". AE: 4 Crossway LE CITY 14.5M from the live map. BB1 + BB2: the live map
  showed one bus switching between both all day; asked, the owner chose one circuit. Fitting each row of the circuit on its own
  gave 4 buses where the timetable runs 3; choosing the three every-48 slot sets together gave 3. The index's "not modelled"
  entries for the X lines and IKEA had been stale since 5 Nov; the index now reads the bus sheet's line list.

## 21 Nov — Prague bus garage codes and X-line buses
- **21 Nov:** "The IKEA says "Kos"?" → a seznam-autobusu.cz depot code (Kosmonosy) that the garage map did not know, printed as
  is; MpB, Vla and Pra were on the sheet too. The map was DPP-centric and global, and "Kla" means a different depot for each
  Arriva company. Then "can you expand those or mark them on hover across all prague/pid sheets?" → only the bus sheet had codes
  (tram and trolleybus show full names, PID regional sheets show no garages). v27: per-operator codes from each operator's depot
  list, a hover note plus a build warning for any code still unknown. Unknown text in a vehicle cell should fail loudly, not ship.
- **21 Nov:** "I'm pretty sure X130 is midibus not articulated", "X25 uses standard buses, not articulated" → the X lines had no
  records, so their designed places fell back to DPP's most common type (SOR NB 18). The live map of 2–3 Nov, polled weeks
  earlier, showed 12 m buses on X9, X25 and X130; on X130 the midibus was a Sunday-evening one, and asked, the owner chose
  "Standard, as seen". For X9 the owner sent the game line (100009, five buses): "please follow if possible - if not, use yours" →
  followed, although each bus is also on a 25 Sep card. Fallback picks need a type check against whatever evidence exists before
  publishing; "designed" must not mean "the operator's commonest bus".
- **21 Nov:** "i have in game 242 243 connected, why don't you?" → 243 has no records; 242's course 1 is logged going over to 243
  every day and the live map shows 1108 on 243 all afternoon. The sheet had 243 on two designed minibuses while 242's third
  course (1106) sat "not needed" — the 117 → 203 mistake of 30 Oct again, because the pair check only looked for lines where
  every course goes over. Asked, the owner chose one card, two lines (v28). The save's 100242/243 (Zbraslav – Kazín, 243's old
  route) is checked against 243. 243 still needs 2 buses on the sheet (0-min turn at Kazín against the 2-min game minimum)
  though one bus runs it in real life; said so rather than bending the rule.
- **21 Nov (later):** "so on 242/243 no bus switches lines, no continuation? if yes, split the cards" → right: over the whole of
  2 and 3 Nov 1108 stayed on 243 and the others on 242; the daily přejezd only says which course is the 243 bus. v29 splits the
  cards again and moves just that bus. Asking "one line or two lines on one card" skipped the first question: is there any
  sharing at all? Check the whole day on the live map before offering to pool.
- **21 Nov:** "can you without me losing faith in you explain, why 232 needs 5 buses?" → it didn't: the round-trip count took
  232's five one-way peak trips (Smíchov → Na Knížecí, no trip back) as buses that return, while the card's own rows left them
  out; the regular 232 is one bus, one course on every recorded day. Say plainly when a number is a bug. Then "could we model the
  one direction trips (by returning empty)?" → v30: a second line 232B every 30 at :01 with an empty return, 1 bus; 232's freed
  designed buses are held out of other cards' picks so X9 and X130 do not move.
- **21 Nov:** "why would on 235 be a 18m bus?" → no reason: 235 has no records, so the fallback took DPP's commonest bus. The
  live map showed 235 and 236 as one pool (three Urbino 8,9 LE alternate the lines at Podhoří every trip); asked, one circuit line
  (v31), 3 buses, timed only at Zámky and Nemocnice Bohnice. The same fallback had 378, 243 and 220 on types they do not run; the
  owner chose to fix the clear ones. Third type complaint in a day (X lines, 235): a designed bus is only as good as its type check.
- **21 Nov:** "the 229 since the vehicles are not shared it seem, split into separate cards" → the card showed three separate lines
  with their own buses, but the live map shows the three lines sharing about ten buses all day. Said so with the evidence instead
  of splitting; asked, the owner wanted to know whether sharing saves buses: 364 + 366 as one circuit gives 8 instead of 9. Then
  "swap 220/221 and publish something sometime" → too many questions in a row; read "221" as 211 (the pair in the question),
  did the swap and published.
- **21 Nov:** "why does it not have four rows like all the other combine lines? WHYY" → v31 had quietly typed 235 + 236 as one
  line timed only at its outer ends, a layout no other card uses, to keep 3 buses. Keep the sheet's conventions; when a rule
  forces a deviation, take the smallest one (here 1 min at Podhoří, v33) and put it in the row, or ask first.
- **21 Nov:** "229 still shows three curcites? WHY I ALWAYS HAVE TO REMIND YOU to finish your work?" → the owner had asked to
  check whether sharing saves buses; it did (9 → 8 with 364 + 366 as one circuit), and I stopped at "say do 364+366". When the
  owner's question has a clear answer under the standing rules (saves a bus, closer to reality), apply it and publish; offer the
  alternative afterwards. v34: 229 own card, 364 + 366 one circuit right after.

## 22 Nov — which Arriva City (PID regional garages)
- **22 Nov:** "The PID files do not say which Arriva City - only arriva city. Look at prague local buses, do it everywhere with the
  proper amount of information. Start very urgently on 332" → the PID regional builder had each bus's garage from the register
  (by the live map's car id) but never printed it; the cell was number · operator only, the operator in the live map's capitals,
  the livery as a slug (pidsedocervena) and the length from a type-name guess (MAN Lion's City 18C and Citaro C2 GÜ as 12 m, SOR NB
  18 as 18 m against the register's 18.75). Benešovsko v3: the Prague bus sheet's cell (number · operator · garage), garage
  checked against the operator (a sold bus keeps its old garage), livery in words, the register's measured lengths, Operators split
  by garage; a render-only change, every timetable value and bus proved unchanged against v2. 332 / 337 / 339 run from Jílové u
  Prahy, 382 / 383 from Malešice. The register (29 Sep) covers only the Prague city operators and seznam-autobusu still answers 429,
  so OAD Kolín, Arriva autobusy, Transdev, ZDAR and the other regional operators show "garage not in the register". Information
  the pipeline already holds belongs on the page: check what a step loads and drops before calling a sheet complete.
- **22 Nov (later):** the same render on the other eleven PID sheets. The register parser (praha-bus `02_register.py`) read only
  `<td class="depots">`; Arriva City's third register page writes `class="no-mobile depots"`, so 100 Kladno buses (87xx–89xx,
  Kladno MHD 03–27) had no garage on any sheet. Fixed and the register rebuilt: exactly those 100 gained "Kladno", nothing else
  changed, and no Prague bus sheet course uses them. 1,126 of 2,060 PID buses now show a garage; 776 are operators the 29 Sep
  register never covered (OAD Kolín, Arriva autobusy, Transdev, ČSAD Slaný, ZDAR …) and say so until a register for them can be
  read. Five sheets' derived data had drifted from what was published (designed-bus wording; Kutnohorsko's 402 card from the 3 Nov
  evening plates check, never published); checked line by line before rendering, no bus or timetable value differed.
- **22 Nov (evening):** "seznam autobusu should work now through CiC?" → it did: the owner's Chrome loads the register normally. Read
  there: 32 operators' lists (operator ids from one vehicle card each), one card per depot code for its full name, cards for
  buses no list holds, and fleet-number matches for buses whose live-map card had no register link. 1,581 of 2,060 bus entries
  now name a garage (was 1,126). Left: 35 MHD Kolín buses (no register link, PID numbers not in OAD Kolín's list), hired buses
  whose register owner is not the live map's operator (ČSAD Střední Čechy buses running for EKOSERVIS / AD Střední Čechy), and
  operators that list no depots. When a source is blocked for scripts, ask whether the owner's browser can read it before
  writing "not available".

## 23 Nov — no more artifacts
- **23 Nov:** "from now no longer any artifacts please, only automaticall commit and publish on the website, make sure the website
  does not link any artifact" → publishing a sheet is now `pnpm sync`, commit, push, done without asking; nothing goes to claude.ai
  artifacts. The site showed each sheet's artifact URL and 9 sheets cross-linked each other through artifact URLs (877 links:
  PID all lines, Praha-východ/-západ → Prague bus, ODIS ↔ Ostrava bus). `pnpm sync` now rewrites those to `/sheet/<slug>` (opened
  in the whole window) from the artifact URLs in the catalogue and publish history, and lists any it cannot map; the sheet page
  dropped its Artifact row; old artifact links in the KB render as links to the sheet's page, or as plain text. Catalogue
  update recipes say "pnpm sync, commit and push" instead of "republish to <artifact>".

## 23 Nov — MHD Pelhřimov + VDV 250
- **23 Nov:** "create MHD Pelhřimov sheet with 250 VDV line extra" → new pipeline `pelhrimov`: CIS JŘ JDF (MHD 355001–355004,
  ICOM transport; 357250, ČSAD AUTOBUSY ČB), the Kraj Vysočina live map found that evening (mapavdv.kr-vysocina.cz, no history),
  and the ICOM / ČSAD registers read in the owner's Chrome. The schedule, roster and coverage run on the ODIS regional scripts
  with `--base pelhrimov`; the only shared change is `config.jdf.line_numbers` (town lines 1–4 instead of 001–004; other
  sheets unchanged). A town network whose few buses rotate over all line numbers: line 1 became one bus's real afternoon
  circuit (1 bus, not 2); line 3's loop runs both ways, and the first design (one line every 60 alternating :15 / :45) failed
  Step 4 while passing patterns existed, so each way is its own line (every 180 / every 240, 5 exact departures instead of 2).
  Run Step 4 before writing the cards, not after. The poll started at 19:12 on Mon 23 Nov, too late for that day's peak;
  version 1 has the lines, version 2 the buses of Tue 24 Nov.
- **23 Nov:** "ask the art session, I saw you doing the nearest match - that's what it is in there for" → the sheet used
  nearest-match stand-ins (IREDO Novociti, Brno Crossway 12M) for two missing objects. New objects go to the art session
  (simutrans-122-0-c1) when the sheet is built; a stand-in is a placeholder, not the answer (`rules/pak-objects.md`).
- **23 Nov (later):** "could we model the other pelhřimov lines, please try to figure it out" → scope chosen as every regional
  line with a stop in Pelhřimov: the ČSAD AUTOBUSY ČB licences 357xxx / 358xxx and its Jindřichův Hradec line 340905 (17 lines,
  read into one area through `jdf.extra_lics`); 401 stays on the PID Benešovsko sheet and the two long-distance lines to Praha are
  left out. The live poller was widened first (it read bus numbers only for MHD and 250) and restarted at 19:46, so Tuesday's poll
  covers every line. `audit/passing_check.py` gave 14 false EACH WAY flags on this JDF sheet: it compared the schedule's expanded
  stop names with the raw JDF names; it now reads a JDF sheet's trips through the sheet's own `nm` + alias (GTFS/PID unchanged).
  When an audit flags a slot's own trip as off the pattern, suspect the audit before the model.
- **23 Nov (later still):** "Keep it, it's okay - but i meant the mhd lines 2 and 4 :D" → "the other Pelhřimov lines" meant the
  two town lines left out by Step 8 (stops all on 1 and 3), not the VDV lines (kept). The owner wants a town's every line number
  on the sheet even when its stops are covered: 2 every 240 and 4 a shift circuit every 480, one bus each. When a request can mean
  the sheet's own listed-but-not-modelled lines, start there.

## 29 Nov — Prague BusAir ("the other AE line")
- **29 Nov:** "can you add the other ae line?" → read first as a second AE line in the save (only 100890 [AE] there), then
  interrupted: "it's not in game - it's in reality (see the new item in pakset), I want ot bring it to the game". The pak's newest
  commit (a59a83b, same day) was BusAir's red MAN Lion's Regio: Dinarica's private airport line hl. n. – Hradčanská – Letiště from
  26 Oct, outside PID. Its timetable is in the CIS JŘ JDF export as line 332005 (officially Český Krumlov – Letiště; trips
  101–116 are the airport shuttle, 8 each way every 2 h). v35: own card after the 103xxx lines, every 120 hand-set (the fit
  only knows intervals up to 60 and said "every 60"), 1 bus (8M5 2240 from the press photos), a line to build; all 162 other
  cards byte-identical. When the owner says "in reality" or points at the pak, look at the real network and the pak's newest
  commits, not the save.
- **29 Nov (later):** "where is the garage for the operator?" → none known: Dinarica is in no register the sheet reads, its
  Hlídač státu fleet list is empty and the press names none; said so and offered the owner's browser. "which pid stop would you
  say this should represent?" → Terminál 1: BusAir boards at the PC Comfort parking stand, directly in front of Terminal 1, and
  the AE turns there in the game; "Letiště" is the AE's alighting stop. v36. A JDF stop with no terminal needs a PID stop picked
  from where the bus really boards, not the nearest name.

## 29 Nov — Pelhřimov bus station (stand bays)
- **29 Nov:** "research Pelhřimov autobusové nádraží - what is the platform layout and which line departs from which?" → the
  JDF export has no stand numbers (stand field empty in all 40 timetables); IDOS departure boards carry `sStand` for every
  departure (VDV board and the separate MHD board), OSM has the two islands. Stands 1–12, 14–18 and V.
- **29 Nov:** "have the non-prague asset session draw the assets ... as compact as possible", then "so one simutrans row? Ask the
  source code session? ... I don't believe you know how to, study" → I had proposed rows of drive-through stands from what I
  assumed; reading the fork code (and the engine session) showed they jam. Before designing anything for the game, read how the
  engine does it; don't recommend from assumption.
- **29 Nov:** "you are free to design fork chagnges ... design for the best" → stand bays (170ba39) instead of a 35-tile comb:
  15 tiles, two roofed islands like the real station. "2 is a must" (waiting bays on lane B's lawn kerb). The first harness run
  with real lines missed 5 of 49: my schedule pattern sent every line through set-down, waiting bay and a loop; own-stand lines
  waiting at their stand fixed it. Then the approach sides: real buses come from two sides and a bay takes one direction —
  found by checking where the stops before and after the station are, which the synthetic test (all buses from the south)
  could not show. "C - but why can't they pass" (a standing bus should just be driven round) → the pull-out change (e68afcf): 49 of 50 on time.

## 30 Nov — Pelhřimov 350410
- **30 Nov:** 350410 was added to the Pelhřimov sheet (v5) after the owner said to skip giving it a stand in the station plan.
  It is the ICOM long-distance line to Praha, Roztyly: one bus every 480. The full `run.py` also ran `01_live.py`, which read the
  24 Nov poll for the first time and put 46 buses on every card. Versions 1–4 never had them, even though the catalog said they did.
  That was rolled back to keep v5 to the one line. Before publishing a rebuild, diff it against the published page: a pipeline
  step that never ran before can change every card, and that change needs its own version and vehicle change list.
- **30 Nov (later):** "why are there no buses on MHD Pelhřimov lines?" and then "yes ... just do your work properly", so v7 reads the
  poll in. The VDV live map shows ICOM buses only by their VDV number, never with a plate, and on 24 Nov 31 of 91 buses had no plate.
  Each of those got a type worked out from the register: ICOM has exactly four MHD buses, all Novocitis; every ČSAD ČB bus in the
  register is a Crossway LE LINE in VDV paint; the 181xx numbers follow the bus type. The reason goes on each card, and the choices
  are listed under "To check" where the owner can flip them. A card that says "type not known" is no use for building the line.

## 2 Dec — what is built in the game
- **2 Dec:** "I'd like to mark which lines I've already rebuilt. So you know if you have to be careful with changes or not." → each
  sheet page has an "In the game" panel where the owner ticks built lines (signed in; the site commits `data/built.json`), and
  `pnpm built` shows the same in the terminal. Each mark keeps a hash of the card it was built from, so a rebuilt card shows as
  "changed since" until the owner marks the change entered. Lines not built on a recorded sheet are free to redesign. A sheet not
  recorded still counts as all built, and so do the old pre-fork lines in the save: they only count as built once the owner rebuilds
  and ticks them ([rules/in-game.md](rules/in-game.md)).

## 2 Dec — the sheets' own wording
- **2 Dec:** on the Prague bus sheet's intro: "this is terrible", then on every sheet's intros and section notes: "all of that
  bothers me". The text outside the cards read like the building sessions' notes: method narration, data-source mechanics,
  owner quotes with dates, file and export names, version history. → [rules/sheet-wording.md](rules/sheet-wording.md): an intro
  of one or two sentences, how to type the values, legends, To check, Not modelled, change lists; the rest goes to the README and
  the KB. Changed in the render scripts and configs, re-rendered from stored data and gated with `tools/wording-gate.mjs`
  (cards, tables and headings unchanged). The site's sheet panel shows dates, what is built and source links only.
- **2 Dec:** the five ODIS sheets had the 25 Oct line-by-line check (and Opavsko's held option B) waiting since 25 Oct; asked,
  the owner chose "Publish all five" after a per-sheet summary (buses, Simutrans lines, retimed lines). A sheet's re-render that
  differs from the published file is a content change: summarise it per sheet and ask before publishing, even with nothing built.
  "windows pc will never come back, finish it": pak paths were repointed to the Mac checkout (`kb/related-projects.md`).

## 2 Dec — the rail sheets on JR2027, in three
- **2 Dec:** "Bring the train sheets into PID, ODIS and long-distance. Bring them into 2027 using all sources and for the built ones
  use the change mechanism to track. Be precise" → asked which structure: "Merge into 3 sheets" (Trains PID / ODIS / long distance),
  ODIS as a new design of every ODIS S/R line. Sorting: PID number → PID sheet (with the neighbouring regional lines), national
  number → long distance. "Redesign RJ/LE fully": nothing on the old RegioJet / Leo Express sheets binds a redesign.
- JR2027 was on the CIS FTP the same day. Before designing, every 2026 script was rebuilt on JR2026 and compared with the
  published sheet (no drift, CRLF only), and `jr_diff.py` matched each modelled train to JR2027. Rank candidates by line number
  and station overlap before minutes: by minutes alone S2 Kolín looked replaced by R41, while it was only renumbered (25837 → 5837).
  A number can also be reused for another train (S9 9147 no longer reaches Milovice).
- The owner closed the game for a read-only save export, and every change list compares the card with the save, not only with
  the old sheet. It found what the sheets alone could not: S75 with 2 trains instead of 3, R45 every 210, S40 Slaný never moved
  to 91, 062 / 064 offsets in the wrong hour, missing entries. The owner's own additions in the save (timing points at Pardubice,
  Zámrsk, Svitavy; Kolín sidings on S2, R23, R42) are kept with 2027 values, not "fixed" away.
- "Use CiC": vagonweb now blocks scripts with a JavaScript check; it reads fine in the owner's Chrome. Five parallel tabs got
  "Access denied" for a while ("vagonweb works for me" — it recovered): one tab, slowly.

## 2 Dec — Prague MHD on the 13 Dec timetable, the bus-types poll
- **2 Dec:** "Update the Prague MHD sheets for the new timetable and setup the job to get the bus types" → today's PID export already
  runs to 15 Dec, so the 13 Dec timetable could be read before it starts (Tue 15 Dec). The 9 Dec vs 15 Dec diff showed what 13 Dec
  itself changes (11 city bus lines, no tram or trolleybus line); the diff against each sheet's own data day showed far more, mostly
  works that ended or still run. Each difference was put to one test, the 2 Nov rule: is it caused by a works notice still running on
  the service day? (pid.cz notices read for every line.) Bus v39 moved 20 lines on a second later export (`gtfs_lines_later`) and kept
  156 cards byte-identical; trolleybus v10 moved 51 and 53. Trams stay: nothing changes for them on 13 Dec, and the Žižkov closure
  ends on 18 Dec, after the export's last day — the reverse change sheet needs the export that covers Mon 21 Dec.
- A probe with every line on the new export is a candidate list, not the answer: hand-set rows (`schedule_overrides`) never follow
  the feed, so 211, 221, 318, 139, 161 + 312 and 191 looked unchanged until their rows were re-read by hand; the probe's bus swaps
  (203) and its new X line (X399, a Kladno regional express) were side effects. A line whose new export still carries a detour after
  the notice's end date (164, Makovského) is still on works: compare with a day inside the notice before moving it.
- The auto rules redesign a built line when its minutes move (191 became one 15-bus circuit, 318's branch circuit two plain lines and
  a bus more). For a built line keep the structure unless the new one saves a bus: `simlines.separate` and `group_modes` hold it.
- The bus types: the PID live map's vehicle window gives type, operator and course for every bus, but the poller skipped Prague city
  lines (the Prague sheet had seznam-autobusu records then). `01_live_poll.py --city` reads them too. The Mac has no
  `SetThreadExecutionState`: the poller starts `caffeinate -i -s`. A launchd job may not read OneDrive (`Operation not permitted`
  on a script in `~/Library/CloudStorage`), so the job runs a copy from `~/Library/Application Support/pid-live-poll/` and copies each
  day into the working folder; tested from launchd itself before relying on it. The map numbers only ~25 of ~400 trams.
- **2 Dec (later):** "the s65 should through run with středokluky - do I see that?" then "I WANT REAL TRAINs why are we breaking
  this again" → the first JR2027 S5 part kept S54 as the old Hostivice circuit (to match the save, "fewest moves") and added a
  separate S65 Smíchov – Hostivice card, although JR2027 runs the same trains Smíchov – Hostivice (reverse) – Noutonice /
  Středokluky. Fewest moves never outranks the real structure: when the real trains change (here they now start at Smíchov),
  model the real trains and put the move on the change list.
- **2 Dec (later still):** I then over-applied it ("never split through trains", S6 to be run through to Frenštát, a Suchdol –
  Budišov line) and the owner stopped it: "STOP, that's all wrong". Intent: the real peak structure as it is. S6's real peak is
  Ostrava – Frýdlant with separate Frýdlant – whatever trains (the few evening through trains don't make the pattern); the
  Budišov trains really end at Vítkov, so no Budišov line and no invented shuttle. S54: "2 hour Smíchov → Hostivice, 4 hour
  Smíchov → Středokluky and 4 hour Smíchov → Noutonice". Don't turn one correction into a sweeping rule; check each line against
  its real trains.
- **2 Dec (R49 3:1):** I held R49 2 min at Heřmaničky on a `check_track.py` flag; the owner: "R49 no single track and heřmaničky
  is not a station". The checker only infers single track from real trains never meeting there; check the line (or ask)
  before changing real minutes on its word.
- **2 Dec (Prague change list):** the 13 Dec change list was only in the session's chat report; on the site an amber line opens
  its card, which shows the new values only, so the owner found nothing to type ("When I click 139 I don't see what to change").
  Every change list now goes on the sheet itself, with an entry per amber line that the site links to (`kb/rules/in-game.md`).
  The owner also asked for the bus sheet's Game check (save of 29 Sep) to be brought up to date: a stale save comparison is
  misleading once lines are built. Checking the list against the save found 246 already as the new card (nothing to type)
  and 252, 254, 274 not in the save.
- **2 Dec (Prague v40 → v41):** "you sure of 139? what can I do for you to do the work properly?" The change list was right
  (Komořany :05 → :04, Zbraslav :02 → :01), but the 139 card's own save block listed the whole Komořany loop as "extra in the
  game": the save now runs 139 as one circuit and the Game check still split a round into two halves at the PID termini. v40 was
  published without opening the page. Fixed by splitting at the timed entries (and name matching for "hl.sil.", "rozc.",
  repeated towns); stops differ 46 → 34. Open the published page and read the touched cards before saying it is done.
- **2 Dec (T stops, 100–108):** I put "318 Trnová: Offset 8 → 7" on the change list; the owner had typed 8 on purpose: "Because it
  is T type, it uses real not offsetted departure". The save export carries the stop type, so the cards now read it: four more
  T stops had the 1-min-early value (236, 238, 242, 243) and three already the real one (101, 120L, 216). A change list built
  against the save must read the entry's stop type, not only its numbers. Also: "100-108 are not frozen - you know have the
  change detection rule which superseded": a newer mechanism retires an old safeguard; the KB still said frozen, so check old
  rules against newer ones before obeying them.

## 3 Dec — the PID regional sheets on the 13 Dec timetable
- **3 Dec:** "if I build 406 now, will it be to 2027 timetable?" → no, every regional PID sheet was on the 2 Nov timetable. Then
  "prepare all regional PID sheets for the new timetable with all the changes … most lines do not need changes. The vehicles can
  remain from 2026 roster where possible, we'll do a sanity check once the buses are on the road." The 3 Dec export (to 16 Dec),
  service day Tue 15 Dec, as the Prague bus sheet.
- First the whole pipeline was rebuilt on the old data on the Mac: no timetable or bus drift; only pak objects the fleet desk had
  added since. That rebuild also showed the 2 Dec wording lived in a generated file (moved to `lines.json`).
- The published design was run on both days and sorted per line; designs whose legs had no trip went to designers, six of them
  (two oblasts each), then three independent reviewers on Fable. **A typed-value diff misses 1–3 min shifts** (hand-set rows keep
  their values, Step 4 passes within 3 min): every designer found lines the sort had called unchanged. Compare exact hits per
  leg after a feed change (`rules/bus-sheets.md`). The review then found no wrong typed minute but about 50 card texts that quoted
  2 Nov running times or minutes, and four slots off by 1–4 min.
- **The export can be incomplete:** from 14 Dec it lacked most weekday trips of seven Votice lines while pid.cz had their 13 Dec
  timetables. Check a line whose trips collapse against pid.cz before redesigning it.
- **A one-way detour on the old data day:** on 2 Nov every 337 / 339 trip towards Prague ran via Štiřín and Petříkov (no current
  notice names it); on 15 Dec all run via Mandava. The owner ticked 337 and 339 as built during the work, so the route and minute
  changes went on the sheet's change list. `git pull` again before publishing: the register moves while a session works.
- A new line since the poll (X399, 697) shows "N more buses to come" instead of silently fewer buses; the save check now matches
  the feed's abbreviations ("Jiřičky, st.sil.") with the save's full names, which had shown built 401 as missing a stop.
- **3 Dec (later):** "337 changed from every 60 to every 30 but I don't think so?" → it hadn't: the change list wrote "Every 120 → 60"
  for an entry whose two values (:35 / :37) became one (:37). Say what the service does ("still one bus an hour"), not only the field.
- **3 Dec (later):** "The ostředek is a transfer terminal … have there scheduled stop … ask the village session to export you
  Ostředek and propose layout changes so all buses have their own stand" → 406, 770 and 798 get a timed Ostředek entry at the
  real minute (`timed_stops`); the village session (an engine session) exports the area and tests a stand-bay layout for the
  seven buses of the :00 pulse (real station: 2 stands).
- **3 Dec (later):** "don't you have Ostředek and Divišov in the wrong order for the back trip? Are you sure you didn't mix the
  branches of 406?" → the values were right (checked trip by trip: Vlašim 13:20 → Divišov 13:46 → Ostředek 14:00), but the rows
  were in core-point order and each listed its own clock times from 12:00, so the pairs could not be read. Timing-point rows now
  follow the route and show the same buses' times as the leg's terminal row.
- **3 Dec (later):** "can you mark each line which takes which stand? Just so I don't accidently put more than one line to one?" →
  stands numbered (Ostředek 1–7, Divišov A/B) on every card row at the stop and listed per stop. Then "the terminating lines have
  layover bay, so count with that - and yes to 770, we can reuse those if they don't meet": lines that never meet may share a
  stand (Divišov back to 5: 790 then 789 on A3, their set-downs on free B stands).
- **3 Dec (later):** "Think of the format - I need STOP NAME - direction - stand and list of lines and number of stand at each
  timing point. Currently it was hard" → the transfer stops are one table, Stop | Direction | Stand | Lines (a row per stand,
  grouped), and each card's entry table has a Stand column next to the entry, so the stand is beside the values typed there.
- **3 Dec (later):** the network rollout first timed every line of every guaranteed connection (604 rows at ~160 stops). Asked for
  the smallest examples, the owner: "that one does not need timed. The waiting one should only count. Aka at least one line is
  waiting (different arrival / departure)" → 61 timing points at 44 stops. Showing the smallest real case before a bulk change
  is what caught it.
- **3 Dec (later):** "you can do all hold back, just mark as changed because of this. All the sheets need the description/table
  with the list of stands", then "You realize that only waiting lines need custom stand, all others can share, right?" → every
  PID sheet has a Transfer stops table; a stand of its own only for a waiting line, one shared stand per direction for the rest
  (185 stands at 42 stops instead of the session's 209); 401 and 333 on the change lists.
- **4 Dec:** "how does Ostředek work in reality?" → a timed hub at :00, two PID stands, the guarantee (drivers wait 10–15 min)
  makes changes work although 770 / 798 show no wait. Then the intent: find real hubs with the waiting test, time every line at a
  hub at its real minute (no holding later), and use PID's real stands instead of invented ones. 35 hubs, 115 PID stands; 401,
  406, 337 (built) and 333 (Prague) on the change lists.
- **4 Dec (later):** "the stands are wrong again - how can ostředek use 1 stand with multiple buses? That's why we had A1, A2 -
  I've tried", then "Loket is a točna, so no directions. Use your knowledge of the situation" → PID's stand numbers are kept,
  but a stand with several buses at once is a row of bays; turning loops are one row; the owner's tested marks win. A mechanical
  direction test (prev/next stop) flagged loops and bus stations falsely: judge the kind of stop instead.
- **4 Dec:** 406 in the game: two buses for the same 06:00, one 21 min late, "I usually see 2/4 buses standing at Roztyly" → the
  design had the circuit turn at Roztyly in 0 minutes (lay 0) to fit 4 buses, but the real buses stand about 2 hours there
  between the branches (2 Nov live map: 7930, 7927, 7852), and in the game a bus a minute late misses a 0-minute turn and waits
  for the next slot. 406 needs 6 buses. A `lay: 0` is only for a turn the real buses make (check the bus chains), never to save a bus.
- **4 Dec:** checking 406 against a fresh save export, I took the game's midnight count for a fault ("NAAH, I count differently
  than the game - you know this from rules"). The sheets' 01:00 count is the owner's own convention; only the typed values are
  compared. The real find was one typed value: 406's Ostředek entry towards Praha at 0 instead of 60.
- **4 Dec:** "PID has some direct buses (at Dobříš and Příbram) - can you find them?" → PID's `block_id` (408 line pairs). "model
  all based on all modeling rules you know of" → by the rules only two-way through running makes a through line (6 pairs, 4
  changed); the owner's own examples (Příbram, Dobříš) are one-way and stay notes, with the bus cost of the alternative.
- **4 Dec:** 426 stood 44 min at Benešov (a timed stop): the bus left Roztyly 6 late because the sheet had a 0-minute turn
  there, and the typed Leave up to 7 turned that into an hour's wait. The real buses (2 Nov) stand an hour at Roztyly; 401 the
  same at both ends (65 / 70 min, sheet 5 / 10). A "0-minute turn as in the timetable" from matching arrivals to departures
  is not evidence: read the turns of the real buses (BUS column in the reading) before setting `lay` or a bus count. A
  timed stop on the way needs a wide Leave up to (30 at every 60), or a slightly late bus waits a whole interval.
- **4 Dec:** 483 ran every trip on to Vranovská Lhota because its branch had only 2 trips each way in the afternoon. The owner:
  "half and half? based on the return trips?" The real bus alternates (13:06 / 15:01 to Vranov, 14:01 / 16:01 to Chocerady),
  so the Plzeň 4 form fits: one line every 120 with Ostředek twice. Before extending every trip over a thin branch, check
  whether the bus alternates.
- **4 Dec:** 842 "departs in very uneven interval from Vlašim": its Čechtice short was built on the one odd trip (15:30)
  because one bus could turn it, which put it 15 min behind the :15 Dolní Kralovice bus every 2 hours (gaps 15 / 105).
  The regular shorts (:20 / :22 in even hours) interleave with the main line as in reality, for 1 bus more. When a line
  has two Simutrans lines every 120 on one stretch, check the combined departures there are as even as the real ones.
- **4 Dec:** 846 stayed amber however often the owner pressed Entered: their page was opened before the 846 stand change was
  published (old card hash), while the server stamps every mark with the current card's hash, so the two never met. The
  in-game panel now compares the sheet's text hash with the live site's, asks for a reload when they differ, and the server
  refuses a save from a page with older text (it would record a change the owner never saw as entered). If a line won't turn
  green, reload first.
- **6 Dec:** "The 453 timetable calls for COMETT Plus vehicle, but I can't find it … Prefer creating a new one over reusing a
  wrong one." The PID regional type rules match by substring, first hit wins, so "Crossway LE LINE 12M ELEC" fell into the
  diesel "Crossway LE LINE 12M" object; and that object's text never named COMETT PLUS. The pak session drew
  `VZ-PID-Crossway_LE_Line_12M_ELEC-pidsedocervena` (battery) and added COMETT PLUS to the diesel object's text. A variant of
  a type (ELEC, Hybrid, NP, CNG) needs its own rule ahead of the base type, and a wrong drive or variant is a missing object:
  request it, don't reuse the near one (`rules/pak-objects.md`).
- **7 Dec:** "you say in pid sheet that s4 train goes to masarykovo - well are you sure?" and then a ČD notice (26270): S4
  is cut at Praha-Bubny from 13 Dec 2026 to 31 Aug 2027, and PID 237441 (updated that day) adds S5 / S54 7:00 – 18:00. The
  JR2027 sheet had read the 12 Dec end of the old notice as the end of the works and sent S4 and S5 back to Masarykovo; the
  2 Dec works folder had no line-120 or 091 notice for 2027. First answer was a confident "yes" from the
  annual data: when the owner doubts a works fact, check the carriers' notices before answering. S4 and S5 + S45 are cut at
  Bubny again (the save already had it, so S4 needs nothing typed). `rules/rail-sheets.md` → Engineering works.
- **7 Dec:** "how to solve the r24 arriva?" … "what about arriva eshop? we know 12 Dec can't run so test". The Arriva shop on
  10 Dec sold R24 only from Praha-Dejvice (control passed); on Wed 13 Jan 2027 R 1226 leaves Masarykovo 15:00 and R 1229
  arrives 16:53, only R 1225 has "přesun MHD". R24 keeps Masarykovo on the long-distance sheet. A ticket shop tested on a
  known closure day is a valid works source when no notice exists (`rules/rail-sheets.md`).
- **10 Dec:** 340 (Praha-západ) had no bus on one service and its card could not be understood: the page was rendered before
  04_vehicles reran, and the note told the design's history in one long paragraph. The owner understood it at once from a map of
  the two roads and the stops in typing order, and wanted the page to say that. A line that takes different roads out and back,
  or changes number on the way, gets `route_map` and `stop_list` in `lines.json`, and a note that only says which road each
  service takes. After a split, rerun 04_vehicles and only then render.
- **10 Dec:** the same stale bus lists on other sheets: the Havířovsko and Novojičínsko rosters were older than their schedules
  (redesigned 25 Oct, roster of 22 Oct), so 16 lines had a bus too many or too few, and 662's fourth bus was not on its page.
  Compare buses listed with buses needed on every line before publishing, and rerun the roster step after every redesign.
  A line whose only bus is counted elsewhere says so and names the type, not "no bus ran this line".
- **10 Dec:** 341 Libeř had a timing point at Dolní Břežany with no stand, and 32 other rows too. `08c_real_stands.py` gave a
  trip's stand to the first Simutrans line of the PID line that passes the trip's destination *town*: a short service (Libeř lies
  on the way to Jílové) or a town bus (every MHD Říčany trip ends in Říčany) left its stand on another row, some of them wrong.
  It now matches each trip to its own leg (`--merge` fills in and corrects, keeps hand-set stands). A blank Stand cell at a hub
  is a fault: check for one before publishing. Stands filled in later are yellow (`stands_new` in `lines.json`).
- **10 Dec:** "How will you … handle the Mosty u Jablunkova zastávka stop?" The sheet had dropped it (S2's note said every other
  train goes there, the data says four a day, three of them in the afternoon peak), though the save's Os320/2 serves it and
  nothing else does. The first fix let the train stand 12 min at the zastávka: "have you checked if it can stand on
  zastávka? won't it block?" It would, on the main line. The answer was in the save: Os320/2 drops everyone, waits on Mosty
  track 1 and returns to pick up. Before dropping or redesigning a stop, read what the owner built there, entry by entry
  (stop types, platforms), and before any stay at a halt list the trains that pass it (`rules/rail-sheets.md`).
- **10 Dec:** "can you make sure this is included in our sheets?" with a link to PID's Facebook post (Brandýs, 4 Jan 2027). The post
  names only highlights; pid.cz's notice and article list every line, with draft PDFs. The sheets took the drafts at once
  (`rules/bus-sheets.md`), with the recheck on the trigger list.
- **10 Dec:** "where is R9 to Jihlava? I expect full R9 to be in". Half of R9's trains sat under Not modelled because no train in the
  save goes to Jihlava yet. A missing station in the save is something to build, not a reason to drop half a line
  (`rules/rail-sheets.md`). Same message: the München trains still said Ex6, though the JR2027 data numbers them 36. At a timetable
  change, check every card's name against the line number in the data.
- **10 Dec:** "The odstavné nádraží is ČD, is it not?" R9 had passed to RegioJet and kept ČD's depot. The data had the answer: only
  ČD trains run to Praha Jih, and RegioJet's empty runs all go to Praha-Malešice, where its lines in the save wait already.
- **10 Dec:** "So the rest of R9 is now working, well named etc?" The times were right, the page around them was not: two cards
  both called R9, and a change list that told the owner to remove "Praha hlavní nádraží" and Brno odstavné nádraží because the 2026
  sheet spelled stops differently and listed depots. Read the change list as the person typing it in, and when a line changes
  carrier, say that its trains change.
- **11 Dec:** "The PID trains passing through Hostivice due to transfers should be timed" → S5 + S45 and R45 only had Kladno
  timed on the way, because their 1 – 2 min at Hostivice are under the 5-min rule. Both get Hostivice entries at the real minutes.
  "where is R24?" → R24 was left for a later question because its card is on the long-distance sheet. A station rule covers every
  PID train that stops there, whichever sheet its card is on.

## 11 Dec — one set of sheets per kraj
- **11 Dec:** "I like the structure PER KRAJ … each kraj should have a sheet or set of sheets" → `kb/plan-per-kraj.md` (dry run, three
  pilots for approval first). On the plan: "yes, use CiC and seznam autobusu wherever possible; if you truly have no record of
  the real ones, then you decide. At the end we should have a list of all bus types and liveries we can give to assets session …
  If coach has more than one Czech stop, it should be in", then "each transport agency has different length of bus; for the busy
  lines use the longest buses" → `rules/bus-sheets.md`.
- **11 Dec:** "Your Olomouc sheet don't have the full stop list", "I am building from it (because otherwise I would not know which
  variant you choose)" → city cards had never listed stops. Adding them showed that the sheet's timetable was out of date (DPMO changed it
  on 22 Nov), and that "the most common trip" is the wrong way to pick a variant: 25's commonest trip runs via Holice, while the typed :26
  runs via Týnecká. The variant is the one the typed minute belongs to (`rules/city-fleet-sheets.md`).
- **11 Dec:** asked whether Olomouc 12 should run on to Průmyslová (one more bus, two stops nobody else serves): "12 what your rules
  tell you is the answer". The coverage rule decides it; a choice a rule already makes is never a question, also when it costs a bus.
- **11 Dec:** "no branching in 12? I don't know Olomouc so I must trust you (I know Prague/PID so I could challenge you), now you are
  responsible for this" → outside Prague nobody catches a wrong choice, so every line is read against every rule before it is shown: all
  afternoon trips by pair of ends, both ways. For Olomouc that moved 25 (its real end is Kaufland), 31 (two ends in turn with one bus,
  instead of dropping one) and 42 (four stops only it serves). 12 has no branch: its trips to Průmyslová come out as 19 and go back as 12.
- **11 Dec:** "arrive by 19, leave as 12 is just the fun thing I'd love the sheets to consider (notice 158/195 in Prague)", "look across
  the republic where it makes sense; that's the logic I expect of you - all the previous rules and this one as well" → Olomouc 12 + 19 are
  one circuit (9 buses, as many as apart); a standard step on every sheet (`rules/bus-sheets.md`). I had seen the buses change line and
  filed it as the reason *not* to model something; a real oddity of the network is what the owner wants to see in the game.
- **11 Dec:** "mark that I am interested in přímé vozy across trains (splitting/uncoupling) and must be models, přímé vozy across buses
  (when one line changes the number) and these switching. Only limit - the number of stops must be less than 256" → `rules/bus-sheets.md`
  "Through vehicles are modelled, always", `rules/rail-sheets.md`. It overrides the older limits (a saved bus, both ways, one sheet); the
  one-way pairs left as notes on 4 Dec (Příbram 393 → 472 / 521, 354 ⇄ 662 …) are to be taken up when their sheets are next done.
- **11 Dec:** an independent agent was set on the finished Olomouc page to prove it wrong. It confirmed 12 + 19 from the course numbers in the
  feed's trip ids, and found what the author had missed: 15 and 20 typed to the wrong trips (trips that pass a terminus, or end short of it,
  were left out or counted as full ones), and trams 3 and 5, whose card said "one alternating circulation cannot work" while four of the
  six real trams do exactly that. A "cannot" on a sheet is a claim to check like any minute. Every sheet gets such a check before it is shown.
- **11 Dec:** "will you solve the bug?" (the rail loader that dropped trains published as separate Mon–Thu and Fri records). It had been worked
  round in one part and reported as a remark. A fault found in a shared tool is fixed in the tool, at once, and every sheet built from it
  rebuilt and compared: here no typed value changed, a few early and late trains joined the cards' lists, and EC 175 / 174 showed up as
  through trains Bad Schandau – Praha – Kúty.
- **11 Dec:** "you will work on the long-distance sheet? Which part of my original prompt gives you that idea?" None: trains go on the regional
  sheets, so there will be no long-distance sheet to work on. Check a plan against the owner's own words before stating it.
- **11 Dec:** the independent check of Svitavsko found, before the owner saw it: a train line that would have waited for a partner that was not
  coming (an hourly line coupled with a three-hourly one); the real last stop missing at Polička (the pipeline's `terminus_alias` hid it and the
  coverage check could not see it); 880 and 882, whose buses swap in all four afternoon rounds; a change list that told the owner to remove a
  correct stop; and a sentence read as a stop name. A stop merged for the pipeline's sake still goes in the stop list.
- **11 Dec (Pardubický kraj):** each new sheet had a designer, then an independent verifier, then one check across the kraj. The verifiers found
  on every sheet something the owner would have built wrong (ghost trips and two buses on one real trip on Pardubicko's 610, lines already in
  the save shown as new on Orlickoústecko, an outstation line timed at the outbound rate on Chrudimsko). The kraj check found what no single
  sheet could: a bus that switches line across two sheets typed on neither, a line on no sheet (Přelouč town line), and plan ties that would
  have put a designed train on a second sheet. Keep all three checks for every kraj.
- **11 Dec:** the roster labelled every operator but three as BusLine Pardubicko, and gave each sheet its buses alone, so a bus could be on two
  sheets. Operators now come from the timetable; buses are handed out sheet by sheet (`--after`), and where an operator has no free bus left
  the page says "extra" and counts them.

## 15 Dec — Trutnovsko, first part
- **15 Dec:** "Do we have R10 2027?" → a draft existed in the working folder while "PID: all lines" said R10 was modelled on Trains PID: the index counts a
  line as modelled when a rail sheet's text names it, and the S2 notes do. On a per-kraj page only card names count. Check a claim on an index page
  against the card itself.
- **15 Dec:** "Could you do skeleton railway from Hradec Králové to Jaroměř … the skeleton you built yourself for Jihlava … we could try coupling/uncoupling"
  → track, sheet and coupling in one go. The drafts said "no split proven" because only the timetable data had been read; vagonweb showed two. Read it
  before a design is called finished. Test a timetable with every line that shares the track, at real train counts, not with one train.
- **15 Dec:** the working folder holds the sheets of the paused kraj rollout, and `pnpm sync` would have published all of them. Run `pnpm sync -- --dry` first; to
  publish one sheet, sync in a fresh clone and take over only its files and its entry in `data/sheets.json`.
- **15 Dec:** the independent check found what 34 game hours of test runs could not: the save's R10/2 had its Hradec Králové departure as All off, so nobody would ever board.
  A test shows that trains run, not that people ride: compare the stop types of every entry the card keeps. Call stop types by the game's names (Terminal, All off, Regular).
- **15 Dec:** "I think Pardubice centrum in real life has only two platforms … can you try to imagine how the operations go?" → I had asked for 3 – 4 tracks by letting every
  line wait for its own next departure. With each arrival taking the next departure of the same unit type, two tracks work, and one unit is saved. When the waits
  need more tracks than the real station has, the units change lines there: look for that before asking the owner for more track.

## 16 Dec — R10 order, 031 on two sheets
- **16 Dec:** "I am seeing 013 Jaroměř as every 120 minut" → the two Os that make 031 hourly are on Pardubicko; the only pointer was one line above the cards. Splitting the
  sheets is fine (owner), but say on the card itself where the rest of the line is.
- **16 Dec:** "the diesel part is running in front of the electric part. I'd like it the other way around" → swapping the roles looked right in the engine's notes and in a first run; it failed
  once every train kept its real minutes. Test a coupling change with the card's own "Leave up to" values and until trains have gone round twice. Say on a card which part leads.
- **16 Dec:** "the 238 needs a point in Pardubice-Rosice, because there is úvrať" → added both ways on the full line and the built part; rule in `rules/rail-sheets.md`.

## 17 Dec — slot slips, 010 merged
- **17 Dec:** an S9 stood 18+ min at Praha-Vysočany. Cause: at Milovice it arrived 5 min after the :33 slot and left in it (automatic
  window 15) instead of waiting for :03; the surplus train then waited 30 min at Vysočany every lap. A 12-hour run of the whole map
  found the same on S98, S36, Ex7, S99, S45, RJ2, Ex4 and S31. A short "Leave up to" and new fields were rejected; engine rules A
  and B were approved instead (`rules/fork-schedule.md`). To find such lines: compare per stretch the whole intervals the card's
  round trip plans with what trains do in a run (a whole-map run with the engine's stop log; the script was a scratch file).
- **17 Dec:** 010S and 010 merged into one 010 circuit (6 trains, 34 min at Kolín). The real trains carry S10 (PID) only Kolín –
  Přelouč. Pardubicko and Svitavsko still show the old cards: rebuilding them would also publish unrelated 12 Dec bus changes in the
  working folder (requested object names; a Litomyšl town bus switched to a VZ-MHDLitomysl object that does not exist).
- **17 Dec:** "i'm not typing the arrival offsets on all trains - they make train wait in praha hln where there is not enough platforms" →
  the shared builder no longer times Praha hl. n. before a depot run (rule in `rules/rail-sheets.md`); Trains: long distance and Trutnovsko rebuilt.
  Orlickoústecko's Ex32 still shows the entry until that sheet can be rebuilt (its working copy holds unpublished bus changes).

## 17–18 Dec — Praha and Středočeský onto per-kraj pages
- **17 Dec:** 448 → 318 at Řitka: "joint" → one Simutrans line on card 318 (Praha: buses), with its change list. 186 → 396 at Nádraží
  Satalice: "I have that already" → not on a card, the page says so. 161's change box named 312K's bus 4534 while the card has 3942:
  "correct and mark as change" → corrected, with a correction item on the change list.
- **17 Dec:** "All pairs before publishing" → an overnight multi-agent run modelled most through pairs; network drops cut several steps and
  its scratch folder went with /tmp. Every step's report survived in the run journal (session folder `subagents/workflows/<run>/journal.jsonl`)
  and the files it wrote in Write calls can be read back from the agents' transcripts.
- **18 Dec:** asked which pairs still to model, the first count ("about 20", from the runs' reports) was wrong: counted directly, 406 pairs met
  the bar, 99 of them in PID's own blocks. "Planned blocks only" → the rule in `rules/bus-sheets.md`. Count before asking.
- **18 Dec:** "do not keep the old sheets around on published site", "respect the built status of legacy sheets" → the twelve PID regional
  sheets, PID: all lines, the Prague bus, tram and trolleybus sheets and Pilot Benešovsko left the site (catalog status `retired`; their files
  stay pipeline inputs). The 14 pages keep their own built marks (`kraj/build.py` OWN_REGISTER), and `tools/carry-kraj-marks.mjs` moved the
  marks over: unchanged cards built, changed ones amber with their change list. `pnpm sync -- --only … --drop …` publishes only named sheets.
- **18 Dec:** the 06_render timing-row fix (a row timed from the slot's own trip) was on for three oblasti only; now on for all, with 315 kept
  on its old values: built that day, and both minutes are real for some of its trips (fewest moves).
- **18 Dec:** the Žižkov – Ohrada tram closure ended (trams from 19 Dec): "undo the moves" → the trams that moved on 13 Oct go back to their
  lines of 27 Sep, values from the 22 Dec timetable; 30, 37 and X9 go; line 35 (two days only) left out.
- **18 Dec:** design agents worked in sandboxes whose `odis-regional-hko` was a symlink; run_oblast's relative paths then ran in the working folder
  (same content, but their checks never saw their own edits). Two agents caught it; sandboxes now copy every folder a step runs from.
- **18 Dec:** the owner kept ticking Mladoboleslavsko lines (699, 712, 713, 714) while the pages were redesigned; 712 and 714 had been changed as
  "not built". `git pull` again right before merging designs and before carrying marks, and give each newly built card its change list.
- **18 Dec:** "594 595 so what am I to do?", then "how could you even put a line without a bus on?" → the bus scan had flagged 594 + 595 as short
  (no free AKV bus) and I published it as an "open point". The card had split one real bus's afternoon (7303: 14:11 round, then 15:25 on as
  595) over two Simutrans lines, so the page needed 3 buses where the real line uses 2. A shortfall is a design error, not an open point:
  regrouped by the real buses (594: 7302, 594 + 595: 7303), and the render now fails on any line short of buses.
- **18 Dec:** the owner narrowed "every run-on in PID's blocks": through joins (passengers stay on) always, switching joins only where they
  save a bus. PID's `block_id` is the through marker (1,854 of 36,330 bus trips, in pairs and threes), not a vehicle day.
- **18 Dec:** "how do you know i built 846 + 847? look at the running game - i did not" → I read the 4 Dec marks on cards 846 and 847 as the
  joint line being built; every Benešovsko and Praha-západ join first went on the site that day. A mark is for the card as it was then:
  check the published sheet's history (`git log -S`) before calling a joint line built.
- **18 Dec (evening):** the switching-join audit (5 agents, sandboxes, merged by hand): through joins stay; switching joins split where they
  save no bus, except closing turns the real bus makes on the poll days (owner: "look at the real world"). Bus totals: Benešovsko 155 → 154,
  Příbramsko 151 → 150, Praha-západ 95 → 90, Kladensko 174 → 172, Nymbursko 70 → 69, Rakovnicko 58 → 57, Praha-východ 135 → 134. Praha buses: five
  pools of 17 Dec typed apart again (the save already had them apart), 195 + 158 stays joined (tie, joined in the save).
- **18 Dec:** rebuilding Benešovsko, Příbramsko and Praha-západ after the marks moved to the page registers dropped their bus change lists:
  `benesovsko_text.changed()` read the marks under the retired `pid-*` slugs. It now falls back to the page's own register, and
  `build.py own_register` drops the entries of cards the register has as built with the page card's hash (those three pages only:
  Praha buses keeps entries of ticked cards that still hold work, e.g. 104's stop to build). Check after every rebuild that each amber
  card has its `chg-` entry.
- **18 Dec:** a mark moves to a restored card only when the card the owner ticked (`git show dd2f128^:…`) differs from it in wording only
  (notes, bus notes, the save comparison): Benešovsko 452, 453, 455, 457, 459, Praha-západ 309, 327, 336, 338; ten Praha bus cards were
  byte-identical to their marks' cards.
- **19 Dec (Jihomoravský):** five regional designs by background agents, each through an independent xhigh review, fixes and a
  confirmation, then one kraj-wide cross-check. The cross-check still found six must-fix errors the per-sheet reviews missed: a line
  typed nowhere (661), a round each of two pages said the other typed (48 / 151 at Kobylnice), a regional line filed as a coach because
  its licence looked international (910 via Skalica), made-up buses where real DPMB buses were free (the roster never matched fleet
  numbers), Tišnov's track count, and trains in the kraj named on no page. Always run the kraj-wide check before publishing.
- **19 Dec:** a page that takes its own register (`OWN_REGISTER`) moves the old sheet's card to `data-from`; a page check that compared
  `data-src` with the old sheet (brno_koleje_check) has to read `data-from` instead.
- **19 Dec:** handing buses out sheet by sheet let an earlier sheet take as *designed* buses the ones recorded on a later sheet's lines
  (Blanensko took 304's; Břeclavsko took 104's), so the later lines got made-up buses. `roster.py` now keeps every bus recorded on
  another sheet's licence for that sheet. Rerunning older kraje's rosters may now move designed buses: check before republishing them.
- **19 Dec:** publishing before the confirm round of the fixes was a mistake: the fixes themselves had new errors (a DPMB bus given to
  ČSAD Tišnov's 311, a stop list following the wrong trip). Fix, confirm, then publish.
- **19 Dec:** "The 717 used to be every 2hrs, now is every 4hrs why? And don't even suggest error" → the 18 Dec switching-join audit cut
  717 + 733 to the two real Vlastibořice rounds, and 717's other trips fell off the card. The audit counted "apart" with the detached trips
  dropped, so the same brief lost real trips on ten cards. Counting every real trip, seven joins came back and three trips got lines of
  their own (`kb/rules/bus-sheets.md`, "Apart means typed apart"). A slot check per stop and minute, before against after, finds such losses;
  a set per stop missed Mníšek 18:45 behind 446 + 688's 18:45. When a new line takes a free designed bus, check the pins that run after
  04: `pin_merge` and the split pin files pin nothing at all if one of their buses sits on a line they do not set (419 12:10 took 9876,
  `04c_pins.py pin_19dec` now gives it an unreserved bus). A note edited after `run_oblast` does not reach the page until `run_oblast`
  runs again (the notes travel in schedule.json); `ingame_changes` only needs `00_config`.
- **19 Dec (Jihomoravský, same error):** five run-on trips were "typed on no line" because the trip after them is a slot of a periodic
  line (Brno-venkov 406 12:19, 153 Tišnov 12:46 / 13:46, 512 15:45, 505 19:14; Břeclavsko 174 19:45). Each is now a short line of its own
  with a made-up extra bus (the operators have no free bus left), and Blanensko's third 152 bus also runs 233's 15:11 Němčice round
  (152 + 233, no bus more). Rerunning `kraj/roster.py` for one sheet reshuffles buses on lines that did not change (17 on Brno-venkov),
  and these sheets are not recorded, so every line counts as built: keep the published roster.json and add only the new lines' buses,
  taken from a run with every other bus of the kraj passed as `--after`.

## 19 Dec — the 01:00 count never reached the trams in the game
- **19 Dec:** on the Praha tram card of 7 the owner asked why "real" was so far from Offset (every 8: Offset 3, real 0), then: "that is
  not how most trams/buses are set in the game ... Previously only real-1 rule was used". A live snapshot of the running game
  (`http://localhost:13390/api/snapshot/start`, then `/api/snapshot.json`; read-only, about 25 s of work, taken while the game was paused)
  showed that the 25 Oct fix (every city pipeline to `(real − 60 − 1) mod interval`) had changed the typed values on the Praha and Brno
  tram cards without a change list. The game kept the old values, counted from midnight: 20 Praha tram lines (every 8) and Brno 12
  (every 14). Only 7 (just retyped from a change list) and 52 (new) had the 01:00 values. Praha buses (116, 187, 218) and Ostrava buses
  (40 / 80 / 120 / 160) were already at 01:00 in the game. The owner chose to keep 01:00 everywhere and retype the trams (7 was already done).
  `kraj/tram_count.py` puts one item per line on In the game: each timed entry, old → (old − 60) mod interval. That keeps the owner's
  own layout: many loops have an All off entry at real − 1 and the departure entry after it at the real minute. Lessons: a rule fix
  that changes typed values on built lines is an in-game change, so it needs a change list. Check a rule against the game itself (live
  snapshot or save export), not against the cards. "Built" marks taken from cards say nothing about values typed before the cards
  changed. Found on the way: the game's 23 runs every 32 at Královka, the card every 30 (another design, left to the owner).
- **19 Dec (later):** "lehovec and namesti bratri synku don't have loops in my game, so they should depart on real minute", then
  "same with cechovo namesti". These three are `other` in `praha/assets/termini.json`. The 22 Dec state copies unchanged lines word
  for word from 2026-10-12 (`keep_lines`), so the 12 Oct state is rerun first (`run.py --state 2026-10-12`, which uses
  `04b_rebase`, never `04_courses`), then 22 Dec. Cards 2, 4, 7 and 12 move by one minute at those termini. `tram_count.py` now
  reads the card's real minutes: a game entry at real or real − 1 means the line is still counted from midnight (shift every entry),
  otherwise it lists each entry that differs from the card (7: Lehovec 3 → 4). 16, "build again" on the list, is still in the game
  as 100016, counted from midnight: its entry says how to retype it. 4 has no timed entry at Čechovo náměstí in the game.
- **19 Dec (JMK trains):** the first JMK train cards bent the real pattern to the save (S2 Holubice ran empty Skalice – Letovice
  because the save did). Redesigned from vagonweb's 2027 unit rounds at the owner's request: S2 one hourly circuit through Brno,
  S3 a Tišnov circuit (no fifth track at Tišnov after all), S4 the real pairing. The review then found the new long stands sitting on
  tracks built lines use (R19 at Letovice and Skalice): check every station's occupancy against all save lines before publishing.
- **19 Dec:** "is the 335 correct?" → no: 7bd23f9 had also cut 335's 444 Těptín tail (Kamenice :59 → Těptín), and my slot check missed
  it. A through leg is drawn inside the row before it ("Budějovická → Kamenice, Těptín"), so cutting it only shortens that row's
  destination while its departures stay. Key the before/after check on stop, minute *and* destination. Restored (335 needs 4 buses
  either way; apart with the Těptín trips typed would need 5). The same check also shows 349's :55 trips ending at Mělník, Podolí
  instead of Mlazice since 18 Dec (349 every 15): named to the owner, not changed.
- **19 Dec:** "Those decisions are uncomprehesible. Fix both so lines run on real frequency" → asking whether to type 335's second route
  and 349's :55 trips to Mlazice was wrong: real frequency and real ends are the rule, not a choice. 335 Radějovice (2 buses) and 349 as
  two lines, 349 + 349 Mlazice (8 buses, 7 before); the faithful 349 + 369 circuit needed 11, as many as apart, so it stays apart.
  `pin_north_split` is all-or-nothing: a line whose bus count changes needs its target rewritten in the same step, and a pin that moves a
  bus must refresh the other lines' "not needed here" notes (`pin_19dec`). Also: reverting one line of a hunk that spans two source lines
  left half a sentence on the Praha-západ page (fixed); revert whole sentences, then read the result.
- **19 Dec:** "can we (one time exception) make 462 simpler?" → 462 (Praha-východ) is an hourly shuttle, Strančice :14 → Pardálov → SŠŘ →
  Všešímy, back :31, 1 bus, instead of the real four irregular rounds joined with 461 (10 rows). An owner's exception, named on the card;
  the real-frequency rule stands for every other line. The Kolínsko-style pages (Kolínsko, Kutnohorsko, Praha-východ) had no bus change
  list at all: `kolinsko_spec.py` now carries the source sheet's entries for built bus cards that changed (461, nothing to type).
- **20 Dec:** "The 664 line is just not happening" (Praha-západ, not built) → its card was one bus, 20 timed entries every 480 (the real
  afternoon minute by minute). Owner chose the hourly design: every 60, 1 bus, Černošice :18 → Vonoklasy, back :39, school round :51 →
  škola, back :09 (the real 12:18–14:18 hour; later returns leave Vonoklasy later, the school round runs hourly, not twice). A second
  owner's exception, named on the card; the real-frequency rule stands. A one-line change: rerun `run_oblast --final`, 05b, 06 for the
  oblast, then the kraj spec, build, check (04 / 04c not rerun: same line name, same one bus). `benesovsko_check` flags change-list
  entries of lines ticked on the kraj page (it looks only at the source sheet's marks): 309, 326, 327, 331, 336, 340, 347, 355, all built.
  Same evening: "is there no back service via Sulice?" on 335 was the game, not the card: a live snapshot showed 100335's return
  without the Sulice – Nechánice loop and Kamenice without Offset 116; the owner fixed both. Read the game (`localhost:13390`) when
  the owner says a built line looks wrong.
- **21 Dec:** "Are you sure C is ending at Konečného - is it not a loop?" (Mladá Boleslav C, meaning Komenského náměstí), then "why it runs
  empty? Can't it just go in real loop, without any all off?" → C was typed by the 11 Dec rule (two halves need not join up): All off at
  9. května u parkoviště, 2 min empty to Komenského náměstí, because every real trip ends there. A loop line in the owner's eyes is one
  loop: the return leg now carries passengers (set_lines.py: an untimed leg whose note does not start with "empty", so the adapter
  marks no All off). C not built, so no change list. Published alone with `pnpm sync -- --only "Mladá Boleslav.html"` (the working
  folder holds unpublished MSK sheets). Rule in fork-schedule.md.
- **21 Dec (later):** "How it works in real life?" → C went back to All off + empty run (owner: "if it is real, go to C"). The plain
  loop above rested on the line's name; DPMB's timetable PDFs and line map show both B and C end one stop short of where they
  start (C: 9. května u parkoviště, the opposite stop of náměstí Míru, next to Komenského náměstí; B: the bus-station spur off
  Václava Klementa) and the bus waits at the start stand. Look at the operator's map before answering "is it a loop?".
- **21 Dec:** "then 20+70+72 I'm not doing that, simplify that" (Mladá Boleslav, not built) → the card ran three buses on 480 circuits
  that changed number at Hrdlořezy and Josefův Důl (146 stop entries). Now three plain cards: 70 every 60 (Komenského náměstí :05 →
  Hrdlořezy, back :42, the real 17:05 / 17:42 turn), 2 buses; 20 every 120 (Městský stadion :18, Josefův Důl :36, lay 0 as the real
  15:36 turn, else it needs 2 buses), 1 bus; 20 Škoda and 72 every 480 at the shift changes, exact, 1 bus each: 5 buses against 3.
  The third owner's exception after 462 and 664, worded the same on the card ("simplified on the owner's word: …"); the real-frequency
  rule stands. 70 fails Step 4 (EMPTY at 16:05, 15:42, 16:42), listed under To check, no hand window. The shift trips stay: Škoda Hala
  M5 / V17 / M16 are only on 20, SAS and Plazy only on 72 (31 is left out because of them). Splitting a joint card: drop it from
  `JOINT` in `kraj/mlada-boleslav_spec.py`. 70's return copies the 8:42 / 16:22 road by Josefův Důl: the 17:42 road skips it, and the coverage
  line counts stops, not directions. With the pins below, only unbuilt 42 and 71 got other recorded buses.
  While this was being done the owner marked B, C, RA and RB built (d57c526); the rerun roster had swapped the recorded buses of RA
  and RA Albert Radouč (one licence: its longest buses go to the busiest Simutrans line), so `built --changed` showed RA. `kraj/roster.py`
  now reads `roster_pin` {Simutrans line: [plates]} from the sheet's config.json (written by `authoring/set_lines.py`) and keeps those buses out of the matching and the
  same-licence reshuffle; Mladá Boleslav pins A, B, C, RA, RA Albert Radouč and RB as published when built. Before publishing a
  redesign, `git fetch` and rerun `pnpm built <sheet> --changed`: the marks can arrive while you work.
- **21 Dec:** "yes" to simplifying Mladá Boleslav 40 + 41 the same way (not built) → 40 on its own card every 60 at :32 from Václava
  Klementa, All off at autobusové stanoviště and 2 min empty back as B, 1 bus (8 of 10 real departures exact; 16:32 has no real bus);
  41 Škoda every 480 (12:20 out, 14:10 back at Škoda Hala M8), 1 bus; the school-day 41 unchanged. 3 buses against 2. No line on the
  sheet changes number now (`JOINT` empty); the pins kept A, B, C, RA, RB on their buses, only unbuilt cards got other recorded buses.

## 22 Dec — Jihomoravský review: simplification as a rule
- **22 Dec:** "for all of them first verify the latest rule on "simplification", then go through assets" → there was no such rule in the KB: 462, 664, 20 + 70 + 72
  and 40 + 41 were filed as four exceptions. A thing the owner asks for four times in three days is a rule. Measured on the cards themselves (rows per
  Simutrans line, git history against `data/built.json`): refused 7 to 20 rows every 480, built 6 or fewer in 56 of 58. Rule in `kb/rules/bus-sheets.md`,
  "Simplified cards". By that measure about 63 of the 423 Jihomoravský bus lines were too complicated, most of them on Brno-venkov, Vyškovsko, Blanensko and Znojemsko.
- **22 Dec (passed on by the Moravskoslezský session):** "one last note, then I am off - during the Maldá Boleslav and PID, we found some new mistakes with many rowed 480
  services, make sure you and jihomoravský know about this one" → one limit for every kraj: two rows for an every-480 line, four at most, six for a through join.
- **22 Dec, first sheet done wrong:** my brief put exact minutes (every 480, real departures) ahead of a plain interval, and Vyškovsko went from 82 to 114 buses. The owner's own four cards had
  all become an hourly or two-hourly line with bent minutes and one or two buses. Read what was *accepted*, not only what was refused. With the interval first: 86 buses.
- **22 Dec:** the same check found about 60 Jihomoravský lines thinner than the timetable, published on 19 Dec: 663 with 26 real trips each way typed 16 times, MHD Znojmo 803 with 21 typed 8 times.
  An every-480 row holds at most 8 departures, so a busy line typed that way can never be right. Now on plain intervals (`thin_both.py`), with fewer buses.
- **22 Dec, result:** 423 → 416 Simutrans lines, 1,529 → 996 rows, 2,144 → 1,194 typed values, 669 → 662 buses, of them recorded on their own line 569 → 619, made up 65 → 9.
  Five designers, five independent reviewers, each sheet confirmed after its fixes; every review found something the scripts and the designer had not.
- **22 Dec:** "Coaches: to come, no coach of these lines is in the records" was wrong: only the IDS JMK page had been read. The ČR page has up to 300 rows a line.
- **22 Dec, last reading of the whole kraj:** the designer, the reviewer and three scripts had all accepted a "reason" why Znojemsko 810 was thin; a reader who counted buses per *village* saw that
  Bantice kept 5 of 11. Count from the passenger's side too (`village_check.py`). The fix for it then typed 825 twice at 13:21 and left the real 16:21 out,
  which no trip count can see (`double_check.py`): after the last fix, one more independent reading, not only the scripts. The same reader found sentences about other pages that had stopped being true: after a redesign, reread every "on sheet X".
- **22 Dec:** S8, S52 and S91 said "type not known yet": they are ARRIVA vlaky trains, on vagonweb under another carrier.
- **22 Dec:** with the owner away 1Password locks, and with it signed commits and pushes. Don't switch signing off: finish the work in the working folder, notify once, publish when it answers.

## 22 Dec — Moravskoslezský onto per-kraj pages
- **Fewer rows, fewer buses, same service.** The first designs of the regional pages had 20–30 % more buses than needed, most from one-bus lines for a single trip or a single run-on. Three rules settled
  it: run-ons once a day are named, the nearest interval that isn't thinner, side lines only for a stop or an end of their own.
- **The reviewer inherits the designer's blind spot when he uses the designer's list.** Nine licences were missed by both; the confirm round found them by reading the plan instead. Give reviewers the source, not the
  design's own files.
- **vagonweb works:** its check clears by itself after a few seconds. Wait, read slowly, never go around it, and never leave a source out because it was slow once.
- **Unit records beat a guess about pairing:** I had split the S6 branches into two lines; the records of the same set on both branches on one day proved one line.
- **Same minute, wrong order:** stops of a CIS JŘ trip with equal times came out in file order. Sort by tariff number in the direction of the trip (`ostrava/scripts/lib.py` `jdf_trips`).
- **Counts can be right and the timetable still poor.** On about ten roads two hourly lines left together all afternoon (614 + 691 Fulnek – Odry), found after publishing with `double_check.py`. Now a rule
  (`rules/bus-sheets.md`, "Spacing on a shared road") for every kraj.
- **`live.py` with a path instead of a date** wrote the evening's poll into a stray folder and nothing complained; it now refuses. A handout also reshuffled 130 lines for 20 more minutes of polling:
  `published.json` makes a published bus stay on its line.
- **One fresh reader over all pages of the kraj, at the end.** After design, review and confirmation the typing was clean (1,462 offsets), but about a dozen sentences about other pages were false, second
  operators of a number were named nowhere, and old cards still carried working notes. Do it before publishing. A list like "stops with no bus" must be read against every licence: Bruntálsko's build now checks it.
- **The spacing tool leaves out circles:** its fit skips trips that end where they start, so its best shift for 721 (Český Těšín) was wrong. Measure a proposal by hand before taking it; three of eight were better solved another way.
- **"All its stops are on other lines" is not enough to drop a line:** 914 looked superfluous, but nine stops would have had fewer buses than in reality. Compare the counts.
- **Recheck what moves after the review.** Lines moved late, by their designer alone, had two turns of 0–1 minute and one line two departures short. Every late move goes past a second pair of eyes.
  The recheck of the next version found 732 + 783 riding with 784 every hour: `spacing_check.py` spreads the minutes of a joined line evenly, so joined lines are measured by hand. One of its four findings was
  itself wrong (240 + 233 goes by another road): a designer verifies a reviewer's finding before changing anything.
- **Type the change lists as written.** A reviewer typed all 30 train cards into a copy of the save, word for word: the first round found a list that gave a wrong line, the last none.
- **A session's ruling is not the owner's.** I had narrowed "keep all through services" to "name single ones" and passed it on to two other sessions as settled. Mark own rulings as own, and ask.
- **Look at the pages.** Agents checked numbers for hours; one minute in a browser found an S6 badge that pushed the count off a phone screen and 25 cards still telling what the old sheet had.

## 22 Dec — 447 + 449: a long round that stays
- **22 Dec:** "if it needs so many legs (I think it does) I don't like that it sits idle for 240 mins. Could we just double the frequency?" (Praha-západ, not built) → 447 + 449 keeps its 7 rows
  and runs every 240 instead of 480, still 1 bus: the round takes about 160 min, so the wait at Mníšek pod Brdy, náměstí falls from 321 to 81 min. The extra round (17:16) has no real bus; the card says so.
  When a long one-bus round has to stay, look for a shorter interval it still fits in before leaving the bus standing, and check the added trips against the other lines on the road.
  Then the two sister lines on card 449 (449 + 447, 447 + 449 16:46) too, on the owner's yes: every 240, 1 bus each, waits 342 → 102 and 323 → 83 min, although 449 + 447 now leaves for Řitka 4 min
  after 449's 16:38 and 447 + 449 16:46 10 min after its 14:35. Offered a simpler set with fewer legs, the owner said "no need": the legs stay.

## 22 Dec — Zlínský kraj: which run-ons are typed
- **22 Dec (evening):** asked whether a bus that runs on as another line with passengers aboard is typed every time or only where it is regular → "I like these - they are fun to see in game, fun to balance. But yes, the mess of
  480 lines it produces and the typing lessens the fan. So in general keep those that make sense, there's more evidence for it but if it is one off with nasty sideeffects, drop it." Rule in `rules/bus-sheets.md`,
  "Which run-ons are typed". The narrower rule had been published as if it were the owner's; the session that made it caught it. Mark a session's own ruling as such, and ask with the count of cases.
- **22 Dec:** the export had named the run-ons all along (`Caskody.txt` type `p`), and every shared reader skipped them. Look through all files of a JDF version for a kind of note before saying the timetable has none.

## 22 Dec — Královéhradecký kraj, start
- **The third mark.** Two kraje had learned to read "bez přestupu" and "pokračuje na lince"; I looked for those two, found none and told five designers that this kraj names no run-ons. A designer reading one line's file found "(přímý vůz)": 261 rows here, 69 in Pardubický, where the same mistake had been made. Before saying
  that a source holds nothing of a kind, print every different wording it uses.
- **Look at the versions, not at the newest one.** On one day 45 of 280 licences had two valid timetables, a regular one and a diversion; Hradec town line 16's newest file was a closure that had already ended, with no diversion mark. The operator's own page of changes settles it.
- **vagonweb's pages for 2027 name each unit's previous and next train** (seen 22 Dec 2026 for ČD's local trains): that decides splits, joins and one unit on two lines without guessing from turn times.
- **An honest client name.** A brief of mine told three agents to call themselves a browser; Wikimedia forbids that and blocked them. The agent that read the policy instead of trying again was right.

## 22 Dec — Zlínský kraj, whole kraj in one evening
- **Change lists are tried on a copy of the save, step by step.** 17 lists gave their cards, yet one could not be done: it deleted a line that still had a train, and the game deletes a line only when it has none. The same step stood on a published page (R56). Read each "delete" against the train count at that step.
- **A stand-in bus is a choice, so read the list of them.** The first handout put the football club's team coach on a village line, a Znojmo bus in Uherské Hradiště and low-entry buses on coach lines, all correct by its rules. Now: touring coaches only on coach lines, garages of the kraj only, own operator first, oldest types last.
- **A licence shared by two kraje needs one count over both pages.** 940 Přerov – Chropyně was typed for four of six buses: each page pointed to the other. The neighbour's designer found it. Run `village_check.py` with the neighbour's sheets too.
- **Close is as bad as together.** `spacing_check.py` lists lines that leave within 2 minutes of each other; 946 followed the neighbour's 943 by 3 – 5 minutes all afternoon and passed (wait 52 minutes, really 35). Moving it by 40 minutes made it 30. For lines every
  60 or more on one road compare the real passing minutes by hand, over the border too.
- **One closure, one treatment (owner, 22 Dec: "follow the closure").** Vsetín – Horní Lideč is closed for more than a year. Ex2 and the buses 100, 101, 502 stood on the works timetable, S2 on the regular one, because its line is built: the game would have had the trains and the buses that replace them side by side.
  That was a session's own ruling, against rail-sheets.md "Engineering works", and the owner found it by asking. List every line a closure touches (trains, coaches, replacement buses, fast buses), treat them alike, and where a built line changes, ask first. With the closure followed, 592 came in and 101 rychlík too.
- **Platforms by the learned times, not only by the card.** The Ex2 list was tried on a copy of the save and fitted by the timetable (in at Olomouc L:42). By the game's learned running times it comes in at L:24 and would stand on the track of M1 and M7 for
  20 minutes. A train is early wherever the game is quicker than reality and the next time holds it there: lay out the tracks of a big station with the learned arrivals too. Found by the neighbour kraj's reviewer.
- **A list that is designed must also be drawn.** The Ex2 change lists were reviewed and confirmed, but the page never showed them, because those cards come from another sheet. `registers/ZLK/pages.py` now stops when a train's list is not on its page.
- **The plan does not know lines that don't run on its Tuesday.** A copy of `registers/HKK/coach_days.py` with this kraj's towns found 21: weekend coaches, and 762 Rožnov – Pustevny, a line for the season on top of 662. Run it for every kraj and name what is left out.
- **A run of 390 register pages at one every 4 seconds was too fast** (429 and a browser check). After a 21-minute break one page every 8.5 – 9 seconds went through. Sessions share the site: one reads at a time, and says "go" to the next.
- **Town lines carry the town in their name** ("MHD Uherské Hradiště 1"): two towns of one kraj both had an "MHD 1".

## 22 Dec — Pardubický kraj redone, and 38 thin places in Jihomoravský
- **"No village is thin" was wrong.** `village_check.py` adds both directions and all parts of a village together. Counted per direction, per part and per town the buses go to, five published Jihomoravský pages had 38 real gaps (a village with a bus out and none back; a part of a village on no line). A sum hides a one-way gap:
  count the way a passenger stands at the stop. The owner had been told "0 thin"; the correction went out the same evening, with a table of the existing lines that changed.
- **Two valid versions of one licence.** An export can hold a regular and a diversion timetable for the same day, and a comparison that accepts any of them calls everything identical. Compare version by version (`registers/PAK/jdfdiff_strict.py`), then decide per line which one is typed and say so on the card.
- **"Continues as line…" has local wording.** MHD Chrudim writes "pokračuje ze zastávky … jako linka č. …", the fourth form after "(přímý vůz)", "(bez přestupu)" and "pokračuje na lince číslo". Print the distinct notes of a kraj once and read them all.
- **Intervals of 45, 80 and 90 minutes are fine** where they fit the real buses and save a bus; the interval must divide 1440.
- **A town line's regional bus keeps its regional object.** The page asked for "VZ-MHDLitomysl-…" while the same bus existed as "VZ-IREDO-…". Before a vehicle goes on the art list, look for it under every system name.
- **What the pakset leaves out on purpose is not "to draw".** Its TODO.md has the list (stand-in buses in another operator's paint): name the nearest object and say that this paint has none.
- **A check known to be blind must not be the last gate.** After closing the 38 gaps the kraj was passed again with `village_check.py`, the check that had missed them. The last count is `settle_check.py --min 2` over the whole kraj, every row matched to a sentence on its page. What is left there: buses that run
  out at the peak and do not come back in the afternoon (105, 106, 107, 109, 301, 573), lost direct rides, and single buses at the edge of the window. Say "gaps closed, these remain", never "nothing is thinner".
- **A running time belongs to one trip.** 602 Rousínov had the road of a 35-minute trip with the 28 minutes of another; 604 and 758 took an evening trip's time for the afternoon, and the bus came after its next slot. Take road and minutes from the same trip, and close the round with the slowest trip of 12:00–18:00.
- **"No free bus left" has to be looked up, not concluded.** The script that gave buses to the new lines skipped every bus with a record on some other line and then wrote that the operator had none left: untrue on 13 of 21 cards. A free bus is one that no page uses; rosters are part of every review.
- **Notes that no page prints are lost.** `network_state` "in" entries (detours, the two stops at Polička) were written by the designers and shown nowhere. A page-only sentence goes into `extra.json` "how" or on the card.

## 22 Dec — Olomoucký kraj, whole kraj in one evening
- **Count per part of a village and per direction.** `village_check.py` adds both ways and the whole village, so it called pages clean on which one side of a village had half its buses. `registers/PAK/settle_check.py` counts each part and each way: 37 gaps on five drafts here, 38 more on the published
  Jihomoravský pages. It still counts empty runs as service, looks only towards places with 30 or more trips, and takes an outlying stop for the town: look at those by hand.
- **"The neighbours carry the rest" must be counted, not said.** Lines that were one bus short on purpose pointed at another line on the road; in several places that line pointed back. Name the other line and its real and typed number.
- **One bus, one line holds for the whole republic.** The handout knew its own kraj only and took five buses that stand on the Brno coach and Třinec pages. `registers/OLK/roster.py` now drops every plate printed on another kraj's page.
- **Read the chosen buses as a list, line by line.** A 15-metre bus on a town line and motorway coaches on village lines followed the rule "longest on the busiest". `choice.json` holds the ones picked by hand.
- **Odd and even weeks.** The shared reader `odis-regional-hko/scripts/02_timetable.py` skips the week marks (`Caskody.txt` types 5 and 6), so trips of the other week count as running: 15 Dec 2026 is in an odd week, and seven cards say one or two trips too many. `prerovsko/scripts/02_timetable.py` reads them.
  The shared one is to be fixed for all sheets at once.
- **The seconds in the train data decide.** M2 at Přerov looked like one train running through; the raw half minutes showed two trains, one coming in after the other had left.
- **Write change lists from the last entry to the first.** Every insert or removal moves the numbers behind it; from the end the numbers of the save stay right to the last step.
- **Two last readers, not one:** one reads only sentences against the timetable and the other pages, one recomputes values, buses and waits on the finished pages. Three findings were shared (the list of old lines, a coach sent to the wrong page, a train without its change list); all others came from one of them only.
- **The register's operator lists give type, garage and paint of a whole fleet on a few pages.** 170 single car pages in a row brought up its browser check; the lists would have been enough for most.
- **A long circuit needs a first start on its card.** M5 has 72 entries and four rounds in 12 hours: three trains put on the line at once fall in step only after up to 12 hours, one of them may stand for hours. The card names the entry each train starts on and the hour between them. Play the start through, not only the running circuit.
- **A queue at a tram terminus comes from the running times, not from the line plan.** Olomouc, Fibichova: the game's trams need 14 – 18 minutes for 15 – 25 real ones and stand 8 – 11 minutes at three stands; joining 3 and 5 changes nothing there, a fourth stand clears it (worked out from the save's learned times).

## 22 Dec — line numbers on the train cards
- **"It says million of text but not this."** 62 of 285 train cards change their line number on the way and none said so, not even S54, which is S65 as far as Hostivice. What the owner types into a field of the game belongs on the card as a value, not in a sentence.
- **Look in the save for how the owner uses a field before inventing a form for it.** 30 rail lines had Board texts. The method was right when it gave the same texts for the lines typed by hand.
- **The owner's memory is a lead, not a source.** "S2 in Zlínský kraj" was the other train on the same track; the timetable, the printed table and IDZK's own map all said M7 to Vsetín. Say so plainly.
- **One place for all pages.** Four sessions were building pages; a module called by the shared builders reached every card without touching anybody's part files. They were told before it landed and again when it was ready.
- **A OneDrive write can time out and leave an empty file.** `Trains PID.html` was empty for a minute, and other pages are built from it. `build_trains.py` now tries again; check the size after writing a shared file.

## 22 Dec — rychlíky
- **22 Dec (night):** asked whether the eight non-stop 108 buses Brno – Znojmo should get a line (listed until then, "serve no stop of their own") → "yes, rychlíks are good to add! that is general rule", and a minute later "I don't like the 480 cards unless necessary. Keep rychlík, when they can be made part of the
  pattern (similar to through buses)". Rule in `rules/bus-sheets.md`. A line can be worth typing for its speed, not only for its stops; the stop-coverage checks never see that.
- **Don't hand the owner a question the timetable answers.** The save had S5 / S45 changing at Kladno, the real trains at Kladno-Ostrovec; asking which one they want was wrong. Follow the source and list what to type.

## 22 Dec — Královéhradecký kraj, whole kraj in one evening
- **Equal counts hide a moved bus.** Reviewers and three counting checks passed places whose only afternoon bus stood five hours away from the real one. The question is not "how many" but "can the passenger of this trip still go": `far_check.py`. The first reviewer had also passed a road that a fix had just broken, because it still
  counted buses to a nearer place. Count towards every end of the line.
- **A fix is a new design.** Of nine confirmed fixes on Rychnovsko one had broken a road, and the last round found a hamlet without a bus back. Every fix round got its own confirm round, and the last changes one more.
- **Two last readers paid off again, and neither found the other's points.** The one who read sentences found that R14, built and running, had no card on any page: the page generator reads one rail part per page, and the hand-written page before it had two. After replacing a hand-written page compare its cards with the new one's, by id.
- **A test build is a publication risk.** Drafts with placeholder buses stood in the working folder under the names of live pages; any session's `pnpm sync` would have published them. `registers/HKK/pages.py --draft` builds into a temporary folder and puts the live page back.
- **When a source closes, look for who has used it before.** The register closed behind a check for people. The pakset session had written the October counts per operator and type into its files for other reasons: enough for a right type on every line, and for the city every fleet number. The page says "any of 28", not a plate nobody saw.
- **Say what a chosen thing rests on.** "Chosen: Transdev Čechy has 32 of this type and paint" is checkable; "typical bus" is not.
- **Ordinary stations and stops need a sample, not favourites.** 200 stops and 197 stations looked at in the two IREDO kraje gave 12 and 15 kinds that cover nearly nine of ten; drawn once as switches (sign, shelter, ground), they serve every kraj.
- **Lists made from the national plan age.** "Also in the okres" named pages that hold none of the lines. The designers' own sentence with line numbers replaced it.
- **22 Dec (night): the check of seznam-autobusu.cz is waited out.** Two sessions had stopped for the evening and left the site to the owner; the owner says it goes away by itself in about 30 seconds and to go on. The rule is in the seznam-autobusu row of `sources.md`: owner's Chrome, wait without clicking, one session at a time, slowly; anything more than waiting is the owner's.

## 23 Dec — small places
- **A threshold of two buses hides the smallest villages.** `settle_check.py --min 2` and `oneway_check.py` never listed a hamlet that fell from two buses to one: Pulkov (814) and Chvalkovice na Hané (754) had lost half their buses, unnamed, on pages checked five times. `audit/share_check.py <all sheets of the kraj>` lists every place
  that loses a third or more of the buses one can get on or off, however few: about 100 rows for a big kraj, most of them named; read them all. Both gaps cost no bus.
- **"Bor,Damnov" is not Bor.** The readers dropped the empty middle column of a stop name, so a village part counted as its town (found by the Plzeňský session). `registers/PLK/parts.py` reads the timetable's own columns; `registers/PAK/settle_check.py` uses it now. IDS JMK writes ordinary stops into that column.
- **An empty run is not a bus** (Zlínský session, 23 Dec). The checks counted rows whose note begins with "empty" as service. `audit/share_check.py` skips them now; run again over six kraje it showed the same rows, so nothing had been hidden. In `registers/PLK/settle_check.py` a joined line (380 + 811)
  also counts in two pieces and shows gaps that are none: use `share_check.py` first.
- **Take a row's stop list from the usual trip.** Kněžpole lost line 185 because its row had the stops of the one trip that drives past the village where the other five stop.

## 23 Dec — bunching that is real stays, and a remark is not a rework
- **Plzeň trams 1 and 2 had been moved apart "to fix bunching" that the real timetable has.** The owner: "If in reality buses move one after another, your timetable should show it." Such a line goes back.
- **The coordinator then made a rule for every typed row out of it** (each on an exact real minute, one bus more if needed) and sent five sessions lists of about 1,100 rows. The owner stopped it: "you are making terrible choices. this was only when the full line was moved!! not to break exceptions … think
  about the intent, not the wording … don't break the carefully designed existing lines!!" Nothing of it was published. Before a correction becomes an order for all kraje, name the one case it is about, ask what it must not touch, and never let it reach designs that were reviewed or built.
- **A OneDrive write or a git stash can fail quietly.** `kb/rules/bus-sheets.md` was pushed with merge markers once: grep for `<<<<<<<` before a commit after a stash.

## 27 Dec — the recordings of 23 December go in
- **Eight recorders ran to their end on 23 Dec** (ODIS, Ostrava, Zlínský, Hradec Králové, IREDO, Ústecký, Vysočina, Plzeňský). One hole for all, 8:06 – 8:15: the Mac's battery ran empty although it was thought to be charging. It left 89 zero bytes in one Plzeňský file, and `registers/PLK/live.py` stopped on them: a reader of a recording skips
  zero bytes. Check the power supply when a recorder starts, not only that it runs.
- **Prove that only the buses change.** First rebuild the pages without the new recording: they must be the published pages byte for byte. Then build with it: no table and no stop list may differ. This found two things before publishing: the paused Line number blocks came along with every Moravskoslezský rebuild, and with them
  taken off again the train cards kept a hash of the longer text, which would have shown built trains as changed (`registers/MSK/strip_lineno.py`).
- **A new recording must not move a built line's buses.** `registers/MSK/pin.json` lacked the eight built cards (440, 441, 442, 531, 534, 535, 383, 387), and the roster took a bus off one of them. Chosen buses now also stay where they were published while they are free (`published_designed.json`).
- **The Ústecký dispatch map and PID number the same buses:** 425, 431, 432, 433, 436 there are 12425, 12431, 12432, 12433, 12436 on PID's map (line 415), and the dispatch map gives their plates.

## 27 Dec — built lines keep their buses, and recordings run as one job
- **A recording is no reason to change a built line's bus** (owner). Only two things are: the bus is needed on another line and can't be replaced, or the line runs another kind of bus (minibus, normal, articulated). The rule is in `rules/in-game.md`. The eight built Moravskoslezský cards were checked against it: the sizes fit, nothing to change.
- **"One full day" was not one.** The PID recording of 15 Dec has three holes of 27 to 48 minutes (lost network), found only when a script looked for them. Test a recording for holes before calling it complete: `recorders.py check <kind> <folder>`.
- **Test a scheduled job through the scheduler,** not from a shell: folder rights, the Python version and the output folder differ there. December's PID job wrote to a wrong folder and was never restarted after a lost connection.

## 28 Dec — pins are tested by running the roster, not by reading the list
- **A list of pins from memory was too short.** The handover named the hand-set buses of six lines. Running `04_vehicles.py` and `04c_pins.py` in a sandbox and comparing every bus with the published roster showed two more lines that would have changed
  because of them (347 + 358, built, and 417 + 628). Before a roster runs again: sandbox run, compare all sheets, zero differences.
- **A sandbox of the PID pipeline** needs real copies of `ostrava`, `ostrava-bus`, `ostrava-trolleybus` and `brno-trolleybus` too (the scheduler loads their libraries), next to `odis-regional-hko`, `audit`, `kraj`, `praha-bus`, `local-rail` and `cr-plan`.
  `cp -Rc` clones them at once and takes no space.
- **A type found later is no change for a built line** when the game has a bus of the same kind: 1469 on 340 is a Crossway LE CITY in the save and a Crossway LE LINE in reality. Look in the save export before writing a change-list entry.
- **seznam-autobusu.cz shows a browser check to our sessions**, and on 28 Dec three of them stopped there. Nothing waits for that site now: vehicles come from the live maps and the lists on disk, a bus without a plate is shown as chosen,
  and pages that would help are on one list for the owner, who may save them by hand (`registers/_coordinate/resume/REGISTER_PAGES.md` in the pipeline folder).
- **400 on Mělnicko: the plainest interval would have made buses run in pairs.** Praha – Nový Bor needed every 60 instead of every 120. Every 60 at both ends put 400 towards Praha 5 minutes behind the Varnsdorf bus of the same number, all day. Two minutes in one direction (:25 in even, :55 in odd hours, both real)
  cost one bus more and keep 400 and 400 Varnsdorf apart (once in 8 hours the Rumburk bus still joins one of them; the card says where). When a line gets denser, look at the other lines of the same number and road at every main stop, in both directions, before taking the plain interval.
- **A count of real against typed buses per stop must keep the directions apart.** The first count over Mělnicko named 23 lines as thin; of the ten read by hand, five were right as typed (351, 377, 473, 476, 857). Print the real and typed times side by side before calling a line thin.

## 28 Dec — Moravskoslezský version 5
- **A linked folder is no copy.** A working copy with links to the shared scripts wrote into the live pipeline: Python runs a script from its real path, and `05_schedule.py` finds its sheet from there. Ten files were changed and restored from the snapshot. Copy the folders whose scripts run (`cp -Rc`), and run them in a sandbox that may not write
  outside (`sandbox-exec` with `deny file-write*` on the OneDrive and repo folders). A snapshot comes before the first run, not before the first edit.
- **A diff that shows nothing after a change is a finding.** That is how the wrong folder came out.
- **An audit's values are proposals.** Its free slot for the fast 531 (:55) was the minute of the built 534, its "about half of the real buses" was 4 of 14, and its fourth row on 368 made a five-row card for a town that already had seven buses for five. Check each value against the other lines at the stop and each sentence against the trips.
- **A line sent through a village can catch up with the village's own line.** 787 by Milíř ran five minutes before 787 Košařiska. When a road gets a second line, look at both lines' minutes there, both ways.
- **A time worked back to the terminal is not a real departure.** Rows timed at a stop on the way now list the real minutes at that stop.
- **"Not read yet" held back what was known.** The coach cards waited five days for the types of a few coaches, while ten coaches that nobody has recorded for years stayed on the page. A missing detail is shown as missing (plate, "type not known", stand-in object); it does not stop the rest.
- **An object ordered under one name and shown under another stays "to draw" for ever.** Two Královéhradecký buses had an automatic name on the page. When the pakset says "installed", look at the page, not only at the list.

## 23 Dec — Plzeňský kraj
- **Two versions of one licence: the PDF of the integrated system decides.** The rule "newest file whose validity holds the day" read the wrong timetable for 430931, 440253, 460331 and 460365. IDPK publishes one PDF per line with its own date; compared with it, all 37 licences with two or more
  versions were settled (`registers/PLK/versions2.py`, choices in `registers/PLK/config.py` PREFER). A long closure is read as it runs, a short one as the regular timetable.
- **The export of 22 December misses changes of 4 January.** 11 licences changed after it was made; each page puts them in by hand (`<page>/scripts/02b_january.py`, list in `registers/PLK/2026-12-22/works_2027.md` part 1c). Drop the step when an export has them.
- **Trips on order and vans are marked in the timetable.** 29 trips run only when ordered by phone (`on_order.tsv`), 342, 351 and 352 are partly driven with a van for 8 people. They need no match, but a village that has nothing else keeps its line.
- **Joined lines are one ride, empty runs are none, in every counting check.** `registers/PLK/rides.py` does both (untimed rows, timing points, "empty" notes) for `settle_check`, `far_check` and `places_check`; whoever copies a check takes `rides.py` and `parts.py` along. An empty run had hidden that
  Starý Plzenec had 6 typed buses from Plzeň for 8 real ones. Real run-ons from `through-links.tsv` count as one ride too, else a typed join hides a gap.
- **Follow each bus round with the slowest trip of its hours, not with the usual one.** 722 Tachov – Plzeň takes 99 minutes, but 104 after school: every bus would have come in one minute after its departure. The other way round, 752 needed the short time of one trip to make its turn.
- **Before a line is moved because it bunches, count whether the real two bunch (owner).** Tram 2 had been spaced out from tram 1 although the real 2 follows 1 within a minute for an hour. That went back. The rule is about whole lines moved away from each other, nothing else: made into "every typed minute is a real one"
  it would have added over ten buses on one page and undone checked intervals. When a rule of the owner is passed on, ask what it was meant to stop, and try it on one line before six pages.
- **Hourly on the real minutes beats every 90 with fewer invented buses.** For 641, 832 and 863 every 90 matched the count but moved five of ten trips by 30 minutes, with the same one bus. The other way: a plain interval with two rows also replaces an exact every-480 line of three trips when no real
  trip is more than 10 minutes away and the buses are the same (853, 968, 976).

## 28 Dec — Plzeňský kraj goes live
- **Read the finished page back, value by value.** The page check looks at texts, links and vehicle counts; nobody compared the typed numbers in the HTML with the design. `registers/PLK/tools/html_check.py` does: interval, Offset, Also at, the clock time beside each value, the stop list and the buses of every Simutrans line.
- **A trip that passes a stop twice starts at the wrong call.** 364 back from Všeruby took 44 minutes instead of 28, because its real trip first makes a loop and calls at Všeruby twice. When a running time jumps after a change of road, look for the second call.
- **A live map without plates still makes a roster.** The map of the region gives each bus a number and a type. 278 of 366 places got a bus seen on the line; the rest comes from the published size of the fleet ("any of 92"), and only then from "extra" ones.
- **A name in brackets is a rename of data and design at once.** `Slatina (okres Plzeň-sever)` became `Slatina [PS]` through one list and one script that rebuilds the page and puts everything back unless only names differ. Search keys and the timetable's own names must be left out of the replacement: two of six pages stopped on that.
- **Build pages one after another when they read each other.** Four pages rebuilt side by side read a neighbour's half-written schedule; one stopped with a broken file.
- **Look into the save before you say "nothing to type".** Mělnicko 400 was not ticked, so I said nothing had to be retyped; the export of the same morning had 400 and 400 Varnsdorf as far as Česká Lípa, with their buses. The site's marks say what is finished, the newest save says what is begun. A changed card that the save has begun gets a change list too.
- **A change for all pages is built twice and compared** (old code, new code, all 59 pages, 11 seconds with six builds at a time): only then is "nothing else changed" true. It also showed four pages whose rebuild would have changed something else; those stay with their sessions.
- **seznam-autobusu.cz, later the same day:** the owner had the pages read all the same. In their Chrome a page opens by itself after a few seconds, nothing is clicked. One session (Coordinate) reads for all, 40 seconds a page and more; at 20 seconds, and later at 45, the site answered "429 Too Many Requests", so now 75 seconds and one page at a time. Results: `registers/_coordinate/register-pages/READ.md`.

## 28 Dec — Vysočina: vehicles from a live map of one school holiday
- **One bus can stand on a live map twice.** On the VDV map 76 ČSAD buses have two rows, one with the VDV number and one with the plate. A test by distance found one of them; matching by the trips they run (`registers/VYS/live_pairs.py`) found all 57 pairs known from November and 19 new ones, none wrong. Test such a match against known pairs before counting buses.
- **A bus known only by its type is still a recorded bus.** The map names most Vysočina buses by type alone. They are shown as seen on the line, under the map's own number ("map 173212"), and the page says what that is.
- **A stop that is in the save keeps its name there, also its code.** The list of double names looked for names that clash and missed seven stops the owner had already named with a code ("Jiřice [PE], Speřice"). `registers/VYS/double_names.py` has them now; compare with the save without the codes too.
- **Rename neighbours in the right order.** Jihlavsko counts stops served by Pelhřimovsko by name, so it failed while Pelhřimovsko still had the old names. After a rename over several pages run every page twice.
- **A guess must fit the fleet.** Buses without a type got the usual type of their line, which made nine Setra S 418 LE of an operator that has seven. The roster now counts each guess against the operator's fleet list.
- **A comparison proves nothing when the run before it did not happen.** A loop over the seven sheets failed on a too long command, the old files were compared with themselves and "nothing changed" came out. Print the exit code of every run, and look for the change you did expect.
- **Ties in a matching.** Two pairs of one trip hid each other in `live_pairs.py`, and one bus stood twice on line 310. A second look by a reader who did not write the tool found it.
- **Look at the names in the save with the timetable's abbreviations too:** "Přibyslav [HB], žel.st." is our "Přibyslav, železniční stanice".
- **Carrying built marks writes empty entries** for every page that ever took cards from an old sheet (`tools/carry-kraj-marks.mjs`). `registers/VYS/publish.py` keeps only the pages it publishes; a dry run in a second clone showed it.
- **A changed sentence is not a reason to run the whole chain.** For Berounsko · Rakovnicko the full rebuild also changed 711's comparison with the save and the passing times of 415 and 711, because `oblasti/rakovnicko/hand_415_711.py` has to run after it (it is in the README, unread). Tried in a copy first, then only the sentence was replaced (design, config and derived schedule) and the page rendered. Compare word by word with the live page before every publish.
- **"No page yet" goes out of date the day a kraj goes live.** After Plzeňský kraj and Vysočina ten sentences on six older pages were wrong. The session that publishes a kraj searches the other pages for its places and names, and sends the sentences to their owner.

## 28 Dec — Ústecký kraj, seven pages
- **A newer export can lie on disk before the pages are out.** Our designs used the export of 22 December; the one of 25 December had a new timetable for one of 289 lines (bus 23 of Litvínov, extended from 4 January), which we had estimated. Compare the trips of the design day between the exports before publishing (`registers/ULK/tools/cmp_exports.py`, two minutes). Read the validity as the last two dates of the row: some rows have a company number that looks like a date, and 58 lines were skipped that way at first.
- **An order can be too strict.** "Keep every minute" on a pair of joined lines gave turns of 0 minutes, which lose the slot in the game and with it the bus the join was to save. A join is only right with its turns: name them in the order (at least 2 minutes, or the real ones where recorded).
- **The type of a bus is public even when a register is closed.** The region publishes a list of all buses in its transport (number, plate, type); fleet lists by enthusiasts gave the towns. 282 of 289 recorded vehicles got a certain type without the register.
- **Test what an id could mean.** The boards of Ústí give "300610"; minus 300000 it is the fleet number, proved on 88 of 88. That turned 52 chosen vehicles into recorded ones.
- **Which trolleybus lines leave the wire is on OpenStreetMap.** Those lines get battery cars; the recorded day showed the same (`registers/ULK/tools/wire.py`).
- **Paint from photographs beats paint by analogy.** "Green like the region" was assumed for the town of Ústí; the photographs show white over red.
- **Three numbers of a line are not its licence.** The dispatch map's 560 is 522560, not the town line 557560 of Litoměřice: two town lines had got regional buses. Every record on a card is checked against the card's own line.
- **Names are settled last, in one place.** The save's names, one name on all pages and okres codes are put in while the page is built; the designs and their checks keep the timetable's names.
- **A change list goes out of date while the owner types.** On 28 Dec the train pages still compared with the save of 2 December: 45 cards were amber, and long lists named values typed weeks ago. Against the day's export 39 train cards matched completely. The list is made again whenever a new export is there, and a difference from the old sheet is never shown when the save has it already
  (`save_route` in `build_trains.py` reads the stops direction by direction from the save). A line the owner built again has a new number in the save: look it up, or the list says "set everything".
- **"Remove the timetable" is checked in the save before it goes on a page.** The new change lists of 28 Dec told the owner to remove twelve times of 010, a line that was typed completely: the card was compared with an old line without trains as well. Another session found it two hours later. Three entries the owner had made on purpose (depot tracks at Kolín, a turn at Mníšek pod Brdy) stood there too.
  Now: `build_trains.py` stops when a card names an empty line beside a real one; entries the owner made since the last export go under `save_keep` or `save_say` ("your entry stays"). After every new export list what the owner changed to something other than the card, and ask why before calling it a difference.
- **28 Dec: how to handle řazení.** Owner: "you only care if and only if the line has real vehicles by me … each train will have its number. That's the one you are looking the řazení for." Rule in `rules/rail-sheets.md`. I had asked whether every card should name one real train per vehicle: no, the save already does, and only those trains are compared.
- **A plan of closures has a draft and an approved print.** Our closure dates for 2027 came from the draft of October 2025. In the approved plan of July 2026 seven of them had moved or were gone, and two closures were new; the session of the Liberecký kraj noticed it. Look at the date of the document, not only at its title.
- **Lessons of the Liberecký kraj (28 Dec 2026):**
  - *A stop name that differs only by one letter can be another place.* "Praha, Černý Most" was matched to the save's "Praha, Černý most", a town bus stop six tiles from the coach station. Match a name to the save only when the place and the lines that call there fit too.
  - *Run-ons are written in many ways.* "přímý vůz", "přímý spoj", "pokračuje na lince … spojem …" and, on town lines, "pokračuje jako linka 107" without the trip: `registers/LBK/through.py` reads them all; the last form alone was 78 of 150 links.
  - *A distance at the end of a stop name belongs to the name* ("Luka, odbočka 1.0"): the save has it, and a page without it makes the owner build the stop twice (`kraj/regional.py`, on for LBK).
  - *Which bus suits a line depends on the length of the run, not only on departures an hour:* the hand-out had put a minibus on Liberec – Špindlerův Mlýn. `registers/LBK/tools/vehicle_check.py` reads every vehicle on the finished pages against run, floor and type.
  - *Take a fact from the whole number.* A record under "446" belonged to a town line, not to the coach 000446.

## 28 Dec — Karlovarský kraj, from nothing to four pages in a day
- **"Valid from 1 January" is no new network.** Nearly every licence of the kraj starts on 1 January 2027, so the brief said the network was new and the operators had changed. The kraj simply issues its timetables for one year at a time; the operators changed in 2024. Compare two exports trip by trip before you write such a sentence.
- **A licence can be dead and still be valid.** 411600 (14 trips a day, valid to 2029) ended in June 2024; only the operator's page says so. A line that is on no list of the integrated system needs a second source.
- **Look into both export files.** The trolleybus lines of Mariánské Lázně stand only in `JDF_mestske.zip`. `licences.py` lists every licence with its file; do it before the scope is cut.
- **Make the line list from the export, not from the national plan** when the plan is older: 480221, 480222 and 425010 were missing there.
- **One window decides the road.** For city line 6 the busiest two hours pointed to one road, the whole afternoon to the other (24 of 28 buses). Count both windows before a road is changed, and at every stop that would lose its bus.
- **A coordinator's order can be wrong; the designer said so.** Two orders of the fix rounds had side effects (line 6, the minutes of 110), and both came back with the count. Ask for side effects in every fix order.
- **Two readers for a page of 35 lines.** The southern half, with few buses, had more lost trips than the busy north. Thin lines need the closer reading.
- **Stations and buses early pay off.** Station lists went to the pakset session while the designs were still made; signs, shelters, twelve bus paints and the big stations were installed before the last page was final.
- **"The city's usual bus" needs a number too.** The roster checked every type against the operator's fleet but the commonest one: 26 Urbanways were on the cards, the city has 16. Give every type a number, or say on the page that none is known.
- **Trolleybuses need their own group** (`trolley` in `pages.json`): right word, right colour, and one sentence about the wires. The reader found it, no check did.
- **An okres code on a stop breaks the search by name** in `set_lines.py`. Look for the bare name first (`bare()`), then the codes can come at the very end.
- **The address of a page is the name its built marks are kept under** (`register` in the spec, from the file name). A city page ends in `-city`.

## 28 Dec — a shorter name can join two stops
- The pages cut the distance off `rozcestí 0.5`, because the game does not need it. Four times in the Jihočeský kraj and on Domažlicko the distance was all that told two turn-offs of a village apart. After any rule that shortens names, count the names before and after: fewer names = two stops became one.
- **Read what a script prints as left out.** The reader of the Jihočeský run-on marks reported rows it could not match, and nobody looked: three kinds of marks were missing until two reviewers found them on the pages (28 Dec 2026, `registers/JHC/through.py`).
- **"No departure missed" is not "the round of the card".** Ex7 to České Budějovice passed every check and would have stood 2 h 41 min at Praha for good. A start test compares each stand with the card, not only the departures (`registers/JHC/try_changes.py --starts`, 28 Dec 2026).

## 28 Dec — formations: read what the source's signs mean before counting differences
- The first comparison of 423 trains gave 139 differences, 15 of them false: dotted cars on vagonweb are alternatives for one place, some cars run on single days, and a train can have one formation per section. Look at one page by eye for every sign the reader skips, then compare.
- Three "missing" trains were typing mistakes in the save (Os 2781 for 2871). Before a train is called gone, look for its stations and minute under another number.
- Two lists on one card can contradict each other: eleven trains around Ostrava were to get cars for a service their line no longer runs. Before a shared list goes out, read it next to the card's own change list.
- A block shared by all pages needs its own cache: a cache tested with "is it empty" broke when a second kind of data went in.
- **A test result does not lift a rule of the owner.** "Leave up to 25" settled R17 in every try, so it went on the card and into the rules, five lines below the owner's "no short Leave up to" (17 Dec). Coordinate saw it the same afternoon. Read the whole section before adding to it (28 Dec 2026).
- **A new object in the save is not yet the right one** (28 Dec 2026). The round of 22 Dec spread the platforms of small halts by chance (owner: variety between stations). The tile lists of Vysočina and the Jihočeský kraj then skipped every stop with a VZ- object, so halts seen on a photograph stayed wrong, and the pages named other platforms than the save has. After every round of Save compare each station on the page with the save: where a recent photograph shows another object, it goes on the next tile list; everywhere else the page follows the save (`registers/JHC/in_save.py`).
- **Count one card by hand before a counted number goes to the owner** (28 Dec 2026). A counter of trains per station lost "Also at" on every card that starts at a "hl. n." and said 210 had 16 trains against 25 real ones; it
  has 32. The owner was asked for an extra line that nobody needed.
- **Repeat an objection in its own words before designing around it** (29 Dec 2026, 210). The owner objected to long trains on both branches; I wrote down "no circuit over two branches", made it a rule and gave up real minutes for it. The unit
  plans read the same evening showed that the real units run exactly that circuit. Three pages and the rule went back the next morning. A design that moves away from reality needs the comparison with the real trains in the same message.

## 29 Dec — Jihočeský buses: whole fleets instead of made-up ones
- **An operator's whole list gives real buses for the empty places.** The live map of two days left 34 places with an "extra" bus. With every bus of the operator known, type, paint and garage, 33 of them got a real free bus of the same garage. Read the lists before inventing a bus.
- **The paint column is not always a paint.** Where nobody wrote one, the register shows the owner, the former owner or the former plate in the same place. "Paint not known" with the nearest object is right; a guess from the owner's name is not.
- **The map can name a bus by its old plate.** Three city buses and one regional bus had been given new plates; the list shows the former one, or the gap in the row of plates does.
- **A label tested by a folder name is always true.** `'register' in path` matched the folder `registers/`, so every type counted as read from the register. Test for the file's own name.
- **The commonest type of an operator can live in one garage.** The new VDV buses of Jihlava became the "usual bus" of České Budějovice as soon as the lists were in. Garages of another kraj lend no bus and count for nothing.
- **Search the save by parts of a stop's name, not by the page's name.** Nine of twelve stop names of the coaches were not in the save, so "nothing is built" proved nothing; a search for "Krumlov" and "Tábor" found two old empty lines at once.
- **A paint is proved by a picture, not by a list.** The list calls every bus "busem"; whether the lettering is small at the rear or big between the axles only photographs showed (`registers/JHC/2026-12-28/lettering.md`). The object drawn from memory was wrong.

## 31 Dec — Pardubice: branches as cards of their own
- **A page carried over from an old sheet keeps the old sheet's faults.** The Pardubice cards were made on 29 Sep, a month before the rule "say how many Simutrans lines a card is". The kraj page of December took them over one by one, so 14 branches
  stood there as lines of their own with invented numbers (1D, 2P, 30Oh), and all value checks passed. When an old sheet becomes a page, check its form against today's rules too, not only its values.
- **"Not recorded" is not "not built".** `pnpm built` said "Pardubice: not recorded, treat every line as built", and I told the owner that nothing there was built. Read the state word against the table in `rules/in-game.md` before saying it.
- **Search by what the card shows, not by one id pattern.** A scan for ids like `line-11L` missed "58N+78N" and the coaches 308 and 802. List the badge of every card on every page, then test each number against the timetable's own line names.

## 31 Dec — the timetables of January 2027
- **Write "old" from the newest save, not from the card.** The Prague list was compared with the save of 4 December. Against the export of 29 December four of its entries were wrong: 145 had its values already, 159 and AE already had the new interval and bus count, and X9 "delete
  100009" would have deleted tram 9, which has that number now. Name a game line for deletion only after looking it up in the newest export.
- **A changed licence is seldom a changed card.** 116 licences had a new version for January; testing the typed departures of the cards against the old and the new trips left about 25 lines with something to do. Test the cards first, then read the notices.
- **A timetable feed read on a holiday compares holidays.** The Brno feed of 23 December against 12 January showed 150 changed lines; the same feed's own 12 January showed two. Compare one ordinary Tuesday with another.
- **An exam week is no change.** Prague 143 and 53 are thinner only from 12 January; on 5 January they ran as typed.
- **A line missing in one export can come back.** Plzeň 43 was in no file of 22 December for January, so the page said it had ended; the export of 30 December and the operator's own feed have it until 2031. Look again before writing that a line has ended.

## 1 Jan 2027 — M2 at Věžky
- **A station closed to passengers for a year is no regular stop.** The works list said "No M2 stop at Věžky", but the card kept a regular stop because the trains cross there. Owner: "they cross there without any hold unless you need there to wait - so only in the back one it should say hold". Only the waiting train gets an entry (Hold); the other runs through.

## 1 Jan 2027 — Prague tram 35
- **"Runs on two days only" can be the edge of the export.** 35 was left out in December because the feed had it on Mon 21 and Tue 22 Dec only: the last two school days before the holidays. It is back from 4 January, and the January round of 31 Dec missed it, because that round tested the lines on the cards.
  Before a line is left out for its few days, read the operator's notice; after every new export compare the list of line numbers with the cards, "Left out" included.
- **Count trams with the timetable's own turns.** The default 3-min turn gave 7, a quick count 6; the records show 5 courses, and the timetable turns in 0 and 2 min.
- **Two lines in a loop with one track:** the tram that waits in front holds up the other line. Check each line's stand against the other's interval (every 30 against every 8 drifts through all phases), not only whether the trams fit. Owner: "can we safely use it with 23 and 35".
- **Read the finished card, also when every check is green.** A new label in an entry ("through stop · no time") was read as the name of a game line and cut the stop list of 23 in two; the checks compared the list with itself. The check now refuses such names.
- **A line that goes on round a block has no terminus there**: time it only where it can wait (23: Královka), never at a stop on the running track.

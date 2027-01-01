# Rail sheets

The approved method (owner, 3 Oct 2026: "lovingly gotten correct") is `mirror/pipeline/rail-design-rules.md` — read it in full
before any rail sheet. This page is the summary plus every later ruling. Long-distance details: `mirror/pipeline/md-cr/README.md`;
local lines: `mirror/pipeline/local-rail/README.md` (one section per sheet).

## Method in short
- **Real workday trains, Mon–Fri** of an ordinary week; a train counts only if it runs every modelled day. Holidays aren't workdays.
  Seasonal and Friday-only trains are listed, not modelled. A branch with **no workday service is not modelled** (Rožmitál, 13 Oct).
- **Find every train** (5 Oct, 13 Oct): search by every station of the line, group by stretch (peak short workings, town shuttles,
  through trains, one-stop-past runs). At every junction also list trains *on any day* touching one station of the sheet. Every
  stretch is modelled or listed under Not modelled **before** the design is shown. `inventory()` in
  `local-rail/build_012_014_235.py` enforces it.
- **Model the real structure:** one Simutrans line per real train pattern; join only where trains really run through; never extend
  past a real terminus (010 stays Kolín – Svitavy). Model the real peak structure as it is (owner, 2 Dec 2026: "I WANT REAL
  TRAINs"): through trains stay through (S54 Smíchov – Hostivice – Středokluky / Noutonice is one train, not split at
  Hostivice); separate trains stay separate (S6 Ostrava – Frýdlant plus separate Frýdlant – Frenštát / Valašské Meziříčí trains,
  even though a few evening trains run through); never invent a train that does not exist (no Vítkov – Budišov shuttle) and
  never extend a line past where its real trains end. "Fewest moves" never outranks the real structure:
  when the real trains change, model them and put the move on the change list. Partial through trains get their own line in alternate hours. Trains the owner
  cares about are modelled even if short-lived — ask before dropping.
- Lines on a shared section alternate hours; uneven combined headways are fine ("don't fix, I like it uneven").
- **Frequency** comes from the afternoon peak in the peak direction (R49 is hourly Praha–Benešov). Don't average the day.
  Short trains count: "all their stops are on the longer line" is no reason to leave them out (S6 Brno – Nemotice, an hourly train missing until 28 Dec 2026; the owner's rule of 19 Dec: real frequency, real ends). Check every page with `python3 -I registers/_coordinate/thin_trains.py <slugs>`
  (real departures per station 12:00–20:00 against all train cards; one train can have two numbers in a week, as Os 4151 / 4171).
  One headway per line judged from both ends together (Kysučan is 4-hourly).
- **Offsets odd hours first:** offset = (real − 60) mod interval. Leave up to 30.
- **Timed stops:** termini, every stay ≥ 5 min, every wait/crossing/overtake point, per direction; each timed departure after the
  arrival. The stop before Brno hl. n. gets a timed entry, but Brno's own stay is **never** moved onto it.
  Hostivice is timed both ways on every PID train through it, R24 included, for the transfers, however short the stay (owner, 11 Dec 2026).
- **Formations (řazení), owner 28 Dec 2026:** they matter "if and only if the line has real vehicles by me". Every train in the save is named after one real train ("Os 6412: …"); that number is looked up on vagonweb for the current timetable year.
  - Same as in the game: nothing. Different: ask Art for a missing object (draw it yourself only if Art isn't running) and publish it as a **řazení change** on the line's change list. No formation for that year: "no change can be published". The number is no longer in the timetable (look at all dates, not only workdays): publish the train as changed.
  - A line without trains in the save gets a type and nothing more. vagonweb stays in use for joins, splits, which unit goes on as what, and change detection.
  - One session does it for all built trains (Coordinate); the kraj sessions don't.
  - How: `pipeline/local-rail/razeni.py <day of the save>` compares the export with the plans read from vagonweb (`data/razeni/plans_2027.json`) and writes `data/razeni/changes.json`; `boards.py` puts the list on every train card, on the train pages and on the kraj pages (with their next build). Never type an entry by hand. New save: run it again, and what the owner has done disappears.
  - A train is the same when it fits any plan of the year: either direction, any of a car's possible types (dotted cars on vagonweb are alternatives for one place), with or without cars of single days, any section of the route. A plan that vagonweb calls temporary counts, and the card says so. Exception (owner, 28 Dec 2026): RJ 1001 to 1045 keep the cars they have in the game (`HOLD`).
  - A number that is gone: look for today's train at the same stations and minute and name it; a typing mistake in the save's number is said as such.
  - Where a change list gives the trains to another line, or deletes the line, the change list wins: put the trains on `HOLD` in `razeni.py` (R61 and S1/S9 around Ostrava, 28 Dec 2026).
  - A new řazení entry turns a green mark amber (`tools/carry-rail-save.mjs` never carries a mark over one).
- **Works of the year** stand in one list outside the cards (`local-rail/works_2027.py`, closures of two weeks or more from Správa železnic's yearly plan), so that no built mark changes. The train pages and the pages of Praha and Středočeský take it by themselves; other kraje keep their own works lists. The plan's text loses its table rows: a row can stand up to two lines away from its number, so read each entry in the text before it goes on a page.
- **Vehicles:** full clock round trip, rounded up to a multiple of the interval; vehicles = round trip ÷ interval.
- Whole minutes only.
- **Page:** plain, chat-like tables ("I don't love MD-CR - keep it simple as you did here in chat"). Don't restyle city sheets.

## Depots, stays, sharing
- Keep stays at big main-line stations short (Kolín, Pečky, Kutná Hora hl. n., Praha hl. n. — "not more than 10–20 minutes";
  Leo Express turns at Praha hl. n. in ≤ 20 min).
- Depot runs only with concrete evidence (CIS empty runs / raw locations), e.g. R26 Malešice, R23 stabled at Ústí západ, R20/Ex5/R15
  to Praha Jih (= Praha odstavné nádraží), R19 from odstavné nádraží 15 min beyond hl. n. (owner rule). No invented dwells.
- **Praha odstavné nádraží is ČD's** (owner, 10 Dec 2026): RegioJet trains, R9 included since 13 Dec 2026, wait at Praha-Malešice.
  R9 in Brno: odstavné nádraží for now, never Brno hl. n. Check the carrier when a line changes hands: its depot changes too.
- Share one Simutrans line between long and short runs **only if the same vehicles run both** — check vagonweb řazení
  (`local-rail/vagonweb.py`; needs `zeme=%C4%8CD`, a PHPSESSID cookie and a referer).
- Offer the realistic variant (sidings, empty runs) but expect the owner may prefer the simpler line once both are shown
  (210 at Praha hl. n.). Decide one-off workings yourself ("model what happens in reasonable matters").
- **A circuit over two branches is fine when the real units run it, but all its trains have one length** (owner, 28 and 29 Dec 2026, 210), because each train goes on every branch. The long train leaves the circuit; the branches and the real
  minutes stay. Read first which train each unit goes on as (vagonweb, "previous / next"): S8 in :04 goes on as S88 out :25, S88 in :34 as S8 out :55. No depot run and no 50-minute stand at Praha hl. n. either.
  **Never pay for vehicles with minutes:** three separate lines with shifted slots lived one night and were turned down (S8 back from Čerčany 20 min later, up to 25 min of waiting at other stations).
- **A second unit on one branch: first look for the circuit that always goes there** (owner, 29 Dec 2026, 210: long trains to Dobříš and on some Čerčany trains, never to Čisovice). The two trains of the Dobříš circuit have two 847s, those of the
  Čisovice circuit one: every Dobříš train and one Čerčany train in four are long, without coupling. Search the second units' own rounds before drawing a coupling: one unit covered Dobříš only, two gave the same trains as the circuit, a wait for
  the next train at Dobříš cost a unit and gave nothing. The owner then took every second Čerčany train long: two more units on a line of their own (`l210u`), coupled at Praha hl. n. with two trains of the Čisovice circuit (`l210e`); the two core lines keep all minutes. `HOLD` in `razeni.py` keeps the two long trains off the řazení lists.
- **A crossing where the trains take no passengers** (owner, 1 Jan 2027, M2 at Věžky): only the train that waits there gets an entry, stop type Hold, with its timetable. The train that does not wait has no entry and runs through.
- Hourly line on single track: trains = the sum of the sections between crossing stations, each rounded up to 60 min for out + back; more waiting at the end costs nothing, one section over 60 costs a train.
  Check with `check_track.py` (made-up trains need the new minutes in `raw` too) and look in the export whether the crossing station has a loop with signals both ways.
- **Trains with two units: follow each unit to its next train** (owner, 29 Dec 2026), and say on the card or under "Trains not modelled" where the second one parts and what it does next.
- A line that is split in the game gets hand-written steps (`save_steps` in `jr27_parts`): the compared list does not know directions and gave a time to the wrong one. A train that leaves a line gets its own words with `SAYS` in `razeni.py`.
- Use Also at (interval 240) for uneven hourly patterns before adding lines.
- Prefer one uniform pattern on real trains that cross at real crossing stations (S57/U12); check with `local-rail/check_meetings.py`.
- **No stays at a halt on the main line** (owner, 10 Dec 2026, Mosty u Jablunkova zastávka: "won't it block?"). Before a train
  turns or stands at a halt, list the trains that pass it in those minutes (the sheets' own long-distance cards included).
  If it would block, it drops everyone (all off), waits empty at the nearest station with a spare track and goes back to pick
  up. Check the save first: the owner may have built that already (Os320/2).
- **A stop the save serves never just disappears:** "stops in the save line that the card lacks" on a change list is a question to
  answer (another line serves it, or no real train stops there), not an instruction.
- **Every second train to a further terminus costs no vehicle** as one double-length line (both round trips, interval doubled);
  two separate lines can, because each round trip rounds up to the doubled interval.
- Station capacity limits from the owner: Praha-Bubny max 4 trains; Rokycany up to 3.
- **Praha-Bubny in the save** (engine session, 7 Dec 2026, export of autosave01 of 6 Dec, two 8-hour test runs on a copy):
  tracks 1 + 2 connect north only to Výstaviště / Dejvice, tracks 3 + 4 only to Podbaba; the south ladder reaches Masarykovo
  from all four. 2027 use: S4 Kralupy track 4, S4 Ústí pair track 3, S5 track 1, R45 / R24 passing on track 2 (schedule tile
  2510,2021). No track changes needed; at most 3 trains there at once. The choose signal at 2512,2032 (from Masarykovo) can
  offer tracks 3 / 4, which have no way west: if a through R ever lands there, make it a plain signal.

## Real unit rounds over the save (owner, 19 Dec 2026)
"I think you matched the trains to what is built - could you come up with better variant than I have? IDS JMK trains I am willing to
redo all of them if you can come up with more real or more stable or easier pattern." Where the owner says so, a built train line is
redesigned from the real unit rounds, in this order: real, stable, easy; the moves from the save are then a change list, not a limit.
Evidence: vagonweb.cz řazení 2027 gives each unit's previous and next train (read in the owner's Chrome, one page at a time: the
site blocks scripts); the IDS JMK GTFS `block_id` marks only through runs. A long stand or a new stand needs a free track: give the
track plan station by station (tracks to build first), and move only the redesigned lines, never built lines of other sheets.

## Through coaches, splitting and joining (owner, 11 Dec 2026)
"I am interested in přímé vozy across trains (splitting/uncoupling) and must be models." Every train that splits or joins on its way, or
hands coaches to another train, is modelled with the fork's coupling ([fork-schedule.md](fork-schedule.md) "Coupling"; worked designs:
R18 + R18 Luhačovice, S4 Ústí + 2nd unit), not as two trains that only meet. Ask it of every train line before designing: which
units or coaches go to another end than the rest? Where to look: the planned composition on vagonweb (read in the owner's Chrome), the
carrier's timetable notes, and trains in JR data that share a path and the same minutes and then part. JR data does not show coaches that stay
behind, nor the second train of a pair before it parts: R10 (four coaches Praha – Trutnov, the rest only to Hradec Králové) and Sp 032 (a Svoboda
and a Broumov unit to Starkoč) were both invisible there and plain on vagonweb. Coaches that stay behind get a line of their own with the engine of
their part, coupled with the through train (R10 Hradec coaches with R10 Trutnov). A card says which part couples,
where, how long it waits, and which unit goes where. The limit is fewer than 256 schedule entries per line.

## A station where the train reverses is timed
Where a train reverses on the way (úvrať), that station gets a timing point both ways at the real minute, also in a built part (238 at Pardubice-Rosice nad
Labem, 3 min; owner, 16 Dec 2026). To find them: a long stay at a station whose neighbours lie on the same side.

## No timetable before a depot run at Praha hl. n.
A train that arrives at Praha hl. n. and then runs empty to the depot (Praha odstavné nádraží / ONJ, Malešice) gets no timed entry there: a timed stand
blocks a platform, and Praha hl. n. has too few (owner, 17 Dec 2026). The depot entry stays timed. Shared builder: `UNTIMED_BEFORE_DEPOT`.

## Line number on every train card (owner, 22 Dec 2026)
"The trains do not clearly mark the line number used … M7 Přerov does not say where the M7 line marking should end." The owner types line numbers on the **Board tab** of the
schedule window: a number set at a stop is valid from that stop until the next stop that sets one. Model: Os121 [S65,S54] = S65 at Praha-Smíchov, S54 at Hostivice, S65 at
Hostivice on the way back. It is **not** the change point feature.
- Every train card starts with a **Line number** block: `Praha-Smíchov [S65] Hostivice [S54] Noutonice, and the same back`; one number the whole way; or none. What differs from
  the Board texts in the save stands under it, by stop and direction (never by entry number: the change lists move those).
- `pipeline/local-rail/boards.py` makes it for all pages, from the real trains the card lists; `kraj/build.py` and `build_trains.py` call it. No part or page writes numbers itself.
  `boards.py --audit` prints every card with its numbers and lists what does not agree. Look at the `??` lines after a change of trains.
- **Where a number starts and ends:** the line code JR2027 stores at every station. A kraj's number ends at its last station (M11 at Hoštejn, S20 at Světlá nad Sázavou); a national number goes on over the
  state border. Where no system numbers the train the block says none, as the owner types it (S10 beyond Přelouč, V6 south of Hradec Králové).
- **Code → number** is `LABEL` in boards.py, checked against the "Linka" row of all 233 printed line timetables: 3200 = P1Z, 3201 = P1J, 7112 = R12, 7210 = Sp1, 7250 = Sp5, 94 = R14, 8061 = R61, 8066 = R66.
- **Not in the data** (`OVERLAP`, `WHOLE`, `CARD`): two numbers at once, written Ex1/R62 (Ostrava-Svinov – Návsí) and S70/P2 (Hořovice – Kařez); R60 on RegioJet only towards Ostrava (Třinec centrum – Ostrava hl. n.), kept as the owner has it (ODIS names R60 in its tariff of June 2026; the one direction is known from 2018);
  LE on Leo Express; none on RegioJet and SC.
- **The timetable decides where a number changes, not the owner** ("why am I deciding where they should change numbers?", 22 Dec 2026). Where the save has another place, the card follows the real trains
  and says what to type: S5 / S45 at Kladno-Ostrovec, S31 / S36 at Mladá Boleslav město. Ask only about what no source answers.
- **A tariff border is not a number change.** M7 is M7 to Vsetín, though the printed table heads its columns "IDSOK … Hustopeče nad Bečvou, IDZK Lhotka nad Bečvou …". S2 is another train on the same track.
- **Numbers that ended:** R56 (now S6, and Sp5 from Kunovice), S96 (now S6), S3 Lhotka nad Bečvou – Vsetín (now M7). The save still has them.
- Built marks: a card that only gained the block stays green (`node tools/carry-lineno-marks.mjs` after `pnpm sync`); one with Board texts to type turns amber.
- New save: `boards.py --save <full export>`. New timetable year or a new parse: `boards.py --data`.

## Line numbers in the JR data
The line code (`svc`) is stored per station, so a train can have it on only a part of its run: 5206 = V6, 5204 = V4, 5210 = V10, 5241 = V41, 10 = R10. 031 Jaroměř is V6 only
Hradec Králové – Jaroměř and has no number Pardubice – Hradec Králové; the Os Pardubice – Hradec Králové have none. `record()` keeps only the first
stop's code: read `raw` to see a change (16 Dec 2026).

## Engineering works (14 Oct 2026)
CIS JŘ annual data has **no výluky**. Before presenting a rail sheet check `pid.cz/zmeny/?type=vlaky` and the carrier's notices;
ČD works PDFs: `https://www.cd.cz/jizdni-rad/tratove-jizdni-rady/files/cz-k<KJŘ>-2026vyluka<NN>.pdf` (read with pymupdf word
coordinates). Model works lasting many months (Masarykovo nádraží closed 1 Jun – 12 Dec 2026 → S5/R45/R24/S54 end at Praha-Bubny);
leave the regular timetable for works ending within weeks; list both kinds. When a line has a works state and a final state, show
both in full (S6 until 19 Oct).
The end date of a works notice is not the end of the works: before dropping long works at a timetable change, look for the
follow-on notice (PID 237441 picked up where 219822 ended: Masarykovo stays closed to S4 all day and to S5 / S54 7:00 – 18:00
from 13 Dec 2026 to 31 Aug 2027; R45 runs to Masarykovo again except a few peak extras; Arriva's R24 too, except R 1225). Check three places: `pid.cz/zmeny/?type=vlaky`,
ČD's notices `https://www.cd.cz/jizdni-rad/omezeni-provozu/vyluka/<id>` (filter by trať), and the works PDFs, now named
`cz-k<KJŘ>-2027vyluka<NN>.pdf`. Recheck them on the day before publishing a sheet for a new timetable year. For a carrier without a notice, search its
ticket shop for a day inside a known closure first (control: does it already show the cut?), then for the modelled day.
Arriva's `shop.arriva.cz` passed that test on 7 Dec 2026 (10 Dec: R24 only from Praha-Dejvice) and showed works for 2027:
R 1225 marked "přesun MHD", ČD's Sp 1572 missing from Masarykovo. The CIS monthly folders lag behind (no Masarykovo
variants on 7 Dec).

## Game facts (what is built in the owner's save)
- **Track ends:** Rokycany, Blatná, Čimelice (west), Veselí nad Lužnicí (Praha – Tábor line), Blatno u Jesenice, Most (U12),
  Ústí nad Labem on the S4 corridor. The save export of 2 Dec 2026 has stations but no track graph: the ODIS sheet and U1 cut at
  the last station the save has, and list the ends for the owner to confirm. Lovosice branches not built; Mšeno built but no workday trains. Treat these as hard ends.
- **"No train in the save goes there" is not a track end** for a line the owner is building: model it to its real terminus and say
  on the card what has to be built (R9 to Jihlava město, owner, 10 Dec 2026).
- **Havlíčkův Brod – Jihlava – Jihlava město is built** (owner, 11 Dec 2026): 225 Jihlava on Trains PID, R9 Jihlava on the long-distance sheet.
- **Hradec Králové – Jaroměř is built as a skeleton** (owner's request, 15 Dec 2026; save `Hradec-Jaromer`): single track with wires, 3 tracks at
  Předměřice nad Labem and Smiřice, 4 platform tracks at Jaroměř, where the track now ends. Built by script into a copy of the save:
  `simutrans-map/tools/hradec-jaromer/gen.py` (as `tools/r9-jihlava`): private engine clone with the harness patch, route and stations from the corridor
  anchors, a run of the whole timetable on the copy, then the result beside the owner's saves under a new name, never over one.
- **Pardubice centrum is built** (owner, 16 Dec 2026). Built parts that ended at Pardubice hl. n. because of it run to centrum now (238 done).
- **Pardubice centrum counts as built** (owner, 15 Dec 2026: "I'll build Pardubice centrum before using this sheet, count as existing"): no built part ends at
  Pardubice hl. n. for its sake any more. It has two tracks, as in reality; how the trains fit is in `mirror/pipeline/local-rail/jr27_notes/trutnovsko.md`.
- **Holding a train until the next station has a free track** (owner's question, 15 Dec 2026; tested, no code change): P at the platform it leaves, an LT at **both** ends of the track in
  between, no other signal on the way. With an LT only at the far station the train leaves and waits in front of it. The station that holds needs spare platforms for trains coming back.
- **Praha – Benešov – Tábor is double track** (owner, 2 Dec 2026); Heřmaničky is a halt, not a station, so nothing can be
  timed to wait there. `check_track.py` infers single track wherever real trains never meet on open line: on a line the owner
  says is double track, its open-line flags are false; ask before acting on a flag on an unknown line.
- East sector was built by hand by the owner: check the save's line list before adding lines (S4 sheet adds only missing lines).
  Ask the fleet desk / engine session for a headless export when the game is closed.
- Placeholder lines without vehicles exist in the save (Ex6/1–4, Os123 [U13]).

## Naming conventions in CIS JŘ data
- Owner names local lines by KJŘ table number (062 = Nymburk – Mladá Boleslav, 076 = MB – Mšeno – Mělník). Check the station
  sequence in the data, don't trust memory.
- PID S-line = service 1000 + n (S49 = 1049), R-line = 1100 + n (R49 = 1149), U-line (Ústecký) = 4000 + n (U12 = 4012).
  Long-distance grouping uses `CZPassengerServiceNumber`.
- Carrier = ResponsibleRU: 1154 ČD, 3246 RegioJet, 3752 RegioJet ÚK, 3616 Leo Express, 3736 Trilex. Passenger stop =
  TrainActivityType 0001/0028/0029/0030 (0030 = request stop).
- **A workday train can be several records** (Mon–Thu and Fri, or Mon and Tue–Fri; 143 trains in JR2027). The shared `load()` of
  `build_012_014_235.py` dropped them without a word until 11 Dec 2026. Now `merge_variants()` takes the record of four or more of
  the five days, and names on stderr any train it still leaves out (only 1124). A new script reads trains through `base.load()`,
  never with its own "runs all five days" test.
- Foreign ends (long distance): lines end at the first station after the border (Čadca, Chałupki, Zebrzydowice, Púchov, Kúty/Hohenau
  + 10 min per station beyond).

## The JR2027 sheets (2 Dec 2026)
The owner merged every rail sheet into three: **Trains: PID**, **Trains: ODIS** and **Trains: long distance**, on JR2027.
- **Sorting:** PID = lines with a PID number (CIS 10xx / 11xx), plus the non-PID regional lines that were on the Prague-region
  sheets or join them (U-lines, 010/260, 212 to Havlíčkův Brod) as "neighbouring lines"; long distance = lines with a national
  number (Ex, R9/R16–R26, IC, LE, RJ, R8; a card's name is the number in the data: Ex36, not Ex6, to München); ODIS = the Moravian-Silesian regional lines.
- **Build:** `python pipeline/local-rail/build_trains.py pid|odis|long|all`. Each part is a `jr27_*.py` script on the shared
  builder, built in its own process (`RAIL_YEAR=2027`, `RAIL_PART`); `jr27_parts/*.json` lists the parts, which 2026 card each
  new card continues (`old`), the 2026 cards that disappear (`gone`) and the save lines each card stands for (`save`).
  `build_trains.py all` stops if a 2026 card marked built is on no new card and not in `gone`.
  `build_trains.py part <script>` previews one part. The 2026 scripts (`build_*.py`) still rebuild the old sheets byte-identical.
- **Data:** JR2027 (`01_parse.py --year 2027` → `md-cr/data/derived/jr2027/trains.json`), ordinary week Mon–Fri 11–15 Jan 2027.
  `jr_diff.py <old script>` lists what JR2027 does to each modelled 2026 train; `jr27_list.py` lists trains by line or station.
- **The save check:** every card names its line(s) in the save (`save` in the fragment). The change list on each sheet compares
  the card's typed values with the save export of 2 Dec 2026 (`local-rail/data/raw/save/2026-12-02/`, made read-only by the pak
  session from the owner's autosave), stop by stop, plus the vehicle count. It found, e.g., S75 with 2 trains in the save
  against the 3 its round trip needs. For a line built from a 2026 sheet the change list is "save → 2027"; the old card's
  values are kept in `_logs/<key>.changes.json`.
- **Marks:** `node tools/carry-rail-marks.mjs` (after `pnpm sync`) carries each built mark to the new card: with the new hash
  when nothing is to be typed, with the old hash ("changed since") when the card or the save differs. The owner presses
  Entered after typing.
- **Owner additions in the save are kept:** extra timing points the owner typed (Pardubice and Zámrsk on 010, Svitavy on 260)
  go on the card at the 2027 minute; game-only entries such as depot sidings go in the fragment's `save_keep` and the change list
  says "keep your entry at …" with the new offset. A save line that only duplicates another goes in `save_delete`.
- **Vehicles:** vagonweb only through the owner's Chrome, one tab, a few seconds between pages: five parallel lookups on
  2 Dec 2026 got "Access denied" for a while. 2027 first (still sparse in December), else the same train's 2026 record.

## Refresh
The rail data is JR2027 (`ftp.cisjr.cz/draha/celostatni/szdc/2027/JR2027.ZIP`, fetched 2 Dec 2026, parsed by
`md-cr/scripts/01_parse.py --year 2027`). The 2026 sheets stay on JR2026 (`md-cr/data/derived/trains.json`) and are superseded.
Monthly folders on the FTP (`2027/2026-12/` …) hold cancellations and works variants; they are not read. Next full change:
JR2028, December 2027.
- **"No vehicle page yet" is not "type unknown"** (22 Dec 2026): vagonweb lists trains by carrier. S8, S52 and S91 were missing under ČD because ARRIVA vlaky runs them (class 848). Look
  through `/razeni/<year>/CZ/` (ČD, RJ, LE, ARV, GWTR) and the year before (ÖBB on Znojmo – Retz and Břeclav – Hohenau) before writing "not known". Name the pak's cars in order.
- **Moravskoslezský on JR2027 (22 Dec 2026):** S33 is hourly Suchdol – Vítkov and three trains of four go on to Budišov: three lines, S33 Vítkov being
  one unit coupled to a Budišov train between Suchdol and Vítkov. S7 is timetabled
  through Český Těšín but runs as two trains (471 Ostrava – Český Těšín, 814 with S21 to Frýdek-Místek): modelled as they run, until the battery units come. The S6 branches to Valašské Meziříčí and
  Frenštát are one line of 4 trains: vagonweb's unit records show one set alternating.
- **Change lists for built trains:** say after which entry (its number and stop in the save) the new block goes, one block per change, removals first or "numbers before any change", and the coordinate where a
  station has two tracks of one number. A reviewer applies the list to a copy of the save's entries.

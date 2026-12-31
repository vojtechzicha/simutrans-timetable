# The per-kraj sheets (pilots, 11 Dec 2026)

Plan: `kb/plan-per-kraj.md` in the repo. `build.py <name>` reads `sheets/<name>.json` (groups of cards, sections) and writes one page in
the PID look; `check.py <name>` proves that every typed value and vehicle of the source cards is still there (run it every time).

- Bus cards of the PID / ODIS family go in word for word, city tram and bus cards and train sections are turned into the same card.
- Each card carries the sheet and card it comes from and that card's hash; the page shows built / changed / not built from the register.
- A train with `"full"` in its spec shows Built part and Full line (`full_south.py`: R17 and Ex7).
- City cards list their stops in building order: `olomouc_stops.py` (GTFS of the sheet's day; the variant of a row is the one its own
  minutes belong to, `PREFER` names the stops only some trips serve). A city sheet without stop lists is not finished (owner, 11 Dec).
- Pardubice (`sheets/pardubice.json` -> `Pardubice.html`): stop lists from `pardubice_stops.py` (the JDF trips of the pipeline's 15 Dec state, same
  variant rule; legs carry `show`, so the card also names the variant's own departures). `build.py` reads the Pardubice card format (no Stop type
  column, Kurz column) and falls back to the working-folder card's hash for a card the repo index does not have yet.
- After a source sheet changes: `pnpm sync` in the repo first (card hashes), then build, check, `pnpm sync` again.
- **Moravskoslezský (22 Dec 2026), 11 pages.** Order after a new poll: `registers/MSK/live.py <date> <poll days>` → `roster.py <date>` → each page's command below → `registers/MSK/kraj_check.py <date>` and
  `audit/village_check.py <all seven designs>`. After publishing copy the seen buses of roster.json to `registers/MSK/published.json`: a published bus keeps its line. `pin.json`: lines whose buses are fixed
  (built in the game, or 204's battery trolleybuses). Objects: `data/pak_MSK.json`. The old sheets of the kraj are retired and stay as pipeline inputs.
  - Ostrava trams + trolleybuses: `ostrava_koleje_spec.py`, `build.py ostrava-koleje`, `ostrava_koleje_check.py`. Cards by `adapters/ostrava-koleje.py`; built cards keep their buses and register place.
  - Ostrava buses: `ostrava_bus_spec.py`, `build.py ostrava-bus`, `ostrava_bus_check.py` (values and stops against the save, the change list). State `../ostrava-bus/states/2026-12-15.json`. The Transdev cards at
    Hranečník (383, 387, 440–442, 531, 534, 535) are on Frýdecko · Těšínsko and Karvinsko.
  - Havířov, Karvinsko · Orlovsko · Havířovsko: `havirov_spec.py`, `build.py havirov`, `karvinsko_spec.py`, `build.py karvinsko`, `hko_check.py` (designs `../havirov-karvina-orlova/havirov`, `../karvinsko`).
  - Frýdek-Místek, Třinec, Frýdecko · Těšínsko: `tfj_build.py` (`--lines` first when lines changed), `tfj_check.py` (design `../odis-regional-tfj/states/2026-12-15`).
  - Opava, Opavsko · Hlučínsko: `../opavsko/scripts/run.py --audits` after a line change, then `--vehicles` (builds and checks both).
  - Novojičínsko: `../novojicinsko/authoring/page_spec.py`, `build.py novojicinsko`, `../novojicinsko/scripts/07_page_check.py`.
  - Bruntálsko: `../bruntalsko/scripts/make_spec.py`, `build.py bruntalsko`, `../bruntalsko/scripts/check_page.py`.
  - Trains of the kraj: `../local-rail/jr27_msk.py` and `jr27_msk_<page>.py` write `data/<page>_rail.json`; rebuild the pages after it.
- Trutnovsko (`sheets/trutnovsko.json` -> `Trutnovsko.html`): hand-written spec, trains only (15 Dec 2026), with cards from three parts (`trutnovsko_rail`,
  `hradecko-jicinsko_rail`, `r14_rail`). Rebuild: the three `jr27_*.py` parts, then `build.py trutnovsko`. Do not let `new_spec.py --force` overwrite it
  without keeping its `sections` and the cards of the other parts.
- Kolínsko, Kutnohorsko, Praha-východ (`sheets/<id>.json` -> `<name>.html`, 17–18 Dec 2026): written by `kolinsko_spec.py <id>`; the PID cards word for word
  (a few text edits drawn by `adapters/kolinsko.py`), S27 from `kutnohorsko_rail.py`. Order: `kolinsko_through.py` (`-I`; the pairs of PID's block_id
  and the live poll of Tue 15 Dec, the second line leaving 12:00–20:00, `pairs` 0–30 min and `long` 31–60 min after the first arrives), then
  `kolinsko_spec.py` and `build.py` for each id, `check.py kolinsko kutnohorsko praha-vychod` and `kolinsko_check.py kolinsko kutnohorsko praha-vychod`.
  The check proves that "Buses that run on as another line" names every 0–30 min pair, and every pair seen twice or more at one stop, over both
  bands, in one item with all its times; the spec takes those times from the data file (`pr` = both bands at the pair's stop), never by hand.
- Praha trams + trolleybuses (`sheets/praha-koleje.json` -> `Praha trams and trolleybuses.html`, 17 Dec 2026; trams moved to the end of the Žižkov closure
  on 18 Dec 2026): written by `praha_koleje_spec.py`; the tram cards of the working-folder tram sheet (praha state 2026-12-22: the closure ended, the trams that
  moved for it go back to their 27 Sep lines; praha README "Change state 2026-12-22"), the X25 card and the trolleybus cards (13 Dec state) drawn by
  `adapters/praha-koleje.py` in their register places; stops from `praha_koleje_stops.py` (run `-I -B`: each line's own export, from the praha timetable's
  per-line `src`); S34, the page's one train, from `praha-koleje_rail.py` (jr27 part, `RAIL_PART=kraj/data/praha-koleje_rail.json`).
  Rerun after the praha pipeline: `praha_koleje_stops.py`, `praha_koleje_spec.py`, `build.py praha-koleje`, `check.py praha-koleje` (from inside `kraj/`, without
  `-I`; it skips the adapter cards), then `praha_koleje_check.py` (the real check). The tram cards and their hashes come from the working-folder sheet
  (`build.thash`), not the repo index, which keeps the 12 Oct cards until the coordinator's pnpm sync; the check lists the cards whose text is not yet the
  index's as NOTE. In the game, trams: the change list against the cards the owner built (the 12 Oct cards whose hashes equal the marks; kept in
  `data/praha-koleje_game.json`, read from the repo's published sheet while it still has them), card by card: route, entries old → new, trams in / out by
  fleet number with where each comes from or goes, stops out / in (the old cards' stop lists frozen in `data/praha-koleje_game_stops.json`); deleted lines 30
  and 37 and X9 have an entry each (`chg-l30`, `chg-l37`, `chg-nX9`); l9 and l10 carry anchors `chg-l9-10` / `chg-l10-9`, l16 `chg-x16`. The same entries are
  the change boxes of those cards (`data/praha-koleje_chg.json`), shown while the entry exists, so a card's text never depends on the marks. l9, l10 and
  l16 continue the game's l9-10, l10-9 and x16: their data-src (and so, with `build.own_register`, their data-from) names that card, so
  `tools/carry-kraj-marks.mjs` carries the owner's mark onto them as changed since. The check proves the
  entries against the game copy, the cards now and the praha state's courses. Lines the closure's end does not touch keep the 20 Oct cards; what differs on
  22 Dec is under To check (from the praha state's `changes.to_check`). The carried sections (`div.pks`) are word for word except the named `EDITS`
  (`data/praha-koleje_edits.json`). X25 is the same trips as Praha: buses X25 and is built from there; its card names every bus counted on both pages, and
  In the game lists the move to that card, worked out from both pages at build time: rebuild after Praha: buses. X9 ended with the closure: no card here.
- Praha buses (`sheets/praha-bus.json` -> `Praha buses.html`, 17 Dec 2026): written by `praha-bus_spec.py`; the 175 cards of Prague Bus Lines Check (state 2026-12-13, as
  published) drawn by `adapters/praha-bus.py` in their register places, plus five Prague-only coaches (`praha-bus_coaches.py`). Run in this order: `praha-bus_trips.py`
  (trips cache `data/praha-bus_trips.json`, rebuilt by the next two if missing; 104 is read on Tue 15 Dec, `PAGE_FEED`), `praha-bus_stops.py`, `praha-bus_coaches.py`,
  `praha-bus_switch.py`, `praha-bus_feedcheck.py`, `praha-bus_sections.py` (all `-I`), then `praha-bus_spec.py`, `build.py praha-bus`, `check.py praha-bus`.
  `check.py` skips the adapter cards (it reports 0 rows): the proof is `praha-bus_check.py` (values, buses, stop lists, change list, coaches, register snapshot).
  17 Dec 2026 (owner): 448 → 318 at Řitka is one line on card 318 (praha-bus state `regional.through_block`, joined by PID block id; `praha-bus_trips.py`
  and `praha-bus_stops.py` join it the same way). The adapter takes each card's hash from the working-folder sheet (`build.thash`, = `tools/lines.mjs`),
  so a card the pipeline changed reads as changed before the repo's `pnpm sync`; `praha-bus_check.py` lists such cards as NOTE.
  18 Dec 2026: four switching pools are one line each (praha-bus README); the cards they replaced (208, 203, 248, 229) are in
  `data/praha-bus_merged.json`, which the spec, stops, feed check and check read until the repo's index and plan drop them. The page's Through buses
  section lists every switching pair of the 15 Dec poll with its verdict. X9 / X25 are counted on Praha: buses only: the tram page's nX25
  keeps pointing there and counts no bus (`praha_koleje_spec.py` NOT_COUNTED, adapter option `not_counted`); nX9 left the tram page on 18 Dec 2026 (X9 ended).
  18 Dec 2026 (through pairs): 211 + 391 is one line on card 211 (praha-bus README); `praha-bus_check.py` EXPLAINED has its leg round the
  OC Pražská loop (until the review fixes). Links to this page from other pages use its site slug `/sheet/praha-buses#l<n>` (the file name; there is no catalog entry).
  18 Dec 2026 (review fixes): 246 + 130 + 249 and 162 + 169 are one line each (`data/praha-bus_merged.json` gains l130, l249 → l246 and l169 → l162);
  211's 391 round turns at Úvaly,žel.st. (exact; the OC Pražská loop is X391's), so its EXPLAINED entry in `praha-bus_check.py` is gone; the Through
  buses section gives true counts for every pair still apart, and To check has 246 + 130 + 249, 162 + 169, 302 → 378 and the 363 pool.
  18 Dec 2026 (second review): 120 + 231 + 232 are one pool on card 120 (two circuits and 232B; `data/praha-bus_merged.json` gains l231, l232 → l120;
  praha-bus README); To check names the one-circuit option; the Through buses heading for 264 → 211 and 318 ⇄ 449 is "Once in 13:00–19:00".
  31 Dec 2026 (January timetable): `praha-bus_feedcheck.py` compares every card with Tue 12 Jan 2027 (export of 31 Dec); 214 joined ENDED; the page's change list leaves out entries marked `entered` in the
  praha-bus state, and `praha-bus_check.py` fails when such a card is not ticked with its present hash (praha-bus README, January 2027).
- **Line number block (22 Dec 2026):** `rail_card` puts `../local-rail/boards.py`'s block at the head of every train card (where each line number starts and ends, and what the save's Board
  tab still needs); the page's train group gets one sentence on how to type it. Parts and specs write no numbers themselves. After `pnpm sync`: `node tools/carry-lineno-marks.mjs <pages>`.
- **Own register (18 Dec 2026):** the 14 Praha and Středočeský pages replaced the PID, Prague bus, tram and trolleybus sheets on the site. `build.py`
  OWN_REGISTER: every moved card reads its built mark from the page's own register (data-src="<page slug>#<card>", its own hash; data-from /
  data-fromhash name the old card; train cards of Trains: PID keep their marks there). `as_source(page)` reads a page as if its cards pointed at their
  sources, for the check scripts. A retired source sheet (repo catalog status `retired`) is indexed from its working-folder file; `KRAJ_LIVE=1` does
  that for every source (before a sync, when the working folder is ahead of the repo). Publish: repo `pnpm sync -- --only "<pages>"`, then
  `node tools/carry-kraj-marks.mjs` once when a page takes over its marks.

- **One card per real line** (31 Dec 2026): a group's key `join` in `sheets/<name>.json`, `[{"id", "label", "cards": [[source card id, name], ...], "title"?, "lead"?, "alias"?}]`, joins the source cards of one real line (`join_cards` in `build.py`; it stops if a schedule, stop list or vehicle would differ) and writes the names on the whole page (`branch_names`). `build.py` first writes the page before joining to `data/<name>_cards.html`; the check scripts read that one (`cards_page`). Used by brno-bus, brno-koleje, olomouc (their `*_spec.py` write it) and pardubice (in the spec itself).

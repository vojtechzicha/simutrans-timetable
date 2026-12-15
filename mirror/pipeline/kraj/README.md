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
- Ostrava trams + trolleybuses (`sheets/ostrava-koleje.json` -> `Ostrava trams and trolleybuses.html`): written by `ostrava_koleje_spec.py`, every card
  drawn by `adapters/ostrava-koleje.py` (spec slug `%ostrava-koleje`; source cards keep their register place and hash, the two trolleybus circuits
  108 + 109 and 103 + 105 are new cards of this page). Stops and circuits: `ostrava_koleje.py`. `check.py` skips adapter cards: run
  `ostrava_koleje_check.py` (values, vehicles, stop lists, counts, links, register snapshot).
- Ostrava buses (`sheets/ostrava-bus.json` -> `Ostrava buses.html`, written by `ostrava_bus_spec.py`): cards drawn by `adapters/ostrava-bus.py` from the
  published DPO sheet plus its 15 Dec state (`../ostrava-bus/states/2026-12-15.json`); stop lists from `ostrava_stops.py`. The eight Transdev
  cards at Hranečník (383, 387, 440-442, 531, 534, 535) are not on it: the plan puts them on Frýdecko · Těšínsko and Karvinsko.
- Havířov (`sheets/havirov.json` -> `Havířov.html`) and Karvinsko · Orlovsko · Havířovsko (`sheets/karvinsko.json` -> `Karvinsko - Orlovsko - Havířovsko.html`):
  written by `havirov_spec.py` / `karvinsko_spec.py`; town cards by `adapters/hko_mhd.py` (the town sheet's 15 Dec state, buses of the published sheet,
  stops from `hko_mhd_stops.py`), regional cards by `adapters/karvinsko.py` (`regional.Region('karvinsko')`, buses of the old regional sheet), coaches
  from `karvinsko_coaches.py`, trains as they are. `check.py` skips the adapter cards: run `hko_check.py havirov karvinsko` too.
- Trutnovsko (`sheets/trutnovsko.json` -> `Trutnovsko.html`): hand-written spec, trains only (15 Dec 2026), with cards from three parts (`trutnovsko_rail`,
  `hradecko-jicinsko_rail`, `r14_rail`). Rebuild: the three `jr27_*.py` parts, then `build.py trutnovsko`. Do not let `new_spec.py --force` overwrite it
  without keeping its `sections` and the cards of the other parts.

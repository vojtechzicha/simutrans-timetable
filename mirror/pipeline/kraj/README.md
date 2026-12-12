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

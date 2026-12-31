# What is built in the game

The owner builds the sheets by hand in their live save. Since 2 Dec 2026 they record which lines they have built: on each
sheet's page on the site ("In the game", after signing in at `/owner`), stored in `data/built.json`. That register decides how
carefully a sheet may be changed.

## Read it before you change a sheet
`git pull` first: every save on the site is a commit to `data/built.json` on `main`. Then:

```
pnpm built <sheet>        # line by line: built / changed / not built
pnpm built                # every sheet
pnpm built --changed      # built lines whose card changed since the owner built them
```

| State | Meaning | What you may do |
|---|---|---|
| **built** | In the save as the card shows it | Fewest moves: keep its vehicles (`keep_roster`, `04b_rebase.py`; on per-kraj pages built by `kraj/roster.py`, `roster_pin` in the sheet's config.json), change only what is wrong, and give the in-game change list (line, entry, old → new Every / Offset / Also at, vehicles in/out). |
| **changed** | Built, but the card has changed since. The game still has the old values | The owner has a change to enter. Put it on the change list until they mark it entered on the site. |
| **not built** | On a recorded sheet: not in the save | Free to redesign. No change list needed; still say what changed. |
| **not recorded** | The sheet is not in the register yet | Treat every line as **built**. An empty register is never permission. |
| **not used** | Reference sheet, e.g. tram termini | Not built itself, but the tram pipelines read it: a change there can still change built tram lines. |

**Changes are mentioned only for ticked lines** (owner, 31 Dec 2026: "adhere to tickers", "no need to mention changes anywhere if lines were not built"). A line without a tick, on a recorded page or on one never recorded,
shows the current timetable and nothing about the old one: no change list, no "old → new", no "changed from January". The values that changed go in the session's report at most.

A sheet with no line cards (Leo Express, RegioJet, the PID index, the first Pardubice sheet, the termini) is marked as one unit.

"Built" means *rebuilt from the sheet*, not "exists in the save". The pre-fork ODIS lines (800xxx) exist in the save and are wrong
([notes/odis-save-old-lines.md](../notes/odis-save-old-lines.md)): they are "not built". Only the owner marks lines, never a
session from a save export.

## A newly recorded bus on a built line
Owner, 27 Dec 2026: "if line is built, the change is recorded only if a) the bus is needed on another line and cannot be replaced b) there is a change of type
(Minibus -> normal bus, articulated bus, etc.); otherwise the already built one is preserved".

So when a live map recording, a register or a new roster shows other buses on a built line, the line keeps the buses it was built with. Its bus changes only if
- the bus is needed on another line and no other bus can do that job, or
- the line really runs another kind of bus: minibus, normal bus, articulated bus and so on. Another make or model of the same kind, another plate or another paint is no reason (our reading of "type").

A change that passes goes on the change list. One that doesn't is not mentioned on the card or the list. In the pipelines the built lines are pinned before the roster runs (`pin.json`, `04c_pins.py`).

## How it works
- `tools/lines.mjs` reads each sheet's line cards when `pnpm sync` runs: every `<article id>` (city, bus, ODIS, PID) or rail `<h3 id>`
  section. Depot cards (`d-…`, `depot-…`), Pardubice battery notes and Ostrava's mirror cards of Opavsko lines are skipped. Each
  line has a hash of the card's visible text. `data/sheets.json` keeps `lines` and `textHash` per sheet.
- A mark stores the card id, its label, the date and the hash the owner built from. If a rebuild changes a built card, the hashes
  differ: the site shows the line amber ("changed since"), `pnpm sync` lists it, and the owner presses **Entered** after typing the
  change in.
- A mark also keeps a hash of the sheet's text **outside** the cards: station stand tables, rail vehicle sections and depot notes.
  Pelhřimov v8 changed only the stands, and no card. That hash moves on most publishes (header counts, version lines), so the site
  shows it as a softer "check the rest of the sheet" note with a **Checked** button, and `pnpm sync` lists it separately.
- **The change list goes on the sheet**, outside the cards, not only in the session's report (owner, 2 Dec 2026: an amber line
  led to its card, which shows only the new values). A section "In the game: changes for …" near the top, one entry per amber
  line with `id="chg-<card id>"` (Prague bus and trolleybus: state `ingame`). `tools/lines.mjs` marks those lines `chg`, and the
  site opens an amber line at its entry instead of its card. Being outside the cards, the list changes no card hash. Write it
  against a save export, not only the old card: the old card can differ from the save (246 on 13 Dec: nothing to type).
- **Look at the result before publishing.** Open the sheet (Claude in Chrome on a local copy) and read the cards the change
  touches, the save block included: a save comparison that splits a circuit line into two halves lists whole loops as "extra in
  the game" (Prague bus v40, 139 and 318). A save block that disagrees with the change list is a bug in one of them.
- `pnpm built --changed` and the sync block are a floor, not the change list. Build the change list from the diff of the
  sheet: every built line whose values or vehicles moved, and anything outside the cards the owner types in (stands, vehicles).
- A card that disappears (merged, split or renamed id) leaves an **orphan** mark. `pnpm sync` and the site list it, and the owner
  re-ticks the new card. Merging or splitting a built card is therefore an in-game change too: put it on the change list.
- The site is static except `app/api/built` and `app/api/owner`. The sign-in is one password (`OWNER_PASSWORD`, Vercel env) and an
  HttpOnly cookie. Saving commits `data/built.json` through the GitHub contents API (`GITHUB_TOKEN`: a fine-grained token for this
  repo with Contents read and write). Each save is one commit and redeploys the board. Under `pnpm dev` with no token, saving
  writes the local file.
- **Merging sheets:** when built cards move to a new sheet (the rail merge of 2 Dec 2026), `tools/carry-rail-marks.mjs` carries
  each mark to the new card: with the new card's hash when nothing is to be typed, with the old hash ("changed since") when the
  card or the save differs. The rail sheets' change lists compare each card with a save export, so they say what to type into
  the game as it really is; the owner presses Entered after typing.
- **Per-kraj pages that replaced sheets** (18 Dec 2026, Praha and Středočeský): the old sheets left the site (catalog status `retired`), so
  the 14 pages keep their own marks: `kraj/build.py` OWN_REGISTER gives every moved card data-src="<page>#<card>" and its own hash, with
  data-from / data-fromhash naming the old card. After `pnpm sync`, `node tools/carry-kraj-marks.mjs` moves each old mark to its card
  (built when the owner built exactly the card the page shows, else amber with the old hash; `--rebase page:card` for wording-only
  changes), puts marks whose card was merged away on the page as marks to re-tick, and drops the retired sheets' entries. Train cards
  that stay on Trains: PID / long distance keep their marks there. Other per-kraj pages still read the old sheets' marks (data-src).
- **A page that takes cards from a sheet that was never recorded** (Trains: ODIS, Havířov MHD; 22 Dec 2026): the carry tool gives it an entry without marks, and lines that are in the game then read "not built",
  free to redesign. An entry without marks goes out again ("not recorded"). A page that has marks for other cards keeps its entry with a note: its train cards say "In your save: …", and until the owner
  ticks them they count as built.
- **Built trains that run on time get no change list for "Leave up to"** (22 Dec 2026): 39 entries on eight Královéhradecký lines would only have been opened to type 30; the save showed the trains 0 – 6 minutes late without it. New lines get 30, built ones keep what the game has ("as in your game").
- Sessions don't edit `data/built.json` by hand except to carry marks across a card rename the owner has confirmed, or to
  re-baseline a change that is wording only, with nothing to enter in the game (Prague bus v37 intro). When you do, say so in the commit.

## Seed (owner, 2 Dec 2026)
Built: Prague bus (all but BB1 + BB2), Prague trams, Prague trolleybuses, Brno trams (both sheets), Ostrava buses, trams and
trolleybuses, every rail sheet, Pelhřimov MHD 1–4 and 350410, PID Benešovsko 382, 383 and 401. Not built: Brno buses and
trolleybuses, Plzeň, Olomouc, ODIS regional, Most, Pardubice, the other PID sheets. Not used: the five termini sheets.
Not recorded: Havířov / Karviná / Orlová MHD.

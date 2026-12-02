# How a sheet talks

The owner, 2 Dec 2026, on the Prague bus sheet's intro: "this is terrible" and then "all of that bothers me". A sheet is for
building the game, not a record of how it was made. The record lives in the pipeline README, `data/catalog.json` notes and this KB.

## Keep (short, plain, in the owner's terms)
- **Intro:** one or two sentences: what the sheet covers, then the timetable day and the vehicle day.
- **How to type the values:** where they go, what Offset counts from, the loop −1 rule with the real minute shown. The publish
  checklist requires it; one short paragraph.
- **Legends** needed to read a card or table (what orange, dimmed, ≈ or "designed" mean), one line each.
- **To check:** each choice the owner may flip, with the slower option. **Not modelled:** each line with a short reason.
  **In the game / change lists:** what to build, delete, move or fix. These are lists, not prose.
- **Section intros** only where a table can't be read without one, one sentence.
- Facts the owner acts on: which save a check compares against ("the save of 30 Oct 2026"), stands, track ends, works periods.

## Cut
- Owner quotes and dated attributions ("owner, 20 Oct 2026: …"). The rule they set stays, the quote goes to `kb/lessons.md`.
- Method narration: how lines were read, which step of which method, why a rule exists, what was tried first.
- Source mechanics: registers, read dates, matching by car id, sites refusing scripts, file, script, commit and export names.
- Version history ("as on the old sheet", "v5 added …") and defensive caveats.
- Repetition of what the cards or tables already show.

## How to change it
- Wording lives in the pipeline's render script, templates and per-sheet configs in the working folder. Never edit
  `public/sheets/`. Hand-written sheets (no pipeline) are edited in the working folder's HTML itself.
- A fact the owner acts on may leave a paragraph only if it stays elsewhere on the same sheet. A decision recorded only on the
  sheet moves to the pipeline README first.
- Prose **inside** line cards (variant-route notes, "N Simutrans lines", why a line is on the sheet) stays unless the owner asks:
  most of it was asked for.
- Gate every sheet with `node tools/wording-gate.mjs <before.html> <after.html>`: same cards and card hashes, identical tables
  and headings, Prague bus cards 100–108 byte-identical, and a list of number tokens that disappeared to review. First re-render
  the sheet unchanged: if that already differs from the published file, leave the sheet and say so.
- Rail design pages hash the whole `<h3>` section, prose included. A wording change there turns every built line amber. Re-baseline
  those marks only when the gate proves that tables and headings are identical, and say so in the commit.

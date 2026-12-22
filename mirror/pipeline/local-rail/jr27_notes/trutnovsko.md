### JR2027: Trutnovsko trains (jr27_trutnovsko.py, 22 Dec 2026)

Shared module `jr27_hkk.py` (copied from `jr27_olk.py`; reads the save straight from `data/raw/save/2026-12-22/full_export.json`, because the `rail_*.tsv` beside it hold only the Moravskoslezský
lines; its reader gives the same 16,716 field values as the Olomoucký extract). `python3 jr27_hkk.py --inventory` lists every train of the kraj with its decision: 717 workday trains, 514 on cards, 84 on
other pages, 119 left out. Numbers: V = IREDO line, in brackets the timetable table of 2027 (list on dopravakhk.cz: 020 R10 V10 V41; 021 V2 V20 V21 V23; 023; 026 V20 V22 V24 V25; 027 V3 V30 V31 V33;
028 V51; 030 R14 L3; 031; 032 R10 V3 V4 V40; 040 V41 V42 V51 L3; 041 V5 V50; 043 D66; 044 V42 V43; 046 V51 L5; 047 V34). Built cards keep their old names. Vehicles and unit rounds:
`registers/HKK/2026-12-22/vagonweb.md`; works: `works_2027.md` there. Whole report: `registers/HKK/2026-12-22/reports/design-trains.md`.

| Card | Every | Trains | Real trains | In the save of 22 Dec |
|---|---|---|---|---|
| R10 Trutnov (r10t) | 120 | 4 (built part 3) | R 933 / 924 | R10/1 (2257): nothing to type |
| R10 Hradec coaches (r10k) | 120 | 2 | parts of the same | R10/1a (2261): nothing to type |
| R10 Hradec (r10h) | 120 | 2 | R 949 / 944 | R10/2 (116): nothing to type |
| 032 (l032) | 120 | 2 (built part 1) | 2088 / 2093 | Sp032/1 (2272): nothing to type |
| V40 (v40; was 044, l044) | 120 | 1 | 5474 / 5475 | – |
| V34 (l047) | 120 | 2 | 15741, 15796, 15797, 15742 | – |
| V42 + V43 (v42; was 040 Vrchlabí and 042) | 120 | 2 | 5742, 25721, 25724, 25723, 25726, 5747 | – |
| D66 (l043) | 480 | 1 | 25408 – 25413 | – |

- **The built cards equal the save** in every offset, stop, stop type, coupling and train count. The three R10 cards read "changed since" because the untimed Praha hl. n. of 17 Dec came after the marks;
  the save has it already.
- **Built lines keep their "Leave up to"** (22 Dec): the trains in the save run on time (0 – 6 min late), and since the engine build of 17 Dec a train never takes a slot older than the one it left in. So those cards say "as in your game" and "Nothing to type" (`ASIS` in `jr27_hkk.py`); new lines have 30, the full lines 30 on the entries that come on top (`MORE`).
- **V42 + V43:** the Trutnov unit runs both short round trips in its 56 min at Vrchlabí and goes back (vagonweb: 5742 → 25721, 25719 → 25722 → 5745). One line, 2 trains instead of 3.
- **D66:** the draft had a shuttle Královec – Lubawka every 2 h and no train to Trutnov. One real unit runs the whole afternoon 13:37 – 20:05, which fits exactly into 8 h.
- **032:** two real trains also stop at Suchovršice towards Svoboda; the card does. Rychnovek (x) both ways, in the full line only (with V3).
- **When the track goes on past Jaroměř** the Terminal entries there become Regular (R10/1, R14, 032); R10 towards Praha keeps its time L:41, because it meets R14 there.
- **Trutnov hl. n.** needs six tracks for all lines. V3 (Náchodsko) rides with it to Starkoč.
- The numbers 042 and 044 of the draft were wrong: 044 is Kunčice – Vrchlabí, Trutnov – Svoboda belongs to 032 now.

#### History of the published part
**15 Dec 2026, first part published** (`kraj/sheets/trutnovsko.json`, owner's request): R10, 032, and from other parts 031 Jaroměř, 031 Os, 020, V41
(Hradecko · Jičínsko) and R14 (`jr27_r14.py`, Arriva; home Liberecko). When those sheets come, their cards move there with their marks
(`trutnovsko#t-l020` -> `hradecko-jicinsko#t-l020` …). 044, 047, 040 Vrchlabí, 042, 043 are designed but not on the page.
- **Track:** Hradec Králové – Jaroměř built as a skeleton in the save `Hradec-Jaromer` (autosave of 15 Dec 14:15 + the line; script
  `simutrans-map/tools/hradec-jaromer/gen.py`, method of `tools/r9-jihlava`). Single track, 3 tracks at Předměřice and Smiřice, 4 platform tracks at Jaroměř.
- **R10 is two coupled lines** (vagonweb 2026, R 933 / 929 / 924: four or five coaches Praha – Trutnov, one to three Praha – Hradec; 362 to Hradec,
  754 beyond): R10 Trutnov (primary, save R10/1) and R10 Hradec coaches (joins, save R10/1a; 2 vehicles). The old r10t-built to Hradec is replaced by
  a built part to Jaroměř (3 vehicles).
- **032 is two 847 units**, parting at Starkoč (svc 5203 HK – Starkoč – Broumov – Meziměstí rides with 5204). In the built part one train. For the full line
  make the Broumov unit its own line, joining 032 at Hradec and at Starkoč (both 4 h, 2 vehicles), and take those trains off Náchodsko's 026 Broumov.
- **Tested** on a copy of the save: 12 + 9 game hours with every card's line at its real minutes and train count; none of the new trains stuck (only they were watched), coupling on time. A third run (13 h) used the
  save's own entries with the changes the cards tell (R10/1, R10/1a, R10/2, Sp031, Sp040 with Kolín – odstavné koleje střed). R14A's yard at Pardubice (3737–3747, 2155–2159,
  30 tiles) has no track to the station in the save, so the card drops those entries.
- **Independent check (15 Dec 2026):** all typed values right; it found R10/2's Hradec Králové departure set to All off in the save (nobody boards; on the card now), unclear copy
  instructions and stop type names, and missing Leave up to values. The test runs could not see boarding.
- **Pardubice centrum counts as built** (owner, 15 Dec 2026, builds it first): 031 Jaroměř is a full line and R14's built part starts there. The test runs turned both at Pardubice hl. n.; the
  turns at centrum (13 and 8 min) are real but not run in the game.
- **Owner's game of 15 Dec 19:25** (Hradec-Jaromer loaded and played on): Hradec Králové – odstavné nádraží removed; the R10 cards no longer use it.
- **Works (15 Dec 2026):** the closure Hradec Králové – Jaroměř (1 Oct – 12 Dec) was a stage of the rebuilding of Hradec Králové hl. n. (Správa železnic H-17, 11/2025 – 12/2031), so more
  will come. ČD has no 2027 works timetable for 031, 032, 040, 030, 041; 020 only Sun 20 Dec 2026. ČD's omezení-provozu page shows nothing for Jan 2027, but not the known Kolín
  works either: not filled in yet. PID 237552 (13 Dec 2026 – 11 Dec 2027): S2 skips Kolín-Zálabí and Veltruby 6:00 – 20:00; V41 is not named. Nothing found at Arriva for R14.

#### Pardubice centrum on two tracks (15 Dec 2026)
Real: one island platform, two 140 m edges, tracks 10a and 12a, both going on 300 – 400 m to the east (OSM). JR2027 has no empty runs there (moves inside the station are never in it).
With each arrival taking the next departure of the same unit type it fits: **edge one** 031 Os (in :31, out :28, 640.1, 57 min); **edge two** 238 Sp in :07 → 238 Os
out :20, 238 Os in :39 → 238 Sp out :54 (both a single 847, vagonweb 2026), 031 Jaroměř in L:52 → out S:05, R14 in S:55 → out L:03. The only clash is L:52 – L:54: the 847 (42 m)
fits behind the 640.1 (78 m) on edge one. Inferred from the minutes, not recorded.
**238 (Chrudimsko):** one circuit since 15 Dec 2026 (7 h, 7 units), as this needs.
**Signals, tested in a small world** (`simutrans-map/tools/hradec-jaromer/gen.py` is the track; the signal worlds are `sig_gen.py`, `sig_gen2.py` there): with an LT at both ends of the
track to Centrum the train is held at the hl. n. platform ("No free track at …"); with an LT only at Centrum, or plain signals, it leaves and waits on the line. The real
minutes ran 8 hours with two link tracks, all departures from hl. n. on time; with one link track 3 – 6 min late at times. Pardubice hl. n. tracks 2 and 36 (y 2155, 2154) are bays.

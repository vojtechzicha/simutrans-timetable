### JR2027: Chrudimsko trains (jr27_chrudimsko.py, 11 Dec 2026)

Sheet Chrudimsko, okres Chrudim. JR2027 (copy of 2 Dec 2026), Mon–Fri 11–15 Jan 2027. Save export of 2 Dec 2026. Built like Svitavsko.
Part JSON: `RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/chrudimsko_rail.json python3 jr27_chrudimsko.py`. Not registered in `jr27_parts/`.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| 238 (l238) | Pardubice centrum – Skuteč – Pardubice centrum – Havlíčkův Brod – Pardubice centrum (one circuit) | 60 each branch | 7 h | 7 | Os 5341 / 5342, Sp 2811 / 2814 | part: Pardubice centrum – Medlešice (Os238/1, empty) |
| 016 (l016) | Chrudim – Moravany | 120 | 2 h | 1 | Os 25050 / 25051 | not built (Moravany only) |

Built part l238-built (16 Dec 2026, the owner has built Pardubice centrum): Pardubice centrum – Medlešice, every 60, 1 vehicle. Out as Os 5341, back on the minutes of
Os 5358 (Medlešice :47, the slot of the Sp to Pardubice): 8 min at Medlešice, centrum :07 – :20 as in the full line. Before: Pardubice hl. n. – Medlešice with
Os 5341 / 5342, 2 vehicles waiting 40 and 49 min. Not run in the game: no save with centrum yet.

No built card moves here.

#### Design
- **15 Dec 2026: 238 Skuteč and 238 Sp are one circuit** (owner: yes). Pardubice centrum has two tracks, and as two lines the trains waited 41 and 47 min there; in turn they
  wait 15 (:39 – :54) and 13 min (:07 – :20). Both are single 847 units (vagonweb 2026: Sp 1456, 1457, Os 5336, 5341). No typed value changed, 7 vehicles instead of 8.
  The swap is inferred from the minutes. Below, "238 Skuteč" and "238 Sp" are the two halves.
- **238 Skuteč:** Pardubice centrum :20, Skuteč :27 (the real :27 / :30 alternate; all leave Chrast u Chrudimi at :00). Real 5-min turn at
  Skuteč (min_turn 4: the arrival is :22½). Single track from Pardubice-Rosice: crossings timed at Chrudim (238 Sp both ways), Chrast u
  Chrudimi (the two 238 Skuteč trains; the train to Pardubice waits 10 min) and Žďárec u Skutče (238 Sp to Pardubice). The train to
  Pardubice also crosses 238 Sp going out at **Cejřov hláska**, a passing loop between Vrbatův Kostelec and Prosetín with no passenger stop
  (the real Os waits there 2 min, 16:37 – 16:39): it cannot be timed; the loop has to be built.
- **238 Sp:** Pardubice centrum :54, Havlíčkův Brod :10, 20-min turn at Havlíčkův Brod, 47 min at Pardubice centrum. Crossings timed at
  Chrudim, Chrast u Chrudimi, Hlinsko v Čechách (6 min out, 3 min back) and Chotěboř, both ways; Žďárec u Skutče towards Pardubice. The afternoon has Sp only;
  the Os Pardubice – Havlíčkův Brod / Hlinsko run morning and evening and are covered by the Sp slots. "Same stop, same offset" at
  Chrudim :46 and Žďárec u Skutče :17: 238 Skuteč and 238 Sp in opposite directions (the crossings).
- **016:** Chrudim S:23, Moravany L:05, 11 min at Moravany.
- Home of the 238 cards: most stops are in okres Chrudim (238 Sp: 9 Chrudim, 3 Pardubice, 8 Vysočina). The short trains Pardubice –
  Chrudim / Slatiňany, keyed to Pardubicko by the dry run, are its short workings: not modelled here.

#### Through vehicles, splits and joins
None proven. Candidates for vagonweb:
- Skuteč: 238 Skuteč arrives :22 / :24 and 261 (Svitavsko) leaves for Svitavy at :31; 261 arrives :18 and 238 leaves :27 / :30. The units
  may run Pardubice – Skuteč – Svitavy (Os 5341 → 15309, 15306 → 5342).
- Pardubice centrum: 238 Sp (in :07, out :54) and 238 Skuteč (out :20, in :39) and 031: units may swap (7 vehicles instead of 8 if Sp ↔ Os).
- Moravany: 016 and 016 Holice (Pardubicko), see pardubicko.md; the early pair 25042 / 25043 runs through Chrudim – Moravany – Holice.

#### Inventory: 145 workday trains stop in okres Chrudim
On this part's cards 40 (238 Skuteč 11, 238 Sp 15, 016 14); elsewhere 68; not modelled 37.
- Elsewhere: 015 (26, Pardubicko); 261 (12, Svitavsko: l261 and its Not modelled list); Čáslav – Třemošnice (22, PID line 1027,
  Kutnohorsko in the plan); Havlíčkův Brod – Hlinsko v Čechách (8, Havlíčkobrodsko, not designed).
- Not modelled: 238 Os Pardubice – Havlíčkův Brod / Hlinsko (17), 238 short trains (17), the through pair 25042 / 25043, Skuteč – Žďárec u
  Skutče (15370, one a day).

#### What the owner must build (track)
- The passing loop Cejřov hláska (Vrbatův Kostelec – Prosetín). Crossing stations: Chrudim, Chrast u Chrudimi, Žďárec u Skutče, Hlinsko v
  Čechách, Chotěboř.
- Skuteč: two trains at once (261 from Svitavy stands 1 h 13 min; 238 Skuteč turns :22 – :27).
- Pardubice centrum (031 and both 238 lines end there; built by the owner, 16 Dec 2026).

#### For the owner
- **Čáslav – Třemošnice (1027):** the dry run puts it on Kutnohorsko. Its stops are 5 in okres Chrudim (Třemošnice, Závratec, Žlebské
  Chvalovice, Ronov nad Doubravou zastávka and station) and 5 in okres Kutná Hora; as a PID S-line, "to its outer end" would make it
  Chrudimsko. Not designed here.

#### Checks (RAIL_YEAR=2027)
- `check_track.py jr27_chrudimsko`: 45 runs, no flags. `check_meetings`: 5341 × 5342 cross at Chrast; 5341 × 2814 at Chrudim (and Žďárec);
  2811 × 5342 at Chrudim and "CONFLICT Chrast – Žďárec": the real crossing at Cejřov hláska (raw data); 2811 × 2814 at Chrast, Hlinsko,
  Chotěboř.
- `check_followers.py … all` (read in full): on 238 Sp the "followers" 1 – 3 min behind at Chrast, Žďárec, Pokřikov, Vojtěchov, Holetín,
  Hlinsko, Pardubice-Rosice and Pardubice hl. n. are its own trains of other hours (Sp 2805 / 2809 / 2813 out, 2806 / 2810 / 2816 back, whose
  minutes differ by 1 – 3 min from the typed pattern), not other trains. R14 runs 7 min behind at Pardubice-Rosice (not a timed entry).
  238 Skuteč and 016: nothing within 8 min. `jr27_audit.py`: expected JOINs only.
- Schedule entries: at most 20 stops each way (238 Sp), far under 256.

#### Works
Not checked (no browser here). To check: ČD notices for 238, 016.

#### Vehicles to look up (vagonweb, 2026 pages)
- 238: done, 847 (15 Dec 2026). Still open: whether the unit runs on as 261 Os 15309 to Svitavy.
- 016: Os 25050 / 25051 (Chrudim 14:23, Moravany 15:05).

### JR2027: Chrudimsko trains (jr27_chrudimsko.py, 11 Dec 2026, reviewed 22 Dec 2026)

Sheet Chrudimsko, okres Chrudim. JR2027 (copy of 2 Dec 2026), Mon–Fri 11–15 Jan 2027. The game: `local-rail/data/raw/save/2026-12-22/full_export.json`, decisions per line in `registers/PAK/2026-12-22/save/line_decisions.tsv`.
Part JSON: `RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/chrudimsko_rail.json python3 jr27_chrudimsko.py`. Not registered in `jr27_parts/`. The JSON has `changes` and `sections.delete` for "In the game".

#### Review of 22 Dec 2026
- **238 in the game:** Sp238/1 (614) Pardubice centrum – Medlešice, one 847, is exactly the built part. The track ends 4 tiles after Medlešice, so the part cannot grow yet; later the full circuit goes into the same
  line. Os238/1 (615) and Os238/2 (1518) have no trains and are not needed: delete.
- Every typed value read again: all are real minutes. No value changed. Every train reverses at Pardubice-Rosice nad Labem, 3 min, both ways (a connection by Medlešice will not be built).
- Real / typed 12:00 – 20:00: Pardubice – Chrudim 14 / 16 out, 13 / 16 back (the short trains to Chrudim and Slatiňany are in these numbers); Skuteč 5 / 8 and 4 / 8; Havlíčkův Brod 7 / 8 each way; 016 4 / 4.
- Skuteč, 238 ↔ 261: 238 is an 847 and 261 an 841.2 (Os 15309, vagonweb 2026), so no unit runs through.
- **The one circuit is what the real units do** (vagonweb 2027): Sp 2806 → Os 5341 → Os 5342 and Sp 2807 → Sp 2814 → Os 5371 at Pardubice centrum.
- **Chrudim needs three tracks:** the 016 train stands there L:36 – S:23, and 238 trains cross at S:13 – :17 and L:43 – :46.
- Pardubice hl. n. – Pardubice centrum has one track in the game (y 2158, x 3738 – 3753): 238 (in :05) and 031 Jaroměř (out S:05) meet there, and the two 031 at :28 – :31; 1 – 2 min each.
- Fridays only, named under Left out: Os 5360, 5363 – 5369 Pardubice hl. n. – Chrudim, 15376 / 15377 Skuteč – Žďárec u Skutče.
- Formations: 238 `VZ-CeskeDrahy-847-pardubickykraj-847` + `-847b` (the seven units 847.011 – 017 of these colours are as many as the circuit needs); 016 814 + 914 (`VZ-CeskeDrahy-814_0-pardubickykraj-914` + `-814_0`).
- 016: Os016/1 (655) is empty. The track ends 27 tiles from the platforms of Moravany; a loose piece of 35 tiles with Tuněchody.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| 238 (l238) | Pardubice centrum – Skuteč – Pardubice centrum – Havlíčkův Brod – Pardubice centrum (one circuit) | 60 each branch | 7 h | 7 | Os 5341 / 5342, Sp 2811 / 2814 | part: Pardubice centrum – Medlešice (Sp238/1, 1 train) |
| 016 (l016) | Chrudim – Moravany | 120 | 2 h | 1 | Os 25050 / 25051 | not built (Os016/1, empty) |

Built part l238-built (16 Dec 2026, the owner has built Pardubice centrum): Pardubice centrum – Medlešice, every 60, 1 vehicle. Out as Os 5341, back on the minutes of
Os 5358 (Medlešice :47, the slot of the Sp to Pardubice): 8 min at Medlešice, centrum :07 – :20 as in the full line. Before: Pardubice hl. n. – Medlešice with
Os 5341 / 5342, 2 vehicles waiting 40 and 49 min. In the game since 16 Dec.

No built card moves here.

#### Design
- **15 Dec 2026: 238 Skuteč and 238 Sp are one circuit** (owner: yes). Pardubice centrum has two tracks, and as two lines the trains waited 41 and 47 min there; in turn they
  wait 15 (:39 – :54) and 13 min (:07 – :20). Both are single 847 units (vagonweb 2026: Sp 1456, 1457, Os 5336, 5341). No typed value changed, 7 vehicles instead of 8.
  Below, "238 Skuteč" and "238 Sp" are the two halves.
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
None on the cards. Skuteč and Pardubice centrum: settled, see the review above. Open: 016 and 016 Holice at Moravany (pardubicko.md); the early pair 25042 / 25043 runs through Chrudim – Moravany – Holice.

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
`registers/PAK/2026-12-22/works_2027.md` (22 Dec 2026): no line of the kraj is closed for two months or more in this timetable. Nothing to change on the cards; none is named there.

#### Vehicles
Read: `registers/PAK/2026-12-22/vagonweb.md`. Open: the units at Moravany.

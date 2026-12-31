### JR2027: Blanensko · Boskovicko trains (jr27_blanensko.py, 18 Dec 2026; S2 redesigned 19 Dec 2026)

Sheet Blanensko · Boskovicko, okres Blansko (Jihomoravský kraj). JR2027 (copy of 2 Dec 2026), Mon–Fri 11–15 Jan 2027. Save export of 2 Dec 2026.
Built like Svitavsko. Part JSON: `RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/blanensko_rail.json python3 jr27_blanensko.py`. Not registered
in `jr27_parts/`. `--inventory` prints every train of the okres with its decision. Line names: CIS service 60NN = IDS JMK line S NN, as the
save labels its JMK lines.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| S2 (l2h) | Letovice – Brno – Holubice – Brno – Skalice nad Svitavou – Brno – Sokolnice-Telnice – Brno – Letovice | 60 | 8 h | 8 | Os 4731, 4736, 4737, 4742 | Os260/1 (1559) 3 trains + Os260/2 (673) 4 trains |
| S2 JMK 550 (l2x) | Letovice – Holubice – Brno hl. n. coupled with S2, sidings, Brno – Rájec-Jestřebí, empty to Letovice | 480 | 8 h | 1 | Os 4731 + 4736 (2nd unit), Os 14714 | new line |
| S2 Rájec (l2r) | Brno hl. n. – Blansko – Rájec-Jestřebí | 120 + Also at | 2 h | 2 | Os 14712 / 14717 | Os260/3 (1523), 2 trains (the 550 set → a JMK 530 set) |
| Sp Letovice (l2sp) | Brno hl. n. – Blansko – Skalice nad Svitavou – Letovice | 120 | 4 h | 2 | Sp 2054 / 2059 | Sp260/1 (1560), 2 trains |
| S21 (l21) | Skalice nad Svitavou – Boskovice | 60 | 1 h | 1 | Os 14766 / 14767 | Os262/2 (765), empty placeholder |

The card id l2h stays with Os260/1 (now the S2 circuit); l2s (S2 Sokolnice) is gone and l2x is new: `kraj/sheets/blanensko.json` lists
`["@blanensko_rail", "l2s", {}]` and needs `l2x` instead.

Built cards of other sheets that stop in the okres (they stay where they are): R19 (long distance r19, on Svitavsko), 260 Os (l260os) and
260 Sp (l260sp, Česká Třebová – Letovice; Sp260/2 in the save), both on Svitavsko and untouched. No card moves here (the plan lists none).

#### Redesign of 19 Dec 2026 (owner's decisions, from the vagonweb 2027 unit rounds)
A proposal and an independent review (session files of 19 Dec 2026, not kept) rest on vagonweb řazení 2027 (planned unit rounds, entered
18 Dec 2026), read in the owner's Chrome, checked link by link against JR2027.
- **S2 is one circuit**, as every JMK 530 unit runs all four ends: Holubice → Skalice (4725 → 4728, 4727 → 4732, 4731 → 4736 …), Skalice →
  Sokolnice (4720 → 4729, 4724 → 4733, 4728 → 4737 …), Sokolnice → Letovice (4011 → 4730, 4729 → 4734 …), Letovice → Holubice (via the Sp or
  a 1 h 55 wait). No empty run Skalice ⇄ Letovice exists. 8 trains, every 60, 8-h round. The owner confirmed Skalice can turn a train. All
  four ends are stop type Terminal (rule B: the offsets give a 300-min circuit against 8 × 60, so the 55- and 46-min stands hold).
- **Sp Letovice stays its own line** with 2 trains (the real units swap with S2 at Letovice: Sp 2052 → 4735, 4726 → Sp 2057; a 20-h line copying
  that needs the same 10 trains: not taken).
- **S2 Rájec** vehicles JMK 550 → JMK 530 (the two afternoon shuttles are JMK 530; the save's 550 set splits into the two 550 + 551 units of the coupled lines).
- **Double unit (owner's 11 Dec rule):** a JMK 550 rides with 4731 Letovice 13:57 → Holubice and back on 4736 to Brno hl. n., then runs 14714
  Brno 16:49 → Rájec 17:27 (stays the night there; it came on as service train 4090, not in CIS). Modelled as S2 JMK 550.
  Engine facts (simutrans-122.0 `simconvoi.cc` `expects_partner`, `documentation/fork-features/coupling.md`): the line without "Couple with"
  (primary) waits for a partner at every visit of that stop with the same next stop, and a primary that leaves alone hands the joining line a
  missed slot that its next train arriving within half a gap takes (leaves at once). With S2 as the primary every hourly S2 train would wait
  for a once-a-day 550. So the roles are reversed: S2 carries "Couple with S2 JMK 550, wait up to 1 min" at Letovice (its trains wait 1 min in
  the other hours, no missed slots arise on the joining side), and the 550 line is the primary (leads the pair). The 550 line lists the S2
  stops and S2 timing points Letovice → Holubice → Brno hl. n. (the joined train follows the primary's timetable), parts at Brno hl. n. by going
  to the sidings (`Brno hlavní nádraží - odstavné stání`, as Os260/3 and Sp260/1), and closes its round with a made-up stand at Rájec and an
  empty run Rájec 21:20 → Letovice 21:45. Every 480 (the longest interval allowed): ghost runs at 5:57 / 21:57 and 0:49 / 8:49, labelled.
- **Ghost slots named on the S2 card:** Sokolnice 13:40 (4726 starts at Brno 13:59), Skalice 18:40 / 19:40 to Sokolnice (4749, 4753 end at
  Brno), Holubice 12:54 (4720 / 4724 start at Křenovice). Sp Letovice: Letovice 13:31 / 19:31, Brno 19:49.
- **The extra pair** 14708 / 14713 (Brno 14:49 – Rájec 15:27 – 15:36 – Brno 16:10, another JMK 550 from and to S3 trains, once a day): named
  on S2 Rájec and under Not modelled.

#### The save, per card (not on any sheet: treated as built; change list on each card)
- **S2, Os260/1 + Os260/2 (hand-written list):** keep Os260/1; Holubice 53 → 54, Brno towards Skalice 30 → 29; Skalice (entry 18) all off →
  Terminal, every 60 offset 40; insert Os260/2's stops (Doubravice … Brno hl. n. 35, waypoint 4561,3369, Brno-Chrlice, Sokolnice Terminal 40,
  Brno-Chrlice, Brno hl. n. 59, … Skalice 51, Svitávka, Zboněk, Letovice zastávka) with Babice both ways; Letovice only load → Terminal, 57 stays,
  Couple with S2 JMK 550 wait 1; delete Os260/2, move its 4 trains, add 1 JMK 530 (8).
- **S2 JMK 550:** new line, one of the two JMK 550 from Os260/3.
- **S2 Rájec, Os260/3:** Brno hl. n. offset 80, also at 100 → offset 17, also at 73; Rájec-Jestřebí 53, also 113 → 11, also 71; your sidings entry
  (8 min before) 72, also 92 → 9, also 65; Brno-Židenice towards Brno offset 42, also at 102; vehicles: the 550 + 551 + 550 + 551 set out (split into two 550 + 551 units for the coupled lines), one JMK 530 set in.
- **Sp Letovice, Sp260/1:** Brno L:49 and Letovice L:31 unchanged, sidings 40 unchanged; set Adamov towards Brno 63 and Brno-Židenice 74.
  Sp260/2 (Svitavsko's 260 Sp) stays as it is.
- **S21:** use the empty placeholder Os262/2 [S21] Skalice – Boskovice; delete Os262/1 [S21] Skalice – Velké Opatovice (no workday trains there).
- save_check compares only timed values, station sets and train counts, so the S2 lists (stop types, stop order, couplings) are written by hand
  (`STATE[...]['manual']`).

#### Design
- **S2:** Letovice :57 → Brno :59/:06 → Holubice :40, out :54 → Brno :26/:29 → Skalice :19, out :40 (:35 even hours, 9 min at Blansko) → Brno
  :29/:35 → Sokolnice :54, out :40 → Brno :55/:59 → Letovice :02. Timed: the four Terminal ends, Skalice towards Brno :13, Brno :06, :29, :35, :59,
  Skalice towards Letovice :51. Coupling entry: Letovice. Rule B active (hidden intervals 3).
- **S2 JMK 550:** Letovice 13:57 (only load) → … → Holubice 15:54 (Terminal) → Brno hl. n. 16:26 (all off) → sidings 16:41 → Brno 16:49 → Blansko
  17:18 → Rájec 17:27 (all off), 21:20 empty → Letovice 21:45. 1 unit.
- **S2 Rájec:** real afternoon trains Brno 14:13, 15:17, 16:13, 17:17, 18:13 and Rájec 15:11, 16:11, 17:11, 18:11. Every 120 with Also at (Brno
  S:13 / L:17, Rájec L:11 / S:11), 2 trains. Brno-Židenice timed towards Brno (:42).
- **Sp Letovice:** Brno L:49 → Letovice S:31, back L:31 → Brno S:18; Adamov (5 min) and Brno-Židenice timed towards Brno. 1 h at Letovice.
- **S21:** Skalice :27 (real :25 in even hours), Boskovice :01. One unit (ČD 842), 27 min at Boskovice.
- Tracks: see below. Letovice, Holubice and Brno hl. n. must hold the coupled pair.

#### Tracks (19 Dec 2026, from the save export of 6 Dec 2026, `simutrans-map/tools/corridor/czr.json` stops[].platforms; lengths in tiles)
Vehicles: an S2 set is 4 cars (530 + 533 + 532 + 531, 13 length units each, 52 = 3¼ tiles); a JMK 550 unit is 2 cars (550 + 551, 1⅝ tiles);
S2 + 550 coupled = 6 cars, 78 units ≈ 4.9 tiles. The redesigned lines move to free tracks; built lines of other sheets keep theirs. Nothing to build.
- **Letovice:** tracks 1 – 6 (10, 10, 10, 10, 6, 6). 3: R19 to Brno (even :22), 4: R19 to Praha (odd :36), 5: Sp260/1, 6: S22. S2 terminus
  (:02 – :57) and S2 JMK 550 (in at :45) on **track 2** (free, next to 3): "track 3 → 2".
- **Skalice nad Svitavou:** main group tracks 1 (10, towards Brno), 2 (10, towards Letovice), 3 (6), 4 (10), 5 (8); a second group on the north side
  with tracks 1 – 3 (6, 6, 9). All through tracks. S2 terminus (:19 – :40) on **track 3** (beside track 1, on which it leaves for Brno; the set
  needs 4 of its 6 tiles): "track 2 → 3". S21 (:08 – :27, the one-car ČD 842) on a free one: 4, 5 or the second group, whichever the Boskovice
  branch joins.
- **Rájec-Jestřebí:** tracks 1 (5, S2 Rájec turns), 2 (5) and 3 (7) (S2 stops; R19 and Sp Letovice pass on the main line), 4 and 5 (10, free).
  S2 JMK 550 stands 17:27 – 21:20 (and the repeats) on **track 5**, the outer one.
- **Brno hlavní nádraží - odstavné stání:** tracks 1 and 2 (4 tiles each). Sp260/1 and Os260/3 use 1; S2 JMK 550 (16:33 – 16:41, while the Sp stands
  there 16:21 – 17:40) uses **track 2**.
- **Holubice:** tracks 1 – 4 (7, 8, 8, 7); S2 on track 1 (the pair fits). **Sokolnice-Telnice:** S2 terminus on track 1 (7, as Os260/2), through
  trains on 3 and 4.
- **Vehicles in the save (6 Dec):** S2 7 × 4-car JMK 530 → 8; Os260/3 one 550 + 551 + 550 + 551 set and one 530 set: the 550 set splits into its two
  550 + 551 units (S2 JMK 550, S3 JMK 550 on Brno-venkov) and one more 530 set goes in.

#### Through vehicles, splits and joins
1. **S2 + JMK 550 (Letovice → Holubice → Brno): modelled** (above).
2. **Letovice, Sp both ways: not through** to Česká Třebová (JMK 530 here, ČD 362 + Bdmtee on 260 Sp; cross-platform change). Two lines.
3. **Letovice, Sp ⇄ S2 unit swaps:** real (vagonweb), not modelled (Sp keeps its own 2 trains).
4. **Skalice nad Svitavou 22:06 / 22:10:** S21 14779 and S2 4759: once, at night; listed. Letovice 15:02 / 15:04 (4726 → 260 Os 4788): not modelled.

#### Inventory: 187 workday trains stop in okres Blansko
On this part's cards 97 (S2 34, S2 JMK 550 1, S2 Rájec 17, Sp Letovice 7, S21 38); built cards elsewhere 37 (R19 18, 260 Os 12, 260 Sp 7);
elsewhere 7 (260 short and single trains, Svitavsko's Not modelled list); not modelled 46 (S2 outside the afternoon patterns 41; single
long-distance trains Ex3 52, 578, 579, RegioJet 1040, 1053).

#### Border trains
- S2 runs into okres Brno-venkov, Brno and okres Vyškov (Holubice, Vyškov): all on this sheet by the plan (service 6002).

#### Checks (RAIL_YEAR=2027, 19 Dec 2026)
- `check_track.py jr27_blanensko`: 83 game runs 12 – 21 h, 0 flags.
- `check_followers.py jr27_blanensko`: Brno hl. n. towards Skalice (:29) has Sp 1768 – 1772 4 min behind, towards Letovice (:59) R8 4 min behind
  (other track out of Brno). Your timing points.
- `jr27_audit.py`: S2 JOINs at the four ends are the vagonweb links; S2 JMK 550 SPLIT / THIN / synthetic legs by design.
- Schedule entries: S2 about 70 + waypoints, S2 JMK 550 about 40; all under 256.

#### Works
Not checked (no browser here). To check: ČD notices for 260 (Brno – Česká Třebová), 262 (Skalice – Boskovice).

#### Change lists against the save of 28 Dec 2026 (no typed value of a card changed)
- **What the owner did after 2 December** (the exports of 22 and 28 Dec are the same for these four lines): Os260/1's three JMK 530 sets are gone from the save, its times and stops are untouched; Os260/3 got a third departure every 2 h
  (Brno hl. n. 19, Rájec-Jestřebí 8, sidings 12), the minutes of the 2026 trains Brno 15:19 / 17:19 and Rájec 15:08 / 17:08. Os260/2 (4 trains) and Sp260/1 (2) as before.
- **S2:** list by the game's entry numbers now (it counted from 0), from the last entry to the first, on Os260/1 while Os260/2 runs on; trains 0 → 8, four of them new or the three taken off.
- **S2 Rájec:** the list names the third departure as a difference and leaves it to the owner. In the game a round takes about 1 h 30 min (learned running times 37 min Brno – Blansko město, 38 back), so two trains cannot make three departures in 2 h.
- Tried word for word: `registers/JMK/2026-12-28/try_changes_s2.py`.

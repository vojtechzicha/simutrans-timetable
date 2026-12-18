### JR2027: Blanensko · Boskovicko trains (jr27_blanensko.py, 18 Dec 2026)

Sheet Blanensko · Boskovicko, okres Blansko (Jihomoravský kraj). JR2027 (copy of 2 Dec 2026), Mon–Fri 11–15 Jan 2027. Save export of 2 Dec 2026.
Built like Svitavsko. Part JSON: `RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/blanensko_rail.json python3 jr27_blanensko.py`. Not registered
in `jr27_parts/`. `--inventory` prints every train of the okres with its decision. Line names: CIS service 60NN = IDS JMK line S NN, as the
save labels its JMK lines.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| S2 Holubice (l2h) | Holubice – Brno – Skalice nad Svitavou; empty to Letovice; Letovice – Brno – Holubice | 60 | 4 h | 4 | Os 4744, 4747 | Os260/1 (1559), 3 trains |
| S2 Sokolnice (l2s) | Sokolnice-Telnice – Brno – Letovice; empty to Skalice; Skalice – Brno – Sokolnice | 60 | 4 h | 4 | Os 4738, 4737 | Os260/2 (673), 4 trains |
| S2 Rájec (l2r) | Brno hl. n. – Blansko – Rájec-Jestřebí | 120 + Also at | 2 h | 2 | Os 14712 / 14717 | Os260/3 (1523), 2 trains |
| Sp Letovice (l2sp) | Brno hl. n. – Blansko – Skalice nad Svitavou – Letovice | 120 | 4 h | 2 | Sp 2054 / 2059 | Sp260/1 (1560), 2 trains |
| S21 (l21) | Skalice nad Svitavou – Boskovice | 60 | 1 h | 1 | Os 14766 / 14767 | not built |

Built cards of other sheets that stop in the okres (they stay where they are): R19 (long distance r19, on Svitavsko), 260 Os (l260os) and
260 Sp (l260sp, Česká Třebová – Letovice; Sp260/2 in the save), both on Svitavsko and untouched. No card moves here (the plan lists none).

#### The save, per card (not on any sheet: treated as built; change list on each card)
- **S2 Holubice, Os260/1:** Holubice offset 53 → 54; Brno hl. n. towards Skalice 30 → 29; trains 3 → 4. Same structure as the save: Holubice → Skalice
  (all off), empty to Letovice, Letovice (only load) → Holubice.
- **S2 Sokolnice, Os260/2:** add Babice nad Svitavou (request stop of the real trains); Brno hl. n. towards Letovice 58 → 0. Trains 4 = 4.
- **S2 Rájec, Os260/3:** Brno hl. n. offset 80, also at 100 → offset 17, also at 73; Rájec-Jestřebí 53, also 113 → 11, also 71; your sidings entry
  (Brno hlavní nádraží - odstavné stání, 8 min before) 72, also 92 → 9, also 65. Trains 2 = 2.
- **Sp Letovice, Sp260/1:** Brno L:49 (49) and Letovice L:31 (31) unchanged, sidings 40 unchanged; set Adamov towards Brno 63 (real 5-min stay :58 – :03)
  and Brno-Židenice towards Brno 74 (stop before Brno hl. n.). Trains 2 = 2. Sp260/2 (Svitavsko's 260 Sp) stays as it is.
- **S2 Rájec** also gets Brno-Židenice towards Brno, offset 42, also at 102 (real :42; the 16:11 from Rájec leaves 16:40).
- **S21:** no save line calls at Boskovice: the card says to build it.

#### Design
- **S2 (Letovice / Skalice – Brno – Holubice / Sokolnice):** every afternoon hour the real trains run Letovice :57 → Brno :59/:06 → Holubice :40,
  Holubice :54 → Brno :26/:29 → Skalice :19, Skalice :40 (:35 even hours) → Brno :29/:35 → Sokolnice :54, Sokolnice :40 → Brno :55/:00 → Letovice :02.
  Each terminus is left in one direction only, so the real units go round all four: Letovice → Holubice → Skalice → Sokolnice → Letovice, 8 h, 8 units.
  The save already runs the same trips as two lines with empty runs Skalice ⇄ Letovice (11 min, the S2 running time), also 8 trains. A tie, so the
  game's structure stays (owner, 18 Dec 2026: "if it is a toss up, keep the existing state"). To check: one circuit line with no empty runs, the same 8 trains.
  The empty runs leave untimed (as in the save): Skalice and Letovice are added to the builder's untimed set in this process only.
  Brno hl. n. is timed both ways on both lines (your timing points or stays of 5 – 7 min); Skalice towards Brno (5 min) and towards Letovice (6 min).
- **S2 Rájec:** real afternoon trains Brno 14:13, 15:17, 16:13, 17:17, 18:13 (+ 14:49, 16:49) and Rájec 15:11, 16:11, 17:11, 18:11 (+ 15:36). Every 120
  with Also at (Brno S:13 / L:17, Rájec L:11 / S:11), 2 trains, as the save (every 120 with Also at, 2 trains). The extras have no slot. Brno-Židenice timed towards Brno (:42, Also at for both trains; the 16:11 really leaves it 16:40).
- **Sp Letovice:** Brno L:49 → Letovice S:31, back L:31 → Brno S:18; Adamov (5 min) and Brno-Židenice timed towards Brno. 1 h at Letovice.
- **Approximate slots:** S2 Rájec Brno 13:17 and Rájec 13:11, 14:11 have no real train (labelled on the card).
- **S21:** Skalice :27 (real :25 in even hours: 2 min approximate), Boskovice :01. One unit, 27 min at Boskovice.

#### Through vehicles, splits and joins (scan of JR2027: a train ending where another starts 0 – 4 min later; service changes inside a train)
1. **Letovice, Sp both ways: not through.** Sp 2052 / 2054 / 2056 arrive :31 and Sp 1752 / 1754 / 1756 leave :33 for Česká Třebová; Sp 1757 / 1759 arrive
   :29 and Sp 2057 / 2059 leave :31 for Brno. vagonweb (review of 18 Dec) shows a JMK 530 unit Brno – Letovice and a ČD 362 with two Bdmtee coaches
   onwards, and JR2027 keeps the same cross-platform pairs: a change of train. Two lines, as the save (Sp260/1 here, Sp260/2 = Svitavsko's 260 Sp).
2. **S2 at Skalice / Letovice:** the unit chain above (Holubice → Skalice :19 → Sokolnice :40, Sokolnice → Letovice :02 → Holubice :57): real turns of
   16 – 55 min, inferred from the timetable; kept as the save's two lines (tie).
3. **Skalice nad Svitavou 22:06 / 22:10:** S21 14779 from Boskovice and S2 4759 to Brno: once, at night; listed.
4. Letovice 15:02 / 15:04 (S2 4726 → 260 Os 4788), 4:52 / 4:56, 6:29 / 6:31: single morning and evening links, not modelled.
No service changes inside a train other than the Sp numbers above. CIS JŘ has no coupling notes.

#### Inventory: 187 workday trains stop in okres Blansko
On this part's cards 97 (S2 Holubice 20, S2 Sokolnice 14, S2 Rájec 18, Sp Letovice 7, S21 38); built cards elsewhere 37 (R19 18, 260 Os 12, 260 Sp 7);
elsewhere 7 (260 short and single trains, Svitavsko's Not modelled list); not modelled 46 (S2 outside the afternoon patterns 41; single long-distance
trains Ex3 52, 578, 579, RegioJet 1040, 1053). The S2 Vyškov trains (4000, 4017, 4702, 4755) and the morning S2 runs are on the S2 Not modelled list.

#### Border trains
- S2 runs into okres Brno-venkov, Brno and okres Vyškov (Holubice, Vyškov): all on this sheet by the plan (service 6002).

#### Checks (RAIL_YEAR=2027)
- `check_track.py jr27_blanensko`: 80 game runs 12 – 21 h, 0 flags.
- `check_followers.py jr27_blanensko`: Brno hl. n. towards Skalice (:29) has Sp 1768 – 1772 4 min behind, towards Letovice (:00) R8 3 min behind (other track
  out of Brno); Svitavy (:00) RJ 8 min behind. Your timing points.
- `jr27_audit.py`: synthetic empty legs (S2), RUNON 4755 (Letovice – Vyškov).
- Schedule entries: at most 41 a line (S2 Holubice), under 256.

#### Works
Not checked (no browser here). To check: ČD notices for 260 (Brno – Česká Třebová), 262 (Skalice – Boskovice).

#### Vehicles to look up (vagonweb)
S2: Os 4744, 4747, 4738, 4737 (and whether the units go round Letovice – Holubice – Skalice – Sokolnice); S2 Rájec Os 14712 / 14717; S21 Os 14766 / 14767.
Sp 2054 / 2059: JMK 530 (read in the review).

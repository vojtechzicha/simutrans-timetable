### JR2027: Brno-venkov trains (jr27_brnensko.py, 18 Dec 2026; review fixes the same evening)

Sheet Brno-venkov, okres Brno-venkov plus the Brno city stations (the two Brno city sheets have no trains). JR2027 (copy of 2 Dec 2026), Mon–Fri
11–15 Jan 2027. Save export of 2 Dec 2026. Built like Svitavsko. Part JSON:
`RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/brnensko_rail.json python3 jr27_brnensko.py`. Not registered in `jr27_parts/`.
Line names: CIS service 60NN = IDS JMK line S NN, as the save labels its JMK lines.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| S3 Křižanov (l3k) | Křižanov – Tišnov – Brno – Hustopeče u Brna | 60 | 4 h | 4 | Os 4617 / 4620 | Os251/1 (702), timetable, 0 trains |
| S3 Hustopeče (l3h) | Tišnov – Brno – Hustopeče u Brna | 60 | 4 h | 4 | Os 4651 / 4652 | Os251/4 (2453), timetable, 0 trains |
| S3 Židlochovice (l3z) | Tišnov – Brno – Židlochovice | 30 | 3 h | 6 | Os 4943 / 4944 | Os251/3 (704), timetable, 0 trains |
| S4 (l4) | Brno hl. n. – Zastávka u Brna (:15) | 60 | 2 h | 2 | Os 4820 / 4821 | part: placeholders to Troubsko |
| S4 Omice (l4o) | Brno hl. n. – Zastávka u Brna, all stops (:33) | 60 | 2 h | 2 | Os 4850 / 4853 | part |
| S4 Sp (l4s) | Brno hl. n. – Zastávka u Brna (:48) | 60 | 2 h | 2 | Sp 3290 / 3293 | part |
| S41 (l41) | Brno hl. n. – Moravské Bránice – Moravský Krumlov – Bohutice | 60 | 3 h | 3 | Os 4442 / 4443 | part: placeholders to Střelice dolní |
| S41 Ivančice (l41i) | Brno – Moravské Bránice coupled with S41, then Ivančice | 60 | 3 h | 3 | Os 4442 + 14436 … 14439 + 4443 | not built |
| S41 Hrušovany (l41h) | Brno hl. n. – Moravský Krumlov – Miroslav – Hrušovany nad Jevišovkou-Šanov | 120 | 4 h | 2 | Sp 1644 / 1643 (moved) | part |
| S31 (l31) | Tišnov – Žďár nad Sázavou – Tišnov – Nedvědice – Tišnov | 120 | 6 h | 3 | Os 14912, 14913, 14946, 14947 | not built |

31 vehicles. **Moving here as they are, not built** (Trains long distance; plan.json): Ex3 Budapest (ld-ex3-budapest), Ex3 Wien (ld-ex3-wien),
RJ Budapest (rj-budapest), RJ Bratislava (rj-bratislava). **Plan correction:** LE (le-bratislava, built) stops in the kraj only at Břeclav and Hodonín:
it moves to Břeclavsko · Hodonínsko, not here. Built cards of other sheets that stop here and stay there: R9, R9 Havlíčkův Brod (Havlíčkobrodsko), R19 (Svitavsko).

#### The save, per card (not on any sheet: treated as built; the change list is on each card)
- **S3 Křižanov, Os251/1:** every 120 → every 60 at every timed entry: Křižanov 0, Tišnov 29, Brno towards Hustopeče 69 → 9, Hustopeče 4, Brno towards
  Křižanov 53 → 52, Tišnov towards Křižanov 90 → 30; set Hrušovany u Brna 30 / 32; remove the stop Brno-Horní Heršpice towards Křižanov (save entry 35:
  no real train stops there that way); trains 0 → 4. **Delete Os251/2** [S3] Tišnov – Hustopeče: its Tišnov L:29 trains now run from Křižanov hourly.
- **S3 Hustopeče, Os251/4:** add Popice and Pouzdřany (towards Tišnov only); Hustopeče 41 → 38; trains 0 → 4.
- **S3 Židlochovice, Os251/3:** Tišnov 29 → 14, Brno towards Židlochovice 9 → 25; trains 0 → 6.
- **Delete** the empty placeholders Os240/1, Os240/2 (S4 card), Os244/1, Os244/2, Os244/3 (S41 card), Os256/1, Os256/2 (S31 card).
- Each card of S4, S41, S41 Ivančice, S41 Hrušovany and S31 lists the stations no save line calls at yet (Zastávka u Brna, Moravské Bránice, Ivančice,
  Moravský Krumlov, Hrušovany nad Jevišovkou-Šanov, Nedvědice, Bystřice … ): they need building. No Built part for S4 / S41: it would stand at
  Troubsko or Střelice dolní, halts on the main line.
- The save spells Židlochovice "Židlichovice" and Vlkov-Osová "Vlkov u Tišnova": mended in memory for the check.

#### Design
- **S3:** four trains an hour Tišnov – Brno in the afternoon peak (Židlochovice :14 / :44, Křižanov :29, Hustopeče :59). Brno hl. n. timed on all three
  (your timing points). At Tišnov the data shows a train arriving and another leaving the same minute (:59 / :59, :14 / :14): not one unit turning in
  0 min, so the lines are sized with a real turn (S3 Hustopeče 4 min, S3 Židlochovice 6 min): 1 h and 30 min at Tišnov.
  S3 Křižanov waits 4 min at Hrušovany u Brna (double track) while the Ex3 trains (EC 281, rj 255) overtake. Approximate: Křižanov 13:00 (no real
  train); S3 Židlochovice leaves Brno at :25 / :55 against the real :27 – :28 / :55.
- **S4:** three trains an hour (Os :15, Os :33 all stops incl. Omice, Sp :48). Each card lists only its own trains (S4 Omice: the trains that stop at
  Omice). Brno-Horní Heršpice timed towards Brno on all three.
- **S41 + S41 Ivančice (split / join at Moravské Bránice):** the 28 Sep IDS JMK GTFS has Brno 13:55 – 18:55 → Ivančice :41 as through trips, and JR2027
  has the Brno train dividing at Moravské Bránice (S41 on at :29 to Bohutice, the Ivančice part at :31) and joining the other way (Ivančice :16 → :26,
  S41 in :28, both out :31). Modelled with the Coupling rules: S41 leads; S41 Ivančice carries "Couple with S41, wait up to 10 min" at Brno hl. n. and
  "wait up to 5 min" at Moravské Bránice towards Brno, both lines every 60, the same stops Brno – Moravské Bránice. Between, each Ivančice unit runs
  Ivančice :46 – Moravské Bránice :55 – :01 – Ivančice :11 – :16 (the real half-hourly trains 13:46 – 16:46 and 14:01 – 18:01; Ivančice 17:46 and Moravské
  Bránice 13:01, 19:01, Ivančice 12:46, 18:46 have no real train: labelled approximate). 3 + 3 trains.
  S41 Bohutice towards Brno is typed every 120, offset 7, also at 59: the real trains leave at :07 in odd hours (13:07 … 19:07) and at 15:59, 17:59, which
  wait 9 min at Moravský Krumlov to cross S41 Hrušovany (16:10, 18:10); Moravský Krumlov every 60 at :17 (13:59 has no real train). S41 and S41 Ivančice
  both time Brno-Horní Heršpice towards Brno (:00), so rule A cannot let a late Ivančice unit take the :55 slot early, and both leave Střelice at :13
  (real :12) going out, so that S41 Hrušovany towards Brno (passing Střelice :12, odd hours) is through first: the crossing of the real morning trains.
- **S41 Hrušovany (outstation line, Step 8):** the only trains for Miroslav – Dolenice – Břežany – Pravice – Hrušovany. Out: Brno L:29 (real 15:29, 17:29;
  Os 19:55 in the 19:29 slot). Back: the real trains run only 4:11 – 7:13, so the line runs them every 2 h at the inbound rate on Sp 1643's running times,
  9 min earlier to Moravský Krumlov (cross S41, 3 min), 7 min earlier to Moravské Bránice (8 min wait to cross the Sp going out), real minutes from there
  (Střelice :12, crossing S41 going out, which leaves at :13; Brno :27). Largest deviation 9 min, on the card. check_track: 0 flags.
- **S31:** Tišnov :33 hourly, Žďár in odd hours, Nedvědice in even hours, as **one line** (3 trains): the train back from Žďár (S:25) goes on to
  Nedvědice (S:33) and the one back from Nedvědice (L:25) to Žďár (L:33). Joined because Tišnov has 4 tracks in the save (platforms 1 – 4 in the save
  entries) and with the real turns up to 5 trains are there at :28 – :30 (S3 Hustopeče 60 min and S3 Židlochovice 30 min standing, S31, S3 Křižanov both
  ways); apart, two S31 trains would stand 68 min each (6). vagonweb 2026: every S31 train is a ČD 847 unit; which unit runs which trip is not published. JR2027 afternoon turns: Os 14913 → 14946, Os 14945 → 14914. The S3 Hustopeče and S3
  Židlochovice cards say: build a 5th track at Tišnov, or shorten the stands if vagonweb shows the S3 units swapping lines there.

#### Through vehicles, splits and joins
1. **Moravské Bránice, S41 + Ivančice: modelled** (above). vagonweb: Os 4442 + 14436 out, Os 14435 + 4441 back.
2. **Tišnov, S31 (switching, joined for the track count):** the train from Žďár arrives S:25 and the Nedvědice train leaves S:33; the Nedvědice train is
   back L:25 and the Žďár train leaves L:33. One line, 6-h round, 3 trains instead of 4; all ČD 847 (vagonweb 2026), unit order not published.
3. **Zastávka u Brna, S4 (switching, not joined):** Os 4818 arrives :42 → Sp 3291 leaves :45; Sp 3286 arrives :11 → Os 4819 leaves :14. Joined 2 trains
   instead of 4; kept apart until vagonweb (on both cards).
4. **Tišnov, S3:** arrivals and departures in the same minute are different trains (above); 4930 → 4649 at 14:59 switches once, listed.
5. Brno hl. n.: 0 – 4 min pairs between different lines are coincidences of different carriers and units.

#### Inventory: 718 workday trains stop in okres Brno-venkov or at a Brno city station
On this part's cards 292 (S3 95, S4 72, S41 29, S41 Ivančice 57, S41 Hrušovany 7, S31 32); moving here 43 (Ex3 27, RJ 16); built cards elsewhere 40
(R9 22, R19 18); elsewhere 286 (S2 101, S6 / R56 56, R8 31, R11 16, R12 16, R13 24, Třebíčsko lines 37, S51 / Sp 6013 4, Os 4481 1); not modelled 57
(S3 outside the afternoon patterns 27, S41 Sp Krumlov, Miroslav and Rakšice trains 11, S31 2, single long-distance trains 17).

#### Border trains
- S3 Křižanov: Křižanov – Dolní Loučky in okres Žďár nad Sázavou (Kraj Vysočina; paused jr27_zdarsko.py expects it here).
- S31 Žďár: Věžná – Žďár nad Sázavou in okres Žďár (11 of 17 stops); Žďársko's 256 runs Žďár – Nové Město in the other hours.
- S41 Hrušovany ends in okres Znojmo (Hrušovany nad Jevišovkou-Šanov, also on S8).
- Třebíčsko (paused): Zastávka u Brna – Náměšť – Třebíč – Jihlava (6042, 6054) meets S4 at Zastávka u Brna.

#### Plan corrections
- LE (le-bratislava): to Břeclavsko · Hodonínsko. Os 4481 (keyed to Znojemsko): an S41 short train, listed here.

#### Checks (RAIL_YEAR=2027)
- `check_track.py jr27_brnensko`: 224 game runs 12 – 21 h, 0 flags (S41 Hrušovany crosses S41 at Moravský Krumlov and its own Sp at Moravské Bránice).
- `check_followers.py jr27_brnensko`: at your Brno hl. n. timing points R / RJ / Sp 3 – 4 min behind (other tracks at Brno hl. n.).
- `jr27_audit.py`: S41 Ivančice's coupled legs Brno ⇄ Moravské Bránice show as SPLIT / THIN (cut legs, by design); the synthetic S41 Hrušovany leg.
- Same stop and minute: Brno hl. n. :55 (S3 Židlochovice and S41, other directions). Schedule entries: at most 51 a line (S3 Křižanov).

#### Works
Not checked (no browser here). To check: ČD / IDS JMK notices for 250, 251, 240, 244, 255.

#### Vehicles to look up (vagonweb)
S3 Os 4617 / 4620, 4651 / 4652, 4943 / 4944; S4 Os 4820 / 4821, 4850 / 4853, Sp 3290 / 3293 (and 4818 → 3291, 3286 → 4819); S41 Os 4442 + 14436,
14435 + 4441; S41 Hrušovany Sp 1644 / 1643; S31: ČD 847 on all trains (vagonweb 2026); unit order at Tišnov (Os 14913 → 14946, 14945 → 14914) not published.

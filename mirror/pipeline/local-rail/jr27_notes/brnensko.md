### JR2027: Brno-venkov trains (jr27_brnensko.py, 18 Dec 2026; review fixes the same evening; S3 and S4 redesigned 19 Dec 2026)

Sheet Brno-venkov, okres Brno-venkov plus the Brno city stations (the two Brno city sheets have no trains). JR2027 (copy of 2 Dec 2026), Mon–Fri
11–15 Jan 2027. Save export of 2 Dec 2026. Built like Svitavsko. Part JSON:
`RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/brnensko_rail.json python3 jr27_brnensko.py`. Not registered in `jr27_parts/`.
Line names: CIS service 60NN = IDS JMK line S NN, as the save labels its JMK lines.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| S3 Křižanov (l3k) | Křižanov – Tišnov – Brno – Hustopeče u Brna | 60 | 4 h | 4 | Os 4617 / 4618 | Os251/1 (702), timetable, 0 trains |
| S3 JMK 550 (l3x) | Hrušovany u Brna – Hustopeče, coupled with S3 Křižanov to Tišnov, empty back | 480 | 8 h | 1 | Os 14631, 4618 (2nd unit) | new line |
| S3 Hustopeče + Židlochovice (l3h) | Tišnov – Brno – Hustopeče – Brno – Tišnov – Brno – Židlochovice – Brno – Tišnov | 60 | 6 h | 6 | Os 4651, 4652, 4943, 4942 | Os251/4 (2453), timetable, 0 trains |
| S3 Židlochovice (l3z) | Tišnov – Brno – Židlochovice | 60 | 3 h | 3 | Os 4945 / 4944 | Os251/3 (704), timetable, 0 trains |
| S4 Sp (l4s) | Brno hl. n. – Zastávka u Brna: Sp :48 / :45, Os :15 / :52 | 60 | 3 h | 3 | Sp 3290, 3295, Os 4824, 4857 | part: placeholders to Troubsko |
| S4 (l4) | Brno hl. n. – Zastávka u Brna: Os :33 (all stops) / :14 | 60 | 2 h | 2 | Os 4850 / 4821 | part |
| S41 (l41) | Brno hl. n. – Moravské Bránice – Moravský Krumlov – Bohutice | 60 | 3 h | 3 | Os 4442 / 4443 | part: placeholders to Střelice dolní |
| S41 Ivančice (l41i) | Brno – Moravské Bránice coupled with S41, then Ivančice | 60 | 3 h | 3 | Os 4442 + 14436 … 14439 + 4443 | not built |
| S41 Hrušovany (l41h) | Brno hl. n. – Moravský Krumlov – Miroslav – Hrušovany nad Jevišovkou-Šanov | 120 | 4 h | 2 | Sp 1644 / 1643 (moved) | part; placeholder Sp244/1 |
| S31 (l31) | Tišnov – Žďár nad Sázavou – Tišnov – Nedvědice – Tišnov | 120 | 6 h | 3 | Os 14912, 14913, 14946, 14947 | not built |

30 vehicles (S3 14, S4 5, S41 8, S31 3). Card ids: l3h stays with Os251/4 (now the circuit), l3z with Os251/3; l4o (S4 Omice) is gone and l3x is
new: `kraj/sheets/brnensko.json` lists `["@brnensko_rail", "l4o", {}]` and needs `l3x` (after l3k) instead.
**Moving here as they are, not built** (Trains long distance; plan.json): Ex3 Budapest, Ex3 Wien, RJ Budapest, RJ Bratislava. **Plan correction:**
LE (le-bratislava, built) goes to Břeclavsko · Hodonínsko. Built cards of other sheets that stop here and stay there: R9, R9 Havlíčkův Brod
(Havlíčkobrodsko), R19 (Svitavsko).

#### Redesign of 19 Dec 2026 (owner's decisions, from the vagonweb 2027 unit rounds)
A proposal and an independent review (session files of 19 Dec 2026, not kept) rest on vagonweb řazení 2027 (planned unit rounds), read in the
owner's Chrome and checked link by link against JR2027.
- **S3 at Tišnov:** the Hustopeče and Židlochovice units mix (Židlochovice in :44 → Hustopeče out :59: 4934 → 4651, 4938 → 4653, 4942 → 4655;
  Hustopeče in :59 → Židlochovice out :14: 4648 → 4943, 4650 → 4947; Židlochovice in :14 → out :44: 4932 → 4941 …). So: one circuit Tišnov →
  Hustopeče → Tišnov → Židlochovice → Tišnov (6 trains) plus the hourly Tišnov – Židlochovice line (3 trains). Two numbers in one vagonweb field
  are date variants (summer holidays), not double units. Tišnov now has at most four trains at once (:28 – :30: S3 Židlochovice, S31, S3
  Křižanov both ways; R9 is there :05 – :08 and :48 – :50): the "fifth track at Tišnov" is gone.
- **S3 Křižanov** stays at 4 trains with the 2-min turn at Křižanov. In reality the units stand 62 min there (4616 → 4619, 4618 → 4621): 5 units,
  but that stand cannot be typed reliably (review); the card says so. Rep in-train now 4618 (Brno :53, as 4 of the 5 afternoon trains; was 4620, :52).
- **Double unit (owner's 11 Dec rule):** a JMK 550 runs 14631 Hrušovany u Brna 13:03 → Hustopeče 13:22 and rides coupled with 4618 (14:04) to
  Tišnov (15:29). Next it runs 4630 Tišnov 4:30 → Křižanov the next morning (vagonweb: Mon–Thu; 4630 itself runs every workday; on Friday nights
  the unit goes elsewhere). Modelled as S3 JMK 550, coupled the same way as jr27_blanensko.py's S2 JMK 550 (see its notes for the engine facts):
  S3 Křižanov carries "Couple with S3 JMK 550, wait up to 1 min" at Hustopeče towards Křižanov (its trains wait 1 min in the other hours, made up
  in the 4-min Ex3 wait at Hrušovany u Brna), the 550 line is the primary and lists the S3 Křižanov stops and timing points Hustopeče → Tišnov, and
  parts at Tišnov by turning back. Made up to close the round: empty run Tišnov 15:35 → Hrušovany u Brna track 3 (16:25), a stand there until
  20:58, then track 1 for 21:03 (Tišnov has no track for the real overnight stand). Every 480: ghost runs at 5:03 / 21:03, couplings at 6:04 / 22:04, labelled.
  At Hustopeče u Brna the 550 and S3 Křižanov use track 1, the circuit track 2. Tracks: below.
- **S4:** the RegioPanter units (ČD 640) run Sp :48 → Zastávka :11 → Sp :45 (34 min; 3286 → 3291, 3288 → 3293, 3290 → 3295) → Brno :09 → Os :15
  (6 min; 3289 → 4818 …) → Zastávka :42 → Os :52 all stops (10 min; timetable + VW26 class) → Brno :24 → Sp :48 (24 min; 4851 → 3290, 4853 → 3292).
  The ČD 650 (VW26) run :33 all stops → Zastávka :03 → :14 → Brno :42 → :33. Two lines, 3 + 2 trains (was three lines of 2). The circuit holds from
  about 15:00 (Sp 3288 14:48 comes off a stand since 11:10, Os 4813). Rule A holds the long stands: Horní Heršpice towards Brno is timed :38 on S4
  (real 7-min wait; a train in at :42 cannot take the :33 slot) and :20 / :05 on S4 Sp; Brno :48 holds the Zastávka :45 stand. Rule B would not
  help there (no hidden interval), so Brno stays a normal stop.
- **S31:** vagonweb 2027 confirms the one-line circuit (14941 → 14908; 14909 → 14942 → 14943 → 14912). In its Žďár stand the real unit runs to
  Nové Město na Moravě and back (14969 – 14974, Vysočina-ordered, Žďársko's 256): named on the card. The old "joined because of four tracks"
  reason is gone.
- **Placeholders:** delete Os244/1–3 and Sp244/2 (S41 card), Os240/1–2 (S4 card), Os256/1–2 (S31 card), Os251/2 (S3 Křižanov card); use Sp244/1 for
  S41 Hrušovany; leave Sp240 [R54] Brno – Třebíč for Třebíčsko (paused).

#### The save, per card (not on any sheet: treated as built; the change list is on each card)
- **S3 Křižanov, Os251/1:** every 120 → every 60 at every timed entry: Křižanov 0, Tišnov 29, Brno towards Hustopeče 69 → 9, Hustopeče 4, Brno towards
  Křižanov 53 (stays), Tišnov towards Křižanov 90 → 30; set Hrušovany u Brna 30 / 32; Hustopeče towards Křižanov: Couple with S3 JMK 550, wait up
  to 1 min; remove Brno-Horní Heršpice towards Křižanov (save entry 35); trains 0 → 4. **Delete Os251/2.**
- **S3 JMK 550:** new line, one of the two JMK 550 from Os260/3 (S2 Rájec, Blanensko · Boskovicko).
- **S3 Hustopeče + Židlochovice, Os251/4 (hand-written list):** Hustopeče 41 → 38; add Popice and Pouzdřany towards Tišnov; after Hradčany (last
  entry) insert Tišnov (Terminal, 14) and Os251/3's stops with Brno hl. n. 55, Židlochovice (Terminal) 36, Brno hl. n. 8; trains 0 → 6.
- **S3 Židlochovice, Os251/3:** every 30 → 60: Tišnov 29 → 44, Brno towards Židlochovice 9 → 27, set Brno-Židenice towards Židlochovice 21 (real 5-min
  wait), Židlochovice 6, Brno towards Tišnov 5 → 35; trains 0 → 3.
- **S4, S4 Sp, S41, S41 Ivančice, S41 Hrušovany, S31:** stations no save line calls at yet are listed on each card; no Built part for S4 / S41 (it
  would stand at Troubsko or Střelice dolní, halts on the main line).
- The save spells Židlochovice "Židlichovice" and Vlkov-Osová "Vlkov u Tišnova": mended in memory for the check.

#### Design
- **S3:** four trains an hour Tišnov – Brno (S3 Hustopeče + Židlochovice :14 and :59, S3 Křižanov :29, S3 Židlochovice :44). All S3 ends are stop
  type Terminal (the save has them so). S3 Židlochovice's 30-min stand at Tišnov is held by rule B (offsets give a 120-min circuit against 3 × 60).
  Approximate: circuit Hustopeče arrivals :21 in even hours, Židlochovice 16:24; Židlochovice line 16:11 (5 min later); S3 Křižanov 13:00 (no train).
- **S41 + S41 Ivančice, S41 Hrušovany:** unchanged (vagonweb 2027 confirms the split / join at Moravské Bránice, 3 Ivančice units, the Bohutice turns).
- **S31:** Tišnov :33 hourly, Žďár in odd hours, Nedvědice in even hours, as one line (3 trains), ČD 847.

#### Tracks (19 Dec 2026, from the save export of 6 Dec 2026, `simutrans-map/tools/corridor/czr.json` stops[].platforms; lengths in tiles)
S3 trains are 4-car JMK 530 sets (3¼ tiles), S3 JMK 550 a 2-car 550 + 551 (1⅝); coupled 6 cars ≈ 4.9 tiles. Nothing to build.
- **Tišnov:** two groups of tracks 1 – 4 (10 – 11 tiles each); the save's lines use the east group. 1 (S3 towards Brno: S3 Křižanov :28 – :29, R9
  :05 – :08; circuit terminus :44 – :59), 2 (towards Křižanov: S3 Křižanov :29 – :30, R9 :48 – :50; circuit terminus :59 – :14; S3 JMK 550 :29 – :35),
  3 (S3 Židlochovice :14 – :44), 4 (S31 :25 – :33). At most four trains at once (:28 – :30).
- **Hustopeče u Brna:** tracks 1 and 2 (5 tiles each). S3 Hustopeče + Židlochovice on 2 (:17 – :38); S3 Křižanov (:55 – :04) and S3 JMK 550 (13:22 –
  14:04) on **track 1** ("track 2 → 1" for S3 Křižanov), where the pair couples and fits (4.9 of 5 tiles).
- **Hrušovany u Brna:** north group tracks 1 (8, every S3 train towards Hustopeče / Židlochovice), 3 (8, free), 4 (8, from Židlochovice), 5 (8, from
  Hustopeče), 6 (10, free); south group 1, 3 (10) and 7 (7), free. S3 JMK 550 stands 16:25 – 20:58 (and the repeats) on **track 3** (north group,
  beside track 1) as its own entry with stop type all off, so nobody boards hours early; at 12:58 it crosses to track 1 for 14631 at 13:03 (two
  entries at Hrušovany u Brna in a row).
- **Židlochovice:** tracks 1 and 2 (5 each); both lines on track 1 (circuit :20 – :36, S3 Židlochovice :50 – :06).

#### Through vehicles, splits and joins
1. **Moravské Bránice, S41 + Ivančice: modelled.** vagonweb 2027: 4440 → 14432, 4442 → 14436 …; 14431 → 4411, 14435 → Sp 1647, 14439 → 4443.
2. **Hustopeče – Tišnov, S3 Křižanov + JMK 550: modelled** (above).
3. **Tišnov, S3 Hustopeče ⇄ Židlochovice: modelled** (circuit). **Tišnov, S31 Žďár ⇄ Nedvědice: modelled** (one line).
4. **Zastávka u Brna and Brno, S4 Sp ⇄ Os: modelled** (S4 Sp circuit).
5. **Brno hl. n., S41 Os ⇄ Sp and R56 → S41 Sp 1648:** one-off unit swaps, not modelled.
6. The 14708 / 14713 Rájec extra pair (a JMK 550 from and to S3 trains) is on Blanensko · Boskovicko's lists.

#### Inventory: 718 workday trains stop in okres Brno-venkov or at a Brno city station
On this part's cards 263 (S3 Křižanov 26, S3 JMK 550 1, S3 Hustopeče + Židlochovice 27, S3 Židlochovice 12, S4 Sp 44, S4 28, S41 29, S41 Ivančice 57,
S41 Hrušovany 7, S31 32); moving here 43 (Ex3 27, RJ 16); built cards elsewhere 40 (R9 22, R19 18); elsewhere 286 (S2 101, S6 / R56 56, R8 31,
R11 16, R12 16, R13 24, Třebíčsko lines 37, S51 / Sp 6013 4, Os 4481 1); not modelled 86 (S3 outside the afternoon patterns 26, S3 Tišnov –
Hustopeče / Židlochovice at other minutes 30, S41 Sp Krumlov, Miroslav and Rakšice trains 11, S31 2, single long-distance trains 17).

#### Border trains
- S3 Křižanov: Křižanov – Dolní Loučky in okres Žďár nad Sázavou (Kraj Vysočina; paused jr27_zdarsko.py expects it here).
- S31 Žďár: Věžná – Žďár nad Sázavou in okres Žďár (11 of 17 stops); Žďársko's 256 runs Žďár – Nové Město in the other hours.
- S41 Hrušovany ends in okres Znojmo (Hrušovany nad Jevišovkou-Šanov, also on S8).
- Třebíčsko (paused): Zastávka u Brna – Náměšť – Třebíč – Jihlava (6042, 6054) meets S4 at Zastávka u Brna (ČD 843 pool of its own, never on S4).

#### Plan corrections
- LE (le-bratislava): to Břeclavsko · Hodonínsko. Os 4481 (keyed to Znojemsko): an S41 short train, listed here.

#### Checks (RAIL_YEAR=2027, 19 Dec 2026)
- `check_track.py jr27_brnensko`: 226 game runs 12 – 21 h, 0 flags.
- `check_followers.py jr27_brnensko`: at your Brno hl. n. timing points R / RJ / Sp 3 – 8 min behind (other tracks at Brno hl. n.); S3 Židlochovice
  :27 towards Židlochovice has the R56 Sp 1 min behind (it leaves eastwards).
- `jr27_audit.py`: the circuits' JOINs are the vagonweb links; S41 Ivančice and S3 JMK 550 SPLIT / THIN / synthetic legs by design.
- Same stop and minute: Brno hl. n. :55 (S3 Hustopeče + Židlochovice and S41, other directions). Schedule entries: at most about 64 a line, under 256.

#### Works
Not checked (no browser here). To check: ČD / IDS JMK notices for 250, 251, 240, 244, 255.

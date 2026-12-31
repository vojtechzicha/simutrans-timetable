### JR2027: Orlickoústecko trains (jr27_orlickoustecko.py, 11 Dec 2026, reviewed 22 Dec 2026)

Sheet Orlickoústecko, okres Ústí nad Orlicí. JR2027 (copy of 2 Dec 2026), Mon–Fri 11–15 Jan 2027. The game: `local-rail/data/raw/save/2026-12-22/full_export.json`, decisions per line in `registers/PAK/2026-12-22/save/line_decisions.tsv`.
Part JSON: `RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/orlickoustecko_rail.json python3 jr27_orlickoustecko.py`; it has `changes` and `sections.delete` for "In the game".
Not registered in `jr27_parts/`.

#### Review of 22 Dec 2026
- Every typed value read again with a reader of its own: all are real minutes. One entry went: Ex32 at Praha hl. n. before the depot run (no timetable there since 17 Dec).
- Real / typed 12:00 – 20:00: 024 8 / 8 out at Ústí nad Orlicí, 6 / 8 back from Moravský Karlov; 024 Międzylesie 4 / 4; 025 2 / 2; **Ex32 2 / 2 out, 3 / 2 back** (Międzylesie 16:49, train 160); 270 Lanškroun 10 / 16 out, 11 / 16
  back (the real half-hour peak all day, with the two trains the game has; one train would give 8); 270 Zábřeh 4 / 4.
- **Ex32:** a third train back (or the whole fifth pair 161 / 160) costs 2 more trains (every 120, or a second line every 480). Every 240 stays. The Built part to Ústí nad Orlicí is gone: no real train of the
  line turns there, and two trains would stand 3 h 11 min.
- **Carriers and units, from the pak objects' own research (`simutrans-custom-czech-pak128/vehicle-rail/*/family.yaml`):** 3725 = Leo Express Tenders, on 024 and 025 from Dec 2019 to Dec 2029 with four LINT 41 (class 846) and one
  spare LINT 27 (832): `VZ-LeoExpress-846-bilooranzova-846-A` + `-846-B`. 024 (3) and 025 (1) use exactly the four. 3252 = Koleje Dolnośląskie: Os 6280 – 6287 to Lichkov are 45WE, sometimes 31WE:
  `VZ-KolejeDolnoslaskie-45WE-bilozluta-45WE-A` to `-45WE-E` (90 m: three tiles; wires).
- **Ex32 formation** (vagonweb 2027, EC 265): `VZ-PKPIntercity-5370-balticexpress-5370` (an EU200 from 14 March; no such object), 2 × `VZ-CeskeDrahy-Bautzen-najbrt2-Bdmpee233`, `-Bbdgmee236`, `-ARmpee829`, `VZ-PKPIntercity-IC-intercity-A9emnouz`
  (the pak's one name for A9mnouz and A9emnouz). Four more PKP coaches join only at Wrocław. The night pair 461 / 460 has a sleeper WLAB9bmnouz in front; both trains here run the plain set.
- **Tracks to build:** Lichkov four (every 4 h at :28 both 024, 025 14:40 – 17:16, 024 Międzylesie :23 – :35), Międzylesie two (024 Międzylesie :43 – :16, Ex32 17:10 – 18:49), with wires for the 45WE and Ex32. Now on the cards.
- Fridays only, named under Left out: Os 12729, 12728 (270 Lanškroun), 15048 (018, on Svitavsko).
- **270 in the game** (2 and 1 trains) still has the 2026 minutes: change lists on the cards. The Zábřeh unit goes on to Česká Třebová once a day (vagonweb 2027, Mon, Tue, Thu, Fri): Os 3782 → coupled behind Os 12726 → Os 3783, which divides at
  Rudoltice: front to Zábřeh, rear as Os 12733 to Lanškroun. A one-off, not typed; one sentence on the 270 Zábřeh card. All other afternoon trains are one car.
- Track in the game: 10 tiles of the 024 branch at Ústí nad Orlicí. Empty lines: Sp024/1 (17), Sp024/2 (18): delete; Ex32/1 (2211): keep for Ex32.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| 024 (l024) | Ústí nad Orlicí – Letohrad – Lichkov – Králíky – Moravský Karlov | 60 | 3 h | 3 | Os 7163 / 7170 | not built (Ústí nad Orlicí only) |
| 024 Międzylesie (l024m) | Lichkov – Międzylesie | 120 | 2 h | 1 | Os 6284 / 6287 | not built |
| 025 (l025) | Lichkov – Dolní Lipka – Hanušovice | 240 | 4 h | 1 | Os 20503 / 20502 | not built |
| Ex32 (lex32) | (Praha odstavné nádraží –) Praha hl. n. – Pardubice – Ústí nad Orlicí – Lichkov – Międzylesie | 240 | 8 h | 2 | EC 265 / IC 262 | not built (track to Ústí nad Orlicí; Ex32/1, empty) |
| 270 Lanškroun (l270l) | Česká Třebová – Rudoltice v Čechách – Lanškroun | 60 + Also at | 1 h | 2 | Os 12743 / 12742 and 12741 / 12740 | **full, with trains** (Os270/2, line 671) |
| 270 Zábřeh (l270z) | Rudoltice v Čechách – Zábřeh na Moravě | 120 | 2 h | 1 | Os 3785 / 3786 | **full, with a train** (Os270/1, line 670) |

No built card moves here. Card names follow the save's KJŘ numbers (Ústí nad Orlicí <024>, Lanškroun and Rudoltice <270>, Ex32/1).

#### The save (not on any sheet, so treated as built): what changes for 2027
- **270 Lanškroun, Os270/2 (671), 2 trains.** Stops unchanged (Česká Třebová, Třebovice v Čechách, Rudoltice v Čechách, Lanškroun).
  Česká Třebová: every 60, offset 6, Also at 31 → offset 8, Also at 35. Lanškroun: offset 0, Also at 28 → offset 0, Also at 31. Trains 2 = 2.
- **270 Zábřeh, Os270/1 (670), 1 train.** Stops unchanged. Rudoltice v Čechách every 120, offset 78 → 83. Zábřeh na Moravě offset 11 → 10. Trains 1 = 1.

#### Design
- **024:** Ústí nad Orlicí :41, Moravský Karlov :01, real 6-min turn at Moravský Karlov, 23 min at Ústí. Single track; timed: Letohrad and
  Lichkov both ways (the 024 trains cross), Jablonné nad Orlicí both ways (Ex32: the train out waits 4 min, back 7 min; real minutes, every
  hour although Ex32 comes every 4 h), Dolní Lipka both ways (025 shares Lichkov – Dolní Lipka; the train to Ústí waits 3 min). 025 is timed
  at Dolní Lipka both ways too. The real 16:41 runs only to Králíky.
  Carrier 3725, Leo Express Tenders.
- **024 Międzylesie:** Lichkov L:35, Międzylesie L:16 (real Lichkov 13:50, 15:35, 17:35, 19:15; Międzylesie 12:15, 15:12, 17:16, 18:31).
  Międzylesie is the first station beyond the border, the end in the game. Carriers ru 3725 and 3252. The unit's chain Lichkov ↔ Międzylesie is
  self-contained (12 min at Lichkov, 1 h 33 min at Międzylesie, where the real unit may run on into Poland).
- **025:** three trains a day each way, one unit: Ústí 8:44 Sp → Hanušovice → Lichkov 10:40, then Lichkov 13:16 / 17:16 and Hanušovice
  14:03 / 18:03 (Sp to Ústí). Every 240, Lichkov 13:16 / 17:16, Hanušovice 14:03.
- **Ex32:** the Praha – Wrocław – Gdynia trains, ČD with PKP Intercity. Down EC 261 / 161 / 263 / 265 / 461 (Praha 6:49, 8:49, 10:49, 14:49, 18:49),
  up IC 460 / 264 / 262 / 160 / 260 (Międzylesie 6:49, 10:49, 14:49, 16:49, 18:49): every 240 fits four of five each way. Praha end on the real
  empty runs from and to Praha odstavné nádraží (Vl.01435 PHAjih). On the long-distance sheet they were "other trains on these tracks"; the plan
  (service 32) puts them here.
- **270 Lanškroun:** afternoon peak every 30 min (Lanškroun 15:00 – 17:31), hourly otherwise. Two real patterns, Česká Třebová :08 /
  Lanškroun :31 and Česká Třebová :35 / Lanškroun :00; typed as one line with Also at (as the save has it), each train keeping its slot. The
  part builds both patterns and merges them into one line's entries (local `build_line` wrapper; the shared builder's `also` adds one delta to
  every entry, which would give Lanškroun :58 instead of :00). Off-pattern: 14:05 / 14:28 and 16:02 / 16:28 (2 – 6 min).
- **270 Zábřeh:** Rudoltice S:23, Zábřeh L:10, 49 min at Rudoltice, 23 min at Zábřeh (main line).

#### Through vehicles, splits and joins (evidence in JR2027; confirm on vagonweb)
1. **Rudoltice v Čechách, 14:27 (once a day):** Os 3783 Česká Třebová 14:27 → Rudoltice 14:39 / 14:41 → Zábřeh, and Os 12733 starts at
   Rudoltice 14:43 → Lanškroun 14:49; its unit then runs the peak Lanškroun trains (15:00, 15:35 …). Unit count at Rudoltice after 12:22:
   four Zábřeh trains end there (13:34, 15:34, 17:34, 19:36), three start there (16:23, 18:23, 20:22) and 3783 passes. Two readings fit:
   (a) the 13:34 unit rides Os 12726 (Rudoltice 13:39) to Česká Třebová and comes back as 3783 with the Lanškroun unit, uncoupled at
   Rudoltice as 12733; (b) the 13:34 unit itself becomes 12733 (a Zábřeh unit switching to Lanškroun) and 3783 brings its own unit, which
   turns at Zábřeh at 15:10. **Settled 22 Dec: (a)** (vagonweb 2027). Once a day, so not on the cards.
2. **Rudoltice, early morning:** Os 12704 (Lanškroun 5:03 → Rudoltice 5:09) joins Os 3768 (Zábřeh 4:40, Rudoltice 5:07 / 5:11 → Česká
   Třebová); Os 12708 (Lanškroun 6:08 → 6:13) joins Os 3772 (Rudoltice 6:14 / 6:16 → Česká Třebová); Os 3771 (Česká Třebová 5:01, Rudoltice
   5:12 / 5:13 → Zábřeh) leaves Os 12707 (Rudoltice 5:15 → Lanškroun); Os 3774 (Zábřeh → Rudoltice 7:17) and Os 12715 (Rudoltice 7:17 / 7:19
   → Lanškroun).
3. **Rudoltice, every 2 h all day (weaker):** each Česká Třebová → Lanškroun train passes Rudoltice at :19 / :20 just before the Zábřeh train
   leaves (:22 / :23; 12717 / 3775, 12721 / 3777, 12725 / 3779, 12739 / 3785, 12745 / 3787, 12753 / 3789), and each Zábřeh train arrives 3 – 6
   min before a Lanškroun → Česká Třebová train passes (3778 / 12718, 3780 / 12722, 3782 / 12726, 3784 / 12734, 3786 / 12742, 3788 / 12748).
   Either timed connections or the Zábřeh unit running Česká Třebová – Rudoltice coupled to the Lanškroun train.
   If vagonweb shows coupling: 270 Zábřeh becomes Česká Třebová – Zábřeh, "Couple with 270 Lanškroun" at Česká Třebová (towards Lanškroun)
   and at Rudoltice (towards Česká Třebová); both lines then need the same interval, so 270 Lanškroun's round is typed over 120 and the
   coupling set only at the entries where the Zábřeh train really comes (fork-schedule.md, Coupling). Not on the cards. Settled 22 Dec: only the 13:39 and the 14:27 are coupled (vagonweb 2027).
   Verdict: items 1 and 2 are found but happen once a day, so they are listed under Not modelled for the owner to decide; item 3 waits
   for vagonweb.
4. **Lichkov:** 024 Międzylesie leaves 6 min after a 024 train (15:29 → 15:35, 17:29 → 17:35) and arrives just before one (12:23 / 12:29,
   18:39 / 18:40 Sp): connections; the shuttle's own chain closes.
5. **Hanušovice:** 025 meets the Zábřeh – Jeseník Sp (:54 – :59) and turns back at :03: connections.
6. **Česká Třebová (Svitavsko's cards):** Sp 1752 Letovice 14:33 → Česká Třebová 15:11 and Os 24769 Česká Třebová 15:11 → Moravská Třebová;
   Sp 1754 → Os 24773 at 17:11. Same minute: possibly one unit running 260 Sp → 017. For the Svitavsko sheet.
CIS JŘ has no coupling notes (all non-central notes read).

#### What the owner must build (track)
- Lichkov: at :28 four trains at once in the game (024 both ways, 025 standing 14:40 – 17:16, 024 Międzylesie standing :23 – :35), as in
  reality: four tracks, or a siding for 025.
- Międzylesie: two trains 17:10 – 17:16 (024 Międzylesie standing, Ex32 arriving).
- Letohrad, Jablonné nad Orlicí, Lichkov, Dolní Lipka: crossing stations (two tracks each).

#### Inventory: 467 workday trains stop in okres Ústí nad Orlicí
On this part's cards 106 (024 22, 024 Międzylesie 10, 025 4, Ex32 10, 270 Lanškroun 46, 270 Zábřeh 14); elsewhere 294; not modelled 67.
- Elsewhere: 010 (on Pardubicko and Svitavsko), 260 Os / Sp, 017, 018 Litomyšl / Vysoké Mýto, 261 (Svitavsko, with their Not modelled
  lists); Choceň – Týniště nad Orlicí and Hradec Králové – Letohrad (Rychnovsko, not designed); Choceň – Náchod / Hronov / Dobruška
  (Náchodsko, not designed); the long-distance cards R18, R19, Ex1, Ex2, Ex3, RJ, LE.
- Not modelled: 024 short trains (16) and the Sp Ústí – Hanušovice pair; 270 Lanškroun shorts 12704, 12707, 12708, 12733; 270 Zábřeh through
  trains 3768, 3771, 3772, 3783; 018 Vysoké Mýto město – Česká Třebová 15026, 15051, 15061; 010 short trains (10); 28 single long-distance trains.
- Overlap with Svitavsko's okres set: Trpík (okres Ústí nad Orlicí) is in both; 017's trains are Svitavsko's. By most stops 017 (4 here, 3 in
  okres Svitavy) would be Orlickoústecko's; it stays on Svitavsko as approved.

#### Checks (RAIL_YEAR=2027)
- `check_track.py jr27_orlickoustecko`: 79 runs, no flags (270 Lanškroun's second train checked as the first one moved 27 min).
- `check_meetings`: 7163 × 7170 cross at Letohrad and Lichkov; 7163 × IC 262 and EC 265 × 7170 at Jablonné nad Orlicí; 12743 × 12740 at
  Třebovice v Čechách; the "conflicts" Třebovice – Rudoltice are on the double-track main line. 025, 024 Międzylesie, Ex32 × 024 Międzylesie:
  no meeting.
- `check_followers.py … all` (read in full): 270 Lanškroun has RJ and SC 1 – 5 min behind at Třebovice and Rudoltice (main line; not timed
  entries). 024 towards Ústí: the once-a-day Sp 20504 4 min behind from Jablonné. Ex32: R18 / Sp 3 – 6 min behind at Kolín and Praha-Libeň, RJ
  4 min at Ústí nad Orlicí, none at its timed entries (Pardubice hl. n., Lichkov). 024 Międzylesie, 025, 270 Zábřeh: none.
- `jr27_audit.py`: THIN 025 (one train each way 13 – 20 h, real), expected JOINs.
- Schedule entries: at most 20 stops each way (024), under 256.

#### Works
`registers/PAK/2026-12-22/works_2027.md` (22 Dec 2026): no line of the kraj is closed for two months or more in this timetable. Nothing to change on the cards; none is named there.

#### Vehicles
Read: `registers/PAK/2026-12-22/vagonweb.md`. Not found there: IC 262 and the Leo Express trains of 024 and 025; their unit is from the pak object's notes.

#### 28 Dec 2026: 270 Lanškroun, Leave up to stays automatic
- Looked at and left as it was: the owner wants no short "Leave up to" (17 Dec) and nothing on the list for a built train that runs on time (22 Dec); both trains are on time in the exports of 22 and 28 December.
- "Also at" has no rule B. By the timetable a train is back at Česká Třebová 11 min after a departure (:19 after :08), in the game about 6. If the trains ever run a slot early here: 5 min at Česká Třebová and 20 at Lanškroun settle from any start (review, 200 random starts); 10 and 20 do not.

### JR2027: Frýdecko · Těšínsko trains (jr27_msk_frydecko_tesinsko.py, 22 Dec 2026)

Part of the Moravskoslezský kraj set: shared part `jr27_msk.py` (all altered legs, the save of 22 Dec 2026, change lists, kraj-wide train check). JR2027,
Mon–Fri 11–15 Jan 2027. Not registered in `jr27_parts/`; Trains ODIS (jr27_odis_*.py) is not touched and still builds.
`python3 jr27_msk_frydecko_tesinsko.py --write` → `kraj/data/frydecko-tesinsko_rail.json` (+ `sections`, `changes`, `gone`). `--changes` prints the change lists,
`python3 jr27_msk.py --inventory` every train of the kraj with its decision.

| Card | Route | Every | Round | Trains | Real trains | Save |
|---|---|---|---|---|---|---|
| S7 + S21 (o-s7) | Frýdek-Místek – Český Těšín – Cieszyn | 60 | 2 h | 2 | Os 2922, 12868, 12869, 2925 | Os322/1 (1169); delete Os322/2 |
| S7 Ostrava (o-s7o, new) | Český Těšín – Karviná – Bohumín – Ostrava-Svinov | 60 | 3 h | 3 | Os 2922, 2927 | Os320/1 (798) |
| S2 (o-s2) | Opava – Ostrava – Havířov – Mosty / zastávka | 120 double | 10 h | 5 | Os 3419, 3430, 3421 | Sp321/1 (2619); delete Os320/2 |
| S6 (o-s6) | Ostrava hl. n. – Frýdlant | 30 | 2½ h | 5 | Os 3124, 3169 | Os323/1 (806) |
| S6 branches (o-s6v) | Frýdlant – Valašské Meziříčí, Frýdlant – Frenštát město | 60 | 4 h | 4 | Os 13126, 13129, 13128, 13131 | Os323/2 (1389); delete Os323/3 |
| S5 (o-s5) | Frýdlant – Ostravice | 60 | 1 h | 1 | Os 12926, 12927 | Os323/4 (1251) |

20 trains. S1 is on Karvinsko (all its stations are in Ostrava). Gone: o-s21 (on o-s7), o-s6f (on o-s6v). Names stay within about 16 characters: a longer line badge pushes the card's count off a phone's screen (S6 branches, Os Chałupki).

#### Evidence
- **S7:** vagonweb Os 2901 on 17 Dec 2026: 471.080 Ostrava – Český Těšín only, "change at Český Těšín to the second set (late deployment of the battery units)";
  471.081 ran 2928 (Svinov 20:33) → 2935 (21:24), the 51-min turn. Planned: 690.0 for the whole run. Diesel half: 814 by ČD's published interim plan.
  It does **not** reverse at Český Těšín (the 2 Dec card said so): Ropice is south of the station, Chotěbuz and Cieszyn north (save track).
- **S21 with S7 (a choice):** for it: :44 in, :51 out, :10 in, :13 out fit every hour; Os 12800 Frýdek-Místek 4:35 – Cieszyn runs through; the 21:53 S21 is 2 min late
  because the S7 comes in at :49; your Os322/1 does it. Against: in the through state S21 needs a unit of its own that stands :10 – :51, and nothing published
  shows it. 2 trains instead of 3, so joined.
- **S6:** planned set 3101 → 3157, 3150 (Frýdlant 6:46) → 3157 (7:17), 3150 → 3112: turns of 31 min at Frýdlant and 9 min at Ostrava.
  At :16 – :17 and :46 – :47 Frýdlant's four tracks are all taken: S5 on 1, two S6 on 2 and 3, the branch train on 4. S6 has one entry there (track 2); the station boundary and the
  choose signal send the second train to the free one, which is 3.
- **S6 branches: the sets alternate** (vagonweb, 2026 timetable, same minutes): 842.011 + 80-29 214 on 13121 (Valašské Meziříčí 13:37 → Frýdlant 14:42), 13124 (14:50 → Frenštát město 15:14),
  13127 (15:38 → 16:12), 13130 (16:20 → Valašské Meziříčí 17:21) and 13133, on 18 Jun and 19 May 2026; 842.021 + 214 on 13119 → 13122 (25 Mar 2026); 842.036 + 213 on 13120 → 13123 (19 May 2026);
  814.121 on 13128 and 13131 (26 Mar 2026). So one 4 h round, 4 sets: three 842 + 80-29 (954.2) and one 814. The save has exactly these: Os323/2 2 × 842 + 954.2, Os323/3 one 842 + 954.2 and one 814.
- **Frenštát město:** the save sends the train back to Frenštát pod Radhoštěm to wait (all off). In 2027 nothing passes between :14 and :38, so it stands there as in reality.
- **Change lists:** entry numbers as the game shows them, before any change; what goes first, then each block after the entry it follows, then the entries that change. A line whose round is mostly
  new has the whole round in order. Where two rail tracks of a station have one number, its first tile is given ("track 1 at 5557,2855"). Every list was read back, applied to the save's entries and
  compared with the card (order, times, stop types, Leave up to): all the same.
- **S5:** one 814 all day. **S2:** 471 planned (Os 2940 / 2941).

#### The owner's extra timing points, kept at the 2027 minute
S2 Český Těšín both ways (:13, :46); S6 Kunčice both ways (:08, :00) and S6 Veřovice (:59). The 2 Dec list said to remove them.

#### Train sets in the save, every train read (msk_convoys.tsv; the first version of these cards had read only the first train of each line)
Os320/1 2 × 471; Os320/2 2 × 471; Sp321/1 2 × 471; Sp321/2 one 471 + one double 650.2; Os321/1 2 × 640.2 + one 471 + one double 650.2; Os3211/2 one 814 + one 650; Os322/1 double 814;
Os322/2 one 814; Os323/1 3 × 750.7 push-pull; Os323/4 double 814. So 8 CityElefants. Needed 12: S2 5 (2 here + 2 from Os320/2 + 1 new), S7 Ostrava 3 (2 + 1 new), S9 4 (1 + 1 from Os321/1 + 2 new).

#### Checks (all five parts together)
- `check_track.py` (scratch module with every line): 400 game runs 12 – 21 h; 7 flags, all false: other routes between the same places (S7 / S9 / S2, S1 / S2) and
  S6 × S8 at Ostrava hl. n., where the save has double track (Stodolní tracks 1 and 2).
- **The 22 Dec export has the track layout** (`full_export.json`, `tracks.tiles`: x, y, z, directions, …, field 5 bit 1 = wires). Every leg of every card in the kraj was
  walked on it: a way without turning back between every two stops, wires where electric units run. Every reversal is timed (Svinov S2, Karviná S4, Opava východ R61 and R27, Mosty zastávka).
- Tracks: `Tracks:` on each card names the platforms that have to change so that two trains don't use one track; both ways out of each were checked.
- Slot slips: every stand of an hour's half or more is on a Terminal stop (rule B) or after a later slot (rule A).

#### To check
- **Ostrava-Svinov, solved on the cards:** S1 6 (:39 – :24), S7 Ostrava 4 (:33 – :24), S9 8 (:09 – :54), S8 towards Ostrava 8 (:58 – :03), S8 towards Veřovice 3 (:55 – :57), S2 3 both ways
  (:13 – :20, :38 – :43), S3/S4 Hranice 3 out (S:45) and 1 back, S4 2 out and 1 back, R27 10k, R61 12k. It needs track 3, where the R Ostrava – Čadca stands 204 of 240 min now: its card
  (Trains: long distance, written there on 22 Dec) lets everyone off on 2, waits empty on 14 and picks up on 1. The save has three trains on it; the third has to go first, else 14 is taken. Tracks 14 and 15 are 10-tile wired through tracks with a freight ramp; only Nex/001 (no trains) uses them.
  The move 2 → 14 → 1 turns round in the north throat (21 and 17 tiles, no choose signal on the way). Not tried in the game.
- Every card was compared on its planned tracks over 8 h with every other card and every long-distance line: none of the cards' trains shares a track at Svinov, Bohumín, Český Těšín,
  Kunčice, Suchdol, Studénka or Frýdlant (S6's second train there: above). Long-distance trains against each other at Bohumín (LE Warszawa on 2 for 68 min, Ex4 and R8 on 6) are not settled here. RJ Opava has old tracks in the save (Svinov 6, Opava 5) and no trains: it needs Svinov 1 / 2 and Opava 2 (written on its card, 22 Dec).

#### Works
cz-k321-2027vyluka01 (14 – 15 Dec 2026), cz-k323-2027vyluka01 (14 – 18 Dec 2026): over before the modelled week.

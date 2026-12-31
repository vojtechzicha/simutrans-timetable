### JR2027: Vyškovsko trains (jr27_vyskovsko.py, 18 Dec 2026; checked against vagonweb 2027 on 19 Dec 2026)

Sheet Vyškovsko, okres Vyškov (Jihomoravský kraj). JR2027 (copy of 2 Dec 2026), Mon–Fri 11–15 Jan 2027. Save export of 2 Dec 2026. Built like
Svitavsko. Part JSON: `RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/vyskovsko_rail.json python3 jr27_vyskovsko.py`. Not registered in
`jr27_parts/`. The plan gives this sheet the CIS service 6006 (S6 Os and the Sp the save calls R56) and 6071.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| S6 (l6) | Brno hl. n. – Slavkov – Bučovice – Kyjov – Veselí nad Moravou – Uherské Hradiště | 120 | 6 h | 3 | Os 4119 / 4120 | Os340/1 (711), 4 trains |
| R56 (l56) | Brno hl. n. – Kyjov – Veselí nad Moravou – Staré Město u Uherského Hradiště | 120 | 6 h | 3 | Sp 1767 / 1770 | Sp340/1 (2355) + Sp340/2 (713), 2 + 2 trains |

No card moves here (the plan lists none).

#### The save, per card (not on any sheet: treated as built; change list on each card)
- **S6, Os340/1:** Kyjov towards Uherské Hradiště 39 → 38; Veselí nad Moravou-Milokošť 67 → 70; set Brno-Slatina towards Brno 37 (stop before Brno hl. n.);
  trains 4 → 3. Kept as they are: Brno hl. n. 74, Uherské Hradiště 35, Veselí towards Brno 57, Kyjov towards Brno 85, your sidings entry Brno - odstavné
  nádraží 65 (9 min before Brno). Your timing points at Kyjov, Milokošť and Veselí stay on the card at the 2027 minutes.
- **R56, Sp340/1 + Sp340/2:** the save runs R56 as two lines every 240 (Staré Město; Bojkovice). JR2027 has one Brno – Bojkovice Sp a day (17:28 out,
  5:50 back), so the afternoon R56 all end at Staré Město: one line every 120. Sp340/1: every 240 → 120 at every entry: Brno 148 → 28, Kyjov 212 → 92,
  Veselí 0 → 0, Staré Město 87 → 87, Veselí towards Brno 121 → 1, Kyjov towards Brno 148 → 28; set Slavkov u Brna towards Brno 68; sidings 137 → 17
  (every 120); trains 2 → 3. Delete Sp340/2 (its sidings entry too) and move its 2 trains (1 spare). Four trains apart (two every-240 lines, 8-h rounds)
  against three as one line: a clear winner.
- **Os340/2 [S6] Brno – Nemotice (714), Os340/3 [S6] Kyjov – Veselí (1905):** empty placeholders: delete them (on the S6 card).
- **R56 vehicles:** Sp340/1 runs a 750.7 with coaches, Sp340/2 an 843 set. The card says: keep Sp340/1's type and add one 750.7 with coaches (3 sets);
  Sp340/2's two 843 sets are spare; if vagonweb shows 843 on the real R56, use those instead.

#### Check of 19 Dec 2026 (vagonweb řazení 2027, owner's decisions of 19 Dec 2026)
- **S6:** the units turn at Brno in 22 – 24 min (4116 → 4121, 4118 → 4123), as the card. In two Uherské Hradiště stands the unit runs the S5
  short trains to Staré Město and back (4119 → 4136 → 4137 → 4120; 4135 → 4118): not modelled (weak evidence, two of four slots, clashes with R13
  at Staré Město), named on the card. Ghost slot named: Uherské Hradiště 19:35 (the last S6 leaves 17:35; Sp 1778 20:36 is listed).
  Vehicles: ČD 842 or 843 with two trailers.
- **R56:** turns on itself at Staré Město in 1 h 01 (1765 → 1770, 1767 → 1772, 1771 → 1774), as the card. At Brno the units leave R56 once each
  (1770 → Sp 1648 to Hrušovany, 1768 → 4153 to Kyjov): the card keeps 3 trains and 55 min at Brno. Vehicles planned ČD 842 + Bdtn757 + Bdtn756
  (a 750.7 with coaches seen on 18 Dec 2026); the change list's vehicle advice stays (keep Sp340/1's type).
- **Kyjov – Veselí nad Moravou:** a ČD 810 shuttle of its own at uneven times (4176 → 4177 → 4178 → 4179 → 4180; 4175 ends its day): named under
  Not modelled. It does **not** run on as S96 (the guess below is wrong).
- **S71 / M2 Vyškov – Přerov:** every 2 h all afternoon (Vyškov L:03 as S71 svc 6071, Přerov L:52 as M2 svc 7102), through trains ordered by
  Olomoucký kraj, run by the save's Os290/1 [M2, S71]: on Olomoucko. Only 3870, 3876, 3877 are Vyškov – Nezamyslice only (early). The earlier note
  "S71: three early / late trains" was wrong.

#### Design
- **S6:** Brno S:14 → Uherské Hradiště S:27, back L:35 → Brno S:48 – :52, all stops. 1 h 08 min at Uherské Hradiště, 26 min at Brno hl. n.
  The real Brno 16:14 runs on to Staré Město (in the card's real trains).
- **R56:** Brno L:28 → Staré Město L:26, back S:27 → Brno S:33. 1 h 01 min at Staré Město, 55 min at Brno hl. n. Veselí towards Brno 5 min (timed).
- Both: Kyjov timed both ways (your timing points), the stop before Brno hl. n. timed towards Brno (S6 Brno-Slatina, R56 Slavkov u Brna).
- Not modelled (all their stops are on S6): the Brno – Nemotice / Nesovice / Šlapanice / Kyjov short trains (peak, 4 – 5 pairs; back to Brno-Židenice),
  the Kyjov – Veselí nad Moravou short trains (Kyjov 15:04, 16:04, 17:07; Veselí 12:25, 15:26, 16:34, 18:25), the once-a-day Kyjov – Strážnice pair.

#### Through vehicles, splits and joins
- **Veselí nad Moravou:** the Kyjov shuttle arrives :31 and S96 leaves :34 for Uherské Hradiště (15:31 → 15:34, 16:31 → 16:34): not one unit
  (vagonweb 2027: 4175 ends its day, 4177 → 4178 back to Kyjov). The Kyjov shuttle is not modelled here (all stops on S6).
- **Brno hl. n.:** S6 and R56 meet other lines within 0 – 4 min (R9 1417 → S6 4153, S4 4819 → S6 4149 …): different carriers / units, coincidences.
- **Sp 1773 / 1762 Brno – Bojkovice (once a day):** the through run into Sp5 territory; listed (Uherskohradišťsko's Sp5 / S5 start at Staré Město).
No service change inside a train. CIS JŘ has no coupling notes.

#### Inventory: 155 workday trains stop in okres Vyškov
On this part's cards 26 (S6 13, R56 13); elsewhere 100 (S2 36, R8 31, R12 16, M2 17); not modelled 29 (S6 short trains 15, S6 / R56 early and late
11, S71 3).

#### Border trains
- S6 and R56 run into okres Hodonín (Břeclavsko · Hodonínsko), Brno and Brno-venkov and end in okres Uherské Hradiště (Zlínský kraj, Uherskohradišťsko,
  paused jr27_slovacko.py lists them as this sheet's).
- S71 / M2 Vyškov – Přerov: every 2 h through trains of Olomoucký kraj, on Olomoucko (paused, M2 Vyškov); only the three early Vyškov – Nezamyslice
  trains (3870, 3876, 3877) are listed here.

#### Plan corrections
None for this sheet. (Uherskohradišťsko's notes asked where the S6 / R56 go: here, by service 6006.)

#### Checks (RAIL_YEAR=2027)
- `check_track.py jr27_vyskovsko`: 18 game runs 12 – 21 h, 0 flags.
- `check_followers.py jr27_vyskovsko`: nothing within 8 min behind a timed stop.
- `jr27_audit.py`: RUNON (S6 legs carry R56 and 4121 Staré Město trains: other lines by design), JOINs at the ends.
- Schedule entries: at most 57 a line (S6), under 256.

#### Works
Not checked (no browser here). To check: ČD notices for 340 (Brno – Veselí – Uherské Hradiště).

#### Vehicles (vagonweb 2027)
S6: ČD 842 or 843 with two trailers. R56: ČD 842 + Bdtn757 + Bdtn756 planned (the save runs a 750.7 with Bdmtee coaches on R56 and 842 on S6).

#### Added 28 Dec 2026: S6 Nemotice and S6 Kyjov (owner's rule of 19 Dec: real frequency, real ends). Older lines above that call these trains "not modelled" are out of date
- **S6 Nemotice (l6n):** every 60, Brno hl. n. :43, Brno-Židenice :50 (the train turns round there), Nemotice :12, Brno-Židenice :34 empty to Brno hl. n. (in :38); 3 h, 3 trains. Os 4147 / 4148. Seven real trains out 12:49 – 18:43, four back 14:12 – 17:09.
  It waits at Brno-Židenice, track 1 (used by nobody else): Brno hl. n. has up to 14 trains at once on 10 tracks when every page is built. Track 4 there is the only one free at :38 – :43 in both hours (S6 Sp stands on 6). Two real trains run on empty to Brno-Maloměřice.
- **S6 Kyjov (l6k):** every 120, Kyjov L:04, Veselí nad Moravou S:25; 2 h, 1 train (ČD 810). Os 4175 / 4180. On track 1 at Veselí: S6 needs track 2 at L:56 while it stands there.
- **Track:** in the save Brno-Slatina – Veselí nad Moravou has two tracks all the way (no tile shared by the two directions but 3 of 44 at Bzenec), so there is no single-track meet. `check_track.py` flags S6 x S6 Nemotice at Brno-Černovice odbočka: two different ways into Brno, false.
- **Change lists:** Os340/2 (714) and Os340/3 (1905), tried with `registers/JMK/2026-12-28/try_changes.py`. The sets, in four steps that stand on the cards of S6, S6 Sp and S6 Nemotice: Sp340/2's two trains (five 843, four Bdtn756) to the depot and the line away; an 843 for the 842 in Os 4117 – 4119 (the "Řazení changes" of S6), Os 4120 off S6; S6 Nemotice gets Os 4120 and two sets of 842 + 2× Bdtn756; S6 Sp gets the last 842 with two new Bdtn756. Left over: two 843.
- **Not read:** the 2027 formations of Os 4145 – 4157; the card says 842 with two trailers, which the owner has.

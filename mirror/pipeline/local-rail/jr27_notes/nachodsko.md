### JR2027: Náchodsko trains (jr27_nachodsko.py, 22 Dec 2026)

Shared module `jr27_hkk.py` (copied from `jr27_olk.py`; reads the save straight from `data/raw/save/2026-12-22/full_export.json`, because the `rail_*.tsv` beside it hold only the Moravskoslezský
lines; its reader gives the same 16,716 field values as the Olomoucký extract). `python3 jr27_hkk.py --inventory` lists every train of the kraj with its decision: 717 workday trains, 514 on cards, 84 on
other pages, 119 left out. Numbers: V = IREDO line, in brackets the timetable table of 2027 (list on dopravakhk.cz: 020 R10 V10 V41; 021 V2 V20 V21 V23; 023; 026 V20 V22 V24 V25; 027 V3 V30 V31 V33;
028 V51; 030 R14 L3; 031; 032 R10 V3 V4 V40; 040 V41 V42 V51 L3; 041 V5 V50; 043 D66; 044 V42 V43; 046 V51 L5; 047 V34). Built cards keep their old names. Vehicles and unit rounds:
`registers/HKK/2026-12-22/vagonweb.md`; works: `works_2027.md` there. Whole report: `registers/HKK/2026-12-22/reports/design-trains.md`.

| Card | Every | Trains | Real trains | In the save |
|---|---|---|---|---|
| V3 (v3) | 120 | 2 | 2088 to Starkoč, 1868 / 1871, 2093 from Starkoč | – |
| V30 + V31 (v30) | 120 | 2 | 1866, 1873, 15168, 15171, 15170, 15173 | – |
| V25 (l026n) | 480, 3 departures | 2 | 5122, 5127, 5128, 5125, 5126, 5133 | empty Os026/1 (650) |
| V25 Dobruška (l026d) | 480 | 1 | 5118, 5120, 5113 + 5129 | – |
| V24 (l026c) | 120 | 2 | 1886 / 1895 | empty Sp026/2 (652) |

- **Starkoč** (vagonweb 2027): Sp 2088 is two 847, one goes on as Sp 1868 to Broumov; back, Sp 1871 joins Sp 2093. JR2027 shows it only in the stays: V4 stands 4 – 5 min where a V3 exists, 1 – 2 min where not. V3 carries "Couple with 032"
  on two entries: Starkoč towards Hradec Králové (wait 15), where they join, and Hradec Králové (wait 10), in the form of R10/1 at Praha ONJ, for a pair that missed each other. 032 needs nothing.
- **Rychnovek (x)** is on 032 and V3, both ways: by day only the Sp 2002 stops there. It has to be on both, or the pair would part at Jaroměř.
- **V30 runs the shuttle V31 itself** (vagonweb: 1869 → 15164 → 15167 → 15166). The unit count at Starkoč over the day confirms it: at 18:42 no unit is left there, so a shuttle unit of its own cannot exist.
- **V25** takes three of the four slots of 8 hours, on real minutes; the fourth (Týniště 11:40) really goes to Dobruška.
- **V25 Dobruška** is new: the draft left Dobruška without a train. One train, a round of 8 h. It runs the real 17:21 from Náchod (Os 5129) and V25 runs the 13:21 (Os 5125) for it: exchanged, because in reality the Dobruška unit stays at Meziměstí. Meziměstí 16:39 – Náchod is no real afternoon
  train (the run of Os 5113, 4:55). On the way back it crosses V25 at Opočno (60, the real stay of Os 5129); at Meziměstí V3 and V30 come through while it waits.
- **Turning round on the way** (vagonweb, "Změna směru jízdy"): V3 at Starkoč, V3 and V30 at Václavice and Meziměstí. All timed both ways.
- **Not typed:** Sp 2002 / 2003 Hradec Králové – Meziměstí, once a day each way (2 more trains for one pair).
- **Tracks:** Náchod 4; Starkoč, Václavice, Teplice nad Metují 3 each; Hronov, Police nad Metují, Meziměstí, Opočno 2.

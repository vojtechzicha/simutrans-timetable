### JR2027: Rychnovsko trains (jr27_rychnovsko.py, 22 Dec 2026)

Shared module `jr27_hkk.py` (copied from `jr27_olk.py`; reads the save straight from `data/raw/save/2026-12-22/full_export.json`, because the `rail_*.tsv` beside it hold only the Moravskoslezský
lines; its reader gives the same 16,716 field values as the Olomoucký extract). `python3 jr27_hkk.py --inventory` lists every train of the kraj with its decision: 717 workday trains, 514 on cards, 84 on
other pages, 119 left out. Numbers: V = IREDO line, in brackets the timetable table of 2027 (list on dopravakhk.cz: 020 R10 V10 V41; 021 V2 V20 V21 V23; 023; 026 V20 V22 V24 V25; 027 V3 V30 V31 V33;
028 V51; 030 R14 L3; 031; 032 R10 V3 V4 V40; 040 V41 V42 V51 L3; 041 V5 V50; 043 D66; 044 V42 V43; 046 V51 L5; 047 V34). Built cards keep their old names. Vehicles and unit rounds:
`registers/HKK/2026-12-22/vagonweb.md`; works: `works_2027.md` there. Whole report: `registers/HKK/2026-12-22/reports/design-trains.md`.

| Card | Every | Trains | Real trains | In the save |
|---|---|---|---|---|
| V2 (l021) | 60 | 3 | 1835 / 1838 | empty Sp021 (600) |
| V21 (l022) | 60 | 3 | 1835 to Častolovice, 20245 / 20244, 1838 from Častolovice | – |
| V21 Solnice (l022s) | 480 | 1 | 20213 (altered) / 20216 | – |
| V23 (l023) | 60 | 2 | 5177 / 5178 | – |
| V23 Rokytnice (l023r) | 120 | 1 | 25235 / 25238 | – |
| V22 (v22) | 120 + Also at | 2 | 5661 / 5660 and 5657 / 5662 | empty Os026/2 (118) |

- **Častolovice** (vagonweb 2027): Sp 1835 is two 847, one goes on as Os 20245 to Rychnov nad Kněžnou; back, Os 20258 joins Sp 1840. Every hour of the afternoon: V21 runs whenever V2 does, and in the hours without a V2 a direct train Hradec Králové – Rychnov runs instead.
  V21 carries "Couple with V2" on two entries: Častolovice towards Hradec Králové (wait 15) and Hradec Králové (wait 10), as V3 does with 032.
- **V21 turns at Rychnov in 1 h 03 min, not 3 min:** vagonweb has 20245 (in 15:57) going out as 20258 (16:59). So 3 trains, where the draft's shuttle had one with a 3-min turn.
- **V21 Solnice:** the real 12:23 meets a train that waits for it at Rychnov (13:08). With V21 every hour it waits instead: 8 min at Týniště (V23), 11 min at Častolovice (V21), then 1 min at Rychnov instead of 11: Solnice 13:37 instead of 13:30. The draft's gaps in 022 and 023 are gone.
  A gap in V21 is no option: V2 waits at Častolovice for any partner whose next stop is the same.
- **V23 leaves Častolovice towards Hradec Králové at :46, not :43:** V21 Solnice leaves there at 14:43 the same way (review, 22 Dec; the real V23 of that hour, Os 5174, leaves at 14:58).
- **V23** stops everywhere (`with_stops`: Kostelec nad Orlicí). In the draft Kostelec nad Orlicí had no train at all.
- **V22** is one line with two departures per 2 h instead of two lines. Each unit keeps its own 2-hour round (`loops`).
- The through trains Hradec Králové – Rokytnice (13:22, back 13:03; one unit, vagonweb) are once a day each way in the afternoon: named, not typed.
- **Tracks:** Slezské Předměstí, Třebechovice, Potštejn, Doudleby, Rychnov, Čermná, Újezd 2 each; Častolovice 3; Týniště 4 for all lines there.

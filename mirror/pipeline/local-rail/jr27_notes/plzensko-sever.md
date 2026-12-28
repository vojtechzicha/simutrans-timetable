### JR2027: Plzeň-sever · Rokycansko trains (jr27_plzensko-sever.py, 23 Dec 2026)

Shared module `jr27_plk.py` (copied from `jr27_hkk.py`; reads the save from `data/raw/save/2026-12-22/full_export.json`). `python3 jr27_plk.py --inventory` lists every train of the kraj with its decision: 578 workday trains, 450 on cards,
12 only on Trains: PID / long distance, 116 left out. Numbers: P1J = code 3201, P1Z = 3200 (`boards.py` LABEL); P12 is S12 from Kasejovice to Blatná. Vehicles and unit rounds: `registers/PLK/2026-12-22/vagonweb.md`; works: `works_2027.md` there.
Whole report: `registers/PLK/2026-12-22/reports/design-trains.md`. New in the module: `slot_trains` (the departures of a leg are the real minutes of the named trains), `part()` / `joined()` (made-up ways back, with the passing times kept, so that `check_track.py` sees them),
`later` (a full line whose first part is built: the card says what to type into the save line when the track is through; it is not in `changes`, because there is nothing to type today).

| Card | Every | Trains | Real trains | In the save of 22 Dec |
|---|---|---|---|---|
| P2 (p2) | 120 | 2 | 7820 / 7823 | continues Os170/1 (551), 2 trains |
| P2 Hořovice (p2h) | 120 | 3 | 7818, 7855, 7856, 7857, 7874, 7825 | continues Os170/2 (1579), 1 train |
| P2 Klatovy (p2k) | 480 | 1 | 7816; back 7807 + 13 h, 7823 + 4 h | – |
| P4 (p4) | 120 | 3 | 7606, 7615, 7648, 7673 | empty Os160/1 (1594) |
| P22 Stupno (p22s) | 120 | 1 | 27343 (from Chrást 2 min later) / 27342 | empty Os176/2 (1600) |
| P21 (p21) | 60 | 2 | 27818 / 27823 | – |
| P21 Mirošov (p21m) | 120 | 1 | 27858 / 27857 | Os175/1 (2104): 12 entries, track connected the whole way (walked over `tracks.tiles` from Rokycany to 1684,2685) |
| P31 (p31) | 120, two departures | 1 | 27424, 27423, 27426, 27425 | – |

- **P2 is two unit rounds.** Beroun S:14 – Přeštice – Beroun is 4 h and 2 trains, exactly what S70 has today with 1 h 54 min at Rokycany. The rest is one round of 6 h, proved link by link on vagonweb: 7872 → 7817 → 7818 → 7855, 7849 → 7852, 7853 → 7874 → 7825.
  One unit a day leaves it (7852 → Sp 1697 to Strakonice).
- **P2 Klatovy** is the second unit of Os 7816 (vagonweb: two 650.2, one stays at Přeštice as 7823). Typed because it is the only afternoon train at Točník, Dehtín and Červené Poříčí. Coupling as on JMK S2 / S3: the once-in-8-hours line leads, the frequent line (P2) carries “Couple with …, wait up to 1 min” at one entry.
  Klatovy 19:40 is the only hour in which the way back meets a P2 that brings the unit to Beroun for its own slot (22:14).
- **Sp Klatovy – Rokycany** (no number) are R16 sets that turn at Rokycany in the hours without an R16 (vagonweb 1703 → 1708 → 769). They run at the R16 minutes and are listed on the R16 card.
- **P4:** units change between the Blatno and the Plasy trains (7669 → 7604 → 7613, 7647 → 7648 → 7675), so one line: 3 trains instead of 4.
- **P21** every hour is the pattern 14:35 – 16:35. Dobřany zastávka, Obora u Kaznějova: halts with one or two afternoon trains; the line whose real train stops there stops there always.
- **For R25 (Ústecký kraj):** P4 at Plzeň out L:11, S:20, in L:38, S:47; Plasy L:52/:53 and S:59/L:00, the Plasy trains in S:59, out S:06; Mladotice S:02/:03 and S:48/:49; Žihle S:14/:15 and S:36/:37; Blatno in S:24, out S:28. They cross R25 (S:06 / L:52 at Plzeň) at Horní Bříza and Mladotice. Agreed with that session: R25 keeps its real minutes; P4 stops at the platform next to the station building in both directions there, R25 passes on the other track.
- **P22 Stupno at Ejpovice** (review, 23 Dec): all 25 real trains of the branch stand 2½ min or longer there, the 46 others ½ min. Timed both ways, as on P13 + P22.
- **P21 Mirošov:** the three 844 in the game all run on S11 Otrokovice – Vizovice, so one has to be bought. At Rokycany it stands on track 4; track 6 reaches the branch too, for P21 later.

### JR2027: Olomoucko trains (jr27_olomoucko.py, 22 Dec 2026)

Part of the Olomoucký kraj set. Shared part `jr27_olk.py` (built like jr27_msk.py, nothing imported from it): the game of 22 Dec 2026, change lists, kraj-wide train check. JR2027, Mon–Fri 11–15 Jan 2027.
Build: `python3 jr27_<page>.py --write` → `kraj/data/<page>_rail.json` (+ `sections`, `changes`, `gone`); `RAIL_PART=<path>` writes there. `--changes` prints the change lists,
`python3 jr27_olk.py --inventory` every train of the kraj with its decision.

| Card | Route | Every | Round | Trains | Real trains | Save |
|---|---|---|---|---|---|---|
| M2 (lm2; lm2-built) | Uničov – Olomouc – Přerov; built from Šternberk | 60 | 3 h; 2 h | 3; 2 | Os 3828, 3837 | Os290/2 (2444), 2 trains as now |
| M2 Šternberk (lm2s) | Olomouc – Šternberk | 60 | 1 h | 1 | Os 13715, 13714 | new line, track is there |
| M20 (lm20) | Olomouc – Uničov – Šumperk (Sp) | 60 | 2 h | 2 | Sp 3635, 3636 | not built beyond Šternberk |
| M4 Senice (lm4s) | Olomouc – Senice na Hané | 120 | 2 h | 1 | Os 14025, 14028 | Os309/2 (2622) |
| M4 Drahanovice (lm4d) | Olomouc – Senice – Drahanovice | 120 | 2 h | 1 | Os 14023, 14026 | Os309/1 (1447) |
| M41 (lm41; lm41-built) | Prostějov – Senice – Červenka; built to Senice | 120 | 4 h; 2 h | 2; 1 | Os 13818, 13817 | Os307/1 (1451): trains 2 → 1 |
| M41 Senice (lm41s) | Senice – Červenka | 120 | 2 h | 1 | Os 13816, 13815 | not built |
| M5 (lm5) | Olomouc – Moravský Beroun, then Olomouc – Hrubá Voda | 120 | 6 h | 3 | Os 3563, 3558, 3557, 3560 | Os310/3 (1552) extended, trains 2 → 3: first the 848 of Os310/4 (1553) goes there, then Os310/4 can be deleted |
| R13 (lr13) | Olomouc – Přerov – Břeclav – Brno | 120 | 6 h | 3 | R 808, 811 | R13 (707) |
| R13 Sp (lr13sp) | Olomouc – Staré Město | 120 | 2 h | 1 | Sp 2026, 2027 | Sp330/2 (434) |

18 trains in the full design.

#### Evidence and choices
- **M2 is split at Přerov** (fix round, 22 Dec evening). No unit runs through in JR2027: Os 23826 to Vyškov leaves at 13:52:00, Os 3826 comes in at 13:52:30; Os 23822 11:52, Os 3822 11:55; Os 23812 7:52, Os 3812 7:55. Northbound a train is in at :09 and the
  next goes out at :58 – :04. KIDSOK's letter and ČD's press release (works_2027.md) say the same: split because of the works Přerov – Kojetín. The 2026 trains did run through (vagonweb 2026), and the save's two lines are those. So M2 ends at Přerov and
  M2 Vyškov (lm2v, on Přerovsko: none of its stops is in okres Olomouc) has the other half. The first version of these cards joined them.
- **Two M2 entries are every 120 with Also at** on a line every 60 (`entry_every`): Olomouc towards Přerov L:34 and S:31, because R18 leaves at L:31, and Přerov L:00 and S:02, the real minutes (at L:02 M2 would run in front of LE Bohumín).
- **M5, two rounds every 120** (coordinator's ruling: plainer, and the save's line goes to Moravský Beroun every 2 h already). Moravský Beroun gets 4 trains each way 12 – 20 h instead of 2 and 1. The truer form was four rounds every 240; why not two lines: the :51 slot from Hrubá Voda is taken by the train from Moravský Beroun one hour in four, so the Hrubá Voda trains cannot all turn in 44 min. Two lines on the real minutes need 4 trains and stand 1 h 14 min at
  Olomouc on R27's track 12. With the return an hour later two lines need 3 trains, but it meets R27 between Domašov and Moravský Beroun. Both circuits keep 3 trains and 14 min at Olomouc every time.
  Real afternoon: 3558 is in at 17:22, 3561 goes out at 17:36.
- **M41 Senice hourly with M41:** the peak (13 – 17 h) is hourly Senice – Červenka both ways. The M42 shuttles Litovel předměstí – Červenka (12:36, 17:13, 18:36, 19:13) are in its slots.
- **M4:** Os 14069 Senice – Drahanovice is a through car of Os 14019 (vagonweb): the same 848 going on after 22 min.
- **M20** stops at every station the M2 trains serve between Uničov and Šumperk (checked for all 30 trains).
- **M41 built part:** 2-min turn at Senice on the real minutes (in :05, out :07), as S19 at Valšov: 1 train.
- **Vehicles** (vagonweb 2026 / 2027, registers/OLK/2026-12-22/vagonweb.md): 640.2 on M2 and M20, 848 on M4 and M5, 810 on M41, 660.1 on R13, 640 on R13 Sp. All in the pak.

#### Tracks (from the save's track layout, rail_tracks.tsv)
- Olomouc: M1 5 and 3 (5170,2803), M2 8 / 10, M2 Šternberk 8 (:48 – :10), at Šternberk 2 (:25 – :33, M2 :47 – :11), M20 10 (:56 – :02), M4 3 (5169,2815), M5 12 (:22 – :36, R27 :52 – :06), M7 3 (L:47 – S:08), R13 and R13 Sp 6, R12 5 from Brno and 3 (5170,2803) towards Brno (S:49 – L:06), M10 Prostějov 5.
- Přerov: M2 turns on 8 (5301,2998; :50 – :00 / :02, R8 is there at :32 – :34), M2 Vyškov on 9 (3 tiles, the 640.2 is 2.4; :09 – :52), a dead end towards Kojetín beside S9's 8 (5313,2991).
- Crossings where the save sends both directions to one track, moved apart: Příkazy (M4), Němčice nad Hanou and Věžky (M2 Vyškov), Bohuňovice (M2 Šternberk), Senice (M41 on 3).

#### Checks of the whole kraj (22 Dec 2026)
- `jr27_olk.py`: 821 workday trains stop in the kraj; 414 on these cards, 239 on other pages' cards, 168 left out with a reason; none on two pages (the other pages' trains are read from their own cards).
- `check_track.py`, each part: 0 flags. All parts together with the long-distance cards, R27, S9, S3, 025, 270 and the Zlínský parts: only pairs on different lines between the same two stations.
- Minute by minute on the save's tracks, all lines of all sheets: no overlap left on a track of these cards. Others: R8 has both directions on Kojetín 2 at :58 – :00 (Trains: long distance).
- Every change list applied to the save's entries step by step, in the printed order (from the last entry to the first where entries go or come), gives the card's round (17 lines). Every line walked on the track layout, with wires for electric units; every place where a train turns round is timed.
- Against the other lines of the save as they are typed now (their own times and learned running times): Os280/3 [S2] stands on Vsetín 2 when M7 Přerov is there, until the S2 list is typed; R8 passes Lipník in the same minutes as M7, the same way. Nothing else.
- Same minute, same way: only R13 and RJ Čadca from Olomouc towards Přerov (L:05, every 4 h; the real R 804 waits until 17:08). Left as built.
- Longest schedule: M1, 74 entries.
- Works 2027: registers/OLK/2026-12-22/works_2027.md; one paragraph per page (`WORKS`), a sentence on the cards of Olomouc – Blatec (11 Aug – 30 Nov) and at Věžky (no passengers until 11 Dec 2027).

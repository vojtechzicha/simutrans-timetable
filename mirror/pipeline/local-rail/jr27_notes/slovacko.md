### JR2027: Uherskohradišťsko trains (jr27_slovacko.py, 22 Dec 2026)

Shared part and the checks: zlinsko.md. R18 and R18 Luhačovice (jr27_ld_r18.py, Trains: long distance) are shown here as they are, built marks "changed since".

**Build** (writes `kraj/data/slovacko_rail.json` in full, with `sections`, `changes` and `gone`):

    cd "/Users/vojtechzicha/Documents/personal/transport fun/Simutrans-Timetable/pipeline/local-rail" && python3 jr27_slovacko.py --write

Without `--write` it only prints; `--changes` prints the change lists, `--inventory` every train of the kraj with its place. Don't set `RAIL_PART` by hand: the part then lacks those three. The other three parts: the same with their script.

| Card | Route | Every | Round | Trains | Real trains | Save |
|---|---|---|---|---|---|---|
| S5 (z-s5) | Staré Město – Uherský Brod – Bylnice | 120 | 4 h | 2 | Os 4311, 4314 | Os341/1 (1911), 2 trains |
| S5 Bojkovice (z-s5b) | Staré Město – Bojkovice, back from Bojkovice město | 120 | 4 h | 2 | Os 4343, 4344 | Os341/2 (2626), 0 → 2 |
| S5 Uherský Brod (z-s5u) | Uherský Brod – Bojkovice město | 120 | 2 h | 1 | Os 4363, 4362 | new line |
| Sp5 (z-sp5) | Staré Město – Bylnice | 120 | 4 h | 2 | Sp 1285, 1284 | Sp341/1 (1915), 0 → 2 |
| S53 (z-s53) | Uherský Brod – Luhačovice | 120 | 2 h | 1 | Os 14309, 14310 | Os341/3 (1913), 0 → 1 |
| S6 Uherské Hradiště (z-s96) | Uherské Hradiště – Veselí nad Moravou | 120, also | 2 h | 1 | Os 12208, 12211, 12210, 12213 | Os340/4 (1907), 0 → 1 |

- **S6 Uherské Hradiště is S96 in the save only** (Os340/4 [S96] and the stop names). JR2027: all 19 trains have code 7206, the S6 of the Zlínský kraj (7201 S1, 7205 S5, 7253 S53 …); no code ends in 96. Live map of the kraj, 22 Dec 2026: Os 12212, 12215, 12246, 12249 = S6. vagonweb 2026: Os 12210 = S6.
  The S6 from Brno and S6 Sp (Vyškovsko) are code 6006; none of their trains is on this card. S6 Sp is R56 in the save only (Sp340/1 [R56] and the stop names). The name has the town so that the two don't collide.
- **It is not a plain hourly line.** At :06 in odd hours it would meet S6 Sp from Brno on the open line (S6 Sp is at Ostrožská Nová Ves at L:09). The real train leaves Uherské Hradiště at 14:06, 15:00, 16:06: typed as
  offset 0, also at 66. 'fold' in the shared part: the 2 h round runs the 16 stops twice and is typed once.
- **S6 Uherské Hradiště at Veselí nad Moravou** turns on track 3. The save's shunt (in on 2, waypoint 5270,3746, out on 3) cannot work: the waypoint has no track under it, in the line's entry 9 only; the line never ran.
- **S5 to Staré Město is timed at Bojkovice** (in :34, out :37, meets Sp5 at :36).
- **S5 Uherský Brod** is new against the 12 Dec draft: Os 4363 (14:29) and 4367 (16:30) are two hours apart, back Os 4362 (15:01, really on to Staré Město). Without it Šumice, Nezdenice and Záhorovice have 8 trains towards
  Bojkovice 12:00 – 20:00 against 12 real ones, with it 12.
- **Entries off the platform:** entry 8 of Os341/2 and entry 3 of Sp341/1 are 5491,3618, two tiles outside Uherský Brod: waypoints with a timetable. The trains never stopped there; the change lists put the stop back.
- **Owner's timing points kept** at the 2027 minute: Uherské Hradiště and Uherský Brod on S5 Bojkovice and Sp5.
- **Tracks:** Staré Město 5 S5, 6 S5 Bojkovice (S:25 – L:39) and Sp5 (L:52 – L:58), 7 S6 Sp (L:26 – S:27), 3 R18. The save has all of them on 7. Bylnice: S5 on 4 (sign N3 "Staré Město"), S2 on 2 (sign N1 "Vsetín"), Sp5 on 3. Uherské Hradiště: S6
  (Vyškovsko) stands S:27 – L:35 on 1 at 5333,3545, which every line there is typed on; when it comes S5 is still on it, so S6 goes to another. Two of the three tracks are enough at any time.
- **Rounds from the timetable:** S5 at Bylnice in :53, out :00 (13:53 → 14:00, 15:53 → 16:00, 17:53 → 18:00); Sp 1283 in 15:13 → Sp 1284 out 16:40; Os 4314 in 15:39 at Staré Město → Os 4313 out 16:12; Sp 1284 in 17:52 → Sp 1287 out 18:00;
  Os 4341 in 14:26 at Bojkovice → Os 4344 (15:30 from Bojkovice město). S5 and Sp5 therefore stay separate lines. No unit changes between S5 and S2 at Bylnice: S5 and Sp5 run 848, S2 832 and 846.
  Os 4367 (Uherský Brod 16:30) is the unit of Os 4364 (in 16:18). Os 4363 (14:29) may be a unit left behind by Sp 1283 (14:23): once a day at most, so no coupled line.
- Sp340/2 (R56, Sp5 Brno – Bojkovice) goes with the S6 Sp card (Vyškovsko). Os341/4 Bylnice – Vlárský průsmyk: Fridays (Sp 1285 runs on, in 17:20; Os 4318 starts there 17:30) and weekends.

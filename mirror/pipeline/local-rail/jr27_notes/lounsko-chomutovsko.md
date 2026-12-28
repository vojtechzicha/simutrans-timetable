### JR2027: Lounsko · Chomutovsko trains (jr27_lounsko-chomutovsko.py, 23 Dec 2026, review worked in 28 Dec)

Shared part, build commands and checks: `jr27_notes/litomericko.md`. Build: `python3 jr27_lounsko-chomutovsko.py --write` (from `pipeline/local-rail`).

#### Cards
| Card | Every | Round | Trains | Your save |
|---|---|---|---|---|
| U12 Rakovník – Louny – Most – Osek město | 60 | 5 h | 5 | Os126 (548), list on top of the built part |
| U12 (built part) = `p126` of Trains: PID | 60 | 4 h | 4 | one point: entry 35, Louny towards Most, every 60, offset 22, minimum load 0 |
| U52 Ústí nad Labem – Lovosice – Louny – Žatec | 120 | 4 h | 2 | not built |
| U52 (built part) Louny – Žatec | 120 | 2 h | 1 | Sp114 (691), placeholder |
| R25 Plzeň – Žatec – Most | 120 | 6 h | 3 | not built |
| R25 (built part) Most – Žatec | 120 | 2 h | 1 | R25/1 (1593), placeholder |
| U16 Kadaň-Prunéřov – Kadaň | 60 | 1 h | 1 | not built |
| U2 shuttle Kadaň-Prunéřov – Klášterec nad Ohří | 60 | 1 h | 1 | Os140/3 (2506), empty |

#### Why so
- **U12:** the full line has the minutes of the built card. Legs: 6718 (Rakovník – Most) with 6720 from Most an hour earlier, and 6711. The train reverses at Louny and at Most, and both trains stand at Most together (:53 – :00 and :57 – :03), so the one to Osek město has track 5, free between two U13 trains (:12 – :42), and the one to Rakovník track 3 as before.
  Reality has 6 trains to Osek město and 5 back between 12:00 and 20:00; the card has 8.
- **U52 crosses U13 at Lišany u Žatce** both ways: track 2 at 1660,1659 for U52, U13 stays on 1 at 1659,1660. The other pair of platforms there (1657,1657) has no passengers.
- **U52 and U11** also cross at Čížkovice (S:43, L:10) and Radonice nad Ohří (L:10, S:46). Neither stops at Radonice: two tracks and a waypoint each when it is built.
- **U52 stands 45 min at Louny** in the built part: track 3 at 1832,1628. U40 stands on 2, U12 has 8 and 2, U11 has 4. U52 leaves at L:20 as U12 comes in from Louny střed: it may wait up to 2 min. U40 and U12 have the same track 2 in the save at L:32 – L:37 and S:32 – S:37. In the save of 22 Dec (8:40) a U12 had left at 8:37 while U40 stood on 2 since 8:19, so it does not block; which track it used is not in the save.
- **R25 and U14 cross at Droužkovice** at L:41 and S:16 (real), and neither stops. The loop has two tracks: a shunting signal at 1434,1551 closes the second one for trains from Březno, so trains towards Žatec take the second track (waypoint 1429,1551, off the platform) and trains towards Chomutov the first. Without the waypoint both would take the first track. U14 needs the waypoint too: list `p124`, together with R25.
- **R25 and P4** (Plzeň-sever, designed by the Plzeň session) cross at Horní Bříza S:23½ and L:36 and at Mladotice S:48½. R25 keeps its real minutes and is timed at Plasy, so that it does not run ahead there. When the track is built, both places need two tracks and R25 a waypoint on the one P4 doesn't use.
- **R25 built part ends at Žatec**, not at Žatec západ: with Žatec západ it needs a second train, and U13 runs there every hour.
- **R25 passes Březno u Chomutova:** two of eight trains stop there (R 1091 15:46, R 1099 19:46), U14 every 2 h. Model train back is R 1089, with the same minutes. The waypoint at Droužkovice follows entry 14 directly (`waypoints_in`).
- **R 1099** (Most 19:10 – Blatno u Jesenice) runs Monday to Thursday; on Fridays the train has the number 1095 and runs to Plzeň, and R 1094 comes back at 20:06.
- **U16 and the U2 shuttle are two trains,** although the minutes would fit one: RegioJet ÚK (3752) runs all of U16, ČD (1154) 28 of the 34 shuttle trains. The ČD unit is one of the line to Karlovy Vary and Cheb: RegioJet ÚK stands in at 5:47, 8:47 and 12:47, just when ČD's has left for there. Types: RegioJet 654 and ČD 847 (2027 formations).
- **U52 turns round at Lovosice, R25 at Žatec** (2027 formations, one 845 all the way); both places are timed both ways.
- Closures: `registers/ULK/2026-12-22/works.md`. R25 (31 August – 29 October 2027) on its card. U12 and U14 in `WORKS`, a section of the page: they are built cards, and a date on the card would mark them as changed.

#### Checks (23 Dec 2026)
Every train decided; routes of the new lines traced tile by tile with the directions of the signals (main and choose signals close the track the other way); trains per stretch 12:00 – 20:00 as in reality or more; slots at the speed the game's trains have learned; single track, all lines of the kraj together, today's track and everything built (left: three false flags, U13 with R25 because they go from Most to Žatec by different routes, and R23 with itself); platforms at Louny, Postoloprty, Lišany, Žatec, Most, Chomutov, Březno; the lists applied to a copy of the save give the cards. `p126` differs from the save by Solopysky only (not built).

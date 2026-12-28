### JR2027: Českolipsko trains (jr27_ceskolipsko.py, 28 Dec 2026)

Shared part and checks: see `liberecko.md`.

| Card | Every | Minutes | Trains | Vehicles | State |
|---|---|---|---|---|---|
| R22 Kolín – Rumburk | 120 | Kolín L:45, Rumburk L:12 | 4 | 2× 845 | built part |
| R22 built part, Kolín – Česká Lípa | 120 | Kolín L:45, Česká Lípa S:24 | 3 | 2× 845 | save line 388: nothing to type |
| L4 Mladá Boleslav město – Rumburk | 120 | L:14, Rumburk S:38 | 3 | trilex 642 | built part |
| L4 built part, to Česká Lípa | 120 | L:14, Česká Lípa L:36 | 2 | trilex 642 | save line 1814 (empty): change list |
| L2 Liberec – Děčín | 120 | L:01, Děčín S:45 | 3 | trilex 642 | built part |
| L2 built part, Mimoň – Česká Lípa | 120 | Mimoň S:05, Česká Lípa L:34 | 1 | trilex 642 | save line 1972 (empty): change list |
| R14 Ústí, Liberec – Ústí nad Labem | 120 | S:27, L:27 | 3 | 845 | empty line 1971 |

- **What the save has:** track from Mladá Boleslav to Česká Lípa and Česká Lípa – Mimoň; Nový Bor (4 tracks) and Liberec (10) are pieces of stations without a connection (route search on the track graph).
- **R22:** all typed values of the save are the 2027 ones. Its stops Bezděz and Staré Splavy are real from 26 March to 31 October, on workdays too (R 1202 – 1212), so they stay. From Monday to Thursday every second train ends at Nový Bor. The first design had both ends in one round (every 240, 16 h, 4 trains); after the review every train runs to Rumburk (coordinator, 28 Dec): the same 4 trains, every built value stays, and Nový Bor – Rumburk is no thinner than reality (real 7, typed 8 each way 12:00 – 20:00, before 6). Nový Bor 15:58 – Rumburk and Rumburk 15:12 are real only from Friday to Sunday. The form with two ends, siding included, is under To check.
- **R14 Ústí and R14 Pardubice are two lines:** vagonweb R14A (845.3 + 845.1) and R14B (one 845.3), no train marked as going through; by the minutes 40 and 34 min at Liberec.
- **L4** reverses at Mladá Boleslav hl. n. (Správa železnic's commentary lists the 3 min of Os 6004 – 6022): timed both ways. The 11:08 and 13:08 from Mladá Boleslav město leave at :14, and the trains in Rumburk at 9:18, 11:18 and 21:18 are there at :24 (they do not wait at Krásná Lípa really); every other minute between 6:30 and 21:30 is real (U8 is timed on them).
- **L2** also calls at Velký Grunov and Vlčí Důl-Dobranov on request (Os 6600 is their only train). The extra round Děčín 15:11 – Česká Lípa fits the stand at Děčín (the commentary lists 6608 / 6625 and 6625 / 6626; not proved): left out, once a day. Seen turns: 95 min at Děčín.
- **Reversals:** only L4 at Mladá Boleslav hl. n. At Turnov the lines from Praha, Liberec and Hrubá Skála come in at the Sychrov end and Malá Skála lies at the other, so R21, L3 and R14 go through. At Česká Lípa Srní and Mimoň are south, Nový Bor and Děčín north. R14 stands 2 min at Děčín hl. n. on its way from Děčín východ to Ústí and goes through.
- **Mimoň:** the tracks are one-way: 1 towards Česká Lípa, 2 away from it, joined by a curve north of the station. The L2 train comes in on 2 and round the curve onto 1 (113 tiles, no turn on the way).
- **R14 Ústí has no built part:** Česká Lípa – Mimoň would only double L2.
- Crossings: L2 at Brniště and Benešov, L2 × R14 at Karlov pod Ještědem and Česká Lípa, R14 at Rynoltice (no stop) and Benešov, L4 at Okna and Jedlová, R22 at Bělá pod Bezdězem and Nový Bor, L4 × R22 at Krásná Lípa, R22 × U8 at Chřibská (R22 does not stop). Rumburk: at most 2 at once with U8 and U28.

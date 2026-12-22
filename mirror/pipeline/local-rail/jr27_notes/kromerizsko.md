### JR2027: Kroměřížsko trains (jr27_kromerizsko.py, 22 Dec 2026)

Shared part, how to build and the checks: zlinsko.md.

| Card | Route | Every | Round | Trains | Real trains | Save |
|---|---|---|---|---|---|---|
| S4 (z-s4) | Kojetín – Kroměříž – Bystřice p. H. – Valašské Meziříčí – Rožnov p. R. | 60 | 4 h | 4 | Os 3927, 3932 | Os303/1 (2400): stops, no times, no trains |
| S43 (z-s43) | Kroměříž – Bystřice p. H. | 120 | 2 h | 1 | Os 3953, 3954 | Os303/4 (2623), 2 → 1 train |
| S43 Zborovice (z-s43z) | Kroměříž – Zborovice – Kroměříž – Bystřice p. H. | 120 | 4 h | 2 | Os 13913, 13914, 3952 | Os303/3 (2413) after the Built part |
| built part (z-s43z-built) | Kroměříž – Bystřice p. H. | 120 | 2 h | 1 | Os 13914, 3952 | Os303/3 (2413), 2 → 1 train |

- **S43, the turn at Bystřice is 4 min, not 64.** Trains that end at Bystřice: 5:27, 7:27, 10:27, 13:27 … 18:27, 22:28; trains that start there: 6:31, 7:31, 11:01, 13:31 … 18:31, 22:33. Between any two there is exactly
  one unit, so the :27 is the :31. The save pairs S:48 with S:31 and L:45 with L:31 (2 trains each). Paired as in reality, S43 is Kroměříž S:48 – Bystřice L:31 with one train, S43 Zborovice L:45 – S:31 with one
  (two with Zborovice). Three units, as in reality (14:48 → 15:31 → 16:48 → 17:31; 14:43 → 15:13 → 16:31 → 18:42).
- Dobrotice: the trains from Bystřice at L:31 stop there, those at S:31 don't. So the stop moves from Os303/3 to Os303/4 on the way back.
- The siding Kroměříž - odstavné stání is the owner's: kept, with its departure 8 min ahead. Both S43 lines stand there at once; it has two tracks, as now.
- **S43 Zborovice:** the owner's track ends at 5294,3203 (10 tiles of the branch are laid). Platform signs: Zborovice departures on track 5, trains from Zborovice to Bystřice on 3.
- **S4:** completed, not rebuilt. Its own shunts at Rožnov (in on 2, waypoint 5944,2968, out on 1) and Kojetín (in on 1j at 5195,3116, over 2, out on 1j at 5195,3117) stay as All off entries. The waypoint 5340,3168 (entry 5)
  becomes a stop at Hulín, track 7: the waypoint is on that track. Between Podhradní Lhota and Valašské Meziříčí the save has a passing loop (5684–5690, 3052/3053) and no station: Kunovice-Loučka, Police, Branky are to be built.
- S4 to Kojetín stands on track 4 at Kroměříž (save: 3), because S43 (S:42 – S:48) and S43 Zborovice (L:40 – L:45) are on 3 when it comes in at :41. At Hulín both S43 lines stay typed on 5, as in the save: the second takes a free track.
- Kojetín: S4 stands :54 – :03 on tracks of its own (1j, 2 at 5191,3117). M2 Vyškov (:17 – :19, :37 – :39) and R8 (:58 – :00) use 2 at 5189,3118 and 3. M2 does not stop at Kroměříž.
- **Minimum load:** the save's placeholder lines have 100 % at the ends; with a timetable the train would wait for a full load. The change lists set it to 0.
- S4 and S42 do not meet as one train at Valašské Meziříčí (S42 in :34, S4 out :36): no evidence of a split. Possible split at Hulín, once a day: Os 3964 Hulín 13:04 – Kroměříž has no other unit to come from than Os 3947.
- Not modelled: S4 short, early and late trains (17), S43 short trains (12), S43 Zborovice (4), Bystřice 7:31 – Zborovice. Sp8 (Brno – Frenštát, Sp 1783) runs on Saturdays: Sp303 stays empty.

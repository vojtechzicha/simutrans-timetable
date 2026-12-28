### JR2027: Jablonecko trains (jr27_jablonecko.py, 28 Dec 2026)

Shared part and checks: see `liberecko.md`.

| Card | Every | Minutes | Trains | Vehicles | State |
|---|---|---|---|---|---|
| L1 Liberec – Szklarska Poręba Górna | 60 | :35, :30 | 4 | 840 | only a piece of the station Liberec |
| L1 Dolní Polubný | 60 | :05, :44 | 3 | 840 | – |
| L12 Smržovka – Josefův Důl | 60 | :12, :26 | 1 | 840 | – |
| L31 + L18, the second car of L1 | 120 | Liberec L:35 (Železný Brod), S:35 (Plavy) | 3 | 840 | – |
| R21 Praha – Tanvald | 120 | Praha L:21, Tanvald L:57 | 4 | 2× 845 | built part |
| R21 built part, Praha – Turnov | 120 | L:21, Turnov S:44 | 3 | 2× 845 | save line 113: offset 22 → 21, trains 4 → 3 |

- **L31 + L18 ride with L1.** ČD's news of the timetable 2027 (vlakemjednoduse.cz, ceskedrahy.cz): the L18 pairs of 8:02, 14:02, 15:30 and 17:30 "run as direct trains from Liberec and to Liberec", some L31 trains too. Správa železnic's commentary (034, 035, 036): risky turns at Tanvald Os 2664 → 26211 and 2668 → 26213 (L1 → L31), L18's arrivals "with regard to joining L1", L31's departures "by the needs of
  uncoupling and coupling". Real cars: Liberec 13:35 and 15:35 → Železný Brod; 13:05, 14:35, 16:35 → Plavy. Typed: every L1 of :35 has a second car, in turn to Železný Brod and to Plavy, so L1 (every 60) finds a partner every hour, which the coupling needs (`fork-schedule.md`, Coupling). As two lines with one end each (L31, L18) the car would have to leave L1 at Liberec while L1 goes on to the same next stop. 3 cars, 6 h.
  Fleet: 4 + 3 + 1 + 3 = 11 of ČD's 15 cars of class 840.
- **L18 at Plavy:** back at S:13 (14:13, 16:13), not L:42 (17:42), which would run 6 min before R21.
- **R21 at Tanvald:** 2 h 01 min (in L:56, out L:57 two hours later). The only unit seen there did so (28 Nov 2026: R 1178, 11:56 → R 1151, 13:57). The design does not use the one-minute change.
- **Tanvald:** the car of L1 turns round; Liberec (Tanvald zastávka) and Železný Brod (Velké Hamry město) come in on the south side, Desná on the north side.
- **L12:** the extra round 14:42 / 14:56 fits the stand at Smržovka (the commentary lists the 3 min turn at Smržovka "twice in the afternoon"); an every-60 line cannot carry it.
- **L1 in Poland:** all twelve pairs run there only from 24 December to 12 March and from 24 May to 28 September. On other workdays the 7:35, 9:35, 11:35, 13:35 and 15:35 end at Harrachov and the 18:35 at Desná-Riedlova vila.
- **L1:** all 27 stations with Kořenov zastávka on request (four trains a day stop there, nothing else). Os 2622's 2026 train had a second car that stayed at Tanvald. Weekends and summer: more cars.
- **R21:** save line 113 has 4 trains for a round of 6 h. With four, one always stands at Mladá Boleslav hl. n. for its departure to Turnov, 2 h too long (22 Dec at 8:40 for 9:41, 28 Dec at 16:52 for 17:41): that is the one to take out. One taken out at Turnov would leave three departures without a train (review). By the learned running times (MB – Praha 87 min, really 68) a train is back at Praha hl. n. at S:50 and at Praha-Malešice about L:05 for its slot L:10: 3 trains work, with 5 min. Under To check.
- **Os 26260** Železný Brod 14:14 – Tanvald (Arriva, new in 2027): left out, one train a day.
- Line numbers: Liberec L1 Tanvald L31 Železný Brod, Liberec L1 Tanvald L18 Plavy, and the same back. The two `??` that stay only say that a card called L31 also has L1 and L18.

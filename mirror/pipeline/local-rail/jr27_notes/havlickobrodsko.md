### JR2027: Havlíčkobrodsko trains (jr27_havlickobrodsko.py, 22 Dec 2026)

Shared part `jr27_vysocina.py` (copy of `jr27_hkk.py`: reads the full export of 22 Dec 2026 itself). `python3 jr27_havlickobrodsko.py [--changes] [--write]`; the kraj check `python3 jr27_vysocina.py [--inventory]`:
454 workday trains, 177 on the five pages' cards, 176 on other pages, 101 left out with a reason (17 of them are 256, run by S31). Change lists: `python3 -X utf8 registers/VYS/try_changes.py --steps`. The draft of 12 Dec: `_snapshots/vys-2026-12-22/`.

| Card | Every | Minutes | Trains | Vehicles | State |
|---|---|---|---|---|---|
| 237 Havlíčkův Brod – Humpolec | 120 | Havlíčkův Brod L:15, Humpolec S:03 | 1 | 841 | no track (Os237 empty; station Slavníč stands alone) |
| 250 Havlíčkův Brod – Žďár | 120 | Havlíčkův Brod S:13, Žďár L:07 | 1 | 841.2 | track and stations there: change list for Os250/1 (line 1517) |
| 250 peak | 480 | Havlíčkův Brod 14:44 (344), Žďár 15:34 (394) | 1 | 841.2 | a new line, all there |

- **250:** real 12–20 h: 5 out (12:13, 14:19, 14:44, 16:13, 18:13), 4 back (13:07, 14:34, 15:34, 17:07); typed 5 and 5 with 250 peak (8759 → 8766, a real unit round of every workday; ruling of 23 Dec). The 250 train cannot take it (on the way 14:13 – 14:51). One train every 90 min would give 5 – 6 each way without a second train, but with turns of 7 – 8 min and off the real minutes: not taken.
  Pohledští Dvořáci (only peak and early trains stop) is a request stop of the pattern trains (`with_stops`), because the save serves it and no other line does.
- **Tracks (save of 22 Dec):** Havlíčkův Brod 1 (250 L:44 – S:13, 237 S:44 – L:15), 2 (250 peak, 6 h 32 min of 8 h), 7 stays free for 238 (:50 – :10) between the 225 stands; Žďár 4 (free; reached from the west by a route search on the track graph), Pohled out on 4 at 3637,2779 (two tracks have number 4; the save's waypoint 3 stood at its end). Havlíčkův Brod has choose and P signals: a train takes another free track when its own is taken.
- **Units (vagonweb 2027):** 15963 → Sp 1913 and Sp 1904 → 15964 (237 and 227 Sp share railcars), 24920 → 8760 → 8761 → 8768 (257 and 250), 8759 → 8766. Single links, no pattern: named on the cards, not joined.
- By reference: r9, r9-jihlava, r9-hb (Trains: long distance), l212h (Trains: PID). 225 is on Jihlavsko since 23 Dec, S20 on Kutnohorsko.

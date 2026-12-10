## Praha – Brno – Břeclav and LE Bratislava on JR2027 (jr27_ld_brno.py, Trains long distance)

Helpers in jr27_ld_util.py (own process only): FULL names for JR2027 abbreviations (Brno-Kr. Pole, Žďár n.S. …), commercial categories, pseudo line numbers 'RJ' / 'LE' / 'EC-<carrier>' for trains without a CIS line number (coverage scoping), foreign() (foreign end as the game has it: real time at the data's first foreign point, +10 min per further game station; points the game lacks — Hohenau, Zebrzydowice, Lúky pod Makytou — are left out but their time is the base) and depot() (synthetic 15-min depot runs).

| Line | Trains | Every | Vehicles |
|---|---|---|---|
| R9 (built) | R 1417 / 1434, RegioJet from 13 Dec 2026; Praha-Malešice (empty runs of R 1401 out, R 1438 in), Brno odstavné nádraží 15 min | 120 | 5 (was 6) |
| R9 Jihlava (new, 10 Dec 2026) | R 1419 / 1426, real 66-min Jihlava město turn; Praha-Malešice (empty runs of R 1403 out, R 1432 in) | 120 | 4 |
| R9 Havlíčkův Brod (built, card r9-hb) | R 1447 / 1442, real 4-min Havlíčkův Brod turn | 240 | 1 (was 2) |
| R19 (built) | R 869 / 866, real Praha Jih runs | 120 | 5 |
| Ex3 Budapest | EC 281 / 278, Praha Jih runs, Kúty – Bratislava – Budapest | 120 | 5 |
| Ex3 Wien | rj 255 / 252, Praha Jih runs, Wien Hbf from Břeclav | 120 | 5 |
| RJ Budapest | RJ 1035 / 1034, Praha-Malešice runs, Wien – Budapest-Déli | 240 | 3 |
| RJ Bratislava | RJ 1043 / 1048, Praha-Malešice runs | 240 | 3 |
| LE Bratislava (built) | LE 1245 / 1246, Praha turn 20 min (return later than real) | 480 | 2 |

- R9 in JR2027: RegioJet, Praha hl. n. :02 every hour alternating Brno (odd hours) and Jihlava (even hours; the card R9 Jihlava, owner 10 Dec 2026: "I expect full R9 to be in"; no train in the save of 2 Dec goes to Jihlava, Os225 and Os224/1 are empty placeholders). RegioJet's only R9 empty runs are Praha-Vršovice – Praha-Malešice (R 1401, 1403 in the morning, 1432, 1436 in the evening, 7 min); Praha Jih has ČD trains only; R 1401 and 1421 end at Brno dolní nádraží. Owner, 10 Dec 2026: both R9 lines wait at Praha-Malešice (RegioJet; ONJ is ČD's), at Jihlava in the station, and in Brno at odstavné nádraží for now, not at Brno hl. n. **Open: where RegioJet waits in Brno** (arrives :40, leaves :20; Zdopravy of 18 Nov only says one extra set is used because of the short Brno turns). R9 no longer stops at Křižanov (the save line has it as a stop).
- The stop before Brno hl. n. is timed on every leg into Brno (owner rule); Brno keeps its real stay.
- Save lines: R09/1 = 50, R09/2 = 2639, R19/1 = 35, Ex3/2 = 2636 (Budapest) and 1897 (Wien), RJ2/1 = 1899, RJ2/2 = 2637, LE2/1 = 2638. The save's depot stops are "Praha ONJ - skupina A/C" and "Brno - odstavné nádraží Jih, koleje A" (the save check does not equate them with the card's names).
- Works: none found for these trains (CIS 2027/2026-12 change files; no 2027 ČD works PDFs for KJŘ 010, 250, 260, 300, 330, 340 on 2 Dec 2026).

### JR2027: Třebíčsko trains (jr27_trebicsko.py, 22 Dec 2026)

Shared part and checks: see `havlickobrodsko.md`. No track of these lines is in the save (Brno – Troubsko only).

| Card | Every | Minutes | Trains | Vehicles |
|---|---|---|---|---|
| 240 Jihlava – Třebíč | 120 | Jihlava L:55, Třebíč S:17 | 2 | 814 |
| 240 Zastávka: Zastávka u Brna – Třebíč – Jihlava and Zastávka u Brna – Třebíč | 120, one round of 8 h | Zastávka S:17 (Jihlava) and L:16 (Třebíč); Jihlava S:43; Třebíč L:44 and S:36 | 4 | 843 + 043 + 843 |
| R54 Brno hl. n. – Třebíč (Sp) | 120 | Brno S:44, Třebíč S:17 | 2 | 843 + 043 + 843 |

- **Two circuits, as the units run (vagonweb 2027):** 814: 14819 → 14824 → 14839, 14818 → 14829 → 14828. 843: 22825 → 22820 → 22829 → 22828 → 22837; 22822 → 14831; 14825 + 22833 is one train through Třebíč. The draft's one circuit (814 and 843 minutes mixed, 4 trains) is gone.
- **240 leaves Jihlava at L:55** (real 15:55), not L:42 (real 13:42): at L:42 it meets the through train of 240 Zastávka between Bítovčice and Přímělkov (found with `check_track.py` over all lines); at :55 they cross at Luka nad Jihlavou.
- 240 Zastávka at Třebíč: the S:36 entry is Terminal (the train turns), the L:44 entry Regular (it comes from Jihlava).
- **Counts 12–20 h:** Jihlava – Okříšky real 6 / 5, typed 8 / 8 (every 2 h only would be 4); Třebíč – Zastávka real 6, back 7 (two of them only to Náměšť), typed 8 / 8. The through round costs one train more than Zastávka – Třebíč alone and gives Jihlava – Třebíč the real hourly peak.
- **R54:** real trains only 14:44 and 16:44 out, 5:08 and 6:04 back. The way back is made up from Sp 1927 (`make()`): L:08 is R11's minute, S:04 meets the Os from Zastávka; S:17 waits 5 min at Studenec for R11 and meets the other R54 at Zastávka u Brna. The real unit of 14:44 goes on as Os 22835 (16:36 to Zastávka).
- Crossings of all lines: `check_track.py` over the five pages, 225, 212, S20, R9, S81, S31, S3, S4: no flag but S31 × R9 (different routes) and the two R54 at Zastávka.

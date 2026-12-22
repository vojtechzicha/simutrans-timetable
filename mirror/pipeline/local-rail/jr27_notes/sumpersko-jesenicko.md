### JR2027: Šumpersko · Jesenicko trains (jr27_sumpersko_jesenicko.py, 22 Dec 2026)

Shared part `jr27_olk.py`; how to build and the checks: olomoucko.md.

| Card | Route | Every | Round | Trains | Real trains | Save |
|---|---|---|---|---|---|---|
| M1 (lm1) | Nezamyslice – Olomouc – Šumperk – Kouty | 60 | 6 h | 6 | Os 3732, 3731 | Os301 (1152): trains 4 → 6 |
| M10 Velké Losiny (lm10v) | Olomouc – Šumperk – Velké Losiny (Sp) | 480 | 8 h | 1 | Sp 2442, 2441 | Sp290/1 (2491): every 120 → 480 |
| M6 Jeseník (lm6j) | Šumperk – Hanušovice – Jeseník | 120 | 6 h | 3 | Os 3609, 3606 | not built (track to Bludov and a stub) |
| M6 Hanušovice (lm6h) | Šumperk – Hanušovice | 120 | 2 h | 1 | Os 3659, 3662 | not built |
| M62 (lm62) | Hanušovice – Staré Město p. S. | 240, four departures | 4 h | 1 | Os 13664 – 13671 | not built |
| M61 (lm61) | Lipová Lázně – Javorník | 60 | 2 h | 2 | Os 13616, 13619 | not built |

- **M1:** the round needs 6 trains (2 h 24 min out, 2 h 32 min back, 44 and 20 min turns, as the real ones).
- **M10 Velké Losiny:** the save's line had one train and every 120, which one train cannot run. The real train is once a day, so every 480 on the real minutes; it waits at Olomouc on the sidings (made-up legs `M10 in`, `M10 out`).
- **M62:** every 60 was up to 11 min off; every 240 with the four real departures of the afternoon is exact, with the same one train.
- **Bludov is no reversing station:** the lines form a triangle (Bludov-Sudkov, Bludov-Chromeč in the data; the same in the save's track). The long stays there are crossings. Timed both ways on both M6 lines.
- To build, found with the minute tables: Bludov needs four passenger tracks (S:36: M6 both ways, M1, M1 Zábřeh; track 4 has no platform), Hanušovice five (L:55 – :59), Jeseník three (S:57, every 4 h).
- Tracks at Šumperk: 1z R12 and M6 Hanušovice, 2z / 3z M1, 4z M6 Jeseník and M1 Zábřeh, 5 M20.
- Weekend-only: M14 Petrov – Sobotín (Os291/2, 2496, stays empty), M65 Mikulovice – Zlaté Hory.
- Vehicles (vagonweb 2026): M1 640.2 (the save's four are 640), M10 640, M6 848 and 810, M61 and M62 810.
- **Crossings of M6 Jeseník with itself:** Bohdíkov (S:57 – :59) and Horní Lipová (L:56 – :59), timed both ways; two tracks to build at both and at Branná.
- Order of typing: M1 together with M10 Velké Losiny (it stands on Šumperk 2z), both before R12 and R12 Jeseník (Zábřeh 4).
- M1 is timed at Bludov towards Nezamyslice (:37, 4 min, M1 Zábřeh or R12), M10 Velké Losiny at Petrov on the way out (3 min).
- Works 2027: Olomouc – Blatec 11 Aug – 30 Nov (M1), Hanušovice – Dolní Lipka 4 – 24 Oct (025).

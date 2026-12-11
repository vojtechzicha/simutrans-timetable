## West of Praha and R24 (JR2027, `jr27_ld_west.py`, Trains long distance)

From build_beroun.py and build_s5.py; JR2027 Mon–Fri 11–15 Jan 2027.
- R16 (R 762 / 771) cut at Rokycany: Praha :04 (was :05), Rokycany :33; Beroun timed. 3 vehicles.
- Ex6 Cheb (IC 560 / 561, cut at the Rokycany passing minute): Vysočany S:15, Praha S:35, Rokycany S:10. 2 vehicles.
- Ex36 München (EC 352 / alex 357; card id ex6m, Ex6/1 in the save; named Ex36 since 10 Dec 2026): from JR2027 the trains start and end at Praha-Holešovice, not Vysočany; CIS line 36 or none,
  so load() builds the Rokycany copies by train number (35x / 36x, 55x / 56x). Holešovice L:16, Praha L:35, Rokycany L:10. 2 vehicles.
- R26 (R 1172 / 1171, Malešice depot runs from raw): Malešice L:02 → Praha L:13, out L:22; back Praha S:29 → Malešice S:48.
  The depot run now meets the next departure: 3 vehicles (2026: 4).
- R24 (R 1226 / 1229): back to Praha Masarykovo nádraží (L:00, in S:53, real 7-min turn); no Výstaviště stop. 2 vehicles.
  Hostivice timed both ways for the transfers (L:28 / S:28; owner, 11 Dec 2026), as S5 and R45 on Trains PID.
- Save lines: R16/1 = 91 (Beroun towards Rokycany typed 2, sheet 52), Ex6/2 = 107, Ex6/1 = 2649, R26 = 224 (0 vehicles), R24 = 145.

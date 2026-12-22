### JR2027: Opavsko · Hlučínsko trains (jr27_msk_opavsko.py, 22 Dec 2026)

Shared part `jr27_msk.py`; how to build and the checks: msk_frydecko-tesinsko.md.

| Card | Route | Every | Round | Vehicles | Real | Save |
|---|---|---|---|---|---|---|
| R61 (o-r61) | Ostrava-Svinov – Opava – Krnov | 120 | 4 h | 2 | Sp 1614, 1617 | new line |
| S13 (o-s13) | Opava – Hradec nad Moravicí | 60 | 1 h | 1 | Os 23474, 23475 | Os315 (1321) |
| S11 NAD (o-s11n) | Opava – Hlučín, bus | 60 | 3 h | 3 | 140/61, 140/76 | new |
| S12 NAD (o-s12n) | Opava – Chuchelná, bus | 60 | 2 h | 2 | 140/59, 140/78 | new |
| NAD Kouty (o-s11k, new) | Kravaře, Nádražní – Kouty, bus | 60 | 1 h | 1 | 140/63, 140/74 | new |
| S11, S12 (o-s11, o-s12) | trains, after the works | 60 | 2 h / 1 h | (2, 1) | Os 13423 …, 13473 … | placeholders Os317/1, /2 |

Long distance referenced: RJ Opava.

- **R61:** the L:14 slot at 13:14 is Sp 1612 (to Opava, 13:36) + Os 3466 (13:40 – 14:13): one train with two numbers. The 2 Dec design listed both as extras. Reverses at Opava východ (real and in the save).
  Vehicles: not published (vagonweb has no 2027 page for 1613, 1614); ČD's plan is battery units from January 2027.
  R61 and S19 meet at Krnov at 4 and 6 min (:13 → :17, :38 → :44); one unit round would need 3 trains instead of 4. No evidence, so apart. 2026: Sp 1614 a CityElefant 471 (it came from Český Těšín and ended at Opava), Os 3524 an 814.
- **Line 900140 (JDF, 13 Dec 2026 – 11 Dec 2027): ČD Bus a.s.**, 100 trips: `data/raw/nad140/900140_2026-12-22.json`. The minutes are those of the ČD works timetable cz-k317-2027vyluka01.
  The Kouty shuttle runs on workdays 5:40 – 15:09 (3 – 4 trips each way after 12:00), so it has a card. Bus rule: typed a minute earlier at the ends (2 Dec: the real minute).
- **S11 track is complete to Hlučín** (save track layout), so no line has to be built for after the works. **But Opava východ needs a sixth track then:** S11 stands there :10 – :40 every hour, and all five are taken in that time (S2 3, S10 long 5, S13 short 5, R27 and R61 on 2 and 4 at S:19 – :28 and L:32 – :41).
- The shared rail builder and `kraj/build.py` call the buses "trains needed" on these three cards.
- **The buses' vehicles** (seznam-autobusu.cz, read in Chrome on 22 Dec 2026): the records are under line "ND ČD" of the ČR page (`/vypravenost/cr/vypis?linka=ND ČD&datum=<day>`), not under 900140, 140 or
  S11 (all empty). Every workday 28 Sep – 22 Dec 2026 read; the last with this service is 25 Nov 2026 (observer ezolandCZ), so none since the new timetable of 13 Dec. Courses 1, 2, 3 = Opava – Hlučín and
  4, 5 = Opava – Chuchelná, the same 3 + 2 buses as the cards need; 7, 9 and 14 were extra buses to Hlučín. Nothing names the Kouty shuttle.
  Used: 7B3 9519 (course 1, 25 Nov), 9B5 5077 (2, 13 Nov), 7B5 3457 (3, 12 Nov), 7B3 9804 (4, 25 Nov), 7B5 3460 (5, 25 Nov); Kouty, chosen: 9B5 6033 (9, 25 Nov). The bus seen most often on course 5 until 12 Nov,
  8M3 9123 (Crossway LE LINE 12M Hybrid), belongs to Hradec Králové and ran at Kolín on 16 Dec. All others are from the Šumperk depot.
- **Pak, to draw** (paint of VZ-MHDVyskov-Crossway_LE_Line_12M-vydosbilomodra): Irisbus Crossway LE 12,8M, Irisbus Crossway LE 12M and SOR C 12 in ČD Bus's white with blue; the CVR BusTec paint of 7B5 3460.

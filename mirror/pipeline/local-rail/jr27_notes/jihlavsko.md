### JR2027: Jihlavsko trains (jr27_jihlavsko.py, 22 Dec 2026)

Shared part and checks: see `havlickobrodsko.md`.

| Card | Every | Minutes | Trains | Vehicles | State |
|---|---|---|---|---|---|
| 227 Sp Havlíčkův Brod – Dačice město | 120 | Havlíčkův Brod L:03, Dačice město L:06 | 2 | 847 | track to Jihlava město |
| 227 Sp built part, to Jihlava město | 120 | Havlíčkův Brod L:03, Jihlava město S:31 | 1 | 847 | to type into the empty Sp227/2 (1521) |
| 227 Jihlava město – Slavonice | 120 | Jihlava město S:29, Slavonice L:26 | 3 | 847 | no track |
| R11 Brno – České Budějovice | 120 | Brno hl. n. L:44, České Budějovice S:02 | 5 | 754 + 4 coaches | track only Jindřichův Hradec – Veselí and in Brno |

- **227 Sp and 227** reverse at Kostelec u Jihlavy (vagonweb): timed both ways. Unit rounds of 2027 as designed: 1911 → 1910 → 1915, 1913 → 28316, 28308 → 28307 → 28318, 28325 → 28314 → 28313.
- **Parting and joining at Jihlava** (vagonweb 2027): Sp 1915 is two 847, the second goes on as Sp 1933 to Znojmo; Sp 1930 from Znojmo joins Sp 1900. Once a day. Not typed (coordinator, 22 Dec): it needs a line every 480 beside a line every 120, 227 Sp would wait at both coupling stations every 2 h, and the unit
  for Dačice stands in front at Jihlava and leaves first (17:26, the other one 17:34 after R11 from Brno has come in at 17:33), so the Sp line would have to lead, which is the order in which a primary that has left alone hands its slot on (`fork-schedule.md`, Coupling). Values if it is ever tried: Sp Znojmo every 480: Havlíčkův Brod
  offset 3, Jihlava towards Znojmo offset 34, Znojmo offset 232, Jihlava towards Havlíčkův Brod offset 335; one train; "Couple with 227 Sp" at Havlíčkův Brod and at Jihlava towards Havlíčkův Brod.
- **R11:** Brno end at Brno odstavné nádraží (15 min, as R9 and R19) because 1 h 30 min is too long for a platform at Brno hl. n. Engine change 754 / 362 at Jihlava, where the train also reverses. R 656 was seen with all coaches on to Plzeň (R 626, R31); R31 is Jihočeský / Plzeňský, not typed here (coordinator); under To check: 7 trains instead of 5 as one line.
  R11 trains cross at Krahulov (one waits 2 min there without a stop), Kostelec u Jihlavy and Jindřichův Hradec. No built part any more (Jindřichův Hradec – Veselí: 2 trains standing).
- **Jihlava město** has four tracks; with 227 and 227 Sp complete, 227 (S:29 stand), 227 Sp, 225 and R9 Jihlava are there at once around :28 – :31. With the built part only three.
- 225 (Trains: PID, `l225`, built, marked 11 Dec) is shown on this page by reference since 23 Dec: 6 of 9 stations in okres Jihlava.
- Works 2027: `registers/VYS/2026-12-22/works_2027.md` 1.1. The closure Jihlava – Jihlava město (five months, announced in spring 2026) is not in the approved plan: not on the page.

### JR2027: Chebsko trains (jr27_chebsko.py, 28 Dec 2026)

Shared module, how to build and checks: see `karlovarsko.md`.

| Card | Every | Round | Trains | Real trains behind it | Save of 28 Dec |
|---|---|---|---|---|---|
| 148 Selb-Plößberg (os-selb) | 120 | 4 h | 2 | 20880, 20881 | – |
| 148 Aš město (os-asmesto) | 120 | 4 h | 2 | 17208, 17225, 17248, 17209 | – |
| 147 Bad Brambach (os-brambach) | 120 | 2 h | 1 | 20988, 20989 | – |
| 146 Luby u Chebu (os-luby) | 480, 4 departures | 8 h | 1 | 27208, 27209, 27212 – 27217 | – |
| R33 (r33) | 120 | 2 h | 1 | 5286, 5289 | – |
| 178 Mariánské Lázně (os-ml-cheb) | 120 | 2 h | 1 | 7359, 7362 | – |
| Ex6 (ex6-cheb) | 120 | 8 h | 4 | 560, 561 | Ex6 (107), 2 trains |

- **148 Aš město:** one round for the trains Cheb – Aš město (two real pairs in the afternoon) and the shuttles Aš – Aš město. The other minutes of the pair (Cheb 14:54, Aš město 14:33) close as well; 16:50 / 16:29 cross each other at Františkovy Lázně in the same minute as the real ones.
- **146 Luby u Chebu:** three real trains out and four back between 12:00 and 20:00 at uneven minutes: exact, every 480. Every 120 (from Cheb S:00) moves the 14:46 and the 15:26 by about 45 min and saves nothing.
- **Units (vagonweb 2027):** 148 has 810: 17222 → 17207 → (Cheb 15:09 – 16:50) → 17208 → 17225, the round of the card. In reality a second unit runs 17206 → 17223 → 17224 → 17209 between 14:54 and 17:05: 2 trains, as here. 178: 7360 → 7359 → 7362 → 7361, one 650.2, the round of the card. 146: 27213 → 27214 → 27215.
- **R33** is the number of the printed table (code 33). From 20 March to 14 May 2027 the data has other trains (28080 – 28093, from Cheb L:04).
- **Ex6:** Praha hl. n. towards Vysočany has no time, as in the save.
- **7360, 7362 and four more trains Mariánské Lázně – Cheb** are two records (mostly Monday to Thursday, and Friday) with the same minutes; `merge_variants()` takes them.

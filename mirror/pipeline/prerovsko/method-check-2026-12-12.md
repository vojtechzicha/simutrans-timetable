# Method check, Přerovsko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. Every licence of `scope.json` was read from the version valid on the day; the trip counts equal `scope.json`. No trip runs on the Tuesday and not on every other workday of that week. Short detours (Hranice centre, 13 – 18 / 31 Dec) are read from the regular versions; the 940 Kojetín detour (to 30 Jun 2027) is modelled. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00. Most lines here have no repeating minute: they are typed at every real departure of one window of their interval (240 or 480), or as the real chain of one bus, each leg reading only trips with the same ends.

## Summary

- 59 lines of the sheet: 50 with Simutrans lines; 925108, 925115, 926005, 926013 on the cards of 925101, 925105, 926002, 926003; unmodelled 925111, 925112, 926006, 926007, 927007 (every stop on a modelled line). 78 Simutrans lines, 106 buses.
- 219 timed legs: 211 pass Step 4, 8 do not: 925101 101 + 108 nemocnice Přerov, nemocnice brána (FEWER); 925101 108 + 101 nemocnice Přerov, nemocnice brána (FEWER); 925102 102 Lipnická Přerov, Vinary, restaurace (FEWER); 925102 102 Lipnická Přerov, autobusové nádraží (FEWER); 925102 102 Lipnická Přerov, Vinary, restaurace (FEWER); 517 517 + 520 Lipník nad Bečvou, železniční stanice (FEWER); 942 942 Přerov, autobusové nádraží (FEWER); 942 942 Kostelec u Holešova, Karlovice, restaurace (FEWER). Each is explained under its line (off-pattern trips of the same road read by the leg).
- Coverage: 487 stops served 13:00-19:00, 485 on a line here; exceptions: Olomouc, autobusové nádraží (The end of the 512 13:58 and start of the 15:35; the Olomouc bus station is on the Olomouc city sheet.); Milotice nad Bečvou, u kaple (A stop on two 535 school trips in Milotice; the village's other stop, E-TECHNIK, is on 536 Milotice.).
- branch_check: 0 legs read at a midpoint. path_check: 13 Simutrans lines with slots whose trip takes another road (102 strojírny, 106, 503, 511 Brodek, 512, 515, 515 Kozlov, 533, 536, 539, 928, 941, MHD Hranice 8); every such trip is named in its leg's note ("Other roads"). passing_check: EACH WAY on 925101, 925102, 503, 516; ONE WAY on 535, 925103, 510, 511, 926002, 940, 944, 941, 925104, 925108, 943, 501, 928, 925106. Each is explained under its line.
- Typed check (`scripts/typed_check.py`, `audit-typed.txt`): typed slots in their windows with no real trip within 3 min: 0; real trips typed by two Simutrans lines: 0. Outside the windows the repeats of a pattern are approximate (listed there).
- The longest stop list has 106 entries (the limit is 255).
- No owner checks: every choice below is settled by a rule.

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 101 Kozlovice | 60 | 1 | 2 | 5.5 (from 13:00) | 29 |
| 101 + 108 nemocnice | 240 | 1 | 1.5 | 5.5 (from 13:00) | 31 |
| 108 + 101 nemocnice | 240 | 1 | 1 | 5.5 (from 13:00) | 26 |
| 102 | 120 | 3 | 3 | 6.5 (from 14:50) | 20 |
| 102 strojírny | 120 | 3 | 3 | 6.5 (from 14:50) | 26 |
| 102 Lipnická | 240 | 1 | 1 | 6.5 (from 14:50) | 24 |
| 103 | 120 | 2 | 3 | 5 (from 13:10) | 20 |
| 103 Henčlov | 120 | 2 | 3 | 5 (from 13:10) | 30 |
| 104 | 30 | 2 | 4 | 4 (from 13:00) | 25 |
| 105 | 15 | 3 | 4 | 4 (from 13:50) | 36 |
| 115 + 105 Dluhonice | 120 | 1 | 1 | 4 (from 13:50) | 39 |
| 106 | 30 | 1 | 4 | 4 (from 13:00) | 11 |
| 107 | 240 | 1 | 1.5 | 2 (from 13:10) | 26 |
| MHD Hranice 1 | 60 | 1 | 2 | 2.5 (from 15:00) | 26 |
| MHD Hranice 2 + 5 | 90 | 1 | 2 | 2 (from 13:40) | 30 |
| MHD Hranice 3 | 90 | 1 | 2 | 2.5 (from 13:00) | 23 |
| MHD Hranice 4 | 240 | 1 | 1 | 2 (from 14:00) | 21 |
| MHD Hranice 4 + 3 | 240 | 1 | 2.5 | 2 (from 14:00) | 31 |
| MHD Hranice 8 | 240 | 1 | 1 | 1 (from 13:00) | 28 |
| 403 | 240 | 2 | 1 | 1.5 (from 14:20) | 66 |
| 403 Tovačov | 480 | 1 | 0.25 | 1.5 (from 14:20) | 33 |
| 501 | 240 | 2 | 1.5 | 3 (from 14:30) | 58 |
| 502 | 240 | 1 | 1.5 | 2 (from 13:40) | 29 |
| 503 | 240 | 2 | 1.5 | 3 (from 14:10) | 55 |
| 510 | 240 | 1 | 1.5 | 2.5 (from 13:20) | 27 |
| 512 | 480 | 1 | 0.75 | 1 (from 13:40) | 64 |
| 514 | 240 | 2 | 1.5 | 2.5 (from 13:20) | 30 |
| 515 | 240 | 1 | 1 | 2 (from 13:00) | 39 |
| 515 Kozlov | 480 | 1 | 0.5 | 2 (from 13:00) | 74 |
| 516 | 240 | 2 | 1.5 | 2.5 (from 14:10) | 40 |
| 518 | 480 | 1 | 0.75 | 2 (from 13:00) | 32 |
| 523 | 240 | 1 | 1.75 | 2 (from 13:00) | 25 |
| 511 Krčmaň | 240 | 1 | 1 | 3.5 (from 13:30) | 39 |
| 511 Brodek | 240 | 1 | 1 | 3.5 (from 13:30) | 36 |
| 511 Císařov | 480 | 1 | 0.25 | 3.5 (from 13:30) | 31 |
| 513 | 480 | 1 | 1 | 2 (from 13:30) | 40 |
| 522 | 240 | 2 | 1 | 3 (from 15:40) | 62 |
| 522 Týn | 480 | 2 | 0.75 | 3 (from 15:40) | 15 |
| 517 + 520 | 480 | 1 | 1.12 | 1.5 (from 13:00) | 37 |
| 517 | 480 | 1 | 0.5 | 1.5 (from 13:00) | 25 |
| 520 | 240 | 1 | 0.5 | 2.5 (from 13:40) | 55 |
| 519 + 520 | 480 | 1 | 1 | 2 (from 15:30) | 37 |
| 519 | 240 | 1 | 1.25 | 2 (from 15:30) | 30 |
| 524 | 480 | 1 | 0.25 | 1 (from 14:10) | 15 |
| 521 | 480 | 1 | 0.25 | 0.5 (from 13:00) | 45 |
| 944 | 480 | 1 | 0.25 | 3.5 (from 13:10) | 60 |
| 944 Žákovice | 480 | 1 | 0.88 | 3.5 (from 13:10) | 55 |
| 940 Vlkoš | 240 | 1 | 1.5 | 6.5 (from 13:00) | 20 |
| 940 | 480 | 1 | 0.5 | 6.5 (from 13:00) | 64 |
| 940 Kojetín | 240 | 1 | 1.5 | 6.5 (from 13:00) | 23 |
| 941 | 240 | 2 | 2 | 3 (from 13:00) | 37 |
| 942 | 480 | 1 | 0.75 | 1.5 (from 13:00) | 34 |
| 943 | 240 | 2 | 1.75 | 2.5 (from 13:20) | 63 |
| 943 Turovice | 480 | 1 | 0.25 | 2.5 (from 13:20) | 31 |
| 531 | 480 | 1 | 1 | 1.5 (from 13:10) | 40 |
| 532 | 480 | 1 | 1 | 1.5 (from 13:00) | 35 |
| 533 | 480 | 1 | 0.75 | 2 (from 14:00) | 28 |
| 533 Luboměř | 480 | 1 | 0.25 | 2 (from 14:00) | 63 |
| 534 | 60 | 1 | 2 | 2 (from 14:30) | 26 |
| 535 | 480 | 2 | 0.5 | 4 (from 13:00) | 52 |
| 535 Poruba | 480 | 1 | 0.25 | 4 (from 13:00) | 53 |
| 535 Nejdek | 240 | 2 | 1 | 4 (from 13:00) | 35 |
| 536 | 480 | 1 | 0.5 | 4 (from 13:20) | 39 |
| 536 Hluzov | 480 | 1 | 0.25 | 4 (from 13:20) | 22 |
| 536 Milotice | 480 | 1 | 0.25 | 4 (from 13:20) | 21 |
| 537 | 480 | 2 | 0.5 | 2.5 (from 14:00) | 32 |
| 537 Provodovice | 480 | 1 | 0.25 | 2.5 (from 14:00) | 35 |
| 538 | 480 | 1 | 0.75 | 2.5 (from 13:50) | 40 |
| 539 | 240 | 2 | 1.5 | 3 (from 14:10) | 40 |
| 539 Rakov | 240 | 2 | 1 | 3 (from 14:10) | 30 |
| 928 | 480 | 2 | 1 | 3 (from 14:20) | 42 |
| 928 Partutovice | 240 | 2 | 1 | 3 (from 14:20) | 30 |
| 929 | 480 | 1 | 0.88 | 1.5 (from 14:10) | 41 |
| 949 | 240 | 2 | 1 | 2 (from 13:00) | 46 |
| 949 Kelč | 240 | 2 | 1 | 2 (from 13:00) | 36 |
| 950 | 240 | 2 | 1 | 2 (from 13:00) | 45 |
| 920930 | 480 | 1 | 0.5 | 1.5 (from 13:30) | 60 |
| 920930 Opava | 480 | 1 | 0.5 | 1.5 (from 13:30) | 125 |

## Buses that change line

Every terminus was read: Navaznosti.txt rows of every licence (M "navazuje" rows here are connections, the trip runs on past the stop or names two onward trips, except where noted), arrivals of one line followed by departures of another at every end stop (also against every other licence of the national export: `cross` scan), and stops where one line only arrives and another only leaves. Přerov, autobusové nádraží, Hranice, autobusová stanice, Lipník and Bystřice are hubs: timing alone is no evidence there. The national `interline.py` pairs town-JDF stops by bare names ("aut.nádr." in Přerov with Děčín and Jindřichův Hradec): its Přerovsko pairs are false.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 926002 → 926005 | Hranice, Lhotka, náves | 2 arrives, 5 leaves, same minute, 14:40, 16:00, 18:34; 5 only leaves Lhotka. | Yes: MHD Hranice 2 + 5. |
| 926004 ⇄ 926003 | sídliště kapitána Jaroše, Schäfer | M row 926004/11 → 926003/13 (13:33, 0 min); 003/16 arrives Schäfer 14:25, 004/15 leaves 14:25. | Yes: MHD Hranice 4 + 3 (the bus's chain). |
| 926007 → 926003 / 926002 | Hranice, Schäfer | 2-stop 7 trips bus station → Schäfer 15:04 → 2 at 15:06, 17:08 → 3 at 17:11. | Yes, as the untimed leg of MHD Hranice 3; 7 itself unmodelled. |
| 925115 → 925105 | Přerov, Dluhonice, točna | 15 arrives 12:22, 14:22, 18:52; 5 leaves 12:27, 14:27, 18:57; only these. | Yes: 115 + 105 Dluhonice. |
| 925101 ⇄ 925108 | Předmostí, škola; nemocnice brána | 13:45 → 13:45, 14:15 → 14:15, 14:11 → 14:13, 14:46 → 14:50; no fixed order. | As two real chains (101 + 108, 108 + 101); the rest off the pattern. |
| 517 ⇄ 520 | Lipník, autobusová stanice | 517 arr 14:00 / 15:55 → 520 14:05 / 15:57; 520 arr 14:25 → 517 14:50. | Yes: 517 + 520 (the bus's chain). |
| 519 → 520 | Dolní Újezd, kostel | 519 arrives 15:17, the only departure is 520 15:30. | Yes: 519 + 520. |
| 520 → 519 | Lipník, železniční stanice | Only by elimination (520 loop ends 15:24, 519 leaves 16:00). | No. |
| 926008 → 926004 | Hranice, autobusová stanice | 8 ends 16:08, 4 shuttle starts 16:30 (once). | No. |
| 925102 → 925112, 925103 → 925112 | Vinary, Lověšice | 17:54 → 17:55, 18:52 → 18:55; 17:50 / 18:46. Evening network. | No (112 unmodelled). |
| 501 → 920500 (Olomoucko) | Tovačov, autobusová stanice | 14:25 → 14:30, 19:08 → 19:15; no M row (the M / m rows there are connections). | No: twice, one way; reported to the coordinator. |
| 940 ⇄ 501 | Kojetín, železniční stanice | 13:43 → 14:00, 16:11 → 16:15, 501 14:45 → 940 14:45: no fixed wait. | No. |
| 941 ⇄ 943 | Dřevohostice, náměstí | M rows: 941 passes, 943 connects (943/24 ends 17:10, names two 941 trips). | No: connections. |
| 515 → 514, 522 → 944, 949 → 536, 537 → 538 | Buk, Hlinsko, Skalička, Všechovice | Once each in the afternoon. | No. |
| 920944 → 941125, 771950 / 771946 / 823141 ⇄ 920941 (Kroměřížsko), 780403 ⇄ Prostějov lines, 780931 → 501 | Bystřice, Prostějov, Kojetín | Twice each, at hubs, no M row. | No. |

## Line by line

### MHD Přerov 101 Přerov, Předmostí-Palackého-aut.nádr.-kino Hvězda-nemocnice-Kozlovice

MHD Přerov 1: hourly Kozlovice (Předmostí :00, Kozlovice :34; window 16:00 – 18:00, Step 4 ok) and bursts to the hospital gate shared with line 8 (buses change between 1 and 8 in the same minute or 2 – 4 min at both ends: 13:45, 14:15, 14:11 → 14:13, 14:46 → 14:50; no fixed order). Two real chains of that pool typed every 240 as they run (101 + 108, 108 + 101), 1 bus each; the other gate trips are off the pattern (Step 4 FEWER on the gate legs: the pool's off trips 13:06, 13:21, 15:06; passing check EACH WAY at nemocnice: the same).

- **101 Kozlovice**, every 60, 1 bus, window 16:00-18:00
  - Přerov, Předmostí, škola → Přerov, Kozlovice, točna: ok; slots 16:00 17:00, real 16:00 17:00; exact / within 3 / all 9 / 9 / 15; 29 min; typed 59
  - Přerov, Kozlovice, točna → Přerov, Předmostí, škola: ok; slots 16:34 17:34, real 16:34 17:34; exact / within 3 / all 10 / 11 / 13; 26 min; typed 33
- **101 + 108 nemocnice**, every 240, 1 bus, window 13:00-17:00
  - Přerov, Předmostí, škola → Přerov, nemocnice brána: ok; slots 13:10, real 13:10 13:45; exact / within 3 / all 1 / 1 / 8; 26 min; typed 9
  - Přerov, nemocnice brána → Přerov, Předmostí, škola: FEWER; slots 13:50, real 13:06 13:50 14:13; exact / within 3 / all 2 / 2 / 9; 25 min; typed 49
  - Přerov, Předmostí, škola → Přerov, nemocnice brána: ok; slots 14:15, real 14:15 15:30; exact / within 3 / all 1 / 1 / 4; 31 min; typed 74
  - Přerov, nemocnice brána → Přerov, Předmostí, škola: ok; slots 14:50, real 14:50; exact / within 3 / all 2 / 2 / 5; 25 min; typed 109
  - Přerov, Předmostí, škola → Přerov, nemocnice brána: ok; slots 15:20, real 15:20; exact / within 3 / all 1 / 1 / 3; 26 min; typed 139
  - Přerov, nemocnice brána → Přerov, Předmostí, škola: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 2; 25 min; typed 169
- **108 + 101 nemocnice**, every 240, 1 bus, window 13:00-17:00
  - Přerov, Předmostí, škola → Přerov, nemocnice brána: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 1 / 2; 22 min; typed 34
  - Přerov, nemocnice brána → Přerov, Předmostí, škola: FEWER; slots 14:13, real 13:21 14:13 15:06; exact / within 3 / all 1 / 1 / 6; 24 min; typed 72
  - Přerov, Předmostí, škola → Přerov, nemocnice brána: ok; slots 15:00, real 15:00; exact / within 3 / all 2 / 2 / 3; 26 min; typed 119
  - Přerov, nemocnice brána → Přerov, Předmostí, škola: ok; slots 15:36, real 15:36; exact / within 3 / all 1 / 1 / 1; 24 min; typed 155

### MHD Přerov 108 Přerov, Předmostí-Polní-aut.nádr.-kino Hvězda-nemocnice

MHD Přerov 8 (via Polní): the pool with line 1 at the hospital gate; on the card of 1, its 13:35, 14:13, 14:15 typed in the two pool chains.


### MHD Přerov 102 Přerov, Vinary-Předmostí-Lipnická-Palackého-aut.nádr.-strojírny

MHD Přerov 2: three roads. Plain Vinary – bus station every 120 with 3 each way (15:40 – 17:40), 3 buses; the strojírny branch (4 each way 13:15 – 15:40, a branch by the 3-each-way rule) every 120, 3 each way; one bus by Lipnická and Lýsky as it runs (16:00, 16:40, 17:33) every 240. Step 4 FEWER on 102 Lipnická: that line reads every Vinary – bus station trip; its three slots are the Lipnická trips. 102 → 112 at Vinary in the evening (17:54 → 17:55): evening network, rejected.

- **102**, every 120, 3 buses, window 15:40-17:40
  - Přerov, Vinary, restaurace → Přerov, autobusové nádraží: ok; slots 16:15 16:30 17:05, real 16:15 16:30 17:05; exact / within 3 / all 4 / 4 / 9; 19 min; typed 4 74 89
  - Přerov, autobusové nádraží → Přerov, Vinary, restaurace: ok; slots 16:05 16:25 17:05, real 16:05 16:25 17:05; exact / within 3 / all 5 / 5 / 8; 20 min; typed 4 64 84
- **102 strojírny**, every 120, 3 buses, window 13:00-15:00
  - Přerov, Vinary, restaurace → Přerov, strojírny: ok; slots 13:15 13:45 14:08, real 13:15 13:45 14:08; exact / within 3 / all 4 / 6 / 10; 26 min; typed 14 44 67
  - Přerov, strojírny → Přerov, Vinary, restaurace: ok; slots 13:40 14:15 14:40, real 13:40 14:15 14:40; exact / within 3 / all 4 / 4 / 10; 25 min; typed 39 74 99
- **102 Lipnická**, every 240, 1 bus, window 15:40-19:40
  - Přerov, Vinary, restaurace → Přerov, autobusové nádraží: FEWER; slots 16:00, real 16:00 16:15 16:30 16:45; exact / within 3 / all 1 / 1 / 12; 20 min; typed 179
  - Přerov, autobusové nádraží → Přerov, Vinary, restaurace: FEWER; slots 16:40, real 16:05 16:25 16:40 17:05 17:30 18:00 18:30; exact / within 3 / all 2 / 2 / 16; 24 min; typed 219
  - Přerov, Vinary, restaurace → Přerov, autobusové nádraží: FEWER; slots 17:33, real 17:05 17:33 18:35; exact / within 3 / all 1 / 1 / 5; 24 min; typed 32
  - Přerov, autobusové nádraží → Přerov, Vinary, restaurace: not timed

### MHD Přerov 103 Přerov, Lověšice-Újezdec-Jižní čtvrť-kino Hvězda-aut.nádr.-teplárna-Henčlov

MHD Přerov 3: Lověšice – bus station (3 each way 15:40 – 17:40, every 120 exact) and Lověšice – Henčlov (14:00 – 16:00, 3 each way, every 120 exact), same-minute turns at Lověšice and Henčlov as real. Henčlov, náves and Tovačovská only here.

- **103**, every 120, 2 buses, window 15:40-17:40
  - Přerov, Lověšice, točna → Přerov, autobusové nádraží: ok; slots 16:07 16:35 17:00, real 16:07 16:35 17:00; exact / within 3 / all 4 / 4 / 13; 15 min; typed 66 94 119
  - Přerov, autobusové nádraží → Přerov, Lověšice, točna: ok; slots 15:47 16:40 17:30, real 15:47 16:40 17:30; exact / within 3 / all 3 / 3 / 11; 20 min; typed 29 46 99
- **103 Henčlov**, every 120, 2 buses, window 14:00-16:00
  - Přerov, Lověšice, točna → Přerov, Henčlov, náves: ok; slots 14:00 14:40 15:35, real 14:00 14:40 15:35; exact / within 3 / all 4 / 4 / 6; 25 min; typed 34 59 99
  - Přerov, Henčlov, náves → Přerov, Lověšice, točna: ok; slots 14:05 14:30 15:05, real 14:05 14:30 15:05; exact / within 3 / all 4 / 4 / 7; 30 min; typed 4 64 89

### MHD Přerov 104 Přerov, HZS-tř.Gen.Janouška-Palackého-Svépomoc III-Kopaniny

MHD Přerov 4: every 30 all day (HZS :05 / :35, Kopaniny :00 / :30, 0-min loop at Kopaniny). Only the HZS 16:40 and Kopaniny 17:05 are 5 min late, so the window is 14:00 – 16:00. 2 buses. path_check / passing ONE WAY at Kopaniny, ZTŠ: return trips by ZTŠ, on the card.

- **104**, every 30, 2 buses, window 14:00-16:00
  - Přerov, HZS → Přerov, Kopaniny, výstaviště: ok; slots 14:05 14:35 15:05 15:35, real 14:05 14:35 15:05 15:35; exact / within 3 / all 25 / 26 / 28; 25 min; typed 4
  - Přerov, Kopaniny, výstaviště → Přerov, HZS: ok; slots 14:00 14:30 15:00 15:30, real 14:00 14:30 15:00 15:30; exact / within 3 / all 26 / 26 / 29; 20 min; typed 29

### MHD Přerov 105 Přerov, Dluhonice-chemické závody/aut.nádr.-Palackého-hřbitov-nemocnice Meopta-Palackého-aut.nádr.

MHD Přerov 5: loop every 15 from the bus station (41 of 41 afternoon loops exact), 3 buses. Every two hours one bus runs out as 15 to Dluhonice (13:45, 18:15) and back as 5 (14:27, 18:57): Navaznosti and the timetable agree (115 only arrives at Dluhonice, 105 only leaves): one Simutrans line 115 + 105 every 120 (11:45 / 12:27 and 13:45 / 14:27 exact), 1 bus. The loop then has no real 13:45, 14:30, 18:15, 18:45 (on the card).

- **105**, every 15, 3 buses, window 15:30-17:30
  - Přerov, autobusové nádraží → Přerov, autobusové nádraží: ok; slots 15:30 15:45 16:00 16:15 16:30 16:45 17:00 17:15, real 15:30 15:45 16:00 16:15 16:30 16:45 17:00 17:15; exact / within 3 / all 41 / 41 / 41; 36 min; typed 14
- **115 + 105 Dluhonice**, every 120, 1 bus, window 11:30-15:30
  - Přerov, autobusové nádraží → Přerov, Dluhonice, točna: ok; slots 11:45 13:45, real 11:45 13:45; exact / within 3 / all 4 / 4 / 7; 37 min; typed 44
  - Přerov, Dluhonice, točna → Přerov, autobusové nádraží: ok; slots 12:27 14:27, real 12:27 14:27; exact / within 3 / all 4 / 4 / 7; 39 min; typed 86

### MHD Přerov 115 Přerov, aut.nádr.-Palackého-hřbitov-nemocnice Meopta-Palackého-chemické závody-Dluhonice

MHD Přerov 15: the out leg of the Dluhonice trip of a line 5 bus; on the card of 5.


### MHD Přerov 106 Přerov, aut.nádr.-Palackého-Kopaniny

MHD Přerov 6: every 30 until 15:51 (bus station :00 / :30, Kopaniny :10 / :40, 0-min turn), window 13:00 – 15:00, 1 bus. All its stops are on 104 and 102, but it runs 6 rounds an hour pair, not a sparse variant. path_check 13:40 / 14:40 by ZTŠ / pivovar – on the card.

- **106**, every 30, 1 bus, window 13:00-15:00
  - Přerov, autobusové nádraží → Přerov, Kopaniny, výstaviště: ok; slots 13:00 13:30 14:00 14:30, real 13:00 13:30 14:00 14:30; exact / within 3 / all 11 / 11 / 13; 10 min; typed 29
  - Přerov, Kopaniny, výstaviště → Přerov, autobusové nádraží: ok; slots 13:10 13:40 14:10 14:40, real 13:10 13:40 14:10 14:40; exact / within 3 / all 11 / 11 / 13; 11 min; typed 9

### MHD Přerov 107 Přerov, aut.nádr.-Předmostí-Čekyně-Žeravice

MHD Přerov 7: one bus back and forth at no fixed minute; four rounds take 241 min, so every 240 with three (12:50 – 15:56), 1 bus; 16:00 / 16:25 off.

- **107**, every 240, 1 bus, window 12:45-16:45
  - Přerov, autobusové nádraží → Přerov, Žeravice, náves: ok; slots 12:50 13:45 15:05, real 12:50 13:45 15:05 16:00; exact / within 3 / all 3 / 3 / 10; 25 min; typed 44 124 229
  - Přerov, Žeravice, náves → Přerov, autobusové nádraží: ok; slots 13:15 14:10 15:30, real 13:15 14:10 15:30 16:25; exact / within 3 / all 4 / 5 / 12; 26 min; typed 14 69 149

### MHD Hranice 1 Hranice,Kaufland-aut.stanoviště-Cement záv.-Struhlovsko-Masarykovo nám.-sportovní areál

MHD Hranice 1: hourly Kaufland :55, sports ground :20 (15:02 / 15:27 off), every 60, 1 bus, Step 4 ok. The evening bus changes to 13, 3 and 2 after 19:00 (evening, not modelled).

- **MHD Hranice 1**, every 60, 1 bus, window 15:30-17:30
  - Hranice, Kaufland → Hranice, sportovní areál: ok; slots 15:55 16:55, real 15:55 16:55; exact / within 3 / all 9 / 9 / 10; 24 min; typed 54
  - Hranice, sportovní areál → Hranice, Kaufland: ok; slots 16:20 17:20, real 16:20 17:20; exact / within 3 / all 9 / 9 / 10; 26 min; typed 19

### MHD Hranice 2 Hranice, Lhotka-Hranice, aut.st.-Hranice, pošta-Teplice n.Bečvou-Hranice, Valšovice

MHD Hranice 2 + 5: one bus. At Lhotka, 2 arrives and 5 leaves in the same minute three times (14:40, 16:00, 18:34); 5 only leaves Lhotka. One Simutrans line every 90: bus station 15:08 (the 15:06 from Schäfer) and 16:38 → Zbrašov, Zbrašov 15:30 / 17:00 → Lhotka, on as 5 at 16:00 (0 min). Window 15:00 – 17:00 ok. Off: 12:40 Valšovice, 13:06, the Lhotka – Zbrašov trips, 14:10, 18:05.

- **MHD Hranice 2 + 5**, every 90, 1 bus, window 15:00-17:00
  - Hranice, autobusová stanice → Teplice nad Bečvou, Zbrašov: ok; slots 15:08 16:38, real 15:08 16:40; exact / within 3 / all 1 / 3 / 11; 18 min; typed 37
  - Teplice nad Bečvou, Zbrašov → Hranice, Lhotka, náves: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 2 / 6; 30 min; typed 59
  - Hranice, Lhotka, náves → Hranice, autobusová stanice: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 4; 10 min; typed 89

### MHD Hranice 5 Hranice,aut.st.-Lhotka,náves

MHD Hranice 5: on the card of 2 + 5.


### MHD Hranice 3 Hranice,Schäfer-Hranice,aut.st.-Drahotuše-Slavíč

MHD Hranice 3: Schäfer 14:10, 15:38, 17:11 → Slavíč, back 14:35, 16:02, 17:35: every 90 within 3 min (Schäfer :10, Slavíč :35), 1 bus; the bus reaches Schäfer from the bus station as a 2-stop line 7 trip (17:08 → 17:10), modelled as an untimed leg. The CTP trips are on the 4 bus.

- **MHD Hranice 3**, every 90, 1 bus, window 14:00-16:00
  - Hranice, Schäfer → Hranice, Slavíč, škola: ok; slots 14:10 15:40, real 14:10 15:38; exact / within 3 / all 1 / 3 / 4; 23 min; typed 69
  - Hranice, Slavíč, škola → Hranice, autobusová stanice: ok; slots 14:35, real 14:35; exact / within 3 / all 2 / 3 / 5; 23 min; typed 4
  - Hranice, autobusová stanice → Hranice, Schäfer: not timed

### MHD Hranice 13 Hranice,Kaufland-Hranice,aut.st.-Drahotuše-Slavíč

MHD Hranice 13: two trips a day, run by the 3 and 1 buses; on the card of 3, off the pattern.


### MHD Hranice 4 Hranice,Schäfer-Hranice,aut.st.-Hranice,Struhlovsko-Hranice,Masarykovo nám.-Hranice,domov seniorů

MHD Hranice 4: two buses. From 16:30 an hourly shuttle bus station – home (16:30, 17:30 / 17:00, 18:05; typed every 240 because an hourly pattern would also run 15:00, the other bus's trip). Before it one bus runs 4 → 3 → 4 (at sídliště kapitána Jaroše 13:33 → 13:33 and at Schäfer 14:25 → 14:25, same minute; Navaznosti M row 926004/11 → 926003/13): its chain Studentská 12:15 – Schäfer 16:06 every 240, 1 bus. Studentská, Máchova, Hviezdoslavova and the CTP gates are only here. The 8 bus goes on as 4 at 16:30 (once): not one line.

- **MHD Hranice 4**, every 240, 1 bus, window 16:30-20:30
  - Hranice, autobusová stanice → Hranice, domov seniorů: ok; slots 16:30 17:30, real 16:30 17:30; exact / within 3 / all 2 / 2 / 8; 21 min; typed 29 209
  - Hranice, domov seniorů → Hranice, autobusová stanice: ok; slots 17:00 18:05, real 17:00 18:05 19:05; exact / within 3 / all 2 / 2 / 9; 19 min; typed 64 239
- **MHD Hranice 4 + 3**, every 240, 1 bus, window 12:00-16:00
  - Hranice, Studentská → Hranice, domov seniorů: ok; slots 12:15, real 12:15; exact / within 3 / all 1 / 1 / 2; 30 min; typed 194
  - Hranice, domov seniorů → Hranice, Schäfer: ok; slots 12:47, real 12:47; exact / within 3 / all 1 / 1 / 1; 24 min; typed 226
  - Hranice, Schäfer → Hranice, sídliště kapitána Jaroše: ok; slots 13:18, real 13:18; exact / within 3 / all 1 / 1 / 1; 15 min; typed 17
  - Hranice, sídliště kapitána Jaroše → Hranice, CTP zadní brána: not timed
  - Hranice, CTP zadní brána → Hranice, Schäfer: ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 1; 15 min; typed 69
  - Hranice, Schäfer → Hranice, domov seniorů: not timed
  - Hranice, domov seniorů → Hranice, Studentská: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 3; 26 min; typed 119
  - Hranice, Studentská → Hranice, Struhlovsko: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 1; 17 min; typed 149
  - Hranice, Struhlovsko → Hranice, Schäfer: ok; slots 15:54, real 15:54; exact / within 3 / all 1 / 1 / 1; 12 min; typed 173
  - Hranice, Schäfer → Hranice, Studentská: not timed

### MHD Hranice 8 Hranice,Schäfer-Máchova-Masaryk.nám.-domov seniorů-Hranice,nemocnice-Schäfer

MHD Hranice 8: bus station 13:05, 15:10, Albert 13:35, 15:40 – every 120 within 3 min would fit too, but every 240 with both exact hits more on the minute (Step 4 rule 3); 1 bus.

- **MHD Hranice 8**, every 240, 1 bus, window 13:00-17:00
  - Hranice, autobusová stanice → Hranice, Albert hypermarket: ok; slots 13:05 15:10, real 13:05 15:10; exact / within 3 / all 2 / 2 / 4; 28 min; typed 4 129
  - Hranice, Albert hypermarket → Hranice, autobusová stanice: ok; slots 13:35 15:40, real 13:35 15:40; exact / within 3 / all 2 / 2 / 4; 28 min; typed 34 159

### 403 Prostějov-Dub nad Moravou-Přerov

Two licences, one line (FTL 780403, ARRIVA 920403). Přerov 12:50, 14:35, 17:10, 18:30 and Prostějov 12:40, 14:45, 16:45, 18:30: no interval meets three in a row within 3 min (every 120 hits only 14:35 / 18:30). Exact every 240 with the window 14:30 – 18:30 (2 each way), 2 buses. Prostějov 16:10 → Tovačov runs through Biskupice, hřbitov, Klopotovice, Ivaň and Tovačov, Prostějovská, which no other line of this sheet serves: own line every 480, back empty (the FTL bus has no trip from Tovačov; the Navaznosti M row 780403/9 → 920501/21, 22 names two trips of another operator, a connection). At Prostějov 403 meets several Prostějovsko lines twice each (hub, rejected).

- **403**, every 240, 2 buses, window 14:30-18:30
  - Přerov, autobusové nádraží → Prostějov, autobusová stanice: ok; slots 14:35 17:10, real 14:35 17:10; exact / within 3 / all 2 / 2 / 8; 62 min; typed 9 94
  - Prostějov, autobusová stanice → Přerov, autobusové nádraží: ok; slots 14:45 16:45, real 14:45 16:45; exact / within 3 / all 3 / 3 / 8; 66 min; typed 104 224
- **403 Tovačov**, every 480, 1 bus, window 16:00-0:00
  - Prostějov, autobusová stanice → Tovačov, autobusová stanice: ok; slots 16:10, real 16:10; exact / within 3 / all 1 / 1 / 1; 33 min; typed 429
  - Tovačov, autobusová stanice → Prostějov, autobusová stanice: not timed

### 501 Přerov-Tovačov-Kojetín

Přerov – Kojetín read at the ends (trips pass Tovačov and Lobodice). Real departures are 45 – 120 min apart; the best single slot (every 80) hits 4 of 6 at Přerov only. Window 13:40 – 17:40 has 3 each way (Přerov 13:45, 14:30, 16:25; Kojetín 14:47, 16:15, 17:35): exact every 240, 2 buses, the real two buses' rounds. Kojetín – Tovačov (14:00, 15:25) and Tovačov – Přerov (16:15) shorts are off the pattern on the same road (passing check ONE WAY at Uhřičice). Turn candidates: 501 → 920500 (Olomoucko) at Tovačov 14:25 → 14:30 and 19:08 → 19:15, twice in the afternoon, one way, no M row (the M rows there are connections); 940 → 501 and 501 → 940 at Kojetín (13:43 → 14:00, 16:11 → 16:15, 14:45 → 14:45) at no fixed wait. Rejected: not regular; reported.

- **501**, every 240, 2 buses, window 13:40-17:40
  - Přerov, autobusové nádraží → Kojetín, železniční stanice: ok; slots 13:45 14:30 16:25, real 13:45 14:30 16:25; exact / within 3 / all 4 / 4 / 9; 58 min; typed 44 89 204
  - Kojetín, železniční stanice → Přerov, autobusové nádraží: ok; slots 14:47 16:15 17:35, real 14:47 16:15 17:35; exact / within 3 / all 4 / 4 / 9; 53 min; typed 34 106 194

### 502 Přerov-Beňov-Líšná

One bus back and forth about every 75 min (Přerov 12:35, 13:55, 15:00, 16:15, 17:30). Every 72 hits 4 of 6 at Přerov but 3 of 5 at Líšná; 80 and 90 hit 2. Three rounds fit 240: exact every 240 (Přerov 13:55, 15:00, 16:15, Líšná 14:25, 15:30, 16:50), 1 bus; Přerov 17:30 and Líšná 18:02 are off the pattern (4 real against 3 slots in the window, within ±1). Domaželice evening trips off.

- **502**, every 240, 1 bus, window 13:50-17:50
  - Přerov, autobusové nádraží → Líšná, náves: ok; slots 13:55 15:00 16:15, real 13:55 15:00 16:15 17:30; exact / within 3 / all 3 / 3 / 11; 28 min; typed 54 119 194
  - Líšná, náves → Přerov, autobusové nádraží: ok; slots 14:25 15:30 16:50, real 14:25 15:30 16:50; exact / within 3 / all 3 / 3 / 10; 29 min; typed 84 149 229

### 503 Přerov-Soběchleby-Horní Nětčice

Přerov – Horní Nětčice 14:50, 16:00, 17:15 (18:45) and back 16:00, 16:50, 18:15; no repeating minute. Exact every 240, window 14:30 – 18:30, 2 buses. The Soběchleby (13:30 / 14:10) and Oprostovice (14:40 / 15:15) shorts and the Podolí trip run on the line's road (passing check EACH WAY at Želatovice, rozcestí: these shorts, the same stops). path_check: 17:15 and 18:15 run by Podolí / Pavlovice, hřbitov, named on the card.

- **503**, every 240, 2 buses, window 14:30-18:30
  - Přerov, autobusové nádraží → Horní Nětčice, rozcestí: ok; slots 14:50 16:00 17:15, real 14:50 16:00 17:15; exact / within 3 / all 3 / 3 / 8; 46 min; typed 14 109 179
  - Horní Nětčice, rozcestí → Přerov, autobusové nádraží: ok; slots 16:00 16:50 18:15, real 16:00 16:50 18:15; exact / within 3 / all 3 / 3 / 8; 55 min; typed 74 179 229

### 510 Přerov-Penčice-Tršice-Lipňany

Přerov – Tršice: 3 each way in 14:00 – 18:00, irregular (best single slots hit 3 of 5). Exact every 240, 1 bus. Penčice short (14:30 / 15:00) and the 18:40 to Lipňany off (passing ONE WAY at most Míru: these).

- **510**, every 240, 1 bus, window 14:00-18:00
  - Přerov, autobusové nádraží → Tršice, náměstí: ok; slots 15:10 16:25 17:30, real 15:10 16:25 17:30; exact / within 3 / all 4 / 4 / 9; 23 min; typed 29 129 204
  - Tršice, náměstí → Přerov, autobusové nádraží: ok; slots 14:05 15:55 16:50, real 14:05 15:55 16:50; exact / within 3 / all 3 / 3 / 8; 27 min; typed 64 174 229

### 512 Přerov-Olomouc

Přerov – Olomouc three times a day by one bus (Přerov 11:50, 13:58, 16:55; Olomouc 12:50, 15:35 from the bus station = 15:41 at hlavní nádraží, 17:55). Exact every 480, 1 bus. Olomouc, autobusové nádraží (end of the 13:58) is a coverage exception: Olomouc city sheet.

- **512**, every 480, 1 bus, window 11:30-19:30
  - Přerov, autobusové nádraží → Olomouc, hlavní nádraží: ok; slots 11:50 13:58 16:55, real 11:50 13:58 16:55; exact / within 3 / all 4 / 4 / 6; 58 min; typed 169 297 474
  - Olomouc, hlavní nádraží → Přerov, autobusové nádraží: ok; slots 12:50 15:41 17:55, real 12:50 15:41 17:55; exact / within 3 / all 3 / 3 / 6; 64 min; typed 54 229 400

### 514 Přerov-Zábeštní Lhota

One bus: Přerov 13:30, 14:50, 16:15; Zábeštní Lhota 14:00, 15:15, 16:45 (same-minute turns there). Every 80 hits all three at Přerov but 2 of 3 at the far end. Exact every 240, 1 bus (rt 25 so the 0-min turns work). 515 → 514 at Buk 15:00 (the 515 14:35 Buk trip comes back as 514 15:00 Buk → Přerov): once, not modelled.

- **514**, every 240, 2 buses, window 13:00-17:00
  - Přerov, autobusové nádraží → Zábeštní Lhota, restaurace: ok; slots 13:30 14:50 16:15, real 13:30 14:50 16:15; exact / within 3 / all 3 / 3 / 5; 30 min; typed 29 109 194
  - Zábeštní Lhota, restaurace → Přerov, autobusové nádraží: ok; slots 14:00 15:15 16:45, real 14:00 15:15 16:45; exact / within 3 / all 3 / 3 / 5; 26 min; typed 59 134 224

### 515 Přerov-Velký Újezd-Kozlov

Two ends: Velký Újezd (Přerov 13:25, 14:50, back 14:05, 16:05) every 240 exact, 1 bus; Kozlov through Lazníky (Přerov 15:45, 18:40, back 17:25, 20:35) every 480 exact, 1 bus. Lazníky, Kozlov stops also on 517. path_check: 16:05 and 18:40 / 20:35 run by Grymov / Lazníčky villages, named on the card.

- **515**, every 240, 1 bus, window 13:00-17:00
  - Přerov, autobusové nádraží → Velký Újezd, autobusová stanice: ok; slots 13:25 14:50, real 13:25 14:50; exact / within 3 / all 2 / 2 / 6; 39 min; typed 24 109
  - Velký Újezd, autobusová stanice → Přerov, autobusové nádraží: ok; slots 14:05 16:05, real 14:05 16:05; exact / within 3 / all 2 / 2 / 5; 38 min; typed 64 184
- **515 Kozlov**, every 480, 1 bus, window 15:30-23:30
  - Přerov, autobusové nádraží → Kozlov, kasárna: ok; slots 15:45 18:40, real 15:45 18:40 22:30; exact / within 3 / all 2 / 2 / 5; 74 min; typed 99 404
  - Kozlov, kasárna → Přerov, autobusové nádraží: ok; slots 17:25 20:35, real 17:25 20:35; exact / within 3 / all 2 / 2 / 5; 55 min; typed 24 214

### 516 Přerov-Dolní Újezd-Staměřice

Přerov – Staměřice: window 15:00 – 19:00, 3 each way, exact every 240, 2 buses. The Dolní Újezd, kostel shorts (12:45, 13:30, 14:10, 14:50, 15:30) are on the same road (passing check EACH WAY at the bus station: these shorts).

- **516**, every 240, 2 buses, window 15:00-19:00
  - Přerov, autobusové nádraží → Dolní Újezd, Staměřice, restaurace: ok; slots 16:15 17:15 18:30, real 16:15 17:15 18:30; exact / within 3 / all 4 / 4 / 8; 40 min; typed 14 89 194
  - Dolní Újezd, Staměřice, restaurace → Přerov, autobusové nádraží: ok; slots 16:05 17:18 18:40, real 16:05 17:18 18:40; exact / within 3 / all 3 / 3 / 7; 40 min; typed 17 99 184

### 518 Lipník n.Bečvou-Sušice-Přerov

Přerov – Lipník: one bus runs all afternoon (Přerov 12:25, 14:40, 17:10, Lipník 13:35, 16:00, 18:10); typed as its chain every 480, 1 bus. The second bus's 13:45 / 14:50 round is off the pattern (same road). A 240 window needed 3 buses for the same trips.

- **518**, every 480, 1 bus, window 12:00-20:00
  - Přerov, autobusové nádraží → Lipník nad Bečvou, autobusová stanice: ok; slots 12:25, real 12:25; exact / within 3 / all 1 / 1 / 2; 30 min; typed 204
  - Lipník nad Bečvou, autobusová stanice → Přerov, autobusové nádraží: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 1 / 3; 31 min; typed 274
  - Přerov, autobusové nádraží → Lipník nad Bečvou, autobusová stanice: ok; slots 14:40, real 13:45 14:40; exact / within 3 / all 1 / 1 / 5; 32 min; typed 339
  - Lipník nad Bečvou, autobusová stanice → Přerov, autobusové nádraží: ok; slots 16:00, real 14:50 16:00; exact / within 3 / all 1 / 1 / 3; 30 min; typed 419
  - Přerov, autobusové nádraží → Lipník nad Bečvou, autobusová stanice: ok; slots 17:10, real 17:10 18:45; exact / within 3 / all 1 / 1 / 3; 30 min; typed 9
  - Lipník nad Bečvou, autobusová stanice → Přerov, autobusové nádraží: ok; slots 18:10, real 18:10; exact / within 3 / all 1 / 1 / 2; 28 min; typed 69

### 523 Přerov-Pavlovice u Přerova-Oprostovice

One bus Přerov – Pavlovice (hřbitov, Prusinky): chain 13:05 – 16:32 every 240, back to the cemetery empty, 1 bus. The 12:30 / 12:45 Oprostovice trip off (stops on 503).

- **523**, every 240, 1 bus, window 13:00-17:00
  - Pavlovice u Přerova, hřbitov → Přerov, autobusové nádraží: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 1; 20 min; typed 4
  - Přerov, autobusové nádraží → Pavlovice u Přerova, hřbitov: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 3; 22 min; typed 39
  - Pavlovice u Přerova, hřbitov → Přerov, autobusové nádraží: ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 2; 20 min; typed 69
  - Přerov, autobusové nádraží → Pavlovice u Přerova, Prusinky: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 2; 25 min; typed 99
  - Pavlovice u Přerova, Prusinky → Přerov, autobusové nádraží: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 2; 25 min; typed 134
  - Přerov, autobusové nádraží → Pavlovice u Přerova, Prusinky: ok; slots 16:10, real 16:10; exact / within 3 / all 1 / 1 / 1; 22 min; typed 189
  - Pavlovice u Přerova, Prusinky → Pavlovice u Přerova, hřbitov: not timed

### 511 Přerov-Dluhonice-Krčmaň

Four ends, each its own road. Krčmaň (via Dluhonice, Majetín): Přerov 14:40, 16:10, back 15:20, 17:45 – every 240 exact, 1 bus. Brodek, škola (via Rokytnice): Přerov 13:00, 14:45, back 13:45, 15:28 – every 240 exact (the leg reads only trips ending at / starting from Brodek, škola), 1 bus. Císařov: one round 13:50 / 14:23 every 480 (17:15 off), 1 bus. Citov (15:55 / 16:30): its stops are on 403 and 511 Brodek, listed. path_check: Brodek 15:28 runs by Brodek centre and Předmostí, hřbitov – named on the card. Passing ONE WAY at Rokytnice, Hliníky: the Citov and other-road trips.

- **511 Krčmaň**, every 240, 1 bus, window 14:30-18:30
  - Přerov, autobusové nádraží → Krčmaň, náves: ok; slots 14:40 16:10, real 14:40 16:10; exact / within 3 / all 2 / 2 / 7; 34 min; typed 99 189
  - Krčmaň, náves → Přerov, autobusové nádraží: ok; slots 15:20 17:45, real 15:20 17:45; exact / within 3 / all 2 / 2 / 6; 39 min; typed 44 139
- **511 Brodek**, every 240, 1 bus, window 12:50-16:50
  - Přerov, autobusové nádraží → Brodek u Přerova, škola: ok; slots 13:00 14:45, real 13:00 14:45; exact / within 3 / all 2 / 2 / 3; 36 min; typed 104 239
  - Brodek u Přerova, škola → Přerov, autobusové nádraží: ok; slots 13:45 15:28, real 13:45 15:28; exact / within 3 / all 2 / 2 / 3; 30 min; typed 44 147
- **511 Císařov**, every 480, 1 bus, window 13:30-21:30
  - Přerov, autobusové nádraží → Císařov, u křižovatky: ok; slots 13:50, real 13:50 17:15; exact / within 3 / all 1 / 1 / 2; 31 min; typed 289
  - Císařov, u křižovatky → Přerov, autobusové nádraží: ok; slots 14:23, real 14:23; exact / within 3 / all 1 / 1 / 1; 25 min; typed 322

### 513 Přerov-Žeravice-Kokory-Tršice-Lipňany

One bus covers the whole afternoon with changing ends (Lipňany, Nelešovice, Suchonice); no repeating interval. Its chain Lipňany 12:50 → Přerov 17:18 is typed every 480 (7 legs, each reading only trips with the same ends), back to Lipňany empty, 1 bus. Off: Nelešovice 17:15 / 18:10, 18:45 Tršice, 19:15 Lipňany (a second bus), the Žeravice shuttle 12:15 / 12:32.

- **513**, every 480, 1 bus, window 12:30-20:30
  - Tršice, Lipňany, náves → Přerov, autobusové nádraží: ok; slots 12:50, real 12:50 19:15; exact / within 3 / all 1 / 1 / 2; 33 min; typed 229
  - Přerov, autobusové nádraží → Nelešovice, náves: ok; slots 13:30, real 13:30 17:15; exact / within 3 / all 1 / 1 / 4; 24 min; typed 269
  - Nelešovice, náves → Přerov, autobusové nádraží: ok; slots 14:05, real 14:05 18:10; exact / within 3 / all 1 / 1 / 4; 28 min; typed 304
  - Přerov, autobusové nádraží → Tršice, Lipňany, náves: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 4; 35 min; typed 339
  - Tršice, Lipňany, náves → Přerov, autobusové nádraží: ok; slots 15:21, real 15:21; exact / within 3 / all 1 / 1 / 2; 31 min; typed 380
  - Přerov, autobusové nádraží → Suchonice, náves: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 1; 40 min; typed 419
  - Suchonice, náves → Přerov, autobusové nádraží: ok; slots 16:42, real 16:42; exact / within 3 / all 1 / 1 / 1; 36 min; typed 461
  - Přerov, autobusové nádraží → Tršice, Lipňany, náves: not timed

### 522 Lipník n.Bečvou-Týn n.Bečvou-Pavlovice u Přerova-Přerov

Přerov – Pavlovice – Týn – Lipník. Outstation reading at Lipník: from Přerov 4 arrive (14:40, 15:45, 17:10, 18:40), 2 leave for Přerov (15:45, 16:45): at the rate back, Přerov 14:40 and 15:45, Lipník 15:45 and 16:45, every 240, 2 buses; 17:10 and 18:40 off (no plates source). Týn shorts Lipník 13:05 / 17:15 → Týn → bus station 13:37 / 17:30: one bus, chain every 480. 522 → 944 at Hlinsko (15:18 → 15:20) once, not modelled.

- **522**, every 240, 2 buses, window 14:30-18:30
  - Přerov, autobusové nádraží → Lipník nad Bečvou, železniční stanice: ok; slots 14:40 15:45, real 14:40 15:45 17:10; exact / within 3 / all 3 / 3 / 7; 51 min; typed 99 164
  - Lipník nad Bečvou, železniční stanice → Přerov, autobusové nádraží: ok; slots 15:45 16:45, real 15:45 16:45; exact / within 3 / all 2 / 2 / 6; 62 min; typed 164 224
- **522 Týn**, every 480, 2 buses, window 12:30-20:30
  - Lipník nad Bečvou, železniční stanice → Týn nad Bečvou, točna: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 2; 15 min; typed 244
  - Týn nad Bečvou, točna → Lipník nad Bečvou, autobusová stanice: ok; slots 13:37, real 13:37; exact / within 3 / all 1 / 1 / 1; 15 min; typed 276
  - Lipník nad Bečvou, autobusová stanice → Lipník nad Bečvou, železniční stanice: not timed
  - Lipník nad Bečvou, železniční stanice → Týn nad Bečvou, točna: ok; slots 17:15, real 17:15; exact / within 3 / all 1 / 1 / 2; 15 min; typed 14
  - Týn nad Bečvou, točna → Lipník nad Bečvou, autobusová stanice: ok; slots 17:30, real 17:30; exact / within 3 / all 1 / 1 / 3; 13 min; typed 29
  - Lipník nad Bečvou, autobusová stanice → Lipník nad Bečvou, železniční stanice: not timed

### 517 Lipník n.Bečvou-Osek n.Bečvou-Veselíčko-Lazníky

Lipník – Lazníky, with 520. Lipník bus station: 517 arrives 14:00 and 15:55, 520 leaves 14:05 and 15:57; 520 arrives 14:25 and 517 leaves 14:50 (cross-line scan, 2 – 25 min). One bus runs both: chain 517 13:05, 13:35, 520 14:05, 14:15 (0-min turn at Dolní Újezd), 517 14:50, 15:30, 520 15:57 and 16:53, every 480, 1 bus. The rest of 517 (16:30 to Lazníky, Tupec 18:35 / 19:00) is a second chain every 480, 1 bus.

- **517 + 520**, every 480, 1 bus, window 13:00-21:00
  - Lipník nad Bečvou, autobusová stanice → Lazníky, náves: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 1; 25 min; typed 244
  - Lazníky, náves → Lipník nad Bečvou, autobusová stanice: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 1 / 2; 25 min; typed 274
  - Lipník nad Bečvou, autobusová stanice → Dolní Újezd, kostel: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 1; 10 min; typed 304
  - Dolní Újezd, kostel → Lipník nad Bečvou, autobusová stanice: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 1; 10 min; typed 314
  - Lipník nad Bečvou, autobusová stanice → Lazníky, náves: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 2; 25 min; typed 349
  - Lazníky, náves → Lipník nad Bečvou, autobusová stanice: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 2; 25 min; typed 389
  - Lipník nad Bečvou, autobusová stanice → Lipník nad Bečvou, železniční stanice: ok; slots 15:57, real 15:57; exact / within 3 / all 1 / 1 / 2; 35 min; typed 416
  - Lipník nad Bečvou, železniční stanice → Lipník nad Bečvou, železniční stanice: FEWER; slots 16:53, real 13:48 14:48 16:53 18:45; exact / within 3 / all 1 / 1 / 6; 37 min; typed 472
  - Lipník nad Bečvou, železniční stanice → Lipník nad Bečvou, autobusová stanice: not timed
- **517**, every 480, 1 bus, window 16:00-0:00
  - Lipník nad Bečvou, autobusová stanice → Lazníky, náves: ok; slots 16:30, real 16:30; exact / within 3 / all 1 / 1 / 1; 25 min; typed 449
  - Lazníky, náves → Lipník nad Bečvou, autobusová stanice: not timed
  - Lipník nad Bečvou, autobusová stanice → Veselíčko, Tupec, náves: ok; slots 18:35, real 18:35; exact / within 3 / all 1 / 1 / 2; 20 min; typed 94
  - Veselíčko, Tupec, náves → Lipník nad Bečvou, autobusová stanice: ok; slots 19:00, real 19:00; exact / within 3 / all 1 / 1 / 2; 20 min; typed 119

### 520 Lipník n.Bečvou-Podhoří-Lipník n.Bečvou

The Podhoří loop from the railway station 13:48, 14:48, 16:53, 18:45 and pieces. 14:05, 15:57, 16:53 are on the 517 bus, 15:30 and 16:05 on the 519 bus. The loops 13:48 and 14:48 are typed every 240, 1 bus. branch/path clean; FEWER on the 517 card's 520 loop: the 13:48 / 14:48 / 18:45 loops are read there too and are typed on this card.

- **520**, every 240, 1 bus, window 13:30-17:30
  - Lipník nad Bečvou, železniční stanice → Lipník nad Bečvou, železniční stanice: ok; slots 13:48, real 13:48 16:53; exact / within 3 / all 1 / 3 / 4; 55 min; typed 47
  - Lipník nad Bečvou, železniční stanice → Lipník nad Bečvou, železniční stanice: ok; slots 14:48, real 14:48; exact / within 3 / all 1 / 2 / 2; 36 min; typed 107

### 519 Lipník n.Bečvou-Bohuslávky-Slavkov

Lipník – Bohuslávky – Slavkov and Lipník – Dolní Újezd. At Dolní Újezd, kostel 519 arrives 15:17 and the only departure is 520 15:30 (one-way stop): chain 519 + 520 every 480 (12:05 – 16:40), 1 bus. The later 519 trips (16:00, 16:30, 17:05, 17:25) are a chain every 240, 1 bus. A link from the 520 loops into 519 16:00 is only by elimination: not modelled.

- **519 + 520**, every 480, 1 bus, window 12:00-20:00
  - Lipník nad Bečvou, železniční stanice → Kozlov, Slavkov, osada: ok; slots 12:05, real 12:05; exact / within 3 / all 1 / 1 / 1; 37 min; typed 184
  - Kozlov, Slavkov, osada → Lipník nad Bečvou, železniční stanice: ok; slots 12:42, real 12:42; exact / within 3 / all 1 / 1 / 1; 22 min; typed 221
  - Lipník nad Bečvou, železniční stanice → Kozlov, Slavkov, konečná: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 2; 30 min; typed 284
  - Kozlov, Slavkov, konečná → Lipník nad Bečvou, železniční stanice: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 1; 30 min; typed 314
  - Lipník nad Bečvou, železniční stanice → Dolní Újezd, kostel: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 3; 27 min; typed 349
  - Dolní Újezd, kostel → Lipník nad Bečvou, železniční stanice: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 2; 33 min; typed 389
  - Lipník nad Bečvou, železniční stanice → Lipník nad Bečvou, autobusová stanice: ok; slots 16:05, real 16:05; exact / within 3 / all 1 / 1 / 1; 35 min; typed 424
  - Lipník nad Bečvou, autobusová stanice → Lipník nad Bečvou, železniční stanice: not timed
- **519**, every 240, 1 bus, window 15:30-19:30
  - Lipník nad Bečvou, železniční stanice → Kozlov, Slavkov, konečná: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 1; 30 min; typed 179
  - Kozlov, Slavkov, konečná → Lipník nad Bečvou, autobusová stanice: ok; slots 16:30, real 16:30; exact / within 3 / all 1 / 1 / 2; 25 min; typed 209
  - Lipník nad Bečvou, autobusová stanice → Dolní Újezd, kostel: ok; slots 17:05, real 17:05; exact / within 3 / all 1 / 1 / 1; 19 min; typed 4
  - Dolní Újezd, kostel → Lipník nad Bečvou, autobusová stanice: ok; slots 17:25, real 17:25; exact / within 3 / all 1 / 1 / 1; 13 min; typed 24
  - Lipník nad Bečvou, autobusová stanice → Lipník nad Bečvou, železniční stanice: not timed

### 524 Lipník n.Bečvou-Nové Dvory-Lipník n.Bečvou

Lipník town line, two afternoon trips 15:35 / 16:05: every 480 exact, 1 bus.

- **524**, every 480, 1 bus, window 15:30-23:30
  - Lipník nad Bečvou, železniční stanice → Lipník nad Bečvou, Husova: ok; slots 15:35, real 15:35; exact / within 3 / all 1 / 1 / 1; 15 min; typed 394
  - Lipník nad Bečvou, Husova → Lipník nad Bečvou, železniční stanice: ok; slots 16:05, real 16:05; exact / within 3 / all 1 / 1 / 2; 10 min; typed 424

### 521 Lipník n.Bečvou-Jezernice-Hranice

One afternoon round Lipník 12:50 / Hranice 14:50: every 480 exact, 1 bus. Its Loučka – Jezernice – Drahotuše road is shared with 520 and 920930 but Podhoří, Peklo and others also; kept as its own line (a place on the road has no other through service to Hranice).

- **521**, every 480, 1 bus, window 12:00-20:00
  - Lipník nad Bečvou, autobusová stanice → Hranice, autobusová stanice: ok; slots 12:50, real 12:50; exact / within 3 / all 1 / 1 / 4; 45 min; typed 229
  - Hranice, autobusová stanice → Lipník nad Bečvou, autobusová stanice: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 5; 43 min; typed 349

### 944 Lipník n.Bečvou-Soběchleby-Bystřice p.Host.

Lipník – Soběchleby – Bystřice in pieces: Lipník 14:40 → Bystřice, 16:40 back (chain every 480, 1 bus) and a second bus Soběchleby 13:10 → Bystřice → Žákovice → Lipník → Žákovice → Lipník (chain every 480, 1 bus). Lipník – Horní Nětčice 14:10 / 15:02 runs over stops of 503, 539 and the 944 lines: listed.

- **944**, every 480, 1 bus, window 14:30-22:30
  - Lipník nad Bečvou, železniční stanice → Bystřice pod Hostýnem, autobusová stanice: ok; slots 14:40, real 14:40 20:25; exact / within 3 / all 1 / 1 / 5; 60 min; typed 339
  - Bystřice pod Hostýnem, autobusová stanice → Lipník nad Bečvou, železniční stanice: ok; slots 16:40, real 16:40; exact / within 3 / all 2 / 2 / 3; 60 min; typed 459
- **944 Žákovice**, every 480, 1 bus, window 13:00-21:00
  - Soběchleby, kostel → Bystřice pod Hostýnem, autobusová stanice: ok; slots 13:10, real 13:10; exact / within 3 / all 1 / 1 / 1; 25 min; typed 249
  - Bystřice pod Hostýnem, autobusová stanice → Žákovice, kulturní dům: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 1; 15 min; typed 304
  - Žákovice, kulturní dům → Bystřice pod Hostýnem, autobusová stanice: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 1; 15 min; typed 319
  - Bystřice pod Hostýnem, autobusová stanice → Lipník nad Bečvou, autobusová stanice: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 1 / 2; 55 min; typed 354
  - Lipník nad Bečvou, autobusová stanice → Žákovice, kulturní dům: ok; slots 17:10, real 17:10; exact / within 3 / all 1 / 1 / 1; 35 min; typed 9
  - Žákovice, kulturní dům → Lipník nad Bečvou, autobusová stanice: ok; slots 17:55, real 17:55; exact / within 3 / all 1 / 1 / 1; 36 min; typed 54
  - Lipník nad Bečvou, autobusová stanice → Soběchleby, kostel: not timed

### 940 Přerov-Chropyně-Kojetín-Stříbrnice

Přerov – Vlkoš – Chropyně – Kojetín – Stříbrnice (VOJTILA), detour in Kojetín to 30 Jun 2027 modelled. Three Simutrans lines: Přerov – Vlkoš (3 / 3 in 14:00 – 18:00, every 240, read with their own ends), the whole line (Přerov 14:45, 18:45 / Stříbrnice 12:20, 17:30, every 480) and the Kojetín – Stříbrnice bus (its chain 13:00 – 15:28 every 240, 0-min turns as real). Chropyně, závod shorts off (stops on the line). Kojetín: see 501.

- **940 Vlkoš**, every 240, 1 bus, window 14:00-18:00
  - Přerov, autobusové nádraží → Vlkoš, u kostela: ok; slots 14:40 16:33 17:30, real 14:40 16:33 17:30; exact / within 3 / all 3 / 3 / 9; 16 min; typed 29 99 212
  - Vlkoš, u kostela → Přerov, autobusové nádraží: ok; slots 14:08 15:25 16:55, real 14:08 15:25 16:55; exact / within 3 / all 3 / 3 / 9; 20 min; typed 67 144 234
- **940**, every 480, 1 bus, window 12:00-20:00
  - Přerov, autobusové nádraží → Stříbrnice, restaurace: ok; slots 14:45 18:45, real 14:45 18:45; exact / within 3 / all 2 / 2 / 5; 64 min; typed 104 344
  - Stříbrnice, restaurace → Přerov, autobusové nádraží: ok; slots 12:20 17:30, real 12:20 17:30; exact / within 3 / all 2 / 2 / 4; 61 min; typed 29 199
- **940 Kojetín**, every 240, 1 bus, window 13:00-17:00
  - Kojetín, železniční stanice → Stříbrnice, restaurace: ok; slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 2; 18 min; typed 239
  - Stříbrnice, restaurace → Kojetín, železniční stanice: ok; slots 13:20, real 13:20; exact / within 3 / all 1 / 1 / 1; 14 min; typed 19
  - Kojetín, železniční stanice → Stříbrnice, restaurace: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 1 / 2; 23 min; typed 34
  - Stříbrnice, restaurace → Kojetín, železniční stanice: ok; slots 14:00, real 13:20 14:00; exact / within 3 / all 1 / 1 / 5; 18 min; typed 59
  - Kojetín, železniční stanice → Stříbrnice, restaurace: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 1; 23 min; typed 104
  - Stříbrnice, restaurace → Kojetín, železniční stanice: ok; slots 15:08, real 15:08 15:52; exact / within 3 / all 1 / 1 / 2; 20 min; typed 127

### 941 Přerov-Dřevohostice-Bystřice pod Hostýnem

Přerov – Dřevohostice – Bystřice: about hourly at no fixed minute (every 72 hits 4 of 6). Exact every 240, window 13:40 – 17:40, 4 each way, 2 buses; the way back follows the TON road most trips take. Dřevohostice shorts off (passing ONE WAY at Želatovice). M rows 941 ⇄ 943 at Dřevohostice are connections (941 runs on past it). Bystřice: 2-time turns with Kroměřížsko lines (hub), rejected.

- **941**, every 240, 2 buses, window 13:40-17:40
  - Přerov, autobusové nádraží → Bystřice pod Hostýnem, autobusová stanice: ok; slots 13:45 14:50 16:05 17:05, real 13:45 14:50 16:05 17:05; exact / within 3 / all 4 / 4 / 12; 35 min; typed 4 44 109 184
  - Bystřice pod Hostýnem, autobusová stanice → Přerov, autobusové nádraží: ok; slots 13:50 14:45 16:15 17:00, real 13:50 14:45 16:15 17:00; exact / within 3 / all 4 / 4 / 12; 37 min; typed 49 104 194 239

### 942 Přerov-Stará Ves-Kostelec u Holešova

One bus Přerov – Kostelec (13:28, 14:45, back 14:05, 15:28) and to Karlovice (16:15, back 17:05): chain every 480, 1 bus; 17:45 / 19:05 and 12:55 off (Step 4 FEWER on the Karlovice legs: those).

- **942**, every 480, 1 bus, window 13:00-21:00
  - Přerov, autobusové nádraží → Kostelec u Holešova, náměstí: ok; slots 13:28, real 13:28; exact / within 3 / all 1 / 2 / 3; 34 min; typed 267
  - Kostelec u Holešova, náměstí → Přerov, autobusové nádraží: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 3; 25 min; typed 304
  - Přerov, autobusové nádraží → Kostelec u Holešova, náměstí: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 3; 30 min; typed 344
  - Kostelec u Holešova, náměstí → Přerov, autobusové nádraží: ok; slots 15:28, real 15:28; exact / within 3 / all 1 / 1 / 3; 27 min; typed 387
  - Přerov, autobusové nádraží → Kostelec u Holešova, Karlovice, restaurace: FEWER; slots 16:15, real 16:15 17:45 20:10; exact / within 3 / all 1 / 1 / 4; 32 min; typed 434
  - Kostelec u Holešova, Karlovice, restaurace → Přerov, autobusové nádraží: FEWER; slots 17:05, real 17:05 19:05 20:50; exact / within 3 / all 1 / 1 / 3; 34 min; typed 4

### 943 Přerov-Dřevohostice-Všechovice

Outstation line: Přerov 13:40, 14:50, 16:05 to Všechovice, but only the 14:55 comes back to Přerov; 16:40 and 17:33 end at Dřevohostice. Read at Dřevohostice: 3 out, 3 back. Typed Přerov → Všechovice → Dřevohostice, empty back to Přerov, every 240, 2 buses. Turovice 14:45 / 15:18 (Turovice only here) every 480, 1 bus.

- **943**, every 240, 2 buses, window 13:40-17:40
  - Přerov, autobusové nádraží → Všechovice, autobusová stanice: ok; slots 13:40 14:50 16:05, real 13:40 14:50 16:05; exact / within 3 / all 3 / 3 / 8; 63 min; typed 39 109 184
  - Všechovice, autobusová stanice → Dřevohostice, náměstí: ok; slots 14:55 16:40 17:33, real 14:55 16:40 17:33; exact / within 3 / all 4 / 4 / 9; 35 min; typed 32 114 219
  - Dřevohostice, náměstí → Přerov, autobusové nádraží: not timed
- **943 Turovice**, every 480, 1 bus, window 14:30-22:30
  - Přerov, autobusové nádraží → Turovice, náves: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 1; 31 min; typed 344
  - Turovice, náves → Přerov, autobusové nádraží: ok; slots 15:18, real 15:18; exact / within 3 / all 1 / 1 / 1; 22 min; typed 377

### 531 Hranice-Drahotuše-Podhoří-Středolesí

Hranice – Středolesí, one bus every 90 – 100 min. Every 90 fits Hranice within 3 min (13:30, 15:05, 16:35) but not Středolesí (15:50 against 15:40); 96 fits Středolesí, not Hranice. Exact every 480 with four rounds (window 12:30 – 20:30), 1 bus; 0-min turn at Středolesí as real. Read from the regular version (the 13 – 18 Dec detour is short).

- **531**, every 480, 1 bus, window 12:30-20:30
  - Hranice, autobusová stanice → Hranice, Středolesí, kostel: ok; slots 13:30 15:05 16:35 18:40, real 13:30 15:05 16:35 18:40; exact / within 3 / all 4 / 4 / 7; 40 min; typed 99 269 364 454
  - Hranice, Středolesí, kostel → Hranice, autobusová stanice: ok; slots 12:35 14:10 15:50 17:15, real 12:35 14:10 15:50 17:15; exact / within 3 / all 4 / 4 / 7; 39 min; typed 14 214 309 409

### 532 Hranice-Klokočí-Radíkov

One bus Hranice – Radíkov, four rounds; the 14:18 from Radíkov takes the short road (17 min). Typed as the bus's chain every 480 (each leg its own road), 1 bus.

- **532**, every 480, 1 bus, window 12:50-20:50
  - Radíkov, točna → Hranice, autobusová stanice: ok; slots 12:55, real 12:55; exact / within 3 / all 1 / 1 / 2; 30 min; typed 234
  - Hranice, autobusová stanice → Radíkov, točna: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 2; 33 min; typed 284
  - Radíkov, točna → Hranice, autobusová stanice: ok; slots 14:18, real 14:18; exact / within 3 / all 1 / 1 / 2; 17 min; typed 317
  - Hranice, autobusová stanice → Radíkov, točna: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 3; 35 min; typed 339
  - Radíkov, točna → Hranice, autobusová stanice: ok; slots 15:45, real 15:45; exact / within 3 / all 1 / 1 / 2; 33 min; typed 404
  - Hranice, autobusová stanice → Radíkov, točna: ok; slots 16:50, real 16:50; exact / within 3 / all 1 / 1 / 1; 30 min; typed 469
  - Radíkov, točna → Hranice, autobusová stanice: ok; slots 17:20, real 17:20; exact / within 3 / all 1 / 1 / 1; 31 min; typed 19
  - Hranice, autobusová stanice → Radíkov, točna: ok; slots 18:50, real 18:50; exact / within 3 / all 1 / 1 / 2; 30 min; typed 109

### 533 Hranice-Luboměř pod Strážnou-Potštát

Hranice – Potštát – Boškov: 3 each way 13:00 – 21:00 (Boškov 20:53 off), exact every 480, 1 bus. Luboměř pod Strážnou: Hranice 12:35, back 13:50 (15:18 off), every 480, 1 bus. path_check: 14:35 by Oseva and Kyžlířov – on the card.

- **533**, every 480, 1 bus, window 13:00-21:00
  - Hranice, autobusová stanice → Potštát, Boškov, točna: ok; slots 14:35 16:45 18:50, real 14:35 16:45 18:50; exact / within 3 / all 4 / 4 / 6; 28 min; typed 109 334 464
  - Potštát, Boškov, točna → Hranice, autobusová stanice: ok; slots 13:00 15:55 17:15, real 13:00 15:55 17:15 20:53; exact / within 3 / all 3 / 3 / 5; 25 min; typed 14 239 414
- **533 Luboměř**, every 480, 1 bus, window 12:30-20:30
  - Hranice, autobusová stanice → Luboměř pod Strážnou: ok; slots 12:35, real 12:35 15:18; exact / within 3 / all 1 / 1 / 3; 63 min; typed 214
  - Luboměř pod Strážnou → Hranice, autobusová stanice: ok; slots 13:50, real 13:50; exact / within 3 / all 1 / 1 / 3; 40 min; typed 289

### 534 Hranice-Jindřichov

Hourly: Hranice :50 (14:50 – 18:50), Jindřichov :20 (15:20 – 17:20); 12:20 / 12:50 off. Every 60, 1 bus; Step 4 ok.

- **534**, every 60, 1 bus, window 15:00-17:00
  - Hranice, autobusová stanice → Jindřichov, horní konec: ok; slots 15:50 16:50, real 15:50 16:50; exact / within 3 / all 4 / 4 / 9; 26 min; typed 49
  - Jindřichov, horní konec → Hranice, autobusová stanice: ok; slots 15:20 16:20, real 15:20 16:20; exact / within 3 / all 3 / 3 / 8; 23 min; typed 19

### 535 Hranice-Bělotín-Hustopeče n.Bečvou-Vysoká-Poruba

School-time line: Hranice 12:50 (to Vysoká and to Poruba), 14:38, 18:50; Vysoká 13:03, 17:05; Poruba 14:25; Nejdek 13:00, 15:05 / Hranice 14:30, 16:45. Three lines, each read only with its own ends: Vysoká every 480 (2 / 2, 18:50 off), Poruba every 480 (1 / 1), Nejdek every 240 (2 / 2). Shorts around Hustopeče, Špičky and Milotice off (passing check ONE WAY at Hustopeče, náměstí). Milotice, u kaple: coverage exception. 949 → 536 at Skalička 13:18 → 13:20 once: not modelled.

- **535**, every 480, 2 buses, window 12:45-20:45
  - Hranice, autobusová stanice → Hustopeče nad Bečvou, Vysoká, točna: ok; slots 12:50 14:38, real 12:50 14:38 18:50; exact / within 3 / all 2 / 2 / 6; 52 min; typed 229 337
  - Hustopeče nad Bečvou, Vysoká, točna → Hranice, autobusová stanice: ok; slots 13:03 17:05, real 13:03 17:05; exact / within 3 / all 2 / 2 / 5; 44 min; typed 4 242
- **535 Poruba**, every 480, 1 bus, window 12:45-20:45
  - Hranice, autobusová stanice → Hustopeče nad Bečvou, Poruba, točna: ok; slots 12:50, real 12:50; exact / within 3 / all 1 / 1 / 2; 52 min; typed 229
  - Hustopeče nad Bečvou, Poruba, točna → Hranice, autobusová stanice: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 3; 53 min; typed 324
- **535 Nejdek**, every 240, 2 buses, window 13:00-17:00
  - Hranice, autobusová stanice → Bělotín, Nejdek, svatý Jan Nepomucký: ok; slots 14:30 16:45, real 14:30 16:45; exact / within 3 / all 2 / 2 / 3; 35 min; typed 89 224
  - Bělotín, Nejdek, svatý Jan Nepomucký → Hranice, autobusová stanice: ok; slots 13:00 15:05, real 13:00 15:05; exact / within 3 / all 2 / 2 / 2; 28 min; typed 124 239

### 536 Skalička-Hranice-Milotice n.Bečvou-Hustopeče n.Bečvou

Hranice – Ústí – Milotice – Hustopeče: Vysoká 13:45 / 17:05, back 14:24 / 18:05 (the 17:05 and 18:05 go round Černotín, Hluzov) every 480; Milotice 13:25 / 14:15 every 480; Hluzov 14:50 / 15:15 every 480 – Hluzov stops have no other bus. 1 bus each. path_check: 17:05 / 18:05 by Hluzov – on the card.

- **536**, every 480, 1 bus, window 13:30-21:30
  - Hranice, autobusová stanice → Hustopeče nad Bečvou, Vysoká, točna: ok; slots 13:45 17:05, real 13:45 17:05; exact / within 3 / all 2 / 2 / 3; 39 min; typed 4 284
  - Hustopeče nad Bečvou, Vysoká, točna → Hranice, autobusová stanice: ok; slots 14:24 18:05, real 14:24 18:05; exact / within 3 / all 2 / 2 / 2; 26 min; typed 64 323
- **536 Hluzov**, every 480, 1 bus, window 14:30-22:30
  - Hranice, autobusová stanice → Černotín, Hluzov, točna: ok; slots 14:50, real 14:50; exact / within 3 / all 2 / 2 / 3; 22 min; typed 349
  - Černotín, Hluzov, točna → Hranice, autobusová stanice: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 2 / 3; 20 min; typed 374
- **536 Milotice**, every 480, 1 bus, window 13:00-21:00
  - Hranice, autobusová stanice → Milotice nad Bečvou, E-TECHNIK: ok; slots 13:25, real 13:25; exact / within 3 / all 2 / 2 / 3; 20 min; typed 264
  - Milotice nad Bečvou, E-TECHNIK → Hranice, autobusová stanice: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 4; 21 min; typed 314

### 537 Hranice-Ústí-Všechovice-Provodovice

Hranice – Všechovice 14:15, 16:45 (18:45 off), back 13:10, 17:15: every 480, 1 bus. Provodovice 15:15 / 15:55: every 480, 1 bus. 537 → 538 at Všechovice (14:59 → 15:01) once; Rouské shuttle off.

- **537**, every 480, 2 buses, window 13:00-21:00
  - Hranice, autobusová stanice → Všechovice, autobusová stanice: ok; slots 14:15 16:45, real 14:15 16:45 18:45; exact / within 3 / all 2 / 2 / 7; 32 min; typed 314 464
  - Všechovice, autobusová stanice → Hranice, autobusová stanice: ok; slots 13:10 17:15, real 13:10 17:15; exact / within 3 / all 2 / 2 / 5; 30 min; typed 14 249
- **537 Provodovice**, every 480, 1 bus, window 15:00-23:00
  - Hranice, autobusová stanice → Provodovice, rozcestí: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 2; 35 min; typed 374
  - Provodovice, rozcestí → Hranice, autobusová stanice: ok; slots 15:55, real 15:55; exact / within 3 / all 1 / 1 / 2; 35 min; typed 414

### 538 Hranice-Všechovice-Horní Újezd

Hranice – Horní Újezd 14:40, 16:20, 18:40, back 13:00, 15:40, 17:05 (the 17:05 runs on to Cement závod): every 480 exact, 1 bus. Malhotice short and Všechovice 15:01 off.

- **538**, every 480, 1 bus, window 13:00-21:00
  - Hranice, autobusová stanice → Horní Újezd, točna: ok; slots 14:40 16:20 18:40, real 14:40 16:20 18:40; exact / within 3 / all 3 / 3 / 7; 40 min; typed 99 339 439
  - Horní Újezd, točna → Hranice, autobusová stanice: ok; slots 13:00 15:40 17:05, real 13:00 15:40 17:05; exact / within 3 / all 4 / 4 / 6; 40 min; typed 4 239 399

### 539 Hranice-Rakov-Soběchleby

Hranice – Soběchleby 15:55, 16:55, 18:40, back 16:00, 17:00, 18:05: every 240 exact (every 60 fits 16:00 – 18:05 at Soběchleby, not Hranice 18:40). Rakov shorts 13:50 / 14:30, back 14:22 / 15:15: every 240 (read with their own ends). path_check: 15:55 by Býškovice – on the card.

- **539**, every 240, 2 buses, window 15:00-19:00
  - Hranice, autobusová stanice → Soběchleby, kostel: ok; slots 15:55 16:55 18:40, real 15:55 16:55 18:40; exact / within 3 / all 3 / 3 / 9; 40 min; typed 99 174 234
  - Soběchleby, kostel → Hranice, autobusová stanice: ok; slots 16:00 17:00 18:05, real 16:00 17:00 18:05; exact / within 3 / all 3 / 3 / 8; 40 min; typed 64 179 239
- **539 Rakov**, every 240, 2 buses, window 13:30-17:30
  - Hranice, autobusová stanice → Rakov, restaurace: ok; slots 13:50 14:30, real 13:50 14:30; exact / within 3 / all 2 / 2 / 3; 30 min; typed 49 89
  - Rakov, restaurace → Hranice, autobusová stanice: ok; slots 14:22 15:15, real 14:22 15:15; exact / within 3 / all 2 / 2 / 3; 28 min; typed 81 134

### 928 Hranice-Partutovice-Spálov

Hranice – Olšovec – Luboměř – Spálov, one bus: Hranice 12:20, 13:40, 15:00 are every 80, but 16:50 and the far end are not. Exact every 480 (4 / 4, 19:00 off), 1 bus. Partutovice shorts 14:40 / 16:10, back 15:13 / 16:30, every 240 (read with their own ends), 1 bus. path_check: 15:00 / 16:50 by Lipná – on the card.

- **928**, every 480, 2 buses, window 12:15-20:15
  - Hranice, autobusová stanice → Spálov, obecní úřad: ok; slots 12:20 13:40 15:00 16:50, real 12:20 13:40 15:00 16:50 19:00; exact / within 3 / all 4 / 4 / 9; 42 min; typed 199 279 359 469
  - Spálov, obecní úřad → Hranice, autobusová stanice: ok; slots 13:05 14:20 16:10 17:45, real 13:05 14:20 16:10 17:45; exact / within 3 / all 4 / 4 / 8; 30 min; typed 44 244 319 429
- **928 Partutovice**, every 240, 2 buses, window 14:30-18:30
  - Hranice, autobusová stanice → Partutovice, horní konec: ok; slots 14:40 16:10, real 14:40 16:10; exact / within 3 / all 2 / 2 / 3; 30 min; typed 99 189
  - Partutovice, horní konec → Hranice, autobusová stanice: ok; slots 15:13 16:30, real 15:13 16:30; exact / within 3 / all 2 / 2 / 3; 16 min; typed 132 209

### 929 Hranice-Bělotín-Odry

Hranice – Bělotín – Polom – Odry in pieces by one bus (Bělotín 12:45, Polom 13:05, Odry 14:35, Hranice 15:35, Odry 16:07): its chain every 480, 1 bus. Lučice stops only here.

- **929**, every 480, 1 bus, window 12:30-20:30
  - Bělotín, střed → Polom, rozcestí k železniční stanice: ok; slots 12:45, real 12:45; exact / within 3 / all 1 / 1 / 1; 18 min; typed 224
  - Polom, rozcestí k železniční stanice → Odry, autobusová stanice: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 1; 28 min; typed 244
  - Odry, autobusová stanice → Polom, rozcestí k železniční stanice: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 41 min; typed 334
  - Polom, rozcestí k železniční stanice → Hranice, autobusová stanice: not timed
  - Hranice, autobusová stanice → Odry, autobusová stanice: ok; slots 15:35, real 15:35; exact / within 3 / all 1 / 1 / 2; 31 min; typed 394
  - Odry, autobusová stanice → Hranice, autobusová stanice: ok; slots 16:07, real 16:07; exact / within 3 / all 1 / 1 / 3; 27 min; typed 426
  - Hranice, autobusová stanice → Bělotín, střed: not timed

### 949 Hranice-Kelč-Dolní Těšice

Hranice – Kelč – Dolní Těšice: Dolní Těšice 12:05, 14:45 / 12:45, 15:35 every 240 (18:50 off); Kelč 13:50, 16:25 / 14:33, 17:00 every 240 (read with own ends). Skalička short 13:00 off.

- **949**, every 240, 2 buses, window 12:00-16:00
  - Hranice, autobusová stanice → Dolní Těšice, Obecní úřad: ok; slots 12:05 14:45, real 12:05 14:45; exact / within 3 / all 2 / 2 / 6; 40 min; typed 104 184
  - Dolní Těšice, Obecní úřad → Hranice, autobusová stanice: ok; slots 12:45 15:35, real 12:45 15:35; exact / within 3 / all 2 / 2 / 6; 46 min; typed 154 224
- **949 Kelč**, every 240, 2 buses, window 13:30-17:30
  - Hranice, autobusová stanice → Kelč, autobusová stanice: ok; slots 13:50 16:25, real 13:50 16:25; exact / within 3 / all 2 / 2 / 3; 36 min; typed 49 204
  - Kelč, autobusová stanice → Hranice, autobusová stanice: ok; slots 14:33 17:00, real 14:33 17:00; exact / within 3 / all 2 / 2 / 3; 36 min; typed 92 239

### 950 Hranice-Býškovice-Bystřice p.Host.

Hranice – Býškovice – Bystřice: Hranice 13:00, 14:50, Bystřice 14:02, 16:50: every 240 exact, 2 buses. DESTA shorts off.

- **950**, every 240, 2 buses, window 13:00-17:00
  - Hranice, autobusová stanice → Bystřice pod Hostýnem, autobusová stanice: ok; slots 13:00 14:50, real 13:00 14:50; exact / within 3 / all 2 / 2 / 5; 45 min; typed 109 239
  - Bystřice pod Hostýnem, autobusová stanice → Hranice, autobusová stanice: ok; slots 14:02 16:50, real 14:02 16:50; exact / within 3 / all 2 / 2 / 5; 44 min; typed 61 229

### 920930 Přerov-Hranice-Opava

Přerov – Hranice – Opava (ARRIVA). Two buses in the afternoon: one Přerov 14:45 → Hranice, 16:35 back, 17:40 out; the other Hranice 14:10 → Přerov, 15:25 to Opava, 18:10 back. Typed as the two chains every 480, 1 bus each. Opava, Odry, Fulnek stops are on the ODIS sheets too.

- **920930**, every 480, 1 bus, window 14:30-22:30
  - Přerov, autobusové nádraží → Hranice, autobusová stanice: ok; slots 14:45, real 14:45 20:35; exact / within 3 / all 1 / 1 / 2; 55 min; typed 344
  - Hranice, autobusová stanice → Přerov, autobusové nádraží: ok; slots 16:35, real 16:35; exact / within 3 / all 1 / 1 / 1; 60 min; typed 454
  - Přerov, autobusové nádraží → Hranice, autobusová stanice: ok; slots 17:40, real 17:40; exact / within 3 / all 1 / 1 / 3; 50 min; typed 39
  - Hranice, autobusová stanice → Přerov, autobusové nádraží: not timed
- **920930 Opava**, every 480, 1 bus, window 14:00-22:00
  - Hranice, autobusová stanice → Přerov, autobusové nádraží: ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 3; 55 min; typed 309
  - Přerov, autobusové nádraží → Opava, Východní nádraží: ok; slots 15:25, real 15:25; exact / within 3 / all 1 / 1 / 2; 124 min; typed 384
  - Opava, Východní nádraží → Přerov, autobusové nádraží: ok; slots 18:10, real 18:10; exact / within 3 / all 1 / 1 / 2; 125 min; typed 69
  - Přerov, autobusové nádraží → Hranice, autobusová stanice: not timed

### Not modelled

- 925111: Evening line from 19:00 (Kozlovice – bus station – Předmostí – Dluhonice); every stop is on 101, 104, 105, 106 and 511.
- 925112: Evening line from 17:55: the buses of 2 and 3 run through Vinary – bus station – hospital – Lověšice as 12; every stop is on 102, 101, 105 and 103.
- 926006: ARRIVA's town line to the old people's home, in the afternoon 13:40 and back 14:05; every stop is on MHD Hranice 4 and 8.
- 926007: Transdev's line 7: one round 14:20 / 14:45, 16:08 Schäfer – Albert, 18:45 to the home, and two-stop trips from the bus station to Schäfer (15:04, 17:08) that bring the buses of 2 and 3 there (on the card of 3). Every stop is on MHD Hranice 1, 4 and 8.
- 927007: ARRIVA's line 7: 13:44 bus station – Schäfer, 14:02 round CVH, 14:07 Schäfer – bus station; every stop is on MHD Hranice 4 + 3, 8 and 1.

## Found in the data

- 926006 and 926007 / 926008 / 927007 have a detour version valid on the same dates as the regular one (13 – 31 Dec 2026); the shared version rule took the detour for 926002 / 3 / 5 / 6 and the regular one for 926007 / 8 and 927007. All are read from the regular versions now (`regular_not_diversion`).
- The town JDFs of Přerov and Hranice write stops without the town; one stop is written two ways by two operators in five cases (Hranice předměstí / Předměstí, sady / Sady, Přerov Dům služeb / dům služeb, drůbežárny / Drůbežárny, Lhotka,most / Přerov,Lhotka,most): `stop_name_fixed` gives each one name. No stop is merged (`terminus_alias` is empty).
- 925114 (MHD Přerov 14) and 926012 (MHD Hranice 12) run only at weekends; 926012 has M rows into 926005 and 926007, all on weekend days.

## Not checked

- Plates: there is no vehicle source yet (no live map known for the Olomoucký kraj). Worth checking first: the 101 / 108 pool, the Lipník buses (517, 519, 520, 524), 941 / 943 at Dřevohostice, and the outstation readings of 522 and 943.
- Guaranteed connections and timed hubs; stands.
- The sheet page: 04_roster and 06_render were not run.

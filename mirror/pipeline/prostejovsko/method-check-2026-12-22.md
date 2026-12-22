# Method check, Prostějovsko, 22 Dec 2026

Timetable: CIS JŘ export of 9 Dec 2026 on Tue 15 Dec 2026; 780449 read on Mon 14 Dec (the times of three workdays), 780853 from the export of 22 Dec. Real trips are those that leave between 12:00 and 20:00. Written by `authoring/write_method_check.py`; the 12 Dec design and its method check are in `_snapshots/olk-2026-12-22/prostejovsko/`.

## Summary

- Simutrans lines 72 → 67, rows 237 → 151, buses 100 → 87 (the coach 780853, 2 buses, is new).
- 45 lines run at an interval, 22 every 480 on real minutes; 10 of them have more than two rows, four at most.
- One Simutrans line carries two numbers, 444 + 445: one bus, three rows, all real minutes. Every other pair of the draft was tried apart; none needs fewer buses joined with every real trip typed in four rows.
- Minutes were chosen for the whole sheet at once: distance of the real trips from the slots plus the mean wait on every road two or more lines share, both ways, the trips of Blanensko, Vyškovsko and Svitavsko counted in; then set by hand to the minutes most real trips keep.

## Every line

Busiest stretch of the line served both ways: real and typed departures 12:00-20:00 each way, all Simutrans lines of the number together (loops and exact lines by their rows).

| Line | Now | Stretch | Real | Typed | Buses 12 Dec → now |
|---|---|---|---|---|---|
| 400 | 400 e90 1b; 400 Bystročice e90 2b | Olomoucká – Svatoplukova DONA | 11 / 10 | 10 / 11 | 6 → 3 |
| 401 | 401 e60 2b | Smržice, ZŠ – Smržice, kovárna | 8 / 8 | 8 / 8 | 3 → 2 |
| 402 | 402 e60 1b | Držovice, autoopravna – Držovice, hlavní zastávka | 7 / 7 | 8 / 8 | 1 → 1 |
| 412 | 412 e80 1b | Olšany u Prostějova, Hablov, restaurace – Vrbátky, Dubany | 6 / 6 | 6 / 6 | 1 → 1 |
| 404 | 404 e480 2b; 404 Biskupice e480 1b | Tovačov, bus st. – Troubky, Zavadilka | 3 / 3 | 3 / 3 | 2 → 3 |
| 405 | 405 e180 1b; 405 Bedihošť e180 1b | Hrubčice, Kralická – Kralice na Hané, Hrubčická | 5 / 6 | 5 / 5 | 1 → 2 |
| 406 | 406 e240 1b | Brodek u Prostějova – Hradčany-Kobeřice, Kobeřice | 4 / 4 | 4 / 4 | 2 → 1 |
| 408 | 408 e120 1b | Brodek u Prostějova – Brodek u Prostějova, zámek | 8 / 5 | 8 / 8 | 1 → 1 |
| 409 | 409 e160 1b | Otaslavice, Masna – Otaslavice, pošta | 4 / 2 | 3 / 6 | 1 → 1 |
| 410 | 410 e60 2b | Dětkovice – Dětkovice, kaple | 11 / 11 | 16 / 16 | 2 → 2 |
| 957 | 957 e60 2b | bus st. – Újezd | 7 / 7 | 8 / 8 | 2 → 2 |
| 430 | 430 e120 1b; 430 Ohrozim e120 1b | Krumsín, u kostela – Krumsín, u svatého Jana | 7 / 6 | 8 / 8 | 1 → 2 |
| 431 | 431 e90 2b; 431 Nové Sady e480 1b | Mostkovice, kino – Mostkovice, pomník | 3 / 5 | 6 / 7 | 3 → 3 |
| 433 | 433 e480 1b | Niva, čekárna – Protivanov | 3 / 3 | 3 / 3 | 1 → 1 |
| 434 | 434 e90 2b | Mostkovice, rozcestí VOP – Krasice, rozcestí | 7 / 5 | 6 / 5 | 3 → 2 |
| 435 | 435 e480 1b; 435 Skřípov e480 1b | Suchdol, Jednov – Suchdol, ZŠ | 3 / 3 | 3 / 3 | 0 → 2 |
| 961 | 961 e120 1b; 961 Boskovice e240 1b; 961 Benešov e240 1b; 961 Hamry e480 2b | bus st. – Floriánské náměstí | 10 / 7 | 11 / 11 | 5 → 5 |
| 436 | 436 e90 2b | Ptení – Ptení, Ptenský Dvorek, restaurace | 5 / 4 | 5 / 5 | 3 → 2 |
| 437 | 437 e240 1b; 437 Maleny e120 1b | bus st. – Sladkovského | 7 / 6 | 8 / 8 | 2 → 2 |
| 438 | 438 e60 2b | Přemyslovice, obchod – Přemyslovice, pošta | 11 / 10 | 16 / 16 | 2 → 2 |
| 439 | 439 e160 1b; 439 Lutín e120 2b | Drahanovice, Na Nové – Drahanovice, rail. st. | 6 / 6 | 7 / 7 | 3 → 3 |
| 440 | 440 e90 2b | Konice, bus st. – Konice, středisko SÚS | 7 / 8 | 11 / 11 | 2 → 2 |
| 441 | 441 e90 2b | bus st. – Sladkovského | 5 / 5 | 5 / 5 | 1 → 2 |
| 442 | 442 e90 2b | Drahanovice, Ludéřov, restaurace – Pěnčín, ZŠ | 5 / 3 | 5 / 5 | 2 → 2 |
| 443 | 443 e480 1b | Konice, U Štafů – Konice, bus st. | 3 / 3 | 3 / 3 | 1 → 1 |
| 444 | 444 e480 1b | Konice, bus st. – Skřípov, LINAPLAST | 3 / 2 | 2 / 2 | 1 → 1 |
| 445 | 444 + 445 e480 1b | Konice, čerpací stanice – Konice, bus st. | 2 / 1 | 2 / 1 | 1 → 1 |
| 446 | 446 e480 1b | Ludmírov, Na srdéčku – Ludmírov, obchod | 2 / 3 | 2 / 2 | 1 → 1 |
| 447 | 447 e480 1b; 447 Březsko e480 1b | Hvozd, Otročkov, rozcestí 0.2 – Hvozd, u mlýna | 3 / 3 | 3 / 3 | 2 → 2 |
| 448 | 448 e480 1b | Konice, bus st. – Konice, středisko SÚS | 3 / 3 | 2 / 2 | 1 → 1 |
| 449 | 449 e480 1b | Stínava – Ptení, ZŠ | 1 / 1 | 1 / 1 | 1 → 1 |
| 935 | 935 e480 1b | Jaroměřice, Nadevsí – Jaroměřice, náves | 3 / 3 | 3 / 3 | 1 → 1 |
| 301 | 301 e120 1b | Budětsko, rozcestí 0.6 – Ochoz | 3 / 2 | 4 / 4 | 1 → 1 |
| 931 | 931 e90 1b; 931 Zlín e480 1b | Kojetín, náměstí – Uhřičice | 4 / 4 | 6 / 6 | 2 → 2 |
| 932 | 932 e120 1b; 932 Skalka e120 2b; 932 Pivín e480 1b | Klenovice na Hané, obchod – Čelčice | 8 / 9 | 10 / 10 | 2 → 4 |
| 933 | 933 e90 2b | Němčice nad Hanou, nákupní středisko – Němčice nad Hanou, rail. st. | 9 / 9 | 10 / 10 | 3 → 2 |
| 934 | 934 e90 2b; 934 Němčice e480 1b | Nezamyslice, ZŠ – Nezamyslice, rail. st. | 7 / 6 | 10 / 12 | 3 → 3 |
| MHD Prostějov 2 | 2 e40 1b | Brněnská – Šárka | 11 / 11 | 12 / 12 | 3 → 1 |
| MHD Prostějov 4 | 4 e24 2b | Drozdovice – koupelky | 16 / 19 | 20 / 20 | 4 → 2 |
| MHD Prostějov 5 | 5 e30 2b | Vrahovice, Vrahovická – Vrahovice, střed | 17 / 17 | 16 / 16 | 3 → 2 |
| MHD Prostějov 7 | 7 e240 1b | Domamyslice – Čechovice | 2 / 2 | 2 / 2 | 1 → 1 |
| MHD Prostějov 9 | 9 e60 1b | Floriánské náměstí – Vápenice | 6 / 7 | 8 / 8 | 4 → 1 |
| MHD Prostějov 11 | 11 e60 1b | Svatoplukova – Vápenice | 7 / 7 | 8 / 8 | 2 → 1 |
| MHD Prostějov 16 | 16 e480 1b | Domamyslice – Čechovice | 2 / 2 | 2 / 2 | 1 → 1 |
| MHD Prostějov 19 | 19 e40 1b | Svatoplukova – bus st. | 12 / 11 | 12 / 12 | 1 → 1 |
| MHD Prostějov 21 | 21 e120 1b | Dolní FTL – Šárka lékárna | 4 / 3 | 4 / 4 | 1 → 1 |
| MHD Prostějov 32 | 32 e60 1b; 32 OC e480 1b | Floriánské náměstí – Plumlovská | 9 / 9 | 10 / 10 | 3 → 2 |
| MHD Prostějov 41 | 41 e120 1b | Drozdovice – koupelky | 5 / 4 | 4 / 4 | 3 → 1 |
| MHD Prostějov 61 | 61 e48 1b | Svatoplukova – bus st. | 10 / 8 | 10 / 10 | 4 → 1 |
| 780853 | 780853 e480 2b | Libchavy, Dolní Libchavy, pošta – Sopotnice, požární zbrojnice | 1 / 1 | 1 / 1 | 0 → 2 |

## Pairs of lines

The export names no run-on for these licences (no "bez přestupu", no "pokračuje"); its M rows are connections. Bus counts with every real trip typed:

| Pair | Where | Evidence | Verdict |
|---|---|---|---|
| 409 → 406, 406 → 409, 406 → 408 | Otaslavice, Brodek | 12:55 / 12:55, 17:04 / 17:05; 406 ends at Brodek 13:47, 408 leaves 14:07 | apart: 409, 406 and 408 need one bus each, and together they fill 2.3, so a joined line saves none |
| 412 ⇄ 400 | Olšany, u parku | 15:04 / 15:05, 12:20 / 12:21, once each way | apart |
| 961 → 434 | Plumlov, Ohrozimská | 13:29 / 13:29, 17:10 / 17:11 | apart, named on 434 as probably the same bus |
| 434 ⇄ 435 ⇄ 436 | Lipová; Horní Štěpánov | 13:06 / 13:15, 14:33 / 14:50; 13:00 / 13:15, 15:08 / 15:27 | apart: 435 is two lines with a bus each; 434 and 436 run at intervals, a joined line could not |
| 433 ⇄ 961 school loop | Protivanov, ZŠ | 14:55 / 15:08, 15:24 / 15:26 | the loop is folded into 434 |
| 444 → 445 | Skřípov, LINAPLAST | 13:55 / 14:05 | joined for that round only: one bus, the 13:45, 14:05 and 15:05 at their real minutes |
| 446 → 447 | Ludmírov, Na srdéčku | 14:03 / 14:03 | apart, 1 bus each |
| 932 / 933 / 934 | Dřínov, Vřesovice, Němčice, Nezamyslice | one pool of buses, no M row in the afternoon | apart: 9 buses (12 Dec: 8), every line between one pair of ends |
| 301 → 304 | Luká | 14:13 / 14:13 | apart, named on 301 |

## Line by line

### 400 Prostějov – Lutín – Olomouc

Nine out, eight back plus the pieces at Olšany: two lines every 90, 45 minutes apart in both directions, 11 a way with 3 buses; every 60 (8) is too thin. The Bystročice line keeps the real 13:00 and 14:30 and the real end at the bus station. Olšany, sokolovna and Žerůvky are on one trip (15:05), so they stay off (411 has Žerůvky). 412 ⇄ 400 at Olšany (12:20 / 12:21, 15:04 / 15:05): once each way, a connection in the export, not joined.

- **400**, every 90: bus st. → Olomouc, Tržnice plocha, 35 min: 12:15 13:45 15:15 16:45 18:15 19:45
- **400**, every 90: Olomouc, Tržnice plocha → bus st., 35 min: 12:55 14:25 15:55 17:25 18:55
- **400 Bystročice**, every 90: bus st. → Olomouc, bus st., 47 min: 13:00 14:30 16:00 17:30 19:00
- **400 Bystročice**, every 90: Olomouc, bus st. → bus st., 50 min: 13:25 14:55 16:25 17:55 19:25
- Real trips 23. More than 15 minutes from a slot, or with no row: 14:05 bus st. → Olomouc, Tržnice plocha; 14:15 Lutín, Sigma → bus st.; 15:05 Olšany u Prostějova, u parku → Olomouc, Tržnice plocha; 15:07 Olšany u Prostějova, u parku → bus st.; 15:35 Olomouc, Tržnice plocha → bus st.; 17:50 bus st. → Olomouc, Tržnice plocha; 18:35 Olomouc, Tržnice plocha → bus st.. Near a slot, but they end off the row: 12:05 bus st. → Olomouc, bus st.; 14:45 bus st. → Lutín, Sigma; 16:30 bus st. → Olomouc, bus st..

### 401 Prostějov – Čelechovice na Hané – Lutín – Olšany u Prostějova

:30 at both ends keeps the 14:30 and the 15:30 each way.

- **401**, every 60: bus st. → Lutín, Sigma, 42 min: 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30
- **401**, every 60: Lutín, Sigma → bus st., 38 min: 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30
- Real trips 16. More than 15 minutes from a slot, or with no row: 12:50 Lutín, Sigma → bus st.; 13:10 bus st. → Lutín, Sigma; 13:55 bus st. → Čelechovice na Hané, Světničky; 14:21 Čelechovice na Hané, Světničky → bus st.; 15:05 Čelechovice na Hané, Světničky → bus st.; 17:00 Lutín, Sigma → bus st..

### 402 Prostějov – Držovice

Turn of 1 minute at točna: the real 15:49 / 15:50, 16:49 / 16:50 and 19:49 / 19:50.

- **402**, every 60: bus st. → Držovice, točna, 14 min: 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35
- **402**, every 60: Držovice, točna → bus st., 15 min: 12:50 13:50 14:50 15:50 16:50 17:50 18:50 19:50
- Real trips 14. More than 15 minutes from a slot, or with no row: 15:10 Držovice, točna → bus st..

### 412 Prostějov – Vrbátky – Lutín

Six trips each way between Biskupice and Olšany, three on to Prostějov: one bus every 80 covers all of them end to end (34 + 42 minutes and two turns of 2). Road of the 12:30 to Biskupice and the 14:10 from there; back the 14:50 and the 15:45.

- **412**, every 80: bus st. → Lutín, Sigma, 34 min: 12:20 13:40 15:00 16:20 17:40 19:00
- **412**, every 80: Lutín, Sigma → bus st., 42 min: 12:56 14:16 15:36 16:56 18:16 19:36
- Real trips 12. More than 15 minutes from a slot, or with no row: 12:21 Olšany u Prostějova, u parku → bus st.; 13:33 Biskupice → Olšany u Prostějova, u parku; 13:50 Olšany u Prostějova, u parku → Biskupice; 14:10 Biskupice → Lutín, Sigma; 14:35 bus st. → Olšany u Prostějova, u parku; 14:50 Lutín, Sigma → Biskupice; 17:52 Lutín, Sigma → bus st..

### 404 Prostějov – Tovačov – Přerov

Two out and three back (one more out at 11:25). The three real buses take three roads, so two lines: 404 on the road of the 12:45 out and the 13:35 back, 404 Biskupice on that of the 14:15 out and the 15:40 back. Four of the six real trips keep their minute and their road, the 11:25 and the 15:00 their minute. One line on the road of the 11:25 also needs 3 buses for the real minutes and leaves no direct bus from Biskupice to Tovačov.

- **404**, every 480: bus st. → Přerov, bus st., 60 min: 11:25 12:45
- **404**, every 480: Přerov, bus st. → bus st., 62 min: 13:35 15:00
- **404 Biskupice**, every 480: bus st. → Přerov, bus st., 70 min: 14:15
- **404 Biskupice**, every 480: Přerov, bus st. → bus st., 48 min: 15:40
- Real trips 5. All within 15 minutes of a slot.

### 405 Prostějov – Tovačov – Oplocany – Kojetín

Five out, five back (one more out at 11:55). Of the six out three go by Bedihošť, ZŠ and three by Mubea, so two lines every 180 with one bus each, 2 buses as before: 405 Bedihošť gives Bedihošť its buses to Kralice, Hrubčice and Tovačov. 405 keeps the real 13:45 and, at Tovačov, the 12:50 back; 405 Bedihošť leaves at 15:05, ten minutes from the real 14:55. It comes back by Hrubčice, Otonovice (the real 11:42 from Tovačov and the 14:11 that starts there): 46 minutes, still 1 bus. It leaves Oplocany at 14:00: from Hrubčice the real buses take 18 to 23 minutes, so it has 19 minutes at Prostějov. On the shared road 405 is 8 minutes or more from 404 and 15 or more from 403 of Přerovsko; at 12:05 and not 12:15 so that it does not run with the 500 from Klopotovice to Tovačov or just before 931 to Bedihošť.

- **405**, every 180: bus st. → Oplocany, restaurace, 48 min: 13:45 16:45 19:45
- **405**, every 180: Oplocany, restaurace → bus st., 40 min: 12:45 15:45 18:45
- **405 Bedihošť**, every 180: bus st. → Oplocany, restaurace, 53 min: 12:05 15:05 18:05
- **405 Bedihošť**, every 180: Oplocany, restaurace → bus st., 46 min: 14:00 17:00
- Real trips 10. More than 15 minutes from a slot, or with no row: 16:48 Tovačov, bus st. → bus st.; 17:45 bus st. → Tovačov, bus st.; 18:00 Oplocany, restaurace → bus st.; 18:45 bus st. → Oplocany, restaurace.

### 406 Otaslavice – Nezamyslice

Four each way. The 14:50 road back serves Víceměřice, ÚSP. The other way back is that of the 13:25 to Brodek and of the 14:07 of 408 from there by Ondratice and Sněhotice to Otaslavice, probably the same bus: 43 minutes, so the one bus still has 17 minutes at Otaslavice. Ondratice then has ten buses each way for ten (eight before), Sněhotice six from Brodek for six (four before).

- **406**, every 240: Otaslavice, pošta → Nezamyslice, ZŠ, 27 min: 13:30 17:30
- **406**, every 240: Nezamyslice, ZŠ → Otaslavice, pošta, 32 min: 14:30 18:30
- **406**, every 240: Otaslavice, pošta → Nezamyslice, ZŠ, 27 min: 15:30 19:30
- **406**, every 240: Nezamyslice, ZŠ → Otaslavice, pošta, 43 min: 12:30 16:30
- Real trips 8. More than 15 minutes from a slot, or with no row: 12:55 Otaslavice, pošta → Nezamyslice, ZŠ; 13:25 Nezamyslice, ZŠ → Brodek u Prostějova; 14:50 Nezamyslice, ZŠ → Otaslavice, pošta; 17:05 Otaslavice, pošta → Nezamyslice, ZŠ.

### 408 Prostějov – Otaslavice – Podivice

The real shuttle. The 13:10 school round and the 14:07 would need a bus of their own; 406 now runs through Ondratice and Sněhotice for them.

- **408**, every 120: bus st. → Podivice, 52 min: 12:40 14:40 16:40 18:40
- **408**, every 120: Podivice → bus st., 53 min: 13:40 15:40 17:40 19:40
- Real trips 8. More than 15 minutes from a slot, or with no row: 12:40 Podivice → bus st..

### 409 Prostějov – Otaslavice

Seven out, five of them to Otaslavice, two back. Three go out by Určice, three by Dobrochov, one straight: every 160 on four rows with one bus, the two roads by turns, turns of 2, 6, 8 and 15 minutes. The second road is that of the 16:20 to Brodek and of the 14:15 on to Otaslavice. Kobeřice, Dobrochov and Kelčice have their buses from Prostějov back.

- **409**, every 160: bus st. → Otaslavice, pošta, 42 min: 12:25 15:05 17:45
- **409**, every 160: Otaslavice, pošta → bus st., 25 min: 13:09 15:49 18:29
- **409**, every 160: bus st. → Otaslavice, pošta, 37 min: 13:40 16:20 19:00
- **409**, every 160: Otaslavice, pošta → bus st., 25 min: 14:25 17:05 19:45
- Real trips 9. More than 15 minutes from a slot, or with no row: 14:15 bus st. → Otaslavice, pošta; 14:45 Otaslavice, pošta → bus st.; 15:00 bus st. → Brodek u Prostějova; 16:18 bus st. → Otaslavice, pošta.

### 410 Prostějov – Určice – Kobylničky

- **410**, every 60: bus st. → Myslejovice, Kobylničky, 45 min: 12:50 13:50 14:50 15:50 16:50 17:50 18:50 19:50
- **410**, every 60: Myslejovice, Kobylničky → bus st., 45 min: 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40
- Real trips 13. More than 15 minutes from a slot, or with no row: 14:00 Myslejovice, Kobylničky → bus st.; 15:00 Myslejovice, Kobylničky → bus st..

### 957 Prostějov – Želeč – Vyškov

The two real buses run this hourly.

- **957**, every 60: bus st. → Vyškov, bus st., 58 min: 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45
- **957**, every 60: Vyškov, bus st. → bus st., 53 min: 12:47 13:47 14:47 15:47 16:47 17:47 18:47 19:47
- Real trips 14. More than 15 minutes from a slot, or with no row: 12:15 bus st. → Vyškov, bus st.; 12:17 Vyškov, bus st. → bus st.; 19:20 bus st. → Vyškov, bus st..

### 430 Prostějov – Prostějovičky

Seven trips from Prostějovičky, on two roads: every 120 on each, hourly together. Every 80 on one road (1 bus) gives six and takes Ohrozimská and VOP or Plumlov away.

- **430**, every 120: bus st. → Prostějovičky, točna, 32 min: 12:20 14:20 16:20 18:20
- **430**, every 120: Prostějovičky, točna → bus st., 35 min: 12:58 14:58 16:58 18:58
- **430 Ohrozim**, every 120: bus st. → Prostějovičky, točna, 39 min: 13:15 15:15 17:15 19:15
- **430 Ohrozim**, every 120: Prostějovičky, točna → bus st., 35 min: 12:13 14:13 16:13 18:13
- Real trips 13. More than 15 minutes from a slot, or with no row: 13:35 bus st. → Prostějovičky, točna; 15:40 Prostějovičky, točna → bus st.; 17:50 Prostějovičky, točna → bus st.; 18:40 bus st. → Prostějovičky, točna; 19:45 Prostějovičky, točna → Plumlov, Žárovice. Near a slot, but they end off the row: 16:54 Prostějovičky, točna → Plumlov, Žárovice.

### 431 Prostějov – Drahany – Rozstání,Baldovec

Five out, three back. Every 90 (2 buses) for the trips to Baldovec; the 12:25 and the 14:40 run by Nové Sady and Otinoves, pohostinství and are a round of their own (1 bus). Four rows every 180 on both roads would need 3 buses too. Back by Rozstání, hřbitov as every real bus, then by the road of the 10:45, the only one through both Bousín and Niva.

- **431**, every 90: bus st. → Rozstání, Baldovec, točna, 63 min: 12:10 13:40 15:10 16:40 18:10 19:40
- **431**, every 90: Rozstání, Baldovec, točna → bus st., 62 min: 12:00 13:30 15:00 16:30 18:00 19:30
- **431 Nové Sady**, every 480: Rozstání, Baldovec, točna → bus st., 69 min: 12:25
- **431 Nové Sady**, every 480: bus st. → Rozstání, Baldovec, točna, 74 min: 14:40
- Real trips 8. More than 15 minutes from a slot, or with no row: 18:45 bus st. → Rozstání, Baldovec, točna.

### 433 Prostějov – Protivanov – Drahany – Rozstání

Two loops one way, one the other: three rows with one time each, no made-up trip. The 961 school loop (15:08, Protivanov, ZŠ to Buková) is folded into 434.

- **433**, every 480: Protivanov, ZŠ → Protivanov, ZŠ, 40 min: 12:45
- **433**, every 480: Protivanov, ZŠ → Protivanov, ZŠ, 40 min: 14:15
- **433**, every 480: Protivanov, ZŠ → Protivanov, ZŠ, 35 min: 15:26
- Real trips 4. More than 15 minutes from a slot, or with no row: 19:55 Rozstání, Baldovec, točna → Protivanov.

### 434 Prostějov – Buková – Protivanov

Five out, four back at Lipová; every 120 would be one short outbound. Back by Plumlov, Ohrozimská as the 14:50: 58 minutes, still 2 buses.

- **434**, every 90: bus st. → Protivanov, 54 min: 12:30 14:00 15:30 17:00 18:30
- **434**, every 90: Protivanov → bus st., 58 min: 12:51 14:21 15:51 17:21 18:51
- Real trips 11. More than 15 minutes from a slot, or with no row: 14:50 Lipová, točna → bus st.; 14:50 bus st. → Protivanov; 17:11 Plumlov, Ohrozimská → bus st.; 17:53 Buková → bus st.; 19:00 bus st. → Buková.

### 435 Ptení – Protivanov – Horní Štěpánov

Two school trips each way, exact, and each way one of them runs through Skřípov: two lines with one bus each. As one line they also need 2 buses.

- **435**, every 480: Lipová, točna → Horní Štěpánov, točna, 40 min: 13:15
- **435**, every 480: Horní Štěpánov, točna → Lipová, točna, 28 min: 14:05
- **435 Skřípov**, every 480: Horní Štěpánov, točna → Lipová, točna, 61 min: 13:15
- **435 Skřípov**, every 480: Lipová, točna → Horní Štěpánov, točna, 49 min: 14:19
- Real trips 4. All within 15 minutes of a slot.

### 961 Prostějov – Protivanov – Boskovice

Seven out to Protivanov and five back: hourly, every second bus on to Boskovice (1 out, 3 back in the window, one more out at 11:45). Of the three back two run by tábor Metra (12:10, 14:40) and one by Benešov (17:10), so the way back goes by turns: two lines every 240 with one bus each, 961 Boskovice by the camp and 961 Benešov by Benešov, 2 buses as before. One line with four rows would need 3, because the two halves are two hours apart and a round takes three. With the 961 of Blanensko, Benešov, Buková, Pavlov and Suchý towards Protivanov then have five buses for the real five (three before), and tábor Metra four for four. 961 Hamry: three school-time rounds, all three typed, which takes a second bus. At 13:45 it leaves together with the 961 to Protivanov; the real bus is the one to Hamry and Vícov. Boskovice :00 in odd hours keeps clear of the 961 of Blanensko (12:10, 14:15, 15:10, 16:10, 18:15).

- **961**, every 120: bus st. → Protivanov, 46 min: 13:45 15:45 17:45 19:45
- **961**, every 120: Protivanov → bus st., 45 min: 12:48 14:48 16:48 18:48
- **961 Boskovice**, every 240: bus st. → Boskovice, autobusové stanoviště, 93 min: 12:45 16:45
- **961 Boskovice**, every 240: Boskovice, autobusové stanoviště → bus st., 85 min: 15:00 19:00
- **961 Benešov**, every 240: bus st. → Boskovice, autobusové stanoviště, 93 min: 14:45 18:45
- **961 Benešov**, every 240: Boskovice, autobusové stanoviště → bus st., 94 min: 13:00 17:00
- **961 Hamry**, every 480: bus st. → Plumlov, Hamry, točna, 27 min: 12:40 13:45 14:40
- **961 Hamry**, every 480: Plumlov, Hamry, točna → bus st., 30 min: 13:21 14:25 15:13
- Real trips 20. More than 15 minutes from a slot, or with no row: 12:10 Boskovice, autobusové stanoviště → bus st.; 13:10 bus st. → Protivanov; 13:30 Protivanov → bus st.; 14:40 Boskovice, autobusové stanoviště → bus st.; 15:08 Protivanov, ZŠ → Protivanov, ZŠ; 15:15 bus st. → Boskovice, autobusové stanoviště. Near a slot, but they end off the row: 13:21 Plumlov, Hamry, točna → Plumlov, Ohrozimská; 16:48 Protivanov → Plumlov, Ohrozimská.

### 436 Prostějov – Ptení – Horní Štěpánov

Four each way. Every 120 needs 2 buses (63 + 63 minutes), every 90 the same 2. The minutes keep the 15:15 out and the 12:30, 15:27 and 18:30 back.

- **436**, every 90: bus st. → Horní Štěpánov, točna, 63 min: 12:15 13:45 15:15 16:45 18:15 19:45
- **436**, every 90: Horní Štěpánov, točna → bus st., 63 min: 12:30 14:00 15:30 17:00 18:30
- Real trips 8. More than 15 minutes from a slot, or with no row: 14:40 bus st. → Horní Štěpánov, točna; 16:30 Horní Štěpánov, točna → bus st.; 18:45 bus st. → Horní Štěpánov, točna.

### 437 Prostějov – Ptení – Konice

Three out to Konice, two back; the rest to Maleny or Ptení. Only the 12:50 goes by Lutotín and Bílovice, which have no other afternoon bus: every second bus to Konice takes that road, the other the straight one of the 15:40; four rows every 240, 1 bus. With 437 Maleny a bus leaves Prostějov about every hour.

- **437**, every 240: bus st. → Konice, bus st., 60 min: 13:40 17:40
- **437**, every 240: Konice, bus st. → bus st., 45 min: 14:43 18:43
- **437**, every 240: bus st. → Konice, bus st., 48 min: 15:40 19:40
- **437**, every 240: Konice, bus st. → bus st., 45 min: 12:35 16:35
- **437 Maleny**, every 120: bus st. → Stražisko, Maleny, 38 min: 12:25 14:25 16:25 18:25
- **437 Maleny**, every 120: Stražisko, Maleny → bus st., 35 min: 13:46 15:46 17:46 19:46
- Real trips 12. More than 15 minutes from a slot, or with no row: 12:50 bus st. → Konice, bus st.; 14:03 Stražisko, Maleny → bus st.; 14:45 bus st. → Stražisko, Maleny; 15:25 Stražisko, Maleny → bus st..

### 438 Prostějov – Přemyslovice – Konice

The only line of Hluchov. Five out, six back: every 90 with one bus left 2 and 6 minutes to turn on the fastest running times and few real buses near a slot; every 60 with 2 buses puts eight of the eleven within 10 minutes.

- **438**, every 60: bus st. → Konice, bus st., 42 min: 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40
- **438**, every 60: Konice, bus st. → bus st., 40 min: 12:44 13:44 14:44 15:44 16:44 17:44 18:44 19:44
- Real trips 11. More than 15 minutes from a slot, or with no row: 19:35 Přemyslovice, sokolovna → bus st..

### 439 Konice – Pěnčín – Lutín – Olomouc

Fourteen trips on many roads: two lines between the same ends, by Těšetice (out 13:38; back 12:15, 15:05) and by Lutín. Through Přemyslovice the 439 is the only line to Pěnčín.

- **439**, every 160: Konice, bus st. → Olomouc, bus st., 70 min: 13:38 16:18 18:58
- **439**, every 160: Olomouc, bus st. → Konice, bus st., 70 min: 12:25 15:05 17:45
- **439 Lutín**, every 120: Konice, bus st. → Olomouc, bus st., 104 min: 12:10 14:10 16:10 18:10
- **439 Lutín**, every 120: Olomouc, bus st. → Konice, bus st., 93 min: 12:05 14:05 16:05 18:05
- Real trips 14. More than 15 minutes from a slot, or with no row: 13:00 Přemyslovice, obchod → Lutín, Sigma; 13:13 Konice, bus st. → Olomouc, bus st.; 15:05 Olomouc, bus st. → Čechy pod Kosířem, pošta; 15:35 Konice, bus st. → Olomouc, bus st.; 16:02 Čechy pod Kosířem, pošta → Olomouc, bus st.. Near a slot, but they end off the row: 16:20 Konice, bus st. → Pěnčín, obecní úřad.

### 440 Prostějov – Pěnčín – Konice – Kladky

Six leave Prostějov between 12:00 and 20:00 and one at 11:40; three come back. Every 90 with 2 buses. At 12:00 and every 90 the villages from Stařechovice to Konice saw five for the real seven; at 13:13 (11:43) the row runs beside the real buses, at Nová Dědina, Slavíkov and Budětsko six for seven, and each real bus but the 13:45 has a slot within half an hour (the 13:45: 32 minutes). From 441 it is 43 and 47 minutes away on the road to Laškov. 438 leaves three minutes before it at 14:40 and 17:40, by another road from Kostelec; the mean wait from Prostějov to Konice is still shorter than really. From Prostějov itself it is five for six; every 90 cannot give six at both ends. The bus has 6 minutes at Kladky, because the slowest real trip takes 88. Every 60 would give eight and need 3 buses.

- **440**, every 90: bus st. → Kladky, ZŠ, 84 min: 13:13 14:43 16:13 17:43 19:13
- **440**, every 90: Kladky, ZŠ → bus st., 77 min: 13:13 14:43 16:13 17:43 19:13
- Real trips 9. More than 15 minutes from a slot, or with no row: 12:15 Kladky, ZŠ → bus st.; 13:45 bus st. → Konice, bus st.; 14:20 bus st. → Kladky, ZŠ; 15:00 bus st. → Kladky, ZŠ; 15:35 Kladky, ZŠ → bus st.; 18:50 bus st. → Kladky, ZŠ.

### 441 Prostějov – Pěnčín – Polomí – Luká

Five out, four back. Every 90 with 2 buses, all to Luká, the end of the 12:30; every 120 to Polomí with one bus gave four and left Luká out.

- **441**, every 90: bus st. → Luká, náměstí, 66 min: 12:30 14:00 15:30 17:00 18:30
- **441**, every 90: Luká, náměstí → bus st., 63 min: 12:08 13:38 15:08 16:38 18:08 19:38
- Real trips 9. More than 15 minutes from a slot, or with no row: 14:50 bus st. → Polomí; 15:55 Polomí → bus st.; 16:10 Čechy pod Kosířem, pošta → bus st.; 19:40 bus st. → Bohuslavice.

### 442 Raková u Konice – Pěnčín – Olomouc

Three to Olomouc, four back. Every 90 needs the same 2 buses as every 120.

- **442**, every 90: Raková u Konice → Olomouc, bus st., 76 min: 12:32 14:02 15:32 17:02 18:32
- **442**, every 90: Olomouc, bus st. → Raková u Konice, 76 min: 12:30 14:00 15:30 17:00 18:30
- Real trips 7. More than 15 minutes from a slot, or with no row: 15:00 Olomouc, bus st. → Raková u Konice; 16:10 Olomouc, Tržnice plocha → Raková u Konice; 16:30 Raková u Konice → Olomouc, bus st..

### 443 Konice – Jednov – Skřípov – Konice

Its three loops at the real minutes, one row each: they run in both directions, so no interval stands for them. 1 bus.

- **443**, every 480: Konice, bus st. → Konice, bus st., 55 min: 13:25
- **443**, every 480: Konice, bus st. → Konice, bus st., 60 min: 15:00
- **443**, every 480: Konice, bus st. → Konice, bus st., 45 min: 16:35
- Real trips 3. All within 15 minutes of a slot.

### 444 Konice – Skřípov – Horní Štěpánov

Two loops and the round to Horní Štěpánov at the real minutes, 1 bus. With 443 that is 2 buses for the real 2.

- **444**, every 480: Konice, bus st. → Konice, bus st., 55 min: 12:20
- **444**, every 480: Konice, bus st. → Konice, bus st., 70 min: 14:35
- **444**, every 480: Konice, bus st. → Horní Štěpánov, točna, 35 min: 16:35
- **444**, every 480: Horní Štěpánov, točna → Konice, bus st., 24 min: 17:46
- Real trips 4. All within 15 minutes of a slot.

### 445 Konice – Šubířov – Konice

The 444 of 13:45 to LINAPLAST waits there 10 minutes and the 14:05 of 445 leaves; at 15:05 the bus runs out to Šubířov and back. One bus carries all three, so they are one line, 444 + 445.

- **444 + 445**, every 480: Konice, bus st. → Skřípov, LINAPLAST, 10 min: 13:45
- **444 + 445**, every 480: Skřípov, LINAPLAST → Konice, bus st., 25 min: 14:05
- **444 + 445**, every 480: Konice, bus st. → Konice, bus st., 35 min: 15:05
- Real trips 3. All within 15 minutes of a slot.

### 446 Konice – Kladky – Vysoká

Two rounds; Vysoká and the three stops before it are on one of them. The bus back from Vysoká is typed so that it passes Kladky at the real 16:02.

- **446**, every 480: Konice, bus st. → Kladky, ZŠ, 30 min: 13:45
- **446**, every 480: Kladky, ZŠ → Konice, bus st., 24 min: 14:19
- **446**, every 480: Konice, bus st. → Vysoká, hasičská zbrojnice, 28 min: 14:50
- **446**, every 480: Vysoká, hasičská zbrojnice → Konice, bus st., 30 min: 15:55
- Real trips 6. More than 15 minutes from a slot, or with no row: 13:51 Kladky, ZŠ → Ludmírov, Na srdéčku; 15:18 Vysoká, hasičská zbrojnice → Kladky, ZŠ.

### 447 Konice – Hvozd – Ospělov

446 → 447 at Na srdéčku (14:03 / 14:03) is not joined: once a day. The 13:46 from Konice stands for the 14:03, the 16:05 for the 16:05 from Hvozd. 447 Březsko has a fourth slot for the 438 that runs on to Březsko (15:23).

- **447**, every 480: Konice, bus st. → Ludmírov, Ospělov, 30 min: 13:46 14:50 16:05
- **447**, every 480: Ludmírov, Ospělov → Konice, bus st., 27 min: 12:15 14:18 15:33
- **447 Březsko**, every 480: Konice, bus st. → Březsko, 10 min: 12:49 14:35 15:23 16:20
- **447 Březsko**, every 480: Březsko → Konice, bus st., 7 min: 13:00 14:46 15:34 16:31
- Real trips 14. More than 15 minutes from a slot, or with no row: 12:30 Konice, bus st. → Hvozd; 12:55 Hvozd → Konice, bus st..

### 448 Konice – Polomí – Budětsko – Konice

The loops have Nová Dědina, obchod. The trips to Raková, Polomí and Luká count with 301.

- **448**, every 480: Konice, bus st. → Konice, bus st., 23 min: 14:03
- **448**, every 480: Konice, bus st. → Konice, bus st., 27 min: 14:30
- Real trips 7. More than 15 minutes from a slot, or with no row: 12:13 Raková u Konice → Polomí; 12:22 Polomí → Raková u Konice; 12:40 Raková u Konice → Bohuslavice; 12:44 Bohuslavice → Konice, bus st.; 17:15 Konice, bus st. → Bohuslavice.

### 449 Ptení – Lipová

Read on Monday 14 Dec: three workdays of five.

- **449**, every 480: Ptení, ZŠ → Stínava, 7 min: 13:45
- **449**, every 480: Stínava → Ptení, ZŠ, 8 min: 13:53
- **449**, every 480: Ptení, ZŠ → Lipová, točna, 19 min: 14:03
- **449**, every 480: Lipová, točna → Ptení, ZŠ, 16 min: 14:23
- Real trips 4. All within 15 minutes of a slot.

### 935 Konice – Šubířov – Jevíčko – Velké Opatovice

- **935**, every 480: Konice, bus st. → Jevíčko, náměstí, 38 min: 11:40 13:30 16:30
- **935**, every 480: Jevíčko, náměstí → Konice, bus st., 38 min: 12:48 14:50 17:20
- Real trips 5. All within 15 minutes of a slot.

### 301 Kladky – Litovel – Konice

With 448: three out, three back on the road Konice – Bohuslavice. The real minutes need 3 buses; one bus every 120 gives four each way. Out by Konice, ZŠ as the 13:40. Hvozd is the start of the 12:50; 36 + 45 minutes still leave one bus. 301 → 304 at Luká (14:13 / 14:13) once a day: named, not joined. A second bus leaves Hvozd at 12:50, straight to Luká (12:55); it is left off.

- **301**, every 120: Konice, bus st. → Hvozd, 36 min: 12:12 14:12 16:12 18:12
- **301**, every 120: Hvozd → Konice, bus st., 45 min: 12:50 14:50 16:50 18:50
- Real trips 7. More than 15 minutes from a slot, or with no row: 12:35 Konice, bus st. → Hvozd; 13:40 Konice, bus st. → Luká, náměstí. Near a slot, but they end off the row: 14:24 Litovel, bus st. → Kladky, ZŠ.

### 931 Prostějov – Kojetín – Zlín

Four each way between Prostějov and Kojetín, one of them to Zlín and two from it (one of the two left Zlín at 11:30). Every 90 needs the same one bus as every 120 (40 + 37 minutes). The two trips of 771931 on this road (Prostějov 17:50, Kojetín about 15:05) are clear of ours. The 11:30 from Zlín stays out: two rounds Prostějov – Zlín take 492 of 480 minutes, so one bus cannot run both, and a second one would run one real trip and one empty one. With the pages of Kroměřížsko and Zlínsko the road Zlín – Kroměříž has more buses than really at every village (Zlín to Kroměříž 36 for 28, Holešov to Kroměříž 25 for 22); Kroměříž to Kojetín has 4 for 5.

- **931**, every 90: bus st. → Kojetín, rail. st., 40 min: 12:20 13:50 15:20 16:50 18:20 19:50
- **931**, every 90: Kojetín, rail. st. → bus st., 37 min: 13:02 14:32 16:02 17:32 19:02
- **931 Zlín**, every 480: bus st. → Zlín, bus st., 125 min: 14:15
- **931 Zlín**, every 480: Zlín, bus st. → bus st., 117 min: 17:15
- Real trips 7. More than 15 minutes from a slot, or with no row: 14:45 bus st. → Kojetín, rail. st.; 18:45 bus st. → Kojetín, rail. st.; 19:40 Kojetín, rail. st. → bus st..

### 932 Prostějov – Čelčice – Němčice n.Hanou – Dřínov

By Bedihošť four out and three back, by Výšovice three out and two back; two more start at Skalka, lázně and Čelčice, and Pivín has two rounds. Two lines every 120 give eight each way between Čelčice and Němčice for seven and six. 932 Skalka goes on to Unčice, the end of the real 16:20 (the 16:55 ends at Dřínov). Its way back leaves Unčice at 12:56 every 120 and not at 13:26: from Čelčice to Skalka it then keeps clear of 932 Pivín (mean wait 41 for the real 76, 54 before); from Němčice to Čelčice the wait is 34 for the real 41. Still 2 buses.

- **932**, every 120: bus st. → Němčice nad Hanou, nákupní středisko, 42 min: 13:58 15:58 17:58 19:58
- **932**, every 120: Němčice nad Hanou, nákupní středisko → bus st., 40 min: 12:42 14:42 16:42 18:42
- **932 Skalka**, every 120: bus st. → Pavlovice u Kojetína, Unčice, 61 min: 12:50 14:50 16:50 18:50
- **932 Skalka**, every 120: Pavlovice u Kojetína, Unčice → bus st., 58 min: 12:56 14:56 16:56 18:56
- **932 Pivín**, every 480: Skalka, lázně → Pivín, 26 min: 13:41 15:14
- **932 Pivín**, every 480: Pivín → Skalka, lázně, 16 min: 14:08 15:57
- Real trips 21. More than 15 minutes from a slot, or with no row: 12:14 bus st. → Němčice nad Hanou, nákupní středisko; 13:40 bus st. → Obědkovice, U křížku; 14:05 Vřesovice → bus st.; 14:07 Obědkovice, U křížku → bus st.; 15:40 Němčice nad Hanou, nákupní středisko → Čelčice, rail. st.; 16:20 bus st. → Pavlovice u Kojetína, Unčice. Near a slot, but they end off the row: 14:45 Němčice nad Hanou, nákupní středisko → Skalka, lázně; 16:05 bus st. → Tovačov, bus st..

### 933 Prostějov – Výšovice – Němčice n.Hanou – Dřínov

Every 90 with 2 buses. Out at 14:55, a real minute, which also keeps clear of 932 Skalka (14:50) and, at Dřínov, of the Zlínský half of 933 (its draft: Dřínov 12:36 and every 120); with 932 Skalka nine to ten departures each way at Dřínov for seven out and six back.

- **933**, every 90: bus st. → Pavlovice u Kojetína, Unčice, 75 min: 13:25 14:55 16:25 17:55 19:25
- **933**, every 90: Pavlovice u Kojetína, Unčice → bus st., 64 min: 12:10 13:40 15:10 16:40 18:10 19:40
- Real trips 14. More than 15 minutes from a slot, or with no row: 12:30 bus st. → Dřínov; 13:55 bus st. → Pavlovice u Kojetína, Unčice; 14:35 bus st. → Dřínov; 15:00 Němčice nad Hanou, nákupní středisko → Pavlovice u Kojetína; 16:05 Pavlovice u Kojetína, Unčice → Němčice nad Hanou, rail. st.; 19:05 bus st. → Pavlovice u Kojetína, Unčice.

### 934 Prostějov – Nezamyslice – Osíčany – Uhřice

Every 90 with 2 buses to Uhřice, the real end of the 15:45 and start of the 11:40; the same buses reach it. Back on the road of the 12:30, the one through Víceměřice and Jitřenka.

- **934**, every 90: bus st. → Uhřice, 79 min: 12:30 14:00 15:30 17:00 18:30
- **934**, every 90: Uhřice → bus st., 80 min: 12:21 13:51 15:21 16:51 18:21 19:51
- **934 Němčice**, every 480: Němčice nad Hanou, rail. st. → Nezamyslice, rail. st., 13 min: 16:30 17:35
- **934 Němčice**, every 480: Nezamyslice, rail. st. → Němčice nad Hanou, rail. st., 10 min: 14:51 16:44
- Real trips 20. More than 15 minutes from a slot, or with no row: 12:30 Nezamyslice, ZŠ → bus st.; 12:55 bus st. → Morkovice-Slížany, Morkovice, rail. st.; 13:38 bus st. → Vřesovice; 14:15 Morkovice-Slížany, Morkovice, rail. st. → Nezamyslice, rail. st.; 15:10 bus st. → Nezamyslice, rail. st.; 15:12 Morkovice-Slížany, Morkovice, náměstí → Nezamyslice, rail. st.; 15:45 Nezamyslice, rail. st. → Uhřice; 16:25 bus st. → Nezamyslice, rail. st.; 18:07 Koválovice-Osíčany, Osíčany, kaple → Nezamyslice, rail. st.; 18:40 Nezamyslice, rail. st. → Koválovice-Osíčany, Osíčany, kaple; 18:54 Koválovice-Osíčany, Osíčany, kaple → Nezamyslice, rail. st.. Near a slot, but they end off the row: 17:35 Němčice nad Hanou, rail. st. → Koválovice-Osíčany, Osíčany, kaple.

### MHD Prostějov 2

Out and back 18 minutes: every 40 closes with one bus.

- **MHD Prostějov 2**, every 40: bus st. → nemocnice, 18 min: 12:20 13:00 13:40 14:20 15:00 15:40 16:20 17:00 17:40 18:20 19:00 19:40
- **MHD Prostějov 2**, every 40: nemocnice → bus st., 18 min: 12:00 12:40 13:20 14:00 14:40 15:20 16:00 16:40 17:20 18:00 18:40 19:20
- Real trips 22. More than 15 minutes from a slot, or with no row: 14:40 bus st. → nemocnice; 18:40 bus st. → nemocnice.

### MHD Prostějov 4

Sixteen out, nineteen back: every 30 gave sixteen. Every 24 gives twenty with the same 2 buses (20 + 19 minutes and two turns of 48). With 61, 41, 7 and 16 the road Domamyslice – koupelky has 38 a way for the real 35, Drozdovice to the centre 26 for 25.

- **MHD Prostějov 4**, every 24: bus st. → Domamyslice, 20 min: 12:22 12:46 13:10 13:34 13:58 14:22 14:46 15:10 15:34 15:58 16:22 16:46 17:10 17:34 17:58 18:22 18:46 19:10 19:34 19:58
- **MHD Prostějov 4**, every 24: Domamyslice → bus st., 19 min: 12:00 12:24 12:48 13:12 13:36 14:00 14:24 14:48 15:12 15:36 16:00 16:24 16:48 17:12 17:36 18:00 18:24 18:48 19:12 19:36
- Real trips 35. All within 15 minutes of a slot.

### MHD Prostějov 5

17 each way between Čechůvky and the bus station, typed 16; 412 adds six on the Vrahovice road.

- **MHD Prostějov 5**, every 30: Čechůvky → nemocnice, 23 min: 12:13 12:43 13:13 13:43 14:13 14:43 15:13 15:43 16:13 16:43 17:13 17:43 18:13 18:43 19:13 19:43
- **MHD Prostějov 5**, every 30: nemocnice → Čechůvky, 23 min: 12:08 12:38 13:08 13:38 14:08 14:38 15:08 15:38 16:08 16:38 17:08 17:38 18:08 18:38 19:08 19:38
- Real trips 35. All within 15 minutes of a slot.

### MHD Prostějov 7

Every 240 is the shift pattern (13:18 / 17:21, 14:20 / 18:20) within 2 minutes.

- **MHD Prostějov 7**, every 240: Domamyslice → Průmyslová zóna B, 25 min: 13:20 17:20
- **MHD Prostějov 7**, every 240: Průmyslová zóna B → Domamyslice, 28 min: 14:20 18:20
- Real trips 4. All within 15 minutes of a slot.

### MHD Prostějov 9

Every 60 closes with one bus at the minutes of the shift trips (zone 14:40, 15:38, 15:41, 16:40; nemocnice 15:15, 16:15).

- **MHD Prostějov 9**, every 60: Průmyslová zóna B → nemocnice, 22 min: 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40
- **MHD Prostějov 9**, every 60: nemocnice → Průmyslová zóna B, 22 min: 12:15 13:15 14:15 15:15 16:15 17:15 18:15 19:15
- Real trips 19. More than 15 minutes from a slot, or with no row: 12:35 nemocnice → bus st.; 14:09 bus st. → nemocnice; 14:15 Průmyslová zóna B → nemocnice; 17:06 bus st. → nemocnice; 18:10 bus st. → nemocnice.

### MHD Prostějov 11

The 15:00 road back calls at Agrostav.

- **MHD Prostějov 11**, every 60: bus st. → Žešov, 16 min: 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30
- **MHD Prostějov 11**, every 60: Žešov → bus st., 17 min: 12:50 13:50 14:50 15:50 16:50 17:50 18:50 19:50
- Real trips 14. More than 15 minutes from a slot, or with no row: 17:12 bus st. → Žešov; 17:28 Žešov → bus st..

### MHD Prostějov 16

- **MHD Prostějov 16**, every 480: Domamyslice → Držovice, TESCO, 21 min: 12:15 13:22
- **MHD Prostějov 16**, every 480: Držovice, TESCO → Domamyslice, 21 min: 12:55 13:48
- Real trips 4. All within 15 minutes of a slot.

### MHD Prostějov 19

- **MHD Prostějov 19**, every 40: bus st. → Krasice, 16 min: 12:10 12:50 13:30 14:10 14:50 15:30 16:10 16:50 17:30 18:10 18:50 19:30
- **MHD Prostějov 19**, every 40: Krasice → bus st., 15 min: 12:30 13:10 13:50 14:30 15:10 15:50 16:30 17:10 17:50 18:30 19:10 19:50
- Real trips 22. More than 15 minutes from a slot, or with no row: 14:50 Krasice → bus st..

### MHD Prostějov 21

- **MHD Prostějov 21**, every 120: bus st. → nemocnice, 20 min: 12:10 14:10 16:10 18:10
- **MHD Prostějov 21**, every 120: nemocnice → bus st., 20 min: 13:40 15:40 17:40 19:40
- Real trips 7. More than 15 minutes from a slot, or with no row: 13:20 bus st. → nemocnice; 16:40 bus st. → nemocnice; 17:10 nemocnice → bus st..

### MHD Prostějov 32

32 OC: the two real rounds to the shopping centre, the second by Arkáda both ways, 1 bus. At 13:55 the hourly 32 leaves with it.

- **MHD Prostějov 32**, every 60: bus st. → nemocnice, 24 min: 12:55 13:55 14:55 15:55 16:55 17:55 18:55 19:55
- **MHD Prostějov 32**, every 60: nemocnice → bus st., 26 min: 12:25 13:25 14:25 15:25 16:25 17:25 18:25 19:25
- **MHD Prostějov 32 OC**, every 480: bus st. → Plumlovská OC, 23 min: 12:40
- **MHD Prostějov 32 OC**, every 480: Plumlovská OC → bus st., 23 min: 13:05
- **MHD Prostějov 32 OC**, every 480: bus st. → Plumlovská OC, 28 min: 13:55
- **MHD Prostějov 32 OC**, every 480: Plumlovská OC → bus st., 30 min: 14:25
- Real trips 17. More than 15 minutes from a slot, or with no row: 13:43 nemocnice → bus st.; 15:08 nemocnice → bus st.; 19:30 bus st. → nemocnice. Near a slot, but they end off the row: 13:55 bus st. → Plumlovská OC.

### MHD Prostějov 41

- **MHD Prostějov 41**, every 120: bus st. → Domamyslice, 15 min: 13:00 15:00 17:00 19:00
- **MHD Prostějov 41**, every 120: Domamyslice → bus st., 15 min: 12:43 14:43 16:43 18:43
- Real trips 8. More than 15 minutes from a slot, or with no row: 13:58 bus st. → Domamyslice; 14:20 Domamyslice → bus st.; 15:00 Domamyslice → bus st.; 15:35 bus st. → Domamyslice.

### MHD Prostějov 61

Ten from nemocnice to Domamyslice, eight back. Every 48 gives ten with the same 1 bus (20 + 22 minutes, turns of 4 and 2); every 60 gave eight. 48 is twice the 24 minutes of 4, so on the common road the two keep the same distance all day.

- **MHD Prostějov 61**, every 48: bus st. → Domamyslice, 20 min: 12:10 12:58 13:46 14:34 15:22 16:10 16:58 17:46 18:34 19:22
- **MHD Prostějov 61**, every 48: Domamyslice → bus st., 22 min: 12:34 13:22 14:10 14:58 15:46 16:34 17:22 18:10 18:58 19:46
- Real trips 19. More than 15 minutes from a slot, or with no row: 13:30 bus st. → Domamyslice; 13:52 Domamyslice → bus st.; 14:10 bus st. → Domamyslice; 14:30 nemocnice → Domamyslice; 14:40 Domamyslice → bus st..

### 780853 Konice – Ústí nad Orlicí – Vamberk – Žamberk – Hanušovice – Jeseník

From the export of 22 Dec (the one of 9 Dec has no timetable from 13 Dec), Monday to Thursday. The real ends are Konice and Hanušovice both ways.

- **780853**, every 480: Konice, bus st. → Hanušovice, rail. st., 210 min: 10:25
- **780853**, every 480: Hanušovice, rail. st. → Konice, bus st., 205 min: 17:00
- Real trips 1. All within 15 minutes of a slot.

## Checks

- Coverage: 503 stops served 13:00-19:00, 485 on a line here, 18 left with a reason: Olšany u Prostějova, sokolovna, Bystročice, Žerůvky, kaplička, Myslejovice, točna, Olomouc, Foerstrova, Laškov, Dvorek, Obědkovice, U křížku, Vrchoslavice, kostel, Mořice, křižovatka, Němčice nad Hanou, Novosady, Tištín, Trávník, Litovel, autobusové nádraží, Litovel, Palackého, Litovel, Nasobůrky, Alibona, Litovel, Chudobín, pošta, Litovel, Nová Ves, rozcestí, Litovel, Savín, rozcestí, Slavětín, restaurace, Luká, Ješov, rozcestí.
- `audit-step4.md`: Timed legs: 151; ok 83, EMPTY 62, MORE 0, FEWER 6; failing legs FIXABLE 63, IRREGULAR 5. EMPTY is the interval form: a slot with no real bus within 3 minutes; the exact lines pass. FEWER: rows whose other real trips belong to a second line or a shorter piece.
- `audit-passing.txt`: 18 lines EACH WAY, 11 ONE WAY. The check lists real trips more than 3 minutes from a slot, which an interval has by design; counted by departures no line is thinner both ways (`thin_both.py`: 448 between Bohuslavice and Polomí, 932 at Obědkovice, U křížku and 933 at Mořice, křižovatka, second stops, or roads another line runs: 301 with 441, 931, 933 itself), and `village_check.py` over the five sheets of the kraj names no village of this sheet.
- `audit-path.txt`: 8 slots whose real trip leaves the typed road: 404 11:25, 404 15:00, 409 16:20, 409 17:05, 430 Ohrozim 17:15, 961 Hamry 13:21, 447 12:15, 932 16:42; each is named on its card or in the coverage list.
- `audit-branch.txt`: 3 legs with a branch: trips that turn earlier or start on a side road (405 Hrubčice, 430 Žárovice, 431 Otinoves and others), named on the cards.
- `audit-trips.txt`: one real trip stands for two slots, the 32 at 13:55 (it goes to the shopping centre: 32 OC; the hourly 32 leaves at the same minute).
- Lines on two roads and loops, measured by hand at the stops they share (real and typed departures, mean wait in minutes 12:00-20:00): 409 Prostějov to Otaslavice 5 / 48 → 6 / 37, back 2 / 81 → 6 / 38; 437 with 436 Kostelec to Ptení 11 / 29 → 13 / 25, back 8 / 38 → 13 / 23; 443 with 444 Konice to Brodek 5 / 64 → 5 / 64, back 5 / 55 → 5 / 55; 404 with 405 Prostějov to Tovačov 6 / 39 → 9 / 33, back 7 / 39 → 8 / 35; 431 Prostějov to Drahany 3 / 73 → 6 / 43, back 3 / 68 → 7 / 39; 32 with 32 OC to nemocnice 8 / 31 → 10 / 28, back 9 / 30 → 10 / 26; 961 Prostějov to Plumlov 10 / 30 → 11 / 28, back 6 / 48 → 11 / 26. No wait is longer than really.
- `spacing_check.py` with Blanensko, Vyškovsko, Svitavsko, Kroměřížsko, Olomoucko, Přerovsko and Zábřežsko: MHD 5 and 32 leave the bus station for nemocnice together four times, as the real 16:53 / 16:55 and 17:53 / 17:55; and 957 with 756 of Vyškovsko from Pustiměř to Vyškov, where the wait is no longer than really.
- Every row has at most 8 times; the longest line has 72 stop entries.

## Count per part-village and direction

`registers/PLK/settle_check.py` over the five sheets of the kraj and Blanensko, Vyškovsko, Svitavsko and Kroměřížsko, kept to the settlements of this sheet and grouped by the real trip that has no typed partner (`authoring/settle.py`, `audit-settle.txt`): 425 short links, 434 missing calls. 320 of them come from 38 trips of this sheet; almost every one is a trip that runs once an afternoon on a road of its own or leaves before 12:00. A line for such a trip would take a bus for one round.

| Trip | Ends | Links | Places | Reason |
|---|---|---|---|---|
| 931/10 | 11:30 Zlín, aut.nádr. → Prostějov, aut.st. | 140 | Bedihošť, Bezměrov, Klenovice na Hané, Kojetín, Obědkovice, Polkovice, Pravčice, Prostějov, Třebětice, Uhřičice, Čehovice, Čelčice | Leaves Zlín at 11:30, named on card 931. Two rounds to Zlín take 492 of the 480 minutes, so it needs a second bus. 150 runs from Zlín to Kroměříž every half hour and 931 leaves Kojetín at 13:02; only Kroměříž – Kojetín has no bus near it. |
| 439/18 | 14:05 Olomouc, aut.nádr. → Konice, aut.st. | 24 | Budětsko - Zavadilka, Drahanovice - Střížov, Přemyslovice, Přemyslovice - Štarnov | The 14:05 from Olomouc, once a day by Střížov, Laškov and Přemyslovice to Konice. 439 and 439 Lutín serve both halves. |
| 439/19 | 13:13 Konice, aut.st. → Olomouc, aut.nádr. | 18 | Budětsko, Budětsko - Slavíkov, Drahanovice - Ludéřov, Drahanovice - Střížov, Hněvotín, Konice - Nová Dědina, Laškov, Laškov - Kandia, Lutín | The 13:13 from Konice, once a day by Laškov, Střížov and Lutín to Olomouc. Every place on it has 439, 439 Lutín or 442 to Olomouc. |
| 442/6 | 11:20 Olomouc, aut.nádr. → Raková u Konice | 14 | Drahanovice - Ludéřov, Drahanovice - Střížov, Pěnčín | Leaves before 12:00 and passes here just after; the slot that stands for it passes before 12:00, or there is one more after 20:00. |
| 932/27 | 16:05 Prostějov, aut.st. → Tovačov, aut.st. | 13 | Hrubčice, Hrubčice - Otonovice, Ivaň, Klenovice na Hané, Obědkovice, Tovačov, Čehovice, Čelčice | The 16:05 to Tovačov, once a day, by a road no other bus takes. 404 and 405 run between Prostějov, Hrubčice, Ivaň and Tovačov, 931 and 932 between Prostějov, Čelčice and Klenovice. |
| 440/7 | 11:40 Prostějov, aut.st. → Kladky, ZŠ | 9 | Budětsko, Budětsko - Slavíkov, Konice, Konice - Nová Dědina, Laškov - Kandia, Stařechovice - Služín | The 11:40 from Prostějov; the slot at 11:43 stands for it. Seven real buses pass, six are typed. |
| 434/9 | 12:15 Prostějov, aut.st. → Lipová, točna | 9 | Lipová, Lipová - Hrochov, Lipová - Seč, Plumlov, Ptení, Ptení - Holubice | The 12:15, once a day by Plumlov, Ohrozimská and Ptení to Lipová; the other four run by Holubice straight. Lipová and Ptení keep their buses to Prostějov. |
| 439/27 | 16:02 Čechy p.Kosířem, pošta → Olomouc, aut.nádr. | 8 | Drahanovice - Lhota p.Kosířem, Čechy p.Kosířem | The 16:02 from Čechy pod Kosířem, once a day by Drahanovice to Olomouc; the other buses to Olomouc run by Lutín (439 Lutín). |
| 405/5 | 11:55 Prostějov, aut.st. → Tovačov, aut.st. | 8 | Hrubčice, Ivaň, Klopotovice, Kralice na Hané, Tovačov | Hrubčice counts eight real buses with this one and the 16:05 of 932 to Tovačov, once a day on a road of its own; seven are typed, the 12:05 of 405 Bedihošť for this one. |
| 405/18 | 16:00 Oplocany, rest. → Prostějov, aut.st. | 7 | Biskupice, Ivaň, Klopotovice, Oplocany, Tovačov, Tovačov - Annín | Once a day back by Biskupice, named on card 405; Biskupice has 412 to Prostějov. |
| 442/8 | 15:00 Olomouc, aut.nádr. → Raková u Konice | 7 | Hačky | The 15:00 from Olomouc, the one bus of 442 by Hačky; Hačky has 441 to Prostějov and 301 to Konice. |
| 934/30 | 11:40 Uhřice → Němčice n.Hanou, nákup.stř. | 6 | Dřevnovice, Nezamyslice, Nezamyslice - Těšice, Němčice n.Hanou, Tištín | Leaves before 12:00 and passes here just after; the slot that stands for it passes before 12:00, or there is one more after 20:00. It is also the only trip that runs through from Uhřice to Němčice. |
| 785005/37 | 15:33 Prostějov, Čechůvky → Prostějov, nemocnice | 6 | Prostějov, Prostějov - Trpínky, Prostějov - Vrahovice, Prostějov - Čechůvky | Seventeen buses really, sixteen typed: every 30. Its next slot is ten minutes away. |
| 934/45 | 17:35 Němčice n.Hanou, žel.st. → Koválovice-Osíčany, Osíčany, kaple | 5 | Dřevnovice, Koválovice-Osíčany - Koválovice, Koválovice-Osíčany - Osíčany, Nezamyslice - Těšice, Tištín | The 17:35 from Němčice, once a day on to Tištín and Osíčany (named on the card). |
| 933/27 | 14:35 Prostějov, aut.st. → Dřínov | 4 | Dřínov, Mořice, Nezamyslice, Pavlovice u Kojetína | The 14:35, once a day by Nezamyslice and Mořice to Dřínov; 934 Němčice and 981 join Nezamyslice and Mořice. |
| 301/6 | 14:24 Litovel, aut.nádr. → Kladky, ZŠ | 4 | Kladky, Ludmírov - Dětkovice | The 14:24 from Litovel, a minute before a 304 on the same road (Olomoucko). |
| 933/20 | 15:12 Pavlovice u Kojetína → Prostějov, aut.st. | 4 | Nezamyslice, Němčice n.Hanou, Pavlovice u Kojetína, Pavlovice u Kojetína - Unčice | The 15:12 from Pavlovice, once a day by Nezamyslice to Prostějov; 934 Němčice joins Němčice and Nezamyslice. |
| 412/22 | 12:21 Olšany u Prostějova, u parku → Prostějov, aut.st. | 3 | Hrdibořice, Kralice na Hané | The 12:21 from Olšany, the one bus of 412 by Kralice, hřbitov; 403 serves that stop. |
| 434/10 | 11:40 Protivanov → Prostějov, aut.st. | 3 | Ohrozim | Leaves before 12:00 and passes here just after; the slot that stands for it passes before 12:00, or there is one more after 20:00. |
| 785005/58 | 15:25 Prostějov, nemocnice → Prostějov, Čechůvky | 3 | Prostějov, Prostějov - Trpínky, Prostějov - Vrahovice | As above; one of the short trips named on card 5 of the town. |
| 785005/76 | 16:26 Prostějov, aut.st. → Prostějov, Čechůvky | 3 | Prostějov - Čechůvky | The 16:26 from the bus station, one of the short trips named on the card. |
| 438/15 | 14:40 Prostějov, aut.st. → Konice, aut.st. | 2 | Březsko | The 14:40 runs on from Konice to Březsko, once a day; 447 Březsko carries that stretch (15:23) and 438 the rest. |
| 400/40 | 15:15 Lutín, Sigma → Prostějov, aut.st. | 2 | Držovice, Lutín | The 15:15 from Lutín, the other one. |
| 400/38 | 14:15 Lutín, Sigma → Prostějov, aut.st. | 2 | Držovice, Lutín | The 14:15 from Lutín, one of two short trips by Držovice, Arkáda; 412 joins Lutín and Prostějov, 402 Držovice and Prostějov. |
| 957/20 | 17:57 Vyškov, aut.nádr. → Prostějov, aut.st. | 2 | Hradčany-Kobeřice - Kobeřice | The 17:57 from Vyškov, one of two buses of 957 by Dobrochov and Kobeřice instead of Želeč; 409 serves Kobeřice three times. |
| 438/9 | 11:50 Prostějov, aut.st. → Konice, aut.st. | 2 | Konice - Nová Dědina | The 11:50 from Prostějov, the only 438 by Nová Dědina, passes there at 12:29; 440 serves it. |
| 400/29 | 15:05 Olšany u Prostějova, u parku → Olomouc, Tržnice plocha | 1 | Bystročice - Žerůvky | The 15:05 from Olšany, the one bus by Žerůvky, kaplička; 411 joins Žerůvky and Olomouc. |
| 400/74 | 15:07 Olšany u Prostějova, u parku → Prostějov, aut.st. | 1 | Držovice | The 15:07 from Olšany, a short trip by Držovice; 402 serves Držovice. |
| 444/9 | 11:35 Konice, aut.st. → Horní Štěpánov, točna | 1 | Horní Štěpánov - Pohora | Leaves Konice at 11:35; the 16:35 is typed. |
| 406/9 | 12:55 Otaslavice, pošta → Nezamyslice, ZŠ | 1 | Hradčany-Kobeřice - Kobeřice | The 12:55 from Otaslavice; all four 406 go by Kobeřice and four are typed. The fifth real bus from Brodek is the 17:57 of 957 from Vyškov, once a day. |
| 957/21 | 19:20 Prostějov, aut.st. → Vyškov, aut.nádr. | 1 | Hradčany-Kobeřice - Kobeřice | The 19:20 from Prostějov, the other one. |
| 440/15 | 15:00 Prostějov, aut.st. → Kladky, ZŠ | 1 | Konice | Six real buses leave Prostějov between 12:00 and 20:00 and one at 11:40; six slots pass, the last reaches Konice at 20:04. |
| 932/18 | 13:10 Němčice n.Hanou, nákup.stř. → Skalka, lázně | 1 | Obědkovice | The 13:10 from Němčice, once a day, turns off to Obědkovice; 931 serves it. |
| 433/10 | 19:55 Rozstání, Baldovec, točna → Protivanov | 1 | Rozstání - Baldovec | The 19:55 from Baldovec, once a day to Protivanov (named on cards 431 and 433). |
| 932/28 | 16:40 Němčice n.Hanou, nákup.stř. → Prostějov, aut.st. | 1 | Skalka | Runs into Skalka, lázně and out again on its way from Němčice to Prostějov. |
| 932/29 | 16:20 Prostějov, aut.st. → Pavlovice u Kojetína, Unčice | 1 | Skalka | The 16:20 from Prostějov. 932 Skalka runs every two hours, four times for the three real buses on this road; the short trips from Skalka itself make nine. |
| 932/26 | 15:57 Pivín → Čelčice, žel.st. | 1 | Skalka | Comes from Pivín, turns at Skalka, lázně and ends at Čelčice. |
| 932/38 | 14:05 Vřesovice → Prostějov, aut.st. | 1 | Vřesovice | The 14:05 from Vřesovice, once a day; 934 joins Vřesovice and Prostějov. |

Trips of other pages behind the rest: 231 (blanensko): 26 (Rozstání, Rozstání - Baldovec); 232 (blanensko): 21 (Bousín, Drahany); 961 (blanensko): 2 (Velenov, Vícov); 250 (kromerizsko): 20 (Pravčice, Třebětice); 931 (kromerizsko): 5 (Bezměrov, Polkovice, Uhřičice); 981 (kromerizsko): 1 (Mořice); 311 (olomoucko): 6 (Drahanovice, Slatinice); 371 (olomoucko): 8 (Hněvotín, Luběnice); 500 (olomoucko): 3 (Ivaň, Klopotovice, Tovačov); 403 (prerovsko): 12 (Biskupice, Hrdibořice, Ivaň, Klopotovice, Prostějov - Vrahovice, Tovačov); 501 (prerovsko): 5 (Kojetín, Oplocany, Polkovice, Tovačov - Annín, Uhřičice); 753 (vyskovsko): 4 (Dětkovice); 252 (zabrezsko): 1 (Bohuslavice).

Settlements with fewer calls in all: Bystročice - Žerůvky 13 → 12; Hradčany-Kobeřice - Kobeřice 12 → 11; Hrubčice 16 → 15; Ivaň 20 → 19; Nezamyslice 41 → 34; Skalka 13 → 12. Nezamyslice: really one bus ends there and the next begins, which counts twice; here they run through. Per road (real, typed): from Morkovice 5, 5, to Morkovice 5, 5, from Dobromilice 9, 9, to Dobromilice 7, 9; to and from Němčice see the table.

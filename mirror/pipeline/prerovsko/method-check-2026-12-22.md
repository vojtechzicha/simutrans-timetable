# Method check, Přerovsko, 22 Dec 2026

Timetable of Tue 15 Dec 2026 (JDF export of 11 Dec 2026). The draft of 12 Dec followed single buses through their afternoon; every line is redesigned as plain lines by the rules of 22 Dec 2026, two rows each, four where the real buses use two roads or two ends (BRIEF.md of the kraj). Real trips are those of 12:00–20:00.

## Summary

- 59 public lines, 53 with a card, 6 left out with a reason. Simutrans lines 78 → 74, rows 239 → 152, buses 106 → 84.
- Intervals: every 15: 1 → 1, every 30: 2 → 1, every 60: 3 → 14, every 80: 0 → 10, every 90: 2 → 9, every 120: 5 → 17, every 160: 0 → 1, every 240: 32 → 1, every 480: 33 → 20.
- simplify_check: LIMIT 0 (before 9), two lines change number (115 + 105 Dluhonice, MHD Hranice 4 + 3 CTP); STOPS: only the ones with a reason, and two stops spelled better. thin_both: three artefacts, below. village_check: no thin village. settle_check with the four other sheets of the kraj and Kroměřížsko: every row with a trip of this page has a reason, below.
- Bus counts follow a bus round the typed slots with the running time of a real trip and at least 2 minutes at every turn. scripts/slow_check.py holds the slowest real trip against the next slot; the few that would miss it are named below.
- Coverage: 489 afternoon stops, 480 on a typed line, 9 with a reason (config.json).

## How the form was chosen

- 4 or more real trips each way on the road, short ones counted in: the plain interval nearest to the real number and not below it, held against every village of the road in both directions, with all lines of the page together. Where a village needs the shorter one, the entry below names it (501, 503, 107, 108, 403, 510, 515, 534, 537, 539, MHD Hranice 3).
- 519, 531 and 532 are one step denser than the count, because the real buses keep that rhythm and the bus is the same; the longer interval is under To check. 106 follows the count, with every 30 under To check.
- 3 or fewer, school and shift trips: the real minutes, every 480. Exceptions, where the short trips or a folded line bring the road to 4 or more, or the exact form cannot be balanced: 108, 514, 517, 522, 535, 536, 943, 950, MHD Hranice 8.
- `scripts/oneway_check.py` holds every pair of neighbouring stops against the real trips in each direction on its own; what it still lists is below.

## Reader

- 535 trips 19, 22, 39, 40 and 537 trips 16, 21 run only in even weeks (time code 6); 15 Dec 2026 is in an odd week (51). The shared reader dropped the code and counted them; the local 02_timetable.py leaves them out. That code 5 means odd and 6 even weeks: the export cancels trips with code 5 on 31 Dec 2025 (week 1) and 31 Dec 2026 (week 53), and trips with code 6 on 31 Dec 2027 (week 52).
- MHD Hranice: the regular versions are read, not the detour with the same dates. 940: the detour version in Kojetín, valid to 30 June 2027.

## Busiest stretch of every line

Real and typed departures 12:00–20:00 there and back. Lines folded into the card are counted with it (111, 5, 13, 6, 7; 519 and 520; 535 and 536).

| Line | Simutrans lines | Stretch | Real | Typed | Buses draft → now |
|---|---|---|---|---|---|
| 925101 | 101 Kozlovice e60, 101 nemocnice e60 | Bayerova – U Tenisu | 15 / 16 | 16 / 16 | 3 → 2 |
| 925108 | 108 e80 | Bayerova – U Tenisu | 3 / 4 | 6 / 6 | 0 → 1 |
| 925102 | 102 e60, 102 strojírny e60 | u podjezdu – restaurace | 17 / 15 | 16 / 16 | 7 → 2 |
| 925103 | 103 e80, 103 Henčlov e80 | HZS – Jižní čtvrť | 10 / 10 | 12 / 12 | 4 → 2 |
| 925104 | 104 e30 | Bayerova – Palackého | 14 / 15 | 16 / 16 | 2 → 2 |
| 925105 | 105 e15, 115 + 105 Dluhonice e480 | Bayerova – Palackého | 26 / 26 | 38 / 38 | 4 → 4 |
| 925106 | 106 e80 | Kojetínská – autobusové nádraží | 6 / 6 | 6 / 6 | 1 → 1 |
| 925107 | 107 e60 | most – Borošín | 6 / 6 | 8 / 8 | 1 → 1 |
| 925112 | 112 e120 | Dvořákova – hřbitov | 2 / 2 | 4 / 4 | 0 → 1 |
| 926001 | MHD Hranice 1 e60 | Nová ulice – autobusová stanice | 7 / 9 | 8 / 8 | 1 → 1 |
| 926002 | MHD Hranice 2 e80 | Fuskova promenáda – Sady | 6 / 5 | 6 / 6 | 1 → 1 |
| 926003 | MHD Hranice 3 e60 | Předměstí – sídliště kapitána Jaroše | 6 / 5 | 8 / 8 | 1 → 1 |
| 926004 | MHD Hranice 4 e120, MHD Hranice 4 + 3 CTP e480 | Albert hypermarket – Nová ulice | 8 / 6 | 8 / 9 | 2 → 2 |
| 926008 | MHD Hranice 8 e120 | Jungmannova – domov seniorů | 7 / 6 | 8 / 8 | 1 → 1 |
| 403 | 403 e90 | Biskupice – Hrdibořice | 4 / 5 | 5 / 5 | 3 → 2 |
| 501 | 501 e60 | Lobodice, Prefa – Lobodice, náves | 14 / 14 | 16 / 16 | 2 → 2 |
| 502 | 502 e80 | Beňov, Prusy – Beňov, kostel | 5 / 6 | 6 / 6 | 1 → 1 |
| 503 | 503 e60 | Oprostovice, obchod – Oprostovice, restaurace | 6 / 7 | 8 / 8 | 2 → 2 |
| 510 | 510 e60 | Penčičky mlýn – Penčičky náves | 6 / 6 | 8 / 8 | 1 → 1 |
| 511 | 511 e160, 511 Krčmaň e480 | Rokytnice, Hliníky – Rokytnice, náves | 8 / 6 | 9 / 6 | 3 → 2 |
| 512 | 512 e480 | Brodek u Přerova, Masarykovo náměstí – Kokory, točna | 3 / 3 | 3 / 3 | 1 → 1 |
| 513 | 513 e80 | Nelešovice, náves – Čelechovice, náves | 6 / 6 | 6 / 6 | 1 → 1 |
| 514 | 514 e90 | Buk, hasičská nádrž – Prosenice, náves | 5 / 3 | 6 / 6 | 2 → 1 |
| 515 | 515 e90, 515 Kozlov e480 | Buk, hasičská nádrž – Prosenice, cukrovar | 5 / 6 | 7 / 8 | 2 → 2 |
| 516 | 516 e60 | Dolní Újezd, kostel – Veselíčko, Tupec, náves | 6 / 6 | 8 / 8 | 2 → 2 |
| 518 | 518 e90 | náves – nemocnice | 4 / 5 | 6 / 5 | 1 → 1 |
| 522 | 522 e120, 522 Lhota e80 | autobusová stanice – ČSAD | 7 / 7 | 10 / 10 | 4 → 2 |
| 523 | 523 e480 | Pavlovice u Přerova, hřbitov – Sušice, pomník | 3 / 3 | 3 / 3 | 1 → 1 |
| 941 | 941 e60 | Dřevohostice, cukrovar – Dřevohostice, náměstí | 8 / 8 | 8 / 8 | 2 → 2 |
| 942 | 942 e120, 942 Říkovice e480 | Dobrčice, restaurace – autobusové nádraží | 5 / 4 | 5 / 5 | 1 → 2 |
| 943 | 943 e240, 943 Turovice e480 | Blazice, mlýn – Blazice, rozcestí | 5 / 4 | 4 / 4 | 3 → 2 |
| 940 | 940 e480, 940 Vlkoš e90, 940 Stříbrnice e120, 940 Chropyně e480 | Bochoř, lázně – Věžky, rozcestí | 8 / 8 | 8 / 8 | 3 → 4 |
| 517 | 517 e120 | autobusová stanice – Osek nad Bečvou, točna | 4 / 3 | 4 / 4 | 2 → 1 |
| 519 | 519 e60, 519 Slavkov e480 | střed – škola | 3 / 4 | 3 / 11 | 2 → 2 |
| 520 | 520 e480, 520 Dolní Újezd e480 | autobusová stanice – železniční stanice | 8 / 9 | 16 / 16 | 1 → 2 |
| 521 | 521 e480 | Prefa – autoservis | 1 / 1 | 1 / 1 | 1 → 1 |
| 524 | 524 e480 | Husova – restaurace Moravská brána | 1 / 1 | 1 / 1 | 1 → 1 |
| 944 | 944 e80 | Dolní Nětčice, náves – Soběchleby, kostel | 6 / 6 | 6 / 6 | 2 → 2 |
| 531 | 531 e90 | hájenka – náves | 7 / 7 | 11 / 10 | 1 → 1 |
| 532 | 532 e90 | Hrabůvka, rozcestí Velká – Radíkov, Kunzov | 4 / 4 | 5 / 5 | 1 → 1 |
| 533 | 533 Boškov e120, 533 Luboměř e120 | rozcestí – Olšovec, škola | 5 / 4 | 8 / 8 | 2 → 2 |
| 534 | 534 e60 | Oseva – rozcestí | 5 / 4 | 8 / 8 | 1 → 1 |
| 535 | 535 e120, 535 Nejdek e120 | Slávie – autobusová stanice | 9 / 9 | 12 / 12 | 5 → 2 |
| 536 | 536 e120, 536 Skalička e480 | Černotín, Hluzov, dolní konec – Černotín, Hluzov, požární zbrojnice | 5 / 5 | 10 / 10 | 3 → 2 |
| 537 | 537 e80 | Rouské, náves – Všechovice | 6 / 4 | 6 / 6 | 3 → 1 |
| 538 | 538 e90 | autobusová stanice – pošta | 4 / 5 | 5 / 5 | 1 → 1 |
| 539 | 539 e120, 539 Býškovice e120 | Slávie – autobusová stanice | 6 / 6 | 8 / 8 | 4 → 2 |
| 928 | 928 e120, 928 Luboměř e120 | Olšovec, lom – Olšovec, rozcestí | 6 / 7 | 8 / 8 | 4 → 2 |
| 929 | 929 e480, 929 Polom e480 | Bělotín, horní konec – Bělotín, rozcestí Nejdek | 2 / 2 | 4 / 4 | 1 → 2 |
| 949 | 949 e90 | Pod farou – pošta | 4 / 6 | 5 / 5 | 4 → 1 |
| 950 | 950 e120 | Pod farou – Šromotovo náměstí | 4 / 4 | 4 / 4 | 2 → 1 |
| 920930 | 930 Opava e480, 930 Hranice e480 | náměstí – restaurace | 4 / 3 | 4 / 4 | 2 → 3 |

## What the checks still list

- thin_both 520 (Dolní Újezd ⇄ Lipník): the trips of 520 there are on 519, every hour. 535 (Poruba ⇄ the crossroads): 536 calls at Poruba and goes straight to the square. 928 (Střítež, the crossroads ⇄ the school): a detour of two trips into the village, which 534 serves every hour.
- oneway_check, two or more buses short in one direction: Hranice, Nová ulice (16 and 17 of 19: the short hops of the two lines 7); also under To check; Komenského → Hřbitovní (6 of 8, line 7; MHD Hranice 8 joins both with the home more often than in reality); Osecká-škola → Lipník bus station (5 of 7: a one-stop school trip and a 520); sokolovna → most Míru in Přerov (0 of 4: 106 takes the road by Palackého of its other real trips). The rest are pairs of stops only a variant joins, where each stop has its bus: Trnávka (345); Čechův kříž; Milotice – Teplice direct; Střítež – Olšovec; Šišma – Pavlovice, hřbitov.
- slow_check: 501 out (the real 14:30, 63 minutes, reaches Kojetín in the minute of the next slot), 515 (the 14:50 out and the 16:05 back; the 63 minutes are the Kozlov bus with its stand), 943 (listed on the row of the 14:50 only; the 13:40 of 63 minutes has a row of its own), 949 (45 out and 50 back: a round of 90 in 90, a second bus would be needed), 522 (62 minutes are the road by the turning loop, which 522 Lhota runs), 102 strojírny (the 14:15 back goes by Lipnická and stands 6 minutes at the bus station), 533 Luboměř (the 12:35 stands 12 minutes at Potštát; without it 3 minutes are left). One real trip each; the others fit. MHD Hranice 4 (26 by Struhlovsko), 512, 940 Chropyně and 930 Hranice are listed for a trip of another road or row, with more than an hour to spare.
- double_check: five slots in eight hours, in Přerov against 104 and the quarter-hourly 105, in Hranice MHD Hranice 1 with 539 Býškovice at 15:23 and 19:23. spacing_check with Olomoucko, Prostějovsko, Zábřežsko, Kroměřížsko, Valašsko, Novojičínsko and Opavsko (their files of the evening of 22 Dec): no pair to move. Against the final Kroměřížsko lines of 940, 941, 942 and 950 no slot of ours leaves within 2 minutes of theirs on a common road.
- path_check: 106 14:12 and 518 14:50 are slots whose real trip takes another road, as the cards say; the real 17:10 of 522 also calls at the turning loop in Týn, which 522 Lhota serves here. branch_check: 511 (the Krčmaň trips pass Císařov), 522 Lhota (longer trips pass Týn), 533 Luboměř (the 14:35 goes on to Boškov).
- step4 and passing_check count exact hits, so they flag the interval rows as a matter of course: bent minutes are the form chosen here. audit-typed.txt gives for each row how many real trips lie within 3, 10 and 20 minutes.
- audit-typed.txt, minutes on the every-480 rows with no real trip in the same minute: 523 (the bus starts at Prusinky, 5 minutes before the cemetery), 943 Turovice (the round 12:05 / 12:55 turns at Dřevohostice), 519 Slavkov (starts at konečná, 5 minutes before osada; back 2 minutes later for the turn), 940 Chropyně (14:23 for 14:22 to the square), 536 Skalička (the way back runs 4 minutes past Ústí), 929 Polom and 930 Hranice (above).

## Settlements and directions (settle_check)

registers/PLK/settle_check.py --min 1 over olomoucko, prostejovsko, prerovsko, sumpersko-jesenicko, zabrezsko and kromerizsko (all rows in audit-settle.txt): every settlement, hub and direction with fewer typed than real buses in which a trip of this page is counted, with the reason. Where a neighbour only adds to the count, the neighbour is named.

Fewer calls than in reality, both directions together: Hustopeče n.Bečvou 18 → 16: four of them are five-minute rides between the square and Poruba or Vysoká (12:10, 12:50, 12:55, 16:55); Ivaň 20 → 19: the 16:10 of 403; Jezernice 20 → 19: the 15:30 from Dolní Újezd, the other way round, and the 11:50 of 345 from Hranice; a slot of 930 at 12:00 counts one more; Kojetín - Kovalovice 7 → 6: the 11:55 from Kojetín; Kokory 29 → 28: the 11:50 of 351 from Olomouc; Krčmaň 23 → 22: the 11:50 of 351 from Olomouc; Majetín 21 → 20: the 11:50 of 351 from Olomouc and the 11:30 of 511 from Přerov; Radkova Lhota 9 → 8: the 19:00, whose way back is after 20:00; Radkova Lhota - Lhotsko 9 → 8: the 19:00, whose way back is after 20:00; Radkovy 9 → 8: the 19:00, whose way back is after 20:00.

- Biskupice: to Tovačov 2 → 1; to Klopotovice 2 → 1. The 16:10 of 403 has no slot of its own; 404, 404 Biskupice and 405 (Prostějovsko) go the same way to Tovačov.
- Blazice: to Všechovice 5 → 4; to Býškovice 5 → 4; from Dřevohostice 5 → 4. The way back of the 19:00 from Dřevohostice is after 20:00 (20:30): five out, four back.
- Brodek u Přerova: from Olomouc 8 → 7; from Velký Týnec - Vsisko 8 → 7. 351 (Olomoucko): the 11:50 from Olomouc, still on the road at 12:00.
- Býškovice: from Všechovice 5 → 4. One trip from Hranice goes by Všechovice (12:40); the others come straight from Opatovice.
- Býškovice: from Dřevohostice 5 → 4. The way back of the 19:00 from Dřevohostice is after 20:00 (20:30): five out, four back.
- Bělotín: to Přerov - aut.nádr. 2 → 1; to Lipník n.Bečvou 2 → 1; to Přerov 2 → 1; to Přerov - Kozlovice 2 → 1; to Hranice - Drahotuše 2 → 1. The 10:50 from Opava is in Bělotín at 12:00, just over the edge; its ride from Hranice on is typed.
- Dobrčice: to Holešov - Količín 2 → 0. Two of the four buses to Holešov (771942, Zlínský kraj) go by Količín; Kroměřížsko types them on the road of the other two.
- Dřevohostice: to Všechovice 5 → 4; to Býškovice 5 → 4. The way back of the 19:00 from Dřevohostice is after 20:00 (20:30): five out, four back.
- Grymov: to Lipník n.Bečvou 1 → 0. One trip goes by Grymov, Prosenice and Osek (13:45).
- Grymov: from Lipník n.Bečvou 1 → 0. One trip goes by Osek, Prosenice and Grymov (14:50).
- Holešov: from Holešov - Količín 33 → 32. 250 (Kroměřížsko) has fewer slots there than real buses; our 942 does not run there.
- Holešov - Količín: from Přerov - aut.nádr. 2 → 0; from Přerov 2 → 0. Two of the four buses to Holešov (771942, Zlínský kraj) go by Količín; Kroměřížsko types them on the road of the other two.
- Holešov - Količín: to Holešov 33 → 32. 250 (Kroměřížsko) has fewer slots there than real buses; our 942 does not run there.
- Horní Moštěnice: to Holešov - Količín 2 → 0. Two of the four buses to Holešov (771942, Zlínský kraj) go by Količín; Kroměřížsko types them on the road of the other two.
- Horní Újezd: to Býškovice 5 → 4. One trip from Hranice goes by Všechovice (12:40); the others come straight from Opatovice.
- Horní Újezd: from Dřevohostice 5 → 4. The way back of the 19:00 from Dřevohostice is after 20:00 (20:30): five out, four back.
- Horní Újezd - Drholec: to Býškovice 5 → 4. One trip from Hranice goes by Všechovice (12:40); the others come straight from Opatovice.
- Horní Újezd - Drholec: from Dřevohostice 5 → 4. The way back of the 19:00 from Dřevohostice is after 20:00 (20:30): five out, four back.
- Hrabůvka: to Hranice - Velká 1 → 0. One trip goes straight by Velká (14:18).
- Hranice - Drahotuše: to Hranice - Nová ul. 1 → 0. One trip, the 13:28 from Slavíč as line 13, comes back by the hospital and Nová ulice; line 3 has its slot, by pošta.
- Hranice - Nová ul.: from Hranice - Drahotuše 1 → 0. One trip, the 13:28 from Slavíč as line 13, comes back by the hospital and Nová ulice; line 3 has its slot, by pošta.
- Hranice - Schäfer: to Teplice n.Bečvou 1 → 0. One trip of line 2 starts at Schäfer (15:06); line 3 runs from there to the bus station every hour.
- Hranice - Slavíč: to Lipník n.Bečvou 8 → 7. 345 (Olomoucko): the 11:50 from Hranice, still on the road at 12:00.
- Hranice - Slavíč: to Hranice - Nová ul. 1 → 0. One trip, the 13:28 from Slavíč as line 13, comes back by the hospital and Nová ulice; line 3 has its slot, by pošta.
- Hranice - Valšovice: to Hranice - Velká 1 → 0. One trip starts at Valšovice (13:06).
- Hrdibořice: to Tovačov 1 → 0; to Klopotovice 1 → 0. Only the 16:10 of 403 goes from there to Tovačov: one trip, no slot of its own.
- Ivaň: from Prostějov 9 → 8; to Tovačov 10 → 9. The 16:10 of 403 has no slot of its own; 404, 404 Biskupice and 405 (Prostějovsko) go the same way to Tovačov. One trip of 932 (Prostějovsko) goes by Ivaň to Tovačov (there at 16:40); it has no slot on that page.
- Ivaň: from Prostějov - Vrahovice 1 → 0. Only the 16:10 of 403 comes from there: one trip, no slot of its own.
- Jezernice: from Hranice 8 → 7; to Dolní Újezd 5 → 4. 345 (Olomoucko): the 11:50 from Hranice, still on the road at 12:00.
- Jezernice: from Dolní Újezd 3 → 2. One trip runs the ring the other way round (15:30 from Dolní Újezd).
- Jezernice: to Lipník n.Bečvou 14 → 12. 345 (Olomoucko): the 11:50 from Hranice, still on the road at 12:00. One trip runs the ring the other way round (15:30 from Dolní Újezd).
- Klopotovice: to Tovačov 18 → 17. 500 (Olomoucko): ten real buses, nine typed. The 16:10 of 403 has no slot of its own; 404, 404 Biskupice and 405 (Prostějovsko) go the same way to Tovačov.
- Klopotovice: from Prostějov - Vrahovice 1 → 0. Only the 16:10 of 403 comes from there: one trip, no slot of its own.
- Kojetín: to Tovačov 10 → 9. Three buses end in Tovačov one way only (14:00, 15:25, 18:36): nine out, six back.
- Kojetín - Kovalovice: from Kojetín 7 → 6. The 11:55 from Kojetín, still on the road at 12:00.
- Kojetín - Popůvky: from Kojetín 7 → 6. The 11:55 from Kojetín, still on the road at 12:00.
- Kokory: from Olomouc 9 → 8; from Velký Týnec - Vsisko 8 → 7; from Brodek u Přerova 8 → 7. 351 (Olomoucko): the 11:50 from Olomouc, still on the road at 12:00.
- Kokory: to Tršice 1 → 0. The last bus out goes on to Tršice (18:45).
- Kokory: from Tršice 1 → 0. The last bus back comes from Lipňany by Tršice (19:15).
- Kozlov: from Přerov - aut.nádr. 3 → 2; from Přerov 3 → 2; from Prosenice 3 → 2; from Přerov - Kozlovice 3 → 2. The 11:35 from Přerov, still on the road at 12:00.
- Kozlov - Slavkov: from Dolní Újezd 1 → 0. The 12:05 serves Dolní Újezd and Slavkov on one trip.
- Kralice na Hané: to Tovačov 7 → 6; to Klopotovice 7 → 6. The 16:10 of 403 has no slot of its own; 404, 404 Biskupice and 405 (Prostějovsko) go the same way to Tovačov.
- Krčmaň: from Olomouc 9 → 8; from Velký Týnec - Vsisko 8 → 7; to Brodek u Přerova 11 → 10. 351 (Olomoucko): the 11:50 from Olomouc, still on the road at 12:00.
- Krčmaň: from Přerov 7 → 6. The 11:30 from Přerov, still on the road at 12:00.
- Křenovice: from Kojetín 7 → 6. The 11:55 from Kojetín, still on the road at 12:00.
- Lhota: from Přerov - aut.nádr. 5 → 4; from Přerov 5 → 4; from Přerov - Kozlovice 5 → 4. The 11:30 from Přerov, still on the road at 12:00.
- Lhotka: from Tršice 1 → 0. The last bus back comes from Lipňany by Tršice (19:15).
- Lipník n.Bečvou: from Hranice 8 → 7. 345 (Olomoucko): the 11:50 from Hranice, still on the road at 12:00.
- Lipník n.Bečvou: to Prosenice 1 → 0. One trip goes by Osek, Prosenice and Grymov (14:50).
- Lipník n.Bečvou: from Prosenice 1 → 0. One trip goes by Grymov, Prosenice and Osek (13:45).
- Lipník n.Bečvou - Podhoří: from Dolní Újezd 1 → 0; to Lipník n.Bečvou 7 → 6. One trip runs the ring the other way round (15:30 from Dolní Újezd).
- Lipník n.Bečvou - Trnávka: to Dolní Újezd 9 → 8; from Lipník n.Bečvou 10 → 8. Three trips of 520 go by Trnávka (14:12, 14:18, 16:33); 519 has their slots, by Loučka, and 345 (Olomoucko) stops at Trnávka all afternoon.
- Majetín: from Olomouc 8 → 7; from Velký Týnec - Vsisko 8 → 7; to Brodek u Přerova 11 → 10. 351 (Olomoucko): the 11:50 from Olomouc, still on the road at 12:00.
- Majetín: from Přerov - aut.nádr. 7 → 6; from Přerov 7 → 6. The 11:30 from Přerov, still on the road at 12:00.
- Malhotice: to Býškovice 1 → 0. One trip from Hranice goes by Všechovice (12:40); the others come straight from Opatovice.
- Nahošovice: from Přerov - aut.nádr. 17 → 16; from Přerov 17 → 16; from Domaželice 17 → 16; to Dřevohostice 17 → 16. Two buses leave Přerov at 13:40 and 13:45, here one.
- Nelešovice: from Tršice 1 → 0. The last bus back comes from Lipňany by Tršice (19:15).
- Oldřichov: from Hranice 1 → 0; from Hranice - Drahotuše 1 → 0. The 10:50 from Opava is the only trip that calls there.
- Olomouc: to Velký Týnec - Vsisko 18 → 17. 346 (Olomoucko): nine real buses, eight typed with 364 + 346.
- Opatovice: to Soběchleby 1 → 0. One trip goes by Opatovice (14:45).
- Oplocany: from Kojetín 10 → 9. Three buses end in Tovačov one way only (14:00, 15:25, 18:36): nine out, six back.
- Podolí: to Soběchleby 1 → 0. One trip goes out by Podolí (17:15).
- Podolí: from Soběchleby 1 → 0. One trip comes back by Podolí (16:00).
- Polkovice: to Tovačov 10 → 9. Three buses end in Tovačov one way only (14:00, 15:25, 18:36): nine out, six back.
- Prosenice: to Lipník n.Bečvou 1 → 0. One trip goes by Grymov, Prosenice and Osek (13:45).
- Prosenice: from Lipník n.Bečvou 1 → 0. One trip goes by Osek, Prosenice and Grymov (14:50).
- Prostějov - Vrahovice: to Tovačov 1 → 0; to Klopotovice 1 → 0. Only the 16:10 of 403 goes from there to Tovačov: one trip, no slot of its own.
- Přerov: to Holešov - Količín 2 → 0. Two of the four buses to Holešov (771942, Zlínský kraj) go by Količín; Kroměřížsko types them on the road of the other two.
- Přerov - Dluhonice: from Přerov - aut.nádr. 10 → 9; from Přerov 10 → 9; from Přerov - Kopaniny 1 → 0; from Přerov - Kozlovice 1 → 0. Evening line 11 has one trip each way before 20:00 (19:18 and 19:35); the stops are on 101, 104, 105, 510 and 511.
- Přerov - Kopaniny: to Přerov - Předmostí 1 → 0; from Přerov - Předmostí 1 → 0; to Přerov - Kozlovice 1 → 0; from Přerov - Kozlovice 1 → 0. Evening line 11 has one trip each way before 20:00 (19:18 and 19:35); the stops are on 101, 104, 105, 510 and 511.
- Přerov - Kozlovice: to Přerov - Kopaniny 1 → 0. Evening line 11 has one trip each way before 20:00 (19:18 and 19:35); the stops are on 101, 104, 105, 510 and 511.
- Přerov - Předmostí: to Přerov - Kopaniny 1 → 0; from Přerov - Kopaniny 1 → 0. Evening line 11 has one trip each way before 20:00 (19:18 and 19:35); the stops are on 101, 104, 105, 510 and 511.
- Přerov - aut.nádr.: from Olomouc 8 → 7; from Velký Týnec - Vsisko 4 → 3. The 11:10 from Olomouc, still on the road at 12:00.
- Přerov - aut.nádr.: to Holešov - Količín 2 → 0. Two of the four buses to Holešov (771942, Zlínský kraj) go by Količín; Kroměřížsko types them on the road of the other two.
- Přerov - Žeravice: to Tršice 1 → 0. The last bus out goes on to Tršice (18:45).
- Přerov - Žeravice: from Tršice 1 → 0. The last bus back comes from Lipňany by Tršice (19:15).
- Přestavlky: to Holešov - Količín 2 → 0. Two of the four buses to Holešov (771942, Zlínský kraj) go by Količín; Kroměřížsko types them on the road of the other two.
- Radkova Lhota: to Všechovice 5 → 4; to Býškovice 5 → 4; from Dřevohostice 5 → 4. The way back of the 19:00 from Dřevohostice is after 20:00 (20:30): five out, four back.
- Radkova Lhota - Lhotsko: to Všechovice 5 → 4; to Býškovice 5 → 4; from Dřevohostice 5 → 4. The way back of the 19:00 from Dřevohostice is after 20:00 (20:30): five out, four back.
- Radkovy: to Všechovice 5 → 4; to Býškovice 5 → 4; from Dřevohostice 5 → 4. The way back of the 19:00 from Dřevohostice is after 20:00 (20:30): five out, four back.
- Radslavice: from Soběchleby 1 → 0; to Želatovice 1 → 0. One trip comes back by Sušice and Radslavice (18:15).
- Radvanice: from Velký Újezd 1 → 0; to Přerov - Kozlovice 1 → 0. One trip comes back by Radvanice (16:05).
- Radvanice: from Přerov - Kozlovice 1 → 0. One trip goes only to Buk, by Radvanice (14:35).
- Radíkov: to Hranice - Velká 1 → 0. One trip goes straight by Velká (14:18).
- Radíkov - Kunzov: to Hranice - Velká 1 → 0. One trip goes straight by Velká (14:18).
- Rymice: to Holešov - Količín 9 → 8. 250 (Kroměřížsko) has fewer slots there than real buses; our 942 does not run there.
- Sobíšky: to Velký Újezd 1 → 0; from Přerov - Kozlovice 1 → 0. One trip goes on from there to Velký Újezd (18:40).
- Stará Ves: to Holešov - Količín 2 → 0. Two of the four buses to Holešov (771942, Zlínský kraj) go by Količín; Kroměřížsko types them on the road of the other two.
- Stříbrnice: from Kojetín 7 → 6. The 11:55 from Kojetín, still on the road at 12:00.
- Sušice: from Soběchleby 1 → 0; to Želatovice 1 → 0. One trip comes back by Sušice and Radslavice (18:15).
- Tovačov: from Prostějov 9 → 8. The 16:10 of 403 has no slot of its own; 404, 404 Biskupice and 405 (Prostějovsko) go the same way to Tovačov. One trip of 932 (Prostějovsko) goes by Ivaň to Tovačov (there at 16:40); it has no slot on that page.
- Tovačov: from Klopotovice 18 → 17. 500 (Olomoucko): ten real buses, nine typed. The 16:10 of 403 has no slot of its own; 404, 404 Biskupice and 405 (Prostějovsko) go the same way to Tovačov.
- Tovačov: from Prostějov - Vrahovice 1 → 0. Only the 16:10 of 403 comes from there: one trip, no slot of its own.
- Tovačov - Annín: from Kojetín 10 → 9. Three buses end in Tovačov one way only (14:00, 15:25, 18:36): nine out, six back.
- Tršice - Lipňany: to Tršice 9 → 8. The last bus back starts there (19:15).
- Tršice - Lipňany: from Tršice 10 → 8. 346 (Olomoucko): nine real buses, eight typed with 364 + 346. The last bus goes on to Lipňany (18:40).
- Týn n.Bečvou: from Přerov - aut.nádr. 5 → 4; from Přerov 5 → 4; from Přerov - Kozlovice 5 → 4. The 11:30 from Přerov, still on the road at 12:00.
- Týn n.Bečvou: to Soběchleby 1 → 0. One trip goes out by Týn (14:10).
- Týn n.Bečvou: from Soběchleby 1 → 0. One trip comes back by Týn (15:02).
- Uhřičice: to Tovačov 10 → 9. Three buses end in Tovačov one way only (14:00, 15:25, 18:36): nine out, six back.
- Velký Týnec: from Olomouc 19 → 18; from Velký Týnec - Vsisko 18 → 17. 351 (Olomoucko): the 11:50 from Olomouc, still on the road at 12:00. 346 (Olomoucko): nine real buses, eight typed with 364 + 346.
- Velký Týnec - Vsisko: from Olomouc 19 → 17; to Velký Týnec 18 → 17. 351 (Olomoucko): the 11:50 from Olomouc, still on the road at 12:00. 346 (Olomoucko): nine real buses, eight typed with 364 + 346.
- Velký Týnec - Vsisko: to Brodek u Přerova 8 → 7. 351 (Olomoucko): the 11:50 from Olomouc, still on the road at 12:00.
- Vítonice: from Dřevohostice 5 → 4. The way back of the 19:00 from Dřevohostice is after 20:00 (20:30): five out, four back.
- Všechovice: to Býškovice 5 → 4. One trip from Hranice goes by Všechovice (12:40); the others come straight from Opatovice.
- Všechovice: from Dřevohostice 5 → 4. The way back of the 19:00 from Dřevohostice is after 20:00 (20:30): five out, four back.
- Všechovice - Přílesí: to Býškovice 5 → 4. One trip from Hranice goes by Všechovice (12:40); the others come straight from Opatovice.
- Všechovice - Přílesí: from Dřevohostice 5 → 4. The way back of the 19:00 from Dřevohostice is after 20:00 (20:30): five out, four back.
- Zábeštní Lhota: to Velký Újezd 1 → 0; from Přerov - Kozlovice 1 → 0. One trip goes on from there to Velký Újezd (18:40).
- Čelechovice: to Tršice 1 → 0. The last bus out goes on to Tršice (18:45).
- Čelechovice: from Tršice 1 → 0. The last bus back comes from Lipňany by Tršice (19:15).
- Žákovice: to Všechovice 5 → 4; to Býškovice 5 → 4; from Dřevohostice 5 → 4. The way back of the 19:00 from Dřevohostice is after 20:00 (20:30): five out, four back.

## One bus over two lines

- Kept: 15 → 5 at Dluhonice (three times an afternoon, 5 minutes, nobody else there); 4 → 3 to the CTP gates (one shift trip whose second half has no other town bus). 2 → 5 at Lhotka is one line now, line 2.
- Not joined: 1 ⇄ 8 (see 925101); 517 → 520 and 520 → 517 at Lipník (14:00 → 14:05, 15:55 → 15:57, 14:25 → 14:50; a bus station where 345, 518 and 522 arrive too); 102 → 112 (the evening form of the same buses).
- Across pages, named on the card here in one sentence and typed nowhere extra: 346 → 510 at Tršice (12:45 → 12:45, 14:05 → 14:05, both ARRIVA), 345 → 518 at Lipník (16:00 → 16:00, 18:10 → 18:10, both ARRIVA), 500 → 501 at Tovačov (16:15 → 16:15, both VOJTILA).

## Line by line

### 925101

Two ends past the hospital, each every 60: Kozlovice 6 / 6 real from and to Předmostí, the gate 7 / 9, and half an hour apart on the common road. One of them every 30 with a branch would give Kozlovice twice the real number. The Kozlovice row leaves 2 minutes early (:32 for :34), which gives the bus its turn in Předmostí; the real one has 0 minutes. A joint line of 1 and 8 (the real buses change between them at the gate and in Předmostí about seven times an afternoon) was tried on paper: with 2 buses the 1 and the 8 leave within 9 minutes of each other every hour, spread out it needs 3; so they stay apart and the card of 8 names the change.

- Draft: 101 Kozlovice (every 60, 2 rows, 1 b), 101 + 108 nemocnice (every 240, 6 rows, 1 b), 108 + 101 nemocnice (every 240, 4 rows, 1 b).
- **101 Kozlovice**, every 60, 1 bus: škola → točna 12:00 13:00 14:00 15:00 16:00 17:00 18:00 19:00 (29 min, typed 59); točna → škola 12:32 13:32 14:32 15:32 16:32 17:32 18:32 19:32 (26 min, typed 31).
- **101 nemocnice**, every 60, 1 bus: škola → nemocnice brána 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30 (26 min, typed 29); nemocnice brána → škola 12:58 13:58 14:58 15:58 16:58 17:58 18:58 19:58 (25 min, typed 57).
- Real trips 12:00–20:00: 31; within 3 minutes of a slot 16, within 10 25; further: 13:45 škola → nemocnice brána (15 min); 14:13 nemocnice brána → škola (15 min); 14:45 škola → točna (15 min); 15:19 točna → škola (13 min); 15:45 škola → točna (15 min); 16:12 nemocnice brána → autobusové nádraží (14 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 5 buses.

### 925108

Three real trips out and four back, but the gate has 14 real departures with line 1 (10 + 4): every 80 (6) with the 8 of 101 nemocnice gives 14; every 120 would give 12. The same one bus.

- **108**, every 80, 1 bus: škola → nemocnice brána 12:50 14:10 15:30 16:50 18:10 19:30 (22 min, typed 69); nemocnice brána → škola 12:03 13:23 14:43 16:03 17:23 18:43 (24 min, typed 22).
- Real trips 12:00–20:00: 7; within 3 minutes of a slot 2, within 10 3; further: 13:35 škola → nemocnice brána (35 min); 14:13 nemocnice brána → škola (30 min); 15:06 nemocnice brána → škola (23 min); 17:06 nemocnice brána → škola (17 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 925102

Real 15 / 16 at Vinary, 18 / 17 with line 12, which has a card of its own: two lines every 60, half an hour apart at Vinary, one bus each (16 / 16, with 112 20 / 20). The table above counts 17 towards Vinary, because one bus is still on the road at 12:00. Strojírny, the end of four real trips each way, then has 8. The other bus leaves the bus station at :08: the real ones leave at :05 four times, and 112 leaves there for Vinary between :14 and :19 every second hour.

- Draft: 102 (every 120, 2 rows, 3 b), 102 strojírny (every 120, 2 rows, 3 b), 102 Lipnická (every 240, 4 rows, 1 b).
- **102**, every 60, 1 bus: restaurace → autobusové nádraží 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 (22 min, typed 39); autobusové nádraží → restaurace 12:08 13:08 14:08 15:08 16:08 17:08 18:08 19:08 (25 min, typed 7).
- **102 strojírny**, every 60, 1 bus: restaurace → strojírny 12:10 13:10 14:10 15:10 16:10 17:10 18:10 19:10 (27 min, typed 9); strojírny → restaurace 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 (26 min, typed 39).
- Real trips 12:00–20:00: 31; within 3 minutes of a slot 9, within 10 26; further: 14:15 strojírny → restaurace (17 min); 15:25 autobusové nádraží → restaurace (17 min); 16:25 autobusové nádraží → restaurace (17 min); 17:30 autobusové nádraží → restaurace (15 min); 18:30 autobusové nádraží → restaurace (15 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 4 buses.

### 925103

Real 10 / 10: every 80 twice, 40 minutes apart, gives 12 / 12 at Lověšice and 6 / 6 at Henčlov (real 5 / 5), 2 buses. Every 40 to the bus station would do with one bus, but Henčlov needs its own.

- Draft: 103 (every 120, 2 rows, 2 b), 103 Henčlov (every 120, 2 rows, 2 b).
- **103**, every 80, 1 bus: točna → autobusové nádraží 12:05 13:25 14:45 16:05 17:25 18:45 (15 min, typed 24); autobusové nádraží → točna 12:44 14:04 15:24 16:44 18:04 19:24 (20 min, typed 63).
- **103 Henčlov**, every 80, 1 bus: točna → náves 12:45 14:05 15:25 16:45 18:05 19:25 (25 min, typed 64); náves → točna 13:14 14:34 15:54 17:14 18:34 19:54 (30 min, typed 13).
- Real trips 12:00–20:00: 23; within 3 minutes of a slot 3, within 10 13; further: 12:25 točna → autobusové nádraží (20 min); 13:10 točna → autobusové nádraží (15 min); 13:40 autobusové nádraží → točna (14 min); 13:55 autobusové nádraží → náves (25 min); 14:05 náves → točna (13 min); 15:00 točna → autobusové nádraží (15 min); 15:47 autobusové nádraží → točna (19 min); 16:05 náves → točna (11 min); 17:00 točna → autobusové nádraží (15 min); 17:50 točna → autobusové nádraží (15 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 4 buses.

### 925104

Real 14 / 15, every 30 on the real minutes; Kopaniny leaves 2 minutes later (:02 for :00), as the real bus turns there in 0 minutes. The way back takes the road of the 16:00, which has one stop more (Kopaniny, ZTŠ) and the same 20 minutes.

- Draft: 104 (every 30, 2 rows, 2 b).
- **104**, every 30, 2 buses: HZS → výstaviště 12:05 12:35 13:05 13:35 14:05 14:35 15:05 15:35 16:05 16:35 17:05 17:35 18:05 18:35 19:05 19:35 (25 min, typed 4); výstaviště → HZS 12:02 12:32 13:02 13:32 14:02 14:32 15:02 15:32 16:02 16:32 17:02 17:32 18:02 18:32 19:02 19:32 (20 min, typed 1).
- Real trips 12:00–20:00: 29; within 3 minutes of a slot 28, within 10 29. Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 925105

Real 23 loops and 3 from Dluhonice: every 15 on the real minutes, 3 buses. 115 out, 105 back: line 15 only runs to Dluhonice and line 5 only from there, one bus each time (12:22 -> 12:27, 14:22 -> 14:27, 18:52 -> 18:57, the same operator, nobody else there), so one line of two rows, exact.

- Draft: 105 (every 15, 1 rows, 3 b), 115 + 105 Dluhonice (every 120, 2 rows, 1 b).
- **105**, every 15, 3 buses: autobusové nádraží → autobusové nádraží 12:00 12:15 12:30 12:45 13:00 13:15 13:30 13:45 14:00 14:15 14:30 14:45 15:00 15:15 15:30 15:45 16:00 16:15 16:30 16:45 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 19:00 19:15 19:30 19:45 (36 min, typed 14).
- **115 + 105 Dluhonice**, every 480, 1 bus: autobusové nádraží → točna 18:15 19:45 13:45 (37 min, typed 74 164 284); točna → autobusové nádraží 18:57 12:27 14:27 (39 min, typed 116 206 326).
- Real trips 12:00–20:00: 26; within 3 minutes of a slot 26, within 10 26. Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 925115

On the card of 105.

- Real trips 12:00–20:00: 2; within 3 minutes of a slot 2, within 10 2. Typed each on its own minutes, with at least 2 minutes to turn, they would need 1 bus.

### 925106

Real 6 / 6, every 30 between 13:00 and 15:51: every 80 is the plain interval that gives six each way. Every 30 on the real minutes (16 / 16, the same bus) is under To check. The way back is the road by Palackého of two of the six real trips, because Kopaniny – Palackého needs the six more than the road by the bridges, where 514 and 516 run.

- Draft: 106 (every 30, 2 rows, 1 b).
- **106**, every 80, 1 bus: autobusové nádraží → výstaviště 12:40 14:00 15:20 16:40 18:00 19:20 (10 min, typed 59); výstaviště → autobusové nádraží 12:52 14:12 15:32 16:52 18:12 19:32 (11 min, typed 71).
- Real trips 12:00–20:00: 12; within 3 minutes of a slot 2, within 10 4; further: 13:00 autobusové nádraží → výstaviště (20 min); 13:10 výstaviště → autobusové nádraží (18 min); 13:30 autobusové nádraží → výstaviště (30 min); 13:40 výstaviště → autobusové nádraží (32 min); 14:30 autobusové nádraží → výstaviště (30 min); 14:40 výstaviště → autobusové nádraží (28 min); 15:00 autobusové nádraží → výstaviště (20 min); 15:10 výstaviště → autobusové nádraží (22 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 925107

Real 5 / 6, but Čekyně and Žeravice, sídliště have 14 and 8 buses towards Přerov with 510 and two trips of 513: every 60 gives them, with the same bus as every 80, and it lies within 10 minutes of nearly all real minutes.

- Draft: 107 (every 240, 2 rows, 1 b).
- **107**, every 60, 1 bus: autobusové nádraží → náves 12:50 13:50 14:50 15:50 16:50 17:50 18:50 19:50 (25 min, typed 49); náves → autobusové nádraží 12:22 13:22 14:22 15:22 16:22 17:22 18:22 19:22 (26 min, typed 21).
- Real trips 12:00–20:00: 11; within 3 minutes of a slot 3, within 10 9; further: 14:10 náves → autobusové nádraží (12 min); 15:05 autobusové nádraží → náves (15 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 925112

Real 3 / 2 between 17:55 and 20:00, an evening line, and the only one that joins Lověšice and Újezdec with Předmostí and Vinary. Every 120 with one bus lies on the real 17:55, 18:53 and 19:53; the three real minutes with the 18:55 and 19:48 typed every 480 would need two buses for a line that runs two hours a day.

- **112**, every 120, 1 bus: restaurace → točna 13:55 15:55 17:55 19:55 (51 min, typed 54); točna → restaurace 12:53 14:53 16:53 18:53 (45 min, typed 112).
- Real trips 12:00–20:00: 5; within 3 minutes of a slot 3, within 10 3; further: 18:55 restaurace → točna (60 min); 19:48 točna → restaurace (55 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 926001

Real 8 / 7, every 60 on the real minutes, one bus.

- Draft: MHD Hranice 1 (every 60, 2 rows, 1 b).
- **MHD Hranice 1**, every 60, 1 bus: Kaufland → sportovní areál 12:55 13:55 14:55 15:55 16:55 17:55 18:55 19:55 (24 min, typed 54); sportovní areál → Kaufland 12:21 13:21 14:21 15:21 16:21 17:21 18:21 19:21 (26 min, typed 20).
- Real trips 12:00–20:00: 15; within 3 minutes of a slot 12, within 10 15. Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 926002

Real 5 / 6 between Lhotka, the bus station and Zbrašov with the three trips of line 5, which are this bus on its way back (Lhotka 14:40, 16:00, 18:34, 0 minutes): every 80 gives 6 / 6. The trip to Valšovice is left to 539.

- Draft: MHD Hranice 2 + 5 (every 90, 3 rows, 1 b).
- **MHD Hranice 2**, every 80, 1 bus: náves → Teplice nad Bečvou, Zbrašov 12:17 13:37 14:57 16:17 17:37 18:57 (29 min, typed 36); Teplice nad Bečvou, Zbrašov → náves 13:01 14:21 15:41 17:01 18:21 19:41 (30 min, typed 0).
- Real trips 12:00–20:00: 11; within 3 minutes of a slot 2, within 10 5; further: 12:05 Teplice nad Bečvou, Zbrašov → autobusová stanice (24 min); 12:40 autobusová stanice → náves (12 min); 14:10 Teplice nad Bečvou, Zbrašov → náves (11 min); 15:30 Teplice nad Bečvou, Zbrašov → náves (11 min); 16:40 autobusová stanice → Teplice nad Bečvou, Zbrašov (12 min); 18:05 Teplice nad Bečvou, Zbrašov → náves (16 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 926003

Real 5 / 5 to Slavíč. Every 90 would be enough there, but Schäfer has 9 real departures and 8 arrivals over all town lines; every 60 to Schäfer gives them with the same bus, so lines 7 and 7 (ARRIVA) need none.

- Draft: MHD Hranice 3 (every 90, 3 rows, 1 b).
- **MHD Hranice 3**, every 60, 1 bus: Schäfer → škola 12:10 13:10 14:10 15:10 16:10 17:10 18:10 19:10 (23 min, typed 9); škola → Schäfer 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 (25 min, typed 34).
- Real trips 12:00–20:00: 10; within 3 minutes of a slot 5, within 10 7; further: 13:33 sídliště kapitána Jaroše → CTP zadní brána (14 min); 15:38 Schäfer → škola (28 min); 16:02 škola → autobusová stanice (27 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 926004

Real 4 / 5 between the bus station and the home, with 6 and 7 about 8 / 7; from 16:30 the real bus is hourly at :30. An hour apart at the home and the bus station, one bus, as before; now it turns at Schäfer and Studentská in turn, because Schäfer – Nová ulice has 4 / 4 real buses (13:18, 14:07, 14:25, 14:45; 13:07, 13:51, 14:41, 16:02) and Studentská 2 / 2. Four rows, every 120, each on the road of a real trip: Schäfer – home by Struhlovsko (the 14:25), home – Studentská straight (the 11:47), Studentská – home (the 12:15), home – Schäfer by Struhlovsko (the 12:47); 108 of 120 minutes, turns of 2 to 5. Schäfer leaves a minute before the real 14:25, so that the bus is 3 minutes ahead of 535 to Nejdek at the bus station, as in reality. Struhlovsko then has 12 buses from Nová ulice for the real 10, and 16 towards the bus station for 10. The bus to the CTP gates: one real trip out (13:18 as 4, on as 3 at 13:33 in the same minute) and one back, a shift trip; a line of its own on the real minutes. The number changes on the way because the real one does; apart it would need an empty run for each.

- Draft: MHD Hranice 4 (every 240, 2 rows, 1 b), MHD Hranice 4 + 3 (every 240, 10 rows, 1 b).
- **MHD Hranice 4**, every 120, 1 bus: Schäfer → domov seniorů 12:24 14:24 16:24 18:24 (31 min, typed 83); domov seniorů → Studentská 13:00 15:00 17:00 19:00 (23 min, typed 119); Studentská → domov seniorů 13:26 15:26 17:26 19:26 (30 min, typed 25); domov seniorů → Schäfer 13:58 15:58 17:58 19:58 (24 min, typed 57).
- **MHD Hranice 4 + 3 CTP**, every 480, 1 bus: Schäfer → sídliště kapitána Jaroše 13:18 (15 min, typed 257); sídliště kapitána Jaroše → CTP zadní brána untimed; CTP zadní brána → Schäfer 14:10 (15 min, typed 309).
- Real trips 12:00–20:00: 12; within 3 minutes of a slot 5, within 10 10; further: 12:47 domov seniorů → Schäfer (13 min); 15:54 Struhlovsko → Schäfer (16 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 1 bus.

### 926008

Real 2 / 2, and three trips of Transdev's line 7 that join the home with Hřbitovní, Komenského and the hospital: every 120 (4 / 4) stands for both, within 3 minutes of the four real ones, the same bus as on the exact minutes.

- Draft: MHD Hranice 8 (every 240, 2 rows, 1 b).
- **MHD Hranice 8**, every 120, 1 bus: autobusová stanice → Albert hypermarket 13:07 15:07 17:07 19:07 (28 min, typed 6); Albert hypermarket → autobusová stanice 13:37 15:37 17:37 19:37 (31 min, typed 36).
- Real trips 12:00–20:00: 4; within 3 minutes of a slot 4, within 10 4. Typed each on its own minutes, with at least 2 minutes to turn, they would need 1 bus.

### 403

Real 4 / 4 the whole way, and one more bus a direction on parts of it: Prostějov – Kralice, hřbitov – Biskupice (the 16:10, on to Tovačov) and Luková – Přerov (511 at 15:34). Every 90 (5 / 5) with 2 buses; the slowest real times (65 and 70 minutes) fit with 20 minutes to spare. The 16:10 has no slot of its own: one trip, and each of its stops has another bus. Biskupice, hřbitov, Klopotovice, Ivaň, rozcestí and Tovačov, Prostějovská are on 404, 404 Biskupice and 405 (Prostějovsko); the one real bus back on that road is a 405 (16:08 from Tovačov).

- Draft: 403 (every 240, 2 rows, 2 b), 403 Tovačov (every 480, 2 rows, 1 b).
- **403**, every 90, 2 buses: autobusové nádraží → Prostějov 12:40 14:10 15:40 17:10 18:40 (63 min, typed 69); Prostějov → autobusové nádraží 12:40 14:10 15:40 17:10 18:40 (63 min, typed 69).
- Real trips 12:00–20:00: 9; within 3 minutes of a slot 2, within 10 5; further: 14:35 autobusové nádraží → Prostějov (25 min); 14:45 Prostějov → autobusové nádraží (35 min); 16:10 Prostějov → Tovačov (30 min); 16:45 Prostějov → autobusové nádraží (25 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 501

Real 6 out, 9 back at Kojetín, 7 back at Troubky. Every 60 needs the same 2 buses as every 80 and gives Troubky its seven. Towards Tovačov Kojetín and Oplocany have one bus more in reality (9), as three trips (14:00, 15:25, 18:36) end there and only six come back: both ways are typed at one rate, and the ninth is left off. Přerov :21 and Kojetín :24, 4 minutes before the closest fit: at :25 the bus left Tovačov for Annín in the same minute as 405 Bedihošť (Prostějovsko) at 12:48, 15:48 and 18:48, where the real ones are 40 minutes apart or more.

- Draft: 501 (every 240, 2 rows, 2 b).
- **501**, every 60, 2 buses: autobusové nádraží → Kojetín, železniční stanice 12:21 13:21 14:21 15:21 16:21 17:21 18:21 19:21 (57 min, typed 20); Kojetín, železniční stanice → autobusové nádraží 12:24 13:24 14:24 15:24 16:24 17:24 18:24 19:24 (55 min, typed 23).
- Real trips 12:00–20:00: 16; within 3 minutes of a slot 2, within 10 8; further: 13:45 autobusové nádraží → Kojetín, železniční stanice (24 min); 14:00 Kojetín, železniční stanice → Tovačov (24 min); 14:47 Kojetín, železniční stanice → autobusové nádraží (23 min); 16:15 Tovačov → autobusové nádraží (19 min); 17:35 Kojetín, železniční stanice → autobusové nádraží (11 min); 17:40 autobusové nádraží → Kojetín, železniční stanice (19 min); 18:36 Kojetín, železniční stanice → Tovačov (12 min); 18:40 autobusové nádraží → Kojetín, železniční stanice (19 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 502

Real 6 / 5: every 80 gives 6 / 6, one bus. Every 60 would need two.

- Draft: 502 (every 240, 2 rows, 1 b).
- **502**, every 80, 1 bus: autobusové nádraží → Líšná, náves 12:20 13:40 15:00 16:20 17:40 19:00 (28 min, typed 39); Líšná, náves → autobusové nádraží 12:50 14:10 15:30 16:50 18:10 19:30 (29 min, typed 69).
- Real trips 12:00–20:00: 11; within 3 minutes of a slot 3, within 10 6; further: 12:35 autobusové nádraží → Líšná, náves (15 min); 13:05 Líšná, náves → autobusové nádraží (15 min); 13:55 autobusové nádraží → Líšná, náves (15 min); 14:25 Líšná, náves → autobusové nádraží (15 min); 18:45 autobusové nádraží → Domaželice, škola (15 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 1 bus.

### 503

Real 6 / 6, and 7 / 7 at Šišma, Bezuchov and Oprostovice with the school round of 523: every 60 needs the same 2 buses as every 80 and gives them.

- Draft: 503 (every 240, 2 rows, 2 b).
- **503**, every 60, 2 buses: autobusové nádraží → Horní Nětčice, rozcestí 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45 (45 min, typed 44); Horní Nětčice, rozcestí → autobusové nádraží 12:48 13:48 14:48 15:48 16:48 17:48 18:48 19:48 (48 min, typed 47).
- Real trips 12:00–20:00: 12; within 3 minutes of a slot 2, within 10 4; further: 12:30 Horní Nětčice, rozcestí → autobusové nádraží (18 min); 13:30 autobusové nádraží → Soběchleby, kostel (15 min); 14:10 Soběchleby, kostel → autobusové nádraží (15 min); 15:15 Oprostovice, obchod → autobusové nádraží (13 min); 16:00 autobusové nádraží → Horní Nětčice, rozcestí (15 min); 16:00 Horní Nětčice, rozcestí → autobusové nádraží (12 min); 17:15 autobusové nádraží → Horní Nětčice, rozcestí (30 min); 18:15 Horní Nětčice, rozcestí → autobusové nádraží (27 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 510

Real 6 / 6 at Penčičky and one more each way of 513 in the evening: every 60 (8), one bus; every 80 would leave Penčice with six for seven.

- Draft: 510 (every 240, 2 rows, 1 b).
- **510**, every 60, 1 bus: autobusové nádraží → Tršice, náměstí 12:28 13:28 14:28 15:28 16:28 17:28 18:28 19:28 (25 min, typed 27); Tršice, náměstí → autobusové nádraží 12:58 13:58 14:58 15:58 16:58 17:58 18:58 19:58 (27 min, typed 57).
- Real trips 12:00–20:00: 12; within 3 minutes of a slot 6, within 10 9; further: 12:45 Tršice, náměstí → autobusové nádraží (13 min); 15:10 autobusové nádraží → Tršice, náměstí (18 min); 18:40 autobusové nádraží → Tršice, Lipňany, náves (12 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 511

Real 6 / 6 on the road by Dluhonice and Císařov: a bus every 80 minutes to Brodek, one bus, with time for the slowest real trip (the 14:45, 42 minutes) and at least 6 minutes from the buses to Krčmaň. Every second one goes by Předmostí, hřbitov (the road of the 13:50, 37 minutes to Brodek): four rows every 160, the same bus. So Předmostí – Dluhonice has 2 or 3 buses for the real 2 (13:50 of 511, 19:18 of evening line 11). Majetín and Krčmaň 3 / 3: exact, one bus; the two trips out by Luková keep that road. The 15:28 from Brodek by Luková and Předmostí is left off: a second bus leaves Brodek, škola in the same minute, and Luková and Rokytnice have a fifth bus of 403.

- Draft: 511 Krčmaň (every 240, 2 rows, 1 b), 511 Brodek (every 240, 2 rows, 1 b), 511 Císařov (every 480, 2 rows, 1 b).
- **511**, every 160, 1 bus: autobusové nádraží → Brodek u Přerova, škola 13:14 15:54 18:34 (30 min, typed 93); Brodek u Přerova, škola → autobusové nádraží 14:01 16:41 19:21 (30 min, typed 140); autobusové nádraží → Brodek u Přerova, škola 14:34 17:14 19:54 (37 min, typed 13); Brodek u Přerova, škola → autobusové nádraží 12:41 15:21 18:01 (30 min, typed 60).
- **511 Krčmaň**, every 480, 1 bus: autobusové nádraží → Krčmaň, náves 16:10 19:05 14:40 (33 min, typed 124 339 429); Krčmaň, náves → autobusové nádraží 17:45 12:55 15:20 (39 min, typed 44 234 379).
- Real trips 12:00–20:00: 15; within 3 minutes of a slot 8, within 10 8; further: 13:00 autobusové nádraží → Brodek u Přerova, škola (14 min); 13:45 Brodek u Přerova, škola → autobusové nádraží (16 min); 13:50 autobusové nádraží → Císařov, u křižovatky (36 min); 14:23 Císařov, u křižovatky → autobusové nádraží (15 min); 14:45 autobusové nádraží → Brodek u Přerova, škola (11 min); 16:30 Citov, Jednota → autobusové nádraží (14 min); 19:05 autobusové nádraží → Krčmaň, náves (31 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 512

Real 3 / 3 from 11:50 to 17:55: exact.

- Draft: 512 (every 480, 2 rows, 1 b).
- **512**, every 480, 1 bus: autobusové nádraží → Olomouc, hlavní nádraží 16:55 19:50 13:58 (57 min, typed 169 297 474); Olomouc, hlavní nádraží → autobusové nádraží 17:55 12:50 15:41 (63 min, typed 54 229 400).
- Real trips 12:00–20:00: 5; within 3 minutes of a slot 5, within 10 5. Typed each on its own minutes, with at least 2 minutes to turn, they would need 1 bus.

### 513

Real 6 / 7 at Nelešovice: every 80 lies 3 minutes from the real buses on average, one bus. Every 60 would need two. Both ways by Předmostí, hřbitov, where three real buses back and one out call. The seventh (Lipňany 12:15) is the school round Lipňany – Žeravice.

- Draft: 513 (every 480, 8 rows, 1 b).
- **513**, every 80, 1 bus: autobusové nádraží → Tršice, Lipňany, náves 12:03 13:23 14:43 16:03 17:23 18:43 (35 min, typed 22); Tršice, Lipňany, náves → autobusové nádraží 12:47 14:07 15:27 16:47 18:07 19:27 (34 min, typed 66).
- Real trips 12:00–20:00: 13; within 3 minutes of a slot 5, within 10 10; further: 12:15 Tršice, Lipňany, náves → náves (32 min); 12:32 náves → Tršice, Lipňany, náves (15 min); 19:15 Tršice, Lipňany, náves → autobusové nádraží (12 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 514

Real 3 / 5: every 90 gives 5 / 5, one bus; every 120 would give four back.

- Draft: 514 (every 240, 2 rows, 2 b).
- **514**, every 90, 1 bus: autobusové nádraží → Zábeštní Lhota, restaurace 13:18 14:48 16:18 17:48 19:18 (30 min, typed 17); Zábeštní Lhota, restaurace → autobusové nádraží 12:22 13:52 15:22 16:52 18:22 19:52 (30 min, typed 51).
- Real trips 12:00–20:00: 8; within 3 minutes of a slot 2, within 10 5; further: 12:55 Zábeštní Lhota, restaurace → autobusové nádraží (33 min); 13:30 autobusové nádraží → Zábeštní Lhota, restaurace (12 min); 15:00 Buk, hasičská nádrž → autobusové nádraží (29 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 515

Real 6 / 5 at Buk, five each way to Velký Újezd, two of them on to Kozlov. Grymov has 7 / 6 with 518: every 90 to Velký Újezd and the two Kozlov trips exact give 7 / 7, 2 buses, the same as all trips exact, which leaves Grymov with 5 / 5. Kozlov back by Svrčov, which has only this bus.

- Draft: 515 (every 240, 2 rows, 1 b), 515 Kozlov (every 480, 2 rows, 1 b).
- **515**, every 90, 1 bus: autobusové nádraží → Velký Újezd 13:20 14:50 16:20 17:50 19:20 (40 min, typed 19); Velký Újezd → autobusové nádraží 12:35 14:05 15:35 17:05 18:35 (38 min, typed 64).
- **515 Kozlov**, every 480, 1 bus: autobusové nádraží → Kozlov, kasárna 18:40 15:45 (52 min, typed 99 404); Kozlov, kasárna → autobusové nádraží 17:25 12:40 (55 min, typed 24 219).
- Real trips 12:00–20:00: 11; within 3 minutes of a slot 6, within 10 7; further: 14:35 autobusové nádraží → Buk, hasičská nádrž (15 min); 16:05 Velký Újezd → autobusové nádraží (30 min); 17:15 autobusové nádraží → Velký Újezd (35 min); 18:15 Velký Újezd → autobusové nádraží (20 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 516

Real 7 / 6: every 60 (8) and every 80 (6) both need 2 buses.

- Draft: 516 (every 240, 2 rows, 2 b).
- **516**, every 60, 2 buses: autobusové nádraží → Dolní Újezd, Staměřice, restaurace 12:15 13:15 14:15 15:15 16:15 17:15 18:15 19:15 (40 min, typed 14); Dolní Újezd, Staměřice, restaurace → autobusové nádraží 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05 (40 min, typed 4).
- Real trips 12:00–20:00: 13; within 3 minutes of a slot 4, within 10 4; further: 12:45 Dolní Újezd, kostel → autobusové nádraží (26 min); 13:30 autobusové nádraží → Dolní Újezd, kostel (15 min); 14:50 autobusové nádraží → Dolní Újezd, kostel (25 min); 14:55 autobusové nádraží → Dolní Újezd, Staměřice, restaurace (20 min); 15:30 Dolní Újezd, kostel → autobusové nádraží (19 min); 17:18 Dolní Újezd, Staměřice, restaurace → autobusové nádraží (13 min); 18:30 autobusové nádraží → Dolní Újezd, Staměřice, restaurace (15 min); 18:40 Dolní Újezd, Staměřice, restaurace → autobusové nádraží (25 min); 19:50 autobusové nádraží → Dolní Újezd, Staměřice, restaurace (25 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 518

Real 5 / 4: every 90, one bus.

- Draft: 518 (every 480, 6 rows, 1 b).
- **518**, every 90, 1 bus: autobusové nádraží → autobusová stanice 12:45 14:15 15:45 17:15 18:45 (32 min, typed 74); autobusová stanice → autobusové nádraží 13:20 14:50 16:20 17:50 19:20 (30 min, typed 19).
- Real trips 12:00–20:00: 9; within 3 minutes of a slot 2, within 10 3; further: 12:25 autobusové nádraží → autobusová stanice (20 min); 13:35 autobusová stanice → autobusové nádraží (15 min); 13:45 autobusové nádraží → autobusová stanice (30 min); 14:40 autobusové nádraží → autobusová stanice (25 min); 16:00 autobusová stanice → autobusové nádraží (20 min); 18:10 autobusová stanice → autobusové nádraží (20 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 522

Real 4 / 3 the whole way, 4 / 4 at Hlinsko, 5 / 5 between Lhota and Týn and one more with 944, 7 / 6 in Týn. Every 120 the whole way with one bus, and a short line Lipník – Týn – Lhota every 80 with another: 10 / 10 at Týn, 4 / 4 at Hlinsko, where 944 has 6 / 6. One line every 80 by the turning loop would need the same 2 buses and leave Týn with six.

- Draft: 522 (every 240, 2 rows, 2 b), 522 Týn (every 480, 6 rows, 2 b).
- **522**, every 120, 1 bus: autobusové nádraží → železniční stanice 13:09 15:09 17:09 19:09 (51 min, typed 8); železniční stanice → autobusové nádraží 12:12 14:12 16:12 18:12 (55 min, typed 71).
- **522 Lhota**, every 80, 1 bus: železniční stanice → Lhota, náves 12:05 13:25 14:45 16:05 17:25 18:45 (25 min, typed 24); Lhota, náves → železniční stanice 12:34 13:54 15:14 16:34 17:54 19:14 (26 min, typed 53).
- Real trips 12:00–20:00: 14; within 3 minutes of a slot 3, within 10 5; further: 12:44 Osecká-škola → autobusová stanice (no slot); 12:48 autobusová stanice → autobusové nádraží (32 min); 13:05 železniční stanice → Týn nad Bečvou, točna (20 min); 14:40 autobusové nádraží → železniční stanice (29 min); 15:45 autobusové nádraží → železniční stanice (36 min); 15:45 železniční stanice → autobusové nádraží (27 min); 16:45 železniční stanice → autobusové nádraží (33 min); 17:30 Týn nad Bečvou, točna → autobusová stanice (15 min); 18:40 autobusové nádraží → železniční stanice (29 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 4 buses.

### 523

Real 3 / 3: exact, all to Prusinky. The school round to Oprostovice lies on 503.

- Draft: 523 (every 240, 7 rows, 1 b).
- **523**, every 480, 1 bus: autobusové nádraží → Pavlovice u Přerova, Prusinky 16:10 13:40 14:40 (25 min, typed 279 339 429); Pavlovice u Přerova, Prusinky → autobusové nádraží 13:00 14:07 15:15 (25 min, typed 239 306 374).
- Real trips 12:00–20:00: 8; within 3 minutes of a slot 6, within 10 6; further: 12:30 Pavlovice u Přerova, hřbitov → Oprostovice, obchod (no slot); 12:45 Oprostovice, obchod → Pavlovice u Přerova, hřbitov (no slot). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 941

Real 9 / 8, 7 / 7 to Bystřice. Every 60 (8) with 943 and 943 Turovice gives 14 / 14 between Přerov and Dřevohostice against 14 / 12 real. Every 40 would need the same 2 buses and give 12.

- Draft: 941 (every 240, 2 rows, 2 b).
- **941**, every 60, 2 buses: autobusové nádraží → Bystřice pod Hostýnem 12:50 13:50 14:50 15:50 16:50 17:50 18:50 19:50 (37 min, typed 49); Bystřice pod Hostýnem → autobusové nádraží 12:38 13:38 14:38 15:38 16:38 17:38 18:38 19:38 (37 min, typed 37).
- Real trips 12:00–20:00: 17; within 3 minutes of a slot 3, within 10 9; further: 12:35 autobusové nádraží → Bystřice pod Hostýnem (15 min); 13:50 Bystřice pod Hostýnem → autobusové nádraží (12 min); 14:05 Dřevohostice, náměstí → autobusové nádraží (13 min); 16:05 autobusové nádraží → Bystřice pod Hostýnem (15 min); 16:15 Bystřice pod Hostýnem → autobusové nádraží (23 min); 17:00 Bystřice pod Hostýnem → autobusové nádraží (22 min); 17:05 autobusové nádraží → Bystřice pod Hostýnem (15 min); 18:35 autobusové nádraží → Bystřice pod Hostýnem (15 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 942

Real 4 / 5 with the round by Říkovice: every 120 (4 / 4) and that round, two buses. The minutes are chosen with the Zlínský half (Přerov on the even hours, every 120): from Přerov ours leaves 28 minutes after theirs, from Kostelec 31 minutes after. A passenger between Přerov and Kostelec waits 34 minutes on average, 38 in reality. The price: the real 17:05 and 19:05 from Karlovice are 45 minutes from a slot. At :05 ours ran ten minutes before the bus from Holešov, and Přestavlky – Horní Moštěnice waited 49 minutes instead of 35 (real 42). Říkovice has one bus a day (13:28, back 14:05 the short way): a line of its own, two rows, exact.

- Draft: 942 (every 480, 6 rows, 1 b).
- **942**, every 120, 1 bus: autobusové nádraží → Kostelec u Holešova, Karlovice, restaurace 12:28 14:28 16:28 18:28 (32 min, typed 87); Kostelec u Holešova, Karlovice, restaurace → autobusové nádraží 13:50 15:50 17:50 19:50 (34 min, typed 49).
- **942 Říkovice**, every 480, 1 bus: autobusové nádraží → Kostelec u Holešova, náměstí 13:28 (34 min, typed 267); Kostelec u Holešova, náměstí → autobusové nádraží 14:05 (25 min, typed 304).
- Real trips 12:00–20:00: 9; within 3 minutes of a slot 2, within 10 2; further: 12:55 Kostelec u Holešova, náměstí → autobusové nádraží (57 min); 14:45 autobusové nádraží → Kostelec u Holešova, náměstí (17 min); 15:28 Kostelec u Holešova, náměstí → autobusové nádraží (24 min); 16:15 autobusové nádraží → Kostelec u Holešova, Karlovice, restaurace (13 min); 17:05 Kostelec u Holešova, Karlovice, restaurace → autobusové nádraží (45 min); 17:45 autobusové nádraží → Kostelec u Holešova, Karlovice, restaurace (43 min); 19:05 Kostelec u Holešova, Karlovice, restaurace → autobusové nádraží (45 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 943

Real 5 / 4 between Dřevohostice and Všechovice, counting the 11:40 from Přerov and the 19:00 from Dřevohostice, whose way back is after 20:00 (20:30 from Všechovice): a bus every two hours (4 / 4), one bus. Out the real buses take two roads: the 11:40 and the 13:40 call at Beňov, Prusy, the 14:50 and the 16:05 do not. So four rows every 240 with the same bus: out in turn as the 13:40 (63 minutes, by Podolí and Prusy) and as the 14:50 (58 minutes). With the slowest real way back (55 minutes) twice, 2 minutes are left at every turn; the road of the 16:05 (60 minutes, by the village green of Nahošovice) would be a minute too long. Every 90 would need two buses. Turovice 1 / 1 and the round to Dřevohostice 12:05 / 12:55: 2 / 2, exact, one bus, both ways by Podolí and the green of Nahošovice.

- Draft: 943 (every 240, 3 rows, 2 b), 943 Turovice (every 480, 2 rows, 1 b).
- **943**, every 240, 1 bus: autobusové nádraží → Všechovice 13:40 17:40 (63 min, typed 39); Všechovice → autobusové nádraží 14:45 18:45 (50 min, typed 104); autobusové nádraží → Všechovice 15:42 19:42 (58 min, typed 161); Všechovice → autobusové nádraží 12:43 16:43 (50 min, typed 222).
- **943 Turovice**, every 480, 1 bus: autobusové nádraží → Turovice, náves 12:05 14:45 (37 min, typed 184 344); Turovice, náves → autobusové nádraží 12:53 15:24 (37 min, typed 232 383).
- Real trips 12:00–20:00: 12; within 3 minutes of a slot 7, within 10 8; further: 14:50 autobusové nádraží → Všechovice (52 min); 16:05 autobusové nádraží → Všechovice (23 min); 17:33 Všechovice → Dřevohostice, náměstí (50 min); 19:00 Dřevohostice, náměstí → Všechovice (52 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 940

Vlkoš 6 / 6, 8 / 8 at Bochoř with the whole line: every 90 (6 / 6 here, as 12:00 and 19:30 are slots). The whole line 2 / 2: exact. Kojetín – Stříbrnice 4 / 4 besides: every 120. The school shuttle Kojetín – Chropyně 2 / 2: exact.

- Draft: 940 Vlkoš (every 240, 2 rows, 1 b), 940 (every 480, 2 rows, 1 b), 940 Kojetín (every 240, 6 rows, 1 b).
- **940**, every 480, 1 bus: autobusové nádraží → Stříbrnice, restaurace 18:45 14:45 (68 min, typed 104 344); Stříbrnice, restaurace → autobusové nádraží 17:30 12:20 (61 min, typed 29 199).
- **940 Vlkoš**, every 90, 1 bus: autobusové nádraží → Vlkoš, u kostela 12:00 13:30 15:00 16:30 18:00 19:30 (20 min, typed 29); Vlkoš, u kostela → autobusové nádraží 12:24 13:54 15:24 16:54 18:24 19:54 (22 min, typed 53).
- **940 Stříbrnice**, every 120, 1 bus: Kojetín, železniční stanice → Stříbrnice, restaurace 13:00 15:00 17:00 19:00 (23 min, typed 119); Stříbrnice, restaurace → Kojetín, železniční stanice 13:50 15:50 17:50 19:50 (20 min, typed 49).
- **940 Chropyně**, every 480, 1 bus: Kojetín, železniční stanice → Chropyně, závod 13:10 14:08 (13 min, typed 249 307); Chropyně, závod → Kojetín, železniční stanice 13:30 14:23 (13 min, typed 269 322).
- Real trips 12:00–20:00: 28; within 3 minutes of a slot 17, within 10 20; further: 13:20 Stříbrnice, restaurace → Kojetín, železniční stanice (30 min); 13:35 Kojetín, železniční stanice → Stříbrnice, restaurace (35 min); 13:50 autobusové nádraží → Vlkoš, u kostela (20 min); 14:08 Vlkoš, u kostela → autobusové nádraží (14 min); 14:45 Kojetín, železniční stanice → Stříbrnice, restaurace (15 min); 15:08 Stříbrnice, restaurace → Kojetín, železniční stanice (42 min); 17:30 autobusové nádraží → Vlkoš, u kostela (30 min); 18:40 Vlkoš, u kostela → autobusové nádraží (16 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 4 buses.

### 517

Real 4 / 3: every 120 (4 / 4), one bus.

- Draft: 517 + 520 (every 480, 9 rows, 1 b), 517 (every 480, 4 rows, 1 b).
- **517**, every 120, 1 bus: autobusová stanice → Lazníky, náves 12:45 14:45 16:45 18:45 (25 min, typed 104); Lazníky, náves → autobusová stanice 13:30 15:30 17:30 19:30 (25 min, typed 29).
- Real trips 12:00–20:00: 7; within 3 minutes of a slot 1, within 10 4; further: 13:05 autobusová stanice → Lazníky, náves (20 min); 16:30 autobusová stanice → Lazníky, náves (15 min); 19:00 Veselíčko, Tupec, náves → autobusová stanice (42 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 1 bus.

### 519

Lipník – Dolní Újezd has 5 real buses here (3 of 519, 2 of 520) besides the two rings of 520, and 4 back: every 60 (8) lies within 10 minutes of all but one of them, with the same bus as every 90 (5), which would be 16 minutes off on average; it is under To check. Slavkov 3 / 3: exact. The draft's joint lines 519 + 520 and 517 + 520 are gone: the bus stations are hubs where any bus can be the next one, and the joint lines strung together leftovers.

- Draft: 519 + 520 (every 480, 8 rows, 1 b), 519 (every 240, 5 rows, 1 b).
- **519**, every 60, 1 bus: železniční stanice → Dolní Újezd, kostel 12:04 13:04 14:04 15:04 16:04 17:04 18:04 19:04 (27 min, typed 3); Dolní Újezd, kostel → železniční stanice 12:33 13:33 14:33 15:33 16:33 17:33 18:33 19:33 (21 min, typed 32).
- **519 Slavkov**, every 480, 1 bus: železniční stanice → Kozlov, Slavkov, konečná 16:00 12:05 13:45 (30 min, typed 184 284 419); Kozlov, Slavkov, konečná → železniční stanice 16:32 12:37 14:17 (30 min, typed 216 316 451).
- Real trips 12:00–20:00: 9; within 3 minutes of a slot 7, within 10 8; further: 14:50 železniční stanice → Dolní Újezd, kostel (14 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 520

Two rings: three real buses straight back by Loučka, two on by Bohuslávky and Dolní Újezd. Three or fewer on each, so exact, every 480, one bus each; Podhoří and Jezernice keep their buses to Dolní Újezd. The three trips that only join Lipník and Dolní Újezd are on 519.

- Draft: 520 (every 240, 2 rows, 1 b).
- **520**, every 480, 1 bus: železniční stanice → železniční stanice 16:53 14:48 15:55 (37 min, typed 347 414 472).
- **520 Dolní Újezd**, every 480, 1 bus: železniční stanice → železniční stanice 18:45 13:48 (55 min, typed 104 287).
- Real trips 12:00–20:00: 9; within 3 minutes of a slot 8, within 10 9. Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 521

Real 1 / 1: exact. Not folded: it is the only bus typed from Podhoří towards Jezernice.

- Draft: 521 (every 480, 2 rows, 1 b).
- **521**, every 480, 1 bus: autobusová stanice → autobusová stanice 12:50 (45 min, typed 229); autobusová stanice → autobusová stanice 14:50 (43 min, typed 349).
- Real trips 12:00–20:00: 2; within 3 minutes of a slot 2, within 10 2. Typed each on its own minutes, with at least 2 minutes to turn, they would need 1 bus.

### 524

Real 1 / 1: exact; stadion Míru, Bratrská, u kláštera and sídliště Zahradní have no other bus.

- Draft: 524 (every 480, 2 rows, 1 b).
- **524**, every 480, 1 bus: železniční stanice → Husova 15:35 (15 min, typed 394); Husova → železniční stanice 16:05 (10 min, typed 424).
- Real trips 12:00–20:00: 2; within 3 minutes of a slot 2, within 10 2. Typed each on its own minutes, with at least 2 minutes to turn, they would need 1 bus.

### 944

Real 6 / 6 at Horní Nětčice and Soběchleby (short and long trips together): every 80, 2 buses. Bystřice gets 6 / 6 for 3 / 3: the same buses reach it.

- Draft: 944 (every 480, 2 rows, 1 b), 944 Žákovice (every 480, 7 rows, 1 b).
- **944**, every 80, 2 buses: železniční stanice → Bystřice pod Hostýnem 13:10 14:30 15:50 17:10 18:30 19:50 (60 min, typed 9); Bystřice pod Hostýnem → železniční stanice 12:08 13:28 14:48 16:08 17:28 18:48 (60 min, typed 27).
- Real trips 12:00–20:00: 16; within 3 minutes of a slot 2, within 10 6; further: 12:10 Soběchleby, kostel → Lhota, náves (28 min); 12:25 Lhota, náves → Soběchleby, kostel (15 min); 12:56 Žákovice, kulturní dům → železniční stanice (32 min); 13:10 Soběchleby, kostel → Bystřice pod Hostýnem (30 min); 14:05 Bystřice pod Hostýnem → Žákovice, kulturní dům (37 min); 14:10 železniční stanice → Horní Nětčice, rozcestí (20 min); 14:20 Žákovice, kulturní dům → Bystřice pod Hostýnem (30 min); 15:20 Hlinsko, požární zbrojnice → železniční stanice (12 min); 16:40 Bystřice pod Hostýnem → železniční stanice (32 min); 17:55 Žákovice, kulturní dům → autobusová stanice (11 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 4 buses.

### 531

Real 4 / 4, 90 to 95 minutes apart from 13:30 to 16:35: every 90 (5 / 5), one bus, 8 minutes off on average; every 120 (4 / 4, the same bus) would be 23 minutes off and is under To check.

- Draft: 531 (every 480, 2 rows, 1 b).
- **531**, every 90, 1 bus: autobusová stanice → kostel 12:05 13:35 15:05 16:35 18:05 19:35 (40 min, typed 34); kostel → autobusová stanice 12:47 14:17 15:47 17:17 18:47 (40 min, typed 76).
- Real trips 12:00–20:00: 8; within 3 minutes of a slot 4, within 10 6; further: 12:35 kostel → autobusová stanice (12 min); 18:40 autobusová stanice → kostel (35 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 532

Real 4 / 4: every 90 (5 / 5), one bus, 11 minutes off on average; every 120 (the same bus) would be 22 minutes off and is under To check. Radíkov :22 leaves time for the slowest real trip out (35 minutes).

- Draft: 532 (every 480, 8 rows, 1 b).
- **532**, every 90, 1 bus: autobusová stanice → Radíkov, točna 12:15 13:45 15:15 16:45 18:15 19:45 (33 min, typed 44); Radíkov, točna → autobusová stanice 12:52 14:22 15:52 17:22 18:52 (33 min, typed 81).
- Real trips 12:00–20:00: 8; within 3 minutes of a slot 3, within 10 6; further: 14:40 autobusová stanice → Radíkov, točna (35 min); 18:50 autobusová stanice → Radíkov, točna (35 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 533

Boškov 5 / 4 with the short trips from Potštát, Kyžlířov 5 / 2, Luboměř pod Strážnou 3 / 2: every 120 to each end, one bus each. From Luboměř back by Potštát, the road of the real 5:28, because the villages have no other bus to the town. The slowest real times fit: 40 minutes to Boškov; to Luboměř the 12:35 takes 63, but 12 of them are a stand at Potštát, so 51 of running, 3 minutes before the slot at :12.

- Draft: 533 (every 480, 2 rows, 1 b), 533 Luboměř (every 480, 2 rows, 1 b).
- **533 Boškov**, every 120, 1 bus: autobusová stanice → Potštát, Boškov, točna 12:45 14:45 16:45 18:45 (30 min, typed 104); Potštát, Boškov, točna → autobusová stanice 13:27 15:27 17:27 19:27 (25 min, typed 26).
- **533 Luboměř**, every 120, 1 bus: autobusová stanice → Luboměř pod Strážnou 13:18 15:18 17:18 19:18 (48 min, typed 17); Luboměř pod Strážnou → autobusová stanice 12:12 14:12 16:12 18:12 (45 min, typed 71).
- Real trips 12:00–20:00: 14; within 3 minutes of a slot 2, within 10 6; further: 12:15 Potštát → Potštát (no slot); 12:35 autobusová stanice → Luboměř pod Strážnou (43 min); 13:00 Potštát, Boškov, točna → autobusová stanice (27 min); 13:50 Luboměř pod Strážnou → autobusová stanice (22 min); 15:50 Potštát, škola → Potštát, Boškov, točna (no slot); 15:55 Potštát, Boškov, točna → autobusová stanice (28 min); 17:15 Potštát, Boškov, točna → autobusová stanice (12 min); 19:25 Potštát → Potštát, Kyžlířov, točna (13 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 534

Real 5 / 4, but Střítež has 7 buses from Hranice with two trips of 928, which run past the village here: every 60 (8), as every 80 gives six. Seven of the nine real trips are on :50 and :20, one bus.

- Draft: 534 (every 60, 2 rows, 1 b).
- **534**, every 60, 1 bus: autobusová stanice → Jindřichov, horní konec 12:50 13:50 14:50 15:50 16:50 17:50 18:50 19:50 (25 min, typed 49); Jindřichov, horní konec → autobusová stanice 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20 (23 min, typed 19).
- Real trips 12:00–20:00: 9; within 3 minutes of a slot 7, within 10 7; further: 12:20 autobusová stanice → Jindřichov, horní konec (30 min); 12:50 Jindřichov, horní konec → autobusová stanice (30 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 1 bus.

### 535

The day has 21 trips in this time, eleven of them short ones around Hustopeče, Milotice and Bělotín. Hranice – Vysoká 3 / 3 and short trips, Nejdek 4 / 3: every 120 each. Poruba has 7 real calls: 536 calls there on the way out and this line on the way back (Vysoká – Poruba as the real 16:20, Poruba – Hustopeče as the 14:25), 4 / 4, no bus more. Trips 19, 22, 39 and 40 run only in even weeks and are not counted.

- Draft: 535 (every 480, 2 rows, 2 b), 535 Poruba (every 480, 2 rows, 1 b), 535 Nejdek (every 240, 2 rows, 2 b).
- **535**, every 120, 1 bus: autobusová stanice → Hustopeče nad Bečvou, Vysoká, točna 12:47 14:47 16:47 18:47 (52 min, typed 106); Hustopeče nad Bečvou, Vysoká, točna → autobusová stanice 13:41 15:41 17:41 19:41 (51 min, typed 40).
- **535 Nejdek**, every 120, 1 bus: autobusová stanice → Bělotín, Nejdek, svatý Jan Nepomucký 12:29 14:29 16:29 18:29 (35 min, typed 88); Bělotín, Nejdek, svatý Jan Nepomucký → autobusová stanice 13:06 15:06 17:06 19:06 (25 min, typed 5).
- Real trips 12:00–20:00: 21; within 3 minutes of a slot 7, within 10 9; further: 12:10 Hustopeče nad Bečvou, náměstí → Hustopeče nad Bečvou, Poruba, točna (20 min); 12:50 Hustopeče nad Bečvou, Poruba, točna → Hustopeče nad Bečvou, náměstí (55 min); 12:55 Hustopeče nad Bečvou, náměstí → Hustopeče nad Bečvou, Vysoká, točna (32 min); 13:03 Hustopeče nad Bečvou, Vysoká, točna → autobusová stanice (38 min); 14:15 Milotice nad Bečvou, E-TECHNIK → Hustopeče nad Bečvou, Poruba, točna (44 min); 14:25 Hustopeče nad Bečvou, Poruba, točna → autobusová stanice (34 min); 15:27 Hustopeče nad Bečvou, Vysoká, točna → Špičky, točna (14 min); 15:45 Špičky, točna → Hustopeče nad Bečvou, Poruba, točna (11 min); 16:55 Hustopeče nad Bečvou, Poruba, točna → Hustopeče nad Bečvou, náměstí (56 min); 17:05 Hustopeče nad Bečvou, Vysoká, točna → autobusová stanice (36 min); 17:20 Bělotín, Nejdek, svatý Jan Nepomucký → Bělotín, střed (14 min); 19:35 Bělotín, střed → Bělotín, Nejdek, svatý Jan Nepomucký (44 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 5 buses.

### 536

Real 4 / 4 from and to Hranice: every 120 by the longest real road (the 17:05 out, the 18:05 back) serves Hluzov 4 / 4 (real 3 / 3) and Poruba on the way out, one bus, 108 minutes of running in 120. The school bus Skalička – Milotice (13:20, 14:15) is a line of its own: with it Černotín has its five each way.

- Draft: 536 (every 480, 2 rows, 1 b), 536 Hluzov (every 480, 2 rows, 1 b), 536 Milotice (every 480, 2 rows, 1 b).
- **536**, every 120, 1 bus: autobusová stanice → Hustopeče nad Bečvou, Vysoká, točna 13:03 15:03 17:03 19:03 (60 min, typed 2); Hustopeče nad Bečvou, Vysoká, točna → autobusová stanice 12:07 14:07 16:07 18:07 (48 min, typed 66).
- **536 Skalička**, every 480, 1 bus: Skalička, točna → Milotice nad Bečvou, E-TECHNIK 13:20 (28 min, typed 259); Milotice nad Bečvou, E-TECHNIK → Skalička, točna 14:15 (27 min, typed 314).
- Real trips 12:00–20:00: 10; within 3 minutes of a slot 5, within 10 5; further: 13:25 autobusová stanice → Milotice nad Bečvou, E-TECHNIK (22 min); 13:45 autobusová stanice → Hustopeče nad Bečvou, Vysoká, točna (42 min); 14:24 Hustopeče nad Bečvou, Vysoká, točna → autobusová stanice (17 min); 14:50 autobusová stanice → Černotín, Hluzov, točna (13 min); 15:15 Černotín, Hluzov, točna → autobusová stanice (37 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 4 buses.

### 537

Real 4 / 3 with Hranice; at Rouské six towards Všechovice, counting the 11:50 from Hranice and a school trip of 5 minutes, and four back: every 80 (6 / 6) to Provodovice, one bus, on the real 15:15, 15:55 and 17:15. Every 120 would give Rouské four.

- Draft: 537 (every 480, 2 rows, 2 b), 537 Provodovice (every 480, 2 rows, 1 b).
- **537**, every 80, 1 bus: autobusová stanice → Provodovice, rozcestí 12:36 13:56 15:16 16:36 17:56 19:16 (35 min, typed 55); Provodovice, rozcestí → autobusová stanice 13:13 14:33 15:53 17:13 18:33 19:53 (35 min, typed 12).
- Real trips 12:00–20:00: 9; within 3 minutes of a slot 3, within 10 5; further: 14:15 autobusová stanice → Všechovice (19 min); 14:49 Všechovice → Rouské, náves (12 min); 14:54 Rouské, náves → Všechovice (32 min); 18:45 autobusová stanice → Všechovice (31 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 538

Real 4 / 5: every 90, one bus.

- Draft: 538 (every 480, 2 rows, 1 b).
- **538**, every 90, 1 bus: autobusová stanice → Horní Újezd, točna 13:12 14:42 16:12 17:42 19:12 (40 min, typed 11); Horní Újezd, točna → autobusová stanice 12:27 13:57 15:27 16:57 18:27 19:57 (40 min, typed 56).
- Real trips 12:00–20:00: 9; within 3 minutes of a slot 2, within 10 4; further: 13:00 Horní Újezd, točna → autobusová stanice (33 min); 13:50 autobusová stanice → Malhotice, náves (38 min); 15:01 Všechovice → autobusová stanice (36 min); 15:40 Horní Újezd, točna → autobusová stanice (13 min); 18:40 autobusová stanice → Horní Újezd, točna (32 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 539

Real 6 / 6, and 6 / 7 at Valšovice with the one trip of town line 2: together every 60 (8), as every 80 gives six; 2 buses either way. Two real trips go by Býškovice, DESTA (15:55, back 12:55): one of the two lines runs that road, so Soběchleby and Býškovice keep their direct bus. All real buses but one are within 10 minutes of a slot.

- Draft: 539 (every 240, 2 rows, 2 b), 539 Rakov (every 240, 2 rows, 2 b).
- **539**, every 120, 1 bus: autobusová stanice → Soběchleby, kostel 12:50 14:50 16:50 18:50 (40 min, typed 109); Soběchleby, kostel → autobusová stanice 12:00 14:00 16:00 18:00 (40 min, typed 59).
- **539 Býškovice**, every 120, 1 bus: autobusová stanice → Soběchleby, kostel 13:50 15:50 17:50 19:50 (48 min, typed 49); Soběchleby, kostel → autobusová stanice 12:55 14:55 16:55 18:55 (45 min, typed 114).
- Real trips 12:00–20:00: 12; within 3 minutes of a slot 3, within 10 11; further: 14:30 autobusová stanice → Rakov, restaurace (20 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 928

Real 7 / 6 in Partutovice, 5 / 4 to Spálov: together every 60, 2 buses, one line by each of the two real roads (Luboměř pod Strážnou has two real buses out of this line). Every 80 with one bus would give six.

- Draft: 928 (every 480, 2 rows, 2 b), 928 Partutovice (every 240, 2 rows, 2 b).
- **928**, every 120, 1 bus: autobusová stanice → Spálov, obecní úřad 12:05 14:05 16:05 18:05 (37 min, typed 64); Spálov, obecní úřad → autobusová stanice 13:05 15:05 17:05 19:05 (30 min, typed 4).
- **928 Luboměř**, every 120, 1 bus: autobusová stanice → Spálov, obecní úřad 13:05 15:05 17:05 19:05 (50 min, typed 4); Spálov, obecní úřad → autobusová stanice 12:05 14:05 16:05 18:05 (30 min, typed 64).
- Real trips 12:00–20:00: 13; within 3 minutes of a slot 1, within 10 7; further: 12:20 autobusová stanice → Spálov, obecní úřad (15 min); 13:40 autobusová stanice → Spálov, obecní úřad (25 min); 14:20 Spálov, obecní úřad → autobusová stanice (15 min); 14:40 autobusová stanice → Partutovice, horní konec (25 min); 16:50 autobusová stanice → Spálov, obecní úřad (15 min); 17:45 Spálov, obecní úřad → autobusová stanice (20 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 929

Only the trips of licence 920929. Hranice – Odry 1 / 1 and Odry – Polom 3 / 2, exact; the two trips to Polom that start in Bělotín start in Odry, so that both rows have three. Two buses.

- Draft: 929 (every 480, 7 rows, 1 b).
- **929**, every 480, 1 bus: autobusová stanice → Odry 15:35 (31 min, typed 394); Odry → autobusová stanice 16:08 (27 min, typed 427).
- **929 Polom**, every 480, 1 bus: Odry → Polom, rozcestí k železniční stanici 18:50 12:22 14:35 (41 min, typed 109 201 334); Polom, rozcestí k železniční stanici → Odry 19:33 13:05 15:18 (28 min, typed 152 244 377).
- Real trips 12:00–20:00: 6; within 3 minutes of a slot 4, within 10 5; further: 19:10 Bělotín, střed → Bělotín, střed (no slot). Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

### 949

Real 6 / 4 at Skalička: every 90, one bus.

- Draft: 949 (every 240, 2 rows, 2 b), 949 Kelč (every 240, 2 rows, 2 b).
- **949**, every 90, 1 bus: autobusová stanice → Dolní Těšice, Obecní úřad 13:20 14:50 16:20 17:50 19:20 (40 min, typed 19); Dolní Těšice, Obecní úřad → autobusová stanice 12:35 14:05 15:35 17:05 18:35 (42 min, typed 64).
- Real trips 12:00–20:00: 10; within 3 minutes of a slot 1, within 10 5; further: 12:05 autobusová stanice → Dolní Těšice, Obecní úřad (15 min); 13:00 autobusová stanice → Skalička, točna (20 min); 13:50 autobusová stanice → Kelč (30 min); 14:33 Kelč → autobusová stanice (23 min); 18:50 autobusová stanice → Dolní Těšice, Obecní úřad (30 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 950

Real 4 / 3 from and to Hranice, 4 / 3 at Bystřice: every 120, one bus.

- Draft: 950 (every 240, 2 rows, 2 b).
- **950**, every 120, 1 bus: autobusová stanice → Bystřice pod Hostýnem 12:59 14:59 16:59 18:59 (45 min, typed 118); Bystřice pod Hostýnem → autobusová stanice 12:08 14:08 16:08 18:08 (43 min, typed 67).
- Real trips 12:00–20:00: 9; within 3 minutes of a slot 3, within 10 5; further: 12:40 autobusová stanice → Býškovice, DESTA (19 min); 13:25 Býškovice, DESTA → autobusová stanice (57 min); 16:25 Býškovice, DESTA → Bystřice pod Hostýnem (56 min); 16:50 Bystřice pod Hostýnem → autobusová stanice (42 min). Typed each on its own minutes, with at least 2 minutes to turn, they would need 3 buses.

### 920930

Přerov – Opava 1 / 1 and Přerov – Hranice 2 / 2: exact. The Hranice line has a third round (11:00 and 12:20), because the real 12:20 from Hranice is the 10:50 from Opava, a second departure there; it needs no bus more. Two real buses can do it all if one runs on in Přerov from the short to the long trip (15:05, 15:25); typed apart the two lines need three.

- Draft: 920930 (every 480, 4 rows, 1 b), 920930 Opava (every 480, 4 rows, 1 b).
- **930 Opava**, every 480, 1 bus: autobusové nádraží → Opava, Východní nádraží 15:25 (124 min, typed 384); Opava, Východní nádraží → autobusové nádraží 18:10 (125 min, typed 69).
- **930 Hranice**, every 480, 2 buses: autobusové nádraží → autobusová stanice 17:40 19:00 14:45 (55 min, typed 39 119 344); autobusová stanice → autobusové nádraží 16:35 12:20 14:10 (55 min, typed 199 309 454).
- Real trips 12:00–20:00: 6; within 3 minutes of a slot 6, within 10 6. Typed each on its own minutes, with at least 2 minutes to turn, they would need 2 buses.

## Left out

- 925111: Evening line, three trips between 19:00 and 20:00 (Kozlovice – bus station – Předmostí – Dluhonice). Its stops are on 101, 104, 105, 510 and 511, which here run through the evening; the direct ride from Kozlovice and Kopaniny to Dluhonice needs a change.
- 926005: Three trips from Lhotka to the bus station, probably the bus that comes to Lhotka as line 2. They are on MHD Hranice 2.
- 926006: ARRIVA's town line, one trip to the old people's home (13:40) and back (14:05) in the afternoon. MHD Hranice 4 runs there every hour.
- 926007: Transdev's line 7: bus station – home – Schäfer 14:20, Schäfer – bus station 14:45, Schäfer – home – Albert 16:08, bus station – home 18:45 and two hops of 2 minutes to Schäfer. MHD Hranice 3, 4 and 8 serve every stop, and 8 runs more often for it; between the bus station and Nová ulice there are 16 or 17 buses an afternoon each way instead of 19.
- 926013: One trip each way of line 3 under another number: 13:28 from Slavíč and 19:14 from Struhlovsko. They are on MHD Hranice 3.
- 927007: ARRIVA's line 7: bus station – Schäfer 13:44, a round by CVH 14:02, Schäfer – CVH – bus station 14:07. MHD Hranice 3 and 4 serve every stop.

## Stops with a reason

- Biskupice, hřbitov: On this page only the real 403 of 16:10 from Prostějov to Tovačov stops there. 404 Biskupice (Prostějovsko) stops there on its way to Tovačov and Přerov, 14:15 from Prostějov.
- Klopotovice: On this page only the real 403 of 16:10 from Prostějov to Tovačov stops there. 404, 404 Biskupice and 405 (Prostějovsko) stop there.
- Ivaň, rozcestí: On this page only the real 403 of 16:10 from Prostějov to Tovačov stops there. 404 (Prostějovsko) stops there, 12:45 from Prostějov, and 404 Biskupice on its way back.
- Tovačov, Prostějovská: On this page only the real 403 of 16:10 from Prostějov to Tovačov stops there. 404, 404 Biskupice and 405 (Prostějovsko) stop there.
- Olomouc, autobusové nádraží: The real 512 of 13:58 ends there and the 15:35 starts there, 6 minutes from the main station, where 512 ends here.
- Lipník nad Bečvou, Trnávka: Three real trips of 520 between Lipník and Dolní Újezd stop there (14:12, 14:18 and 16:33). 345 (Olomoucko) stops there all afternoon.
- Lipník nad Bečvou, Loučka, hřbitov: One real trip of 520 stops there, at 19:14 (18:45 from Lipník). Loučka, škola is on 519, 520 and 521.
- Potštát, škola: The real 12:35 from Hranice and one school trip to Boškov (15:50, 4 minutes) call there, 3 minutes from the bus station.
- Milotice nad Bečvou, u kaple: A stop on one school trip of 535 (15:45 from Špičky). Milotice, E-TECHNIK is on 535 and 536.

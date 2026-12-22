# Method check, Hradec Králové (city page), 22 Dec 2026

The record of the design in `authoring/set_lines.py`; it replaces `method-check-2026-12-12.md`. Timetable: CIS JŘ bus and city-transport exports of 22 Dec 2026, trips of Tue 12 Jan 2027, all 40 DPMHK licences with a trip that day (`scope.json`). Rules: `kb/rules/city-fleet-sheets.md` (each line at its own busiest two hours of 13:00–18:00, 15:00–17:00 where that is within one departure; every terminus a loop, typed = real − 61, mod the interval; depot, school and single extra trips listed) and the 22 Dec rules (a card quick to type, buses about as many as really). Written by `authoring/write_method_check.py`.

## Totals

| | 12 Dec draft | now |
|---|---|---|
| Cards | 24 | 24 |
| Simutrans lines | 34 | 35 |
| Rows with a timetable | 66 | 70 |
| Typed values (Offset + Also at) | 89 | 72 |
| Vehicles | 78 | 74 |
| of them trolleybuses | 22 | 22 |
| Lines every 480 | 1 | 1 |

On the road at once from 15:00 to 17:00 (without the waits at the ends): up to 19 trolleybuses and 41 buses; typed 22 and 52 with the waits.

## Every row

| Simutrans line | Every | Entry → end | Real minutes of the slots | Typed (Offset, Also at) | Running time | Buses | Model window: real / typed | 12:00–20:00: real / typed |
|---|---|---|---|---|---|---|---|---|
| 1 | 60 | Terminál HD → Nový Hradec Králové | :14 :54 | 13, 53 | 20 | 2 | 4 / 4 (15:00–17:00) | 16 / 16 |
|  |  | Nový Hradec Králové → Terminál HD | :27 :47 | 26, 46 | 21 |  | 4 / 4 (15:00–17:00) | 16 / 16 |
| 1 Kluky | 60 | Terminál HD → Kluky, planetárium | :34 | 33 | 23 | 1 | 2 / 2 (15:00–17:00) | 7 / 8 |
|  |  | Kluky, planetárium → Terminál HD | :04 | 3 | 24 |  | 2 / 2 (15:00–17:00) | 8 / 8 |
| 2 | 20 | Terminál HD → Nový Hradec Králové | :04 :24 :44 | 3 | 24 | 3 | 6 / 6 (15:00–17:00) | 23 / 24 |
|  |  | Nový Hradec Králové → Terminál HD | :16 :36 :56 | 15 | 24 |  | 6 / 6 (15:00–17:00) | 23 / 24 |
| 3 | 30 | Slezské Předměstí, Cihelna → Kukleny, Albert | :14 :44 | 13 | 28 | 5 | 4 / 4 (15:00–17:00) | 15 / 16 |
|  |  | Kukleny, Albert → Slezské Předměstí, Cihelna | :24 :54 | 23 | 28 |  | 4 / 4 (15:00–17:00) | 16 / 16 |
|  |  | Slezské Předměstí, Cihelna → Plačice | :29 :59 | 28 | 30 |  | 4 / 4 (15:00–17:00) | 14 / 16 |
|  |  | Plačice → Slezské Předměstí, Cihelna | :05 :35 | 4 | 32 |  | 4 / 4 (15:00–17:00) | 14 / 16 |
| 4 | 30 | Terminál HD → Pod Strání | :00 :30 | 29 | 21 | 2 | 4 / 4 (15:00–17:00) | 16 / 16 |
|  |  | Pod Strání → Terminál HD | :06 :36 | 5 | 21 |  | 4 / 4 (15:00–17:00) | 16 / 16 |
| 6 | 20 | Terminál HD → Slezské Předměstí, Cihelna | :11 :31 :51 | 10 | 17 | 2 | 6 / 6 (13:10–15:10) | 10 / 24 |
|  |  | Slezské Předměstí, Cihelna → Terminál HD | :12 :32 :52 | 11 | 16 |  | 5 / 6 (13:10–15:10) | 8 / 24 |
| 7 | 15 | Terminál HD → Malšovice, U Čechů | :07 :22 :37 :52 | 6 | 16 | 3 | 8 / 8 (14:10–16:10) | 26 / 32 |
|  |  | Malšovice, U Čechů → Terminál HD | :12 :27 :42 :57 | 11 | 16 |  | 8 / 8 (14:10–16:10) | 27 / 32 |
| 21 | 40 | Plachta, U Parku → Plachta, U Parku | 15:20 | 19 | 27 | 1 | 3 / 3 (15:00–17:00) | 12 / 12 |
| 27 | 20 | Pod Strání → Slezské Předměstí, Cihelna | :00 :20 :40 | 19 | 23 | 3 | 7 / 6 (13:50–15:50) | 21 / 24 |
|  |  | Slezské Předměstí, Cihelna → Pod Strání | :06 :26 :46 | 5 | 22 |  | 7 / 6 (13:50–15:50) | 21 / 24 |
| 5 Slatina | 72 | Terminál HD → Slatina | 15:58 | 33 | 27 | 1 | 2 / 1 (15:10–17:10) | 7 / 7 |
|  |  | Slatina → Terminál HD | 15:17 | 64 | 28 |  | 2 / 2 (15:10–17:10) | 7 / 6 |
| 5 Divec | 72 | Terminál HD → Divec | 15:21 | 68 | 32 | 1 | 2 / 2 (15:10–17:10) | 5 / 6 |
|  |  | Divec → Terminál HD | 15:57 | 32 | 33 |  | 2 / 2 (15:10–17:10) | 5 / 7 |
| 8 | 60 | Terminál HD → Malšovice, U Střelnice | :23 | 22 | 21 | 1 | 2 / 2 (12:00–14:00) | 2 / 8 |
|  |  | Malšovice, U Střelnice → Terminál HD | :49 | 48 | 21 |  | 2 / 2 (12:00–14:00) | 2 / 8 |
| 9 | 60 | Terminál HD → Lesní hřbitov | :01 | 0 | 28 | 4 | 3 / 2 (15:00–17:00) | 7 / 8 |
|  |  | Lesní hřbitov → Terminál HD | :35 | 34 | 29 |  | 2 / 2 (15:00–17:00) | 7 / 8 |
|  |  | Terminál HD → Malšovice, U Střelnice | :21 | 20 | 25 |  | 2 / 2 (15:00–17:00) | 10 / 8 |
|  |  | Malšovice, U Střelnice → Terminál HD | :57 | 56 | 27 |  | 2 / 2 (15:00–17:00) | 10 / 8 |
|  |  | Terminál HD → Malšovice, U Střelnice | :41 | 40 | 25 |  | 1 / 2 (15:00–17:00) | 6 / 8 |
|  |  | Malšovice, U Střelnice → Terminál HD | :17 | 16 | 27 |  | 2 / 2 (15:00–17:00) | 6 / 8 |
| 9 Industriální park | 60 | Terminál HD → Industriální park Plotiště | :33 | 32 | 7 | 1 | 2 / 2 (15:00–17:00) | 4 / 8 |
|  |  | Industriální park Plotiště → Terminál HD | :45 | 44 | 9 |  | 2 / 2 (15:00–17:00) | 4 / 8 |
| 10 | 30 | Terminál HD → Plotiště nad Labem, Říčařova | :19 :49 | 18 | 14 | 2 | 4 / 4 (15:00–17:00) | 8 / 16 |
|  |  | Plotiště nad Labem, Říčařova → Terminál HD | :08 :38 | 7 | 14 |  | 3 / 4 (15:00–17:00) | 8 / 16 |
| 10 Industriální park | 480 | Terminál HD → Industriální park Plotiště | 14:58 | 357 | 17 | 1 | 0 / 0 (15:00–17:00) | 1 / 1 |
|  |  | Industriální park Plotiště → Terminál HD | 15:21 | 380 | 16 |  | 1 / 1 (15:00–17:00) | 1 / 1 |
| 11 | 30 | Terminál HD → Terminál HD | :24 :54 | 23 | 52 | 2 | 4 / 4 (15:00–17:00) | 12 / 16 |
| 12 | 30 | Březhrad → Slezské Předměstí, Cihelna | :14 :44 | 13 | 34 | 3 | 5 / 4 (15:00–17:00) | 19 / 16 |
|  |  | Slezské Předměstí, Cihelna → Březhrad | :09 :39 | 8 | 31 |  | 3 / 4 (15:00–17:00) | 19 / 16 |
| 12 Kingspan | 30 | Březhrad → Kingspan | :01 :31 | 0 | 35 | 3 | 3 / 4 (15:00–17:00) | 9 / 16 |
|  |  | Kingspan → Březhrad | :21 :51 | 20 | 34 |  | 5 / 4 (15:00–17:00) | 9 / 16 |
| 13 | 30 | Terminál HD → Rusek, škola | :05 :35 | 4 | 25 | 2 | 4 / 4 (13:40–15:40) | 14 / 16 |
|  |  | Rusek, škola → Terminál HD | :04 :34 | 3 | 24 |  | 4 / 4 (13:40–15:40) | 14 / 16 |
| 14 | 20 | Jungmannova → Slezské Předměstí, Cihelna | :14 :34 :54 | 13 | 30 | 4 | 6 / 6 (14:00–16:00) | 11 / 24 |
|  |  | Slezské Předměstí, Cihelna → Jungmannova | :00 :20 :40 | 19 | 29 |  | 6 / 6 (14:00–16:00) | 13 / 24 |
| 15 | 40 | Lochenice → Letiště | 15:35 | 34 | 38 | 2 | 2 / 3 (15:00–17:00) | 8 / 12 |
|  |  | Letiště → Lochenice | 15:35 | 34 | 35 |  | 2 / 3 (15:00–17:00) | 8 / 12 |
| 15 Správčice | 40 | Předměřice nad Labem, Panelárna → Předměřice nad Labem, Panelárna | 15:15 | 14 | 39 | 2 | 4 / 3 (15:00–17:00) | 8 / 12 |
|  |  | Předměřice nad Labem, Panelárna → Předměřice nad Labem, Panelárna | 15:16 | 15 | 36 |  | 4 / 3 (15:00–17:00) | 7 / 12 |
| 16 | 60 | Roudnička → Stěžery, na růžku | :05 | 4 | 39 | 2 | 2 / 2 (15:00–17:00) | 6 / 8 |
|  |  | Stěžery, na růžku → Roudnička | :20 | 19 | 40 |  | 2 / 2 (15:00–17:00) | 7 / 8 |
| 16 Stěžírky | 120 | Roudnička → Stěžery, na růžku | 15:35 | 34 | 42 | 1 | 1 / 1 (15:00–17:00) | 1 / 4 |
|  |  | Stěžery, na růžku → Roudnička | 16:50 | 109 | 43 |  | 1 / 1 (15:00–17:00) | 2 / 4 |
| 16 Stěžírky out | 120 | Roudnička → Stěžery, na růžku | 16:35 | 94 | 42 | 1 | 1 / 1 (15:00–17:00) | 4 / 4 |
|  |  | Stěžery, na růžku → Roudnička | 15:50 | 49 | 40 |  | 1 / 1 (15:00–17:00) | 2 / 4 |
| 16 Kozlovka | 30 | Roudnička → Kozlovka | :20 :50 | 19 | 33 | 3 | 4 / 4 (15:00–17:00) | 11 / 16 |
|  |  | Kozlovka → Roudnička | :15 :45 | 14 | 33 |  | 4 / 4 (15:00–17:00) | 9 / 16 |
| 17 | 30 | Terminál HD → Terminál HD | :14 :44 | 13 | 55 | 2 | 4 / 4 (15:00–17:00) | 12 / 16 |
| 18 | 40 | Podzámčí → Podzámčí | 15:31 | 30 | 30 | 1 | 3 / 3 (13:10–15:10) | 7 / 12 |
| 18 Vysoká | 40 | Vysoká nad Labem → Vysoká nad Labem | 15:03 | 2 | 46 | 2 | 3 / 3 (13:10–15:10) | 9 / 12 |
| 19 | 30 | Terminál HD → Terminál HD | :28 :58 | 27 | 38 | 2 | 4 / 4 (13:00–15:00) | 6 / 16 |
| 23 | 20 | Pod Strání → Slezské Předměstí, Cihelna | :08 :28 :48 | 7 | 23 | 3 | 6 / 6 (15:00–17:00) | 21 / 24 |
|  |  | Slezské Předměstí, Cihelna → Pod Strání | :16 :36 :56 | 15 | 21 |  | 6 / 6 (15:00–17:00) | 21 / 24 |
| 24 | 20 | Terminál HD → Pod Strání | :09 :29 :49 | 8 | 19 | 3 | 7 / 6 (15:00–17:00) | 23 / 24 |
|  |  | Pod Strání → Terminál HD | :14 :34 :54 | 13 | 21 |  | 7 / 6 (15:00–17:00) | 23 / 24 |
| 25 | 60 | Podzámčí → Truhlářská | :22 | 21 | 25 | 1 | 3 / 2 (15:00–17:00) | 10 / 8 |
|  |  | Truhlářská → Podzámčí | :51 | 50 | 26 |  | 2 / 2 (15:00–17:00) | 11 / 8 |
| 25 Letiště | 60 | Podzámčí → Letiště | :52 | 51 | 31 | 2 | 2 / 2 (15:00–17:00) | 5 / 8 |
|  |  | Letiště → Podzámčí | :27 | 26 | 31 |  | 3 / 2 (15:00–17:00) | 5 / 8 |

A real trip counts at the row whose slot is nearest. The pattern of the busiest hours runs all day in the game, so most lines run more often than really outside them.

## Each public line on its main road, 12:00–20:00

| Line | Between | Real / typed out | Real / typed back |
|---|---|---|---|
| 1 | Terminál HD → Hlavní nádraží | 23 / 24 | 24 / 24 |
| 2 | Terminál HD → Hlavní nádraží | 23 / 24 | 24 / 24 |
| 3 | Hlavní nádraží → ZVU | 30 / 32 | 31 / 32 |
| 4 | Terminál HD → Hlavní nádraží | 16 / 16 | 17 / 16 |
| 6 | Terminál HD → Hlavní nádraží | 10 / 24 | 9 / 24 |
| 7 | Terminál HD → Hlavní nádraží | 27 / 32 | 30 / 32 |
| 21 | Komenského → Magistrát města | 11 / 12 | one way round |
| 27 | Průmyslová škola → Pyrám | 23 / 24 | 24 / 24 |
| 5 | Terminál HD → Hlavní nádraží | 12 / 13 | 12 / 13 |
| 8 | Terminál HD → Hlavní nádraží | 2 / 8 | 3 / 8 |
| 9 | Fakultní nemocnice → Fakultní nemocnice UK | 23 / 24 | 24 / 24 |
| 9 Industriální park | Na Okrouhlíku → nadjezd | 4 / 8 | 4 / 8 |
| 10 | Kydlinovská → Meliorace | 12 / 17 | 12 / 17 |
| 11 | Parlament → Podhůří | 12 / 16 | one way round |
| 12 | Hlavní nádraží → OD TESCO a ATRIUM | 29 / 32 | 29 / 32 |
| 13 | Terminál HD → … | 15 / 16 | 17 / 16 |
| 14 | Sever střed → Dům L | 19 / 24 | 19 / 24 |
| 15 | Terminál HD → Na Okrouhlíku | 16 / 24 | 17 / 24 |
| 16 | Hlavní nádraží → ZVU | 23 / 32 | 22 / 32 |
| 17 | Parlament → Ostravská | 12 / 16 | one way round |
| 18 | Komenského → Magistrát města | 19 / 24 | one way round |
| 19 | FN Neurologická klinika → FN Pavilon profesora Bašteckého | 8 / 16 | one way round |
| 23 | Třebeš, školka → Příčná | 21 / 24 | 22 / 24 |
| 24 | Fakultní nemocnice UK → U Dvora | 23 / 24 | 24 / 24 |
| 25 | Alessandria → Poliklinika 2 | 16 / 16 | 15 / 16 |

## The passenger’s side: waits at every pair of stops

`scripts/08_waits.py`: the mean wait of somebody who comes at any minute, all lines of the page together, real / typed.

| Hours | Pairs of stops | Mean wait, min | Departures | Pairs that wait 3 min or more longer |
|---|---|---|---|---|
| 15:00–17:00 | 454 | 14.1 / 11.4 | 4086 / 4334 | Svinary, Křižovatka Běleč → Podhůří 15 → 60; Podhůří → Svinary, Křižovatka Běleč 19 → 60; Na občinách → Hradecký jezdecký klub 24 → 30; Hradecký jezdecký klub → Zděná bouda 24 → 30; Zděná bouda → Lesní hřbitov 24 → 30; Alessandria → Poliklinika 2 12 → 17; Lesní hřbitov → Zděná bouda 26 → 30; Zděná bouda → Hradecký jezdecký klub 26 → 30; Tesla → Na kotli 13 → 17; Hradecký jezdecký klub → Na občinách 26 → 30; Štefcova → Mrštíkova 13 → 17 |
| 14:00–16:00 | 460 | 13.7 / 11.7 | 4328 / 4334 | Svinary, Křižovatka Běleč → Podhůří 29 → 60; Pouchov, U Lupínků → Letiště 19 → 30; Letiště → Pouchov, U Lupínků 21 → 30; Stěžery, kostel → Stěžery, zastávka 15 → 22; Stěžery, zastávka → Stěžery, Charbuzice, křižovatka 15 → 22; Industriální park Plotiště → ČKD - Plotiště 17 → 22; ČKD - Plotiště → nadjezd 25 → 30; Ferona → Kladská 10 → 14; Stěžery, zastávka → Stěžery, kostel 25 → 30; Stěžery, Charbuzice, křižovatka → Stěžery, zastávka 25 → 30; Kladská → Ferona 11 → 14; Štefcova → Mrštíkova 13 → 17; Stěžery, na růžku → Stěžery, kostel 11 → 14; Tesla → Na kotli 13 → 17; Předměřice nad Labem, Panelárna → Předměřice nad Labem, Na Staré 16 → 20 |
| 13:00–18:00 | 465 | 16.2 / 12.3 | 9969 / 10823 | Podhůří → Svinary, Křižovatka Běleč 36 → 60; Svinary, Křižovatka Běleč → Podhůří 38 → 60; Na Plachtě → Palachova 50 → 60; Palachova → Na Plachtě 52 → 60 |

The pairs that wait longer, with the reason: Podhůří ↔ Křižovatka Běleč (only the direct way: 11 and 17 go by Podhůrská between them here), Lesní hřbitov (three real buses at uneven gaps against one an hour), 25 (its two ends change during the afternoon), Na Plachtě ↔ Palachova (the 27s to Nový Hradec Králové, listed), Kladská ↔ Ferona and Letiště before 16:00 (all 12s to Kingspan and most 25s to Letiště then).

## Joins and turns onto another line

DPMHK's timetables hold no run-on note (`registers/HKK/through.tsv` has none of its lines). So a join is a *switching* one, where everyone gets off, and is typed only where it saves a vehicle and fits in a few rows.

| Join | Evidence | Joined | Apart | Decision |
|---|---|---|---|---|
| 10 with 11 at Terminál HD | Timetable: 11 comes in 3, 3, 6, 6, 6 and 6 minutes before a 10 leaves (15:16–17:43), 10 comes in 2 to 4 minutes before an 11 leaves at 14:20, 14:52, 15:52, 16:22 and 16:52; alone, a bus of 10 stands 27 minutes at Terminál HD after 28 minutes of driving. Against it: no vehicle was seen changing over, tonight 115 stayed on 10 and 191 on 11 (two number groups, perhaps two types), and after 16:52 the chain breaks. | 3, three rows, turns of 5, 2 and 3 minutes | 2 + 2 | Apart: a pair nobody has seen stays apart (coordinator). One sentence under To check. The log of 23 Dec decides: that day 10 and 11 run nearly the timetable of 12 Jan |
| 3 Kukleny, Albert with 3 Plačice at Cihelna | One public line; every trolleybus turns at Cihelna in 7 minutes and leaves for the other end. | 5, four rows | 3 + 3 | One line |
| 9 Lesní hřbitov with 9 Malšovice at Terminál HD | One public line; from either end a bus comes in 17 minutes before the next 9 leaves, whichever end that goes to. | 4, six rows with one value each | 2 + 3 | One line; two lines every 40 are under To check |
| 16 to Stěžery by two roads | One public line between the same ends. Out in turn by zastávka and by Stěžírky; back all but two (14:10, 16:54) by zastávka. | 3, four rows every 60, but then every second bus goes back by Stěžírky and zastávka has two buses towards the centre from 15:00 to 17:00 for really four | 2 + 1 + 1, six rows | Three plain lines (review): 16, 16 Stěžírky, 16 Stěžírky out |
| 9 with 24 at Terminál HD | Timetable: 9 comes in 5 minutes before a 24 leaves (:04 → :09), 24 comes in 6 minutes before a 9 leaves (:15 → :21), nearly all afternoon; on their own lines they wait 17 and 14. No proof: the few evening turns on the map (22 Dec) stay on the line. | 6, as two lines of four rows (24 + 9 to each end every 40) or one of eight | 4 + 3 | Apart. If the log of 23 Dec shows the buses changing over in the afternoon, the join saves one |
| 9 with its trips to Industriální park | The trips lie in the 17 minutes 9 stands at Terminál HD, but then another bus has to take the next 9. | 5 | 4 + 1 | Apart |
| 10 with 9 Industriální park, 9 with 10 Industriální park | One bus could go 14:33 – 14:54 (9), 14:58 – 15:37 (10), 15:49 – 16:22 (10), 16:27 – 16:46 (9), 16:49 (10). Once each. | – | – | Apart: a one-off, more than four rows |
| 24 → 23 at Pod Strání, 1 → 2 at Nový Hradec Králové | 0 and 2 minutes, but one way only; the other way the waits are 17 and 19, so nothing is saved. | the same | the same | Apart |
| 18 from Podzámčí with 18 from Vysoká; 25 to both ends | The real buses do change ends. | 3; 3 | 1 + 2; 1 + 2 | A tie, so apart: every row is a plain line |
| 5 to both ends | The real buses change ends. | 2 | 1 + 1 | A tie, apart |

`scripts/07_turns.py [date] [--from 13:00 --to 18:00] [--all] [--lines]` reads the turns from the map log: in it the route number is line and path (24001 out, 24002 back), not a vehicle duty (two vehicles carry the same one at once), and the trip number is the departure time (2032 = 20:32).
Only the vehicle number ties trips together.

## Hand decisions, line by line

- **1, 2, 3, 4, 7, 13, 17, 21, 23, 24**: the real minutes, exact in the model window (23 at 16:45 is 3 minutes off).
- **6**: the rule's own window 13:10–15:10; Cihelna has no 14:52 any more. **8**: a daytime line, its last hours 12:00–14:00. **19**: 13:00–15:00, as many departures as 13:50–15:50, where one of them is the bus from the hospital to Cihelna. **14**: 14:00–16:00, as many as 14:30–16:30, and all twelve exact.
- **27**: the rule's window 13:50–15:50; from 14:20 on every 20 within 2 minutes, before that two extra departures. The five trips to or from Nový Hradec Králové (three and two) and the two from Alessandria stay named.
- **5**: real gaps 64 to 85 minutes to each end. Every 72 divides the day, is within 5 minutes from 15:00 to 17:10 and needs one bus an end; the draft typed three real round trips every 240 minutes with 3 buses. The two ends are set half a period apart.
- **9**: 15:00–17:00 by the rule. Two of three buses to Malšovice, one to Lesní hřbitov is also the share of the whole day (from Terminál HD 12:00–20:00 16 and 7). 11 of 12 slots exact.
- **9 Industriální park**: new in this timetable, four trips each way 13:00–19:00 (two of them parts of longer trips of 9), so a branch by the rule. Every 60 at the minutes two of three trips have.
- **10**: 15:00–17:00 by the rule; Říčařova 15:08 has no bus. **10 Industriální park**: Kotrčova has no other bus, so the one afternoon trip each way is typed exactly every 480.
- **11 and 17** go by Podhůrská, as the 13:54, 14:24 and 14:54 of 11 and the 13:01, 13:40 and 14:10 of 17 do: no other line has the stop, three real buses each way 13:00–19:00. 11 needs 52 instead of 49 minutes, 17 55 instead of 52; no bus more, 8 and 5 minutes at Terminál HD.
- **12**: Hlavní nádraží has a bus exactly every 15 minutes, :04 and :08; only the end changes during the afternoon. 15:00–16:30 is the half with every second one to Kingspan. Long form to Březhrad for all, because turning some at TESCO Březhrad saves no bus. By WLC towards the centre, the only afternoon service of that stop.
- **15**: no repeating minute at any stop. At Terminál HD the real line has six departures each way in two hours, every 14 to 25 minutes. Two lines every 40 minutes, the four offsets set together: from Lochenice 15:35 and 16:15 (real 15:35, 16:16), from Panelárna 15:55 (real), from Letiště 15:35 (real).
  Towards Letiště Terminál HD gets 15:15, 15:31, 15:55, 16:11, 16:35, 16:51 (real 15:17, 15:37, 15:55, 16:11, 16:36, 16:56), towards Plotiště 15:12, 15:38, 15:52, 16:18, 16:32, 16:58 (real 15:12, 15:27, 15:52, 16:14, 16:30, 16:44). The whole round serves Správčice and Obalovna, which have no other bus, both ways
  (real 13:00–19:00 five each way, typed nine). The draft's three lines every 120 were exact, but lumpy, left the 15:21 and the 15:52 out and needed 6 buses; really five are on the road.
- **16**: the regular timetable, which runs again since 18 Dec 2026. Without the short trips to and from Hlavní nádraží 14:00–16:00 and 15:00–17:00 have 17 departures each; 15:00–17:00 is taken, where the two roads to Stěžery alternate. Offsets set together: from Roudnička :05 and :35 to Stěžery, :20 and :50 to Kozlovka, back :20 and :50 and :15 and :45:
  every 15 minutes at Roudnička and Podzámčí, turns of 2 to 5 minutes at Roudnička. The :35 out goes by Stěžírky; back only the 16:50 (every 120) does, all others by zastávka. Stěžery, zastávka towards the centre: real 15:00, 15:30, 15:54, 16:23, typed 15:23, 15:53, 16:23 from 15:00 to 17:00; 13:00–19:00 real 8, typed 9. By Stěžírky towards the centre 13:00–19:00 real 2, typed 3.
  4 + 3 buses against the draft's 5 + 4; the real timetable needs 8 from 15:00 to 17:00.
- **18**: by the rule 13:10–15:10 (six rounds from Podzámčí in two hours, so every 20). The offsets are those of 14:13–17:13, where all nine real rounds are within 6 minutes of a slot; in the window itself 13:15, 13:31 and 14:00 are 11 to 16 minutes off. Line 20's two afternoon trips are covered by it.
- **25**: every 30 minutes at Podzámčí; Letiště until 16:00, Truhlářská later, so one an hour to each. Back from Letiště :27 is the real 16:27. :15 was tried (it would halve the gaps of 41 and 19 minutes at Alessandria: wait there 14.5 instead of 16.5 minutes): the five real departures would be 82 minutes from the slots together instead of 78,
  and what 25's own road gains is lost between Pouchov, U Lupínků and Věkoše, Slávie, where 13 and 14 run; over the 21 pairs of stops of the way back the sum of the waits is the same. So it stays.

## Left out

- **20, 26, 51, 52**, the school lines (Š) and the extra lines (R): on the page with the reason; every stop is on a line of the page.
- Named on the cards and not typed: short trips Magistrát města – Terminál HD (4, 7) and Magistrát města – Podzámčí (18), Hlavní nádraží – Podzámčí / Roudnička and Muzeum – Kozlovka (16), Rusecká (13, 14), Kingspan (14), Nový Hradec Králové and Alessandria (27), the extras of 24, the hospital – Cihelna bus of 19.
- **VT** (Christmas market) ended on 23 Dec 2026; 22, 33, 53 and 54 have no trip on a Tuesday.

## Stop names

The timetable writes one name without the town. The names now follow the regional pages where a stop is on both (`authoring/set_config.py`, FIX and OUT): "Stěžery, kostel", "Stěžery, Stěžírky", "Divec, obecní úřad", "Předměřice nad Labem, cukrovar", "Hradec Králové, Svinary, Škvárovka", "Hradec Králové, Plotiště nad Labem, škola",
"Hradec Králové, Pouchov, kostel", "Hradec Králové, Třebeš odbočka" (no comma, as on Pardubicko), "Hradec Králové, Malšovice, U Čechů", "Hradec Králové, nadjezd", "Hradec Králové, Březhrad, Makro", "Vysoká nad Labem, hostinec". 

Stops with another name on the regional pages, compared by the kilometres and minutes to the neighbours that both timetables have, and by the positions on the two live maps (22 Dec, 20:46–23:10, one position a minute in the city, one every two minutes for the regional buses):

| City | Regional | Evidence | Name here |
|---|---|---|---|
| Divec křižovatka | Divec, odbočka | The only stop between Slatina and Divec, obecní úřad in both: 2 km and 1 km, 3 (2–3) and 1 (1–2) minutes. City bus 113 passed it between 15.9144 and 15.9210 E; two regional 111 were at 15.9176 and 15.9180 E in its minute. | Divec, odbočka |
| Rusek - Jednota | Rusek, prodejna | Next to Rusek, škola in both: 1 km and 1 to 2 minutes to it, 1 minute from it, the next stop the other way 2 km off. City bus 420 passed it between 50.2528 and 50.2556 N; the 112 and the 311 both have it before their roads part at 50.256 N. | Rusek, prodejna |
| STĚŽERY | Stěžery, na růžku | On line 26 and on 101, 104 and 105 the only stop of Stěžery before the church: 3 km from Veterinární škola, then 1 minute to Stěžery, kostel, 6 km from the start. City bus 182 was at 50.2123, 15.7550 just before its end; a 101 at 50.2120, 15.7553 in the minute of na růžku. | Stěžery, na růžku |
| PILETICE | Pouchov, odbočka Piletice | Not the same: city bus 420 leaves the main road at 15.8585 E and turns in the village at 15.867 E, 600 m away; the regional buses pass on the main road. | Piletice |
| ČKD - PLOTIŠTĚ | Plotiště nad Labem, rondel ČKD | From nadjezd 3 km in the city timetable, 2 km in the regional one. | both names stay |
| Běleč | Běleč nad Orlicí, náves | From Svinary, Škvárovka 2 km and 3 minutes, regional 1 km and 2 minutes; no position. | both names stay |
| PLAČICE | Plačice, prodejna (109) | From Bláhovka 2 km, regional 1 km; no position. | both names stay |

## Not settled

- The turns 9 / 24 and 10 / 11 at Terminál HD in the afternoon: the map was logged only on the evening of 22 Dec (20:46–21:23) when this was written. All turns in it, about 25, stay on the line, also the one 10 (vehicle 115, 21:02 → 21:10), the one 11 (191, 21:09 → 21:24), the 9 (241) and the 24 (248); in the evening the minutes of these lines do not fit a change, so this says little about the afternoon. The log of 23 Dec, 13:00–18:00, shows them (10 and 11 run nearly the timetable of 12 Jan that day, 9 and 24 a partly different one): `python3 -I -X utf8 scripts/07_turns.py 2026-12-23 --from 13:00 --to 18:00`.
- Lengths of the vehicles: the map gives numbers only; `--lines` lists them per line for the register.

## Checks

- Step 4 (every slot of the model window against the real trips within 3 minutes): 70 timed legs, 48 pass, 22 have an empty slot, none has fewer or more departures than really by two. The empty slots:
  - 9: Terminál HD → U Střelnice 16:41 (really to Lesní hřbitov).
  - 9 Industriální park: Terminál HD → Industriální park Plotiště 16:33; Industriální park Plotiště → Terminál HD 16:45 (the real 16:27 and 16:37).
  - 10: Plotiště nad Labem, Říčařova → Terminál HD 15:08 (the shuttle starts from Říčařova at 14:38, then 15:38).
  - 12: Březhrad → Cihelna 16:44; Slezské Předměstí, Cihelna → Březhrad 15:09 (the end of the line changes).
  - 12 Kingspan: Březhrad → Kingspan 16:31 (the end of the line changes).
  - 15: Lochenice → Letiště 16:55; Letiště → Lochenice 16:15 16:55 (no even interval; see the line).
  - 15 Správčice: Předměřice nad Labem, Panelárna → Panelárna 15:15 16:35; Předměřice nad Labem, Panelárna → Panelárna 15:16 15:56 16:36 (no even interval; see the line).
  - 16: Stěžery, na růžku → Roudnička 15:20 (within 8 minutes).
  - 16 Stěžírky: Roudnička → na růžku 15:35; Stěžery, na růžku → Roudnička 16:50 (within 8 minutes).
  - 16 Kozlovka: Roudnička → Kozlovka 15:50 16:50; Kozlovka → Roudnička 15:15 (within 8 minutes).
  - 18: Podzámčí → Podzámčí 13:31 14:11 (the slots fit 14:13–17:13).
  - 18 Vysoká: Vysoká nad Labem → Vysoká nad Labem 13:43 (the slots fit 14:13–17:13).
  - 25: Podzámčí → Truhlářská 15:22; Truhlářská → Podzámčí 15:51 (the end of the line changes).
  - 25 Letiště: Podzámčí → Letiště 16:52; Letiště → Podzámčí 15:27 (the end of the line changes).
- `branch_check`: 10 legs read at a midpoint, all ok. `path_check`: total 0. `passing_check`: 9 EACH WAY and 3 ONE WAY (16, 12, 25, 5, 14, 27, 9, 15, 7, 23, 18, 24): trips outside the hours of the pattern and the single trips named on the cards.
- Coverage: 204 stops served 13:00–19:00, 202 on a line here; not on one: Svinary, Škvárovka (17: Two afternoon buses of 17 (15:44 and 18:03 from Terminál HD) pass it on the way to Běleč nad Orlicí. The regional lines 110, 115 and 991 stop here.); Běleč nad Orlicí (17: Two afternoon buses of 17 (15:44 and 18:03 from Terminál HD) go round this way. The regional lines 110, 115 and 991 stop in the village.)
- Every stop of the 16 lines not modelled is on a line here (read from the trips).
- Turns: the shortest is 2 minutes (15, Letiště). Interval divides 1440, at most 8 values a row, every typed value = (real − 61) mod the interval: checked for every row. Longest stop list of one Simutrans line: (124, '9').
- Buses written on the cards equal the need of the output (checked by this script).

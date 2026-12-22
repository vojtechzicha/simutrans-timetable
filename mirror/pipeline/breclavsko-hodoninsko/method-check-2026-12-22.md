# Method check, Břeclavsko · Hodonínsko, 22 Dec 2026 (simplified cards)

Redesign of the lines over the limit of the KB rule "Simplified cards" (`kb/rules/bus-sheets.md`), second version: the interval form where a pair of ends has 4 or more trips each way and it needs no more buses, and the findings of the independent review. A second pass (below) then took every line that typed fewer departures than reality both ways. Timetable as before: Tue 15 Dec 2026. The other lines are as in `method-check-2026-12-18.md` and keep every value, stop and name: 50 of the 97 Simutrans lines, checked with `audit/simplify_check.py` (`audit-simplify.txt`) against `_snapshots/jmk-2026-12-22`.

Counts are departures 12:00-20:00, real / typed. Buses are the need by the pattern (05_schedule, 2-minute turns).

| Simutrans line | Before (buses) | Every | Minutes | Buses | Out | Back |
|---|---|---|---|---|---|---|
| 109 Hodonín | two trips on 655 + 109 | 60 | Hodonín :47, Čejč :51 | 2 | 4 / 8 | 2 / 8 (+ the through 15:01) |
| 521 | 521 (1), 521 Hrušovany (1), part of 521 Židlochovice | 90 | Hustopeče 13:51, Hrušovany 14:35 | 1 | 5 / 6 | 5 / 5 (521 + 522 has one more each way) |
| 521 Židlochovice | 521 Židlochovice (1), 521 Židlochovice 2 (1) | 60 | Hustopeče :21, Židlochovice :53 | 1 | 4 / 8 | 4 / 8 |
| 574 | 574 (1), part of 574 Rakvice | 60 | Břeclav :10, Ladná :35 | 1 | 6 / 8 | 6 / 8 |
| 574 Rakvice | 9 rows (2) | 480, 3 rows | Gumotex 12:12, 14:20, Rakvice 12:56, 15:04 | 1 | 2 / 2 | 2 / 2 |
| 655 + 109 | 5 rows (1) | 480, 3 rows | Ždánice 14:15, on as 109, empty back | 1 | 1 / 1 | - |
| 664 | 664 (3), parts of 664 Tomáš, 2, 3 | 30 | Hodonín :15 :45, Kyjov :24 :54 | 4 | 12 / 16 | 11 / 16 |
| 664 Tomáš | 664 Tomáš, 2, 3 (1 each) | 480 | Hodonín 14:10, 14:35, 15:05, Kyjov 14:26, 14:56, 16:51 | 3 | 3 / 3 | 3 / 3 |
| 671 | on 672 + 673 + 671 (1) and 673 + 671 (1) | 120 | hospital 12:18, Bohuslavice 12:47 | 1 | 4 / 4 | 1 / 4 |
| 672 | the same | 60 | hospital :35, Bohuslavice :05 | 1 | 2 / 8 | 4 / 8 |
| 673 | the same | 90 | hospital 13:19, Traktorka 12:50 | 1 | 2 / 5 | 3 / 5 (all five go one way round in the timetable) |
| 930 + 940 | 12 rows (1) | 480, 4 rows | Veselí 11:49, 14:50, Hroznová Lhota 12:02, 15:06, Kuželov 12:24, 17:38 | 1 | 2 / 2 | 2 / 2 |
| 940 | part of 930 + 940 | 480 | Kuželov 15:38, 16:31, Hroznová Lhota 16:06, 17:09 | 1 | 2 / 2 | 2 / 2 |

Buses 180 → 181 and Simutrans lines 93 → 92 after this pass; 164 buses and 97 lines after the second. The rows above are as they stand now: after the second review 109 Hodonín went from every 120 to every 60.

## Interval or exact, pair by pair

Exact form: every 480 with the real departures. The interval is the longest that gives at least the real number, unless a shorter one with the same one bus keeps the real minutes much better (said below).

**109, Hodonín – Čejč.** Real out Hodonín 12:47, 14:47, 15:47, 16:47; back Čejč 15:51, 16:51, and the 15:01 on 655 + 109. Every 60 with both ends on the real minutes: 2 buses, all six trips exact. Every 120 needs 1 bus, but then the road Hodonín – Mutěnice – Čejč has 12 departures each way with the other 109 lines against 14 real ones. The exact form (4 / 4 with two empty slots) also needs 2 buses. 109 and 109 + 551 are unchanged; 109 Čejč and 109 Klobouky are in the second pass.

**521, Hustopeče – Hrušovany.** Real out 13:51, 14:21, 14:51, 15:21 and the 15:41, which ends at Velké Němčice (folded in); back 12:35, 14:35, 15:05, 15:35, 16:05. The 12:51 and the 13:35 are on 521 + 522 (block 313). Exact 5 / 5: 3 buses. Every 90: 1 bus, 6 / 5, the round of the real bus 521/102 → 103 → 104 → 105 (13:51, 14:35, 15:21, 16:05); the other trips are 20 to 30 minutes from a slot. Every 60 needs 2 buses. Three times in the afternoon (12:21, 15:21, 18:21) it leaves Hustopeče in the same minute as 521 Židlochovice; every 90 against hourly :21 cannot avoid it while the 13:51 round is kept.

**521 Židlochovice.** Real out 16:21, 17:21, 18:21, 19:21; back 13:55, 16:55, 17:55, 18:55. Exact 4 / 4: 2 buses. Every 60: 1 bus with Židlochovice at :53 instead of :55 (at :55 the bus would reach Hustopeče at :21, the minute it leaves). Every 120 would also give 4 / 4 with 1 bus, but half of an hourly evening service would be 60 minutes off; hourly keeps all eight real trips within 2 minutes at the same one bus. On the shared road Hustopeče – Židlochovice 521 has 10 real departures each way; typed 15 out and 14 back.

**574, Břeclav – Ladná.** Real out 12:55, 14:05, 15:10, 16:10, 17:10, 18:10; back 13:15 (to Gumotex), 14:28, 15:35, 16:35, 17:35, 18:35. Exact 1 bus, every 60 1 bus: interval. Eight of the twelve are exact; the 12:55, 14:05, 13:15 and 14:28 are 15, 5, 20 and 7 minutes off. Every 90 gives 6 / 6 with the same bus but keeps almost no real minute. By poliklinika both ways, as most trips.

**574 Rakvice.** Real out Podivín 12:47 and Gumotex 14:20 to Rakvice, back 12:55 to Podivín and 15:03 to Břeclav: two each way, so exact. The Podivín shuttle is folded in as a whole round (Gumotex 12:12 passes Podivín at 12:47). Rakvice leaves at 12:56 and 15:04, one minute after the real trips: the real turn is 1 minute with no vehicle evidence, and with 2 minutes at the real 12:55 and 15:03 the line would need a second bus.

**655 + 109.** Block 457 links 655/107 (Ždánice 14:15 – Čejč 15:01) and 109/229 (Čejč 15:01 – Hodonín 15:24). That pair stays, with the empty run back; the 109 trips Hodonín 15:47 and Čejč 16:51 are not in the block and belong to 109 Hodonín. 655 + 660 is unchanged; 655 and 655 Násedlovice are in the second pass.

**664, main road.** Real out of Hodonín 12:05, 12:49, 13:05, 13:35, 14:20, 14:50, 15:35, 16:15, 16:45, 17:15, 18:15, 19:15; out of Kyjov 12:14, 12:54, 13:44, 13:54, 14:34, 15:04, 15:24, 15:44, 16:14, 17:24, 18:24. More than 8 a row, so exact takes two lines and 6 buses. Every 30: 4 buses; every 60 gives 8, too few. Hodonín :15 / :45 and Kyjov :24 / :54 are the minutes most real trips keep (5 at each end); the other 13 trips are 4 to 10 minutes off. **664 Tomáš**: three trips each way with stops of their own, so exact, unchanged from the first version: 3 buses, and three buses are on that road at once at 14:40. With 15 out and 14 back in reality, 19 / 19 are typed.

**671.** Real out hospital 12:50, Traktorka 15:20, Langobardská 16:20, hospital 18:18 (to ČSAD); back Boršov 12:35. Exact with three empty slots back: 2 buses. Every 120: 1 bus, 4 / 4. Hospital in even hours at :18 meets the 16:20 (Langobardská is 2 minutes on) and the 18:18; the 12:50 is 30 and the 15:20 60 minutes off. The other half of the pattern (13:18) would leave three of the four 30 to 60 minutes off. Back Bohuslavice :47, 3 minutes after the bus arrives; the real 12:35 at Boršov is then 17 minutes before its slot. All on the road of the real 10:16 (671/138: hospital, Langobardská, Nemocnice křižovatka, nadjezd), to the farther end, Bohuslavice. The start at Traktorka of the 15:20 is not served by 671; it is on the card, and Traktorka is on 673.

**672.** Real out hospital 13:35, 14:35; back Boršov 13:10, Bohuslavice 14:05, ČSAD 14:33 (672/217, a passenger trip to the bus station), Bohuslavice 15:05 (to Langobardská). Every 60: 1 bus, 8 / 8; five of the six are exact (the 13:10 as Bohuslavice 13:05), the 14:33 is 21 minutes after the typed bus at ČSAD. Every 120 would give 4 / 4 with 1 bus but lose half of the trips that run hourly.

**673.** Real hospital 13:18, 14:45 to Traktorka; Traktorka 14:15, Langobardská 15:50 (at Nemocnice křižovatka 15:51, as from Traktorka) and bus station 17:23 back. Exact with one empty slot: 1 bus, six values. Every 90: 1 bus, two values, and the five trips are 1, 4, 5, 0 and 0 minutes from a slot. The real 13:18 (673/342) goes round the other way.

**Langobardská** (review): the way back of 672 and 673 now ends nadjezd – Nemocnice křižovatka – Langobardská – hospital, the road and the minutes of the real 673/354 (8:58, 8:59, 9:00, 9:02). So the town reaches Langobardská every hour with 672 and every 90 minutes with 673, and it can be left with 671 every two hours.

**930 + 940 and 940.** Through join and two trips each way: as in the first version. Blocks 570, 571, 567 and 568 hold the two rounds Veselí – Hroznová Lhota – Kuželov; 940/41, 44, 43 and 46 are in no block. Every trip leaves at its minute. Roads: the real 15:06 goes by Malá Vrbka (15:22) and is typed straight, because with 25 minutes the row would miss the 12:24 back; the real 15:38 goes straight and is typed by Malá Vrbka (Hroznová Lhota 16:04, really 15:57), so Malá Vrbka keeps a bus each way. The midday round repeats at 19:49 with no bus, as before.

## Kept as they are

Through joins, each linked by a vehicle block of the IDS JMK GTFS of 28 Sep 2026, read again on 22 Dec: 521 + 522 (313), 543 + 542 (78), 570 + 555 Hlohovec (325, 326), 570 + 555 Valtice (327), 550 + 570 + 555 + 159 (72), 585 + 571 (405), 109 + 551 (25, 26), 655 + 660 (458), 660 + 106 (3, 4), 662 + 551 (463, 464), 912 + 159 (70). All have 3 or 4 rows, but for 550 + 570 + 555 + 159 with 6, the limit: one block holds its four trips, and the other two rows are the real 159 back at 15:45 and the empty run to Mikulov.

568 and 563 FOSFA are within the limit and unchanged, but they are two lines that each run back empty, which the corrected brief no longer wants. Joined (568 out, 563 back, two rows of four) they need 2 buses, as apart, because the 16:05 arrives at FOSFA at 16:27, the minute the 563 leaves; with FOSFA 16:29 instead of 16:27 they need 1.

## Second pass: lines thinner than reality

`audit/thin_both.py` listed 25 lines on which some stretch had fewer typed departures 12:00-20:00 than the real ones both ways. 22 are changed here and three (551, 573, 933) are left with a reason. The numbers are for the busiest stretch that no trip passes twice, counting every Simutrans line of that public line, real a / b, typed before → now. Buses are those of the whole card.

| Line | Now (every, minutes at both ends) | Busiest stretch | Real | Typed before → now | Buses |
|---|---|---|---|---|---|
| 109 | 109 Čejč 60, Brno :44, Čejč :10; 109 Klobouky 60, Brno :04, Klobouky :13; 109 Hodonín 60 | Klobouky, náměstí – rozcestí | 19 / 26 | 17 / 19 → 24 / 26 | 13 → 13 |
| 159 | 60, Mutěnice :09, Ratíškovice :39 | Mutěnice, křižovatka – škola | 8 / 9 | 6 / 5 → 10 / 9 | 3 → 2 |
| 522 | 60, Židlochovice :25, Hustopeče :28; 522 Šitbořice 120, Židlochovice 14:55, Šitbořice 15:34 | Nikolčice – Křepice | 10 / 11 | 7 / 8 → 12 / 13 | 5 → 3 |
| 541 | 60, Hustopeče :27, Velké Hostěrádky :33 | Hustopeče, aut. nádr. – strojírny | 9 / 8 | 5 / 5 → 8 / 8 | 3 → 2 |
| 556 | 556 kept; 556 Lužice 120, Hodonín 15:26, Podivín 14:37 | Podivín, žel. st. – Besední dům | 10 / 10 | 8 / 8 → 12 / 12 | 3 → 4 |
| 561 | 60, bus station :40, Obránců míru :05; 561 Gumotex 60, Gumotex :06, Obránců míru :35 | bus station – Jana Palacha | 14 / 14 | 12 / 12 → 16 / 16 | 4 → 2 |
| 572 | 30, Břeclav :17 :47, Hodonín :18 :48; 572 Týnec 120, Břeclav 14:50, Týnec 15:11 | Kostice, váha – Pohansko, rozcestí | 16 / 19 | 10 / 10 → 22 / 22 | 7 → 6 |
| 585 | 60, Mikulov :10, Valtice :11 | Mikulov, žel. st. – u parku | 8 / 7 | 7 / 6 → 9 / 8 | 4 → 3 |
| 642 | 60, Kyjov :11, Bučovice :17; 642 Ždánice 120, Kyjov 13:41, Ždánice 15:11 | Lovčice – Ždánice, hvězdárna | 12 / 10 | 6 / 6 → 12 / 12 | 4 → 3 |
| 655 | 60, Ždánice :15, Čejč :58; 655 Násedlovice 120, Ždánice 15:45, Násedlovice 16:46 | Násedlovice, mlýn – u hřiště | 12 / 12 | 8 / 8 → 13 / 13 | 7 → 5 |
| 660 | 60, Kyjov :06, Dambořice :07 | Dražůvky, rozcestí – Věteřov | 10 / 10 | 7 / 6 → 10 / 9 | 4 → 3 |
| 662 | 662 Kobylí 60, Kyjov :39, Kobylí :39; 662 Čejč 120, Kyjov 14:09, Čejč 15:21 | Hovorany, důl – kostel | 13 / 11 | 7 / 7 → 13 / 13 | 5 → 4 |
| 663 | 30, Hodonín :17 :47, Kyjov :10 :40; 663 Dubňany 30, Hodonín :12 :42, Dubňany :08 :38 | Dubňany, u mlýna – škola | 25 / 26 | 16 / 16 → 32 / 32 | 8 → 5 |
| 665 | 60, Kyjov :40, Strážnice :45 | Bzenec, náměstí – Nový Svět | 7 / 8 | 5 / 5 → 8 / 8 | 2 → 2 |
| 666 | 60, Kyjov, žel. st. :42, Osvětimany :48; 666 Žeravice 60, Kyjov, bus station :23, Žeravice :48 | Žádovice – Ježov | 12 / 10 | 7 / 7 → 16 / 16 | 3 → 3 |
| 901 | 901 kept; 901 autobusové nádraží 60, bus station :13, cemetery :20 | Bažantnice III – cihelna | 18 / 18 | 19 / 19 → 24 / 24 | 5 → 4 |
| 911 | 30, Hodonín :20 :50, Veselí :09 :39 | Hodonín, nemocnice – vodárna | 14 / 13 | 7 / 7 → 16 / 16 | 5 → 5 |
| 913 | 60, Hodonín :52, Čejč :54; 913 Čejkovice 120, Hodonín 15:22, Čejkovice 14:34 | Lužice, rozcestí – Kapřiska, rybníky | 11 / 12 | 7 / 7 → 12 / 12 | 3 → 3 |
| 920 | 60, Strážnice :00, Radějov :46; 920 Lučina 120, Strážnice 15:30, Lučina 16:07 | Radějov – škola | 9 / 10 | 6 / 6 → 12 / 12 | 1 → 2 |
| 930 | 60, Veselí :56, Vápenky :56 | Veselí, žel. st. – Purkyňova | 11 / 10 | 7 / 7 → 10 / 10 | 5 → 4 |
| 932 | 932 Suchov 60, Veselí :19, Suchov :52 | Suchov, točna – Suchov | 8 / 9 | 5 / 5 → 10 / 10 | 2 → 2 |
| 934 | 60, Veselí :38, Žeravice :40; 934 Bzenec 120, Bzenec 16:10, Žeravice 15:07 | Těmice – Bzenec, Novosady | 7 / 10 | 5 / 5 → 12 / 12 | 3 → 3 |

Buses 181 → 164: the every-480 rows let each bus wait for hours between its few departures, the intervals keep it moving.

Choices worth knowing:

- **One bus less by a few minutes:** 541 leaves Velké Hostěrádky at :33 (real :40) and 655 leaves Ždánice at :15 (real about :20).
- **Never two at once** (second review): 662 Čejč, 913 Čejkovice and 920 leave their far end at :21, :34 and :46, so that they no longer leave in the same minute as 662 Kobylí, 913 and 920 Lučina; 109 Klobouky leaves Klobouky at :13, 14 minutes after the hourly 109 instead of 4 before it. The bus counts are the same.
- **159** runs on to Ratíškovice, because no other line has the road Dubňany – Ratíškovice (three to four real trips each way). With one bus Dubňany is passed at :45 on the way back, 15 minutes after most real trips.
- **655 Násedlovice** every 120 is enough: with 655 and the two through buses 13 departures each way against 12 real ones.
- **666** runs out and back by Žeravice again, as the row before 22 Dec did (46 and 52 minutes, still two buses), so Žeravice has a direct bus to the railway station and to Osvětimany. It leaves Osvětimany at :48, not at the :30 closest to the real minutes there, so that it is at the Kyjov bus station half an hour from 666 Žeravice (:35 and :06), which fits eight of the ten real arrivals within 10 minutes.
- **522:** two buses fit only with Hustopeče between :20 and :29; at :28 four of the nine real departures are within 10 minutes. With three buses (Hustopeče :38) three would be exact.
- **572:** the main row now runs by the centre of Lanžhot both ways (seven of the eleven real buses to Hodonín do). Kostice, Břeclavská and kaplička have no other bus and at least two real trips each way: 572 Týnec serves them and stands for the short trips to Týnec; they lose their direct bus to Moravská Nová Ves station, Lužice and Hodonín (on the card).
- **901:** the bus station line goes round by Na Pískách (four real trips each way), so the separate Na Pískách line is gone.
- **930:** one line to the farthest end, Vápenky, by Nová Lhota, horní zastávka (nine real trips call there between 12:00 and 20:00, none was typed). The row out also calls at Lipov, škola, as the real 13:03 and 13:48 do. Three buses would do with Veselí at :39, 17 minutes before the real evening trips.
- **934:** the row out keeps Ořechov, which has no other bus; Domanín (at least three real trips each way) and the Bzenec – Žeravice trips are 934 Bzenec.
- **932 Suchov:** the turn at Suchov takes no time, as in the present design (the real 12:19 turns into the 12:52).

Lines still on the thin list, left on purpose:

- **551**, Němčičky, rozcestí – Velké Pavlovice, gymnázium: two trips each way go by the school in school time; the stops around it have the hourly line.
- **573**, Moravská Nová Ves, křižovatka – railway station: every trip goes in to the station and back out, so the stretch is read twice. Six real buses go out and four come back, four each way are typed.
- **642**, Bučovice, u školy: two and three school trips, a coverage exception since 18 Dec.
- **660**, Dražůvky: a short way in and out, read twice; the village is on the hourly 106.
- **663**, Jarohněvice and učiliště: three trips to Dubňany only, read twice; both stops are on 159, now hourly.
- **665**, Bzenec, railway station: 912 and 934 serve it.
- **911**, Rohatec, Soboňky: two short trips each way and one that goes in and out; the stop is on 159 Rohatec. Strážnice, Úprkova is a coverage exception.
- **933**, Syrovín – Těmice: read twice by every trip. Three real trips run the whole way out and three are typed. The Uherský Ostroh round is on the To check list.

## LOST in audit-simplify.txt (56)

These are the trips the interval form leaves more than 10 minutes from a slot. Of the 14 marked otherwise, 13 are "its slot stops short": the check takes the nearest slot, which here belongs to a shorter line on the same road (for example 666 Kyjov 13:23, where the :23 goes to Žeravice and the :53 to Osvětimany). The last, 673/352 (Langobardská 15:50), is typed at its minute from Traktorka; the check finds no slot because the trip starts and ends at the same stop.

No stop lost its line; the 25 uncovered stops are those of 18 Dec, with the same reasons.

## Audits

Step 4: 197 timed legs, 148 ok, 43 EMPTY, 6 FEWER. The 668 EMPTY and the FEWER of 542 and 573 are those of 18 Dec; the others are the interval lines of this file, where a slot need not have a real bus within 3 minutes. The To check list gives, per line, the real trips with no slot within 10 minutes on any row of that public line that runs from their first stop to their last, and the slots with no real trip within 10 minutes ("no real bus the whole way" where one leaves at that minute but does not run the whole row).

Branch check: 911 is flagged at both ends because the real buses that end or start at Strážnice are read with those of Veselí; here they all go on to Veselí (card). Path check: the slots on another road than their real trip are the 109 trips by Borkovany, 655 by Dražůvky, 666 by Vlkoš, 901 by Na Pískách, 572 by Kostice, 933 and 934 13:38 by Uherský Ostroh and Domanín, 911 13:20 to Úprkova and 930 + 940 15:06 by Malá Vrbka; each of these roads has a line. Passing check: the flags are trips at uneven minutes next to an interval.

## Thin places corrected

After the first publishing `registers/JMK/2026-12-22/thin_audit.md` found places with fewer buses than really. This section holds where it differs from the text above. The trips of the lines below were compared with the export of 11 Dec (1,007 trips, all with the same stops and minutes). Buses 164 → 170, Simutrans lines 97 → 106; 79 lines are as published (`audit-simplify-published.txt`, against `_snapshots/jmk-2026-12-22-published`).

How each form was chosen:

- An existing line changes only where that needs no bus more: a plain interval (540, 542, 912, 930, 931, 933), a value more in a row, or another road of a real trip. Otherwise the trips are a line of their own.
- Every-480 rows keep the real minute of each real trip. A slot with no real bus stands only where the bus needs a way back or out, and the card says so. Two real trips run on in the timetable or start elsewhere: 174 Mikulov 13:07 (turns at Jevišovka) and 932 Nová Lhota 13:00 (from Vápenky 12:57).
- Three added lines run every 120 instead of every 480, with the same one bus and with their real trips on the minute, because a stop on them has three real buses one way: 540 Jednota (Dolní Dunajovice, Jednota), 550 Mikulov (Zaječí, škola) and 570 Dolní Věstonice (Lednice, Nejdek).

| Gap | What is typed now | Real / typed before → now | Buses |
|---|---|---|---|
| 3 | 570 Dolní Věstonice 120: Gumotex 14:20, Dolní Věstonice 15:25; 570 itself is untouched | Bulhary – Nejdek 3 / 0 → 4; Bulhary – Milovice 10 / 8 → 12 | +1 |
| 4 | 661, 480: Kyjov 14:27, 15:27, 18:27, Násedlovice 13:01, 15:01, 16:01 | Nenkovice – Stavěšice 11 / 8 → 11, back 10 / 8 → 11; Želetice – Násedlovice 3 / 0 → 3 | +2 |
| 7, 23 | 550 Mikulov 120: Hustopeče 14:03 – Zaječí, škola – Milovice – Mikulov, Mikulov 14:56 – Velké Pavlovice, empty to Hustopeče; 550 itself is untouched | Zaječí, MŠ – škola 3 / 0 → 4; Mikulov, v lese – Bezručova 2 / 0 → 4 | +1 |
| 8 | 159 Podivín, 480: Podivín 16:16, 18:16, Mutěnice 17:05, 19:05 | Velké Bílovice – Čejkovice 3 / 1 → 3; Čejkovice – Mutěnice 2 / 0 → 2, back 1 / 0 → 2 | +1 |
| 10 | 932 Nová Lhota, 480: Veselí 11:49, 14:09, Nová Lhota 13:00, 15:05, by Boršice | Boršice – Blatnička 3 / 1 → 3; mlýny – Trnová 4 / 2 → 4 | +1 |
| 11 | 933 every 90, Veselí 12:32, Žeravice 13:16 | Domanín – Moravský Písek 6 / 3 → 6, back 4 / 3 → 5 | −1 |
| 12 | 540 every 60 and 540 Jednota 120; 543 with Hustopeče 19:43 and Šakvice 19:51; 543 + 542 also Šakvice 14:30 to the railway station and 14:38 back; 531 with 17:15 and 17:35 | Hustopeče – Šakvice 17 / 15 → 20; Šakvice, obecní úřad – horní konec 10 / 7 → 9; Hustopeče – Popice 14 / 11 → 16, back 13 / 11 → 16 | −1 |
| 13 | 542 every 45, Břeclav 12:14, Hustopeče 12:38 | Stará Břeclav – Moravský Žižkov 11 / 8 → 11; Velké Bílovice – Velké Pavlovice 10 / 8 → 10; Zaječí – Starovičky 13 / 11 → 14; Starovičky – Hustopeče 13 / 11 → 14 | 0 |
| 15 | 931 every 45, Veselí 12:34, Strážnice 12:37 | Tvarožná Lhota – Kněždub 10 / 8 → 11, back 9 / 8 → 11 | 0 |
| 25 | 174 with Mikulov 13:07 and Hrušovany 14:01 | Březí – Dobré Pole 5 / 4 → 5 each way | 0 |
| 27 | 911 Soboňky, 480: Hodonín 12:50, 15:57, 19:20, Soboňky 13:15, 16:25, 19:45 | 4 / 1 → 4 each way | +1 |
| 28 | 572 Lanžhot with Břeclav 12:40, 16:02, Lanžhot 12:56, 16:18 | 4 / 2 → 4 | 0 |
| 29 | 660 in to Dražůvky both ways and by Žarošice, škola; 655 Násedlovice by Dražůvky, the road of the real 14:15 | rozcestí – Dražůvky 6 / 2 → 14, back 3 / 1 → 9; Žarošice, škola – Janův Dvůr 13 / 8 → 16 | 0 |
| 35 | 569 with Stará Břeclav 19:01, Charvátská Nová Ves 19:25 | 569 8 / 7 → 8 each way; Slovácká – Stará Břeclav 17 / 15 → 16 | 0 |
| 36 | 667 without 15:09 and 16:09; 667 zpět, 480: 14:39, 15:09, 16:09 the other way round | Hýsly – Moravany – Kostelec 3 / 0 → 3 | +1 |
| 38 | 585 and 585 Pod Kozím hrádkem, 120 each | Pod Kozím hrádkem to the centre 3 / 0 → 4 | 0 |
| – | 930 every 45, Veselí 12:11, Vápenky 12:11 | Veselí – Kozojídky 20 / 18 → 23; Hroznová Lhota – Tasov 14 / 12 → 15; Velká – Javorník 9 / 8 → 11 | 0 |
| – | 912 every 90, Hodonín 12:10, Bzenec 12:54 | Vacenovice – Vracov 5 / 4 → 5, back 5 / 5 → 6 | 0 |
| – | 663 Dubňany out by Horní Huť (three real trips, 25 minutes); 563 FOSFA with FOSFA 12:08 | Horní Huť 3 / 0 → 16; FOSFA – bus station 9 / 8 → 9 | 0 |

Gap 26 is line 165, which is not on this page.

The choice of minutes: 542 at Břeclav 12:14 and Hustopeče 12:38 has six real trips on the minute and 13 minutes at each end. Břeclav 12:29 with Hustopeče 12:08 would have seven, but only ten of the eleven buses Stará Břeclav – Moravský Žižkov. It leaves Hustopeče 10 minutes after 542 Velké Pavlovice and is within 2 minutes of another line only where the road has many buses: 564 three times and 574 Rakvice once in Břeclav, 556 Lužice once in Velké Bílovice, 541 three times on the last stop into Hustopeče (12:23, 15:23, 18:23). 931 has seven real trips on the minute, the most of all pairs that two buses can run. 933 has the Veselí 15:32 and 18:32 on the minute and is the only setting near the real minutes with six buses an afternoon on Domanín – Moravský Písek. 912 keeps the Hodonín 12:10 and 15:10 on the minute, no pair keeps more, and stays 37 minutes from the 18:17 of 912 + 159. 930 leaves Veselí 22 minutes after 931 and 23 before the next one; from Vápenky :06 instead of :11 would put three more real trips within 10 minutes, but it would run into Veselí close behind 931 (`spacing_check.py`: nine times together from Kozojídky).

Turns: all at least 2 minutes, but for 663 Dubňany at Dubňany, kostel (1 minute): the real 14:42 from Hodonín arrives at 15:07 and leaves at 15:08.

543 + 542 has six rows now, the limit of a through join, and the same one bus: it stands at Šakvice from 14:06 to 14:51, and the 14:30 to the railway station and the 14:38 back fit in (2 and 7 minutes to turn).

### Rows the checks still print

`oneway_check.py` 197 → 79 rows, 24 of them by two or more (92 before). `settle_check.py --min 2` 368 → 202 rows with a line of this page. No row is new for a village; five stop pairs are:

- Žarošice, za školou (three rows): 660 calls at škola, one minute away (card 660).
- Dubňany, učiliště – školka: the three 663 trips by the učiliště; it is on 159 (card 663).
- Moravský Žižkov, Prechov dvůr – Benátky – křižovatka, 542: 10 for 11, because the eleventh bus leaves Prechov dvůr at 20:00.

The others, by reason:

- **Buses that do not come back:** 106 from Brno 14:12, 15:12 and 16:12 (115 of the 202 village rows, with 601, 602, 631 and 660 on the same roads), 573 (six out, four back).
- **Only a direct ride is lost, no stretch is short:** 109 by Borkovany and Brno – Hodonín (72 village rows, card 109), 666 Vlkoš (card), Domanín – Veselí by 934 (card), Přítluky – Rakvice (every 550 passes both).
- **One or two short, with the price on the To check list:** 541, 522, 660; 551, 555, 565, 566; the Šakvice 14:06 to Popice and back (531).
- **School stops:** Velké Pavlovice, gymnázium (card 551), Strážnice, škola, ZŠMK and Úprkova, Bučovice, u školy, Tvrdonice, MŠ, Drnholec, škola, Rohatec, u školy.
- **On another page:** Uherský Ostroh (956, Slovácko).
- **Single trips by another road:** 568 12:08 by Hlavní, 585 14:10 by Mušlov, 660 14:46 by Zdravá Voda, 570 14:47 by R. Gajdoše, 940 15:06, 673 13:18, 572 14:13 and 14:23 by Gumotex, 663 18:25; and 522 and 563 trips that left before noon.

`thin_both.py`: 551, 573, 642, 663, 665, 911 (Strážnice, Úprkova) and 933 (Uherský Ostroh), all in the list above; 660 and Soboňky are gone. `double_check.py`: 655 and 660 at Janův Dvůr are 8 minutes apart by the real running times (the check spreads them evenly); 662 with 663 and 562 with 567 are as published. `spacing_check.py`: 105 and 540 leave Mikulov together because both keep the real minutes.

# Method check, Ústí nad Labem (city page), 28 Dec 2026

The record of the design in `authoring/set_lines.py`. Timetable: CIS JŘ bus and city exports of 22 Dec 2026, read for Tuesday 12 January 2027; versions valid from 2 January 2027 (78, 82 and 86 from 19 December 2026). All 28 licences of `scope.json` are read, trip counts equal, every trip runs on all five workdays. There was no draft and the save has no line here. Reviewed the same day (`registers/ULK/2026-12-22/reports/review_usti.md`); 81 was changed after it.
City rules (`kb/rules/city-fleet-sheets.md`): each line at its own busiest two hours of 13:00–18:00, every terminus a loop, depot runs named. Only 78 is set by the regional method over 12:00–20:00.

## Totals
26 Simutrans lines, 61 rows, 65 typed values, 85 vehicles (53 trolleybuses, 32 buses), no line every 480. The longest line has 118 stops. In reality 48 trolleybuses (14:18) and 25 buses (15:11) move at once, waits not counted.

## Every public line
Departures are counted at a stop which every trip of the line passes. A trip on 72 + 88 counts under the number it shows there.

| Line | Simutrans line | Every | Real minutes at the ends (typed value = real − 61, mod the interval) | Vehicles | Its two hours: real each way | Typed | 12:00–20:00: real each way | Typed |
|---|---|---|---|---|---|---|---|---|
| 70 | 70 | 15 | Divadlo :01 :16 :31 :46 / Mojžíř :03 :18 :33 :48 | 4 | 15:00–17:00: 8 / 8 | 8 / 8 | 26 / 26 | 32 / 32 |
| 71 | 71 | 15 | Vozovna DP :07 :22 :37 :52 / Skalka :12 :27 :42 :57 | 6 | 14:00–16:00: 8 / 8 | 8 / 8 | 26 / 28 | 32 / 32 |
| 72 | 72, 72 + 88 | 30, 90 | 72: Severní Terasa :05 :35 / Staré Předlice :21 :51; 72 + 88: Severní Terasa 13:18 14:48 16:18 17:48 / Severní Terasa 14:01 15:31 17:01 | 3 + 1 | 14:00–16:00: 6 / 5 | 6 / 5 | 18 / 18 | 21 / 22 |
| 73 | 73 | 60 | Karla IV. :22 / Koštov :09 / Karla IV. :52 / Václavské náměstí :43 | 3 | 15:00–17:00: 4 / 4 | 4 / 4 | 13 / 13 | 16 / 16 |
| 74 | 74 + 75 | 30 | shopping centre :29 :59 / Skalka :02 :32 / shopping centre :14 :44 / Pod Vyhlídkou :17 :47 | 7 | 15:00–17:00: 4 / 4 | 4 / 4 | 13 / 13 | 16 / 16 |
| 75 | 74 + 75 | 30 | shopping centre :29 :59 / Skalka :02 :32 / shopping centre :14 :44 / Pod Vyhlídkou :17 :47 | 7 | 15:00–17:00: 3 / 4 | 4 / 4 | 13 / 13 | 16 / 16 |
| 76 | 76 | 15 | Všebořice :04 :19 :34 :49 / Pod Vyhlídkou :01 :16 :31 :46 | 6 | 15:00–17:00: 8 / 8 | 8 / 8 | 26 / 27 | 32 / 32 |
| 77 | 77 | 60 | Severní Terasa :06 / Václavské náměstí :57 / Severní Terasa :36 / Václavské náměstí :17 | 3 | 15:00–17:00: 4 / 4 | 4 / 4 | 13 / 13 | 16 / 16 |
| 78 | 78 | 60 | Václavské náměstí :15 / shopping centre :45 | 1 | 14:00–16:00: 3 / 3 | 2 / 2 | 5 / 5 | 8 / 8 |
| 79 | 79 | 60 | Vozovna DP :21 / Vozovna DP :51 / Nové krematorium :32 | 3 | 13:30–15:30: 4 / 3 | 4 / 4 | 14 / 14 | 16 / 16 |
| 80 | 80, 80 Divadlo | 15, 30 | 80: Karla IV. :14 :29 :44 :59 / Mírová :02 :17 :32 :47; 80 Divadlo: Karla IV. :06 :36 / Divadlo :15 :45 | 6 + 2 | 15:00–17:00: 12 / 12 | 12 / 12 | 38 / 41 | 48 / 48 |
| 81 | 81 Církvice, 81 Přestanov, 81 Všebořice | 30, 60, 60 | 81 Církvice: Církvice :27 :57 / Chlumec :19 :49; 81 Přestanov: Brná :21 / Přestanov :24; 81 Všebořice: Brná :51 / shopping centre :11 | 5 + 2 + 2 | 13:30–15:30: 7 / 7 | 8 / 8 | 26 / 27 | 32 / 32 |
| 83 | 83 | 60 | Předlice Kolonie :08 / Olešnice :43 / Vozovna DP :39 / Olešnice :13 | 3 | 15:00–17:00: 4 / 4 | 4 / 4 | 13 / 12 | 16 / 16 |
| 84 | 84 | 15 | Všebořice :11 :26 :41 :56 / Dobětice točna :13 :28 :43 :58 | 5 | 15:00–17:00: 9 / 8 | 8 / 8 | 38 / 25 | 32 / 32 |
| 85 | 85, 85 Dolní Zálezly | 120, 120 | 85: Strážky 13:27 13:57 14:27 15:27 15:57 16:27 17:27 17:57 / Vaňov 13:11 13:41 14:41 15:11 15:41 16:41 17:11 17:41; 85 Dolní Zálezly: Strážky 14:57 16:57 / Dolní Zálezly 14:05 16:05 | 3 + 1 | 13:00–17:00: 8 / 8 | 8 / 8 | 14 / 13 | 16 / 16 |
| 86 | 86 | 60 | Všebořice :47 / Strážky :13 | 1 | 15:00–17:00: 1 / 2 | 2 / 2 | 4 / 4 | 8 / 8 |
| 87 | 87 | 15 | Mírová :02 :17 :32 :47 / Dobětice točna :06 :21 :36 :51 | 5 | 15:00–17:00: 8 / 7 | 8 / 8 | 26 / 25 | 32 / 32 |
| 88 | 72 + 88, 88 | 90, 15 | 72 + 88: Severní Terasa 13:18 14:48 16:18 17:48 / Severní Terasa 14:01 15:31 17:01; 88: Mírová :11 :26 :41 :56 / Žežická :00 :15 :30 :45 | 1 + 5 | 15:00–17:00: 10 / 9 | 10 / 9 | 31 / 31 | 38 / 37 |
| 89 | 89 Ryjice, 89 Sibiřská | 60, 60 | 89 Ryjice: Václavské náměstí :11 / Ryjice :13; 89 Sibiřská: Václavské náměstí :51 / Sibiřská :46 | 2 + 2 | 15:00–17:00: 4 / 4 | 4 / 4 | 13 / 13 | 16 / 16 |
| 90 | 90 | 60 | Vozovna DP :24 / Mírové náměstí :15 | 2 | 15:00–17:00: 2 / 2 | 2 / 2 | 7 / 8 | 8 / 8 |
| 92 | 92 | 60 | Pod Vyhlídkou :10 / Nové krematorium :50 | 2 | 15:00–17:00: 2 / 2 | 2 / 2 | 9 / 8 | 8 / 8 |

74 and 75 share 7 trolleybuses; 72 + 88 is one trolleybus on both cards.
Fewer typed than real: 78 (2 of 3 in 14:00–16:00; 8 of 5 over the afternoon), 84 to Všebořice (32 of 38: the others start at Mírové náměstí or V Rokli and go home), 92 (8 of 9: the 12:00 at the edge of the window).

## What the recording of 23 December 2026 shows
`registers/ULK/live/2026-12-23/usti.tsv`, read vehicle by vehicle against the timetable. The vehicle ids last the whole day (`live.py` says they don't). The day ran the January timetable: the same trip numbers and minutes, but for one trip of 85 and one of 81. The export gives 70 no trip on that day, yet 92 of its January trips were seen at their minutes.
**It never shows 72, 74, 75, 77, 80, 87 or 88, and 92 only 12 times.** So it can't decide a pair with one of these lines.

| Pair | Finding | Design |
|---|---|---|
| 76 / 84 | 14:00–17:00: six vehicles only on 76, five only on 84, all trips seen; each waits 12 minutes at Všebořice for its own line although the other leaves after 4 or 5. One direct change all day (84 → 76 at 19:37) | apart, 6 + 5 (joined 10) |
| 74 / 75 | not recorded. Both peaks have a turn of 1 minute at the shopping centre from one line to the other (from 14:28 / 14:29 to 16:28 / 16:29), 16 minutes on the own line; between the peaks the 1 minute is on the own line. Chained over the whole day with turns of 1 minute: 7 vehicles together, 4 + 4 apart | one line, 7, four rows |
| 80 / 88 | not recorded. Indirect: see 73 / 80. The same shape as 76 / 84 (11 minutes on the own line, 5 and 2 on the other) | apart, 6 + 5 (joined 10) |
| 72 / 88 | not recorded. The number changes in the same minute at Mírové náměstí and at Divadlo, nine times 12:00–20:00. At these two stops all eight same-minute links with both trips recorded are one vehicle (84 → 70, 84 → 71, 70 → 84, 71 → 84), but all eight are trips from or to the depot | typed as rounds, 72 + 88 |
| 73 / 80 | all seven afternoon vehicles of 73 leave it at Karla IV. after one round. Six come back to 73 125 to 146 minutes later (seven gaps), one goes home. By the timetable a round of 80 to Mírová and back fits all seven gaps, a short round of 80 to Divadlo six, 80 on to 88 and back none. Nobody saw them on 80 | apart: 73 every 60 per end and 80 every 15 don't fit four rows, and nothing is saved |
| 70 / 80 | all five vehicles of 70 turn on 70 at Divadlo | apart |
| 70 → 84 | 16:22 at Mírové náměstí, the same vehicle, going home | named |
| 71 | the same vehicle leaves Vozovna DP in the minute it comes (15:07, 15:22, 15:37 and 15:52 among others) and stands 16 minutes at Skalka | turn 0 and 16, 6 trolleybuses |
| 78 / 79, 78 / 81, 86 / 78 | one bus of 79 runs one round of 78 (14:06, 14:26), one bus 78 → 81 (13:43), the bus of 86 goes home as 78 (16:21) | apart, named where it is on a card |
| 83, 85, 89, 90 | 3, 4, 4 and 2 buses, as typed; on 89 two buses stay on one end and two alternate | as typed |
| 81 | ten buses, which mix the ends and wait 30 minutes at Brná | three plain lines, 9 buses |

"105" is no line of Ústí.

## Hand decisions
1. **72 + 88 every 90, one trolleybus.** Really four and five rounds 12:00–20:00. Minutes chosen so that no round runs within 6 minutes of a trolleybus of the same number where it joins 72 or 88 (really 5 to 22).
2. **72**: Staré Předlice one minute early (:21), so that Severní Terasa has 2 minutes. By Předlická, as seven of the 13 trips of the afternoon that run the whole way.
3. **74 + 75**: Skalka and Pod Vyhlídkou one minute early. Later departures at the shopping centre would put 74 a minute before 71 and 75 a minute before 76 at Krásné Březno.
4. **77**: Severní Terasa one minute late. An earlier Václavské náměstí would put it a minute behind 88 at Hilarova. Every second bus by Metal and Jezero Milada both ways; towards Václavské náměstí the real 14:05, 15:35 and 16:37 pass Jezero Milada but not Metal, here they stop there.
5. **78 every 60**: exact at 14:15, 14:45, 15:15, 15:45, one bus with turns of 2 and 4 minutes. By Vozovna DP both ways.
6. **79 in turn to Kojetice and Nové krematorium, every 60.** It fits 26 of 30 real trips within 10 minutes. The real 14:51 (back 15:30) goes to Kojetice as well: Kojetice has 8 of 9 buses, and 2 of 3 between 15:00 and 17:00. Every 90 with two of three to Kojetice was tried: it leaves nine trips 26 to 34 minutes off.
7. **81**: read at Brná and the shopping centre it is every 15 minutes both ways; the ends repeat every hour. Three plain lines there and back (after the review; two circuits of four rows before, also 9 buses): Církvice – Chlumec every 30, Brná – Přestanov and Brná – shopping centre every 60, 5 + 2 + 2 buses. Every stretch keeps its number of buses. All minutes from Církvice and Brná are real. Přestanov (:24, really 15:26) and the shopping centre (:11, really :13) are 2 minutes early, so that the bus has 2 minutes at Brná; the exact minutes need 11 buses. The bus of :28 at the shopping centre starts at Chlumec at :19, and the real 14:04, 15:04 and 16:04 from Chlumec start at the shopping centre. Přestanov hourly each way: three real buses each way, one an hour in its own two hours.
8. **85**: every departure from Strážky by Neznabohy. Dolní Zálezly needs 120 minutes for its round, as a round to Vaňov does, so every fourth departure goes there with no bus more. That bus is given two things the real one doesn't have: the stop Vaňov on the way out (2 minutes) and Neznabohy on the way back (3 minutes), so that Vaňov keeps a bus every 30 minutes and the centre a direct bus to Neznabohy (really 12:11 and 13:41).
9. **86** to Strážky always by Neznabohy (really 12:47 and 14:47).
10. **89**: two lines of two rows, 2 + 2 buses (one line of four rows needs 4 too). From Ryjice always by Metal: no bus more, and it keeps the direct bus from the centre and Neštěmice to Metal (really two on 89, two on 73).
11. **70 at Divadlo**: Klíše lázně is only named (coordinator); 71 serves the road.
12. **Stop names**: 15 as in the save, 59 as on the regional pages. Guesses: the six stops put in Trmice (Edisonova, Gogolova, Nad zámkem, Zámecká, Metal, Jezero Milada; on every trip they lie between Trmice stops or between Koštov and Trmice, and no regional line names them), Koštov konečná = Koštov, osada (the same minutes as on 457), Svádov nádraží = Svádov, železniční stanice, Svádov obec = Svádov, obec.

## Turns (own simulation, real running times)
| Simutrans line | Minutes at the end of each row |
|---|---|
| 70 | Mojžíř 12, Divadlo 7 |
| 71 | Skalka 16, Vozovna DP 0 |
| 72 | Staré Předlice 10, Severní Terasa 2 |
| 72 + 88 | Severní Terasa 3, Severní Terasa 9 |
| 73 | osada 9, Karla IV. 5, Václavské náměstí 17, Karla IV. 5 |
| 74 + 75 | Skalka 22, obchodní centrum 2, Pod Vyhlídkou 23, obchodní centrum 2 |
| 76 | Pod Vyhlídkou 5, Všebořice 12 |
| 80 | Mírová 11, Karla IV. 5 |
| 80 Divadlo | Divadlo 20, Karla IV. 4 |
| 84 | Dobětice točna 2, Všebořice 12 |
| 87 | Dobětice točna 2, Mírová 7 |
| 88 | Žežická 5, Mírová 11 |
| 77 | Václavské náměstí 5, Severní Terasa 2, Václavské náměstí 4, Severní Terasa 2 |
| 78 | obchodní centrum 2, Václavské náměstí 4 |
| 79 | Vozovna DP 18, Nové krematorium 10, Vozovna DP 18 |
| 81 Církvice | Chlumec 25, Církvice 12 |
| 81 Přestanov | Přestanov 6, Brná 2 |
| 81 Všebořice | obchodní centrum 42, Brná 2 |
| 83 | Olešnice 3, Předlice Kolonie 26, Olešnice 3, Vozovna DP 26 |
| 85 | Vaňov 29, Vaňov 29, Vaňov 29, Strážky 4, Strážky 4, Strážky 4 |
| 85 Dolní Zálezly | Dolní Zálezly 14, Strážky 1 |
| 86 | Strážky 1, Všebořice 12 |
| 89 Ryjice | Ryjice 21, Václavské náměstí 19 |
| 89 Sibiřská | Sibiřská 27, Václavské náměstí 38 |
| 90 | hlavní nádraží 23, Vozovna DP 40 |
| 92 | Nové krematorium 12, Pod Vyhlídkou 53 |

Under 2 minutes only 71 at Vozovna DP (0, recorded), 86 at Strážky (1, recorded) and 85 Dolní Zálezly at Strážky (1, recorded at 12:57 and 14:27). At Kojetice 79 goes straight on (recorded). The slowest real runs of 13:00–18:00 need no vehicle more.

## Not typed
Night 41, 42, 43, 46; single trips 82 (7:04) and 91 (4:25); Skibus 595010; the cable car 595901. 70 beyond Divadlo (12 trips to or from Klíše lázně 12:00–20:00). 73 by Metal and Jezero Milada (13:12, 14:33, 16:52, 18:04, 18:39): on 77 and 89. Trolleybuses that end in the centre or go home: 84 from Mírové náměstí and V Rokli, 70 at 16:03 and 18:28, 80 at 17:53, 19:20, 19:28 and 19:58, 71 at 18:36 and 19:01. 88 in the evening from and to Severní Terasa and the 19:53 to Pod Vyhlídkou.

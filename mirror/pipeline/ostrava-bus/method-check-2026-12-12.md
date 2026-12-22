# Method check, 12 and 22 Dec 2026: the Ostrava bus sheet on the timetable of Tue 15 Dec 2026

Scripts: `scripts/new_state_2026_12_15.py` (trips of 15 Dec, the design, sizes), `scripts/switching_2026_12.py` (buses that change line), `../kraj/ostrava_stops.py` (stop lists), `../kraj/adapters/ostrava-bus.py` + `../kraj/ostrava_bus_spec.py` (the page `Ostrava buses.html`). Big-city rules (afternoon peak per line, its own anchor; `kb/rules/city-fleet-sheets.md`), not the regional method. Every line but 62 is in the save: fewest moves, change list on the page. Redone on 22 Dec 2026 against the save (sections 3 to 8).

## 1. Old state still rebuilds

`run.py` on the 30 Sep raw data (a copy of the pipeline in a scratch folder) gives derived files equal to the published ones and `Ostrava Bus Vypravenost.html` byte-identical, when `hubs.json` is the published one: the README recipe (copy `odis.json` and `hubs.json` from `_snapshots/2026-10-25`) is out of date, because the sad B. Němcové hub reads the Opavsko sheet as it is now. No pipeline script was changed.

## 2. Every published row against the 15 Dec trips

Each row's real departures 12:00-20:00 from its terminus to its end, 30 Sep version against 15 Dec version (`same` = same minutes and running times).

| Card | Row | Result | Left | New |
|---|---|---|---|---|
| 28 | Hranečník → Václavovice, točna (via Václavovice, střed) | DEPS | 12:47, 13:26, 14:06, 14:46, 15:26, 16:06, 16:44, 18:06 | 12:44, 13:24, 14:04, 14:44, 15:24, 16:04, 16:42, 18:04 |
| 28 | Václavovice, točna → Hranečník (via Václavovice, U Slívy) | DEPS | 13:10, 13:49, 14:29, 15:09, 15:49, 16:29, 17:07, 18:28 | 13:07, 13:47, 14:27, 15:07, 15:47, 16:27, 17:05, 18:26 |
| 28 | Hranečník → Václavovice, točna (via Václavovice, U Slívy) | DEPS | 12:47, 13:26, 14:06, 14:46, 15:26, 16:06, 16:44, 18:06 | 12:44, 13:24, 14:04, 14:44, 15:24, 16:04, 16:42, 18:04 |
| 28 | Václavovice, točna → Hranečník (via Václavovice, střed) | DEPS | 13:10, 13:49, 14:29, 15:09, 15:49, 16:29, 17:07, 18:28 | 13:07, 13:47, 14:27, 15:07, 15:47, 16:27, 17:05, 18:26 |
| 32 | Moravská Ostrava, Křižíkova → Přívoz, Outlet centrum (via Přívoz, Hlučínská) | deps same, runtime |  |  |
| 32 | Přívoz, Outlet centrum → Moravská Ostrava, Křižíkova  | DEPS | 12:01, 13:01, 13:31, 14:01, 15:02, 16:02, 17:01, 18:01, 19:01, 19:54 | 12:02, 13:02, 13:32, 14:02, 15:03, 16:03, 17:02, 18:02, 19:02, 19:55 |
| 32 | Moravská Ostrava, Křižíkova → Přívoz, Outlet centrum (via Přívoz, Hálkova) | deps same, runtime |  |  |
| 32 | Přívoz, Outlet centrum → Moravská Ostrava, Křižíkova  | DEPS | 12:01, 13:01, 13:31, 14:01, 15:02, 16:02, 17:01, 18:01, 19:01, 19:54 | 12:02, 13:02, 13:32, 14:02, 15:03, 16:03, 17:02, 18:02, 19:02, 19:55 |
| 33 | Přívoz, Oderská → Moravská Ostrava, Křižíkova  | DEPS | 19:28 | 19:27 |
| 33 | Moravská Ostrava, Křižíkova → Přívoz, Oderská  | deps same, runtime |  |  |
| 34 | Hlučín, Bobrovníky → Moravská Ostrava, Křižíkova  | deps same, runtime |  |  |
| 34 | Moravská Ostrava, Křižíkova → Hlučín, Bobrovníky  | deps same, runtime |  |  |
| 34 | Moravská Ostrava, Křižíkova → Hlučín, autobusové nádraží  | deps same, runtime |  |  |
| 34 | Hlučín, autobusové nádraží → Moravská Ostrava, Křižíkova  | DEPS |  | 19:59 |
| 44 | Svinov, průmyslová zóna Dubí → Poruba, Otakara Jeremiáše  | DEPS | 14:26, 14:46, 15:06, 15:26, 16:06, 16:26, 17:07, 17:22 |  |
| 44 | Poruba, Otakara Jeremiáše → Svinov, průmyslová zóna Dubí  | DEPS | 13:56, 14:16, 14:36, 14:56, 15:36, 15:56, 16:36, 16:56 |  |
| 45 | Poruba, Dílny Dopravního podniku Ostrava → Vítkovice, průmyslová zóna Rudná  | DEPS | 12:37, 12:52, 13:12, 13:32, 13:52, 14:12, 14:32, 14:52, 15:12, 15:32, 15:52, 16:12, 16:32, 16:52, 17:12 |  |
| 45 | Vítkovice, průmyslová zóna Rudná → Poruba, Dílny Dopravního podniku Ostrava  | DEPS | 12:54, 13:28, 13:51, 14:06, 14:18, 14:28, 14:48, 15:04, 15:24, 15:44, 16:04, 16:24, 16:49 |  |
| 50 | Nová Bělá, Krmelínská → Moravská Ostrava, Porážková  | deps same, runtime |  |  |
| 50 | Moravská Ostrava, Porážková → Nová Bělá, Krmelínská  | deps same, runtime |  |  |
| 52 | Šilheřovice, Paseky → Moravská Ostrava, Křižíkova  | DEPS | 16:45 | 16:42 |
| 52 | Moravská Ostrava, Křižíkova → Šilheřovice, Paseky  | DEPS | 17:35 | 17:34 |
| 56 | Ludgeřovice, kostel → Moravská Ostrava, Křižíkova  | deps same, runtime |  |  |
| 56 | Moravská Ostrava, Křižíkova → Ludgeřovice, kostel  | deps same, runtime |  |  |
| 56 | Hlučín, autobusové nádraží → Moravská Ostrava, Křižíkova  | DEPS | 16:39 | 16:36 |
| 56 | Moravská Ostrava, Křižíkova → Hlučín, autobusové nádraží  | deps same, runtime |  |  |
| 56 | Moravská Ostrava, Křižíkova → Hlučín, sídliště OKD  | deps same, runtime |  |  |
| 56 | Hlučín, sídliště OKD → Moravská Ostrava, Křižíkova  | deps same, runtime |  |  |
| 56 | Moravská Ostrava, Křižíkova → Hlučín, Darkovičky  | deps same, runtime |  |  |
| 56 | Hlučín, Darkovičky → Moravská Ostrava, Křižíkova  | deps same, runtime |  |  |
| 62 | Kunčice, Nová huť garáže → Hrabůvka, Sámova  | deps same, runtime |  |  |
| 67 | Moravská Ostrava, Křižíkova → Hlučín, autobusové nádraží  | deps same, runtime |  |  |
| 67 | Hlučín, autobusové nádraží → Moravská Ostrava, Křižíkova  | DEPS | 12:36 | 12:32 |
| 68 | Šilheřovice, Ricka → Moravská Ostrava, Křižíkova  | DEPS | 19:26 | 19:25 |
| 68 | Moravská Ostrava, Křižíkova → Šilheřovice, Ricka  | deps same, runtime |  |  |
| 68 | Moravská Ostrava, Křižíkova → Šilheřovice, Paseky  | deps same, runtime |  |  |
| 68 | Šilheřovice, Paseky → Moravská Ostrava, Křižíkova  | deps same, runtime |  |  |
| 78 | Hrabová, průmyslová zóna jih → Poruba, Opavská  | DEPS | 16:03, 16:23 | 16:13, 17:13 |
| 83 | Dubina → Mošnov, Airport nádraží  | DEPS | 15:02, 19:29 |  |
| 83 | Mošnov, Airport nádraží → Dubina  | DEPS | 16:55 |  |
| 99 | Moravská Ostrava, Městská nemocnice → Slezská Ostrava, Hladnov  | deps same, runtime |  |  |

Every other row of the 47 DPO cards: `same`. 44 / 79: the rows to "Svinov, průmyslová zóna Dubí" show as gone only because the export renames the stop (an export error; DPO's own 44 timetable of 13 Dec has Svinov, PZ Dubí).

## 3. Sizes on the 15 Dec running times (`pattern_need`, mean running time of the leg in the model hours, a turn of at least 2 min)

Recomputed for every Simutrans line with the card's values and with the game's values; the others equal the card and the game.

| Line | Card (30 Sep) | 15 Dec | Game | Why |
|---|---|---|---|---|
| 33 | 1 | 2 | 1 | Oderská → Křižíkova 16 min: in at :29, out at :28 |
| 34B | 3 | 4 | 3 | 29 + 31 min running in a round of 60; Hlučín 19 → 17 leaves 2 min at Křižíkova (0 before) and 18 at Hlučín |
| 48 | 11 | 11 | 10 | one bus missing in the game |
| 56A | 2 | 2 | 2, needs 3 | the values of the two ends are swapped in the game |
| 56B | 1 | 1 | 1 | 28 + 28 min running, two turns of 2 min: nothing to type (the 12 Dec draft moved it a minute for a turn of 3) |
| 68A | 3 | 3 | 3, needs 4 | Ricka has the values of Křižíkova in the game; typed 18, 41, 61 (a minute before the card) for a 2-min turn at Křižíkova on 33 min running |
| 46A | 4 | 4 | 4 | Krásné Pole 13 / 14 → 20 / 21: the trips leave at :21 and :51 all afternoon; turns 5 and 18 min |
| 34A, 49A, 49B | 3, 3, 5 | same | same | 1-min turns at Křižíkova and Poruba, Opavská: left as built, under To check with the value a minute earlier |
| 99 | 1 | 2 | 1 | 13 + 19 min running, every 30 |
| 27C | 2 | 2 | 2 | at the real :35 from Hrabová, statek it would need 3: the bus from Proskovice comes in at :35. Stays :38 |
| 26 | 2 (every 30) | 2 | 3 (every 20) | both close to the timetable; left as built |

## 4. The save of 22 Dec against the cards

`../kraj/ostrava_bus_check.py`: 64 DPO game lines, 217 timed entries, about 2,300 stops, every bus count. The game's habit: an All off entry with the card's value, then the
departure entry a minute later at the real minute; 13 lines turn at Plynárny and are timed there only. What differs is either on the page's
change list (state `cards`, `chk`) or in the state's `keep` with its reason:
- values: 26, 35, 44C (the game has older or real minutes), 33, 44B, 52, 96 (1 min), 22, 28, 97, 99 (a far end with a 0-min turn has no timetable);
- bus numbers (from the convoy names): 26, 34B, 50, 61, 99;
- stops where no trip of that direction calls on 15 Dec, all day (state `keep.notrip`, asserted against the JDF): 27C and 48 Žižkovská, 28 U Pekárny, 32B Hlučínská, 45 Shopping Park,
  46A Družební, 49B Nová Ves (on the change list, the lines are opened anyway); 50 and 96 Jubilejní kolonie, 59A and 59B Požárnická, Tylova, SPORT ARÉNA, 61 Vratimovská (To check only).
The save has no line 62. 50's "stop change" of the draft is none: Náměstí Republiky and Ostrava střed are one stop in the game.

## 5. 62 and 83

- 62: 12:54 from náměstí Ostrava-Jih, 14:10 and 15:02 from Nová huť jižní brána. One round every 480: 14:10 out (14:29), back empty, 15:02 out (15:21), wait, 20:54 (= 12:54) back
  (21:11), 22:10 again: 1 bus. Its other slots 4:54, 6:10, 20:54 and 22:10 are 3 to 7 min from the real 4:51, 6:17, 21:01 and 22:15. The September card had every 60 at :06.
- 83: Mon 13:32, 19:09 / 15:40, 21:00; Tue, Thu, Fri and Sun 12:57 / 14:40; Sat 9:04, 9:19 / 10:55, 11:25; Wed nothing. The game's every 120 holds the 14:40 exactly and the 12:57 at
  13:02 with its one bus, so nothing is typed; every 480 is the other way (To check).

## 6. Buses that change line

The turns of 20 Oct 2026 are in `data/derived/2026-12-15/switching.json`. Joined against apart, every real trip typed: 21 + 81 9 : 8, 22 + 30 4 : 4, 32 + 33 3 : 4 (a circuit of
eight timed entries), 76 + 64 3 : 3, 54 + 49A 10 : 10. All stay apart, as in the save.

## 7. Stops

`../kraj/ostrava_stops.py`: every Simutrans line in typing order, the variant of each row's own typed minutes. The longest is 49B, 169 stops (208 entries in the game with its new
stops). 57 garáže, 62 and the 41 buses at Výškovice, Klášterského run back empty, as in the game. Coverage: every stop DPO buses serve 13:00–19:00 but Heřmanice, Dolina and Parcelní
(22's evening trips 18:30 / 18:55).

## 8. Coach 000273

Read from Zasspoje in its own order (the trips cross midnight). Runs every day. Svinov 8:10, Olomouc 9:30, Brno 10:35, Praha 13:25, Mladá Boleslav 14:20, Hradec Králové 15:30, Pardubice 15:55; back
Pardubice 8:30, Hradec Králové 9:00, Mladá Boleslav 10:30, Praha 12:00, Brno 14:50, Olomouc 16:00, Svinov 17:05. The version of 14 Jun 2026 closes the three stops after Praha until 14 Dec and gives no
times for them; the version of 11 Aug 2024 is still in force, has the same minutes to Praha and theirs. Every 480: round 1440 min, 3 coaches (waits 35 and 425 min).

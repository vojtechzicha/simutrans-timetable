# Method check, Hradec Králové (city), 12 Dec 2026 (bus schedule method v4 with the city rules)

Timetable: CIS JŘ bus and city-transport exports of 9 Dec 2026 (`cr-plan/data/raw/jdf/2026-12-11/`), Tue 15 Dec 2026. All 41 licences of `scope.json` were read from the version valid on that day; the trolleybus lines 2, 3, 4, 6, 7, 21 and 27 are only in the city-transport export, line 1 is in both and its newest version (from 27 Apr 2026, traction T) is read; the trip counts equal `scope.json`. Licences 615022, 615033, 615053 and 615054 run no trip on a Tuesday. Written by `authoring/write_method_check.py`.

**Model hours.** City rule (`rules/city-fleet-sheets.md`, Which day): 15:00-17:00, or the line's own busiest two hours in 13:00-18:00 where they have more than one departure more (`lib.line_anchor`; 5, 7, 13, 14, 18, 27). Set by hand where the line's own pattern runs outside them, said on the card: 6 (ends 15:11), 8 (daytime line), 9 (the alternating pattern from 15:41), 10 (the Říčařova shuttle from 15:19), 19 (ends 14:58), and the 15:00-17:00 of both 16 branches. A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00; city lines are modelled at their peak, so the trips outside the model hours are off the pattern by design (listed per card).

## Summary

- 41 licences, 27 lines with 4 or more workday trips (the plan's count); 24 of them on 34 Simutrans lines with 78 buses and trolleybuses. Trolleybus lines (traction T, `config.line_modes`): 1, 2, 3, 4, 6, 7, 21, 27.
- Not modelled (17): 20 (Vysoká nad Labem – Podzámčí – Pod Strání, four trips a day (in the afternoon Pod Strání 13:45, Vysoká 14:03). Every stop is on 18 Vysoká and on 23, 24 and 27.); 26 (Terminál HD – Stěžery – Stěžírky, four trips a day (in the afternoon Terminál HD 14:35, back 14:55). Every stop is on 3 and on 16.); VT (Vánoční trhy, a loop Terminál HD – Velké náměstí – Terminál HD every 30 minutes from 15:51 to 19:21, only until 23 Dec 2026. See To check.); 51 (Two night trips Dopravní podnik – Dům L (0:01, 1:34); every stop is on other lines.); 52 (Two night trips Dům L – Dopravní podnik (1:07, 3:03); every stop is on other lines.); 5Š (A school trip, one a day (7:30); every stop is on other lines.); 10Š (A school trip, one a day (13:11); every stop is on other lines.); 11Š (A school trip, one a day (7:17); every stop is on other lines.); 12Š (A school trip, one a day (7:25); every stop is on other lines.); 15Š (A school trip, one a day (7:15); every stop is on other lines.); 16Š (A school trip, one a day (7:11); every stop is on other lines.); 23Š (A school trip, one a day (7:21); every stop is on other lines.); 25Š (A school trip, one a day (7:24); every stop is on other lines.); 11R (Extra trips, Terminál HD – Parlament 5:40 and 6:40; every stop is on other lines.); 17R (Extra trips, Parlament – Terminál HD 14:33; every stop is on other lines.); 18R (Extra trips, Podzámčí – Parlament 5:28 and 6:28; every stop is on other lines.); 27R (Extra trips, Pod Strání – Pouchov Sokolovna 5:32 and 6:32; every stop is on other lines.)
- 66 timed legs: 57 pass Step 4, 9 do not: 12, 12 Kingspan, 16, 25, 25 Letiště. Each is explained under its line (ends that change during the afternoon, 12 and 25; the one-way Stěžírky return of 16).
- Approximate lines (on the To check list): 12, 25 and the 16 legs back from Chaloupky. Window slots with no real trip within 3 min: 11 (27 from Pod Strání 14:00; 14 from Jungmannova 16:14; 14 from Slezské Předměstí - Cihelna 16:20; 12 from Březhrad 16:46; 12 from Slezské Předměstí - Cihelna 15:09; 12 Kingspan from Březhrad 16:31; 16 from Chaloupky 15:55; 25 from Podzámčí 15:22; 25 from Truhlářská 15:51; 25 Letiště from Podzámčí 16:52; 25 Letiště from Letiště 15:27).
- Real trips typed on two slots: 0. Through trips (9 to Industriální park, the 15 ring) are typed whole on one Simutrans line or read at one point only.
- Coverage: 204 stops served 13:00-19:00, 200 on a line here; exceptions: Podhůrská (One stop beside Podhůří on the Svinary loop: 11 calls there at 13:54, 14:24, 14:54 and 17 at 13:01, 13:40, 14:10, before the model hours of both loops.); Svinary Škvárovka (On the same two trips of 17 to Běleč; also on the regional lines 110 and 115.); Běleč (Two afternoon trips of 17 (15:44, 18:03) go round to Běleč nad Orlicí and back; the village is on the regional lines 110 (Hradecko · Jičínsko) and 115 (Rychnovsko).); Velké náměstí (Only the Christmas-market loop Vánoční trhy (until 23 Dec 2026) stops there.).
- Audits: branch_check 8 legs read at a midpoint, all [ok]; path_check 0 slots whose trip leaves the modelled road; passing_check 9 EACH WAY and 5 ONE WAY, all trips outside the model hours or named extras, each said on its card.
- The longest stop list of a Simutrans line has 124 entries (16, four legs; the limit is 255).
- In the game: no card of any sheet has a Hradec Králové town line and the sheet is not in `data/built.json`, so every line here is a line to build; no change list. (Whether the save already has Hradec Králové lines from before the sheets is not known here.)
- Regional buses on this sheet (Prague rules): none. DPMHK runs no regional line on the day (its only other licence, 610100 Ski bus, runs at weekends). Through: no regional trip leaves a city terminus the minute a city trip ends there except by chance at Terminál HD (at most 12 of 24 trips of one line, every operator). Pooled: other operators. Interleaved: the longest shared stretch is 7 stops (regional 110, 115, 991 by Svinary on the road of 11 / 17), express past 9 city stops, 1-4 trips an afternoon at the minutes of 11 / 17, not in their gaps.

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 1 | 60 | 2 | 4 | 6 (from 13:00) | 21 |
| 1 Kluky | 60 | 1 | 2 | 6 (from 13:00) | 24 |
| 2 | 20 | 3 | 6 | 6 (from 13:00) | 24 |
| 3 | 30 | 5 | 8 | 8 (from 13:00) | 32 |
| 4 | 30 | 2 | 4 | 4.5 (from 13:20) | 21 |
| 6 | 20 | 2 | 6 | 5.5 (from 13:00) | 17 |
| 7 | 15 | 3 | 8 | 9 (from 13:00) | 16 |
| 21 | 40 | 1 | 1.5 | 1.5 (from 13:00) | 27 |
| 27 | 20 | 3 | 6 | 8 (from 13:00) | 23 |
| 13 | 30 | 2 | 4 | 5 (from 13:00) | 25 |
| 23 | 20 | 3 | 6 | 6 (from 13:00) | 23 |
| 24 | 20 | 3 | 6 | 7.5 (from 13:50) | 21 |
| 10 | 30 | 2 | 4 | 4.5 (from 14:50) | 14 |
| 10 Industriální park | 480 | 1 | 0.25 | 4.5 (from 14:50) | 17 |
| 14 | 20 | 4 | 6 | 6 (from 13:00) | 30 |
| 11 | 30 | 2 | 2 | 2 (from 13:00) | 49 |
| 17 | 30 | 2 | 2 | 2 (from 13:00) | 52 |
| 19 | 30 | 2 | 2 | 2 (from 13:00) | 38 |
| 8 | 60 | 1 | 2 | 1 (from 13:00) | 21 |
| 5 Slatina | 240 | 1 | 1.5 | 4 (from 13:30) | 28 |
| 5 Divec | 240 | 2 | 1.5 | 4 (from 13:30) | 33 |
| 9 | 40 | 2 | 3 | 6.5 (from 14:00) | 26 |
| 9 Lesní hřbitov | 40 | 2 | 3 | 6.5 (from 14:00) | 29 |
| 12 | 30 | 3 | 4 | 8.5 (from 13:20) | 34 |
| 12 Kingspan | 30 | 3 | 4 | 8.5 (from 13:20) | 35 |
| 15 | 120 | 2 | 2 | 7 (from 15:10) | 38 |
| 15 Předměřice | 120 | 3 | 2 | 7 (from 15:10) | 34 |
| 15 Správčice | 120 | 1 | 1 | 7 (from 15:10) | 39 |
| 16 | 60 | 5 | 4 | 10.5 (from 14:00) | 47 |
| 16 Kozlovka | 120 | 4 | 4 | 10.5 (from 14:00) | 35 |
| 18 | 120 | 2 | 1.5 | 4.5 (from 13:10) | 30 |
| 18 Vysoká | 120 | 1 | 1 | 4.5 (from 13:10) | 46 |
| 25 | 60 | 1 | 2 | 5 (from 14:30) | 26 |
| 25 Letiště | 60 | 2 | 2 | 5 (from 14:30) | 31 |

## Buses that change line

Read at every terminus of the sheet's lines with every DPMHK line: Navaznosti.txt "M" rows (none: the DPMHK JDFs have no Navaznosti file), arrivals of one line followed by departures of another at a constant wait, one to one, where the first line's own next departure does not take the bus (the national scan `cr-plan/data/derived/interline.txt` lists 2 <-> 9 and 9 <-> 24 both ways and 20 one-way candidates, all here), and stops where one line only arrives and another only leaves. Terminál HD and Slezské Předměstí - Cihelna are pulse hubs where nearly every line arrives and leaves within minutes, so a constant wait there is no evidence by itself; a trolleybus line (T) and a bus line (A) cannot share vehicles. There is no vehicle record for these lines yet.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 2 <-> 9 | Terminál HD | 2 arrives :00 / :20 / :40, 9 leaves :01 / :21 / :41 (18 of 23); 9 arrives :02, 2 leaves :04 (18 of 20). 2 is a trolleybus line, 9 a bus line. | No: different vehicles; the scan's both-ways hit is the hub phase. |
| 9 <-> 24 | Terminál HD | 9 arrives :02 / :22 / :42, 24 leaves 7 min later (18 of 20); 24 arrives :15 / :35 / :55, 9 leaves 6 min later (15 of 23). Own turns 19 and 14 min. Both bus lines, both every 20, so any phase gives a constant wait; no M row, no vehicle record. | No (no evidence beyond the hub phase); to check against the vehicle records when the buses are read. |
| 24 -> 23 | Pod Strání | 24 arrives :08 / :28 / :48 as 23 leaves (16 of 23, 0 min); 27 arrives at the same minutes. 24 leaves again 6 min after it arrives, 23 11 min. | No: each turns on its own; terminus phase. |
| 1 -> 2 | Nový Hradec Králové | 1 arrives :14 / :34, 2 leaves :16 / :36 (16 of 16); back 19 min against 2's own 8. | No: one way only, both every 20. |
| 1, 6, 4, 7, 13, 19 -> 24 / 4 / 7 / 2 | Terminál HD | 1 -> 24 1 min (17 of 18), 6 -> 24 1 min, 13 -> 4 2 min, 19 -> 7 1 min, 7 -> 4 2 min, 2 -> 4 0 min: trolleybus / bus pairs or one-way phases of 20- and 30-minute lines. | No. |
| 3 -> 12, 14 -> 27, 14 -> 23, 23 -> 6 | Slezské Předměstí - Cihelna | 3 -> 12 2 min (12 of 24), 14 -> 27 2 min, 23 -> 6 1 min: trolleybus / bus. 14 -> 23 12 min (9 of 11), one way, against 14's own 16. | No. |
| 6 -> ? | Slezské Předměstí - Cihelna | After 14:32, 6 only arrives (14:48, 15:08, 15:28); 3 leaves at 11, 6 and 1 min after, 27 at 18, 18 and 18: no line takes them at a steady wait. | No: the trolleybuses end there. |
| 11 -> 17 | Terminál HD | 1 min twice (16:13, 16:43), then 13 min. | No. |
| 16 / 18 / 25 | Podzámčí | 16 -> 25 waits 0, 6, 10, 6, 2; 18 -> 25 4, 1, 3, 3, 7; 25 -> 18 0, 5, 1. | No: no steady wait. |
| 25 Letiště -> 25 Truhlářská | Podzámčí | Same line: the buses change end (16:00 from Letiště, 16:52 to Truhlářská). | Two Simutrans lines: one alternating line needs as many buses (3). |
| 9 through Terminál HD | Terminál HD | Same line: 9 buses from Malšovice / Lesní hřbitov run on to Industriální park and back (13:22, 15:42, 16:42; 14:18, 15:52, 16:52). | Read at Terminál HD on 9's legs; the extension is listed (its stops are on 10 Industriální park and 15). |
| 15 ring | Předměřice, Panelárna / Letiště | Same line: buses go round the ring through Správčice. | The two whole ring trips (15:55, 16:46) are one Simutrans line; no ring trip is split over two lines. |

## Line by line

### 1 MHD HRADEC KRÁLOVÉ linka: 1   Hradec Králové,,Terminál HD - Hradec Králové,, Kluky Planetárium

Trolleybus. Terminál HD every 20 (:14, :34, :54), the :34 on to Kluky; Nový Hradec Králové :27 and :47, Kluky :04 (through Nový Hradec Králové at :07), exact all afternoon. Kluky runs hourly to 17:04 and has 3+ trips each way 13:00-19:00, so it is a branch with its own Simutrans line (`notvia` Kluky keeps its trips off the main legs). One alternating line would need 3 trolleybuses as well (2 + 1 apart), so the branches stay apart (shortest-wait rule). Window 15:00-17:00: all four legs exact. The evening trips (18:14, 19:21 to Kluky) are off the pattern.

- **1**, every 60, 2 buses, window 15:00-17:00
  - Hradec Králové, Terminál HD → Hradec Králové, Nový Hradec Králové: ok; slots 15:14 15:54 16:14 16:54, real 15:14 15:54 16:14 16:54; exact / within 3 / all 26 / 28 / 35; 20 min; typed 13 53
  - Hradec Králové, Nový Hradec Králové → Hradec Králové, Terminál HD: ok; slots 15:27 15:47 16:27 16:47, real 15:27 15:47 16:27 16:47; exact / within 3 / all 26 / 28 / 35; 21 min; typed 26 46
- **1 Kluky**, every 60, 1 bus, window 15:00-17:00
  - Hradec Králové, Terminál HD → Hradec Králové, Kluky planetárium: ok; slots 15:34 16:34, real 15:34 16:34; exact / within 3 / all 10 / 10 / 15; 23 min; typed 33
  - Hradec Králové, Kluky planetárium → Hradec Králové, Terminál HD: ok; slots 15:04 16:04, real 15:04 16:04; exact / within 3 / all 11 / 11 / 15; 24 min; typed 3

### 2 MHD HRADEC KRÁLOVÉ linka: 2  Hradec Králové,,Terminál HD - Hradec Králové,, Nový Hradec Králové

Trolleybus. Every 20 both ways all afternoon (Terminál HD :04, Nový Hradec Králové :16), exact. Four short trips Magistrát města - Terminál HD and two Nový Hradec Králové - Zimní stadion run only at night or in the early morning. At Nový Hradec Králové 1 arrives 2 minutes before every 2 leaves (16 of 16): 2 departs every 20 minutes and 1 has its own departure 13 minutes later, and 2 -> 1 does not repeat (19 minutes against 2's own 8), so it is the phase of two 20-minute lines, not a switch.

- **2**, every 20, 3 buses, window 15:00-17:00
  - Hradec Králové, Terminál HD → Hradec Králové, Nový Hradec Králové: ok; slots 15:04 15:24 15:44 16:04 16:24 16:44, real 15:04 15:24 15:44 16:04 16:24 16:44; exact / within 3 / all 43 / 43 / 50; 24 min; typed 3
  - Hradec Králové, Nový Hradec Králové → Hradec Králové, Terminál HD: ok; slots 15:16 15:36 15:56 16:16 16:36 16:56, real 15:16 15:36 15:56 16:16 16:36 16:56; exact / within 3 / all 35 / 45 / 50; 24 min; typed 15

### 3 MHD HRADEC KRÁLOVÉ  linka: 3  Hradec Králové,,PLAČICE - Hradec Králové,, Sleszké Př. CIHELNA

Trolleybus. Cihelna every 15, in turn to Kukleny, Albert (:14, :44) and Plačice (:29, :59); back from Albert :24/:54, Plačice :05/:35. The trolleybuses arrive at Cihelna at :07/:22/:37/:52 and leave 7 minutes later for the other end, so one circuit Cihelna - Albert - Cihelna - Plačice - Cihelna every 30 needs 5 trolleybuses against 6 for two lines (3 + 3, 22-minute turns): taken (city rule: one line over both branches only where it needs fewer vehicles). Plačice trips pass Kukleny, Albert, so the Albert legs have `notvia` Plačice. All four legs exact in 15:00-17:00.

- **3**, every 30, 5 buses, window 15:00-17:00
  - Hradec Králové, Slezské Předměstí - Cihelna → Hradec Králové, Kukleny Albert: ok; slots 15:14 15:44 16:14 16:44, real 15:14 15:44 16:14 16:44; exact / within 3 / all 17 / 19 / 34; 28 min; typed 13
  - Hradec Králové, Kukleny Albert → Hradec Králové, Slezské Předměstí - Cihelna: ok; slots 15:24 15:54 16:24 16:54, real 15:24 15:54 16:24 16:54; exact / within 3 / all 17 / 21 / 34; 28 min; typed 23
  - Hradec Králové, Slezské Předměstí - Cihelna → Hradec Králové, Plačice: ok; slots 15:29 15:59 16:29 16:59, real 15:29 15:59 16:29 16:59; exact / within 3 / all 17 / 18 / 33; 30 min; typed 28
  - Hradec Králové, Plačice → Hradec Králové, Slezské Předměstí - Cihelna: ok; slots 15:05 15:35 16:05 16:35, real 15:05 15:35 16:05 16:35; exact / within 3 / all 17 / 19 / 35; 32 min; typed 4

### 4 MHD HRADEC KRÁLOVÉ linka: 4   Hradec Králové,,Terminál HD - Hradec Králové,,Pod strání

Trolleybus. Every 30, Terminál HD :00 and Pod Strání :06, exact over the whole day (30 / 28 trips). The 15:15 Magistrát města - Terminál HD short trip and two evening trips to Zimní stadion are off the pattern. At Terminál HD 2 arrives at :00 when 4 leaves (9 of 23): the hub phase, not a switch.

- **4**, every 30, 2 buses, window 15:00-17:00
  - Hradec Králové, Terminál HD → Hradec Králové, Pod Strání: ok; slots 15:00 15:30 16:00 16:30, real 15:00 15:30 16:00 16:30; exact / within 3 / all 30 / 30 / 30; 21 min; typed 29
  - Hradec Králové, Pod Strání → Hradec Králové, Terminál HD: ok; slots 15:06 15:36 16:06 16:36, real 15:06 15:36 16:06 16:36; exact / within 3 / all 28 / 28 / 28; 21 min; typed 5

### 6 MHD HRADEC KRÁLOVÉ linka: 6  Hradec Králové,,Terminál HD - Hradec Králové,,Slezské Př. Cihelna

Trolleybus. Every 20 from the morning to the last trips 14:32 from Cihelna and 15:11 from Terminál HD, so the model hours are set to 12:30-14:30 (`anchor` 13:00): exact. After 14:32 the trolleybuses end at Cihelna (14:48, 15:08, 15:28) with no repeating wait to another line (3 at 15:29 once, 23 and 14 at varying waits): no switch.

- **6**, every 20, 2 buses, window 12:30-14:30
  - Hradec Králové, Terminál HD → Hradec Králové, Slezské Předměstí - Cihelna: ok; slots 12:31 12:51 13:11 13:31 13:51 14:11, real 12:31 12:51 13:11 13:31 13:51 14:11; exact / within 3 / all 22 / 24 / 25; 17 min; typed 10
  - Hradec Králové, Slezské Předměstí - Cihelna → Hradec Králové, Terminál HD: ok; slots 12:32 12:52 13:12 13:32 13:52 14:12, real 12:32 12:52 13:12 13:32 13:52 14:12; exact / within 3 / all 21 / 21 / 22; 16 min; typed 11

### 7 MHD HRADEC KRÁLOVÉ linka: 7  Hradec Králové,,Terminál HD - Hradec Králové,,Malšovice U Čechů

Trolleybus. Every 15 until 17:42 (Terminál HD :07, :22, :37, :52; Malšovice - U Čechů :12, :27, :42, :57), exact in the model hours 14:10-16:10 (the line's busiest). Variants by Štefcova and Kino Mladých run only in the morning and evening; two Magistrát města - Terminál HD short trips (14:11, 14:26) and the evening every 20-30 are off the pattern (passing_check EACH WAY at Terminál HD: those six trips).

- **7**, every 15, 3 buses, window 14:10-16:10
  - Hradec Králové, Terminál HD → Hradec Králové, Malšovice - U Čechů: ok; slots 14:22 14:37 14:52 15:07 15:22 15:37 15:52 16:07, real 14:22 14:37 14:52 15:07 15:22 15:37 15:52 16:07; exact / within 3 / all 50 / 50 / 57; 16 min; typed 6
  - Hradec Králové, Malšovice - U Čechů → Hradec Králové, Terminál HD: ok; slots 14:12 14:27 14:42 14:57 15:12 15:27 15:42 15:57, real 14:12 14:27 14:42 14:57 15:12 15:27 15:42 15:57; exact / within 3 / all 50 / 57 / 58; 16 min; typed 11

### 21 MHD HRADEC KRÁLOVÉ linka: 21  Hradec Králové,, Plachta U parku - Hradec Králové,, Plachta U parku

Trolleybus. A loop Plachta - U Parku - town centre - Plachta every 40 from 12:00 to 16:40, then 17:50 and every 40 again (30 minutes later). In 15:00-17:00 the slots 15:20, 16:00, 16:40 are exact, 1 trolleybus.

- **21**, every 40, 1 bus, window 15:00-17:00
  - Hradec Králové, Plachta - U Parku → Hradec Králové, Plachta - U Parku: ok; slots 15:20 16:00 16:40, real 15:20 16:00 16:40; exact / within 3 / all 12 / 12 / 22; 27 min; typed 19

### 27 MHD HRADEC KRÁLOVÉ linka: 27    Hradec Králové,,Slezské Př. Cihelna - Hradec Králové,,Pod strání

Trolleybus. Pod Strání - Benešova - Magistrát - Cihelna every 20 from 14:00 (Pod Strání :00 / :20 / :40, Cihelna :06 / :26 / :46), passes Step 4 in the line's busiest hours 13:50-15:50 (5 of 6 slots; 14:00 falls between the 13:50 and 14:10). Before 14:00 about every 30, with trips to and from Nový Hradec Králové (12:23, 13:23, 14:23; 12:46, 13:46) and two from Alessandria (13:44, 14:16, from the garage side): off the pattern (passing_check EACH WAY at Zimní stadion).

- **27**, every 20, 3 buses, window 13:50-15:50
  - Hradec Králové, Pod Strání → Hradec Králové, Slezské Předměstí - Cihelna: ok; slots 14:00(-) 14:20 14:40 15:00 15:20 15:40, real 13:50 14:10 14:20 14:41 15:00 15:20 15:40; exact / within 3 / all 21 / 29 / 50; 23 min; typed 19
  - Hradec Králové, Slezské Předměstí - Cihelna → Hradec Králové, Pod Strání: ok; slots 14:06 14:26 14:46 15:06 15:26 15:46, real 13:51 14:06 14:26 14:44 15:06 15:26 15:46; exact / within 3 / all 29 / 32 / 46; 22 min; typed 5

### 13 MHD HRADEC KRÁLOVÉ linka: 13   Hradec Králové,, TERMINÁL HD - Hradec Králové,, RUSEK ŠKOLA

Bus. Every 30 (Terminál HD :05, :35; Rusek, škola :04, :34), exact in the model hours 13:40-15:40 (the line's busiest). Short trips from Rusecká (12:00, 13:40, 14:10) and to it (18:35) are off the pattern; their stops are on the line. At Terminál HD 13 arrives 2 minutes before 4 leaves (16 of 16): 4 is a trolleybus line, 13 a bus line, so that is the hub phase.

- **13**, every 30, 2 buses, window 13:40-15:40
  - Hradec Králové, Terminál HD → Hradec Králové, Rusek škola: ok; slots 14:05 14:35 15:05 15:35, real 14:05 14:35 15:05 15:35; exact / within 3 / all 21 / 21 / 26; 25 min; typed 4
  - Hradec Králové, Rusek škola → Hradec Králové, Terminál HD: ok; slots 14:04 14:34 15:04 15:34, real 14:04 14:34 15:04 15:34; exact / within 3 / all 18 / 20 / 26; 24 min; typed 3

### 23 MHD HRADEC KRÁLOVÉ linka: 23  Hradec Králové,,Pod Strání - Hradec Králové,,Kingspan

Bus. Pod Strání - Fakultní nemocnice UK - Magistrát - Cihelna every 20 until 16:45 (Pod Strání :08 / :28 / :48, Cihelna :16 / :36 / :56, no 15:56), exact in 15:00-17:00 (16:45 is 3 minutes off). From 16:45 every 30: off the pattern (passing_check ONE WAY at Štefánikova). At Pod Strání 24 arrives at :08 / :28 / :48 just as 23 leaves (16 of 23, 0 minutes), and 27 too: both 24 and 23 turn on their own within 6 and 11 minutes (24's own next departure takes its buses), and 27 is a trolleybus line, so it is the phase of the terminus.

- **23**, every 20, 3 buses, window 15:00-17:00
  - Hradec Králové, Pod Strání → Hradec Králové, Slezské Předměstí - Cihelna: ok; slots 15:08 15:28 15:48 16:08 16:28 16:48, real 15:08 15:28 15:48 16:08 16:28 16:45; exact / within 3 / all 28 / 32 / 49; 23 min; typed 7
  - Hradec Králové, Slezské Předměstí - Cihelna → Hradec Králové, Pod Strání: ok; slots 15:16 15:36 15:56 16:16 16:36 16:56, real 15:16 15:36 15:56 16:16 16:36 16:56; exact / within 3 / all 29 / 37 / 46; 21 min; typed 15

### 24 MHD HRADEC KRÁLOVÉ linka: 24  Hradec Králové,,Terminál HD - Hradec Králové,,Pod Strání

Bus. Terminál HD - Fakultní nemocnice - Třebeš - Pod Strání every 20 (Terminál HD :09 / :29 / :49, Pod Strání :14 / :34 / :54), exact in 15:00-17:00. Extras Pod Strání 14:39, 15:45 and Terminál HD 15:17, and the evening every 30 from 17:37, are off the pattern (passing_check ONE WAY at Štefánikova).

- **24**, every 20, 3 buses, window 15:00-17:00
  - Hradec Králové, Terminál HD → Hradec Králové, Pod Strání: ok; slots 15:09 15:29 15:49 16:09 16:29 16:49, real 15:09 15:17 15:29 15:49 16:09 16:29 16:49; exact / within 3 / all 40 / 45 / 50; 19 min; typed 8
  - Hradec Králové, Pod Strání → Hradec Králové, Terminál HD: ok; slots 15:14 15:34 15:54 16:14 16:34 16:54, real 15:14 15:34 15:45 15:54 16:14 16:34 16:54; exact / within 3 / all 37 / 43 / 50; 21 min; typed 13

### 10 MHD HRADEC KRÁLOVÉ linka: 10  Hradec Králové,, Terminál HD - Hradec Králové,,lndustriální park Plotiště

Bus. Until 13:44 a ring Terminál HD - Plácky - Plotiště - Nadjezd - Terminál HD (both ways), then from 14:19 a shuttle to Plotiště, Říčařova, every 30 from 15:19 to 18:08. The model hours are set to 16:00-18:00 (`anchor` 16:30): exact. The ring stops (Plotiště U Brandů, pošta, škola, Nadjezd, Na Okrouhlíku) are all on 15. One round trip a day in the afternoon runs Terminál HD - Plotiště, kostel - Kotrčova - ČKD - Plotiště - Industriální park Plotiště (14:58, back 15:21): Kotrčova has no other bus, so it is its own Simutrans line every 480 at those real minutes (Step 8, only service), 1 bus; it also carries Industriální park and ČKD - Plotiště, which 9's through trips serve.

- **10**, every 30, 2 buses, window 16:00-18:00
  - Hradec Králové, Terminál HD → Hradec Králové, Plotiště Říčařova: ok; slots 16:19 16:49 17:19 17:49, real 16:19 16:49 17:19 17:49; exact / within 3 / all 11 / 11 / 13; 14 min; typed 18
  - Hradec Králové, Plotiště Říčařova → Hradec Králové, Terminál HD: ok; slots 16:08 16:38 17:08 17:38, real 16:08 16:38 17:08 17:38; exact / within 3 / all 7 / 9 / 13; 14 min; typed 7
- **10 Industriální park**, every 480, 1 bus, window 14:00-16:00
  - Hradec Králové, Terminál HD → Hradec Králové, Industriální park Plotiště: ok; slots 14:58, real 14:58; exact / within 3 / all 1 / 1 / 2; 17 min; typed 357
  - Hradec Králové, Industriální park Plotiště → Hradec Králové, Terminál HD: ok; slots 15:21, real 15:21; exact / within 3 / all 1 / 1 / 2; 16 min; typed 380

### 14 MHD HRADEC KRÁLOVÉ linka: 14  Hradec Králové,,Jungmannova - Hradec Králové,,Rusecká

Bus. Jungmannova - Cihelna every 20 from 13:14 to 16:00, so the model hours are the line's busiest, 14:30-16:30: 5 of 6 slots on a real trip each way (16:14 / 16:20 are the first slots after the pattern ends). Later the buses run every 30-40 and most turn at Kingspan (16:21, 17:06, 17:30; back 17:00) or run to Rusecká in the evening: short workings that replace the pattern after the peak, so not their own line (city rule); off the pattern (passing_check EACH WAY at Pouchov kostel). At Cihelna 14 -> 27 at 2 minutes (10 of 12) is a bus -> trolleybus pair; 14 -> 23 at 12 minutes (9 of 12) does not repeat the other way (23 -> 14 at 9 minutes against 23's own 5): no switch.

- **14**, every 20, 4 buses, window 14:30-16:30
  - Hradec Králové, Jungmannova → Hradec Králové, Slezské Předměstí - Cihelna: ok; slots 14:34 14:54 15:14 15:34 15:54 16:14(-), real 14:34 14:54 15:14 15:34 15:54; exact / within 3 / all 17 / 18 / 25; 30 min; typed 13
  - Hradec Králové, Slezské Předměstí - Cihelna → Hradec Králové, Jungmannova: ok; slots 14:40 15:00 15:20 15:40 16:00 16:20(-), real 14:40 15:00 15:20 15:40 16:00 16:25; exact / within 3 / all 16 / 17 / 24; 29 min; typed 19

### 11 MHD HRADEC KRÁLOVÉ linka: 11  Hradec Králové,, TERMINÁL HD  -  Hradec Králové,, TERMINÁL HD

Bus. A one-way loop Terminál HD - Parlament - Svinary - Malšovice - Terminál HD every 30 (:24, :54), 49 minutes, exact in 15:00-17:00. The 13:54, 14:24 and 14:54 also call at Podhůrská (one stop beside Podhůří): before the model hours, so Podhůrská is a coverage exception (passing_check ONE WAY at Podhůrská: these three). 11 and 17 run the same loop in opposite directions; at Terminál HD 11 -> 17 happens at 1 minute twice (16:13/16:14, 16:43/16:44) and not again, and each loop turns on its own: no switch.

- **11**, every 30, 2 buses, window 15:00-17:00
  - Hradec Králové, Terminál HD → Hradec Králové, Terminál HD: ok; slots 15:24 15:54 16:24 16:54, real 15:24 15:54 16:24 16:54; exact / within 3 / all 18 / 22 / 23; 49 min; typed 23

### 17 MHD HRADEC KRÁLOVÉ linka: 17  Hradec Králové,, TERMINÁL HD  -   Hradec Králové,, TERMINÁL HD

Bus. The opposite loop of 11, every 30 from 14:44 (:14, :44), 52 minutes, exact in 15:00-17:00. Before 14:44 it runs at :01 / :40 / :10 by Podhůrská (off the pattern; Podhůrská is a coverage exception); the 15:44 and 18:03 go round by Svinary, Škvárovka and Běleč (Běleč nad Orlicí), which the regional lines 110 and 115 serve: a coverage exception with that reason.

- **17**, every 30, 2 buses, window 15:00-17:00
  - Hradec Králové, Terminál HD → Hradec Králové, Terminál HD: ok; slots 15:14 15:44 16:14 16:44, real 15:14 15:44 16:14 16:44; exact / within 3 / all 5 / 5 / 23; 52 min; typed 13

### 19 MHD HRADEC KRÁLOVÉ linka :19  Hradec Králové,,Terminál HD - Hradec Králové,, Slezské Př. - Cihelna

Bus. A loop Terminál HD - Zimní stadion - the Fakultní nemocnice grounds - Terminál HD every 30 from 6:58; the last two (14:28, 14:58) end at Magistrát města on the way back (`core_to` Magistrát města). No afternoon service after 15:00, so the model hours are 13:00-15:00 (`anchor` 13:30): exact, 2 buses. The 15:45 FN Pohotovost - Cihelna (a bus going to the garage side) is off the pattern.

- **19**, every 30, 2 buses, window 13:00-15:00
  - Hradec Králové, Terminál HD → Hradec Králové, Terminál HD: ok; slots 13:28 13:58 14:28 14:58, real 13:28 13:58 14:28 14:58; exact / within 3 / all 17 / 17 / 17; 38 min; typed 27

### 8 MHD HRADEC KRÁLOVÉ linka: 8   Hŕadec Králové,,Terminál HD - Hradec Králové,,Malšovice - U Čechů

Bus. A daytime line, 6:27-13:49, hourly from 11:23 (Terminál HD :23, Malšovice - U Střelnice :49). It has no afternoon pattern, so it is modelled at its daytime pattern (method: "A line with no afternoon service is modelled at its daytime pattern"), model hours 12:00-14:00 (`anchor` 12:30): exact, 1 bus. VŠ koleje has no other line. Its morning trips by Husův pomník to Malšovice - U Čechů are off the pattern.

- **8**, every 60, 1 bus, window 12:00-14:00
  - Hradec Králové, Terminál HD → Hradec Králové, Malšovice - U Střelnice: ok; slots 12:23 13:23, real 12:23 13:23; exact / within 3 / all 3 / 3 / 4; 21 min; typed 22
  - Hradec Králové, Malšovice - U Střelnice → Hradec Králové, Terminál HD: ok; slots 12:49 13:49, real 12:49 13:49; exact / within 3 / all 3 / 3 / 4; 21 min; typed 48

### 5 MHD HRADEC KRÁLOVÉ linka:5  Hradec Králové,, Terminál HD -  Divec

Bus. Two ends in turn, each about every 70 minutes, no repeating minute (Slatina 13:30, 14:45, 16:00, 17:05, 18:18; Divec 13:56, 15:21, 16:31, 17:35, 18:58). Model hours 15:10-17:10 (the line's busiest). Every 72 with one slot also passes Step 4 there (one slot in the window), but it hits 1 real trip exactly over the day; three real round trips of one bus every 240 hit 3 (Slatina) and 3 (Divec) and pass, so they are used (Step 4 rule 3; v4: an exact multi-slot row on a long interval). Slatina 1 bus, Divec 2 (the 16:31 leaves Terminál HD one minute after the 15:57 from Divec arrives, the 17:35 before the 17:08 is back). Divec and Slatina are also on the regional lines 111 and 112 (Rychnovsko / Náchodsko).

- **5 Slatina**, every 240, 1 bus, window 15:10-17:10
  - Hradec Králové, Terminál HD → Hradec Králové, Slatina: ok; slots 16:00 17:05, real 16:00 17:05; exact / within 3 / all 3 / 3 / 13; 27 min; typed 4 104 179
  - Hradec Králové, Slatina → Hradec Králové, Terminál HD: ok; slots 15:16 16:31, real 15:16 16:31; exact / within 3 / all 4 / 4 / 13; 28 min; typed 36 135 210
- **5 Divec**, every 240, 2 buses, window 15:10-17:10
  - Hradec Králové, Terminál HD → Hradec Králové, Divec: ok; slots 15:21 16:31, real 15:21 16:31; exact / within 3 / all 3 / 3 / 9; 32 min; typed 34 140 210
  - Hradec Králové, Divec → Hradec Králové, Terminál HD: ok; slots 15:57 17:08, real 15:57 17:08; exact / within 3 / all 3 / 4 / 9; 33 min; typed 7 73 176

### 9 MHD HRADEC KRÁLOVÉ linka: 9    Hradec Králové,,ČKD Plotiště - Hradec Králové,,Lesní hřbitov

Bus. Terminál HD every 20 (:01, :21, :41). From 15:41 the departures alternate Malšovice - U Střelnice / Lesní hřbitov, so each end every 40; earlier most go to Malšovice and Lesní hřbitov is every 80. The line's own 15:00-17:00 holds the through trips to Industriální park, which shift the Malšovice slots, so the model hours are set to 16:00-18:00 (`anchor` 16:30), where both ends are exactly every 40 (all four legs exact). Trips that run on through Terminál HD to Industriální park Plotiště (13:22, 15:42, 16:42 out, 14:18, 15:52, 16:52 back) are read at Terminál HD on these legs; their extension is listed, not modelled (3 each way, but every stop is on 10 Industriální park or 15: a variant over other lines' stops is listed, Step 8). One alternating line would need 5 buses against 2 + 2. passing_check EACH WAY at Malšovice: the trips before 16:00 and the evening ones, off the pattern.

- **9**, every 40, 2 buses, window 16:00-18:00
  - Hradec Králové, Terminál HD → Hradec Králové, Malšovice - U Střelnice: ok; slots 16:21 17:01 17:41, real 16:21 17:01 17:41; exact / within 3 / all 14 / 15 / 35; 26 min; typed 0
  - Hradec Králové, Malšovice - U Střelnice → Hradec Králové, Terminál HD: ok; slots 16:17 16:57 17:37, real 16:17 16:57 17:37; exact / within 3 / all 14 / 16 / 35; 25 min; typed 36
- **9 Lesní hřbitov**, every 40, 2 buses, window 16:00-18:00
  - Hradec Králové, Terminál HD → Hradec Králové, Lesní hřbitov: ok; slots 16:01 16:41 17:21, real 16:01 16:41 17:21; exact / within 3 / all 6 / 6 / 12; 29 min; typed 20
  - Hradec Králové, Lesní hřbitov → Hradec Králové, Terminál HD: ok; slots 16:35 17:15 17:55, real 16:35 17:15 17:55; exact / within 3 / all 6 / 6 / 12; 27 min; typed 14

### 12 MHD HRADEC KRÁLOVÉ linka: 12  Hradec Králové,,Březhrad - Hradec Králové,, Kingspan

Bus. Every 15 through the centre all afternoon (Hlavní nádraží :04, :19, :34, :49 south, :08, :23, :38, :53 north). The south end changes: about 13:30-15:00 nearly all go to Kingspan, 15:00-16:30 every second, after 16:30 all to Cihelna; some start or end at TESCO Březhrad. Kingspan has 8+ trips each way 13:00-19:00, a branch: own Simutrans line. Step 5: the two ends together give the real every 15, so each is every 30, read at Hlavní nádraží (`knot`; TESCO trips count, `core_to` TESCO Březhrad on the way north). Step 4 in 15:00-17:00: Cihelna south 15:16, 15:46, 16:16 exact, 16:46 empty (the 16:49 at Hlavní nádraží is a TESCO trip at 16:31, the next 16:50); Cihelna north 15:09 empty (15:00-15:30 the buses come from Kingspan); Kingspan south 16:31 empty (from 16:30 none goes there); Kingspan north FEWER (Kingspan every 15 until 15:21). The audit's single-leg patterns (every 120 with five slots one way, three the other) give each Simutrans line different rates at its two ends, which cannot run (Step 7), so 12 is approximate, on the To check list. Most buses from Březhrad call at Březhrad WLC (`stops_via`). One circuit over both ends would need 7 buses against 3 + 3.

- **12**, every 30, 3 buses, window 15:00-17:00
  - Hradec Králové, Březhrad → Hradec Králové, Slezské Předměstí - Cihelna: EMPTY; slots 15:16 15:46 16:16 16:46(-), real 15:16 15:46 16:16 16:31 16:50; exact / within 3 / all 15 / 18 / 46; 34 min; typed 15
  - Hradec Králové, Slezské Předměstí - Cihelna → Hradec Králové, Březhrad: EMPTY; slots 15:09(-) 15:39 16:09 16:39, real 15:39 16:09 16:39; exact / within 3 / all 17 / 20 / 47; 31 min; typed 8
- **12 Kingspan**, every 30, 3 buses, window 15:00-17:00
  - Hradec Králové, Březhrad → Hradec Králové, Kingspan: EMPTY; slots 15:01 15:31 16:01 16:31(-), real 15:01 15:31 16:01; exact / within 3 / all 7 / 7 / 16; 35 min; typed 0
  - Hradec Králové, Kingspan → Hradec Králové, Březhrad: ok; slots 15:21 15:51 16:21 16:51, real 15:06 15:21 15:51 16:21 16:51; exact / within 3 / all 7 / 7 / 15; 34 min; typed 20

### 15 MHD HRADEC KRÁLOVÉ linka: 15  Lochenice - Předměřice nad Labem

Bus. A ring with tails: Lochenice or Předměřice, Panelárna - Plotiště - Terminál HD - Letiště and back, and some buses round the whole ring from Panelárna (out through Terminál HD and back through Správčice and Obalovna, or the other way). About 3 an hour each way at Terminál HD, no repeating minute. Read by road, each road its own Simutrans line, each with whole real trips (no trip is typed on two lines): Lochenice - Letiště (2 + 2 in 15:00-17:00) and Panelárna - Letiště through the town (3 + 2), both every 120 at their real minutes; the ring (Panelárna round both ways, 15:55 and 16:46, one bus) every 120. Správčice and Obalovna have no other bus. All legs pass Step 4 in 15:00-17:00. Off the pattern: the 15:21 from Panelárna, the 15:52 ring, and the buses that come from Lochenice and go round by Správčice to Panelárna (12:48, 13:48, 14:57) or back (14:50, 18:23) (passing_check EACH WAY at Předměřice pošta: those, and the evening).

- **15**, every 120, 2 buses, window 15:00-17:00
  - Hradec Králové, Lochenice → Hradec Králové, Letiště: ok; slots 15:35 16:16, real 15:35 16:16; exact / within 3 / all 2 / 2 / 15; 38 min; typed 34 75
  - Hradec Králové, Letiště → Hradec Králové, Lochenice: ok; slots 15:35 16:27, real 15:35 16:27; exact / within 3 / all 2 / 3 / 14; 35 min; typed 34 86
- **15 Předměřice**, every 120, 3 buses, window 15:00-17:00
  - Hradec Králové, Předměřice Panelárna → Hradec Králové, Letiště: ok; slots 16:40 16:53, real 15:21 16:40 16:53; exact / within 3 / all 3 / 4 / 14; 34 min; typed 99 112
  - Hradec Králové, Letiště → Hradec Králové, Předměřice Panelárna: ok; slots 15:10 16:13, real 15:10 16:13; exact / within 3 / all 2 / 2 / 10; 31 min; typed 9 72
- **15 Správčice**, every 120, 1 bus, window 15:00-17:00
  - Hradec Králové, Předměřice Panelárna → Hradec Králové, Předměřice Panelárna: ok; slots 15:55, real 15:52 15:55; exact / within 3 / all 1 / 2 / 4; 39 min; typed 54
  - Hradec Králové, Předměřice Panelárna → Hradec Králové, Předměřice Panelárna: ok; slots 16:46, real 16:46; exact / within 3 / all 1 / 1 / 1; 36 min; typed 105

### 16 MHD HRADEC KRÁLOVÉ  linka:  16  Stěžery - Hradec Králové,,Roudnička

Bus. Roudnička - Chaloupky every 30 (Roudnička :07 / :35, Chaloupky :26 / :55) and a Kozlovka branch every 30. From Roudnička the :35 (15:35, 16:35) goes by Stěžery CIS, Stěžírky and Charbuzice, the :07 by Stěžery zastávka: a path variant in turn, so one line every 60 with Roudnička twice (`via` / `notvia` Stěžírky). Back, only the 16:55 goes by Stěžírky (the 15:55 by zastávka); the Stěžírky leg back keeps the :55 so that Charbuzice and Stěžery CIS do not lose their only service towards town: its 15:55 slot is approximate, and the zastávka leg back is FEWER (15:00 and 15:55 off). Both branches use 15:00-17:00, when the Stěžírky buses run every hour; the line's busiest two hours (14:00-16:00) mix the earlier, irregular Stěžírky trips. Kozlovka: read at Svobodné Dvory, škola (`knot`), where the trips from Roudnička, Podzámčí and Muzeum all pass, every 30 (exact within 3); back at the real 15:23, 15:46, 16:12, 16:50 every 120 (every 30 leaves two of four slots empty), so both ends run 4 in 120. Some Kozlovka trips end at Podzámčí (`core_to` Podzámčí). passing_check EACH WAY at Žižkov: the trips before 15:00 and after 17:00.

- **16**, every 60, 5 buses, window 15:00-17:00
  - Hradec Králové, Roudnička → Hradec Králové, Chaloupky: ok; slots 15:07 16:07, real 15:07 16:08; exact / within 3 / all 2 / 4 / 12; 43 min; typed 6
  - Hradec Králové, Chaloupky → Hradec Králové, Roudnička: FEWER; slots 15:26 16:26, real 15:00 15:27 15:55 16:26; exact / within 3 / all 2 / 5 / 11; 45 min; typed 25
  - Hradec Králové, Roudnička → Hradec Králové, Chaloupky: ok; slots 15:35 16:35, real 15:35 16:35; exact / within 3 / all 2 / 3 / 8; 46 min; typed 34
  - Hradec Králové, Chaloupky → Hradec Králové, Roudnička: EMPTY; slots 15:55(-) 16:55, real 16:55; exact / within 3 / all 1 / 2 / 6; 47 min; typed 54
- **16 Kozlovka**, every 120, 4 buses, window 15:00-17:00
  - Hradec Králové, Roudnička → Hradec Králové, Kozlovka: ok; slots 15:22 15:52 16:22 16:52, real 15:19 15:55 16:22 16:55; exact / within 3 / all 1 / 14 / 26; 34 min; typed 21 51 81 111
  - Hradec Králové, Kozlovka → Hradec Králové, Roudnička: ok; slots 15:23 15:46 16:12 16:50, real 15:23 15:46 16:12 16:50; exact / within 3 / all 6 / 7 / 23; 35 min; typed 22 45 71 109

### 18 MHD HRADEC KRÁLOVÉ linka: 18  Vysoká nad Labem - Vysoká nad Labem

Bus. A loop Podzámčí - Benešova - Magistrát města - Podzámčí, run in turn from Podzámčí and from Vysoká nad Labem (Vysoká - Podzámčí - loop - Podzámčí - Vysoká), about every 25 at Podzámčí in the line's busiest hours 13:10-15:10. No even interval fits: Podzámčí loops 13:15, 14:00, 14:49 every 120 (exact), Vysoká 13:31 and 14:23 every 120 (exact; the 14:23 ends at Podzámčí, `core_to` Podzámčí). Vysoká, Vysoká obecní úřad, hostinec and Čistička have no other modelled line. Off the pattern: Podzámčí - Vysoká round the loop (14:13, 15:37), the Magistrát města - Podzámčí shorts (13:12, 13:41) and the later loops (passing_check ONE WAY at Štefánikova).

- **18**, every 120, 2 buses, window 13:10-15:10
  - Hradec Králové, Podzámčí → Hradec Králové, Podzámčí: ok; slots 13:15 14:00 14:49, real 13:15 14:00 14:49; exact / within 3 / all 5 / 5 / 22; 30 min; typed 14 59 108
- **18 Vysoká**, every 120, 1 bus, window 13:10-15:10
  - Hradec Králové, Vysoká → Hradec Králové, Vysoká: ok; slots 13:31 14:23, real 13:31 14:23 15:03; exact / within 3 / all 2 / 3 / 16; 46 min; typed 30 82

### 25 MHD HRADEC KRÁLOVÉ linka: 25 Hradec Králové,,Letiště - Hradec Králové,,PODZÁMČÍ

Bus. Podzámčí every 30. Until 16:00 most buses go to Letiště (Podzámčí 13:14, 14:04, 14:34, 15:22, 15:52), from 16:22 to Truhlářská (:22 / :52); the buses change end at Podzámčí (the 16:00 from Letiště leaves at 16:52 for Truhlářská). Both ends have 5+ trips each way 13:00-19:00, so each its own Simutrans line; Step 5: together the real every 30, so each every 60, interleaved (:22 Truhlářská, :52 Letiště). Approximate in 15:00-17:00 (15:22 and 15:51 are Letiště buses, 16:52 a Truhlářská one); one line alternating both ends needs 3 buses, as many as the two lines, so they stay apart. On the To check list.

- **25**, every 60, 1 bus, window 15:00-17:00
  - Hradec Králové, Podzámčí → Hradec Králové, Truhlářská: EMPTY; slots 15:22(-) 16:22, real 15:02 16:22 16:52; exact / within 3 / all 3 / 6 / 22; 25 min; typed 21
  - Hradec Králové, Truhlářská → Hradec Králové, Podzámčí: EMPTY; slots 15:51(-) 16:51, real 15:33 16:51; exact / within 3 / all 2 / 7 / 23; 26 min; typed 50
- **25 Letiště**, every 60, 2 buses, window 15:00-17:00
  - Hradec Králové, Podzámčí → Hradec Králové, Letiště: EMPTY; slots 15:52 16:52(-), real 15:22 15:52; exact / within 3 / all 1 / 1 / 9; 31 min; typed 51
  - Hradec Králové, Letiště → Hradec Králové, Podzámčí: EMPTY; slots 15:27(-) 16:27, real 15:11 16:00 16:27; exact / within 3 / all 1 / 1 / 10; 31 min; typed 26

## Not modelled

- **20**: Vysoká nad Labem – Podzámčí – Pod Strání, four trips a day (in the afternoon Pod Strání 13:45, Vysoká 14:03). Every stop is on 18 Vysoká and on 23, 24 and 27.
- **26**: Terminál HD – Stěžery – Stěžírky, four trips a day (in the afternoon Terminál HD 14:35, back 14:55). Every stop is on 3 and on 16.
- **VT**: Vánoční trhy, a loop Terminál HD – Velké náměstí – Terminál HD every 30 minutes from 15:51 to 19:21, only until 23 Dec 2026. See To check.
- **51**: Two night trips Dopravní podnik – Dům L (0:01, 1:34); every stop is on other lines.
- **52**: Two night trips Dům L – Dopravní podnik (1:07, 3:03); every stop is on other lines.
- **5Š**: A school trip, one a day (7:30); every stop is on other lines.
- **10Š**: A school trip, one a day (13:11); every stop is on other lines.
- **11Š**: A school trip, one a day (7:17); every stop is on other lines.
- **12Š**: A school trip, one a day (7:25); every stop is on other lines.
- **15Š**: A school trip, one a day (7:15); every stop is on other lines.
- **16Š**: A school trip, one a day (7:11); every stop is on other lines.
- **23Š**: A school trip, one a day (7:21); every stop is on other lines.
- **25Š**: A school trip, one a day (7:24); every stop is on other lines.
- **11R**: Extra trips, Terminál HD – Parlament 5:40 and 6:40; every stop is on other lines.
- **17R**: Extra trips, Parlament – Terminál HD 14:33; every stop is on other lines.
- **18R**: Extra trips, Podzámčí – Parlament 5:28 and 6:28; every stop is on other lines.
- **27R**: Extra trips, Pod Strání – Pouchov Sokolovna 5:32 and 6:32; every stop is on other lines.

## Found in the data

- 615001 (line 1) has a version in the bus export (1 Jan - 31 Dec 2026, traction A) and a newer one in the city-transport export (27 Apr 2026 - 31 Dec 2027, traction T); the newer is read (same rule as every licence).
- 615014 (14) has only versions flagged as diversion (Linky field 6), the current one valid 13 Dec 2026 - 31 Dec 2027: modelled as it runs. 615016 (16) is read from its version of 9 Nov 2026 - 31 Mar 2027, the newest valid on the day (the regular one from 3 Aug 2026 runs to 31 Dec 2027).
- 615009 (9) has five versions valid on the day under two names (ČKD Plotiště / Industriální park Plotiště - Lesní hřbitov); the newest (3 Aug 2026 - 31 Dec 2027) is read.
- DPMHK's JDFs write each stop as one name without the town, termini in capitals; the capitals and abbreviations are written out (`config.stop_name_fixed`) and every stop gets "Hradec Králové" in front, also the stops in Vysoká nad Labem, Lochenice, Předměřice nad Labem, Stěžery and Divec (the JDFs do not name their town).
- 148 trips list their stops out of time order at equal minutes; they are put in tariff order (none contradicts it). Three trips run past midnight.
- No terminus alias is used.

## Not checked

- Vehicles: no vehicle record has been read for these lines; every pairing above is from the timetable alone (9 <-> 24 is the one to look at).
- Whether the export holds every trip: `scope.json` counts come from the same export.
- Stands at Terminál HD; guaranteed connections; the sheet page (buses and the page are made later).

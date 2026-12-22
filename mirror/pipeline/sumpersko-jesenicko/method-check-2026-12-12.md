# Method check, Šumpersko · Jesenicko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026 (folder 2026-12-11), Tue 15 Dec 2026. Every licence of `scope.json` was read from the version valid on the day; the trip counts equal `scope.json` (a line of two licences: their sum). 930228 has no version on the day. Every trip used runs all five workdays 14 – 18 Dec (checked against the day codes); no licence has two versions with the same dates. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 43 lines of the scope with a version on the day: 37 cards with Simutrans lines; 118, 119, 230, 232 and Zábřeh 2 on the cards of 121, 126, 213, MHD Šumperk 2 and Zábřeh 1; 902920 not here (on the Opavsko · Hlučínsko sheet). 63 Simutrans lines, 74 buses.
- 206 timed legs: 199 pass Step 4, 7 do not: 121 121 + 118 + 119 Vidnava, náměstí (FEWER), 121 121 + 118 + 119 Nová Červená Voda Jeseník, autobusové nádraží (FEWER), 950157 950157 Jeseník, autobusové nádraží (EMPTY), 950157 950157 Brno, ÚAN Zvonařka (EMPTY), 950901 950901 Krnov Jeseník, autobusové nádraží (EMPTY), 950904 950904 Přerov Jeseník, autobusové nádraží (EMPTY), 950904 950904 Přerov Přerov, autobusové nádraží (EMPTY). Each is explained under its line.
- Coverage: 614 stops served 13:00-19:00, 574 on a line here, 39 on other sheets (the 902920 stops on the Opavsko · Hlučínsko sheet's 920; Králíky and Zlatý Potok on Orlickoústecko lines), uncovered with a reason: Vrbno pod Pradědem, centrum.
- branch_check: 0 flags. path_check: 203 Brníčko (the 15:31 by Brníčko, rozcestí, on the card of 203). passing_check: EACH WAY on 116, 203, 204; ONE WAY on 120, 121, 205, 209, 118, 112. Each is explained under its line.
- Two more checks on schedule.json: no real trip is within 3 min of the slots of two legs; the slots in 13:00 - 19:00 with no real trip are only the repeats of the every-60 / 90 / 120 / 240 lines outside the hours their pattern stands for (111, 112, 116, 122, 124 Dětřichov, 126 Velká Kraš, 203 Brníčko, MHD Šumperk 1, 3, 4) and of the once-a-day coaches; the cards give the real times.
- The longest stop list has 114 entries (the limit is 255).
- No owner checks: every choice below is settled by a rule. The readings on the unsettled list are judgements without plates.

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 202 | 480 | 1 | 0.62 | 1 (from 14:00) | 47 |
| 203 | 240 | 1 | 0.5 | 4.5 (from 13:40) | 33 |
| 203 Brníčko | 60 | 2 | 2 | 4.5 (from 13:40) | 42 |
| 203 Dlouhomilov | 480 | 1 | 0.25 | 4.5 (from 13:40) | 48 |
| 204 | 480 | 1 | 0.5 | 2.5 (from 15:50) | 60 |
| 205 | 480 | 1 | 0.25 | 2 (from 14:00) | 55 |
| 206 | 480 | 2 | 0.5 | 4.5 (from 13:10) | 44 |
| 206 Štíty | 480 | 1 | 0.25 | 4.5 (from 13:10) | 68 |
| 206 + 219 Olšany | 480 | 1 | 0.5 | 4.5 (from 13:10) | 38 |
| 206 + 219 Bušín | 480 | 1 | 0.62 | 4.5 (from 13:10) | 56 |
| 219 | 480 | 1 | 0.25 | 3 (from 13:50) | 53 |
| 219 Olpa | 480 | 1 | 0.25 | 3 (from 13:50) | 37 |
| 209 | 480 | 1 | 0.75 | 3.5 (from 13:20) | 36 |
| 209 Habartice | 480 | 1 | 0.25 | 3.5 (from 13:20) | 45 |
| 209 + 227 Sklené | 480 | 1 | 0.38 | 3.5 (from 13:20) | 64 |
| 227 | 480 | 1 | 1 | 2 (from 14:30) | 62 |
| 210 | 480 | 1 | 1 | 1.5 (from 14:40) | 25 |
| 214 | 480 | 1 | 0.75 | 3 (from 13:50) | 18 |
| 214 BC MORAVA | 480 | 1 | 0.25 | 3 (from 13:50) | 5 |
| 222 | 480 | 1 | 0.75 | 2.5 (from 14:10) | 18 |
| 215 Rudoltice | 480 | 1 | 1 | 5.5 (from 13:50) | 31 |
| 215 Vernířovice | 480 | 1 | 1.38 | 5.5 (from 13:50) | 41 |
| 218 | 480 | 1 | 0.75 | 3.5 (from 14:30) | 39 |
| 218 Horní Bohdíkov | 480 | 1 | 0.5 | 3.5 (from 14:30) | 33 |
| 218 Velké Losiny | 480 | 1 | 0.5 | 3.5 (from 14:30) | 22 |
| 220 | 480 | 1 | 0.88 | 2.5 (from 14:40) | 39 |
| 229 | 480 | 1 | 0.5 | 2 (from 13:30) | 63 |
| 229 straight | 480 | 1 | 0.25 | 2 (from 13:30) | 44 |
| 122 | 120 | 2 | 1 | 1 (from 13:00) | 80 |
| 213 + 230 | 480 | 1 | 1.25 | 1.5 (from 13:00) | 33 |
| 111 | 60 | 1 | 2 | 2 (from 13:00) | 22 |
| 112 | 120 | 2 | 4 | 4.5 (from 13:10) | 19 |
| 113 | 480 | 1 | 0.38 | 3 (from 13:30) | 45 |
| 113 průmyslová zóna | 480 | 1 | 0.38 | 3 (from 13:30) | 13 |
| 115 | 480 | 1 | 0.5 | 2.5 (from 13:50) | 25 |
| 115 Mikulovice | 480 | 1 | 0.25 | 2.5 (from 13:50) | 52 |
| 115 Velké Kunětice | 480 | 1 | 0.25 | 2.5 (from 13:50) | 45 |
| 116 | 120 | 2 | 1 | 2.5 (from 13:10) | 77 |
| 117 | 480 | 1 | 0.38 | 3 (from 14:30) | 60 |
| 120 | 120 | 2 | 1 | 4 (from 13:00) | 55 |
| 120 Bílá Voda | 480 | 2 | 0.5 | 4 (from 13:00) | 75 |
| 124 | 480 | 1 | 0.75 | 3 (from 14:10) | 60 |
| 124 Dětřichov | 90 | 1 | 1.33 | 3 (from 14:10) | 8 |
| 125 | 480 | 1 | 1 | 2.5 (from 13:50) | 18 |
| 125 Vidnava | 480 | 1 | 0.25 | 2.5 (from 13:50) | 45 |
| 126 | 480 | 1 | 0.5 | 3.5 (from 14:50) | 25 |
| 126 Velká Kraš | 60 | 1 | 2 | 3.5 (from 14:50) | 8 |
| 126 Vojtovice | 480 | 1 | 0.5 | 3.5 (from 14:50) | 15 |
| 126 + 119 | 480 | 2 | 0.5 | 3.5 (from 14:50) | 58 |
| 121 + 118 + 119 | 480 | 1 | 0.38 | 2.5 (from 13:50) | 60 |
| 121 + 118 + 119 Nová Červená Voda | 480 | 1 | 0.38 | 2.5 (from 13:50) | 67 |
| MHD Šumperk 1 | 60 | 1 | 2 | 4.5 (from 13:40) | 22 |
| MHD Šumperk 2 + 232 | 240 | 1 | 1.25 | 1.5 (from 15:00) | 45 |
| MHD Šumperk 3 | 240 | 1 | 1.5 | 2 (from 13:10) | 34 |
| MHD Šumperk 4 | 240 | 1 | 1 | 2 (from 13:40) | 33 |
| MHD Šumperk 5 | 480 | 1 | 0.5 | 1 (from 13:00) | 5 |
| MHD Zábřeh, bus A | 480 | 1 | 0.5 | 1 (from 13:00) | 55 |
| MHD Zábřeh, bus B | 480 | 1 | 0.62 | 1 (from 13:00) | 49 |
| 950157 | 480 | 2 | 0.25 | 0.5 (from 13:00) | 240 |
| 950901 | 480 | 1 | 0.25 | 1 (from 13:00) | 185 |
| 950901 Krnov | 480 | 2 | 0.25 | 1 (from 13:00) | 165 |
| 950904 | 480 | 1 | 0.25 | 1.5 (from 14:00) | 175 |
| 950904 Přerov | 480 | 2 | 0.25 | 1.5 (from 14:00) | 210 |

## Buses that change line

Every terminus was read: arrivals of one line followed by departures of another (12:00 - 19:30, at every stop, also against the Zábřežsko and Orlickoústecko trips), stops where one line only arrives and another only leaves (whole day), the Navaznosti rows of every licence, and the national list `cr-plan/data/derived/interline.txt` (nothing for this area). The Arriva JDFs here have no "přímý vůz" rows: their M rows are guaranteed connections ("navazuje", "vyčká"), mostly to other operators (890321 at Oskava, trains at Staré Město and Ruda), so they prove nothing either way. Šumperk, autobusová stanice and Jeseník, autobusové nádraží are hubs where most lines turn within 15 min: there a pair counts only if no other line fits as well, and none does.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 206 ⇄ 219 | Olšany, závod; Bušín, hřbitov | 206 13:45 → Olšany 14:19 → 219 14:20; 206 16:10 → Bušín 16:49 → 219 16:50; 219 18:37 → Bušín 18:46 → 206 18:47: 1 min each, no own departure fits. | Yes: 206 + 219 Olšany and 206 + 219 Bušín, every 480, 1 bus each. |
| 209 → 227 | Malá Morava, Sklené | Only 209 arrives (14:43, 16:14), only 227 leaves (14:45, 16:20), all day. | Yes: 209 + 227 Sklené (the 15:10 round), back empty. |
| 213 ⇄ 230 | Staré Město, náměstí | One bus chains every trip of both 12:36 – 18:11 with 1 – 24 min waits; only one bus there. | Yes: 213 + 230, every 480, 1 bus. |
| 935232 ⇄ 232 | Šumperk, Lidická, krytý bazén | 935232 15:49 → 232 15:50 → 16:04 → 935232 16:05 (and 6:52 → 6:58 → 7:15). | Yes: MHD Šumperk 2 + 232. |
| Zábřeh 2 → 1 | Zábřeh, železniční stanice | Only 2 arrives (18:00), only 1 leaves (18:01), all day; the two buses swap. | Yes: MHD Zábřeh, bus A and bus B. |
| 121 → 118 → 119 | Žulová; Vidnava | 121 only arrives at Žulová (5×), 118 only leaves it to Vidnava (3× + 1 own); 118 only arrives at Vidnava (4×), 119 leaves (4×); waits 10 – 13 min at Žulová, 31 and 55 min at Vidnava. | Yes, two rounds; a reading without plates (unsettled). |
| 126 → 119 | Vidnava | 126 from Jeseník arrives 14:28 and 14:58, only 119 leaves for Jeseník (14:30, 15:30); 126 never leaves Vidnava for Jeseník. | Yes: 126 + 119, 2 buses. |
| 118 → 126 | Vidnava | 118 14:34 → 126 14:35, 118 15:39 → 126 15:40 (1 min). 126's own buses arrive there too (14:28, 15:30); both readings fit the minutes. | No: 118 runs on as the ring above; 126's bus is its own line. Unsettled. |
| 116 → 115 | Mikulovice, obecní úřad | Only 116 arrives, only 115 leaves (12:47 → 12:48), once a day. | No: before 13:00, once; sentence on 115. |
| 116 → 113 | Lipová-lázně, závod | Only 116 arrives, only 113 leaves (7:04 → 7:05), once, morning. | No. |
| 121 → 118 | Černá Voda, u Ševčíků | 23:14 → 23:15, once, evening. | No. |
| 126 → 125, 125 → 120, 117 ⇄ 120 | Vidnava, Javorník | 126 14:58 → 125 15:00 → Javorník 15:27 → 120 15:30; 120 12:25 → 117 12:25; 117 15:30 → 120 15:30. Once each; Javorník is a hub. | No: sentences on 125 and 117. |
| 205 → 204 | Oskava | 205 ends at hotel Rabštýn 16:03, 204 leaves horní závod 16:37 (next stop). Once. | No. |
| 219 → 206 | Bušín, hřbitov | 219 15:17 → Bušín 15:26 → 206 15:30 (4 min). Once; the 206 15:30 is typed on 206. | No: sentence on 219. |
| Šumperk hub pairs (202, 203, 204, 205, 209, 210, 214, 215, 218, 219, 222, 229, 935234, 935235 → each other) | Šumperk, autobusová stanice | Orphan arrivals followed by orphan departures at 0 – 30 min, at most 2 per pair, never at a steady wait, and several lines fit each. | No. |
| 113, 119, 122, 124 → 121 / 117 / 120 | Jeseník, autobusové nádraží | The same: at most 2 – 4 per pair, waits 5 – 30 min, many fits. | No. |
| Across sheets | Štíty, Králíky, Leština, Brníčko, Kamenná, Chromeč | Zábřežsko and Orlickoústecko trips: single cases only (203 17:59 → 212 18:00 at Leština, 212 13:29 → 203 13:30 at Brníčko, 950 13:35 → 227 13:55 at Králíky). | No partner lines. |

## Line by line

### 202 Šumperk-Ruda nad Moravou

One bus: Šumperk 11:40, 15:00, 18:40 to Štědrákova Lhota, back 12:35 and 19:35; the 15:00 comes back at 15:50 only to Ruda nad Moravou, železniční stanice (16:02). Gaps of 200 and 220 min: no interval up to 240 hits two of them (every 240 at 15:00 is 40 and 20 min off). Exact every 480 with the 15:00 and 18:40 rounds; the bus is taken back from Ruda to Šumperk without passengers (the real bus has no trip back; the stops between are on the 19:35). The 11:40 / 12:35 midday round is off the pattern. 1 bus.

- **202**, every 480, 1 bus, window 14:30-19:30
  - Šumperk, autobusová stanice → Ruda nad Moravou, Štědrákova Lhota, konečná: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 3; 47 min; typed 359
  - Ruda nad Moravou, Štědrákova Lhota, konečná → Ruda nad Moravou, železniční stanice: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 5; 12 min; typed 409
  - Ruda nad Moravou, železniční stanice → Šumperk, autobusová stanice: not timed (empty, no stops on the way)
  - Šumperk, autobusová stanice → Ruda nad Moravou, Štědrákova Lhota, konečná: ok; slots 18:40, real 18:40; exact / within 3 / all 1 / 1 / 2; 45 min; typed 99
  - Ruda nad Moravou, Štědrákova Lhota, konečná → Šumperk, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 4; 45 min; typed 154. Stands for the real 19:35

### 203 Šumperk-Sudkov-Leština-Brníčko-Dlouhomilov

Many variants. Šumperk – Leština at :27 / :00 is exact at 10:27, 14:27, 18:27 and 11:00, 15:00, 19:00 (7:06 and 22:30 off), so every 240, 1 bus. The Brníčko, pod lipami round (13:47, 14:47 out by Leština; 14:30 and 15:31 back by Kolšov) is two trips 60 min apart: every 60 (Step 8, the interval the trips have), 2 buses; the back leg types :30 and takes the 14:30 road (by Postřelmov, obecní úřad); the 15:31 goes by Brníčko, rozcestí, restaurace and Lesnice, náves (path check: the one flag, on the card). Dlouhomilov 16:27 / 17:55 exact every 480 (the midday 11:27 / 13:02 off). Passing check EACH WAY at Šumperk, stadion: the 15:37 and 17:25 to Leština, the 16:17 back, 13:02 from Dlouhomilov, the 12:54 from Postřelmov and the 14:17 Dolní Studénky short, all on the same road at no repeating minute. Every stop is on a line.

- **203**, every 240, 1 bus, window 13:40-15:40
  - Šumperk, autobusová stanice → Leština, obecní úřad: ok; slots 14:27, real 14:27 15:37; exact / within 3 / all 3 / 4 / 7; 32 min; typed 86
  - Leština, obecní úřad → Šumperk, autobusová stanice: ok; slots 15:00, real 15:00; exact / within 3 / all 3 / 3 / 6; 33 min; typed 119
- **203 Brníčko**, every 60, 2 buses, window 13:40-15:40
  - Šumperk, autobusová stanice → Brníčko, pod lipami: ok; slots 13:47 14:47, real 13:47 14:47; exact / within 3 / all 2 / 2 / 8; 42 min; typed 46
  - Brníčko, pod lipami → Šumperk, autobusová stanice: ok; slots 14:30 15:30, real 14:30 15:31; exact / within 3 / all 1 / 2 / 6; 31 min; typed 29
- **203 Dlouhomilov**, every 480, 1 bus, window 13:40-15:40
  - Šumperk, autobusová stanice → Dlouhomilov, u Langrů: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 48 min; typed 446. Stands for the real 16:27
  - Dlouhomilov, u Langrů → Šumperk, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 38 min; typed 54. Stands for the real 17:55

### 204 Šumperk-Hrabišín-Libina-Oskava

Oskava, Třemešek: Šumperk 12:40, 16:15, 18:35 out, 14:05 and 17:25 back; two roads into Oskava (14:05 by Mostkov, the others by Oskava, obecní úřad). Exact every 480 as four single legs (16:15, 17:25, 18:35, 14:05), each with its own road, 1 bus; at Oskava 3 out and 2 back (the 12:40 off: two buses sleep in Oskava). Šumperk 14:50 to Oskava, horní závod and back 16:37, and the Libina, u Cásků shorts (13:50, 17:10 / 12:50, 14:25) run over stops of the line: listed (Step 8). Passing check EACH WAY at Šumperk: these trips.

- **204**, every 480, 1 bus, window 13:30-19:30
  - Šumperk, autobusová stanice → Oskava, Třemešek, konečná: ok; slots 16:15, real 16:15; exact / within 3 / all 1 / 1 / 2; 53 min; typed 434
  - Oskava, Třemešek, konečná → Šumperk, autobusová stanice: ok; slots 17:25, real 17:25; exact / within 3 / all 1 / 1 / 1; 55 min; typed 24
  - Šumperk, autobusová stanice → Oskava, Třemešek, konečná: ok; slots 18:35, real 18:35; exact / within 3 / all 1 / 1 / 2; 50 min; typed 94
  - Oskava, Třemešek, konečná → Šumperk, autobusová stanice: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 2; 60 min; typed 304

### 205 Šumperk-Nový Malín-Oskava

Oskava, Třemešek: Šumperk 5:30, 11:30, 14:50 out, back 6:25, 12:35. In 13:00 - 19:00 only the 14:50 out, which ends at Oskava, hotel Rabštýn at 16:03; the bus starts there in the morning (4:55): going home, 1 out and 0 back at Oskava. Timed at the inbound rate there is no afternoon round, so the line is its daytime round 11:30 / 12:35 (exact, every 480, 1 bus). Oskava, Václavov, rekreační středisko and Nový Malín, u křížku have no other line. The Nový Malín, č. 212 and Mladoňov shorts run over its stops. Passing check ONE WAY at Šumperk: these trips.

- **205**, every 480, 1 bus, window 11:00-13:00
  - Šumperk, autobusová stanice → Oskava, Třemešek, konečná: ok; slots 11:30, real 11:30; exact / within 3 / all 1 / 1 / 3; 55 min; typed 149
  - Oskava, Třemešek, konečná → Šumperk, autobusová stanice: ok; slots 12:35, real 12:35; exact / within 3 / all 1 / 1 / 2; 55 min; typed 214

### 206 Šumperk-Olšany-Bušín-Písařov-Štíty

Read with 219. At Olšany, závod and Bušín, hřbitov a bus of one line leaves as the other 1 min after arriving: 206 13:45 → Olšany 14:19 → 219 14:20; 206 16:10 → Bušín 16:49 → 219 16:50; 219 18:37 Janoušov → Bušín 18:46 → 206 18:47. Each chains on with real trips: 219 14:58 Šumperk → 15:05 → Olšany 15:38 → 15:40 → Šumperk 16:10; 219 16:50 → Šumperk 17:28 → 17:40 → Janoušov 18:36 → 18:37. Two joint lines every 480, 1 bus each, all slots exact. The rest of 206: Šumperk 13:15 (by Vyšehoří) and 14:40 to Bušín, back 14:05 and 15:30, every 480 as four single legs with their own roads, 2 buses (as in the timetable, the 14:40 leaves before the 14:05 is back). Štíty: Šumperk 15:05 (round Písařov, škola), 18:30, Štíty 16:25: at Štíty 2 out, 1 back, and the first morning buses start there, so the 18:30 goes home; every 480 at 15:05 / 16:25, 1 bus. Off the pattern: the Chromeč shorts 13:15 / 13:33, the second 13:45 to Olšany and its 14:17 back.

- **206**, every 480, 2 buses, window 13:00-16:00
  - Šumperk, autobusová stanice → Bušín, hřbitov: ok; slots 13:15, real 13:15; exact / within 3 / all 1 / 3 / 6; 41 min; typed 254
  - Bušín, hřbitov → Šumperk, autobusová stanice: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 5; 44 min; typed 304
  - Šumperk, autobusová stanice → Bušín, hřbitov: ok; slots 14:40, real 14:40 15:05; exact / within 3 / all 1 / 1 / 3; 35 min; typed 339
  - Bušín, hřbitov → Šumperk, autobusová stanice: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 5; 32 min; typed 389
- **206 Štíty**, every 480, 1 bus, window 13:10-15:10
  - Šumperk, autobusová stanice → Štíty, náměstí: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 4; 68 min; typed 364
  - Štíty, náměstí → Šumperk, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 55 min; typed 444. Stands for the real 16:25
- **206 + 219 Olšany**, every 480, 1 bus, window 13:30-16:30
  - Šumperk, autobusová stanice → Olšany, závod: ok; slots 13:45, real 13:45 13:45; exact / within 3 / all 2 / 2 / 4; 34 min; typed 284
  - Olšany, závod → Šumperk, autobusová stanice: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 2; 38 min; typed 319
  - Šumperk, autobusová stanice → Olšany, závod: ok; slots 15:05, real 15:05 16:25; exact / within 3 / all 1 / 1 / 7; 33 min; typed 364
  - Olšany, závod → Šumperk, autobusová stanice: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 4; 30 min; typed 399
- **206 + 219 Bušín**, every 480, 1 bus, window 16:00-19:30
  - Šumperk, autobusová stanice → Bušín, hřbitov: ok; slots 16:10, real 16:10 18:30; exact / within 3 / all 1 / 1 / 3; 39 min; typed 429
  - Bušín, hřbitov → Šumperk, autobusová stanice: ok; slots 16:50, real 16:50 17:29; exact / within 3 / all 1 / 1 / 4; 38 min; typed 469
  - Šumperk, autobusová stanice → Janoušov, kostel: ok; slots 17:40, real 16:25 17:40; exact / within 3 / all 1 / 1 / 3; 56 min; typed 39
  - Janoušov, kostel → Bušín, hřbitov: ok; slots 18:37, real 17:20 18:37; exact / within 3 / all 1 / 1 / 6; 9 min; typed 96
  - Bušín, hřbitov → Šumperk, autobusová stanice: ok; slots 18:47, real 18:47; exact / within 3 / all 1 / 1 / 2; 33 min; typed 106

### 219 Šumperk-Ruda nad Moravou-Bušín-Janoušov

See 206 for the joint rounds (15:05, 14:20, 15:40, 16:50, 17:40, 18:37 are typed there). Left: Šumperk 16:25 → Janoušov 17:18 → 17:20 → Šumperk 18:10, one bus, every 480; Janoušov 13:27 → Bohdíkov, Alojzov, Olpa → 14:05 back, every 480, 1 bus (Olpa and its road have no other bus). The 12:15 from Šumperk and the Janoušov – Bušín shorts 15:17 / 15:48 run over these stops. 219 15:17 → Bušín 15:26 is followed by 206 15:30 (4 min): once, and that 206 is typed on 206; a sentence on the card is enough.

- **219**, every 480, 1 bus, window 15:30-17:30
  - Šumperk, autobusová stanice → Janoušov, kostel: ok; slots 16:25, real 16:25; exact / within 3 / all 1 / 1 / 3; 53 min; typed 444
  - Janoušov, kostel → Šumperk, autobusová stanice: ok; slots 17:20, real 17:20; exact / within 3 / all 1 / 1 / 3; 50 min; typed 19
- **219 Olpa**, every 480, 1 bus, window 13:00-15:00
  - Janoušov, kostel → Bohdíkov, Alojzov, Olpa: ok; slots 13:27, real 13:27; exact / within 3 / all 1 / 1 / 2; 31 min; typed 266
  - Bohdíkov, Alojzov, Olpa → Janoušov, kostel: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 1; 37 min; typed 304

### 209 Šumperk-Bratrušov-Hanušovice-Malá Morava-Sklené

Hanušovice, Potraviny: Šumperk 14:05, 16:25, 18:25, back 14:14, 14:44, 17:05, 19:10. No interval covers them; exact every 480 with three each way, 1 bus (the 14:14 is the second bus, off). Habartice: 14:40 / 15:35 every 480, 1 bus (17:10 and the Habartice – Potraviny shorts off). Sklené: at Malá Morava, Sklené only 209 arrives (14:43, 16:14) and only 227 leaves (14:45, 16:20, 2 and 6 min): a one-way stop, both afternoon buses run on as 227 to Hanušovice, železniční stanice and stay at Hanušovice (no 209 leaves Hanušovice for Šumperk until 17:05). Modelled: the 15:10 round as 209 + 227, closed back to Šumperk without passengers (the through-vehicle rule: close the round the way the bus gets back, if need be empty). The 13:20 to Sklené (by Křivá Voda, Podlesí, Vysoký Potok) is off the pattern; those stops are on 227. Passing check ONE WAY at Kopřivná: these trips.

- **209**, every 480, 1 bus, window 13:20-15:20
  - Šumperk, autobusová stanice → Hanušovice, Potraviny: ok; slots 14:05, real 14:05; exact / within 3 / all 3 / 3 / 5; 36 min; typed 84 304 444
  - Hanušovice, Potraviny → Šumperk, autobusová stanice: ok; slots 14:44, real 14:14 14:44; exact / within 3 / all 3 / 3 / 7; 35 min; typed 4 129 343
- **209 Habartice**, every 480, 1 bus, window 13:20-15:20
  - Šumperk, autobusová stanice → Hanušovice, rozcestí Habartice: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 5; 44 min; typed 339
  - Hanušovice, rozcestí Habartice → Šumperk, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 2 / 5; 45 min; typed 394. Stands for the real 7:36, 15:35
- **209 + 227 Sklené**, every 480, 1 bus, window 13:20-15:20
  - Šumperk, autobusová stanice → Malá Morava, Sklené, konečná: ok; slots 15:10, real 13:20 15:10; exact / within 3 / all 1 / 1 / 2; 64 min; typed 369
  - Malá Morava, Sklené, konečná → Hanušovice, železniční stanice: ok; slots no slot, real 14:45; exact / within 3 / all 1 / 1 / 3; 30 min; typed 439. Stands for the real 16:20
  - Hanušovice, železniční stanice → Šumperk, autobusová stanice: not timed (empty, no stops on the way)

### 227 Hanušovice-Malá Morava-Králíky

One bus all afternoon from Hanušovice: Potraviny 15:07 → Malá Morava, pošta 16:09 → 16:10 → railway station 17:01 → 17:02 Vysoké Žibřidovice → 17:15 → Potraviny 17:24; railway station 18:07 → pošta 18:39 → 18:40 → station 19:00. One circuit every 480 with the real minutes, two short moves without passengers between Potraviny and the station (3 min), 1 bus. The Sklené trips are 209 running on. The 13:55 from Králíky: once a day; its stops are on Orlickoústecko lines (950, 951, 980).

- **227**, every 480, 1 bus, window 15:30-17:30
  - Hanušovice, Potraviny → Malá Morava, pošta: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 5; 62 min; typed 366. Stands for the real 15:07
  - Malá Morava, pošta → Hanušovice, železniční stanice: ok; slots 16:10, real 16:10 16:28; exact / within 3 / all 1 / 1 / 5; 51 min; typed 429
  - Hanušovice, železniční stanice → Hanušovice, Vysoké Žibřidovice, točna: ok; slots 17:02, real 17:02; exact / within 3 / all 1 / 1 / 1; 13 min; typed 1
  - Hanušovice, Vysoké Žibřidovice, točna → Hanušovice, Potraviny: ok; slots 17:15, real 17:15; exact / within 3 / all 1 / 1 / 2; 9 min; typed 14
  - Hanušovice, Potraviny → Hanušovice, železniční stanice: not timed (empty, no stops on the way)
  - Hanušovice, železniční stanice → Malá Morava, pošta: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 32 min; typed 66. Stands for the real 18:07
  - Malá Morava, pošta → Hanušovice, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 20 min; typed 99. Stands for the real 18:40
  - Hanušovice, železniční stanice → Hanušovice, Potraviny: not timed (empty, no stops on the way)

### 210 Šumperk-Vikýřovice-Rejchartice

One bus turning at Rejchartice at once: Šumperk 12:40, 15:05, 16:35, 18:35, Rejchartice 13:05, 15:30, 17:00, 19:00. Every 90 hits 15:05 / 16:35 only. Exact every 480 with the four rounds as single legs (the 18:35 and 19:00 go by Rapotín, U Ptáčka and Vikýřovice, pod Holubím vrchem; they have their own legs), 1 bus.

- **210**, every 480, 1 bus, window 12:30-19:30
  - Šumperk, autobusová stanice → Rejchartice, konečná: ok; slots 12:40, real 12:40; exact / within 3 / all 1 / 1 / 1; 25 min; typed 219
  - Rejchartice, konečná → Šumperk, autobusová stanice: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 1; 25 min; typed 244
  - Šumperk, autobusová stanice → Rejchartice, konečná: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 2; 25 min; typed 364
  - Rejchartice, konečná → Šumperk, autobusová stanice: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 2; 25 min; typed 389
  - Šumperk, autobusová stanice → Rejchartice, konečná: ok; slots 16:35, real 16:35; exact / within 3 / all 1 / 1 / 1; 25 min; typed 454
  - Rejchartice, konečná → Šumperk, autobusová stanice: ok; slots 17:00, real 17:00; exact / within 3 / all 1 / 1 / 1; 25 min; typed 479
  - Šumperk, autobusová stanice → Rejchartice, konečná: ok; slots 18:35, real 18:35; exact / within 3 / all 2 / 2 / 2; 25 min; typed 94
  - Rejchartice, konečná → Šumperk, autobusová stanice: ok; slots 19:00, real 19:00; exact / within 3 / all 2 / 2 / 2; 17 min; typed 119

### 214 Šumperk-Vikýřovice-Hraběšice

Šumperk 14:25, 15:20, 17:40, Hraběšice 14:45, 15:40, 18:00: no interval covers them; exact every 480, 1 bus. Vikýřovice, BC MORAVA has only the 14:55 / 15:02 short (a second bus): its own line every 480 (coverage), 1 bus.

- **214**, every 480, 1 bus, window 14:00-18:30
  - Šumperk, autobusová stanice → Hraběšice, konečná: ok; slots 14:25 15:20 17:40, real 14:25 15:20 17:40; exact / within 3 / all 3 / 3 / 4; 18 min; typed 39 324 379
  - Hraběšice, konečná → Šumperk, autobusová stanice: ok; slots 14:45 15:40 18:00, real 14:45 15:40 18:00; exact / within 3 / all 3 / 3 / 5; 17 min; typed 59 344 399
- **214 BC MORAVA**, every 480, 1 bus, window 14:20-16:20
  - Šumperk, autobusová stanice → Vikýřovice, BC MORAVA: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 1 / 1; 5 min; typed 354
  - Vikýřovice, BC MORAVA → Šumperk, autobusová stanice: ok; slots 15:02, real 15:02; exact / within 3 / all 1 / 1 / 1; 5 min; typed 361

### 222 Šumperk-Bludov

Šumperk 14:15, 15:05, 16:05, Bludov 14:35, 15:25, 16:25. Every 60 at :05 / :25 leaves 14:05 / 14:25 empty in the window (the real ones are 10 min later); exact every 480 with the three rounds, 1 bus.

- **222**, every 480, 1 bus, window 14:00-16:45
  - Šumperk, autobusová stanice → Bludov, konečná: ok; slots 14:15 15:05 16:05, real 14:15 15:05 16:05; exact / within 3 / all 3 / 3 / 5; 18 min; typed 314 364 424
  - Bludov, konečná → Šumperk, autobusová stanice: ok; slots 14:35 15:25 16:25, real 14:35 15:25 16:25; exact / within 3 / all 3 / 3 / 6; 18 min; typed 334 384 444

### 215 Šumperk-Sobotín-Rudoltice-Vernířovice

Two buses work from Petrov nad Desnou, železniční stanice all afternoon and each is followed: the Rudoltice bus comes from Šumperk (14:04), shuttles Rudoltice :17 / Petrov :43 (14:57 – 17:43) and goes back to Šumperk at 17:57; the Vernířovice bus does Šumperk 12:25 → Sobotín, škola → 13:01, then 13:30 → Sedm Dvorů and shuttles (14:12, 14:47, 15:12, 15:43, 16:52, 17:43 to Vernířovice, kostel, 18:24), then has no trip back to Šumperk (taken back empty). Each is one circuit every 480 with every leg exact, 1 bus. Every 60 for the Rudoltice shuttle alone (:43 / :17) would pass, but the shuttle starts and ends with the Šumperk trips of the same bus. The Rapotín and Petrov, obecní úřad shorts and Petrov – u konečné železniční stanice run over these stops. Sobotín, škola has no other bus.

- **215 Rudoltice**, every 480, 1 bus, window 14:00-18:30
  - Šumperk, autobusová stanice → Sobotín, Rudoltice, Rychta: ok; slots 14:04, real 14:04; exact / within 3 / all 1 / 1 / 5; 31 min; typed 303
  - Sobotín, Rudoltice, Rychta → Petrov nad Desnou, železniční stanice: ok; slots 14:57, real 14:57; exact / within 3 / all 2 / 2 / 3; 15 min; typed 356
  - Petrov nad Desnou, železniční stanice → Sobotín, Rudoltice, Rychta: ok; slots 15:43, real 15:43; exact / within 3 / all 1 / 1 / 4; 13 min; typed 402
  - Sobotín, Rudoltice, Rychta → Petrov nad Desnou, železniční stanice: ok; slots 16:17, real 16:17; exact / within 3 / all 1 / 1 / 1; 15 min; typed 436
  - Petrov nad Desnou, železniční stanice → Sobotín, Rudoltice, Rychta: ok; slots 16:43, real 16:43; exact / within 3 / all 1 / 1 / 1; 13 min; typed 462
  - Sobotín, Rudoltice, Rychta → Petrov nad Desnou, železniční stanice: ok; slots 17:17, real 17:17 17:57; exact / within 3 / all 1 / 1 / 2; 15 min; typed 16
  - Petrov nad Desnou, železniční stanice → Sobotín, Rudoltice, Rychta: ok; slots 17:43, real 17:43; exact / within 3 / all 1 / 1 / 2; 13 min; typed 42
  - Sobotín, Rudoltice, Rychta → Šumperk, autobusová stanice: ok; slots 17:57, real 17:57; exact / within 3 / all 1 / 1 / 3; 25 min; typed 56
- **215 Vernířovice**, every 480, 1 bus, window 13:00-19:00
  - Šumperk, autobusová stanice → Sobotín, škola: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 26 min; typed 204. Stands for the real 12:25
  - Sobotín, škola → Šumperk, autobusová stanice: ok; slots 13:01, real 13:01; exact / within 3 / all 1 / 1 / 2; 21 min; typed 240
  - Šumperk, autobusová stanice → Vernířovice, Sedm Dvorů, hájenka: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 2; 41 min; typed 269
  - Vernířovice, Sedm Dvorů, hájenka → Petrov nad Desnou, železniční stanice: ok; slots 14:12, real 14:12; exact / within 3 / all 1 / 1 / 2; 20 min; typed 311
  - Petrov nad Desnou, železniční stanice → Vernířovice, Sedm Dvorů, hájenka: ok; slots 14:47, real 13:51 14:47; exact / within 3 / all 1 / 1 / 5; 23 min; typed 346
  - Vernířovice, Sedm Dvorů, hájenka → Petrov nad Desnou, železniční stanice: ok; slots 15:12, real 15:12; exact / within 3 / all 1 / 1 / 2; 20 min; typed 371
  - Petrov nad Desnou, železniční stanice → Vernířovice, Sedm Dvorů, hájenka: ok; slots 15:43, real 15:43; exact / within 3 / all 1 / 1 / 1; 19 min; typed 402
  - Vernířovice, Sedm Dvorů, hájenka → Petrov nad Desnou, železniční stanice: ok; slots 16:52, real 16:52; exact / within 3 / all 1 / 1 / 1; 20 min; typed 471
  - Petrov nad Desnou, železniční stanice → Vernířovice, kostel: ok; slots 17:43, real 17:43; exact / within 3 / all 1 / 1 / 1; 17 min; typed 42
  - Vernířovice, kostel → Petrov nad Desnou, železniční stanice: ok; slots 18:24, real 18:24; exact / within 3 / all 1 / 1 / 1; 18 min; typed 83
  - Petrov nad Desnou, železniční stanice → Šumperk, autobusová stanice: not timed (empty, no stops on the way)

### 218 Šumperk-Rapotín-Velké Losiny

Bukovice: one bus that turns at once, Šumperk 12:25, 14:45, 16:00 (17:25 by the short road, then to the hotel), back 13:05, 15:25, 16:40: exact every 480, three slots, 1 bus. Horní Bohdíkov 13:55 / 14:32 and 18:25 / 18:57: exact every 480, 1 bus (every 240 is 30 min off). The hotel Praděd – Horní Bohdíkov shuttle (12:37, 14:57, 16:21 and back) serves Velké Losiny, škola, which nothing else does: own line every 480 with 12:37 and 14:57, 1 bus; the 16:21 / 16:35 off.

- **218**, every 480, 1 bus, window 12:00-17:30
  - Šumperk, autobusová stanice → Velké Losiny, Bukovice, konečná: ok; slots 12:25 14:45 16:00, real 12:25 14:45 16:00 17:25; exact / within 3 / all 3 / 3 / 7; 39 min; typed 204 344 419
  - Velké Losiny, Bukovice, konečná → Šumperk, autobusová stanice: ok; slots 13:05 15:25 16:40, real 13:05 15:25 16:40; exact / within 3 / all 3 / 3 / 6; 30 min; typed 244 384 459
- **218 Horní Bohdíkov**, every 480, 1 bus, window 13:30-19:30
  - Šumperk, autobusová stanice → Velké Losiny, Horní Bohdíkov: ok; slots 13:55 18:25, real 13:55 18:25; exact / within 3 / all 2 / 2 / 2; 32 min; typed 84 294
  - Velké Losiny, Horní Bohdíkov → Šumperk, autobusová stanice: ok; slots 14:32 18:57, real 14:32 18:57; exact / within 3 / all 2 / 2 / 3; 33 min; typed 116 331
- **218 Velké Losiny**, every 480, 1 bus, window 12:30-15:30
  - Velké Losiny, hotel Praděd → Velké Losiny, Horní Bohdíkov: ok; slots 12:37 14:57, real 12:37 14:15 14:57; exact / within 3 / all 2 / 2 / 7; 22 min; typed 216 356
  - Velké Losiny, Horní Bohdíkov → Velké Losiny, hotel Praděd: ok; slots 13:00 15:20, real 13:00 14:32 15:20; exact / within 3 / all 2 / 2 / 7; 14 min; typed 239 379

### 220 Šumperk-Jindřichov-Branná-Hanušovice

One bus round Jindřichov from 12:57 to 16:48: loop 12:57, Hanušovice 13:30, back by Branná 14:50, on 15:30, loop 15:45, Horní Bohdíkov 16:10, back 16:35. One circuit, every leg exact, every 480 (every 240 would repeat it in 16:57 – 20:35, where nothing runs), 1 bus. The 11:30 from Šumperk brings it.

- **220**, every 480, 1 bus, window 12:45-16:45
  - Jindřichov, železniční stanice → Jindřichov, železniční stanice: ok; slots 12:57, real 12:57 13:30; exact / within 3 / all 1 / 1 / 4; 13 min; typed 236
  - Jindřichov, železniční stanice → Hanušovice, Potraviny: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 3; 39 min; typed 269
  - Hanušovice, Potraviny → Branná, náměstí: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 1; 39 min; typed 349
  - Branná, náměstí → Jindřichov, železniční stanice: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 1; 15 min; typed 389
  - Jindřichov, železniční stanice → Jindřichov, železniční stanice: ok; slots 15:45, real 15:45 16:10; exact / within 3 / all 1 / 1 / 3; 24 min; typed 404
  - Jindřichov, železniční stanice → Velké Losiny, Horní Bohdíkov: ok; slots 16:10, real 16:10; exact / within 3 / all 1 / 1 / 2; 23 min; typed 429
  - Velké Losiny, Horní Bohdíkov → Jindřichov, železniční stanice: ok; slots 16:35, real 16:35; exact / within 3 / all 1 / 1 / 2; 13 min; typed 454

### 229 Šumperk-Nový Malín-Libina-Kamenná

Two buses: Šumperk 12:55 by Libina to Kamenná, Kamenná – Libina, náměstí and back (14:05, 14:20), Kamenná 14:38 to Šumperk; and Šumperk 15:20 the short way, back at once 16:05. Each every 480, all exact, 1 bus each. The first round has stops the second lacks.

- **229**, every 480, 1 bus, window 12:30-16:00
  - Šumperk, autobusová stanice → Kamenná, ŽD: ok; slots 12:55, real 12:55; exact / within 3 / all 1 / 1 / 1; 63 min; typed 234
  - Kamenná, ŽD → Libina, náměstí: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 1; 12 min; typed 304
  - Libina, náměstí → Kamenná, ŽD: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 2; 16 min; typed 319
  - Kamenná, ŽD → Šumperk, autobusová stanice: ok; slots 14:38, real 14:38; exact / within 3 / all 1 / 1 / 3; 57 min; typed 337
- **229 straight**, every 480, 1 bus, window 14:20-16:20
  - Šumperk, autobusová stanice → Kamenná, ŽD: ok; slots 15:20, real 15:20; exact / within 3 / all 1 / 1 / 3; 44 min; typed 379
  - Kamenná, ŽD → Šumperk, autobusová stanice: ok; slots 16:05, real 16:05; exact / within 3 / all 1 / 1 / 2; 42 min; typed 424

### 122 Jeseník-Šumperk

Šumperk 12:05, 14:05, 16:05 (every 120 at :05), Jeseník 12:35, 14:15, 18:15. Every 120 with Jeseník :15 even (14:15, 18:15 exact; 12:35 20 min off, no 16:15) as Step 8 (the interval Šumperk has), 2 buses. Two licences (931122, 950122); the Friday-only 12:05 / 14:05 of 950122 are not on Tuesday.

- **122**, every 120, 2 buses, window 13:30-15:30
  - Šumperk, autobusová stanice → Jeseník, autobusové nádraží: ok; slots 14:05, real 14:05; exact / within 3 / all 5 / 5 / 6; 80 min; typed 64
  - Jeseník, autobusové nádraží → Šumperk, autobusová stanice: ok; slots 14:15, real 14:15; exact / within 3 / all 2 / 2 / 6; 80 min; typed 74

### 213 Hanušovice-Staré Město

One bus runs 213 and 230 in turn on the Staré Město square from 12:36 to 18:11 (waits 1 to 24 min there, 54 min at Branná). One circuit every 480 with ten legs, all exact, 1 bus. The 12:20 from Hanušovice brings it.

- **213 + 230**, every 480, 1 bus, window 12:30-18:30
  - Staré Město, náměstí → Branná, u železniční stanice: ok; slots 12:40, real 12:40; exact / within 3 / all 1 / 1 / 1; 18 min; typed 219
  - Branná, u železniční stanice → Staré Město, náměstí: ok; slots 13:01, real 13:01; exact / within 3 / all 1 / 1 / 1; 22 min; typed 240
  - Staré Město, náměstí → Staré Město, náměstí: ok; slots 13:30, real 13:30; exact / within 3 / all 2 / 2 / 3; 31 min; typed 269
  - Staré Město, náměstí → Staré Město, Chrastice, točna: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 2; 7 min; typed 304
  - Staré Město, Chrastice, točna → Staré Město, náměstí: ok; slots 14:12, real 14:12; exact / within 3 / all 1 / 1 / 2; 8 min; typed 311
  - Staré Město, náměstí → Branná, u železniční stanice: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 2; 21 min; typed 334
  - Branná, u železniční stanice → Staré Město, náměstí: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 2; 21 min; typed 409
  - Staré Město, náměstí → Staré Město, náměstí: ok; slots 16:35, real 16:35; exact / within 3 / all 1 / 1 / 2; 33 min; typed 454
  - Staré Město, náměstí → Branná, u železniční stanice: ok; slots 17:09, real 17:09; exact / within 3 / all 1 / 1 / 1; 18 min; typed 8
  - Branná, u železniční stanice → Staré Město, náměstí: ok; slots 17:50, real 17:50; exact / within 3 / all 1 / 1 / 1; 21 min; typed 49

### 230 Staré Město-Branná

On the card of 213.


### 111 Jeseník-Bělá pod Pradědem

Jeseník :40 (14:40 – 17:40, also 7:35, 12:00, 13:00, 19:00), Bělá :03 (13:03 – 18:03 every hour). Every 60, 1 bus; the 13:00 and 19:00 are 20 min off the :40.

- **111**, every 60, 1 bus, window 14:30-16:30
  - Jeseník, autobusové nádraží → Bělá pod Pradědem, konečná: ok; slots 14:40 15:40, real 14:40 15:40; exact / within 3 / all 6 / 6 / 11; 21 min; typed 39
  - Bělá pod Pradědem, konečná → Jeseník, autobusové nádraží: ok; slots 15:03 16:03, real 15:03 16:03; exact / within 3 / all 8 / 9 / 11; 22 min; typed 2

### 112 Jeseník-Jeseník,Lázně

About every 30 min 13:15 – 15:45, then hourly. Every 30 at :05 / :35 fails at Jeseník (14:10 against 14:05). Exact every 120 with the four real departures of 13:30 – 15:30 at each end, 2 buses. Passing check ONE WAY at Jeseník, železniční stanice: the 13:15, 15:45, 18:20 and the 18:40 from the railway station.

- **112**, every 120, 2 buses, window 13:30-15:30
  - Jeseník, autobusové nádraží → Jeseník, Lázně, Priessnitz: ok; slots 13:35 14:10 14:35 15:05, real 13:35 14:10 14:35 15:05; exact / within 3 / all 10 / 10 / 21; 19 min; typed 4 34 69 94
  - Jeseník, Lázně, Priessnitz → Jeseník, autobusové nádraží: ok; slots 13:35 14:05 14:35 15:05, real 13:35 14:05 14:35 15:05; exact / within 3 / all 15 / 17 / 22; 18 min; typed 4 34 64 94

### 113 Jeseník-Lipová-lázně-Ostružná-Jindřichov

Town loop 13:31 → 13:45 → Ramzová – Branná – Jindřichov 14:30 → 14:35 → Jeseník 15:16 is one bus; loop 14:15 and the industrial zone 15:15 / 15:20 another. Two circuits every 480, all exact, 1 bus each. Branná, náměstí and Jeseník, u rybníčku have no other bus.

- **113**, every 480, 1 bus, window 13:30-15:30
  - Jeseník, autobusové nádraží → Jeseník, autobusové nádraží: ok; slots 13:31, real 13:31; exact / within 3 / all 1 / 1 / 2; 14 min; typed 270
  - Jeseník, autobusové nádraží → Jindřichov, železniční stanice: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 1; 45 min; typed 284
  - Jindřichov, železniční stanice → Jeseník, autobusové nádraží: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 41 min; typed 334
- **113 průmyslová zóna**, every 480, 1 bus, window 13:30-15:30
  - Jeseník, autobusové nádraží → Jeseník, autobusové nádraží: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 1; 13 min; typed 314
  - Jeseník, autobusové nádraží → Jeseník, průmyslová zóna: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 2; 5 min; typed 374
  - Jeseník, průmyslová zóna → Jeseník, autobusové nádraží: ok; slots 15:20, real 15:20; exact / within 3 / all 1 / 1 / 2; 7 min; typed 379

### 115 Jeseník-Hradec-Nová Ves-Velké Kunětice

Airfield 15:00 / 15:30, 16:35 / 17:00 (one bus turning at once): every 90 or 96 misses 17:00 by 6 min; exact every 480, 1 bus. Mikulovice 13:35 / 14:00 and Velké Kunětice 14:40 / 15:47: each its own road with stops no other bus serves, exact every 480, 1 bus each. At Mikulovice, obecní úřad only 116 arrives and only 115 leaves (116 12:30 from Zlaté Hory → 12:47 → 115 12:48): once, before 13:00; a sentence on the card.

- **115**, every 480, 1 bus, window 14:30-17:30
  - Jeseník, autobusové nádraží → Hradec-Nová Ves, letiště: ok; slots 15:00 16:35, real 15:00 16:35; exact / within 3 / all 2 / 2 / 6; 25 min; typed 359 454
  - Hradec-Nová Ves, letiště → Jeseník, autobusové nádraží: ok; slots 15:30 17:00, real 14:31 15:30 17:00; exact / within 3 / all 2 / 2 / 7; 25 min; typed 389 479
- **115 Mikulovice**, every 480, 1 bus, window 13:00-15:00
  - Jeseník, autobusové nádraží → Mikulovice, železniční stanice: ok; slots 13:35, real 13:35 14:40; exact / within 3 / all 1 / 1 / 3; 24 min; typed 274
  - Mikulovice, železniční stanice → Jeseník, autobusové nádraží: ok; slots 14:00, real 13:02 14:00; exact / within 3 / all 1 / 1 / 6; 52 min; typed 299
- **115 Velké Kunětice**, every 480, 1 bus, window 15:30-17:30
  - Jeseník, autobusové nádraží → Velké Kunětice, škola: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 2; 45 min; typed 339. Stands for the real 6:40, 14:40
  - Velké Kunětice, škola → Jeseník, autobusové nádraží: ok; slots 15:47, real 15:47; exact / within 3 / all 1 / 1 / 3; 43 min; typed 406

### 116 Zlaté Hory-Mikulovice-Jeseník-Lipová-lázně

Lipová – Zlaté Hory about hourly (12:59, 14:03, 15:03, 16:05 and 18:05 from Lipová, obchod, 17:01), Zlaté Hory – Lipová every two hours (12:44, 14:46, 16:49 to obchod, 18:15). The buses come from Jeseník (shorts 12:35, 14:35, 16:35 to Lipová) and go back from Zlaté Hory to Jeseník, železniční stanice (14:00, 17:49). Every 120 with Lipová :03 odd and Zlaté Hory :46 even, read where the trips end (Lipová, obchod), 2 buses. Passing check EACH WAY at Jeseník, nemocnice: the even-hour Lipová departures and the Jeseník shorts / Jeseník, železniční stanice trips; they are the buses going into and out of the shuttle, at no common minute, over the line's own stops (and 117, 120, 126 between Jeseník and Lipová). A circuit Jeseník → Lipová → Zlaté Hory → Lipová → Zlaté Hory → Jeseník every 120 would carry them but needs 4 buses.

- **116**, every 120, 2 buses, window 14:00-16:00
  - Lipová-lázně, konečná → Zlaté Hory, autobusová stanice: ok; slots 15:03, real 14:03 15:03; exact / within 3 / all 1 / 4 / 6; 77 min; typed 2
  - Zlaté Hory, autobusová stanice → Lipová-lázně, konečná: ok; slots 14:46, real 14:46; exact / within 3 / all 1 / 3 / 6; 65 min; typed 105

### 117 Jeseník-Bernartice-Javorník

Jeseník → Javorník 14:30, 16:00; Javorník → Žulová 12:25, 14:35, 16:20; Žulová → Jeseník 13:45, 16:05; Jeseník → Žulová 15:30. One bus is followed: Žulová 13:45 → Jeseník 14:20 → 14:30 → Javorník 15:30 → 16:20 → Žulová 16:50 (where it ends). Every 480, all exact. 117 15:30 / 120 15:30 at Javorník (0 min) and 120 12:25 / 117 12:25: a connection minute; Javorník is a hub, no pair.

- **117**, every 480, 1 bus, window 13:30-17:00
  - Žulová, autobusová stanice → Jeseník, autobusové nádraží: ok; slots 13:45, real 13:45 16:05; exact / within 3 / all 1 / 1 / 3; 35 min; typed 284
  - Jeseník, autobusové nádraží → Javorník, autobusová stanice: ok; slots 14:30, real 14:30 16:00; exact / within 3 / all 1 / 1 / 3; 60 min; typed 329
  - Javorník, autobusová stanice → Žulová, autobusová stanice: ok; slots 16:20, real 14:35 16:20; exact / within 3 / all 1 / 1 / 6; 30 min; typed 439

### 120 Jeseník-Javorník-Bílá Voda

Jeseník → Javorník :35 odd (13:35, 15:35, 17:35; 12:25 and 11:35 too), Javorník → Jeseník :30 odd (13:30, 15:30, 17:32): every 120, 2 buses. Bílá Voda: Jeseník 14:35, 16:35, Bílá Voda 14:30, 16:10 (two buses, 12:10 off): exact every 480, 2 buses. Passing check ONE WAY at Javorník: the Bílá Voda and Vlčice shorts, the 13:30 from Žulová, 18:10 Bílá Voda – Žulová, all on the same roads.

- **120**, every 120, 2 buses, window 13:00-15:00
  - Jeseník, autobusové nádraží → Javorník, autobusová stanice: ok; slots 13:35, real 13:35 14:35; exact / within 3 / all 5 / 5 / 16; 50 min; typed 34
  - Javorník, autobusová stanice → Jeseník, autobusové nádraží: ok; slots 13:30, real 13:30 14:50; exact / within 3 / all 2 / 5 / 15; 55 min; typed 29
- **120 Bílá Voda**, every 480, 2 buses, window 14:00-17:00
  - Jeseník, autobusové nádraží → Bílá Voda, léčebna: ok; slots 14:35 16:35, real 14:35 16:35; exact / within 3 / all 2 / 2 / 6; 75 min; typed 334 454
  - Bílá Voda, léčebna → Jeseník, autobusové nádraží: ok; slots 14:30 16:10, real 14:30 16:10; exact / within 3 / all 2 / 2 / 9; 70 min; typed 329 429

### 124 Jeseník-Rejvíz-Zlaté Hory

Rejvíz: one bus, Zlaté Hory 14:15 → Velamos → 14:20 → Jeseník 15:20 → 15:40 → Velamos 16:28 → Zlaté Hory 16:30 → 16:35 → Jeseník 17:25 → 19:00 → Zlaté Hory 19:50 (it sleeps there: the first trip is 4:30 from Zlaté Hory). One circuit every 480, all exact. Dětřichov: Jeseník 14:35, 16:05, 17:35, back 14:45, 16:17, 17:47: every 90 (Step 8), all within 2 min, 1 bus. The midday 12:00 / 12:15 round is off.

- **124**, every 480, 1 bus, window 14:00-20:00
  - Zlaté Hory, autobusová stanice → Zlaté Hory, Velamos: ok; slots 14:15, real 14:15 16:25; exact / within 3 / all 1 / 1 / 5; 3 min; typed 314
  - Zlaté Hory, Velamos → Jeseník, autobusové nádraží: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 3; 60 min; typed 319
  - Jeseník, autobusové nádraží → Zlaté Hory, Velamos: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 4; 48 min; typed 399
  - Zlaté Hory, Velamos → Zlaté Hory, autobusová stanice: ok; slots 16:28, real 14:20 16:28; exact / within 3 / all 1 / 1 / 6; 2 min; typed 447
  - Zlaté Hory, autobusová stanice → Jeseník, autobusové nádraží: ok; slots 16:35, real 14:26 16:35; exact / within 3 / all 1 / 1 / 6; 50 min; typed 454
  - Jeseník, autobusové nádraží → Zlaté Hory, autobusová stanice: ok; slots 19:00, real 15:40 19:00; exact / within 3 / all 1 / 1 / 6; 50 min; typed 119
- **124 Dětřichov**, every 90, 1 bus, window 14:30-18:00
  - Jeseník, autobusové nádraží → Jeseník, Dětřichov, konečná: ok; slots 14:35 16:05 17:35, real 14:35 16:05 17:35; exact / within 3 / all 3 / 3 / 5; 8 min; typed 4
  - Jeseník, Dětřichov, konečná → Jeseník, autobusové nádraží: ok; slots 14:47 16:17 17:47, real 14:45 16:17 17:47; exact / within 3 / all 2 / 3 / 5; 8 min; typed 16

### 125 Vidnava-Javorník

One bus from Javorník: Travná 13:50, 15:40, 18:30 and back at once, Nové Vilémovice 16:10 and back: one circuit every 480, all exact. Javorník 12:55 → Vidnava 13:40 → 14:00 → Javorník 14:45: every 480, 1 bus. The 15:00 from Vidnava is the bus of 126 from Jeseník two minutes after it arrives, once: off, a sentence on the card.

- **125**, every 480, 1 bus, window 13:30-19:00
  - Javorník, autobusová stanice → Javorník, Travná, konečná: ok; slots 13:50, real 13:50; exact / within 3 / all 1 / 1 / 2; 10 min; typed 289
  - Javorník, Travná, konečná → Javorník, autobusová stanice: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 3; 10 min; typed 299
  - Javorník, autobusová stanice → Javorník, Travná, konečná: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 1; 13 min; typed 399
  - Javorník, Travná, konečná → Javorník, autobusová stanice: ok; slots 15:53, real 15:53; exact / within 3 / all 1 / 1 / 1; 12 min; typed 412
  - Javorník, autobusová stanice → Uhelná, Nové Vilémovice, konečná: ok; slots 16:10, real 16:10; exact / within 3 / all 1 / 1 / 2; 18 min; typed 429
  - Uhelná, Nové Vilémovice, konečná → Javorník, autobusová stanice: ok; slots 16:28, real 16:28; exact / within 3 / all 1 / 1 / 2; 17 min; typed 447
  - Javorník, autobusová stanice → Javorník, Travná, konečná: ok; slots 18:30, real 18:30; exact / within 3 / all 1 / 1 / 1; 10 min; typed 89
  - Javorník, Travná, konečná → Javorník, autobusová stanice: ok; slots 18:40, real 18:40; exact / within 3 / all 1 / 1 / 1; 10 min; typed 99
- **125 Vidnava**, every 480, 1 bus, window 12:30-15:00
  - Javorník, autobusová stanice → Vidnava, náměstí: ok; slots 12:55, real 12:55; exact / within 3 / all 1 / 1 / 3; 45 min; typed 234
  - Vidnava, náměstí → Javorník, autobusová stanice: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 4; 45 min; typed 299

### 126 Jeseník-Vojtovice-Žulová-Vidnava

One bus Vidnava 14:35 → Žulová 15:00 → 15:05 → Vidnava 15:30 → 15:40 → Žulová 16:04 → 16:05 → Vidnava 16:30, then the Velká Kraš shuttle. Žulová – Vidnava exact every 480 with two slots each way (Vidnava 14:35 / 15:40 is 65 min, no interval covers it), 1 bus. Velká Kraš shuttle: Velká Kraš :47 at 16:47, 17:47, 18:47, Vidnava 16:30, 17:00, 18:00, 19:25: 3 each way at a repeating minute is a branch (passing check), every 60, 1 bus. Vojtovice: 12:55 / 13:15 and 15:10 / 15:35, every 480, 1 bus. Jeseník → Vidnava 13:30 and 14:00 arrive 14:28 and 14:58 and only 119 leaves Vidnava for Jeseník (14:30, 15:30): the buses run back as 119 (126 never leaves Vidnava for Jeseník, 119 never arrives there from Jeseník in the afternoon but once): 126 + 119 every 480, 2 buses. 118 also arrives at Vidnava 1 min before 126 leaves (14:34 / 14:35, 15:39 / 15:40); the other reading (118 → 126) is not taken, see the pairs table.

- **126**, every 480, 1 bus, window 14:30-16:30
  - Vidnava, náměstí → Žulová, autobusová stanice: ok; slots 14:35 15:40, real 14:35 15:40; exact / within 3 / all 2 / 2 / 6; 25 min; typed 334 399
  - Žulová, autobusová stanice → Vidnava, náměstí: ok; slots 15:05 16:05, real 15:05 16:05; exact / within 3 / all 2 / 2 / 8; 25 min; typed 364 424
- **126 Velká Kraš**, every 60, 1 bus, window 16:30-18:30
  - Vidnava, náměstí → Velká Kraš, železniční stanice: ok; slots 17:00 18:00, real 16:30 17:00 18:00; exact / within 3 / all 3 / 3 / 5; 8 min; typed 59
  - Velká Kraš, železniční stanice → Vidnava, náměstí: ok; slots 16:47 17:47, real 16:47 17:47; exact / within 3 / all 4 / 4 / 5; 8 min; typed 46
- **126 Vojtovice**, every 480, 1 bus, window 15:30-17:30
  - Žulová, autobusová stanice → Vlčice, Vojtovice, rozcestí: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 5; 15 min; typed 234 369. Stands for the real 12:55, 15:10
  - Vlčice, Vojtovice, rozcestí → Žulová, autobusová stanice: ok; slots 15:35, real 15:35; exact / within 3 / all 2 / 2 / 5; 15 min; typed 254 394
- **126 + 119**, every 480, 2 buses, window 13:00-16:30
  - Jeseník, autobusové nádraží → Vidnava, náměstí: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 1; 58 min; typed 269
  - Vidnava, náměstí → Jeseník, autobusové nádraží: ok; slots 14:30, real 13:50 14:30; exact / within 3 / all 2 / 2 / 5; 50 min; typed 329
  - Jeseník, autobusové nádraží → Vidnava, náměstí: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 1; 58 min; typed 299
  - Vidnava, náměstí → Jeseník, autobusové nádraží: ok; slots 15:30, real 15:30 16:10; exact / within 3 / all 1 / 1 / 5; 45 min; typed 389

### 119 Jeseník-Vidnava-Velká Kraš

No Simutrans line of its own: its afternoon is one way, Vidnava → Jeseník (13:50, 14:30, 15:30, 16:10, 17:20 from Velká Kraš). 14:30 and 15:30 are on 126 + 119, 16:10 and the 17:20 on the 121 lines. Off: the 13:50, Jeseník 14:45 → Vidnava and 16:45 → Velká Kraš.


### 121 Jeseník-Písečná-Žulová

In 13:00 - 19:00 121 runs only Jeseník → Žulová (14:00, 14:45, 15:45, 17:30, 19:00; 12:15 before), 118 only Žulová → Vidnava (14:05, 15:10, 16:05, 19:30) and 119 mostly Vidnava → Jeseník: at Žulová 121 arrives 5 times and never leaves, at Vidnava 118 arrives 4 times and never leaves. The three lines share their roads in a ring (121 out by Supíkovice and Černá Voda, 118 back through Černá Voda to Stará Červená Voda and Vidnava, 119 by Stará Červená Voda and Supíkovice to Jeseník). Two rounds chain on real trips: 121 14:00 → Žulová 15:00 → 118 15:10 → Vidnava 15:39 → 119 16:10 → Jeseník 17:00; 121 14:45 (by Nová Červená Voda) → 15:52 → 118 16:05 → 16:35 → 119 from Velká Kraš past Vidnava 17:30 → Jeseník 18:14. Each round is one Simutrans line every 480, 1 bus, all exact. No plates: a reading of the timetable, on the unsettled list. Step 4 FEWER on both: the window holds the 119 14:30 / 15:30 (typed on 126 + 119), the 13:50 and the 121 15:45 / 17:30, off the pattern. Passing check ONE WAY at Česká Ves: these and the Velké Kunětice shorts 13:30 / 14:00 (over these stops).

- **121 + 118 + 119**, every 480, 1 bus, window 13:30-17:30
  - Jeseník, autobusové nádraží → Žulová, autobusová stanice: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 4; 60 min; typed 299
  - Žulová, autobusová stanice → Vidnava, náměstí: ok; slots 15:10, real 14:05 15:10; exact / within 3 / all 1 / 1 / 3; 29 min; typed 369
  - Vidnava, náměstí → Jeseník, autobusové nádraží: FEWER; slots 16:10, real 13:50 14:30 15:30 16:10; exact / within 3 / all 1 / 1 / 6; 50 min; typed 429
- **121 + 118 + 119 Nová Červená Voda**, every 480, 1 bus, window 14:30-18:30
  - Jeseník, autobusové nádraží → Žulová, autobusová stanice: FEWER; slots 14:45, real 14:45 15:45 17:30; exact / within 3 / all 1 / 1 / 3; 67 min; typed 344
  - Žulová, autobusová stanice → Vidnava, náměstí: ok; slots 16:05, real 16:05; exact / within 3 / all 1 / 1 / 3; 30 min; typed 424
  - Vidnava, náměstí → Jeseník, autobusové nádraží: ok; slots 17:30, real 17:30; exact / within 3 / all 2 / 2 / 4; 44 min; typed 29

### 118 Jeseník-Žulová-Vidnava

On the card of 121 (15:10 and 16:05). Off: 14:05, 19:30, Stará Červená Voda shorts 13:25 / 13:45, Nová Červená Voda 12:25 / 12:48. Passing check ONE WAY at Stará Červená Voda: these.


### MHD Šumperk 1 PVT-Jesenická,žel.st.-Temenice konečná

Station :36 → Temenice, Temenice :59 → station, hourly 15:36 – 17:59 (one bus turning in 1 min at Temenice); the 15:16 / 15:39 second bus and the PVT trips 13:40 – 14:46 off. Every 60, 1 bus; window 15:30 – 17:30.

- **MHD Šumperk 1**, every 60, 1 bus, window 15:30-17:30
  - Šumperk, Jesenická železniční stanice → Šumperk, Temenice konečná: ok; slots 15:36 16:36, real 15:36 16:36; exact / within 3 / all 5 / 5 / 17; 22 min; typed 35
  - Šumperk, Temenice konečná → Šumperk, Jesenická železniční stanice: ok; slots 15:59 16:59, real 15:39 15:59 16:59; exact / within 3 / all 5 / 7 / 18; 21 min; typed 58

### MHD Šumperk 2 Lidická,krytý bazén-stadion-Domov důch.-PVT-Lidická,krytý bazén

One bus: loops 14:08, 15:05, (15:50 as 232), 16:05, 16:50 from Lidická, krytý bazén; 232 15:49 → 15:50 → 16:04 → 16:05 is the same bus (1 min), and 232's Třemešek and Plechy have no other bus. One circuit every 240 (the next real loop 18:10 is 2 min after the repeat), all exact, 1 bus.

- **MHD Šumperk 2 + 232**, every 240, 1 bus, window 14:00-18:00
  - Šumperk, Lidická krytý bazén → Šumperk, Lidická krytý bazén: ok; slots 14:08, real 14:08; exact / within 3 / all 1 / 2 / 3; 42 min; typed 67
  - Šumperk, Lidická krytý bazén → Šumperk, Lidická krytý bazén: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 3; 44 min; typed 124
  - Šumperk, Lidická krytý bazén → Šumperk, Lidická krytý bazén: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 2; 14 min; typed 169
  - Šumperk, Lidická krytý bazén → Šumperk, Lidická krytý bazén: ok; slots 16:05, real 16:05; exact / within 3 / all 1 / 1 / 3; 44 min; typed 184
  - Šumperk, Lidická krytý bazén → Šumperk, Lidická krytý bazén: ok; slots 16:50, real 16:50; exact / within 3 / all 1 / 1 / 4; 45 min; typed 229

### 232 Šumperk-Dolní Studénky,Třemešek-Šumperk

On the card of MHD Šumperk 2.


### MHD Šumperk 3 Jesenická,žel.st.-Lidická-Mototechna-Jesenická,žel.st.

One bus, loops from the station 13:18, 13:57, 14:25, 15:00, 15:40, 16:40, 17:15, 17:49. One circuit of the six loops 13:18 – 17:10, every 240, 1 bus; its repeat 17:18 / 17:57 stands for the real 17:15 / 17:49 (3 and 8 min).

- **MHD Šumperk 3**, every 240, 1 bus, window 13:00-17:00
  - Šumperk, Jesenická železniční stanice → Šumperk, Jesenická železniční stanice: ok; slots 13:18, real 13:18; exact / within 3 / all 1 / 2 / 5; 32 min; typed 17
  - Šumperk, Jesenická železniční stanice → Šumperk, Jesenická železniční stanice: ok; slots 13:57, real 13:57; exact / within 3 / all 1 / 2 / 5; 27 min; typed 56
  - Šumperk, Jesenická železniční stanice → Šumperk, Jesenická železniční stanice: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 1; 34 min; typed 84
  - Šumperk, Jesenická železniční stanice → Šumperk, Jesenická železniční stanice: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 2 / 4; 28 min; typed 119
  - Šumperk, Jesenická železniční stanice → Šumperk, Jesenická železniční stanice: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 3 / 4; 30 min; typed 159
  - Šumperk, Jesenická železniční stanice → Šumperk, Jesenická železniční stanice: ok; slots 16:40, real 16:40; exact / within 3 / all 1 / 1 / 5; 30 min; typed 219

### MHD Šumperk 4 aut.st.-nemocnice-hřbitov-nám.Republiky-aut.st.

One bus, loops 13:52, 14:26, 14:58, 15:38 (and 17:30). One circuit every 240, 1 bus; its repeat 17:52 is 22 min after the real 17:30.

- **MHD Šumperk 4**, every 240, 1 bus, window 13:30-16:30
  - Šumperk, autobusová stanice → Šumperk, autobusová stanice: ok; slots 13:52, real 13:52; exact / within 3 / all 1 / 2 / 4; 32 min; typed 51
  - Šumperk, autobusová stanice → Šumperk, autobusová stanice: ok; slots 14:26, real 14:26; exact / within 3 / all 1 / 1 / 3; 32 min; typed 85
  - Šumperk, autobusová stanice → Šumperk, autobusová stanice: ok; slots 14:58, real 14:58; exact / within 3 / all 1 / 1 / 3; 33 min; typed 117
  - Šumperk, autobusová stanice → Šumperk, autobusová stanice: ok; slots 15:38, real 15:38; exact / within 3 / all 1 / 2 / 3; 33 min; typed 157

### MHD Šumperk 5 aut.st.-TDK

TDK works: 13:41 / 14:15, 17:45 / 18:10 (and 5:45 / 6:12, 21:44 / 22:10). Every 240 misses 17:45 by 4 min; exact every 480, 1 bus.

- **MHD Šumperk 5**, every 480, 1 bus, window 13:30-18:30
  - Šumperk, autobusová stanice → Šumperk, TDK: ok; slots 13:41 17:45, real 13:41 17:45; exact / within 3 / all 2 / 3 / 4; 4 min; typed 44 280
  - Šumperk, TDK → Šumperk, autobusová stanice: ok; slots 14:15 18:10, real 14:15 18:10; exact / within 3 / all 2 / 3 / 4; 5 min; typed 69 314

### MHD Zábřeh 1 Skalička-žel.st.-poliklinika-sídl.Výsluní-poliklinika-žel.st.-Skalička

Two buses run town lines 1 and 2 of Zábřeh. At the station 2 arrives at 18:00 and 1 leaves at 18:01, and only 2 ends there and only 1 starts there all day. Bus A: 1 14:51 and 15:53 loops, 2 17:20 to the station, 1 18:01 back to Skalička; bus B: 2 13:21 loop, 14:31 to Olomoucká, 15:28 loop, empty to the station, 1 17:00 to Skalička. Each every 480 with the real minutes, 1 bus.

- **MHD Zábřeh, bus A**, every 480, 1 bus, window 14:30-18:30
  - Zábřeh, Skalička, rozcestí → Zábřeh, Skalička, rozcestí: ok; slots 14:51, real 14:51; exact / within 3 / all 1 / 1 / 3; 55 min; typed 350
  - Zábřeh, Skalička, rozcestí → Zábřeh, Skalička, rozcestí: ok; slots 15:53, real 15:53; exact / within 3 / all 1 / 1 / 2; 49 min; typed 412
  - Zábřeh, Skalička, rozcestí → Zábřeh, železniční stanice: ok; slots 17:20, real 14:31 17:20; exact / within 3 / all 1 / 1 / 6; 40 min; typed 19
  - Zábřeh, železniční stanice → Zábřeh, Skalička, rozcestí: ok; slots 18:01, real 18:01; exact / within 3 / all 1 / 1 / 1; 44 min; typed 60
- **MHD Zábřeh, bus B**, every 480, 1 bus, window 13:00-18:00
  - Zábřeh, Skalička, rozcestí → Zábřeh, Skalička, rozcestí: ok; slots 13:21, real 13:21; exact / within 3 / all 2 / 2 / 6; 49 min; typed 260
  - Zábřeh, Skalička, rozcestí → Zábřeh, Olomoucká: ok; slots 14:31, real 14:31 17:20; exact / within 3 / all 1 / 1 / 6; 42 min; typed 330
  - Zábřeh, Olomoucká → Zábřeh, Olomoucká: ok; slots 15:28, real 15:28; exact / within 3 / all 1 / 1 / 3; 35 min; typed 387
  - Zábřeh, Olomoucká → Zábřeh, železniční stanice: not timed (empty, no stops on the way)
  - Zábřeh, železniční stanice → Zábřeh, Skalička, rozcestí: ok; slots 17:00, real 17:00; exact / within 3 / all 1 / 1 / 1; 44 min; typed 479

### MHD Zábřeh 2 Skalička-žel.st.-aut.st.-Sušilova-škola-krytý bazén-žel.st.-Skalička

On the card of 1.


### 950157 Jeseník-Šumperk-Olomouc-Brno

Once a day each way: Jeseník 5:30, Brno 14:30. Every 480 with both, exact; Step 4 EMPTY (the repeats 13:30 and 6:30 sit in the window). In the game it needs 2 coaches (the real one waits 5 hours in Brno, longer than one period).

- **950157**, every 480, 2 buses, window 5:00-19:00
  - Jeseník, autobusové nádraží → Brno, ÚAN Zvonařka: EMPTY; slots 5:30 13:30(-), real 5:30; exact / within 3 / all 1 / 1 / 1; 240 min; typed 269
  - Brno, ÚAN Zvonařka → Jeseník, autobusové nádraží: EMPTY; slots 6:30(-) 14:30, real 14:30; exact / within 3 / all 1 / 1 / 1; 235 min; typed 329

### 950901 Jeseník-Krnov-Ostrava

Jeseník 7:45 (the short way by Krnov) and 13:05 (round Zlaté Hory and Město Albrechtice), Ostrava 13:30 (short) and 17:20 (long). Each road its own line every 480: the long one 1 coach, the short one 2 (Step 4 EMPTY on the repeat 15:45).

- **950901**, every 480, 1 bus, window 13:00-15:00
  - Jeseník, autobusové nádraží → Ostrava, Svinov, nádraží: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 1; 180 min; typed 244
  - Ostrava, Svinov, nádraží → Jeseník, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 185 min; typed 19. Stands for the real 17:20
- **950901 Krnov**, every 480, 2 buses, window 7:30-16:30
  - Jeseník, autobusové nádraží → Ostrava, Svinov, nádraží: EMPTY; slots 7:45 15:45(-), real 7:45; exact / within 3 / all 1 / 1 / 1; 165 min; typed 404
  - Ostrava, Svinov, nádraží → Jeseník, autobusové nádraží: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 1; 165 min; typed 269

### 950904 Jeseník-Rýmařov-Olomouc-Přerov

Jeseník 12:45 → Olomouc, Olomouc 15:55 → Jeseník: every 480, 1 coach. Jeseník 15:00 → Přerov, Přerov 5:45 → Jeseník: every 480, 2 coaches (EMPTY on the repeats). Off: Jeseník 5:20, 7:45, Olomouc 9:25, 14:10 (by Vrbno pod Pradědem, centrum: coverage exception, the Bruntálsko sheet serves it).

- **950904**, every 480, 1 bus, window 15:30-17:30
  - Jeseník, autobusové nádraží → Olomouc, autobusové nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 140 min; typed 224. Stands for the real 12:45
  - Olomouc, autobusové nádraží → Jeseník, autobusové nádraží: ok; slots 15:55, real 15:55; exact / within 3 / all 1 / 1 / 4; 175 min; typed 414
- **950904 Přerov**, every 480, 2 buses, window 5:30-18:30
  - Jeseník, autobusové nádraží → Přerov, autobusové nádraží: EMPTY; slots 7:00(-) 15:00, real 15:00; exact / within 3 / all 1 / 1 / 1; 180 min; typed 359
  - Přerov, autobusové nádraží → Jeseník, autobusové nádraží: EMPTY; slots 5:45 13:45(-), real 5:45; exact / within 3 / all 1 / 1 / 1; 210 min; typed 284

### Not modelled here

- 902920: Ostrava – Opava – Bruntál – Rýmařov – Šumperk (Z-Group): on the Opavsko · Hlučínsko sheet (920, 920 Rýmařov, 920 Opava).

## Found in the data

- 902920 (Ostrava – Opava – Bruntál – Rýmařov – Šumperk, Z-Group) is on the Opavsko · Hlučínsko sheet (920, 920 Rýmařov, 920 Opava) from the export of 20 Oct 2026. On this export Svinov → Šumperk runs 10:17, 14:17 and 16:47 (no 16:17), Šumperk → Svinov 12:35, 14:35, 18:35 (no 16:35), Svinov → Rýmařov 13:17 and 15:17, and two new Svinov → Bruntál trips (11:17, 12:17; back 13:03, 14:43). That card wants a recheck on the 13 Dec timetable.
- MHD Zábřeh (936001, 936002) is on this sheet by the plan, though Zábřeh is the Zábřežsko · Mohelnicko sheet's town; designed here so it is on a sheet.
- 930228 (Hanušovice – Malá Morava) has no version on 15 Dec; Malá Morava is on 209 and 227.
- No trip lists a stop twice in a row, none crosses the border, none is out of its tariff order; `terminus_alias` is empty.

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Plates: there is no vehicle source yet. Worth checking first: the 121 / 118 / 119 ring and 118 → 126 at Vidnava, 126 + 119, and the 206 / 219 rounds.
- Guaranteed connections and timed hubs; stands.
- The sheet page: 04_roster and 06_render were not run.

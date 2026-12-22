# Method check, Zlín · Otrokovice (city), 12 Dec 2026 (bus schedule method v4, city rules)

Timetable: CIS JŘ exports of 9 Dec 2026 (trolleybus licences in the city export JDF_mestske.zip, bus licences in JDF_bus.zip), Tue 15 Dec 2026. Every licence of `scope.json` was read from the version valid on the day; the trip counts equal `scope.json` except 825035 (26 against 27), 826055 (75 / 78), 826056 (17 / 16) and 826093 (8 / 6), where the plan counted the other of two versions with the same dates (see "Found in the data"). Every trip used runs on all five workdays of 14 – 18 Dec (none was dropped). Written by `authoring/write_method_check.py`.

Each Simutrans line is set at the busiest two hours of its own trips in 13:00 – 18:00, or 15:00 – 17:00 where that is within one trip (the window), as the city rules ask; Step 4 is tested there. A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00 – 23:00 (city lines change headway through the day, so the all-day counts are low by nature).

## Summary

- 38 lines: 19 trolleybus (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 99, 155, 156; traction T in the city export, `config.modes` and `line_labels`), 19 bus. 24 cards hold Simutrans lines; 5, 8, 13, 15, 36, 51, 53, 93, 156 are on the cards of 4, 7, 9, 3, 35, 52, 52, 55, 56; unmodelled 046, 057, 091, 092, 099. 31 Simutrans lines, 90 vehicles.
- 61 timed legs: 59 pass Step 4, 2 FEWER: 070 70 + 55 Otrokovice, Štěrkoviště, 055 55 Otrokovice, železniční stanice — each because another Simutrans line types the extra trips or they are buses going to the depot (under 55 and 70).
- Coverage: 209 stops served 13:00 – 19:00, 205 on a Simutrans line here; the other 4 are exceptions with reasons: Zlín, Podhoří, škola (School trips only: 5 at 13:13 and 15:18 and the school line 92 at 13:15, 14:05, 15:20.); Zlín, Památník Tomáše Bati (Three afternoon buses of 32 go round by it, one way (13:19 and 14:39 to Kudlov, 16:36 to U Majáku); every other stop of those trips is on 32.); Otrokovice, teplárna (One afternoon trip, the 70 shift bus from Štěrkoviště at 14:08 to Školní.); Otrokovice, pneumatikárna (One afternoon trip, the 70 shift bus from Štěrkoviště at 14:08 to Školní.).
- branch_check: 1 flag (SLOT-BRANCH 12:): the 12 slot 14:21 turning at točna u školy. path_check: 12, 32 Kudlov (12 14:21; 32 Kudlov 14:39 by Památník). passing_check: EACH WAY on 009, 014, 155, 013, 001, 055, 006, 033, 011, 010, 002, 053, 016, 051; ONE WAY on 052, 015, 032, 092, 004, 070, 056, 007, 008, 046, 034, 005. Each is explained under its line. Most are the city's other headways outside the model hours (every 15 / 20 before 14:00 and after 16:00) and depot runs; the passing check reads timed legs only, so trips on an untimed through leg (1 from Baťova nemocnice, 4 and 10 of 5 + 10 + 4, 13 of 9, 52 from křižovatka, 55 of 70 + 55) show up as off the pattern although the line carries them.
- The longest stop list has 59 entries (2; the limit is 255).
- Every real trip is typed at most once. The one trip on two lines is the shift trolleybus průmyslový areál 14:06: its part to the railway station is on 2 průmyslový areál, its part from the railway station (14:14) on 2 — two segments. Two window slots have no real trip within 3 min, both named on their cards: 6 from Otrokovice 15:56 (16:00) and 33 from zdravotní škola 16:49 (16:53). Legs read at a knot or typed through an untimed leg were checked at the stop where the vehicle leaves.
- Two owner checks: 3 + 15 through Lesní Čtvrť and 16 + 14 through Středová (under 3 and 14).
- Read in each line's own model hour by the formula (lib.line_anchor over every trip of the licence, window anchor − 30 to + 90 min), 25 legs do not pass. The formula counts the depot runs and the pieces of other numbers' runs filed under a licence, and its 16:00 window is 15:30 – 17:30, past the end of most lines' busy headway. Each line's window here is the busiest two hours of its own trips in 13:00 – 18:00, or 15:00 – 17:00 where that is within one trip of it; the reason for each leg:
  - 007 7 + 8, from Zlín, Univerzitní park: window 15:50-17:50, slots 15:56 16:08(-) 16:20(-) 16:32(-) 16:44 16:56(-) 17:08(-) 17:20(-) 17:32 17:44(-), real 15:58 16:13 16:28 16:43 17:00 17:15 17:30 17:48. the formula sees the depot runs to Baťova nemocnice, vozovna after 16:55; the route itself runs every 12 only in 13:56 – 15:48 (20 against 17 in 15:00 – 17:00).
  - 007 7 + 8, from Zlín, Valachův žleb: window 15:50-17:50, slots 16:01 16:13(-) 16:25(-) 16:37(-) 16:49 17:01(-) 17:13(-) 17:25(-) 17:37(-) 17:49, real 16:03 16:18 16:33 16:49 17:09 17:29 17:49. the formula sees the depot runs to Baťova nemocnice, vozovna after 16:55; the route itself runs every 12 only in 13:56 – 15:48 (20 against 17 in 15:00 – 17:00).
  - 001 1 Příluky, from Zlín, Univerzitní park: window 13:50-15:50, slots 15:03(-) 15:33(-) 15:48(-), real 13:57 14:57. the formula reads the 58 trips of the 8 trolleybus filed under licence 1; the Příluky trips are busiest in 16:00 – 18:00.
  - 001 1 Příluky, from Zlín, Příluky, točna: window 13:50-15:50, slots 13:55(-) 14:33(-) 15:35(-), real 14:16 15:28. the formula reads the 58 trips of the 8 trolleybus filed under licence 1; the Příluky trips are busiest in 16:00 – 18:00.
  - 003 3 + 15, from Zlín, Lesní Čtvrť: window 15:30-17:30, slots 15:50 16:20 16:50 17:20(-), real 15:47 16:17 16:47 17:25. through running holds only in 13:20 – 15:05 (owner check); in 15:30 – 17:30 the trips are within 3 min except 17:20 (17:25).
  - 016 16, from Zlín, Prštné, Náves: window 13:00-15:00, slots 13:00(-) 13:22(-) 13:46(-) 14:09 14:36, real 13:09 13:39 14:09 14:36. the formula picks 13:00 – 15:00, counting the trips of the 3 / 15 trolleybuses filed under 16; 16 itself is busiest 14:00 – 16:00 (10 against 7).
  - 012 12, from Zlín, Univerzitní park: window 15:30-17:30, slots 16:32 17:18(-), real 16:32. 15:30 – 17:30 holds one 12 trip; the line is hourly at no repeating minute, typed on its real 13:00 – 17:00.
  - 002 2, from Zlín, Bartošova Čtvrť: window 15:30-17:30, slots 15:33 15:45 15:57 16:09(-) 16:21(-) 16:33 16:45 16:57(-) 17:09(-) 17:21(-), real 15:33 15:45 16:00 16:15 16:30 16:45 17:05 17:25. every 12 runs 13:45 – 15:45 (19 – 20 against 16 in 15:00 – 17:00), not within one trip.
  - 002 2, from Otrokovice, železniční stanice: window 15:30-17:30, slots 15:38 15:50 16:02(-) 16:14(-) 16:26 16:38 16:50(-) 17:02(-) 17:14(-) 17:26, real 15:38 15:53 16:08 16:23 16:38 17:08 17:23. every 12 runs 13:45 – 15:45 (19 – 20 against 16 in 15:00 – 17:00), not within one trip.
  - 070 70 + 55, from Otrokovice, Štěrkoviště: window 15:30-17:30, slots 15:34 16:34, real 15:34 16:34 16:54 17:04. Step 4 FEWER: the 16:54 and 17:04 are 55 buses going to the depot.
  - 055 55, from Otrokovice, železniční stanice: window 13:30-15:30, slots 13:35 13:53 13:59 14:11 15:09 15:22, real 13:35 13:41 13:53 13:59 14:11 14:17 14:32 14:55 15:09 15:17 15:25. the extra trips in 13:30 – 15:30 are on 70 + 55 and 93 + 56 + 55 (typed once there).
  - 031 31, from Zlín, poliklinika: window 13:20-15:20, slots 13:49(-) 14:19(-) 14:49(-) 15:19, real 13:23 13:53 14:23 14:53 15:19. 13:20 – 15:20 has the :23 / :53 minutes; from 15:19 they are :19 / :49 (the window here, 15:00 – 17:00).
  - 032 32 U Majáku, from Zlín, poliklinika: window 15:30-17:30, slots 15:48 16:28(-) 17:08(-), real 15:47 16:07 16:36. U Majáku runs every 40 only to 16:00 (8 against 7 in 15:00 – 17:00, and 15:00 – 17:00 has 4 out against 3 back); after 16:00 the minutes change.
  - 032 32 U Majáku, from Zlín, U Majáku, točna: window 15:30-17:30, slots 16:08 16:48(-) 17:28(-), real 16:09 16:29 17:09. U Majáku runs every 40 only to 16:00 (8 against 7 in 15:00 – 17:00, and 15:00 – 17:00 has 4 out against 3 back); after 16:00 the minutes change.
  - 032 32 Kudlov, from Zlín, poliklinika: window 15:30-17:30, slots 16:08(-) 16:39(-) 17:27(-), real 16:27 17:17. U Majáku runs every 40 only to 16:00 (8 against 7 in 15:00 – 17:00, and 15:00 – 17:00 has 4 out against 3 back); after 16:00 the minutes change.
  - 032 32 Kudlov, from Zlín, Kudlov, točna: window 15:30-17:30, slots 15:56 16:35(-) 17:15(-), real 15:56 16:56. U Majáku runs every 40 only to 16:00 (8 against 7 in 15:00 – 17:00, and 15:00 – 17:00 has 4 out against 3 back); after 16:00 the minutes change.
  - 033 33, from Zlín, Zlínské Paseky, točna: window 15:30-17:30, slots 15:41 15:56 16:11 16:26 16:41 16:56 17:11(-) 17:26(-), real 15:41 15:56 16:11 16:26 16:41 16:56 17:16. 15:30 – 17:30 runs into the 20-minute service after 16:56; the window here is 15:00 – 17:00.
  - 033 33, from Zlín, Bartošova Čtvrť, zdravotní škola: window 15:30-17:30, slots 15:34 15:49 16:04 16:19 16:34 16:49(-) 17:04(-) 17:19(-), real 15:33 15:48 16:03 16:18 16:33 16:53 17:13. 15:30 – 17:30 runs into the 20-minute service after 16:56; the window here is 15:00 – 17:00.
  - 034 34, from Zlín, poliklinika: window 15:30-17:30, slots 15:34 16:04 16:40 17:06(-), real 15:35 16:05 16:41. 15:30 – 17:30 holds the 15:34, 16:04, 16:40 and an empty 17:06; the window here is 15:00 – 17:00.
  - 035 36 + 35, from Zlín, poliklinika: window 15:30-17:30, slots 15:46 16:16 16:46(-) 17:16(-), real 15:45 16:15. 36 and 35 stop at 16:35; 15:30 – 17:30 has two trips each way.
  - 035 36 + 35, from Zlín, Velíková, točna: window 15:30-17:30, slots 15:36 16:06(-) 16:36 17:06(-), real 15:35 16:35. 36 and 35 stop at 16:35; 15:30 – 17:30 has two trips each way.
  - 052 51 + 52, from Zlín, Malenovice, Centro: window 15:30-17:30, slots 15:55 17:15(-), real 15:55 16:35. after 16:00 the 51 rounds go by sklady and the Salaš round does not run; the two rounds run as modelled in 14:00 – 16:00 (5 against 4).
  - 052 51 + 52, from Zlín, Malenovice, točna: window 15:30-17:30, slots 16:30(-), real none. after 16:00 the 51 rounds go by sklady and the Salaš round does not run; the two rounds run as modelled in 14:00 – 16:00 (5 against 4).
  - 052 51 + 53 + 52, from Zlín, Malenovice, Centro: window 15:30-17:30, slots 16:18(-), real none. after 16:00 the 51 rounds go by sklady and the Salaš round does not run; the two rounds run as modelled in 14:00 – 16:00 (5 against 4).
  - 052 51 + 53 + 52, from Zlín, Malenovice, točna: window 15:30-17:30, slots 15:50 17:10(-), real 15:50. after 16:00 the 51 rounds go by sklady and the Salaš round does not run; the two rounds run as modelled in 14:00 – 16:00 (5 against 4).

## Vehicles and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole licence, both directions, in its busiest two hours of 13:00 – 18:00 (pieces of other numbers' runs included).

| Simutrans line | Every | Vehicles | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 7 + 8 | 12 | 7 | 15 | 6.5 (from 15:50) | 36 |
| 1 Příluky | 120 | 3 | 3 | 9.5 (from 13:50) | 15 |
| 10 + 9 + 13 | 120 | 5 | 8 | 10.5 (from 13:50) | 21 |
| 9 + 8 + 1 Slunečná | 120 | 1 | 2.5 | 10.5 (from 13:50) | 21 |
| 10 | 120 | 3 | 6 | 13 (from 13:20) | 25 |
| 4 | 30 | 3 | 2 | 5 (from 13:00) | 66 |
| 5 + 10 + 4 | 30 | 1 | 6 | 5 (from 13:00) | 13 |
| 3 + 15 | 30 | 3 | 8 | 4 (from 13:00) | 22 |
| 14 | 120 | 4 | 6 | 6.5 (from 15:30) | 25 |
| 16 | 120 | 2 | 5 | 5.5 (from 13:00) | 19 |
| 11 Na Gruntech | 120 | 2 | 3 | 5.5 (from 13:50) | 26 |
| 11 průmyslová zóna | 180 | 2 | 2 | 5.5 (from 13:50) | 22 |
| 12 | 240 | 2 | 2 | 2 (from 13:00) | 23 |
| 2 | 12 | 9 | 10 | 11.5 (from 15:30) | 45 |
| 2 průmyslový areál | 480 | 1 | 0.25 | 11.5 (from 15:30) | 8 |
| 6 | 12 | 8 | 10 | 10 (from 13:10) | 40 |
| 155 | 120 | 3 | 6 | 6.5 (from 13:20) | 15 |
| 70 + 55 | 60 | 2 | 3 | 6.5 (from 15:30) | 44 |
| 55 | 120 | 3 | 6 | 9 (from 13:10) | 15 |
| 93 + 56 + 55 Kvítkovice | 180 | 2 | 3 | 9 (from 13:10) | 19 |
| 56 Baťov | 60 | 1 | 2 | 1.5 (from 13:00) | 19 |
| 31 | 30 | 2 | 4 | 5 (from 13:00) | 19 |
| 32 U Majáku | 40 | 3 | 3 | 6.5 (from 13:10) | 23 |
| 32 Kudlov | 120 | 2 | 3 | 6.5 (from 13:10) | 16 |
| 33 | 15 | 4 | 8 | 8 (from 13:00) | 26 |
| 34 | 120 | 2 | 2 | 2.5 (from 13:10) | 45 |
| 36 + 35 | 30 | 3 | 4 | 3 (from 15:00) | 36 |
| 38 | 30 | 3 | 4 | 5 (from 15:40) | 36 |
| 51 + 52 | 80 | 1 | 3 | 3 (from 13:00) | 14 |
| 51 + 53 + 52 | 80 | 1 | 4.5 | 3 (from 13:00) | 14 |
| 90 | 480 | 2 | 0.75 | 2 (from 13:00) | 30 |

## Vehicles that change number

No licence has Navaznosti or notes. Read instead: every trip ending at a stop where a trip of another number leaves in the same minute (the export cuts DSZO runs at náměstí Míru, náměstí Práce, Baťova nemocnice, Otrokovice), arrivals of one line followed by departures of another within 8 min at every terminus, stops where one line only arrives and another only leaves, the licence names, and `cr-plan/data/derived/interline.txt` (zlin: 825051 ⇄ 825052 only). At hubs (náměstí Míru, Otrokovice, železniční stanice, Univerzitní park) many lines turn; there a pair counts only with 0-minute continuations or the same minutes in every round.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 7 ⇄ 8 → 1 | Kocanda / Valachův žleb; Baťova nemocnice; Sportovní hala / Univerzitní park | Licence names one route both ways; 8 → 1 0 min 29 of 29 in the afternoon (57 a day); loop counts balance only with 7 and 8 together. | Yes: 7 + 8, every 12, 7 trolleybuses. |
| 10 → 9 → 13 | náměstí Míru | 0 min: 10 → 9 52 a day, 9 → 13 48 a day. | Yes: 10 + 9 + 13, every 120 on the real minutes, 5. |
| 9 → 8 → 1 → 9 | Slunečná, Baťova nemocnice, náměstí Míru | 0 min at each change, Středová 13:52, 14:28, 15:39. | Yes: 9 + 8 + 1 Slunečná, every 120 (14:28, 15:39), 1. |
| 5 → 10 → 4 | náměstí Práce, náměstí Míru | 0 min, 9 of 9 at náměstí Práce 13:21 – 17:16; one round of 30 min. | Yes: 5 + 10 + 4, every 30, 1. |
| 3 ⇄ 15 | Lesní Čtvrť | 1 min, every round 13:20 – 15:05 both ways; apart from 15:00 at the same headway. | Yes: 3 + 15, every 30, 3 (apart 4); owner check. |
| 16 ⇄ 14 | Jižní Svahy, Středová | 1 – 4 min, every round 12:30 – 14:00 both ways; none 14:00 – 16:00 (both every 24). | No: apart at the peak; owner check. |
| 14 → 5 | náměstí Práce | 0 min, 17:14 – 19:43, one way, after the peak. | No: off the model hours; named on the cards. |
| 70 → 55 → 70 | Otrokovice, železniční stanice; Štěrkoviště | 70 → 55 0 min 7 of 7 (hourly :47 / :17); 55 → 70 2 min :32 → :34. | Yes: 70 + 55, every 60, 2. |
| 52 → 51 → 52 / 53 → 52 | Malenovice, točna, křižovatka, škola, Salaš | 0 – 1 min, 8 of 8, 6 of 6, 4 of 4; national interline list. | Yes: 51 + 52 and 51 + 53 + 52, every 80, 1 + 1. |
| 93 / 56 → 55 / 93 → 55 | Otrokovice, Kvítkovice, náves; železniční stanice | 93 13:08 → 55 13:34 (4 min), 56 14:00 → 93 14:21 (2) → 55 14:32 (0), 93 14:26 → 55 14:48 (0), 56 14:58 → 93 15:17 (0) → 55 15:25 (0); evening 56 → 55 17:32, 18:17. | Yes: 93 + 56 + 55 Kvítkovice, every 180, 2. |
| 36 → 35 | Velíková, točna | Same licence name; 36 only out, 35 only back in the afternoon; 13 – 14 min, every round 14:22 – 16:35. | Yes: 36 + 35, every 30, 3. |
| 56 → 56, 156 → 155 | Štěrkoviště | 56 14:39 → 56 14:58 to Kvítkovice (0 min); 156 15:39 → 155 15:58 (0 min). | Partly: 56 Baťov (14:39, 15:39) goes back empty; the 14:58 is on 93 + 56 + 55, the 15:58 off the pattern of 155. |
| 2, 6, 155, 55 | Otrokovice, železniční stanice | 0 – 2 min continuations at no regular minute (2 → 155 14:21, 155 → 6 14:07, 6 → 155 15:30, 155 → 55 15:05, 15:50). Each line turns mostly on its own. | No. |
| 1 Příluky with 7 + 8 | Sportovní hala / Univerzitní park | Counts at the loop fit a shared pool, but the two stop names hide which trolleybus leaves; no 0-minute evidence. | No: a pair without evidence stays apart. |
| 10 ⇄ 51 | Malenovice, Centro | 1 – 9 min, trolleybus and bus. | No. |
| 8 → 2, 9 → 7, 34 → 35 → 70 / 38, 11 → 1, 90 → 70 | Školní, náměstí Míru, Pančava, náměstí Práce | 0 min, to Baťova nemocnice, vozovna. | No: depot runs. |
| 31 → 34, 90 → 32, 5 → 92, 13 → 1, 13 → 2 | Školní, náměstí Práce, Podhoří, škola, Slovenská, Dlouhá | 0 min, once or twice: out of the depot, positioning, school. | No. |

No line of this sheet continues as a line of another sheet: DSZO runs only these licences, and the national interline list has no zlin pair with another sheet. No `partner` licence.

## Line by line

### Trolleybus 7 — Zlín,Sportovní hala - Zlín,Baťova nem. - Zlín,Jižní Svahy,Kocanda

Trolleybus; read from the city export. 7 Univerzitní park → Kocanda and 8 Valachův žleb → Baťova nemocnice → (as 1) Sportovní hala are one route both ways: the licence names (Sportovní hala – Baťova nem. – Kocanda, and back), the 0-min run-on 8 → 1 at Baťova nemocnice (29 of 29 afternoon), and the loops: at Kocanda / Valachův žleb 7 arrives 17 and 8 leaves 18 in 14:00 – 18:00, at Sportovní hala / Univerzitní park 8 + 1 arrive 16 and 7 leaves 20 (the other 4 are Příluky and 9 trolleybuses). Every 12 in 13:56 – 15:48 at Univerzitní park :08 and Valachův žleb :01 (a minute early after 15:00); window 14:00 – 16:00, all 20 slots within 1 min. 7 trolleybuses (36 + 22 + 15 min running, 5 – 6 min at the loops). Line anchor by the formula is 16:20 because of the depot runs after 16:55; the busiest two hours of the route itself are 14:00 – 16:00. Passing check ONE WAY at Školní on 7 and 8: 13:13, 13:18, 13:28, 13:33 and 16:13 – 18:28 are 15 / 20-minute minutes; Školní / Univerzitní park → Baťova nemocnice, vozovna and the 8s ending at Školní (17:17) are depot runs.

- **7 + 8**, every 12, 7 vehicles, window 14:00-16:00, 46 entries
  - Zlín, Univerzitní park → Zlín, Jižní Svahy, Kocanda: ok; slots 14:08 14:20 14:32 14:44 14:56 15:08 15:20 15:32 15:44 15:56, real 14:08 14:20 14:32 14:44 14:56 15:07 15:19 15:31 15:43 15:58; exact / within 3 / all 11 / 30 / 56; 36 min; typed 7
  - Zlín, Valachův žleb → Zlín, Baťova nemocnice: ok; slots 14:01 14:13 14:25 14:37 14:49 15:01 15:13 15:25 15:37 15:49, real 14:01 14:13 14:25 14:37 14:49 15:00 15:12 15:24 15:36 15:48; exact / within 3 / all 17 / 35 / 56; 22 min; typed 0
  - Zlín, Baťova nemocnice → Zlín, Sportovní hala: not timed (15 min); the trolleybus runs on as 7

### Trolleybus 8 — Zlín,Jižní Svahy,Kocanda - Zlín,Baťova nem. - Zlín,Sportovní hala

Trolleybus; read from the city export. On the card of 7 (the way back of 7, running on at Baťova nemocnice as 1). The 8s from Slunečná (13:55, 14:31, 15:42) are 9 trolleybuses going round: on 9 + 8 + 1 Slunečná.


### Trolleybus 1 — Zlín,Příluky,točna - Zlín,Sportovní hala

Trolleybus; read from the city export. Two parts. 58 trips a day Baťova nemocnice → Sportovní hala each leave in the minute an 8 arrives (29 of 29 in 12:00 – 20:00, 0 min): the 8 trolleybus running on; modelled on 7 + 8. Own route Univerzitní park – Příluky, nová zastávka / Příluky, točna – Sportovní hala: out 13:57, 14:57, 17:03, 17:33, 17:48, 18:18, 18:58; back 13:02, 14:16, 15:28, 16:33, 17:35, 17:55, 18:15, 18:55 (7 and 8 in 13:00 – 19:00: a branch by the 3-each-way rule; Příluky, točna has no other line). Hourly until 16:33, every 15 – 30 from 17:00; its busiest two hours in 13:00 – 18:00 are 16:00 – 18:00 (3 out, 3 back; 15:00 – 17:00 has one and two). No even interval passes Step 4 there (every 30 / 20 miss 17:48 / 17:35), so every 120 with the three real minutes each way, exact; 18:15, 18:18 and later are off the pattern. The 16:33 back is the trolleybus of the 5 from náměstí Práce 16:19. 3 trolleybuses by pattern_need (the two-name loops stop slot_need, so the count follows one trolleybus round over the 120-minute repeat). Passing check EACH WAY at náměstí Práce: the hourly Příluky trips before 16:00 and 18:55 / 18:58 at other minutes; Podvesná XVII 12:51, 13:08, 13:53 come out of the depot; Baťova nemocnice trips are on the untimed through legs of 7 + 8 and 9 + 8 + 1 (the check reads timed legs only).

- **1 Příluky**, every 120, 3 vehicles, window 16:00-18:00, 23 entries
  - Zlín, Univerzitní park → Zlín, Příluky, nová zastávka: ok; slots 17:03 17:33 17:48, real 17:03 17:33 17:48; exact / within 3 / all 3 / 4 / 21; 13 min; typed 2 32 47
  - Zlín, Příluky, točna → Zlín, Sportovní hala: ok; slots 16:33 17:35 17:55, real 16:33 17:35 17:55; exact / within 3 / all 6 / 8 / 21; 15 min; typed 34 54 92

### Trolleybus 9 — Zlín,Jižní Svahy,Středová - Zlín,Školní - Zlín,Náměstí Míru

Trolleybus; read from the city export. 9 náměstí Míru – Středová. Its trolleybuses come from poliklinika as 10 (52 trips a day, 0 min at náměstí Míru) and go back as 13 to Antonínova (48 a day, 0 min), or go round from Středová only to Slunečná, on as 8 to Baťova nemocnice and as 1 to náměstí Míru and out again as 9 (0 min at each change; Středová 13:52, 14:28, 15:39, náměstí Míru 14:24, 15:01, 16:13). So two Simutrans lines: 10 + 9 + 13, typed where the vehicles leave, poliklinika (14:02, 14:30, 14:42, 15:06, 15:16, 15:28, 15:40, 15:52) and Středová (14:05, 14:17, 14:39, 14:51, 15:03, 15:15, 15:27, 15:52), about every 12 but with no even pattern that passes Step 4 at poliklinika, so every 120 with the eight real minutes each way, exact; and 9 + 8 + 1 Slunečná every 120 with the real 14:28 and 15:39 at Středová (one round of 45 minutes), 1 trolleybus. The rest of the 9s from náměstí Míru turn there at once (14:09 → 14:19). Main line 5 trolleybuses: the 120-minute repeat pairs the 15:52 into 16:02 – 14:02 with one long wait; the real afternoon runs on 4 to 5. Passing check EACH WAY at Čepkov: the náměstí Míru → Středová part of the main line is a separate 9 trip after the 10 (the check does not join them); 13:07 – 13:39 and 16:22 – 18:43 are other minutes.

- **10 + 9 + 13**, every 120, 5 vehicles, window 14:00-16:00, 21 entries
  - Zlín, poliklinika → Zlín, Jižní Svahy, Středová: ok; slots 14:02 14:30 14:42 15:06 15:16 15:28 15:40 15:52, real 14:02 14:30 14:42 15:06 15:16 15:28 15:40 15:52; exact / within 3 / all 15 / 27 / 54; 19 min; typed 5 15 27 39 51 61 89 101
  - Zlín, Jižní Svahy, Středová → Zlín, poliklinika: ok; slots 14:05 14:17 14:39 14:51 15:03 15:15 15:27 15:52, real 14:05 14:17 14:39 14:51 15:03 15:15 15:27 15:52; exact / within 3 / all 9 / 32 / 51; 21 min; typed 2 14 26 51 64 76 98 110
- **9 + 8 + 1 Slunečná**, every 120, 1 vehicle, window 14:00-16:00, 26 entries
  - Zlín, Jižní Svahy, Středová → Zlín, Slunečná: ok; slots 14:28 15:39, real 14:28 15:39; exact / within 3 / all 2 / 2 / 15; 3 min; typed 38 87
  - Zlín, Slunečná → Zlín, Baťova nemocnice: not timed (21 min); the trolleybus runs on as 1
  - Zlín, Baťova nemocnice → Zlín, náměstí Míru: not timed (9 min); the trolleybus runs on as 9
  - Zlín, náměstí Míru → Zlín, Jižní Svahy, Středová: not timed (12 min)

### Trolleybus 13 — Zlín,Lesní Čtvrť - Zlín,Antonínova

Trolleybus; read from the city export. Mostly the 9 trolleybus running on (on 10 + 9 + 13). Own trips Lesní Čtvrť ↔ centre: UP / poliklinika → Lesní Čtvrť 13:24, 13:32, 13:53, 14:47, 15:18; Lesní Čtvrť → Antonínova 13:40, 14:10, 15:05, 15:40 (to Slovenská, on as 1), 17:21 (on as 2), 19:10. Short workings of the 3 + 15 corridor: fewer than 3 in 15:00 – 18:00 with none in 16:00 – 17:00, so not peak trips, and every stop is on 3 + 15: listed, no line. Passing check EACH WAY at Slovenská: these trips.


### Trolleybus 10 — Zlín,Náměstí Míru - Zlín,Malenovice,Centro

Trolleybus; read from the city export. 10 own route náměstí Míru – Malenovice, Centro: from náměstí Míru 13:08, 13:38, 13:53, 14:06, 14:30, 14:48, from Malenovice 13:13, 13:28, 13:41, 14:05, 14:23, 14:42, 14:59 (13:00 – 15:00, its busiest hours), fewer after. No even pattern passes Step 4; every 120 with the six real minutes each way (exact). Six against seven: the 13:13 from Malenovice is off the pattern (both ends at one rate). Every trolleybus from Malenovice leaves náměstí Míru again in the minute it arrives (all seven), so that leg has lay 0: 3 trolleybuses. Its other trips are other trolleybuses running on (poliklinika – náměstí Míru: 9; náměstí Práce – náměstí Míru: 5 → 4). Malenovice, Centro: 51 buses arrive 1 – 9 min before some 10 departures (bus and trolleybus, at a hub): chance. Passing check EACH WAY at Malenovice, Centro: 12:40, 13:13, 13:27, 15:16, 15:26, 15:58 and the untimed 10 legs of 5 + 10 + 4 and 10 + 9 + 13.

- **10**, every 120, 3 vehicles, window 13:00-15:00, 32 entries
  - Zlín, náměstí Míru → Zlín, Malenovice, Centro: ok; slots 13:08 13:38 13:53 14:06 14:30 14:48, real 13:08 13:38 13:53 14:06 14:30 14:48; exact / within 3 / all 7 / 12 / 20; 21 min; typed 7 37 52 65 89 107
  - Zlín, Malenovice, Centro → Zlín, náměstí Míru: ok; slots 13:28 13:41 14:05 14:23 14:42 14:59, real 13:13 13:28 13:41 14:05 14:23 14:42 14:59; exact / within 3 / all 6 / 9 / 15; 25 min; typed 27 40 64 82 101 118

### Trolleybus 4 — Zlín,Podhoří,točna - Zlín,Lešná,zoo - Zlín,Podhoří,točna

Trolleybus; read from the city export. Two routes. The long loop Podhoří – centre – Vršava – Kostelec – Lešná zoo – Štípa – Vršava – centre – Podhoří (45 stops) every 30: 14:18, 14:47, then :16 / :46 from 15:16 to 16:47, every 20 from 17:11. Window 15:00 – 17:00 (15:00 – 17:00 is within one trip of the busiest hours), every 30 at :16, 4 of 4 within 1 min; 3 trolleybuses. The short loop: 5 leaves Podhoří :06 / :36, at náměstí Práce the 10 leaves in the same minute (9 of 9, 13:21 – 17:16) and at náměstí Míru the 4 to Podhoří leaves in the same minute (13:26 … 16:53); back at Podhoří the next 5 leaves 0 – 2 min later. One trolleybus round of 30 minutes: 5 + 10 + 4 every 30, Podhoří timed, 1 trolleybus. Passing check ONE WAY at Podhoří: the náměstí Míru → Podhoří trips are on the untimed leg of 5 + 10 + 4; Vršava 12:46, 13:11 (the midday round the other way, 5 to Vršava 12:08, 12:33), Univerzitní park 12:30, Dlouhá 12:49, náměstí Míru 14:45 and 17:21, Podhoří 18:05 are off the pattern.

- **4**, every 30, 3 vehicles, window 15:00-17:00, 44 entries
  - Zlín, Podhoří, točna → Zlín, Podhoří, točna: ok; slots 15:16 15:46 16:16 16:46, real 15:16 15:46 16:16 16:47; exact / within 3 / all 5 / 18 / 29; 66 min; typed 15
- **5 + 10 + 4**, every 30, 1 vehicle, window 14:00-16:00, 19 entries
  - Zlín, Podhoří, točna → Zlín, náměstí Práce: ok; slots 14:06 14:36 15:06 15:36, real 14:06 14:36 15:06 15:36; exact / within 3 / all 9 / 10 / 13; 10 min; typed 5
  - Zlín, náměstí Práce → Zlín, náměstí Míru: not timed (6 min); the trolleybus runs on as 4
  - Zlín, náměstí Míru → Zlín, Podhoří, točna: not timed (13 min)

### Trolleybus 5 — Zlín,Podhoří,točna - Zlín,Lešná,zoo - Zlín,Sportovní hala

Trolleybus; read from the city export. On the card of 4 (5 + 10 + 4). After the peak the 14 from Středová ends at náměstí Práce and leaves as 5 to Sportovní hala in the same minute (17:25, 17:55, 18:34, 19:14, 19:54): one-way through running in the evening, off the model hours; its stops are on 14 and 7 + 8. 13:13 and 15:18 run two stops to Podhoří, škola and on as 92 (school line). Passing check ONE WAY at náměstí Práce: those evening trips and the untimed 10 leg.


### Trolleybus 3 — Zlín,Lesní Čtvrť - Zlín,Louky,točna

Trolleybus; read from the city export. Owner check. Louky – Lesní Čtvrť every 30 all afternoon. Through vehicles: 3 arrives Lesní Čtvrť 13:49, 14:19, 14:49 and 15 leaves 13:50, 14:20, 14:50; 15 arrives 13:24 (13:20 trip), 14:04, 14:34 and 3 leaves 13:35 (after the 13:24, 11 min) / 14:05, 14:35 (1 min). From 15:00 both turn on their own (3 at :02 / :32, 15 at :17 / :47). Regular through running both ways in 13:20 – 15:05, so one Simutrans line 3 + 15 every 30 (vehicles that run on as another number are modelled as one line, before the other rules), window 13:20 – 15:20, where it runs so: all window slots exact. 3 trolleybuses; apart 4 (2 + 2). By count 15:00 – 17:00 is within one trip of the busiest hours; there the trips take 2 – 3 min longer (24 / 23 min), both lines turn apart and the real minutes are 2 – 3 min earlier than the slots (still within Step 4), so the through model stands for the early afternoon. Off the pattern: Prštné 18:09, the 18:25 / 18:44 evening minutes.

- **3 + 15**, every 30, 3 vehicles, window 13:20-15:20, 49 entries
  - Zlín, Louky, točna → Zlín, Lesní Čtvrť: ok; slots 13:27 13:57 14:27 14:57, real 13:27 13:57 14:27 14:57; exact / within 3 / all 9 / 16 / 26; 22 min; typed 26
  - Zlín, Lesní Čtvrť → Zlín, Mladcová, Bartošův dům: ok; slots 13:20 13:50 14:20 14:50, real 13:20 13:50 14:20 14:50 15:17; exact / within 3 / all 9 / 13 / 29; 18 min; typed 19
  - Zlín, Mladcová, Bartošův dům → Zlín, Lesní Čtvrť: ok; slots 13:48 14:18 14:48 15:18, real 13:48 14:18 14:48 15:16; exact / within 3 / all 7 / 20 / 29; 16 min; typed 17
  - Zlín, Lesní Čtvrť → Zlín, Louky, točna: ok; slots 13:35 14:05 14:35 15:05, real 13:35 14:05 14:35 15:03; exact / within 3 / all 11 / 16 / 26; 21 min; typed 4

### Trolleybus 15 — Zlín,Lesní Čtvrť - Zlín,Mladcová,Bartošův dům

Trolleybus; read from the city export. On the card of 3 (3 + 15). Passing check ONE WAY at náměstí Míru: 13:56 to náměstí Míru (on as 7), 18:05, 18:45 (every 40 in the evening).


### Trolleybus 14 — Zlín,Jižní Svahy,Středová - Zlín,Lesní hřbitov - Zlín,Filmové Ateliéry,točna

Trolleybus; read from the city export. Středová – Filmové Ateliéry: every 30 until 14:00, about every 24 from 14:00 to 16:00, then 15 – 30. Busiest two hours 15:00 – 17:00 (6 each way: Středová 15:09, 15:33, 15:57, 16:12, 16:27, 16:58; Filmové Ateliéry 15:06, 15:30, 15:54, 16:18, 16:33, 16:48). No even interval passes Step 4 there; every 120 with the six real minutes each way, exact. 4 trolleybuses: the 15:06 from Filmové Ateliéry belongs to the trolleybus that left Středová at 14:45, and the 16:58 comes back at 17:19, outside the window; repeated every 120 minutes that pairing leaves one wait of 108 minutes, so the count is one higher than the real 15:00 – 17:00 needs. Through running with 16 at Středová before 14:00: 16 arrives 12:57, 13:28, 13:58 and 14 leaves 12:59, 13:29, 13:59; 14 arrives 12:42, 13:12, 13:43 and 16 leaves 12:46, 13:14, 13:44. From 14:00 no 14 or 16 leaves Středová within 5 min of the other's arrival. Regular, but only in the 30-minute hours; one line every 30 would drop the busier afternoon (6 an 2 hours on 14). Rule applied to 3 + 15 and 14 + 16 alike: model the through running where the through line also passes Step 4 in the line's busiest hours; 3 + 15 does (within 3 min), 16 + 14 does not; both are on the owner checks with the other option. Evening: 14 → 5 at náměstí Práce (0 min, 17:14 – 19:43), one way after the peak. Passing check EACH WAY at Čepkov: 12:51 – 14:45 and 17:14 – 18:10 at other minutes.

- **14**, every 120, 4 vehicles, window 15:00-17:00, 25 entries
  - Zlín, Jižní Svahy, Středová → Zlín, Filmové Ateliéry, točna: ok; slots 15:09 15:33 15:57 16:12 16:27 16:58, real 15:09 15:33 15:57 16:12 16:27 16:58; exact / within 3 / all 8 / 13 / 32; 20 min; typed 8 32 56 71 86 117
  - Zlín, Filmové Ateliéry, točna → Zlín, Jižní Svahy, Středová: ok; slots 15:06 15:30 15:54 16:18 16:33 16:48, real 15:06 15:30 15:54 16:18 16:33 16:48; exact / within 3 / all 7 / 16 / 33; 25 min; typed 5 29 53 77 92 107

### Trolleybus 16 — Zlín,Jižní Svahy,Středová - Zlín,Prštné,Náves

Trolleybus; read from the city export. Prštné – Středová: every 30 until 14:00, about every 24 in 14:00 – 16:10, then 16:42, 17:07. Every 120 with the five real minutes each way, window 14:00 – 16:00, exact (as 14). 2 trolleybuses. Through running with 14 before 14:00: see 14 (owner check). Passing check EACH WAY at Prštné: 12:46 – 13:39 and 16:42, 17:07.

- **16**, every 120, 2 vehicles, window 14:00-16:00, 20 entries
  - Zlín, Prštné, Náves → Zlín, Jižní Svahy, Středová: ok; slots 14:09 14:36 15:00 15:22 15:46, real 14:09 14:36 15:00 15:22 15:46; exact / within 3 / all 6 / 14 / 24; 19 min; typed 21 45 68 95 119
  - Zlín, Jižní Svahy, Středová → Zlín, Prštné, Náves: ok; slots 14:11 14:34 14:57 15:21 15:45, real 14:11 14:34 14:57 15:21 15:45; exact / within 3 / all 7 / 12 / 23; 16 min; typed 20 44 70 93 116

### Trolleybus 11 — Zlín,Lužkovice,Na Gruntech - Zlín,Sportovní hala

Trolleybus; read from the city export. Every trip passes Lužkovice, průmyslová zóna; part go on to Na Gruntech. In 14:00 – 16:00: Na Gruntech out 14:33, 15:09, 15:32, back 14:58, 15:31, 15:56; průmyslová zóna only out 14:09, 14:45, 15:47, back 14:35, 15:11, 16:11. No even pattern passes Step 4 for either; the Na Gruntech end is a branch (6 each way 13:00 – 19:00), the short trips run alongside it in the peak (4 in 15:00 – 18:00, one at 16:11). Two Simutrans lines on the real minutes: Na Gruntech every 120 (window 14:00 – 16:00), průmyslová zóna every 180 (its three rounds span 14:09 – 16:33), both exact, 2 + 2 trolleybuses. Passing check EACH WAY at Univerzitní park: 12:42, 13:03, 13:27 and 16:47 – 18:28 at other minutes.

- **11 Na Gruntech**, every 120, 2 vehicles, window 14:00-16:00, 37 entries
  - Zlín, Univerzitní park → Zlín, Lužkovice, Na Gruntech: ok; slots 14:33 15:09 15:32, real 14:33 15:09 15:32; exact / within 3 / all 4 / 6 / 17; 22 min; typed 8 31 92
  - Zlín, Lužkovice, Na Gruntech → Zlín, Sportovní hala: ok; slots 14:58 15:31 15:56, real 14:58 15:31 15:56; exact / within 3 / all 3 / 6 / 15; 26 min; typed 30 55 117
- **11 průmyslová zóna**, every 180, 2 vehicles, window 14:00-17:00, 32 entries
  - Zlín, Univerzitní park → Zlín, Lužkovice, průmyslová zóna-točna: ok; slots 14:09 14:45 15:47, real 14:09 14:45 15:47; exact / within 3 / all 3 / 3 / 9; 18 min; typed 68 104 166
  - Zlín, Lužkovice, průmyslová zóna-točna → Zlín, Sportovní hala: ok; slots 14:35 15:11 16:11, real 14:35 15:11 16:11; exact / within 3 / all 3 / 3 / 8; 22 min; typed 10 94 130

### Trolleybus 12 — Želechovice n.Dřev.,točna u školy - Zlín,Sportovní hala

Trolleybus; read from the city export. Univerzitní park – Želechovice, křižovatka about hourly at no repeating minute: 13:18, 14:21, 15:20, 16:32 out, 13:41, 14:43 (křižovatka 14:47), 15:47, 16:56 back; the trolleybus turns in 0 – 3 min. Hourly fails Step 4 (16:32 is 12 min off :20); every 240 with the four real minutes, window 13:00 – 17:00, exact; running time 22 min (the 13:18 and 14:21; later trips 24) and lay 0 back, so the real 1-minute turn after the 13:18 holds. Read at Želechovice, střed so the 14:21, which turns at Želechovice, točna u školy, counts (branch_check SLOT-BRANCH and path_check: the 14:21 ends one stop off the path; named on the card; točna u školy is on 90). 2 trolleybuses.

- **12**, every 240, 2 vehicles, window 13:00-17:00, 28 entries
  - Zlín, Univerzitní park → Želechovice nad Dřevnicí, křižovatka: ok; slots 13:18 14:21 15:20 16:32, real 13:18 14:21 15:20 16:32; exact / within 3 / all 5 / 5 / 10; 22 min; typed 17 80 139 211
  - Želechovice nad Dřevnicí, křižovatka → Zlín, Sportovní hala: ok; slots 13:41 14:47 15:47 16:56, real 13:41 14:47 15:47 16:56; exact / within 3 / all 4 / 4 / 10; 23 min; typed 40 106 166 235

### Trolleybus 2 — Zlín,Bartošova Čtvrť - Otrokovice,Štěrkoviště

Trolleybus; read from the city export. Bartošova Čtvrť – Otrokovice, železniční stanice every 12 from 13:45 to 15:45 (busiest two hours; 15:00 – 17:00 has 8 departures against 10), every 15 before and after, 20 from 17:05. Every 12 exact at Bartošova :09 / :21 / :33 / :45 / :57 and at Otrokovice :02 / :14 / … 9 trolleybuses. The 14:14 from Otrokovice is the shift trolleybus coming back from průmyslový areál (it left there 14:06). Shift trips to průmyslový areál: 5:57, 13:57, 21:53 from the railway station, back 6:07, 14:06, 22:00 — exactly eight hours apart, and průmyslový areál has no other afternoon trolleybus, so the railway station – průmyslový areál part is its own line every 480 (1 trolleybus); the segment railway station – Bartošova of the 14:06 is typed once, on the main line. Passing check EACH WAY at poliklinika: 13:08, 16:08, 16:15, 17:05, 18:05 are the 15-minute and 20-minute minutes outside the model hours; Malenovice 16:39 and Otrokovice 17:10 end at Baťova nemocnice (depot).

- **2**, every 12, 9 vehicles, window 14:00-16:00, 59 entries
  - Zlín, Bartošova Čtvrť → Otrokovice, železniční stanice: ok; slots 14:09 14:21 14:33 14:45 14:57 15:09 15:21 15:33 15:45 15:57, real 14:09 14:21 14:33 14:45 14:57 15:09 15:21 15:33 15:45; exact / within 3 / all 24 / 38 / 59; 42 min; typed 8
  - Otrokovice, železniční stanice → Zlín, Bartošova Čtvrť: ok; slots 14:02 14:14 14:26 14:38 14:50 15:02 15:14 15:26 15:38 15:50, real 14:02 14:14 14:26 14:38 14:50 15:02 15:14 15:26 15:38 15:53; exact / within 3 / all 20 / 44 / 59; 45 min; typed 1
- **2 průmyslový areál**, every 480, 1 vehicle, window 13:00-15:00, 8 entries
  - Otrokovice, železniční stanice → Otrokovice, průmyslový areál: ok; slots 13:57, real 13:57; exact / within 3 / all 2 / 2 / 3; 8 min; typed 296
  - Otrokovice, průmyslový areál → Otrokovice, železniční stanice: ok; slots 14:06, real 14:06; exact / within 3 / all 1 / 2 / 3; 8 min; typed 305

### Trolleybus 6 — Zlín,Jižní Svahy,Kocanda - Otrokovice,žel.st.

Trolleybus; read from the city export. Valachův žleb – Otrokovice, železniční stanice – Kocanda every 12 from 13:44 to 15:45, every 15 before and after, 20 from 16:39. Every 12: Valachův žleb :07 (15:06 … 1 min early), Otrokovice :08; window 14:00 – 16:00, 19 of 20 slots within 3 min; the 15:56 from Otrokovice has no trolleybus (16:00 is 4 min later), named on the card. 8 trolleybuses. No pair with 2 or 155 at Otrokovice: 0 – 2 min continuations happen a few times (155 → 6 14:07, 6 → 155 15:30) at no regular minute. Passing check EACH WAY at Česká: 13:00 – 13:26 and 16:00 – 18:39 are the 15 / 20-minute minutes.

- **6**, every 12, 8 vehicles, window 14:00-16:00, 55 entries
  - Zlín, Valachův žleb → Otrokovice, železniční stanice: ok; slots 14:07 14:19 14:31 14:43 14:55 15:07 15:19 15:31 15:43 15:55, real 14:07 14:19 14:31 14:43 14:55 15:06 15:18 15:30 15:42 15:54; exact / within 3 / all 14 / 32 / 57; 38 min; typed 6
  - Otrokovice, železniční stanice → Zlín, Jižní Svahy, Kocanda: ok; slots 14:08 14:20 14:32 14:44 14:56 15:08 15:20 15:32 15:44 15:56(-), real 14:08 14:20 14:32 14:44 14:56 15:08 15:20 15:32 15:45; exact / within 3 / all 13 / 40 / 58; 40 min; typed 7

### Trolleybus 155 — Otrokovice,žel.st. - Otrokovice,Štěrkoviště

Trolleybus; read from the city export. Railway station – Štěrkoviště about every 20 at no repeating minute; it mostly turns on its own (out 13:47 → in 14:02 → out 14:07 …). Window 13:40 – 15:40 (6 each way; 14:00 – 16:00 has 5 out against 7 back, because the 156 trolleybus comes back at 15:58), every 120 with the six real minutes each way, exact. 3 trolleybuses. Passing check EACH WAY at the railway station: 13:00 – 13:23 and 15:50 – 18:42 at other minutes.

- **155**, every 120, 3 vehicles, window 13:40-15:40, 19 entries
  - Otrokovice, železniční stanice → Otrokovice, Štěrkoviště: ok; slots 13:47 14:05 14:25 14:47 15:02 15:32, real 13:47 14:05 14:25 14:47 15:02 15:32; exact / within 3 / all 13 / 25 / 44; 15 min; typed 1 31 46 64 84 106
  - Otrokovice, Štěrkoviště → Otrokovice, železniční stanice: ok; slots 13:45 14:07 14:21 14:42 15:05 15:19, real 13:45 14:07 14:21 14:42 15:05 15:19; exact / within 3 / all 10 / 22 / 40; 13 min; typed 4 18 44 66 80 101

### Bus 70 — Zlín,Podvesná XVII - Otrokovice,Štěrkoviště

Bus. Podvesná XVII :47 → railway station, on as 55 in the same minute to Štěrkoviště (7 of 7 afternoon, 0 min), back from Štěrkoviště :34 (2 min) to Baťova nemocnice, vozovna. Every 60, window 15:30 – 17:30, exact; 2 buses. Step 4 FEWER from Štěrkoviště: the 16:54 and 17:04 are 55 buses (in 16:52, 17:02 as 55) going to the depot after 55 stops: buses going home, off the pattern. Passing check ONE WAY at Školní: those and the other depot runs (13:41 – 18:39 to vozovna) and shift trips (12:48 průmyslový areál, 14:08 by teplárna).

- **70 + 55**, every 60, 2 vehicles, window 15:30-17:30, 50 entries
  - Zlín, Podvesná XVII → Otrokovice, železniční stanice: ok; slots 15:47 16:47, real 15:47 16:47; exact / within 3 / all 5 / 12 / 13; 30 min; typed 46
  - Otrokovice, železniční stanice → Otrokovice, Štěrkoviště: not timed (15 min); the bus runs on as 55
  - Otrokovice, Štěrkoviště → Zlín, Baťova nemocnice, vozovna: FEWER; slots 15:34 16:34, real 15:34 16:34 16:54 17:04; exact / within 3 / all 9 / 9 / 12; 44 min; typed 33

### Bus 55 — Otrokovice,Kvítkovice,hřbitov - Otrokovice,žel.st. - Otrokovice,Štěrkoviště

Bus. Railway station – Štěrkoviště, about every 10 – 15 min at no repeating minute, ending at 16:30. Its trips belong to several vehicles: 70 runs on as 55 (13:14, 14:17, 15:17, 16:17, 17:17, 0 min: on 70 + 55); the Kvítkovice buses come back as 55 (13:34, 14:48 from Kvítkovice, or as 93 to the railway station and on as 55 at 14:32, 15:25, 0 min). Own trips 13:10 – 15:10: out 13:22, 13:35, 13:53, 13:59, 14:11, 15:09, back 13:15, 13:30, 13:38, 13:52, 14:15, 14:50: every 120 with these six each way, exact; Step 4 FEWER from the railway station because the other vehicles' trips are in the window (typed on 70 + 55 and 93 + 56 + 55), judged by hand. 3 buses. Kvítkovice: buses go out from Štěrkoviště as 93 (13:08, 14:26) or 56 (14:00, 14:58) and come back at once (0 – 4 min), as 55 straight or as 93 to the railway station and on as 55: switching, its own Simutrans line 93 + 56 + 55 every 180 (out 13:08, 14:00, 14:26, 14:58; back 13:34, 14:21, 14:48, 15:17), exact, 2 buses; the evening 56s (17:14, 17:54, 18:39, back 17:32, 18:17) run the same round off the pattern. path_check: the 14:21 and 15:17 go back by Trávníky, škola and Havlíčkova (on the way out of this line and on 55), named on the card. Passing check EACH WAY at the railway station: the trips named here and the afternoon after 15:10.

- **55**, every 120, 3 vehicles, window 13:10-15:10, 19 entries
  - Otrokovice, železniční stanice → Otrokovice, Štěrkoviště: FEWER; slots 13:22 13:35 13:53 13:59 14:11 15:09, real 13:14 13:22 13:35 13:41 13:53 13:59 14:11 14:17 14:32 14:55 15:09; exact / within 3 / all 7 / 14 / 44; 15 min; typed 8 21 34 52 58 70
  - Otrokovice, Štěrkoviště → Otrokovice, železniční stanice: ok; slots 13:15 13:30 13:38 13:52 14:15 14:50, real 13:15 13:30 13:38 13:52 14:15 14:50; exact / within 3 / all 7 / 13 / 23; 12 min; typed 14 29 37 51 74 109
- **93 + 56 + 55 Kvítkovice**, every 180, 2 vehicles, window 13:00-16:00, 26 entries
  - Otrokovice, Štěrkoviště → Otrokovice, Kvítkovice, náves: ok; slots 13:08 14:00 14:26 14:58, real 13:08 14:00 14:26 14:58; exact / within 3 / all 4 / 4 / 11; 19 min; typed 7 59 85 117
  - Otrokovice, Kvítkovice, náves → Otrokovice, železniční stanice: ok; slots 13:34 14:21 14:48 15:17, real 13:34 14:21 14:48 15:17; exact / within 3 / all 5 / 5 / 10; 8 min; typed 33 80 107 136
  - Otrokovice, železniční stanice → Otrokovice, Štěrkoviště: not timed (15 min); on as 55

### Bus 93 — Otrokovice,Kvítkovice,náves - Otrokovice,Trávníky,škola - Otrokovice,Štěrkoviště

Bus. On the card of 55 (93 + 56 + 55 Kvítkovice): 93 13:08, 14:26 out; 14:21, 15:17 back by Trávníky, škola to the railway station and on as 55.


### Bus 56 — Otrokovice,Kvítkovice,hřbitov - Otrokovice,žel.st. - Otrokovice,Baťov,Senior - Otrokovice,Štěrkoviště

Bus. Single trips: Štěrkoviště → Kvítkovice 14:00, 14:58 and the evening ones (on 93 + 56 + 55), and railway station → Baťov, Senior → Moravní → Štěrkoviště at 14:39; the same run at 15:39 is published as trolleybus 156. Senior and Moravní have no other service: own line at the interval the trips have, every 60 at :39 (14:39 and 15:39, both real, read on 56 and 156). The real vehicles go on from Štěrkoviště at once, the 14:39 as 56 to Kvítkovice at 14:58 (typed on 93 + 56 + 55), the 15:39 as 155 at 15:58; so here the vehicle goes back to the railway station without passengers. 1 bus. Passing check ONE WAY at the railway station: the Kvítkovice trips.

- **56 Baťov**, every 60, 1 vehicle, window 14:00-16:00, 14 entries
  - Otrokovice, železniční stanice → Otrokovice, Štěrkoviště: ok; slots 14:39 15:39, real 14:39 15:39; exact / within 3 / all 2 / 2 / 6; 19 min; typed 38
  - Otrokovice, Štěrkoviště → Otrokovice, železniční stanice: not timed (13 min); empty, no stops on the way

### Bus 31 — Zlín,Jaroslavice,točna - Zlín,Antonínova

Bus. Jaroslavice :09 / :39 all afternoon; poliklinika :23 / :53 until 14:53, :19 / :49 from 15:19 to 16:49. Window 15:00 – 17:00 (within one trip of the busiest hours): every 30 at poliklinika :19 and Jaroslavice :09, 8 of 8 exact. 2 buses. Passing check ONE WAY at Školní: Podvesná XVII 13:05, 13:30 (out of the depot, on as 34), poliklinika 13:23, 13:53, 17:23, 17:55.

- **31**, every 30, 2 vehicles, window 15:00-17:00, 23 entries
  - Zlín, poliklinika → Zlín, Jaroslavice, točna: ok; slots 15:19 15:49 16:19 16:49, real 15:19 15:49 16:19 16:49; exact / within 3 / all 4 / 8 / 32; 18 min; typed 18
  - Zlín, Jaroslavice, točna → Zlín, Antonínova: ok; slots 15:09 15:39 16:09 16:39, real 15:09 15:39 16:09 16:39; exact / within 3 / all 13 / 20 / 29; 19 min; typed 8

### Bus 32 — Zlín,U Majáku,točna - Zlín,Kudlov,točna - Zlín,Antonínova

Bus. U Majáku every 40 both ways (poliklinika 13:48, 14:28, 15:08, 15:47; U Majáku 13:28, 14:08, 14:48, 15:28), exact in 14:00 – 16:00 (15:47 1 min). Kudlov only in between: out 14:08, 14:39, 15:27, back 14:35, 15:15, 15:56: every 120 on the real minutes (peak short workings, alongside U Majáku, 7 in 15:00 – 18:00). Two lines, 3 + 2 buses. The 14:39 to Kudlov runs the long road by náměstí Míru and Památník Tomáše Bati (path_check); the line takes the short road of the 14:08 and 15:27; named on the card. Památník Tomáše Bati: 13:19, 14:39, 16:36, one way only: coverage exception. Passing check ONE WAY at náměstí Míru: those three trips.

- **32 U Majáku**, every 40, 3 vehicles, window 14:00-16:00, 23 entries
  - Zlín, poliklinika → Zlín, U Majáku, točna: ok; slots 14:28 15:08 15:48, real 14:28 15:08 15:47; exact / within 3 / all 3 / 11 / 18; 21 min; typed 7
  - Zlín, U Majáku, točna → Zlín, Antonínova: ok; slots 14:08 14:48 15:28, real 14:08 14:48 15:28; exact / within 3 / all 4 / 13 / 20; 23 min; typed 27
- **32 Kudlov**, every 120, 2 vehicles, window 14:00-16:00, 16 entries
  - Zlín, poliklinika → Zlín, Kudlov, točna: ok; slots 14:08 14:39 15:27, real 14:08 14:39 15:27; exact / within 3 / all 3 / 3 / 15; 15 min; typed 26 67 98
  - Zlín, Kudlov, točna → Zlín, Antonínova: ok; slots 14:35 15:15 15:56, real 14:35 15:15 15:56; exact / within 3 / all 5 / 6 / 16; 16 min; typed 14 55 94

### Bus 33 — Zlín,Zlínské Paseky,točna - Zlín,Bartošova Čtvrť,zdrav.škola

Bus. Zlínské Paseky :11 / :26 / :41 / :56 and zdravotní škola :04 / :19 / :34 / :49 every 15 from 12:56 to 16:56 (zdravotní škola a minute early after 15:00, 16:53 instead of 16:49), then every 20. Every 15, window 15:00 – 17:00, 15 of 16 within 1 min (16:49: 16:53). At Zlínské Paseky the bus turns in 0 – 1 min, so that leg has lay 0 (the fork's automatic Leave up to). 4 buses. Passing check EACH WAY at Čepkov: the 20-minute minutes from 16:53.

- **33**, every 15, 4 vehicles, window 15:00-17:00, 33 entries
  - Zlín, Zlínské Paseky, točna → Zlín, Bartošova Čtvrť, zdravotní škola: ok; slots 15:11 15:26 15:41 15:56 16:11 16:26 16:41 16:56, real 15:11 15:26 15:41 15:56 16:11 16:26 16:41 16:56; exact / within 3 / all 23 / 25 / 45; 26 min; typed 10
  - Zlín, Bartošova Čtvrť, zdravotní škola → Zlín, Zlínské Paseky, točna: ok; slots 15:04 15:19 15:34 15:49 16:04 16:19 16:34 16:49(-), real 15:04 15:18 15:33 15:48 16:03 16:18 16:33 16:53; exact / within 3 / all 13 / 28 / 46; 22 min; typed 3

### Bus 34 — Zlín,Antonínova- Zlín,Lešná,zoo - Zlín,Antonínova

Bus. The zoo loop poliklinika – Školní – Vršava – Kostelec – Lešná zoo – Štípa – Vršava – náměstí Míru (– Antonínova), 45 – 50 min, every 30: Školní 13:15, 13:40 and poliklinika 14:06, 14:36, 15:06, 15:34, 16:04, 16:40; until 15:06 it ends at Antonínova, from 15:34 at náměstí Míru and the bus runs on to the depot as 35. Busiest hours by the rule 15:00 – 17:00 (4 trips, as every 2 hours of 13:00 – 17:00): every 30 fails there (16:40 is 4 min off), so every 120 with the four real minutes, read at Školní and timed at poliklinika 4 min earlier, ending at náměstí Míru, exact. A line of its own with a regular afternoon, not a variant; 2 buses. Passing check ONE WAY at Antonínova: the earlier loops' last stops after náměstí Míru (náměstí Práce, Antonínova are on 31, 32, 35).

- **34**, every 120, 2 vehicles, window 15:00-17:00, 27 entries
  - Zlín, poliklinika → Zlín, náměstí Míru: ok; slots 15:06 15:34 16:04 16:40, real 15:06 15:35 16:05 16:41; exact / within 3 / all 1 / 7 / 10; 45 min; typed 5 33 63 99

### Bus 35 — Zlín,Antonínova - Zlín,Velíková,točna

Bus. 36 (out) and 35 (back) are one route: same licence name (Antonínova – Velíková), 36 has no afternoon trip back and 35 none out; 36 arrives Velíková 14:22, 14:52, 15:22, 15:51, 16:21 and 35 leaves 14:36, 15:05, 15:35, 16:05, 16:35 (13 – 14 min). Every 30 out at Školní :20 / :50 (poliklinika trips +4), back :06 / :36; window 14:00 – 16:00, all within 1 min. 3 buses. 46 runs Velíková in the hours 36 / 35 do not (card of 46).

- **36 + 35**, every 30, 3 vehicles, window 14:00-16:00, 41 entries
  - Zlín, poliklinika → Zlín, Velíková, točna: ok; slots 14:16 14:46 15:16 15:46, real 14:16 14:46 15:15 15:45; exact / within 3 / all 4 / 7 / 8; 36 min; typed 15
  - Zlín, Velíková, točna → Zlín, Antonínova: ok; slots 14:06 14:36 15:06 15:36, real 14:06 14:36 15:05 15:35; exact / within 3 / all 6 / 9 / 10; 32 min; typed 5

### Bus 36 — Zlín,Antonínova - Zlín,Velíková,točna

Bus. On the card of 35 (the way out).


### Bus 46 — Zlín,Velíková,točna - Zlín,Velíková,točna

Bus. Velíková loop every 30 at 8:40 – 13:36 and 17:10 – 22:03, the hours 36 / 35 do not run. In 13:00 – 19:00: 13:06, 13:36, 17:10, 17:40, 18:30; every stop is on 4 (Štípa, Zámecká, U Kapličky) or 36 + 35: listed (Step 8).


### Bus 38 — Zlín,Příluky,Za Kapličkou - Zlín,J.A.Bati - Zlín,Příluky,Za Kapličkou

Bus. Příluky, Za Kapličkou :18 / :48 to Baťova nemocnice, vozovna and Podvesná XVI :10 / :40 round the centre to Příluky, every 30 until 17:18; window 15:00 – 17:00, exact. Vozovna / Podvesná XVI is the loop at the depot. 3 buses.

- **38**, every 30, 3 vehicles, window 15:00-17:00, 42 entries
  - Zlín, Příluky, Za Kapličkou → Zlín, Baťova nemocnice, vozovna: ok; slots 15:18 15:48 16:18 16:48, real 15:18 15:48 16:18 16:48; exact / within 3 / all 24 / 24 / 26; 35 min; typed 17
  - Zlín, Podvesná XVI → Zlín, Příluky, Za Kapličkou: ok; slots 15:10 15:40 16:10 16:40, real 15:10 15:40 16:10 16:40; exact / within 3 / all 23 / 23 / 26; 36 min; typed 9

### Bus 52 — Zlín,Malenovice,točna - Zlín,Chlum

Bus. 51, 52, 53 are one pool of two buses, changing number in the same minute: 52 → 51 at Malenovice, točna (8 of 8, 1 min), 51 → 52 at Malenovice, křižovatka (6 of 6, 0 min; also in the national interline list), 51 → 53 at škola (4 of 4, 0 min), 53 → 52 at točna (0 min). Two rounds of 80 minutes: Centro 14:35 → křižovatka → Chlum 14:57 → točna 15:10 → Centro, and Centro 14:58 → škola → Salaš → točna → Chlum 15:37 → točna 15:50 → Centro; Chlum every 40 between them. Two Simutrans lines every 80, all window slots exact, 1 + 1 bus. After 16:00 the 51 rounds go by sklady (16:30, 17:10, 17:55) and 52 runs to 18:27: off the pattern. Passing check ONE WAY at křižovatka on 52 and EACH WAY on 51 / 53: the untimed through legs and the post-16:00 sklady rounds.

- **51 + 52**, every 80, 1 vehicle, window 14:00-16:00, 33 entries
  - Zlín, Malenovice, Centro → Zlín, Malenovice, křižovatka: ok; slots 14:35 15:55, real 14:35 15:55; exact / within 3 / all 2 / 2 / 6; 11 min; typed 14
  - Zlín, Malenovice, křižovatka → Zlín, Chlum: not timed (10 min)
  - Zlín, Chlum → Zlín, Malenovice, točna: ok; slots 14:57, real 14:57; exact / within 3 / all 4 / 4 / 7; 12 min; typed 36
  - Zlín, Malenovice, točna → Zlín, Malenovice, Centro: ok; slots 15:10, real 15:10; exact / within 3 / all 3 / 3 / 5; 14 min; typed 49
- **51 + 53 + 52**, every 80, 1 vehicle, window 14:00-16:00, 42 entries
  - Zlín, Malenovice, Centro → Zlín, Malenovice, škola: ok; slots 14:58, real 14:58; exact / within 3 / all 2 / 2 / 3; 10 min; typed 37
  - Zlín, Malenovice, škola → Zlín, Salaš, točna: not timed (8 min)
  - Zlín, Salaš, točna → Zlín, Malenovice, točna: not timed (8 min); the bus runs on as 52
  - Zlín, Malenovice, točna → Zlín, Chlum: not timed (12 min)
  - Zlín, Chlum → Zlín, Malenovice, točna: ok; slots 14:17 15:37, real 14:17 15:37; exact / within 3 / all 5 / 5 / 5; 12 min; typed 76
  - Zlín, Malenovice, točna → Zlín, Malenovice, Centro: ok; slots 14:30 15:50, real 14:30 15:50; exact / within 3 / all 4 / 4 / 5; 14 min; typed 9

### Bus 51 — Zlín,Malenovice,Centro - Zlín,Malenovice,křiž.

Bus. On the card of 52.


### Bus 53 — Zlín,Malenovice,točna - Zlín,Salaš,točna

Bus. On the card of 52.


### Bus 90 — Želechovice n.Dřev.,točna u školy - Zlín,Sportovní hala

Bus. Univerzitní park – Lužkovice – Želechovice, točna u školy: 12:33, 13:45, 16:02 out, 13:04, 14:15, 16:34 back. No interval up to 240 holds them; every 480 with the three real minutes each way (window 12:00 – 17:00), exact; točna u školy has no other line. 2 buses.

- **90**, every 480, 2 vehicles, window 12:00-17:00, 42 entries
  - Zlín, Univerzitní park → Želechovice nad Dřevnicí, točna u školy: ok; slots 12:33 13:45 16:02, real 12:33 13:45 16:02; exact / within 3 / all 3 / 3 / 4; 30 min; typed 212 284 421
  - Želechovice nad Dřevnicí, točna u školy → Zlín, Sportovní hala: ok; slots 13:04 14:15 16:34, real 13:04 14:15 16:34; exact / within 3 / all 3 / 3 / 4; 30 min; typed 243 314 453

### Bus 91 — Zlín,Příluky,Za Kapličkou - Zlín,Dřevnická,škola

Bus. 13:46 Dřevnická, škola → Příluky, hřiště and depot runs Příluky → vozovna 18:58, 19:48; every stop on 31, 38, 11, 12, 2. Not modelled.


### Bus 92 — Zlín,Podhoří,škola - Zlín,Prštné,Náves - Zlín,Louky,točna

Bus. School line (8 trips, 7:15 – 15:20, school days): 13:15, 14:05, 15:20 Podhoří, škola → Louky; 13:36, 14:36 Louky → křižovatka (on to the depot as 70). Not modelled (school-only lines are left out); Podhoří, škola is a coverage exception. Passing check ONE WAY at Prštné: these trips.


### Trolleybus 99 — Zlín,Jižní Svahy,Kocanda - Zlín,Baťova nem. - Otrokovice,Štěrkoviště

Trolleybus. 52 trips, none in 13:00 – 19:00 (night and early-morning runs). Not modelled.


### Trolleybus 156 — Otrokovice,žel.st. - Otrokovice,Baťov,Senior - Otrokovice,Štěrkoviště

Trolleybus. One trip, railway station 15:39 by Baťov, Senior to Štěrkoviště, going on as 155 at 15:58: the 15:39 of 56 Baťov.


### Bus 57 — Otrokovice,žel.st. - Bělov,točna

Bus. Two trips 22:06 / 22:22 to Bělov; nothing in 13:00 – 19:00. Not modelled.


### Not modelled

- 046: Every 30 minutes before 13:40 and after 17:00, when 36 and 35 do not run; every stop is on 4 or 36 + 35.
- 057: Two late-evening trips to Bělov.
- 091: Two afternoon trips and depot runs; every stop is on 31, 38, 11, 12 or 2.
- 092: School line (Podhoří, škola – Louky, three afternoon trips).
- 099: No trip between 13:00 and 19:00 (early morning and evening).

## Found in the data

- Six licences have two versions valid 13 Dec 2026 – 30 Jun 2027, both exported on 9 Dec, both every workday: 825035 (14733 / 6182), 825036 (11771 / 6557), 825046 (2282 / 3453), 826055 (596 / 7262), 826056 (12153 / 12196), 826093 (12221 / 13231). They are the same service with other trip numbers and a few trips moved between 55, 56 and 93. The first of each pair is read (the shared version rule's own pick, made explicit in `config.jdf.prefer_inner`): in the second set 56 also publishes the railway station 15:39 by Baťov, Senior that the single-version trolleybus licence 825156 publishes (a double trip), and 93 runs on as 55 in the same minute twice against five times in the first. The plan (cr-plan dry run) took the second set by the zip name, so four trip counts differ from `scope.json`. For 825035, 825036 and 825046 nothing tells the two apart (one early trip each; 46 at 17:49 or 17:40). Cards that depend on it: 55, 56, 93, 35, 36, 46. To check against DSZO's own timetable.
- The export cuts DSZO runs into pieces with other numbers that leave in the same minute (see the table above); `trips.json` keeps them as published.
- 825047 (Štípa loop) runs on Saturdays only (one trip); it is not in the scope.
- 156 (trolleybus) and 56 (bus) both publish the railway station 15:39 by Baťov, Senior to Štěrkoviště.
- No terminus alias: the loop termini with two stop names keep both stops.
- In the game: `data/built.json` has no Zlín sheet, and the save's road-line export of 2 Dec 2026 (`praha-bus/data/raw/game/2026-12-02/lines.json`) has no Zlín or Otrokovice stop, so every line here is new (not built).

## Not checked

- Vehicles: there is no vehicle source yet; whether trolleybuses or buses run 92 (it continues 5 at Podhoří, škola) and the 9 Slunečná round is worth a look on the live map.
- Guaranteed connections, timed hubs, stands.
- The sheet page: 04_roster and 06_render were not run.

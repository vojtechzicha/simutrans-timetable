# Method check, Zlín · Otrokovice (city page), 22 Dec 2026

The record of the design in `authoring/set_lines.py`. It replaces `method-check-2026-12-12.md`. Timetable: CIS JŘ exports of 9 Dec 2026, versions valid from 13 Dec 2026, trips of Tue 15 Dec 2026; every trip runs Mon–Fri. Changed after the independent review (last section).
City rules (`kb/rules/city-fleet-sheets.md`): each line at its own busiest two hours of 13:00–18:00, every terminus a loop (typed = real − 61, mod the interval), depot and school runs listed.

## Totals

| | 12 Dec draft | now |
|---|---|---|
| Simutrans lines | 31 | 29 |
| Rows with a timetable | 61 | 58 |
| Typed offsets (Offset + Also at) | 159 | 72 |
| Vehicles | 90 (59 + 31) | 78 (52 trolleybuses + 26 buses) |
| Lines every 480 | 2 | 2 |

The real DSZO has up to 45 trolleybuses and 24 buses moving at once in the afternoon (15:48 and 15:20); with their waits about 51 and 27. Different vehicles recorded on the afternoons of 17, 18, 21 and 22 Dec: 75, 72, 75 and 75 (`registers/ZLK/2026-12-22/dszo_records.tsv`).

## What decided the design: the timetable is one 12-minute pattern

Read stop by stop over all 38 licences (not line by line), the afternoon of 14:00–16:00 is regular, also for the lines that look irregular alone:

- Čepkov → Slunečná: 6, 9, 7 and 14 or 16 one after another, a trolleybus every 3 minutes. 7, 6 and 9 every 12; 14 and 16 every 24 each, in turn. So 14 and 16 are typed every 24, not as lists of minutes.
- Univerzitní park → Příluky: 1, 11, 12 and 90 together every 12 minutes (13:33 11, 13:45 90, 13:57 1, 14:09 11, 14:21 12, 14:33 11, 14:45 11, 14:57 1 …), the same way back. Five slots an hour: 1 at :57, 12 at :21, 11 Na Gruntech at :09 and :33, 11 průmyslová zóna at :45.
- Školní → Vršava: 4, 34 and 36 every 10 minutes in turn, the same way back.
- Hradská → Kudlov: 32 every 20 minutes, in turn to U Majáku and to Kudlov only.
- Lesní Čtvrť: 3 and 15 every 15 minutes in turn, with a few 13s between.
- Otrokovice railway station → Štěrkoviště: 55, 155, 56, 156, 70 (printed 55) and the Kvítkovice buses together every 7 to 8 minutes, 8 an hour each way.
- Centre – Otrokovice: 2 and 6 every 6 minutes in turn.

The typed offsets keep all of these. Mean wait of a passenger who comes at any minute 14:00–16:00, real / typed: Čepkov → Slunečná 1.7 / 1.9 min, Slunečná → Čepkov 1.6 / 1.7, Univerzitní park → Příluky 6.1 / 5.8, Pančava → centre 5.9 / 5.7,
Školní → Vršava 4.9 / 5.0, Burešov → centre 4.8 / 4.9, Prštné → Malenovice 2.6 / 2.5, back 2.5 / 2.4, Dlouhá → Kúty 2.8 / 2.8, back 3.0 / 3.0, Otrokovice railway station → náměstí 3.6 / 3.5, back 3.6 / 4.1, Hradská → Kudlov 9.4 / 9.3,
Podhoří → centre 7.4 / 7.6, Lesní Čtvrť → centre 5.9 / 6.3, back 6.5 / 6.6.

## Every row

| Simutrans line | Every | Entry → end | Real minutes of the slots | Typed (Offset, Also at) | Buses | Busiest two hours: real / typed | 12:00–20:00: real / typed |
|---|---|---|---|---|---|---|---|
| 7 + 8 | 12 | Univerzitní park → Jižní Svahy, Kocanda | :08 :20 :32 :44 :56 | 7 | 7 | 10 / 10 (14:00–16:00) | 29 / 40 |
|  |  | Valachův žleb → Sportovní hala | :01 :13 :25 :37 :49 | 0 |  | 10 / 10 (14:00–16:00) | 30 / 40 |
| 10 + 9 | 72 | poliklinika → Jižní Svahy, Středová | 14:16 14:30 14:42 15:04 14:04 | 3, 17, 29, 51, 63 | 4 | 8 / 9 (14:00–16:00) | 29 / 33 |
|  |  | Jižní Svahy, Středová → Antonínova | 14:15 14:39 14:51 15:03 14:03 | 2, 26, 38, 50, 62 |  | 8 / 8 (14:00–16:00) | 28 / 33 |
| 9 Baťova nemocnice | 72 | Jižní Svahy, Středová → Jižní Svahy, Středová | 14:27 | 14 | 1 | 2 / 2 (14:00–16:00) | 8 / 7 |
| 10 | 18 | Malenovice, Centro → Malenovice, Centro | 14:05 | 10 | 3 | 6 / 7 (14:00–16:00) | 10 / 26 |
| 4 + 5 | 30 | Podhoří, točna → Podhoří, točna | :16 :46 | 15 | 4 | 4 / 4 (15:00–17:00) | 16 / 16 |
|  |  | Podhoří, točna → Podhoří, točna | :06 :36 | 5 |  | 4 / 4 (15:00–17:00) | 9 / 16 |
| 3 | 30 | Louky, točna → Lesní Čtvrť | :27 :57 | 26 | 2 | 4 / 4 (15:00–17:00) | 12 / 16 |
|  |  | Lesní Čtvrť → Louky, točna | :02 :32 | 1 |  | 4 / 4 (15:00–17:00) | 12 / 16 |
| 15 | 30 | Lesní Čtvrť → Mladcová, Bartošův dům | :17 :47 | 16 | 2 | 4 / 4 (15:00–17:00) | 14 / 16 |
|  |  | Mladcová, Bartošův dům → Lesní Čtvrť | :16 :46 | 15 |  | 4 / 4 (15:00–17:00) | 14 / 16 |
| 13 | 60 | poliklinika → Lesní Čtvrť | :47 | 46 | 1 | 3 / 2 (13:30–15:30) | 3 / 8 |
|  |  | Lesní Čtvrť → Antonínova | :10 | 9 |  | 3 / 2 (13:30–15:30) | 4 / 8 |
| 14 | 24 | Jižní Svahy, Středová → Filmové Ateliéry, točna | 14:21 | 8 | 2 | 5 / 5 (14:00–16:00) | 16 / 20 |
|  |  | Filmové Ateliéry, točna → Jižní Svahy, Středová | 14:18 | 5 |  | 5 / 5 (14:00–16:00) | 17 / 20 |
| 16 | 24 | Prštné, Náves → Jižní Svahy, Středová | 14:10 | 21 | 2 | 5 / 5 (14:00–16:00) | 11 / 20 |
|  |  | Jižní Svahy, Středová → Prštné, Náves | 14:09 | 20 |  | 5 / 5 (14:00–16:00) | 10 / 20 |
| 1 | 60 | Univerzitní park → Příluky, nová zastávka | :57 | 56 | 1 | 1 / 2 (14:00–16:00) | 10 / 8 |
|  |  | Příluky, točna → Sportovní hala | :28 | 27 |  | 2 / 2 (14:00–16:00) | 10 / 8 |
| 11 Na Gruntech | 60 | Univerzitní park → Lužkovice, Na Gruntech | :09 :33 | 8, 32 | 2 | 3 / 4 (14:00–16:00) | 7 / 16 |
|  |  | Lužkovice, Na Gruntech → Sportovní hala | :32 :57 | 31, 56 |  | 3 / 4 (14:00–16:00) | 7 / 16 |
| 11 průmyslová zóna | 60 | Univerzitní park → Lužkovice, průmyslová zóna-točna | :45 | 44 | 1 | 3 / 2 (14:00–16:00) | 6 / 8 |
|  |  | Lužkovice, průmyslová zóna-točna → Sportovní hala | :11 | 10 |  | 2 / 2 (14:00–16:00) | 5 / 8 |
| 12 | 60 | Univerzitní park → Želechovice nad Dřevnicí, křižovatka | :21 | 20 | 1 | 4 / 4 (13:00–17:00) | 5 / 8 |
|  |  | Želechovice nad Dřevnicí, křižovatka → Sportovní hala | :47 | 46 |  | 4 / 4 (13:00–17:00) | 6 / 8 |
| 2 + 6 | 12 | Bartošova Čtvrť → Otr. žel. st. | :09 :21 :33 :45 :57 | 8 | 16 | 9 / 10 (14:00–16:00) | 31 / 40 |
|  |  | Otr. žel. st. → Jižní Svahy, Kocanda | :08 :20 :32 :44 :56 | 7 |  | 9 / 10 (14:00–16:00) | 32 / 40 |
|  |  | Valachův žleb → Otr. žel. st. | :07 :19 :31 :43 :55 | 6 |  | 10 / 10 (14:00–16:00) | 30 / 40 |
|  |  | Otr. žel. st. → Bartošova Čtvrť | :02 :14 :26 :38 :50 | 1 |  | 10 / 10 (14:00–16:00) | 29 / 40 |
| 2 průmyslový areál | 480 | Otr. žel. st. → Otr. průmyslový areál | 13:57 | 296 | 1 | 1 / 1 (13:00–15:00) | 1 / 1 |
|  |  | Otr. průmyslový areál → Otr. žel. st. | 14:06 | 305 |  | 1 / 1 (13:00–15:00) | 1 / 1 |
| 155 | 20 | Otr. žel. st. → Otr. Štěrkoviště | :05 :25 :45 | 4 | 2 | 6 / 6 (13:40–15:40) | 19 / 24 |
|  |  | Otr. Štěrkoviště → Otr. žel. st. | :02 :22 :42 | 1 |  | 6 / 6 (13:40–15:40) | 22 / 24 |
| 55 | 20 | Otr. žel. st. → Otr. Štěrkoviště | :12 :32 :52 | 11 | 2 | 7 / 6 (14:00–16:00) | 22 / 24 |
|  |  | Otr. Štěrkoviště → Otr. žel. st. | :10 :30 :50 | 9 |  | 5 / 6 (14:00–16:00) | 14 / 24 |
| 70 | 60 | Podvesná XVII → Otr. Štěrkoviště | :47 | 46 | 2 | 2 / 2 (15:00–17:00) | 7 / 8 |
|  |  | Otr. Štěrkoviště → Baťova nemocnice, vozovna | :34 | 33 |  | 3 / 2 (15:00–17:00) | 8 / 8 |
| 56 + 93 | 30 | Otr. žel. st. → Otr. Kvítkovice, náves | :09 :39 | 8 | 2 | 1 / 4 (13:30–15:30) | 2 / 16 |
|  |  | Otr. Kvítkovice, náves → Otr. žel. st. | :21 :51 | 20 |  | 4 / 4 (13:30–15:30) | 6 / 16 |
| 31 | 30 | poliklinika → Jaroslavice, točna | :19 :49 | 18 | 2 | 4 / 4 (15:00–17:00) | 15 / 16 |
|  |  | Jaroslavice, točna → Antonínova | :10 :40 | 9 |  | 4 / 4 (15:00–17:00) | 15 / 16 |
| 32 | 40 | poliklinika → Antonínova | 14:28 | 7 | 3 | 3 / 3 (14:00–16:00) | 9 / 12 |
|  |  | poliklinika → Kudlov, točna | 14:39 | 18 |  | 3 / 3 (14:00–16:00) | 8 / 12 |
|  |  | Kudlov, točna → Antonínova | 14:35 | 14 |  | 3 / 3 (14:00–16:00) | 8 / 12 |
| 33 | 15 | Zlínské Paseky, točna → Bartošova Čtvrť, zdravotní škola | :11 :26 :41 :56 | 10 | 4 | 8 / 8 (15:00–17:00) | 26 / 32 |
|  |  | Bartošova Čtvrť, zdravotní škola → Zlínské Paseky, točna | :02 :17 :32 :47 | 1 |  | 8 / 8 (15:00–17:00) | 26 / 32 |
| 34 | 30 | poliklinika → Antonínova | :06 :36 | 5 | 2 | 4 / 4 (15:00–17:00) | 6 / 16 |
| 36 + 35 | 30 | poliklinika → Velíková, točna | :14 :44 | 13 | 3 | 3 / 4 (15:00–17:00) | 4 / 16 |
|  |  | Velíková, točna → Antonínova | :05 :35 | 4 |  | 3 / 4 (15:00–17:00) | 5 / 16 |
| 38 | 30 | Příluky, Za Kapličkou → Baťova nemocnice, vozovna | :18 :48 | 17 | 3 | 4 / 4 (15:00–17:00) | 12 / 16 |
|  |  | Podvesná XVI → Příluky, Za Kapličkou | :09 :39 | 8 |  | 4 / 4 (15:00–17:00) | 13 / 16 |
| 51 + 52 | 80 | Malenovice, Centro → Chlum | 14:35 | 14 | 1 | 2 / 2 (14:00–16:00) | 4 / 6 |
|  |  | Chlum → Malenovice, Centro | 14:58 | 37 |  | 1 / 1 (14:00–16:00) | 4 / 6 |
| 51 + 53 + 52 | 80 | Malenovice, Centro → Chlum | 14:58 | 37 | 1 | 1 / 1 (14:00–16:00) | 3 / 6 |
|  |  | Chlum → Malenovice, Centro | 14:18 | 77 |  | 2 / 2 (14:00–16:00) | 4 / 6 |
| 90 | 480 | Univerzitní park → Želechovice nad Dřevnicí, točna u školy | 12:33 13:45 16:02 | 212, 284, 421 | 1 | 3 / 3 (12:00–17:00) | 3 / 3 |
|  |  | Želechovice nad Dřevnicí, točna u školy → Sportovní hala | 13:04 14:15 16:34 | 243, 314, 453 |  | 3 / 3 (12:00–17:00) | 3 / 3 |

Real 12:00–20:00 counts the trips of that road only; the pattern of the busiest hours runs all day in the game, so most lines run more often than really outside them.

## Joins, each judged again

Evidence. The export has no run-on notes for DSZO (`through.tsv` has none). It cuts one run into pieces where the printed number changes. The live map (22 Dec, from 19:31, one poll a minute) shows whether a run goes on: over some cuts the vehicle keeps its number and the first stop of the
run ("8, Valachův žleb → Sportovní hala" while it runs the piece printed as 1), over others a new run starts. "Apart" counts every real trip typed.

| Join | Kind and evidence | Joined | Apart | Decision |
|---|---|---|---|---|
| 8 → 1 at Baťova nemocnice | Through: 0 min on 58 of 58 trips; live map: trolleybus 458 is "8 Valachův žleb → Sportovní hala" over the cut. | 7 | 7 + 3 for the piece Baťova nemocnice – Sportovní hala with an empty way back | One line |
| 7 with 8 | Two directions of one line. Live: 458 came to Sportovní hala as 8 and left Univerzitní park as 7 at 19:49, 452 came as 7 and left Valachův žleb as 8 at 19:49. | 7, two rows | 6 + 7, each with an empty way back | One line |
| 10 → 9 and 9 → 13 at náměstí Míru | Through: 0 min on 54 and 55 trips; live: "10 poliklinika → Středová" (240, 242) and "9 Středová → Antonínova" (230, 240). Round closed at both ends: 230 and 240 left poliklinika as 10 after coming as 9, 242 left Středová as 9 after coming as 10. | 4 | 9 náměstí Míru – Středová 3, 10 + 13 náměstí Míru – poliklinika 2 | One line, 10 + 9 |
| 9 → 8 → 1 → 9 (round by Baťova nemocnice) | Through: 0 min at each cut at 13:52, 14:28, 15:39; live at 19:21: "9 Středová → Školní" over the cut 9 / 8 at Slunečná (238). Three times 13:00–19:00 the same way, so a line of its own. | 1 | the trips are departures of 9 at Středová; without the round 9 is one line every 12 with 4 trolleybuses | Own line; the plain form is under To check |
| 5 → 10 → 4 (short round of Podhoří) | Through: 0 min at náměstí Práce and náměstí Míru on 9 of 9 trips 13:11–17:06. No live evidence yet (no such trip after 17:06). | one leg of 30 min | three pieces with empty ways back | One leg |
| 4 with 5 at Podhoří | Turn, everyone gets off. The short round comes back to Podhoří at :04 to :06 and :34 to :36, the minute the next one leaves, so either one trolleybus runs without any pause or they take turns with the long round, which stands there 22 minutes. The duty records have no duties of 5: its trips belong to those of 4. | 4, two rows | 3 + 2 (3 + 1 only with a turn of 0 min) | One line |
| 3 with 15 at Lesní Čtvrť | Turn: 1 min both ways 13:20–15:05; from 15:00 a trolleybus of either line misses the other by 2 to 3 min and would wait 27. Live: 229 came as 3 and left as 3 at 19:45, 231 came as 15 and left as 15 at 20:05. The records give the trips of 3 to the duties of 15. | 5 on the minutes of 15:00–17:00; on those of 13:20–15:05 3 with turns of 1 min, 6 with 2 min | 2 + 2 | Apart: the rule takes 15:00–17:00 (8 departures of each line, as many as 13:00–15:00), and there the join costs one more |
| 2 with 6 at Otrokovice | Turn. Live: 416 came as 2 at 19:47 and left as 6 at 19:57, 422 came as 6 at 19:34 and left as 2 at 19:52; 225 came as 2 at 20:04 and left as 2 at 20:05. Duty records: every workday one or two vehicles hold duties of both lines (2/5 and 6/1 on all seven days recorded), the others stay on theirs. In the afternoon until 15:14 the minutes also fit a turn on the own line in 0 minutes. | 16, four rows, 4 minutes at Otrokovice | 9 + 8 | One line (coordinator): it saves one, in four rows with the same values. The plain version is under To check |
| 70 → 55 at Otrokovice | Through: 0 min, 13 of 13; live: 828 is "70 Podvesná XVII → Štěrkoviště" over the cut and leaves Štěrkoviště as 70 at 19:39. | 2 | 2 + 1 | One line, 70 |
| 56 → 56 at Štěrkoviště, 56 / 93 / 55 at Kvítkovice | Same number, 0 min (14:58); at Kvítkovice the only bus comes and leaves again after 0 to 4 min. Only the 14:39 by Senior goes on to Kvítkovice; the 15:39 (trolleybus, 156) ends at Štěrkoviště. | 2, one round every 30 min | Kvítkovice every 30 with 2, Senior 1 | One line, 56 + 93 |
| 36 with 35 at Velíková | Two directions of one line, 14 min at Velíková in every round 14:22–16:35. | 3 | 3 + 3, each with an empty way back | One line |
| 32 U Majáku with 32 Kudlov at poliklinika | Same number, one place; U Majáku itself is a loop on the way (0 min on 14 of 14; live: 690 is "32 poliklinika → Antonínova"). | 3 | 2 + 2 | One line |
| 51 → 52, 51 → 53 → 52 in Malenovice | 0 min on every trip, from the timetable only. 52 → 51 at Malenovice, točna: the same bus goes on 1 minute later on every trip; nothing shows that passengers stay on. | 1 + 1 | 51, 52 and 53 one each, 3 | Two lines, one bus each |
| 14 → 5 at náměstí Práce | Through, live: 241 is "14 Středová → Sportovní hala" at 19:43. Only 17:14–19:43, after the peak. | – | – | Named on 14 and 4 |
| 14 with 16 at Středová | Turn: 1 min each way until 14:00, not from 14:00. | 4 | 2 + 2 | Apart |
| 155 with 55 | One public line: the live map shows trolleybuses 235 and 236 as 55 on the times printed as 155. A bus cannot share a Simutrans line with a trolleybus. | – | 2 + 2 | Apart |

Every link whose second trip leaves 12:00–20:00 is in `through-links.tsv` (262 rows, written by `authoring/write_links.py`): 172 typed, 30 dropped with the side effect that decided it, 16 depot runs, 44 turns that are no run-on. The run-ons add no every-480 line. Dropped although they link two or more times: 14 → 5 (five times, 17:14–19:54, after the hours the page is set for), 5 → 4 at Vršava (until 13:11), 8 → 2 at Školní (evening trips to the depot side), 31 → 34 (from the depot), 51 by sklady (after 16:00). 5 and the school bus 92 only meet at Podhoří, škola: a trolleybus and a bus.

## Hand decisions, line by line

- **7 + 8**: every 12, exact at Univerzitní park 14:08–14:56 and Valachův žleb 14:01–14:49, one minute off after 15:00. 15:00–17:00 has 17 departures against 20, so the window is 14:00–16:00.
- **10 + 9 / 9 Baťova nemocnice**: Středová 14:05–15:52 is exactly every 12. Every 72 holds six slots; the main line takes five, the round one. poliklinika has 15:04 for the real 15:06, so that 4 trolleybuses are enough also when the way up takes 21 minutes, as the real ones do from 15:16 on. poliklinika 14:16 has no real trip (the 14:19 from náměstí Míru starts there).
- **10**: Malenovice 14:05, 14:23, 14:42, 14:59, 15:16, 15:36 = every 18 within a minute; one row, because the trolleybus runs through náměstí Míru in the minute it comes (10 of 10). The 13:00–15:00 window has 7 + 6 departures against 6 + 5, every 18 gives 6.7.
- **4 + 5**: 15:00–17:00, :16 and :06, exact but the 16:47.
- **3, 15**: 15:00–17:00. 3 leaves Louky at :27 (the real minute until 14:57, one later than from 15:26 on) for a turn of 2 minutes.
- **13**: Lesní Čtvrť – poliklinika / Antonínova, three each way in 13:30–15:30 (to Lesní Čtvrť 13:53, 14:47, 15:18; back 13:40, 14:10, 15:05), so a branch by the rule. Every 60, one trolleybus. poliklinika :47 and Lesní Čtvrť :10 are real minutes (14:47, 14:10) and lie in the middle between 3 and 15 (:02, :17 at Lesní Čtvrť); the 15:05 would leave 3 minutes after a 3. The other trips from Lesní Čtvrť run on as 2, 10, 7, 1 and 2, once each, and stay named.
- **14, 16**: designed as a pair. Every 24 is right from 14:09 to 16:18, the longest stretch one interval gives; after that 14 has more trips and 16 almost none. Alone, 14 is busiest 15:00–17:00 with six each way against five here (To check). 14 turns at Filmové Ateliéry in 1 minute, as the live map shows (271, 19:43) and as every real pair of trips does.
- **1**: every 60. Its own busiest two hours are 16:00–18:00 (4 out, 3 back), because after 17:00 it takes the slots of 11 and 12. On the shared road the hours 14:00–16:00 are the busiest, so 1 keeps its slot there.
- **11**: two lines, as three trips and more go to each end in 13:00–19:00: Na Gruntech at :09 and :33 (2 trolleybuses), průmyslová zóna at :45 (1). From Na Gruntech :32 and :57 (real 15:31 and 15:56). The way out takes 22 minutes at 15:09; a run slower than 23 minutes would miss the :32 and need a third trolleybus. :33 would avoid that, but then the 11 runs within a minute of 7 + 8 from Příční to Slovenská every time. The real order changes, so the 14:09 (průmyslová zóna) has a slot to Na Gruntech.
- **12**: every 60 to křižovatka (the 14:21 goes on to točna u školy; branch and path checks flag it). točna u školy has the three trips of 90 each way.
- **90**: three trips each way, exact, every 480; one bus, because it turns at točna u školy in the minute it comes (14:15) or 1 to 2 minutes later.
- **2 + 6**: every 12, exact but Valachův žleb by a minute after 15:00. No 6 leaves Otrokovice at 15:56 (15:45, 16:00).
- **2 průmyslový areál**: shift trips every eight hours, 1 minute to turn as really (13:57, 14:05, 14:06). Kept as the short line, because the way back (14:14 at the railway station) is already a slot of 2.
- **155, 55, 56 + 93, 70**: designed together. 70 at :17 and :34 and 56 at :39 and :58 are real minutes; 155 every 20 and 55 every 20 are set between them. With 56 + 93 every 30 the road has nine departures an hour against eight real ones. All combinations of the four offsets of 155 and 55 (2 + 2 vehicles, turns of 2 minutes or more) were tried again: the best shortens the wait by less than 0.1 minute, so the values stay. 55 every 30 would need 2 buses as well and lengthen the wait.
- **56 + 93**: every 30, two buses. Kvítkovice has four buses each way in its busiest two hours (13:30–15:30: from Kvítkovice 13:34, 14:21, 14:48, 15:17), then none until 17:14. :39 at the railway station and :21 at Kvítkovice are real minutes. It goes both ways by Trávníky, škola, so the stop has a bus both ways; the real 56s and 55s go past it.
- **70**: hourly, real minutes at both ends (:47 and :34). Its two shift trips (12:48 to průmyslový areál, 14:08 by teplárna and pneumatikárna to Školní) are single trips and listed: průmyslový areál has the trolleybus of 2, and at teplárna and pneumatikárna the regional lines 155 Otrokovice (Kroměřížsko) and 385 + 185 (Uherskohradišťsko) stop in the game; Zlínsko lists its 165s there as left out. A line of their own would take one bus more.
- **31**: poliklinika exact in 15:00–17:00, Jaroslavice one minute late for a turn of 2 minutes instead of 1.
- **32**: the Kudlov trips run by Památník Tomáše Bati, a stop with three afternoon buses, all of 32; they reach Hradská and Kudlov at the minutes of the real straight trips. No bus more.
- **33, 38**: the second row a minute (33: one or two) early for a turn of 2 minutes at Zlínské Paseky and Příluky. **51, 52, 53**: Chlum a minute late for 2 minutes there; then Malenovice, točna is passed at the real 15:10 and 15:50.
- **34**: :06 and :36; the real 15:34, 16:04 and 16:40 are 2 to 4 minutes off. All typed to Antonínova, the end until 15:06 (from 15:34 the real ones end at náměstí Míru, two stops earlier, and go to the depot).
- **36 + 35**: exact in 15:00–17:00.

## Left out

- **46, 91, 92, 99, 57**: checked again. 46 (every 30 until 13:36, every 40 from 17:10) has no trip between and all its stops are on 4 or 36 + 35. 91 has one trip before 18:00 (13:46). 92 runs 13:15, 14:05, 15:20 (school) and twice to the depot. 99 has no trip 12:00–20:00. 57 has two trips after 22:00. **47** has no trip on the day.
- Depot runs, midday 5 / 4 by Vršava (until 13:11), evening 14 → 5, single trips from Lesní Čtvrť printed 13, 15 and 16.
- Of the 209 stops served 13:00–19:00 three are on no line: Podhoří, škola (school trips), teplárna and pneumatikárna (70 at 14:08, see above). Counted by direction (stop and next stop, 416 pairs) 21 pairs are on no line: 46's round, 92, 5 to the school, 91, 70 at 14:08, 51 by sklady after 16:00 and single trips; every other stop of them is on a line that goes to the same places.

## Checks

- Need: `slot_need` / `pattern_need`, and an own simulation of every vehicle round the typed values: 78 both ways. Turns under 2 minutes: Filmové Ateliéry 1, Na Gruntech 1 (a loop on the way, live: 272 keeps its run over it), průmyslový areál 1, Kvítkovice 1, točna u školy 0 to 2; all as really.
- City rule checks (ORIGIN, RANGE, FOLD, RATE of `audit/city_systemic.py`) on every row: none.
- Step 4: 58 timed legs, 42 pass, 16 have a slot without a real trip within 3 minutes: 1 (15:57; 14:28), 12 (16:21; 13:47, 16:47), 11 Na Gruntech (14:09; 14:32) and průmyslová zóna (14:11), where the real order of the two ends changes, 13 (13:47; 15:10), 55 from Štěrkoviště (14:10, 14:30, 15:50),
  56 + 93 (13:39, 14:09, 15:09 at the railway station: the real Kvítkovice buses start at Štěrkoviště; 13:51, 15:21 at Kvítkovice), 32 Kudlov (15:19, 15:59: the straight trips leave 8 minutes later), 34 (16:36, real 16:40), 36 + 35 (16:44 out, 16:05 back: the real 16:05 ends at Školní). None fewer than real.
- `thin_both.py`: three rows, all from the hours outside the pattern: 1 (11 out / 10 back against 8, after 17:00), 4 (21 / 19 against 16, every 20 after 17:11 and the midday trips by Vršava) and 5 (the three midday trips by Vršava). `village_check.py`: none thin. `simplify_check.py`: no stop lost, rows at most four; its SWITCH lines are the joins above.
- Own reader of the export: stop order and times of all 2,136 trips equal `trips.json`.
- Path and branch checks: only 12's 14:21 (above). Passing check: the EACH WAY lines are trips before 14:00 and after 16:00 on other minutes, named on the cards.
- Spacing: `spacing_check.py zlin`: no pair left; 31 pairs leave together four times or more, none with a longer wait than really or a shift that shortens it by 3 minutes.

## Not settled

- Six bus licences (825035, 825036, 825046, 826055, 826056, 826093) have two versions with the same dates. They differ in the early morning, in 46 at 17:49 or 17:40, and in the Kvítkovice buses of 14:21–15:43. The first one is read, because the other prints the 15:39 by Senior twice (as 56 and 156). In the other version Kvítkovice has 14:25 and 15:43 instead of 14:21, 14:48 and 15:17; the slots 14:21, 14:51, 15:21 and 15:51 stay within 8 minutes of either. No other typed value depends on it.
- Which trolleybus lines run off the wire: the export only says trolleybus or bus (field 5 of Linky: T or A). Most of the trolleybuses recorded 14–22 Dec have a battery or a generator on 1 (14 of 16 different vehicles), 4 (9 of 11), 14 (8 of 11), 15 (8 of 10) and 55 (5 of 6); the cards say so.
- The afternoon proof of the turns 4 / 5 at Podhoří and 2 / 6 at Otrokovice and of the runs 9 / 8 / 1, 5 / 10 / 4 and 51 / 52 / 53: only the evening was polled when this was written. The polls of 23 Dec show them.

## After the review (22 Dec, evening)

- 56 + 93 every 30 instead of 60, 2 buses instead of 1. 10 + 9 at poliklinika 15:04 instead of 15:06 (Also at 51 instead of 53).
- 2 and 6 one line of four rows, 16 trolleybuses instead of 9 + 8. 11 two lines. 13 a line and a card of its own, one trolleybus.
- Texts: 56 (only the 14:39 by Senior goes on to Kvítkovice), 32 (the 16:27 is not on time with the slots), 46 (every 40 from 17:10), 99 (also stops of 10 + 9), the joined form of 3 + 15 (1 minute to turn), 34, 52, 55, 155, the school bus 92, regional line 155.

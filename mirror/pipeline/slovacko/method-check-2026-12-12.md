# Method check, Uherskohradišťsko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. All 55 lines of `scope.json` (61 licences) read from the version valid on that day; the trip counts equal `scope.json`. No trip of the day is dropped as "not every workday" (each runs on at least four of Mon 14 – Fri 18 Dec). Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 55 lines as 52 Simutrans lines, 83 buses. Typed only on the joint line of another card: 381, 322, 341, 343. No Simutrans line (listed, Step 8; every stop on another line): MHD Uherské Hradiště 2, MHD Uherské Hradiště 10, MHD Uherské Hradiště 14, MHD Uherské Hradiště 15, MHD Uherské Hradiště 16, 371, 346.
- 169 timed legs: 160 pass Step 4, 9 do not (all FEWER: outstation rows timed at the inbound rate, or one-trip legs of one-bus rounds whose window also counts trips typed on other legs); each is explained under its line. No window slot lacks a real trip.
- Coverage: 443 stops served 13:00-19:00, 434 on a line; 9 coverage exceptions (single trips, the stops on both sides on a line), together one owner check: Březnice, paseky, Uherský Brod, Močidla, Bánov, Obecní úřad, Uherský Brod, Vlčnovská, Buchlovice, Zahrady, Polešovice, škola, Staré Město, Bratří Mrštíků, Hostějov, Bojkovice, Fučíkova čtvrť.
- Audits: branch_check one SLOT-BRANCH (185, the 14:45 ends at Otrokovice station); path_check 12 slots whose trip takes another road for a few stops (named on the cards); passing_check 11 lines EACH WAY, 13 ONE WAY: trips at other minutes on lines with no repeating minute, short trips whose stops are on the line, and the listed line 371. No repeating minute with 3 or more trips each way was found off a line.
- Every real trip is typed by at most one slot (checked over all legs; the 13:55 ring of 333 is one trip read at two entries of the same line).
- The longest stop list has 132 entries (the limit is 255).

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| MHD 1 | 30 | 2 | 4 | 4.5 (from 13:20) | 27 |
| MHD 3 | 30 | 2 | 4 | 4 (from 13:10) | 24 |
| MHD 4 | 30 | 2 | 4 | 4.5 (from 14:00) | 28 |
| MHD 5 | 30 | 1 | 4 | 4 (from 13:00) | 13 |
| MHD 6 | 30 | 2 | 4 | 4 (from 13:00) | 25 |
| 300 | 60 | 3 | 4 | 4 (from 13:00) | 34 |
| 374 | 120 | 3 | 4 | 5 (from 13:00) | 23 |
| 375 | 120 | 2 | 2 | 2.5 (from 13:40) | 35 |
| 376 | 480 | 1 | 0.75 | 2.5 (from 13:00) | 24 |
| 377 | 120 | 2 | 2 | 2 (from 13:20) | 33 |
| 361 | 120 | 2 | 2 | 3.5 (from 13:20) | 26 |
| 361 Chabaně | 120 | 1 | 1 | 3.5 (from 13:20) | 37 |
| 360 + 361 | 480 | 1 | 0.38 | 2 (from 14:10) | 52 |
| 365 | 120 | 3 | 3 | 6 (from 13:40) | 40 |
| 366 | 120 | 4 | 3 | 3.5 (from 13:50) | 38 |
| 175 | 480 | 1 | 0.25 | 0 (from 13:00) | 80 |
| 180 | 120 | 5 | 4 | 4.5 (from 13:00) | 46 |
| 181 | 480 | 2 | 0.5 | 1 (from 13:00) | 70 |
| 185 | 480 | 2 | 0.5 | 3.5 (from 14:30) | 56 |
| 385 + 185 | 480 | 1 | 0.75 | 2.5 (from 14:50) | 32 |
| 380 | 120 | 2 | 2 | 2.5 (from 14:10) | 43 |
| 382 + 381 | 480 | 1 | 0.38 | 1.5 (from 13:10) | 43 |
| 350 | 480 | 1 | 0.25 | 1.5 (from 13:10) | 35 |
| 351 | 480 | 1 | 0.75 | 6 (from 14:20) | 30 |
| 351 + 356 | 480 | 1 | 0.75 | 6 (from 14:20) | 25 |
| 353 | 120 | 1 | 2 | 4 (from 13:00) | 14 |
| 353 + 351 | 180 | 1 | 0.67 | 4 (from 13:00) | 22 |
| 352 | 480 | 1 | 0.25 | 2.5 (from 13:40) | 37 |
| 355 | 120 | 3 | 2 | 3.5 (from 13:00) | 52 |
| 356 | 480 | 2 | 0.5 | 4.5 (from 13:30) | 44 |
| 956 | 120 | 2 | 2 | 4 (from 13:30) | 39 |
| 900 | 480 | 1 | 0.75 | 4.5 (from 13:30) | 44 |
| 900 Nemotice | 480 | 1 | 0.38 | 4.5 (from 13:30) | 10 |
| 320 | 480 | 1 | 1 | 2.5 (from 13:00) | 22 |
| 321 | 480 | 1 | 0.75 | 2 (from 13:40) | 29 |
| 323 + 322 | 480 | 1 | 0.38 | 1 (from 13:00) | 34 |
| 330 | 480 | 1 | 0.25 | 3 (from 14:20) | 43 |
| 330 + 397 | 480 | 1 | 0.5 | 3 (from 14:20) | 41 |
| 330 + 397 Vyškovec | 480 | 1 | 0.75 | 3 (from 14:20) | 42 |
| 331 + 341 | 480 | 1 | 0.75 | 1.5 (from 14:00) | 35 |
| 331 | 480 | 1 | 0.25 | 1.5 (from 14:00) | 38 |
| 333 + 343 | 480 | 1 | 0.62 | 1.5 (from 13:20) | 45 |
| 340 | 480 | 1 | 1.25 | 3.5 (from 13:40) | 26 |
| 342 | 480 | 2 | 0.5 | 1.5 (from 13:10) | 41 |
| 345 | 480 | 2 | 0.75 | 2 (from 13:20) | 37 |
| 390 | 480 | 1 | 1.38 | 3.5 (from 13:10) | 28 |
| 391 | 480 | 1 | 0.75 | 2 (from 15:30) | 30 |
| 395 | 480 | 1 | 1.12 | 3 (from 13:50) | 31 |
| 397 Bzová | 480 | 1 | 0.5 | 3.5 (from 15:10) | 19 |
| 397 Žítková | 480 | 1 | 0.5 | 3.5 (from 15:10) | 25 |
| 000391 | 480 | 2 | 0.25 | 0.5 (from 13:00) | 275 |
| 000260 | 480 | 2 | 0.25 | 0.5 (from 13:00) | 265 |

## Buses that change line

Every terminus of the sheet was read: Navaznosti.txt "M" rows of every licence of the export that names a line here, arrivals of one line followed by departures of another at the same stop within 15 minutes (5:00-21:00), stops where one line only arrives and another only leaves, and the balance of arrivals and departures 13:00-19:00. The national scan (`cr-plan/data/derived/interline.json`) has only the M-row pairs for these licences. Uherské Hradiště bus station, Uherský Brod terminal and Bojkovice, Zeveta are hubs where every pair has some wait; a pair there counts only with an M row or a 0-2 minute chain.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 397 → 330 | Vyškovec | Every 397 that reaches Vyškovec leaves 1-5 min later as 330 to Uherský Brod (5:14/5:15, 9:25/9:28, 10:55/11:00, 12:50/12:51, 15:53/15:54); 330 → 397 16:51/17:00, 17:56/18:00, and at Starý Hrozenkov 12:54/13:00, 15:45/15:46. | Yes: 330 + 397, 330 + 397 Vyškovec (the afternoon buses as they run). |
| 385 ⇄ 185 | Bílovice | 13:12/13:20, 14:47/14:55, 16:24/16:28, 16:41/16:45 (both ways, 4-8 min; 385 4 in / 2 out, 185 3 in / 4 out). | Yes: 385 + 185, the 12:52-15:17 round and the 16:05 / 16:45 pair. |
| 351 → 356 | Kunovice, Let | 14:40/14:40, 15:45/15:45; 351 never leaves Let. | Yes: 351 + 356. |
| 353 → 351 | Vlčnov | 14:36/14:37 (křižovatka), 17:37/17:38 (sokolovna; 353 only arrives, 351 only leaves). Also 5:46/5:48, 7:27/7:28. | Yes: 353 + 351 every 180; the 14:37 from křižovatka is approximate (the line leaves sokolovna). |
| 333 → 343 | Suchá Loz | 12:21/12:25, 15:31/15:35 (Volenov), 17:38/17:40, 6:58/7:03; 333 never leaves there, 343 never arrives. | Yes: 333 + 343. |
| 331 → 341 | Březová, Olšovec | 13:03/13:10, 14:24/14:25. | Yes: 331 + 341. |
| 360 → 361 | Buchlovice | 14:59/15:00 (361 16:01 → 360 16:02 the other way). | Yes: 360 + 361 (360 needs a line for its own stops); 16:01/16:02 a sentence. |
| 382 → 381 → 382 | Bílovice, točna; UH | 14:01/14:05, then 381 arrives UH 14:35 and 382 leaves 15:00. | Yes: 382 + 381 (382 needs a line for its own stops). |
| 323 → 322 → 323 | UB terminal | 13:30/13:30, 13:55/14:05. | Yes: 323 + 322. |
| 805303 → 805310 → 805303 | UH bus station, Staré Město, obchodní zóna | 16:23/16:25, 16:53/16:55 and 16:30/16:31, 17:00/17:01 (10 never leaves the shopping zone). | Line 10 is listed on 3 (its stops are on 3); 3 keeps its all-day pattern (model hour 14:00). |
| 805301 → 805302 | Štěpnice | 12:38/12:39, 18:42/18:44 (and 5:27/5:29, 20:12/20:12). | No: 2 has no line (stops on 1, 3, 6). |
| 346 → 353; 356 → 346 → 352 | Hluk, Dolní Němčí | 14:25/14:27; 15:55/15:56 and 16:09/16:15, once each in the afternoon. | No: single trips; sentences on the cards. |
| 382 → 185, 380 → 185 | Bílovice | 15:35/15:35, 18:23/18:30, once each. | No: single trips. |
| 342 → 340, 340 → 352 | Strání, Květná | 14:13/14:15, 13:16/13:25, once each. | No. |
| 345 → 321 | UB, Slovácké strojírny | 14:33/14:38, once. | No (321 has no line). |
| 391 / 395 / 397 / 390 | Bojkovice, Zeveta | Waits of 5-15 min in all directions (391 → 395 12:35/12:40, 397 → 391 13:38/13:40, 395 → 390 16:07/16:08), each pair once or twice and every line can turn on its own. | No: hub waits. |
| M rows: 801900/6 → 771270 (Koryčany), 802395/5, 7 → 802330 (Komňa), 802365/58 → 802366 (Boršice), 802356/31 → 802345/25 (Dolní Němčí) | – | Kyjov 6:10, Bojkovice 6:05 and 7:59, Ořechov 9:07, UH 21:40: morning or late evening; 802356/201 → 802345/201 → 802355/216 do not run on 15 Dec. | No: not afternoon. |

No through bus or switching pair crosses into another sheet in the afternoon: the national scan (`audit/interline.py`, every licence of the export) lists only the M rows above for these licences, and those are morning or evening. Trips of other sheets at the outside ends (Zlín, Otrokovice, Kyjov, Veselí, Luhačovice, Kroměříž) were not read one by one.

## Line by line

### MHD Uherské Hradiště 1 Uherské Hradiště, Štěpnice-Uherské Hradiště, Mařatice

Štěpnice :14 / :44 and Východ :18 / :48 all afternoon (exact 19 and 9 times 5-23, within 3 min 20 and 24). Half the buses take the cemetery loop at Mařatice (hřbitov, točna), which no other line serves; from Východ exactly the :18 / :48 ones, the straight ones leave at :21 / :51. One line every 30 with the loop, 2 buses (27 + 7 + 24 + 2 min). Line 2 (Štěpnice – Míkovice, mostly evening) has 3 daytime trips; the 12:39 and 18:44 leave Štěpnice 1-2 min after a line 1 bus arrives (Navaznosti has no M row for them). Its stops are all on 1, 3 and 6: listed (Step 8), no line.

- **MHD 1**, every 30, 2 buses, window 15:30-17:30
  - Uherské Hradiště, Štěpnice, Za Alejí → Uherské Hradiště, Východ Derflanská: ok; slots 15:44 16:14 16:44 17:14, real 15:44 16:14 16:44 17:14; exact / within 3 / all 19 / 20 / 27; 27 min; typed 13
  - Uherské Hradiště, Východ Derflanská → Uherské Hradiště, Štěpnice, Za Alejí: ok; slots 15:48 16:18 16:48 17:18, real 15:48 16:21 16:51 17:18; exact / within 3 / all 9 / 24 / 31; 24 min; typed 17

### MHD Uherské Hradiště 2 Uherské Hradiště, Štěpnice-Uherské Hradiště, Východ-Uherské Hradiště, Míkovice

Listed on the card of 1 (Step 8): every stop is on 1, 3 or 6.


### MHD Uherské Hradiště 3 Staré Město, žel.st.-Uherské Hradiště, Východ-Uherské Hradiště, Na Rybníku

Obchodní zóna :01 / :31 and Na Rybníku :05 / :35, all exact except the 16:00 hour, when the two Na Rybníku buses leave at 16:12 and 16:42, end at the bus station and run on at 16:25 / 16:55 as line 10 straight to the shopping zone (1 min, a stop where 10 only arrives and 3 leaves). The busiest two hours are all 16:00-ish and include those two trips, so the model hour is set to 14:00 (rule "model hour set by hand" when the busiest hours run a variant whose stops are on the line); at 16:05 and 16:35 the line is 7 min early against the real buses, named on the card. Every 30, 2 buses.

- **MHD 3**, every 30, 2 buses, window 13:30-15:30
  - Staré Město, obchodní zóna → Uherské Hradiště, Na Rybníku: ok; slots 13:31 14:01 14:31 15:01, real 13:31 14:01 14:31 15:01; exact / within 3 / all 19 / 21 / 25; 24 min; typed 0
  - Uherské Hradiště, Na Rybníku → Staré Město, obchodní zóna: ok; slots 13:35 14:05 14:35 15:05, real 13:35 14:05 14:35 15:05; exact / within 3 / all 15 / 16 / 23; 24 min; typed 4

### MHD Uherské Hradiště 10 Staré Město, žel. st.-Uherské Hradiště, Východ

Two trips, both the line 3 buses (see 805303): on the card of 3, stops on 3.


### MHD Uherské Hradiště 4 Uherské Hradiště, Štěpnice-Uherské Hradiště, Jarošov

Jarošov :25 / :55, Štěpnice, Za Alejí :02 / :32. At Štěpnice the buses end at Zahrádky (after Za Alejí and U Olšávky) and leave from Za Alejí 9 min later; the two stops stay apart in the stop list (no terminus alias). At Jarošov the turn is 0 min (arrive and leave :25 / :55), typed with lay 0 on that leg. Every 30, 2 buses (28 + 9 + 23 + 0).

- **MHD 4**, every 30, 2 buses, window 15:30-17:30
  - Uherské Hradiště, Jarošov, náves → Uherské Hradiště, Štěpnice, Zahrádky: ok; slots 15:55 16:25 16:55 17:25, real 15:55 16:25 16:55 17:25; exact / within 3 / all 18 / 19 / 23; 28 min; typed 24
  - Uherské Hradiště, Štěpnice, Za Alejí → Uherské Hradiště, Jarošov, náves: ok; slots 15:32 16:02 16:32 17:02, real 15:32 16:02 16:32 17:02; exact / within 3 / all 20 / 22 / 24; 23 min; typed 1

### MHD Uherské Hradiště 5 Uherské Hradiště, aut. nádr.-Uherské Hradiště, Jarošov

Bus station :27 / :57, Jarošov :07 / :37, exact all afternoon (27/30/32 and 27/30/31). 0-min turn at Jarošov as in the timetable (lay 0). One bus every 30.

- **MHD 5**, every 30, 1 bus, window 15:30-17:30
  - Uherské Hradiště, autobusové nádraží → Uherské Hradiště, Jarošov, náves: ok; slots 15:57 16:27 16:57 17:27, real 15:57 16:27 16:57 17:27; exact / within 3 / all 27 / 30 / 32; 10 min; typed 26
  - Uherské Hradiště, Jarošov, náves → Uherské Hradiště, autobusové nádraží: ok; slots 15:37 16:07 16:37 17:07, real 15:37 16:07 16:37 17:07; exact / within 3 / all 27 / 30 / 31; 13 min; typed 6

### MHD Uherské Hradiště 6 Uherské Hradiště, nemocnice-Uherské Hradiště, Míkovice

Nemocnice :00 / :30, Míkovice :05 / :35, exact all afternoon; 1-min turn at nemocnice as in the timetable. The 15:35 from Míkovice ends at the bus station (read there). Every 30, 2 buses.

- **MHD 6**, every 30, 2 buses, window 15:30-17:30
  - Uherské Hradiště, nemocnice → Uherské Hradiště, Míkovice, Na Příkopě: ok; slots 15:30 16:00 16:30 17:00, real 15:30 16:00 16:30 17:00; exact / within 3 / all 28 / 28 / 29; 25 min; typed 29
  - Uherské Hradiště, Míkovice, Na Příkopě → Uherské Hradiště, nemocnice: ok; slots 15:35 16:05 16:35 17:05, real 15:35 16:05 16:35 17:05; exact / within 3 / all 27 / 27 / 29; 24 min; typed 4

### MHD Uherské Hradiště 14 Uherské Hradiště, Jarošov-Uherské Hradiště, Východ-Kunovice, Let

Two trips a day; listed (stops on 4, 5, 356, 374).


### MHD Uherské Hradiště 15 Uherské Hradiště, Jarošov-Uherské Hradiště, Míkovice-Kunovice, Na Rynku

Five short and through trips of the town lines, one in the afternoon; listed (stops on 1, 3, 4, 5, 6).


### MHD Uherské Hradiště 16 Uherské Hradiště, Štěpnice-Kunovice, Let

One trip at 5:05; listed.


### 300 Kunovice-Uherské Hradiště-Staré Město

Staré Město station :05 to Petříkovec (back :50) and :35 round through Kunovice and Míkovice to Sady (back :12), exact all afternoon until 17:12; then the :35 also goes to Petříkovec. The real buses alternate the two branches (SM 13:05 Petříkovec, 14:35 Sady, 16:05 Petříkovec ...): one line every 60 with the station twice, 3 buses (round 180 min), against 2 + 2 as two lines.

- **300**, every 60, 3 buses, window 15:30-17:30
  - Staré Město, železniční stanice → Kunovice, Petříkovec: ok; slots 16:05 17:05, real 16:05 17:05; exact / within 3 / all 10 / 10 / 22; 23 min; typed 4
  - Kunovice, Petříkovec → Staré Město, železniční stanice: ok; slots 15:50 16:50, real 15:50 16:50; exact / within 3 / all 8 / 8 / 21; 26 min; typed 49
  - Staré Město, železniční stanice → Uherské Hradiště, Sady, střed: ok; slots 15:35 16:35, real 15:35 16:35; exact / within 3 / all 5 / 5 / 11; 31 min; typed 34
  - Uherské Hradiště, Sady, střed → Staré Město, železniční stanice: ok; slots 16:12 17:12, real 16:12 17:12; exact / within 3 / all 5 / 5 / 12; 34 min; typed 11

### 371 Uherské Hradiště-Velehrad-Buchlovice

Six afternoon trips, no repeating minute (13:25 / 13:50, 15:10 / 15:33 Velehrad, 18:00 / 18:10 station). Every stop is on 374, 375 or 300: listed (Step 8). Passing check EACH WAY: these six trips, no slot.


### 374 Kunovice-Uherské Hradiště-Jalubí

Busiest two hours 14:00-16:00: 4 out (14:25, 14:50, 15:10, 15:30) and 4 back (14:00, 14:25, 14:50, 15:20; the 15:50 goes on to Kunovice), no interval under 120 passes (every 30 and 60 fail at 14:00 / 15:10). Every 120 with the four real minutes each way, 3 buses. Two roads through Staré Město: out by the station and Tovární (3 of 4 slot trips), back by Velehradská (3 of 4); the 15:10 and the 15:20 take the other road (path check, named on the card). Passing check ONE WAY: the Kunovice through trips and the later departures.

- **374**, every 120, 3 buses, window 14:00-16:00
  - Uherské Hradiště, autobusové nádraží → Jalubí: ok; slots 14:25 14:50 15:10 15:30, real 14:25 14:50 15:10 15:30; exact / within 3 / all 7 / 7 / 19; 23 min; typed 9 29 84 109
  - Jalubí → Uherské Hradiště, autobusové nádraží: ok; slots 14:00 14:25 14:50 15:20, real 14:00 14:25 14:50 15:20 15:50; exact / within 3 / all 6 / 9 / 17; 19 min; typed 19 59 84 109

### 375 Uherské Hradiště-Velehrad-Salaš

About hourly with drift; window 15:30-17:30: 3 out (15:35, 16:25, 17:25) and 2 back (15:35, 16:30); Salaš 6 arrivals / 5 departures 13-19. Timed at the inbound rate, every 120 with 2 slots each way, all exact, 2 buses; 17:25 off. The 16:30 back goes by Velehradská (path check, named).

- **375**, every 120, 2 buses, window 15:30-17:30
  - Uherské Hradiště, autobusové nádraží → Salaš, točna: ok; slots 15:35 16:25, real 15:35 16:25 17:25; exact / within 3 / all 2 / 2 / 14; 35 min; typed 34 84
  - Salaš, točna → Uherské Hradiště, autobusové nádraží: ok; slots 15:35 16:30, real 15:35 16:30; exact / within 3 / all 3 / 3 / 13; 32 min; typed 34 89

### 376 Uherské Hradiště-Kudlovice

One bus about every 85 min (15:00 / 15:35, 16:25 / 16:50, 18:35 / 19:00). Every 90 and 96 miss by 9 to 11 min. Every 480 with the three real rounds, exact, 1 bus (Step 8 bent pattern; no shorter interval passes). The Babice short trips (13:02, 13:15, 14:00) are the same bus earlier: off, stops on the line.

- **376**, every 480, 1 bus, window 15:30-17:30
  - Uherské Hradiště, autobusové nádraží → Kudlovice, Dolina, hájenka: ok; slots 16:25, real 16:25; exact / within 3 / all 3 / 3 / 8; 24 min; typed 94 359 444
  - Kudlovice, Dolina, hájenka → Uherské Hradiště, autobusové nádraží: ok; slots 15:35 16:50, real 15:35 16:50; exact / within 3 / all 3 / 3 / 7; 24 min; typed 119 394 469

### 377 Uherské Hradiště-Traplice-Jankovice

Window 15:30-17:30: out 16:25, 17:20, back 15:47, 16:45. 13:00-19:00 at Jankovice 5 arrive and 3 leave; no vehicle data, so the counts are the reason. Every 120 exact both ways, 2 buses; 13:35, 14:40, 15:10 out off.

- **377**, every 120, 2 buses, window 15:30-17:30
  - Uherské Hradiště, autobusové nádraží → Jankovice, horní konec: ok; slots 16:25 17:20, real 16:25 17:20; exact / within 3 / all 3 / 3 / 9; 33 min; typed 19 84
  - Jankovice, horní konec → Uherské Hradiště, autobusové nádraží: ok; slots 15:47 16:45, real 15:47 16:45; exact / within 3 / all 2 / 4 / 10; 29 min; typed 46 104

### 361 Uherské Hradiště-Břestek-Buchlovice

No repeating minute (UH 13:30 ... 18:25, Buchlovice 13:25 ... 18:10). Window 15:30-17:30: UH 15:35, 16:15, 16:40; Buchlovice 15:40, 16:30, 17:15. The 16:15 goes round Břestek, Chabaně (4 stops nobody else serves; also 13:30 and 14:30), so that road is its own line (361 Chabaně, every 120, 16:15 / 17:15); the plain line every 120 with 15:35, 16:40 / 15:40, 16:30. Both exact, 3 buses together. Passing check EACH WAY at Zlechovská: read at a stop only some trips pass; the off trips are the early afternoon ones at other minutes. Buchlovice, Zahrady is on two trips only: coverage exception.

- **361**, every 120, 2 buses, window 15:30-17:30
  - Uherské Hradiště, autobusové nádraží → Buchlovice, náměstí: ok; slots 15:35 16:40, real 15:35 16:40; exact / within 3 / all 3 / 3 / 19; 26 min; typed 34 99
  - Buchlovice, náměstí → Uherské Hradiště, autobusové nádraží: ok; slots 15:40 16:30, real 15:40 16:30; exact / within 3 / all 3 / 3 / 11; 25 min; typed 39 89
- **361 Chabaně**, every 120, 1 bus, window 15:30-17:30
  - Uherské Hradiště, autobusové nádraží → Buchlovice, náměstí: ok; slots 16:15, real 16:15; exact / within 3 / all 1 / 1 / 2; 37 min; typed 74
  - Buchlovice, náměstí → Uherské Hradiště, autobusové nádraží: ok; slots 17:15, real 17:15; exact / within 3 / all 2 / 2 / 7; 26 min; typed 14

### 360 Uherské Hradiště-Staré Hutě-Koryčany-Střílky

Sparse. The 13:00 to Střílky comes back 14:25 to Buchlovice (14:59) and leaves 1 min later as 361 15:00 to UH (a stop where 360 ends and 361 starts; chain at 1 min). One line 360 + 361 every 480, 1 bus, exact. FEWER on the 361 leg in Step 4: that leg is read with all 361 trips Buchlovice → UH in its window (12:50, 13:25, 14:15), which belong to 361. The 361 16:01 → 360 16:02 to Stupava pair is one trip: off, stops on 900.

- **360 + 361**, every 480, 1 bus, window 12:30-15:30
  - Uherské Hradiště, autobusové nádraží → Střílky, náměstí: ok; slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 3; 52 min; typed 239
  - Střílky, náměstí → Buchlovice, náměstí: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 3; 34 min; typed 324
  - Buchlovice, náměstí → Uherské Hradiště, autobusové nádraží: FEWER; slots 15:00, real 12:50 13:25 14:15 15:00; exact / within 3 / all 1 / 1 / 19; 28 min; typed 359

### 365 Uherské Hradiště-Tučapy-Ořechov

Window 13:40-15:40: out 13:52, 14:30, 14:45, 15:05, 15:30; back 13:40, 14:25, 15:15. At Ořechov 8 arrive and 6 leave 13-19 and the first morning trips start there (no vehicle data). Timed at the inbound rate, every 120, three exact slots each way, 3 buses; 14:45 and 15:30 out off (Step 4 FEWER, outstation). Out stop list by Tučapy (the 14:30 and 15:05 run it; Tučapy has no other line). Kostelany and Polešovice short trips are the passing-check EACH WAY flag: 2 + 2 trips at different minutes, no repeating minute, stops on the line. Polešovice, škola and Staré Město, Bratří Mrštíků: coverage exceptions.

- **365**, every 120, 3 buses, window 13:40-15:40
  - Uherské Hradiště, autobusové nádraží → Ořechov: FEWER; slots 13:52 14:30 15:05, real 13:52 14:30 14:45 15:05 15:30; exact / within 3 / all 5 / 5 / 18; 40 min; typed 4 51 89
  - Ořechov → Uherské Hradiště, autobusové nádraží: ok; slots 13:40 14:25 15:15, real 13:40 14:25 15:15; exact / within 3 / all 5 / 6 / 15; 30 min; typed 14 39 84

### 366 Uherské Hradiště-Boršice-Osvětimany

Window 14:00-16:00: out 14:25, 14:40, 14:50, 15:35; back 14:06, 15:07, 15:40. Inbound rate 3, every 120, exact, 4 buses; 14:50 off. Out by Újezdec (the 14:25 and 15:35 run it; nobody else serves it). Hostějov only on the 15:35 and 13:05: coverage exception. Path check: the 15:35 and 15:07 differ at Staré Město.

- **366**, every 120, 4 buses, window 14:00-16:00
  - Uherské Hradiště, autobusové nádraží → Osvětimany: ok; slots 14:25 14:40 15:35, real 14:25 14:40 14:50 15:35; exact / within 3 / all 6 / 6 / 18; 38 min; typed 34 84 99
  - Osvětimany → Uherské Hradiště, autobusové nádraží: ok; slots 14:06 15:07 15:40, real 14:06 15:07 15:40; exact / within 3 / all 3 / 6 / 15; 37 min; typed 6 39 65

### 175 Uherské Hradiště-Babice-Otrokovice-Kroměříž

No afternoon trip; midday pair UH 9:00 → Kroměříž, Kroměříž 11:00 → UH (the method: a line with no afternoon service is modelled at its daytime pattern). Every 480, window 8:30-12:30, 1 bus. Its morning and evening Otrokovice trips run on roads 185 and 181 serve.

- **175**, every 480, 1 bus, window 8:30-12:30
  - Uherské Hradiště, autobusové nádraží → Kroměříž, autobusové nádraží: ok; slots 9:00, real 9:00; exact / within 3 / all 1 / 1 / 1; 65 min; typed 479
  - Kroměříž, autobusové nádraží → Uherské Hradiště, autobusové nádraží: ok; slots 11:00, real 11:00; exact / within 3 / all 1 / 1 / 2; 80 min; typed 119

### 180 Uherské Hradiště-Březolupy-Zlín

Window 13:00-15:00: UH 13:05, 13:30, 14:15, 14:45; Zlín 13:00, 13:30, 14:10, 14:20, 14:35. 13-19 Zlín sends 11, gets 7. Timed at 4 each way, every 120, exact, 5 buses; Zlín 14:20 off. Passing check EACH WAY at Šarovy: the later trips at other minutes. Three licences (802180 ČSAD BUS UH, 803180 ARRIVA, 804180 ČSAD BUS UH) are one line. Březnice, paseky (two trips): coverage exception.

- **180**, every 120, 5 buses, window 13:00-15:00
  - Uherské Hradiště, autobusové nádraží → Zlín, autobusové nádraží: ok; slots 13:05 13:30 14:15 14:45, real 13:05 13:30 14:15 14:45; exact / within 3 / all 6 / 6 / 20; 46 min; typed 4 29 74 104
  - Zlín, autobusové nádraží → Uherské Hradiště, autobusové nádraží: ok; slots 13:00 13:30 14:10 14:35, real 13:00 13:30 14:10 14:20 14:35; exact / within 3 / all 9 / 9 / 24; 45 min; typed 29 69 94 119

### 181 Uherské Hradiště-Topolná-Zlín

Two afternoon buses: UH 12:15 → Zlín 13:24, back 14:15 → UH 15:25; Zlín 12:55 → UH 13:55, back 14:30 → Zlín 15:30. Every 480 with all four real trips, 2 buses, exact. Five Zlín stops (Malenovice, Louky, Zahradnická) only on 181.

- **181**, every 480, 2 buses, window 12:00-16:00
  - Uherské Hradiště, autobusové nádraží → Zlín, autobusové nádraží: ok; slots 12:15, real 12:15; exact / within 3 / all 1 / 1 / 4; 69 min; typed 194
  - Zlín, autobusové nádraží → Uherské Hradiště, autobusové nádraží: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 5; 70 min; typed 314
  - Zlín, autobusové nádraží → Uherské Hradiště, autobusové nádraží: ok; slots 12:55, real 12:55; exact / within 3 / all 1 / 1 / 2; 60 min; typed 234
  - Uherské Hradiště, autobusové nádraží → Zlín, autobusové nádraží: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 2; 60 min; typed 329

### 185 Uherské Hradiště-Topolná-Otrokovice

UH – Otrokovice through trips: out 13:35, 14:45, back 15:00, 17:05, 18:05; every 480 with 13:35 / 14:45 and 15:00 / 17:05, 2 buses, window 13:00-17:30. Read at Kvítkovice (the 14:45 ends at the railway station, which the 13:35 does not pass; branch check SLOT-BRANCH, named on the card). The Bílovice – Otrokovice short trips are run by buses of 385, 382 and 380 that change number at Bílovice (see 385). Passing check EACH WAY at Topolná: those short trips and the 12:40 / 13:50 Štěrkoviště pair.

- **185**, every 480, 2 buses, window 13:00-17:30
  - Uherské Hradiště, autobusové nádraží → Otrokovice, Baťov, autobusové nádraží: ok; slots 13:35 14:45, real 13:35 14:45; exact / within 3 / all 2 / 2 / 8; 53 min; typed 274 344
  - Otrokovice, Baťov, autobusové nádraží → Uherské Hradiště, autobusové nádraží: ok; slots 15:00 17:05, real 13:55 15:00 17:05; exact / within 3 / all 2 / 2 / 7; 56 min; typed 4 359

### 385 Bílovice-Velký Ořechov

At Bílovice 385 and 185 swap buses all afternoon: 385 in 13:12, 185 out 13:20; 185 in 14:47, 385 out 14:55; 385 in 16:24, 185 out 16:28; 185 in 16:41, 385 out 16:45 (4-8 min, a stop where both lines end; 385 4 arrivals / 2 departures, 185 3 / 4). One line 385 + 185 every 480 with the first round (VO 12:52, Bílovice 13:20 → Otrokovice, back 14:15, Bílovice 14:55 → VO) and the VO 16:05 / Bílovice 16:45 pair, 1 bus, all six trips exact. Step 4 FEWER on the two 185 legs: read at Bílovice they count the UH through trips of 185, which are typed on 185. Částkov short trips off (passing check ONE WAY).

- **385 + 185**, every 480, 1 bus, window 12:30-17:30
  - Velký Ořechov, autobusová stanice → Bílovice: ok; slots 12:52, real 12:52; exact / within 3 / all 1 / 1 / 4; 20 min; typed 231
  - Bílovice → Otrokovice, Baťov, autobusové nádraží: FEWER; slots 13:20, real 13:08 13:20 13:57 16:28; exact / within 3 / all 1 / 1 / 10; 27 min; typed 259
  - Otrokovice, Baťov, autobusové nádraží → Bílovice: FEWER; slots 14:15, real 13:55 14:15 15:00 17:05; exact / within 3 / all 1 / 1 / 10; 32 min; typed 314
  - Bílovice → Velký Ořechov, autobusová stanice: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 2 / 3; 22 min; typed 354
  - Velký Ořechov, autobusová stanice → Bílovice: ok; slots 16:05, real 16:05 16:45; exact / within 3 / all 1 / 1 / 3; 19 min; typed 424
  - Bílovice → Velký Ořechov, autobusová stanice: ok; slots 16:45, real 16:45; exact / within 3 / all 1 / 1 / 3; 20 min; typed 464

### 380 Uherské Hradiště-Březolupy-Zlámanec

Busiest two hours 14:30-16:30 (the anchor rule moved it to 16:00, where only two out and one back run): UH 14:35, 15:10 out; Zlámanec 15:20 to UH and 15:50 to Bílovice (read at Bílovice). Every 120, each trip typed with its own running time, 2 buses. The 18:10 Zlámanec → Bílovice bus runs on at 18:30 as 185 (once). Svárov and Svárov, paseky only on 380.

- **380**, every 120, 2 buses, window 14:30-16:30
  - Uherské Hradiště, autobusové nádraží → Zlámanec: ok; slots 14:35, real 14:35 16:05; exact / within 3 / all 1 / 1 / 2; 43 min; typed 94
  - Zlámanec → Uherské Hradiště, autobusové nádraží: ok; slots 15:20, real 15:20; exact / within 3 / all 1 / 1 / 5; 34 min; typed 19
  - Uherské Hradiště, autobusové nádraží → Zlámanec: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 3; 37 min; typed 9
  - Zlámanec → Uherské Hradiště, autobusové nádraží: ok; slots 15:50, real 15:20 15:50; exact / within 3 / all 1 / 1 / 8; 34 min; typed 49

### 381 Uherské Hradiště-Nedachlebice-Zlámanec

Six afternoon trips at no repeating minute; every stop is on 380, 382, 385 + 185 or 185: listed (Step 8). Its 14:05 from Bílovice, točna is the 382 bus (13:25 from Uherský Brod arrives 14:01): on 382 + 381.


### 382 Uherské Hradiště-Bílovice-Uherský Brod

Sparse, six stops nobody else serves (Prakšice, Pašovice, Maršov). The 13:25 from Uherský Brod ends at Bílovice, točna 14:01, a 381 leaves there 14:05 to UH, and a 382 leaves UH 15:00 back to Uherský Brod: one bus (chain at 4 and 25 min). One line 382 + 381 every 480, 1 bus. The 15:05 Uherský Brod → Bílovice runs on at 15:35 as 185 (0 min, once): off, a sentence on the card.

- **382 + 381**, every 480, 1 bus, window 13:00-16:00
  - Uherský Brod, dopravní terminál → Bílovice, točna: ok; slots 13:25, real 13:25; exact / within 3 / all 1 / 1 / 1; 36 min; typed 264
  - Bílovice, točna → Uherské Hradiště, autobusové nádraží: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 1; 30 min; typed 304
  - Uherské Hradiště, autobusové nádraží → Uherský Brod, dopravní terminál: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 3; 43 min; typed 359

### 350 Uherské Hradiště-Veletiny-Uherský Brod

Sparse: UH 14:05 → Uherský Brod, back 15:00 (Veletiny, kaplička has only this line). Every 480, exact, 1 bus.

- **350**, every 480, 1 bus, window 13:40-15:40
  - Uherské Hradiště, autobusové nádraží → Uherský Brod, dopravní terminál: ok; slots 14:05, real 14:05; exact / within 3 / all 2 / 2 / 5; 35 min; typed 304
  - Uherský Brod, dopravní terminál → Uherské Hradiště, autobusové nádraží: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 5; 35 min; typed 359

### 351 Uherské Hradiště-Vlčnov-Uherský Brod

Three services. (1) UH – Vlčnov, horní konec: one bus every ~105 min (14:45 / 15:40, 16:30 / 17:20, 18:15 / 19:15); every 96 and 120 miss by 9 to 15 min, so every 480 with the three rounds, exact, 1 bus. (2) The 13:55 and 15:00 to Popovice run on to Kunovice, Let (14:25, 15:30) and on as 356 at 14:40 and 15:45, the minute they arrive (Let: 351 only arrives, 356 leaves): 351 + 356 every 480, 1 bus (lay 0 at Let). (3) The UH – Uherský Brod through trips (13:08, 15:05, back 14:20) have no stop that 351, 350 and 353 do not serve: listed (Step 8), no line. The Uherský Brod – Vlčnov shorts are 353 buses (see 353). Podolí, U žlebu / U Zvonice on the Popovice trips. Passing check EACH WAY at Vlčnov, dolní konec: the listed through trips (13:08, 15:05, 14:20), the 353 buses' 14:45 and 16:15 shorts and the 15:50 to Dolní Němčí, all at different minutes.

- **351**, every 480, 1 bus, window 14:20-16:20
  - Uherské Hradiště, autobusové nádraží → Vlčnov, horní konec: ok; slots 14:45, real 14:45 15:50; exact / within 3 / all 3 / 3 / 9; 30 min; typed 74 344 449
  - Vlčnov, horní konec → Uherské Hradiště, autobusové nádraží: ok; slots 15:40, real 15:40; exact / within 3 / all 4 / 4 / 8; 30 min; typed 19 134 399
- **351 + 356**, every 480, 1 bus, window 13:30-16:30
  - Uherské Hradiště, autobusové nádraží → Popovice: ok; slots 13:55 15:00, real 13:55 15:00 15:50; exact / within 3 / all 2 / 2 / 10; 25 min; typed 294 359
  - Popovice → Kunovice, Let: ok; slots 14:25 15:30, real 14:25 15:30; exact / within 3 / all 2 / 2 / 3; 15 min; typed 324 389
  - Kunovice, Let → Uherské Hradiště, autobusové nádraží: ok; slots 14:40 15:45, real 14:20 14:40 15:45; exact / within 3 / all 2 / 2 / 10; 15 min; typed 339 404

### 353 Hluk-Vlčnov-Uherský Brod

Uherský Brod-based, no repeating minute. (a) A bus that comes to Vlčnov as 353 leaves 1 min later as 351 to Uherský Brod: 14:36 / 14:37 at křižovatka and 17:37 / 17:38 at sokolovna (where 353 only arrives and 351 only leaves). 353 + 351 every 180 (UB 14:15 / 17:15, back 14:38 / 17:38), 1 bus, window 16:30-18:30; the 14:38 stands for the real 14:37 from Vlčnov, křižovatka by Vlčnovská (a slot 1 min off at another stop: approximate, on the card). (b) Veletiny: UB 14:50, 15:33 out (they go on to Vlčnov), back 13:52 and 15:10 at Veletiny; every 120, 1 bus. (c) The Hluk trips (UB 15:03; Hluk 13:02, 14:27, 15:27) have no stop that 351, 355 and 356 do not serve: listed (Step 8), no line. The 346 13:55 from Uherský Brod goes on from Hluk at 14:27 as 353 (2 min, once in the afternoon): a sentence. Off: Veletiny 16:35 / 16:52, 18:25 / 18:43, Hluk 13:02, 14:27, Vlčnov 13:00, 13:35. Passing check EACH WAY at Vlčnov, sokolovna: the listed Hluk trips, the 13:00 from Vlčnov, and the 14:50 and 15:33, which are typed on the Veletiny leg and run on to Vlčnov beyond the modelled end.

- **353**, every 120, 1 bus, window 13:40-15:40
  - Uherský Brod, dopravní terminál → Veletiny, křižovatka: ok; slots 14:50 15:33, real 14:15 14:50 15:33; exact / within 3 / all 2 / 2 / 13; 14 min; typed 32 109
  - Veletiny, křižovatka → Uherský Brod, dopravní terminál: ok; slots 13:52 15:10, real 13:52 15:10; exact / within 3 / all 3 / 7 / 11; 14 min; typed 9 51
- **353 + 351**, every 180, 1 bus, window 16:30-18:30
  - Uherský Brod, dopravní terminál → Vlčnov, sokolovna: ok; slots 17:15, real 17:15; exact / within 3 / all 2 / 2 / 10; 22 min; typed 74
  - Vlčnov, sokolovna → Uherský Brod, dopravní terminál: ok; slots 17:38, real 17:38; exact / within 3 / all 1 / 1 / 4; 11 min; typed 97

### 346 Uherský Brod-Nivnice-Hluk

Three afternoon trips; stops all on 340, 345, 352, 353: listed. Its 13:55 bus goes on as 353 at 14:27 (2 min) and the 15:56 from Hluk is the 356 bus that arrived 15:55 (1 min), and goes on from Dolní Němčí as 352 at 16:15: single trips, sentences on the cards.


### 352 Uherské Hradiště-Hluk-Strání,Květná

Nine afternoon trips on four ends (Hluk, Autopal; Dolní Němčí; Strání), no repeating minute, no stop of its own (Hluk on 353/356, Strání road on 342). Every 480 with the Dolní Němčí round (14:15 / 15:25), exact, 1 bus. Passing check EACH WAY at garáže ČSAD: the other trips, at other minutes and ends.

- **352**, every 480, 1 bus, window 14:00-16:00
  - Uherské Hradiště, autobusové nádraží → Dolní Němčí, rozcestí 1.0: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 1; 37 min; typed 314
  - Dolní Němčí, rozcestí 1.0 → Uherské Hradiště, autobusové nádraží: ok; slots 15:25, real 15:25; exact / within 3 / all 1 / 1 / 2; 35 min; typed 384

### 355 Uherské Hradiště-Horní Němčí-Boršice u Blatnice

Window 13:30-15:30: out 13:45, 14:20, 14:50; back 14:15, 14:55. At Boršice 7 arrive, 5 leave 13-19. Inbound rate, every 120 with 13:45 / 14:20 and 14:15 / 14:55, exact, 3 buses; 14:50 off. Horní Němčí trips (16:15, 17:15, 18:23) off, stops on 345. Dolní Němčí, škola is on the 345 line now (its 13:33).

- **355**, every 120, 3 buses, window 13:30-15:30
  - Uherské Hradiště, autobusové nádraží → Boršice u Blatnice, pošta: ok; slots 13:45 14:20, real 13:45 14:20 14:50; exact / within 3 / all 2 / 3 / 12; 52 min; typed 44 79
  - Boršice u Blatnice, pošta → Uherské Hradiště, autobusové nádraží: ok; slots 14:15 14:55, real 14:15 14:55; exact / within 3 / all 3 / 3 / 12; 45 min; typed 74 114

### 356 Uherské Hradiště-Ostrožská Lhota-Dolní Němčí

Hluk trips: two buses each do one early round (13:15 / 14:10, 14:25 / 15:15); every 480 with both, exact, 2 buses. Ostrožská Lhota (3 stops) and Ostrožská Nová Ves, ZD only on 356: on this line. Let trips 14:40 and 15:45 are 351 buses (on 351 + 356). Passing check EACH WAY at garáže ČSAD: the other Let shuttles and Hluk trips at other minutes.

- **356**, every 480, 2 buses, window 13:00-16:00
  - Uherské Hradiště, autobusové nádraží → Hluk, Autopal: ok; slots 13:15 14:25, real 13:15 14:25; exact / within 3 / all 3 / 3 / 5; 44 min; typed 254 324
  - Hluk, Autopal → Uherské Hradiště, autobusové nádraží: ok; slots 14:10 15:15, real 14:10 15:15; exact / within 3 / all 2 / 2 / 5; 40 min; typed 309 374

### 956 Staré Město-Uherské Hradiště-Uherský Ostroh-Veselí nad Moravou

Veselí :25 hourly (14:25 ... 17:25 exact); UH drifts 55 min (13:40, 14:25, 15:20, 16:15, 17:20, 18:10): every 60 fails Step 4 at UH (15:20 exact, 14:25 and 16:15 5 min off). Every 120 with UH 15:20 / 16:15 (odd :20, even :15) and Veselí 14:25 / 15:25 passes both ways, 2 buses. Uherský Ostroh short trips off.

- **956**, every 120, 2 buses, window 14:20-16:20
  - Uherské Hradiště, autobusové nádraží → Veselí nad Moravou, železniční stanice: ok; slots 15:20 16:15, real 14:25 15:20 16:15; exact / within 3 / all 4 / 4 / 14; 39 min; typed 19 74
  - Veselí nad Moravou, železniční stanice → Uherské Hradiště, autobusové nádraží: ok; slots 14:25 15:25, real 14:25 15:25; exact / within 3 / all 4 / 4 / 13; 37 min; typed 24 84

### 900 Staré Hutě-Koryčany-Kyjov

One bus every ~110 min Staré Hutě – Kyjov (13:30 / 14:35, 15:45 / 16:25, 17:05 / 18:30). Every 480 with the three rounds, each trip with its own stops and running time (the turn at Kyjov is 2 min on the 16:23 / 16:25), 1 bus, window 13:00-19:00 so that every slot is tested. Mouchnice and Nemotice have only the 15:08 / 15:24 round from Koryčany, závod: own line every 480, 1 bus. The Koryčany – Kyjov short trips are the passing-check EACH WAY flag: no repeating minute, stops on the line. M row 801900/6 → 771270 at Koryčany is at 6:54 (morning): not modelled.

- **900**, every 480, 1 bus, window 13:00-19:00
  - Staré Hutě, Obecní úřad → Kyjov, autobusová stanice: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 2; 44 min; typed 269
  - Kyjov, autobusová stanice → Staré Hutě, Obecní úřad: ok; slots 14:35, real 14:35; exact / within 3 / all 2 / 2 / 4; 43 min; typed 334
  - Staré Hutě, Obecní úřad → Kyjov, autobusová stanice: ok; slots 15:45, real 15:45; exact / within 3 / all 1 / 1 / 2; 38 min; typed 404
  - Kyjov, autobusová stanice → Staré Hutě, Obecní úřad: ok; slots 16:25, real 16:25; exact / within 3 / all 1 / 1 / 1; 37 min; typed 444
  - Staré Hutě, Obecní úřad → Kyjov, autobusová stanice: ok; slots 17:05, real 17:05; exact / within 3 / all 1 / 1 / 1; 44 min; typed 4
  - Kyjov, autobusová stanice → Staré Hutě, Obecní úřad: ok; slots 18:30, real 18:30; exact / within 3 / all 2 / 2 / 2; 44 min; typed 89
- **900 Nemotice**, every 480, 1 bus, window 14:45-16:00
  - Koryčany, závod → Nemotice, železniční stanice: ok; slots 15:08, real 15:08; exact / within 3 / all 1 / 1 / 1; 10 min; typed 367
  - Nemotice, železniční stanice → Koryčany, náměstí: ok; slots 15:24, real 15:24; exact / within 3 / all 1 / 1 / 1; 10 min; typed 383
  - Koryčany, náměstí → Koryčany, závod: not timed (empty)

### 320 Uherský Brod,Újezdec-Uherský Brod,Havřice-Nivnice

One bus every ~50 min Újezdec station – Havřice (14:55 / 15:25 ... 17:45 / 18:25). Every 48 misses 15:50 by 7 min; every 480 with four rounds, exact, 1 bus. UB, Močidla only on one trip: coverage exception; Osvoboditelů is on 321. Passing check EACH WAY: the bus terminal short trips.

- **320**, every 480, 1 bus, window 15:30-17:30
  - Uherský Brod, Újezdec, železniční stanice → Uherský Brod, Havřice: ok; slots 15:50 16:40, real 15:50 16:40; exact / within 3 / all 4 / 4 / 12; 22 min; typed 44 354 409 459
  - Uherský Brod, Havřice → Uherský Brod, Újezdec, železniční stanice: ok; slots 16:15 17:05, real 16:15 17:05; exact / within 3 / all 4 / 4 / 12; 20 min; typed 4 84 384 434

### 321 Uherský Brod,Slovácké strojírny-Uherský Brod,poliklinika-Nivnice

Town line of Uherský Brod, 8 afternoon trips; Osvoboditelů is on 6 of them and on no other line, so the line is kept. One bus runs 13:05, 13:43, 15:05, 15:35 and 16:15 in turn (empty terminal → Slovácké strojírny before the 15:35): every 480, 1 bus, exact. The 14:38 is the 345 bus (14:33 at Slovácké strojírny, 5 min): off, a sentence. Passing check EACH WAY: the 14:38 and the evening pair.

- **321**, every 480, 1 bus, window 13:00-16:45
  - Uherský Brod, dopravní terminál → Uherský Brod, Slovácké strojírny: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 3; 23 min; typed 244
  - Uherský Brod, Slovácké strojírny → Uherský Brod, dopravní terminál: ok; slots 13:43, real 13:43 14:38; exact / within 3 / all 1 / 2 / 4; 29 min; typed 282
  - Uherský Brod, dopravní terminál → Uherský Brod, dopravní terminál: ok; slots 15:05, real 13:52 15:05; exact / within 3 / all 1 / 1 / 5; 17 min; typed 364
  - Uherský Brod, dopravní terminál → Uherský Brod, Slovácké strojírny: not timed (empty)
  - Uherský Brod, Slovácké strojírny → Uherský Brod, dopravní terminál: ok; slots 15:35, real 15:35; exact / within 3 / all 1 / 1 / 2; 21 min; typed 394
  - Uherský Brod, dopravní terminál → Uherský Brod, dopravní terminál: ok; slots 16:15, real 15:42 16:15; exact / within 3 / all 1 / 1 / 2; 19 min; typed 434

### 323 Uherský Brod,dopravní terminál-Uherský Brod,Dům kultury-Uherský Brod,sídliště Olšava-Uherský Brod,dopravní terminál-Nivnice

323 and 322 are one bus: 323 13:00 back 13:30, 322 13:30 (0 min), back 13:55, 323 14:05. One line every 480, 1 bus, exact; Na Chmelnici is only on 323.

- **323 + 322**, every 480, 1 bus, window 12:45-14:45
  - Uherský Brod, dopravní terminál → Uherský Brod, dopravní terminál: ok; slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 2; 30 min; typed 239
  - Uherský Brod, dopravní terminál → Uherský Brod, dopravní terminál: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 4; 25 min; typed 269
  - Uherský Brod, dopravní terminál → Uherský Brod, dopravní terminál: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 2; 34 min; typed 304

### 322 Uherský Brod,,dopravní terminál-Uherský Brod,sídliště Olšava-Uherský Brod,Dům kultury-Uherský Brod,dopravní terminál-Nivnice

On 323 + 322.


### 330 Uherský Brod-Starý Hrozenkov-Vyškovec/Vápenice

Starý Hrozenkov – Vyškovec is shared with 397. Every 397 trip that reaches Vyškovec goes on as 330 to Uherský Brod 1-5 min later (5:15, 9:28, 11:00, 12:51, 15:54), and 330 buses run the evening 397 shuttles (16:51 / 17:00, 17:56 / 18:00). Three lines follow the three afternoon buses as they run: 330 (UB 13:45 / Vyškovec 14:30), 330 + 397 (UB 15:00 – Vápenice – Starý Hrozenkov 15:46 – as 397 to Vyškovec – 15:54 back as 330), 330 + 397 Vyškovec (UB 16:15 – Vyškovec – two 397 / 330 shuttles – Vápenice 18:15 – UB). Each every 480, 1 bus, all trips exact. Off: UB 15:45 and 18:30 to Starý Hrozenkov, 19:15 back, and the 12:51 (a 397 bus from Bojkovice; its 397 half is off on 397). M rows 802395/5, 7 → 802330/14, 18 at Komňa, Nový dvůr are at 6:44 and 8:15: not afternoon. Bánov, obecní úřad (one evening trip): coverage exception.

- **330**, every 480, 1 bus, window 13:00-15:30
  - Uherský Brod, dopravní terminál → Vyškovec: ok; slots 13:45, real 13:45; exact / within 3 / all 2 / 2 / 2; 40 min; typed 284
  - Vyškovec → Uherský Brod, dopravní terminál: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 4; 43 min; typed 329
- **330 + 397**, every 480, 1 bus, window 14:45-16:45
  - Uherský Brod, dopravní terminál → Vápenice, točna: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 2; 38 min; typed 359
  - Vápenice, točna → Starý Hrozenkov, kulturní dům: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 4; 5 min; typed 399
  - Starý Hrozenkov, kulturní dům → Vyškovec: ok; slots 15:46, real 15:46; exact / within 3 / all 1 / 1 / 6; 7 min; typed 405
  - Vyškovec → Uherský Brod, dopravní terminál: ok; slots 15:54, real 15:54; exact / within 3 / all 1 / 1 / 3; 41 min; typed 413
- **330 + 397 Vyškovec**, every 480, 1 bus, window 16:00-18:30
  - Uherský Brod, dopravní terminál → Vyškovec: ok; slots 16:15, real 16:15; exact / within 3 / all 1 / 1 / 1; 36 min; typed 434
  - Vyškovec → Starý Hrozenkov, kulturní dům: ok; slots 17:00, real 17:00; exact / within 3 / all 1 / 1 / 2; 7 min; typed 479
  - Starý Hrozenkov, kulturní dům → Vyškovec: ok; slots 17:50, real 16:45 17:50; exact / within 3 / all 1 / 1 / 5; 6 min; typed 49
  - Vyškovec → Starý Hrozenkov, kulturní dům: ok; slots 18:00, real 18:00; exact / within 3 / all 1 / 1 / 1; 6 min; typed 59
  - Starý Hrozenkov, kulturní dům → Vápenice, Obecní úřad: ok; slots 18:10, real 18:10; exact / within 3 / all 1 / 1 / 7; 4 min; typed 69
  - Vápenice, Obecní úřad → Uherský Brod, dopravní terminál: ok; slots 18:15, real 18:15; exact / within 3 / all 1 / 1 / 2; 42 min; typed 74

### 331 Uherský Brod-Lopeník-Březová

At Olšovec the 331 buses go on as 341 (13:03 / 13:10, 14:24 / 14:25; 341 has no other bus in). One line 331 + 341 every 480 follows that bus: Bystřice 14:08 → Olšovec → 341 14:25 to UB → 341 15:00 back → 331 15:55 to Bystřice and 16:36 back → empty 300 m to Bystřice, zvonice; 1 bus, exact. Second line 331 UB 15:05 through Lopeník (6 stops only on 331) – Olšovec, back 18:30; every 480, 1 bus. 17:25 off.

- **331 + 341**, every 480, 1 bus, window 13:45-17:00
  - Bystřice pod Lopeníkem, zvonice → Březová, Olšovec: ok; slots 14:08, real 14:08 15:27; exact / within 3 / all 1 / 1 / 3; 16 min; typed 307
  - Březová, Olšovec → Uherský Brod, dopravní terminál: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 2; 30 min; typed 324
  - Uherský Brod, dopravní terminál → Březová, Olšovec: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 2; 35 min; typed 359
  - Březová, Olšovec → Bystřice pod Lopeníkem, horní zastávka: ok; slots 15:55, real 15:55; exact / within 3 / all 1 / 1 / 6; 17 min; typed 414
  - Bystřice pod Lopeníkem, horní zastávka → Březová, Olšovec: ok; slots 16:36, real 16:36; exact / within 3 / all 1 / 1 / 9; 16 min; typed 455
  - Březová, Olšovec → Bystřice pod Lopeníkem, zvonice: not timed (empty)
- **331**, every 480, 1 bus, window 15:00-19:00
  - Uherský Brod, dopravní terminál → Březová, Olšovec: ok; slots 15:05, real 15:05 17:25; exact / within 3 / all 1 / 1 / 9; 38 min; typed 364
  - Březová, Olšovec → Uherský Brod, dopravní terminál: ok; slots 18:30, real 18:30; exact / within 3 / all 1 / 1 / 6; 33 min; typed 89

### 341 Uherský Brod-Nivnice-Březová-Strání,Květná

On 331 + 341; 13:10 off. Březová and Volenov stops only on 341 are on that line.


### 333 Uherský Brod-Bánov-Suchá Loz-Nivnice-Uherský Brod

333 out to Suchá Loz comes back as 343 the same way through Bánov, 1-4 min later (12:21 / 12:25, 15:31 / 15:35 at Volenov, 17:38 / 17:40), and the 13:55 goes round through Nivnice. One bus all afternoon: 333 + 343 every 480 (13:55 ring, 15:10 / 15:39, 17:18 / 17:40), exact, 1 bus. The 15:35 is read at Suchá Loz (15:39), 4 min after it starts at Volenov. Off: 343 14:15 the other way round, Bánov short trips, 16:15 to Volenov.

- **333 + 343**, every 480, 1 bus, window 13:30-18:30
  - Uherský Brod, dopravní terminál → Uherský Brod, dopravní terminál: ok; slots 13:55, real 13:55; exact / within 3 / all 1 / 1 / 2; 45 min; typed 294
  - Uherský Brod, dopravní terminál → Suchá Loz: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 2; 18 min; typed 369
  - Suchá Loz → Uherský Brod, dopravní terminál: ok; slots 15:39, real 15:39; exact / within 3 / all 1 / 1 / 3; 17 min; typed 398
  - Uherský Brod, dopravní terminál → Suchá Loz: ok; slots 17:18, real 16:15 17:18; exact / within 3 / all 1 / 1 / 3; 18 min; typed 17
  - Suchá Loz → Uherský Brod, dopravní terminál: ok; slots 17:40, real 17:40; exact / within 3 / all 1 / 1 / 1; 17 min; typed 39

### 343 Uherský Brod-Nivnice-Suchá Loz-Bánov-Uherský Brod

On 333 + 343.


### 340 Uherský Brod-Korytná-Strání,Květná

One bus every ~75 min UB – Korytná (13:50 / 14:20 ... 18:25 / 18:47), turning at Korytná in 1-4 min. Every 72 and 80 drift 5 to 13 min by 16:20. Every 480 with all five rounds, each trip with its own running time, 1 bus. Strání through trips (14:40, 15:20, 14:15 back) off, stops on 342 (passing check ONE WAY).

- **340**, every 480, 1 bus, window 13:30-19:00
  - Uherský Brod, dopravní terminál → Korytná, horní konec: ok; slots 13:50, real 13:50; exact / within 3 / all 1 / 1 / 4; 26 min; typed 289
  - Korytná, horní konec → Uherský Brod, dopravní terminál: ok; slots 14:20, real 14:20 14:30; exact / within 3 / all 1 / 1 / 7; 25 min; typed 319
  - Uherský Brod, dopravní terminál → Korytná, horní konec: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 2; 24 min; typed 364
  - Korytná, horní konec → Uherský Brod, dopravní terminál: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 3; 23 min; typed 389
  - Uherský Brod, dopravní terminál → Korytná, horní konec: ok; slots 16:20, real 16:20; exact / within 3 / all 2 / 2 / 2; 22 min; typed 439
  - Korytná, horní konec → Uherský Brod, dopravní terminál: ok; slots 16:45, real 16:45; exact / within 3 / all 1 / 1 / 2; 22 min; typed 464
  - Uherský Brod, dopravní terminál → Korytná, horní konec: ok; slots 17:22, real 17:22; exact / within 3 / all 1 / 1 / 1; 22 min; typed 21
  - Korytná, horní konec → Uherský Brod, dopravní terminál: ok; slots 17:47, real 17:47; exact / within 3 / all 1 / 1 / 1; 23 min; typed 46
  - Uherský Brod, dopravní terminál → Korytná, horní konec: ok; slots 18:25, real 18:25; exact / within 3 / all 1 / 1 / 4; 20 min; typed 84
  - Korytná, horní konec → Uherský Brod, dopravní terminál: ok; slots 18:47, real 18:47; exact / within 3 / all 1 / 1 / 3; 18 min; typed 106

### 342 Uherský Brod-Slavkov-Strání,Květná

UB 13:33, 15:05, 16:30, 17:30; Strání 13:50, 15:50, 18:10. Every 480 with 15:05 / 15:50 and 16:30 / 18:10, 2 buses. The 13:33 bus goes back from Strání at 14:15 as 340 (2 min, once): a sentence.

- **342**, every 480, 2 buses, window 15:30-17:30
  - Uherský Brod, dopravní terminál → Strání, Květná: ok; slots 16:30, real 16:30; exact / within 3 / all 2 / 2 / 9; 38 min; typed 364 449
  - Strání, Květná → Uherský Brod, dopravní terminál: ok; slots 15:50, real 15:50; exact / within 3 / all 2 / 2 / 9; 41 min; typed 69 409

### 345 Uherský Brod-Horní Němčí

UB 13:33, 14:40, 15:50; Horní Němčí 14:13, 15:15, 16:25 (read at Slavkov). The 14:13 ends at Slovácké strojírny 14:33 and that bus goes on as 321 at 14:38, so the 14:40 is a second bus. Every 480 with the three rounds, each out trip with its own stops, 2 buses. Dolní Němčí, škola is on its 13:33.

- **345**, every 480, 2 buses, window 13:00-17:00
  - Uherský Brod, dopravní terminál → Horní Němčí, točna: ok; slots 13:33, real 13:33; exact / within 3 / all 1 / 1 / 4; 37 min; typed 272
  - Horní Němčí, točna → Uherský Brod, dopravní terminál: ok; slots 14:13, real 14:13; exact / within 3 / all 1 / 1 / 5; 29 min; typed 312
  - Uherský Brod, dopravní terminál → Horní Němčí, točna: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 3; 27 min; typed 339
  - Horní Němčí, točna → Uherský Brod, dopravní terminál: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 3; 32 min; typed 374
  - Uherský Brod, dopravní terminál → Horní Němčí, točna: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 3; 29 min; typed 409
  - Horní Němčí, točna → Uherský Brod, dopravní terminál: ok; slots 16:25, real 16:25; exact / within 3 / all 1 / 1 / 3; 32 min; typed 444

### 390 Uherský Brod-Rudice-Bojkovice

One bus runs a long afternoon chain, each trip leaving where the last ended within 1-5 min: Šumice 13:05 → Rudice 13:25 → Bojkovice 13:55 → Nezdenice 14:35 → Rudice 15:03 → Bojkovice station, empty to Zeveta, 16:08 → Rudice 16:35 → UB 17:20 → Rudice 17:50 → UB, empty back to Šumice. One line every 480, ten trips, 1 bus. Step 4 FEWER on the legs from Šumice and Nezdenice: read there they count trips that pass those stops, typed on other legs of the round or off the pattern. The second bus (UB 13:35, Bojkovice 14:20, UB 15:05) is off.

- **390**, every 480, 1 bus, window 13:00-18:30
  - Šumice, škola → Rudice, točna: FEWER; slots 13:05, real 13:05 15:17 17:29; exact / within 3 / all 1 / 1 / 5; 19 min; typed 244
  - Rudice, točna → Bojkovice, Zeveta: ok; slots 13:25, real 13:25; exact / within 3 / all 1 / 1 / 4; 25 min; typed 264
  - Bojkovice, Zeveta → Nezdenice, železniční stanice: ok; slots 13:55, real 13:55 16:08; exact / within 3 / all 1 / 1 / 4; 14 min; typed 294
  - Nezdenice, železniční stanice → Rudice, točna: FEWER; slots 14:35, real 13:13 14:35 16:24 17:38; exact / within 3 / all 1 / 1 / 11; 10 min; typed 334
  - Rudice, točna → Bojkovice, železniční stanice: ok; slots 15:03, real 13:25 15:03; exact / within 3 / all 1 / 1 / 5; 16 min; typed 362
  - Bojkovice, železniční stanice → Bojkovice, Zeveta: not timed (empty)
  - Bojkovice, Zeveta → Rudice, točna: ok; slots 16:08, real 16:08; exact / within 3 / all 1 / 1 / 3; 26 min; typed 427
  - Rudice, točna → Uherský Brod, dopravní terminál: ok; slots 16:35, real 16:35; exact / within 3 / all 1 / 1 / 2; 25 min; typed 454
  - Uherský Brod, dopravní terminál → Rudice, točna: ok; slots 17:20, real 15:05 17:20; exact / within 3 / all 1 / 1 / 4; 28 min; typed 19
  - Rudice, točna → Uherský Brod, dopravní terminál: ok; slots 17:50, real 17:50; exact / within 3 / all 1 / 1 / 1; 25 min; typed 49
  - Uherský Brod, dopravní terminál → Šumice, škola: not timed (empty)

### 391 Bojkovice-Luhačovice

One bus: Bojkovice 14:30 → Luhačovice, 15:40 back, 16:35 to Přečkovice (only 391) and 16:50 back, 17:20 → Luhačovice, 18:17 back (ends at u lékárny). Every 480, six trips, 1 bus. Step 4 FEWER on the Přečkovice legs: the Luhačovice trips pass Přečkovice and are typed on their own legs. 13:40 / 13:50 off (another bus).

- **391**, every 480, 1 bus, window 14:00-18:30
  - Bojkovice, Zeveta → Luhačovice, autobusová stanice: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 5; 29 min; typed 329
  - Luhačovice, autobusová stanice → Bojkovice, Zeveta: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 7; 29 min; typed 399
  - Bojkovice, Zeveta → Bojkovice, Přečkovice: FEWER; slots 16:35, real 14:30 16:35 17:20; exact / within 3 / all 2 / 2 / 9; 12 min; typed 454
  - Bojkovice, Přečkovice → Bojkovice, Zeveta: FEWER; slots 16:50, real 14:05 15:55 16:50; exact / within 3 / all 1 / 1 / 9; 11 min; typed 469
  - Bojkovice, Zeveta → Luhačovice, autobusová stanice: ok; slots 17:20, real 17:20; exact / within 3 / all 1 / 1 / 3; 28 min; typed 19
  - Luhačovice, autobusová stanice → Bojkovice, Zeveta: ok; slots 18:17, real 15:40 18:17; exact / within 3 / all 1 / 1 / 8; 30 min; typed 76

### 395 Bojkovice-Komňa-Vyškovec

One bus 14:37 – 19:47: Komňa, on to Hribovny, back, Hribovny again, back, Komňa twice (turns 0-28 min). Every 480, nine trips, exact, 1 bus. Step 4 FEWER on Komňa → Bojkovice: the Hribovny trips pass Komňa, typed on their own legs. The early Komňa shuttles (13:15, 13:37, 14:05) and the 15:20 / 15:38 pair are another bus: off, stops on the line (passing check ONE WAY).

- **395**, every 480, 1 bus, window 14:30-20:00
  - Bojkovice, Zeveta → Komňa, točna: ok; slots 14:37, real 14:37 15:20; exact / within 3 / all 1 / 1 / 8; 15 min; typed 336
  - Komňa, točna → Vyškovec, Hribovny, točna: ok; slots 15:20, real 15:20 16:45; exact / within 3 / all 1 / 1 / 4; 18 min; typed 379
  - Vyškovec, Hribovny, točna → Bojkovice, Zeveta: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 1; 27 min; typed 399
  - Bojkovice, Zeveta → Vyškovec, Hribovny, točna: ok; slots 16:28, real 16:28; exact / within 3 / all 1 / 1 / 3; 31 min; typed 447
  - Vyškovec, Hribovny, točna → Bojkovice, Zeveta: ok; slots 17:00, real 17:00; exact / within 3 / all 1 / 1 / 2; 29 min; typed 479
  - Bojkovice, Zeveta → Komňa, točna: ok; slots 17:30, real 16:28 17:30; exact / within 3 / all 1 / 1 / 3; 14 min; typed 29
  - Komňa, točna → Bojkovice, Zeveta: FEWER; slots 18:15, real 15:55 17:14 18:15; exact / within 3 / all 1 / 1 / 5; 12 min; typed 74
  - Bojkovice, Zeveta → Komňa, točna: ok; slots 18:40, real 18:40; exact / within 3 / all 1 / 1 / 3; 14 min; typed 99
  - Komňa, točna → Bojkovice, Zeveta: ok; slots 19:35, real 19:35; exact / within 3 / all 1 / 1 / 7; 12 min; typed 154

### 397 Bojkovice-Žítková-Starý Hrozenkov-Vyškovec

Bzová shuttle (Zeveta 13:00, 13:40; Bzová 13:15, 14:00) and Žítková (station 16:33, 17:35; Žítková 17:00, 18:05): each one bus, every 480 with its two rounds, exact. Every 60 at Žítková fails Step 4 (18:00 vs 18:05). Starý Hrozenkov – Vyškovec trips are 330 buses (see 330). Bojkovice – Starý Hrozenkov through trips (13:00, 14:30, 15:40) off; their stops are on 397 Žítková and 330. Bojkovice, Fučíkova čtvrť (one trip): coverage exception.

- **397 Bzová**, every 480, 1 bus, window 12:45-14:30
  - Bojkovice, Zeveta → Bojkovice, Bzová, střed: ok; slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 2; 14 min; typed 239
  - Bojkovice, Bzová, střed → Bojkovice, Zeveta: ok; slots 13:15, real 13:15 13:28; exact / within 3 / all 1 / 1 / 5; 10 min; typed 254
  - Bojkovice, Zeveta → Bojkovice, Bzová, střed: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 5; 19 min; typed 279
  - Bojkovice, Bzová, střed → Bojkovice, Zeveta: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 3; 10 min; typed 299
- **397 Žítková**, every 480, 1 bus, window 16:00-18:30
  - Bojkovice, železniční stanice → Žítková, rekreační středisko: ok; slots 16:33 17:35, real 16:33 17:35; exact / within 3 / all 2 / 2 / 6; 25 min; typed 34 452
  - Žítková, rekreační středisko → Bojkovice, železniční stanice: ok; slots 17:00 18:05, real 17:00 18:05; exact / within 3 / all 2 / 2 / 6; 25 min; typed 64 479

### 000391 Praha (CZ)-Trenčín (SK)

FlixBus Praha – Trenčín with four Czech stops; on 15 Dec UB 8:40 → Praha and Praha 14:35 → UB, and two Praha – Brno only trips. Every 480, window 8:00-16:00, 2 coaches (480 repeats).

- **000391**, every 480, 2 buses, window 8:00-16:00
  - Uherský Brod, dopravní terminál → Praha, ÚAN Florenc: ok; slots 8:40, real 8:40; exact / within 3 / all 1 / 1 / 1; 275 min; typed 459
  - Praha, ÚAN Florenc → Uherský Brod, dopravní terminál: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 275 min; typed 334

### 000260 Ivano-Frankovsk (UA)-Frankfurt am Main (D)

In Czechia only Brno, Praha, Plzeň (it enters at Starý Hrozenkov, a customs point). Brno 10:15 → Plzeň, Plzeň 13:45 → Brno; every 480, 2 coaches. It has no stop in this okres: by the coach rule it belongs to another sheet (plan correction).

- **000260**, every 480, 2 buses, window 10:00-14:00
  - Brno, Benešova tř.hotel GRAND → Plzeň, CAN: ok; slots 10:15, real 10:15; exact / within 3 / all 1 / 1 / 1; 260 min; typed 74
  - Plzeň, CAN → Brno, Benešova tř.hotel GRAND: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 1; 265 min; typed 284

## Found in the data

- 805301 and 805302 (MHD 1, 2) have a diversion version 13 Dec 2026 – 31 Jan 2027 next to the regular one from 13 Dec; the version rule takes the diversion (shorter validity), and it has been in force since 21 Sep under earlier versions, so it is long and modelled as it runs. It skips Uherské Hradiště, Východ Větrná and moves some minutes by 1.
- 000260: the shared reader cut the trip at "Starý Hrozenkov,,CLO" but kept "Rozvadov,,CLO dálnice" as a stop; the local reader now drops every stop whose name has CLO or ZOLL as a word.
- 803180 is run by ARRIVA autobusy (1 trip), 802180 and 804180 by ČSAD BUS Uherské Hradiště: one line 180.
- 000260 has no stop in okres Uherské Hradiště (the plan put it here by the customs point at Starý Hrozenkov).

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Vehicles: there is no vehicle source yet; the chains above are read from minutes. The pairs 385 / 185 at Bílovice and 330 / 397 at Starý Hrozenkov are the ones to check first.
- Guaranteed connections, timed hubs and stands.
- The sheet page: 04_roster and 06_render were not run.

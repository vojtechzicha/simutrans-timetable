# Method check, Zábřežsko · Mohelnicko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. All 36 licences of `scope.json` were read from the one version valid on that day (all from 13 Dec 2026, none a diversion); the trip counts equal `scope.json`. They make 31 lines: 207 (930207 + 932207), 246 (930246 + 932246 + 933246) and 280 (930280 + 932280 + 933280) are each one line licensed in two or three okres Šumperk areas. One operator, ARRIVA autobusy. Only one trip of the day is not on every workday (933251/20, 12:28 from Moravská Třebová, Monday to Thursday); it runs on Tuesday and is off the pattern anyway. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00. Most lines here are one bus with a few trips; they are one exact circuit of that bus's real afternoon on every 480 with one slot per leg, so a leg that shares its stops with other trips of the line can read FEWER; that is said under each line.

## Summary

- 31 lines on 39 Simutrans lines with 49 buses. None unmodelled.
- 117 timed legs: 116 pass Step 4, 1 do not (207 Šumperk, autobusová stanice: the extra buses into Zábřeh, see 207).
- Every interval: 60 (246, 246 Zábřeh, 247), 120 (242), 480 for the rest. Every 480 line types only real departures; each was tested for a shorter interval the trips have (said under each line). Empty slots 13:00-19:00 on the short-interval lines: 246 (Šumperk 13:40, Loštice 13:13 and 15:13, Zábřeh 14:20, 15:20, 18:20) and 242 (station 14:35), all on the cards.
- Coverage: 327 stops served 13:00-19:00, 325 on a line here; exceptions: Lukavice, náves (The village centre of Lukavice, on three afternoon trips: 252 Mohelnice 14:08 to Lukavice, náves and back 14:35 to the Mohelnice railway station, and 289 Dubicko, Textil 13:00 to Zábřeh. The other Lukavice stops (papírny, Vlachov, Slavoňov) are on 252 and 289.); Měrotín, náves (On the 14:30 of 250 only (by Měník instead of Bílá Lhota, náměstí). Lines 890303, 890304 and 890307 of the Olomoucko sheet stop there in the afternoon (13:32, 13:44, 15:00, 17:36).).
- Audits: branch_check 1 BRANCH, 1 SLOT-BRANCH, 4 beyond; path_check 2 slots whose trip leaves the modelled road; passing_check 2 EACH WAY, 4 ONE WAY. All explained under their lines.
- Design checks (`authoring/check_design.py`): TWICE: 0; GHOST: 0; EMPTY13: 7; RATE: 0; WINDOW: 0; ENTRIES: 0; SPACING: 0; longest stop list: 276, 82 entries; real trips typed: 282.
- Termini timed with the loop rule (real minute − 1), as the shared config sets every terminus a loop.

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 246 | 60 | 3 | 2 | 6.5 (from 13:00) | 72 |
| 246 Zábřeh | 60 | 2 | 2 | 6.5 (from 13:00) | 30 |
| 207 | 480 | 2 | 0.75 | 3 (from 13:50) | 42 |
| 286 + 207 | 480 | 1 | 0.5 | 3 (from 13:50) | 30 |
| 212 | 480 | 1 | 0.75 | 3.5 (from 13:00) | 26 |
| 212 Zábřeh | 480 | 1 | 0.25 | 3.5 (from 13:00) | 67 |
| 280 | 480 | 2 | 0.5 | 1.5 (from 13:00) | 42 |
| 279 | 480 | 1 | 0.25 | 0.5 (from 13:10) | 77 |
| 275 | 480 | 2 | 0.75 | 2.5 (from 14:20) | 64 |
| 271 | 480 | 1 | 0.25 | 1.5 (from 14:50) | 48 |
| 272 Uničov | 480 | 1 | 0.5 | 3 (from 13:00) | 57 |
| 272 Troubelice | 480 | 1 | 1 | 3 (from 13:00) | 29 |
| 284 | 480 | 1 | 0.25 | 1.5 (from 13:10) | 52 |
| 273 | 480 | 1 | 0.5 | 1.5 (from 13:00) | 65 |
| 283 | 480 | 1 | 0.75 | 1.5 (from 13:00) | 52 |
| 286 | 480 | 1 | 0.5 | 3 (from 13:40) | 50 |
| 274 | 480 | 2 | 0.75 | 2.5 (from 13:30) | 43 |
| 287 | 480 | 1 | 0.25 | 1 (from 13:00) | 60 |
| 291 | 480 | 1 | 0.5 | 1 (from 14:40) | 10 |
| 276 | 480 | 1 | 0.75 | 3 (from 14:00) | 59 |
| 276 Pobučí | 480 | 1 | 0.62 | 3 (from 14:00) | 45 |
| 277 | 480 | 1 | 0.25 | 3 (from 13:40) | 48 |
| 278 | 480 | 2 | 1 | 2 (from 13:00) | 21 |
| 289 | 480 | 1 | 0.25 | 3 (from 13:00) | 37 |
| 289 + 275 | 480 | 1 | 0.25 | 3 (from 13:00) | 37 |
| 242 | 120 | 2 | 4 | 4 (from 14:40) | 13 |
| 241 | 480 | 1 | 0.5 | 1.5 (from 13:00) | 39 |
| 243 | 480 | 1 | 0.75 | 1.5 (from 14:20) | 29 |
| 247 | 60 | 1 | 2 | 2 (from 13:00) | 9 |
| 249 | 480 | 1 | 0.38 | 1.5 (from 14:10) | 64 |
| 250 | 480 | 1 | 0.75 | 2 (from 13:00) | 34 |
| 251 | 480 | 2 | 0.5 | 3 (from 13:00) | 48 |
| 251 Líšnice | 480 | 1 | 0.38 | 3 (from 13:00) | 25 |
| 252 | 480 | 1 | 0.5 | 3 (from 14:20) | 46 |
| 253 | 480 | 1 | 1.25 | 2 (from 13:00) | 25 |
| 244 | 480 | 1 | 0.62 | 2 (from 13:00) | 42 |
| 244 Papcel | 480 | 1 | 0.62 | 2 (from 13:00) | 50 |
| 245 | 480 | 1 | 0.62 | 1.5 (from 13:00) | 45 |
| 248 | 480 | 1 | 0.62 | 1.5 (from 14:30) | 31 |

## Buses that change line

Read at every terminus of the sheet's lines with every bus line of the national export that ends or starts there (Zábřeh AS + žst, Mohelnice AS + žst + SIEMENS and Štíty náměstí + závod + nový závod + Na pilníku read as one place each), 11:00-20:30: Navaznosti.txt "M" rows of this sheet's and the neighbours' licences, arrivals of one line followed by departures of another at the same stop, and stops where one line only arrives and another only leaves. The national list (`cr-plan/data/derived/interline.txt`) has no entry for these licences. In this export the "M" rows ("na spoj X navazuje ... spoj Y") also mark passenger connections: 933244/16 and 933245/10 are both "followed" by 246/43, and most rows name trips that pass the stop or started elsewhere before the first one arrives. An "M" row counts here only where the first trip ends where the second starts, one to one. Šumperk, Zábřeh and Mohelnice are hubs where every line arrives and leaves within minutes; a pair there counts only with more than that.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 286 -> 207 | Chromeč, náves | 286/17 Zábřeh NH 14:05 ends at Chromeč 14:30, 207/53 starts there 14:35 to Postřelmov, žel. st. (14:41), 207/52 back 14:43 to Šumperk. No other trip ends or starts at Chromeč in those minutes. Once a day. | Yes: "286 + 207" (card of 207), 1 bus; Postřelmov, lihovar and Zábřeh, Strejcova have no other afternoon bus. |
| 289 -> 275 | Dubicko, škola | 289/14 Zábřeh 13:45 ends there 14:22, 275/14 starts there 14:31 to Zábřeh; nothing else ends or starts there. Once. | Yes: "289 + 275" (card of 289), 1 bus; Zábřeh, IV. škola and Postřelmov, Nový dvůr are only on this trip. |
| 278 -> 289 -> 278 | Zábřeh AS, žst | M row 932278/6 -> 932289/11: 278 ends at AS 13:15, the 289 round leaves 13:17 and ends at žst 13:49, 278 leaves žst 13:53. Once. | No: a sentence on 278 and 289 (the loop's stops are served; folding it into 278's four-slot line would break its other rounds). |
| 241 -> 253 -> 250 | Řepová, rozc. Mírov; Mohelnice, kino | 241/13 ends 13:52, 253/10 starts 13:53 and ends at kino 14:06, 250/7 starts at kino 14:07 to Moravičany, most and 250/10 back to SIEMENS 14:27. Once. | No: sentences on 241, 253, 250 (all stops served). |
| 275 <-> 271 | Úsov, náměstí | 275/10 arr 12:35 / 271/10 dep 12:36; 271/11 arr 12:51 / 275/12 dep 12:55. Midday, once. | No: a sentence on 271 and 275. |
| 930203 -> 212 | Leština, obecní úřad | 930203/31 (Šumpersko · Jesenicko sheet) ends 17:59, 212/27 leaves 18:00 to Zábřeh žst (18:10); 930203 has no Leština departure until 19:00, its own turn. The same bus can then take 212/22 Zábřeh 18:27 back to Šumperk. Once. | No: a sentence on 212; reported to the coordinator for the Šumpersko sheet. |
| 244, 245 -> 246 | Loštice, náměstí | M rows: 244/16 (16:09) and 245/10 (16:05) both -> 246/43 (16:13); 245/12 (17:11) -> 246/45 (17:13); 244/18 (18:11) -> 246/47 (18:12). The double claim on 246/43 shows these are connections; the 246 buses arriving 15:52, 16:46, 17:52 have no matching departures either. | No. |
| 932273 / 274 / 283 / 286 / 287 -> 700950 | Štíty | Ten M rows to Orlickoústecko's 700950: in nine the 700950 trip started before the 932 trip arrives or passes Štíty; 932287/7 (nový závod 14:03) -> 700950/67 (závod 14:03) is also claimed by 932273/7. | No: connections. |
| 930279 / 932274 | Svébohov, obchod | M rows 930279/9 -> 932274/11 and 930279/14 -> 932274/8: both trips pass Svébohov. | No: connections. |
| 930206 -> 930207, 932286/20 -> 930207/14, 932273/4 -> 930206/20, 930229/3 -> 932271/5, 932275/2 -> 930203/2, 932283/1, 932286/3, /5, 932287/3, /10 | Chromeč, Písařov, Kamenná, Leština, Štíty, Zábřeh | M rows: one trip passes or started elsewhere earlier, or morning only (932287/10 -> 932272/11 at Zábřeh 7:33 / 7:36 and 932271/3 -> 932272/9 at Klopina 6:30 / 6:35 are one bus, before 8:00). | No. |
| 251 / Svitavsko lines | Moravská Třebová | 680861, 680880-883, 700860, 700870 and 251 all arrive and leave within 15 min of each other; no pair repeats with a steady wait more than any other. | No. |
| 284 / 930229 | Kamenná, ŽD | Both turn there in their own minutes (284 13:50 / 14:15, 15:57 / 16:05; 229 13:58 / 14:05, 16:04 / 16:05). | No. |
| 279 / 700871 | Cotkytle, ObÚ | 279 ends 16:12, 700871 arrives 16:28 and leaves 16:59 with its own bus. | No. |

## Line by line

### 246 Zábřeh-Šumperk

The trunk Šumperk - Zábřeh - Mohelnice - Loštice. Read at Šumperk, Zábřeh AS and Mohelnice. Whole day Šumperk :40 hourly (8:40-12:40, 14:40-17:40, 19:40), Loštice :13 (16:13, 17:13; 14:12 and 18:12 one minute off), Mohelnice :21 (10:21-12:21, 16:21-18:20). On top, Šumperk :10 every hour 13:10-18:10 (to Zábřeh AS, Loštice, Mohelnice, Zábřeh žst, Lukavice, Zábřeh AS) and Zábřeh :20 (13:20, 16:20, 17:20). 13:25-15:25 the extras Šumperk :25 / :55 (Zábřeh shorts, SIEMENS) make it every 15; they are short workings whose stops are all on the line, so the model hour is set by hand to 16:00 (the rule for a busiest two hours made of short trips), where the line runs every 30 each way. Two Simutrans lines: 246 to Loštice every 60 (3 buses), 246 Zábřeh every 60 (2 buses), offset half an hour; both read in one group at Šumperk and at Zábřeh AS, so each real trip goes to its nearest slot once. Empty slots 13:00-19:00: Šumperk 13:40, Loštice 13:13 and 15:13, Zábřeh 14:20, 15:20, 18:20 (on the card). Passing check EACH WAY at Zábřeh žst: the :10 buses that run on beyond Zábřeh (14:10, 15:10, 17:10) and the northbound extras 13:41, 14:25 (SIEMENS), 15:43 come at no repeating minute beyond Zábřeh, so they are off the pattern there. Branch check: the 13:25 to SIEMENS ends off the path (an extra). Path check: the 16:40 runs through Mohelnice by kino and SIEMENS (on the card). Loštice M rows (933244/16 and 933245/10 both "navazuje" on 246/43 at 16:13, 933245/12 on 246/45, 933244/18 on 246/47) are not one bus each: two trips cannot both become 246/43, so they are read as connections.

- **246**, every 60, 3 buses, window 15:30-17:30, 47 entries
  - Šumperk, autobusová stanice → Loštice, náměstí: ok; slots 15:40 16:40, real 15:40 16:40; exact / within 3 / all 14 / 14 / 19; 72 min; typed 39
  - Loštice, náměstí → Šumperk, autobusová stanice: ok; slots 16:13 17:13, real 16:13 17:13; exact / within 3 / all 8 / 8 / 11; 67 min; typed 12
- **246 Zábřeh**, every 60, 2 buses, window 15:30-17:30, 21 entries
  - Šumperk, autobusová stanice → Zábřeh, autobusová stanice: ok; slots 16:10 17:10, real 16:10 17:10; exact / within 3 / all 7 / 7 / 7; 30 min; typed 9
  - Zábřeh, autobusová stanice → Šumperk, autobusová stanice: ok; slots 16:20 17:20, real 15:30 16:20 17:20; exact / within 3 / all 6 / 9 / 12; 30 min; typed 19

### 207 Šumperk-Vyšehoří-Postřelmov-Zábřeh

Šumperk - Chromeč - Vyšehoří - Zábřeh. 13:00-19:00 from Zábřeh 3 (13:58, 15:38, 17:08), from Šumperk 5 (14:50, 15:40, 16:05, 17:20, 18:30): two more buses go to Zábřeh than come back, and Zábřeh is where they stay (outstation rule, inbound rate). No interval fits 13:58 / 15:38 / 17:08 (100 and 90 min; every 90 misses 17:08 by 30, every 120 is 20 to 30 off): exact every 480, three slots each way. The Šumperk slots chosen by the waits of the bus from Zábřeh: it arrives 14:40, 16:20, 17:50 and leaves 14:50, 17:20, 18:30; 15:40 and 16:05 go off (Step 4 FEWER on this leg for that reason). No plates exist. Through bus 286 -> 207 at Chromeč: 286/17 ends at Chromeč 14:30 and 207/53 starts there 14:35, nothing else ends or starts there in those minutes, and 207/52 returns from Postřelmov, žel. st. 14:43 to Šumperk; Postřelmov, lihovar and Zábřeh, Strejcova have no other afternoon bus, so it is its own Simutrans line "286 + 207" every 480 (1 bus), closed by an empty run Šumperk - Zábřeh (the real bus's way back is not in the timetable).

- **207**, every 480, 2 buses, window 14:30-16:30, 32 entries
  - Zábřeh, železniční stanice → Šumperk, autobusová stanice: ok; slots 15:38, real 15:38; exact / within 3 / all 3 / 3 / 8; 42 min; typed 7 297 397
  - Šumperk, autobusová stanice → Zábřeh, železniční stanice: FEWER; slots 14:50, real 14:50 15:40 16:05; exact / within 3 / all 3 / 3 / 11; 41 min; typed 19 89 349
- **286 + 207**, every 480, 1 bus, window 14:00-15:15, 22 entries
  - Zábřeh, železniční stanice → Chromeč, náves: ok; slots 14:08, real 14:08; exact / within 3 / all 1 / 1 / 5; 22 min; typed 307
  - Chromeč, náves → Postřelmov, železniční stanice: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 6 min; typed 334
  - Postřelmov, železniční stanice → Šumperk, autobusová stanice: ok; slots 14:43, real 14:43; exact / within 3 / all 1 / 1 / 1; 27 min; typed 342
  - Šumperk, autobusová stanice → Zábřeh, železniční stanice: not timed (empty, no stops on the way)

### 212 Šumperk-Hrabišín-Brníčko-Leština-Zábřeh

Two kinds of trips. Šumperk - Brníčko, rozcestí: Šumperk 14:05, 16:30, 18:30, Brníčko 13:10, 14:35, 17:05, one bus (3 each way 13:00-19:00). Every 120 at 16:30 / 17:05 leaves the 14:30 and 15:05 slots 25 and 30 min from the real 14:05 / 14:35, so it fails Step 4 in the line's own window (13:10-15:10); the exact every 480 with three slots each way wins. Through to Zábřeh: Šumperk 15:05, Zábřeh 13:52, 14:54, 18:27 - three into Šumperk, one out: timed at the lower rate, Š 15:05 / Z 18:27 (the bus that came to Zábřeh can take the 18:27). The 18:27 goes round by Dlouhomilov, Benkov, Medelské, which only it, the 14:54 and the 13:00 Hrabišín - Brníčko serve 13:00-19:00. Cross-sheet: 930203/31 (Šumpersko) ends at Leština 17:59 and 212/27 leaves there 18:00 to Zábřeh, 930203 has no Leština departure until its own 19:00: one to one, once a day, a sentence on the card (not modelled: once a day is not regular).

- **212**, every 480, 1 bus, window 13:10-15:10, 24 entries
  - Šumperk, autobusová stanice → Brníčko, rozcestí: ok; slots 14:05, real 14:05; exact / within 3 / all 3 / 3 / 6; 26 min; typed 89 304 449
  - Brníčko, rozcestí → Šumperk, autobusová stanice: ok; slots 13:10 14:35, real 13:10 14:35; exact / within 3 / all 3 / 3 / 5; 24 min; typed 4 249 334
- **212 Zábřeh**, every 480, 1 bus, window 15:00-18:40, 48 entries
  - Šumperk, autobusová stanice → Zábřeh, železniční stanice: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 1; 55 min; typed 364
  - Zábřeh, železniční stanice → Šumperk, autobusová stanice: ok; slots 18:27, real 18:27; exact / within 3 / all 1 / 1 / 2; 67 min; typed 86

### 280 Šumperk-Sudkov-Zábřeh

Šumperk - Sudkov - Postřelmov - Zábřeh. 2 each way 13:00-19:00 (Š 13:13, 14:20; Z 13:51, 16:49 at the station), no interval: exact every 480, two slots each way, 2 buses (13:49 arrival at Zábřeh AS and 13:51 from the station is a 2-minute turn at another stop). Read at Zábřeh, poliklinika because the 13:13 ends at the bus station and the 14:20 at the railway station (SLOT-BRANCH flag: the 13:13 ends at the bus station, on the card). Northbound by Králec, rozcestí MK, southbound by Králec, rozcestí, as the real trips go.

- **280**, every 480, 2 buses, window 13:10-15:10, 28 entries
  - Šumperk, autobusová stanice → Zábřeh, železniční stanice: ok; slots 13:13 14:20, real 13:13 14:20; exact / within 3 / all 2 / 3 / 4; 32 min; typed 252 319
  - Zábřeh, železniční stanice → Šumperk, autobusová stanice: ok; slots 13:51, real 13:51; exact / within 3 / all 2 / 2 / 5; 42 min; typed 290 468

### 279 Šumperk-Sudkov-Jedlí-Cotkytle

Šumperk - Sudkov - Rovensko - Jedlí - Cotkytle. 8 trips a day; 13:00-19:00 only the 15:05 out (to Cotkytle, garáž area, where the first morning trip starts at 4:26): the bus going home, off the pattern. The line has no afternoon round, so it is modelled at its daytime round, Šumperk 11:30 (through Štíty) / Cotkytle 12:50 (through Crhov), one bus, exact every 480; window 11:00-14:00. M rows 930279/9 and /14 with 932274 at Svébohov are connections (both trips pass Svébohov).

- **279**, every 480, 1 bus, window 11:00-14:00, 48 entries
  - Šumperk, autobusová stanice → Cotkytle, obecní úřad: ok; slots 11:30, real 11:30; exact / within 3 / all 1 / 1 / 2; 77 min; typed 149
  - Cotkytle, obecní úřad → Šumperk, autobusová stanice: ok; slots 12:50, real 12:50; exact / within 3 / all 1 / 1 / 1; 62 min; typed 229

### 275 Zábřeh-Úsov-Mohelnice

Zábřeh - Leština - Dubicko - Police - Klopina - Úsov - Mohelnice. Zábřeh 12:45, 14:45, 16:00; Mohelnice 14:25, 16:10, 18:15. Gaps 120 / 75 and 105 / 125: every 120 misses 16:00 by 45 and 16:10 by 5; exact every 480 with three slots each way, 2 buses (as in reality: 12:45 -> 14:25 -> 16:00 -> 18:15 and 14:45 -> 16:10). Off: 17:45 to Úsov (bus going home), 12:55 Úsov - Zábřeh, 14:31 Dubicko - Zábřeh (the 289 bus, typed on "289 + 275").

- **275**, every 480, 2 buses, window 14:20-16:20, 50 entries
  - Zábřeh, autobusová stanice → Mohelnice, autobusová stanice: ok; slots 14:45 16:00, real 14:45 16:00; exact / within 3 / all 4 / 4 / 6; 64 min; typed 224 344 419
  - Mohelnice, autobusová stanice → Zábřeh, autobusová stanice: ok; slots 14:25 16:10, real 14:25 16:10; exact / within 3 / all 3 / 3 / 5; 58 min; typed 74 324 429

### 271 Zábřeh-Lesnice-Rohle-Kamenná-Úsov

Zábřeh - Leština - Lesnice - Brníčko - Rohle - Kamenná (Úsov). One round 13:00-19:00 to Kamenná (Zábřeh AS 15:10 from NH 14:59, back 16:05): exact every 480, one bus. The Leština round 16:45 / 17:05 runs over stops of the line (Step 8, listed); 18:45 to Úsov is the last trip, the bus going home (next first trip 4:07 from Úsov). Úsov at midday: 275/10 arrives 12:35 and 271/10 leaves 12:36, 271/11 arrives 12:51 and 275/12 leaves 12:55 - the two buses change number; once, before 13:00, a sentence.

- **271**, every 480, 1 bus, window 15:00-16:10, 34 entries
  - Zábřeh, autobusová stanice → Kamenná, ŽD: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 5; 48 min; typed 369
  - Kamenná, ŽD → Zábřeh, autobusová stanice: ok; slots 16:05, real 16:05; exact / within 3 / all 1 / 1 / 4; 45 min; typed 424

### 272 Zábřeh-Úsov-Klopina-Rohle-Uničov

Two families. Rohle - Uničov: Rohle 13:05, 16:20, Uničov 14:55 (UNEX), 18:35 (AS), one bus, no interval: exact every 480, read at Uničov AS (the 16:20 ends there, the 18:35 starts there), run to UNEX as the 13:05 and 14:55 do (UNEX and Uničov, Brníčko, rozcestí are on the line). Klopina - Troubelice: one bus all afternoon, eight trips 13:15-17:13 with a round to Kamenná; Klopina 15:10 / 16:40 alone would fit every 90, but the Kamenná round (Veleboř stops, only on 272) is part of the same bus, so the whole sequence is one exact circuit every 480 with 8 timed legs, 1 bus instead of 2. 0- and 1-minute turns at Troubelice are the real ones (lay 1).

- **272 Uničov**, every 480, 1 bus, window 13:00-18:40, 36 entries
  - Rohle, střední zastávka → Uničov, UNEX: ok; slots 13:05 16:20, real 13:05 16:20; exact / within 3 / all 2 / 2 / 2; 50 min; typed 244 439
  - Uničov, UNEX → Rohle, střední zastávka: ok; slots 14:55 18:25, real 14:55 18:25; exact / within 3 / all 2 / 2 / 2; 57 min; typed 84 354
- **272 Troubelice**, every 480, 1 bus, window 13:10-17:20, 56 entries
  - Klopina, restaurace → Troubelice, u kaple: ok; slots 13:15, real 13:15; exact / within 3 / all 1 / 1 / 1; 9 min; typed 254
  - Troubelice, u kaple → Kamenná, ŽD: ok; slots 13:25, real 13:25; exact / within 3 / all 1 / 1 / 1; 27 min; typed 264
  - Kamenná, ŽD → Troubelice, u Kropáčů: ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 1; 29 min; typed 309
  - Troubelice, u Kropáčů → Klopina, restaurace: ok; slots 14:40, real 14:40 15:18; exact / within 3 / all 1 / 1 / 5; 16 min; typed 339
  - Klopina, restaurace → Troubelice, u kaple: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 1; 10 min; typed 369
  - Troubelice, u kaple → Klopina, restaurace: ok; slots 15:21, real 15:21; exact / within 3 / all 1 / 1 / 1; 28 min; typed 380
  - Klopina, restaurace → Troubelice, u kaple: ok; slots 16:40, real 16:40; exact / within 3 / all 1 / 1 / 2; 9 min; typed 459
  - Troubelice, u kaple → Klopina, restaurace: ok; slots 16:50, real 16:50; exact / within 3 / all 1 / 1 / 2; 23 min; typed 469

### 284 Mohelnice-Úsov-Klopina-Rohle-Kamenná

Mohelnice - Úsov - Bezděkov - Rohle - Kamenná. One bus: Úsov 13:20 to Kamenná, Kamenná 14:15 to Mohelnice, 15:05 back, Kamenná 16:05 to Klopina and back 16:35. Modelled: the Mohelnice round, exact every 480, one bus; window 14:10-15:10. Bezděkov and Janoslavice (only 284) are on it. Kamenná, ŽD is also served by 930229 (Šumpersko): 229 arrives 13:58 / 16:04 and leaves 14:05 / 16:05, 284 arrives 13:50 / 15:57 and leaves 14:15 / 16:05; each line turns in its own minutes, no switching read.

- **284**, every 480, 1 bus, window 14:10-15:10, 38 entries
  - Kamenná, ŽD → Mohelnice, autobusová stanice: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 2; 45 min; typed 314
  - Mohelnice, autobusová stanice → Kamenná, ŽD: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 2; 52 min; typed 364

### 273 Zábřeh-Písařov-Štíty-Červená Voda-Králíky

Zábřeh - Olšany - Bušín - Písařov - Štíty (Červená Voda, Králíky in the morning only). One bus all afternoon: Štíty - Písařov rounds 12:30/12:50, 13:30/13:50, Štíty, závod 14:27 to Zábřeh, Zábřeh 16:17 back, evening round 18:50/19:05. Modelled as that bus's afternoon, one exact circuit every 480 (13:30, 13:50, 14:27, 16:17), window 13:20-17:30. The Písařov leg ends at závod as the 12:50 does (the 13:50 ends at náměstí; read at náměstí, core_to). M rows 932273/5, /7, /15 and 932274/11, 932283/1, 932286/3, /5, /23, 932287/3, /7 with 700950 (Orlickoústecko) at Štíty are connections: in each the 700950 trip has started at Lanškroun, Králíky or Štíty, závod before the 932 trip arrives, or passes Štíty; 932287/7 (to nový závod 14:03) and 700950/67 (from závod 14:03) could be one bus but 932273/7 is named on 700950/67 too, so it is not read as one. 932273/4 -> 930206/20 at Písařov, Kocanda: both pass, a connection.

- **273**, every 480, 1 bus, window 13:20-17:30, 74 entries
  - Štíty, náměstí → Písařov, škola: ok; slots 13:30, real 13:30 14:29; exact / within 3 / all 1 / 1 / 4; 19 min; typed 269
  - Písařov, škola → Štíty, závod: ok; slots 13:50, real 13:50; exact / within 3 / all 1 / 1 / 4; 21 min; typed 289
  - Štíty, závod → Zábřeh, železniční stanice: ok; slots 14:27, real 14:27; exact / within 3 / all 1 / 1 / 1; 65 min; typed 326
  - Zábřeh, železniční stanice → Štíty, náměstí: ok; slots 16:17, real 16:17; exact / within 3 / all 1 / 1 / 2; 63 min; typed 436

### 283 Zábřeh-Písařov-Štíty-Zborov-Olšany

Zábřeh - Olšany - Bušín - Písařov - Štíty - Zborov - Olšany. One bus, 5 trips 12:32-15:51, ending at Jakubovice, kostel; nothing leaves Jakubovice after it. One exact circuit every 480 of its real trips, closed by an empty run Jakubovice - Zábřeh (30 min). Its stops are mostly on 273 and 286, but it is a line with 5 afternoon trips of its own bus, not a 1-2 trip variant, so it keeps its line (Step 8 is for sparse variants).

- **283**, every 480, 1 bus, window 12:30-16:00, 52 entries
  - Zábřeh, železniční stanice → Štíty, náměstí: ok; slots 12:32, real 12:32; exact / within 3 / all 1 / 1 / 1; 52 min; typed 211
  - Štíty, náměstí → Olšany, závod: ok; slots 13:25, real 13:25; exact / within 3 / all 1 / 1 / 2; 20 min; typed 264
  - Olšany, závod → Štíty, náměstí: ok; slots 14:20, real 12:57 14:20; exact / within 3 / all 1 / 1 / 3; 26 min; typed 319
  - Štíty, náměstí → Bušín, hřbitov: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 1 / 1; 34 min; typed 354
  - Bušín, hřbitov → Jakubovice, kostel: ok; slots 15:46, real 13:02 15:46; exact / within 3 / all 1 / 1 / 2; 6 min; typed 405
  - Jakubovice, kostel → Zábřeh, železniční stanice: not timed (empty, no stops on the way)

### 286 Zábřeh-Olšany-Zborov-Štíty

Zábřeh - Vyšehoří - Olšany - Zborov - Horní Studénky - Štíty. The bus Zábřeh 12:28 / Štíty, závod 14:07 / Zábřeh 15:05 (NH) / Štíty 16:55 / Zábřeh 18:34: 2 each way 13:00-19:00, no interval (Š 14:07 / 16:55, Z 15:10 / 18:34): exact every 480, four legs, one bus. Read at Štíty, náměstí (the 14:07 starts at závod, 3 minutes before). Short trips Štíty - Chromeč (15:30 / 16:38), Zábřeh - Vyšehoří (15:00 / 15:13) run over stops of the line (Step 8, listed); the 14:05 Zábřeh NH - Chromeč is the through bus typed on "286 + 207" (card of 207). Passing check ONE WAY at Olomoucká: those shorts and the 12:40.

- **286**, every 480, 1 bus, window 14:00-19:30, 54 entries
  - Štíty, náměstí → Zábřeh, železniční stanice: ok; slots 14:10, real 14:10 16:55; exact / within 3 / all 1 / 2 / 5; 42 min; typed 309
  - Zábřeh, železniční stanice → Štíty, náměstí: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 3; 50 min; typed 369
  - Štíty, náměstí → Zábřeh, železniční stanice: ok; slots 16:55, real 14:10 16:55; exact / within 3 / all 1 / 1 / 5; 42 min; typed 474
  - Zábřeh, železniční stanice → Štíty, náměstí: ok; slots 18:34, real 18:34; exact / within 3 / all 1 / 1 / 3; 49 min; typed 93

### 274 Zábřeh-Svébohov-Jedlí-Štíty

Zábřeh - Václavov - Svébohov - Jedlí - Štíty. Zábřeh 14:40 (žst; from NH 14:36), 15:22, 17:47; Štíty 15:25, 16:20, 18:55: 3 each way, no interval (Z gaps 42 and 145): exact every 480, 2 buses as in reality. The 15:25 really ends at the Zábřeh bus station. Jedlí short 14:17 / 14:40 over the line's stops (listed); 12:55 from Štíty off.

- **274**, every 480, 2 buses, window 14:30-16:30, 36 entries
  - Zábřeh, železniční stanice → Štíty, náměstí: ok; slots 14:40 15:22, real 14:40 15:22; exact / within 3 / all 3 / 3 / 7; 43 min; typed 46 339 381
  - Štíty, náměstí → Zábřeh, železniční stanice: ok; slots 15:25 16:20, real 15:25 16:20; exact / within 3 / all 4 / 4 / 6; 42 min; typed 114 384 439

### 287 Zábřeh-Svébohov-Jedlí-Cotkytle-Štíty

Zábřeh - Svébohov - Jedlí - Crhov - Cotkytle - Štíty. 13:00-19:00 out of Zábřeh 13:02 and 16:25, back 14:10: the 16:25 is the bus going home to Štíty (the morning trips start there): inbound rate, one round Z 13:02 / Š 14:14 (from závod 14:10), exact every 480, read at náměstí. Cotkytle and Crhov stops also on 279; Štíty, samota only here.

- **287**, every 480, 1 bus, window 13:00-14:20, 42 entries
  - Zábřeh, železniční stanice → Štíty, náměstí: ok; slots 13:02, real 13:02; exact / within 3 / all 1 / 1 / 2; 60 min; typed 241
  - Štíty, náměstí → Zábřeh, železniční stanice: ok; slots 14:14, real 14:14; exact / within 3 / all 1 / 1 / 2; 57 min; typed 313

### 291 Štíty-Heroltice-Březná

Štíty - železniční stanice - Heroltice. Two rounds 12:35 / 12:45 and 16:20 / 16:31 (225 min apart; every 240 misses 16:20 by 15). Exact every 480, two slots each way, one bus; 0-minute turn at Heroltice where the timetable has it (lay 0). Its stops have no other line. At Štíty a 286 bus arrives 16:00 and leaves 16:55, which would fit this round, but there is no evidence: not joined.

- **291**, every 480, 1 bus, window 12:30-16:45, 9 entries
  - Štíty, náměstí → Štíty, Heroltice: ok; slots 12:35 16:20, real 12:35 16:20; exact / within 3 / all 2 / 2 / 3; 10 min; typed 214 439
  - Štíty, Heroltice → Štíty, náměstí: ok; slots 12:45 16:31, real 12:45 16:31; exact / within 3 / all 2 / 2 / 3; 10 min; typed 224 450

### 276 Hněvkov-Zábřeh-Jestřebí-Maletín-Hynčina

Hněvkov - Nemile - Zábřeh - Jestřebí - Pobučí - Maletín, through Zábřeh. Read by the minutes: two buses. Bus 1: Hněvkov 13:00 -> Zábřeh NH, NH 14:03 -> Hněvkov, Hněvkov 14:55 -> Maletín, Maletín 15:59 -> Hněvkov, Hněvkov 17:00 -> Zábřeh, NH 18:11 -> Hněvkov (all chains 2-60 min at the same stop). Bus 2: Zábřeh 14:05 -> Pobučí, 14:45 -> Hněvkov, 15:30 -> Zábřeh žst, 16:45 -> Pobučí, 17:09 -> Zábřeh, 18:40 -> Maletín - Hynčina. No interval; each bus is one exact circuit every 480 (6 and 5 timed legs), Zábřeh end at the railway station so that the trips to and from NH are read there. Off: 12:35 Maletín - Zábřeh, 18:40 Hněvkov - Zábřeh and 18:40 Zábřeh - Hynčina (Hynčina stops on 277). Passing check ONE WAY at náměstí Osvobození: the Pobučí trips really start or end at the bus station, the line runs to the railway station.

- **276**, every 480, 1 bus, window 12:55-18:45, 82 entries
  - Zábřeh, Hněvkov, obchod → Zábřeh, železniční stanice: ok; slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 2; 25 min; typed 239
  - Zábřeh, železniční stanice → Zábřeh, Hněvkov, obchod: ok; slots 14:07, real 14:07; exact / within 3 / all 1 / 1 / 1; 26 min; typed 306
  - Zábřeh, Hněvkov, obchod → Maletín, točna: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 1 / 1; 59 min; typed 354
  - Maletín, točna → Zábřeh, Hněvkov, obchod: ok; slots 15:59, real 15:59; exact / within 3 / all 1 / 1 / 1; 59 min; typed 418
  - Zábřeh, Hněvkov, obchod → Zábřeh, železniční stanice: ok; slots 17:00, real 17:00 18:40; exact / within 3 / all 1 / 1 / 2; 25 min; typed 479
  - Zábřeh, železniční stanice → Zábřeh, Hněvkov, obchod: ok; slots 18:15, real 18:15; exact / within 3 / all 1 / 1 / 1; 25 min; typed 74
- **276 Pobučí**, every 480, 1 bus, window 14:00-17:40, 46 entries
  - Zábřeh, železniční stanice → Jestřebí, Pobučí, kulturní dům: ok; slots 14:11, real 14:11; exact / within 3 / all 1 / 1 / 1; 19 min; typed 310
  - Jestřebí, Pobučí, kulturní dům → Zábřeh, Hněvkov, obchod: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 3; 45 min; typed 344
  - Zábřeh, Hněvkov, obchod → Zábřeh, železniční stanice: ok; slots 15:30, real 15:30; exact / within 3 / all 2 / 2 / 3; 25 min; typed 389
  - Zábřeh, železniční stanice → Jestřebí, Pobučí, kulturní dům: ok; slots 16:51, real 16:51; exact / within 3 / all 1 / 1 / 2; 17 min; typed 470
  - Jestřebí, Pobučí, kulturní dům → Zábřeh, železniční stanice: ok; slots 17:09, real 17:09; exact / within 3 / all 1 / 1 / 1; 15 min; typed 8

### 277 Zábřeh-Hoštejn-Hynčina

Zábřeh - Kosov - Hoštejn - Hynčina. Two buses. Hynčina: in 13:00-19:00 2 out of Zábřeh (13:54, 15:37), 1 back (14:45; and 12:50); the 15:37 stays at Hynčina (outstation, inbound rate): one round 13:54 / 14:45, exact every 480. The Hoštejn and Kosov short trips of the other bus (13:45/14:01, 14:56, 16:30, 18:15) run over stops of the Hynčina road; out 3, back 2 at no repeating minute, so no branch (Step 8, listed). Passing check EACH WAY at rozcestí Kouty is these shorts.

- **277**, every 480, 1 bus, window 13:40-15:40, 33 entries
  - Zábřeh, železniční stanice → Hynčina, Dlouhá Ves: ok; slots 13:54, real 13:54 15:37; exact / within 3 / all 1 / 1 / 4; 48 min; typed 293
  - Hynčina, Dlouhá Ves → Zábřeh, železniční stanice: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 3; 42 min; typed 344

### 278 Zábřeh-Drozdov

Zábřeh - Drozdov. Drozdov 13:00, 14:17, 15:50, 18:30; Zábřeh žst 13:53, 14:50 (NH 14:45), 16:18, 18:08: 4 each way, no interval (Z gaps 57, 88, 110): exact every 480 with four slots each way, 2 buses (one in reality with a gap 16:42-18:08 the timetable does not explain). Back by ČSA as the 15:50, so ČSA (only this trip) is on a line. M row 932278/6 -> 932289/11 at Zábřeh AS 13:15 / 13:17 is geometric (the 278 trip ends where the 289 round starts) and the round ends at Zábřeh žst 13:49 before the 278 13:53: the bus does 278 - 289 - 278 once; a sentence (folding a once-a-day loop into the 4-slot line would break its other three rounds).

- **278**, every 480, 2 buses, window 13:00-15:00, 16 entries
  - Zábřeh, železniční stanice → Drozdov: ok; slots 13:53 14:50, real 13:53 14:50; exact / within 3 / all 4 / 4 / 8; 21 min; typed 67 292 349 437
  - Drozdov → Zábřeh, železniční stanice: ok; slots 13:00 14:17, real 13:00 14:17; exact / within 3 / all 4 / 4 / 7; 19 min; typed 89 239 316 409

### 289 Zábřeh-Lukavice-Lesnice-Zábřeh

Zábřeh - Rájec - Zvole - Lukavice and rounds through Leština and Lesnice; nine trips 12:15-16:19 of several kinds. Mírov round 15:05 / 15:45 (Lukavice Slavoňov, Květín náves, Mírov) exact every 480, one bus. Zábřeh 13:45 to Dubicko, škola (via IV. škola and Postřelmov, Nový dvůr, only on this trip) arrives 14:22; 275/14 leaves Dubicko, škola 14:31 to Zábřeh and nothing else ends or starts there: one bus, modelled as "289 + 275" every 480. Lukavice Vlachov round (14:00 / 14:17), midday Dubicko Textil trips and the two town rounds (13:17 = the 278 bus, 14:00) run over stops of other lines (Step 8, listed). Lukavice, náves is on 289 only at 13:00 (and 252 14:08 / 14:35): coverage exception, owner check.

- **289**, every 480, 1 bus, window 15:00-15:50, 25 entries
  - Zábřeh, autobusová stanice → Mírov: ok; slots 15:05, real 15:05; exact / within 3 / all 1 / 1 / 2; 37 min; typed 364
  - Mírov → Zábřeh, autobusová stanice: ok; slots 15:45, real 15:45; exact / within 3 / all 1 / 1 / 2; 34 min; typed 404
- **289 + 275**, every 480, 1 bus, window 13:40-15:00, 18 entries
  - Zábřeh, autobusová stanice → Dubicko, škola: ok; slots 13:45, real 13:45; exact / within 3 / all 1 / 1 / 2; 37 min; typed 284
  - Dubicko, škola → Zábřeh, autobusová stanice: ok; slots 14:31, real 14:31; exact / within 3 / all 1 / 1 / 7; 21 min; typed 330

### 242 Mohelnice,aut.st.-Mohelnice,žel.st.

Town line Mohelnice AS - SIEMENS - railway station. AS: :37 hourly, :00 odd hours, :07 even hours (exact all afternoon); station: :04 hourly, :25 odd, :35 even (14:35 missing). Every 120 with four slots each end, exact 27 / 29 of 30 over the day; 2 buses. One empty slot 13:00-19:00 (station 14:35), on the card.

- **242**, every 120, 2 buses, window 15:30-17:30, 16 entries
  - Mohelnice, autobusová stanice → Mohelnice, železniční stanice: ok; slots 15:37 16:07 16:37 17:00, real 15:37 16:07 16:37 17:00; exact / within 3 / all 27 / 27 / 30; 13 min; typed 36 66 96 119
  - Mohelnice, železniční stanice → Mohelnice, autobusová stanice: ok; slots 16:04 16:35 17:04 17:25, real 16:04 16:35 17:04 17:25; exact / within 3 / all 29 / 29 / 30; 12 min; typed 3 24 63 94

### 241 Mohelnice-Mírov-Maletín-Borušov

Mohelnice - Řepová - Krchleby - Maletín - Borušov. One bus 14:30-17:35: SIEMENS 14:30 -> Borušov, 15:10 -> Mohelnice AS, 16:21 -> Borušov, 16:56 -> SIEMENS (0 min at Borušov, lay 0). Exact circuit every 480, one bus. Maletín rounds 12:40 / 13:12 and 18:40 / 19:20 (through Mírov) over the line's stops, listed. 241/13 SIEMENS 13:41 -> Řepová, rozc. Mírov 13:52, 253/10 Řepová 13:53 -> kino 14:06, 250/7 kino 14:07 -> Moravičany, most 14:17, 250/10 14:19 -> SIEMENS 14:27: every stop end and start one to one within 0-2 minutes, one bus changing number twice; once a day, a sentence on 241, 253 and 250 (its stops are all served).

- **241**, every 480, 1 bus, window 14:25-17:40, 58 entries
  - Mohelnice, SIEMENS autobusová stanice → Borušov, Svojanov, točna: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 2; 36 min; typed 329
  - Borušov, Svojanov, točna → Mohelnice, autobusová stanice: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 2; 35 min; typed 369
  - Mohelnice, autobusová stanice → Borušov, Svojanov, točna: ok; slots 16:21, real 16:21; exact / within 3 / all 1 / 1 / 1; 35 min; typed 440
  - Borušov, Svojanov, točna → Mohelnice, SIEMENS autobusová stanice: ok; slots 16:56, real 16:56; exact / within 3 / all 1 / 1 / 1; 39 min; typed 475

### 243 Mohelnice-Pavlov,Veselí

Mohelnice - Újezd - Líšnice - Pavlov, Veselí. One bus: Mohelnice 12:55, 14:30 (SIEMENS; AS 14:37), 16:10, 19:20; Veselí 13:15, 15:15, 17:00. In 13:00-19:00 out 3 (14:37, 16:10, 19:20 just after), back 3; no interval (every 96 hits 12:55 / 14:31 / 16:07 but not Veselí). Exact every 480, out 14:37 / 16:10 / 19:20 and back 13:15 / 15:15 / 17:00 - the slots that let one bus run the 29-minute road through Pavlov, obecní úřad (only the 14:30 goes there; the stop has no other line); with the 12:55 instead it would need 2 buses.

- **243**, every 480, 1 bus, window 15:30-17:30, 20 entries
  - Mohelnice, autobusová stanice → Pavlov, Veselí, restaurace: ok; slots 16:10, real 16:10; exact / within 3 / all 3 / 3 / 7; 29 min; typed 139 336 429
  - Pavlov, Veselí, restaurace → Mohelnice, autobusová stanice: ok; slots 17:00, real 17:00; exact / within 3 / all 3 / 3 / 7; 20 min; typed 254 374 479

### 247 Palonín-Loštice-Moravičany

Loštice - Moravičany, železniční stanice (to the trains). Loštice :40, station :05, hourly all day: every 60, exact 14 / 14 of 15 and 15 of 16, one bus. Palonín rounds (14:05 / 14:30, 18:50 / 18:58) over stops 244 serves, listed.

- **247**, every 60, 1 bus, window 15:30-17:30, 10 entries
  - Loštice, náměstí → Moravičany, železniční stanice: ok; slots 15:40 16:40, real 15:40 16:40; exact / within 3 / all 14 / 14 / 15; 9 min; typed 39
  - Moravičany, železniční stanice → Loštice, náměstí: ok; slots 16:05 17:05, real 16:05 17:05; exact / within 3 / all 14 / 15 / 16; 9 min; typed 4

### 249 Mohelnice-Bouzov-Luká-Bohuslavice

Mohelnice - Loštice - Bouzov - Luká - Bohuslavice. Bus: Mohelnice 14:20 -> Bohuslavice 15:24, 15:50 -> Bouzov 16:20, 16:55 -> Mohelnice (SIEMENS). Exact circuit every 480, three legs, one bus. Short Mohelnice - Bouzov trips (16:05, 19:10, 19:35) and the 12:45 from Luká over the line's stops, listed. At Bouzov 890303 / 890306 (Olomoucko) arrive and leave in their own minutes; 249/11 arrives 16:33 as 890303/28 leaves 16:33, but 890303 has its own bus there since 16:00: no switching read.

- **249**, every 480, 1 bus, window 14:15-17:30, 41 entries
  - Mohelnice, autobusová stanice → Bohuslavice: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 1; 64 min; typed 319
  - Bohuslavice → Bouzov, náměstí: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 1; 30 min; typed 409
  - Bouzov, náměstí → Mohelnice, autobusová stanice: ok; slots 16:55, real 16:55; exact / within 3 / all 1 / 1 / 6; 26 min; typed 474

### 250 Mohelnice-Moravičany-Bílá Lhota

Mohelnice - Moravičany - Řimice - Bílá Lhota - Hradečná. One bus: Mohelnice 12:40, 14:30, 16:00, 18:15; Hradečná 13:15, 15:15, 16:45. 14:30 / 16:00 and 15:15 / 16:45 are 90 min apart, but every 90 leaves 4 of 8 slots 13:00-19:00 without a bus (13:00, 17:30, 13:45, 18:15); exact every 480 with three slots each way (out 14:30, 16:00, 18:15, back 13:15, 15:15, 16:45), one bus. Stop list by Bílá Lhota, náměstí, as two of the three typed outbound minutes go; the 14:30 goes by Měník and Měrotín (named on the card; Měrotín, náves is served by 890303, 890304, 890307 of the Olomoucko sheet, coverage exception).

- **250**, every 480, 1 bus, window 15:30-17:30, 32 entries
  - Mohelnice, autobusová stanice → Bílá Lhota, Hradečná, náves: ok; slots 16:00, real 16:00; exact / within 3 / all 3 / 3 / 4; 34 min; typed 74 329 419
  - Bílá Lhota, Hradečná, náves → Mohelnice, autobusová stanice: ok; slots 16:45, real 16:45; exact / within 3 / all 3 / 3 / 3; 34 min; typed 254 374 464

### 251 Mohelnice-Líšnice-Moravská Třebová

Mohelnice - Studená Loučka - Gruna - Moravská Třebová and rounds through Podolí and Líšnice. MT road: out of Mohelnice žst 13:32, 14:46, 16:06, 18:46, back 12:28, 14:30, 16:30, 19:33; 13:00-19:00 out 4, back 2 - two buses come back (14:30, 16:30), the 16:06 and 18:46 stay at Moravská Třebová or end their day: inbound rate, exact every 480 (13:32, 14:46 / 14:30, 16:30), 2 buses. At Moravská Třebová the Svitavsko lines (680861, 680880-883, 700860, 700870) arrive and leave in every quarter hour; no pair repeats with 251. Líšnice: Podolí, Vyšehorky and Líšnice, náves are only on these rounds: "251 Líšnice" every 480 with Mohelnice 13:00 out and 13:16 back and the 15:45 round from the bus station (the 14:25 and 18:10 rounds start at SIEMENS and are listed), one bus.

- **251**, every 480, 2 buses, window 13:00-15:00, 28 entries
  - Mohelnice, železniční stanice → Moravská Třebová, autobusové nádraží: ok; slots 13:32 14:46, real 13:32 14:46; exact / within 3 / all 3 / 3 / 8; 48 min; typed 271 345
  - Moravská Třebová, autobusové nádraží → Mohelnice, železniční stanice: ok; slots 14:30, real 14:30; exact / within 3 / all 2 / 2 / 6; 39 min; typed 329 449
- **251 Líšnice**, every 480, 1 bus, window 12:55-16:15, 24 entries
  - Mohelnice, autobusová stanice → Líšnice, rozcestí: ok; slots 13:00, real 13:00 15:45; exact / within 3 / all 1 / 1 / 5; 15 min; typed 239
  - Líšnice, rozcestí → Mohelnice, autobusová stanice: ok; slots 13:16, real 13:16; exact / within 3 / all 1 / 1 / 4; 15 min; typed 255
  - Mohelnice, autobusová stanice → Mohelnice, autobusová stanice: ok; slots 15:45, real 15:45; exact / within 3 / all 1 / 1 / 2; 25 min; typed 404

### 252 Mohelnice-Dubicko-Lukavice-Zvole

Mohelnice - Třeština - Police - Dubicko - Lukavice - Zvole. Bus: Mohelnice 14:25 -> Zvole, Zvole - Dubicko, Textil round (15:30 / 15:50), Zvole 16:10 -> Mohelnice, 17:37 -> Zvole, 18:25 -> Mohelnice. Exact every 480, two slots each way, one bus (the Textil round is over stops of the line, listed). The 16:15 Mohelnice -> Zvole is a second bus ending at Zvole (out 3, back 2 13:00-19:00: inbound rate). Lukavice short (14:08 / 14:35) leaves Lukavice, náves without a line: owner check with its cost (1 bus).

- **252**, every 480, 1 bus, window 14:20-16:20, 27 entries
  - Mohelnice, autobusová stanice → Zvole: ok; slots 14:25, real 14:25 16:15; exact / within 3 / all 2 / 2 / 5; 46 min; typed 36 324
  - Zvole → Mohelnice, autobusová stanice: ok; slots 16:10, real 16:10; exact / within 3 / all 2 / 2 / 3; 35 min; typed 84 429

### 253 Mohelnice-Mírov

Mohelnice - Libivá - Květín - Řepová - Mírov. One bus all afternoon between the bus station, SIEMENS, the railway station and Mírov (8 trips 13:00-17:48). Mohelnice 13:00, 14:35, 15:30, 17:10, Mírov 13:20, 15:10, 15:58, 17:30: no interval (every 240 would put 17:00 / 17:20 against the real 17:10 / 17:30). One exact circuit every 480 with 8 timed legs and two short empty hops between the Mohelnice stops; one bus. Květín round 18:20 listed.

- **253**, every 480, 1 bus, window 12:55-17:50, 62 entries
  - Mohelnice, autobusová stanice → Mírov: ok; slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 2; 17 min; typed 239
  - Mírov → Mohelnice, SIEMENS autobusová stanice: ok; slots 13:20, real 13:20 15:10; exact / within 3 / all 1 / 1 / 2; 18 min; typed 259
  - Mohelnice, SIEMENS autobusová stanice → Mohelnice, železniční stanice: not timed (empty to the railway station)
  - Mohelnice, železniční stanice → Mírov: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 25 min; typed 334
  - Mírov → Mohelnice, železniční stanice: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 1; 20 min; typed 369
  - Mohelnice, železniční stanice → Mírov: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 1; 25 min; typed 389
  - Mírov → Mohelnice, autobusová stanice: ok; slots 15:58, real 15:58; exact / within 3 / all 1 / 1 / 3; 17 min; typed 417
  - Mohelnice, autobusová stanice → Mírov: ok; slots 17:10, real 17:10; exact / within 3 / all 1 / 1 / 1; 19 min; typed 9
  - Mírov → Mohelnice, SIEMENS autobusová stanice: ok; slots 17:30, real 17:30; exact / within 3 / all 1 / 1 / 1; 18 min; typed 29
  - Mohelnice, SIEMENS autobusová stanice → Mohelnice, autobusová stanice: not timed (empty to the bus station)

### 244 Mohelnice-Loštice-Bílá Lhota-Litovel

Mohelnice - Loštice - Palonín - Bílá Lhota - Mladeč - Litovel. Two buses, each read through the minutes: Litovel 13:00 -> SIEMENS, SIEMENS 14:25 -> Litovel, Litovel 15:40 -> Loštice, Loštice 16:20 -> Bouzov, Podolí (nothing leaves there after: empty back); and Mohelnice 13:20 -> Papcel, Papcel 14:10 -> Mohelnice, SIEMENS 17:32 -> Bílá Lhota, 18:00 -> Loštice (empty to Mohelnice). Each one exact circuit every 480. Bílá Lhota, Hrabí and Bouzov, Podolí stops are only on the 16:20. The Loštice M rows (16:09 -> 246 16:13, 18:11 -> 246 18:12) are read as connections (see 246).

- **244**, every 480, 1 bus, window 12:55-16:45, 54 entries
  - Litovel, autobusové nádraží → Mohelnice, SIEMENS autobusová stanice: ok; slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 1; 41 min; typed 239
  - Mohelnice, SIEMENS autobusová stanice → Litovel, autobusové nádraží: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 1; 42 min; typed 324
  - Litovel, autobusové nádraží → Loštice, náměstí: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 1; 29 min; typed 399
  - Loštice, náměstí → Bouzov, Podolí, rozcestí náves: ok; slots 16:20, real 16:20; exact / within 3 / all 1 / 1 / 2; 19 min; typed 439
  - Bouzov, Podolí, rozcestí náves → Litovel, autobusové nádraží: not timed (empty, no stops on the way)
- **244 Papcel**, every 480, 1 bus, window 13:15-18:20, 49 entries
  - Mohelnice, autobusová stanice → Litovel, Papcel: ok; slots 13:20, real 13:20; exact / within 3 / all 1 / 1 / 2; 39 min; typed 259
  - Litovel, Papcel → Mohelnice, autobusová stanice: ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 2; 50 min; typed 309
  - Mohelnice, autobusová stanice → Bílá Lhota, náměstí: ok; slots 17:40, real 14:30 17:40; exact / within 3 / all 1 / 1 / 3; 19 min; typed 39
  - Bílá Lhota, náměstí → Loštice, náměstí: ok; slots 18:00, real 18:00; exact / within 3 / all 1 / 1 / 1; 11 min; typed 59
  - Loštice, náměstí → Mohelnice, autobusová stanice: not timed (empty, no stops on the way)

### 245 Mohelnice-Vranová Lhota

Mohelnice - Loštice - Vlčice - Jeřmaň - Kozov - Vranová Lhota. One bus: 12:45 Vranová -> SIEMENS, 13:30 -> Jeřmaň and back 14:00, 14:25 -> Vranová, 15:37 -> Loštice, 16:20 -> Vranová Lhota, ObÚ, 16:46 -> Loštice, 18:30 SIEMENS -> Vranová (home). Modelled 14:25-17:11 as an exact circuit every 480 with an empty run Loštice - SIEMENS (8 km; the M row says the bus becomes 246 17:13, read as a connection). Midday Jeřmaň round over the line's stops, listed. At Vranová Lhota, ObÚ 680865 (Svitavsko) turns in its own minutes; no switching.

- **245**, every 480, 1 bus, window 14:20-17:15, 45 entries
  - Mohelnice, SIEMENS autobusová stanice → Vranová Lhota, Vranová: ok; slots 14:25, real 14:25; exact / within 3 / all 2 / 2 / 3; 45 min; typed 324
  - Vranová Lhota, Vranová → Loštice, náměstí: ok; slots 15:37, real 15:37; exact / within 3 / all 1 / 1 / 3; 28 min; typed 396
  - Loštice, náměstí → Vranová Lhota, obecní úřad: ok; slots 16:20, real 14:42 16:20; exact / within 3 / all 1 / 1 / 6; 25 min; typed 439
  - Vranová Lhota, obecní úřad → Loštice, náměstí: ok; slots 16:46, real 15:40 16:46; exact / within 3 / all 1 / 1 / 4; 25 min; typed 465
  - Loštice, náměstí → Mohelnice, SIEMENS autobusová stanice: not timed (empty, no stops on the way)

### 248 Mohelnice-Loštice-Pavlov,Radnice

Mohelnice - Loštice - Žádlovice - Pavlov, Radnice. One bus: SIEMENS 14:30 -> Pavlov, 15:15 -> Loštice, 16:20 -> Pavlov, 16:50 -> Loštice, 19:20 -> Pavlov, 19:40 -> Mohelnice. Exact circuit every 480 of 14:30-17:05 with an empty run Loštice - SIEMENS. Pavlov, Radnice and Žádlovice stops only on 248. M row 933248/14 -> 933249/14 at Loštice: 249/14 started at Bouzov 16:55 and passes Loštice, a connection.

- **248**, every 480, 1 bus, window 14:25-17:10, 30 entries
  - Mohelnice, SIEMENS autobusová stanice → Pavlov, Radnice: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 3; 31 min; typed 329
  - Pavlov, Radnice → Loštice, náměstí: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 2 / 4; 15 min; typed 374
  - Loštice, náměstí → Pavlov, Radnice: ok; slots 16:20, real 14:45 16:20; exact / within 3 / all 1 / 1 / 8; 16 min; typed 439
  - Pavlov, Radnice → Loštice, náměstí: ok; slots 16:50, real 16:50; exact / within 3 / all 1 / 1 / 3; 15 min; typed 469
  - Loštice, náměstí → Mohelnice, SIEMENS autobusová stanice: not timed (empty, no stops on the way)

## Found in the data

- Every licence has one version valid on 15 Dec 2026; the 9 Dec export holds older versions that end on 12 Dec.
- 932217 Šumperk - Leština - Úsov - Klopina runs only on Saturdays; 932294 Zábřeh - Jestřebí - Dolní Bušínov and 933240 Mohelnice - Loštice - Bouzov have no trip in January. None is on a sheet.
- No trip lists a stop twice in a row, none is out of tariff order, none crosses a border.
- Zábřeh, NH (past Olomoucká) is where many afternoon trips start or end; the lines are read at the railway or bus station instead, with NH on the stop lists where the line passes it.

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Vehicles: there is no vehicle record yet; every pairing above is read from the timetable alone.
- The save: the 2 Dec 2026 export has rail lines only, so whether any of these bus lines is already built could not be read; the built register has no card for this sheet.
- The train of this sheet (plan: one) is not part of this design.
- Guaranteed connections and timed hubs; stands. The sheet page: buses and 06_render were not run.

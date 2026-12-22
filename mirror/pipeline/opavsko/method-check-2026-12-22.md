# Method check, Opava and Opavsko · Hlučínsko, 22 Dec 2026

Timetable: CIS JŘ exports of 11 Dec 2026, service day Tue 15 Dec 2026 (`method-check-2026-12-15.md` has what changed since October). The draft of 12 Dec was
rebuilt by the rules of 22 Dec 2026 (`kb/rules/bus-sheets.md`, "Simplified cards"): plain two-row lines; an even interval from 4 trips each way, with at least the
real number of departures in 12:00–20:00 and short trips counted on the longer line's road; exact times every 480 for 3 trips or fewer and for school and shift
trips; through trips joined where the link is regular or carries something no other line does, else named; switching trips joined only where that saves a bus and fits in 2 to 4 rows.
The interval is the plainest one (30, 40, 60, 80, 90, 120, 160, 180, 240) with at least the real number of departures and nearest to it. Every line is in `authoring/lines_1222.py`.
Revised the same evening after the independent review (section 7).

## 1. Every line

Real and typed: departures of the public line in 12:00–20:00, out / back (`authoring/finish_1222.py`, `audit-typed.txt`). Exact: buses and Simutrans lines if every real trip
kept its own minute (every 480), worked out line by line before the interval form was chosen. Rows count timed rows; × departures a row; buses in brackets.

| Line | Draft of 12 Dec | Now | Real out / back | Typed out / back | Buses | Exact: buses |
|---|---|---|---|---|---|---|
| 201 | 201 every 12 (4) | 201 every 12, 2 rows × 1 (4) | 35 / 38 | 40 / 40 | 4 → 4 | – |
| 202 | 202 every 12 (3) | 202 every 12, 2 rows × 1 (4) | 35 / 34 | 40 / 40 | 3 → 4 | – |
| 203 | 203 every 12 (4) | 203 every 12, 2 rows × 1 (5) | 37 / 37 | 40 / 40 | 4 → 5 | – |
| 204 | 204 every 60 (5) | 204 every 60, 2 rows × 3 (5) | 22 / 24 | 24 / 24 | 5 → 5 | – |
| 211 | 211 every 60 (1) | 211 every 60, 2 rows × 1 (1); 211 špička every 480, 2 rows × 1 (1) | 8 / 9 | 9 / 9 | 1 → 2 | 4 in 2 |
| 212 | 212 every 120 (2) | 212 every 40, 2 rows × 1 (2) | 10 / 9 | 12 / 12 | 2 → 2 | 4 in 2 |
| 213 | 213 every 30 (2) | 213 every 30, 2 rows × 1 (2) | 16 / 15 | 16 / 16 | 2 → 2 | – |
| 214 | none | 214 every 480, 2 rows × 1 (1) | 1 / 0 | 1 / 1 | 0 → 1 | – |
| 215 | 215 every 80 (2) | 215 every 40, 2 rows × 1 (2) | 8 / 9 | 12 / 12 | 2 → 2 | 4 in 2 |
| 216 | 216 every 120 (2) | 216 every 30, 2 rows × 1 (2) | 13 / 14 | 16 / 16 | 2 → 2 | – |
| 217 | 217 every 60 (1) | 217 every 60, 2 rows × 1 (1); 217 Divadlo every 480, 2 rows × 3 (1); 217 Otice every 480, 2 rows × 1 (1) | 10 / 10 | 12 / 12 | 1 → 3 | 3 in 3 |
| 218 | 218 every 120 (2) | 218 every 40, 2 rows × 1 (2); 218 Dolní náměstí every 80, 2 rows × 1 (1) | 18 / 18 | 18 / 18 | 2 → 3 | – |
| 219 | 219 every 120 (2) | 219 every 30, 2 rows × 1 (2) | 15 / 14 | 16 / 16 | 2 → 2 | – |
| 220 | 220 every 60 (2) | 220 every 60, 2 rows × 2 (2) | 13 / 13 | 16 / 16 | 2 → 2 | – |
| 222 | 222 every 480 (1) | 222 every 480, 2 rows × 2 (1) | 2 / 1 | 2 / 2 | 1 → 1 | – |
| 223 | 223 every 480 (1) | 223 every 480, 2 rows × 1 (1) | 0 / 1 | 1 / 1 | 1 → 1 | – |
| 232 | 232 every 480 (1) | 232 every 480, 2 rows × 2 (2) | 2 / 2 | 2 / 2 | 1 → 2 | – |
| 233 | 233 every 120 (2) | 233 every 480, 2 rows × 3 (2) | 5 / 5 | 5 / 5 | 2 → 2 | – |
| 234 | 234 every 180 (1) | 234 every 480, 2 rows × 3 (1); 234 + 261 every 480, 4 rows × 1 (1) | 2 / 3 | 4 / 4 | 1 → 2 | – |
| 235 | 235 every 90 (1) | 235 every 80, 1 row × 1 (1) | 6 / 1 | 6 / 1 | 1 → 1 | 1 in 1 |
| 236 | 236 + 237 Staré Oldřůvky every 120 (1); 236 + 237 Dvorce every 120 (1); 236 Podlesí every 480 (1) | 236 every 80, 2 rows × 1 (1); 236 Podlesí every 480, 3 rows × 2 (1); 236 + 237 every 480, 2 rows × 1 (1) | 12 / 8 | 12 / 9 | 3 → 3 | 5 in 3 |
| 237 | none | 237 Dvorce every 480, 2 rows × 2 (1); 237 Staré Oldřůvky every 480, 2 rows × 3 (1) | 7 / 3 | 9 / 3 | 0 → 2 | – |
| 238 | 238 every 90 (1); 238 Klokočůvek every 240 (1) | 238 every 90, 2 rows × 1 (1); 238 + 235 every 480, 2 rows × 1 (1) | 6 / 7 | 6 / 7 | 2 → 2 | 5 in 3 |
| 240 | 240 every 120 (3) | 240 every 80, 2 rows × 1 (2); 240 + 233 every 480, 2 rows × 1 (1); 245 + 240 + 233 every 480, 2 rows × 1 (1) | 6 / 8 | 8 / 8 | 3 → 4 | 7 in 4 |
| 241 | 241 every 120 (4); 241 Lipina every 480 (1) | 241 every 80, 2 rows × 1 (2); 241 Zálužné every 480, 2 rows × 1 (1); 241 Lipina every 480, 2 rows × 1 (1) | 7 / 7 | 8 / 8 | 5 → 4 | 6 in 3 |
| 242 | 242 every 120 (3) | 242 every 60, 2 rows × 1 (2) | 6 / 5 | 8 / 8 | 3 → 2 | 6 in 2 |
| 243 | 243 every 480 (1) | 243 every 480, 2 rows × 2 (2) | 2 / 1 | 2 / 2 | 1 → 2 | – |
| 244 | 244 every 480 (1) | 244 every 480, 2 rows × 1 (1) | 0 / 1 | 1 / 1 | 1 → 1 | – |
| 245 | 245 every 80 (1); 245 zámek every 480 (1) | 245 every 480, 2 rows × 2 (1); 245 + 262 every 480, 4 rows × 1 (1) | 5 / 4 | 5 / 4 | 2 → 2 | – |
| 246 | 246 every 60 (3) | 246 every 60, 2 rows × 1 (2); 246 Dolní Životice every 480, 2 rows × 2 (1) | 10 / 9 | 10 / 10 | 3 → 3 | 6 in 4 |
| 247 | 247 every 480 (1) | 247 every 480, 2 rows × 2 (1); 247 + 233 every 480, 3 rows × 1 (1); 247 + 267 every 480, 4 rows × 1 (1) | 5 / 3 | 5 / 3 | 1 → 3 | – |
| 248 | 248 every 60 (2) | 248 every 60, 2 rows × 1 (2); 248 + 249 Stěbořice every 480, 3 rows × 1 (1) | 6 / 7 | 9 / 11 | 2 → 3 | 3 in 2 |
| 249 | 249 every 120 (1); 249 Tábor every 480 (1) | 249 every 90, 2 rows × 1 (1); 249 + 260 školní every 480, 3 rows × 1 (1) | 10 / 5 | 13 / 5 | 2 → 2 | 6 in 4 |
| 250 | 250 every 480 (1); 250 Krnov every 480 (1); 250 Holasovice every 480 (1) | 250 Úblo every 480, 2 rows × 1 (1); 250 Krnov every 480, 2 rows × 1 (1); 250 + 260 + 249 every 480, 3 rows × 1 (1) | 6 / 3 | 7 / 3 | 3 → 3 | – |
| 251 | 251 every 60 (1) | 251 every 60, 2 rows × 1 (1) | 6 / 6 | 8 / 8 | 1 → 1 | 2 in 1 |
| 252 | 252 + 255 every 120 (2); 252 every 120 (1) | 252 + 255 every 120, 2 rows × 1 (2); 252 + 255 Třebom every 480, 2 rows × 1 (1); 252 every 90, 2 rows × 1 (1) | 9 / 7 | 10 / 11 | 3 → 4 | 9 in 4 |
| 253 | 253 every 60 (2); 253 Vrbka every 120 (1) | 253 every 60, 2 rows × 1 (2); 253 Vrbka every 80, 2 rows × 1 (1) | 10 / 10 | 14 / 14 | 3 → 3 | 6 in 2 |
| 254 | 254 every 90 (2) | 254 every 60, 2 rows × 1 (2) | 8 / 5 | 9 / 9 | 2 → 2 | 4 in 3 |
| 256 | none | 256 every 480, 2 rows × 1 (1); 256 Kouty every 480, 2 rows × 1 (1) | 2 / 2 | 2 / 2 | 0 → 2 | – |
| 257 | 257 every 480 (1) | 257 every 480, 2 rows × 2 (1); 257 Suché Lazce every 480, 2 rows × 1 (1); 257 + 285 + 270 every 480, 2 rows × 1 (1) | 4 / 2 | 4 / 3 | 1 → 3 | – |
| 259 | 259 every 480 (1) | 259 every 480, 4 rows × 1 (1); 259 Hlavnice every 480, 2 rows × 1 (1) | 6 / 3 | 6 / 6 | 1 → 2 | – |
| 260 | 260 every 240 (1); 260 Heřmanice every 480 (1) | 260 every 90, 2 rows × 1 (2); 260 + 920 every 480, 2 rows × 1 (1) | 9 / 6 | 11 / 7 | 2 → 3 | 7 in 6 |
| 261 | 261 every 120 (2) | 261 every 80, 2 rows × 1 (2) | 8 / 3 | 7 / 7 | 2 → 2 | 7 in 4 |
| 262 | 262 every 120 (3); 262 Skřipov every 480 (1) | 262 every 60, 2 rows × 1 (3) | 8 / 8 | 8 / 9 | 4 → 3 | 6 in 4 |
| 263 | 263 every 120 (2) | 263 every 90, 2 rows × 1 (2) | 7 / 5 | 6 / 6 | 2 → 2 | 4 in 3 |
| 264 | 264 every 120 (2) | 264 every 480, 2 rows × 3 (2); 264 Suché Lazce every 480, 2 rows × 1 (1) | 4 / 3 | 4 / 4 | 2 → 3 | – |
| 270 | 270 every 80 (2) | 270 every 90, 2 rows × 1 (2) | 5 / 5 | 5 / 6 | 2 → 2 | 3 in 1 |
| 275 | none | 275 every 480, 2 rows × 3 (2) | 3 / 1 | 3 / 3 | 0 → 2 | 3 in 1 |
| 281 | 281 every 60 (3) | 281 every 60, 2 rows × 1 (3); 281 Kobeřice every 120, 2 rows × 1 (1); 281 + 254 every 480, 2 rows × 1 (1) | 14 / 8 | 13 / 14 | 3 → 5 | 11 in 5 |
| 282 | 282 every 120 (1) | 282 every 160, 2 rows × 1 (1); 282 Hlučín every 90, 2 rows × 1 (1) | 8 / 7 | 8 / 9 | 1 → 2 | 6 in 4 |
| 283 | none | 283 every 480, 2 rows × 1 (1) | 1 / 0 | 1 / 1 | 0 → 1 | – |
| 284 | 284 every 120 (1) | 284 every 90, 2 rows × 1 (1) | 5 / 1 | 5 / 6 | 1 → 1 | 2 in 1 |
| 285 | 285 every 120 (2) | 285 every 60, 2 rows × 1 (2) | 7 / 8 | 9 / 9 | 2 → 2 | 5 in 3 |
| 290 | 290 every 120 (4) | 290 every 120, 2 rows × 4 (4) | 15 / 9 | 16 / 16 | 4 → 4 | – |
| 292 | 292 every 160 (1); 292 Strahovice every 160 (1) | 292 every 160, 2 rows × 1 (1); 292 Strahovice every 160, 2 rows × 1 (1); 292 B every 160, 2 rows × 1 (1); 292 Hlučín every 480, 2 rows × 3 (2) | 13 / 10 | 12 / 13 | 2 → 5 | – |
| 293 | 293 every 96 (1); 293 ŽD every 480 (1) | 293 every 120, 2 rows × 1 (1); 293 ŽD every 480, 2 rows × 1 (1) | 4 / 5 | 5 / 5 | 2 → 2 | 4 in 3 |
| 678 | 678 every 144 (2) | 678 every 80, 2 rows × 1 (3); 678 Fulnek every 480, 2 rows × 2 (1) | 9 / 6 | 8 / 8 | 2 → 4 | 8 in 4 |
| 920 | 920 every 120 (4); 920 Rýmařov every 120 (3); 920 Opava every 480 (1) | 920 every 90, 2 rows × 1 (3); 920 Šumperk every 480, 2 rows × 3 (3) | 11 / 9 | 10 / 9 | 8 → 6 | 11 in 6 |
| 923 | 923 every 480 (1) | 923 every 480, 2 rows × 1 (1) | 1 / 1 | 1 / 1 | 1 → 1 | – |
| 075 | 075 every 20 (4) | 075 every 20, 2 rows × 1 (4) | 24 / 24 | 24 / 24 | 4 → 4 | – |

- How the interval's minutes were chosen: the fewest buses with turns of at least 2 minutes, then the most real departures within 3 minutes, then the most exact ones.
- **Spacing on shared roads** (`audit/spacing_check.py`, all seven designs, mean wait 12:00–20:00): 240 and 241 left Vítkov together 6 times; 240 moved from 12:18 / 12:36 to 12:05 / 13:13, so the wait Vítkov – Opava falls from 19.6 to 15.1 min (real 22.4), 2 buses, turns 2 min at Vítkov after the longest real run (66 min, the 14:58) and 31 at Opava.
  A shift of the whole line by −16 gives the same wait but would run 6 minutes behind 240 + 233 at Hradec. Left: 201 + 202 (2 min, a town ring on its real minutes), 253 + 254 (1 min); 260 + 920, 218 + 204 and 282 + 282 Hlučín are not together often enough to be listed.
- Lower totals than the real trips on 261, 263, 281, 292 and 678 are short trips on different stretches of the road (261: Březová 16:09 and Fulnek 15:45; 263: Pustá Polom – Hlubočec 14:50; 281: Sudice – Třebom 12:55;
  292: Chuchelná – Strahovice 14:01; 678: Bílovec – Fulnek 13:23). Counted stop by stop on the typed road (`less` in typed.json) 261, 263 and 292 have as many departures as the real ones everywhere.
- One departure fewer than in reality: 920 between Bruntál and Rýmařov (10 for 11; the price of not typing 678 + 920), 247 and 281 at a few stops, because a real trip that starts before 12:00 passes them after it.
- 60 kept where 80 or 90 would give enough departures but miss the minutes: 242 (mean distance of the real trips 9 min against 17), 248 (5 against 16) and 251 (4 against 20), all with the same number of buses.
  260 stays on 90 (15 min; 24 at 120). 235, 236, 240, 241, 253 Vrbka, 261 and 678 run every 80, 218 Dolní náměstí too.
- More than twice the buses of the draft: 217 (3 for 1: Divadlo trips between the hours, and the road by Otice, statek), 257 (3 for 1: Suché Lazce, and the through run to Poruba), 275 (2, was not in the draft: three real trips from Opava) and 292 (5 for 2: 13 real trips out against 6 on the built lines).
- Returns with no real bus, only to bring the bus back in time: 234 Vítkov 16:20, 264 Těškovice 15:30. Each saves a bus.
- 3 real trips or fewer one way, but on an interval, because it saves a bus each (coordinator, 22 Dec, evening): 253 Vrbka every 80, 282 every 160, 284 every 90; 275 stays every 480 with the real 15:21 moved to 15:33 (2 buses for 3).
  253 Vrbka every 120 gave 4 departures each way between Pusté Jakartice and Oldřišov against 7 and 5 real ones, every 80 gives 6. Its phase keeps the real 14:20, leaves Vrbka 4 minutes after the real 15:00 and stays 10 minutes from 253 at Opava, 4 at Služovice and 3 at Pusté Jakartice, where the two roads meet again (Offsets 9 / 49 and 69 / 29 leave Opava in the same minute as 253 twice).
  Turns with the longest real running times: 284 2 and 29 min, 253 Vrbka 7 and 5, 282 50 and 13, 275 at least 2 (Opava 15:31 → 15:33).
- Minutes are also chosen so that two Simutrans lines of one number never leave a stop within 5 minutes of each other. Left: 253 and 253 Vrbka at Služovice and Oldřišov (2 and 3 min) and 249 and its school loop at Jamnice (4 min), all real minutes;
  281 + 254 and 281 at Bolatice (4 min, the morning trip's slot); 252 + 255 and the Třebom bus at Rohov (3 min, different ends); 217 Otice and 217 on the last stops to Divadlo (3 min).
- 235 needs as many buses in the exact form; the interval is the plainer card.
- The two pages' stop lists: each row takes the road of one real trip (`road` in the spec, named under the list on the card). Where the real buses use two roads, out and back take one each if
  another line does not serve the second one (262 Slatina and Výškovice); 241 Zálužné, 264 Suché Lazce and 238 by Loučky, škola have a line or a row of their own, 261's Hladké Životice has 614. The page lists the stops that get a bus one way only.

## 2. Lines that change number

Evidence: JDF Navaznosti rows marked "bez přestupu" with both trips running on the 15th (`authoring/through_1215.py`), and the plates of 20 Oct (`authoring/chains_2010.py`).
Buses: joined against each number apart (each part its own every-480 line, or the same interval), every real trip typed.

| Line | Link | Evidence | Joined / apart |
|---|---|---|---|
| 234 + 261 | Březová, škola 13:07 → 13:14; back 5:54 → 6:00 | through, both rows in the JDF; bus 23-1006 | 1 / 2 |
| 236 + 237 | Budišov 16:16 → 16:17 and 17:30 → 17:30 (Dvorce) | through, both rows; bus 23-1008 | 1 / 2 |
| 238 + 235 | Klokočůvek 15:25 | through; bus 23-1006 | 1 / 2 |
| 240 + 233 | Melč 15:01 → 15:02 and 19:13 → 19:15 | through, both rows; buses 23-2001, 23-1008 | 1 / 2 |
| 245 + 240 + 233 | Žimrovice 19:00, Melč 19:12 → 19:15 | through, both rows; bus 23-1006 | 1 / 3 |
| 245 + 262 | Branka, továrna 14:16 → 14:20 | through; bus 22-1010 ran the whole round (12:48–14:40) | 1 / 2 |
| 250 + 260 + 249 | Kamenec 14:28, Velké Heraltice 14:58 → 15:00, Tábor 15:05 → 15:06 | through, three rows; bus 22-1030 | 1 / 3 |
| 252 + 255 | Kobeřice, all day (12:45, 14:20, 16:25 out; 13:18, 14:18 back) | through, both ways; buses 22-0003, 22-1050, 22-1044 | 2 / 2 |
| 252 + 255 Třebom | Kobeřice 19:06 → 19:09, 16:44 → 16:45 | through, both ways | 1 / 2 |
| 257 + 285 + 270 | Štítina 13:00 → 13:03; back Mokré Lazce 9:37 | through, both rows; bus 22-0005, which also ran the 15:49 from Poruba, typed here with the morning's run on to Opava | 1 / 3 |
| 260 + 920 | Bruntál 16:21; back the same bus as 920 at 17:02 | through; bus 22-1015 | 1 / 2 |
| 281 + 254 | Bolatice 14:40; back 5:15 | through, both rows; the only 254 to and from Strahovice; from Hlučín the bus runs empty to Dolní Benešov | 1 / 2 |
| 247 + 233 | Moravice 13:45 → 13:45 | switching: the same bus on 20 Oct (22-1049), no JDF row; three rows | 1 / 2 |
| 247 + 267 | Jezdkovice 16:14 → 16:15, Nové Lublice 18:00 → 18:02 | switching: the same bus on 20 Oct (22-1047, 22-1049); four rows | 1 / 3 |
| 248 + 249 Stěbořice | Stěbořice, škola 13:49 → 13:55 | switching: bus 22-1011; three rows | 1 / 2 |
| 249 + 260 školní | Velké Heraltice, škola 13:42 → 13:45, and 250 at 13:07 | switching: bus 22-1026; three rows | 1 / 3 |

Judged and apart:
- **236 and 237 to Staré Oldřůvky:** no JDF row in the afternoon, only the same bus (23-2006, 23-1007). Apart: 236 every 80 minutes 1 bus + 237 Staré Oldřůvky 1 bus. Joined, the rounds of 14:40 and 15:35 from Vítkov overlap
  (2 buses) and 236 still needs its own: 3. So apart; every real 237 trip is typed (237 Dvorce, 237 Staré Oldřůvky, 236 + 237).
- **Through trips named on the cards, not typed** (once, one way, and both trips lie within 15 minutes of a departure): **075 → 281** at Hlučín (14:35, 15:05), **254 → 292** at Chuchelná (15:31), **292 → 282** at Píšť (13:55),
  **678 → 920** at Svinov (15:14 → 15:17) and **692 → 263** at Těškovice. The last one: JDF 902692, row "na spoj 57 navazuje v zastávce Těškovice,střed spoj 12 linky 902263 do Opavy (bez přestupu)", 11:45 from Bílovec, 12:02 → 12:05;
  on 20 Oct bus 6Z81352 (22-0106) ran 902692/57 and then 902263/12. The other 692 licence, 884692, has only plain connections at Těškovice.
- **201 ↔ 203, 202 → 204** (evening) the same: lines every 12 minutes.
- **290 → 292** at Ostrava: buses going home, once each. **263 ↔ 264** at Těškovice: a join saves nothing.

## 3. Lines built in the game (save export of 22 Dec 2026)

075, 290, 292 and 292S have times; every other bus line of the two pages has none (checked for all 800xxx lines of both pages).
- **075:** every 20, 11 / 18, 4 buses: the values of the timetable. One stop out: U Nemocnice on the way to Hlučín (no real trip stops there in that direction).
- **290:** only the 15:49 slot is wrong (15:54 now): Also at 48 → 53. The game's timed entry is the All off stop at Muglinovská, three minutes before sad B. Němcové, with the minutes of sad B. Němcové, so it leaves 3 minutes late. Real minutes there would be 20, 50, 100 and 115; the bus in at 17:20 would leave at 17:21, so 5 buses. Left as built.
  Paints in the save differ from the card's (under To check).
- **292 / 292S:** the timed entry is the All off stop at Muglinovská, and 72 and 12 are the minutes of sad B. Němcové. 292S leaves at 14:33, reaches Strahovice after 63 minutes at 15:36 and has to leave at 15:36. So 12 → 9 and 72 → 69 (real 14:30 and 15:30).
  292S now: 14:30 → 15:33, 15:36 → 16:34 sad B. Němcové, 16:36 Muglinovská, 17:10. 292: 15:30 → 16:29, 17:01 → 17:57, 17:59, 18:10. One bus each.
  The real line has 13 trips out and 10 back in 12:00–20:00 against 3 + 3 typed, so 292 B (every 160, between the two, real 13:26 and 18:46) and 292 Hlučín (the real trips from Hlučín and Strahovice, every 480, 2 buses) are new.
  292S towards Ostrava: Chuchelná, železniční stanice out, LNH vodárna in (path of the real trips from Strahovice).

## 4. Audits

- `audit-typed.txt`: every real trip of 12:00–20:00 against the typed departures, one to one within 10 minutes. What does not meet is on the page under To check.
- `audit-step4.md`: EMPTY on the interval lines is the simplification itself (listed under To check); EMPTY on an every-480 row is a departure that is real at another hour (the row says which: "12:38 is the real 4:38").
  FEWER on an every-480 row counts the other trips of the same public line, which another Simutrans line of the card runs.
- `audit-path.txt`: 234 17:05 (by Leskovec, which the bus passes on the way out), 241 15:18, 253 14:20 and 264 13:30 and 15:01: the real trip of that minute takes the line's other road. Opava: none.
- `thin_both.py`: with a gap of 2 or more only roads some of the real buses take, and the card says so: 220 and 270 by Opava, Globus, 263 by Dolní náměstí, 920 by Bruntál, nemocnice (on Bruntálsko). Gaps of 1: 203, 241, 242, 246, 249, 253, 261 (614 serves Hladké Životice).
- `audit-branch.txt`: the 15:49 from Poruba runs on past its real end (257 + 285 + 270). `audit-passing.txt`: the interval lines' off-pattern trips, as under To check.
- `audit-simplify.txt` (`audit/simplify_check.py` against the draft): it counts untimed rows, so it flags 249 + 260 školní, 250 + 260 + 249 and 259; they have 3, 3 and 4 timed rows. SWITCH lists the joins of section 2.
  Stops lost: those of 555 (now Karvinsko), Bruntál, nemocnice (on Bruntálsko) and Stachovice and Hladké Životice (614 on Novojičínsko); Štěpánkovice, Albertovec is on 252 + 255 (the check skips untimed legs). LOST trips: the simplification, under To check. THIN: 555, and 255 (5 typed against 5 real: the check does not read the runs-on legs).

## 5. Coverage

Opava: all 126 stops served in 13:00–19:00 are on the page's lines. Opavsko: 555 stops; 529 on the page's lines, 16 on 555 (Karvinsko), 8 at Stachovice and Hladké Životice on 614 (Novojičínsko), Bruntál, nemocnice (Bruntálsko) and Opava, Dolní náměstí (Opava page).
678 calls at every stop its real trips serve between Fulnek and Ostrava in 12:00–20:00, both ways: 678 by Poruba, 678 Fulnek by Bravantice, Lidl both ways and by Polanka towards Ostrava.
Only after 20:00 do real 678 buses go by Olbramice, rozcestí, Bravantice, hřbitov, u mostu and transformátor and Klimkovice, u rybníčku (673 and 677, Novojičínsko).
The eight roadside stops of the draft all have a bus now; there is no list of exceptions.

## 6. Vehicles

The kraj-wide handout `registers/MSK/2026-12-22/roster.json` (`authoring/vehicles.py`): 109 of the 118 regional buses and 36 of the 41 town vehicles were seen on their lines; 9 are free buses of the same garage, 5 town buses are extra, because MDPO has no free one.
075, 290, 292 and 292S have the game's buses. 204 needs battery trolleybuses for its two stretches without wire: 317, 318, 320, 321 and 322 are pinned to it.

Licences: every number of the two pages was looked up in both JDF files with any operator prefix (15 Dec). Not read here, because another page has them or nothing runs that day: 890923 and 891923 (923 of the other operator, Olomoucko in the plan), 874555 (one 555 trip, 7:31),
900140 (among the trains), 882678 (weekends only), 930920 (no trip on the day).

## 7. Changes after the review (22 Dec 2026, evening)

202 needs 4 trolleybuses and 203 needs 5 (turns of at least 2 minutes; the review read 4 and 5 in the polls of 20 Oct and 22 Dec). 263 comes back by Hlubočec, 264 is exact with a line of its own by Suché Lazce. 234, 264 and 292 Hlučín run at the real times; 253 Vrbka, 275, 282 and 284 were exact too and went back to fewer buses the same evening.
257 + 285 + 270 has the real 15:49 from Poruba. 247 is on 12:25 / 16:46, 247 + 233 no longer passes for a through trip. 261 runs every 80 by the straight road. 254 + 292, 678 + 920 and 292 + 282 + 281 + 254 are gone.
241 goes by Radkov both ways, 252 keeps 10 minutes from 252 + 255, 920 keeps 14 minutes from 920 Šumperk at Svinov. 211 runs every 60, 212 and 215 every 40, 217 every 60, each with its extra trips.

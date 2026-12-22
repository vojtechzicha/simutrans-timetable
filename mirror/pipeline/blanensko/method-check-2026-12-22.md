# Method check, simplified cards and real frequency, Blanensko · Boskovicko, 22 Dec 2026

Timetable and trips as in method-check-2026-12-18.md (Tue 15 Dec 2026). Two passes: `audit/SIMPLIFY_BRIEF.md` (every-480 lines over 4 rows, one-bus strings), then the review of it and `audit/THIN_BRIEF.md` (lines thinner than reality on some stretch).

## Summary

- Simutrans lines 105 → 89, buses 136 → 127; 24 lines are untouched.
- `simplify_check.py`: LIMIT 0 (before 21), SWITCH 17 lines, all through joins, THIN none, STOPS none.
- `thin_both.py`: two lines left, both explained below (222 at Erbenova ZŠ, 253 at 17. listopadu).
- The bus counts agree with a second calculation (arrivals matched to departures at every end, every line).
- Coverage as before: 548 afternoon stops, 546 here, 1 on Velkomeziříčsko, exception Brno, Horníkova.
- Choice of form: with 4 or more trips each way the interval, if it needs no more buses than the exact form; the longest one that gives at least the real departures, or a shorter one where it keeps the real minutes for no more buses than the exact form. Exact for 3 trips or fewer, through pairs, the factory lines.

## Busiest stretch of every line

Real and typed departures 12:00-20:00 at the stop, all Simutrans lines of the number together.

| Line | Stretch | Real | Typed before | Typed now | Buses |
|---|---|---|---|---|---|
| 215 | Adamov, Kolonka – Adamov, III | 15 / 14 | 16 / 16 | 16 / 16 | 2 → 2 |
| 221 | Okružní – Zborovce | 8 / 7 | 8 / 8 | 8 / 8 | 1 → 1 |
| 222 | Hřbitov – Sever | 18 / 18 | 10 / 10 | 24 / 24 | 1 → 2 |
| 223 | Klepačov, spodní část – Klepačov, U kapličky | 9 / 9 | 6 / 6 | 9 / 9 | 4 → 3 |
| 226 | Blansko bus st. – Gellhornova | 2 / 2 | 2 / 2 | 2 / 2 | 1 → 1 |
| 152 | Blansko bus st. – rozcestí Klepačov | 8 / 8 | 8 / 8 | 10 / 10 | 3 → 4 |
| 224 | Synthon – rozvodna točna | 6 / 6 | 6 / 6 | 6 / 6 | 1 → 1 |
| 230 | Olomučany, točna – Olomučany, horní konec | 7 / 6 | 5 / 5 | 8 / 8 | 1 → 1 |
| 231 | Rudice, rozcestí 2.0 – Lažánky, škola | 10 / 13 | 8 / 9 | 13 / 13 | 6 → 5 |
| 232 | Ostrov u Macochy, Balcarka – Vilémovice, Macocha rozcestí 2.0 | 9 / 10 | 7 / 7 | 12 / 12 | 5 → 5 |
| 233 | Vavřinec, Suchdol – Vavřinec, Veselice | 9 / 8 | 4 / 4 | 8 / 8 | 2 → 3 |
| 234 | Ráječko – Horní Lhota | 16 / 17 | 13 / 13 | 16 / 16 | 7 → 4 |
| 235 | Černá Hora, náměstí – Černá Hora, Na Škrku | 9 / 9 | 5 / 4 | 10 / 9 | 6 → 6 |
| 240 | Petrovice – Žďár | 13 / 11 | 10 / 8 | 16 / 16 | 2 → 2 |
| 250 | Boskovice, Mladkov – Boskovice, Mladkov, pekárna | 12 / 12 | 10 / 10 | 13 / 12 | 8 → 5 |
| 301 | Kuřim, rozcestí 2.0 – Lipůvka | 26 / 21 | 20 / 19 | 27 / 26 | 7 → 7 |
| 251 | Vážany – Knínice, U Nádraží | 17 / 11 | 8 / 6 | 17 / 15 | 7 → 10 |
| 252 | Boskovice bus st. – Boskovice, 17. listopadu | 3 / 0 | 3 / 3 | 3 / 3 | 1 → 1 |
| 253 | Vísky – Vísky, u školy | 8 / 7 | 7 / 7 | 7 / 7 | 2 → 2 |
| 254 | Letovice, Alb.Krejčího – Letovice, náměstí | 10 / 7 | 7 / 6 | 13 / 12 | 5 → 5 |
| 255 | Letovice rail. st. – Letovice, náměstí | 8 / 6 | 7 / 6 | 9 / 8 | 5 → 1 |
| 256 | Sebranice, Vaculka – Sebranice, u pošty | 12 / 8 | 6 / 6 | 12 / 12 | 5 → 4 |
| 265 | Boskovice bus st. – Boskovice, nemocnice | 3 / 2 | 0 / 0 | 1 / 1 | 0 → 1 |
| 257 | Jabloňany, rozcestí 1.0 – Skalice nad Svitavou rail. st. | 11 / 12 | 8 / 8 | 15 / 15 | 8 → 7 |
| 258 | Skalice nad Svitavou rail. st. – Jabloňany | 7 / 6 | 6 / 5 | 7 / 6 | 2 → 3 |
| 259 | Boskovice, Podhradí – Boskovice, v údolí | 6 / 6 | 5 / 5 | 6 / 6 | 3 → 3 |
| 260 | Šošůvka, obecní úřad – Šošůvka, rozcestí 1.0 | 5 / 6 | 4 / 4 | 6 / 6 | 3 → 2 |
| 262 | Kořenec, horní zastávka – Kořenec | 10 / 8 | 5 / 5 | 9 / 9 | 3 → 3 |
| 961 | Boskovice, Podlesí – Boskovice, U Kapličky | 7 / 7 | 4 / 3 | 7 / 7 | 2 → 3 |
| 271 | Letovice, Chlum – Letovice, Novičí, rozcestí 0.5 | 7 / 7 | 5 / 4 | 9 / 8 | 2 → 2 |
| 272 | Velké Opatovice, Korbelova Lhota – Velké Opatovice, Brťov | 9 / 8 | 6 / 5 | 10 / 10 | 2 → 3 |
| 273 | Letovice, Letostroj II – Letovice, Slatinka | 10 / 10 | 10 / 10 | 16 / 16 | 2 → 2 |
| 274 | Křetín – Křetín, Dolní Poříčí | 9 / 9 | 5 / 5 | 10 / 10 | 2 → 2 |
| 275 | Letovice rail. st. – Letovice, Letostroj I | 7 / 6 | 5 / 5 | 8 / 8 | 2 → 2 |
| 276 | Letovice rail. st. – Letovice, náměstí | 6 / 5 | 3 / 3 | 6 / 5 | 2 → 1 |
| 277 | Šebetov – Šebetov, u pily | 4 / 4 | 4 / 4 | 5 / 5 | 3 → 3 |
| 290 | Úsobrno, pila – Úsobrno, hostinec | 13 / 13 | 10 / 10 | 16 / 16 | 2 → 2 |
| 291 | Jevíčko, náměstí – Jaroměřice rail. st. | 2 / 2 | 2 / 2 | 2 / 2 | 0 → 0 |
| 245 | Lysice, Záoboří – Lhota u Lysic | 4 / 3 | 3 / 3 | 4 / 4 | 1 → 1 |
| 313 | Žernovník, obecní úřad – Žernovník, Hasičský dům | 7 / 7 | 7 / 6 | 9 / 8 | 2 → 2 |
| 157 | Bukovinka – Bukovinka, Pindula | 11 / 10 | 9 / 8 | 14 / 13 | 4 → 4 |
| 201 | Ochoz u Brna, Na pastýřkách – Ochoz u Brna, Říčky, rozcestí | 17 / 21 | 16 / 16 | 24 / 24 | 9 → 6 |

Below real one way only: 262 9 of 10 (the 11:47 from Boskovice, already past 12:00 at Kořenec); 253 7 of 8; 233 8 of 9 (the 11:39 from Blansko); 234 16 of 17 (the 17:57, only to Rájec). 265 1 of 3: the stretch in Boskovice has 250, 255 and 257, the factory itself 256.

## What thin_both still lists, and single trips left off

- 222, 9. května – Erbenova ZŠ, real 2 / 2, typed 0: town line 223 serves the stop every hour both ways.
- 253, Boskovice bus station – 17. listopadu, real 3 / 4: the line is typed from and to the bus station; 234, 255, 256 and 257 run on to 17. listopadu. Left as it was.
- Side roads with one trip each way, left off: 157 Habrůvka – Výpustek (15:49, 18:01), 231 Rozstání, Baldovec (11:43), 232 Bousín (12:25), 233 by Obůrka (15:11), 234 nemocnice (17:25, 18:53), 235 by Ráječko (14:23, 15:33), 256 Kunštát – Rozseč (13:46, 14:04), 271 by Zádvoří (18:31, 19:23), 272 Tyršova parkoviště (served by 271 Tyršova), 273 and 274 u školy. Every stop there keeps a bus of this or another line.
- 231 outbound: by Rozstání, křižovatka, with the two trips through the village on 231 Rozstání (see Thin places corrected).

## Through joins: block evidence

Read again from the IDS JMK GTFS of 28 Sep 2026 (`brno/data/raw/gtfs/2026-09-28`): trips with the same `block_id`, matched to 15 Dec by line and minutes, all in a service valid to 11 Dec 2026.

| Line | Block links |
|---|---|
| 152 + 224 | 152/22 → 224/63, 152/26 → 224/65 |
| 250 + 301 | 301/341 → 250/121, 301/303 → 250/103, 301/73 → 250/303, 301/601 → 250/63; 250/304 → 301/70, 250/66 → 301/602, 250/104 → 301/306, 250/306 → 301/100 |
| 250 + 301 hřbitov | 250/12 → 301/374, 301/373 → 250/21 |
| 250 + 301 Kuřim | 250/106 → 301/308, 301/307 → 250/105 → 250/108 |
| 291 + 251 + 257 + 301 | 291/8 → 251/4 → 257/91 → 301/344 |
| 301 + 250 + 251 | 301/343 → 250/123 → 251/3 |
| untouched | 224/6 → 222/129 → 235/124; 222/143 → 231/121; 222/161 → 235/14; 235/24 → 313/103; 251/7 → 291/7, 291/10 → 251/66; 251/147 → 277/18; 251/141 → 277/21; 254/36 → 255/34; 301/67 → 257/186; 250/172 → 258/81; 259/20 → 250/68 → 258/15 |

Not block links: 224 → 152 at Blansko (kept as the way back of 152 + 224), 152 → 233 (cut), 301 → 301 at Brno, Bystré and Kuřim TE (cut).

Turns under 2 minutes, all made by the real buses: 222 Zborovce (15:30 → 15:31), 223 Klepačov (a loop, and 15:14 → 15:15), 245 Kunice (13:26), 250 Kosmonautů (16:19, one block), 254 Třebětín (15:23 → 15:24), 258 Hutě (15:10 → 15:11), 272 Slatina (18:44), 313 Kuřim (14:29 → 14:30), 961 Velenov (14:24).

## Line by line

### 222

Real 18 / 18 at Sever (each trip passes Hřbitov – Sever – Hřbitov). Two routes instead of every 30 on one: the Zborovce line :03 / :31 (exact 15:03-19:31), and the real loop by Horní Lhota and the south zone (road of the 13:03) at :45 (13:45, 14:49). 2 buses, as every 30 would take, and the zone gets 8 trips against 5 real ones. The through lines 222 + 231, 224 + 222 + 235 and 222 + 235 Lysice are untouched.

- Before: 222 (every 480, 2 rows, 1 b). Buses 1 → 2.
- **222**, every 60, 1 bus: Blansko bus st. → Zborovce 12:03 13:03 14:03 15:03 16:03 17:03 18:03 19:03 (27 min, typed 2); Zborovce → Blansko bus st. 12:31 13:31 14:31 15:31 16:31 17:31 18:31 19:31 (24 min, typed 30).
- **222 Horní Lhota**, every 60, 1 bus: Blansko bus st. → Blansko bus st. 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45 (38 min, typed 44).
- Real trips 12:00-20:00: 25, 17 within 3 min of a slot, 20 within 10; further: 13:30 poliklinika → Blansko bus st. (off before too); 13:40 Blansko bus st. → Zborovce (off before too); 13:42 Blansko bus st. → Starohraběcí huť (off before too); 14:05 poliklinika → Blansko bus st. (off before too); 14:08 Starohraběcí huť → Blansko bus st. (off before too).

### 223

Klepačov real 9 / 9: the hourly line gives 8, so the 15:05 / 15:15 is a line of its own, 1 bus. Two sets without the extra bus were set aside: cutting the line at the bus station (Těchov and Klepačov apart, 2 buses) cuts seven real trips Těchov – Klepačov in two; adding the round to the hourly circuit makes 6 rows.

- Before: 223 (every 480, 8 rows, 4 b). Buses 4 → 3.
- **223**, every 60, 2 buses: Blansko bus st. → Těchov 12:36 13:36 14:36 15:36 16:36 17:36 18:36 19:36 (24 min, typed 35); Těchov → Blansko bus st. 12:02 13:02 14:02 15:02 16:02 17:02 18:02 19:02 (22 min, typed 1); Blansko bus st. → Klepačov, točna 12:36 13:36 14:36 15:36 16:36 17:36 18:36 19:36 (9 min, typed 36); Klepačov, točna → Blansko bus st. 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45 (9 min, typed 44).
- **223 Klepačov**, every 480, 1 bus: Blansko bus st. → Klepačov, točna 15:05 (9 min, typed 364); Klepačov, točna → Blansko bus st. 15:15 (9 min, typed 374).
- Real trips 12:00-20:00: 24, 21 within 3 min of a slot, 24 within 10.

### 152

Every 60 needs 2 buses (exact 3). Two lines every 120 so that both real roads from Kuřim are served: by Svinošice (32: 18:02) and by Svinošice, náves (18: 12:30). Kuřim :33 fits as well as :02 and does not double the 14:05 and 15:00 of the through line. 152 + 224: block pairs 22 → 63 and 26 → 65, 2 trips, exact; the way back (224 into Blansko 15:13, 16:13, 152 out 15:30, 16:20) is two real trips, but that turn is not a block link, only 224 arriving and 152 leaving there.

- Before: 152 + 224 (every 480, 6 rows, 1 b), 152 + 224 B (every 480, 8 rows, 1 b), 152 + 233 (every 480, 8 rows, 1 b). Buses 3 → 4.
- **152**, every 120, 1 bus: Blansko bus st. → Kuřim rail. st. 13:30 15:30 17:30 19:30 (30 min, typed 29); Kuřim rail. st. → Blansko bus st. 12:33 14:33 16:33 18:33 (33 min, typed 92).
- **152 Svinošice, náves**, every 120, 1 bus: Blansko bus st. → Kuřim rail. st. 12:30 14:30 16:30 18:30 (30 min, typed 89); Kuřim rail. st. → Blansko bus st. 13:33 15:33 17:33 19:33 (29 min, typed 32).
- **152 + 224**, every 480, 2 buses: Kuřim rail. st. → Blansko bus st. 14:05 15:00 (29 min, typed 304 359); Blansko bus st. → Hořice 14:36 15:36 (12 min, typed 335 395); Hořice → Blansko bus st. 15:00 16:00 (13 min, typed 359 419); Blansko bus st. → Kuřim rail. st. 15:30 16:20 (28 min, typed 389 439).
- Real trips 12:00-20:00: 16, 10 within 3 min of a slot, 11 within 10; further: 14:00 Blansko bus st. → Kuřim rail. st.; 16:00 Kuřim rail. st. → Blansko bus st.; 17:00 Kuřim rail. st. → Blansko bus st.; 18:02 Kuřim rail. st. → Blansko bus st.; 19:00 Blansko bus st. → Kuřim rail. st..

### 230

Real 7 / 6. Every 60 with 1 bus, 2 values; the exact form (7 / 7) also needs 1 bus and 14 values.

- Before: 230 (every 480, 2 rows, 1 b). Buses 1 → 1.
- **230**, every 60, 1 bus: Blansko bus st. → Olomučany, točna 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 (10 min, typed 39); Olomučany, točna → Blansko bus st. 12:09 13:09 14:09 15:09 16:09 17:09 18:09 19:09 (11 min, typed 8).
- Real trips 12:00-20:00: 13, 6 within 3 min of a slot, 7 within 10; further: 14:50 Olomučany, točna → Blansko bus st.; 15:15 Blansko bus st. → Olomučany, točna; 15:25 Olomučany, točna → Blansko bus st.; 16:15 Blansko bus st. → Olomučany, točna; 16:40 Olomučany, točna → Blansko bus st.; 19:40 Olomučany, točna → Blansko bus st. (off before too).

### 231

Every 60, 3 buses; out by Rozstání village and Lipovec, točna (road of the 14:43), back by Lipovec, škola (road of the 15:20). The short trips (Krasová, Kotvrdovice, Lipovec) run every 120 to Lipovec, točna with 1 bus and replace the exact 231 Lipovec: 13 / 13 on the shared road against 13 / 10 real.

- Before: 231 (every 480, 4 rows, 1 b), 231 B (every 480, 4 rows, 1 b), 231 C (every 480, 2 rows, 1 b), 231 D (every 480, 4 rows, 1 b), 231 Lipovec (every 480, 2 rows, 1 b), 222 + 231 (every 480, 4 rows, 1 b). Buses 6 → 5.
- **231**, every 60, 3 buses: Blansko bus st. → Studnice 12:43 13:43 14:43 15:43 16:43 17:43 18:43 19:43 (60 min, typed 42); Studnice → Blansko bus st. 12:22 13:22 14:22 15:22 16:22 17:22 18:22 19:22 (62 min, typed 21).
- **231 Lipovec**, every 120, 1 bus: Blansko bus st. → Lipovec, točna 13:15 15:15 17:15 19:15 (44 min, typed 14); Lipovec, točna → Blansko bus st. 12:10 14:10 16:10 18:10 (45 min, typed 69).
- **222 + 231**: untouched.
- Real trips 12:00-20:00: 22, 18 within 3 min of a slot, 21 within 10; further: 16:15 Blansko bus st. → Lipovec, točna (off before too).

### 232

Real 9 / 10 at Balcarka. Every 60 with the same 2 buses, out by léčebna and Holštejn (road of the 12:40), back the only road. Niva and Drahany untouched. 232 Lipovec has the 12:38 back too; its 12:00 out has no real bus.

- Before: 232 (every 480, 2 rows, 2 b), 232 Niva (every 480, 2 rows, 1 b), 232 Drahany (every 480, 2 rows, 1 b), 232 Lipovec (every 480, 2 rows, 1 b). Buses 5 → 5.
- **232**, every 60, 2 buses: Blansko bus st. → Vysočany 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 (43 min, typed 39); Vysočany → Blansko bus st. 12:44 13:44 14:44 15:44 16:44 17:44 18:44 19:44 (39 min, typed 43).
- **232 Niva**: untouched.
- **232 Drahany**: untouched.
- **232 Lipovec**, every 480, 1 bus: Blansko bus st. → Lipovec 12:00 13:40 (32 min, typed 179 279); Lipovec → Blansko bus st. 12:38 14:18 (36 min, typed 217 317).
- Real trips 12:00-20:00: 19, 17 within 3 min of a slot, 17 within 10; further: 15:10 Blansko bus st. → Ostrov u Macochy, u rybníka (off before too); 15:31 Ostrov u Macochy, u rybníka → Blansko bus st. (off before too).

### 233

Real 9 / 8. Every 60 to Benešov by Žďárná, škola both ways (roads of 283 and 56), 3 buses as 233 + 233 Němčice had. The 61 min of the 11:39 include stands at Sloup and Žďárná; 54 is the driving time of the afternoon trips. Benešov :22 gives Žďárná, škola :32, the real minute of the 14:32, 15:32 and 17:32.

- Before: 233 (every 480, 2 rows, 2 b). Buses 2 → 3.
- **233**, every 60, 3 buses: Blansko bus st. → Benešov 12:39 13:39 14:39 15:39 16:39 17:39 18:39 19:39 (54 min, typed 38); Benešov → Blansko bus st. 12:22 13:22 14:22 15:22 16:22 17:22 18:22 19:22 (56 min, typed 21).
- Real trips 12:00-20:00: 15, 8 within 3 min of a slot, 13 within 10; further: 15:11 Blansko bus st. → Němčice, Dendera; 16:05 Němčice, Dendera → Blansko bus st..

### 234

Real 16 / 17. Two hourly lines, one for each road out of Blansko, both to 17. listopadu: 16 / 16 with 4 buses (before 7; every 30 on one road and every 60 on the other would take 6). The minutes :25, :55, :23 and :53 are the real ones. Out of Blansko the Svitavská road has 12 real and 8 typed departures, one way only.

- Before: 234 (every 480, 2 rows, 3 b), 234 B (every 480, 2 rows, 1 b), 234 C (every 480, 2 rows, 3 b). Buses 7 → 4.
- **234**, every 60, 2 buses: Blansko bus st. → Boskovice, 17. listopadu 12:55 13:55 14:55 15:55 16:55 17:55 18:55 19:55 (38 min, typed 54); Boskovice, 17. listopadu → Blansko bus st. 12:53 13:53 14:53 15:53 16:53 17:53 18:53 19:53 (40 min, typed 52).
- **234 poliklinika**, every 60, 2 buses: Blansko bus st. → Boskovice, 17. listopadu 12:25 13:25 14:25 15:25 16:25 17:25 18:25 19:25 (40 min, typed 24); Boskovice, 17. listopadu → Blansko bus st. 12:23 13:23 14:23 15:23 16:23 17:23 18:23 19:23 (40 min, typed 22).
- Real trips 12:00-20:00: 33, 24 within 3 min of a slot, 27 within 10; further: 13:38 Boskovice, 17. listopadu → Blansko bus st. (off before too); 14:08 Boskovice, 17. listopadu → Blansko bus st.; 14:10 Blansko bus st. → Boskovice bus st.; 14:38 Boskovice, 17. listopadu → Blansko bus st.; 14:40 Blansko bus st. → Boskovice, 17. listopadu; 15:12 Boskovice bus st. → Rájec-Jestřebí rail. st. (off before too).

### 235

Every 60, 3 buses; out by Lubě (road of the 16:25), back by Lubě (road of the 18:30). Lomnice, náměstí :36. The one trip each way by Ráječko (14:23, 15:33) is left: 234 serves it every half hour.

- Before: 235 (every 480, 2 rows, 1 b), 235 B (every 480, 2 rows, 1 b), 235 C (every 480, 2 rows, 1 b), 224 + 222 + 235 (every 480, 5 rows, 1 b), 222 + 235 Lysice (every 480, 3 rows, 1 b), 235 + 313 (every 480, 3 rows, 1 b). Buses 6 → 6.
- **235**, every 60, 3 buses: Blansko bus st. → Lomnice, škola 12:25 13:25 14:25 15:25 16:25 17:25 18:25 19:25 (66 min, typed 24); Lomnice, škola → Blansko bus st. 12:34 13:34 14:34 15:34 16:34 17:34 18:34 19:34 (65 min, typed 33).
- **224 + 222 + 235**: untouched.
- **222 + 235 Lysice**: untouched.
- **235 + 313**: untouched.
- Real trips 12:00-20:00: 21, 15 within 3 min of a slot, 18 within 10; further: 14:32 Černá Hora, Na Škrku → Blansko bus st. (off before too); 14:55 Blansko bus st. → Černá Hora, Na Škrku (off before too); 15:33 Černá Hora, Na Škrku → Blansko bus st. (off before too).

### 240

Every 60, 2 buses (exact 3): Rájec :45, Sloup :38. By Kuničky every time.

- Before: 240 (every 480, 6 rows, 1 b), 240 B (every 480, 6 rows, 1 b). Buses 2 → 2.
- **240**, every 60, 2 buses: Rájec-Jestřebí rail. st. → Sloup 12:45 13:45 14:45 15:45 16:45 17:45 18:45 19:45 (40 min, typed 44); Sloup → Rájec-Jestřebí rail. st. 12:38 13:38 14:38 15:38 16:38 17:38 18:38 19:38 (40 min, typed 37).
- Real trips 12:00-20:00: 15, 11 within 3 min of a slot, 11 within 10; further: 14:19 Sloup → Rájec-Jestřebí rail. st.; 14:29 Rájec-Jestřebí rail. st. → Kuničky; 15:19 Sloup → Rájec-Jestřebí rail. st.; 17:51 Sloup → Rájec-Jestřebí rail. st..

### 250

Boskovice – Brno through every 60, 3 buses. All 250 / 301 changes are block links; the 301 → 301 turns at Brno, Bystré and Kuřim TE and 250/24 → 250/13 are not, so the old strings were cut there. Back by Kaufland (road of the 14:17). The number changes without a time towards Boskovice (the real buses run straight on) and at :55 towards Brno. The cemetery and Kuřim, TE keep exact through lines.

- Before: 250 + 301 B1 (every 480, 6 rows, 1 b), 250 + 301 B2 (every 480, 6 rows, 1 b), 301 + 250 B3 (every 480, 3 rows, 1 b), 250 + 301 B4 (every 480, 8 rows, 1 b), 301 + 250 B5 (every 480, 4 rows, 1 b), 301 + 250 B6 (every 480, 3 rows, 1 b), 250 + 301 B7 (every 480, 3 rows, 1 b), 250 + 301 B8 (every 480, 6 rows, 1 b). Buses 8 → 5.
- **250 + 301**, every 60, 3 buses: Brno → Černá Hora, náměstí 12:01 13:01 14:01 15:01 16:01 17:01 18:01 19:01 (38 min, typed 0); Černá Hora, náměstí → Boskovice, Kosmonautů not timed (numbered 250 from here); Boskovice, Kosmonautů → Černá Hora, náměstí 12:19 13:19 14:19 15:19 16:19 17:19 18:19 19:19 (35 min, typed 18); Černá Hora, náměstí → Brno 12:55 13:55 14:55 15:55 16:55 17:55 18:55 19:55 (27 min, typed 54).
- **250 + 301 hřbitov**, every 480, 1 bus: Boskovice, hřbitov → Černá Hora, náměstí 15:04 (48 min, typed 363); Černá Hora, náměstí → Brno 15:55 (27 min, typed 414); Brno → Černá Hora, náměstí 17:06 (33 min, typed 5); Černá Hora, náměstí → Boskovice, hřbitov not timed (numbered 250 from here, the real 17:39).
- **250 + 301 Kuřim**, every 480, 1 bus: Boskovice, Kosmonautů → Černá Hora, náměstí 16:47 (36 min, typed 466); Černá Hora, náměstí → Kuřim, TE 17:25 (18 min, typed 24); Kuřim, TE → Černá Hora, náměstí 18:11 (18 min, typed 70); Černá Hora, náměstí → Boskovice, Kosmonautů 18:39 (37 min, typed 98); Boskovice, Kosmonautů → Skalice nad Svitavou rail. st. not timed (numbered 250 from here, the real 19:16); Skalice nad Svitavou rail. st. → Boskovice, Kosmonautů 19:32 (26 min, typed 151).
- Real trips 12:00-20:00: 24, 18 within 3 min of a slot, 20 within 10; further: 12:05 Černá Hora, náměstí → Boskovice bus st. (off before too); 14:09 Černá Hora, náměstí → Boskovice, 17. listopadu; 15:55 Boskovice bus st. → Černá Hora, náměstí; 19:54 Boskovice bus st. → Skalice nad Svitavou rail. st. (off before too).

### 301

Kunštát every 60 with 2 buses instead of 3 (:16 / :13), Olešnice every 120 with 2. With Bystré 2 / 2 and Rovečné 1 / 1 this gives 16 a way beyond Černá Hora; real 15 back and 19 out, of which 16:31, 17:46 and 18:56 are buses going home. The 18:00 from Bystré runs by Makov and Sychotín, Grafitárna as the real one.

- Before: 301 (every 480, 2 rows, 3 b), 301 Olešnice (every 480, 2 rows, 2 b), 301 Rovečné (every 480, 2 rows, 1 b), 301 Bystré (every 480, 2 rows, 1 b). Buses 7 → 7.
- **301**, every 60, 2 buses: Brno → Kunštát, náměstí 12:16 13:16 14:16 15:16 16:16 17:16 18:16 19:16 (50 min, typed 15); Kunštát, náměstí → Brno 12:13 13:13 14:13 15:13 16:13 17:13 18:13 19:13 (49 min, typed 12).
- **301 Olešnice**, every 120, 2 buses: Brno → Olešnice, náměstí 12:46 14:46 16:46 18:46 (73 min, typed 105); Olešnice, náměstí → Brno 12:25 14:25 16:25 18:25 (67 min, typed 84).
- **301 Rovečné**: untouched.
- **301 Bystré**, every 480, 2 buses: Brno → Bystré, městský úřad 13:56 15:46 (103 min, typed 295 405); Bystré, městský úřad → Brno 16:20 18:00 (92 min, typed 59 439).
- Real trips 12:00-20:00: 46, 31 within 3 min of a slot, 39 within 10; further: 13:41 Brno → Černá Hora, náměstí; 15:43 Kunštát, náměstí → Brno; 16:31 Brno → Kunštát, náměstí (off before too); 17:43 Kunštát, náměstí → Brno; 17:46 Brno → Kunštát, náměstí (off before too); 18:01 Brno → Olešnice, náměstí; 19:25 Olešnice, náměstí → Brno.

### 251

Real 17 / 11. Every 60 with 2 buses: Boskovice :48 exact, Jevíčko :35 instead of :27 (at :27 it takes 3). Rájec – Borotín – Jevíčko every 120, 2 buses (real 4 / 2 from and to Rájec); back by Borotín too (road of the 16:27 with Borotín as the 15:01 from Velké Opatovice, +4 min). The hourly :48 from Boskovice doubles the through buses at 13:47 and 16:48. 251 Uhřice stays exact: the only bus from Sudice, Semíč to Boskovice. The five-number line of 8 rows is cut at Brno (15:12 → 15:31 is no block link) into its two through chains; each goes back empty. Without empty runs it fits 6 rows only if the through ride Horní Štěpánov → Boskovice is cut at Jevíčko.

- Before: 251 (every 480, 2 rows, 2 b), 251 B (every 480, 2 rows, 1 b), 291 + 251 + 257 + 301 + 250 + 251 (every 480, 8 rows, 1 b), 251 + 291 (every 480, 4 rows, 1 b), 251 + 277 (every 480, 4 rows, 1 b), 251 + 277 Nové Sady (every 480, 4 rows, 1 b). Buses 7 → 10.
- **251**, every 60, 2 buses: Boskovice bus st. → Jevíčko, náměstí 12:48 13:48 14:48 15:48 16:48 17:48 18:48 19:48 (45 min, typed 47); Jevíčko, náměstí → Boskovice bus st. 12:35 13:35 14:35 15:35 16:35 17:35 18:35 19:35 (42 min, typed 34).
- **251 Rájec**, every 120, 2 buses: Rájec-Jestřebí rail. st. → Jevíčko, náměstí 12:53 14:53 16:53 18:53 (74 min, typed 112); Jevíčko, náměstí → Rájec-Jestřebí rail. st. 12:27 14:27 16:27 18:27 (67 min, typed 86).
- **251 Uhřice**, every 480, 1 bus: Jevíčko, náměstí → Boskovice bus st. 13:57 (50 min, typed 296); Boskovice bus st. → Jevíčko, náměstí 14:50 (40 min, typed 349).
- **291 + 251 + 257 + 301**, every 480, 1 bus: Jevíčko, náměstí → Horní Štěpánov, točna 12:15 (27 min, typed 194); Horní Štěpánov, točna → Jevíčko, náměstí 12:57 (28 min, typed 236); Jevíčko, náměstí → Boskovice bus st. 13:27 (42 min, typed 266); Boskovice bus st. → Lysice, pohostinství not timed (numbered 257 from here, the real 14:09); Lysice, pohostinství → Brno not timed (numbered 301 from here, the real 14:35); Brno → Jevíčko, náměstí not timed (empty, no stops on the way).
- **301 + 250 + 251**, every 480, 1 bus: Brno → Černá Hora, náměstí 15:31 (38 min, typed 390); Černá Hora, náměstí → Boskovice bus st. not timed (numbered 250 from here, the real 16:09); Boskovice bus st. → Jevíčko, náměstí 16:48 (45 min, typed 467); Jevíčko, náměstí → Brno not timed (empty, no stops on the way).
- **251 + 291**: untouched.
- **251 + 277**: untouched.
- **251 + 277 Nové Sady**: untouched.
- Real trips 12:00-20:00: 30, 19 within 3 min of a slot, 23 within 10; further: 14:17 Boskovice bus st. → Velké Opatovice bus st. (off before too); 15:01 Velké Opatovice bus st. → Boskovice bus st. (off before too); 15:53 Rájec-Jestřebí rail. st. → Jevíčko, náměstí (off before too); 16:12 Jevíčko, náměstí → Velké Opatovice bus st. (off before too); 17:53 Rájec-Jestřebí rail. st. → Jevíčko, náměstí (off before too); 18:04 Velké Opatovice bus st. → Šebetov (off before too); 19:13 Jevíčko, náměstí → Velké Opatovice bus st. (off before too).

### 254

Boskovice – Letovice once an hour with 1 bus: every 120 on four rows, by the zone and by STS in turn (12:43 and 14:43 by the zone, 15:44 by STS are real). Třebětín by Meziříčko 12:47, 14:48 / 13:24, 15:24, 1 bus. 254 Meziříčko: 15:48 / 16:17 straight to Třebětín and 17:48 / 18:39 to Meziříčko, four rows, 1 bus. 254 + 255 untouched.

- Before: 254 (every 480, 4 rows, 1 b), 254 Třebětín (every 480, 2 rows, 1 b), 254 Třebětín B (every 480, 7 rows, 1 b), 254 + 255 (every 480, 4 rows, 2 b). Buses 5 → 5.
- **254**, every 120, 1 bus: Boskovice, 17. listopadu → Letovice rail. st. 12:13 14:13 16:13 18:13 (27 min, typed 72); Letovice rail. st. → Boskovice, 17. listopadu 12:43 14:43 16:43 18:43 (30 min, typed 102); Boskovice, 17. listopadu → Letovice rail. st. 13:15 15:15 17:15 19:15 (25 min, typed 14); Letovice rail. st. → Boskovice, 17. listopadu 13:43 15:43 17:43 19:43 (28 min, typed 42).
- **254 Třebětín**, every 480, 1 bus: Boskovice bus st. → Letovice, Třebětín 12:47 14:48 (35 min, typed 226 347); Letovice, Třebětín → Boskovice bus st. 13:24 15:24 (46 min, typed 263 383).
- **254 Meziříčko**, every 480, 1 bus: Boskovice bus st. → Letovice, Třebětín 15:48 (28 min, typed 407); Letovice, Třebětín → Boskovice bus st. 16:17 (53 min, typed 436); Boskovice bus st. → Letovice, Meziříčko 17:48 (27 min, typed 47); Letovice, Meziříčko → Boskovice bus st. 18:39 (31 min, typed 98).
- **254 + 255**: untouched.
- Real trips 12:00-20:00: 18, 17 within 3 min of a slot, 17 within 10; further: 16:45 Boskovice, 17. listopadu → Letovice rail. st..

### 255

Every 60 with 1 bus (exact 3): Boskovice :04, Letovice :33.

- Before: 255 (every 480, 6 rows, 2 b), 255 B (every 480, 4 rows, 1 b), 255 C (every 480, 3 rows, 1 b), 255 D (every 480, 3 rows, 1 b). Buses 5 → 1.
- **255**, every 60, 1 bus: Boskovice, 17. listopadu → Letovice rail. st. 12:04 13:04 14:04 15:04 16:04 17:04 18:04 19:04 (27 min, typed 3); Letovice rail. st. → Boskovice, 17. listopadu 12:33 13:33 14:33 15:33 16:33 17:33 18:33 19:33 (27 min, typed 32).
- Real trips 12:00-20:00: 14, 8 within 3 min of a slot, 11 within 10; further: 13:01 Letovice rail. st. → Boskovice bus st. (off before too); 14:00 Letovice rail. st. → Boskovice bus st.; 14:42 Boskovice bus st. → Letovice rail. st..

### 256

Real 12 / 8 at Sebranice. Every 60 by Sulíkov (:41 / :13 real) with the same 3 buses, every 120 by Rozseč with 1 bus instead of 2.

- Before: 256 (every 480, 2 rows, 3 b), 256 Rozseč (every 480, 2 rows, 2 b). Buses 5 → 4.
- **256**, every 60, 3 buses: Boskovice, 17. listopadu → Olešnice, náměstí 12:41 13:41 14:41 15:41 16:41 17:41 18:41 19:41 (59 min, typed 40); Olešnice, náměstí → Boskovice, 17. listopadu 12:13 13:13 14:13 15:13 16:13 17:13 18:13 19:13 (61 min, typed 12).
- **256 Rozseč**, every 120, 1 bus: Boskovice, 17. listopadu → Olešnice, náměstí 13:11 15:11 17:11 19:11 (58 min, typed 10); Olešnice, náměstí → Boskovice, 17. listopadu 12:11 14:11 16:11 18:11 (58 min, typed 70).
- Real trips 12:00-20:00: 22, 14 within 3 min of a slot, 16 within 10; further: 14:04 Rozseč nad Kunštátem → Kunštát, náměstí (off before too); 14:14 Boskovice, 17. listopadu → Olešnice, náměstí (off before too); 14:16 Kunštát, náměstí → Boskovice bus st. (off before too); 14:46 Olešnice, náměstí → Boskovice, 17. listopadu; 15:26 Olešnice, náměstí → Boskovice, 17. listopadu; 16:14 Boskovice, 17. listopadu → Kunštát, náměstí (off before too).

### 265

The shift bus: 13:16 out and 13:59 back, exact, 1 bus; the game repeats it at 21:16 / 21:59 (a real trip) and 5:16 / 5:59.

- Before: not typed. Buses 0 → 1.
- **265**, every 480, 1 bus: Boskovice bus st. → Sebranice, ALPS 13:16 (14 min, typed 255); Sebranice, ALPS → Boskovice bus st. 13:59 (9 min, typed 298).
- Real trips 12:00-20:00: 5, 3 within 3 min of a slot, 4 within 10; further: 12:39 Boskovice, 17. listopadu → Sebranice, ALPS (off before too).

### 257

Olešnice once an hour with 3 buses, every 120 on four rows so that the way back goes by Brumov (road of the 13:51) and by Lhota u Olešnice (road of the 12:50) in turn. Kozárov every 90, 2 buses. 257 Lysice 14:18 / 15:50: Lysice, výzkum and Krhov, Pohodlí, both ways.

- Before: 257 (every 480, 3 rows, 1 b), 257 B (every 480, 5 rows, 1 b), 257 C (every 480, 3 rows, 1 b), 257 D (every 480, 3 rows, 1 b), 257 E (every 480, 3 rows, 1 b), 257 F (every 480, 5 rows, 1 b), 257 G (every 480, 2 rows, 1 b), 301 + 257 (every 480, 3 rows, 1 b). Buses 8 → 7.
- **257**, every 120, 3 buses: Boskovice, 17. listopadu → Olešnice, náměstí 12:16 14:16 16:16 18:16 (86 min, typed 75); Olešnice, náměstí → Boskovice, 17. listopadu 13:50 15:50 17:50 19:50 (83 min, typed 49); Boskovice, 17. listopadu → Olešnice, náměstí 13:16 15:16 17:16 19:16 (86 min, typed 15); Olešnice, náměstí → Boskovice, 17. listopadu 12:50 14:50 16:50 18:50 (84 min, typed 109).
- **257 Kozárov**, every 90, 2 buses: Boskovice, 17. listopadu → Kozárov 12:40 14:10 15:40 17:10 18:40 (50 min, typed 69); Kozárov → Boskovice, 17. listopadu 12:02 13:32 15:02 16:32 18:02 19:32 (48 min, typed 31).
- **257 Lysice**, every 480, 1 bus: Boskovice, 17. listopadu → Lysice, pohostinství 14:18 (30 min, typed 317); Lysice, pohostinství → Boskovice, 17. listopadu 15:50 (24 min, typed 409).
- **301 + 257**: untouched.
- Real trips 12:00-20:00: 31, 18 within 3 min of a slot, 22 within 10; further: 12:06 Lysice, pohostinství → Boskovice, 17. listopadu (off before too); 13:10 Lysice, škola točna → Olešnice, náměstí (off before too); 13:40 Boskovice, 17. listopadu → Lysice, pohostinství (off before too); 13:44 Lysice, škola točna → Kozárov (off before too); 14:16 Lysice, pohostinství → Boskovice bus st. (off before too); 14:40 Boskovice, 17. listopadu → Kozárov; 15:59 Kozárov → Boskovice bus st.; 16:23 Hodonín u Kunštátu → Olešnice, náměstí; 16:57 Hodonín u Kunštátu → Olešnice, náměstí.

### 258

Skalice – Hutě 3 / 3 exact, 1 bus. The 14:06 from Sušilova ZŠ II by Lhota Rapotina and the 14:42 back are folded into 258 Doubravice (4 rows, 1 bus), whose last row runs on from Skalice to the school, so nothing goes back empty.

- Before: 258 (every 480, 8 rows, 1 b), 250 + 258 (every 480, 4 rows, 1 b). Buses 2 → 3.
- **258**, every 480, 1 bus: Skalice nad Svitavou rail. st. → Obora, Hutě 14:58 15:29 17:39 (12 min, typed 38 357 388); Obora, Hutě → Skalice nad Svitavou rail. st. 15:11 15:49 17:53 (10 min, typed 52 370 408).
- **258 Doubravice**, every 480, 1 bus: Boskovice, Sušilova ZŠ II → Obora, Hutě 14:06 (33 min, typed 305); Obora, Hutě → Skalice nad Svitavou rail. st. 14:42 (10 min, typed 341); Skalice nad Svitavou rail. st. → Doubravice rail. st. 16:27 (14 min, typed 446); Doubravice rail. st. → Boskovice, Sušilova ZŠ II 16:46 (28 min, typed 465).
- **250 + 258**: untouched.
- Real trips 12:00-20:00: 13, 13 within 3 min of a slot, 13 within 10.

### 259

Exact, 1 bus: the 12:10 / 12:52 added; with the Doubravice and the through line 6 / 6.

- Before: 259 (every 480, 2 rows, 1 b), 259 Doubravice (every 480, 2 rows, 1 b), 259 + 250 + 258 (every 480, 5 rows, 1 b). Buses 3 → 3.
- **259**, every 480, 1 bus: Boskovice bus st. → Újezd u Boskovic 12:10 13:40 16:10 17:10 (13 min, typed 9 189 279 429); Újezd u Boskovic → Boskovice bus st. 12:52 13:57 16:27 17:27 (13 min, typed 26 231 296 446).
- **259 Doubravice**: untouched.
- **259 + 250 + 258**: untouched.
- Real trips 12:00-20:00: 12, 12 within 3 min of a slot, 12 within 10.

### 260

Real 5 / 6. Every 90 to Na bráně with 1 bus instead of 2. Lipovec untouched.

- Before: 260 (every 480, 2 rows, 2 b), 260 Lipovec (every 480, 2 rows, 1 b). Buses 3 → 2.
- **260**, every 90, 1 bus: Boskovice bus st. → Šošůvka, Na bráně 12:04 13:34 15:04 16:34 18:04 19:34 (35 min, typed 33); Šošůvka, Na bráně → Boskovice bus st. 12:56 14:26 15:56 17:26 18:56 (34 min, typed 85).
- **260 Lipovec**: untouched.
- Real trips 12:00-20:00: 11, 4 within 3 min of a slot, 5 within 10; further: 12:31 Šošůvka, Na bráně → Sloup (off before too); 12:55 Sloup → Šošůvka, Na bráně (off before too); 14:51 Šošůvka, Na bráně → Boskovice bus st.; 15:34 Boskovice bus st. → Šošůvka, obecní úřad; 16:53 Šošůvka, obecní úřad → Boskovice bus st.; 17:34 Boskovice bus st. → Šošůvka, obecní úřad (off before too).

### 262

Every 60 by Benešov, škola both ways (roads of the 13:35 and the 14:11), 2 buses. One more round typed on real minutes, 13:35 / 14:52, instead of a second bus at 12:15 beside the hourly one. Real 10 at Kořenec counts a school shuttle Benešov – Kořenec (12:57 / 13:09).

- Before: 262 (every 480, 6 rows, 1 b), 262 B (every 480, 2 rows, 1 b), 262 C (every 480, 2 rows, 1 b). Buses 3 → 3.
- **262**, every 60, 2 buses: Boskovice bus st. → Kořenec, točna 12:15 13:15 14:15 15:15 16:15 17:15 18:15 19:15 (36 min, typed 14); Kořenec, točna → Boskovice bus st. 12:12 13:12 14:12 15:12 16:12 17:12 18:12 19:12 (31 min, typed 11).
- **262 Kořenec**, every 480, 1 bus: Boskovice bus st. → Kořenec, točna 13:35 (36 min, typed 274); Kořenec, točna → Boskovice bus st. 14:52 (33 min, typed 351).
- Real trips 12:00-20:00: 19, 12 within 3 min of a slot, 13 within 10; further: 12:32 Kořenec, točna → Boskovice bus st. (off before too); 12:57 Benešov, škola → Boskovice bus st. (off before too); 12:57 Benešov → Kořenec, točna (off before too); 14:47 Boskovice bus st. → Kořenec, točna; 17:37 Kořenec, točna → Boskovice bus st.; 18:52 Kořenec, točna → Benešov (off before too).

### 961

Its real bus day as four rows every 240: out and back by Benešov and Buková, out and back by tábor Metra (14:15, 15:11, 16:10, 17:10 are real; typed 14:15, 15:10, 16:10, 17:10). Prostějov 15:10 / 17:35 and Velenov 13:10, 14:09 / 13:29, 14:24 are exact lines of their own.

- Before: 961 (every 480, 4 rows, 1 b), 961 Prostějov (every 480, 4 rows, 1 b). Buses 2 → 3.
- **961**, every 240, 1 bus: Boskovice bus st. → Protivanov 14:15 18:15 (46 min, typed 74); Protivanov → Boskovice bus st. 15:10 19:10 (51 min, typed 129); Boskovice bus st. → Protivanov 12:10 16:10 (36 min, typed 189); Protivanov → Boskovice bus st. 13:10 17:10 (44 min, typed 9).
- **961 Velenov**, every 480, 1 bus: Boskovice bus st. → Velenov 13:10 14:09 (15 min, typed 249 308); Velenov → Boskovice bus st. 13:29 14:24 (16 min, typed 268 323).
- **961 Prostějov**, every 480, 1 bus: Boskovice bus st. → Prostějov bus st. 15:10 (98 min, typed 369); Prostějov bus st. → Boskovice bus st. 17:35 (79 min, typed 34).
- Real trips 12:00-20:00: 15, 10 within 3 min of a slot, 11 within 10; further: 12:03 Protivanov → Boskovice bus st. (off before too); 12:25 Benešov → Protivanov (off before too); 14:03 Protivanov → Boskovice bus st.; 19:10 Boskovice bus st. → Protivanov (off before too).

### 271

Straight road every 90 with 1 bus, back by Tylex jídelna and Babolky. By Bezděčí to Tyršova parkoviště 3 / 3 exact, 1 bus. 2 buses as before.

- Before: 271 (every 480, 6 rows, 1 b), 271 B (every 480, 5 rows, 1 b). Buses 2 → 2.
- **271**, every 90, 1 bus: Velké Opatovice, závod → Letovice, Kochov 13:12 14:42 16:12 17:42 19:12 (40 min, typed 11); Letovice, Kochov → Velké Opatovice, závod 12:26 13:56 15:26 16:56 18:26 19:56 (44 min, typed 55).
- **271 Tyršova**, every 480, 1 bus: Velké Opatovice bus st. → Letovice, Tyršova parkoviště 13:06 15:09 17:06 (39 min, typed 5 245 368); Letovice, Tyršova parkoviště → Velké Opatovice bus st. 14:19 16:10 18:06 (41 min, typed 65 318 429).
- Real trips 12:00-20:00: 16, 7 within 3 min of a slot, 10 within 10; further: 12:47 Letovice, u školy → Velké Opatovice bus st. (off before too); 14:18 Velké Opatovice, závod → Letovice, Kochov; 14:59 Letovice, Kochov → Velké Opatovice bus st.; 18:22 Velké Opatovice bus st. → Malá Roudka, Skočova Lhota (off before too); 18:30 Letovice, Chlum → Letovice, Kochov (off before too); 18:55 Letovice, Kochov → Velké Opatovice bus st. (off before too).

### 272

Every 60, 2 buses. Slatina, U hasičárny has no other bus towards Velké Opatovice: the shuttle stays exact, 1 bus.

- Before: 272 (every 480, 6 rows, 1 b), 272 B (every 480, 6 rows, 1 b). Buses 2 → 3.
- **272**, every 60, 2 buses: Velké Opatovice bus st. → Letovice, u školy 12:39 13:39 14:39 15:39 16:39 17:39 18:39 19:39 (42 min, typed 38); Letovice, u školy → Velké Opatovice bus st. 12:39 13:39 14:39 15:39 16:39 17:39 18:39 19:39 (51 min, typed 38).
- **272 Slatina**, every 480, 1 bus: Velké Opatovice bus st. → Slatina, U hasičárny 12:59 18:34 (10 min, typed 93 238); Slatina, U hasičárny → Velké Opatovice bus st. 13:10 18:44 (10 min, typed 103 249).
- Real trips 12:00-20:00: 17, 15 within 3 min of a slot, 16 within 10; further: 12:09 Velké Opatovice bus st. → Letovice, náměstí (off before too).

### 273

Every 60, the same 2 buses: Letovice :09, Březová :20 (three of the six real minutes, the others :26). Slatinka is passed twice each trip.

- Before: 273 (every 480, 2 rows, 2 b). Buses 2 → 2.
- **273**, every 60, 2 buses: Letovice, náměstí → Březová nad Svitavou, náměstí 12:09 13:09 14:09 15:09 16:09 17:09 18:09 19:09 (27 min, typed 8); Březová nad Svitavou, náměstí → Letovice, náměstí 12:20 13:20 14:20 15:20 16:20 17:20 18:20 19:20 (28 min, typed 19).
- Real trips 12:00-20:00: 13, 10 within 3 min of a slot, 12 within 10; further: 12:50 Březová nad Svitavou, náměstí → Letovice, u školy (off before too).

### 274

Real 9 / 9 at Křetín. Every 60 with 1 bus (Bohuňov :37 instead of :30) and two exact rounds 14:36 / 15:30 and 18:36 / 19:10 with the other.

- Before: 274 (every 480, 2 rows, 2 b). Buses 2 → 2.
- **274**, every 60, 1 bus: Letovice rail. st. → Bohuňov, náves 12:06 13:06 14:06 15:06 16:06 17:06 18:06 19:06 (29 min, typed 5); Bohuňov, náves → Letovice rail. st. 12:37 13:37 14:37 15:37 16:37 17:37 18:37 19:37 (22 min, typed 36).
- **274 Bohuňov**, every 480, 1 bus: Letovice rail. st. → Bohuňov, náves 14:36 18:36 (29 min, typed 95 335); Bohuňov, náves → Letovice rail. st. 15:30 19:10 (22 min, typed 129 389).
- Real trips 12:00-20:00: 16, 9 within 3 min of a slot, 15 within 10; further: 19:40 Letovice rail. st. → Horní Poříčí (off before too).

### 275

Every 60, 2 buses: Letovice :09, Olešnice :08.

- Before: 275 (every 480, 6 rows, 1 b), 275 B (every 480, 4 rows, 1 b). Buses 2 → 2.
- **275**, every 60, 2 buses: Letovice rail. st. → Olešnice, náměstí 12:09 13:09 14:09 15:09 16:09 17:09 18:09 19:09 (37 min, typed 8); Olešnice, náměstí → Letovice rail. st. 12:08 13:08 14:08 15:08 16:08 17:08 18:08 19:08 (35 min, typed 7).
- Real trips 12:00-20:00: 13, 12 within 3 min of a slot, 12 within 10; further: 15:22 Olešnice, náměstí → Letovice rail. st..

### 276

Real 6 / 5. One line every 90 to Hluboké, 1 bus, instead of a Kunštát and a Hluboké line: Hluboké gets 6 / 5 against 3 / 3. The running times (29 and 34 min) leave out the stand of 7 to 20 min at Kunštát in the timetable, as no time is typed there; Hluboké 14:12 and 17:12 make Kunštát 14:23 and 17:23, the real minutes.

- Before: 276 (every 480, 2 rows, 1 b), 276 Hluboké (every 480, 2 rows, 1 b). Buses 2 → 1.
- **276**, every 90, 1 bus: Letovice rail. st. → Kunštát, Hluboké u Kunštátu 12:06 13:36 15:06 16:36 18:06 19:36 (29 min, typed 35); Kunštát, Hluboké u Kunštátu → Letovice rail. st. 12:42 14:12 15:42 17:12 18:42 (34 min, typed 71).
- Real trips 12:00-20:00: 12, 3 within 3 min of a slot, 3 within 10; further: 12:23 Kunštát, náměstí → Letovice rail. st. (off before too); 13:49 Kunštát, náměstí → Kunštát, Hluboké u Kunštátu (off before too); 14:00 Kunštát, Hluboké u Kunštátu → Letovice rail. st. (off before too); 14:04 Letovice, u školy → Kunštát, Hluboké u Kunštátu; 15:00 Kunštát, Hluboké u Kunštátu → Letovice rail. st.; 16:06 Letovice rail. st. → Kunštát, Hluboké u Kunštátu; 16:23 Kunštát, náměstí → Letovice rail. st.; 17:00 Kunštát, Hluboké u Kunštátu → Letovice rail. st.; 17:06 Letovice rail. st. → Kunštát, náměstí (off before too).

### 277

277 Horní Štěpánov with the 12:09 from Šebetov (typed as Letovice 11:36, so 19:36 too) and a return at 18:00; the same bus. The other two lines are untouched.

- Before: 277 Kořenec (every 480, 2 rows, 1 b), 277 Horní Štěpánov (every 480, 2 rows, 1 b), 277 Šebetov (every 480, 2 rows, 1 b). Buses 3 → 3.
- **277 Kořenec**: untouched.
- **277 Horní Štěpánov**, every 480, 1 bus: Letovice rail. st. → Horní Štěpánov, točna 17:06 19:36 (48 min, typed 5 155); Horní Štěpánov, točna → Letovice rail. st. 12:58 18:00 (47 min, typed 59 237).
- **277 Šebetov**, every 480, 1 bus: Letovice rail. st. → Šebetov 13:06 (29 min, typed 245); Šebetov → Letovice, u školy 13:40 (22 min, typed 279).
- Real trips 12:00-20:00: 11, 11 within 3 min of a slot, 11 within 10.

### 290

Every 60, the same 2 buses: exact from 14:15 to 19:14.

- Before: 290 (every 480, 2 rows, 2 b). Buses 2 → 2.
- **290**, every 60, 2 buses: Cetkovice → Jevíčko, náměstí 12:14 13:14 14:14 15:14 16:14 17:14 18:14 19:14 (28 min, typed 13); Jevíčko, náměstí → Cetkovice 12:15 13:15 14:15 15:15 16:15 17:15 18:15 19:15 (29 min, typed 14).
- Real trips 12:00-20:00: 15, 13 within 3 min of a slot, 13 within 10; further: 14:45 Cetkovice → Úsobrno, závod (off before too); 15:00 Úsobrno, závod → Cetkovice (off before too).

### 245

Exact, 1 bus: the 16:12 added; its partner 16:28 back has no real bus.

- Before: 245 (every 480, 2 rows, 1 b). Buses 1 → 1.
- **245**, every 480, 1 bus: Lysice, pohostinství → Kunice 13:12 15:12 16:12 18:17 (14 min, typed 76 251 371 431); Kunice → Lysice, pohostinství 13:26 15:26 16:28 18:31 (12 min, typed 90 265 385 447).
- Real trips 12:00-20:00: 7, 7 within 3 min of a slot, 7 within 10.

### 313

Every 60, the same 2 buses, all 14 real trips on slots.

- Before: 313 (every 480, 2 rows, 2 b). Buses 2 → 2.
- **313**, every 60, 2 buses: Lysice, škola točna → Kuřim rail. st. 12:33 13:33 14:33 15:33 16:33 17:33 18:33 19:33 (56 min, typed 32); Kuřim rail. st. → Lysice, škola točna 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30 (53 min, typed 29).
- Real trips 12:00-20:00: 14, 14 within 3 min of a slot, 14 within 10.

### 157

Vyškov – Habrůvka every 60, 2 buses (exact 2): :43 and :40 are the real minutes. Adamov – Bukovinka every 90, 1 bus (exact 2). Račice, točna 3 / 3 exact: the stop has no other bus.

- Before: 157 (every 480, 8 rows, 1 b), 157 Adamov (every 480, 8 rows, 1 b), 157 B (every 480, 7 rows, 1 b), 157 Křtiny (every 480, 4 rows, 1 b). Buses 4 → 4.
- **157**, every 60, 2 buses: Vyškov → Habrůvka 12:43 13:43 14:43 15:43 16:43 17:43 18:43 19:43 (43 min, typed 42); Habrůvka → Vyškov 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40 (42 min, typed 39).
- **157 Račice**, every 480, 1 bus: Vyškov → Račice-Pístovice, Račice, točna 12:43 14:05 17:43 (17 min, typed 42 222 304); Račice-Pístovice, Račice, točna → Vyškov 13:05 14:24 18:03 (17 min, typed 62 244 323).
- **157 Adamov**, every 90, 1 bus: Adamov rail. st. → Bukovinka 12:52 14:22 15:52 17:22 18:52 (33 min, typed 81); Bukovinka → Adamov rail. st. 12:04 13:34 15:04 16:34 18:04 19:34 (30 min, typed 33).
- Real trips 12:00-20:00: 31, 21 within 3 min of a slot, 22 within 10; further: 12:10 Habrůvka → Křtiny, náměstí (off before too); 13:15 Křtiny, náměstí → Vyškov (off before too); 13:30 Adamov rail. st. → Křtiny, náměstí (off before too); 14:15 Křtiny, náměstí → Bukovinka; 14:36 Bukovinka → Adamov rail. st.; 14:55 Adamov rail. st. → Bukovinka; 15:36 Bukovinka → Adamov rail. st.; 16:55 Adamov rail. st. → Bukovinka; 18:15 Křtiny, náměstí → Vyškov.

### 201

Real 17 / 21 at Ochoz. Jedovnice every 30: Brno :09 / :39 exact; Jedovnice :02 / :32 is a minute late, which gives the 2 min turn and 4 buses instead of 5. Křtiny every 60, 2 buses (six times each way exact: 3); Brno :25 (14:25, 15:25, 16:25), Křtiny :07 (15:06, 16:06). The line 201 :39 is gone.

- Before: 201 (every 60, 2 rows, 3 b), 201 :39 (every 480, 2 rows, 3 b), 201 Křtiny (every 480, 2 rows, 3 b). Buses 9 → 6.
- **201**, every 30, 4 buses: Brno → Jedovnice, garáže ČAD 12:09 12:39 13:09 13:39 14:09 14:39 15:09 15:39 16:09 16:39 17:09 17:39 18:09 18:39 19:09 19:39 (51 min, typed 8); Jedovnice, garáže ČAD → Brno 12:02 12:32 13:02 13:32 14:02 14:32 15:02 15:32 16:02 16:32 17:02 17:32 18:02 18:32 19:02 19:32 (48 min, typed 1).
- **201 Křtiny**, every 60, 2 buses: Brno → Křtiny, náměstí 12:25 13:25 14:25 15:25 16:25 17:25 18:25 19:25 (40 min, typed 24); Křtiny, náměstí → Brno 12:07 13:07 14:07 15:07 16:07 17:07 18:07 19:07 (34 min, typed 6).
- Real trips 12:00-20:00: 38, 33 within 3 min of a slot, 34 within 10; further: 13:56 Brno → Ochoz u Brna, U Votrubů (off before too); 14:54 Brno → Křtiny, náměstí; 15:54 Brno → Křtiny, náměstí; 16:54 Brno → Křtiny, náměstí (off before too).

## Audits

- Step 4 (200 legs, 155 ok): the 39 EMPTY and 6 FEWER legs are interval rows with slots bent from the real minute, or slots with no real bus in the two hours it reads; each line names them under To check. 245 (Kunice 16:28) is the partner slot of the real 16:12. 257 Lysice FEWER: the window holds the other 257 trips through Lysice. 215 as on 19 Dec.
- branch_check: SLOT-BRANCH 250 + 301 Kuřim (its 16:50 starts at 17. listopadu, typed from Kosmonautů 16:47); BRANCH 234 poliklinika, 271 Tyršova and 157 Adamov: other trips of the line are read at the same stops, no slot stands for them.
- path_check: 222 Zborovce 13:31 is matched to the 13:03 loop, which goes on by Horní Lhota (222 Horní Lhota runs that road); 255 13:34 also calls at u školy (on the card).
- passing_check: the EACH WAY and ONE WAY lines are the bent minutes above. 253 as before.

## Thin places corrected

Places with fewer buses than in reality (`registers/JMK/2026-12-22/thin_audit.md`), checked against the national export of 11 Dec 2026 (the same trips and minutes). The values here replace those above. 89 → 90 Simutrans lines, 127 → 128 buses; 87 lines unchanged.

| Gap | Line | Change | Stretch | Real | Typed before → now | Buses |
|---|---|---|---|---|---|---|
| 37 | 231 | row out by Rozstání, křižovatka (road of the 16:43 and 17:43), 54 instead of 60 min, minute the same | Lipovec, kravín → Rozstání, křižovatka | 5 | 0 → 8 | 3 → 3 |
| | 231 Rozstání, new | every 480, Blansko 14:43 and 18:43 through the village, 60 min, back empty | Lipovec → Rozstání, obchod | 2 | 8 → 2 | +1 |
| | | | Kulířov → Studnice | 9 | 8 → 10 | |
| – | 272 Slatina | also Velké Opatovice 15:01 and Slatina, U hasičárny 15:13 | Slatina, U hasičárny → Velké Opatovice | 4 | 2 → 3 | 1 → 1 |

Only the road by the crossroads would take the village its two buses from Blansko (431 of the Prostějovsko sheet comes from Prostějov), so they are a line of their own.
961: the sentence about licence 780961 gives what stands on the Prostějovsko sheet: 961 Benešov (every 240: Prostějov 14:45, 18:45, Boskovice 13:00, 17:00, back by Benešov and Buková, for the real 17:10) and 961 Boskovice (every 240: Prostějov 12:45, 16:45, Boskovice 15:00, 19:00, back by tábor Metra), two lines, together every two hours.

Left, named on the page (To check): 272 at Slatina, U hasičárny from Letovice (the 11:39 and the 14:38), 245 at Lysice, škola on the way out, 250 at Boskovice, Komenského, 222 at Erbenova ZŠ, and the single trips under "Other roads" (157, 235, 251, 255, 257, 271, 273 to 276, 290, 301, 961). The fourth bus from U hasičárny left Letovice at 11:39.
`oneway_check.py` 92 → 89 rows; the ones not named on the page left their first stop before 12:00 (231 11:43, 233 11:55, 250 11:52, 253 11:36 and 11:37, 257 11:17, 301 11:56) or are 124 of the Velkomeziříčsko sheet.
`thin_both.py`: 222 and 253 as before. `simplify_check.py` against the published page: LIMIT 0, STOPS 0; its one LOST trip is the 15:39 to Lipovec, točna, whose nearest bus (15:43) now passes Lipovec without the loop at točna.
`double_check.py` and `spacing_check.py`: no new row of this page.

# Method check, Rychnovsko, 22 Dec 2026

Timetable: export of 22 Dec 2026, Tuesday 12 Jan 2027. Written by `authoring/write_method_check.py`; the decisions are hand-written in `authoring/decisions.json`.

| | Simutrans lines | rows | every 480 | buses |
|---|---|---|---|---|
| draft of 12 Dec | 48 | 126 | 34 | 61 |
| now | 61 | 160 | 35 | 79 |

Rules: registers/HKK/briefs/BRIEF.md and RULINGS.md (22 Dec); changed after the reviews, last on 23 Dec after the mended far_check.py and settle_check.py (registers/PLK). A real trip that costs no bus is typed, up to four rows a line; a place thin in both directions is mended also for a bus. Interval where 4 or more trips run each way or the real trips keep one, else the real minutes every 480. Bus counts were recounted by following each bus round its slots (same result on every line; lines whose buses run different rounds, as 115, 240 and 309 Provodov, by matching arrivals to departures at both ends). Turns under 2 minutes are real ones or 1 minute: 204 + 260 Osečnice 14:57/14:57, 220 + 222 Kostelec 14:59/15:00, 207 Libel + 665283 Litohrady 13:07/13:08, 240 Říčky 14:39/14:40, 313 → 330 14:29/14:30 (marked run-on), 981 Doudleby 14:59/15:00, MHD Kostelec náměstí 13:27/13:28 (really 13:26/13:27), 665281 both ends (14:56 to 18:27), 271 + 273 13:12/13:13, 13:52/13:53 and 15:14/15:15.

## Busiest stretch of every line, 12:00–20:00

Real and typed departures each way at the first stop named, all Simutrans lines of the number together.

| Line | Stretch | Real | Typed | Buses draft → now |
|---|---|---|---|---|
| 115 | Častolovice, náměstí – Častolovice, železniční zastávka | 4 / 2 | 3 / 3 | 1 → 3 |
| 309 | Dobruška, Laichterova – Dobruška, autobusová stanice | 25 / 25 | 30 / 30 | 6 → 7 |
| 201 | Rokytnice v Orlických horách, Vánoční ozdoby – Rokytnice v Orlických horách, železniční stanice | 7 / 6 | 8 / 9 | 2 → 2 |
| 202 | Javornice, Betlém – Javornice, hájovna | 6 / 5 | 5 / 5 | 2 → 1 |
| 203 | Sudslava, obecní úřad – Sudslava, odbočka Lhoty | 6 / 6 | 8 / 8 | 1 → 1 |
| 204 | Skuhrov nad Bělou, Rybníčky, dřevovýroba – Skuhrov nad Bělou, nákupní středisko | 3 / 4 | 5 / 5 | 1 → 3 |
| 205 | Liberk, Hláska – Liberk, rozcestí Hláska | 5 / 4 | 4 / 4 | 1 → 2 |
| 206 | Rychnov nad Kněžnou, střed – Rychnov nad Kněžnou, železniční stanice | 4 / 1 | 5 / 6 | 1 → 1 |
| 207 | Lično, náves – Lično, odbočka Černíkovice | 7 / 6 | 8 / 8 | 1 → 2 |
| 208 | Rychnov nad Kněžnou, nemocnice – Rychnov nad Kněžnou, střed | 3 / 3 | 4 / 5 | 1 → 1 |
| 210 | Týniště nad Orlicí, Geriatrické centrum – Týniště nad Orlicí, železniční stanice | 3 / 6 | 5 / 9 | 1 → 2 |
| 211 | Týniště nad Orlicí, Geriatrické centrum – Týniště nad Orlicí, železniční stanice | 2 / 3 | 4 / 4 | 1 → 1 |
| 219 | Rychnov nad Kněžnou, střed – Rychnov nad Kněžnou, železniční stanice | 2 / 2 | 9 / 9 | 1 → 1 |
| 220 | Častolovice, náměstí – Častolovice, železniční stanice | 3 / 3 | 2 / 2 | 1 → 2 |
| 221 | Častolovice, náměstí – Častolovice, železniční stanice | 4 / 4 | 4 / 4 | 1 → 1 |
| 222 | Kostelec nad Orlicí, Kostelecká Lhota, Slavětín – Kostelec nad Orlicí, Kostelecká Lhota, prodejna | 8 / 6 | 9 / 9 | 2 → 2 |
| 223 | mornings only | 0 / 0 | see below | 0 → 1 |
| 225 | Rychnov nad Kněžnou, střed – Rychnov nad Kněžnou, železniční stanice | 10 / 7 | 11 / 7 | 2 → 4 |
| 227 | Kostelec nad Orlicí, Povidlov – Kostelec nad Orlicí, náměstí | 3 / 4 | 4 / 4 | 1 → 1 |
| 240 | Rokytnice v Orlických horách, Prostřední Rokytnice – Rokytnice v Orlických horách, odbočka Říčky | 6 / 5 | 11 / 11 | 1 → 3 |
| 260 | Dobruška, Laichterova – Dobruška, autobusová stanice | 8 / 7 | 10 / 10 | 2 → 3 |
| 261 | Opočno, hřbitov – Opočno, náměstí | 7 / 7 | 8 / 8 | 3 → 3 |
| 263 | Dobruška, Grafitec – Dobruška, autobusová stanice | 5 / 7 | 4 / 5 | 2 → 3 |
| 265 | Lično, náves – Voděrady, Uhřínovice, odbočka Ježkovice | 6 / 6 | 8 / 8 | 4 → 2 |
| 270 | Opočno, Hradecká – Opočno, náměstí | 2 / 2 | 2 / 2 | 1 → 1 |
| 331 | Sedloňov, Dolní Sedloňov – Sněžné, odbočka Dobřany | 5 / 7 | 8 / 8 | 2 → 2 |
| 931 | Rychnov nad Kněžnou, Pod Budínem – Rychnov nad Kněžnou, železniční stanice | 3 / 3 | 3 / 3 | 1 → 2 |
| 981 | Žamberk, Na Skalách – Žamberk, autobusové nádraží | 4 / 4 | 8 / 8 | 1 → 1 |
| 111 | České Meziříčí, autobusová stanice – České Meziříčí, pošta | 6 / 7 | 8 / 8 | 4 → 3 |
| 262 | Janov, Tis, odbočka Sněžné – Sněžné, dolní | 7 / 7 | 16 / 16 | 2 → 2 |
| 264 | Hradec Králové, Ostravská – Hradec Králové, Stoletá | 4 / 6 | 7 / 7 | 3 → 4 |
| 266 | mornings only | 0 / 0 | see below | 0 → on another card |
| 267 | Nové Město nad Metují, Husovo náměstí – Nové Město nad Metují, náměstí Republiky | 2 / 2 | 2 / 2 | 1 → 1 |
| 313 | Jasenná, bytovky – Jasenná, točna | 7 / 5 | 6 / 6 | 2 → 4 |
| 338 | Nové Město nad Metují, Na Rychtě – Nové Město nad Metují, železniční stanice | 1 / 0 | 1 / 0 | 0 → on another card |
| MHD Kostelec nad Orlicí | Kostelec nad Orlicí, Ferodo – Kostelec nad Orlicí, železniční zastávka | 3 / 2 | 3 / 3 | 1 → 1 |
| MHD Týniště nad Orlicí 271 | Týniště nad Orlicí, V Sítinách – Týniště nad Orlicí, náměstí | 3 / 3 | 4 / 4 | 1 → 2 |
| MHD Týniště nad Orlicí 273 | Týniště nad Orlicí, Geriatrické centrum – Týniště nad Orlicí, náměstí | 0 / 3 | 0 / 3 | 0 → on another card |
| MHD Týniště nad Orlicí 275 | mornings only | 0 / 0 | see below | 0 → on another card |
| MHD Rychnov nad Kněžnou 665281 | Vamberk, Merklovice, dolní – Vamberk, sídliště | 6 / 6 | 9 / 9 | 1 → 2 |
| MHD Rychnov nad Kněžnou 665282 | Rychnov nad Kněžnou, střed – Rychnov nad Kněžnou, železniční stanice | 5 / 6 | 8 / 8 | 1 → 1 |
| MHD Rychnov nad Kněžnou 665283 | Rychnov nad Kněžnou, Staré náměstí – Rychnov nad Kněžnou, nemocnice | 4 / 5 | 4 / 4 | 1 → 1 |
| MHD Rychnov nad Kněžnou 665285 | Jahodov, v kopci – Rychnov nad Kněžnou, Roveň, prodejna | 0 / 1 | 0 / 1 | 0 → on another card |

Rychnov, hospital – centre of 225 is listed by thin_both.py: it is on 204, 201, 202 and others. 202 equals the real count. places_check.py: of this page only Vysoké Mýto (940, Orlickoústecko) is on no typed line.

## Line by line

### 115

From Rychnov 11:47 and 14:30, to Rychnov 11:30, 14:20 and 16:55, all on their minutes and roads. Blešno and Nepasice had no bus to or from Rychnov, Častolovice and Týniště: the 11:47 and the 14:20, which go that way, are a line of their own with 1 bus. The main line runs the 14:30, the 16:55 and the 11:30 (by Vamberk) with a 17:50 out that has no real bus, four rows, 2 buses. More buses come to Rychnov than leave (4 with the 12:49 from Častolovice, 2 out); the 12:49 is half an hour after the 11:30 on the same road.

- Real, odd trip numbers: 14:30 nemocnice → Terminál HD.
- Real, even: 12:49 železniční stanice → nemocnice; 14:20 Terminál HD → železniční stanice; 16:55 Terminál HD → nemocnice.
- **115**, every 480, 2 buses: nemocnice → Terminál HD 14:30 (94 min, typed 329); Terminál HD → nemocnice 16:55 (81 min, typed 474); nemocnice → Terminál HD 17:50 (94 min, typed 49); Terminál HD → nemocnice 19:30 (85 min, typed 149).
- **115 Blešno**, every 480, 1 bus: nemocnice → Terminál HD 19:47 (90 min, typed 166); Terminál HD → nemocnice 14:20 (87 min, typed 319).
- Of the real trips leaving 12:00–20:00, 3 are within 10 minutes of a slot, further: 12:49 železniční stanice → nemocnice (28 min).
- Buses 1 → 3.

### 309

13 / 13, four licences (641309, 642309, 661309, 662309). Main line every 40, 12 / 12, 4 buses. The shift bus past Škoda Auto exact, 1 bus. The three trips through Provodov and Šonov (Rychnov 14:39, 16:34, Náchod 16:15) exact on a line of their own with one way back without a real bus, 2 buses: they are 115 minutes apart and a round takes 170, so one bus cannot run both. Cheaper form tried: the main line as two lines every 80, one of them by Provodov, 5 buses in all, 13 / 13; the real 14:39 and 16:34 are 35 minutes apart in the 80, so one of them is always 22 minutes or more off: not taken. Every 30 at :03 / :33 and :10 / :40 is nearer to the minutes (2 and 4 minutes on average instead of 9 and 11) but has 16 / 16 and 6 buses.

- Real, odd trip numbers: 12:07 autobusová stanice → železniční stanice; 12:37 autobusová stanice → železniční stanice; 13:02 autobusová stanice → železniční stanice; 13:30 autobusová stanice → železniční stanice; 14:00 autobusová stanice → železniční stanice; 14:35 autobusová stanice → železniční stanice; 15:00 autobusová stanice → železniční stanice; 15:40 autobusová stanice → železniční stanice; 16:15 autobusová stanice → železniční stanice; 16:40 autobusová stanice → železniční stanice; 17:40 autobusová stanice → železniční stanice; 18:40 autobusová stanice → železniční stanice; 19:40 autobusová stanice → železniční stanice.
- Real, even: 12:03 železniční stanice → autobusová stanice; 12:33 železniční stanice → autobusová stanice; 13:30 železniční stanice → autobusová stanice; 14:04 železniční stanice → autobusová stanice; 14:12 železniční stanice → autobusová stanice; 14:39 železniční stanice → autobusová stanice; 15:05 železniční stanice → autobusová stanice; 15:35 železniční stanice → autobusová stanice; 16:03 železniční stanice → autobusová stanice; 16:34 železniční stanice → autobusová stanice; 17:03 železniční stanice → autobusová stanice; 18:08 železniční stanice → autobusová stanice; 19:03 železniční stanice → autobusová stanice.
- **309**, every 40, 4 buses: železniční stanice → autobusová stanice 12:03 12:43 13:23 14:03 14:43 15:23 16:03 16:43 17:23 18:03 18:43 19:23 (77 min, typed 22); autobusová stanice → železniční stanice 12:02 12:42 13:22 14:02 14:42 15:22 16:02 16:42 17:22 18:02 18:42 19:22 (75 min, typed 21).
- **309 Provodov**, every 480, 2 buses: železniční stanice → autobusová stanice 16:34 14:39 (86 min, typed 338 453); autobusová stanice → železniční stanice 16:15 18:22 (80 min, typed 81 434).
- **309 Škoda**, every 480, 1 bus: autobusová stanice → železniční stanice 12:07 (96 min, typed 186); železniční stanice → autobusová stanice 14:12 (85 min, typed 311).
- Of the real trips leaving 12:00–20:00, 17 are within 10 minutes of a slot, further: 13:02 autobusová stanice → železniční stanice (20 min); 15:00 autobusová stanice → železniční stanice (18 min); 15:05 železniční stanice → autobusová stanice (18 min); 15:35 železniční stanice → autobusová stanice (12 min); 15:40 autobusová stanice → železniční stanice (18 min); 17:03 železniční stanice → autobusová stanice (20 min); 17:40 autobusová stanice → železniční stanice (18 min); 19:03 železniční stanice → autobusová stanice (20 min); 19:40 autobusová stanice → železniční stanice (18 min).
- Buses 6 → 7.

### 201

8 out, 5 back (the sixth turns at Nebeská Rybná). Two roads in turn, each every 120 with one bus. The return trips beyond the real 5 come with the two buses; none is an empty run. 201 → 205 at Nebeská Rybná: typed, see 205.

- Real, odd trip numbers: 12:08 nemocnice → železniční stanice; 13:05 nemocnice → železniční stanice; 14:15 nemocnice → železniční stanice; 15:14 nemocnice → železniční stanice; 15:15 železniční stanice → konečná; 16:10 nemocnice → železniční stanice; 17:14 nemocnice → železniční stanice; 18:10 nemocnice → železniční stanice; 19:25 nemocnice → železniční stanice.
- Real, even: 12:05 železniční stanice → nemocnice; 13:05 železniční stanice → nemocnice; 14:10 železniční stanice → nemocnice; 16:05 železniční stanice → nemocnice; 17:05 železniční stanice → nemocnice.
- **201**, every 120, 1 bus: nemocnice → železniční stanice 13:14 15:14 17:14 19:14 (46 min, typed 13); železniční stanice → nemocnice 12:05 14:05 16:05 18:05 (40 min, typed 64).
- **201 Pěčín**, every 120, 1 bus: nemocnice → železniční stanice 12:10 14:10 16:10 18:10 (40 min, typed 69); železniční stanice → nemocnice 13:05 15:05 17:05 19:05 (36 min, typed 4).
- **201 + 205**, every 480, 1 bus: as 201 železniční stanice → konečná 15:15 (11 min, typed 374); as 205 konečná → železniční stanice numbered 205 from here, the real 15:27 (28 min); as 205 železniční stanice → hotel 17:15 (49 min, typed 14); as 205 hotel → železniční stanice empty, no stops on the way (25 min).
- Of the real trips leaving 12:00–20:00, 13 are within 10 minutes of a slot, further: 19:25 nemocnice → železniční stanice (11 min).
- Buses 2 → 2.

### 202

5 / 5. Every 90 reaches 5 with one bus, 43 + 43 minutes and 2 minutes at each end. Every 60 would keep all real minutes with 2 buses and 8 trips. Minutes chosen between those of 201 (13 to 17 minutes apart at Rychnov).

- Real, odd trip numbers: 13:38 nemocnice → autobusové nádraží; 14:42 nemocnice → autobusové nádraží; 15:42 nemocnice → autobusové nádraží; 17:44 střed → autobusové nádraží; 18:42 nemocnice → autobusové nádraží.
- Real, even: 13:35 autobusové nádraží → nemocnice; 14:38 autobusové nádraží → nemocnice; 15:35 autobusové nádraží → střed; 17:35 autobusové nádraží → střed; 19:35 autobusové nádraží → železniční stanice.
- **202**, every 90, 1 bus: nemocnice → autobusové nádraží 12:57 14:27 15:57 17:27 18:57 (43 min, typed 86); autobusové nádraží → nemocnice 12:12 13:42 15:12 16:42 18:12 19:42 (43 min, typed 41).
- Of the real trips leaving 12:00–20:00, 2 are within 10 minutes of a slot, further: 13:38 nemocnice → autobusové nádraží (41 min); 14:38 autobusové nádraží → nemocnice (34 min); 14:42 nemocnice → autobusové nádraží (15 min); 15:35 autobusové nádraží → střed (23 min); 15:42 nemocnice → autobusové nádraží (15 min); 17:35 autobusové nádraží → střed (37 min); 17:44 střed → autobusové nádraží (15 min); 18:42 nemocnice → autobusové nádraží (15 min).
- Buses 2 → 1.

### 203

4 out from Vamberk, 3 back, on a two-hour pattern: every 120, one bus as really.

- Real, odd trip numbers: 13:01 Přestavlky → střed; 15:01 Přestavlky → střed; 17:01 Přestavlky → náměstí.
- Real, even: 12:04 nemocnice → Přestavlky; 14:10 střed → Přestavlky; 16:10 střed → Přestavlky; 18:26 náměstí → Přestavlky.
- **203**, every 120, 1 bus: střed → Přestavlky 12:10 14:10 16:10 18:10 (48 min, typed 69); Přestavlky → střed 13:01 15:01 17:01 19:01 (49 min, typed 0).
- Of the real trips leaving 12:00–20:00, 7 are within 10 minutes of a slot.
- Buses 1 → 1.

### 204

4 out, 3 back at Osečnice. The marked run-on 204 → 225 at Rychnov, centre (16:39/16:43) fits an interval line with the 225 Častolovice – Rychnov: every 120, 4 rows, 2 buses as apart, no trip left over. Typed. The road back turns at Rychnov, railway station, where 225 ends and 204 starts. The round Solnice 14:32 – Osečnice – 14:57 was 47 to 52 minutes from a slot and Osečnice has no other line: it is typed exactly (204 + 260). The same bus first runs the marked run-on 260/51 → 260/50, Skuhrov 14:04 – Brocná – Solnice 14:22, from Solnice on the road of 204.

- Real, odd trip numbers: 13:02 železniční stanice → Lomy; 14:32 náměstí → Lomy; 15:15 železniční stanice → Lomy; 17:07 železniční stanice → Osečnice.
- Real, even: 13:48 Lomy → nákupní středisko; 14:57 Lomy → náměstí; 16:05 Lomy → střed.
- **204 + 225**, every 120, 2 buses: as 204 Lomy → střed 12:05 14:05 16:05 18:05 (34 min, typed 64); as 225 střed → železniční stanice 12:43 14:43 16:43 18:43 (30 min, typed 103); as 225 železniční stanice → železniční stanice 13:48 15:48 17:48 19:48 (28 min, typed 47); as 204 železniční stanice → Lomy 13:07 15:07 17:07 19:07 (38 min, typed 6).
- **204 + 260**, every 480, 1 bus: as 260 náměstí → náměstí 13:51 (31 min, typed 290); as 204 náměstí → Lomy 14:32 (25 min, typed 331); as 204 Lomy → náměstí 14:57 (23 min, typed 356).
- Of the real trips leaving 12:00–20:00, 6 are within 10 minutes of a slot, further: 13:48 Lomy → nákupní středisko (17 min).
- Buses 1 → 3.

### 205

Real: out 13:02, 15:10 and 17:15, back 11:55 (Nebeská Rybná 12:20), 14:08, 15:27 (the run-on from 201) and 16:17. All seven are typed at their minutes, every 480. One bus runs 13:02 / 14:08, 15:10 / 16:17 and, for the 11:55, a round that starts at 18:50 without a real bus. The marked run-on 201 → 205 (Rokytnice 15:15, Nebeská Rybná 15:26/15:27, Rychnov 15:55) is typed: the road Rokytnice – Hamernice – Nebeská Rybná has no other line, and Kunčina Ves, Kovárna gets its bus. The same bus runs the 17:15 out by Jaroslav and goes empty from Zdobnice to Rokytnice. 2 buses, as before; every 240 had moved the 13:02 by 13 minutes to the road by Jaroslav and left Jahodov with half its buses.

- Real, odd trip numbers: 14:08 hotel → železniční stanice; 15:27 konečná → železniční stanice; 16:17 hotel → železniční stanice.
- Real, even: 13:00 nemocnice → hotel; 15:10 střed → hotel; 17:15 železniční stanice → hotel.
- **205**, every 480, 1 bus: střed → hotel 18:50 13:02 15:10 (62 min, typed 109 241 369); hotel → železniční stanice 16:17 19:55 14:08 (37 min, typed 174 307 436).
- **201 + 205**, every 480, 1 bus: as 201 železniční stanice → konečná 15:15 (11 min, typed 374); as 205 konečná → železniční stanice numbered 205 from here, the real 15:27 (28 min); as 205 železniční stanice → hotel 17:15 (49 min, typed 14); as 205 hotel → železniční stanice empty, no stops on the way (25 min).
- Of the real trips leaving 12:00–20:00, 5 are within 10 minutes of a slot, further: 15:27 konečná → železniční stanice (60 min).
- Buses 1 → 2.

### 206

The timetable cuts the loop at Kačerov (marked as one run). One row, every 120, one bus. The 19:16 through Jaroslav to Kunčina Ves (19:54) and the 20:27 back are typed on the bus of the 13:27 of 220.

- Real, odd trip numbers: 13:00 nemocnice → odbočka Prorubky; 15:08 střed → odbočka Prorubky; 17:08 železniční stanice → odbočka Prorubky; 19:16 železniční stanice → bytovky.
- Real, even: 13:38 odbočka Prorubky → střed; 15:45 odbočka Prorubky → železniční stanice; 17:38 odbočka Prorubky → železniční stanice.
- **206**, every 120, 1 bus: železniční stanice → železniční stanice 13:08 15:08 17:08 19:08 (61 min, typed 7).
- **220 Paseky + 208 + 206**, every 480, 1 bus: as 220 nemocnice → náměstí 13:26 (34 min, typed 265); as 208 náměstí → nemocnice 14:02 (25 min, typed 301); as 206 nemocnice → bytovky 19:10 (44 min, typed 129); as 206 bytovky → nemocnice 12:27 (33 min, typed 206).
- Of the real trips leaving 12:00–20:00, 5 are within 10 minutes of a slot, further: 13:00 nemocnice → odbočka Prorubky (110 min); 15:08 střed → odbočka Prorubky (236 min).
- Buses 1 → 1.

### 207

All eight trips on their minutes with 2 buses (every 160 with one bus had Libel, Lično and Třebešov without a bus to or from Kostelec, and the 14:12, the 17:07 and the 13:24 40 to 60 minutes off). Bus one: Rychnov 13:02 (Lično 13:24), 15:07, 17:10 out (5 and 3 minutes after the real buses, so that the bus is back) and Kostelec 14:12, Častolovice 16:25 back; all six rows run to and from Kostelec, 7 to 10 minutes further than the real 15:02, 16:25 and 17:07. Bus two: the marked loops 14:10 and 19:05, and in between the round 12:55 / 13:08 of 665283 to Litohrady. The way back is the road of the 14:12 by Velká and Malá Lipovka, 53 minutes.

- Real, odd trip numbers: 13:24 náves → náměstí; 14:10 železniční stanice → obecní úřad; 15:02 železniční stanice → železniční stanice; 17:07 železniční stanice → železniční stanice; 19:05 železniční stanice → obecní úřad.
- Real, even: 14:12 náměstí → železniční stanice; 14:53 obecní úřad → střed; 16:25 železniční stanice → železniční stanice; 19:35 obecní úřad → železniční stanice.
- **207**, every 480, 1 bus: železniční stanice → náměstí 17:10 13:02 15:07 (46 min, typed 9 241 366); náměstí → železniční stanice 16:15 18:00 14:12 (53 min, typed 59 311 434).
- **207 Libel + 665283**, every 480, 1 bus: as 207 železniční stanice → střed 14:10 (52 min, typed 309); as 207 železniční stanice → střed 19:05 (52 min, typed 124); as 665283 nemocnice → Litohrady 12:55 (12 min, typed 234); as 665283 Litohrady → nemocnice 13:08 (8 min, typed 247).
- Of the real trips leaving 12:00–20:00, 7 are within 10 minutes of a slot, further: 14:53 obecní úřad → střed (13 min); 19:35 obecní úřad → železniční stanice (75 min).
- Buses 1 → 2.

### 208

3 / 3 at :02 and :30 to :32. Every 120 with one bus. 200 runs the other hours from Rychnov at :02, so together the road has a bus every hour. The 14:02 from Kostelec, 28 minutes from a slot, is on the bus of the 13:27 of 220.

- Real, odd trip numbers: 13:02 nemocnice → náměstí; 15:02 nemocnice → náměstí; 19:17 nemocnice → náměstí.
- Real, even: 14:02 náměstí → nemocnice; 14:32 náměstí → nemocnice; 16:30 náměstí → nemocnice.
- **208**, every 120, 1 bus: nemocnice → náměstí 13:02 15:02 17:02 19:02 (26 min, typed 1); náměstí → nemocnice 12:30 14:30 16:30 18:30 (25 min, typed 89).
- **220 Paseky + 208 + 206**, every 480, 1 bus: as 220 nemocnice → náměstí 13:26 (34 min, typed 265); as 208 náměstí → nemocnice 14:02 (25 min, typed 301); as 206 nemocnice → bytovky 19:10 (44 min, typed 129); as 206 bytovky → nemocnice 12:27 (33 min, typed 206).
- Of the real trips leaving 12:00–20:00, 5 are within 10 minutes of a slot, further: 19:17 nemocnice → náměstí (15 min).
- Buses 1 → 1.

### 209

Not modelled. Two trips a day, Rokytnice 6:51 to Vamberk and Vamberk 22:55 back. Its stops are on 201, 202 and 981 here and on 982 (Orlickoústecko).

### 210

Loop by Lípa 3 times, to Solnice or Lično 2, from Solnice 1 to 2, beside the shift bus. The real bus runs loop 14:35, Solnice 15:00, back 15:49, loop 16:35: exactly 120 minutes, so one bus, 3 rows. As two lines 2 buses. The shift bus 12:51 / 14:25 is exact; it stands at Týniště from 15:16, so it also runs the 9:51 of 275 (17:51 in the afternoon), the only bus to Štěpánovsko.

- Real, odd trip numbers: 12:40 železniční stanice → hostinec; 12:51 železniční stanice → Škoda Auto; 14:35 železniční stanice → železniční stanice; 15:00 železniční stanice → náměstí; 16:35 železniční stanice → železniční stanice; 17:15 železniční stanice → náves.
- Real, even: 12:53 železniční stanice → náves; 13:06 hostinec → železniční stanice; 14:25 Škoda Auto → železniční stanice; 15:49 náměstí → železniční stanice.
- **210**, every 120, 1 bus: železniční stanice → železniční stanice 12:35 14:35 16:35 18:35 (23 min, typed 94); železniční stanice → náměstí 13:00 15:00 17:00 19:00 (38 min, typed 119); náměstí → železniční stanice 13:49 15:49 17:49 19:49 (32 min, typed 48).
- **210 Škoda + 275**, every 480, 1 bus: as 210 železniční stanice → Škoda Auto 12:51 (39 min, typed 230); as 210 Škoda Auto → železniční stanice 14:25 (51 min, typed 324); as 665275 železniční stanice → železniční stanice 17:49 (26 min, typed 48).
- Of the real trips leaving 12:00–20:00, 7 are within 10 minutes of a slot, further: 12:53 železniční stanice → náves (39 min); 13:06 hostinec → železniční stanice (53 min); 17:15 železniční stanice → náves (15 min).
- Buses 1 → 2.

### 211

3 out, 2 back every two hours: every 120, one bus. The 17:37 really ends at Velká Čermná: the third round of 223 takes that part. 211 could run to Velká Čermná every two hours with the same bus, but all its minutes would move by about 10.

- Real, odd trip numbers: 13:37 železniční stanice → autobusová stanice; 15:37 železniční stanice → autobusová stanice; 17:37 železniční stanice → obecní úřad.
- Real, even: 14:03 autobusová stanice → železniční stanice; 16:03 autobusová stanice → železniční stanice.
- **211**, every 120, 1 bus: železniční stanice → autobusová stanice 13:37 15:37 17:37 19:37 (23 min, typed 36); autobusová stanice → železniční stanice 12:03 14:03 16:03 18:03 (20 min, typed 62).
- Of the real trips leaving 12:00–20:00, 5 are within 10 minutes of a slot.
- Buses 1 → 1.

### 217

Not modelled. One trip a day, Rychnov 22:37 by Dlouhá Ves and Peklo to Vamberk, which runs on as 209. All its stops are on MHD Rychnov 665281.

### 219

Shift bus, exact. It stands at Rychnov from 14:47, so it also runs the round Solnice 15:36 – Opočno – 16:01 – Rychnov of 261, from Rychnov on the road of the 16:25. The trips 16:27 and 16:50 to and from Lukavice are slots of 665282.

- Real, odd trip numbers: 13:00 železniční stanice → zámek; 16:27 železniční stanice → horní.
- Real, even: 14:21 zámek → železniční stanice; 16:50 horní → železniční stanice.
- **219 + 261**, every 480, 1 bus: as 219 železniční stanice → zámek 13:00 (30 min, typed 239); as 219 zámek → železniční stanice 14:21 (26 min, typed 320); as 261 železniční stanice → náměstí 15:25 (33 min, typed 384); as 261 náměstí → železniční stanice 16:01 (39 min, typed 420).
- **MHD Rychnov 665282**, every 60, 1 bus: as 665282/219 železniční stanice → horní 12:28 13:28 14:28 15:28 16:28 17:28 18:28 19:28 (18 min, typed 27); as 665282/219 horní → železniční stanice 12:55 13:55 14:55 15:55 16:55 17:55 18:55 19:55 (21 min, typed 54).
- Of the real trips leaving 12:00–20:00, 4 are within 10 minutes of a slot.
- Buses 1 → 1.

### 220

2 out, 1 back, exact: 13:27 (typed 13:26, so that the bus has 2 minutes at Kostelec after the round by Paseky), 14:25 and 15:00, 2 buses as the two trips out are 58 minutes apart and a round takes 74. The 13:27 goes by Častolovice, škola and Paseky on the road of the real 6:42, which also stands for the school round 13:30 – Paseky – 13:44 (one call for the two, the bus passes both ways). Both buses stand free for hours, so they run other real trips in four timed rows each: 220 + 222 the 17:42 to Lhoty u Potštejna (really 18:04 there; the nearest slot of 227 was 18:50), with the 18:06 back and an empty run to and from Kostelec; 220 Paseky + 208 + 206 the 14:02 of 208 and the 19:16 and 20:27 of 206.

- Real, odd trip numbers: 13:27 nemocnice → náměstí; 13:38 Paseky → železniční stanice; 14:25 nemocnice → náměstí.
- Real, even: 13:30 železniční stanice → Paseky; 15:00 náměstí → železniční stanice.
- **220 + 222**, every 480, 1 bus: as 220 nemocnice → náměstí 14:25 (34 min, typed 324); as 220 náměstí → nemocnice 15:00 (38 min, typed 359); as 220 nemocnice → náměstí empty, no stops on the way (26 min); as 222 náměstí → náves 17:42 (22 min, typed 41); as 222 náves → náměstí 18:06 (19 min, typed 65); as 220 náměstí → nemocnice empty, no stops on the way (26 min).
- **220 Paseky + 208 + 206**, every 480, 1 bus: as 220 nemocnice → náměstí 13:26 (34 min, typed 265); as 208 náměstí → nemocnice 14:02 (25 min, typed 301); as 206 nemocnice → bytovky 19:10 (44 min, typed 129); as 206 bytovky → nemocnice 12:27 (33 min, typed 206).
- Of the real trips leaving 12:00–20:00, 3 are within 10 minutes of a slot, further: 13:30 železniční stanice → Paseky (14 min); 13:38 Paseky → železniční stanice (12 min).
- Buses 1 → 2.

### 221

4 loops, all the same way round, exact: 13:15, 14:15, 15:37 and 17:15 from Kostelec, 42 minutes, one bus, shortest stand 18 minutes. The 14:22 really starts and ends at Častolovice; the bus comes from Kostelec for it. Every 120 also needed one bus but had the 14:22 nearly an hour off at Hřibiny, Hoděčín and Olešnice.

- Real, odd trip numbers: none.
- Real, even: 13:15 náměstí → náměstí; 14:22 železniční stanice → železniční stanice; 15:37 náměstí → náměstí; 17:15 náměstí → náměstí.
- **221**, every 480, 1 bus: náměstí → náměstí 17:15 13:15 14:15 15:37 (42 min, typed 14 254 314 396).
- Of the real trips leaving 12:00–20:00, 4 are within 10 minutes of a slot.
- Buses 1 → 1.

### 222

7 out (5 to Choceň), 6 back: every 60 on the exact minutes, 2 buses. Out by Borovnice, u kapličky as the 13:42 and 15:42. The 17:42 really ends at Lhoty u Potštejna: typed there on the free bus of 220 (220 + 222), so two buses leave Kostelec at 17:42, one to Choceň. The 18:42 arrives at Lhoty at 19:04, 14 minutes after 227.

- Real, odd trip numbers: 12:42 náměstí → železniční stanice; 13:42 náměstí → železniční stanice; 14:07 náměstí → Kozodry; 14:42 náměstí → železniční stanice; 15:42 náměstí → železniční stanice; 16:42 náměstí → železniční stanice; 17:42 náměstí → náves; 18:42 náměstí → náves.
- Real, even: 12:33 železniční stanice → náměstí; 13:33 železniční stanice → náměstí; 14:33 železniční stanice → náměstí; 15:33 železniční stanice → náměstí; 16:33 železniční stanice → náměstí; 18:33 železniční stanice → náměstí.
- **220 + 222**, every 480, 1 bus: as 220 nemocnice → náměstí 14:25 (34 min, typed 324); as 220 náměstí → nemocnice 15:00 (38 min, typed 359); as 220 nemocnice → náměstí empty, no stops on the way (26 min); as 222 náměstí → náves 17:42 (22 min, typed 41); as 222 náves → náměstí 18:06 (19 min, typed 65); as 220 náměstí → nemocnice empty, no stops on the way (26 min).
- **222**, every 60, 2 buses: náměstí → železniční stanice 12:42 13:42 14:42 15:42 16:42 17:42 18:42 19:42 (47 min, typed 41); železniční stanice → náměstí 12:33 13:33 14:33 15:33 16:33 17:33 18:33 19:33 (45 min, typed 32).
- Of the real trips leaving 12:00–20:00, 13 are within 10 minutes of a slot, further: 14:07 náměstí → Kozodry (25 min).
- Buses 2 → 2.

### 223

Two morning rounds, no bus after noon; it was left out, now it serves Zdelov, Borohrádek, škola and Čermná (rulings, point 1). Typed at the real minutes eight hours on: 5:15, 7:22 and 5:47; the 7:48 from Borohrádek, škola passes at 7:59, as the bus here turns at Velká Čermná. The third round has no real bus of 223: it meets the 211 that really goes on to Čermná (17:37 from Týniště, 18:00 at Borohrádek) and leaves four minutes later. 1 bus.

- Real, odd trip numbers: none.
- Real, even: none.
- **223**, every 480, 1 bus: náměstí → obecní úřad 17:46 13:15 15:22 (28 min, typed 45 254 381); obecní úřad → náměstí 18:16 13:47 15:52 (33 min, typed 75 286 411).
- Of the real trips leaving 12:00–20:00, 0 are within 10 minutes of a slot.
- Buses 0 → 1.

### 225

Častolovice – Rychnov 6 up, 7 down, Rychnov – Deštné 5 up, 5 down at Uhřínov (the 11:52 passes at 12:03). Every 120 types 4 / 4: thin both ways, so a line of its own for the real buses between, every 480, 1 bus: Rychnov 14:18 (the 13:48 from Častolovice), Deštné 11:52 and 17:54, and an 18:50 up that brings the bus. The 13:52 does not fit on that bus (it meets the 14:18) and is an hour from a slot: named under To check. To Deštné every 120 on the exact minutes (14:48, 16:48, 18:48; 14:54, 16:54), 2 buses; the hours between Častolovice and Rychnov are on 204 + 225; the shift bus to Škoda Auto is exact.

- Real, odd trip numbers: 12:38 nemocnice → železniční stanice; 13:38 nemocnice → železniční stanice; 13:52 Zákoutí hotel Orlice → železniční stanice; 14:25 Škoda Auto → železniční stanice; 14:54 Zákoutí hotel Orlice → železniční stanice; 16:43 střed → železniční stanice; 16:54 Zákoutí hotel Orlice → železniční stanice; 17:54 Zákoutí hotel Orlice → železniční stanice; 18:35 nemocnice → náměstí.
- Real, even: 12:45 železniční stanice → Škoda Auto; 13:17 železniční stanice → Zákoutí hotel Orlice; 13:48 železniční stanice → Národní dům; 14:48 železniční stanice → Zákoutí hotel Orlice; 15:48 železniční stanice → železniční stanice; 16:48 železniční stanice → Zákoutí hotel Orlice; 18:48 železniční stanice → Zákoutí hotel Orlice.
- **204 + 225**, every 120, 2 buses: as 204 Lomy → střed 12:05 14:05 16:05 18:05 (34 min, typed 64); as 225 střed → železniční stanice 12:43 14:43 16:43 18:43 (30 min, typed 103); as 225 železniční stanice → železniční stanice 13:48 15:48 17:48 19:48 (28 min, typed 47); as 204 železniční stanice → Lomy 13:07 15:07 17:07 19:07 (38 min, typed 6).
- **225**, every 120, 2 buses: železniční stanice → Zákoutí hotel Orlice 12:48 14:48 16:48 18:48 (95 min, typed 107); Zákoutí hotel Orlice → železniční stanice 12:54 14:54 16:54 18:54 (79 min, typed 113).
- **225 Škoda**, every 480, 1 bus: železniční stanice → Škoda Auto 12:45 (45 min, typed 224); Škoda Auto → železniční stanice 14:25 (48 min, typed 324).
- **225 Deštné**, every 480, 1 bus: železniční stanice → Zákoutí hotel Orlice 18:50 14:18 (49 min, typed 109 317); Zákoutí hotel Orlice → železniční stanice 17:54 19:52 (46 min, typed 53 171).
- Of the real trips leaving 12:00–20:00, 16 are within 10 minutes of a slot.
- Buses 2 → 4.

### 227

4 out, 3 back, exact with one bus: 12:02, 14:00, 15:23, 18:17 and 12:40, 14:40, 15:58; the 18:52 brings the last bus back. Every 120 left the 15:23 round off.

- Real, odd trip numbers: 12:02 náměstí → náves; 14:00 náměstí → náves; 15:23 náměstí → náves; 18:17 náměstí → Přestavlky.
- Real, even: 12:40 náves → náměstí; 14:40 náves → náměstí; 15:58 náves → náměstí.
- **227**, every 480, 1 bus: náměstí → náves 18:17 12:02 14:00 15:23 (33 min, typed 76 181 299 382); náves → náměstí 18:52 12:40 14:40 15:58 (31 min, typed 111 219 339 417).
- Of the real trips leaving 12:00–20:00, 7 are within 10 minutes of a slot.
- Buses 1 → 1.

### 240

Bartošovice 4 out, 3 back, Orlické Záhoří 2 / 2, Deštné 1 / 2, Říčky 3 / 3 (no other line runs to Říčky). Through line exact: Rokytnice 15:15, 17:05 and 19:05, Deštné 12:45, 15:45 and 17:38, 2 buses (the 15:15 and the 15:45 are on the road at the same time). The 19:05 and the 17:38 are the real 11:05 and 9:38 eight hours on: with them every through trip of the day has its minute. The 17:05 really ends at Orlické Záhoří. Říčky and Bartošovice in turn on the real minutes with one bus, four rounds each; the bus has to take them in turn, so a round 12:15 to Říčky without a real bus is typed as well. The 19:05 goes on from Říčky to Bartošovice (19:36); here it is there at 19:53.

- Real, odd trip numbers: 13:05 železniční stanice → obecní úřad; 14:25 železniční stanice → obecní úřad; 15:15 železniční stanice → Národní dům; 17:05 železniční stanice → kostel; 17:10 železniční stanice → obecní úřad; 19:05 železniční stanice → obecní úřad.
- Real, even: 12:45 Národní dům → železniční stanice; 14:40 obecní úřad → železniční stanice; 15:38 obecní úřad → železniční stanice; 15:45 Národní dům → železniční stanice; 17:25 obecní úřad → železniční stanice.
- **240**, every 480, 2 buses: železniční stanice → Národní dům 17:05 19:05 15:15 (72 min, typed 4 124 374); Národní dům → železniční stanice 17:38 12:45 15:45 (70 min, typed 37 224 404).
- **240 Říčky**, every 480, 1 bus: železniční stanice → obecní úřad 17:10 19:05 12:15 14:25 (14 min, typed 9 124 194 324); obecní úřad → železniční stanice 17:25 19:20 12:31 14:40 (15 min, typed 24 139 210 339); železniční stanice → obecní úřad 18:25 19:37 13:05 15:20 (16 min, typed 84 156 244 379); obecní úřad → železniční stanice 18:43 19:55 13:23 15:38 (17 min, typed 102 174 262 397).
- Of the real trips leaving 12:00–20:00, 11 are within 10 minutes of a slot.
- Buses 1 → 3.

### 260

4 from Rychnov exactly every 120, 3 to Rychnov. Dobruška – Dobré 7 / 8 with the short trips. The 13:30, 14:03, 14:50, 15:12, 15:45, 16:10 and 17:45 are typed at their minutes, every 480, by one bus that runs in turn to Rovné and by Podbřezí to Dobré; the hamlets of Podbřezí have no other line (the real bus out by Podbřezí is the 15:12, 22 minutes later). Two lines, Rovné every 480 and Podbřezí every 240, would need 2 buses. 260 and 225 pass Skuhrov together towards Rychnov (:16 to :19 in odd hours), as the real 17:07 and 17:11 do; with 204 + 225 the mean wait there is 30 minutes, really 48, so nothing was moved.

- Real, odd trip numbers: 12:10 autobusová stanice → autobusová stanice; 12:15 železniční stanice → autobusová stanice; 14:03 klubovna → autobusová stanice; 14:04 nákupní středisko → Brocná; 14:15 železniční stanice → autobusová stanice; 15:12 autobusová stanice → autobusová stanice; 16:10 klubovna → autobusová stanice; 16:15 železniční stanice → autobusová stanice; 18:15 železniční stanice → autobusová stanice.
- Real, even: 12:35 autobusová stanice → železniční stanice; 13:30 autobusová stanice → klubovna; 14:13 Brocná → náměstí; 14:50 autobusová stanice → autobusová stanice; 15:12 autobusová stanice → železniční stanice; 15:45 autobusová stanice → klubovna; 16:40 autobusová stanice → železniční stanice; 17:45 autobusová stanice → autobusová stanice.
- **204 + 260**, every 480, 1 bus: as 260 náměstí → náměstí 13:51 (31 min, typed 290); as 204 náměstí → Lomy 14:32 (25 min, typed 331); as 204 Lomy → náměstí 14:57 (23 min, typed 356).
- **260**, every 120, 2 buses: železniční stanice → autobusová stanice 12:15 14:15 16:15 18:15 (63 min, typed 74); autobusová stanice → železniční stanice 12:40 14:40 16:40 18:40 (65 min, typed 99).
- **260 Rovné**, every 480, 1 bus: autobusová stanice → klubovna 17:45 13:30 15:45 (23 min, typed 44 269 404); klubovna → autobusová stanice 16:10 18:10 14:03 (23 min, typed 69 302 429); autobusová stanice → autobusová stanice 16:35 19:45 14:50 (20 min, typed 164 349 454); autobusová stanice → autobusová stanice 16:57 12:10 15:12 (23 min, typed 189 371 476).
- Of the real trips leaving 12:00–20:00, 16 are within 10 minutes of a slot, further: 15:12 autobusová stanice → železniční stanice (22 min).
- Buses 2 → 3.

### 261

Every 120 by Škoda Auto both ways: the shift trips 13:01 (Škoda Auto 13:29) and 14:10 (14:21) are exact, 49 + 40 minutes, one bus. The straight 16:25 moves 15 minutes. The shift link Škoda Auto 13:34 – Voděrady – 13:55 has a free bus after 14:15: it also runs the last round, Rychnov 18:25 – Opočno – 19:06 – Voděrady, exactly. The round Solnice 15:36 – Opočno – 16:01 – Rychnov by Zádolí is on the bus of 219. The Trnov bus stands at Dobruška from 14:17: it also runs the 7:10 of 266 (15:10 in the afternoon), the only bus to Nedvězí, and comes back empty.

- Real, odd trip numbers: 12:13 železniční stanice → náměstí; 13:34 Škoda Auto → náves; 13:55 náves → autobusová stanice; 14:10 železniční stanice → náměstí; 15:36 náměstí → náměstí; 16:25 železniční stanice → náměstí; 18:25 železniční stanice → náměstí.
- Real, even: 13:01 náměstí → železniční stanice; 13:34 autobusová stanice → náves; 13:55 náves → Škoda Auto; 15:06 náměstí → železniční stanice; 16:01 náměstí → železniční stanice; 17:01 náměstí → železniční stanice; 19:06 náměstí → náves.
- **219 + 261**, every 480, 1 bus: as 219 železniční stanice → zámek 13:00 (30 min, typed 239); as 219 zámek → železniční stanice 14:21 (26 min, typed 320); as 261 železniční stanice → náměstí 15:25 (33 min, typed 384); as 261 náměstí → železniční stanice 16:01 (39 min, typed 420).
- **261**, every 120, 1 bus: železniční stanice → náměstí 12:10 14:10 16:10 18:10 (49 min, typed 69); náměstí → železniční stanice 13:01 15:01 17:01 19:01 (40 min, typed 0).
- **261 Voděrady**, every 480, 1 bus: Škoda Auto → náves 13:34 (19 min, typed 273); náves → železniční stanice 13:55 (32 min, typed 294); železniční stanice → náměstí 18:25 (33 min, typed 84); náměstí → Škoda Auto 19:06 (36 min, typed 125).
- **261 Trnov + 266**, every 480, 1 bus: as 261 autobusová stanice → náves 13:34 (19 min, typed 273); as 261 náves → autobusová stanice 13:55 (22 min, typed 294); as 266 autobusová stanice → Zákoutí hotel Orlice 15:10 (55 min, typed 369); as 261 Zákoutí hotel Orlice → autobusová stanice empty, no stops on the way (37 min).
- Of the real trips leaving 12:00–20:00, 13 are within 10 minutes of a slot, further: 16:25 železniční stanice → náměstí (15 min).
- Buses 3 → 3.

### 263

4 / 4 on the two-hour pattern, every 120, 2 buses; both ends leave at the same minute, so one bus cannot do it. By Opočno, Podzámčí and the railway station, the road of the real trips to Česká Skalice (the 15:10 by Pohoří goes only to České Meziříčí). Kovárna, prodejna and the railway halt of Pohoří have no other typed bus, so the 15:10 is a line of its own, every 480, 1 bus; back at 15:34 by Pohoří and Pulice on the road of the real 6:32 from Česká Skalice, no real bus at that hour. That bus stands free from 15:55: it also runs the 12:37 of 338 from Nové Město to Hradec Králové (20:37 in the evening) and comes back empty. Sending the two-hour line by Pohoří cost no bus but took Opočno railway station and Podzámčí away from the buses to Česká Skalice: taken back. Shorts to Opočno folded: 111, 313, 264 and 110 share that road.

- Real, odd trip numbers: 12:35 autobusová stanice → náměstí; 13:20 autobusová stanice → železniční stanice; 14:00 autobusová stanice → náměstí; 14:35 autobusová stanice → náměstí; 15:10 autobusová stanice → autobusová stanice; 16:35 autobusová stanice → náměstí; 18:35 autobusová stanice → náměstí.
- Real, even: 12:37 náměstí → autobusová stanice; 13:35 železniční stanice → autobusová stanice; 14:41 náměstí → autobusová stanice; 16:37 náměstí → autobusová stanice; 18:37 náměstí → autobusová stanice.
- **263**, every 120, 2 buses: autobusová stanice → náměstí 12:35 14:35 16:35 18:35 (47 min, typed 94); náměstí → autobusová stanice 12:37 14:37 16:37 18:37 (48 min, typed 96).
- **263 Pohoří + 338**, every 480, 1 bus: as 263 autobusová stanice → autobusová stanice 15:10 (22 min, typed 369); as 263 autobusová stanice → autobusová stanice 15:34 (21 min, typed 393); as 338 Na Rychtě → Terminál HD 12:37 (73 min, typed 216); as 263 Terminál HD → autobusová stanice empty, no stops on the way (45 min).
- Of the real trips leaving 12:00–20:00, 9 are within 10 minutes of a slot, further: 13:20 autobusová stanice → železniční stanice (45 min); 13:35 železniční stanice → autobusová stanice (24 min); 14:00 autobusová stanice → náměstí (35 min).
- Buses 2 → 3.

### 265

6 / 6 on two roads at Voděrady. As the real buses run: out straight, back round Ježkovice, and the other way round, each every 120 with one bus. Both run to and from Dobruška. Line 265: :43 out (real 15:43), Dobruška :32 back (real 12:28 and 14:28), on the road of the 12:28 by Černíkovice, zámek, which had no other bus from Dobruška and Opočno, 47 + 2 + 65 + 6 = 120 minutes, at Opočno 4 to 6 minutes after the real buses. Line 265 Ježkovice: :31 out on the road of the 12:24, Dobruška :39 back (Opočno :46, real 13:45 and 15:40), 66 + 2 + 49 + 3 = 120 minutes. Dobruška has a bus of 265 every hour, no bus more.

- Real, odd trip numbers: 12:28 autobusová stanice → železniční stanice; 13:45 náměstí → železniční stanice; 14:28 autobusová stanice → železniční stanice; 15:40 náměstí → železniční stanice; 16:35 náměstí → železniční stanice; 18:35 náměstí → náves.
- Real, even: 12:24 železniční stanice → autobusová stanice; 13:36 železniční stanice → náměstí; 14:31 železniční stanice → náměstí; 15:43 železniční stanice → autobusová stanice; 16:35 železniční stanice → náměstí; 17:48 železniční stanice → náves.
- **265**, every 120, 1 bus: železniční stanice → autobusová stanice 13:43 15:43 17:43 19:43 (47 min, typed 42); autobusová stanice → železniční stanice 12:32 14:32 16:32 18:32 (65 min, typed 91).
- **265 Ježkovice**, every 120, 1 bus: železniční stanice → autobusová stanice 12:31 14:31 16:31 18:31 (66 min, typed 90); autobusová stanice → železniční stanice 13:39 15:39 17:39 19:39 (49 min, typed 38).
- Of the real trips leaving 12:00–20:00, 12 are within 10 minutes of a slot.
- Buses 4 → 2.

### 270

2 / 2, four rows of one trip each, so that the 12:18 has its road by Očelice and the 14:38 its road by Přepychy, 1 bus. From Dobruška, as the 12:18 runs, so that Pohoří keeps two buses; the 14:19 passes Opočno at the real 14:38. Back on the road of the 6:54 to Dobruška.

- Real, odd trip numbers: 12:18 autobusová stanice → hostinec; 14:38 náměstí → hostinec.
- Real, even: 13:04 hostinec → náměstí; 15:14 hostinec → náměstí.
- **270**, every 480, 1 bus: autobusová stanice → hostinec 12:18 (40 min, typed 197); hostinec → autobusová stanice 13:04 (36 min, typed 243); autobusová stanice → hostinec 14:19 (40 min, typed 318); hostinec → autobusová stanice 15:14 (36 min, typed 373).
- Of the real trips leaving 12:00–20:00, 4 are within 10 minutes of a slot.
- Buses 1 → 1.

### 331

6 / 5 (7 from Dobřany). Every 60 on the real :39, all by Dobřany, 2 buses with a turn of 3 minutes at Deštné and 14 at Nové Město. Every 80 needs 2 buses as well.

- Real, odd trip numbers: 12:55 Dobřany → Zákoutí hotel Orlice; 13:39 železniční stanice → Zákoutí hotel Orlice; 14:33 Náchodská → Zákoutí hotel Orlice; 15:39 železniční stanice → Zákoutí hotel Orlice; 16:39 železniční stanice → Zákoutí hotel Orlice; 17:39 železniční stanice → Zákoutí hotel Orlice; 19:39 železniční stanice → Zákoutí hotel Orlice.
- Real, even: 12:27 Zákoutí hotel Orlice → železniční stanice; 14:27 Zákoutí hotel Orlice → železniční stanice; 15:35 Zákoutí hotel Orlice → železniční stanice; 17:30 Zákoutí hotel Orlice → železniční stanice; 19:35 Zákoutí hotel Orlice → železniční stanice.
- **331**, every 60, 2 buses: železniční stanice → Zákoutí hotel Orlice 12:39 13:39 14:39 15:39 16:39 17:39 18:39 19:39 (51 min, typed 38); Zákoutí hotel Orlice → železniční stanice 12:33 13:33 14:33 15:33 16:33 17:33 18:33 19:33 (52 min, typed 32).
- Of the real trips leaving 12:00–20:00, 11 are within 10 minutes of a slot, further: 12:55 Dobřany → Zákoutí hotel Orlice (16 min).
- Buses 2 → 2.

### 931

Licence 661931 (Transdev). 12:25, 16:22 and 14:22, 18:22 are exactly every 240, one bus; the round 14:00 – Ústí – 15:27 exact. The slot is 12:22 for the real 12:25. 700931 (BusLine) is on Orlickoústecko.

- Real, odd trip numbers: 12:25 nemocnice → Terminál Jana Pernera; 14:00 nemocnice → autobusové nádraží; 16:22 nemocnice → Terminál Jana Pernera.
- Real, even: 14:22 Terminál Jana Pernera → nemocnice; 15:27 autobusové nádraží → nemocnice; 18:22 Terminál Jana Pernera → železniční stanice.
- **931**, every 240, 1 bus: nemocnice → Terminál Jana Pernera 12:22 16:22 (76 min, typed 201); Terminál Jana Pernera → nemocnice 14:22 18:22 (81 min, typed 81).
- **931 Ústí**, every 480, 1 bus: nemocnice → autobusové nádraží 14:00 (51 min, typed 299); autobusové nádraží → nemocnice 15:27 (48 min, typed 386).
- Of the real trips leaving 12:00–20:00, 6 are within 10 minutes of a slot.
- Buses 1 → 2.

### 981

Rybná 4 / 4: every 120 on the exact :00 and :35, and the round Žamberk 13:27 – Slatina – Vamberk 14:03/14:05 – Pekelec – Žamberk 14:33 in between with the same bus, as the real bus runs from 13:00 to 15:00: 25 + 2 + 36 + 2 + 28 + 2 + 24 + 1 = 120 minutes. No bus more; the round really runs once, in the game in every two hours. Dvorek and u Opletalů get their bus with it.

- Real, odd trip numbers: 13:00 železniční stanice → autobusové nádraží; 14:05 náměstí → autobusové nádraží; 15:00 železniční stanice → autobusové nádraží; 17:00 železniční stanice → autobusové nádraží.
- Real, even: 12:35 autobusové nádraží → železniční stanice; 13:27 autobusové nádraží → náměstí; 14:35 autobusové nádraží → železniční stanice; 16:35 autobusové nádraží → železniční stanice.
- **981**, every 120, 1 bus: železniční stanice → autobusové nádraží 13:00 15:00 17:00 19:00 (25 min, typed 119); autobusové nádraží → náměstí 13:27 15:27 17:27 19:27 (36 min, typed 26); náměstí → autobusové nádraží 12:05 14:05 16:05 18:05 (28 min, typed 64); autobusové nádraží → železniční stanice 12:35 14:35 16:35 18:35 (24 min, typed 94).
- Of the real trips leaving 12:00–20:00, 8 are within 10 minutes of a slot.
- Buses 1 → 1.

### 111

5 and 7 trips (6 from České Meziříčí on). Every 80 would be 6 for 7. Every 60 keeps every real minute: 3 buses, one fewer than the real hours exactly. The run-on 263 → 111 (15:32/15:34) is one link and would be a new every-480 line beside two interval lines with a bus of its own: dropped; the 15:10 of 263 by Pohoří is typed as far as České Meziříčí (line 263 Pohoří), where it arrives at 15:32; 111 leaves at 15:34 in reality.

- Real, odd trip numbers: 12:23 autobusová stanice → Terminál HD; 13:23 autobusová stanice → Terminál HD; 14:23 autobusová stanice → Terminál HD; 15:34 autobusová stanice → Terminál HD; 16:23 autobusová stanice → Terminál HD; 18:23 autobusová stanice → Terminál HD.
- Real, even: 12:30 Terminál HD → autobusová stanice; 13:30 Terminál HD → autobusová stanice; 14:30 Terminál HD → autobusová stanice; 15:30 Terminál HD → autobusová stanice; 16:30 Terminál HD → autobusová stanice; 17:35 Terminál HD → autobusová stanice; 18:35 Terminál HD → autobusová stanice.
- **111**, every 60, 3 buses: autobusová stanice → Terminál HD 12:23 13:23 14:23 15:23 16:23 17:23 18:23 19:23 (60 min, typed 22); Terminál HD → autobusová stanice 12:30 13:30 14:30 15:30 16:30 17:30 18:30 19:30 (67 min, typed 29).
- Of the real trips leaving 12:00–20:00, 13 are within 10 minutes of a slot.
- Buses 4 → 3.

### 262

6 / 6. Every 80 also needs 2 buses, every 60 keeps the real minute :42 at Dobruška. Out by the road of the 17:42, back by the road of the 12:31 (Sněžné, Horalka): the way back leaves at :31 instead of :39 and is on the real minutes from Nový Hrádek (:51) to Dobruška (:18). Horalka gets a bus both ways, no bus more.

- Real, odd trip numbers: 13:42 autobusová stanice → náměstí; 14:42 autobusová stanice → náměstí; 15:42 autobusová stanice → náměstí; 16:42 autobusová stanice → náměstí; 17:42 autobusová stanice → náměstí; 19:42 autobusová stanice → náměstí.
- Real, even: 12:31 náměstí → autobusová stanice; 14:30 náměstí → autobusová stanice; 15:26 náměstí → autobusová stanice; 15:39 náměstí → autobusová stanice; 17:39 náměstí → autobusová stanice; 19:39 náměstí → autobusová stanice.
- **262**, every 60, 2 buses: autobusová stanice → náměstí 12:42 13:42 14:42 15:42 16:42 17:42 18:42 19:42 (46 min, typed 41); náměstí → autobusová stanice 12:31 13:31 14:31 15:31 16:31 17:31 18:31 19:31 (47 min, typed 30).
- Of the real trips leaving 12:00–20:00, 11 are within 10 minutes of a slot, further: 15:26 náměstí → autobusová stanice (26 min).
- Buses 2 → 2.

### 264

6 trips out of Hradec Králové, 3 back; Dobruška – Deštné 5 up, 4 down: an outstation line. Every 120 through to Deštné (the 12:47, 14:47, 16:50 and the 14:36 back run through). Blešno, Ledce and Očelice would lose 2 of 6 buses, so the real round 14:15 – 15:04 – 15:47 – 16:37 – 17:20 – 18:05 – 18:10 – 19:01 is typed beside it, one real bus, by Vysoký Újezd. The round Dobruška 14:47 – Deštné – 15:36 back was an hour from any slot at Kounov, Bačetín and Šediviny: a line of its own, every 480, 1 bus (264 Deštné). In four rows the same bus takes four real trips: Hradec Králové 13:47 (Dobruška 14:47) to Deštné, 15:36 to Dobruška, 16:47 up without a real bus, 17:36 back, on to Hradec Králové without a real bus: 13:47–15:25, 15:36–16:13, 16:47–17:25, 17:36–19:04. Down from Deštné :36 every hour from 14:36 to 18:36. Every real trip of 264 from 12:00 to 20:00 has a slot within 10 minutes.

- Real, odd trip numbers: 12:36 Zákoutí hotel Orlice → autobusová stanice; 14:15 autobusová stanice → Terminál HD; 14:36 Zákoutí hotel Orlice → Terminál HD; 15:36 Zákoutí hotel Orlice → autobusová stanice; 17:20 autobusová stanice → Terminál HD; 17:36 Zákoutí hotel Orlice → autobusová stanice.
- Real, even: 12:47 Terminál HD → Zákoutí hotel Orlice; 13:47 Terminál HD → autobusová stanice; 14:47 Terminál HD → Zákoutí hotel Orlice; 14:47 autobusová stanice → Zákoutí hotel Orlice; 15:47 Terminál HD → autobusová stanice; 16:50 Terminál HD → Zákoutí hotel Orlice; 18:10 Terminál HD → autobusová stanice; 19:47 autobusová stanice → Zákoutí hotel Orlice.
- **264**, every 120, 2 buses: Terminál HD → Zákoutí hotel Orlice 12:47 14:47 16:47 18:47 (98 min, typed 106); Zákoutí hotel Orlice → Terminál HD 12:36 14:36 16:36 18:36 (88 min, typed 95).
- **264 Dobruška**, every 480, 1 bus: Terminál HD → autobusová stanice 18:10 15:47 (51 min, typed 69 406); autobusová stanice → Terminál HD 17:20 14:15 (45 min, typed 19 314).
- **264 Deštné**, every 480, 1 bus: Terminál HD → Zákoutí hotel Orlice 13:47 (98 min, typed 286); Zákoutí hotel Orlice → autobusová stanice 15:36 (37 min, typed 395); autobusová stanice → Zákoutí hotel Orlice 16:47 (38 min, typed 466); Zákoutí hotel Orlice → Terminál HD 17:36 (88 min, typed 35).
- Of the real trips leaving 12:00–20:00, 14 are within 10 minutes of a slot.
- Buses 3 → 4.

### 266

One trip a day, 7:10; on the bus of 261 Trnov.

- Real, odd trip numbers: none.
- Real, even: none.
- **261 Trnov + 266**, every 480, 1 bus: as 261 autobusová stanice → náves 13:34 (19 min, typed 273); as 261 náves → autobusová stanice 13:55 (22 min, typed 294); as 266 autobusová stanice → Zákoutí hotel Orlice 15:10 (55 min, typed 369); as 261 Zákoutí hotel Orlice → autobusová stanice empty, no stops on the way (37 min).
- Of the real trips leaving 12:00–20:00, 0 are within 10 minutes of a slot.
- Buses 0 → on another card.

### 267

2 / 2, exact. Two marked run-ons with two different partners (333 in, 330 out); neither closes a round: dropped, see through-links.tsv.

- Real, odd trip numbers: 12:40 železniční stanice → autobusová stanice; 14:15 Slza → autobusová stanice.
- Real, even: 13:42 autobusová stanice → náměstí Republiky; 15:25 autobusová stanice → železniční stanice.
- **267**, every 480, 1 bus: autobusová stanice → železniční stanice 13:42 15:25 (21 min, typed 281 384); železniční stanice → autobusová stanice 12:40 14:17 (23 min, typed 219 316).
- Of the real trips leaving 12:00–20:00, 4 are within 10 minutes of a slot.
- Buses 1 → 1.

### 313

4 marked run-ons with 330 at Jaroměř (13:40 → 14:30, 14:50 → 15:25, 18:50 → 19:25, and Zvole 16:10 → 16:20), one more pair in the morning each way. 313 is the longer part (29 to 33 stops against 15 to 18), so the join is here; Náchodsko types the other six 330 trips (13:40, 14:02, 15:50, 16:10, 17:32, 17:55): compared trip by trip, none on both pages. One line every 120, 4 rows, 3 buses; apart 2 + 2. The peak round Jaroměř 14:24 – České Meziříčí – 15:32 is a line of its own; the same bus takes the 16:20 to Jasenná (on to České Meziříčí and back at 16:52), no bus more. The 13:45 from Na Obci ends at Jasenná, where the 14:45 of 316 starts (probably the same bus; not marked): the 14:15 of 316 on Náchodsko runs that road, so it gets no slot. `JOIN_313_330 = False` in set_lines.py takes the join out again.

- Real, odd trip numbers: 13:40 autobusová stanice → Terminál HD; 14:56 autobusová stanice → Husova; 15:40 autobusová stanice → pod náměstím; 17:40 autobusová stanice → pod náměstím; 19:40 autobusová stanice → pod náměstím.
- Real, even: 13:26 Husova → autobusová stanice; 13:45 Na Obci → točna; 14:24 pod náměstím → autobusová stanice; 15:25 pod náměstím → autobusová stanice; 16:20 pod náměstím → točna; 17:25 pod náměstím → autobusová stanice; 19:25 pod náměstím → autobusová stanice.
- **313 + 330**, every 120, 3 buses: as 313 autobusová stanice → Terminál HD 13:40 15:40 17:40 19:40 (49 min, typed 39); as 330 Terminál HD → náměstí Republiky 12:30 14:30 16:30 18:30 (40 min, typed 90); as 330 náměstí Republiky → pod náměstím 12:50 14:50 16:50 18:50 (33 min, typed 109); as 313 pod náměstím → autobusová stanice 13:25 15:25 17:25 19:25 (55 min, typed 25).
- **313 České Meziříčí**, every 480, 1 bus: pod náměstím → autobusová stanice 16:20 14:24 (30 min, typed 323 439); autobusová stanice → Husova 16:52 14:56 (36 min, typed 355 471).
- Of the real trips leaving 12:00–20:00, 11 are within 10 minutes of a slot, further: 13:45 Na Obci → točna (20 min).
- Buses 2 → 4.

### 338

Two trips a day, both one way. The 12:37 was the only bus from Městec, Skršice and Slavětín to Hradec Králové: typed on the free bus of 263 Pohoří, no bus more. The 4:55 from České Meziříčí to Nové Město is left off.

- Real, odd trip numbers: 12:37 Na Rychtě → Terminál HD.
- Real, even: none.
- **263 Pohoří + 338**, every 480, 1 bus: as 263 autobusová stanice → autobusová stanice 15:10 (22 min, typed 369); as 263 autobusová stanice → autobusová stanice 15:34 (21 min, typed 393); as 338 Na Rychtě → Terminál HD 12:37 (73 min, typed 216); as 263 Terminál HD → autobusová stanice empty, no stops on the way (45 min).
- Of the real trips leaving 12:00–20:00, 1 are within 10 minutes of a slot.
- Buses 0 → on another card.

### MHD Kostelec nad Orlicí

Timetable from 1 January 2027. 3 out to Kozodry, 2 back, 2 rounds of the town, all one bus: exact every 480. The way back goes round the town as the 12:45 and at its end by Technické služby as the 14:36, 43 minutes, so the 12:45 leaves at 12:44 and the 13:27 at 13:28.

- Real, odd trip numbers: 12:45 Kozodry → náměstí; 13:50 Kozodry → náměstí; 14:36 náměstí → náměstí.
- Real, even: 12:27 náměstí → Kozodry; 13:27 náměstí → Kozodry; 15:00 náměstí → Kozodry.
- **MHD Kostelec nad Orlicí**, every 480, 1 bus: náměstí → Kozodry 12:27 13:28 15:00 (15 min, typed 206 267 359); Kozodry → náměstí 12:44 13:50 15:17 (43 min, typed 223 289 376).
- Of the real trips leaving 12:00–20:00, 5 are within 10 minutes of a slot, further: 14:36 náměstí → náměstí (30 min).
- Buses 1 → 1.

### MHD Týniště nad Orlicí 271

One real bus runs 271 and 273 in turn. Joined it needs one bus, apart 2, and it fits in 4 rows: joined, everyone gets off at náměstí. Every 480 on the real minutes: 273 at 13:00, 14:20 and 15:15, 271 at 13:35 and 15:40; the 14:44 to Rašovice has no real bus. Every 120 had moved the 14:20 and the 14:33 of Petrovice by 40 minutes. Back from Rašovice straight as the 13:53; from Křivice one rides round by Rašovice and is at náměstí at 16:10 (really 16:03). Posádková správa was on no line (one round, Monday to Thursday), so a second bus runs 271 on three rows: the loop round Lípa 14:05 and the 14:42 to Posádková správa with the 15:06 back.

- Real, odd trip numbers: 13:53 škola → náměstí; 14:05 náměstí → náměstí; 15:06 Posádková správa → náměstí; 15:52 hostinec → náměstí.
- Real, even: 13:35 náměstí → škola; 14:42 náměstí → Posádková správa; 15:40 náměstí → hostinec.
- **MHD Týniště 271 + 273**, every 480, 1 bus: as 665273 náměstí → autoservis 13:00 14:20 15:15 (12 min, typed 239 319 374); as 665273 autoservis → náměstí 13:13 14:33 15:28 (9 min, typed 252 332 387); as 665271 náměstí → škola 13:35 14:44 15:40 (17 min, typed 274 343 399); as 665271 škola → náměstí 13:53 15:02 15:58 (12 min, typed 292 361 417).
- **MHD Týniště 271**, every 480, 1 bus: náměstí → náměstí 14:05 (15 min, typed 304); náměstí → Posádková správa 14:42 (11 min, typed 341); Posádková správa → náměstí 15:06 (9 min, typed 365).
- Of the real trips leaving 12:00–20:00, 6 are within 10 minutes of a slot, further: 15:52 hostinec → náměstí (17 min).
- Buses 1 → 2.

### MHD Týniště nad Orlicí 273

On the card of 271.

- Real, odd trip numbers: 13:00 náměstí → autoservis; 14:20 náměstí → autoservis; 15:15 náměstí → autoservis.
- Real, even: 13:13 autoservis → náměstí; 14:33 autoservis → náměstí; 15:28 autoservis → náměstí.
- **MHD Týniště 271 + 273**, every 480, 1 bus: as 665273 náměstí → autoservis 13:00 14:20 15:15 (12 min, typed 239 319 374); as 665273 autoservis → náměstí 13:13 14:33 15:28 (9 min, typed 252 332 387); as 665271 náměstí → škola 13:35 14:44 15:40 (17 min, typed 274 343 399); as 665271 škola → náměstí 13:53 15:02 15:58 (12 min, typed 292 361 417).
- Of the real trips leaving 12:00–20:00, 6 are within 10 minutes of a slot.
- Buses 0 → on another card.

### MHD Týniště nad Orlicí 275

Two morning rounds; the 9:51 is on the bus of 210 Škoda.

- Real, odd trip numbers: none.
- Real, even: none.
- **210 Škoda + 275**, every 480, 1 bus: as 210 železniční stanice → Škoda Auto 12:51 (39 min, typed 230); as 210 Škoda Auto → železniční stanice 14:25 (51 min, typed 324); as 665275 železniční stanice → železniční stanice 17:49 (26 min, typed 48).
- Of the real trips leaving 12:00–20:00, 0 are within 10 minutes of a slot.
- Buses 0 → on another card.

### MHD Rychnov nad Kněžnou 665281

6 / 6. Every 60 at :27 and :56, one bus turning in 0 and 1 minute as the real one does. The round by the works dolní závod (13:17, 14:05) exact on a line of its own, 1 bus. The whole line every 80 by dolní závod would need one bus for both, but move the other trips by up to 30 minutes. The 14:05 runs on from the railway station to the hospital (5 minutes, the road of the 7:57), where the same bus starts the 11:45 of 665285 (19:45 in the evening), so that all rows end where the next one starts: 11:45–12:23, 13:17–13:47, 14:05–14:42.

- Real, odd trip numbers: 12:22 nemocnice → točna; 13:17 železniční stanice → točna; 14:27 železniční stanice → točna; 15:27 železniční stanice → točna; 16:27 železniční stanice → točna; 17:27 železniční stanice → točna.
- Real, even: 12:56 točna → železniční stanice; 14:05 točna → železniční stanice; 14:56 točna → železniční stanice; 15:56 točna → železniční stanice; 16:55 točna → sokolovna; 17:56 točna → železniční stanice.
- **MHD Rychnov 665281**, every 60, 1 bus: železniční stanice → točna 12:27 13:27 14:27 15:27 16:27 17:27 18:27 19:27 (28 min, typed 26); točna → železniční stanice 12:56 13:56 14:56 15:56 16:56 17:56 18:56 19:56 (31 min, typed 55).
- **MHD Rychnov dolní závod + 665285**, every 480, 1 bus: as 665281 železniční stanice → točna 13:17 (30 min, typed 256); as 665281 točna → nemocnice 14:05 (37 min, typed 304); as 665285 nemocnice → železniční stanice 19:45 (38 min, typed 164).
- Of the real trips leaving 12:00–20:00, 12 are within 10 minutes of a slot.
- Buses 1 → 2.

### MHD Rychnov nad Kněžnou 665282

7 / 6 with the 219 trips. Every 60, one bus.

- Real, odd trip numbers: 12:28 železniční stanice → horní; 13:28 železniční stanice → sídliště Nad Habrovou; 14:38 železniční stanice → horní; 15:28 železniční stanice → horní; 17:28 železniční stanice → horní; 18:40 železniční stanice → odbočka Prorubky.
- Real, even: 12:52 horní → železniční stanice; 13:44 sídliště Nad Habrovou → železniční stanice; 15:02 horní → železniční stanice; 15:55 horní → železniční stanice; 18:53 odbočka Prorubky → železniční stanice.
- **MHD Rychnov 665282**, every 60, 1 bus: as 665282/219 železniční stanice → horní 12:28 13:28 14:28 15:28 16:28 17:28 18:28 19:28 (18 min, typed 27); as 665282/219 horní → železniční stanice 12:55 13:55 14:55 15:55 16:55 17:55 18:55 19:55 (21 min, typed 54).
- Of the real trips leaving 12:00–20:00, 9 are within 10 minutes of a slot, further: 13:44 sídliště Nad Habrovou → železniční stanice (24 min); 18:40 železniční stanice → odbočka Prorubky (12 min).
- Buses 1 → 1.

### MHD Rychnov nad Kněžnou 665283

4 loops, exact: 12:24, 14:05, 14:50 and 15:35, one bus (every 120 also needed one). The first goes on to Litohrady: 12:55 and 13:08 are on the bus of 207 Libel.

- Real, odd trip numbers: 12:24 nemocnice → Litohrady; 14:05 nemocnice → nemocnice; 14:50 nemocnice → nemocnice; 15:35 nemocnice → nemocnice.
- Real, even: 13:08 Litohrady → Staré náměstí.
- **207 Libel + 665283**, every 480, 1 bus: as 207 železniční stanice → střed 14:10 (52 min, typed 309); as 207 železniční stanice → střed 19:05 (52 min, typed 124); as 665283 nemocnice → Litohrady 12:55 (12 min, typed 234); as 665283 Litohrady → nemocnice 13:08 (8 min, typed 247).
- **MHD Rychnov 665283**, every 480, 1 bus: nemocnice → nemocnice 12:24 14:05 14:50 15:35 (30 min, typed 203 304 349 394).
- Of the real trips leaving 12:00–20:00, 5 are within 10 minutes of a slot.
- Buses 1 → 1.

### MHD Rychnov nad Kněžnou 665285

One trip a day, 11:45, at Jahodov 12:05. 205 runs to Jahodov but comes back by Jaroslav, so this is the only bus from Jahodov to Rychnov. On the bus of MHD Rychnov dolní závod, no bus more. The round takes 33 minutes to the hospital and 5 on to the railway station.

- Real, odd trip numbers: none.
- Real, even: none.
- **MHD Rychnov dolní závod + 665285**, every 480, 1 bus: as 665281 železniční stanice → točna 13:17 (30 min, typed 256); as 665281 točna → nemocnice 14:05 (37 min, typed 304); as 665285 nemocnice → železniční stanice 19:45 (38 min, typed 164).
- Of the real trips leaving 12:00–20:00, 0 are within 10 minutes of a slot.
- Buses 0 → on another card.

## Stops left off


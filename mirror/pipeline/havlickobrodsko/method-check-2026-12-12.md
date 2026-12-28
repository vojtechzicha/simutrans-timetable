# Method check, Havlíčkobrodsko, 12 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026, read as the trips that run on four or more of the workdays 14 – 18 Dec 2026 (one Tuesday-only trip of 162 at 11:00 gives way to the Mon/Wed/Thu/Fri one). Every licence of `scope.json` (58) was read from the version valid on the day; the trip counts equal `scope.json`. Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 58 lines: 47 cards with Simutrans lines, 10 on another line's card (170, 173, 174, 214, 228, 231, 244, 248, 605004, 605012), unmodelled 605022. 52 Simutrans lines, 73 buses.
- 153 timed legs: 139 pass Step 4 in the window on the sheet, 14 do not; each is explained under its line: 161 161 from Ždírec nad Doubravou, železniční stanice (FEWER), 169 169 from Chotěboř, železniční stanice (FEWER), 225 225 from Habry, autobusová stanice (EMPTY), 210 210 from Polná, autobusová stanice (EMPTY), 211 211 from Přibyslav, železniční stanice (EMPTY), 212 212 from Přibyslav, železniční stanice (EMPTY), 241 241 + 248 from Ledeč nad Sázavou, Husovo náměstí (EMPTY), 242 242 + 244 from Světlá nad Sázavou, Komenského (FEWER), 605001 1 + 12 from Havlíčkův Brod, Dopravní terminál (EMPTY), 605001 1 + 12 from Havlíčkův Brod, Perknov (EMPTY), 605005 5 from Havlíčkův Brod, Dopravní terminál (FEWER), 605005 5 from Havlíčkův Brod, Barum (FEWER), 605005 5 from Havlíčkův Brod, Dopravní terminál (FEWER), 605005 5 from Havlíčkův Brod, Futaba (FEWER).
- Coverage: 678 stops served 13:00-19:00, 672 on a line here, 2 on Chrudimsko lines (Hlinsko), the rest with a reason (`coverage_exceptions`): Vojnův Městec, křižovatka 0.8, Jihlava, BOSCH Pávov, Havlíčkův Brod, Zbožice, Havlíčkův Brod, Nový hřbitov.
- branch_check: SLOT-BRANCH 240, BRANCH 240 (240, explained there). path_check: 8 slots on another road (160, 165 + 174, 215 + 214, 221, 240, 241 + 248, 241 + 248, 231 + 230), each named on its card. passing_check: EACH WAY on 240, 160; ONE WAY on 605012, 255, 605001, 246. Each is explained under its line.
- Real trips typed on two Simutrans lines: 0.
- Slots 13:00-19:00 with no real departure within 3 min: 136, listed per line below; most are the repeat of a pattern after the real buses stop or in an hour the real timetable skips, which the cards name.
- The longest stop list has 132 entries (241 + 248; the limit is 255).
- No owner checks: every choice below is settled by a rule. Approximate rows (a slot more than 3 minutes from its real bus inside the window, or an hour the real timetable skips): 166, 215 + 214, 222, 225, 232, 240 Ledeč, 255, 210 / 211 / 212 (one late hour), 1 + 12.
- Built in the game: the save export in the working folder (2 Dec 2026) holds rail lines only, so the bus lines of this sheet could not be checked against the save; no bus card of Havlíčkobrodsko existed before.
- Read in each line's own model hour (no hand window), 20 legs fail; listed, each explained under its line:
  - 169 169, from Chotěboř, železniční stanice: window 13:20-15:20, slots 13:35 14:35, real 13:20 13:35 14:10 14:35
  - 171 173 + 171, from Golčův Jeníkov, náměstí TGM: window 15:30-17:30, slots 17:00(-), real none
  - 171 173 + 171, from Golčův Jeníkov, náměstí TGM: window 15:30-17:30, slots 17:27(-), real none
  - 225 225, from Habry, autobusová stanice: window 13:30-15:30, slots 14:11(-) 15:11, real 13:51 15:11
  - 226 228 + 226, from Habry, autobusová stanice: window 15:30-17:30, slots 17:00(-), real none
  - 226 228 + 226, from Vilémov, ZŠ: window 15:30-17:30, slots 16:39(-), real none
  - 191 191 + 193 Lípa, from Boňkov: window 15:30-17:30, slots 17:06(-), real none
  - 210 210, from Polná, autobusová stanice: window 15:30-17:30, slots 16:16 17:16(-), real 16:16
  - 211 211, from Přibyslav, železniční stanice: window 15:30-17:30, slots 16:18 17:18(-), real 16:18
  - 212 212, from Přibyslav, železniční stanice: window 15:30-17:30, slots 15:52 16:52(-), real 15:52
  - 242 242 + 244, from Lučice, II: window 15:30-17:30, slots 16:42(-), real none
  - 242 242 + 244, from Okrouhlice, Olešnice: window 15:30-17:30, slots 17:02(-), real none
  - 251 251, from Humpolec, autobusové nádraží: window 15:30-17:30, slots 16:29(-), real 16:13
  - 251 251, from Herálec, Mikulášov: window 15:30-17:30, slots 17:09(-), real none
  - 605001 1 + 12, from Havlíčkův Brod, Dopravní terminál: window 15:30-17:30, slots 16:12(-) 17:12(-), real 16:32
  - 605001 1 + 12, from Havlíčkův Brod, Perknov: window 15:30-17:30, slots 16:15 17:15(-), real 16:15
  - 605001 1 + 12, from Havlíčkův Brod, Dopravní terminál: window 15:30-17:30, slots 15:32 16:32(-), real 15:32 16:12
  - 605003 3 + 4, from Havlíčkův Brod, Dopravní terminál: window 15:30-17:30, slots 16:57(-), real none
  - 605003 3 + 4, from Havlíčkův Brod, Vršovice: window 15:30-17:30, slots 17:13(-), real none
  - 605005 5, from Havlíčkův Brod, Dopravní terminál: window 13:50-15:50, slots 13:57, real 13:57 14:32 15:10

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 160 | 120 | 2 | 1 | 2.5 (from 13:00) | 62 |
| 161 | 360 | 1 | 1.33 | 2.5 (from 14:10) | 61 |
| 162 | 240 | 1 | 1 | 2 (from 13:00) | 49 |
| 162 Kladruby | 480 | 1 | 0.25 | 2 (from 13:00) | 52 |
| 163 | 240 | 1 | 1 | 1.5 (from 13:00) | 39 |
| 164 | 240 | 1 | 0.5 | 1 (from 13:50) | 47 |
| 165 | 120 | 1 | 1 | 2 (from 15:40) | 47 |
| 165 + 174 | 120 | 1 | 1 | 2 (from 15:40) | 47 |
| 166 | 120 | 1 | 1 | 2 (from 13:00) | 44 |
| 169 | 60 | 1 | 1 | 2.5 (from 13:00) | 43 |
| 220 + 170 | 60 | 3 | 4 | 2 (from 13:20) | 38 |
| 173 + 171 | 240 | 1 | 1.5 | 1.5 (from 14:10) | 32 |
| 172 | 60 | 1 | 2 | 2 (from 14:20) | 11 |
| 214 + 213 + 215 | 120 | 2 | 2 | 2 (from 13:40) | 39 |
| 215 + 214 | 120 | 1 | 1 | 1 (from 13:00) | 48 |
| 222 | 120 | 2 | 1 | 1.5 (from 13:30) | 52 |
| 223 | 60 | 2 | 2 | 2 (from 13:00) | 42 |
| 224 | 120 | 2 | 1 | 1.5 (from 13:50) | 53 |
| 225 | 60 | 2 | 2 | 3 (from 13:00) | 36 |
| 228 + 226 | 240 | 1 | 2 | 1 (from 13:00) | 21 |
| 227 | 240 | 1 | 1 | 2 (from 13:30) | 48 |
| 229 | 120 | 1 | 0.5 | 0.5 (from 13:00) | 18 |
| 757 | 240 | 1 | 1 | 2 (from 13:00) | 43 |
| 190 | 60 | 3 | 2 | 2.5 (from 13:00) | 64 |
| 191 + 193 Lípa | 120 | 2 | 2 | 1 (from 13:00) | 31 |
| 192 | 120 | 1 | 1 | 2 (from 14:10) | 42 |
| 193 | 120 | 1 | 1 | 3 (from 14:10) | 41 |
| 194 | 120 | 1 | 1 | 1 (from 13:00) | 45 |
| 210 | 60 | 2 | 2 | 2 (from 13:00) | 33 |
| 211 | 60 | 2 | 2 | 2.5 (from 13:20) | 32 |
| 212 | 60 | 2 | 2 | 2 (from 13:00) | 34 |
| 216 | 480 | 1 | 0.5 | 1 (from 13:40) | 17 |
| 221 | 120 | 1 | 2 | 2 (from 13:10) | 32 |
| 240 | 60 | 2 | 2 | 4 (from 13:00) | 37 |
| 240 Ledeč | 120 | 2 | 1 | 4 (from 13:00) | 33 |
| 241 + 248 | 120 | 3 | 2 | 2 (from 13:00) | 78 |
| 241 Dolní Město | 120 | 1 | 1 | 2 (from 13:00) | 44 |
| 242 | 240 | 1 | 1 | 2.5 (from 14:10) | 41 |
| 242 + 244 | 240 | 1 | 1.75 | 2.5 (from 14:10) | 41 |
| 243 | 120 | 1 | 1 | 1 (from 13:00) | 43 |
| 246 | 480 | 1 | 0.5 | 1 (from 14:00) | 42 |
| 247 | 480 | 1 | 0.5 | 1.5 (from 13:30) | 10 |
| 231 + 230 | 120 | 1 | 1.5 | 1.5 (from 13:00) | 31 |
| 232 | 120 | 1 | 1 | 1 (from 13:00) | 32 |
| 233 | 120 | 1 | 1 | 1 (from 13:00) | 36 |
| 251 | 240 | 1 | 1 | 1.5 (from 14:20) | 43 |
| 255 | 120 | 2 | 1 | 3 (from 13:20) | 52 |
| 1 + 12 | 60 | 2 | 6 | 3.5 (from 13:20) | 18 |
| 2 | 60 | 2 | 2 | 2.5 (from 13:00) | 33 |
| 3 + 4 | 120 | 1 | 3 | 2.5 (from 15:10) | 16 |
| 5 | 240 | 1 | 1.5 | 3 (from 13:30) | 11 |
| 6 | 60 | 1 | 2 | 2 (from 13:00) | 7 |

## Buses that change line

Every terminus was read: Navaznosti.txt "M" rows of every licence and of other licences naming a line here (763195, 357250), arrivals of one line followed by departures of another within 15 minutes (12:00-19:30, all lines of the sheet and 763195, 357250, 357260), the national list `cr-plan/data/derived/interline.json`, and stops where one line only arrives and another only leaves. Havlíčkův Brod, Dopravní terminál is a pulse (most lines arrive :45 – :06 and leave :10 – :15), so pairs there count only with an M row.

| Lines | Where | Evidence | Modelled |
|---|---|---|---|
| 220 ⇄ 170 | Chotěboř, železniční stanice | :45 / :53 and :05 / :12, 5 of 5 each way, national scan both ways; 224 fits only odd hours. | Yes: 220 + 170 every 60, 3 buses (apart 4). |
| 165 → 174 | Třemošnice | 165 arrives 13:27, 15:22, 174 leaves 13:33, 15:33; 174 only leaves there in the afternoon, nothing else arrives. | Yes: 165 + 174 every 120. |
| 173 ⇄ 171 | Golčův Jeníkov, náměstí TGM | 173 arrives 13:25, 15:25 → 171 13:27, 15:27; 171 arrives 14:53 → 173 15:00. 173 has no other afternoon trip. | Yes: 173 + 171 every 240. |
| 214 → 213 → 215 | Havlíčkova Borová | 214 12:50, 14:50, 16:48 → 213 12:52, 14:52, 16:52; 213 13:09, 15:09, 18:09 → 215 13:10, 15:10, 18:10. | Yes: 214 + 213 + 215 every 120, 2 buses. |
| 215 → 214 | Havlíčkova Borová | 215 arrives 13:48, 15:48, 17:49; the next bus back is 214 at 16:00 (and 215 at 18:10). | As the way back of 215: 215 + 214 every 120. |
| 228 ⇄ 226 | Vilémov | 228 arrives 13:19, 15:19 → 226 13:48, 16:03; 226 arrives 14:27 → 228 14:43. One bus all afternoon. | Yes: 228 + 226 every 240. |
| 190 → 193 → 191 | Lípa, Lípa, ZŠ | 190 ends at Lípa 13:29, 15:29 → 193 13:30, 15:30; 193 ends at Lípa, ZŠ 14:18, 16:18 → 191 14:32, 16:32; one line only arrives, the other only leaves. M row 190/26 → 191/13 at Úsobí (22:13). | Yes: 191 + 193 Lípa every 120 (190 stays its own line). |
| 221 → 221 | Havlíčkův Brod | M row 221/16 15:31 → 221/15 15:32; the whole afternoon is one bus. | Yes: 221 circuit. |
| 241 → 248 → 241 | Ledeč, Husovo náměstí | 248 leaves 13:33, 15:36 before its own buses arrive (13:37, 15:38); 241 arrives 13:28, 15:33; 248 13:37 / 15:38 → 241 14:27 / 16:32. | Yes: 241 + 248 every 120, 3 buses. |
| 242 → 244 | Lučice | 242 ends 12:33 (Lučice, II), 15:23 (Lučice, I); 244 starts 12:42, 15:24 and has no other afternoon trip. | Yes: 242 + 244 every 240. |
| 231 → 230 | Ledeč, Husovo náměstí / Podolí | M row 231/1 14:38 → 230/11 14:40 (through car); 230 arrives 14:07, 16:07 → 231 14:20, 16:20. | Yes: 231 + 230 every 120. |
| 605003 ⇄ 605004 | Havlíčkův Brod, Dopravní terminál | 3 arrives 12:02, 14:17, 16:17 → 4 12:03, 14:18, 16:18 (1 min); 4 arrives 14:35, 16:35 → 3 14:57, 16:50. | Yes: 3 + 4 every 120. |
| 605001 ⇄ 605012 | Havlíčkův Brod, Perknov | 1 arrives 14:29, 15:29 → 12 14:30, 15:30; 12 arrives 14:09, 16:09 → 1 14:15, 16:15. | Yes: 1 + 12 every 60. |
| 605002 → 605022 → 605002 | Havlíčkův Brod, Dopravní terminál | 2 arrives 15:42, 16:42, 17:41 → 22 15:44, 16:44, 17:44 → back 16:03, 17:01, 18:01 → 2 16:10, 17:08, 18:08. | 22 has no stop of its own: listed (unmodelled), run by 2. |
| 193 ⇄ 763195 (195, Jihlavsko) | Štoky, náměstí | M rows, through car: 193 4:30, 6:50, 9:10 → 195 to Jihlava; 195 10:04, 20:04 → 193 to HB; 195 15:34 → Štoky 15:52 → 193 Smilov 16:00 → 195 16:08. Afternoon: one Smilov round. | No: not regular in the afternoon. The 193 trips 15:52 and 16:00 are not typed here; reported for Jihlavsko. |
| 255 → 357260 (260, Jihlavsko) | Humpolec | M row, through car: 255 12:45 (Humpolec 13:30) → 260 13:35 to Jihlava. Once. | No; reported. |
| 247 → 240, 247 → 233 | Světlá, železniční stanice | M rows, through car: 247 13:54 → 240 14:04, 247 15:40 → 233 15:50, both to Ledeč. Once each, two lines. | No: sentence on the card of 247. |
| 233 ⇄ 240 | Světlá | M rows 233 9:32 → 240 10:11, 240 9:12 → 233 9:50: morning only. | No. |
| 224 → 225 | Habry | M row 224/51 15:44 loop → 225 16:11 (no through-car text), once. | No. |
| 225 → 229, 243 → 229, 229 → 225 / 243 | Habry | M rows without through-car text name the same 229 trips from both lines: connections at a timed knot. | No: 229 its own line. |
| 240 → 255 | Ledeč | M rows 240/18, 22 → 255/17, 19 (13 min): different operators (ICOM, ČSAD). | No: connection. |
| 357250 → 251 | Věž | M row 357250/114 → 251/102: neither trip runs on workdays. | No. |
| 211 ⇄ 212 | Přibyslav, železniční stanice | 211 :38 → 212 :52 four times, 212 :06 → 211 :18 twice; 161, 216, 223 turn there too; no bus saved. | No. |
| 170 ⇄ 172 | Golčův Jeníkov, železniční zastávka | 2 min both ways, but 170 turns there in 2 min itself. | No. |
| 160 → 162 | Ždírec, železniční stanice | 14:57 / 14:57, 16:27 / 16:37; 163 leaves 14:55, 161 16:46. | No. |
| 160 ⇄ 842200 | Žďár nad Sázavou | national scan, 13 min both ways, no M row, a hub. | No. |
| 165 → 169, 174 → 169, 222 → 169 | Chotěboř, železniční stanice | the town loop leaves every hour at :35; any arrival fits. | No. |

## Line by line

### 160 Žďár nad Sázavou - Vojnův Městec - Ždírec nad Doubravou - Chotěboř

Žďár :45 in even hours to Chotěboř (12:45, 14:45, 16:45, also 6:45 – 10:45 area), Chotěboř, náměstí TGM :15 in even hours (12:15, 14:15, 16:15): exact, every 120, 2 buses. Short Žďár → Ždírec 14:15, 15:45, 17:45 and Ždírec → Žďár 13:24, 18:34 (the 18:34 is the 18:10 Chotěboř bus going on), plus the 13:45 Žďár → Chotěboř, železniční stanice by Sobíňov: all stops on the line, more out than back, so off the pattern (passing check EACH WAY at Ždírec: these trips; the 17:24 Ždírec → Vojnův Městec and 18:10 Chotěboř → Ždírec likewise). Out leg by the road of the 12:45 (Tokoz, Polnička, u mostku), which has stops the 14:45 skips; path check flags the 14:45 (Tokoz I, Stržanov, rozcestí Světnov), named on the card and on the back leg. At Ždírec the short buses could go on as 162 (14:57 / 14:57, 16:27 / 16:37), but 163 (14:55) and 161 (16:46) leave in the same minutes: no pair. 160 ⇄ 842200 at Žďár (national scan, 13 min, no M row) is a hub coincidence: rejected.

- **160**, every 120, 2 buses, window 12:00-16:00
  - Žďár nad Sázavou, autobusové nádraží → Chotěboř, náměstí TGM: ok; slots 12:45 14:45, real 12:45 14:45; exact / within 3 / all 3 / 3 / 5; 62 min; typed 104
  - Chotěboř, náměstí TGM → Žďár nad Sázavou, autobusové nádraží: ok; slots 12:15 14:15, real 12:15 14:15; exact / within 3 / all 5 / 5 / 7; 60 min; typed 74
- Slots 13:00-19:00 with no real bus within 3 min: 160: autobusové nádraží 18:45; 160: náměstí TGM 18:15

### 161 Radostín - Ždírec nad Doubravou - Havlíčkova Borová - Přibyslav

One bus: Přibyslav 12:50 → Ždírec 13:21, 13:24 → Přibyslav 13:59, 14:11 → Vojnův Městec 14:58, 15:00 → Přibyslav 16:01, 16:05 → Ždírec 16:36, 16:46 → Radostín 17:22. No interval fits both ends (Přibyslav 12:50, 14:11, 16:05). Step 8: the one-bus sequence is a circuit, period 360 (12:50 → 17:22 plus the way back). Radostín → Ždírec by the road of the real 15:22, not timed, so Radostín keeps both directions; Ždírec → Přibyslav empty. Step 4 FEWER at Ždírec: the 15:26 there is the circuit's 15:00 Vojnův Městec leg passing, the 17:24 is a second bus (off the pattern), as are Ždírec 15:00 → Radostín → 15:22 and Přibyslav 18:01.

- **161**, every 360, 1 bus, window 12:30-17:30
  - Přibyslav, železniční stanice → Ždírec nad Doubravou, železniční stanice: ok; slots 12:50, real 12:50 14:11; exact / within 3 / all 1 / 1 / 3; 31 min; typed 349
  - Ždírec nad Doubravou, železniční stanice → Přibyslav, železniční stanice: FEWER; slots 13:24, real 13:24 15:26 17:24; exact / within 3 / all 1 / 1 / 4; 35 min; typed 23
  - Přibyslav, železniční stanice → Vojnův Městec, pošta: ok; slots 14:11, real 14:11; exact / within 3 / all 1 / 1 / 2; 47 min; typed 70
  - Vojnův Městec, pošta → Přibyslav, železniční stanice: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 1; 61 min; typed 119
  - Přibyslav, železniční stanice → Ždírec nad Doubravou, železniční stanice: ok; slots 16:05, real 16:05; exact / within 3 / all 1 / 1 / 2; 31 min; typed 184
  - Ždírec nad Doubravou, železniční stanice → Radostín (okres Žďár nad Sázavou): ok; slots 16:46, real 15:00 16:46; exact / within 3 / all 1 / 1 / 2; 36 min; typed 225
  - Radostín (okres Žďár nad Sázavou) → Ždírec nad Doubravou, železniční stanice: not timed
  - Ždírec nad Doubravou, železniční stanice → Přibyslav, železniční stanice: not timed
- Slots 13:00-19:00 with no real bus within 3 min: 161: železniční stanice 18:50

### 162 Chotěboř - Bezděkov - Slavíkov - Podmoklany - Ždírec nad Doubravou

Chotěboř :35 (13:35, 14:35 by Kladruby, 15:35, 17:35), Ždírec 13:37, 14:57 (short road), 16:37. Bus 1: Chotěboř 13:35 → Ždírec 14:24, 14:57 → Chotěboř 15:30, 15:35 → 16:24, 16:37 → 17:25, 17:35: a four-leg circuit every 240, all exact, 1 bus. Bus 2: Ždírec 13:37 → Chotěboř 14:25, 14:35 by Libice nad Doubravou, Kladruby (no other service) → Ždírec 15:27: 162 Kladruby every 480, exact, 1 bus.

- **162**, every 240, 1 bus, window 13:00-17:00
  - Chotěboř, náměstí TGM → Ždírec nad Doubravou, železniční stanice: ok; slots 13:35, real 13:35; exact / within 3 / all 3 / 3 / 4; 49 min; typed 34
  - Ždírec nad Doubravou, železniční stanice → Chotěboř, náměstí TGM: ok; slots 14:57, real 14:57; exact / within 3 / all 1 / 1 / 1; 33 min; typed 116
  - Chotěboř, náměstí TGM → Ždírec nad Doubravou, železniční stanice: ok; slots 15:35, real 15:35; exact / within 3 / all 1 / 1 / 1; 49 min; typed 154
  - Ždírec nad Doubravou, železniční stanice → Chotěboř, náměstí TGM: ok; slots 16:37, real 16:37; exact / within 3 / all 2 / 2 / 2; 48 min; typed 216
- **162 Kladruby**, every 480, 1 bus, window 13:30-15:30
  - Ždírec nad Doubravou, železniční stanice → Chotěboř, náměstí TGM: ok; slots 13:37, real 13:37; exact / within 3 / all 2 / 2 / 3; 48 min; typed 276
  - Chotěboř, náměstí TGM → Ždírec nad Doubravou, železniční stanice: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 52 min; typed 334
- Slots 13:00-19:00 with no real bus within 3 min: 162: železniční stanice 18:57

### 163 Ždírec nad Doubravou - Slavíkov - Trhová Kamenice

One bus: Ždírec 13:27 → Slavíkov, 13:46 back, 14:55 → Trhová Kamenice, 15:44 back. Circuit every 240 (Step 8, shortest period holding it), exact. Morning 5:55 / 6:31 off.

- **163**, every 240, 1 bus, window 13:00-17:00
  - Ždírec nad Doubravou, železniční stanice → Slavíkov: ok; slots 13:27, real 13:27 14:55; exact / within 3 / all 1 / 1 / 3; 18 min; typed 26
  - Slavíkov → Ždírec nad Doubravou, železniční stanice: ok; slots 13:46, real 13:46 16:03; exact / within 3 / all 1 / 1 / 2; 14 min; typed 45
  - Ždírec nad Doubravou, železniční stanice → Trhová Kamenice, náměstí: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 1 / 2; 39 min; typed 114
  - Trhová Kamenice, náměstí → Ždírec nad Doubravou, železniční stanice: ok; slots 15:44, real 15:44; exact / within 3 / all 1 / 1 / 1; 30 min; typed 163
- Slots 13:00-19:00 with no real bus within 3 min: 163: železniční stanice 17:27; 163: Slavíkov 17:46; 163: železniční stanice 18:55

### 164 Chotěboř - Libice nad Doubravou - Horní Bradlo

Outstation: the first trips start at Horní Bradlo (4:32, 6:30). From 13:00 at Horní Bradlo 2 out (14:40, 17:40) and 1 back (15:43); at the inbound rate every 240: Chotěboř 14:40 (and 10:40) and Bradlo 15:43, 1 bus. The 17:40 bus goes home and the 12:32 is off the pattern.

- **164**, every 240, 1 bus, window 15:30-17:30
  - Chotěboř, železniční stanice → Horní Bradlo, autobusová stanice: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 4; 47 min; typed 99. Stands for the real 10:40, 14:40
  - Horní Bradlo, autobusová stanice → Chotěboř, železniční stanice: ok; slots 15:43, real 15:43; exact / within 3 / all 1 / 1 / 3; 35 min; typed 162
- Slots 13:00-19:00 with no real bus within 3 min: 164: železniční stanice 18:40

### 165 Chotěboř - Libice nad Doubravou - Maleč - Běstvina - Třemošnice

Chotěboř :40 hourly (12:40 – 16:40), Třemošnice 12:33, 14:33, 16:33, 17:33. At Třemošnice 165 arrives 13:27 and 15:22 and 174 leaves 13:33 and 15:33 (174 has no other afternoon trip and nothing else arrives): the even-hour buses come back as 174. 165 every 120 (Chotěboř odd :40, Třemošnice even :33), exact, 1 bus; 165 + 174 every 120 (Chotěboř even :40, Třemošnice odd :33 as 174), 1 bus. The 17:33 slot of 165 + 174 is a real 165 trip by Libice, not 174 (named). Path check: the 16:40 of the 14:40 row runs by Libice (card). 18:40 to Strakov off.

- **165**, every 120, 1 bus, window 15:30-17:30
  - Chotěboř, železniční stanice → Třemošnice, autobusová stanice: ok; slots 15:40, real 15:40 16:40; exact / within 3 / all 2 / 2 / 6; 47 min; typed 39
  - Třemošnice, autobusová stanice → Chotěboř, železniční stanice: ok; slots 16:33, real 16:33; exact / within 3 / all 5 / 5 / 8; 47 min; typed 92
- **165 + 174**, every 120, 1 bus, window 15:30-17:30
  - Chotěboř, železniční stanice → Třemošnice, autobusová stanice: ok; slots 16:40, real 15:40 16:40; exact / within 3 / all 5 / 5 / 8; 42 min; typed 99
  - Třemošnice, autobusová stanice → Chotěboř, železniční stanice: ok; slots 15:33, real 15:33; exact / within 3 / all 2 / 2 / 2; 47 min; typed 32
- Slots 13:00-19:00 with no real bus within 3 min: 165: železniční stanice 17:40; 165: autobusová stanice 18:33; 165 + 174: železniční stanice 18:40; 165 + 174: autobusová stanice 17:33

### 174 Chotěboř - Borek - Běstvina - Třemošnice

On the card of 165 (165 + 174).


### 166 Chotěboř - Víska - Maleč - Klokočov - Seč

One bus: Chotěboř 12:43 → Seč 13:27, 13:32 → 14:16, 14:43 → 15:25, 15:32 → 16:15, then 17:43 home to Seč. Every 120, Chotěboř :43 even, Seč :32 odd: exact 4; the 16:43 and 17:32 slots have no real bus (the 17:43 is an hour later). The Klokočov trip 13:43 / 14:46 (second bus, its stops on the line) is off the pattern.

- **166**, every 120, 1 bus, window 13:40-15:40
  - Chotěboř, železniční stanice → Seč, náměstí: ok; slots 14:43, real 14:43; exact / within 3 / all 3 / 3 / 5; 42 min; typed 102
  - Seč, náměstí → Chotěboř, železniční stanice: ok; slots 15:32, real 15:32; exact / within 3 / all 2 / 2 / 4; 44 min; typed 31
- Slots 13:00-19:00 with no real bus within 3 min: 166: železniční stanice 16:43; 166: železniční stanice 18:43; 166: náměstí 17:32

### MHD Chotěboř 169 169 ACHP-žel.st.-Havlíčkova-nám.TGM-rehabilitační ústav-nám.TGM-Havlíčkova-žel.st.-ACHP

DOREZA town line, a loop from the station at :35 every hour 6:35 – 19:35 (P0, 43 min): every 60, exact, 1 bus. Step 4 FEWER: the window also holds the ACHP shift trips 13:20 and 14:07 (passing the station 14:10), off the pattern; their stops are on the loop and 160. 165 → 169 (15 min) in the national scan: chance, no pair.

- **169**, every 60, 1 bus, window 13:20-15:20
  - Chotěboř, železniční stanice → Chotěboř, železniční stanice: FEWER; slots 13:35 14:35, real 13:20 13:35 14:10 14:35; exact / within 3 / all 18 / 18 / 26; 43 min; typed 34

### 220 Chotěboř - Dolní Krupá - Havlíčkův Brod

Through: 220 arrives Chotěboř, železniční stanice :45 and 170 leaves :53 (13:45 – 17:45), 170 arrives :05 and 220 leaves :12 (12:05, 14:05 – 17:05); 5 of 5 each way, national scan both ways. 224 arrives :45 only in odd hours (Orlickoústecko test: 963 + 960 yes, 912 / 911 / 913 no) → 220 + 170 one line every 60, 3 buses (apart 2 + 2). Exact at all four entries except Chotěboř 13:12 and Golčův Jeníkov 12:30 (no real bus).

- **220 + 170**, every 60, 3 buses, window 15:30-17:30
  - Havlíčkův Brod, Dopravní terminál → Chotěboř, železniční stanice: ok; slots 16:10 17:10, real 16:10 17:10; exact / within 3 / all 9 / 9 / 10; 35 min; typed 9
  - Chotěboř, železniční stanice → Golčův Jeníkov, železniční zastávka: ok; slots 15:53 16:53, real 15:53 16:53; exact / within 3 / all 9 / 9 / 9; 35 min; typed 52
  - Golčův Jeníkov, železniční zastávka → Chotěboř, železniční stanice: ok; slots 15:30 16:30, real 15:30 16:30; exact / within 3 / all 7 / 7 / 9; 35 min; typed 29
  - Chotěboř, železniční stanice → Havlíčkův Brod, Dopravní terminál: ok; slots 16:12 17:12, real 16:12 17:12; exact / within 3 / all 9 / 10 / 10; 38 min; typed 11
- Slots 13:00-19:00 with no real bus within 3 min: 220 + 170: železniční stanice 18:53; 220 + 170: železniční zastávka 18:30; 220 + 170: železniční stanice 13:12; 220 + 170: železniční stanice 18:12

### 170 Chotěboř - Vilémov - Golčův Jeníkov

On the card of 220 (220 + 170).


### 171 Golčův Jeníkov - Skryje,Hostačov - Zvěstovice - Třemošnice

At Golčův Jeníkov, náměstí TGM the 173 loop arrives 13:25 and 15:25 and 171 leaves 13:27 and 15:27; 171 arrives 14:53 and the loop leaves 15:00. 173 has only those two afternoon trips. 173 + 171 every 240: the one-bus sequence 13:00 – 16:33, exact. 170 / 172 at the railway stop do not touch náměstí TGM at those minutes. 17:32 to Spytice off.

- **173 + 171**, every 240, 1 bus, window 12:30-16:30
  - Golčův Jeníkov, náměstí TGM → Golčův Jeníkov, náměstí TGM: ok; slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 1; 25 min; typed 239
  - Golčův Jeníkov, náměstí TGM → Třemošnice, autobusová stanice: ok; slots 13:27, real 13:27; exact / within 3 / all 2 / 2 / 4; 32 min; typed 26
  - Třemošnice, autobusová stanice → Golčův Jeníkov, náměstí TGM: ok; slots 14:21, real 14:21; exact / within 3 / all 1 / 1 / 4; 32 min; typed 80
  - Golčův Jeníkov, náměstí TGM → Golčův Jeníkov, náměstí TGM: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 2; 25 min; typed 119
  - Golčův Jeníkov, náměstí TGM → Třemošnice, autobusová stanice: ok; slots 15:27, real 15:27; exact / within 3 / all 1 / 1 / 1; 32 min; typed 146
  - Třemošnice, autobusová stanice → Golčův Jeníkov, náměstí TGM: ok; slots 16:01, real 16:01; exact / within 3 / all 1 / 1 / 1; 32 min; typed 180
- Slots 13:00-19:00 with no real bus within 3 min: 173 + 171: náměstí TGM 17:00; 173 + 171: náměstí TGM 17:27; 173 + 171: autobusová stanice 18:21

### 173 Golčův Jeníkov - Golčův Jeníkov,Kobylí Hlava  -  Golčův Jeníkov

On the card of 171 (173 + 171).


### 172 Habry - Golčův Jeníkov

Habry :17, Golčův Jeníkov :30, 11 minutes, one bus: every 60, Habry 14:17 and Golčův Jeníkov 13:30, 17:30 have no real bus. 170 → 172 / 172 → 170 at Golčův Jeníkov (2 min, 5 and 4 of 5): 170 also turns there in 2 minutes, so either bus could go either way; no pair.

- **172**, every 60, 1 bus, window 15:30-17:30
  - Habry, autobusová stanice → Golčův Jeníkov, železniční zastávka: ok; slots 16:17 17:17, real 16:17 17:17; exact / within 3 / all 8 / 8 / 8; 11 min; typed 16
  - Golčův Jeníkov, železniční zastávka → Habry, autobusová stanice: ok; slots 15:30 16:30, real 15:30 16:30; exact / within 3 / all 7 / 7 / 8; 11 min; typed 29
- Slots 13:00-19:00 with no real bus within 3 min: 172: autobusová stanice 14:17; 172: autobusová stanice 18:17; 172: železniční zastávka 13:30; 172: železniční zastávka 17:30

### 213 Chotěboř - Oudoleň - Havlíčkova Borová

Pairs at Havlíčkova Borová: 214 arrives 12:50, 14:50, 16:48 → 213 leaves 12:52, 14:52, 16:52 (215 arrives at :48 only in odd hours); 213 arrives 13:09, 15:09, 18:09 → 215 leaves 13:10, 15:10, 18:10. 214 + 213 + 215 every 120: HB :12 even (exact 3), Borová :52 even (exact 3), Chotěboř :33 even (12:33, 14:33 exact; 16:33 none: the 15:33 and 17:33 are off by an hour), Borová → HB :10 odd (13:10, 15:10 exact; 17:10 none, 18:10 real). 2 buses. The 13:52 to Jitkov off.

- **214 + 213 + 215**, every 120, 2 buses, window 12:00-16:00
  - Havlíčkův Brod, Dopravní terminál → Havlíčkova Borová: ok; slots 12:12 14:12, real 12:12 14:12; exact / within 3 / all 4 / 4 / 4; 38 min; typed 71
  - Havlíčkova Borová → Chotěboř, náměstí TGM: ok; slots 12:52 14:52, real 12:52 14:52; exact / within 3 / all 4 / 5 / 6; 35 min; typed 111
  - Chotěboř, náměstí TGM → Havlíčkova Borová: ok; slots 12:33 14:33, real 12:33 14:33 15:33; exact / within 3 / all 3 / 4 / 7; 36 min; typed 92
  - Havlíčkova Borová → Havlíčkův Brod, Dopravní terminál: ok; slots 13:10 15:10, real 13:10 15:10; exact / within 3 / all 3 / 3 / 6; 39 min; typed 9
- Slots 13:00-19:00 with no real bus within 3 min: 214 + 213 + 215: Dopravní terminál 18:12; 214 + 213 + 215: Havlíčkova Borová 18:52; 214 + 213 + 215: náměstí TGM 16:33; 214 + 213 + 215: náměstí TGM 18:33; 214 + 213 + 215: Havlíčkova Borová 17:10

### 214 Havlíčkův Brod - Ždírec - Česká Bělá - Havlíčkova Borová

On the card of 213 (214 + 213 + 215), its 16:00 on the card of 215 (215 + 214).


### 215 Havlíčkův Brod - Krátká Ves  - Česká Bělá - Havlíčkova Borová

215 from HB 13:12, 15:12, 17:12 (odd :12, exact); back the next bus from Havlíčkova Borová is 214 at 16:00 through Kojetín (12 minutes after the 15:12 arrives). 215 + 214 every 120: back :00 even, exact only 16:00 (14:00, 18:00 none; 18:10 is the 213 bus on 214 + 213 + 215's :10 rhythm, an hour late). Approximate. Path check: the 17:12 via Pohled itself (card).

- **215 + 214**, every 120, 1 bus, window 15:30-17:30
  - Havlíčkův Brod, Dopravní terminál → Havlíčkova Borová: ok; slots 17:12, real 17:12; exact / within 3 / all 4 / 5 / 8; 36 min; typed 11
  - Havlíčkova Borová → Havlíčkův Brod, Dopravní terminál: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 4; 48 min; typed 59
- Slots 13:00-19:00 with no real bus within 3 min: 215 + 214: Havlíčkova Borová 14:00; 215 + 214: Havlíčkova Borová 18:00

### 222 Havlíčkův Brod - Břevnice - Čachotín - Chotěboř

HB :45 even (14:45, 16:45; 11:45 earlier), Chotěboř 13:40 (železniční stanice), 15:20 (náměstí TGM, by Jilem and Sedletín), 17:15 (železniční stanice, by Jilem and Sedletín, at náměstí TGM about 17:20). Every 120: back read at náměstí TGM :20 odd, exact 2; 13:40 and the 13:20 slot off by 20 minutes. 2 buses.

- **222**, every 120, 2 buses, window 15:30-17:30
  - Havlíčkův Brod, Dopravní terminál → Chotěboř, železniční stanice: ok; slots 16:45, real 16:45; exact / within 3 / all 2 / 2 / 5; 50 min; typed 104
  - Chotěboř, náměstí TGM → Havlíčkův Brod, Dopravní terminál: ok; slots 17:20, real 17:20; exact / within 3 / all 2 / 2 / 2; 52 min; typed 19
- Slots 13:00-19:00 with no real bus within 3 min: 222: Dopravní terminál 18:45; 222: náměstí TGM 13:20

### 223 Chotěboř - Česká Bělá - Přibyslav

Chotěboř :35 (13:35, 14:35 to Bechyňovo náměstí, 15:35, 17:35), Přibyslav :52 (13:52, 14:52, 16:52). Every 60 passes Step 4 in the window and has more exact trips than every 120 (Step 4 rule 3); 2 buses. Chotěboř 16:35, Přibyslav 15:52, 17:52 have no real bus. 211 → 223 at Přibyslav: chance.

- **223**, every 60, 2 buses, window 13:50-15:50
  - Chotěboř, náměstí TGM → Přibyslav, železniční stanice: ok; slots 14:35 15:35, real 14:35 15:35; exact / within 3 / all 4 / 4 / 6; 42 min; typed 34
  - Přibyslav, železniční stanice → Chotěboř, náměstí TGM: ok; slots 13:52 14:52, real 13:52 14:52; exact / within 3 / all 3 / 3 / 6; 38 min; typed 51
- Slots 13:00-19:00 with no real bus within 3 min: 223: náměstí TGM 16:35; 223: náměstí TGM 18:35; 223: železniční stanice 15:52; 223: železniční stanice 17:52; 223: železniční stanice 18:52

### 224 Chotěboř - Kámen - Tis - Habry

Chotěboř :15 even, Habry :52 even, exact. Every 120, 2 buses. The 15:44 Habry – Kámen loop runs on as 225 at 16:11 (M row, no through-car text, once): off the pattern. 224 → 170 (:45 / :53) odd hours only: see 220.

- **224**, every 120, 2 buses, window 15:30-17:30
  - Chotěboř, železniční stanice → Habry, autobusová stanice: ok; slots 16:15, real 16:15; exact / within 3 / all 5 / 5 / 6; 51 min; typed 74
  - Habry, autobusová stanice → Chotěboř, železniční stanice: ok; slots 16:52, real 16:52; exact / within 3 / all 5 / 5 / 5; 53 min; typed 111
- Slots 13:00-19:00 with no real bus within 3 min: 224: autobusová stanice 18:52

### 225 Havlíčkův Brod  - Kámen - Habry

HB :13 hourly (exact; 15:13 by Zbožice), Habry :11 hourly with no 14:11 (13:51 instead). Every 60, 2 buses; the 14:11 slot is approximate (13:51 is 20 min early): both ends must run at the same rate. Jilem 13:33 / 14:16 off. Habry M rows 225 → 229 and 243 → 229 name the same 229 trips: connections, no pair (see 229). Coverage exception: Zbožice.

- **225**, every 60, 2 buses, window 13:30-15:30
  - Havlíčkův Brod, Dopravní terminál → Habry, autobusová stanice: ok; slots 14:13 15:13, real 14:13 15:13; exact / within 3 / all 9 / 11 / 13; 36 min; typed 12
  - Habry, autobusová stanice → Havlíčkův Brod, Dopravní terminál: EMPTY; slots 14:11(-) 15:11, real 13:51 15:11; exact / within 3 / all 10 / 10 / 12; 34 min; typed 10
- Slots 13:00-19:00 with no real bus within 3 min: 225: autobusová stanice 14:11

### 226 Vilémov - Uhelná Příbram

One bus runs 228 and 226 in turn (no M row; at Vilémov one line only arrives and the other only leaves, 13:19 → 13:48, 14:27 → 14:43, 15:19 → 16:03): 228 + 226 every 240, the real sequence Habry 13:00 – Vilémov 16:38, closed by the 12:39 Vilémov → Habry (as 16:39). All slots exact; the 16:39 itself has no real bus (the 12:39 has).

- **228 + 226**, every 240, 1 bus, window 12:30-16:30
  - Habry, autobusová stanice → Vilémov, ZŠ: ok; slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 1; 19 min; typed 239
  - Vilémov, ZŠ → Uhelná Příbram, ZŠ: ok; slots 13:48, real 13:48; exact / within 3 / all 1 / 1 / 1; 13 min; typed 47
  - Uhelná Příbram, ZŠ → Vilémov, ZŠ: ok; slots 14:06, real 14:06; exact / within 3 / all 1 / 1 / 2; 21 min; typed 65
  - Vilémov, náměstí → Habry, autobusová stanice: ok; slots 14:43, real 14:43; exact / within 3 / all 1 / 2 / 2; 15 min; typed 102
  - Habry, autobusová stanice → Vilémov, ZŠ: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 2; 19 min; typed 119
  - Vilémov, ZŠ → Uhelná Příbram, ZŠ: ok; slots 16:03, real 16:03; exact / within 3 / all 1 / 1 / 2; 13 min; typed 182
  - Uhelná Příbram, ZŠ → Vilémov, náměstí: ok; slots 16:26, real 14:06 16:26; exact / within 3 / all 1 / 1 / 4; 12 min; typed 205
  - Vilémov, ZŠ → Habry, autobusová stanice: ok; slots 12:39, real 12:39 14:45; exact / within 3 / all 1 / 1 / 3; 19 min; typed 218
- Slots 13:00-19:00 with no real bus within 3 min: 228 + 226: autobusová stanice 17:00; 228 + 226: ZŠ 17:48; 228 + 226: ZŠ 18:06; 228 + 226: náměstí 18:43; 228 + 226: ZŠ 16:39

### 228 Habry - Leškovice - Vilémov

On the card of 226 (228 + 226).


### 227 Chotěboř - Uhelná Příbram - Vepříkov - Habry

One bus: Chotěboř 13:40 → Pukšice, 14:09 back, 14:40 → Habry, 15:22 back by Kámen, Proseč. Circuit every 240, exact. Off: Habry 12:32, Chotěboř 16:00 / Pukšice 16:28 (second bus), 17:40 to Habry (the circuit's 17:40 goes to Pukšice).

- **227**, every 240, 1 bus, window 13:00-17:00
  - Chotěboř, železniční stanice → Uhelná Příbram, Pukšice: ok; slots 13:40, real 13:40 16:00; exact / within 3 / all 1 / 1 / 2; 27 min; typed 39
  - Uhelná Příbram, Pukšice → Chotěboř, železniční stanice: ok; slots 14:09, real 14:09; exact / within 3 / all 1 / 1 / 1; 27 min; typed 68
  - Chotěboř, železniční stanice → Habry, autobusová stanice: ok; slots 14:40, real 14:40; exact / within 3 / all 2 / 2 / 4; 39 min; typed 99
  - Habry, autobusová stanice → Chotěboř, železniční stanice: ok; slots 15:22, real 15:22; exact / within 3 / all 1 / 1 / 3; 48 min; typed 141
- Slots 13:00-19:00 with no real bus within 3 min: 227: železniční stanice 17:40; 227: Pukšice 18:09; 227: železniční stanice 18:40

### 229 Habry - Habry,Lubno - Chrtníč - Habry

Loop every 120 at :51 (12:51, 14:51, 16:51), exact, 1 bus. M rows: 225/11, 17, 21 and 243/7, 9, 11 both "navazuje" into the same 229 trips (no through-car text), and 229 into both 225 and 243: connections at a timed knot, not a bus. No pair.

- **229**, every 120, 1 bus, window 15:30-17:30
  - Habry, autobusová stanice → Habry, autobusová stanice: ok; slots 16:51, real 16:51; exact / within 3 / all 3 / 3 / 4; 18 min; typed 110
- Slots 13:00-19:00 with no real bus within 3 min: 229: autobusová stanice 18:51

### 757 Hlinsko-Ždírec nad Doubravou-Krucemburk

ARRIVA, licence of Pardubický kraj. One bus: Hlinsko 12:15 → Hluboká, 13:10 back, 14:05 → Benátky, 14:25 back, 14:50 → Hluboká, 15:25 back, 16:55 → Ždírec. Circuit every 240 of the Hluboká trips, exact; Benátky short and 16:55 off (their stops on the line). Hlinsko town stops are on the Chrudimsko sheet's lines.

- **757**, every 240, 1 bus, window 12:00-16:00
  - Hlinsko, nádraží → Krucemburk, Hluboká: ok; slots 12:15, real 12:15; exact / within 3 / all 1 / 1 / 1; 43 min; typed 194
  - Krucemburk, Hluboká → Hlinsko, nádraží: ok; slots 13:10, real 13:10; exact / within 3 / all 1 / 1 / 1; 37 min; typed 9
  - Hlinsko, nádraží → Krucemburk, Hluboká: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 2; 35 min; typed 109
  - Krucemburk, Hluboká → Hlinsko, nádraží: ok; slots 15:25, real 15:25; exact / within 3 / all 1 / 1 / 2; 30 min; typed 144
- Slots 13:00-19:00 with no real bus within 3 min: 757: nádraží 16:15; 757: Hluboká 17:10; 757: nádraží 18:50

### 190 Jihlava - Úsobí - Lípa - Havlíčkův Brod

HB :13 (13:13 – 16:13 to Jihlava; 12:13 to Úsobí, 17:13 to Úsobí, rozcestí Skorkov), Jihlava :43 (13:43, 15:43, 16:43; 14:43 to Lípa). Read with core_to Úsobí / Lípa: every 60 exact 11 + 10, 3 buses. Jihlava 12:43 and 17:43 have no real bus. The 14:43 and the 13:16 Úsobí → Lípa bus go on at Lípa as 193 (card of 191).

- **190**, every 60, 3 buses, window 15:30-17:30
  - Havlíčkův Brod, Dopravní terminál → Jihlava, autobusové nádraží: ok; slots 16:13 17:13, real 16:13 17:13; exact / within 3 / all 11 / 11 / 11; 64 min; typed 12
  - Jihlava, autobusové nádraží → Havlíčkův Brod, Dopravní terminál: ok; slots 15:43 16:43, real 15:43 16:43; exact / within 3 / all 10 / 10 / 10; 64 min; typed 42
- Slots 13:00-19:00 with no real bus within 3 min: 190: Dopravní terminál 18:13; 190: autobusové nádraží 17:43

### 191 Havlíčkův Brod - Lípa - Úsobí - Herálec - Boňkov

Pairs: at Lípa 190 arrives 13:29 and 15:29 (short trips that end there) and 193 leaves 13:30, 15:30; at Lípa, ZŠ 193 arrives 14:18, 16:18 and 191 leaves 14:32, 16:32; no other line arrives there then. 191 + 193 Lípa every 120: Lípa :30 odd, Štoky :58 odd, Lípa, ZŠ :32 even, Boňkov :06 odd, all exact; 2 buses (as reality; the Boňkov bus reaches Lípa after 15:30). The model turns the Boňkov buses at Lípa (really on to HB 13:55, 15:55; those stops are on 192) and starts the shuttle without the 190 feeder (190 is its own line). 11:13 / 12:04 Herálec off.

- **191 + 193 Lípa**, every 120, 2 buses, window 13:00-17:00
  - Lípa → Štoky, náměstí: ok; slots 13:30 15:30, real 13:30 15:30; exact / within 3 / all 2 / 2 / 4; 23 min; typed 29
  - Štoky, náměstí → Lípa, ZŠ: ok; slots 13:58 15:58, real 13:58 15:58; exact / within 3 / all 2 / 2 / 3; 20 min; typed 57
  - Lípa, ZŠ → Boňkov: ok; slots 14:32 16:32, real 14:32 16:32; exact / within 3 / all 3 / 3 / 4; 28 min; typed 91
  - Boňkov → Lípa: ok; slots 13:06 15:06, real 13:06 15:06; exact / within 3 / all 2 / 2 / 3; 31 min; typed 5
- Slots 13:00-19:00 with no real bus within 3 min: 191 + 193 Lípa: Lípa 17:30; 191 + 193 Lípa: náměstí 17:58; 191 + 193 Lípa: ZŠ 18:32; 191 + 193 Lípa: Boňkov 17:06

### 192 Havlíčkův Brod - Herálec - Větrný Jeníkov

HB :13 (12:13, 14:13, 15:13, 16:13, 18:13), Větrný Jeníkov :05 (13:05, 15:05, 16:05 to Herálec, 17:05). Every 120 (HB even, VJ odd) is exact 7 with 1 bus; every 60 has two empty window slots at HB (13:13, 17:13). The 15:13 and the 16:05 to Herálec are off the pattern.

- **192**, every 120, 1 bus, window 15:30-17:30
  - Havlíčkův Brod, Dopravní terminál → Větrný Jeníkov, náměstí: ok; slots 16:13, real 16:13; exact / within 3 / all 6 / 6 / 8; 42 min; typed 72
  - Větrný Jeníkov, náměstí → Havlíčkův Brod, Dopravní terminál: ok; slots 17:05, real 17:05; exact / within 3 / all 6 / 6 / 7; 40 min; typed 4

### 193 Havlíčkův Brod - Okrouhlička - Štoky - Šlapanov

HB :10 even to Šlapanov (12:10, 14:10, 16:10), Šlapanov 13:05, 15:10, 17:10: every 120, 1 bus. Through rows 193 ⇄ 195 (Jihlava – Štoky, Jihlavsko): HB 4:30, 6:50, 9:10 on to Jihlava, 195 10:04, 20:04 on as 193 to HB, and the 195 15:34 → Štoky 15:52 → 193 to Smilov 16:00 → 195 16:08. In the afternoon only the Smilov round, once: not modelled; its stops are on 193; not typed here, left to the Jihlavsko sheet. Lípa shorts on 191.

- **193**, every 120, 1 bus, window 15:30-17:30
  - Havlíčkův Brod, Dopravní terminál → Šlapanov, náměstí: ok; slots 16:10, real 16:10; exact / within 3 / all 3 / 3 / 3; 41 min; typed 69
  - Šlapanov, náměstí → Havlíčkův Brod, Dopravní terminál: ok; slots 17:10, real 17:10; exact / within 3 / all 2 / 3 / 5; 40 min; typed 9
- Slots 13:00-19:00 with no real bus within 3 min: 193: Dopravní terminál 18:10; 193: náměstí 13:10

### 194 Havlíčkův Brod - Okrouhlička,Skřivánek - Štoky - Jihlava

HB :10 odd (15:10, 17:10; 13:00 is 10 early), Jihlava :05 even (12:05, 16:05, 18:05; 14:00 is 5 early). Every 120, 1 bus (round 42 + 45 + waits). Coverage exception: BOSCH Pávov (13:00, 17:10 only; Jihlava town lines).

- **194**, every 120, 1 bus, window 15:30-17:30
  - Havlíčkův Brod, Dopravní terminál → Jihlava, autobusové nádraží: ok; slots 17:10, real 17:10; exact / within 3 / all 4 / 4 / 8; 42 min; typed 9
  - Jihlava, autobusové nádraží → Havlíčkův Brod, Dopravní terminál: ok; slots 16:05, real 16:05; exact / within 3 / all 5 / 5 / 7; 45 min; typed 64
- Slots 13:00-19:00 with no real bus within 3 min: 194: Dopravní terminál 13:10; 194: autobusové nádraží 14:05

### 210 Polná-Šlapanov-Havlíčkův Brod

ČSAD České Budějovice. HB :11 (13:11 – 17:11), Polná :16 (12:16 – 16:16). Every 60, 2 buses; HB 12:11 and Polná 17:16 have no real bus (Step 4 EMPTY 17:16, approximate).

- **210**, every 60, 2 buses, window 15:30-17:30
  - Havlíčkův Brod, Dopravní terminál → Polná, autobusová stanice: ok; slots 16:11 17:11, real 16:11 17:11; exact / within 3 / all 9 / 9 / 12; 33 min; typed 10
  - Polná, autobusová stanice → Havlíčkův Brod, Dopravní terminál: EMPTY; slots 16:16 17:16(-), real 16:16; exact / within 3 / all 10 / 10 / 11; 33 min; typed 15
- Slots 13:00-19:00 with no real bus within 3 min: 210: Dopravní terminál 18:11; 210: autobusová stanice 17:16

### 211 Havlíčkův Brod - Dlouhá Ves - Přibyslav

HB, Stavební škola :08 (13:08 – 17:08), Přibyslav :18 from the station / :22 from Bechyňovo náměstí (13:22, 14:18, 15:18, 16:22, 18:18): every 60 read at Bechyňovo :22, 2 buses; 17:18 slot empty (Step 4 EMPTY). 211 → 212 at Přibyslav (:38 → :52, 4 of 5, national scan) and 212 → 211 (:06 → :18, twice): crossing pools that save no bus; 161, 216, 223 turn there too. No pair.

- **211**, every 60, 2 buses, window 15:30-17:30
  - Havlíčkův Brod, Stavební škola → Přibyslav, železniční stanice: ok; slots 16:08 17:08, real 16:08 17:08; exact / within 3 / all 7 / 8 / 8; 30 min; typed 7
  - Přibyslav, železniční stanice → Havlíčkův Brod, Stavební škola: EMPTY; slots 16:18 17:18(-), real 16:18; exact / within 3 / all 9 / 9 / 9; 32 min; typed 17
- Slots 13:00-19:00 with no real bus within 3 min: 211: Stavební škola 18:08; 211: železniční stanice 17:18

### 212 Havlíčkův Brod - Pohled - Přibyslav

HB :32 (13:32 – 16:32), Přibyslav :52 (12:52 – 15:52, 17:52). Every 60, 2 buses; 16:52 slot empty (Step 4 EMPTY), 17:32 and 18:32 from HB none.

- **212**, every 60, 2 buses, window 15:30-17:30
  - Havlíčkův Brod, Dopravní terminál → Přibyslav, železniční stanice: ok; slots 15:32 16:32, real 15:32 16:32; exact / within 3 / all 6 / 6 / 8; 34 min; typed 31
  - Přibyslav, železniční stanice → Havlíčkův Brod, Dopravní terminál: EMPTY; slots 15:52 16:52(-), real 15:52; exact / within 3 / all 7 / 7 / 7; 33 min; typed 51
- Slots 13:00-19:00 with no real bus within 3 min: 212: Dopravní terminál 17:32; 212: Dopravní terminál 18:32; 212: železniční stanice 16:52; 212: železniční stanice 18:52

### 216 Přibyslav - Šlapanov,Kněžská

One bus: Přibyslav 12:42, 15:17, Kněžská 13:01, 15:36 (and 6:35 / 6:54). No interval fits; exact every 480 with two slots each way, 1 bus.

- **216**, every 480, 1 bus, window 15:30-17:30
  - Přibyslav, Bechyňovo náměstí → Šlapanov, Kněžská: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 3; 17 min; typed 221 376. Stands for the real 12:42, 15:17
  - Šlapanov, Kněžská → Přibyslav, Bechyňovo náměstí: ok; slots 15:36, real 15:36; exact / within 3 / all 2 / 2 / 3; 16 min; typed 240 395

### 221 Havlíčkův Brod - Horní Krupá

Detour version (14 Dec 2026 – 31 Jul 2027, long: modelled). One bus all afternoon: HB 13:32 → Horní Krupá, 14:00 back, 14:32 → Údolí, 15:05 back, 15:32, 16:00, 16:32, 17:05, 17:32 (M row 221/16 → 221/15 confirms 15:31 → 15:32). Circuit every 120, exact 4 legs. 12:15 / 12:55 off; 13:05 and 18:00 slots none. Path check: 17:05 from Údolí through PENNY market (card).

- **221**, every 120, 1 bus, window 15:30-17:30
  - Havlíčkův Brod, Dopravní terminál → Horní Krupá: ok; slots 15:32, real 15:32; exact / within 3 / all 3 / 3 / 6; 27 min; typed 31
  - Horní Krupá → Havlíčkův Brod, Dopravní terminál: ok; slots 16:00, real 16:00; exact / within 3 / all 2 / 2 / 5; 19 min; typed 59
  - Havlíčkův Brod, Dopravní terminál → Horní Krupá, Údolí: ok; slots 16:32, real 16:32; exact / within 3 / all 2 / 2 / 5; 32 min; typed 91
  - Horní Krupá, Údolí → Havlíčkův Brod, Dopravní terminál: ok; slots 17:05, real 17:05; exact / within 3 / all 2 / 3 / 5; 26 min; typed 4
- Slots 13:00-19:00 with no real bus within 3 min: 221: Horní Krupá 18:00; 221: Dopravní terminál 18:32; 221: Údolí 13:05

### 240 Ledeč nad Sázavou - Světlá nad Sázavou - Okrouhlice - Havlíčkův Brod

HB :12 hourly (even to Světlá žst, odd through Komenského to Ledeč); Světlá žst :11 (12:11, 13:11, 14:11, 16:11, 18:11) plus the Ledeč 14:45 through (Komenského 15:15). 240 every 60 read at Komenského: exact, 2 buses. Světlá – Ledeč: Světlá 14:04, 16:26, 18:04 and the through buses (13:48, 15:48, 17:48 at Komenského); Ledeč 13:05, 14:05, 14:45, 16:05, 17:15, 18:15: no repeating minute. 240 Ledeč every 120 (:04 / :05 even), 2 buses. Branch check SLOT-BRANCH / BRANCH and passing EACH WAY at Vilémovice: the through buses HB – Ledeč, which turn at Světlá here (card), and the Ledeč short buses at no repeating minute (13:05, 16:26, 17:15, 18:15). M rows 240 ⇄ 233 at Světlá in the morning only; 240 → 255 at Ledeč (16:12 / 16:25, 18:12 / 18:25) is another operator (ČSAD): connections.

- **240**, every 60, 2 buses, window 13:00-15:00
  - Havlíčkův Brod, Dopravní terminál → Světlá nad Sázavou, železniční stanice: ok; slots 13:12 14:12, real 13:12 14:12; exact / within 3 / all 9 / 9 / 11; 36 min; typed 11
  - Světlá nad Sázavou, železniční stanice → Havlíčkův Brod, Dopravní terminál: ok; slots 13:11 14:11, real 13:11 14:11; exact / within 3 / all 11 / 11 / 11; 37 min; typed 10
- **240 Ledeč**, every 120, 2 buses, window 13:00-15:00
  - Světlá nad Sázavou, železniční stanice → Ledeč nad Sázavou, sídliště Plácky: ok; slots 14:04, real 14:04; exact / within 3 / all 3 / 3 / 5; 33 min; typed 63
  - Ledeč nad Sázavou, sídliště Plácky → Světlá nad Sázavou, železniční stanice: ok; slots 14:05, real 13:05 14:05; exact / within 3 / all 2 / 2 / 7; 31 min; typed 64
- Slots 13:00-19:00 with no real bus within 3 min: 240: Dopravní terminál 18:12; 240: železniční stanice 17:11; 240 Ledeč: železniční stanice 16:04; 240 Ledeč: sídliště Plácky 18:05

### 241 Havlíčkův Brod - Lipnice nad Sázavou - Dolní Město - Ledeč nad Sázavou

HB :15 hourly: even to Ledeč (12:15, 14:15, 16:15), odd to Dolní Město (13:15, 15:15, 17:15). Ledeč → HB 12:27, 14:27 (Podolí), 16:32; Dolní Město → HB 12:06, 14:06, 16:06. 248 leaves Ledeč 13:33 and 15:36, before its own buses arrive (13:37, 15:38); 241 arrives 13:28 and 15:33 and no other bus does. So 241 + 248 every 120: HB :15 even, Ledeč :36 odd (13:33 is 3 early), Světlá :50 even (exact 3), Ledeč :29 even (12:27, 14:29, 16:32 within 3), 3 buses; 17:36 slot is the 248 to Dolní Město only (Step 4 EMPTY, the bus goes home). 241 Dolní Město every 120, exact, 1 bus. Path check: the 12:15 and 12:27 by the other road (card).

- **241 + 248**, every 120, 3 buses, window 12:00-18:00
  - Havlíčkův Brod, Dopravní terminál → Ledeč nad Sázavou, Husovo náměstí: ok; slots 12:15 14:15 16:15, real 12:15 14:15 16:15; exact / within 3 / all 3 / 3 / 5; 78 min; typed 74
  - Ledeč nad Sázavou, Husovo náměstí → Světlá nad Sázavou, železniční stanice: EMPTY; slots 13:36 15:36 17:36(-), real 13:33 15:36; exact / within 3 / all 1 / 2 / 4; 49 min; typed 35
  - Světlá nad Sázavou, železniční stanice → Ledeč nad Sázavou, Husovo náměstí: ok; slots 12:50 14:50 16:50, real 12:50 14:50 16:50; exact / within 3 / all 3 / 3 / 5; 48 min; typed 109
  - Ledeč nad Sázavou, Husovo náměstí → Havlíčkův Brod, Dopravní terminál: ok; slots 12:29 14:29 16:29, real 12:27 14:32 16:32; exact / within 3 / all 0 / 4 / 5; 73 min; typed 88
- **241 Dolní Město**, every 120, 1 bus, window 15:30-17:30
  - Havlíčkův Brod, Dopravní terminál → Dolní Město, pošta: ok; slots 17:15, real 17:15; exact / within 3 / all 6 / 6 / 7; 44 min; typed 14
  - Dolní Město, pošta → Havlíčkův Brod, Dopravní terminál: ok; slots 16:06, real 16:06; exact / within 3 / all 4 / 4 / 6; 39 min; typed 65
- Slots 13:00-19:00 with no real bus within 3 min: 241 + 248: Dopravní terminál 18:15; 241 + 248: Husovo náměstí 17:36; 241 + 248: železniční stanice 18:50; 241 + 248: Husovo náměstí 18:29; 241 Dolní Město: pošta 18:06

### 248 Světlá nad Sázavou - Dolní Město - Trpišovice - Ledeč nad Sázavou

On the card of 241 (241 + 248).


### 242 Světlá nad Sázavou - Lučice - Havlíčkův Brod

HB :10 hourly (12:10 to Lučice, 13:10 – 17:10 to Světlá, 16:10 to pila), Světlá 12:09, 14:16 (Bohemia, Komenského 14:18), 16:09, 18:16. At Lučice 242 ends 12:33 and 15:23 and 244 starts 12:42 and 15:24 (244 has no other afternoon trip). 242 every 240 with two slots each way (HB 13:10, 15:10; Světlá 12:09, 14:18), exact; 242 + 244 every 240, the real sequence 12:10 – 16:07, exact, 1 bus each. Step 4 FEWER on 242 + 244 Světlá → Lučice: the other trips counted there are 242's.

- **242**, every 240, 1 bus, window 15:30-17:30
  - Havlíčkův Brod, Dopravní terminál → Světlá nad Sázavou, Komenského: ok; slots 17:10, real 17:10; exact / within 3 / all 3 / 3 / 4; 41 min; typed 9 129
  - Světlá nad Sázavou, Komenského → Havlíčkův Brod, Dopravní terminál: ok; slots 16:09, real 16:09; exact / within 3 / all 2 / 4 / 7; 41 min; typed 77 188
- **242 + 244**, every 240, 1 bus, window 12:00-16:30
  - Havlíčkův Brod, Dopravní terminál → Lučice, II: ok; slots 12:10 16:10, real 12:10 16:10; exact / within 3 / all 2 / 2 / 4; 23 min; typed 189
  - Lučice, II → Okrouhlice, Olešnice: ok; slots 12:42, real 12:42; exact / within 3 / all 1 / 1 / 1; 18 min; typed 221
  - Okrouhlice, Olešnice → Havlíčkův Brod, Dopravní terminál: ok; slots 13:02, real 13:02; exact / within 3 / all 1 / 1 / 1; 25 min; typed 1
  - Havlíčkův Brod, Dopravní terminál → Světlá nad Sázavou, Komenského: ok; slots 14:10, real 14:10; exact / within 3 / all 2 / 2 / 3; 41 min; typed 69
  - Světlá nad Sázavou, Komenského → Lučice, I: FEWER; slots 15:04, real 12:09 14:19 15:04 16:09; exact / within 3 / all 1 / 1 / 8; 19 min; typed 123
  - Lučice, I → Okrouhlice, Olešnice: ok; slots 15:24, real 12:43 15:24; exact / within 3 / all 1 / 1 / 2; 17 min; typed 143
  - Okrouhlice, Olešnice → Havlíčkův Brod, Dopravní terminál: ok; slots 15:42, real 15:42; exact / within 3 / all 1 / 1 / 2; 25 min; typed 161
- Slots 13:00-19:00 with no real bus within 3 min: 242 + 244: II 16:42; 242 + 244: Olešnice 17:02; 242 + 244: Dopravní terminál 18:10

### 244 Havlíčkův Brod - Okrouhlice - Okrouhlice,Olešnice

On the card of 242 (242 + 244).


### 243 Světlá nad Sázavou - Sázavka - Habry

Habry :11 odd (13:11, 15:11 to Benetice, 17:11 to Komenského), Benetice :06 even (14:06, 16:06). Every 120, exact, 1 bus. 12:17 and 18:27 from Komenského off. Habry M rows to 229: see 229.

- **243**, every 120, 1 bus, window 15:30-17:30
  - Habry, autobusová stanice → Světlá nad Sázavou, Benetice: ok; slots 17:11, real 17:11; exact / within 3 / all 3 / 3 / 6; 42 min; typed 10
  - Světlá nad Sázavou, Benetice → Habry, autobusová stanice: ok; slots 16:06, real 16:06; exact / within 3 / all 2 / 2 / 2; 43 min; typed 65
- Slots 13:00-19:00 with no real bus within 3 min: 243: Benetice 18:06

### 246 Světlá nad Sázavou - Dolní Město - Lipnice nad Sázavou - Světlá nad Sázavou

Loops from Světlá žst 12:50, 14:24, 15:55, 17:05 (42 – 48 min), 18:03 to Lipnice. Every 90 is 4 – 15 minutes off; exact every 480 with four slots, 1 bus. Passing check ONE WAY at Bohemia: the 14:24 and 17:05 loops call there, the typed road does not (Bohemia is on 240 and 242).

- **246**, every 480, 1 bus, window 15:30-17:30
  - Světlá nad Sázavou, železniční stanice → Světlá nad Sázavou, železniční stanice: ok; slots 15:55 17:05, real 15:55 17:05; exact / within 3 / all 4 / 5 / 6; 42 min; typed 4 229 323 414

### 247 Světlá nad Sázavou - Pohleď

One bus: Komenského 13:42, 15:25 → Pohleď, back 13:54, 15:40 to the station. Through rows: 13:54 → 240 14:04 to Ledeč, 15:40 → 233 15:50 to Ledeč; once each on two lines: not modelled (card). Every 480 two slots, exact.

- **247**, every 480, 1 bus, window 15:30-17:30
  - Světlá nad Sázavou, Komenského → Pohleď: ok; slots no slot, real none; exact / within 3 / all 2 / 2 / 2; 10 min; typed 281 384. Stands for the real 13:42, 15:25
  - Pohleď → Světlá nad Sázavou, železniční stanice: ok; slots 15:40, real 15:40; exact / within 3 / all 2 / 2 / 2; 8 min; typed 293 399

### 230 Ledeč nad Sázavou - Číhošť - Leština u Světlé

M row 231 14:20 → 230 14:40 (through car), and 230 arrives Ledeč 14:07, 16:07 → 231 leaves 14:20, 16:20 (231 has no other afternoon trip). 231 + 230 every 120: loop :20 even, Leština-bound :45 even (14:40 from Podolí is 14:45 at Husovo; 16:45), back :42 odd (exact 3), 1 bus. 13:00 and 18:15 from Ledeč off. Path check: 16:45 via Vrbice (card).

- **231 + 230**, every 120, 1 bus, window 13:30-17:30
  - Ledeč nad Sázavou, Husovo náměstí → Ledeč nad Sázavou, Husovo náměstí: ok; slots 14:20 16:20, real 14:20 16:20; exact / within 3 / all 2 / 2 / 4; 20 min; typed 79
  - Ledeč nad Sázavou, Husovo náměstí → Leština u Světlé, železniční zastávka: ok; slots 14:45 16:45, real 14:45 16:45; exact / within 3 / all 2 / 2 / 7; 31 min; typed 104
  - Leština u Světlé, železniční zastávka → Ledeč nad Sázavou, Husovo náměstí: ok; slots 13:42 15:42, real 13:42 15:42; exact / within 3 / all 3 / 3 / 6; 25 min; typed 41
- Slots 13:00-19:00 with no real bus within 3 min: 231 + 230: Husovo náměstí 18:20; 231 + 230: Husovo náměstí 18:45

### 231 Ledeč nad Sázavou - Kožlí,Sechov - Ledeč nad Sázavou

On the card of 230 (231 + 230).


### 232 Světlá nad Sázavou - Vlkanov - Číhošť

One bus: Světlá 12:50, 14:50, 16:50 (then stays at Číhošť), Číhošť 13:35, 15:40. Every 120: Světlá :50 even exact, Číhošť typed :38 (13:35 and 15:40 within 3, approximate); 17:38 slot none.

- **232**, every 120, 1 bus, window 15:30-17:30
  - Světlá nad Sázavou, železniční stanice → Číhošť: ok; slots 16:50, real 16:50; exact / within 3 / all 3 / 3 / 4; 31 min; typed 109
  - Číhošť → Světlá nad Sázavou, železniční stanice: ok; slots 15:38, real 15:40; exact / within 3 / all 0 / 2 / 3; 32 min; typed 37
- Slots 13:00-19:00 with no real bus within 3 min: 232: železniční stanice 18:50; 232: Číhošť 17:38

### 233 Světlá nad Sázavou - Vlkanov - Ledeč nad Sázavou

Světlá :50 odd (13:50, 15:50; 17:50 to Pavlov), Ledeč :32 even (exact 3). Every 120, 1 bus. 240 → 233 at Světlá (13:36 / 13:50, 17:49 / 17:50) and 247 → 233 (15:48 / 15:50, M): once or twice, no pair.

- **233**, every 120, 1 bus, window 15:30-17:30
  - Světlá nad Sázavou, železniční stanice → Ledeč nad Sázavou, Husovo náměstí: ok; slots 15:50, real 15:50; exact / within 3 / all 3 / 3 / 5; 36 min; typed 49
  - Ledeč nad Sázavou, Husovo náměstí → Světlá nad Sázavou, železniční stanice: ok; slots 16:32, real 16:32; exact / within 3 / all 3 / 3 / 5; 36 min; typed 91
- Slots 13:00-19:00 with no real bus within 3 min: 233: železniční stanice 17:50; 233: Husovo náměstí 18:32

### 251 Humpolec-Herálec-Herálec,Mikulášov

ČSAD České Budějovice. Outstation (Mikulášov 4:55, 6:47 first). One bus: Humpolec 12:29 → Mikulášov, 13:09 back (motorway), 14:24 (motorway) → Mikulášov, 15:09 back; 16:13 home. Every 240 two-road circuit, exact.

- **251**, every 240, 1 bus, window 12:00-16:00
  - Humpolec, autobusové nádraží → Herálec, Mikulášov: ok; slots 12:29, real 12:29; exact / within 3 / all 1 / 1 / 3; 38 min; typed 208
  - Herálec, Mikulášov → Humpolec, autobusové nádraží: ok; slots 13:09, real 13:09; exact / within 3 / all 1 / 1 / 1; 41 min; typed 8
  - Humpolec, autobusové nádraží → Herálec, Mikulášov: ok; slots 14:24, real 14:24; exact / within 3 / all 1 / 1 / 2; 43 min; typed 83
  - Herálec, Mikulášov → Humpolec, autobusové nádraží: ok; slots 15:09, real 15:09; exact / within 3 / all 1 / 1 / 3; 37 min; typed 128
- Slots 13:00-19:00 with no real bus within 3 min: 251: autobusové nádraží 16:29; 251: Mikulášov 17:09; 251: autobusové nádraží 18:24

### 255 Ledeč nad Sázavou-Koberovice-Humpolec-Jihlava

ČSAD České Budějovice. Ledeč 12:45, 14:24 (from the Háj hospital), 16:25, 18:25; towards Ledeč from Humpolec 12:55, 14:55 and 15:55 (from Jihlava), 17:30. Every 120: Ledeč :25 even (14:24, 16:25, 18:25), Humpolec :55 even (12:55, 14:55): approximate (12:45 off 20, 16:55 none). 2 buses. Passing check ONE WAY at Husovo náměstí: 14:00 to the hospital, 15:18 from Jihlava, 17:30 (one way). Through: 255 12:45 → 260 13:35 at Humpolec (M, through car, once; Jihlavsko): not modelled.

- **255**, every 120, 2 buses, window 13:50-15:50
  - Ledeč nad Sázavou, Husovo náměstí → Humpolec, autobusové nádraží: ok; slots 14:25, real 14:24; exact / within 3 / all 2 / 3 / 6; 45 min; typed 84
  - Humpolec, autobusové nádraží → Ledeč nad Sázavou, Husovo náměstí: ok; slots 14:55, real 14:55; exact / within 3 / all 2 / 3 / 6; 52 min; typed 114
- Slots 13:00-19:00 with no real bus within 3 min: 255: autobusové nádraží 16:55; 255: autobusové nádraží 18:55

### MHD Havlíčkův Brod 1 Dopravní terminál - Havlíčkovo náměstí - Nemocnice - Ledečská - Perknov a zpět

Lines 1 and 12 share Dopravní terminál – Perknov. At Perknov 1 arrives 14:29, 15:29 and 12 leaves 14:30, 15:30; 12 arrives 14:09, 16:09 and 1 leaves 14:15, 16:15. One circuit every 60 with both ends three times: DT :12 (1), :32 (12), :52 (1); Perknov :15 (1), :30 (12), :50 (1); 2 buses. Real hits: Perknov :30 all hours, :50 all hours; DT :12 and :52 mostly. Swapped routes at the same minute (13:52 and 16:12 by 12, 13:32 and 16:32 by 1) and the missing DT 14:52, 17:12 and Perknov 15:15, 17:15 are listed on the card (Step 4 EMPTY 14:52, 15:15).

- **1 + 12**, every 60, 2 buses, window 14:00-16:00
  - Havlíčkův Brod, Dopravní terminál → Havlíčkův Brod, Perknov: ok; slots 14:12 15:12, real 14:12 15:12; exact / within 3 / all 2 / 2 / 8; 17 min; typed 11
  - Havlíčkův Brod, Perknov → Havlíčkův Brod, Dopravní terminál: ok; slots 14:30 15:30, real 14:30 15:30; exact / within 3 / all 4 / 4 / 9; 18 min; typed 29
  - Havlíčkův Brod, Dopravní terminál → Havlíčkův Brod, Perknov: EMPTY; slots 14:52(-) 15:52, real 15:52; exact / within 3 / all 6 / 6 / 6; 17 min; typed 51
  - Havlíčkův Brod, Perknov → Havlíčkův Brod, Dopravní terminál: EMPTY; slots 14:15 15:15(-), real 14:15; exact / within 3 / all 4 / 4 / 6; 16 min; typed 14
  - Havlíčkův Brod, Dopravní terminál → Havlíčkův Brod, Perknov: ok; slots 14:32 15:32, real 14:32 15:32; exact / within 3 / all 4 / 4 / 11; 17 min; typed 31
  - Havlíčkův Brod, Perknov → Havlíčkův Brod, Dopravní terminál: ok; slots 14:50 15:50, real 14:50 15:50; exact / within 3 / all 9 / 9 / 9; 16 min; typed 49
- Slots 13:00-19:00 with no real bus within 3 min: 1 + 12: Dopravní terminál 13:12; 1 + 12: Dopravní terminál 16:12; 1 + 12: Dopravní terminál 17:12; 1 + 12: Dopravní terminál 18:12; 1 + 12: Perknov 13:30; 1 + 12: Perknov 18:30; 1 + 12: Dopravní terminál 13:52; 1 + 12: Dopravní terminál 14:52; 1 + 12: Dopravní terminál 17:52; 1 + 12: Dopravní terminál 18:52; 1 + 12: Perknov 13:15; 1 + 12: Perknov 15:15; 1 + 12: Perknov 17:15; 1 + 12: Perknov 18:15; 1 + 12: Dopravní terminál 13:32; 1 + 12: Dopravní terminál 16:32; 1 + 12: Dopravní terminál 18:32; 1 + 12: Perknov 17:50; 1 + 12: Perknov 18:50

### MHD Havlíčkův Brod 12 Dopravní terminál - Havlíčkovo náměstí - Penny market - Nemocnice - Psychiatrická nemocnice - Perknov a zpět

On the card of MHD 1 (1 + 12). PENNY market shorts (13:12, 13:19, 13:48) off; passing check ONE WAY at PENNY market is those.


### MHD Havlíčkův Brod 2 Dopravní terminál - Žižkov II - Havlíčkovo náměstí - Penny market - Nový hřbitov - Perknov a zpět

DT :10 (13:10, 14:10 via Zahradnického; 15:10 via Nový hřbitov; 16:10 – 18:08 straight), Perknov :11 (13:11 – 17:11, 18:22). Every 60, 2 buses. The 14:50 is off; 22 is run by these buses (unmodelled).

- **2**, every 60, 2 buses, window 13:00-15:00
  - Havlíčkův Brod, Dopravní terminál → Havlíčkův Brod, Perknov: ok; slots 13:10 14:10, real 13:10 14:10 14:50; exact / within 3 / all 12 / 17 / 19; 33 min; typed 9
  - Havlíčkův Brod, Perknov → Havlíčkův Brod, Dopravní terminál: ok; slots 13:11 14:11, real 13:11 14:11; exact / within 3 / all 13 / 14 / 19; 31 min; typed 10
- Slots 13:00-19:00 with no real bus within 3 min: 2: Perknov 18:11

### MHD Havlíčkův Brod 3 Dopravní terminál - Havlíčkovo náměstí - Penny market - Reynkova TS - Vršovice a zpět

One bus runs 3 and 4 (3 arrives 12:02, 14:17, 16:17 and 4 leaves 12:03, 14:18, 16:18; 4 arrives 14:35, 16:35 and 3 leaves 14:57, 16:50). 3 + 4 every 120: Reynkova 14:03, 4 at 14:18 / 14:28, Vršovice 14:57 / 15:13, Reynkova 15:47, exact. 16:50 to Reynkova (the slot is 16:57 to Vršovice) and the PENNY market shorts off.

- **3 + 4**, every 120, 1 bus, window 14:00-16:00
  - Havlíčkův Brod, Reynkova TS → Havlíčkův Brod, Dopravní terminál: ok; slots 14:03, real 14:03 15:15; exact / within 3 / all 2 / 2 / 8; 14 min; typed 62
  - Havlíčkův Brod, Dopravní terminál → Havlíčkův Brod, Čechova: ok; slots 14:18, real 14:18; exact / within 3 / all 2 / 2 / 5; 10 min; typed 77
  - Havlíčkův Brod, Čechova → Havlíčkův Brod, Dopravní terminál: ok; slots 14:28, real 14:28; exact / within 3 / all 2 / 2 / 6; 7 min; typed 87
  - Havlíčkův Brod, Dopravní terminál → Havlíčkův Brod, Vršovice: ok; slots 14:57, real 14:57; exact / within 3 / all 1 / 1 / 4; 14 min; typed 116
  - Havlíčkův Brod, Vršovice → Havlíčkův Brod, Dopravní terminál: ok; slots 15:13, real 15:13; exact / within 3 / all 1 / 1 / 4; 16 min; typed 12
  - Havlíčkův Brod, Dopravní terminál → Havlíčkův Brod, Reynkova TS: ok; slots 15:47, real 14:57 15:47; exact / within 3 / all 1 / 1 / 8; 11 min; typed 46
- Slots 13:00-19:00 with no real bus within 3 min: 3 + 4: Reynkova TS 18:03; 3 + 4: Dopravní terminál 18:18; 3 + 4: Čechova 18:28; 3 + 4: Dopravní terminál 16:57; 3 + 4: Dopravní terminál 18:57; 3 + 4: Vršovice 13:13; 3 + 4: Vršovice 17:13; 3 + 4: Dopravní terminál 13:47; 3 + 4: Dopravní terminál 17:47

### MHD Havlíčkův Brod 4 Dopravní terminál - Humpolecká - Čechova - Šmolovy a zpět

On the card of MHD 3 (3 + 4).


### MHD Havlíčkův Brod 5 Dopravní terminál - Futaba - Mírovka - Průmyslová - Nový svět - Dopravní terminál

One bus for the factories: 13:57 Barum loop, 14:32 Mírovka, 15:10 Futaba, then 17:07, 18:03 Futaba. Circuit every 240 of 13:57 – 15:30, exact. Step 4 FEWER: the other legs' trips and the 17:07 / 17:16 round are counted in each leg's window.

- **5**, every 240, 1 bus, window 13:30-17:30
  - Havlíčkův Brod, Dopravní terminál → Havlíčkův Brod, Barum: FEWER; slots 13:57, real 13:57 14:32 15:10 17:07; exact / within 3 / all 1 / 1 / 15; 4 min; typed 56
  - Havlíčkův Brod, Barum → Havlíčkův Brod, Dopravní terminál: FEWER; slots 14:01, real 14:01 14:51 17:18; exact / within 3 / all 1 / 3 / 14; 8 min; typed 60
  - Havlíčkův Brod, Dopravní terminál → Havlíčkův Brod, Mírovka: ok; slots 14:32, real 14:32; exact / within 3 / all 1 / 1 / 2; 11 min; typed 91
  - Havlíčkův Brod, Mírovka → Havlíčkův Brod, Dopravní terminál: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 3; 10 min; typed 104
  - Havlíčkův Brod, Dopravní terminál → Havlíčkův Brod, Futaba: FEWER; slots 15:10, real 14:32 15:10 17:07; exact / within 3 / all 1 / 2 / 12; 7 min; typed 129
  - Havlíčkův Brod, Futaba → Havlíčkův Brod, Dopravní terminál: FEWER; slots 15:20, real 14:49 15:20 17:16; exact / within 3 / all 1 / 1 / 13; 10 min; typed 139
- Slots 13:00-19:00 with no real bus within 3 min: 5: Dopravní terminál 17:57; 5: Barum 18:01; 5: Dopravní terminál 18:32; 5: Mírovka 18:45

### MHD Havlíčkův Brod 6 Dopravní terminál - Vysočany - Termesivy a zpět

DT 12:45, 13:47, 14:49, 15:50, 17:47; Termesivy 12:54, 13:55, 14:58, 15:59, 17:54. Every 60 typed :47 / :56: every real bus within 3; no 16:47. 1 bus.

- **6**, every 60, 1 bus, window 14:40-16:40
  - Havlíčkův Brod, Dopravní terminál → Havlíčkův Brod, Termesivy: ok; slots 14:47 15:47, real 14:49 15:50; exact / within 3 / all 3 / 6 / 8; 7 min; typed 46
  - Havlíčkův Brod, Termesivy → Havlíčkův Brod, Dopravní terminál: ok; slots 14:56 15:56, real 14:58 15:59; exact / within 3 / all 0 / 6 / 8; 7 min; typed 55
- Slots 13:00-19:00 with no real bus within 3 min: 6: Dopravní terminál 16:47; 6: Dopravní terminál 18:47; 6: Termesivy 16:56; 6: Termesivy 18:56

### Not modelled

- 605022: MHD Havlíčkův Brod 22, a loop Dopravní terminál – Žižkov – Dopravní terminál at 15:44, 16:44 and 17:44 (and three in the morning). It is run by the buses of line 2 between their trips (2 arrives :42, 22 leaves :44, back :01 – :03, 2 leaves :08 – :10), and every stop of it is on line 2.

## Found in the data

- 603241 and 603193 each have two versions valid on the same dates (14652 / 8401, 6306 / 6608); their trips are identical, so the shared rule's choice does not matter.
- 603221 is read from its detour version (14 Dec 2026 – 31 Jul 2027), which wins by the version rule; two afternoon trips skip PENNY market, Pražská, Husova and Bezručova and arrive 10 minutes later.
- 603162 trip 427 (Slavíkov 11:00) runs on Tuesdays only; trip 407 (11:10) on the other workdays: 407 is read. 603163 trips 401/402 (Mon, Thu) and 411/412 (Wed, Fri) run on two days only and are not read.
- 605002 has two trips at 11:11 from Perknov (20 and 118), both on every workday; midday, off the pattern.
- 764210 writes its stops with the okres code ("Havlíčkův Brod [HB],Pleas"); the codes are dropped so they match the other lines. The town lines write Letiště, Stavba, Baštínov where the regional lines write letiště, stavba, Baštinov: unified (`stop_name_fixed`).
- Two villages are called Radostín: the one by Knyk (225) and the one by Vojnův Městec (160, 161, okres Žďár nad Sázavou); the second is named "Radostín (okres Žďár nad Sázavou)".
- No stop is merged for the pipeline (`terminus_alias` is empty).

## Not checked

- Whether the export holds every trip: `scope.json` counts come from the same export.
- Plates: no vehicle source yet. Worth checking first: 220 + 170 at Chotěboř, 241 + 248 at Ledeč, 1 + 12 at Perknov, and whether the 160 short buses run on as 162 at Ždírec.
- The bus lines in the owner's save (the export in the working folder has rail lines only).
- Guaranteed connections and timed hubs; stands.
- The sheet page: 04_roster and 06_render were not run.

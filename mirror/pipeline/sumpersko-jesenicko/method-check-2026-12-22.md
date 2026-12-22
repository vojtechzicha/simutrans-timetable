# Method check, Šumpersko · Jesenicko, 22 Dec 2026

Timetable: CIS JŘ bus export of 9 Dec 2026 (`cr-plan/data/raw/jdf/2026-12-11`), Tue 15 Dec 2026. All 42 licences of the 40 lines have a version valid on the day; every trip used runs on at least 4 of the 5 workdays (some only on school days). Read and left out because they have no workday trip in term time: 930122, 930920 and 951122 (weekends), 930228 (no timetable).

## Totals

| | Simutrans lines | rows | buses |
|---|---|---|---|
| draft of 12 Dec without MHD Zábřeh | 61 | 203 | 72 |
| now | 58 | 124 | 74 |

## One bus on two numbers

The export documents no run-on in this kraj, so each pair is judged by its own waits 12:00–20:00 and by the buses.

| Pair | Real hand-overs 12:00–20:00 | Apart, every trip typed | Joined | Choice |
|---|---|---|---|---|
| 209 → 227 at Sklené | 14:43 → 14:45, 16:14 → 16:20; nothing else ends or starts there | 2 buses | 1 bus, 3 rows, every 160; the way back carries passengers as 209 | joined |
| 213 ⇄ 230 at Staré Město | 12:36 → 12:40, 13:23 → 13:30, 14:20 → 14:35, 16:11 → 16:35, 17:08 → 17:09; only these two lines are there | 2 buses, 6 rows, all real minutes | 1 bus, 5 rows every 160, but 9 of 15 slots over 15 minutes from a real trip; on the real minutes it needs ten rows | apart; said on card 213 and under To check |
| 206 → 219 | Olšany, závod 14:19 → 14:20, Bušín 16:49 → 16:50 | 4 buses (206, 206 Štíty, 219, 219 Olpa) | 4 at best | apart (tie); one sentence on card 219 |
| 219 → 206 | Bušín 15:26 → 15:30, 18:46 → 18:47 | as above | as above | apart |
| 121 → 118 at Žulová | 13:10 → 13:25, 15:00 → 15:10, 15:52 → 16:05 | 5 buses with 119 | 3 or 4 as a ring of three lines | apart: the ring needs 118 → 119 at Vidnava, and 119 leaves there at 14:30 and 15:30, before 118 comes in (14:34, 15:39) |
| 126 → 119 at Vidnava | 14:28 → 14:30, 14:58 → 15:30 | 3 buses (126, 119) | 3 | apart (tie) |
| 118 → 126 at Vidnava | 14:34 → 14:35, 15:39 → 15:40 | 2 | 2 | apart (tie) |
| 203 → 232 (Třemešek) | bus station 14:43 → Lidická 15:50, not proved to be one bus | 2 buses | 1 bus, two typed rows and two empty runs, both trips exact | joined, so that no bus is needed for the 203 trip and Dolní Studénky – Třemešek stays |
| MHD 2 → 232 at Lidická | 15:49 → 15:50, back 16:04 → 16:05 | 2 buses | only by typing the ring every 480 | apart (once in the afternoon) |

## Stretches with fewer typed than real departures

Counted per direction between neighbouring stops, over the lines of this sheet: 57 of 1188. 52 are short by one trip, mostly the one that left before 12:00 and passes there after it; 5 by two or three, named under Reasons.

- real 1, typed 0: Brníčko, pod lipami → Kolšov, hájenka; Chromeč, náves → Vyšehoří, u kaple; Jakubovice, horní konec → Jakubovice, kostel; Jakubovice, kostel → Jakubovice, rozcestí; Kolšov, hájenka → Brníčko, pod lipami; Kolšov, hájenka → Kolšov, restaurace; Kolšov, restaurace → Kolšov, hájenka; Králíky, autobusová stanice → Králíky, Červený Potok, odbočka železniční stanice; Králíky, Červený Potok, kostel → Malá Morava, Zlatý Potok, bytovky; Králíky, Červený Potok, odbočka železniční stanice → Králíky, Červený Potok, kostel; Malá Morava, Zlatý Potok, bytovky → Malá Morava, pohostinství; Oskava, Mostkov, kaple → Oskava, Mostkov, rozcestí Václavov; Oskava, Mostkov, kaple → Oskava, Nemrlov, rozcestí Mostkov; Oskava, Mostkov, rozcestí Václavov → Oskava, Mostkov, kaple; Oskava, Nemrlov, rozcestí Mostkov → Oskava, Mostkov, kaple; Petrov nad Desnou, u konečné železniční stanice → Sobotín, škola; Písařov, Kocanda → Jakubovice, horní konec; Rapotín, samota → Rapotín, U Ptáčka; Sobotín, škola → Sobotín, koliba; Vyšehoří, u kaple → Bohutín, hasičárna
- real 2, typed 0: Sobotín, koliba → Sobotín, zdravotní středisko; Šumperk, Zábřežská samoobsluha → Šumperk, nemocnice; Šumperk, nemocnice → Šumperk, Vančurova 41
- real 3, typed 0: Jeseník, nemocnice → Jeseník, železniční stanice
- real 4, typed 3: Šumperk, rozcestí k nemocnici → Šumperk, TDK
- real 5, typed 4: Rapotín, kostel → Rapotín, pila
- real 6, typed 5: Petrov nad Desnou, u konečné železniční stanice → Sobotín, koliba; Šumperk, Husitská Jiráskovy sady → Šumperk, K. H. Máchy 20; Šumperk, Jeremenkova 17 → Šumperk, autobusová stanice; Šumperk, K. H. Máchy 20 → Šumperk, Wolkerova 16; Šumperk, Krameriova 4 → Šumperk, Jeremenkova 17; Šumperk, Nezvalova Na vyhlídce → Šumperk, Krameriova 4; Šumperk, Wolkerova 16 → Šumperk, Nezvalova Na vyhlídce
- real 7, typed 6: Bratrušov, Osíkov, rozcestí → Bratrušov, konečná; Bratrušov, konečná → Bratrušov, č. 11; Bratrušov, obchod → Bratrušov, restaurace U rychty; Bratrušov, restaurace U rychty → Šumperk, rozcestí k sanatoriu; Bratrušov, č. 11 → Bratrušov, škola; Bratrušov, škola → Bratrušov, obchod; Libina, Svazarm → Libina, náměstí; Libina, Svazarm → Libina, u kříže; Libina, náměstí → Libina, Svazarm; Libina, u Cásků → Libina, u kříže; Libina, u kříže → Libina, Svazarm; Libina, u kříže → Libina, u Cásků; Šumperk, náměstí Republiky → Šumperk, Mototechna; Šumperk, rozcestí k sanatoriu → Šumperk, náměstí Republiky
- real 8, typed 7: Libina, horní škola → Libina, u Lišáka; Libina, u Cásků → Libina, náměstí; Libina, u Lišáka → Libina, Domov důchodců
- real 9, typed 8: Libina, Domov důchodců → Libina, náměstí
- real 11, typed 10: Petrov nad Desnou, obecní úřad → Petrov nad Desnou, u konečné železniční stanice; Vlčice, obecní úřad → Javorník, autobusová stanice
- real 12, typed 10: Petrov nad Desnou, zastávka → Petrov nad Desnou, obecní úřad
- real 12, typed 11: Petrov nad Desnou, obecní úřad → Petrov nad Desnou, zastávka; Petrov nad Desnou, u konečné železniční stanice → Petrov nad Desnou, obecní úřad
- real 17, typed 16: Šumperk, nemocnice → Šumperk, rozcestí k nemocnici

Reasons: Oskava, Mostkov, kaple and Sobotín, škola are exceptions; Kolšov, hájenka and Vyšehoří have Zábřežsko lines, Zlatý Potok and Červený Potok line 951 (Orlickoústecko); the hospital loop of town line 3 has town line 4; inside Petrov nad Desnou really two or three buses leave in one minute (15:44 / 15:45, 17:45), nine different departures against ten typed; Sobotín, koliba → zdravotní středisko is the road of two trips to Vernířovice that turn aside to koliba, which the Rudoltice bus serves; Jeseník, nemocnice → railway station has line 112 from the bus station; Jakubovice, horní konec has Zábřežsko 273 and 283.

## Audits

- Step 4 (`audit-step4.md`): the interval lines bend the minutes, so their legs come out EMPTY or FEWER; each difference over 15 minutes is under To check on the page.
- `audit-branch.txt`: BRANCH flags are lines that share a road and are read at one stop: 203 (Leština, Dlouhomilov), 215 (the 13:30 goes on to Vernířovice), 220 (the 13:30 goes on to Hanušovice), 120 (Bílá Voda).
- `audit-path.txt`: none. `audit-passing.txt`: the EACH WAY lines are the interval lines; their counts are at least the real ones (table above).
- `thin_both.py` lists two lines read alone: 126 Velká Kraš railway station – Vidnava (7 / 8 real, 4 / 4 typed; line 119 runs the rest) and town line 3 at the hospital (town line 4).
- `scripts/oneway_check.py` (copy of Přerovsko) and a count over every pair of villages with a direct bus, each direction alone: what is left are single real trips by another road, each named on its card (206 by Vyšehoří and Jakubovice, 203 Brníčko – Leština, 204 Mostkov, 121 by Nová Červená Voda, 115 from Kolnovice, 215 Šumperk – Vernířovice and Rudoltice – Vernířovice, 220 Habartice – Hanušovice, 120 Vlčice 14:20) or left out with a reason (220 from Šumperk, 227 from Králíky).
- Shared roads: mean wait typed against real worked out from the real stop times, joined lines and rings too; a little longer than really on Ruda nad Moravou – Šumperk (47 against 43 minutes) and Velká Kraš – Vidnava (29 against 27), shorter on the others.
- `registers/PAK/settle_check.py --min 1` over the five sheets, the entries of this sheet. Calls: Petrov nad Desnou 25 → 21 (two real buses each at 15:43 and 17:43, the 15:30 from Šumperk that turns there and the 18:43 / 19:04 inside Petrov); Libina 34 → 32 (the 17:42 – 17:46 of 204 inside Libina, and line 325 of Olomoucko); Staré Město 11 → 10 (Chrastice and back is one row for two real trips); Jakubovice 15 → 14 (206, 12:35); Králíky 3 → 2 (227, 13:55). By direction, each one real trip: Jakubovice to Chromeč and Bludov (206, 12:35); the villages round Jindřichov from Šumperk, Vikýřovice and Rapotín (220, 11:30); Habartice and Pleče to Hanušovice (220, 13:30); Mostkov (204); Petrov from Rapotín (215, 15:30); Nová Červená Voda from Jeseník (121, 14:45); Vernířovice from Šumperk (215, 13:30); Vlčice to Javorník (120, 14:20, four minutes after another bus); Vyšehoří from Šumperk (206, 13:15); Králíky to Hanušovice (227, 13:55). Bohutín to Štíty and one trip Šumperk – Štíty are Zábřežsko lines 286 and 279.
- Trains at Velká Kraš: 126 and 119 meet those of 14:42, 15:41, 16:42 and 18:42 within 9 minutes and miss those of 17:41 and 19:41 (under To check). For that 126 and 119 leave there together at 12:50 and 18:50, the one pair `double_check` lists.
- `audit-simplify.txt`: LIMIT 0; SWITCH lists 209 + 227 and 203 + 232; the lost stops are MHD Zábřeh (now on Zábřežsko), renamed stops and the exceptions.

## Line by line

### 202 Šumperk-Ruda nad Moravou

- real out (2): 15:00 autobusová stanice → Štědrákova Lhota, konečná, 18:40 autobusová stanice → Štědrákova Lhota, konečná
- real back (3): 12:35 Štědrákova Lhota, konečná → autobusová stanice, 15:50 Štědrákova Lhota, konečná → železniční stanice, 19:35 Štědrákova Lhota, konečná → autobusová stanice
- typed 202 (every 480): autobusová stanice → Štědrákova Lhota, konečná, 45 min, 3: 15:00 18:40 19:40; offsets 99 159 359
- typed 202 (every 480): Štědrákova Lhota, konečná → autobusová stanice, 45 min, 3: 12:35 15:50 19:35; offsets 154 214 409
- left off: On the real minutes. The 12:35 from Štědrákova Lhota needs a second bus. The other way: the 12:35 at 13:20, 1 bus instead of 2.
- buses, draft: 202 every 480, 1; now: 202 every 480, 2

### 203 Šumperk-Sudkov-Leština-Brníčko-Dlouhomilov

- real out (9): 12:27 autobusová stanice → obecní úřad, 13:47 autobusová stanice → pod lipami, 14:17 autobusová stanice → kostel, 14:27 autobusová stanice → obecní úřad, 14:47 autobusová stanice → pod lipami, 15:37 autobusová stanice → obecní úřad, 16:27 autobusová stanice → u Langrů, 17:25 autobusová stanice → obecní úřad, 18:27 autobusová stanice → obecní úřad
- real back (10): 12:54 obecní úřad → autobusová stanice, 13:02 u Langrů → autobusová stanice, 13:30 rozcestí → autobusová stanice, 14:28 kostel → autobusová stanice, 14:30 pod lipami → autobusová stanice, 15:00 obecní úřad → autobusová stanice, 15:31 pod lipami → autobusová stanice, 16:17 obecní úřad → autobusová stanice, 17:55 u Langrů → autobusová stanice, 19:00 obecní úřad → autobusová stanice
- typed 203 (every 90): autobusová stanice → obecní úřad, 32 min, 6: 12:27 13:57 15:27 16:57 18:27 19:57; offsets 56
- typed 203 (every 90): obecní úřad → autobusová stanice, 33 min, 5: 13:01 14:31 16:01 17:31 19:01; offsets 0
- typed 203 Dlouhomilov (every 90): autobusová stanice → u Langrů, 48 min, 5: 13:12 14:42 16:12 17:42 19:12; offsets 11
- typed 203 Dlouhomilov (every 90): u Langrů → autobusová stanice, 37 min, 5: 12:32 14:02 15:32 17:02 18:32; offsets 61
- typed 203 + 232 (every 480): autobusová stanice → autobusová stanice, 26 min, 1: 14:17; offsets 316
- 203 + 232: autobusová stanice → Lidická krytý bazén, empty, 9 min
- left off: Every 90 on each line, so a bus every 45 minutes. The real trips from Šumperk are at most 17 minutes from a slot; back the 13:02 and the 17:55 from Dlouhomilov, the 13:30 from Brníčko and the 15:00 from Leština are 29 to 38. Every trip of the second line goes on to Dlouhomilov; really most turn at Brníčko. The other way: the real minutes, every 480 with eight times each way, 4 buses instead of 2.
- buses, draft: 203 every 240, 1; 203 Brníčko every 60, 2; 203 Dlouhomilov every 480, 1; now: 203 every 90, 1; 203 Dlouhomilov every 90, 1; 203 + 232 every 480, 1

### 204 Šumperk-Hrabišín-Libina-Oskava

- real out (6): 12:40 autobusová stanice → Třemešek, konečná, 13:50 autobusová stanice → u Cásků, 14:50 autobusová stanice → horní závod, 16:15 autobusová stanice → Třemešek, konečná, 17:10 autobusová stanice → u Cásků, 18:35 autobusová stanice → Třemešek, konečná
- real back (7): 12:50 u Cásků → autobusová stanice, 14:05 Třemešek, konečná → autobusová stanice, 14:25 u Cásků → autobusová stanice, 16:37 horní závod → autobusová stanice, 17:25 Třemešek, konečná → autobusová stanice, 17:42 u Cásků → náměstí, 19:25 Třemešek, konečná → náměstí
- typed 204 (every 80): autobusová stanice → Třemešek, konečná, 53 min, 6: 12:10 13:30 14:50 16:10 17:30 18:50; offsets 29
- typed 204 (every 80): Třemešek, konečná → autobusová stanice, 55 min, 6: 12:33 13:53 15:13 16:33 17:53 19:13; offsets 52
- left off: Every 80 to Třemešek. The real 12:40, 13:50 and 17:10 from Šumperk are 20 to 30 minutes from a slot. The trips that really turn at Libina (13:50, 17:10, back 12:50 and 14:25) run the whole road. The other way: the real minutes, every 480 with six times each way, 4 buses instead of 2.
- buses, draft: 204 every 480, 1; now: 204 every 80, 2

### 205 Šumperk-Nový Malín-Oskava

- real out (3): 14:15 autobusová stanice → č. 212, 14:50 autobusová stanice → Třemešek, konečná, 17:35 autobusová stanice → Mladoňov, náves
- real back (4): 12:35 Třemešek, konečná → autobusová stanice, 14:32 č. 212 → autobusová stanice, 15:55 Třemešek, konečná → hotel Rabštýn, 18:05 Mladoňov, náves → autobusová stanice
- typed 205 (every 480): autobusová stanice → Třemešek, konečná, 55 min, 3: 14:50 17:35 19:30; offsets 34 149 349
- typed 205 (every 480): Třemešek, konečná → autobusová stanice, 55 min, 3: 12:35 15:55 18:32; offsets 91 214 414
- left off: Every 480. The round Šumperk 14:15 – Nový Malín, č. 212 and back at 14:32 has no slot, the 18:05 from Mladoňov leaves at 18:54 and the 19:30 from Šumperk has no real bus. The other way: a second line Šumperk – Mladoňov for the 14:15 and the 17:35, +1 bus.
- buses, draft: 205 every 480, 1; now: 205 every 480, 1

### 206 Šumperk-Olšany-Bušín-Písařov-Štíty

- real out (8): 13:15 autobusová stanice → hřbitov, 13:15 autobusová stanice → náves, 13:45 autobusová stanice → závod, 13:45 autobusová stanice → závod, 14:40 autobusová stanice → hřbitov, 15:05 autobusová stanice → náměstí, 16:10 autobusová stanice → hřbitov, 18:30 autobusová stanice → náměstí
- real back (7): 12:35 škola → autobusová stanice, 13:33 náves → autobusová stanice, 14:05 hřbitov → autobusová stanice, 14:17 závod → autobusová stanice, 15:30 hřbitov → autobusová stanice, 16:25 náměstí → autobusová stanice, 18:47 hřbitov → autobusová stanice
- typed 206 (every 80): autobusová stanice → hřbitov, 39 min, 6: 12:07 13:27 14:47 16:07 17:27 18:47; offsets 26
- typed 206 (every 80): hřbitov → autobusová stanice, 33 min, 6: 12:50 14:10 15:30 16:50 18:10 19:30; offsets 69
- typed 206 Štíty (every 480): autobusová stanice → náměstí, 68 min, 2: 15:05 18:30; offsets 89 364
- typed 206 Štíty (every 480): náměstí → autobusová stanice, 55 min, 2: 12:39 16:25; offsets 218 444
- left off: Every 80 to Bušín and two trips to Štíty. The two real 13:45 from Šumperk are 18 minutes from a slot, the 18:47 from Bušín 37. No real bus leaves Šumperk at 12:07 and 17:27 or Bušín at 18:10 and 19:30. The other way: the real minutes to Bušín, every 480 with six times each way, 5 buses instead of 1.
- buses, draft: 206 every 480, 2; 206 Štíty every 480, 1; 206 + 219 Olšany every 480, 1; 206 + 219 Bušín every 480, 1; now: 206 every 80, 1; 206 Štíty every 480, 1

### 209 Šumperk-Bratrušov-Hanušovice-Malá Morava-Sklené

- real out (9): 12:40 autobusová stanice → rozcestí Habartice, 12:48 Potraviny → rozcestí Habartice, 13:20 autobusová stanice → Sklené, konečná, 14:05 autobusová stanice → Potraviny, 14:40 autobusová stanice → rozcestí Habartice, 15:10 autobusová stanice → Sklené, konečná, 16:25 autobusová stanice → Potraviny, 17:10 autobusová stanice → rozcestí Habartice, 18:25 autobusová stanice → Potraviny
- real back (8): 12:56 rozcestí Habartice → autobusová stanice, 13:26 rozcestí Habartice → Potraviny, 14:14 Potraviny → autobusová stanice, 14:44 Potraviny → autobusová stanice, 15:35 rozcestí Habartice → autobusová stanice, 17:05 Potraviny → autobusová stanice, 17:56 rozcestí Habartice → Potraviny, 19:10 Potraviny → autobusová stanice
- typed 209 (every 80): autobusová stanice → rozcestí Habartice, 44 min, 6: 12:40 14:00 15:20 16:40 18:00 19:20; offsets 59
- typed 209 (every 80): rozcestí Habartice → autobusová stanice, 45 min, 6: 12:56 14:16 15:36 16:56 18:16 19:36; offsets 75
- typed 209 + 227 (every 160): autobusová stanice → Sklené, konečná, 83 min, 3: 13:20 16:00 18:40; offsets 99
- 209 + 227: železniční stanice → autobusová stanice, empty, 38 min
- left off: Every 80 to Habartice and every 160 to Sklené. The real 14:40 and 17:10 from Šumperk are 40 and 30 minutes from a slot, the 15:10 to Sklené 50; from Sklené the 16:20 leaves at 17:25. No real bus leaves Šumperk at 16:00, 18:00 and 19:20. The other way: the real minutes, every 480 with six and two times each way, 6 buses instead of 3.
- buses, draft: 209 every 480, 1; 209 Habartice every 480, 1; 209 + 227 Sklené every 480, 1; now: 209 every 80, 2; 209 + 227 every 160, 1

### 210 Šumperk-Vikýřovice-Rejchartice

- real out (4): 12:40 autobusová stanice → konečná, 15:05 autobusová stanice → konečná, 16:35 autobusová stanice → konečná, 18:35 autobusová stanice → konečná
- real back (4): 13:05 konečná → autobusová stanice, 15:30 konečná → autobusová stanice, 17:00 konečná → autobusová stanice, 19:00 konečná → autobusová stanice
- typed 210 (every 120): autobusová stanice → konečná, 25 min, 4: 12:35 14:35 16:35 18:35; offsets 94
- typed 210 (every 120): konečná → autobusová stanice, 25 min, 4: 13:00 15:00 17:00 19:00; offsets 119
- left off: Every 120. The real 15:05 from Šumperk and the 15:30 back are 30 minutes from a slot. The other way: the real minutes, every 480 with four times each way, the same 1 bus.
- buses, draft: 210 every 480, 1; now: 210 every 120, 1

### 213 Hanušovice-Staré Město

- real out (2): 12:20 Potraviny → náměstí, 14:12 Chrastice, točna → náměstí
- real back (3): 13:30 náměstí → náměstí, 14:05 náměstí → Chrastice, točna, 16:35 náměstí → náměstí
- typed 213 (every 480): Potraviny → náměstí, 16 min, 1: 12:20; offsets 199
- typed 213 (every 480): náměstí → náměstí, 31 min, 1: 13:30; offsets 269
- typed 213 (every 480): náměstí → náměstí, 15 min, 1: 14:05; offsets 304
- typed 213 (every 480): náměstí → Potraviny, 49 min, 1: 16:35; offsets 454
- left off: On the real minutes, two lines. After the 16:35 round the 213 runs on from Staré Město to Hanušovice, where no real bus goes in the afternoon. The other way: one line of five rows every 160 for the one real bus, 1 bus instead of 2; then only the first round is near the real minutes.
- buses, draft: 213 + 230 every 480, 1; now: 213 every 480, 1

### 214 Šumperk-Vikýřovice-Hraběšice

- real out (4): 14:25 autobusová stanice → konečná, 14:55 autobusová stanice → BC MORAVA, 15:20 autobusová stanice → konečná, 17:40 autobusová stanice → konečná
- real back (4): 14:45 konečná → autobusová stanice, 15:02 BC MORAVA → autobusová stanice, 15:40 konečná → autobusová stanice, 18:00 konečná → autobusová stanice
- typed 214 (every 480): autobusová stanice → konečná, 18 min, 3: 14:25 15:20 17:40; offsets 39 324 379
- typed 214 (every 480): konečná → autobusová stanice, 17 min, 3: 14:45 15:40 18:00; offsets 59 344 399
- typed 214 BC MORAVA (every 480): autobusová stanice → BC MORAVA, 5 min, 1: 14:55; offsets 354
- typed 214 BC MORAVA (every 480): BC MORAVA → autobusová stanice, 5 min, 1: 15:02; offsets 361
- buses, draft: 214 every 480, 1; 214 BC MORAVA every 480, 1; now: 214 every 480, 1; 214 BC MORAVA every 480, 1

### 215 Šumperk-Sobotín-Rudoltice-Vernířovice

- real out (13): 12:25 autobusová stanice → škola, 13:30 autobusová stanice → Sedm Dvorů, hájenka, 14:00 autobusová stanice → kostel, 14:04 autobusová stanice → Rudoltice, Rychta, 14:47 železniční stanice → Sedm Dvorů, hájenka, 15:30 autobusová stanice → obecní úřad, 15:43 železniční stanice → Rudoltice, Rychta, 15:43 železniční stanice → Sedm Dvorů, hájenka, 16:43 železniční stanice → Rudoltice, Rychta, 17:43 železniční stanice → Rudoltice, Rychta, 17:43 železniční stanice → kostel, 18:43 železniční stanice → u konečné železniční stanice, 19:43 železniční stanice → Sedm Dvorů, hájenka
- real back (13): 12:04 u konečné železniční stanice → autobusová stanice, 13:01 škola → autobusová stanice, 14:12 Sedm Dvorů, hájenka → železniční stanice, 14:17 kostel → autobusová stanice, 14:57 Rudoltice, Rychta → železniční stanice, 15:12 Sedm Dvorů, hájenka → železniční stanice, 15:47 obecní úřad → autobusová stanice, 16:17 Rudoltice, Rychta → železniční stanice, 16:52 Sedm Dvorů, hájenka → železniční stanice, 17:17 Rudoltice, Rychta → železniční stanice, 17:57 Rudoltice, Rychta → autobusová stanice, 18:24 kostel → železniční stanice, 19:04 u konečné železniční stanice → železniční stanice
- typed 215 (every 90): autobusová stanice → Rudoltice, Rychta, 35 min, 6: 12:24 13:54 15:24 16:54 18:24 19:54; offsets 53
- typed 215 (every 90): Rudoltice, Rychta → autobusová stanice, 25 min, 5: 13:27 14:57 16:27 17:57 19:27; offsets 26
- typed 215 Vernířovice (every 480): železniční stanice → Sedm Dvorů, hájenka, 19 min, 5: 13:51 14:47 15:43 17:43 19:43; offsets 42 162 290 346 402
- typed 215 Vernířovice (every 480): Sedm Dvorů, hájenka → železniční stanice, 20 min, 5: 12:42 14:12 15:12 16:52 18:22; offsets 81 221 311 371 471
- left off: Every 90 to Rudoltice. The real 16:43 and 17:43 from the Petrov railway station to Rudoltice are about 30 minutes from a slot. The 13:30 from Šumperk to Vernířovice is a change at the station. The other way: Rudoltice on the real minutes too, every 480 with six times each way, 3 buses instead of 1.
- buses, draft: 215 Rudoltice every 480, 1; 215 Vernířovice every 480, 1; now: 215 every 90, 1; 215 Vernířovice every 480, 1

### 218 Šumperk-Rapotín-Velké Losiny

- real out (9): 12:25 autobusová stanice → Bukovice, konečná, 12:37 hotel Praděd → Horní Bohdíkov, 13:55 autobusová stanice → Horní Bohdíkov, 14:45 autobusová stanice → Bukovice, konečná, 14:57 hotel Praděd → Horní Bohdíkov, 16:00 autobusová stanice → Bukovice, konečná, 16:21 hotel Praděd → Horní Bohdíkov, 17:25 autobusová stanice → Bukovice, konečná, 18:25 autobusová stanice → Horní Bohdíkov
- real back (9): 13:00 Horní Bohdíkov → hotel Praděd, 13:05 Bukovice, konečná → autobusová stanice, 14:32 Horní Bohdíkov → autobusová stanice, 15:20 Horní Bohdíkov → hotel Praděd, 15:25 Bukovice, konečná → autobusová stanice, 16:35 Horní Bohdíkov → hotel Praděd, 16:40 Bukovice, konečná → autobusová stanice, 17:55 Bukovice, konečná → hotel Praděd, 18:57 Horní Bohdíkov → autobusová stanice
- typed 218 (every 120): autobusová stanice → Bukovice, konečná, 39 min, 4: 12:25 14:25 16:25 18:25; offsets 84
- typed 218 (every 120): Bukovice, konečná → autobusová stanice, 30 min, 4: 13:15 15:15 17:15 19:15; offsets 14
- typed 218 Horní Bohdíkov (every 90): autobusová stanice → Horní Bohdíkov, 42 min, 5: 13:09 14:39 16:09 17:39 19:09; offsets 8
- typed 218 Horní Bohdíkov (every 90): Horní Bohdíkov → autobusová stanice, 33 min, 6: 12:25 13:55 15:25 16:55 18:25 19:55; offsets 54
- left off: Every 120 to Bukovice and every 90 to Horní Bohdíkov. The real 14:45, 16:00 and 17:25 from Šumperk to Bukovice are 20 to 60 minutes from a slot; to Horní Bohdíkov the 13:55 and the 18:25 are about 45. The other way: the real minutes, every 480, 2 buses to Bukovice and 3 to Horní Bohdíkov instead of 1 and 1.
- buses, draft: 218 every 480, 1; 218 Horní Bohdíkov every 480, 1; 218 Velké Losiny every 480, 1; now: 218 every 120, 1; 218 Horní Bohdíkov every 90, 1

### 219 Šumperk-Ruda nad Moravou-Bušín-Janoušov

- real out (6): 12:15 autobusová stanice → kostel, 14:05 Alojzov, Olpa → kostel, 15:05 autobusová stanice → závod, 15:48 hřbitov → kostel, 16:25 autobusová stanice → kostel, 17:40 autobusová stanice → kostel
- real back (7): 13:27 kostel → Alojzov, Olpa, 14:20 závod → autobusová stanice, 15:17 kostel → hřbitov, 15:40 závod → autobusová stanice, 16:50 hřbitov → autobusová stanice, 17:20 kostel → autobusová stanice, 18:37 kostel → hřbitov
- typed 219 (every 120): autobusová stanice → kostel, 56 min, 4: 12:15 14:15 16:15 18:15; offsets 74
- typed 219 (every 120): kostel → autobusová stanice, 50 min, 4: 13:17 15:17 17:17 19:17; offsets 16
- typed 219 Olpa (every 480): kostel → Alojzov, Olpa, 31 min, 1: 13:27; offsets 266
- typed 219 Olpa (every 480): Alojzov, Olpa → kostel, 37 min, 1: 14:05; offsets 304
- left off: Every 120. The real 15:05 and 17:40 from Šumperk are 50 and 35 minutes from a slot, the short trips from Olšany at 14:20 and from Bušín at 16:50 about 40. The other way: the real minutes, every 480 with four times each way, 3 buses instead of 1.
- buses, draft: 206 + 219 Olšany every 480, 1; 206 + 219 Bušín every 480, 1; 219 every 480, 1; 219 Olpa every 480, 1; now: 219 every 120, 1; 219 Olpa every 480, 1

### 220 Šumperk-Jindřichov-Branná-Hanušovice

- real out (4): 13:30 železniční stanice → Potraviny, 15:30 náměstí → železniční stanice, 15:45 železniční stanice → železniční stanice, 16:35 Horní Bohdíkov → železniční stanice
- real back (3): 12:57 železniční stanice → železniční stanice, 14:50 Potraviny → náměstí, 16:10 železniční stanice → Horní Bohdíkov
- typed 220 (every 120): železniční stanice → Horní Bohdíkov, 48 min, 4: 13:45 15:45 17:45 19:45; offsets 44
- typed 220 (every 120): Horní Bohdíkov → železniční stanice, 13 min, 4: 12:35 14:35 16:35 18:35; offsets 94
- typed 220 Hanušovice (every 480): Potraviny → náměstí, 39 min, 1: 14:50; offsets 349
- typed 220 Hanušovice (every 480): náměstí → Potraviny, 24 min, 1: 15:30; offsets 389
- left off: Every 120. The real 12:57 and 13:30 from Jindřichov have the 13:45 beside them; the rounds at 17:45 and 19:45 have no real bus. The other way: only the 15:45 round, every 480, the same 1 bus; Habartice then has one bus instead of three.
- buses, draft: 220 every 480, 1; now: 220 every 120, 1; 220 Hanušovice every 480, 1

### 222 Šumperk-Bludov

- real out (3): 14:15 autobusová stanice → konečná, 15:05 autobusová stanice → konečná, 16:05 autobusová stanice → konečná
- real back (3): 14:35 konečná → autobusová stanice, 15:25 konečná → autobusová stanice, 16:25 konečná → autobusová stanice
- typed 222 (every 480): autobusová stanice → konečná, 18 min, 3: 14:15 15:05 16:05; offsets 314 364 424
- typed 222 (every 480): konečná → autobusová stanice, 18 min, 3: 14:35 15:25 16:25; offsets 334 384 444
- buses, draft: 222 every 480, 1; now: 222 every 480, 1

### 227 Hanušovice-Malá Morava-Králíky

- real out (3): 15:07 Potraviny → pošta, 17:02 železniční stanice → Vysoké Žibřidovice, točna, 18:07 železniční stanice → pošta
- real back (6): 13:55 autobusová stanice → železniční stanice, 14:45 Sklené, konečná → železniční stanice, 16:10 pošta → železniční stanice, 16:20 Sklené, konečná → železniční stanice, 17:15 Vysoké Žibřidovice, točna → Potraviny, 18:40 pošta → železniční stanice
- typed 209 + 227 (every 160): Sklené, konečná → železniční stanice, 30 min, 3: 12:05 14:45 17:25; offsets 24
- typed 227 (every 180): Potraviny → pošta, 62 min, 3: 12:07 15:07 18:07; offsets 126
- typed 227 (every 180): pošta → železniční stanice, 51 min, 3: 13:10 16:10 19:10; offsets 9
- typed 227 (every 180): železniční stanice → Vysoké Žibřidovice, točna, 13 min, 2: 14:02 17:02; offsets 61
- typed 227 (every 180): Vysoké Žibřidovice, točna → Potraviny, 9 min, 2: 14:15 17:15; offsets 74
- left off: Every 180. The real 18:40 from Malá Morava leaves at 19:10. The round at 12:07 to 14:15 has no real bus. The other way: the real minutes, every 480, 2 buses instead of 1.
- buses, draft: 209 + 227 Sklené every 480, 1; 227 every 480, 1; now: 209 + 227 every 160, 1; 227 every 180, 1

### 229 Šumperk-Nový Malín-Libina-Kamenná

- real out (3): 12:55 autobusová stanice → ŽD, 14:20 náměstí → ŽD, 15:20 autobusová stanice → ŽD
- real back (3): 14:05 ŽD → náměstí, 14:38 ŽD → autobusová stanice, 16:05 ŽD → autobusová stanice
- typed 229 (every 480): autobusová stanice → ŽD, 44 min, 1: 15:20; offsets 379
- typed 229 (every 480): ŽD → autobusová stanice, 42 min, 1: 16:05; offsets 424
- typed 229 Mladoňov (every 480): autobusová stanice → ŽD, 63 min, 1: 12:55; offsets 234
- typed 229 Mladoňov (every 480): ŽD → náměstí, 12 min, 1: 14:05; offsets 304
- typed 229 Mladoňov (every 480): náměstí → ŽD, 16 min, 1: 14:20; offsets 319
- typed 229 Mladoňov (every 480): ŽD → autobusová stanice, 57 min, 1: 14:38; offsets 337
- buses, draft: 229 every 480, 1; 229 straight every 480, 1; now: 229 every 480, 1; 229 Mladoňov every 480, 1

### 230 Staré Město-Branná

- real out (3): 12:40 náměstí → u železniční stanice, 14:35 náměstí → u železniční stanice, 17:09 náměstí → u železniční stanice
- real back (3): 13:01 u železniční stanice → náměstí, 15:50 u železniční stanice → náměstí, 17:50 u železniční stanice → náměstí
- typed 230 (every 480): náměstí → u železniční stanice, 21 min, 3: 12:40 14:35 17:09; offsets 8 219 334
- typed 230 (every 480): u železniční stanice → náměstí, 22 min, 3: 13:01 15:50 17:50; offsets 49 240 409
- left off: On the real minutes, two lines. After the 16:35 round the 213 runs on from Staré Město to Hanušovice, where no real bus goes in the afternoon. The other way: one line of five rows every 160 for the one real bus, 1 bus instead of 2; then only the first round is near the real minutes.
- buses, draft: 213 + 230 every 480, 1; now: 230 every 480, 1

### 122 Jeseník-Šumperk

- real out (3): 12:35 autobusové nádraží → autobusová stanice, 14:15 autobusové nádraží → autobusová stanice, 18:15 autobusové nádraží → autobusová stanice
- real back (3): 12:05 autobusová stanice → autobusové nádraží, 14:05 autobusová stanice → autobusové nádraží, 16:05 autobusová stanice → autobusové nádraží
- typed 122 (every 480): autobusová stanice → autobusové nádraží, 80 min, 3: 12:05 14:05 16:05; offsets 184 304 424
- typed 122 (every 480): autobusové nádraží → autobusová stanice, 80 min, 3: 12:35 14:15 18:15; offsets 74 214 314
- buses, draft: 122 every 120, 2; now: 122 every 480, 2

### 232 Šumperk-Dolní Studénky,Třemešek-Šumperk

- real out (1): 15:50 Lidická krytý bazén → Lidická krytý bazén
- typed 203 + 232 (every 480): Lidická krytý bazén → Lidická krytý bazén, 14 min, 1: 15:50; offsets 409
- 203 + 232: Lidická krytý bazén → autobusová stanice, empty, 9 min
- buses, draft: MHD Šumperk 2 + 232 every 240, 1; now: 203 + 232 every 480, 1

### MHD Šumperk 1 PVT-Jesenická,žel.st.-Temenice konečná

- real out (8): 13:40 Jesenická železniční stanice → Temenice konečná, 14:10 PVT → Temenice Hasičský dům, 14:28 PVT → Temenice konečná, 15:16 Jesenická železniční stanice → Temenice konečná, 15:36 Jesenická železniční stanice → Temenice konečná, 16:36 Jesenická železniční stanice → Temenice konečná, 17:36 Jesenická železniční stanice → Temenice konečná, 19:36 Jesenická železniční stanice → Temenice konečná
- real back (9): 12:18 Temenice konečná → PVT, 13:59 Temenice konečná → PVT, 14:30 Temenice Hasičský dům → PVT, 14:59 Temenice konečná → Jesenická železniční stanice, 15:39 Temenice konečná → Jesenická železniční stanice, 15:59 Temenice konečná → Jesenická železniční stanice, 16:59 Temenice konečná → Jesenická železniční stanice, 17:59 Temenice konečná → Jesenická železniční stanice, 19:54 Temenice konečná → Jesenická železniční stanice
- typed MHD Šumperk 1 (every 60): PVT → Temenice konečná, 30 min, 8: 12:28 13:28 14:28 15:28 16:28 17:28 18:28 19:28; offsets 27
- typed MHD Šumperk 1 (every 60): Temenice konečná → PVT, 25 min, 8: 12:59 13:59 14:59 15:59 16:59 17:59 18:59 19:59; offsets 58
- left off: Every 60. The extra trips at school time (Jesenická 14:18 and 15:16, Temenice 14:30 and 15:39) are about 20 to 30 minutes from a slot. The other way: every 30, 2 buses instead of 1.
- buses, draft: MHD Šumperk 1 every 60, 1; now: MHD Šumperk 1 every 60, 1

### MHD Šumperk 2 Lidická,krytý bazén-stadion-Domov důch.-PVT-Lidická,krytý bazén

- real out (7): 12:15 Lidická krytý bazén → Krapkova 12, 13:00 Lidická krytý bazén → Krapkova 12, 14:08 Lidická krytý bazén → Lidická krytý bazén, 15:05 Lidická krytý bazén → Lidická krytý bazén, 16:05 Lidická krytý bazén → Lidická krytý bazén, 16:50 Lidická krytý bazén → Lidická krytý bazén, 18:10 Lidická krytý bazén → Krapkova 12
- typed MHD Šumperk 2 (every 60): Lidická krytý bazén → Lidická krytý bazén, 44 min, 8: 12:05 13:05 14:05 15:05 16:05 17:05 18:05 19:05; offsets 4
- buses, draft: MHD Šumperk 2 + 232 every 240, 1; now: MHD Šumperk 2 every 60, 1

### MHD Šumperk 3 Jesenická,žel.st.-Lidická-Mototechna-Jesenická,žel.st.

- real out (11): 12:21 Jesenická železniční stanice → Jesenická železniční stanice, 13:18 Jesenická železniční stanice → Jesenická železniční stanice, 13:57 Jesenická železniční stanice → Jesenická železniční stanice, 14:25 Jesenická železniční stanice → Jesenická železniční stanice, 15:00 Jesenická železniční stanice → Jesenická železniční stanice, 15:40 Jesenická železniční stanice → Jesenická železniční stanice, 16:40 Jesenická železniční stanice → Jesenická železniční stanice, 17:15 Jesenická železniční stanice → Jesenická železniční stanice, 17:49 Jesenická železniční stanice → Jesenická železniční stanice, 19:15 Jesenická železniční stanice → Jesenická železniční stanice, 19:50 Jesenická železniční stanice → Jesenická železniční stanice
- typed MHD Šumperk 3 (every 40): Jesenická železniční stanice → Jesenická železniční stanice, 35 min, 12: 12:30 13:10 13:50 14:30 15:10 15:50 16:30 17:10 17:50 18:30 19:10 19:50; offsets 9
- buses, draft: MHD Šumperk 3 every 240, 1; now: MHD Šumperk 3 every 40, 1

### MHD Šumperk 4 aut.st.-nemocnice-hřbitov-nám.Republiky-aut.st.

- real out (5): 13:52 autobusová stanice → autobusová stanice, 14:26 autobusová stanice → autobusová stanice, 14:58 autobusová stanice → autobusová stanice, 15:38 autobusová stanice → autobusová stanice, 17:30 autobusová stanice → autobusová stanice
- typed MHD Šumperk 4 (every 90): autobusová stanice → autobusová stanice, 32 min, 5: 12:58 14:28 15:58 17:28 18:58; offsets 87
- left off: Every 90. The real 13:52, 14:58 and 15:38 are 20 to 36 minutes from a slot. The other way: the real minutes, every 480 with five times, the same 1 bus; at 14:58 it leaves in the minute it comes in.
- buses, draft: MHD Šumperk 4 every 240, 1; now: MHD Šumperk 4 every 90, 1

### MHD Šumperk 5 aut.st.-TDK

- real out (2): 13:41 autobusová stanice → TDK, 17:45 autobusová stanice → TDK
- real back (2): 14:15 TDK → autobusová stanice, 18:10 TDK → autobusová stanice
- typed MHD Šumperk 5 (every 480): autobusová stanice → TDK, 4 min, 2: 13:41 17:45; offsets 44 280
- typed MHD Šumperk 5 (every 480): TDK → autobusová stanice, 5 min, 2: 14:15 18:10; offsets 69 314
- buses, draft: MHD Šumperk 5 every 480, 1; now: MHD Šumperk 5 every 480, 1

### 111 Jeseník-Bělá pod Pradědem

- real out (7): 12:00 autobusové nádraží → konečná, 13:00 autobusové nádraží → konečná, 14:40 autobusové nádraží → konečná, 15:40 autobusové nádraží → konečná, 16:40 autobusové nádraží → konečná, 17:40 autobusové nádraží → konečná, 19:00 autobusové nádraží → konečná
- real back (7): 13:03 konečná → autobusové nádraží, 14:03 konečná → autobusové nádraží, 15:03 konečná → autobusové nádraží, 16:03 konečná → autobusové nádraží, 17:03 konečná → autobusové nádraží, 18:03 konečná → autobusové nádraží, 19:23 konečná → autobusové nádraží
- typed 111 (every 60): autobusové nádraží → konečná, 21 min, 8: 12:40 13:40 14:40 15:40 16:40 17:40 18:40 19:40; offsets 39
- typed 111 (every 60): konečná → autobusové nádraží, 22 min, 8: 12:03 13:03 14:03 15:03 16:03 17:03 18:03 19:03; offsets 2
- left off: Every 60. The real 12:00, 13:00 and 19:00 from Jeseník and the 19:23 from Bělá are 20 minutes from a slot. The other way: the real minutes, every 480 with seven times each way, 2 buses instead of 1.
- buses, draft: 111 every 60, 1; now: 111 every 60, 1

### 112 Jeseník-Jeseník,Lázně

- real out (12): 12:15 autobusové nádraží → Lázně, Priessnitz, 13:15 autobusové nádraží → Lázně, Priessnitz, 13:35 autobusové nádraží → Lázně, Priessnitz, 14:10 autobusové nádraží → Lázně, Priessnitz, 14:35 autobusové nádraží → Lázně, Priessnitz, 15:05 autobusové nádraží → Lázně, Priessnitz, 15:45 autobusové nádraží → Lázně, Priessnitz, 16:35 autobusové nádraží → Lázně, Priessnitz, 17:35 autobusové nádraží → Lázně, Priessnitz, 18:20 autobusové nádraží → Lázně, Priessnitz, 18:40 železniční stanice → Lázně, Priessnitz, 19:05 autobusové nádraží → Lázně, Priessnitz
- real back (12): 12:35 Lázně, Priessnitz → autobusové nádraží, 13:35 Lázně, Priessnitz → autobusové nádraží, 14:05 Lázně, Priessnitz → autobusové nádraží, 14:35 Lázně, Priessnitz → autobusové nádraží, 15:05 Lázně, Priessnitz → autobusové nádraží, 15:35 Lázně, Priessnitz → autobusové nádraží, 16:05 Lázně, Priessnitz → autobusové nádraží, 17:05 Lázně, Priessnitz → autobusové nádraží, 18:05 Lázně, Priessnitz → autobusové nádraží, 18:38 Lázně, Priessnitz → autobusové nádraží, 19:10 Lázně, Priessnitz → železniční stanice, 19:25 Lázně, Priessnitz → autobusové nádraží
- typed 112 (every 30): autobusové nádraží → Lázně, Priessnitz, 19 min, 16: 12:05 12:35 13:05 13:35 14:05 14:35 15:05 15:35 16:05 16:35 17:05 17:35 18:05 18:35 19:05 19:35; offsets 4
- typed 112 (every 30): Lázně, Priessnitz → autobusové nádraží, 18 min, 16: 12:05 12:35 13:05 13:35 14:05 14:35 15:05 15:35 16:05 16:35 17:05 17:35 18:05 18:35 19:05 19:35; offsets 4
- buses, draft: 112 every 120, 2; now: 112 every 30, 2

### 113 Jeseník-Lipová-lázně-Ostružná-Jindřichov

- real out (4): 13:31 autobusové nádraží → autobusové nádraží, 13:45 autobusové nádraží → železniční stanice, 14:15 autobusové nádraží → autobusové nádraží, 15:20 průmyslová zóna → autobusové nádraží
- real back (2): 14:35 železniční stanice → autobusové nádraží, 15:15 autobusové nádraží → průmyslová zóna
- typed 113 (every 480): autobusové nádraží → železniční stanice, 45 min, 1: 13:45; offsets 284
- typed 113 (every 480): železniční stanice → autobusové nádraží, 41 min, 1: 14:35; offsets 334
- typed 113 průmyslová zóna (every 480): autobusové nádraží → autobusové nádraží, 14 min, 3: 13:31 14:15 15:15; offsets 270 314 374
- buses, draft: 113 every 480, 1; 113 průmyslová zóna every 480, 1; now: 113 every 480, 1; 113 průmyslová zóna every 480, 1

### 115 Jeseník-Hradec-Nová Ves-Velké Kunětice

- real out (6): 12:48 obecní úřad → Kolnovice, u Bláhů, 13:35 autobusové nádraží → železniční stanice, 14:40 autobusové nádraží → škola, 15:00 autobusové nádraží → letiště, 16:35 autobusové nádraží → letiště, 19:48 rozcestí → rozcestí
- real back (5): 12:57 Kolnovice, u Bláhů → autobusové nádraží, 14:00 železniční stanice → autobusové nádraží, 15:30 letiště → autobusové nádraží, 15:47 škola → autobusové nádraží, 17:00 letiště → autobusové nádraží
- typed 115 (every 90): autobusové nádraží → letiště, 25 min, 6: 12:00 13:30 15:00 16:30 18:00 19:30; offsets 29
- typed 115 (every 90): letiště → autobusové nádraží, 25 min, 5: 12:30 14:00 15:30 17:00 18:30; offsets 59
- typed 115 Mikulovice (every 480): autobusové nádraží → železniční stanice, 24 min, 1: 13:35; offsets 274
- typed 115 Mikulovice (every 480): železniční stanice → autobusové nádraží, 52 min, 1: 14:00; offsets 299
- typed 115 Velké Kunětice (every 160): autobusové nádraží → škola, 45 min, 3: 12:00 14:40 17:20; offsets 19
- typed 115 Velké Kunětice (every 160): škola → autobusové nádraží, 43 min, 3: 13:07 15:47 18:27; offsets 86
- left off: Every 90 to letiště and every 160 to Velké Kunětice. No real bus leaves Jeseník for letiště at 12:00, 13:30 and 18:00 or for Velké Kunětice at 12:00 and 17:20. The real 12:57 from Kolnovice by letiště to Jeseník has no slot. The other way: the round to Mikulovice (13:35, back 14:00) left out, 1 bus fewer; then no bus runs from Mikulovice to Hradec-Nová Ves.
- buses, draft: 115 every 480, 1; 115 Mikulovice every 480, 1; 115 Velké Kunětice every 480, 1; now: 115 every 90, 1; 115 Mikulovice every 480, 1; 115 Velké Kunětice every 160, 1

### 116 Zlaté Hory-Mikulovice-Jeseník-Lipová-lázně

- real out (11): 12:30 autobusová stanice → obecní úřad, 12:35 autobusové nádraží → konečná, 12:44 autobusová stanice → konečná, 14:00 autobusová stanice → železniční stanice, 14:35 autobusové nádraží → konečná, 14:46 autobusová stanice → obchod, 16:35 autobusové nádraží → konečná, 16:49 autobusová stanice → obchod, 17:49 autobusová stanice → železniční stanice, 18:15 autobusová stanice → konečná, 19:19 autobusová stanice → rozcestí
- real back (9): 12:15 autobusové nádraží → autobusová stanice, 12:59 konečná → autobusová stanice, 14:03 konečná → autobusová stanice, 15:03 konečná → autobusová stanice, 16:05 obchod → autobusová stanice, 17:01 konečná → autobusová stanice, 18:05 obchod → autobusová stanice, 19:21 železniční stanice → autobusová stanice, 19:23 konečná → autobusové nádraží
- typed 116 (every 60): autobusová stanice → konečná, 72 min, 8: 12:46 13:46 14:46 15:46 16:46 17:46 18:46 19:46; offsets 45
- typed 116 (every 60): konečná → autobusová stanice, 77 min, 8: 12:03 13:03 14:03 15:03 16:03 17:03 18:03 19:03; offsets 2
- left off: Every 60. The real 18:15 and 19:19 from Zlaté Hory are 29 and 27 minutes from a slot, the 19:23 from Lipová 20. The 14:00 leaves at 13:46 or 14:46. The other way: the real minutes, every 480 with eight times each way, 4 buses instead of 3.
- buses, draft: 116 every 120, 2; now: 116 every 60, 3

### 117 Jeseník-Bernartice-Javorník

- real out (4): 14:30 autobusové nádraží → autobusová stanice, 15:30 autobusové nádraží → autobusová stanice, 16:00 autobusové nádraží → autobusová stanice, 19:30 autobusová stanice → autobusová stanice
- real back (5): 12:25 autobusová stanice → autobusová stanice, 13:45 autobusová stanice → autobusové nádraží, 14:35 autobusová stanice → autobusová stanice, 16:05 autobusová stanice → autobusové nádraží, 16:20 autobusová stanice → autobusová stanice
- typed 117 (every 480): autobusové nádraží → autobusová stanice, 60 min, 3: 14:30 16:00 19:00; offsets 119 329 419
- typed 117 (every 480): autobusová stanice → autobusové nádraží, 65 min, 3: 12:25 14:35 16:20; offsets 204 334 439
- left off: On the real minutes, 2 buses. The other way: every 160, 1 bus; then the 14:30 from Jeseník is 45 minutes and the 16:20 from Javorník 75 minutes from a slot.
- buses, draft: 117 every 480, 1; now: 117 every 480, 2

### 118 Jeseník-Žulová-Vidnava

- real out (6): 12:48 Nová Červená Voda, točna → náměstí, 13:25 autobusová stanice → obecní úřad, 14:05 autobusová stanice → náměstí, 15:10 autobusová stanice → náměstí, 16:05 autobusová stanice → náměstí, 19:30 autobusová stanice → náměstí
- real back (2): 12:25 náměstí → Nová Červená Voda, točna, 13:45 obecní úřad → autobusová stanice
- typed 118 (every 120): autobusová stanice → náměstí, 40 min, 4: 13:10 15:10 17:10 19:10; offsets 9
- typed 118 (every 120): náměstí → autobusová stanice, 42 min, 4: 12:10 14:10 16:10 18:10; offsets 69
- left off: Each there and back, every 80, 120 and 90. Really 121 runs six times to Žulová and once back (12:20), 118 six times towards Vidnava and twice back, 119 five times to Jeseník and twice out. Between any two villages there are as many buses as really or more, both ways, but for the 14:45 from Jeseník round by Nová Červená Voda. The other way: the real minutes with empty buses back, 11 buses instead of 5.
- buses, draft: 121 + 118 + 119 every 480, 1; 121 + 118 + 119 Nová Červená Voda every 480, 1; now: 118 every 120, 1

### 119 Jeseník-Vidnava-Velká Kraš

- real out (2): 14:45 autobusové nádraží → náměstí, 16:45 autobusové nádraží → železniční stanice
- real back (5): 13:50 náměstí → autobusové nádraží, 14:30 náměstí → autobusové nádraží, 15:30 náměstí → autobusové nádraží, 16:10 náměstí → autobusové nádraží, 17:20 železniční stanice → autobusové nádraží
- typed 119 (every 90): autobusové nádraží → železniční stanice, 53 min, 6: 12:20 13:50 15:20 16:50 18:20 19:50; offsets 49
- typed 119 (every 90): železniční stanice → autobusové nádraží, 54 min, 5: 12:50 14:20 15:50 17:20 18:50; offsets 79
- left off: Each there and back, every 80, 120 and 90. Really 121 runs six times to Žulová and once back (12:20), 118 six times towards Vidnava and twice back, 119 five times to Jeseník and twice out. Between any two villages there are as many buses as really or more, both ways, but for the 14:45 from Jeseník round by Nová Červená Voda. The other way: the real minutes with empty buses back, 11 buses instead of 5.
- buses, draft: 126 + 119 every 480, 2; 121 + 118 + 119 every 480, 1; 121 + 118 + 119 Nová Červená Voda every 480, 1; now: 119 every 90, 2

### 120 Jeseník-Javorník-Bílá Voda

- real out (10): 12:25 autobusové nádraží → autobusová stanice, 13:30 autobusová stanice → autobusová stanice, 13:35 autobusové nádraží → autobusová stanice, 14:00 autobusová stanice → léčebna, 14:20 obecní úřad → autobusová stanice, 14:35 autobusové nádraží → léčebna, 15:35 autobusové nádraží → autobusová stanice, 16:35 autobusové nádraží → léčebna, 17:35 autobusové nádraží → autobusová stanice, 19:00 autobusové nádraží → léčebna
- real back (8): 12:10 léčebna → autobusové nádraží, 13:30 autobusová stanice → autobusové nádraží, 14:10 autobusová stanice → obecní úřad, 14:30 léčebna → autobusové nádraží, 15:30 autobusová stanice → autobusové nádraží, 16:10 léčebna → autobusové nádraží, 17:32 autobusová stanice → autobusové nádraží, 18:10 léčebna → autobusová stanice
- typed 120 (every 120): autobusové nádraží → léčebna, 75 min, 4: 12:35 14:35 16:35 18:35; offsets 94
- typed 120 (every 120): léčebna → autobusové nádraží, 75 min, 4: 12:10 14:10 16:10 18:10; offsets 69
- typed 120 (every 120): autobusové nádraží → autobusová stanice, 50 min, 4: 13:35 15:35 17:35 19:35; offsets 34
- typed 120 (every 120): autobusová stanice → autobusové nádraží, 55 min, 4: 13:30 15:30 17:30 19:30; offsets 29
- typed 120 Žulová (every 480): autobusová stanice → autobusová stanice, 18 min, 1: 13:30; offsets 269
- typed 120 Žulová (every 480): autobusová stanice → autobusová stanice, 23 min, 1: 14:10; offsets 309
- left off: Every 120 in four rows. The real 19:00 from Jeseník is 25 minutes from a slot, the 14:30 from Bílá Voda 20 and the extra bus Javorník 14:00 – Bílá Voda 30. The other way: without the line from Žulová at 13:30, 1 bus fewer; Žulová – Vlčice – Javorník then has 8 buses, really 9.
- buses, draft: 120 every 120, 2; 120 Bílá Voda every 480, 2; now: 120 every 120, 3; 120 Žulová every 480, 1

### 121 Jeseník-Písečná-Žulová

- real out (8): 12:15 autobusové nádraží → autobusová stanice, 13:30 autobusové nádraží → škola, 14:00 autobusové nádraží → autobusová stanice, 14:45 autobusové nádraží → autobusová stanice, 15:35 autobusové nádraží → Národní dům, 15:45 autobusové nádraží → autobusová stanice, 17:30 autobusové nádraží → autobusová stanice, 19:00 autobusové nádraží → autobusová stanice
- real back (3): 12:10 škola → autobusové nádraží, 12:20 autobusová stanice → autobusové nádraží, 14:00 škola → autobusové nádraží
- typed 121 (every 80): autobusové nádraží → autobusová stanice, 60 min, 6: 12:10 13:30 14:50 16:10 17:30 18:50; offsets 29
- typed 121 (every 80): autobusová stanice → autobusové nádraží, 55 min, 6: 12:20 13:40 15:00 16:20 17:40 19:00; offsets 39
- left off: Each there and back, every 80, 120 and 90. Really 121 runs six times to Žulová and once back (12:20), 118 six times towards Vidnava and twice back, 119 five times to Jeseník and twice out. Between any two villages there are as many buses as really or more, both ways, but for the 14:45 from Jeseník round by Nová Červená Voda. The other way: the real minutes with empty buses back, 11 buses instead of 5.
- buses, draft: 121 + 118 + 119 every 480, 1; 121 + 118 + 119 Nová Červená Voda every 480, 1; now: 121 every 80, 2

### 124 Jeseník-Rejvíz-Zlaté Hory

- real out (7): 12:00 autobusové nádraží → autobusová stanice, 14:15 autobusová stanice → Velamos, 14:35 autobusové nádraží → Dětřichov, konečná, 15:40 autobusové nádraží → Velamos, 16:05 autobusové nádraží → Dětřichov, konečná, 17:35 autobusové nádraží → Dětřichov, konečná, 19:00 autobusové nádraží → autobusová stanice
- real back (7): 12:15 autobusová stanice → autobusové nádraží, 14:20 Velamos → autobusové nádraží, 14:45 Dětřichov, konečná → autobusové nádraží, 16:17 Dětřichov, konečná → autobusové nádraží, 16:28 Velamos → autobusová stanice, 16:35 autobusová stanice → autobusové nádraží, 17:47 Dětřichov, konečná → autobusové nádraží
- typed 124 (every 160): autobusové nádraží → Velamos, 56 min, 3: 13:00 15:40 18:20; offsets 79
- typed 124 (every 160): Velamos → autobusové nádraží, 60 min, 3: 14:38 17:18 19:58; offsets 17
- typed 124 Dětřichov (every 480): autobusové nádraží → Dětřichov, konečná, 8 min, 3: 14:35 16:05 17:35; offsets 34 334 424
- typed 124 Dětřichov (every 480): Dětřichov, konečná → autobusové nádraží, 8 min, 3: 14:45 16:17 17:47; offsets 46 344 436
- left off: Every 160. The real 12:00 and 19:00 from Jeseník leave at 13:00 and 18:20, the 14:20 from Velamos at 14:38 and the 16:35 from Zlaté Hory at 17:24. The other way: the real minutes, every 480 with three times each way, 3 buses instead of 1.
- buses, draft: 124 every 480, 1; 124 Dětřichov every 90, 1; now: 124 every 160, 1; 124 Dětřichov every 480, 1

### 125 Vidnava-Javorník

- real out (6): 13:50 autobusová stanice → Travná, konečná, 14:00 náměstí → autobusová stanice, 15:00 náměstí → autobusová stanice, 15:40 autobusová stanice → Travná, konečná, 16:28 Nové Vilémovice, konečná → autobusová stanice, 18:30 autobusová stanice → Travná, konečná
- real back (5): 12:55 autobusová stanice → náměstí, 14:00 Travná, konečná → autobusová stanice, 15:53 Travná, konečná → autobusová stanice, 16:10 autobusová stanice → Nové Vilémovice, konečná, 18:40 Travná, konečná → autobusová stanice
- typed 125 (every 480): autobusová stanice → náměstí, 45 min, 1: 12:55; offsets 234
- typed 125 (every 480): náměstí → autobusová stanice, 45 min, 1: 14:00; offsets 299
- typed 125 Travná (every 480): autobusová stanice → Travná, konečná, 10 min, 3: 13:50 15:40 18:30; offsets 89 289 399
- typed 125 Travná (every 480): Travná, konečná → autobusová stanice, 10 min, 3: 14:00 15:53 18:40; offsets 99 299 412
- typed 125 Nové Vilémovice (every 480): náměstí → autobusová stanice, 27 min, 1: 15:00; offsets 359
- typed 125 Nové Vilémovice (every 480): autobusová stanice → Nové Vilémovice, konečná, 18 min, 1: 16:10; offsets 429
- typed 125 Nové Vilémovice (every 480): Nové Vilémovice, konečná → náměstí, 45 min, 1: 16:28; offsets 447
- buses, draft: 125 every 480, 1; 125 Vidnava every 480, 1; now: 125 every 480, 1; 125 Travná every 480, 1; 125 Nové Vilémovice every 480, 1

### 126 Jeseník-Vojtovice-Žulová-Vidnava

- real out (10): 13:15 Vojtovice, rozcestí → autobusová stanice, 13:30 autobusové nádraží → náměstí, 14:00 autobusové nádraží → náměstí, 15:05 autobusová stanice → náměstí, 15:35 Vojtovice, rozcestí → autobusová stanice, 16:05 autobusová stanice → náměstí, 16:47 železniční stanice → náměstí, 17:47 železniční stanice → náměstí, 18:47 železniční stanice → náměstí, 19:47 železniční stanice → náměstí
- real back (8): 12:55 autobusová stanice → Vojtovice, rozcestí, 14:35 náměstí → autobusová stanice, 15:10 autobusová stanice → Vojtovice, rozcestí, 15:40 náměstí → autobusová stanice, 16:30 náměstí → železniční stanice, 17:00 náměstí → železniční stanice, 18:00 náměstí → železniční stanice, 19:25 náměstí → železniční stanice
- typed 126 (every 120): autobusové nádraží → náměstí, 58 min, 4: 12:00 14:00 16:00 18:00; offsets 59
- typed 126 (every 120): náměstí → autobusové nádraží, 55 min, 4: 13:00 15:00 17:00 19:00; offsets 119
- typed 126 Vojtovice (every 480): autobusová stanice → Vojtovice, rozcestí, 15 min, 2: 12:55 15:10; offsets 234 369
- typed 126 Vojtovice (every 480): Vojtovice, rozcestí → autobusová stanice, 14 min, 2: 13:15 15:35; offsets 254 394
- left off: Every 120. The real 13:30 from Jeseník and the 15:05 and 16:05 from Žulová are about 30 minutes from a slot, the 15:40 from Vidnava 40. At Velká Kraš this line and 119 meet the trains of 14:42, 15:41, 16:42 and 18:42 within 9 minutes. The bus misses the trains of 17:41 and 19:41: the next ones to Vidnava leave at 18:50 and 20:20. The other way: a shuttle Velká Kraš – Vidnava on the real minutes (16:47, 17:47, 18:47, 19:47, back 16:30, 17:00, 18:00, 19:25), every 480, +1 bus; it meets both.
- buses, draft: 126 every 480, 1; 126 Velká Kraš every 60, 1; 126 Vojtovice every 480, 1; 126 + 119 every 480, 2; now: 126 every 120, 1; 126 Vojtovice every 480, 1

### 950157 Jeseník-Šumperk-Olomouc-Brno

- real back (1): 14:30 ÚAN Zvonařka → autobusové nádraží
- typed 950157 (every 480): autobusové nádraží → ÚAN Zvonařka, 240 min, 1: 13:30; offsets 269
- typed 950157 (every 480): ÚAN Zvonařka → autobusové nádraží, 235 min, 1: 14:30; offsets 329
- buses, draft: 950157 every 480, 2; now: 950157 every 480, 2

### 950901 Jeseník-Krnov-Ostrava

- real out (1): 13:05 autobusové nádraží → Svinov, nádraží
- real back (2): 13:30 Svinov, nádraží → autobusové nádraží, 17:20 Svinov, nádraží → autobusové nádraží
- typed 950901 (every 480): autobusové nádraží → Svinov, nádraží, 180 min, 2: 13:05 15:45; offsets 244 404
- typed 950901 (every 480): Svinov, nádraží → autobusové nádraží, 185 min, 2: 13:30 17:20; offsets 19 269
- left off: On the real minutes, 3 coaches. The other way: every 240, 2 coaches; then the 7:45 from Jeseník leaves at 9:05.
- buses, draft: 950901 every 480, 1; 950901 Krnov every 480, 2; now: 950901 every 480, 3

### 950904 Jeseník-Rýmařov-Olomouc-Přerov

- real out (2): 12:45 autobusové nádraží → autobusové nádraží, 15:00 autobusové nádraží → autobusové nádraží
- real back (2): 14:10 autobusové nádraží → autobusové nádraží, 15:55 autobusové nádraží → autobusové nádraží
- typed 950904 (every 480): autobusové nádraží → autobusové nádraží, 140 min, 1: 12:45; offsets 224
- typed 950904 (every 480): autobusové nádraží → autobusové nádraží, 175 min, 1: 15:55; offsets 414
- typed 950904 Přerov (every 480): autobusové nádraží → autobusové nádraží, 180 min, 1: 15:00; offsets 359
- typed 950904 Přerov (every 480): autobusové nádraží → autobusové nádraží, 198 min, 1: 13:37; offsets 276
- buses, draft: 950904 every 480, 1; 950904 Přerov every 480, 2; now: 950904 every 480, 1; 950904 Přerov every 480, 2


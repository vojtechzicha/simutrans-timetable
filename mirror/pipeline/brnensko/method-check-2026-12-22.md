# Method check, Brno-venkov, 22 Dec 2026: simplified lines

Timetable: Tuesday 15 Dec 2026, as on 18 Dec. This file covers the lines redesigned on 22 Dec; for every other line `method-check-2026-12-18.md` stands (its writer, `authoring/write_method_check.py`, belongs to the old lines).

For each pair of ends two forms were worked out: the interval form (two rows, the longest plain interval with at least as many departures each way 12:00–20:00 as the real line) and the exact form (every 480 with the real departures). The interval form is taken from 4 trips each way on where it needs no more buses; school trips and pairs with 3 trips or fewer are exact. Short trips count for the longer line whose road they use. A through join (vehicle block, passengers stay on) keeps at most six rows.

## Summary

- 103 Simutrans lines, 163 buses → 100 lines, 173 buses. Lines over the limit 24 → 0. 55 lines are unchanged (values, stops, names, buses). Step by step: the every-480 lines simplified (165 buses), the review of 22 Dec (166), the second pass for thin lines (169), the coach 330 (172) and 312 Svatoslav (173).
- Every typed row is balanced: as many departures out as back.
- A trip is counted out or back by the order of its first and last stop along the line; departures are those of 12:00–20:00.

| Line | Real out | Real back | Typed out before → now | Typed back before → now | Buses before → now |
|---|---|---|---|---|---|
| 105 | 12 | 10 | 6 → 10 | 6 → 10 | 3 → 4 |
| 151 | 20 | 12 | 18 → 20 | 12 → 16 | 7 → 7 |
| 153 | 11 | 14 | 4 → 10 | 7 → 12 | 5 → 6 |
| 163 | 6 | 5 | 4 → 8 | 4 → 8 | 3 → 3 |
| 304 | 26 | 24 | 27 → 32 | 27 → 32 | 5 → 5 |
| 311 | 8 | 9 | 8 → 8 | 9 → 9 | 2 → 2 |
| 312 | 13 | 15 | 16 → 17 | 16 → 17 | 5 → 6 |
| 320 | 8 | 8 | 8 → 8 | 9 → 9 | 1 → 1 |
| 321 | 6 | 7 | 8 → 8 | 8 → 8 | 3 → 3 |
| 331 | 7 | 5 | 4 → 8 | 4 → 8 | 1 → 1 |
| 332 | 6 | 6 | 6 → 7 | 6 → 6 | 2 → 2 |
| 333 | 13 | 13 | 10 → 13 | 11 → 13 | 3 → 3 |
| 335 | 6 | 6 | 6 → 8 | 5 → 8 | 2 → 2 |
| 336 | 8 | 7 | 5 → 9 | 5 → 10 | 2 → 2 |
| 340 | 5 | 5 | 5 → 6 | 5 → 5 | 1 → 2 |
| 350 | 4 | 4 | 4 → 5 | 3 → 6 | 2 → 1 |
| 401 | 14 | 11 | 12 → 14 | 11 → 13 | 2 → 3 |
| 402 | 12 | 14 | 10 → 16 | 17 → 24 | 3 → 3 |
| 411 | 11 | 9 | 10 → 11 | 9 → 11 | 3 → 3 |
| 420 | 9 | 9 | 5 → 9 | 5 → 10 | 2 → 3 |
| 421 | 10 | 10 | 4 → 16 | 4 → 16 | 1 → 2 |
| 423 | 16 | 15 | 12 → 15 | 11 → 14 | 7 → 8 |
| 501 | 19 | 20 | 16 → 24 | 16 → 24 | 3 → 3 |
| 511 | 10 | 6 | 7 → 7 | 5 → 7 | 3 → 3 |
| 528 | 10 | 10 | 8 → 16 | 8 → 16 | 1 → 1 |
| 701 | 20 | 19 | 15 → 25 | 15 → 25 | 7 → 7 |
| 721330 | 1 | 2 | 0 → 2 | 0 → 2 | 0 → 3 |

Buses are those of the card; the 401 legs of the joint lines are typed departures of 401 but buses of the 423 card, 320 is on the card of 321. Fewer typed than real: one-way extras on 105 (out), numbered trips that are one run on 411 (14:11 + 14:40 + 14:49), 511 (12:58 + 13:05, 14:15 + 14:20) and 151 (13:54 + 14:08, 15:15 + 16:12), short trips folded into a longer line on 153, 312 and 423.

## Second pass: lines thinner than reality (`audit/thin_both.py`)

| Line | Every, minutes at both ends | Busiest stretch | Real each way | Typed before → now | Buses before → now |
|---|---|---|---|---|---|
| 105 | 60: Zvonařka :35, Mikulov :10; 105 Pohořelice every 480 | Pohořelice, Brněnská ⇄ Pohořelice, náměstí | 12 / 10 | 6 / 6 → 10 / 10 | 3 → 4 |
| 153 | 60: Ivančice :00, Tišnov :06; 153 Říčany every 480 | Babice u Rosic ⇄ Zbýšov, Sička | 10 / 9 | 4 / 4 → 10 / 10 | 5 → 6 |
| 163 | 60: Tišnov :08, Velká Bíteš :30 | Křoví, I ⇄ Křižínkov | 5 / 5 | 4 / 4 → 8 / 8 | 3 → 3 |
| 311 | 60: Tišnov :09, Prefa :13 | Kuřim, kulturní dům ⇄ Kuřim, poliklinika | 3 / 2 | 0 / 0 → 8 / 8 | 2 → 2 |
| 312 | 60: Tišnov :36, TE :14 | Kuřim, kulturní dům ⇄ Kuřim, poliklinika | 5 / 5 | 0 / 0 → 8 / 8 | 5 → 6 |
| 420 | 90 to Zálesná Zhoř: Zastávka 14:19, Zálesná Zhoř 15:05 | Příbram na Moravě, Brodek ⇄ Příbram na Moravě, Jednota | 11 / 11 | 5 / 5 → 15 / 14 | 2 → 3 |
| 421 | 30: Zastávka :19 :49, Lukovany :15 :45 | Babice u Rosic ⇄ Zastávka, železniční stanice | 10 / 10 | 4 / 4 → 16 / 16 | 1 → 2 |
| 501 | 501 Nebovidy 30: Ústřední hřbitov :22 :52, Nebovidy :04 :34 | Brno, Ořechovská ⇄ Brno, Rozhraní | 19 / 19 | 16 / 16 → 24 / 24 | 3 → 3 |
| 528 | 30: Židlochovice :28 :58, Blučina :17 :47 | Židlochovice, autobusová stanice ⇄ Židlochovice, sídliště | 10 / 10 | 8 / 8 → 16 / 16 | 1 → 1 |

Left, with the reason:
- 154 at Dolní Kounice, Nové Kounice and u Machových: one trip each way (Dolní Kounice 13:10, Ivančice 13:57) that drives in and out by the same road, so the tool counts it twice. The two stops stay on the list of stops without a line; a line of their own (every 480, two rows) would take one bus; the page says so under Left out.
- 302 at Kuřim, kulturní dům, poliklinika and TOS: three real trips each way go on there from the railway station. 304, 311 and 312 type 32 departures from kulturní dům to TOS, with 314 and 841314 34, for the 26 real ones of all lines, so 302 keeps its end at Kuřim, železniční stanice and its card of 18 Dec (it had been extended to TOS for one round on 22 Dec, at no bus).
- 514 at Rajhrad, hospic: two trips each way; 511 Popovice stops there.
- 610: a line of the Vyškovsko sheet, every 30 there (Sokolnice :26 and :56); here only the through trips of 151 + 610.

## Through joins (IDS JMK GTFS of 28 Sep 2026, `block_id`, the same trips on 15 Dec)

Kept unchanged: 161 + 402, 404 + 510, 423 + 401 (401 15:12 → 423 15:39, 401 16:12 → 423 16:39), 165 + 530, 151 + 610 (13:15 → 13:56), 151 + 612, 320 + 311 (18:47 → 18:55), 702 + 701 (13:14 → 13:52).
Kept, the rest cut off: 340 + 333 (four pairs, below), 401 + 423 Litostrov (401 13:55 → 423 14:14), 411 Velká Bíteš (14:11 → 14:40 → 14:49, one line number).
Switching pair that stays one line: 321 + 320 (3 buses joined, 4 apart; 4 rows). Taken apart, no block where the number changes: 423 Mohelno (423 → 401 at Javůrek, 401 → 423 at Domašov).

## Lines

### 105

Real out (12): ÚAN Zvonařka – Mikulov, žel. st. 12:55, 13:15, 14:05, 14:35, 15:05, 15:35, 16:35, 17:35, 18:35; ÚAN Zvonařka – Pohořelice, průmyslová zóna jih 13:05; Ústřední hřbitov – Pohořelice, průmyslová zóna jih 13:06; ÚAN Zvonařka – Mikulov, u parku 19:55.  
Real back (10): Mikulov, žel. st. – ÚAN Zvonařka 12:40, 13:40, 14:15, 14:45, 15:25, 16:10, 17:10, 18:10; Pohořelice, průmyslová zóna jih – Ústřední hřbitov 14:32; Pohořelice, průmyslová zóna jih – ÚAN Zvonařka 14:37.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 105 | 60 | ÚAN Zvonařka – Mikulov, žel. st., 80 min | 12:35, 13:35, 14:35, 15:35, 16:35, 17:35, 18:35, 19:35 | 12:35, 13:35, 19:35 | 3 → 3 |
|  |  | Mikulov, žel. st. – ÚAN Zvonařka, 80 min | 12:10, 13:10, 14:10, 15:10, 16:10, 17:10, 18:10, 19:10 | 12:10, 13:10, 15:10, 19:10 |  |
| 105 Pohořelice | 480 | ÚAN Zvonařka – Pohořelice, průmyslová zóna jih, 33 min | 13:05, 15:12 |  | new → 1 |
|  |  | Pohořelice, průmyslová zóna jih – ÚAN Zvonařka, 33 min | 14:37, 16:07 |  |  |

Without a slot: 12:40 Mikulov, žel. st. – ÚAN Zvonařka, 12:55 ÚAN Zvonařka – Mikulov, žel. st., 13:06 Ústřední hřbitov – Pohořelice, průmyslová zóna jih, 13:15 ÚAN Zvonařka – Mikulov, žel. st., 13:40 Mikulov, žel. st. – ÚAN Zvonařka, 14:05 ÚAN Zvonařka – Mikulov, žel. st., 14:32 Pohořelice, průmyslová zóna jih – Ústřední hřbitov, 14:45 Mikulov, žel. st. – ÚAN Zvonařka, 19:55 ÚAN Zvonařka – Mikulov, u parku.

10 trips each way on the busiest stretch do not fit a row of every 480. Every 60, 3 buses: Zvonařka :35 and Mikulov :10 are the real minutes from 14:35 and 16:10 on; both ways by Pasohlávky, Aqualand Moravia as the 14:35, 16:10 and 18:10. The shift trips to the Pohořelice industrial zone are a line of their own, 1 bus; its second round (15:12, back 16:07) stands for the real 15:05 and 15:25, whose minutes the hourly line does not have. Pohořelice – Mikulov has 10 real buses out and 8 back, typed 8 and 8: the gap is one way only, out of Brno in the afternoon. Every 45 would close it with 4 buses instead of 3.

### 151

Real out (20): Jírova – Židlochovice, žel. st. 12:15, 14:15; Jírova – Kobylnice, obecní úřad 12:45, 13:45, 14:45, 15:45, 16:15, 17:45; Sokolnice, žel. st. – Žatčany, náves 13:04, 15:34; Jírova – Sokolnice, žel. st. 13:15, 18:15; Sokolnice, žel. st. – Újezd u Brna, škola 13:54; Újezd u Brna, škola – Žatčany, náves 14:08; Jírova – Měnín, obchodní středisko 15:15, 17:15; Měnín, obchodní středisko – Židlochovice, žel. st. 16:12; Jírova – Šlapanice, Riegrova 16:45, 18:45, 19:15.  
Real back (12): Kobylnice, obecní úřad – Jírova 13:42, 14:12, 15:12, 16:12, 16:42, 18:42; Židlochovice, žel. st. – Jírova 13:56, 14:56, 16:56; Židlochovice, žel. st. – Měnín, obchodní středisko 15:31; Šlapanice, Riegrova – Jírova 17:21, 19:51.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 151 | 60 | Jírova – Židlochovice, žel. st., 75 min | 12:15, 13:15, 14:15, 15:15, 16:15, 17:15, 18:15, 19:15 |  | 1 → 3 |
|  |  | Židlochovice, žel. st. – Jírova, 75 min | 12:56, 13:56, 14:56, 15:56, 16:56, 17:56, 18:56, 19:56 | 19:56 |  |
| 151 + 610 | 480 | unchanged, 4 rows | | | 1 |
| 151 Kobylnice | 60 | unchanged, 2 rows | | | 2 |
| 151 + 612 | 480 | unchanged, 2 rows | | | 1 |

Gone: 151 Měnín (1), 151 Měnín B (1).

Without a slot: 15:31 Židlochovice, žel. st. – Měnín, obchodní středisko.

Every 60 keeps all long trips at their minute: Jírova :15 (six real trips), Židlochovice :56 (three), Kobylnice :42 (13:42, 16:42 and 18:42, which start there); 3 buses as before (exact 4). Every 90 would give enough departures on 2 buses, but every second one at the :45 of 151 Kobylnice and half of the real trips 30 minutes off. 151 + 610, 151 + 612 and 151 Kobylnice are untouched.

### 153

Real out (11): Ivančice, náměstí – Tišnov, žel. st. 12:00, 13:00, 14:00, 15:00, 16:00; Zastávka, žel. st. – Říčany 13:07; Ivančice, náměstí – Říčany 14:30, 18:00; Ivančice, náměstí – Zastávka, žel. st. 17:00, 19:00; Veverská Bítýška, náměstí – Tišnov, žel. st. 18:14.  
Real back (14): Tišnov, žel. st. – Čebín, žel. st. 12:46, 13:46; Tišnov, žel. st. – Ivančice, náměstí 13:16, 14:06, 15:16; Zastávka, žel. st. – Ivančice, náměstí 13:19, 17:19, 18:19; Říčany – Ivančice, náměstí 13:30, 15:30, 19:00; Tišnov, žel. st. – Zastávka, žel. st. 16:06; Veverské Knínice, horní konec – Zastávka, žel. st. 17:47; Tišnov, žel. st. – Veverská Bítýška, náměstí 17:51.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 153 | 60 | Ivančice, náměstí – Tišnov, žel. st., 111 min | 12:00, 13:00, 14:00, 15:00, 16:00, 17:00, 18:00, 19:00 |  | 3 → 4 |
|  |  | Tišnov, žel. st. – Ivančice, náměstí, 108 min | 12:06, 13:06, 14:06, 15:06, 16:06, 17:06, 18:06, 19:06 | 19:06 |  |
| 153 Říčany | 480 | Ivančice, náměstí – Říčany, 58 min | 14:30, 16:30 | 16:30 | new → 1 |
|  |  | Říčany – Ivančice, náměstí, 54 min | 13:30, 15:30 |  |  |
| 153 Čebín | 480 | unchanged, 4 rows | | | 1 |

Gone: 153 Zastávka (1).

Without a slot: 13:07 Zastávka, žel. st. – Říčany, 17:51 Tišnov, žel. st. – Veverská Bítýška, náměstí, 18:14 Veverská Bítýška, náměstí – Tišnov, žel. st..

9 trips out and 10 back between Ivančice and Zastávka. Every 60 with 4 buses, the number the two old lines had: every real :00 from Ivančice and :19 from Zastávka is kept. The half-hour trips 13:30, 14:30 and 15:30 Říčany – Ivančice are one bus of their own, 153 Říčany. 153 Čebín is untouched. No pair of stops has fewer departures than in reality.

### 163

Real out (6): Tišnov, žel. st. – Velká Bíteš, náměstí 13:08, 14:08, 15:08, 16:08, 18:08; Tišnov, žel. st. – Křižínkov 17:08.  
Real back (5): Velká Bíteš, náměstí – Tišnov, žel. st. 12:53, 14:25, 15:30, 16:30; Velká Bíteš, náměstí – Níhov 18:25.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 163 | 60 | Tišnov, žel. st. – Velká Bíteš, náměstí, 72 min | 12:08, 13:08, 14:08, 15:08, 16:08, 17:08, 18:08, 19:08 | 12:08, 19:08 | 3 → 3 |
|  |  | Velká Bíteš, náměstí – Tišnov, žel. st., 58 min | 12:30, 13:30, 14:30, 15:30, 16:30, 17:30, 18:30, 19:30 | 12:30, 13:30, 17:30, 19:30 |  |

Without a slot: 12:53 Velká Bíteš, náměstí – Tišnov, žel. st..

6 trips out, 5 back: every 60 with the 3 buses of before, all real minutes from Tišnov; every 90 would take 2 buses and miss most minutes. The 13:08, 14:25 and 18:25 also go round by Velká Bíteš, PBS: not typed (420 and 411 stop there).

### 304

Real out (26): Kuřim, žel. st. – Kuřim, Záhoří 12:23, 13:53; NC Královo Pole – Kuřim, Podlesí 12:23, 13:03, 13:38, 14:08, 14:38, 15:08, 15:38, 16:08, 16:38, 17:08, 17:38, 18:58; Kuřim, Díly pod sv. Jánem – Kuřim, Záhoří 14:15, 14:45, 15:45, 16:15, 16:45, 17:15, 17:45, 18:15; Královo Pole, nádraží – Kuřim, Záhoří 14:59, 18:34; NC Královo Pole – Kuřim, TOS 18:08, 19:58.  
Real back (24): Kuřim, Záhoří – Kuřim, žel. st. 12:29, 18:29; Kuřim, Podlesí – NC Královo Pole 12:55, 13:25, 14:33, 15:06, 15:38, 16:06, 16:38, 17:06, 18:03, 18:55, 19:55; Kuřim, Záhoří – NC Královo Pole 13:59; Kuřim, Podlesí – Královo Pole, nádraží 14:03, 17:36; Kuřim, Záhoří – Kuřim, Díly pod sv. Jánem 14:29, 14:59, 15:29, 15:59, 16:29, 16:59, 17:29, 17:59.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 304 | 30 | NC Královo Pole – Kuřim, Podlesí, 44 min | 12:08, 12:38, 13:08, 13:38, 14:08, 14:38, 15:08, 15:38, 16:08, 16:38, 17:08, 17:38, 18:08, 18:38, 19:08, 19:38 | 12:08, 12:38, 18:38, 19:38 | 1 → 4 |
|  |  | Kuřim, Podlesí – NC Královo Pole, 43 min | 12:06, 12:36, 13:06, 13:36, 14:06, 14:36, 15:06, 15:36, 16:06, 16:36, 17:06, 17:36, 18:06, 18:36, 19:06, 19:36 | 12:06, 12:36, 18:36, 19:36 |  |
| 304 Kuřim | 30 | unchanged, 2 rows | | | 1 |

Gone: 304 Prefa (1), 304 Královo Pole (1), 304 TE (1).

Without a slot: 12:23 NC Královo Pole – Kuřim, Podlesí.

14 trips out, 13 back: every 30, NC :08 / :38 (exact from 13:38 to 18:08), Podlesí :06 / :36 (within 3 minutes there), 4 buses as before. Both ways by Kuřim, TE and Prefa; the way back is the real 14:33 and 18:03, the way out joins the two real detours (44 minutes).

### 311

Real out (8): Tišnov, žel. st. – Kuřim, žel. st. 12:09, 14:39, 15:09, 16:09, 19:10; Tišnov, žel. st. – Kuřim, Prefa 13:09, 14:09; Tišnov, žel. st. – Kuřim, TE 17:09.  
Real back (9): Kuřim, žel. st. – Tišnov, žel. st. 12:23, 13:23, 15:23, 16:23, 17:23, 19:23; Kuřim, Prefa – Tišnov, žel. st. 14:13; Kuřim, TE – Tišnov, žel. st. 18:13; Drásov, náměstí – Tišnov, žel. st. 18:55.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 311 | 60 | Tišnov, žel. st. – Kuřim, Prefa, 31 min | 12:09, 13:09, 14:09, 15:09, 16:09, 17:09, 18:09, 19:09 | 18:09 | 2 → 2 |
|  |  | Kuřim, Prefa – Tišnov, žel. st., 32 min | 12:13, 13:13, 14:13, 15:13, 16:13, 17:13, 18:13, 19:13 |  |  |

Without a slot: 14:39 Tišnov, žel. st. – Kuřim, žel. st..

Three real trips out and two back go on to the works: with every bus to Prefa the wait of 50 minutes at Kuřim becomes 33, no bus more. TE, one trip each way, is on 304 and 312.

### 312

Real out (13): Veverská Bítýška, náměstí – Kuřim, TOS 12:13; Tišnov, žel. st. – Kuřim, TE 12:36, 16:36; Tišnov, žel. st. – Kuřim, žel. st. 13:36, 14:36, 15:06, 15:36, 17:36; Braníškov – Kuřim, žel. st. 14:28; Lažánky – Kuřim, žel. st. 16:36; Lažánky – Kuřim, TE 17:36; Tišnov, žel. st. – Kuřim, TOS 18:37; Tišnov, žel. st. – Svatoslav, obecní úřad 19:37.  
Real back (15): Kuřim, TOS – Tišnov, žel. st. 12:16; Kuřim, TOS – Braníškov 13:16; Kuřim, škola Jungmannova – Tišnov, žel. st. 13:48; Svatoslav, obecní úřad – Tišnov, žel. st. 14:00; Kuřim, TE – Tišnov, žel. st. 14:14, 18:14; Kuřim, žel. st. – Braníškov 14:53; Kuřim, žel. st. – Veverská Bítýška, náměstí 15:08; Kuřim, žel. st. – Tišnov, žel. st. 15:23, 16:23, 17:23, 19:23; Kuřim, žel. st. – Lažánky 15:53, 16:53; Kuřim, TE – Lažánky 17:44.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 312 | 60 | Tišnov, žel. st. – Kuřim, TE, 64 min | 12:36, 13:36, 14:36, 15:36, 16:36, 17:36, 18:36, 19:36 | 19:36 | 3 → 3 |
|  |  | Kuřim, TE – Tišnov, žel. st., 66 min | 12:14, 13:14, 14:14, 15:14, 16:14, 17:14, 18:14, 19:14 |  |  |
| 312 Lažánky | 60 | Kuřim, žel. st. – Braníškov, 34 min | 12:53, 13:53, 14:53, 15:53, 16:53, 17:53, 18:53, 19:53 | 12:53, 18:53, 19:53 | 2 → 2 |
|  |  | Braníškov – Kuřim, žel. st., 35 min | 12:29, 13:29, 14:29, 15:29, 16:29, 17:29, 18:29, 19:29 | 12:29, 13:29, 18:29, 19:29 |  |
| 312 Svatoslav | 480 | Svatoslav, obecní úřad – Tišnov, žel. st., 20 min | 14:00 |  | new → 1 |
|  |  | Tišnov, žel. st. – Svatoslav, obecní úřad, 19 min | 19:37 |  |  |

Without a slot: 15:08 Kuřim, žel. st. – Veverská Bítýška, náměstí.

Five real trips each way go on to TOS or TE: with every bus to TE the wait of 50 minutes at Kuřim becomes 34, no bus more; TE :14 is the minute of the real 14:14 and 18:14. Both ways by Úsuší, the road of the real 15:23 and 17:23 from Kuřim: Úsuší has a bus to Tišnov again (real 13:09, 16:09 and 18:09). 312 Lažánky runs on to Braníškov (real 13:16 and 14:53, back 14:28), 34 + 35 minutes, still 2 buses. 312 Svatoslav: the two trips Svatoslav 14:00 – Tišnov and Tišnov 19:37 – Svatoslav, exact, 1 bus. On the road Kuřim, zámek – poliklinika there are now 18 departures each way for 13 real ones, at kulturní dům towards TOS 34 for 26.

### 320

Real out (8): Čebín, žel. st. – Malhostovice, Nuzířov 12:30, 18:30; Čebín, žel. st. – Lipůvka 13:30; Sentice, obecní úřad – Malhostovice, Nuzířov 14:24, 16:24; Sentice, obecní úřad – Lipůvka 15:24, 17:24; Čebín, žel. st. – Drásov, kostel 19:30.  
Real back (8): Malhostovice, Nuzířov – Čebín, žel. st. 13:12, 15:12, 17:12; Lipůvka – Čebín, žel. st. 14:06, 16:06, 18:06; Malhostovice, Nuzířov – Drásov, náměstí 18:47; Drásov, kostel – Sentice, obecní úřad 19:54.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 320 + 311 | 480 | unchanged, 3 rows | | | 1 |

Without a slot: 19:54 Drásov, kostel – Sentice, obecní úřad.

On the card of 321. 320 + 311 is untouched.

### 321

Real out (6): Čebín, žel. st. – Skalička, chaloupky 13:00, 14:00, 15:00, 16:00, 17:00, 18:00.  
Real back (7): Skalička, chaloupky – Čebín, žel. st. 12:07, 18:37; Skalička, chaloupky – Sentice, obecní úřad 13:37, 14:37, 15:37, 16:37, 17:37.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 321 + 320 | 60 | Čebín, žel. st. – Skalička, chaloupky, 21 min | 12:00, 13:00, 14:00, 15:00, 16:00, 17:00, 18:00, 19:00 | 12:00, 19:00 | 3 → 3 |
|  |  | Skalička, chaloupky – Sentice, obecní úřad, 27 min | 12:37, 13:37, 14:37, 15:37, 16:37, 17:37, 18:37, 19:37 | 12:37, 19:37 |  |
|  |  | Sentice, obecní úřad – Lipůvka, 27 min | 12:24, 13:24, 14:24, 15:24, 16:24, 17:24, 18:24, 19:24 | (trips of 320) |  |
|  |  | Lipůvka – Čebín, žel. st., 22 min | 12:06, 13:06, 14:06, 15:06, 16:06, 17:06, 18:06, 19:06 | (trips of 320) |  |

Without a slot: 12:07 Skalička, chaloupky – Čebín, žel. st..

A switching pair (no vehicle block at Sentice or Čebín in the feed of 28 Sep) that saves a bus: joined 3, apart 4. With every 320 run to Lipůvka, one stop past Malhostovice, Nuzířov, the round is the same every hour: 4 rows instead of 8, all at the real minutes, so it stays one line.

### 331

Real out (7): Tišnov, žel. st. – Tišnov, Pejškov 12:47, 14:57, 15:57, 16:57, 17:57, 19:57; Tišnov, žel. st. – Deblín, ZD 13:57.  
Real back (5): Tišnov, Pejškov – Tišnov, žel. st. 13:10, 15:40, 17:20, 18:20; Deblín, ZD – Tišnov, žel. st. 14:41.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 331 | 60 | Tišnov, žel. st. – Tišnov, Pejškov, 21 min | 12:57, 13:57, 14:57, 15:57, 16:57, 17:57, 18:57, 19:57 | 18:57 | 1 → 1 |
|  |  | Tišnov, Pejškov – Tišnov, žel. st., 21 min | 12:20, 13:20, 14:20, 15:20, 16:20, 17:20, 18:20, 19:20 | 12:20, 14:20, 15:20, 16:20, 19:20 |  |

Without a slot: 14:41 Deblín, ZD – Tišnov, žel. st., 15:40 Tišnov, Pejškov – Tišnov, žel. st..

7 trips out, 5 back: every 60, 1 bus (exact 3). The branch to Deblín, one trip each way, is not typed: Deblín, ZD, obecní úřad and Pod cihelnou are on 312 (from Tišnov, hourly) and 411.

### 332

Real out (6): Tišnov, žel. st. – Lomnice, náměstí 12:36; Tišnov, žel. st. – Hluboké Dvory 13:36, 16:36; Tišnov, žel. st. – Rašov, hostinec 14:36, 18:06; Tišnov, žel. st. – Bukovice, rozcestí 1.0 15:36.  
Real back (6): Lomnice, škola – Tišnov, žel. st. 13:32; Hluboké Dvory – Tišnov, žel. st. 14:29, 17:29; Rašov, hostinec – Tišnov, žel. st. 15:55, 18:55; Bukovice, rozcestí 1.0 – Hluboké Dvory 16:14.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 332 | 90 | Tišnov, žel. st. – Rašov, hostinec, 38 min | 12:06, 13:36, 15:06, 16:36, 18:06, 19:36 | 12:06, 15:06, 19:36 | 1 → 1 |
|  |  | Rašov, hostinec – Tišnov, žel. st., 38 min | 12:52, 14:22, 15:52, 17:22, 18:52 | 12:52 |  |
| 332 Lomnice | 480 | Tišnov, žel. st. – Lomnice, náměstí, 54 min | 12:36 |  | new → 1 |
|  |  | Lomnice, škola – Tišnov, žel. st., 37 min | 13:32 |  |  |

Gone: 332 Bukovice (1).

Without a slot: 14:36 Tišnov, žel. st. – Rašov, hostinec, 15:36 Tišnov, žel. st. – Bukovice, rozcestí 1.0, 16:14 Bukovice, rozcestí 1.0 – Hluboké Dvory.

Without the school trip to Lomnice 5 trips each way: every 90, 1 bus (exact 3). TIS :06 / :36 keeps the 13:36, 16:36 and 18:06; Rašov leaves 3 minutes before the real 15:55 and 18:55. The way back by Unín and Hluboké Dvory is the road of the real 16:14 from Bukovice and of the 14:29 and 17:29 from Hluboké Dvory. Lomnice: a school trip (it starts at Lomnice, škola), exact.

### 333

Real out (13): Tišnov, žel. st. – Lomnice, náměstí 12:07, 12:37, 13:37, 14:37, 15:37, 17:07, 18:07, 19:39; Tišnov, žel. st. – Osiky, točna 13:07, 14:07, 15:07, 16:07, 18:39.  
Real back (13): Osiky, točna – Tišnov, žel. st. 12:03, 14:15, 15:11, 16:05, 17:35; Lomnice, náměstí – Tišnov, žel. st. 12:19, 13:30, 14:05, 15:05, 16:00, 17:00, 17:30, 19:00.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 333 | 480 | Tišnov, žel. st. – Osiky, točna, 48 min | 13:07, 14:07, 15:07, 16:07, 18:39 |  | 2 → 2 |
|  |  | Osiky, točna – Tišnov, žel. st., 46 min | 12:03, 14:15, 15:11, 16:05, 17:35 |  |  |
| 333 Lomnice | 480 | unchanged, 2 rows | | | 1 |

Without a slot: 12:19 Lomnice, náměstí – Tišnov, žel. st., 12:37 Tišnov, žel. st. – Lomnice, náměstí, 13:30 Lomnice, náměstí – Tišnov, žel. st., 19:39 Tišnov, žel. st. – Lomnice, náměstí.

Two trips that had no slot are typed, Tišnov 18:39 and Osiky 12:03, still 2 buses. 333 Lomnice is untouched. No pair of stops has fewer departures than in reality.

### 335

Real out (6): Tišnov, žel. st. – Dolní Rožínka, aut. st. 13:06, 14:36, 16:36, 18:36; Tišnov, žel. st. – Drahonín 15:36, 17:36.  
Real back (6): Dolní Rožínka, aut. st. – Tišnov, žel. st. 12:35, 13:35, 14:35, 16:28, 18:35; Drahonín – Tišnov, žel. st. 16:04.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 335 | 60 | Tišnov, žel. st. – Dolní Rožínka, aut. st., 43 min | 12:36, 13:36, 14:36, 15:36, 16:36, 17:36, 18:36, 19:36 | 12:36, 13:36, 19:36 | 1 → 2 |
|  |  | Dolní Rožínka, aut. st. – Tišnov, žel. st., 54 min | 12:35, 13:35, 14:35, 15:35, 16:35, 17:35, 18:35, 19:35 | 17:35, 19:35 |  |

Gone: 335 Dolní Rožínka (1).

Without a slot: 13:06 Tišnov, žel. st. – Dolní Rožínka, aut. st..

6 trips each way with those that turn at Drahonín: every 60, 2 buses (exact 4), at the minutes the real trips keep. Every 90 would need the same 2 buses and miss most of them. The way back runs by Bukov, Moravecké Pavlovice (only the 14:35 calls there) and Drahonín (the others): 54 minutes, 8 more than any real trip.

### 336

Real out (8): Tišnov, žel. st. – Strážek 13:08, 14:38, 16:38, 18:38; Tišnov, žel. st. – Skryje 13:38, 15:38, 17:38; Tišnov, žel. st. – Dolní Loučky, škola 19:38.  
Real back (7): Vratislávka – Tišnov, žel. st. 12:21; Strážek – Tišnov, žel. st. 12:41, 14:41, 15:41, 19:41; Skryje – Tišnov, žel. st. 14:02, 16:37.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 336 | 90 | Tišnov, žel. st. – Strážek, 37 min | 13:08, 14:38, 16:08, 17:38, 19:08 | 16:08, 17:38, 19:08 | 1 → 1 |
|  |  | Strážek – Tišnov, žel. st., 40 min | 12:21, 13:51, 15:21, 16:51, 18:21, 19:51 | 13:51, 15:21, 16:51, 18:21 |  |
| 336 Skryje | 120 | Tišnov, žel. st. – Skryje, 23 min | 13:38, 15:38, 17:38, 19:38 |  | 1 → 1 |
|  |  | Skryje – Tišnov, žel. st., 24 min | 12:04, 14:04, 16:04, 18:04 | 12:04, 16:04, 18:04 |  |

Without a slot: 12:41 Strážek – Tišnov, žel. st., 14:41 Strážek – Tišnov, žel. st., 15:41 Strážek – Tišnov, žel. st., 16:37 Skryje – Tišnov, žel. st., 16:38 Tišnov, žel. st. – Strážek, 18:38 Tišnov, žel. st. – Strážek.

Strážek: 5 trips out with the 19:38 to Dolní Loučky, škola, 5 back with the 12:21 from Vratislávka: every 90, 1 bus (exact 3). Skryje every 120 at the real :38, 1 bus. No pair of stops has fewer departures than in reality.

### 340

Real out (5): Lomnice, škola – Doubravník, náměstí 13:28; Doubravník, náměstí – Pernštejnské Jestřabí, Maňová 14:38; Lomnice, náměstí – Běleč, Křeptov 15:30, 16:30, 18:30.  
Real back (5): Běleč, Křeptov – Lomnice, náměstí 12:02, 16:12, 16:50, 18:50; Pernštejnské Jestřabí, Maňová – Lomnice, náměstí 14:56.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 340 + 333 | 120 | Běleč, Křeptov – Lomnice, náměstí, 17 min | 12:42, 14:42, 16:42, 18:42 | 12:42, 14:42 | 1 → 1 |
|  |  | Lomnice, náměstí – Tišnov, žel. st., 21 min | 13:00, 15:00, 17:00, 19:00 | (trips of 333) |  |
|  |  | Tišnov, žel. st. – Lomnice, náměstí, 22 min | 13:59, 15:59, 17:59, 19:59 | (trips of 333) |  |
|  |  | Lomnice, náměstí – Běleč, Křeptov, 18 min | 12:22, 14:22, 16:22, 18:22 | 12:22, 14:22 |  |
| 340 Maňová | 480 | Lomnice, náměstí – Doubravník, náměstí, 29 min | 13:30 |  | new → 1 |
|  |  | Doubravník, náměstí – Pernštejnské Jestřabí, Maňová, 5 min | 14:38 |  |  |
|  |  | Pernštejnské Jestřabí, Maňová – Lomnice, náměstí, 33 min | 14:56 |  |  |

Without a slot: 12:02 Běleč, Křeptov – Lomnice, náměstí, 15:30 Lomnice, náměstí – Běleč, Křeptov, 16:12 Běleč, Křeptov – Lomnice, náměstí.

The through line (block pairs 340/8 → 333/28, 340/14 → 333/44, 333/49 → 340/15, 340/16 → 333/52) every 120: 1 bus (exact 2), 4 rows, passengers stay on at Lomnice both ways. Both ways by Synalov, the road of the 12:02 and 16:12, so Běleč leaves at :42 and Tišnov at :59, 8 minutes before the real trips and clear of 333. Maňová, one trip, exact with 3 rows: the bus waits at Doubravník from 13:59 to 14:38.

### 350

Real out (4): Řikonín, žel. st. – Milešín 13:05, 15:45, 17:45; Řikonín, žel. st. – Borovník 14:55.  
Real back (4): Milešín – Řikonín, žel. st. 12:31, 13:48, 16:38; Borovník – Řikonín, žel. st. 15:24.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 350 | 90 | Řikonín, žel. st. – Milešín, 43 min | 13:05, 14:35, 16:05, 17:35, 19:05 | 14:35, 16:05, 19:05 | 2 → 1 |
|  |  | Milešín – Řikonín, žel. st., 41 min | 12:20, 13:50, 15:20, 16:50, 18:20, 19:50 | 15:20, 18:20, 19:50 |  |

Without a slot: 14:55 Řikonín, žel. st. – Borovník, 15:24 Borovník – Řikonín, žel. st., 15:45 Řikonín, žel. st. – Milešín.

4 trips each way with the one to Borovník: every 90, 1 bus (exact 2); every 120 would do for the count but not at Rojetín. Out as the 13:05; back by Heřmanov as the 12:31 to the Vidonín road junction, then by Borovník as the 16:38.

### 401

Real out (14): Nemocnice Bohunice – Velká Bíteš, náměstí 12:42, 14:12, 14:42, 15:42, 16:42, 17:42, 18:42, 19:42; Nemocnice Bohunice – Velká Bíteš, PBS 13:42; Ostrovačice, náměstí Viléma Mrštíka – Domašov 13:55; Nemocnice Bohunice – Domašov 15:12, 16:12, 17:12, 18:12.  
Real back (11): Velká Bíteš, náměstí – Nemocnice Bohunice 12:34, 13:34, 15:34, 16:34, 17:34, 19:34; Javůrek – Nemocnice Bohunice 13:15, 14:15, 15:15, 16:15; Velká Bíteš, PBS – Nemocnice Bohunice 14:27.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 401 | 60 | unchanged, 2 rows | | | 2 |
| 401 Javůrek | 480 | Nemocnice Bohunice – Javůrek, 27 min | 14:12, 17:12, 18:12 |  | new → 1 |
|  |  | Javůrek – Nemocnice Bohunice, 28 min | 13:15, 16:15, 17:41 | 17:41 |  |

Without a slot: none.

401 every 60 is untouched. 401 Javůrek has 3 trips each way beside 423 + 401: exact form. With the way back 17:41 one bus is enough. The 14:12 really goes to Velká Bíteš: here it ends at Javůrek.

### 402

Real out (12): Nemocnice Bohunice – Říčany 13:07, 14:32, 15:32, 16:32, 18:32; Nemocnice Bohunice – Veverské Knínice, horní konec 13:32, 14:02, 15:02, 16:02, 17:02, 17:32, 19:07.  
Real back (14): Veverské Knínice, horní konec – Nemocnice Bohunice 13:17, 14:17, 15:17, 15:47, 18:18; Troubsko, Veselka – Nemocnice Bohunice 14:23, 15:23, 16:23, 17:23, 18:23; Říčany – Nemocnice Bohunice 14:58, 16:28, 17:28, 18:58.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 402 | 60 | Nemocnice Bohunice – Veverské Knínice, horní konec, 34 min | 12:02, 13:02, 14:02, 15:02, 16:02, 17:02, 18:02, 19:02 | 12:02, 18:02 | 1 → 2 |
|  |  | Veverské Knínice, horní konec – Nemocnice Bohunice, 41 min | 12:17, 13:17, 14:17, 15:17, 16:17, 17:17, 18:17, 19:17 | 12:17, 19:17 |  |
| 402 Říčany | 60 | Nemocnice Bohunice – Říčany, 23 min | 12:32, 13:32, 14:32, 15:32, 16:32, 17:32, 18:32, 19:32 | 12:32, 19:32 | 1 → 1 |
|  |  | Říčany – Nemocnice Bohunice, 21 min | 12:58, 13:58, 14:58, 15:58, 16:58, 17:58, 18:58, 19:58 | 12:58, 13:58, 16:58, 17:58, 19:58 |  |

Gone: 402 Veverské Knínice (1).

Without a slot: none.

Interval: 7 + 5 out, 5 + 4 back; every 60 to each end gives 8 + 8 on 3 buses, the exact form 4. At Říčany the two make every 30, the pattern of the real 13:32 to 17:32. Every 90 to Říčany would also do for the count, but not at the real :32, and saves no bus. Roads: out by Omice, Kývalka to Veverské Knínice (4 of 7 real) and by the Automotodrom to Říčany (3 of 5); back by the Automotodrom, Masarykův okruh and Tribuna B (the 15:17, the only service of those two stops) and by Kývalka from Říčany.

### 411

Real out (11): Svatoslav, obecní úřad – Deblín, Pod cihelnou 12:43, 13:13, 15:13, 15:43, 16:43, 19:58; Velká Bíteš, škola – Svatoslav, obecní úřad 12:50; Velká Bíteš, PBS – Svatoslav, obecní úřad 14:11; Svatoslav, obecní úřad – Křoví, II 14:40; Křoví, II – Deblín, Pod cihelnou 14:49; Velká Bíteš, náměstí – Deblín, Pod cihelnou 18:22.  
Real back (9): Deblín, Pod cihelnou – Svatoslav, obecní úřad 13:01, 13:51, 15:01, 15:21, 16:01, 19:01; Svatoslav, obecní úřad – Velká Bíteš, PBS 13:15; Deblín, Pod cihelnou – Velká Bíteš, náměstí 17:01; Deblín, obecní úřad – Velká Bíteš, náměstí 17:52.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 411 | 60 | Svatoslav, obecní úřad – Deblín, Pod cihelnou, 8 min | 12:43, 13:43, 14:43, 15:43, 16:43, 17:43, 18:43, 19:43 | 13:43, 14:43, 17:43, 18:43, 19:43 | 1 → 1 |
|  |  | Deblín, Pod cihelnou – Svatoslav, obecní úřad, 9 min | 12:01, 13:01, 14:01, 15:01, 16:01, 17:01, 18:01, 19:01 | 12:01, 17:01, 18:01 |  |
| 411 Velká Bíteš | 480 | Velká Bíteš, PBS – Svatoslav, obecní úřad, 27 min | 12:46 |  | 1 → 1 |
|  |  | Svatoslav, obecní úřad – Velká Bíteš, PBS, 27 min | 13:15 |  |  |
|  |  | Velká Bíteš, PBS – Deblín, Pod cihelnou, 50 min | 14:11 |  |  |
|  |  | Deblín, Pod cihelnou – Velká Bíteš, PBS, 36 min | 17:51 |  |  |
| 411 Křoví | 480 | Deblín, Pod cihelnou – Velká Bíteš, náměstí, 22 min | 17:01 |  | new → 1 |
|  |  | Velká Bíteš, náměstí – Deblín, Pod cihelnou, 29 min | 18:22 |  |  |

Gone: 411 Deblín (1).

Without a slot: 13:13 Svatoslav, obecní úřad – Deblín, Pod cihelnou, 15:13 Svatoslav, obecní úřad – Deblín, Pod cihelnou, 15:21 Deblín, Pod cihelnou – Svatoslav, obecní úřad, 19:58 Svatoslav, obecní úřad – Deblín, Pod cihelnou.

Shuttle 6 trips each way: every 60, 1 bus (exact 3); :43 and :01 are the minutes most real trips keep. The six trips to and from Velká Bíteš are exact, each on its road, on two lines of one bus: 411 Velká Bíteš (four rows; the 14:11, 14:40 and 14:49 are one bus with passengers staying on, block 411/72 + 73 + 74) and 411 Křoví (17:01 and 18:22). No pair of stops has fewer departures than in reality.

### 420

Real out (9): Zastávka, žel. st. – Velká Bíteš, PBS 12:49, 15:19; Zastávka, žel. st. – Zbraslav, Březina 13:31; Zastávka, žel. st. – Stanoviště, rozcestí 1.0 14:19; Zastávka, žel. st. – Zbraslav 15:19; Zastávka, žel. st. – Stanoviště 16:19, 18:19; Zastávka, žel. st. – Zálesná Zhoř 17:19, 19:19.  
Real back (9): Zálesná Zhoř – Zastávka, žel. st. 12:01, 18:05; Zbraslav, Březina – Zastávka, žel. st. 13:43; Velká Bíteš, PBS – Zastávka, žel. st. 14:16, 16:23; Stanoviště, rozcestí 1.0 – Zastávka, žel. st. 14:59; Zbraslav – Zastávka, žel. st. 15:51; Stanoviště – Zastávka, žel. st. 17:12, 19:04.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 420 Velká Bíteš | 480 | Zastávka, žel. st. – Velká Bíteš, PBS, 64 min | 12:49 |  | 1 → 1 |
|  |  | Velká Bíteš, PBS – Zastávka, žel. st., 52 min | 14:16 |  |  |
|  |  | Zastávka, žel. st. – Velká Bíteš, PBS, 56 min | 15:19 |  |  |
|  |  | Velká Bíteš, PBS – Zastávka, žel. st., 44 min | 16:23 |  |  |
| 420 Zálesná Zhoř | 90 | Zastávka, žel. st. – Zálesná Zhoř, 44 min | 12:49, 14:19, 15:49, 17:19, 18:49 | 12:49, 15:49, 18:49 | new → 1 |
|  |  | Zálesná Zhoř – Zastávka, žel. st., 40 min | 12:05, 13:35, 15:05, 16:35, 18:05, 19:35 | 16:35, 19:35 |  |
| 420 Stanoviště | 480 | unchanged, 2 rows | | | 1 |

Without a slot: 13:31 Zastávka, žel. st. – Zbraslav, Březina, 15:19 Zastávka, žel. st. – Zbraslav, 15:51 Zbraslav – Zastávka, žel. st., 19:19 Zastávka, žel. st. – Zálesná Zhoř.

To Velká Bíteš four rows, the four real trips on their own roads. 420 Stanoviště keeps its values. The other five trips each way (Zbraslav 13:31 and 15:19, road junction 14:19, Zálesná Zhoř 17:19 and 19:19) are one line every 90, 1 bus, out by Příbram and Hluboké as the 11:17 runs, back by Stanoviště and Příbram (the 18:05 as far as the junction, then the road of the 14:16). No pair of stops has fewer departures than in reality.

### 421

Real out (10): Zastávka, žel. st. – Lukovany, točna 12:19, 13:19, 14:19, 14:49, 15:19, 15:49, 16:49, 17:49, 19:19; Zastávka, žel. st. – Zbýšov, městský úřad 18:49.  
Real back (10): Lukovany, točna – Zastávka, žel. st. 12:15, 13:15, 14:15, 14:45, 15:15, 16:15, 16:45, 18:15, 19:15; Zbýšov, městský úřad – Zastávka, žel. st. 19:03.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 421 | 30 | Zastávka, žel. st. – Lukovany, točna, 23 min | 12:19, 12:49, 13:19, 13:49, 14:19, 14:49, 15:19, 15:49, 16:19, 16:49, 17:19, 17:49, 18:19, 18:49, 19:19, 19:49 | 12:49, 13:49, 16:19, 17:19, 18:19, 19:49 | 1 → 2 |
|  |  | Lukovany, točna – Zastávka, žel. st., 22 min | 12:15, 12:45, 13:15, 13:45, 14:15, 14:45, 15:15, 15:45, 16:15, 16:45, 17:15, 17:45, 18:15, 18:45, 19:15, 19:45 | 12:45, 13:45, 15:45, 17:15, 17:45, 19:45 |  |

Without a slot: none.

10 trips each way: every 30 keeps every real minute (:19, :49, :15, :45), 2 buses. Every 60 gives 8, one bus.

### 423

Real out (16): Rosice, Kamínky – Mohelno 12:07, 13:05, 14:05, 15:05; Domašov – Tetčice, žel. st. 13:14, 15:14, 17:39; Ivančice, náměstí – Nová Ves, škola 14:07; Domašov – Litostrov 14:14; Domašov – Mohelno 15:39, 16:39; Rosice, Kamínky – Tetčice, žel. st. 16:35; Javůrek – Domašov 17:35; Tetčice, žel. st. – Ivančice, náměstí 18:15; Javůrek – Mohelno 18:35; Javůrek – Tetčice, žel. st. 19:11.  
Real back (15): Mohelno – Javůrek 12:39, 13:39, 14:39, 15:39, 17:39; Tetčice, žel. st. – Rosice, Kamínky 14:12, 16:12, 17:12, 18:12, 19:12; Nová Ves, škola – Ivančice, náměstí 14:22; Litostrov – Domašov 14:30; Oslavany, aut. st. – Rosice, Kamínky 17:20; Domašov – Javůrek 18:06; Ivančice, náměstí – Rosice, Kamínky 19:27.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 423 + 401 | 480 | unchanged, 4 rows | | | 2 |
| 423 | 90 | Javůrek – Mohelno, 97 min | 13:05, 14:35, 16:05, 17:35, 19:05 |  | new → 3 |
|  |  | Mohelno – Javůrek, 90 min | 12:44, 14:14, 15:44, 17:14, 18:44 | 12:44, 14:14 |  |
| 423 Tetčice | 90 | Javůrek – Tetčice, žel. st., 31 min | 12:11, 13:41, 15:11, 16:41, 18:11, 19:41 | 12:11, 13:41, 16:41, 18:11, 19:41 | 1 → 1 |
|  |  | Tetčice, žel. st. – Javůrek, 27 min | 12:44, 14:14, 15:44, 17:14, 18:44 | 12:44 |  |
| 423 Nová Ves | 480 | Ivančice, náměstí – Nová Ves, škola, 13 min | 14:07 |  | new → 1 |
|  |  | Nová Ves, škola – Ivančice, náměstí, 14 min | 14:22 |  |  |
| 401 + 423 Litostrov | 480 | Ostrovačice, náměstí Viléma Mrštíka – Domašov, 11 min | 13:55 | (trips of 401) | 1 → 1 |
|  |  | Domašov – Litostrov, 7 min | 14:14 |  |  |
|  |  | Litostrov – Domašov, 6 min | 14:30 |  |  |
|  |  | Domašov – Ostrovačice, náměstí Viléma Mrštíka, 11 min | empty |  |  |

Gone: 423 Mohelno (2), 423 Javůrek (1).

Without a slot: 13:05 Rosice, Kamínky – Mohelno, 14:05 Rosice, Kamínky – Mohelno, 16:12 Tetčice, žel. st. – Rosice, Kamínky, 17:20 Oslavany, aut. st. – Rosice, Kamínky, 18:06 Domašov – Javůrek, 18:35 Javůrek – Mohelno, 19:12 Tetčice, žel. st. – Rosice, Kamínky.

423 Mohelno changed number at Javůrek and Domašov with no vehicle block (everyone gets off), so it goes apart. Rosice, Kamínky – Mohelno has 7 real trips and 5 back; 423 + 401 types 2 each way, so the long line needs 5: every 90, 3 buses (exact form 5). From Mohelno it leaves 5 minutes after the real 12:39 and 15:39, between the two trips of 423 + 401. Between Domašov, Rosice and Tetčice the long line is not enough, so 423 Tetčice every 90, 1 bus (exact 3). The school trip Ivančice – Nová Ves and back is exact. After the review no pair of stops of 423 has fewer typed departures than real ones. Every 60 would keep nearly all real minutes but needs a bus more and doubles the four trips of 423 + 401.

### 501

Real out (19): Ústřední hřbitov – Ořechov, Jeřábkova 12:12, 13:37, 14:37, 15:37, 16:37, 17:42, 18:42; Ústřední hřbitov – Nebovidy, dolní konec 12:52, 13:52, 14:17, 14:52, 15:07, 15:52, 16:07, 16:52, 17:07, 18:02, 19:02, 19:32.  
Real back (20): Ořechov, Jeřábkova – Ústřední hřbitov 12:22, 13:17, 14:17, 15:17, 16:17, 17:27, 18:07, 19:17; Nebovidy, dolní konec – Ústřední hřbitov 13:04, 14:04, 14:44, 15:04, 15:54, 16:04, 16:44, 17:04, 17:24, 18:39, 19:14; Ořechov, Jeřábkova – Nebovidy, dolní konec 15:42.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 501 | 60 | unchanged, 2 rows | | | 2 |
| 501 Nebovidy | 30 | Ústřední hřbitov – Nebovidy, dolní konec, 10 min | 12:22, 12:52, 13:22, 13:52, 14:22, 14:52, 15:22, 15:52, 16:22, 16:52, 17:22, 17:52, 18:22, 18:52, 19:22, 19:52 | 13:22, 15:22, 16:22, 17:22, 18:22, 19:52 | 1 → 1 |
|  |  | Nebovidy, dolní konec – Ústřední hřbitov, 16 min | 12:04, 12:34, 13:04, 13:34, 14:04, 14:34, 15:04, 15:34, 16:04, 16:34, 17:04, 17:34, 18:04, 18:34, 19:04, 19:34 | 12:04, 13:34, 15:34, 18:04, 19:34 |  |

Without a slot: 15:07 Ústřední hřbitov – Nebovidy, dolní konec, 15:42 Ořechov, Jeřábkova – Nebovidy, dolní konec, 15:54 Nebovidy, dolní konec – Ústřední hřbitov, 16:07 Ústřední hřbitov – Nebovidy, dolní konec, 17:07 Ústřední hřbitov – Nebovidy, dolní konec.

19 trips each way on the common road, typed 8 + 8: 501 Nebovidy every 30 (10 + 16 minutes, 2 minutes at each end) makes 24, still with one bus. 501 to Ořechov is untouched.

### 511

Real out (10): Modřice, žel. st. – Rajhrad, žel. st. 12:47; Rajhrad, žel. st. – Syrovice 12:58; Syrovice – Popovice 13:05, 14:20; Modřice, žel. st. – Modřice, Bobrava, střed 13:05, 14:05, 16:05, 18:05; Rajhrad, hospic – Syrovice 14:15; Modřice, Agropodnik – Modřice, smyčka 15:11.  
Real back (6): Modřice, Bobrava, střed – Modřice, žel. st. 13:18, 14:18, 16:18; Popovice – Rajhrad, hospic 13:22; Popovice – Rajhrad, žel. st. 14:37; Rajhrad, žel. st. – Modřice, smyčka 15:12.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 511 | 480 | Modřice, žel. st. – Modřice, Bobrava, střed, 13 min | 13:05, 14:05, 16:05, 18:05 |  | 1 → 1 |
|  |  | Modřice, Bobrava, střed – Modřice, žel. st., 9 min | 13:18, 14:18, 16:18, 18:18 | 18:18 |  |
| 511 Popovice | 480 | Rajhrad, žel. st. – Popovice, 24 min | 12:56, 14:11 |  | 1 → 1 |
|  |  | Popovice – Rajhrad, žel. st., 6 min | 13:22, 14:37 |  |  |
| 511 Rajhrad | 480 | Modřice, žel. st. – Rajhrad, žel. st., 11 min | 12:47 |  | new → 1 |
|  |  | Rajhrad, žel. st. – Modřice, žel. st., 10 min | 15:12 |  |  |

Gone: 511 Popovice B (1).

Without a slot: 15:11 Modřice, Agropodnik – Modřice, smyčka.

511 also at 18:05; its way back 18:18 has no real bus. Two rounds to Popovice, exact form; leaving Rajhrad 2 minutes early closes them with one bus and keeps the 14:37 from Popovice, whose bus runs on as 514. The 12:58 + 13:05 and the 14:15 + 14:20 are one departure each. Not typed: 15:11 Agropodnik – smyčka.

### 528

Real out (10): Židlochovice, žel. st. – Blučina, náměstí 12:08, 13:53, 14:28, 15:58, 16:28, 16:58, 17:28, 18:23, 19:23; Židlochovice, žel. st. – Měnín, obchodní středisko 13:08.  
Real back (10): Blučina, náměstí – Židlochovice, žel. st. 12:37, 14:17, 14:47, 16:17, 16:47, 17:17, 17:57, 18:57, 19:37; Měnín, obchodní středisko – Židlochovice, žel. st. 13:29.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 528 | 30 | Židlochovice, žel. st. – Blučina, náměstí, 11 min | 12:28, 12:58, 13:28, 13:58, 14:28, 14:58, 15:28, 15:58, 16:28, 16:58, 17:28, 17:58, 18:28, 18:58, 19:28, 19:58 | 12:28, 13:28, 14:58, 15:28, 17:58, 18:58, 19:58 | 1 → 1 |
|  |  | Blučina, náměstí – Židlochovice, žel. st., 9 min | 12:17, 12:47, 13:17, 13:47, 14:17, 14:47, 15:17, 15:47, 16:17, 16:47, 17:17, 17:47, 18:17, 18:47, 19:17, 19:47 | 12:17, 13:17, 15:17, 15:47, 18:17, 19:17 |  |

Without a slot: none.

10 trips each way: every 30 with one bus, the real minutes from 14:17 to 17:28.

### 701

Real out (20): Úzká – Hostěnice, chaty 12:36, 13:21, 14:36, 15:36, 18:08, 19:38; Úzká – Mokrá-Horákov, lom 13:36, 14:16, 14:51, 15:21, 15:51, 16:21, 16:51; Úzká – Pozořice, náměstí 13:56, 15:06, 16:06, 16:36, 17:06, 17:36, 18:38.  
Real back (19): Hostěnice, chaty – Úzká 12:05, 13:32, 14:32, 15:20, 16:35, 18:53; Pozořice, škola – Úzká 12:53, 13:52, 14:49, 15:37; Mokrá-Horákov, lom – Úzká 14:25, 14:58, 15:43, 16:10, 16:28, 17:10, 18:10; Pozořice, náměstí – Úzká 17:21, 19:42.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 701 Mokrá | 60 | Úzká – Mokrá-Horákov, lom, 35 min | 12:51, 13:51, 14:51, 15:51, 16:51, 17:51, 18:51, 19:51 | 12:51, 13:51, 17:51, 18:51, 19:51 | 1 → 2 |
|  |  | Mokrá-Horákov, lom – Úzká, 34 min | 12:10, 13:10, 14:10, 15:10, 16:10, 17:10, 18:10, 19:10 | 14:10 |  |
| 701 Hostěnice | 60 | Úzká – Hostěnice, chaty, 41 min | 12:36, 13:36, 14:36, 15:36, 16:36, 17:36, 18:36, 19:36 |  | 1 → 2 |
|  |  | Hostěnice, chaty – Úzká, 45 min | 12:32, 13:32, 14:32, 15:32, 16:32, 17:32, 18:32, 19:32 | 12:32, 18:32, 19:32 |  |
| 701 Pozořice | 60 | Úzká – Pozořice, škola, 55 min | 12:06, 13:06, 14:06, 15:06, 16:06, 17:06, 18:06, 19:06 | 12:06, 13:06, 15:06, 19:06 | 1 → 2 |
|  |  | Pozořice, škola – Úzká, 58 min | 12:03, 13:03, 14:03, 15:03, 16:03, 17:03, 18:03, 19:03 | 12:03, 13:03, 17:03, 18:03, 19:03 |  |
| 702 + 701 | 480 | unchanged, 4 rows | | | 1 |

Gone: 701 Hostěnice B (1), 701 Mokrá B (1), 701 Mokrá C (1).

Without a slot: 13:21 Úzká – Hostěnice, chaty, 14:16 Úzká – Mokrá-Horákov, lom, 14:58 Mokrá-Horákov, lom – Úzká, 15:21 Úzká – Mokrá-Horákov, lom, 15:37 Pozořice, škola – Úzká, 16:21 Úzká – Mokrá-Horákov, lom.

To lom 7 each way, to Hostěnice 6, to Pozořice 6 and 5 beside 702 + 701: every 60 to each end, 6 buses as before (exact 10). Úzká :06, :36 and :51 are minutes of the real pattern (:06, :21, :36, :51). All but the way back from lom go by the cement works, Mokrá-Horákov, cementárna. No pair of stops has fewer departures than in reality.

### 721330

Real out (1): Třebíč, autobusové nádraží – Praha, ÚAN Florenc 13:30.  
Real back (2): Praha, ÚAN Florenc – Ivančice, náměstí 15:20; Praha, ÚAN Florenc – Třebíč, autobusové nádraží 18:30.  

| Simutrans line | Every | Row | Typed 12:00–20:00 | No real trip | Buses before → now |
|---|---|---|---|---|---|
| 330 Ivančice | 480 | Ivančice, náměstí – Praha, ÚAN Florenc, 245 min | 12:55 | 12:55 | new → 2 |
|  |  | Praha, ÚAN Florenc – Ivančice, náměstí, 210 min | 15:20 |  |  |
| 330 Třebíč | 480 | Třebíč, autobusové nádraží – Praha, ÚAN Florenc, 160 min | 13:30 |  | new → 1 |
|  |  | Praha, ÚAN Florenc – Třebíč, autobusové nádraží, 150 min | 18:30 |  |  |

Without a slot: none.

The coach goes on the sheet: two lines, two rows each, at the real minutes (registers/JMK/2026-12-22/coaches_other_sheets.md): Offsets 234 and 379, 269 and 89. 3 coaches.

## Checks

`audit/simplify_check.py`: LIMIT 0; SWITCH lists the through joins above and 321 + 320; STOPS 0; THIN none. LOST 45: 33 trips are more than 10 minutes from a slot of an interval line, 12 have a slot at or near their minute on a line that ends sooner.
Step 4 (`audit-step4.md`): failing legs 61 → 62. On the new lines EMPTY are interval slots with no real bus (listed on the page under To check), FEWER are trips typed on a sister line or folded in.
Branch check: 401 Javůrek 14:12 (really to Velká Bíteš) and 511 Popovice 13:22 (to Rajhrad, hospic) end beside the typed road; 311 has real trips on to TE, 312 one from Kuřim, škola Jungmannova; 512 as on 18 Dec; the others end short on the road of the line.
Path check: one row has one road, so slots whose real trip takes another one are listed. Every stop of theirs is on another row or line.
Passing check: the trips it names are those more than 3 minutes from an interval slot.
Pairs of stops (every ordered pair of stops of a line, 12:00–20:00): no pair has fewer departures than in reality on 151, 153, 332, 333, 336, 411, 420, 423 and 701. Left: one-way extras (105 out, 401 14:12, 501 Ořechov 15:42), roads one or two trips take (163 PBS, 302 the works at Kuřim, 311 TE, 312 Kuřim, škola Jungmannova, 331 Závist and Deblín, 335 Dolní Loučky, škola, 350 Vratislávka, 402 Automotodrom to Veverské Knínice, 421 the 19:03 from Zbýšov, 528 Měnín, 304 Záhoří – Brno).
Turns under 2 minutes: 340 + 333 at Lomnice (1, the through trips) and 511 at Bobrava (0, as before).

## Thin places corrected

Places with fewer buses than in reality (`registers/JMK/2026-12-22/thin_audit.md`), checked against the national export (every trip below is in it with the same minutes; the DPMB trips of 303 are in the export of 22 Dec). The values here replace those above. 100 → 102 Simutrans lines, 173 → 175 buses; 93 lines unchanged.

| Gap | Line | Change | Stretch | Real | Typed before → now | Buses |
|---|---|---|---|---|---|---|
| 1 | 303 Hvozdec | every 120 on four rows instead of every 60 on two: out by Hvozdec at :13 every hour as before, back by turns by Mečkov (:51, odd hours, 19 min) and by Hvozdec (:45, even hours, 25 min) | Hvozdec → Brno | 3 | 0 → 4 | 1 → 1 |
| | | | Veverská Bítýška → Mečkov → Brno | 9 | 16 → 12 | |
| 6 | 430 | row back through Sudice (road of the 12:41 and 14:41), 54 min, minute the same | Sudice, náves → Rapotice, škola | 3 | 0 → 8 | 3 → 3 |
| 14 | 510 | both rows on to Radostice: out 42 min, back Radostice :30 (Ořechov :41 as before), 40 min | Silůvky → Ořechov (510 and 154) | 11 | 8 → 16 | 2 → 2 |
| | | | Ořechov → Silůvky | 9 | 8 → 16 | |
| 26 | 165 | row to Hustopeče through the centre of Velké Němčice, 53 instead of 48 min | Velké Němčice, škola → Hustopeče | 3 | 1 → 8 | 3 → 3 |
| | 165 Velké Němčice | the 12:45 from Vranovice goes (it is a slot of 165 on the same road now); the 14:27 stays, back empty | Hustopeče → Velké Němčice, obecní úřad | 1 | 1 → 1 | 1 → 1 |
| 30 | 612 Jalovisko | also Sokolnice 17:56 and Boleradice 13:54 (the real 5:54) | Sokolnice → Těšany | 13 | 12 → 13 | 2 → 2 |
| 33 | 520 Vranovice, new | Židlochovice 13:26, Vranovice 13:51, the real bus and turn | Přísnotice – Vranovice each way | 1 | 0 → 1 | +1 |
| | | | Židlochovice → Přísnotice | 9 | 8 → 9 | |
| 34 | 504 Ledce, new | Ústřední hřbitov 14:40 to Ledce, back 15:11, Ústřední hřbitov 15:40 to Pohořelice, back empty: one real bus (block of the 14:40 and the 15:11, next departure 15:40) | Syrovice → Sobotovice | 10 | 8 → 10 | +1 |
| | | | Ledce → Medlov | 9 | 8 → 9 | |
| – | 509 Modřice | row back by Modřice, drůbežářské závody (road of the 13:21), 25 instead of 24 min | Zámecká → drůbežářské závody | 2 | 0 → 16 | 3 → 3 |

Why not the audit's form: 520 on to Vranovice every hour costs no bus, but moves the way back from the real :45 at Přísnotice to :00 for the whole afternoon, so the one run-on trip is a line of its own. 504 Ledce with two rows would end the real 15:40 at Ledce instead of Pohořelice.

Left, named on the page (To check): 403 by Popůvky (three short trips), 154 Ořechov and Nové Kounice (two trips each way or one way), 514 at Rajhrad, hospic, 163 at Velká Bíteš, PBS, 331 by Závist, 105 out of Brno, and single trips of 161, 314, 335, 340, 431, 501, 512, 612 and 702.
303 Hvozdec: the 12:45 by Hvozdec and the 13:51 and 15:51 by Mečkov are real minutes; the real 14:51 by Mečkov has the 14:45 by Hvozdec, the 12:15 and the 17:15 by Hvozdec are 30 minutes from a bus. The bus waits 3 minutes at Zoologická zahrada, 13 and 7 at Veverská Bítýška. Every 60 with both rows by Hvozdec would also take 1 bus, but leave Mečkov 8 buses back for 9 real ones.
`oneway_check.py` 83 → 65 rows (eleven are on the road of 610, a line of the Vyškovsko sheet). Its row Rapotice, železniční stanice → škola (12 real, 8 typed) is only the order of the two stops on the way back: both keep every bus.
`thin_both.py`: 154, 302, 514 and 610 as before. `simplify_check.py` against the published page: LIMIT 0, STOPS 0, no new number change; its one LOST trip (165 Vranovice 12:45 to Pohořelice) never had a slot, the tool took the 12:45 to Hustopeče for it.
`double_check.py`: new is 520 at 13:26 (the hourly bus and 520 Vranovice; the real 14:00 to Přísnotice has no slot), on the card. `spacing_check.py`: 504 and 513 leave together as before, 504 is on its real minutes.
Turns under 2 minutes, all made by the real bus: 504 Ledce (0 at Ledce, 1 at Ústřední hřbitov), 520 Vranovice (0 at Vranovice), 612 Jalovisko (13:59 → 14:00 at Sokolnice).

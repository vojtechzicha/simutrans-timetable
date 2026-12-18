# Method check, Brno-venkov, 18 Dec 2026 (bus schedule method v4)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026. Every licence of `scope.json` is in the bus export (the city export holds none). Each was read from its version valid on 15 Dec 2026; 112 of the 114 licences have one, 729511 and 729514 have none (below). Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 56 lines as 99 Simutrans lines, 151 buses; not modelled: 334, 726048.
- 341 timed legs: 279 pass Step 4, 62 do not; each is explained under its line (interleaved lines and rows typed as they run read as FEWER).
- Coverage: 771 stops served 13:00-19:00, 757 on a line; exceptions: Sobotovice, rozcestí, Dolní Kounice, Nové Kounice, Dolní Kounice, u Machových, Moravské Bránice, u hřbitova, Modřice, Agropodnik, Modřice, uhelné sklady, Borkovany, Tomášov, Borkovany, Lesní Jakubov, Malešovice, obecní úřad, Klobouky u Brna, Bohumilice, Kuřim, škola Jungmannova, Brno, Zetor - smyčka.
- The longest Simutrans line has 125 schedule entries (420 Velká Bíteš); the limit is 255.

## Third pass, after the confirming review (18 Dec 2026)

The coordinator's ruling: a line whose trips keep a repeating interval is typed at that interval (every 60 / 30 / 15 / 120), every 480 only where no minute repeats. Each such line is typed for its own afternoon span (the window where both ends keep the minute); inside it every slot is a real trip or a named approximation, and the repeats in 12:00-20:00 outside it are named on the card. The checks below now read 12:00-20:00.
Also: 151 typed as its buses run, each trip to its own end, and 151 + 610 modelled (item 3, item 2); 165 Velké Němčice for the centre of Velké Němčice (item 4); 402, 702 + 701 / 701 Mokrá C, 411 and 335 follow the 28 Sep working (item 5); the untyped trips of item 6 typed (304 18:58, 411 17:52, 512 16:00) or named (161 13:17, 401 14:12, 513 18:56, 333 13:30, 210 13:36); 210 Hostěnice 2 buses on the every-60 circuit, 321 wording (item 7).
Cross-sheet texts to change (not edited here): Znojemsko 432 card ("that 406 trip stays on the Brno-venkov line, which runs every 15 minutes and cannot leave it" -> the 406 trip is off the every-30 406 and typed on no sheet); Vyškovsko 610 card ("151 runs every hour on the Brno-venkov sheet and that trip is one of its slots, so the bus cannot leave its line: typed here as its own trip, apart" -> the 13:56 and the 14:56 back are typed on the Brno-venkov line 151 + 610; 610 :56 keeps Sokolnice 14:56, 16:56 / Dambořice 15:56, 17:56). Břeclavsko 174: no change (530 is every 60 again, as its card says).

| Simutrans line | Before (second pass) | Now |
|---|---|---|
| 161 | every 480, 2 buses | every 60, 2 buses |
| 161 + 402 | every 480, 1 bus | every 60, 1 bus |
| 403 | every 480, 1 bus | every 60, 1 bus |
| 404 + 510 | every 480, 3 buses | every 60, 3 buses |
| 510 | every 480, 2 buses | every 60, 2 buses |
| 405 | every 480, 3 buses | every 30, 3 buses |
| 401 | every 480, 2 buses | every 60, 2 buses |
| 501 | every 480, 2 buses | every 60, 2 buses |
| 501 Nebovidy | every 480, 1 bus | every 60, 1 bus |
| 502 | every 480, 2 buses | every 60, 2 buses |
| 502 Ostopovice | every 480, 1 bus | every 60, 1 bus |
| 422 | every 480, 1 bus | every 60, 1 bus |
| 430 | every 480, 3 buses | every 60, 3 buses |
| 431 | every 480, 1 bus | every 60, 1 bus |
| 154 | every 480, 4 buses | every 60, 4 buses |
| 154 Medlov | every 480, 1 bus | every 60, 1 bus |
| 512 | every 480, 2 buses | every 60, 2 buses |
| 512 Dolní Kounice | every 480, 1 bus | every 60, 1 bus |
| 504 | every 480, 2 buses | every 60, 2 buses |
| 505 | every 480, 2 buses | every 30, 2 buses |
| 509 | every 480, 2 buses | every 30, 2 buses |
| 509 Modřice | every 480, 2 buses | every 30, 2 buses |
| 513 | every 480, 2 buses | every 60, 2 buses |
| 514 | every 480, 1 bus | every 30, 1 bus |
| 520 | every 480, 1 bus | every 60, 1 bus |
| 530 | every 480, 2 buses | every 60, 2 buses |
| 151 | every 480, 3 buses | every 480, 1 bus |
| 151 Kobylnice | every 480, 1 bus | every 60, 1 bus |
| 612 | every 480, 2 buses | every 60, 2 buses |
| 302 | every 480, 3 buses | every 30, 3 buses |
| 302 U Luhu | every 480, 1 bus | every 30, 1 bus |
| 303 | every 480, 1 bus | every 60, 1 bus |
| 303 Hvozdec | every 480, 1 bus | every 60, 1 bus |
| 304 Kuřim | every 480, 1 bus | every 30, 1 bus |
| 311 | every 480, 2 buses | every 60, 2 buses |
| 312 | every 480, 3 buses | every 60, 3 buses |
| 312 Lažánky | every 480, 2 buses | every 60, 2 buses |
| 210 | every 480, 2 buses | every 60, 2 buses |
| 210 Hostěnice | every 480, 2 buses | every 60, 2 buses |
| 710 | every 480, 1 bus | every 30, 1 bus |
| 165 Velké Němčice | - | every 480, 1 bus |
| 151 Měnín | - | every 480, 1 bus |
| 151 Měnín B | - | every 480, 1 bus |
| 151 + 610 | - | every 480, 1 bus |
| 701 Mokrá C | - | every 480, 1 bus |

Before: 94 Simutrans lines, 148 buses. Now: 99 Simutrans lines, 151 buses.

## Buses and how busy each line is

Model: departures an hour of the Simutrans line, both ends together. Peak: real departures an hour of the whole public line, both directions, in its busiest two hours of 13:00-18:00.

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 161 | 60 | 2 | 2 | 4 (from 13:10) | 33 |
| 161 + 402 | 60 | 1 | 2 | 4 (from 13:10) | 14 |
| 402 | 480 | 1 | 0.5 | 5 (from 13:50) | 41 |
| 402 Říčany | 480 | 1 | 1 | 5 (from 13:50) | 36 |
| 402 Veverské Knínice | 480 | 1 | 1 | 5 (from 13:50) | 36 |
| 403 | 60 | 1 | 2 | 3.5 (from 13:50) | 26 |
| 404 + 510 | 60 | 3 | 4 | 3 (from 13:00) | 42 |
| 510 | 60 | 2 | 2 | 5 (from 13:40) | 30 |
| 405 | 30 | 3 | 4 | 4 (from 14:20) | 28 |
| 406 | 30 | 3 | 4 | 7.5 (from 14:40) | 39 |
| 406 extra | 480 | 2 | 0.75 | 7.5 (from 14:40) | 39 |
| 401 | 60 | 2 | 2 | 4.5 (from 13:20) | 39 |
| 423 + 401 | 480 | 2 | 1 | 5.5 (from 13:40) | 93 |
| 423 Mohelno | 480 | 1 | 0.75 | 5.5 (from 13:40) | 90 |
| 423 Javůrek | 480 | 1 | 0.62 | 5.5 (from 13:40) | 90 |
| 423 Tetčice | 480 | 1 | 0.5 | 5.5 (from 13:40) | 90 |
| 401 + 423 Litostrov | 480 | 1 | 1 | 5.5 (from 13:40) | 28 |
| 501 | 60 | 2 | 2 | 7 (from 14:10) | 28 |
| 501 Nebovidy | 60 | 1 | 2 | 7 (from 14:10) | 16 |
| 502 | 60 | 2 | 2 | 4 (from 14:00) | 27 |
| 502 Ostopovice | 60 | 1 | 2 | 4 (from 14:00) | 10 |
| 421 | 480 | 1 | 1 | 3.5 (from 13:50) | 23 |
| 422 | 60 | 1 | 2 | 2 (from 13:00) | 25 |
| 420 Velká Bíteš | 480 | 1 | 0.75 | 3.5 (from 13:20) | 64 |
| 420 Stanoviště | 480 | 1 | 0.5 | 3.5 (from 13:20) | 37 |
| 430 | 60 | 3 | 2 | 2 (from 13:00) | 54 |
| 431 | 60 | 1 | 2 | 2.5 (from 13:10) | 15 |
| 411 | 480 | 1 | 1 | 4 (from 13:50) | 29 |
| 411 Velká Bíteš | 480 | 1 | 1.5 | 4 (from 13:50) | 22 |
| 163 | 480 | 3 | 1 | 2 (from 13:40) | 72 |
| 153 | 480 | 3 | 0.75 | 4.5 (from 13:00) | 111 |
| 153 Zastávka | 480 | 1 | 0.38 | 4.5 (from 13:00) | 111 |
| 154 | 60 | 4 | 2 | 5.5 (from 13:10) | 74 |
| 154 Medlov | 60 | 1 | 2 | 5.5 (from 13:10) | 20 |
| 512 | 60 | 2 | 2 | 5.5 (from 14:10) | 46 |
| 512 Dolní Kounice | 60 | 1 | 2 | 5.5 (from 14:10) | 29 |
| 105 | 480 | 3 | 1.5 | 5 (from 13:00) | 75 |
| 504 | 60 | 2 | 2 | 4 (from 14:10) | 52 |
| 505 | 30 | 2 | 4 | 4.5 (from 13:10) | 21 |
| 509 | 30 | 2 | 4 | 8 (from 13:20) | 19 |
| 509 Modřice | 30 | 2 | 4 | 8 (from 13:20) | 33 |
| 511 | 480 | 1 | 0.75 | 4.5 (from 13:00) | 13 |
| 511 Popovice | 480 | 1 | 0.75 | 4.5 (from 13:00) | 17 |
| 513 | 60 | 2 | 2 | 2.5 (from 15:20) | 44 |
| 514 | 30 | 1 | 4 | 4.5 (from 13:00) | 15 |
| 520 | 60 | 1 | 2 | 3.5 (from 13:50) | 17 |
| 528 | 480 | 1 | 2 | 3.5 (from 15:30) | 11 |
| 530 | 60 | 2 | 2 | 2.5 (from 13:20) | 30 |
| 165 | 60 | 3 | 2 | 3.5 (from 13:00) | 48 |
| 165 Velké Němčice | 480 | 1 | 0.38 | 3.5 (from 13:00) | 32 |
| 165 + 530 | 480 | 1 | 0.5 | 3.5 (from 13:00) | 30 |
| 151 | 480 | 1 | 0.75 | 6.5 (from 13:40) | 75 |
| 151 Měnín | 480 | 1 | 0.5 | 6.5 (from 13:40) | 75 |
| 151 Měnín B | 480 | 1 | 0.38 | 6.5 (from 13:40) | 75 |
| 151 + 610 | 480 | 1 | 0.5 | 6.5 (from 13:40) | 35 |
| 151 Kobylnice | 60 | 1 | 2 | 6.5 (from 13:40) | 29 |
| 151 + 612 | 480 | 1 | 0.75 | 6.5 (from 13:40) | 9 |
| 612 | 60 | 2 | 2 | 5.5 (from 14:00) | 44 |
| 612 Jalovisko | 480 | 2 | 1 | 5.5 (from 14:00) | 42 |
| 302 | 30 | 3 | 4 | 8 (from 14:00) | 23 |
| 302 U Luhu | 30 | 1 | 4 | 8 (from 14:00) | 7 |
| 303 | 60 | 1 | 2 | 4 (from 13:00) | 21 |
| 303 Hvozdec | 60 | 1 | 2 | 4 (from 13:00) | 25 |
| 304 | 480 | 1 | 0.75 | 8.5 (from 13:50) | 43 |
| 304 Prefa | 480 | 1 | 0.88 | 8.5 (from 13:50) | 40 |
| 304 Královo Pole | 480 | 1 | 0.62 | 8.5 (from 13:50) | 42 |
| 304 TE | 480 | 1 | 0.75 | 8.5 (from 13:50) | 43 |
| 304 Kuřim | 30 | 1 | 4 | 8.5 (from 13:50) | 13 |
| 311 | 60 | 2 | 2 | 2.5 (from 13:00) | 24 |
| 312 | 60 | 3 | 2 | 5 (from 13:10) | 57 |
| 312 Lažánky | 60 | 2 | 2 | 5 (from 13:10) | 27 |
| 320 + 311 | 480 | 1 | 0.38 | 2.5 (from 13:30) | 20 |
| 321 + 320 | 120 | 3 | 4 | 2 (from 13:00) | 27 |
| 331 | 480 | 1 | 1 | 2 (from 13:00) | 21 |
| 332 | 480 | 1 | 1 | 2.5 (from 14:20) | 54 |
| 332 Bukovice | 480 | 1 | 0.62 | 2.5 (from 14:20) | 33 |
| 333 | 480 | 2 | 1 | 4.5 (from 13:20) | 48 |
| 333 Lomnice | 480 | 1 | 1 | 4.5 (from 13:20) | 22 |
| 335 | 480 | 1 | 0.75 | 2.5 (from 14:30) | 53 |
| 335 Dolní Rožínka | 480 | 1 | 0.75 | 2.5 (from 14:30) | 46 |
| 336 | 480 | 1 | 0.75 | 2.5 (from 13:00) | 40 |
| 336 Skryje | 480 | 1 | 0.5 | 2.5 (from 13:00) | 40 |
| 340 + 333 | 480 | 1 | 2 | 2 (from 14:20) | 33 |
| 350 | 480 | 1 | 1 | 2 (from 14:40) | 46 |
| 841314 | 480 | 1 | 0.25 | 0.5 (from 14:20) | 81 |
| 210 | 60 | 2 | 4 | 8.5 (from 14:00) | 19 |
| 210 Hostěnice | 60 | 2 | 4 | 8.5 (from 14:00) | 30 |
| 701 Hostěnice | 480 | 1 | 0.75 | 8 (from 14:30) | 45 |
| 701 Hostěnice B | 480 | 1 | 0.5 | 8 (from 14:30) | 45 |
| 701 Mokrá | 480 | 1 | 0.75 | 8 (from 14:30) | 37 |
| 701 Mokrá B | 480 | 1 | 0.5 | 8 (from 14:30) | 34 |
| 701 Pozořice | 480 | 1 | 0.5 | 8 (from 14:30) | 56 |
| 702 + 701 | 480 | 1 | 0.5 | 8 (from 14:30) | 55 |
| 701 Mokrá C | 480 | 1 | 0.5 | 8 (from 14:30) | 37 |
| 702 | 15 | 7 | 8 | 8 (from 14:20) | 46 |
| 710 | 30 | 1 | 4 | 4.5 (from 13:40) | 14 |
| 721330 | 480 | 1 | 0.25 | 1 (from 13:30) | 245 |
| 721345 | 480 | 1 | 0.25 | 0.5 (from 14:10) | 177 |
| 314 | 480 | 1 | 0.25 | 1.5 (from 13:00) | 29 |

## Buses that change line

Through evidence: IDS JMK GTFS `block_id` of 28 Sep 2026 (the 18 Dec feed has no trips.txt); a pair counts only where both trips run with the same times on 15 Dec (the 18 Dec feed's first departures agree with the JDF for every trip of this sheet). The JDF Navaznosti rows of IDS JMK carry no partner (types M / m at a tariff stop, on blocked and unblocked trips alike): they are timed connections, not run-ons. Vehicle records of 1-18 Dec 2026 now exist (registers/JMK/2026-12-18); switching joins are kept where the pipeline counts fewer buses.

| Pair | Where, trips (15 Dec) | Kind | Modelled |
|---|---|---|---|
| 161 -> 402 | Troubsko, Veselka 14:07-18:07 -> :23, five | through | one line 161 + 402, 1 bus |
| 404 <-> 510 | Radostice: 404 :24 -> 510 :00 (12:34, 13:24, 15:24-18:24), 510 :47 -> 404 :29 (12:17, 13:47, 16:47) | through | one line 404 + 510, 3 buses (apart 4) |
| 401 -> 423 | Domašov 15:12, 16:12 -> 15:39, 16:39 | through | one line 423 + 401 every 480 (with the Javůrek turns 12:39 -> 14:15, 13:39 -> 15:15), 2 buses; 423 six buses in all (before 7) |
| 401 -> 423 | Ostrovačice 13:55 -> Litostrov 14:14 | through | one line 401 + 423 Litostrov every 480, 1 bus, which now also runs the Tetčice shuttles (28 Sep working) |
| 151 -> 612 | Žatčany 13:04 / 14:08 / 15:34 -> 13:11 / 14:11 / 15:41 | through | one line 151 + 612 every 480, 1 bus |
| 165 -> 530 | Vranovice 13:17 -> 13:45 | through | one line 165 + 530 every 480, 1 bus |
| 320 -> 311 | Drásov 18:47 -> 18:55 | through | one line 320 + 311 every 480, 1 bus |
| 153 -> 321 | Čebín 12:46 / 13:46 -> 13:00 / 14:00 | through | apart: the 321 :00 trips are slots of the every-120 circuit 321 + 320; the 153 trips are typed on no line; card |
| 512 -> 154 | Dolní Kounice 15:45 -> 16:16 | through | apart: 154 every 60, the 16:16 is its :16 slot; the 512 15:45 is typed on no line; card |
| 511 -> 514 | Rajhrad 14:37 -> 14:43 | through | apart: 514 every 30, the 14:43 is its slot (the 511 trip is on 511 Popovice); card |
| 505 -> 520 | Židlochovice 19:14 -> 19:26 | through | apart: 520 every 60, the 19:26 is its slot; the 505 19:14 is typed on no line; card |
| 702 -> 701 | Úzká 13:14 -> Pozořice, škola -> 13:52 | through | the 13:14 is no 702 slot: one line 702 + 701 every 480, 1 bus, which then runs 701 15:06 to Pozořice (28 Sep working; third pass) |
| 340 <-> 333 | Lomnice, náměstí: 340/8 12:02 -> 333/28 12:19; 340/14 16:50 -> 333/44 17:00; 333/49 18:07 -> 340/15 18:30; 340/16 18:50 -> 333/52 19:00 | through | one line 340 + 333 every 480, 1 bus |
| 405 / 430 | 1BY7160 on 405/5 and 430/3, 16-18 Dec | switching (records) | tie, 6 joined against 3 + 3: apart |
| 151 -> 48 -> 151 | Kobylnice 12:45 -> 48 13:12 Prace, 13:38 -> 151 13:42 | through, partner on the Brno buses sheet | apart: the 12:45 is a slot of 151 Kobylnice (every 60) and the 48 trips slots of city line 48; the 151 13:42 is typed on no line; card |
| 151 -> 610 | Sokolnice 13:15 -> 13:56 Dambořice (and 610 14:56 back, same bus) | through, partner Vyškovsko | modelled here (third pass): 151 is typed as its buses run, so the 13:15 is no slot; one line 151 + 610 every 480, 1 bus (the 151 part has more stops, 19 against 15; 728610 read as a partner). Vyškovsko must drop 610 13:56 and 14:56 from its 610 :56 |
| 406 -> 432 | Ivančice 12:19 -> 12:58 Moravský Krumlov | through, partner Znojemsko | the 406 trip is no slot of 406 every 30 (12:29 is 10 minutes off): typed on no sheet, named; the 432 part is typed on Znojemsko (432 + 810), whose card must stop calling 406 every 15 |
| 530 -> 174 | Drnholec 19:15 -> 19:45 Nový Přerov | through, partner Břeclavsko | apart: 530 every 60 again, the 19:15 is its slot; the 174 part named on both cards, typed on neither |
| 154 -> 510 / 501 | Ořechov 13:51 / 15:14 (28 Sep) | 28 Sep only | the 154 trips run 13:59 and 15:17 on 15 Dec: no evidence |
| 403 <-> 407 | Troubsko | 28 Sep only | 407 no longer runs; Omice is 403 |
| 321 -> 320 | Sentice :04 -> :24 hourly | switching (timetable only) | one circuit every 120 alternating Lipůvka / Nuzířov, 3 buses against 4 apart |
| 423 -> 401 | Javůrek 14:09 / 15:09 / 16:09 -> 14:15 / 15:15 / 16:15; Domašov 401 17:36 -> 423 17:39 | switching (timetable only) | in 423 + 401 and 423 Mohelno; 423 six buses (records 6) against seven |
| 210 Hostěnice / Babice | Bílovice :26 -> :34 | one line, two ends | one circuit every 60, 2 buses (28 Sep working: two buses alternate, 1-minute turns at Babice); apart 3 + 2 |

## Line by line

### 105 Brno - Modřice - Pohořelice - Pasohlávky - Dolní Dunajovice - Mikulov

Passing check EACH WAY at the Pohořelice industrial zone: the early-afternoon second bus (out :05 twice and 13:15, back 12:40, 13:40, 14:15, 14:45, 15:25), not 3 each way at one minute, and the zone shorts. Zvonařka :35 (14:35-18:35) and Mikulov :10 (16:10-18:10) hourly in the late afternoon; until 15:35 / 14:45 a second bus an hour (Zvonařka 13:15, 14:05, 15:05; Mikulov 12:40, 13:40, 14:15, 14:45, 15:25). Every 30 fails at Mikulov in 14:00-16:00 (15:15 and 15:45 empty); hourly at anchor 16:00 is exact. 3 buses. Pohořelice industrial zone shorts off the pattern (passing check EACH WAY there). **After the review (18 Dec):** Every 480 as three buses run: Zvonařka 13:15, 14:05, 15:05, 16:35, 17:35, 18:35 / Mikulov 13:40, 14:45, 15:25, 17:10, 18:10, 20:35 (18:10 and 20:35 by Aqualand; the stop list back is that of the other four); 3 buses, 12 real trips typed (before 9 and 4 slots without a trip). Off: 14:35, 15:35, 12:40, 14:15, 16:10. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Unchanged, every 480 as three buses run: Mikulov back at 12:40, 13:40, 14:15, 14:45, 15:25 and only then :10; no interval holds both ends over the afternoon. The 20:35 from Mikulov repeats at 12:35, which stands for the real 12:40 (named).

- **105**, every 480, 3 buses, window 13:00-21:00
  - Brno, ÚAN Zvonařka → Mikulov, železniční stanice: FEWER; slots 13:15 14:05 15:05 16:35 17:35 18:35, real 13:15 14:05 14:35 15:05 15:35 16:35 17:35 18:35; exact / within 3 / all 6 / 6 / 17; 74 min; typed 34 94 254 304 364 454
  - Mikulov, železniční stanice → Brno, ÚAN Zvonařka: FEWER; slots 13:40 14:45 15:25 17:10 18:10 20:35, real 13:40 14:15 14:45 15:25 16:10 17:10 18:10 20:35; exact / within 3 / all 7 / 7 / 16; 75 min; typed 9 69 214 279 344 384

### 151 Brno - Šlapanice - Kobylnice - Sokolnice - Měnín - Židlochovice

Jírova :15 every hour 12:15-18:15 to a different end (Židlochovice 12:15, 14:15; Měnín 15:15, 17:15; Sokolnice 13:15, 18:15; 16:15 only to Kobylnice) and :45 to Kobylnice (12:45-17:45; 16:45, 18:45 Šlapanice only). Towards Brno every 30 past Kobylnice: :42 (from Židlochovice 13:56, 14:56, 16:56, or starting at Kobylnice) and :12 (starting there). Passing check at Šlapanice and the 3 Nov count: an hourly line, so the long line is every 60 (Jírova :15 read past Sokolnice, back read at Kobylnice :42, mixed origins on the line's path), every bus to Židlochovice; 3 buses. Kobylnice :45 / :12 with a 0-minute turn, window 14:00-16:00, 1 bus. Blocks: 151/117 12:45 -> city 48 Prace 13:12 and 48/62 13:38 -> 151/118 13:42 (Brno buses sheet; the 12:45 is a slot of 151 Kobylnice), 151/85 13:15 -> 610/27 13:56 Dambořice (Vyškovsko; a slot of 151): named on the card. 151/75, 151/73, 151/83 -> 612 at Žatčany (13:04, 14:08 from Újezd after the 13:54, 15:34; 612 13:11, 14:11, 15:41): short trips off both patterns, one line "151 + 612" every 480, 1 bus, read at the knot Újezd u Brna, škola. **After the review (18 Dec):** 151 every 480: Jírova 12:15-15:15, 17:15, 18:15 / Kobylnice 12:42-17:42 (3 buses; with 18:42 too it would need 4); 151 Kobylnice every 480: 13:45, 14:45, 15:45 / 14:12, 15:12, 16:12 (1). Still approximate past Sokolnice: the model runs every :15 bus to Židlochovice while 13:15 and 18:15 end at Sokolnice and 15:15 and 17:15 at Měnín (unsettled, on the card). **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Item 3: typed as the buses run (28 Sep working), each trip to its own end: 151 (59 14:15 -> 60 -> 61 -> 62 -> 65 18:15 to Sokolnice; then empty to Jírova, assumed; its 58 at 11:56 is left out so that no every-480 repeat falls in 12:00-20:00), 151 Měnín (12:15 to Židlochovice, 13:56 back (assumed link), 15:15 to Měnín; empty to Jírova, assumed), 151 Měnín B (156 14:56 -> 157 17:15 to Měnín; empty to Židlochovice, assumed). Item 2: 151 13:15 -> 610 13:56 is no longer a slot of a periodic line, so it is modelled: 151 + 610 (151 13:15 to Sokolnice, 610 13:56 to Dambořice and 610 14:56 back, as the working runs; empty to Jírova, assumed), here because the 151 part has more stops (19 against 15); 728610 is read as a partner (scope.json). The Vyškovsko card and its 610 :56 line must drop the 13:56 out and the 14:56 back. 151 Kobylnice every 60 again (:45 / :12), typed for 13:30-16:30, 1 bus; the 12:45 -> 48 -> 13:42 pair stays apart (the 12:45 is a slot of 151 Kobylnice and the 48 trips slots of city line 48); the 13:42 from Kobylnice is typed on no line (named). Buses 151: 3 + 1 + 1 (+ 610 trips) -> 1 + 1 + 1 + 1 + 1 + 1.

- **151**, every 480, 1 bus, window 14:00-19:00
  - Brno, Jírova → Židlochovice, železniční stanice: ok; slots 14:15, real 14:15; exact / within 3 / all 2 / 2 / 5; 75 min; typed 314
  - Židlochovice, železniční stanice → Měnín, obchodní středisko: FEWER; slots 15:31, real 14:56 15:31 16:56; exact / within 3 / all 1 / 1 / 9; 18 min; typed 390
  - Měnín, obchodní středisko → Židlochovice, železniční stanice: ok; slots 16:12, real 15:12 16:12; exact / within 3 / all 1 / 2 / 8; 18 min; typed 431
  - Židlochovice, železniční stanice → Brno, Jírova: ok; slots 16:56, real 16:56; exact / within 3 / all 1 / 1 / 3; 75 min; typed 475
  - Brno, Jírova → Sokolnice, železniční stanice: ok; slots 18:15, real 17:15 18:15; exact / within 3 / all 2 / 2 / 4; 35 min; typed 74
  - Sokolnice, železniční stanice → Brno, Jírova: not timed
- **151 Měnín**, every 480, 1 bus, window 12:00-16:30
  - Brno, Jírova → Židlochovice, železniční stanice: ok; slots 12:15, real 12:15; exact / within 3 / all 1 / 1 / 2; 75 min; typed 194
  - Židlochovice, železniční stanice → Brno, Jírova: ok; slots 13:56, real 13:56; exact / within 3 / all 2 / 2 / 3; 75 min; typed 295
  - Brno, Jírova → Měnín, obchodní středisko: FEWER; slots 15:15, real 12:15 14:15 15:15; exact / within 3 / all 2 / 2 / 7; 57 min; typed 374
  - Měnín, obchodní středisko → Brno, Jírova: not timed
- **151 Měnín B**, every 480, 1 bus, window 14:30-18:30
  - Židlochovice, železniční stanice → Brno, Jírova: ok; slots 14:56, real 14:56; exact / within 3 / all 1 / 1 / 1; 75 min; typed 355
  - Brno, Jírova → Měnín, obchodní středisko: ok; slots 17:15, real 17:15; exact / within 3 / all 1 / 1 / 2; 57 min; typed 14
  - Měnín, obchodní středisko → Židlochovice, železniční stanice: not timed
- **151 + 610**, every 480, 1 bus, window 13:00-16:00
  - Brno, Jírova → Sokolnice, železniční stanice: FEWER; slots 13:15, real 13:15 14:15 15:15; exact / within 3 / all 2 / 2 / 7; 35 min; typed 254
  - Sokolnice, železniční stanice → Dambořice: FEWER; slots 13:56, real 13:26 13:56 14:26 15:26 15:56; exact / within 3 / all 2 / 2 / 21; 35 min; typed 295
  - Dambořice → Sokolnice, železniční stanice: FEWER; slots 14:56, real 13:26 14:26 14:56 15:26; exact / within 3 / all 1 / 1 / 20; 35 min; typed 355
  - Sokolnice, železniční stanice → Brno, Jírova: not timed
- **151 Kobylnice**, every 60, 1 bus, window 13:30-16:30
  - Brno, Jírova → Kobylnice, obecní úřad: ok; slots 13:45 14:45 15:45, real 13:45 14:45 15:45 16:15; exact / within 3 / all 6 / 6 / 7; 27 min; typed 44
  - Kobylnice, obecní úřad → Brno, Jírova: ok; slots 14:12 15:12 16:12, real 13:42 14:12 15:12 16:12; exact / within 3 / all 3 / 3 / 6; 29 min; typed 11
- **151 + 612**, every 480, 1 bus, window 13:00-16:00
  - Sokolnice, železniční stanice → Žatčany, náves: ok; slots 13:04 14:04 15:34, real 13:04 14:04 15:34; exact / within 3 / all 3 / 3 / 3; 6 min; typed 243 303 393
  - Žatčany, náves → Sokolnice, železniční stanice: ok; slots 13:11 14:11 15:41, real 13:11 14:11 15:41; exact / within 3 / all 3 / 3 / 3; 9 min; typed 250 310 400

### 153 Tišnov - Veverská Bítýška - Zastávka - Zbýšov - Oslavany - Ivančice

Ivančice :00 to Tišnov hourly 12:00-16:00 by Veverské Knínice, exact. Back typed at Tišnov :16 on the direct road through Ostrovačice, Veveří (44 minutes to Říčany; 13:16, 15:16); the 14:06 and 16:06 go round by Veverské Knínice and are off the pattern, so the 14:16 and 16:16 slots stand for them 10 minutes late (Step 4 EMPTY on that leg). 4 buses. Short trips Ivančice - Zastávka, Ivančice - Říčany, Tišnov - Veverská Bítýška off the pattern. Tišnov 12:46 and 13:46 to Čebín run on as 321 at 13:00 and 14:00 (blocks): slots of hourly 321 + 320. **After the review (18 Dec):** More buses go to Tišnov than come back; typed as they run: 153 every 480 (Ivančice 12:00, 13:00, 16:00 / Tišnov 13:16, 14:06, 15:16; 3 buses; stop lists the majority: out by Veverské Knínice, back straight) + 153 Zastávka (one bus: Ivančice 14:00 to Tišnov, 16:06 to Zastávka, 18:19 to Ivančice). 4 buses as before. Off: 15:00 from Ivančice (ends at Tišnov). **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Unchanged, every 480 as the buses run (Tišnov back 13:16, 14:06, 15:16, 16:06: no repeating minute). Item 7: the 14:06 round by Veverské Knínice stays on the direct-road leg and is named on the card (a road leg of its own would need the line split into one-bus lines).

- **153**, every 480, 3 buses, window 12:00-17:00
  - Ivančice, náměstí → Tišnov, železniční stanice: ok; slots 12:00 13:00 16:00, real 12:00 13:00 15:00 16:00; exact / within 3 / all 3 / 3 / 5; 111 min; typed 179 239 419
  - Tišnov, železniční stanice → Ivančice, náměstí: ok; slots 13:16 14:06 15:16, real 13:16 14:06 15:16; exact / within 3 / all 3 / 3 / 6; 98 min; typed 255 305 375
- **153 Zastávka**, every 480, 1 bus, window 14:00-19:00
  - Ivančice, náměstí → Tišnov, železniční stanice: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 1; 111 min; typed 299
  - Tišnov, železniční stanice → Zastávka, železniční stanice: FEWER; slots 16:06, real 14:06 15:16 16:06; exact / within 3 / all 1 / 1 / 8; 73 min; typed 425
  - Zastávka, železniční stanice → Ivančice, náměstí: FEWER; slots 18:19, real 14:19 15:19 15:49 16:19 17:19 18:19; exact / within 3 / all 2 / 2 / 19; 35 min; typed 78

### 154 Ivančice - Dolní Kounice - Židlochovice

Ivančice :27 to Židlochovice hourly 12:27-16:27, exact; back past Dolní Kounice :16, read at the knot (16:16 is the 512 bus from Modřice 15:45: block 512/223 -> 154/222; a slot of this line). 4 buses. Židlochovice - Medlov as it runs (12:17, 13:42, 14:42, 15:42; back 12:42, 14:01, 15:01, 16:01), every 480, 1 bus, no ghosts. Short trips off the pattern; Moravské Bránice, u hřbitova and Dolní Kounice, Nové Kounice / u Machových are coverage exceptions on the owner check. **After the review (18 Dec):** Every 480: Ivančice 13:27, 14:27, 15:27, back past Dolní Kounice 14:16, 15:16, 16:16; 4 buses as before. Off: 16:27 (the bus stays at Židlochovice), Židlochovice 15:22 and 17:22. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** 154 every 60 again (Ivančice :27, back past Dolní Kounice :16), typed for 13:00-16:20, 4 buses; the 13:16 stands for the 13:10 from Dolní Kounice (named); the 17:16 and 18:16 run only to Moravské Bránice (named). 154 Medlov every 60 (:42 / :01, 13:42-16:01), 1 bus. Item 2: 512 15:45 -> 154 16:16 stays apart (the 154 trip is a slot of hourly 154); the 512 trip is typed on no line.

- **154**, every 60, 4 buses, window 13:00-16:20
  - Ivančice, náměstí → Židlochovice, železniční stanice: ok; slots 13:27 14:27 15:27, real 13:27 14:27 15:27; exact / within 3 / all 8 / 8 / 8; 74 min; typed 26
  - Židlochovice, železniční stanice → Ivančice, náměstí: ok; slots 13:22 14:22 15:22, real 13:22 14:22 15:22; exact / within 3 / all 7 / 7 / 10; 74 min; typed 21
- **154 Medlov**, every 60, 1 bus, window 13:30-16:30
  - Židlochovice, železniční stanice → Medlov: ok; slots 13:42 14:42 15:42, real 13:42 14:42 15:42; exact / within 3 / all 3 / 3 / 6; 19 min; typed 41
  - Medlov → Židlochovice, železniční stanice: ok; slots 14:01 15:01 16:01, real 14:01 15:01 16:01; exact / within 3 / all 3 / 3 / 6; 20 min; typed 0

### 161 Brno, Zoologická zahrada - Popůvky - Brno, Nemocnice Bohunice

Zoologická zahrada :51 and Bohunice :47 hourly 13:51-18:51 / 13:47-17:47, all exact; 2 buses. Bohunice :07 to Troubsko, Veselka (14:07-18:07, by Popůvky) runs on as 402 :23 back to Bohunice: five IDS JMK block pairs of 28 Sep, all five trips the same on 15 Dec. Through join, one line "161 + 402", 1 bus, window 14:00-18:30 (the line's own anchor window started before 14:07). **After the review (18 Dec):** Both lines typed at the real minutes (every 480): 161 Zoologická zahrada 13:51-18:51, Bohunice 13:47-17:47 and 18:27 (2 buses); 161 + 402 14:07-18:07 / 14:23-18:23 (1). The 18:47 slot without a trip and the 13:07 / 13:23 slots are gone. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** 161 every 60 again (Zoologická zahrada :51, Bohunice :47), typed for 13:30-18:30, 2 buses; the 18:47 stands for the 18:27 (named). 161 + 402 every 60 again (:07 / :23, 14:07-18:23), 1 bus. Item 6: Bohunice 13:17 named (the bus of the 12:21 from Zoologická zahrada, which ends there).

- **161**, every 60, 2 buses, window 13:30-18:30
  - Brno, Zoologická zahrada → Brno, Nemocnice Bohunice: ok; slots 13:51 14:51 15:51 16:51 17:51, real 13:51 14:51 15:51 16:51 17:51; exact / within 3 / all 7 / 7 / 18; 32 min; typed 50
  - Brno, Nemocnice Bohunice → Brno, Zoologická zahrada: ok; slots 13:47 14:47 15:47 16:47 17:47, real 13:47 14:47 15:47 16:47 17:47 18:27; exact / within 3 / all 7 / 7 / 19; 33 min; typed 46
- **161 + 402**, every 60, 1 bus, window 14:00-18:30
  - Brno, Nemocnice Bohunice → Troubsko, Veselka: ok; slots 14:07 15:07 16:07 17:07 18:07, real 14:07 15:07 16:07 17:07 18:07; exact / within 3 / all 5 / 5 / 6; 14 min; typed 6
  - Troubsko, Veselka → Brno, Nemocnice Bohunice: ok; slots 14:23 15:23 16:23 17:23 18:23, real 14:23 15:23 16:23 17:23 18:23; exact / within 3 / all 5 / 5 / 5; 9 min; typed 22

### 163 Tišnov - Dolní Loučky - Níhov - Velká Bíteš

Tišnov :08 (13:08-16:08, 18:08; 17:08 to Křižínkov) by Lubné, Velká Bíteš :30 (15:30, 16:30; 12:53, 14:25 earlier). Anchor 15:30, exact in the window. 3 buses. **After the review (18 Dec):** Every 480: Tišnov 13:08, 14:08, 15:08, 16:08, Velká Bíteš 12:53, 14:25, 15:30, 16:30; 3 buses. Item 8 (3 against 2 in the records): hourly with a 72 + 51 minute round puts three buses on the road at once (15:08-16:21; 28 Sep working 14:08 -> 15:30 -> 18:08, 13:08 -> 14:25 -> 16:08, 15:08 -> 16:30); the records show 7J27385 and 6J60285 most days and 6J95215 and others on some, so a course is missing there. Off: 17:08 to Křižínkov, 18:08, 18:25 to Níhov. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Unchanged, every 480: Tišnov :08 repeats, but the way back does not (12:53, 14:25, 15:30, 16:30), so no interval keeps both ends.

- **163**, every 480, 3 buses, window 12:30-17:00
  - Tišnov, železniční stanice → Velká Bíteš, náměstí: ok; slots 13:08 14:08 15:08 16:08, real 13:08 14:08 15:08 16:08; exact / within 3 / all 4 / 4 / 9; 72 min; typed 247 307 367 427
  - Velká Bíteš, náměstí → Tišnov, železniční stanice: ok; slots 12:53 14:25 15:30 16:30, real 12:53 14:25 15:30 16:30; exact / within 3 / all 4 / 4 / 8; 54 min; typed 232 324 389 449

### 165 Hustopeče - Vranovice - Pohořelice

Pohořelice :24 and Hustopeče :47 hourly, exact, through the centre of Velké Němčice as the 13:24 and 14:24 run. 3 buses. Block 165/73 13:17 Hustopeče -> 530/105 13:45 Drnholec: both off their patterns, one line "165 + 530" every 480 with the real 530 14:25 Drnholec - Vranovice back and an empty run Vranovice - Hustopeče (27 minutes, the 13:17's running time); 1 bus. **After the review (18 Dec):** Stop list now the majority road (main road past Velké Němčice, 4 of the 6 typed trips); the 13:24 and 14:24 through the centre are named; Velké Němčice, škola and obecní úřad are coverage exceptions (no other afternoon trip). **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Item 4: Velké Němčice, škola and obecní úřad are no longer exceptions. New line 165 Velké Němčice, every 480, 1 bus: Vranovice 12:45 through the centre to Hustopeče and Hustopeče 14:27 to Velké Němčice, obecní úřad, then empty to Vranovice (assumed; in reality two buses). The 13:24 and 14:24 through the centre stay slots of 165 every 60 (typed once), named on its card. Owner check and its bus count updated (5 buses).

- **165**, every 60, 3 buses, window 13:00-19:00
  - Pohořelice, náměstí → Hustopeče, autobusové nádraží: ok; slots 13:24 14:24 15:24 16:24 17:24 18:24, real 13:24 14:24 15:24 16:24 17:24 18:24; exact / within 3 / all 9 / 9 / 10; 48 min; typed 23
  - Hustopeče, autobusové nádraží → Pohořelice, náměstí: ok; slots 13:47 14:47 15:47 16:47 17:47 18:47, real 13:47 14:47 15:47 16:47 17:47 18:47; exact / within 3 / all 8 / 8 / 10; 47 min; typed 46
- **165 Velké Němčice**, every 480, 1 bus, window 12:30-15:00
  - Vranovice, železniční stanice → Hustopeče, autobusové nádraží: FEWER; slots 12:45, real 12:45 13:45 14:45; exact / within 3 / all 1 / 1 / 17; 32 min; typed 224
  - Hustopeče, autobusové nádraží → Velké Němčice, obecní úřad: ok; slots 14:27, real 14:27; exact / within 3 / all 1 / 1 / 2; 21 min; typed 326
  - Velké Němčice, obecní úřad → Vranovice, železniční stanice: not timed
- **165 + 530**, every 480, 1 bus, window 13:00-15:00
  - Hustopeče, autobusové nádraží → Vranovice, železniční stanice: ok; slots 13:17, real 13:17; exact / within 3 / all 1 / 1 / 6; 27 min; typed 256
  - Vranovice, železniční stanice → Drnholec: ok; slots 13:45, real 13:45 14:15; exact / within 3 / all 2 / 2 / 10; 30 min; typed 284
  - Drnholec → Vranovice, železniční stanice: ok; slots 14:25, real 13:15 14:25; exact / within 3 / all 1 / 1 / 10; 30 min; typed 324
  - Vranovice, železniční stanice → Hustopeče, autobusové nádraží: not timed

### 210 Bílovice nad Svitavou - Babice nad Svitavou - Ochoz u Brna - Hostěnice

Bílovice :04 :34 :49 to Babice and :22 :37 :52 back (every 15 minus one), Bílovice :20 to Hostěnice and :56 back. The Hostěnice bus takes the :34 / :52 Babice round: one circuit, 2 buses; the remaining Babice slots (:04 :49 / :22 :37) another line, 2 buses. Counted with the pipeline: Babice three a hour as one line and Hostěnice apart would need 3 + 2 = 5 against 4. Anchor 15:30. Ochoz shorts off the pattern. **After the review (18 Dec):** Both every 480: 210 Bílovice :04 :49 14:04-17:49 / Babice 14:07, 14:37, :22 :37 to 17:37 (2); 210 Hostěnice three rounds 14:20 / 14:56 / 15:34 / 15:52 to 16:20 / 16:56 / 17:34 / 17:52 (2). **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Both every 60 again: 210 (:04 :49 / :22 :37) typed for 14:30-18:30, 2 buses; 210 Hostěnice (:20 / :56, then :34 / :52 to Babice) typed for 14:00-17:00, 2 buses. Item 7: the circuit needs 2, not 3: in the 28 Sep working two buses alternate on it and turn at Babice in 1 minute (14:51 -> 14:52, 15:51 -> 15:52, 17:51 -> 17:52); only at 16:52 another bus takes over (210/65 ends at Babice, 210/72 has no bus before it), which the model runs with the same bus (named). The 480 version needed 3 because it typed the 16:35 with a 0-minute turn. Item 6: the 13:36 from Hostěnice (the 12:49 round) named.

- **210**, every 60, 2 buses, window 14:30-18:30
  - Bílovice nad Svitavou, železniční stanice → Babice nad Svitavou, horní zastávka: ok; slots 14:49 15:04 15:49 16:04 16:49 17:04 17:49 18:04, real 14:49 15:04 15:49 16:04 16:49 17:04 17:49 18:04; exact / within 3 / all 17 / 17 / 24; 17 min; typed 3 48
  - Babice nad Svitavou, horní zastávka → Bílovice nad Svitavou, železniční stanice: ok; slots 14:37 15:22 15:37 16:22 16:37 17:22 17:37 18:22, real 14:37 15:22 15:37 16:22 16:37 17:22 17:37 18:22; exact / within 3 / all 12 / 12 / 20; 19 min; typed 21 36
- **210 Hostěnice**, every 60, 2 buses, window 14:00-17:00
  - Bílovice nad Svitavou, železniční stanice → Hostěnice, obecní úřad: ok; slots 14:20 15:20 16:20, real 14:20 15:20 16:20; exact / within 3 / all 5 / 8 / 9; 27 min; typed 19
  - Hostěnice, obecní úřad → Bílovice nad Svitavou, železniční stanice: ok; slots 14:56 15:56 16:56, real 14:56 15:56 16:56; exact / within 3 / all 3 / 4 / 7; 30 min; typed 55
  - Bílovice nad Svitavou, železniční stanice → Babice nad Svitavou, horní zastávka: ok; slots 14:34 15:34 16:34, real 14:34 15:34 16:35; exact / within 3 / all 5 / 7 / 8; 17 min; typed 33
  - Babice nad Svitavou, horní zastávka → Bílovice nad Svitavou, železniční stanice: ok; slots 14:52 15:52 16:52, real 14:52 15:52 16:52; exact / within 3 / all 6 / 6 / 11; 19 min; typed 51

### 302 Kuřim - Jinačovice - Rozdrojovice - Brno

Run by ČSAD Tišnov (729302) and DPMB (738302); DPMB's trips come from its version valid to 12 Dec, each confirmed in the 18 Dec feed (same trip number and departure; 25 trips). Zoologická zahrada :13 / :43 and Kuřim :23 / :53 every 30, exact, 3 buses. Zoologická zahrada - U Luhu every 30 (:28 / :58 out, :19 / :49 back, 14:28-17:49, both operators' trips), exact, 1 bus. No trip is typed twice (slot ledger). The records show DPMB 7537 and 7539 on 302. **After the review (18 Dec):** 302 every 480: Zoologická zahrada 13:13, 14:13-17:13 / Kuřim 13:23, 14:23-17:23 (3; item 8: the every-30 timetable with 17- and 27-minute turns needs 3, the records show two ČSAD plates most days and more on some; the 28 Sep feed leaves the Kuřim turns ambiguous, so no regroup). 302 U Luhu every 480: 14:28-17:28 / 14:49-17:49 (1). **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Both every 30 again: 302 (:13 / :43, :23 / :53) typed for 14:00-17:30, 3 buses (the evening 18:17-19:47 are 4 minutes off the :13 / :43, named; the 13:43, 17:43 Jinačovice only and other repeats named); 302 U Luhu (:28 / :58, :19 / :49) runs 14:28-17:49, 1 bus.

- **302**, every 30, 3 buses, window 14:00-17:30
  - Brno, Zoologická zahrada → Kuřim, železniční stanice: ok; slots 14:13 14:43 15:13 15:43 16:13 16:43 17:13, real 14:13 14:43 15:13 15:43 16:13 16:43 17:13; exact / within 3 / all 11 / 12 / 22; 23 min; typed 12
  - Kuřim, železniční stanice → Brno, Zoologická zahrada: ok; slots 14:23 14:53 15:23 15:53 16:23 16:53 17:23, real 14:23 14:53 15:23 15:53 16:23 16:53 17:23; exact / within 3 / all 18 / 19 / 20; 23 min; typed 22
- **302 U Luhu**, every 30, 1 bus, window 14:20-17:50
  - Brno, Zoologická zahrada → Brno, U Luhu: ok; slots 14:28 14:58 15:28 15:58 16:28 16:58 17:28, real 14:28 14:58 15:28 15:58 16:28 16:58 17:28; exact / within 3 / all 7 / 7 / 17; 7 min; typed 27
  - Brno, U Luhu → Brno, Zoologická zahrada: ok; slots 14:49 15:19 15:49 16:19 16:49 17:19 17:49, real 14:49 15:19 15:49 16:19 16:49 17:19 17:49; exact / within 3 / all 7 / 8 / 21; 7 min; typed 18

### 303 Brno - Veverská Bítýška

Run by ČSAD Tišnov (729303) and DPMB (738053, 26 trips confirmed as for 302). Out every 30: :43 by Mečkov (12:43-18:43) and :13 by Hvozdec (14:13-19:13; 13:13 by Mečkov). Back by Mečkov :21 and :51. Two lines every 60, 1 bus each: Mečkov :43 / :21, and Hvozdec out :13 with Mečkov back :51 (window 14:00-16:00), both exact. Hvozdec back trips 12:15, 12:45, 17:15 off the pattern. Records: DPMB 2914, 2911, 2676 and SOR NS 12 buses on 303. **After the review (18 Dec):** 303 every 480: 13:43-16:43, 18:43 / 13:21-16:21, 18:21 (1); 303 Hvozdec every 480: 14:13, 15:13, 16:13 / 13:51, 14:51, 15:51 (1). **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Both every 60 again: 303 (:43 / :21 by Mečkov) typed for 13:00-19:00 (the 17:21 stands for the 17:15 by Hvozdec), 1 bus; 303 Hvozdec (:13 by Hvozdec, :51 back by Mečkov) typed for 13:30-16:30, 1 bus (the :51 back from 16:51 has no real trip, named).

- **303**, every 60, 1 bus, window 13:00-19:00
  - Brno, Zoologická zahrada → Veverská Bítýška, náměstí: ok; slots 13:43 14:43 15:43 16:43 17:43 18:43, real 13:13 13:43 14:43 15:43 16:43 17:43 18:43; exact / within 3 / all 10 / 10 / 16; 21 min; typed 42
  - Veverská Bítýška, náměstí → Brno, Zoologická zahrada: ok; slots 13:21 14:21 15:21 16:21 17:21(-) 18:21, real 13:21 14:21 15:21 16:21 18:21; exact / within 3 / all 9 / 9 / 10; 19 min; typed 20
- **303 Hvozdec**, every 60, 1 bus, window 13:30-16:30
  - Brno, Zoologická zahrada → Veverská Bítýška, náměstí: ok; slots 14:13 15:13 16:13, real 14:13 15:13 16:13; exact / within 3 / all 11 / 11 / 11; 25 min; typed 12
  - Veverská Bítýška, náměstí → Brno, Zoologická zahrada: ok; slots 13:51 14:51 15:51, real 13:51 14:51 15:51; exact / within 3 / all 4 / 4 / 5; 19 min; typed 50

### 304 Brno - Česká - Kuřim

Every 30 both ways. The :38 buses from Královo Pole and the :06 buses back go round by Kuřim, TE (out 15:38, 16:38, 17:08, 17:38; back 16:06, 17:06; 14:33, 18:03), which otherwise has only 841314 in the afternoon. One line every 60 with both ends twice: NC :08 straight / Podlesí :38 straight, NC :38 by TE / Podlesí :06 by TE; 5 buses (every 30 on one road needed 4: serving TE costs one). The 15:06 back runs by Prefa, not TE (Step 4 EMPTY on that slot). Town shuttle Díly - Záhoří every 30, 1 bus. **After the review (18 Dec):** Four one-bus lines as the buses run (28 Sep working), each trip with its own road (straight, by Prefa or by TE; item 3): 304, 304 Prefa, 304 Královo Pole, 304 TE; 4 buses instead of 5 and no ghost slots. Two short empty runs close rounds (Kuřim, TOS -> Podlesí, Královo Pole, nádraží -> NC; estimated). 304 Kuřim every 480: Díly 14:15-17:45, Záhoří 13:59-17:29 (1). **After the confirming review (18 Dec, third pass; replaces the above where they differ):** 304 TE now also runs 18:58 to Podlesí and 19:55 back (28 Sep working 304/118 -> 119 -> 120; item 6). 304 Kuřim every 30 again (Díly :15 / :45, Záhoří :29 / :59, 13:59-18:15), 1 bus. The four one-bus 304 lines stay every 480 (roads differ by trip).

- **304**, every 480, 1 bus, window 12:30-18:30
  - Kuřim, Podlesí → Brno, NC Královo Pole: ok; slots 12:55, real 12:55; exact / within 3 / all 1 / 1 / 1; 36 min; typed 234
  - Brno, NC Královo Pole → Kuřim, Podlesí: ok; slots 13:38, real 13:03 13:38; exact / within 3 / all 1 / 1 / 4; 42 min; typed 277
  - Kuřim, Podlesí → Brno, NC Královo Pole: ok; slots 14:33, real 14:33; exact / within 3 / all 1 / 1 / 1; 43 min; typed 332
  - Brno, NC Královo Pole → Kuřim, Podlesí: ok; slots 15:38, real 15:38; exact / within 3 / all 1 / 1 / 1; 42 min; typed 397
  - Kuřim, Podlesí → Brno, NC Královo Pole: ok; slots 16:38, real 16:38; exact / within 3 / all 1 / 1 / 2; 38 min; typed 457
  - Brno, NC Královo Pole → Kuřim, Podlesí: ok; slots 17:38, real 17:38; exact / within 3 / all 1 / 1 / 2; 42 min; typed 37
- **304 Prefa**, every 480, 1 bus, window 13:00-19:00
  - Kuřim, Podlesí → Brno, NC Královo Pole: ok; slots 13:25, real 13:25; exact / within 3 / all 1 / 1 / 1; 36 min; typed 264
  - Brno, NC Královo Pole → Kuřim, Podlesí: ok; slots 14:08, real 14:08; exact / within 3 / all 1 / 1 / 1; 40 min; typed 307
  - Kuřim, Podlesí → Brno, NC Královo Pole: ok; slots 15:06, real 15:06; exact / within 3 / all 1 / 1 / 1; 40 min; typed 365
  - Brno, NC Královo Pole → Kuřim, Podlesí: ok; slots 16:08, real 16:08; exact / within 3 / all 1 / 1 / 1; 40 min; typed 427
  - Kuřim, Podlesí → Brno, NC Královo Pole: ok; slots 17:06, real 17:06; exact / within 3 / all 1 / 1 / 2; 40 min; typed 5
  - Brno, NC Královo Pole → Kuřim, TOS: FEWER; slots 18:08, real 13:03 13:38 14:08 14:38 15:08 15:38 16:08 16:38 17:08 17:38 18:08 18:58; exact / within 3 / all 1 / 1 / 18; 35 min; typed 67
  - Kuřim, TOS → Kuřim, Podlesí: not timed
- **304 Královo Pole**, every 480, 1 bus, window 14:30-18:30
  - Brno, NC Královo Pole → Kuřim, Podlesí: ok; slots 14:38, real 14:38; exact / within 3 / all 1 / 1 / 1; 42 min; typed 337
  - Kuřim, Podlesí → Brno, NC Královo Pole: ok; slots 15:38, real 15:38; exact / within 3 / all 1 / 1 / 1; 38 min; typed 397
  - Brno, NC Královo Pole → Kuřim, Podlesí: ok; slots 16:38, real 16:38; exact / within 3 / all 1 / 1 / 1; 42 min; typed 457
  - Kuřim, Podlesí → Brno, Královo Pole, nádraží: FEWER; slots 17:36, real 14:33 15:06 15:38 16:06 16:38 17:06 17:36 18:03; exact / within 3 / all 1 / 1 / 25; 35 min; typed 35
  - Brno, Královo Pole, nádraží → Brno, NC Královo Pole: not timed
- **304 TE**, every 480, 1 bus, window 15:00-20:30
  - Brno, NC Královo Pole → Kuřim, Podlesí: ok; slots 15:08, real 15:08; exact / within 3 / all 1 / 1 / 1; 40 min; typed 367
  - Kuřim, Podlesí → Brno, NC Královo Pole: ok; slots 16:06, real 16:06; exact / within 3 / all 1 / 1 / 2; 40 min; typed 425
  - Brno, NC Královo Pole → Kuřim, Podlesí: ok; slots 17:08, real 17:08; exact / within 3 / all 1 / 1 / 1; 42 min; typed 7
  - Kuřim, Podlesí → Brno, NC Královo Pole: ok; slots 18:03, real 18:03 18:55; exact / within 3 / all 1 / 1 / 4; 43 min; typed 62
  - Brno, NC Královo Pole → Kuřim, Podlesí: ok; slots 18:58, real 18:58; exact / within 3 / all 1 / 1 / 3; 35 min; typed 117
  - Kuřim, Podlesí → Brno, NC Královo Pole: ok; slots 19:55, real 19:55; exact / within 3 / all 2 / 2 / 2; 36 min; typed 174
- **304 Kuřim**, every 30, 1 bus, window 14:00-18:00
  - Kuřim, Díly pod sv. Jánem → Kuřim, Záhoří: ok; slots 14:15 14:45 15:15 15:45 16:15 16:45 17:15 17:45, real 14:15 14:45 15:15 15:45 16:15 16:45 17:15 17:45; exact / within 3 / all 13 / 13 / 15; 13 min; typed 14
  - Kuřim, Záhoří → Kuřim, Díly pod sv. Jánem: ok; slots 14:29 14:59 15:29 15:59 16:29 16:59 17:29 17:59, real 14:29 14:59 15:29 15:59 16:29 16:59 17:29 17:59; exact / within 3 / all 12 / 12 / 13; 11 min; typed 28

### 311 Tišnov - Drásov - Kuřim

Kuřim, železniční stanice :23 (14:13 from Prefa included) and Tišnov :09 hourly, exact. 2 buses. Some trips run on to Kuřim, Prefa or TE (on 314, 304, 312). The 18:55 from Drásov is 320 + 311. **After the review (18 Dec):** Every 480: Kuřim 13:23-18:23 / Tišnov 13:09-17:09, 19:10; 2 buses. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 60 again (:23 / :09), typed for 12:00-20:00, 2 buses; the 18:09 from Tišnov has no real trip (named).

- **311**, every 60, 2 buses, window 12:00-20:00
  - Kuřim, železniční stanice → Tišnov, železniční stanice: ok; slots 12:23 13:23 14:23 15:23 16:23 17:23 18:23 19:23, real 12:23 13:23 14:23 15:23 16:23 17:23 18:23 19:23; exact / within 3 / all 17 / 17 / 20; 22 min; typed 22
  - Tišnov, železniční stanice → Kuřim, železniční stanice: ok; slots 12:09 13:09 14:09 15:09 16:09 17:09 18:09(-) 19:09, real 12:09 13:09 14:09 14:39 15:09 16:09 17:09 19:10; exact / within 3 / all 10 / 12 / 18; 24 min; typed 8

### 312 Tišnov - Veverská Bítýška - Kuřim

Passing check EACH WAY at Kuřim, poliklinika: the trips that start at Kuřim, TE or škola Jungmannova pass it before the station; their stops are on 304. Kuřim, železniční stanice :23 (14:23-18:23, some from TE or škola Jungmannova) and Tišnov :36 (13:36-17:36) hourly, exact. 3 buses. Kuřim - Lažánky / Braníškov: Kuřim :53 (14:53-17:53) and Lažánky :36 (14:36 from Braníškov, 16:36, 17:36), 4 and 3 at a repeating minute: own line, every 60, window 16:00-18:00, exact, 2 buses. FEWER on its legs: the :23 trips of 312 also pass Lažánky (two lines interleave). **After the review (18 Dec):** 312 every 480: Kuřim 12:23, 14:23-18:23 / Tišnov 13:36-17:36, 18:37 (3; stop lists the majority: out without Úsuší, back by Úsuší; the others named). 312 Lažánky every 480: 13:53-17:53 / 13:03, 14:36-17:36 (2). **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Both every 60 again: 312 (:23 / :36) typed for 14:00-19:00, 3 buses; 312 Lažánky (:53 / :36) typed for 14:00-18:00, 2 buses; the 13:23, 19:36 and the Lažánky 13:36, 18:36, 18:53 repeats named; the 13:16, 14:00 and 15:08 short trips named.

- **312**, every 60, 3 buses, window 14:00-19:00
  - Kuřim, železniční stanice → Tišnov, železniční stanice: ok; slots 14:23 15:23 16:23 17:23 18:23, real 14:23 15:23 16:23 17:23 18:23; exact / within 3 / all 13 / 13 / 14; 57 min; typed 22
  - Tišnov, železniční stanice → Kuřim, železniční stanice: ok; slots 14:36 15:36 16:36 17:36 18:36, real 14:36 15:06 15:36 16:36 17:36 18:37; exact / within 3 / all 9 / 13 / 14; 57 min; typed 35
- **312 Lažánky**, every 60, 2 buses, window 14:00-18:00
  - Kuřim, železniční stanice → Lažánky: FEWER; slots 14:53 15:53 16:53 17:53, real 14:23 14:53 15:23 15:53 16:23 16:53 17:23 17:53; exact / within 3 / all 6 / 6 / 21; 26 min; typed 52
  - Lažánky → Kuřim, železniční stanice: FEWER; slots 14:36 15:36 16:36 17:36, real 14:03 14:36 15:06 15:36 16:03 16:36 17:06 17:36; exact / within 3 / all 4 / 6 / 20; 27 min; typed 35

### 314 Tišnov - Kuřim

A works line at the shift times: Tišnov 5:23, 13:23, 21:13 and Kuřim, Prefa 5:55, 14:07, 22:08 (plus 4:53 and 14:47). Every 480 at 13:23 / 14:07, as shift lines are typed; 1 bus. The only line here for Kuřim, Prefa (302 and 311 trips end there only now and then).

- **314**, every 480, 1 bus, window 13:00-15:00
  - Tišnov, železniční stanice → Kuřim, Prefa: ok; slots 13:23, real 13:23; exact / within 3 / all 2 / 2 / 3; 27 min; typed 262
  - Kuřim, Prefa → Tišnov, železniční stanice: ok; slots 14:07, real 14:07 14:47; exact / within 3 / all 1 / 2 / 4; 29 min; typed 306

### 320 Sentice - Čebín - Drásov - Malhostovice - Lipůvka

From Sentice :24 past Čebín :30 hourly, in turn to Nuzířov and Lipůvka, back past Nuzířov :12 to Čebín :28. On the card of 321 (321 + 320). Block 320/20 18:47 Nuzířov -> 311/82 18:55 Drásov - Tišnov: both off their patterns, one line "320 + 311" every 480 with an empty return, 1 bus. **After the review (18 Dec):** 320 + 311 unchanged. The 320 trips are on 321 + 320, now every 120 alternating Lipůvka and Nuzířov.

- **320 + 311**, every 480, 1 bus, window 18:30-20:30
  - Malhostovice, Nuzířov → Drásov, náměstí: ok; slots 18:47, real 18:47; exact / within 3 / all 1 / 1 / 5; 7 min; typed 106
  - Drásov, náměstí → Tišnov, železniční stanice: ok; slots 18:55, real 18:55; exact / within 3 / all 1 / 1 / 2; 9 min; typed 114
  - Tišnov, železniční stanice → Malhostovice, Nuzířov: not timed

### 321 Sentice - Čebín - Drásov - Skalička

Čebín :00 to Skalička and Skalička :37 back past Čebín to Sentice :04 hourly 13:00-18:00, exact. At Sentice the bus leaves as 320 at :24 and comes back to Čebín at :28 for the next 321. One circuit "321 + 320" every 60, 3 buses; with the pipeline apart (each with an empty run between Sentice and Čebín) 2 + 2 = 4: the switching join saves a bus. Every bus runs to Lipůvka (every second one turns at Nuzířov in reality). The 13:00 and 14:00 are 153 buses (blocks), slots of this line. **After the review (18 Dec):** Item 5: 321 + 320 every 120 with Čebín, Skalička and Sentice twice, so the buses alternate Lipůvka (Čebín :30 odd hours, back :06) and Nuzířov (Čebín :30 even hours, back :12) as the real ones; the 320 legs are timed at Čebín :30, where the 13:30 and 18:30 start. 3 buses as before, no ghost slots. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Item 7: the card no longer calls 321 hourly; the 153 -> 321 through buses (Čebín 13:00, 14:00) stay apart because the 321 trips are slots of the every-120 circuit 321 + 320; the 153 Tišnov - Čebín trips are typed on no line.

- **321 + 320**, every 120, 3 buses, window 15:30-17:30
  - Čebín, železniční stanice → Skalička, chaloupky: ok; slots 16:00, real 16:00; exact / within 3 / all 3 / 3 / 7; 21 min; typed 59
  - Skalička, chaloupky → Sentice, obecní úřad: ok; slots 16:37, real 16:37; exact / within 3 / all 3 / 3 / 7; 27 min; typed 96
  - Sentice, obecní úřad → Lipůvka: ok; slots 17:24, real 17:24; exact / within 3 / all 3 / 3 / 5; 27 min; typed 23
  - Lipůvka → Čebín, železniční stanice: ok; slots 16:06, real 16:06; exact / within 3 / all 3 / 3 / 5; 22 min; typed 65
  - Čebín, železniční stanice → Skalička, chaloupky: ok; slots 17:00, real 17:00; exact / within 3 / all 3 / 3 / 4; 21 min; typed 119
  - Skalička, chaloupky → Sentice, obecní úřad: ok; slots 15:37, real 15:37; exact / within 3 / all 3 / 3 / 4; 27 min; typed 36
  - Sentice, obecní úřad → Malhostovice, Nuzířov: ok; slots 16:24, real 16:24; exact / within 3 / all 5 / 5 / 5; 21 min; typed 83
  - Malhostovice, Nuzířov → Čebín, železniční stanice: ok; slots 17:12, real 17:12; exact / within 3 / all 4 / 4 / 4; 16 min; typed 11

### 331 Tišnov - Březina - Vohančice - Deblín

Tišnov :57 to Pejškov by Březina and Heroltice, back :20 by Vohančice (17:20, 18:20), a loop of one bus; anchor 17:00, exact. 13:57 Deblín trip off the pattern. **After the review (18 Dec):** Every 480 as the bus runs: 12:47 / 13:10, 14:57 / 15:40, 16:57 / 17:20, 17:57 / 18:20, each trip with its own road; 1 bus. Off: the 13:57 Deblín round (a second bus) and 15:57.

- **331**, every 480, 1 bus, window 12:30-18:30
  - Tišnov, železniční stanice → Tišnov, Pejškov: ok; slots 12:47, real 12:47; exact / within 3 / all 1 / 1 / 2; 21 min; typed 226
  - Tišnov, Pejškov → Tišnov, železniční stanice: ok; slots 13:10, real 13:10; exact / within 3 / all 2 / 2 / 4; 21 min; typed 249
  - Tišnov, železniční stanice → Tišnov, Pejškov: FEWER; slots 14:57, real 13:57 14:57 15:57; exact / within 3 / all 1 / 1 / 5; 21 min; typed 356
  - Tišnov, Pejškov → Tišnov, železniční stanice: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 2; 21 min; typed 399
  - Tišnov, železniční stanice → Tišnov, Pejškov: ok; slots 16:57, real 16:57; exact / within 3 / all 1 / 1 / 1; 21 min; typed 476
  - Tišnov, Pejškov → Tišnov, železniční stanice: ok; slots 17:20, real 17:20; exact / within 3 / all 1 / 1 / 1; 11 min; typed 19
  - Tišnov, železniční stanice → Tišnov, Pejškov: ok; slots 17:57, real 17:57; exact / within 3 / all 1 / 1 / 2; 21 min; typed 56
  - Tišnov, Pejškov → Tišnov, železniční stanice: ok; slots 18:20, real 18:20; exact / within 3 / all 1 / 1 / 2; 11 min; typed 79

### 332 Tišnov - Hluboké Dvory - Rašov - Lomnice

Tišnov :36 every hour to a different end, two buses seen in the minutes. Each is typed as it runs, every 480: 12:36 Lomnice / 13:32 back, 14:36 Rašov / 15:55, 16:36 Hluboké Dvory / 17:29, 18:06 Rašov / 18:55; and 13:36 Hluboké Dvory / 14:29, 15:36 Bukovice / 16:14 to Hluboké Dvory, then empty to Tišnov. 1 bus each.

- **332**, every 480, 1 bus, window 12:30-19:30
  - Tišnov, železniční stanice → Lomnice, náměstí: ok; slots 12:36, real 12:36; exact / within 3 / all 1 / 1 / 2; 54 min; typed 215
  - Lomnice, škola → Tišnov, železniční stanice: ok; slots 13:32, real 13:32; exact / within 3 / all 1 / 1 / 1; 37 min; typed 271
  - Tišnov, železniční stanice → Rašov, hostinec: ok; slots 14:36, real 14:36; exact / within 3 / all 1 / 1 / 4; 38 min; typed 335
  - Rašov, hostinec → Tišnov, železniční stanice: ok; slots 15:55, real 15:55; exact / within 3 / all 1 / 1 / 3; 26 min; typed 414
  - Tišnov, železniční stanice → Hluboké Dvory: ok; slots 16:36, real 16:36; exact / within 3 / all 1 / 1 / 1; 22 min; typed 455
  - Hluboké Dvory → Tišnov, železniční stanice: ok; slots 17:29, real 17:29; exact / within 3 / all 1 / 1 / 2; 22 min; typed 28
  - Tišnov, železniční stanice → Rašov, hostinec: ok; slots 18:06, real 18:06; exact / within 3 / all 1 / 1 / 1; 38 min; typed 65
  - Rašov, hostinec → Tišnov, železniční stanice: ok; slots 18:55, real 18:55; exact / within 3 / all 1 / 1 / 1; 26 min; typed 114
- **332 Bukovice**, every 480, 1 bus, window 13:30-16:30
  - Tišnov, železniční stanice → Hluboké Dvory: ok; slots 13:36, real 13:36; exact / within 3 / all 1 / 1 / 2; 24 min; typed 275
  - Hluboké Dvory → Tišnov, železniční stanice: ok; slots 14:29, real 14:29; exact / within 3 / all 1 / 1 / 1; 22 min; typed 328
  - Tišnov, železniční stanice → Bukovice, rozcestí 1.0: ok; slots 15:36, real 14:36 15:36; exact / within 3 / all 1 / 1 / 9; 33 min; typed 395
  - Bukovice, rozcestí 1.0 → Hluboké Dvory: ok; slots 16:14, real 16:14; exact / within 3 / all 1 / 1 / 5; 11 min; typed 433
  - Hluboké Dvory → Tišnov, železniční stanice: not timed

### 333 Tišnov - Lomnice - Brumov - Osiky

To Osiky: Tišnov 13:07, 14:07, 15:07, 16:07, back from Osiky 14:15, 15:11, 16:05, 17:35; to Lomnice only: Tišnov 13:37, 14:37, 15:37, 17:07, back 14:05, 15:05, 16:00, 17:30. The minutes back do not repeat, so both are typed as they run (every 480): 2 buses and 1 bus, no slot without a real trip. The Lomnice trips 12:19, 12:37, 17:00, 18:07, 19:00 are on 340 + 333. **After the review (18 Dec):** Stop lists checked (item 3): 333 back follows 3 of 4 (the 15:11 by its own road named), 333 Lomnice back 3 of 4 by Lomnička, u Hamru (the 16:00 named). **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Item 6: the 12:07 / 13:30 Lomnice round (one bus, an hour at Lomnice) and the 18:39 to Osiky are named off the pattern.

- **333**, every 480, 2 buses, window 13:00-18:30
  - Tišnov, železniční stanice → Osiky, točna: ok; slots 13:07 14:07 15:07 16:07, real 13:07 14:07 15:07 16:07; exact / within 3 / all 4 / 4 / 9; 48 min; typed 246 306 366 426
  - Osiky, točna → Tišnov, železniční stanice: ok; slots 14:15 15:11 16:05 17:35, real 14:15 15:11 16:05 17:35; exact / within 3 / all 4 / 5 / 9; 46 min; typed 34 314 370 424
- **333 Lomnice**, every 480, 1 bus, window 13:00-18:00
  - Tišnov, železniční stanice → Lomnice, náměstí: ok; slots 13:37 14:37 15:37 17:07, real 13:37 14:37 15:37 17:07; exact / within 3 / all 8 / 8 / 15; 22 min; typed 6 276 336 396
  - Lomnice, náměstí → Tišnov, železniční stanice: FEWER; slots 14:05 15:05 16:00 17:30, real 13:30 14:05 15:05 16:00 17:00 17:30; exact / within 3 / all 6 / 6 / 14; 17 min; typed 29 304 364 419

### 334 Tišnov - Štěpánovice - Doubravník - Nedvědice

Not modelled: two morning trips Tišnov - Borač - Tišnov; Borač and Doubravník are on 841314.

### 335 Tišnov - Olší - Drahonín - Dolní Rožínka

Tišnov :36 every hour, in turn to Dolní Rožínka (14:36, 16:36, 18:36) and Drahonín (15:36, 17:36). One line every 120 with Tišnov twice: back from Dolní Rožínka :35 by Bukov and Moravecké Pavlovice (as the 14:35, the only service of those two stops), from Drahonín :04. Anchor 15:00, exact in the window; 2 buses. The 16:28 from Dolní Rožínka is 7 minutes off. **After the review (18 Dec):** Two one-bus lines as they run: 335 (Tišnov 13:06 DR, back 14:35, 15:36 Drahonín, 16:04, 16:36 DR, 18:35) and 335 Dolní Rožínka (DR 13:35, 14:36, 16:28, 18:36); 2 buses. Off: DR 12:35, Tišnov 17:36 to Drahonín. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Item 5: 335 Dolní Rožínka follows the 28 Sep working 335/22 -> 23 -> 28 -> 29 (16:28 back to Tišnov, 17:36 to Drahonín), then empty to Tišnov (assumed) and 18:36 to Dolní Rožínka (no bus before it in the working), which closes the round; the 17:36 to Drahonín is now typed. 335 keeps 13:06 / 14:35 / 15:36 / 16:04 / 16:36 / 18:35 (links 15:21 -> 15:36 and 16:31 -> 16:36 assumed: in the working those buses come from 312 and 332). 2 buses.

- **335**, every 480, 1 bus, window 13:00-19:30
  - Tišnov, železniční stanice → Dolní Rožínka, autobusová stanice: ok; slots 13:06, real 13:06; exact / within 3 / all 1 / 1 / 2; 53 min; typed 245
  - Dolní Rožínka, autobusová stanice → Tišnov, železniční stanice: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 2; 46 min; typed 334
  - Tišnov, železniční stanice → Drahonín: FEWER; slots 15:36, real 13:06 14:36 15:36 16:36; exact / within 3 / all 1 / 1 / 7; 25 min; typed 395
  - Drahonín → Tišnov, železniční stanice: FEWER; slots 16:04, real 13:54 16:04 18:54; exact / within 3 / all 1 / 1 / 9; 27 min; typed 423
  - Tišnov, železniční stanice → Dolní Rožínka, autobusová stanice: ok; slots 16:36, real 16:36; exact / within 3 / all 1 / 1 / 2; 43 min; typed 455
  - Dolní Rožínka, autobusová stanice → Tišnov, železniční stanice: ok; slots 18:35, real 18:35; exact / within 3 / all 1 / 1 / 2; 46 min; typed 94
- **335 Dolní Rožínka**, every 480, 1 bus, window 13:30-19:30
  - Dolní Rožínka, autobusová stanice → Tišnov, železniční stanice: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 1 / 3; 46 min; typed 274
  - Tišnov, železniční stanice → Dolní Rožínka, autobusová stanice: ok; slots 14:36, real 14:36; exact / within 3 / all 2 / 2 / 2; 43 min; typed 335
  - Dolní Rožínka, autobusová stanice → Tišnov, železniční stanice: ok; slots 16:28, real 16:28; exact / within 3 / all 1 / 1 / 1; 38 min; typed 447
  - Tišnov, železniční stanice → Drahonín: ok; slots 17:36, real 17:36 18:36; exact / within 3 / all 2 / 2 / 5; 25 min; typed 35
  - Drahonín → Tišnov, železniční stanice: not timed
  - Tišnov, železniční stanice → Dolní Rožínka, autobusová stanice: ok; slots 18:36, real 18:36; exact / within 3 / all 1 / 1 / 2; 43 min; typed 95

### 336 Tišnov - Dolní Loučky - (Skryje) - Řikonín - Vratislávka - Strážek

Tišnov :38 every hour, in turn to Strážek (even hours) and Skryje (odd). Strážek every 120 (out 14:38, 16:38, 18:38; back :41 odd: 15:41; the 12:41 and 14:41 are off), 1 bus. Skryje every 120 (13:38, 15:38, 17:38; back 14:02), window 13:30-15:30, 1 bus; the 16:37 back is off the pattern. **After the review (18 Dec):** Two one-bus lines as they run: 336 (Strážek 12:41, Tišnov 13:38 Skryje, 14:02, 14:38 Strážek, 15:41, 16:38) and 336 Skryje (13:08 Strážek, 14:41, 15:38 Skryje, 16:37); 2 buses. Off: 17:38, 18:38.

- **336**, every 480, 1 bus, window 12:30-17:00
  - Strážek → Tišnov, železniční stanice: ok; slots 12:41, real 12:41; exact / within 3 / all 1 / 1 / 4; 40 min; typed 220
  - Tišnov, železniční stanice → Skryje: ok; slots 13:38, real 13:38; exact / within 3 / all 1 / 1 / 4; 23 min; typed 277
  - Skryje → Tišnov, železniční stanice: ok; slots 14:02, real 14:02; exact / within 3 / all 1 / 1 / 4; 24 min; typed 301
  - Tišnov, železniční stanice → Strážek: ok; slots 14:38, real 14:38; exact / within 3 / all 2 / 2 / 3; 37 min; typed 337
  - Strážek → Tišnov, železniční stanice: ok; slots 15:41, real 15:41; exact / within 3 / all 1 / 1 / 1; 40 min; typed 400
  - Tišnov, železniční stanice → Strážek: ok; slots 16:38, real 16:38; exact / within 3 / all 1 / 1 / 3; 37 min; typed 457
- **336 Skryje**, every 480, 1 bus, window 13:00-17:00
  - Tišnov, železniční stanice → Strážek: ok; slots 13:08, real 13:08; exact / within 3 / all 1 / 1 / 1; 37 min; typed 247
  - Strážek → Tišnov, železniční stanice: ok; slots 14:41, real 14:41; exact / within 3 / all 1 / 1 / 2; 40 min; typed 340
  - Tišnov, železniční stanice → Skryje: ok; slots 15:38, real 15:38; exact / within 3 / all 1 / 1 / 2; 23 min; typed 397
  - Skryje → Tišnov, železniční stanice: ok; slots 16:37, real 16:37; exact / within 3 / all 1 / 1 / 1; 24 min; typed 456

### 340 Lomnice - Běleč - Doubravník - Pernštejnské Jestřabí, Maňová

One bus all afternoon, also running 333 between Lomnice and Tišnov: blocks of 28 Sep, trips unchanged on 15 Dec: 340/8 12:02 -> 333/28 12:19, 340/14 16:50 -> 333/44 17:00, 333/49 18:07 -> 340/15 18:30, 340/16 18:50 -> 333/52 19:00. The 12:19 pair fits: the bus is back at Lomnice by 333/29 (12:37 - 12:59) before the 13:28 to Doubravník (typed at Lomnice, náměstí 13:30). One line "340 + 333" every 480 with every trip as it runs, then empty to Běleč (estimated 30 minutes): 1 bus. FEWER flags on its legs: other buses' trips between the same stops.

- **340 + 333**, every 480, 1 bus, window 12:00-19:30
  - Běleč, Křeptov → Lomnice, náměstí: ok; slots 12:02, real 12:02; exact / within 3 / all 1 / 1 / 2; 17 min; typed 181
  - Lomnice, náměstí → Tišnov, železniční stanice: FEWER; slots 12:19, real 12:19 12:30 13:30 14:05; exact / within 3 / all 1 / 1 / 8; 17 min; typed 198
  - Tišnov, železniční stanice → Lomnice, náměstí: FEWER; slots 12:37, real 12:07 12:37 13:07 13:37 14:07 14:37 15:07; exact / within 3 / all 1 / 1 / 15; 22 min; typed 216
  - Lomnice, náměstí → Doubravník, náměstí: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 2; 29 min; typed 269
  - Doubravník, náměstí → Pernštejnské Jestřabí, Maňová: ok; slots 14:38, real 14:38; exact / within 3 / all 1 / 1 / 2; 5 min; typed 337
  - Pernštejnské Jestřabí, Maňová → Lomnice, náměstí: ok; slots 14:56, real 14:56; exact / within 3 / all 1 / 1 / 2; 33 min; typed 355
  - Lomnice, náměstí → Běleč, Křeptov: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 2; 18 min; typed 389
  - Běleč, Křeptov → Lomnice, náměstí: FEWER; slots 16:12, real 12:02 15:12 16:12; exact / within 3 / all 1 / 1 / 5; 17 min; typed 431
  - Lomnice, náměstí → Běleč, Křeptov: ok; slots 16:30, real 16:30 18:30; exact / within 3 / all 1 / 1 / 3; 18 min; typed 449
  - Běleč, Křeptov → Lomnice, náměstí: FEWER; slots 16:50, real 15:12 16:12 16:50; exact / within 3 / all 1 / 1 / 4; 9 min; typed 469
  - Lomnice, náměstí → Tišnov, železniční stanice: FEWER; slots 17:00, real 14:40 15:05 15:30 16:00 16:30 17:00 17:30 18:00; exact / within 3 / all 1 / 1 / 13; 21 min; typed 479
  - Tišnov, železniční stanice → Lomnice, náměstí: FEWER; slots 18:07, real 15:37 16:07 17:07 18:07 18:39; exact / within 3 / all 1 / 1 / 9; 22 min; typed 66
  - Lomnice, náměstí → Běleč, Křeptov: FEWER; slots 18:30, real 13:30 15:30 16:30 18:30; exact / within 3 / all 1 / 1 / 6; 18 min; typed 89
  - Běleč, Křeptov → Lomnice, náměstí: ok; slots 18:50, real 18:50; exact / within 3 / all 1 / 1 / 1; 9 min; typed 109
  - Lomnice, náměstí → Tišnov, železniční stanice: ok; slots 19:00, real 19:00; exact / within 3 / all 1 / 1 / 2; 21 min; typed 119
  - Tišnov, železniční stanice → Běleč, Křeptov: not timed

### 350 Řikonín - Borovník - Milešín

One bus, typed as it runs (every 480): Řikonín 13:05 Milešín / 13:48 back, 14:55 Borovník / 15:24 back, 15:45 Milešín / 16:38 back, 17:45 Milešín (empty back). 0-minute turns at Milešín 13:48 and Řikonín 15:45 as the timetable has them. 1 bus.

- **350**, every 480, 1 bus, window 13:00-18:00
  - Řikonín, železniční stanice → Milešín: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 3; 43 min; typed 244
  - Milešín → Řikonín, železniční stanice: ok; slots 13:48, real 13:48; exact / within 3 / all 1 / 1 / 3; 26 min; typed 287
  - Řikonín, železniční stanice → Borovník: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 1 / 2; 24 min; typed 354
  - Borovník → Řikonín, železniční stanice: ok; slots 15:24, real 15:24; exact / within 3 / all 1 / 1 / 2; 21 min; typed 383
  - Řikonín, železniční stanice → Milešín: ok; slots 15:45, real 15:45; exact / within 3 / all 1 / 1 / 1; 46 min; typed 404
  - Milešín → Řikonín, železniční stanice: ok; slots 16:38, real 16:38; exact / within 3 / all 1 / 1 / 1; 32 min; typed 457
  - Řikonín, železniční stanice → Milešín: ok; slots 17:45, real 17:45; exact / within 3 / all 1 / 1 / 1; 31 min; typed 44
  - Milešín → Řikonín, železniční stanice: not timed

### 401 Brno - Říčany - Domašov - Velká Bíteš

Bohunice :42 and Velká Bíteš :34 hourly (12:42-19:42, 11:34-19:34 without 18:34), exact; 2 buses. The Bohunice :12 Domašov trips and the Javůrek :15 trips are on 423 + 401. **After the review (18 Dec):** Every 480: Bohunice 13:42-18:42, Velká Bíteš 13:34-17:34 and 19:34; 2 buses (the 18:34 slot without a trip is gone). **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 60 again (Bohunice :42, Velká Bíteš :34), typed for 12:30-20:00, 2 buses; approximate: the 18:34 from Velká Bíteš has no real trip (named). Item 6: the 14:12 from Bohunice (an extra bus that ends at Velká Bíteš) named.

- **401**, every 60, 2 buses, window 12:30-20:00
  - Brno, Nemocnice Bohunice → Velká Bíteš, náměstí: ok; slots 12:42 13:42 14:42 15:42 16:42 17:42 18:42 19:42, real 12:42 13:42 14:12 14:42 15:42 16:42 17:42 18:42 19:42; exact / within 3 / all 12 / 12 / 15; 39 min; typed 41
  - Velká Bíteš, náměstí → Brno, Nemocnice Bohunice: ok; slots 12:34 13:34 14:34 15:34 16:34 17:34 18:34(-) 19:34, real 12:34 13:34 14:34 15:34 16:34 17:34 19:34; exact / within 3 / all 11 / 11 / 15; 39 min; typed 33

### 402 Brno - Popůvky - Veverské Knínice

Out of Bohunice :02 to Veverské Knínice (14:02-17:02) and :32 to Říčany (14:32, 15:32, 16:32, 18:32); towards Brno every hour past Říčany :28 (13:28-18:28), from Veverské Knínice or Říčany, plus :58 at 14:58, 15:58, 18:58. Counted at Říčany (3 Nov rule): 4 out at :32 and 3 back at :58 that no :28 slot passes, a branch: "402 Říčany" every 60 (Bohunice :32, Říčany :58), window 14:30-16:30, exact, 1 bus. "402" hourly to Veverské Knínice, back read at the knot Říčany :28 (mixed origins on the line's own path). The way back follows the 15:17 (Ostrovačice, Veveří, Masarykův okruh, Tribuna B, Automotodrom), which serves two stops no other line here has. 2 buses. Veselka :23 trips are 161 + 402. **After the review (18 Dec):** Three one-bus lines typed as the buses run (28 Sep working, the same trips on 15 Dec), each trip with its own road: 402 (VK 13:17, Bohunice 14:02, VK 15:17 by the Masarykův okruh and Tribuna B, Bohunice 16:02), 402 Říčany (14:32 / 14:58 / 15:32 / 16:28 / 17:32 to VK / 18:18), 402 Veverské Knínice (13:32 / 14:17 / 15:02 / 15:47 / 16:32 / 17:28 / 18:32 / 18:58). 3 buses as before; rows at the real minutes would need 4. The way back no longer follows the 15:17 road: Tribuna B and Masarykův okruh are on the 15:17 leg only. Off: 13:07 to Říčany, 17:02 and 19:07 to VK. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Item 5: the 13:17 from Veverské Knínice (402/28) moved to the head of 402 Říčany, as the 28 Sep working runs it (402/28 -> 402/39 14:32 -> 36 -> 45 -> 54 -> 57 17:32 -> 58 18:18 -> 59 19:07 to Veverské Knínice, which closes the round). 402 is now 14:02 / 15:17 / 16:02 and an empty run back to Bohunice (assumed: the real bus ends at Veverské Knínice). 402 Veverské Knínice unchanged (its links 14:17 -> 15:02, 15:47 -> 16:32, 17:28 -> 18:32 are not in the 28 Sep working: assumed). Still 3 buses; no minute repeats both ways, so every 480 stays.

- **402**, every 480, 1 bus, window 14:00-17:00
  - Brno, Nemocnice Bohunice → Veverské Knínice, horní konec: ok; slots 14:02, real 14:02; exact / within 3 / all 1 / 1 / 3; 34 min; typed 301
  - Veverské Knínice, horní konec → Brno, Nemocnice Bohunice: ok; slots 15:17, real 15:17; exact / within 3 / all 1 / 1 / 2; 41 min; typed 376
  - Brno, Nemocnice Bohunice → Veverské Knínice, horní konec: ok; slots 16:02, real 16:02; exact / within 3 / all 1 / 1 / 2; 34 min; typed 421
  - Veverské Knínice, horní konec → Brno, Nemocnice Bohunice: not timed
- **402 Říčany**, every 480, 1 bus, window 13:00-19:30
  - Veverské Knínice, horní konec → Brno, Nemocnice Bohunice: ok; slots 13:17, real 13:17; exact / within 3 / all 1 / 1 / 3; 35 min; typed 256
  - Brno, Nemocnice Bohunice → Říčany: FEWER; slots 14:32, real 13:07 13:32 14:02 14:32 15:02; exact / within 3 / all 1 / 1 / 12; 23 min; typed 331
  - Říčany → Brno, Nemocnice Bohunice: FEWER; slots 14:58, real 13:28 14:28 14:58 15:28; exact / within 3 / all 1 / 1 / 10; 21 min; typed 357
  - Brno, Nemocnice Bohunice → Říčany: ok; slots 15:32, real 15:32 16:02; exact / within 3 / all 1 / 1 / 3; 23 min; typed 391
  - Říčany → Brno, Nemocnice Bohunice: ok; slots 16:28, real 15:58 16:28; exact / within 3 / all 1 / 1 / 4; 21 min; typed 447
  - Brno, Nemocnice Bohunice → Veverské Knínice, horní konec: ok; slots 17:32, real 17:02 17:32; exact / within 3 / all 1 / 1 / 2; 36 min; typed 31
  - Veverské Knínice, horní konec → Brno, Nemocnice Bohunice: ok; slots 18:18, real 18:18; exact / within 3 / all 1 / 1 / 1; 34 min; typed 77
  - Brno, Nemocnice Bohunice → Veverské Knínice, horní konec: ok; slots 19:07, real 19:07; exact / within 3 / all 1 / 1 / 2; 31 min; typed 126
- **402 Veverské Knínice**, every 480, 1 bus, window 13:00-19:30
  - Brno, Nemocnice Bohunice → Veverské Knínice, horní konec: ok; slots 13:32, real 13:32; exact / within 3 / all 1 / 1 / 2; 36 min; typed 271
  - Veverské Knínice, horní konec → Brno, Nemocnice Bohunice: ok; slots 14:17, real 14:17; exact / within 3 / all 1 / 1 / 2; 32 min; typed 316
  - Brno, Nemocnice Bohunice → Veverské Knínice, horní konec: ok; slots 15:02, real 15:02; exact / within 3 / all 1 / 1 / 2; 34 min; typed 361
  - Veverské Knínice, horní konec → Brno, Nemocnice Bohunice: ok; slots 15:47, real 15:47; exact / within 3 / all 1 / 1 / 2; 35 min; typed 406
  - Brno, Nemocnice Bohunice → Říčany: FEWER; slots 16:32, real 16:32 17:02 17:32; exact / within 3 / all 1 / 1 / 3; 23 min; typed 451
  - Říčany → Brno, Nemocnice Bohunice: ok; slots 17:28, real 17:28; exact / within 3 / all 1 / 1 / 1; 21 min; typed 27
  - Brno, Nemocnice Bohunice → Říčany: ok; slots 18:32, real 18:32 19:07; exact / within 3 / all 1 / 1 / 4; 21 min; typed 91
  - Říčany → Brno, Nemocnice Bohunice: ok; slots 18:58, real 18:28 18:58; exact / within 3 / all 2 / 2 / 3; 21 min; typed 117

### 403 Brno - Ostopovice - Troubsko - Omice

Labská :42 and Omice :11 hourly 14:42-18:42 / 15:11-18:11, exact; anchor 16:00 (the 14:11 slot of the default window had the real 14:21). Line 407 of the 28 Sep feed (Troubsko - Omice) is gone; its blocks 403 -> 407 no longer apply. Troubsko - Popůvky - Omice shorts (13:14, 13:59, 14:49) off the pattern. 1 bus. **After the review (18 Dec):** Every 480 at the real minutes: Labská 14:42-17:42, Omice 15:11-18:11, 1 bus. Off: the 13:52 / 14:21 round (a second bus) and 18:42. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 60 again (Labská :42, Omice :11), typed for 14:30-19:00, 1 bus; the 13:52 / 14:21 round (the 13:42 / 14:11 slots, 10 minutes off) named.

- **403**, every 60, 1 bus, window 14:30-19:00
  - Brno, Labská → Omice, samoobsluha: ok; slots 14:42 15:42 16:42 17:42 18:42, real 14:42 15:42 16:42 17:42 18:42; exact / within 3 / all 5 / 5 / 15; 26 min; typed 41
  - Omice, samoobsluha → Brno, Labská: ok; slots 15:11 16:11 17:11 18:11, real 15:11 16:11 17:11 18:11; exact / within 3 / all 4 / 4 / 12; 25 min; typed 10

### 404 Brno - Troubsko - Střelice - Radostice

Bohunice :24 to Radostice and Radostice :29 back, hourly 13:24-18:24 / 12:59-17:29. Through join with 510 at Radostice both ways: blocks 404 :24 -> 510 :00 (12:34, 13:24, 15:24, 16:24, 17:24, 18:24) and 510 :47 -> 404 :29 (12:17, 13:47, 16:47), all the same on 15 Dec. One line "404 + 510", 3 buses (apart 2 + 2). The 0-minute turn at Radostice (510 arr :29, 404 :29) keeps the real slot (lay 0). Step 4 FEWER on the two 510 legs: the other 510 line takes the half-hour trips (combined every 30). Passing check ONE WAY at Troubsko: the Střelice - Troubsko shorts. **After the review (18 Dec):** 404 + 510 every 480, four rounds at the real minutes (404 13:24-16:24, 510 14:00-17:00, 510 13:47-16:47, 404 14:29-17:29), 3 buses. Off: 404 17:24 and 18:24 (their 510 continuation 18:00 is on 510, 19:00 off). **After the confirming review (18 Dec, third pass; replaces the above where they differ):** 404 + 510 every 60 again, typed for 14:00-17:30 (every slot a real trip), 3 buses. Named: the 13:29 and 18:29 from Radostice and the 17:47 and 18:47 from Modřice to Radostice have no real trip (the 12:47 and 17:47 run only to Ořechov).

- **404 + 510**, every 60, 3 buses, window 14:00-17:30
  - Brno, Nemocnice Bohunice → Radostice, kostel: ok; slots 14:24 15:24 16:24 17:24, real 14:24 15:24 16:24 17:24; exact / within 3 / all 6 / 6 / 13; 25 min; typed 23
  - Radostice, kostel → Modřice, Olympia: FEWER; slots 14:00 15:00 16:00 17:00, real 14:00 14:30 15:00 15:30 16:00 17:00; exact / within 3 / all 12 / 13 / 18; 40 min; typed 59
  - Modřice, Olympia → Radostice, kostel: FEWER; slots 14:47 15:47 16:47, real 14:17 14:47 15:17 15:47 16:47; exact / within 3 / all 7 / 7 / 19; 42 min; typed 46
  - Radostice, kostel → Brno, Nemocnice Bohunice: ok; slots 14:29 15:29 16:29 17:29, real 14:29 15:29 16:29 17:29; exact / within 3 / all 4 / 4 / 12; 25 min; typed 28

### 405 Brno - Rosice - Zastávka

Bohunice :12 / :42 from 14:12, Zastávka :17 / :47 15:17-16:47. At the anchor 15:30 every slot exact; 3 buses. The records show 1BY7160 on 405 course 5 and 430 course 3 on 16, 17 and 18 Dec: joined 6 buses, apart 3 + 3, a tie, so apart; named on both cards. **After the review (18 Dec):** Every 480: Bohunice every 30 14:12-17:42 (8), Zastávka 13:47, 14:47, 15:17-16:47, 17:47, 18:47 (8); 3 buses. Off: 13:42, 18:12, 18:42 out. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 30 again (Bohunice :12 / :42, Zastávka :17 / :47), typed for 14:30-17:00 where both ends run every 30, 3 buses. Named: the :17 from Zastávka at 13:17, 14:17, 17:17, 18:17, 19:17 and the 13:12 from Bohunice have no real trip (Zastávka is hourly :47 before and after).

- **405**, every 30, 3 buses, window 14:30-17:00
  - Brno, Nemocnice Bohunice → Zastávka, železniční stanice: ok; slots 14:42 15:12 15:42 16:12 16:42, real 14:42 15:12 15:42 16:12 16:42; exact / within 3 / all 25 / 25 / 28; 27 min; typed 11
  - Zastávka, železniční stanice → Brno, Nemocnice Bohunice: ok; slots 14:47 15:17 15:47 16:17 16:47, real 14:47 15:17 15:47 16:17 16:47; exact / within 3 / all 23 / 23 / 24; 28 min; typed 16

### 406 Brno - Rosice - Oslavany - Ivančice

Bohunice every 15 (:14 :29 :44 :59) all afternoon, Ivančice every 15 15:00-16:45 (no 15:30), every 30 before and after. Anchor 15:30: window 15:00-17:00, 7 of 8 Ivančice slots exact (15:30 empty, 87 %), Bohunice 8 of 8. 6 buses. Block 406/227 12:19 -> 432 12:58 Moravský Krumlov (Znojemsko): a slot of this every-15 line, cannot leave it: named on the card. **After the review (18 Dec):** 406 every 30 (Bohunice :29 :59, Ivančice :15 :45; 3 buses) + 406 extra every 480 (Bohunice 14:14, 15:14, 15:44; Ivančice 15:00, 16:00, 16:30; 2 buses): 5 buses instead of 6. Ghost slots left, named on the card: Ivančice 13:15 and 18:45 (exact would need 6 buses and two entries each way). Off: the extra 14:44, 16:14, 16:44. The 12:19 -> 432 through trip is before the pattern. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** 406 every 30 typed for 13:30-18:30 (the Ivančice 13:15 and 18:45 repeats named). Item 2: the 12:19 -> 432 through trip is no slot of 406 (its 12:29 repeat is 10 minutes off), so it is typed on no sheet; the Znojemsko card must say so (it says the 406 runs every 15). 406 extra unchanged.

- **406**, every 30, 3 buses, window 13:30-18:30
  - Brno, Nemocnice Bohunice → Ivančice, náměstí: FEWER; slots 13:59 14:29 14:59 15:29 15:59 16:29 16:59 17:29 17:59 18:29, real 13:59 14:29 14:44 14:59 15:29 15:59 16:14 16:29 16:44 16:59 17:29 17:59 18:29; exact / within 3 / all 18 / 18 / 26; 38 min; typed 28
  - Ivančice, náměstí → Brno, Nemocnice Bohunice: ok; slots 13:45 14:15 14:45 15:15 15:45 16:15 16:45 17:15 17:45 18:15, real 13:45 14:15 14:45 15:15 15:45 16:15 16:45 17:15 17:45 18:15; exact / within 3 / all 18 / 18 / 26; 39 min; typed 14
- **406 extra**, every 480, 2 buses, window 14:00-17:00
  - Brno, Nemocnice Bohunice → Ivančice, náměstí: ok; slots 14:14 15:14 15:44, real 14:14 15:14 15:44; exact / within 3 / all 3 / 3 / 4; 38 min; typed 313 373 403
  - Ivančice, náměstí → Brno, Nemocnice Bohunice: ok; slots 15:00 16:00 16:30, real 15:00 16:00 16:30; exact / within 3 / all 4 / 4 / 4; 39 min; typed 359 419 449

### 411 Deblín - Svatoslav - Přibyslavice - Velká Bíteš

Two buses. The Svatoslav - Deblín bus as it runs (every 480): Svatoslav 12:43, 13:13, 14:40 round by Křoví, 15:13, 15:43, 16:43; Deblín 13:01, 13:51, 15:01, 15:21, 16:01; 0-minute turns as the timetable has them; 1 bus, no slot without a real trip (the hourly row had 7 ghosts in 12). The Velká Bíteš bus: four real trips as they run, every 480, 1 bus. The 17:01 from Deblín is typed once, on 411 Velká Bíteš. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Item 5: follows the 28 Sep working. 411 Velká Bíteš is now the bus 411/70 -> 71 -> 72 -> 73 (Křoví) -> 74 -> 75 -> 76 -> 77 -> 78 -> 79 -> 80 -> 81 (Velká Bíteš 12:52 to Deblín and back to Velká Bíteš 17:23); the 0-minute links at Křoví 14:49 and Deblín 15:01 / 15:21 are not in the working (assumed). 411 is the midday shuttle 12:43-13:51 and, after an assumed empty run, the evening 17:52 Deblín, obecní úřad - Velká Bíteš - 18:22 - 19:01 Svatoslav (item 6: the 17:52 is typed). Still 2 buses; no minute repeats.

- **411**, every 480, 1 bus, window 12:30-19:30
  - Svatoslav, obecní úřad → Deblín, Pod cihelnou: ok; slots 12:43, real 12:43; exact / within 3 / all 1 / 1 / 2; 8 min; typed 222
  - Deblín, Pod cihelnou → Svatoslav, obecní úřad: ok; slots 13:01, real 13:01 19:01; exact / within 3 / all 1 / 1 / 2; 9 min; typed 240
  - Svatoslav, obecní úřad → Deblín, Pod cihelnou: FEWER; slots 13:13, real 13:13 15:13 15:43 16:43; exact / within 3 / all 1 / 1 / 4; 8 min; typed 252
  - Deblín, Pod cihelnou → Svatoslav, obecní úřad: FEWER; slots 13:51, real 13:51 15:01 15:21 16:01; exact / within 3 / all 1 / 1 / 4; 9 min; typed 290
  - Svatoslav, obecní úřad → Deblín, obecní úřad: not timed
  - Deblín, obecní úřad → Velká Bíteš, náměstí: ok; slots 17:52, real 17:02 17:52; exact / within 3 / all 1 / 1 / 3; 29 min; typed 51
  - Velká Bíteš, náměstí → Deblín, Pod cihelnou: ok; slots 18:22, real 18:22; exact / within 3 / all 2 / 2 / 2; 29 min; typed 81
  - Deblín, Pod cihelnou → Svatoslav, obecní úřad: ok; slots 19:01, real 13:01 19:01; exact / within 3 / all 2 / 2 / 3; 9 min; typed 120
- **411 Velká Bíteš**, every 480, 1 bus, window 12:30-17:30
  - Velká Bíteš, náměstí → Svatoslav, obecní úřad: ok; slots 12:52, real 12:52; exact / within 3 / all 1 / 1 / 3; 21 min; typed 231
  - Svatoslav, obecní úřad → Velká Bíteš, náměstí: ok; slots 13:15, real 13:15 17:10; exact / within 3 / all 2 / 2 / 6; 21 min; typed 254
  - Velká Bíteš, náměstí → Svatoslav, obecní úřad: ok; slots 14:17, real 14:17; exact / within 3 / all 1 / 1 / 2; 21 min; typed 316
  - Svatoslav, obecní úřad → Křoví, II: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 2; 9 min; typed 339
  - Křoví, II → Deblín, Pod cihelnou: ok; slots 14:49, real 14:49; exact / within 3 / all 1 / 1 / 1; 12 min; typed 348
  - Deblín, Pod cihelnou → Svatoslav, obecní úřad: ok; slots 15:01, real 13:51 15:01; exact / within 3 / all 1 / 1 / 2; 9 min; typed 360
  - Svatoslav, obecní úřad → Deblín, Pod cihelnou: FEWER; slots 15:13, real 12:43 13:13 15:13; exact / within 3 / all 1 / 1 / 4; 8 min; typed 372
  - Deblín, Pod cihelnou → Svatoslav, obecní úřad: ok; slots 15:21, real 15:21; exact / within 3 / all 1 / 1 / 1; 9 min; typed 380
  - Svatoslav, obecní úřad → Deblín, Pod cihelnou: ok; slots 15:43, real 15:43; exact / within 3 / all 1 / 1 / 1; 8 min; typed 402
  - Deblín, Pod cihelnou → Svatoslav, obecní úřad: ok; slots 16:01, real 16:01 17:01; exact / within 3 / all 1 / 1 / 2; 9 min; typed 420
  - Svatoslav, obecní úřad → Deblín, Pod cihelnou: ok; slots 16:43, real 16:43; exact / within 3 / all 1 / 1 / 3; 8 min; typed 462
  - Deblín, Pod cihelnou → Velká Bíteš, náměstí: ok; slots 17:01, real 17:01; exact / within 3 / all 1 / 1 / 2; 22 min; typed 0

### 420 Zastávka - Příbram na Moravě - Zbraslav - Velká Bíteš

Zastávka :19 every hour 14:19-20:19 to a different end; two buses seen in the minutes. Bus 1: 12:49 VB, 14:16 back, 15:19 VB, 16:23 back, 17:19 Zálesná Zhoř, 18:05 back: one every-480 line with the six real trips, 1 bus. Bus 2: 14:19, 16:19, 18:19 to Stanoviště (the 14:19 to the rozcestí 1.0 a minute later), back 17:12 (19:04 8 min early): every 120, 1 bus. Step 4 FEWER on Zastávka -> Zálesná Zhoř: the 12:49 and 15:19 pass Zálesná Zhoř and are typed by the Velká Bíteš legs of the same line. Zbraslav and Zbraslav, Březina shorts (13:31, 15:19) off the pattern. **After the review (18 Dec):** 420 Stanoviště every 480: Zastávka 16:19, 18:19 / Stanoviště 17:12, 19:04 (the 19:04 round by Příbram na Moravě); 1 bus. The 14:19 (to the Stanoviště road junction) is off. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Unchanged, every 480 (two or three trips per end).

- **420 Velká Bíteš**, every 480, 1 bus, window 12:30-18:30
  - Zastávka, železniční stanice → Velká Bíteš, PBS: ok; slots 12:49, real 12:49; exact / within 3 / all 1 / 1 / 2; 64 min; typed 228
  - Velká Bíteš, PBS → Zastávka, železniční stanice: ok; slots 14:16, real 14:16; exact / within 3 / all 1 / 1 / 3; 52 min; typed 315
  - Zastávka, železniční stanice → Velká Bíteš, PBS: ok; slots 15:19, real 15:19; exact / within 3 / all 1 / 1 / 2; 56 min; typed 378
  - Velká Bíteš, PBS → Zastávka, železniční stanice: ok; slots 16:23, real 16:23; exact / within 3 / all 1 / 1 / 2; 44 min; typed 442
  - Zastávka, železniční stanice → Zálesná Zhoř: FEWER; slots 17:19, real 12:49 15:19 17:19; exact / within 3 / all 1 / 1 / 6; 36 min; typed 18
  - Zálesná Zhoř → Zastávka, železniční stanice: ok; slots 18:05, real 18:05; exact / within 3 / all 1 / 1 / 3; 32 min; typed 64
- **420 Stanoviště**, every 480, 1 bus, window 16:00-19:30
  - Zastávka, železniční stanice → Stanoviště: ok; slots 16:19 18:19, real 16:19 18:19; exact / within 3 / all 2 / 2 / 4; 37 min; typed 78 438
  - Stanoviště → Zastávka, železniční stanice: ok; slots 17:12 19:04, real 17:12 19:04; exact / within 3 / all 2 / 2 / 3; 29 min; typed 11 123

### 421 Zastávka - Zbýšov - Zakřany - Lukovany

Lukovany :15 hourly (11:15-16:15, 18:15), Zastávka :19 to 15:19 then :49 from 15:49. Anchor 15:30 (window 15:00-17:00): Zastávka 15:49, 16:49 and Lukovany 15:15, 16:15 exact. The 14:45, 16:45 and 14:49 (second bus at the change of minute) off the pattern. 1 bus. Out by Zbýšov, městský úřad as the :49 trips run. **After the review (18 Dec):** Every 480 as one bus runs: Zastávka 14:19, 15:49, 16:49, 19:19, Lukovany 13:15, 15:15, 16:15, 18:15; 1 bus. Off (second bus): Zastávka 13:19, 14:49, 15:19, 17:49, Lukovany 14:15, 14:45, 16:45. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Unchanged, every 480 as one bus runs: Zastávka :19 until 15:19 and :49 from 15:49, Lukovany :15 with extras at :45; no minute holds both ways.

- **421**, every 480, 1 bus, window 13:00-19:30
  - Zastávka, železniční stanice → Lukovany, točna: FEWER; slots 14:19 15:49 16:49 19:19, real 13:19 14:19 14:49 15:19 15:49 16:49 17:49 19:19; exact / within 3 / all 6 / 6 / 19; 23 min; typed 138 318 408 468
  - Lukovany, točna → Zastávka, železniční stanice: FEWER; slots 13:15 15:15 16:15 18:15, real 13:15 14:15 14:45 15:15 16:15 16:45 18:15 19:15; exact / within 3 / all 6 / 6 / 19; 22 min; typed 74 254 374 434

### 422 Zastávka - Neslovice - Hlína

Zastávka :19 and Hlína :47 hourly 12:19-16:19 / 12:47-15:47, exact, anchor 14:30. 1 bus. **After the review (18 Dec):** Every 480: Zastávka 12:19-16:19, 18:19 / Hlína 12:47-15:47, 17:09, 19:09; 1 bus. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 60 again (Zastávka :19, Hlína :47), typed for 12:00-16:30, 1 bus. After 16:30 the line thins (Zastávka 18:19, Hlína 17:09, 19:09): the 17:19 from Zastávka and 16:47, 17:47 from Hlína have no real trip and the 18:47 stands for the 19:09 (named).

- **422**, every 60, 1 bus, window 12:00-16:30
  - Zastávka, železniční stanice → Hlína: ok; slots 12:19 13:19 14:19 15:19 16:19, real 12:19 13:19 14:19 15:19 16:19; exact / within 3 / all 9 / 9 / 11; 25 min; typed 18
  - Hlína → Zastávka, železniční stanice: ok; slots 12:47 13:47 14:47 15:47, real 12:47 13:47 14:47 15:47; exact / within 3 / all 4 / 4 / 12; 20 min; typed 46

### 423 Javůrek - Domašov - Rosice - Ivančice - Oslavany - Mohelno

Rosice, Kamínky :05 to Mohelno hourly 11:05-17:05 (the 15:05 and 16:05 there are the 401 buses from Bohunice, Domašov :39: blocks 401/175 and 401/177, same on 15 Dec); Mohelno :39 to Javůrek hourly 11:39-15:39, 17:39; Javůrek :15 as 401 to Bohunice 13:15-16:15, 6 minutes after each 423 arrival (switching, no block). Circuit "423 + 401" every 60, 5 buses; counted with the pipeline with only the Javůrek turn cut (the through run-on Bohunice - Domašov - Mohelno - Javůrek kept, then empty to Bohunice; Javůrek :15 - Bohunice its own line with an empty run back) 5 + 1 = 6: the switching join saves a bus. Domašov - Mohelno read at the knot Rosice, Kamínky (mixed origins on the path). Passing check EACH WAY at Tetčice: Tetčice :12 to Rosice, Kamínky 5 times (14:12, 16:12-19:12) and Rosice, Kamínky :35 to Tetčice 4 times (13:35, 15:35, 16:35, 18:05): "423 Tetčice" every 60, window 15:30-17:30, exact, 1 bus. The Javůrek - Litostrov and Domašov - Litostrov shuttles, Ivančice - Rosice and Oslavany - Rosice trips run over this line's stops: off the pattern. Block 401/153 13:55 Ostrovačice -> 423/191 14:14 Litostrov (back 14:30 as 423/192): short trips off both lines' patterns, one line "401 + 423 Litostrov" every 480 with an empty run back, 1 bus, as for 165 + 530 and 320 + 311. **After the review (18 Dec):** Regrouped by the 28 Sep vehicle working (item 8: 7 buses against 6 in the records): 423 + 401 (2 buses: Mohelno 12:39 / 13:39 -> Javůrek, 401 14:15 / 15:15 to Bohunice, 401 15:12 / 16:12 to Domašov and on as 423 15:39 / 16:39 through, as the blocks), 423 Mohelno (Kamínky 13:05, Mohelno 14:39, 401 16:15 and 17:12, Domašov 17:39 to Tetčice, 18:12 to Kamínky), 423 Javůrek (Kamínky 14:05, Mohelno 15:39, Javůrek 17:35 / Domašov 18:06 / Javůrek 18:35 to Kamínky), 423 Tetčice (Tetčice 14:12, Kamínky 15:05, Mohelno 17:39, Javůrek 19:11 to Tetčice), 401 + 423 Litostrov now also running Domašov 15:14 to Tetčice and the Tetčice shuttles 16:12 / 16:35 / 17:12. 6 buses (= records), no ghost slots. The Javůrek and Domašov turns (423 -> 401, 401 -> 423) are switching turns without a block: kept because they save a bus.

- **423 + 401**, every 480, 2 buses, window 12:30-18:30
  - Brno, Nemocnice Bohunice → Domašov: FEWER; slots 15:12 16:12, real 15:12 16:12 17:12 18:12; exact / within 3 / all 3 / 3 / 6; 24 min; typed 371 431
  - Domašov → Mohelno: ok; slots 15:39 16:39, real 15:39 16:39; exact / within 3 / all 2 / 2 / 4; 93 min; typed 398 458
  - Mohelno → Javůrek: ok; slots 12:39 13:39, real 12:39 13:39; exact / within 3 / all 2 / 2 / 3; 90 min; typed 218 278
  - Javůrek → Brno, Nemocnice Bohunice: ok; slots 14:15 15:15, real 13:15 14:15 15:15; exact / within 3 / all 2 / 2 / 4; 28 min; typed 314 374
- **423 Mohelno**, every 480, 1 bus, window 13:00-18:30
  - Rosice, Kamínky → Mohelno: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 5; 67 min; typed 244
  - Mohelno → Javůrek: ok; slots 14:39, real 14:39; exact / within 3 / all 1 / 1 / 1; 90 min; typed 338
  - Javůrek → Brno, Nemocnice Bohunice: ok; slots 16:15, real 16:15; exact / within 3 / all 1 / 1 / 1; 28 min; typed 434
  - Brno, Nemocnice Bohunice → Domašov: FEWER; slots 17:12, real 13:42 14:12 14:42 15:12 15:42 16:12 16:42 17:12 17:42 18:12; exact / within 3 / all 1 / 1 / 21; 24 min; typed 11
  - Domašov → Tetčice, železniční stanice: ok; slots 17:39, real 16:39 17:39; exact / within 3 / all 1 / 1 / 4; 33 min; typed 38
  - Tetčice, železniční stanice → Rosice, Kamínky: ok; slots 18:12, real 17:42 18:12; exact / within 3 / all 1 / 1 / 8; 6 min; typed 71
- **423 Javůrek**, every 480, 1 bus, window 14:00-19:30
  - Rosice, Kamínky → Mohelno: ok; slots 14:05, real 14:05; exact / within 3 / all 2 / 2 / 2; 67 min; typed 304
  - Mohelno → Javůrek: ok; slots 15:39, real 15:39; exact / within 3 / all 1 / 1 / 1; 90 min; typed 398
  - Javůrek → Domašov: FEWER; slots 17:35, real 17:35 18:35 19:11; exact / within 3 / all 1 / 1 / 11; 3 min; typed 34
  - Domašov → Javůrek: FEWER; slots 18:06, real 14:06 15:06 16:06 17:06 18:06 19:06; exact / within 3 / all 1 / 1 / 14; 3 min; typed 65
  - Javůrek → Rosice, Kamínky: ok; slots 18:35, real 18:35 19:11; exact / within 3 / all 1 / 1 / 4; 30 min; typed 94
- **423 Tetčice**, every 480, 1 bus, window 14:00-20:00
  - Tetčice, železniční stanice → Rosice, Kamínky: ok; slots 14:12, real 14:12 14:42; exact / within 3 / all 1 / 1 / 10; 6 min; typed 311
  - Rosice, Kamínky → Mohelno: FEWER; slots 15:05, real 15:05 16:05 17:05; exact / within 3 / all 1 / 1 / 5; 67 min; typed 364
  - Mohelno → Javůrek: ok; slots 17:39, real 17:39; exact / within 3 / all 1 / 1 / 1; 90 min; typed 38
  - Javůrek → Tetčice, železniční stanice: ok; slots 19:11, real 18:35 19:11; exact / within 3 / all 1 / 1 / 4; 31 min; typed 130
- **401 + 423 Litostrov**, every 480, 1 bus, window 13:30-17:30
  - Ostrovačice, náměstí Viléma Mrštíka → Domašov: ok; slots 13:55, real 13:55; exact / within 3 / all 1 / 1 / 1; 11 min; typed 294
  - Domašov → Litostrov: FEWER; slots 14:14, real 14:14 15:14 15:39 16:39; exact / within 3 / all 2 / 2 / 14; 7 min; typed 313
  - Litostrov → Domašov: FEWER; slots 14:30, real 14:00 14:30 15:00 16:00 17:00; exact / within 3 / all 1 / 1 / 15; 6 min; typed 329
  - Domašov → Tetčice, železniční stanice: ok; slots 15:14, real 15:14 15:39; exact / within 3 / all 2 / 2 / 6; 28 min; typed 373
  - Tetčice, železniční stanice → Rosice, Kamínky: FEWER; slots 16:12, real 15:42 16:12 16:42; exact / within 3 / all 2 / 2 / 6; 6 min; typed 431
  - Rosice, Kamínky → Tetčice, železniční stanice: FEWER; slots 16:35, real 13:35 14:05 15:05 15:35 16:05 16:35 17:05; exact / within 3 / all 1 / 1 / 24; 7 min; typed 454
  - Tetčice, železniční stanice → Rosice, Kamínky: ok; slots 17:12, real 17:12; exact / within 3 / all 1 / 1 / 1; 6 min; typed 11
  - Rosice, Kamínky → Ostrovačice, náměstí Viléma Mrštíka: not timed

### 430 Ivančice - Oslavany - Rapotice - Zastávka

Zastávka :19 hourly, Ivančice :49 from 15:49. 3 buses. Shares bus 1BY7160 with 405 (tie, apart). The 13:41 by Lesní Jakubov (coverage exception, 457 Třebíčsko 14:07). **After the review (18 Dec):** Every 480: Zastávka 13:19-17:19 (16:19 to Oslavany), Ivančice 13:41, 14:41 (by Sudice), 15:49, 16:49, 18:49; 3 buses. Item 8 (3 against 2 in the records): the afternoon needs three (28 Sep working: 13:19 -> 14:41 -> 16:19 to Oslavany is a third bus); the records list two plates, one of them 1BY7160, which is course 3 here and course 5 on 405. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 60 again (Zastávka :19, Ivančice :49), typed for 13:00-17:30, 3 buses; the 13:49 and 14:49 stand for the 13:41 and 14:41 by Sudice (8 minutes), the 17:49 and 18:19 have no real trip (named).

- **430**, every 60, 3 buses, window 13:00-17:30
  - Zastávka, železniční stanice → Ivančice, náměstí: ok; slots 13:19 14:19 15:19 16:19 17:19, real 13:19 14:19 15:19 16:19 17:19; exact / within 3 / all 11 / 11 / 12; 54 min; typed 18
  - Ivančice, náměstí → Zastávka, železniční stanice: EMPTY; slots 13:49(-) 14:49(-) 15:49 16:49, real 13:41 14:41 15:49 16:49; exact / within 3 / all 5 / 5 / 11; 54 min; typed 48

### 431 Ivančice - Ivančice, Hrubšice

Ivančice :45 and Hrubšice :00 hourly 11:45-17:45 / 12:00-18:00 (13:10 once), exact. 1 bus. **After the review (18 Dec):** Every 480: Ivančice 11:45-17:45, Hrubšice 12:00, 13:10, 14:00-18:00; 1 bus. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 60 again (:45 / :00), typed for 11:30-18:30, 1 bus; the 13:00 stands for the 13:10; 18:45 and 19:00 named.

- **431**, every 60, 1 bus, window 11:30-18:30
  - Ivančice, náměstí → Ivančice, Hrubšice: ok; slots 11:45 12:45 13:45 14:45 15:45 16:45 17:45, real 11:45 12:45 13:45 14:45 15:45 16:45 17:45; exact / within 3 / all 8 / 8 / 14; 12 min; typed 44
  - Ivančice, Hrubšice → Ivančice, náměstí: ok; slots 12:00 13:00(-) 14:00 15:00 16:00 17:00 18:00, real 12:00 13:10 14:00 15:00 16:00 17:00 18:00; exact / within 3 / all 7 / 7 / 14; 15 min; typed 59

### 501 Brno - Moravany - Ořechov

Passing check EACH WAY at Nebovidy: the extra Nebovidy trips (out :07 three times, back at :44 only twice), fewer than 3 each way at a repeating minute, so not a branch. To Ořechov hourly: Ústřední hřbitov :37 (13:37-16:37; 17:42, 18:42), Ořechov :17 (13:17-16:17; 17:27, 18:07). To Nebovidy hourly :52 / :04 (12:52-16:52, 13:04-17:04), exact. Extra Nebovidy buses at no fixed minute (out 14:17, 15:07, 16:07, 17:07; back 14:44, 15:54, 16:44, 17:24): off the pattern; Step 4 FEWER on both Nebovidy legs and passing check EACH WAY at Nebovidy come from them. Every 60 with :07 / :52 out would need :04 / :44 back, which misses 15:44. Anchor 15:30. Ořechov 2 buses, Nebovidy 1. Block 154/263 -> 501/302 of 28 Sep: the 154 trip differs on 15 Dec, no evidence. **After the review (18 Dec):** Both lines every 480: 501 Ústřední hřbitov 13:37-16:37, 17:42, 18:42 / Ořechov 13:17-16:17, 17:27, 18:07 (2); 501 Nebovidy 13:52-16:52, 18:02 / 13:04-17:04 (1). **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Both every 60 again: 501 :37 / :17 typed for 13:00-17:00 (after it the 17:42, 18:42 / 17:27, 18:07 are 5 to 10 minutes off, named), 2 buses; 501 Nebovidy :52 / :04 typed for 13:00-17:30, 1 bus (17:52, 18:52 stand for 18:02, 19:02; 18:04 none, named).

- **501**, every 60, 2 buses, window 13:00-17:00
  - Brno, Ústřední hřbitov → Ořechov, Jeřábkova: ok; slots 13:37 14:37 15:37 16:37, real 13:37 14:37 15:37 16:37; exact / within 3 / all 4 / 4 / 13; 20 min; typed 36
  - Ořechov, Jeřábkova → Brno, Ústřední hřbitov: ok; slots 13:17 14:17 15:17 16:17, real 13:17 14:17 15:17 16:17; exact / within 3 / all 5 / 5 / 12; 28 min; typed 16
- **501 Nebovidy**, every 60, 1 bus, window 13:00-17:30
  - Brno, Ústřední hřbitov → Nebovidy, dolní konec: FEWER; slots 13:52 14:52 15:52 16:52, real 13:52 14:17 14:52 15:07 15:52 16:07 16:52 17:07; exact / within 3 / all 6 / 6 / 23; 10 min; typed 51
  - Nebovidy, dolní konec → Brno, Ústřední hřbitov: FEWER; slots 13:04 14:04 15:04 16:04 17:04, real 13:04 14:04 14:44 15:04 15:54 16:04 16:44 17:04 17:24; exact / within 3 / all 6 / 8 / 25; 16 min; typed 3

### 502 Brno, Ústřední hřbitov - Moravany - Ostopovice - Brno, Nemocnice Bohunice

Ústřední hřbitov :22 and Bohunice :03 hourly, exact, 2 buses. Bohunice - Ostopovice shorts :23 / :56 (14:23-17:23, 14:56, 15:56, 17:56; 16:51): every 60, window 14:30-16:30, exact, 1 bus. Ostopovice, smyčka has 403 too, but the shorts run hourly at a fixed minute both ways (4 and 4), so they are their own line. **After the review (18 Dec):** Both every 480: 502 13:22-18:22 / 13:03-17:03, 18:13 (2); 502 Ostopovice 14:23-17:23 / 14:56, 15:56, 16:51, 17:56 (1). **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Both every 60 again: 502 :22 / :03 for 13:00-19:00 (18:03 stands for 18:13), 2 buses; 502 Ostopovice :23 / :56 (16:56 for 16:51), runs 14:23-17:56, 1 bus.

- **502**, every 60, 2 buses, window 13:00-19:00
  - Brno, Ústřední hřbitov → Brno, Nemocnice Bohunice: ok; slots 13:22 14:22 15:22 16:22 17:22 18:22, real 13:22 14:22 15:22 16:22 17:22 18:22; exact / within 3 / all 6 / 6 / 12; 23 min; typed 21
  - Brno, Nemocnice Bohunice → Brno, Ústřední hřbitov: ok; slots 13:03 14:03 15:03 16:03 17:03 18:03(-), real 13:03 14:03 15:03 16:03 17:03 18:13; exact / within 3 / all 5 / 5 / 12; 27 min; typed 2
- **502 Ostopovice**, every 60, 1 bus, window 14:00-18:00
  - Brno, Nemocnice Bohunice → Ostopovice, smyčka: ok; slots 14:23 15:23 16:23 17:23, real 14:23 15:23 16:23 17:23; exact / within 3 / all 4 / 4 / 5; 10 min; typed 22
  - Ostopovice, smyčka → Brno, Nemocnice Bohunice: EMPTY; slots 14:56 15:56 16:56(-) 17:56, real 14:56 15:56 16:51 17:56; exact / within 3 / all 3 / 3 / 5; 9 min; typed 55

### 504 Brno - Rajhrad - Syrovice - Ledce - Medlov - Pohořelice

Ústřední hřbitov :10 and Pohořelice :00 hourly, exact; the bus turns at Pohořelice in the same minute as the timetable has it (lay 0). 2 buses. Diversion timetable to 31 Mar 2027, as run. The 15:40 and the Ledce short (14:40, back 15:11 by Sobotovice, rozcestí) off the pattern. **After the review (18 Dec):** Every 480: Ústřední hřbitov 13:10-18:10 / Pohořelice 14:12, 15:00-18:00, 20:00; 2 buses. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 60 again (:10 / :00), typed for 14:30-18:30, 2 buses; the 14:00 stands for the 14:12 and the 19:10 for the 19:00 (named).

- **504**, every 60, 2 buses, window 14:30-18:30
  - Brno, Ústřední hřbitov → Pohořelice, náměstí: ok; slots 15:10 16:10 17:10 18:10, real 15:10 15:40 16:10 17:10 18:10; exact / within 3 / all 7 / 8 / 15; 50 min; typed 9
  - Pohořelice, náměstí → Brno, Ústřední hřbitov: ok; slots 15:00 16:00 17:00 18:00, real 15:00 16:00 17:00 18:00; exact / within 3 / all 7 / 7 / 13; 52 min; typed 59

### 505 Židlochovice - Rajhrad - Brno

Modřice :03 / :33 and Židlochovice :00 / :30 every 30, exact. 2 buses. Block 505/46 19:14 Rajhrad -> 520/25 19:26: the 520 trip is a slot of hourly 520, so it stays there. **After the review (18 Dec):** Every 480 (8 each way): Modřice 14:03-17:33, Židlochovice 14:00-17:30; 2 buses. Off: 13:18, 18:03, 18:33 / 13:15, 13:45, 18:00. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 30 again (Modřice :03 / :33, Židlochovice :00 / :30), typed for 14:00-18:30, 2 buses. The line starts at 13:15 / 13:18 (off) and the 13:33 and 18:30 repeats have no real trip (named). Item 2: 505 19:14 -> 520 19:26 stays apart (a slot of hourly 520); the 505 trip is typed on no line.

- **505**, every 30, 2 buses, window 14:00-18:30
  - Modřice, smyčka → Židlochovice, železniční stanice: ok; slots 14:03 14:33 15:03 15:33 16:03 16:33 17:03 17:33 18:03, real 14:03 14:33 15:03 15:33 16:03 16:33 17:03 17:33 18:03; exact / within 3 / all 10 / 15 / 20; 21 min; typed 2
  - Židlochovice, železniční stanice → Modřice, smyčka: ok; slots 14:00 14:30 15:00 15:30 16:00 16:30 17:00 17:30 18:00, real 14:00 14:30 15:00 15:30 16:00 16:30 17:00 17:30 18:00; exact / within 3 / all 16 / 16 / 20; 21 min; typed 29

### 509 Modřice - Brno - Rebešovice - Rajhradice - Otmarov - Měnín

Chrlické náměstí :21 / :51 and Měnín :22 / :52 every 30, exact, 2 buses. Modřice industrial zone (CTP, no other line): every 120 with three slots each way, CTP :10 and :40 in even hours and :10 in odd hours (14:10, 14:40, 15:10, 16:10 to Chrlice), Rajhradice :15 and :45 in even hours and :15 in odd (14:15, 14:45, 15:15, 16:15, 16:45); exact in 14:00-16:30, 2 buses; 13:40 and 15:40 from CTP off the pattern. **After the review (18 Dec):** 509 every 480: 13:21, 14:21-17:21 / 13:52, 14:52-17:52 (2). 509 Modřice every 480: CTP 13:40-15:40 every 30 / Rajhradice 14:15, 14:45, 15:15, 16:15, 16:45 (2). Off: the evening every 30 and CTP 16:10-18:10 (turn at Chrlice). **After the confirming review (18 Dec, third pass; replaces the above where they differ):** 509 every 30 again (:21 / :51, :22 / :52), typed for 14:30-19:00, 2 buses (hourly before 14:21; the :51 / :22 repeats there named). 509 Modřice every 30 (CTP :10 / :40, back past Chrlice :21 / :51), typed for 13:30-16:30, 2 buses; named: the 15:45 from Rajhradice has no real trip, the 16:10, 17:10, 18:10 from CTP end at Chrlice, the 13:10, 16:40, 17:40 and the Rajhradice 17:45 and later have no real trip.

- **509**, every 30, 2 buses, window 14:30-19:00
  - Brno, Chrlické náměstí → Měnín, obchodní středisko: ok; slots 14:51 15:21 15:51 16:21 16:51 17:21 17:51 18:21 18:51, real 14:51 15:21 15:51 16:21 16:51 17:21 17:51 18:21 18:51; exact / within 3 / all 22 / 22 / 23; 19 min; typed 20
  - Měnín, obchodní středisko → Brno, Chrlické náměstí: ok; slots 14:52 15:22 15:52 16:22 16:52 17:22 17:52 18:22 18:52, real 14:52 15:22 15:52 16:22 16:52 17:22 17:52 18:22 18:52; exact / within 3 / all 22 / 22 / 22; 18 min; typed 21
- **509 Modřice**, every 30, 2 buses, window 13:30-16:30
  - Modřice, CTP DHL → Rajhradice, váha: ok; slots 13:40 14:10 14:40 15:10 15:40 16:10, real 13:40 14:10 14:40 15:10 15:40 16:10; exact / within 3 / all 8 / 8 / 15; 33 min; typed 9
  - Rajhradice, váha → Modřice, CTP DHL: ok; slots 13:45 14:15 14:45 15:15 15:45(-) 16:15, real 13:45 14:15 14:45 15:15 16:15; exact / within 3 / all 15 / 15 / 15; 24 min; typed 14

### 510 Modřice - Želešice - Ořechov - Silůvky - Radostice

Modřice :17 / :47 and Radostice :00 / :30 in the early afternoon; :47 and :00 belong to 404 + 510. The rest: Modřice :17 (13:17, 14:17, 15:17, 18:17) and Radostice :30 (14:30, 15:30), every 60, window 14:00-16:00 (the hours it runs on the minute), exact, 2 buses. From 16:17 the :17 and some :47 only go to Ořechov: off the pattern, all on this line's stops. FEWER flags: the interleave with 404 + 510. **After the review (18 Dec):** Every 480: Modřice 13:17, 14:17, 15:17, 18:17; Radostice 13:00, 14:30, 15:30, 18:00 (13:00 and 18:00 are the 404 buses whose 404 part is off the pattern). 2 buses. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 60 between Modřice, Olympia and Ořechov (:17 out, :41 back past Ořechov), typed for 13:00-17:00, 2 buses: every :17 from 12:17 to 18:17 goes to Ořechov (four on to Radostice) and every :41 from 13:41 to 16:41 passes Ořechov (two from Radostice). Silůvky, Prštice and Radostice are on 404 + 510 every hour. Named: 12:41, 17:41, 18:41 from Ořechov no real trip.

- **510**, every 60, 2 buses, window 13:00-17:00
  - Modřice, Olympia → Ořechov, Jeřábkova: FEWER; slots 13:17 14:17 15:17 16:17, real 13:17 13:47 14:17 14:47 15:17 15:47 16:17 16:47; exact / within 3 / all 17 / 17 / 26; 30 min; typed 16
  - Ořechov, Jeřábkova → Modřice, Olympia: FEWER; slots 13:41 14:41 15:41 16:41, real 13:11 13:41 14:11 14:41 15:11 15:41 16:11 16:41; exact / within 3 / all 7 / 7 / 24; 29 min; typed 40

### 511 Modřice - Rajhrad - Syrovice

Modřice - Bobrava shuttles 13:05, 14:05, 16:05, 18:05 (back :18): every 60, window 13:00-15:00, 1 bus. Popovice (no other line): the two afternoon rounds of one bus as they run (Rajhrad 12:58 - Syrovice - Popovice - Rajhrad, hospic; 14:15 again to Rajhrad, železniční stanice), every 480, 1 bus. Block 511/107 14:37 -> 514/403 14:43: the 514 trip is a slot of 514 every 30, so it stays there. The 15:11 Agropodnik trip is on the owner check. **After the review (18 Dec):** Every 480: 13:05, 14:05, 16:05 / 13:18, 14:18, 16:18; 1 bus. Off: 18:05. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Unchanged, every 480: the Bobrava shuttles run 13:05, 14:05, 16:05, 18:05 (back 13:18, 14:18, 16:18): every 60 would leave 15:05 and 17:05 empty, every 120 the 13:05 off and 12:18 / 18:18 empty.

- **511**, every 480, 1 bus, window 13:00-16:30
  - Modřice, železniční stanice → Modřice, Bobrava, střed: ok; slots 13:05 14:05 16:05, real 13:05 14:05 16:05; exact / within 3 / all 3 / 3 / 6; 13 min; typed 244 304 424
  - Modřice, Bobrava, střed → Modřice, železniční stanice: ok; slots 13:18 14:18 16:18, real 13:18 14:18 16:18; exact / within 3 / all 4 / 4 / 6; 9 min; typed 257 317 437
- **511 Popovice**, every 480, 1 bus, window 12:30-15:00
  - Rajhrad, železniční stanice → Syrovice: ok; slots 12:58, real 12:58; exact / within 3 / all 1 / 1 / 1; 7 min; typed 237
  - Syrovice → Popovice: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 1; 17 min; typed 244
  - Popovice → Rajhrad, hospic: ok; slots 13:22, real 13:22; exact / within 3 / all 1 / 1 / 2; 7 min; typed 261
  - Rajhrad, hospic → Syrovice: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 1; 5 min; typed 314
  - Syrovice → Popovice: ok; slots 14:20, real 14:20; exact / within 3 / all 1 / 1 / 1; 17 min; typed 319
  - Popovice → Rajhrad, železniční stanice: ok; slots 14:37, real 14:37; exact / within 3 / all 1 / 1 / 1; 6 min; typed 336

### 512 Modřice - Dolní Kounice - Trboušany - Kupařovice - Malešovice

Modřice :30 to Kupařovice hourly 11:30-18:30 (13:30 on to Malešovice, 17:30 Trboušany only), back past Dolní Kounice :01 (Kupařovice :45), read at the knot; 2 buses. Dolní Kounice shorts: Modřice :00 and Dolní Kounice :31 with 2-minute turns at both ends (17:00 / 17:29 / 17:31 / 17:58 / 18:00), every 60, window 16:30-18:30, 1 bus. Branch check "beyond" for the 13:30 to Malešovice (Malešovice is on 164, Znojemsko). **After the review (18 Dec):** Both every 480: 512 Modřice 13:30-16:30, 18:30 / Dolní Kounice 14:01-18:01 (2); 512 Dolní Kounice as one bus runs: 15:00, 17:00, 18:00 / 14:31, 15:31, 17:31 (1). Off: 17:30 to Trboušany, 14:45, 15:45 (-> 154), 19:30, DK 15:16, 16:31. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Both every 60 again: 512 :30 / Dolní Kounice :01, typed for 12:00-19:00, 2 buses (17:30 ends at Trboušany; the 15:45 and 18:45 from Kupařovice stand for the trips that start at Dolní Kounice 16:01 and Trboušany 18:53; named). 512 Dolní Kounice :00 / :31, 14:31-18:00, 1 bus. Item 6: the 16:00 to Kupařovice is now typed (its Dolní Kounice part, a slot of 512 Dolní Kounice).

- **512**, every 60, 2 buses, window 12:00-19:00
  - Modřice, železniční stanice → Kupařovice: ok; slots 12:30 13:30 14:30 15:30 16:30 17:30(-) 18:30, real 12:30 13:30 14:30 15:30 16:00 16:30 18:30; exact / within 3 / all 8 / 8 / 11; 46 min; typed 29
  - Kupařovice → Modřice, železniční stanice: ok; slots 12:45 13:45 14:45 15:45 16:45 17:45 18:45, real 12:45 13:45 14:45 15:00 15:45 16:45 17:45 18:45; exact / within 3 / all 14 / 14 / 15; 43 min; typed 44
- **512 Dolní Kounice**, every 60, 1 bus, window 14:30-18:30
  - Modřice, železniční stanice → Dolní Kounice, Masarykovo náměstí: FEWER; slots 15:00 16:00 17:00 18:00, real 14:30 14:45 15:00 15:30 15:45 16:00 16:30 17:00 17:30 18:00; exact / within 3 / all 7 / 7 / 23; 29 min; typed 59
  - Dolní Kounice, Masarykovo náměstí → Modřice, železniční stanice: ok; slots 14:31 15:31 16:31 17:31, real 14:31 15:31 16:31 17:31; exact / within 3 / all 6 / 6 / 6; 27 min; typed 30

### 513 Modřice - Němčičky - Jezeřany-Maršovice

Modřice :11 (13:11, 14:11, 16:11, 17:11; 15:26 15 min late) by Medlov and Jezeřany-Maršovice :28 hourly. Anchor 16:30 (window 16:00-18:00) exact. 2 buses. **After the review (18 Dec):** Every 480: Modřice 13:11, 14:11, 15:26, 16:11, 17:11 (the 17:11 without Medlov) / Jezeřany-Maršovice 13:28-17:28; 2 buses. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 60 again (:11 / :28), typed for 13:00-18:00, 2 buses; the 15:11 stands for the 15:26 (named). Item 6: the 18:56 from Modřice named (its bus comes from Jezeřany-Maršovice 17:28 and goes back 19:55).

- **513**, every 60, 2 buses, window 13:00-18:00
  - Modřice, železniční stanice → Jezeřany-Maršovice, točna: ok; slots 13:11 14:11 15:11(-) 16:11 17:11, real 13:11 14:11 15:26 16:11 17:11; exact / within 3 / all 6 / 6 / 13; 44 min; typed 10
  - Jezeřany-Maršovice, točna → Modřice, železniční stanice: ok; slots 13:28 14:28 15:28 16:28 17:28, real 13:28 14:28 15:28 16:28 17:28; exact / within 3 / all 6 / 6 / 12; 33 min; typed 27

### 514 Rajhrad - Blučina - Židlochovice

Rajhrad :13 / :43 and Opatovice :26 / :56 every 30 (14:26-17:56), exact, with the timetable's turns of 1 and 2 minutes. 1 bus. Rajhrad, hospic shorts off the pattern. **After the review (18 Dec):** Every 480: Rajhrad 13:28, 14:13-17:13 / Opatovice 13:44, 14:26-17:26; 1 bus. Off: 17:43, 18:43 / 13:12, 17:56. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 30 again (:13 / :43, :26 / :56), typed for 14:00-18:00, 1 bus. Before 14:13 the line is hourly at other minutes (13:28, 13:12, 13:44: off, named); 18:13, 18:26, 18:56 named. Item 2: 511 14:37 -> 514 14:43 stays apart (a slot of 514 every 30).

- **514**, every 30, 1 bus, window 14:00-18:00
  - Rajhrad, železniční stanice → Opatovice: ok; slots 14:13 14:43 15:13 15:43 16:13 16:43 17:13 17:43, real 14:13 14:43 15:13 15:43 16:13 16:43 17:13 17:43; exact / within 3 / all 9 / 13 / 22; 12 min; typed 12
  - Opatovice → Rajhrad, železniční stanice: ok; slots 14:26 14:56 15:26 15:56 16:26 16:56 17:26 17:56, real 14:26 14:56 15:26 15:56 16:26 16:56 17:26 17:56; exact / within 3 / all 11 / 11 / 22; 15 min; typed 25

### 520 Židlochovice - Žabčice - Přísnotice - Vranovice

Židlochovice, AS :26 and Přísnotice :45 hourly, exact. 1 bus. The 13:26 to Vranovice and back, the 14:00 / 14:15 and 12:45 shorts off the pattern. **After the review (18 Dec):** Every 480: Židlochovice 14:26-19:26 / Přísnotice 13:58, 14:45-18:45; 1 bus. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 60 again (:26 / :45), typed for 13:00-19:30, 1 bus; the 13:45 stands for the 13:58 (named), the 19:45 has none. The 19:26 is the 505 bus (through, apart).

- **520**, every 60, 1 bus, window 13:00-19:30
  - Židlochovice, autobusová stanice → Přísnotice: ok; slots 13:26 14:26 15:26 16:26 17:26 18:26 19:26, real 13:26 14:00 14:26 15:26 16:26 17:26 18:26 19:26; exact / within 3 / all 9 / 9 / 15; 17 min; typed 25
  - Přísnotice → Židlochovice, autobusová stanice: ok; slots 13:45(-) 14:45 15:45 16:45 17:45 18:45, real 13:58 14:45 15:45 16:45 17:45 18:45; exact / within 3 / all 7 / 7 / 12; 15 min; typed 44

### 528 Měnín - Blučina - Židlochovice

Every 120 with three slots each way: Židlochovice :28 every hour and :58 in even hours, Blučina :17 every hour and :47 in even hours; exact in 16:00-18:00 (16:28, 16:58, 17:28 / 16:17, 16:47, 17:17), 1 bus. **After the review (18 Dec):** Every 480 (8 each way, every real trip 13:08-18:57); 1 bus. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Unchanged, every 480 (every real trip 13:08-18:57): every 30 only 15:58-17:28, no interval holds the afternoon.

- **528**, every 480, 1 bus, window 13:00-19:00
  - Židlochovice, železniční stanice → Blučina, náměstí: ok; slots 13:08 13:53 14:28 15:58 16:28 16:58 17:28 18:23, real 13:08 13:53 14:28 15:58 16:28 16:58 17:28 18:23; exact / within 3 / all 9 / 9 / 21; 11 min; typed 27 82 247 292 327 417 447 477
  - Blučina, náměstí → Židlochovice, železniční stanice: ok; slots 13:37 14:17 14:47 16:17 16:47 17:17 17:57 18:57, real 13:37 14:17 14:47 16:17 16:47 17:17 17:57 18:57; exact / within 3 / all 8 / 8 / 21; 9 min; typed 16 56 116 276 316 346 436 466

### 530 Vranovice - Ivaň - Pasohlávky - Drnholec

Vranovice :15 and Drnholec :15 hourly 14:15-17:15 / 15:15-17:15, exact. 2 buses. The 13:45 from Vranovice is the 165 bus (165 + 530). Block 530/111 19:15 -> 174 19:45 Nový Přerov (Břeclavsko): a slot of this hourly line, named on the card. **After the review (18 Dec):** Every 480: Vranovice 14:15-17:15, 19:15 / Drnholec 13:15, 15:15-17:15, 18:10; 2 buses. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 60 again (:15 / :15), typed for 15:00-18:00, 2 buses; named: the 18:15 from Vranovice runs only to Ivaň, the 18:15 back stands for the 18:10, the 14:15 and 19:15 from Drnholec have no real trip. Item 2: 530 19:15 -> 174 stays apart (a slot of hourly 530), as the Břeclavsko card says.

- **530**, every 60, 2 buses, window 15:00-18:00
  - Vranovice, železniční stanice → Drnholec: ok; slots 15:15 16:15 17:15, real 15:15 16:15 17:15; exact / within 3 / all 5 / 5 / 10; 30 min; typed 14
  - Drnholec → Vranovice, železniční stanice: ok; slots 15:15 16:15 17:15, real 15:15 16:15 17:15; exact / within 3 / all 5 / 5 / 10; 30 min; typed 14

### 612 Sokolnice - Boleradice

Sokolnice :26 and Boleradice :17 hourly through Žatčany, exact, 2 buses. More buses on the direct road (Sokolnice 14:00, 15:00, 15:56, 16:56, 17:56) and back by Moutnice, Rozařín and Měnín, Jalovisko (13:17, 14:45, 15:50), which no other line serves: "612 Jalovisko" every 480 with the 14:00 / 15:00 out and 14:45 / 15:50 back, 2 buses. The 13:17 (Jalovisko) and 14:17 (Borkovany; Borkovany is on 109, Břeclavsko) are variants of the :17 slot: off the pattern. Passing check ONE WAY at Šitbořice: the direct trips. **After the review (18 Dec):** 612 every 480 through Žatčany: 14:26-18:26 / 15:17-19:17 (2). 612 Jalovisko (item 6) every 480 at the real minutes of the direct road: Sokolnice 14:00, 15:00, 15:56, 16:56 / Boleradice 13:17, 14:45, 15:50 (by Jalovisko), 16:57 (straight) (2). Off: 13:26 to Šitbořice, 17:56, 14:17 by Borkovany. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** 612 every 60 again (:26 / :17 through Žatčany), typed for 14:30-19:30, 2 buses; the 13:26, 13:17 and 14:17 repeats have no real trip through Žatčany (named). 612 Jalovisko stays every 480 (no minute repeats).

- **612**, every 60, 2 buses, window 14:30-19:30
  - Sokolnice, železniční stanice → Boleradice: ok; slots 15:26 16:26 17:26 18:26 19:26, real 15:26 16:26 17:26 18:26 19:26; exact / within 3 / all 13 / 13 / 14; 42 min; typed 25
  - Boleradice → Sokolnice, železniční stanice: ok; slots 15:17 16:17 17:17 18:17 19:17, real 15:17 16:17 17:17 18:17 19:17; exact / within 3 / all 11 / 11 / 12; 44 min; typed 16
- **612 Jalovisko**, every 480, 2 buses, window 13:00-17:30
  - Sokolnice, železniční stanice → Boleradice: ok; slots 14:00 15:00 15:56 16:56, real 14:00 15:00 15:56 16:56; exact / within 3 / all 4 / 5 / 6; 32 min; typed 299 359 415 475
  - Boleradice → Sokolnice, železniční stanice: ok; slots 13:17 14:45 15:50 16:57, real 13:17 14:45 15:50 16:57; exact / within 3 / all 4 / 4 / 7; 42 min; typed 256 344 409 476

### 701 Brno - Mokrá-Horákov - Hostěnice - Pozořice

Out of Úzká every 15 to three ends, back at no fixed minute; per end, exact every-480 rows: Mokrá-Horákov, lom 7 + 7 trips, 3 buses; Hostěnice, chaty 5 + 5, 2 buses; Pozořice 13:56, 15:06, 16:06 out and 14:51, 15:39, 17:21 back past Pozořice, náměstí, 3 buses. 702/47 13:14 Úzká - Pozořice, škola runs on as 701/48 13:52 (block, same on 15 Dec); the 13:14 is no slot of 702, so the pair is one line "702 + 701" every 480, 1 bus. 9 buses in all, above the records' 6: regrouping by the real chains was not done. **After the review (18 Dec):** Regrouped by the 28 Sep vehicle working (items 7 and 8: 9 buses against 6 in the records): six one-bus lines, 701 Hostěnice, 701 Hostěnice B, 701 Mokrá, 701 Mokrá B, 701 Pozořice and 702 + 701 (which after the through 702 13:14 -> 701 13:52 runs the 14:51 and 16:21 Mokrá rounds); 6 buses. Each leg is its own trip with its own running time (13:36 and 14:51 to lom 35 minutes) and road (by cementárna where the trip goes). Off: Úzká 15:06, 16:36, 17:06, 17:36, 18:38 to Pozořice, Pozořice, škola 15:37. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Item 5: 702 + 701 follows the working: 702 13:14 -> 701 13:52 -> 701/83 15:06 to Pozořice, then empty to Úzká (assumed). The Mokrá round 14:51 / 15:43 / 16:21 / 17:10 it ran before has no bus before it in the working: 701 Mokrá C, one bus (link 15:43 -> 16:21 assumed). 7 buses against 6 in the records of 1-18 Dec: the bus of the 14:51 comes from another line in reality. 701 Pozořice: the 13:56 leaves Pozořice, náměstí at 14:51 in the working, which is the 14:49 from Pozořice, škola (701/30); the checker reads it as a contradiction only because that trip starts at škola.

- **701 Hostěnice**, every 480, 1 bus, window 13:00-19:30
  - Brno, Úzká → Hostěnice, chaty: ok; slots 13:21, real 13:21 13:56; exact / within 3 / all 1 / 1 / 5; 41 min; typed 260
  - Hostěnice, chaty → Brno, Úzká: ok; slots 14:32, real 14:05 14:32; exact / within 3 / all 1 / 1 / 4; 45 min; typed 331
  - Brno, Úzká → Hostěnice, chaty: FEWER; slots 15:36, real 15:06 15:36 16:06 16:36; exact / within 3 / all 2 / 2 / 6; 39 min; typed 395
  - Hostěnice, chaty → Brno, Úzká: ok; slots 16:35, real 16:35 17:32; exact / within 3 / all 1 / 1 / 4; 42 min; typed 454
  - Brno, Úzká → Hostěnice, chaty: FEWER; slots 18:08, real 17:06 17:36 18:08 18:38; exact / within 3 / all 1 / 1 / 6; 37 min; typed 67
  - Hostěnice, chaty → Brno, Úzká: ok; slots 18:53, real 18:53; exact / within 3 / all 1 / 1 / 5; 38 min; typed 112
- **701 Hostěnice B**, every 480, 1 bus, window 12:30-16:30
  - Brno, Úzká → Hostěnice, chaty: ok; slots 12:36, real 12:36; exact / within 3 / all 2 / 2 / 4; 39 min; typed 215
  - Hostěnice, chaty → Brno, Úzká: ok; slots 13:32, real 13:06 13:32; exact / within 3 / all 2 / 2 / 7; 45 min; typed 271
  - Brno, Úzká → Hostěnice, chaty: ok; slots 14:36, real 14:36; exact / within 3 / all 1 / 1 / 4; 39 min; typed 335
  - Hostěnice, chaty → Brno, Úzká: FEWER; slots 15:20, real 15:02 15:20 15:50; exact / within 3 / all 2 / 2 / 4; 42 min; typed 379
- **701 Mokrá**, every 480, 1 bus, window 13:30-19:00
  - Brno, Úzká → Mokrá-Horákov, lom: ok; slots 13:36, real 13:36 13:56; exact / within 3 / all 1 / 2 / 11; 35 min; typed 275
  - Mokrá-Horákov, lom → Brno, Úzká: FEWER; slots 14:25, real 13:40 14:13 14:25 14:40; exact / within 3 / all 2 / 2 / 13; 37 min; typed 324
  - Brno, Úzká → Mokrá-Horákov, lom: FEWER; slots 15:21, real 15:06 15:21 15:36; exact / within 3 / all 1 / 2 / 6; 33 min; typed 380
  - Mokrá-Horákov, lom → Brno, Úzká: ok; slots 16:10, real 15:58 16:10; exact / within 3 / all 1 / 2 / 4; 37 min; typed 429
  - Brno, Úzká → Mokrá-Horákov, lom: FEWER; slots 16:51, real 16:36 16:51 17:06 17:36 18:08 18:38; exact / within 3 / all 1 / 1 / 9; 33 min; typed 470
  - Mokrá-Horákov, lom → Brno, Úzká: ok; slots 18:10, real 17:40 18:10; exact / within 3 / all 1 / 2 / 7; 33 min; typed 69
- **701 Mokrá B**, every 480, 1 bus, window 14:00-17:30
  - Brno, Úzká → Mokrá-Horákov, lom: ok; slots 14:16, real 14:16; exact / within 3 / all 1 / 1 / 3; 33 min; typed 315
  - Mokrá-Horákov, lom → Brno, Úzká: ok; slots 14:58, real 14:58 15:10; exact / within 3 / all 2 / 2 / 5; 34 min; typed 357
  - Brno, Úzká → Mokrá-Horákov, lom: ok; slots 15:51, real 15:51 16:06; exact / within 3 / all 1 / 1 / 3; 33 min; typed 410
  - Mokrá-Horákov, lom → Brno, Úzká: ok; slots 16:28, real 16:28 16:43; exact / within 3 / all 1 / 1 / 3; 34 min; typed 447
- **701 Pozořice**, every 480, 1 bus, window 13:30-18:30
  - Brno, Úzká → Pozořice, náměstí: ok; slots 13:56, real 13:56; exact / within 3 / all 1 / 1 / 5; 52 min; typed 295
  - Pozořice, náměstí → Brno, Úzká: FEWER; slots 14:51, real 13:54 14:51 15:39; exact / within 3 / all 1 / 1 / 9; 56 min; typed 350
  - Brno, Úzká → Pozořice, náměstí: FEWER; slots 16:06, real 16:06 16:36 17:06 17:36; exact / within 3 / all 1 / 1 / 7; 50 min; typed 425
  - Pozořice, náměstí → Brno, Úzká: ok; slots 17:21, real 17:21; exact / within 3 / all 1 / 1 / 4; 53 min; typed 20
- **702 + 701**, every 480, 1 bus, window 13:00-17:00
  - Brno, Úzká → Pozořice, škola: ok; slots 13:14, real 13:14; exact / within 3 / all 1 / 1 / 2; 32 min; typed 253
  - Pozořice, škola → Brno, Úzká: FEWER; slots 13:52, real 13:52 14:49 15:37; exact / within 3 / all 1 / 1 / 4; 55 min; typed 291
  - Brno, Úzká → Pozořice, náměstí: ok; slots 15:06, real 15:06; exact / within 3 / all 1 / 1 / 2; 50 min; typed 365
  - Pozořice, náměstí → Brno, Úzká: not timed
- **701 Mokrá C**, every 480, 1 bus, window 14:30-17:30
  - Brno, Úzká → Mokrá-Horákov, lom: ok; slots 14:51, real 14:36 14:51; exact / within 3 / all 1 / 2 / 5; 35 min; typed 350
  - Mokrá-Horákov, lom → Brno, Úzká: ok; slots 15:43, real 15:28 15:43; exact / within 3 / all 2 / 2 / 4; 34 min; typed 402
  - Brno, Úzká → Mokrá-Horákov, lom: ok; slots 16:21, real 16:21; exact / within 3 / all 1 / 1 / 1; 33 min; typed 440
  - Mokrá-Horákov, lom → Brno, Úzká: ok; slots 17:10, real 17:10; exact / within 3 / all 1 / 2 / 2; 37 min; typed 9

### 702 Brno - Pozořice - Viničné Šumice

Úzká every 15 (:14 :44 by Pozořice, Jezera; :29 :59 straight) 14:14-16:29; back past Pozořice, náměstí at :10 :25 :40 :55, read at the knot (the 16:10 starts there, on the line's path). Anchor 15:00 (window 14:30-16:30): out 8 of 8 exact, back 7 of 8 within 3. 7 buses. Úzká - Pozořice shorts off the pattern (passing check ONE WAY at Černovičky). **After the review (18 Dec):** Item 2: typed by road at the real minutes, 702 would need 9 buses (by Jezera out and through Kovalovice back, 8 + 8, 5 buses; straight out and fast back, 5 + 5, 4 buses; grouped by the real chains also 9) against 7 every 15, so it stays every 15. The card lists each road with its minutes and running time; stop lists are the majority (out by Jezera, back through Kovalovice); the 22 slots in 13:00-19:00 without a real trip are named on the card, exact would need 9. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Unchanged (every 15, 7 buses); the card now names the 36 of 64 slots in 12:00-20:00 without a real trip (exact by road would need 9).

- **702**, every 15, 7 buses, window 14:30-16:30
  - Brno, Úzká → Viničné Šumice, točna: ok; slots 14:44 14:59 15:14 15:29 15:44 15:59 16:14 16:29, real 14:44 14:59 15:14 15:29 15:44 15:59 16:14 16:29; exact / within 3 / all 12 / 25 / 35; 46 min; typed 13
  - Viničné Šumice, točna → Brno, Úzká: ok; slots 14:44(-) 14:59 15:14 15:29 15:44 15:59 16:14 16:29, real 14:59 15:14 15:29 15:44 15:59 16:14 16:29; exact / within 3 / all 9 / 24 / 39; 41 min; typed 13

### 710 Šlapanice - Jiříkovice - Blažovice

Šlapanice :07 / :37 and Blažovice :21 / :51 every 30, exact; the bus turns at Blažovice at once and at Šlapanice in 2 minutes. 1 bus. **After the review (18 Dec):** Every 480: Šlapanice 14:07-17:07, 18:06 / Blažovice 14:21-17:21, 18:20; 1 bus. Back stop list by Ponětovice (5 of 8); the 14:51, 15:51, 16:51 without Ponětovice named. **After the confirming review (18 Dec, third pass; replaces the above where they differ):** Every 30 again (:07 / :37, :21 / :51), typed for 14:00-17:30, 1 bus; the 13:37 / 13:51 stand for the 13:44 / 13:58; the 17:37 and 18:37 run only to Jiříkovice and the 17:51 / 18:51 have no real trip (named).

- **710**, every 30, 1 bus, window 14:00-17:30
  - Šlapanice, Riegrova → Blažovice, hostinec: ok; slots 14:07 14:37 15:07 15:37 16:07 16:37 17:07, real 14:07 14:37 15:07 15:37 16:07 16:37 17:07; exact / within 3 / all 8 / 16 / 24; 14 min; typed 6
  - Blažovice, hostinec → Šlapanice, Riegrova: ok; slots 14:21 14:51 15:21 15:51 16:21 16:51 17:21, real 14:21 14:51 15:21 15:51 16:21 16:51 17:21; exact / within 3 / all 7 / 11 / 25; 14 min; typed 20

### Coach 721330 Ivančice - Moravský Krumlov - Hrotovice - Třebíč - Jihlava - Humpolec - Praha

Coach, one pair a day (Ivančice 4:55, Praha 15:20) plus Třebíč - Praha 13:30 and Praha - Třebíč 18:30 on its stops. Every 480 with Praha 15:20 timed and the way to Praha untimed (as Svitavsko 830): 1 coach; timing both would need 2. IRREGULAR in the audit: a coach with one trip each way. The version is valid only to 1 Jan 2027.

- **721330**, every 480, 1 bus, window 14:30-16:30
  - Praha, ÚAN Florenc → Ivančice, náměstí: ok; slots 15:20, real 15:20; exact / within 3 / all 1 / 1 / 1; 210 min; typed 379
  - Ivančice, náměstí → Praha, ÚAN Florenc: not timed

### Coach 721345 Brno - Hradec Králové - Trutnov - Pec pod Sněžkou

Coach of UNITED BUSES (Brno - Hradec Králové - Trutnov - Pec pod Sněžkou). Trip 807 Brno, Dolní nádraží 16:00 - Hradec Králové runs every day (its code R is seat reservation, not a day); back only on Fridays (808) and Sundays (810). Every 480 with an empty return, 1 coach; the card says so.

- **721345**, every 480, 1 bus, window 15:30-19:30
  - Brno, Dolní nádraží → Hradec Králové, Terminál HD: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 1; 177 min; typed 419
  - Hradec Králové, Terminál HD → Brno, Dolní nádraží: not timed

### 726048 (city line 48) Brno - Kobylnice - Prace

Not modelled: two BORS morning trips of Brno city line 48 (Brno buses sheet).

### 841314 Bystřice nad Pernštejnem - Rožná - Nedvědice - Tišnov - Kuřim

Kraj Vysočina licence; two pairs a day: Bystřice 16:14 and Kuřim, TE 18:10 in the afternoon, every 480, 1 bus; the 0:14 and 8:14 repeats have no real trip (the 4:14 / 6:10 pair is 4 hours off). The only line here for Borač, Doubravník and Nedvědice in the afternoon.

- **841314**, every 480, 1 bus, window 16:00-19:00
  - Bystřice nad Pernštejnem, Novoměstská → Kuřim, TE: ok; slots 16:14, real 16:14; exact / within 3 / all 1 / 1 / 1; 81 min; typed 433
  - Kuřim, TE → Bystřice nad Pernštejnem, Novoměstská: ok; slots 18:10, real 18:10; exact / within 3 / all 1 / 1 / 2; 81 min; typed 69

## Slots 12:00-20:00 without a real trip within 3 minutes

Every slot of every Simutrans line in 12:00-20:00, read against the trips its leg stands for (third pass: the window widened from 13:00-19:00 to 12:00-20:00). "in" = inside the line's typed window (its own afternoon span; each is named on its card as an approximation), "out" = a repeat outside it, named on the card. 702 (every 15; exact would need 9 buses against 7) is the only line with many. No real trip is typed by two Simutrans lines.

- 161: Zoologická zahrada 19:51 (out), Nemocnice Bohunice 12:47 (out), Nemocnice Bohunice 18:47 (out), Nemocnice Bohunice 19:47 (out)
- 161 + 402: Nemocnice Bohunice 12:07 (out), Nemocnice Bohunice 13:07 (out), Nemocnice Bohunice 19:07 (out), Veselka 12:23 (out), Veselka 13:23 (out), Veselka 19:23 (out)
- 403: Labská 12:42 (out), Labská 13:42 (out), Labská 19:42 (out), samoobsluha 12:11 (out), samoobsluha 13:11 (out), samoobsluha 14:11 (out), samoobsluha 19:11 (out)
- 404 + 510: Nemocnice Bohunice 12:24 (out), Nemocnice Bohunice 19:24 (out), kostel 12:00 (out), Olympia 12:47 (out), Olympia 17:47 (out), Olympia 18:47 (out), Olympia 19:47 (out), kostel 12:29 (out), kostel 13:29 (out), kostel 18:29 (out), kostel 19:29 (out)
- 510: Jeřábkova 12:41 (out), Jeřábkova 17:41 (out), Jeřábkova 18:41 (out), Jeřábkova 19:41 (out)
- 405: Nemocnice Bohunice 12:12 (out), Nemocnice Bohunice 13:12 (out), železniční stanice 12:17 (out), železniční stanice 13:17 (out), železniční stanice 14:17 (out), železniční stanice 17:17 (out), železniční stanice 18:17 (out), železniční stanice 19:17 (out)
- 406: Nemocnice Bohunice 12:29 (out), Nemocnice Bohunice 19:29 (out), Nemocnice Bohunice 19:59 (out), náměstí 12:15 (out), náměstí 13:15 (out), náměstí 18:45 (out), náměstí 19:15 (out), náměstí 19:45 (out)
- 401: náměstí 18:34 (in)
- 501: Ústřední hřbitov 12:37 (out), Ústřední hřbitov 17:37 (out), Ústřední hřbitov 18:37 (out), Ústřední hřbitov 19:37 (out), Jeřábkova 12:17 (out), Jeřábkova 17:17 (out), Jeřábkova 18:17 (out)
- 501 Nebovidy: Ústřední hřbitov 17:52 (out), Ústřední hřbitov 18:52 (out), Ústřední hřbitov 19:52 (out), dolní konec 12:04 (out), dolní konec 18:04 (out), dolní konec 19:04 (out)
- 502: Ústřední hřbitov 12:22 (out), Ústřední hřbitov 19:22 (out), Nemocnice Bohunice 12:03 (out), Nemocnice Bohunice 18:03 (in), Nemocnice Bohunice 19:03 (out)
- 502 Ostopovice: Nemocnice Bohunice 12:23 (out), Nemocnice Bohunice 13:23 (out), Nemocnice Bohunice 18:23 (out), Nemocnice Bohunice 19:23 (out), smyčka 12:56 (out), smyčka 13:56 (out), smyčka 16:56 (in), smyčka 18:56 (out), smyčka 19:56 (out)
- 422: železniční stanice 17:19 (out), železniční stanice 19:19 (out), Hlína 16:47 (out), Hlína 17:47 (out), Hlína 18:47 (out), Hlína 19:47 (out)
- 430: železniční stanice 18:19 (out), náměstí 12:49 (out), náměstí 13:49 (in), náměstí 14:49 (in), náměstí 17:49 (out), náměstí 19:49 (out)
- 431: náměstí 18:45 (out), Hrubšice 13:00 (in), Hrubšice 19:00 (out)
- 154: náměstí 17:27 (out), náměstí 18:27 (out), náměstí 19:27 (out), železniční stanice 12:22 (out), železniční stanice 16:22 (out), železniční stanice 17:22 (out), železniční stanice 18:22 (out), železniční stanice 19:22 (out)
- 154 Medlov: železniční stanice 12:42 (out), železniční stanice 16:42 (out), železniční stanice 17:42 (out), železniční stanice 18:42 (out), železniční stanice 19:42 (out), Medlov 12:01 (out), Medlov 13:01 (out), Medlov 17:01 (out), Medlov 18:01 (out), Medlov 19:01 (out)
- 512: železniční stanice 17:30 (in), železniční stanice 19:30 (out), Kupařovice 19:45 (out)
- 512 Dolní Kounice: železniční stanice 12:00 (out), železniční stanice 13:00 (out), železniční stanice 14:00 (out), železniční stanice 19:00 (out), Masarykovo náměstí 12:31 (out), Masarykovo náměstí 13:31 (out), Masarykovo náměstí 18:31 (out), Masarykovo náměstí 19:31 (out)
- 105: železniční stanice 12:35 (out)
- 504: Ústřední hřbitov 12:10 (out), Ústřední hřbitov 19:10 (out), náměstí 12:00 (out), náměstí 13:00 (out), náměstí 14:00 (out), náměstí 19:00 (out)
- 505: smyčka 12:03 (out), smyčka 12:33 (out), smyčka 13:03 (out), smyčka 13:33 (out), smyčka 19:03 (out), smyčka 19:33 (out), železniční stanice 12:00 (out), železniční stanice 12:30 (out), železniční stanice 13:00 (out), železniční stanice 13:30 (out), železniční stanice 18:30 (out), železniční stanice 19:00 (out), železniční stanice 19:30 (out)
- 509: Chrlické náměstí 12:51 (out), Chrlické náměstí 13:51 (out), Chrlické náměstí 19:51 (out), obchodní středisko 12:22 (out), obchodní středisko 13:22 (out), obchodní středisko 14:22 (out), obchodní středisko 19:22 (out)
- 509 Modřice: CTP DHL 12:10 (out), CTP DHL 12:40 (out), CTP DHL 13:10 (out), CTP DHL 16:40 (out), CTP DHL 17:40 (out), CTP DHL 18:40 (out), CTP DHL 19:10 (out), CTP DHL 19:40 (out), váha 12:15 (out), váha 15:45 (in), váha 17:45 (out), váha 18:15 (out), váha 18:45 (out), váha 19:15 (out), váha 19:45 (out)
- 513: železniční stanice 12:11 (out), železniční stanice 15:11 (in), železniční stanice 18:11 (out), železniční stanice 19:11 (out), točna 18:28 (out), točna 19:28 (out)
- 514: železniční stanice 12:13 (out), železniční stanice 12:43 (out), železniční stanice 13:13 (out), železniční stanice 13:43 (out), železniční stanice 18:13 (out), železniční stanice 19:13 (out), železniční stanice 19:43 (out), Opatovice 12:26 (out), Opatovice 12:56 (out), Opatovice 13:26 (out), Opatovice 13:56 (out), Opatovice 18:26 (out), Opatovice 18:56 (out), Opatovice 19:26 (out), Opatovice 19:56 (out)
- 520: Přísnotice 12:45 (out), Přísnotice 13:45 (in), Přísnotice 19:45 (out)
- 530: železniční stanice 12:15 (out), železniční stanice 13:15 (out), železniční stanice 18:15 (out), Drnholec 12:15 (out), Drnholec 14:15 (out), Drnholec 18:15 (out), Drnholec 19:15 (out)
- 165: náměstí 12:24 (out), náměstí 19:24 (out), autobusové nádraží 12:47 (out), autobusové nádraží 19:47 (out)
- 151 Kobylnice: Jírova 16:45 (out), Jírova 18:45 (out), Jírova 19:45 (out), obecní úřad 12:12 (out), obecní úřad 13:12 (out), obecní úřad 17:12 (out), obecní úřad 18:12 (out), obecní úřad 19:12 (out)
- 612: železniční stanice 13:26 (out), Boleradice 13:17 (out), Boleradice 14:17 (out)
- 302: Zoologická zahrada 12:13 (out), Zoologická zahrada 12:43 (out), Zoologická zahrada 13:43 (out), Zoologická zahrada 17:43 (out), Zoologická zahrada 18:13 (out), Zoologická zahrada 18:43 (out), Zoologická zahrada 19:13 (out), Zoologická zahrada 19:43 (out), železniční stanice 12:23 (out), železniční stanice 12:53 (out), železniční stanice 13:53 (out), železniční stanice 17:53 (out), železniční stanice 19:23 (out)
- 302 U Luhu: Zoologická zahrada 12:28 (out), Zoologická zahrada 12:58 (out), Zoologická zahrada 13:28 (out), Zoologická zahrada 13:58 (out), Zoologická zahrada 17:58 (out), Zoologická zahrada 18:28 (out), Zoologická zahrada 18:58 (out), Zoologická zahrada 19:28 (out), Zoologická zahrada 19:58 (out), U Luhu 12:19 (out), U Luhu 12:49 (out), U Luhu 13:19 (out), U Luhu 13:49 (out), U Luhu 14:19 (out), U Luhu 18:19 (out), U Luhu 18:49 (out), U Luhu 19:19 (out), U Luhu 19:49 (out)
- 303: Zoologická zahrada 19:43 (out), náměstí 12:21 (out), náměstí 17:21 (in)
- 303 Hvozdec: Zoologická zahrada 13:13 (out), náměstí 12:51 (out), náměstí 16:51 (out), náměstí 17:51 (out), náměstí 18:51 (out), náměstí 19:51 (out)
- 304 Kuřim: Díly pod sv. Jánem 12:15 (out), Díly pod sv. Jánem 12:45 (out), Díly pod sv. Jánem 13:15 (out), Díly pod sv. Jánem 13:45 (out), Díly pod sv. Jánem 18:45 (out), Díly pod sv. Jánem 19:15 (out), Díly pod sv. Jánem 19:45 (out), Záhoří 12:29 (out), Záhoří 12:59 (out), Záhoří 13:29 (out), Záhoří 18:29 (out), Záhoří 18:59 (out), Záhoří 19:29 (out), Záhoří 19:59 (out)
- 311: železniční stanice 18:09 (in)
- 312: železniční stanice 13:23 (out), železniční stanice 19:36 (out)
- 312 Lažánky: železniční stanice 12:53 (out), železniční stanice 18:53 (out), železniční stanice 19:53 (out), Lažánky 12:36 (out), Lažánky 13:36 (out), Lažánky 18:36 (out), Lažánky 19:36 (out)
- 321 + 320: železniční stanice 12:00 (out), chaloupky 12:37 (out), obecní úřad 19:24 (out), Lipůvka 12:06 (out), železniční stanice 19:00 (out), chaloupky 19:37 (out), Nuzířov 19:12 (out)
- 210: železniční stanice 12:04 (out), železniční stanice 12:49 (out), železniční stanice 13:04 (out), železniční stanice 13:49 (out), železniční stanice 19:04 (out), horní zastávka 12:22 (out), horní zastávka 12:37 (out), horní zastávka 13:22 (out), horní zastávka 13:37 (out), horní zastávka 14:22 (out), horní zastávka 18:37 (out), horní zastávka 19:22 (out), horní zastávka 19:37 (out)
- 210 Hostěnice: železniční stanice 12:20 (out), železniční stanice 13:20 (out), železniční stanice 17:20 (out), železniční stanice 19:20 (out), obecní úřad 12:56 (out), obecní úřad 13:56 (out), obecní úřad 17:56 (out), obecní úřad 18:56 (out), obecní úřad 19:56 (out), železniční stanice 12:34 (out), železniční stanice 13:34 (out), železniční stanice 19:34 (out), horní zastávka 12:52 (out), horní zastávka 13:52 (out), horní zastávka 19:52 (out)
- 702: Úzká 12:14 (out), Úzká 12:29 (out), Úzká 12:44 (out), Úzká 12:59 (out), Úzká 13:14 (out), Úzká 13:59 (out), Úzká 16:44 (out), Úzká 16:59 (out), Úzká 17:14 (out), Úzká 17:29 (out), Úzká 17:59 (out), Úzká 18:29 (out), Úzká 18:59 (out), Úzká 19:29 (out), Úzká 19:59 (out), točna 12:14 (out), točna 12:29 (out), točna 12:44 (out), točna 12:59 (out), točna 13:14 (out), točna 13:44 (out), točna 13:59 (out), točna 14:44 (in), točna 16:44 (out), točna 16:59 (out), točna 17:29 (out), točna 17:44 (out), točna 17:59 (out), točna 18:14 (out), točna 18:29 (out), točna 18:44 (out), točna 18:59 (out), točna 19:14 (out), točna 19:29 (out), točna 19:44 (out), točna 19:59 (out)
- 710: Riegrova 12:07 (out), Riegrova 13:37 (out), Riegrova 17:37 (out), Riegrova 18:37 (out), Riegrova 19:37 (out), hostinec 12:21 (out), hostinec 13:51 (out), hostinec 17:51 (out), hostinec 18:51 (out), hostinec 19:51 (out)

## Real trips 12:00-20:00 typed on no line

Every trip of the day leaving 12:00-20:00 that no slot of any Simutrans line types (within 3 minutes at the leg's reading point). The cards name them as off the pattern (the short trips by kind); the 610 trips other than the two of 151 + 610 belong to the Vyškovsko sheet and are left out.

- 105: 12:40 žel.st. - ÚAN Zvonařka; 12:55 ÚAN Zvonařka - žel.st.; 13:05 ÚAN Zvonařka - průmyslová zóna jih; 13:06 Ústřední hřbitov - průmyslová zóna jih; 14:15 žel.st. - ÚAN Zvonařka; 14:32 průmyslová zóna jih - Ústřední hřbitov; 14:35 ÚAN Zvonařka - žel.st.; 14:37 průmyslová zóna jih - ÚAN Zvonařka; 15:35 ÚAN Zvonařka - žel.st.; 16:10 žel.st. - ÚAN Zvonařka; 19:55 ÚAN Zvonařka - u parku
- 151: 13:42 ObÚ - Jírova; 13:54 žel.st. - škola; 16:15 Jírova - ObÚ; 16:42 ObÚ - Jírova; 16:45 Jírova - Riegrova; 17:21 Riegrova - Jírova; 18:42 ObÚ - Jírova; 18:45 Jírova - Riegrova; 19:15 Jírova - Riegrova; 19:51 Riegrova - Jírova
- 153: 12:46 žel.st. - žel.st.; 13:07 žel.st. - Říčany; 13:19 žel.st. - nám.; 13:30 Říčany - nám.; 13:46 žel.st. - žel.st.; 14:30 nám. - Říčany; 15:00 nám. - žel.st.; 15:30 Říčany - nám.; 17:00 nám. - žel.st.; 17:19 žel.st. - nám.; 17:47 hor.konec - žel.st.; 17:51 žel.st. - nám.; 18:00 nám. - Říčany; 18:14 nám. - žel.st.; 19:00 nám. - žel.st.; 19:00 Říčany - nám.
- 154: 12:16 MŠ - aut.st.; 12:17 žel.st. - Medlov; 12:42 Medlov - žel.st.; 13:10 Masarykovo nám. - nám.; 13:57 nám. - Masarykovo nám.; 13:59 nám. - Jeřábkova; 15:17 nám. - Jeřábkova; 15:22 žel.st. - Masarykovo nám.; 17:16 Masarykovo nám. - žel.st.; 17:22 žel.st. - žel.st.; 17:35 žel.st. - Masarykovo nám.; 18:35 žel.st. - Masarykovo nám.; 19:16 Masarykovo nám. - žel.st.; 19:35 žel.st. - Masarykovo nám.
- 161: 12:17 Nemocnice Bohunice - Zoologická zahrada; 12:21 Zoologická zahrada - Nemocnice Bohunice; 13:17 Nemocnice Bohunice - Zoologická zahrada; 14:55 náves - Nemocnice Bohunice; 18:27 Nemocnice Bohunice - Zoologická zahrada; 19:27 Nemocnice Bohunice - Zoologická zahrada
- 163: 17:08 žel.st. - Křižínkov; 18:08 žel.st. - nám.; 18:25 nám. - Níhov
- 165: 12:45 žel.st. - nám.; 12:47 aut.nádr. - žel.st.; 13:45 žel.st. - nám.; 19:47 aut.nádr. - žel.st.; 19:55 nám. - žel.st.
- 210: 12:17 hor.zast. - žel.st.; 12:19 žel.st. - hor.zast.; 12:49 žel.st. - ObÚ; 13:17 hor.zast. - žel.st.; 13:19 žel.st. - hor.zast.; 13:36 ObÚ - žel.st.; 13:49 žel.st. - ObÚ; 14:07 hor.zast. - žel.st.; 14:22 ObÚ - žel.st.; 17:20 žel.st. - ObÚ; 18:07 ObÚ - žel.st.; 19:08 ObÚ - žel.st.; 19:20 žel.st. - hor.zast.; 19:47 hor.zast. - žel.st.
- 302: 12:13 Zoologická zahrada - Jinačovice; 12:35 Jinačovice - Zoologická zahrada; 12:43 Zoologická zahrada - Jinačovice; 13:00 Jinačovice - Zoologická zahrada; 13:43 Zoologická zahrada - Jinačovice; 14:00 Jinačovice - Zoologická zahrada; 17:43 Zoologická zahrada - Jinačovice; 18:05 Jinačovice - Zoologická zahrada; 18:17 Zoologická zahrada - žel.st.; 18:47 Zoologická zahrada - žel.st.; 19:17 Zoologická zahrada - žel.st.; 19:39 U Luhu - Zoologická zahrada; 19:47 Zoologická zahrada - TOS
- 303: 12:15 nám. - Zoologická zahrada; 12:45 nám. - Zoologická zahrada; 13:13 Zoologická zahrada - nám.; 17:15 nám. - Zoologická zahrada
- 304: 12:23 NC Královo Pole - Podlesí; 12:23 žel.st. - Záhoří; 12:29 Záhoří - žel.st.; 13:03 NC Královo Pole - Podlesí; 13:53 žel.st. - Záhoří; 14:03 Podlesí - nádraží; 18:29 Záhoří - žel.st.; 18:34 nádraží - Záhoří; 18:55 Podlesí - NC Královo Pole; 19:58 NC Královo Pole - TOS
- 311: 14:39 žel.st. - žel.st.
- 312: 12:13 nám. - TOS; 13:16 TOS - Braníškov; 14:00 ObÚ - žel.st.; 15:08 žel.st. - nám.; 19:37 žel.st. - ObÚ
- 314: 14:47 Prefa - žel.st.
- 320: 19:30 žel.st. - kostel; 19:54 kostel - ObÚ
- 321: 12:07 chaloupky - žel.st.
- 331: 13:57 žel.st. - ZD; 14:41 ZD - žel.st.; 15:57 žel.st. - Pejškov; 19:57 žel.st. - Pejškov
- 333: 12:03 točna - žel.st.; 12:07 žel.st. - nám.; 13:30 nám. - žel.st.; 18:39 žel.st. - točna; 19:39 žel.st. - nám.
- 335: 12:35 aut.st. - žel.st.
- 336: 12:21 Vratislávka - žel.st.; 17:38 žel.st. - Skryje; 18:38 žel.st. - Strážek; 19:38 žel.st. - škola; 19:41 Strážek - žel.st.
- 350: 12:31 Milešín - žel.st.
- 401: 13:15 Javůrek - Nemocnice Bohunice; 14:12 Nemocnice Bohunice - nám.; 18:12 Nemocnice Bohunice - Domašov
- 402: 13:07 Nemocnice Bohunice - Říčany; 17:02 Nemocnice Bohunice - hor.konec
- 403: 12:41 samoobsluha - Labská; 13:14 ObÚ - samoobsluha; 13:52 Labská - samoobsluha; 13:59 ObÚ - samoobsluha; 14:21 samoobsluha - Labská; 14:49 ObÚ - náves; 19:55 Labská - samoobsluha
- 404: 12:04 Nemocnice Bohunice - nákup.stř.; 12:34 Nemocnice Bohunice - kostel; 12:59 kostel - Nemocnice Bohunice; 13:08 nákup.stř. - ObÚ; 13:53 nákup.stř. - ObÚ; 14:43 nákup.stř. - ObÚ
- 406: 12:19 Nemocnice Bohunice - nám.; 14:44 Nemocnice Bohunice - nám.; 16:14 Nemocnice Bohunice - nám.; 16:44 Nemocnice Bohunice - nám.
- 411: 19:58 ObÚ - Pod cihelnou
- 420: 12:01 Zálesná Zhoř - žel.st.; 13:31 žel.st. - Březina; 13:43 Březina - žel.st.; 14:19 žel.st. - rozc.1.0; 14:59 rozc.1.0 - žel.st.; 15:19 žel.st. - Zbraslav; 15:51 Zbraslav - žel.st.; 19:19 žel.st. - Zálesná Zhoř
- 421: 12:15 točna - žel.st.; 12:19 žel.st. - točna; 13:19 žel.st. - točna; 14:15 točna - žel.st.; 14:45 točna - žel.st.; 14:49 žel.st. - točna; 15:19 žel.st. - točna; 16:45 točna - žel.st.; 17:49 žel.st. - točna; 18:49 žel.st. - MěÚ; 19:03 MěÚ - žel.st.; 19:15 točna - žel.st.
- 422: 17:09 Hlína - žel.st.; 19:09 Hlína - žel.st.
- 423: 12:07 Kamínky - Mohelno; 13:14 Domašov - žel.st.; 14:07 nám. - škola; 14:22 škola - nám.; 17:20 aut.st. - Kamínky; 18:15 žel.st. - nám.; 19:12 žel.st. - Kamínky; 19:27 nám. - Kamínky
- 430: 12:41 nám. - žel.st.; 13:41 nám. - žel.st.; 14:41 nám. - žel.st.
- 431: 13:10 Hrubšice - nám.
- 501: 12:12 Ústřední hřbitov - Jeřábkova; 12:22 Jeřábkova - Ústřední hřbitov; 14:17 Ústřední hřbitov - dol.konec; 14:44 dol.konec - Ústřední hřbitov; 15:07 Ústřední hřbitov - dol.konec; 15:42 Jeřábkova - dol.konec; 15:54 dol.konec - Ústřední hřbitov; 16:07 Ústřední hřbitov - dol.konec; 16:44 dol.konec - Ústřední hřbitov; 17:07 Ústřední hřbitov - dol.konec; 17:24 dol.konec - Ústřední hřbitov; 17:27 Jeřábkova - Ústřední hřbitov; 17:42 Ústřední hřbitov - Jeřábkova; 18:02 Ústřední hřbitov - dol.konec; 18:07 Jeřábkova - Ústřední hřbitov; 18:39 dol.konec - Ústřední hřbitov; 18:42 Ústřední hřbitov - Jeřábkova; 19:02 Ústřední hřbitov - dol.konec; 19:14 dol.konec - Ústřední hřbitov; 19:32 Ústřední hřbitov - dol.konec
- 502: 12:23 Nemocnice Bohunice - Ústřední hřbitov; 16:51 smyčka - Nemocnice Bohunice; 18:13 Nemocnice Bohunice - Ústřední hřbitov; 19:13 Nemocnice Bohunice - smyčka; 19:26 smyčka - Nemocnice Bohunice
- 504: 12:30 nám. - Ústřední hřbitov; 14:12 nám. - Ústřední hřbitov; 14:40 Ústřední hřbitov - ObÚ; 15:11 ObÚ - Ústřední hřbitov; 15:40 Ústřední hřbitov - nám.; 19:00 Ústřední hřbitov - nám.
- 505: 12:45 žel.st. - žel.st.; 12:59 žel.st. - žel.st.; 13:15 žel.st. - smyčka; 13:18 smyčka - žel.st.; 13:45 žel.st. - smyčka; 18:45 žel.st. - žel.st.; 19:14 žel.st. - aut.st.; 19:15 žel.st. - žel.st.; 19:59 žel.st. - žel.st.
- 509: 12:02 váha - Chrlické náměstí; 13:51 Chrlické náměstí - váha; 14:32 váha - Chrlické náměstí
- 510: 12:11 Jeřábkova - Olympia; 12:47 Olympia - Jeřábkova; 14:21 Jeřábkova - žel.st.; 17:47 Olympia - Jeřábkova
- 511: 12:47 žel.st. - žel.st.; 15:11 Agropodnik - smyčka; 15:12 žel.st. - smyčka; 18:05 žel.st. - střed
- 512: 14:45 žel.st. - Masarykovo nám.; 15:16 Masarykovo nám. - žel.st.; 15:45 žel.st. - Masarykovo nám.; 17:30 žel.st. - Trboušany; 19:30 žel.st. - Masarykovo nám.
- 513: 12:00 žel.st. - točna; 15:26 žel.st. - točna; 18:56 žel.st. - točna; 19:55 točna - žel.st.
- 514: 12:12 Opatovice - žel.st.; 12:30 žel.st. - Opatovice; 13:12 Opatovice - žel.st.; 13:28 žel.st. - Opatovice; 13:44 Opatovice - hospic; 13:51 hospic - váha; 14:02 váha - hospic; 19:11 Opatovice - žel.st.; 19:30 žel.st. - Opatovice
- 520: 12:45 Přísnotice - žel.st.; 13:51 žel.st. - aut.st.; 14:00 aut.st. - Přísnotice; 14:15 Přísnotice - žel.st.
- 528: 12:08 žel.st. - nám.; 12:37 nám. - žel.st.; 19:23 žel.st. - nám.; 19:37 nám. - žel.st.
- 530: 18:10 Drnholec - žel.st.; 18:15 žel.st. - Ivaň
- 612: 13:26 žel.st. - Nikolčická; 13:54 Nikolčická - žel.st.; 14:17 Boleradice - žel.st.; 17:56 žel.st. - Boleradice
- 701: 12:05 chaty - Úzká; 12:53 škola - Úzká; 15:37 škola - Úzká; 16:36 Úzká - nám.; 17:06 Úzká - nám.; 17:36 Úzká - nám.; 18:38 Úzká - nám.; 19:38 Úzká - chaty; 19:42 nám. - Úzká
- 702: 12:06 Úzká - točna; 12:36 točna - Úzká; 12:51 Úzká - točna; 13:17 nám. - Úzká; 13:54 točna - Úzká; 13:59 Úzká - nám.; 14:18 Zetor - smyčka - rozc.; 16:44 Úzká - nám.; 16:51 točna - Úzká; 17:04 Úzká - točna; 17:24 Úzká - točna; 17:58 točna - Úzká; 19:03 točna - Úzká
- 710: 12:09 host. - Riegrova; 13:44 Riegrova - host.; 13:58 host. - Riegrova; 17:37 Riegrova - Jiříkovice; 17:45 Jiříkovice - Riegrova; 18:36 Riegrova - Jiříkovice; 18:45 Jiříkovice - Riegrova
- 721330: 13:30 aut.nádr. - ÚAN Florenc; 18:30 ÚAN Florenc - aut.nádr.

## Found in the data

- 729511 and 729514 have no version from 13 Dec 2026 (their old versions ended on 12 Dec); their trips (511/101-107, 514/400-403) are now on the other licences of 511 and 514, so the plan's 31 and 54 trips are 25 and 50.
- Five licences have two versions with the same dates and identical trips (729105, 726530, 727530, 728530, 729154): either is the same timetable.
- 29 of the chosen versions are marked as diversion timetables; those valid all year are IDS JMK's regular timetables; 504 and 154 run on diversions to 31 Mar 2027 (some of their licences), modelled as they run.
- Line 407 (Troubsko - Omice, 28 Sep feed) does not run from 13 Dec; its trips are 403.
- 726048 (two BORS morning trips) is part of Brno city line 48, whose other licence 727048 is on the Brno buses sheet.
- 721330 is valid only until 1 Jan 2027.
- 721345 trip 807 runs every day (code R is seat reservation); back only Fridays (808) and Sundays (810).
- DPMB licences 738302 and 738053 (the DPMB part of 302 and 303) have no version from 13 Dec in this export; their 25 and 26 trips were read from the version to 12 Dec and confirmed in the 18 Dec feed.
- The 18 Dec IDS JMK feed lists the Modřice - Bobrava shuttles twice, as 511/505-512 (as in the JDF) and as 511/108-123 with the same times: no export gap.

## Not checked

- Vehicles: the records of 1-18 Dec (registers/JMK/2026-12-18) were used for 405 / 430 (1BY7160), the 302 / 303 DPMB buses, the 151 / 48 pair (5L15061, 6J95191 on 151/3 and 48/41) and the bus counts of 701, 423, 302, 430 and 163 (item 8 of the review). The lines typed as their buses run (402, 423, 304, 331, 335, 336, 701, 105, 153, 151, 411) follow the 28 Sep IDS JMK vehicle working (a trip's departure_time at its last stop is the next departure of its vehicle), matched to 15 Dec by line, trip number and minute; the switching turns in them (Javůrek, Domašov, 321 + 320, 210) rest on that working and on bus counts, not on plates.
- 151 (third pass): typed as its buses run, each trip to its own end; the empty runs that close the rounds (Sokolnice - Jírova twice, Měnín - Jírova, Měnín - Židlochovice) and the 13:30 -> 13:56 link at Židlochovice are assumed, not in the 28 Sep working.
- Guaranteed connections and timed hubs; stands.
- The sheet page: 04_roster and 06_render were not run.
- The comparison with the 18 Dec feed was made JDF -> feed (every JDF trip of the day is in the feed with the same first departure). The reverse cannot be made by day: the feed has no trips.txt, so its extra trip numbers (514/58, 300-321: weekend trips of 728514) cannot be dated.

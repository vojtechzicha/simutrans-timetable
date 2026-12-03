# Praha-východ: method check for the 13 Dec 2026 timetable (service day Tue 15 Dec 2026)

Written 3 Dec 2026 by the praha-vychod designer. Inputs: `update-2026-12-13.md` (groups A/B/C/D), the 15 Dec readings
against the 2 Nov ones (`pidreg-before`), `audit-*` of the final `run_oblast.py praha-vychod` run. Window = the builder's
fit band (anchor − 30 to anchor + 90). "x/y" = window slots with a real departure within 3 min / window slots.

The main cause of the changes: the Strančice train connections moved. The pulse at Strančice, železniční stanice is now
arrivals :13 / :43 and departures :14 / :44 (was about :18 / :48 and :04–:07 / :34–:37), so every Strančice line moved
by 5–10 min (461, 462, 469, 490, 582, 685, and 653 and 761 behind them).

## Group A

**461** (Strančice – Velké Popovice – Kamenice). 2 Nov: Kamenice line Strančice :07 / Kamenice :50; pivovar line Strančice
:37 / Kunice :44. 15 Dec: Kamenice line Strančice :14 (15:14–18:14) / Kamenice :45 (14:45–17:45); pivovar line Strančice
:44 (14:44–18:44, via Dolní Lomnice except the 15:44) / pivovar :27, passing Kunice :39 (15:39–18:39; the 14:17 and 16:21
via Dolní Lomnice also pass Kunice at :39). Same two Simutrans lines, knot Kunice kept. Step 4: all four legs 2/2 exact.
Each line now turns at Strančice in 1 min (arrivals :13 / :43, departures :14 / :44), so the builder sizes them 1 + 1
bus (was 2 + 2). The old pooling option (461 at Strančice, 3 instead of 4) is gone: a K → P → K circuit would need 3.
Hand anchor 16:00 kept and re-justified: 13:00–14:32 holds short trips off both patterns (passing audit EACH WAY at
Velké Popovice, pošta: 13:02, 13:06, 13:20, 13:36, 13:50, 14:06, 14:17, 14:32 — all listed on the card); the
builder's default window would sit on them. Path audit: slot 16:27 = the 16:21 via Dolní Lomnice (named in the why).
Lojovice works (to 30 Jun 2027) run as on 2 Nov; Lojovice trips 9:36 / 19:44, back 10:18 / 20:26, listed (stops on 761).

**761** (Todice loop). 2 Nov hourly :55 (hand anchor 16:30). 15 Dec: 13:21, 14:21, 15:05, 15:59, 17:05, 18:05, 18:35
(14:21 and 18:05 run the loop the other way). Every 60 at :05 fails in the default window 15:30–17:30 (16:05 vs 15:59,
6 min; 1/2). Every 120 with 15:05 + 15:59: window 2/2 exact; over the day 15:05, 15:59, 17:05 exact, 17:59 vs 18:05 6
min. Hand anchor removed. Off: 13:21, 14:21, 18:35. 1 bus. The Todice chain with 363 (2 Nov) is gone from the reading;
removed from the note.

**462** (Strančice – Všešímy circuit, every 240). Minutes moved: 14:55 / 15:08 / 15:37 / 16:04 → 14:44 (to SŠŘ) /
15:01 / 15:14 (to Všešímy via SŠŘ) / 15:57. One bus as before (the real 14:44 → 15:01 → 15:14 → 15:57 round; 1-min turn
at Strančice 15:13 → 15:14). No slot in the window (sparse line): each slot's real trip is named on the card.
Off: 17:14 / 17:31 and 18:14 / 18:29 rounds.

**582**. Olivovna 15:54 → 15:44 (Strančice 16:34 unchanged). Step 4 1/1 both ways. New stops Říčany, Marvánek and Na obci
both ways; route order corrected on the card (Strančice – Všestary – Tehov – Světice – Říčany). 1 bus.

**685**. 2 Nov hourly :32 / :58 (0-minute turn at Černé Voděrady). 15 Dec one bus at 60–90 min: Strančice 13:32, 15:14,
16:14, 17:44, 18:44; Voděrady 14:15, 15:45, 16:55, 18:15. Window 15:30–17:30: out 16:14 (1), back 15:45, 16:55 (2).
Every 60 :14 fails (17:14 empty), every 60 :45 / :55 fails (10 min off); every 120 Strančice 16:14 / Voděrady 16:55
passes (1/1 each) with 5 exact over the day (10:14, 16:14, 20:14; 6:55, 16:55). Two-slot variants either fail the window
or need 2 buses. 1 bus. Why not hourly like 411 Brnky / 490 (approximate + owner check): those are hourly lines with
one drifting or missing trip; 685 is one bus at 60–90 min (5 out / 4 back in 13:00–19:00). Hourly :14 / :45 (sized by the
builder: also 1 bus) leaves a slot empty in the window each way (17:14, 16:45 against 16:55) and has 5 exact trips over
the day against 5 for every 120 — no gain, so every 120, the passing pattern. The passing audit's EACH WAY at Černé Voděrady, ObÚ is the bus's other rounds
(13:32/14:15, 15:14/15:45, 17:44/18:15), listed on the card as off the pattern. `lay: 0` removed (no 0-minute turn now).

**653**. Poddubí 16:47 → 16:37; Ondřejov 15:50 unchanged. 1/1. 1 bus.

**490** — structure changed. 2 Nov: irregular mix of Stříbrná Skalice and Ondřejov trips, one line read at Ondřejov,
every 120 with 3 slots, 3 buses. 15 Dec: out of Strančice every 30 from 15:14, alternating :14 to Stříbrná Skalice
(15:14–19:14) and :44 to Ondřejov (14:34, 15:44–17:44); back Stříbrná Skalice :33 (16:33–18:33; also 13:43, 15:03),
Ondřejov :18 (14:18, 16:18, 17:18; also 14:48). The short turn is now a clean hourly variant, so it gets its own line
(the Ex4 rule for short-turn variants): 490 (Skalice) every 60 :14 / :33, 2 buses; 490 Ondřejov every 60 :44 / :18
(`notvia` Stříbrná Skalice), 1 bus. Step 4: Ondřejov 2/2 and 2/2; Skalice out 2/2; **Skalice back 1/2** (the 15:33
slot has no trip; the real one leaves 15:03) → approximate, **owner check** with every 120 (17:14 / 16:33, exact,
1 bus — sized by the builder — instead of 2, halves the line). The old passing flag EACH WAY at Všestary, Vávrov is gone.

**411**. Holosmetky :16 → :11 (Kobylisy :55 same): 2/2. Brnky back :42 → :48 (2/2); Brnky out :25 still 1/2 (17:35 real,
pre-existing owner check, minutes refreshed). Brnky turn is no longer 0-minute: `lay: 0` removed. 1 + 1 bus.

**374**. Back :11 / :38 → :12 / :39 (4/4; the 15:42 from Odolena Voda, závod now on the 15:39 slot). Out unchanged.
The Odolena Voda, Závod works ended 12 Dec; the závod trip pair (14:30, back 15:33) is the same and stays listed. 3 buses.

**373** — route changed. The 15 Dec trips run Panenské
Břežany – Odolena Voda, Dolínek – Ke Stadionu – Dolínek, Vodolská – Dolní náměstí – Veliká Ves and ends at Veliká Ves;
the Úžice variant runs Odolena Voda – Úžice – Neratovice, Korycany – Veliká Ves. Out of Kobylisy still every 40
(15:32 / 16:12 / 16:52, 16:12 via Úžice); back from Veliká Ves 15:37, 16:23 (via Úžice), 17:12 (direct). Same structure:
every 120, three slots each way, out direct (explicit stop list, rt 38), back `stops_via` Úžice, Netřeba (rt 48).
Step 4 3/3 both ways. Core points reordered. Clears UNCOVERED Odolena Voda, Dolínek, Vodolská and the new passing flag at
Dolínek. Off: out 12:55, 13:52, 14:42; back 13:50, 14:47, 17:46, 19:03. Path audit: slot 16:12 is a Úžice trip (named).
ONE WAY at Úžice, Netřeba: the out Úžice trips, on the back leg's path. 3 buses.

**343** (343 Zeleneč only). The midday round 13:05 / 13:29 → 13:10 / 13:34. 1 bus.

**335** — route and window changed. Back trips no longer loop round Štiřín, Všedobrovice, Petříkov (64 min instead of
71); back 13:16, 14:28, 14:57, 16:27, 17:16, 18:20. Out: Hlubočinka 14:05, 15:05, 16:06, 17:05, 18:20; Radějovice 13:34,
14:40, 15:31, 16:33, 17:50. The builder's anchor moved to 15:10 (busiest 14:40–16:40: 8 departures against 6 in
15:00–17:00). Outstation, inbound rate (2 back in the window): every 120, out Hlubočinka 15:05 / 16:06 (2/2, FEWER by
design: 5 real out, the Radějovice buses stay out; same as 2 Nov), back 14:57 / 16:27 (2/2 exact). 4 buses.
**Owner check:** back 16:27 / 17:16 (the 2 Nov window) is 3 buses and exact over more of the day, but its 15:16 slot is
empty in the builder's window (the 369 rule: no hand anchor to hide it). Live-map plates in the note are 2 Nov's.

**482** (hourly option :08 / :53 sized by the builder: 4 buses). Brandýs, autobusové stanoviště :39 → :08, Pražská :22 / :52 → :21 / :51, Mělník :15 / :45 → :23 / :53.
Still every 30 at its 15:00 peak (hand anchor, window 14:30–16:30): out 4/4 after adding `core_to` Neratovice,
Kojetická (the 15:51 Pražská trip ends at Neratovice, U Vojtěcha), back 4/4. rt out set to 79 (the direct road; the
median 84 mixed in the Tuhaň trips). Need 6 → 7: both ends now wait 26 min (cycle 210). The Pražská trips and the 16:08
run via Tuhaň and Červená Píska (+9 min); the modelled path is the direct road and both stops are on 476 (Mělnicko),
named on the card (path audit 2 flags, ONE WAY at Tuhaň, Červená Píska). Kostelec nad Labem, Martinská → náměstí is the
feed's stop. 482 Rožkovo údolí: 15:01 / 15:33 → 15:28 / 15:41 (the 14:08 trip's run-on and the 15:41 return), 1/1.

**765**. The road between Pacov and Křenice is reversed (out: Pacov – Březí, u křížku – Březí – Křenice; back the other
way). Křenice out :46 → :53, knot_rt 61 → 68 (Olivovna way, 14:45 → 15:53), rt 81 → 78 (Sibřina :02, škola +1).
Explicit stop list replaced by the 14:45 trip's. Back Sibřina :19 / škola :17 unchanged (73 min). Step 4 2/2 both.
3 buses.

## The 1-minute turns at Strančice
461, 461 Velké Popovice, 490, 490 Ondřejov and 462 (15:13 → 15:14) arrive at Strančice one minute before they leave, as the
timetable allows (arrivals :13 / :43, departures :14 / :44). With the loop rule the typed departure equals the arrival
minute, the same dependency on the automatic Leave up to as the 0-minute turns. Sized by the builder with `lay: 3` on
those legs: 461 1 → 2, 461 Velké Popovice 1 → 2, 490 2 → 3, 490 Ondřejov 1 → 2, 462 1 → 2, **5 buses more** (133 instead
of 128). Written into `notes`.

## Stops that lost their afternoon service
Diff of the 13:00–19:00 stop sets, 2 Nov against 15 Dec: Kostelec nad Labem, Martinská (482; the stop is no longer in
the feed, 482 serves Kostelec nad Labem, náměstí) and four Prague stops of the gone XS9 (on Prague city lines). Nothing to
model.

## Stops of other okresy that only lines of this sheet serve
Úžice, Kopeč and Úžice, Netřeba (okres Mělník) are on 373 only (modelled, on its way back). Neratovice, Korycany is on
373 and 479. Tuhaň and Tuhaň, Červená Píska are on 476 (Mělnicko, modelled via Tuhaň) as well as 482.

## Group B

- **303**: text still true (the new Praha, Druhanická is a Prague stop of the Druhanická works).
- **469** — treated as A: the Strančice minute moved 14:07 → 14:04 (all three afternoon trips at :04), so the slot was
  3 min off where it can be exact; at "14:04". Route now Všechromy – Kašovice – Předboř – Sklenka – Otice – Všechromy,
  náves – Svojšovice – Světice – Marvánek – Na obci; note and why updated; loop trip 16:36 → 16:44. Strančice, Všechromy
  is now on every 469 trip: its coverage exception and the sheet owner check (+1 bus to serve it) are removed.
- **686** — treated as A: Říčany :00 → :03, Úvaly :11 → :13 (every trip; the old values were 3 and 2 min off, 0 exact).
  at [3] / [13]; route via Březí, u křížku and Pacov, horní Pacov; running times 42 / 40. 2 buses.

## Group C: drifted minutes (coordinator follow-up, 3 Dec)
The owner wants exact real minutes, so C slots that drifted 1–3 min were moved (`drift.py praha-vychod berounsko`; Berounsko
printed nothing). Structure and need unchanged.
- **371**: Řež back :05 / :35 → :06 / :36 (window 4/4 exact); 371 Astrapark back 15:33 / 16:03 → 15:34 / 16:04; 371 Klecánky
  back 16:26 / 17:02 → 16:27 / 17:03; 371 Vodochody back 14:35 → 14:36. Out minutes unchanged. Note: u hřbitova back
  :07 / :37 → :08 / :38; running times in the whys.
- **391**: back knot at Úvaly, železniční stanice :54 → :52 (OC Pražská :50 → :48; 14:52–19:52, the 12:54 / 13:54 come from
  OC Pražská). With the new minute the builder's out running time (41, a median mixing the 12:37 / 13:07 OC trips) left
  0 min at OC Pražská and sized 3 buses; set `rt` 37 by hand (32 to the station + 5 round the loop, as the 12:37), 2 buses
  as before.
- **MHD Říčany 3**: Pacov :02 / :32 → :04 / :34 (window 4/4, 25 of 25 exact). The buses now wait 6 min at Pacov; note says so.
- **489**: text only. The afternoon really changed: Strančice :34 until 15:34, then :44 (16:44–19:44). The builder's window
  is 13:40–15:40 (busiest two hours), where :34 is exact 2/2; in the 16:00 window no hourly slot passes (15:34 and 16:44).
  Kept :34; the note now names the :44 departures as off the pattern. Louňovice :29 unchanged.
- **303, 484**: window still exact and the afternoon unchanged (303 lost only the 19:34 → 19:29 and a morning trip; 484
  differs only before 12:00). Not changed; text still true.

## Sheet text

`notes`, `sheet_good_to_know`, `sheet_options`: 482 every 30 13:21–16:53, 7 buses, hourly option :08 / :53; 461 pooling
option removed; 0-minute turns now only 344 and 484; 335's chain 10 of 20 and its listed departures. Owner checks: 411
minutes refreshed, sheet check (Všechromy) removed, 490 and 335 added. Coverage exception Strančice, Všechromy removed.

## Table (old 2 Nov → new 15 Dec; every; slots; need)

| Line | Simutrans line | Old | New |
|---|---|---|---|
| 335 | 335 | 120; 16:06, 17:20 / 16:24, 17:09; 3 | 120; 15:05, 16:06 / 14:57, 16:27; 4 |
| 343 | 343 Zeleneč | 480; 13:05 / 13:29; 1 | 480; 13:10 / 13:34; 1 |
| 373 | 373 | 120; 15:32, 16:12, 16:52 / OV 15:38, 16:24, 17:11; 3 | 120; same out / Veliká Ves 15:37, 16:23, 17:12; 3 |
| 374 | 374 | 60; :00 :30 / :11 :38; 3 | 60; :00 :30 / :12 :39; 3 |
| 411 | 411 | 60; :55 / :16; 1 | 60; :55 / :11; 1 |
| 411 | 411 Brnky | 60; :25 / :42; 1 | 60; :25 / :48; 1 |
| 461 | 461 | 60; :07 / :50; 2 | 60; :14 / :45; 1 |
| 461 | 461 Velké Popovice | 60; :37 / Kunice :44; 2 | 60; :44 / Kunice :39; 1 |
| 462 | 462 | 240; 14:55, 15:08, 15:37, 16:04; 1 | 240; 14:44, 15:01, 15:14, 15:57; 1 |
| 469 | 469 | 120; 14:07 / 15:02; 1 | 120; 14:04 / 15:02; 1 |
| 482 | 482 | 30; Pražská :22 / Mělník :15; 6 | 30; Pražská :21 / Mělník :23; 7 |
| 482 | 482 Rožkovo údolí | 480; 15:01 / 15:33; 1 | 480; 15:28 / 15:41; 1 |
| 490 | 490 | 120; 15:34, 16:04, 17:02 / Ondřejov 15:28, 16:28, 16:58; 3 | 60; :14 / Stříbrná Skalice :33; 2 |
| 490 | 490 Ondřejov | – | 60; :44 / :18; 1 |
| 582 | 582 | 120; 16:34 / 15:54; 1 | 120; 16:34 / 15:44; 1 |
| 653 | 653 | 120; 15:50 / 16:47; 1 | 120; 15:50 / 16:37; 1 |
| 685 | 685 | 60; :32 / :58; 1 | 120; 16:14 / 16:55; 1 |
| 686 | 686 | 60; :00 / :11; 2 | 60; :03 / :13; 2 |
| 761 | 761 | 60; :55; 1 | 120; 15:05, 15:59; 1 |
| 765 | 765 | 60; Křenice :46 / Sibřina :19; 3 | 60; Křenice :53 / Sibřina :19; 3 |
| 371 (C) | 371 | 30; :15 :45 / Řež :05 :35; 3 | 30; :15 :45 / Řež :06 :36; 3 |
| 371 (C) | 371 Astrapark | 120; 15:08, 15:23 / 15:33, 16:03; 2 | 120; 15:08, 15:23 / 15:34, 16:04; 2 |
| 371 (C) | 371 Klecánky | 120; 15:38, 16:38 / 16:26, 17:02; 2 | 120; 15:38, 16:38 / 16:27, 17:03; 2 |
| 371 (C) | 371 Vodochody | 480; 14:08 / 14:35; 1 | 480; 14:08 / 14:36; 1 |
| 391 (C) | 391 | 60; :07 / Úvaly, železniční stanice :54; 2 | 60; :07 / Úvaly, železniční stanice :52; 2 |
| MHD Říčany 3 (C) | MHD Říčany 3 | 30; :02 :32 / Pacov :02 :32; 2 | 30; :02 :32 / Pacov :04 :34; 2 |

Totals: 69 → 70 Simutrans lines, 128 → 128 buses.

## Open questions
- Owner checks: 335 (4 buses exact in its busiest hours, or 3 with an empty slot there), 490 (hourly approximate, or
  every 120 exact), 411 Brnky (unchanged question, new minutes).
- The Strančice 1-minute turns (above): +5 buses if the fork's Leave up to does not let them go. The 2 Nov plates show
  461 buses alternating between the two ends; the 14 Dec poll will show what the buses do on the new minutes.
- 489 runs :34 until 15:34 and :44 after; modelled at :34 (its busiest hours), the evening :44 trips off the pattern.

## Review of 3 Dec applied (`review-2026-12-03.md`)
All FIX rows applied; no disagreement.
- Card text: 303 back 46 → 44 min; 371 Klecánky 23 / 25 → 17 / 19 min (the 16:27 by Astrapark in 25); 391 working note
  dropped; 461 Velké Popovice: only the 16:21 passes Kunice at :39 (the 14:17 passes at 14:35); 490 note names the
  1-minute turns and their cost (490 3 buses, 490 Ondřejov 2); MHD Říčany 3 back 27 → 25 min, 3-min turn at Jažlovice.
- 462: `rt` 16 on the legs to and from Všešímy (the slot trips run via SŠŘ; 13 was the median with the 17:14 / 17:31);
  the note names the 1-minute turn and offers the 8-entry circuit (all four rounds, same bus, every 240) as an option.
  Need stays 1.
- `sheet_good_to_know`: "461, 462 and 490 turn at Strančice in 1 min …; with a 3-minute turn they need 5 buses more."
- 489 (C line, judgement): anchor 16:30, Strančice :34 → :44, Louňovice :29 with `lay: 0` (the real 0-minute turn).
  Builder run: window 16:00–18:00 exact both ways, out 45 min, back 48 min via Menčice, need 2 (unchanged). The busiest
  two hours 13:40–15:40 hold 4 shuttle trips on the line's own stops (282 rule for the hand anchor); the :34 departures
  until 15:34 are listed as 10 min before the pattern. Path audit: the 17:44 slot trip runs via Menčice (both roads are on
  the line, said in the why).
- Owner checks 411 and 490 in plain words (no "Step 4").
- Neratovice, Lobkovice, škola (876): on 15 Dec served 13:00–19:00 only by 480 (Mělnicko, 14:00 Neratovice → Kostelec) and
  the school line 876 (14:05). Mělnicko has it as a coverage exception (350 m from Neratovice, Lobkovice, hřbitov, on 482
  every 30). Added the same reason to this sheet's `coverage_exceptions`. The run still lists it under "another Středočeský
  okres" (that list ignores exceptions; the `--final` pass reads Mělnicko's). Mělnicko's text quotes the 480 trip as 13:46;
  on 15 Dec it is 14:00 (their sheet, not changed here).

| Line | Simutrans line | Before the review | After |
|---|---|---|---|
| 489 (C) | 489 | 60; Strančice :34 / Louňovice :29; 2 | 60; Strančice :44 / Louňovice :29 (0-minute turn); 2 |
| 462 | 462 | rt 13 to / from Všešímy | rt 16; slots unchanged; 1 |

Totals unchanged: 70 Simutrans lines, 128 buses.

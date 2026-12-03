# Kolínsko on the 13 Dec 2026 timetable: method check (3 Dec 2026)

Service day Tue 15 Dec 2026 (PID GTFS of 3 Dec). Compared with the published design run on Mon 2 Nov 2026
(`scratchpad/pidreg-before/oblasti/kolinsko`). Run: `run_oblast.py kolinsko` clean; Step 4: 79 timed legs, 79 ok; no slot
without a real trip; coverage: nothing uncovered except the three Veltruby stops (coverage exceptions, 705) and Louňovice,
I.hráz (okres Praha-východ, other sheets, as before).

## What changed in Kolín on 13 Dec (settled from `stops.txt` of both feeds, stop ids and coordinates)
- **Renames only** (same stop id root and coordinates, new `_261213` id): Tesco → V Kasárnách; Sendražice, II → Sendražice,
  Na Kopečku; zimní stadion → Zimní stadion; Družstevní dům → Legerova; místní dráha → místní nádraží; Soja → nádraží Zálabí;
  15 kop → Na Patnácti kopách; plicní → Nemocnice-Plicní; samoobsluha → Samoobsluha; u Kauflandu → U Kauflandu; ul.Míru →
  Ulice Míru; u vrby → U Vrby; Silo (second stand of Říční) → Říční.
- **Real route change:** the regional lines 487, 675, 681, 706, 821, 822, 824 now run in Kolín via divadlo and poliklinika
  instead of u Červených (u Červených still exists and MHD 5, 6, 7, 9 still use it; Legerova is Družstevní dům renamed). The
  náměstí Republiky notice (675, 679, 822, 16 Nov 2026 – 15 Nov 2028) only moves a stand; the run via divadlo is followed as it
  runs (the town lines ran it by 10 Nov, the regional lines by 8 Dec).
- So the "DEAD" MHD lines were renames plus minute moves; every MHD line keeps its number and its Simutrans line(s).
- Works on the service day (`vyluky.json`): Štíhlice, Doubravčická (491, 660) to 15 Dec: the stop moves 150 m and 660 skips it
  towards Doubravčice; no effect on the design (660 Doubravčice serves Štíhlice). Klášterní Skalice – Miškovice (460, 662, 822)
  to 31 Dec: in both feeds, nothing changes. XS2 Kolín – Velký Osek ended 11 Dec: the Velký Osek, nádraží coverage exception is
  removed (no line of this sheet serves the stop now).

## Group A

**MHD Kolín 1** (owner check added) (was DEAD: Sendražice, II renamed). Core: Za Jízdárnou, nemocnice, nádraží, Sendražice, Na Kopečku.
Whole day: every 30 to 12:43, every 20 at nemocnice and nádraží 13:03–16:43, every 30 after. New on 13 Dec: from 14:00 to
16:40 one trip an hour does not reach Sendražice (Zibohlavy 14:38, 15:38 → nádraží; nádraží 14:33, 15:33, 16:33 → Za
Jízdárnou; Sendražice 13:58, 14:58 → Zibohlavy); Sendražice gets :38 / :58 only. Kept every 20, read at the knots (east at
nemocnice :05 with `core_to` nádraží, west at nádraží :13 with `core_to` nemocnice), anchor 15:00 as on 2 Nov.
Step 4 (14:30–16:30): east 6 slots / 5 departures, 5 of 6 within 3 (16:23 empty); west 6 / 5, 5 of 6 (15:58 empty).
At the automatic 16:00 window the east row fails (16:23, 17:03, 17:23 empty: the change to every 30), so by the 369 rule it is
on owner_checks with every 30 (3 buses, −1). Branch audit SLOT-BRANCH (the :58 slot stands for the 14:58 Sendražice →
Zibohlavy) and path audit (same trip): explained on the card; Zibohlavy is on 706 hourly. 4 buses (as 2 Nov).

**MHD Kolín 2** (TYPED): Štítary :16 → :17 (13:17–16:37), Šťáralka :15 unchanged. Need back to 3 (the bus leaves Štítary 1 min
after arriving; with :16 the builder gave 4). Anchor 14:50 (automatic). Step 4: 6/6 and 6/6 exact. EACH WAY at Štítary: the
evening every 30 (17:02, 17:32, 18:02 / 17:41, 18:11) and the nádraží – Štítary short trips; stops all on the line, on the card.

**MHD Kolín 3** (DEAD: zimní stadion renamed). Same two lines every 60 (direct :35, via Atletický stadion :05 with the
0-minute turn at Zimní stadion). New: 14:05 and 15:05 run direct and 14:35 via Atletický stadion (off, on the card); from
16:05 hourly at :05 via Atletický stadion. Step 4 at 16:00: 2/2 on all four legs.

**MHD Kolín 4** (DEAD: Tesco renamed V Kasárnách). V Kasárnách :47, Retailpark Ovčáry :30 → :31. Step 4 2/2 both. Off: Retailpark
13:38 and 14:35. 2 buses. Covers PZKO - Thermo King again (706's new flag gone).

**MHD Kolín 5** (DEAD: the far end moved one stop on, from Říční / Silo to Vinice; Silo became the second stand of Říční). Polepy 13:44, 15:04, 16:44 → 16:34; Vinice 14:23, 15:43, 17:37 (Silo
repositioning and its `lay: 0` dropped, `stops_via` Spel kept). Every 480, all six afternoon trips exact. 1 bus.

**MHD Kolín 6** (DEAD: Tesco renamed; PZKO CEVA no longer on a through trip). Afternoon: V Kasárnách 13:17 → PZKO-TOYOTA 13:43 →
PZKO CEVA 13:46; PZKO CEVA 14:40 → PZKO-TOYOTA 14:45 → V Kasárnách 15:13. Four timed legs every 480 on these real trips (two
0-minute turns at PZKO-TOYOTA), so PZKO CEVA (only this line) is on slots that are real trips. Off: PZKO CEVA 14:10 →
nádraží, morning and evening trips. Anchor 13:40 (automatic), all four slots exact. 1 bus.

**MHD Kolín 7** (TYPED stops, new "no slot in the window"): U Vodárny 13:00 → 12:59 (4:59, 12:59, 20:59), PZKO-TOYOTA 14:10.
New trip PZKO-TOYOTA 18:20 → U Vodárny: off, on the card. The window flag is the shift line's: the why names 12:59 and 14:10.

**MHD Kolín 9** (DEAD: new timetable). Whole day afternoon: U Vodárny 13:45, 15:15 (→ Veltruby), Štítary 16:41 (→ Spálenka),
U Vodárny 17:45, 18:35 (→ Spálenka); back Spálenka 13:12, Veltruby 14:21 (Spálenka 14:32), 15:51 (16:02), Spálenka 17:22,
18:22, 19:22. One bus every 80–90 min until 17:51, a second from 17:45. The Veltruby turn is now 5 min (15:46 → 15:51), and
going to Veltruby would miss the 17:22 from Spálenka, so the line now ends at Spálenka. Tried at the automatic 16:00 window:
every 60 (:45 / :22) fails (15:45 and 16:22 empty), every 90 fails (17:32 vs 17:22); every 80 passes exact: Štítary :41 (read
at U Vodárny :45, 16:41 exact), Spálenka 16:02 and 17:22 exact. 1 bus (was every 60, 2 buses). Off: the 13:45 / 15:15
Veltruby rounds, the evening second bus, nádraží 14:18 → Štítary. EACH WAY at u Červených: these off trips, at no repeating
minute (east :45, :15, :45, :35; west :12, :18, :21, :22): not a branch. Veltruby, Na Návsi, Školní and Hradištko I are
coverage exceptions naming 705 (Nymbursko sheet; 705's 15 Dec trips pass Na Návsi 14:13, 15:07, 16:27, 17:28, 18:27 …).
**Dependency:** 705 is being redesigned on the Nymbursko sheet now; if its modelled line stops passing Veltruby, these three
stops need MHD Kolín 9 Veltruby (the 13:45 / 15:15 rounds, every 480, +1 bus).

**660** (TYPED stops, flags): in Kostelec nad Černými lesy now na Skalce – Trativody – u křížku – náměstí (as 381 / 387), and
Kostelec departs :57 (14:57–17:57) instead of :02. Český Brod :00 unchanged. Step 4 2/2 both; the SLOT WITHOUT A REAL TRIP and
EMPTY flags were the old :02. Passing at Tuchoraz now ONE WAY (12:55, 14:15, 15:10 from Český Brod; 13:47 back): listed.
660 Doubravčice unchanged (15:20, untimed back). 2 + 1 buses.

**706** (TYPED stops, Thermo King uncovered): trips the same within a minute; the Thermo King flag cleared with MHD 4. Card:
"Kolín (via divadlo and poliklinika)", the 15:03 slot trip now 100 min. Step 4 unchanged (Žiželice :03, Uhlířské Janovice :12).

**822** (TYPED stops, flags): Kolín 16:19 → 16:24 (Kolín :19 to 15:19, then :24); in Kolín via divadlo / poliklinika (works);
Přistoupim now on the Český Brod end. Kolín slot :19 → :24, anchor 15:30 → 16:00 by hand: the automatic 14:10 window has one
Český Brod departure (the reason the 2 Nov design set its anchor by hand); at 16:00 both ends run hourly. Step 4 at 16:00:
Kolín 2/2, Český Brod 2/2 exact. Off: Kolín 13:19, 14:19, 15:19 (5 min early), Kouřim 14:56, Klášterní Skalice 13:54.
Passing EACH WAY at Plaňany, Blinka gone. 4 + 1 buses.

## Lines the update list put in B or C whose minutes moved (treated as A)
The update list compared typed values; on hand-set `at` rows those stay the same when the real trips move 1–3 min, and Step 4
still passes within 3 min, so no flag appears. Per-leg exact hits against the 2 Nov run showed: 487 (Kolín :33 → :35, Vlašim
:55 → :53), 534 (Kolín :06 → :07), 535 (Hlavečník :09 → :12), 537 (Kolín 13:55 → 13:58; Jestřabí Lhota turns now 1 min, `lay: 0`
dropped), 675 (Pečky :14 → :17, Cerhenice 17:30 → 17:32), 681 Petrovice (Losiny 14:06 / 15:56 → 14:08 / 15:58), and the group C
lines 435 (Říčany :00 → :03) and 889 Chotutice (20:12 / 20:39 → 20:15 / 20:42). Each slot moved to the real minute, structure
and need unchanged, card minutes updated. **This affects every oblast** (kutnohorsko had 801, 802, 481, 746, 784 too).

## Group B (card text)
- 460: note updated: Třebovle 15:25 → Bečváry now 16:48 (83 min).
- 487: retimed (above); note names the Kolín route via divadlo and poliklinika; listed trips 14:35, 15:15, 18:58.
- 491: text still true (Doubravčice, bytovky is a new stop on the path; Štíhlice works end 15 Dec).
- 534, 535, 537, 675: retimed (above).
- 681: note: Kolín via divadlo and poliklinika; Petrovice II 12:38; Petrovice retimed.
- 698: note updated: Poříčany :05 to Semice from 13:05 (was 15:05); off 12:05 and 14:05.
- 702, 707: text still true (místní nádraží is a rename).
- 821: note: Kolín via divadlo and poliklinika. 824: the same; listed morning trip now Bečváry 7:01.
- MHD Kolín 8: note and why use Na Patnácti kopách and Nemocnice-Plicní.

## Sheet texts
`notes`: feed and service day; 0-minute turns now five lines (537 turns in 1 min now), MHD 3 at Zimní stadion and MHD 6 at PZKO-TOYOTA (MHD 9 no longer turns at
Veltruby); 491 / 660 chain test (660 arrives :25, 491 leaves :30, 8 of 18; the 3-instead-of-4 circuit still holds); MHD 4 →
MHD 6 4 of 4; other chain figures re-read (535 → 534 :05 → :07, 487 at Vlašim, 661 → 826; 435 ↔ 686 dropped, under 30 %); the Haló sentence no longer lists Trativody and u křížku (660, 381, 387 serve them). `coverage_exceptions`:
Velký Osek removed, the three Veltruby stops added. `sheet_good_to_know` / `sheet_options`: still true.

## Table (every, typed slots, need): 2 Nov → 15 Dec
| Simutrans line | old | new |
|---|---|---|
| MHD Kolín 1 | 20, 2 / 16, 4 | 20, 2 / 17, 4 |
| MHD Kolín 2 | 20, 15 / 14, 3 | 20, 16 / 14, 3 |
| MHD Kolín 3 / 3 Atletický stadion | 60, 34 / 4, 1; 60, 4 / 34, 1 | same (stop renamed) |
| MHD Kolín 4 | 60, 46 / 29, 2 | 60, 46 / 30, 2 |
| MHD Kolín 5 | 480, 283 363 463 / 36 322 402, 1 | 480, 283 363 453 / 36 322 402, 1 |
| MHD Kolín 6 | 480, 256 / 289, 1 | 480, 256 / 282 / 339 / 344, 1 |
| MHD Kolín 7 | 480, 239 / 309, 1 | 480, 238 / 309, 1 |
| MHD Kolín 9 | 60, 45 / 19, 2 | 80, 60 / 21, 1 |
| 660 | 60, 59 / 1, 2 | 60, 59 / 56, 2 |
| 822 | 60, 18 / 29, 4 | 60, 23 / 29, 4 |
| 435 | 60, 36 / 59, 3 | 60, 36 / 2, 3 |
| 487 | 120, 32 / 114, 3 | 120, 34 / 112, 3 |
| 534 | 120, 5 / 12, 2 | 120, 6 / 12, 2 |
| 535 | 120, 74 / 68, 2 | 120, 74 / 71, 2 |
| 537 | 80, 54 / 10, 1 | 80, 57 / 10, 1 |
| 675 / 675 Cerhenice | 120, 2 / 73, 1; 480, 422 / 29, 1 | 120, 2 / 76, 1; 480, 422 / 31, 1 |
| 681 Petrovice | 480, 279 389 / 305 415, 1 | 480, 279 389 / 307 417, 1 |
| 889 Chotutice | 480, 191 / 218, 1 | 480, 194 / 221, 1 |

Totals: 39 Simutrans lines, need 71 → 70 (MHD Kolín 9 2 → 1).

## Open questions
- MHD Kolín 1 every 20 at 15:00 vs every 30 (owner check, −1 bus).
- Veltruby's three stops rely on 705 (Nymbursko): check after its redesign (`--final`).
- Classification gap: B/C lines with hand-set rows whose real minutes moved within 3 min are not caught by the update list;
  run a per-leg exact-hit comparison on every oblast.

## Review of 3 Dec applied (`review-2026-12-03.md`)
- FIX rows applied: 491 note (not pooled with 660, own buses 8546 and 8575); 660 note (own buses 1582, 1597); 660 Doubravčice
  why (bus 1595 from and back to 652); 675 and 822 notes (works clause dropped: the notice runs to 15 Nov 2028 and only moves a
  stand); MHD Kolín 5 note (ends at Vinice, one stop past Říční); 661 note rewritten for 15 Dec (Český Brod :00 15:00–18:00,
  19:00 to Bříství, off 12:25 and 13:55) and its hand anchor 15:00 dropped (at 16:00 both rows exact, values and 2 buses
  unchanged); `notes`: 491 + 660 settled by the live map, 889 Chotutice added as the sixth 0-minute turn; `sheet_options`: the
  491 + 660 circuit removed.
- MHD Kolín 7 anchor: the review asked for 13:30 (the 2 Nov hour). With 13:30 the window is 13:00–15:00 and the slot is now
  12:59, so "no slot in the window" stayed; set to 13:20 (window 12:50–14:50, both slots 12:59 and 14:10 in it), flag gone.
- ASK rows, sized with the builder on a temporary copy (then restored):
  - MHD Kolín 1, the real 14:38–16:40 structure: two lines (every 60, Za Jízdárnou :03 / :23, Sendražice :38 / :58; plus
    MHD Kolín 1 nádraží every 60, Za Jízdárnou :43 / nádraží :33) need 3 + 2 = 5 buses, not the review's hand count of 4; one
    circuit of three rounds (six entries) needs 4, not 3. Neither passes Step 4 cleanly (the short trips and the through
    trips share Za Jízdárnou, so each row also counts the other's departures). Both are on the owner check next to every 30.
    Design unchanged (every 20, 4 buses).
  - MHD Kolín 9: every 90 through to Veltruby, Na Návsi (Štítary read at U Vodárny :45, knot_rt 4; Veltruby 15:51, read at
    Spálenka 16:02) needs 1 bus and is exact on 13:45, 15:15, 16:45 / 14:21, 15:51 (east 3 of 6 exact over the day against 2;
    west 2 of 5 for both), but fails Step 4 at 16:00 (Veltruby 17:21 has no trip; the real 17:22 starts at Spálenka).
    Every 80 to Spálenka passes. Per the instruction (keep the design that passes Step 4), **every 80 is kept**; every 90 is
    the owner check's option, and the three Veltruby coverage exceptions (705, Nymbursko) stay.
- Not applied: none. The MHD Kolín 6 remark (two timed entries instead of four) is a remark, not a FIX row: left as four,
  each on its real trip.
- Totals unchanged: 39 Simutrans lines, need 70.

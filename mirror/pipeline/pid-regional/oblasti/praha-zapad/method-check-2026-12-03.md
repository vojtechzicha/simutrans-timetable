# PID Praha-západ: method check for the 13 Dec 2026 timetable (3 Dec 2026)

Service day Tue 15 Dec 2026 (PID GTFS of 3 Dec), against the published design of Mon 2 Nov 2026. Lines from
`update-2026-12-13.md`: group A (11), group B (3), group C (36, not touched), group D (X438, CYK1: gone, nothing to do).
Readings compared trip by trip with the 2 Nov `trips.json` (stop sequence and minutes), then Step 4 per leg with
`audit/step4.py` in the builder's own window (anchor −30 … +90). `run_oblast.py praha-zapad` runs clean.

Feed renames seen here (tags only, the trips are the same): `Roztoky, nádraží [PZ]` → `Roztoky, nádraží` (the Rakovník
Roztoky stop is gone from the feed, so no tag is needed), `Chrášťany` → `Chrášťany [PZ]`, `Vysoký Újezd` → `Vysoký Újezd [BE]`.

## Group A

### 340 (DEAD) — restored, unchanged
- Cause: only the rename `Roztoky, nádraží [PZ]` → `Roztoky, nádraží`. All 127 trips of 15 Dec are identical to 2 Nov (stops
  and minutes); the 18 Dejvická → Roztoky, nádraží trips still run on as the 359 round (path 2 of the reading).
- Design restored from `_dead_2026_12_13` with the new stop name in core, `core_to`, `knot` and legs; `_dead_2026_12_13` removed.
  The split 340 + 340 Masarykova stays. Step 4: as on 2 Nov (340's way out FEWER is the outstation row: :23 / :53 off the
  pattern, explained on the card). Roztoky, Levý Hradec and u rybníčku covered again.

### 359 — stop name only
- Trips identical to 2 Nov; core point renamed to `Roztoky, nádraží`. Values unchanged (Suchdol :55, Maxmiliánka :00, 2 buses).
  The EACH WAY flag at rozcestí Žalov is the 2 Nov one (the round is carried by 340 Masarykova).

### 309
- 13 Dec: the route runs via Choteč (Roblín, Kuchařík – Choteč – Třebotov), 5 min longer (52 / 51 min). Zličín leaves :18 at
  odd hours (13:18, 15:18, 17:18, 19:19; was :22), Radotín :13 at even hours as before.
- Every 120, Zličín 15:18, Radotín 16:13. Step 4: window 15:30–17:30, Zličín 17:18 = 17:18, Radotín 16:13 = 16:13; exact 4 + 6
  over the day. One bus (3 min at Radotín, 14 at Zličín); the 2 Nov draft's :22 gave 2 buses.
- Off the pattern: Zličín 8:48, 12:18; Radotín 5:43, 7:13; Kosoř 4:26, Tachlovice 22:37.

### 444 — values unchanged, anchor 16:00 set by hand
- 13 Dec: the main pattern is the same (Kamenice :29 → Davle; Davle :26 / :27 → Jílové / Kamenice). The Jílové → Kamenice short
  trips moved (13:55, 14:37, 16:34 → 14:02, 14:36, 16:18), which made 14:00–16:00 the busiest window (10 trips) and moved the
  builder's anchor to 14:30; in that window Davle has 14:21 (the 14:20 Davle, u pomníku → Jílové trip), 15:27, 15:57, so the
  :27 row had an empty 14:27.
- Anchor set to 16:00 by the 282 rule: the extra trips of 14:00–16:00 are Jílové – Kamenice shuttles over stops on the line;
  the line's own pattern runs in 15:30–17:30, where it was modelled on 2 Nov. Step 4 there: Kamenice 16:29, 17:29 = real;
  Davle 16:27, 17:27 = real (15:57 off), 2 / 3 real. Not a hidden approximation: the :27 row has no empty slot in the 16:00
  window, and no :27 alternative exists in the 14:30 window (14:21 and 15:27 are 66 min apart).
- EACH WAY at Kamenice, u Dvora: the 2 Nov flag, minutes updated in the note.

### 446
- 13 Dec: the shuttle minutes moved: kaple :10 / :55–:56, Kytín :00–:01 / :45–:47 (was :12 / :52, :04 / :44).
- Step 4 (window 15:30–17:30, anchor 16:00 kept for the school extras of 14:00–15:00): kaple candidates :10/:55 (11 exact,
  17 within 1) and :10/:56 (11 exact, 18 within 1) → :10 / :56. Kytín: first ranked on whole-day hits (:01/:47 9, :01/:45 7);
  corrected by the review of 3 Dec: the afternoon wins, and in 13:00–19:00 :45 is exact 3 times (15:45, 16:45, 17:45) against
  once for :47 (window 3 of 4 on the real minute against 1 of 4) → **:01 / :45**. All 4 window slots filled both ways.
- One bus with the real 0-minute turn at Kytín (16:56 → 17:01 → 17:01): `lay: 0` on the Kytín leg; 6 min at kaple before the
  :56, 30 at Kytín after the :10.
- Off the pattern: kaple 14:25, 14:40; Kytín 14:16, 14:31 (school extras); the Dobříš trips 13:48, 14:50, 18:03 (listed).

### 447
- 13 Dec: náměstí → Chouzavá 14:11 (was 14:03), Chouzavá 14:29 (was 14:20), both 15–16 min. The OPS Magdaléna round
  14:46 / 14:52 is unchanged.
- One circuit every 120 on the 14:11–15:00 round: 14:11 → Chouzavá, 14:29 back (arrives 14:45), 14:46 → OPS Magdaléna,
  14:52 back. Turns: 3 min at Chouzavá (lay 0 dropped), 1 min at náměstí (`lay: 1`), 0 at OPS Magdaléna (`lay: 0`). 1 bus.
  Step 4 (window 14:10–16:10): every leg 1 slot = real (15:11 / 15:29 off). The SLOT WITHOUT A REAL TRIP flags are gone.
- EACH WAY at železniční stanice: the 2 Nov flag (shuttles 13:16, 18:30 listed; 16:46 / 16:51 stands as the repeat).

### 448
- 13 Dec: Mníšek → Lety moved to :06 / :08 (12:06, 13:06, 14:06, 15:08) with 31–36 min; Lety 12:58, 13:58, 15:02, 15:44.
  The Mníšek → Řitka short trips (13:14, 14:14, 15:15) moved here from 748.
- Window 13:50–15:50 (anchor 14:20). Out: every 60 :06 passes (exact 3), every 120 14:06 / 15:08 passes (exact 4) → every
  120. Back: {13:58, 15:02} exact 2; {13:58, 15:44} exact 4, worst 46; {15:02, 15:44} exact 4, worst 38; every 60 :58 / :02
  fail, :00 passes with 0 exact → {15:02, 15:44}. 2 buses, as before.
- Off the pattern: Mníšek 16:38 (to Dobřichovice), 17:38; Lety 12:58, 13:58, 18:24; Dobřichovice, pošta 17:08. ONE WAY flag at
  Řitka, Bučina = the Řitka short trips (listed, buses go on as 318 / 449).

### 449 (restructured)
- 13 Dec: the route round the Bojov loop is reversed and the trips run on past it. Mníšek – Čisovice – u školy (new) – Bojov,
  Višňovka (new) – Bojov – Bojov, železniční stanice – Líšnice, Spálený Mlýn, then Klínec and either Jíloviště (by Klínec,
  u hřiště) or Líšnice – Řitka; three trips a day end at Spálený Mlýn. The old Bojov terminus and the Mníšek – Řitka –
  Bojov path are gone. Afternoon: Mníšek 14:11 (Klínec), 14:35 (Řitka), 15:35, 16:38 (Jíloviště), 17:35 (Spálený Mlýn),
  18:45 (Řitka); back Řitka 13:25, Klínec 14:37, Jíloviště 15:18, Řitka 16:25, Spálený Mlýn 18:11.
- Only 449 serves Čisovice, u školy, Višňovka, Bojov, Bojov železniční stanice and Spálený Mlýn; Klínec, Líšnice, Řitka and
  Jíloviště are on 318. One Simutrans line Mníšek – Spálený Mlýn (the last own stop, a real turning point), every trip read
  where it passes. Hand anchor 15:00 removed (natural anchor 16:00, window 15:30–17:30).
- Step 4: out every 60 :35 passes (exact 3), every 120 {15:35, 16:38} passes (exact 3, same within 1/3 and worst) → the
  window's own two trips; {14:11, 15:35} fails. Back at Spálený Mlýn: every 60 :40 fails (15:40 empty, real 15:30);
  every 120 {15:30, 16:40} passes, exact 4; {14:41, 15:30} exact 3; {13:40, 15:30} fails → {15:30, 16:40}. A one-slot
  every 120 (1 bus) also passes but has fewer exact hits and half the real rate, so not chosen. 2 buses (was 1 every 90).
- Coverage: Líšnice, Spálený Mlýn and Čisovice, Bojov, železniční stanice (UNCOVERED on the draft run) are covered again.
- EACH WAY at Klínec (4 each way): Klínec is past the line's end and on 318; said on the card. Off the pattern: Mníšek 14:11,
  18:45; Spálený Mlýn 13:40, 18:11.

### 632
- 13 Dec: the route turns off to Nesvačily (Všeradice, zámek – Nesvačily – Všeradice, zámek): Řevnice :05 hourly, 46 min
  (was 37); Hostomice :16 hourly 13:16–16:16, 42 min (was :24, 33 min), and the last at 17:25 by the direct road (33 min).
- First design: every 120 with Hostomice 16:16 / 17:25 (3 buses), because hourly :16 has an empty 17:16 in the builder's
  window 15:30–17:30. Changed after the review of 3 Dec, which I agree with: the two-slot row was exact only on the two trips of
  the window it was fitted to (13:00–19:00: 3 of 6 slots on a trip against 4 for hourly :16; its "4 exact" counted the morning
  9:25), and its third bus was an artefact: the 17:25 slot ran the 42-min Nesvačily path, reached Řevnice 18:07 and missed the
  18:05, while the real 17:25 arrives 17:58.
- Now every 60, Řevnice :05, Hostomice :16, anchor 15:30 (as 338, whose last trip is also off its minute): window 15:00–17:00,
  Řevnice 15:05 / 16:05 and Hostomice 15:16 / 16:16, all exact; 9 and 4 exact over the day. Builder: 2 buses (7 min at Řevnice,
  25 at Hostomice). 17:25 off the pattern.
- **Owner check (turned round):** hourly :16, 2 buses (17:25 9 min after the 17:16 slot), against every 120 with 16:16 / 17:25
  exact, 3 buses. Kept because the natural 16:00 window shows the empty 17:16 (the 369 lesson).

### 688 (restructured)
- 13 Dec: the two paths no longer alternate. Mníšek :15 / :45 13:45–16:45: via Nová Ves pod Pleší, nemocnice 14:15, 15:15,
  15:45, 16:45 (29 min), direct 13:45, 14:45, 16:15 (25 min). Nový Knín 14:30 (direct), 14:55 (hospital), 15:26 (direct, was
  15:30), 15:55 (hospital), then 16:40, 17:00, 17:25. The 2 Nov circuit (out hospital :45 / back direct :30 / out direct :15 /
  back hospital :55) failed Step 4 on three legs.
- Step 4 (window 14:30–16:30). Per path no hourly pattern passes (each path has 2 trips 30 or 60 min apart in the window, on
  alternating minutes). Both paths together: out every 30 :15/:45 = 4/4 exact; back every 30 :23/:53, :25/:55, :26/:56 all
  fail (3/4: the window ends 16:30 and the next real trip is 16:40); every 120 {14:30, 14:55, 15:26, 15:55} passes, 4/4, exact 4.
  → one Simutrans line every 120 with four slots each way (out = every 30 :15 / :45), every slot via the hospital, the only
  stop the direct trips skip (`stops_via`, rt 29 / 30 set by hand to the hospital path; the direct trips are 4 min faster).
  3 buses, as before; 2 timed entries instead of 4.
- EACH WAY at Nový Knín, Starý Knín: the 2 Nov flag (the Dobříš trips, listed; stops on 361).

### 748
- 13 Dec: the Řitka short trips left 748 (now 448's). Mníšek 12:40, 13:37, 14:37, 16:07; Bratřínov 12:23, 14:08, 16:40, 19:38
  (13:51 is gone). Window 15:30–17:30 (anchor 16:00) holds the 16:07 / 16:40 round.
- Every 120, Mníšek 16:07, Bratřínov 16:40: window 1 / 1 each way, exact. 1 bus (20 min at Bratřínov). The 13:37 / 14:08
  round fails in this window. Off the pattern: Mníšek 12:40, 13:37, 14:37; Bratřínov 12:23, 14:08, 19:38. SLOT WITHOUT A REAL
  TRIP gone.

## Group B (311 and 313 treated as A: their typed values were wrong for 15 Dec)
- **311** — treated as group A: Řevnice leaves :11 (13:11–19:11), not :12, so the back row is now :11 (exact 7, within 1 11;
  the :12 row had 0 exact). Running times 78 / 80 (Mořina 44 / 44); new stop Mořina, Trněný Újezd, rozcestí Kozolupy (on the
  path, no change to the legs). Note and both `why` updated (8 min at Řevnice, 20 at Mořina). Needs 3 + 2 unchanged.
- **313** — treated as group A: running times 4 min shorter (Radotín → Černošice 51 / 41, was 55 / 45) and the afternoon
  Černošice trip leaves 15:01, passing Choteč 15:21 (was 14:57). `rt` 55 → 51, back `rt` 43 → 39, `knot_rt` 24 → 20 (that trip's
  own): the Černošice value moves :55 → :59 (real 15:01, Choteč :19 kept for the four exact Choteč trips). Step 4 passes both
  ways. Note: Roblín 18:33 → 18:37. 2 buses.
- **341** — text still true (only the Prague stop Cukrovar Modřany left the path; minutes and running times identical).

## Summary (changed Simutrans lines; every, slots, need)
| Line | Old | New |
|---|---|---|
| 309 | 120, Zličín 15:22 / Radotín 16:13, 1 | 120, Zličín 15:18 / Radotín 16:13, 1 |
| 311 | 60, :45 / :12, 3 | 60, :45 / :11, 3 |
| 313 | 60, :43 / Černošice :55, 2 | 60, :43 / Černošice :59, 2 |
| 340, 340 Masarykova | (dead on the draft run) | as 2 Nov: 60, 4+4 slots, 4; 60, 2+2, 2 |
| 446 | 60, :12 :52 / :04 :44, 1 | 60, :10 :56 / :01 :45, 1 |
| 447 | 120, 14:03 / 14:20 / 14:46 / 14:52, 1 | 120, 14:11 / 14:29 / 14:46 / 14:52, 1 |
| 448 | 120, 13:04 14:04 / 13:46 14:56, 2 | 120, 14:06 15:08 / 15:02 15:44, 2 |
| 449 | 90, Mníšek 15:35 → Bojov / Bojov 16:10, 1 | 120, Mníšek 15:35 16:38 → Spálený Mlýn / 15:30 16:40, 2 |
| 632 | 60, :05 / :24, 2 | 60, :05 / :16 (anchor 15:30), 2 |
| 688 | 60, circuit of 4 legs × 1 slot, 3 | 120, 2 legs × 4 slots, 3 |
| 748 | 120, 13:37 / 13:51, 1 | 120, 16:07 / 16:40, 1 |
| 320 (group C) | 120, Smíchov 15:10 15:40 16:10 / Stříbrná Lhota 16:06 16:36 17:06, 3 | 120, same / 16:07 16:37 17:07, 3 |
| 338 (group C) | 60, Smíchov :58 / Pikovice :29, 3 | 60, :55 / :29, 3 |

444 and 359: values unchanged (444's anchor, 359's stop name). Totals: 47 Simutrans lines, need 90 → 91 (449 +1).
Group C lines touched: 320 and 338 (real minutes moved, see below). Coverage: no uncovered stop of the okres; the stops of other okresy listed by the run are Příbramsko's
(Dobříš, Voznice, Starý Knín, Mokrovraty, Stará Huť; checked in the `--final` pass), as on 2 Nov.

## Group C legs whose real minutes moved (coordinator's drift check, `drift.py`)
Two group C legs kept their typed values while the 15 Dec minutes moved, losing every exact hit in the window; fixed like 311:
- **320** Stříbrná Lhota → Smíchovské nádraží: real 14:07, 15:07, 16:07, 16:37, 17:07 (was :06 / 16:36), running time 40
  (was 41). Slots 16:06 / 16:36 / 17:06 → 16:07 / 16:37 / 17:07: window 3 / 3 exact, 6 exact over the day (was 0). Out slots
  unchanged. Card: :07, 17 min at Stříbrná Lhota, 40 min. 3 buses.
- **338** Smíchovské nádraží → Pikovice: real 14:55, 15:55, 16:55, 17:55 (was :58). Slot :58 → :55: window 2 / 2 exact, 4 over the
  day (was 0). Back :29 unchanged. Card: :55, 45 min at Pikovice, 36 at Smíchovské nádraží. 3 buses.
`drift.py praha-zapad` lists nothing after the change. Need unchanged by these two.

## Open questions
- 632: hourly :16 (2 buses, 17:25 off) or every 120 with 17:25 exact (3 buses) — on owner_checks.
- 449's real trips continue to Klínec / Jíloviště / Řitka; the line stops at Spálený Mlýn because 318 serves the rest. If the
  owner prefers the line to run on to Klínec, read at Klínec the back window holds only 16:36 (15:26 falls before 15:30), so
  a one-slot every 120 (1 bus) would be the pattern there.

## Review of 3 Dec applied
`review-2026-12-03.md` (16 PASS, 3 FIX). Applied: 632 (every 60, :05 / :16, anchor 15:30, 2 buses, owner check turned round;
a builder run confirms 2 buses), 446 (Kytín :47 → :45), 320 (note: first trips 4:54–7:59). Need 92 → 91. Not applied: the
optional 448 `rt` 28 (the builder's 30 changes neither a typed value nor the need; the why already says 28–30), and 336's stale
evening text (group C, not a FIX row: from 13 Dec the evening trips run on to Jeneč, Lidická; left for the coordinator). 340's
Dejvická entry printed unfolded is a renderer fix, nothing in `lines.json`.

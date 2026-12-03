# Příbramsko: method check for the 13 Dec 2026 timetable (3 Dec 2026)

Service day Tue 15 Dec 2026 (PID GTFS of 3 Dec), against the published design of Mon 2 Nov 2026. Lines from
`update-2026-12-13.md`: group A 317, 360, 392, 438, 450, 478, 501, 556; group B 420, 454, 500, 511, 559, 754; group C untouched.
Every leg below was read in `data/derived/reading/<L>.txt` (15 Dec) next to the 2 Nov reading; Step 4 = window slots against
real departures (`audit-step4.md`), plus the over-day exact hits. Final run: `run_oblast.py pribramsko` clean, Step 4 178 ok,
0 EMPTY, 3 FEWER (360 Prague → Sedlčany, the outstation row, and 393 / 395, all three as on 2 Nov), no SLOT WITHOUT A REAL TRIP,
no uncovered stop of the okres beyond the four listed exceptions.

## Group A

### 317 Smíchovské nádraží – Mníšek pod Brdy – Dobříš
- 13 Dec: Prague departures unchanged (:00 / :30), running time 55 → 52 min. Dobříš :03 / :33 → **:07 / :37** (14:07–17:37 every 30;
  11:40, 12:40, 13:39, 18:40, 19:40 hourly around it).
- Simutrans line 317 unchanged in structure; Dobříš slot :03 → :07.
- Step 4 (15:30–17:30): Smíchovské nádraží 4 slots / 4 departures, all exact; Dobříš 4 / 4, all exact (was 0 exact, 4 empty).
- Need 5 (as on 2 Nov). The buses reach Smíchovské nádraží on the minute the next 317 leaves, so the game bus waits 30 min; the
  pidreg run with the stale :03 had shown 4, an artefact. The 517 → 317 connection at Dobříš (5 min on 2 Nov) is now 9 min: the
  sentence is gone from the card and the sheet notes.

### 360 Smíchovské nádraží – Sedlčany (outstation)
- 13 Dec: Prague still :45 hourly + :15 in the afternoon. Sedlčany 14:20, 15:20, **16:20** (was 16:15), 17:15, 18:15; running time 87 → 85.
- The 2 Nov row (Sedlčany :15 every 60) has an empty window slot (16:15, nearest 16:20). Hourly options: :20 or :15 fail Step 4 in
  15:30–17:30 (16:20 and 17:15 are 55 min apart); :17 passes with 0 exact. **Every 120 with two slots each way** passes exactly:
  Sedlčany 16:20 (even hours :20) and 17:15 (odd hours :15), 3 exact over the day; Prague 14:45 / 15:45 (= :45 hourly).
- Step 4: Prague → Sedlčany 2 slots / 4 departures (FEWER: the outstation row at the inbound rate, as on 2 Nov); Sedlčany → Prague
  2 / 2, exact. Need 3 (as on 2 Nov) with a 1-minute turn at Smíchovské nádraží (the 16:20 arrives 17:44, takes the 17:45): the
  builder lowers the 3-minute wait to the slots' own gap (never under 1); said in the line's why. Hourly :17 (passes, 0 exact) also
  needs 3, so no cheaper option.
- Off: Prague :15 (14:15–18:15, buses going home / coming back, counts at Davle 11 out, 6 back as on 2 Nov); Sedlčany 13:35, 15:20, 18:15.
- Plates check: "360 3 of 5 → came back" (the 2 Nov buses on the :15) is the same verdict as on 2 Nov: peak extras, said on the card.
- EACH WAY at Slapy, Na Polesí: the :15 trips and Sedlčany 13:35 / 15:20 / 18:15, all on the card.

### 392 Smíchovské nádraží – Dobříš – Příbram
- 13 Dec: Příbram departures 14:46, 15:46, 16:46, 17:46 → **14:45, 15:50, 16:45, 17:45**; arrivals at Příbram still :46. The 0-minute
  turn at Příbram is gone (the :46 arrival cannot take the :45), so `lay: 0` and its card sentence are removed. Žírovy 15:16 → 15:15.
- Same treatment as 360: hourly :45 fails Step 4 in 14:30–16:30 (15:50 is 5 min off); every 120 with two slots each way passes
  exactly (Příbram 14:45, 15:50; Prague 14:25, 15:25). Hourly :47 passes Step 4 with 0 exact and needs 3 buses (run and checked,
  a 1-minute turn at Příbram): owner check added with that option.
- Step 4: Prague → Příbram 2 / 2 exact; Příbram → Prague 2 / 2 exact. Need **3 → 4** (the turn at Příbram).
- 392 Dobříš: minutes unchanged (15:45 / 16:45, 15:46 / 16:58), 2 / 3 and 2 / 2 in the window, as on 2 Nov. 392 Žírovy: 15:15 / 15:44, exact.
- EACH WAY at Dobříš, náměstí (4 each way): the Dobříš short trips 14:05, 15:05, 18:05 out and 14:46, 18:10, 18:50 back (no repeating
  minute), the Příbram local 13:37 and the Příbram 17:45 (5 min off the 17:50 slot): all named on the card.

### 438 Milevsko – Kovářov, Chrást
- 13 Dec: the afternoon circuit moved 5 min after 13:25: ZVVZ 14:50, Chrást 15:55, Milevsko 17:10 (were 14:45, 15:50, 17:05).
- Circuit every 288 kept; three slots +5. All four slots exact again (the three SLOT WITHOUT A REAL TRIP flags are gone). Need 1.

### 450 Dobříš – Sedlčany – Milevsko (Počepice works)
- Works notice "Počepice" 9 Nov 2026 – 18 Jan 2027 (pid.cz, read 3 Dec): all 450 trips via Nechvalice and Rovina; Počepice and
  Počepice, Oukřtalov closed; Počepice, hřiště moved. The 15 Dec feed runs the Skoupý trips (and 18:15 to Milevsko) that way
  (+Počepice, hřiště, Rovina, Veselíčko, Nechvalice, Křemenice, Libčice), but **still runs the Obděnice trips out (15:15) and the
  Milevsko trips 13:35, 15:25, 17:20 through Počepice and Oukřtalov**, which the notice says are closed. Modelled as the feed runs
  it (two months of works: as run); the card names the works. A feed inconsistency to know of, not a design choice.
- 13 Dec / works effect on minutes: Skoupý trips 32 → 37 min (Sedlčany 14:50 arrives Petrovice 15:27); Obděnice return 14:00 → 13:55
  (48 min, via Radešice and Rovina); Dobříš – Milevsko 88 → 91 min.
- Changes: hand `rt` 32 → 37 on the 14:50 leg; Obděnice return slot 14:00 → 13:55 with `rt` 48 (its own trip; the leg median was 40);
  `anchor` 14:25 (window 13:55–15:55). The automatic anchor moved to 16:00 only because 14:00 became 13:55: 13:55–15:55 holds 6 trips,
  as many as the busiest 14:50–16:50, and the 16:00 window holds almost none of this sparse line (the 2 Nov design used 14:00–16:00).
- Step 4 (13:55–15:55): every timed leg 1 slot / 1 departure, exact (450, 450 Obděnice, 450 Milevsko's Dobříš leg). The Kuní legs
  (549 trip) still 15:30 / 15:35 exact; the 450 bus reaches Petrovice at 15:27, 3 min before. Needs 1 / 1 / 1 as on 2 Nov.
- Off: Skoupý 13:15, 17:30 out, 12:35 back; Milevsko 13:35; the Obděnice shuttle 15:40.

### 478 Příbram – Mirovice – Písek
- 13 Dec: the afternoon through trip Příbram 12:15 → **12:05** (Písek 13:44). Slot moved; Písek 15:15 unchanged. Need 1.

### 501 MHD Příbram Šachetní – Dubno – Bytíz
- 13 Dec: 15:05 and 15:25 swapped destinations: Šachetní 15:05 → Bytíz (back 15:35), 15:25 → Dubno; Dubno 15:30 → 16:05; the Polní
  short 15:55 → 16:05 (arrives 16:25, back 16:27 as before). Read at Nová Hospoda Polní.
- 501: every 120, three slots each way, window 14:30–16:30: Šachetní 14:35, 15:25, 16:05; Dubno 15:00, 16:05 and Polní 16:27 (typed at
  Dubno 16:25). Step 4: 3 / 3 each way, all exact; 9 exact over the day outward (the audit's own best). 501 Bytíz: 15:05 / 15:35, 1 / 1 exact.
- Need **2 → 3**: the 16:05 short runs on to Dubno in the game (16:27) after the 16:25 has left. Owner check added with the cheaper
  option (two slots each way, 16:05 / 16:27 off, passes Step 4, 2 buses).
- Off: Šachetní 13:05, 13:35, 16:45, 17:05 (short), 18:40; Dubno 13:35, 14:00, 14:30, 17:10, 18:45, Polní 17:32; Bytíz 14:05 / 14:37,
  17:45 / 18:12. EACH WAY at Šachetní: these trips, all on the card; plates (2 Nov) show them as the line's own buses coming back.

### 556 Sedlčany – Heřmaničky – Sedlec-Prčice
- 13 Dec: the afternoon trips out of Sedlčany (13:10, 15:10, 17:10) take a new shorter road (35 min, was 44) past Sedlec-Prčice,
  rozcestí Mrákotice and u Milotů and skip Mrákotice, Chotětice, Divišovice, Divišovická and Kosova Hora, Vysoká; Sedlec-Prčice
  returns 13:55, 15:55 → **13:45, 15:45** (18:10 unchanged), on the full road (48 min).
- 556 every 120 kept: Sedlčany 15:10, Sedlec-Prčice 15:45 with `lay: 0` (arrives 15:45, leaves 15:45, the same bus all afternoon in the
  timetable; 1 bus). The game line goes out by the short road (builder stops of the 13:10 / 15:10 / 17:10) and back by the full one, so the
  stops only 556 serves (Mrákotice, Chotětice, Divišovice, Divišovická, Vysoká, the Heřmaničky villages) stay covered.
- Step 4: 1 / 1 each way exact; 3 and 2 exact over the day. Off: Sedlec-Prčice 18:10.

## Group B (card text only)
- 420: note updated: route now names Pechova Lhota (the Hrejkovice works ended 4 Dec; 15 Dec is the regular route), and Pechova Lhota
  joins Hrejkovice among the stops only 420 serves. Minutes unchanged.
- 454: note updated: the Střezimíř trips are 13:05 (from Střezimíř, železniční zastávka) / 13:15. New stops in Sedlec-Prčice, Střezimíř and
  Červený Újezd on the same road and running time; the rest still true.
- 500: text still true (Milín, ZOD → Milín, pivovar is a rename: same platforms in the feed).
- 511: text still true (same rename).
- 559: note and why updated: the trips now run past Počepice, Rovina, Veselíčko and Nechvalice, Křemenice (not through Počepice);
  43 → 36 min; arrival at Sedlec-Prčice 15:51. Probably the same Počepice works, but the notice names only 450, so the card states
  only what runs.
- 754: text still true (new stops in Křečovice and Neveklov on the same running time; the Sestrouň notice runs to Jan 2027 and was already
  in the 2 Nov design).

## Sheet fields
- `notes`: timetable line now "PID GTFS of 3 Dec 2026, service day Tue 15 Dec 2026"; the 517 → 317 timed connection removed (9 min now).
- `sheet_intro`, `sheet_good_to_know` (450 bus runs the 549 Kuní trip: still exact), `sheet_options`, `unmodelled` (513: 18:15 and the
  Vrchotice shuttles unchanged; 565 unchanged), `coverage_exceptions`: still true.
- Group C touched (values): the update list compares typed values, which are hand-set, so it cannot see a real minute that moved
  1–3 min. A scan of every timed leg (exact hits and window slots, 2 Nov against 15 Dec) found these plain shifts, each moved to the
  15 Dec minute with its card text, nothing else changed, needs unchanged:
  - 314: Nová Ves pod Pleší :07 → :08 (14:08–17:08).
  - 319: u Šibence back 16:13 / 17:13 → 16:14 / 17:14.
  - 393 / 395: every Drkolnov departure towards Prague is 1 min later: 393 :12 / :36 → :13 / :37, 395 :00 / :24 / :48 → :01 / :25 / :49.
  - 451: Milevsko 12:50 → 12:47, Klučenice 13:43 → 13:40.
  - 496: Sádlov 14:17 → 14:15.
  Not changed: 502 (its window gaps are the same as on 2 Nov), 495 Pňovice (a morning trip lost its exact hit, afternoon slots exact).

## Table (every, real slots, need)
| Simutrans line | 2 Nov | 15 Dec |
|---|---|---|
| 317 | 30, Smíchovské nádraží :00/:30, Dobříš :03/:33, 5 | 30, :00/:30, Dobříš :07/:37, 5 |
| 360 | 60, Smíchovské nádraží :45, Sedlčany :15, 3 | 120, 14:45 15:45, Sedlčany 16:20 17:15, 3 |
| 392 | 60, Smíchovské nádraží :25, Příbram :46, 3 | 120, 14:25 15:25, Příbram 14:45 15:50, 4 |
| 392 Žírovy | 480, 15:16 / 15:44, 1 | 480, 15:15 / 15:44, 1 |
| 438 | 288, 13:25 / 14:45 / 15:50 / 17:05, 1 | 288, 13:25 / 14:50 / 15:55 / 17:10, 1 |
| 450 Obděnice | 120, 15:15 / 14:00, 1 | 120, 15:15 / 13:55, 1 |
| 478 | 480, 12:15 / 15:15, 1 | 480, 12:05 / 15:15, 1 |
| 501 | 120, 14:35 15:05 15:55 / 15:00 15:30 16:25, 2 | 120, 14:35 15:25 16:05 / 15:00 16:05 16:25, 3 |
| 501 Bytíz | 480, 15:25 / 16:02, 1 | 480, 15:05 / 15:35, 1 |
| 556 | 120, 15:10 / 15:55, 1 | 120, 15:10 / 15:45, 1 |
| 314 (C) | 60, :50 / Nová Ves :07, 3 | 60, :50 / :08, 3 |
| 319 (C) | 120, u Šibence back 16:13 17:13, 3 | 120, 16:14 17:14, 3 |
| 393 (C) | 60, :00 :15 / Drkolnov :12 :36, 6 | 60, :00 :15 / :13 :37, 6 |
| 395 (C) | 60, :15 :35 :55 / Drkolnov :00 :24 :48, 9 | 60, same / :01 :25 :49, 9 |
| 451 (C) | 288, 12:50 / 13:43 / 15:10 / 16:05, 1 | 288, 12:47 / 13:40 / 15:10 / 16:05, 1 |
| 496 (C) | 480, 13:00 / 14:17, 1 | 480, 13:00 / 14:15, 1 |

Unchanged values with new text or running times: 450, 450 Milevsko (rt only), 392 Dobříš. Totals: 81 Simutrans lines (81), need 129 → 131.

## Open questions
- 501 three slots (3 buses) or two (2 buses): owner check.
- 392 every 120 exact (4 buses) or hourly :47 approximate (3 buses): owner check.
- 450: the 15 Dec feed keeps some trips through the closed Počepice stops; if a later feed reroutes them, 450 Obděnice and
  450 Milevsko take the Rovina road (no change in slots expected; recheck the running times).

## Review of 3 Dec applied (`review-2026-12-03.md`)
All FIX rows applied; rerun clean (Step 4 178 ok, 0 EMPTY, the same 3 FEWER; no SLOT WITHOUT A REAL TRIP; coverage unchanged).
- 501: two slots each way, Šachetní 14:35 / 15:25, back at Nová Hospoda Polní 15:02 / 16:07 (Dubno 15:00 / 16:05): need 3 → **1**.
  The Polní short pair (16:05 / 16:27; 17:05 / 17:32) is listed, its stops all on 501. My owner check had the cheaper option wrong
  (2 buses; it is 1). Check reversed: the default is the two-slot row; the option is three slots, 3 buses (+2).
- 360 note: "4:00–7:10 seven trips"; Sedlčany :20 until 16:20 and :15 from 17:15, so the game runs 15:15 and 18:20. No owner check
  for the 1-minute turn at Smíchovské nádraží (coordinator: short turns are settled by the 14–17 Dec poll); it stays in the why.
- Text: 319 (Příbram trips 6:21–9:39, 14:04, 15:07, 16:01), 393 (61 / 74 min, 4:28–7:50), 395 (Březové Hory 12:38–15:34, every 20 until
  13:01), 451 (35 / 35 / 53 / 47 min; Pechova Lhota and Kovářov, škola no longer "only here", 420 serves them), 496 (35 min),
  559 (the works sentence, as on 450), 392 Dobříš (37 min), 407 (Písek 15:02, 18:02), 428 (Strakonice 14:28).
- 525 (group C, touched): works sentence for Nový Knín, Kozohorská (to 20 Dec, short works): Pod Sady is temporary, from 21 Dec the
  regular stops. Values unchanged.
- Kept: the 392 owner check (an approximate hourly pattern against exact every 120; the review calls it a real choice with the right
  cost). Its option involves a 1-minute turn, but the choice is the pattern, not the turn. The optional 16:00-window option was not added.
- 317: no change (5 buses until the poll), as the review decides.
- Table changes: 501 now 120, 14:35 15:25 / 15:00 16:05, **1** (was 2 on 2 Nov). Totals: need 129 → 129.

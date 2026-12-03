# Mělnicko: method check for the 13 Dec 2026 timetable (3 Dec 2026)

Service day Tue 15 Dec 2026 (PID GTFS of 3 Dec), against the published design of Mon 2 Nov 2026. Lines from
`update-2026-12-13.md`: group A 370, 377 (DEAD), 400, 476 (DEAD), 695, 697 (NEW), 747; group B 349, 410, 466, 663; group C
untouched except 480 and 470 (below). Every leg was read in `data/derived/reading/<L>.txt` and `trips.json` (15 Dec) next to the
2 Nov reading. Final run: `run_oblast.py melnicko` clean; Step 4 97 ok, 1 EMPTY (369, the owner check of 2 Nov), 1 FEWER
(370 Postřižín, the outstation row, as on 2 Nov); no SLOT WITHOUT A REAL TRIP; no uncovered stop of the okres or outside the
kraj without a reason; `_dead_2026_12_13` removed; audit-path 0 flags; plates CHECK none.

Works ended since 2 Nov (15 Dec is the regular state): Kozomín and Odolena Voda, Závod (370, 663, to 12 Dec), Střížkov (349,
400, 410, to 12 Dec). No works run on these lines on 15 Dec.

## Group A

### 377 Letňany – Kostelec nad Labem (DEAD → restored)
- Not a redesign, but a moved stop: the Kostelec stop node U1242 had two stands, "Martinská" (377's terminus) and "nám." (476's);
  the 13 Dec feed has one stand "nám." about 400 m from both old ones, between them (coordinates in stops.txt). Same path otherwise,
  Letňany times unchanged, Kostelec departures 1 min earlier (:25 / :40 / :55, were :26 / :41 / :56), running time back 34 → 35.
  The 377 and 476 cards say Kostelec now has one stop, shared with 480.
- Restored the 2 Nov design with `Kostelec nad Labem, náměstí` and Kostelec slots −1: 377 (via Sluhy) 15:40, 16:25, 16:55;
  377 Brázdim 15:55, 16:40, 17:25. Letňany slots unchanged (15:46, 16:46, 17:25 and 15:34, 16:34, 16:58).
- Step 4 (15:30–17:30): Letňany 3 slots / 4 departures each (inbound rate, 16:22 and 15:58 off as before), Kostelec 3 / 3 exact,
  both lines. Needs 3 + 3 as on 2 Nov. Off: Kostelec 12:13, 12:43, 13:10, 14:59, 19:24. ONE WAY at Veleň, Mírovice as on 2 Nov.

### 476 Mělník – Kostelec nad Labem (DEAD → redesigned)
- 13 Dec: the line is cut back. It no longer runs Kostelec – Nedomice – Brandýs; it runs Mělník – Kly – Tuhaň – Všetaty – Tišice –
  Kostelec, náměstí (Mělník 12:29, 13:24, 17:15; Kostelec 14:42, 16:42, 18:32) plus Kostelec – Kly, Záboří shuttles (Kostelec 13:42,
  15:42; Záboří 14:38, 16:08). Kostelec leaves :42 hourly, alternating Záboří (odd hours) and Mělník (even hours). Read at Kostelec
  and at Záboří (every trip passes Záboří).
- Step 8: every stop of the Záboří shuttles (Záboří, Větrušice, Tuhaň, Červená Píska, Kafilerie, Přívory, Všetaty, Tišice,
  U Starého Labe) is on the Mělník – Kostelec path, 2 each way, no repeating minute: listed, not a line.
- 476: every 120, Mělník 13:24, Kostelec 14:42 (via Tuhaň and Větrušice, `stops_via` Tuhaň), the real round of one bus
  (13:24 → 14:10, 14:42 → 15:24). `anchor` 13:30 (window 13:00–15:00): one trip of each kind and 4 departures, as many as any
  two hours; the 16:00 window holds only the 16:42 and Mělník's 17:15. Step 4: 1 / 1 each way exact; over the day Kostelec 14:42
  and 16:42 exact. Need 2: the 15:24 slot (repeat of 13:24) stands for no real trip and the bus back at 15:24 cannot take it.
  Owner check: every 240 on the same minutes, 1 bus, 16:42 off. Off: Mělník 12:29, 17:15; Kostelec 18:32.
- EACH WAY at Všetaty (3): the Záboří shuttles and 17:15 / 18:32, all on the card.

### 480 Kostelec – Nedomice – Všetaty (group C, touched: forced by 476)
- 476 no longer serves Nedomice, křížek / škola and Ovčáry; on 15 Dec they are served by 480 (Kostelec :45 → Všetaty 13:45–16:45,
  18:00; Všetaty 13:29, 14:29 → Kostelec) and once by 747's 14:05 to Konětopy. The 2 Nov "unmodelled" reason (Nedomice – Všetaty
  shuttles of the 476 buses, the 13:41 loop) is no longer true. Designed instead.
- 480: every 60, Všetaty :29, Kostelec :45 with `lay: 0` (the 0-minute chain test: 2 of 5 arrivals at Kostelec followed by a 480
  departure, 13:45 → 13:45, 14:45 → 14:45). Window 13:10–15:10 (automatic). Step 4: 2 / 2 each way exact; Kostelec :45 also exact
  at 15:45 and 16:45. 1 bus. Off: Kostelec 18:00; listed: the Kostelec – Neratovice trips 13:10 / 13:46.
- Step 5b across 476 / 480 / 747 (timetable only; the BUS tags in the readings are 2 Nov plates on 15 Dec trips, not evidence):
  at Všetaty 480 brings 5 (13:59–18:14) and takes 2, 747 brings 3 (13:52, 15:53, 17:53) and takes 5 (14:10, 15:15–18:15); 480
  arrivals :59 are followed by 747 :15 departures 14:59–18:14; at Kostelec 476 arrives 15:10 / 16:40 before 480 leaves 15:45 / 16:45.
  A Kostelec – Všetaty – Mělník rotation is possible, but no chain test or live map of 15 Dec shows it and 476 at Kostelec is itself
  balanced (4 in, 4 out). Kept as separate lines; named in the sheet notes for the December poll (14–17 Dec).

### 747 Mělník – Byšice – Všetaty
- 13 Dec: Všetaty :10 → **:15** (15:15–18:15; 14:10 unchanged); Mělník 12:55 → 13:05 (Mělník :05 now 13:05–19:05).
- The automatic window 13:20–15:20 holds the 13:23 Byšice start, the 13:30 Křenek trip and the 14:10, so neither :10 nor :15
  passes there. `anchor` 16:00 by hand (window 15:30–17:30, where the line's own hourly pattern runs; the method's "model hour set
  by hand" rule). Knot Byšice :23 → :28.
- Step 4: Mělník 2 / 2 exact (16:05 Hostín short read at Hostín, 17:05); Všetaty 2 / 2 exact. Need 2 as on 2 Nov. Off: Všetaty 14:10,
  Byšice 13:23.
- Coverage flags of the first run (Nedomice, Ovčáry) are covered by 480.

### 400 Letňany – Česká Lípa – Nový Bor / Varnsdorf / Rumburk
- 15 Dec: Nový Bor – Varnsdorf via Svor, Jiřetín pod Jedlovou, Lesné and Dolní Podluží (2 Nov: Kamenický Šenov – Chřibská – Jiřetín,
  náměstí; whether 2 Nov was a diversion is not sourced, so the card states only what runs), Letňany → Varnsdorf 167 → 155 min. Varnsdorf back :28 → **:45** (12:45, 14:45, 16:45, 17:45). Rumburk 13:13 → **13:30**.
  Nový Bor back 12:25, 13:55, 16:25 (13:25 gone).
- 400: unchanged (Letňany 15:30, Nový Bor 16:25), exact. 400 Varnsdorf: back slot 16:28 → 16:45, 5 exact over the day. 400 Rumburk:
  13:30, untimed return (Rumburk, Bytex 01, Krásnolipská, Varnsdorf, Studánka only on 400). Needs 3 / 4 / 1 as on 2 Nov.
- Česká Lípa 13:00–19:00: 7 towards Prague, 10 away (2 Nov: 6 / 10): outstation rule unchanged. The Nový Bor EACH WAY flag of the
  first run is gone (now ONE WAY at Česká Lípa: the extra departures out of Prague). Listed: Nový Bor – Varnsdorf locals 15:05, 15:45.

### 695 Mělník – Kokořín – Mšeno
- 13 Dec: the 13:13 Mšeno, železniční stanice → Mělník is gone; nothing comes back to Mělník after 8:33. Mšeno – Kokořín loop
  14:53 / 15:20 unchanged.
- Kept every 480 for the Kokořínský Důl stops, Vojtěchov, Štampach, Kroužek and Harasov (only 695; the Romanov stops are now also on
  697, and the note says so no more). Back slot 13:15 → **6:35** (the real
  morning trip, Mšeno → Mělník, Fibichova; repeats 14:35, 22:35): one bus still does 16:15 out and 22:35 back within the 480 period
  (an 8:33 slot would need 2). No empty return needed. Step 4: 16:15 out exact; the 6:35 has no window slot (named in the why).
- Read with 697 / 668 / 696 at Mšeno: no 0–5 min chain (697 arrives 16:52, 695 16:59, different directions); no real chain to use.

### 697 Mšeno – Dubá (NEW)
- No PID line served Blatce, Ždírec, Nedamov or Mšeno, Olešno on 2 Nov (grep of every oblast's 2 Nov readings): a new line, it
  replaces no PID line. Four trips each way; afternoon one bus: Mšeno, škola 13:15 → Dubá 13:53, 14:15 → Mšeno 14:54, 15:19 → 15:57,
  16:15 → 16:52.
- 697: every 120, Mšeno 15:20 (read at Mšeno, which all four pass; the trips start one stop earlier at Mšeno, škola), Dubá :15.
  `anchor` 15:00 (window 14:30–16:30): the 16:00 window would put the slot 17:20 after the last trip. Step 4: 1 / 1 each way exact;
  Dubá 14:15 and 16:15 exact. 1 bus. Off: Mšeno 13:16 (4 min). Covers all 14 stops the first run flagged.

### 370 Kobylisy – Odolena Voda – Kralupy
- 13 Dec (works at Kozomín and Odolena Voda, Závod ended): the trips via Chvatěruby now serve Kozomín village; most minutes moved
  1–2 min. Out (window 14:10–16:10, automatic): Kobylisy 14:20, 14:57, 15:20, 15:57, all via Veltrusy (the :57 skip the Odolena Voda
  centre, 42 min). Back: 14:16, 14:56, 15:26, 15:56 via Chvatěruby, 15:32 via Veltrusy (15:16 gone; 15:26 and 15:32 new).
- Hourly :16 / :56 now fails Step 4 (15:16 empty); hourly :26 / :56 fails too (14:16). **Every 120 with four slots each way**
  (out 14:20, 14:57, 15:20, 15:57; back 14:16, 14:56, 15:26, 15:56) is exact: 4 / 4 out, 4 slots / 5 departures back (15:32 via
  Veltrusy off), 7 exact over the day each way. The structure (one circuit, out via Veltrusy, back via Chvatěruby) is kept: in the
  model hours every trip out runs via Veltrusy and every trip back but one via Chvatěruby. Need 4 as on 2 Nov.
- After 16:00 the trips back run via Veltrusy :25 and Chvatěruby :56 (the card says so); the model hour is the line's busiest.
- 370 Postřižín (outstation row, inbound rate): out 14:13, 14:35, 15:15 → 14:14, 14:37, 15:14 (15:28 same); back knot 16:05 → 16:07.
  4 slots / 8 departures (FEWER, as on 2 Nov), back 4 / 4 exact. Need 3.
- EACH WAY at Zdiby, u Celnice 8 → 6: the off-circuit trips, listed on the card.

## Group B
- 349: text still true (Praha, Sídliště Ďáblice → Třebenická is inside Prague, the Střížkov works ended).
- 410: note and why updated, and one value: the Mimoň, Žitavská slot 14:27 → **14:26** (the real trip now leaves 14:26; treated as
  group A for that minute). Running times 125 → 120 and 133 → 129; Jablonné 59 → 54; the real return to Jablonné is 7:15 from Doksy,
  autobusové nádraží. Ralsko stops renamed on the same road.
- 466: note and why updated, and the hand running time of the way back 81 → **95**: from Spomyšl the 13:45 / 15:45 buses (on as 464)
  and the 12:45 / 14:45 now run via Vraňany and Lužec nad Vltavou (36 min, was 22 direct); the builder's stop list already takes that
  road. Typed values unchanged, need 4 unchanged. The 16:45 and 17:55 run direct.
- 663: why updated (Úžice pair now via Kozomín both ways, 19 / 18 min); note adds Kozomín to the 370 stops list.

## Group C touched
- 480: designed (above).
- 470 (unmodelled): reason kept, Kralupy 15:20 → 15:25 in it.
- 1–3 min drifts the update list cannot see (typed values are hand-set): a scan of every timed leg, 2 Nov against 15 Dec, found plain
  shifts, each moved to the 15 Dec minute with its card text, needs unchanged:
  - 348 Obříství: Obříství :57 → :58. 348 Libiš: Libiš 16:32 / 17:17 → 16:33 / 17:18. 348: U Vojtěcha 15:36, 15:51, 16:21, 16:51 → +1.
  - 368: Ládví :33 → :34.
  - 857 Minice: text only (the 13:42 from Minice no longer runs; 15:42 and 17:42 do).
  Not changed: 351 (15:34 was 3 min off on 2 Nov too), 369 Štětí (19:57 → 19:58, evening), 368 back and 369 back (window gaps as on 2 Nov).

## Sheet fields
- `notes`: service day; Kostelec nad Labem, náměstí as a hub; Mšeno hub adds 697; the 476 → 480 chain at Nedomice removed (no longer
  exists); the 482 / 476 chain counts removed (476 no longer runs there; not re-verifiable here); 475 → 747 now 6 of 15; the possible
  Kostelec – Všetaty – Mělník rotation added for the December poll.
- `coverage_exceptions`: the "480's 13:41 loop" references rewritten for 480's 13:10 / 13:46 Kostelec – Neratovice trips; Libiš stops
  only on two 473 trips; new exception Neratovice, Lobkovice, hřbitov (480's two Neratovice trips; 482 every 30 on the Praha-východ sheet).
- `owner_checks`: the roadside-stop check's 480 part rewritten (13:46; a 480 Neratovice line every 480 on 13:10 / 13:46, 1 bus); new
  476 check (every 240, −1 bus).
- `sheet_intro`, `sheet_good_to_know`, `sheet_options`: still true.

## Table (every, real slots, need)
| Simutrans line | 2 Nov | 15 Dec |
|---|---|---|
| 370 | 60, Kobylisy :20 :58, Kralupy :16 :56, 4 | 120, 14:20 14:57 15:20 15:57 / 14:16 14:56 15:26 15:56, 4 |
| 370 Postřižín | 120, 14:13 14:35 15:15 15:28 / knot 14:30 14:50 15:10 16:05, 3 | 120, 14:14 14:37 15:14 15:28 / 14:30 14:50 15:10 16:07, 3 |
| 377 | 120, 15:46 16:46 17:25 / Martinská 15:41 16:26 16:56, 3 | 120, same / náměstí 15:40 16:25 16:55, 3 |
| 377 Brázdim | 120, 15:34 16:34 16:58 / 15:56 16:41 17:26, 3 | 120, same / 15:55 16:40 17:25, 3 |
| 400 Varnsdorf | 120, 16:10 / 16:28, 4 | 120, 16:10 / 16:45, 4 |
| 400 Rumburk | 480, 13:13 / untimed, 1 | 480, 13:30 / untimed, 1 |
| 410 | 480, 17:00 / 14:27, 1 | 480, 17:00 / 14:26, 1 |
| 476 | 60, Mělník :27 / Kostelec :32 (to Nedomice), 2 | 120, Mělník 13:24 / Kostelec 14:42, 2 |
| 480 | not modelled | 60, Všetaty :29 / Kostelec :45, 1 |
| 695 | 480, 16:15 / 13:15, 1 | 480, 16:15 / 6:35, 1 |
| 697 | — | 120, Mšeno 15:20 / Dubá 16:15, 1 |
| 747 | 60, :05 / Všetaty :10, 2 | 60, :05 / :15, 2 |
| 348 Obříství (C) | 60, :36 / :57, 3 | 60, :36 / :58, 3 |
| 348 Libiš (C) | 120, 16:06 17:06 / 16:32 17:17, 3 | 120, same / 16:33 17:18, 3 |
| 348 (C) | 120, :21 :51 / 15:36 15:51 16:21 16:51, 4 | 120, same / 15:37 15:52 16:22 16:52, 4 |
| 368 (C) | 60, :15 :33 :55 / :12 :32 :52, 4 | 60, :15 :34 :55 / same, 4 |

466: typed values unchanged, running time 81 → 95, need 4. Totals: 47 → 49 Simutrans lines (+480, +697), need 115 → 117.

## Open questions
- 476 every 120 (2 buses) or every 240 (1 bus): owner check.
- 476 / 480 / 747 rotation at Kostelec and Všetaty: wait for the 14–17 Dec live map.
- 697 has no live-map buses yet (no 2 Nov trips): its bus comes from the December poll or is designed.

## Review of 3 Dec applied (`review-2026-12-03.md`)
FIX rows applied; rerun clean (Step 4 97 ok, 1 EMPTY = 369 as on 2 Nov, 1 FEWER = 370 Postřižín; no SLOT WITHOUT A REAL TRIP;
coverage unchanged).
- 697: every 240, Mšeno 13:16 and 15:20, Dubá 14:15 and 16:15, all four exact, 1 bus. Note: "not in the 2 Nov timetable" (the save
  has 100697; the feed runs it from 3 Dec), "Off: Mšeno 13:16" dropped. **Not applied: "no anchor".** Without it the builder's
  16:00 window (15:30–17:30) holds the Mšeno slot 17:16, the repeat of 13:16, where nothing runs: the run gave 697 Step 4 EMPTY
  (IRREGULAR) on the Mšeno leg (`audit-step4.md`, 17:16(-)). The review's "passes Step 4 in any window" is not so for the window
  that ends after the last trip. Kept `anchor` 15:00 (window 14:30–16:30: Mšeno 15:20, Dubá 16:15, both exact); typed values are
  the same either way.
- 370 Postřižín: Kobylisy 14:14, 14:37, 15:14, 15:37 (was 15:28): :14 and :37 hourly, 7 exact over the day, 3 buses. The 370 why no
  longer names Klecany, D8 Park on the way out or u kapličky on the way back (the slot trips do not call there; D8 Park is on the way
  back). The every 120 → every 60 fold of both Kobylisy rows is the coordinator's renderer fix; the slots are :20 / :57 and :14 / :37.
- 476: why "2 buses (one waits two hours in Mělník: the 15:24 slot has no real trip)"; note: náměstí "the one stop that replaces the
  Martinská and náměstí stands", no "from 13 Dec". Owner check gains the third option (476 every 240 + 476 Kly, Záboří every 120,
  same 2 buses, 5 of 9 trips exact).
- "From 13 Dec" removed from 480 and 695 too (the feed runs those trips from 3 Dec).
- 348 ×3 whys: 33 / 35, 38 / 39, 45 / 44 min, waits 37 / 54. 368: 27 min; the Tůmovka turns are 1–3 min (card and sheet notes).
- 377 note reworded (one stop replacing the two stands).
- 400 Varnsdorf: need 4 includes one bus standing 120 min at Varnsdorf (the game bus arrives 18:45 on the minute of its 16:45 slot
  repeat); right, as the review says, no `lay: 0` for a 155-minute trip.
- Table changes: 697 now 240, Mšeno 13:16 15:20 / Dubá 14:15 16:15, 1; 370 Postřižín Kobylisy 14:14 14:37 15:14 15:37, 3.
  Totals unchanged: 49 Simutrans lines, need 117.

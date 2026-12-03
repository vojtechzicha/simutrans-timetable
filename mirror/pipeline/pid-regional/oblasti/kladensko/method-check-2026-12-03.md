# Kladensko: method check for the 13 Dec 2026 timetable (service day Tue 15 Dec 2026)

Designer session, 3 Dec 2026. Brief: `pid-regional/DESIGN_BRIEF_2026-12.md`; line list: `update-2026-12-13.md`.
Read against `data/derived/reading/<L>.txt` (15 Dec), the 2 Nov state in the scratchpad copy, `vyluky.json` of 3 Dec
and the GTFS zips of 1 Nov and 3 Dec. `run_oblast.py kladensko` (no `--final`) runs clean: `_dead_2026_12_13` is gone,
47 lines designed (X399 included) + 589 unmodelled (+ 955 filled in automatically), Step 4 137 timed legs, 136 ok, 1 FEWER (300 Kladno,
the outstation row, below), coverage: 3 stops of the okres uncovered, all three explained (the existing owner check).
Window = anchor − 30 … + 90 min. "exact / within 3 / day" = trips on the slot minute over the whole day.

## What changed on 13 Dec (causes)
- **Sítenský most works in Kladno** (pid.cz notice "Kladno; Sítenský most", from 16 Nov, until further notice; expected
  into 2028, so long works, modelled as run). Kladno, Sítná moved; 616, 624 and 630 no longer serve it; 399 is cut back
  to Sítná and the express **X399** (licence 103399, from 3 Dec in the feed) runs Kladno, autobusové nádraží – Rozdělov –
  motorway – Nádraží Veleslavín; 624 runs by Divadlo, Školská and Na Slovance. This is why 300, 399, 616 and 624 died.
- **Kladno, autobusové nádraží works ended 13 Dec** (notice 10 Jun – 13 Dec): the station stop is back in place, so
  running times to and from it changed by 1–3 min (307, 650, 630 and others).
- **X624** (licence 222624) is new in the 3 Dec feed from 13 Dec (calendar 13–16 Dec, the end of the feed). No notice in
  `vyluky.json` names it. It is the old 624 Kladno, gymnasium – Dřetovice shorts (same minutes: gymnasium :05 instead of
  :09, Dřetovice :40), by the old way through Sítná and U Hvězdy. Modelled as run (its own card, key 222624).
- **Jeneč, nádraží (306)**: closed 21 Sep 2026 – 31 Dec 2028 (level crossing); long, already in the 2 Nov design, unchanged.

## Group A

### 300 (DEAD → redesigned)
Core: Nádraží Veleslavín, Kladno, u kostela, Kladno, Energie, Libušín, náměstí, Smečno. Anchor 16:00 (by the rule: the
14:30 – 16:30 window has 17 trips, 15:30 – 17:30 16).
Old → new: the Kladno shorts turned at Rozdělov (back 16:20, 17:00); they now run Nádraží Veleslavín :15 / :45 →
Kladno, Energie (14:15 – 18:45) and back from Energie only 13:46, 15:21, 16:16, 18:06. Smečno trips back at :17 (was :20).
- **300** every 60, Nádraží Veleslavín :00 / Smečno :17. Step 4: out 16:00 17:00 = real, back 16:17 17:17 = real; day
  exact 9/16 and 6/18. Out via Libušín, Důl Max (stops_via, as the 13:30 and 18:00 run) as before.
- **300 Kladno** every 120, Nádraží Veleslavín 15:15 / Energie 16:16, 1 bus (was 2 slots each way, 3 buses).
  Outstation: read at Kladno, u kostela with every trip that passes it (Smečno, Libušín and Energie trips), 13:00 – 19:00
  18 out, 15 back (from `trips.json`). Inbound at Energie in the window: one trip (16:16). Back slot exact; out slot 17:15
  exact; the out leg shows Step 4 **FEWER** (1 slot against 15:45 16:15 16:45 17:15): this is the outstation row the
  method allows ("its outbound row then has fewer slots than real departures"), said on the card. Plates (2 Nov map):
  15:45 and 18:45 buses go on as 324, 17:45 and 18:15 end their day, 14:15 and 15:15 come back as the 15:21 and 16:16.
  Tried: two slots each way (14:15 / 15:15 out, 15:21 / 16:16 back) is exact only in a hand window 14:30 – 16:30; in the
  line's own 16:00 window its 17:21 back slot is empty (approximate) — not taken.
- Off the pattern: out 13:30 (Smečno), 14:15, 15:45, 16:15, 16:45, 17:45, 18:15, 18:45 (Energie); back Energie 13:46,
  15:21, 18:06; Smečno 12:57, 13:57, 14:47. Listed: Libušín shorts (out :30 hourly, back 14:42, 15:47, 16:55: no repeating
  minute), Hřebeč shorts (one way), Nádraží Veleslavín – Kladno, gymnasium 14:45 (on as 616).
- Passing audit: EACH WAY at Nádraží Veleslavín (10 each way); it was EACH WAY on 3 Nov too (9); explained by the
  outstation reading on the card.
- Coverage: Kladno, Energie and Vašíčkova (only 300) are on 300 Kladno; Libušín and Svinařov stops on 300.

### 399 (DEAD → redesigned)
Old: every 15 Nádraží Veleslavín – Kladno, Energie via náměstí Svobody (7 buses). New: Nádraží Veleslavín – Meta –
Okrsek 4 – Růžové pole – Americká – Kladno, Sítná, every 30 at :20 / :50, Sítná :25 / :55 (13:20 – 18:25), 5-min turn.
**399** every 30: window 15:50 16:20 16:50 17:20 / 15:55 16:25 16:55 17:25, all real; day exact 13/24 and 12/27, within 3
21 and 22. 3 buses. Listed: the trips to Kladno, autobusové nádraží by náměstí Svobody (12:21, 13:11 back; 18:20, 19:50
out) and the morning ones. The rest of the old 399 is X399 (own card, below).

### 616 (DEAD → redesigned)
Starts at Kladno, autobusové nádraží (no longer Sítná). Kladno :14 (12:14 – 16:14; 15:24 from Kladno, gymnasium), Slaný
:15 (12:40, 13:15, 14:15, 15:15, then nothing back). **616** every 60, anchor **13:30** (window 13:00 – 15:00): out 13:14
14:14, back 13:15 14:15, all exact; 2 buses (as before). The old anchor 14:00 (window 13:30 – 15:30) would show the 15:14
slot with only the 15:24 from Kladno, gymnasium (4 min from the station, read there 6 min off): one slot of two empty.
The automatic busiest window is a tie of 13:00 – 15:00 and 14:00 – 16:00 (4 trips each); 13:00 – 15:00 is where the line
runs its own hourly pattern both ways, and the 15:24 is a 300 bus going on (listed off the pattern). Uncovered Kladno,
Kübeck and Průmyslová are back on 616.

### 624 (DEAD) and X624 (NEW)
- **624** every 60, Družec :17 / Dřetovice :10, unchanged minutes, now via Divadlo, Školská and Na Slovance (51 min each
  way, was 49). Window 15:17 16:17 / 15:10 16:10 all real. 2 buses.
- **X624** (key 222624) every 60, Kladno, gymnasium :05 / Dřetovice :40, anchor 15:00: window 15:05 16:05 / 14:40 15:40
  all real; day exact 5/10 and 2/8. 2 buses (the old 624 Kladno had a 1-min turn at gymnasium; X624 arrives at :11 and
  leaves at :05, so a bus waits 54 min). Off the pattern: Dřetovice 13:55, 18:10; listed: the evening gymnasium –
  Buštěhrad, Třinecká trips. Passing audit: ONE WAY at gymnasium (3 one way, the back trips 13:55, 18:10 and 22:08).
- Coverage: Kladno, Divadlo and Doksy, most (624) and Buštěhrad, Třinecká / u 7 komínů / závod Dříň, Kladno, u rozvodny
  (both) are covered again.

### X399 (added 3 Dec after the trip rebuild; key 103399)
`02_gtfs.py` now places X399 on Kladensko. Rerun before designing it: Step 4, coverage and the needs of every other line
were unchanged (158 buses), so the rebuild changed nothing else. X399 runs Kladno, autobusové nádraží – gymnasium –
náměstí Svobody – u nemocnice – železniční zastávka město – u kostela – motorway – Nádraží Veleslavín, one path each
way, every 30 all day: Kladno :00 / :30 (23 of 23 exact), Nádraží Veleslavín :05 / :35 (21 of 23; 20:15 and 21:50
off). **X399** every 30, :00 / :05, anchor 16:00 (automatic): window 15:30 16:00 16:30 17:00 / 15:35 16:05 16:35
17:05, all real. 42 min out, 39 back, waits 23 at Nádraží Veleslavín and 16 at Kladno: 4 buses.
Step 5b: balanced on its own (2 an hour each way at both ends). The 0–5 min chains at Nádraží Veleslavín are with 300
(Arriva City) and 389 (ČSAD Slaný), other operators, so they are the hub pulse, not shared buses. 399 (same operators,
LAMER and POHL) meets X399 8–10 min apart (X399 in :12 / :42 → 399 out :20 / :50; 399 in :55 / :25 → X399 out :05 /
:35). As one circuit the two would need 6 buses instead of 3 + 4. X399 did not run on 2 Nov, so the live map has
nothing on it: the pooling is named on the card as an option, not applied. Passing, branch, path and plates audits
show nothing for X399. Coverage unchanged (X399 serves no stop that no other line serves).

### 306
Kladno back trips now 14:04, 15:06, 15:59, 17:07, 18:00 (was :10 at 16:10, 17:11): every 60 fails at any minute (16:04
and 17:04 against 15:59 and 17:07: 1 of 2 within 3). **306** becomes every 120 with two slots each way: Zličín 15:45, 16:45
(hourly :45 as before) / Kladno 15:59, 17:07 — window exact both ways, day 5/11 and 2/12 exact (5/12 within 3). Need 3
(same). Route: the main path now runs Kladno, Pražská křižovatka – Hřebeč – Netřeby – Dolany (new stops on the line);
the other way is Kladno, Showa – Velké Přítočno. Out takes the Hřebeč way (14:45, 15:45, 18:45), back takes the 15:59's
way (stops_via Showa, Velké Přítočno, Hřebeč, základní škola, Hostouň, Kladenská; 76 min). This puts **Hřebeč,
základní škola** on a line, so its coverage exception and its part of the owner check are removed.
Path audit (explained on the card): out slot 16:45 runs by Velké Přítočno, back slot 17:07 by Hřebeč / Posvícenská náves.
306 Jeneč, Hostouň, Hostivice unchanged and exact (windows above).
Passing audit: EACH WAY at Zličín (3 each way; was ONE WAY on 3 Nov): 13:10 Jeneč, the midday Hostivice every 30 (13:30,
14:00, 14:30 out; 14:09, 14:39 back) and Kladno 14:04 — the same route before the every-20 stretch, not a branch; on the card.

### 322
Kladno back :31 from 14:31 to 16:31 (was :27); :33 before, :41 after. **322** every 60 :55 / :31, window exact; 3 buses. The hand anchor 15:00 is dropped: with :31 the automatic 16:00
window (15:31, 16:31) is exact too, same values.
SLOT WITHOUT A REAL TRIP and the Step 4 EMPTY are gone. Stops Kněževes, U Nádraží and Středokluky replace Kněževes,
skladový areál / stará hospoda and Středokluky, u školy (not named on the card).

### 324
Slaný, Rabasova :10 / :40 (was :15 / :45). **324** every 30, window exact, 7 buses. At Smečno 7 of 10 arrivals go on as 627.

### 330
New route in Kladno by Školská and Na Slovance. Back at Kladno, autobusové nádraží :00 / :15 / :30 / :45 (Havlíčkovo
náměstí :53 / :08 / :23 / :38), was :08 / :23 / :38 / :53. **330** knot_at at the station :15 :30 :45 (Havlíčkovo :08 :23
:38): window 6 slots, real 7 (14:53 off), all slots real. Out :10 :25 :40 unchanged, exact. **330 Libušín** 14:40 / 15:39
(was 14:50 / 15:46), custom window 14:30 – 16:30 as before: exact both ways. At Libušín 4 out, 3 back (13:24, 15:39,
17:19) at no repeating minute; plates (2 Nov): the 16:55's bus ends its day there. Passing: EACH WAY at Nádraží
Veleslavín (3 each way; 6 on 3 Nov). Needs 6 + 1 (same).

### 350
Kladno, OAZA back :08 (14:08, 16:08; 15:05), was :03. **350** :35 / :08: window 15:08 (real 15:05) 16:08; day exact 2,
within 3 3. :05 would have one exact; every 160 (four exact) cannot pair with the hourly out leg. 3 buses.
Passing EACH WAY at Svrkyně as on 3 Nov (Noutonice shorts, Kladno 13:25 / 17:20 / 18:23), on the card.

### 389
589's Louny, ČSAD → Hořešovice now :56 (13:56, 15:56, 17:56; was :00): 389 Hořešovice's third leg at 15:56, back to 3
buses (the run had 4 with the empty slot). 389 Chomutov Louny 13:33 (was 13:34). Running times updated (121 / 127,
51 / 54, 43 / 46). Through running at Hořešovice 8 of 9 both ways. New stops Hořešovičky, rozcestí; Louny, 5.května;
Nezabylice, Na seníku (not named). The unmodelled 589 reason updated to the 15 Dec minutes.

### 626
Velvary :42 (was :40). Neuměřice (village stop) is now served only by the 13:10 from Velvary; the other trips use the new
Neuměřice, přijímací stanice and Neuměřice, rozcestí (429 m). The back leg runs via Neuměřice (stops_via, rt 47 set by
hand = the slot trips' 45 min + the 2 min of the 13:10; the builder's median gave 53), so the stop stays on a line at no
bus cost. Window exact both lines; needs 2 + 1 (same).

### 627
Slaný 13:40, 14:35, 15:35, 17:12, 18:40; Smečno 13:10, 14:05, 14:43, 15:31, 16:47, 18:13, 19:13 (old every-90 at 15:40 /
16:45 / 17:10 fails: 15:40 against 15:35). **627** every 96, Slaný 17:12 (15:36), Smečno 16:47, lay 0 at Slaný (17:12 in,
17:12 out, 0-min turn as in the timetable): window 15:36 17:12 against 15:35 17:12; 16:47 exact. 1 bus. The Step 4 search
also offers every 288 with Slaný 15:35 / 17:12 (3 exact over the day against 1 + 2 within 1); its Smečno side would need
the 15:31 (a 324 bus going on) and 2 buses — not taken. Passing: EACH WAY at Slaný (3 each way; ONE WAY on 3 Nov): plates
show the Smečno 13:10, 14:05, 14:43, 15:31 and 18:13 are 324 buses running on and back as 324; on the card.

### 414 (group B, treated as A)
The values were wrong for 15 Dec: Koleč back is now :09 every hour (was :06 / 14:12), out 13:25 instead of 13:15; the two
rounds now turn 6 min (direct) and 2 min (Černovičky) at Koleč. Every typed Koleč value sat exactly 3 min off. **414**
Koleč 15:09, **414 Černovičky** Koleč 14:09; out :15 unchanged. Window exact; 1 + 1 bus. Note rewritten.

### 630 (group B, treated as A)
Kladno departures moved 1 min (:12, :38 / :42; Sítná replaced by Vaníčkova). The legs are timed at Unhošť with hand
knot_rt, so the typed Kladno value did not follow: knot_rt 34 → 35 and 38 → 39 (15:12 → 15:47, 14:38 → 15:17).
Typed Kladno :13 / :39 → :12 / :38. Back legs unchanged (57 / 59 still right). Note minutes updated.

## Group B (card text)
- 388: text still true (only the morning minutes moved).
- 414: see above (values changed).
- 429: why updated (46 min out, 47 back; was 50 / 46); note still true.
- 586: text still true.
- 587: text still true.
- 630: see above (values changed).

## Group C touched
- **307**: Kladno back :14 (13:14 – 17:14), was :17 — every trip 3 min earlier now the station stop is back; the 2 Nov
  comparison could not see it (inside ± 3). Typed :17 → :14, running times 64 / 68, note minutes updated.
- **650**: Litoměřice, železniční stanice horní :46 (autobusové nádraží :54), was :48 / :56: knot_at 56 → 54, note updated.
- Checked the same way (exact count and every hand rt / knot_rt against the 15 Dec slot trips): no other C line moved.

## Sheet texts
`notes`: service day Tue 15 Dec; 624 Kladno removed from the short-working list; through-running counts updated (324 → 627
7 of 10, 622 → 617 7 of 8, 618 / 630 11 of 23, 300 → 616 at Kladno, gymnasium, the 399 / 330 / 300 swap at Nádraží
Veleslavín). `owner_checks`: Hřebeč, základní škola removed (now on 306): 3 stops, 3 buses. `coverage_exceptions`: same.
`sheet_intro`, `sheet_good_to_know`, `sheet_options`, `terminus_alias`: still true.

## Table (Simutrans line: every, slots per period, need)
| Line | Old (2 Nov) | New (15 Dec) |
|---|---|---|
| 300 | 60, :00 / :20, 3 | 60, :00 / :17, 3 |
| 300 Kladno | 120, 2 + 2 (Rozdělov), 3 | 120, 1 + 1 (15:15 / Energie 16:16), 1 |
| 306 | 60, :45 / :10, 3 | 120, 15:45 16:45 / 15:59 17:07, 3 |
| 307 (C) | 60, :05 / :17, 3 | 60, :05 / :14, 3 |
| 322 | 60, :55 / :27, 3 | 60, :55 / :31, 3 |
| 324 | 30, :05 / :15, 7 | 30, :05 / :10, 7 |
| 330 | 60, :10 :25 :40 / Havlíčkovo :15 :30 :45, 6 | 60, same out / Havlíčkovo :08 :23 :38, 6 |
| 330 Libušín | 120, 14:50 / 15:46, 1 | 120, 14:40 / 15:39, 1 |
| 350 | 60, :35 / :03, 3 | 60, :35 / :08, 3 |
| 389 Hořešovice | 120, Louny 16:00, 3 | 120, Louny 15:56, 3 |
| 389 Chomutov | 120, Louny 13:34, 2 | 120, Louny 13:33, 2 |
| 399 | 15, :05 / Energie :06, 7 | 30, :20 / Sítná :25, 3 |
| X399 (new on the sheet) | – | 30, Kladno :00 / Nádraží Veleslavín :05, 4 |
| 414 | 120, 14:15 / 15:06, 1 | 120, 14:15 / 15:09, 1 |
| 414 Černovičky | 120, 15:15 / 14:12, 1 | 120, 15:15 / 14:09, 1 |
| 616 | 60, Sítná :14 / :15, 2 | 60, Kladno, autobusové nádraží :14 / :15, 2 |
| 624 | 60, :17 / :10, 2 | same, 2 |
| 624 Kladno → X624 | 60, :09 / :40, 1 | 60, :05 / :40, 2 |
| 626 | 60, :39 / :40, 2 | 60, :39 / :42, 2 |
| 627 | 90, 15:40 / 16:45, 1 | 96, 17:12 / 16:47, 1 |
| 630 | 60, Kladno :13 / :39, 7 | 60, Kladno :12 / :38, 7 |
| 650 (C) | 60, :10 / :48, 5 | 60, :10 / :46, 5 |

Totals: 66 Simutrans lines, 163 buses → 67 Simutrans lines, 162 buses (300 Kladno −2, 399 −4, X624 +1, X399 +4).

## Open questions
1. X399: resolved on 3 Dec (placed on Kladensko by the coordinator, designed above). Open only as an option: the 399 + X399 circuit (6 buses instead of 7), to check against a live-map poll on the 13 Dec timetable.
2. X624 has no works notice; it is in the feed from 13 Dec to the feed's end (16 Dec). Modelled as run.
3. 300 Kladno: 1 bus instead of 3; the out leg's FEWER is the outstation rule, not an approximation.

## Review of 3 Dec applied (`review-2026-12-03.md`)
- **300 Kladno (ASK):** design kept, note corrected, other option on `owner_checks`. Re-read: at Kladno, Energie 9 out
  13:00 – 19:00, 4 back (13:46, 15:21, 16:16, 18:06). The review is right that "buses going home" does not hold: 3 trips
  back pass no slot, and on the 2 Nov map the 14:15's and 16:45's buses came back on 300. The card now calls the other
  shorts peak extras and gives the plates (14:15 → 15:21, 16:45 → next trip back, 15:45 / 18:45 on as 324, 17:45 / 18:15
  end in Kladno). Two rounds every 120 (14:15 / 15:15, 15:21 / 16:16) sized by a builder run: **2 buses**, and Step 4
  then fails twice (back EMPTY: 17:21 has no trip, the next is the 18:06; out still FEWER, 2 slots against 4). One round
  (1 bus) fails only on the out leg's slot count, the outstation case, so by the method it is the better fit: exact beats
  approximate. Owner check added with both.
- **616 (FIX):** owner check added. Builder runs: every 60 :14 / :15 (chosen) **2 buses**; every 120 Kladno 14:14 /
  Slaný 15:15 **1 bus** (all its slots real, Step 4 passes, half the service 13:00 – 15:00). Values unchanged.
- **389 Chomutov (FIX):** why without the `notvia` sentence; pooling sentence as the review gives it.
- **630 (FIX):** note now ":12 direct and :38 via Braškov, Valdek" in the second sentence too.
- **Seen in passing (applied):** the near-stops owner check gave the 708 Želevčice shorts as 12:54 / 14:18 (their
  departures from Slaný); it now gives the times at the stop, 13:33 and 14:32, as the coverage exception does.
- No row rejected. Rerun: Step 4 137 legs, 136 ok, 1 FEWER (300 Kladno, as above); coverage unchanged; 67 lines, 162 buses.

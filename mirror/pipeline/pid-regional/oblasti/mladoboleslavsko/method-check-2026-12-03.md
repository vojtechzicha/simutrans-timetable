# PID Mladoboleslavsko: method check for the 13 Dec 2026 timetable (3 Dec 2026)

Service day Tue 15 Dec 2026 (PID GTFS of 3 Dec), against the published design of Mon 2 Nov 2026. Lines from
`update-2026-12-13.md`: group A (5), group B (3), group C (39), group D (XS35: gone, nothing to do). Readings compared trip
by trip with the 2 Nov `trips.json`; Step 4 per leg with `audit/step4.py` in the builder's window. Works notices of 3 Dec
read for every A/B line: Sukorady, Martinovice 7 Dec – 30 Jun (405, 412, 713, 724, 725: long, the 15 Dec trips are modelled as
they run), Dolní Bousov, Vlčí Pole 1 Oct – 12 Dec (725: ended, 15 Dec is the regular route), Sedlec 29 Jun – 15 Dec (768:
the 16 Dec trips are identical to 15 Dec, so 15 Dec is the regular route), Dolní Bousov Mikuláš 5 Dec (403: one day, not on
15 Dec). `run_oblast.py mladoboleslavsko` runs clean.

## Group A

### 403
- 13 Dec: all trips run Benátky – Dražice (Dražická, Na Štěpničce, závod) – Brodce instead of by Dražice, Ovčín; Ujkovice
  village is no longer served (Ujkovice, křižovatka is). Dolní Bousov → Praha leaves 5:20 (was 5:10, 96 min), Praha → Dolní
  Bousov 16:30 as before (94 min). The Rabakov short trips became Prodašice short trips (9:30, 9:50, 16:15).
- Every 480, Praha 16:30, Dolní Bousov 5:20 (repeats 13:20, 21:20): the 16:30 slot is exact in the window; the 5:20 slot is
  the real morning trip (no slot in the window, named in the `why`). SLOT WITHOUT A REAL TRIP gone. 1 bus.

### 405 (Sukorady works, as run)
- 13 Dec: Špindlerův Mlýn leaves :58 (5:58, 9:58, 11:58, 15:58, 17:58; 6:58, 13:55), not :00; Praha :00 odd hours as
  before (12:55 instead of 13:00), 179 / 182 min. Jilemnice, Vejrychovsko and Studenec, Rovnáčov (the old back-leg
  `stops_via`) are gone from the through trips; the trips now take Horní Branná, Valteřice and Studenec, u Trojice.
- Back leg: slot 15:58 (window 15:30–17:30: 15:58 = real; exact 5 over the day against 0 for :00), `stops_via` = the 15:58
  trip's own detours (Valteřice, u Trojice), which clears the path flag. Way out unchanged (15:00, the 11:00 trip's path by
  Vrchlabí, pivovar and nemocnice, which also has Valteřice). 405 Vrchlabí unchanged (14:35, 138 min, the only service of Dolní
  Branná, pošta and Studenec, Zálesní Lhota, křižovatka).
- Need 4 → 5: the bus from Praha reaches Špindlerův Mlýn at 17:59, a minute after the 17:58. This is the real sizing: on the
  2 Nov live map (buses mapped onto the 15 Dec trips) every through bus waits about two hours at each end (1415, 1420, 1431,
  1432, 1417), so the 2 Nov card's 4 buses came from a 3-minute turn no bus made. No owner check (review of 3 Dec: exact
  beats approximate); 405 is also out of the "0-minute turn at Praha, Černý Most" option, the live map settles it.

### 442
- 13 Dec: the Benátky – Dražice, dvůr shuttle (33 trips on 2 Nov) has no trips; every Mladá Boleslav – Lysá trip now runs
  round Dražice (Dražická, u hřbitova, Dražice, dvůr, Na Štěpničce, závod) both ways (61 / 59 min). Mladá Boleslav :31
  is now exact 14:31, 15:31, 16:31 (16:36 before); Lysá :18 as before.
- 442 Dražice removed (no trips; its stops are on 442's own path). 442: values unchanged (:31 / :18), window 15:30–17:30,
  2 / 2 exact both ways. 3 buses. The EACH WAY flag at Vaněčkova and the SLOT WITHOUT A REAL TRIP flags are gone. Off the
  pattern: Mladá Boleslav 12:18, 13:18, 18:38; Lysá 12:06, 13:06; Benátky 18:37 → Lysá.

### 725 (Vlčí Pole works ended, Sukorady works as run)
- 13 Dec: the regular route is Mladá Boleslav – Dolní Bousov – Vlčí Pole – Zelenecká Lhota (odbočka Záhuby, rozcestí) –
  Markvartice (Skuřina, Mrkvojedy, pošta) – Sobotka; Zelenecká Lhota, Záhuby is no longer served. Afternoon: Mladá Boleslav
  14:30 → Sobotka (55 min), 15:30 and 17:30 → Markvartice, pošta (45 min); Sobotka 14:03 and 16:03 → Mladá Boleslav (72 min).
- 725 every 240 on the round 14:30 / 16:03 as before (16:03 exact in the window; 14:30 named as the real trip, no slot in
  the window, as on 2 Nov). 725 Vlčí Pole removed: Vlčí Pole is on 725's way out now. The Markvartice trips 15:30 / 17:30
  (no trips back from Markvartice later in the afternoon) and 12:25 back are listed: every stop is on 725.
- Coverage: the back leg runs by Markvartice, Hřmenín and Spařence (the 14:03 trip's path, `stops_via` Spařence), because
  Spařence (Liberecký kraj) has no other afternoon trip; Vlčí Pole, Zelenecká Lhota and Skuřina / Mrkvojedy are on the way
  out. The path audit flags the 16:03 slot (it runs by Vlčí Pole); said on the card. 1 bus (was 1 + 1).

### 768 (Sedlec works over)
- 13 Dec: the route no longer detours by Chotětov, Hřivno (on 767); running times 46 / 52 min (was 52 / 58). Benátky :15 every
  hour: Kojovice 12:15, 14:15, 16:15, 17:15, 18:15; Byšice 13:15, 15:15. Back: Kojovice 13:20, 15:20, 17:20; Byšice 14:12, 16:17.
- Structure kept (768 Kojovice + 768 Byšice, every 120 each, hand window 14:30–16:30 so Benátky has one departure an hour).
  Kojovice: out 16:15 (unchanged), back :14 → :20 (15:20, 3 exact). Byšice: out :20 → :15 (15:15, exact 2), back :19 → 16:17
  (exact; :15 would be within 3 of both 14:12 and 16:17 but exact on none). All legs 1 / 1 in the window. 1 + 1 bus.
  In the builder's natural window (15:30–17:30) the Byšice row's 17:15 slot is the real 17:15 Kojovice trip, as on 2 Nov;
  said on the card. SLOT WITHOUT A REAL TRIP and the EACH WAY flag at Zdětín are gone.

## Group B
- **431** — treated as group A: its typed value was 3 min off. Lysá → Skalsko / Boreč now leaves 14:05, 16:05, 18:05 (was 14:02,
  16:07, 18:02), so the slot is 14:05 (3 exact; :02 had 0). Skalsko 15:35 unchanged (13:29 → 13:33). 431 Stará Lysá: Lysá
  15:11 → 15:12 (37 min, 1-minute turn at Čihadla). Note and `why` updated (79 / 75 min; Boreč 17:37, Lysá 17:18). Needs unchanged.
- **467** — text still true (only Mladá Boleslav, Česana added in town; 5:30 → 5:35 in the morning).
- **540345** — note updated: Liberec, Kamenická is a new stop only this line serves.

## Group C touched
- **315, 717, 718** (card text only): minutes quoted on the card moved, see the drift section.
- **764** (card text only): its 15 Dec feed has one new trip, Mcely 13:55 → Loučeň → Chudíř → Charvatce, so Chudíř (okres
  Mladá Boleslav) appeared UNCOVERED here. Chudíř is served hourly by 499 (Nymbursko sheet): added as a coverage exception and
  the trip added to 764's off-pattern list. Values unchanged. (The update file classed 764 as C although it gained stops.)

## Group C legs from the drift check (`drift.py mladoboleslavsko`)
No afternoon window lost an exact hit; the values stay. Exact hits moved only outside the windows. Card text that quoted a
moved minute is updated:
- **315** Mnichovo Hradiště → Praha: 15:03 → 14:58 and 8:03 → 8:08; window 15:30–17:30 still 4 / 4 exact (:03 / :33). Note:
  "from 15:33; before that :28 / :55–:58".
- **467** Mladá Boleslav → Roudnice: only 5:30 → 5:35 (morning); window 2 / 2. Text still true.
- **717** Turnov → Mnichovo Hradiště: 14:32 → 14:37; window 16:32 exact. Note: "14:37 is 5 min off" (no longer "exactly").
- **718** Sobotka → Mnichovo Hradiště: 13:03 → 13:05; window as before (16:03 exact, 17:05 off). Note lists 13:05.
- **737 direct**: the 12:00 now runs via Čistá (32 min), so it is no longer a direct trip; the card quotes only 13:45 on. Text
  still true; 737 stays on its owner check.
- **764** Mcely → Mladá Boleslav: the trips are unchanged, but its new Mcely 13:55 → Charvatce trip makes 13:00–15:00 the
  busiest window, so the builder's anchor moved from 16:00 to 13:30. In that window the way out (14:35) is exact and Mcely has
  no departure towards Mladá Boleslav, so the back slot has no window trip; it stands for the real 16:25, named on the card
  ("the round 14:35 → Mcely / 16:25 → Mladá Boleslav"). Both legs pass Step 4; no hand anchor set, values unchanged.

## Summary (changed Simutrans lines; every, slots, need)
| Line | Old | New |
|---|---|---|
| 403 | 480, Praha 16:30 / Dolní Bousov 5:10, 1 | 480, 16:30 / 5:20, 1 |
| 405 | 120, Praha 15:00 / Špindlerův Mlýn 16:00, 4 | 120, 15:00 / 15:58, 5 |
| 431 | 120, Lysá 14:02 / Skalsko 15:35, 2 | 120, 14:05 / 15:35, 2 |
| 431 Stará Lysá | 480, 13:34 / 13:46 / 15:11 / 15:50, 1 | 480, 13:34 / 13:46 / 15:12 / 15:50, 1 |
| 442 Dražice | 120, 5 + 5 slots, 1 | removed (no trips) |
| 725 Vlčí Pole | 480, Mladá Boleslav 15:30 + empty return, 1 | removed (Vlčí Pole on 725) |
| 768 | 120, Benátky 16:15 / Kojovice 15:14, 1 | 120, 16:15 / 15:20, 1 |
| 768 Byšice | 120, Benátky 15:20 / Byšice 16:19, 1 | 120, 15:15 / 16:17, 1 |

442 and 725 keep their values (paths and texts updated). Totals: 57 → 55 Simutrans lines, need 95 → 94. Coverage: no
uncovered stop of the okres without a reason (Chudíř added); Loučeň and Loučeň, Na Vinici (okres Nymburk, on 764's new trip)
are Nymbursko's, for the `--final` pass. Step 4: only the 2 Nov approximations 722 and 737 (owner checks) remain EMPTY.

## Open questions
- 725's two Markvartice trips (15:30, 17:30) have no return in the afternoon; the live map of 2 Nov cannot say where those
  buses go (the trips are new), so the card lists them without a "going home" claim. The Dec poll (14–17 Dec) will show it.

## Review of 3 Dec applied
`review-2026-12-03.md`: both FIX rows applied (405 owner check removed and `why` reworded; 405 dropped from the Černý Most
0-minute option in `sheet_options` and `notes`; 405 Vrchlabí 136 → 138 min). Not applied: the two optional remarks (725
`core_to` on the way out, 764 `anchor` 16:00), as they are not FIX rows and change nothing typed.

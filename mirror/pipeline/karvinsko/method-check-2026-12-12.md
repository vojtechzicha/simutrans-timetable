# Method check, 12 Dec 2026: Havířov and Karvinsko · Orlovsko · Havířovsko on the timetable of 15 Dec 2026

Bus schedule method v4 (`../bus-schedule-method.md`) and the rules of 11 Dec 2026 (through vehicles, stop lists, per-kraj pages).
Sources: CIS JŘ bus JDF export of 11 Dec 2026 (`../cr-plan/data/raw/jdf/2026-12-11/JDF_bus.zip`), Tue 15 Dec 2026; buses of the ODIS live
poll of Tue 20 Oct 2026 (no later poll).

## What changed since the sources' day (trips of 20 Oct and 15 Dec compared, every licence)
- **Havířov 876401–876434:** the same afternoon trips. 411's 8:07 from Adámek is 8:13. 420: a diversion version runs 13–21 Dec only, so the
  regular version is read; their afternoon trips are identical (only the morning trips to Horní Bludovice, Záguří differ).
- **Karviná 877511–877520:** new timetable from 13 Dec (511 :00/:20, 516 :40, 517 :08/:29, 519 :12; 514 runs Fryštát ⇄ Ráj and
  Fryštát → Staré Město separately, the Staré Město buses go back round the 520 loop or straight as 513; 515 one trip a day to Důl Darkov).
- **Orlová 878501–878505:** the trunk leaves Lazy at :00 instead of :06; Lutyně and Dětmarovice minutes unchanged.
- **Regional 912/873/874:** 532 and 552 off their diversion versions (Karviná / Lutyně up to 10 min later until 14:38); 366, 369, 465 one
  afternoon trip 5 min earlier; 443 a new 13:41 / 14:15 pair; 448's 15:55 via Hrabová; 546 and 557 one trip each from Bohumín, Eduarda
  Beneše; 582 regular again. 874562 and 910145 have no version valid on 15 Dec.
- **Lines of the plan on other pages:** 441 has a diversion version 13 Dec 2026 – 11 Apr 2027 and 442 lost its 13:51 / 14:05 (both
  Ostrava: buses, built); 374 and 379 changed (Novojičínsko); 555 1-min shifts (Opavsko · Hlučínsko).

## Through and switching buses (rule of 11 Dec 2026)
Evidence read: Navaznosti `M` rows of the December export (afternoon 12:30–18:30), constant waits at the termini in the timetable,
`cr-plan/data/derived/interline.json`, and the plates of the 20 Oct live poll (each bus's afternoon trips in order).
- **Modelled:** 401 + 405 + 406 (one circulation, every 60, 7 buses; was 9 as 401, 401B, 405, 406 apart); 402 + 404, 412 + 404, 404 + 412
  at Šumbark, točna Lidická (10 buses, as apart); Karviná 514 + 520 + 513 (alternating hours, as the real buses); Orlová 501/501B/504 + 503 (as before).
- **Rejected as pulses** (constant waits at Podlesí, autobusové nádraží and Karviná, Fryštát, but no bus seen doing them): 403 → 416, 412 → 416,
  403 ⇄ 412, 406 ⇄ 412, 442 → 406, 434 → 441; 517 → 512, 518 → 514, 519 → 514, 518 → 519.
- **Across pages, for the coordinator:** 555 ⇄ 558 at Bohumín (M rows 5 and 4 in the afternoon; 555 is Opavsko's), 441 ⇄ 583 at Havířov, Město
  (1 min, 5 of 5 each way, the same buses on 20 Oct; 441 is a built Ostrava card), 534 → 533 at Fryštát (7 of 9, 2 min, no bus seen).
- **Not regular:** the 365–369 / 980 pool at Frýdek-Místek and Havířov (2–4 M rows a pair at varying minutes), 543 → 546 (2 buses),
  537 ⇄ 538 (2 each way), 451 / 452 (451 buses run some 452 trips).

## Step 4 and the audits (`audit-step4.md`, `audit-branch.txt`, `audit-path.txt`, `audit-passing.txt`)
- Regional (`pipeline/karvinsko`): 69 timed legs, 67 pass. 452 from Lutyně FEWER (one slot for three real: 13:50, 14:40 are run by 451
  buses, on the card) and 543 from Dětmarovice EMPTY at 17:04 (the line runs every 2 h back, as on 20 Oct): both on the page's To check list
  with every other typed departure 12:30–18:30 that has no real bus within 3 min.
- Path: 448 17:03 (Kartonážka, Hrabová: on DPO lines), 451 17:00 / 16:46 and 452 (the Prostřední Suchá path variants), 553 13:32 (Elektrárna,
  V polích: on 553 Autopal and 451 Elektrárna): the slot's own trip is the variant the stop list shows where it differs.
- Passing, EACH WAY: 553 at Rychvald, zámek (the Ostrava – Orlová short trips; no repeating minute back: 12:41, 13:06, 13:58, 16:01, so no
  branch; every stop is on 553 and 553 Autopal), 366 and 369 (irregular lines, every 120 with two slots), 451 at Orlová, Město (its path
  variant), 546 at Rychvald (Pudlov / Eduarda Beneše starts), 452 (451 buses): off the pattern, named on the cards.
- Removed as variants whose stops are all on another line with an empty return (Step 8; the 25 Oct no-empty-returns rule): 543B, 553 Orlová.
- Town lines: the pipeline's "Hand-set rows to check" lists every leg with trips more than 3 min off its slots; on the restructured
  Lidická lines those are mostly the other Simutrans line's minutes (402 + 404 takes :27 / :57 from Podlesí, 404 + 412 :12 / :42).

## Coverage and stop lists
- Every Simutrans line lists its stops (town: `kraj/hko_mhd_stops.py`, the variant of the row's own minutes; regional: `regional.Region`;
  coaches: their Czech stops). Most entries in one line: 208 (401 + 405 + 406).
- Town stops served 13:00–19:00: 259 of 260 on a stop list; **Havířov, Bludovice, pošta** (410's 14:12 only) is on the Havířov To check list.
- Regional: Bohumín, Nový Bohumín, Eduarda Beneše (one trip each of 546 and 557) is on 555 (Opavsko).

## Coaches
17 of 18 planned coaches designed (`kraj/karvinsko_coaches.py`), every 480 between their first and last Czech stop at the real minutes;
910145 has no version valid on 15 Dec. The plan's Czech-stop list counts Dubno and Krakovec (Ukraine) as Czech: filtered here, to fix in the plan.

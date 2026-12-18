# Kolínsko, Kutnohorsko, Praha-východ: method check after the second review (17 Dec 2026)

Pages: `python3 -I kraj/kolinsko_through.py` (through pairs), `kraj/kolinsko_spec.py <id>`, `kraj/build.py <id>`, `kraj/check.py <id>`,
`kraj/kolinsko_check.py kolinsko kutnohorsko praha-vychod`.

No row was designed or retyped: every typed value and bus of the moved cards is the source card's (proof: `kolinsko_check.py`, "an Entry
table differs", "bus count differs", data-v sets). So there is no new Step 4 test. What changed is text, checked below.

Evidence:
- PID GTFS of 3 Dec, service day Tue 15 Dec 2026 (block_id = the same bus runs on). Only 1,854 of 36,330 trips carry a block_id, so
  the GTFS alone cannot show that a pair does not run on.
- PID live poll of Tue 15 Dec 2026 (`pid-regional/data/raw/live/2026-12-15`, read only), with courses from `vehicles.jsonl`.
- PID drafts of 4 Jan 2027 (Brandýs lines).

The poll of 16 Dec failed with a network error: its folder has only `poll.log`. 15 Dec is the only poll day of the new timetable.

## Through and switching buses: `kraj/data/<id>_through.json`
`kolinsko_through.py` reads both sources. A pair is two consecutive trips of one bus that meet all of these:
- line A, then line B;
- A ends where B starts;
- B leaves 0–30 min after A arrives, between 12:30 and 19:30;
- A or B is a line of the three pages.

The pairs found, by page:
- Kolínsko: 15 pairs, 7 seen twice or more.
- Kutnohorsko: 25 pairs, 7 seen twice or more.
- Praha-východ: 58 pairs, 29 seen twice or more.

`kolinsko_check.py` proves that the page's "Buses that run on as another line" names every pair of the file. The Kolín town lines are not in
the PID feed or on the live map, so this check does not cover them.

The page states what the buses do and which page types what ("typed apart", "Neither page types the Kounice round"). Merging pairs into one
Simutrans line changes moved cards (typed values, buses), so none is merged here. The designs below are for the coordinator. Until they are
drawn the pages are not ready to publish: bus-sheets.md "Through vehicles are modelled, always".

## Second review, item by item
1. **Kolínsko pooling item and "Other OAD Kolín and POLKOST lines … no record shows": wrong, fixed.**
   - The poll shows 679 → 675 at Kolín, nádraží at 13:58 → 14:03, 16:03 and 17:58 → 18:03, and 675 → 679 at 17:59 → 18:00 and 18:59 → 19:00.
   - The buses: 8620 and 8622 (OAD Kolín, courses 702/31 and 702/34) and 1648 (POLKOST, 702/55 on both lines).
   - The whole "Pooling you could choose" block is cut from Kolínsko To check. 675 / 679 is a through pair, decided by the rule, and the other
     OAD / POLKOST pairs were seen once.
   - 675 / 679 is an item under Buses that run on, and card 675 has a note. 679 is on Nymbursko, so the pair goes to the coordinator.
2. **335 → 444 "one way": wrong, fixed.**
   - 335 → 444 ran 7 times, 444 → 335 3 times (9127 14:21 → 14:28, 9148 14:55 → 14:57, 9172 16:05 → 16:06).
   - The same ARRIVA CITY 332/x buses also run 335 → 339 at Sulice, Želivec and 339 → 335 at Budějovická. It is a two-way pool, on the
     page and on card 335.
3. **801 + 801 Vrchlice and 783 + 783 Žehušice: confirmed, not merged (moved cards; coordinator).** Both are on Kutnohorsko under Buses that run on.
   - 801: 1826, 1822 and 1825 ran the 12:35, 14:35 and 16:35 Vrchlice rounds.
   - 783: 7642 (687/26) ran the trunk 14:16 → 15:31, then the 15:43 short. 7658 ran the 13:48 short, then the 14:48 trunk.
   - The two "Pooling you could choose" rows on Kutnohorsko stay until the lines are merged.
4. **"Buses that run on" incomplete: fixed.** The section is now built from the data file and checked against it. New on the pages:
   - 303 ⇄ 344 at Černý Most (9 / 9, the 303 courses, with 343);
   - 391 ⇄ 211 at Nádraží Klánovice (7 / 3);
   - 770 ⇄ 483 at Ostředek (7847, 770/58);
   - 302 → 378 at Letňany (5);
   - 346 → 367 at Černý Most (4);
   - 371 ⇄ 374 at Kobylisy (2 / 3);
   - the Opatov / Čestlice pool of 328, 357, 385 and 363;
   - the Strančice pool of 461, 462, 469, 489, 490, 494, 582 and 685 (385/26–38 courses);
   - 387 → 381 at Háje (2);
   - every single sighting.

   Cards with a new note: 675, 822, 770, 387, 303, 344, 335, 391, 302, 346, 367, 371, 374, 328, 357, 385, 461, 490 and 669.

   Every time of a pair seen twice or more (timetable and poll together) is in the item that names it, which `kolinsko_check.py` checks.
   The first fix said "At Benešov, Terminál no bus changed from or to 770". It is not repeated: the 30-min filter cannot prove an absence.
   On 15 Dec 7825 and 7821 came in as 798 and left as 770 47 and 107 min later.
5. **Designs A–D: not drawn (moved cards), evidence updated to 15 Dec.** See below.
6. **354 bus count:** coordinator, below.
7. **Kolínsko carried sections** still have "100662K Vykáň-Kounice … set the timetable" (In the game) and "C2 662 → Kounice" (Mochov stands).
   They are left for the coordinator, with design A.
8. **Wording:** the phrases "to become one Simutrans line" and "until it is drawn" are gone from all three pages (12 places).
   `kolinsko_check.py` fails if they or "no record shows" come back.
9. **S27 vehicle:** there is no record in the working folder. `md-cr` JR2027 has only train numbers (Os 15900–15933, ČD), and the card says
   "Vehicles: not known yet". It needs vagonweb in the owner's Chrome. Blocking.
   - The designed-vehicle fallback in city-fleet-sheets.md is for buses and trams. rail-sheets.md takes train vehicles from vagonweb, read only
     in the owner's Chrome.
   - The sibling rail parts without a record (Havlíčkobrodsko, Hradecko-Jičínsko) also say "type not known yet".
   - No type was guessed.

## Designs for the coordinator (15 Dec poll)
| | Design | Replaces | Buses | Operator, 15 Dec buses (course) |
|---|---|---|---|---|
| A | 354 + Kounice round, one line on Praha-východ (354 has more stops). Every 60, Černý Most :00 → Mochov (through, 0 min) → Kounice :13 → Mochov → Černý Most | Simutrans line 354 of card 354; the Kounice shuttle of card 662 (now typed nowhere) | 3 (no bus made the 1-min turn at Černý Most: 8066 in 16:01, out 16:30) | ČSAD POLKOST 1688 (354/11), 1684 (354/12), 1680 (354/12); ČSAD Střední Čechy 8066 (354/14), 8043 (354/15), 8040 (303/8) |
| B | 821 Horní Kruty + 772, one line on Kolínsko (821 has more stops). Every 120, Kolín :02 odd → Horní Kruty (through) → Vavřinec :21 → Horní Kruty → Kolín | 821 Kouřim (card 821), 772 (card 772; 772 okruh stays) | 2 (as now) | ČSAD POLKOST 1610 (702/73), 1611 (702/70) |
| C | 379 + 666, Praha-východ. Every 60 Černý Most → Brandýs (arr :16, 666 :17) → Káraný → Brandýs (arr :06, 379 :07) → Černý Most, beside 379 every 60 | 666, one 379 slot an hour | 4 (+1 against 379 2 + 666 1) | TO EUROPE 1247 (379/11), 1249 (379/12), 1240 (379/14); ČSAD Střední Čechy 8120 (321/61) |
| D | 662 + 822 Klášterní Skalice, Kolínsko. 662 every 60 with, in odd hours, Kouřim :24 → Klášterní Skalice → Kouřim :34 inside the hour at Kouřim | 822 Klášterní Skalice | −1 (822 Klášterní Skalice 1 → 0; 662 stays 4) | OAD Kolín 8591 (661/21, 15:24 round), 8584 (661/18, 17:24 round) |
| E | 801 + 801 Vrchlice, Kutnohorsko | 801 Vrchlice | −1 (7 → 6) | Lutan 1826 (2801/2), 1822 (2801/1), 1825 (2801/3) |
| F | 783 + 783 Žehušice, Kutnohorsko | 783 Žehušice | −1 (3 → 2) | ARRIVA autobusy 7642 (687/26), 7658 (687/24) |

## Design details (entries, offsets, rows that go; from the first fix, buses updated to 15 Dec)
### Design A: 354 + Kounice round (Praha-východ), replaces Simutrans line 354 of card 354
Every 60. Praha, Černý Most :00 (offset 59, as now) → … → Nehvizdy, Mochovská → Mochov (no time, 0 min) → Vyšehořovice, Kozovazy →
Vyšehořovice → Vyšehořovice, Vyšehořovičky → Vykáň → Černíky → Kounice :13 (offset 12) → Černíky → … → Mochov (no time, 0 min) → … → Praha, Chvaly.
About 40 entries. The Mochov :31 row goes. Out exact 13:00–16:00 (17:00 → Mochov 17:33, 18:30 → 18:57 off); back exact 15:13, 16:13
(13:23 10, 14:33 20, 17:27 14, 17:55 18 min off). Round 15:00 → Kounice 15:45, 16:13 → Černý Most 16:59 (card's 28 min) or 17:01 (GTFS):
2 buses with a 1-min turn at Černý Most, 3 with a real one (15 Dec: no bus made the 1-min turn; 8066 in 16:01, out 16:30); now 1. Buses 15 Dec: 1688 (354/11), 1684 (354/12), 1680 (ČSAD POLKOST), 8066 (354/14), 8043 (354/15), 8040 (303/8) (ČSAD Střední Čechy); 2 Nov: 1688, 8129, 8043.

### Design B: 821 Horní Kruty + 772 (Kolínsko), replaces 821 Kouřim (card 821) and 772 (card 772; 772 okruh stays)
Every 120. Kolín, nádraží :02 odd (offset 1, as 821 Kouřim now) → … → Kouřim → Ždánice, u Jánů → Barchovice → Horní Kruty (no time, 0 min) →
Dolní Kruty → Přestavlky → Bohouňovice II → Skvrňov → Církvice [KH 2] → Vavřinec :21 odd (offset 20, as 772 now) → Církvice [KH 2] → … →
Horní Kruty (no time; 15:39 0 min, 17:39 → 17:44) → Barchovice → … → Kouřim → … → Kolín, poliklinika. About 70 entries. Rows that go:
772 Horní Kruty :21 (offset 80), 821 Kouřim :15 (offset 74). Real: out 15:02 exact; 13:02 is an 824 bus on the Dolní Chvatliny road
to Ždánice, then 821; 17:02 really ends at Kouřim. Back 15:21 → Kolín 16:58 exact; 17:21 → 17:44 really ends at Kouřim (18:15).
Round 15:02 → Vavřinec 16:39 (wait 42) → Kolín 18:58 → 19:02: 240 min, 2 buses, as now (821 Kouřim 1 + 772 1). Buses 15 Dec: 1610 (702/73), 1611 (702/70), ČSAD POLKOST.

### Design C: 379 + 666 (Praha-východ), replaces 666 and one of the two 379 slots an hour
Every 60: Praha, Černý Most :00 → Brandýs, Na panském → Sídliště → Brandýs, aut. st. (no time; arr :16, 666 leaves :17: 1 min, typed as a
timed stop at :17 if the engine needs the wait) → … → Káraný, pošta :51 (terminal) → … → Brandýs, aut. st. (arr :06, 379 leaves :07) → Sídliště →
Praha, Černý Most. 379 every 60 keeps Černý Most :30 / Brandýs :37. Round: :00 → Káraný :29, wait 22 → :51 → Černý Most :25 → :00:
2 buses; 379 every 60 alone (:30 → Brandýs :46, wait 51 → :37 → :55) 2 more: 4 against 379 2 + 666 1 now (+1). Drafts (4 Jan) for the minutes; 15 Dec poll: 379 → 666 15:31, 16:31, 18:01, 19:01, 666 → 379 16:07 (block also 17:07). Buses 15 Dec: TO EUROPE 1247 (379/11), 1249 (379/12), 1240 (379/14); ČSAD Střední Čechy 8120 (321/61). 666 waits up to 10 min for 375 (footnote A).

### Design D: 662 + 822 Klášterní Skalice (Kolínsko)
662 stands 60 min at Kouřim (in :14, out :14); 822 Klášterní Skalice (every 120, Kouřim :24 odd, 4 min each way) fits inside. One circuit:
662 every 60 with, in odd hours, Kouřim :24 → Klášterní Skalice :28, :30 → Kouřim :34 before the :14. Saves the 822 Klášterní Skalice bus
(1 → 0); 662 stays 4. Evidence: 15 Dec poll, OAD Kolín 8591 (661/21: in 15:14, round 15:24, out 16:14) and 8584 (661/18: in 17:14, round 17:24, out 18:14); 2 Nov 8587 and 8591 the same rounds; no block_id on these trips.

Pairs left to the coordinator without a drawn design:
- Across sheets:
  - 675 ⇄ 679 (Nymbursko; 1648, 8620, 8622);
  - 335 ⇄ 444 (Praha-západ) with 335 ⇄ 339 (Benešovsko);
  - 391 ⇄ 211 (Praha buses; 9466, 9187, 9186, 9122);
  - 770 ⇄ 483 (Benešovsko; 7847);
  - 302 → 378 (Praha buses);
  - 328 / 357 / 385 ⇄ 363 (Praha buses).
- On one page:
  - 303 ⇄ 344 + 343;
  - 346 → 367;
  - 371 ⇄ 374;
  - the Strančice pool;
  - 387 → 381;
  - 669 → 670.
- Same-line variants whose buses swap on 15 Dec, like E and F: 302 + 302 Kocanda (4548, 4555), 823 + 823 Škvorec (1638, 8126, 8130) and
  328 + 328 Čestlice (1602, 1621, 1633). Praha-východ To check still offers these as pooling options.

## Earlier text corrections (first review, kept)
- 706: Vavřinec is on the :12 stop list.
- 698: u Hroudů is on the :24 stop list.
- 710 is on Chrudimsko too.
- The stop-list cases flagged by the reviewer's `stoplists2.py` are left as the cards have them: 698 out, 489 back, 481 back, 746, X391,
  741, 782, 785 and 687 (moved cards).

Stop lists in full (first fix):
- Stop lists, test used: the variant most of the row's own slot trips 13:00–19:00 run (the window trips first). Fixed: 706 back, 698 back.
  Flagged by the reviewer's `stoplists2.py` and left as the cards have them (for the coordinator, moved cards): 698 out (13:05, 15:05 via
  škola, window 17:05 not: majority kept), 489 back (:29: 13:29, 15:29, 18:29 via Menčice, 16:29, 17:29 via Vávrov; the card says 3 of 5),
  481 back (12:40 and 16:32 via Onomyšl, Křečovice – Nepoměřice – Košice, 14:32 not), 746 both ways (Golf / Roztěž – Albrechtice – Polánka),
  X391 (the OC Pražská loop: no slot trip runs it; dropping it leaves OC Pražská, Elektromechanika, MŠ Pražská to 3 trips a day),
  741 Čejkovice, 782 Bílé Podolí, 785 Všesoky, 687 Habrek (the cards name the other slot's road).

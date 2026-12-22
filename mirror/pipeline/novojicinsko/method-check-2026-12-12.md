# Novojičínsko on the timetable of Tue 15 Dec 2026: method check (12 Dec 2026)

Bus schedule method v4, the 11 Dec 2026 rules (through vehicles, every line lists its stops, per-kraj pages). Source: the sheet of
20 Oct 2026 (`../odis-regional-novojicinsko`, untouched; it still rebuilds that sheet). Every line of that sheet counts as built.
Audits: `audit-step4.md`, `audit-branch.txt`, `audit-path.txt`, `audit-passing.txt` (scripts/run.py --audits).

## Timetable
- CIS JŘ exports of 11 Dec 2026: every 882/883/884/886/887 licence has a version from 13 Dec 2026. Where a regular and a diversion
  version are both valid on 15 Dec, the diversion is taken: KODIS notices 6274 (D48 works round Nový Jičín, whole timetable year,
  temporary stop Šenov u N.Jičína, Jeremenkova), 5881 (621 to 15 Apr 2027), 4595 (927/929 Hranice bridge to 30 Apr 2027).
  Four licences have two equal regular versions differing only in Životice's stop name: the old name (obecní úřad) is taken.
- Mon 14 – Fri 18 Dec checked: no trip runs on only some workdays.
- Trip-level diff 20 Oct → 15 Dec, all 88 line numbers read (other sheets' shared lines included): 34 unchanged, 14 with stop changes only
  (the Šenov diversion, renames), 40 with changed times.
  883351 and 883355 have no version any more; 883663 is new (the Kopřivnice town loop, formerly inside 883653).

## Slots moved (a typed minute that lost its exact real trip)
288 Svinov 15:04 → 15:05; 621 Nový Jičín 15:17/15:47 → 15:12/15:42, Frýdek 14:06 → 14:11, Ostrava 15:18 → 15:15; 629 Bílovec
13:38 → 13:48; 670 Nový Jičín 15:55 → 15:50; 691 Bílovec 13:46 → 13:53 (the fitted slot follows the real trip); 374 hourly
(Svinov :30, Trnávka :35); 690 every 96 → 120 (every 96 put a slot at 17:26 with no bus within 14 min).
Lines whose off-pattern trips moved but whose typed minutes are still exact were left as they are (286, 371, 376, 379, 644, 646, 693).

## Redesigned
- 638: new end Hukvaldy, Rychaltice (Dolní Sklenov is no longer served). Every 120, Kopřivnice 15:43, Rychaltice 16:19, 1 bus. Step 4 ok.
- 653: main 653 every 120 (15:15 / 15:55, now to Frenštát, u škol); 653 Continental every 480 (13:10 past Continental to the
  station, 14:20 back), because the 15:15 no longer runs there; 653 Kopřivnice reads line 663.
- 927: one line every 360 with both rounds (13:01 / 13:54 via Polom, 16:01 / 17:00 on the short road), 1 bus; Polom keeps its line.
- 662: both licences (883662 + 863662), every 90 on the Transdev shuttle (Frýdek 14:03, Kopřivnice 14:47), 1 bus.
- 613 Jílovec (new): every 480, Fulnek 14:38 through Jílovec to Studénka, back empty: Jílovec and Děrné, střed have no other line.
- 657 Kunčice: back slot 12:46 (the trip via Rákovec and Žuchov) instead of 13:06 (via Tichá), so its stop list is its own trip's.

## Through and switching buses
Evidence: Navaznosti "M ... bez přestupu" rows of the new JDFs, arrivals followed by departures at constant waits (same operator),
the 20 Oct plates (old `chains.json`).
- Modelled: Zbyslavice (288 → 679 3×, 674 → 288 3× in the afternoon, JDF rows and plates): 288 + 679 (every 240, figure of eight
  288 out, 679 back, 679 out, 288 back; 1 bus) and 674 + 288 (every 240, two slots; 1 bus), typed into game lines 288 and 679.
  Dubina/Kopřivnice (641 → 373 with 1-min turns 3× and plates 63-1002, 6Z9 6492; 373 → 641 1-min turns 2× and at Kopřivnice 641 →
  373 1 min): 641 + 373 (every 60, 2 buses) and 373 + 641 (every 60, 2 buses; model hours 16:00–18:00), typed into 641 and 373; 6 → 4 buses.
- Not modelled, a sentence on the cards: 614 → 620 at Odry (all three afternoon 614 buses, but they become 620 to Nový Jičín, 620 to
  Pohoř and on to 615: no repeating round), 621 ↔ 927 (each pair once a day), 655 → 659 (the 655 buses run 659; owner check: one
  line every 160), 698 → 690 at Tymphany (2×), 692 → 628, 696 → 697, 697 → 987, 646 → 649, 660 → 635, 635 → 651, 671 → 288 (1× each).
- Across sheets: no JDF through row joins a line of this sheet with another sheet's line in the afternoon (all licences of the export
  were scanned). 651 → 985 at Frenštát 14:36 → 14:42 is a transfer, not the same bus.

## Stop lists
`scripts/05c_slot_stops.py` sets a leg's stops to the road its typed slots' trips run (23 legs); where slots run different roads, the
road that keeps stops on a line wins (hand picks: 615 back 15:18 via Dobešov, 656 out 13:15 via pod Dílem). Cards name every other
afternoon road of a leg with its times. Path check: 7 slots left whose trip takes another road than its row's list (615 ×2, 670 17:20,
698 ×4): rows with several slots on different roads; the card names them.

## Step 4 (145 timed legs, 141 pass)
- 288 + 679, Zbyslavice → Svinov on 679: FEWER (slot 15:45; 16:45 and 18:05 are made by buses that came in on 674 and 288 off the
  pattern). Judged by hand: kept.
- 635 Frenštát (FEWER) and 601–604 17:10 (EMPTY, after the last 602/603 trip): as on the 20 Oct sheet, explained there.
- Branch check: 371's 15:55 to Horní Sklenov (one trip) off the pattern, as before.

## Coverage
Every afternoon stop is on a line except Studénka, Butovice, Vagónka hl.vrát. (works gate, four irregular trips; owner check with a
626 Vagónka line every 480) and Frýdek-Místek, Místek, Bezručova (980, Frýdecko sheet).

## Not done in this pass (open)
- Passing check: 25 lines have EACH WAY flags; the 20 Oct sheet has the same 27 (the check is newer than that sheet). Not given
  verdicts here.
- Plan lines on another sheet's card that read only part of their licences: 261 (882261, 6 trips) and 678 (884678, 17 trips) on the
  Opavsko cards; 355 is now only 863355 (Frýdecko). 371, 374, 379 (plan: Karvinsko) and 662 (plan: Frýdecko) keep their cards here.
- Buses: none newer than 20 Oct. 613 Jílovec needs a Transdev Morava bus; no free one on the 20 Oct sheet.

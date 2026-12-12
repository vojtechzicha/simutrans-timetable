### JR2027: Pardubicko trains (jr27_pardubicko.py, 11 Dec 2026)

Sheet Pardubicko, okres Pardubice. JR2027 (copy of 2 Dec 2026), Mon–Fri 11–15 Jan 2027. Save export of 2 Dec 2026. Built like
Svitavsko (jr27_svitavsko.py). Part JSON: `RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/pardubicko_rail.json python3 jr27_pardubicko.py`.
Not registered in `jr27_parts/`. `--inventory` prints every train of the okres with its decision.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| 031 Stéblová (l031s) | Pardubice centrum – Hradec Králové hl. n. | 120 | 2 h | 1 | Os 6246 / 6249 | part: all but Pardubice centrum (Os031/1,2, empty) |
| 031 Pohřebačka (l031p) | Pardubice centrum – Hradec Králové hl. n. | 120 | 2 h | 1 | Os 6244 / 6247 | part, as above |
| 015 (l015) | Přelouč – Heřmanův Městec | 60 | 1 h | 1 | Os 25019 / 25020 | not built (Přelouč only) |
| 016 Holice (l016h) | Moravany – Holice | 60 | 1 h | 1 | Os 25342 / 25345 | not built (Moravany only) |

Built parts (own ids, `temporary: built part`, same vehicles): l031s-built and l031p-built, Pardubice hl. n. – Hradec Králové hl. n.
(Os 6246 / 6249 and 6244 / 6247 cut at Pardubice hl. n.), every 120, 1 vehicle each. They wait 65 min at Pardubice hl. n. (the real trains wait
57 min at Pardubice centrum): against the rule of short stays at main-line stations, so the card says to use a track the main-line trains do not need.

Moves here as it is, with its built mark: **010** (Trains PID, card l010, built; 3 vehicles). The plan (`plan.json`) lists no other card.

#### Design
- **031:** hourly both ways, Pardubice centrum :28, Hradec Králové :04. The real trains alternate which halt they skip: the even hours from
  Pardubice centrum and the odd hours from Hradec stop at Stéblová and pass Opatovice nad Labem-Pohřebačka; the other hours the other way
  round. With a 9-min turn at Hradec and 57 min at Pardubice centrum each unit stays on its own pattern, so each pattern is its own line
  (one Simutrans line per real pattern). The few early and late trains that stop at both halts or neither go by their hour.
  Pardubice centrum (JR2027) is 2 min beyond Pardubice hl. n.; the save does not have it.
- **015:** Přelouč :33, Heřmanův Městec :07, real 6-min turn at Přelouč (min_turn 5). Přelouč 17:33 does not run (16:35 and 18:35 instead):
  the line covers it.
- **016 Holice:** Moravany :04 (16:06, 18:06), Holice :42. Moravany is on 010 (in :58 from Pardubice, out :01 to Pardubice).

#### Through vehicles, splits and joins
None proven. At Moravany every 2 h the 016 Chrudim train (Chrudimsko) and the 016 Holice train both stand :54 – :04 / :05, and the early
pair Os 25042 / 25043 runs Chrudim – Moravany – Holice and back with the units crossing over: the units may swap in the afternoon too
(vagonweb). At Pardubice centrum 031 (in :31, out :28), 238 Skuteč (out :20, in :39) and 238 Sp (in :07, out :54) could share units;
no evidence. CIS JŘ has no coupling notes (all non-central notes of JR2027 read: none about through coaches).

#### Inventory: 445 workday trains stop in okres Pardubice
`okres_inventory()` stops the build on an undecided one. On this part's cards 92 (031: 39, 015: 25, 016 Holice: 28); built card moving
here 25 (010); on other cards or sheets 270; not modelled 58.
- Elsewhere: 010S (Svitavsko); 238 (60 trains, Chrudimsko); 016 Chrudim – Moravany (16, Chrudimsko); Sp / Os Pardubice – Hradec – Jaroměř
  (19, Hradecko · Jičínsko, not designed); Sp 2004, 2081 (Trutnovsko); R14 (18, Liberecko); Ex32 (10, Orlickoústecko); the long-distance
  cards R18, R19 (Svitavsko), Ex1, Ex2, Ex3, SC, RJ, LE (Trains long distance).
- Not modelled: 010 short trains 2840, 5028, 5031, 5040 – 5047, 5050, 5053, 5057 (as on the 010 card); 015 Pardubice hl. n. 22:17 –
  Heřmanův Městec (25063); 45 single long-distance trains (on the long-distance sheet's Not modelled list).
- The Os at 14:28 from Pardubice centrum and 15:04 from Hradec run under two numbers on different days (6242 / 6262, 6245 / 6265);
  `merge_variants()` takes neither (no record on four days), so the slot looks empty in the data. The lines run it.

#### Dry run corrections
- Holice – Moravany (28 trains) was on "brnensko" (bus-stop name mapping); all four stations are okres Pardubice: here.
- RJ 1004 / 1013 (Opava) were on Pardubicko by a three-way tie; by the Trains rule they go to the end away from Praha (Opavsko). Card rj-opava.
- The 238 short trains Pardubice – Chrudim / Slatiňany (keyed to Pardubicko) are short workings of 238 (Chrudimsko), not modelled there.

#### Checks (RAIL_YEAR=2027)
- `check_track.py jr27_pardubicko`: 54 runs 12 – 21 h, no flags. `check_meetings` 6246 × 6249 every 60: the trains pass between
  Pardubice centrum and Pardubice hl. n., as the real ones do (no flag in check_track).
- `check_followers.py … all` (read in full): nothing within 8 min behind any stop of 031, 015 or 016 Holice. `jr27_audit.py`: only the expected JOIN turns and the built parts' SPLIT.
- Schedule entries: at most 18 stops a line, far under 256.

#### Works
Not checked (no browser here). To check before publishing: ČD notices for 010, 015, 016, 031; PID none.

#### Vehicles to look up (vagonweb, 2026 pages; numbers may differ, check the route and time)
- 031: Os 6246 / 6249 and 6244 / 6247 (Pardubice 16:28 / 15:28, Hradec 17:04 / 16:04): type, and whether each unit keeps its stopping pattern.
- 015: Os 25019 / 25020 (Přelouč 14:33, Heřmanův Městec 15:07).
- 016 Holice: Os 25342 / 25345 (Moravany 14:04, Holice 14:42), and whether the Holice and Chrudim units swap at Moravany (Os 25050 → 25344, 25345 → 25051).

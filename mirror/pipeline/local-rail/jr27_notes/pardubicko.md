### JR2027: Pardubicko trains (jr27_pardubicko.py, 11 Dec 2026, reviewed 22 Dec 2026)

Sheet Pardubicko, okres Pardubice. JR2027 (copy of 2 Dec 2026), Mon–Fri 11–15 Jan 2027. The game: `local-rail/data/raw/save/2026-12-22/full_export.json`, decisions per line in `registers/PAK/2026-12-22/save/line_decisions.tsv`. Part JSON:
`RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/pardubicko_rail.json python3 jr27_pardubicko.py`. Not registered in `jr27_parts/`. `--inventory` prints every
train of the okres with its decision. The JSON has `changes` and `sections.delete` (texts `GAME`, `DELETE` in the part) for "In the game".

#### Review of 22 Dec 2026
- **031 is in the game in full** (Pardubice centrum exists): Os031/1 (2273) = 031 Stéblová, Os031/2 (2274) = 031 Pohřebačka, one 640.1 each, times and stop types as on the cards. The two Built
  parts are gone. One fault in both lines: entry 13 is a waypoint at 3724,2044, one tile north of track 1 of Stéblová obec (3724,2045 – 2049), so the trains to Pardubice pass it; the real ones stop there.
- Every typed value read again with a reader of its own: all are real minutes. No value changed.
- Real / typed departures 12:00 – 20:00: 031 8 / 8 each way; 015 6 / 8; 016 Holice 7 / 8. 010 8 / 8 at Kolín – Pardubice; 9 / 8 Choceň – Česká Třebová (the pair 15051 / 15052, see svitavsko.md).
- Fridays only, named under Left out: Sp 2831, 2839 (031), Os 25038 (015). On Fridays Sp 2088 – 2091 and Os 2836 also run to or from Pardubice (cards of the Královéhradecký kraj).
- 010 in the game (line 19, 6 trains) is exactly the card. The old Os010/1 Kolín – Svitavy (2628) has no trains: delete.
- Track in the game: 015 72 tiles from Přelouč, to just after Valy u Přelouče zastávka; 016 Holice 14 tiles from the platforms of Moravany. No Built part: no real train turns there.
- Formations: 031 640.1 + 642.1 + 641.1 (`VZ-CeskeDrahy-640_1-najbrt1_2-*` / `-najbrt2-*`, vagonweb 2026: Os 6246, 6249, 6244, 6247); 015 and 016 814 + 914 (`VZ-CeskeDrahy-814_0-pardubickykraj-914` + `-814_0`;
  vagonweb 2026: Os 25019, 25342, 25345; an 810 seen on 25019 on 25 Sep 2026; colours not proved).
- Pardubice centrum, two tracks: one 031 train is there nearly all the time (S:31 – L:28, L:31 – S:28), 238 / 031 Jaroměř / R14 use the other. All of them but 238 are typed on track 2 in the save; the LT
  in front of the station gives a train the free one.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| 031 Stéblová (l031s) | Pardubice centrum – Hradec Králové hl. n. | 120 | 2 h | 1 | Os 6246 / 6249 | **full, 1 train** (Os031/1, 2273) |
| 031 Pohřebačka (l031p) | Pardubice centrum – Hradec Králové hl. n. | 120 | 2 h | 1 | Os 6244 / 6247 | **full, 1 train** (Os031/2, 2274) |
| 015 (l015) | Přelouč – Heřmanův Městec | 60 | 1 h | 1 | Os 25019 / 25020 | not built (no line; track to Valy u Přelouče zastávka) |
| 016 Holice (l016h) | Moravany – Holice | 60 | 1 h | 1 | Os 25342 / 25345 | not built (Os016/2, 656, empty) |

Moves here as it is, with its built mark: **010** (Trains PID, card l010, built; 6 vehicles). The plan (`plan.json`) lists no other card.

#### Design
- **031:** hourly both ways, Pardubice centrum :28, Hradec Králové :04. The real trains alternate which halt they skip: the even hours from
  Pardubice centrum and the odd hours from Hradec stop at Stéblová and pass Opatovice nad Labem-Pohřebačka; the other hours the other way
  round. With a 9-min turn at Hradec and 57 min at Pardubice centrum each unit stays on its own pattern, so each pattern is its own line
  (one Simutrans line per real pattern). The few early and late trains that stop at both halts or neither go by their hour.
  Pardubice centrum is 2 min beyond Pardubice hl. n.
- **015:** Přelouč :33, Heřmanův Městec :07, real 6-min turn at Přelouč (min_turn 5). Přelouč 17:33 does not run (16:35 and 18:35 instead):
  the line covers it.
- **016 Holice:** Moravany :04 (16:06, 18:06), Holice :42. Moravany is on 010 (in :58 from Pardubice, out :01 to Pardubice).

#### Through vehicles, splits and joins
None proven. At Moravany every 2 h the 016 Chrudim train (Chrudimsko) and the 016 Holice train both stand :54 – :04 / :05, and the early
pair Os 25042 / 25043 runs Chrudim – Moravany – Holice and back with the units crossing over: the units may swap in the afternoon too
(`registers/PAK/2026-12-22/vagonweb.md`: no unit numbers that would show it). At Pardubice centrum the real 640.1 change between Os and Sp (2027: Os 6246 → 6249 → Sp 2832 to Jaroměř); the cards keep
each 031 train on its own pattern. CIS JŘ has no coupling notes (all non-central notes of JR2027 read: none about through coaches).

#### Inventory: 445 workday trains stop in okres Pardubice
`okres_inventory()` stops the build on an undecided one. On this part's cards 92 (031: 39, 015: 25, 016 Holice: 28); built card moving
here 25 (010); on other cards or sheets 270; not modelled 58.
- Elsewhere: 238 (60 trains, Chrudimsko); 016 Chrudim – Moravany (16, Chrudimsko); Sp / Os Pardubice – Hradec – Jaroměř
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
- `check_followers.py … all` (read in full): nothing within 8 min behind any stop of 031, 015 or 016 Holice. `jr27_audit.py`: only the expected JOIN turns .
- Schedule entries: at most 18 stops a line, far under 256.

#### Works
`registers/PAK/2026-12-22/works_2027.md` (22 Dec 2026): no line of the kraj is closed for two months or more in this timetable. Nothing to change on the cards; none is named there.

#### Vehicles
Read: `registers/PAK/2026-12-22/vagonweb.md`. Open: who turns with whom at Moravany, and the colours of the 814.

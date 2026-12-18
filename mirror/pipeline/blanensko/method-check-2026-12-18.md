# Method check, Blanensko · Boskovicko, 18 Dec 2026 (bus schedule method v4, joined lines of 18 Dec)

Timetable: CIS JŘ bus export of 9 Dec 2026, Tue 15 Dec 2026 (no licence of this sheet is in the town-transport export). Every licence read from its version valid on the day (all from 13 Dec 2026; two tied versions, 728201 and 729290, have the same trips); the trip counts equal `scope.json`, and every trip of 15 Dec also runs 14, 16, 17 and 18 Dec (the only day-specific trip, 256 #61 13:41, runs Fridays). Written by `authoring/write_method_check.py`.

A leg passes Step 4 when its window slots equal the real departures there ± 1 and at least 80 % of them have a real departure within 3 min. "Exact / within 3 / all" counts the leg's real trips 5:00-23:00.

## Summary

- 43 IDS JMK lines (the plan's 47 entries: 221, 222, 223 and 226 were counted once per operator) as 104 Simutrans lines, 130 buses (pipeline need). Not modelled: 265 (stops on 256), 291 (all on through lines), 124 (typed on Velkomeziříčsko). Lines are typed on their real minutes (every 480; 215 every 30, 221 and 201 every 60) where one road holds the trips, with the few trips on another road named on the card as approximate road; where the roads differ trip by trip, or the line form needs more buses, each real bus is its own Simutrans line on its own trips along the feed's next departures (helpers buses() and chain() in authoring/set_lines.py; every link the feed does not give is named on the line as assumed).
- 321 timed legs: 316 pass Step 4, 5 do not; each is explained under its line.
- Coverage: 548 stops served 13:00-19:00, 546 on a line here, 1 on Velkomeziříčsko; exceptions: Brno, Horníkova.
- No real trip is typed twice (sheet-wide check over every slot's trips within 3 min and every through leg's own trip), and none on two lines. Slots 13:00-19:00 with no real trip within 3 minutes: only the two approximate slots of 215 (III točna 13:16 for the 13:25, Horka 15:43 for the 15:54), named on its card.
- The longest stop list has 120 entries (the limit is 255).
- Audits: blanensko: 321 timed legs, 316 ok, 1 EMPTY, 0 MORE, 4 FEWER (0 auto, 321 hand); failing: 5 FIXABLE, 0 IRREGULAR. The FEWER legs are counting artefacts: their windows also hold trips of the same line read at the same points that are typed on other Simutrans lines or are off the pattern (222 shift trips, 232 Niva / Lipovec / Drahany, 201 Křtiny buses that stay at Křtiny); the EMPTY leg is 215 from Horka, whose window holds its named 15:43 slot. branch_check, path_check and passing_check flags are explained under their lines. The reviewer's independent check (review-blanensko/py check.py, ghost2.py, chains.py, rerun 18 Dec after the review fixes): ghost slots only the two named 215 slots; no doubles; stop lists differ only on the Kosmonautů loop legs (see 250) and the approximate roads named on 232, 245, 256, 273 and 301 Olešnice; no per-bus line has a link against the feed. Its simulation lets two buses take one slot, so on the lines with several slots each way it shows some slots as never reached and sizes lower; the fork gives each slot to one vehicle (kb fork-schedule.md) and the pipeline's slot_need counts that way.

## Through buses and switching

Evidence: IDS JMK GTFS `block_id` of the 28 Sep 2026 feed (the 18 Dec feed has no trips.txt), weekday blocks, second trip leaving 12:00-20:00, matched to 15 Dec by line, trip number and the minute at the stop where the number changes. The JDF Navaznosti.txt rows of the 72x licences are bare (no partner, no text) and prove nothing. The seznam-autobusu IDS JMK records (registers/JMK/2026-12-18, 1-18 Dec) show three pairs of these lines run by one bus on one day: 152 + 233 (daily), 255 + 275 (6 of 14 workdays), 240 + 961 (twice, chance); none saves a bus joined, so they stay apart, named on the cards. Next departures: in the 28 Sep feed a trip's departure time at its last stop is its vehicle's next departure (94 % of weekday trips with a wait); matched to 15 Dec by line, trip number and minute (authoring/next_trip.json), they give the same-line turns and the turns inside through blocks, and the bus lines below follow them. After the confirming review (18 Dec) the map also holds the reviewer's own next-trip map of the same feed (block links and same-line turns on arrival, both trips matched to 15 Dec to the minute) where it had no entry; 234/113 goes on as 234/116 (every regular service; 235/64 only in the 29-30 Oct one); 313/12 → 313/15 and 313/13 → 313/14 (the regular service, not 29-30 Oct); and six picks are removed as unsettled, because two trips leave that stop at that minute and no block or bus record tells which: 230/32 (230/49 or 231/103, and only in the 29-30 Oct service), 235/21 (234/148 or 235/20), 232/104 (232/105 or 232/1), 232/46 (232/41 or 222/161), 231/44 (231/71 or 233/81), 222/44 (222/41 or 223/64). 251/87 → 251/8 is the 2 Nov - 11 Dec service (older services: 251/66). The per-bus helper takes a trip after another only along the map, or, where neither trip has a link in it, the first bus free at that stop (named as assumed). The national interline scan (`cr-plan/data/derived/interline.txt`) lists no pair of this sheet except 124 / 849124.

| Pair (block) | Where | 15 Dec | Modelled |
|---|---|---|---|
| 152/19 → 152/22 → 224/63 → 224/66 → 152/25 → 152/28 | 152 + 224 (card 152) | same trips | yes, every 480, 1 bus |
| 152/17 → 152/20 → 152/23 → 152/26 → 224/65 → 224/68 → 152/27 → 152/30 | 152 + 224 B (card 152) | same trips | yes, every 480, 1 bus |
| 222/143 → 231/121 → 231/122 | 222 + 231 (card 231) | same trips | yes, every 480, 1 bus |
| 224/5 → 224/6 → 222/129 → 235/124 → 235/123 | 224 + 222 + 235 (card 235) | same trips | yes, every 480, 1 bus |
| 222/161 → 235/14 | 222 + 235 Lysice (card 235) | same trips | yes, every 480, 1 bus |
| 235/24 → 313/103 | 235 + 313 (card 235) | same trips | yes, every 480, 1 bus |
| 250/301 → 250/304 → 301/70 → 301/81 → 301/114 | 250 + 301 B1 (card 250) | same trips | yes, every 480, 1 bus |
| 250/66 → 301/602 → 301/601 → 250/63 → 250/70 | 250 + 301 B2 (card 250) | same trips | yes, every 480, 1 bus |
| 301/303 → 250/103 | 301 + 250 B3 (card 250) | same trips | yes, every 480, 1 bus |
| 250/11 → 250/12 → 301/374 → 301/373 → 250/21 → 250/24 → 250/13 | 250 + 301 B4 (card 250) | same trips | yes, every 480, 1 bus |
| 301/73 → 250/303 → 250/306 → 301/100 | 301 + 250 B5 (card 250) | same trips | yes, every 480, 1 bus |
| 301/341 → 250/121 | 301 + 250 B6 (card 250) | same trips | yes, every 480, 1 bus |
| 250/104 → 301/306 | 250 + 301 B7 (card 250) | same trips | yes, every 480, 1 bus |
| 250/106 → 301/308 → 301/307 → 250/105 → 250/108 | 250 + 301 B8 (card 250) | same trips | yes, every 480, 1 bus |
| 291/5 → 291/8 → 251/4 → 257/91 → 301/344 → 301/343 → 250/123 → 251/3 | 291 + 251 + 257 + 301 + 250 + 251 (card 251) | same trips | yes, every 480, 1 bus |
| 251/7 → 291/7 → 291/10 → 251/66 | 251 + 291 (card 251) | same trips | yes, every 480, 1 bus |
| 251/147 → 277/18 → 277/23 | 251 + 277 (card 251) | same trips | yes, every 480, 1 bus |
| 251/141 → 277/21 → 277/22 | 251 + 277 Nové Sady (card 251) | same trips | yes, every 480, 1 bus |
| 254/31 → 254/36 → 255/34 | 254 + 255 (card 254) | same trips | yes, every 480, 1 bus |
| 301/67 → 257/186 | 301 + 257 (card 257) | same trips | yes, every 480, 1 bus |
| 250/172 → 258/81 → 258/82 | 250 + 258 (card 258) | same trips | yes, every 480, 1 bus |
| 259/19 → 259/20 → 250/68 → 258/15 | 259 + 250 + 258 (card 259) | same trips | yes, every 480, 1 bus |
| 152 → 224, 2 blocks | Blansko bus station | same trips | yes: lines 152 + 224 and 152 + 224 B along the feed's chains (card 152), with the third 152 bus 3 buses, the 224 line 1 more; the 224 → 152 returns (15:13 → 15:30, 16:13 → 16:20) are the switching turns at the bus station kept from the first design (224 only arrives there, 152 only leaves), followed by the feed's own 152 round trips |
| 301/344 (Brno 15:12) → 301/343 (Brno 15:31) | Brno, Královo Pole | same trips, both licence 729301 (DOPAZ) | joined: the two DOPAZ through chains are one round Jevíčko – Brno – Jevíčko (card 251), 1 bus; apart 2 (each with an empty run) |
| 291/10 → 251/8 (block 1166) | Jevíčko | gone (291/10 reaches Jevíčko 15:30) | no; the 15 Dec continuation is 291/10 → 251/66 (block 1998), typed on 251 + 291 |
| 849124 ↔ 841124 (Navaznosti M) | Prosetín | every trip | on Velkomeziříčsko · Bystřicko |

Same-line run-ons in the blocks (250 at Kosmonautů, 276 at Hluboké, 223 at Klepačov) are turns of one line: Kosmonautů and Klepačov have lay 0, Hluboké is the end of 276 Hluboké.

## Review fixes (confirming review, 18 Dec 2026)

Old → new Simutrans lines / buses per changed line (the pipeline's count): 215 2 / 2 → 1 / 2 (every 30); 152 + 224 (card 152) 4 / 5 → 3 / 3, with 224 1 / 1 the two lines 6 → 4 buses; 157 5 / 6 → 4 / 4; 275 3 / 3 → 2 / 2; 250 + 301 B1 joined with 301 Bystré B (301: 7 / 9 → 4 / 7 with Olešnice as one line, 3 / 3 → 1 / 2); B7 not joined (no bus saved); 234 8 / 8 → 3 / 7; 232 5 / 5 → 4 / 5; 256 5 / 5 → 2 / 5; 273 2 / 2 → 1 / 2; 290 2 / 2 → 1 / 2; 251 7 / 7 → 6 / 7; 245 1 / 1 → 1 / 1 (line form); 231 5 / 5 → 6 / 6 (per bus along the feed: the line form cannot type Rozstání village and Lipovec, škola without more buses); 240, 254, 255, 961: same lines and buses, chains now along the feed. 223: the bus station stand typed real − 60. Totals: 122 Simutrans lines / 137 buses → 104 / 130. The first design's 137 rested on 18 links against the feed; along the feed, per bus everywhere, the sheet needs 150.

## Buses and how busy each line is

| Simutrans line | Every | Buses | Model / h | Peak / h | Longest leg, min |
|---|---|---|---|---|---|
| 215 | 30 | 2 | 4 | 4.5 (from 13:20) | 14 |
| 221 | 60 | 1 | 2 | 2 (from 13:00) | 29 |
| 222 | 480 | 1 | 1.25 | 6 (from 13:00) | 27 |
| 223 | 480 | 3 | 3 | 4 (from 13:20) | 31 |
| 226 | 480 | 1 | 0.5 | 2 (from 13:40) | 10 |
| 152 + 224 | 480 | 1 | 0.75 | 3.5 (from 13:10) | 29 |
| 152 + 224 B | 480 | 1 | 1 | 3.5 (from 13:10) | 29 |
| 152 | 480 | 1 | 0.75 | 3.5 (from 13:10) | 33 |
| 224 | 480 | 1 | 0.75 | 2 (from 13:00) | 13 |
| 230 | 480 | 1 | 1.25 | 3 (from 13:30) | 11 |
| 231 | 480 | 1 | 0.5 | 5 (from 13:40) | 60 |
| 231 B | 480 | 1 | 0.5 | 5 (from 13:40) | 64 |
| 231 C | 480 | 1 | 0.25 | 5 (from 13:40) | 53 |
| 231 D | 480 | 1 | 0.5 | 5 (from 13:40) | 62 |
| 231 Lipovec | 480 | 1 | 0.25 | 5 (from 13:40) | 45 |
| 222 + 231 | 480 | 1 | 0.5 | 5 (from 13:40) | 29 |
| 232 | 480 | 2 | 1 | 4.5 (from 13:40) | 39 |
| 232 Niva | 480 | 1 | 0.25 | 4.5 (from 13:40) | 45 |
| 232 Drahany | 480 | 1 | 0.25 | 4.5 (from 13:40) | 53 |
| 232 Lipovec | 480 | 1 | 0.25 | 4.5 (from 13:40) | 36 |
| 233 | 480 | 2 | 0.75 | 4 (from 14:10) | 46 |
| 234 | 480 | 3 | 1 | 8 (from 13:20) | 37 |
| 234 B | 480 | 1 | 0.5 | 8 (from 13:20) | 36 |
| 234 C | 480 | 3 | 1.75 | 8 (from 13:20) | 36 |
| 235 | 480 | 1 | 0.25 | 5.5 (from 14:10) | 58 |
| 235 B | 480 | 1 | 0.25 | 5.5 (from 14:10) | 58 |
| 235 C | 480 | 1 | 0.25 | 5.5 (from 14:10) | 65 |
| 224 + 222 + 235 | 480 | 1 | 0.62 | 5.5 (from 14:10) | 61 |
| 222 + 235 Lysice | 480 | 1 | 0.38 | 5.5 (from 14:10) | 33 |
| 235 + 313 | 480 | 1 | 0.38 | 5.5 (from 14:10) | 45 |
| 240 | 480 | 1 | 0.75 | 3.5 (from 13:20) | 40 |
| 240 B | 480 | 1 | 0.75 | 3.5 (from 13:20) | 38 |
| 250 + 301 B1 | 480 | 1 | 0.75 | 3.5 (from 15:00) | 110 |
| 250 + 301 B2 | 480 | 1 | 0.75 | 3.5 (from 15:00) | 38 |
| 301 + 250 B3 | 480 | 1 | 0.38 | 3.5 (from 15:00) | 63 |
| 250 + 301 B4 | 480 | 1 | 1 | 3.5 (from 15:00) | 48 |
| 301 + 250 B5 | 480 | 1 | 0.5 | 3.5 (from 15:00) | 40 |
| 301 + 250 B6 | 480 | 1 | 0.38 | 3.5 (from 15:00) | 54 |
| 250 + 301 B7 | 480 | 1 | 0.38 | 3.5 (from 15:00) | 52 |
| 250 + 301 B8 | 480 | 1 | 0.75 | 3.5 (from 15:00) | 37 |
| 301 | 480 | 3 | 1.5 | 8.5 (from 13:50) | 50 |
| 301 Olešnice | 480 | 2 | 0.75 | 8.5 (from 13:50) | 67 |
| 301 Rovečné | 480 | 1 | 0.25 | 8.5 (from 13:50) | 103 |
| 301 Bystré | 480 | 1 | 0.25 | 8.5 (from 13:50) | 103 |
| 251 | 480 | 2 | 0.75 | 5.5 (from 13:10) | 45 |
| 251 B | 480 | 1 | 0.25 | 5.5 (from 13:10) | 50 |
| 291 + 251 + 257 + 301 + 250 + 251 | 480 | 1 | 1 | 5.5 (from 13:10) | 45 |
| 251 + 291 | 480 | 1 | 0.5 | 5.5 (from 13:10) | 46 |
| 251 + 277 | 480 | 1 | 0.5 | 5.5 (from 13:10) | 29 |
| 251 + 277 Nové Sady | 480 | 1 | 0.5 | 5.5 (from 13:10) | 21 |
| 252 | 480 | 1 | 0.38 | 0.5 (from 13:10) | 28 |
| 253 | 480 | 2 | 1.75 | 2.5 (from 15:40) | 41 |
| 254 | 480 | 1 | 0.5 | 3.5 (from 13:50) | 30 |
| 254 Třebětín | 480 | 1 | 0.5 | 3.5 (from 13:50) | 46 |
| 254 Třebětín B | 480 | 1 | 0.88 | 3.5 (from 13:50) | 40 |
| 254 + 255 | 480 | 1 | 0.5 | 3.5 (from 13:50) | 43 |
| 255 | 480 | 1 | 0.62 | 3.5 (from 13:00) | 31 |
| 255 B | 480 | 1 | 0.75 | 3.5 (from 13:00) | 27 |
| 255 C | 480 | 1 | 0.38 | 3.5 (from 13:00) | 27 |
| 256 | 480 | 3 | 1.25 | 5 (from 13:30) | 59 |
| 256 Rozseč | 480 | 2 | 0.25 | 5 (from 13:30) | 58 |
| 257 | 480 | 1 | 0.38 | 5.5 (from 13:00) | 66 |
| 257 B | 480 | 1 | 0.62 | 5.5 (from 13:00) | 84 |
| 257 C | 480 | 1 | 0.38 | 5.5 (from 13:00) | 80 |
| 257 D | 480 | 1 | 0.38 | 5.5 (from 13:00) | 82 |
| 257 E | 480 | 1 | 0.38 | 5.5 (from 13:00) | 50 |
| 257 F | 480 | 1 | 0.62 | 5.5 (from 13:00) | 103 |
| 257 G | 480 | 1 | 0.25 | 5.5 (from 13:00) | 73 |
| 301 + 257 | 480 | 1 | 0.38 | 5.5 (from 13:00) | 77 |
| 258 | 480 | 1 | 1 | 3 (from 14:00) | 14 |
| 250 + 258 | 480 | 1 | 0.5 | 3 (from 14:00) | 23 |
| 259 | 480 | 1 | 0.75 | 2 (from 13:20) | 13 |
| 259 Doubravice | 480 | 1 | 0.25 | 2 (from 13:20) | 24 |
| 259 + 250 + 258 | 480 | 1 | 0.62 | 2 (from 13:20) | 19 |
| 260 | 480 | 2 | 0.75 | 2.5 (from 14:40) | 34 |
| 260 Lipovec | 480 | 1 | 0.25 | 2.5 (from 14:40) | 47 |
| 262 | 480 | 1 | 0.75 | 3.5 (from 13:20) | 36 |
| 262 B | 480 | 1 | 0.25 | 3.5 (from 13:20) | 35 |
| 262 C | 480 | 1 | 0.25 | 3.5 (from 13:20) | 35 |
| 961 | 480 | 1 | 0.5 | 3.5 (from 13:20) | 44 |
| 961 Prostějov | 480 | 1 | 0.5 | 3.5 (from 13:20) | 98 |
| 271 | 480 | 1 | 0.75 | 2 (from 13:00) | 52 |
| 271 B | 480 | 1 | 0.62 | 2 (from 13:00) | 46 |
| 272 | 480 | 1 | 0.75 | 2.5 (from 13:00) | 51 |
| 272 B | 480 | 1 | 0.75 | 2.5 (from 13:00) | 48 |
| 273 | 480 | 2 | 1.25 | 2 (from 13:30) | 28 |
| 274 | 480 | 2 | 1.25 | 2.5 (from 13:00) | 29 |
| 275 | 480 | 1 | 0.75 | 2.5 (from 15:10) | 40 |
| 275 B | 480 | 1 | 0.5 | 2.5 (from 15:10) | 37 |
| 276 | 480 | 1 | 0.25 | 2.5 (from 13:10) | 23 |
| 276 Hluboké | 480 | 1 | 0.5 | 2.5 (from 13:10) | 42 |
| 277 Kořenec | 480 | 1 | 0.25 | 3 (from 13:30) | 44 |
| 277 Horní Štěpánov | 480 | 1 | 0.25 | 3 (from 13:30) | 48 |
| 277 Šebetov | 480 | 1 | 0.25 | 3 (from 13:30) | 29 |
| 290 | 480 | 2 | 1.25 | 3 (from 14:20) | 29 |
| 245 | 480 | 1 | 0.75 | 1.5 (from 14:20) | 12 |
| 313 | 480 | 2 | 1.5 | 2 (from 13:00) | 56 |
| 157 Adamov | 480 | 1 | 1 | 7 (from 13:00) | 43 |
| 157 | 480 | 1 | 1 | 7 (from 13:00) | 46 |
| 157 B | 480 | 1 | 0.88 | 7 (from 13:00) | 43 |
| 157 Křtiny | 480 | 1 | 0.5 | 7 (from 13:00) | 39 |
| 201 | 60 | 2 | 2 | 8 (from 14:10) | 51 |
| 201 :39 | 480 | 2 | 1 | 8 (from 14:10) | 51 |
| 201 Křtiny | 480 | 3 | 1 | 8 (from 14:10) | 40 |

## Line by line

### 215 Adamov III - Železniční stanice - Horka

Adamov town line, 14 minutes each way, really III točna :46 and :14 – :25, Horka :45 and :10 – :15: every 30, III točna :16 / :46 and Horka :13 / :43, 2 buses as in reality (review 18 Dec: the two per-bus lines of the first design, 2 buses, are now one line). Step 4: III :16 / :46 has 8 of 12 afternoon trips exact and 11 within 3 min; at Horka only :13 / :43 passes the 80 % rule (11 of 12 within 3; :15 / :45 has 6 exact but only 8 within 3). Two slots are approximate and named on the card: III točna 13:16 stands for the 13:25 (9 min) and Horka 15:43 for the 15:54 (11 min); they are the only ghost slots of the sheet. The Step 4 audit flags the Horka leg EMPTY because its 2-hour window (15:43 – 17:13) holds the 15:43 slot; over the afternoon it passes.

- **215**, every 30, 2 buses, window 15:30-17:30
  - Adamov, III točna → Adamov, Horka točna: ok; slots 15:46 16:16 16:46 17:16, real 15:46 16:14 16:46 17:16; exact / within 3 / all 10 / 15 / 26; 14 min; typed 15
  - Adamov, Horka točna → Adamov, III točna: EMPTY; slots 15:43(-) 16:13 16:43 17:13, real 15:54 16:14 16:45 17:10; exact / within 3 / all 1 / 15 / 27; 14 min; typed 12

### 221 Písečná, penzion – Autobusové stanoviště – Okružní

Exact every 60 all day: Okružní :00, Písečná, penzion :29 with a 0-minute turn (lay 0). Every slot 13:00-19:00 is a real trip. 1 bus, as in reality.

- **221**, every 60, 1 bus, window 15:30-17:30
  - Blansko, Okružní → Blansko, Písečná penzion: ok; slots 16:00 17:00, real 16:00 17:00; exact / within 3 / all 12 / 12 / 15; 29 min; typed 59
  - Blansko, Písečná penzion → Blansko, Okružní: ok; slots 16:29 17:29, real 16:29 17:29; exact / within 3 / all 10 / 14 / 14; 27 min; typed 28

### 222 Starohraběcí huť - Autobusové stanoviště - Sever - Horní Lhota - Autobusové stanoviště

From 15:03 exactly hourly bus station :03 → Zborovce :30, back :31; typed on these real minutes (every 480, 5 each way) so that no slot falls into the 13:00-15:00 shift-trip period, when the bus runs other loops. Three shift trips are through buses (blocks 222/129 → 235/124, 222/143 → 231/121, 222/161 → 235/14), typed on 235 and 231. FEWER both ways: the window holds the shift trips read at the same points (a counting artefact). Passing check EACH WAY at Blansko, pošta: those shift trips (13:30, 14:05, 14:08, 14:17 in, 13:45, 14:49 out), no repeating minute, stops on 222, 226 and 235.

- **222**, every 480, 1 bus, window 13:10-15:10
  - Blansko, autobusové stanoviště → Blansko, Zborovce: FEWER; slots 15:03, real 13:40 13:45 14:16 14:49 15:03; exact / within 3 / all 9 / 9 / 23; 27 min; typed 2 62 122 362 422
  - Blansko, Zborovce → Blansko, autobusové stanoviště: FEWER; slots no slot, real 13:30 14:25 14:43 15:09; exact / within 3 / all 9 / 11 / 22; 24 min; typed 30 90 150 390 450

### 223 Klepačov, točna - Autobusové stanoviště - Sever - Těchov

Těchov rounds until 15:01 and Obůrka rounds from 16:36, each: bus station :36 → far end → back to the bus station, a stand of about 15 minutes (the trip's own stand) → Klepačov :45 → bus station. One circuit every 480 on the real minutes, the stand typed at its real departure (bus station → Klepačov 13:36, 14:36, 15:36 and 17:36, 18:36, 19:36); each bus runs a Těchov round and later an Obůrka round. The stand is in the middle of a trip, so it is a timing point: typed real − 60 (276, 336, 396 and 36, 96, 156), not − 61 (review 18 Dec; `tp` in set_lines.py, applied by scripts/05c_timing.py after 05_schedule, which types every leg of this sheet as a loop). 3 buses (reality 2: the model bus waits from 15:54 to 16:36). The 15:05-16:54 round the other way is off the pattern; its stops are on the line.

- **223**, every 480, 3 buses, window 15:30-17:30
  - Blansko, autobusové stanoviště → Blansko, Těchov: ok; slots no slot, real 15:37; exact / within 3 / all 3 / 4 / 10; 24 min; typed 215 280 336
  - Blansko, Těchov → Blansko, autobusové stanoviště: ok; slots no slot, real 16:01; exact / within 3 / all 4 / 4 / 11; 31 min; typed 239 304 360
  - Blansko, autobusové stanoviště → Blansko, Klepačov, točna: ok; slots 15:36, real 15:36 16:36; exact / within 3 / all 3 / 4 / 10; 9 min; typed 276 336 396
  - Blansko, Klepačov, točna → Blansko, autobusové stanoviště: ok; slots 15:45, real 15:45 16:45; exact / within 3 / all 4 / 4 / 11; 9 min; typed 284 344 404
  - Blansko, autobusové stanoviště → Blansko, Obůrka: ok; slots 16:36, real 15:37 16:36; exact / within 3 / all 3 / 4 / 13; 19 min; typed 35 98 455
  - Blansko, Obůrka → Blansko, autobusové stanoviště: ok; slots 17:04, real 16:04 17:04; exact / within 3 / all 4 / 4 / 15; 19 min; typed 3 60 120
  - Blansko, autobusové stanoviště → Blansko, Klepačov, točna: ok; slots no slot, real none; exact / within 3 / all 4 / 4 / 4; 9 min; typed 36 96 156
  - Blansko, Klepačov, točna → Blansko, autobusové stanoviště: ok; slots no slot, real none; exact / within 3 / all 4 / 4 / 4; 9 min; typed 44 104 164

### 226 Skalní Mlýn - Autobusové stanoviště - Češkovice - Obůrka

Two rounds, 14:05 / 14:21 and 15:20 / 15:35: exact every 480 with two slots, 1 bus. Skalní Mlýn and přehrada have no other bus.

- **226**, every 480, 1 bus, window 14:00-16:00
  - Blansko, autobusové stanoviště → Blansko, Skalní Mlýn: ok; slots 14:05 15:20, real 14:05 15:20; exact / within 3 / all 2 / 2 / 3; 10 min; typed 304 379
  - Blansko, Skalní Mlýn → Blansko, autobusové stanoviště: ok; slots 14:21 15:35, real 14:21 15:35; exact / within 3 / all 2 / 2 / 3; 10 min; typed 320 394

### 152 Blansko - Lipůvka - Kuřim

Three buses along the 28 Sep feed's vehicle chains, the same trips on 15 Dec (review 18 Dec; before: the joint line 152 + 224 every 480, 2 buses, plus three per-bus 152 lines, 3 buses, two of them against the feed). 152 + 224: Blansko 13:30 → Kuřim → 14:05 (152/19 → 152/22) → as 224 at 14:36 to Hořice and back 15:00 (block 152/22 → 224/63, then 224/63 → 224/66) → as 152 at 15:30 to Kuřim and back 16:00 (152/25 → 152/28, feed). 152 + 224 B: Blansko 12:30 → 13:35 → 14:30 → 15:00 (152/17 → 20 → 23 → 26) → as 224 at 15:36 and back 16:00 (block 152/26 → 224/65 → 224/68) → as 152 at 16:20 and back 17:00 (152/27 → 152/30, feed). 152: Blansko 14:00 → 14:35 (15:04) → 17:20 → 18:02 (152/21 → 24 → 29 → 32, feed) → 19:00 → 20:30 (152/33 → 152/34, feed). The 224 → 152 turns at the bus station (15:13 → 15:30, 16:13 → 16:20) have no feed link: they are the switching turns the first design kept (the bus station is where 224 only arrives and 152 only leaves), now with the feed's own 152 trips after them; 152/32 → 152/33 (18:35 → 19:00) is assumed. Each closes at the bus station, no empty run. With the 224 line (1 bus) the four buses run every 152 and 224 trip 13:00-19:00. Named, not joined: the 152 bus at Blansko 15:04 – 17:20 probably runs 233 15:11 to Němčice and back 16:42 (inferred: buses 7E83683 and 7E71208 are on 152 course 2 and 233 course 1 every day 1-11 Dec in the seznam-autobusu records, but the records do not say which 152 trips course 2 is); joining saves no bus, so the lines stay apart.

- **152 + 224**, every 480, 1 bus, window 13:30-15:30
  - Blansko, autobusové stanoviště → Kuřim, železniční stanice: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 1; 28 min; typed 269
  - Kuřim, železniční stanice → Blansko, autobusové stanoviště: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 1; 29 min; typed 304
  - Blansko, autobusové stanoviště → Blansko, Hořice: ok; slots 14:36, real 14:36; exact / within 3 / all 1 / 1 / 1; 12 min; typed 335
  - Blansko, Hořice → Blansko, autobusové stanoviště: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 1; 13 min; typed 359
  - Blansko, autobusové stanoviště → Kuřim, železniční stanice: ok; slots 15:30, real 15:30; exact / within 3 / all 1 / 1 / 1; 28 min; typed 389
  - Kuřim, železniční stanice → Blansko, autobusové stanoviště: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 1; 29 min; typed 419
- **152 + 224 B**, every 480, 1 bus, window 13:30-15:30
  - Blansko, autobusové stanoviště → Kuřim, železniční stanice: ok; slots 12:30, real 12:30; exact / within 3 / all 1 / 1 / 1; 28 min; typed 209
  - Kuřim, železniční stanice → Blansko, autobusové stanoviště: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 1 / 1; 29 min; typed 274
  - Blansko, autobusové stanoviště → Kuřim, železniční stanice: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 1; 28 min; typed 329
  - Kuřim, železniční stanice → Blansko, autobusové stanoviště: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 1; 29 min; typed 359
  - Blansko, autobusové stanoviště → Blansko, Hořice: ok; slots 15:36, real 15:36; exact / within 3 / all 1 / 1 / 1; 12 min; typed 395
  - Blansko, Hořice → Blansko, autobusové stanoviště: ok; slots 16:00, real 16:00; exact / within 3 / all 1 / 1 / 1; 13 min; typed 419
  - Blansko, autobusové stanoviště → Kuřim, železniční stanice: ok; slots 16:20, real 16:20; exact / within 3 / all 1 / 1 / 1; 28 min; typed 439
  - Kuřim, železniční stanice → Blansko, autobusové stanoviště: ok; slots 17:00, real 17:00; exact / within 3 / all 1 / 1 / 1; 29 min; typed 479
- **152**, every 480, 1 bus, window 13:30-15:30
  - Blansko, autobusové stanoviště → Kuřim, železniční stanice: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 1; 28 min; typed 299
  - Kuřim, železniční stanice → Blansko, autobusové stanoviště: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 29 min; typed 334
  - Blansko, autobusové stanoviště → Kuřim, železniční stanice: ok; slots 17:20, real 17:20; exact / within 3 / all 1 / 1 / 1; 30 min; typed 19
  - Kuřim, železniční stanice → Blansko, autobusové stanoviště: ok; slots 18:02, real 18:02; exact / within 3 / all 1 / 1 / 1; 33 min; typed 61
  - Blansko, autobusové stanoviště → Kuřim, železniční stanice: ok; slots 19:00, real 19:00; exact / within 3 / all 1 / 1 / 1; 28 min; typed 119
  - Kuřim, železniční stanice → Blansko, autobusové stanoviště: ok; slots 20:30, real 20:30; exact / within 3 / all 1 / 1 / 1; 29 min; typed 209

### 224 Blansko,,aut.st. - Blansko,Olešná - Blansko,Hořice

Hourly Blansko – Hořice :36 / :00 until 16:00, then 17:06 / 17:30 and 18:36 / 19:00. 14:36 and 15:36 are 152 through buses (card 152); 12:36 / 13:00 is the start of the through line 224 + 222 + 235 (card 235). The rest (13:36 / 14:00, 17:06 / 17:30, 18:36 / 19:00) every 480 on the real minutes, 1 bus.

- **224**, every 480, 1 bus, window 15:30-17:30
  - Blansko, autobusové stanoviště → Blansko, Hořice: ok; slots 17:06, real 17:06; exact / within 3 / all 5 / 5 / 9; 12 min; typed 5 95 275
  - Blansko, Hořice → Blansko, autobusové stanoviště: ok; slots no slot, real none; exact / within 3 / all 5 / 5 / 10; 13 min; typed 29 119 299

### 230 Blansko - Olomučany

One bus, 10 minutes each way, five rounds at no repeating minute (13:40, 14:40, 15:15, 16:15, 17:43 / 14:09, 14:50, 15:25, 16:40, 18:09). Exact every 480 with five slots each way, the 14:50 leaving Olomučany on arrival as in the timetable. 1 bus. Where the 14:50 bus goes next is unsettled (review 18 Dec): two trips leave Blansko at 16:15 (230/49 and 231/103) and only the 29-30 Oct service of the 28 Sep feed has a wait there, so next_trip.json no longer pairs it with 231.

- **230**, every 480, 1 bus, window 13:40-15:40
  - Blansko, autobusové stanoviště → Olomučany, točna: ok; slots 13:40 14:40 15:15, real 13:40 14:40 15:15; exact / within 3 / all 6 / 8 / 12; 10 min; typed 42 279 339 374 434
  - Olomučany, točna → Blansko, autobusové stanoviště: ok; slots 14:09 14:50 15:25, real 14:09 14:50 15:25; exact / within 3 / all 5 / 7 / 12; 11 min; typed 68 308 349 384 459

### 231 Blansko - Jedovnice - Studnice

Blansko 12:43, 13:43, 14:41, 14:43, 15:47, 16:43, 17:43 and Studnice 12:22, 13:29, 14:22, 15:20, 16:22, 18:22; the roads differ (Rudice, Vilémovice and Krasová on some trips, Rozstání village and Lipovec, točna only on the 14:43, Lipovec, škola only on the 15:20, the short road by Kotvrdovice on the 14:41). Four buses, each a Simutrans line on its own trips along the feed (review 18 Dec: the first design's chains 36 → 33 and 40 → 57 went against it): 12:22 from Studnice → 14:43 → 16:22 → 17:43 (231/36 → 57 assumed, then 57 → 50 → 47 feed); 12:43 → 14:22 → 15:47 → 18:22 (29 → 44 feed, 44 → 43 assumed, 43 → 52 feed); 13:43 → 15:20 → 16:43 → 20:18 (33 → 48 → 45 → 54 feed); 13:29 from Studnice → 14:41 (40 → 37 feed). Every line closes where it starts. Asked for a core interval: one every-480 line on the real minutes (6 each way) needs 3 buses but types five slots on another road and leaves Rozstání, křižovatka Baldovec, obchod, čekárna Na stráni and Lipovec, škola without a bus (only the 14:43 and 15:20 serve them); a line for those two trips costs 2 more (counted with slot_need), so the per-bus form is the cheapest that types every road right: 4 buses (first design 3, with two links against the feed). 18:43 is the bus going home to Studnice. Lipovec, točna: 15:39 out, 17:32 back (the same bus). 16:15 to Lipovec off the pattern. Krasová: 222 + 231 through line.

- **231**, every 480, 1 bus, window 14:20-16:20
  - Studnice → Blansko, autobusové stanoviště: ok; slots 12:22, real 12:22; exact / within 3 / all 1 / 1 / 1; 60 min; typed 201
  - Blansko, autobusové stanoviště → Studnice: ok; slots 14:43, real 14:43; exact / within 3 / all 1 / 1 / 1; 60 min; typed 342
  - Studnice → Blansko, autobusové stanoviště: ok; slots 16:22, real 16:22; exact / within 3 / all 1 / 1 / 1; 60 min; typed 441
  - Blansko, autobusové stanoviště → Studnice: ok; slots 17:43, real 17:43; exact / within 3 / all 1 / 1 / 1; 54 min; typed 42
- **231 B**, every 480, 1 bus, window 14:20-16:20
  - Blansko, autobusové stanoviště → Studnice: ok; slots 12:43, real 12:43; exact / within 3 / all 1 / 1 / 1; 64 min; typed 222
  - Studnice → Blansko, autobusové stanoviště: ok; slots 14:22, real 14:22; exact / within 3 / all 1 / 1 / 1; 60 min; typed 321
  - Blansko, autobusové stanoviště → Studnice: ok; slots 15:47, real 15:47; exact / within 3 / all 1 / 1 / 1; 43 min; typed 406
  - Studnice → Blansko, autobusové stanoviště: ok; slots 18:22, real 18:22; exact / within 3 / all 1 / 1 / 1; 60 min; typed 81
- **231 C**, every 480, 1 bus, window 14:20-16:20
  - Studnice → Blansko, autobusové stanoviště: ok; slots 13:29, real 13:29; exact / within 3 / all 1 / 1 / 1; 53 min; typed 268
  - Blansko, autobusové stanoviště → Studnice: ok; slots 14:41, real 14:41; exact / within 3 / all 1 / 1 / 1; 36 min; typed 340
- **231 D**, every 480, 1 bus, window 14:20-16:20
  - Blansko, autobusové stanoviště → Studnice: ok; slots 13:43, real 13:43; exact / within 3 / all 1 / 1 / 1; 58 min; typed 282
  - Studnice → Blansko, autobusové stanoviště: ok; slots 15:20, real 15:20; exact / within 3 / all 1 / 1 / 1; 62 min; typed 379
  - Blansko, autobusové stanoviště → Studnice: ok; slots 16:43, real 16:43; exact / within 3 / all 1 / 1 / 1; 54 min; typed 462
  - Studnice → Blansko, autobusové stanoviště: ok; slots 20:18, real 20:18; exact / within 3 / all 1 / 1 / 1; 59 min; typed 197
- **231 Lipovec**, every 480, 1 bus, window 14:20-16:20
  - Blansko, autobusové stanoviště → Lipovec, točna: ok; slots 15:39, real 15:39 16:15; exact / within 3 / all 1 / 1 / 3; 44 min; typed 398
  - Lipovec, točna → Blansko, autobusové stanoviště: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 45 min; typed 31
- **222 + 231**, every 480, 1 bus, window 14:20-16:20
  - Blansko, Zborovce → Blansko, autobusové stanoviště: ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 1; 9 min; typed 309
  - Blansko, autobusové stanoviště → Krasová: not timed (numbered 231 from here, the real 14:19)
  - Krasová → Blansko, autobusové stanoviště: ok; slots 15:19, real 15:19; exact / within 3 / all 1 / 1 / 1; 24 min; typed 378
  - Blansko, autobusové stanoviště → Blansko, Zborovce: not timed (empty, no stops on the way)

### 232 Blansko – Ostrov u Macochy – Vysočany – Drahany – Bousín

Vysočany: Blansko 14:40, 15:40, 16:40, 17:40 / Vysočany 13:41, 15:44, 16:44, 18:41 as one line every 480 on the real minutes, 2 buses as before (review 18 Dec: the two per-bus lines became one). Stops of the 16:40 / 17:40 (by Holštejn); approximate road, named on the card: the 14:40 also calls at Ostrov u Macochy, léčebna (on 232 Niva), the 15:40 skips Holštejn. Niva (13:40 / 14:38), Drahany (14:11 out; back as the 12:25 from Bousín) and Lipovec (13:40 / 14:18) are their own every-480 lines, one round each. 12:40 and the Ostrov short (15:10 / 15:31) are off the pattern. The Step 4 audit flags the Blansko leg FEWER: its window also holds the Niva, Lipovec and Drahany departures (13:40, 14:11), typed on their own lines.

- **232**, every 480, 2 buses, window 13:40-15:40
  - Blansko, autobusové stanoviště → Vysočany: FEWER; slots 14:40, real 13:40 14:11 14:40; exact / within 3 / all 4 / 5 / 13; 37 min; typed 39 339 399 459
  - Vysočany → Blansko, autobusové stanoviště: ok; slots 13:41, real 13:41 14:44; exact / within 3 / all 5 / 7 / 12; 39 min; typed 100 280 403 463
- **232 Niva**, every 480, 1 bus, window 13:40-15:40
  - Blansko, autobusové stanoviště → Niva, čekárna: ok; slots 13:40, real 13:40 14:11; exact / within 3 / all 1 / 1 / 5; 44 min; typed 279
  - Niva, čekárna → Blansko, autobusové stanoviště: ok; slots 14:38, real 14:38; exact / within 3 / all 1 / 1 / 4; 45 min; typed 337
- **232 Drahany**, every 480, 1 bus, window 13:40-15:40
  - Blansko, autobusové stanoviště → Drahany: ok; slots 14:11, real 14:11; exact / within 3 / all 2 / 2 / 3; 49 min; typed 310
  - Drahany → Blansko, autobusové stanoviště: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 53 min; typed 209
- **232 Lipovec**, every 480, 1 bus, window 13:40-15:40
  - Blansko, autobusové stanoviště → Lipovec: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 2; 32 min; typed 279
  - Lipovec → Blansko, autobusové stanoviště: ok; slots 14:18, real 14:18; exact / within 3 / all 1 / 1 / 2; 36 min; typed 317

### 233 Blansko - Sloup - Ludíkov - Benešov

Blansko – Žďárná every 480 on the real minutes 13:39, 14:39, 16:39 / 14:32, 15:32, 17:32 (each bus a round trip), exact both ways. The Benešov (15:39, 18:39, back 13:23), Sloup (14:35 / 15:18, 17:39) and Němčice (15:11 / 16:05) trips are off the pattern: every stop is on this line, 262 and 961 (Step 8). The first design read 233 at Sloup every 60, which left ghost slots and failed Step 4 both ways. The 15:11 / 16:05 is probably the 152 bus at Blansko 15:04-17:20 (card 152; inferred, see 152).

- **233**, every 480, 2 buses, window 14:30-16:30
  - Blansko, autobusové stanoviště → Žďárná, škola: ok; slots 14:39, real 14:39; exact / within 3 / all 3 / 3 / 4; 46 min; typed 278 338 458
  - Žďárná, škola → Blansko, autobusové stanoviště: ok; slots 14:32 15:32, real 14:32 15:32; exact / within 3 / all 3 / 3 / 5; 46 min; typed 31 331 391

### 234 Boskovice - Rájec-Jestřebí - Blansko

Every 30 from Blansko 12:25-16:55 (by the poliklinika at :25, by Svitavská at :55, more at school time) and every 15-30 from Boskovice 12:53-16:23, then 17:25, 18:25 / 17:27, 18:53. Review 18 Dec asked for an every-60 core plus every-480 lines for the :55 / :53 and school extras instead of eight per-bus lines (8 buses). An every-60 core does not fit: from Boskovice nothing leaves 17:28-18:52 (an 18:27 slot would be a ghost), and the 17:25 and 18:25 go by Svitavská, not the poliklinika. So three lines on the real minutes, read at the Boskovice bus station (the trips from or to 17. listopadu and the hospital are typed to and from the bus station; those stops are on 250, 253, 254, 255): 234, the hourly :25 by the poliklinika 13:23-16:25 (the only road difference in the line), back 14:17, 14:27, 15:27, 18:57, 3 buses; 234 B, by Svitavská 14:55 and 17:25, back 14:12 and 16:27, 1 bus; 234 C, by Svitavská 12:55, 13:55, 14:10, 14:40, 15:55, 16:55, 18:25, back 12:57, 13:27, 13:57, 14:42, 14:57, 15:57, 17:27, 3 buses. The back trips all take one road, so they were shared out to need the fewest buses (searched over every split with the pipeline's slot_need): 7 buses, one fewer than per bus. Every stop list is exact. Off the pattern: Boskovice 13:38 (its bus goes on as the 14:32 to Rájec), Blansko 12:25, the Rájec-Jestřebí shorts. Passing check EACH WAY at 17. listopadu: the trips that start or end there are typed from or to the bus station. The reviewer's simulation lets two buses take one slot, so it reports some back slots (13:27, 14:27) as never reached; the fork gives each slot to one vehicle (fork-schedule.md), and slot_need counts the buses that way.

- **234**, every 480, 3 buses, window 13:30-15:30
  - Blansko, autobusové stanoviště → Boskovice, autobusové stanoviště: ok; slots 14:25 15:25, real 14:25 15:25; exact / within 3 / all 6 / 8 / 8; 37 min; typed 262 324 384 444
  - Boskovice, autobusové stanoviště → Blansko, autobusové stanoviště: ok; slots 14:17 14:27 15:27, real 14:17 14:27 15:27; exact / within 3 / all 6 / 6 / 9; 36 min; typed 116 316 326 386
- **234 B**, every 480, 1 bus, window 13:30-15:30
  - Blansko, autobusové stanoviště → Boskovice, autobusové stanoviště: ok; slots 14:55, real 14:55; exact / within 3 / all 4 / 4 / 6; 35 min; typed 24 354
  - Boskovice, autobusové stanoviště → Blansko, autobusové stanoviště: ok; slots 14:12, real 14:12; exact / within 3 / all 3 / 3 / 4; 36 min; typed 311 446
- **234 C**, every 480, 3 buses, window 13:30-15:30
  - Blansko, autobusové stanoviště → Boskovice, autobusové stanoviště: ok; slots 13:55 14:10 14:40, real 13:55 14:10 14:40; exact / within 3 / all 9 / 11 / 15; 35 min; typed 84 234 294 309 339 414 474
  - Boskovice, autobusové stanoviště → Blansko, autobusové stanoviště: ok; slots 13:57 14:42 14:57, real 13:42 13:57 14:42 14:57; exact / within 3 / all 11 / 11 / 15; 36 min; typed 26 236 266 296 341 356 416

### 235 Lomnice - Brťov-Jeneč - Žernovník - Černá Hora - Bořitov - Rájec-Jestřebí - Spešov - Blansko

Blansko 14:25, 15:25, 16:25 / Lomnice 15:36, 16:36, 18:30, typed by real bus (each bus out and back; 16:25 and 18:30 by Lubě). The 14:36 from Lomnice, škola closes the through line 224 + 222 + 235 (Blansko 12:36 to Hořice, 13:00 back, on as 222 at 13:16 and 235 at 13:30 to Lomnice, škola, back 14:36 to Blansko; blocks 224/6 → 222/129 → 235/124 and the bus's next departure 235/123), so no departure at Lomnice is doubled. The 18:25 is the bus that stays at Lomnice. Through lines also 222 + 235 Lysice (block 222/161 → 235/14) and 235 + 313 (block 235/24 → 313/103), closed by empty runs (as long as the way out). Passing check EACH WAY at Spešov: shorts to Černá Hora and Rašov (12:34, 13:45, 14:32, 14:55), no repeating minute, stops on the line.

- **235**, every 480, 1 bus, window 14:20-16:20
  - Blansko, autobusové stanoviště → Lomnice, náměstí: ok; slots 14:25, real 14:25; exact / within 3 / all 1 / 1 / 1; 58 min; typed 324
  - Lomnice, náměstí → Blansko, autobusové stanoviště: ok; slots 15:36, real 15:36; exact / within 3 / all 1 / 1 / 1; 57 min; typed 395
- **235 B**, every 480, 1 bus, window 14:20-16:20
  - Blansko, autobusové stanoviště → Lomnice, náměstí: ok; slots 15:25, real 15:25; exact / within 3 / all 1 / 1 / 1; 58 min; typed 384
  - Lomnice, náměstí → Blansko, autobusové stanoviště: ok; slots 16:36, real 16:36; exact / within 3 / all 1 / 1 / 1; 57 min; typed 455
- **235 C**, every 480, 1 bus, window 14:20-16:20
  - Blansko, autobusové stanoviště → Lomnice, náměstí: ok; slots 16:25, real 16:25; exact / within 3 / all 1 / 1 / 1; 65 min; typed 444
  - Lomnice, náměstí → Blansko, autobusové stanoviště: ok; slots 18:30, real 18:30; exact / within 3 / all 1 / 1 / 1; 63 min; typed 89
- **224 + 222 + 235**, every 480, 1 bus, window 14:20-16:20
  - Blansko, autobusové stanoviště → Blansko, Hořice: ok; slots 12:36, real 12:36; exact / within 3 / all 1 / 1 / 1; 12 min; typed 215
  - Blansko, Hořice → Blansko, autobusové stanoviště: ok; slots 13:00, real 13:00; exact / within 3 / all 1 / 1 / 1; 13 min; typed 239
  - Blansko, autobusové stanoviště → Blansko, průmyslová zóna - jih: ok; slots 13:16, real 13:16; exact / within 3 / all 1 / 1 / 1; 12 min; typed 255
  - Blansko, průmyslová zóna - jih → Lomnice, škola: ok; slots 13:30, real 13:30; exact / within 3 / all 1 / 1 / 1; 61 min; typed 269
  - Lomnice, škola → Blansko, autobusové stanoviště: ok; slots 14:36, real 14:36; exact / within 3 / all 1 / 1 / 1; 57 min; typed 335
- **222 + 235 Lysice**, every 480, 1 bus, window 14:20-16:20
  - Blansko, autobusové stanoviště → Blansko, průmyslová zóna - jih: ok; slots 14:11, real 14:11; exact / within 3 / all 1 / 1 / 1; 10 min; typed 310
  - Blansko, průmyslová zóna - jih → Lysice, pohostinství: not timed (numbered 235 from here, the real 14:21)
  - Lysice, pohostinství → Blansko, autobusové stanoviště: not timed (empty, no stops on the way)
- **235 + 313**, every 480, 1 bus, window 14:20-16:20
  - Blansko, autobusové stanoviště → Žernovník, obecní úřad: ok; slots 17:25, real 17:25; exact / within 3 / all 1 / 1 / 1; 36 min; typed 24
  - Žernovník, obecní úřad → Újezd u Černé Hory: not timed (numbered 313 from here, the real 18:01)
  - Újezd u Černé Hory → Blansko, autobusové stanoviště: not timed (empty, no stops on the way)

### 240 Rájec-Jestřebí - Petrovice - Sloup

One bus with short and long rounds (Kuničky, Karolín) at no repeating minute and a second with the Kuničky round: two lines on their own trips along the feed (review 18 Dec: the 24 → 29 link of the first design went against it). 240: Sloup 13:36 → Rájec 14:29 to Kuničky → 15:00 back → 15:46 → 16:41 → 17:44 to Sloup (240/24 → 25 → 30, the 28 Sep feed's next departures, 2 minutes different on 15 Dec; then 30 → 29 → 34 → 33); 240 B: Rájec 13:44 → 14:19 → 14:46 → 15:19 → 16:44 → 17:51 back to Rájec (all feed). Each closes where it starts; 2 buses as before, and the Kuničky round 14:29 / 15:00 is now typed.

- **240**, every 480, 1 bus, window 13:30-15:30
  - Sloup → Rájec-Jestřebí, železniční stanice: ok; slots 13:36, real 13:36; exact / within 3 / all 1 / 1 / 1; 40 min; typed 275
  - Rájec-Jestřebí, železniční stanice → Kuničky: ok; slots 14:29, real 14:29; exact / within 3 / all 1 / 1 / 1; 20 min; typed 328
  - Kuničky → Rájec-Jestřebí, železniční stanice: ok; slots 15:00, real 15:00; exact / within 3 / all 1 / 1 / 1; 12 min; typed 359
  - Rájec-Jestřebí, železniční stanice → Sloup: ok; slots 15:46, real 15:46; exact / within 3 / all 1 / 1 / 1; 40 min; typed 405
  - Sloup → Rájec-Jestřebí, železniční stanice: ok; slots 16:41, real 16:41; exact / within 3 / all 1 / 1 / 1; 32 min; typed 460
  - Rájec-Jestřebí, železniční stanice → Sloup: ok; slots 17:44, real 17:44; exact / within 3 / all 1 / 1 / 1; 38 min; typed 43
- **240 B**, every 480, 1 bus, window 13:30-15:30
  - Rájec-Jestřebí, železniční stanice → Sloup: ok; slots 13:44, real 13:44; exact / within 3 / all 1 / 1 / 1; 33 min; typed 283
  - Sloup → Rájec-Jestřebí, železniční stanice: ok; slots 14:19, real 14:19; exact / within 3 / all 1 / 1 / 1; 26 min; typed 318
  - Rájec-Jestřebí, železniční stanice → Sloup: ok; slots 14:46, real 14:46; exact / within 3 / all 1 / 1 / 1; 27 min; typed 345
  - Sloup → Rájec-Jestřebí, železniční stanice: ok; slots 15:19, real 15:19; exact / within 3 / all 1 / 1 / 1; 27 min; typed 378
  - Rájec-Jestřebí, železniční stanice → Sloup: ok; slots 16:44, real 16:44; exact / within 3 / all 1 / 1 / 1; 38 min; typed 463
  - Sloup → Rájec-Jestřebí, železniční stanice: ok; slots 17:51, real 17:51; exact / within 3 / all 1 / 1 / 1; 19 min; typed 50

### 250 Černá Hora - Skalice nad Svitavou - Boskovice

Every 250 between Černá Hora and Boskovice in the afternoon is a 301 through bus (IDS JMK blocks, the same trips on 15 Dec). Each real bus is its own Simutrans line on its real trips, from the blocks and the next departures of the 28 Sep feed: B1 Skalice 12:51 → Kosmonautů → Černá Hora → Brno 14:22, then (review 18 Dec, joined with the former 301 Bystré B, the feed's next departures 301/70 → 301/81 → 301/114) 15:46 to Bystré and 18:00 back to Brno (19:32), empty to Skalice: 1 bus instead of 2; B2 Kosmonautů 14:17 → Brno 15:22, back 16:01 → Kosmonautů 17:16 → bus station 17:26 (250/63 → 250/70, blocks 103 / 1160); B3 Brno 14:06 → Kosmonautů 15:19; B4 Skalice 13:52 → cemetery, 15:04 round the Kosmonautů loop (15:11-15:17) → Brno 16:22, 17:06 → Kosmonautů 18:16 → Černá Hora 18:52 → 19:39 → Boskovice 20:04; B5 Brno 15:01 → Kosmonautů → Brno 17:22 (closes at Brno); B6 Brno 13:41 → 17. listopadu 14:35; B7 bus station 15:55 → Brno 16:52; B8 17. listopadu 16:50 → Kuřim, TE 17:43, waits, 18:11 → Černá Hora 18:39 → Kosmonautů → Skalice 19:32 (blocks 94/95, 1156/1157). The 16:09 (DOPAZ) is on card 251. B7: the real bus goes on at 17:26 as 301 to Kunštát (feed 301/306 → 301/305). Joining it was counted (review 18 Dec): with the 17:26 on B7 (then empty Kunštát → Boskovice) the 301 Kunštát line has 5 out and 6 back; balanced with the 16:31 it needs 4 buses (now 3), balanced by dropping the 17:43 back it still needs 3, so the join saves nothing either way and B7 stays as it was (empty Brno → Boskovice). The reviewer's stop-list flags on the Černá Hora → Kosmonautů legs are the loop: the leg ends at the second call at Kosmonautů.

- **250 + 301 B1**, every 480, 1 bus, window 15:30-17:30
  - Skalice nad Svitavou, železniční stanice → Boskovice, Kosmonautů: ok; slots 12:51, real 12:51; exact / within 3 / all 1 / 1 / 1; 26 min; typed 230
  - Boskovice, Kosmonautů → Černá Hora, náměstí: not timed (numbered 250 from here, the real 13:17)
  - Černá Hora, náměstí → Brno, Královo Pole, nádraží: ok; slots 13:55, real 13:55; exact / within 3 / all 1 / 1 / 1; 27 min; typed 294
  - Brno, Královo Pole, nádraží → Bystré, městský úřad: ok; slots 15:46, real 15:46; exact / within 3 / all 1 / 1 / 1; 110 min; typed 405
  - Bystré, městský úřad → Brno, Královo Pole, nádraží: ok; slots 18:00, real 18:00; exact / within 3 / all 1 / 1 / 1; 92 min; typed 59
  - Brno, Královo Pole, nádraží → Skalice nad Svitavou, železniční stanice: not timed (empty, no stops on the way)
- **250 + 301 B2**, every 480, 1 bus, window 15:30-17:30
  - Boskovice, Kosmonautů → Černá Hora, náměstí: ok; slots 14:17, real 14:17; exact / within 3 / all 1 / 1 / 1; 35 min; typed 316
  - Černá Hora, náměstí → Brno, Královo Pole, nádraží: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 1 / 1; 27 min; typed 354
  - Brno, Královo Pole, nádraží → Černá Hora, náměstí: ok; slots 16:01, real 16:01; exact / within 3 / all 1 / 1 / 1; 38 min; typed 420
  - Černá Hora, náměstí → Boskovice, Kosmonautů: not timed (numbered 250 from here, the real 16:39)
  - Boskovice, Kosmonautů → Boskovice, autobusové stanoviště: ok; slots 17:18, real 17:18; exact / within 3 / all 1 / 1 / 1; 8 min; typed 17
  - Boskovice, autobusové stanoviště → Boskovice, Kosmonautů: not timed (empty, no stops on the way)
- **301 + 250 B3**, every 480, 1 bus, window 15:30-17:30
  - Brno, Královo Pole, nádraží → Černá Hora, náměstí: ok; slots 14:06, real 14:06; exact / within 3 / all 1 / 1 / 1; 28 min; typed 305
  - Černá Hora, náměstí → Boskovice, Kosmonautů: ok; slots 14:39, real 14:39; exact / within 3 / all 1 / 1 / 1; 40 min; typed 338
  - Boskovice, Kosmonautů → Brno, Královo Pole, nádraží: not timed (empty, no stops on the way)
- **250 + 301 B4**, every 480, 1 bus, window 15:30-17:30
  - Skalice nad Svitavou, železniční stanice → Boskovice, hřbitov: ok; slots 13:52, real 13:52; exact / within 3 / all 1 / 1 / 1; 35 min; typed 291
  - Boskovice, hřbitov → Černá Hora, náměstí: ok; slots 15:04, real 15:04; exact / within 3 / all 1 / 1 / 1; 48 min; typed 363
  - Černá Hora, náměstí → Brno, Královo Pole, nádraží: ok; slots 15:55, real 15:55; exact / within 3 / all 1 / 1 / 1; 27 min; typed 414
  - Brno, Královo Pole, nádraží → Černá Hora, náměstí: ok; slots 17:06, real 17:06; exact / within 3 / all 1 / 1 / 1; 33 min; typed 5
  - Černá Hora, náměstí → Boskovice, Kosmonautů: not timed (numbered 250 from here, the real 17:39)
  - Boskovice, Kosmonautů → Černá Hora, náměstí: not timed (numbered 250 from here, the real 18:16)
  - Černá Hora, náměstí → Boskovice, 17. listopadu: ok; slots 19:39, real 19:39; exact / within 3 / all 1 / 1 / 1; 25 min; typed 158
  - Boskovice, 17. listopadu → Skalice nad Svitavou, železniční stanice: not timed (empty, no stops on the way)
- **301 + 250 B5**, every 480, 1 bus, window 15:30-17:30
  - Brno, Královo Pole, nádraží → Černá Hora, náměstí: ok; slots 15:01, real 15:01; exact / within 3 / all 1 / 1 / 1; 38 min; typed 360
  - Černá Hora, náměstí → Boskovice, Kosmonautů: not timed (numbered 250 from here, the real 15:39)
  - Boskovice, Kosmonautů → Černá Hora, náměstí: not timed (numbered 250 from here, the real 16:19)
  - Černá Hora, náměstí → Brno, Královo Pole, nádraží: ok; slots 16:55, real 16:55; exact / within 3 / all 1 / 1 / 1; 27 min; typed 474
- **301 + 250 B6**, every 480, 1 bus, window 15:30-17:30
  - Brno, Královo Pole, nádraží → Černá Hora, náměstí: ok; slots 13:41, real 13:41; exact / within 3 / all 1 / 1 / 1; 28 min; typed 280
  - Černá Hora, náměstí → Boskovice, 17. listopadu: not timed (numbered 250 from here, the real 14:09)
  - Boskovice, 17. listopadu → Brno, Královo Pole, nádraží: not timed (empty, no stops on the way)
- **250 + 301 B7**, every 480, 1 bus, window 15:30-17:30
  - Boskovice, autobusové stanoviště → Černá Hora, náměstí: ok; slots 15:55, real 15:55; exact / within 3 / all 1 / 1 / 1; 25 min; typed 414
  - Černá Hora, náměstí → Brno, Královo Pole, nádraží: ok; slots 16:25, real 16:25; exact / within 3 / all 1 / 1 / 1; 27 min; typed 444
  - Brno, Královo Pole, nádraží → Boskovice, autobusové stanoviště: not timed (empty, no stops on the way)
- **250 + 301 B8**, every 480, 1 bus, window 15:30-17:30
  - Boskovice, 17. listopadu → Černá Hora, náměstí: ok; slots 16:50, real 16:50; exact / within 3 / all 1 / 1 / 1; 30 min; typed 469
  - Černá Hora, náměstí → Kuřim, TE: ok; slots 17:25, real 17:25; exact / within 3 / all 1 / 1 / 1; 18 min; typed 24
  - Kuřim, TE → Černá Hora, náměstí: ok; slots 18:11, real 18:11; exact / within 3 / all 1 / 1 / 1; 18 min; typed 70
  - Černá Hora, náměstí → Boskovice, Kosmonautů: ok; slots 18:39, real 18:39; exact / within 3 / all 1 / 1 / 1; 37 min; typed 98
  - Boskovice, Kosmonautů → Skalice nad Svitavou, železniční stanice: not timed (numbered 250 from here, the real 19:16)
  - Skalice nad Svitavou, železniční stanice → Boskovice, 17. listopadu: not timed (empty, no stops on the way)

### 301 Brno - Lipůvka - Černá Hora - Lysice - Kunštát - Olešnice - Bystré

Brno – Kunštát: :16 hourly to 16:16, then 16:31, 17:26, 17:46, 18:26; back :13 to 15:13, then :43. Outstation at Kunštát (8 out, 6 back 13-19): every 480 at 6 each way, 16:31 and 17:46 off (going home), 3 buses. Olešnice (14:46, 16:46, 18:01 / 14:25, 15:53, 19:25): one line every 480 on the real minutes, 2 buses (review 18 Dec: the first design's three per-bus lines, 3 buses, had 82 → 91 against the feed, which sends 82 on to Kunštát; per bus along the feed it needs 4). The way out is one road (by Makov, hájenka and Zbraslavec, závod Best); back the 14:25 takes it, the 15:53 goes by Makov and Sychotín, Grafitárna and not past závod Best, the 19:25 not past závod Best: approximate road, named on the card (path_check flags the 15:53). Bystré: 13:56 / 16:20, one bus on its trips (301/57 → 301/106); the 15:46 / 18:00 bus is the 250 + 301 B1 bus (card 250). Rovečné: one round 11:26 / 13:11 for Velké Tresné, závod. Černá Hora trips are on the 250 bus lines; Lysice 14:31 / 14:35 are through buses with 257 (cards 257 and 251).

- **301**, every 480, 3 buses, window 15:30-17:30
  - Brno, Královo Pole, nádraží → Kunštát, náměstí: ok; slots 16:16 17:26, real 16:16 16:31 17:26; exact / within 3 / all 7 / 7 / 15; 50 min; typed 25 85 265 315 375 435
  - Kunštát, náměstí → Brno, Královo Pole, nádraží: ok; slots 15:43 16:43, real 15:43 16:43; exact / within 3 / all 9 / 9 / 12; 49 min; typed 42 252 312 372 402 462
- **301 Olešnice**, every 480, 2 buses, window 15:30-17:30
  - Brno, Královo Pole, nádraží → Olešnice, náměstí: ok; slots 16:46, real 16:46; exact / within 3 / all 3 / 3 / 11; 63 min; typed 60 345 465
  - Olešnice, náměstí → Brno, Královo Pole, nádraží: ok; slots 15:53, real 15:53; exact / within 3 / all 3 / 3 / 11; 67 min; typed 144 324 412
- **301 Rovečné**, every 480, 1 bus, window 15:30-17:30
  - Brno, Královo Pole, nádraží → Rovečné: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 103 min; typed 145
  - Rovečné → Brno, Královo Pole, nádraží: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 81 min; typed 250
- **301 Bystré**, every 480, 1 bus, window 15:30-17:30
  - Brno, Královo Pole, nádraží → Bystré, městský úřad: ok; slots 13:56, real 13:56; exact / within 3 / all 1 / 1 / 1; 103 min; typed 295
  - Bystré, městský úřad → Brno, Královo Pole, nádraží: ok; slots 16:20, real 16:20; exact / within 3 / all 1 / 1 / 1; 92 min; typed 439

### 251 Rájec-Jestřebí - Boskovice - Velké Opatovice - Jevíčko

Boskovice – Jevíčko hourly, three hours through buses. The rest (Boskovice 12:48, 15:47, 17:48 / Jevíčko 12:27, 14:27, 17:27) one line every 480 on the real minutes, 2 buses (review 18 Dec: the first design's per-bus chains 64 → 87 and 84 → 95 went against the feed; per bus along the feed it needs 5). The 14:50 round by Sudice and Velké Opatovice is the feed's bus of the 13:57 from Jevíčko (by Uhřice and Cetkovice, before off the pattern): 251 B, Jevíčko 13:57 → Boskovice 14:47, 14:50 → Jevíčko 15:30, 1 bus (251/78 → 251/87, feed). Jevíčko 18:27 is now off the pattern: typed it needs a third bus; its stops are on the line. Through lines: one DOPAZ bus Jevíčko 12:15 → Horní Štěpánov → Jevíčko 13:27 → Boskovice → 14:09 Lysice → 14:35 Brno 15:12 → 15:31 → Černá Hora 16:09 → Boskovice → 16:48 Jevíčko 17:33 (blocks 291/8 → 251/4 → 257/91 → 301/344 and 301/343 → 250/123 → 251/3, joined at Brno: both 301 trips are licence 729301, 1 bus joined, 2 apart); 251 + 291 (block 251/7 → 291/7, then 291/10 → 251/66 at Jevíčko 15:30 / 15:31, block 1998, the same on 15 Dec); 251 + 277 (block 251/147 → 277/18, then the bus's next departure 277/23 Letovice 15:06 → Šebetov, then empty to Boskovice); 251 + 277 Nové Sady (block 251/141 → 277/21, then 277/22). 251/87 → 251/8 (16:27 to Rájec) is the 2 Nov - 11 Dec service of the 28 Sep feed; the older services give 251/66. Passing check EACH WAY at Šebetov: the Rájec-Jestřebí → Jevíčko trips (one way, stops on 234 and 251), the Velké Opatovice shorts and Jevíčko 18:27.

- **251**, every 480, 2 buses, window 13:10-15:10
  - Boskovice, autobusové stanoviště → Jevíčko, náměstí: ok; slots no slot, real 13:18; exact / within 3 / all 5 / 6 / 15; 45 min; typed 47 227 406
  - Jevíčko, náměstí → Boskovice, autobusové stanoviště: ok; slots 14:27, real 14:27; exact / within 3 / all 5 / 5 / 16; 42 min; typed 26 206 326
- **251 B**, every 480, 1 bus, window 13:10-15:10
  - Jevíčko, náměstí → Boskovice, autobusové stanoviště: ok; slots 13:57, real 13:57; exact / within 3 / all 1 / 1 / 1; 50 min; typed 296
  - Boskovice, autobusové stanoviště → Jevíčko, náměstí: ok; slots 14:50, real 14:50; exact / within 3 / all 1 / 1 / 1; 40 min; typed 349
- **291 + 251 + 257 + 301 + 250 + 251**, every 480, 1 bus, window 13:10-15:10
  - Jevíčko, náměstí → Horní Štěpánov, točna: ok; slots 12:15, real 12:15; exact / within 3 / all 1 / 1 / 1; 27 min; typed 194
  - Horní Štěpánov, točna → Jevíčko, náměstí: ok; slots 12:57, real 12:57; exact / within 3 / all 1 / 1 / 1; 28 min; typed 236
  - Jevíčko, náměstí → Boskovice, autobusové stanoviště: ok; slots 13:27, real 13:27; exact / within 3 / all 1 / 1 / 1; 42 min; typed 266
  - Boskovice, autobusové stanoviště → Lysice, pohostinství: not timed (numbered 257 from here, the real 14:09)
  - Lysice, pohostinství → Brno, Královo Pole, nádraží: not timed (numbered 301 from here, the real 14:35)
  - Brno, Královo Pole, nádraží → Černá Hora, náměstí: ok; slots 15:31, real 15:31; exact / within 3 / all 1 / 1 / 1; 38 min; typed 390
  - Černá Hora, náměstí → Boskovice, autobusové stanoviště: not timed (numbered 250 from here, the real 16:09)
  - Boskovice, autobusové stanoviště → Jevíčko, náměstí: ok; slots 16:48, real 16:48; exact / within 3 / all 1 / 1 / 1; 45 min; typed 467
- **251 + 291**, every 480, 1 bus, window 13:10-15:10
  - Boskovice, autobusové stanoviště → Jevíčko, náměstí: ok; slots 13:47, real 13:47; exact / within 3 / all 1 / 1 / 1; 46 min; typed 286
  - Jevíčko, náměstí → Horní Štěpánov, točna: ok; slots 14:35, real 14:35; exact / within 3 / all 1 / 1 / 1; 27 min; typed 334
  - Horní Štěpánov, točna → Jevíčko, náměstí: ok; slots 15:02, real 15:02; exact / within 3 / all 1 / 1 / 1; 28 min; typed 361
  - Jevíčko, náměstí → Boskovice, autobusové stanoviště: ok; slots 15:31, real 15:31; exact / within 3 / all 1 / 1 / 1; 40 min; typed 390
- **251 + 277**, every 480, 1 bus, window 13:10-15:10
  - Boskovice, autobusové stanoviště → Šebetov: ok; slots 14:07, real 14:07; exact / within 3 / all 1 / 1 / 1; 16 min; typed 306
  - Šebetov → Letovice, železniční stanice: not timed (numbered 277 from here, the real 14:24)
  - Letovice, železniční stanice → Šebetov: ok; slots 15:06, real 15:06; exact / within 3 / all 1 / 1 / 1; 29 min; typed 365
  - Šebetov → Boskovice, autobusové stanoviště: not timed (empty, no stops on the way)
- **251 + 277 Nové Sady**, every 480, 1 bus, window 13:10-15:10
  - Boskovice, autobusové stanoviště → Šebetov: ok; slots 14:45, real 14:45; exact / within 3 / all 1 / 1 / 1; 21 min; typed 344
  - Šebetov → Horní Štěpánov, Nové Sady: not timed (numbered 277 from here, the real 15:06)
  - Horní Štěpánov, Nové Sady → Šebetov: ok; slots 15:48, real 15:48; exact / within 3 / all 1 / 1 / 1; 17 min; typed 407
  - Šebetov → Boskovice, autobusové stanoviště: not timed (empty, no stops on the way (16 minutes, as 251 Boskovice – Šebetov))

### 252 Boskovice - Sudice - Boskovice

A 28-minute loop at 12:55, 15:05, 17:15: exact every 480. Bačov, rozcestí has no other bus.

- **252**, every 480, 1 bus, window 15:30-17:30
  - Boskovice, autobusové stanoviště → Boskovice, autobusové stanoviště: ok; slots 17:15, real 17:15; exact / within 3 / all 3 / 3 / 5; 28 min; typed 14 234 364

### 253 Boskovice - Svitávka - Míchov - Pamětice - Velké Opatovice

Hourly, typed on the real minutes every 480 (7 each way), read at the Boskovice bus station both ways, so the trips that end there count: 12:40-17:40 and 18:53 / 12:37-18:37. Exact. Passing check EACH WAY at 17. listopadu: trips that start or end there are typed from the bus station.

- **253**, every 480, 2 buses, window 15:30-17:30
  - Boskovice, autobusové stanoviště → Velké Opatovice, autobusové stanoviště: ok; slots 15:40 16:40, real 15:40 16:40; exact / within 3 / all 8 / 10 / 13; 41 min; typed 39 112 219 279 339 399 459
  - Velké Opatovice, autobusové stanoviště → Boskovice, autobusové stanoviště: ok; slots 15:38 16:37, real 15:38 16:37; exact / within 3 / all 8 / 9 / 13; 40 min; typed 36 96 216 276 336 397 456

### 254 Boskovice - Chrudichromy - Letovice

Three roads: Boskovice – Letovice railway station, Třebětín (12:42, 15:48 / 13:24, 16:17), and the 14:43 bus. Review 18 Dec: the per-bus line's 402 → 39 went against the feed (the 16:45 is the bus of the 15:44, 254/42 → 254/39). Now two buses along the feed: 254, Letovice 12:43 → Boskovice, 17. listopadu 13:13, 14:10 → Letovice 14:35, 14:43 → bus station 15:10 (254/26 → 401 → 402), then empty to Letovice; 254 Třebětín B, Boskovice, 17. listopadu 14:43 → Třebětín → Letovice station 15:29, 15:44 → 17. listopadu 16:12, 16:45 → Letovice 17:10 (35 → 40 assumed, 42 → 39 feed), then 17:43 → bus station 18:10 and 18:13 → Letovice 18:40 (assumed), empty to 17. listopadu. Same 4 buses on the card as before. 254 + 255 through line (block 254/36 → 255/34, after the same bus's 13:40 to Třebětín); the bus then runs 255 at 15:06, which stays on 255 (a slot there; taking it would leave 255 a bus short), so the line closes by an empty run. 17:43 to Meziříčko and 18:39 back off the pattern.

- **254**, every 480, 1 bus, window 14:20-16:20
  - Letovice, železniční stanice → Boskovice, 17. listopadu: ok; slots 12:43, real 12:43; exact / within 3 / all 1 / 1 / 1; 30 min; typed 222
  - Boskovice, 17. listopadu → Letovice, železniční stanice: ok; slots 14:10, real 14:10; exact / within 3 / all 1 / 1 / 1; 25 min; typed 309
  - Letovice, železniční stanice → Boskovice, autobusové stanoviště: ok; slots 14:43, real 14:43; exact / within 3 / all 1 / 1 / 1; 27 min; typed 342
  - Boskovice, autobusové stanoviště → Letovice, železniční stanice: not timed (empty, no stops on the way)
- **254 Třebětín**, every 480, 1 bus, window 14:20-16:20
  - Boskovice, autobusové stanoviště → Letovice, Třebětín: ok; slots 15:48, real 15:48; exact / within 3 / all 2 / 2 / 2; 28 min; typed 226 407
  - Letovice, Třebětín → Boskovice, autobusové stanoviště: ok; slots 16:17, real 16:17; exact / within 3 / all 2 / 2 / 3; 46 min; typed 263 436
- **254 Třebětín B**, every 480, 1 bus, window 14:20-16:20
  - Boskovice, 17. listopadu → Letovice, Třebětín: ok; slots 14:43, real 14:43; exact / within 3 / all 1 / 1 / 1; 40 min; typed 342
  - Letovice, Třebětín → Letovice, železniční stanice: ok; slots 15:24, real 15:24; exact / within 3 / all 1 / 1 / 1; 5 min; typed 383
  - Letovice, železniční stanice → Boskovice, 17. listopadu: ok; slots 15:44, real 15:44; exact / within 3 / all 1 / 1 / 1; 28 min; typed 403
  - Boskovice, 17. listopadu → Letovice, železniční stanice: ok; slots 16:45, real 16:45; exact / within 3 / all 1 / 1 / 1; 25 min; typed 464
  - Letovice, železniční stanice → Boskovice, autobusové stanoviště: ok; slots 17:43, real 17:43; exact / within 3 / all 1 / 1 / 1; 27 min; typed 42
  - Boskovice, 17. listopadu → Letovice, železniční stanice: ok; slots 18:13, real 18:13; exact / within 3 / all 1 / 1 / 1; 27 min; typed 72
  - Letovice, železniční stanice → Boskovice, 17. listopadu: not timed (empty, no stops on the way)
- **254 + 255**, every 480, 1 bus, window 14:20-16:20
  - Boskovice, Sušilova ZŠ II → Letovice, Třebětín: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 1; 43 min; typed 279
  - Letovice, Třebětín → Letovice, železniční stanice: ok; slots 14:23, real 14:23; exact / within 3 / all 1 / 1 / 1; 5 min; typed 322
  - Letovice, železniční stanice → Boskovice, 17. listopadu: ok; slots 14:30, real 14:30; exact / within 3 / all 1 / 1 / 1; 27 min; typed 329
  - Boskovice, 17. listopadu → Boskovice, Sušilova ZŠ II: not timed (empty, no stops on the way (about 4 minutes across the town))

### 255 Boskovice - Svitávka - Letovice

Boskovice 13:06, 14:06, 14:42, 15:06, 16:06, 17:11 / Letovice 13:34, 14:00, 15:23, 16:33, 17:23, 18:23, typed by real bus, 3 buses as before; review 18 Dec: the chains now follow the feed (16:06 → 16:33 → 17:11, 255/7 → 12 → 11; the first design had 53 → 12 and 7 → 14); the links with no feed evidence are named on each line as assumed. 13:01 off; the 14:30 is the through bus from 254. Named, apart: bus 2BN8433 runs 255 course 1 and 275 course 1 on 6 of 14 workdays.

- **255**, every 480, 1 bus, window 13:30-15:30
  - Boskovice, 17. listopadu → Letovice, železniční stanice: ok; slots 13:06, real 13:06; exact / within 3 / all 1 / 1 / 1; 27 min; typed 245
  - Letovice, železniční stanice → Boskovice, autobusové stanoviště: ok; slots 13:34, real 13:34; exact / within 3 / all 1 / 1 / 1; 31 min; typed 273
  - Boskovice, 17. listopadu → Letovice, železniční stanice: ok; slots 14:06, real 14:06; exact / within 3 / all 1 / 1 / 1; 27 min; typed 305
  - Letovice, železniční stanice → Boskovice, autobusové stanoviště: ok; slots 17:23, real 17:23; exact / within 3 / all 1 / 1 / 1; 22 min; typed 22
  - Boskovice, autobusové stanoviště → Boskovice, 17. listopadu: not timed (empty, no stops on the way)
- **255 B**, every 480, 1 bus, window 13:30-15:30
  - Letovice, železniční stanice → Boskovice, autobusové stanoviště: ok; slots 14:00, real 14:00; exact / within 3 / all 1 / 1 / 1; 25 min; typed 299
  - Boskovice, autobusové stanoviště → Letovice, železniční stanice: ok; slots 14:42, real 14:42; exact / within 3 / all 1 / 1 / 1; 22 min; typed 341
  - Letovice, železniční stanice → Boskovice, autobusové stanoviště: ok; slots 15:23, real 15:23; exact / within 3 / all 1 / 1 / 1; 22 min; typed 382
  - Boskovice, 17. listopadu → Letovice, železniční stanice: ok; slots 16:06, real 16:06; exact / within 3 / all 1 / 1 / 1; 27 min; typed 425
  - Letovice, železniční stanice → Boskovice, autobusové stanoviště: ok; slots 16:33, real 16:33; exact / within 3 / all 1 / 1 / 1; 22 min; typed 452
  - Boskovice, autobusové stanoviště → Letovice, železniční stanice: ok; slots 17:11, real 17:11; exact / within 3 / all 1 / 1 / 1; 22 min; typed 10
- **255 C**, every 480, 1 bus, window 13:30-15:30
  - Boskovice, 17. listopadu → Letovice, železniční stanice: ok; slots 15:06, real 15:06; exact / within 3 / all 1 / 1 / 1; 27 min; typed 365
  - Letovice, železniční stanice → Boskovice, autobusové stanoviště: ok; slots 18:23, real 18:23; exact / within 3 / all 1 / 1 / 1; 22 min; typed 82
  - Boskovice, autobusové stanoviště → Boskovice, 17. listopadu: not timed (empty, no stops on the way)

### 256 Boskovice - Skalice nad Svitavou - Kunštát - Olešnice

Two roads between Kunštát and Olešnice, one Simutrans line each on the real minutes (review 18 Dec: the five per-bus lines became two, 5 buses as before; per bus along the feed it is also 5). 256, by Petrov and Sulíkov: Boskovice 13:41, 14:41, 15:41, 16:41, 18:41 / Olešnice 13:13, 14:13, 15:26, 16:13, 17:13, 3 buses; approximate road: the 13:41 also calls at Sebranice, ALPS (on the way back of every trip). 256 Rozseč, by Makov, Rozseč and Louka: Boskovice 15:11 / Olešnice 14:46, 2 buses (the way back leaves before the way out arrives). 14:14 and 17:45 by Rozseč off, Kunštát shorts and the Rozseč shuttle off; 265 listed here.

- **256**, every 480, 3 buses, window 13:40-15:40
  - Boskovice, 17. listopadu → Olešnice, náměstí: ok; slots 13:41 14:41, real 13:41 14:14 14:41; exact / within 3 / all 5 / 5 / 15; 59 min; typed 100 280 340 400 460
  - Olešnice, náměstí → Boskovice, 17. listopadu: ok; slots 14:13 15:26, real 14:13 15:26; exact / within 3 / all 6 / 7 / 12; 55 min; typed 12 252 312 385 432
- **256 Rozseč**, every 480, 2 buses, window 13:40-15:40
  - Boskovice, 17. listopadu → Olešnice, náměstí: ok; slots 15:11, real 15:11; exact / within 3 / all 1 / 1 / 1; 58 min; typed 370
  - Olešnice, náměstí → Boskovice, 17. listopadu: ok; slots 14:46, real 14:46; exact / within 3 / all 1 / 1 / 1; 58 min; typed 345

### 265 Boskovice - Sebranice

Not modelled: Boskovice – Sebranice, ALPS, early afternoon only (12:39, 13:16, 13:20; back 13:59 twice). Every stop is on 256 (Step 8).


### 257 Boskovice - Skalice nad Svitavou - Voděrady - Lysice (- Kozárov) - Olešnice

Kozárov, Hodonín, Olešnice – Hodonín and the Pohodlí road, all typed by real bus (7 lines, each leg its own trip): the roads differ by Voděrady and Drnovice or Krhov, Pohodlí and Lysice, výzkum (14:18, 14:52 only), and Louka, Karlov or Louka. 301 + 257: block 301/67 → 257/186, empty back. Passing check EACH WAY at Lysice: Lysice shorts with no repeating minute and the typed through trips.

- **257**, every 480, 1 bus, window 15:30-17:30
  - Kozárov → Boskovice, 17. listopadu: ok; slots 12:39, real 12:39; exact / within 3 / all 1 / 1 / 1; 48 min; typed 218
  - Boskovice, 17. listopadu → Hodonín u Kunštátu: ok; slots 14:18, real 14:18; exact / within 3 / all 1 / 1 / 1; 66 min; typed 317
  - Hodonín u Kunštátu → Kozárov: not timed (empty, no stops on the way)
- **257 B**, every 480, 1 bus, window 15:30-17:30
  - Olešnice, náměstí → Boskovice, autobusové stanoviště: ok; slots 12:50, real 12:50; exact / within 3 / all 1 / 1 / 1; 84 min; typed 229
  - Boskovice, 17. listopadu → Kozárov: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 1; 55 min; typed 339
  - Kozárov → Boskovice, autobusové stanoviště: ok; slots 15:59, real 15:59; exact / within 3 / all 1 / 1 / 1; 44 min; typed 418
  - Boskovice, 17. listopadu → Hodonín u Kunštátu: ok; slots 18:15, real 18:15; exact / within 3 / all 1 / 1 / 1; 71 min; typed 74
  - Hodonín u Kunštátu → Olešnice, náměstí: not timed (empty, no stops on the way)
- **257 C**, every 480, 1 bus, window 15:30-17:30
  - Olešnice, náměstí → Boskovice, autobusové stanoviště: ok; slots 13:51, real 13:51; exact / within 3 / all 1 / 1 / 1; 80 min; typed 290
  - Boskovice, autobusové stanoviště → Hodonín u Kunštátu: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 1; 66 min; typed 374
  - Hodonín u Kunštátu → Olešnice, náměstí: ok; slots 16:57, real 16:57; exact / within 3 / all 1 / 1 / 1; 13 min; typed 476
- **257 D**, every 480, 1 bus, window 15:30-17:30
  - Olešnice, náměstí → Boskovice, 17. listopadu: ok; slots 14:52, real 14:52; exact / within 3 / all 1 / 1 / 1; 82 min; typed 351
  - Boskovice, 17. listopadu → Kozárov: ok; slots 17:10, real 17:10; exact / within 3 / all 1 / 1 / 1; 50 min; typed 9
  - Kozárov → Olešnice, náměstí: not timed (empty, no stops on the way)
- **257 E**, every 480, 1 bus, window 15:30-17:30
  - Boskovice, 17. listopadu → Kozárov: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 1; 50 min; typed 399
  - Kozárov → Boskovice, autobusové stanoviště: ok; slots 16:32, real 16:32; exact / within 3 / all 1 / 1 / 1; 42 min; typed 451
  - Boskovice, autobusové stanoviště → Boskovice, 17. listopadu: not timed (empty, no stops on the way)
- **257 F**, every 480, 1 bus, window 15:30-17:30
  - Olešnice, náměstí → Hodonín u Kunštátu: ok; slots 15:50, real 15:50; exact / within 3 / all 1 / 1 / 1; 24 min; typed 409
  - Hodonín u Kunštátu → Olešnice, náměstí: ok; slots 16:23, real 16:23; exact / within 3 / all 1 / 1 / 1; 16 min; typed 442
  - Olešnice, náměstí → Hodonín u Kunštátu: ok; slots 16:49, real 16:49; exact / within 3 / all 1 / 1 / 1; 23 min; typed 468
  - Hodonín u Kunštátu → Boskovice, autobusové stanoviště: ok; slots 17:14, real 17:14; exact / within 3 / all 1 / 1 / 1; 60 min; typed 13
  - Boskovice, autobusové stanoviště → Olešnice, náměstí: not timed (empty, no stops on the way)
- **257 G**, every 480, 1 bus, window 15:30-17:30
  - Boskovice, 17. listopadu → Hodonín u Kunštátu: ok; slots 16:13, real 16:13; exact / within 3 / all 1 / 1 / 1; 73 min; typed 432
  - Hodonín u Kunštátu → Boskovice, 17. listopadu: not timed (empty, no stops on the way)
- **301 + 257**, every 480, 1 bus, window 15:30-17:30
  - Brno, Královo Pole, nádraží → Lysice, pohostinství: ok; slots 14:31, real 14:31; exact / within 3 / all 1 / 1 / 1; 48 min; typed 330
  - Lysice, pohostinství → Boskovice, 17. listopadu: not timed (numbered 257 from here, the real 15:19)
  - Boskovice, 17. listopadu → Brno, Královo Pole, nádraží: not timed (empty, no stops on the way (77 minutes, as the way out))

### 258 Boskovice - Skalice nad Svitavou - Obora - Doubravice nad Svitavou - Rájec-Jestřebí

One bus shuttling from Skalice station 14:58-18:01: its real sequence as one circuit every 480. Through: 250 + 258 and 259 + 250 + 258.

- **258**, every 480, 1 bus, window 15:30-17:30
  - Skalice nad Svitavou, železniční stanice → Obora, Hutě: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 4; 12 min; typed 357
  - Obora, Hutě → Skalice nad Svitavou, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 2 / 4; 10 min; typed 370
  - Skalice nad Svitavou, železniční stanice → Obora: ok; slots no slot, real 16:27; exact / within 3 / all 1 / 1 / 3; 10 min; typed 388
  - Obora → Skalice nad Svitavou, železniční stanice: ok; slots 15:51, real 15:51 16:51; exact / within 3 / all 1 / 1 / 3; 8 min; typed 410
  - Skalice nad Svitavou, železniční stanice → Doubravice, železniční stanice: ok; slots 16:27, real 16:27; exact / within 3 / all 1 / 1 / 1; 14 min; typed 446
  - Doubravice, železniční stanice → Skalice nad Svitavou, železniční stanice: ok; slots 16:46, real 16:46; exact / within 3 / all 1 / 1 / 1; 13 min; typed 465
  - Skalice nad Svitavou, železniční stanice → Obora: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 10 min; typed 38
  - Obora → Skalice nad Svitavou, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 8 min; typed 52
- **250 + 258**, every 480, 1 bus, window 15:30-17:30
  - Boskovice, Sušilova ZŠ II → Skalice nad Svitavou, železniční stanice: ok; slots 12:40, real 12:40; exact / within 3 / all 1 / 1 / 1; 15 min; typed 219
  - Skalice nad Svitavou, železniční stanice → Obora, Hutě: not timed (numbered 258 from here, the real 12:56)
  - Obora, Hutě → Boskovice, autobusové stanoviště: ok; slots 13:11, real 13:11; exact / within 3 / all 1 / 1 / 1; 23 min; typed 250
  - Boskovice, autobusové stanoviště → Boskovice, Sušilova ZŠ II: not timed (empty, no stops on the way (about 4 minutes across the town))

### 259 Boskovice - Újezd u Boskovic - Doubravice nad Svitavou

Boskovice :10 / Újezd :27 every 480 on the real minutes; Doubravice through the quarry its own line. 259 + 250 + 258 through line.

- **259**, every 480, 1 bus, window 15:30-17:30
  - Boskovice, autobusové stanoviště → Újezd u Boskovic: ok; slots 16:10 17:10, real 16:10 17:10; exact / within 3 / all 4 / 4 / 9; 13 min; typed 9 279 429
  - Újezd u Boskovic → Boskovice, autobusové stanoviště: ok; slots 16:27 17:27, real 16:27 17:27; exact / within 3 / all 4 / 4 / 9; 13 min; typed 26 296 446
- **259 Doubravice**, every 480, 1 bus, window 15:30-17:30
  - Boskovice, autobusové stanoviště → Doubravice, náměstí: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 22 min; typed 339
  - Doubravice, náměstí → Boskovice, autobusové stanoviště: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 24 min; typed 375
- **259 + 250 + 258**, every 480, 1 bus, window 15:30-17:30
  - Boskovice, autobusové stanoviště → Újezd u Boskovic: ok; slots 18:10, real 18:10; exact / within 3 / all 1 / 1 / 1; 13 min; typed 69
  - Újezd u Boskovic → Boskovice, autobusové stanoviště: ok; slots 18:27, real 18:27; exact / within 3 / all 1 / 1 / 1; 13 min; typed 86
  - Boskovice, autobusové stanoviště → Skalice nad Svitavou, železniční stanice: ok; slots 18:46, real 18:46; exact / within 3 / all 1 / 1 / 1; 9 min; typed 105
  - Skalice nad Svitavou, železniční stanice → Obora: not timed (numbered 258 from here, the real 18:55)
  - Obora → Boskovice, autobusové stanoviště: not timed (empty, no stops on the way (19 minutes, as the way out))

### 260 Boskovice - Ludíkov - Sloup - Šošůvka - Lipovec

Boskovice 13:34, 15:34, 16:34 / Šošůvka 13:01, 14:51, 16:53, read at Sloup, exact every 480; 17:34 is the bus going home. Lipovec its own line. Branch check "beyond": the Na bráně and Lipovec trips end beyond Sloup.

- **260**, every 480, 2 buses, window 15:30-17:30
  - Boskovice, autobusové stanoviště → Šošůvka, obecní úřad: ok; slots 15:34 16:34, real 15:34 16:34; exact / within 3 / all 4 / 4 / 8; 34 min; typed 273 393 453
  - Šošůvka, obecní úřad → Boskovice, autobusové stanoviště: ok; slots 16:53, real 15:53 16:53; exact / within 3 / all 3 / 3 / 7; 32 min; typed 242 352 472
- **260 Lipovec**, every 480, 1 bus, window 15:30-17:30
  - Boskovice, autobusové stanoviště → Lipovec, točna: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 2; 47 min; typed 343
  - Lipovec, točna → Boskovice, autobusové stanoviště: ok; slots 15:38, real 15:38; exact / within 3 / all 1 / 1 / 2; 47 min; typed 397

### 262 Boskovice - Benešov - Kořenec

Typed by real bus (3 lines): the 13:35 / 14:11 bus goes by Benešov, škola (36 minutes); the others the main road. The 14:15 by škola is off the pattern (its bus comes back 14:52 on the main road), as is the 18:15 / 18:52, the bus that ends at Benešov.

- **262**, every 480, 1 bus, window 13:30-15:30
  - Boskovice, autobusové stanoviště → Kořenec, točna: ok; slots 13:35, real 13:35; exact / within 3 / all 1 / 1 / 1; 36 min; typed 274
  - Kořenec, točna → Boskovice, autobusové stanoviště: ok; slots 14:11, real 14:11; exact / within 3 / all 1 / 1 / 1; 31 min; typed 310
  - Boskovice, autobusové stanoviště → Kořenec, točna: ok; slots 14:47, real 14:47; exact / within 3 / all 1 / 1 / 1; 30 min; typed 346
  - Kořenec, točna → Boskovice, autobusové stanoviště: ok; slots 15:18, real 15:18; exact / within 3 / all 1 / 1 / 1; 30 min; typed 377
  - Boskovice, autobusové stanoviště → Kořenec, točna: ok; slots 16:15, real 16:15; exact / within 3 / all 1 / 1 / 1; 35 min; typed 434
  - Kořenec, točna → Boskovice, autobusové stanoviště: ok; slots 17:37, real 17:37; exact / within 3 / all 1 / 1 / 1; 33 min; typed 36
- **262 B**, every 480, 1 bus, window 13:30-15:30
  - Kořenec, točna → Boskovice, autobusové stanoviště: ok; slots 14:52, real 14:52; exact / within 3 / all 1 / 1 / 1; 33 min; typed 351
  - Boskovice, autobusové stanoviště → Kořenec, točna: ok; slots 17:15, real 17:15; exact / within 3 / all 1 / 1 / 1; 35 min; typed 14
- **262 C**, every 480, 1 bus, window 13:30-15:30
  - Boskovice, autobusové stanoviště → Kořenec, točna: ok; slots 15:15, real 15:15; exact / within 3 / all 1 / 1 / 1; 35 min; typed 374
  - Kořenec, točna → Boskovice, autobusové stanoviště: ok; slots 16:12, real 16:12; exact / within 3 / all 1 / 1 / 1; 33 min; typed 431

### 961 Boskovice - Žďárná - Benešov - Protivanov - Prostějov

Two buses along the feed (review 18 Dec: the first design's one bus had 18 → 19 and 22 → 21 against it): 961, Boskovice 14:15 to Buková and back 15:11, 16:10 to Protivanov and back 17:10 (961/15 → 20 → 19 → 22, feed; the Buková round now typed), closes at the bus station; 961 Prostějov, Protivanov 14:03 → Boskovice 14:54, 15:10 → Prostějov 16:48 (18 → 17, feed), 17:35 back to Boskovice 18:54 (assumed), empty to Protivanov. Same 2 buses as before. Boskovice 18:12 to Protivanov and the Velenov shorts are off the pattern (passing check at U Kapličky), stops on the line. Licence 780961 (Prostějovsko, paused) also runs into okres Blansko: Boskovice 14:40 and 17:10, from Prostějov 15:15 (Boskovice 16:48).

- **961**, every 480, 1 bus, window 13:20-15:20
  - Boskovice, autobusové stanoviště → Buková: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 1; 33 min; typed 314
  - Buková → Boskovice, autobusové stanoviště: ok; slots 15:11, real 15:11; exact / within 3 / all 1 / 1 / 1; 43 min; typed 370
  - Boskovice, autobusové stanoviště → Protivanov: ok; slots 16:10, real 16:10; exact / within 3 / all 1 / 1 / 1; 36 min; typed 429
  - Protivanov → Boskovice, autobusové stanoviště: ok; slots 17:10, real 17:10; exact / within 3 / all 1 / 1 / 1; 44 min; typed 9
- **961 Prostějov**, every 480, 1 bus, window 13:20-15:20
  - Protivanov → Boskovice, autobusové stanoviště: ok; slots 14:03, real 14:03; exact / within 3 / all 1 / 1 / 1; 51 min; typed 302
  - Boskovice, autobusové stanoviště → Prostějov, autobusové stanoviště: ok; slots 15:10, real 15:10; exact / within 3 / all 1 / 1 / 1; 98 min; typed 369
  - Prostějov, autobusové stanoviště → Boskovice, autobusové stanoviště: ok; slots 17:35, real 17:35; exact / within 3 / all 1 / 1 / 1; 79 min; typed 34
  - Boskovice, autobusové stanoviště → Protivanov: not timed (empty, no stops on the way)

### 271 Letovice - Velké Opatovice

Two buses on two roads (next departures of the 28 Sep feed): one round Bezděčí every time (13:06, 14:08, 15:09, 16:10, 17:06; Babolky on the 14:08; ends Kochov, Tyršova parkoviště or the railway station as the real trips do), one on the straight road Velké Opatovice – Kochov (14:18 from the factory, 14:59, 16:06, 16:55). Each is one Simutrans line on its own trips and running times, closed by a short empty run. The first design's two-row line had the 14:08's road for every trip and a 40-minute running time (real 52) and needed 3 buses for its slots.

- **271**, every 480, 1 bus, window 15:30-17:30
  - Velké Opatovice, autobusové stanoviště → Letovice, Kochov: ok; slots 13:06, real 13:06; exact / within 3 / all 1 / 1 / 1; 48 min; typed 245
  - Letovice, Kochov → Velké Opatovice, autobusové stanoviště: ok; slots 14:08, real 14:08; exact / within 3 / all 1 / 1 / 1; 52 min; typed 307
  - Velké Opatovice, autobusové stanoviště → Letovice, Tyršova parkoviště: ok; slots 15:09, real 15:09; exact / within 3 / all 1 / 1 / 1; 39 min; typed 368
  - Letovice, Tyršova parkoviště → Velké Opatovice, autobusové stanoviště: ok; slots 16:10, real 16:10; exact / within 3 / all 1 / 1 / 1; 41 min; typed 429
  - Velké Opatovice, autobusové stanoviště → Letovice, železniční stanice: ok; slots 17:06, real 17:06; exact / within 3 / all 1 / 1 / 1; 34 min; typed 5
  - Letovice, železniční stanice → Velké Opatovice, autobusové stanoviště: not timed (empty, no stops on the way)
- **271 B**, every 480, 1 bus, window 15:30-17:30
  - Velké Opatovice, závod → Letovice, Kochov: ok; slots 14:18, real 14:18; exact / within 3 / all 1 / 1 / 1; 40 min; typed 317
  - Letovice, Kochov → Velké Opatovice, autobusové stanoviště: ok; slots 14:59, real 14:59; exact / within 3 / all 1 / 1 / 1; 40 min; typed 358
  - Velké Opatovice, autobusové stanoviště → Letovice, Kochov: ok; slots 16:06, real 16:06; exact / within 3 / all 1 / 1 / 1; 46 min; typed 425
  - Letovice, Kochov → Velké Opatovice, autobusové stanoviště: ok; slots 16:55, real 16:55; exact / within 3 / all 1 / 1 / 1; 41 min; typed 474
  - Velké Opatovice, autobusové stanoviště → Velké Opatovice, závod: not timed (empty, no stops on the way)

### 272 Letovice - Deštná - Roubanina - Velké Opatovice

Two buses, each one Simutrans line on its own trips (next departures of the 28 Sep feed): one by Tyršova parkoviště and Roubanská (13:39-19:17, closes at Velké Opatovice), one u školy 13:46-18:17. Every slot real, every stop list its trip's.

- **272**, every 480, 1 bus, window 15:30-17:30
  - Velké Opatovice, autobusové stanoviště → Letovice, Tyršova parkoviště: ok; slots 13:39, real 13:39; exact / within 3 / all 1 / 1 / 1; 39 min; typed 278
  - Letovice, Tyršova parkoviště → Velké Opatovice, autobusové stanoviště: ok; slots 14:38, real 14:38; exact / within 3 / all 1 / 1 / 1; 44 min; typed 337
  - Velké Opatovice, autobusové stanoviště → Letovice, u školy: ok; slots 15:39, real 15:39; exact / within 3 / all 1 / 1 / 1; 42 min; typed 398
  - Letovice, u školy → Velké Opatovice, autobusové stanoviště: ok; slots 16:38, real 16:38; exact / within 3 / all 1 / 1 / 1; 51 min; typed 457
  - Velké Opatovice, autobusové stanoviště → Letovice, u školy: ok; slots 17:36, real 17:36; exact / within 3 / all 1 / 1 / 1; 38 min; typed 35
  - Letovice, u školy → Velké Opatovice, autobusové stanoviště: ok; slots 18:39, real 18:39; exact / within 3 / all 1 / 1 / 1; 38 min; typed 98
- **272 B**, every 480, 1 bus, window 15:30-17:30
  - Letovice, u školy → Velké Opatovice, autobusové stanoviště: ok; slots 13:46, real 13:46; exact / within 3 / all 1 / 1 / 1; 39 min; typed 285
  - Velké Opatovice, autobusové stanoviště → Letovice, u školy: ok; slots 14:39, real 14:39; exact / within 3 / all 1 / 1 / 1; 42 min; typed 338
  - Letovice, u školy → Velké Opatovice, autobusové stanoviště: ok; slots 15:39, real 15:39; exact / within 3 / all 1 / 1 / 1; 48 min; typed 398
  - Velké Opatovice, autobusové stanoviště → Letovice, u školy: ok; slots 16:42, real 16:42; exact / within 3 / all 1 / 1 / 1; 39 min; typed 461
  - Letovice, u školy → Velké Opatovice, autobusové stanoviště: ok; slots 17:39, real 17:39; exact / within 3 / all 1 / 1 / 1; 38 min; typed 38
  - Velké Opatovice, autobusové stanoviště → Letovice, u školy: not timed (empty, no stops on the way)

### 273 Letovice - Stvolová - Brněnec - Březová nad Svitavou

Hourly: Letovice, náměstí 13:09, 14:05 (14:03 from u školy), 15:09, 16:09, 17:09 / Březová 14:20, 15:26, 16:20, 17:26, 18:20: one line every 480 on the real minutes, 2 buses as before (review 18 Dec: core interval instead of two per-bus lines, which were exact along the feed and also 2 buses). Stops of the 15:09 out and the 14:20 back (past the Brněnec and Březová stations, Letostroj II and Slatinka); approximate road, named on the card: 13:09 skips Letostroj II and Slatinka; 14:03 starts at u školy and Tylex jídelna and skips the Brněnec and Březová stations; 15:26 and 17:26 skip the stations; 18:20 skips Slatinka and Letostroj II. 18:09 only to Brněnec and 12:50 off.

- **273**, every 480, 2 buses, window 15:30-17:30
  - Letovice, náměstí → Březová nad Svitavou, náměstí: ok; slots 16:09 17:09, real 16:09 17:09; exact / within 3 / all 7 / 9 / 11; 27 min; typed 8 248 309 368 428
  - Březová nad Svitavou, náměstí → Letovice, náměstí: ok; slots 16:20 17:26, real 16:20 17:26; exact / within 3 / all 8 / 8 / 11; 28 min; typed 25 79 319 385 439

### 274 Letovice - Křetín - Lazinov - Bohuňov

Letovice 14:36, 15:06, 16:06, 17:06, 18:36 / Bohuňov 12:43, 15:30, 16:30, 17:30, 19:10: every 480 on the real minutes (hourly :06 / :30 left six slots without a trip). Horní Poříčí shorts off, stops on the line.

- **274**, every 480, 2 buses, window 15:30-17:30
  - Letovice, železniční stanice → Bohuňov, náves: ok; slots 16:06 17:06, real 16:06 17:06; exact / within 3 / all 6 / 6 / 10; 29 min; typed 5 95 335 365 425
  - Bohuňov, náves → Letovice, železniční stanice: ok; slots 15:30 16:30, real 15:30 16:30; exact / within 3 / all 5 / 5 / 10; 22 min; typed 29 129 222 389 449

### 275 Letovice - Sulíkov - Olešnice

Letovice – Olešnice 13:09, 14:06, 15:09, 17:09 / 13:08, 14:08, 15:22, 17:08 and the Sulíkov round 16:09 / 16:29, by real bus, 2 buses (review 18 Dec: the Sulíkov round is the main bus's own trips, 275/20 → 19 → 22 → 21 in the feed, so the third line is gone). The second bus's links (13:09 → 14:08 → 15:09 → 17:08) are assumed. 18:09 going home to Sulíkov. Named, apart: bus 2BN8433 on 255 and 275 (6 of 14 workdays).

- **275**, every 480, 1 bus, window 15:30-17:30
  - Olešnice, náměstí → Letovice, železniční stanice: ok; slots 13:08, real 13:08; exact / within 3 / all 1 / 1 / 1; 35 min; typed 247
  - Letovice, železniční stanice → Olešnice, náměstí: ok; slots 14:06, real 14:06; exact / within 3 / all 1 / 1 / 1; 40 min; typed 305
  - Olešnice, náměstí → Letovice, železniční stanice: ok; slots 15:22, real 15:22; exact / within 3 / all 1 / 1 / 1; 31 min; typed 381
  - Letovice, železniční stanice → Sulíkov: ok; slots 16:09, real 16:09; exact / within 3 / all 1 / 1 / 1; 15 min; typed 428
  - Sulíkov → Letovice, železniční stanice: ok; slots 16:29, real 16:29; exact / within 3 / all 1 / 1 / 1; 14 min; typed 448
  - Letovice, železniční stanice → Olešnice, náměstí: ok; slots 17:09, real 17:09; exact / within 3 / all 1 / 1 / 1; 37 min; typed 8
- **275 B**, every 480, 1 bus, window 15:30-17:30
  - Letovice, železniční stanice → Olešnice, náměstí: ok; slots 13:09, real 13:09; exact / within 3 / all 1 / 1 / 1; 37 min; typed 248
  - Olešnice, náměstí → Letovice, železniční stanice: ok; slots 14:08, real 14:08; exact / within 3 / all 1 / 1 / 1; 35 min; typed 307
  - Letovice, železniční stanice → Olešnice, náměstí: ok; slots 15:09, real 15:09; exact / within 3 / all 1 / 1 / 1; 37 min; typed 368
  - Olešnice, náměstí → Letovice, železniční stanice: ok; slots 17:08, real 17:08; exact / within 3 / all 1 / 1 / 1; 35 min; typed 7

### 276 Letovice - Nýrov - Kunštát

Straight: 15:06 / 16:23 at the inbound rate (17:06, 18:06 going home to Kunštát); Hluboké round its own line (14:04, 16:06 / 15:00, 17:00, same-line blocks).

- **276**, every 480, 1 bus, window 15:30-17:30
  - Letovice, železniční stanice → Kunštát, náměstí: ok; slots no slot, real 17:06; exact / within 3 / all 1 / 1 / 6; 22 min; typed 365
  - Kunštát, náměstí → Letovice, železniční stanice: ok; slots 16:23, real 16:23; exact / within 3 / all 1 / 1 / 4; 23 min; typed 442
- **276 Hluboké**, every 480, 1 bus, window 15:30-17:30
  - Letovice, železniční stanice → Kunštát, Hluboké u Kunštátu: ok; slots 16:06, real 16:06; exact / within 3 / all 2 / 2 / 5; 42 min; typed 310 425
  - Kunštát, Hluboké u Kunštátu → Letovice, železniční stanice: ok; slots 17:00, real 17:00; exact / within 3 / all 2 / 2 / 5; 41 min; typed 359 479

### 277 Letovice - Vísky - Vanovice - Šebetov - Kořenec/Horní Štěpánov

Sparse, three ends: Kořenec (14:06 / 15:24), Horní Štěpánov (17:06 / 12:58) and Šebetov (13:06 / 13:40), each exact every 480. 15:06 to Šebetov is now on 251 + 277 (the bus's next departure). Two through buses from 251 at Šebetov (card 251).

- **277 Kořenec**, every 480, 1 bus, window 14:00-16:00
  - Letovice, železniční stanice → Kořenec, horní zastávka: ok; slots 14:06, real 14:06; exact / within 3 / all 1 / 1 / 1; 44 min; typed 305
  - Kořenec, horní zastávka → Letovice, železniční stanice: ok; slots 15:24, real 15:24; exact / within 3 / all 1 / 1 / 2; 44 min; typed 383
- **277 Horní Štěpánov**, every 480, 1 bus, window 14:00-16:00
  - Letovice, železniční stanice → Horní Štěpánov, točna: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 48 min; typed 5
  - Horní Štěpánov, točna → Letovice, železniční stanice: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 1; 47 min; typed 237
- **277 Šebetov**, every 480, 1 bus, window 14:00-16:00
  - Letovice, železniční stanice → Šebetov: ok; slots no slot, real 14:06; exact / within 3 / all 1 / 1 / 6; 29 min; typed 245
  - Šebetov → Letovice, u školy: ok; slots no slot, real none; exact / within 3 / all 1 / 1 / 3; 22 min; typed 279

### 290 Cetkovice - Uhřice - Úsobrno - Jaroměřice - Jevíčko

Jevíčko 14:15-18:15 / Cetkovice 15:14-19:14 hourly, one road: one line every 480 on the real minutes, exact, 2 buses (review 18 Dec: the three per-bus lines along the feed needed 3; the first design's 14 → 15 went against it). Off the pattern: Cetkovice 13:14 (skips Jaroměřice; every stop on the line) and the Úsobrno shorts.

- **290**, every 480, 2 buses, window 15:30-17:30
  - Cetkovice → Jevíčko, náměstí: ok; slots 16:14 17:14, real 16:14 17:14; exact / within 3 / all 6 / 7 / 11; 28 min; typed 13 73 133 373 433
  - Jevíčko, náměstí → Cetkovice: ok; slots 16:15 17:15, real 16:15 17:15; exact / within 3 / all 7 / 7 / 9; 29 min; typed 14 74 314 374 434

### 291 Velké Opatovice - Jevíčko - Jaroměřice - Úsobrno - Horní Štěpánov

Both afternoon rounds are through buses with 251 (card 251): 12:15 / 12:57 → 13:27 as 251 (block 291/8 → 251/4), and 14:35 / 15:02 from Boskovice 13:47 as 251 (block 251/7 → 291/7), back on at 15:31 as 251 to Boskovice (block 1998 291/10 → 251/66, the same on 15 Dec; the 28 Sep block 1166 to 251/8 does not hold on 15 Dec).


### 245 Kunice - Lysice

Lysice 13:12, 15:12, 18:17 / Kunice 13:26, 15:26, 18:31: one line every 480 on the real minutes, 1 bus, the turns at Kunice in 0-2 minutes as the real bus makes them (245/10 → 11, 12 → 13, 52 → 51 in the feed). Approximate road: the 18:17 calls at Lysice, škola, not škola točna (named). 16:12 off (the feed's bus of the 15:26; per bus along the feed the line needs 2).

- **245**, every 480, 1 bus, window 15:30-17:30
  - Lysice, pohostinství → Kunice: ok; slots no slot, real 16:12; exact / within 3 / all 3 / 3 / 7; 12 min; typed 76 251 371
  - Kunice → Lysice, pohostinství: ok; slots no slot, real none; exact / within 3 / all 5 / 5 / 7; 12 min; typed 90 265 385

### 313 Lysice - Býkovice - Brťov-Jeneč - Lipůvka - Kuřim

Lysice 12:33-15:33 (škola točna), 16:36, 18:36 (pohostinství) / Kuřim 13:30-16:30, 18:30, 19:30: every 480 on the real minutes, read at Lysice, pohostinství both ways (the line ends there towards Lysice, as half the trips do). 235 + 313 on card 235. next_trip.json now has 313/12 → 313/15 and 313/13 → 313/14 (the regular service of the 28 Sep feed; the first design had taken the 29-30 Oct service).

- **313**, every 480, 2 buses, window 15:30-17:30
  - Lysice, škola točna → Kuřim, železniční stanice: ok; slots 15:33 16:33, real 15:33 16:33; exact / within 3 / all 7 / 7 / 8; 56 min; typed 92 212 272 332 392 452
  - Kuřim, železniční stanice → Lysice, pohostinství: ok; slots 15:30 16:30, real 15:30 16:30; exact / within 3 / all 7 / 7 / 9; 51 min; typed 89 149 269 329 389 449

### 157 Vyškov - Račice - Bukovinka - Křtiny - Habrůvka - Adamov

Four buses, each a Simutrans line on its own trips, every link from the 28 Sep feed and each closing where it starts (review 18 Dec: before, five lines and 6 buses): 157, Vyškov 12:43 to Račice and back, 13:40 to Habrůvka and back, 15:43 to Habrůvka and back, 17:43 to Račice and back (18:20); 157 B, Vyškov 14:05 to Račice and back, 14:43 to Habrůvka and back, 16:43 to Habrůvka, 17:38 to Křtiny, 18:15 to Vyškov (18:52); 157 Adamov, Adamov 11:25 to Bukovinka, 13:06 to Habrůvka, 13:40 to Křtiny, 13:50 to Adamov, 14:55 / 15:36 and 16:55 / 18:01 Adamov – Bukovinka (18:44); 157 Křtiny, Křtiny 14:15 to Bukovinka, 14:36 to Adamov, 15:49 to Bukovinka, 16:36 to Křtiny (16:49). Off the pattern: Křtiny 13:15 to Vyškov, Vyškov 18:43 to Křtiny, Adamov 18:55 to Račice (stops on the lines).

- **157 Adamov**, every 480, 1 bus, window 13:00-15:00
  - Adamov, železniční stanice → Bukovinka: ok; slots 11:25, real 11:25; exact / within 3 / all 1 / 1 / 1; 33 min; typed 144
  - Bukovinka → Habrůvka: ok; slots 13:06, real 13:06; exact / within 3 / all 1 / 1 / 1; 21 min; typed 245
  - Habrůvka → Křtiny, náměstí: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 1; 4 min; typed 279
  - Křtiny, náměstí → Adamov, železniční stanice: ok; slots 13:50, real 13:50; exact / within 3 / all 1 / 1 / 1; 16 min; typed 289
  - Adamov, železniční stanice → Bukovinka: ok; slots 14:55, real 14:55; exact / within 3 / all 1 / 1 / 1; 33 min; typed 354
  - Bukovinka → Adamov, železniční stanice: ok; slots 15:36, real 15:36; exact / within 3 / all 1 / 1 / 1; 30 min; typed 395
  - Adamov, železniční stanice → Bukovinka: ok; slots 16:55, real 16:55; exact / within 3 / all 1 / 1 / 1; 33 min; typed 474
  - Bukovinka → Adamov, železniční stanice: ok; slots 18:01, real 18:01; exact / within 3 / all 1 / 1 / 1; 43 min; typed 60
- **157**, every 480, 1 bus, window 13:00-15:00
  - Vyškov, autobusové nádraží → Račice-Pístovice, Račice, točna: ok; slots 12:43, real 12:43; exact / within 3 / all 1 / 1 / 1; 17 min; typed 222
  - Račice-Pístovice, Račice, točna → Vyškov, autobusové nádraží: ok; slots 13:05, real 13:05; exact / within 3 / all 1 / 1 / 1; 17 min; typed 244
  - Vyškov, autobusové nádraží → Habrůvka: ok; slots 13:40, real 13:40; exact / within 3 / all 1 / 1 / 1; 46 min; typed 279
  - Habrůvka → Vyškov, autobusové nádraží: ok; slots 14:40, real 14:40; exact / within 3 / all 1 / 1 / 1; 42 min; typed 339
  - Vyškov, autobusové nádraží → Habrůvka: ok; slots 15:43, real 15:43; exact / within 3 / all 1 / 1 / 1; 43 min; typed 402
  - Habrůvka → Vyškov, autobusové nádraží: ok; slots 16:40, real 16:40; exact / within 3 / all 1 / 1 / 1; 42 min; typed 459
  - Vyškov, autobusové nádraží → Račice-Pístovice, Račice, točna: ok; slots 17:43, real 17:43; exact / within 3 / all 1 / 1 / 1; 17 min; typed 42
  - Račice-Pístovice, Račice, točna → Vyškov, autobusové nádraží: ok; slots 18:03, real 18:03; exact / within 3 / all 1 / 1 / 1; 17 min; typed 62
- **157 B**, every 480, 1 bus, window 13:00-15:00
  - Vyškov, autobusové nádraží → Račice-Pístovice, Račice, točna: ok; slots 14:05, real 14:05; exact / within 3 / all 1 / 1 / 1; 17 min; typed 304
  - Račice-Pístovice, Račice, točna → Vyškov, autobusové nádraží: ok; slots 14:24, real 14:24; exact / within 3 / all 1 / 1 / 1; 17 min; typed 323
  - Vyškov, autobusové nádraží → Habrůvka: ok; slots 14:43, real 14:43; exact / within 3 / all 1 / 1 / 1; 43 min; typed 342
  - Habrůvka → Vyškov, autobusové nádraží: ok; slots 15:40, real 15:40; exact / within 3 / all 1 / 1 / 1; 42 min; typed 399
  - Vyškov, autobusové nádraží → Habrůvka: ok; slots 16:43, real 16:43; exact / within 3 / all 1 / 1 / 1; 43 min; typed 462
  - Habrůvka → Křtiny, náměstí: ok; slots 17:38, real 17:38; exact / within 3 / all 1 / 1 / 1; 4 min; typed 37
  - Křtiny, náměstí → Vyškov, autobusové nádraží: ok; slots 18:15, real 18:15; exact / within 3 / all 1 / 1 / 1; 37 min; typed 74
- **157 Křtiny**, every 480, 1 bus, window 13:00-15:00
  - Křtiny, náměstí → Bukovinka: ok; slots 14:15, real 14:15; exact / within 3 / all 1 / 1 / 1; 13 min; typed 314
  - Bukovinka → Adamov, železniční stanice: ok; slots 14:36, real 14:36; exact / within 3 / all 1 / 1 / 1; 30 min; typed 335
  - Adamov, železniční stanice → Bukovinka: ok; slots 15:49, real 15:49; exact / within 3 / all 1 / 1 / 1; 39 min; typed 408
  - Bukovinka → Křtiny, náměstí: ok; slots 16:36, real 16:36; exact / within 3 / all 1 / 1 / 1; 13 min; typed 455

### 201 Brno - Ochoz u Brna - Křtiny - Jedovnice

Brno – Jedovnice every 60 at :09 / :01 (all real 13:00-19:00) and the :39 / :31 buses every 480 (13:39-16:39 / 13:31-16:31; the 17:39 is a bus going home to the Jedovnice garage). Křtiny shorts every 480 at the inbound rate (FEWER: the 16:25 and 16:54 stay at Křtiny). 13:56 to Ochoz through Horníkova and 18:39 to Habrůvka off.

- **201**, every 60, 2 buses, window 15:30-17:30
  - Brno, Židenice, nádraží → Jedovnice, garáže ČAD: ok; slots 16:09 17:09, real 16:09 17:09; exact / within 3 / all 16 / 16 / 18; 51 min; typed 8
  - Jedovnice, garáže ČAD → Brno, Židenice, nádraží: ok; slots 16:01 17:01, real 16:01 17:01; exact / within 3 / all 15 / 16 / 18; 48 min; typed 0
- **201 :39**, every 480, 2 buses, window 15:30-17:30
  - Brno, Židenice, nádraží → Jedovnice, garáže ČAD: ok; slots 15:39 16:39, real 15:39 16:39; exact / within 3 / all 6 / 6 / 7; 51 min; typed 278 338 398 458
  - Jedovnice, garáže ČAD → Brno, Židenice, nádraží: ok; slots 15:31 16:31, real 15:31 16:31; exact / within 3 / all 6 / 6 / 6; 48 min; typed 270 330 390 450
- **201 Křtiny**, every 480, 3 buses, window 15:30-17:30
  - Brno, Židenice, nádraží → Křtiny, náměstí: FEWER; slots 15:54, real 15:54 16:25 16:54; exact / within 3 / all 4 / 5 / 12; 40 min; typed 324 353 384 413
  - Křtiny, náměstí → Brno, Židenice, nádraží: ok; slots 15:36 16:06, real 15:36 16:06; exact / within 3 / all 4 / 4 / 10; 34 min; typed 44 365 395 425

### 124 Prosetín - Olešnice

Not modelled here: every trip of 849124 runs on from Vysočina line 124 (JDF Navaznosti M rows); the through line 124 + 849124 is typed on Velkomeziříčsko · Bystřicko.


## Plan and data notes

- 715721 is IDS JMK line 215 (Adamov), not 721: line_numbers maps it.
- The scope's operator is wrong for 21 licences; config reads the operator of each version valid on the day (authoring/operators.json).
- "aut.st." is "autobusové stanoviště" here (IDS JMK) and "autobusová stanice" on Svitavsko: Velké Opatovice and Březová nad Svitavou stops may differ in name between the two sheets.
- Border lines: 273 (Březová nad Svitavou), 274 (Bohuňov) and 301 Bystré into Pardubický kraj; 961 (Prostějov) and 277 / 291 (Horní Štěpánov) into Olomoucký kraj; 124 (Vysočina) typed on Velkomeziříčsko.

## Not checked

- Buses: the JMK register exists now (registers/JMK/2026-12-18); the buses are handed out by the coordinator. Needs are the pipeline's, sized from the slots.
- The page: 04_roster and 06_render were not run.

### JR2027: Děčínsko · Ústecko trains (jr27_decinsko-ustecko.py, 23 Dec 2026, U8 anew 28 Dec)

Shared part, build commands and checks: `jr27_notes/litomericko.md`. Build: `python3 jr27_decinsko-ustecko.py --write` (from `pipeline/local-rail`).

#### Cards
| Card | Every | Round | Trains | Your save |
|---|---|---|---|---|
| U8 Děčín – Rumburk | 120 | 4 h | 2 | nothing built |
| U8 Varnsdorf, Děčín – Varnsdorf | 240 | 4 h | 1 | nothing built |
| U8 Varnsdorf + Rumburk | 480 | 8 h | 1 | nothing built |
| U28 Děčín – Rumburk, with Rumburk – Mikulášovice dolní nádraží and Děčín – Schöna | 120 | 6 h | 3 | nothing built |
| R20, full line Praha – Děčín (on the card of Trains: long distance) | 60 | 6 h | 6 | built to Ústí nad Labem, 5 trains |
| Ex5, full line Praha – Bad Schandau (the same) | 120 | 6 h | 3 | built to Ústí nad Labem, 2 trains |

#### Why so
- **U8 is three lines with 4 trains (28 Dec).** The real trains leave Děčín at :35 to Rumburk, Varnsdorf, Rumburk, Varnsdorf, Rumburk, Rumburk, Rumburk (12:35 to 18:35). One round of both branches (3 trains, the design of 23 Dec) gives each branch every second hour: 4 trains Rybniště – Rumburk between 12:00 and 20:00 where 5 run. "Also at" can't
  change the route, and a pattern of 8 hours as one round would have about 280 entries (limit 255). A train more every 8 h beside the round would leave Děčín in the minute of the Varnsdorf train. So: Rumburk every 2 h, Varnsdorf every 4 h, and one train that goes to Varnsdorf at 13:35 and to Rumburk at 17:35. Two plain lines need 4 trains as well.
  The 18:55 from Rumburk is made up (the unit has to come back): the running times of Os 6651, 11 min at Jedlová. It crosses L4 at Rybniště (19:07) and the 18:35 from Děčín at Jedlová (19:24). At 19:02 or 19:05 it would meet L4 on the open line. At Děčín the three lines take two tracks from :19 to :35.
- **To go back to one line:** legs 6658, 6661, 26054, 26055, every 120, circuit, 3 trains; `_snapshots/ulk-2026-12-28/jr27_decinsko-ustecko.py` has it. Two plain lines every 120 need 4 trains. Both forms are in `TO_CHECK`.
- **U28 is one circuit of four kinds of trains.** The real minutes join them: Rumburk in S:27, out S:31 to Mikulášovice, back L:27, out L:31 to Děčín; Děčín in L:18, out L:40 to Schöna, back S:19, out S:41 to Rumburk. One type (DB 642).
- **U28 at Bad Schandau, 9 min both ways:** all 18 trains Děčín – Rumburk keep their number there and none begins or ends, and Os 5457 (Děčín 5:25) stands there only 1 min, so the train doesn't turn round. The 9 min are a wait in the timetable; the stop is timed because of its length.
- **453 Bruxelles – Praha** runs on three mornings a week: left out, named under Not modelled.
- **Crossings:** U8 at Markvartice and Jedlová (timed both ways), U28 at Mikulášovice dolní nádraží. U8 passes R22 at Chřibská (L:30, S:21): time it there when R22 runs to Rumburk.
- **Liberecký kraj, minutes left free on the road of U8:** Děčín hl. n. out L2 :42 to :45, R14 L:45; in L2 and R14 :07 to :12. U8 is out at :35 and in at :19.
- **Closures:** the Mondays of U28 and Ex5 (to 8 November 2027) are a sentence on the card; the card shows the other days. U8: buses Rybniště – Rumburk 8 – 16 April, Děčín východ – Benešov nad Ploučnicí 9 – 15 October 2027, planned.
- Rail stations of this page in the save: Ústí nad Labem only, none on 081 and 083.

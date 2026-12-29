### JR2027: Českobudějovicko trains (jr27_ceskobudejovicko.py, 28 Dec 2026)

Shared module `jr27_jhc.py` (copied from `jr27_plk.py`), JR2027 for 11–15 Jan 2027, the save of 28 Dec 2026. Change lists and meets: `registers/JHC/try_changes.py` (`--meets`, `--today`, `--cross`). Report: `registers/JHC/2026-12-28/reports/design-trains.md`.

| Card | Every | Trains | Real trains | In the save of 28 Dec |
|---|---|---|---|---|
| Ex7 České Budějovice (jex7) | 120 | 3 | 537 / 534 | Ex7/1 (52), 4 trains; full line in two steps |
| Ex7 Linz (jex7l) | 240, two rounds | 4 | 335 / 332, Czech part to Summerau; then 535 / 530 | – |
| R17 České Budějovice (jr17) | 240, three departures | 4 | 717, 719, 721 / 712, 708, 706 | R17/1 (55), 4 trains; full line in two steps |
| R17 České Velenice (jr17v) | 240 | 3 | 723 / 324 from České Velenice, with Praha odstavné nádraží | – |
| S1 (js1) | 120 | 2 | 8013 + 2159 / 2166 + 8014 | – |
| S1 České Velenice (js1v) | 120 | 1 | 2157 / 2164 | – |
| S1 Dívčice (js1d) | 120 | 1 | 8058 / 8059 | – |
| S6 (js6) | 120 | 2 | 1990 / 1995 | empty Sp190/1 (2149) |

- **Ex7 and R17: two lines each.** One departure in four goes on (Linz, České Velenice).
- **Ex7 without “Also at”** (review of 28 Dec): one line every 120 to České Budějovice, the other every 240 with two rounds in one schedule, Summerau and then České Budějovice, for the same trains. The same departures as with three departures every 240, one train less (7), 41 min at Praha hl. n. every time.
- **Ex7 needs a train standing at České Budějovice whenever another comes in** (confirm round, 28 Dec). A train comes in at :59, one minute after a departure; the game's guard at a Terminal allows one minute (`is_own_slot`: `at - slot > carried + 1`), so on a free departure it would turn at once, and all trains would stand 2 h 41 min at Praha hl. n. for good. Hence the Start sentence and the words in both later steps. In the first step (every 60) the fifth waits until the first train has passed Veselí: at Tábor (:23) the departure of :58 is open for 5 min more, and the fifth would take it.
- **R17 České Budějovice, second step: place the four trains as at the start.** With “Also at” the game has no guard; a train comes in at Praha hl. n. at :12, 27 min after the departure before, and takes that one if it is free. Changed while the trains run, the line settles in the card's round in 8 of 120 tries, placed at Praha hl. n. always. “Leave up to” stays 30 (owner: no short one, `kb/rules/fork-schedule.md`). One train late once by up to 32 min at any stop heals by itself; more than that (51 min at České Budějovice, never at Praha hl. n.) leaves every train an hour off for good, until the four are placed again.
- **R17 stays with three departures every 240:** in the form of Ex7 it would be one round of 24 h with 6 trains, all with a 754.
- **First step** of both, until the track goes on: every 60 to České Budějovice, 5 trains each. The second step stands on the card old → new; `try_changes.py` types both.
- **At Tábor and before nothing moves** when the lines are extended; only Veselí loses its Terminal. R17/1 has Tábor towards Praha at 0; Trains: long distance says 0 → 1, the card names it.
- **At the second step R17/1 goes from 5 trains to 4; the fifth is not needed any more.** It cannot go to R17 České Velenice, which needs a 754 (no wire beyond Veselí).
- **R17 České Velenice waits at Praha odstavné nádraží,** 15 min beyond Praha hl. n., not 3 h 33 min at a platform. R17 České Budějovice stands 1 h 33 min at Praha hl. n. in one turn of three: under To check.
- **R17 České Velenice** is the 723 out and the 324 back. The search over all pairs (R17 with S5 and Ex7 on single track) left only this one without a meet at a halt.
- **S1 is one 650 Strakonice – České Velenice** (vagonweb 8011 → 2155 → 2162 → 8010); the hour between on the Velenice side is a unit of its own (2157 → 2164 → 2161).
- **S1 Dívčice** stands for 8058, 8062 (to Protivín in reality) and 8064.
- České Budějovice: 10 trains at once at L:00 with the coupled pair of S3, so 9 tracks. České Velenice, Číčenice and Protivín need three tracks each (S1, S6, R17, S5, S7, S66).

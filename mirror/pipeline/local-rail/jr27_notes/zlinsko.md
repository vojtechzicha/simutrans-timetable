### JR2027: Zlínsko trains and the shared part of the Zlínský kraj (jr27_zlinsko.py, 22 Dec 2026)

`jr27_zlinsko.py` holds the shared part of the four pages Zlínsko, Kroměřížsko, Uherskohradišťsko, Vsetínsko · Valašsko, and the S11 card. It uses `jr27_msk.py` (change list, track names, page()),
not its Moravskoslezský legs. JR2027, Mon–Fri 11–15 Jan 2027. Save export of 22 Dec 2026, read from `full_export.json` (`rail_line_entries.tsv` there covers the Moravskoslezský lines only). For these lines
the save of 22 Dec equals the one of 2 Dec, entry by entry.

Build: `python3 jr27_zlinsko.py --write`, `python3 jr27_kromerizsko.py --write`, `python3 jr27_slovacko.py --write`, `python3 jr27_valassko.py --write` (each writes `kraj/data/<page>_rail.json`; without
`--write` only the checks; `--changes` prints the change list; `jr27_zlinsko.py --inventory` prints every train of the kraj with its decision).
Not registered in `jr27_parts/`. R18, R18 Luhačovice, Ex2 and Ex2 until 8 April stay cards of Trains: long distance and are shown on Uherskohradišťsko and Vsetínsko · Valašsko; their change lists with
the save's entry numbers are in the parts' `changes` (ids chg-r18, chg-r18l, chg-ld-ex2).

| Card | Route | Every | Round | Trains | Real trains | Save |
|---|---|---|---|---|---|---|
| S11 (z-s11) | Otrokovice – Zlín střed – Vizovice | 30 | 2 h | 4 | Os 14241, 14242 | Os331/1 (1557), 3 → 4 trains |

- **S11:** :19 / :49 at both ends. Crossings: Zlín střed and Lípa nad Dřevnicí (timed both ways), Zlín-Malenovice; each has two platform tracks. Track 1 at Zlín střed and 2 at Malenovice towards Otrokovice are the
  owner's own platform signs (labels in the save: N3 and N2 "Otrokovice [S11, Os331/1]").
- **S1:** five trains, none 12:00 – 20:00: no card. Os303/2 stays empty.

#### Inventory (whole kraj): 587 workday trains
On the four pages' cards 252, on cards of other pages 185, left out with a reason 106, on other pages' lists 44. `check_kraj()` stops on an undecided train and on one decided twice. Cards of other pages are read from
their parts: S9 and R13 Staré Město (Břeclavsko · Hodonínsko), S6 and S6 Sp (Vyškovsko; R56 in the save), S6 branches (Frýdecko · Těšínsko), Ex4, LE, R18, Ex2 (Trains: long distance).
Olomoucký pages (published around the same time): M7 Olomouc – Vsetín, M7 Přerov – Vsetín and M2 Vyškov (Přerov – Chropyně – Kojetín – Nezamyslice / Vyškov) on Přerovsko; R13 Brno – Olomouc and R13 Sp Olomouc – Staré Město on Olomoucko (M2 Uničov – Přerov, also there, does not reach this kraj); R12 (no stop in this kraj) on Zábřežsko · Mohelnicko.
Five single S9 trains (Přerov 6:39, 16:43 and 23:05, Otrokovice 12:46, Uherské Hradiště 4:15) are named on Přerovsko; here S9 is only named as on Břeclavsko · Hodonínsko.

#### Tracks
- The full export has every track tile, signal and platform. Used here: passenger platforms (building with passengers enabled), tiles per track, single and double track between stations, reachability without reversing.
- The owner's **labels** on the map are platform signs with line and save line ("N3: Staré Město u Uh.Hradiště [S5, Os341/1]"). Where a track had to be chosen, they decide.
- A track is typed on a card only where a train stands long or two trains would be sent to one track; otherwise a train takes a free platform track by itself (station boundaries and choose signals).
- Occupancy was laid out over 4 h for every station of these cards with all lines there (this kraj, R18, Ex2, Ex4, S9, R13, S6, S6 Sp, S6 branches, M7 and R13 in the Olomoucký parts of 22 Dec 20:12): enough platform tracks everywhere. Full: Bylnice
  at S:00 (S2, S5, Sp5 on 3 of 3), Uherský Brod at S:53 (3 of 3), Bojkovice at S:36 (3 of 3), Vsetín at S:55 (4 of 4).
- `check_track.py jr27_<page>`: 0 flags on Zlínsko, Kroměřížsko, Uherskohradišťsko; 4 on Valašsko, all S23 at Huslenky zastávka, false (it moves both ways of the first train by 54 min; the second train's real
  minutes cross at Halenkov). All four pages with R18 Luhačovice, S6 and S6 Sp on one layout, S6 Uherské Hradiště and S23 train by train: 0 flags.
- No two lines leave a station the same way within 2 min of each other.
- **Slots against the game's own speed:** the save's learned running times (`run_time`) are 14 min for Vizovice – Zlín, not the real 25. Without a time at Lípa the train to Otrokovice reaches Zlín 13 min after the slot before its own,
  finds it open (window 15) and leaves an interval early. With Lípa timed it does not. The same check over every timed entry of the 13 lines (rules A and B of fork-schedule.md) finds one more early arrival, Sp5 at Bylnice, which rule B holds (Terminal stop).
- Every change list was applied as text (from the written JSON) to a copy of the save's entries, R18, R18 Luhačovice, Ex2 and Ex2 until 8 April included: the result is the card, all 17. No entry that stays is off the track, no added stop with several tracks is without one.
- Two level crossings of these lines (5258,3171 at Postoupky, 5564,3311 at Zlín-Podvesná) are tram track in the export: trains use it. A reader that takes rail only sees a gap there.

#### Works
Sources: `registers/ZLK/2026-12-22/works.md` and Správa železnic's plan of works for the kraj (7 Dec 2026, a PDF on idzk.cz/vlaky-1, every line with its dates). Long works: only 280 and 283, S2 follows them (valassko.md). Everything else in the plan lasts days or at most three weeks
(331 Otrokovice – Zlín střed 17 – 31 May and 1 – 21 July 2027; 340 and 341 in July and September 2027; 305 in August 2027; 303 on single days): the cards keep the regular timetable.

#### Vehicles
vagonweb, read by the coordinator on 22 Dec 2026 (`registers/ZLK/2026-12-22/vagonweb.md`; the 2026 pages of the same numbers, no 2027 page yet): 844 on S11, S4 and S42; 814 on S43; 848 on S5, S5 Bojkovice, S5 Uherský Brod, Sp5 and S53; 846 on S6 Uherské Hradiště and S23; S2 two 832 and one 846. One unit each. The pages name no previous or next train.

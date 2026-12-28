### JR2027: Teplicko · Mostecko trains (jr27_teplicko-mostecko.py, 23 Dec 2026, review worked in 28 Dec)

Shared part, build commands and checks: `jr27_notes/litomericko.md`. Build: `python3 jr27_teplicko-mostecko.py --write` (from `pipeline/local-rail`).

#### Cards
| Card | Every | Round | Trains | Your save |
|---|---|---|---|---|
| U1 Děčín – Kadaň předměstí | 60 | 5 h | 5 | full line, not built |
| U1 (built part) Ústí nad Labem hl. n. – Chomutov | 60 | 3 h | 3 | Os130/1 (2075), placeholder |
| U51 Ústí nad Labem hl. n. – Klášterec nad Ohří | 120 | 6 h | 3 | full line, not built |
| U51 (built part) Ústí nad Labem hl. n. – Chomutov | 120 | 4 h | 2 | Sp130/1 (2079), placeholder |
| U3 Litvínov – Děčín | 120 | 4 h | 2 | Os134/1 empty |
| U3 Ústí, Litvínov – Ústí nad Labem hl. n. | 120 | 4 h | 2 | Os134/2 empty |
| U3 Teplice, Litvínov – Teplice | 60 | 2 h | 2 | Os134/3 empty |
| U5 Ústí nad Labem hl. n. – Most | 60 | 2 h | 2 | Os131/1 empty |
| U6 Radejčín – Teplice | 120 | 4 h | 2 | Os097/1 empty |

#### Why so
- **U51 and U3 Ústí could be one circuit of 4 trains** instead of 3 + 2: both have a single RegioJet 650, and at Ústí one comes in as the other goes out (L:23 / L:48 and S:08 / S:32). They stay apart, because no source shows the same unit on both, Sp 1464 really has two units, and the save has a line for each.
- **U3 to Děčín is a line of its own** because it runs with two coupled RegioJet 650 on workdays.
- **U3 Teplice has RegioJet 640,** another type, and skips Osek, Háj u Duchcova and Jeníkov-Oldřichov.
- **U1 built part has 3 trains, not 4** as the older card on Trains: PID. The real minute at Ústí (in :57, out :58) is enough: without the stops between Most and Ústí the trains stand 41 min at Most and 32 min at Ústí nad Labem hl. n.
- **Ústí nad Labem západ is timed on the built parts.** From Ústí :58 to the slot at Most :00 are 62 min, more than the interval of 60, and from Most L:26 to Ústí L:48 142 min, more than 120. The game would take a train that comes at its normal time for a late one and send it off at once.
- **Ústí nad Labem západ – Most is single track in the save:** 367 tiles from 2039,1163 to 1814,1304, a loop of 49 tiles (one track each way), 137 tiles from 1786,1332 to 1721,1403, then two tracks to Most. The real line has two tracks. Trains towards Most have a track of their own for the first 40 tiles behind Ústí nad Labem západ. Simulated tile by tile by the reviewer (`registers/ULK/2026-12-22/reports/review_trains_28dec.md`): on time U1 and U51 wait 0.4 min at most, with trains 15 % or 30 % slower up to 0.5 and 1 min, 50 % slower up to 25 min without a lock. One train 10 or 20 min late costs another one up to 9.5 min, and all are on time again within 45 min. So U51 can follow U1 at once. The 28 min of 23 Dec came from a simulation that let the trains towards Most use the other track; it isn't confirmed.
- **Two RegioJet 650 can't be coupled in the pakset yet** (`prev: []` / `next: []` in the family file; ČD's 650.2 can). U3 to Děčín needs it when it is built.
- **Tracks:** Most 4 (U1 to Chomutov), 2 (U51 to Chomutov), 1 (both to Ústí); U12 has 3 and 5, U13 5, R25 10. Ústí hl. n. 2/5 (U1) and the short 1A/9 (U51). Chomutov 5 (U1), 3 (U51). Ústí západ 2 out, 1 in; track 4 stays free for U32 Litoměřice.
- **U5 runs to Most every hour.** Really 6 trains a day each way do, two of them in the afternoon, and turn there in 1 min (in :27, out :28). To Bílina and to Most it takes the same two trains, and without it Bílina – Most would have 12 trains between 12:00 and 20:00 instead of 14. Every second train to Most would be 4 against 2 real ones and needs a second line and card without saving a train; and the 8 also stand in for R15, 4 real trains there that the game doesn't have yet.
- **Bus connections:** in the bus data of 22 Dec no connection mark of the kraj's lines names a train; all are between buses. Teplice, Bílina, Most and Chomutov are timed on U1 and U51, so the trains don't run ahead there.
- **Os131/2 Most - Štětí [U5]** has no trains and no such line in JR2027: on the list to delete. U5 is Os131/1.
- **Ústí nad Labem hl. n. with everything built** has 7 trains at S:17 for a minute and 6 tracks. Nothing of it matters for the parts to type now (4 at once).
- **Works:** one track Chomutov – Kadaň-Prunéřov to 28 May 2027 and Kyjice – Chomutov all year are in the yearly timetable already. U1 and U51 are timed at Kadaň-Prunéřov, where they cross.

#### A trap
`jr27_ustecky.py` (the older U1 card) cuts every train of code 4001 to the built stations when it is imported. Import it in no check that needs the whole U1.

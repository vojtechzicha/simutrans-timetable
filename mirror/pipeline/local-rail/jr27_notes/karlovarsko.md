### JR2027: Karlovarsko trains (jr27_karlovarsko.py, 28 Dec 2026)

**Shared module `jr27_kvk.py`** (pages karlovarsko, chebsko, sokolovsko). It imports `jr27_plk.py` (never changed) for the builder, the altered legs and the change lists, gives it the save of 28 Dec 2026 instead of the one of 22 Dec, and has its own `check_kraj()` and `main()`.
- Build: `python3 jr27_<page>.py --write` (from `pipeline/local-rail`); `--changes` prints the lists; `python3 jr27_kvk.py --inventory` every train of the kraj with its decision.
- `python3 -X utf8 registers/KVK/try_changes.py` (from `pipeline`) types the lists for later into a copy of the save.
- `repair()`: RE 5283, 5284, 5287, 5288, 5292 pass Schirnding and have only Cheb as a stop in the data; Schirnding is taken from their locations. `boards.py` does not know them (one stop): the five "not in the data" lines of R33 in `--audit`.
- Most trains of the kraj have no stored line code; the cards carry the number of the printed table (140 – 149, 178; `works_2027.md`), as 238 or 227 on other pages. U2 (4002) is stored only Chomutov – Perštejn, S57 (1057) only as far as Žlutice.

| Card | Every | Round | Trains | Real trains behind it | Save of 28 Dec |
|---|---|---|---|---|---|
| U2 Cheb (u2-cheb) | 120 | 8 h | 4 | 7009, 7062, 7061, 7010 | Os140/1 (2504) empty |
| 142 Johanngeorgenstadt + Nové Hamry (os-johann) | 120 | 6 h | 3 | 19814, 19815, 19838, 19839 | – |
| 149 Mariánské Lázně + Bečov (os-ml) | 120 | 4 h | 2 | 7109, 7110, 7127, 7128 | – |
| 141 Merklín (os-merklin) | 120 | 2 h | 1 | 27008, 27009 | – |
| S57 Bečov nad Teplou (s57-becov) | 120 | 6 h | 3 | 16716 / 16720 out; 16721, 16723, 16773 back | – |
| S57 Žlutice (s57-zlutice) | 120 | 4 h | 2 | 16716 / 16720 out; 16723, 16773 back | Os161 (2188), 2 trains |
| R15 (r15-cheb) | 120 | 10 h | 5 | 610, 613, depot 606, 613 | R15/1 (109), 2 trains |

- **U2 Cheb:** at Klášterec 7009 is in at 17:18 and 7062 out at 17:28, 7061 in at 16:31 and 7010 out at 16:40. As two lines (Cheb – Klášterec 6 h, Karlovy Vary – Klášterec 4 h) it needs 3 + 2 trains.
  vagonweb (2027): 7009 and 7062 are both 847, 7059, 7061, 7008 and 7010 all 844, so both turns are possible; no page names them. 7031 (Cheb 17:35 – Karlovy Vary 18:30) does **not** run on as 7011 (18:32 to Klášterec): it comes from 7008 and goes on as 7049 the next morning. 7306 (Karlovy Vary 18:32 – Cheb) is P1Z's unit: 1668 → 7306 → 7309.
- **Two circuits in Karlovy Vary dolní nádraží:** each of the pairs (Johanngeorgenstadt / Nové Hamry, Mariánské Lázně / Bečov) closes with real minutes only. Apart they need 2 + 2 and 2 + 1 trains.
- **S57:** the built line has Rakovník :48, Blatno :53, Oráčov towards Rakovník :14, every 60. Both new lines keep these minutes. West of Blatno the hourly crossing is at Chyše (out in :59, out :01; back in :59, out :00, the real 16720 / 16723); that needs Žlutice :42 towards Rakovník, so the train from Bečov waits there.
  The other form with real minutes (To check) was tried on the single track: no meeting between stations; 3 + 2 trains too.
- **S57 units (vagonweb 2027, all 814):** 16711 → 16716 → 16725, and Sp 1590 → 16721 → 16724: the real units change between the Žlutice and the Bečov trains at Rakovník.
- **R15:** the save's R15/1 ends at Ústí nad Labem hl. n., though the track runs on to Chomutov (empty R15/2). ULK keeps Ústí západ – Most, single with one loop, for U1 and U51.
  Chomutov – Kadaň-Prunéřov one track (to 28 May 2027) and Kyjice – Chomutov (all year): checked against U1 6828 / 6829 every 60, U51 1464 / 1465 every 120, U2 shuttle 17626 / 17627: no meeting between stations.
- The coordinator's facts of 28 Dec (Ústecký session): U2 to Karlovy Vary and Cheb is ours, the shuttle Kadaň-Prunéřov – Klášterec and U16 are theirs. 7070 and 7073 (Chomutov – Klášterec at night) stand under Left out here and in `jr27_lounsko-chomutovsko.py`.

- **Slots after a long stand:** U2 comes into Karlovy Vary 29 min after the L:45 of the hour before, 148 Aš město into Cheb 15 min after S:50. With "Leave up to 30" such a train could take the slot that is just over. For U2 (hidden time in the round) the engine's rule B holds it at the Terminal stop, for 148 Aš město rule A (`kb/rules/fork-schedule.md`). U2 needs the right number of trains and the start given on the card.
- **Two tracks Klášterec – Cheb:** real trains meet on the open line on most sections (Klášterec – Perštejn, Stráž – Ostrov – Dalovice, Karlovy Vary – Chodov, Nové Sedlo – Královské Poříčí, Sokolov – Cheb); the closure plan closes "one track at a time" between Stráž and Hájek.
- **Tracks in the lists** (traced in the save): R15 takes track 3 at Chomutov towards Cheb (track 2 towards Praha; both stand there L:57 – S:00) and S57 track 2 at Blatno u Jesenice towards Žlutice (3 stays for Rakovník). Both can be reached from the line they come from and lead to the end where the new track begins.
- **Vehicles:** the cards name one type and its object, nothing more (owner, 28 Dec). On U2 a part of the real trains is 847. Types from the 2027 formations in `registers/KVK/2026-12-28/vagonweb.md`; 142 (844) from the 2026 pages and the kraj's and ČD's notice of 1 Dec 2026; agilis 650 and DB 612 as the pakset's sources have them for 2026 (no page found). R15 changes its engine at Ústí nad Labem.

#### Checks (28 Dec 2026)
421 workday trains of the kraj: 297 on cards, 60 on cards of other pages (P1Z, U2 shuttle, U51), 64 left out. No head-on meeting on single track between all lines of the three pages, P1Z, U1, U51, U16, R25, Ex36 and P14. `check_track.py`: 0 flags on each page. `try_changes.py`: S57, R15 and Ex6 can be done as worded.

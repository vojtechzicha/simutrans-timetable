### JR2027: Svitavsko trains (jr27_svitavsko.py, 11 Dec 2026)

Pilot sheet Svitavsko, okres Svitavy. JR2027 (our copy of 2 Dec 2026; the zip of 4 Dec on the CIS server differs only by two trains
elsewhere), Mon–Fri 11–15 Jan 2027. Save export of 2 Dec 2026.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| 261 | Svitavy – Polička – Skuteč | 120 | 4 h | 2 | Os 15308 / 15311 | not built |
| 261 short | Svitavy – Pustá Kamenice | 120 | 2 h | 1 | Os 15330 / 15339 | not built |
| 017 | Česká Třebová – Moravská Třebová | 60 | 2 h | 2 | Os 24769 / 24772 | not built beyond Třebovice v Čechách |
| 018 | Choceň – Litomyšl | 180 | 3 h | 1 | Os 15018 / 15023 | not built |

Built already and unchanged: 010S, 260 Os, 260 Sp (jr27_local_mb.py), R19 (jr27_ld_brno.py).

**How to build.** `build_trains.py part jr27_svitavsko.py` stops with StopIteration: a part must be registered in `jr27_parts/*.json`, and
its name goes without `.py`. Not registered (11 Dec). Checks only: `RAIL_YEAR=2027 python3 jr27_svitavsko.py`. The part as JSON, as
`kraj/full_south.py` does it: add `RAIL_PART=<file>.json`. Fragment, if it should join Trains PID:
`{"sheet": "pid", "parts": [["jr27_svitavsko", "Svitavsko", "", []]], "save": {"l261": [678], "l017": [679], "l018": [653]}}`.
The preview `data/_logs/jr27_svitavsko.html` was made with the part registered in memory only. `--inventory` prints every train.

#### Trap in the shared load(): trains published as Mon–Thu + Fri
`base.load()` counts a train as a workday train only when ONE record runs on all five days. Os 15304, 15305, 15308, 15309, 15310 and 15311 (the
afternoon of 261), 4779 and 4786 are two records each, Mon–Thu and Fri, so it drops them without a word. `load()` in jr27_svitavsko.py merges them
(same stops and minutes only). Nationwide 143 train numbers of that week are covered only by several records together, 68 of them with the same minutes
throughout. The other parts still drop theirs (Os 5030 on 010, for one; also Kolín – Rumburk and Liberec – Pardubice R trains).

#### Design
- **261:** hourly from Svitavy 12:02 – 18:02, to alternating ends: 12 Pustá Kamenice, 13 and 15 Skuteč, 14 Čachnov, 16 Skuteč, 17 Pustá Kamenice,
  18 Skuteč (– Žďárec). Back into Svitavy hourly at :57: 13 Pustá Kamenice, 14 Borová, 15 Skuteč, 16 Čachnov, 17 Skuteč, 18 Pustá
  Kamenice, 19 Skuteč. From Skuteč the trains leave only at S:31, so the Skuteč line must leave Svitavy at S:02 (16:02, 18:02; the weekend
  trains run these minutes all day); leaving at L:03 it would lose the Čachnov crossing. The other hours end at Pustá Kamenice,
  the middle one of the three real ends (Borová, Pustá Kamenice, Čachnov). The real 13:00 and 15:03 run to Skuteč: in the game they end at Pustá Kamenice.
- 261 back leg is 15311, not 15309 (Svitavy :58), which would miss S:02 and need a 3rd vehicle. The 5-min Svitavy turn fits the real minutes; whether
  the real units turn that way is not known.
- Polička and Čachnov are timed in both directions: crossings, and they hold the long all-stops run.
- **017:** hourly 13:11 – 17:11 and 13:19 – 17:19. Třebovice v Čechách towards Česká Třebová (4 min) is timed: the train waits there before the main line.
- **018:** from Litomyšl exactly every 3 h (9:37, 12:37, 15:37, 18:37); from Choceň 10:39, 14:53 (from Česká Třebová) and 17:39 only
  roughly, so that end is approximate. 180 is new on rail: offset by the usual rule (real − 60) mod 180. Every 120 would also take 1 vehicle (18 min at Choceň
  instead of 1 h 18 min) but run 12 trains a day for the real 7.
  **1 h 18 min at Choceň is over the owner's 20 min.** With the Vysoké Mýto shuttles (Orlickoústecko, not designed) one circuit fits the real minutes:
  Choceň :39 → Litomyšl → Choceň :21, :39 → Vysoké Mýto město :53, :06 → Choceň :21, every 180, still 1 vehicle, 18-min stays. Only if the same
  vehicles run both. Until then: 018 takes the Choceň :39 slot of every third hour from those shuttles.

#### The save, per line
Evidence is only which stations the save's rail lines call at (`rail_lines.tsv`, `rail_line_entries.tsv`); a station built without a line would not show.
- **261, 261 short:** Svitavy only. The save's Os261/1 (678) is an empty placeholder. No Built part.
- **017:** Česká Třebová and Třebovice v Čechách (both on Os270/2 to Lanškroun, 671). Os017/1 (679) is empty. Recommended: no Built part, because it
  would be a Česká Třebová – Třebovice shuttle that no real train runs, over track Os270/2 already serves, and the train would stand 33 min on the main
  line. If wanted: every 60, Česká Třebová offset 11, Třebovice v Čechách offset 49, 1 vehicle.
- **018:** Choceň only. Os018/1 (653) is empty. No Built part.
- **010S, 260 Os, 260 Sp, R19:** every station, with trains (4, 1, 2, 5; as on the cards). The save's Svitavy-Lačnov is the timetable's Opatovec.

#### The four built cards
Rebuilt from JR2027: same values as the published sheets, so still right. `pnpm built` shows all four as changed: the 2027 minutes are not ticked as
typed yet. Vehicles differ from the save: the cards say ČD 650 for 260 Os and 260 Sp, the save runs 841.2 Pardubický kraj (260 Os) and a 362 with
Bdmtee coaches (260 Sp).
On workdays after 13:04 the next Os to Letovice is 19:04 (Sp in between); the card keeps every 2 h.

#### Inventory: 130 workday trains stop in okres Svitavy (55 new cards, 41 built cards, 34 not modelled)
`okres_inventory()` stops the build on an undecided one.
- **261** (9): Svitavy – Skuteč 5:01, 15:03, 16:02, 18:02 (to Žďárec u Skutče); Skuteč – Svitavy 4:35 (from Žďárec), 6:41, 14:31, 16:31, 18:31.
  (6:41, Os 15303, school days.)
- **261 short** (9): Svitavy – Pustá Kamenice 8:02, 10:02, 12:02, 17:03; back 6:02, 9:03, 11:03, 13:02, 18:02.
- **017** (24): Česká Třebová 5:44, 6:34, 8:16, 10:16, 12:16, 13:11 – 17:11 hourly, 18:20, 20:16; Moravská Třebová 5:02, 5:52, 6:42, 7:11, 9:11, 11:11,
  13:19 – 17:19 hourly, 19:16.
- **018** (13): Choceň 4:48, 6:00, 7:00, 10:39, 17:39, 22:34; Litomyšl 4:03, 5:41, 6:41, 9:37, 12:37, 15:37, 18:37.
- **010S** (4): 5015, 5017, 5018, 5020. **260 Os** (12): 4761, 4765, 4767, 4769, 4771, 4777, 4779; 4760, 4770, 4772, 4774, 4778. **260 Sp** (7): 1751,
  1755, 1757, 1759; 1752, 1754, 1756. **R19** (18): 861 – 875 odd, 879; 860 – 876 even.

Not modelled (34):
| Trains | Why |
|---|---|
| Os 15321 (Borová 3:50), 15337 (14:13), 15322 (Svitavy 6:02), 15334 (22:40): Svitavy – Borová u Poličky | short workings, early, late and one of the afternoon's hourly ones; the line slots cover them |
| Os 15304 / 15307 Svitavy 14:02 – Čachnov, back 16:00 | one pair; covered by the slots |
| Os 15360 / 15361 Svitavy 7:03 – Polička, back 8:06 | one pair, school days |
| Os 15302 Česká Třebová 12:04 – Svitavy (39 min) – Skuteč | one train one way; the owner may want it |
| Os 24750, 24782 / 24751, 24781 Moravská Třebová – Třebovice v Čechách | first and last trains |
| Os 15052 Česká Třebová 14:27 – Choceň – Litomyšl | one train one way |
| Os 4788 / 4773 Letovice 15:04 – Březová, back 15:40; 4786 / 4781 (23:05 / 3:44) | one pair a day plus the night pair |
| Os 4762, 4784 Letovice – Svitavy; 4764, 4766, 4782 Svitavy – Česká Třebová; 4763, 4789 Česká Třebová – Svitavy; Sp 1750 Letovice – Ústí nad Orlicí | early and late trains of 260 |
| rj 578, 579; RJ 1040, 1042, 1049, 1053 | single long-distance trains, on the long-distance sheet's own Not modelled list |
| rj 52, 270 | the last Ex3 trains to Praha (real trains of the Ex3 cards), the only ones that also stop at Svitavy |

Not every workday, so not counted: Os 24764 (Moravská Třebová 12:54, Fridays), Os 15332 (Svitavy 20:02 to Borová, Fridays on to Pustá Kamenice).
Weekends and holidays only: Moravská Třebová – Chornice – Dzbel (Os 24740 – 24747, four pairs), R 2055 / 2058 Česká Třebová – Brno, Litomyšl 21:31 –
Česká Třebová and back 22:55, and the weekend trains of all four lines. Leo Express 1240 / 1243 / 1244 / 1247 Praha – Brno stop at Svitavy every day
from 1 March 2027 (the long-distance sheet says they do not run every workday; its rj 578 time, Brno 7:25, should be 4:27).
Jevíčko has no passenger train on any day. Chornice and Městečko Trnávka have them on weekends only.
Neighbours that share track but do not stop in the okres: Choceň – Vysoké Mýto město shuttles, Česká Třebová – Lanškroun, Skuteč – Pardubice.

#### Checks (RAIL_YEAR=2027)
- `check_track.py jr27_svitavsko`: 43 game runs 12 – 21 h, no flags. It covers only these four lines, not the shuttles and Lanškroun trains on shared track.
- `check_meetings.py` (through the module, so that the merged trains exist): 15308 × 15311 at Čachnov, 15308 × 15339 and 15330 × 15311 at Polička,
  24769 × 24772 at Mladějov na Moravě; 018 and 261 short never meet themselves. No conflict.
- `check_followers.py … all`: nothing behind a timed stop. Only 017 at Třebovice v Čechách going out (not timed): RJ 1 – 2 min behind at :18½, where 017 leaves the main line.
- `jr27_audit.py`: RUNON (15302, 15310) and THIN (261 short, 018: one real train each way-pattern 13 – 20 h), explained above.
- Same stop and minute: Polička S:30, 261 and 261 short, opposite directions (the crossing).

#### Works (cd.cz, read 11 Dec 2026)
ČD's works list, filtered by line, for 11 and 14 Dec, 11 and 13 Jan, and mid-month Feb – Jun and Sep 2027. Nothing on 261, 018, 238 or 010.
- **017:** buses Česká Třebová – Moravská Třebová until 14 Dec 2026, 13:00 (notice 25560, cz-k017-2027vyluka01).
- **260:** Česká Třebová – Svitavy, 14 – 18 Dec 2026, 6 – 17 h: buses for the Os, other trains up to 10 min late (26182, cz-k260-2027vyluka01). Also 26 Nov – 11 Dec (25566).
- **270:** Česká Třebová – Třebovice v Čechách, 13 Dec 2026 – 1 Feb 2027: delays only (26163).
All end before the modelled week or only delay: listed, not modelled. The CIS cancellations of December for these trains match them (sampled).

#### Vehicles to look up
Os 15308 / 15311 (261), 15330 / 15339 (261 short), 24769 / 24772 (017), 15018 / 15023 (018). Also whether the same units run 261 and 261 short, and
018 and the Vysoké Mýto shuttles (Os 15016, 15057).

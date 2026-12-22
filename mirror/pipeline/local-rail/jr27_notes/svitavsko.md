### JR2027: Svitavsko trains (jr27_svitavsko.py, 11 Dec 2026, reviewed 22 Dec 2026)

Sheet Svitavsko, okres Svitavy. JR2027 (our copy of 2 Dec 2026; the zip of 4 Dec on the CIS server differs only by two trains
elsewhere), Mon–Fri 11–15 Jan 2027. The game: `local-rail/data/raw/save/2026-12-22/full_export.json`, decisions per line in `registers/PAK/2026-12-22/save/line_decisions.tsv`.
Part JSON: `RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/svitavsko_rail.json python3 jr27_svitavsko.py`; it has `changes` and `sections.delete` for "In the game".

#### Review of 22 Dec 2026
- Every typed value read again with a reader of its own: all are real minutes, but Čachnov S:02 on 261 short (the real train leaves at S:00).
- Real / typed 12:00 – 20:00: Svitavy – Pustá Kamenice 7 / 8 out, 6 / 8 back; Pustá Kamenice – Čachnov 5 / 8 out, 4 / 8 back; Skuteč 4 / 4 out, 3 / 4 back; 017 7 / 8 and 6 / 8; Litomyšl 2 / 2 out (the typed 14:39 for the
  real 14:53), 3 / 3 back; **Choceň – Vysoké Mýto město 9 / 8 each way**.
- **261 short runs on to Čachnov** (until the review it ended at Pustá Kamenice and left Čachnov one train short on the way out). Out as Os 15306 (Svitavy 15:03 – Čachnov 16:00), back as Os 15307 two minutes later (16:02).
  Still one train. Os 15307 stands 1 min at Polička (16:29 – 16:30); in the game the train comes in at :31, leaves at once and is in Svitavy at :58, out again at L:03. The slot at Polička stays the real :30. The 261 to Skuteč waits for it at
  Polička until :31 and wins the minute back at Čachnov (in :59, out :00). At Čachnov 261 short stands S:00 – :02 and the Skuteč trains L:49 – L:00: two tracks. `check_track.py` flags this one meeting Polička – Sádek u Poličky.
  In the part: the leg `15307 later` (load()) and `typed` (build_line()).
- **Vysoké Mýto, one short each way:** the ninth is the pair through to Česká Třebová (15052 Česká Třebová 14:27 – Litomyšl 15:33, 15051 Vysoké Mýto město 14:36 – Česká Třebová 15:23). It is also the ninth Os
  Choceň – Česká Třebová each way. As a line every 480 it costs **two** more 841.2 (Česká Třebová 14:27 – Vysoké Mýto město 15:07, next slot there 22:36, back at 23:23, after the 22:27 slot), and 15051 (Vysoké Mýto 14:39 – Choceň 14:50) meets the typed 14:39 from Choceň on the single track; the real train of that hour leaves
  Choceň at 14:28. Left out, named on the card and under Left out.
- **018, how real it is** (vagonweb 2026): Os 15018 (Choceň 17:39) runs with two cars, one for Litomyšl and one for Vysoké Mýto město; Os 15016 and 15023 are one car on workdays. The game joins the two on the way back from
  Litomyšl, because the second car has to get back to Choceň within the 3 hours. The coupling has not been tried in the game. The way out is on the card: 018 Vysoké Mýto with one round trip only (Choceň 159, Vysoké Mýto město 126), no coupling.
- Vysoké Mýto město needs two tracks in both forms.
- 260 Os is one 841.2 on most days (vagonweb 2027, Os 4771), two coupled in the game; 260 Sp a 362 with two Bdmtee, as in the game; their cards on Trains: PID say 650. All eight Sp pass Opatov the whole year, as the card has it.
- Track in the game: 018 62 tiles from Choceň, to just after Dvořisko; 017 24 tiles after Třebovice v Čechách; 261 9 tiles after Svitavy. Empty lines: Os261/1 (678), Os017/1 (679), Os018/1 (653), Os018/2 (654).
- Formations: one `VZ-CeskeDrahy-841_2-pardubickykraj-841_2` on every line here (vagonweb 2026: Os 24773 as text, Os 15308, 15018 and 24769 read as pictures on 11 Dec).

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| 261 | Svitavy – Polička – Skuteč | 120 | 4 h | 2 | Os 15308 / 15311 | not built |
| 261 short | Svitavy – Čachnov | 120 | 2 h | 1 | Os 15306 / 15307 | not built |
| 017 | Česká Třebová – Moravská Třebová | 60 | 2 h | 2 | Os 24769 / 24772 | not built beyond Třebovice v Čechách |
| 018 Litomyšl | Choceň – Litomyšl, then Choceň – Vysoké Mýto město | 180 | 3 h | 1 | Os 15018 / 15023, 15056 / 15025 | not built |
| 018 Vysoké Mýto | Choceň – Vysoké Mýto město, three times | 180 | 3 h | 1 | Os 15020, 15056 / 15025, 15022 / 15059 | not built; couples with 018 Litomyšl |

Built already, shown from other sheets: 010, 260 Os, 260 Sp (jr27_local_mb.py), R19 (jr27_ld_brno.py).

#### Trains published as Mon–Thu + Fri
Os 15304, 15305, 15308, 15309, 15310 and 15311 (the afternoon of 261), 15332, 4779 and 4786 are two records each. The shared `base.load()` merges such trains since 11 Dec 2026. Checked on 22 Dec for all four parts of the
kraj: 445, 145, 131 and 467 workday trains, the same as a reader of its own finds. Not taken, because they change number on Friday: Os 6242 / 6262 and 6245 / 6265 (031, Pardubice centrum 14:28 and Hradec Králové 15:04).

#### Design
- **261:** hourly from Svitavy 12:02 – 18:02, to alternating ends: 12 Pustá Kamenice, 13 and 15 Skuteč, 14 Čachnov, 16 Skuteč, 17 Pustá Kamenice,
  18 Skuteč (– Žďárec). Back into Svitavy hourly at :57: 13 Pustá Kamenice, 14 Borová, 15 Skuteč, 16 Čachnov, 17 Skuteč, 18 Pustá
  Kamenice, 19 Skuteč. From Skuteč the trains leave only at S:31, so the Skuteč line must leave Svitavy at S:02 (16:02, 18:02; the weekend
  trains run these minutes all day); leaving at L:03 it would lose the Čachnov crossing. The other hours end at Čachnov,
  the furthest of the three real ends (Borová, Pustá Kamenice, Čachnov). The real 13:00 and 15:03 run to Skuteč: in the game they end at Čachnov.
- 261 back leg is 15311, not 15309 (Svitavy :58), which would miss S:02 and need a 3rd vehicle. The 5-min Svitavy turn fits the real minutes; whether
  the real units turn that way is not known.
- Polička and Čachnov are timed in both directions: crossings, and they hold the long all-stops run.
- **017:** hourly 13:11 – 17:11 and 13:19 – 17:19. Třebovice v Čechách towards Česká Třebová (4 min) is timed: the train waits there before the main line.
- **018:** from Litomyšl exactly every 3 h (9:37, 12:37, 15:37, 18:37); from Choceň 10:39, 14:53 (from Česká Třebová) and 17:39 only roughly, so that end is approximate. 180: offset by the usual rule
  (real − 60) mod 180. The real 17:39 leaves Choceň with two units, and one stays at Vysoké Mýto město (vagonweb 2026). So two lines, both every 180: 018 Litomyšl leads, 018 Vysoké Mýto
  rides behind it for four of its six runs and carries "Couple with 018 Litomyšl, wait up to 10 min" at one entry only (Vysoké Mýto město, offset 6). Both stand 18 min at Choceň.

#### The four built cards
010 is typed as on the card. 260 Os, 260 Sp and R19 still have the 2026 minutes in the game (to type: line_decisions.tsv). Vehicles differ from the save: the cards say ČD 650 for 260 Os and 260 Sp, the save runs 841.2 Pardubický kraj (260 Os) and a 362 with
Bdmtee coaches (260 Sp).
On workdays after 13:04 the next Os to Letovice is 19:04 (Sp in between); the card keeps every 2 h.

#### Inventory: 131 workday trains stop in okres Svitavy (57 new cards, 41 built cards, 33 not modelled)
`okres_inventory()` stops the build on an undecided one.
- **261** (9): Svitavy – Skuteč 5:01, 15:03, 16:02, 18:02 (to Žďárec u Skutče); Skuteč – Svitavy 4:35 (from Žďárec), 6:41, 14:31, 16:31, 18:31.
  (6:41, Os 15303, school days.)
- **261 short** (11): Svitavy – Pustá Kamenice 8:02, 10:02, 12:02, 17:03; back 6:02, 9:03, 11:03, 13:02, 18:02; Svitavy – Čachnov 14:02, back 16:00.
- **017** (24): Česká Třebová 5:44, 6:34, 8:16, 10:16, 12:16, 13:11 – 17:11 hourly, 18:20, 20:16; Moravská Třebová 5:02, 5:52, 6:42, 7:11, 9:11, 11:11,
  13:19 – 17:19 hourly, 19:16.
- **018** (13): Choceň 4:48, 6:00, 7:00, 10:39, 17:39, 22:34; Litomyšl 4:03, 5:41, 6:41, 9:37, 12:37, 15:37, 18:37.
- **010** (4 of its trains): 5015, 5017, 5018, 5020. **260 Os** (12): 4761, 4765, 4767, 4769, 4771, 4777, 4779; 4760, 4770, 4772, 4774, 4778. **260 Sp** (7): 1751,
  1755, 1757, 1759; 1752, 1754, 1756. **R19** (18): 861 – 875 odd, 879; 860 – 876 even.

Not modelled (33):
| Trains | Why |
|---|---|
| Os 15321 (Borová 3:50), 15337 (14:13), 15322 (Svitavy 6:02), 15332 (20:02, Mon – Thu), 15334 (22:40): Svitavy – Borová u Poličky | short workings, early, late and one of the afternoon's hourly ones; the line slots cover them |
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

#### Works
`registers/PAK/2026-12-22/works_2027.md` (22 Dec 2026): no line of the kraj is closed for two months or more in this timetable. Nothing to change on the cards; none is named there.

#### Vehicles
Read: `registers/PAK/2026-12-22/vagonweb.md`.

### JR2027: Trutnovsko trains (jr27_trutnovsko.py, 12 Dec 2026)

**15 Dec 2026, first part published** (`kraj/sheets/trutnovsko.json`, owner's request): R10, 032, and from other parts 031 Jaroměř, 031 Os, 020, V41
(Hradecko · Jičínsko) and R14 (`jr27_r14.py`, Arriva; home Liberecko). When those sheets come, their cards move there with their marks
(`trutnovsko#t-l020` -> `hradecko-jicinsko#t-l020` …). 044, 047, 040 Vrchlabí, 042, 043 are designed but not on the page.
- **Track:** Hradec Králové – Jaroměř built as a skeleton in the save `Hradec-Jaromer` (autosave of 15 Dec 14:15 + the line; script
  `simutrans-map/tools/hradec-jaromer/gen.py`, method of `tools/r9-jihlava`). Single track, 3 tracks at Předměřice and Smiřice, 4 platform tracks at Jaroměř.
- **R10 is two coupled lines** (vagonweb 2026, R 933 / 929 / 924: four or five coaches Praha – Trutnov, one to three Praha – Hradec; 362 to Hradec,
  754 beyond): R10 Trutnov (primary, save R10/1) and R10 Hradec coaches (joins, save R10/1a; 2 vehicles). The old r10t-built to Hradec is replaced by
  a built part to Jaroměř (3 vehicles).
- **032 is two 847 units**, parting at Starkoč (svc 5203 HK – Starkoč – Broumov – Meziměstí rides with 5204). In the built part one train. For the full line
  make the Broumov unit its own line, joining 032 at Hradec and at Starkoč (both 4 h, 2 vehicles), and take those trains off Náchodsko's 026 Broumov.
- **Tested** on a copy of the save: 12 + 9 game hours with every card's line at its real minutes and train count; none of the new trains stuck (only they were watched), coupling on time. A third run (13 h) used the
  save's own entries with the changes the cards tell (R10/1, R10/1a, R10/2, Sp031, Sp040 with Kolín – odstavné koleje střed). R14A's yard at Pardubice (3737–3747, 2155–2159,
  30 tiles) has no track to the station in the save, so the card drops those entries.
- **Independent check (15 Dec 2026):** all typed values right; it found R10/2's Hradec Králové departure set to All off in the save (nobody boards; on the card now), unclear copy
  instructions and stop type names, and missing Leave up to values. The test runs could not see boarding.
- **Pardubice centrum counts as built** (owner, 15 Dec 2026, builds it first): 031 Jaroměř is a full line and R14's built part starts there. The test runs turned both at Pardubice hl. n.; the
  turns at centrum (13 and 8 min) are real but not run in the game.
- **Owner's game of 15 Dec 19:25** (Hradec-Jaromer loaded and played on): Hradec Králové – odstavné nádraží removed; the R10 cards no longer use it.
- **Works (15 Dec 2026):** the closure Hradec Králové – Jaroměř (1 Oct – 12 Dec) was a stage of the rebuilding of Hradec Králové hl. n. (Správa železnic H-17, 11/2025 – 12/2031), so more
  will come. ČD has no 2027 works timetable for 031, 032, 040, 030, 041; 020 only Sun 20 Dec 2026. ČD's omezení-provozu page shows nothing for Jan 2027, but not the known Kolín
  works either: not filled in yet. PID 237552 (13 Dec 2026 – 11 Dec 2027): S2 skips Kolín-Zálabí and Veltruby 6:00 – 20:00; V41 is not named. Nothing found at Arriva for R14.

Sheet Trutnovsko, okres Trutnov. JR2027 (copy of 2 Dec 2026), Mon–Fri 11–15 Jan 2027. Save export of 2 Dec 2026. Built like Orlickoústecko.
Part JSON: `RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/trutnovsko_rail.json python3 jr27_trutnovsko.py`. Not registered in `jr27_parts/`.

| Card | Route | Every | Round trip | Vehicles | Trains | In the save |
|---|---|---|---|---|---|---|
| R10 Trutnov (r10t) | (Praha odstavné nádraží –) Praha hl. n. – Nymburk – Chlumec – Hradec Králové – Jaroměř – Starkoč – Trutnov hl. n. | 120 | 8 h | 4 | R 933 / 924 | part: Praha – Hradec Králové (R10/1 empty; R10/1a typed, no trains) |
| R10 Hradec (r10h) | (Praha odstavné nádraží –) Praha hl. n. – Nymburk – Chlumec – Hradec Králové | 120 | 4 h | 2 | R 949 / 944 | **full, typed, no trains** (R10/2, line 116) |
| 032 (l032) | Hradec Králové – Jaroměř – Starkoč – Trutnov hl. n. – Svoboda nad Úpou | 120 | 4 h | 2 | Sp 2088 / 2093 | not built (Hradec Králové only) |
| 044 (l044) | Trutnov hl. n. – Svoboda nad Úpou | 120 | 2 h | 1 | Os 5474 / 5475 | not built |
| 047 (l047) | Trutnov hl. n. – Adršpach – Teplice nad Metují (– Teplice nad Metují město and back) | 120 | 4 h | 2 | Os 15741, 15796, 15797, 15742 | not built |
| 040 Vrchlabí (l040v) | Trutnov hl. n. – Hostinné – Kunčice nad Labem – Vrchlabí | 120 | 4 h | 2 | Os 5742 / 5745 | not built |
| 042 (l042) | Kunčice nad Labem – Vrchlabí (two round trips) | 120 | 2 h | 1 | Os 25720, 25719, 25722, 25721 | not built |
| 043 (l043) | Královec – Lubawka | 120 | 2 h | 1 | Os 25410 / 25411 (cut at Lubawka) | not built |

15 vehicles. Built part r10t-built: Praha – Hradec Králové on R10 Trutnov's minutes, every 120, 2 vehicles, 18 min at Hradec Králové; it is the
save's R10/1a. No card of another sheet moves here.

#### The save: what changes for 2027
- **R10 Hradec, R10/2 (116), typed, no trains.** Stops unchanged. Praha ONJ – skupina B offset 119 → 4; Praha hl. n. 14 → 17; Praha hl. n. at the
  end (all off, then to the depot): every 120, offset 103 (new). Nymburk hl. n. 55 / 62 and Chlumec 89 / 29 (owner's timing points) and Hradec
  Králové 8 stay; keep the entry at Hradec Králové – odstavné nádraží (110, owner's; arrival :50 and departure :08 are unchanged). Trains 0 → 2.
- **R10 Trutnov built part, R10/1a (2521), typed, no trains.** Praha ONJ – skupina B 59 → 64; Praha hl. n. 74 → 77; Praha hl. n. at the end:
  offset 48 (new). Nymburk 115 / 2, Chlumec 29 / 89, Hradec Králové 68 stay; keep Hradec Králové – odstavné nádraží (50). Trains 0 → 2.
- **R10/1 (115):** Praha – Hradec Králové stations, no timetable: the Full line R10 Trutnov when the track reaches Trutnov.
- The R10 lines in the save are on no sheet, so they count as built; nothing on the save's R10 is to be deleted.

#### Design
- **R10:** hourly Praha :17 – Hradec Králové :50, back Hradec :08 – Praha :37. Every second train runs on to Trutnov (Praha S:17, Trutnov S:42):
  R10 Trutnov; the others turn at Hradec in 18 min: R10 Hradec. Praha end on the real empty runs Praha hl. n. ⇄ Praha-Vršovice (R 949, 933 start
  at Vršovice, R 944, 924 end there; R 947 starts at PHAjih), typed as Praha odstavné nádraží as on the save's lines. Timed: Chlumec (the two R10
  cross there every hour) and Nymburk (owner's timing points), Hradec Králové (14 / 13 min on R10 Trutnov), Česká Skalice (crosses 032) and
  Malé Svatoňovice (R10 Trutnov crosses itself).
- **032:** Sp Hradec L:04 – Svoboda nad Úpou, back L:20; 8 min at Trutnov hl. n. both ways. Timed also Starkoč, Česká Skalice and Malé Svatoňovice
  (crossings). **044:** Trutnov L:43, Svoboda S:02; with 032 Trutnov – Svoboda is hourly.
- **047:** the real circuit: Trutnov L:25 – Teplice nad Metují S:26, on S:31 back to Teplice nad Metují město (S:34), waits there 49 min, L:23 to
  Teplice nad Metují, L:31 to Trutnov. Janovice u Trutnova timed both ways (crossing).
- **040 Vrchlabí:** Trutnov L:48, Vrchlabí L:26 (56 min at Vrchlabí, 1 h 36 min at Trutnov). Pilníkov timed both ways (crossing).
- **042:** one unit, Kunčice S:52 and L:14, Vrchlabí L:02 and S:39 (connections with the 040 Sp at Kunčice :11 – :12 and :49 – :50).
- **043:** Koleje Dolnośląskie, Kamienna Góra – Královec; the game ends at Lubawka, the first station beyond the border (Královec státní hranice is
  not a stop). Královec S:20, Lubawka L:20, one unit. The two daily trains Trutnov – Královec are not modelled (see below).

#### Through vehicles, splits and joins (evidence in JR2027; confirm on vagonweb)
1. **Trutnov hl. n., 040 ⇄ 044 (strong):** the 040 Sp from Kolín arrives L:41 and 044 leaves for Svoboda L:43; 044 comes back S:16 and the 040 Sp
   to Kolín leaves S:21, in every afternoon round (11:41/11:43 – 19:44/19:46; 12:16/12:21 – 18:16/18:21). If one unit: one line Kolín – Trutnov –
   Svoboda nad Úpou, 4 vehicles instead of 4 + 1 (040 is on Hradecko · Jičínsko, so the line would go there, with the stop list saying where the
   number changes). Not on the cards: timing only, no vehicle evidence. First vagonweb lookup (Sp 1811 / Os 5474, Os 5475 / Sp 1818).
2. **Hradec Králové, 032 → 041 Turnov:** see Hradecko · Jičínsko (hub connections; vagonweb).
3. **Trutnov, 043:** the Polish unit Kamienna Góra 12:09 – Trutnov 12:57 turns in 40 min (13:37 back): its own shuttle, once a day.
4. **Kunčice nad Labem, 042:** turns 3 – 6 min after the 040 Sp; the Sp goes on, the shuttle goes back: connections, not coupling.
No parallel-running trains, no coupling notes in CIS JŘ.

#### Inventory: 177 workday trains stop in okres Trutnov
On this part's cards 116 (R10 Trutnov 15, 032 13, 044 14, 047 14, 040 Vrchlabí 18, 042 32, 043 10); elsewhere 44 (040 Kolín – Trutnov on
Hradecko · Jičínsko; 030 on Semilsko; R14 on Liberecko); not modelled 17.
- Not modelled: R 939 Hradec 6:03 – Trutnov; Sp 032 evening (Hradec 21:04, 22:04 – Trutnov, Trutnov 20:43 – Hradec), Svoboda 5:24 – Pardubice centrum
  and the early Os Jaroměř / Červený Kostelec / Trutnov; 040 Vrchlabí early pair Trutnov – Stará Paka, Jilemnice 4:32 – Kunčice, Vrchlabí 21:47 –
  Jilemnice; 043 Trutnov – Královec – Kamienna Góra (5:35, 13:37; back 12:09, 19:19): two a day each way, the only trains on Trutnov – Královec
  (Libeč, Křenov, Bernartice u Trutnova). 047's Horní Adršpach and morning Teplice město trains stop only in okres Náchod (listed on the card).

#### Plan corrections
- **R10 Hradec** ends at Hradec Králové; by the trains rule (long distance to its end away from Praha) it could be Hradecko · Jičínsko's. Kept with
  R10 Trutnov here (plan key: service 10). For the coordinator to confirm.
- Sp 2004 Pardubice – Hradec Králové: Pardubicko's list puts it here; it does not stop in okres Trutnov (on Hradecko · Jičínsko, not modelled).

#### Checks (RAIL_YEAR=2027)
- `check_track.py` (all kraj parts together): no flag on this part's lines except 040 × R10 Trutnov "Chlumec – Trutnov" (false: different routes).
- `check_followers.py … all`: R10 at Chlumec has the 040 Sp 3 min behind, which leaves Chlumec on the other line (to Nový Bydžov). Nothing else.
- `jr27_audit.py`: built part SPLIT / THIN, the 043 cut at Lubawka, the expected JOINs (047 circuit, 042 circuit), RUNON of R10 Trutnov on R10 Hradec.
- Schedule entries: at most about 70 (R10 Trutnov), under 256.

#### Works
Not checked (no browser here). To check: ČD notices for R10, 032, 040, 042, 044, 047; the Královec – Lubawka border section.

#### Vehicles to look up (vagonweb)
R 933 / 924 and 949 / 944 (R10: locomotive and coaches, any through coaches at Hradec Králové); Sp 2088 / 2093 (032); Os 5474 / 5475 (044) together
with Sp 1811 / 1818 (the Trutnov through-running question); Os 15741 / 15742 (047); Os 5742 / 5745 (040 Vrchlabí); Os 25720 – 25722 (042); Os 25410 /
25411 (043, Koleje Dolnośląskie).

#### Pardubice centrum on two tracks (15 Dec 2026)
Real: one island platform, two 140 m edges, tracks 10a and 12a, both going on 300 – 400 m to the east (OSM). JR2027 has no empty runs there (moves inside the station are never in it).
With each arrival taking the next departure of the same unit type it fits: **edge one** 031 Os (in :31, out :28, 640.1, 57 min); **edge two** 238 Sp in :07 → 238 Os
out :20, 238 Os in :39 → 238 Sp out :54 (both a single 847, vagonweb 2026), 031 Jaroměř in L:52 → out S:05, R14 in S:55 → out L:03. The only clash is L:52 – L:54: the 847 (42 m)
fits behind the 640.1 (78 m) on edge one. Inferred from the minutes, not recorded.
**238 (Chrudimsko):** 238 Skuteč and 238 Sp should then be one circuit (7 h, 7 units) instead of 3 + 5 units waiting 41 and 47 min at centrum, which needs more tracks.
**Signals, tested in a small world** (`simutrans-map/tools/hradec-jaromer/gen.py` is the track; the signal worlds are `sig_gen.py`, `sig_gen2.py` there): with an LT at both ends of the
track to Centrum the train is held at the hl. n. platform ("No free track at …"); with an LT only at Centrum, or plain signals, it leaves and waits on the line. The real
minutes ran 8 hours with two link tracks, all departures from hl. n. on time; with one link track 3 – 6 min late at times. Pardubice hl. n. tracks 2 and 36 (y 2155, 2154) are bays.

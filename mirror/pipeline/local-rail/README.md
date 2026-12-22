# Local rail lines

> **ARCHIVED (user, 9 Oct 2026):** both sheets are done and moved to `archive/`: `Local Trains 010 062 064 260.html` (hand-written) and `Local Trains 012 014 210 212 235.html`. `build_012_014_235.py` now writes into `archive/`. Both artifacts are left as they were: KXnUf8bh9Ck1W2xBiJuSQR at version 9 and CCNUijhQeBxE244KKbKyF3. Don't continue them unless the user brings them back. Work moved on to R49 and the local trains around Benešov.

Os/Sp lines designed with `../rail-design-rules.md`. Data: `../md-cr/data/derived/trains.json` (CIS JŘ JR2026). A train counts only if it runs on all five days Mon–Fri 5–9 Oct 2026.

`check_track.py` (25 Oct 2026) lays a sheet's lines out as the game runs them and flags trains that meet where the real timetable never has a meeting (single-track conflicts); see its docstring. `check_followers.py` (same day) lists, for every timing point, the closest faster real train behind it (the follower check of the S9 sheet, which had been only in a scratchpad).

## JR2027: Trains PID · Trains ODIS · Trains long distance (2 Dec 2026, current)

The owner merged every rail sheet into three sheets on JR2027 (valid from 13 Dec 2026): `python pipeline/local-rail/build_trains.py pid|odis|long|all`
writes `Trains PID.html`, `Trains ODIS.html`, `Trains long distance.html` in the project root. The 2026 sheets below are superseded; their
scripts still rebuild them byte-identical (JR2026 is the default year).

- **Data:** `../md-cr/scripts/01_parse.py --year 2027` → `../md-cr/data/derived/jr2027/trains.json` (JR2027.ZIP of 2 Dec 2026, sha256
  0ccad3d9…). `RAIL_YEAR=2027` switches the shared builder to it and to the week Mon–Fri 11–15 Jan 2027.
- **Parts:** each `jr27_*.py` script is one part (the shared builder, its own `load()` adjustments, its own process). `jr27_parts/*.json` lists
  the parts per sheet, and per new card the 2026 card it continues (`old`), the 2026 cards that disappear (`gone`), the save lines it stands for
  (`save`), owner additions kept (`save_keep`) and save lines to delete (`save_delete`). `build_trains.py all` stops if a 2026 card marked built
  (`built_2026-12-02.json`) is on no new card and not in `gone`. `build_trains.py part <script>` previews one part into `_logs/`.
- **Change list:** each sheet starts with "In the game": per line what to type into the save, from the save export of 2 Dec 2026
  (`data/raw/save/2026-12-02/`, read-only, pak session): stops, timed entries (paired by nearest offset), vehicles. `jr27_changes/<sheet>.json`
  says per card whether something is to be typed; the repo's `tools/carry-rail-marks.mjs` carries the built marks with it.
- **Tools:** `jr_diff.py <2026 script>` (what JR2027 does to each modelled 2026 train), `jr27_list.py --svc N --at Station` (JR2027 trains).
- **Vehicles:** vagonweb in the owner's Chrome (scripts get a JavaScript check since Dec 2026; one tab, slowly); 2027 where listed, else 2026.
- **Works:** ČD works timetables of 2027 in `data/raw/works/2026-12-02/` (S11/S12 buses all year, Ex5 Mondays to Děčín, short ones listed).

Per-part notes follow (from `jr27_notes/`). `jr27_s75.py`: S75 unchanged from 2026 (same trains, Beroun :59, Zbečno :26, Rakovník :56, 3 vehicles; the save has 2).

### JR2027: S9 · S2 · R49 and the Benešov lines (jr27_s9_s2.py, 2 Dec 2026)

Part of Trains PID. From build_s9_s2.py and build_benesov.py; JR2027 week Mon–Fri 11–15 Jan 2027; save export of
2 Dec 2026 16:47 (data/raw/save/2026-12-02) for the save check.

- **S9 restructured in JR2027.** 25xx now run Milovice – Praha hl. n. – Benešov every 30 (2026 S9 Benešov minutes south
  of Praha); 91xx run only Praha hl. n. – Strančice every 30. Fewest moves against the save (Os221/2 Milovice – Strančice
  7 trains, Os221/1 Praha – Benešov 4): card s9m "S9 Milovice" (Os221/2) is extended to Benešov, 8 vehicles (rep 2553 /
  2548); card s9b, now "S9 Strančice" (Os221/1), is cut at Strančice, 3 vehicles (rep 9147 / 9146, real 6-min turn at
  Praha hl. n.: in :25, out :31). Both 9142 and 9144 arrive at :28 / :56 and would need a 4th vehicle.
- S9 Milovice timing points: the 2026 sets of both lines, minus Praha-Vysočany and Praha-Vršovice going out (IC 560
  3½ min and long-distance trains 3 min behind, check_followers.py on JR2027); Praha hl. n. timed both ways (2 min).
- **S2 Kolín:** Os 25837 / 25840 are Os 5837 / 5840 in JR2027 (same pattern, Praha :56, Kolín :32). **S2 Nymburk:** same
  legs 5831 / 5838 / 5843 / 5850, Praha :27 every hour (was :19), 3 vehicles.
- **R49:** same trains, Holešovice :01 (was :05). R49 Olbramovice returns on Sp 2482 (Olbramovice 16:36 via Praha-Malešice)
  instead of Sp 2474 (via hl. n.): 2474 now stands 11 min at hl. n. and reaches Holešovice 2 min before the next
  departure (3 vehicles). turns [60, 10] as in 2026 (the other hour at Olbramovice is R49 Tábor's). 2 vehicles.
- 223, 222 unchanged; 220 ±3 min.
- Works cards s9mv, r49v, r49ov, xs9 gone (works ended 3 Nov 2026; XS9 in the save is line 100909 without buses).
- JR2027 names Praha-Horní Počernice "P.-Hor. Počernice": base.FULL maps it back, as the 2026 script did.
- check_track.py: only the known false flag Praha-Hostivař – Rokytka odbočka (R49 out via hl. n., back via Malešice).

### S1, S61, R41, R42 (JR2027, `jr27_s61.py`, Trains PID)

PID lines on the Kolín / Nymburk tracks built by hand in the save, on no 2026 sheet; designed 2 Dec 2026 on JR2027.
- S1 Český Brod (Os 8635 / 8636) every 30: Masarykovo :01 / :31, Český Brod :24 / :54. 4 vehicles.
- S1 Poříčany (Os 9341 / 9340) every 30: Masarykovo :11 / :41, Poříčany :06 / :36. 4 vehicles.
- S61 (RegioJet, Os 28245 / 28248 / 28247 / 28246): one line every 60 through both hourly round trips (Praha :20 and :52,
  Úvaly :15 and :42), so every departure is real. 3 vehicles.
- R41 Kolín (1521 / 1524) every 60: Praha :55, Kolín :32; Pečky timed; the save's timing points at Praha-Libeň, Český Brod and
  Poříčany kept at the 2027 real minutes. 3 vehicles.
- R41 Kutná Hora (1523 / 1526) every 60: Praha :28, Kutná Hora :47 (real 7-min turn); Kolín, Poříčany, and the save's timing
  points. 3 vehicles.
- R42 (2431 / 2432) every 60: Masarykovo :47, Kolín :59 (real 6-min turn); Nymburk timed. Afternoon peak direction is outbound
  (back only 14:59 – 16:59). 3 vehicles; the save's Kolín sidings variant (4 vehicles) noted on the card.
- Save lines: Os011/2 = 2058, Os011/1 = 65, Os011/3 = 2126, Sp011/2 = 2627, Sp011/1 = 2059, Sp231 = 2055.

### jr27_s5 — S5 family, S54 / S65 Hostivice, Rakovník, Kralupy and Straškov lines (PID sheet)
Sources: CIS JŘ JR2027 (published 2 Dec 2026), workdays 11–15 Jan 2027; save export of 2 Dec 2026 16:47 (save check);
pid.cz/zmeny of 2 Dec 2026 (no works on these lines into 2027). vagonweb could not be read (Cloudflare block on
2 Dec 2026): vehicle types are the 2026 ones.
- Masarykovo nádraží reopens 13 Dec 2026: S5 + S45 (9822 / 9829, :30 / :19) and R45 (1570 / 1577, S:00 / L:53) run
  from Masarykovo on their annual minutes; the 2026 Bubny / Výstaviště adjustments are dropped. R45 keeps 1 vehicle
  with the real 7-min Masarykovo turn.
- S45 shuttle renumbered 17148 / 17149 (Kladno L:44, Ostrovec S:04).
- S54: the JR2027 S54 trains start at Praha-Smíchov as S65 numbers (25954, 25958 out; 25959, 25963 back). Card s54
  stays the Hostivice circuit (cut legs at Hostivice, 1 vehicle): Hostivice L:54 to Noutonice, L:05 to Středokluky
  (real 18:05, moved an hour by step 60). New card s65h: S65 Smíchov :24 → Hostivice :49, back :52 → :20, 1 vehicle
  (real 3/4-min turns) — the hourly S65 short that feeds S54.
- Straškov circuit: 12314 → 12312. Roudnice – Bříza: turn 3 at Bříza (arrival 14:42½) keeps 1 vehicle.
- Unchanged trains: S50, S57 (16716 cut / 16773), U12 (6718 / 6711 cut, Die Länderbahn), U13 (6519 / 6520, RegioJet ÚK),
  Lužná – Jirkov (Jirkov turn 4 min), S40 Louny, S40, S44.
- Hostivice (11 Dec 2026, owner): S5 + S45 and R45 are timed there both ways for the transfers, at the real minutes (S5 :02 / :51,
  R45 S:28 / L:28). S54 and S65 already were. In the save of 2 Dec S5, R45 and R24 use platform 4 in both directions.

### jr27_s4 — S4, S32, U32, S43, S23 (PID sheet)
Sources as jr27_s5. ČD 2027 works PDFs exist only for KJŘ 090 Ex5 (Monday works to Dresden 14 Dec 2026 – 8 Nov 2027;
Zürich coaches) — long-distance sheet.
- S4 back at Masarykovo (9636 / 9635: :10 / :45; 6918 / 6917: :40 / :15); the Bubny minutes are unchanged, so every
  timing point keeps its real minute (Roudnice towards Ústí :02, Bohušovice :40, Nelahozeves :29 / :26).
- S4 Ústí 2nd unit: coupled at Masarykovo (5 min) and at Kralupy towards Praha (10 min), as in 2026.
- S32 on 6416 (Lysá 16:18, keeps S:18) / 6413; Sebuzín is a new stop. U32 renumbered 6443 / 6446 (Štětí S:05).
- S43, S23 the same trains.

### jr27_west — S7, S7 Řevnice, S76, S6, S65, S70, Hořovice – Rokycany, S60, Březnice – Čimelice, S20 (PID sheet)
Sources as jr27_s5. Track ends Rokycany, Blatná, Čimelice unchanged.
- S6 final state from Praha-Smíchov; card s6z (works until 19 Oct 2026) is gone.
- S65 regular: Smíchov :00 / :52 (25920 / 25921), Rudná :47 / :10; real 7-min Smíchov turn (arrival :52½) keeps
  2 vehicles. Hostivice is timed both ways (reverses, 9 and 6 min).
- S76: Zadní Třebaň S:33; Všeradice timed both ways (in 2027 the train to Lochovice waits there).
- S20: Kolín :36; S20 Čáslav back on 5956 (Čáslav L:03).
- R16, R26, Ex6 left to the long-distance sheet; the Rokycany copies of Ex6 and the S65 December works logic dropped.

### JR2027: local trains 012 · 014 · 235 · 210 · 212 (jr27_local_east.py, 2 Dec 2026)

Part of Trains PID. The LINES of build_012_014_235.py with these JR2027 changes (Mon–Fri 11–15 Jan 2027):
- 014: Uhlířské Janovice leg Os 22223 (15:33) instead of Os 22225 (now 17:31, crosses an earlier train); same minutes as 2026.
- 210 Čerčany + Čisovice: Čerčany leg Os 9015 (15:55) instead of Os 9017 (now waits only 18 min at Týnec while a
  Čerčany – Týnec shuttle runs). Čisovice / Dobříš trains leave Praha hl. n. at :25 (no wait at Vršovice any more), so the
  Vršovice timetable entry goes and the 2026 Vršovice-start extra trains are ordinary trains. Praha-Krč closed.
- 235 / 235 short: Malešov stay 4 min, still the hourly crossing, kept timed as a wait point.
- 212 Havlíčkův Brod: the Ledeč crossing now has the train to Zruč waiting :18 – :26; both Ledeč entries timed.
- 225 Jihlava (new, 11 Dec 2026; the owner built Havlíčkův Brod – Jihlava město): the Os that run only on that track (13 + 14 a
  workday), Os 8373 / 8376, every 60, 2 vehicles; save line Os225 (1519, empty on 2 Dec). Single track: Os × Os at Dobronín,
  Os × R9 / Sp at Šlapanov. Back leg 8376 because it leaves Šlapanov at :10 (8372 :09), so it also clears the Sp. Vehicles ČD 650.2
  (vagonweb 2026, Os 8368). ČD lists no works on line 225 (11 Dec). `real_cat: 'Os'` (shared builder) keeps the Sp out of its trains.
  Not added: the Sp, two pairs a day end at Jihlava město (from Havlíčkův Brod 9:03 and 11:03, back 10:33 and 12:33).
- check_track.py (RAIL_YEAR=2027): no meeting outside real crossing places. 25 vehicles (23 without 225, as in 2026 and in the save).

### JR2027: S49 (jr27_s49.py, 2 Dec 2026)

Part of Trains PID. Same trains 28144 / 28145; Praha-Hostivař :04 / :34 (was :03), Roztoky :15 / :45. 3 vehicles.

### jr27_local_mb — 062, 064, 064N, 010S, 010, 260 Os, 260 Sp (PID sheet, neighbouring lines)
Port of the hand-written "Local Trains 010 062 064 260.html" (3 Oct 2026) to the shared builder, same ids.
- 062 (6044 / 6051), 064 (8534 / 8533), 064N (legs 8544 shifted +60, 8529, 6045 with MB hl. n. as a mid boundary):
  JR2027 = JR2026. MB hl. n. towards Nymburk now S:38 (98; was 101), because 8529 reaches MB at :35.
- 010S (5015 / 5020), 010 (5021 / 5022, real 4-min Česká Třebová turn): Kolín :46. Timed: Přelouč, Choceň, Česká
  Třebová, Záboří (towards Kolín); Zámrsk dropped (1 min in 2027).
- 260 Os (4771 / 4778): Česká Třebová L:04. 260 Sp (1757 / 1754): S:49 / S:33; no Opatov stop.
- First full inventory of these lines: town shuttles and single trains listed.

### Ústí nad Labem region: U1 (JR2027, `jr27_ustecky.py`, Trains PID)

Redesign of the old RegioJet sheet's U-lines (owner, 2 Dec 2026: not binding). Save of 2 Dec 2026: rail stations only at Ústí
hl. n., Ústí západ, Most, Třebušice, Jirkov zastávka, Chomutov město, Chomutov (and an empty U1 line over those); none at
Děčín, Teplice, Bílina, Litvínov, Kadaň or between Ústí západ and Most.
- U1 (CIS 4001, RegioJet from 13 Dec 2026; Os 6828 / 6829 reduced to the built stations): Ústí hl. n. :58, Most :00 / :05
  (9 min, timed), Chomutov :34 (11-min turn joining two real trains); 61 min at Ústí. 4 vehicles.
- U3 (4003) and U5 (4005): no built stations beyond Ústí / before Most; not modelled. U51 (4051) also has an empty save line.
- To check: whether the track Ústí západ – Most exists (the 14 Oct 2026 sheets said the S4 corridor track ends at Ústí).

### Trains ODIS (JR2027, 2 Dec 2026): jr27_odis_ostrava.py, jr27_odis_opava.py, jr27_odis_beskydy.py

New sheet, nothing built from a sheet before. Design by `../rail-design-rules.md` on JR2027, workdays Mon–Fri 11–15 Jan 2027.

- **Line numbers:** ODIS lines are CIS 80NN = S NN, 8061 = R61, 8066 = R66 (weekends only). The save's labels follow the
  same scheme; some changed meaning in JR2027 (save S9 Kunčice shuttle = 2027 S1; save R61 Návsí – Svinov = 2027 S9;
  2027 R61 = Ostrava-Svinov – Opava – Krnov; 2027 S2 runs through Opava – Ostrava – Český Těšín – Mosty u Jablunkova).
- **Bohumín – Chałupki:** MSK-ordered shuttle without a line number, modelled every 120 on Os 2958 / 2961 (approximate:
  real departures up to 16 min off). Listed for the owner to check.
- **S2 at Mosty u Jablunkova zastávka (owner, 10 Dec 2026):** one double-length line every 120 (10 h, 5 vehicles). The trains
  that reach Mosty in odd hours go on to the zastávka, the others turn at Mosty. No train stands at the zastávka: both
  tracks are the main line (Ex1 / R to Čadca there S:50, LE 15:59 every 8 h). As in the save's Os320/2 it drops everyone, waits
  on Mosty track 1 (120 / 60) and goes back to pick up (120 / 64). `load()` in jr27_odis_ostrava.py makes the two
  synthetic legs from Os 3419 and 3430; a stop's `note` is its Stay text. Untested: the RJ from Čadca passes the
  zastávka about 15:49 every 4 h, just before the train gets there.
- **Rep trains:** S1 12851/12854, S2 3421/3430, S4 3008/3002 (+ Karviná 3042/3045), S7 2918/2923 (reverses at Český
  Těšín), S9 2873/2874, S21 12866/12867, Chałupki 2958/2961, R61 1614/1617, S10 3468/3473, S11 13423/13422,
  S12 13473/13472, S13 23474/23475, S19 cut 3524/3525 at Valšov, S17 cut 13510/13515 at Nové Heřminovy, S3 3314/3317,
  S6 3124/3169 (every 30), S6 Valašské Meziříčí 13126/13129, S6 Frenštát 13128/13131, S5 12926/12927,
  S8 3370/3377, S31 23322/23323, S32 23362/23363, S33 13330/13331 (cross at Odry; 13328 would meet the back train
  on Odry – Odry-Loučky, check_track.py), S33 Budišov cut 13312/13313 Vítkov – Budišov, S34 13374/13375.
- **Track ends (save of 2 Dec 2026, 16:47; no track graph):** a station that exists in the save is taken as reachable.
  Not in the save: Krnov – Jindřichov ve Slezsku – Jeseník (S15; only a waypoint past Krnov), Třemešná – Osoblaha
  (S16), Nové Heřminovy – Vrbno (S17 cut at Nové Heřminovy; the save's empty Os313 ends there), Valšov – Rýmařov (S19
  cut at Valšov; the save's Os310/1 also turns at Valšov), Bruntál – Malá Morávka (S18, weekends only anyway).
  The save's S11 line (Os317/1, no trains) ends at Kozmice plus waypoints though Hlučín station exists: S11 is
  designed to Hlučín. Klokočov (between Vítkov and Budišov) has no stop in the save.
- **Works:** cz-k317-2027vyluka01: buses replace S11 and S12 for the whole JR2027 year (13 Dec 2026 – 11 Dec 2027, except
  22 – 25 Jul) → S11 NAD / S12 NAD synthetic bus legs (hourly, PDF minutes) and the train cards marked temporary
  "after the works". Short works listed only: cz-k271-2027vyluka01 and cz-k321-2027vyluka01 (14 – 15 Dec 2026),
  cz-k323-2027vyluka01 (14 – 18 Dec 2026). PDFs in data/raw/works/2026-12-02/.
- **Vehicles:** vagonweb could not be read (rate-limited in the owner's Chrome); types are those of the save's existing
  ODIS lines ("type as in the save"), operator from JR2027 ResponsibleRU.
- **Single track:** check_track.py: no real flags after the S33 fix. Remaining flags are different routes between the
  same two locations (S7 via Karviná vs S9 via Havířov; S1 via Vítkovice vs S2 via Ostrava hl. n.) and S6 × S8 near
  Ostrava hl. n. (assumed double track; to check).

### JR2027: Ex7 · R17 to Veselí nad Lužnicí (jr27_ld_south.py, 2 Dec 2026)

Part of Trains long distance. Same trains as 2026 (R 721 / 712, IC 537 / 530; R 326 / 324 from Gmünd as extra real
trains). R17 Praha :45 (was :46), Benešov back :32, Tábor back :01; Ex7 Praha :20 (was :21). Veselí track end; Ex7
gets Veselí at its passing minute (load()). The two cards of the Ex7 · R17 sheet are duplicates of the S9-sheet cards
(one line each in the save: R17/1, Ex7/1) and go to "gone".

### Praha – Ústí nad Labem and R23 (JR2027, `jr27_ld_north.py`, Trains long distance)

From build_s4.py, same structure; JR2027 Mon–Fri 11–15 Jan 2027.
- R20 (R 684 / 685, depot R 684 / 695): Praha :47, Ústí :42; Kralupy and Lovosice timed; depot out :24, in :35. 5 vehicles.
- Ex5 (EC 176 / 173, Tue–Fri and Monday records merged as before): Praha S:31, Ústí S:13; depot out S:04, in L:51. 2 vehicles.
  Monday works in Germany 14 Dec 2026 – 8 Nov 2027 (ČD cz-k090-2027vyluka01): ends at Děčín, Praha – Ústí unchanged.
- R15 (R 610 / 613): Praha L:31, Ústí L:14. JR2027 has real R15 depot runs (R 606 from the depot L:09, R 613 to it S:31 → S:39),
  replacing the 2026 copy of Ex5's minutes; turns [10, 10, 5, 10]. 2 vehicles.
- R23 (R 1306 / 1311): Kolín L:26 (was L:20), Ústí S:24 (was S:33); designed stabling at Ústí západ (hl. n. L:41 → západ L:44,
  západ S:11 → hl. n. S:14). 3 vehicles. The save also has a Kolín sidings run (owner's); the card says how to keep it.
- Depot: JR2027 raw names "Vl.01435 PHAjih odj." / "vj."; the cards use the game's halt name "Praha ONJ - skupina C".
- Save lines: R20/2 = 112, Ex5/1 = 47, R15/1 = 109 (0 vehicles), R23 = 436.

### West of Praha and R24 (JR2027, `jr27_ld_west.py`, Trains long distance)

From build_beroun.py and build_s5.py; JR2027 Mon–Fri 11–15 Jan 2027.
- R16 (R 762 / 771) cut at Rokycany: Praha :04 (was :05), Rokycany :33; Beroun timed. 3 vehicles.
- Ex6 Cheb (IC 560 / 561, cut at the Rokycany passing minute): Vysočany S:15, Praha S:35, Rokycany S:10. 2 vehicles.
- Ex36 München (EC 352 / alex 357; card id ex6m, Ex6/1 in the save; named Ex36 since 10 Dec 2026): from JR2027 the trains start and end at Praha-Holešovice, not Vysočany; CIS line 36 or none,
  so load() builds the Rokycany copies by train number (35x / 36x, 55x / 56x). Holešovice L:16, Praha L:35, Rokycany L:10. 2 vehicles.
- R26 (R 1172 / 1171, Malešice depot runs from raw): Malešice L:02 → Praha L:13, out L:22; back Praha S:29 → Malešice S:48.
  The depot run now meets the next departure: 3 vehicles (2026: 4).
- R24 (R 1226 / 1229): back to Praha Masarykovo nádraží (L:00, in S:53, real 7-min turn); no Výstaviště stop. 2 vehicles.
  Hostivice timed both ways for the transfers (L:28 / S:28; owner, 11 Dec 2026), as S5 and R45 on Trains PID.
- Save lines: R16/1 = 91 (Beroun towards Rokycany typed 2, sheet 52), Ex6/2 = 107, Ex6/1 = 2649, R26 = 224 (0 vehicles), R24 = 145.

### R18 Slovácký expres on JR2027 (jr27_ld_r18.py, Trains long distance)

- Same design as build_r18.py: R18 (RAILL 193 + Staré Město Bmz, primary) and R18 Luhačovice (750.7 + 5 through coaches, "Couple with R18, wait up to 10 min" at the Praha depot entry and at Staré Město towards Praha). Rep trains unchanged: R 891 / R 884; 5 + 6 vehicles.
- JR2027 names the Praha Jih depot location "Vl.01435 PHAjih odj." (was "Praha Jih"): the depot legs read that name.
- Minute changes: Praha depot S:34 → S:33, Vršovice S:47 → S:48, Pardubice out S:02 → S:08 (now a 7-min stop), back Pardubice L:00 → L:56, Praha hl. n. L:11 → L:09, Vršovice → depot L:21 → L:18, Luhačovice S:31 → S:29, Uherský Brod S:57 → S:56. Přerov towards Praha is now a 3-min stop: its timed entry goes.
- Save (2 Dec 2026 export): R18/1 = line 2643 (Luhačovice), R18/2 = 2642. The save has no timetable at Praha hl. n. towards Praha nor at Vršovice towards the depot (the 2026 sheet had both).
- Not modelled: the R18s at :44 from Vršovice (887, 889, 893) run in the R 891 slots; Zlín, Veselí nad Moravou and the single early/late trains.

### Praha – Brno – Břeclav and LE Bratislava on JR2027 (jr27_ld_brno.py, Trains long distance)

Helpers in jr27_ld_util.py (own process only): FULL names for JR2027 abbreviations (Brno-Kr. Pole, Žďár n.S. …), commercial categories, pseudo line numbers 'RJ' / 'LE' / 'EC-<carrier>' for trains without a CIS line number (coverage scoping), foreign() (foreign end as the game has it: real time at the data's first foreign point, +10 min per further game station; points the game lacks — Hohenau, Zebrzydowice, Lúky pod Makytou — are left out but their time is the base) and depot() (synthetic 15-min depot runs).

| Line | Trains | Every | Vehicles |
|---|---|---|---|
| R9 (built) | R 1417 / 1434, RegioJet from 13 Dec 2026; Praha-Malešice (empty runs of R 1401 out, R 1438 in), Brno odstavné nádraží 15 min | 120 | 5 (was 6) |
| R9 Jihlava (new, 10 Dec 2026) | R 1419 / 1426, real 66-min Jihlava město turn; Praha-Malešice (empty runs of R 1403 out, R 1432 in) | 120 | 4 |
| R9 Havlíčkův Brod (built, card r9-hb) | R 1447 / 1442, real 4-min Havlíčkův Brod turn | 240 | 1 (was 2) |
| R19 (built) | R 869 / 866, real Praha Jih runs | 120 | 5 |
| Ex3 Budapest | EC 281 / 278, Praha Jih runs, Kúty – Bratislava – Budapest | 120 | 5 |
| Ex3 Wien | rj 255 / 252, Praha Jih runs, Wien Hbf from Břeclav | 120 | 5 |
| RJ Budapest | RJ 1035 / 1034, Praha-Malešice runs, Wien – Budapest-Déli | 240 | 3 |
| RJ Bratislava | RJ 1043 / 1048, Praha-Malešice runs | 240 | 3 |
| LE Bratislava (built) | LE 1245 / 1246, Praha turn 20 min (return later than real) | 480 | 2 |

- R9 in JR2027: RegioJet, Praha hl. n. :02 every hour alternating Brno (odd hours) and Jihlava (even hours; the card R9 Jihlava, owner 10 Dec 2026: "I expect full R9 to be in"; no train in the save of 2 Dec goes to Jihlava, Os225 and Os224/1 are empty placeholders). RegioJet's only R9 empty runs are Praha-Vršovice – Praha-Malešice (R 1401, 1403 in the morning, 1432, 1436 in the evening, 7 min); Praha Jih has ČD trains only; R 1401 and 1421 end at Brno dolní nádraží. Owner, 10 Dec 2026: both R9 lines wait at Praha-Malešice (RegioJet; ONJ is ČD's), at Jihlava in the station, and in Brno at odstavné nádraží for now, not at Brno hl. n. **Open: where RegioJet waits in Brno** (arrives :40, leaves :20; Zdopravy of 18 Nov only says one extra set is used because of the short Brno turns). R9 no longer stops at Křižanov (the save line has it as a stop).
- The stop before Brno hl. n. is timed on every leg into Brno (owner rule); Brno keeps its real stay.
- Save lines: R09/1 = 50, R09/2 = 2639, R19/1 = 35, Ex3/2 = 2636 (Budapest) and 1897 (Wien), RJ2/1 = 1899, RJ2/2 = 2637, LE2/1 = 2638. The save's depot stops are "Praha ONJ - skupina A/C" and "Brno - odstavné nádraží Jih, koleje A" (the save check does not equate them with the card's names).
- Works: none found for these trains (CIS 2027/2026-12 change files; no 2027 ČD works PDFs for KJŘ 010, 250, 260, 300, 330, 340 on 2 Dec 2026).

### Praha – Ostrava, Ex2, Ex4 and R8 on JR2027 (jr27_ld_ostrava.py, Trains long distance)

Built: LE Kraków (card le-krakow, now the Leo Express Warszawa trains LE 1251 / 1257 / 1265 and 1252 / 1260 / 1264) and LE Bohumín. The rest is a free redesign (owner, 2 Dec 2026), mapped to the save's lines.

| Line | Trains | Every | Vehicles | Save |
|---|---|---|---|---|
| Ex1 Čadca | EC 145 / 142, Praha Jih runs | 240 | 4 | Ex1/1 (23) |
| Ex1 Warszawa | EC 117 / 116 via Chałupki, Praha Jih runs | 240 | 4 | Ex1/2 (2618) |
| R Ostrava – Čadca | R 347 / 346 | 240 | 2 | Ex1/7 (792) |
| SC | SC 505 / 506, Praha Jih runs | 120 | 4 | — |
| Ex2 | EC 127 / 126, Praha Jih runs, Púchov | 120 | 6 | Ex2/1 (29) |
| Ex2 until 8 April | EC 127 / 126 cut at Vsetín (works) | 120 | (6, the same) | — |
| Ex4 Kraków | EC 205 / 204 (via Chałupki in the game) | 240 | 3 | Ex4/2 (2624) |
| Ex4 Warszawa | EC 103 / 102 (+ EC 107 / 106) | 240 | 3 | Ex4/1 (2157) |
| RJ Havířov | RJ 1009 / 1018, Praha-Malešice runs | 240 | 3 | RJ1/1 (2634) |
| RJ Čadca | RJ 1003 / 1008, Praha-Malešice runs | 240 | 4 | RJ1/2 (9) |
| LE Warszawa (built) | LE 1257 / 1264, Praha turn 20 min | 240 | 3 | LE1/1 (12) |
| LE Bohumín (built) | LE 1253 / 1254, real 10-min Praha turn | 480 | 2 | LE1/2 (2635) |
| LE Čadca | LE 1255 / 1258, Praha turn 20 min | 480 | 2 | — |
| R8 | R 1113 / 1120 (RegioJet) | 60 | 7 | R08 (710) |

- Game geography from the save: Poland only via Bohumín – Chałupki (LE1/1 runs Bohumín – Warszawa Wschodnia directly); Zebrzydowice is not built, so the Kraków trains are cut at Bohumín and Chałupki / Kraków are 10 / 20 min from the Zebrzydowice time. Wien Hbf from Břeclav (no Hohenau). Čadca via Karviná – Třinec – Návsí. Púchov via Horní Lideč.
- Works: ČD works timetable cz-k280-2027vyluka01: Vsetín – Horní Lideč closed for the Ex2 13 Dec 2026 – 8 Apr 2027, buses Vsetín – Púchov, Púchov – Žilina cancelled. Modelled as "Ex2 until 8 April" (Praha – Vsetín), the final Ex2 next to it. cz-k280-2027vyluka02 (13 – 18 Dec, Os/Sp only) does not touch these lines.
- Ex4/3 (2625, Warszawa – Budapest) in the save has no card: the real EC 131 / 130 run once a day (listed).
- LE Bohumín no longer calls at Přerov in JR2027 (the save times Přerov both ways).

---

eal EC 131 / 130 run once a day (listed).
- LE Bohumín no longer calls at Přerov in JR2027 (the save times Přerov both ways).

---

# The JR2026 sheets (superseded 2 Dec 2026)

## S9 · S2 · R49 · R17 · Ex7 (16 Oct 2026)

`python pipeline/local-rail/build_s9_s2.py` writes `S9 S2 R17 R49 Ex7.html` in the project root. Artifact: https://claude.ai/artifact/KRDg2WHmtB5D5SV88D8Ptp

User (16 Oct 2026): one sheet with S9/R17/R49/Ex7, keep the existing variants and add a version for the current Uhříněves – Říčany works for each; model S9 together with S2 "with more timetabled stops in good passing loops (otherwise it is too fast - similar problem to S4)". The game's S9/S2 (Os221/1, Os221/2, Os231/1, Os231/2) "were done without looking at timetable".
- R17 and Ex7 are imported from build_ex7_r17.py, R49 Tábor / Olbramovice from build_benesov.py (unchanged designs; the 220/222/223 locals stay archived).
- S9 Benešov (2549/2548, every 30, 5 veh), S9 Milovice (9147/9142 Milovice – Strančice, every 30, 7), S2 Kolín (25837/25840, 6-min real Kolín turn, no depot stop, 4), S2 Nymburk (4-leg circuit 5831/5838/5843/5850 through both real alternating patterns, every 120 step 60, 3). Total 31.
- Timing points ('TP') only at stations with loops where no faster train follows within ~6 min (scratchpad follower check: next same-direction train at the station, and whether it overtakes). E.g. S9 Benešov towards Praha not timed after Říčany (R49 2478/2480 closes to 1 min at Hostivař).
- Works (PID + ČD VJR-vlaky-221, workdays 12 Oct – 3 Nov, 5:20 – 21:30): S9 Os 91xx cut at Uhříněves (same minutes; PDF arrival 16:52), R49 out (and Sp 2474 in) add Kolovraty + Strančice stops, morning R 728/730/732 add Říčany. Copies `'<train> výluka'` in load(); 'temporary' lines S9 Milovice / R49 Tábor / R49 Olbramovice "until 3 November". S9 Benešov, R17, Ex7, S2 unchanged. `single_track()` lists Uhříněves – Říčany occupancy: 3 opposite-direction overlaps an hour at real minutes (hence ČD's 5 – 10 min delays).
- The one same-minute flag is real: Ex7 and S9 Benešov both leave Praha hl. n. at :21 (parallel tracks to Hostivař).
- XS9 (user, 16 Oct 2026: add it, "use the actual vypravenost", else the real operator's bus): synthetic legs `XS9_OUT` / `XS9_IN` (Háje 15:02, Říčany 15:55; PID JR-linka-XS9 PDF images, same minutes in PID GTFS L2209 of 16 Oct). Every 15, 5-min min turn, 6 buses; 'temporary' (not in totals). No real vypravenost: seznam-autobusu.cz has 0 XS9 records (2026 and Nov 2025), GTFS has no blocks; carrier is ČD, subcontractor unpublished. Bus: MAN Lion's Intercity LE 12 PID grey-red (pakset session's pick). The save has an empty placeholder line 100999 {XS9}.
- Page has a "What the works are" section (D0 crossing near Říčany; back from the 2025 temporary alignment; single track Uhříněves – Říčany).
- Save export: the simutrans-122-0 session can export the save to JSON (`-load NAME -export`, see the fork's CLAUDE.md).
- **Method check 25 Oct 2026** (`method-check-2026-10-25.md`): no entry or vehicle changes. Added: the Kolín – Velký Osek works note on S2 Kolín (12 Jan – 11 Dec 2026, S2 skips Kolín-Zálabí and Veltruby workdays 6–20; CIS JŘ already has Os 25837 / 25840 passing them), R 326 / 324 from Gmünd in R17's real trains (svc None at their Austrian first stop, so the svc-17 inventory missed them), SC 500, and S3/S30/S34/R43/R21, Ex3/Ex6/EC, R9/R18/R19 in the "other lines" bullet. Uhříněves – Říčany works still in force (pid.cz, 25 Oct).

## Ex7 + R17 Praha – Tábor – Veselí nad Lužnicí (14 Oct 2026, superseded by the S9 · S2 sheet)

`python pipeline/local-rail/build_ex7_r17.py` writes `Ex7 R17 Praha Veselí.html` in the project root. Artifact: https://claude.ai/artifact/Efb4CMZVvtNDZj7rsB5Wr5

User (14 Oct 2026): "Research Ex7 and R17 - but for both the track ends in Veselí nad Lužnicí; neither has access to depot unless you have concrete evidence of one in Prague." CIS JŘ has no empty runs for either (all start/end at Praha hl. n.), so no depot.

| Line | Every | Vehicles |
|---|---|---|
| R17 Praha :46 → Veselí :19; Veselí :38 → Praha :10 (Benešov, Tábor timed; 19 min Veselí, 36 min Praha) | 60 | 4 |
| Ex7 Praha :21 → Veselí :34; Veselí :23 → Praha :39 (Tábor timed; 49 min Veselí, 42 min Praha) | 60 | 4 |

- Ex7 passes Veselí without stopping; the script's `load()` wrapper adds Veselí as a stop at the real passing minute from the CIS location list (only in this script).
- Vehicles: loco + coaches; RAILL 193 since 14 June 2026, ČD 380 before (vagonweb). R17 "Lužnice" trains to České Velenice change to a 754 at Veselí.
- 25 Oct 2026 (method check): R17 `extra_real` lists R 326 / 324 Gmünd – Praha (Veselí 12:38 / 18:38, the line's minutes; no CIS line number at their first stop). SC 500 (Praha 20:31 → ČB, stops at Veselí) and the Praha-approach trains added to Not modelled; works re-checked on pid.cz. No entry or vehicle changes.

## Trains from S4 to the S3 corridor (14 Oct 2026)

`python pipeline/local-rail/build_s4.py` writes `Trains S4 to S3.html` in the project root.

Scope (user, 14 Oct 2026): "finish all pid trains and related branch lines with what's missing (it should be the S4 - S3 corridor ...) The main tracks are built all the way to Usti (so include even some fast trains)".
- **What the game already has:** the pak128 session exported the save (FORK-CZR-VZ.sve, 19:44, 161 rail lines with vehicles). S3, S30, S34, R43, R21, S35, R22 and the whole east sector already run there; this sheet adds only what is missing.
- **Fast trains:** R20, Ex5 and R15 cut at Ústí hl. n. ("only in praha-usti sense"). R23 runs Kolín – Ústí in full.
- **Depot:** R20 and Ex5 run from and to Praha Jih, on the real empty-run minutes ("should definitely go to Praha jih"). Praha Jih is the depot the R9/R19 sheet calls Praha odstavné nádraží.
- **Track:** Mělník – Štětí – Ústí západ, Neratovice – Všetaty – MB and Mělník – Mšeno are built. The Lovosice branches are not.
- **Left out:** S22 has no afternoon trains (S9 Milovice covers it), S27 is out by the user's choice, and Mšeno has no workday trains.

| Area | Line | Every | Vehicles |
|---|---|---|---|
| S4 + fast | S4 Praha-Bubny – Kralupy (471) | 60 | 2 |
| | S4 Ústí Praha-Bubny – Ústí hl. n. (640.2; CIS 1004 / 4004; primary of the coupled pair) | 60 | 5 |
| | S4 Ústí 2nd unit Bubny – Kralupy (640.2, fork coupling: parts at Kralupy towards Ústí, couples there towards Praha, coupled through Bubny) | 60 | 2 |
| | R20 Praha Jih – Praha hl. n. – Ústí (162 + push-pull) | 60 | 5 |
| | Ex5 rj "Berliner" Praha Jih – Praha hl. n. – Ústí (193 + ComfortJet) | 120 | 2 |
| | R15 Praha Jih – Praha hl. n. – Ústí (193 + InterJet; depot runs copied from Ex5's real minutes in the other hours) | 120 | 2 |
| Right bank | R23 Kolín – Mělník – Ústí hl. n. (RegioJet 665; stables at Ústí západ between trips, as the real train does: empty runs of 3 min, times designed) | 120 | 3 |
| | S32 Lysá – Mělník – Ústí západ (162 + Bdmtee) | 120 | 2 |
| | U32 Ústí západ – Štětí (same set) | 120 | 1 |
| Neratovice | S43 Kralupy – Neratovice (810; 8 / 5-min turns) | 60 | 1 |
| | S23 Čelákovice – Brandýs – Neratovice (810; crossing at Brandýs) | 60 | 2 |
| | **Total** | | **27** |

- **Ex5 data:** the trains run under a Tue–Fri record and a Monday record (Monday works in Germany, ending at Děčín). Their Holešovice – Ústí minutes are the same, so `load()` merges them; otherwise neither record counts as all-five-days.
- **Masarykovo closure:** S4 starts at Praha-Bubny. The ČD works timetable (cz-k120-2026vyluka03) names S4 but prints no S4 times, so the annual Bubny minutes are used. R42, which the user built by hand, is also on PID's list: its first two morning trains from Praha and first three afternoon trains into Praha start and end at Praha-Vysočany.
- **v2 (user, 14 Oct 2026):** "Bubny can have 4 trains max", "use [coupling at Kralupy] smartly", "R15 should go to Praha jih", and "Usti also can store trains at its depot run (11 minutes)". A minute-by-minute count over 2 h shows Bubny holds at most 2 trains; v1's "four or five" was wrong. The S4 shorts can't share the coupled unit, because the fork parts a pair only where the next stops differ, and S4 and S4 Ústí stop identically between Bubny and Kralupy. The pak128 session confirmed that line coupling ignores vehicle constraints. The synthetic depot legs come from `DEPOT_RUNS` in `load()`. v3: "R23 in reality goes back to západ to stable then returns to hl.n." R23 now uses Ústí hl. n. L:31 → Ústí západ L:34, then S:20 → hl. n. S:23. The S4 coupling engine work went to session simutrans-122-0-36, with R18/1 and R18/2 as the regression case.
- **v6 (user, 15 Oct 2026, from the built game):** S4 Ústí reached Lovosice 21 min and Kralupy 36 min before departure. The CIS departures were checked for every train of the day (Ústí :05, Lovosice :29 out / :31 in), and the line got `TP` timing-point `wait_points` at real minutes. Towards Ústí: Nelahozeves :30, Vraňany :38, Hněvice :53, Roudnice :03. Towards Praha: Bohušovice :39, Roudnice :52, Hněvice :02, Vraňany :17, Nelahozeves :25. Outbound they stop at Roudnice because R15 / Ex5 (not timed before Ústí) follow and overtake at Lovosice. Inbound, R20 is timed at Lovosice :57 and overtakes at Kralupy. U54 (4054) was not added: it has no afternoon pattern.
- **Checked against the save:** R23 at Kolín and Nymburk does not collide with S2 (Os231/1, /2) or R22.
- 25 Oct 2026 (method check): no entry or vehicle changes. Added to Not modelled: S49 (1049) on Praha-Podbaba – Roztoky, Sp 1494 / 1495, R49 on hl. n. – Holešovice, and U52 (4052, every 2 h Lovosice – Ústí, comes off the unbuilt Libochovice branch; moved out of "Beyond Ústí"); works re-checked on pid.cz. `check_track.py build_s4`: no meetings outside real crossing places.

## Trains from S5 to the S4 corridor (14 Oct 2026)

`python pipeline/local-rail/build_s5.py` writes `Trains S5 to S4.html` in the project root. Artifact: https://claude.ai/artifact/9V24sqWFpnjztqobgL1CLP

Scope (user, 14 Oct 2026): "Now do the S5 (included) to S4 corridor (excluded)". Asked: the PID core plus all four outer groups; "The track ends in Blato u Jesenice, rest should be in full". 4021 runs every 72 (user's choice; one unit, no clock-face). `base.FULL` is extended only inside this script (Kralupy nad Vltavou, Praha Masarykovo nádraží), so the other sheets rebuild unchanged.

| Area | Line | Every | Vehicles |
|---|---|---|---|
| S5 family + S54 | S5 + S45 Praha-Bubny – Kladno – Kralupy (814; S5 to Kladno-Ostrovec runs through as S45 on workdays) | 60 | 4 |
| | S45 Kladno – Kladno-Ostrovec shuttle (814) | 120 | 1 |
| | R45 Praha-Bubny – Kladno-Ostrovec (814.2; 14 min at Bubny) | 120 | 1 |
| | S50 Kladno – Rakovník (814; 1 h 44 at Kladno forced) | 120 | 2 |
| | R24 Praha-Bubny – Rakovník (Arriva 845; 15 min at Bubny) | 120 | 2 |
| | S54 circuit Hostivice – Noutonice / Středokluky (810; 3-min turn Noutonice) | 120 | 1 |
| Rakovník | S57 Rakovník – Blatno (KJŘ 161 cut at Blatno; hourly Os 16716 :48 / Os 16773 :53, crossing at Oráčov; 810/814) | 60 | 2 |
| | U12 Rakovník – Most (KJŘ 126 cut at Most, game track end; DLB 654; hourly Os 6718 :09 / Os 6711 :03 from Most, crossings Svojetín, Hřivice, Lenešice; reverses Louny) | 60 | 4 |
| | Os Lužná – Jirkov (KJŘ 124, DLB 654; 6-min Jirkov turn) | 120 | 2 |
| | U13 Most – Žatec západ (KJŘ 123 in full, RegioJet ÚK 654; hourly Os 6519 Most :42 / Os 6520 Žatec západ :30, crossing at Volevčice, timed Obrnice out and Počerady in; real 5-min turn at Žatec západ; added 15 Oct) | 60 | 2 |
| Kralupy | S40 Louny (814 out, 810 back, so separate from S40) | 120 | 3 |
| | S40 Kralupy – Slaný | 120 | 2 |
| | S44 Kralupy – Velvary (810; 4-min Velvary turn) | 60 | 1 |
| Straškov | Os Vraňany – Straškov / Horní Beřkovice circuit (841) | 120 | 1 |
| | Os Roudnice – Bříza obec (841) | 72 | 1 |
| | **Total** | | **29** |

- **Engineering works (v3, user 14 Oct 2026):** Masarykovo nádraží is closed 1 Jun – 12 Dec 2026, so S5 + S45, R45 and R24 start and end at Praha-Bubny. The ČD works timetable (cz-k120-2026vyluka03) keeps the annual minutes from Bubny. R45 and R24 also stop at Praha-Výstaviště, added in the script's `load()` wrapper at the passing minute; R24's Bubny and Výstaviště minutes were confirmed on 14 Oct by Arriva's works timetable linked from PID (Bubny L:03, Výstaviště L:06; back Výstaviště S:46, Bubny S:48). Not modelled (user: "don't do those ending in early november"): U14 Měcholupy – Žatec by bus until 9 Nov, and S75 Rakovník – Roztoky by bus until 8 Nov.
- **S57 and U12 simplified (v4, 14 Oct 2026):** the user asked, relayed by the pak128 session, to "simplify the S57 and U12 lines - pick the best pattern to be more uniform" (S57 = 1057, U12 = 4012). Both now run every 60 on one real pair that crosses at real crossing stations every hour; before, they were 2-hourly circuits through all the real families (4 and 5 vehicles). `check_meetings.py` (out train vs. the back train repeated every hour, on single track) found S57 pairs that work: 16716 × 16773 (Oráčov, used, 8 min at Rakovník), 16774 × 16719 (Pšovlky, the alternative on the page, 9 min at Blatno), 16718 × 16773 and 16776 × 16721 (both Pšovlky). For U12 to Osek only 6714 × 6707 worked hourly. v5 (user, 14 Oct 2026: "now U12 I have built only to Most"): U12 is cut at Most, on 6718 :09 × 6711 :03 from Most (also crosses cleanly; 6714 × 6707 is the other option), 4 vehicles, sheet total 27.
- Alternatives on the page: S57 on Os 16774 / 16719 (2 vehicles), S40 as one circuit (4 instead of 5).
- **U13 added (v6, 15 Oct 2026):** the user asked "then add to it U13 in full?". U13 = CIS 4013 Most – Žatec západ, the whole line, every 60 on Os 6519 / 6520 (`check_meetings.py 6519 6520 Most "Žatec západ" 60`: crossing at Volevčice). The save has an empty placeholder Os123 [U13]. The U12 trains outside the pattern on Most – Obrnice are listed (LISTED pair). R25, U52 (4052) and 4011 also use parts of the line; they are not on the sheet. Sheet total 27 → 29, artifact version 8.
- Half-minute arrivals matter for tight turns: Vraňany is in 15:35½, out 15:41, so the turn is set to 5 (with 6 the builder adds a whole interval).
- **S40 corrected (method check, 25 Oct 2026):** `rep_in` 9735 (Slaný 16:29) → 9711 (Slaný 14:31). With :29 the back train left Kralupy předměstí (:56) before the S:54 from Kralupy (Os 9712) got there (:57½), so they met on the single track Kralupy – předměstí (`check_meetings.py 9712 9735 "Kralupy n.V." Slaný 120`: CONFLICT; 9712 × 9711: cross at předměstí, as every real pair does). In-game change: S40 Slaný entry offset 89 → 91 (S:29 → S:31); still 2 vehicles, 29 in all. Also listed: S54 bus 26 – 30 Oct (pid.cz), Os 19746.
- Not modelled: R45 Praha-Bubny peak trains (incl. Sp 1576 to Blatno), single Sp to/from Blatno, S5/S45/S50 off-pattern and morning trains, S54 Bubny pair and weekend Slaný extension, S40 16–19 peak extras, shorts on 4012/4014/4021/4022, no-workday branches (Kralovice, Kolešovice, 4105, Zlonice – Straškov).

## S75 Beroun – Křivoklát – Rakovník (13 Oct 2026)

`python pipeline/local-rail/build_s75.py` writes `S75 Beroun Rakovník.html` in the project root. Artifact: https://claude.ai/artifact/8Ci1ZEfk4aNP89HntfvTbH

Scope (user, 13 Oct 2026): "continue with trains north of Beroun up to S5 (excluding it)". Asked the follow-up: "Only S75 Beroun – Rakovník", and all track is built in the game.
- In JR2026, S5 is Praha Masaryk. – Kladno – Kralupy (1005/1045, R45 = 1145). The user counts Kladno – Rakovník (S50 = 1050, R24) as the S5 family, so it is out.
- Also out: S54 Hostivice – Středokluky – Noutonice, and all lines beyond Rakovník.

| Line | Every | Vehicles |
|---|---|---|
| S75 Beroun – Rakovník (847 RegioFox) | 60 | 3 |

- Pattern: Beroun :59, Rakovník :56. This is the afternoon peak: 14:59, 15:59, 16:59 out; 14:57 and 15:56 back. The two directions cross at Zbečno, where the train to Rakovník waits :22 – :26 (timed as a wait point).
- The turns are 10 min at Beroun and 59 min at Rakovník. The alternative :12 return crosses at Roztoky and needs 3 vehicles too, but puts 54 min at Beroun, so it was rejected under the short main-line stay rule.
- The real line is irregular outside the peak; all those trains are listed under Not modelled.
- **Corrected 25 Oct 2026 (method check):** `rep_out` 7717 → 7745. 7717 reaches Rakovník at :57, after the :56 back leaves, so the documented pattern met on the single track Chlum u Rakovníka – Rakovník (`check_meetings.py 7717 7718 Beroun Rakovník 60`: CONFLICT); 7745 (14:59 → 15:55) crosses only at Zbečno. No in-game change (Beroun :59, Zbečno :26, Rakovník :56, 3 vehicles); Zbečno stay 4 → 3 min, Rakovník 59 → 61 min on the page. Works now listed: Rakovník – Roztoky by bus 29 Sep – 8 Nov (not modelled, owner rule of 14 Oct), Rakovník – Blatno by day 19 – 31 Oct; Kralovice (S58) as a no-workday branch.

## Trains west of Praha: S7, Liteňka, S6, S65, Beroun – Plzeň, Příbram line, R16, R26 (10 Oct 2026, ARCHIVED 13 Oct)

**13 Oct 2026 (user):** "in game we have some specialities - the tracks end at Rokycany, Blatná and Čimelice". The lines that went further now end there, at their real minutes. They use `cut` legs of the real trains, plus a new per-line `cut_at` so that through trains still count as the line's real trains. In the shared builder, `lab()` also shows a train's time at the leg's start.
- Dropped as wholly beyond the track: Os Rokycany – Příkosice and Os Blatná – Strakonice.
- I assumed the Mirošov branch is not built. If it is, re-add `p175`: svc 3221, every 60, rep 27818/27821, turns [8, 12], 1 vehicle, and put 3221 back in `LOCAL`.
- 43 → 33 vehicles. Then the user said "I'm missing trains to Rožmitál". Březnice – Rožmitál has no workday trains in JR2026, only weekend and holiday trains from 25 Apr to 28 Sep, so the workday inventory couldn't see it. It was added as a `season` line, then removed at the user's request: "If rožmitál has no weekday service, it should not be in". It is now listed under Not modelled. Total 33. The sheet was archived the same day: it is in `archive/`, and the artifact is at v8. Also fixed: S60 leaves Březnice towards Beroun at L:43, not L:42.

**15 Oct 2026 (user): the Praha-Smíchov works, modelled ("I want to model both please - you need to validate that in Zlíchov only one vehicle occupies the track").** The user asked for this although the S6 closure ends on 19 Oct; it overrides the S5-sheet rule "don't do those ending in early november" for this sheet.
- S6: Praha-Smíchov – Praha-Zlíchov closed 1 Jul – 19 Oct 2026, 21:00 (PID; ČD works timetable cz-k173-2026vyluka07, no replacement). Every train starts and ends at the temporary stop Praha-Zlíchov. The CIS data already has Zlíchov as a passing point at the works minutes (:48 out, :08 / :38 in), so `load()` in build_beroun.py swaps the Smíchov terminus for it.
- S65: Praha-Smíchov – Praha-Zličín closed 13 Aug – 30 Nov 2026, trains cancelled without replacement (ČD closure 22963; no works PDF exists for it). `load()` cuts every 1065 train at Praha-Zličín, at the annual minutes.
- Checked: all 95 S6/S65 workday trains match the PID GTFS of 29 Sep (Wed 7 Oct) to the minute.
- S6 is now **one line** for the Beroun and Nučice trains (legs 19916, 19923, 19966, 19967; Zlíchov terminal, 10-min turns). Two separate lines would put two trains at Zlíchov for 10 min every half hour. vagonweb backs the shared line: 847 006 + 847 018 ran Os 19923 and then Os 19968 on 4 Jun 2026. This replaces the earlier "offered but not done" note.
- `one_at_a_time()` checks Praha-Zlíchov, the Hlubočepy – Zlíchov track and Praha-Zličín over 13:00 – 16:59 and stops the build on a clash. Result: Zlíchov :08 – :18 and :38 – :48; Zličín :36 – :19.
- Vehicles: S6 5 → 4, S65 3 → 2, so the sheet total is 33 → 31. Republished as artifact v9.
- Not modelled: the short S7/R16 works at Smíchov (20 Oct – 13 Nov, a few days each).
- **Final S6, the same day (user: "prepare the final S6 after exclusion but with the combined line"):** `S6_WORKS = False` in build_beroun.py. S6 runs from Praha-Smíchov at the annual minutes and stays one combined line. Turns are `[10, 5, 10, 5]`, so it stands 5 min at Smíchov (in :11 → out :16, in :41 → out :46) instead of 35. Still 4 vehicles. The vagonweb sighting is exactly this turn (Os 19923 in 17:11, Os 19968 out 17:16). `inv_svcs={'1006'}` stops S7 trains from counting as Smíchov – Beroun stretches. The Zlíchov entries are kept in the S6 notes. `S6_WORKS = True` rebuilds the works version, including its Zlíchov checks. S65 stays at Praha-Zličín until 30 Nov; after that, drop the 1065 part of `load()`. Republished as artifact v10, 31 vehicles.
- **Both S6 on one page, the same day (user: "why isn't there big table for S6 befor the end of works?"):** with `S6_WORKS = False`, `load()` also makes Zlíchov copies of the S6 trains (by_num keys `"<train> Zlíchov"`, real numbers kept, not in the workday list so the inventory counts each train once). Line `s6z` "S6 until 19 October" runs on them as a full section (entries, round trip, real trains). It has `'temporary'` (the base builder leaves it out of the area and page totals, and shows "(4, the S6 vehicles, until 19 October)") and `'same_vehicles_as': 'S6'` (grouped with S6 in the same-minute check). The Zlíchov checks in `track_checks()` now always run. Artifact v11, still 31 vehicles.
- **Ex6 to Rokycany (user, 15 Oct 2026: "add me to the latest file Ex6 to Rokycany please"):** the hourly Ex6 path is two lines every 120 with their own coaches. **Ex6 Cheb** is IC Západní expres 55x/56x (legs IC 560 / 561). **Ex6 München** is EC 35x out and alex RE 35x back (legs EC 352 / RE 357). The real trains pass Rokycany without stopping, so `load()` makes copies cut there at the passing minute (keys `"<train> Rokycany"`), and `ex6_real()` fills their real-train lists by direction. The Praha end is real: Vysočany :22 → hl. n. :28 – :35, back hl. n. :21 → Vysočany :34 / :31. The trains turn 21 min at Rokycany and stand 48 / 51 min at Vysočany, with 2 + 2 vehicles. `base.CATS` gets '63' IC and '50' EC. S70 is timed at Hořovice both ways (Ex6 München overtakes it there). Rokycany holds up to 3 trains (L:49 – L:56), Vysočany 1. Not modelled: the Pendolino 503 / 504 and rj 512 / 515 slots. Artifact v12, 35 vehicles.

- **S65 for 1 – 12 Dec 2026 (user, 1 Dec 2026: "there is a special timetable for Dec1 - Dec13"):** PID notice "Praha-Smíchov" (1 Dec 03:00 – 12 Dec 23:59, modernisation of Praha-Smíchov finishing) and ČD works timetable `cz-k122-2026vyluka06.pdf`. S65 runs to Praha-Smíchov again; Smíchov – Žvahov takes 5 min instead of the annual 18 – 19, so out :00 (annual :47) and in :55 (annual :09). Every minute from Praha-Žvahov on is the annual JR2026 one. `load()` no longer cuts 1065 at Zličín: it sets the Smíchov minute of every line-122 train (also S54 Os 19733) to Žvahov ∓ 5 and asserts it against `S65_DEC_SMICHOV`, the 36 Smíchov times copied from the PDF. Line `s65`: terminal Smíchov, `turns [10, 5]` (5 min at Smíchov, 22 at Rudná), `inv_svcs {'1065'}`, 2 vehicles (3 if the 5-min turn is too tight in the game). Zličín is no longer timed, and `track_checks()` checks only Zlíchov. LISTED gains Smíchov – Hostivice both ways and Zličín – Rudná. The real-train list is the annual one with December Smíchov minutes; the works timetable also runs 25902 (Smíchov 6:00) and 25911 from Rudná 10:10 (annual: from Hostivice), named in the note. From 13 Dec JR2027 applies: refresh S65 with the JR2027 data then. 35 vehicles.

`python pipeline/local-rail/build_beroun.py` writes `archive/Trains Beroun Plzeň Příbram.html`. Artifact: https://claude.ai/artifact/HopRNc92gS41cs9kQ6jroj

Scope (user, 10 Oct 2026): "S7, Beroun-Plzeň, Beroun-Příbram -> wherever, Liteňka and other trains around it - no need to go north of Beroun and stay west of Vltava". So no Rakovník line, no Ex6/EC on Beroun – Plzeň, no other Plzeň-hub lines (all listed).

| Area | Line | Every | Vehicles |
|---|---|---|---|
| S7 and Liteňka | S7 Praha hl. n. – Beroun (471) | 30 | 4 |
| | S7 Řevnice, Praha-Smíchov – Řevnice (162 + double-deck push-pull, so own line) | 30 | 3 |
| | S76 Liteňka Zadní Třebaň – Lochovice (814; crossing at Všeradice) | 120 | 2 |
| Smíchov | S6 Smíchov – Beroun (847) | 60 | 3 |
| | S6 Nučice (847) | 60 | 2 |
| | S65 Smíchov – Zličín – Hostivice (reverses) – Rudná (810) | 60 | 3 |
| Beroun – Rokycany (cut 13 Oct) | R16 "Berounka" Praha – Rokycany (193 + coaches; 7-min turn at Rokycany joins two real minutes) | 60 | 3 |
| | S70 Beroun – Rokycany (650; 1 h 54 min at Rokycany) | 120 | 2 |
| | Os Hořovice – Rokycany (650; what is left of the Os/Sp chain via Plzeň) | 120 | 1 |
| Příbram line (cut 13 Oct) | S60 Beroun – Příbram – Blatná (814; the real Blatná trains 7914/7913) | 120 | 2 |
| | Os Březnice – Čimelice (814) | 120 | 1 |
| | R26 Praha – Čimelice (Arriva 845; from and to the Praha-Malešice depot, the real peak empty runs) | 120 | 4 |
| Kolín – Čáslav – Havlíčkův Brod (added 10 Oct) | S20 Kolín – Havlíčkův Brod (650.2; 1020, Vysočina part svc None) | 120 | 2 |
| | S20 Čáslav (650.2; the odd-hour trains that end at Čáslav) | 120 | 1 |
| | **Total** | | **33** |

- PID labels from the CIS line number (S6 = 1006, S60 = 1060, S70 = 1070, S76 = 1076). The non-PID lines are named by route.
- Os/Sp Hořovice – Plzeň – Přeštice (user, 10 Oct: "as it truly is in reality"): one line through the real chain of the 650s. Hořovice L:12 → Plzeň (ends), Sp Plzeň S:03 → Rokycany, Sp S:42 → Plzeň, Sp L:03 → Rokycany, Os S:03 → Přeštice, Os L:09 → Hořovice. Plzeň and Rokycany are terminal at each leg start. The minutes allow only this chain. It replaced the first version (Os line waiting at Rokycany plus a separate Sp line), also 3 vehicles.
- R26 Praha end (user, 10 Oct: 1 h at hl. n. too much; then "if the peak vehicle really goes to Malešice, model it even with an extra vehicle"): the afternoon-peak R 1172 / R 1171 run from and to Praha-Malešice (via Vršovice – Eden – Zahradní Město, never Libeň), so the line uses their raw minutes. Depot S:53 → hl. n. L:03 – L:22; hl. n. S:22 – S:29 → Malešice L:01. 5 vehicles; `Praha-Malešice` is in `DEPOTS`. A Vršovice version (v2, 4 vehicles) was replaced.
- S20 (user, 10 Oct: "add Kolín -> Světlá nad Sázavou -> wherever ... just these, no other local branches - only the correct terminus for these trains"): workday Kolín S:34 → Havlíčkův Brod (even hours), L:34 → Čáslav (odd hours); Havlíčkův Brod L:05 → Kolín, Čáslav S:58 → Kolín. Two lines, real termini; Žďár/Jihlava through trains are weekend or morning only. Out: R9, Sp Praha – Kutná Hora, 235 through trains, Čáslav – Třemošnice.
- S60 to Strakonice confirmed (user: "if you truly think the through trains are closer to reality, do it that way"): in the 13–19 window 6 of 8 trains run through, and from Beroun 3 of the 4 afternoon trains go to Strakonice.
- S60 (user asked to reverify): PID S60 = line 1060 = Beroun – Březnice only. Every train runs on as 3160, to Blatná, and about half to Strakonice (Beroun 11:01, 13:01, 15:01, 19:01). In the afternoon 6 of 8 run through, so the line stays Beroun – Strakonice; the page lists all day's ends.
- Done 15 Oct 2026 (see above): one shared S6 line, at Praha-Zlíchov during the works. R26 with the Malešice depot runs would need 5 vehicles.
- Builder additions: `circuit` (stations in leg order), `B` (route label), `cat_of` (Os/Sp per real train), per-line `inv_svcs` (R16/R26 inventory only their own trains), `mid` (a leg boundary that is not a terminus: direction, route and B end run through it), and `dur()` for round trips that are not whole hours (S49 had said "1 h" for 1 h 30). `vagonweb.py` takes the operator as a 5th argument (Arriva = ARV).

## S49 Praha-Hostivař – Roztoky u Prahy (9 Oct 2026, ARCHIVED 10 Oct)

> **ARCHIVED (user, 10 Oct 2026: "archive all (all done)"):** the page is in `archive/S49 Hostivař Roztoky.html` and `build_s49.py` writes there. Artifact EVZrB7zSxCzxEU2rGfsaLk left as published (its round trip label still says "1 h"; the rebuilt file says 1 h 30 min).

`python pipeline/local-rail/build_s49.py` writes `archive/S49 Hostivař Roztoky.html`. Artifact: https://claude.ai/artifact/EVZrB7zSxCzxEU2rGfsaLk

- PID S49 = CIS service 1049. In the morning and afternoon peaks it runs every 30 min the whole way (Hostivař :03 / :33, Roztoky :15 / :45). Outside the peaks only the hourly :33 / :15 trains run to Hostivař; the others turn at Praha-Libeň (listed, not modelled).
- One line every 30, 3 vehicles. Real turns: 12 min at Roztoky, 20 min at Hostivař. Only the termini are timed. Route via Malešice (no stop) – Libeň – Holešovice; no Praha hl. n.
- vagonweb has no composition for S49 numbers, so the unit type is open.
- Builder: interval 30 shows the real time as ":03 and :33 every hour".
- Misunderstanding on the way (user, 9 Oct): "change the local trains to S49" meant this line, not renaming the 220 Os on the archived Benešov sheet. The rename was reverted, and that sheet rebuilds identically.

## R18 Slovácký expres, coupled (9 Oct 2026, ARCHIVED 10 Oct)

> **ARCHIVED (user, 10 Oct 2026):** the page is in `archive/R18 Slovácký expres.html` and `build_r18.py` writes there. Artifact V8hoXRQ3jnL3DbpR941PQ3 left as published. The old RegioJet and Leo Express pages (`regiojet-lines.html`, `leoexpress-lines.html`) moved to `archive/` the same day.

`python pipeline/local-rail/build_r18.py` writes `archive/R18 Slovácký expres.html`. Artifact: https://claude.ai/artifact/V8hoXRQ3jnL3DbpR941PQ3

The real train (vagonweb 2026, every workday R18): a RAILL 193 Praha-Vršovice – Staré Město and a ČD 750.7 Staré Město – Luhačovice. Five coaches run through to Luhačovice; one Bmz runs only to Staré Město. The fork's coupling (engine `CLAUDE.md`, "Coupling trains", R12a/R12b) models it:

| Line | Vehicles in the game | Every | Timed (offset) | Vehicles |
|---|---|---|---|---|
| R18 (primary) | 193 + Staré Město Bmz; Praha odstavné nádraží – Vršovice – Staré Město | 120 | depot S:34 (94), Vršovice S:47 (107), hl. n. S:58 (118), Pardubice S:02 (62), Olomouc L:31 (31), Staré Město L:36 (36, terminal, waits 1 h 18); back Přerov S:15 (75), Olomouc S:31 (91), Pardubice S:00 (60), hl. n. L:11 (11), Vršovice → depot L:21 (21) | 5 |
| R18 Luhačovice (joining) | 750.7 + 5 through coaches; depot – Vršovice – Luhačovice | 120 | same as R18 on the shared part, plus Staré Město out S:33 (93), Luhačovice S:31 (91, waits 1 h 11), Uherský Brod S:57 (117, crossing); **Couple with R18, wait up to 10 min** at the depot entry and at Staré Město towards Praha | 6 |

- The pair stays coupled through the Praha end (same next stops) and parts at Staré Město going out. Under the wire the 750.7 is idle (fork mixed traction). The coaches can't change engine in Simutrans, so the 750.7 rides to Praha, which isn't real.
- Real parity is kept on purpose: Luhačovice out S:31 and Staré Město L:36, both real. With 5-min turns the lines would need 9 vehicles but would run on invented hours.
- Praha end: the real empty runs Praha Jih ↔ Vršovice from the raw CIS locations (`depot_leg`, `{'raw': ...}`).
- Not modelled: the one-a-day R18s (Zlín, Veselí, Přerovský zubr, Olomouc – Luhačovice, early and late ones). The inventory covers only R18 (svc 18) trains (`run(..., inv_svcs={'18'})`).
- Builder additions: `depot_leg` (raw empty runs), `couple` (couple entries shown in the Stay column), `couple_with` (the joining line shares its primary's slots in the same-minute check), and `FULL` "St. Město u U.H.". Archived sheets: only the expanded station name changed in their coverage tables.

## R49 · local trains around Benešov (9 Oct 2026, ARCHIVED the same day)

> **ARCHIVED (user, 9 Oct 2026):** the page is in `archive/Local Trains R49 Benešov.html`, and `build_benesov.py` writes there. The artifact C1sFtgu1AKdCo28ce8FNeb is left at version 6. Work moved on to the R trains to Luhačovice.

`python pipeline/local-rail/build_benesov.py` writes `archive/Local Trains R49 Benešov.html`. Artifact: https://claude.ai/artifact/C1sFtgu1AKdCo28ce8FNeb

The script only holds the design (`LINES`, `LISTED`, `NOT_MODELLED`, `SHARED`, `HEAD`). It builds with `build_012_014_235.run()`, which now takes another sheet's lines and texts; the archived sheet still rebuilds byte-identical. `run(..., along=True)` keeps a train's run unbroken through stations of the sheet's other lines (an Os stopping at Mezno is still on the R49 route).

| Line | Real route (svc) | Every | Timed | Vehicles |
|---|---|---|---|---|
| R49 Tábor | Praha-Holešovice – Praha hl. n. – Benešov – Tábor; back via Malešice – Libeň, not hl. n. (1149) | 120 | Holešovice S:05 (65), hl. n. S:15 (75), Říčany S:38 (98), Benešov L:07 (7) / S:49 (109), Tábor S:05 (65); Holešovice in L:45 | 2 |
| R49 Olbramovice | Praha-Holešovice – Olbramovice, both ways via hl. n. | 120 | Holešovice L:05 (5), hl. n. L:15 (15), Říčany L:38 (38), Benešov S:07 (67) / L:49 (49), Olbramovice L:36 (36, waits 1 h 18), hl. n. back S:41 (101) | 2 |
| 223 Sedlčany | Benešov – Olbramovice (reverses) – Sedlčany (1098) | 60 | Benešov :33, Olbramovice :50 / :25, Sedlčany :53, Štětkovice in :07 (crossing) | 3 |
| 222 Vlašim | Benešov – Vlašim (1099) | 60 | Benešov :32, Vlašim :26, Postupice in :48 (crossing) | 2 |
| 220 Os | circuit Tábor → Olbramovice → Votice → Olbramovice → Tábor (1090) | 120 | Tábor S:39 (99), Olbramovice → Votice L:42 (42), Votice S:11 (71), Olbramovice → Tábor S:42 (102); Olbramovice and Votice terminal | 2 |

- R49 (user, 9 Oct 2026), three rounds:
  - Hourly to Tábor: too many next to R17.
  - Then: "model R49 properly ... Praha-Benešov is more often".
  - Finally: "R49 is clearly hourly between Praha hl.n. and Benešov u Prahy in afternoon peak. You know better about the holešovice mess and what to do after Benešov".
- R49 design:
  - Hourly from Praha-Holešovice :05 (hl. n. :15) to Olbramovice, the real afternoon short terminus (Sp 2481/2480). Olbramovice has room; S9 turns at Benešov.
  - Every other train goes on to Tábor (user, 9 Oct: "continue to Tábor every 120mins - making it far from the local train"). It runs in the even hours: Holešovice S:05 (the real 16:05 and 18:05), Tábor S:05. That keeps it 31–39 min from the 220 Os both ways; odd hours would give only 21–26 min. The real Tábor departures (odd hours) move by an hour.
  - Praha end (user, 9 Oct: "okay with Malešovice bypass if it is in the data"). In CIS JŘ every afternoon R49 to Holešovice runs Hostivař → Malešice → Libeň (7 min, no passengers) → Holešovice (Sp 2478, 2480); so does the early 2473 out.
  - R49 Tábor comes back that way, on the minutes of Sp 2478 (Holešovice L:45, 20 min turn).
  - R49 Olbramovice comes back via hl. n. on the minutes of Sp 2474, so hl. n. keeps an R49 towards Praha every 2 h.
  - Everything out of Praha runs via hl. n. (Sp 2483).
  - The R49 Olbramovice sets wait 1 h 18 at Olbramovice (in S:18, out L:36), because S:36 is R49 Tábor coming through. 2 + 2 vehicles; the sheet has 11.
  - Builder: `{'cut': (train, from, to)}` legs (part of a real train) and `shift` (move a whole line by whole hours).
- The real afternoon R49 trains to Praha skip hl. n. (Říčany → Malešice → Libeň → Holešovice). The page prints a separate "Back:" stations line when the return calls at other stations.
- vagonweb: R49 is filed as Sp "Sázava" (relace CZ-220), and `vagonweb.py` now takes a category and train name (`... CZ-220 2483 Sp Sázava`). It is a 362 locomotive with five coaches; the locals are all planned 841.3.
- Listed, not modelled: R17 and the other long-distance trains, S9 and the other Praha trains, the Os from České Budějovice, Veselí and Jindřichův Hradec that turn at Chotoviny, the R49 short trains, and the early and late Os.

The 010 / 062 / 064 / 260 sheet (`Local Trains 010 062 064 260.html`) was hand-written on 3 Oct 2026 and has no script here.

## 012 · 014 · 235 · Posázavský pacifik 210 · 212 (5 and 8 Oct 2026)

`python pipeline/local-rail/build_012_014_235.py` writes `Local Trains 012 014 210 212 235.html` in the project root (until 8 Oct 2026 it was `Local Trains 012 014 235.html`). Artifact: https://claude.ai/artifact/KXnUf8bh9Ck1W2xBiJuSQR

### Posázavský pacifik (8 Oct 2026)

| Line | Real route (svc) | Every | Timed | Vehicles |
|---|---|---|---|---|
| 210 Čerčany + Čisovice | circuit Praha hl. n. → Čisovice → Praha hl. n. → Čerčany → Praha hl. n. (1088 + 1008) | 240, Also at | Praha → Čisovice 15 (135, 195); Vršovice 30 (150, 210); Čisovice 37 (97, 157); Praha → Čerčany 115 (175, 235); Týnec 53 (113, 233); Čerčany 17 (77, 137); Jílové 63 (123, 183); both Praha entries terminal | 6 |
| 210 Čerčany + Dobříš | circuit Praha hl. n. → Dobříš → Praha hl. n. → Čerčany → Praha hl. n. | 240 | Praha → Dobříš 75, Vršovice 90, Dobříš 186, Praha → Čerčany 55, Týnec 173, Čerčany 197, Jílové 3; both Praha entries terminal | 2 |
| 212 | Čerčany – Zruč nad Sázavou (1080) | 120 | Čerčany L:16 (16), Zruč L:08 (8); towards Čerčany Ledečko S:05 (65), Sázava S:22 (82), Samechov S:38 (98) | 2 |
| 212 Sázava | Čerčany – Sázava (1080) | 120 | Čerčany S:16 (76), Sázava L:22 (22), Samechov towards Čerčany L:38 (38) | 1 |
| 212 Havlíčkův Brod | Zruč nad Sázavou – Ledeč – Světlá nad Sázavou – Havlíčkův Brod (1082) | 60 | Zruč :56 (5 min turn), Ledeč nad Sázavou towards Havlíčkův Brod :31 (9 min, crossing), Havlíčkův Brod :37 | 3 |

- 210 (user, 8 Oct 2026): no long stays at Praha hl. n., and at most one vehicle's worth of Dobříš.
  - 210 is two circuits through Praha hl. n.: in from Čerčany :04 → out to the Dobříš branch :15 (11 min); in from the Dobříš branch :34 → out to Čerčany :55 (21 min). Every 240: Dobříš takes one hour in four, and Čisovice the other three through Also at.
  - Both branches run 847 RegioFox, though vagonweb sightings show the units mostly staying on one branch. The circuit is a game simplification the user chose.
- Variant tried and rejected (9 Oct 2026): separate lines with the real empty runs to the Praha-Libeň sidings (S8: Os 9020 hl. n. 19:14 → Libeň 19:20; Os 9013 Libeň 14:29 → hl. n. 14:35) and 15-min depot ends for the Dobříš branch, 9 vehicles. The user preferred the simpler circuits. The `depot_leg()` builder code went with it; the variant script is only in that session's scratchpad.
- Builder options added for 210:
  - `step`: legs move by whole hours inside interval 240.
  - `turns`: the turn before each next leg. For Čisovice it is 60, which gives the real 1 h 15 min wait that the Also-at slot order produces.
  - `also`: Also-at offsets. Vehicles = cycle ÷ interval × slots. The page lists the smallest slot as Offset and the rest as Also at.
- Also at cannot change the route, so the trains that really start or end at Praha-Vršovice (depot runs) run from and to Praha hl. n. in the game.
- 212 Čerčany – Zruč is two 810s alternating (810 501 and 545 on 18 Jun). 212 Sázava is an 814. Zruč – Havlíčkův Brod is 841s with a real 5-minute turn at Zruč (841 009 on 18 Jun).
- `min_turn` per line: Čerčany 8 min (210) and Zruč 5 min (212 Havlíčkův Brod) are real turns. The default 10 min would add a vehicle to each line.
- 212 even hours from Čerčany: only the 14:16 goes to Ledečko on workdays. The 16:16 and 18:16 end at Sázava (CIS JŘ and vagonweb). The 14:16 814 rides back attached to Os 9222 Zruč 14:06, which is "814 Ledečko – Čerčany" in the plan. Together with Zruč → Kácov → Zruč, that is a once-a-day move bringing the two 814s to Čerčany, so it is listed, not modelled.
- `svc` can be a list: the trains from Havlíčkův Brod have no svc at their first stop.
- Hourly lines (every 60) show the real time as ":55 every hour". "Leave up to" stays automatic.
- `inventory()` now splits each train into runs of consecutive stops on the line. Without that, S9 Praha – Benešov trains, which stop at Praha hl. n., Praha-Vršovice and Čerčany, looked like Praha – Čerčany trains. A stretch that mixes modelled trains with others (Praha – Skochovice: the S8 trains plus the Davle short) gets one row for each kind. The 012/014/235 inventory is unchanged.

The design is the `LINES` list in the script: one real train each way per line, plus wait points that aren't long stays. Everything else is read from the data: times, stations, timed stops, round trip, vehicles and the real-train lists.

| Line | Real route (svc) | Every | Timed | Vehicles |
|---|---|---|---|---|
| 012 | Pečky – Kouřim (1011) | 120 | Pečky S:12 (72), Kouřim L:10 (10), Plaňany towards Pečky L:29 (29) — crossing | 1 |
| 012 short | Pečky – Bošice (1011) | 120 | Pečky L:12 (12), Bošice S:16 (76), Plaňany towards Pečky S:29 (89) — crossing | 1 |
| 014 | circuit Kolín – Ledečko – Kolín – Uhlířské Janovice – Kolín (1018) | 120 | Kolín → Ledečko S:47 (107), Ledečko S:07 (67), Ratboř towards Kolín L:02 (2), Kolín → Uhlířské Janovice L:47 (47), Uhlířské Janovice L:33 (33), Ratboř towards Kolín S:02 (62); both Kolín entries stop type terminal | 3 |
| 235 | Kutná Hora hl. n. – Zruč nad Sázavou (1028) | 120 | Kutná Hora L:05 (5), Zruč L:21 (21), Zbraslavice towards Kutná Hora S:01 (61) — 17 min, Malešov towards Kutná Hora S:28 (88) — 5 min | 2 |
| 235 short | Kutná Hora hl. n. – Zbraslavice (1028) | 120 | Kutná Hora S:05 (65), Zbraslavice L:01 (1), Malešov towards Kutná Hora L:28 (28) — 5 min | 1 |
| 235 město | Kutná Hora hl. n. – Kutná Hora město (1028) | 120 | hl. n. L:14 (14), město S:32 (92) | 1 |

- **Third pass (user, 5 Oct 2026): short stays at main-line stations.**
  - 014 became one shared circuit, because vagonweb shows the same 814 units alternating between the branches. Kolín now has 31 min instead of 91, and the line needs 3 vehicles instead of 4, so 9 in total.
  - 012 and 235 stay separate. 012 shares its 810s, but Pečky's stay is fixed at 26 min by the real :46/:12. 235's město shuttle uses its own 810s.
  - The script supports lines made of several legs (`legs`, `terminal`).
  - `vagonweb.py` reads the compositions.
- **Second pass (user, 5 Oct 2026).**
  - The user asked about the peak Uhlířské Janovice trains on 014 and the Kutná Hora-only trains on 235, which became 014 short and 235 město. That made 9 vehicles.
  - **012 short** was found by the new train inventory: Pečky has a train every hour at :12, to alternating ends.
  - **Coverage check:** `inventory()` groups every workday train by the stretch it runs on each line. The build stops on any stretch that is neither modelled nor in `LISTED`, and the page shows the table under "Every workday train on these lines". That makes 10 vehicles.
  - **Whole minutes only:** the game has no half minutes. Every time is rounded down, as in the printed timetable, and stays are computed from the rounded times.
- **235 short** is the real afternoon Kutná Hora – Zbraslavice trains (15:01, 16:05, 17:01) in the hours between the Zruč trains. Together the two lines give Kutná Hora – Zbraslavice an hourly service, as in reality.
  - Os 19215 Kolín 13:41 → Zbraslavice (svc 1020) is the same vehicle's one through run, and is not modelled.
- **Offsets:** odd hours first, (time − 60) mod 120, the user-confirmed rule. See the note in `../md-cr/README.md` about the fork source counting from midnight.

## Line numbers on the train cards: `boards.py` (22 Dec 2026)
The "Line number" block of every train card on every page (rule: `kb/rules/rail-sheets.md`). Data: `data/boards_2027.json` (`--data`, line code per passenger stop from JR2027) and
`data/boards_save.json` (`--save <full export>`, the Board texts of every rail line in the game). `--audit` prints all cards and marks with `??` what does not agree. Hand-set numbers: `OVERLAP`, `WHOLE`, `CARD`.
Checked on 22 Dec 2026: the numbers of all cards against the "Linka" row of the printed 2027 tables, and against the owner's own texts: S54, S4 Ústí, S40 Louny and the 210 circuits came out the same from the data alone; S32, S70 / P2, Ex1 / R62 and the way back of 064N are set by hand; S5 + S45 (he has the change at Kladno) and 064N towards Mladějov (Mladá Boleslav hl. n.) differ.

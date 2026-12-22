# Method check, Opava (city) and Opavsko · Hlučínsko, state of Tue 15 Dec 2026 (written 12 Dec 2026)

The source is the ODIS Opavsko · Vítkovsko · Hlučínsko sheet, v11 (pipeline `../odis-regional-opavsko`, timetable of 20 Oct 2026, buses of
the ODIS live map of 20 Oct). It is not touched and still rebuilds as before. The new state runs the same shared scripts
(`../odis-regional-hko/scripts`) on the CIS JŘ exports of 11 Dec 2026 with `--base opava` and `--base opavsko`; how to run it is in
`README.md`. Method: `../bus-schedule-method.md` v4.

## 1. The timetable of 15 Dec against 20 Oct

- **Versions:** each licence's version valid on Tue 15 Dec 2026, by the shared rule (latest "valid from" wins, then the shortest
  validity). All are versions from 13 Dec 2026.
- **Diversions:** 242 (902242, 903242), 234 (903234) and 261 (902261) run diversion versions until 28 Feb 2027 that leave out
  Březová, střed; 234 serves Březová, škola instead, and 261 also stops at Šenov u Nového Jičína, Jeremenkova. The same works ran from
  June to December 2026 (versions from 29 Jun), so they are long works and are modelled as they run, as the source did. The diversion
  version of 902262 runs the same trips as the regular one on the 15th.
- **Opava, Psychiatrická léčebna:** the regular 13 Dec versions of 241, 243 and 262 no longer serve it. The source modelled it as a short
  closure (to 23 Nov), so that owner check is gone. 202, 204, 217, 246 and 267 still serve the stop.
- **Line 204:** the owner check on 204 (the regular trolleybus line against the replacement buses of the October Vrchní works) is
  settled: the 15 Dec timetable is the regular route.
- **Day check:** the trips of Tue 15 Dec are compared with Mon 14, Wed 16, Thu 17 Dec and Tue 12 Jan 2027, licence by licence (`authoring/days_1215.py`). No trip
  runs on one of those days and not on the others.
- **Trips changed** (`authoring/tripdiff_1215.py <line>`: old and new trips paired by ends and nearest minute). Afternoon changes:
  - 075: 18:13 → 18:12 and the evening trips each 1 min earlier (outside the model hour, no row affected).
  - 216: Vávrovice, pošta is renamed Vávrovice, dům služeb (every trip).
  - 217: Divadlo – Slavkov trips +3 min, 13:51 → 13:48, morning trips re-planned; one trip via Otice each way.
  - 235: a new trip at 15:45.
  - 236: intermediate minutes only.
  - 238: a new trip at 13:40 from Odry.
  - 241, 243, 262: Psychiatrická léčebna left out.
  - 250: Krnov, Opavská is renamed Krnov, Opavská sídliště.
  - 260: Horní Benešov – Velké Heraltice short trips +10 min.
  - 261: Šenov, Jeremenkova added (diversion).
  - 281: Bolatice, Borová 15:23 → 15:43.
  - 290: Muglinovská 15:46 / 16:16 → 15:51 / 16:21; Hať 12:29 / 13:49 → 12:27 / 13:47.
  - 293: Hlučín 15:10 → 15:15.
  - 555: 13 trips 1 min earlier at Starý Bohumín (16:01 → 16:00 …).
  - 678: Fulnek 14:17 → 14:20, through Polanka instead of Poruba.
  - 920: Velké Heraltice, U Zámku and Šumperk, Jesenická added.
  - 923: Olomouc end through Týneček (5 more stops), Opava 14:23 → 14:20.
  - Morning or evening only: 201, 214, 215, 218, 237, 245, 253, 284.

## 2. What that does to the rows (Step 4 per leg, window = the line's model hour)

Every source spec was re-read on the new trips (`scripts/run.py`) and compared slot by slot with the source schedule (exact hits, not only
typed values). Changed:

| Line | Reading on 15 Dec | Row |
|---|---|---|
| 290 | Ostrava (sad B. Němcové) 14:44, 14:59, 15:24, 15:54, 16:24; Hať 14:47, 15:31, 16:07, 16:37 | every 120, Ostrava 14:44 / 14:59 / 15:24 / **15:54** (was 15:49), Hať unchanged; all 8 exact; 4 buses; 16:24 bus goes home (as 16:19 before) |
| 238 | the new 13:40 makes 13:40–15:40 the busiest 2 h (5 departures against 3 in 15:00–17:00); the old Vítkov slot 15:02 has no bus | every 90 kept: Vítkov **13:50** (and 15:20, 3 min to 15:23), Odry 14:40 (= 16:10, unchanged); exact; 1 bus (was 2) |
| 238 Klokočůvek | about one trip in three runs via Klokočůvek, which no other line serves (before: the 238 row was routed via Klokočůvek by `stops_via` although its slot trips do not go there) | new line every 240 (six trips a day each way, as the real ones), Vítkov 14:12, Odry 16:10, exact; 1 bus |
| 235 | 13:05, 14:20, 15:45 (new), 16:55 | 'auto' every 90 at 16:55 still passes (2 real departures, 1 slot, exact); set by hand; 15:45 off the pattern |
| 555 | from 14:28 Bohumín :00 / :28, Ostrava :20 / :50, on two roads through Nový Bohumín, each with its own buses | **two lines**: 555 (Okružní road) Bohumín :28 / Ostrava :20; 555 Mírová Bohumín :00 / Ostrava :50; every 60, all window slots exact, 2 + 2 buses (was 4 on one line whose stop list was the road of half its slots) |
| 923 | Opava 14:20 (was 14:23), Olomouc 18:00 | 'auto' slots set by hand: 14:20 / 18:00, every 480 |
| 260 | the 853260 trips (another operator's licence of the same line, which the plan gives to this page) are read now | the 'auto' Bruntál slot moves 20:17 → 20:16 (the real minute; knot running time 21 min) |
| 217 | Koupaliště :04 / Slavkov :25 unchanged in the window; | values kept; the stop list is now the :04 trips' road (via Psychiatrická léčebna, Latarna), not the Otice road of the 7:04 |

Step 4 audit after the change (`audit-step4.md` in both folders): Opavsko 121 timed legs, 112 pass. The 9 that fail are the source's
documented approximations, unchanged: 248, 251, 254 and 920 are approximate (248 and 920 are on the owner checks), and 281 is FEWER
(an outstation line at its inbound rate). Opava has 30 legs, 28 pass; the two that fail are 217, on its owner check. No new failure.

## 3. Through and switching buses (rule of 11 Dec 2026)

Evidence:
- the JDF Navaznosti "M" rows marked "bez přestupu", with both trips running on the 15th (`authoring/through_1215.py`, 146 rows, all licences of both
  pages, and the rows of every other licence that point at them);
- the 20 Oct live-map chains (`authoring/chains_2010.py`): the same plate going from one line's trip to another's at the same stop within 20 min, 12:00–20:00.

Modelled (they run both ways, all afternoon):
- **252 + 255 at Kobeřice.** Every 255 trip from Kobeřice comes from a 252 trip, and every 255 trip into Kobeřice goes on as 252, all day.
  In the JDF the afternoon pairs are 13:23 → 13:25, 15:07 → 15:09 and 17:06 → 17:09 one way, and 13:42 → 13:45, 14:42 → 14:45 and
  16:44 → 16:45 the other. On 20 Oct buses 22-0003, 22-1050 and 22-1044 did this. One Simutrans line, 252 + 255, every 120: Opava 14:20,
  Kobeřice (255) 15:09, Chuchelná 14:18, Kobeřice (252) 14:45, 2 buses. The other 252 pair (Opava 14:50, Kobeřice 13:45) is 252 on its
  own, with 1 bus. Kobeřice is timed both times, like a terminus. Buses for 252 and 255 together: 4 → 3.
- **236 + 237 at Budišov.** Every afternoon 237 round is a 236 bus that comes in from Vítkov and goes back to Vítkov: 14:57 (bus ?),
  15:52 (23-1007), 16:17 (23-1008), 14:57 (23-2006). The JDF marks 16:16 → 16:17 and 17:30 "bez přestupu". This is two Simutrans lines,
  each every 120:
  - 236 + 237 Staré Oldřůvky: Vítkov 15:35, Budišov 15:52, Oldřůvky 16:05, Budišov 16:50.
  - 236 + 237 Dvorce: Vítkov 16:00, Budišov 16:17, Dvorce 17:13, Budišov 15:40 (= 17:40; the real 17:30 is 10 min earlier, outside the
    window).

  All window slots are exact. 1 bus each; 236, 237 and 237 Dvorce took 4.

Not modelled, with the reason:
- 290 → 292 at Ostrava, 3 times on 20 Oct (13:26, 14:55 and 15:50 from Muglinovská). These are buses going home on another line: one way,
  once per bus. Closing the round would need an empty Chuchelná / Strahovice → Hať line (no empty returns).
- 075 → 281 at Hlučín, 14:35 → 14:40 and 15:05 → 15:10 in the JDF: one way, twice, to the Bolatice short trips.
- 203 → 201 at Praskova and Divadlo, and 202 → 204 at Holasická: only from 18:00 and in the early morning, not in the afternoon.
- 240 → 233 at Melč, 235 → 236 at Vítkov, 260 → 249 at Velké Heraltice, 293 → 284 at Hlučín, 920 → 270 at Svinov, 246 → 247 at Opava,
  242 → 251 at Opava: two or fewer, at irregular minutes.
- One each: 238 → 235 at Klokočůvek (the 15:10, on the 235 card), 260 → 920 at Bruntál, 678 → 920 at Svinov, 250 → 260 at Holasovice,
  249 → 250 at Tábor, 245 → 262 at Branka, 254 → 292 at Chuchelná, 281 → 254 at Bolatice, 292 → 282 at Píšť, 234 → 261 at Březová.
- Across sheets: 692 / 693 → 263 / 264 at Těškovice (Novojičínsko lines) run only in the morning and at noon. The other sheets' "bez
  přestupu" rows into 678 (884629 → 884678 at Bílovec) and into 920 (853874 at Horní Benešov) do not run on the 15th.

## 4. Stop lists (rule of 11 Dec 2026)

Every leg's stops are the road of the trips on its own typed slots (`authoring/slot_paths.py`):
- weight 100 in the model window, 10 in 12:00–19:00, 1 otherwise; a tie keeps the source's list;
- the trips of the row that run another road are named under the list ("Not this variant");
- legs read at a knot, and untimed legs, keep 05's road.

This replaced the source's `stops_via` choices where the slot trips do not run that road:
- 216: out not via OPAVIA, back via OPAVIA;
- 217: via Latarna, not via Otice;
- 238;
- 247: + Jaktař, škola;
- 248: + Milostovice;
- 252: out not via Albertovec;
- 261: back not via Gručovice;
- 262 Skřipov: via Hradecká;
- 264: back via Hlubočec;
- 267: back via Dolní Životice, U Sušárny;
- 285: + Nové Sedlice;
- 678: not via Bravantice, Lidl.

Eight stops then lost their line. Each is served by one or two afternoon trips on another road, and its place has other stops on modelled
lines, so they are listed as roadside stops with one owner check ("roadside", about one bus each to serve them):
- Otice, statek and Otice, Slavkovská;
- Jezdkovice, rozcestí;
- Březová, Gručovice, střed;
- Otice, Rybníčky;
- Pustá Polom, Podvihovský mlýnek;
- Odry, Loučky, škola and Odry, Loučky, u mostu;
- Bravantice, Lidl.

Odry, Klokočůvek is not roadside (about six trips a day each way), so it got 238 Klokočůvek.

Other checks on the stop lists:
- `audit-path.txt`: 6 slots whose trip runs off the listed road (241 ×2, 246, 248, 253, 263). Each is named on its card.
- `audit-branch.txt`: 246, 263 and 281 are flagged as in the source (single or one-way trips whose stops are on other lines).
- `audit-passing.txt`: the same lines as the source. Their off-pattern trips are listed in the card notes.

The longest stop list has 45 entries (252 + 255), well under 256.

The terminus alias (Opava, Jaktař škola in the town JDF = Opava, Jaktař, škola in the regional JDF) joins two spellings of one stop. It
hides no stop.

## 5. Coverage

- Opava: 126 afternoon stops. 124 are on the page's lines; 2 are roadside (Otice).
- Opavsko: 555 afternoon stops. 541 are on the page's lines and 7 on other sheets' lines; 7 are roadside.

## 6. Vehicles

The buses are the source's (20 Oct live map, registers of 22 Oct), on their Simutrans line wherever it still exists
(`authoring/roster_1215.py`). New lines take the bus that ran their own trips on 20 Oct.

Moves:
- 23-1007 from 237 to 236 + 237 Staré Oldřůvky;
- 23-1008 from 236 to 236 + 237 Dvorce;
- 22-0003 and 22-1050 to 252 + 255;
- 24-0006 and 24-1002 to 555 Mírová;
- 23-1009 to 238 Klokočůvek.

Parked: 23-1005 (designed on 236), the loan bus 4K58358 (237 Dvorce) and 22-1046 (designed on 252).

Totals: 130 buses (Opava 34, Opavsko 96), against 133. No new poll, so no bus is new; designed buses stay designed (16).

## 7. Plan coverage (cr-plan structure.json)

Opava: 15 cards. 214 (shift trips) and 228 and 229 (night lines) are left out.

Opavsko: 42 bus cards and 7 trains as in the plan.
- 237 is on the card of 236, and 255 on the card of 252.
- 140 is on the S11 NAD and S12 NAD cards (checked: Opava východ :42, Hlučín :22, Chuchelná :29). Its Kravaře, Nádražní – Kravaře, Kouty
  shuttle is on no card.
- 256, 275 and 283 are left out with reasons.

For the coordinator:
- 261, 678, 920 and 555 are on this page's cards, but `structure.json` gives the lines to Novojičínsko (261, 678), Šumpersko-Jesenicko
  (902920) with Bruntálsko (854920), and Karvinsko (555).
- These cards read only the 902/903/904 licences, so the other licences' trips are on none of them: 884678 has 7 afternoon trips,
  882261 and 854920 have 2 each, and 874555 has 1 trip a day.
- The lines the plan gives this page (260, 263, 270, 285) now read their other licences (853260, 884263, 884270, 884285).

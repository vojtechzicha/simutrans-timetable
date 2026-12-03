# Rakovnicko: method check for the 13 Dec 2026 timetable (3 Dec 2026)

Service day Tue 15 Dec 2026 (PID GTFS of 3 Dec), against the published design of 2 Nov. Group lists from `update-2026-12-13.md`.
Run: `run_oblast.py rakovnicko` (no `--final`), clean. Coverage as on 2 Nov: Kněževes, železniční zastávka and Chbany, Poláky,
točna explained (the existing owner check), Stochov, Slovanka I is another okres (the `--final` pass). The 13 Dec line PDFs on
pid.cz for 304, 404, 573 and 581 agree with the feed (school-day departures).

## Group A

**304** Rakovník – Praha, Zličín – Vypich / Kukulova. 13 Dec retimed the whole afternoon. Rakovník → Prague 13:10, 13:30, 13:50
(to Zličín), 14:10, 14:35, 15:00, 15:30, 16:00, 16:40, 17:35, 18:35 (was 13:00, 13:20 … 15:00 every 20, then 15:30, 16:00, 16:40,
17:30, 18:40); Kukulova → Rakovník 13:20, 14:08, 14:38, 15:08, 16:00, 16:38, 17:08, 18:08 (was 13:18, 14:08, 14:38, 15:23, 15:58,
16:28, 16:53, 17:23, 18:05). The buses still sleep in Rakovník; the level stretch is still 15:30–17:30 (Rakovník 15:30, 16:00,
16:40; Kukulova 16:00, 16:38, 17:08), so the structure stays: every 120, three slots each way at that stretch. Rakovník row
unchanged (15:30, 16:00, 16:40; the 15:30 now runs to Kukulova itself); Kukulova 15:58 / 16:53 / 17:23 → 16:00 / 16:38 / 17:08.
rt 72 / 78. Step 4: both legs pass (Kukulova was EMPTY; window exact 3 / 3). Off: Rakovník 13:10, 13:50, 14:10, 14:35, 15:00,
17:35, 18:35; Kukulova 13:20, 14:08, 18:08; Prague-only trips listed. Passing EACH WAY at Praha, Zličín (8 each way): these are
the same off-pattern trips counted at Zličín (the 2 Nov run flagged them at Stochov, 7 each way): the extra Prague-bound buses
before 15:30 and the returns of the morning/evening rate, one path and one pair of ends, not a branch. 5 buses.

**404** Zličín – Rakovník – Kralovice. 13 Dec: Kralovice → Prague 14:40, 15:40 (was 15:45); Zličín → Kralovice 14:05 (was 14:10),
15:40, 16:40, 17:40; the Zličín 14:40 now ends at Rakovník, Plzeňská (still run on to Kralovice in the game, as the 2 Nov card
did for its 14:40); a new Zličín 13:10 → Rakovník. Kralovice 15:45 → 15:40. Step 4: Kralovice → Zličín now exact (14:40,
15:40); Zličín → Kralovice FEWER as on 2 Nov (outstation, the :10 buses going home), card says so. Off: Zličín 13:10, 14:05 and
the :10s. 4 buses.

Drift check (coordinator follow-up): 304 Rakovník → Kukulova only lost exact hits outside the window (window 15:30, 16:00,
16:40 still exact): left.

## Group B
- 573: text still true (Jesenice, Tlestky is now Drahouš, Tlestky; not named on the card; every minute on the card checked).
- 581: text still true (new stop Rakovník, Valeo 2 on the path; only the 20:30 / 21:12 evening trips moved).

## Group C / D
Untouched. XS75 left the feed (group D): nothing to do.

## Sheet texts
`notes`: the first sentence now names the 3 Dec export and Tue 15 Dec 2026. The 2 Nov live-map sentence about the 304
Rakovník – Zličín trips (13:20, 14:00, 15:30) describes 2 Nov and stays.

## Table (real minutes; every, slots, need)
| Line | Old | New |
|---|---|---|
| 304 | 120; Rakovník 15:30, 16:00, 16:40 / Kukulova 15:58, 16:53, 17:23; 5 | 120; Rakovník 15:30, 16:00, 16:40 / Kukulova 16:00, 16:38, 17:08; 5 |
| 404 | 120; Zličín 14:40, 15:40 / Kralovice 14:40, 15:45; 4 | 60; Zličín :40 / Kralovice :40; 4 |

Totals: 31 Simutrans lines, 48 buses, as on 2 Nov.

## Open questions
None.

## Review reply (review-2026-12-03.md)
All rows applied; run clean.
- 304: plates CHECK verdict added to the note: the extra Rakovník departures before 15:30 are peak extras, their buses come back
  from Kukulova (14:38, 16:00) or run on from Zličín as 404 (15:40 to Kralovice, 16:10 to Rakovník). No value change.
- 404: every 120 → every 60, Zličín :40 and Kralovice :40 (typed 39 / 39, need 4); "(the Step 4 audit's FEWER row)" removed
  from the note. Step 4 Zličín → Kralovice stays FEWER: the outstation :10 buses going home, as on 2 Nov.
- `coverage_exceptions`: the four XS75 stops (Pustověty; Roztoky, nádraží [RA]; Rakovník; Chlum u Rakovníka) deleted.

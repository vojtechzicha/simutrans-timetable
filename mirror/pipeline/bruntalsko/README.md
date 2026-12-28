# Bruntálsko (per-kraj page, Moravskoslezský kraj)

Page: `Bruntálsko.html` in the working folder. The town buses of Krnov and Bruntál, the regional buses of Krnovsko (852), Bruntálsko (853) and Rýmařovsko (854), 891, the coach 152 and the
trains of okres Bruntál, on the timetable of **Tue 15 Dec 2026** (152: Thu 17 Dec). Designed again on 22 Dec 2026 from the draft of 12 Dec: none of these lines is built in the game, so
there is no change list. Checks and per-line table: `method-check-2026-12-22.md` (the 12 Dec file describes the draft only).

## Run

```
python3 -X utf8 scripts/run.py --audits
cd .. && python3 kraj/build.py bruntalsko && (cd kraj && python3 check.py bruntalsko) && python3 -X utf8 bruntalsko/scripts/check_page.py
python3 -X utf8 bruntalsko/authoring/write_method_check.py [--before <copy of this folder to compare with>]
```

New buses only (a new handout, the lines as they are), from `pipeline/`:

```
python3 -X utf8 bruntalsko/scripts/make_spec.py && python3 kraj/build.py bruntalsko
(cd kraj && python3 check.py bruntalsko) && python3 -X utf8 bruntalsko/scripts/check_page.py
```

- `authoring/set_config.py`: the old sheet's config (`../odis-regional-bruntalsko`, read, never written) with the export of 11 Dec, day 2026-12-15, the areas of 891 and 152, 861 read on its regular timetable.
- `scripts/02b_other_days.py`: 152 runs Mon, Thu, Fri and Sun only: read on Thu 17 Dec. 907 and 824 are read on their diversion version, valid as long as the regular one (to 11 Dec 2027).
- `scripts/02c_joined.py`: trips one bus runs straight on, joined into one ("bez přestupu" rows checked in the export; or the next trip of the same line).
- `scripts/02d_other_buses.py`: every other licence of the export at the stops Left out speaks of, so "no bus between 13:00 and 19:00" is true for all operators (890921, 890922, 950901, 950904 of Olomoucký kraj have no card).
- `authoring/set_lines.py`: **the design**: every Simutrans line, its rows, the trip whose road is built, the card texts, the reasons on the page.
- shared `03_read` / `05_schedule` (`--base bruntalsko`), then `scripts/05b_joined.py`: line numbers of the joined rows, buses needed from the real running times.
- `scripts/check_trips.py`: every real trip of 12:00–20:00 against every typed departure (-> `data/derived/check_trips.json`, read by the cards: real departures per row, To check).
- `scripts/vehicles.py`: the buses, from the kraj-wide handout `../registers/MSK/<date>/roster.json` (newest date; page key `bruntalsko`), and their pak objects (`../kraj/data/pak_MSK.json` first). A line that is missing there or has not exactly
  its need stops the build with its name. It is read when the cards are drawn; nothing is copied.
- `scripts/render.py` draws the cards for `kraj/adapters/bruntalsko.py`; `scripts/make_spec.py` writes `kraj/sheets/bruntalsko.json`, trains from `kraj/data/bruntalsko_rail.json` when it exists.

## Decisions (22 Dec 2026)
- **Interval or exact:** 4 trips or more each way (short variants on the road counted) run on an interval, the one with the number of departures nearest the real one; 3 or fewer run every 480 on the real minutes,
  and so do shift and school trips. 861, 877, 819 and 880 run hourly (5–7 real trips each way), 802 and 910 every 80. 874, 907, 817 and 922 are exact. The comparison line by line is in the method check.
- **833** has one or two trips a day to each of four ends (Jindřichov, Vysoká, Osoblaha, Dolní Povelice): four exact lines, four buses (833 + 902, 833 + 831, 833 Vysoká, 833 Hlinka). The through runs 833 → 831 and 902 → 833 are whole.
  833 Vysoká 16:40 back has no real trip: it is the way back of the 15:45.
- **861 and 877 run to KARLA** all day: a trip each way does, no bus more, no trip loses its end.
- **832 10:30 → 833 → 831 12:17** runs through once a day and all its parts are slots of 832, 833 Hlinka and 831: typed apart, named on the cards of 831 and 832.
- **One line for a bus that goes out as one line and back as another:** 814 + 815, 816 + 815, 851 + 852 (four rows, with the round station – station), 865 + 866 Dětřichovice (four rows).
- **Not typed:** the short trips 885 Ovčárna – Hvězda (891 runs at the same minute), 851 from nový hřbitov 12:08 (its bus is on another round; Zeyerova has no line), 891 to Malá Morávka, pila at 16:30 (one bus runs the 17:30 and comes back as the 8:32; the way back takes 43 min).
- **Thinner stops** (`thin_stops` in set_lines) are named under To check; `check_page.py` fails when the ONE WAY list of `check_trips.py` has a stop that is not in it.
- **913** keeps its real Krnov 5:55 (two buses); **876** has a line for the 12:44 from Ryžoviště; **914** is the one return a day Bruntál – Olomouc (6:35, 11:50). It leaves before 12:00 but stays: its 11:50 passes nine stops from Horní Loděnice, Nové Dvorce (12:37)
  to Valšov, u Malovaných (13:01), which would have fewer buses 12:00–20:00 than in reality without it (Nové Dvorce 2 of 4), and it is the only bus from Horní Loděnice to Dětřichov, Lomnice and Bruntál.
- **Stop lists** follow the row's own trip; 811 comes back by Dubnice, pohostinství and 832 by Rudoltice, Víno (their only buses); only the 14:25 of 833 stops at Město Albrechtice, rozcestí Dakon.
- **Left out:** 803 (no trip 12:00–20:00), 806 and 151 (no timetable). 260 and 920 are on the Opavsko page.

## Version 5, 28 Dec 2026 (thin places; change list on the page, `changed` in `set_lines.py`)
- 910 back through Moravskoslezský Kočov (the whole road of the real 11:55, 63 minutes, so it leaves Moravský Beroun five minutes earlier); 907 out by Železná, rozcestí; 922 has a fourth round (11:15 / 11:53). No line needs another bus.
- To check on the page, not typed: 832 by Slezské Rudoltice, Koberno and a fourth row on 817.
- The page is not in the register of built lines, so its changed cards have a change list although none of the lines had times in the save of 22 Dec.

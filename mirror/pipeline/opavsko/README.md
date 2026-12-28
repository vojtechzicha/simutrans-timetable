# Opavsko · Hlučínsko and Opava, per-kraj pages (timetable of Tue 15 Dec 2026, designed 22 Dec 2026)

Two pages come from here: **Opava** (`kraj/sheets/opava.json` → `Opava.html`: trolleybuses 201–204 and the MDPO town buses) and **Opavsko · Hlučínsko**
(`kraj/sheets/opavsko.json` → `Opavsko - Hlucinsko.html`: the Z-Group and Transdev regional lines of okres Opava and its trains). `../opava` is the twin base (config and data).
They replace the ODIS Opavsko · Vítkovsko · Hlučínsko sheet (`../odis-regional-opavsko`, v11), which is only read and still rebuilds as it was.

## Run

    python3 -X utf8 scripts/run.py [--audits] [--page]
    python3 -X utf8 scripts/run.py --vehicles        only new vehicles: after `python3 -I registers/MSK/roster.py <date>` (from pipeline/)

1. `authoring/new_state.py --bare` writes both configs with the licences to read; `scripts/02_timetable.py <base>` (run with -I) reads the JDF exports of 11 Dec 2026.
2. `authoring/new_state.py` takes every Simutrans line from `authoring/lines_1222.py` and gives each row the stops and running time of a real trip (`roads.json`).
3. The shared odis-regional-hko `03_read.py` and `05_schedule.py` run with `--base opava` / `--base opavsko`.
4. `authoring/finish_1222.py` counts the buses from the typed rows and matches every real trip of 12:00–20:00 with the typed departures (`data/derived/typed.json`, `audit-typed.txt`).
5. `--audits`: the four audits of `../audit` and `simplify_check.py` against the draft of 12 Dec (`data/before_1222/`).
6. `--page`: `authoring/vehicles.py` (the kraj-wide handout `../registers/MSK/<newest date>/roster.json`, keys `opavsko` and `opava`, and the pak objects), `authoring/spec_1222.py` (both sheet specs), `kraj/build.py opava opavsko`, `kraj/check.py`, `authoring/check_1222.py`.
   The cards are drawn by `kraj/adapters/opavsko.py`; texts outside the cards are in `authoring/texts_1222.py`. Trains come from `kraj/data/opavsko_rail.json` (the trains track) when it exists.

## Decisions (22 Dec 2026, details in `method-check-2026-12-22.md`)

- Simplified cards: the plainest interval with at least the real number of departures from 4 trips each way, exact times every 480 for 3 or fewer and for school and shift trips.
- Through trips (JDF "bez přestupu") are one line where the link is regular or carries something no other line does; 075 → 281, 254 → 292, 292 → 282, 678 → 920 and 692 → 263 are only named on the cards. Switching trips only in 247 + 233, 247 + 267, 248 + 249 Stěbořice and 249 + 260 školní. 236 and 237 are apart but for the Dvorce trip.
- 075, 290, 292 and 292S are built in the game with times: only what the timetable makes wrong changes (`GAME` in `texts_1222.py`): one departure of 290 and both departures at Muglinovská of 292 and 292S.
- 555 is on Karvinsko. 261, 678 and 920 have all their licences. 140 (S11 / S12 replacement buses) is among the trains.
- Works at Březová until 28 Feb 2027 are modelled as they run (234, 242, 261); recheck then.
- Vehicles come from the kraj-wide handout; a changed line needs `registers/MSK/roster.py` run again before `--page`, or the build stops with its name. 075, 290, 292 and 292 Strahovice are pinned there by name to the game's buses.
  204 leaves the wire twice, so it needs battery trolleybuses (314–323); the build says when the handout gives it another.

`method-check-2026-12-15.md` has what the 13 Dec timetable changed since October. Its line designs are superseded.
Evidence tools: `authoring/through_1215.py` (Navaznosti rows), `chains_2010.py` (plates of 20 Oct), `tripdiff_1215.py`, `days_1215.py`.

## Version 5, 28 Dec 2026 (thin places; change list on the page, `CHANGED` in `texts_1222.py`)
- 920 stops at Rýmařov, Jamartice, hřbitov; 246 back at Mladecko, točna; 281 back by Strahovice; 241 Lipina has a second round (15:59, back 16:34); 247 + 233 comes from Opava at 11:55 (four timed rows, one bus). No line needs another bus.
- `R(..., add=[(after, stop, minutes on, minutes longer)])` puts a stop between two of the named trip's.
- The save's old lines 700923 and 800923 Opava – Olomouc have no times: named under In the game.

### JR2027: Liberecko · Frýdlantsko trains (jr27_liberecko.py, 28 Dec 2026)

**Shared part of the four Liberecký pages:** `jr27_liberecky.py`, a copy of `jr27_vysocina.py` (names, made-up legs, change lists, `check_kraj`). New in it: `tuesday()` (trains of Monday to Thursday), `part()`, `joined()`, `there_and_back()` (a Stations sentence made from the legs), a coupling key with the next stop, the save of 28 Dec 2026.
Build from `pipeline/`: `RAIL_YEAR=2027 RAIL_PART=<absolute path>/kraj/data/<page>_rail.json python3 -B local-rail/jr27_<page>.py`. Checks: `python3 local-rail/jr27_liberecky.py --inventory` (every workday train decided once: 575 trains), `python3 -X utf8 registers/LBK/try_changes.py --steps` (the change lists on a copy of the save).

| Card | Every | Minutes | Trains | Vehicles | State |
|---|---|---|---|---|---|
| L7 Liberec – Seifhennersdorf, with Liberec – Hrádek nad Nisou | 60 | Liberec :29 and :03, Seifhennersdorf :30, Hrádek :31 | 4 | trilex 642 | no track |
| L6 Liberec – Černousy | 60 | :34, :33 | 2 | 840 | no track |
| L62 Liberec – Bílý Potok, rides behind L6 to Raspenava | 60 | :34 / :00, :40 / :59 | 2 | 840 | no track |
| L61 Liberec – Nové Město pod Smrkem | 60 | :00, :02 | 2 | 840 | no track |

- **L62 is the second car of L6.** vagonweb 2026: Os 6320 (15:34) and 6345 are two 840 between Liberec and Raspenava, one from / to Bílý Potok (Os 16321, 16324). 2027: Správa železnic's commentary on the timetable (section 037, 038) lists the turn L6 / L62 at Raspenava, 3.5 min, and the 841 instead of the 840; ČD's news names the 841.3 "with automatic coupler" for the Frýdlant lines. Both lines every 60, so every L6 has its partner. The plain form (L62 alone, 1 train) is under To check.
- **L61 turns in 3 min at Liberec:** the same commentary has it among the turns that may be too short. **L7:** it lists Seifhennersdorf (2 min) and Hrádek (4 min), and no turn of 1 min at Liberec (in :28, out :29), though it lists every turn under 7 min. So the L7 trains take turns with the Hrádek trains at Liberec: 4 trains, stands of 35 min.
- **RE2** (Liberec 10:29 and 18:29 – Zittau – Dresden) is in the minutes of L7: left out, named.
- Stops: L7 stops at Machnín on every run from Liberec at :29 (really 12:29, 14:29, 18:29), and from Hrádek nad Nisou at :31 at both Chotyně and Bílý Kostel nad Nisou (the real 12:30 stops at both, the 13:31 and 14:31 pass Chotyně, the 15:31, 16:31 and 17:31 pass Bílý Kostel).
- **Vehicles:** L6, L61 and L62 get the new 841.3 in the colours of the Liberecký kraj (seen on L6 on 22 Dec 2026; L61 ran 814 on workdays in 2026). The coordinator orders the object (`VZ-CeskeDrahy-841_3-libereckykraj`); until then the cards say 840 (`VZ-CeskeDrahy-840-libereckykraj`, the same body).
- **Turns are choices** where no source names the next train: L7 at Liberec, L61 at Liberec (the commentary only lists turns that would be under 5 or 7 min). Under To check.
- **Raspenava:** the car for Bílý Potok turns round. Os 16301 Frýdlant – Bílý Potok stands there 1 min and goes on, so Bílý Potok lies on the side away from Frýdlant, where Liberec is.

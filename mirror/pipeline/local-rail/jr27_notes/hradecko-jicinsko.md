### JR2027: Hradecko · Jičínsko trains (jr27_hradecko-jicinsko.py, 22 Dec 2026)

Shared module `jr27_hkk.py` (copied from `jr27_olk.py`; reads the save straight from `data/raw/save/2026-12-22/full_export.json`, because the `rail_*.tsv` beside it hold only the Moravskoslezský
lines; its reader gives the same 16,716 field values as the Olomoucký extract). `python3 jr27_hkk.py --inventory` lists every train of the kraj with its decision: 717 workday trains, 514 on cards, 84 on
other pages, 119 left out. Numbers: V = IREDO line, in brackets the timetable table of 2027 (list on dopravakhk.cz: 020 R10 V10 V41; 021 V2 V20 V21 V23; 023; 026 V20 V22 V24 V25; 027 V3 V30 V31 V33;
028 V51; 030 R14 L3; 031; 032 R10 V3 V4 V40; 040 V41 V42 V51 L3; 041 V5 V50; 043 D66; 044 V42 V43; 046 V51 L5; 047 V34). Built cards keep their old names. Vehicles and unit rounds:
`registers/HKK/2026-12-22/vagonweb.md`; works: `works_2027.md` there. Whole report: `registers/HKK/2026-12-22/reports/design-trains.md`.

| Card | Every | Trains | Real trains | In the save of 22 Dec |
|---|---|---|---|---|
| 020 (l020) | 60 | 2 | 5220 / 5225 | Os020/1 (602): nothing to type |
| 031 Jaroměř (l031j) | 120 | 1 | 2830 / 2835 | Sp031 (2266): nothing to type |
| 031 Os (l031h) | 120 | 1 | 6272 / 6277 | Os031/3 (2267): nothing to type |
| V50 Turnov (l041t) | 120 | 3 | 5516 / 5519 | empty Os041/1 (607) |
| V50 Turnov extra (l041x) | 240 | 2 | 5514 / 5517 | empty Os041/2 (668) |
| V50 Jičín (l041j) | 240 | 1 | 5518 / 5521 | – |
| V41 (l040) | 120 | 4 (built part 2) | 1811 / 1818 | Sp040 (290) to Chlumec: nothing to type |
| V51 (l028) | 120 | 1 | 15657 / 15662 | Os028 (1649): Městec Králové 5 → 4 |
| V51 Lomnice (l028l) | 120 | 2 | 5715 / 5718 | – |
| L5 (l046; was 064 Lomnice, l064l) | 120 | 1 | 5761 / 5764 | – |

- **Built lines keep their "Leave up to"** (22 Dec): the trains in the save run on time (0 – 6 min late), and since the engine build of 17 Dec a train never takes a slot older than the one it left in. So those cards say "as in your game" and "Nothing to type" (`ASIS` in `jr27_hkk.py`); new lines have 30, the full lines 30 on the entries that come on top (`MORE`).
- **Smidary and Skřivany:** V41 and V51 stop at one or the other in turn. The draft's sample trains left Smidary without any train towards Stará Paka. The cards stop at both (`with_stops`: the stop is added at the minute the train passes, no timed value moves).
- **V41 at Kolín:** the owner built the wait on odstavné koleje **sever** (Hold, offset 95), not střed (98) as the old card said. Kept (`keep`), named on the card.
- **V41 and V40 are not one unit** (vagonweb: 847 and 814), although V41 comes into Trutnov 2 min before V40 leaves in every round. Same for V51 Lomnice (847) and L5 (814).
- **V50 in the even hours** is two lines every 240: one ends at Jičín, the other goes on to Turnov (real 14:02 out, 15:28 back). That gives Jičín – Turnov its fifth afternoon train each way for 1 train more, not 2 as first written (review, 22 Dec). They cross at Libuň. V50 Turnov meets the extra at Jičín on every second way to Turnov: timed there (81).
- **Turnov:** the V50 trains turn round at the Sychrov end of the station (vagonweb); the card tells the owner about a waypoint. S35 leaves 1 min before V50 Turnov extra, as in reality; they part at that end.
- **Luková and Zachrašťany** have trains only before 8:00 and after 21:00: named, no stop typed.
- **V20** (020 Hradec Králové – Týniště) are the electric units on their way between V10 and V22 (vagonweb 5623). V23 stops at all its stations, so they stay untyped.
- The built part of V51 Lomnice (Městec Králové – Chlumec) is gone: it would only double V51.
- **Tracks:** Ostroměř 4, Stará Paka 4 (5 with L3), Chlumec 6 with V51 Lomnice (5 today, all taken at :27), Jičín 4 (is there).

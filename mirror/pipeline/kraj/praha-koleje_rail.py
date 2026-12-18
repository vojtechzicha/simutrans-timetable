"""JR2027 part for "Praha: trams, trolleybuses, metro, ferries": S34 Praha Masarykovo nádraží – Praha-Čakovice (CIS 1034), the one train the
per-kraj plan gives this page (structure.json key 1034, 30 trains a day). No sheet had a card for it; the save has it as Os071 [S34] (line 76,
2 trains, KŽC 813.2 + 913.2), built by hand.

    cd pipeline && RAIL_YEAR=2027 RAIL_PART=kraj/data/praha-koleje_rail.json python3 -I -B kraj/praha-koleje_rail.py

(Pattern: local-rail/jr27_svitavsko.py, jr27_s61.py; shared builder local-rail/build_012_014_235.py. Not part of build_trains.py.)

JR2027, Mon–Fri 11–15 Jan 2027. Every hour all day: from Masarykovo nádraží :11 (in the morning peak :30), from Praha-Čakovice :16 (morning :19).
Two units shuttle and cross on the way; at Praha-Čakovice a unit stands 42 min (in :34, out :16), at Masarykovo nádraží 27 min (in :44, out :11).
No other train runs through: the S34 units only shuttle (jr27_list.py --station Praha-Čakovice, 13:00–19:00).
The save (2 Dec 2026): Masarykovo every 60 offset 11 (Terminal), Praha-Čakovice every 60 offset 20 (Terminal, Leave up to 15). JR2027 leaves
Čakovice at :16, so Offset 20 → 16. Leave up to 15 at Čakovice stays as in the save; both entries are Terminal stops. (Whether engine rule B of
17 Dec 2026 would hold a train arriving :34 for the next :16 without it was not tried in the game, so the card makes no claim about it.)"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'local-rail'))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({'Praha Masaryk. n.': 'Praha Masarykovo nádraží'})
A = 'Praha Masarykovo nádraží – Praha-Čakovice'
LINES = [
    {
        'id': 's34', 'name': 'S34', 'area': A, 'svc': '1034', 'every': 60,
        'rep_out': '7780', 'rep_in': '7783', 'turns': [10, 10],
        'wait_points': {},
        'notes': [
            'Every hour from Praha Masarykovo nádraží at :11 and from Praha-Čakovice at :16, via Praha-Vysočany, Rajská zahrada, Satalice and Kbely.',
            'Turns: 42 min at Praha-Čakovice (in :34, out :16), 27 min at Masarykovo nádraží (in :44, out :11). The two trains cross on the way.',
            'Leave up to: 15 min at Praha-Čakovice, as in your save; automatic at Masarykovo nádraží. Both entries are Terminal stops.',
            'In the game: your line Os071 [S34], 2 trains. To type: Praha-Čakovice Offset 20 → 16. Masarykovo nádraží (Offset 11) stays.',
            'Vehicles: KŽC 813.2 + 913.2, as in your save.',
        ],
    },
]
LISTED = set()
NOT_MODELLED = [
    '<b>S34 in the morning peak:</b> from Masarykovo nádraží 6:30, 7:30, 8:30 and from Praha-Čakovice 5:19 – 8:19 at :19, the morning minutes; the afternoon pattern runs all day in the game.',
]
SHARED = {A: ['S34 shares Praha-Vysočany – Praha-Čakovice with S3, R21 and R43 (Praha hl. n. – Mladá Boleslav / Tanvald / Mělník).']}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, inv_svcs={'1034'}, shared=SHARED, not_modelled=NOT_MODELLED)

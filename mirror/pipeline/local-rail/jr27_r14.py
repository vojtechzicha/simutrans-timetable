"""JR2027 part: R14 Pardubice – Hradec Králové – Jaroměř – Liberec (Arriva), 15 Dec 2026, built like jr27_trutnovsko.py.

One card, with a built part Pardubice centrum – Jaroměř (the Hradec Králové – Jaroměř track of 15 Dec 2026). Its home in the plan is Liberecko, not
designed yet; until then it is shown on Trutnovsko. R14 Liberec – Ústí nad Labem (the same number 14, other trains) is not part of it.
JR2027, Mon–Fri 11–15 Jan 2027. Save: R14A (604), Pardubice hl. n. – Hradec Králové, no timetable, no trains.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({'Hradec Král. hl. n.': 'Hradec Králové hl. n.', 'Pardubice-Rosice n.L.': 'Pardubice-Rosice nad Labem', 'Rychnov u Jabl.n.N.': 'Rychnov u Jablonce nad Nisou'})
PC, HK, JA, LB = 'Pardubice centrum', 'Hradec Králové hl. n.', 'Jaroměř', 'Liberec'
A = 'Pardubice – Hradec Králové – Liberec'
V = 'Vehicles: 2× Arriva 845 (the 2026 train).'
OUT, IN = f'1070 {PC} – {JA}', f'1071 {JA} – {PC}'
LINES = [
    {
        'id': 'r14', 'name': 'R14', 'area': A, 'svc': '14', 'inv_svcs': {'14'}, 'every': 120, 'cat': 'R', 'min_turn': 5,
        'rep_out': '1070', 'rep_in': '1071',
        'wait_points': {},
        'notes': ['Arriva. Every 2 h from Pardubice centrum at L:03 and from Liberec at S:05.',
                  'Turns: 12 min at Liberec, 8 min at Pardubice centrum.',
                  V, 'Leave up to: 30 min.'],
    },
    {
        'id': 'r14-built', 'name': 'R14 (built part)', 'area': A, 'svc': 'none', 'every': 120, 'cat': 'R', 'min_turn': 5,
        'legs': [{'cut': ('1070', PC, JA)}, {'cut': ('1071', JA, PC)}], 'cut_at': [JA],
        'temporary': 'built part', 'same_vehicles_as': 'R14', 'inv_svcs': {'built part: the full line has the inventory'},
        'wait_points': {(OUT, HK): 'important station', (IN, HK): 'important station'},
        'notes': ['In the save it is R14A (Pardubice hl. n. – Hradec Králové, no timetable, no trains). Take out the first Pardubice hl. n. entry and the waypoint: the yard they lead to has no track to the station. Put Pardubice centrum first; the other two Pardubice hl. n. entries (track 6 out, track 8 back) stay without a timetable. After Hradec Králové add Jaroměř and a second Hradec Králové entry. Minimum load 0 everywhere.',
                  'It waits 39 min at Jaroměř, where the Full line goes on to Liberec.',
                  V, 'Leave up to: 30 min.'],
    },
]
LISTED = set()
NOT_MODELLED = []
SHARED = {A: ['Pardubice – Hradec Králové – Jaroměř: R14 and the 031 trains.']}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, shared=SHARED, not_modelled=NOT_MODELLED)

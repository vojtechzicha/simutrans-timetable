"""R14 Pardubice – Hradec Králové – Jaroměř – Liberec (Arriva), 22 Dec 2026: one card with a built part Pardubice centrum – Jaroměř. Its home in the plan is the Liberecký
kraj, which has no page yet; until then it stands on Trutnovsko, as its own part kraj/data/r14_rail.json. R14 Liberec – Ústí nad Labem (the same number, other trains) is not
part of it. Shared part: jr27_hkk.py. Notes: jr27_notes/r14.md."""
import jr27_hkk as k
from jr27_hkk import ASIS, MORE

PC, HK, JA, LB, ZB = 'Pardubice centrum', 'Hradec Králové hl. n.', 'Jaroměř', 'Liberec', 'Železný Brod'
A = 'Pardubice – Hradec Králové – Liberec'
OUT, IN = f'1070 {PC} – {JA}', f'1071 {JA} – {PC}'
CARS = '2× Arriva 845: 845 + 945 + 845 + 945'
LINES = [
    {
        'id': 'r14', 'name': 'R14', 'area': A, 'svc': '14', 'inv_svcs': {'14'}, 'every': 120, 'cat': 'R', 'min_turn': 5, 'terminal': [PC, LB],
        'rep_out': '1070', 'rep_in': '1071',
        'wait_points': {('out', HK): 'crossing with 031 Jaroměř', ('in', HK): 'crossing with 031 Jaroměř', ('out', JA): 'crossing with R10 to Praha', ('out', ZB): 'crossing with the train to Pardubice', ('in', ZB): 'crossing with the train to Liberec'},
        'notes': ['Arriva. Every 2 h from Pardubice centrum at L:03 and from Liberec at S:05.',
                  'Turns: 12 min at Liberec, 8 min at Pardubice centrum.',
                  'To build: Jaroměř – Dvůr Králové nad Labem – Stará Paka – Semily – Turnov – Liberec, with two tracks at Dvůr Králové nad Labem and Železný Brod, where the two directions meet; at Stará Paka it needs a track beside V41, V51 Lomnice and L5 (Hradecko · Jičínsko).',
                  'When the track goes on beyond Jaroměř: type the table of the full line; Jaroměř becomes an ordinary stop (Regular) with a time each way (L:43 and S:19).',
                  f'Vehicles: {CARS} (the 2026 train; the 2027 one is not published yet).', MORE],
        'works': 'Works in 2027: Stará Paka – Semily is closed 2 September – 1 October, with buses. The card has the regular timetable.',
    },
    {
        'id': 'r14-built', 'name': 'R14 (built part)', 'area': A, 'svc': 'none', 'every': 120, 'cat': 'R', 'min_turn': 5, 'terminal': [PC, JA],
        'legs': [{'cut': ('1070', PC, JA)}, {'cut': ('1071', JA, PC)}], 'cut_at': [JA],
        'temporary': 'built part', 'same_vehicles_as': 'R14', 'inv_svcs': {'built part: the full line has the inventory'},
        'wait_points': {(OUT, HK): 'important station', (IN, HK): 'important station'},
        'notes': ['It waits 39 min at Jaroměř, where the full line goes on to Liberec.',
                  f'Vehicles: {CARS}, as in your game.', ASIS],
        'game': {'line': 2270},
    },
]
LEFT_OUT = {}
NOT_MODELLED = []
SHARED = {A: ['Pardubice – Hradec Králové – Jaroměř: R14 and the 031 trains.']}
INV = {'14'}
GONE = {}
DELETE = {}

if __name__ == '__main__':
    import jr27_r14 as me
    k.main(me, 'r14')

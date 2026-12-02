"""JR2027 part: R18 "Slovácký expres" Praha – Staré Město u Uherského Hradiště – Luhačovice, two coupled lines.
On the Trains long distance sheet (build_trains.py long).

From build_r18.py (9 Oct 2026): R18 (RAILL 193 + the Staré Město coach, primary) and R18 Luhačovice (ČD 750.7 + the
through coaches, couples behind R18 Praha – Staré Město). JR2027 keeps the trains (R 891 / R 884) and the structure;
minutes move by 1 – 4 (jr_diff.py). The Praha Jih depot location is named "Vl.01435 PHAjih odj." in JR2027.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

OUT = os.path.join(base.ROOT, 'archive', 'R18 Slovácký expres.html')  # archived 10 Oct 2026
SM = 'Staré Město u Uherského Hradiště'
DEPOT = 'Praha odstavné nádraží'  # Praha Jih, as for R9 / R19 on the MD-CR sheet
OUT_A = f'891 Praha-Vršovice – {SM}'  # R18's legs: the Praha – Staré Město parts of R 891 and R 884
IN_A = f'884 {SM} – Praha-Vršovice'
DEP_OUT = {'raw': ('891', 'Vl.01435 PHAjih odj.', 'Praha-Vršovice'), 'route': ['DEPOT', 'Praha-Vršovice'], 'name': DEPOT}
DEP_IN = {'raw': ('884', 'Praha-Vršovice', 'Vl.01435 PHAjih odj.'), 'route': ['Praha-Vršovice', 'DEPOT'], 'name': DEPOT}
DEP_OUT_NUM = f'empty 891 {DEPOT} – Praha-Vršovice'


def important(out_leg, in_leg):
    return {(out_leg, 'Pardubice hl. n.'): 'important station', (out_leg, 'Olomouc hl. n.'): 'important station',
            (in_leg, 'Olomouc hl. n.'): 'important station', (in_leg, 'Pardubice hl. n.'): 'important station',
            (in_leg, 'Praha hl. n.'): 'important station'}


LINES = [
    {
        'id': 'r18', 'name': 'R18', 'area': 'R18 Slovácký expres', 'svc': '18', 'every': 120, 'step': 60,
        'cat': 'R', 'min_turn': 5,
        'legs': [DEP_OUT, {'cut': ('891', 'Praha-Vršovice', SM)}, {'cut': ('884', SM, 'Praha-Vršovice')}, DEP_IN],
        'turns': [5, 60, 5, 5],  # Staré Město: the real 1 h 18 min (in S:18, out L:36), where R18 Luhačovice comes back
        'terminal': [SM],
        'extra_real': {OUT_A: ['887', '889', '893', '883'], IN_A: ['888', '886', '884', '882', '890']},
        'wait_points': important(OUT_A, IN_A),
        'notes': [
            'Every 2 h: Praha-Vršovice S:48 (Praha hl. n. S:58), Staré Město u Uherského Hradiště in S:18; back from Staré Město L:36, Praha hl. n. L:09, Vršovice L:13. This is the Praha – Staré Město part of the real Praha – Luhačovice R18.',
            'The RAILL 193 (Vectron) with the Staré Město coach (a Bmz). Primary train: R18 Luhačovice couples behind it.',
            'Staré Město is stop type terminal: the pair parts there going out, and this train waits 1 h 18 min (in S:18, out L:36) for the next R18 Luhačovice coming back.',
            'Praha end on the real empty runs to and from the depot Praha Jih (Praha odstavné nádraží): depot S:33, Vršovice in :38, out S:48; back in Vršovice :13, out L:18 to the depot.',
            'Timed: the termini, Praha hl. n. both ways, Pardubice hl. n. and Olomouc hl. n. both ways.',
        ],
    },
    {
        'id': 'r18l', 'name': 'R18 Luhačovice', 'area': 'R18 Slovácký expres', 'svc': '18', 'every': 120, 'step': 60,
        'cat': 'R', 'min_turn': 5, 'couple_with': 'R18',
        'legs': [DEP_OUT, '891', '884', DEP_IN],
        'turns': [5, 60, 5, 5],  # Luhačovice: the real 1 h 11 min (in L:20, out S:31), so it is back at Staré Město L:36
        'couple': {(DEP_OUT_NUM, DEPOT): ('R18', 10), ('884', SM): ('R18', 10)},
        'extra_real': {'891': ['887', '889', '893', '883'], '884': ['888', '886', '882', '890']},
        'wait_points': important('891', '884'),
        'notes': [
            'The five through coaches with the ČD 750.7 diesel. Praha – Staré Město it runs coupled behind R18; Staré Město – Luhačovice alone.',
            'Couple with R18, wait up to 10 min: on its Praha odstavné nádraží entry and its Staré Město entry towards Praha. Only this line carries the setting.',
            'Staré Město: in S:18, out S:33 to Luhačovice (the real 15-min engine change). Back: in L:20, couples with the waiting R18, out L:36.',
            'Luhačovice: in L:20, out S:29. Going back it waits 9 min at Uherský Brod (:47 – :56), where it crosses the train to Luhačovice.',
            'Not like reality: the 750.7 rides to Praha and back, idle behind the 193 under the wire (Simutrans cannot move coaches between trains).',
        ],
    },
]

LISTED = {
    # the other R18 trains: Zlínský expres to / from Zlín střed (leaves the line at Otrokovice), Veselí nad Moravou,
    # the early start at Staré Město and at Praha hl. n.
    ('Praha-Vršovice', 'Otrokovice'), ('Otrokovice', 'Praha-Vršovice'),
    (SM, 'Praha-Vršovice'), ('Praha-Vršovice', SM),
    ('Praha hl. n.', 'Luhačovice'), ('Praha hl. n.', SM),
    ('Praha-Vršovice', 'Uherské Hradiště'), ('Uherské Hradiště', 'Praha-Vršovice'),
    # the R18 trains that do not start or end in Praha: Přerovský zubr Přerov – Praha, Olomouc – Luhačovice,
    # Olomouc – Otrokovice, Luhačovice – Staré Město
    ('Přerov', 'Olomouc hl. n.'), ('Olomouc hl. n.', 'Přerov'), ('Česká Třebová', 'Praha hl. n.'),
    ('Praha hl. n.', 'Česká Třebová'), ('Olomouc hl. n.', SM), (SM, 'Olomouc hl. n.'),
    ('Olomouc hl. n.', 'Luhačovice'), ('Luhačovice', 'Olomouc hl. n.'), ('Olomouc hl. n.', 'Otrokovice'),
    ('Luhačovice', SM),
}
NOT_MODELLED = [
    '<b>R18 to and from Zlín:</b> R 894 Zlín střed 5:29 – Praha-Vršovice and R 897 Praha-Vršovice 18:48 – Zlín střed. One train each way.',
    '<b>R18 to and from Veselí nad Moravou:</b> R 892 Veselí nad Moravou 7:00 – Praha-Vršovice and R 895 Praha-Vršovice 16:44 – Veselí nad Moravou. In the game the 16:48 slot runs to Luhačovice.',
    '<b>Early and late R18:</b> R 896 Staré Město 4:19 – Praha-Vršovice, R 883 Praha-Vršovice 4:47 and R 885 Praha hl. n. 6:58 – Luhačovice, R 899 Praha hl. n. 21:32 – Přerov, R 898 Přerov 3:52 – Praha hl. n.; R 881 / 880 Olomouc – Luhačovice, R 2020 Olomouc – Otrokovice, R 858 Luhačovice – Staré Město. One train each.',
    '<b>R18 minutes at :44:</b> R 887, 889 and 893 leave Praha-Vršovice at :44 instead of :48 and reach Staré Město 3 min later or earlier; the line runs every slot on the R 891 minutes.',
]
SHARED = {
    'R18 Slovácký expres': [
        'One real train Praha – Luhačovice: a RAILL 193 to Staré Město u Uherského Hradiště, a ČD 750.7 from there; five coaches run through, one Bmz only to Staré Město. In the game two coupled lines: R18 (193 + Bmz) and R18 Luhačovice (750.7 + five coaches).',
        'Going out the pair leaves the depot S:33 and Praha-Vršovice S:48 and parts at Staré Město (in S:18). R18 Luhačovice goes on at S:33; coming back it couples at Staré Město with the R18 waiting there and the pair leaves at L:36.',
    ],
}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, inv_svcs={'18'}, shared=SHARED, not_modelled=NOT_MODELLED)

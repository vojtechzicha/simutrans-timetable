"""Train cards of Jablonecko (28 Dec 2026): L1, L1 Dolní Polubný, L12, L31 + L18 (rides with L1 Liberec – Tanvald), R21 with its built part Praha – Turnov. L3 stands on Semilsko, R14 Pardubice – Liberec on
Trutnovsko. Shared part: jr27_liberecky.py. Notes: jr27_notes/jablonecko.md."""
import jr27_liberecky as k
from jr27_liberecky import ASIS, AUTO, LEAVE, MORE, V840

LB, VE, JN, SM, TA, DP, KZ, HA, SZ, JD = ('Liberec', 'Vesec u Liberce', 'Jablonec nad Nisou', 'Smržovka', 'Tanvald', 'Dolní Polubný', 'Kořenov zastávka', 'Harrachov', 'Szklarska Poręba Górna', 'Josefův Důl')
ZB, PL, PH, MB, TU = 'Železný Brod', 'Plavy', 'Praha hl. n.', 'Mladá Boleslav hl. n.', 'Turnov'
A_036, A_035, A_070 = 'Liberec – Jablonec nad Nisou – Tanvald – Harrachov', 'Železný Brod – Tanvald – Plavy', 'Praha – Mladá Boleslav – Turnov – Tanvald'
L1D = 'L1 Dolní Polubný'
O, I = 'crossing with the train to Liberec', 'crossing with the train from Liberec'


def make(by, wd):
    """Kořenov zastávka: three trains a day from Liberec and one back stop there, and nothing else does: L1 calls there on request."""
    for n in ('2668', '2669'):
        by[n + '+'] = k.with_stops(by[n], KZ)


k.MAKE.append(make)

LINES = [
    {
        'id': 'l1', 'name': 'L1', 'area': A_036, 'svc': '5001', 'every': 60, 'cat': 'Os', 'terminal': [LB, SZ], 'min_turn': 5, 'couple_with': 'L1',
        'rep_out': '2668+', 'rep_in': '2669+',
        'real_nums': [(LB, SZ, '2602 2606 2650 2652 2654 2656 2658 2660 2662 2664 2666 2668 2670 2628 2672 2634 2636 2638 2640'),
                      (SZ, LB, '2603 2607 2611 2615 2619 2651 2653 2657 2659 2661 2663 2665 2667 2669 2671 2673 2633 2675 2635')],
        'wait_points': {('out', JN): O, ('out', SM): O, ('out', TA): 'the second car (L31 + L18) parts here', ('in', HA): I, ('in', TA): 'the second car (L31 + L18) joins here', ('in', SM): I, ('in', JN): I, ('in', VE): I},
        'notes': [f'Every hour from Liberec at :35 and from Szklarska Poręba Górna at :30. {L1D} runs in the other half hours, so Liberec – Jablonec nad Nisou – Tanvald has a train every half hour.',
                  'Between Liberec and Tanvald it takes a second car, L31 + L18, which goes on to Železný Brod or Plavy. This line leads, the other rides behind it. “Couple with” is on L31 + L18 only; here there is nothing to set.',
                  'In reality the 17:35 from Liberec ends at Harrachov, the 19:35 at Tanvald, and the 19:57 from Harrachov starts there.',
                  'It stops at Kořenov zastávka on every run; the real trains do so only at 9:35, 13:35 and 17:35 from Liberec and at 12:30 from Szklarska Poręba, and nothing else stops there.',
                  'Turns: 8 min at Szklarska Poręba Górna, 17 min at Liberec: 4 trains.',
                  'To build: Liberec – Jablonec nad Nisou – Tanvald – Harrachov – Polana Jakuszycka – Szklarska Poręba Górna (Poland). Single track; the trains cross at Vesec u Liberce, Jablonec nad Nisou, Smržovka, Tanvald and Harrachov: two tracks there, three at Smržovka with L12, four at Tanvald with R21 and the cars that part and join.',
                  V840, AUTO],
        'game': {'new': 'only a piece of the station Liberec (ten tracks) stands there, without track to it.'},
    },
    {
        'id': 'l1d', 'name': L1D, 'area': A_036, 'svc': '5001', 'every': 60, 'cat': 'Os', 'terminal': [LB, DP],
        'rep_out': '2622', 'rep_in': '2631',
        'real_nums': [(LB, DP, '2604 2608 2610 2612 2618 2620 2622 2624 2626 2630'), (DP, LB, '2601 2605 2609 2613 2617 2623 2625 2627 2629 2631')],
        'wait_points': {('out', JN): O, ('out', SM): O, ('out', TA): O, ('in', SM): I, ('in', JN): I, ('in', VE): I},
        'notes': ['The second train of every hour, as in the real peak: from Liberec at :05, from Dolní Polubný at :44.',
                  'The real 13:05, 14:05 and 15:05 from Liberec end at Dolní Polubný, the 16:05, 17:05 and 18:05 one stop before it, at Desná-Riedlova vila. Back, the 12:59 and 13:59 start at Tanvald, the 14:44, 15:45 and 16:44 at Dolní Polubný. Between 12:00 and 20:00 there is no real train from Liberec at 12:05 and 19:05, and none into Liberec at 12:48, 18:48 and 19:48.',
                  'Turns: 35 min at Dolní Polubný, 17 min at Liberec: 3 trains.',
                  'To build with L1: a second track at Dolní Polubný, because L1 passes while this train stands there (:09 – :44).',
                  V840, AUTO],
        'game': {'new': 'nothing of it but the piece of the station Liberec.'},
    },
    {
        'id': 'l12', 'name': 'L12', 'area': A_036, 'svc': '5012', 'every': 60, 'cat': 'Os', 'terminal': [SM, JD], 'min_turn': 3,
        'rep_out': '26330', 'rep_in': '26331',
        'wait_points': {},
        'notes': ['Every hour from Smržovka at :12 and from Josefův Důl at :26, as in reality all day.',
                  'There is one more real round in the afternoon, while this train stands at Smržovka: 14:42 out, 14:56 back. It is not typed.',
                  'At Smržovka it meets the L1 trains of both directions: it leaves in their minute (:12) and comes back at :39, before those at :42.',
                  'Turns: 3 min at Josefův Důl, 33 min at Smržovka. One train, so one track is enough beyond Smržovka.',
                  V840, AUTO],
        'game': {'new': 'none of its track is built.'},
    },
    {
        # ČD's news of the timetable 2027: the L18 pairs of 8:02, 14:02, 15:30 and 17:30 "run as direct trains from and to Liberec", some L31 trains too; Správa železnic's commentary on it lists the turns
        # Os 2664 -> 26211 and 2668 -> 26213 (L1 -> L31) at Tanvald and sets the arrivals of L18 there for joining L1. So the second car of every L1 goes in turn to Železný Brod and to Plavy.
        # Real cars: Liberec 13:35, 15:35 -> Železný Brod; 13:05, 14:35, 16:35 -> Plavy. The id is not l31 because Brno-venkov has one
        'id': 'l31t', 'name': 'L31 + L18', 'area': A_035, 'svc': ['5031', '5018'], 'every': 120, 'cat': 'Os', 'terminal': [LB, ZB, PL], 'circuit': True, 'couple_with': 'L1', 'B': f'{ZB} / {PL}',
        'legs': [{'cut': ('2668', LB, TA)}, '26213', '26212', {'cut': ('2669', TA, LB)}, {'cut': ('2670', LB, TA)}, '26247', '26244', {'cut': ('2671', TA, LB)}],
        'turns': [3, 5, 5, 10, 4, 10, 5, 10],
        'mid': {TA: 'parts from L1 or joins it'},
        'couple': {(f'{n} {a} – {b}', a): ('L1', 10) for n, a, b in (('2668', LB, TA), ('2669', TA, LB), ('2670', LB, TA), ('2671', TA, LB))},
        'couples': {(LB, 35): ('L1', 10), (LB, 95): ('L1', 10), (TA, 29, 'Tanvald zastávka'): ('L1', 10), (TA, 89, 'Tanvald zastávka'): ('L1', 10)},
        'stay': {(TA, f'towards {ZB}'): 'parts from L1 and turns round here, arrives :25, 4 min', (TA, f'towards {PL}'): 'parts from L1 and turns round here, arrives :25, 5 min',
                 (TA, f'towards {LB}', 1): 'turns round here and joins L1, arrives :22, 7 min, couple with L1, wait up to 10 min', (TA, f'towards {LB}', 2): 'turns round here and joins L1, arrives :21, 8 min, couple with L1, wait up to 10 min'},
        'stations': k.there_and_back(((0, 1), (2, 3)), ((4, 5), (6, 7))), 'shared_trains': '2618 2664 2666 2668 2670 2663 2667 2671',
        'real_nums': [(LB, TA, '2618 2664 2666 2668 2670'), (TA, LB, '2663 2667 2671'), (ZB, TA, '26200 26202 26204 26206 26208 26210 26212 26214 26216 26218'), (TA, PL, '26231 26233 26237 26239 26241 26243 26247'),
                      (PL, TA, '26230 26232 26234 26236 26238 26240 26244 26246'), (TA, ZB, '26201 26203 26205 26207 26209 26211 26213 26215 26217 26219')],
        'wait_points': {(f'{n} {a} – {b}', s): v for n, a, b, v in (('2668', LB, TA, O), ('2670', LB, TA, O), ('2669', TA, LB, I), ('2671', TA, LB, I)) for s in ((JN, SM) if a == LB else (SM, JN, VE))},
        'notes': ['The second car of L1. Every L1 from Liberec at :35 takes one to Tanvald: in the odd hours it goes on to Železný Brod (L31), in the even hours to Plavy (L18). Both come back to Tanvald for the L1 at :29 and run with it to Liberec.',
                  'So every 2 h there is a train from Železný Brod to Tanvald at S:59 and back at S:29, and one from Tanvald to Plavy at L:30 and back at S:13. R21 runs in the hours between L31, so Železný Brod – Tanvald has a train every hour.',
                  '“Couple with L1” goes on four entries, each with wait up to 10 min: Liberec twice (offset 35 and 95) and Tanvald towards Liberec twice (offset 29 and 89). They part at Tanvald by themselves, because the next stops differ; L1 leads and leaves first (:28). Both lines need the same stops Liberec – Tanvald.',
                  'In reality only some of the trains have such a car: the L18 trains that leave Tanvald at 14:02, 15:30 and 17:30 run through from and to Liberec, and some L31 trains do too (by the minutes those that leave Tanvald at 14:29 and 16:29).',
                  'The car turns round at Tanvald: the lines from Liberec and from Železný Brod come in on the same side.',
                  'Back from Plavy the real L18 trains leave at 14:13, 16:13 and 17:42; the others run before 8:30. L31 leaves Tanvald at 12:27 and 18:27 instead of :29.',
                  'One round: Liberec L:35 – Železný Brod S:53, out S:59 – Liberec S:18, out S:35 – Plavy L:38, out S:13 – Liberec L:18. It takes 6 h: 3 trains of one car each. '
                  'First start, at Liberec, one hour apart: the first on the entry towards Železný Brod (L:35), the second on the entry towards Plavy (S:35), the third towards Železný Brod again.',
                  'To build with L1: Tanvald – Plavy – Železný Brod. Two tracks at Plavy, because R21 passes both ways while the car stands there (L:48 and S:04); three at Železný Brod.',
                  V840, LEAVE],
        'game': {'new': 'none of its track is built.'},
    },
    {
        'id': 'r21', 'name': 'R21', 'area': A_070, 'svc': '21', 'every': 120, 'cat': 'R', 'terminal': [TA], 'min_turn': 5,
        'rep_out': '1150', 'rep_in': '1153',
        'real_nums': [(PH, TA, '1140 1178 1146 1148 1150 1152 1154'), (TA, PH, '1141 1143 1145 1179 1149 1153 1157')],
        'wait_points': {('in', MB): 'important station'},
        'notes': ['Arriva. Every 2 h from Praha hl. n. at L:21 and from Tanvald at L:57.',
                  'In reality the 9:21 and 19:21 from Praha end at Turnov and the 11:21 at Železný Brod; back, the 10:44 and 12:44 start at Turnov, and one train leaves Tanvald at 13:47, 10 min before the pattern. The last real one leaves Tanvald at 17:57; there is none at 19:57.',
                  'Turns: 2 h 01 min at Tanvald. A train comes in at L:56, but the one that leaves at L:57 is the train before it; one minute would be too short to turn. At Praha it waits at Praha-Malešice, as in your game.',
                  'To build: Turnov – Železný Brod – Tanvald (with R14, L3 and L31). At Tanvald it needs two tracks for that one minute.',
                  'When the track goes on beyond Turnov: type the table of the full line; Turnov becomes an ordinary stop (Regular) with a time each way.',
                  'Vehicles: 2× Arriva 845 as in your game: 845 + 945 + 845 + 945. In reality one unit runs through on most days; on Fridays and Sundays a second one runs Praha – Turnov only.', MORE],
    },
    {
        'id': 'r21-built', 'name': 'R21 (built part)', 'area': A_070, 'svc': 'none', 'every': 120, 'cat': 'R', 'terminal': [TU], 'min_turn': 5,
        'legs': [{'cut': ('1150', PH, TU)}, {'cut': ('1153', TU, PH)}], 'cut_at': [TU], 'real_nums': [], 'temporary': 'built part', 'same_vehicles_as': 'R21',
        'wait_points': {(f'1153 {TU} – {PH}', MB): 'important station'},
        'notes': ['The part you have: Praha – Turnov.',
                  'At Praha it goes to Praha-Malešice between two runs. Your entries there stay as they are: Praha-Malešice first (All off, every 120, offset 10), the last Praha hl. n. entry All off. The table leaves them out.',
                  'It waits 1 h 34 min at Turnov, where the full line goes on to Tanvald. Three trains are enough for this part; with a fourth, each train stands 2 h longer at Mladá Boleslav hl. n.',
                  'Vehicles: 2× Arriva 845: 845 + 945 + 845 + 945, as in your game.', ASIS],
        'game': {'line': 113, 'keep': [0, 21], 'trains': 'trains 4 → 3: send one to the depot, the one that stands at Mladá Boleslav hl. n. until :41. The full line to Tanvald needs four again'},
    },
]
LEFT_OUT = {
    'L1: Tanvald 20:27 – Harrachov on Fridays, Liberec 23:35 – Desná': '2642',
    'L12: the first and the last train, from and to Tanvald': '26300 26345',
    'L31: Os Železný Brod 14:14 – Tanvald, Arriva': '26260',
    'R21: Mladá Boleslav 5:19 – Praha and Praha 21:21 – Mladá Boleslav': '1139 1156',
}
NOT_MODELLED = [
    '<b>L1:</b> Liberec 23:35 – Desná (Monday to Thursday) and Tanvald 20:27 – Harrachov (Fridays).',
    '<b>L12:</b> the extra round 14:42 / 14:56, Tanvald 3:41 – Josefův Důl and Josefův Důl 23:26 – Tanvald.',
    '<b>L31:</b> Železný Brod 14:14 – Tanvald, one Arriva train a day beside the ČD trains.',
    '<b>R21:</b> Mladá Boleslav hl. n. 5:19 – Praha hl. n. and Praha hl. n. 21:21 – Mladá Boleslav hl. n.',
    '<b>Weekends and summer only:</b> L35 Liberec – Turnov – Spálov, and the steam trains Tanvald – Kořenov – Harrachov.',
    '<b>On other pages:</b> L3 Liberec – Turnov – Železný Brod on Semilsko, R14 Pardubice – Turnov – Liberec on Trutnovsko, S35 and R43 on Mladoboleslavsko.',
]
SHARED = {
    A_036: ['Liberec – Jablonec nad Nisou – Smržovka – Tanvald every half hour: L1 at :35, L1 Dolní Polubný at :05. Back into Liberec at :18 and :48.', 'L12 meets the L1 at Smržovka.'],
    A_035: ['Železný Brod – Tanvald every hour: R21 at L:33, L31 at S:59. Back into Železný Brod at S:19 (R21) and S:53 (L31).'],
    A_070: ['Turnov – Železný Brod is also L3 (Semilsko) and R14 (Trutnovsko), Mladá Boleslav – Turnov also S35 (Mladoboleslavsko).'],
}
INV = {'5001', '5012', '5031', '5018', '21'}
GONE = {}
DELETE = {}
TO_CHECK = [
    '<b>R21, 3 or 4 trains to Turnov:</b> three fill the round. By the running times of your game a train is back at Praha-Malešice about 5 min before it has to leave again (L:10). If trains leave there late, put the fourth one back.',
    '<b>L31 + L18, a plainer form:</b> one train of its own instead of the three cars that ride with L1, nothing coupled, everybody changes at Tanvald: Železný Brod every 120 at offset 119, Tanvald towards Plavy 30, Plavy 73, Tanvald towards Železný Brod 89, all Terminal. The minutes are the same. No line of the coupled form runs in your game yet, so the plainer form is the quicker start: 4 values and one train instead of 18 and three.',
    '<b>L1 in Poland:</b> the line runs to its real end. If you would rather turn at Polana Jakuszycka, the first station beyond the border: from there every 60 at offset 45 (it comes in at :06), also 4 trains. '
    'The card runs every train into Poland. On workdays from mid-March to late May and from October only every second train runs into Poland (6:35, 8:35 and so on to 16:35 from Liberec); the 7:35 to 15:35 end at Harrachov and the 18:35 at Desná-Riedlova vila.',
]
WORKS = ''

if __name__ == '__main__':
    import jr27_jablonecko as me
    k.main(me, 'jablonecko')

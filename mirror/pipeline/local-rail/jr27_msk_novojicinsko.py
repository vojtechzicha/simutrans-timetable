"""Train cards of Novojičínsko (22 Dec 2026): S3/S4 Hranice, S3, S8, S31, S32, S33 Budišov, S33 Budišov II and
S33 Vítkov (coupled with both), S34. Shared part: jr27_msk.py.
Notes: jr27_notes/msk_novojicinsko.md."""
import jr27_msk as k
from jr27_msk import SU, VI, BU, base

ST, HR, PE, BO, SV, OD = 'Studénka', 'Hranice na Moravě', 'Petrovice u Karviné', 'Bohumín', 'Ostrava-Svinov', 'Odry'
A_ST = 'Hranice na Moravě – Studénka – Ostrava – Petrovice u Karviné'
A_KO = 'Ostrava – Studénka – Kopřivnice – Veřovice'
A_SU = 'Branches from Suchdol nad Odrou and Studénka'
YOURS = 'timing point you have in the game'
LEAVE = 'Leave up to: 30 min on every timed entry.'
B33, C33, V33 = 'S33 Budišov', 'S33 Budišov II', 'S33 Vítkov'
CUT_OUT, CUT_BACK = f'13310 {SU} – {VI}', f'S33 13313 {VI} – {SU}'
CROSS = 'crossing with the train to Suchdol'
SU3 = '1 at 5718,2725'  # the one beside track 2, not the main-line track 1
HR1 = '1 at 5557,2855'  # the passenger track; 3 is the M7 terminus and Ex2, 7 is Ex1's, a freight track is 1 too
MA, KL, CM, OL = 'Mankovice', 'Klokočov', 'Čermná ve Slezsku', 'Odry-Loučky'
T33 = {(OD, OL): '3', (OD, MA): '2', (VI, CM): '1 at 5562,2571', (VI, KL): '2',
       (CM, 'Svatoňovice'): '1', (CM, VI): '1', ('Svatoňovice', BU): '2', ('Svatoňovice', CM): '2', (BU, 'Svatoňovice'): '3'}  # out of Suchdol on Odry 3 and Vítkov 1, back on 2

LINES = [
    {
        'id': 'o-s34h', 'name': 'S3/S4 Hranice', 'area': A_ST, 'svc': ['8003', '8004'], 'every': 240,
        'legs': ['3316', 'S3/S4 back'], 'terminal': [PE, HR],
        # its real trains Os 3311, 3319, 3322 and 3004 are parts of the round
        'real_nums': [(PE, HR, '3316'), (HR, BO, '3319'), (HR, PE, '3000'), (SU, PE, '3311'), (BO, SU, '3322'), (PE, SU, '3004')],
        'wait_points': {('3316', BO): YOURS, ('3316', SU): 'waits for its real minute', ('3319', SU): 'waits for its real minute',
                        ('3319', ST): 'waits for its real minute'},
        'like': [2493],
        'tracks': {(HR, 'Bělotín'): HR1, (BO, 'Ostrava hl. n.'): '4', (SU, 'Jeseník nad Odrou'): '6', (SU, 'Hladké Životice'): '3 at 5718,2730', (SV, 'Polanka nad Odrou'): '3', (SV, 'Ostrava-Mariánské Hory'): '1'},
        'notes': [
            'Petrovice u Karviné – Bohumín – Ostrava – Suchdol nad Odrou – Hranice na Moravě and back every 4 h, one train: from Petrovice at 14:15, from Hranice at 16:18.',
            'The real trains do parts of this: Petrovice 14:15 – Hranice, Hranice 16:18 – Bohumín, Suchdol 13:04 – Petrovice, Bohumín 18:12 – Suchdol. From Bohumín it goes on to Petrovice at 17:49, 4 h after the real 13:49.',
            'Turns: 41 min at Hranice (real), 10 min at Petrovice (real).',
            'With S4 Mošnov (Karvinsko) in the hours between, Petrovice – Bohumín – Ostrava – Studénka has a train every 2 h.',
            'Tracks: Suchdol nad Odrou 6 towards Hranice (it stands :11 – :19) and 3 towards Ostrava (:36 – :02); faster trains pass on the others. Ostrava-Svinov 3 towards Hranice, 1 towards Petrovice; Bohumín 4 towards Hranice; Hranice na Moravě 1, the passenger track at 5557,2855 (a freight track there is 1 too).',
            'Vehicles: ČD 650.2 RegioPanter (2026 formation), as in the save.', LEAVE,
        ],
        'game': {'line': 2612},
    },
    {
        'id': 'o-s3', 'name': 'S3', 'area': A_ST, 'svc': '8003', 'every': 120,
        'rep_out': '3314', 'rep_in': '3317', 'terminal': [ST, HR],
        'wait_points': {},
        'tracks': {(ST, 'Hladké Životice'): '4', (HR, 'Bělotín'): HR1},
        'notes': [
            'Studénka – Suchdol nad Odrou – Hranice na Moravě every 2 h: from Studénka at S:13, from Hranice at L:11, one train.',
            'Turns: 30 min at Hranice, 33 min at Studénka.',
            'Hranice na Moravě – Bělotín – Polom is in okres Přerov.',
            'Tracks: Studénka 4; Hranice na Moravě 1, the passenger track at 5557,2855 (a freight track there is 1 too), because Ex1 passes on 7 and M7 ends on 3 while it stands there.',
            'Vehicles: ČD 650.2 RegioPanter (2026 formation), as in the save.', LEAVE,
        ],
        'game': {'line': 2493},
    },
    {
        'id': 'o-s8', 'name': 'S8', 'area': A_KO, 'svc': '8008', 'every': 60,
        'rep_out': '3370', 'rep_in': '3377', 'terminal': ['Ostrava střed', 'Veřovice'],
        'wait_points': {},
        'tracks': {('Ostrava střed', 'Ostrava-Stodolní'): '2 at 6101,2465', (SV, 'Jistebník'): '3', (SV, 'Ostrava hl. n.'): '8', (ST, 'Sedlnice'): '3', (ST, 'Jistebník'): '3',
                   ('Příbor', 'Kopřivnice zastávka'): '1', ('Příbor', 'Skotnice'): '2'},
        'notes': [
            'Every hour from Ostrava střed at :42 and from Veřovice at :05, through Ostrava-Svinov, Studénka, Příbor, Kopřivnice and Štramberk.',
            'Turns: 12 min at Veřovice, 23 min at Ostrava střed.',
            'One pair in the morning (Ostrava střed 8:34, Veřovice 10:05) and one late in the evening go by Mošnov, Ostrava Airport; in the game they run like the others.',
            'Tracks: Ostrava střed 2, because it stands there from :19 to :42 and S6 and S2 pass on 1. Studénka 3 both ways: towards Veřovice it stands :09 – :14 while RegioJet passes on 2. Ostrava-Svinov 3 towards Veřovice; 8 towards Ostrava, where it stands :58 – :03 after S9 has left.',
            'The trains cross at Příbor at :28 – :30: towards Veřovice on 1, towards Ostrava on 2.',
            'Vehicles: ČD 690.2 RegioPanter battery units (2027 formation). The 814 RegioNova in the plan only run early trains between Studénka and Veřovice (Os 23102, 23105), which are not on this card.',
        ],
        'game': {'line': 808},
    },
    {
        'id': 'o-s31', 'name': 'S31', 'area': A_SU, 'svc': '8031', 'every': 60, 'min_turn': 4,
        'rep_out': '23324', 'rep_in': '23325', 'terminal': [ST, 'Bílovec'],
        'wait_points': {},
        'notes': ['Every hour from Studénka at :14 and from Bílovec at :30: one train. In odd hours the real trains leave at :17 and :32.',
                  'Vehicles: ČD 814 RegioNova, one unit.'],
        'game': {'line': 1309},
    },
    {
        'id': 'o-s32', 'name': 'S32', 'area': A_SU, 'svc': '8032', 'every': 60,
        'rep_out': '23364', 'rep_in': '23365', 'terminal': [SU, 'Fulnek'],
        'wait_points': {}, 'tracks': {(SU, 'Hladké Životice místní nádraží'): '1v'},
        'notes': ['Every hour from Suchdol nad Odrou at :08 and from Fulnek at :39: one train. The real 14:15 and 15:15 from Suchdol leave 7 min later.',
                  'The real trains run 13:08 – 17:53 and early in the morning.',
                  'Vehicles: ČD 811, as in the save.'],
        'game': {'line': 1272},
    },
    {
        # 3:1 (owner, 2 Dec 2026: "3:1 yes") with the coupling. One interval, 240, on all three lines, so the coupled timing points have the same slots.
        # S33 Vítkov joins (carries every "Couple with"); neither Budišov line ever leaves a coupling station for the same next stop without it.
        'id': 'o-s33', 'name': B33, 'area': A_SU, 'svc': '8033', 'every': 240, 'step': 60, 'also': [120], 'min_turn': 10, 'couple_with': 'S33',
        'legs': ['13312', 'S33 13313'], 'terminal': [SU, BU],
        'slots': {(SU, f'towards {BU}'): ([8, 135], '13:08, 15:15, then every 4 h')},  # the real minutes; the 13:08 and 17:08 wait at Odry until :30
        'stay': {(SU, f'towards {BU}'): 'terminus, stop type terminal (everyone gets off), 76 min before the 17:08, 83 min before the 15:15'}, 'tracks': {**T33, (SU, MA): SU3},
        'real_nums': [(SU, BU, '13300 13312 13314'), (BU, SU, '13301 13303 13313'), (SU, VI, '13328 13334')],
        'wait_points': {('13312', OD): CROSS, ('13312', VI): 'important station', ('13313', VI): f'{V33} joins it here'},
        'notes': [
            f'S33 is three lines. {B33}: from Suchdol nad Odrou at 13:08 and 15:15 and every 4 h after each, from Budišov every 2 h at S:38. {C33}: every 4 h, the 14:15 from Suchdol. {V33}: only to Vítkov, coupled with one of them on three of its four trips. So three trains of four go on to Budišov, and Suchdol – Vítkov has a train every hour.',
            f'At Vítkov {V33} joins it for the way to Suchdol nad Odrou, at 15:01 and 17:01. This line has nothing to type for it: "Couple with" is on {V33} only.',
            'Budišov has more trains than in reality: the real afternoon has 14:15, 15:15 and 17:08 from Suchdol; the 13:08, 16:08 and 19:08 end at Vítkov. The 19:15 stands for the real 19:08.',
            'The trains cross at Odry at :28 – :30: the 13:08 and the 17:08 wait there from :21. The 17:01 from Vítkov is the real 17:05, for the same crossing.',
            'The real 14:01 from Vítkov is not in the game: towards Suchdol there are trains in three hours of four.',
            'The real 13:08 has a second 811 as far as Odry from Monday to Thursday. It comes back at 13:39 (on Fridays too). It is not in the game.',
            'Tracks: Suchdol 1, the one beside track 2 (at 5718,2725), not track 1 of the main line; Odry 3 and Vítkov 1 (at 5562,2571) out of Suchdol, 2 back at both.',
            'Vehicles: two ČD 811 motor cars, one of them with a BDtax 782 trailer (2027 formation).', LEAVE,
        ],
        'game': {'line': 1345, 'round': True, 'auto': False,
                 'trains': 'trains: 2, one 811 + BDtax 782 and one 811 alone (your two trains, without the second 811 of the longer one)'},
    },
    {
        # vagonweb 2027: 13310 → 13311
        'id': 'o-s33b', 'name': C33, 'area': A_SU, 'svc': '8033', 'every': 240, 'step': 60, 'min_turn': 10, 'couple_with': 'S33',
        'legs': ['13310', '13311'], 'terminal': [SU, BU], 'tracks': {**T33, (SU, MA): '2'},
        'real_nums': [(SU, BU, '13310'), (BU, SU, '13311')],
        'wait_points': {('13310', OD): CROSS, ('13310', VI): f'{V33} parts from it here', ('13311', VI): 'important station'},
        'notes': [
            f'Every 4 h: from Suchdol nad Odrou at 14:15, from Budišov at 15:38. {V33} rides with it from Suchdol as far as Vítkov, as in reality.',
            f'Nothing to type for the coupling here: "Couple with" is on {V33} only. This train leads.',
            'Turns: 15 min at Budišov, 1 h 23 min at Suchdol.',
            f'Tracks: Suchdol 2; the rest as {B33}.',
            'Vehicles: one ČD 811 motor car (2027 formation).', LEAVE,
        ],
        'game': {'new': f'a new line. Trains: one 811, the second motor car of your longer set on Os276/1.', 'type_it': True},
    },
    {
        # vagonweb 2027: 13310 (second 811 + BDtax 782, to Vítkov) → 13331 → 13330 → 13313 (from Vítkov)
        'id': 'o-s33v', 'name': V33, 'area': A_SU, 'svc': '8033', 'every': 240, 'step': 60, 'circuit': True, 'couple_with': 'S33',
        'legs': [{'cut': ('13310', SU, VI)}, {'cut': ('S33 13313', VI, SU)}, '13330', {'cut': ('S33 13313', VI, SU)}], 'turns': [3, 10, 3, 10], 'B': VI,
        'terminal': [SU], 'arrive': {SU: SU3}, 'tracks': {**T33, (SU, MA): '2', (VI, KL): '1 at 5562,2571'},  # another track: S33 Budišov stands in front of it on 1
        'couples': {(SU, 75): (C33, 1), (VI, 121): (B33, 1), (VI, 1): (B33, 1)},
        'real_nums': [(SU, VI, '13310 13320 13322 13324 13326 13330'), (VI, SU, '13331 13313 13321 13323 13325 13327 13333')], 'shared_trains': '13310 13313',
        'stay': {(SU, f'towards {VI}', 1): f'Terminal, couple with {C33}, wait up to 1 min', (VI, f'towards {SU}', 1): f'parts from {C33}, couple with {B33}, wait up to 1 min',
                 (SU, f'towards {VI}', 2): 'Terminal, leaves alone', (VI, f'towards {SU}', 2): f'couple with {B33}, wait up to 1 min'},
        'wait_points': {(CUT_OUT, OD): CROSS, ('13330', OD): CROSS},
        'notes': [
            f'The unit that rides with the Budišov trains as far as Vítkov. Every 4 h: Suchdol 14:15 (with {C33}) → Vítkov, 15:01 back (with {B33}), Suchdol 16:08 alone → Vítkov, 17:01 back (with {B33}).',
            f'Three entries carry the coupling, each "wait up to 1 min": Suchdol offset 75 with {C33}; Vítkov offset 121 and Vítkov offset 1 with {B33}. The 16:08 has none.',
            f'Suchdol nad Odrou comes twice in a row each time: first track 1 (all off, no timetable), then track 2 with the timetable. Without the first entry it would not part from {B33} there.',
            f'Tracks: Suchdol 1 is the one beside track 2 (at 5718,2725), not track 1 of the main line. Vítkov 1; {B33} comes in on 2 there, and this train moves over to it by itself.',
            'The real 15:01 from Vítkov runs alone; in the game it is coupled, because a Budišov train comes back in that slot.',
            'Vehicles: one ČD 811 with a BDtax 782 trailer (2027 formation).', LEAVE,
        ],
        'game': {'new': 'a new line. Trains: one new 811 with one new BDtax 782.', 'type_it': True},
    },
    {
        'id': 'o-s34', 'name': 'S34', 'area': A_SU, 'svc': '8034', 'every': 60,
        'rep_out': '13376', 'rep_in': '13377', 'terminal': [SU, 'Nový Jičín město'],
        'wait_points': {}, 'tracks': {(SU, 'Šenov u Nového Jičína'): '9'},
        'notes': ['Every hour from Suchdol nad Odrou at :08 and from Nový Jičín město at :39: one train. The real 14:16 and 15:16 from Suchdol leave 8 min later.',
                  'Vehicles: ČD 814 RegioNova, one unit.'],
        'game': {'line': 1291},
    },
]
LEFT_OUT = {
    'S3: early trains to Ostrava, Suchdol 4:23 – Hranice, and Bohumín 22:35 – Hranice': '3303 3305 3300 3324',
    'S8: from or to Štramberk, Bohumín and Ostrava hl. n.; early and late': '3350 3066 3356 3352 3354 3376 3380 3382 3359 3086 3353 3355 3361 3363 3385',
    'S8: Studénka – Veřovice / Štramberk, early and late (690.2 or 814)': '23100 23102 23104 23106 23108 23101 23103 23105 3351 23107',
    'S33: Suchdol – Odry shuttles': '13341 13342 13344 13345 13347 13349',
    'S33: Vítkov 14:01 – Suchdol, the one hour in four without a train': '13329',
}
NOT_MODELLED = [
    '<b>S3:</b> the early trains Hranice 5:25 and 6:25 – Ostrava, Suchdol 4:23 – Hranice, and Bohumín 22:35 – Hranice.',
    '<b>S8:</b> the early and late trains that start or end at Štramberk, Bohumín or Ostrava hl. n. (17:42 and 19:43 from Ostrava střed only to Štramberk), and Studénka – Veřovice early and late.',
    '<b>S33 Suchdol nad Odrou – Odry:</b> 8:08, 18:08 and back 4:17, 9:39, 13:39, 18:39.',
    '<b>S33 Suchdol nad Odrou 21:08:</b> to Odry from Monday to Thursday, to Budišov on Fridays. In the game the 21:08 goes to Budišov every day.',
    '<b>S33 Vítkov 14:01 – Suchdol:</b> the hour without a train (S33 Budišov).',
    '<b>S33 at weekends:</b> more trains to Budišov, and an Ostrava – Budišov pair from March.',
    '<b>S6 to Valašské Meziříčí and Frenštát, S4 Mošnov:</b> on Frýdecko · Těšínsko and Karvinsko · Orlovsko · Havířovsko.',
    '<b>R8 (Brno – Bohumín):</b> through Suchdol nad Odrou and Studénka, on Trains: long distance (Přerovsko).',
]
REFERENCES = []
GONE = {}
SHARED = {
    A_ST: ['Studénka – Hranice na Moravě has three trains in 4 h: S3 every 2 h and S3/S4 Hranice every 4 h.'],
    A_KO: ['S8 shares Ostrava-Svinov – Studénka with S4, S3/S4 and the long-distance trains, then has the line to itself.'],
    A_SU: ['Suchdol nad Odrou: S32, S33 and S34 come in at :52. S32 and S34 leave at :08, S33 at :08 (13:08, 16:08, 17:08) or :15 (14:15, 15:15). Studénka: S31 leaves at :14.',
           'S33 is single track: the trains cross at Odry at :28 – :30.'],
}
INV = {'8003', '8004', '8008', '8031', '8032', '8033', '8034'}

if __name__ == '__main__':
    import jr27_msk_novojicinsko as me
    k.main(me, 'novojicinsko')

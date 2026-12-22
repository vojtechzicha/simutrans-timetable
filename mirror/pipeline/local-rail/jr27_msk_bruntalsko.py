"""Train cards of Bruntálsko (22 Dec 2026): R27, S10, S19, S17, S15 Jeseník, S15 Jindřichov, S16. Shared part: jr27_msk.py.
Notes: jr27_notes/msk_bruntalsko.md."""
import jr27_msk as k
from jr27_msk import base

OZ = 'Opava západ'
SV, OP, KR, OL, VA, RY, MI, VR, NH, JE, JI, TN, OS, MB, BR = (
    'Ostrava-Svinov', 'Opava východ', 'Krnov', 'Olomouc hl. n.', 'Valšov', 'Rýmařov', 'Milotice nad Opavou', 'Vrbno pod Pradědem', 'Nové Heřminovy',
    'Jeseník', 'Jindřichov ve Slezsku', 'Třemešná ve Slezsku (narrow gauge)', 'Osoblaha', 'Moravský Beroun', 'Bruntál')
A_R = 'Ostrava – Opava – Krnov – Bruntál – Olomouc'
A_B = 'Branches of Bruntálsko'
YOURS = 'timing point you have in the game'
CROSS = 'the two S19 trains cross here'
LEAVE = 'Leave up to: 30 min on every timed entry.'

LINES = [
    {
        'id': 'o-r27', 'name': 'R27', 'area': A_R, 'svc': '27', 'every': 120, 'min_turn': 3, 'cat': 'R',
        'rep_out': '844', 'rep_in': '851', 'terminal': [SV],
        'wait_points': {('out', VA): YOURS, ('out', MB): YOURS, ('in', VA): YOURS},
        'tracks': {(SV, OP): '10k', (OP, OZ): '2', (OP, SV): '4'},
        'extra_real': {'out': ['840', '838', '854'], 'in': ['837', '839', '855']},
        'notes': [
            'Every 2 h from Ostrava-Svinov at S:00 and from Olomouc hl. n. at L:06. The times in your game are already right for 2027; only "Leave up to" is to type.',
            'Three trains, not four: the real ones turn in 3 min at Ostrava-Svinov and 14 min at Olomouc all day, and exactly three start in the morning (Krnov 4:56 and 5:05, Jeseník 5:33) and three end at night. With a fourth, a train arriving at Olomouc can take a slot a round too early, so one always stands somewhere.',
            'It reverses at Opava východ (5 – 6 min).',
            'Your run to Olomouc - odstavy sever fits in the 14 min and can stay.',
            'One train a day runs through from Jeseník (5:33) to Ostrava and one from Ostrava (18:00) to Jeseník: in the game passengers change at Krnov to S15 Jeseník. The 20:02 from Ostrava ends at Krnov.',
            'Moravský Beroun – Olomouc is in Olomoucký kraj.',
            'Tracks: Ostrava-Svinov 10k; Opava východ 2 towards Krnov, 4 towards Ostrava.',
            'Vehicles: ČD 843 motor car with Btn753 and Bftn791 coaches (2027 formation).', LEAVE,
        ],
        'game': {'line': 809, 'hide': ['Olomouc - odstavy sever'],
                 'trains': 'trains 4 → 3: take out one of the three five-car trains (the real set is your three-car one)',
                 'extra': ['Leave up to 30 also at Olomouc - odstavy sever; apart from that your entries there stay as they are']},
    },
    {
        'id': 'o-s10', 'name': 'S10', 'area': A_R, 'svc': '8010', 'every': 120,
        'rep_out': '3468', 'rep_in': '3473', 'terminal': [OP, KR],
        # Os 3466 (Opava 13:40) is the second half of R61's 13:14 from Ostrava-Svinov: on the R61 card
        'real_nums': [(OP, KR, '3450 3454 3456 3464 3468 3472 3476 3482 3484'), (KR, OP, '3451 3453 3457 3465 3469 3473 3477 3481 3483')],
        'wait_points': {},
        'tracks': {(OP, OZ): '5 at 5730,2287', (OZ, 'Vávrovice'): '2', (OZ, OP): '1', (KR, 'Krnov-Cvilín'): '3'},
        'notes': [
            'Every 2 h from Opava východ at S:55 and from Krnov at S:30, in the hours between the R61 trains (Opavsko).',
            'Turns: 1 h at Krnov, 1 h 50 min at Opava.',
            'Tracks: Opava východ 5, the long one at 5730,2287 (S13 has the short track 5), because it stands there from L:05 to S:55 and R27 and R61 pass on 2. The trains cross at Opava západ (S:59 – L:00): towards Krnov on 2, towards Opava on 1. Krnov 3.',
            'Opava – Skrochovice is in okres Opava.',
            'Vehicles: ČD 843 with two trailers, as in the save (2026 formation 843 + Bdtn757 + Bftn791, some trains one 814); the second train is the 843 + 814 from Os310/1.', LEAVE,
        ],
        'game': {'line': 1115, 'trains': 'trains 1 → 2: the 843 + 814 from Os310/1'},
    },
    {
        'id': 'o-s19', 'name': 'S19', 'area': A_B, 'svc': '8019', 'every': 120, 'terminal': [KR, RY],
        'rep_out': '3524', 'rep_in': '3523',
        'wait_points': {('out', VA): CROSS, ('in', VA): CROSS},
        'notes': [
            'Krnov – Bruntál – Valšov – Rýmařov every 2 h: from Krnov at S:17, from Rýmařov at S:30.',
            'Turns: 1 h 2 min at Rýmařov, 39 min at Krnov. The trains cross at Valšov (L:58 – L:01), on two tracks.',
            'To build: Valšov – Rýmařov (Břidličná lesy, Břidličná, Břidličná zastávka, Velká Štáhle, Jamartice, Rýmařov).',
            'Vehicles: ČD 814 RegioNova (2026 formation: one).', LEAVE,
        ],
    },
    {
        'id': 'o-s19-built', 'name': 'S19 (built part)', 'area': A_B, 'svc': '8019', 'every': 120, 'same_vehicles_as': 'S19', 'temporary': 'built part of S19',
        'legs': [{'cut': ('3524', KR, VA)}, {'cut': ('3523', VA, KR)}], 'cut_at': [VA], 'min_turn': 2, 'terminal': [KR, VA],
        'wait_points': {}, 'tracks': {(KR, 'Brantice'): '5'},
        'notes': [
            'Krnov – Valšov on the real minutes: from Krnov at S:17, from Valšov at L:00.',
            'It turns in 2 min at Valšov (in :58, out :00), as your line does now, so one train is enough; the full line needs two.',
            'Tracks: Krnov 5, because it stands there :38 – :17, when S10 stands on 3.',
            'Vehicles: the double ČD 814 RegioNova you have there; the 2026 formation is one 814.', LEAVE,
        ],
        'game': {'line': 1114, 'trains': 'trains 2 → 1: the double 814 stays, the 843 + 814 goes to S10'},
    },
    {
        'id': 'o-s17', 'name': 'S17', 'area': A_B, 'svc': '8017', 'every': 120, 'min_turn': 5, 'terminal': [MI, VR],
        'rep_out': '13510', 'rep_in': '13513',
        'wait_points': {},
        'notes': [
            'Milotice nad Opavou – Vrbno pod Pradědem every 2 h: from Milotice at L:22, from Vrbno at S:40, one train.',
            'In the afternoon the real trains leave Milotice at 13:22, 15:22, 16:42 and 19:23 and Vrbno at 14:40, 16:00 and 18:00.',
            'To build: Nové Heřminovy – Vrbno pod Pradědem (Kunov, Skrbovice, Široká Niva, Pocheň, Karlovice, Karlovice zastávka, Vrbno pod Pradědem zastávka, Vrbno pod Pradědem).',
            'Vehicles: GW Train Regio; the type is not known.', LEAVE,
        ],
    },
    {
        'id': 'o-s17-built', 'name': 'S17 (built part)', 'area': A_B, 'svc': '8017', 'every': 120, 'same_vehicles_as': 'S17', 'temporary': 'built part of S17',
        'legs': [{'cut': ('13510', MI, NH)}, {'cut': ('13513', NH, MI)}], 'cut_at': [NH], 'min_turn': 5, 'terminal': [MI, NH],
        'wait_points': {},
        'notes': [
            'Milotice nad Opavou – Nové Heřminovy, one stop, on the real minutes: from Milotice at L:22, from Nové Heřminovy at L:09.',
            'The train stands at Nové Heřminovy until it goes back, in place of the run to Vrbno. No other train passes there.',
            'Vehicles: GW Train Regio; the type is not known.', LEAVE,
        ],
        'game': {'new': 'your Os313 [S17] is a placeholder without times or trains: use it. Its stops are Milotice nad Opavou and Nové Heřminovy, and a waypoint to remove.', 'type_it': True},
    },
    {
        'id': 'o-s15', 'name': 'S15 Jeseník', 'area': A_B, 'svc': '8015', 'every': 240, 'min_turn': 5, 'cat': 'Sp', 'terminal': [KR, JE],
        'rep_out': '2464', 'rep_in': '2465',
        'extra_real': {'in': ['2467']},
        'wait_points': {},
        'tracks': {(KR, 'Krásné Loučky'): '10 at 5510,2033'},
        'notes': [
            'Sp Krnov – Jindřichov ve Slezsku – Głuchołazy – Jeseník every 4 h: from Krnov at 15:04, from Jeseník at 13:32 and 17:32. With S15 Jindřichov, Krnov – Jindřichov has a train every 2 h at L:04, and one more.',
            'It reverses at Głuchołazy (6 min both ways).',
            'The real 5:33 from Jeseník and the 19:04 from Krnov are R27 trains that run through from and to Ostrava. The 17:32 goes on from Krnov to Moravský Beroun.',
            'Turns: 1 h 3 min at Jeseník, 7 min at Krnov.',
            'Mikulovice – Jeseník is in okres Jeseník (Olomoucký kraj), Głuchołazy in Poland.',
            'Tracks: Krnov 10 (at 5510,2033). It is free beside S10 and R27 (3), R27 (2), R61 (4) and S19 (5), and leads out towards Jindřichov.',
            'Vehicles: ČD; the type of these trains is not published for 2027.', LEAVE,
        ],
        'game': {'new': 'your Sp292/2 [S15] Jeseník – Krnov is a placeholder at Krnov without times or trains: use it. To build: Krnov – Jindřichov ve Slezsku – Głuchołazy – Jeseník.', 'type_it': True},
    },
    {
        # one unit (vagonweb 2027: 3575 → 3574 → 3577 → 3576 … 3581 → 3580): 13:04, 13:45, 14:26, 16:32
        'id': 'o-s15j', 'name': 'S15 Jindřichov', 'area': A_B, 'svc': '8015', 'every': 240, 'min_turn': 3, 'terminal': [KR, JI], 'circuit': True, 'B': JI,
        'legs': ['3580', '3583', '3582', '3585'],
        'wait_points': {},
        'tracks': {(KR, 'Krásné Loučky'): '10 at 5510,2033'},
        'notes': [
            'Krnov – Jindřichov ve Slezsku, two round trips in every 4 h with one train, as the real afternoon: Krnov 13:04, back 13:45, Krnov 14:26, back 16:32.',
            'Turns: 11 min and 1 h 35 min at Jindřichov, 12 and 3 min at Krnov.',
            'Tracks: Krnov 10 (at 5510,2033). It is free beside S10 and R27 (3), R27 (2), R61 (4) and S19 (5), and leads out towards Jindřichov.',
            'Vehicles: ČD 814 RegioNova, one unit (2027 formation).', LEAVE,
        ],
        'game': {'new': 'your Os292/3 [S15] Krnov – Jindřichov v/S is a placeholder at Krnov without times or trains: use it. To build: Krnov – Jindřichov ve Slezsku (Krásné Loučky, Linhartovy, Město Albrechtice, Třemešná ve Slezsku), with two tracks at Město Albrechtice, where it meets S15 Jeseník at 14:42, and at Jindřichov, where S15 Jeseník passes while it stands there.', 'type_it': True},
    },
    {
        'id': 'o-s16', 'name': 'S16', 'area': A_B, 'svc': '8016', 'every': 240, 'terminal': [TN, OS],
        'rep_out': '20605', 'rep_in': '20604',
        'wait_points': {},
        'notes': [
            'The narrow-gauge line Třemešná ve Slezsku – Osoblaha every 4 h: from Třemešná at 15:28, from Osoblaha at 13:46 and 17:46, one train.',
            'It meets S15 Jeseník at Třemešná: 14:34 before the 14:37 to Krnov, and 15:28 after the 15:25 to Jeseník.',
            'Turns: 1 h 33 min at Osoblaha, 54 min at Třemešná.',
            'Vehicles: not known for 2027. The line has a gauge of 760 mm and its own trains.', LEAVE,
        ],
        'game': {'new': 'not in the game: the whole line and its station at Třemešná are to build.', 'type_it': True},
    },
]
LEFT_OUT = {
    'S19: Krnov – Bruntál, Bruntál – Moravský Beroun and Valšov – Rýmařov, early and late': '3500 3501 3505 3504 3508 3503 3507 3509 3511 3512',
}
NOT_MODELLED = [
    '<b>S19:</b> the early and late trains Krnov – Bruntál, Bruntál – Moravský Beroun and Rýmařov – Valšov. The Moravský Beroun trains also stop at Dětřichov nad Bystřicí and Lomnice u Rýmařova, where R27 stops all day.',
    '<b>S15:</b> the morning extras (Krnov 6:15 and 7:48, Jindřichov 5:40 and 7:06) run on the S15 Jindřichov round.',
    '<b>S17:</b> the extra afternoon train of the real timetable (Milotice 16:42).',
    '<b>S18 Bruntál – Malá Morávka:</b> no workday trains. Your Os312 can stay empty.',
    '<b>R61 (Ostrava – Opava – Krnov):</b> on Opavsko · Hlučínsko.',
]
REFERENCES = []
GONE = {}
SHARED = {
    A_R: ['Krnov: R27 to Olomouc at L:05 and to Ostrava at L:04, S15 to Jindřichov or Jeseník at L:04, S19 to Rýmařov at S:17, S10 to Opava at S:30, R61 to Ostrava at L:44.'],
    A_B: ['S19, S17 and S15 start where R27 stops: S19 at Krnov, S17 at Milotice nad Opavou, S15 at Krnov.'],
}
INV = {'27', '8010', '8015', '8016', '8017', '8019'}

if __name__ == '__main__':
    import jr27_msk_bruntalsko as me
    k.main(me, 'bruntalsko')

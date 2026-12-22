"""Train cards of Karvinsko · Orlovsko · Havířovsko (22 Dec 2026): S9, S1, S4 Mošnov, Bohumín – Chałupki. Shared part: jr27_msk.py.
Notes: jr27_notes/msk_karvinsko.md."""
import jr27_msk as k
from jr27_msk import base

SV, NA, CT, KU, VI, PE, KA, AP, BO, CH = ('Ostrava-Svinov', 'Návsí', 'Český Těšín', 'Ostrava-Kunčice', 'Ostrava-Vítkovice', 'Petrovice u Karviné',
                                          'Karviná hl. n.', 'Mošnov, Ostrava Airport', 'Bohumín', 'Chałupki')
A_S9 = 'Ostrava – Havířov – Český Těšín – Třinec'
A_KA = 'Bohumín – Karviná and the airport'
YOURS = 'timing point you have in the game'
LEAVE = 'Leave up to: 30 min on every timed entry.'

LINES = [
    {
        'id': 'o-s9', 'name': 'S9', 'area': A_S9, 'svc': '8009', 'every': 60,
        'rep_out': '2873', 'rep_in': '2874', 'terminal': [SV, NA],
        'wait_points': {('out', KU): YOURS, ('in', KU): YOURS},
        'like': [1794],
        'tracks': {(SV, VI): '8', (KU, VI): '4', (KU, 'Ostrava-Bartovice'): '1', (CT, 'Chotěbuz'): '8', (CT, 'Třinec-Konská'): '8'},
        'notes': [
            'Every hour from Ostrava-Svinov at :54 through Vítkovice, Kunčice, Havířov and Český Těšín to Návsí, back at :46.',
            'From 16:54 the real trains end at Český Těšín (:44, back :17); in the game they go on to Návsí all day.',
            'It stands 7 min at Český Těšín towards Ostrava.',
            'Turns: 35 min at Návsí, 45 min at Ostrava-Svinov.',
            'Tracks: Ostrava-Svinov 8; Ostrava-Kunčice 4 towards Vítkovice, 1 towards Havířov; Český Těšín 8 both ways, because it stands there when RegioJet comes on 1 or 2.',
            'Vehicles: ČD 471 CityElefant (471 + 071 + 971), as on 17 December 2026.',
        ],
        'game': {'line': 811,
                 'trains': 'trains 2 → 4, all CityElefant: the one here stays, the one from Os321/1 comes over, two are new; the double 650.2 RegioPanter here goes to S1',
                 'extra': ['delete Os321/1 [S1,S9] Český Těšín – Opava východ: S9 and S2 serve all its stops. Its two 640.2 RegioPanter and its double 650.2 are left over']},
    },
    {
        'id': 'o-s1', 'name': 'S1', 'area': A_S9, 'svc': '8001', 'every': 60,
        'rep_out': '12851', 'rep_in': '12854', 'terminal': [SV, KU],
        'wait_points': {},
        'tracks': {(SV, VI): '6', (KU, VI): '7 at 6119,2558'},
        'notes': [
            'Every hour from Ostrava-Svinov at :24 and from Ostrava-Kunčice at :28, through Ostrava-Vítkovice.',
            'Turns: 52 min at Ostrava-Kunčice, 45 min at Ostrava-Svinov (real).',
            'Tracks: Ostrava-Svinov 6; Ostrava-Kunčice 7, the passenger track at 6119,2558 (a freight track there is 7 too), because it stands there from :36 to :28 and S9 uses 4.',
            'Vehicles: ČD 650.2 RegioPanter, one two-car unit (17 December 2026).',
        ],
        'game': {'line': 2617, 'trains': 'trains: 2, but two 650.2 RegioPanter instead of the 814 and the 650 (the double 650.2 of Sp321/2, split in two)'},
    },
    {
        'id': 'o-s4', 'name': 'S4 Mošnov', 'area': A_KA, 'svc': '8004', 'every': 240,
        'rep_out': '3008', 'rep_in': '3002', 'terminal': [PE, AP],
        'extra_real': {'out': ['3040', '3042'], 'in': ['3041', '3045']},
        'wait_points': {('out', BO): YOURS},
        'notes': [
            'Every 4 h from Petrovice u Karviné (16:20) and from Mošnov, Ostrava Airport (14:27, 18:28), through Karviná, Bohumín, Ostrava hl. n., Ostrava-Svinov and Studénka: one unit, as the real one runs.',
            'It reverses at Karviná hl. n. (6 min both ways).',
            'In the hours between, S3/S4 Hranice (Novojičínsko) runs Petrovice – Bohumín – Ostrava – Studénka.',
            'The real 12:37 starts and the 18:28 ends at Karviná hl. n. instead of Petrovice.',
            'Vehicles: ČD 650 RegioPanter, as in the save.', LEAVE,
        ],
        'game': {'line': 2578},
    },
    {
        'id': 'o-chal', 'name': 'Os Chałupki', 'area': A_KA, 'svc': None, 'inv_svcs': {None}, 'every': 120,
        'legs': ['CH out', '2963'], 'turns': [0, 10], 'terminal': [BO], 'B': CH,
        'wait_points': {},
        'stay': {(CH, f'towards {BO}'): 'picks up on track 1'},
        'tracks': {(BO, CH): '5', (CH, BO): '1 at 6156,2288'},
        'notes': [
            'The Koleje Śląskie trains between Bohumín and Chałupki, one unit. The real ones go on to Katowice; in the game they turn at Chałupki.',
            'Every 2 h from Bohumín at S:47 and from Chałupki at S:03. The real trains are not evenly spaced: Bohumín 12:52, 14:47, 16:31, 18:53; Chałupki 13:58, 16:13, 18:03, 19:58. The largest difference is 16 min (16:31, in the game 16:47).',
            'Chałupki has only two passenger tracks, and Ex1 and Ex4 need both. So everyone gets off on track 1, the train waits on freight track 3 and comes back to track 1 to pick up.',
            'Tracks: Bohumín 5, where it stands from L:09 to S:47.',
            'Vehicles: Koleje Śląskie 31WEbc Impuls, one unit (2027 formation).', LEAVE,
        ],
        'game': {'new': 'a new line. The track to Chałupki is there (your Ex1 and Ex4 trains use it). Trains: one new 31WEbc.', 'type_it': True},
    },
]
LEFT_OUT = {
    'S9: from Ostrava-Svinov only to Český Těšín and back (they run in the S9 slots; the game goes on to Návsí), and the first trains Třinec centrum 3:56 and Český Těšín 4:47':
        '2861 2863 2865 2877 2879 2881 2883 2862 2864 2866 2878 2880 2882 2850 2851',
    'S4: Petrovice 7:30 – Ostrava-Svinov, one early train': '3006',
}
NOT_MODELLED = [
    '<b>S21 Český Těšín – Cieszyn:</b> on the card S7 + S21 (Frýdecko · Těšínsko), with the same trains as S7.',
    '<b>S2, S6, S7:</b> on Frýdecko · Těšínsko; S3/S4 Hranice (Petrovice – Bohumín – Ostrava – Studénka – Hranice) on Novojičínsko; R61 on Opavsko · Hlučínsko; R27 on Bruntálsko.',
    '<b>S9 short trains:</b> Ostrava-Svinov – Český Těšín (8:54 – 10:54 and from 16:54) and back run in the S9 slots; Třinec centrum 3:56 and Český Těšín 4:47 are single early trains.',
    '<b>S4:</b> Petrovice u Karviné 7:30 – Ostrava-Svinov, one early train.',
    '<b>R62 on your boards</b> is the ČD R Ostrava-Svinov – Karviná – Třinec – Čadca (card R Ostrava – Čadca, Trains: long distance).',
    '<b>Long distance, single trains without a card:</b> RegioJet Bohumín 4:44, Ostrava 14:53 and the night trains, RegioJet to Ostrava 13:05 and Bohumín 23:14, Leo Express Petrovice u Karviné 20:47, Ex1 Návsí 5:18 and Praha – Návsí 22:42, EC 130 / 131 Budapest – Warszawa, the night trains Čadca – Praha and Břeclav – Chałupki, and the short Bohumín – Chałupki and Zebrzydowice parts of the Ex and IC trains.',
]
REFERENCES = [['trains-long-distance', c] for c in ('ld-ex1-cadca', 'ld-ex1-warszawa', 'ld-r-cadca', 'ld-sc', 'rj-havirov', 'rj-cadca', 'le-krakow', 'le-bohumin', 'le-cadca')]
GONE = {'o-s21': 'its trains are on o-s7 (S7 + S21), Frýdecko · Těšínsko'}
SHARED = {
    A_S9: ['S9 and S2 (Frýdecko · Těšínsko) run every hour each between Ostrava-Svinov and Návsí: S9 through Vítkovice, S2 through Ostrava hl. n. and Ostrava střed.',
           'S1 runs between them, Ostrava-Svinov – Vítkovice – Ostrava-Kunčice.'],
    A_KA: ['Bohumín – Ostrava has S7 every hour (S7 Ostrava, Frýdecko · Těšínsko) and S4 or S3/S4 Hranice every 2 h. At Karviná hl. n. S7 stops every hour and S4 every 4 h; S3/S4 Hranice goes by Závada and does not stop there.'],
}
INV = {'8009', '8004', '8001'}

if __name__ == '__main__':
    import jr27_msk_karvinsko as me
    k.main(me, 'karvinsko')

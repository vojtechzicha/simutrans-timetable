"""Train cards of Frýdecko · Těšínsko (22 Dec 2026): S2, S5, S6, S6 branches, S7 Frýdek-Místek with S21, S7 Ostrava.
Shared part: jr27_msk.py. Notes: jr27_notes/msk_frydecko-tesinsko.md."""
import jr27_msk as k
from jr27_msk import MO, MZ, base

FM, CT, CI, SV, NA = 'Frýdek-Místek', 'Český Těšín', 'Cieszyn', 'Ostrava-Svinov', 'Návsí'
HN = 'Hnojník'
OP, FR, VM, FP, FC, KU = 'Opava východ', 'Frýdlant nad Ostravicí', 'Valašské Meziříčí', 'Frenštát pod Radhoštěm', 'Frenštát pod Radhoštěm město', 'Ostrava-Kunčice'
A_S7 = 'Frýdek-Místek – Český Těšín – Ostrava'
A_S2 = 'Opava – Ostrava – Český Těšín – Mosty u Jablunkova'
A_S6 = 'Ostrava – Frýdlant nad Ostravicí – Frenštát, Valašské Meziříčí, Ostravice'
YOURS = 'timing point you have in the game'
LEAVE = 'Leave up to: 30 min on every timed entry.'

LINES = [
    {
        # one 814 runs S7 to Český Těšín and, in its 29 min there, S21 to Cieszyn and back
        'id': 'o-s7', 'name': 'S7 + S21', 'area': A_S7, 'svc': ['8007', '8021'], 'every': 60, 'min_turn': 3,
        'legs': [{'cut': ('2922', FM, CT)}, '12868', '12869', {'cut': ('2925', CT, FM)}],
        'mid': {CT: 'goes on'}, 'cut_at': [CT], 'terminal': [FM, CI], 'B': 'Český Těšín / Cieszyn',
        'stay': {(CT, f'towards {CI}'): 'S7 becomes S21, arrives :44, 7 min', (CT, f'towards {FM}'): 'S21 becomes S7, arrives :10, 3 min; S7 from Ostrava comes in at :07'},
        'wait_points': {},
        'tracks': {(HN, 'Horní Tošanovice'): '1', (HN, 'Střítež'): '2'},
        'notes': [
            'S7 is timetabled as one train Frýdek-Místek – Ostrava-Svinov, but now everyone changes at Český Těšín: the battery units are late. So it is two lines: this one to Český Těšín, and S7 Ostrava on from there.',
            'Every hour from Frýdek-Místek at :09, at Český Těšín at :44. The same train goes on as S21 to Cieszyn (:51, there :56), comes back (:05, at Český Těšín :10) and leaves for Frýdek-Místek at :13.',
            'S7 Ostrava leaves Český Těšín at :48 and comes in at :07: 4 and 6 min to change.',
            'S21 on the same trains is a choice, as in your Os322/1. For it: the minutes fit every hour, it is the same type, one train a day really runs through (Frýdek-Místek 4:35 – Cieszyn 5:25), and it needs 2 trains instead of 3. The formation of S21 is not published.',
            'Really no S21 in the slots 18:51 and 20:51 from Český Těšín and 19:05 and 21:05 from Cieszyn.',
            'Later, with the battery units (ČD 690.0): S7 is one line Frýdek-Místek – Český Těšín – Ostrava-Svinov every hour on the same minutes, 4 trains, and S21 a shuttle of its own with one 814.',
            'Tracks: the trains cross at Hnojník at :28 – :31: towards Frýdek-Místek on track 1, towards Český Těšín on 2.',
            'Vehicles: ČD 814 RegioNova (ČD’s plan until the battery units come).',
        ],
        'game': {'line': 1169, 'trains': 'trains 1 → 2, both one 814: your double 814 split in two, or one of its halves and the 814 of Os322/2',
                 'extra': ['delete Os322/2 [S7] Frýdek-Místek – Český Těšín: this line takes its hours']},
    },
    {
        'id': 'o-s7o', 'name': 'S7 Ostrava', 'area': A_S7, 'svc': '8007', 'every': 60,
        'legs': [{'cut': ('2922', CT, SV)}, {'cut': ('2927', SV, CT)}], 'cut_at': [CT], 'terminal': [CT, SV],
        'shared_trains': 'ALL', 'wait_points': {},
        'tracks': {(CT, 'Chotěbuz'): '5', (SV, 'Ostrava-Mariánské Hory'): '4', ('Bohumín', 'Ostrava hl. n.'): '4'},
        'real_nums': [(CT, SV, ' '.join(str(n) for n in range(2900, 2937, 2))), (SV, CT, ' '.join(str(n) for n in list(range(2901, 2936, 2)) + [2939]))],
        'notes': [
            'The second half of S7: every hour from Český Těšín at :48 through Karviná and Bohumín to Ostrava-Svinov (:33), back at :24 (Český Těšín :07).',
            'It meets S7 + S21 at Český Těšín: from Frýdek-Místek :44, to Frýdek-Místek :13.',
            'It stops at Ostrava-Mariánské Hory, as every second real train does in the afternoon.',
            'Turns: 51 min at Ostrava-Svinov, 41 min at Český Těšín.',
            'Tracks: Český Těšín 5, because it stands there from :07 to :48 and S9 and S2 need the others. Bohumín 4 towards Ostrava, because long-distance trains stand on 2. Ostrava-Svinov 4.',
            'It goes when the battery units come: then S7 runs through (see S7 + S21).',
            'Vehicles: ČD 471 CityElefant (471 + 071 + 971), as on Thursday 17 December 2026.',
        ],
        'game': {'line': 798, 'trains': 'trains 2 → 3, one more CityElefant (new)'},
    },
    {
        'id': 'o-s2', 'name': 'S2', 'area': A_S2, 'svc': '8002', 'every': 120,
        'legs': ['S2 zast out', 'S2 zast back', '3421', '3430'], 'turns': [0, 10, 10, 10],
        'circuit': True, 'B': 'Mosty u Jablunkova / zastávka',
        'wait_points': {(n, CT): YOURS for n in ('3419 with the wait at Mosty u Jablunkova', '3430 an hour earlier from the zastávka', '3421', '3430')},
        'terminal': [OP, MO], 'like': [2522, 1794],
        'tracks': {('Ostrava hl. n.', 'Ostrava-Stodolní'): '3f', ('Ostrava hl. n.', SV): '1f', (SV, 'Ostrava hl. n.'): '3', (SV, 'Ostrava-Třebovice'): '3', (OP, 'Opava-Komárov'): '3', (NA, 'Hrádek'): '5',
                   (CT, 'Ropice zastávka'): '1', (CT, 'Albrechtice u Českého Těšína'): '2', (MO, 'Bocanovice'): '4', (MO, MZ): '2'},
        'notes': [
            'Hourly from Opava východ at :43. Every second train goes on to Mosty u Jablunkova zastávka, the others turn at Mosty u Jablunkova. It is one line of two round trips, so the same 5 trains do both.',
            'At the zastávka the train must not stand: both tracks are the main line to Čadca. As in your Os320/2: zastávka (all off, no timetable), Mosty u Jablunkova track 1 (all off, every 120, offset 60), zastávka (picks up, every 120, offset 64), Mosty u Jablunkova towards Opava (no timetable).',
            'It leaves Mosty u Jablunkova track 1 at S:00, so that Leo Express, at the zastávka at 15:59 every 8 h, is through first. The Ex1 and R trains to Čadca pass at S:50, when no S2 goes to the zastávka.',
            'It reverses at Ostrava-Svinov (6 – 7 min towards Český Těšín, 5 min towards Opava).',
            'Tracks: Opava východ 3; Ostrava-Svinov 3 both ways. For that the R Ostrava – Čadca has to leave track 3 (its card, Trains: long distance): change it first. Návsí 1 towards Mosty, 5 towards Ostrava. Mosty u Jablunkova: 2 on the way to the zastávka, 1 for the wait, 4 towards Opava (the train that turns there uses 4 only).',
            'Vehicles: ČD 471 CityElefant (471 + 071 + 971; planned 2027 formation).', LEAVE,
        ],
        'game': {'line': 2619, 'auto': False, 'round': True, 'trains': 'trains 2 → 5, all CityElefant: the two here, the two from Os320/2 and one new',
                 'extra': ['delete Os320/2 [S2]: its turn at Mosty u Jablunkova zastávka is on this line now']},
    },
    {
        'id': 'o-s6', 'name': 'S6', 'area': A_S6, 'svc': '8006', 'every': 30, 'min_turn': 5,
        'rep_out': '3124', 'rep_in': '3169', 'terminal': ['Ostrava hl. n.', FR],
        'wait_points': {('out', KU): YOURS, ('in', KU): YOURS},
        'tracks': {('Ostrava hl. n.', 'Ostrava-Stodolní'): '3f', (FR, 'Pržno'): '2'},
        'notes': [
            'Every 30 min from Ostrava hl. n. at :23 and :53 and from Frýdlant nad Ostravicí at :17 and :47.',
            'Turns: 31 min at Frýdlant (in :16, out at :47), 9 min at Ostrava, as the planned units do.',
            'Frýdlant has four tracks, and at :16 – :17 and :46 – :47 all four are taken: S5 on 1, two trains of this line on 2 and 3, S6 branches on 4. Type track 2: when it is taken, the arriving train goes to 3 by itself.',
            'At Frýdlant passengers change to S6 branches, as between 13:00 and 16:30 in reality. Most earlier and later real trains run through (from Ostrava at 16:53, 17:23 and 17:53 to Frenštát, 18:23 to Valašské Meziříčí).',
            'Vehicles: ČD 750.7 with push-pull coaches (planned: ABfbdmteeo396 + Bdmteeo297 and more); on 17 December 2026 two coupled 814.2 RegioNova Trio ran instead.',
        ],
        'game': {'line': 806, 'trains': 'trains 3 → 5, two more 750.7 push-pull sets (new)'},
    },
    {
        # one circuit, as the sets run (vagonweb, 2026: 842.011 + 80-29 214 on Os 13121 → 13124 → 13127 → 13130 → 13133): with S6 turning in 31 min, the only branch train at Frýdlant at :21 is the one from Frenštát (:12), at :51 the one from
        # Valašské Meziříčí (:42); two separate lines would stand five trains on four tracks at :12 – :17
        'id': 'o-s6v', 'name': 'S6 branches', 'area': A_S6, 'svc': '8006', 'every': 60, 'min_turn': 5, 'circuit': True,
        'legs': ['13126', '13129', '13128', '13131'], 'B': 'Valašské Meziříčí / Frenštát pod Radhoštěm město', 'terminal': [FR, VM, FC],
        'wait_points': {('13126', 'Veřovice'): YOURS},
        'tracks': {(FR, 'Čeladná'): '4', (FP, FC): '2', (FP, 'Kunčice pod Ondřejníkem'): '1', ('Veřovice', 'Mořkov hlavní trať'): '4', ('Veřovice', FC): '3'},
        'notes': [
            'One line for both branches: Frýdlant :21 → Valašské Meziříčí (:19), back :37 → Frýdlant (:42), out :51 → Frenštát město (:14), back :38 → Frýdlant (:12), out :21.',
            'The real sets run the same round: Valašské Meziříčí, Frýdlant, Frenštát město, Frýdlant and again, 9 min at Frýdlant each time. So one branch train at a time stands there, on track 4.',
            f'It waits 15 min at {FP} towards Frýdlant (real).',
            f'The 24 min at {FC} (one track, on the line to Valašské Meziříčí) block nobody: the trains to Frýdlant pass at :06, those to Valašské Meziříčí at :44, and this one stands :14 – :38.',
            'Tracks: two trains are at Frenštát pod Radhoštěm at once (:10 – :12, :40 – :42): towards Frenštát město on track 2, towards Frýdlant on track 1. At Veřovice (:57) towards Valašské Meziříčí on track 4, towards Frýdlant on track 3.',
            'Vehicles: three ČD 842 with an 80-29 trailer and one ČD 814 RegioNova (2026 formations).',
        ],
        'game': {'line': 1389, 'trains': 'trains 2 → 4: the 842 with trailer and the 814 from Os323/3', 'extra': ['delete Os323/3 [S6] Frýdlant n/O – Frenštát p/R město: this line runs its trains']},
    },
    {
        'id': 'o-s5', 'name': 'S5', 'area': A_S6, 'svc': '8005', 'every': 60, 'min_turn': 5,
        'rep_out': '12926', 'rep_in': '12927', 'terminal': [FR, 'Ostravice'],
        'wait_points': {},
        'notes': ['Every hour from Frýdlant nad Ostravicí at :18 and from Ostravice at :34: one train, shuttling all day.',
                  'Tracks: Frýdlant 1.',
                  'Vehicles: ČD 814 RegioNova (2027 formation), one unit.'],
        'tracks': {(FR, 'Frýdlant nad Ostravicí zastávka'): '1'},
        'game': {'line': 1251, 'trains': 'trains: 1, but one 814 instead of two coupled ones'},
    },
]

LEFT_OUT = {
    'S7: the short pair Frýdek-Místek 14:34 – Hnojník, back 15:02, and the early one (4:02, back 4:27)': '12810 12809 12808 12807',
    'S7: Bohumín 13:45 – Karviná – Český Těšín – Návsí and Návsí 14:55 – Český Těšín, single trains': '2971 2970',
    'S2: early and late trains to or from Havířov střed, Ostrava-Svinov, Český Těšín, Čadca and Hranice na Moravě': '3400 3304 3440 3441 3435 2940 2941 3437 3443 3404 3442',
    'S6: early, midday and evening through trains between Ostrava and Frenštát or Valašské Meziříčí (they change at Frýdlant in the game)':
        '3119 3125 3139 3101 3103 3107 3117 3123 3127 3141 3145 3100 3102 3104 3110 3112 3114 3116 3118 3130 3132 3134 3136 3138 3140 3142 3105 3109 3137 3143 3147',
    'S6: early and late trains from or to Frýdek-Místek': '3153 3180 3182 3170',
    'S6: midday short trains Frenštát – Valašské Meziříčí': '13100 13112 13116 13113 13115 13133',
}
NOT_MODELLED = [
    '<b>S7 short trains:</b> Frýdek-Místek 14:34 – Hnojník, back 15:02, and the early pair (4:02, back 4:27).',
    '<b>S7 single trains:</b> Bohumín 13:45 – Karviná – Český Těšín – Návsí (14:46; back only to Český Těšín, 14:55) and Ostrava-Svinov 22:46 – Návsí.',
    '<b>S2:</b> the early and late trains that start or end at Havířov střed, Ostrava-Svinov or Český Těšín, Mosty u Jablunkova 3:59 – Hranice na Moravě, and the pair with Čadca (from Čadca 4:42, to Čadca 22:57).',
    '<b>S6 through trains</b> Ostrava – Frenštát or Valašské Meziříčí: all of them outside 13:00 – 16:30, when the branch trains run separately. In the game passengers change at Frýdlant.',
    '<b>S6 short trains:</b> the early and late ones from and to Frýdek-Místek, and the midday trains Frenštát – Valašské Meziříčí.',
    '<b>S1, S9, long distance:</b> S1 (Ostrava-Svinov – Ostrava-Kunčice), S9 (Ostrava – Havířov – Český Těšín – Třinec – Návsí), Ex1, RegioJet and Leo Express through Třinec are on Karvinsko · Orlovsko · Havířovsko. R62 on your boards is the ČD R Ostrava-Svinov – Čadca, on Trains: long distance.',
]
REFERENCES = []
GONE = {'o-s21': 'its trains are on o-s7 (S7 + S21)', 'o-s6f': 'its trains are on o-s6v (S6 branches)'}
SHARED = {
    A_S7: ['Until the battery units come, S7 is two lines that meet at Český Těšín: S7 + S21 (Frýdek-Místek, Cieszyn) and S7 Ostrava.'],
    A_S2: ['S2 and S9 (Karvinsko · Orlovsko · Havířovsko) share Ostrava-Svinov – Havířov – Český Těšín – Třinec – Návsí, one train each every hour.'],
    A_S6: ['Frýdlant nad Ostravicí: S6 from Ostrava :16 and :46, to Ostrava :17 and :47; to Valašské Meziříčí :21, to Frenštát :51; S5 to Ostravice :18.'],
}
INV = {'8002', '8005', '8006', '8007', '8021'}

if __name__ == '__main__':
    import jr27_msk_frydecko_tesinsko as me
    k.main(me, 'frydecko-tesinsko')

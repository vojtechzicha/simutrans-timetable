"""JR2027 part: ODIS trains in the Beskydy and around Studénka, Suchdol nad Odrou and Nový Jičín (Trains ODIS sheet).

New design (2 Dec 2026) with ../rail-design-rules.md on JR2027, workdays Mon–Fri 11–15 Jan 2027.
Lines: S6 Ostrava – Frýdlant nad Ostravicí (every 30) with its two branches Frýdlant – Valašské Meziříčí and
Frýdlant – Frenštát pod Radhoštěm město, S5 Frýdlant – Ostravice, S8 Ostrava střed – Studénka – Kopřivnice – Veřovice,
S31 Studénka – Bílovec, S32 Suchdol – Fulnek, S33 Suchdol – Odry – Vítkov (+ Vítkov – Budišov), S34 Suchdol – Nový Jičín.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({
    'Frenštát p.R.': 'Frenštát pod Radhoštěm',
    'Frenštát p.R. město': 'Frenštát pod Radhoštěm město',
})
base.CATS.update({'84': 'Os', '122': 'Sp'})

A_FR = 'Ostrava – Frýdlant nad Ostravicí – Frenštát – Valašské Meziříčí'
A_KO = 'Ostrava – Studénka – Kopřivnice'
A_SU = 'Studénka and Suchdol nad Odrou branches'
FR, FRM = 'Frenštát pod Radhoštěm', 'Frenštát pod Radhoštěm město'

LINES = [
    {
        'id': 'o-s6', 'name': 'S6', 'area': A_FR, 'svc': '8006', 'every': 30, 'min_turn': 5,
        'rep_out': '3124', 'rep_in': '3169',
        'wait_points': {},
        'notes': [
            'Every 30 min from Ostrava hl. n. at :23 and :53 and from Frýdlant nad Ostravicí at :17 and :47.',
            'In the evening peak some real trains run through from Ostrava to Frenštát (16:53, 17:23, 17:53) and from Valašské Meziříčí to Ostrava (16:38); in the game they change at Frýdlant.',
            'Vehicles: type as in the save (Os323/1): ČD 750.7 with push-pull coaches (Bdmteeo, ABfbdmteeo). Operator ČD.',
        ],
    },
    {
        'id': 'o-s6v', 'name': 'S6 Valašské Meziříčí', 'area': A_FR, 'svc': '8006', 'every': 60,
        'rep_out': '13126', 'rep_in': '13129',
        'wait_points': {},
        'notes': [
            'Every hour from Frýdlant nad Ostravicí at :21 and from Valašské Meziříčí at :37, via Frenštát pod Radhoštěm and Veřovice.',
            f'Towards Frýdlant it waits 15 min at {FR} (real).',
            'Vehicles: type as in the save (Os323/2): ČD 842. Operator ČD.',
        ],
    },
    {
        'id': 'o-s6f', 'name': 'S6 Frenštát', 'area': A_FR, 'svc': '8006', 'every': 60,
        'rep_out': '13128', 'rep_in': '13131',
        'wait_points': {},
        'notes': [
            f'Every hour from Frýdlant nad Ostravicí at :51 to {FRM} and back at :38. With S6 Valašské Meziříčí, Frýdlant – Frenštát has a train every 30 min.',
            f'Towards Frýdlant it waits 15 min at {FR} (real).',
            'Vehicles: type as in the save (Os323/3): ČD 814 RegioNova. Operator ČD.',
        ],
    },
    {
        'id': 'o-s5', 'name': 'S5', 'area': A_FR, 'svc': '8005', 'every': 60, 'min_turn': 5,
        'rep_out': '12926', 'rep_in': '12927',
        'wait_points': {},
        'notes': ['Every hour from Frýdlant nad Ostravicí at :18 and from Ostravice at :34: one train.',
                  'Vehicles: ČD 814 RegioNova, as in the save (Os323/4) and on vagonweb (2026, Os 12926). Operator ČD.'],
    },
    {
        'id': 'o-s8', 'name': 'S8', 'area': A_KO, 'svc': '8008', 'every': 60,
        'rep_out': '3370', 'rep_in': '3377',
        'wait_points': {},
        'notes': [
            'Every hour from Ostrava střed at :42 and from Veřovice at :05, via Ostrava-Svinov, Studénka, Příbor, Kopřivnice and Štramberk.',
            'Vehicles: ČD 690 RegioPanter battery units, as in the save (Sp271/1) and on vagonweb (2026, Sp 3370). Operator ČD.',
        ],
    },
    {
        'id': 'o-s31', 'name': 'S31', 'area': A_SU, 'svc': '8031', 'every': 60, 'min_turn': 4,
        'rep_out': '23322', 'rep_in': '23323',
        'wait_points': {},
        'notes': ['Every hour from Studénka at :14/:17 and from Bílovec at :30/:32: one train. The game uses :17 and :32.',
                  'Vehicles: ČD 814 RegioNova, as in the save (Os279) and on vagonweb (2026, Os 23322). Operator ČD.'],
    },
    {
        'id': 'o-s32', 'name': 'S32', 'area': A_SU, 'svc': '8032', 'every': 60,
        'rep_out': '23362', 'rep_in': '23363',
        'wait_points': {},
        'notes': ['Every hour from Suchdol nad Odrou at :08/:15 and from Fulnek at :39: one train. The game uses :15.',
                  'Vehicles: type as in the save (Os277): ČD 811. Operator ČD.'],
    },
    {
        'id': 'o-s34', 'name': 'S34', 'area': A_SU, 'svc': '8034', 'every': 60,
        'rep_out': '13374', 'rep_in': '13375',
        'wait_points': {},
        'notes': ['Every hour from Suchdol nad Odrou at :08/:16 and from Nový Jičín město at :39: one train. The game uses :16.',
                  'Vehicles: ČD 814 RegioNova, as in the save (Os278) and on vagonweb (2026, Os 13374). Operator ČD.'],
    },
    {
        # 13330 / 13331, not 13328 / 13329: 13328 leaves Odry (:25) before the back train arrives (:29), so the two would
        # meet on the single track Odry – Odry-Loučky (check_track.py); the peak trains wait at Odry and cross there
        'id': 'o-s33', 'name': 'S33', 'area': A_SU, 'svc': '8033', 'every': 60, 'min_turn': 3,
        'rep_out': '13330', 'rep_in': '13331',
        'wait_points': {('out', 'Odry'): 'crossing with the train to Suchdol'},
        'notes': [
            'Every hour from Suchdol nad Odrou at :08 and from Vítkov at :01. The trains cross at Odry, where both wait (real peak minutes).',
            'At Vítkov the train turns in 3 min (in :58, out :01).',
            'Vehicles: type as in the save (Os276/1): ČD 811 with trailer. Operator ČD.',
        ],
    },
    {
        'id': 'o-s33b', 'name': 'S33 Budišov', 'area': A_SU, 'svc': '8033', 'every': 120,
        'legs': [{'cut': ('13312', 'Vítkov', 'Budišov nad Budišovkou')}, {'cut': ('13313', 'Budišov nad Budišovkou', 'Vítkov')}],
        'cut_at': ['Vítkov'],
        'wait_points': {},
        'notes': [
            'The real trains to Budišov nad Budišovkou run through from Suchdol about every 2 h (14:15, 15:15, 17:08; back 15:38, 16:38), at irregular hours. In the game they are a shuttle Vítkov – Budišov on the real minutes beyond Vítkov (S:01 out, S:38 back), and S33 runs every hour to Vítkov.',
            'Vehicles: no line in the save yet; the S33 type (ČD 811). Operator ČD.',
        ],
    },
]

LISTED = {
    ('Ostrava hl. n.', FRM), ('Ostrava hl. n.', FR), ('Valašské Meziříčí', 'Ostrava hl. n.'), (FR, 'Ostrava hl. n.'),
    (FRM, 'Ostrava hl. n.'), ('Ostrava hl. n.', 'Valašské Meziříčí'), ('Valašské Meziříčí', FR), (FR, 'Valašské Meziříčí'),
    ('Ostrava střed', 'Štramberk'), ('Štramberk', 'Ostrava střed'), ('Studénka', 'Veřovice'), ('Veřovice', 'Studénka'),
    ('Štramberk', 'Studénka'), ('Studénka', 'Štramberk'), ('Štramberk', 'Bohumín'),
    ('Suchdol nad Odrou', 'Odry'), ('Odry', 'Suchdol nad Odrou'),
    ('Suchdol nad Odrou', 'Budišov nad Budišovkou'), ('Budišov nad Budišovkou', 'Suchdol nad Odrou'),
    # S6 through trains and shorts, S8 variants (inventory stretches as the merged stations show them)
    ('Ostrava střed', 'Ostrava hl. n.'), ('Ostrava hl. n.', 'Ostrava střed'),
    ('Frýdek-Místek', 'Frýdlant nad Ostravicí'), ('Ostrava hl. n.', 'Frýdek-Místek'), ('Frýdek-Místek', 'Ostrava hl. n.'),
    ('Frýdlant nad Ostravicí', FR), (FR, 'Frýdlant nad Ostravicí'), (FR, FRM), (FRM, FR),
    ('Veřovice', 'Ostrava hl. n.'), ('Ostrava hl. n.', 'Veřovice'), ('Štramberk', 'Ostrava hl. n.'), ('Ostrava hl. n.', 'Štramberk'),
    ('Veřovice', 'Kopřivnice zastávka'), ('Veřovice', 'Skotnice'), ('Skotnice', 'Veřovice'),
    ('Ostrava hl. n.', 'Sedlnice'), ('Sedlnice', 'Ostrava hl. n.'),
}
NOT_MODELLED = [
    '<b>S6 through trains Ostrava – Frenštát / Valašské Meziříčí:</b> in the evening peak and early morning; in the game they change at Frýdlant.',
    '<b>S6 short trains:</b> Ostrava hl. n. – Frýdek-Místek (one each way) and the early trains from Frýdek-Místek to Frenštát / Valašské Meziříčí.',
    '<b>S8 variants:</b> Ostrava střed – Štramberk, Studénka – Veřovice / Štramberk, Veřovice – Kopřivnice zastávka, and the early and late trains between Bohumín and Veřovice / Štramberk.',
    '<b>S33 Suchdol nad Odrou – Odry:</b> evening shorts (18:08, back 18:39).',
]
SHARED = {
    A_FR: [
        'S6 runs Ostrava – Frýdlant every 30 min. At Frýdlant the two branches leave every hour each: to Valašské Meziříčí at :21 and to Frenštát město at :51; S5 to Ostravice at :18.',
    ],
    A_KO: ['S8 shares Ostrava-Svinov – Studénka with S4 and the long-distance trains, then has the Kopřivnice line to itself.'],
    A_SU: [
        'S32, S33 and S34 leave Suchdol nad Odrou in three directions; S31 leaves Studénka for Bílovec.',
        'S33 and S33 Budišov meet at Vítkov.',
    ],
}
INV = {'8005', '8006', '8008', '8031', '8032', '8033', '8034'}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, along=True, inv_svcs=INV, shared=SHARED, not_modelled=NOT_MODELLED)

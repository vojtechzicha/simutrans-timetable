"""JR2027 part: ODIS trains around Ostrava, Havířov, Karviná, Český Těšín and Třinec (Trains ODIS sheet).

New design (2 Dec 2026) with ../rail-design-rules.md on JR2027, workdays Mon–Fri 11–15 Jan 2027. ODIS lines are CIS
line numbers 80NN (S NN) and 8061 (R61); the save's labels match (Os320 [S2], Os323 [S6] …).
Lines: S1 Svinov – Kunčice, S2 Opava – Ostrava – Český Těšín – Mosty u Jablunkova, S4 Petrovice – Bohumín – Ostrava –
Mošnov airport, S7 Frýdek-Místek – Český Těšín – Ostrava-Svinov, S9 Ostrava-Svinov – Český Těšín – Návsí, S21 Český
Těšín – Cieszyn, and the unnumbered ODIS shuttle Bohumín – Chałupki.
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

A_OV = 'Ostrava – Havířov – Český Těšín – Třinec'
A_KA = 'Bohumín – Karviná and the airport'
REV = 'reverses, the driver changes cabs'

LINES = [
    {
        'id': 'o-s2', 'name': 'S2', 'area': A_OV, 'svc': '8002', 'every': 60,
        'rep_out': '3421', 'rep_in': '3430',
        'wait_points': {},
        'notes': [
            'Replaces the save’s Os320/1 and Os320/2 [S2] (Mosty – Ostrava-Svinov) and Os321/1 [S1,S9] (Český Těšín – Opava): since JR2027 S2 runs through from Opava to Mosty.',
            'Every hour from Opava východ at :43 and from Mosty u Jablunkova at :06, the real afternoon pattern.',
            'Every other real train runs one stop further, to Mosty u Jablunkova zastávka, and starts back from there; in the game every S2 turns at Mosty u Jablunkova.',
            'It stands 6–7 min at Ostrava-Svinov towards Český Těšín (real).',
            'Vehicles: type as in the save (Os320/1, Os320/2): ČD 471 CityElefant. Operator ČD.',
        ],
    },
    {
        'id': 'o-s9', 'name': 'S9', 'area': A_OV, 'svc': '8009', 'every': 60,
        'rep_out': '2873', 'rep_in': '2874',
        'wait_points': {},
        'notes': [
            'In the save the Návsí – Ostrava-Svinov trains are Sp321/2 [R61]; since JR2027 they are S9, hourly.',
            'Every hour from Ostrava-Svinov at :54 and from Návsí at :46/:47, the real pattern from 12:54 to 15:54. After that the real trains from Svinov end at Český Těšín (16:54, 17:54, 18:54).',
            'It stands 6 min at Český Těšín towards Ostrava (real).',
            'Vehicles: the save runs ČD 471 CityElefant (Sp321/2); vagonweb lists ČD 650 RegioPanter on these trains (2026, Os 2873). Operator ČD.',
        ],
    },
    {
        'id': 'o-s7', 'name': 'S7', 'area': A_OV, 'svc': '8007', 'every': 60,
        'rep_out': '2918', 'rep_in': '2923',
        'wait_points': {('out', 'Český Těšín'): REV, ('in', 'Český Těšín'): REV},
        'notes': [
            'In the save as Os322/2 [S7] Frýdek-Místek – Český Těšín; since JR2027 it runs on to Ostrava-Svinov.',
            'Every hour from Frýdek-Místek at :09/:10 and from Ostrava-Svinov at :24. The trains reverse at Český Těšín, so it is timed both ways.',
            'Vehicles: type as in the save (Os322/2): ČD 814 RegioNova. Operator ČD.',
        ],
    },
    {
        'id': 'o-s21', 'name': 'S21', 'area': A_OV, 'svc': '8021', 'every': 60, 'min_turn': 5,
        'rep_out': '12866', 'rep_in': '12867',
        'wait_points': {},
        'notes': [
            'Replaces the save’s Os322/1 [S7] Frýdek-Místek – Cieszyn: since JR2027 Cieszyn has its own shuttle.',
            'Every hour from Český Těšín at :51 and from Cieszyn at :05: one train, 9 min at Cieszyn, the real minutes.',
            'Operators: ČD and Koleje Śląskie, alternating trains.',
            'Vehicles: type as in the save (Os322/1): ČD 814 RegioNova. Operators ČD and Koleje Śląskie.',
        ],
    },
    {
        'id': 'o-s1', 'name': 'S1', 'area': A_OV, 'svc': '8001', 'every': 60,
        'rep_out': '12851', 'rep_in': '12854',
        'wait_points': {},
        'notes': [
            'In the save as Os3211/2 [S9]: since JR2027 the Kunčice shuttle is S1.',
            'Every hour from Ostrava-Svinov at :24 and from Ostrava-Kunčice at :28, via Ostrava-Vítkovice.',
            'Vehicles: type as in the save (Os3211/2): ČD 814 RegioNova. Operator ČD.',
        ],
    },
    {
        'id': 'o-s4', 'name': 'S4', 'area': A_KA, 'svc': '8004', 'every': 120,
        'rep_out': '3008', 'rep_in': '3002',
        'extra_real': {'out': ['3042'], 'in': ['3045']},  # start / end at Karviná hl. n.
        'wait_points': {},
        'notes': [
            'Every 2 h from Petrovice u Karviné at S:20 and from Mošnov, Ostrava Airport at S:27, via Karviná, Bohumín, Ostrava hl. n., Ostrava-Svinov and Studénka.',
            'Some real trains start or end at Karviná hl. n. instead of Petrovice (12:37 out, 18:28 back).',
            'Vehicles: type as in the save (Os271/3): ČD 650 RegioPanter. Operator ČD.',
        ],
    },
    {
        'id': 'o-chal', 'name': 'Bohumín – Chałupki', 'area': A_KA, 'svc': None, 'every': 120,
        'rep_out': '2958', 'rep_in': '2961',
        'wait_points': {},
        'notes': [
            'The cross-border shuttle (ODIS, no line number), one train. The real afternoon trains are not evenly spaced: from Bohumín 12:52, 14:47, 16:31, 18:53, 20:52; from Chałupki 13:58, 16:13, 18:03, 19:58. The game runs every 2 h on the 14:47 and the 16:13; the other trains move by up to 16 min.',
            'Vehicles: no line in the save yet; Koleje Śląskie 31WE Impuls on the planned trains (vagonweb 2027, Os 2958), ČD on others.',
        ],
        'inv_svcs': {None},
    },
]

LISTED = {
    # S2 one stop past Mosty u Jablunkova; Opava – Svinov / Návsí – Český Těšín shorts
    ('Mosty u Jablunkova', 'Mosty u Jablunkova zastávka'), ('Mosty u Jablunkova zastávka', 'Mosty u Jablunkova'),
    ('Ostrava-Svinov', 'Český Těšín'), ('Český Těšín', 'Ostrava-Svinov'),
    ('Návsí', 'Český Těšín'), ('Český Těšín', 'Návsí'),
    ('Frýdek-Místek', 'Hnojník'), ('Hnojník', 'Frýdek-Místek'),
    ('Bohumín', 'Chałupki'), ('Chałupki', 'Bohumín'),
    # S2 / S9 trains off the pattern (shorts, evening and early variants)
    ('Mosty u Jablunkova', 'Ostrava-Svinov'), ('Ostrava-Svinov', 'Mosty u Jablunkova'),
    ('Ostrava-Svinov', 'Opava východ'), ('Opava východ', 'Ostrava-Svinov'),
    ('Havířov střed', 'Opava východ'), ('Opava východ', 'Havířov střed'),
    ('Havířov střed', 'Ostrava-Svinov'), ('Ostrava-Svinov', 'Havířov střed'),
    ('Opava východ', 'Český Těšín'), ('Třinec centrum', 'Ostrava-Svinov'),
    ('Frýdek-Místek', 'Český Těšín'), ('Český Těšín', 'Frýdek-Místek'),
    # S3 / S4 through trains Petrovice – Bohumín – Ostrava – Studénka – Suchdol / Hranice, and S7 2971 Bohumín – Návsí
    ('Ostrava hl. n.', 'Ostrava-Svinov'), ('Ostrava-Svinov', 'Ostrava hl. n.'),
    ('Karviná hl. n.', 'Ostrava-Svinov'), ('Ostrava-Svinov', 'Karviná hl. n.'),
    ('Petrovice u Karviné', 'Studénka'), ('Petrovice u Karviné', 'Ostrava-Svinov'),
    ('Ostrava hl. n.', 'Studénka'), ('Dětmarovice', 'Ostrava-Svinov'),
    ('Bohumín', 'Český Těšín'), ('Bohumín', 'Karviná hl. n.'),
    ('Karviná hl. n.', 'Mošnov, Ostrava Airport'), ('Mošnov, Ostrava Airport', 'Karviná hl. n.'),
}
NOT_MODELLED = [
    '<b>S9 to Český Těšín only:</b> after 16:00 the real trains from Ostrava-Svinov end at Český Těšín (16:54, 17:54, 18:54) and start back from there (18:17, 19:17).',
    '<b>S2 to Mosty u Jablunkova zastávka:</b> every other train runs one stop further and starts back from there.',
    '<b>S7 Frýdek-Místek – Hnojník:</b> one short pair (14:34, back 15:02). <b>S7 Frýdek-Místek – Český Těšín (– Cieszyn):</b> three morning and evening short trains each way. <b>Bohumín – Karviná – Český Těšín – Návsí:</b> one S7 train, Bohumín 13:45.',
    '<b>S2 off the pattern:</b> early and late trains that start or end at Ostrava-Svinov, Havířov střed, Třinec centrum or Český Těšín, and one train each way that runs on to or from Hranice na Moravě.',
    '<b>S3 / S4 through trains:</b> about every 2–4 h a train runs Petrovice u Karviné – Karviná – Bohumín – Ostrava – Studénka – Suchdol nad Odrou / Hranice na Moravě (S4 then S3, e.g. Petrovice 14:15 → Hranice 15:37, Hranice 16:18 → Bohumín 17:47, Bohumín 18:12 → Suchdol 18:56). Their stations are served by S4 and by the S3 shuttle Studénka – Hranice. The save’s Os271/1 [S3,S4] Petrovice – Suchdol has no line on this sheet.',
    '<b>Through trains of other lines on Bohumín – Chałupki:</b> long-distance trains (Ex, EC, Polish trains); they are on the long-distance sheet.',
]
SHARED = {
    A_OV: [
        'S2 and S9 share Ostrava-Svinov – Havířov – Český Těšín – Třinec – Návsí and run every hour each. S7 joins them between Ostrava-Svinov and Český Těšín.',
        'S1 links Ostrava-Svinov and Ostrava-Kunčice via Vítkovice without calling at Ostrava hl. n.',
    ],
    A_KA: [
        'S4 is the only regular train Karviná – Bohumín – Ostrava – Mošnov airport; Bohumín – Chałupki is a shuttle of its own.',
    ],
}
INV = {'8001', '8002', '8004', '8007', '8009', '8021'}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, along=True, inv_svcs=INV, shared=SHARED, not_modelled=NOT_MODELLED)

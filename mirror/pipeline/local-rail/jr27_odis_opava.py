"""JR2027 part: ODIS trains around Opava, Krnov, Hlučín and Studénka – Hranice (Trains ODIS sheet).

New design (2 Dec 2026) with ../rail-design-rules.md on JR2027, workdays Mon–Fri 11–15 Jan 2027.
Lines: R61 Ostrava-Svinov – Opava – Krnov, S10 Opava – Krnov, S11 Opava – Hlučín, S12 Kravaře – Chuchelná,
S13 Opava – Hradec nad Moravicí, S19 Krnov – Bruntál cut at Valšov (the save has no station beyond it), and the S3
shuttle Studénka – Hranice na Moravě.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.CATS.update({'84': 'Os', '122': 'Sp'})

# S11 and S12 are replaced by buses for the whole of JR2027 (ČD works timetable cz-k317-2027vyluka01: 13 Dec 2026 –
# 11 Dec 2027, except 22 – 25 Jul). Hourly; minutes from the PDF (Opava :42 out, Hlučín :22 / Chuchelná :29 back).
def _m(h, m):
    return h * 60 + m


NAD11_OUT = [('Opava východ', None, _m(14, 42)), ('Opava zastávka', _m(14, 47), _m(14, 47)), ('Malé Hoštice', _m(14, 53), _m(14, 53)),
             ('Velké Hoštice', _m(14, 56), _m(14, 56)), ('Kravaře ve Slezsku', _m(15, 1), _m(15, 2)), ('Kravaře-Kouty', _m(15, 6), _m(15, 6)),
             ('Dolní Benešov-Zábřeh', _m(15, 10), _m(15, 10)), ('Dolní Benešov, kaple', _m(15, 12), _m(15, 12)),
             ('Dolní Benešov', _m(15, 15), _m(15, 15)), ('Kozmice', _m(15, 19), _m(15, 19)), ('Hlučín, autobusové nádraží', _m(15, 24), _m(15, 24)),
             ('Hlučín', _m(15, 28), None)]
NAD11_IN = [('Hlučín', None, _m(15, 22)), ('Hlučín, autobusové nádraží', _m(15, 26), _m(15, 26)), ('Kozmice', _m(15, 30), _m(15, 30)),
            ('Dolní Benešov', _m(15, 35), _m(15, 35)), ('Dolní Benešov, kaple', _m(15, 37), _m(15, 37)),
            ('Dolní Benešov-Zábřeh', _m(15, 40), _m(15, 40)), ('Kravaře-Kouty', _m(15, 44), _m(15, 44)),
            ('Kravaře ve Slezsku', _m(15, 47), _m(15, 48)), ('Velké Hoštice', _m(15, 51), _m(15, 51)), ('Malé Hoštice', _m(15, 54), _m(15, 54)),
            ('Opava zastávka', _m(16, 1), _m(16, 1)), ('Opava východ', _m(16, 12), None)]
NAD12_OUT = NAD11_OUT[:5] + [('Štěpánkovice', _m(15, 6), _m(15, 6)), ('Bolatice', _m(15, 11), _m(15, 11)),
                             ('Bolatice, škola', _m(15, 14), _m(15, 14)), ('Chuchelná', _m(15, 20), None)]
NAD12_IN = [('Chuchelná', None, _m(15, 29)), ('Bolatice, škola', _m(15, 34), _m(15, 34)), ('Bolatice', _m(15, 37), _m(15, 37)),
            ('Štěpánkovice', _m(15, 42), _m(15, 42)), ('Kravaře ve Slezsku', _m(15, 47), _m(15, 48))] + NAD11_IN[8:]
_load = base.load


def load():
    by_num, wd = _load()
    for num, st in (('NAD S11 Opava 14:42', NAD11_OUT), ('NAD S11 Hlučín 15:22', NAD11_IN),
                    ('NAD S12 Opava 14:42', NAD12_OUT), ('NAD S12 Chuchelná 15:29', NAD12_IN)):
        by_num[num] = {'num': num, 'svc': 'NAD', 'all5': True, 'raw': [],
                       'stops': [{'name': n, 'arr': a, 'dep': d, 'req': False} for n, a, d in st]}
    return by_num, wd


base.load = load
AFTER = 'after the works'
base.FULL.update({'Nové Heřminovy z': 'Nové Heřminovy'})

A_OP = 'Opava – Krnov, Hlučín and Hradec nad Moravicí'
A_KR = 'Krnov – Bruntál'
A_ST = 'Studénka – Hranice na Moravě'

LINES = [
    {
        'id': 'o-r61', 'name': 'R61', 'area': A_OP, 'svc': '8061', 'every': 120,
        'rep_out': '1614', 'rep_in': '1617',
        'wait_points': {},
        'notes': [
            'In the save R61 is Sp321/1 Návsí – Opava východ; since JR2027 R61 runs Ostrava-Svinov – Opava – Krnov.',
            'Every 2 h from Ostrava-Svinov at L:14 and from Krnov at L:44 (Sp trains). With S10 it gives Opava – Krnov a train every hour.',
            'Vehicles: type as in the save (Sp321/1): ČD 471 CityElefant. Operator ČD.',
        ],
    },
    {
        'id': 'o-s10', 'name': 'S10', 'area': A_OP, 'svc': '8010', 'every': 120,
        'rep_out': '3468', 'rep_in': '3473',
        'wait_points': {},
        'notes': [
            'Every 2 h from Opava východ at S:55 and from Krnov at S:30, in the hours between the R61 trains.',
            'Vehicles: type as in the save (Os310/2): ČD 843 with an 842-series trailer. Operator ČD.',
        ],
    },
    {
        'id': 'o-s11', 'name': 'S11', 'area': A_OP, 'svc': '8011', 'every': 60, 'temporary': AFTER,
        'rep_out': '13423', 'rep_in': '13422',
        'wait_points': {},
        'notes': [
            'In JR2027 these trains do not run: buses replace them all year (13 December 2026 – 11 December 2027, except 22–25 July). Build the bus line S11 NAD / S12 NAD below; these are the train values for after the works.',
            'Every hour from Opava východ at :40 and from Hlučín at :29.',
            'Vehicles: the save’s Os317/1 has no train yet; operator ČD.',
        ],
    },
    {
        'id': 'o-s12', 'name': 'S12', 'area': A_OP, 'svc': '8012', 'every': 60, 'min_turn': 5, 'temporary': AFTER,
        'rep_out': '13473', 'rep_in': '13472',
        'wait_points': {},
        'notes': [
            'In JR2027 these trains do not run: buses replace them all year (13 December 2026 – 11 December 2027, except 22–25 July). Build the bus line S11 NAD / S12 NAD below; these are the train values for after the works.',
            'Every hour from Kravaře ve Slezsku at :58 and from Chuchelná at :35: one train.',
            'Vehicles: the save’s Os317/2 has no train yet; operator ČD.',
        ],
    },
    {
        'id': 'o-s11n', 'name': 'S11 NAD', 'area': A_OP, 'svc': 'NAD', 'every': 60,
        'rep_out': 'NAD S11 Opava 14:42', 'rep_in': 'NAD S11 Hlučín 15:22',
        'wait_points': {},
        'notes': [
            'Replacement buses for S11 all through JR2027: every hour from Opava východ at :42 and from Hlučín at :22, via the stations and bus stops in the villages (Dolní Benešov, kaple; Hlučín, autobusové nádraží).',
            'Vehicles: a regional bus; the operator is not published.',
        ],
    },
    {
        'id': 'o-s12n', 'name': 'S12 NAD', 'area': A_OP, 'svc': 'NAD', 'every': 60, 'min_turn': 5,
        'rep_out': 'NAD S12 Opava 14:42', 'rep_in': 'NAD S12 Chuchelná 15:29',
        'wait_points': {},
        'notes': [
            'Replacement buses for S12 all through JR2027. They run through from Opava východ (:42, with the S11 bus as far as Kravaře) to Chuchelná, and back from Chuchelná at :29.',
            'Vehicles: a regional bus; the operator is not published.',
        ],
    },
    {
        'id': 'o-s13', 'name': 'S13', 'area': A_OP, 'svc': '8013', 'every': 60, 'min_turn': 5,
        'rep_out': '23474', 'rep_in': '23475',
        'wait_points': {},
        'notes': [
            'Every hour from Opava východ at :39 and from Hradec nad Moravicí at :08: one train.',
            'Vehicles: type as in the save (Os315): ČD 814 RegioNova. Operator ČD.',
        ],
    },
    {
        'id': 'o-s19', 'name': 'S19', 'area': A_KR, 'svc': '8019', 'every': 120,
        'legs': [{'cut': ('3524', 'Krnov', 'Valšov')}, {'cut': ('3525', 'Valšov', 'Krnov')}],
        'cut_at': ['Valšov'],
        'wait_points': {},
        'notes': [
            'Replaces the save’s Os310/1 [S10,S19] Opava – Valšov: since JR2027 S19 starts at Krnov and S10 turns there.',
            'The real S19 runs Krnov – Bruntál – Valšov – Rýmařov every 2 h. The game has no track beyond Valšov, so the line ends there at the real minutes.',
            'Every 2 h from Krnov at S:17 and from Valšov at L:00 (the real minute of the Rýmařov train there). It stands 2 h at Valšov, in place of the run to Rýmařov and back, so it keeps the real 2 trains.',
            'Vehicles: type as in the save (Os310/1): ČD 843 + 814 RegioNova. Operator ČD.',
        ],
    },
    {
        'id': 'o-s17', 'name': 'S17', 'area': A_KR, 'svc': '8017', 'every': 120,
        'legs': [{'cut': ('13510', 'Milotice nad Opavou', 'Nové Heřminovy')}, {'cut': ('13515', 'Nové Heřminovy', 'Milotice nad Opavou')}],
        'cut_at': ['Nové Heřminovy'],
        'wait_points': {},
        'notes': [
            'The real S17 runs Milotice nad Opavou – Vrbno pod Pradědem about every 2 h (GW Train Regio). The game has a station only at Nové Heřminovy beyond Milotice, so the line ends there at the real minutes: from Milotice at L:22, from Nové Heřminovy at S:29.',
            'It stands an hour at Nové Heřminovy, in place of the run to Vrbno and back: one train, as in reality.',
            'Vehicles: the save’s Os313 has no train yet; operator GW Train Regio.',
        ],
    },
    {
        'id': 'o-s3', 'name': 'S3', 'area': A_ST, 'svc': '8003', 'every': 120,
        'rep_out': '3314', 'rep_in': '3317',
        'wait_points': {},
        'notes': [
            'The Studénka – Suchdol nad Odrou – Hranice na Moravě shuttle: every 2 h from Studénka at S:13 and from Hranice at L:11, one train.',
            'Vehicles: type as in the save (Os271/2): ČD 650.2 RegioPanter. Operator ČD.',
        ],
    },
]

LISTED = {
    ('Ostrava-Svinov', 'Opava východ'), ('Opava východ', 'Ostrava-Svinov'), ('Opava východ', 'Krnov'), ('Krnov', 'Opava východ'),
    ('Krnov', 'Valšov'), ('Valšov', 'Krnov'), ('Krnov', 'Bruntál'), ('Bruntál', 'Krnov'),
    ('Studénka', 'Suchdol nad Odrou'), ('Suchdol nad Odrou', 'Studénka'), ('Suchdol nad Odrou', 'Hranice na Moravě'),
    ('Hranice na Moravě', 'Suchdol nad Odrou'),
    ('Milotice nad Opavou', 'Nové Heřminovy'), ('Nové Heřminovy', 'Milotice nad Opavou'),
    ('Ostrava-Svinov', 'Štítina'), ('Dolní Benešov', 'Opava východ'), ('Kravaře ve Slezsku', 'Opava východ'), ('Valšov', 'Bruntál'), ('Bruntál', 'Valšov'),
}
NOT_MODELLED = [
    '<b>R61 Ostrava-Svinov – Opava východ only:</b> a few real Sp trains turn at Opava (e.g. Svinov 13:14), and one evening train from Ostrava hl. n.',
    '<b>S11 from Dolní Benešov:</b> one early train starts there instead of Hlučín.',
    '<b>S10 off the pattern:</b> the extra Opava 13:40 to Krnov.',
    '<b>S19 Valšov – Rýmařov:</b> no track in the game beyond Valšov. Also the S19 trains Krnov – Bruntál only, and the Bruntál – Moravský Beroun trains (morning and evening).',
    '<b>S3 Suchdol nad Odrou – Hranice short trains and the through trains to Ostrava / Bohumín:</b> see the Ostrava part.',
    '<b>Opava východ – Svobodné Heřmanice:</b> a private tourist line with no workday trains.',
    '<b>Short engineering works:</b> 14–15 December 2026 (Ostrava – Bohumín – Petrovice, Ostrava – Studénka – Veřovice: S4, S8) and 14–18 December 2026 (Frenštát – Valašské Meziříčí: S6), a few hours a day; the regular timetable is modelled.',
    '<b>S17 Nové Heřminovy – Vrbno pod Pradědem, S15 Krnov – Jindřichov ve Slezsku – Jeseník, S16 Třemešná ve Slezsku – Osoblaha:</b> no stations in the game beyond Nové Heřminovy and Krnov, and none on the Osoblaha line.',
    '<b>S18 Bruntál – Malá Morávka:</b> weekend trains only.',
]
SHARED = {
    A_OP: [
        'Opava východ – Krnov has a train every hour: R61 in odd hours, S10 in even hours.',
        'S13 Opava – Hradec nad Moravicí is a shuttle of its own.',
        'All through JR2027 buses replace S11 and S12: S11 NAD and S12 NAD both leave Opava východ at :42 (one to Hlučín, one to Chuchelná) and run together to Kravaře ve Slezsku. The S11 and S12 train cards are for after the works and are not in the totals.',
    ],
    A_KR: ['S19 runs on the Krnov – Bruntál line, which R27 (long-distance sheet) shares as far as Valšov; S17 leaves it at Milotice nad Opavou.'],
    A_ST: ['S3 shares Studénka – Hranice with the long-distance R8 and Ex trains.'],
}
INV = {'8003', '8010', '8011', '8012', '8013', '8017', '8019', '8061'}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, along=True, inv_svcs=INV, shared=SHARED, not_modelled=NOT_MODELLED)

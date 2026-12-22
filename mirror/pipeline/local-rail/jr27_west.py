"""JR2027 part: the PID lines west and south-west of Praha (S7, S7 Řevnice, S76 Liteňka, S6, S65, S70, Os Hořovice –
Rokycany, S60, Os Březnice – Čimelice) and S20 Kolín – Čáslav – Havlíčkův Brod. On the Trains PID sheet
(build_trains.py pid). R16, R26 and Ex6 are on the long-distance sheet.

From build_beroun.py (10 – 15 Oct 2026, S65 works 1 Dec 2026). JR2027 (11–15 Jan 2027) against JR2026:
- The Praha-Smíchov works are over: S6 runs from Praha-Smíchov (the 2026 final state); its Zlíchov card is gone.
- S65 regular timetable: Praha-Smíchov :00 → Rudná u Prahy :47, back :10 → Smíchov :52 (the December works minutes
  became the annual ones, Smíchov :55 → :52). The hourly Smíchov :24 trains are S54 and S65 Hostivice (S5 part).
- S76: Zadní Třebaň S:33 (was :32); the Všeradice crossing now holds the train to Lochovice (:54 – :56), so Všeradice
  is timed both ways.
- S20: Kolín :36 (was :34); S20 Čáslav back on Os 5956 (Čáslav L:03, was S:58).
- Track ends Rokycany, Blatná and Čimelice unchanged.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

SM, ZC = 'Praha-Smíchov', 'Praha-Zličín'
LOCAL = {'1007', '1006', '1065', '1076', '1070', '3202', '1060', '3160', '3166'}
IMP = 'important station'
REV = 'reverses, the driver changes cabs'
A_S7 = 'S7 Praha – Beroun and Liteňka'
A_SM = 'Praha-Smíchov – Rudná / Nučice / Beroun'
A_PL = 'Beroun – Rokycany'
A_PB = 'Příbram line'
A_KH = 'Kolín – Čáslav – Havlíčkův Brod'

LINES = [
    {
        'id': 's7', 'name': 'S7', 'area': A_S7, 'svc': '1007', 'every': 30,
        'rep_out': '8848', 'rep_in': '8853', 'turns': [9, 8],
        'wait_points': {},
        'notes': [
            'Every 30 min from Praha hl. n. at :16 and :46 and from Beroun at :15 and :45.',
            'Turns: 9 min at Beroun, 8 min at Praha hl. n. (real minutes).',
            'Vehicles: ČD 471 CityElefant, often two units.',
        ],
    },
    {
        'id': 's7r', 'name': 'S7 Řevnice', 'area': A_S7, 'svc': '1007', 'every': 30,
        'rep_out': '9950', 'rep_in': '9953',
        'wait_points': {},
        'notes': [
            'The peak S7 trains Praha-Smíchov – Řevnice: from Smíchov :04 and :34, from Řevnice :13 and :43. With S7, Praha-Smíchov – Řevnice has a train every 15 min.',
            'Its own line: these trains are a ČD 162 with double-deck push-pull coaches, S7 runs CityElefants.',
        ],
    },
    {
        'id': 's76', 'name': 'S76 Liteňka', 'area': A_S7, 'svc': '1076', 'every': 120,
        'rep_out': '27720', 'rep_in': '27723',
        'wait_points': {('out', 'Liteň'): REV, ('in', 'Liteň'): REV,
                        ('out', 'Všeradice'): 'crossing with the train to Zadní Třebaň',
                        ('in', 'Všeradice'): 'crossing with the train to Lochovice'},
        'notes': [
            'Every 2 h from Zadní Třebaň at S:33 and from Lochovice at S:35.',
            'Single track: the two trains cross at Všeradice, timed both ways. The trains reverse at Liteň, timed both ways.',
            'Turns: 1 h 18 min at Lochovice and 1 h 13 min at Zadní Třebaň (real minutes).',
            'Vehicles: 814 RegioNova.',
        ],
    },
    {
        'id': 's6', 'name': 'S6', 'area': A_SM, 'svc': '1006', 'every': 60,
        'legs': ['19916', '19923', '19966', '19967'], 'terminal': [SM],
        'inv_svcs': {'1006'},
        'turns': [10, 5, 10, 5],  # Smíchov: in :11 → out :16, in :41 → out :46
        'wait_points': {},
        'notes': [
            'One line for the Beroun and the Nučice trains, as the real units run: every hour from Praha-Smíchov at :46 to Beroun and at :16 to Nučice zastávka; back from Beroun at :22 and from Nučice at :11.',
            'Turns: 5 min at Smíchov each time (the train in from Beroun leaves for Nučice, and back). Praha-Smíchov is stop type terminal.',
            'Vehicles: 847 RegioFox.',
        ],
    },
    {
        'id': 's65', 'name': 'S65', 'area': A_SM, 'svc': '1065', 'every': 60,
        'rep_out': '25920', 'rep_in': '25921', 'terminal': [SM],
        'turns': [10, 7],  # Rudná 23 min; Praha-Smíchov in :52½ → out :00 (the real turn)
        'inv_svcs': {'1065'},
        'wait_points': {},
        'notes': [
            'Praha-Smíchov – Praha-Zličín – Hostivice (reverses) – Rudná u Prahy: every hour from Smíchov at :00 and from Rudná at :10.',
            'Turns: 23 min at Rudná, 8 min at Smíchov (real minutes). The hourly Smíchov :24 trains are S54 and S65 Hostivice.',
            'Vehicles: 810.',
        ],
    },
    {
        'id': 's70', 'name': 'S70', 'area': A_PL, 'svc': ['1070', '3202'], 'every': 120,
        'legs': [{'cut': ('7820', 'Beroun', 'Rokycany')}, {'cut': ('7823', 'Rokycany', 'Beroun')}],
        'turns': [10, 10], 'cut_at': ['Rokycany'],
        'wait_points': {('out', 'Hořovice'): 'Ex36 overtakes', ('in', 'Hořovice'): 'Ex36 overtakes'},
        'notes': [
            'Beroun – Zdice – Hořovice – Rokycany, where the game\'s track ends (the real trains run on to Plzeň).',
            'Hořovice is timed both ways: Ex36 overtakes there.',
            'Vehicles: ČD 650 RegioPanter.',
        ],
    },
    {
        'id': 'p170h', 'name': 'Os Hořovice – Rokycany', 'area': A_PL, 'svc': ['3202', '1070'], 'every': 120,
        'legs': [{'cut': ('7818', 'Hořovice', 'Rokycany')}, {'cut': ('7825', 'Rokycany', 'Hořovice')}],
        'turns': [10, 10], 'cut_at': ['Rokycany'],
        'wait_points': {},
        'notes': [
            'What is left in the game of the Os Hořovice – Plzeň chain: Hořovice – Rokycany in the hours between S70.',
            'Vehicles: ČD 650 RegioPanter.',
        ],
    },
    {
        'id': 's60', 'name': 'S60', 'area': A_PB, 'svc': ['1060', '3160'], 'every': 120,
        'rep_out': '7914', 'rep_in': '7913', 'turns': [10, 8], 'cut_at': ['Blatná'],
        'wait_points': {('out', 'Příbram'): IMP, ('in', 'Příbram'): IMP},
        'notes': [
            'Beroun – Zdice – Příbram – Březnice – Blatná, where the game\'s track ends (about half the real trains run on to Strakonice).',
            'Příbram is timed both ways.',
            'Vehicles: 814 RegioNova.',
        ],
    },
    {
        'id': 'p200', 'name': 'Os Březnice – Čimelice', 'area': A_PB, 'svc': '3166', 'every': 120,
        'legs': [{'cut': ('7954', 'Březnice', 'Čimelice')}, {'cut': ('7955', 'Čimelice', 'Březnice')}],
        'turns': [10, 10], 'cut_at': ['Čimelice'],
        'wait_points': {},
        'notes': [
            'Březnice – Čimelice, where the game\'s track ends (the real trains run on via Písek to Protivín).',
            'Vehicles: 814 RegioNova.',
        ],
    },
    {
        'id': 's20', 'name': 'S20', 'area': A_KH, 'svc': ['1020', None], 'every': 120, 'inv_svcs': {'1020', None},
        'rep_out': '5919', 'rep_in': '5922', 'turns': [10, 10],
        'wait_points': {('out', 'Čáslav'): IMP, ('in', 'Čáslav'): IMP},
        'notes': [
            'Kolín – Kutná Hora – Čáslav – Světlá nad Sázavou – Havlíčkův Brod: every 2 h from Kolín at S:36 and from Havlíčkův Brod at L:06. Čáslav is timed both ways.',
            'Vehicles: ČD 650.2 RegioPanter.',
        ],
    },
    {
        'id': 's20c', 'name': 'S20 Čáslav', 'area': A_KH, 'svc': '1020', 'every': 120, 'inv_svcs': {'1020', None},
        'rep_out': '5921', 'rep_in': '5956', 'turns': [10, 10],
        'wait_points': {},
        'notes': [
            'The S20 trains that end at Čáslav, in the odd hours: from Kolín at L:36 and from Čáslav at L:03. With S20, Kolín – Čáslav has a train every hour.',
            'Vehicles: ČD 650.2 RegioPanter.',
        ],
    },
]

LISTED = {
    ('Praha-Radotín', SM), (SM, 'Praha-Radotín'), ('Praha hl. n.', 'Praha-Radotín'),
    ('Řevnice', 'Praha hl. n.'), ('Praha hl. n.', 'Řevnice'), ('Beroun', 'Zadní Třebaň'),
    ('Zadní Třebaň', 'Liteň'), ('Liteň', 'Zadní Třebaň'), ('Beroun', 'Beroun-Závodí'),
    (SM, 'Hostivice'), ('Hostivice', SM), (ZC, 'Hostivice'), ('Hostivice', ZC),
    (ZC, 'Rudná u Prahy'), ('Rudná u Prahy', 'Hostivice'),
    ('Beroun', 'Zdice'), ('Zdice', 'Beroun'),
    ('Zdice', 'Blatná'), ('Blatná', 'Zdice'), ('Beroun', 'Březnice'), ('Březnice', 'Zdice'),
    ('Kolín', 'Kutná Hora hl. n.'), ('Kutná Hora hl. n.', 'Kolín'), ('Čáslav', 'Havlíčkův Brod'), ('Havlíčkův Brod', 'Čáslav'),
}
NOT_MODELLED = [
    '<b>Beyond the game\'s track ends:</b> Rokycany (S70 and the Hořovice Os really run on to Plzeň and Přeštice; Rokycany – Mirošov – Příkosice), Blatná (about half the S60 trains to Strakonice; Blatná – Nepomuk) and Čimelice (the Os via Písek to Protivín).',
    '<b>S7:</b> the late-morning and evening Praha hl. n. – Řevnice trains, the morning peak shorts Praha-Radotín → Praha-Smíchov, and single early and night trains.',
    '<b>S76 Liteňka:</b> the morning and evening shorts Zadní Třebaň – Liteň.',
    '<b>S65:</b> the early and late trains that start or end at Praha-Zličín or Hostivice.',
    '<b>S70 and Os Hořovice – Rokycany:</b> the early Beroun – Zdice train.',
    '<b>Březnice – Rožmitál pod Třemšínem:</b> no workday trains (summer weekends only).',
    '<b>S60:</b> the early trains from or to Zdice and the late Beroun – Březnice.',
    '<b>S20 and S20 Čáslav:</b> the morning and evening trains outside the 2-hour pattern (to Žďár nad Sázavou, Jihlava, Kutná Hora; the 13:36 to Havlíčkův Brod; the extra Havlíčkův Brod – Kolín trains).',
    '<b>On this track, other sheets:</b> R16, R26 and Ex6 (long-distance sheet); R9 and the Sp Praha – Kutná Hora on Kolín – Čáslav; the 235 trains Kolín – Kutná Hora; Čáslav – Třemošnice; Beroun – Rakovník (S75).',
]
SHARED = {
    A_S7: [
        'S7 and S7 Řevnice share Praha-Smíchov – Řevnice: a train every 15 min in the peak. S76 meets S7 at Zadní Třebaň.',
    ],
    A_SM: [
        'S6, S65, S54 and S65 Hostivice start at Praha-Smíchov: S6 at :16 and :46, S65 at :00, S54 / S65 Hostivice at :24.',
    ],
    A_PL: [
        'S70 and Os Hořovice – Rokycany share Hořovice – Rokycany in alternate hours. R16, Ex6 and Ex36 (long-distance sheet) use the same line to Rokycany.',
    ],
    A_PB: [
        'S60 runs Beroun – Příbram – Březnice – Blatná; at Březnice the Os to Čimelice connects. R26 (long-distance sheet) uses Praha – Příbram – Březnice – Čimelice.',
    ],
    A_KH: [
        'S20 and S20 Čáslav alternate hours on Kolín – Čáslav: from Kolín S:36 to Havlíčkův Brod, L:36 to Čáslav.',
    ],
}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, along=True, inv_svcs=LOCAL, shared=SHARED, not_modelled=NOT_MODELLED)

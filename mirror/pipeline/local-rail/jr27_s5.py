"""JR2027 part: the S5 family (S5 + S45, S45 shuttle, R45, S50), S54 and S65's Hostivice trains, the Rakovník lines
(S57 to Blatno, U12 to Most, Lužná – Jirkov, U13 Most – Žatec západ), the Kralupy lines (S40 Louny, S40, S44) and the
Straškov lines. On the Trains PID sheet (build_trains.py pid). R24 is on the long-distance sheet.

From build_s5.py (14 Oct 2026, corrected 25 Oct). JR2027 (11–15 Jan 2027) against JR2026:
- Masarykovo nádraží is open again from 13 Dec 2026: S5 + S45 and R45 start and end there again, on their annual
  minutes (S5 :30 / :19, R45 S:00 / L:53). The Bubny / Výstaviště adjustments of 2026 are gone.
- R45 turns in the real 7 min at Masarykovo (in L:53, out S:00) to stay one vehicle.
- S45 shuttle renumbered (17148 / 17149), Kladno L:44, Ostrovec S:04.
- S54 trains now start at Praha-Smíchov as S65 trains and reverse at Hostivice. The owner (2 Dec 2026): real trains,
  run through. Two lines on real pairs, alternate hours: S54 Noutonice (25960 / 25965, even hours) and S54 Středokluky
  (25958 / 25963, odd hours), 1 unit each, real turns. They replace the 2026 Hostivice circuit (s54) and the first
  JR2027 draft's split at Hostivice (s65h).
- Straškov circuit: Os 12314 → Os 12312 (Vraňany 14:40); the rest within 1 – 3 min.
Track ends unchanged: Blatno u Jesenice (S57), Most (U12).
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({'Kralupy n.V.': 'Kralupy nad Vltavou', 'Praha Masaryk. n.': 'Praha Masarykovo nádraží'})

INV = {'1005', '1045', '1145', '1050', '1054', '1040', '4040', '1144', '1044', '1057', None, '4012', '4013', '4014', '4021', '4022'}
IMP = 'important station'
REV = 'reverses, the driver changes cabs'
BL = 'Blatno u Jesenice'
PM, KO, KD, KR, HO = 'Praha Masarykovo nádraží', 'Kladno-Ostrovec', 'Kladno-Dubí', 'Kralupy nad Vltavou', 'Hostivice'
SM = 'Praha-Smíchov'
A_S5 = 'Praha – Kladno – Rakovník (S5 family) and S54'
A_RK = 'Rakovník lines'
A_KR = 'Kralupy nad Vltavou – Slaný – Louny and Velvary'
A_ST = 'Straškov lines'

LINES = [
    # --- S5 family ---------------------------------------------------------------------------------------------
    {
        'id': 's5', 'name': 'S5 + S45', 'area': A_S5, 'svc': ['1005', '1045'], 'every': 60,
        'rep_out': '9822', 'rep_in': '9829',
        'wait_points': {('out', 'Kladno'): IMP, ('in', 'Kladno'): IMP},
        'notes': [
            'S5 Praha – Kladno – Kladno-Ostrovec and S45 on to Kralupy nad Vltavou run as one train on workdays, every hour.',
            'Every hour from Praha Masarykovo nádraží at :30 (Kladno :23 – :25, Kralupy :04) and from Kralupy at :49 (Kladno :28 – :31, Masarykovo :19).',
            'Turns: 11 min at Masarykovo, 45 min at Kralupy (real minutes). Kladno is timed both ways.',
            'Vehicles: 814 RegioNova, usually two units.',
        ],
    },
    {
        'id': 's45', 'name': 'S45 Kladno-Ostrovec', 'area': A_S5, 'svc': '1045', 'every': 120,
        'rep_out': '17148', 'rep_in': '17149',
        'wait_points': {},
        'notes': [
            'The S45 shuttle Kladno – Kladno město – Kladno-Ostrovec: every 2 h from Kladno at L:44 and from Kladno-Ostrovec at S:04.',
            'Turns: 15 min at Kladno-Ostrovec, 1 h 33 min at Kladno (real minutes).',
            'Vehicles: 814 RegioNova.',
        ],
    },
    {
        'id': 'r45', 'name': 'R45', 'area': A_S5, 'svc': '1145', 'every': 120, 'inv_svcs': {'1145'},
        'rep_out': '1570', 'rep_in': '1577', 'turns': [10, 7],  # Masarykovo: in L:53, out S:00 (the real 7 min)
        'wait_points': {('out', 'Kladno'): IMP, ('in', 'Kladno'): IMP},
        'notes': [
            'Every 2 h from Praha Masarykovo nádraží at S:00 (Kladno S:41 – S:43, Kladno-Ostrovec S:49) and from Kladno-Ostrovec at L:06 (Kladno L:12 – L:14, Masarykovo L:53).',
            'Turns: 17 min at Kladno-Ostrovec and the real 7 min at Masarykovo, so one vehicle is enough.',
            'Vehicles: 814.2 RegioNova Trio, sometimes two units.',
        ],
    },
    {
        'id': 's50', 'name': 'S50', 'area': A_S5, 'svc': '1050', 'every': 120,
        'rep_out': '19708', 'rep_in': '19715',
        'wait_points': {},
        'notes': [
            'Kladno – Stochov – Lužná u Rakovníka – Rakovník: every 2 h from Kladno at S:45 and from Rakovník at S:09.',
            'Lužná u Rakovníka is timed towards Rakovník (6-min wait, the junction for Žatec).',
            'Turns: 27 min at Rakovník, 1 h 44 min at Kladno (real minutes; no S50 leaves Kladno in the odd hours).',
            'Vehicles: 814 RegioNova.',
        ],
    },
    {
        # the real through trains Praha-Smíchov – Hostivice (reverses) – Noutonice, same unit out and back
        'id': 's54', 'name': 'S54 Noutonice', 'area': A_S5, 'svc': ['1054', '1065'], 'every': 120, 'min_turn': 4,
        'rep_out': '25960', 'rep_in': '25965',
        'wait_points': {('out', HO): 'reverses, the driver changes cabs', ('in', HO): 'reverses, the driver changes cabs'},
        'notes': [
            'The real through trains: from Praha-Smíchov at S:24 (Os 25960, 18:24) via Praha-Zličín to Hostivice, where they reverse, and on via Středokluky to Noutonice; back from Noutonice at L:21 (Os 25965, 19:21) to Smíchov :17.',
            'Hostivice is timed both ways: the train stands there 5 min going out and 8 min coming back while the driver changes cabs.',
            'Turns: 5 min at Noutonice, 7 min at Praha-Smíchov (real minutes).',
            'Vehicles: 810.',
        ],
    },
    {
        'id': 's54s', 'name': 'S54 Středokluky', 'area': A_S5, 'svc': ['1054', '1065'], 'every': 120, 'min_turn': 4,
        'rep_out': '25958', 'rep_in': '25963',
        'wait_points': {('out', HO): 'reverses, the driver changes cabs; waits for S54 Noutonice coming back',
                        ('in', HO): 'reverses, the driver changes cabs'},
        'notes': [
            'The real through trains: from Praha-Smíchov at L:24 (Os 25958, 17:24) to Hostivice, where they reverse and wait 16 min for the train from Noutonice to clear the single track, then to Středokluky (:20); back from Středokluky at :29 (Os 25963, 18:29) to Smíchov :20.',
            'Turns: 9 min at Středokluky, 4 min at Praha-Smíchov (real minutes).',
            'With S54 Noutonice in the even hours, a train leaves Smíchov for Hostivice and beyond every hour at :24, as in the real afternoon peak (15:24 Noutonice, 17:24 and 19:24 Středokluky, 18:24 Noutonice).',
            'Vehicles: 810.',
        ],
    },
    # --- Rakovník lines --------------------------------------------------------------------------------------------
    {
        'id': 'p161', 'name': 'S57', 'area': A_RK, 'svc': ['1057', None], 'every': 60,
        'legs': [{'cut': ('16716', 'Rakovník', BL)}, '16773'], 'turns': [10, 8],  # Rakovník: in :40, out :48
        'cut_at': [BL],
        'wait_points': {('in', 'Oráčov'): 'crossing with the train to Blatno u Jesenice'},
        'notes': [
            'Rakovník – Jesenice – Blatno u Jesenice, where the game\'s track ends (many real trains run on to Žlutice or Bečov nad Teplou).',
            'One uniform hourly pattern on a real pair: from Rakovník at :48 and from Blatno at :53. The two cross at Oráčov every hour; the train to Rakovník is timed there.',
            'Turns: 20 min at Blatno, 8 min at Rakovník (with 10 min the line would need a third vehicle).',
            'Other pair that also crosses cleanly (at Pšovlky): Rakovník :31 / Blatno :26, also 2 vehicles, 21 min at Rakovník.',
            'Vehicles: 810 or 814 RegioNova.',
        ],
    },
    {
        'id': 'p126', 'name': 'U12', 'area': A_RK, 'svc': '4012', 'every': 60,
        'legs': ['6718', {'cut': ('6711', 'Most', 'Rakovník')}], 'turns': [10, 10],  # Most: in :53, out :03
        'cut_at': ['Most'],
        'wait_points': {('out', 'Louny'): REV, ('in', 'Louny'): REV,
                        ('out', 'Svojetín'): 'crossing with the train to Rakovník',
                        ('in', 'Svojetín'): 'crossing with the train to Most',
                        ('out', 'Hřivice'): 'crossing with the train to Rakovník',
                        ('in', 'Hřivice'): 'crossing with the train to Most'},
        'notes': [
            'Rakovník – Louny – Most, where the game\'s track ends (most real trains run on to Osek město). Die Länderbahn.',
            'One uniform hourly pattern on a real pair: from Rakovník at :09 and from Most at :03. They cross at Svojetín, Hřivice and Lenešice every hour.',
            'The trains reverse at Louny, so it is timed both ways.',
            'Turns: 10 min at Most, 25 min at Rakovník.',
            'Vehicles: Die Länderbahn 654 RegioShuttle.',
        ],
    },
    {
        'id': 'p124', 'name': 'Os Lužná – Jirkov', 'area': A_RK, 'svc': '4014', 'every': 120,
        'rep_out': '16806', 'rep_in': '16805', 'turns': [4, 10], 'cut_at': ['Lužná u Rakovníka'],
        'wait_points': {},
        'notes': [
            'Lužná u Rakovníka – Žatec – Chomutov – Jirkov (U14, Die Länderbahn): every 2 h from Lužná at S:22 and from Jirkov at S:01.',
            'Žatec is timed towards Jirkov (long stay).',
            'Turns: the real 4 min at Jirkov (with 10 min the line would need a third vehicle), 59 min at Lužná.',
            'Vehicles: Die Länderbahn 654 RegioShuttle.',
        ],
    },
    {
        'id': 'p123', 'name': 'U13', 'area': A_RK, 'svc': '4013', 'every': 60,
        'legs': ['6519', '6520'], 'turns': [5, 10],  # Žatec západ: in :25, out :30 (the real turn)
        'wait_points': {('out', 'Obrnice'): 'timing point, before the crossing at Volevčice',
                        ('in', 'Počerady'): 'timing point, before the crossing at Volevčice'},
        'notes': [
            'Most – Obrnice – Postoloprty – Žatec – Žatec západ in full (RegioJet ÚK): every hour from Most at :42 and from Žatec západ at :30.',
            'Single track: the trains cross at Volevčice at :57 every hour, so Volevčice needs a passing track. Obrnice (towards Žatec) and Počerady (towards Most) are timing points before it.',
            'Turns: the real 5 min at Žatec západ, 29 min at Most.',
            'Vehicles: RegioJet 654 RegioShuttle.',
        ],
    },
    # --- Kralupy -------------------------------------------------------------------------------------------------
    {
        'id': 's40l', 'name': 'S40 Louny', 'area': A_KR, 'svc': ['1040', '4040'], 'every': 120,
        'rep_out': '9710', 'rep_in': '9713',
        'wait_points': {('out', 'Slaný'): IMP, ('in', 'Slaný'): IMP},
        'notes': [
            'The S40 trains that run through to Louny: every 2 h from Kralupy nad Vltavou at L:55 and from Louny at S:37.',
            'Slaný is timed both ways. Single track: they cross the trains the other way at Kralupy nad Vltavou předměstí.',
            'Vehicles: 814 RegioNova out, 810 back (the real units do not shuttle, so S40 Louny and S40 stay separate lines).',
        ],
    },
    {
        'id': 's40', 'name': 'S40', 'area': A_KR, 'svc': '1040', 'every': 120,
        'rep_out': '9712', 'rep_in': '9711',
        'wait_points': {},
        'notes': [
            'Kralupy nad Vltavou – Podlešín – Slaný in the hours between the Louny trains: from Kralupy at S:54 and from Slaný at S:31.',
            'Single track: the two directions cross at Kralupy nad Vltavou předměstí, as the real trains do.',
            'Turns: 1 h 6 min at Slaný (the odd-hour slot back belongs to the Louny train), 1 h 52 min at Kralupy.',
            'Vehicles: 814 RegioNova.',
        ],
    },
    {
        'id': 's44', 'name': 'S44', 'area': A_KR, 'svc': '1044', 'every': 60,
        'rep_out': '20324', 'rep_in': '20327', 'turns': [4, 10],
        'wait_points': {},
        'notes': [
            'Kralupy nad Vltavou – Velvary: every hour from Kralupy at :26 and from Velvary at :49.',
            'Turns: the real 4 min at Velvary, 19 min at Kralupy: one vehicle.',
            'Vehicles: 810.',
        ],
    },
    # --- Straškov ------------------------------------------------------------------------------------------------
    {
        'id': 'p095', 'name': 'Os Vraňany – Straškov', 'area': A_ST, 'svc': '4022', 'every': 120, 'circuit': True,
        'legs': ['12312', '12325', '12338', '12339'], 'turns': [3, 5, 10, 10],
        'terminal': ['Vraňany'],
        'wait_points': {},
        'notes': [
            'Vraňany – Horní Beřkovice – Straškov (U22). One unit runs it alternately to Straškov (Vraňany S:40) and to Horní Beřkovice (Vraňany L:41), as in reality.',
            'Turns: the real 3 min at Straškov and 7 min at Vraňany, 25 min at Horní Beřkovice. Vraňany is stop type terminal.',
            'Vehicles: 841 RegioShuttle.',
        ],
    },
    {
        'id': 'p096', 'name': 'Os Roudnice – Bříza', 'area': A_ST, 'svc': '4021', 'every': 72,
        'rep_out': '19614', 'rep_in': '19619', 'turns': [3, 10],  # Bříza obec: in 14:42½, out 14:46 (the real turn)
        'wait_points': {},
        'notes': [
            'Roudnice nad Labem – Straškov – Bříza obec (U21) has no clock-face: one unit shuttles all day. In the game every 72 min (20 trains a day), from the real 14:15.',
            'Offset = (time − 60) mod 72. Turns: the real 4 min at Bříza obec, 10 min at Roudnice.',
            'Vehicles: 841 RegioShuttle.',
        ],
    },
]

LISTED = {
    ('Kladno', PM), (PM, KO), (KD, PM), ('Kladno', KR), (PM, 'Kladno'), (PM, KD), (KD, 'Kladno'),
    (HO, PM), (PM, HO), (KR, 'Brandýsek'), (KR, 'Kladno'), ('Kladno', KD),
    ('Rakovník', 'Lužná u Rakovníka'), ('Lužná u Rakovníka', 'Rakovník'), ('Rakovník západ', 'Rakovník'),
    ('Rakovník', 'Rakovník západ'), ('Rakovník', 'Jesenice'), ('Jesenice', 'Rakovník'),
    ('Louny město', 'Osek město'), ('Rakovník', 'Most'), ('Osek město', 'Louny město'), ('Louny', 'Rakovník'),
    ('Most', 'Rakovník'), ('Most', 'Louny město'), ('Most', 'Hřivice'), ('Hřivice', 'Osek město'), ('Hřivice', 'Most'),
    ('Louny město', 'Most'), ('Most', 'Louny'), ('Rakovník', 'Louny'), ('Osek město', 'Louny'), ('Louny', 'Most'), ('Most', 'Osek město'),
    ('Most', 'Žatec západ'), ('Žatec západ', 'Most'), ('Most', 'Obrnice'), ('Obrnice', 'Most'),
    ('Jirkov', 'Žatec'), ('Žatec', 'Jirkov'), ('Žatec', 'Lužná u Rakovníka'), ('Jirkov', 'Chomutov'), ('Lužná u Rakovníka', 'Žatec'),
    ('Kralupy nad Vltavou předměstí', KR), (KR, 'Kralupy nad Vltavou předměstí'),
    ('Straškov', 'Roudnice nad Labem'), ('Bříza obec', 'Straškov'),
    ('Praha-Bubny', KO), ('Kladno', 'Praha-Bubny'), ('Louny', 'Louny město'), ('Chomutov město', 'Chomutov'),
    ('Chomutov', 'Jirkov'), ('Žatec', 'Most'), ('Most', 'Žatec'),
    (HO, 'Praha-Bubny'), ('Praha-Bubny', HO), ('Středokluky', HO), (HO, 'Středokluky'), (HO, 'Noutonice'),
}
NOT_MODELLED = [
    '<b>R45 peak trains from Praha:</b> Masarykovo L:17 (15:17, 17:17, 18:17 to Kladno-Ostrovec, 16:17 to Blatno u Jesenice). They run only out of Praha in the afternoon; their units come back in the morning peak.',
    '<b>R45 and Sp to and from Blatno u Jesenice:</b> single trains in the morning and the 16:17 in the afternoon; Rakovník – Blatno is covered by S57.',
    '<b>S5, S45 and S50 outside the pattern:</b> morning and evening trains that start or end at Kladno, Kladno-Ostrovec or Kladno-Dubí; the early S45 Kladno – Kralupy trains; the S50 trains through to Praha (mornings, evening) and from Rakovník západ.',
    '<b>S45 extra 17:09</b> Kladno – Kladno-Ostrovec.',
    '<b>Single trains:</b> the night S5 Praha hl. n. 0:30 → Kladno-Ostrovec and the evening S50 Rakovník západ 22:19 → Praha hl. n. (both via Praha-Bubny); Kralupy – Louny město; U12 Louny 6:36 → Chomutov; Chomutov 7:48 → Jirkov; the early U13 Žatec 4:34 → Most and the late Most – Žatec.',
    '<b>S54 outside the through pattern:</b> the peak pair to and from Praha-Bubny (16:42 → Středokluky, 17:44 → Bubny); the morning trains Praha Masarykovo nádraží 6:08 → Noutonice and Středokluky 4:22 → Masarykovo; the Hostivice – Středokluky shuttles (5:10, 5:55; back 5:28, 20:28). Once-a-day workings, not a pattern.',
    '<b>S65 Praha-Smíchov – Hostivice only:</b> the :24 trains that end at Hostivice (13:24, 14:24, 16:24; back from Hostivice 13:52, 14:52, 15:52, 17:52). In the game every :24 train runs through as S54; the real 15:24 goes to Noutonice, in the game the odd hours go to Středokluky.',
    '<b>S57 at other minutes:</b> the real afternoon has three trains every 2 h each way (Rakovník S:01, S:48, L:31; Blatno L:12, S:26, S:53); the game runs :48 and :53 every hour. Everything beyond Blatno u Jesenice is outside the game\'s track.',
    '<b>U12 at other minutes:</b> the Rakovník :19 trains (same minutes from Hřivice on), the Most – Hřivice shorts, the Louny město – Most / Osek město trains, morning and evening trains. Most – Osek město is beyond the game\'s track.',
    '<b>U13 evening trains</b> at other minutes. R25, U52 and the 4011 trains also use parts of the line; not on this sheet.',
    '<b>Lužná – Jirkov outside the pattern:</b> the Žatec – Jirkov shorts, the Rakovník (západ) – Žatec trains, Os 17680 Jirkov – Chomutov.',
    '<b>No workday service:</b> Rakovník – Kralovice u Rakovníka (S58), Lužná – Kolešovice, Zlonice – Straškov, Libochovice – Straškov – Roudnice.',
    '<b>S40 peak extras (16 – 19)</b> and the Praha-Holešovice – Slaný pair (Sp 1494 / 1495, one way each).',
    '<b>Os Vraňany – Straškov extra round</b> to Horní Beřkovice in the peak, and the Roudnice – Bříza evening shorts.',
]
SHARED = {
    A_S5: [
        'S5 + S45 and R45 share Praha Masarykovo nádraží – Hostivice – Kladno – Kladno-Ostrovec; S50 continues from Kladno to Rakovník (R24, on the long-distance sheet, too). From Masarykovo: R45 S:00, S5 :30 every hour.',
        'At Kladno-Ostrovec S5 + S45, R45 and the S45 shuttle meet.',
        'At Hostivice S5, S65 and S54 meet. S54 comes in from Praha-Smíchov at :49 and reverses: out at :54 to Noutonice (even hours) or at :05 to Středokluky (odd hours); back in at :44, out to Smíchov at :52.',
    ],
    A_RK: [
        'S57, U12 and the Jirkov line start at Rakovník or Lužná u Rakovníka, on the S50 line. U13 starts at Most, where U12 ends.',
        'Most: U12 stands :53 – :03, U13 :13 – :42, so one platform track is enough for both.',
        'At Rakovník U12 to Most (:09) and S50 to Kladno (S:09) leave in the same minute on different lines.',
    ],
    A_KR: [
        'S40 Louny and S40 share Kralupy nad Vltavou – Slaný in alternate hours: from Kralupy L:55 to Louny, S:54 to Slaný.',
        'S44 branches off at Kralupy nad Vltavou předměstí to Velvary: from Kralupy :26 every hour.',
    ],
    A_ST: [
        'The two lines meet at Straškov. Vraňany and Roudnice nad Labem are on the S4 line.',
    ],
}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, along=True, inv_svcs=INV, shared=SHARED, not_modelled=NOT_MODELLED)

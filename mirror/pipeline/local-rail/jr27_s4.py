"""JR2027 part: S4 (Kralupy and Ústí trains, the coupled 2nd unit), S32, U32, S43, S23. On the Trains PID sheet
(build_trains.py pid). R20, Ex5, R15 and R23 are on the long-distance sheet.

From build_s4.py (14 – 15 Oct 2026, checked 25 Oct). JR2027 (11–15 Jan 2027) against JR2026:
- Masarykovo nádraží works go on: S4 starts and ends at Praha-Bubny all day from 13 Dec 2026 to 31 Aug 2027 (PID notice
  237441, ČD notice 26270, both read 7 Dec 2026; raw/works/2026-12-07/). The notice prints the annual Bubny minutes
  (Kralupy trains out :14 / in :42, Ústí trains out :44 / in :12), so the 2026 Bubny legs are back. Until 7 Dec this part
  wrongly ran S4 from Masarykovo (the 12 Dec end of the 2026 notice is not the end of the works).
- S32: Os 6416 (Lysá 16:18) keeps the 2026 Lysá minute S:18 (Os 6414 at 14:16 runs 2 min earlier); back Os 6413.
- U32 renumbered: Os 6443 (Ústí západ 15:03) and Os 6446 (Štětí 16:05, a minute later than in 2026).
- S43, S23: the same trains, within 2 min.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({'Kralupy n.V.': 'Kralupy nad Vltavou', 'Praha Masaryk. n.': 'Praha Masarykovo nádraží',
                  'Ústí n. L. hl. n.': 'Ústí nad Labem hl. n.', 'Ústí n.L. západ': 'Ústí nad Labem západ',
                  'Ústí n.L.-Střekov': 'Ústí nad Labem-Střekov', 'Litoměřice hor.n.': 'Litoměřice horní nádraží'})

PM, PB, PH, KR, UL, UZ = ('Praha Masarykovo nádraží', 'Praha-Bubny', 'Praha hl. n.', 'Kralupy nad Vltavou',
                          'Ústí nad Labem hl. n.', 'Ústí nad Labem západ')
IMP = 'important station'
TP = 'timing point, waits for its real minute'
CROSS = 'crossing with the train the other way'
A_S4 = 'Praha – Kralupy – Ústí nad Labem (S4)'
A_LB = 'Lysá – Mělník – Ústí nad Labem západ (right bank of the Labe)'
A_NR = 'Kralupy – Neratovice – Čelákovice'

LINES = [
    {
        'id': 's4', 'name': 'S4', 'area': A_S4, 'svc': '1004', 'every': 60,
        'legs': [{'cut': ('9636', PB, KR)}, {'cut': ('9635', KR, PB)}], 'cut_at': [PB],
        'wait_points': {},
        'notes': [
            'The S4 trains that end at Kralupy nad Vltavou: every hour from Praha-Bubny at :14 (Kralupy :45) and from Kralupy at :12 (Praha-Bubny :42).',
            'Masarykovo nádraží is closed to S4 from 13 December 2026 to 31 August 2027, so every S4 starts and ends at Praha-Bubny.',
            'With S4 Ústí (:44 from Bubny, :42 from Kralupy) this is the real half-hourly S4 Praha – Kralupy.',
            'Turns: 27 min at Kralupy, 32 min at Praha-Bubny (real minutes).',
            'Vehicles: ČD 471 CityElefant, some trains ČD 640.2 RegioPanter.',
        ],
    },
    {
        'id': 's4u', 'name': 'S4 Ústí', 'area': A_S4, 'svc': ['1004', '4004'], 'every': 60,
        'legs': [{'cut': ('6918', PB, UL)}, {'cut': ('6917', UL, PB)}], 'cut_at': [PB],
        'wait_points': {('out', 'Lovosice'): IMP, ('in', 'Lovosice'): IMP,
                        ('out', 'Nelahozeves'): TP, ('out', 'Vraňany'): TP, ('out', 'Hněvice'): TP, ('out', 'Roudnice nad Labem'): TP,
                        ('in', 'Bohušovice nad Ohří'): TP, ('in', 'Roudnice nad Labem'): TP, ('in', 'Hněvice'): TP,
                        ('in', 'Vraňany'): TP, ('in', 'Nelahozeves'): TP},
        'notes': [
            'The S4 trains through to Ústí nad Labem (U4 in the Ústí region): every hour from Praha-Bubny at :44 (Kralupy :15 – :23, Lovosice :23 – :29, Ústí :51) and from Ústí at :05 (Lovosice :27 – :31, Kralupy :33 – :42, Praha-Bubny :12).',
            'Kralupy (R20 overtakes there) and Lovosice are timed both ways. The other timed stations are timing points at the real minute, so the faster game train does not arrive early; each is a station with more than one track and no faster train follows closely.',
            'Turns: 14 min at Ústí nad Labem hl. n., 32 min at Praha-Bubny (real minutes).',
            'Vehicles: one ČD 640.2 RegioPanter; the second unit Praha – Kralupy is the coupled line below.',
        ],
    },
    {
        'id': 's4k', 'name': 'S4 Ústí 2nd unit', 'area': A_S4, 'svc': ['1004', '4004'], 'every': 60, 'couple_with': 'S4 Ústí',
        'legs': [{'cut': ('6918', PB, KR)}, {'cut': ('6917', KR, PB)}], 'cut_at': [PB, KR],
        'couple': {('out', PB): ('S4 Ústí', 5), ('in', KR): ('S4 Ústí', 10)},
        'wait_points': {},
        'notes': [
            'The second RegioPanter of the S4 Ústí trains between Praha and Kralupy, as on the real workday afternoon trains, run with the fork coupling: this line joins, S4 Ústí is the primary.',
            'From Praha-Bubny at :44 the pair runs coupled; at Kralupy (in :15) they part, because S4 Ústí goes on. This unit waits at Kralupy for the next S4 Ústí from Ústí (in :33), couples, and the pair leaves at :42. At Praha-Bubny both go on to the same next stop, so the pair stays coupled through the turn.',
            'Vehicles: ČD 640.2 RegioPanter.',
        ],
    },
    {
        'id': 's32', 'name': 'S32', 'area': A_LB, 'svc': ['1032', '4032'], 'every': 120,
        'rep_out': '6416', 'rep_in': '6413',
        'wait_points': {('out', 'Mělník'): IMP, ('in', 'Mělník'): IMP},
        'notes': [
            'Lysá nad Labem – Všetaty – Mělník – Štětí – Litoměřice město – Ústí nad Labem západ (U32 in the Ústí region): every 2 h from Lysá at S:18 and from Ústí západ at S:03. Mělník is timed both ways.',
            'Turns: 11 min at Ústí nad Labem západ, 42 min at Lysá (real minutes).',
            'Vehicles: RegioJet 650, one unit of two cars (VZ-RegioJet-650_2-dukzelenozluta-650 + VZ-RegioJet-650_2-dukzelenozluta-651).',
        ],
    },
    {
        'id': 'u32', 'name': 'U32 Štětí', 'area': A_LB, 'svc': '4032', 'every': 120,
        'rep_out': '6443', 'rep_in': '6446',
        'wait_points': {},
        'notes': [
            'Ústí nad Labem západ – Litoměřice město – Štětí in the hours between S32: from Ústí západ at L:03 and from Štětí at S:05. With S32, Ústí západ – Štětí has a train every hour.',
            'Turns: 15 min at Štětí, 11 min at Ústí nad Labem západ.',
            'Vehicles: RegioJet 650, one unit of two cars (VZ-RegioJet-650_2-dukzelenozluta-650 + VZ-RegioJet-650_2-dukzelenozluta-651).',
        ],
    },
    {
        'id': 's43', 'name': 'S43', 'area': A_NR, 'svc': '1043', 'every': 60,
        'rep_out': '19521', 'rep_in': '19520', 'turns': [8, 5],  # Neratovice: in :51, out :59; Kralupy: in :22, out :27
        'wait_points': {},
        'notes': [
            'Kralupy nad Vltavou – Neratovice: every hour from Kralupy at :27 and from Neratovice at :59.',
            'Turns: the real 8 min at Neratovice and 5 min at Kralupy: one vehicle.',
            'Vehicles: ČD 810.',
        ],
    },
    {
        'id': 's23', 'name': 'S23', 'area': A_NR, 'svc': '1023', 'every': 60,
        'rep_out': '19420', 'rep_in': '19423', 'turns': [9, 10],  # Neratovice: in :25, out :34
        'wait_points': {('in', 'Brandýs nad Labem'): CROSS},
        'notes': [
            'Čelákovice – Brandýs nad Labem – Neratovice: every hour from Čelákovice at :36 and from Neratovice at :34.',
            'Single track: the trains cross at Brandýs nad Labem every hour (timed towards Čelákovice).',
            'Turns: 9 min at Neratovice, 19 min at Čelákovice (real minutes).',
            'Vehicles: ČD 810.',
        ],
    },
]

LISTED = {
    ('Praha-Podbaba', KR), (KR, 'Praha-Podbaba'), ('Praha-Podbaba', UL), (UL, 'Praha-Holešovice'), ('Praha-Holešovice', UL),
    (UL, 'Roudnice nad Labem'), ('Roudnice nad Labem', UL), ('Lovosice', UL), (UL, 'Lovosice'), ('Roudnice nad Labem', PB),
    (KR, UL), ('Lovosice', 'Hněvice'), ('Hněvice', UL), (KR, 'Vraňany'), ('Vraňany', KR), (KR, 'Roudnice nad Labem'),
    ('Roudnice nad Labem', KR), (PB, 'Vraňany'),
    ('Litoměřice město', UZ), (UZ, 'Litoměřice město'), (UZ, 'Mělník'), ('Mělník', 'Lysá nad Labem'), ('Mělník', UZ),
    ('Ústí nad Labem-Střekov', 'Litoměřice město'),
    ('Brandýs nad Labem', 'Čelákovice'), ('Čelákovice', 'Brandýs nad Labem'), ('Brandýs nad Labem', 'Neratovice'),
    ('Neratovice', 'Brandýs nad Labem'),
}
NOT_MODELLED = [
    '<b>Praha times below</b> are the annual ones. From 13 December 2026 to 31 August 2027 the S4 trains listed "from Praha Masarykovo nádraží" start and end at Praha-Bubny instead.',
    '<b>Fast trains on the S4 line</b> (R20, Ex5, R15) and R23 on the right bank: on the long-distance sheet.',
    '<b>Other trains on this track:</b> S49 Praha-Podbaba – Roztoky (its own part), the S40 pair Sp 1494 / 1495 via Praha-Holešovice, R49 on Praha hl. n. – Praha-Holešovice, and U52 Lovosice – Ústí (it comes off the Libochovice branch, which is not built in the game).',
    '<b>U4 Roudnice – Ústí shorts</b> (mornings, midday, Os 6951 Ústí 18:05 → Roudnice, evening), the U54 Sp trains Lovosice / Roudnice – Ústí, and the early trains.',
    '<b>S4 outside the pattern:</b> morning and evening trains that start or end at Vraňany or Roudnice, and the peak extras.',
    '<b>Litoměřice město shorts</b> Ústí nad Labem západ – Litoměřice město (:38 out, :11 / :26 back), the Ústí – Mělník trains (17:03) and the early trains; Ústí západ – Litoměřice already has S32 and U32 every hour.',
    '<b>S43 and S23 outside the pattern:</b> the morning and evening trains at other minutes.',
]
SHARED = {
    A_S4: [
        'S4 and S4 Ústí share Praha-Bubny – Kralupy: from Bubny :14 and :44, from Kralupy :12 and :42, the real half-hourly S4. Both S4 lines and S5 turn at Praha-Bubny, at most two at a time.',
        'The fast trains R20, Ex5 and R15 (long-distance sheet) use the same line to Ústí; R20 overtakes S4 Ústí at Kralupy towards Praha, R15 / Ex5 at Lovosice towards Ústí.',
    ],
    A_LB: [
        'S32 and U32 share Ústí nad Labem západ – Štětí in alternate hours, so that stretch has a train every hour. R23 (long-distance sheet) also runs Lysá – Mělník – Ústí in the other hours.',
    ],
    A_NR: [
        'S43 and S23 meet at Neratovice (S43 in :51 out :59, S23 in :25 out :34).',
    ],
}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, along=True, inv_svcs={'1004', '4004', '1043', '1023', '1032', '4032', '4054'},
             shared=SHARED, not_modelled=NOT_MODELLED)

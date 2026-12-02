"""JR2027 part: PID lines east of Praha on the Kolín and Nymburk tracks that are in the save but were on no sheet:
S1 (CIS 1001), S61 (1061, RegioJet), R41 (1141), R42 (1142). On the Trains PID sheet (build_trains.py pid).

Designed 2 Dec 2026 with ../rail-design-rules.md on JR2027 (Mon–Fri 11–15 Jan 2027). The save has these lines built by
hand (Os011/1, Os011/2, Os011/3, Sp011/1, Sp011/2, Sp231); the cards keep the save's structure (one line per terminus).
- S1: Praha Masarykovo nádraží – Český Brod every 30 (:01 / :31, back :24 / :54) and – Poříčany every 30 (:11 / :41,
  back :06 / :36).
- S61: Praha hl. n. – Úvaly, alternating :20 / :52 out and :15 / :42 back in the afternoon: one line every 60 through
  four legs (two round trips an hour), so every departure keeps its real minute.
- R41: Praha hl. n. – Kolín every 60 (:55, back :32) and Praha hl. n. – Kutná Hora every 60 (:28, back :47).
- R42: Praha Masarykovo nádraží – Lysá – Nymburk – Kolín, hourly from Praha at :47 all afternoon; back from Kolín at :59
  (only 14:59 – 16:59 in the afternoon). Every 60 with the real 6-min Kolín turn.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({'Praha Masaryk. n.': 'Praha Masarykovo nádraží'})
IMP = 'important station'
TP = 'timing point, waits for its real minute'
A_K = 'Praha – Úvaly – Český Brod – Kolín'
A_N = 'Praha – Lysá – Nymburk – Kolín'

LINES = [
    {
        'id': 's1', 'name': 'S1 Český Brod', 'area': A_K, 'svc': '1001', 'every': 30,
        'rep_out': '8635', 'rep_in': '8636',
        'wait_points': {},
        'notes': [
            'Every 30 min from Praha Masarykovo nádraží at :01 and :31, back from Český Brod at :24 and :54.',
            'Turns: 17 min at Český Brod, 31 min at Masarykovo nádraží (the train in at :00 takes the :31).',
            'Vehicles: ČD 471 CityElefant.',
        ],
    },
    {
        'id': 's1p', 'name': 'S1 Poříčany', 'area': A_K, 'svc': '1001', 'every': 30,
        'rep_out': '9341', 'rep_in': '9340',
        'wait_points': {},
        'notes': [
            'Every 30 min from Praha Masarykovo nádraží at :11 and :41, back from Poříčany at :06 and :36. With S1 Český Brod, Praha – Český Brod has an S1 every 10 – 20 min.',
            'Turns: 12 min at Poříčany, 22 min at Masarykovo nádraží.',
            'Vehicles: ČD 471 CityElefant.',
        ],
    },
    {
        'id': 's61', 'name': 'S61', 'area': A_K, 'svc': '1061', 'every': 60,
        'legs': ['28245', '28248', '28247', '28246'], 'turns': [10, 10, 10, 10],
        'wait_points': {},
        'notes': [
            'RegioJet S61 Praha hl. n. – Praha-Libeň – Úvaly, twice an hour at uneven minutes: from Praha hl. n. at :20 and :52, from Úvaly at :15 and :42.',
            'One line through both round trips of the hour (Praha :20 → Úvaly, back :15, Praha :52 → Úvaly, back :42), so every departure keeps its real minute. Praha hl. n. and Úvaly appear twice in the schedule.',
            'Vehicles: RegioJet 655.',
        ],
    },
    {
        'id': 'r41', 'name': 'R41 Kolín', 'area': A_K, 'svc': '1141', 'every': 60,
        'rep_out': '1521', 'rep_in': '1524',
        # the save's own timing points (Praha-Libeň, Český Brod, Poříčany both ways), kept at the real minutes
        'wait_points': {('out', 'Praha-Libeň'): TP, ('out', 'Český Brod'): TP, ('out', 'Poříčany'): TP,
                        ('in', 'Poříčany'): TP, ('in', 'Český Brod'): TP, ('in', 'Praha-Libeň'): TP},
        'notes': [
            'Every hour from Praha hl. n. at :55 and from Kolín at :32, via Praha-Libeň, Český Brod and Pečky.',
            'Pečky towards Kolín (6 min) is timed; Praha-Libeň, Český Brod and Poříčany are timing points both ways, as in the save.',
            'Turns: 35 min at Kolín, 22 min at Praha hl. n.',
            'Vehicles: ČD 640.2 RegioPanter.',
        ],
    },
    {
        'id': 'r41k', 'name': 'R41 Kutná Hora', 'area': A_K, 'svc': '1141', 'every': 60,
        'rep_out': '1523', 'rep_in': '1526', 'turns': [7, 10],
        'wait_points': {('out', 'Kolín'): IMP, ('in', 'Kolín'): IMP, ('out', 'Praha-Libeň'): TP, ('out', 'Český Brod'): TP,
                        ('in', 'Poříčany'): TP, ('in', 'Český Brod'): TP, ('in', 'Praha-Libeň'): TP},
        'notes': [
            'Every hour from Praha hl. n. at :28 and from Kutná Hora hl. n. at :47.',
            'Poříčany towards Kutná Hora (6 min) is timed; Kolín both ways as the important station; Praha-Libeň, Český Brod and Poříčany as timing points, as in the save.',
            'Turns: 7 min at Kutná Hora (in :40, out :47) and 28 min at Praha hl. n., the real minutes.',
            'Vehicles: ČD 640.2 RegioPanter.',
        ],
    },
    {
        'id': 'r42', 'name': 'R42', 'area': A_N, 'svc': '1142', 'every': 60,
        'rep_out': '2431', 'rep_in': '2432', 'turns': [10, 10],  # the save's Kolín sidings run: in :53, back out :59 an hour later
        'wait_points': {('out', 'Nymburk hl. n.'): IMP, ('in', 'Nymburk hl. n.'): IMP},
        'notes': [
            'Praha Masarykovo nádraží – Praha-Vysočany – Lysá nad Labem – Nymburk – Kolín. Every hour from Masarykovo nádraží at :47, back from Kolín at :59.',
            'In the afternoon the real trains run hourly from Praha all the way to 18:47, but back from Kolín only at 14:59, 15:59 and 16:59; the game runs the back train every hour.',
            'Nymburk hl. n. is timed both ways; Lysá nad Labem towards Kolín stands 3 min.',
            'Between trips the train goes to the Kolín sidings, as in the save: in at Kolín :53, sidings out :50 (every 60, offset 50), Kolín out :59. That is 66 min at Kolín and 42 min at Masarykovo nádraží, so 4 vehicles. Turning at Kolín in the real 6 min instead would need 3.',
            'Vehicles: ČD 471 CityElefant.',
        ],
    },
]
PL, CB, PO, KO = 'Praha-Libeň', 'Český Brod', 'Poříčany', 'Kolín'
LISTED = {(PL, CB), (CB, PL), (PL, PO), (PO, PL), (PL, 'Úvaly'), ('Úvaly', PL), (PL, KO), (KO, PL), (CB, 'Praha hl. n.'),
          (PL, 'Kutná Hora hl. n.')}
NOT_MODELLED = [
    '<b>S1 to and from Kolín and Kutná Hora:</b> outside the peaks S1 runs Praha Masarykovo nádraží – Kolín every hour (from Praha 9:11 – 12:11 and 20:11 – 23:11, from Kolín 10:32 – 13:32 and 19:32 – 21:32), with single trains to Kutná Hora (4:41, 13:11) and a few early and late trains from Praha hl. n. In the afternoon peak S1 ends at Český Brod and Poříčany, as modelled.',
    '<b>S1 at other minutes:</b> outside the peaks the Český Brod trains run hourly at :41 (back :42), and the Poříčany trains run only in the peaks.',
    '<b>S61 :22 / :52:</b> before 15:00 and late in the evening the Praha departures are :22 instead of :20.',
    '<b>R41 and R42 outside the afternoon peak:</b> both run only in the morning and afternoon peaks (R41 from Praha 5:55 – 8:26, R42 from Praha 5:47 and 6:47; R42 back from Kolín 3:59 – 7:59), at other minutes.',
    '<b>Engineering works</b> (pid.cz, checked 2 December 2026): only short ones (Tuklaty – Rostoklaty day works 5 – 6 and 19 – 20 December, evening works Praha hl. n. – Praha-Libeň 5 December); the Kolín – Velký Osek works end on 11 December 2026.',
]
SHARED = {
    A_K: [
        'From Praha: S1 from Masarykovo nádraží at :01, :11, :31, :41; S61 from Praha hl. n. at :20 and :52; R41 from Praha hl. n. at :28 (Kutná Hora) and :55 (Kolín). S1, S61 and R41 share Praha-Libeň – Úvaly; S1 and R41 Úvaly – Český Brod – Poříčany.',
    ],
    A_N: [
        'R42 shares Praha – Lysá nad Labem with S2 and S9, and Lysá – Nymburk – Kolín with S2 and R23.',
    ],
}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, along=True, inv_svcs={'1001', '1061', '1141', '1142'}, shared=SHARED, not_modelled=NOT_MODELLED)

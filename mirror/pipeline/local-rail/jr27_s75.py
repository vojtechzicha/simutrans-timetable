"""JR2027 part: S75 Beroun – Křivoklát – Rakovník (PID 1075, KJŘ 174). On the Trains PID sheet (build_trains.py pid).

From build_s75.py (13 Oct 2026, corrected 25 Oct): one line every 60 on Os 7745 (Beroun 14:59) and Os 7718 (Rakovník
15:56), crossing at Zbečno. JR2027 keeps the same trains and minutes at every timed stop (jr_diff.py: Zbečno arrival
15:23 → 15:24 on Os 7745, nothing typed changes).
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

AREA = 'S75 Beroun – Křivoklát – Rakovník'
LINES = [
    {
        'id': 's75', 'name': 'S75', 'area': AREA, 'svc': '1075', 'every': 60,
        # 7745, not 7717: with 7717's Rakovník arrival (:57) the train would meet the :56 back on the single track
        # Chlum u Rakovníka – Rakovník (check_meetings.py, 25 Oct 2026; same in JR2027)
        'rep_out': '7745', 'rep_in': '7718',
        'extra_real': {'out': ['7713', '7725']},
        'wait_points': {('out', 'Zbečno'): 'crossing with the train to Beroun'},
        'notes': [
            'Every hour from Beroun at :59 and from Rakovník at :56, the real afternoon peak pattern.',
            'Single track: the trains cross at Zbečno, where the train to Rakovník waits 2 min.',
            'Turns: 10 min at Beroun, 61 min at Rakovník (real minutes).',
            'Vehicles: ČD 847 RegioFox.',
        ],
    },
]
LISTED = set()
NOT_MODELLED = [
    '<b>S75 at other minutes:</b> the real line is hourly only in the afternoon peak. Other afternoon trains from Beroun 14:17, 18:11, 19:14, 20:15; from Rakovník 14:11, 17:12, 18:05, 19:12, 20:30.',
    '<b>Rakovník západ:</b> Os 7713 (Beroun 12:15) and Os 7725 (Beroun 20:15) run one stop further; in the game S75 ends at Rakovník.',
    '<b>Rakovník – Kralovice u Rakovníka (S58):</b> no workday trains.',
]
SHARED = {
    AREA: [
        'S75 turns at Beroun on the Praha – Plzeň line and has its own track up the Berounka to Rakovník, where it meets S50, R24, S57 and U12.',
    ],
}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, along=True, inv_svcs={'1075', '1060'}, shared=SHARED, not_modelled=NOT_MODELLED)

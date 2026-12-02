"""JR2027 part: S49 Praha-Hostivař – Praha-Libeň – Roztoky u Prahy (PID 1049). On the Trains PID sheet.

From build_s49.py (9 Oct 2026): one line every 30 on the afternoon pattern. JR2027 (Mon–Fri 11–15 Jan 2027): Os 28144
Praha-Hostivař 16:04 (was 16:03), Os 28145 Roztoky 16:15 (unchanged); same trains, 3 vehicles.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

AREA = 'S49 Praha-Hostivař – Roztoky u Prahy'
LINES = [
    {
        'id': 's49', 'name': 'S49', 'area': AREA, 'svc': '1049', 'every': 30,
        'rep_out': '28144', 'rep_in': '28145',
        'wait_points': {},
        'notes': [
            'Every 30 min the whole way, the real afternoon pattern: Praha-Hostivař :04 and :34, Roztoky u Prahy :15 and :45.',
            'Via Praha-Malešice (no stop) and Praha-Libeň to Praha-Holešovice; it does not call at Praha hl. n.',
            'Turns: 12 min at Roztoky u Prahy, 21 min at Praha-Hostivař (real minutes). Only the termini are timed.',
        ],
    },
]
LISTED = {('Praha-Libeň', 'Roztoky u Prahy'), ('Roztoky u Prahy', 'Praha-Libeň')}
NOT_MODELLED = [
    '<b>S49 short trains Praha-Libeň – Roztoky u Prahy:</b> outside the afternoon every other train turns at Praha-Libeň; the game runs the afternoon pattern all day.',
]
SHARED = {
    AREA: [
        'S49 crosses Praha without Praha hl. n.: Hostivař – Malešice – Libeň on the freight line, then the main line to Holešovice and along the Vltava to Roztoky u Prahy.',
    ],
}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, inv_svcs={'1049'}, shared=SHARED, not_modelled=NOT_MODELLED)

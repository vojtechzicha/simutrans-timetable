"""JR2027 part for the Kutnohorsko page (17 Dec 2026): S27 Čáslav – Třemošnice (KJŘ 236, CIS line 1027), the one plan train of
okres Kutná Hora that had no card. Pattern: local-rail/jr27_svitavsko.py, on the shared builder local-rail/build_012_014_235.py.

python3 kraj/kutnohorsko_rail.py            checks and the summary only
RAIL_PART=kraj/data/kutnohorsko_rail.json python3 kraj/kutnohorsko_rail.py    writes the part for build.py ("@kutnohorsko_rail")

JR2027, Mon–Fri 11–15 Jan 2027 (RAIL_YEAR=2027). The real line: 22 workday trains, all Čáslav – Třemošnice and back, svc 1027.
In the afternoon one unit shuttles every 2 h: Čáslav L:14 → Třemošnice :50, Třemošnice S:12 → Čáslav :45 (13:14 – 21:50).
Only the morning has a second unit (crossing at Žleby); its trains off the pattern are Čáslav 4:24, 5:24, 6:22 and Třemošnice 5:12, 7:02;
those trains are at other minutes and stay off the pattern. The trains reverse at Žleby (úvrať; 2 min towards Třemošnice, 3 min towards
Čáslav), so Žleby is timed both ways at the real minute (rail-sheets.md "A station where the train reverses is timed"; east fix, 18 Dec 2026).

The save of 2 Dec 2026 (local-rail/data/raw/save/2026-12-02): line 1509 "Os236 !! [S27] Čáslav - Třemošnice" is a placeholder with no
entries and no trains; no save line calls at any station of the line beyond Čáslav. The export has no track graph, so whether the
track is laid is not known from it. Vehicles: vagonWEB, read in the owner's Chrome on 17 Dec 2026: one ČD 814 RegioNova unit, which also runs
train 5957 (S20, Kolín 23:56 → Čáslav); the pak has the 814 (VZ-CeskeDrahy-814_0-<livery>, used on Trains PID). Works: not checked.
Not done: no unit of S27 runs on as another train in the JR data (every 1027 train starts and ends at Čáslav or Třemošnice);
whether the S20 or R9 units at Čáslav swap with it can only be read on vagonweb.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'local-rail'))
import build_012_014_235 as base  # noqa: E402

CA, TR, ZL = 'Čáslav', 'Třemošnice', 'Žleby'
REV = 'reverses (úvrať), the driver changes cabs'
A_236 = 'Čáslav – Třemošnice'

LINES = [
    {
        'id': 's27', 'name': 'S27', 'area': A_236, 'svc': '1027', 'every': 120,
        'rep_out': '15921', 'rep_in': '15920',   # Čáslav 15:14 → Třemošnice 15:50; Třemošnice 16:12 → Čáslav 16:45
        'wait_points': {('out', ZL): REV, ('in', ZL): REV},
        'notes': [
            'Every 2 h from Čáslav at L:14 and from Třemošnice at S:12, one unit shuttling, as the real afternoon runs (13:14 – 21:50).',
            'The trains reverse at Žleby, timed both ways (2 min towards Třemošnice, 3 min towards Čáslav).',
            'Turns: 22 min at Třemošnice, 29 min at Čáslav (real minutes).',
            'Vehicles: ČD 814 RegioNova, one unit. The same unit also runs train 5957 (Kolín 23:56 → Čáslav), outside the modelled afternoon.',
        ],
    },
]

LISTED = set()
NOT_MODELLED = [
    '<b>S27:</b> the morning trains off the 2-hour pattern, when a second unit runs and the trains cross at Žleby: Čáslav 4:24, 5:24 and 6:22, Třemošnice 5:12 and 7:02.',
]
SHARED = {A_236: ['S27 meets S20 and S20 Čáslav at Čáslav; it has its own track to Třemošnice (KJŘ 236).']}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, shared=SHARED, not_modelled=NOT_MODELLED)

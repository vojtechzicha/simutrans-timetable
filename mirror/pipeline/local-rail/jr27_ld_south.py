"""JR2027 part: Ex7 and R17 Praha – Tábor – Veselí nad Lužnicí (the game's track ends at Veselí). Trains long distance.

From build_ex7_r17.py (14 Oct 2026; the same two cards were on the S9 · S2 sheet). Same trains in JR2027
(Mon–Fri 11–15 Jan 2027): R 721 Praha 14:45 (was :46), R 712 Veselí 15:38 (Praha in :12, was :10); IC 537 Praha 15:20
(was :21), IC 530 passing Veselí :23. Ex7 still passes Veselí without stopping: load() adds Veselí at the passing minute.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

VE = 'Veselí nad Lužnicí'
IMP = 'important station'
AREA = 'Praha – Tábor – Veselí nad Lužnicí'
_load = base.load


def load():
    """the real data, plus Veselí nad Lužnicí as a stop on Ex7 at its passing minute (the game's end of track)"""
    by_num, wd = _load()
    for r in list(by_num.values()) + wd:
        if r['svc'] != '7' or any(s_['name'] == VE for s_ in r['stops']):
            continue
        p = next((l for l in r['raw'] if l['name'] == VE and l.get('arr') is not None), None)
        if p is None:
            continue
        k = next(i for i, s_ in enumerate(r['stops']) if (s_['dep'] if s_['dep'] is not None else s_['arr']) > p['arr'])
        r['stops'].insert(k, {'name': VE, 'arr': p['arr'], 'dep': p['arr'], 'req': False})
    return by_num, wd


base.load = load

LINES = [
    {
        'id': 'r17', 'name': 'R17', 'area': AREA, 'svc': '17', 'every': 60, 'cat': 'R', 'inv_svcs': {'17'},
        'legs': [{'cut': ('721', 'Praha hl. n.', VE)}, {'cut': ('712', VE, 'Praha hl. n.')}],
        'cut_at': [VE],
        'extra_real': {'in': ['326', '324']},  # from Gmünd: no line number at their first (Austrian) stop
        'wait_points': {('out', 'Benešov u Prahy'): IMP, ('in', 'Benešov u Prahy'): IMP,
                        ('out', 'Tábor'): IMP, ('in', 'Tábor'): IMP},
        'notes': [
            'Cut at Veselí nad Lužnicí, where the track ends; the real trains run on to České Budějovice or České Velenice.',
            'Every hour from Praha hl. n. at :45 and from Veselí nad Lužnicí at :38. Benešov u Prahy and Tábor are timed both ways.',
            'Turns: 19 min at Veselí, 33 min at Praha hl. n. (real minutes). No depot runs.',
            'Vehicles: a 193 Vectron (RAILL) with six or seven coaches.',
        ],
    },
    {
        'id': 'ex7', 'name': 'Ex7', 'area': AREA, 'svc': '7', 'every': 60, 'cat': 'Ex', 'inv_svcs': {'7'},
        'legs': [{'cut': ('537', 'Praha hl. n.', VE)}, {'cut': ('530', VE, 'Praha hl. n.')}],
        'cut_at': [VE],
        'wait_points': {('out', 'Tábor'): IMP, ('in', 'Tábor'): IMP},
        'notes': [
            'Cut at Veselí nad Lužnicí, where the track ends. The real Ex7 passes Veselí without stopping (:34 out, :23 back); the game ends there at those minutes.',
            'Every hour from Praha hl. n. at :20; Tábor timed both ways. The real afternoon runs 14:20 – 18:20 from Praha.',
            'Turns: 49 min at Veselí, 41 min at Praha hl. n. (real minutes). No depot runs.',
            'Vehicles: a 193 Vectron (RAILL) with seven or eight coaches; the Linz trains a ČD 380.',
        ],
    },
]
LISTED = {('Praha hl. n.', 'Tábor'), ('Tábor', 'Praha hl. n.'), ('Tábor', VE)}
NOT_MODELLED = [
    '<b>R17 short trains:</b> R 731 Praha 19:45 → Tábor and the late and early trains that start or end at Tábor.',
    '<b>Ex7 outside the afternoon:</b> morning and evening trains at the same or nearby minutes, and SC 500 Ostrava – Praha (20:30) – České Budějovice, one train a day at other minutes.',
    '<b>Beyond Veselí nad Lužnicí:</b> České Budějovice, České Velenice and Jindřichův Hradec are outside the track in the game.',
]
SHARED = {
    AREA: [
        'R17 and Ex7 share the whole route and never overtake. Towards Veselí: Praha hl. n. Ex7 :20, R17 :45. Towards Praha: Veselí Ex7 :23, R17 :38.',
    ],
}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, along=True, inv_svcs={'7', '17'}, shared=SHARED, not_modelled=NOT_MODELLED)

"""JR2027 part: the trains of okres Nymburk that no other card has, for the per-kraj Nymbursko page (17 Dec 2026):
S12 Nymburk – Poříčany, S21 Nymburk – Jičín (one circuit line; the save has two). Built like jr27_svitavsko.py.
Part JSON: RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/nymbursko_rail.json python3 jr27_nymbursko.py
Not registered in jr27_parts/ (Trains PID stays as it is). --inventory prints every workday train of the okres with its decision.

JR2027, Mon–Fri 11–15 Jan 2027. The save of 2 Dec 2026 has both lines with trains (the owner built them by hand, no sheet card):
Os060 [S12] (line 437, 1 train) and Os061/1, Os061/2 [S21] (lines 1822, 2085, 2 trains each). The cards follow the save's structure;
the change list (save -> 2027) is on the page (kraj/nymbursko_rail_game.py, build_trains.save_check).
Design:
- S12: every hour, Poříčany :02, Nymburk :34 (both exact all afternoon); 7 min at Poříčany, 11 min at Nymburk; 1 unit, as in the save.
- S21: hourly Nymburk – Jičín, from Nymburk at :10 in odd hours and :04 in even hours, from Jičín at :40. One circuit line every 120
  (review 17 Dec): each unit takes the next train back at Nymburk hl. n. (in :50 out :04, in :44 out :10, all day), so the real service needs
  3 units; the save's two lines (2 + 2) stand 80 min at Nymburk hl. n. ("fewest moves never outranks the real structure", short stays at
  main stations). Legs: Os 15619 (L:10), 15616 (S:40; its Křinec :31 is the save's), 15617 (S:04), 15618 (L:40). Timed both ways at Křinec
  (the trains cross there and wait 7 - 8 min) and Kopidlno (the owner's timing point in the save, kept). The change list merges Os061/2
  into Os061/1 (kraj/melnicko_rail_game.py).
  'circuit': the stop list names every leg in order (review 17 Dec): Staré Místo u Jičína is on both legs from Jičín and on L:10 out, not on S:04 out.
  The save's Os061/1 lacks Staré Místo on its way back (S:40, Os 15616 stops there at :44): an added stop on the change list.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

NY, PO, JI, KR, KO, RO = 'Nymburk hl. n.', 'Poříčany', 'Jičín', 'Křinec', 'Kopidlno', 'Rožďalovice'
A_S12, A_S21 = 'Nymburk – Poříčany', 'Nymburk – Jičín'
CROSS, TPO = 'crossing', "timing point, real minute (your entry in the save, kept)"

LINES = [
    {
        'id': 's12', 'name': 'S12', 'area': A_S12, 'svc': '1012', 'every': 60,
        'rep_out': '15854', 'rep_in': '15857', 'turns': [7, 11], 'terminal': [NY, PO],
        'wait_points': {},
        'notes': [
            'Every hour from Nymburk hl. n. at :34 and from Poříčany at :02.',
            'Turns: 7 min at Poříčany, 11 min at Nymburk hl. n.',
            'Vehicles: ČD 814 + 914 Regionova (yellow-green), one set, as in the save.',
        ],
    },
    {
        'id': 's21', 'name': 'S21', 'area': A_S21, 'svc': '1021', 'every': 120, 'circuit': True,
        'legs': ['15619', '15616', '15617', '15618'], 'terminal': [NY, JI],
        'wait_points': {('out', KR): CROSS, ('in', KR): CROSS, ('15617', KR): CROSS, ('15618', KR): CROSS,
                        ('out', KO): TPO, ('in', KO): TPO, ('15617', KO): TPO, ('15618', KO): TPO},
        'notes': [
            'One line every 2 h with both hourly patterns in turn: from Nymburk hl. n. at L:10 and S:04, from Jičín at S:40 and L:40, so Nymburk – Jičín has a train every hour.',
            'At Nymburk hl. n. the units take the next train back: in at :50, out at :04 (14 min); in at :44, out at :10 (26 min). One circuit of 6 h, 3 units.',
            'Jičín S:40: the 14:40 and 16:40 are real trains, 18:40 has none (the next leave at 19:40 and 20:42), and neither has Nymburk hl. n. 20:04.',
            'Single track: the trains cross at Křinec, where the train that comes first waits (7 - 8 min).',
            'Turns: 27 and 28 min at Jičín, 14 and 26 min at Nymburk hl. n.',
            'Vehicles: ČD 814 + 914 Regionova (yellow-green), three sets.',
        ],
    },
]

# --- every workday train that stops in okres Nymburk ----------------------------------------------------------------
OKRES = {'Běrunice', 'Chroustov', 'Hořátev', 'Jíkev', 'Kamenné Zboží', 'Křinec', 'Lysá nad Labem', 'Milovice', 'Městec Králové', NY,
         'Nymburk město', 'Oskořínek', 'Ostrá', 'Poděbrady', RO, 'Sadská', 'Stratov', 'Sány', 'Veleliby', 'Ledečky', 'Mlýnec', 'Třebestovice',
         'Kostomlaty nad Labem', 'Hradištko u Sadské', 'Libice nad Cidlinou', 'Velký Osek'}
BY_SVC = {  # the trains of these lines are on other cards or listed by their own parts (each part checks every train of its line)
    '1002': 'S2: Trains PID S2 Kolín / S2 Nymburk (S2 Nymburk on this page) and their Not modelled list',
    '1009': 'S9: Trains PID S9 Milovice (Benešovsko) and its Not modelled list (Lysá – Milovice shuttles, early and late trains)',
    '1011': 'S11 012: Trains PID 012 / 012 short (Kolínsko) and their Not modelled list',
    '1031': '062 / 064N: Trains PID (Mladoboleslavsko) and their Not modelled list',
    '1032': 'S32: Trains PID (Litoměřicko) and its Not modelled list',
    '4032': 'S32 / U32 from Ústí: Trains PID (Litoměřicko) and its Not modelled list',
    '1035': 'S35 Turnov – Nymburk through trains (Mladoboleslavsko, Not modelled)',
    '1036': '064: Trains PID (Mladoboleslavsko) and its Not modelled list',
    '1142': 'R42: Trains PID (Kolínsko)',
    '10': 'R10: Trutnovsko (r10t, r10h) and its Not modelled list',
    '22': 'R22 Kolín – Rumburk: long distance, plan sheet Českolipsko (not designed yet)',
    '23': 'R23 Kolín – Ústí nad Labem: Trains long distance (r23)',
    '5241': '040 Kolín – Trutnov: Hradecko · Jičínsko (l040) and its Not modelled list',
    '5251': '028 Městec Králové – Chlumec: Hradecko · Jičínsko (l028, l028l) and its Not modelled list',
}
NOT_HERE = {
    'S12 early trains every 30 min (before 8:00)': '15800 15802 15806 15808 15812 15814 15818 15820 15801 15805 15807 15811 15813 15817 15819',
    'S12 late trains at other minutes (Nymburk 22:30, 23:30; Poříčany 22:58, 23:58)': '15882 15886 15881 15885',
    'S21 short trains Nymburk – Rožďalovice and back (one or two a day each way)': '15639 15643 15649 15630 15638 15642 15648',
    'S21 short trains Nymburk – Kopidlno and back (morning)': '15635 15634',
    'S21 early and late trains at other minutes': '15601 15600 15602 15605 1550 15606 15628 15631',
}


def okres_inventory(lines):
    """[(train, where it is)] for every workday train that stops in okres Nymburk; stops the build on an undecided one"""
    _, wd = base.load()
    where = {r['num']: x['L']['name'] for x in lines for _, _, rs in x['real'] for r in rs}
    tag = {n: f'not modelled: {k}' for k, v in NOT_HERE.items() for n in v.split()}
    out, gaps = [], []
    for r in sorted(wd, key=lambda r: (r['stops'][0]['name'], r['stops'][-1]['name'], r['stops'][0]['dep'])):
        if not OKRES & {s['name'] for s in r['stops']}:
            continue
        t = where.get(r['num']) or tag.get(r['num']) or (BY_SVC.get(r['svc']) and f"elsewhere: {BY_SVC[r['svc']]}")
        out.append((r, t))
        if t is None:
            gaps.append(f"{r['num']} ({r['svc']}) {r['stops'][0]['name']} {base.hm(r['stops'][0]['dep'])} – {r['stops'][-1]['name']}")
    stray = set(tag) - {r['num'] for r, _ in out}
    print(f'Okres Nymburk: {len(out)} workday trains')
    if stray:
        print('  named in NOT_HERE but not a workday train there:', ', '.join(sorted(stray)))
    if gaps:
        sys.exit('Undecided trains in okres Nymburk: ' + '; '.join(gaps))
    return out


LISTED = {
    (NY, PO), (PO, NY),                    # S12 early / late trains at other minutes
    (NY, RO), (RO, NY), (NY, KO), (KO, NY), (KO, JI), (JI, NY), (NY, JI),  # S21 shorts and early / late trains
}
NOT_MODELLED = [
    '<b>S12:</b> the early trains every 30 min (before 8:00) and the late ones at other minutes.',
    '<b>S21:</b> the short trains Nymburk – Rožďalovice (12:04, 10:04, 21:10; back 6:22, 11:16, 13:16, 22:19), Nymburk 6:40 – Kopidlno and back 7:34, Kopidlno 5:48 – Jičín (okres Jičín), and the early and late trains at other minutes.',
    '<b>S35:</b> the early Turnov – Nymburk trains (via Mladá Boleslav; Mladoboleslavsko).',
]
SHARED = {
    A_S12: ['S12 meets S1 at Poříčany and S2 / S21 / 062 at Nymburk hl. n.'],
    A_S21: ['From Nymburk hl. n. every hour (L:10, S:04), from Jičín every hour at :40, on one line.'],
}

if __name__ == '__main__':
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:
        for r, t in inv:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {r['svc']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t} |")
        sys.exit()
    base.run(LINES, None, LISTED, along=True, inv_svcs={'1012', '1021'}, shared=SHARED, not_modelled=NOT_MODELLED)

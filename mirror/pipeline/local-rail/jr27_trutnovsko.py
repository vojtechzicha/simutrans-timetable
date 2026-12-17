"""JR2027 part: the trains of okres Trutnov for the Trutnovsko sheet (12 Dec 2026), built like jr27_orlickoustecko.py.

New cards: R10 Trutnov (Praha – Hradec Králové – Trutnov), R10 Hradec (Praha – Hradec Králové), 032 (Sp Hradec Králové – Jaroměř –
Trutnov – Svoboda nad Úpou), 044 (Trutnov – Svoboda nad Úpou), 047 (Trutnov – Adršpach – Teplice nad Metují), 040 Vrchlabí (Trutnov –
Kunčice nad Labem – Vrchlabí), 042 (Kunčice nad Labem – Vrchlabí), 043 (Královec – Lubawka). No card of another sheet moves here.
Inventory, the save's state, through-vehicle candidates and checks: jr27_notes/trutnovsko.md.

JR2027, Mon–Fri 11–15 Jan 2027. okres_inventory() stops the build when a workday train that stops anywhere in okres Trutnov is on no
card of this part and not in ELSEWHERE / NOT_HERE.

The save of 2 Dec 2026 has Praha – Hradec Králové (R10/1a and R10/2, typed, no trains; R10/1 to Trutnov, empty). R10 Hradec is in the save
(change list); R10 Trutnov has a Full line and a Built part (Praha – Hradec Králové). Nothing else of this sheet is built.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({'Hradec Král. hl. n.': 'Hradec Králové hl. n.', 'Pardubice-Rosice n.L.': 'Pardubice-Rosice nad Labem',
                  'Rychnov nad Kněž.': 'Rychnov nad Kněžnou', 'Rychnov n.K. zast.': 'Rychnov nad Kněžnou zastávka',
                  'N. Město n. Met.': 'Nové Město nad Metují', 'Rokytnice v Orl. horách': 'Rokytnice v Orlických horách',
                  'Mladé Buky z': 'Mladé Buky zastávka', 'Trutnov-Staré měs. z': 'Trutnov-Staré Město zastávka',
                  'Trutnov-Zel.Louka z': 'Trutnov-Zelená Louka zastávka', 'Rychnov u Jabl.n.N.': 'Rychnov u Jablonce nad Nisou',
                  'Řečany n.L.': 'Řečany nad Labem', 'Záboří n.L.': 'Záboří nad Labem'})
base.CATS.update({'50': 'EC', '63': 'IC', '69': 'Ex', '94': 'SC', '209': 'rj', '9003': 'LE', '9004': 'RJ', '70': 'EN'})

PH, PO, PV = 'Praha hl. n.', 'Praha odstavné nádraží', 'Praha-Vršovice'
HK, CH, JA, SK, ST = 'Hradec Králové hl. n.', 'Chlumec nad Cidlinou', 'Jaroměř', 'Česká Skalice', 'Starkoč'
TR, TS, SV, MS = 'Trutnov hl. n.', 'Trutnov střed', 'Svoboda nad Úpou', 'Malé Svatoňovice'
TM, TMM, AD = 'Teplice nad Metují', 'Teplice nad Metují město', 'Adršpach'
KU, VR, HO, MA = 'Kunčice nad Labem', 'Vrchlabí', 'Hostinné', 'Martinice v Krkonoších'
KR, LU = 'Královec', 'Lubawka'
A_R10, A_032, A_047, A_040 = 'Praha – Hradec Králové – Trutnov', 'Hradec Králové – Trutnov – Svoboda nad Úpou', 'Trutnov – Teplice nad Metují', \
    'Trutnov – Vrchlabí'
A_043 = 'Trutnov – Královec – Lubawka'
LEAVE = {60: 'Leave up to: automatic.', 120: 'Leave up to: 30 min.', 240: 'Leave up to: 30 min.'}
VW = 'Vehicles: ČD, type not known yet.'
# vagonweb 2026 (R 933, 929, 924, 949; Sp 1386, 1393), read 15 Dec 2026; no 2027 pages yet
VR10T = 'Vehicles: ČD 754 + Apee 139, Bbdgmee 236, 2× Bdpee 231 (the 2026 train).'
VR10K = 'Vehicles: ČD 362 + Bee 238, Bmz 234 (the 2026 train; a second Bmz on Fridays).'
VR10H = 'Vehicles: ČD 362 + Apee 139, Bbdgmee 236, 2× Bdpee 231, Bee 238, 3× Bmz 234 (the 2026 train).'
V032 = 'Vehicles: 2× ČD 847 RegioFox (the 2026 train).'
R10T_O, R10T_I = f'933 {PH} – {JA}', f'924 {JA} – {PH}'
R10K_O, R10K_I = f'933 {PH} – {HK}', f'924 {HK} – {PH}'


def depot(num, a, b):
    """an empty run between Praha hl. n. and Praha-Vršovice on the real minutes of an R10 train (the depot, Praha odstavné nádraží)"""
    return {'raw': (num, a, b), 'route': ['DEPOT', PH] if b == PH else [PH, 'DEPOT'], 'name': PO}


LINES = [
    {
        'id': 'r10t', 'name': 'R10 Trutnov', 'area': A_R10, 'svc': '10', 'inv_svcs': {'10'}, 'every': 120, 'cat': 'R', 'min_turn': 0,
        'couple_with': 'R10 Hradec coaches',
        'legs': [depot('933', PV, PH), '933', '924', depot('924', PH, PV)],
        'turns': [0, 10, 0, 5],
        'couple': {(f'empty 933 {PO} – {PH}', PO): ('R10 Hradec coaches', 10), ('924', HK): ('R10 Hradec coaches', 30)},
        'wait_points': {('933', HK): 'important station', ('924', HK): 'important station', ('933', CH): 'crossing with R10 Hradec', ('924', CH): 'crossing with R10 Hradec', ('933', SK): 'crossing with 032', ('924', SK): 'crossing with 032', ('933', MS): 'crossing with the train to Praha', ('924', MS): 'crossing with the train to Trutnov', ('933', 'Nymburk hl. n.'): 'timing point in your save', ('924', 'Nymburk hl. n.'): 'timing point in your save'},
        'notes': ['The through coaches Praha – Trutnov (diesel). Between Praha and Hradec Králové it rides behind R10 Hradec coaches (electric), which leads: this line carries “Couple with”.',
                  'Every 2 h from Praha hl. n. at S:17 and from Trutnov hl. n. at S:42; R10 Hradec runs the other hours to Hradec Králové.',
                  'Turns: 1 h 22 min at Trutnov hl. n.; 14 min at Hradec Králové going out, 13 min coming back.',
                  VR10T, LEAVE[120]],
    },
    {
        'id': 'r10t-built', 'name': 'R10 Trutnov (built part)', 'area': A_R10, 'svc': 'none', 'every': 120, 'cat': 'R', 'min_turn': 0,
        'legs': [depot('933', PV, PH), {'cut': ('933', PH, JA)}, {'cut': ('924', JA, PH)}, depot('924', PH, PV)],
        'turns': [0, 10, 0, 5], 'cut_at': [JA],
        'temporary': 'built part', 'same_vehicles_as': 'R10 Trutnov', 'inv_svcs': {'built part: the full line has the inventory'},
        'couple_with': 'R10 Hradec coaches',
        'couple': {(f'empty 933 {PO} – {PH}', PO): ('R10 Hradec coaches', 10), (R10T_I, HK): ('R10 Hradec coaches', 30)},
        'wait_points': {(R10T_O, HK): 'important station', (R10T_I, HK): 'important station', (R10T_O, 'Nymburk hl. n.'): 'timing point in your save', (R10T_I, 'Nymburk hl. n.'): 'timing point in your save', (R10T_O, CH): 'crossing with R10 Hradec', (R10T_I, CH): 'crossing with R10 Hradec'},
        'notes': ['In the save it is R10/1. Stop type Regular at both Hradec Králové entries, Terminal at Jaroměř. Leave up to 30 at every entry (your save of 17 Dec still lacks it at Praha hl. n. and both Hradec Králové entries), and Praha hl. n. at the end every 120, offset 48.',
                  'It waits 1 h 23 min at Jaroměř, where the Full line goes on to Trutnov.',
                  'It carries “Couple with R10/1a” at Praha odstavné nádraží (wait up to 10 min) and at Hradec Králové towards Praha (wait up to 30 min), so it rides behind the electric engine and its coaches, as on R18. Needs the engine build of 17 Dec 2026 or later.',
                  'The real 16:13 from Praha leaves 4 min before the pattern.',
                  VR10T, LEAVE[120]],
    },
    {
        'id': 'r10k', 'name': 'R10 Hradec coaches', 'area': A_R10, 'svc': 'none', 'every': 120, 'cat': 'R', 'min_turn': 0,
        'legs': [depot('933', PV, PH), {'cut': ('933', PH, HK)}, {'cut': ('924', HK, PH)}, depot('924', PH, PV)],
        'turns': [0, 10, 0, 5], 'cut_at': [HK], 'inv_svcs': {'rides with R10 Trutnov, which has the inventory'},
        'wait_points': {(R10K_O, 'Nymburk hl. n.'): 'timing point in your save', (R10K_I, 'Nymburk hl. n.'): 'timing point in your save', (R10K_O, CH): 'crossing with R10 Hradec', (R10K_I, CH): 'crossing with R10 Hradec'},
        'notes': ['The electric engine and the coaches that run only Praha – Hradec Králové. It leads; R10 Trutnov joins behind it. They part at Hradec Králové: R10 Trutnov goes on at S:04, this one waits 18 min and leaves at S:08 with the R10 Trutnov that came back at L:55 behind it.',
                  'In the save it is R10/1a. It carries no “Couple with” (R10 Trutnov does). Still to type in your save of 17 Dec: Praha hl. n. at the end every 120, offset 48; Leave up to 30 at Praha hl. n. and Hradec Králové.',
                  'Both lines need the same stops in the same order Praha – Hradec Králové.',
                  VR10K, LEAVE[120]],
    },
    {
        'id': 'r10h', 'name': 'R10 Hradec', 'area': A_R10, 'svc': '10', 'inv_svcs': {'10'}, 'every': 120, 'cat': 'R', 'min_turn': 0,
        'legs': [depot('949', PV, PH), '949', '944', depot('944', PH, PV)],
        'turns': [0, 10, 0, 5],
        'wait_points': {('949', CH): 'crossing with R10 Trutnov', ('944', CH): 'crossing with R10 Trutnov', ('949', 'Nymburk hl. n.'): 'timing point in your save', ('944', 'Nymburk hl. n.'): 'timing point in your save'},
        'notes': ['In the save it is R10/2 (typed, no trains). To type: Praha odstavné nádraží (Praha ONJ – skupina B) offset 119 → 4; Praha hl. n. 14 → 17; Praha hl. n. at the end every 120, offset 103 (new). Nymburk 55 and 62, Chlumec nad Cidlinou 89 and 29, Hradec Králové 8 stay. Leave up to 30 also at Praha hl. n. (both) and Hradec Králové. Trains 0 → 2.',
                  'At Hradec Králové take out the first entry and the one after it (the odstavné nádraží you removed). The entry with offset 8 is All off in the save, so nobody could board there for Praha: make it Terminal.',
                  'Every 2 h from Praha hl. n. at L:17 and from Hradec Králové at L:08, between the R10 Trutnov trains.',
                  'Turns: 18 min at Hradec Králové.',
                  VR10H, LEAVE[120]],
    },
    {
        'id': 'l032', 'name': '032', 'area': A_032, 'svc': '5204', 'inv_svcs': {'5204'}, 'every': 120, 'cat': 'Sp',
        'rep_out': '2088', 'rep_in': '2093', 'min_turn': 5,  # Hradec Králové: in :56, out :04
        'wait_points': {('out', SK): 'crossing with R10 to Praha', ('in', SK): 'crossing with R10 to Trutnov', ('out', MS): 'crossing with the train to Hradec Králové', ('in', MS): 'crossing with the train to Svoboda nad Úpou'},
        'notes': ['Every 2 h from Hradec Králové at L:04 and from Svoboda nad Úpou at L:20.',
                  'It stands 8 min at Trutnov hl. n. both ways.',
                  'Turns: 38 min at Svoboda nad Úpou, 8 min at Hradec Králové.',
                  'The real train is two coupled units between Hradec Králové and Starkoč: one runs on to Svoboda nad Úpou, the other to Broumov. In the full line they part and join at Starkoč, so the Broumov unit becomes a line of its own.',
                  V032, LEAVE[120]],
    },
    {
        'id': 'l032-built', 'name': '032 (built part)', 'area': A_032, 'svc': 'none', 'every': 120, 'cat': 'Sp', 'min_turn': 5,
        'legs': [{'cut': ('2088', HK, JA)}, {'cut': ('2093', JA, HK)}], 'cut_at': [JA],
        'temporary': 'built part', 'same_vehicles_as': '032', 'inv_svcs': {'built part: the full line has the inventory'},
        'wait_points': {},
        'notes': ['A new line in the save. One train of two units: Starkoč, where they part, is beyond the track.',
                  'It waits 1 h 26 min at Jaroměř, where the Full line goes on to Svoboda nad Úpou.',
                  V032, LEAVE[120]],
    },
    {
        'id': 'l044', 'name': '044', 'area': A_032, 'svc': '5240', 'inv_svcs': {'5240'}, 'every': 120,
        'rep_out': '5474', 'rep_in': '5475', 'min_turn': 5,  # Svoboda: in :57, out :02
        'wait_points': {},
        'notes': ['Every 2 h from Trutnov hl. n. at L:43 and from Svoboda nad Úpou at S:02, between the 032 trains, so Trutnov – Svoboda nad Úpou has a train every hour.',
                  'Turns: 5 min at Svoboda nad Úpou, 1 h 27 min at Trutnov hl. n. One train, as in reality.',
                  'In reality the 040 train from Kolín comes into Trutnov hl. n. 2 min before this one leaves, and the train to Kolín leaves 5 min after this one comes back, every round of the afternoon. If vagonweb shows the same unit, 040 and 044 become one line Kolín – Trutnov – Svoboda nad Úpou (4 trains instead of 4 + 1).',
                  VW, LEAVE[120]],
    },
    {
        'id': 'l047', 'name': '047', 'area': A_047, 'svc': '5234', 'inv_svcs': {'5234'}, 'every': 120, 'circuit': True,
        'legs': ['15741', '15796', '15797', '15742'],
        'turns': [5, 10, 5, 10],
        'wait_points': {('15741', 'Janovice u Trutnova'): 'crossing with the train to Trutnov', ('15742', 'Janovice u Trutnova'): 'crossing with the train to Teplice nad Metují'},
        'notes': ['Every 2 h from Trutnov hl. n. at L:25 and from Teplice nad Metují at L:31.',
                  'As the real trains do, it goes on from Teplice nad Metují back to Teplice nad Metují město, waits there 49 min, and comes back to Teplice nad Metují before it leaves for Trutnov.',
                  'Turns: 5 min at Teplice nad Metují (twice), 49 min at Teplice nad Metují město, 51 min at Trutnov hl. n.',
                  VW, LEAVE[120]],
    },
    {
        'id': 'l040v', 'name': '040 Vrchlabí', 'area': A_040, 'svc': '5242', 'inv_svcs': {'5242'}, 'every': 120,
        'rep_out': '5742', 'rep_in': '5745',
        'wait_points': {('out', 'Pilníkov'): 'crossing with the train to Trutnov', ('in', 'Pilníkov'): 'crossing with the train to Vrchlabí'},
        'notes': ['Every 2 h from Trutnov hl. n. at L:48 and from Vrchlabí at L:26.',
                  'Turns: 56 min at Vrchlabí, 1 h 36 min at Trutnov hl. n.',
                  VW, LEAVE[120]],
    },
    {
        'id': 'l042', 'name': '042', 'area': A_040, 'svc': '5243', 'inv_svcs': {'5243'}, 'every': 120, 'circuit': True,
        'legs': ['25720', '25719', '25722', '25721'],
        'turns': [3, 5, 10, 6],
        'wait_points': {},
        'notes': ['Two round trips every 2 h: Kunčice nad Labem S:52 and L:14, Vrchlabí L:02 and S:39. One train, as in reality.',
                  'At Kunčice nad Labem it meets the 040 trains: the train to Trutnov leaves :11 – :12, the train to Kolín :49 – :50.',
                  'Turns: 3 and 1 h 18 min at Vrchlabí, 5 and 6 min at Kunčice nad Labem.',
                  VW, LEAVE[120]],
    },
    {
        'id': 'l043', 'name': '043', 'area': A_043, 'svc': '5266', 'inv_svcs': {'5266'}, 'every': 120,
        'legs': [{'cut': ('25410', KR, LU)}, {'cut': ('25411', LU, KR)}], 'cut_at': [LU],
        'wait_points': {},
        'notes': ['Every 2 h from Královec at S:20 and from Lubawka (Poland, first station beyond the border) at L:20.',
                  'The real trains run on to Kamienna Góra and turn there; in the game they turn at Lubawka (55 min) and at Královec (54 min). One train, as in reality.',
                  'Vehicles: Koleje Dolnośląskie, type not known yet.', LEAVE[120]],
    },
]

# the save of 2 Dec 2026 (rail_lines.tsv, rail_line_entries.tsv): which stations of each line a save line calls at, and the
# save's own line for it. state: full / part / none
STATE = {
    'r10t': {'state': 'part', 'stations': ['Praha odstavné nádraží', PH, 'Praha-Vysočany', 'Nymburk hl. n.', 'Poděbrady', CH, HK], 'save_line': 115},
    'r10h': {'state': 'full', 'stations': ['Praha odstavné nádraží', PH, 'Praha-Vysočany', 'Nymburk hl. n.', 'Poděbrady', CH, HK], 'save_line': 116},
    'l032': {'state': 'none', 'stations': [HK], 'save_line': None},
    'l044': {'state': 'none', 'stations': [], 'save_line': None},
    'l047': {'state': 'none', 'stations': [], 'save_line': None},
    'l040v': {'state': 'none', 'stations': [], 'save_line': None},
    'l042': {'state': 'none', 'stations': [], 'save_line': None},
    'l043': {'state': 'none', 'stations': [], 'save_line': None},
}
SAVE = {'r10t': [115], 'r10t-built': [115], 'r10k': [2521], 'r10h': [116]}  # R10/1 (empty, to Trutnov), R10/1a (typed), R10/2 (typed)

# --- every workday train that stops in okres Trutnov ---------------------------------------------------------------
OKRES = {'Rtyně v Podkrkonoší zastávka', 'Rtyně v Podkrkonoší', MS, 'Velké Svatoňovice', 'Suchovršice', TS, TR, 'Trutnov-Zelená Louka zastávka',
         'Trutnov-Staré Město zastávka', 'Mladé Buky zastávka', SV, 'Kuks', 'Žireč', 'Dvůr Králové nad Labem', 'Bílá Třemešná', 'Mostek',
         'Borovnička', 'Borovnice', 'Hodkovice u Trutnova', 'Janovice u Trutnova', 'Radvanice', 'Chvaleč', 'Petříkovice', 'Trutnov zastávka',
         KR, KU, 'Klášterská Lhota', 'Prosečné', 'Hostinné město', HO, 'Chotěvice', 'Pilníkov', 'Vlčice', 'Trutnov-Volanov', VR, 'Podhůří',
         'Libeč', 'Křenov', 'Bernartice u Trutnova'}
BUILT = {}
ELSEWHERE = {
    '040 Kolín – Trutnov (Hradecko · Jičínsko: l040, and its Not modelled list)': '1793 1797 1800 1801 1802 1803 1805 1806 1811 1812 1814 1816 1817 1818 '
        '1819 1820',
    '030 Jaroměř – Dvůr Králové nad Labem – Stará Paka – Liberec (Semilsko, not designed yet)': '5403 5407 5410 5411 5414 5415 5417 5422 5424 5426',
    'R14 Pardubice – Jaroměř – Dvůr Králové nad Labem – Liberec (Liberecko, not designed yet)': '1060 1061 1062 1063 1064 1065 1066 1067 1068 1069 1070 '
        '1071 1072 1073 1074 1075 1076 1077',
}
NOT_HERE = {
    'R10: early and late trains Hradec Králové – Trutnov / Praha – Trutnov outside the 2-hour pattern': '939',
    '032: Sp Hradec Králové – Trutnov (evening), Trutnov – Hradec Králové (evening), Svoboda nad Úpou 5:24 – Pardubice centrum, '
    'and the early Os Jaroměř / Červený Kostelec / Trutnov': '2081 2094 2096 2099 5100 5101 5102 5104',
    '040 Vrchlabí: the early pair Trutnov – Stará Paka, Jilemnice – Kunčice nad Labem (early) and Vrchlabí – Jilemnice (late)': '5729 5730 5733 5768',
    '043: the trains Trutnov – Královec – Kamienna Góra, two a day each way (5:35, 13:37; back 12:09, 19:19)': '25400 25407 25408 25413',
}


def okres_inventory(lines, okres=OKRES, name='Trutnov'):
    """[(train, where it is)] for every workday train that stops in the okres; stops the build on an undecided one"""
    _, wd = base.load()
    have = {s['name'] for r in wd for s in r['stops']}
    assert okres <= have, ('OKRES names not in the data', sorted(okres - have))
    where = {}
    for x in lines:  # a full line before its built part
        for _, _, rs in x['real']:
            for r in rs:
                where.setdefault(r['num'], x['L']['name'])
    tag = {n: f'{k} (built)' for k, v in BUILT.items() for n in v.split()}
    tag.update({n: k for k, v in ELSEWHERE.items() for n in v.split()})
    tag.update({n: f'not modelled: {k}' for k, v in NOT_HERE.items() for n in v.split()})
    twice = sorted(set(where) & set(tag))
    out, gaps = [], []
    for r in sorted(wd, key=lambda r: (r['stops'][0]['name'], r['stops'][-1]['name'], r['stops'][0]['dep'])):
        if not okres & {s['name'] for s in r['stops']}:
            continue
        t = where.get(r['num']) or tag.get(r['num'])
        out.append((r, t))
        if t is None:
            gaps.append(f"{r['num']} {r['svc']} {r['stops'][0]['name']} {base.hm(r['stops'][0]['dep'])} – {r['stops'][-1]['name']}")
    stray = set(tag) - {r['num'] for r, _ in out}
    print(f'Okres {name}: {len(out)} workday trains')
    if twice:
        print('  on a card here and also named in BUILT / ELSEWHERE / NOT_HERE:', ', '.join(twice))
    if stray:
        print('  named in BUILT / ELSEWHERE / NOT_HERE but not a workday train there:', ', '.join(sorted(stray, key=int)))
    if gaps:
        sys.exit(f'Undecided trains in okres {name}: ' + '; '.join(gaps))
    return out


def both(*pairs):
    return {p for a, b in pairs for p in ((a, b), (b, a))}


LISTED = both(
    # R10 Hradec Králové 6:03 – Trutnov (early); 032: the early and late Sp and Os (stretches as the inventory cuts them at stops the
    # line passes)
    (HK, 'Červený Kostelec'), ('Rtyně v Podkrkonoší', TR), (SK, SV), (TR, SK), (SV, JA), (TR, JA), ('Červený Kostelec', SV),
    # 047: Teplice nad Metují – Horní Adršpach (early and late)
    ('Horní Adršpach', TM),
    # 040 Vrchlabí: the early pair Trutnov – Stará Paka
    (KU, TR),
)
NOT_MODELLED = [
    '<b>R10:</b> Hradec Králové 6:03 – Trutnov (early).',
    '<b>032:</b> the evening Sp Hradec Králové 21:04 and 22:04 – Trutnov and Trutnov 20:43 – Hradec Králové; Svoboda nad Úpou 5:24 – Pardubice centrum; the early Os Jaroměř, Červený Kostelec and Trutnov – Svoboda nad Úpou / Jaroměř.',
    '<b>040 Vrchlabí:</b> the early pair Trutnov – Stará Paka, Jilemnice 4:32 – Kunčice nad Labem and Vrchlabí 21:47 – Jilemnice.',
    '<b>043:</b> the trains Trutnov – Královec – Kamienna Góra (Trutnov 5:35 and 13:37, back 12:09 and 19:19), two a day each way. Trutnov – Královec has no other train.',
    '<b>047:</b> Teplice nad Metují – Horní Adršpach and back (early and late), and the morning Teplice nad Metují – Teplice nad Metují město shuttles.',
]
SHARED = {
    A_R10: ['Praha – Hradec Králové every hour: from Praha hl. n. at :17, from Hradec Králové at :08. Every second train runs on to Trutnov.'],
    A_032: ['Trutnov – Svoboda nad Úpou every hour: 032 (Sp) in even hours out, 044 in odd hours.'],
    A_047: ['Trutnov – Adršpach – Teplice nad Metují every 2 h. At Teplice nad Metují it meets the 026 trains (Náchodsko).'],
    A_040: ['Trutnov – Kunčice nad Labem: 040 (Hradecko · Jičínsko) and 040 Vrchlabí, each every 2 h. Kunčice nad Labem – Vrchlabí: 040 Vrchlabí and 042.'],
    A_043: ['Královec – Lubawka every 2 h, on to Kamienna Góra in reality.'],
}

if __name__ == '__main__':
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:  # the table in jr27_notes/trutnovsko.md
        for r, t in inv:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t} |")
        sys.exit()
    base.run(LINES, None, LISTED, shared=SHARED, not_modelled=NOT_MODELLED)

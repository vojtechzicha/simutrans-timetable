"""Train cards of Trutnovsko, okres Trutnov (22 Dec 2026): R10 Trutnov, R10 Hradec coaches, R10 Hradec, 032 (built), V40, V34, V42 + V43, D66.
Shared part: jr27_hkk.py. R14 stands on this page too, from jr27_r14.py. Notes: jr27_notes/trutnovsko.md."""
import jr27_hkk as k
from jr27_hkk import LEAVE, ASIS, MORE

PH, PO, PV, NY = 'Praha hl. n.', 'Praha odstavné nádraží', 'Praha-Vršovice', 'Nymburk hl. n.'
HK, CH, JA, SK, ST = 'Hradec Králové hl. n.', 'Chlumec nad Cidlinou', 'Jaroměř', 'Česká Skalice', 'Starkoč'
TR, SV, MS, PI = 'Trutnov hl. n.', 'Svoboda nad Úpou', 'Malé Svatoňovice', 'Pilníkov'
TM, TMM, JT = 'Teplice nad Metují', 'Teplice nad Metují město', 'Janovice u Trutnova'
KU, VR, KR, LU = 'Kunčice nad Labem', 'Vrchlabí', 'Královec', 'Lubawka'
A_R10, A_032, A_047, A_040 = 'Praha – Hradec Králové – Trutnov', 'Hradec Králové – Trutnov – Svoboda nad Úpou', 'Trutnov – Teplice nad Metují', 'Trutnov – Vrchlabí'
A_043 = 'Trutnov – Královec – Lubawka'
VR10T = 'Vehicles: ČD 754 + Apee 139, Bbdgmee 236, 2× Bdpee 231 (the 2026 train; the 2027 one is not published yet). Yours also have a Bee 238; the real trains have four or five coaches, so they can stay.'
VR10K = 'Vehicles: ČD 362 + Bee 238, Bmz 234 (the 2026 train; a second Bmz on Fridays). Yours are 362 + 2× Bmz 234 and 362 + Apee 139, Bbdgmee 236, 2× Bdpee 231; the real number changes from day to day, so they can stay.'
VR10H = 'Vehicles: ČD 362 + Apee 139, Bbdgmee 236, 2× Bdpee 231, Bee 238, 3× Bmz 234 (the 2026 train); yours are nearly the same and can stay.'
V847 = 'Vehicles: one ČD 847 RegioFox per train: 847 + 847b.'
V814 = 'Vehicles: one ČD 814 RegioNova per train: 914 + 814.0.'
W047 = 'Works in 2027: Teplice nad Metují – Adršpach is closed 22 March – 30 April, with buses. The card has the regular timetable.'
R10T_O, R10T_I = f'933 {PH} – {JA}', f'924 {JA} – {PH}'
R10K_O, R10K_I = f'933 {PH} – {HK}', f'924 {HK} – {PH}'
NYM, CR1, CR2 = 'timing point in your save', 'crossing with R10 Hradec', 'crossing with R10 Trutnov'
EMPTY = {(PO, PH): 'all_off', (PH, PO): 'all_off'}  # the depot run
COUPLES = {(PO, 64): ('R10/1a', 10), (HK, 68): ('R10/1a', 30)}


def make(by, wd):
    """032: two of the real trains towards Svoboda nad Úpou also stop at Suchovršice on request, as those the other way do. Rychnovek: by day only the Sp Hradec Králové 14:20 –
    Meziměstí stops there; 032 and V3 (Náchodsko) do it for that train, both, because a coupled pair needs the same stops"""
    by['2088+'] = k.with_stops(by['2088'], 'Suchovršice', 'Rychnovek')
    by['2093+'] = k.with_stops(by['2093'], 'Rychnovek')


k.MAKE.append(make)


def depot(num, a, b):
    """an empty run between Praha hl. n. and Praha-Vršovice on the real minutes of an R10 train (the depot, Praha odstavné nádraží)"""
    return {'raw': (num, a, b), 'route': ['DEPOT', PH] if b == PH else [PH, 'DEPOT'], 'name': PO}


LINES = [
    {
        'id': 'r10t', 'name': 'R10 Trutnov', 'area': A_R10, 'svc': '10', 'inv_svcs': {'10'}, 'every': 120, 'cat': 'R', 'min_turn': 0,
        'couple_with': 'R10 Hradec coaches', 'terminal': [TR], 'types': EMPTY,
        'legs': [depot('933', PV, PH), '933', '924', depot('924', PH, PV)],
        'turns': [0, 10, 0, 5],
        'couple': {(f'empty 933 {PO} – {PH}', PO): ('R10 Hradec coaches', 10), ('924', HK): ('R10 Hradec coaches', 30)}, 'couples': COUPLES,
        'wait_points': {('933', HK): 'important station', ('924', HK): 'important station', ('933', CH): CR1, ('924', CH): CR1, ('933', SK): 'crossing with 032',
                        ('924', SK): 'crossing with 032', ('924', JA): 'crossing with R14 to Liberec', ('933', MS): 'crossing with the train to Praha', ('924', MS): 'crossing with the train to Trutnov',
                        ('933', NY): NYM, ('924', NY): NYM},
        'notes': ['The through coaches Praha – Trutnov (diesel). Between Praha and Hradec Králové it rides behind R10 Hradec coaches (electric), which leads: this line carries “Couple with”.',
                  'Every 2 h from Praha hl. n. at S:17 and from Trutnov hl. n. at S:42; R10 Hradec runs the other hours to Hradec Králové.',
                  'Turns: 1 h 22 min at Trutnov hl. n.; 14 min at Hradec Králové going out, 13 min coming back.',
                  'To build: Jaroměř – Starkoč – Trutnov. Single track: the trains cross at Česká Skalice (with 032) and Malé Svatoňovice. Trutnov hl. n. needs six tracks for all its lines.',
                  'When the track goes on beyond Jaroměř: type the table of the full line; Jaroměř becomes an ordinary stop (Regular). Towards Praha it keeps its time L:41, because it meets R14 there; towards Trutnov it has none.',
                  VR10T, MORE],
    },
    {
        'id': 'r10t-built', 'name': 'R10 Trutnov (built part)', 'area': A_R10, 'svc': 'none', 'every': 120, 'cat': 'R', 'min_turn': 0,
        'legs': [depot('933', PV, PH), {'cut': ('933', PH, JA)}, {'cut': ('924', JA, PH)}, depot('924', PH, PV)],
        'turns': [0, 10, 0, 5], 'cut_at': [JA], 'terminal': [JA], 'types': EMPTY,
        'temporary': 'built part', 'same_vehicles_as': 'R10 Trutnov', 'inv_svcs': {'built part: the full line has the inventory'},
        'couple_with': 'R10 Hradec coaches',
        'couple': {(f'empty 933 {PO} – {PH}', PO): ('R10 Hradec coaches', 10), (R10T_I, HK): ('R10 Hradec coaches', 30)}, 'couples': COUPLES,
        'wait_points': {(R10T_O, HK): 'important station', (R10T_I, HK): 'important station', (R10T_O, NY): NYM, (R10T_I, NY): NYM, (R10T_O, CH): CR1, (R10T_I, CH): CR1},
        'notes': ['It carries “Couple with R10/1a” at Praha odstavné nádraží (wait up to 10 min) and at Hradec Králové towards Praha (wait up to 30 min), so it rides behind the electric engine and its coaches, as on R18.',
                  'Praha hl. n. coming back stays untimed: the train goes straight on to the odstavné nádraží.',
                  'It waits 1 h 23 min at Jaroměř, where the full line goes on to Trutnov.',
                  'The real 16:13 from Praha leaves 4 min before the pattern.',
                  VR10T, ASIS],
        'game': {'line': 2257},
    },
    {
        'id': 'r10k', 'name': 'R10 Hradec coaches', 'area': A_R10, 'svc': 'none', 'every': 120, 'cat': 'R', 'min_turn': 0,
        'legs': [depot('933', PV, PH), {'cut': ('933', PH, HK)}, {'cut': ('924', HK, PH)}, depot('924', PH, PV)],
        'turns': [0, 10, 0, 5], 'cut_at': [HK], 'inv_svcs': {'rides with R10 Trutnov, which has the inventory'}, 'terminal': [HK], 'types': EMPTY,
        'wait_points': {(R10K_O, NY): NYM, (R10K_I, NY): NYM, (R10K_O, CH): CR1, (R10K_I, CH): CR1},
        'notes': ['The electric engine and the coaches that run only Praha – Hradec Králové. It leads; R10 Trutnov joins behind it. They part at Hradec Králové: R10 Trutnov goes on at S:04, this one waits 18 min and leaves at S:08 with the R10 Trutnov that came back at L:55 behind it.',
                  'It carries no “Couple with” (R10 Trutnov does). Praha hl. n. coming back stays untimed.',
                  'Both lines need the same stops in the same order Praha – Hradec Králové.',
                  VR10K, ASIS],
        'game': {'line': 2261},
    },
    {
        'id': 'r10h', 'name': 'R10 Hradec', 'area': A_R10, 'svc': '10', 'inv_svcs': {'10'}, 'every': 120, 'cat': 'R', 'min_turn': 0, 'terminal': [HK], 'types': EMPTY,
        'legs': [depot('949', PV, PH), '949', '944', depot('944', PH, PV)],
        'turns': [0, 10, 0, 5],
        'wait_points': {('949', CH): CR2, ('944', CH): CR2, ('949', NY): NYM, ('944', NY): NYM},
        'notes': ['Every 2 h from Praha hl. n. at L:17 and from Hradec Králové at L:08, between the R10 Trutnov trains.',
                  'Praha hl. n. coming back stays untimed: the train goes straight on to the odstavné nádraží.',
                  'Turns: 18 min at Hradec Králové.',
                  VR10H, ASIS],
        'game': {'line': 116},
    },
    {
        'id': 'l032', 'name': '032', 'area': A_032, 'svc': '5204', 'inv_svcs': {'5204'}, 'every': 120, 'cat': 'Sp', 'terminal': [HK, SV], 'couple_with': '032',
        'rep_out': '2088+', 'rep_in': '2093+', 'min_turn': 5,  # Hradec Králové: in :56, out :04
        'wait_points': {('out', SK): 'crossing with R10 to Praha', ('in', SK): 'crossing with R10 to Trutnov', ('out', ST): 'V3 parts here', ('in', ST): 'V3 joins here',
                        ('out', MS): 'crossing with the train to Hradec Králové', ('in', MS): 'crossing with the train to Svoboda nad Úpou'},
        'notes': ['Every 2 h from Hradec Králové at L:04 and from Svoboda nad Úpou at L:20.',
                  'The real train is two units between Hradec Králové and Starkoč: one runs to Svoboda nad Úpou (this line), the other to Broumov (V3, on Náchodsko). This line leads, V3 rides behind it.',
                  'When the track goes on beyond Starkoč: type the table of the full line, and make Jaroměř an ordinary stop (Regular) without a timetable. Take the second 847 off your train and put it on V3. “Couple with” goes on V3 only; here there is nothing to set.',
                  'It stops at Rychnovek on request, as V3 does; in reality only the Sp Hradec Králové 14:20 – Meziměstí stops there by day.',
                  'It stands 8 min at Trutnov hl. n. both ways. Turns: 38 min at Svoboda nad Úpou, 8 min at Hradec Králové.',
                  'To build: Jaroměř – Starkoč – Trutnov – Svoboda nad Úpou, with two tracks at Česká Skalice and Malé Svatoňovice, three at Starkoč and six at Trutnov hl. n. for all its lines. The pair is four cars long, like your train now: the platforms Hradec Králové – Starkoč must hold it.',
                  V847, MORE],
    },
    {
        'id': 'l032-built', 'name': '032 (built part)', 'area': A_032, 'svc': 'none', 'every': 120, 'cat': 'Sp', 'min_turn': 5, 'terminal': [HK, JA],
        'legs': [{'cut': ('2088', HK, JA)}, {'cut': ('2093', JA, HK)}], 'cut_at': [JA],
        'temporary': 'built part', 'same_vehicles_as': '032', 'inv_svcs': {'built part: the full line has the inventory'},
        'wait_points': {},
        'notes': ['One train of two units. They part at Starkoč, beyond the track, so there is no coupling to set yet.',
                  'It waits 1 h 26 min at Jaroměř, where the full line goes on to Svoboda nad Úpou.',
                  'Vehicles: two ČD 847 RegioFox: 2× (847 + 847b), as in your game.', ASIS],
        'game': {'line': 2272},
    },
    {
        'id': 'v40', 'name': 'V40 (032)', 'area': A_032, 'svc': '5240', 'inv_svcs': {'5240'}, 'every': 120, 'terminal': [TR, SV],
        'rep_out': '5474', 'rep_in': '5475', 'min_turn': 5,  # Svoboda: in :57, out :02
        'wait_points': {},
        'notes': ['Every 2 h from Trutnov hl. n. at L:43 and from Svoboda nad Úpou at S:02, between the 032 trains, so Trutnov – Svoboda nad Úpou has a train every hour.',
                  'It leaves 2 min after V41 from Kolín comes in and is back 5 min before V41 to Kolín leaves, but it is a unit of its own.',
                  'Turns: 5 min at Svoboda nad Úpou, 1 h 27 min at Trutnov hl. n. One train, as in reality.',
                  'To build: Trutnov – Svoboda nad Úpou.',
                  V814, LEAVE],
    },
    {
        'id': 'l047', 'name': 'V34 (047)', 'area': A_047, 'svc': '5234', 'inv_svcs': {'5234'}, 'every': 120, 'circuit': True, 'terminal': [TR, TM, TMM], 'B': TM,
        'legs': ['15741', '15796', '15797', '15742'],
        'turns': [5, 10, 5, 10],
        'wait_points': {('15741', JT): 'crossing with the train to Trutnov', ('15742', JT): 'crossing with the train to Teplice nad Metují'},
        'notes': ['Every 2 h from Trutnov hl. n. at L:25 and from Teplice nad Metují at L:31.',
                  'As the real units do, it goes on from Teplice nad Metují back to Teplice nad Metují město, waits there 49 min, and comes back to Teplice nad Metují before it leaves for Trutnov.',
                  'Turns: 5 min at Teplice nad Metují (twice), 49 min at Teplice nad Metují město, 51 min at Trutnov hl. n.',
                  'To build: Trutnov – Adršpach – Teplice nad Metují, with two tracks at Janovice u Trutnova. At Teplice nad Metují this train and the two Broumov trains stand together at :28, so three tracks.',
                  V814, LEAVE],
        'works': W047,
    },
    {
        # the same units run both, proved by their next trains: 5740 → 25717 → 25720 → 25719 → 25722 → 5745
        'id': 'v42', 'name': 'V42 + V43 (044)', 'area': A_040, 'svc': ['5242', '5243'], 'inv_svcs': {'5242', '5243'}, 'every': 120, 'circuit': True, 'terminal': [TR, VR, KU], 'B': VR,
        'legs': ['5742', '25721', '25724', '25723', '25726', '5747'], 'turns': [5, 5, 3, 5, 5, 10],
        'wait_points': {('5742', PI): 'crossing with the train to Trutnov', ('5747', PI): 'crossing with the train to Vrchlabí'},
        'notes': ['One round for both, as the real units run: from Trutnov hl. n. at L:48 to Vrchlabí, there two short round trips to Kunčice nad Labem (Vrchlabí S:39 and L:02, Kunčice S:52 and L:14), then from Vrchlabí at L:26 back to Trutnov.',
                  'At Kunčice nad Labem the short trains meet V41: to Trutnov at L:12, to Kolín at S:50.',
                  'Turns: 3 – 9 min at Vrchlabí and Kunčice nad Labem, 1 h 36 min at Trutnov hl. n. 2 trains for both.',
                  'To build: Trutnov – Kunčice nad Labem – Vrchlabí, with two tracks at Pilníkov and Kunčice nad Labem and six at Trutnov hl. n. for all its lines (Trutnov – Kunčice is the track of V41).',
                  V814, LEAVE],
    },
    {
        # one Polish unit all afternoon: 25408 → 25409 → 25410 → 25411 → 25412 → 25413
        'id': 'l043', 'name': 'D66 (043)', 'area': A_043, 'svc': '5266', 'inv_svcs': {'5266'}, 'every': 480, 'circuit': True, 'terminal': [TR, LU, KR], 'B': LU, 'min_turn': 5,
        'legs': [{'cut': ('25408', TR, LU)}, {'cut': ('25409', LU, KR)}, {'cut': ('25410', KR, LU)}, {'cut': ('25411', LU, KR)}, {'cut': ('25412', KR, LU)}, {'cut': ('25413', LU, TR)}],
        'cut_at': [LU], 'wait_points': {},
        'real_nums': [(TR, LU, '25400 25408'), (LU, TR, '25407 25413'), (KR, LU, '25402 25404 25406 25410 25412'), (LU, KR, '25401 25403 25405 25409 25411')],
        'notes': ['The whole afternoon of the one real train, repeated every 8 h: Trutnov hl. n. 13:37 – Lubawka, twice Lubawka – Královec and back, and Lubawka 19:32 – Trutnov hl. n. 20:05. All six trains are on their real minutes.',
                  'The only trains at Libeč, Křenov and Bernartice u Trutnova.',
                  'In reality the train runs on to Kamienna Góra; in the game it turns at Lubawka, the first station beyond the border.',
                  'To build: Trutnov – Královec – Lubawka. One train, so one track is enough.',
                  'Vehicles: a Polish train of Koleje Dolnośląskie, type not known.', LEAVE],
    },
]
LEFT_OUT = {
    'R10: Hradec Králové 6:03 – Trutnov (early)': '939',
    '032: Sp Hradec Králové 21:04 and 22:04 – Trutnov, Trutnov 20:43 – Hradec Králové, Svoboda nad Úpou 5:24 – Pardubice centrum, and the early Os Jaroměř / Červený Kostelec / Trutnov':
        '2081 2094 2096 2099 5100 5101 5102 5104',
    'V42: the early pair Trutnov – Stará Paka, Jilemnice 4:32 – Kunčice nad Labem and Vrchlabí 21:47 – Jilemnice': '5729 5730 5733 5768',
    'V34: Teplice nad Metují – Horní Adršpach and back (early and late)': '15748 15749 15752 15753',
}
NOT_MODELLED = [
    '<b>R10:</b> Hradec Králové 6:03 – Trutnov (early).',
    '<b>032:</b> the evening Sp Hradec Králové 21:04 and 22:04 – Trutnov and Trutnov 20:43 – Hradec Králové; Svoboda nad Úpou 5:24 – Pardubice centrum; the early Os Jaroměř, Červený Kostelec and Trutnov – Svoboda nad Úpou / Jaroměř.',
    '<b>V42:</b> the early pair Trutnov – Stará Paka, Jilemnice 4:32 – Kunčice nad Labem and Vrchlabí 21:47 – Jilemnice.',
    '<b>V34:</b> Teplice nad Metují – Horní Adršpach and back (early and late).',
    '<b>On other pages:</b> V41 Kolín – Trutnov on Hradecko · Jičínsko; V3 Hradec Králové – Broumov (it rides with 032 to Starkoč) and V30 on Náchodsko; 020 and 031 on Hradecko · Jičínsko.',
    '<b>L3 Liberec – Turnov – Stará Paka – Dvůr Králové nad Labem – Jaroměř:</b> belongs to the Liberecký kraj, which has no page yet. Until then Borovnice, Borovnička, Mostek, Bílá Třemešná, Žireč and Kuks, where by day only L3 stops, have no train; Dvůr Králové nad Labem has R14.',
]
SHARED = {
    A_R10: ['Praha – Hradec Králové every hour: from Praha hl. n. at :17, from Hradec Králové at :08. Every second train runs on to Trutnov.'],
    A_032: ['Trutnov – Svoboda nad Úpou every hour: 032 (Sp) in even hours out, V40 in odd hours. Between Hradec Králové and Starkoč V3 (Náchodsko) rides with 032.'],
    A_047: ['Trutnov – Adršpach – Teplice nad Metují every 2 h. At Teplice nad Metují it meets V3 and V30 (Náchodsko).'],
    A_040: ['Trutnov – Kunčice nad Labem: V41 (Hradecko · Jičínsko) and V42, each every 2 h. Kunčice nad Labem – Vrchlabí: V42 and V43.'],
    A_043: ['Trutnov – Královec twice, Královec – Lubawka six times in 8 hours.'],
}
INV = {'10', '5204', '5240', '5234', '5242', '5243', '5266'}
GONE = {}
DELETE = {}
TO_CHECK = [
    '<b>D66:</b> the round is the real afternoon, repeated every 8 h. The other way: a shuttle Královec – Lubawka every 2 h, then Trutnov – Královec has no train.',
]
WORKS = ('<b>Works in 2027.</b> V34: Teplice nad Metují – Adršpach is closed 22 March – 30 April. R14: Stará Paka – Semily is closed 2 September – 1 October. Buses run instead; the cards show the regular timetable. '
         'Hradec Králové hl. n. is being rebuilt until 2031, with buses on some nights.')

if __name__ == '__main__':
    import jr27_trutnovsko as me
    k.main(me, 'trutnovsko')

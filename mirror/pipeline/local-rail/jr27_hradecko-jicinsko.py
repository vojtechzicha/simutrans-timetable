"""JR2027 part: the trains of okresy Hradec Králové and Jičín for the Hradecko · Jičínsko sheet (12 Dec 2026), built like
jr27_orlickoustecko.py.

New cards: 020 (Hradec Králové – Chlumec nad Cidlinou), 031 Jaroměř (Sp Pardubice centrum – Hradec Králové – Jaroměř), 031 Os
(Hradec Králové – Jaroměř), 041 Turnov and 041 Jičín (Hradec Králové – Jičín – Turnov), 040 (Sp Kolín – Chlumec – Stará Paka –
Trutnov), 028 (Chlumec nad Cidlinou – Městec Králové), 028 Lomnice (Os Městec Králové – Chlumec – Stará Paka – Lomnice nad Popelkou),
064 Lomnice (Stará Paka – Lomnice nad Popelkou). No card of another sheet moves here.
Inventory, the save's state, through-vehicle candidates and checks: jr27_notes/hradecko-jicinsko.md.

JR2027, Mon–Fri 11–15 Jan 2027. okres_inventory() stops the build when a workday train that stops anywhere in okres Hradec Králové
or Jičín is on no card of this part and not in ELSEWHERE / NOT_HERE.

In the save of 2 Dec 2026: 020 (Os020/1, 2 trains) and 028 (Os028, 1 train) with all their track; Kolín – Chlumec (Sp040, empty),
Městec Králové – Chlumec and Pardubice hl. n. – Hradec Králové (Sp031, empty) as part of the track of 040, 028 Lomnice and 031 Jaroměř:
those three have a Full line and a Built part.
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

HK, CH, MK, KO = 'Hradec Králové hl. n.', 'Chlumec nad Cidlinou', 'Městec Králové', 'Kolín'
PC, PH, JA, SM = 'Pardubice centrum', 'Pardubice hl. n.', 'Jaroměř', 'Smiřice'
JI, TU, HN, OS, LI = 'Jičín', 'Turnov', 'Hněvčeves', 'Ostroměř', 'Libuň'
SP, LO, NB, TR = 'Stará Paka', 'Lomnice nad Popelkou', 'Nový Bydžov', 'Trutnov hl. n.'
MA, KU = 'Martinice v Krkonoších', 'Kunčice nad Labem'
A_020, A_031, A_041, A_040 = 'Chlumec nad Cidlinou – Hradec Králové', 'Pardubice – Hradec Králové – Jaroměř', 'Hradec Králové – Jičín – Turnov', \
    'Kolín – Chlumec nad Cidlinou – Stará Paka – Trutnov'
LEAVE = {60: 'Leave up to: automatic.', 120: 'Leave up to: 30 min.', 240: 'Leave up to: 30 min.'}
VW = 'Vehicles: ČD, type not known yet.'
# vagonweb 2026 (Os 5220, Sp 1482, Os 6272, Sp 1811), read 15 Dec 2026; no 2027 pages yet
V020 = 'Vehicles: ČD 640.2 RegioPanter, as in your save.'
V031 = 'Vehicles: ČD 640.1 RegioPanter (the 2026 train).'
V040 = 'Vehicles: ČD 847 RegioFox (the 2026 train).'

LINES = [
    {
        'id': 'l020', 'name': '020', 'area': A_020, 'svc': '5210', 'every': 60, 'inv_svcs': {'5210'},
        'rep_out': '5220', 'rep_in': '5225', 'min_turn': 5,  # Hradec Králové: in :28, out :35
        'wait_points': {('out', 'Káranice'): 'crossing with the train to Hradec Králové', ('in', 'Káranice'): 'crossing with the train to Chlumec nad Cidlinou'},
        'notes': ['In the game already as Os020/1 (2 trains). To type: Káranice, both directions, every 60, offset 59 towards Chlumec nad Cidlinou and 0 towards Hradec Králové (new timing points). Hradec Králové 35 and Chlumec nad Cidlinou 50 stay; stops and trains stay.',
                  'Every hour from Hradec Králové at :35 and from Chlumec nad Cidlinou at :50.',
                  'The real trains leave Hradec Králové at :35 in odd hours and at :32 in even hours (3 min earlier). Between 12:00 and 20:00 there is no train from Chlumec nad Cidlinou at 13:50, 17:50 and 19:50 (and 12:29 instead of 12:50), and none from Hradec Králové at 12:35 and 19:35.',
                  'Turns: 7 min at Hradec Králové, 42 min at Chlumec nad Cidlinou.',
                  V020, LEAVE[60]],
    },
    {
        'id': 'l031j', 'name': '031 Jaroměř', 'area': A_031, 'svc': [None, '5206'], 'every': 120, 'inv_svcs': {None, '5206'},
        'rep_out': '2830', 'rep_in': '2835', 'min_turn': 5,  # Jaroměř: in :57, out :02
        'wait_points': {('out', SM): 'crossing with 032 to Hradec Králové', ('in', SM): 'crossing with 032 from Hradec Králové'},
        'notes': ['In the save it is Sp031 (Pardubice hl. n. – Hradec Králové, no timetable, no trains). Put Pardubice centrum first. Move both Pardubice hl. n. entries from tracks 2 and 36, which end in the station, to through tracks (6 out, 8 back), as ordinary stops without a timetable. After Hradec Králové add Předměřice nad Labem, Lochenice, Smiřice, Černožice, Semonice, Jaroměř and the same back, with a second Hradec Králové entry. Minimum load 0 everywhere.',
                  'Every 2 h from Pardubice centrum at S:05 (Sp) and from Jaroměř at L:02 (Os). One train, as in reality.',
                  'It stands 10 min at Hradec Králové going out and 7 min coming back.',
                  'Turns: 5 min at Jaroměř, 13 min at Pardubice centrum.',
                  V031, LEAVE[120]],
    },
    {
        'id': 'l031h', 'name': '031 Os', 'area': A_031, 'svc': '5206', 'every': 120, 'real_cat': 'Os', 'inv_svcs': {'5206'},
        'rep_out': '6272', 'rep_in': '6277', 'min_turn': 5,  # Jaroměř: in :57, out :03
        'wait_points': {('out', SM): 'crossing with R10 to Praha', ('in', SM): 'crossing with R10 to Trutnov'},
        'notes': ['A new line in the save.',
                  'Every 2 h from Hradec Králové at L:33 and from Jaroměř at S:03, between the Sp of 031 Jaroměř, so Hradec Králové – Jaroměř has a train every hour. The real 14:03 from Jaroměř leaves at 14:26.',
                  'Turns: 6 min at Jaroměř, 1 h 06 min at Hradec Králové.',
                  V031, LEAVE[120]],
    },
    {
        'id': 'l041t', 'name': '041 Turnov', 'area': A_041, 'svc': '5250', 'every': 120, 'inv_svcs': {'5250'},
        'rep_out': '5516', 'rep_in': '5519',
        'wait_points': {('out', HN): 'crossing with 041 Jičín', ('in', HN): 'crossing with 041 Jičín', ('in', 'Hrubá Skála'): 'crossing with the train to Turnov',
                        ('out', 'Hrubá Skála'): 'crossing with the train to Hradec Králové'},
        'notes': ['Every 2 h from Hradec Králové at L:02 and from Turnov at S:45.',
                  'Turns: 1 h 30 min at Turnov, 12 min at Hradec Králové.',
                  'The real 14:02 from Hradec Králové also runs to Turnov (it waits 24 min at Jičín), and a train leaves Turnov at 15:28; in the game these hours belong to 041 Jičín.',
                  VW, LEAVE[120]],
    },
    {
        'id': 'l041j', 'name': '041 Jičín', 'area': A_041, 'svc': '5250', 'every': 120, 'inv_svcs': {'5250'},
        'rep_out': '5518', 'rep_in': '5521',
        'wait_points': {('out', HN): 'crossing with 041 Turnov'},
        'notes': ['Every 2 h from Hradec Králové at S:02 and from Jičín at S:33, between the Turnov trains, so Hradec Králové – Jičín has a train every hour.',
                  'Turns: 1 h 13 min at Jičín, 10 min at Hradec Králové.',
                  VW, LEAVE[120]],
    },
    {
        'id': 'l040', 'name': 'V41 (040)', 'area': A_040, 'svc': '5241', 'every': 120, 'cat': 'Sp', 'inv_svcs': {'5241'},
        'rep_out': '1811', 'rep_in': '1818',
        'wait_points': {('out', 'Velký Osek'): 'crossing with the train to Kolín, before the single track', ('out', OS): 'crossing with the train to Kolín',
                        ('in', OS): 'crossing with the train to Trutnov', ('in', MA): 'crossing with the train to Trutnov'},
        'notes': ['Every 2 h from Kolín at S:48 and from Trutnov hl. n. at S:21.',
                  'Turns: 40 min at Trutnov hl. n., 1 h 40 min at Kolín (the real stay; no empty run in the data).',
                  V040, LEAVE[120]],
    },
    {
        'id': 'l040-built', 'name': 'V41 (040) (built part)', 'area': A_040, 'svc': 'none', 'every': 120, 'cat': 'Sp',
        'legs': [{'cut': ('1811', KO, CH)}, {'cut': ('1818', CH, KO)}], 'cut_at': [CH],
        'temporary': 'built part', 'same_vehicles_as': 'V41 (040)', 'inv_svcs': {'built part: the full line has the inventory'},
        'wait_points': {(f'1811 {KO} – {CH}', 'Velký Osek'): 'crossing with the train to Kolín, before the single track'},
        'notes': ['In the save it is Sp040 (no timetable, no trains). To type: Kolín 108 on the first Kolín entry, Velký Osek 118 on the first Velký Osek entry, Chlumec nad Cidlinou 94 on the second Chlumec entry; keep your waypoint between the two Chlumec entries. Minimum load 0 everywhere. Trains 0 → 2.',
                  'The real train stands 1 h 40 min at Kolín. To keep the platform free, let it wait at Kolín – odstavné koleje střed, as R23 does: put that stop first in place of the waypoint there now (All off, every 120, offset 98), make the last Kolín entry All off and take out the last waypoint. The table below is without it.',
                  'It waits 1 h 13 min at Chlumec nad Cidlinou, where the Full line goes on to Trutnov.',
                  V040, LEAVE[120]],
    },
    {
        'id': 'l028', 'name': '028', 'area': A_040, 'svc': '5251', 'every': 120, 'inv_svcs': {'5251'},
        'rep_out': '15657', 'rep_in': '15662',
        'wait_points': {},
        'notes': ['In the game already as Os028 (1 train). To type: Městec Králové offset 5 → 4. Chlumec nad Cidlinou 93 stays; stops and train stay.',
                  'Every 2 h from Městec Králové at L:04 and from Chlumec nad Cidlinou at S:33, between the 028 Lomnice trains, so Městec Králové – Chlumec has a train every hour.',
                  'Turns: 1 h 10 min at Chlumec nad Cidlinou, 12 min at Městec Králové. One train, as in reality.',
                  VW, LEAVE[120]],
    },
    {
        'id': 'l028l', 'name': '028 Lomnice', 'area': A_040, 'svc': '5251', 'every': 120, 'inv_svcs': {'5251'},
        'rep_out': '5715', 'rep_in': '5718',
        'extra_real': {'out': ['5701', '5703', '5707', '5713', '5719', '5721', '5723'], 'in': ['5700', '5708', '5712', '5722', '5724']},  # start at Chlumec, end at Stará Paka
        'wait_points': {('out', OS): 'crossing with the train to Městec Králové', ('in', OS): 'crossing with the train to Lomnice nad Popelkou',
                        ('out', SP): 'crossing with 040 to Kolín', ('in', SP): 'crossing with 040 to Trutnov'},
        'notes': ['Every 2 h from Městec Králové at S:04 and from Lomnice nad Popelkou at S:10.',
                  'The real 16:04 and 18:04 from Městec Králové end at Stará Paka, and the 12:29 and 18:29 to Městec Králové start there; in the game every train runs to Lomnice nad Popelkou, as in the busiest hours.',
                  'It stands 9 min at Chlumec nad Cidlinou both ways.',
                  'Turns: 23 min at Lomnice nad Popelkou, 13 min at Městec Králové.',
                  VW, LEAVE[120]],
    },
    {
        'id': 'l028l-built', 'name': '028 Lomnice (built part)', 'area': A_040, 'svc': 'none', 'every': 120,
        'legs': [{'cut': ('5715', MK, CH)}, {'cut': ('5718', CH, MK)}], 'cut_at': [CH],
        'temporary': 'built part', 'same_vehicles_as': '028 Lomnice', 'inv_svcs': {'built part: the full line has the inventory'},
        'wait_points': {},
        'notes': ['The part the save has now: Městec Králové – Chlumec nad Cidlinou (the track of 028).',
                  'It would wait 1 h 10 min at Chlumec nad Cidlinou. Not recommended: it would only double 028 in the other hours; build it when the track reaches Stará Paka.',
                  VW, LEAVE[120]],
    },
    {
        'id': 'l064l', 'name': '064 Lomnice', 'area': A_040, 'svc': '5005', 'every': 120, 'inv_svcs': {'5005'},
        'rep_out': '5761', 'rep_in': '5764',
        'wait_points': {},
        'notes': ['Every 2 h from Stará Paka at S:30 and from Lomnice nad Popelkou at L:10, between the 028 Lomnice trains, so Stará Paka – Lomnice has a train every hour.',
                  'Turns: 23 min at Lomnice nad Popelkou, 1 h 04 min at Stará Paka. One train, as in reality.',
                  VW, LEAVE[120]],
    },
]

# the save of 2 Dec 2026 (rail_lines.tsv, rail_line_entries.tsv): which stations of each line a save line calls at, and the
# save's own line for it. state: full / part / none
STATE = {
    'l020': {'state': 'full', 'stations': [HK, 'Hradec Králové-Kukleny', 'Praskačka', 'Lhota pod Libčany', 'Dobřenice', 'Kratonohy', 'Káranice',
                                           'Nové Město nad Cidlinou', CH], 'save_line': 602},
    'l031j': {'state': 'full', 'stations': [PC, PH, 'Pardubice-Rosice nad Labem', HK, 'Předměřice nad Labem', 'Lochenice', SM, 'Černožice', 'Semonice', JA], 'save_line': 606},
    'l031h': {'state': 'none', 'stations': [HK], 'save_line': None},
    'l041t': {'state': 'none', 'stations': [HK, JI, TU], 'save_line': 607},  # Os041/1, empty
    'l041j': {'state': 'none', 'stations': [HK, JI], 'save_line': 668},  # Os041/2, empty
    'l040': {'state': 'part', 'stations': [KO, 'Kolín-Zálabí', 'Velký Osek', 'Sány', 'Dobšice nad Cidlinou', 'Převýšov', CH], 'save_line': 290},
    'l028': {'state': 'full', 'stations': [MK, 'Běrunice', 'Slibovice', 'Lovčice obec', CH], 'save_line': 1649},
    'l028l': {'state': 'part', 'stations': [MK, 'Běrunice', 'Slibovice', 'Lovčice obec', CH], 'save_line': None},
    'l064l': {'state': 'none', 'stations': [], 'save_line': None},
}

# --- every workday train that stops in okres Hradec Králové or Jičín ----------------------------------------------
OKRES_HK = {HK, 'Hradec Králové-Kukleny', 'Praskačka', 'Lhota pod Libčany', 'Dobřenice', 'Kratonohy', 'Káranice', 'Nové Město nad Cidlinou',
            CH, 'Převýšov', 'Zachrašťany', 'Luková', NB, 'Skřivany', 'Smidary', 'Ohnišťany', 'Lovčice obec', 'Slibovice',
            'Hradec Králové zastávka', 'Hradec Králové-Slezské Předměstí', 'Blešno', 'Třebechovice pod Orebem',
            'Plotiště nad Labem', 'Všestary', 'Dlouhé Dvory', 'Dohalice', 'Sadová', HN, 'Cerekvice nad Bystřicí', 'Třebovětice',
            'Předměřice nad Labem', 'Lochenice', SM, 'Černožice'}
OKRES_JC = {'Jeřice', 'Hořice v Podkrkonoší', 'Dobrá Voda u Hořic', OS, 'Sobčice', 'Vojice', 'Kovač', 'Butoves', 'Vitiněves', JI, 'Jičín zastávka',
            'Železnice', 'Jinolice', LI, 'Libuň zastávka', 'Jivany', 'Šárovcova Lhota', 'Lázně Bělohrad', 'Horní Nová Ves', 'Nová Paka',
            'Nová Paka město', SP, 'Bělá u Staré Paky', 'Bělá u Staré Paky zastávka', 'Ústí u Staré Paky', 'Syřenov',
            'Kopidlno', 'Pševes', 'Bartoušov zastávka', 'Žitětín', 'Jičíněves', 'Nemyčeves', 'Staré Místo u Jičína', 'Mlýnec', 'Rožďalovice',
            'Ledečky', 'Sobotka', 'Libošovice', 'Mladějov v Čechách'}
OKRES = OKRES_HK | OKRES_JC
BUILT = {}
ELSEWHERE = {
    '031 Stéblová and 031 Pohřebačka, Os Pardubice centrum – Hradec Králové (Pardubicko: l031s, l031p, and their Not modelled list)':
        '6220 6221 6222 6223 6224 6225 6226 6227 6229 6230 6231 6232 6233 6234 6235 6236 6237 6238 6239 6240 6241 6243 6244 6246 6247 6248 6249 '
        '6250 6251 6252 6253 6254 6255 6256 6257 6258 6259 6260 6261',
    'R10 Praha – Hradec Králové / Trutnov (Trutnovsko: r10t, r10h, and their Not modelled list)': '920 921 922 923 924 925 926 927 928 929 930 931 932 933 '
        '934 939 940 941 942 943 944 945 946 947 948 949 950 951 952 953 954 955 957',
    'Sp 032 Hradec Králové – Trutnov – Svoboda nad Úpou (Trutnovsko: l032, and its Not modelled list)': '2081 2082 2084 2085 2086 2087 2088 2089 2090 '
        '2091 2092 2093 2094 2095 2096 2097 2099',
    'Sp 026 Hradec Králové – Meziměstí, once a day each way (Náchodsko, Not modelled)': '2002 2003',
    '021 Hradec Králové – Letohrad (Rychnovsko: l021)': '1821 1822 1823 1824 1825 1826 1827 1828 1829 1830 1831 1832 1833 1834 1835 1836 1837 1838 '
        '1839 1840 1841 1842 1844 1845',
    '022 Hradec Králové – Rychnov nad Kněžnou / Solnice (Rychnovsko, Not modelled)': '20201 20202 20205 20206 20207 20208 20209 20211 20212 20213 20216 '
        '20223 20224 20228',
    '023 Hradec Králové – Doudleby nad Orlicí / Rokytnice (Rychnovsko: l023, and its Not modelled list)': '1843 5171 5172 5174 5175 5177 5178 5180 5181 '
        '5183 20226 25220 25221 25222 25225 25230 25233',
    '040 Vrchlabí: the early pair Trutnov – Stará Paka (Trutnovsko, Not modelled)': '5730 5733',
    'R14 Pardubice – Hradec Králové – Liberec (Liberecko, not designed yet)': '1060 1061 1062 1063 1064 1065 1066 1067 1068 1069 1070 1071 1072 1073 1074 '
        '1075 1076 1077',
    '030 Jaroměř – Stará Paka – Turnov – Liberec (Semilsko, not designed yet)': '1290 1293 5402 5403 5405 5407 5408 5409 5410 5411 5412 5413 5414 5415 '
        '5417 5418 5419 5421 5422 5424 5425 5426',
    '061 Nymburk – Jičín (Nymbursko, not designed yet; in the save as Os061/1 and Os061/2 with trains)': '1550 15600 15601 15602 15603 15605 15606 '
        '15608 15609 15611 15612 15613 15614 15615 15616 15617 15618 15619 15620 15621 15622 15623 15625 15626 15627 15628 15630 15631 15634 15635 15638 '
        '15639 15642 15643 15648 15649',
    '064 Mladá Boleslav / Nymburk / Všetaty – Sobotka – Mladějov v Čechách (Trains PID: l064, l064n; plan sheet Mladoboleslavsko)': '8500 8501 8502 '
        '8503 8504 8505 8507 8511 8514 8517 8520 8521 8523 8524 8527 8529 8530 8532 8533 8534 8537 8538 8541 8544 8545 8546 8548 8550',
}
NOT_HERE = {
    '020: Os Hradec Králové – Týniště nad Orlicí – Borohrádek (021 and 023 serve every station)': '5600 5602 5604 5607 5620 5623 5631 5635 5638 5639',
    '040: Sp Chlumec nad Cidlinou / Velký Osek – Trutnov (early and late) and Os Chlumec – Velký Osek': '1794 1797 1801 1802 1820',
    '041: short trains to and from Hněvčeves and Hořice v Podkrkonoší (early, late, and Hradec Králové 14:33 – Hněvčeves)': '5541 5542 5543 5544 5550 5561',
    '028: the pair Městec Králové – Nový Bydžov (morning)': '5705 5706',
    '031 Jaroměř: Sp Pardubice centrum – Hradec Králové only (6:35 and 20:05)': '2820 2834',
    'Sp Pardubice centrum 7:35 – Hradec Králové (once a day, numbered with the Sp 032 trains)': '2004',
}


def okres_inventory(lines, okres=OKRES, name='Hradec Králové and Jičín'):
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


HO, SO, KV, PR = 'Hořice v Podkrkonoší', 'Sobčice', 'Kovač', 'Pardubice-Rosice nad Labem'
LISTED = both(
    # 031 Jaroměř: Pardubice centrum – Pardubice-Rosice is shared with 238 (Chrudimsko) and 031 Stéblová / Pohřebačka (Pardubicko);
    # the Sp Pardubice centrum – Hradec Králové only (early and late)
    (PR, PC), (PC, HK), (PH, PR),
    # 041: the short trains to Hněvčeves and Hořice v Podkrkonoší (stretches as the inventory cuts them at stops the lines pass)
    (JI, KV), (HK, HN), (HO, SO), (KV, TU), (HO, HK), (HO, JI),
    # 040: the Sp Chlumec / Velký Osek – Trutnov and the Os Chlumec – Velký Osek – Dobšice (early and late)
    ('Skřivany', CH), ('Dobšice nad Cidlinou', 'Velký Osek'), (CH, 'Velký Osek'), ('Hostinné', 'Ohnišťany'), ('Velký Osek', TR),
    ('Pilníkov', 'Ohnišťany'), ('Ohnišťany', TR),
    # 028: Městec Králové – Nový Bydžov (morning pair)
    (MK, NB),
)
NOT_MODELLED = [
    '<b>020:</b> the Os Hradec Králové – Týniště nad Orlicí (– Borohrádek): 14:22, 16:22, 17:22, 22:35 out and 4:26, 5:08, 7:10, 13:08, 19:08 back. The 021 and 023 trains (Rychnovsko) serve every station of it every hour.',
    '<b>031 Jaroměř:</b> the Sp Pardubice centrum – Hradec Králové only, 6:35, 7:35 and 20:05.',
    '<b>041:</b> the short trains Hradec Králové – Hněvčeves (14:33, back 6:54) and Hradec Králové – Hořice v Podkrkonoší (early and late), and Hořice 4:41 – Turnov.',
    '<b>040:</b> the Sp Chlumec nad Cidlinou 9:32 – Trutnov, Velký Osek 6:58 – Trutnov, Trutnov 6:15 and 18:21 – Chlumec (one way each, outside the 2-hour pattern), and the early Os Chlumec – Velký Osek – Dobšice nad Cidlinou.',
    '<b>028:</b> the morning pair Městec Králové – Nový Bydžov.',
    '<b>Kopidlno – Libáň – Dolní Bousov:</b> no workday trains.',
]
SHARED = {
    A_020: ['From Hradec Králové to Chlumec nad Cidlinou at :35 every hour. At Chlumec the 028 trains to Městec Králové and R10 Praha – Hradec Králové stop.'],
    A_031: ['Hradec Králové – Jaroměř every hour: :34 031 Jaroměř in even hours, :33 031 Os in odd hours. Back into Hradec Králové at :26 and :27.'],
    A_041: ['From Hradec Králové every hour at :02, to Turnov in odd hours and to Jičín in even hours. Back into Hradec Králové at :50 and :52.'],
    A_040: ['Chlumec nad Cidlinou – Stará Paka every hour: 040 in odd hours, 028 Lomnice in even hours. Stará Paka – Lomnice nad Popelkou every hour: 028 Lomnice and 064 Lomnice.'],
}

if __name__ == '__main__':
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:  # the table in jr27_notes/hradecko-jicinsko.md
        for r, t in inv:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t} |")
        sys.exit()
    base.run(LINES, None, LISTED, shared=SHARED, not_modelled=NOT_MODELLED)

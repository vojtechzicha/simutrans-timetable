"""Train cards of Hradecko · Jičínsko, okresy Hradec Králové and Jičín (22 Dec 2026): 020, 031 Jaroměř, 031 Os, V41 (built, from Trutnovsko), V50 Turnov, V50 Turnov extra, V50 Jičín,
V51, V51 Lomnice, L5. Shared part: jr27_hkk.py. Notes: jr27_notes/hradecko-jicinsko.md. Numbers in brackets are the timetable tables of 2027, V and L the IREDO / IDOL lines."""
import jr27_hkk as k
from jr27_hkk import AUTO, LEAVE, ASIS, MORE

HK, CH, MK, KO = 'Hradec Králové hl. n.', 'Chlumec nad Cidlinou', 'Městec Králové', 'Kolín'
PC, JA, SM = 'Pardubice centrum', 'Jaroměř', 'Smiřice'
JI, TU, HN, OS, HS, LI = 'Jičín', 'Turnov', 'Hněvčeves', 'Ostroměř', 'Hrubá Skála', 'Libuň'
SP, LO, TR, MA, VO = 'Stará Paka', 'Lomnice nad Popelkou', 'Trutnov hl. n.', 'Martinice v Krkonoších', 'Velký Osek'
A_020, A_031, A_041, A_040 = 'Chlumec nad Cidlinou – Hradec Králové', 'Pardubice – Hradec Králové – Jaroměř', 'Hradec Králové – Jičín – Turnov', \
    'Kolín – Chlumec nad Cidlinou – Stará Paka – Trutnov'
V640 = 'Vehicles: ČD 640.1 RegioPanter, three cars: 640.1 + 642.1 + 641.1, as in your game.'
V847 = 'Vehicles: one ČD 847 RegioFox per train: 847 + 847b.'
V814 = 'Vehicles: one ČD 814 RegioNova: 914 + 814.0.'
W040 = 'Works in 2027: Lázně Bělohrad – Stará Paka is closed 30 March – 26 May, with buses. The card has the regular timetable.'
W041 = 'Works in 2027: Ostroměř – Jičín is closed 1 April – 10 May (until 25 April already from Hořice v Podkrkonoší), with buses. The card has the regular timetable.'
W046 = 'Works in 2027: Stará Paka – Lomnice nad Popelkou is closed 11 April – 1 June, with buses. The card has the regular timetable.'


def make(by, wd):
    """Smidary and Skřivany: every real train of V41 and V51 stops at one or both of them, in turn. One train per line cannot take turns, so the line stops at both."""
    by['1811+'] = k.with_stops(by['1811'], 'Smidary')
    by['1818+'] = k.with_stops(by['1818'], 'Smidary')
    by['5715+'] = k.with_stops(by['5715'], 'Smidary')
    by['5718+'] = k.with_stops(by['5718'], 'Skřivany')


k.MAKE.append(make)
BO, BI = f'1811 {KO} – {CH}', f'1818 {CH} – {KO}'

LINES = [
    {
        'id': 'l020', 'name': '020', 'area': A_020, 'svc': '5210', 'every': 60, 'inv_svcs': {'5210'},
        'rep_out': '5220', 'rep_in': '5225', 'min_turn': 5, 'terminal': [HK, CH],  # Hradec Králové: in :28, out :35
        'wait_points': {('out', 'Káranice'): 'crossing with the train to Hradec Králové', ('in', 'Káranice'): 'crossing with the train to Chlumec nad Cidlinou'},
        'notes': ['Every hour from Hradec Králové at :35 and from Chlumec nad Cidlinou at :50.',
                  'The real trains leave Hradec Králové at :35 in odd hours and at :32 in even hours. Between 12:00 and 20:00 there is no real train from Chlumec nad Cidlinou at 13:50, 17:50 and 19:50 (and 12:29 instead of 12:50), and none from Hradec Králové at 12:35 and 19:35.',
                  'Turns: 7 min at Hradec Králové, 42 min at Chlumec nad Cidlinou.',
                  'Vehicles: ČD 640.2 RegioPanter, three cars: 640.2 + 642.2 + 641.2, as in your game.', AUTO],
        'game': {'line': 602},
    },
    {
        'id': 'l031j', 'name': '031 Jaroměř', 'area': A_031, 'svc': [None, '5206'], 'every': 120, 'inv_svcs': {None, '5206'},
        'rep_out': '2830', 'rep_in': '2835', 'min_turn': 5, 'terminal': [PC, JA],  # Jaroměř: in :57, out :02
        'wait_points': {('out', SM): 'crossing with 032 to Hradec Králové', ('in', SM): 'crossing with 032 from Hradec Králové'},
        'notes': ['Every 2 h from Pardubice centrum at S:05 (Sp) and from Jaroměř at L:02 (Os). One train, as in reality.',
                  'The Os Pardubice – Hradec Králové every hour are 031 Stéblová and 031 Pohřebačka on Pardubicko.',
                  'It stands 10 min at Hradec Králové going out and 7 min coming back.',
                  'Turns: 5 min at Jaroměř, 13 min at Pardubice centrum.',
                  V640, ASIS],
        'game': {'line': 2266},
    },
    {
        'id': 'l031h', 'name': '031 Os', 'area': A_031, 'svc': '5206', 'every': 120, 'real_cat': 'Os', 'inv_svcs': {'5206'},
        'rep_out': '6272', 'rep_in': '6277', 'min_turn': 5, 'terminal': [HK, JA],  # Jaroměř: in :57, out :03
        'wait_points': {('out', SM): 'crossing with R10 to Praha', ('in', SM): 'crossing with R10 to Trutnov'},
        'notes': ['Every 2 h from Hradec Králové at L:33 and from Jaroměř at S:03, between the trains of 031 Jaroměř, so Hradec Králové – Jaroměř has a train every hour. The real 14:03 from Jaroměř leaves at 14:26.',
                  'Turns: 6 min at Jaroměř, 1 h 06 min at Hradec Králové.',
                  'Vehicles: ČD 640.2 RegioPanter, three cars: 640.2 + 642.2 + 641.2 (2027 formation).', ASIS],
        'game': {'line': 2267},
    },
    {
        'id': 'l041t', 'name': 'V50 Turnov (041)', 'area': A_041, 'svc': '5250', 'every': 120, 'inv_svcs': {'5250'}, 'terminal': [HK, TU],
        'rep_out': '5516', 'rep_in': '5519',
        'real_nums': [(HK, TU, '5500 5502 5506 5508 5512 5516 5520'), (TU, HK, '5501 5503 5505 5507 5511 5515 5519 5523')],
        'wait_points': {('out', HN): 'crossing with V50 Jičín or V50 Turnov extra', ('in', HN): 'crossing with V50 Jičín or V50 Turnov extra', ('in', HS): 'crossing with the train to Turnov',
                        ('out', HS): 'crossing with the train to Hradec Králové', ('out', JI): 'every second time crossing with V50 Turnov extra'},
        'notes': ['Every 2 h from Hradec Králové at L:02 and from Turnov at S:45.',
                  'With V50 Turnov extra (every 4 h) and V50 Jičín (every 4 h) Hradec Králové – Jičín has a train every hour.',
                  'Turns: 1 h 30 min at Turnov, 12 min at Hradec Králové: 3 trains, as in reality.',
                  'To build: Hradec Králové – Jičín – Turnov. Single track: two tracks at Hněvčeves, Hrubá Skála and Libuň, four at Ostroměř, where two V50 meet two V41 (S:57) or two V51 (L:57). Your empty line Os041/1 can carry it.',
                  'At Turnov the real train turns round at the Sychrov end of the station. If your track from Turnov město comes in there, put a waypoint; else leave it out.',
                  'Vehicles: one ČD 814.2 RegioNova Trio per train, three cars: 814.2 front + 014 + 814.2 rear.', LEAVE],
        'works': W041,
    },
    {
        'id': 'l041x', 'name': 'V50 Turnov extra (041)', 'area': A_041, 'svc': '5250', 'every': 240, 'inv_svcs': {'5250'}, 'terminal': [HK, TU],
        'rep_out': '5514', 'rep_in': '5517',
        'real_nums': [(HK, TU, '5514'), (TU, HK, '5517')],
        'wait_points': {('out', HN): 'crossing with V50 Turnov', ('out', LI): 'crossing with the train to Hradec Králové', ('in', LI): 'crossing with the train to Turnov'},
        'notes': ['Every 4 h from Hradec Králové at 14:02 and from Turnov at 15:28 (and at 10:02 and 18:02, 11:28 and 19:28). In the other even hours V50 Jičín runs.',
                  'It adds the fifth train of the afternoon each way between Jičín and Turnov: 14:02 out and 15:28 back are real; the other departures repeat them.',
                  'It stands 24 min at Jičín going out and 18 min coming back.',
                  'Turns: 2 h 54 min at Turnov, 10 min at Hradec Králové: 2 trains.',
                  'To build with V50 Turnov. The two trains of this line cross at Libuň. Your empty line Os041/2 can carry it.',
                  'At Turnov the real train turns round at the Sychrov end of the station. If your track from Turnov město comes in there, put a waypoint; else leave it out.',
                  'Vehicles: one ČD 814.2 RegioNova Trio per train, three cars: 814.2 front + 014 + 814.2 rear.', LEAVE],
        'works': W041,
    },
    {
        'id': 'l041j', 'name': 'V50 Jičín (041)', 'area': A_041, 'svc': '5250', 'every': 240, 'inv_svcs': {'5250'}, 'terminal': [HK, JI],
        'rep_out': '5518', 'rep_in': '5521',
        'real_nums': [(HK, JI, '5530 5504 5510 5518 5534 5522 5536'), (JI, HK, '5531 5533 5535 5509 5513 5521')],
        'wait_points': {('out', HN): 'crossing with V50 Turnov'},
        'notes': ['Every 4 h from Hradec Králové at 16:02 and from Jičín at 18:33 (and at 12:02 and 20:02, 14:33 and 22:33). In the even hours between them V50 Turnov extra runs, so Hradec Králové – Jičín has a train every hour.',
                  'The short train Hradec Králové 14:33 – Hněvčeves is not typed.',
                  'Turns: 1 h 13 min at Jičín, 10 min at Hradec Králové: one train.',
                  'To build with V50 Turnov. Your station Jičín has four tracks, enough for this train while it waits, V50 Turnov and S21 (Nymbursko).',
                  'Vehicles: one ČD 814.2 RegioNova Trio per train, three cars: 814.2 front + 014 + 814.2 rear.', LEAVE],
        'works': W041,
    },
    {
        'id': 'l040', 'name': 'V41 (040)', 'area': A_040, 'svc': '5241', 'every': 120, 'cat': 'Sp', 'inv_svcs': {'5241'}, 'terminal': [KO, TR],
        'rep_out': '1811+', 'rep_in': '1818+', 'extra_real': {'out': ['1797', '1801'], 'in': ['1820']},  # start at Velký Osek / Chlumec, end at Chlumec
        'wait_points': {('out', VO): 'crossing with the train to Kolín, before the single track', ('out', OS): 'crossing with the train to Kolín',
                        ('in', OS): 'crossing with the train to Trutnov', ('in', MA): 'crossing with the train to Trutnov'},
        'notes': ['Every 2 h from Kolín at S:48 and from Trutnov hl. n. at S:21.',
                  'It stops at both Smidary and Skřivany; the real trains take turns there.',
                  'Turns: 40 min at Trutnov hl. n., 1 h 40 min at Kolín. The units stay on this line; the short trains Trutnov – Svoboda nad Úpou are V40.',
                  'To build: Chlumec nad Cidlinou – Stará Paka – Trutnov. Single track: the trains cross at Ostroměř and Martinice v Krkonoších and meet V51 Lomnice at Stará Paka. Stará Paka needs four tracks for V41, V51, L5 and R14, and a fifth for L3; Trutnov hl. n. six for all its lines.',
                  'When the track goes on beyond Chlumec nad Cidlinou: type the table of the full line; Chlumec becomes an ordinary stop (Regular) with a time each way.',
                  V847, MORE],
        'works': W040,
    },
    {
        'id': 'l040-built', 'name': 'V41 (040) (built part)', 'area': A_040, 'svc': 'none', 'every': 120, 'cat': 'Sp', 'terminal': [CH],
        'legs': [{'cut': ('1811', KO, CH)}, {'cut': ('1818', CH, KO)}], 'cut_at': [CH],
        'temporary': 'built part', 'same_vehicles_as': 'V41 (040)', 'inv_svcs': {'built part: the full line has the inventory'},
        'wait_points': {(BO, VO): 'crossing with the train to Kolín, before the single track'},
        'notes': ['At Kolín it waits on your siding odstavné koleje sever. Your entries there stay as they are: the siding first (Hold, every 120, offset 95), the last Kolín entry All off. The table leaves them out.',
                  'It waits 1 h 13 min at Chlumec nad Cidlinou, where the full line goes on to Trutnov.',
                  V847, ASIS],
        'game': {'line': 290, 'keep': [0, 13]},  # Kolín - odstavné koleje sever, and Kolín on the way there
    },
    {
        'id': 'l028', 'name': 'V51 (028)', 'area': A_040, 'svc': '5251', 'every': 120, 'inv_svcs': {'5251'}, 'terminal': [MK, CH],
        'rep_out': '15657', 'rep_in': '15662',
        'wait_points': {},
        'notes': ['Every 2 h from Městec Králové at L:04 and from Chlumec nad Cidlinou at S:33. With V51 Lomnice in the other hours Městec Králové – Chlumec will have a train every hour.',
                  'Turns: 1 h 10 min at Chlumec nad Cidlinou, 12 min at Městec Králové. One train, as in reality.',
                  'Vehicles: one ČD 814 RegioNova: 914 + 814.0, as in your game.', LEAVE],
        'game': {'line': 1649},
    },
    {
        'id': 'l028l', 'name': 'V51 Lomnice (040)', 'area': A_040, 'svc': '5251', 'every': 120, 'inv_svcs': {'5251'}, 'terminal': [MK, LO],
        'rep_out': '5715+', 'rep_in': '5718+',
        'extra_real': {'out': ['5701', '5703', '5707', '5713', '5719', '5721', '5723'], 'in': ['5700', '5708', '5712', '5722', '5724']},  # start at Chlumec, end at Stará Paka
        'wait_points': {('out', OS): 'crossing with the train to Městec Králové', ('in', OS): 'crossing with the train to Lomnice nad Popelkou',
                        ('out', SP): 'crossing with V41 to Kolín', ('in', SP): 'crossing with V41 to Trutnov'},
        'notes': ['Every 2 h from Městec Králové at S:04 and from Lomnice nad Popelkou at S:10, between the V41 trains, so Chlumec nad Cidlinou – Stará Paka has a train every hour.',
                  'The real 16:04 and 18:04 from Městec Králové end at Stará Paka, and the 12:29 and 18:29 to Městec Králové start there; in the game every train runs to Lomnice nad Popelkou, without another train for it. It stops at both Smidary and Skřivany.',
                  'It stands 9 min at Chlumec nad Cidlinou both ways.',
                  'Turns: 23 min at Lomnice nad Popelkou, 13 min at Městec Králové.',
                  'To build with V41, and Stará Paka – Lomnice nad Popelkou. The trains cross at Ostroměř. Chlumec nad Cidlinou needs a sixth track then: at :27 all five of today are taken. Until the track reaches Stará Paka leave this line out: it would only double V51.',
                  V847, LEAVE],
        'works': W040[:-len(' The card has the regular timetable.')].replace(', with buses.', '') + ', and Stará Paka – Lomnice nad Popelkou 11 April – 1 June, with buses. The card has the regular timetable.',
    },
    {
        'id': 'l046', 'name': 'L5 (046)', 'area': A_040, 'svc': '5005', 'every': 120, 'inv_svcs': {'5005'}, 'terminal': [SP, LO],
        'rep_out': '5761', 'rep_in': '5764',
        'wait_points': {},
        'notes': ['Every 2 h from Stará Paka at S:30 and from Lomnice nad Popelkou at L:10, between the V51 Lomnice trains, so Stará Paka – Lomnice has a train every hour.',
                  'Turns: 23 min at Lomnice nad Popelkou, 1 h 04 min at Stará Paka. One train, as in reality.',
                  'To build with V51 Lomnice.',
                  V814, LEAVE],
        'works': W046,
    },
]
LEFT_OUT = {
    '020: Os Hradec Králové – Týniště nad Orlicí (– Borohrádek), V20': '5600 5602 5604 5607 5620 5623 5631 5635 5638 5639',
    'V41: Sp Trutnov 6:15 – Chlumec nad Cidlinou and the early Os Chlumec – Velký Osek': '1794 1802',
    'V50: short trains to and from Hněvčeves and Hořice v Podkrkonoší, and Hořice 4:41 – Turnov': '5541 5542 5543 5544 5550 5561',
    'V51: the morning pair Městec Králové – Nový Bydžov': '5705 5706',
    '031 Jaroměř: Sp Pardubice centrum – Hradec Králové only (6:35, 7:35 and 20:05)': '2820 2834 2004',
}
NOT_MODELLED = [
    '<b>V20 (020):</b> the Os Hradec Králové – Týniště nad Orlicí (– Borohrádek): 6:22, 14:22, 16:22, 17:22, 22:35 out and 4:26, 5:08, 7:10, 13:08, 19:08 back. V23 (Rychnovsko) stops at every station Hradec Králové – Týniště every hour. Only the 22:35 goes on to Borohrádek, where V22 stops.',
    '<b>031 Jaroměř:</b> the Sp Pardubice centrum – Hradec Králové only, 6:35, 7:35 and 20:05.',
    '<b>V50:</b> Hradec Králové 14:33 – Hněvčeves and 6:54 back, Hradec Králové – Hořice v Podkrkonoší (early and late), and Hořice 4:41 – Turnov.',
    '<b>V41:</b> the Sp Trutnov 6:15 – Chlumec nad Cidlinou and the early Os Chlumec – Velký Osek – Dobšice nad Cidlinou.',
    '<b>V51:</b> the morning pair Městec Králové – Nový Bydžov. Luková and Zachrašťany have trains only before 8:00 and after 21:00, so no card stops there.',
    '<b>Kopidlno – Libáň – Dolní Bousov</b> (your empty Os063/1 and Os063/2) and <b>V5 Praha – Jičín – Turnov</b> (your empty Sp061): no workday trains.',
    '<b>On other pages:</b> R10, R14 and 032 on Trutnovsko; V2, V21 and V23 on Rychnovsko; 031 Stéblová and 031 Pohřebačka on Pardubicko; S21 Nymburk – Jičín on Nymbursko; S36 Mladá Boleslav – Mladějov v Čechách on Mladoboleslavsko.',
    '<b>L3 Liberec – Turnov – Stará Paka (– Dvůr Králové nad Labem – Jaroměř):</b> on Semilsko. It is the only train of Bělá u Staré Paky.',
]
SHARED = {
    A_020: ['From Hradec Králové to Chlumec nad Cidlinou at :35 every hour. At Chlumec it meets V41 and V51.'],
    A_031: ['Hradec Králové – Jaroměř every hour: 031 Jaroměř at S:34, 031 Os at L:33. Back into Hradec Králové at :26 and :27.'],
    A_041: ['From Hradec Králové every hour at :02: to Turnov in odd hours; in even hours to Jičín and, every second time, on to Turnov. Back into Hradec Králové at :50 and :52.'],
    A_040: ['Chlumec nad Cidlinou – Stará Paka every hour: V41 in odd hours, V51 Lomnice in even hours. Stará Paka – Lomnice nad Popelkou every hour: V51 Lomnice and L5.'],
}
INV = {'5210', '5206', '5250', '5241', '5251', '5005', '5220'}
GONE = {}
DELETE = {
    607: 'Os041/1 Hradec Králové – Turnov is empty: use it for V50 Turnov.', 668: 'Os041/2 Hradec Králové – Turnov (zrychlený) is empty: use it for V50 Turnov extra. V50 Jičín is a new line.',
    1755: 'Sp061 [V5] Praha – Turnov has no trains, and no such train runs on workdays: it can go or stay empty.',
    2016: 'Os063/1 Bakov nad Jizerou – Dolní Bousov has no trains, and none run on workdays: it can stay empty.',
    2017: 'Os063/2 Dolní Bousov – Kopidlno has no trains, and none run on workdays: it can stay empty.',
}
TO_CHECK = [
    '<b>V41:</b> no real train runs only Kolín – Chlumec nad Cidlinou. The built part keeps the line alive until the track reaches Trutnov; you can also leave it out.',
    '<b>V50 Turnov extra:</b> it gives Jičín – Turnov the fifth real train of the afternoon each way and costs one train. The other way: leave it out and run V50 Jičín every 120 with 2 trains; then Jičín – Turnov has one train fewer than in reality.',
]
WORKS = ('<b>Works in 2027.</b> V41 and V51 Lomnice: Lázně Bělohrad – Stará Paka is closed 30 March – 26 May. V51 Lomnice and L5: Stará Paka – Lomnice nad Popelkou is closed 11 April – 1 June. '
         'V50: Ostroměř – Jičín is closed 1 April – 10 May (until 25 April already from Hořice). Buses run instead; the cards show the regular timetable. '
         'Hradec Králové hl. n. is being rebuilt until 2031; trains run as usual by day, with buses on some nights.')

if __name__ == '__main__':
    import importlib
    k.main(importlib.import_module('jr27_hradecko-jicinsko'), 'hradecko-jicinsko')

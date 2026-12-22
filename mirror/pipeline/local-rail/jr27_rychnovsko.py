"""Train cards of Rychnovsko, okres Rychnov nad Kněžnou (22 Dec 2026): V2, V21 (rides with V2 Hradec Králové – Častolovice), V21 Solnice, V23, V23 Rokytnice, V22.
Shared part: jr27_hkk.py. Notes: jr27_notes/rychnovsko.md."""
import jr27_hkk as k
from jr27_hkk import AUTO, LEAVE

HK, SL, TB, TY, CA, KN, DO, PO, LE = 'Hradec Králové hl. n.', 'Hradec Králové-Slezské Předměstí', 'Třebechovice pod Orebem', 'Týniště nad Orlicí', 'Častolovice', \
    'Kostelec nad Orlicí', 'Doudleby nad Orlicí', 'Potštejn', 'Letohrad'
RY, SO, RO = 'Rychnov nad Kněžnou', 'Solnice', 'Rokytnice v Orlických horách'
CH, CE, UJ = 'Choceň', 'Čermná nad Orlicí', 'Újezd u Chocně'
A_021, A_023, A_026 = 'Hradec Králové – Týniště nad Orlicí – Letohrad', 'Hradec Králové – Doudleby nad Orlicí – Rokytnice', 'Týniště nad Orlicí – Choceň'
V847 = 'Vehicles: one ČD 847 RegioFox per train: 847 + 847b.'
W021 = ('Works in 2027: buses for part of the way between Hradec Králové and Týniště nad Orlicí, 14 June – 27 October: 8 hours a day, and from 3 July to 11 August day and night Třebechovice pod Orebem – Týniště. '
        'The card has the regular timetable.')
W026 = 'Works in 2027: none that close Choceň – Týniště nad Orlicí for more than a few days.'
V2 = 'V2 (021)'
RIDE, BACK = f'1835 {HK} – {CA}', f'1838 {CA} – {HK}'
X23O, X23I = 'crossing with V23 to Hradec Králové', 'crossing with V23 to Doudleby nad Orlicí'


def make(by, wd):
    """V23: two of the four afternoon trains each way also stop at Kostelec nad Orlicí, where no other train of the design does. Towards Hradec Králové it leaves Častolovice at :46, not
    :43: V21 Solnice leaves there at 14:43, and the real V23 of that hour lets it go first (14:58). It stands at Týniště anyway.
    V21 Solnice: the real 12:23 meets a train at Rychnov that waits 8 min for it (13:08); with V21 every hour it waits instead: 7 min more at Týniště nad Orlicí (for V23), 11 min at
    Častolovice (for V21), and goes on from Rychnov after 1 min instead of 11, so it reaches Solnice 7 min late (13:37). The way back is the real train."""
    by['5177+'] = k.with_stops(by['5177'], KN)
    by['5178+'] = k.later(k.with_stops(by['5178'], KN), CA, TY, 3, '5178+')
    r = by['20213']
    new, late = [], {TY: (0, 7), CA: (7, 17), RY: (17, 7)}
    after = 0
    for s in r['stops']:
        s = dict(s)
        a, d = late.get(s['name'], (after, after))
        if s['arr'] is not None:
            s['arr'] += a
        if s['dep'] is not None:
            s['dep'] += d
        after = d
        new.append(s)
    for s, z in zip(new, new[1:]):
        assert z['arr'] > s['dep'] >= (s['arr'] or 0), (s, z)
    raw, move = [], 0  # the same shifts at the places it passes, for the single-track checks
    for l in r['raw']:
        l, n = dict(l), k.base.full(l['name'])
        a, d = late.get(n, (move, move)) if n in {s['name'] for s in new} else (move, move)
        if l.get('arr') is not None:
            l['arr'] += a
        if l.get('dep') is not None:
            l['dep'] += d
        move = d
        raw.append(l)
    by['20213+'] = dict(r, num='20213+', raw=raw, stops=new)


k.MAKE.append(make)

LINES = [
    {
        'id': 'l021', 'name': V2, 'area': A_021, 'svc': '5202', 'inv_svcs': {'5202'}, 'every': 60, 'cat': 'Sp', 'couple_with': V2, 'terminal': [HK, LE],
        'rep_out': '1835', 'rep_in': '1838', 'min_turn': 5,  # Letohrad: in :26, out :33
        'wait_points': {('out', TY): 'crossing with the train to Hradec Králové', ('in', TY): 'crossing with the train to Letohrad', ('out', PO): 'crossing with the train to Hradec Králové',
                        ('in', PO): 'crossing with the train to Letohrad', ('out', CA): 'V21 parts here', ('in', CA): 'V21 joins here', ('out', TB): X23O, ('in', TB): 'crossing with V21 Solnice', ('in', SL): X23I},
        'notes': ['Every hour from Hradec Králové at :06 and from Letohrad at :33 (the real trains alternate :33 and :35). There is no real train to Letohrad at 12:06 and 18:06 and none back at 12:33 and 18:33.',
                  'The real train is two units between Hradec Králové and Častolovice: one runs to Letohrad (this line), the other to Rychnov nad Kněžnou (V21). This line leads, V21 rides behind it. “Couple with” is on V21 only; here there is nothing to set.',
                  'Turns: 7 min at Letohrad, 12 min at Hradec Králové: 3 trains.',
                  'To build: Hradec Králové – Týniště nad Orlicí – Častolovice – Doudleby nad Orlicí – Letohrad. The pair is four cars long: the platforms Hradec Králové – Častolovice must hold it. The trains cross at Hradec Králové-Slezské Předměstí, Třebechovice pod Orebem, Týniště nad Orlicí, Častolovice and Potštejn: two tracks at Slezské Předměstí, Třebechovice and Potštejn, three at Častolovice, four at Týniště nad Orlicí (for all lines there). Letohrad is on 024 (Orlickoústecko). Your empty line Sp021 can carry it.',
                  V847, AUTO],
        'works': W021,
    },
    {
        'id': 'l022', 'name': 'V21 (021)', 'area': A_021, 'svc': '5221', 'inv_svcs': {'5221'}, 'every': 60, 'couple_with': V2, 'terminal': [HK, RY],
        'legs': [{'cut': ('1835', HK, CA)}, '20245', '20244', {'cut': ('1838', CA, HK)}], 'turns': [5, 60, 5, 5],
        'mid': {CA: 'parts from V2 (towards Rychnov nad Kněžnou) or joins it (towards Hradec Králové)'}, 'couple': {(BACK, CA): (V2, 15), (RIDE, HK): (V2, 10)}, 'couples': {(CA, 21): (V2, 15), (HK, 6): (V2, 10)},
        'stay': {(CA, f'towards {RY}'): 'parts from V2, arrives :39, 5 min', (CA, f'towards {HK}'): 'joins V2, arrives :13, 8 min, couple with V2 (021), wait up to 15 min'},
        'real_nums': [(CA, RY, '20233 20235 20237 20239 20241 20243 20255 20245 20257 20247 20259 20249 20253'), (HK, RY, '20205 20207 20209 20211'),
                      (RY, CA, '20230 20232 20234 20252 20236 20238 20240 20242 20256 20244 20258 20246 20248'), (RY, HK, '20206 20208 20212 20224')],
        'wait_points': {(RIDE, TB): X23O, (BACK, TB): 'crossing with V21 Solnice', (RIDE, TY): 'crossing with the train to Hradec Králové', (BACK, TY): 'crossing with the train to Letohrad', (BACK, SL): X23I},
        'notes': ['The Rychnov half of the Hradec Králové train, every hour. It rides behind V2 from Hradec Králové at :06 to Častolovice, stays there when V2 leaves for Letohrad (:42) and goes on at :44. From Rychnov nad Kněžnou at :00 it is in Častolovice at :13, waits for V2 from Letohrad (:16) and leaves with it at :21.',
                  '“Couple with V2” goes on two entries: Častolovice towards Hradec Králové, wait up to 15 min, where they join, and Hradec Králové, wait up to 10 min, in case they missed each other. They stay together through Hradec Králové and part at Častolovice by themselves, because the next stops differ. Both lines need the same stops Hradec Králové – Častolovice.',
                  'In the hours without a train to Letohrad (12:06, back 11:06 and 19:06) the real Rychnov train runs alone.',
                  'Turns: 1 h 03 min at Rychnov nad Kněžnou, as the real units do, and 12 min at Hradec Králové: 3 trains. Rychnov nad Kněžnou needs two tracks for them.',
                  'To build with V2, and Častolovice – Rychnov nad Kněžnou.',
                  V847, AUTO],
        'works': W021,
    },
    {
        'id': 'l022s', 'name': 'V21 Solnice (021)', 'area': A_021, 'svc': '5221', 'inv_svcs': {'5221'}, 'every': 480, 'terminal': [HK, SO],
        'legs': ['20213+', '20216'], 'min_turn': 5,
        'real_nums': [(HK, SO, '20201 20213 20223'), (SO, HK, '20202 20216 20228')],
        'wait_points': {('20213+', SL): X23O, ('20213+', TB): 'crossing with V2', ('20216', CA): 'crossing with V2', ('20216', TB): X23I},
        'notes': ['Every 8 h, as the real trains run: from Hradec Králové at 4:23, 12:23 and 20:23 and from Solnice at 6:17, 14:17 and 22:17. The only trains to Lipovka, Solnice zastávka and Solnice.',
                  'The way out waits 8 min at Týniště nad Orlicí for V23 and 11 min at Častolovice for V21, and reaches Solnice at 13:37, 7 min later than the real train (13:30). The way back is on its real minutes.',
                  'Turns: 40 min at Solnice, 5 h 04 min at Hradec Králové, where the real unit runs a V23 round in between: give it one of your spare tracks there. One train.',
                  'To build: Rychnov nad Kněžnou – Solnice.',
                  V847, LEAVE],
        'works': W021,
    },
    {
        'id': 'l023', 'name': 'V23 (021)', 'area': A_023, 'svc': '5223', 'inv_svcs': {'5223'}, 'every': 60, 'terminal': [HK, DO],
        'rep_out': '5177+', 'rep_in': '5178+', 'min_turn': 5,  # Hradec Králové: in :36, out :41
        'extra_real': {'out': ['25221', '25225', '25233'], 'in': ['25220', '25222', '25230']},  # run on to / from Rokytnice
        'wait_points': {('out', CA): 'crossing with V2', ('in', CA): 'crossing with V2', ('out', TB): 'crossing with V21 Solnice', ('in', TB): 'crossing with V2', ('out', SL): 'crossing with V2 and V21'},
        'notes': ['Every hour from Hradec Králové at :41 and from Doudleby nad Orlicí at :33, as in the real afternoon (Hradec Králové 13:43 – 16:42, Doudleby 14:39 – 16:33).',
                  'It stops at every station, Kostelec nad Orlicí too; the real trains skip some of them in turn. With that it also stands in for the Os Hradec Králové – Týniště nad Orlicí (V20: 14:22, 16:22, 17:22, back 13:08 and 19:08).',
                  'The real 13:22 from Hradec Králové runs through to Rokytnice v Orlických horách, and the 13:03 from there to Hradec Králové; in the game everyone changes at Doudleby nad Orlicí.',
                  'Towards Hradec Králové it leaves Častolovice at :46, 3 min after the real 15:43 and 16:43, so that V21 Solnice (14:43) goes first. It stands 15 min at Týniště nad Orlicí coming back. Turns: 5 min at Doudleby nad Orlicí and at Hradec Králové: 2 trains.',
                  'To build with V2.',
                  V847, AUTO],
        'works': W021,
    },
    {
        'id': 'l023r', 'name': 'V23 Rokytnice (023)', 'area': A_023, 'svc': '5223', 'inv_svcs': {'5223'}, 'every': 120, 'terminal': [DO, RO],
        'rep_out': '25235', 'rep_in': '25238', 'min_turn': 5,  # Doudleby: in :46, out :54
        'wait_points': {},
        'notes': ['Every 2 h from Doudleby nad Orlicí at L:54 and from Rokytnice v Orlických horách at L:09.',
                  'At Doudleby nad Orlicí it meets V2 (to Letohrad :50, to Hradec Králové :07) and V23.',
                  'Turns: 8 min at Doudleby nad Orlicí, 38 min at Rokytnice v Orlických horách. One train, as in reality.',
                  'To build: Doudleby nad Orlicí – Vamberk – Rokytnice v Orlických horách. Doudleby nad Orlicí needs two tracks.',
                  V847, LEAVE],
        'works': 'Works in 2027: Vamberk – Rokytnice v Orlických horách is closed 2 – 11 August, with buses. The card has the regular timetable.',
    },
    {
        # the two real units: 5656 → 5657 → 5662 and 5660 → 5661 → 5666, each once round in 2 h
        'id': 'v22', 'name': 'V22 (026)', 'area': A_026, 'svc': '5222', 'inv_svcs': {'5222'}, 'every': 120, 'terminal': [TY, CH], 'loops': 2,
        'legs': ['5661', '5660'], 'min_turn': 5,
        'stations': 'Týniště nad Orlicí – Žďár nad Orlicí (x) – Borohrádek – Čermná nad Orlicí – Plchůvky (x) – Újezd u Chocně – Choceň, then the same back.',
        'real_nums': [(TY, CH, '5641 5643 1881 5647 5651 5653 5655 5657 5661 5667'), (CH, TY, '5640 5642 5648 5652 5654 5656 5660 5662 5666 5668')],
        'wait_points': {('5661', CE): '', ('5661', UJ): '', ('5660', UJ): '', ('5660', CE): ''},
        'slots': {(TY, f'towards {CH}'): ([40, 93], 'L:40 and S:33'), (CE, f'towards {CH}'): ([52, 113], 'L:52 and S:53'), (UJ, f'towards {CH}'): ([4, 61], 'L:04 and S:01'),
                  (CH, f'towards {TY}'): ([53, 115], 'L:53 and S:55'), (UJ, f'towards {TY}'): ([2, 61], 'L:02 and S:01'), (CE, f'towards {TY}'): ([14, 67], 'L:14 and S:07')},
        'stay': {(TY, f'towards {CH}'): 'terminus, stop type terminal (everyone gets off), 13 min', (CH, f'towards {TY}'): 'terminus, stop type terminal (everyone gets off), 42 and 47 min',
                 (CE, f'towards {CH}'): 'the S:33 train lets V24 pass, 7 min', (CE, f'towards {TY}'): 'the S:55 train lets V24 pass, 6 min',
                 (UJ, f'towards {CH}'): 'crossing with the train to Týniště nad Orlicí, 3 – 5 min', (UJ, f'towards {TY}'): 'crossing with the train to Choceň, 1 – 2 min'},
        'notes': ['Two departures every 2 h: from Týniště nad Orlicí at L:40 and S:33, from Choceň at L:53 and S:55, as in the real afternoon.',
                  'The L:40 and L:53 trains run all day. Of the others the real afternoon has Týniště 14:33 and 18:33 (16:33 ends at Čermná nad Orlicí) and Choceň 14:55; the two trains run them every 2 h.',
                  'One line for both real units, with Also at instead of a second line. The table below shows the round of one; the other leaves Týniště nad Orlicí at S:33 and Choceň at L:53. 2 trains, as in reality.',
                  'To build: Týniště nad Orlicí – Choceň, with two tracks at Čermná nad Orlicí and Újezd u Chocně. Your empty line Os026/2 can carry it.',
                  'Vehicles: one ČD 650.2 RegioPanter per train, two cars: 650.2 + 651.2.', LEAVE],
    },
]
LEFT_OUT = {
    'V2: the early and late Os Doudleby nad Orlicí – Letohrad and back': '5151 5152',
    'V21: Rychnov nad Kněžnou – Týniště nad Orlicí (13:08, 20:46)': '20254 20220',
    'V23: the midday shuttles Častolovice – Doudleby nad Orlicí, and the early trains to and from Vamberk and Týniště nad Orlicí': '5160 5161 5164 5165 5167 5168 5169 5170 5184',
    'V22: Týniště nad Orlicí – Čermná nad Orlicí and back (7:40 / 8:07, 16:33 / 17:14)': '5649 5650 5663 5664',
}
NOT_MODELLED = [
    '<b>V2:</b> the early and late Os Doudleby nad Orlicí – Letohrad and back.',
    '<b>V21:</b> Rychnov nad Kněžnou – Týniště nad Orlicí (13:08, 20:46).',
    '<b>V23:</b> the midday shuttles Častolovice – Doudleby nad Orlicí, and the early trains to and from Vamberk.',
    '<b>V22:</b> Týniště nad Orlicí – Čermná nad Orlicí and back (7:40 / 8:07, 16:33 / 17:14).',
    '<b>On other pages:</b> V24 Choceň – Náchod – Hronov, V25 Týniště nad Orlicí – Náchod and V25 Dobruška on Náchodsko; the Os Hradec Králové – Týniště nad Orlicí (V20) under Left out on Hradecko · Jičínsko.',
]
SHARED = {
    A_021: ['From Hradec Králové every hour: :06 V2 and V21 together, :41 V23. V2 and V21 part and join at Častolovice.'],
    A_023: ['At Doudleby nad Orlicí: V2 every hour, V23 from Hradec Králové every hour, V23 Rokytnice every 2 h.'],
    A_026: ['V22 calls everywhere. V24 (Náchodsko) runs through to Náchod and Hronov every 2 h.'],
}
INV = {'5202', '5221', '5223', '5222'}
GONE = {}
DELETE = {600: 'Sp021 Hradec Králové – Letohrad is empty: use it for V2.', 118: 'Os026/2 Týniště nad Orlicí – Choceň is empty: use it for V22.', 601: 'Os021/1 Hradec Králové – Choceň has no trains, and no such train runs: it can go.'}
TO_CHECK = [
    '<b>V21 Solnice:</b> the way out reaches Solnice 7 min later than the real train, because V21 runs every hour. The other way: V21 leaves out one round trip in 8 hours, but then V2 waits at Častolovice for a V21 that does not come.',
]
WORKS = ('<b>Works in 2027.</b> V2, V21, V21 Solnice and V23: Hradec Králové – Týniště nad Orlicí is closed in turns 14 June – 27 October: Hradec Králové – Slezské Předměstí 8 hours a day until 2 July, Třebechovice – Týniště day and night 3 July – 11 August, '
         'Slezské Předměstí – Třebechovice 8 hours a day 12 August – 27 October. V23 Rokytnice: Vamberk – Rokytnice v Orlických horách is closed 2 – 11 August. Buses run instead; the cards show the regular timetable.')

if __name__ == '__main__':
    import jr27_rychnovsko as me
    k.main(me, 'rychnovsko')

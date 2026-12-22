"""Train cards of Náchodsko, okres Náchod (22 Dec 2026): V3 (rides with 032 Hradec Králové – Starkoč), V30 + V31, V25, V25 Dobruška, V24.
Shared part: jr27_hkk.py. Notes: jr27_notes/nachodsko.md."""
import jr27_hkk as k
from jr27_hkk import LEAVE

HK, JA, SK, ST, VA, NA, HR = 'Hradec Králové hl. n.', 'Jaroměř', 'Česká Skalice', 'Starkoč', 'Václavice', 'Náchod', 'Hronov'
TM, MZ, BR = 'Teplice nad Metují', 'Meziměstí', 'Broumov'
TY, OP, DB, NM, CH = 'Týniště nad Orlicí', 'Opočno pod Orlickými horami', 'Dobruška', 'Nové Město nad Metují', 'Choceň'
A_B, A_026 = 'Hradec Králové – Starkoč – Náchod – Broumov', 'Choceň – Týniště nad Orlicí – Náchod'
V847 = 'Vehicles: one ČD 847 RegioFox per train: 847 + 847b.'
V814 = 'Vehicles: one ČD 814 RegioNova per train: 914 + 814.0.'
W027 = 'Works in 2027: Meziměstí – Broumov is closed 1 September – 10 October, with buses. The card has the regular timetable.'
W026 = 'Works in 2027: Týniště nad Orlicí – Opočno is closed 5 May – 13 June and 16 August – 3 November (from 16 October as far as Nové Město nad Metují), with buses. The card has the regular timetable.'
RIDE, BACK = f'2088r {HK} – {ST}', f'2093r {ST} – {HK}'
PT = 'Police nad Metují'
TURN = 'the train turns round here'
XB, XS = 'crossing with the train to Broumov', 'crossing with the train to Starkoč'
NO, NI = f'5122 {TY} – {NA}', f'5127 {NA} – {TY}'


def make(by, wd):
    """V25 Dobruška, the way back: from Meziměstí to Náchod the run of the real Os 5113 (4:55), at 16:39 with 3 min at Hronov for the train to Broumov; from Náchod it is the real
    Os 5129 (17:21 – 18:16). So one train makes the round in 8 h.
    V3: the real Sp of 032 with a request stop at Rychnovek, as 032 (jr27_trutnovsko.py)."""
    by['2088r'], by['2093r'] = k.with_stops(by['2088'], 'Rychnovek', num='2088r'), k.with_stops(by['2093'], 'Rychnovek', num='2093r')
    a, b = by['5113'], by['5129']
    early = lambda t, n, dep: None if t is None else t + (704 if n == 'to' or (n == HR and not dep) else 706)

    def part(rows, name):
        out, side = [], 'to'
        for z in rows:
            z, n = dict(z), name(z)
            if n == NA:
                break
            side = HR if n == HR else 'from' if side in (HR, 'from') else 'to'
            z['arr'], z['dep'] = early(z.get('arr'), side, False), early(z.get('dep'), side, True)
            out.append(z)
        return out
    head = part(a['stops'], lambda z: z['name'])
    na = next(z for z in a['stops'] if z['name'] == NA)
    tail = [dict(z) for z in b['stops']]
    tail[0]['arr'] = na['arr'] + 706
    raw_a, raw_b = part(a['raw'], lambda z: k.base.full(z['name'])), [dict(z) for z in b['raw']]
    i = next(i for i, z in enumerate(raw_b) if k.base.full(z['name']) == NA)
    raw_b = raw_b[i:]
    raw_b[0]['arr'] = tail[0]['arr']
    st = head + tail
    assert int(st[0]['dep']) == 16 * 60 + 39 and all(y['arr'] > x['dep'] for x, y in zip(st, st[1:])), [(z['name'], z['arr'], z['dep']) for z in st]
    by['5113+5129'] = dict(a, num='5113+5129', raw=raw_a + raw_b, stops=st)


k.MAKE.append(make)
LINES = [
    {
        'id': 'v3', 'name': 'V3 (027)', 'area': A_B, 'svc': '5203', 'inv_svcs': {'5203'}, 'every': 120, 'cat': 'Sp', 'couple_with': '032', 'terminal': [HK, BR],
        'legs': [{'cut': ('2088r', HK, ST)}, '1868', '1871', {'cut': ('2093r', ST, HK)}], 'turns': [5, 5, 5, 5],
        'mid': {ST: 'parts from 032 (towards Broumov) or joins it (towards Hradec Králové)'}, 'couple': {(BACK, ST): ('032', 15), (RIDE, HK): ('032', 10)}, 'couples': {(ST, 85): ('032', 15), (HK, 4): ('032', 10)},
        'stay': {(ST, f'towards {BR}'): 'parts from 032 and turns round here, arrives :35, 7 min', (ST, f'towards {HK}'): 'turns round here and joins 032, arrives :17, 8 min, couple with 032, wait up to 15 min'},
        'real_nums': [(ST, BR, '1850 1856 1860 1864 1868 1872 1876'), (BR, ST, '1849 1855 1859 1863 1867 1871 1875')],
        'wait_points': {(RIDE, SK): 'crossing with R10 to Praha', (BACK, SK): 'crossing with R10 to Trutnov', ('1868', VA): TURN, ('1871', VA): TURN, ('1868', MZ): TURN, ('1871', MZ): TURN,
                        ('1868', NA): XS, ('1868', TM): XS, ('1871', TM): XB},
        'notes': ['The Broumov half of the Hradec Králové train, every 2 h. It rides behind 032 from Hradec Králové at L:04 to Starkoč, stays there when 032 leaves for Trutnov (L:39) and goes on at L:42. From Broumov at L:02 it is in Starkoč at S:17, waits for 032 from Svoboda nad Úpou (S:20) and leaves with it at S:25.',
                  '“Couple with 032” (your Sp032/1) goes on two entries: Starkoč towards Hradec Králové, wait up to 15 min, where they join, and Hradec Králové, wait up to 10 min, in case they missed each other. They stay together through Hradec Králové and part at Starkoč by themselves, because the next stops differ. Both lines need the same stops Hradec Králové – Starkoč, Rychnovek too.',
                  'V30 runs the other hours from Starkoč, so Starkoč – Broumov has a train every hour.',
                  'The train turns round at Starkoč, Václavice and Meziměstí.',
                  'Turns: 6 min at Broumov, 8 min at Hradec Králové: 2 trains.',
                  'To build: Jaroměř – Starkoč (with 032) and Starkoč – Václavice – Náchod – Broumov, with three tracks at Starkoč, Václavice and Teplice nad Metují (V34 waits there), four at Náchod (two V25 wait there at times), and two at Police nad Metují, Hronov and Meziměstí. The pair with 032 is four cars long, like your 032 now: the platforms Hradec Králové – Starkoč must hold it.',
                  V847, LEAVE],
        'works': W027,
    },
    {
        # the same unit runs both, proved by its next trains: 1869 → 15164 → 15167 → 15166 → 15169 → 1870
        'id': 'v30', 'name': 'V30 + V31 (027)', 'area': A_B, 'svc': ['5230', '5231'], 'inv_svcs': {'5230', '5231'}, 'every': 120, 'cat': 'Sp', 'circuit': True, 'B': BR,
        'legs': ['1866', '1873', '15168', '15171', '15170', '15173'], 'turns': [5] * 6, 'terminal': [ST, BR, VA],
        'wait_points': {('1866', VA): TURN, ('1873', VA): TURN, ('1866', MZ): TURN, ('1873', MZ): TURN, ('1866', NA): XS, ('1866', TM): XS, ('1873', TM): XB},
        'notes': ['One round for both, as the real unit runs: from Starkoč at S:42 to Broumov, back in Starkoč at L:17, then twice the shuttle to Václavice (Starkoč L:23 and S:23, Václavice L:33 and S:33) and on at S:42.',
                  'With V3 Starkoč – Broumov has a train every hour, and the shuttle runs every hour. V30 meets R10 at Starkoč, V3 meets 032.',
                  'It turns round at Václavice and Meziměstí. V3 and V30 do not stop at quite the same small stations: Česká Metuje and Březová u Broumova take turns.',
                  'Turns: 5 – 6 min, and once 46 min at Starkoč between the two shuttles. 2 trains for both.',
                  'To build with V3.',
                  V847, LEAVE],
        'works': W027,
    },
    {
        # three real trains each way in 8 hours; the fourth slot is V25 Dobruška. Exchanged with it: the 13:21 from Náchod (5125) here, the 17:21 (5129) there
        'id': 'l026n', 'name': 'V25 (026)', 'area': A_026, 'svc': '5225', 'inv_svcs': {'5225'}, 'every': 480, 'terminal': [TY, NA], 'typed_legs': 2,
        'legs': [{'cut': ('5122', TY, NA)}, {'cut': ('5127', NA, TY)}, '5128', '5125', '5126', {'cut': ('5133', NA, TY)}], 'cut_at': [],
        'stations': 'Týniště nad Orlicí – Bolehošť – Očelice (x) – Opočno pod Orlickými horami – Pohoří (x) – Bohuslavice nad Metují zastávka (x) – Bohuslavice nad Metují (x) – Černčice (x) – Nové Město nad Metují – Václavice – Náchod zastávka – Náchod, then the same back.',
        'real_nums': [(TY, NA, '5114 5116 5122 5126 5128'), (NA, TY, '5111 5117 5119 5125 5127 5133')],
        'wait_points': {(NO, OP): '', (NO, NM): '', (NO, VA): '', (NI, OP): '', (NI, NM): '', (NI, VA): ''},
        'slots': {(TY, f'towards {NA}'): ([40, 280, 400], '17:40, 13:40, 15:40'), (OP, f'towards {NA}'): ([60, 302, 420], '18:00, 14:02, 16:00'),
                  (NM, f'towards {NA}'): ([83, 323, 443], '18:23, 14:23, 16:23'), (VA, f'towards {NA}'): ([91, 330, 451], '18:31, 14:30, 16:31'),
                  (NA, f'towards {TY}'): ([141, 261, 381], '19:21, 13:21, 15:21'), (VA, f'towards {TY}'): ([151, 271, 391], '19:31, 13:31, 15:31'),
                  (NM, f'towards {TY}'): ([165, 279, 405], '19:45, 13:39, 15:45'), (OP, f'towards {TY}'): ([180, 300, 420], '20:00, 14:00, 16:00')},
        'stay': {(TY, f'towards {NA}'): 'terminus, stop type terminal (everyone gets off), 1 h 24 min', (NA, f'towards {TY}'): 'terminus, stop type terminal (everyone gets off), 44 min to 2 h 42 min',
                 (OP, f'towards {NA}'): 'crossing with the train to Týniště nad Orlicí, 4 min', (OP, f'towards {TY}'): 'crossing with the train to Náchod, 2 – 7 min',
                 (NM, f'towards {NA}'): 'the real stay, 7 – 9 min', (NM, f'towards {TY}'): 'the real stay, 4 – 10 min',
                 (VA, f'towards {NA}'): 'crossing with V24, 2 – 3 min', (VA, f'towards {TY}'): 'crossing with V24, 2 min'},
        'notes': ['The real afternoon, repeated every 8 h: from Týniště nad Orlicí at 13:40, 15:40 and 17:40, from Náchod at 13:21, 15:21 and 19:21. All six trains are on their real minutes.',
                  'The fourth train of the 2-hour pattern (Týniště 11:40) goes to Dobruška and is V25 Dobruška. The two lines exchange one train at Náchod: V25 Dobruška runs the 17:21 to Týniště nad Orlicí, which in reality is the unit of the 15:40 of this line. That saves a train.',
                  'The real 13:40 runs on to Hronov and the 15:21 starts there (15:11); V24 has a train to Hronov every 2 h.',
                  'Turns: 1 h 24 min at Týniště nad Orlicí, 44 min to 2 h 42 min at Náchod, where two trains stand together 18:39 – 19:21. 2 trains.',
                  'To build: Týniště nad Orlicí – Opočno – Václavice, with two tracks at Opočno, where the trains cross, three at Václavice (V24, V25 and V31 meet there at :28) and four at Náchod.',
                  V814, LEAVE],
        'works': W026,
    },
    {
        'id': 'l026d', 'name': 'V25 Dobruška (026)', 'area': A_026, 'svc': '5225', 'inv_svcs': {'5225'}, 'every': 480, 'terminal': [TY, DB, MZ], 'circuit': True,
        'legs': ['5118', '5120', '5113+5129'], 'turns': [10, 10, 10],
        'real_nums': [(TY, DB, '5118'), (DB, MZ, '5120'), (MZ, TY, '5113'), (NA, TY, '5129')],
        'wait_points': {('5120', NA): 'crossing with V24', ('5120', PT): 'crossing with V30', ('5113+5129', HR): 'crossing with the train to Broumov', ('5113+5129', NA): 'from here the real 17:21',
                        ('5113+5129', VA): 'crossing with V24', ('5113+5129', NM): 'the real stay', ('5113+5129', OP): 'crossing with V25'},
        'notes': ['The trains of Dobruška, on their real minutes: Týniště nad Orlicí 11:40 – Dobruška 12:12, and Dobruška 13:42 – Opočno – Náchod – Meziměstí 15:05 as one unit. On the way back it leaves Náchod at 17:21 as the real train to Týniště nad Orlicí.',
                  'The two lines exchange one train at Náchod: in reality the 17:21 is the unit of V25, and the unit from Dobruška stays at Meziměstí. V25 runs the 13:21 for it. The way back from Meziměstí (16:39) to Náchod is no real train at that hour; the real one leaves at 4:55.',
                  'Dobruška has only two trains a day each way. The other pair (Choceň 6:29 – Dobruška 7:30 and Dobruška 7:34 – Týniště nad Orlicí) is not typed.',
                  'The Dobruška trains run on school days only.',
                  'Turns: 1 h 30 min at Dobruška, 1 h 34 min at Meziměstí, 1 h 24 min at Týniště nad Orlicí. One train.',
                  'To build: Opočno – Dobruška, besides the track of V25 and V30, with two tracks at Police nad Metují (it crosses V30 there), Hronov and Meziměstí (it waits there while V3 and V30 come through).',
                  V814, LEAVE],
        'works': W026,
    },
    {
        'id': 'l026c', 'name': 'V24 (026)', 'area': A_026, 'svc': '5224', 'inv_svcs': {'5224'}, 'every': 120, 'cat': 'Sp', 'terminal': [CH, HR],
        'rep_out': '1886', 'rep_in': '1895',
        'extra_real': {'out': ['1880', '1882', '1888', '1890'], 'in': ['1887', '1889', '1891', '1897']},  # end / start at Náchod
        'wait_points': {('out', TY): 'crossing with the train to Choceň', ('in', TY): 'crossing with the train to Hronov', ('in', NA): 'crossing with V25 Dobruška', ('out', VA): 'crossing with V25', ('in', VA): 'crossing with V25'},
        'notes': ['Every 2 h from Choceň at S:39 and from Hronov at S:11.',
                  'The real 8:39, 10:39, 16:39 and 18:39 end at Náchod, and the 8:21, 10:21, 12:21 and 18:21 start there; in the game every train runs to Hronov, without another train for it.',
                  'Turns: 23 min at Hronov, 1 h 18 min at Choceň, as the real units do: 2 trains.',
                  'To build: Choceň – Týniště nad Orlicí and the track of V25 and V30. It crosses the other V24 at Týniště nad Orlicí. At Choceň it needs a track of its own while it waits. Your empty line Sp026/2 can carry it.',
                  V847, LEAVE],
        'works': W026,
    },
]
LEFT_OUT = {
    'V3: Sp Hradec Králové 14:20 – Meziměstí and Meziměstí 5:56 – Hradec Králové, once a day each way': '2002 2003',
    'V30: Broumov 6:22 – Náchod, Starkoč 22:44 – Meziměstí, Meziměstí 20:19 – Starkoč, and the Broumov – Meziměstí trains (early and late)': '1879 5143 5148 5149 25150 25152 25153 25154 25155',
    'V31: Starkoč – Náchod and Náchod – Starkoč (early and late)': '15113 15114 15119',
    'V25: the early Os Týniště nad Orlicí – Hronov, Choceň 21:02 – Náchod, the morning pair Náchod – Hronov, Choceň 6:29 – Dobruška and Dobruška 7:34 – Týniště nad Orlicí':
        '5110 5112 5130 5142 5145 5646 5115',
}
NOT_MODELLED = [
    '<b>V3:</b> the Sp Hradec Králové 14:20 – Meziměstí and Meziměstí 5:56 – Hradec Králové, once a day each way. The 14:20 is the only one of all trains that stops at Rychnovek by day; 032 and V3 stop there instead.',
    '<b>V30:</b> Broumov – Meziměstí and back (early and late), Broumov 6:22 – Náchod, Starkoč 22:44 – Meziměstí and Meziměstí 20:19 – Starkoč.',
    '<b>V31:</b> the early and late trains Starkoč – Náchod and Náchod – Starkoč (Náchod 20:08 – Starkoč runs Monday to Thursday only).',
    '<b>V25:</b> the early Os Týniště nad Orlicí – Hronov, Choceň 21:02 – Náchod, the run of the 19:21 from Náchod beyond Týniště nad Orlicí to Choceň, the morning pair Náchod – Hronov, and the morning pair of Dobruška.',
    '<b>On other pages:</b> R10, 032 and V34 Trutnov – Adršpach – Teplice nad Metují on Trutnovsko; 031 on Hradecko · Jičínsko; V22 Týniště nad Orlicí – Choceň on Rychnovsko.',
    '<b>L3 Liberec – Stará Paka – Jaroměř:</b> belongs to the Liberecký kraj, which has no page yet. Until then Jaroměř zastávka, where by day only L3 stops, has no train.',
]
SHARED = {
    A_B: ['Starkoč – Broumov every hour: V3 at L:42 with the train from Hradec Králové, V30 at S:42 after R10. From Broumov at L:02 (V3) and S:01 (V30). The two directions cross at Náchod and at Teplice nad Metují.'],
    A_026: ['From Týniště nad Orlicí to Náchod: V24 (Sp, from Choceň) at L:01, V25 at 13:40, 15:40 and 17:40, V25 Dobruška at 11:40.'],
}
INV = {'5203', '5230', '5231', '5224', '5225'}
GONE = {}
DELETE = {
    650: 'Os026/1 Choceň – Náchod is empty: use it for V25.', 118: 'Os026/2 Týniště nad Orlicí – Choceň is empty: use it for V22 (Rychnovsko).',
    651: 'Sp026/1 Choceň – Teplice nad Metují is empty, and no such train runs: it can go.', 652: 'Sp026/2 Choceň – Hronov is empty: use it for V24.',
}
TO_CHECK = [
    '<b>V25 and V25 Dobruška:</b> 3 trains together, and every afternoon train is on its real minutes; only Meziměstí 16:39 – Náchod is no real train. The other way: V25 every 120 with 2 trains and no train to Dobruška.',
]
WORKS = ('<b>Works in 2027.</b> V24, V25 and V25 Dobruška: Týniště nad Orlicí – Opočno is closed 5 May – 13 June and 16 August – 3 November (from 16 October as far as Nové Město nad Metují), so no train runs through from Choceň then. '
         'V3 and V30: Meziměstí – Broumov is closed 1 September – 10 October. Buses run instead; the cards show the regular timetable.')

if __name__ == '__main__':
    import jr27_nachodsko as me
    k.main(me, 'nachodsko')

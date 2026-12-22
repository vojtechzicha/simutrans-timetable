"""JR2027 part: long-distance lines Praha – Brno and Praha – Břeclav (– Wien / Bratislava / Budapest), and Leo Express
Praha – Přerov – Břeclav – Bratislava. On the Trains long distance sheet (build_trains.py long).

Built lines (ported from MD-CR v4, archive "MD-CR.html"): R9, R9 Havlíčkův Brod – Brno, R19, LE Bratislava. Fewest moves:
the same structure, retimed to JR2027.
- R9 is run by RegioJet from 13 Dec 2026 (trains 14xx). Praha – Brno every 2 h (Praha hl. n. L:02, Brno L:20); the
  other hours go Praha – Jihlava město (owner, 10 Dec 2026: the full R9 belongs on the sheet, although the save of 2 Dec
  has no train to Jihlava): its own card, R9 Jihlava.
  Praha end (owner, 10 Dec 2026): Praha-Malešice, RegioJet's depot, not Praha odstavné nádraží, which is ČD's. On the
  minutes of the only R9 empty runs in the data: R 1401 / 1403 out in the morning, R 1438 / 1432 in at night.
  Brno end: Brno odstavné nádraží 15 min beyond Brno hl. n. for now (the owner rules out waiting at Brno hl. n.; where
  RegioJet really waits is not known yet). Jihlava: the train waits at Jihlava město.
- R19 keeps its trains (R 869 / R 866) and its real Praha Jih runs.
New on this sheet (in the save from older MD-CR versions, free redesign): Ex3 Budapest, Ex3 Wien (real Praha Jih runs),
RegioJet Budapest via Wien and RegioJet Bratislava (real Praha-Malešice runs). Foreign ends as the game has them
(jr27_ld_util.foreign).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jr27_ld_util as U  # noqa: E402  (sets RAIL_YEAR=2027, patches base.load)

base = U.base
PO, BO = 'Praha odstavné nádraží', 'Brno odstavné nádraží'
PV, PH, BH, BR, KU = 'Praha-Vršovice', 'Praha hl. n.', 'Brno hl. n.', 'Břeclav', 'Kúty'
JIH_O, JIH_V = 'Vl.01435 PHAjih odj.', 'Vl.01435 PHAjih vj.'
BA, BUD_N, BUD_D, WIEN = 'Bratislava hlavná stanica', 'Budapest-Nyugati pu', 'Budapest-Déli pu', 'Wien Hbf'
MAL = 'Praha-Malešice'
IMP = 'important station'
BEFORE = 'stop before Brno hl. n.'
FOREIGN = 'first station after the border'
A_R = 'R lines Praha – Brno'
A_EX = 'Praha – Brno – Břeclav and beyond'
A_LE = 'Leo Express Praha – Přerov – Břeclav – Bratislava'
EX3 = {'3', 'EC-1156', 'EC-1181', 'EC-2480'}


@U.fix
def legs(by):
    # R9 (RegioJet): out R 1417 Praha-Vršovice 12:52 → Brno 16:40; back R 1434 Brno 17:20 → Praha-Vršovice 21:03.
    # Brno depot end 15 min beyond the terminus (no depot run in the data).
    U.depot(by, 'R9 Brno in', BH, BO, t_a=U.at(by, '1417', BH, 'arr'))
    U.depot(by, 'R9 Brno out', BO, BH, t_b=U.at(by, '1434', BH))
    # R9 Havlíčkův Brod – Brno: R 1447 Havlíčkův Brod 16:01 → Brno 17:43, R 1442 Brno 18:20 → Havlíčkův Brod 19:57
    U.depot(by, 'R9 HB Brno in', BH, BO, t_a=U.at(by, '1447', BH, 'arr'))
    U.depot(by, 'R9 HB Brno out', BO, BH, t_b=U.at(by, '1442', BH))
    # R19: R 869 / R 866, real Praha Jih runs; Brno depot 15 min
    U.depot(by, 'R19 Brno in', BH, BO, t_a=U.at(by, '869', BH, 'arr'))
    U.depot(by, 'R19 Brno out', BO, BH, t_b=U.at(by, '866', BH))
    # Ex3 Budapest: EC 281 Praha 13:36 → Kúty, EC 278 Kúty 12:55 → Praha (game: Kúty – Bratislava – Budapest)
    U.foreign(by, '281', 'EC 281 Budapest', out=[KU, BA, BUD_N])
    U.foreign(by, '278', 'EC 278 Budapest', back=[BUD_N, BA, KU])
    # Ex3 Wien: rj 255 Praha 14:36 → Hohenau, rj 252 Hohenau 11:54 → Praha (game: Břeclav – Wien Hbf)
    U.foreign(by, '255', 'rj 255 Wien', out=[WIEN])
    U.foreign(by, '252', 'rj 252 Wien', back=[WIEN])
    # RegioJet Budapest via Wien: RJ 1035 Praha-Malešice 12:45 → Hohenau, RJ 1034 Hohenau 15:24 → Malešice
    U.foreign(by, '1035', 'RJ 1035 Budapest', out=[WIEN, BUD_D])
    U.foreign(by, '1034', 'RJ 1034 Budapest', back=[BUD_D, WIEN])
    # RegioJet Bratislava: RJ 1043 Malešice 10:45 → Kúty, RJ 1048 Kúty 13:28 → Malešice
    U.foreign(by, '1043', 'RJ 1043 Bratislava', out=[KU, BA])
    U.foreign(by, '1048', 'RJ 1048 Bratislava', back=[BA, KU])
    # Leo Express Bratislava: LE 1245 Praha 15:17 → Kúty, LE 1246 Kúty 14:29 → Praha
    U.foreign(by, '1245', 'LE 1245 Bratislava', out=[KU, BA])
    U.foreign(by, '1246', 'LE 1246 Bratislava', back=[BA, KU])


def wp(pairs):
    return {k: v for k, v in pairs}


def malesice(num, out):
    """the real empty run of R9 train `num` between Praha-Malešice and Praha-Vršovice"""
    a, b = (MAL, PV) if out else (PV, MAL)
    return {'raw': (num, a, b), 'route': ['DEPOT', PV] if out else [PV, 'DEPOT'], 'name': MAL}


R9_OUT, R9_IN = '1417', '1434'
JI_OUT, JI_IN = '1419', '1426'
JI = 'Jihlava město'
LE_OUT, LE_IN = 'LE 1245 Bratislava', 'LE 1246 Bratislava'

LINES = [
    {
        'id': 'r9', 'name': 'R9', 'area': A_R, 'svc': '9', 'inv_svcs': {'9'}, 'every': 120, 'cat': 'R', 'min_turn': 0,
        'legs': [malesice('1401', True), R9_OUT, 'R9 Brno in', 'R9 Brno out', R9_IN, malesice('1438', False)],
        'turns': [0, 0, 5, 0, 0, 5],
        'extra_real': {R9_OUT: ['1409', '1413', '1421', '1425', '1429'], R9_IN: ['1416', '1420', '1424', '1428']},
        'wait_points': wp([((R9_OUT, PH), IMP), ((R9_OUT, 'Kolín'), IMP), ((R9_OUT, 'Havlíčkův Brod'), IMP),
                           ((R9_OUT, 'Tišnov'), IMP), ((R9_OUT, 'Brno-Královo Pole'), BEFORE),
                           ((R9_IN, 'Tišnov'), IMP), ((R9_IN, 'Havlíčkův Brod'), IMP), ((R9_IN, 'Kolín'), IMP),
                           ((R9_IN, PH), IMP)]),
        'notes': [
            'The trains no longer stop at Křižanov. In the save of 2 December no other line with trains stops there.',
            'RegioJet runs R9 from 13 December 2026. Praha – Havlíčkův Brod – Brno every 2 h: Praha hl. n. L:02, Brno in S:40; back from Brno L:20, Praha hl. n. S:59.',
            'Praha end: Praha-Malešice, on RegioJet\'s real empty runs: out S:39, Praha-Vršovice S:46; back Praha-Vršovice L:08, Malešice L:15. Brno end: Brno odstavné nádraží, 15 min each way, until RegioJet\'s real place is known.',
            'Timed: the termini, Praha hl. n., Kolín, Havlíčkův Brod and Tišnov both ways, Brno-Královo Pole (the stop before Brno hl. n.).',
        ],
    },
    {
        'id': 'r9-jihlava', 'name': 'R9 Jihlava', 'area': A_R, 'svc': '9', 'inv_svcs': {'9'}, 'every': 120, 'cat': 'R', 'min_turn': 0,
        'B': JI,
        'legs': [malesice('1403', True), JI_OUT, JI_IN, malesice('1432', False)],
        'turns': [0, 10, 0, 5],
        'wait_points': wp([((JI_OUT, PH), IMP), ((JI_OUT, 'Kolín'), IMP), ((JI_OUT, 'Havlíčkův Brod'), IMP),
                           ((JI_IN, 'Havlíčkův Brod'), IMP), ((JI_IN, 'Kolín'), IMP), ((JI_IN, PH), IMP)]),
        'notes': [
            'Praha – Havlíčkův Brod – Jihlava město every 2 h, in the hours between the Brno trains: Praha hl. n. S:02, Jihlava město in S:26; back from Jihlava město L:32, Praha hl. n. L:59. With R9 to Brno there is a train every hour Praha – Havlíčkův Brod.',
            'Praha end: Praha-Malešice, on RegioJet\'s real empty runs: out L:34, Praha-Vršovice L:44; back Praha-Vršovice S:14, Malešice S:21. The train waits at Jihlava město for the real 1 h 06 min.',
            'Timed: the termini, Praha hl. n., Kolín and Havlíčkův Brod both ways.',
        ],
    },
    {
        'id': 'r9-hb', 'name': 'R9 Havlíčkův Brod', 'area': A_R, 'svc': '9', 'inv_svcs': {'9'}, 'every': 240, 'cat': 'R', 'min_turn': 0,
        'B': BH,
        'legs': ['1447', 'R9 HB Brno in', 'R9 HB Brno out', '1442'],
        'turns': [0, 5, 0, 4],  # Havlíčkův Brod: the real 4-min turn (R 1440 in 15:57, R 1447 out 16:01)
        'extra_real': {'1442': ['1440', '1430', '1444']},
        'wait_points': wp([(('1447', 'Tišnov'), IMP), (('1442', 'Tišnov'), IMP)]),
        'notes': [
            'The R9 trains between Havlíčkův Brod and Brno only: from Havlíčkův Brod at S:01 (16:01) and from Brno at S:20 (14:20, 16:20, 18:20, 20:20 in reality, every 4 h in the game).',
            'Brno end as on R9 (odstavné nádraží 15 min). Havlíčkův Brod: the real 4-min turn.',
        ],
    },
    {
        'id': 'r19', 'name': 'R19', 'area': A_R, 'svc': '19', 'inv_svcs': {'19'}, 'every': 120, 'cat': 'R', 'min_turn': 0,
        'legs': [{'raw': ('869', JIH_V, PV), 'route': ['DEPOT', PV], 'name': PO}, '869', 'R19 Brno in', 'R19 Brno out',
                 '866', {'raw': ('866', PV, JIH_V), 'route': [PV, 'DEPOT'], 'name': PO}],
        'turns': [0, 0, 5, 0, 0, 5],
        'extra_real': {'869': ['865', '867', '871', '873', '875'], '866': ['870', '868', '864', '860']},
        'wait_points': wp([(('869', 'Svitavy'), IMP), (('869', 'Blansko'), BEFORE), (('866', PH), IMP)]),
        'notes': [
            'Praha – Pardubice – Česká Třebová – Svitavy – Brno every 2 h: Praha hl. n. L:58, Brno in L:02; back from Brno S:56, Praha hl. n. S:09.',
            'Praha end on the real empty runs to and from Praha Jih (Praha odstavné nádraží): depot L:32, Praha-Vršovice L:48; back Vršovice S:20, depot S:24. Brno odstavné nádraží 15 min beyond Brno hl. n.',
            'Timed: the termini, Pardubice hl. n. going out (7 min), Svitavy both ways, Blansko (the stop before Brno hl. n.), Praha hl. n. coming back.',
        ],
    },
    {
        'id': 'ld-ex3-budapest', 'name': 'Ex3 Budapest', 'area': A_EX, 'svc': ['3', 'EC-1156'], 'inv_svcs': EX3, 'every': 120, 'cat': 'EC', 'min_turn': 0,
        'legs': [{'raw': ('281', JIH_O, PH), 'route': ['DEPOT', PH], 'name': PO}, 'EC 281 Budapest', 'EC 278 Budapest',
                 {'raw': ('278', PH, JIH_O), 'route': [PH, 'DEPOT'], 'name': PO}],
        'turns': [0, 10, 0, 5],
        'extra_real': {'EC 281 Budapest': ['273', '275', '277', '279', '283'], 'EC 278 Budapest': ['282', '280', '276', '274', '272']},
        'wait_points': wp([(('EC 281 Budapest', 'Pardubice hl. n.'), IMP), (('EC 281 Budapest', BR), IMP),
                           (('EC 281 Budapest', KU), FOREIGN), (('EC 278 Budapest', KU), FOREIGN),
                           (('EC 278 Budapest', BR), BEFORE), (('EC 278 Budapest', 'Pardubice hl. n.'), IMP)]),
        'notes': [
            'EC and rj Praha – Brno – Břeclav – Bratislava – Budapest every 2 h: Praha hl. n. L:36, back into Praha S:23. Real times to Kúty, then 10 min per station (Bratislava, Budapest).',
            'Praha end on the real empty runs from and to Praha Jih (Praha odstavné nádraží).',
            'EC 283 / 282 really end at Nové Zámky; the Praha slot at 15:36 has no real train in JR2027 but the line runs it.',
        ],
    },
    {
        'id': 'ld-ex3-wien', 'name': 'Ex3 Wien', 'area': A_EX, 'svc': ['3', 'EC-1181'], 'inv_svcs': EX3, 'every': 120, 'cat': 'rj', 'min_turn': 0,
        'legs': [{'raw': ('255', JIH_V, PH), 'route': ['DEPOT', PH], 'name': PO}, 'rj 255 Wien', 'rj 252 Wien',
                 {'raw': ('252', PH, JIH_V), 'route': [PH, 'DEPOT'], 'name': PO}],
        'turns': [0, 10, 0, 5],
        'extra_real': {'rj 255 Wien': ['51', '53', '55', '253', '257', '259'], 'rj 252 Wien': ['258', '256', '254', '56', '54']},
        'wait_points': wp([(('rj 255 Wien', 'Pardubice hl. n.'), IMP), (('rj 255 Wien', BR), IMP),
                           (('rj 252 Wien', BR), BEFORE), (('rj 252 Wien', 'Pardubice hl. n.'), IMP)]),
        'notes': [
            'railjet Praha – Pardubice – Brno – Břeclav – Wien every 2 h: Praha hl. n. S:36, back into Praha L:23. Real times to Hohenau (not in the game), then 10 min to Wien Hbf.',
            'Praha end on the real empty runs from and to Praha Jih (Praha odstavné nádraží). The real railjets go on to Graz, Villach or Linz; in the game all end at Wien.',
        ],
    },
    {
        'id': 'rj-budapest', 'name': 'RJ Budapest', 'area': A_EX, 'svc': 'RJ', 'inv_svcs': {'RJ'}, 'every': 240, 'cat': 'RJ', 'min_turn': 0,
        'legs': [{'raw': ('1035', 'Praha-Malešice', 'Praha-Zahradní Město'), 'route': ['DEPOT', 'Praha-Zahradní Město'], 'name': 'Praha-Malešice'},
                 'RJ 1035 Budapest', 'RJ 1034 Budapest',
                 {'raw': ('1034', 'Praha-Zahradní Město', 'Praha-Malešice'), 'route': ['Praha-Zahradní Město', 'DEPOT'], 'name': 'Praha-Malešice'}],
        'turns': [0, 10, 0, 5],
        'extra_real': {'RJ 1035 Budapest': ['1031', '1033', '1037'], 'RJ 1034 Budapest': ['1030', '1032', '1036']},
        'wait_points': wp([(('RJ 1035 Budapest', PH), IMP), (('RJ 1035 Budapest', BR), IMP),
                           (('RJ 1034 Budapest', BR), BEFORE), (('RJ 1034 Budapest', PH), IMP)]),
        'notes': [
            'RegioJet Praha – Brno – Břeclav – Wien – Budapest every 4 h, from Praha-Malešice (the real depot runs) via Praha-Zahradní Město and Praha hl. n. Real times to Hohenau (not in the game), then 10 min per station.',
            'RJ 1037 / 1030 really run only to or from Wien; they use this line\'s slots.',
        ],
    },
    {
        'id': 'rj-bratislava', 'name': 'RJ Bratislava', 'area': A_EX, 'svc': 'RJ', 'inv_svcs': {'RJ'}, 'every': 240, 'cat': 'RJ', 'min_turn': 0,
        'legs': [{'raw': ('1043', 'Praha-Malešice', 'Praha-Zahradní Město'), 'route': ['DEPOT', 'Praha-Zahradní Město'], 'name': 'Praha-Malešice'},
                 'RJ 1043 Bratislava', 'RJ 1048 Bratislava',
                 {'raw': ('1048', 'Praha-Zahradní Město', 'Praha-Malešice'), 'route': ['Praha-Zahradní Město', 'DEPOT'], 'name': 'Praha-Malešice'}],
        'turns': [0, 10, 0, 5],
        'extra_real': {'RJ 1043 Bratislava': ['1041', '1045', '1047'], 'RJ 1048 Bratislava': ['1044', '1046', '1052']},
        'wait_points': wp([(('RJ 1043 Bratislava', PH), IMP), (('RJ 1043 Bratislava', BR), IMP), (('RJ 1043 Bratislava', KU), FOREIGN),
                           (('RJ 1048 Bratislava', KU), FOREIGN), (('RJ 1048 Bratislava', BR), BEFORE), (('RJ 1048 Bratislava', PH), IMP)]),
        'notes': [
            'RegioJet Praha – Brno – Břeclav – Kúty – Bratislava every 4 h, from Praha-Malešice (the real depot runs). Real times to Kúty, then 10 min to Bratislava.',
            'RJ 1045 / 1046 really run on to or from Žilina; they use this line\'s slots.',
        ],
    },
]


def le_line(by):
    """LE Bratislava every 480 with the Praha turn at 20 min: the return runs later than the real LE 1246 (the
    Bratislava wait takes the slack). Returns the line with its turns set from the data."""
    o, i = by[LE_OUT], by[LE_IN]
    run_out = o['stops'][-1]['arr'] - o['stops'][0]['dep']
    run_in = i['stops'][-1]['arr'] - i['stops'][0]['dep']
    turn_b = 960 - int(run_out) - int(run_in) - 20
    return turn_b


LE = {
    'id': 'le-bratislava', 'name': 'LE', 'area': A_LE, 'svc': 'LE', 'inv_svcs': {'LE'}, 'every': 480, 'step': 1, 'cat': 'LE', 'min_turn': 0,
    'rep_out': LE_OUT, 'rep_in': LE_IN,
    'extra_real': {'in': ['1242']},
    'wait_points': wp([(('out', BR), IMP), (('out', KU), FOREIGN), (('in', KU), FOREIGN), (('in', BR), IMP),
                       (('in', 'Přerov'), IMP)]),
    'notes': [
        'Leo Express Praha – Olomouc – Přerov – Hodonín – Břeclav – Bratislava (not via Brno), every 8 h on the real LE 1245 (Praha 15:17). Real times to Kúty, then 10 min to Bratislava.',
        'Leo Express turns at Praha hl. n. in 20 min at most, so the way back runs later than the real LE 1246 (see the round trip); the long wait is at Bratislava.',
        'The real second pair: LE 1242 from Bratislava (Břeclav 6:54); the morning train out of Praha now ends at Brno (not modelled).',
    ],
}
LINES.append(LE)
VEHICLES = {
    'r9': 'Vehicles: RegioJet 362.2 or 388.2 with six RegioJet coaches, until its new units arrive in 2027. The save of 2 December still has ČD trains here.',
    'r9-jihlava': 'Vehicles: as R9 (RegioJet).',
    'r9-hb': 'Vehicles: as R9 (RegioJet; the save of 2 December still has ČD trains here).',
    'r19': 'Vehicles: ČD InterPanter 660.1, five cars: 660.1 + 662.1 + 064.1 + 662.2 + 661.1.',
    'ld-ex3-budapest': 'Vehicles: ČD 384 with eight coaches: Bmz 245, Bmz 245, Bdmpz 227, Bhmpz 228, Bmz 232, WRmz 815, Ampz 143 and a ZSSK Bmpz (vagonweb 2027, EC 281; EC 283 is a ZSSK set).',
    'ld-ex3-wien': 'Vehicles: ÖBB 1216 with a nine-car ČD ComfortJet: Bdmpz 883, four Bmpz 885, Bbmpz 884, BRmpz 882, Ampz 881, Afmpz 880 (vagonweb 2027).',
    'rj-budapest': 'Vehicles: RegioJet 388.2 with five coaches: Ap100, A000, AB000, Bm000, Bp200 (vagonweb 2027; shorter than usual while R9 needs coaches).',
    'rj-bratislava': 'Vehicles: RegioJet 388.2 with five coaches: Ap100, A000, AB000, Bm000, Bp200 (vagonweb 2027; shorter than usual while R9 needs coaches).',
    'le-bratislava': 'Vehicles: Leo Express FLIRT (class 480).',
}
for _L in LINES:
    _L['notes'].append(VEHICLES[_L['id']])


def both(*pairs):
    return {p for a, b in pairs for p in ((a, b), (b, a))}


LISTED = both(('Žďár nad Sázavou', 'Praha-Vršovice'), ('Žďár nad Sázavou', 'Havlíčkův Brod'),
              ('Česká Třebová', 'Březová nad Svitavou'), ('Letovice', 'Brno hl. n.'), ('Praha-Vršovice', 'Česká Třebová'),
              ('Pardubice hl. n.', 'Kolín'), ('Pardubice hl. n.', 'Praha hl. n.'), ('Česká Třebová', 'Pardubice hl. n.'),
              ('Česká Třebová', 'Praha hl. n.'), ('Břeclav', 'Brno hl. n.'), ('Kúty', 'Břeclav'), ('Brno hl. n.', 'Kúty'),
              ('Břeclav', 'Pardubice hl. n.'), ('Pardubice hl. n.', 'Praha-Zahradní Město'), ('Brno hl. n.', 'Brno-Židenice'),
              ('Praha hl. n.', 'Olomouc hl. n.'), ('Praha hl. n.', 'Přerov'), ('Olomouc hl. n.', 'Kolín'), ('Česká Třebová', 'Břeclav'), ('Kolín', 'Kúty'))
LISTED.add(('Havlíčkův Brod', 'Praha-Vršovice'))  # R 1402 Žďár nad Sázavou – Praha, seen from R9 Jihlava
NOT_MODELLED = [
    '<b>Other trains at Jihlava:</b> R11 Brno – Jihlava – České Budějovice and the local trains (Třebíč, Tábor, Slavonice, Znojmo).',
    '<b>Single R9 and R19 trains:</b> R 1402 Žďár nad Sázavou 4:29 – Praha-Vršovice; R 877 Praha-Vršovice 19:48 – Česká Třebová; the R19 Česká Třebová – Brno train.',
    '<b>Ex3 single trains:</b> rj 271 Brno 6:18 – Kúty, rj 578 Brno 7:25 – Praha-Vršovice, rj 579 Praha 0:01 – Brno, rj 50 Břeclav 22:41 – Brno, rj 577 / 576 at night; rj 251 / 250 Bad Schandau – Praha – Břeclav run in Ex3 Wien\'s slots south of Praha, EC 175 / 174 Bad Schandau – Praha – Kúty in Ex3 Budapest\'s.',
    '<b>RegioJet Praha – Brno only:</b> RJ 1049 and 1053 Praha-Zahradní Město – Brno (18:05, 20:05), RJ 1040 and 1042 Brno – Praha (5:03, 6:08).',
    '<b>On the Ostrava lines:</b> the RegioJet, Leo Express, Ex1 and Ex4 trains that share Praha – Pardubice – Olomouc – Přerov or Kúty – Břeclav with these lines are on the Praha – Ostrava part of this sheet.',
]
SHARED = {
    A_R: [
        'R9 and R19 share Praha-Vršovice – Kolín and Brno: R9 leaves Praha hl. n. at L:02, R19 at L:58. In Praha the R9 trains go to Praha-Malešice and R19 to Praha odstavné nádraží; in Brno both go to Brno odstavné nádraží.',
        'R9 and R9 Jihlava share Praha – Havlíčkův Brod: from Praha hl. n. L:02 to Brno, S:02 to Jihlava. Every 4 h R9 Jihlava and R9 Havlíčkův Brod leave Havlíčkův Brod together at S:01, as in reality.',
        'R9 and R9 Havlíčkův Brod share Havlíčkův Brod – Brno: from Havlíčkův Brod R9 at L:01, R9 Havlíčkův Brod at S:01 every 4 h.',
    ],
    A_EX: [
        'From Praha hl. n. towards Brno: Ex3 Budapest L:36, Ex3 Wien S:36, RegioJet every 2 h between them (Budapest and Bratislava alternate).',
        'Beyond Břeclav the game has Wien Hbf (from Břeclav) and Kúty – Bratislava – Budapest.',
    ],
    A_LE: ['Leo Express shares Praha – Přerov with the Ostrava lines and Přerov – Břeclav with R13 and Ex4.'],
}

# real trains of each line, from the data: (leg, line numbers, from, to, must end at `to`)
REAL = {
    'r9': [(R9_OUT, {'9'}, PV, 'Brno-Královo Pole', False), (R9_IN, {'9'}, BH, PV, True)],
    'r9-jihlava': [(JI_OUT, {'9'}, PV, JI, True), (JI_IN, {'9'}, JI, PV, False)],
    'r9-hb': [('1447', {'9'}, 'Havlíčkův Brod', BH, True, 'Havlíčkův Brod'), ('1442', {'9'}, BH, 'Havlíčkův Brod', True)],
    'r19': [('869', {'19'}, PH, BH, True), ('866', {'19'}, BH, PH, False)],
    'ld-ex3-budapest': [('EC 281 Budapest', EX3, PH, KU, True), ('EC 278 Budapest', EX3, KU, PH, False)],
    'ld-ex3-wien': [('rj 255 Wien', EX3, PH, BR, True, None, 'Hohenau'), ('rj 252 Wien', EX3, BR, PH, False, 'Hohenau')],
    'rj-budapest': [('RJ 1035 Budapest', {'RJ'}, PH, BR, True, None, 'Hohenau'), ('RJ 1034 Budapest', {'RJ'}, BR, PH, False, 'Hohenau')],
    'rj-bratislava': [('RJ 1043 Bratislava', {'RJ'}, PH, BR, True, None, KU), ('RJ 1048 Bratislava', {'RJ'}, BR, PH, False, KU)],
    'le-bratislava': [(LE_OUT, {'LE'}, PH, BR, True, None, KU), (LE_IN, {'LE'}, BR, PH, False, KU)],
}


def fill_real(by, wd):
    """extra_real of every line from the data: workday trains of the line's numbers that run from `a` to `b`;
    with end=True the train must end at b (or, when given, really end at the foreign point `far_end`); with a
    `first` station the train must start there (or come from abroad at `far_start`)"""
    for L in LINES:
        ex = {}
        for spec in REAL[L['id']]:
            leg, svcs, a, b, end = spec[:5]
            first = spec[5] if len(spec) > 5 else None
            far = spec[6] if len(spec) > 6 else None
            nums = []
            for r in wd:
                nm = [s_['name'] for s_ in r['stops']]
                if r['svc'] not in svcs or a not in nm or b not in nm or nm.index(a) > nm.index(b):
                    continue
                if far and end and r['raw'][-1]['name'] != far:
                    continue
                if far and not end and first is None and r['raw'][0]['name'] != far:
                    continue
                if end and not far and nm[-1] != b and r['raw'][-1].get('cc', 'CZ') == 'CZ':
                    continue
                if first and nm[0] != first and r['raw'][0]['name'] != first:
                    continue
                nums.append(r['num'])
            ex[leg] = nums
        L['extra_real'] = ex
        # the stop before Brno hl. n. is timed on every leg that runs into Brno (Brno keeps its own real stay)
        legs_ = L.get('legs') or [L['rep_out'], L['rep_in']]
        for k in legs_:
            if not isinstance(k, str) or k not in by:
                continue
            nm = [s_['name'] for s_ in by[k]['stops']]
            if BH in nm and nm.index(BH) > 0:
                prev = nm[nm.index(BH) - 1]
                if not any(kk[1] == prev and kk[0] == k for kk in L['wait_points']):
                    L['wait_points'][(k, prev)] = BEFORE


if __name__ == '__main__':
    by, wd = base.load()
    LE['turns'] = [le_line(by), 20]
    fill_real(by, wd)
    for L in LINES:
        print(L['id'], {k: len(v) for k, v in L['extra_real'].items()})
    base.run(LINES, None, LISTED, shared=SHARED, not_modelled=NOT_MODELLED)

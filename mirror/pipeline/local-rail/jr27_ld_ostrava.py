"""JR2027 part: long-distance lines Praha – Ostrava (– Bohumín / Čadca / Poland), Ex2 Praha – Vsetín – Púchov, Ex4
Poland – Ostrava – Břeclav – Wien and R8 Brno – Ostrava – Bohumín. On the Trains long distance sheet (build_trains.py long).

Built lines (from MD-CR v4, archive "MD-CR.html"): LE Kraków (now the Leo Express Warszawa trains) and LE Bohumín;
fewest moves. Every other line is a free redesign (owner, 2 Dec 2026); the save's lines of these trains (built from older
MD-CR versions) are mapped so the sheet says what to type. Foreign ends as the game has them: Poland via Chałupki
(Zebrzydowice is not in the game: its trains run via Chałupki there), Wien Hbf from Břeclav, Čadca and Púchov.
Leo Express turns at Praha hl. n. in at most 20 min: where the real return comes back later, the way back runs later
(its minutes shifted), the slack waits abroad or at Bohumín.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jr27_ld_util as U  # noqa: E402

base = U.base
PO = 'Praha odstavné nádraží'
ZM = 'Praha-Zahradní Město'
PH, OVA, BOH, PCE, OLC, PRE, BR = 'Praha hl. n.', 'Ostrava hl. n.', 'Bohumín', 'Pardubice hl. n.', 'Olomouc hl. n.', 'Přerov', 'Břeclav'
JIH_O, JIH_V = 'Vl.01435 PHAjih odj.', 'Vl.01435 PHAjih vj.'
SVI = 'Ostrava-Svinov'
CHA, WAW, KRK, CAD, WIEN, PUC = 'Chałupki', 'Warszawa Wschodnia', 'Kraków Główny', 'Čadca', 'Wien Hbf', 'Púchov'
IMP = 'important station'
REV = 'reverses'
FOREIGN = 'first station after the border'
A_EC = 'ČD and ZSSK Praha – Ostrava'
A_RJ = 'RegioJet Praha – Ostrava'
A_LE = 'Leo Express Praha – Ostrava'
A_EX2 = 'Ex2 Praha – Vsetín – Púchov'
A_EX4 = 'Ex4 Poland – Ostrava – Břeclav – Wien'
A_R8 = 'R8 Brno – Ostrava – Bohumín'


def jih(train, a, b):
    """a real empty run to or from Praha Jih (Praha odstavné nádraží), from the train's raw locations"""
    if a.startswith('Vl.'):
        return {'raw': (train, a, b), 'route': ['DEPOT', b], 'name': PO}
    return {'raw': (train, a, b), 'route': [a, 'DEPOT'], 'name': PO}


@U.fix
def legs(by):
    # Ex1 Čadca: EC 145 (Praha Jih 15:51, Praha 16:08 → Čadca 20:58), EC 142 (Čadca 11:02 → Praha 15:47 → Praha Jih)
    U.foreign(by, '145', 'EC 145 Čadca', out=[CAD])
    U.foreign(by, '142', 'EC 142 Čadca', back=[CAD])
    # Ex1 Warszawa: EC 117 (Praha 14:08 → Chałupki 18:31), EC 116 (Chałupki 9:37 → Praha 13:47); game: Chałupki – Warszawa
    U.foreign(by, '117', 'EC 117 Warszawa', out=[CHA, WAW])
    U.foreign(by, '116', 'EC 116 Warszawa', back=[WAW, CHA])
    # R Ostrava-Svinov – Čadca: R 347 (Svinov 13:41), R 346 (Čadca 13:02)
    U.foreign(by, '347', 'R 347 Čadca', out=[CAD])
    U.foreign(by, '346', 'R 346 Čadca', back=[CAD])
    # at Ostrava-Svinov it stood on track 3 for 204 of 240 min, which S2 (Trains, Frýdecko · Těšínsko) needs twice an hour (22 Dec 2026): everyone
    # gets off on track 2 (:17), the train waits empty on track 14 and comes back to track 1 to pick up for the :41
    st, dep = by['R 346 Čadca']['stops'], by['R 347 Čadca']['stops'][0]['dep'] + 240
    assert st[-1]['name'] == SVI and int(st[-1]['arr']) % 60 == 17 and int(dep) % 60 == 41, 'R Ostrava – Čadca changed: redo the wait at Ostrava-Svinov'
    a = st[-1]['arr']
    st[-1]['dep'] = a + 1
    st += [{'name': SVI, 'arr': a + 2, 'dep': dep - 3, 'req': False, 'note': 'waits empty'}, {'name': SVI, 'arr': dep - 2, 'dep': None, 'req': False}]
    by['R 347 Čadca']['stops'][0]['note'] = 'picks up on track 1'
    # Ex2: EC 127 (Praha 11:08 → Horní Lideč 15:22 → Lúky pod Makytou), EC 126 (Lúky → Horní Lideč 12:38 → Praha 16:46)
    U.foreign(by, '127', 'EC 127 Púchov', out=[PUC])
    U.foreign(by, '126', 'EC 126 Púchov', back=[PUC])
    # Ex4 Kraków: EC 205 (Zebrzydowice 11:55 → Hohenau 15:06), EC 204 (Hohenau 12:54 → Zebrzydowice 15:59)
    U.foreign(by, '205', 'EC 205 Kraków', back=[KRK, CHA], out=[WIEN], start=BOH)
    U.foreign(by, '204', 'EC 204 Kraków', back=[WIEN], out=[CHA, KRK], end=BOH)
    # Ex4 Warszawa: EC 103 (Chałupki 10:14 → Hohenau 13:06), EC 102 (Hohenau 14:54 → Chałupki 17:47)
    U.foreign(by, '103', 'EC 103 Warszawa', back=[WAW, CHA], out=[WIEN])
    U.foreign(by, '102', 'EC 102 Warszawa', back=[WIEN], out=[CHA, WAW])
    # RegioJet Čadca: the real afternoon pair RJ 1011 (Malešice 14:14, Praha-ZM 14:21 → Čadca 19:24) and RJ 1012
    # (Čadca 11:41 → Praha-ZM 16:32); the morning 1003 / 1008 would share RJ Opava's 15:21 slot (2 Dec 2026)
    U.foreign(by, '1011', 'RJ 1011 Čadca', out=[CAD])
    U.foreign(by, '1012', 'RJ 1012 Čadca', back=[CAD])
    # Leo Express Warszawa (old LE Kraków line): LE 1257 (Praha 12:23 → Zebrzydowice 16:35), LE 1264 (Zebrzydowice 14:31 → Praha 19:46)
    U.foreign(by, '1257', 'LE 1257 Warszawa', out=[WAW])
    U.foreign(by, '1264', 'LE 1264 Warszawa', back=[WAW])
    # Leo Express Čadca: LE 1255 (Praha 11:17 → Čadca 16:07), LE 1258 (Čadca 9:58 → Praha 14:47)
    U.foreign(by, '1255', 'LE 1255 Čadca', out=[CAD])
    U.foreign(by, '1258', 'LE 1258 Čadca', back=[CAD])


def wp(*items):
    return {k: v for k, v in items}


def le_turns(by, out, back, every, praha=20):
    """turns [abroad / far end, Praha] so that the vehicle stands `praha` min at Praha hl. n. before its next slot"""
    o, i = by[out], by[back]
    run = int(o['stops'][-1]['arr'] - o['stops'][0]['dep']) + int(i['stops'][-1]['arr'] - i['stops'][0]['dep'])
    cyc = every * -(-(run + praha + 5) // every)
    return [cyc - run - praha, praha]


LINES = [
    # --- ČD / ZSSK -------------------------------------------------------------------------------------------
    {
        'id': 'ld-ex1-cadca', 'name': 'Ex1 Čadca', 'area': A_EC, 'svc': ['1', 'EC-1156'], 'inv_svcs': {'1', 'EC-1156', 'EC-1251'},
        'every': 240, 'cat': 'EC', 'min_turn': 0,
        'legs': [jih('145', JIH_O, PH), 'EC 145 Čadca', 'EC 142 Čadca', jih('142', PH, JIH_O)],
        'turns': [0, 10, 0, 5],
        'wait_points': wp((('EC 145 Čadca', PCE), IMP), (('EC 145 Čadca', OLC), IMP), (('EC 145 Čadca', OVA), IMP),
                          (('EC 142 Čadca', OVA), IMP), (('EC 142 Čadca', OLC), IMP), (('EC 142 Čadca', PCE), IMP)),
        'notes': [
            'EC Praha – Ostrava – Karviná – Třinec – Čadca every 4 h: Praha hl. n. :08 (8:08, 12:08, 16:08), Čadca in :58; back from Čadca :02, Praha in :47.',
            'Praha end on the real empty runs from and to Praha Jih (Praha odstavné nádraží). The real trains go on to Žilina; in the game they end at Čadca.',
            'With Ex1 Warszawa, Praha – Ostrava has an EC every 2 h.',
        ],
    },
    {
        'id': 'ld-ex1-warszawa', 'name': 'Ex1 Warszawa', 'area': A_EC, 'svc': ['1', 'EC-1251'], 'inv_svcs': {'1', 'EC-1156', 'EC-1251'},
        'every': 240, 'cat': 'EC', 'min_turn': 0,
        'legs': [jih('117', JIH_O, PH), 'EC 117 Warszawa', 'EC 116 Warszawa', jih('116', PH, JIH_O)],
        'turns': [0, 10, 0, 5],
        'wait_points': wp((('EC 117 Warszawa', PCE), IMP), (('EC 117 Warszawa', OLC), IMP), (('EC 117 Warszawa', OVA), IMP),
                          (('EC 117 Warszawa', CHA), FOREIGN), (('EC 116 Warszawa', CHA), FOREIGN),
                          (('EC 116 Warszawa', OVA), IMP), (('EC 116 Warszawa', OLC), IMP), (('EC 116 Warszawa', PCE), IMP)),
        'notes': [
            'EC Praha – Ostrava – Bohumín – Chałupki – Warszawa every 4 h: Praha hl. n. :08 (6:08, 10:08, 14:08), back into Praha :47. Real times to Chałupki, then 10 min to Warszawa Wschodnia.',
            'The real EC 115 / 114 (Kraków – Przemyśl) runs via Zebrzydowice, which the game does not have; it runs in this line\'s slot.',
            'At Bohumín the train stands 33 min going out (engine change), so Bohumín is timed.',
        ],
    },
    {
        'id': 'ld-r-cadca', 'name': 'R Ostrava – Čadca', 'area': A_EC, 'svc': ['1', 'EC-1156'], 'inv_svcs': {'1', 'EC-1156'},
        'every': 240, 'cat': 'R', 'min_turn': 0,
        'rep_out': 'R 347 Čadca', 'rep_in': 'R 346 Čadca',
        'wait_points': wp((('out', BOH), IMP), (('in', BOH), IMP)),
        'notes': [
            'R Ostrava-Svinov – Ostrava – Bohumín – Karviná – Třinec – Čadca every 4 h: Svinov :41 (13:41, 17:41), back from Čadca :02. The real trains go on to Žilina.',
            'At Ostrava-Svinov everyone gets off on track 2 (:17). The train waits empty on track 14 and comes back to track 1 to pick up (:41), so that track 3 is free for S2.',
            'To type: first take the third train out (the line needs two; with three, the second finds track 14 taken). Then at Ostrava-Svinov put two entries before the one with the timetable: '
            'track 2 at 5997,2480, All off, no timetable; track 14, All off, every 240, offset 38, Leave up to 30. The old entry after them: track 3 → 1 at 5998,2481, offset 41 stays, Leave up to 60 → 30. Čadca: Leave up to 60 → 30. Bohumín, both entries: Leave up to 30. '
            'Do this before S2 goes to track 3.',
        ],
    },
    {
        'id': 'ld-sc', 'name': 'SC', 'area': A_EC, 'svc': ['EC-1154', '6'], 'inv_svcs': {'EC-1154', '6'},
        'every': 120, 'cat': 'SC', 'min_turn': 0,
        'legs': [jih('505', JIH_O, PH), '505', '506', jih('506', PH, JIH_O)],
        'turns': [0, 15, 0, 5],
        'wait_points': wp((('505', PCE), IMP), (('505', OLC), IMP), (('506', OLC), IMP), (('506', PCE), IMP)),
        'notes': [
            'SC Pendolino Praha – Pardubice – Olomouc – Ostrava every 2 h: Praha hl. n. L:31, Ostrava in L:45; back from Ostrava L:10, Praha in S:28.',
            'Praha end on the real empty runs from and to Praha Jih (Praha odstavné nádraží). The IC and rj trains in the same slot (Karlovy Vary, Františkovy Lázně, České Budějovice, Bohumín, Čadca) run as this line.',
        ],
    },
    {
        'id': 'ld-ex2', 'name': 'Ex2', 'area': A_EX2, 'svc': ['2'], 'inv_svcs': {'2'}, 'every': 120, 'cat': 'EC', 'min_turn': 0,
        'legs': [jih('127', JIH_V, PH), 'EC 127 Púchov', 'EC 126 Púchov', jih('126', PH, JIH_V)],
        'turns': [0, 10, 0, 5],
        'wait_points': wp((('EC 127 Púchov', OLC), IMP), (('EC 127 Púchov', 'Vsetín'), IMP), (('EC 127 Púchov', 'Horní Lideč'), IMP),
                          (('EC 126 Púchov', 'Horní Lideč'), IMP), (('EC 126 Púchov', 'Vsetín'), IMP), (('EC 126 Púchov', OLC), IMP)),
        'notes': [
            'EC Praha – Olomouc – Hranice – Vsetín – Horní Lideč – Púchov every 2 h: Praha hl. n. L:08, back into Praha S:46. Real times to Lúky pod Makytou (not in the game), then 10 min to Púchov.',
            'Praha end on the real empty runs from and to Praha Jih (Praha odstavné nádraží). The real trains end at Horní Lideč or run on to Púchov and Žilina.',
        ],
    },
    {
        'id': 'ld-ex2w', 'name': 'Ex2 until 8 April', 'area': A_EX2, 'svc': ['2'], 'inv_svcs': {'2'}, 'every': 120, 'cat': 'EC',
        'min_turn': 0, 'temporary': 'the Ex2 vehicles, until 8 April 2027', 'same_vehicles_as': 'Ex2',
        'legs': [jih('127', JIH_V, PH), {'cut': ('127', PH, 'Vsetín')}, {'cut': ('126', 'Vsetín', PH)}, jih('126', PH, JIH_V)],
        'turns': [0, 10, 0, 5],
        'wait_points': wp((('127 Praha hl. n. – Vsetín', OLC), IMP), (('126 Vsetín – Praha hl. n.', OLC), IMP)),
        'notes': [
            'Engineering works Vsetín – Horní Lideč, 13 December 2026 – 8 April 2027: the Ex2 trains run Praha – Vsetín only (ČD works timetable for line 280); replacement buses run Vsetín – Púchov (not modelled).',
            'Praha – Vsetín every 2 h: Praha hl. n. L:08, Vsetín in L:01; back from Vsetín S:57, Praha in S:46. The same minutes as the regular Ex2 on this part.',
            'Vehicles: the Ex2 trains.',
        ],
    },
    {
        'id': 'ld-ex4-krakow', 'name': 'Ex4 Kraków', 'area': A_EX4, 'svc': ['4', 'EC-1251'], 'inv_svcs': {'4', 'EC-1251'},
        'every': 240, 'cat': 'EC', 'min_turn': 0,
        'legs': ['EC 205 Kraków', 'EC 204 Kraków'], 'turns': [10, 10],
        'wait_points': wp((('EC 205 Kraków', BOH), IMP), (('EC 205 Kraków', OVA), IMP), (('EC 205 Kraków', PRE), IMP), (('EC 205 Kraków', BR), IMP),
                          (('EC 204 Kraków', BR), IMP), (('EC 204 Kraków', PRE), IMP), (('EC 204 Kraków', OVA), IMP), (('EC 204 Kraków', BOH), IMP)),
        'notes': [
            'EC Kraków – Ostrava – Přerov – Břeclav – Wien every 4 h: Ostrava :44 towards Wien (8:44, 12:44, 16:44), :13 towards Kraków (11:13, 15:13, 19:13).',
            'Real times from and to Zebrzydowice and Hohenau; the game has Chałupki (−10 min from Zebrzydowice), Kraków Główny 10 min beyond, and Wien Hbf 10 min beyond Hohenau.',
        ],
    },
    {
        'id': 'ld-ex4-warszawa', 'name': 'Ex4 Warszawa', 'area': A_EX4, 'svc': ['4', 'EC-1251'], 'inv_svcs': {'4', 'EC-1251'},
        'every': 240, 'cat': 'EC', 'min_turn': 0,
        'legs': ['EC 103 Warszawa', 'EC 102 Warszawa'], 'turns': [10, 10],
        'wait_points': wp((('EC 103 Warszawa', BOH), IMP), (('EC 103 Warszawa', OVA), IMP), (('EC 103 Warszawa', PRE), IMP), (('EC 103 Warszawa', BR), IMP),
                          (('EC 102 Warszawa', BR), IMP), (('EC 102 Warszawa', PRE), IMP), (('EC 102 Warszawa', OVA), IMP), (('EC 102 Warszawa', BOH), IMP)),
        'notes': [
            'EC Warszawa – Chałupki – Ostrava – Přerov – Břeclav – Wien every 4 h: Ostrava :44 towards Wien (6:44, 10:44, 18:44), :13 towards Warszawa (9:13, 17:13, 21:13).',
            'Real times from and to Chałupki and Hohenau; Warszawa Wschodnia 10 min beyond Chałupki, Wien Hbf 10 min beyond Hohenau.',
        ],
    },
    # --- RegioJet --------------------------------------------------------------------------------------------
    {
        # the one real pair a day (owner, 2 Dec 2026: "I miss Opava"): RJ 1013 Praha-ZM 15:21 → Opava východ 19:21,
        # RJ 1004 Opava východ 6:33 → Praha-ZM 10:32, every 480 (the game's longest interval)
        'id': 'rj-opava', 'name': 'RJ Opava', 'area': A_RJ, 'svc': ['RJ'], 'inv_svcs': {'RJ'}, 'every': 480, 'cat': 'RJ', 'min_turn': 0,
        'legs': [{'raw': ('1013', 'Praha-Malešice', ZM), 'route': ['DEPOT', ZM], 'name': 'Praha-Malešice'}, '1013', '1004',
                 {'raw': ('1004', ZM, 'Praha-Malešice'), 'route': [ZM, 'DEPOT'], 'name': 'Praha-Malešice'}],
        'step': 60, 'turns': [0, 12, 0, 5],  # back at :33 twelve minutes after it arrives (real 6:33): its 6:33 hour would share Praha hl. n. :25 with RJ Havířov
        'wait_points': wp((('1013', PH), IMP), (('1013', 'Ostrava-Svinov'), IMP), (('1004', 'Ostrava-Svinov'), IMP), (('1004', PH), IMP)),
        'notes': [
            'RegioJet Praha – Pardubice – Olomouc – Ostrava-Svinov – Opava východ: the one real pair a day, every 8 h in the game. Out from Praha hl. n. at 15:40 (Opava 19:21), as the real train.',
            'Back from Opava at :33 (the real 6:33), but in the game 12 min after it arrives (19:33), not at 6:33: that hour would meet RJ Havířov at Praha hl. n. (:25). From and to Praha-Malešice on the real empty runs.',
            'Tracks: Ostrava-Svinov 1 (at 5998,2481) towards Opava and 2 (at 5997,2480) back; Opava východ 2.',
        ],
    },
    {
        'id': 'rj-havirov', 'name': 'RJ Havířov', 'area': A_RJ, 'svc': ['RJ'], 'inv_svcs': {'RJ'}, 'every': 240, 'cat': 'RJ', 'min_turn': 0,
        'legs': [{'raw': ('1009', 'Praha-Malešice', ZM), 'route': ['DEPOT', ZM], 'name': 'Praha-Malešice'}, '1009', '1018',
                 {'raw': ('1018', ZM, 'Praha-Malešice'), 'route': [ZM, 'DEPOT'], 'name': 'Praha-Malešice'}],
        'turns': [0, 10, 0, 5],
        'wait_points': wp((('1009', PH), IMP), (('1009', OVA), IMP), (('1018', OVA), IMP), (('1018', PH), IMP)),
        'notes': [
            'RegioJet Praha – Pardubice – Olomouc – Ostrava – Havířov every 4 h: Praha hl. n. :40 (13:40), Havířov in :29; back from Havířov :32, Praha :25.',
            'From and to Praha-Malešice on the real empty runs (via Praha-Zahradní Město, not a stop).',
        ],
    },
    {
        'id': 'rj-cadca', 'name': 'RJ Čadca', 'area': A_RJ, 'svc': ['RJ'], 'inv_svcs': {'RJ'}, 'every': 240, 'cat': 'RJ', 'min_turn': 0,
        'legs': [{'raw': ('1011', 'Praha-Malešice', ZM), 'route': ['DEPOT', ZM], 'name': 'Praha-Malešice'}, 'RJ 1011 Čadca', 'RJ 1012 Čadca',
                 {'raw': ('1012', ZM, 'Praha-Malešice'), 'route': [ZM, 'DEPOT'], 'name': 'Praha-Malešice'}],
        'turns': [0, 10, 0, 5],
        'wait_points': wp((('RJ 1011 Čadca', PH), IMP), (('RJ 1011 Čadca', OVA), IMP), (('RJ 1012 Čadca', OVA), IMP), (('RJ 1012 Čadca', PH), IMP)),
        'notes': [
            'RegioJet Praha – Ostrava – Havířov – Třinec – Čadca every 4 h: Praha hl. n. :40 (7:40), Čadca in :20; back from Čadca :33, Praha :25. The real trains go on to Žilina and Košice.',
            'With RJ Havířov, Praha – Ostrava has a RegioJet every 2 h. The Návsí trains (RJ 1015, 1017; 1002, 1006) run in this line\'s slots.',
        ],
    },
    # --- Leo Express -----------------------------------------------------------------------------------------
    {
        'id': 'le-krakow', 'name': 'LE Warszawa', 'area': A_LE, 'svc': ['LE'], 'inv_svcs': {'LE'}, 'every': 240, 'step': 1, 'cat': 'LE', 'min_turn': 0,
        'rep_out': 'LE 1257 Warszawa', 'rep_in': 'LE 1264 Warszawa',
        'wait_points': wp((('out', PRE), REV), (('out', BOH), IMP), (('in', BOH), IMP), (('in', OLC), IMP)),
        'notes': [
            'Leo Express Praha – Pardubice – Olomouc – Ostrava – Bohumín – Warszawa every 4 h on the real LE 1257 (Praha 12:23): the trains that went to Kraków in 2026 now go to Warszawa. Real times to Zebrzydowice, then 10 min to Warszawa Wschodnia (the game runs Bohumín – Warszawa without Zebrzydowice).',
            'Praha hl. n.: 20 min turn, so the way back runs later than the real LE 1264 (see the round trip); the wait is at Warszawa.',
        ],
    },
    {
        'id': 'le-bohumin', 'name': 'LE Bohumín', 'area': A_LE, 'svc': ['LE'], 'inv_svcs': {'LE'}, 'every': 480, 'cat': 'LE', 'min_turn': 0,
        'rep_out': '1253', 'rep_in': '1254', 'turns': [10, 10],
        'wait_points': wp(),
        'notes': [
            'Leo Express Praha – Ostrava – Bohumín every 8 h on the real LE 1253 (Praha 10:23 → Bohumín 14:04) and LE 1254 (Bohumín 5:57 → Praha 10:13), 10 min at Praha hl. n. as in reality. The train waits at Bohumín until the 21:57 slot.',
            'In the 2027 timetable these trains no longer stop at Přerov.',
        ],
    },
    {
        'id': 'le-cadca', 'name': 'LE Čadca', 'area': A_LE, 'svc': ['LE'], 'inv_svcs': {'LE'}, 'every': 480, 'step': 1, 'cat': 'LE', 'min_turn': 0,
        'rep_out': 'LE 1255 Čadca', 'rep_in': 'LE 1258 Čadca',
        'wait_points': wp((('in', BOH), IMP)),
        'notes': [
            'Leo Express Praha – Ostrava – Karviná – Třinec – Čadca every 8 h on the real LE 1255 (Praha 11:17) and LE 1263 (19:17); the real trains go on to Žilina and Košice.',
            'Praha hl. n.: 20 min turn, so the way back runs later than the real LE 1258 (Čadca 9:58); the wait is at Čadca.',
        ],
    },
    # --- R8 --------------------------------------------------------------------------------------------------
    {
        'id': 'ld-r8', 'name': 'R8', 'area': A_R8, 'svc': ['8'], 'inv_svcs': {'8'}, 'every': 60, 'cat': 'R', 'min_turn': 0,
        'rep_out': '1113', 'rep_in': '1120', 'turns': [10, 10],
        'wait_points': wp((('out', 'Brno hl. n.'), IMP), (('out', PRE), IMP), (('in', PRE), IMP), (('in', 'Brno hl. n.'), IMP)),
        'notes': [
            'RegioJet R8 Brno-Královo Pole – Brno hl. n. – Vyškov – Přerov – Ostrava – Bohumín every hour: Brno-Královo Pole :45 (Brno hl. n. :02), Bohumín in :31; back from Bohumín :27, Brno-Královo Pole in :14.',
            'Real turns: 56 min at Bohumín, 31 min at Brno-Královo Pole.',
        ],
    },
]
VEHICLES = {
    'ld-ex1-cadca': 'Vehicles: as in 2026 (ČD and ZSSK EC: locomotive with coaches).',
    'ld-ex1-warszawa': 'Vehicles: as in 2026 (ČD and PKP Intercity EC: locomotive with coaches).',
    'ld-r-cadca': 'Vehicles: as in 2026 (ČD and ZSSK: locomotive with coaches).',
    'ld-sc': 'Vehicles: as in 2026 (ČD 680 Pendolino on the SC; the IC / rj in its slots are locomotive-hauled).',
    'ld-ex2': 'Vehicles: as in 2026 (ČD EC: locomotive with coaches).',
    'ld-ex2w': None,
    'ld-ex4-krakow': 'Vehicles: ČD 384 with seven PKP Intercity coaches: A9, WR, B10, three B9, B11 (vagonweb 2027).',
    'ld-ex4-warszawa': 'Vehicles: ČD 384 with seven PKP Intercity coaches: A9, WR, B10, three B9, B11 (vagonweb 2027).',
    'rj-havirov': 'Vehicles: RegioJet locomotive with RegioJet coaches.',
    'rj-opava': 'Vehicles: RegioJet locomotive with RegioJet coaches.',
    'rj-cadca': 'Vehicles: RegioJet locomotive with RegioJet coaches.',
    'le-krakow': 'Vehicles: Leo Express FLIRT (class 480).',
    'le-bohumin': 'Vehicles: Leo Express FLIRT (class 480).',
    'le-cadca': 'Vehicles: Leo Express FLIRT (class 480).',
    'ld-r8': 'Vehicles: RegioJet locomotive with RegioJet coaches (as in 2026).',
}
for _L in LINES:
    if VEHICLES[_L['id']]:
        _L['notes'].append(VEHICLES[_L['id']])


def ends(r):
    """(where the train really starts, where it really ends): its first / last location in the data"""
    return r['raw'][0]['name'], r['raw'][-1]['name']


# real trains of each leg: line numbers, and a test on the train's real ends (raw first / last location)
JIH = ('Vl.01435 PHAjih odj.', 'Vl.01435 PHAjih vj.', 'Praha-Vršovice', 'Praha hl. n.', 'Praha-Malešice')
REAL = {
    'ld-ex1-cadca': {'EC 145 Čadca': ({'1'}, lambda a, b: b == CAD and a in JIH),
                     'EC 142 Čadca': ({'EC-1156'}, lambda a, b: a == CAD and b in JIH)},
    'ld-ex1-warszawa': {'EC 117 Warszawa': ({'1'}, lambda a, b: b in (CHA, 'Zebrzydowice') and a in JIH),
                        'EC 116 Warszawa': ({'EC-1251'}, lambda a, b: a in (CHA, 'Zebrzydowice') and b in JIH)},
    'ld-r-cadca': {'out': ({'1'}, lambda a, b: a == 'Ostrava-Svinov' and b == CAD),
                   'in': ({'EC-1156'}, lambda a, b: a == CAD and b == 'Ostrava-Svinov')},
    'ld-sc': {'505': ({'EC-1154', '6'}, lambda a, b: b in (OVA, BOH, CAD) and a not in (BOH, OVA)),
              '506': ({'EC-1154', 'EC-1156'}, lambda a, b: a in (OVA, BOH) or (a == CAD and b in JIH and False))},
    'ld-ex2w': {'127 Praha hl. n. – Vsetín': ({'2'}, lambda a, b: False), '126 Vsetín – Praha hl. n.': ({'2'}, lambda a, b: False)},
    'ld-ex2': {'EC 127 Púchov': ({'2'}, lambda a, b: b in ('Lúky pod Makytou', 'Horní Lideč', 'Vsetín')),
               'EC 126 Púchov': ({'2'}, lambda a, b: a in ('Lúky pod Makytou', 'Horní Lideč'))},
    'ld-ex4-krakow': {'EC 205 Kraków': ({'EC-1251'}, lambda a, b: a == 'Zebrzydowice' and b == 'Hohenau'),
                      'EC 204 Kraków': ({'4'}, lambda a, b: a == 'Hohenau' and b == 'Zebrzydowice')},
    'ld-ex4-warszawa': {'EC 103 Warszawa': ({'EC-1251'}, lambda a, b: a == CHA and b == 'Hohenau'),
                        'EC 102 Warszawa': ({'4'}, lambda a, b: a == 'Hohenau' and b == CHA)},
    'rj-havirov': {'1009': ({'RJ'}, lambda a, b: b == 'Havířov'), '1018': ({'RJ'}, lambda a, b: a == 'Havířov')},
    'rj-opava': {'1013': ({'RJ'}, lambda a, b: b == 'Opava východ'), '1004': ({'RJ'}, lambda a, b: a == 'Opava východ')},
    'rj-cadca': {'RJ 1011 Čadca': ({'RJ'}, lambda a, b: b in (CAD, 'Návsí') and a == 'Praha-Malešice'),
                 'RJ 1012 Čadca': ({'RJ'}, lambda a, b: a in (CAD, 'Návsí') and b == 'Praha-Malešice')},
    'le-krakow': {'out': ({'LE'}, lambda a, b: a == PH and b == 'Zebrzydowice'),
                  'in': ({'LE'}, lambda a, b: a == 'Zebrzydowice' and b == PH)},
    'le-bohumin': {'out': ({'LE'}, lambda a, b: a == PH and b == BOH), 'in': ({'LE'}, lambda a, b: a == BOH and b == PH)},
    'le-cadca': {'out': ({'LE'}, lambda a, b: a == PH and b == CAD), 'in': ({'LE'}, lambda a, b: a == CAD)},
    'ld-r8': {'out': ({'8'}, lambda a, b: b == BOH), 'in': ({'8'}, lambda a, b: a == BOH)},
}
# the Ex4 trains from and to Warszawa that run via Zebrzydowice (EC 107, EC 106) are in Ex4 Warszawa's slots
EX4_W = {'EC 103 Warszawa': ['107'], 'EC 102 Warszawa': ['106']}


def fill_real(by, wd):
    for L in LINES:
        ex = {}
        for leg, (svcs, test) in REAL[L['id']].items():
            ex[leg] = [r['num'] for r in wd if r['svc'] in svcs and test(*ends(r))]
        for leg, nums in EX4_W.items():
            if leg in ex:
                ex[leg] += nums
        L['extra_real'] = ex


_build_line = base.build_line


def build_line(L, by, wd):
    x = _build_line(L, by, wd)
    for t in x['entries']:  # the wait on track 14: the row, and the change list made from it, say where it is
        if L['id'] == 'ld-r-cadca' and t['stop'] == SVI and t['stay'].startswith('waits empty'):
            t['dir'] = 'track 14, All off, a new entry: see To type on the card'
    return x


base.build_line = build_line

LISTED = set()  # filled from the coverage check below: every stretch left is one of the trains in NOT_MODELLED
NOT_MODELLED = [
    '<b>On the Praha – Brno part of this sheet:</b> the RegioJet trains to and from Břeclav and Brno and the Leo Express Bratislava trains, which share Praha – Pardubice – Olomouc – Přerov with these lines.',
    '<b>RegioJet single patterns:</b> RJ 1005 Praha – Ostrava – Chałupki and RJ 1014 back, RJ 1019 Praha – Bohumín (23:14) and RJ 1000 back (4:44), the night RJ 1021 / 1022 / 1023.',
    '<b>Leo Express:</b> LE 1248 Petrovice u Karviné 20:47 – Praha, LE 1250 Čadca 2:05 – Praha-Holešovice; the Brno trains LE 1240 / 1243 / 1244 / 1247 do not run every workday.',
    '<b>Ex1 and SC singles:</b> IC 546 Návsí 5:18 – Praha and IC 547 Praha 18:08 – Návsí; SC 241 Praha – Čadca and SC 240 back run in their lines\' slots or are listed with them.',
    '<b>Ex4 Warszawa – Budapest:</b> EC 131 / 130 via Kúty, one pair a day; and the night trains EN 406 / 407 Břeclav – Chałupki, EC 417.',
    '<b>Other trains on these tracks:</b> the PKP trains Międzylesie (Wrocław) – Praha (EC 160, 260, 262, 264, 460), the Bohumín – Chałupki trains (111, 303, 307, 110), Ex2 R 520 Vsetín 4:56 – Praha and the Praha – Pardubice extras R 998 / 999, the night trains EN 442 Čadca – Praha-Michle and EN 456 Wien – Bad Schandau.',
    '<b>Ex2 replacement buses</b> Vsetín – Horní Lideč – Púchov, 13 December 2026 – 8 April 2027 (the EC Púchov – Žilina part is cancelled without replacement).',
    '<b>R8 from and to Brno hl. n.:</b> the early R8 trains from Brno hl. n. (5:02, 6:02) and the evening ones ending there (18:27, 20:27 from Bohumín) run as the hourly line.',
]


SHARED = {
    A_EC: ['From Praha hl. n. towards Ostrava: Ex1 :08 every 2 h (Čadca and Warszawa alternate), SC L:31, RegioJet :40, Leo Express :17 / :23.'],
    A_RJ: ['RJ Havířov and RJ Čadca alternate: Praha – Ostrava has a RegioJet every 2 h.'],
    A_LE: ['Leo Express Warszawa (every 4 h), Bohumín and Čadca (every 8 h each) share Praha – Bohumín.'],
    A_EX2: ['Ex2 shares Praha – Olomouc with the Ostrava trains and leaves the corridor at Hranice na Moravě.'],
    A_EX4: ['Ex4 Kraków and Ex4 Warszawa alternate: Ostrava – Břeclav has an EC every 2 h.'],
    A_R8: ['R8 shares Přerov – Bohumín with the Praha trains and Brno with R9 and R19.'],
}

if __name__ == '__main__':
    by, wd = base.load()
    for L in LINES:
        if L['id'] == 'le-krakow':
            L['turns'] = le_turns(by, 'LE 1257 Warszawa', 'LE 1264 Warszawa', 240)
        if L['id'] == 'le-cadca':
            L['turns'] = le_turns(by, 'LE 1255 Čadca', 'LE 1258 Čadca', 480)
    fill_real(by, wd)
    # the stretches left after the real trains: each belongs to a train listed in NOT_MODELLED (printed to check)
    lines = [base.build_line(L, by, wd) for L in LINES]
    covered = {(t['stops'][0]['name'], t['stops'][-1]['name']) for x in lines for t in x['legs']}
    real_nums = {r['num'] for x in lines for _, _, rs in x['real'] for r in rs}
    left = {}
    for x in lines:
        idx = {s_['name'] for t in x['legs'] for s_ in t['stops']}
        for r in wd:
            if r['svc'] not in x['L']['inv_svcs'] or r['num'] in real_nums:
                continue
            run = []
            for s_ in r['stops'] + [None]:
                if s_ is not None and s_['name'] in idx:
                    run.append(s_)
                    continue
                if len(run) >= 2 and (run[0]['name'], run[-1]['name']) not in covered:
                    LISTED.add((run[0]['name'], run[-1]['name']))
                    left.setdefault(r['num'], f"{r['num']} ({r['svc']}) {ends(r)[0]} {base.hm(r['stops'][0]['dep'])} – {ends(r)[1]}")
                run = []
    print('listed, not modelled:')
    for v in sorted(left.values()):
        print('   ', v)
    base.run(LINES, None, LISTED, shared=SHARED, not_modelled=NOT_MODELLED)

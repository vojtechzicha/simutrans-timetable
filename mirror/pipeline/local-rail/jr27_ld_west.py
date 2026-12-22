"""JR2027 part: long-distance trains west of Praha (R16, Ex6 Cheb, Ex36 München, R26) and R24 Praha – Kladno – Rakovník.
On the Trains long distance sheet (build_trains.py long).

From build_beroun.py (10–15 Oct 2026) and build_s5.py (14 Oct 2026), same structure:
- R16 cut at Rokycany (game track end), joining the real :26 in / :33 out there (R 762 / R 771).
- Ex6 Cheb (IC 560 / 561) and Ex36 München (EC 352 / alex RE 357) cut at Rokycany, which they pass without stopping
  (copies cut at the passing minute). JR2027: the München trains start and end at Praha-Holešovice instead of
  Praha-Vysočany, and carry CIS line 36 (EC; hence the card's name Ex36, owner 10 Dec 2026; the id stays ex6m for the built mark) or none (alex); the Cheb trains still use Praha-Vysočany (line 6).
- R26 cut at Čimelice, from and to the depot Praha-Malešice on the real empty runs of R 1172 / R 1171.
- R24: Masarykovo nádraží is open again from 13 Dec 2026, so R24 runs Praha Masarykovo nádraží – Rakovník on R 1226 /
  R 1229 (2026: from Praha-Bubny during the closure); 7-min turn at Masarykovo (in :53, out :00), as in reality.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({'Praha Masaryk. n.': 'Praha Masarykovo nádraží', 'Planá u M.L.': 'Planá u Mariánských Lázní',
                  'Ž. Ruda-Alžbětín': 'Železná Ruda-Alžbětín'})
base.CATS.update({'63': 'IC', '50': 'EC'})
base.DEPOTS.add('Praha-Malešice')
PH, ROK = 'Praha hl. n.', 'Rokycany'
RTAG = ' Rokycany'
CHEB = ('55', '56')     # IC Západní expres Praha – Cheb
MUNICH = ('35', '36')   # EC / alex Praha – Plzeň – München
RCOPIES = []
_load = base.load
_cache = []


def load():
    """the real data, plus copies of the Ex6 trains cut at Rokycany (the game's track end), which they pass without
    stopping: '<train> Rokycany', from their real Praha end (Vysočany or Holešovice) to Rokycany and back"""
    if _cache:
        return _cache[0]
    by_num, wd = _load()
    for r in {id(r): r for r in list(by_num.values()) + wd}.values():
        names = [s_['name'] for s_ in r['stops']]
        if r['num'][:2] not in CHEB + MUNICH or len(r['num']) != 3 or PH not in names or ROK in names:
            continue
        if 'Plzeň hl. n.' not in names:
            continue
        rok = next((l for l in r['raw'] if l['name'] == ROK), None)
        if rok is None:
            continue
        raw_names = [l['name'] for l in r['raw']]
        out = raw_names.index(ROK) > raw_names.index(PH)
        j = names.index(PH)
        st = [dict(s_) for s_ in (r['stops'][:j + 1] if out else r['stops'][j:])]
        if out:
            st.append({'name': ROK, 'arr': rok['arr'], 'dep': None, 'req': False})
        else:
            st.insert(0, {'name': ROK, 'arr': None, 'dep': rok['dep'], 'req': False})
        st[0]['arr'], st[-1]['dep'] = None, None
        c = dict(r, svc='ex6', stops=st)
        by_num[r['num'] + RTAG] = c
        if r['all5']:
            RCOPIES.append((r['num'] + RTAG, c))
    _cache.append((by_num, wd))
    return by_num, wd


base.load = load
IMP = 'important station'
A_PL = 'Praha – Beroun – Rokycany'
A_PB = 'Praha – Příbram – Čimelice'
A_KL = 'Praha – Kladno – Rakovník'

LINES = [
    {
        'id': 'r16', 'name': 'R16', 'area': A_PL, 'svc': '16', 'every': 60, 'inv_svcs': {'16'},
        'legs': [{'cut': ('762', PH, ROK)}, {'cut': ('771', ROK, PH)}],
        'turns': [7, 12], 'cut_at': [ROK],
        'wait_points': {('out', 'Beroun'): IMP, ('in', 'Beroun'): IMP},
        'notes': [
            'R16 Berounka, cut at Rokycany, where the game\'s track ends; the real train runs on via Plzeň to Klatovy.',
            'Every hour from Praha hl. n. at :04 and from Rokycany at :33. Beroun is timed both ways.',
            'The 7 min at Rokycany join two real trains (in :26, out :33). If that is too short in the game, the train waits for the next :33 and the line needs 4 vehicles.',
            'Vehicles: ČD 193 Vectron with coaches.',
        ],
    },
    {
        'id': 'ex6c', 'name': 'Ex6 Cheb', 'area': A_PL, 'svc': 'ex6', 'every': 120, 'inv_svcs': {'-'},
        'legs': ['560' + RTAG, '561' + RTAG], 'cut_at': [ROK],
        'turns': [21, 10],
        'wait_points': {},
        'notes': [
            'ČD IC Západní expres Praha – Plzeň – Cheb, cut at Rokycany, which the real trains pass without stopping.',
            'Every 2 h from Praha-Vysočany at S:15 (Praha hl. n. S:35) and from Rokycany at S:10 (Praha hl. n. L:24, Vysočany L:30). No stop between Praha hl. n. and Plzeň.',
            'Turns: 22 min at Rokycany (joining the two real passing minutes), 45 min at Praha-Vysočany.',
            'Vehicles: ČD 193 Vectron with InterJet coaches.',
        ],
    },
    {
        'id': 'ex6m', 'name': 'Ex36 München', 'area': A_PL, 'svc': 'ex6m', 'every': 120, 'inv_svcs': {'-'},
        'legs': ['352' + RTAG, '357' + RTAG], 'cut_at': [ROK],
        'turns': [21, 10],
        'wait_points': {},
        'notes': [
            'EC Praha – Plzeň – München (back as the alex RE), cut at Rokycany, which the real trains pass without stopping.',
            'From 13 December the trains start and end at Praha-Holešovice instead of Praha-Vysočany.',
            'Every 2 h from Praha-Holešovice at L:16 (Praha hl. n. L:35) and from Rokycany at L:10 (Praha hl. n. S:34, Holešovice S:43). No stop between Praha hl. n. and Plzeň.',
            'Turns: 21 min at Rokycany (joining the two real passing minutes), 33 min at Praha-Holešovice.',
            'Vehicles: Leo Express 193 with two Leo Express coaches and two of Die Länderbahn, as in your save (Leo Express runs the line since 13 December 2026).',
        ],
    },
    {
        'id': 'r26', 'name': 'R26', 'area': A_PB, 'svc': '26', 'every': 120, 'inv_svcs': {'26'},
        'legs': [{'raw': ('1172', 'Praha-Malešice', PH), 'route': ['Praha-Malešice', PH], 'name': ''},
                 {'cut': ('1172', PH, 'Čimelice')}, {'cut': ('1171', 'Čimelice', PH)},
                 {'raw': ('1171', PH, 'Praha-Malešice'), 'route': [PH, 'Praha-Malešice'], 'name': ''}],
        'turns': [9, 10, 7, 10], 'cut_at': ['Čimelice'],  # Malešice :02 → Praha hl. n. :13, out :22 (real)
        'wait_points': {('1172 Praha hl. n. – Čimelice', 'Beroun'): IMP, ('1171 Čimelice – Praha hl. n.', 'Beroun'): IMP,
                        ('1171 Čimelice – Praha hl. n.', 'Příbram'): IMP},
        'notes': [
            'Arriva R26 Praha – Příbram – Písek – České Budějovice, cut at Čimelice, where the game\'s track ends.',
            'Every 2 h from Praha hl. n. at L:22 and from Čimelice at S:21. Příbram towards Čimelice (7 min) is timed; Beroun both ways and Příbram towards Praha as important stations.',
            'From and to the depot at Praha-Malešice on the real empty runs: out S:02, back in L:48.',
            'Vehicles: Arriva 845.',
        ],
    },
    {
        'id': 'r24', 'name': 'R24', 'area': A_KL, 'svc': '24', 'every': 120, 'inv_svcs': {'24'},
        'rep_out': '1226', 'rep_in': '1229', 'turns': [10, 7],
        # Hostivice: owner, 11 Dec 2026, timed for the transfers
        'wait_points': {('out', 'Hostivice'): 'transfers', ('in', 'Hostivice'): 'transfers', ('out', 'Kladno'): IMP, ('in', 'Kladno'): IMP},
        'notes': [
            'Arriva R24 Praha Masarykovo nádraží – Kladno – Rakovník. From 13 December it starts and ends at Masarykovo nádraží again, and no longer stops at Praha-Výstaviště.',
            'Every 2 h from Praha Masarykovo nádraží at L:00 and from Rakovník at L:22. Hostivice (transfers) and Kladno are timed both ways.',
            'Turns: 54 min at Rakovník and 7 min at Masarykovo nádraží (in :53, out :00), the real minutes.',
            'Vehicles: Arriva 845, often two units.',
        ],
    },
]


def ex6_real():
    """the real workday trains of the two Ex6 lines (Rokycany copies), by direction"""
    by_num = load()[0]
    ends = lambda r: (r['stops'][0]['name'], r['stops'][-1]['name'])
    for L in LINES:
        if L['id'] not in ('ex6c', 'ex6m'):
            continue
        pre = CHEB if L['id'] == 'ex6c' else MUNICH
        mine = [(k, c) for k, c in RCOPIES if c['num'][:2] in pre]
        L['extra_real'] = {by_num[n]['num']: [k for k, c in mine if (ends(c)[-1] == ROK) == (ends(by_num[n])[-1] == ROK)]
                           for n in L['legs']}


LISTED = set()
NOT_MODELLED = [
    '<b>Beyond the game\'s track ends:</b> R16, Ex6 and Ex36 beyond Rokycany (Plzeň, Klatovy, Železná Ruda, Cheb, München); R26 beyond Čimelice (Písek – České Budějovice, also the Písek – České Budějovice shorts R 1160, 1162, 1163, 1168 and 1175); R24\'s R 1590 Praha 11:00 → Rakovník → Bečov nad Teplou beyond Rakovník.',
    '<b>Through trains Plzeň – Praha – Ostrava / Bohumín</b> (SC / IC 503, 504, 512, 515): once or twice a day, at other minutes.',
    '<b>Ex6 Cheb trains that start or end at Praha hl. n.</b> (IC 551, 553, 564, 565, 566, 567, 550) and the Ex36 München trains outside the pattern (362 Holešovice 5:13, 365 Plzeň 7:00, 364 Holešovice 19:16 → Plzeň); the München trains leave Holešovice at :06 – :19, so the game uses the :16 of EC 352.',
    '<b>R16 at other minutes:</b> R 751 Plzeň 4:22 → Praha and R 748 Praha 23:44 → Plzeň.',
    '<b>R24 at other minutes:</b> R 1221 Rakovník 5:16 and R 1223 Rakovník 7:25.',
    '<b>Engineering works</b> (pid.cz and ČD works timetables, checked 2 December 2026): none long-term on these lines in JR2027; the Praha-Radotín – Beroun and Praha-Smíchov works of November 2026 are over.',
]
SHARED = {
    A_PL: [
        'From Praha hl. n.: R16 every hour at :04, Ex6 Cheb S:35, Ex36 München L:35. Ex6 and Ex36 pass Beroun without stopping.',
    ],
    A_PB: [
        'R26 shares Praha – Beroun with R16 and Beroun – Příbram with S60 (Trains PID sheet).',
    ],
    A_KL: [
        'R24 shares Praha – Kladno with S5 and R45, and Kladno – Rakovník with S50 (Trains PID sheet).',
    ],
}

if __name__ == '__main__':
    ex6_real()
    base.run(LINES, None, LISTED, along=True, inv_svcs={'16', '26', '24'}, shared=SHARED, not_modelled=NOT_MODELLED)

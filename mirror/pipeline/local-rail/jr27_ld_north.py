"""JR2027 part: the fast trains Praha – Ústí nad Labem (R20, Ex5, R15) and R23 Kolín – Mělník – Ústí. On the Trains long
distance sheet (build_trains.py long).

From build_s4.py (14–15 Oct 2026), same structure:
- R20, Ex5 and R15 cut at Ústí nad Labem hl. n. (the game's main-track end), from and to the depot Praha Jih on the real
  empty-run minutes. JR2027: the raw empty runs start / end at "Vl.01435 PHAjih odj." or "Vl.01435 PHAjih vj."; the
  game's depot halt is "Praha ONJ - skupina C", so the cards use that name.
  R20: R 684 from the depot (14:24 → Praha hl. n. 14:33), R 684 / R 685 on Praha – Ústí, R 695 to the depot (20:25 → 20:35).
  Ex5: EC 176 from the depot (12:04 → 12:17), EC 176 / EC 173, EC 173 to the depot (13:41 → 13:51). The Tue–Fri record
  and the Monday record (ending at Děčín) have the same Praha – Ústí minutes, merged as in build_s4.py.
  R15: JR2027 has real R15 empty runs: R 606 from the depot (17:09 → 17:17), R 613 to the depot (16:31 → 16:39); in 2026
  the line borrowed Ex5's minutes.
- R23 in full, with the designed stabling at Ústí nad Labem západ between trips (no empty runs in CIS JŘ): 10 min at
  Ústí hl. n., 3 min each way (the train's own running time hl. n. – západ), as in 2026.
"""
import json
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({'Kralupy n.V.': 'Kralupy nad Vltavou', 'Praha Masaryk. n.': 'Praha Masarykovo nádraží',
                  'Ústí n. L. hl. n.': 'Ústí nad Labem hl. n.', 'Ústí n.L. západ': 'Ústí nad Labem západ',
                  'Ústí n.L.-Střekov': 'Ústí nad Labem-Střekov', 'Litoměřice hor.n.': 'Litoměřice horní nádraží',
                  'Kynšperk n.O.': 'Kynšperk nad Ohří'})
PH, UL, UZ = 'Praha hl. n.', 'Ústí nad Labem hl. n.', 'Ústí nad Labem západ'
JIH = 'Praha ONJ - skupina C'  # the depot Praha Jih, as the game names it
J_OUT, J_IN = 'Vl.01435 PHAjih odj.', 'Vl.01435 PHAjih vj.'  # its two raw locations in JR2027
base.DEPOTS.add(JIH)

R23_D1, R23_D2 = 'empty R23 Ústí nad Labem hl. n. – Ústí nad Labem západ', 'empty R23 Ústí nad Labem západ – Ústí nad Labem hl. n.'
# designed: 9 min at hl. n. after arriving :32 (leaves :41, a minute before R20 :42 towards Praha), 3 min to západ;
# back from západ S:11 (hl. n. S:14, out S:24)
R23_RUNS = [(R23_D1, UL, 15 * 60 + 41, UZ, 15 * 60 + 44), (R23_D2, UZ, 16 * 60 + 11, UL, 16 * 60 + 14)]
EX5 = ['170', '171', '172', '173', '174', '175', '176', '177', '178', '179', '382', '383', '384', '385', '386', '387', '458', '459']
_load = base.load


def load():
    """the real data; the EC Praha – Bad Schandau / Děčín trains whose Monday record has the same Praha-Holešovice – Ústí
    minutes as the Tue–Fri one are merged into one workday train; the designed R23 stabling runs"""
    by_num, wd = _load()
    T = json.load(open(base.TRAINS, encoding='utf-8'))
    var = {}
    for t in T:
        st = [l for l in t['locs'] if base.PA & set(l['act'])]
        if st and st[0]['num'] in EX5:
            days = {d for d in base.WEEK if base.runs(t, d)}
            if days:
                var.setdefault(st[0]['num'], []).append((days, t, st))
    for num, vs in var.items():
        if any(len(d) == 5 for d, _, _ in vs) or set().union(*(d for d, _, _ in vs)) != set(base.WEEK):
            continue

        def seg(st):
            nm = [base.full(l['name']) for l in st]
            if 'Praha-Holešovice' not in nm or UL not in nm:
                return None
            a, b = sorted((nm.index('Praha-Holešovice'), nm.index(UL)))
            return [(nm[i], st[i].get('arr') if i > a else None, st[i].get('dep') if i < b else None) for i in range(a, b + 1)]
        segs = [seg(st) for _, _, st in vs]
        if None in segs or any(s_ != segs[0] for s_ in segs):
            print('Ex5 variants not merged:', num)
            continue
        days, t, st = max(vs, key=lambda v: len(v[0]))
        rec = {'num': num, 'svc': st[0]['svc'], 'all5': True, 'raw': t['locs'],
               'stops': [{'name': base.full(l['name']), 'arr': l.get('arr'), 'dep': l.get('dep'), 'req': '0030' in l['act']} for l in st]}
        rec['stops'][0]['arr'] = None
        rec['stops'][-1]['dep'] = None
        by_num[num] = rec
        wd.append(rec)
    for num, a, t0, b, t1 in R23_RUNS:
        by_num[num] = {'num': num, 'svc': None, 'all5': True, 'depot': True, 'raw': [],
                       'stops': [{'name': a, 'arr': None, 'dep': t0, 'req': False}, {'name': b, 'arr': t1, 'dep': None, 'req': False}]}
    return by_num, wd


base.load = load
IMP = 'important station'
A_S4 = 'Praha – Kralupy – Ústí nad Labem'
A_LB = 'Kolín – Mělník – Ústí nad Labem (right bank of the Labe)'
R20_OUT, R20_IN = f'684 {PH} – {UL}', f'685 {UL} – {PH}'


def dep_out(num, loc):
    return {'raw': (num, loc, PH), 'route': ['DEPOT', PH], 'name': JIH}


def dep_in(num, loc):
    return {'raw': (num, PH, loc), 'route': [PH, 'DEPOT'], 'name': JIH}


LINES = [
    {
        'id': 'r20', 'name': 'R20', 'area': A_S4, 'svc': '20', 'every': 60, 'inv_svcs': {'20'},
        'legs': [dep_out('684', J_OUT), {'cut': ('684', PH, UL)}, {'cut': ('685', UL, PH)}, dep_in('695', J_IN)],
        'cut_at': [UL],
        'wait_points': {(R20_OUT, 'Kralupy nad Vltavou'): IMP, (R20_IN, 'Kralupy nad Vltavou'): IMP,
                        (R20_OUT, 'Lovosice'): IMP, (R20_IN, 'Lovosice'): IMP},
        'notes': [
            'Cut at Ústí nad Labem hl. n., where the game\'s track ends; the real train runs on to Děčín.',
            'Every hour from Praha hl. n. at :47 and from Ústí at :42. Kralupy nad Vltavou and Lovosice are timed both ways.',
            'From and to the depot Praha Jih (Praha ONJ - skupina C) on the real empty-run minutes: out :24, back in :35.',
            'Vehicles: ČD 162 with push-pull coaches.',
        ],
    },
    {
        'id': 'ex5', 'name': 'Ex5', 'area': A_S4, 'svc': ['5', None], 'every': 120, 'inv_svcs': {'5', None},
        'legs': [dep_out('176', J_OUT), {'cut': ('176', PH, UL)}, {'cut': ('173', UL, PH)}, dep_in('173', J_OUT)],
        'cut_at': [UL, PH],
        'wait_points': {},
        'notes': [
            'ČD railjet / EC Praha – Dresden – Berlin, cut at Ústí nad Labem hl. n. Non-stop Praha-Holešovice – Ústí.',
            'Every 2 h from Praha hl. n. at S:31 and from Ústí at S:13.',
            'From and to the depot Praha Jih (Praha ONJ - skupina C) on the real empty-run minutes: out S:04, back in L:51.',
            'On Mondays (14 December 2026 – 8 November 2027, works in Germany) the trains end at Děčín, with the same minutes as far as Ústí.',
            'The trains through Praha-Holešovice only (to and from Kúty or Břeclav) have the same Ústí minutes; in the game they start and end at Praha hl. n.',
            'Vehicles: ČD 193 or 384 with ComfortJet coaches.',
        ],
    },
    {
        'id': 'r15', 'name': 'R15', 'area': A_S4, 'svc': '15', 'every': 120, 'inv_svcs': {'15'},
        'legs': [dep_out('606', J_IN), {'cut': ('610', PH, UL)}, {'cut': ('613', UL, PH)}, dep_in('613', J_IN)],
        'turns': [10, 10, 5, 10],  # Praha hl. n.: in :25, to the depot :31 (real)
        'cut_at': [UL],
        'wait_points': {},
        'notes': [
            'R15 Krušnohor Praha – Ústí (– Most – Karlovy Vary – Cheb), cut at Ústí nad Labem hl. n. Non-stop Praha-Holešovice – Ústí.',
            'Every 2 h from Praha hl. n. at L:31 and from Ústí at L:14.',
            'From and to the depot Praha Jih (Praha ONJ - skupina C) on the real R15 empty-run minutes: out L:09, back in S:39.',
            'Vehicles: 193 Vectron with ČD InterJet coaches.',
        ],
    },
    {
        'id': 'r23', 'name': 'R23', 'area': A_LB, 'svc': '23', 'every': 120, 'inv_svcs': {'23'},
        'legs': ['1306', R23_D1, R23_D2, '1311'],
        'turns': [9, 10, 10, 10],
        'wait_points': {('1306', 'Nymburk hl. n.'): IMP, ('1311', 'Nymburk hl. n.'): IMP, ('1306', 'Mělník'): IMP,
                        ('1311', 'Mělník'): IMP, ('1306', UZ): IMP, ('1311', UZ): IMP},
        'notes': [
            'RegioJet R23 Kolín – Nymburk – Mělník – Štětí – Litoměřice – Ústí nad Labem, the whole line.',
            'Every 2 h from Kolín at L:26 and from Ústí nad Labem hl. n. at S:24. Nymburk, Mělník and Ústí nad Labem západ are timed both ways.',
            'Between trips the train stands at Ústí nad Labem západ: 9 min at Ústí hl. n., empty to západ (3 min), back 10 min before departure. These empty runs are designed; the entries at Ústí západ on them take no passengers.',
            'During its Kolín stay (in S:31, out L:26) the train goes to the Kolín sidings, as in the save: sidings out L:14 (every 120, offset 14), 12 min before Kolín.',
            'Vehicles: RegioJet 665.',
        ],
    },
]
LISTED = {(PH, 'Praha-Holešovice'), (UL, 'Praha-Holešovice'), ('Praha-Holešovice', UL)}
NOT_MODELLED = [
    '<b>Beyond Ústí nad Labem hl. n.</b> (end of the game\'s track): R20 to Děčín, Ex5 to Dresden and Berlin, R15 to Most, Karlovy Vary and Cheb.',
    '<b>Ex5 at other minutes:</b> EC 172 Praha hl. n. 20:47 and EC 179 Ústí 22:11 (Praha 23:37). Through trains that call only at Praha-Holešovice: EC 174 (Kúty → Ústí 15:41), EC 175 (Ústí 14:11 → Kúty), EC 177 (Ústí 18:11 → Břeclav), the Budapest EC 251 / EC 250 (Ústí 9:14 → Břeclav, Břeclav → Ústí 18:39) and the night EC 456 / 457. The game\'s Ex5 covers the 2-hourly slots from Praha hl. n.',
    '<b>R15 at other minutes:</b> early R 601 (Teplice 4:50), R 603 (Klášterec 4:37), R 618 (Praha 5:22) and R 620 (Ústí 4:48 → Cheb); late R 602 (Praha 21:47 → Teplice) and R 600 (Praha 22:47 → Ústí).',
    '<b>R20:</b> R 670 Praha hl. n. 23:42; the morning and evening empty runs at other minutes.',
    '<b>R23 at other minutes:</b> R 1301 Ústí 4:29, R 1303 Ústí 6:32 and R 1314 Kolín 21:26.',
    '<b>alex trains from Furth im Wald</b> run on Praha hl. n. – Praha-Holešovice: they are the Ex36 München line (west of Praha).',
    '<b>Engineering works</b> (pid.cz and ČD works timetables, checked 2 December 2026): Mondays 14 December 2026 – 8 November 2027, Ex5 ends at Děčín (no change to Ústí, modelled as is); Roudnice – Ústí day works 14 – 17 December 2026 touch only the S4 / U4 locals. Nothing else long-term on these lines.',
]
SHARED = {
    A_S4: [
        'From Praha hl. n.: R15 L:31, Ex5 S:31 (alternate hours, both non-stop Praha-Holešovice – Ústí) and R20 :47. S4 is on the Trains PID sheet.',
        'R20, Ex5 and R15 run empty from and to the depot Praha Jih.',
    ],
    A_LB: [
        'R23 shares Lysá nad Labem – Mělník – Ústí nad Labem západ with S32 and U32 (Trains PID sheet).',
    ],
}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, along=True, inv_svcs={'20', '15', '23', '5', None}, shared=SHARED, not_modelled=NOT_MODELLED)

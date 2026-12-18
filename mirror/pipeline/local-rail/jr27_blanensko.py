"""JR2027 part: the trains of okres Blansko for the Blanensko · Boskovicko sheet (Jihomoravský kraj, 18 Dec 2026), built like
jr27_svitavsko.py.

Cards: S2 Holubice and S2 Sokolnice (the hourly S2 Letovice / Skalice nad Svitavou – Brno – Holubice / Sokolnice-Telnice, as the save
runs them: two lines, each with an empty run between Skalice nad Svitavou and Letovice), S2 Rájec (Brno – Rájec-Jestřebí), Sp Letovice
(Brno – Letovice, the save's Sp260/1), S21 (Skalice nad Svitavou – Boskovice). No built card moves here.
Line names: CIS service 60NN = IDS JMK line S NN, as the save labels them. Inventory, the save's state, through runs and checks:
jr27_notes/blanensko.md.

JR2027, Mon–Fri 11–15 Jan 2027. okres_inventory() stops the build when a workday train that stops anywhere in okres Blansko is on no
card of this part and not in BUILT / ELSEWHERE / NOT_HERE.

In the owner's save (not on any sheet, so treated as built; change lists against the save of 2 Dec 2026): Os260/1 (S2 Holubice, 3
trains), Os260/2 (S2 Sokolnice, 4), Os260/3 (S2 Rájec, 2), Sp260/1 (Sp Letovice, 2). Sp260/2 (Česká Třebová – Letovice) is Svitavsko's
built card 260 Sp (Trains PID l260sp) and stays as it is.

The Sp Brno – Letovice and the Sp Letovice – Česká Třebová meet at Letovice 2 min apart (:31 / :33, :29 / :31), but they are not one
train: vagonweb shows a JMK 530 unit Brno – Letovice and a ČD 362 with two Bdmtee coaches onwards (cross-platform change). Two lines.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402
import build_trains as BT  # noqa: E402  (read only: the save export and its check, save_check)

# JR2027 abbreviations (before the first load())
base.FULL.update({'Skalice n. Svit.': 'Skalice nad Svitavou', 'Brno-Kr. Pole': 'Brno-Královo Pole', 'Křenovice hor.n.': 'Křenovice horní nádraží',
                  'Křenovice dol.n.': 'Křenovice dolní nádraží', 'N. Město na M.': 'Nové Město na Moravě', 'Žďár n.S.': 'Žďár nad Sázavou',
                  'Březová n. Svit.': 'Březová nad Svitavou', 'Unterretzbach z': 'Unterretzbach', 'Brestovec z': 'Brestovec',
                  'Vrbovce zastávka z': 'Vrbovce zastávka', 'St. Město u U.H.': 'Staré Město u Uherského Hradiště'})
base.CATS.update({'50': 'EC', '63': 'IC', '69': 'Ex', '94': 'SC', '209': 'rj', '9003': 'LE', '9004': 'RJ', '70': 'EN'})

BH, SK, LE, HO, SO, RA, BO, CT, SV = ('Brno hl. n.', 'Skalice nad Svitavou', 'Letovice', 'Holubice', 'Sokolnice-Telnice', 'Rájec-Jestřebí',
                                      'Boskovice', 'Česká Třebová', 'Svitavy')
A_2, A_21, A_SP = 'S2 Letovice – Brno – Holubice', 'Skalice nad Svitavou – Boskovice', 'Sp Brno – Letovice'
LEAVE = {60: 'Leave up to: automatic.', 120: 'Leave up to: 30 min.', 240: 'Leave up to: 30 min.'}
YOURS = 'timing point you have in the game'
BEFORE = 'stop before Brno hl. n.'
MID = 'the train number changes here, everyone stays on'

# the empty runs between Skalice nad Svitavou and Letovice (S2 Holubice, S2 Sokolnice): no real train, the running time of the S2 trains
# (11 min). In the save the trains set everyone down at one end (stop type all off), run empty and pick up at the other (only load).
_load = base.load


def load():
    by_num, wd = _load()
    for name, a, b, after in (('S2A empty', SK, LE, '4744'), ('S2B empty', LE, SK, '4738')):
        arr = by_num[after]['stops'][-1]['arr']
        assert by_num[after]['stops'][-1]['name'] == a, 'S2 changed: redo the empty runs'
        by_num[name] = {'num': f'empty {a} – {b}', 'svc': None, 'all5': True, 'depot': True,
                        'stops': [{'name': a, 'arr': None, 'dep': arr + 2, 'req': False}, {'name': b, 'arr': arr + 13, 'dep': None, 'req': False}]}
    return by_num, wd


base.load = load
base.UNTIMED_BEFORE_DEPOT = base.UNTIMED_BEFORE_DEPOT | {SK, LE}  # this process only: the empty runs leave untimed, as in the save

LINES = [
    {
        'id': 'l2h', 'name': 'S2 Holubice', 'area': A_2, 'svc': '6002', 'inv_svcs': {'6002'}, 'every': 60, 'real_cat': 'Os', 'circuit': True,
        'B': f'{SK} / {LE}',
        'legs': ['4744', 'S2A empty', '4747'], 'turns': [2, 10, 10],
        'wait_points': {('4744', BH): YOURS},
        'notes': [
            'Every hour from Holubice at :54 to Skalice nad Svitavou, and from Letovice at :57 to Holubice, through Brno hl. n. both ways.',
            'At Skalice nad Svitavou everyone gets off (stop type all off); the train runs empty to Letovice (11 min) and picks up there (only load), as in the save. The real units run on from Skalice as S2 Sokolnice instead; both ways need 8 trains for the two lines.',
            'Turns: 14 min at Holubice, 25 min at Letovice.',
            'The real 11:59 and 12:59 start at Křenovice horní nádraží, the 19:57 runs on to Vyškov na Moravě.',
            'Vehicles: type not known yet.', LEAVE[60],
        ],
    },
    {
        'id': 'l2s', 'name': 'S2 Sokolnice', 'area': A_2, 'svc': '6002', 'inv_svcs': {'none: S2 Holubice has the inventory of service 6002'},
        'every': 60, 'real_cat': 'Os', 'circuit': True, 'B': f'{LE} / {SK}',
        'legs': ['4738', 'S2B empty', '4737'], 'turns': [2, 10, 10],
        'wait_points': {('4738', BH): YOURS},
        'notes': [
            'Every hour from Sokolnice-Telnice at :40 to Letovice, and from Skalice nad Svitavou at :40 to Sokolnice-Telnice, through Brno hl. n. both ways.',
            'At Letovice everyone gets off (stop type all off); the train runs empty to Skalice nad Svitavou (11 min) and picks up there (only load).',
            'Approximate: the real trains leave Skalice at :35 in even hours and wait 9 min at Blansko; from Blansko on they run the :40 minutes.',
            'Turns: 46 min at Sokolnice-Telnice, 25 min at Skalice nad Svitavou.',
            'Vehicles: type not known yet.', LEAVE[60],
        ],
    },
    {
        'id': 'l2r', 'name': 'S2 Rájec', 'area': A_2, 'svc': '6002', 'inv_svcs': {'none: S2 Holubice has the inventory of service 6002'},
        'every': 120, 'real_cat': 'Os',
        'rep_out': '14712', 'rep_in': '14717',
        'slots': {BH: ['14:13', '15:17'], RA: ['15:11', '16:11'], 'Brno-Židenice': ['15:42', '16:42']}, 'vehicles': 2,
        'wait_points': {('in', 'Brno-Židenice'): BEFORE},
        'notes': [
            'Two trains every 2 h each way, as the real afternoon ones: from Brno hl. n. at S:13 and L:17, from Rájec-Jestřebí at L:11 and S:11. Type them as Offset and Also at; 2 trains.',
            'Brno-Židenice is timed towards Brno at :42 (the real 16:11 from Rájec leaves it at 16:40).',
            'Approximate: the slots Brno 13:17 and Rájec 13:11, 14:11 have no real train (the real afternoon trains run Brno 14:13 – 18:13, Rájec 15:11 – 18:11).',
            'The real extra trains Brno 14:49 and 16:49 and Rájec 15:36 have no slot. In the morning the trains run on to or come from Skalice nad Svitavou and Sokolnice-Telnice (listed).',
            'Turns: 22 min at Rájec-Jestřebí, 27 – 31 min at Brno hl. n.',
            'Vehicles: type not known yet.', LEAVE[120],
        ],
    },
    {
        'id': 'l2sp', 'name': 'Sp Letovice', 'area': A_SP, 'svc': '6002', 'inv_svcs': {'none: S2 Holubice has the inventory'},
        'every': 120, 'cat': 'Sp', 'real_cat': 'Sp',
        'rep_out': '2054', 'rep_in': '2059',
        'wait_points': {('in', 'Brno-Židenice'): BEFORE},
        'notes': [
            'Sp every 2 h from Brno hl. n. at L:49 and from Letovice at L:31 (Bílovice, Adamov, Blansko, Blansko město, Skalice nad Svitavou).',
            'At Letovice the Sp to Česká Třebová (Svitavsko, 260 Sp) leaves 2 min after it arrives, and the Sp from Česká Třebová arrives 2 min before it leaves: a change across the platform, not one train (a JMK 530 unit here, a ČD 362 with coaches on 260 Sp).',
            'Towards Brno it waits 5 min at Adamov (:58 – :03).',
            'Turns: 1 h at Letovice, 1 h 31 min at Brno hl. n. (the save sends the trains to the sidings at Brno: keep that).',
            'Vehicles: JMK 530 unit (vagonweb).', LEAVE[120],
        ],
    },
    {
        'id': 'l21', 'name': 'S21', 'area': A_21, 'svc': '6021', 'inv_svcs': {'6021'}, 'every': 60,
        'rep_out': '14766', 'rep_in': '14767', 'min_turn': 5,
        'wait_points': {},
        'notes': [
            'Every hour from Skalice nad Svitavou at :27 and from Boskovice at :01. Approximate: the real trains leave Skalice at :25 in even hours.',
            'Turns: 27 min at Boskovice, 19 min at Skalice nad Svitavou. One train, as in reality.',
            'Vehicles: type not known yet.', LEAVE[60],
        ],
    },
]

# the save of 2 Dec 2026 (rail_lines.tsv, rail_line_entries.tsv). state: full / part / none. save_lines: the save lines the card stands
# for. keep: the owner's depot entries, kept, with the gap to the departure the save has
STATE = {
    'l2h': {'state': 'full', 'save_lines': [1559]},
    'l2s': {'state': 'full', 'save_lines': [673]},
    'l2r': {'state': 'full', 'save_lines': [1523], 'keep': {'Brno hlavní nádraží - odstavné stání': (BH, 8)},
},
    'l2sp': {'state': 'full', 'save_lines': [1560], 'keep': {'Brno hlavní nádraží - odstavné stání': (BH, 9)}},
    'l21': {'state': 'none', 'build': True},   # no save line calls at Boskovice
}

_build_line = base.build_line


def build_line(L, by_num, workday):
    """the shared builder's line, plus 'slots' (S2 Rájec): every real departure of 2 h at a terminus as Offset and Also at of its entry,
    and the vehicles given by hand"""
    x = _build_line(L, by_num, workday)
    if not L.get('slots'):
        return x
    for e in x['entries']:
        if e['stop'] in L['slots']:
            mins = [int(t.split(':')[0]) * 60 + int(t.split(':')[1]) for t in L['slots'][e['stop']]]
            offs = sorted({base.offset(m, L['every']) for m in mins})
            e['off'], e['also'] = offs[0], offs[1:]
            e['real'] = ', '.join(L['slots'][e['stop']]) + ', then every 2 h'
    x['vehicles'] = L['vehicles']
    x['L'] = dict(L, also=x['entries'][0]['also'])
    return x


base.build_line = build_line


def missing_stations(x):
    """the card's stations that no save line calls at yet"""
    have = set()
    for rows in BT.SAVE_ENT.values():
        for r in rows:
            have |= BT.norms(r['stop'])
    names = [s_['name'] for t in x['legs'] if not t.get('depot') for s_ in t['stops']]
    return [n for n in dict.fromkeys(names) if BT.norm(n) not in have]


def save_notes(defs):
    """the card's in-game list: the change list of a card that stands for save lines (build_trains.save_check: the card's typed values
    against the save, stop by stop, and the trains; the owner's sidings entries at their new offset), placeholders to delete, and the
    stations no save line calls at yet. Inserted in the card's notes."""
    by, wd = base.load()
    for L in defs:
        st = STATE.get(L['id'], {})
        x = base.build_line(L, by, wd)
        txt = ''
        if st.get('save_lines'):
            card = BT.cards(base.page([x], shared={L['area']: ['-']}, not_modelled=['-']))[L['id']]
            keep = st.get('keep', {})
            names, items, _ = BT.save_check(card, st['save_lines'], {k: '-' for k in keep})
            for k, (stop, gap) in keep.items():
                e_ = next(e for e in x['entries'] if e['stop'] == stop)
                offs = [(o - gap) % L['every'] for o in [e_['off']] + e_['also']]
                new = str(offs[0]) + (', also at ' + ', '.join(str(o) for o in offs[1:]) if offs[1:] else '')
                for lid in st['save_lines']:
                    for r in BT.SAVE_ENT.get(str(lid), []):
                        if r['stop'].startswith(k) and r['every_min']:
                            old = r['offset_min'] + (f", also at {', '.join(r['also_at_min'].split(','))}" if r['also_at_min'] else '')
                            if (r['every_min'], old) != (str(L['every']), new):
                                items.append(f"{k} (your sidings entry, kept, {gap} min before {stop}): every {r['every_min']}, offset {old} → every {L['every']}, offset {new}")
            txt = f'In the save as {names}. To type: ' + ('; '.join(items) if items else 'nothing') + '.'
        if st.get('extra'):
            txt = (txt + ' ' + st['extra']).strip()
        if st.get('build'):
            miss = missing_stations(x)
            if miss:
                txt = (txt + ' Not in the game yet: no save line calls at ' + ', '.join(miss) + '. Build them.').strip()
        if txt:
            L['notes'].insert(-2, txt)
            st['change_list'] = txt


# --- every workday train that stops in okres Blansko ---------------------------------------------------------------------
OKRES = {'Adamov', 'Adamov zastávka', 'Blansko', 'Blansko město', 'Dolní Lhota', RA, SK, 'Doubravice nad Svitavou', 'Svitávka', 'Zboněk', LE,
         'Letovice zastávka', BO}
BUILT = {
    '260 Sp Česká Třebová – Letovice (Trains PID: l260sp; Svitavsko)': '1751 1752 1754 1755 1756 1757 1759',
    'R19 Praha – Brno (Trains long distance: r19; Svitavsko)': '860 861 862 863 864 865 866 867 868 869 870 871 872 873 874 875 876 879',
    '260 Os Česká Třebová – Letovice (Trains PID: l260os; Svitavsko)': '4760 4761 4765 4767 4769 4770 4771 4772 4774 4777 4778 4779',
}
ELSEWHERE = {
    '260: short and single trains Letovice – Březová, Svitavy, Ústí nad Orlicí, Česká Třebová (Svitavsko, Not modelled)': '1750 4762 4773 4781 4784 4786 4788',
}
NOT_HERE = {
    'S2: trains outside the afternoon patterns (morning and evening; to and from Vyškov, Křenovice, Brno-Chrlice, Modřice, Brno hl. n.; Skalice – Brno)':
        '4000 4001 4002 4003 4004 4005 4006 4007 4008 4009 4010 4011 4080 4700 4702 4703 4706 4707 '
        '4711 4712 4714 4715 4716 4717 4718 4719 4720 4721 4722 4723 4724 4726 4749 4753 4754 4755 4756 4757 4758 4759 14702',
    'single long-distance trains, early or late, that also stop at Blansko or Letovice (Not modelled on the long-distance sheet)': '52 578 579 1040 1053',
}


def okres_inventory(lines, okres=OKRES, name='Blansko'):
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
            gaps.append(f"{r['num']} {r['stops'][0]['name']} {base.hm(r['stops'][0]['dep'])} – {r['stops'][-1]['name']}")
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
    # S2: morning, evening and short trains on parts of the line
    (LE, HO), (LE, SO), (SK, HO), (SK, SO), (BH, LE), (BH, SK), (BH, RA), (BH, HO), (BH, SO), (RA, HO), (RA, SO), (RA, 'Brno-Chrlice'),
    ('Brno-Chrlice', LE), ('Brno-Chrlice', SK), (LE, 'Křenovice horní nádraží'), (SK, 'Křenovice horní nádraží'), (RA, 'Křenovice horní nádraží'),
    (LE, BH), (SK, LE), (LE, 'Modřice'), (BH, 'Brno-Chrlice'),
)
NOT_MODELLED = [
    '<b>S2:</b> the trains outside the afternoon patterns: the morning and evening trains to and from Vyškov na Moravě, Křenovice horní nádraží, Brno-Chrlice, Modřice and Brno hl. n. (Letovice and Skalice nad Svitavou – Brno, Rájec-Jestřebí – Brno-Chrlice / Sokolnice-Telnice, Holubice / Křenovice – Rájec-Jestřebí), Brno 13:59 – Letovice, and the extra Rájec trains (Brno 14:49, 16:49, Rájec 15:36).',
    '<b>Long distance at Blansko and Letovice:</b> single early and late trains (Ex3, RegioJet), on the long-distance sheet\'s own Not modelled list.',
]
SHARED = {
    A_21: ['Skalice nad Svitavou is on the S2 line: S21 comes in at :08 and leaves at :27.'],
    A_SP: ['The Sp Brno – Letovice every 2 h; at Letovice the 260 Sp and 260 Os to Česká Třebová (Svitavsko) and S2 meet it.'],
}
SHARED[A_2] = ['Through Brno hl. n. every hour: from Letovice :57 (Brno :06) to Holubice and from Skalice nad Svitavou :40 (Brno :35) to Sokolnice-Telnice; '
               'back from Holubice :54 (Brno :29) to Skalice and from Sokolnice-Telnice :40 (Brno :00) to Letovice. S2 Rájec adds two trains every 2 h Brno – Rájec-Jestřebí.']

if __name__ == '__main__':
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:  # the table in jr27_notes/blanensko.md
        for r, t in inv:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t} |")
        sys.exit()
    save_notes(LINES)
    for k, v in STATE.items():
        if v.get('change_list'):
            print('CHANGE', k, v['change_list'])
    base.run(LINES, None, LISTED, along=True, shared=SHARED, not_modelled=NOT_MODELLED)

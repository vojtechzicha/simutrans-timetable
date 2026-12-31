"""JR2027 part: the trains of okresy Břeclav and Hodonín for the Břeclavsko · Hodonínsko sheet (Jihomoravský kraj, 18 Dec 2026), built
like jr27_svitavsko.py.

New cards: S8 (Břeclav – Mikulov – Znojmo), S9 (Přerov – Staré Město – Hodonín – Břeclav), S51 (Břeclav – Šakvice), S52 (Zaječí – Kobylí
na Moravě), S61 (Bzenec – Moravský Písek), S91 Myjava and S91 Velká (Hodonín – Veselí nad Moravou – Myjava / Velká nad Veličkou, each with
a Built part Hodonín – Veselí), R13 Staré Město (Brno – Břeclav – Hodonín – Staré Město, the R13 trains Olomoucko leaves to this sheet),
ÖBB Hohenau (Břeclav – Hohenau). Moving here as they are: Ex4 Kraków, Ex4 Warszawa (Trains long distance, not built) and LE (le-bratislava,
built; the plan has it on Brno-venkov, but it never stops in okres Brno-venkov: plan correction).
Line names: CIS service 60NN = IDS JMK line S NN, as the save labels them. Inventory, the save's state, through runs and checks:
jr27_notes/breclavsko-hodoninsko.md.

JR2027, Mon–Fri 11–15 Jan 2027. okres_inventory() stops the build when a workday train that stops anywhere in okres Břeclav or Hodonín is
on no card of this part and not in BUILT / MOVED / ELSEWHERE / NOT_HERE.

Checked on 19 Dec 2026 against the planned 2027 unit rounds on vagonweb (owner's decisions of 19 Dec 2026): S51, S61 and R13 confirmed;
S8, S91 and S52 are ARRIVA vlaky trains (class 848; vagonweb lists them under ARV, read 22 Dec 2026); S9 has no 2027 page yet and stays on the timetable fit.

In the owner's save (not on any sheet, so treated as built; change lists against the save of 2 Dec 2026): S9 (Os330/1, 4 trains),
R13 Staré Město (Sp330/1, 2 trains), S61 (Os342, 1 train), S51 (Os252/1, timetable, no trains), the Built part of S91 Velká (Os343/1,
no timetable).
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402
import build_trains as BT  # noqa: E402  (read only: the save export and its check, save_check)

# the save's Moravský Písek has a broken bracket ('[S9, R13, S61> <330,342>'), so its name does not reduce like the others: mend it in memory
for _rows in BT.SAVE_ENT.values():
    for _r in _rows:
        _r['stop'] = _r['stop'].replace('[S9, R13, S61>', '[S9, R13, S61]')

# JR2027 abbreviations (before the first load())
base.FULL.update({'Skalice n. Svit.': 'Skalice nad Svitavou', 'Brno-Kr. Pole': 'Brno-Královo Pole', 'Křenovice hor.n.': 'Křenovice horní nádraží',
                  'Křenovice dol.n.': 'Křenovice dolní nádraží', 'N. Město na M.': 'Nové Město na Moravě', 'Žďár n.S.': 'Žďár nad Sázavou',
                  'Březová n. Svit.': 'Březová nad Svitavou', 'Unterretzbach z': 'Unterretzbach', 'Brestovec z': 'Brestovec',
                  'Vrbovce zastávka z': 'Vrbovce zastávka', 'St. Město u U.H.': 'Staré Město u Uherského Hradiště'})
base.CATS.update({'50': 'EC', '63': 'IC', '69': 'Ex', '94': 'SC', '209': 'rj', '9003': 'LE', '9004': 'RJ', '70': 'EN'})

BR, ZN, HR, MI = 'Břeclav', 'Znojmo', 'Hrušovany nad Jevišovkou-Šanov', 'Mikulov na Moravě'
PR, HU, SM, MP, HO, RO = 'Přerov', 'Hulín', 'Staré Město u Uherského Hradiště', 'Moravský Písek', 'Hodonín', 'Rohatec'
SA, ZA, KO, BZ = 'Šakvice', 'Zaječí', 'Kobylí na Moravě', 'Bzenec'
VE, SU, ST, MY, VV = 'Veselí nad Moravou', 'Sudoměřice nad Moravou', 'Strážnice', 'Myjava', 'Velká nad Veličkou'
BH, HOH = 'Brno hl. n.', 'Hohenau'
A_8, A_9, A_5, A_61, A_91, A_13, A_HOH = ('Břeclav – Znojmo', 'Přerov – Staré Město – Hodonín – Břeclav', 'Břeclav – Zaječí – Šakvice / Kobylí',
                                          'Bzenec – Moravský Písek', 'Hodonín – Veselí nad Moravou – Myjava / Velká nad Veličkou',
                                          'Brno – Břeclav – Staré Město', 'Břeclav – Hohenau')
LEAVE = {60: 'Leave up to: automatic.', 120: 'Leave up to: 30 min.', 240: 'Leave up to: 30 min.'}
BEFORE = 'stop before Brno hl. n.'
YOURS = 'timing point you have in the game'
CROSS = 'crossing'


def built_part(L, out_cut, in_cut, cut_at, notes):
    """the part of a full line that the save has the track for (as jr27_pardubicko.line_031): same vehicles, not counted twice"""
    return dict(L, id=L['id'] + '-built', name=L['name'] + ' (built part)', svc='none', legs=[{'cut': out_cut}, {'cut': in_cut}],
                cut_at=[cut_at], temporary='built part', same_vehicles_as=L['name'], inv_svcs={'built part: the full line has the inventory'},
                wait_points={}, notes=notes)


S91M = {
    'id': 'l91m', 'name': 'S91 Myjava', 'area': A_91, 'svc': ['6091', None], 'inv_svcs': {'6091', None}, 'every': 120,
    'rep_out': '2715', 'rep_in': '2716',
    'wait_points': {('out', SU): CROSS, ('in', SU): CROSS},
    'notes': [
        'Every 2 h from Hodonín at S:17 and from Myjava at S:18. S91 Velká runs the other hours, so Hodonín – Veselí nad Moravou has a train every hour.',
        'The train reverses at Veselí nad Moravou (12 min going out, 15 min back): both entries are timed. It crosses S91 Velká at Sudoměřice nad Moravou.',
        'Turns: 35 min at Myjava, 26 min at Hodonín.',
        'Vrbovce, Vrbovce zastávka, Brestovec and Myjava are in Slovakia and not in the game: build them, or use the Built part.',
        'Vehicles: ARRIVA 848, one unit (848A + 848M + 848B) in the Jihomoravský kraj paint (vagonweb 2027).', LEAVE[120],
    ],
}
S91V = {
    'id': 'l91v', 'name': 'S91 Velká', 'area': A_91, 'svc': ['6091', None], 'inv_svcs': {'6091', None}, 'every': 120,
    'rep_out': '2721', 'rep_in': '2718',
    'wait_points': {('out', SU): CROSS, ('in', SU): CROSS},
    'notes': [
        'Every 2 h from Hodonín at L:17 and from Velká nad Veličkou at L:35, between the S91 Myjava trains.',
        'The train reverses at Veselí nad Moravou (17 min going out, 19 min back): both entries are timed. It crosses S91 Myjava at Sudoměřice nad Moravou.',
        'The real 13:17 waits 4 min at Strážnice for a once-a-day train (Os 4173 Kyjov – Strážnice); the line runs the other hours\' minutes there (:42).',
        'Turns: 1 h 09 min at Velká nad Veličkou, 26 min at Hodonín.',
        'Vehicles: ARRIVA 848, one unit (848A + 848M + 848B) in the Jihomoravský kraj paint (vagonweb 2027).', LEAVE[120],
    ],
}
R13 = {
    'id': 'l13s', 'name': 'R13 Staré Město', 'area': A_13, 'svc': '13', 'inv_svcs': {'13'}, 'every': 120, 'cat': 'R', 'real_cat': 'R',
    'rep_out': '823', 'rep_in': '822', 'min_turn': 5,
    'extra_real': {'out': ['827', '829', '831']},  # Brno 17:35, 19:35, 20:36 end at Hodonín
    'wait_points': {('in', 'Šakvice'): BEFORE},
    'notes': [
        'Every 2 h from Brno hl. n. at L:36 and from Staré Město u Uherského Hradiště at L:01. R13 Brno – Olomouc (Olomoucko) runs the other hours.',
        'It reverses at Břeclav (7 min towards Staré Město, 9 min towards Brno): both entries are timed.',
        'Approximate: the real Brno 17:35 and 19:35 end at Hodonín; in the game they run on to Staré Město, and the Staré Město 13:01 and 19:01 slots have no real train (the real ones leave 15:01 and 17:01).',
        'Turns: 7 min at Staré Město, 1 h 12 min at Brno hl. n.',
        'Vehicles: ČD 660 InterPanter, five cars (660.1 + 662.1 + 064.1 + 662.2 + 661.1; vagonweb 2027).', LEAVE[120],
    ],
}

LINES = [
    {
        'id': 'l8', 'name': 'S8', 'area': A_8, 'svc': ['6008', None], 'inv_svcs': {'6008', None}, 'every': 60,
        'rep_out': '4520', 'rep_in': '4521', 'min_turn': 5,  # Znojmo: in :54, out :59
        'wait_points': {('out', HR): CROSS, ('in', HR): CROSS, ('in', MI): CROSS},
        'notes': [
            'Every hour from Břeclav at :41 and from Znojmo at :59. Approximate: the real trains leave Břeclav at :43 in even hours.',
            'Single track: the trains cross at Hrušovany nad Jevišovkou-Šanov (:25 – :29), timed both ways, and at Mikulov na Moravě, where the trains towards Břeclav wait 2 – 3 min (timed).',
            'Turns: 5 min at Znojmo (the real minutes), 25 min at Břeclav.',
            'Vehicles: ARRIVA 848, one unit (848A + 848M + 848B) in the Jihomoravský kraj paint; two on Fridays (vagonweb 2027).', LEAVE[60],
        ],
    },
    {
        'id': 'l9', 'name': 'S9', 'area': A_9, 'svc': ['6009', None], 'inv_svcs': {'6009', None}, 'every': 60,
        'rep_out': '4214', 'rep_in': '4215',
        'wait_points': {('out', SM): YOURS, ('in', SM): YOURS},
        'notes': [
            'Every hour from Přerov at :34 and from Břeclav at :35.',
            'Approximate: the Přerov 16:34 runs at 16:43 and only to Staré Město, the Břeclav 17:35 only to Hodonín (both real trains, shorter).',
            'Waits: 13 min at Hulín going out, 12 min coming back; 7 and 5 min at Staré Město u Uherského Hradiště.',
            'Turns: 10 min at Břeclav, 12 min at Přerov.',
            'Přerov is in Olomoucký kraj, Hulín to Huštěnovice in Zlínský kraj.',
            'Vehicles: ČD 640 RegioPanter, one unit of three cars (640 + 642 + 641; vagonweb 2027).', LEAVE[60],
        ],
    },
    {
        # an hour's round of one unit in reality too: Břeclav 12:33, 13:36, 14:35, Šakvice 13:03, 14:08, 15:03; in the odd hours it lets RJ pass at Podivín (owner's rule of 19 Dec 2026: real frequency)
        'id': 'l51', 'name': 'S51', 'area': A_5, 'svc': ['6051', None], 'inv_svcs': {'6051', None}, 'every': 120,
        'rep_out': '14618', 'rep_in': '14619', 'min_turn': 5,  # Šakvice: in :54, out :03
        'slots': {BR: ['13:36', '14:33'], 'Podivín': ['13:48', '14:43'], SA: ['14:08', '15:03']}, 'vehicles': 1,
        'slot_stay': {BR: 'terminus; the one train takes both departures', 'Podivín': 'L:48 after RJ has passed, arrives :45, 3 min; S:43, 1 min', SA: 'terminus; the one train takes both departures'},
        'wait_points': {('out', 'Podivín'): 'RJ passes'},
        'notes': [
            'A train every hour: from Břeclav at S:33 and L:36, from Šakvice at L:03 and S:08. Type them as Offset and Also at. In reality it runs so from about 12:30 to 15:00, later every 2 h.',
            'In the odd hours RJ to Praha passes it at Podivín, so it needs track 4 there and a time.',
            'One train runs them all. Turns: 9 min at Šakvice, 12 and 4 min at Břeclav. The table below is the S:33 train; the L:36 train comes in at Šakvice at :59 and at Břeclav at :29.',
            'Vehicles: JMK 550, one unit (550 + 551; vagonweb 2027).', LEAVE[120],
        ],
    },
    {
        'id': 'l52', 'name': 'S52', 'area': A_5, 'svc': ['6052', None], 'inv_svcs': {'6052', None}, 'every': 60,
        'rep_out': '14519', 'rep_in': '14520', 'min_turn': 5,  # Kobylí: in :25, out :33
        'wait_points': {},
        'notes': [
            'Every hour from Zaječí at :06 and from Kobylí na Moravě at :33.',
            'Turns: 8 min at Kobylí na Moravě, 13 min at Zaječí. One train, as in reality.',
            'Vehicles: ARRIVA 848, one unit (848A + 848M + 848B) in the Jihomoravský kraj paint (vagonweb 2027).', LEAVE[60],
        ],
    },
    {
        'id': 'l61', 'name': 'S61', 'area': A_61, 'svc': ['6061', None], 'inv_svcs': {'6061', None}, 'every': 120,
        'rep_out': '24139', 'rep_in': '24140', 'min_turn': 5,
        # the real departures over 2 h: each entry gets them as Offset and Also at (one train runs all of them)
        'slots': {BZ: ['13:39', '14:01', '14:35', '15:01'], MP: ['13:52', '14:14', '14:51', '15:14']},
        'vehicles': 1,
        'wait_points': {},
        'notes': [
            'Two trains an hour each way, as the real ones: from Bzenec at :01 and at :39 (odd hours) / :35 (even hours), from Moravský Písek at :14 and at :52 (odd) / :51 (even). Type them as Offset and Also at.',
            'One train runs them all: 6 min each way, 3 – 12 min at each end.',
            'Vehicles: ČD 810, one unit (vagonweb 2027).', LEAVE[120],
        ],
    },
    S91M,
    built_part(S91M, ('2715', 'Hodonín', VE), ('2716', VE, 'Hodonín'), VE, [
        'The part the save has now: Hodonín – Veselí nad Moravou (your Os343/1 has these stops; the S91 Velká Built part uses that line, this one is new).',
        'It waits 21 min at Veselí nad Moravou (in S:51, out L:12), the real stays there of the trains to and from Myjava.',
        'Vehicles: ARRIVA 848, one unit (848A + 848M + 848B) in the Jihomoravský kraj paint (vagonweb 2027).', LEAVE[120]]),
    S91V,
    built_part(S91V, ('2721', 'Hodonín', VE), ('2718', VE, 'Hodonín'), VE, [
        'The part the save has now: Hodonín – Veselí nad Moravou (Os343/1).',
        'It waits 21 min at Veselí nad Moravou (in L:51, out S:12), the real stays there of the trains to and from Velká nad Veličkou.',
        'Vehicles: ARRIVA 848, one unit (848A + 848M + 848B) in the Jihomoravský kraj paint (vagonweb 2027).', LEAVE[120]]),
    R13,
    {
        'id': 'lhoh', 'name': 'ÖBB Hohenau', 'area': A_HOH, 'svc': None, 'inv_svcs': {None}, 'every': 60,
        'rep_out': '22347', 'rep_in': '22336', 'turns': [10, 10],  # Břeclav: in :29; the :29 out is another train
        'real_cat': 'Os',
        'wait_points': {},
        'notes': [
            'ÖBB trains every hour from Břeclav at :29 and from Hohenau at :15. The real trains come from and go on to Wien and Wiener Neustadt; in the game the line ends at Hohenau.',
            'Turns: 1 h at Břeclav (in :29, out on the next :29: the real train leaving at the same minute is another one), 32 min at Hohenau.',
            'First start: put both trains in at Břeclav.',
            'Bernhardsthal, Rabensburg and Hohenau (Austria) are on the track to Wien and not in the game: build them.',
            'The real Břeclav 15:01 and 17:01 and Hohenau 14:45 and 16:45 have no slot.',
            'Vehicles: ÖBB double-deck Cityjet set: control car 86-33, four 26-33 cars, 1116 at the rear (vagonweb 2026).', LEAVE[60],
        ],
    },
]

# the save of 2 Dec 2026 (rail_lines.tsv, rail_line_entries.tsv). state: full / part / none. save_lines: the save lines the card stands
# for. keep: the owner's depot entries, kept, with the gap to the departure the save has
STATE = {
    'l8': {'state': 'none', 'build': True},     # no save line calls at Valtice, Mikulov, Hrušovany nad Jevišovkou, Znojmo
    'l9': {'state': 'full', 'save_lines': [1148],
           'extra': 'Os330/2 [S9] Břeclav – Hodonín is an empty placeholder (no timetable, no trains; the Hodonín short trains are listed): delete it.'},
    'l51': {'state': 'full',  # typed by entry number (tried with registers/JMK/2026-12-28/try_changes.py): save_check knows no track and no "Also at" that is new
            'extra': 'In the save as Os252/1 [S51] Břeclav - Šakvice (0 trains). To type: entry 1, Břeclav (towards Šakvice): every 120, offset 33 → every 120, offset 36, also at 93; '
                     'entry 3, Podivín (towards Šakvice): set every 120, offset 48, also at 103, track 2 → 4; entry 6, Šakvice (towards Břeclav): every 120, offset 3 → every 120, offset 3, also at 68; '
                     'Leave up to 30 min on every timed entry (now automatic); trains 0 → 1: one new 550.'},
    'l52': {'state': 'none', 'build': True},    # Zaječí only (S51, S3, R13 lines)
    'l61': {'state': 'full', 'save_lines': [1906]},
    'l91m': {'state': 'part', 'build': True},   # Hodonín – Veselí nad Moravou on Os343/1; Velká nad Veličkou, Myjava: no save line
    'l91v': {'state': 'part', 'build': True},
    'l91v-built': {'state': 'full', 'save_lines': [1909]},
    'l13s': {'state': 'full', 'save_lines': [708], 'keep': {'Brno - odstavné nádraží': (BH, 11)}},
    'lhoh': {'state': 'none', 'build': True},   # no Bernhardsthal, Rabensburg, Hohenau in the save
}
SAVE_EMPTY = {  # save lines with no trains and no timetable, and no card
    'Os330/2 [S9] Břeclav - Hodonín (1153)': 'no card (the Hodonín – Břeclav short trains are listed under Not modelled): leave it empty or delete it',
}

_build_line = base.build_line


def build_line(L, by_num, workday):
    """the shared builder's line, plus 'slots' (S61): every real departure of 2 h at a terminus as Offset and Also at of its entry, and the
    vehicles given by hand (one train runs all of them)"""
    x = _build_line(L, by_num, workday)
    if not L.get('slots'):
        return x
    for e in x['entries']:
        if e['stop'] in L['slots']:
            mins = [int(t.split(':')[0]) * 60 + int(t.split(':')[1]) for t in L['slots'][e['stop']]]
            offs = sorted({base.offset(m, L['every']) for m in mins})
            e['off'], e['also'] = offs[0], offs[1:]
            e['real'] = ', '.join(L['slots'][e['stop']]) + ', then every 2 h'
            e['stay'] = L.get('slot_stay', {}).get(e['stop'], 'terminus; the one train takes these four departures in turn')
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


# --- every workday train that stops in okres Břeclav or Hodonín -------------------------------------------------------------
OKRES = {BR, 'Ladná', 'Podivín', 'Rakvice', ZA, SA, 'Popice', 'Pouzdřany', 'Hustopeče u Brna', 'Velké Pavlovice', 'Velké Pavlovice zastávka',
         'Bořetice', KO, 'Valtice', 'Valtice město', 'Boří les', 'Sedlec u Mikulova', MI, 'Březí', 'Dobré Pole', 'Novosedly', 'Jevišovka',
         'Hrušky zastávka', 'Moravská Nová Ves',
         HO, 'Lužice', RO, 'Rohatec zastávka', 'Rohatec kolonie', SU, 'Petrov u Strážnice', ST, 'Vnorovy', 'Veselí nad Moravou-Zarazice', VE,
         'Veselí nad Moravou-Milokošť', BZ, 'Bzenec-Olšovec', 'Bzenec přívoz', MP, 'Moravský Písek zastávka', 'Vracov', 'Vlkoš', 'Kyjov',
         'Kyjov zastávka', 'Bohuslavice u Kyjova', VV, 'Javorník nad Veličkou zastávka', 'Louka u Ostrohu', 'Lipov',
         'Blatnice pod Svatým Antonínkem'}
BUILT = {  # built cards that move to this sheet as they are
    'LE Praha – Přerov – Břeclav – Bratislava (Trains long distance: le-bratislava)': '1242 1245 1246',
}
MOVED = {  # cards of other sheets that move to this sheet as they are, not built
    'Ex4 Kraków and Ex4 Warszawa (Trains long distance: ld-ex4-krakow, ld-ex4-warszawa)': '100 101 102 103 106 107 202 203 204 205 206 207',
}
ELSEWHERE = {
    'S3 Tišnov / Křižanov – Brno – Šakvice – Hustopeče u Brna / Břeclav (Brno-venkov)':
        '4600 4601 4603 4604 4605 4606 4607 4608 4609 4611 4612 4613 4614 4615 4616 4617 4618 4619 4620 4621 4622 4623 4624 4625 4626 4628 '
        '4631 4632 4633 4634 4635 4636 4637 4638 4639 4640 4641 4642 4643 4644 4645 4646 4647 4648 4649 4650 4651 4652 4653 4654 4655 4656 '
        '4658 4659 4660 4661 4663 4664 14630 14631',
    'S6 and S6 Sp Brno – Kyjov – Veselí nad Moravou – Uherské Hradiště / Staré Město (Vyškovsko, with its Not modelled list)':
        '1758 1760 1761 1762 1763 1764 1765 1766 1767 1768 1770 1771 1772 1773 1774 1775 1777 1778 4101 4102 4103 4106 4107 4108 4110 4112 '
        '4113 4114 4115 4116 4117 4118 4119 4120 4121 4122 4123 4124 4125 4131 4144 4153 4161 4163 4165 4167 4168 4169 4172 4173 4174 4175 '
        '4176 4177 4178 4179 4180',
    'Ex3 Budapest, Ex3 Wien (Trains long distance: ld-ex3-budapest, ld-ex3-wien; Brno-venkov, with their Not modelled list)':
        '50 51 52 53 54 55 56 250 251 252 253 254 255 256 257 258 259 270 271 272 273 274 275 276 277 278 279 280 281 282 283 476 576 577',
    'RJ Budapest, RJ Bratislava (Trains long distance: rj-budapest, rj-bratislava; Brno-venkov)':
        '1030 1031 1032 1033 1034 1035 1036 1037 1041 1043 1044 1045 1046 1047 1048 1052',
    'R13 Brno – Břeclav – Staré Město – Olomouc (Olomoucko: lr13 and its Not modelled list)':
        '800 801 802 803 804 805 806 807 808 809 810 811 812 813 814 815',
    'S96 Uherské Hradiště – Veselí nad Moravou (Uherskohradišťsko: z-s96 and its Not modelled list)':
        '12200 12201 12202 12203 12204 12205 12206 12207 12208 12209 12210 12211 12212 12213 12214 12215',
    'R18 Praha – Veselí nad Moravou, once a day each way (Uherskohradišťsko, Not modelled on the R18 cards)': '892 895',
    'EC Bad Schandau – Praha – Brno – Břeclav / Kúty, single trains (Ex3 key, Brno-venkov; Not modelled on the long-distance sheet)': '174 175 177',
    'EC Bad Schandau – Břeclav, night (Děčínsko · Ústecko by the plan; Not modelled on the long-distance sheet)': '456 457',
    'Břeclav – Chałupki, night (Karvinsko by the plan; Not modelled on the long-distance sheet)': '406 407',
}
NOT_HERE = {
    'S8: early and late trains (Znojmo – Hodonín, Břeclav – Hrušovany nad Jevišovkou, Hrušovany – Břeclav)': '4501 4526 4531',
    'S9: short trains Hodonín – Břeclav and back, early and late trains to and from Otrokovice, Hulín and Moravský Písek':
        '4223 4231 4244 4246 4247 4253 4254 4255 4256 4257 4258 4263 4264 4265 4266 4532',
    'S51: early and late trains to and from Vranovice': '14601 14624',
    'S61: Moravský Písek – Veselí nad Moravou and back, once a day': '24101 24162',
    'S91: short trains Hodonín – Veselí nad Moravou, Veselí – Hodonín / Myjava / Javorník, Velká – Strážnice, Strážnice – Veselí, and the early and late trains':
        '2700 2705 2707 2709 2710 2711 2726 2731 2740 2741 2742 2743 2744 2745 2770 2771',
    'R13: early and late trains Hodonín – Brno, Hodonín – Břeclav, Břeclav – Staré Město': '821 826 828 830',
    'Sp 834 / 835 Hodonín – Brno, once a day each way (service 6013)': '834 835',
    'Ex 477 Břeclav – Kúty, early, once a day': '477',
    'EC 131 / 130 Warszawa – Budapest via Hodonín and Břeclav, once a day (the save\'s Ex4/3; Not modelled on the long-distance sheet)': '130 131',
}


def okres_inventory(lines, okres=OKRES, name='Břeclav and Hodonín'):
    """[(train, where it is)] for every workday train that stops in the okresy; stops the build on an undecided one"""
    _, wd = base.load()
    have = {s['name'] for r in wd for s in r['stops']}
    assert okres <= have, ('OKRES names not in the data', sorted(okres - have))
    where = {}
    for x in lines:  # a full line before its built part
        for _, _, rs in x['real']:
            for r in rs:
                where.setdefault(r['num'], x['L']['name'])
    tag = {n: f'{k} (built)' for k, v in BUILT.items() for n in v.split()}
    tag.update({n: f'{k} (moves here)' for k, v in MOVED.items() for n in v.split()})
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
    print(f'Okresy {name}: {len(out)} workday trains')
    if twice:
        print('  on a card here and also named in BUILT / MOVED / ELSEWHERE / NOT_HERE:', ', '.join(twice))
    if stray:
        print('  named in BUILT / MOVED / ELSEWHERE / NOT_HERE but not a workday train there:', ', '.join(sorted(stray, key=int)))
    if gaps:
        sys.exit(f'Undecided trains in okresy {name}: ' + '; '.join(gaps))
    return out


def both(*pairs):
    return {p for a, b in pairs for p in ((a, b), (b, a))}


LISTED = both(
    # S8: early and late shorts
    (BR, HR), (ZN, HR), (ZN, HO),
    # S9: Hodonín shuttles, Otrokovice / Hulín / Moravský Písek shorts, and the R13, Ex4, LE, S6, S96 trains on parts of its track
    (BR, HO), (PR, SM), ('Otrokovice', SM), ('Otrokovice', PR), (SM, MP), (HO, PR), (BR, 'Otrokovice'), ('Uherské Hradiště', PR), (HU, HO),
    (MP, PR), (PR, 'Uherské Hradiště'), (BR, SM), (BR, PR),
    # S51: Vranovice trains, and the S3 / R13 trains Břeclav – Šakvice
    (BR, SA), (BR, ZA), (ZA, SA),
    # S61: the once-a-day Moravský Písek – Veselí
    (MP, BZ),
    # S91: short trains
    ('Hodonín', VE), (VE, MY), (VE, 'Javorník nad Veličkou zastávka'), (VV, ST), (ST, VE), (VV, 'Hodonín'), ('Javorník nad Veličkou zastávka', 'Hodonín'),
    ('Hodonín', 'Javorník nad Veličkou zastávka'), ('Hodonín', ST),
    # R13: early and late trains, R13 Olomouc
    (BH, HO), (BR, HO), (HO, SM), (BH, SM), (HO, SA),
    # S91 Velká: the morning trains Veselí – Myjava / Javorník on its Veselí – Velká stretch
    (VE, VV),
)
NOT_MODELLED = [
    '<b>S8:</b> Znojmo 21:06 – Břeclav – Hodonín (once a day, on to Hodonín), Břeclav 18:45 – Hrušovany nad Jevišovkou and the early Hrušovany – Břeclav.',
    '<b>S9:</b> the short trains Hodonín – Břeclav (8:07, 10:07, 12:07, 18:07, 20:07) and Břeclav – Hodonín (7:35, 9:35, 11:35, 17:35, 19:35): all their stops are on S9; the early and late trains to and from Otrokovice, Hulín, Moravský Písek and Uherské Hradiště.',
    '<b>S51:</b> the early and late trains between Břeclav and Vranovice.',
    '<b>S61:</b> Moravský Písek – Veselí nad Moravou and back, once a day.',
    '<b>S91:</b> the short trains Hodonín – Veselí nad Moravou and Veselí – Hodonín (morning), Veselí – Myjava / Javorník nad Veličkou (morning), Velká nad Veličkou – Strážnice and Strážnice – Veselí, and the early and late trains outside the 2-hour patterns.',
    '<b>R13:</b> the early trains Hodonín – Brno, Hodonín – Břeclav and Břeclav – Staré Město.',
    '<b>Sp Hodonín – Brno:</b> Hodonín 4:12 – Brno and Brno 22:36 – Hodonín, once a day each way.',
    '<b>Ex Břeclav – Kúty:</b> 4:53, once a day.',
    '<b>R13 Brno – Břeclav – Hodonín – Staré Město – Olomouc:</b> on Olomoucko; R13 Staré Město is on this page.',
    '<b>S6 Uherské Hradiště – Veselí nad Moravou</b> (S96 in your save): on Uherskohradišťsko.',
    '<b>R18 Praha – Olomouc – Staré Město – Veselí nad Moravou:</b> once a day each way (Veselí 7:00 to Praha-Vršovice, Praha-Vršovice 16:44 to Veselí, 20:58); on Uherskohradišťsko.',
]
SHARED = {
    A_8: ['S8 runs every hour Břeclav – Valtice – Mikulov – Hrušovany nad Jevišovkou – Znojmo; at Znojmo S81 and S82 start (Znojemsko).'],
    A_9: ['S9 every hour Přerov – Hulín – Otrokovice – Staré Město – Hodonín – Břeclav. Staré Město – Břeclav is shared with R13, Ex4 and LE.'],
    A_5: ['From Břeclav S51 every hour to Šakvice; at Zaječí S52 runs every hour to Kobylí na Moravě. Brno – Šakvice – Hustopeče and Břeclav – Šakvice – Brno are S3 (Brno-venkov).'],
    A_61: ['Bzenec is on the Brno – Veselí line (S6, S6 Sp, Vyškovsko), Moravský Písek on the Přerov – Břeclav line (S9).'],
    A_91: ['From Hodonín every hour at :17: S91 Myjava in even hours, S91 Velká in odd hours. Both reverse at Veselí nad Moravou.'],
    A_13: ['From Brno hl. n.: R13 Staré Město at L:36, R13 to Olomouc (Olomoucko) at S:36.'],
    A_HOH: ['The Austrian trains to Hohenau, on the track Ex3 Wien uses.'],
}

if __name__ == '__main__':
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:  # the table in jr27_notes/breclavsko-hodoninsko.md
        for r, t in inv:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t} |")
        sys.exit()
    save_notes(LINES)
    for k, v in STATE.items():
        if v.get('change_list'):
            print('CHANGE', k, v['change_list'])
    base.run(LINES, None, LISTED, along=True, shared=SHARED, not_modelled=NOT_MODELLED)

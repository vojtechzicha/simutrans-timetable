"""JR2027 part: the trains of okres Blansko for the Blanensko · Boskovicko sheet (Jihomoravský kraj, 18 Dec 2026), built like
jr27_svitavsko.py. Redesigned 19 Dec 2026 from the planned 2027 unit rounds on vagonweb (owner's decisions of 19 Dec 2026).

Cards: S2 (one hourly circuit Letovice → Holubice → Skalice nad Svitavou → Sokolnice-Telnice → Letovice, as the real JMK 530 units run;
it replaces S2 Holubice and S2 Sokolnice and their empty runs), S2 JMK 550 (the second unit that rides coupled with S2 Letovice 13:57 →
Holubice → Brno hl. n. and then runs the extra Brno 16:49 → Rájec-Jestřebí), S2 Rájec (Brno – Rájec-Jestřebí), Sp Letovice (Brno –
Letovice, the save's Sp260/1), S21 (Skalice nad Svitavou – Boskovice). No built card moves here.
Line names: CIS service 60NN = IDS JMK line S NN, as the save labels them. Inventory, the save's state, through runs and checks:
jr27_notes/blanensko.md.

JR2027, Mon–Fri 11–15 Jan 2027. okres_inventory() stops the build when a workday train that stops anywhere in okres Blansko is on no
card of this part and not in BUILT / ELSEWHERE / NOT_HERE.

In the owner's save (not on any sheet, so treated as built; change lists against the save of 28 Dec 2026): Os260/1 (S2 Holubice, no train
since some day after 2 Dec, times unchanged), Os260/2 (S2 Sokolnice, 4), Os260/3 (S2 Rájec, one 2 × JMK 550 and one JMK 530; a third departure since
then), Sp260/1 (Sp Letovice, 2). Os260/1 becomes the S2 circuit, Os260/2 goes (its 4 trains move to Os260/1, plus 4 JMK 530). Sp260/2 (Česká Třebová – Letovice) is Svitavsko's built card 260 Sp (Trains PID
l260sp) and stays as it is.

Coupling (fork-schedule.md "Coupling"): the JMK 550 runs once in the afternoon, S2 every hour. The engine makes every train of the line
that carries no "Couple with" (the primary) wait for a partner at the coupling stop; a once-a-day partner would hold the hourly S2 trains
every hour and hand them missed slots. So S2 carries "Couple with S2 JMK 550, wait up to 1 min" at Letovice and the 550 line is the
primary: the S2 trains of the other hours wait that 1 min and go alone, and the 550 (every 480) leads the pair. The 550 line lists S2's
stops and timing points from Letovice to Brno hl. n. (the joined train follows the primary's timetable) and parts at Brno hl. n. by going
to the sidings.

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
SID = 'Brno hlavní nádraží - odstavné stání'  # the save's sidings at Brno hl. n. (S2 Rájec and Sp Letovice stand there)
A_2, A_21, A_SP = 'S2 Letovice – Brno – Holubice', 'Skalice nad Svitavou – Boskovice', 'Sp Brno – Letovice'
L2, L550 = 'S2', 'S2 JMK 550'
LEAVE = {60: 'Leave up to: automatic.', 120: 'Leave up to: 30 min.', 240: 'Leave up to: 30 min.', 480: 'Leave up to: 30 min.'}
YOURS = 'timing point you have in the game'
BEFORE = 'stop before Brno hl. n.'

# S2 JMK 550: the made-up legs that close its round (no real train). After it parts from S2 at Brno hl. n. it goes to the sidings and
# back for the extra Os 14714 (as S2 Rájec does); after 14714 it stands at Rájec-Jestřebí (the real unit stays the night there) and runs
# empty to Letovice, where S2 couples with it again.
_load = base.load


def load():
    by_num, wd = _load()
    t, r = by_num['4736'], by_num['14714']
    names = [s_['name'] for s_ in t['stops']]
    assert BH in names and r['stops'][0]['name'] == BH and r['stops'][-1]['name'] == RA, 'S2 changed: redo S2 JMK 550'
    arr, dep = t['stops'][names.index(BH)]['arr'], r['stops'][0]['dep']  # 16:26 in with S2, 16:49 out as 14714

    def leg(num, a, b, d, ar):
        by_num[num] = {'num': num, 'svc': None, 'all5': True, 'depot': True,
                       'stops': [{'name': a, 'arr': None, 'dep': d, 'req': False}, {'name': b, 'arr': ar, 'dep': None, 'req': False}]}
    leg('S2X sidings', BH, SID, arr + 4, arr + 7)
    leg('S2X back', SID, BH, dep - 8, dep - 5)
    leg('S2X empty', RA, LE, 21 * 60 + 20, 21 * 60 + 45)
    return by_num, wd


base.load = load
# this process only: S2 JMK 550 arrives at Brno hl. n. and goes on to the sidings untimed, as S2 Rájec and Sp Letovice do in the save
base.UNTIMED_BEFORE_DEPOT = base.UNTIMED_BEFORE_DEPOT | {BH}

LINES = [
    {
        'id': 'l2h', 'name': L2, 'area': A_2, 'svc': '6002', 'inv_svcs': {'6002'}, 'every': 60, 'real_cat': 'Os', 'circuit': True,
        'B': f'{HO} / {SK} / {SO}',
        'legs': ['4731', '4736', '4737', '4742'], 'terminal': [LE, HO, SK, SO],
        'couple': {('4731', LE): (L550, 1)},
        'tracks': {(LE, f'towards {HO}'): 'track 2', (HO, f'towards {SK}'): 'track 1', (SK, f'towards {SO}'): 'track 3',
                   (SO, f'towards {LE}'): 'track 1'},
        'wait_points': {('4736', BH): YOURS, ('4742', BH): YOURS},
        'notes': [
            'One line round all four ends, every hour, as the real units run (vagonweb 2027): Letovice :57 → Brno hl. n. → Holubice :40, out :54 → Brno → Skalice nad Svitavou :19, out :40 → Brno → Sokolnice-Telnice :54, out :40 → Brno → Letovice :02, out :57. No empty runs.',
            'Letovice, Holubice, Skalice nad Svitavou and Sokolnice-Telnice are stop type Terminal; that also holds the long stands (55 and 46 min).',
            'Turns: 14 min at Holubice, 21 min at Skalice nad Svitavou, 46 min at Sokolnice-Telnice, 55 min at Letovice.',
            'Letovice: type "Couple with S2 JMK 550, wait up to 1 min". Once a day (13:57) the JMK 550 standing there joins this train, in front, to Holubice and back to Brno hl. n., where it leaves. In the other hours the train waits that 1 min and goes alone; it makes it up in the 5 min at Skalice.',
            'Approximate: the trains from Skalice leave at :35 in even hours and wait 9 min at Blansko; from Blansko on they run the :40 minutes. Towards Letovice the real trains leave Brno hl. n. at :59 or :00.',
            'No real train in these slots: Sokolnice-Telnice 13:40 (the real 13:59 starts at Brno hl. n.); Skalice 18:40 and 19:40 to Sokolnice (the real 18:33 and 19:40 end at Brno hl. n.); Holubice 12:54 (the real 11:59 and 12:59 start at Křenovice horní nádraží). The 19:57 from Letovice really runs on to Vyškov na Moravě.',
            'Tracks: at Letovice the train stands :02 – :57 on track 2, which no other line uses (3 and 4 have R19 at :22 and :36, 5 Sp Letovice, 6 the S22 trains); at Skalice nad Svitavou :19 – :40 on track 3 (6 tiles; the four-car set needs 4), because R19 and Sp Letovice stop on tracks 1 and 2 in those minutes; at Sokolnice-Telnice and Holubice on track 1.',
            'Vehicles: JMK 530, four-car set (530 + 533 + 532 + 531), as in your save.', LEAVE[60],
        ],
    },
    {
        'id': 'l2x', 'name': L550, 'area': A_2, 'svc': '6002', 'inv_svcs': {'none: S2 has the inventory of service 6002'}, 'every': 480,
        'real_cat': 'Os', 'circuit': True, 'couple_with': L2, 'B': f'{HO} / {RA}',
        'legs': ['4731', {'cut': ('4736', HO, BH)}, 'S2X sidings', 'S2X back', '14714', 'S2X empty'], 'turns': [10, 2, 2, 2, 10, 5],
        'terminal': [HO], 'tracks': {(HO, f'towards {BH}'): 'track 1 with S2'},
        'real_only': ['4731', '4736', '14714'],
        'stay_labels': {(LE, f'towards {HO}'): 'track 2 with S2, stop type only load, arrives :45 (empty from Rájec-Jestřebí); S2 couples here and the pair leaves together, this unit in front, 12 min',
                        (SID, f'towards {BH}'): 'your sidings, track 2, stop type all off, arrives :33, 8 min',
                        (RA, f'towards {LE}'): 'track 5, stop type all off, arrives :27; stands, then runs empty to Letovice (made up), 233 min'},
        'wait_points': {},
        'notes': [
            'The second unit of the S2 train Letovice 13:57 (vagonweb 2027): a JMK 550 rides with it to Holubice and back as far as Brno hl. n. (16:26), where it leaves; then it runs the extra Os 14714 Brno hl. n. 16:49 → Rájec-Jestřebí 17:27.',
            'S2 carries the coupling ("Couple with S2 JMK 550" at Letovice); this line has none. Its stops from Letovice to Brno hl. n. are the S2 stops and its timed entries there have the S2 minutes, so the pair keeps them, stays together through the turn at Holubice and parts at Brno hl. n.',
            'Made up so the line closes (no real train): Brno hl. n. (stop type all off) to your sidings and back for 14714, as S2 Rájec does; the stand at Rájec-Jestřebí 17:27 – 21:20 and the empty run to Letovice (21:45). The real unit stays the night at Rájec-Jestřebí.',
            'Rájec-Jestřebí: it stands on track 5 (10 tiles; track 1 is S2 Rájec\'s, 2 and 3 are the main line, where S2 stops and R19 and Sp Letovice pass). Brno sidings: track 2 (Sp Letovice stands on track 1 then). At Letovice it comes onto the S2 track (2) behind the S2 train standing there.',
            'Every 480, so it also runs at 5:57 and 21:57 from Letovice and 0:49 and 8:49 from Brno, which have no real 550. In the afternoon it is the real one.',
            'With an S2 set the pair is six cars, about 5 tiles: Letovice track 2, Holubice track 1 and Brno hl. n. hold it.',
            'Vehicles: JMK 550, one two-car unit (550 + 551): half of the 550 + 551 + 550 + 551 set that S2 Rájec gives up.', LEAVE[480],
        ],
    },
    {
        'id': 'l2r', 'name': 'S2 Rájec', 'area': A_2, 'svc': '6002', 'inv_svcs': {'none: S2 has the inventory of service 6002'},
        'every': 120, 'real_cat': 'Os',
        'rep_out': '14712', 'rep_in': '14717', 'real_exclude': ['14714'],
        'slots': {BH: ['14:13', '15:17'], RA: ['15:11', '16:11'], 'Brno-Židenice': ['15:42', '16:42']}, 'vehicles': 2,
        'wait_points': {('in', 'Brno-Židenice'): BEFORE},
        'notes': [
            'Two trains every 2 h each way, as the real afternoon ones: from Brno hl. n. at S:13 and L:17, from Rájec-Jestřebí at L:11 and S:11. Type them as Offset and Also at; 2 trains, as the two real units shuttle all afternoon (vagonweb 2027).',
            'Brno-Židenice is timed towards Brno at :42 (the real 16:11 from Rájec leaves it at 16:40).',
            'Approximate: the slots Brno 13:17 and Rájec 13:11, 14:11 have no real train (the real afternoon trains run Brno 14:13 – 18:13, Rájec 15:11 – 18:11).',
            'The extra Brno 16:49 is on S2 JMK 550. The extra pair Brno 14:49 → Rájec 15:27, Rájec 15:36 → Brno 16:10 (another JMK 550, once a day, from and to S3 trains) has no slot. In the morning the trains run on to or come from Skalice nad Svitavou and Sokolnice-Telnice (listed).',
            'Turns: 22 min at Rájec-Jestřebí, 27 – 31 min at Brno hl. n.',
            'Vehicles: JMK 530, one four-car set each (530 + 533 + 532 + 531; vagonweb 2027).', LEAVE[120],
        ],
    },
    {
        'id': 'l2sp', 'name': 'Sp Letovice', 'area': A_SP, 'svc': '6002', 'inv_svcs': {'none: S2 has the inventory'},
        'every': 120, 'cat': 'Sp', 'real_cat': 'Sp',
        'rep_out': '2054', 'rep_in': '2059',
        'wait_points': {('in', 'Brno-Židenice'): BEFORE},
        'notes': [
            'Sp every 2 h from Brno hl. n. at L:49 and from Letovice at L:31 (Bílovice, Adamov, Blansko, Blansko město, Skalice nad Svitavou).',
            'At Letovice the Sp to Česká Třebová (Svitavsko, 260 Sp) leaves 2 min after it arrives, and the Sp from Česká Třebová arrives 2 min before it leaves: a change across the platform, not one train (a JMK 530 unit here, a ČD 362 with coaches on 260 Sp).',
            'The real units swap with S2 at Letovice (Sp 13:49 from Brno goes back as the S2 14:57; the S2 from Brno 13:59 goes back as the Sp 15:31). The line keeps its own two trains and 1 h at Letovice.',
            'Approximate: the slots Letovice 13:31 and 19:31 and Brno 19:49 have no real train.',
            'Towards Brno it waits 5 min at Adamov (:58 – :03).',
            'Turns: 1 h at Letovice, 1 h 31 min at Brno hl. n. (the save sends the trains to the sidings at Brno: keep that).',
            'Vehicles: JMK 530, four-car set (530 + 533 + 532 + 531), as in your save.', LEAVE[120],
        ],
    },
    {
        'id': 'l21', 'name': 'S21', 'area': A_21, 'svc': '6021', 'inv_svcs': {'6021'}, 'every': 60,
        'rep_out': '14766', 'rep_in': '14767', 'min_turn': 5,
        'tracks': {(SK, f'towards {BO}'): 'a free track (see below)'},
        'wait_points': {},
        'notes': [
            'Every hour from Skalice nad Svitavou at :27 and from Boskovice at :01. Approximate: the real trains leave Skalice at :25 in even hours.',
            'Turns: 27 min at Boskovice, 19 min at Skalice nad Svitavou. One train, as in reality.',
            'Skalice nad Svitavou: it stands :08 – :27 on a free track: 4 or 5, or one of the second group (tracks 1 – 3 on the north side), whichever the Boskovice branch joins. Not 1 or 2 (the main line) or 3 (S2 stands :19 – :40). The one-car ČD 842 fits any of them.',
            'Vehicles: ČD 842 (vagonweb 2027).', LEAVE[60],
        ],
    },
]

S2_LEAD = ('Os260/1 still has its old times but no train: its three were taken off after 2 December, so no S2 runs to Holubice now. Os260/2 runs with four. The card is one line for both. '
           'Build it on Os260/1, which is free to change, while Os260/2 runs on. ')
S2_MOVES = (  # by the game's entry numbers of Os260/1, save of 28 Dec 2026; tried with registers/JMK/2026-12-28/try_changes_s2.py
    'entry 20, Letovice (towards Holubice): track 3 → 2, stop type Only load → Terminal, set Couple with S2 JMK 550, wait up to 1 min (offset 57 stays; make the line S2 JMK 550 first); '
    'after entry 19 (Skalice nad Svitavou) add: Doubravice nad Svitavou – Rájec-Jestřebí – Dolní Lhota – Blansko město – Blansko – Adamov zastávka – Adamov – Babice nad Svitavou – Bílovice nad Svitavou – '
    'Brno-Židenice – Brno hl. n. (every 60, offset 35) – waypoint 4561,3369 – Brno-Chrlice – Sokolnice-Telnice (track 1, Terminal, every 60, offset 40) – Brno-Chrlice – Brno hl. n. (every 60, offset 59) – '
    'Brno-Židenice – Bílovice nad Svitavou – Babice nad Svitavou – Adamov – Adamov zastávka – Blansko – Blansko město – Dolní Lhota – Rájec-Jestřebí – Doubravice nad Svitavou – '
    'Skalice nad Svitavou (track 2, every 60, offset 51) – Svitávka – Zboněk – Letovice zastávka; '
    'entry 19, Skalice nad Svitavou (towards Sokolnice-Telnice): track 2 → 3, stop type All off → Terminal, set every 60, offset 40; '
    'entry 8, Brno hl. n. (towards Skalice nad Svitavou): offset 30 → 29; entry 1, Holubice (towards Skalice nad Svitavou): offset 53 → 54; '
    'trains 0 → 8: the four of Os260/2, which is then empty and can go, and four JMK 530 sets (530 + 533 + 532 + 531), new or the three you took off. '
    'The stops that come in have the tracks of Os260/2; Babice nad Svitavou, which it lacks, has track 1 towards Brno and 2 towards Letovice. Everything else of Os260/1 stays, your Leave up to too.')
RAJEC_LEAD = ('It differs from the card: you have three departures every 2 h each way, Brno hl. n. L:19, S:20 and S:40, Rájec-Jestřebí L:08, L:53 and S:53. L:19 and L:08 came in after 2 December. The card has two each way. '
              'A round takes about 1 h 30 min, so your two trains cannot make all three. If you want three, keep your times; the line then needs a third train. For the two of the card, ')
RAJEC_MOVES = (
    'entry 15, Brno-Židenice (towards Brno hl. n.): set every 120, offset 42, also at 102; '
    'entry 9, Rájec-Jestřebí (towards Brno hl. n.): offset 53 → 11, also at 8, 113 → 71; '
    'entry 2, Brno hl. n. (towards Rájec-Jestřebí): offset 80 → 17, also at 19, 100 → 73; '
    'entry 1, your sidings (8 min before Brno hl. n.): offset 72 → 9, also at 12, 92 → 65.')
L550_NEW = (
    'New line (not in the save). Its stops in order: Letovice (track 2 with S2, only load) and the S2 stops to Holubice (track 1, Terminal) and back to '
    'Brno hl. n. (all off); towards Holubice the waypoint 4561,3369 comes right after Brno hl. n. and before Brno-Chrlice, as on S2. Then '
    'Brno hlavní nádraží - odstavné stání (track 2, all off), Brno hl. n., Brno-Židenice, Bílovice nad Svitavou, Adamov, Adamov zastávka, Blansko, '
    'Blansko město, Rájec-Jestřebí (track 5, all off), and again. No "Couple with" on this line. 1 train: one 550 + 551 unit from Os260/3 (S2 Rájec).')

# the save of 2 Dec 2026 (rail_lines.tsv, rail_line_entries.tsv). state: full / part / none. save_lines: the save lines the card stands
# for. keep: the owner's depot entries, kept, with the gap to the departure the save has. manual: the change list written by hand,
# lead: what the save has in its place, said before it; both against the save of 28 Dec 2026
# (save_check compares only timed values, station sets and train counts: not stop types, stop order or couplings)
STATE = {
    'l2h': {'state': 'full', 'save_lines': [1559, 673], 'lead': S2_LEAD, 'how': ' on Os260/1 (in this order, from the last entry to the first, so that the numbers stay right)', 'manual': S2_MOVES},
    'l2x': {'state': 'none', 'manual': L550_NEW},
    'l2r': {'state': 'full', 'save_lines': [1523], 'lead': RAJEC_LEAD, 'manual': RAJEC_MOVES,
            'extra': 'Vehicles: the 550 + 551 + 550 + 551 set out, split into its two units (one for S2 JMK 550, one for S3 JMK 550 on Brno-venkov); one more 530 + 533 + 532 + 531 set in.'},
    'l2sp': {'state': 'full', 'save_lines': [1560], 'keep': {SID: (BH, 9)}},
    'l21': {'state': 'none', 'build': True,   # no save line calls at Boskovice
            'extra': 'In the save: Os262/2 [S21] Skalice n/S – Boskovice is an empty placeholder (no stops, no trains): use it for this line. '
                     'Os262/1 [S21] Skalice n/S – Velké Opatovice is empty too, and no workday train runs to Velké Opatovice: delete it.'},
}

_build_line = base.build_line


def build_line(L, by_num, workday):
    """the shared builder's line, plus 'slots' (S2 Rájec: every real departure of 2 h at a terminus as Offset and Also at of its entry,
    and the vehicles given by hand), 'real_only' (S2 JMK 550: only these real trains), 'real_exclude' (S2 Rájec: trains on another card)
    'stay_labels' (an entry's own words) and 'tracks' (the track the train stands on, before the entry's words)"""
    x = _build_line(L, by_num, workday)
    if L.get('real_only'):
        x['real'] = [(by_num[n]['stops'][0]['name'], by_num[n]['stops'][-1]['name'], [by_num[n]]) for n in L['real_only']]
    if L.get('real_exclude'):
        x['real'] = [(o, d, [r for r in rs if r['num'] not in L['real_exclude']]) for o, d, rs in x['real']]
    for e in x['entries']:
        lab = L.get('stay_labels', {}).get((e['stop'], e['dir']))
        if lab:
            e['stay'] = lab
        tr = L.get('tracks', {}).get((e['stop'], e['dir']))
        if tr:
            e['stay'] = f"{tr}, {e['stay']}"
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
    against the save, stop by stop, and the trains; the owner's sidings entries at their new offset), or the hand-written one ('manual'),
    placeholders to delete, and the stations no save line calls at yet. Inserted in the card's notes."""
    by, wd = base.load()
    for L in defs:
        st = STATE.get(L['id'], {})
        x = base.build_line(L, by, wd)
        txt = ''
        if st.get('manual'):
            names = ' and '.join(f"{BT.SAVE_LINES[str(l)]['name']} ({BT.SAVE_LINES[str(l)]['convoy_count']} trains)" for l in st.get('save_lines', []))
            lead = st.get('lead', '')
            txt = (f'In the save as {names}. ' if names else '') + lead + ('to type' if lead.endswith(', ') else 'To type') + st.get('how', '') + ': ' + st['manual']
        elif st.get('save_lines'):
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
    '<b>S2:</b> the trains outside the afternoon patterns: the morning and evening trains to and from Vyškov na Moravě, Křenovice horní nádraží, Brno-Chrlice, Modřice and Brno hl. n. (Letovice and Skalice nad Svitavou – Brno, Rájec-Jestřebí – Brno-Chrlice / Sokolnice-Telnice, Holubice / Křenovice – Rájec-Jestřebí), Brno 13:59 – Letovice, and the extra pair Brno 14:49 – Rájec-Jestřebí, Rájec-Jestřebí 15:36 – Brno (a JMK 550, once a day).',
    '<b>Long distance at Blansko and Letovice:</b> single early and late trains (Ex3, RegioJet), on the long-distance sheet\'s own Not modelled list.',
]
SHARED = {
    A_21: ['Skalice nad Svitavou is on the S2 line: S21 comes in at :08 and leaves at :27.'],
    A_SP: ['The Sp Brno – Letovice every 2 h; at Letovice the 260 Sp and 260 Os to Česká Třebová (Svitavsko) and S2 meet it.'],
}
SHARED[A_2] = ['Through Brno hl. n. every hour, one line round all four ends: from Letovice :57 (Brno :06) to Holubice, from Holubice :54 (Brno :29) to Skalice nad Svitavou, '
               'from Skalice :40 (Brno :35) to Sokolnice-Telnice, from Sokolnice-Telnice :40 (Brno :59) to Letovice. Once a day a JMK 550 rides coupled Letovice – Holubice – Brno (S2 JMK 550). '
               'S2 Rájec adds two trains every 2 h Brno – Rájec-Jestřebí.']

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

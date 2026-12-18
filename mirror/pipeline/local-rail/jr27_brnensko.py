"""JR2027 part: the trains of okres Brno-venkov (and of the Brno city stations, which have no train sheet) for the Brno-venkov sheet
(Jihomoravský kraj, 18 Dec 2026), built like jr27_svitavsko.py.

New cards: S3 Křižanov, S3 Hustopeče, S3 Židlochovice (Křižanov / Tišnov – Brno – Hustopeče u Brna / Židlochovice), S4, S4 Omice and
S4 Sp (Brno – Zastávka u Brna), S41 (Brno – Moravský Krumlov – Bohutice), S41 Ivančice (coupled with S41 Brno – Moravské Bránice, then
Ivančice), S41 Hrušovany (Brno – Hrušovany nad Jevišovkou-Šanov, the Sp), S31 Žďár and S31 Nedvědice (Tišnov – Nedvědice – Žďár nad Sázavou / Nedvědice).
Moving here as they are, not built: Ex3 Budapest, Ex3 Wien, RJ Budapest, RJ Bratislava (Trains long distance). The plan also puts LE
(le-bratislava) here; it never stops in okres Brno-venkov or Brno: it goes to Břeclavsko · Hodonínsko (plan correction).
Line names: CIS service 60NN = IDS JMK line S NN, as the save labels them. Inventory, the save's state, through runs and checks:
jr27_notes/brnensko.md.

JR2027, Mon–Fri 11–15 Jan 2027. okres_inventory() stops the build when a workday train that stops anywhere in okres Brno-venkov or at a
Brno city station is on no card of this part and not in BUILT / MOVED / ELSEWHERE / NOT_HERE.

In the owner's save (not on any sheet, so treated as built): the four S3 lines Os251/1 – 4 have timetables but no trains; change lists
against the save of 2 Dec 2026. S4, S41 and S31 have only placeholders (a few stops, no timetable): state part, no Built part (see notes).
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402
import build_trains as BT  # noqa: E402  (read only: the save export and its check, save_check)

# the save spells two S3 stations its own way: mend them in memory so the check compares them
for _rows in BT.SAVE_ENT.values():
    for _r in _rows:
        _r['stop'] = _r['stop'].replace('Židlichovice', 'Židlochovice').replace('Vlkov u Tišnova', 'Vlkov-Osová')

# JR2027 abbreviations (before the first load())
base.FULL.update({'Skalice n. Svit.': 'Skalice nad Svitavou', 'Brno-Kr. Pole': 'Brno-Královo Pole', 'Křenovice hor.n.': 'Křenovice horní nádraží',
                  'Křenovice dol.n.': 'Křenovice dolní nádraží', 'N. Město na M.': 'Nové Město na Moravě', 'Žďár n.S.': 'Žďár nad Sázavou',
                  'Březová n. Svit.': 'Březová nad Svitavou', 'Unterretzbach z': 'Unterretzbach', 'Brestovec z': 'Brestovec',
                  'Vrbovce zastávka z': 'Vrbovce zastávka', 'St. Město u U.H.': 'Staré Město u Uherského Hradiště'})
base.CATS.update({'50': 'EC', '63': 'IC', '69': 'Ex', '94': 'SC', '209': 'rj', '9003': 'LE', '9004': 'RJ', '70': 'EN'})

BH, HH, TI, KR, HU, ZI, HRB = 'Brno hl. n.', 'Brno-Horní Heršpice', 'Tišnov', 'Křižanov', 'Hustopeče u Brna', 'Židlochovice', 'Hrušovany u Brna'
ZA, MB, MK, BOH, HRJ, IV = 'Zastávka u Brna', 'Moravské Bránice', 'Moravský Krumlov', 'Bohutice', 'Hrušovany nad Jevišovkou-Šanov', 'Ivančice'
NE, ZR = 'Nedvědice', 'Žďár nad Sázavou'
A_3, A_4, A_41, A_31 = ('S3 Tišnov – Brno – Hustopeče / Židlochovice', 'S4 Brno – Zastávka u Brna', 'S41 Brno – Moravské Bránice – Moravský Krumlov',
                        'S31 Tišnov – Nedvědice – Žďár nad Sázavou')
LEAVE = {30: 'Leave up to: automatic.', 60: 'Leave up to: automatic.', 120: 'Leave up to: 30 min.', 240: 'Leave up to: 30 min.'}
BEFORE = 'stop before Brno hl. n.'
YOURS = 'timing point you have in the game'
CROSS = 'crossing'
OVERTAKE = 'waits to be overtaken by Ex3'

LINES = [
    {
        'id': 'l3k', 'name': 'S3 Křižanov', 'area': A_3, 'svc': '6003', 'inv_svcs': {'6003'}, 'every': 60,
        'rep_out': '4617', 'rep_in': '4620', 'turns': [9, 2],  # Hustopeče: in :55, out :04; Křižanov: in :58, out :00 (real)
        'wait_points': {('out', TI): YOURS, ('in', TI): YOURS, ('out', BH): YOURS, ('in', BH): YOURS, ('out', HRB): OVERTAKE, ('in', HRB): OVERTAKE},
        'notes': [
            'Every hour from Křižanov at :00 and from Hustopeče u Brna at :04, through Tišnov and Brno hl. n.',
            'Turns: 2 min at Křižanov (in :58, out :00, the real minutes), 9 min at Hustopeče u Brna.',
            'At Hrušovany u Brna (double track) it waits 4 min while the Ex3 trains (EC 281, rj 255) overtake: timed both ways.',
            'Approximate: the Křižanov 13:00 slot has no real train (the real ones leave 12:00, then hourly 14:00 – 18:00).',
            'Křižanov – Dolní Loučky is in okres Žďár nad Sázavou (Kraj Vysočina).',
            'Vehicles: type not known yet.', LEAVE[60],
        ],
    },
    {
        'id': 'l3h', 'name': 'S3 Hustopeče', 'area': A_3, 'svc': '6003', 'inv_svcs': {'none: S3 Křižanov has the inventory of service 6003'}, 'every': 60,
        'rep_out': '4651', 'rep_in': '4652', 'turns': [10, 4],  # Tišnov: in :59; the :59 out is another unit (real turn at least 4 min)
        'wait_points': {('out', BH): YOURS},
        'notes': [
            'Every hour from Tišnov at :59 and from Hustopeče u Brna at :38, between the S3 Křižanov trains.',
            'Turns: 1 h at Tišnov (in :59, out on the next :59: the train that leaves at the same minute is another unit), 21 min at Hustopeče u Brna. The real trains reach Hustopeče at :17 or :21.',
            'Popice and Pouzdřany are served towards Tišnov only.',
            'Tišnov has 4 tracks in the save; at :28 – :30 five trains stand there (S3 Hustopeče and S3 Židlochovice at their stands, S3 Křižanov both ways, S31): build a fifth track at Tišnov.',
            'Vehicles: type not known yet.', LEAVE[60],
        ],
    },
    {
        'id': 'l3z', 'name': 'S3 Židlochovice', 'area': A_3, 'svc': '6003', 'inv_svcs': {'none: S3 Křižanov has the inventory of service 6003'}, 'every': 30,
        'rep_out': '4943', 'rep_in': '4944', 'turns': [10, 6],  # Tišnov: in :14 / :44; the train out at the same minute is another unit (real turn 6 min)
        'wait_points': {('out', BH): YOURS, ('in', BH): YOURS},
        'notes': [
            'Every 30 min from Tišnov at :14 and :44 and from Židlochovice at :06 and :36 (the real afternoon peak, 14:14 – 17:44; hourly at other times).',
            'Approximate: towards Tišnov the real trains leave Brno hl. n. at :35 and :08 (the :06 from Židlochovice waits 8 min at Brno); the game runs :35 and :05.',
            'Approximate: towards Židlochovice the game leaves Brno hl. n. at :25 and :55; the real trains leave at :55 and :27 – :28.',
            'Turns: 30 min at Tišnov (in :14, out on the next :44: the train that leaves at the same minute is another unit), 16 min at Židlochovice.',
            'Tišnov has 4 tracks in the save; at :28 – :30 five trains stand there (S3 Hustopeče and S3 Židlochovice at their stands, S3 Křižanov both ways, S31): build a fifth track at Tišnov.',
            'Vehicles: type not known yet.', LEAVE[30],
        ],
    },
    {
        'id': 'l4', 'name': 'S4', 'area': A_4, 'svc': '6004', 'inv_svcs': {'6004'}, 'every': 60, 'real_cat': 'Os',
        'rep_out': '4820', 'rep_in': '4821', 'real_nostop': 'Omice',
        'wait_points': {('in', HH): BEFORE},
        'notes': [
            'Every hour from Brno hl. n. at :15 and from Zastávka u Brna at :14. Towards Brno it waits 7 min at Brno-Horní Heršpice.',
            'Turns: 32 min at Zastávka u Brna, 33 min at Brno hl. n.',
            'To check: this train reaches Zastávka at :42 and S4 Sp leaves at :45; S4 Sp comes in at :11 and this one leaves at :14 (Os 4818 → Sp 3291, Sp 3286 → Os 4819). They stay apart unless vagonweb shows the same units.',
            'Vehicles: type not known yet.', LEAVE[60],
        ],
    },
    {
        'id': 'l4o', 'name': 'S4 Omice', 'area': A_4, 'svc': '6004', 'inv_svcs': {'none: S4 has the inventory of service 6004'}, 'every': 60, 'real_cat': 'Os',
        'rep_out': '4850', 'rep_in': '4853', 'turns': [10, 9], 'real_stop': 'Omice',  # Brno: in :24, out :33 (real)
        'wait_points': {('in', HH): BEFORE},
        'notes': [
            'Every hour from Brno hl. n. at :33 and from Zastávka u Brna at :52, all stops (also Brno-Starý Lískovec and Omice).',
            'Turns: 49 min at Zastávka u Brna, 9 min at Brno hl. n.',
            'Vehicles: type not known yet.', LEAVE[60],
        ],
    },
    {
        'id': 'l4s', 'name': 'S4 Sp', 'area': A_4, 'svc': '6004', 'inv_svcs': {'none: S4 has the inventory of service 6004'}, 'every': 60, 'real_cat': 'Sp', 'cat': 'Sp',
        'rep_out': '3290', 'rep_in': '3293',
        'wait_points': {('in', HH): BEFORE},
        'notes': [
            'Sp every hour from Brno hl. n. at :48 and from Zastávka u Brna at :45 (Brno-Horní Heršpice, Ostopovice, Tetčice, Rosice u Brna).',
            'Turns: 34 min at Zastávka u Brna, 39 min at Brno hl. n.',
            'To check: S4 (Brno :15) reaches Zastávka at :42 and this Sp leaves at :45; this Sp comes in at :11 and S4 leaves at :14 (Os 4818 → Sp 3291, Sp 3286 → Os 4819). If vagonweb shows the same units, S4 and S4 Sp are one line out as one, back as the other: 2 trains instead of 4. Until then they stay apart.',
            'Vehicles: type not known yet.', LEAVE[60],
        ],
    },
    {
        'id': 'l41', 'name': 'S41', 'area': A_41, 'svc': '6041', 'inv_svcs': {'6041'}, 'every': 60, 'real_cat': 'Os',
        'rep_out': '4442', 'rep_in': '4443', 'min_turn': 5,  # Bohutice: in :50, out :59 (15:59, 17:59) or :07 (odd hours)
        'entry_every': {(BOH, f'towards {BH}'): (120, 7, [59], '13:07, 15:07, 15:59, 17:07, 17:59, 19:07'),
                        ('Střelice', f'towards {BOH}'): (60, 13, [], ':13 every hour (real :12)')},
        'wait_points': {('out', MB): 'S41 Ivančice parts here', ('in', MB): 'S41 Ivančice joins here', ('in', HH): BEFORE,
                        ('out', 'Střelice'): 'crossing with S41 Hrušovany (every 2 h), 1 min later than real'},
        'notes': [
            'Every hour from Brno hl. n. at :55, through Moravské Bránice and Moravský Krumlov to Bohutice; back from Bohutice at :07 in odd hours and at 15:59 and 17:59.',
            'Bohutice towards Brno: type every 120, offset 7, also at 59 (13:07, 13:59, 15:07, 15:59, 17:07, 17:59 …; 13:59 has no real train). The :59 trains wait 9 min at Moravský Krumlov to cross S41 Hrušovany (16:10, 18:10); from Moravský Krumlov all leave at :17 (every 60).',
            'Brno hl. n. – Moravské Bránice coupled with S41 Ivančice (S41 leads): they part at Moravské Bránice (in :25, S41 on at :29, S41 Ivančice at :31) and join there towards Brno (S41 Ivančice in :26, S41 in :28, both out :31). The coupling is set on S41 Ivančice.',
            'Single track Střelice – Moravské Bránice: going out it leaves Střelice at :13 (real :12), so that S41 Hrušovany towards Brno (passing Střelice at :12, in odd hours) is through first; the real morning trains cross there the same way.',
            'Turns: 9 or 17 min at Bohutice, 50 min at Brno hl. n.',
            'Vehicles: type not known yet.', LEAVE[60],
        ],
    },
    {
        'id': 'l41i', 'name': 'S41 Ivančice', 'area': A_41, 'svc': '6041', 'inv_svcs': {'none: S41 has the inventory of service 6041'}, 'every': 60,
        'B': IV, 'circuit': True, 'couple_with': 'S41',
        'legs': [{'cut': ('4442', BH, MB)}, '14436', '14437', '14438', '14439', {'cut': ('4443', MB, BH)}], 'turns': [4, 5, 5, 5, 4, 10],
        'couple': {(f'4442 {BH} – {MB}', BH): ('S41', 10), (f'4443 {MB} – {BH}', MB): ('S41', 5)},
        'mb_labels': {(31, 'towards Ivančice'): 'parts from S41 here (in coupled :25)', (1, 'towards Ivančice'): 'turns back here (in :55)',
                      (31, f'towards {BH}'): 'joins S41 here (in :26)'},
        'wait_points': {(f'4443 {MB} – {BH}', HH): BEFORE, (f'4442 {BH} – {MB}', 'Střelice'): 'crossing with S41 Hrušovany (every 2 h), 1 min later than real'},
        'entry_every': {('Střelice', f'towards {MB}'): (60, 13, [], ':13 every hour (real :12)')},
        'notes': [
            'The Ivančice units ride coupled behind S41 from Brno hl. n. (:55) to Moravské Bránice (:25), part there and go on at :31 to Ivančice (:41). Each then runs Ivančice :46 – Moravské Bránice :55 – :01 – Ivančice :11 – :16 and is back at Moravské Bránice at :26, where it joins S41 (in :28) for Brno at :31.',
            'Type "Couple with S41, wait up to 10 min" at Brno hl. n. and "Couple with S41, wait up to 5 min" at Moravské Bránice towards Brno, and nowhere else. The same stops as S41 between Brno and Moravské Bránice.',
            'Approximate: the half-hourly trains Ivančice :46 and Moravské Bránice :01 run 13:46 – 16:46 and 14:01 – 18:01; the game also runs Ivančice 12:46, 17:46, 18:46 and Moravské Bránice 13:01, 19:01, which have no real train.',
            'Brno-Horní Heršpice towards Brno (:00) and Střelice going out (:13) are timed as on S41 (coupled).',
            'Turns: 5 – 6 min at Moravské Bránice and Ivančice, 50 min at Brno hl. n. (coupled with S41).',
            'Vehicles: type not known yet (vagonweb: Os 4442 + 14436 out, Os 14435 + 4441 back).', LEAVE[60],
        ],
    },
    {
        'id': 'l41h', 'name': 'S41 Hrušovany', 'area': A_41, 'svc': '6041', 'inv_svcs': {'none: S41 has the inventory of service 6041'}, 'every': 120,
        'real_cat': 'Sp', 'cat': 'Sp', 'B': HRJ,
        'legs': ['1644', 'S41H in'], 'turns': [10, 5],  # Hrušovany: in :46, out :04; Brno: in :27, out :29
        'extra_real': {'1644': ['4416']},
        'wait_points': {('S41H in', MK): 'crossing with S41', ('S41H in', MB): 'crossing with the Sp going out', ('S41H in', HH): BEFORE},
        'notes': [
            'Sp every 2 h from Brno hl. n. at L:29 to Hrušovany nad Jevišovkou-Šanov (real 15:29, 17:29; the Os 19:55 runs in the 19:29 slot; the 13:29 really ends at Moravský Krumlov), back from Hrušovany at L:04.',
            'Approximate: the real trains towards Brno run only in the morning (4:11, 5:09, 6:09, 7:13). The game runs them every 2 h on Sp 1643\'s running times: 9 min earlier as far as Moravský Krumlov, where they cross S41 (3 min), 7 min earlier to Moravské Bránice, where they wait 8 min for the Sp going out, and at the real minutes from there (Brno :27). Largest deviation 9 min.',
            'Towards Brno it crosses S41 and S41 Ivančice going out at Střelice (it passes at :12, they leave at :13), as the real morning Sp 1643 does.',
            'It is the only train for Miroslav – Dolenice – Břežany – Pravice – Hrušovany nad Jevišovkou-Šanov.',
            'Turns: 18 min at Hrušovany nad Jevišovkou-Šanov, 1 h 02 min at Brno hl. n.',
            'Vehicles: type not known yet.', LEAVE[120],
        ],
    },
    {
        'id': 'l31', 'name': 'S31', 'area': A_31, 'svc': ['6031', None], 'inv_svcs': {'6031', None}, 'every': 120, 'circuit': True,
        'B': f'{ZR} / {NE}',
        'legs': ['14912', '14913', '14946', '14947'], 'turns': [10, 5, 5, 5],
        'wait_points': {('14913', NE): CROSS},
        'notes': [
            'Tišnov every hour at :33: to Žďár nad Sázavou in odd hours, to Nedvědice in even hours. One line: the train back from Žďár (Tišnov S:25) goes on to Nedvědice at S:33, the one back from Nedvědice (L:25) to Žďár at L:33, as the real trains in and out 8 min apart.',
            'Joined because Tišnov has 4 tracks in the save and up to 5 trains stand there at :28 (S3 Hustopeče, S3 Židlochovice, S3 Křižanov both ways, S31): apart, the two S31 trains would stand 68 min each. 3 trains instead of 4. The JR2027 afternoon turns at Tišnov: Os 14913 (Žďár 16:38, Tišnov 18:25) → Os 14946 (Tišnov 18:33 to Nedvědice), Os 14945 (Nedvědice 17:01, Tišnov 17:25) → Os 14914 (Tišnov 17:33 to Žďár).',
            'Tišnov has 4 tracks in the save; at :28 – :30 five trains stand there (S3 Hustopeče and S3 Židlochovice at their stands, S3 Křižanov both ways, S31): build a fifth track at Tišnov.',
            'Single track: the Žďár trains cross at Nedvědice (:56 – :01) and wait 7 – 11 min at Bystřice nad Pernštejnem and 4 – 7 min at Nové Město na Moravě.',
            'Turns: 8 min at Tišnov, 1 h 17 min at Žďár nad Sázavou, 5 min at Nedvědice.',
            'Věžná – Žďár nad Sázavou is in okres Žďár nad Sázavou (Kraj Vysočina), where 256 (Žďársko) runs the other hours Žďár – Nové Město na Moravě.',
            'All S31 trains are ČD 847 units (vagonweb 2026); the real order of units at Tišnov is not published.', 'Vehicles: ČD 847 RegioFox, one unit.', LEAVE[120],
        ],
    },
]

_load = base.load


def load():
    """S41 Hrušovany: the trains towards Brno run only in the morning. The line runs them every 2 h on Sp 1643's running times: 9 min earlier
    as far as Moravský Krumlov, where they cross S41 (3 min), 7 min earlier to Moravské Bránice, where they wait 8 min to cross the Sp going
    out, and at the real minutes from there (Moravské Bránice :59, Brno :27)."""
    by_num, wd = _load()
    t = by_num['1643']
    names = [s_['name'] for s_ in t['stops']]
    assert names[0] == HRJ and names[-1] == BH and MK in names and MB in names, 'Sp 1643 changed: redo S41 Hrušovany'

    def shift(seq, nm):
        k, m = nm.index(MK), nm.index(MB)
        out = []
        for i, l in enumerate(seq):
            l = dict(l)
            for f in ('arr', 'dep'):
                if l.get(f) is not None:
                    if i < k or (i == k and f == 'arr'):
                        l[f] -= 9
                    elif i < m or (i == m and f == 'arr'):
                        l[f] -= 7
            out.append(l)
        return out
    st = shift(t['stops'], names)
    raw = shift(t['raw'], [base.full(l['name']) for l in t['raw']])
    by_num['S41H in'] = dict(t, num='S41H in', stops=st, raw=raw)
    return by_num, wd


base.load = load
_build_line = base.build_line


def build_line(L, by_num, workday):
    """the shared builder's line, plus: 'real_stop' / 'real_nostop' (S4, S4 Omice: the real trains are told apart by whether they stop at
    Omice), 'mb_labels' (S41 Ivančice: what happens at Moravské Bránice, by offset)"""
    x = _build_line(L, by_num, workday)
    if L.get('real_stop') or L.get('real_nostop'):
        def keep(r):
            nm = {s_['name'] for s_ in r['stops']}
            return (not L.get('real_stop') or L['real_stop'] in nm) and (not L.get('real_nostop') or L['real_nostop'] not in nm)
        x['real'] = [(o, d, [r for r in rs if keep(r)]) for o, d, rs in x['real']]
    for e in x['entries']:
        ev = L.get('entry_every', {}).get((e['stop'], e['dir']))
        if ev:
            e['every'], e['off'], e['also'], e['real'] = ev
            if ev[0] != L['every']:
                e['real'] += f' (every {ev[0]})'
        lab = L.get('mb_labels', {}).get((e['off'] % 60, e['dir']))
        if e['stop'] == MB and lab and e['stay'].startswith('terminus'):
            e['stay'] = lab + e['stay'][len('terminus'):]
    return x


base.build_line = build_line
_page = base.page


def page(lines, **kw):
    """the shared page, with an entry's own interval where it differs from its line's (S41 Bohutice: every 120 with Also at)"""
    h = _page(lines, **kw)
    for x in lines:
        for e in x['entries']:
            if e.get('every'):
                old = f'<td class="n">{x["L"]["every"]}</td><td class="n">{e["off"]}</td>'
                i = h.index(f'<tr><td>{base.e(e["stop"])}</td><td>{base.e(e["dir"])}</td>{old}')
                j = i + len(f'<tr><td>{base.e(e["stop"])}</td><td>{base.e(e["dir"])}</td>')
                also = f', also at {", ".join(str(a) for a in e["also"])}' if e['also'] else ''
                h = h[:j] + f'<td class="n">{e["every"]}</td><td class="n">{e["off"]}{also}</td>' + h[j + len(old):]
    return h


base.page = page

# the save of 2 Dec 2026 (rail_lines.tsv, rail_line_entries.tsv). state: full / part / none. save_lines: the save lines the card stands for
STATE = {
    'l3k': {'state': 'full', 'save_lines': [702],
            'extra': 'Remove the stop Brno-Horní Heršpice towards Křižanov (no real train stops there that way; it stays towards Hustopeče). Delete Os251/2 [S3] Tišnov – Hustopeče: its Tišnov L:29 trains now run from Křižanov every hour, on this line.'},
    'l3h': {'state': 'full', 'save_lines': [2453]},
    'l3z': {'state': 'full', 'save_lines': [704]},
    'l4': {'state': 'part', 'build': True,   # Os240/1 (693): Brno hl. n. – Brno-Horní Heršpice – Troubsko and back, no timetable; Os240/2 (694) empty
           'extra': 'In the save: Os240/1 [S4] Brno – Troubsko and Os240/2 [S4] are empty placeholders (no timetable, no trains): delete them. No Built part: the train would stand at Troubsko, a halt on the main line.'},
    'l4o': {'state': 'part', 'build': True},
    'l4s': {'state': 'part', 'build': True},
    'l41': {'state': 'part', 'build': True,   # Os244/2 (700): Brno hl. n. – Brno-Horní Heršpice – Střelice dolní and back, no timetable
            'extra': 'In the save: Os244/1, Os244/2 and Os244/3 [S41] are empty placeholders (no timetable, no trains): delete them. No Built part: the train would stand at Střelice dolní on the main line.'},
    'l41i': {'state': 'none', 'build': True},
    'l41h': {'state': 'part', 'build': True},
    'l31': {'state': 'none', 'build': True,   # Os256/1 (1512) empty, Os256/2 (1513): Tišnov and a waypoint
            'extra': 'In the save: Os256/1 and Os256/2 [S31] are empty placeholders (no timetable, no trains): delete them.'},
}
SAVE_EMPTY = {
    'Os251/2 [S3] Tišnov - Hustopeče u B. (2391)': 'goes: its trains (Tišnov L:29 – Hustopeče, every 2 h) now run from Křižanov every hour (S3 Křižanov). Delete it.',
    'Os240/1, Os240/2 [S4] (693, 694)': 'placeholders to Troubsko: no Built part, because the train would stand at Troubsko, a halt on the main line; build the track to Zastávka u Brna first',
    'Os244/1, Os244/2, Os244/3 [S41] (699, 700, 701)': 'placeholders to Střelice dolní: no Built part, as for S4',
    'Os256/1, Os256/2 [S31] (1512, 1513)': 'placeholders: nothing to type yet',
}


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
    against the save, stop by stop, and the trains), placeholders to delete, and the stations no save line calls at yet"""
    by, wd = base.load()
    for L in defs:
        st = STATE.get(L['id'], {})
        x = base.build_line(L, by, wd)
        txt = ''
        if st.get('save_lines'):
            card = BT.cards(base.page([x], shared={L['area']: ['-']}, not_modelled=['-']))[L['id']]
            names, items, _ = BT.save_check(card, st['save_lines'])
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


# --- every workday train that stops in okres Brno-venkov or at a Brno city station ------------------------------------------
BRNO = {BH, 'Brno-Chrlice', HH, 'Brno-Královo Pole', 'Brno-Lesná', 'Brno-Slatina', 'Brno-Starý Lískovec', 'Brno-Černovice', 'Brno-Řečkovice',
        'Brno-Židenice', 'Brno dolní nádraží'}
OKRES = BRNO | {'Bílovice nad Svitavou', 'Babice nad Svitavou', 'Ostopovice', 'Tetčice', 'Rosice u Brna', ZA, 'Vysoké Popovice', 'Troubsko', 'Omice',
                'Střelice', 'Střelice dolní', 'Silůvky', 'Radostice', MB, IV, 'Ivančice město', 'Ivančice letovisko', TI, 'Štěpánovice', 'Borač',
                'Prudká zastávka', 'Doubravník', NE, 'Hradčany', 'Čebín', 'Kuřim', 'Česká', 'Dolní Loučky', 'Řikonín', 'Níhov', 'Modřice',
                'Popovice u Rajhradu', 'Rajhrad', 'Vojkovice nad Svratkou', HRB, ZI, 'Žabčice', 'Vranovice', 'Sokolnice-Telnice', 'Újezd u Brna',
                'Šlapanice', 'Šlapanice zastávka', 'Ponětovice', 'Blažovice'}
BUILT = {  # built cards of other sheets that stop here
    'R9 and R9 Havlíčkův Brod (Trains long distance: r9, r9-hb; Havlíčkobrodsko)':
        '1401 1405 1406 1409 1412 1413 1416 1417 1420 1421 1424 1425 1428 1429 1430 1434 1440 1441 1442 1443 1444 1447',
    'R19 Praha – Brno (Trains long distance: r19; Svitavsko)': '860 861 862 863 864 865 866 867 868 869 870 871 872 873 874 875 876 879',
}
MOVED = {  # cards of other sheets that move to this sheet as they are, not built
    'Ex3 Budapest, Ex3 Wien (Trains long distance: ld-ex3-budapest, ld-ex3-wien)':
        '51 52 53 54 55 56 252 253 254 255 256 257 258 259 270 272 273 274 275 276 277 278 279 280 281 282 283',
    'RJ Budapest, RJ Bratislava (Trains long distance: rj-budapest, rj-bratislava)':
        '1030 1031 1032 1033 1034 1035 1036 1037 1041 1043 1044 1045 1046 1047 1048 1052',
}
ELSEWHERE = {
    'S2 (Blanensko · Boskovicko: S2 Holubice, S2 Sokolnice, S2 Rájec, Sp Letovice, and their Not modelled list)':
        '2051 2052 2053 2054 2056 2057 2059 4000 4001 4002 4003 4004 4005 4006 4007 4008 4009 4010 4011 4016 4017 4051 4700 4701 4702 4703 4704 '
        '4705 4706 4707 4708 4709 4710 4711 4712 4713 4714 4715 4716 4717 4718 4719 4720 4721 4722 4723 4724 4725 4726 4727 4728 4729 4730 4731 '
        '4732 4733 4734 4735 4736 4737 4738 4739 4740 4741 4742 4743 4744 4745 4746 4747 4748 4749 4750 4751 4752 4753 4754 4755 4756 4757 4758 '
        '4759 14700 14701 14702 14703 14704 14706 14707 14708 14709 14710 14711 14712 14713 14714 14715 14716 14717 14718 14719',
    'S6 and R56 (Vyškovsko: S6, R56, and their Not modelled list)':
        '1758 1760 1761 1762 1763 1764 1765 1766 1767 1768 1770 1771 1772 1773 1774 1775 1777 1778 4101 4102 4103 4104 4106 4107 4108 4110 4112 '
        '4113 4114 4115 4116 4117 4118 4119 4120 4121 4123 4125 4140 4142 4144 4145 4146 4147 4148 4149 4150 4152 4153 4155 4157 4159 4185 4186 '
        '4187 4188',
    'R8 Brno – Vyškov – Přerov – Bohumín (Trains long distance: ld-r8; Přerovsko)':
        '1100 1101 1102 1103 1104 1105 1106 1107 1108 1109 1110 1111 1112 1113 1114 1115 1116 1117 1118 1119 1120 1121 1122 1123 1125 1126 1127 '
        '1128 1129 1132 1133',
    'R11 Brno – Jihlava – České Budějovice (Jihlavsko, not designed yet)': '650 651 652 653 654 655 656 657 658 659 660 661 662 663 664 665',
    'R12 Brno – Olomouc – Šumperk (Zábřežsko · Mohelnicko, not designed yet)': '901 902 903 904 905 906 907 908 909 910 911 912 913 914 915 916',
    'R13 Brno – Olomouc (Olomoucko: lr13) and R13 Staré Město (Břeclavsko · Hodonínsko)':
        '802 803 804 805 806 807 808 809 810 811 812 813 814 815 820 822 823 824 825 826 827 828 829 831',
    'Os and R Zastávka u Brna / Brno – Náměšť nad Oslavou – Třebíč – Jihlava (Třebíčsko, not designed yet)':
        '1925 1926 1927 1928 22801 22802 22804 22805 22807 22808 22810 22811 22813 22816 22817 22818 22819 22820 22822 22823 22825 22826 22827 '
        '22828 22829 22830 22832 22833 22834 22835 22837 22838 22839 22840 22841 22842 22843',
    'S51 and Sp Hodonín – Brno (Břeclavsko · Hodonínsko, Not modelled)': '14601 14624 834 835',
    'S41 Moravský Krumlov 17:46 – Moravské Bránice (keyed to Znojemsko by the plan)': '4481',
}
NOT_HERE = {
    'S3: trains outside the afternoon patterns (morning and evening; Tišnov – Hustopeče at :29, Brno – Židlochovice, Brno – Tišnov, Hustopeče – Hrušovany u Brna, Brno – Hustopeče, Tišnov – Křižanov)':
        '4630 4631 '
        '4662 4901 4910 4912 4914 '
        '4915 4916 4919 4926 4928 4929 4931 4933 4946 4948 4950 4951 4952 4955 '
        '4956 4957 4958 4959 14630 14631',
    'S41: the Sp Brno – Moravský Krumlov and back, the Miroslav and Rakšice trains, early and late trains':
        '1640 1642 1645 1646 1647 4406 4408 4409 4411 4421 '
        '4456',
    'S31: Nové Město na Moravě – Tišnov, Tišnov – Bystřice nad Pernštejnem, early and late trains': '14901 '
        '14918',
    'single long-distance trains, early, late or once a day (Not modelled on the long-distance sheet)':
        '50 174 175 177 250 251 271 456 457 576 577 578 579 1040 1042 1049 1053',
}


def okres_inventory(lines, okres=OKRES, name='Brno-venkov and Brno'):
    """[(train, where it is)] for every workday train that stops in the okres or in Brno; stops the build on an undecided one"""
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
    print(f'{name}: {len(out)} workday trains')
    if twice:
        print('  on a card here and also named in BUILT / MOVED / ELSEWHERE / NOT_HERE:', ', '.join(twice))
    if stray:
        print('  named in BUILT / MOVED / ELSEWHERE / NOT_HERE but not a workday train there:', ', '.join(sorted(stray, key=int)))
    if gaps:
        sys.exit(f'Undecided trains in {name}: ' + '; '.join(gaps))
    return out


def both(*pairs):
    return {p for a, b in pairs for p in ((a, b), (b, a))}


LISTED = both(
    # S3: morning, evening and short trains
    (TI, HU), (TI, ZI), (BH, ZI), (BH, TI), (HRB, HU), (BH, HU), (TI, KR), (ZI, 'Brno-Královo Pole'), ('Brno-Židenice', ZI), (KR, HU),
    (TI, BH), (HU, BH), (HRB, BH), (HRB, 'Brno-Královo Pole'), ('Brno-Židenice', HRB), ('Vranovice', 'Šakvice'),
    # S4: trains on other paths and short trains
    (BH, ZA), (ZA, BH), (HH, ZA),
    # S41: Sp to Moravský Krumlov, Miroslav and Rakšice trains, Moravský Krumlov – Moravské Bránice
    (BH, MK), (BH, 'Miroslav'), (BH, 'Rakšice'), (BH, BOH), (BH, HRJ), ('Rakšice', HRJ), (MK, MB), (MB, BOH), (HH, BOH), (HH, MK), ('Střelice dolní', MK),
    (MB, IV),
    # S31
    (TI, NE), (TI, 'Bystřice nad Pernštejnem'), ('Nové Město na Moravě', TI), (TI, ZR), ('Rakšice', BOH),
    # 256 Žďár nad Sázavou – Nové Město na Moravě (Žďársko) and the once-a-day Bystřice nad Pernštejnem – Havlíčkův Brod on S31's track
    (ZR, 'Nové Město na Moravě'), ('Bystřice nad Pernštejnem', ZR),
)
NOT_MODELLED = [
    '<b>S3:</b> the trains outside the afternoon patterns: the morning and evening trains, Tišnov 11:29, 13:29, 19:29 – Hustopeče u Brna, the short trains Brno – Židlochovice and Židlochovice – Brno (13:27, 13:55 and from 17:36), Brno – Tišnov (13:35, 14:06), Hustopeče – Hrušovany u Brna and back.',
    '<b>S41:</b> the Sp Brno – Moravský Krumlov (13:29, 14:29, 16:29) and back (14:48, 15:46): all their stops are on S41; the Miroslav and Rakšice trains and the early and late trains; Moravský Krumlov 17:46 – Moravské Bránice (one train).',
    '<b>S31:</b> Nové Město na Moravě – Tišnov, Tišnov 19:33 – Bystřice nad Pernštejnem, and the early and late trains. Žďár nad Sázavou – Nové Město na Moravě also has the 256 trains (Žďársko) and a Bystřice – Havlíčkův Brod train.',
    '<b>Long distance in Brno:</b> single early, late and night trains (Ex3 extras, EC Bad Schandau, RegioJet Brno – Praha), on the long-distance sheet\'s own Not modelled list.',
    '<b>R11 Brno – Jihlava – České Budějovice:</b> to come on the Jihlavsko sheet (Kraj Vysočina, paused).',
    '<b>R13 Brno – Břeclav – Hodonín – Staré Město – Olomouc:</b> to come on the Olomoucko sheet (Olomoucký kraj, paused); R13 Staré Město is on Břeclavsko · Hodonínsko.',
    '<b>Os and R Brno / Zastávka u Brna – Náměšť nad Oslavou – Třebíč – Jihlava:</b> to come on the Třebíčsko sheet (Kraj Vysočina, paused). At Zastávka u Brna the trains to Náměšť nad Oslavou and Třebíč start.',
    '<b>R12 Brno – Vyškov – Olomouc – Šumperk:</b> in the save already (3 trains); to come on the Zábřežsko · Mohelnicko sheet (Olomoucký kraj, paused).',
]
SHARED = {
    A_3: ['Tišnov – Brno hl. n. has four trains an hour: S3 Židlochovice at :14 and :44, S3 Křižanov at :29, S3 Hustopeče at :59 (from Tišnov). '
          'Brno – Šakvice – Hustopeče u Brna is hourly with S3 Křižanov and S3 Hustopeče in turn every 30 min.'],
    A_4: ['Brno hl. n. – Zastávka u Brna has three trains an hour: S4 at :15, S4 Omice at :33, S4 Sp at :48 (back :14, :52, :45). '
          'At Zastávka the trains to Náměšť nad Oslavou and Třebíč (Třebíčsko) start.'],
    A_41: ['From Brno hl. n. every hour at :55 S41 with S41 Ivančice coupled, parting at Moravské Bránice; S41 Hrušovany every 2 h at L:29.'],
    A_31: ['From Tišnov every hour at :33: to Žďár in odd hours, to Nedvědice in even hours. Tišnov is on S3 and R9.'],
}

if __name__ == '__main__':
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:  # the table in jr27_notes/brnensko.md
        for r, t in inv:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t} |")
        sys.exit()
    save_notes(LINES)
    for k, v in STATE.items():
        if v.get('change_list'):
            print('CHANGE', k, v['change_list'])
    base.run(LINES, None, LISTED, along=True, shared=SHARED, not_modelled=NOT_MODELLED)

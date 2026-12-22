"""JR2027 part: the trains of okres Brno-venkov (and of the Brno city stations, which have no train sheet) for the Brno-venkov sheet
(Jihomoravský kraj, 18 Dec 2026), built like jr27_svitavsko.py.

New cards: S3 Křižanov, S3 JMK 550 (the second unit coupled with S3 Křižanov Hustopeče 14:04 → Tišnov), S3 Hustopeče + Židlochovice
(one hourly circuit Tišnov → Hustopeče u Brna → Tišnov → Židlochovice → Tišnov), S3 Židlochovice (hourly), S4 Sp (the RegioPanter circuit:
Sp :48 out, :45 back, Os :15 out, :52 back) and S4 (Os :33 out, :14 back) (Brno – Zastávka u Brna), S41 (Brno – Moravský Krumlov –
Bohutice), S41 Ivančice (coupled with S41 Brno – Moravské Bránice, then Ivančice), S41 Hrušovany (Brno – Hrušovany nad Jevišovkou-Šanov,
the Sp), S31 (Tišnov – Žďár nad Sázavou – Tišnov – Nedvědice). The S3 and S4 cards were redesigned on 19 Dec 2026 from the planned 2027
unit rounds on vagonweb (owner's decisions of 19 Dec 2026); S3 JMK 550 is coupled as in jr27_blanensko.py (the hourly line carries "Couple
with", the once-a-day unit is the primary).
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
LEAVE = {30: 'Leave up to: automatic.', 60: 'Leave up to: automatic.', 120: 'Leave up to: 30 min.', 240: 'Leave up to: 30 min.', 480: 'Leave up to: 30 min.'}
L3X = 'S3 JMK 550'
BEFORE = 'stop before Brno hl. n.'
YOURS = 'timing point you have in the game'
CROSS = 'crossing'
OVERTAKE = 'waits to be overtaken by Ex3'

LINES = [
    {
        'id': 'l3k', 'name': 'S3 Křižanov', 'area': A_3, 'svc': '6003', 'inv_svcs': {'6003'}, 'every': 60,
        'rep_out': '4617', 'rep_in': '4618', 'turns': [9, 2],  # Hustopeče: in :55, out :04; Křižanov: in :58, out :00 (real)
        'terminal': [KR, HU], 'tracks': {(HU, f'towards {KR}'): 'track 1'},
        'couple': {('in', HU): (L3X, 1)},
        'wait_points': {('out', TI): YOURS, ('in', TI): YOURS, ('out', BH): YOURS, ('in', BH): YOURS, ('out', HRB): OVERTAKE, ('in', HRB): OVERTAKE},
        'notes': [
            'Every hour from Křižanov at :00 and from Hustopeče u Brna at :04, through Tišnov and Brno hl. n.',
            'Turns: 2 min at Křižanov (in :58, out :00), 9 min at Hustopeče u Brna. The real units stand 1 h at Křižanov (in :58, out at :00 an hour later), so the real line has 5 units; here it turns in 2 min with 4 trains.',
            'At Hrušovany u Brna (double track) it waits 4 min while the Ex3 trains (EC 281, rj 255) overtake: timed both ways.',
            'Hustopeče u Brna: type "Couple with S3 JMK 550, wait up to 1 min". Once a day (14:04) the JMK 550 standing there joins this train, in front, as far as Tišnov. In the other hours the train waits that 1 min and goes alone; it makes it up in the 4 min at Hrušovany u Brna.',
            'Approximate: the Křižanov 13:00 slot has no real train (the real ones leave 12:00, then hourly 14:00 – 18:00). Towards Křižanov the real 15:04 from Hustopeče leaves Brno hl. n. 1 min earlier (:52).',
            'Křižanov – Dolní Loučky is in okres Žďár nad Sázavou (Kraj Vysočina).',
            'Vehicles: JMK 530, four-car set (530 + 533 + 532 + 531; vagonweb 2027).', LEAVE[60],
        ],
    },
    {
        'id': 'l3x', 'name': L3X, 'area': A_3, 'svc': '6003', 'inv_svcs': {'none: S3 Křižanov has the inventory of service 6003'}, 'every': 480,
        'couple_with': 'S3 Křižanov', 'circuit': True, 'B': f'{HU} / {TI}',
        'legs': ['14631', {'cut': ('4618', HU, TI)}, 'S3X empty', 'S3X out'], 'turns': [10, 5, 10, 4], 'terminal': [HU],
        'real_only': ['14631', '4618'],
        'stay_labels': {(HRB, f'towards {HRB}'): 'track 3, stop type all off, arrives :25 (empty from Tišnov), stands (made up), then over to track 1, 273 min',
                        (HRB, f'towards {HU}'): 'track 1, comes over from track 3 at :59, 4 min',
                        (HU, f'towards {TI}'): 'track 1, stop type Terminal, arrives :22; S3 Křižanov comes in at :55 behind it and couples, the pair leaves together, this unit in front, 42 min',
                        (TI, f'towards {HRB}'): 'track 2, stop type all off, arrives :29 coupled; the pair parts, S3 Křižanov goes on, this unit runs empty to Hrušovany u Brna (made up), 6 min'},
        'wait_points': {(f'4618 {HU} – {TI}', HRB): OVERTAKE, (f'4618 {HU} – {TI}', BH): YOURS},
        'notes': [
            'The second unit of S3 Křižanov 4618 (vagonweb 2027): a JMK 550 runs Os 14631 Hrušovany u Brna 13:03 → Hustopeče u Brna 13:22, waits, and rides coupled with the 14:04 to Tišnov (15:29), where it is left.',
            'S3 Křižanov carries the coupling ("Couple with S3 JMK 550" at Hustopeče); this line has none. Its stops from Hustopeče to Tišnov are the S3 Křižanov stops and its timed entries there have the S3 Křižanov minutes, so the pair keeps them; at Tišnov this unit turns back, so the two part.',
            'Made up so the line closes (no real train): the empty run Tišnov 15:35 → Hrušovany u Brna track 3 (16:25), the stand there until 20:58, then over to track 1 for 21:03. The real unit stays the night at Tišnov for the 4:30 to Křižanov (Os 4630; Monday to Thursday nights, on Fridays it goes elsewhere); Tišnov has no track to spare for that.',
            'Every 480, so it also runs at 5:03 and 21:03 from Hrušovany u Brna and couples at 6:04 and 22:04, which have no real 550. In the afternoon it is the real one.',
            'Hustopeče u Brna: this unit and S3 Křižanov use track 1, S3 Hustopeče + Židlochovice stays on track 2 (it stands :17 – :38 while this unit stands 13:22 – 14:04). The pair is six cars, about 5 tiles: track 1 (5 tiles) holds it.',
            'Hrušovany u Brna: two entries in a row. The long stand is on track 3, which no S3 line uses, with stop type all off, so nobody boards hours early; at 12:58 it crosses to track 1 (every S3 train towards Hustopeče and Židlochovice stops there; the :56 – :57 one has left) and takes passengers for 13:03.',
            'Vehicles: JMK 550, one two-car unit (550 + 551): half of the 550 + 551 + 550 + 551 set that S2 Rájec gives up (Blanensko · Boskovicko).', LEAVE[480],
        ],
    },
    {
        'id': 'l3h', 'name': 'S3 Hustopeče + Židlochovice', 'area': A_3, 'svc': '6003', 'inv_svcs': {'none: S3 Křižanov has the inventory of service 6003'},
        'every': 60, 'circuit': True, 'B': f'{HU} / {ZI}',
        'legs': ['4651', '4652', '4943', '4942'], 'terminal': [TI, HU, ZI],
        'tracks': {(TI, f'towards {HU}'): 'track 1', (HU, f'towards {TI}'): 'track 2', (TI, f'towards {ZI}'): 'track 2', (ZI, f'towards {TI}'): 'track 1'},
        'leg_real': {'4651': {'min': {59}}, '4652': {'min': {38, 34}}, '4943': {'min': {14}}, '4942': {'min': {36}}},
        'wait_points': {('4651', BH): YOURS, ('4943', BH): YOURS},
        'notes': [
            'One line round both branches, as the real units run (vagonweb 2027): Tišnov :59 → Brno hl. n. → Hustopeče u Brna :17, out :38 → Brno → Tišnov :59, out :14 → Brno → Židlochovice :20, out :36 → Brno → Tišnov :44, out :59.',
            'Tišnov, Hustopeče u Brna and Židlochovice are stop type Terminal. Turns: 21 min at Hustopeče u Brna, 15 min twice at Tišnov, 16 min at Židlochovice.',
            'Approximate: the 14:59, 16:59 and 17:59 from Tišnov reach Hustopeče at :21 (4 min at Hrušovany u Brna); the 15:14 reaches Židlochovice at :24. Popice and Pouzdřany are served towards Tišnov only.',
            'Real all round 14:00 – 18:00. No real train in these slots: Hustopeče 13:38, Tišnov 13:14 and 18:14 to Židlochovice, Židlochovice 13:36; Tišnov 18:59 really goes to Židlochovice, and Židlochovice 17:36 and 18:36 end at Brno hl. n.',
            'Tišnov: at most four trains at once (:28 – :30: S3 Židlochovice, S31, S3 Křižanov both ways). This line stands there :44 – :59 on track 1 and :59 – :14 on track 2 (track 3 is S3 Židlochovice\'s :14 – :44, track 4 S31\'s).',
            'Vehicles: JMK 530, four-car set (530 + 533 + 532 + 531; vagonweb 2027).', LEAVE[60],
        ],
    },
    {
        'id': 'l3z', 'name': 'S3 Židlochovice', 'area': A_3, 'svc': '6003', 'inv_svcs': {'none: S3 Křižanov has the inventory of service 6003'}, 'every': 60,
        'rep_out': '4945', 'rep_in': '4944', 'terminal': [TI, ZI], 'tracks': {(TI, f'towards {ZI}'): 'track 3', (ZI, f'towards {TI}'): 'track 1'},
        'leg_real': {'4945': {'min': {44}}, '4944': {'min': {6, 11}}},
        'wait_points': {('out', BH): YOURS, ('in', BH): YOURS},
        'notes': [
            'Every hour from Tišnov at :44 and from Židlochovice at :06 (the real afternoon trains 14:44 – 17:44 and 14:06 – 17:06; the other half-hour is S3 Hustopeče + Židlochovice).',
            'Turns: 16 min at Židlochovice, 30 min at Tišnov. Both ends are stop type Terminal; that also holds the 30-min stand at Tišnov.',
            'Approximate: the real 16:11 from Židlochovice leaves 5 min later than the others. No real train in the slots Tišnov 13:44 and 18:44 and Židlochovice 13:06; Židlochovice 18:11 ends at Brno hl. n.',
            'Vehicles: JMK 530, four-car set (530 + 533 + 532 + 531; vagonweb 2027).', LEAVE[60],
        ],
    },
    {
        'id': 'l4s', 'name': 'S4 Sp', 'area': A_4, 'svc': '6004', 'inv_svcs': {'none: S4 has the inventory of service 6004'}, 'every': 60,
        'circuit': True, 'B': ZA, 'cat': 'Sp',
        'legs': ['3290', '3295', '4824', '4857'], 'turns': [10, 5, 5, 10],
        'leg_real': {'3290': {'cat': 'Sp'}, '3295': {'cat': 'Sp'}, '4824': {'cat': 'Os', 'omice': False}, '4857': {'cat': 'Os', 'omice': True}},
        'wait_points': {('3295', HH): BEFORE, ('4857', HH): BEFORE},
        'notes': [
            'One line for the RegioPanter units, as they run (vagonweb 2027): Sp from Brno hl. n. at :48 to Zastávka u Brna (:11), back as the Sp at :45 (Brno :09), out again at :15 (Os, not stopping at Brno-Starý Lískovec and Omice) to Zastávka (:42), back at :52 stopping everywhere (Brno :24), and out as the Sp at :48.',
            'The Sp stop at Brno-Horní Heršpice, Ostopovice, Tetčice and Rosice u Brna only.',
            'Turns: 34 and 10 min at Zastávka u Brna, 6 and 24 min at Brno hl. n.',
            'The pattern holds from about 15:00: the Sp at 14:48 is a unit that has stood at Brno since 11:10 (Os 4813).',
            'To check: the turn at Zastávka u Brna from the :15 to the :52 (vagonweb 2027 has no page for these Os trains yet; 2026 shows ČD 640 on both).',
            'No real train in the slots Zastávka 18:45 (Sp) and 18:52 (the last :52 is 17:52; 18:43 is listed).',
            'Zastávka u Brna: two S4 trains stand there at once (:11 – :14, :42 – :45), and the Třebíčsko trains start there: three tracks.',
            'Vehicles: ČD 640 RegioPanter, three cars (640 + 642 + 641; vagonweb 2027).', LEAVE[60],
        ],
    },
    {
        'id': 'l4', 'name': 'S4', 'area': A_4, 'svc': '6004', 'inv_svcs': {'6004'}, 'every': 60, 'real_cat': 'Os',
        'rep_out': '4850', 'rep_in': '4821',
        'leg_real': {'4850': {'cat': 'Os', 'omice': True}, '4821': {'cat': 'Os', 'omice': False}},
        'wait_points': {('in', HH): BEFORE},
        'notes': [
            'Every hour from Brno hl. n. at :33, all stops (also Brno-Starý Lískovec and Omice), and from Zastávka u Brna at :14 (Rosice, Tetčice, Střelice, Brno-Horní Heršpice).',
            'Turns: 11 min at Zastávka u Brna, 51 min at Brno hl. n. No real train in the Zastávka 13:14 slot (the real :14 trains run 14:14 – 18:14).',
            'Brno-Horní Heršpice is timed towards Brno at :38 (the real 7-min wait). That holds the 51-min stand at Brno: a train in at :42 cannot take the :33 it has just missed.',
            'Vehicles: ČD 650 RegioPanter, two cars (650 + 651; vagonweb 2026, 2027 not yet published).', LEAVE[60],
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
            'Vehicles: ČD 842 with one Bfbrdtn 794 control trailer (842 + 954 in the game; vagonweb 2027).', LEAVE[60],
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
            'Vehicles: ČD 842, one unit (vagonweb 2027: Os 4442 + 14436 out, Os 14435 + 4441 back).', LEAVE[60],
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
            'Vehicles: ČD 842 with one or two trailers (vagonweb 2027).', LEAVE[120],
        ],
    },
    {
        'id': 'l31', 'name': 'S31', 'area': A_31, 'svc': ['6031', None], 'inv_svcs': {'6031', None}, 'every': 120, 'circuit': True,
        'B': f'{ZR} / {NE}',
        # 23 Dec 2026: with 256 Žďár – Nové Město as one line (agreed with the Vysočina session, registers/VYS/2026-12-22/reports/design-trains.md, section 9): the real unit runs the shuttle in its stand at Žďár
        'legs': ['14912', '14971', '14972', '14913', '14946', '14947'], 'turns': [5, 5, 5, 5, 5, 5],
        'terminal': [ZR, 'Nové Město na Moravě'],
        'wait_points': {('14913', NE): CROSS},
        'notes': [
            'Tišnov every hour at :33: to Žďár nad Sázavou in odd hours, to Nedvědice in even hours. One line, as the real units run (vagonweb 2027): the train back from Žďár (Tišnov S:25) goes on to Nedvědice at S:33, the one back from Nedvědice (L:25) to Žďár at L:33.',
            'Single track: the Žďár trains cross at Nedvědice (:56 – :01) and wait 7 – 11 min at Bystřice nad Pernštejnem and 4 – 7 min at Nové Město na Moravě.',
            'Turns: 8 min at Tišnov, 17 min twice at Žďár nad Sázavou, 5 min at Nové Město na Moravě and at Nedvědice: 3 trains. First start: at Tišnov, one train at each L:33.',
            'In its stand at Žďár nad Sázavou the train runs to Nové Město na Moravě and back (L:38, back at S:02), as in reality. So Žďár nad Sázavou – Nové Město na Moravě has a train every hour both ways. In the evening the real shuttle leaves Žďár nad Sázavou at 19:33 and comes back at 21:10; the 19:57 from Nové Město na Moravě runs on to Havlíčkův Brod.',
            'Tracks: Žďár nad Sázavou, one short track at the east end; Nové Město na Moravě two, the S31 trains cross there at :55 – :02.',
            'Věžná – Žďár nad Sázavou is in okres Žďár nad Sázavou (Kraj Vysočina).',
            'Works in 2027: buses Tišnov – Bystřice nad Pernštejnem 1 March – 31 August, and Nedvědice – Rožná until 1 November. The card has the regular timetable. From 1 March to 31 August what is left is Bystřice nad Pernštejnem S:32 – Žďár nad Sázavou L:21 / L:38 – Nové Město na Moravě L:57 / S:02 – Žďár nad Sázavou S:21 / S:38 – Bystřice nad Pernštejnem L:24, 4 h, 2 trains.',
            'Vehicles: ČD 847 RegioFox, one unit (847 + 847b; vagonweb 2027).', LEAVE[120],
        ],
    },
]

_load = base.load


def load():
    """S41 Hrušovany: the trains towards Brno run only in the morning. The line runs them every 2 h on Sp 1643's running times: 9 min earlier
    as far as Moravský Krumlov, where they cross S41 (3 min), 7 min earlier to Moravské Bránice, where they wait 8 min to cross the Sp going
    out, and at the real minutes from there (Moravské Bránice :59, Brno :27).
    S3 JMK 550: the made-up legs that close its round: empty Tišnov 15:35 → Hrušovany u Brna track 3 16:25 (the real unit stays the night
    at Tišnov), the stand there, and at 12:58 over to track 1 for Os 14631 at 13:03."""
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
    c = by_num['4618']
    nm = [s_['name'] for s_ in c['stops']]
    assert c['stops'][0]['name'] == HU and TI in nm and by_num['14631']['stops'][0]['name'] == HRB, 'S3 changed: redo S3 JMK 550'
    a = c['stops'][nm.index(TI)]['arr']  # 15:29
    d = by_num['14631']['stops'][0]['dep']  # 13:03
    by_num['S3X empty'] = {'num': 'S3X empty', 'svc': None, 'all5': True, 'depot': True,
                           'stops': [{'name': TI, 'arr': None, 'dep': a + 6, 'req': False}, {'name': HRB, 'arr': a + 56, 'dep': None, 'req': False}]}
    by_num['S3X out'] = {'num': 'S3X out', 'svc': None, 'all5': True, 'depot': True,  # Hrušovany u Brna track 3 → track 1
                         'stops': [{'name': HRB, 'arr': None, 'dep': d - 5, 'req': False}, {'name': HRB, 'arr': d - 4, 'dep': None, 'req': False}]}
    return by_num, wd


base.load = load
_build_line = base.build_line


def build_line(L, by_num, workday):
    """the shared builder's line, plus: 'leg_real' (the real trains of each leg on their own: by category, by whether they stop at Omice
    (S4), by the minute they leave (S3: the :14 / :44 Židlochovice trains on two lines)), 'real_only' (S3 JMK 550: only these trains),
    'mb_labels' (S41 Ivančice: what happens at Moravské Bránice, by offset), 'stay_labels' (an entry's own words), 'tracks' (the track
    the train stands on, before the entry's words)"""
    x = _build_line(L, by_num, workday)
    if L.get('leg_real'):
        svcs = L['svc'] if isinstance(L['svc'], list) else [L['svc']]
        real = []
        for t in x['legs']:
            if t.get('depot'):
                continue
            o, de, f = t['stops'][0]['name'], t['stops'][-1]['name'], L['leg_real'].get(t['num'], {})

            def ok(r):
                nm = [s_['name'] for s_ in r['stops']]
                return (nm[0] == o and nm[-1] == de and (not f.get('cat') or base.cat_of(r, L) == f['cat'])
                        and ('omice' not in f or ('Omice' in nm) == f['omice']) and (not f.get('min') or int(r['stops'][0]['dep']) % 60 in f['min']))
            real.append((o, de, sorted((r for r in workday if r['svc'] in svcs and ok(r)), key=lambda r: r['stops'][0]['dep'])))
        x['real'] = real
    if L.get('real_only'):
        x['real'] = [(by_num[n]['stops'][0]['name'], by_num[n]['stops'][-1]['name'], [by_num[n]]) for n in L['real_only']]
    for e in x['entries']:
        ev = L.get('entry_every', {}).get((e['stop'], e['dir']))
        if ev:
            e['every'], e['off'], e['also'], e['real'] = ev
            if ev[0] != L['every']:
                e['real'] += f' (every {ev[0]})'
        lab = L.get('mb_labels', {}).get((e['off'] % 60, e['dir']))
        if e['stop'] == MB and lab and e['stay'].startswith('terminus'):
            e['stay'] = lab + e['stay'][len('terminus'):]
        lab = L.get('stay_labels', {}).get((e['stop'], e['dir']))
        if lab:
            e['stay'] = lab
        tr = L.get('tracks', {}).get((e['stop'], e['dir']))
        if tr:
            e['stay'] = f"{tr}, {e['stay']}"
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

S3C_MOVES = (
    'Keep Os251/4 as this line. (1) Hustopeče u Brna (track 2) offset 41 → 38. (2) Towards Tišnov add Popice and Pouzdřany between Šakvice and Vranovice. '
    '(3) After the last entry (Hradčany, towards Tišnov) insert, in this order: Tišnov (track 2, Terminal, every 60, offset 14; not track 3, which is '
    'S3 Židlochovice\'s :14 – :44), Hradčany, Čebín, Kuřim, Česká, Brno-Řečkovice, Brno-Královo Pole, Brno-Lesná, Brno-Židenice, Brno hl. n. (every 60, offset 55), '
    'Modřice, Popovice u Rajhradu, Rajhrad, Vojkovice nad Svratkou, Hrušovany u Brna, Židlochovice (track 1, Terminal, every 60, offset 36), Hrušovany u Brna, '
    'Vojkovice nad Svratkou, Rajhrad, Popovice u Rajhradu, Modřice, Brno hl. n. (every 60, offset 8), Brno-Židenice, Brno-Lesná, Brno-Královo Pole, '
    'Brno-Řečkovice, Česká, Kuřim, Čebín, Hradčany: the stops of Os251/3. The first entry, Tišnov (track 1) at 59, stays as it is, and so do Brno hl. n. 40 '
    'and 23. (4) Trains 0 → 6 (JMK 530).')

# the save of 2 Dec 2026 (rail_lines.tsv, rail_line_entries.tsv). state: full / part / none. save_lines: the save lines the card stands for.
# manual: the change list written by hand (save_check compares only timed values, station sets and train counts: not stop order, stop
# types or couplings)
STATE = {
    'l3k': {'state': 'full', 'save_lines': [702],
            'extra': 'Hustopeče u Brna (towards Křižanov): track 2 → 1 (S3 JMK 550 stands there; S3 Hustopeče + Židlochovice keeps track 2), set Couple with S3 JMK 550, wait up to 1 min. Remove the stop Brno-Horní Heršpice towards Křižanov (no real train stops there that way; it stays towards Hustopeče). Delete Os251/2 [S3] Tišnov – Hustopeče u B. (no trains): its Tišnov L:29 trains now run from Křižanov every hour, on this line.'},
    'l3x': {'state': 'none',
            'manual': 'New line (not in the save). Its stops in order: Hrušovany u Brna track 3 (all off), Hrušovany u Brna track 1, Žabčice, Vranovice, Šakvice, Hustopeče u Brna (track 1, Terminal), then the S3 Křižanov stops to Tišnov (track 2, all off), and again (empty from Tišnov to Hrušovany u Brna track 3). No "Couple with" on this line. 1 train: one 550 + 551 unit from Os260/3 (S2 Rájec, Blanensko · Boskovicko).'},
    'l3h': {'state': 'full', 'save_lines': [2453], 'manual': S3C_MOVES},
    'l3z': {'state': 'full', 'save_lines': [704]},
    'l4': {'state': 'part', 'build': True,   # Os240/1 (693): Brno hl. n. – Brno-Horní Heršpice – Troubsko and back, no timetable; Os240/2 (694) empty
           'extra': 'In the save: Os240/1 [S4] Brno – Troubsko and Os240/2 [S4] are empty placeholders (no timetable, no trains): delete them. No Built part: the train would stand at Troubsko, a halt on the main line. Sp240 [R54] Brno – Třebíč is an empty placeholder for the Třebíčsko trains (paused): leave it.'},
    'l4s': {'state': 'part', 'build': True},
    'l41': {'state': 'part', 'build': True,   # Os244/2 (700): Brno hl. n. – Brno-Horní Heršpice – Střelice dolní and back, no timetable
            'extra': 'In the save: Os244/1, Os244/2 and Os244/3 [S41] are empty placeholders (no timetable, no trains): delete them, and Sp244/2 [S41] Brno – Moravský Krumlov too (the Sp to Moravský Krumlov are listed). No Built part: the train would stand at Střelice dolní on the main line.'},
    'l41i': {'state': 'none', 'build': True},
    'l41h': {'state': 'part', 'build': True,
             'extra': 'In the save: Sp244/1 [S41] Brno – Hrušovany n.J.-Šanov is an empty placeholder (no stops, no trains): use it for this line.'},
    'l31': {'state': 'none', 'build': True,   # Os256/1 (1512) empty, Os256/2 (1513): Tišnov and a waypoint
            'extra': 'Your empty line Os256/1 [S31] Tišnov - Žďár n/S can carry it (it has no entries). Delete Os256/2 [S31] Tišnov - Nedvědice and Os256/3 Nové Město n/M - Žďár n/S; neither has a train.'},
}
SAVE_EMPTY = {
    'Os251/2 [S3] Tišnov - Hustopeče u B. (2391)': 'goes: its trains (Tišnov L:29 – Hustopeče, every 2 h) now run from Křižanov every hour (S3 Křižanov). Delete it.',
    'Os240/1, Os240/2 [S4] (693, 694)': 'placeholders to Troubsko: no Built part, because the train would stand at Troubsko, a halt on the main line; build the track to Zastávka u Brna first',
    'Sp240 [R54] (695)': 'placeholder for the Sp Brno – Třebíč (Třebíčsko, paused): leave it',
    'Os244/1, Os244/2, Os244/3, Sp244/2 [S41] (699, 700, 701, 698)': 'placeholders to Střelice dolní and Moravský Krumlov: delete; no Built part, as for S4',
    'Sp244/1 [S41] (697)': 'placeholder Brno – Hrušovany n.J.-Šanov: use it for S41 Hrušovany',
    'Os256/1, Os256/2 [S31] (1512, 1513)': 'Os256/1 can carry S31 (it has no entries); delete Os256/2, and Os256/3 Nové Město n/M - Žďár n/S too',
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
    against the save, stop by stop, and the trains) or the hand-written one ('manual'), placeholders to delete, and the stations no save
    line calls at yet"""
    by, wd = base.load()
    for L in defs:
        st = STATE.get(L['id'], {})
        x = base.build_line(L, by, wd)
        txt = ''
        if st.get('manual'):
            names = ' and '.join(f"{BT.SAVE_LINES[str(l)]['name']} ({BT.SAVE_LINES[str(l)]['convoy_count']} trains)" for l in st.get('save_lines', []))
            txt = (f'In the save as {names}. ' if names else '') + 'To type: ' + st['manual']
        elif st.get('save_lines'):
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
    'S2 (Blanensko · Boskovicko: S2, S2 JMK 550, S2 Rájec, Sp Letovice, and their Not modelled list)':
        '2051 2052 2053 2054 2056 2057 2059 4000 4001 4002 4003 4004 4005 4006 4007 4008 4009 4010 4011 4016 4017 4051 4700 4701 4702 4703 4704 '
        '4705 4706 4707 4708 4709 4710 4711 4712 4713 4714 4715 4716 4717 4718 4719 4720 4721 4722 4723 4724 4725 4726 4727 4728 4729 4730 4731 '
        '4732 4733 4734 4735 4736 4737 4738 4739 4740 4741 4742 4743 4744 4745 4746 4747 4748 4749 4750 4751 4752 4753 4754 4755 4756 4757 4758 '
        '4759 14700 14701 14702 14703 14704 14706 14707 14708 14709 14710 14711 14712 14713 14714 14715 14716 14717 14718 14719',
    'S6 and S6 Sp (Vyškovsko, with their Not modelled list)':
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
        '4956 4957 4958 4959 14630',
    'S3: Tišnov – Hustopeče u Brna and Tišnov – Židlochovice at other minutes (morning and evening; Tišnov :29 and :59 – Hustopeče / Židlochovice, Hustopeče :04 – Tišnov, Židlochovice :54 – :57 – Tišnov)':
        '4632 4633 4638 4639 4640 4641 4642 4644 4645 4646 4658 4659 4660 4661 4663 4664 4900 4902 4917 4918 4920 4921 4922 4923 4924 4925 4927 4930 4953 4954',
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
    (HRB, TI),  # the Židlochovice – Tišnov trains at other minutes (morning, evening), seen on the S3 Křižanov stretch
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
    '<b>S3:</b> the trains outside the afternoon patterns: the morning and evening trains, Tišnov 11:29, 13:29, 19:29 – Hustopeče u Brna, Židlochovice 12:54, 13:57 – Tišnov and Tišnov 18:59 – Židlochovice, the short trains Brno – Židlochovice and Židlochovice – Brno (13:27, 13:55 and from 17:36), Brno – Tišnov (13:35, 14:06), Hustopeče 12:31 – Hrušovany u Brna.',
    '<b>S41:</b> the Sp Brno – Moravský Krumlov (13:29, 14:29, 16:29) and back (14:48, 15:46): all their stops are on S41; the Miroslav and Rakšice trains and the early and late trains; Moravský Krumlov 17:46 – Moravské Bránice (one train).',
    '<b>S31:</b> Nové Město na Moravě 5:11 – Tišnov, Tišnov 19:33 – Bystřice nad Pernštejnem, the early and late trains, and the trains to and from Havlíčkův Brod.',
    '<b>Long distance in Brno:</b> single early, late and night trains (Ex3 extras, EC Bad Schandau, RegioJet Brno – Praha), on the long-distance sheet\'s own Not modelled list.',
    '<b>R11 Brno – Jihlava – České Budějovice:</b> to come on the Jihlavsko sheet (Kraj Vysočina, paused).',
    '<b>R13 Brno – Břeclav – Hodonín – Staré Město – Olomouc:</b> on Olomoucko; R13 Staré Město is on Břeclavsko · Hodonínsko.',
    '<b>Os and R Brno / Zastávka u Brna – Náměšť nad Oslavou – Třebíč – Jihlava:</b> to come on the Třebíčsko sheet (Kraj Vysočina, paused). At Zastávka u Brna the trains to Náměšť nad Oslavou and Třebíč start.',
    '<b>R12 Brno – Vyškov – Olomouc – Šumperk:</b> in the save already (3 trains); on Zábřežsko · Mohelnicko.',
]
SHARED = {
    A_3: ['Tišnov – Brno hl. n. has four trains an hour: S3 Hustopeče + Židlochovice at :14 and :59, S3 Křižanov at :29, S3 Židlochovice at :44 (from Tišnov). '
          'Brno – Šakvice – Hustopeče u Brna is hourly with S3 Křižanov and S3 Hustopeče + Židlochovice in turn every 30 min. At Tišnov at most four trains stand at once.'],
    A_4: ['Brno hl. n. – Zastávka u Brna has three trains an hour: S4 Sp at :15 and :48, S4 at :33 (back: S4 at :14, S4 Sp at :45 and :52). '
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

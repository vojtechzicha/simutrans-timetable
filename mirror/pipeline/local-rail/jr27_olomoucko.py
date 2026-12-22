"""Train cards of Olomoucko, okres Olomouc (22 Dec 2026): M2, M2 Šternberk, M20, M4 Senice, M4 Drahanovice, M41, M41 Senice, M5,
R13, R13 Sp. Shared part: jr27_olk.py. Notes: jr27_notes/olomoucko.md."""
import jr27_olk as k
from jr27_olk import AUTO, LEAVE, base

OL, PR, UN, ST, SU = 'Olomouc hl. n.', 'Přerov', 'Uničov', 'Šternberk', 'Šumperk'
VY, NE, KO, IV = 'Vyškov na Moravě', 'Nezamyslice', 'Kojetín', 'Ivanovice na Hané'
SE, DR, CE, PV, KS, LP, LM = 'Senice na Hané', 'Drahanovice', 'Červenka', 'Prostějov hl. n.', 'Kostelec na Hané', 'Litovel předměstí', 'Litovel město'
HL, HV, MB = 'Hlubočky', 'Hrubá Voda', 'Moravský Beroun'
SM, BR, BN = 'Staré Město u Uherského Hradiště', 'Břeclav', 'Brno hl. n.'
A_M2 = 'Olomouc – Uničov – Šumperk and Olomouc – Přerov'
A_M4 = 'Olomouc – Senice na Hané – Drahanovice / Prostějov / Červenka'
A_M5 = 'Olomouc – Hrubá Voda – Moravský Beroun'
A_R13 = 'Olomouc – Přerov – Staré Město – Brno'
S2 = '2 at 5178,2610'  # Šternberk, the passenger track 2
RP2 = 'ČD 640.2 RegioPanter, three cars: 640.2 + 642.2 + 641.2'
CAR848 = 'ČD 848, one car: 848 front + 848 power + 848 rear'


def _m2(wd):
    """the real M2 trains Uničov (Šumperk) – Přerov and back"""
    out = [r['num'] for r in wd if r['svc'] == '7102' and r['stops'][-1]['name'] == PR and UN in [q['name'] for q in r['stops']]]
    back = [r['num'] for r in wd if r['svc'] == '7102' and r['stops'][0]['name'] == PR and UN in [q['name'] for q in r['stops']]]
    return [(UN, PR, ' '.join(out)), (PR, UN, ' '.join(back))]


_b, _w = k._load()


def line_m2(built=False):
    """M2 Uničov – Přerov. JR2027 splits the M2 at Přerov: Os 3826 comes in at 13:52:30, Os 23826 to Vyškov leaves at 13:52:00 (Os 3822 / 23822: 11:55 / 11:52), so
    no unit runs through; the other half is M2 Vyškov (Přerovsko). From Olomouc it leaves at L:34 and S:31: R18 leaves at L:31."""
    A = ST if built else UN
    back = {'cut': ('3837', PR, ST)} if built else '3837'
    L = {
        'id': 'lm2-built' if built else 'lm2', 'name': 'M2 (built part)' if built else 'M2', 'area': A_M2, 'svc': 'none', 'every': 60, 'min_turn': 5,
        'legs': [{'cut': ('3828', ST, PR)} if built else '3828', back], 'terminal': [A, PR], 'real_nums': [] if built else _m2(_w), 'wait_points': {},
        'entry_every': {(OL, f'towards {PR}'): (120, 34, [91], 'L:34, S:31'), (PR, f'towards {A}'): (120, 0, [62], 'L:00, S:02')},
        'tracks': {(OL, 'Grygov'): '8', (OL, 'Hlušovice'): '10', (PR, 'Rokytnice u Přerova'): '8 at 5301,2998', (ST, 'Štarnov'): S2},
        'stay': {(OL, f'towards {PR}'): 'arrives :26, 5 or 8 min', (OL, f'towards {A}'): 'arrives L:19 or S:21, 13 or 11 min'},
    }
    same = ['Two entries are every 120: Olomouc towards Přerov, offset 34, also at 91 (in odd hours it leaves 3 min later, behind R18), and Přerov, offset 0, also at 62. The others are every 60.',
            f'At Přerov passengers change to M2 Vyškov (Přerovsko; towards Nezamyslice and Vyškov at :52). In reality the L:34 from Olomouc comes in just after the Vyškov train has left. In 2026 the trains ran through, as your two lines do; since 13 December 2026 nearly every daytime train starts or ends at Přerov because of the works Přerov – Kojetín.']
    tr = 'Tracks: Olomouc 8 towards Přerov, 10 back; Přerov 8 at 5301,2998 (R8 is there at :32 – :34).'
    if built:
        L.update({'cut_at': [ST], 'temporary': 'built part', 'same_vehicles_as': 'M2'})
        L['notes'] = ['The part you have: Šternberk – Olomouc – Přerov every hour, on the minutes of the full line: from Šternberk at :11, from Přerov at L:00 and S:02.', *same,
                      'Turns: 24 min at Šternberk, 10 min at Přerov. Two trains, as you have.', tr[:-1] + '; Šternberk 2 at 5178,2610.', f'Vehicles: {RP2}, as in the save.',
                      'Leave up to: 30 min at the two entries every 120, automatic elsewhere.']
        L['game'] = {'line': 2444, 'waypoints_out': [21], 'first': 'Type it together with M2 Vyškov (Přerovsko, your Os290/1), with the game paused. M2 Šternberk comes after.'}
    else:
        L['notes'] = ['Every hour from Uničov at :53 and from Přerov at L:00 and S:02.', *same,
                      'Turns: 48 min at Uničov, 10 min at Přerov (real 8 – 12 min).',
                      'Some real trains start at Šumperk or run on to it (Uničov 13:06, Šumperk 14:23 and 18:23 to 21:06). In the game M20 has Uničov – Šumperk, with all the stops, every hour.',
                      'It crosses the other M2 trains at Újezd u Uničova and Bohuňovice (about 1 min, no timetable there).',
                      'To build: Šternberk – Uničov (Babice u Šternberka, Mladějovice, Újezd u Uničova, Uničov zastávka, Uničov), with two tracks at Újezd u Uničova.',
                      tr, f'Vehicles: {RP2} (2026 formation).', 'Leave up to: 30 min at the two entries every 120, automatic elsewhere.']
    return L


ROUND5 = ['3563', '3558', '3557', '3560', '3559', '3562', '3557', '3560']  # out in an even hour it waits 2 min at Velká Bystřice for R27
LINES = [
    line_m2(),
    line_m2(built=True),
    {
        'id': 'lm2s', 'name': 'M2 Šternberk', 'area': A_M2, 'svc': '7102', 'every': 60, 'min_turn': 5, 'terminal': [OL, ST],
        'rep_out': '13715', 'rep_in': '13714', 'wait_points': {}, 'tracks': {(OL, 'Hlušovice'): '8', (ST, 'Štarnov'): S2, ('Bohuňovice', 'Štarnov'): '2', ('Bohuňovice', 'Hlušovice'): '2'},
        'notes': ['Every hour from Olomouc at :10 and from Šternberk at :33, as in reality from 13:10 to 19:33. With M2, Olomouc – Šternberk has two trains an hour.',
                  'Turns: 8 min at Šternberk, 22 min at Olomouc.',
                  'Tracks: Olomouc 8 (M2 to Přerov uses it at :26 – :34), Šternberk 2 at 5178,2610 (M2 stands there at :47 – :11), Bohuňovice 2, where it crosses M2 each way (M2 stays on 1; about 1 min, no timetable there).',
                  f'Vehicles: {RP2} (2026 formation).', AUTO],
        'game': {'new': 'a new line; the track and all its stations are there. Type M2 and M2 Vyškov (Přerovsko) first: until then their trains stand on Šternberk 2. Trains: one new 640.2.', 'type_it': True},
    },
    {
        'id': 'lm20', 'name': 'M20', 'area': A_M2, 'svc': '7120', 'every': 60, 'min_turn': 5, 'cat': 'Sp', 'terminal': [OL, SU],
        'rep_out': '3635', 'rep_in': '3636', 'wait_points': {}, 'tracks': {(OL, ST): '10', (SU, 'Nový Malín'): '5'},
        'notes': ['Sp every hour from Olomouc at :02 and from Šumperk at :00. It runs non-stop Olomouc – Šternberk – Uničov and calls everywhere Uničov – Šumperk.',
                  'The real Sp run from Olomouc 14:02 – 18:02 and from Šumperk at 13:06 and 15:00 – 17:00; the other hours to and from Šumperk are M2 trains.',
                  'Back from Šumperk it also stops at Uničov zastávka, Újezd u Uničova and Mladějovice. Two of the five real trains to Šumperk stop at Uničov zastávka too.',
                  'Turns: 8 min at Šumperk, 6 min at Olomouc.',
                  'To build: Šternberk – Uničov – Šumperk (Troubelice střed, Troubelice zastávka, Nová Hradečná, Libina, Hrabišín, Nový Malín). The M20 trains cross at :26 between Uničov and Troubelice střed, where the old station Troubelice has a second track; they cross M2 at Šternberk (2 min, no timetable there). No built part: Olomouc – Šternberk is M2 Šternberk.',
                  'Libina – Šumperk is in okres Šumperk.',
                  'Tracks: Olomouc 10, Šumperk 5.',
                  f'Vehicles: {RP2} (2026 formation).', AUTO],
    },
    {
        'id': 'lm4s', 'name': 'M4 Senice', 'area': A_M4, 'svc': '7104', 'every': 120, 'min_turn': 5, 'terminal': [OL, SE],
        'rep_out': '14025', 'rep_in': '14028', 'wait_points': {}, 'tracks': {(OL, 'Olomouc-Smetanovy sady'): '3 at 5169,2815', (SE, 'Příkazy'): '1', ('Příkazy', 'Skrbeň'): '2'},
        'notes': ['Every 2 h from Olomouc at S:33 and from Senice na Hané at L:50. M4 Drahanovice runs the other hours, so Olomouc has a train every hour at :33.',
                  'Turns: 45 min at Senice na Hané, 7 min at Olomouc. One train.',
                  'It crosses M4 Drahanovice at Příkazy (:56 – :01), so towards Olomouc it needs track 2 there.',
                  'Tracks: Senice na Hané 1, Příkazy 2 towards Olomouc.',
                  f'Vehicles: {CAR848}, as in the save.', LEAVE],
        'game': {'line': 2622},
    },
    {
        'id': 'lm4d', 'name': 'M4 Drahanovice', 'area': A_M4, 'svc': '7104', 'every': 120, 'min_turn': 5, 'terminal': [OL, DR],
        'rep_out': '14023', 'rep_in': '14026', 'wait_points': {('in', SE): 'timing point you have in the game'},
        'tracks': {(OL, 'Olomouc-Smetanovy sady'): '3 at 5169,2815', (SE, 'Příkazy'): '2', (SE, 'Náměšť na Hané'): '2', ('Příkazy', 'Skrbeň'): '2'},
        'notes': ['Every 2 h from Olomouc at L:33 and from Drahanovice at S:41, through Senice na Hané.',
                  'The real 12:33 and 13:33 from Olomouc wait 22 min at Senice before they go on to Drahanovice (13:27, 14:27); in the game every train goes on at once.',
                  'It crosses M4 Senice at Příkazy (:56 – :01), so towards Olomouc it needs track 2 there.',
                  'Turns: 26 min at Drahanovice, 7 min at Olomouc. One train.',
                  f'Vehicles: {CAR848}, as in the save.', LEAVE],
        'game': {'line': 1447},
    },
    {
        'id': 'lm41', 'name': 'M41', 'area': A_M4, 'svc': '7141', 'every': 120, 'terminal': [PV, CE],
        'rep_out': '13818', 'rep_in': '13817', 'wait_points': {('out', LP): 'crossing with M41 Senice'},
        'tracks': {(SE, 'Senice na Hané zastávka'): '2', (SE, 'Náměšť na Hané'): '3', (PV, 'Prostějov místní nádraží'): '1s', (CE, 'Červenka zastávka'): '6'},
        'notes': ['Every 2 h from Prostějov at S:26 and from Červenka at S:13.',
                  'It is single track: the two trains cross at Senice na Hané, where the one to Prostějov waits 21 min. At Kostelec na Hané that one waits 16 min more, until M44 from Dzbel has gone ahead.',
                  'Turns: 38 min at Červenka, 23 min at Prostějov.',
                  'To build: Senice na Hané – Červenka (Senice na Hané zastávka, Odrlice, Cholina, Myslechovice, Litovel předměstí, Litovel město, Litovel, Červenka zastávka), with two tracks at Litovel předměstí.',
                  'Tracks: Senice na Hané 2 towards Červenka, 3 towards Prostějov (M4 Senice stands on 1).',
                  'Vehicles: one ČD 810 (2026 formation), as in the save.', LEAVE],
    },
    {
        'id': 'lm41-built', 'name': 'M41 (built part)', 'area': A_M4, 'svc': 'none', 'every': 120, 'turns': [1, 10], 'terminal': [PV, SE],
        'legs': [{'cut': ('13818', PV, SE)}, {'cut': ('13817', SE, PV)}], 'cut_at': [SE], 'temporary': 'built part', 'real_nums': [],
        'same_vehicles_as': 'M41', 'wait_points': {}, 'tracks': {(SE, 'Náměšť na Hané'): '3', (PV, 'Prostějov místní nádraží'): '1s'},
        'notes': ['The part you have: Prostějov – Senice na Hané, on the minutes of the full line: from Prostějov at S:26, from Senice at L:07.',
                  'It turns in 2 min at Senice na Hané (in :05, out :07), so one train is enough. The full line needs two.',
                  'Tracks: Senice na Hané 3, because M4 Senice stands on 1 at that time and M4 Drahanovice passes on 2.',
                  'Vehicles: one ČD 810, as in the save.', LEAVE],
        'game': {'line': 1451, 'trains': 'trains 2 → 1: send one 810 to the depot (it comes back for the full line)'},
    },
    {
        'id': 'lm41s', 'name': 'M41 Senice', 'area': A_M4, 'svc': ['7141', '7142'], 'every': 120, 'terminal': [SE, CE],
        'rep_out': '13816', 'rep_in': '13815', 'wait_points': {},
        'extra_real': {'out': ['13844', '13846', '13848', '13858', '13860', '13862'], 'in': ['13845', '13847', '13849', '13857', '13859', '13861']},
        'tracks': {(SE, 'Senice na Hané zastávka'): '3', (CE, 'Červenka zastávka'): '5'},
        'notes': ['Every 2 h from Senice na Hané at S:11 and from Červenka at L:13, between the M41 trains, so Senice na Hané – Červenka has a train every hour, as in reality from 13 to 17 h.',
                  'Before and after that the real train of these hours only runs Litovel předměstí – Červenka (M42: 12:36, 17:13, 18:36, 19:13 and more). In the game it goes on to Senice.',
                  'Turns: 28 min at Červenka, 25 min at Senice na Hané. One train.',
                  'To build with M41.', 'Tracks: Senice na Hané 3.',
                  'Vehicles: one ČD 810 (2026 formation).', LEAVE],
    },
    {  # every 240, one round of four to Moravský Beroun (owner, 22 Dec); his two lines stay in the save as a backup
        'id': 'lm5', 'name': 'M5', 'area': A_M5, 'svc': '7105', 'every': 240, 'step': 60, 'circuit': True, 'B': f'{MB} / {HV}', 'terminal': [OL, HV, MB], 'like': (1552, 1553),
        'legs': ROUND5, 'turns': [5, 10, 60, 10, 60, 10, 60, 10],
        'real_nums': [(OL, MB, '3531 3533 3529 3563 3565 3567'), (MB, OL, '3530 3534 3538 3558 3564 3566'),
                      (OL, HV, '3539 3541 3543 3545 3547 3549 3551 3553 3555 3557 3559 3561'), (HV, OL, '3540 3542 3544 3546 3548 3550 3552 3554 3556 3560 3562')],
        'wait_points': {('3563', HL): 'crossing with the train to Olomouc', ('3558', HL): 'crossing with the train to Hrubá Voda',
                        ('3557', HL): 'crossing with the train to Olomouc', ('3560', HL): 'crossing with the train from Olomouc',
                        ('3559', HL): 'crossing with the train to Olomouc', ('3562', HL): 'crossing with the train from Olomouc'},
        'stations': f'{OL} – Bystrovany – Velká Bystřice – Velká Bystřice zastávka – Hlubočky-Mariánské Údolí – Hlubočky zastávka – {HL} – Hrubá Voda zastávka – {HV} – '
                    f'Hrubá Voda-Smilov – Jívová – Domašov nad Bystřicí – {MB} and back; then {OL} – {HV} and back, three times, all stops; and again.',
        'tracks': {(OL, 'Bystrovany'): '12', (HV, 'Hrubá Voda-Smilov'): '2', (HV, 'Hrubá Voda zastávka', 1): '2', (HV, 'Hrubá Voda zastávka', 3): '1',
                   (HV, 'Hrubá Voda zastávka', 5): '3', (HV, 'Hrubá Voda zastávka', 7): '1', (HL, 'Hrubá Voda zastávka'): '2 at 5268,2723', (HL, 'Hlubočky zastávka'): '1 at 5269,2722',
                   (MB, 'Domašov nad Bystřicí'): '1 at 5281,2515'},
        'notes': ['Olomouc every hour at :36: one train in four to Moravský Beroun (14:36, 18:36), the others to Hrubá Voda. Back from Hrubá Voda every hour at :51, from Moravský Beroun at 12:30, 16:30 and 20:30.',
                  'One line of four rounds with three trains, as many as the real afternoon has.',
                  'To and from Moravský Beroun the 18:36 and the 16:30 are the real trains; the real 14:09 runs at 14:36 here and the 20:20 at 20:30. The 12:30 back does not run in reality. The real 20:36 to Moravský Beroun ends at Hrubá Voda here, and the real 22:05 from Moravský Beroun has no train here.',
                  'The real 14:36 to Hrubá Voda is the same train here as the 14:36 to Moravský Beroun. Between 12:00 and 20:00, of the trains to and from Hrubá Voda only the 19:36 out and the 19:51 back do not run in reality.',
                  'Single track: the trains cross at Hlubočky every hour at :58 – :00. R27 crosses them at Velká Bystřice (S:45 and L:13, 1 – 2 min, no timetable there).',
                  'Turns: 14 min at Olomouc each time (R27 needs track 12 in between), 1 h 2 min at Moravský Beroun, 1 h 44 min at Hrubá Voda.',
                  'Tracks: Hrubá Voda 1, 3 and 1 for the trains that turn there, 2 for the one that goes through; Hlubočky 2 going out and 1 (at 5269,2722) coming back; Olomouc 12.',
                  f'Vehicles: {CAR848}, as in the save.', LEAVE],
        'game': {'new': 'a new line; the track and all its stations are there. Your Os310/3 [M5] Olomouc hl.n. - Moravský Beroun and Os310/4 [M5] Olomouc hl.n. - Hrubá Voda stay as they are, without trains, as a backup.', 'type_it': True,
                 'after': 'Trains: two 848 from Os310/3 and one from Os310/4. First start: send them from Olomouc one hour apart, the first on entry 1 shortly before 14:36 or 18:36, the second on entry 57, the third on entry 41, each only after the one before has left; put on the line all at once, a train can stand for hours.'},
    },
    {
        'id': 'lr13', 'name': 'R13', 'area': A_R13, 'svc': '13', 'every': 120, 'real_cat': 'R', 'cat': 'R', 'terminal': [OL],
        'rep_out': '808', 'rep_in': '811',
        'wait_points': {('out', SM): 'timing point you have in the game', ('in', SM): 'timing point you have in the game', ('in', BR): 'timing point you have in the game'},
        'tracks': {(OL, PR): '6'},
        'notes': ['Every 2 h from Olomouc at L:05 and from Brno hl. n. at S:36, through Přerov, Staré Město u Uherského Hradiště and Břeclav. R13 Sp has Olomouc – Staré Město in the other hours.',
                  'Turns: 13 min at Olomouc, 1 h 13 min at Brno. Your run to Brno odstavné nádraží in between stays as it is.',
                  'R13 Staré Město (Brno – Břeclav – Staré Město, the other hours) is on Břeclavsko · Hodonínsko.',
                  'Vehicles: ČD 660.1 InterPanter, five cars: 660.1 + 662.1 + 064.1 + 662.2 + 661.1, as in the save.', LEAVE],
        'game': {'line': 707, 'keep': ['Brno - odstavné nádraží', 11]},
    },
    {
        'id': 'lr13sp', 'name': 'R13 Sp', 'area': A_R13, 'svc': '13', 'every': 120, 'real_cat': 'Sp', 'cat': 'Sp', 'min_turn': 5, 'terminal': [SM],
        'rep_out': '2026', 'rep_in': '2027', 'wait_points': {}, 'tracks': {(OL, PR): '6'},
        'notes': ['Sp every 2 h from Olomouc at S:05 and from Staré Město u Uherského Hradiště at L:01, between the R13 trains.',
                  'In reality two trains each way in the afternoon (Olomouc 14:05 and 16:05, Staré Město 15:01 and 17:01), one in the morning (Staré Město 8:40), and two that only go to Otrokovice.',
                  'Turns: 7 min at Staré Město, 13 min at Olomouc. Your run to Olomouc odstavy sever in between stays as it is.',
                  'Vehicles: ČD 640 RegioPanter, three cars: 640 + 642 + 641, as in the save.', LEAVE],
        'game': {'line': 434, 'first': 'M7 (Přerovsko) comes first: it takes your Os280/1 off track 6 at Olomouc.', 'keep': ['Olomouc - odstavy sever', 9]},
    },
]
LEFT_OUT = {
    'M2: early and late short trains (Olomouc – Přerov, Olomouc – Uničov, Újezd u Uničova and Bohuňovice – Olomouc)': '3860 3864 3855 13701 13705 3649 13704 3646 3642 13702 13706',
    'M2: early and late trains between Olomouc, Uničov and Šumperk, and Šumperk 21:06 – Nezamyslice': '3643 3647 3641 3648 3846',
    'M20: the Sp that start or end at Uničov, Újezd u Uničova or Bohuňovice, and Nezamyslice 6:25 – Olomouc': '3621 3627 3625 3629 3623 3632 3640 2444',
    'M42: Litovel předměstí 5:55 – Červenka, Červenka 5:38 – Litovel předměstí, and the late pair Červenka – Litovel město': '13840 13843 13863 13864',
    'M4: Senice na Hané 13:27 and 14:27 – Drahanovice (the 12:33 and 13:33 from Olomouc going on) and Olomouc 3:57 – Prostějov': '14067 14069 14001',
    'M41: Prostějov 20:09 – Senice na Hané and Senice 21:07 – Prostějov': '13822 13823',
    'M5: early and late Olomouc – Hlubočky trains': '3532 3536 3568 3535 3537 3569',
    'R13: Břeclav 5:24 – Olomouc and Olomouc 21:05 – Břeclav; Sp Otrokovice 7:18 – Olomouc, Olomouc 12:05 and 6:31 – Otrokovice; Sp Staré Město 3:12 – Přerov': '801 800 2022 2021 2020 1653',
}
NOT_MODELLED = [
    '<b>M2:</b> the early and late short trains Olomouc – Přerov, Olomouc – Uničov, Újezd u Uničova and Bohuňovice – Olomouc. The part to Šumperk of the M2 trains that run through is on M20.',
    '<b>M20:</b> the Sp that start or end at Uničov, Újezd u Uničova or Bohuňovice (13:02 from Olomouc, 14:30 and 18:30 from Uničov among them), and Nezamyslice 6:25 – Olomouc. M2 serves their stops.',
    '<b>M42 Červenka – Litovel předměstí:</b> its trains are in the slots of M41 Senice. At weekends from April to October some run on to Mladeč.',
    '<b>M4:</b> Olomouc 3:57 – Prostějov.',
    '<b>M41:</b> Prostějov 20:09 – Senice na Hané and Senice 21:07 – Prostějov.',
    '<b>M5:</b> the early and late trains Olomouc – Hlubočky.',
    '<b>R13:</b> Břeclav 5:24 – Olomouc, Olomouc 21:05 – Břeclav, Otrokovice 7:18 – Olomouc, Olomouc 6:31 and 12:05 – Otrokovice, Staré Město 3:12 – Přerov.',
]
SHARED = {
    A_M2: ['From Olomouc towards Šternberk: :02 M20 (Sp), :10 M2 Šternberk, :32 M2. From Olomouc to Přerov M2 at L:34 and S:31. M2 Přerov – Nezamyslice / Vyškov is on Přerovsko.'],
    A_M4: ['From Olomouc every hour at :33, to Senice na Hané and Drahanovice in turn. At Senice na Hané: M4 Senice stands on track 1, M4 Drahanovice and M41 to Červenka on 2, M41 to Prostějov and M41 Senice on 3.'],
    A_M5: ['M5 shares the line with R27 (Bruntálsko). They cross at Velká Bystřice: R27 to Olomouc at S:45, R27 to Ostrava at L:13.'],
    A_R13: ['Olomouc – Přerov – Staré Město has a train every hour: R13 at L:05, R13 Sp at S:05. R18 runs there too.'],
}
INV = {'7102', '7120', '7104', '7141', '7142', '7105', '13'}
GONE = {'lm2n': 'its trains are on lm2 (M2) and lm2v (M2 Vyškov, Přerovsko)', 'lm2n-built': 'now lm2-built (M2)', 'lm2v': 'now on Přerovsko, Přerov – Vyškov / Nezamyslice only', 'lm2v-built': 'now on Přerovsko, without a built part', 'lm5h': 'its trains are on lm5 (M5)', 'lm5b': 'its trains are on lm5 (M5)'}
DELETE = {1477: 'Os307/3 Červenka - Litovel předměstí is empty (no stops, no trains): delete it; M41 Senice serves Litovel předměstí.'}

TO_CHECK = [
    '<b>M5 Moravský Beroun, 12 – 20 h:</b> 2 trains out and 2 back (14:36, 18:36; 12:30, 16:30). In reality 2 out and 1 back (14:09, 18:36; 16:30).',
]
WORKS = ('<b>Works in 2027.</b> Olomouc – Blatec is closed from 11 August to 30 November, with buses: M1, M10 Prostějov and R12 (on the pages of Šumpersko · Jesenicko, Prostějovsko and Zábřežsko · Mohelnicko). '
         'Beyond Moravský Beroun, Dětřichov nad Bystřicí – Valšov is closed from 19 April to 30 July: R27 (Bruntálsko), not M5. The cards show the regular timetable.')

if __name__ == '__main__':
    import jr27_olomoucko as me
    k.main(me, 'olomoucko')

"""Train cards of Uherskohradišťsko (22 Dec 2026): S5, S5 Bojkovice, S5 Uherský Brod, Sp5, S53, S6 Uherské Hradiště (S96 in the save). R18 and R18 Luhačovice (Trains: long distance, r18 and
r18l) are shown on this page as they are. Shared part and how to build: jr27_zlinsko.py. Notes: jr27_notes/slovacko.md."""
import jr27_zlinsko as z

base = z.base
SM, UH, UB, BO, BM, BY = 'Staré Město u Uherského Hradiště', 'Uherské Hradiště', 'Uherský Brod', z.BO, z.BM, 'Bylnice'
UJ, LU, VE, ON, NE = 'Újezdec u Luhačovic', 'Luhačovice', 'Veselí nad Moravou', 'Ostrožská Nová Ves', 'Nezdenice'
A_S5, A_S53, A_S6 = 'Staré Město – Uherský Brod – Bylnice', 'Uherský Brod – Luhačovice', 'Uherské Hradiště – Veselí nad Moravou'
S6U = 'S6 Uherské Hradiště'
LEAVE = 'Leave up to: 30 min on every timed entry.'
S5B, S5U = 'S5 Bojkovice', 'S5 Uherský Brod'
HA = 'Havřice'
YOURS = 'timing point you have in the game'
VEH = f"Vehicles: ARRIVA 848, one unit of three cars (2026 formation; {z.OBJ['848']})"

LINES = [
    {
        'id': 'z-s5', 'name': 'S5', 'area': A_S5, 'svc': '7205', 'every': 120,
        'rep_out': '4311', 'rep_in': '4314', 'turns': [7, 10], 'terminal': [SM, BY],
        'extra_real': {'out': ['4305'], 'in': ['4316']},
        'tracks': {(SM, UH): '5', (UB, UJ): '2', (UB, HA): '3', (UH, SM): '2', (BO, 'Záhorovice'): '3', (BY, 'Popov'): '4'},
        'wait_points': {('out', UB): 'crossing with the train to Staré Město', ('in', BO): 'crossing with Sp5 to Bylnice'},
        'notes': [
            'Every 2 h from Staré Město at S:09 and from Bylnice at S:00. The real 12:00 and 16:12 from Staré Město leave Uherské Hradiště at S:29 like the 14:09.',
            f'Single track. It waits 14 min at Uherské Hradiště, crosses the train the other way at Uherský Brod (4 min out, 14 min back) and waits 8 min at Újezdec u Luhačovic for R18 to Luhačovice. Going back it meets Sp5 at Bojkovice.',
            'The real 12:00 and 16:00 from Bylnice leave Uherský Brod 3 min earlier; the 16:00 ends at Uherské Hradiště.',
            'Turns: 7 min at Bylnice (real), 30 min at Staré Město.',
            'Tracks: Staré Město 5, Uherské Hradiště 2 towards Staré Město, Uherský Brod 2 out and 3 back, Bojkovice 3 back, Bylnice 4 (your sign N3).',
            VEH + ', as in the save.', LEAVE],
        'game': {'line': 1911},
    },
    {
        'id': 'z-s5b', 'name': S5B, 'area': A_S5, 'svc': 'none', 'every': 120, 'B': f'{BO} / {BM}',
        'legs': ['4343', 'S5B empty', 'S5B back'], 'turns': [0, 0, 10], 'terminal': [SM],
        'real_nums': [(SM, BO, '4335 4337 4339 4341 4343 4345 4347 4349 4351 4353'), (BM, SM, '4304 4330 4332 4336 4338 4340 4342 4344 4346 4348 4350')],
        'tracks': {(SM, UH): '6', (UB, UJ): '1', (UH, SM): '2'},
        'stay': {(BO, f'towards {BM}'): 'everyone gets off, {}', (BM, f'towards {SM}'): 'picks up only, arrives empty :27, 3 min'},
        'wait_points': {('4343', UH): YOURS, ('4343', UB): YOURS, ('4344', UB): YOURS},
        'notes': [
            'Every 2 h from Staré Město at L:39 to Bojkovice, and back from Bojkovice město at L:30, between the S5 trains to Bylnice.',
            'At Bojkovice everyone gets off (All off) and the train waits there; then it runs empty to Bojkovice město and only picks up there (Only load), as your line does. Bojkovice město is a halt on the line to Bylnice, where a train must not stand for long.',
            'Turns: 58 min at Bojkovice, 1 h 14 min at Staré Město.',
            'Real trains: the 13:36, 15:39 and 17:39 end at Bojkovice, the 11:35 at Bojkovice město; back they start at Bojkovice město at 13:31 and 15:30 and at Bojkovice at 17:30.',
            'Tracks: Staré Město 6, Uherské Hradiště 2 towards Staré Město, Bojkovice 1.',
            VEH + '.', LEAVE],
        'game': {'line': 2626, 'waypoints_out': [8], 'after': 'Entry 8 lies just outside the platform at Uherský Brod, so the train did not stop there.'},
    },
    {
        'id': 'z-s5u', 'name': S5U, 'area': A_S5, 'svc': 'none', 'every': 120,
        'legs': ['4363', {'cut': ('4362', BM, UB)}], 'turns': [5, 10], 'terminal': [UB, BM],
        'real_nums': [(UB, BM, '4363 4367'), (BM, UB, '4362')],
        'tracks': {(UB, UJ): '3', (UJ, 'Šumice'): '2', (NE, 'Záhorovice'): '2', (NE, 'Šumice'): '2', (BO, BM): '2', (BO, 'Záhorovice'): '2'},
        'wait_points': {('4363', NE): 'crossing with S5 to Staré Město'},
        'notes': [
            f'The afternoon extra between S5 and {S5B}: every 2 h from Uherský Brod at S:29 to Bojkovice město, and back at L:01. One train.',
            'Real trains: Uherský Brod 14:29 and 16:30, Bojkovice město 15:01. The 15:01 runs on to Staré Město (15:52); in the game it ends at Uherský Brod.',
            'With it the halts between Uherský Brod and Bojkovice have three trains in 2 h, about as many as in reality.',
            'It crosses S5 at Nezdenice both ways. It stands 8 min at the halt Bojkovice město (:53 – :01), when no other train passes.',
            'Turns: 8 min at Bojkovice město (real), 1 h 7 min at Uherský Brod.',
            'Tracks: Uherský Brod 3, Nezdenice and Bojkovice 2 both ways.',
            VEH + '.', LEAVE],
        'game': {'new': 'a new line, one train.', 'type_it': True},
    },
    {
        'id': 'z-sp5', 'name': 'Sp5', 'area': A_S5, 'svc': '7250', 'every': 120, 'cat': 'Sp',
        'rep_out': '1285', 'rep_in': '1284', 'turns': [10, 5], 'terminal': [SM, BY],
        'tracks': {(SM, UH): '6', (UB, BO): '1', (UH, SM): '2'},
        'wait_points': {('out', UH): YOURS, ('out', UB): YOURS, ('in', UB): YOURS},
        'notes': [
            'Every 2 h from Staré Město at L:58 and from Bylnice at S:40. Real trains: 13:58, 15:58 and 18:00 from Staré Město; back only the 16:40, the other units return as S5.',
            'It stops at Uherské Hradiště, Uherský Brod and Bojkovice, and at every station beyond. It crosses S5 at Bojkovice.',
            'Turns: 1 h 27 min at Bylnice (real, 15:13 – 16:40), 6 min at Staré Město.',
            'On Fridays and at weekends some trains run on to Vlárský průsmyk; Monday to Thursday none does.',
            'Your Sp340/2 (R56, Sp5 Brno – Bojkovice) goes: see S6 Sp on Vyškovsko (R56 in your save). This line and S5 Bojkovice take its place here.',
            'Tracks: Staré Město 6 (S5 Bojkovice leaves it at L:39), Uherské Hradiště 2 towards Staré Město, Bylnice 3.',
            VEH + '.', LEAVE],
        'game': {'line': 1915, 'waypoints_out': [3], 'after': 'Entry 3 lies just outside the platform at Uherský Brod, so the train did not stop there.'},
    },
    {
        'id': 'z-s53', 'name': 'S53', 'area': A_S53, 'svc': '7253', 'every': 120,
        'rep_out': '14309', 'rep_in': '14310', 'terminal': [UB, LU],
        'tracks': {(UB, UJ): '2'},
        'wait_points': {},
        'notes': [
            'Every 2 h from Uherský Brod at S:04 and from Luhačovice at L:27. R18 Luhačovice runs the other hours, so Uherský Brod – Luhačovice has a train every hour.',
            f'Going out it waits 6 min at Újezdec u Luhačovic, where {S5B} catches up with it.',
            'Turns: 59 min at Luhačovice, 18 min at Uherský Brod. At Luhačovice R18 stands beside it (L:20 – S:29) on track 2.',
            'Tracks: Uherský Brod 2, Luhačovice 1.',
            VEH + '.', LEAVE],
        'game': {'line': 1913},
    },
    {
        # JR2027 code 7206 (S6, Zlínský kraj); S96 is only the name in the save. The S6 from Brno is code 6006 (Vyškovsko)
        'id': 'z-s96', 'name': S6U, 'area': A_S6, 'svc': 'none', 'every': 120, 'fold': True,
        'legs': ['12208', '12211', '12210', {'cut': ('12213', VE, UH)}], 'turns': [7, 5, 7, 5], 'terminal': [UH, VE],
        'real_nums': [(UH, VE, '12202 12206 12208 12210 12212 12214'), (VE, UH, '12201 12203 12205 12207 12209 12211 12213')],
        'tracks': {(UH, 'Kunovice zastávka'): '2', (ON, 'Uherský Ostroh'): '2', (ON, 'Ostrožská Nová Ves lázně'): '2', (VE, 'Veselí nad Moravou-Milokošť'): '3'},
        'wait_points': {('12208', ON): 'crossing with S6 Sp from Brno', ('12211', ON): 'crossing with S6 to Brno', ('12210', ON): 'crossing with S6 from Brno',
                        (f'12213 {VE} – {UH}', ON): 'crossing with S6 Sp to Brno'},
        'notes': [
            'Every hour from Veselí nad Moravou at :34; from Uherské Hradiště at L:00 and S:06 (the real 14:06, 15:00 and 16:06). One train.',
            'Single track. At Ostrožská Nová Ves it crosses S6 Brno – Uherské Hradiště or S6 Sp (R56 in your save) every time, so its minutes differ between odd and even hours: type them as Offset and Also at.',
            'The real trains run so from 13:34 to 16:55; the rest of the day they are few. The 16:34 from Veselí runs on to Staré Město (17:02).',
            'Turns: 7 and 14 min at Veselí nad Moravou, 5 and 12 min at Uherské Hradiště. At Veselí it turns on track 3.',
            'Your line starts at Staré Město; the real afternoon trains turn at Uherské Hradiště.',
            'Tracks: Uherské Hradiště 2, Ostrožská Nová Ves 2 both ways (the Brno trains, S6 and S6 Sp, use 1), Veselí nad Moravou 3.',
            f"Vehicles: ARRIVA 846, one unit of two cars (2026 formation; {z.OBJ['846']}).", LEAVE],
        'game': {'line': 1907, 'waypoints_out': [9], 'after': 'There is no track under entry 9 any more: a train sent there finds no way.'},
    },
]
LEFT_OUT = {
    'S5: short trains Uherské Hradiště – Staré Město – Kunovice (the unit of S6 from Brno)': '4132 4133 4134 4135 4136 4137 12234',
    'S5: Staré Město 14:58 – Pitín zastávka and Pitín zastávka 15:55 – Uherský Brod': '4364 4365',
    'S5: early and late trains outside the patterns': '4331 4352 4357 4359 4370 4381 4383',
    'Sp5: Staré Město 19:59 – Pitín zastávka and Bojkovice město 5:50 – Brno': '1289 1762',
    'S53: Luhačovice – Újezdec u Luhačovic and back, early': '14300 14301',
    'S6 Uherské Hradiště: trains from or to Staré Město, morning and evening': '12200 12204 12215 12230 12246 12249',
    'R18: single trains, early, late, to Otrokovice or Veselí nad Moravou': '858 880 881 885 892 895 2020',
}
NOT_MODELLED = [
    '<b>S5 Staré Město 14:58 – Pitín zastávka</b> and back <b>15:55 – Uherský Brod:</b> once a day. S5 Uherský Brod runs in these hours.',
    '<b>S5 Uherské Hradiště – Staré Město:</b> 14:51, 15:05, 16:50 and 17:03 are the unit of S6 from Brno in its stand; 6:30, 6:43 and 8:08 in the morning.',
    '<b>S5 early and late:</b> Staré Město 4:52 – Luhačovice and 6:00 – Uherský Brod, Uherský Brod 5:26 – Bylnice and 8:10 – Staré Město, Bojkovice 5:05 and 20:08 – Bylnice, Pitín 21:00 – Bojkovice.',
    '<b>Sp5:</b> Staré Město 19:59 – Pitín zastávka; Bojkovice město 5:50 – Brno, which comes back as the Brno 17:28 – Bojkovice (S6 Sp, Vyškovsko).',
    '<b>S53 Luhačovice 5:53 – Újezdec u Luhačovic</b> and back.',
    '<b>S6 Uherské Hradiště – Veselí nad Moravou:</b> Staré Město 4:31 and 8:00, Veselí 22:08 – Staré Město, and the runs Uherské Hradiště – Staré Město (4:40, 19:33, 19:46).',
    '<b>R18 single trains:</b> Praha 6:58 – Luhačovice, Olomouc 5:57 – Luhačovice and 6:31 – Otrokovice, Luhačovice 18:02 – Olomouc and 19:41 – Staré Město, Veselí nad Moravou 7:00 – Praha and Praha 16:44 – Veselí nad Moravou.',
    '<b>Bylnice – Vlárský průsmyk:</b> Fridays and weekends only. Your Os341/4 has no trains: nothing to type.',
    '<b>Other trains at Staré Město and Uherské Hradiště:</b> S6 Brno – Uherské Hradiště and S6 Sp on Vyškovsko, S9, R13 Staré Město and Ex4 on Břeclavsko · Hodonínsko, LE Bratislava on Brno-venkov, R13 Brno – Olomouc and R13 Sp Olomouc – Staré Město on Olomoucko.',
]
SHARED = {
    A_S5: [f'From Staré Město to Uherský Brod in 2 h: S5 at S:09, R18 Luhačovice at S:33, {S5B} at L:39, Sp5 at L:58. Into Staré Město: {S5B} at S:25, R18 Luhačovice at L:20, S5 at L:39, Sp5 at L:52.',
           f'{S5U} runs between them on Uherský Brod – Bojkovice město, out at S:29, back at L:22.',
           f'Tracks at Staré Město: S5 on 5, {S5B} and Sp5 on 6, S6 Sp on 7, R18 on 3.'],
    A_S53: ['Uherský Brod – Luhačovice: S53 at S:04, R18 Luhačovice at S:58; from Luhačovice S53 at L:27, R18 at S:29.'],
    A_S6: ['Uherské Hradiště – Veselí nad Moravou is shared with S6 and S6 Sp from Brno (Vyškovsko).'],
}
# R18 and R18 Luhačovice are cards of Trains: long distance (jr27_ld_r18.py), shown here as they are. The same values as that sheet's list, with the entry
# numbers of the save of 22 Dec 2026.
MOVED_CHANGES = {
    'r18': {'line': 'R18', 'text': 'In your save: R18/2 [R18] Praha-Vršovice - Staré Město u UH (5 trains). To type: entry 1, Praha odstavné nádraží: offset 94 → 93; '
            'entry 2, Praha-Vršovice (towards Staré Město): offset 107 → 108; entry 8, Pardubice hl. n. (towards Staré Město): offset 62 → 68; entry 19, Přerov (towards Praha): '
            'remove the timetable (every 120, offset 75); entry 24, Pardubice hl. n. (towards Praha): offset 60 → 56; entry 28, Praha hl. n. (towards Praha-Vršovice): set every 120, '
            'offset 9; entry 30, Praha-Vršovice (towards Praha odstavné nádraží): set every 120, offset 18.'},
    'r18l': {'line': 'R18 Luhačovice', 'text': 'In your save: R18/1 [R18] Praha-Vršovice - Luhačovice (6 trains). To type: entry 1, Praha odstavné nádraží: offset 94 → 93; entry 2, '
             'Praha-Vršovice (towards Luhačovice): offset 107 → 108; entry 8, Pardubice hl. n. (towards Luhačovice): offset 62 → 68; entry 20, Luhačovice: offset 91 → 89; entry 22, '
             'Uherský Brod (towards Praha): offset 117 → 116; entry 27, Přerov (towards Praha): remove the timetable (every 120, offset 75); entry 32, Pardubice hl. n. (towards Praha): '
             'offset 60 → 56; entry 36, Praha hl. n. (towards Praha-Vršovice): set every 120, offset 9; entry 38, Praha-Vršovice (towards Praha odstavné nádraží): set every 120, offset 18; '
             'Couple with R18: wait 15 → 10 min at entries 1 and 24 (Praha odstavné nádraží, Staré Město towards Praha).'},
}
INV = {'7205', '7250', '7253', '7206'}

if __name__ == '__main__':
    import jr27_slovacko as me
    z.main(me, 'slovacko')

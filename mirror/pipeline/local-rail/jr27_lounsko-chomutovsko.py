"""Train cards of Lounsko · Chomutovsko (23 Dec 2026): U12 to Osek město (its built part is the card on Trains: PID), U52, R25, U16, U2 shuttle. U51 is with the lines by
Teplice. Shared part, how to build and the checks: jr27_litomericko.py. Notes: jr27_notes/lounsko-chomutovsko.md."""
import jr27_litomericko as u

MO, OS, RA, LO, ZA, ZZ, PZ, CH, KP, KA, KL = ('Most', 'Osek město', 'Rakovník', 'Louny', 'Žatec', 'Žatec západ', 'Plzeň hl. n.', 'Chomutov', 'Kadaň-Prunéřov', 'Kadaň', 'Klášterec nad Ohří')
UH, LV, LB, HR, SV, LM = 'Ústí nad Labem hl. n.', 'Lovosice', 'Libochovice', 'Hřivice', 'Svojetín', 'Louny město'
A_126, A_52, A_160, A_K = 'Rakovník – Louny – Most – Osek město', 'Ústí nad Labem – Lovosice – Louny – Žatec', 'Most – Chomutov – Žatec – Plzeň', 'Kadaň – Kadaň-Prunéřov – Klášterec nad Ohří'
X, REV = 'crossing with the train the other way', 'the train turns round here'


def _legs(by, wd):
    # U12 all the way on the minutes of the built card (Os 6718 and 6711): to Osek město on with the minutes of Os 6720 (Most 19:00) an hour earlier
    by['U12 out'] = u.joined('6718 and 6720 from Most', by['6718'], u.part(by['6720'], MO, OS, -60))


u.MAKE.append(_legs)
# U12 as its card on Trains: PID has it: Louny towards Most gets its time (MOVED_CHANGES), the rest is so in the save
u.SAVE_ENT['548 typed'] = [dict(r, every_min='60', offset_min='22', min_loading_pct='0') if r['entry'] == '34' else dict(r) for r in u.SAVE_ENT['548']]
assert u.SAVE_ENT['548'][34]['stop'].startswith('Louny [') and u.SAVE_ENT['548'][34]['min_loading_pct'] == '100'
u.SAVE_LINES['548 typed'] = dict(u.SAVE_LINES['548'])
LINES = [
    {
        'id': 'u12', 'name': 'U12', 'area': A_126, 'svc': '4012', 'every': 60, 'terminal': [RA, OS],
        'legs': ['U12 out', '6711'], 'turns': [3, 10],
        'wait_points': {('out', LO): REV, ('in', LO): REV, ('out', MO): REV, ('in', MO): REV, ('out', SV): X, ('in', SV): X, ('out', HR): X, ('in', HR): X},
        'tracks': {(MO, 'Most-Kopisty'): '5'},
        'real_ends': {(RA, OS): [(RA, OS), (RA, MO), (MO, OS), (HR, OS), (HR, MO), (LM, OS), (LM, MO), ('Rakovník západ', LO)], (OS, RA): [(OS, RA), (MO, RA), (LO, RA), (OS, LM), (OS, LO), (MO, HR), (MO, LM)]},
        'notes': [
            'The whole line for when Most – Osek město is built: every hour Rakovník – Louny – Most – Osek město. Until then the built part stays, U12 Rakovník – Most.',
            'The same minutes as the built part; it goes on from Most at :00 and comes back at :57. 5 trains instead of 4.',
            'The real trains run to Osek město 6 times between 12:00 and 20:00 and back 5 times.',
            'Tracks at Most: 5 towards Osek město, 3 towards Rakovník as before. Both trains stand there at the same time.',
            'Turns: 4 min at Osek město (real), 25 min at Rakovník.',
            f"Vehicles: Die Länderbahn 654, one unit (2026 formation), as your four trains have ({u.OBJ['DLB 654']}).", u.AUTO],
        'game': {'line': '548 typed', 'first': 'Only when Most-Kopisty – Osek město and Solopysky are built: this list goes on top of the built part.'},
    },
    {
        'id': 'u52', 'name': 'U52', 'area': A_52, 'svc': '4052', 'every': 120, 'terminal': [UH, ZA],
        'rep_out': '1346', 'rep_in': '1351',
        'wait_points': {('out', LV): REV, ('in', LV): REV, ('out', LB): X, ('in', LB): X, ('out', LO): 'important station', ('in', LO): 'important station',
                        ('out', 'Lišany u Žatce'): 'crossing with U13 to Most', ('in', 'Lišany u Žatce'): 'crossing with U13 to Žatec'},
        'real_ends': {(UH, ZA): [(UH, ZA)], (ZA, UH): [(ZA, UH)]},
        'notes': [
            'Fast trains every 2 h: from Ústí nad Labem hl. n. at S:17 and from Žatec at S:04.',
            'Single track beyond Lovosice: the trains cross at Libochovice, U11 at Čížkovice and Radonice nad Ohří, U13 at Lišany u Žatce. Nobody stops at Radonice: it needs two tracks, and U52 and U11 each a waypoint on its own.',
            'Turns: 13 min at Žatec, 40 min at Ústí nad Labem.',
            f"Vehicles: GW Train Regio 845, one unit of two cars (2027 formation; {u.OBJ['845']}).", u.LEAVE],
        'game': {'new': 'the track Lovosice – Louny isn’t built. Louny – Žatec is: type the built part.'},
    },
    {
        'id': 'u52-built', 'name': 'U52 (built part)', 'area': A_52, 'svc': 'none', 'every': 120, 'terminal': [LO, ZA], 'temporary': 'built part', 'same_vehicles_as': 'U52',
        'legs': [{'cut': ('1346', LO, ZA)}, {'cut': ('1351', ZA, LO)}], 'turns': [10, 10],
        'wait_points': {('out', 'Lišany u Žatce'): 'crossing with U13 to Most', ('in', 'Lišany u Žatce'): 'crossing with U13 to Žatec'},
        'part_of': 'u52',
        'tracks': {(LO, 'Louny střed'): '3 at 1832,1628', ('Lišany u Žatce', ZA): '2 at 1660,1659', ('Lišany u Žatce', 'Postoloprty'): '2 at 1660,1659'},
        'notes': [
            'The part your track has: Louny – Postoloprty – Žatec every 2 h, from Louny at L:20 and from Žatec at S:04. One train.',
            'It crosses U13 at Lišany u Žatce both ways.',
            'Turns: 13 min at Žatec, 45 min at Louny.',
            f"Vehicles: GW Train Regio 845, one unit of two cars (2027 formation; {u.OBJ['845']}).", u.LEAVE],
        'game': {'line': 691, 'waypoints_out': [1, 7, 8, 9, 10, 12, 13]},
    },
    {
        'id': 'r25', 'name': 'R25', 'area': A_160, 'svc': '25', 'every': 120, 'terminal': [PZ, MO],
        'rep_out': '1088', 'rep_in': '1089',  # R 1089 passes Březno u Chomutova, as six of the eight do; all have the same minutes
        'wait_points': {('out', 'Žihle'): X, ('in', 'Žihle'): X, ('out', 'Plasy'): 'important station', ('in', 'Plasy'): 'important station', ('out', ZA): X + ', ' + REV, ('in', ZA): X + ', ' + REV, ('out', CH): 'important station', ('in', CH): 'important station'},
        'real_ends': {(PZ, MO): [(PZ, MO), ('Blatno u Jesenice', MO)], (MO, PZ): [(MO, PZ), (MO, 'Blatno u Jesenice')]},
        'notes': [
            'Every 2 h from Plzeň hl. n. at S:06 and from Most at L:10.',
            'Single track Plzeň – Chomutov: the trains cross at Žihle and at Žatec, P4 at Horní Bříza and Mladotice, and U14 at Droužkovice.',
            'Horní Bříza and Mladotice: P4 stops at the platform next to the station building, both ways. Give R25 a waypoint on the other track, both ways. At Plasy R25 uses the track the Plasy trains don’t stand on.',
            'With U14, Žatec – Chomutov has two trains every 2 h.',
            'Turns: 22 min at Most, 14 min at Plzeň.',
            f"Vehicles: GW Train Regio 845, one unit of two cars (2027 formation; {u.OBJ['845']}).", u.LEAVE],
        'works': 'Works: Správa železnic plans buses Plasy – Žihle from 31 August to 29 October 2027.',
        'game': {'new': 'the track Žatec – Blatno u Jesenice – Plzeň isn’t built. Most – Žatec is: type the built part.'},
    },
    {
        'id': 'r25-built', 'name': 'R25 (built part)', 'area': A_160, 'svc': 'none', 'every': 120, 'terminal': [ZA, MO], 'temporary': 'built part', 'same_vehicles_as': 'R25',
        'legs': [{'cut': ('1088', ZA, MO)}, {'cut': ('1089', MO, ZA)}], 'turns': [10, 2],
        'wait_points': {('out', CH): 'important station', ('in', CH): 'important station'},
        'part_of': 'r25',
        'notes': [
            'The part your track has: Most – Chomutov – Žatec every 2 h, from Most at L:10 and from Žatec at S:00. One train.',
            'It crosses U14 at Droužkovice at L:41 and S:16: trains towards Žatec take the second track there, trains towards Chomutov the first.',
            'It ends at Žatec, not Žatec západ, so one train is enough. U13 runs on to Žatec západ every hour.',
            'With U14, Žatec – Chomutov has two trains every 2 h.',
            'Turns: 3 min at Žatec, 22 min at Most.',
            f"Vehicles: GW Train Regio 845, one unit of two cars (2027 formation; {u.OBJ['845']}).", u.LEAVE],
        'game': {'line': 1593, 'waypoints_out': [1, 9, 10, 15, 16], 'waypoints_in': {14: 'waypoint 1429,1551 (the second track at Droužkovice)'}},
    },
    {
        'id': 'u16', 'name': 'U16', 'area': A_K, 'svc': '4016', 'every': 60, 'terminal': [KP, KA],
        'legs': ['17652', '17653'], 'turns': [5, 5], 'wait_points': {},
        'real_ends': {(KP, KA): [(KP, KA)], (KA, KP): [(KA, KP)]},
        'notes': [
            'Every hour from Kadaň-Prunéřov at :17 and from Kadaň at :33. One train.',
            'Turns: 9 min at Kadaň, 37 min at Kadaň-Prunéřov.',
            f"Vehicles: RegioJet 654, one unit (2027 formation; {u.OBJ['RJ 654']}).", u.AUTO],
        'game': {'new': 'the track beyond Chomutov towards Kadaň isn’t built.'},
    },
    {
        # a card of its own beside U16: ČD runs 28 of the 34 trains (carrier 1154), RegioJet ÚK all of U16 and three pairs here (5:47, 8:47, 12:47), when the ČD unit is away to Cheb
        'id': 'u2s', 'name': 'U2 shuttle', 'area': A_K, 'svc': '4002', 'every': 60, 'terminal': [KP, KL],
        'legs': ['17626', '17627'], 'turns': [5, 5], 'wait_points': {},
        'real_ends': {(KP, KL): [(KP, KL)], (KL, KP): [(KL, KP)]},
        'notes': [
            'Every hour from Kadaň-Prunéřov at :47 and from Klášterec nad Ohří at :04. One train.',
            'Turns: 11 min at Klášterec, 37 min at Kadaň-Prunéřov.',
            f"Vehicles: ČD 847 RegioFox, one unit of two cars (2027 formation; {u.OBJ['ČD 847']}).", u.AUTO],
        'game': {'text': 'Nothing to type yet: your line Os140/3 [U2] Kadaň-Prunéřov - Klášterec n/O is empty, and the track beyond Chomutov isn’t built.'},
    },
]
u.link_parts(LINES)
LEFT_OUT = {
    'S57 (Trains: PID): early trains to Praha and Kladno, and the trains Praha – Blatno u Jesenice and Praha – Bečov nad Teplou': '1565 1585 19703 1576 1590',
    'S40 Louny (Trains: PID): the early train Kralupy nad Vltavou 5:50 – Louny město': '9700',
    'U13 (Trains: PID): the first and the last train, only Žatec – Most': '6500 6531',
    'U14 (Trains: PID): trains on a part of the line': '16821 16823 16827 16820 16814 16813 16824',
    'U12: Louny 6:36 – Chomutov': '1390',
    'U2: Chomutov 3:39 – Klášterec nad Ohří and Klášterec 0:01 – Chomutov': '7070 7073',
}
NOT_MODELLED = [
    '<b>U14 on a part of the line:</b> Jirkov 10:01, 14:01 and 22:01 – Žatec, Žatec 5:00 and 13:23 – Jirkov, Žatec 15:34 – Lužná u Rakovníka, Chomutov 7:48 – Jirkov. Here every train runs the whole way.',
    '<b>U12 Louny 6:36 – Chomutov:</b> once a day.',
    '<b>R25 on Fridays:</b> Plzeň 20:06 – Most; and the 19:10 from Most runs to Plzeň, on the other days only to Blatno u Jesenice.',
    '<b>U2 to Karlovy Vary and Cheb:</b> comes with the Karlovarský kraj. Chomutov 3:39 – Klášterec nad Ohří and back 0:01 once a day.',
    '<b>S57 Rakovník – Blatno u Jesenice</b> is on Berounsko · Rakovnicko, <b>P4 Plzeň – Blatno u Jesenice</b> on Plzeň-sever · Rokycansko.',
]
SHARED = {
    A_126: ['Louny – Louny město also has U11 (Litoměřicko) every hour and U52 every 2 h; Obrnice – Most also has U13 every hour, Most U1, U5 and U51 (Teplicko · Mostecko).'],
    A_52: ['Čížkovice – Louny – Postoloprty also has U11 (Litoměřicko) every hour, Postoloprty – Žatec U13 every hour.'],
    A_160: ['Žatec – Chomutov: R25 at S:00 and U14 at L:23. Back from Chomutov: U14 at S:10 and R25 at L:36.', 'Most – Chomutov also has U1 every hour and U51 every 2 h (Teplicko · Mostecko).'],
    A_K: ['Kadaň-Prunéřov – Kadaň also has U1 every hour, Kadaň-Prunéřov – Klášterec nad Ohří U51 every 2 h (Teplicko · Mostecko), in reality R15 every 2 h too, and the trains to Karlovy Vary and Cheb.'],
}
FULL_OF = {'u12': 'p126'}  # the full line of a card of another sheet: drawn on that card (option full), no card of its own
INV = {'4012', '4052', '25', '4016', '4002'}
# closures of cards of Trains: PID: a section of the page, outside the cards, so that no built card changes for them
WORKS = ('<b>Works in 2027.</b> Buses run instead of the trains; the cards show the regular timetable. U12: Louny předměstí – Domoušice 2 – 27 July and Břvany – Bečov u Mostu 7 – 31 July. '
         'U14: Chomutov město – Jirkov 18 – 22 January and 24 May – 2 July, Lužná u Rakovníka – Měcholupy 4 September – 21 October. Správa železnic plans these; check the dates a month before.')
# the card U12 of Trains: PID (p126), shown here as the built part of U12
# U14 (p124): R25 meets it at Droužkovice, and both would take track 1 there
MOVED_CHANGES = {'p124': {'line': 'U14', 'text': 'Type this together with R25 (built part); until R25 runs, nothing changes. In your save: Os124/1 [U14] Lužná u/R - Jirkov (2 trains). To type: after entry 19 (Chomutov, towards Lužná '
                          'u Rakovníka) add: waypoint 1429,1551, the second track at Droužkovice. R25 passes there on the first track at S:16.'},
                 'p126': {'line': 'U12 (built part)', 'text': 'In your save: Os126 [U12] Osek město - Rakovník (4 trains). To type: entry 35, Louny (towards Most): set every 60, offset 22, minimum load 100 % → 0. '
                          'Without it the trains leave Louny for Most as soon as they come in.'}}

if __name__ == '__main__':
    import importlib
    u.main(importlib.import_module('jr27_lounsko-chomutovsko'), 'lounsko-chomutovsko')

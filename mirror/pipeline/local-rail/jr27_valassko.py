"""Train cards of Vsetínsko · Valašsko (22 Dec 2026): S2, S23, S42. Ex2 and Ex2 until 8 April (Trains: long distance, ld-ex2 and ld-ex2w) are shown on this
page as they are. Shared part and how to build: jr27_zlinsko.py. Notes: jr27_notes/valassko.md."""
import jr27_zlinsko as z

base = z.base
VM, VS, HL, ST, BY = 'Valašské Meziříčí', 'Vsetín', 'Horní Lideč', 'Střelná', 'Bylnice'
VK, HA, RO = 'Velké Karlovice', 'Halenkov', 'Rožnov pod Radhoštěm'
A_S2, A_S23, A_S42 = 'Valašské Meziříčí – Vsetín – Bylnice', 'Vsetín – Velké Karlovice', 'Valašské Meziříčí – Rožnov pod Radhoštěm'
LEAVE = 'Leave up to: 30 min on every timed entry.'
CROSS_V, CROSS_B = 'crossing with the train to Vsetín', 'crossing with the train to Bylnice'

LINES = [
    {
        # the real afternoon round of a unit (JR2027 arrivals and departures at Bylnice, 3 – 5 min apart all day): 13:02 – Vsetín 14:04 – Střelná 15:22 – Bylnice 16:01 – …;
        # 14:01 – Vsetín 15:30 – Valašské Meziříčí 15:55 – Bylnice 17:01 – …
        'id': 'z-s2', 'name': 'S2', 'area': A_S2, 'svc': 'none', 'every': 120, 'circuit': True, 'B': f'{VS} / {VM} / {ST}',
        'legs': ['23232', '23227', '23233', '23228', '14365', '23229'], 'turns': [10, 10, 4, 10, 5, 4], 'terminal': [BY, VS, VM, ST],
        'real_nums': [(BY, VS, '23204 23206 23208 23210 23214 23220 23224 23226 23228 23232 23234 23238 23242 23244'), (VS, ST, '23227'), (ST, BY, '23207 23225 23233 23251'),
                      (VS, VM, '14361 14363 14365 14367'), (VM, BY, '14362 14366 23201 23229'), (VS, BY, '23203 23213 23219 23221 23239 23243 23245 23247')],
        'tracks': {(VS, 'Leskovec'): '4', (VS, VM): '4', (VS, HL): '4', (BY, 'Brumov střed'): '2', (HL, 'Lidečko ves'): '4', (HL, 'Valašské Příkazy'): '1s', (HL, ST): '3',
                   (VM, VS): '2 at 5761,2955', (ST, HL): '1', ('Lidečko ves', 'Lužná u Vsetína'): '2'},
        'wait_points': {('23232', HL): CROSS_B, ('23227', HL): 'waits for the trains to Vsetín and Bylnice', ('23233', HL): 'reverses, ' + CROSS_V, ('23228', HL): CROSS_B, ('23229', HL): CROSS_V},
        'notes': [
            'One line for the whole service, as the real trains go round: Bylnice L:01 – Vsetín – Střelná – Bylnice S:01 – Vsetín – Valašské Meziříčí – Bylnice. The round takes 6 h, so 3 trains.',
            'From Bylnice every hour at :01 to Vsetín. From Vsetín at S:04 to Střelná, at L:30 to Valašské Meziříčí. Back from Střelná at L:22 and from Valašské Meziříčí at L:53 (Vsetín S:10), so a train comes into Bylnice every hour at :56.',
            'The train between Valašské Meziříčí and Bylnice is fast: it stops only at Vsetín and Horní Lideč, then at every station.',
            'Single track beyond Horní Lideč: the trains cross there every hour. The train from Střelná reverses there.',
            'Turns: 5 min at Bylnice every time (real), 14 and 40 min at Vsetín, 47 min at Střelná, 7 min at Valašské Meziříčí.',
            'Differences: the real 13:22 and 15:22 are the only afternoon trains from Střelná, the 14:04 the only one to it from Vsetín. The real 17:07 and 19:12 from Vsetín to Bylnice run here from Střelná (17:22 and 19:22).',
            'From the halts Leskovec – Lidečko ves to Bylnice passengers change at Horní Lideč (in S:25, out S:30). In reality three afternoon trains run through (Vsetín 12:10, 17:07 and 19:12).',
            'Works: from 16 February 2026 to 8 April 2027 no train runs Vsetín – Horní Lideč – Střelná; then one track is open, and the full service returns in August 2027. Regional buses 100 and 101 replace S2 there until 12 June 2027. Buses 592 replace S2 Horní Lideč – Bylnice from 13 December 2026 to 8 February 2027. The card keeps the regular timetable, because the line is built in your game.',
            'Lidečko has no train any more, only Lidečko ves. Jablůnka, Bystřička and Brňov keep M7 every hour (Přerovsko); of the S2 trains in the afternoon only the 13:30 from Vsetín stops there.',
            'Tracks: Bylnice 2, Vsetín 4, Valašské Meziříčí 2 at 5761,2955, Střelná 1. Horní Lideč 4 towards Vsetín, 1s towards Bylnice, 3 towards Střelná, as on your platform signs.',
            'At Vsetín S23 is on 1, M7 on 2 and Ex2 on 3, so S2 gets 4. Type S2 before M7 and M7 Přerov (Přerovsko), which you type together: today your Os280/3 stands on track 2 from about S:20 to L:30, M7 Přerov needs that track S:47 – L:08 and M7 L:55 – S:00. Track 2 is free once Os280/3 is deleted.',
            'Ex2 to Púchov (from 9 April) is on 4 at Vsetín in your save; it finds S2 there and takes 3.',
            f"Vehicles: ARRIVA, two trains 832, one car ({z.OBJ['832']}), and one 846, two cars, the white-orange one this line has now (VZ-Arriva-846-bilooranzova-846-A + VZ-Arriva-846-bilooranzova-846-B); 2026 formations.", LEAVE],
        # Os280/3 goes first: it holds track 2 at Vsetín, and no value of it is needed below (the list writes out Vsetín and Valašské Meziříčí in full)
        'game': {'line': 2354, 'first_legs': 3, 'first': ['first give the 832 of Os280/3 [S2] Vsetín – Valašské Meziříčí to this line and delete Os280/3'],
                 'extra': ['last, give this line the 832 of Os283/1 [S2] Bylnice – Vsetín, send its 846 to the depot (it waits there for S23) and delete Os283/1'], 'trains': 'trains 1 → 3: your 846 and the two 832'},
    },
    {
        'id': 'z-s23', 'name': 'S23', 'area': A_S23, 'svc': '7223', 'every': 120, 'also': [54],
        'rep_out': '13269', 'rep_in': '13272', 'min_turn': 4, 'terminal': [VS, VK],
        'slots': {(VS, f'towards {VK}'): ([4, 58], 'L:04 and L:58'), (HA, f'towards {VK}'): ([29, 83], 'L:29 and S:23'),
                  (VK, f'towards {VS}'): ([4, 58], 'L:04 and L:58'), (HA, f'towards {VS}'): ([29, 83], 'L:29 and S:23')},
        'stay': {(VS, f'towards {VK}'): 'terminus, stop type terminal (everyone gets off), 16 or 4 min', (VK, f'towards {VS}'): 'terminus, stop type terminal (everyone gets off), 8 or 20 min',
                 (HA, f'towards {VK}'): 'crossing with the train to Vsetín, 1 min', (HA, f'towards {VS}'): 'crossing with the train to Velké Karlovice, 4 min'},
        'wait_points': {('out', HA): 'crossing with the train to Vsetín', ('in', HA): 'crossing with the train to Velké Karlovice'},
        'notes': [
            'Two trains, about every hour: from Vsetín and from Velké Karlovice at L:04 and L:58. Type them as Offset and Also at.',
            'The round trip below is one train; the other leaves Vsetín at L:58 and Velké Karlovice at L:04.',
            'Single track: the trains cross at Halenkov, where the one to Vsetín waits 4 min. Halenkov needs two tracks.',
            'Turns: 8 and 20 min at Velké Karlovice, 4 and 16 min at Vsetín.',
            'Your track ends just beyond Ústí u Vsetína zastávka (5820,3181). Build the 12 stations Janová – Velké Karlovice first.',
            'Tracks: Vsetín 1.',
            f"Vehicles: ARRIVA 846, one unit of two cars on each train (2026 formation), both blue: the one of Os283/1 and a new one ({z.OBJ['846']}).", LEAVE],
        'game': {'line': 1924, 'trains': 'trains 0 → 2: the 846 of Os283/1, which waits in the depot (S2), and one more'},
    },
    {
        'id': 'z-s42', 'name': 'S42', 'area': A_S42, 'svc': '7242', 'every': 120,
        'rep_out': '13225', 'rep_in': '13222', 'terminal': [VM, RO],
        'tracks': {(VM, 'Krhová'): '2 at 5761,2955'},
        'wait_points': {},
        'notes': [
            'Every 2 h from Valašské Meziříčí at S:52 and from Rožnov pod Radhoštěm at S:13. The real 13:52 from Valašské Meziříčí is extra and has no slot.',
            'S4 (Kroměřížsko) runs the same stretch every hour, from Valašské Meziříčí at :36 and from Rožnov at :59.',
            'Going out it crosses S4 at your passing loop Střítež nad Bečvou, between Zašová and Zubří.',
            'Turns: 59 min at Rožnov pod Radhoštěm, on track 3 beside S4, and 18 min at Valašské Meziříčí.',
            'Tracks: Valašské Meziříčí 2 at 5761,2955, because S4 to Rožnov stands on 6 when it comes in.',
            f"Vehicles: ČD 844 RegioShark, one unit (2026 formation; {z.OBJ['844']}).", LEAVE],
        'game': {'line': 1373},
    },
]
LEFT_OUT = {
    'S2: trains to and from Rožnov pod Radhoštěm, early and late': '14350 14351 14352 14353',
    'S2: short trains Valašské Klobouky – Střelná and Vsetín 7:34 – Valašské Klobouky, morning': '23209 23217 23218 23258',
    'S2: Bylnice 3:31 and 17:59 – Střelná': '23200 23240',
    'S22: Bylnice 6:41 – Vsetín': '23212',
    'S23: early and late trains, and Velké Karlovice 5:37 – Valašské Meziříčí': '13256',
    'Sp Olomouc 14:28 – Vsetín and Vsetín 6:00 – Olomouc, once a day': '2446 2447',
    'Ex2: Vsetín 4:56 – Praha': '520',
}
NOT_MODELLED = [
    '<b>S2 Bylnice 17:59 – Střelná</b> (and 3:31): in the game the 18:01 goes to Vsetín.',
    '<b>S2 Horní Lideč 17:11 – Valašské Meziříčí</b> starts at Horní Lideč in reality; here it comes from Bylnice (Vsetín 17:30).',
    '<b>S2 Vsetín – Rožnov pod Radhoštěm:</b> Vsetín 5:32 and 22:30, Rožnov 6:40 and 23:15.',
    '<b>S2 morning:</b> Vsetín 7:34 – Valašské Klobouky, Valašské Klobouky 9:16 and 11:16 – Střelná, Střelná 10:21 – Valašské Klobouky.',
    '<b>S22 Bylnice 6:41 – Vsetín:</b> one train a day. From 13 June 2027 there are more trains Vsetín – Střelná.',
    '<b>S23 Velké Karlovice 5:37 – Valašské Meziříčí:</b> once a day beyond Vsetín.',
    '<b>S42 Valašské Meziříčí 13:52 – Rožnov</b> and the morning trains outside the 2-hour pattern.',
    '<b>Sp Olomouc 14:28 – Vsetín</b> and <b>Vsetín 6:00 – Olomouc:</b> once a day.',
    '<b>Ex2 Vsetín 4:56 – Praha:</b> once a day.',
    '<b>M7 Olomouc – Vsetín</b> and <b>M7 Přerov – Vsetín</b> (your Os280/1 and Os280/2): on Přerovsko.',
    '<b>Other trains at Valašské Meziříčí:</b> S6 to Frýdlant nad Ostravicí on Frýdecko · Těšínsko, S4 on Kroměřížsko.',
]
SHARED = {
    A_S2: ['Valašské Meziříčí – Vsetín also has M7 every hour and Ex2 every 2 h.'],
    A_S23: ['S23 has the line from Vsetín to Velké Karlovice to itself.'],
    A_S42: ['Valašské Meziříčí – Rožnov pod Radhoštěm: S4 every hour, S42 every 2 h between them.'],
}
# Ex2 and Ex2 until 8 April are cards of Trains: long distance (jr27_ld_ostrava.py), shown here as they are. Entry numbers of the save of 22 Dec 2026.
# Ex2: the values of that sheet's list. Ex2 until 8 April (Ex2/3, a placeholder without times) has no list there; its Praha end is copied from Ex2/1, which runs.
MOVED_CHANGES = {
    'ld-ex2w': {'line': 'Ex2 until 8 April', 'text': 'In your save: Ex2/3 Praha hl.n. - Vsetín (0 trains). To type (entry numbers as they are before any change): remove entries 26–29 (Kolín - odstavné koleje '
                'sever and three waypoints); after entry 25 (Pardubice hl. n.) add: Kolín (track 6); after entry 30 (Praha-Libeň) add: Praha hl. n. (track 2, All off) – waypoint 2515,2093 – Praha odstavné '
                'nádraží (skupina A, track 5, All off, every 120, offset 106, Leave up to 30) – waypoint 2516,2093, the same as entries 31, 32, 1 and 2 of Ex2/1; entry 1, Praha hl. n. (towards Vsetín): set '
                'every 120, offset 8, track 20 → 8; entry 11, Olomouc hl. n. (towards Vsetín): set every 120, offset 45, track 3 → 2; entry 12, Lipník nad Bečvou (towards Vsetín): set every 120, offset 72; entry 15, '
                'Vsetín (towards Praha hl. n.): set every 120, offset 117, stop type Regular → Terminal; entry 20, Olomouc hl. n. (towards Praha hl. n.): set every 120, offset 71; Leave up to 30 min on '
                'every timed entry (now automatic); Loading tab: minimum load 100 % → 0 at entries 1, 15; trains 0 → 6: the 3 of Ex2/1 and 3 more.'},
    'ld-ex2': {'line': 'Ex2', 'text': 'Nothing to type on Ex2/1 before 9 April 2027: until then its 3 trains run on Ex2/3 to Vsetín. From 9 April, in your save: Ex2/1 Praha hl.n. - Púchov [SK] (3 trains now). To type: '
               'entry 1, Praha odstavné nádraží: offset 110 → 106; entry 11, Olomouc hl. n. (towards Púchov): offset 50 → 45; entry 12, Lipník nad Bečvou (towards Púchov): set every 120, offset 72; '
               'entry 15, Vsetín (towards Púchov): set every 120, offset 4; entry 16, Horní Lideč (towards Púchov): set every 120, offset 24; entry 17, Púchov: offset 68 → 75; entry 18, Horní Lideč '
               '(towards Praha): set every 120, offset 98; entry 19, Vsetín (towards Praha): set every 120, offset 117; entry 23, Olomouc hl. n. (towards Praha): set every 120, offset 71; entry 27, '
               'Česká Třebová (towards Praha): remove the timetable (every 120, offset 8); give it back the 6 trains of Ex2/3.'},
}
INV = {'7202', '7222', '7223', '7242'}

if __name__ == '__main__':
    import jr27_valassko as me
    z.main(me, 'valassko')

"""Train cards of Vsetínsko · Valašsko (22 Dec 2026): S2 (three works states and the regular one), S23, S42. Ex2 and Ex2 until 8 April (Trains: long distance, ld-ex2 and ld-ex2w) are shown on this
page as they are. Shared part and how to build: jr27_zlinsko.py. Notes: jr27_notes/valassko.md."""
import jr27_zlinsko as z

base = z.base
VM, VS, HL, ST, BY = 'Valašské Meziříčí', 'Vsetín', 'Horní Lideč', 'Střelná', 'Bylnice'
VKL = 'Valašské Klobouky'
VK, HA, RO = 'Velké Karlovice', 'Halenkov', 'Rožnov pod Radhoštěm'
A_S2, A_S23, A_S42 = 'Valašské Meziříčí – Vsetín – Bylnice', 'Vsetín – Velké Karlovice', 'Valašské Meziříčí – Rožnov pod Radhoštěm'
LEAVE = 'Leave up to: 30 min on every timed entry.'
CROSS_V, CROSS_B = 'crossing with the train to Vsetín', 'crossing with the train to Bylnice'

# The closure (owner, 22 Dec 2026: "follow the closure"): S2 in the order of the dates. The two lines the regular S2 doesn't need, Os283/1 and Os280/3, run it until
# 12 June; Os283/2 waits without trains with the entries the regular list starts from. Sources: jr27_notes/valassko.md.
S2K, S2V, S2H, S2R = 'S2 Bylnice until 8 February', 'S2 Vsetín until 12 June', 'S2 Bylnice 9 February – 12 June', 'S2 from 13 June'
LINES = [
    {
        'id': 'z-s2k', 'name': S2K, 'area': A_S2, 'svc': 'none', 'every': 60, 'circuit': True, 'A': BY, 'B': VKL,
        'legs': [{'cut': ('23228', BY, VKL)}, {'cut': ('23229', VKL, BY)}], 'turns': [5, 5], 'terminal': [BY, VKL], 'real_nums': [],
        'temporary': 'the S2 trains, until 8 February 2027', 'same_vehicles_as': S2R,
        'tracks': {(BY, 'Brumov střed'): '2', (VKL, 'Návojná'): '1'}, 'wait_points': {},
        'notes': [
            'Now, until 8 February 2027. No train runs Valašské Klobouky – Horní Lideč: buses 592 (Zlínsko) go on from the station there.',
            'Every hour from Bylnice at :01 and from Valašské Klobouky at :39. One train.',
            'Bus 592 at Valašské Klobouky: the train comes in at :17, the bus to Horní Lideč leaves at :19; the bus from Horní Lideč comes in at :35, the train leaves at :39.',
            'The real trains leave Bylnice at 12:01, 13:02, 14:01, 15:01, 16:01, 17:01, 17:57 and 19:01, and Valašské Klobouky at 12:41, 13:39, 14:39, 15:39, 16:41, 17:38, 18:39 and 19:43.',
            'Turns: 22 min at Valašské Klobouky, 5 min at Bylnice.',
            'Tracks: Bylnice 2, Valašské Klobouky 1.',
            f"Vehicles: ARRIVA 832, one car, the one Os283/1 has ({z.OBJ['832']}).", 'Leave up to: automatic.'],
        'game': {'line': 2353, 'when': 'Type it now. ',
                 'first': ['first send the 846 of this line to the depot (blue, it waits there for S23), and the 846 of Os283/2 [S2] Bylnice – Střelná – Vsetín too (white-orange, it waits there for S2 from 13 June)'],
                 'trains': 'trains 2 → 1: the 832 stays', 'after': 'Os283/2 keeps its entries and has no train until 13 June 2027: don’t delete it.'},
    },
    {
        'id': 'z-s2v', 'name': S2V, 'area': A_S2, 'svc': 'none', 'every': 120, 'circuit': True, 'A': VS, 'B': VM,
        'legs': ['14363', {'cut': ('23229', VM, VS)}], 'turns': [4, 5], 'terminal': [VS, VM], 'real_nums': [],
        'temporary': 'the S2 trains, until 12 June 2027', 'same_vehicles_as': S2R,
        'tracks': {(VS, 'Jablůnka'): '4', (VM, VS): '2 at 5761,2955'}, 'wait_points': {},
        'notes': [
            'Now, until 12 June 2027. No S2 train runs Vsetín – Horní Lideč – Střelná: buses 100, 101 and 001101 run there. From 9 April Ex2 runs there again, S2 not.',
            'Every 2 h from Vsetín at L:30 and from Valašské Meziříčí at L:53. One train.',
            'The real trains leave Vsetín at 13:30, 15:30 and 17:30, and Valašské Meziříčí at 13:53, 15:55 and 17:53. The 13:30 stops at Jablůnka, Bystřička and Brňov, as your line does; the others don’t. M7 stops there every hour (Přerovsko).',
            'Turns: 4 min at Valašské Meziříčí, 1 h 21 min at Vsetín.',
            'Tracks: Vsetín 4, because S23 is on 1, M7 on 2 and Ex2 on 3; from 9 April Ex2 to Púchov finds S2 on 4 and takes 3. Valašské Meziříčí 2 at 5761,2955.',
            'Type it before M7 and M7 Přerov (Přerovsko), which you type together: your Os280/3 stands on track 2 at Vsetín now, M7 Přerov needs that track S:47 – L:08 and M7 L:55 – S:00.',
            f"Vehicles: ARRIVA 832, one car, the one Os280/3 has ({z.OBJ['832']}).", LEAVE],
        'game': {'line': 2352, 'when': 'Type it now. '},
    },
    {
        'id': 'z-s2h', 'name': S2H, 'area': A_S2, 'svc': 'none', 'every': 60, 'circuit': True, 'A': BY, 'B': HL,
        'legs': [{'cut': ('23228', BY, HL)}, {'cut': ('23229', HL, BY)}], 'turns': [2, 5], 'terminal': [BY, HL], 'real_nums': [],
        'temporary': 'the S2 trains, 9 February – 12 June 2027', 'same_vehicles_as': S2R,
        'tracks': {(BY, 'Brumov střed'): '2', (VKL, 'Poteč'): '1', (VKL, 'Návojná'): '1', (HL, 'Valašské Příkazy'): '1s'}, 'wait_points': {},
        'notes': [
            'From 9 February to 12 June 2027. The trains run to Horní Lideč again and end there; buses 100 and 101 go on to Vsetín and Střelná.',
            'Every hour from Bylnice at :01 and from Horní Lideč at :30. One train: it is there and back in the hour.',
            'The real trains leave Bylnice at 12:01, 13:02, 14:01, 15:01, 16:01, 17:01, 17:59 and 19:01, and Horní Lideč at 12:32, 13:30, 14:30, 15:30, 16:32, 17:29, 18:30 and 19:34.',
            'Turns: 2 min at Horní Lideč, 5 min at Bylnice (real).',
            'Tracks: Bylnice 2, Valašské Klobouky 1, Horní Lideč 1s, as on your platform sign.',
            f"Vehicles: ARRIVA 832, one car, as before ({z.OBJ['832']}).", 'Leave up to: automatic.'],
        'game': {'line': '2353 typed', 'when': 'From 9 February 2027. '},
    },
    {
        # the real afternoon round of a unit (JR2027 arrivals and departures at Bylnice, 3 – 5 min apart all day): 13:02 – Vsetín 14:04 – Střelná 15:22 – Bylnice 16:01 – …;
        # 14:01 – Vsetín 15:30 – Valašské Meziříčí 15:55 – Bylnice 17:01 – …
        'id': 'z-s2', 'name': S2R, 'area': A_S2, 'svc': 'none', 'every': 120, 'circuit': True, 'B': f'{VS} / {VM} / {ST}',
        'legs': ['23232', '23227', '23233', '23228', '14365', '23229'], 'turns': [10, 10, 4, 10, 5, 4], 'terminal': [BY, VS, VM, ST],
        'real_nums': [(BY, VS, '23204 23206 23208 23210 23214 23220 23224 23226 23228 23232 23234 23238 23242 23244'), (VS, ST, '23227'), (ST, BY, '23207 23225 23233 23251'),
                      (VS, VM, '14361 14363 14365 14367'), (VM, BY, '14362 14366 23201 23229'), (VS, BY, '23203 23213 23219 23221 23239 23243 23245 23247')],
        'tracks': {(VS, 'Leskovec'): '4', (VS, VM): '4', (VS, HL): '4', (BY, 'Brumov střed'): '2', (HL, 'Lidečko ves'): '4', (HL, 'Valašské Příkazy'): '1s', (HL, ST): '3',
                   (VM, VS): '2 at 5761,2955', (ST, HL): '1', ('Lidečko ves', 'Lužná u Vsetína'): '2'},
        'wait_points': {('23232', HL): CROSS_B, ('23227', HL): 'waits for the trains to Vsetín and Bylnice', ('23233', HL): 'reverses, ' + CROSS_V, ('23228', HL): CROSS_B, ('23229', HL): CROSS_V},
        'notes': [
            'From 13 June 2027. Until then S2 runs as on the three cards above.',
            'One line for the whole service, as the real trains go round: Bylnice L:01 – Vsetín – Střelná – Bylnice S:01 – Vsetín – Valašské Meziříčí – Bylnice. The round takes 6 h, so 3 trains.',
            'From Bylnice every hour at :01 to Vsetín. From Vsetín at S:04 to Střelná, at L:30 to Valašské Meziříčí. Back from Střelná at L:22 and from Valašské Meziříčí at L:53 (Vsetín S:10), so a train comes into Bylnice every hour at :56.',
            'The train between Valašské Meziříčí and Bylnice is fast: it stops only at Vsetín and Horní Lideč, then at every station.',
            'Single track beyond Horní Lideč: the trains cross there every hour. The train from Střelná reverses there.',
            'Turns: 5 min at Bylnice every time (real), 14 and 40 min at Vsetín, 47 min at Střelná, 7 min at Valašské Meziříčí.',
            'Differences: the real 13:22 and 15:22 are the only afternoon trains from Střelná, the 14:04 the only one to it from Vsetín. The real 17:07 and 19:12 from Vsetín to Bylnice run here from Střelná (17:22 and 19:22).',
            'From the halts Leskovec – Lidečko ves to Bylnice passengers change at Horní Lideč (in S:25, out S:30). In reality three afternoon trains run through (Vsetín 12:10, 17:07 and 19:12).',
            'From that day the real timetable also has more trains Vsetín – Střelná than this card: from Vsetín 12:51, 14:51, 15:55 and 18:04 (to Horní Lideč), from Střelná 14:40 and 18:37 to Vsetín and 16:25 to Horní Lideč. The card gets them in June.',
            'Lidečko has no train any more, only Lidečko ves. Jablůnka, Bystřička and Brňov keep M7 every hour (Přerovsko); of the S2 trains in the afternoon only the 13:30 from Vsetín stops there.',
            'Tracks: Bylnice 2, Vsetín 4, Valašské Meziříčí 2 at 5761,2955, Střelná 1. Horní Lideč 4 towards Vsetín, 1s towards Bylnice, 3 towards Střelná, as on your platform signs.',
            'At Vsetín S23 is on 1, M7 on 2 and Ex2 on 3, so S2 gets 4. Ex2 to Púchov is on 4 there in your save; it finds S2 and takes 3.',
            f"Vehicles: ARRIVA, two trains 832, one car ({z.OBJ['832']}), and one 846, two cars, the white-orange one this line has now (VZ-Arriva-846-bilooranzova-846-A + VZ-Arriva-846-bilooranzova-846-B); 2026 formations.", LEAVE],
        'game': {'line': '2354 June', 'first_legs': 3, 'when': 'Not yet. S2 runs like this again from 13 June 2027, and seven trains between 12:00 and 20:00 are not on this card yet. Wait until the card is updated; keep Os283/2 without trains. ', 'first': ['first give the 832 of Os280/3 [S2] Vsetín – Valašské Meziříčí to this line and delete Os280/3'],
                 'extra': ['last, give this line the 832 of Os283/1 [S2] Bylnice – Vsetín and delete Os283/1'], 'trains': 'trains 0 → 3: the white-orange 846 from the depot and the two 832'},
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
        'game': {'line': 1924, 'trains': 'trains 0 → 2: the 846 of Os283/1, which waits in the depot (S2 Bylnice until 8 February), and one more'},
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


def prepare(x):
    z.typed(x['z-s2k'], 2353, '2353 typed', 'Os283/1 [S2] Bylnice - Vsetín as typed for S2 Bylnice until 8 February')
    # the regular S2 starts from Os283/2 as it is in the save, without its train
    z.SAVE_ENT['2354 June'] = z.SAVE_ENT['2354']
    z.SAVE_LINES['2354 June'] = dict(z.SAVE_LINES['2354'], convoy_count='0')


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
    '<b>S2 Vsetín – Rožnov pod Radhoštěm:</b> Vsetín 5:32 and 22:30, Rožnov 6:40 and 23:15.',
    '<b>Buses for the trains:</b> 592 Horní Lideč – Valašské Klobouky – Bylnice is on Zlínsko, 100, 101 and 001101 are on this page.',
    '<b>Buses for Ex2:</b> ČD’s own, every 2 h Vsetín – Horní Lideč – Púchov until 8 April 2027. 101 and 001101 serve the same road.',
    '<b>S2 from 13 June, Bylnice 17:59 – Střelná</b> (and 3:31): in the game the 18:01 goes to Vsetín.',
    '<b>S2 from 13 June, Horní Lideč 17:11 – Valašské Meziříčí</b> starts at Horní Lideč in reality; here it comes from Bylnice (Vsetín 17:30).',
    '<b>S2 from 13 June, morning:</b> Vsetín 7:34 – Valašské Klobouky, Valašské Klobouky 9:16 and 11:16 – Střelná, Střelná 10:21 – Valašské Klobouky.',
    '<b>S22 Bylnice 6:41 – Vsetín:</b> one train a day; until 8 February it ends at Valašské Klobouky, until 12 June at Horní Lideč.',
    '<b>S23 Velké Karlovice 5:37 – Valašské Meziříčí:</b> once a day beyond Vsetín.',
    '<b>S42 Valašské Meziříčí 13:52 – Rožnov</b> and the morning trains outside the 2-hour pattern.',
    '<b>Sp Olomouc 14:28 – Vsetín</b> and <b>Vsetín 6:00 – Olomouc:</b> once a day.',
    '<b>Ex2 Vsetín 4:56 – Praha:</b> once a day.',
    '<b>M7 Olomouc – Vsetín</b> and <b>M7 Přerov – Vsetín</b> (your Os280/1 and Os280/2): on Přerovsko.',
    '<b>Other trains at Valašské Meziříčí:</b> S6 to Frýdlant nad Ostravicí on Frýdecko · Těšínsko, S4 on Kroměřížsko.',
]
SHARED = {
    A_S2: ['S2 has four cards, in the order of their dates: two to type now, one from 9 February, the regular one from 13 June 2027.',
           'No train Vsetín – Horní Lideč – Střelná until 8 April 2027; from 9 April Ex2 again on one track, from 13 June S2 too, the full service in August. No train Horní Lideč – Valašské Klobouky until 8 February.',
           'Valašské Meziříčí – Vsetín also has M7 every hour and Ex2 every 2 h.'],
    A_S23: ['S23 has the line from Vsetín to Velké Karlovice to itself.'],
    A_S42: ['Valašské Meziříčí – Rožnov pod Radhoštěm: S4 every hour, S42 every 2 h between them.'],
}
# Ex2 and Ex2 until 8 April are cards of Trains: long distance (jr27_ld_ostrava.py), shown here as they are. Entry numbers of the save of 22 Dec 2026.
# Ex2: the values of that sheet's list. Ex2 until 8 April (Ex2/3, a placeholder without times) has no list there; its Praha end is copied from Ex2/1, which runs.
MOVED_CHANGES = {
    'ld-ex2w': {'line': 'Ex2 until 8 April', 'text': 'Type it now. In your save: Ex2/3 Praha hl.n. - Vsetín (0 trains). To type (entry numbers as they are before any change): remove entries 26–29 (Kolín - odstavné koleje '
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

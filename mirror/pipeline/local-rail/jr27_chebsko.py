"""Train cards of Chebsko (28 Dec 2026): Os Cheb – Aš – Selb-Plößberg (with Schirnding), 148 Aš město, 147 Bad Brambach, 146 Luby u Chebu, R33 Schirnding, Os Mariánské Lázně, Ex6 (full line).
Shared part: jr27_kvk.py. Notes: jr27_notes/chebsko.md."""
import jr27_kvk as k
from jr27_kvk import LEAVE, MORE

CH, AS, AM, SP, SG, FL, HA = 'Cheb', 'Aš', 'Aš město', 'Selb-Plößberg', 'Schirnding', 'Františkovy Lázně', 'Hazlov'
BB, LU, TR, ML = 'Bad Brambach', 'Luby u Chebu', 'Tršnice', 'Mariánské Lázně'
VY, PH, PL = 'Praha-Vysočany', 'Praha hl. n.', 'Plzeň hl. n.'
A_AS, A_BB, A_LU, A_SG, A_ML, A_EX = 'Schirnding – Cheb – Aš – Selb-Plößberg', 'Cheb – Františkovy Lázně – Bad Brambach', 'Cheb – Luby u Chebu', 'Cheb – Schirnding', 'Cheb – Mariánské Lázně', 'Praha – Plzeň – Cheb'
IMP = 'important station'

LINES = [
    {
        'id': 'os-selb', 'name': '148 Selb-Plößberg', 'area': A_AS, 'svc': None, 'inv_svcs': {'-'}, 'every': 120, 'terminal': [SG, SP], 'min_turn': 5,
        'legs': ['20880', '20881'],
        'wait_points': {('20880', HA): 'crossing with the train to Cheb', ('20881', HA): 'crossing with the train to Aš', ('20880', FL): 'crossing with 147 to Cheb', ('20881', FL): 'crossing with 147 to Bad Brambach'},
        'real_nums': [(SG, SP, '20872 20874 20876 20878 20880 20882 20884'), (SP, SG, '20871 20873 20875 20877 20879 20881 20883 20885')],
        'works': 'Works in 2027: Cheb – Schirnding is closed 5 – 14 April and, by day, 30 – 31 March and 18 – 25 November, and Františkovy Lázně – Hazlov 6 – 25 September, with buses. The card has the regular timetable.',
        'notes': ['Every 2 h from Schirnding at L:15 and from Selb-Plößberg at L:43, through Cheb and Aš.',
                  'The real trains run Marktredwitz – Cheb – Hof. In the game they turn at the first station beyond the border on both sides.',
                  'All real minutes: from Schirnding 13:15, 15:15, 17:15 and 19:15, from Selb-Plößberg 13:43, 15:43, 17:43 and 19:43.',
                  'Turns: 1 h 23 min at Selb-Plößberg, 32 min at Schirnding. 2 trains.',
                  'To build: Schirnding – Cheb and Cheb – Františkovy Lázně – Aš – Selb-Plößberg. Single track beyond Cheb: the trains cross at Hazlov, and at Františkovy Lázně they cross 147 Bad Brambach. Two tracks at both, and at Aš.',
                  f"Vehicles: agilis 650 Regio-Shuttle, one car ({k.OBJ['agilis']}).", LEAVE],
    },
    {
        'id': 'os-asmesto', 'name': '148 Aš město', 'area': A_AS, 'svc': None, 'inv_svcs': {'-'}, 'every': 120, 'terminal': [CH, AM, AS], 'circuit': True, 'B': AM, 'min_turn': 5,
        'legs': ['17208', '17225', '17248', '17209'],
        'wait_points': {('17208', FL): 'crossing with the train to Cheb', ('17209', FL): 'crossing with the train to Aš město'},
        'real_nums': [(CH, AM, '17200 17202 17204 17206 17208'), (AM, AS, '17241 17243 17245 17221 17249 17223 17225 17253'), (AS, AM, '17240 17220 17244 17222 17224 17248 17250'), (AM, CH, '17201 17205 17207 17209 17211')],
        'works': 'Works in 2027: Františkovy Lázně – Hazlov is closed 6 – 25 September, with buses. The card has the regular timetable.',
        'notes': ['Every 2 h from Cheb at S:50 to Aš město. There it makes a short round to Aš, for the trains to and from Selb-Plößberg, and goes back to Cheb at S:29.',
                  'One line for both, as the real unit runs: Cheb – Aš město – Aš – Aš město – Cheb. 2 trains, as in reality in the afternoon.',
                  'Real: from Cheb 14:54 and 16:50, back 14:33 and 16:29; the short trains Aš město – Aš every 2 h all day: from Aš město at L:43, from Aš at S:15. Here the trains to and from Cheb run every 2 h too, with no train more.',
                  'Turns: 17 and 10 min at Aš město, 28 min at Aš, 1 h 45 min at Cheb (the real unit stands there from 15:09 to 16:50). A round takes 4 h.',
                  'Start: one train at Cheb for each of two S:50 departures in a row.',
                  'To build: Aš – Aš město, and Cheb – Aš with 148 Selb-Plößberg. The two trains of the line cross at Františkovy Lázně.',
                  f"Vehicles: one ČD 810 per train, one car ({k.OBJ['810']}).", LEAVE],
    },
    {
        'id': 'os-brambach', 'name': '147 Bad Brambach', 'area': A_BB, 'svc': None, 'inv_svcs': {'-'}, 'every': 120, 'terminal': [CH, BB], 'min_turn': 5,
        'legs': ['20988', '20989'],
        'wait_points': {('20988', FL): 'crossing with 148 to Cheb', ('20989', FL): 'crossing with 148 to Aš'},
        'real_nums': [(CH, BB, '20980 20984 20986 20988 20990'), (BB, CH, '20981 20983 20985 20987 20989')],
        'works': 'Works in 2027: Františkovy Lázně – Vojtanov is closed 1 – 25 June, with buses. The card has the regular timetable.',
        'notes': ['Every 2 h from Cheb at S:05 and from Bad Brambach at L:25. The real train runs on to Zwickau; in the game it turns at Bad Brambach, the first station beyond the border.',
                  'Real: from Cheb 12:05, 16:05 and 18:05, from Bad Brambach 15:25, 17:25 and 19:25. The 14:05 and the 13:25 have no real train.',
                  'Turns: 50 min at Bad Brambach, 10 min at Cheb. One train.',
                  'To build: Františkovy Lázně – Vojtanov – Plesná – Bad Brambach. One train beyond Františkovy Lázně, so one track is enough.',
                  f"Vehicles: Die Länderbahn 650 Regio-Shuttle in Vogtlandbahn paint, one car ({k.OBJ['DLB 650']}).", LEAVE],
    },
    {
        'id': 'os-luby', 'name': '146 Luby u Chebu', 'area': A_LU, 'svc': None, 'inv_svcs': {'-'}, 'every': 480, 'terminal': [CH, LU], 'typed_legs': 2, 'min_turn': 4,
        'legs': ['27208', '27209', '27212', '27213', '27214', '27215', '27216', '27217'],
        'stations': 'Cheb – Tršnice – Třebeň (x) – Nový Drahov (x) – Vonšov (x) – Skalná – Velký Luh (x) – Nový Kostel (x) – Dolní Luby (x) – Luby u Chebu, then the same back.',
        'slot_trains': {0: '27208 27212 27214 27216', 1: '27209 27213 27215 27217'},
        'wait_points': {},
        'stay': {(CH, f'towards {LU}'): 'terminus, stop type terminal (everyone gets off), 13 min – 1 h 31 min', (LU, f'towards {CH}'): 'terminus, stop type terminal (everyone gets off), 4 – 13 min'},
        'real_nums': [(CH, LU, '27202 27204 27206 27208 27212 27214 27216 27218'), (LU, CH, '27201 27203 27205 27207 27209 27213 27215 27217 27219')],
        'works': 'Works in 2027: Skalná – Luby u Chebu is closed 6 September – 15 October, from Tršnice 11 September – 10 October, with buses. The card has the regular timetable.',
        'notes': ['The real trains, repeated every 8 h: from Cheb at 11:57, 14:46, 16:15 and 18:00, from Luby u Chebu at 12:39, 15:26, 16:57 and 18:50.',
                  'Turns: 4 – 13 min at Luby u Chebu, 13 min – 1 h 31 min at Cheb. One train.',
                  'The round trip table follows it through all four rounds.',
                  'To build: Tršnice – Skalná – Luby u Chebu. One train, so one track is enough. Cheb – Tršnice has two tracks.',
                  f"Vehicles: one ČD 844 RegioShark, two cars ({k.OBJ['844']}).", LEAVE],
    },
    {
        'id': 'r33', 'name': 'R33', 'area': A_SG, 'svc': ['33', None], 'inv_svcs': {'33'}, 'every': 120, 'cat': 'Sp', 'terminal': [CH, SG], 'min_turn': 5,
        'legs': ['5286', '5289'],
        'wait_points': {},
        'real_nums': [(CH, SG, '5280 5282 5284 5286 5288 5290 5292'), (SG, CH, '5281 5283 5285 5287 5289 5291 5293')],
        'works': 'Works in 2027: from 20 March to 14 May most trains leave Cheb about half an hour earlier (L:04) and Schirnding about half an hour later (S:44), and Cheb – Schirnding is closed 5 – 14 April and, by day, 30 – 31 March and 18 – 25 November. The card has the regular timetable.',
        'notes': ['Every 2 h from Cheb at L:37 and from Schirnding at S:12. The real train runs on to Marktredwitz and Nürnberg; in the game it turns at Schirnding, the first station beyond the border.',
                  'Real: from Cheb 13:37, 15:37, 17:37 and 19:37, from Schirnding 12:12, 14:12, 16:12 and 18:13. Some of them pass Schirnding; here every train stops.',
                  'Turns: 25 min at Schirnding, 1 h 16 min at Cheb. One train.',
                  'To build with 148 Selb-Plößberg: Cheb – Schirnding.',
                  f"Vehicles: DB Regio 612, one unit of two cars ({k.OBJ['612']}).", LEAVE],
    },
    {
        'id': 'os-ml-cheb', 'name': '178 Mariánské Lázně', 'area': A_ML, 'svc': [None, '3200'], 'inv_svcs': {'-'}, 'every': 120, 'terminal': [CH, ML], 'min_turn': 5,
        'legs': ['7359', '7362'],
        'wait_points': {('7359', 'Lázně Kynžvart'): 'crossing with P1Z to Cheb', ('7362', 'Dolní Žandov'): 'crossing with P1Z to Plzeň'},
        'real_nums': [(CH, ML, '7351 7353 7355 7357 7359 7361'), (ML, CH, '7350 7352 7354 7356 7360 7362 7364')],
        'works': 'Works in 2027: Mariánské Lázně – Lipová u Chebu is closed by day 22 – 26 February and 26 – 30 November, with buses. The card has the regular timetable.',
        'notes': ['Every 2 h from Cheb at L:59 and from Mariánské Lázně at L:19. With P1Z (Tachovsko), Cheb – Mariánské Lázně has two trains every 2 h.',
                  'Real: from Cheb 13:59, 15:59 and 18:09, from Mariánské Lázně 15:19, 17:19 and 19:13. The 18:09 leaves at 17:59 here, the 19:13 at 19:19.',
                  'Turns: 48 min at Mariánské Lázně, 10 min at Cheb. One train.',
                  'To build with Ex6 and P1Z: Mariánské Lázně – Cheb. It crosses P1Z at Lázně Kynžvart and Dolní Žandov, two tracks each. Cheb – Lipová u Chebu needs two tracks, because Ex6 and P1Z meet there. At Mariánské Lázně two tracks are enough by the minutes, 149, P1Z and Ex6 included.',
                  f"Vehicles: one ČD 650.2 RegioPanter, two cars ({k.OBJ['650.2']}).", LEAVE],
    },
    {
        'id': 'ex6-cheb', 'later': 107, 'name': 'Ex6', 'area': A_EX, 'svc': '6', 'inv_svcs': {'6'}, 'every': 120, 'cat': 'IC', 'terminal': [VY, CH], 'min_turn': 5,
        'legs': ['560', '561'],
        'stay': {(PH, f'towards {VY}'): '-'},
        'wait_points': {('out', ML): IMP, ('in', ML): IMP},
        'real_nums': [(VY, CH, '566 564 562 560 558 504 512 554'), (CH, VY, '553 503 557 559 561 515 563 565 567')],
        'works': 'Works in 2027: Planá u Mariánských Lázní – Chodová Planá is closed 26 – 30 April and, by day, Mariánské Lázně – Lipová u Chebu 22 – 26 February and 26 – 30 November, with buses. The card has the regular timetable.',
        'notes': ['Every 2 h from Praha-Vysočany at S:15 and from Cheb at S:33.',
                  'This is the full line of Ex6 Cheb (Trains: long distance, your Ex6), for when the track goes on beyond Rokycany. The stop at Rokycany goes then, because the real train passes it; Praha-Vysočany and Praha hl. n. keep their times. 2 trains → 4.',
                  'Real: from Praha-Vysočany 12:15, 14:15 and 16:21, the 18:35 from Praha hl. n. comes from Ostrava and runs on to Karlovy Vary; from Cheb 12:33, 16:33 and 18:33, the 14:33 comes from Františkovy Lázně and runs on to Bohumín.',
                  'The trains cross each other at Plzeň hl. n. and at Chodová Planá, a passing track without a stop, and P1Z at Vranov u Stříbra. Beyond Pňovany most of the line is single track.',
                  'Turns: 1 h 07 min at Cheb, 45 min at Praha-Vysočany. A round takes 8 h.',
                  'Start: the two new trains at Praha-Vysočany, for the two S:15 departures after those of your two trains.',
                  'To build: Rokycany – Plzeň – Stříbro – Planá u Mariánských Lázní – Mariánské Lázně – Cheb, with P1Z. Cheb – Lipová u Chebu needs two tracks: Ex6 and P1Z meet there every hour (S:35 and L:22).',
                  'Vehicles: as in your game, a ČD 193 with the five InterJet coaches and two or three more.', MORE],
    },
]
LEFT_OUT = {
    'Cheb – Aš – Selb-Plößberg: early and late trains': '17210 17213 20870 20886 20887 20890',
    'Cheb 5:27 – Plesná and back': '20998 20999',
    'Cheb – Luby: the late train': '27220',
    'Cheb – Mariánské Lázně: the late train': '7365',
    'Ex6: trains on a part of the line and to Františkovy Lázně': '568',
}
NOT_MODELLED = [
    '<b>Cheb – Aš:</b> the early and late trains, among them Aš 6:33 and 22:30 – Selb-Plößberg, Schirnding 21:15 – Aš město and Cheb 22:59 – Aš město.',
    '<b>Cheb 5:27 – Plesná</b> and back at 5:58, <b>Cheb 23:14 – Luby u Chebu</b> and <b>Cheb 22:55 – Mariánské Lázně:</b> once a day.',
    '<b>Ex6 to Františkovy Lázně and Karlovy Vary:</b> once a day each. The train Bohumín 7:02 – Praha – Františkovy Lázně (13:36) goes back at 14:24, the one Ostrava 15:10 – Praha – Karlovy Vary (22:22) at 5:43. Here they end at Cheb. Plzeň hl. n. 6:04 – Cheb is an early train.',
    '<b>Aš – Hranice v Čechách:</b> only at weekends and on holidays, all year (from Aš 10:15, 14:15 and 16:15; from Hranice 11:18, 15:18 and 17:18).',
    '<b>Trains on other pages:</b> P1Z Plzeň – Mariánské Lázně – Cheb – Karlovy Vary on Tachovsko; U2 Cheb – Karlovy Vary – Klášterec nad Ohří, R15 Praha – Karlovy Vary – Cheb and the trains Mariánské Lázně – Bečov nad Teplou – Karlovy Vary on Karlovarsko; the built part of Ex6, up to Rokycany, on Trains: long distance.',
]
SHARED = {
    A_AS: ['Cheb – Františkovy Lázně: from Cheb at L:40 (to Selb-Plößberg), S:05 (to Bad Brambach) and S:50 (to Aš město); back into Cheb at S:20, L:55 and L:05.',
           'At Aš the short train from Aš město (in L:47) meets the train to Cheb (L:51), and the train from Cheb (in S:11) the short train to Aš město (S:15).'],
    A_BB: ['Cheb – Františkovy Lázně also has the trains to Aš.'],
    A_LU: ['Cheb – Tršnice also has U2, R15 (Karlovarsko) and P1Z (Tachovsko).'],
    A_SG: ['Cheb – Schirnding: R33 from Cheb at L:37 and 148 Selb-Plößberg at S:31, so there is a train about every hour.'],
    A_ML: ['Mariánské Lázně – Cheb: from Mariánské Lázně Os at L:19, P1Z (Tachovsko) at S:15 and Ex6 at L:07; from Cheb Os at L:59, P1Z at L:19 and Ex6 at S:33.'],
    A_EX: ['P1Z (Tachovsko) uses the same track Plzeň – Cheb. Cheb needs six platform tracks for all its lines: six trains stand there at L:27.'],
}
TO_CHECK = [
    '<b>148 Aš město:</b> two real trains each way between Cheb and Aš město from 12:00 to 20:00, four here, with the same 2 trains. The other way: only the short trains Aš – Aš město with one train; Hazlov then has four trains each way, here eight, really six.',
]
WORKS = ('<b>Works in 2027.</b> The cards show the regular timetable. Buses run instead of the trains: 146 Skalná – Luby u Chebu 6 September – 15 October, from Tršnice 11 September – 10 October; 147 Františkovy Lázně – Vojtanov 1 – 25 June; 148 Františkovy Lázně – Hazlov 6 – 25 September; '
         'Cheb – Schirnding 5 – 14 April and, by day, 30 – 31 March and 18 – 25 November; Planá u Mariánských Lázní – Chodová Planá 26 – 30 April and, by day, Mariánské Lázně – Lipová u Chebu 22 – 26 February and 26 – 30 November. R33: from 20 March to 14 May most trains leave Cheb about half an hour earlier (L:04) and Schirnding about half an hour later (S:44).')
INV = {'33', '6'}
GONE = {}

if __name__ == '__main__':
    import jr27_chebsko as me
    k.main(me, 'chebsko')

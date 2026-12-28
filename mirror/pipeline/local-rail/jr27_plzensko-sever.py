"""Train cards of Plzeň-sever · Rokycansko (22 Dec 2026): P2 (full line), P2 Hořovice (full line), P2 Klatovy, P4, P22 Stupno, P21, P21 Mirošov, P31.
Shared part: jr27_plk.py. Notes: jr27_notes/plzensko-sever.md."""
import jr27_plk as k
from jr27_plk import AUTO, LEAVE, MORE

BE, HO, RO, PL, PR, KT = 'Beroun', 'Hořovice', 'Rokycany', 'Plzeň hl. n.', 'Přeštice', 'Klatovy'
PS, ML, ZI, BL, TM, HB = 'Plasy', 'Mladotice', 'Žihle', 'Blatno u Jesenice', 'Třemošná u Plzně', 'Horní Bříza'
ST, CH, EJ, PK, NZ, MI, MM = 'Stupno', 'Chrást u Plzně', 'Ejpovice', 'Příkosice', 'Nezvěstice', 'Mirošov', 'Mirošov město'
NY, HH = 'Nýřany', 'Heřmanova Huť'
A_P31 = 'Nýřany – Heřmanova Huť'
A_P2, A_P4, A_P22, A_P21 = 'Beroun – Rokycany – Plzeň – Přeštice', 'Plzeň – Plasy – Blatno u Jesenice', 'Plzeň – Chrást – Stupno', 'Rokycany – Příkosice – Nezvěstice'
IMP = 'important station'
X4, XR = 'crossing with the other P4 train', 'crossing with R25'


def make(by, wd):
    """P2 Klatovy: the way back of the unit. Os 7807 (Klatovy 6:40) 13 hours later as far as Přeštice, then with the P2 of 20:08 (Os 7823, 4 hours later) to Beroun.
    P22 Stupno: from Chrást on 2 min later, because it lets the train from Radnice in there."""
    by['back7816'] = k.joined('back7816', k.part(by['7807'], KT, PR, 780), k.part(by['7823'], PR, BE, 240))
    by['27343+'] = k.later(by['27343'], CH, ST, 2, '27343+')


k.MAKE.append(make)

LINES = [
    {
        'id': 'p2', 'later': 551, 'name': 'P2', 'area': A_P2, 'svc': ['1070', '3202'], 'inv_svcs': {'3202'}, 'every': 120, 'terminal': [BE, PR], 'couple_with': 'P2',
        'rep_out': '7820', 'rep_in': '7823',
        'couple': {('in', PR): ('P2 Klatovy', 1)}, 'couples': {(PR, 68): ('P2 Klatovy', 1)},
        'wait_points': {('out', HO): 'Ex36 overtakes', ('in', HO): 'Ex36 overtakes', ('out', RO): IMP, ('in', RO): IMP, ('out', PL): IMP, ('in', PL): IMP},
        'real_nums': [(BE, PR, '7802 7804 7808 7810 7812 7816 7820 7824 7828 7830'), (PR, BE, '7801 7803 7809 7811 7815 7819 7823 7827 7831')],
        'notes': ['Every 2 h from Beroun at S:14 and from Přeštice at S:08. With P2 Hořovice, Rokycany – Plzeň – Přeštice has a train every hour.',
                  'This is the full line of S70 (Trains: PID, your Os170/1), for when the track goes on beyond Rokycany. Beroun and Rokycany keep their times, and it needs no train more: the 1 h 54 min at Rokycany become the way to Přeštice and back.',
                  'Přeštice towards Beroun: “Couple with P2 Klatovy, wait up to 1 min”. Once in 8 hours (20:08) that train joins here, in front. In the other hours this train waits that 1 min and goes alone; it makes the minute up on the way.',
                  'The real 14:14 from Beroun is two units: one stays at Přeštice (this line), the other runs on to Klatovy (P2 Klatovy). The 18:14 and the later trains end at Plzeň hl. n.',
                  'Turns: 21 min at Přeštice, 28 min at Beroun.',
                  'To build: Rokycany – Plzeň hl. n. – Přeštice. Plzeň hl. n. – Klatovy is single track: P2 and P2 Hořovice cross at Plzeň-Valcha, a passing track without a stop; Přeštice needs three tracks. Plzeň hl. n. needs eight platform tracks for all its lines; your station has ten.',
                  'Vehicles: one ČD 650.2 RegioPanter per train, two cars: 650.2 + 651.2. Yours are two units coupled; with the full line the second units can go to P2 Klatovy and P2 Hořovice.', MORE],
    },
    {
        'id': 'p2h', 'later': 1579, 'name': 'P2 Hořovice', 'area': A_P2, 'svc': ['1070', '3202'], 'inv_svcs': {'3202'}, 'every': 120, 'terminal': [HO, PL, RO, PR], 'circuit': True, 'B': PR,
        'legs': ['7818', '7855', '7856', '7857', '7874', '7825'], 'turns': [10, 10, 9, 10, 10, 10],
        'wait_points': {('7818', RO): IMP, ('7825', RO): IMP, ('7874', PL): IMP, ('7825', PL): IMP},
        'real_nums': [(HO, PL, '7800 7806 7814 7818 7822 7826'), (PL, RO, '7849 7851 7853 7855 7857 7859'), (RO, PL, '7842 7850 7852 7854 7856'), (RO, PR, '7870 7872 7874 7876'),
                      (PR, HO, '7805 7817 7821 7825 7871 7873 7875 7877 7861')],
        'notes': ['The other hours of P2, one round for all of them, as the real units run: Hořovice L:12 – Plzeň (Sp), Plzeň S:03 – Rokycany – Plzeň (Sp), Plzeň L:03 – Rokycany (Sp), Rokycany S:03 – Přeštice, Přeštice L:08 – Hořovice.',
                  'This is the full line of Os Hořovice – Rokycany (Trains: PID, your Os170/2), for when the track goes on beyond Rokycany. Hořovice and Rokycany towards Hořovice keep their times; 1 train → 3.',
                  'The Sp trains of the peak Rokycany – Plzeň run every hour here: from Rokycany at :42, from Plzeň at :03. In reality there are five and six of them between 12:00 and 20:00.',
                  'The real 13:36 from Hořovice runs through to Přeštice; here the train at L:12 ends at Plzeň, as the real 15:12 and 17:12 do, and P2 Hořovice to Přeštice starts at Rokycany.',
                  'Dobřany zastávka has one train each way in the afternoon in reality; this line stops there every 2 h.',
                  'Turns: 49 min at Hořovice, 9 – 10 min at Plzeň hl. n., 27 and 48 min at Rokycany, 19 min at Přeštice. A round takes 6 h.',
                  'Start: one train at Hořovice for each of three L:12 departures in a row; the first is back for the fourth.',
                  'To build with P2. Rokycany has six tracks in your game, enough for all lines.',
                  'Vehicles: one ČD 650.2 RegioPanter per train, two cars: 650.2 + 651.2.', MORE],
    },
    {
        'id': 'p2k', 'name': 'P2 Klatovy', 'area': A_P2, 'svc': ['1070', '3202'], 'inv_svcs': {'3202'}, 'every': 480, 'terminal': [BE, KT], 'couple_with': 'P2',
        'legs': ['7816', 'back7816'],
        'wait_points': {('7816', HO): 'Ex36 overtakes', ('back7816', HO): 'Ex36 overtakes', ('7816', RO): IMP, ('back7816', RO): IMP, ('7816', PL): IMP, ('back7816', PL): IMP,
                        ('7816', PR): 'P2 parts here', ('back7816', PR): 'P2 joins here'},
        'real_nums': [(BE, KT, '7816'), (KT, BE, '7807')], 'shared_trains': '7816',
        'notes': ['The unit that runs on to Klatovy, once in 8 hours: Beroun 14:14 – Přeštice 15:47/15:52 – Klatovy 16:19, all real minutes. By day it is the only train at Točník, Dehtín and Červené Poříčí.',
                  'Between Beroun and Přeštice it runs coupled with P2 and leads. At Přeštice P2 turns back and this train goes on. “Couple with” goes on P2 only (Přeštice towards Beroun); here there is nothing to set. Both lines need the same stops in the same order Beroun – Přeštice.',
                  'The way back is made up: it leaves Klatovy at 19:40 with the minutes of the real 6:40, joins the P2 of 20:08 at Přeštice and is at Beroun at 21:46, in time for the next round. The real unit comes back in the morning and runs to Hořovice.',
                  'Turns: 3 h 21 min at Klatovy, 28 min at Beroun. One train. Start it at Klatovy.',
                  'To build with P2 and R16: Přeštice – Klatovy. The platforms Beroun – Přeštice must hold four cars.',
                  'Vehicles: one ČD 650.2 RegioPanter per train, two cars: 650.2 + 651.2.', LEAVE],
    },
    {
        # real units: 7669 → 7604 → 7613, 7647 → 7648 → 7675 (vagonweb): the units change between the Blatno and the Plasy trains at Plzeň
        'id': 'p4', 'name': 'P4', 'area': A_P4, 'svc': '3204', 'inv_svcs': {'3204'}, 'every': 120, 'terminal': [PL, BL, PS], 'circuit': True, 'B': BL,
        'legs': ['7606', '7615', '7648', '7673'], 'turns': [3, 10, 10, 10],
        'wait_points': {('7606', TM): X4, ('7615', TM): X4, ('7648', TM): X4, ('7673', TM): X4, ('7606', HB): XR, ('7673', HB): XR, ('7615', ML): XR, ('7615', PS): 'crossing with the train to Plasy'},
        'real_nums': [(PL, BL, '7600 7602 7642 7644 7604 7606 7610 7612'), (BL, PL, '7601 7605 7609 7641 7611 7645 7647 7613 7615'), (PL, PS, '7660 7662 7664 7666 7646 7648 7668 7670'),
                      (PS, PL, '7661 7665 7667 7669 7673 7675 7651')],
        'notes': ['Two trains every 2 h from Plzeň hl. n.: L:11 to Blatno u Jesenice and S:20 to Plasy, so Plzeň – Plasy has a train every hour. Back into Plzeň at L:38 from Blatno and at S:47 from Plasy.',
                  'One line for both: the real units change between the Blatno and the Plasy trains at Plzeň. That saves a train.',
                  'The real 15:11 and 17:11 run to Blatno, the 13:11 ends at Mladotice and the 19:11 at Žihle; here every one runs to Blatno. Between them R25 stops at Plasy and Žihle every 2 h.',
                  'Turns: 4 min at Blatno u Jesenice (in :24, out :28, as in reality), 1 h 07 min at Plasy, 42 and 24 min at Plzeň hl. n. A round takes 6 h, so 3 trains.',
                  'Start: one train at Plzeň hl. n. for each of three L:11 departures in a row; the first is back for the fourth.',
                  'To build: Plzeň hl. n. – Plasy – Blatno u Jesenice. Single track with two tracks at Třemošná u Plzně, Horní Bříza, Plasy, Mladotice and Žihle. At Horní Bříza and Mladotice P4 stops at the platform next to the station building in both directions; R25 passes on the other track. Your empty line Os160/1 can carry it.',
                  'Vehicles: ČD 847 RegioFox (847 + 847b) and 844 RegioShark: the Blatno trains are mostly 847, the Plasy trains 844. Two 847 and one 844 come closest.', LEAVE],
    },
    {
        'id': 'p22s', 'name': 'P22 Stupno', 'area': A_P22, 'svc': '3222', 'inv_svcs': {'3222'}, 'every': 120, 'terminal': [PL, ST],
        'legs': ['27343+', '27342'],
        'wait_points': {('27343+', CH): 'crossing with P13 + P22 to Plzeň', ('27342', CH): 'crossing with P13 + P22 to Radnice',
                        ('27343+', EJ): 'the train stands here', ('27342', EJ): 'the train stands here'},
        'real_nums': [(PL, ST, '27341 27343 27375'), (ST, PL, '27340 27342 27372')],
        'notes': ['The peak trains Plzeň hl. n. – Stupno, between the trains to Radnice (P13 + P22 on Tachovsko): from Plzeň at S:11, from Stupno at L:10. Together Plzeň – Stupno has a train every hour.',
                  'Real: from Plzeň 14:11 and 16:11 (school days) and 18:15 to Chrást u Plzně zastávka; from Stupno 15:04 and 17:10, from Chrást zastávka 19:21.',
                  'It stands 2 – 3 min at Ejpovice; if your track from Dýšina comes in there on the Plzeň side, it turns round, as P13 + P22 does.',
                  'It waits 6 min at Chrást u Plzně, 2 min longer than in reality, until the train from Radnice is in.',
                  'Turns: 18 min at Stupno, 25 min at Plzeň hl. n. One train.',
                  'To build with P22: Ejpovice – Chrást u Plzně – Stupno, two tracks at Chrást. Your empty line Os176/2 can carry it.',
                  'Vehicles: one ČD 847 RegioFox per train: 847 + 847b.', LEAVE],
        'works': 'Works in 2027: Chrást u Plzně – Radnice is closed 24 May – 22 June, with buses. The card has the regular timetable.',
    },
    {
        'id': 'p21', 'name': 'P21', 'area': A_P21, 'svc': '3221', 'inv_svcs': {'3221'}, 'every': 60, 'terminal': [RO, NZ],
        'rep_out': '27818', 'rep_in': '27823', 'min_turn': 5,
        'wait_points': {('out', PK): 'crossing with the train to Rokycany', ('in', PK): 'crossing with the train to Nezvěstice', ('out', MI): 'crossing with P21 Mirošov', ('in', MI): 'crossing with P21 Mirošov'},
        'real_nums': [(RO, NZ, '27800 27802 27804 27808 27810 27812 27814 27816 27818 27820 27824 27830 27832 27834 27836'),
                      (NZ, RO, '27803 27807 27811 27813 27815 27819 27821 27823 27827 27829 27831 27833 27837 27839 27841 27843')],
        'notes': ['Every hour from Rokycany at :35 and from Nezvěstice at :33, the pattern of the real afternoon peak. The trains cross at Příkosice every hour.',
                  'Between 12:00 and 20:00 five real trains each way run the whole line; the 12:35 and 17:35 from Rokycany and the 14:02 and 18:02 from Příkosice run only Rokycany – Příkosice.',
                  'Turns: 8 min at Nezvěstice, 12 min at Rokycany. 2 trains.',
                  'To build: Mirošov město – Příkosice – Nezvěstice (Rokycany – Mirošov město is there). Two tracks at Příkosice; Mirošov has them already. At Rokycany P21 Mirošov stands on track 4 from L:00 to L:58, so P21 needs another one; track 6 reaches the branch too.',
                  'Vehicles: one ČD 844 RegioShark per train, two cars: 844 + 844b.', AUTO],
        'works': 'Works in 2027: Příkosice – Nezvěstice is closed 4 – 23 September and Rokycany – Příkosice 1 – 8 October, with buses. The card has the regular timetable.',
    },
    {
        'id': 'p21m', 'name': 'P21 Mirošov', 'area': A_P21, 'svc': '3221', 'inv_svcs': {'3221'}, 'every': 120, 'terminal': [RO, MM],
        'rep_out': '27858', 'rep_in': '27857',
        'wait_points': {('out', MI): 'crossing with P21 to Rokycany', ('in', MI): 'crossing with P21 to Nezvěstice'},
        'real_nums': [(RO, MM, '27854 27856 27858 27860 27862'), (MM, RO, '27851 27855 27857 27859')],
        'notes': ['The short trains Rokycany – Mirošov město: from Rokycany at L:58, from Mirošov město at S:44. This line can run today: the track is there the whole way.',
                  'Real: from Rokycany 13:58 and 15:58, from Mirošov město 14:44, on school days; every workday also 19:35 from Rokycany and 20:07 from Mirošov město. The unit of the 15:58 has no short train back.',
                  'Turns: 32 min at Mirošov město, 58 min at Rokycany. One train, a unit of its own as in reality.',
                  'When P21 runs, the two meet at Mirošov; until then the times there do no harm.',
                  'Vehicles: one ČD 844 RegioShark, two cars: 844 + 844b. None stands free in your game, so one has to be bought.', LEAVE],
        'game': {'line': 2104, 'trains': 'trains 0 → 1: one new 844 + 844b'},
        'works': 'Works in 2027: Rokycany – Příkosice is closed 1 – 8 October, with buses. The card has the regular timetable.',
    },
    {
        'id': 'p31', 'name': 'P31', 'area': A_P31, 'svc': '3231', 'inv_svcs': {'3231'}, 'every': 120, 'terminal': [NY, HH], 'typed_legs': 2, 'min_turn': 5,
        'legs': ['27424', '27423', '27426', '27425'],
        'wait_points': {},
        'stay': {(NY, f'towards {HH}'): 'terminus, stop type terminal (everyone gets off), 25 and 10 min', (HH, f'towards {NY}'): 'terminus, stop type terminal (everyone gets off), 5 and 20 min'},
        'slots': {(NY, f'towards {HH}'): ([40, 85], 'L:40 and S:25'), (HH, f'towards {NY}'): ([0, 60], ':00 every hour')},
        'stations': 'Nýřany – Kamenný Újezd u Nýřan (x) – Blatnice u Nýřan (x) – Rochlov (x) – Přehýšov (x) – Heřmanova Huť, then the same back.',
        'real_nums': [(NY, HH, '27400 27402 27404 27408 27410 27412 27414 27418 27420 27424 27426 27430 27432 27434 27438 27440'),
                      (HH, NY, '27401 27403 27405 27407 27411 27413 27415 27417 27419 27421 27423 27425 27427 27429 27431 27435')],
        'notes': ['Every hour: from Heřmanova Huť at :00, from Nýřany at L:40 and S:25, as in the real afternoon. At Nýřany it meets the P3 trains (Plzeň-jih).',
                  'Turns: 5 min and 20 min at Heřmanova Huť, 10 and 25 min at Nýřany. One train, as in reality.',
                  'To build: Nýřany – Heřmanova Huť; Nýřany needs four tracks for all its lines.',
                  'Vehicles: one ČD 844 RegioShark per train, two cars: 844 + 844b.', LEAVE],
        'works': 'Works in 2027: buses replace the trains Nýřany – Heřmanova Huť 18 January – 31 December. The card has the annual timetable.',
    },
]
W180 = 'buses replace the trains Plzeň – Nýřany 18 January – 5 August 2027, Nýřany – Chotěšov 5 August – 31 December and Nýřany – Heřmanova Huť 18 January – 31 December.'
LEFT_OUT = {
    'P2: early and late Os Plzeň – Rokycany': '7840 7841 7843 7845 7846 7833',
    'P4: Žihle 5:10 – Blatno u Jesenice': '7680',
    'P21: Mirošov 6:17 – Příkosice (school days)': '27852',
}
NOT_MODELLED = [
    '<b>P2:</b> the early Os Plzeň hl. n. 0:53, 5:00 and 7:11 – Rokycany, Rokycany 4:27 and 6:41 – Plzeň, and the late Plzeň 22:47 – Hořovice.',
    '<b>Sp Klatovy – Plzeň – Rokycany</b> (Klatovy 8:28 and 10:28, Rokycany 10:26 and 12:26): full R16 trains that turn at Rokycany, in hours without an R16. The R16 cards on Klatovsko run at the same minutes every hour.',
    '<b>P4:</b> Žihle 5:10 – Blatno u Jesenice. The early Žihle – Plzeň – Nýřany and Nýřany – Žihle run on the P4 card without their Nýřany end.',
    '<b>P21:</b> Mirošov 6:17 – Příkosice (school days). The Sp Plzeň hl. n. 13:25 – Nezvěstice and Nezvěstice 6:33 – Plzeň hl. n. and the late trains from and to Plzeň run on the P21 card without their Plzeň end. In reality a second 844 joins the 13:25 at Rokycany.',
    '<b>Rakovník – Kralovice u Rakovníka</b> (your empty Os162): trains only at weekends and on holidays.',
    '<b>On other pages:</b> S70 Beroun – Rokycany and Os Hořovice – Rokycany on Trains: PID, the built parts of P2 and P2 Hořovice; R16 on Klatovsko, its built part on Trains: long distance; P22 to Radnice on Tachovsko; P1J on Plzeň-jih; S57 Rakovník – Blatno u Jesenice on Berounsko · Rakovnicko.',
    '<b>R25 Plzeň – Plasy – Žihle – Blatno u Jesenice – Most:</b> belongs to the Ústecký kraj (Lounsko · Chomutovsko). <b>Ex6 Praha – Plzeň – Cheb:</b> runs to Rokycany on Trains: long distance; the rest belongs to the Karlovarský kraj, which has no page yet.',
]
SHARED = {
    A_P2: ['Rokycany – Plzeň every hour: the Os at :03 (P2 in odd hours, P2 Hořovice in even hours), the Sp at :42 (P2 Hořovice). Back from Plzeň hl. n. at :41 (Os) and :03 (Sp). R16, Ex6 and Ex36 use the same track.', 'Plzeň – Přeštice every hour: from Plzeň hl. n. at :20, from Přeštice at :08. R16 (Klatovsko) runs there every hour too.'],
    A_P4: ['Plzeň hl. n. – Plasy: P4 at L:11 and S:20, R25 at S:06. Back into Plzeň: P4 at L:38 and S:47, R25 at L:52.'],
    A_P22: ['Plzeň hl. n. – Stupno: L:09 to Radnice (P13 + P22, Tachovsko), S:11 to Stupno (P22 Stupno).'],
    A_P21: ['Rokycany – Mirošov město: P21 every hour at :35, P21 Mirošov every 2 h at L:58.'],
    A_P31: ['At Nýřany the L:40 leaves after the P3 from Plzeň (in L:36), the S:25 after the P3 Sp (in S:21).'],
}
DELETE = {
    1594: 'Os160/1 Plzeň hl. n. – Žihle is empty: use it for P4.', 1595: 'Os160/2 Plzeň hl. n. – Mladotice is empty, and P4 is one line: it can go.', 1596: 'Os160/3 Plzeň hl. n. – Plasy is empty, and P4 is one line: it can go.',
    1600: 'Os176/2 Plzeň hl. n. – Chrást u Plzně zastávka is empty: use it for P22 Stupno.', 1599: 'Os176/1 Plzeň hl. n. – Radnice is empty: these trains run through to Bezdružice (P13 + P22 on Tachovsko), so it can go.',
    1007: 'Os162 Rakovník – Kralovice u Rakovníka has no trains, and none run on workdays: it can stay empty.',
}
TO_CHECK = [
    '<b>P2 Klatovy:</b> it couples with one P2 in four, once in 8 hours, as the real train does. The other way: a train of its own Přeštice – Klatovy at the same minutes, without coupling; then everyone changes at Přeštice. This coupling has not run in the game yet; try it on a copy of the save first.',
    '<b>P2 Hořovice:</b> one line of 3 trains. The other way: a line Hořovice – Přeštice without the Sp Rokycany – Plzeň, 2 trains; the Sp trains of the peak then have no line.',
    '<b>P21:</b> every hour to Nezvěstice, where five real trains each way run between 12:00 and 20:00. Every second train could turn at Příkosice; that saves no train.',
    '<b>P31 and the closure of 2027:</b> ' + W180 + ' No bus timetable is published. The card shows the annual timetable.',
]
WORKS = ('<b>Works in 2027.</b> P31: ' + W180 + ' The card shows the annual timetable. Closures of a few weeks, with buses: P22 Chrást u Plzně – Radnice 24 May – 22 June; P21 Příkosice – Nezvěstice 4 – 23 September and Rokycany – Příkosice 1 – 8 October. '
         'The cards show the regular timetable.')
INV = {'3202', '3204', '3221', '3222', '3231'}
GONE = {}

if __name__ == '__main__':
    import importlib
    k.main(importlib.import_module('jr27_plzensko-sever'), 'plzensko-sever')

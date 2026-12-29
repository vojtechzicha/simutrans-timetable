"""Train cards of Plzeň-jih (22 Dec 2026): P1J Horažďovice, P1J Horažďovice extra, P1J Nepomuk, P1J Kozolupy – Blovice, P3 Os, P3 Sp, P3 Nýřany, P12.
Shared part: jr27_plk.py. Notes: jr27_notes/plzen-jih.md."""
import jr27_plk as k
from jr27_plk import AUTO, LEAVE, MORE

JP, PL, NE, HD, BV, KO = 'Plzeň-Jižní Předměstí', 'Plzeň hl. n.', 'Nepomuk', 'Horažďovice předměstí', 'Blovice', 'Kozolupy'
DM, DO, NY, SK, VJ, HY = 'Domažlice město', 'Domažlice', 'Nýřany', 'Staňkov', 'Vejprnice', 'Holýšov'
BT = 'Blatná'
XS, XO, XP = 'crossing with P3 Sp', 'crossing with the other train of the line', 'crossing with P3'
A_P1, A_P3, A_P12 = 'Plzeň – Nepomuk – Horažďovice předměstí', 'Plzeň – Nýřany – Domažlice', 'Nepomuk – Blatná'


def make(by, wd):
    """P1J Horažďovice: the real trains of the even hours stop at Velký Bor or at Jetenovice, this line at both. P1J Horažďovice extra: the way back is the train of 16:49 three hours later.
    P1J Nepomuk: the way back at 18:08 with the 4 min at Plzeň hl. n. of the 16:08 (P13 + P22 leaves 3 min behind it).
    P3 Sp: the way back stops at Dolní Kamenice, as the real 12:30 does."""
    by['8917+'] = k.with_stops(by['8917'], 'Jetenovice')
    by['back8919'] = k.joined('back8919', k.part(by['8916'], HD, PL, 180), k.part(by['8940'], PL, JP, 240))
    by['back8939'] = k.shifted(by['8940'], 120, 'back8939')
    by['7425+'] = k.with_stops(by['7425'], 'Dolní Kamenice')


k.MAKE.append(make)

LINES = [
    {
        'id': 'p1h', 'name': 'P1J Horažďovice', 'area': A_P1, 'svc': '3201', 'inv_svcs': {'3201'}, 'every': 120, 'terminal': [JP, HD],
        'rep_out': '8917+', 'rep_in': '8916', 'min_turn': 5,
        'wait_points': {},
        'real_nums': [(JP, HD, '8903 8907 8909 8911 8915 8917 8921 8923'), (HD, JP, '8900 8902 8906 8910 8912 8914 8916 8918')],
        'notes': ['Every 2 h from Plzeň-Jižní Předměstí at S:03 and from Horažďovice předměstí at S:49. With P1J Horažďovice extra and P1J Nepomuk, Plzeň – Nepomuk has a train every hour.',
                  'The real trains of 14:03, 16:03 and 18:03; the 12:03 ends at Nepomuk. The even-hour trains stop at Jetenovice or at Velký Bor or at neither; this line stops at both on request.',
                  'Turns: 1 h 40 min at Horažďovice předměstí, 8 min at Plzeň-Jižní Předměstí.',
                  'To build: Plzeň – Nepomuk – Horažďovice předměstí, double track. Horažďovice předměstí needs four tracks for all its lines, Plzeň-Jižní Předměstí three. Your empty line Os191/1 can carry it.',
                  'Vehicles: two ARRIVA 650 RegioPanter coupled, two cars each.', LEAVE],
        'works': 'Works in 2027: Nepomuk – Plzeň-Koterov is closed 6 – 24 August, with buses. The card has the regular timetable.',
    },
    {
        'id': 'p1x', 'name': 'P1J Horažďovice extra', 'area': A_P1, 'svc': '3201', 'inv_svcs': {'3201'}, 'every': 240, 'terminal': [JP, HD],
        'legs': ['8919', 'back8919'], 'min_turn': 5,
        'wait_points': {},
        'real_nums': [(JP, HD, '8913 8919'), (HD, JP, '8934 8936 8940 8944')],
        'notes': ['Every second odd hour the train from Plzeň runs on to Horažďovice předměstí, as the real 13:01 and 17:01 do. In the other odd hours it ends at Nepomuk (P1J Nepomuk).',
                  'The way back at L:49 is made up. In reality five trains run out between 12:00 and 20:00 and four come back; the fifth stays at Horažďovice. From Nepomuk on it takes the place of the real 16:08.',
                  'Turns: 1 h 37 min at Horažďovice předměstí, 8 min at Plzeň-Jižní Předměstí. One train.',
                  'To build with P1J Horažďovice.',
                  'Vehicles: two ARRIVA 650 RegioPanter coupled, two cars each.', LEAVE],
        'works': 'Works in 2027: Nepomuk – Plzeň-Koterov is closed 6 – 24 August, with buses. The card has the regular timetable.',
    },
    {
        'id': 'p1n', 'name': 'P1J Nepomuk', 'area': A_P1, 'svc': '3201', 'inv_svcs': {'3201'}, 'every': 240, 'terminal': [JP, NE],
        'rep_out': '8939', 'rep_in': 'back8939', 'min_turn': 5,
        'wait_points': {},
        'real_nums': [(JP, NE, '8931 8933 8937 8939 8941'), (NE, JP, '8930 8932 8904 8908 8938 8942')],
        'notes': ['Plzeň-Jižní Předměstí 15:03 and 19:03 – Nepomuk, back at 14:08 and 18:08, the real trains; the pattern repeats every 4 h, between the trains of P1J Horažďovice extra.',
                  'Turns: 2 h 18 min at Nepomuk, 10 min at Plzeň-Jižní Předměstí. One train.',
                  'To build with P1J Horažďovice. Nepomuk needs a track where it can stand while R31 and P1J pass.',
                  'Vehicles: two ARRIVA 650 RegioPanter coupled, two cars each.', LEAVE],
        'works': 'Works in 2027: Nepomuk – Plzeň-Koterov is closed 6 – 24 August, with buses. The card has the regular timetable.',
    },
    {
        'id': 'p1k', 'name': 'P1J Kozolupy – Blovice', 'area': A_P1, 'svc': '3201', 'inv_svcs': {'3201'}, 'every': 120, 'terminal': [KO, BV],
        'rep_out': '8959', 'rep_in': '8958',
        'wait_points': {},
        'real_nums': [(KO, BV, '8953 8955 8957 8959 8961'), (BV, KO, '8954 8956 8958 8960')],
        'notes': ['Every 2 h from Kozolupy at S:10 and from Blovice at L:03, between the hourly trains to Nepomuk.',
                  'Real: from Kozolupy 14:10, 16:10 and 18:10 (this one runs on to Nepomuk) and Plzeň-Jižní Předměstí 12:21; from Blovice 13:03, 15:03 and 17:03.',
                  'Turns: 10 min at Blovice, 22 min at Kozolupy. One train.',
                  'To build: Kozolupy – Plzeň – Blovice, double track. Your empty line Os177/2 can carry it.',
                  'Vehicles: one ARRIVA 650 RegioPanter, two cars.', LEAVE],
        'works': 'Works in 2027: Nepomuk – Plzeň-Koterov is closed 6 – 24 August, with buses. The card has the regular timetable.',
    },
    {
        'id': 'p3', 'name': 'P3', 'area': A_P3, 'svc': '3203', 'inv_svcs': {'3203'}, 'every': 120, 'terminal': [PL, DM],
        'rep_out': '7414', 'rep_in': '7427',
        'wait_points': {('out', VJ): XS, ('out', HY): XO, ('in', HY): XO, ('out', SK): 'Ex36 to Praha passes', ('in', SK): 'Ex36 to Furth im Wald passes', ('out', DO): XS, ('in', NY): XS},
        'real_nums': [(PL, DM, '7404 7406 7410 7414 7418 7420 7422 7432 7434 7424'), (DM, PL, '7411 7419 7423 7427 7429 7433 7435 7437')],
        'notes': ['The Os every 2 h from Plzeň hl. n. at L:20 and from Domažlice město at L:21. With P3 Sp, Plzeň – Domažlice has a train every hour.',
                  'Real: from Plzeň 13:20, 15:20, 17:20 and 19:20 (and the 18:20); back from Domažlice město 17:21 and 19:21, and 13:26 and 15:26 from Domažlice.',
                  'It stands 10 min at Staňkov both ways, where Ex36 comes by.',
                  'Turns: 44 min at Domažlice město, 41 min at Plzeň hl. n. 2 trains.',
                  'To build: Plzeň-Jižní Předměstí – Nýřany – Domažlice – Domažlice město, single track. The trains cross at Vejprnice, Nýřany, Holýšov, Staňkov and Domažlice, and Ex36 crosses P3 Sp at Chotěšov výhybna, a passing track without a stop. Nýřany needs four tracks, Staňkov three, Domažlice four, Domažlice město three. Your empty line Os180/1 can carry it.',
                  'Vehicles: ARRIVA 848 (likely, no source names the type yet).', LEAVE],
        'works': 'Works in 2027: buses replace the trains Plzeň – Nýřany 18 January – 5 August and Nýřany – Chotěšov 5 August – 31 December. The card has the annual timetable.',
    },
    {
        'id': 'p3s', 'name': 'P3 Sp', 'area': A_P3, 'svc': '3203', 'inv_svcs': {'3203'}, 'every': 120, 'cat': 'Sp', 'terminal': [PL, DM],
        'rep_out': '7416', 'rep_in': '7425+',
        'wait_points': {('out', NY): XP, ('out', SK): XO, ('in', SK): XO, ('in', DO): XP, ('in', NY): 'crossing with Ex36 to Furth im Wald', ('in', VJ): XP},
        'real_nums': [(PL, DM, '7408 7412 7416'), (DM, PL, '7413 7415 7417 7421 7425')],
        'notes': ['The other hours: from Plzeň hl. n. at S:09 as Sp, which between Plzeň and Nýřany stops only at Jižní Předměstí and Skvrňany; from Domažlice město at S:31 as Os with all stops.',
                  'Real: from Plzeň 12:10, 14:09 and 16:09 (the first two end at Domažlice); from Domažlice město 12:30, 14:31 and 16:31.',
                  'Turns: 1 h 16 min at Domažlice město, 30 min at Plzeň hl. n. 2 trains.',
                  'To build with P3. Your empty line Os180/2 can carry it.',
                  'Vehicles: ARRIVA 848 (likely, no source names the type yet).', LEAVE],
        'works': 'Works in 2027: buses replace the trains Plzeň – Nýřany 18 January – 5 August and Nýřany – Chotěšov 5 August – 31 December. The card has the annual timetable.',
    },
    {
        'id': 'p3n', 'name': 'P3 Nýřany', 'area': A_P3, 'svc': '3203', 'inv_svcs': {'3203'}, 'every': 120, 'terminal': [PL, NY], 'typed_legs': 2, 'min_turn': 4,
        'legs': ['7448', '7449', {'cut': ('7436', PL, NY)}, '7447'],
        'wait_points': {},
        'stay': {(PL, f'towards {NY}'): 'terminus, stop type terminal (everyone gets off), 25 and 8 min', (NY, f'towards {PL}'): 'terminus, stop type terminal (everyone gets off), 4 and 24 min'},
        'slots': {(PL, f'towards {NY}'): ([50, 110], ':50 every hour'), (NY, f'towards {PL}'): ([10, 90], 'L:10 and S:30')},
        'stations': 'Plzeň hl. n. – Plzeň-Jižní Předměstí – Plzeň-Skvrňany – Vejprnice – Tlučná – Nýřany (Os); then Nýřany – Plzeň-Jižní Předměstí – Plzeň hl. n. (Sp); and again.',
        'real_nums': [(PL, NY, '7440 7442 7444 7446 7448 7436'), (NY, PL, '7441 7443 7445 7447 7449')],
        'notes': ['The peak trains Plzeň hl. n. – Nýřany, every hour at :50 with all stops; back at L:10 and S:30 as Sp, with a stop only at Plzeň-Jižní Předměstí.',
                  'Real: from Plzeň 12:30, 13:52, 14:45, 15:50 and 16:50 (this one runs on to Stod); from Nýřany 12:52 and 14:26 with all stops, 15:10 and 16:30 as Sp.',
                  'In odd hours it lets Ex36 pass at Vejprnice, where it has no stop: two tracks there.',
                  'Turns: 4 and 24 min at Nýřany, 8 and 25 min at Plzeň hl. n. One train.',
                  'To build with P3. Your empty line Os180/3 can carry it.',
                  'Vehicles: ARRIVA 848 (likely, no source names the type yet).', LEAVE],
        'works': 'Works in 2027: buses replace the trains Plzeň – Nýřany 18 January – 5 August and Nýřany – Chotěšov 5 August – 31 December. The card has the annual timetable.',
    },
    {
        'id': 'p12', 'name': 'P12', 'area': A_P12, 'svc': ['3212', '3112'], 'inv_svcs': {'3212'}, 'every': 120, 'terminal': [NE, BT],
        'rep_out': '27916', 'rep_in': '27919', 'min_turn': 5,
        'wait_points': {},
        'real_nums': [(NE, BT, '27902 27904 27906 27910 27912 27916 27920 27924'), (BT, NE, '27901 27903 27907 27911 27915 27917 27919 27921')],
        'notes': ['Every 2 h from Nepomuk at L:33 and from Blatná at S:48. The one unit runs the whole afternoon, as in reality.',
                  'Real: from Blatná 13:16, 14:48, 16:48 and 18:48; from Nepomuk 12:32, 14:00, 15:33 and 17:53. The 14:00 leaves at 13:33 here, the 17:53 at 17:33.',
                  'Turns: 37 min at Blatná, 8 min at Nepomuk. One train.',
                  'To build: Nepomuk – Kasejovice – Blatná. One train, so one track is enough. Your empty line Os192 has two entries near Blatná and can carry it.',
                  'Vehicles: one ČD 814 RegioNova: 914 + 814.0.', LEAVE],
        'works': 'Works in 2027: the line is closed 7 – 20 July, with buses. The card has the regular timetable.',
    },
]
LEFT_OUT = {
    'P1J: early and late trains': '8925 8950 8951 8952 8962 8963',
    'P1J: Sp Plzeň – Strakonice and back, Horažďovice předměstí 8:08 – Plzeň, and the trains Horažďovice předměstí – Strakonice': '1696 1697 1176 8071 8072',
    'P3: early and late trains': '7400 7401 7402 7403 7405 7407 7409 7426 7428 7430 7431 7480 7484',
}
NOT_MODELLED = [
    '<b>P1J:</b> the early Nepomuk 4:51 – Pňovany, Pňovany 6:07 – Nezvěstice and Nezvěstice 7:10 – Kozolupy; the late Plzeň hl. n. 20:14 – Kozolupy, Kozolupy 20:50 – Nepomuk and Plzeň-Jižní Předměstí 22:42 – Horažďovice předměstí.',
    '<b>Sp Plzeň hl. n. 14:58 – Nepomuk – Horažďovice předměstí – Strakonice</b> (16:16), one train a day: the unit of the P2 Sp Rokycany 13:42 – Plzeň goes on as this train. Back in the morning (Strakonice 5:45), and Horažďovice předměstí 8:08 – Plzeň. The Os Strakonice 17:51 – Horažďovice předměstí and Horažďovice předměstí 4:33 – Strakonice belong to it. The stations towards Strakonice have a train of their own every 4 hours, P1J Strakonice on Strakonicko.',
    '<b>P3:</b> the early trains until 7:30, the 21:20 and 22:47 from Plzeň hl. n., and Domažlice město 8:21 – Domažlice. Beyond Nýřany the 16:50 to Stod has no line of its own; P3 follows it at 17:20.',
    '<b>R31 Plzeň – Nepomuk – Horažďovice předměstí – České Budějovice</b> (every 2 h, Plzeň hl. n. S:04, back in at L:55) is on Strakonicko, one line with R11 to Brno.',
    '<b>On other pages:</b> Ex36 on Domažlicko; P31 Nýřany – Heřmanova Huť and P2 on Plzeň-sever · Rokycansko; P11 Klatovy – Horažďovice předměstí on Klatovsko; P32 Staňkov – Poběžovice on Domažlicko; P13 + P22, which shares Kozolupy – Plzeň, on Tachovsko.',
]
SHARED = {
    A_P1: ['Plzeň – Nepomuk every hour, from Plzeň-Jižní Předměstí at :03 (13:01 and 17:01). In even hours the train runs on to Horažďovice předměstí, in odd hours every second time.', 'From Nepomuk to Plzeň at L:11 from Horažďovice, and in even hours in turn at :08 from Nepomuk and at :11 from Horažďovice.', 'Plzeň – Blovice has a second train every 2 h: P1J Kozolupy – Blovice.'],
    A_P3: ['From Plzeň hl. n.: L:20 P3, S:09 P3 Sp, :50 to Nýřany. Back into Plzeň hl. n.: S:39 P3, L:39 P3 Sp, L:25 and S:42 from Nýřany. Ex36 passes from Plzeň at L:09 and into Plzeň at S:48.'],
    A_P12: ['At Nepomuk it comes in at L:25, 5 min before R31 to Plzeň, and leaves at L:33.'],
}
DELETE = {
    1591: 'Os191/1 Plzeň-Jižní Předměstí – Horažďovice předměstí is empty: use it for P1J Horažďovice.', 1590: 'Os177/2 Kozolupy – Blovice is empty: use it for P1J Kozolupy – Blovice.',
    1580: 'Os180/1 Plzeň hl. n. – Domažlice město is empty: use it for P3.', 1587: 'Os180/2 Plzeň hl. n. – Domažlice is empty: use it for P3 Sp.', 1588: 'Os180/3 Plzeň hl. n. – Nýřany is empty: use it for P3 Nýřany.',
    1701: 'Os192 Nepomuk – Blatná has two entries and no train: use it for P12.',
}
TO_CHECK = [
    '<b>P1J Horažďovice extra:</b> it takes the real 13:01 and 17:01 to their end, with a made-up way back. The other way: P1J Nepomuk every 2 h and no extra line, one train fewer; then Mileč – Velký Bor have four trains from Plzeň in the afternoon instead of five.',
    '<b>P3, P3 Sp and P3 Nýřany:</b> ' + 'buses replace the trains Plzeň – Nýřany 18 January – 5 August 2027 and Nýřany – Chotěšov 5 August – 31 December. No bus timetable is published. The cards show the annual timetable.',
    '<b>P3:</b> ARRIVA runs these trains since 13 December 2026. The 848 is the likely type, no source names it yet.',
]
WORKS = ('<b>Works in 2027.</b> P3, P3 Sp and P3 Nýřany: buses replace the trains Plzeň – Nýřany 18 January – 5 August 2027 and Nýřany – Chotěšov 5 August – 31 December. The cards show the annual timetable. '
         'Closures of a few weeks, with buses: P1J Nepomuk – Plzeň-Koterov 6 – 24 August; P12 Nepomuk – Blatná 7 – 20 July. The cards show the regular timetable.')
INV = {'3201', '3203', '3212'}
GONE = {}

if __name__ == '__main__':
    import importlib
    k.main(importlib.import_module('jr27_plzen-jih'), 'plzen-jih')

"""Train cards of Tachovsko (22 Dec 2026): P13 + P22 (Bezdružice – Plzeň – Radnice), P14, P1Z (Plzeň – Cheb – Karlovy Vary). Shared part: jr27_plk.py. Notes: jr27_notes/tachovsko.md."""
import jr27_plk as k
from jr27_plk import AUTO, LEAVE, MORE

BZ, PN, JP, PL, EJ, ST, RA = 'Bezdružice', 'Pňovany', 'Plzeň-Jižní Předměstí', 'Plzeň hl. n.', 'Ejpovice', 'Stupno', 'Radnice'
CR, BT = 'Chrást u Plzně', 'Brod nad Tichou'
PA, TA = 'Planá u Mariánských Lázní', 'Tachov'
CH, KV, VR = 'Cheb', 'Karlovy Vary', 'Vranov u Stříbra'
A_P13, A_P14, A_P1Z = 'Bezdružice – Plzeň – Radnice', 'Planá u Mariánských Lázní – Tachov', 'Plzeň – Cheb – Karlovy Vary'


def make(by, wd):
    """P13 + P22: the way back leaves Radnice between the real 15:59 and 18:05, the same minutes 3 min later than Os 27310, so that both turns fit into 4 hours.
    Dýšina-Horomyslice on request both ways: some real trains stop there. P1Z: Milíkov on request (its only trains run at 4:29 and 23:23)."""
    by['27313+'] = k.with_stops(by['27313'], 'Dýšina-Horomyslice')
    by['27310+'] = k.with_stops(k.shifted(by['27310'], 3), 'Dýšina-Horomyslice', num='27310+')
    by['1668+'], by['1669+'] = k.with_stops(by['1668'], 'Milíkov'), k.with_stops(by['1669'], 'Milíkov')


k.MAKE.append(make)

LINES = [
    {
        'id': 'p13', 'name': 'P13 + P22', 'area': A_P13, 'svc': ['3213', '3222'], 'inv_svcs': {'3213', '3222'}, 'every': 120, 'terminal': [BZ, RA],
        'legs': ['27313+', '27310+'], 'turns': [2, 2],
        'wait_points': {('27313+', PL): 'the number changes here', ('27310+', PL): 'the number changes here', ('27313+', ST): 'the train turns round here', ('27310+', ST): 'the train turns round here',
                        ('27313+', EJ): 'the train stands here', ('27310+', EJ): 'the train stands here', ('27313+', CR): 'crossing with P22 Stupno', ('27310+', CR): 'crossing with P22 Stupno'},
        'real_nums': [(BZ, RA, '27301 27303 27305 27307 27323 27309 27311 27313'), (RA, BZ, '27302 27304 27324 27354 27308 27310 27312 27328')],
        'notes': ['Every 2 h one train through Plzeň: from Bezdružice at S:01, Plzeň hl. n. L:07/L:09, Radnice S:00; back at S:02, Plzeň hl. n. S:52/S:54, Bezdružice L:59. One unit runs the whole way, as in reality.',
                  'Real: from Bezdružice 13:55, 16:01 and 18:01, and 12:01 as far as Plzeň; from Radnice 13:59, 15:59 and 18:05, and 12:05 as far as Plzeň. From Radnice it leaves 3 min after the 15:59 and 3 min before the 18:05.',
                  'A real round takes 4 h 06 min, with turns of 4 and 5 min. To fit into 4 h the turns are 2 min here. 2 trains, as in reality. A late train makes it up at Stupno and Ejpovice, where it stands 3 min each way.',
                  'It stops at Dýšina-Horomyslice on request; in reality some of these trains do.',
                  'The train turns round at Stupno. At Ejpovice it stands 3 min; if your track from Dýšina comes into Ejpovice on the Plzeň side, it turns round there too.',
                  'To build: Pňovany – Bezdružice, Plzeň – Ejpovice and Ejpovice – Chrást u Plzně – Stupno – Radnice, two tracks at Chrást. Your empty line Os177/1 can carry it.',
                  'Vehicles: one ČD 847 RegioFox per train: 847 + 847b.', LEAVE],
        'works': 'Works in 2027: Pňovany – Bezdružice is closed 1 April – 7 May (Pňovany – Trpísty also 11 – 18 October) and Chrást u Plzně – Radnice 24 May – 22 June, with buses. The card has the regular timetable.',
    },
    {
        'id': 'p14', 'name': 'P14', 'area': A_P14, 'svc': '3214', 'inv_svcs': {'3214'}, 'every': 60, 'terminal': [TA, PA],
        'rep_out': '7268', 'rep_in': '7269', 'min_turn': 5,
        'wait_points': {},
        'real_nums': [(TA, PA, '7250 7252 7254 7256 7258 7262 7264 7266 7268 7270 7272 7274 7276 7278 7280'), (PA, TA, '7251 7253 7255 7257 7259 7263 7265 7267 7269 7271 7273 7275 7277 7279 7281')],
        'notes': ['Every hour from Tachov at :32 and from Planá u Mariánských Lázní at :08. The real trains run at these minutes from 6:30 to 21:00, in most hours.',
                  'Turns: 9 min at Tachov, 20 min at Planá u Mariánských Lázní. One train all day, as in reality.',
                  'To build: Planá u Mariánských Lázní – Tachov. Tachov needs two tracks with P33 (Domažlicko).',
                  'Vehicles: one ČD 847 RegioFox: 847 + 847b.', AUTO],
        'works': 'Works in 2027: the line is closed 31 May – 4 June, with buses. The card has the regular timetable.',
    },
    {
        'id': 'p1z', 'name': 'P1Z', 'area': A_P1Z, 'svc': '3200', 'inv_svcs': {'3200'}, 'every': 120, 'cat': 'Sp', 'terminal': [PL, KV],
        'rep_out': '1668+', 'rep_in': '1669+',
        'wait_points': {('out', CH): 'the train turns round here', ('in', CH): 'the train turns round here', ('out', VR): 'crossing with Ex6 to Praha', ('in', VR): 'crossing with Ex6 to Cheb',
                        ('out', BT): 'crossing with the train to Plzeň', ('in', BT): 'crossing with the train to Karlovy Vary'},
        'real_nums': [(PL, KV, '1660 1664 1666 1668 1670 1672'), (KV, PL, '1661 1663 1665 1667 1669 1671')],
        'notes': ['Every 2 h from Plzeň hl. n. at L:08 and from Karlovy Vary at S:23, one unit the whole way. It is the only stopping train Plzeň – Stříbro – Planá – Mariánské Lázně by day.',
                  'The other stopping trains Cheb – Karlovy Vary are U2 on Karlovarsko.',
                  'Real: from Plzeň 13:08, 15:08, 17:08 and 19:08, from Karlovy Vary 12:23, 14:23 and 16:23.',
                  'The train turns round at Cheb. It crosses the other train of the line at Brod nad Tichou and Ex6 at Vranov u Stříbra.',
                  'It stops at Milíkov on request; in reality Milíkov has only an early and a late train (4:29 to Plzeň, 23:23 to Svojšín).',
                  'Turns: 46 min at Karlovy Vary, 19 min at Plzeň hl. n. A round takes 6 h, so 3 trains.',
                  'Start: one train at Plzeň hl. n. for each of three L:08 departures in a row; the first is back for the fourth.',
                  'To build: Plzeň – Stříbro – Planá u Mariánských Lázní – Cheb – Sokolov – Karlovy Vary. Your empty line Sp178 can carry it.',
                  'Vehicles: one ČD 650.2 RegioPanter per train, two cars: 650.2 + 651.2.', LEAVE],
        'works': 'Works in 2027: Planá u Mariánských Lázní – Chodová Planá is closed 26 – 30 April, with buses. The card has the regular timetable.',
    },
]
LEFT_OUT = {
    'P13 and P22: early and late trains': '27320 27321 27322 27327 27333 27350 27351 27360 27361 27380',
    'P1Z: early and late trains': '7303 7330 7331 7363',
}
NOT_MODELLED = [
    '<b>P13:</b> the early Bezdružice 4:01 – Pňovany, Pňovany 5:00 – Bezdružice, Svojšín 4:26 – Plzeň hl. n. and Chrást u Plzně zastávka 6:11 – Bezdružice, Plzeň-Křimice 7:51 – Plzeň hl. n. (school days) and the late Plzeň hl. n. 22:45 – Svojšín.',
    '<b>P22:</b> the early Radnice 4:19 and 6:24 – Plzeň, Plzeň hl. n. 5:24 – Radnice and the late 22:57 – Radnice.',
    '<b>P1Z:</b> Plzeň hl. n. 6:12 – Stříbro and Stříbro 6:57 – Plzeň (school days), Planá u Mariánských Lázní 5:45 – Karlovy Vary and Cheb 20:09 – Planá.',
    '<b>Svojšín – Bor</b> (Skviřín, Holostřevy): only an Sp Plzeň – Bělá nad Radbuzou on Saturdays from May to October.',
    '<b>On other pages:</b> P22 Stupno on Plzeň-sever · Rokycansko; P33 Domažlice – Tachov, which serves Bor, on Domažlicko; P1J Kozolupy – Blovice on Plzeň-jih.',
    '<b>Ex6 Praha – Plzeň – Stříbro – Planá – Cheb</b> and the local trains Mariánské Lázně – Cheb are on Chebsko, the trains Cheb – Karlovy Vary (U2) on Karlovarsko. The built part of Ex6, up to Rokycany, is on Trains: long distance.',
]
SHARED = {
    A_P13: ['Plzeň – Kozolupy: P13 + P22 and P1J Kozolupy – Blovice (Plzeň-jih), each every 2 h. Plzeň – Chrást – Stupno: P13 + P22 and P22 Stupno (Plzeň-sever · Rokycansko), each every 2 h, in turn.'],
    A_P14: ['At Planá u Mariánských Lázní it leaves at :08: after P1Z from Plzeň (in S:03) and from Karlovy Vary (in L:54).'],
    A_P1Z: ['Ex6 uses the same track Plzeň – Cheb.'],
}
DELETE = {1589: 'Os177/1 Plzeň hl. n. – Bezdružice is empty: use it for P13 + P22.', 1601: 'Sp178 Plzeň hl. n. – Karlovy Vary is empty: use it for P1Z.'}
TO_CHECK = [
    '<b>P13 + P22:</b> 2 trains with turns of 2 min at both ends. The other way: a third train; then each of them stands 2 h at Bezdružice and the station needs a second track.',
]
WORKS = ('<b>Works in 2027.</b> P13: Pňovany – Bezdružice is closed 1 April – 7 May, Pňovany – Trpísty again 11 – 18 October. P22: Chrást u Plzně – Radnice is closed 24 May – 22 June. P14: Planá – Tachov is closed 31 May – 4 June. '
         'P1Z: Planá – Chodová Planá is closed 26 – 30 April. Buses run instead; the cards show the regular timetable.')
INV = {'3200', '3213', '3214'}
GONE = {}

if __name__ == '__main__':
    import jr27_tachovsko as me
    k.main(me, 'tachovsko')

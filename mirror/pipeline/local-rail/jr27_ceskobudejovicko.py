"""Train cards of Českobudějovicko (28 Dec 2026): S1, S1 České Velenice, S1 Dívčice, S6, and the full lines R17 (two), Ex7 (two).
Shared part: jr27_jhc.py. Notes: jr27_notes/ceskobudejovicko.md."""
import jr27_jhc as k
from jr27_jhc import AUTO, LEAVE, MORE

CB, CV, ST, PI, PV, CI, DI, HL = 'České Budějovice', 'České Velenice', 'Strakonice', 'Písek', 'Protivín', 'Číčenice', 'Dívčice', 'Hluboká nad Vltavou'
PH, BE, TA, VE, SU, BO, PU = 'Praha hl. n.', 'Benešov u Prahy', 'Tábor', 'Veselí nad Lužnicí', 'Summerau', 'Borovany', 'Putim'
PO = 'Praha odstavné nádraží'
A_LD, A_S1, A_S6 = 'Praha – Tábor – České Budějovice', 'Strakonice – České Budějovice – České Velenice', 'Písek – České Budějovice'
IMP = 'important station'
XO = 'crossing with the other train of the line'


def make(by, wd):
    """S1: the real unit runs on at České Budějovice (Os 8013 -> 2159, 2166 -> 8014); on request it stops at Modlešovice, where only two trains a day do.
    R17 České Velenice waits at Praha odstavné nádraží, 15 min beyond Praha hl. n. (kb/rules/rail-sheets.md), not 3 h 33 min at a platform there."""
    k.depot(by, 'R17 depot out', PO, PH, t_b=next(s['dep'] for s in by['723']['stops'] if s['name'] == PH))
    k.depot(by, 'R17 depot in', PH, PO, t_a=by['324']['stops'][-1]['arr'])
    by['S1 out'] = k.joined('S1 out', k.with_stops(by['8013'], 'Modlešovice'), by['2159'])
    by['S1 back'] = k.joined('S1 back', by['2166'], k.with_stops(by['8014'], 'Modlešovice'))


k.MAKE.append(make)

LINES = [
    {
        'id': 'jex7', 'name': 'Ex7 České Budějovice', 'area': A_LD, 'svc': '7', 'inv_svcs': {'7'}, 'every': 120, 'cat': 'Ex', 'terminal': [PH, CB],
        'stations': 'Praha hl. n. – Tábor – České Budějovice, then the same back.',
        'later': 52, 'later_when': 'reaches České Budějovice', 'then': ('it reaches Summerau', 'The two others go to Ex7 Linz, which needs two more.', 'then place the three as at the start'),
        'later_more': ['put the fifth at České Budějovice when the first train going there has passed Veselí nad Lužnicí'],
        'first': {'every': 60, 'legs': ['537', '530'], 'until': 'goes on to Summerau', 'at': CB},
        'legs': ['537', '534'],
        'wait_points': {('537', TA): IMP, ('534', TA): IMP, ('530', TA): IMP},
        'real_nums': [(PH, CB, '529 533 537 541'), (CB, PH, '544 540 534 532')],
        'notes': ['Every 2 h: from Praha hl. n. at L:20, from České Budějovice at S:58. Ex7 Linz has the hours between, so Praha – České Budějovice has an Ex7 every hour.',
                  'This is the full line of your Ex7/1 (Trains: long distance), in two steps: first every hour to České Budějovice, then, with the track to Summerau, the values of this table.',
                  'Real from Praha 15:20 and 17:20, from České Budějovice 12:58 and 14:58; the 13:20, 19:20, 16:58 and 18:58 have no real train. One real train a day runs to and from Český Krumlov (Praha 9:20, back from České Budějovice at 14:58); it runs only Praha – České Budějovice here.',
                  'Turns: 1 h 59 min at České Budějovice, 41 min at Praha hl. n. A round takes 6 h: 3 trains.',
                  'Start: two trains at Praha hl. n. When the first of them has left Tábor, put the third at České Budějovice: a train has to stand there whenever another one comes in. Otherwise they all turn at once and stand 2 h 41 min at Praha hl. n.',
                  'To build: Veselí nad Lužnicí – České Budějovice, with R17, S2 and S3. Between Ševětín and Chotýčany and from Dobřejovice to Nemanice there is one track; the trains cross at Chotýčany and Hluboká nad Vltavou-Zámostí.',
                  k.VEH['jex7'], LEAVE],
        'works': 'Works in 2027: Nemanice – Veselí nad Lužnicí is closed 3 – 20 April, with buses. The card has the annual timetable.',
    },
    {
        'id': 'jex7l', 'name': 'Ex7 Linz', 'area': A_LD, 'svc': '7', 'inv_svcs': {'7'}, 'every': 240, 'cat': 'Ex', 'terminal': [PH, SU, CB],
        'legs': ['335', '332', '535', '530'],
        'wait_points': {('335', TA): IMP, ('332', TA): IMP, ('335', CB): IMP, ('332', CB): IMP, ('535', TA): IMP, ('530', TA): IMP},
        'real_nums': [(PH, SU, '331 333 335 337'), (SU, PH, '336 334 332 330'), (PH, CB, '531 535 539'), (CB, PH, '501 538 536 530')],
        'notes': ['The other Ex7, every 2 h from Praha hl. n. at S:20: in turn to Summerau (14:20 and 18:20) and only to České Budějovice (12:20 and 16:20).',
                  'One line with two rounds, one after the other, for the same trains: Praha – Summerau and back, then Praha – České Budějovice and back. Back in Praha at 15:39 and 19:39 from Summerau, at 17:39 and 21:39 from České Budějovice.',
                  'Real: all of them but the 19:58 from České Budějovice. The real train runs on to Linz; here it ends at Summerau, the first station in Austria.',
                  'It stops at Velešín město, Kaplice and Rybník. With S3 Summerau, which runs in the hours between, these stations have a fast train every 2 h.',
                  'Turns: 3 h 46 min at Summerau, the time the real train needs to Linz and back, 1 h 59 min at České Budějovice, 41 min at Praha hl. n. Both rounds take 16 h: 4 trains.',
                  'Start: two trains at Praha hl. n. for České Budějovice, at 12:20 and 16:20, one there for Summerau, at 14:20, and one at Summerau, for 16:53.',
                  'To build with S3 (Českokrumlovsko): České Budějovice – Kaplice – Rybník – Horní Dvořiště – Summerau, single track. Two Ex7 pass each other at Horní Dvořiště without a stop, while S3 Horní Dvořiště stands there: three tracks.',
                  k.VEH['jex7l'], LEAVE],
        'works': 'Works in 2027: Nemanice – Veselí nad Lužnicí is closed 3 – 20 April and Velešín – Horní Dvořiště 12 – 29 October, with buses. The card has the annual timetable.',
    },
    {
        'id': 'jr17', 'name': 'R17 České Budějovice', 'area': A_LD, 'svc': '17', 'inv_svcs': {'17'}, 'every': 240, 'cat': 'R', 'terminal': [PH, CB], 'typed_legs': 2,
        'stations': 'Praha hl. n. – Praha-Vršovice – Praha-Zahradní Město – Benešov u Prahy – Olbramovice – Tábor – Planá nad Lužnicí – Soběslav – Veselí nad Lužnicí – České Budějovice, then the same back.',
        'later': 55, 'later_when': 'reaches České Budějovice', 'own': {(TA, 'towards ' + PH): 0}, 'then': ('it reaches České Velenice', 'The fifth train is not needed any more: R17 České Velenice needs three trains with a 754.', 'then place the four as at the start'),
        'first': {'every': 60, 'legs': ['721', '708'], 'until': 'goes on to České Velenice', 'at': CB},
        'legs': ['717', '712', '719', '708', '721', '706'],
        'slot_trains': {0: '717 719 721', 1: '712 708 706'},
        'wait_points': {(n, s): IMP for n in ('717', '712', '719', '708', '721', '706') for s in (BE, TA, VE)},
        'real_nums': [(PH, CB, '701 705 709 711 713 717 719 721 725 729 733 735'), (CB, PH, '732 728 724 722 720 716 714 712 708 706 704 702 700')],
        'notes': ['Three of every four R17: from Praha hl. n. at :45 and from České Budějovice at :10. The fourth hour belongs to R17 České Velenice, so Praha – Veselí nad Lužnicí has an R17 every hour.',
                  'This is the full line of your R17/1 (Trains: long distance), in two steps: first every hour to České Budějovice, then, with the track to České Velenice, the values of this table. At Tábor towards Praha 0 → 1, as on Trains: long distance.',
                  'Real from Praha 12:45, 13:45, 14:45, 16:45 and 18:45, from České Budějovice 13:10, 15:10, 16:10, 17:10 and 19:10. The real 14:10 from České Budějovice comes from České Velenice here; the real 17:45 from Praha runs to Gmünd.',
                  'Turns: 21 min at České Budějovice, 33 min or 1 h 33 min at Praha hl. n. 4 trains; the round trip table follows one of them over all its departures.',
                  'Start: four trains at Praha hl. n., for four departures one after another.',
                  'To build with Ex7 České Budějovice.',
                  k.VEH['jr17'], LEAVE],
        'works': 'Works in 2027: Nemanice – Veselí nad Lužnicí is closed 3 – 20 April, with buses. The card has the annual timetable.',
    },
    {
        'id': 'jr17v', 'name': 'R17 České Velenice', 'area': A_LD, 'svc': ['17', None], 'inv_svcs': {'17'}, 'every': 240, 'cat': 'R', 'terminal': [CV],
        'types': {(PH, PO): 'all_off'},
        'legs': ['R17 depot out', '723', {'cut': ('324', CV, PH)}, 'R17 depot in'], 'turns': [0, 10, 0, 10],
        'wait_points': {(n, s): IMP for n in ('723', '324 České Velenice – Praha hl. n.') for s in (BE, TA)},
        'real_nums': [(PH, CV, '321 715 723 323'), (CV, PH, '730 726 326 324')],
        'notes': ['The fourth R17 runs from Veselí nad Lužnicí via Třeboň to České Velenice: from Praha hl. n. at 15:45 and 19:45, from České Velenice at 13:25 and 17:25.',
                  'Real: from Praha 7:45, 11:45, 15:45 and 17:45, from České Velenice 5:28, 7:33, 11:33 and 17:25. The first and the last from Praha and the last two back run to and from Gmünd NÖ; here all end at České Velenice.',
                  'It waits 23 min at Veselí nad Lužnicí on the way out and 15 min on the way back. The real train changes its engine there; in the game one engine pulls it the whole way.',
                  'Two of these trains cross at Třeboň.',
                  'Turns: 2 h 46 min at České Velenice. In Praha it comes in at 16:12 and 20:12 and goes straight on to Praha odstavné nádraží, 15 min away, where it stands 3 h 03 min; it is back at Praha hl. n. for 15:45 and 19:45. Praha hl. n. coming back has no time, stop type All off. A round takes 12 h: 3 trains. Start: three trains at Praha odstavné nádraží, 4 h apart.',
                  'To build with S5 (Jindřichohradecko): Veselí nad Lužnicí – Třeboň – České Velenice. České Velenice needs three tracks: R17, S5 and S1 stand there at the same time.',
                  k.VEH['jr17v'], LEAVE],
        'works': 'Works in 2027: the electrification of Veselí nad Lužnicí – České Velenice closes the line from 16 September on, for long periods until 2029. Buses run instead. The card has the annual timetable.',
    },
    {
        'id': 'js1', 'name': 'S1', 'area': A_S1, 'svc': '3101', 'inv_svcs': {'3101'}, 'every': 120, 'terminal': [ST, CV],
        'rep_out': 'S1 out', 'rep_in': 'S1 back', 'min_turn': 5,
        'wait_points': {('out', CB): 'runs on', ('in', CB): 'runs on', ('out', PV): 'crossing with R31 to Plzeň', ('out', HL): XO, ('in', HL): XO, ('out', BO): 'crossing with S1 České Velenice to České Budějovice', ('in', BO): 'crossing with S1 České Velenice'},
        'real_nums': [(ST, CB, '1981 8005 8007 8009 8011 8013 8015 8019'), (CB, CV, '2141 2147 2151 2155 2159 2163 2167 2171'), (CV, CB, '2140 2146 2154 2158 2162 2166 2170 2176'), (CB, ST, '8000 8004 8006 8008 8010 8014 8016 8018')],
        'notes': ['Strakonice – České Budějovice – České Velenice every 2 h: from Strakonice at S:06, from České Velenice at S:03. The unit runs through České Budějovice in 3 and 2 min, as in reality.',
                  'Between České Budějovice and České Velenice S1 České Velenice runs in the other hours, so there is a train every hour.',
                  'Modlešovice on request: in reality only two trains a day stop there each way.',
                  'Real trains that are not in the game: Protivín 12:38 – Strakonice, Strakonice 14:49 – Protivín, České Budějovice 14:35 – Zliv and Zliv 16:04 – České Budějovice, one train each.',
                  'Turns: 6 min at České Velenice, 18 min at Strakonice. 2 trains.',
                  'To build: Strakonice – Protivín – Číčenice – České Budějovice – Borovany – České Velenice. Single track but for Číčenice – Zliv and the last part before České Budějovice. S1 trains cross other trains at Ražice, Protivín, Číčenice, Hluboká nad Vltavou and Borovany. Protivín (S66 stands there), Číčenice (S7) and České Velenice (R17 and S5) need three tracks.',
                  k.VEH['js1'], LEAVE],
        'works': 'Works in 2027: Nemanice – Strakonice is closed 10 March – 4 April and České Velenice – Jílovice 7 July – 24 August, with buses. The card has the annual timetable.',
    },
    {
        'id': 'js1v', 'name': 'S1 České Velenice', 'area': A_S1, 'svc': '3101', 'inv_svcs': {'3101'}, 'every': 120, 'terminal': [CB, CV],
        'rep_out': '2157', 'rep_in': '2164', 'min_turn': 5,
        'wait_points': {('out', BO): 'crossing with S1 to Strakonice', ('in', BO): 'crossing with S1 to České Velenice'},
        'real_nums': [(CB, CV, '2145 2153 2157 2161 2165 2169 2173'), (CV, CB, '2142 2148 1980 2160 2164 2168 2172')],
        'notes': ['The other hours of S1: from České Budějovice at S:10, from České Velenice at L:03, with all stops.',
                  'It crosses S1 at Borovany every hour, in both directions.',
                  'Turns: 6 min at České Velenice, 21 min at České Budějovice. One train.',
                  'To build with S1.',
                  k.VEH['js1v'], LEAVE],
        'works': 'Works in 2027: České Velenice – Jílovice is closed 7 July – 24 August, with buses. The card has the annual timetable.',
    },
    {
        'id': 'js1d', 'name': 'S1 Dívčice', 'area': A_S1, 'svc': '3101', 'inv_svcs': {'3101'}, 'every': 120, 'terminal': [CB, DI],
        'rep_out': '8058', 'rep_in': '8059',
        'wait_points': {('out', HL): 'crossing with R31 to České Budějovice'},
        'real_nums': [(CB, DI, '8052 8056 8058 8062 8064'), (DI, CB, '8053 8057 8059 8063 8065')],
        'notes': ['The short S1 trains between those to Strakonice: from České Budějovice at L:34, from Dívčice at S:10.',
                  'Real from České Budějovice 13:34, 15:28 and 17:33, from Dívčice 14:10, 17:06 and 18:09. The 15:28 runs on to Protivín and comes back from there (Protivín 16:48); here it ends at Dívčice.',
                  'It waits 4 min at Hluboká nad Vltavou for R31 from Plzeň.',
                  'Turns: 10 min at Dívčice, 1 h 03 min at České Budějovice. One train.',
                  'To build with S1. At Dívčice it can turn on the main track: no train passes in those 10 minutes.',
                  k.VEH['js1d'], LEAVE],
        'works': 'Works in 2027: Nemanice – Strakonice is closed 10 March – 4 April, with buses. The card has the annual timetable.',
    },
    {
        'id': 'js6', 'name': 'S6', 'area': A_S6, 'svc': '3106', 'inv_svcs': {'3106'}, 'every': 120, 'cat': 'Sp', 'terminal': [CB, PI],
        'rep_out': '1990', 'rep_in': '1995',
        'wait_points': {('in', PU): 'crossing with S6 to Písek'},
        'real_nums': [(CB, PI, '1982 1984 1986 1988 1990 1992 1994 8038 1998'), (PI, CB, '8031 8033 1983 1985 1989 1991 1995 1999 8035')],
        'notes': ['The Sp every 2 h: from České Budějovice at S:14, from Písek at S:50. R26 (Písecko) runs in the hours between, from České Budějovice at L:12 and from Písek at S:00.',
                  'The two trains cross at Putim, where the one from Písek waits 3 min.',
                  'Real from Písek 12:50, 14:50 and 16:50, then 20:01; the 18:50 has no real train.',
                  'Turns: 1 h 48 min at Písek, 29 min at České Budějovice. 2 trains. Start: one train at each end.',
                  'To build: Protivín – Putim – Písek, single track, and Protivín – České Budějovice with S1. Číčenice needs three tracks: S6 and S1 cross there while S7 stands. Your empty line Sp190/1 can carry it; Písek and České Budějovice stand already, each without a track to the rest of the network.',
                  k.VEH['js6'], LEAVE],
        'works': 'Works in 2027: Nemanice – Strakonice is closed 10 March – 4 April, with buses. The card has the annual timetable.',
    },
]
LEFT_OUT = {
    'R17: Praha 19:45 and 23:45 – Tábor, Tábor 5:00 – Praha, Tábor 7:00 – České Budějovice': '731 737 734 703',
    'S1: morning trains to and from Borovany': '2180 2156 2182 2181 2149 2183',
    'S1: Protivín 12:38 – Strakonice and Strakonice 14:49 – Protivín': '8042 8043',
    'S1: to and from Zliv and Číčenice': '8080 8081 8082 8085 8040 8054 8055',
    'SC Ostrava 17:10 – České Budějovice': '500',
}
NOT_MODELLED = [
    '<b>S1:</b> Protivín 12:38 – Strakonice and Strakonice 14:49 – Protivín; České Budějovice 14:35 and 20:13 – Zliv, Zliv 16:04 and 21:22 – České Budějovice; the morning trains to Borovany (7:05, 9:10, 11:10) and back (8:31, 10:31, 12:31); early trains to and from Číčenice.',
    '<b>R17:</b> Praha 19:45 and 23:45 – Tábor, Tábor 5:00 – Praha and Tábor 7:00 – České Budějovice.',
    '<b>SC Ostrava 17:10 – Praha 20:30 – České Budějovice</b> (22:06), one train a day.',
    '<b>Ex7 to and from Český Krumlov</b> (Praha 9:20, Český Krumlov 14:08): one train a day; in the game it ends at České Budějovice.',
    '<b>No trains in the timetable:</b> Dívčice – Netolice and Číčenice – Týn nad Vltavou.',
    '<b>On other pages:</b> S2 and S23 on Táborsko; S3 on Českokrumlovsko; S4 on Českokrumlovsko; S5 on Jindřichohradecko; R26 on Písecko; R11 + R31 Brno – České Budějovice – Plzeň on Strakonicko.',
]
SHARED = {
    A_LD: ['From Praha hl. n. every hour: Ex7 at :20 and R17 at :45. From České Budějovice towards Praha: Ex7 at :58, R17 at :10.',
           'České Budějovice needs nine tracks for all lines: Ex7, R17, R11 + R31, R26, S1, S2, S3, S4 and S6. One of them can be without a platform, for S3 Summerau, which waits 2 h. The station you have there has seven tracks and no way to the rest of the network.'],
    A_S1: ['České Budějovice – České Velenice every hour, from České Budějovice at :10 and from České Velenice at :03.', 'Strakonice – České Budějovice is also R31 (Strakonicko), Protivín – České Budějovice also S6 and R26.'],
    A_S6: ['Písek – České Budějovice every hour: S6 at S:50 and R26 at S:00 from Písek, S6 at S:14 and R26 at L:12 from České Budějovice.'],
}
DELETE = {2149: 'Sp190/1 [S6] České Budějovice - Písek is empty and has entries only at Písek: use it for S6 when the track is there.'}
TO_CHECK = [
    '<b>Ex7 and R17 beyond Veselí nad Lužnicí:</b> two lines each, so that the trains to Linz and to České Velenice have their real place among the hourly ones. The other way: Ex7 and R17 every hour only to České Budějovice, 5 trains each; then everyone changes to S3 or S5, and 4 of the 14 trains are saved.',
    '<b>R17 České Budějovice at Praha hl. n.:</b> with the track to České Velenice every third turn there takes 1 h 33 min, the two others 33 min, as today. The other way: every train goes on to Praha odstavné nádraží, 15 min each way, and stands there 3 min or 1 h 03 min, with the same 4 trains.',
    '<b>R17 České Velenice:</b> the line is to be electrified: closures from 16 September 2027, some until 2029. No timetable for that time is published; the card shows the annual one.',
]
WORKS = ('<b>Works in 2027.</b> Nemanice – Strakonice (S1, S6, R26, R31) 10 March – 4 April; Nemanice – Veselí nad Lužnicí (Ex7, R17, S2, S3, R11) 3 – 20 April; České Velenice – Jílovice (S1) 7 July – 24 August; Velešín – Horní Dvořiště (Ex7 Linz) 12 – 29 October; '
         'Veselí nad Lužnicí – České Velenice (R17) from 16 September. Buses run instead; the cards show the annual timetable.')
INV = {'7', '17', '3101', '3106'}
GONE = {}

if __name__ == '__main__':
    import jr27_ceskobudejovicko as me
    k.main(me, 'ceskobudejovicko')

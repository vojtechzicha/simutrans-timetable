"""Train cards of Českokrumlovsko (28 Dec 2026): S4, S4 Český Krumlov, S3 (Jindřichův Hradec – Lipno), S3 Horní Dvořiště (coupled with S3), S3 Rybník, S3 Summerau.
Shared part: jr27_jhc.py. Notes: jr27_notes/krumlovsko.md."""
import jr27_jhc as k
from jr27_jhc import AUTO, LEAVE, MORE

CB, CK, NU, VS, LI, RY, HD, VB, SU, KA, JH = 'České Budějovice', 'Český Krumlov', 'Nové Údolí', 'Velešín', 'Lipno nad Vltavou', 'Rybník', 'Horní Dvořiště', 'Vyšší Brod klášter', 'Summerau', 'Kaplice', 'Jindřichův Hradec'
VO, CZ, HP, BV, KZ = 'Volary', 'Černý Kříž', 'Horní Planá', 'Boršov nad Vltavou', 'Křemže'
XO = 'crossing with the other train of the line'
IMP, VE = 'important station', 'Veselí nad Lužnicí'
A_S4, A_S3 = 'České Budějovice – Český Krumlov – Nové Údolí', 'Jindřichův Hradec – České Budějovice – Rybník – Lipno nad Vltavou / Horní Dvořiště'


def make(by, wd):
    """S3: the unit from Jindřichův Hradec runs through České Budějovice to Lipno (Sp 1733 -> Os 18808), and back as the 19:02 to Jindřichův Hradec. As far as Velešín the minutes of the 17:02, from there
    those of the 15:04, so that one pattern meets both Ex7 and the Sp from Summerau at Velešín.
    S3 Horní Dvořiště: the second unit of Os 18809, which comes from Horní Dvořiště (Os 18884) and joins at Rybník; out with S3 as far as Rybník, then the minutes of Os 18843 an hour earlier."""
    by['S3 south'] = k.joined('S3 south', k.part(by['18810'], CB, VS, -120), k.part(by['18808'], VS, LI))
    by['S3 out'] = k.joined('S3 out', by['1733'], by['S3 south'])
    by['S3 back'] = k.joined('S3 back', by['18809'], k.shifted(by['1732'], 240))
    by['HD out'] = k.joined('HD out', k.part(by['S3 south'], CB, RY), k.part(by['18843'], RY, HD, -60))
    by['HD back'] = k.joined('HD back', by['18884'], k.part(by['18809'], RY, CB))


k.MAKE.append(make)

LINES = [
    {
        'id': 'js4', 'name': 'S4', 'area': A_S4, 'svc': '3104', 'inv_svcs': {'3104'}, 'every': 120, 'terminal': [CB, NU],
        'rep_out': '8107', 'rep_in': '8108',
        'wait_points': {('out', CK): XO, ('in', CK): XO, ('out', HP): XO, ('in', HP): XO},
        'real_nums': [(CB, NU, '8101 8103 8105 8107 8109 8113 8115'), (NU, CB, '8100 8102 8104 8106 8108 8110 8112')],
        'notes': ['Every 2 h from České Budějovice at S:09 and from Nové Údolí at L:16. With S4 Český Krumlov there are two trains in 2 h to Český Krumlov.',
                  'Real from České Budějovice 12:09, 14:00, 16:11 and 18:11, from Nové Údolí 13:16, 15:21 and 17:15. The 16:11 (in winter) and the 18:11 run from Černý Kříž to Volary; here every train goes to Nové Údolí, and S7 (Strakonicko) runs Volary – Černý Kříž – Nové Údolí every 2 h.',
                  'Single track: the trains cross at Český Krumlov and Horní Planá, and S4 Český Krumlov at Boršov nad Vltavou and Křemže. S7 shares Černý Kříž – Nové Údolí.',
                  'Turns: 39 min at Nové Údolí, 29 min at České Budějovice. A round takes 6 h: 3 trains. Start: three trains at České Budějovice, 2 h apart.',
                  'To build: České Budějovice – Český Krumlov – Kájov – Horní Planá – Černý Kříž – Nové Údolí, with two tracks at the four stations where trains cross and at Černý Kříž.',
                  k.VEH['js4'], LEAVE],
        'works': 'Works in 2027: Boršov nad Vltavou – Křemže is closed 15 September – 1 October, Křemže – Zlatá Koruna and Český Krumlov – Kájov until 14 October, with buses. The card has the annual timetable.',
    },
    {
        'id': 'js4k', 'name': 'S4 Český Krumlov', 'area': A_S4, 'svc': '3104', 'inv_svcs': {'3104'}, 'every': 120, 'terminal': [CB, CK],
        'rep_out': '8127', 'rep_in': '8130', 'min_turn': 5,
        'wait_points': {('out', BV): 'crossing with S4 to České Budějovice', ('in', KZ): 'crossing with S4 to Nové Údolí'},
        'real_nums': [(CB, CK, '8121 8123 8125 8127 8129 8117 8131'), (CK, CB, '8120 8122 8124 8126 8128 8130 8114')],
        'notes': ['The short trains to Český Krumlov: from České Budějovice at L:20, from Český Krumlov at S:14.',
                  'Real from České Budějovice 13:22, 15:20 and 17:25, from Český Krumlov 12:13, 14:29 and 16:14. The 14:29 leaves 15 min earlier here.',
                  'From Český Krumlov the two S4 leave at S:14 and S:54 and then none for more than an hour, as in reality.',
                  'It lets the S4 from Nové Údolí pass at Boršov nad Vltavou and the one to Nové Údolí at Křemže, 3 min each.',
                  'Turns: 7 min at Český Krumlov, 20 min at České Budějovice. One train.',
                  'To build with S4.',
                  k.VEH['js4k'], LEAVE],
        'works': 'Works in 2027: Boršov nad Vltavou – Křemže is closed 15 September – 1 October and Křemže – Zlatá Koruna until 14 October, with buses. The card has the annual timetable.',
    },
    {
        'id': 'js3', 'name': 'S3', 'area': A_S3, 'svc': '3103', 'inv_svcs': {'3103'}, 'every': 120, 'terminal': [JH, LI], 'couple_with': 'S3',
        'legs': ['S3 out', 'S3 back'],
        'wait_points': {('S3 out', VE): IMP, ('S3 out', CB): 'runs on, S3 Horní Dvořiště joins behind', ('S3 out', VS): 'crossing with Ex7 Linz or S3 Summerau to České Budějovice', ('S3 out', RY): 'crossing with S3 to Jindřichův Hradec, S3 Horní Dvořiště parts',
                        ('S3 out', VB): 'crossing with S3 Rybník', ('S3 back', VB): 'crossing with S3 Rybník to Lipno nad Vltavou', ('S3 back', RY): 'crossing with S3 to Lipno nad Vltavou, S3 Horní Dvořiště joins behind',
                        ('S3 back', VS): 'crossing with Ex7 Linz or S3 Summerau', ('S3 back', CB): 'runs on, S3 Horní Dvořiště parts', ('S3 back', VE): IMP},
        'real_nums': [(JH, CB, '1719 1723 1725 1733 1737 1739 8301 8311 8313 8323 8325 8329'), (CB, LI, '18800 18802 18806 18808 18810 18804 18822'), (LI, CB, '18821 18801 3884 18803 18805 18809 18811'),
                      (CB, JH, '8304 1722 1730 1732 1736 1738 8322 1740 8300 8308 8310 8320 8324')],
        'notes': ['One line Jindřichův Hradec – České Budějovice – Lipno nad Vltavou, as the real unit runs (Jindřichův Hradec 13:45, České Budějovice 14:54/15:04, Lipno 16:49). Every 2 h: from Jindřichův Hradec at L:45, from Lipno at L:07, from České Budějovice at L:02 both ways.',
                  'As far as Veselí nad Lužnicí and Jindřichův Hradec R11 runs in the hours between; Rybník – Lipno has S3 Rybník in the hours between.',
                  'A train that joins and parts: S3 Horní Dvořiště rides behind this train between České Budějovice and Rybník, both ways. “Couple with” goes on S3 Horní Dvořiště only; here there is nothing to set. Both lines need the same stops in the same order on that part.',
                  'Real from České Budějovice 13:01, 15:04 and 17:02 to Lipno, 13:02, 15:02, 17:02 and 19:02 to Jindřichův Hradec; from Jindřichův Hradec 13:45, 15:50 and 17:45, and 19:43 only to Veselí; from Lipno 17:07 and 19:10. Of the 13:07 from Lipno only the part Kaplice 14:19 – České Budějovice is real; the 15:07 runs as far as Rybník in reality and goes on to Horní Dvořiště.',
                  'Single track south of České Budějovice: it waits 4 min at Velešín for Ex7 Linz or S3 Summerau, two S3 cross at Rybník, and at Vyšší Brod klášter it crosses S3 Rybník. All three are timed both ways.',
                  'Between Mnich and Děbolín two S3 cross at the place where Velký Ratmírov had its station: no stop, but a second track, which your line there does not have yet.',
                  'Turns: 1 h 38 min at Jindřichův Hradec, 18 min at Lipno nad Vltavou. A round takes 8 h: 4 trains. Start: four trains at Jindřichův Hradec, 2 h apart.',
                  'To build: Veselí nad Lužnicí – České Budějovice (with Ex7 and R17), that second track, and České Budějovice – Kaplice – Rybník – Vyšší Brod klášter – Lipno nad Vltavou, with two tracks at Velešín and Vyšší Brod klášter and four at Rybník. Your empty line Sp225/1 can carry it.',
                  k.VEH['js3'], LEAVE],
        'works': 'Works in 2027: Velešín – Horní Dvořiště is closed 12 – 29 October, Rybník – Lipno nad Vltavou 12 October – 10 November, Veselí nad Lužnicí – Jindřichův Hradec 30 June – 16 November and Nemanice – Veselí nad Lužnicí 3 – 20 April, with buses. The card has the annual timetable.',
    },
    {
        'id': 'js3h', 'name': 'S3 Horní Dvořiště', 'area': A_S3, 'svc': '3103', 'inv_svcs': {'3103'}, 'every': 120, 'terminal': [CB, HD], 'couple_with': 'S3',
        'legs': ['HD out', 'HD back'], 'min_turn': 5, 'couple': {('HD out', CB): ('S3', 10), ('HD back', RY): ('S3', 10)}, 'couples': {(CB, 2): ('S3', 10), (RY, 61): ('S3', 10)},
        'wait_points': {('HD out', VS): 'with S3', ('HD out', RY): 'S3 goes on first', ('HD back', RY): 'joins S3', ('HD back', VS): 'with S3'},
        'real_nums': [(CB, HD, '18881 3885 3889'), (HD, CB, '3880 18880 18882 18884')],
        'notes': ['The second unit of S3, for Horní Dvořiště: with S3 from České Budějovice at L:02, alone from Rybník at S:08; back from Horní Dvořiště at L:46, from Rybník with S3 at S:01.',
                  '“Couple with S3, wait up to 10 min” at České Budějovice and at Rybník towards České Budějovice. It rides behind S3. At Rybník S3 leaves first (S:05), at České Budějovice S3 goes on to Jindřichův Hradec and this unit stays.',
                  'In reality the Lipno 17:07 takes a second unit at Rybník every workday, which left Horní Dvořiště at 17:46; it goes on to Jindřichův Hradec, and the one from Lipno stays at České Budějovice. The real train out is the 19:04. Here it joins and parts every 2 h, because two lines that couple need the same interval.',
                  'With S3 Summerau, Horní Dvořiště has six trains each way between 12:00 and 20:00, in reality four.',
                  'Turns: 1 h 31 min at Horní Dvořiště, 6 min at České Budějovice. 2 trains. Start: one train at each end, both after S3 runs.',
                  'To build with S3, and Rybník – Horní Dvořiště. Horní Dvořiště needs three tracks: this train stands there while two others pass each other. The platforms České Budějovice – Rybník must hold four cars.',
                  k.VEH['js3h'], LEAVE],
        'works': 'Works in 2027: Velešín – Horní Dvořiště is closed 12 – 29 October, with buses. The card has the annual timetable.',
    },
    {
        'id': 'js3r', 'name': 'S3 Rybník', 'area': A_S3, 'svc': '3103', 'inv_svcs': {'3103'}, 'every': 120, 'terminal': [LI, RY], 'min_turn': 5,
        'rep_out': '18839', 'rep_in': '18838',
        'wait_points': {('out', VB): 'crossing with S3 to Lipno nad Vltavou', ('in', VB): 'crossing with S3 to Jindřichův Hradec'},
        'real_nums': [(LI, RY, '18831 18833 18835 18837 18839 18841 18843 18847 18849'), (RY, LI, '18830 18832 18834 18836 18838 18842 18844 18846')],
        'notes': ['Lipno nad Vltavou – Rybník in the hours between the S3: from Lipno at S:10, from Rybník at L:04. So Lipno has a train every hour.',
                  'Real from Lipno 12:11, 14:10, 16:10 and 18:08, from Rybník 13:03, 15:04, 17:03 and 19:04. The 15:10 and the 16:10 from Lipno run on to Horní Dvořiště and the 17:03 comes from there; here S3 Horní Dvořiště has these stops.',
                  'At Rybník it comes in at S:57, 4 min before S3 to České Budějovice.',
                  'It crosses S3 at Vyšší Brod klášter both ways.',
                  'Turns: 7 min at Rybník, 22 min at Lipno nad Vltavou. One train.',
                  'To build with S3.',
                  k.VEH['js3r'], LEAVE],
        'works': 'Works in 2027: Rybník – Lipno nad Vltavou is closed 12 October – 10 November, with buses. The card has the annual timetable.',
    },
    {
        'id': 'js3s', 'name': 'S3 Summerau', 'area': A_S3, 'svc': ['3103', None], 'inv_svcs': {'3103'}, 'every': 240, 'cat': 'Sp', 'terminal': [CB, SU],
        'works': 'Works in 2027: Velešín – Horní Dvořiště is closed 12 – 29 October, with buses. The card has the annual timetable.',
        'rep_out': '3805', 'rep_in': '3804',
        'wait_points': {('out', HD): XO, ('in', HD): XO},
        'real_nums': [(CB, SU, '3801 3803 3805 3807'), (SU, CB, '3800 3802 3804 3806')],
        'notes': ['The Sp to Austria every 4 h: from České Budějovice at 14:05 and 18:05, from Summerau at 14:51 and 18:51, all real trains. Ex7 Linz runs in the hours between (České Budějovice 16:05, Summerau 16:53).',
                  'The real train goes on to Linz; the line ends at Summerau, the first station in Austria.',
                  'The two trains cross at Horní Dvořiště at :59.',
                  'Turns: 3 h 44 min at Summerau, 2 h 08 min at České Budějovice. 2 trains. Start: one train at each end.',
                  'To build with S3 and Ex7 Linz (Českobudějovicko): Rybník – Horní Dvořiště – Summerau. Horní Dvořiště needs three tracks: S3 Horní Dvořiště stands there while the two cross. Summerau needs two: this train and an Ex7 wait there at the same time.',
                  k.VEH['js3s'], LEAVE],
    },
]
LEFT_OUT = {
    'S3: early and late trains': '18872 18873',
}
NOT_MODELLED = [
    '<b>S3:</b> Vyšší Brod klášter 5:06 – Lipno nad Vltavou and Lipno nad Vltavou 22:01 – Vyšší Brod klášter.',
    '<b>Ex7 Praha 9:20 – Český Krumlov</b> (11:49) and back at 14:08: one train a day. The Ex7 lines are on Českobudějovicko.',
    '<b>On other pages:</b> S23 and S2 on Táborsko; R11 on Strakonicko; S7 Číčenice – Volary – Nové Údolí on Strakonicko; S8 to Volary on Prachaticko; Ex7 Linz on Českobudějovicko.',
]
SHARED = {
    A_S4: ['From České Budějovice at S:09 to Nové Údolí and at L:20 to Český Krumlov; from Český Krumlov at S:54 and S:14.', 'Černý Kříž – Nové Údolí has S4 and S7: from Nové Údolí at L:16 to České Budějovice and at S:07 to Číčenice.'],
    A_S3: ['From České Budějovice at L:02 to Lipno nad Vltavou, with the unit for Horní Dvořiště behind, and at S:05 to Summerau, in turn S3 Summerau and Ex7 Linz.', 'Lipno nad Vltavou – Rybník every hour, from Lipno at L:07 and S:10, from Rybník at L:04 and S:05.',
           'Veselí nad Lužnicí – Jindřichův Hradec has S3, R11 (Strakonicko) and S23 (Táborsko), each every 2 h.'],
}
DELETE = {2228: 'Sp225/1 [S3] České Budějovice - Jindřichův Hradec is empty: use it for S3 when the track reaches České Budějovice.'}
TO_CHECK = [
    '<b>S3 and S3 Horní Dvořiště:</b> the join at Rybník happens once a day in reality, here every 2 h. The other way: no coupling, S3 Rybník runs on to Horní Dvořiště with 2 trains (Rybník L:08, Horní Dvořiště S:40), and S3 Horní Dvořiště goes. That saves one train.',
    '<b>S3 and S23:</b> in reality the units of S3 also run S23 (Táborsko) during their wait at Jindřichův Hradec. The other way: one line Lipno nad Vltavou – České Budějovice – Jindřichův Hradec – Veselí nad Lužnicí – Tábor – Chotoviny and back, with 5 trains instead of 6. S3 then leaves Jindřichův Hradec at L:50, as the real 15:50, 7 min after it comes in as S23; every other time stays. The round takes 10 h, with about 90 entries.',
    '<b>S4:</b> every train runs to Nové Údolí; in reality the 18:11 and in winter the 16:11 turn off to Volary at Černý Kříž. The other way: two lines every 4 h, one to each end.',
]
WORKS = ('<b>Works in 2027.</b> S4: Boršov nad Vltavou – Křemže 15 September – 1 October, Křemže – Zlatá Koruna and Český Krumlov – Kájov until 14 October. S3: Velešín – Horní Dvořiště 12 – 29 October (also Ex7 Linz), Rybník – Lipno nad Vltavou 12 October – 10 November, '
         'Veselí nad Lužnicí – Jindřichův Hradec 30 June – 16 November, Nemanice – Veselí nad Lužnicí 3 – 20 April. '
         'Buses run instead; the cards show the annual timetable.')
INV = {'3104', '3103'}
GONE = {}

if __name__ == '__main__':
    import jr27_krumlovsko as me
    k.main(me, 'krumlovsko')

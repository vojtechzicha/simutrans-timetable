"""Train cards of Strakonicko (28 Dec 2026): S7, S60 (full line), S60 Blatná, R11 + R31, P1J Strakonice.
Shared part: jr27_jhc.py. Notes: jr27_notes/strakonicko.md."""
import jr27_jhc as k
from jr27_jhc import AUTO, LEAVE, MORE

CI, VD, PC, VO, NU, BA, CZ = 'Číčenice', 'Vodňany', 'Prachatice', 'Volary', 'Nové Údolí', 'Bavorov', 'Černý Kříž'
ST, BL, BE, PB, PL, CB, NE, HD, PV = 'Strakonice', 'Blatná', 'Beroun', 'Příbram', 'Plzeň hl. n.', 'České Budějovice', 'Nepomuk', 'Horažďovice předměstí', 'Protivín'
A_S7, A_S60, A_R31 = 'Číčenice – Prachatice – Volary – Nové Údolí', 'Strakonice – Blatná – Příbram – Beroun', 'Brno – České Budějovice – Strakonice – Plzeň'
IMP = 'important station'
XO = 'crossing with the other train of the line'
ZB = 'Zbytiny'
BR, BO, TB, JH, NA = 'Brno hl. n.', 'Brno odstavné nádraží', 'Třebíč', 'Jindřichův Hradec', 'Náměšť nad Oslavou'


def make(by, wd):
    """P1J Strakonice: the last part of the Sp from Plzeň (Horažďovice předměstí 15:59 – Strakonice).
    R11 + R31: one train Brno – Plzeň (R 656 -> R 626, R 637 -> R 665); in Brno it waits at Brno odstavné nádraží, 15 min beyond Brno hl. n., as R9 and R19 do and as the card of R11 on Jihlavsko has it."""
    by['1697 '] = k.part(by['1697'], HD, ST, 0, '1697 ')
    k.depot(by, 'Brno out', BO, BR, t_b=next(s['dep'] for s in by['656']['stops'] if s['name'] == BR))
    by['R31 out'] = k.joined('R31 out', by['656'], by['626'])
    by['R31 back'] = k.joined('R31 back', k.shifted(by['637'], -120), by['665'])
    k.depot(by, 'Brno in', BR, BO, t_a=by['665']['stops'][-1]['arr'])


k.MAKE.append(make)

LINES = [
    {
        'id': 'js7', 'name': 'S7', 'area': A_S7, 'svc': '3107', 'inv_svcs': {'3107'}, 'every': 120, 'terminal': [CI, NU, PC],
        'legs': ['18008', '18013', '18024', '18027'],
        'wait_points': {('18008', BA): XO, ('18008', ZB): XO, ('18013', ZB): XO, ('18013', BA): XO, ('18024', BA): XO, ('18027', BA): XO},
        'real_nums': [(CI, NU, '18000 18002 18006 18008 18010 18012 18014'), (NU, CI, '18001 18003 18005 18007 18011 18013 18015 18009'), (CI, PC, '18020 18004 18022 18024 18026 18030 18032 18034 18036'),
                      (PC, CI, '18021 18023 18025 18027 18031 18033 18035 18037')],
        'notes': ['Číčenice – Prachatice every hour: at L:38 on to Volary and Nové Údolí, at S:48 only to Prachatice. Back from Nové Údolí at S:07, from Prachatice at L:32 and S:42.',
                  'Real from Číčenice 13:38 and 15:38 to Nové Údolí, 17:38 and 19:38 to Volary, 14:48 and 16:48 to Prachatice, 12:48 and 18:48 only to Vodňany. From Nové Údolí 14:11, 16:07 and 18:11, from Prachatice also 13:32, 14:42 and 16:42.',
                  'One line for both ends: a train from Nové Údolí goes on to Prachatice after 34 min at Číčenice, one from Prachatice to Nové Údolí after 14 min. That saves a train.',
                  'Single track: the trains cross at Bavorov and Zbytiny. It stands 9 min at Prachatice and 12 min at Volary both ways.',
                  'S4 (Českokrumlovsko) shares Černý Kříž – Nové Údolí.',
                  'Turns: 23 min at Nové Údolí, 1 h 12 min at Prachatice, 34 and 14 min at Číčenice. A round takes 8 h: 4 trains. Start: four trains at Číčenice, 2 h apart.',
                  'To build: Číčenice – Vodňany – Prachatice – Volary – Černý Kříž – Nové Údolí, with two tracks at Bavorov, Prachatice, Zbytiny, Volary and Černý Kříž, and three at Číčenice: other trains cross there while S7 stands.',
                  k.VEH['js7'], LEAVE],
        'works': 'Works in 2027: Vodňany – Strunkovice nad Blanicí is closed 20 April – 31 May, Bavorov – Prachatice until 21 May and Chroboly – Zbytiny until 3 May, with buses. The card has the annual timetable.',
    },
    {
        'id': 'js60', 'name': 'S60', 'area': A_S60, 'svc': ['3160', '1060'], 'inv_svcs': {'3160', '1060'}, 'every': 120, 'terminal': [BE, ST], 'min_turn': 5,
        'own': {(BE, 'towards ' + ST): 2},
        'later': 549, 'later_when': 'goes on beyond Blatná',
        'rep_out': '7910', 'rep_in': '7915',
        'wait_points': {('out', PB): IMP, ('in', PB): IMP},
        'real_nums': [(BE, ST, '7900 7902 7904 7906 7908 7910 7912 7914 7916 7918'), (ST, BE, '7901 7903 7905 7909 7911 7913 7915 7917 7919 7921')],
        'notes': ['Beroun – Příbram – Blatná – Strakonice every 2 h: from Beroun at L:01, from Strakonice at S:14. S60 Blatná runs Strakonice – Blatná in the hours between.',
                  'This is the full line of your Os200/1 (Trains: PID). At Příbram every time stays; at Beroun 2 → 1, as on Trains: PID.',
                  'Real from Beroun 13:01, 15:01 and 19:01; the 17:01 ends at Blatná. From Strakonice 14:14, 16:18 and 18:16; the 12:14 has no real train.',
                  'It stands 17 min at Blatná both ways, where the two trains cross, and crosses S60 Blatná at Radomyšl.',
                  'Turns: 31 min at Strakonice, 8 min at Beroun. A round takes 6 h: 3 trains, one more than today. Start the new one at Strakonice, at S:14, 2 h before the first of the two others leaves there.',
                  'To build: Blatná – Radomyšl – Strakonice, with two tracks at Radomyšl.',
                  k.VEH['js60'], MORE],
        'works': 'Works in 2027: Blatná – Sedlice is closed 6 May – 2 June, Sedlice – Strakonice 6 May – 14 June and Příbram – Březnice in stages 24 August – 11 December, with buses. The card has the annual timetable.',
    },
    {
        'id': 'js60b', 'name': 'S60 Blatná', 'area': A_S60, 'svc': '3160', 'inv_svcs': {'3160'}, 'every': 120, 'terminal': [ST, BL], 'min_turn': 5,
        'rep_out': '17911', 'rep_in': '17908',
        'wait_points': {},
        'real_nums': [(ST, BL, '17901 17903 17907 17909 17911 17913 17915 17917 17919 17921'), (BL, ST, '17900 17902 17920 17904 17906 17908 17910 17912 17914')],
        'notes': ['The short trains Strakonice – Blatná between those to Beroun: from Strakonice at L:11, from Blatná at S:02.',
                  'Real from Strakonice 13:11, 15:12, 17:13 and 19:13, from Blatná 12:01, 14:02, 16:06 and 18:04.',
                  'It crosses S60 at Radomyšl both ways.',
                  'Turns: 7 min at Blatná, 26 min at Strakonice. One train.',
                  'To build with S60. Your empty line Os203 can carry it.',
                  k.VEH['js60b'], LEAVE],
        'works': 'Works in 2027: Blatná – Sedlice is closed 6 May – 2 June, Sedlice – Strakonice 6 May – 14 June, with buses. The card has the annual timetable.',
    },
    {
        'id': 'jr31', 'name': 'R11 + R31', 'area': A_R31, 'svc': ['11', '31'], 'inv_svcs': {'31', '11'}, 'every': 120, 'cat': 'R', 'terminal': [PL],
        'types': {(BR, BO): 'all_off'},
        'legs': ['Brno out', 'R31 out', 'R31 back', 'Brno in'], 'turns': [0, 5, 0, 10],
        'wait_points': {('R31 out', TB): IMP, ('R31 out', JH): 'crossing with R11 to Brno', ('R31 out', CB): 'runs on as R31', ('R31 out', PV): 'crossing with S1 to České Velenice', ('R31 out', ST): IMP, ('R31 out', HD): IMP, ('R31 out', NE): IMP,
                        ('R31 back', NE): IMP, ('R31 back', HD): IMP, ('R31 back', ST): IMP, ('R31 back', PV): 'crossing with S1 to Strakonice', ('R31 back', CB): 'runs on as R11', ('R31 back', JH): 'crossing with R11 to České Budějovice',
                        ('R31 back', TB): IMP, ('R31 back', NA): 'the stop before Brno hl. n.'},
        'real_nums': [(BR, CB, '664 662 660 658 656 654 652'), (CB, PL, '638 636 634 632 630 628 626 624'), (PL, CB, '625 627 629 631 633 635 637 639'), (CB, BR, '651 653 655 657 659 661 663 665')],
        'notes': ['One train Brno – Jihlava – Jindřichův Hradec – České Budějovice – Strakonice – Plzeň every 2 h, R11 as far as České Budějovice and R31 beyond, as the real coaches run: from Brno hl. n. at L:44, from Plzeň hl. n. at S:04, as in reality all day.',
                  'It stands at České Budějovice 9 min towards Plzeň and 8 min towards Brno.',
                  'R11 Brno – České Budějovice on Jihlavsko is the same train with the same times; type this line only.',
                  'The train reverses at Jihlava: 7 min there, 8 min on the way back.',
                  'Single track: its trains cross at Krahulov, Kostelec u Jihlavy, Jindřichův Hradec and Katovice, and it crosses S1 at Protivín.',
                  'Turns: 9 min at Plzeň hl. n. In Brno it is at the main station at S:14 and leaves at L:44; in between it stands at Brno odstavné nádraží, 15 min away. A round takes 14 h: 7 trains. Start: seven trains at Brno odstavné nádraží, 2 h apart.',
                  'To build: Zastávka u Brna – Jihlava and Jihlava město – Jindřichův Hradec (Třebíčsko, Pelhřimovsko), Veselí nad Lužnicí – České Budějovice, České Budějovice – Protivín with S1, Protivín – Strakonice – Horažďovice předměstí with two tracks at Katovice, and on to Plzeň with P1J (Plzeň-jih). Your empty line R11/1 Brno hl.n. - Plzeň hl.n. can carry it: remove its nine entries first.',
                  k.VEH['jr31'], LEAVE],
        'works': 'Works in 2027: Kostelec u Jihlavy – Horní Cerekev is closed 21 April – 16 November, Počátky-Žirovnice – Horní Cerekev 30 June – 8 August, Veselí nad Lužnicí – Počátky-Žirovnice 30 June – 16 November, Nemanice – Veselí nad Lužnicí 3 – 20 April, Nemanice – Strakonice 10 March – 4 April, Strakonice – Horažďovice předměstí 29 May – 11 June and Nepomuk – Plzeň-Koterov 6 – 24 August, with buses. The card has the annual timetable.',
    },
    {
        'id': 'jp1s', 'name': 'P1J Strakonice', 'area': A_R31, 'svc': '3201', 'inv_svcs': {'3201'}, 'every': 240, 'terminal': [ST, HD],
        'works': 'Works in 2027: Strakonice – Horažďovice předměstí is closed 29 May – 11 June, with buses. The card has the annual timetable.',
        'rep_out': '8072', 'rep_in': '1697 ',
        'wait_points': {},
        'real_nums': [(ST, HD, '1696 17532 17514 8072'), (HD, ST, '8071 17533 17505 1697')],
        'notes': ['Strakonice – Horažďovice předměstí every 4 h, for the four halts where R31 does not stop: from Strakonice 13:51 and 17:51, from Horažďovice předměstí 15:59 and 19:59.',
                  'Real from Strakonice 13:55 and 17:51, from Horažďovice předměstí 15:59. The 13:55 is a train to Klatovy, the 15:59 comes from Plzeň hl. n. (14:58).',
                  'In the game it is the only train at Pracejovice, Katovice, Dolní Poříčí and Střelské Hoštice; in reality early trains to and from Sušice, Klatovy and Plzeň stop there too.',
                  'At Horažďovice předměstí it meets P1J to and from Plzeň (Plzeň-jih) and P11 to and from Klatovy (Klatovsko).',
                  'Turns: 1 h 50 min at Horažďovice předměstí, 1 h 35 min at Strakonice. One train.',
                  'To build with R11 + R31.',
                  k.VEH['jp1s'], LEAVE],
    },
]
LEFT_OUT = {
    'S7: the short trains Volary – Stožec, and Nové Údolí 7:53 – Volary': '18051 18060 18061 18062 18064 18065',
    'R11: Jihlava 5:39 – České Budějovice': '666',
}
NOT_MODELLED = [
    '<b>S7:</b> Volary 5:55, 6:55 and 13:46 – Stožec, back at 6:20 (to Číčenice), 7:21 and 14:04, and Nové Údolí 7:53 – Volary. The trains to Vodňany and back run in the game to and from Prachatice.',
    '<b>Strakonice – Horažďovice předměstí:</b> the morning trains (Strakonice 5:45 to Plzeň and 7:40 to Horažďovice; Horažďovice předměstí 4:33, 7:08 and 7:58 to Strakonice).',
    '<b>R11:</b> Brno hl. n. 19:44 – Jihlava and Jihlava 5:39 – České Budějovice.',
    '<b>P12 Blatná – Nepomuk:</b> on Plzeň-jih, with the stations Tchořovice, Lnáře and Hradiště u Blatné.',
    '<b>On other pages:</b> S1 Strakonice – České Budějovice on Českobudějovicko; S9 Sp Strakonice – Tábor on Písecko; S8 on Prachaticko; the part of S60 you have, Beroun – Blatná, on Trains: PID.',
]
SHARED = {
    A_S7: ['From Číčenice at L:38 (Nové Údolí) and S:48 (Prachatice), into Číčenice at S:14 and L:24. R31, S1, S6 and R26 stop there.'],
    A_S60: ['Strakonice – Blatná every hour, from Strakonice at S:14 and L:11, from Blatná at L:02 and S:02.', 'At Blatná it meets P12 to and from Nepomuk (Plzeň-jih): in at S:11, out at S:48.'],
    A_R31: ['Strakonice – České Budějovice has R31 at L:07 and S1 at S:06 from Strakonice, each every 2 h; Protivín – České Budějovice also S6 and R26.', 'Strakonice needs five tracks: R31, S1, S8, S9 Sp, S60, S60 Blatná and P1J Strakonice.'],
}
DELETE = {550: 'Os200/2 [S60] Beroun - Strakonice is empty. The card writes the way to Strakonice into Os200/1, which has the trains: delete it.',
          1700: 'Os203 Blatná - Strakonice is empty: use it for S60 Blatná.', 1592: 'Sp191 Plzeň hl.n. - Strakonice is empty: delete it.',
          692: 'R11/1 [R11] Brno hl.n. - Plzeň hl.n. is empty: use it for R11 + R31.'}
TO_CHECK = [
    '<b>R11 + R31:</b> one line of 7 trains for the real through train. The other way: R11 Brno – České Budějovice (5 trains) and R31 České Budějovice – Plzeň (2 trains), as the R11 card on Jihlavsko has it; the same number of trains, but everyone changes at České Budějovice.',
    '<b>R11 + R31:</b> Veselí nad Lužnicí – Počátky-Žirovnice is closed 30 June – 16 November 2027, Počátky-Žirovnice – Horní Cerekev 30 June – 8 August and Horní Cerekev – Kostelec u Jihlavy 21 April – 16 November. No timetable for that time is published; the card shows the annual one.',
    '<b>S7:</b> one line for Nové Údolí and Prachatice, 4 trains. The other way: two lines, one to each end, with 3 and 2 trains.',
    '<b>P1J Strakonice:</b> two trains each way in 8 h. The other way: once in 8 h, the real 17:51 and 15:59, also one train.',
]
WORKS = ('<b>Works in 2027.</b> S7: Vodňany – Strunkovice nad Blanicí 20 April – 31 May, Bavorov – Prachatice until 21 May, Chroboly – Zbytiny until 3 May. S60: Blatná – Sedlice 6 May – 2 June, Sedlice – Strakonice 6 May – 14 June, Příbram – Březnice in stages 24 August – 11 December. R11 + R31: Kostelec u Jihlavy – Horní Cerekev 21 April – 16 November, Počátky-Žirovnice – Horní Cerekev 30 June – 8 August, Veselí nad Lužnicí – Počátky-Žirovnice 30 June – 16 November, Nemanice – Veselí nad Lužnicí 3 – 20 April, Nemanice – Strakonice 10 March – 4 April, '
         'Strakonice – Horažďovice předměstí 29 May – 11 June (also P1J Strakonice), Nepomuk – Plzeň-Koterov 6 – 24 August. Buses run instead; the cards show the annual timetable.')
INV = {'3107', '3160', '1060', '31', '11', '3201'}
GONE = {}

if __name__ == '__main__':
    import jr27_strakonicko as me
    k.main(me, 'strakonicko')

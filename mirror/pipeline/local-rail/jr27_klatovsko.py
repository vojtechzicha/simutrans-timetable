"""Train cards of Klatovsko (22 Dec 2026): R16 in odd hours, R16 in even hours, R16 Železná Ruda (together the full line of R16), P11, P24.
Shared part: jr27_plk.py. Notes: jr27_notes/klatovsko.md."""
import jr27_plk as k
from jr27_plk import AUTO, LEAVE, MORE

PH, SM, BE, RO, PL, PR, KT, NR, SP, ZR = ('Praha hl. n.', 'Praha-Smíchov', 'Beroun', 'Rokycany', 'Plzeň hl. n.', 'Přeštice', 'Klatovy', 'Nýrsko', 'Špičák', 'Železná Ruda-Alžbětín')
JN, HD, SU, NE = 'Janovice nad Úhlavou', 'Horažďovice předměstí', 'Sušice', 'Nemilkov'
A_R16, A_P24, A_P11 = 'Praha – Plzeň – Klatovy – Železná Ruda', 'Klatovy – Železná Ruda', 'Klatovy – Sušice – Horažďovice předměstí'
IMP = 'important station'
CL = 'Chlumčany u Dobřan'
WP = {**{(d, s): IMP for d in ('out', 'in') for s in (BE, RO, PL)}, ('out', CL): 'crossing with the R16 to Praha', ('in', CL): 'crossing with the R16 to Klatovy'}



def make(by, wd):
    """R16 in even hours: the 18:04 as the other two (the real one stops at Lužany and Borovy too). P24: the 19:53 from Železná Ruda runs on to Plzeň; here it ends at Klatovy"""
    by['760+'] = k.shifted(by['760'], 120, '760+')
    by['7501k'] = k.part(by['7501'], ZR, KT, 0, '7501k')


k.MAKE.append(make)

LINES = [
    {
        'id': 'r16', 'later': 91, 'later_when': 'reaches Klatovy', 'name': 'R16', 'area': A_R16, 'svc': '16', 'inv_svcs': {'16'}, 'every': 120, 'cat': 'R', 'terminal': [PH, KT],
        'rep_out': '762', 'rep_in': '773',
        'wait_points': dict(WP),
        'real_nums': [(PH, KT, '778 774 1706 1708 766 762 758 754 750'), (KT, PH, '757 1701 1703 765 769 773 777')],
        'notes': ['R16 in odd hours: from Praha hl. n. at L:04 and from Klatovy at S:28. The three R16 lines of this page together leave Praha at :04 and Rokycany towards Praha at :33 every hour, as your R16 does.',
                  'The three are the full line of R16 (Trains: long distance, your R16/1), in two steps. When the track reaches Klatovy, your R16/1 becomes this line and keeps its 3 trains, and R16 even hours runs every 2 h too, with 3 new trains. When it reaches Železná Ruda, R16 even hours goes to three departures in 8 hours and R16 Železná Ruda takes the fourth. Until the track reaches Klatovy nothing changes on your R16/1.',
                  'It stops at Lužany and Borovy, as the real trains of the odd hours do.',
                  'In the morning the hours without an R16 have an Sp Klatovy – Rokycany with the same coaches at the same minutes (Klatovy 8:28 and 10:28, Rokycany 10:26 and 12:26).',
                  'Turns: 59 min at Klatovy, 12 min at Praha hl. n. A round takes 6 h.',
                  'To build: Rokycany – Plzeň – Přeštice – Klatovy. Plzeň – Klatovy is single track: the R16 cross at Chlumčany u Dobřan every hour. Klatovy needs seven tracks for all its lines, as the real timetable does; until the track goes on to Železná Ruda five are enough.',
                  'Vehicles: ČD 193 + ABmz346 (372), Bbdgmee236 (370), 2× Bmz235 (369, 368), Bpee237 (367). Two of your three trains have a second Bpee237.', MORE],
    },
    {
        'id': 'r16e', 'name': 'R16 even hours', 'area': A_R16, 'svc': '16', 'inv_svcs': {'16'}, 'every': 480, 'cat': 'R', 'terminal': [PH, KT], 'loops': 3,
        'rep_out': '764', 'rep_in': '779', 'slot_trains': {0: '764 760 760+', 1: '767 771 779'},
        'wait_points': dict(WP),
        'real_nums': [(PH, KT, '772 770 764 760 756 752'), (KT, PH, '759 761 767 771 779')],
        'notes': ['R16 in even hours, three departures in 8 hours: from Praha hl. n. at 14:04, 16:04 and 18:04, from Klatovy at 13:30, 15:30 and 19:30. The fourth even hour belongs to R16 Železná Ruda (Praha 12:04, Klatovy 17:30).',
                  'Until the track goes on beyond Klatovy, type it every 120: Praha hl. n. 64, Beroun 112, Rokycany 27, Plzeň hl. n. 40, Chlumčany u Dobřan 60, Klatovy 30, Chlumčany u Dobřan 59, Plzeň hl. n. 82, Rokycany 93, Beroun 10. It then turns in 63 min at Klatovy, also with 3 trains.',
                  'It does not stop at Lužany and Borovy, as in reality.',
                  'Turns: 3 h 03 min at Klatovy, because the 17:30 in between is the train from Železná Ruda; 12 min at Praha hl. n. A round takes 8 h, so 3 trains.',
                  'Start: one train at Praha hl. n. each for 14:04, 16:04 and 18:04; the first is back for 22:04.',
                  'To build with R16.',
                  'Vehicles: ČD 193 + ABmz346 (372), Bbdgmee236 (370), 2× Bmz235 (369, 368), Bpee237 (367).', LEAVE],
    },
    {
        'id': 'r16z', 'name': 'R16 Železná Ruda', 'area': A_R16, 'svc': '16', 'inv_svcs': {'16'}, 'every': 480, 'cat': 'R', 'terminal': [PH, ZR],
        'rep_out': '768', 'rep_in': '775',
        'wait_points': {**WP, ('out', NR): 'crossing with P24 to Klatovy', ('in', NR): 'crossing with P24 to Železná Ruda', ('in', SP): 'crossing with P24 to Železná Ruda'},
        'real_nums': [(PH, ZR, '776 768'), (ZR, PH, '763 775')],
        'notes': ['The through train to Železná Ruda, once in 8 hours: Praha hl. n. 12:04 – Klatovy 14:27/14:38 – Železná Ruda-Alžbětín 15:42, back at 16:15, Klatovy 17:18/17:30, Praha 19:52. All real minutes.',
                  'The other real pair leaves Praha at 6:04 and Železná Ruda at 10:15.',
                  'Its four coaches run the whole way. In reality the 193 comes off at Klatovy and a 754 goes on; in the game the diesel engine pulls it the whole way.',
                  'Turns: 33 min at Železná Ruda-Alžbětín, 12 min at Praha hl. n. One train.',
                  'To build with R16 and P24: Klatovy – Nýrsko – Špičák – Železná Ruda-Alžbětín.',
                  'Vehicles: ČD 754 + ABmz346 (372), Bbdgmee236 (370), 2× Bmz235 (369, 368).', LEAVE],
        'works': 'Works in 2027: Nýrsko – Železná Ruda-Alžbětín is closed 13 September – 8 October, with buses. The card has the regular timetable.',
    },
    {
        # every 2 h two rounds: Klatovy L:34 – Horažďovice S:46/L:11 and Klatovy S:34 – Horažďovice L:56/S:01; three units
        'id': 'p11', 'name': 'P11', 'area': A_P11, 'svc': '3211', 'inv_svcs': {'3211'}, 'every': 120, 'terminal': [KT, HD], 'typed_legs': 2, 'min_turn': 4,
        'legs': ['17517', '17520', '17519', '17518'],
        'wait_points': {('17517', NE): '', ('17517', SU): '', ('17520', SU): '', ('17520', NE): ''},
        'stay': {(HD, f'towards {KT}'): 'terminus, stop type terminal (everyone gets off), 25 and 5 min', (NE, f'towards {HD}'): 'crossing with the train to Klatovy, 3 min', (NE, f'towards {KT}'): 'crossing with the train to Horažďovice předměstí, 1 min',
                 (SU, f'towards {HD}'): 'crossing with the train to Klatovy, 12 and 1 min', (SU, f'towards {KT}'): 'crossing with the train to Horažďovice předměstí, 1 and 12 min'},
        'slots': {(KT, f'towards {HD}'): ([34, 94], 'L:34 and S:34'), (NE, f'towards {HD}'): ([59, 119], 'L:59 and S:59'), (SU, f'towards {HD}'): ([34, 83], 'L:34 and S:23'),
                  (HD, f'towards {KT}'): ([11, 61], 'L:11 and S:01'), (SU, f'towards {KT}'): ([34, 94], 'L:34 and S:34'), (NE, f'towards {KT}'): ([59, 119], 'L:59 and S:59')},
        'stations': 'Klatovy – Klatovy město (x) – Luby u Klatov (x) – Vrhaveč (x) – Neznašovy (x) – Běšiny – Nemilkov – Malonice (x) – Kolinec – Mokrosuky (x) – Hrádek u Sušice – Sušice – Žichovice – Velké Hydčice – Horažďovice – Horažďovice předměstí, then the same back.',
        'real_nums': [(KT, HD, '17501 17503 17505 17507 17509 17511 17513 17515 17517 17519 17521 17523'), (HD, KT, '17500 17502 17504 17506 17508 17510 17512 17514 17516 17518 17520 17522')],
        'shared_trains': '17522',
        'notes': ['Every hour from Klatovy at :34; from Horažďovice předměstí at L:11 and S:01. Each entry has both departures, so the round is typed once.',
                  'Real: from Klatovy 13:34, 14:39, 15:34, 16:34, 17:34 and 19:34; from Horažďovice předměstí 13:11, 14:15, 15:11, 16:01, 17:11 and 19:11. The 14:15 comes from Strakonice and leaves at 14:01 here.',
                  'Single track: the trains cross at Nemilkov and at Sušice every hour. Towards Horažďovice the train of the even hours stands 12 min at Sušice, towards Klatovy the S:01 does.',
                  'At Klatovy no train runs through to or from Domažlice (P23) by day; the early trains and the 19:11 do.',
                  'Turns: 12 min at Klatovy, 25 and 5 min at Horažďovice předměstí. A round takes 6 h, so 3 trains. The round trip table shows both rounds.',
                  'Start: three trains at Klatovy, one hour apart.',
                  'To build: Klatovy – Sušice – Horažďovice předměstí, two tracks at Nemilkov and Sušice.',
                  'Vehicles: one GW Train Regio 841 RegioSpider per train, one car.', LEAVE],
        'works': 'Works in 2027: Velké Hydčice – Sušice is closed 22 March – 15 April and Sušice – Kolinec 20 September – 15 October, with buses. The card has the regular timetable.',
    },
    {
        # the real afternoon: 4 trains each way beside the R16; three units
        'id': 'p24', 'name': 'P24', 'area': A_P24, 'svc': '3224', 'inv_svcs': {'3224'}, 'every': 480, 'terminal': [KT, ZR], 'typed_legs': 2, 'min_turn': 5,
        'legs': ['7546', '7551', '7552', '7549', '7550', '7501k', '7548', '7553'],  # one train over 24 hours
        'slot_trains': {0: '7546 7548 7550 7552', 1: '7549 7551 7553 7501k'},
        'wait_points': {('out', JN): '', ('out', NR): '', ('out', SP): '', ('in', NR): '', ('in', JN): ''},
        'stay': {(KT, f'towards {ZR}'): 'terminus, stop type terminal (everyone gets off), 1 h 23 min – 3 h 25 min', (ZR, f'towards {KT}'): 'terminus, stop type terminal (everyone gets off), 39 min – 2 h 15 min',
                 (JN, f'towards {ZR}'): 'crossing with P23 and P24 to Klatovy, #', (JN, f'towards {KT}'): 'crossing with P23 and P24 from Klatovy, #',
                 (NR, f'towards {ZR}'): 'crossing with the train to Klatovy, #', (NR, f'towards {KT}'): 'crossing with the train to Železná Ruda, #',
                 (SP, f'towards {ZR}'): 'the 16:28 crosses R16 Železná Ruda, #'},
        'stations': 'Klatovy – Bezděkov u Klatov (x) – Janovice nad Úhlavou – Petrovice nad Úhlavou (x) – Nýrsko – Dešenice (x) – Zelená Lhota – Hamry-Hojsova Stráž – Hojsova Stráž-Brčálník (x) – Špičák – Železná Ruda město – Železná Ruda centrum – Železná Ruda-Alžbětín, then the same back.',
        'real_nums': [(KT, ZR, '7540 7544 7546 7548 7550 7552 7554'), (ZR, KT, '7541 7543 7545 7549 7551 7553 7501')],
        'notes': ['The real afternoon, repeated every 8 h: from Klatovy at 12:40, 15:35, 16:40 and 18:40, from Železná Ruda-Alžbětín at 12:18, 14:16, 18:18 and 19:53. R16 Železná Ruda is the fifth train each way (Klatovy 14:38, Železná Ruda 16:15).',
                  'The 19:53 runs on to Plzeň in reality.',
                  'Turns: 39 min – 2 h 15 min at Železná Ruda-Alžbětín, 1 h 23 min – 3 h 25 min at Klatovy. 3 trains, each over all departures in 24 hours: the round trip table follows one of them.',
                  'Start: three trains at Klatovy, for 12:40, 15:35 and 16:40; the first is back for 18:40.',
                  'To build: Klatovy – Nýrsko – Špičák – Železná Ruda-Alžbětín. Single track with two tracks at Nýrsko and Špičák and three at Janovice nad Úhlavou, where P23 leaves.',
                  'Vehicles: one ČD 847 RegioFox per train: 847 + 847b.', LEAVE],
        'works': 'Works in 2027: Nýrsko – Železná Ruda-Alžbětín is closed 13 September – 8 October, with buses. The card has the regular timetable.',
    },
]
LEFT_OUT = {
    'R16 and Sp: early and late trains': '748 751 753 755 1700',
    'Sp Plzeň – Železná Ruda and back: only in the ski season, in summer and at weekends': '1702 1705',
    'P11: short trains at Horažďovice and Sušice, and to Strakonice': '17524 17531 17532 17533 17535 17544 17546 17547 17548 17549 17550',
    'P24: Nýrsko and Zelená Lhota': '7512 7560 7561 7563',
}
NOT_MODELLED = [
    '<b>R16:</b> Klatovy 4:23 and 5:23 – Praha, Plzeň hl. n. 4:22 – Praha, Praha 23:44 – Plzeň hl. n. and the Sp Plzeň hl. n. 5:35 – Klatovy.',
    '<b>Sp Plzeň hl. n. 7:00 – Železná Ruda-Alžbětín and Železná Ruda-Alžbětín 15:53 – Plzeň hl. n.:</b> not every workday. They run in the ski season, the first one also in summer, otherwise at weekends.',
    '<b>P11:</b> the short trains Horažďovice předměstí 14:55 and 18:15 – Sušice, the shuttles Horažďovice předměstí – Horažďovice (16:54 and 18:54, back 17:01 and 19:01, 3 min each way), the early trains from Sušice and to Strakonice, and the late 21:16 to Sušice.',
    '<b>P24:</b> Klatovy 13:40 – Nýrsko and back at 14:00, Zelená Lhota 4:47 – Klatovy, and Plzeň hl. n. 21:10 – Klatovy – Nýrsko.',
    '<b>On other pages:</b> P2 Klatovy, the only train by day at Točník, Dehtín and Červené Poříčí, on Plzeň-sever · Rokycansko; P23 Klatovy – Domažlice on Domažlicko; P1J at Horažďovice předměstí on Plzeň-jih; the built part of R16, up to Rokycany, on Trains: long distance.',
    '<b>R31 Plzeň – Horažďovice předměstí – České Budějovice</b> (card R11 + R31) and the trains Horažďovice předměstí – Strakonice (card P1J Strakonice) are on Strakonicko.',
]
SHARED = {
    A_R16: ['Praha – Plzeň – Klatovy every hour: from Praha hl. n. at :04, from Klatovy at S:28 and L:30. One train in four of the even hours runs through to Železná Ruda.', 'P2 and P2 Hořovice (Plzeň-sever · Rokycansko) use the same track Rokycany – Přeštice.'],
    A_P24: ['Klatovy – Železná Ruda: P24 four times and R16 Železná Ruda once in 8 hours. P23 (Domažlicko) uses the same track Klatovy – Janovice nad Úhlavou.'],
    A_P11: ['At Horažďovice předměstí it meets P1J (Plzeň-jih): P11 leaves at L:11, after the train from Plzeň (in L:09); it comes in at S:46, 3 min before the train to Plzeň.'],
}
DELETE = {}
TO_CHECK = [
    '<b>R16:</b> three lines, so that the through train to Železná Ruda has its real place among the hourly trains. The other way: no through train, R16 and R16 even hours both every 2 h (6 trains), and the 14:38 and the 16:15 as a fifth P24 each way, still 3 trains. That saves one train and one track at Klatovy, but everyone changes there. Nothing changes on your R16/1 today: it is built, runs every 60 and stays so until the track reaches Klatovy.',
    '<b>P24:</b> the four real trains each way beside the R16, with 3 trains. Without the 15:35 and the 19:53 it needs 2.',
    '<b>P11:</b> every hour with 3 trains, against six real trains each way between 12:00 and 20:00. The other way: the six on their real minutes every 480, also 3 trains, with six departures to type at every entry.',
]
WORKS = ('<b>Works in 2027.</b> P11: Velké Hydčice – Sušice is closed 22 March – 15 April and Sušice – Kolinec 20 September – 15 October. P24 and R16 Železná Ruda: Nýrsko – Železná Ruda-Alžbětín is closed 13 September – 8 October. '
         'Buses run instead; the cards show the regular timetable. At Klatovy track 5 and platform 1 are out of use 15 February – 14 May; the trains run.')
INV = {'16', '3211', '3224'}
GONE = {}

if __name__ == '__main__':
    import jr27_klatovsko as me
    k.main(me, 'klatovsko')

"""Train cards of Jindřichohradecko (28 Dec 2026): S5. S3 to Jindřichův Hradec runs on to Lipno and is on Českokrumlovsko, S23 on Táborsko.
Shared part: jr27_jhc.py. Notes: jr27_notes/jindrichohradecko.md."""
import jr27_jhc as k
from jr27_jhc import AUTO, LEAVE, MORE

CB, VE, JH, CV, TR, LO, MA, SL, NV = 'České Budějovice', 'Veselí nad Lužnicí', 'Jindřichův Hradec', 'České Velenice', 'Třeboň', 'Lomnice nad Lužnicí', 'Majdalena', 'Suchdol nad Lužnicí', 'Nová Ves nad Lužnicí'
A_S5 = 'Veselí nad Lužnicí – Třeboň – České Velenice'


def make(by, wd):
    """S5: two of its six trains move by a few minutes, so that all trains and R17 cross where there is a second track: the 15:35 four minutes later, the 4:05 from České Velenice runs at 16:08."""
    by['8719+4'] = k.shifted(by['8719'], 4, '8719+4')
    by['8702+3'] = k.shifted(by['8702'], 723, '8702+3')


k.MAKE.append(make)

LINES = [
    {
        'id': 'js5', 'name': 'S5', 'area': A_S5, 'svc': '3105', 'inv_svcs': {'3105'}, 'every': 240, 'terminal': [VE, CV], 'typed_legs': 2, 'loops': 3,
        'stay': {(TR, f'towards {CV}'): 'important station, #', (SL, f'towards {CV}'): 'important station, #', (SL, f'towards {VE}'): 'important station, #', (TR, f'towards {VE}'): 'important station, #',
                 (VE, f'towards {CV}'): 'terminus, stop type terminal (everyone gets off), 18 min – 1 h 34 min', (CV, f'towards {VE}'): 'terminus, stop type terminal (everyone gets off), 14 min – 1 h 23 min'},
        'legs': ['8717', '8702+3'], 'slot_trains': {0: '8717 8719+4 8723', 1: '8720 8702+3 8722'},
        'wait_points': {('8717', TR): '', ('8717', SL): '', ('8702+3', SL): '', ('8702+3', TR): ''},
        'real_nums': [(VE, CV, '8701 8703 2189 8705 8711 8713 8715 8717 8719 8723 8725 8727 8729'), (CV, VE, '8702 8704 8706 8708 8710 8714 8716 8720 8722 8724 8726 8728')],
        'notes': ['Three trains in every 4 h with all stops: from Veselí nad Lužnicí 14:32, 15:39 and 16:45, from České Velenice 15:24, 16:08 and 17:00. The R17 to and from České Velenice (Českobudějovicko) is the fourth: Veselí 17:42, České Velenice 17:25.',
                  'Real from Veselí nad Lužnicí 13:52, 14:32, 15:35, 16:45 and 18:45, from České Velenice 13:10, 14:16, 15:24, 17:00 and 19:11. The 15:35 leaves 4 min later here. The 13:52, 14:16 and 18:45 have a train at 13:42 (R17), 13:25 (R17) or 15:24, and 18:32.',
                  'Single track: the trains cross at Lomnice nad Lužnicí, Třeboň, Majdalena, Suchdol nad Lužnicí and Nová Ves nad Lužnicí, all with two tracks. Třeboň and Suchdol are timed both ways.',
                  'Each of the 3 trains keeps to its own round of 4 h; the round trip table shows the first. The waits are 14 min to 1 h 23 min at České Velenice, 18 min to 1 h 34 min at Veselí.',
                  'Start: two trains at Veselí nad Lužnicí, for 14:32 and 15:39, and one at České Velenice, for 15:24.',
                  'To build: Veselí nad Lužnicí – Třeboň – Suchdol nad Lužnicí – České Velenice. České Velenice needs three tracks: S5, R17 and S1 stand there at the same time.',
                  k.VEH['js5'], LEAVE],
        'works': 'Works in 2027: the line is to be electrified. České Velenice – Nová Ves nad Lužnicí is closed from 16 September to 10 December, the rest by day until 25 October, and more closures follow until 2029, with buses. The card has the annual timetable.',
    },
]
LEFT_OUT = {
    'České Velenice – Gmünd NÖ': '2190 2192 2102 2106 2108 2110 2114 2118 2126 2111 2115 2117 2119 2123 2125 2127 2131 2191',
}
NOT_MODELLED = [
    '<b>České Velenice – Gmünd NÖ:</b> the short trains over the border, one station and 3 min, every 2 h.',
    '<b>Narrow gauge from Jindřichův Hradec:</b> no train on a workday in January. The national timetable has trains to Horní Skrýchov and Jindřiš from 26 March to 31 October.',
    '<b>On other pages:</b> S3 Jindřichův Hradec – České Budějovice – Lipno nad Vltavou on Českokrumlovsko; S23 Jindřichův Hradec – Veselí nad Lužnicí – Tábor – Chotoviny, which can run today, on Táborsko; '
    'R11 + R31 Brno – Jindřichův Hradec – České Budějovice – Plzeň on Strakonicko; 227 (S14) to Dačice and Slavonice on Jihlavsko; R17 to České Velenice and S1 on Českobudějovicko.',
]
SHARED = {
    A_S5: ['At Veselí nad Lužnicí two trains of S5 can wait at the same time, beside Ex7, R17, S2, S3, S23 and R11.',
           'Jindřichův Hradec has no line that ends on this page: S3 leaves at L:45, S23 at S:26, R11 at S:59 to České Budějovice and at L:00 to Brno. It needs three tracks: two R11 meet there while a train of S3 waits.'],
}
DELETE = {2227: 'Os225/1 [S3] Veselí n/L - Jindřichův Hradec is empty. S23 (Táborsko) serves its stations today, and S3 later runs through on Sp225/1: delete it.'}
TO_CHECK = [
    '<b>S5:</b> three trains in 4 h and an R17 as the fourth, 3 trains. The other way: every 2 h with 2 trains, but then the small stops have 4 trains each way in the afternoon instead of 6, really 5.',
    '<b>S5 and R17 to České Velenice:</b> closures for the electrification from 16 September 2027 on, some until 2029. No timetable for that time is published; the card shows the annual one.',
]
WORKS = ('<b>Works in 2027.</b> Veselí nad Lužnicí – České Velenice (S5, R17) from 16 September, with more closures until 2029; Veselí nad Lužnicí – Jindřichův Hradec – Počátky-Žirovnice (S3, R11, S23) 30 June – 16 November. '
         'Buses run instead; the cards show the annual timetable.')
INV = {'3105'}
GONE = {}

if __name__ == '__main__':
    import jr27_jindrichohradecko as me
    k.main(me, 'jindrichohradecko')

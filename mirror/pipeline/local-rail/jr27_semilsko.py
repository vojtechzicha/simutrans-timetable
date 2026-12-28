"""Train cards of Semilsko, okres Semily (28 Dec 2026): L3 Liberec – Turnov – Stará Paka – Jaroměř, L9 Martinice – Jablonec nad Jizerou. V50, L5, V51 Lomnice and V41 stand on
Hradecko · Jičínsko, S35 and R43 on Mladoboleslavsko, R14 Pardubice – Liberec on Trutnovsko, R21 and L31 on Jablonecko. Shared part: jr27_liberecky.py. Notes: jr27_notes/semilsko.md."""
import jr27_liberecky as k
from jr27_liberecky import LEAVE

LB, HM, TU, SE, SP, MO, JA = 'Liberec', 'Hodkovice nad Mohelkou', 'Turnov', 'Semily', 'Stará Paka', 'Mostek', 'Jaroměř'
MA, JI, JJ = 'Martinice v Krkonoších', 'Jilemnice', 'Jablonec nad Jizerou'
A_030, A_042 = 'Liberec – Turnov – Stará Paka – Jaroměř', 'Martinice v Krkonoších – Jilemnice – Jablonec nad Jizerou'
XO, XI = 'crossing with L3 to Liberec', 'crossing with L3 to Jaroměř'

LINES = [
    {
        'id': 'l3', 'name': 'L3', 'area': A_030, 'svc': '5003', 'every': 120, 'cat': 'Os', 'terminal': [LB, JA],
        'rep_out': '5417', 'rep_in': '5426',
        'real_nums': [(LB, JA, '5401 5409 5411 5413 5415 5417 5419 5421 5423'), (JA, LB, '5410 5412 5414 5418 5422 5424 5426')],
        # Správa železnic plans buses Stará Paka – Semily 2 September – 1 October 2027 (the sentence stands on R14 too)
        'works': 'Works in 2027: Stará Paka – Semily is closed 2 September – 1 October, with buses. The card has the regular timetable.',
        'wait_points': {('out', HM): XO, ('in', HM): XI, ('out', SE): XO, ('in', SE): XI, ('out', MO): XO, ('in', MO): XI},
        'notes': ['Every 2 h from Liberec at S:30 and from Jaroměř at S:22. R14 (Trutnovsko) has the same road and stops at the bigger stations only.',
                  'It stops everywhere. It is the only train by day at Bělá u Staré Paky, Levínská Olešnice, Horka u Staré Paky, Borovnice, Borovnička, Mostek, Bílá Třemešná, Žireč, Kuks and Jaroměř zastávka.',
                  'The real 10:30 and 18:30 from Liberec end at Stará Paka, the 16:30 at Horka u Staré Paky, and the 9:36 and 13:36 to Liberec start at Stará Paka; in the game every train runs to and from Jaroměř.',
                  'It stands 18 min at Turnov both ways, 16 and 12 min at Stará Paka and 13 min at Mostek.',
                  'Turns: 48 min at Jaroměř, 1 h 08 min at Liberec: 4 trains. First start: at Liberec, one train at each S:30.',
                  'To build: Liberec – Turnov – Semily – Stará Paka – Dvůr Králové nad Labem – Jaroměř with R14. Two L3 cross at Hodkovice nad Mohelkou, Semily and Mostek: two tracks there. '
                  'Stará Paka needs five tracks (V41, V51 Lomnice, L5, R14 and this line), and at Turnov your five are enough until both V50 lines run there: then a sixth.',
                  'At Jaroměř your four tracks are enough: it stands there from L:34 to S:22, and at L:57 – S:03 a 031 train stands beside it.',
                  'Vehicles: one Arriva 642 Desiro: 642A + 642B.', LEAVE],
        'game': {'new': 'the stations Turnov and Jaroměř are there, the track between them is not.'},
    },
    {
        'id': 'l9', 'name': 'L9', 'area': A_042, 'svc': '5009', 'every': 120, 'cat': 'Os', 'terminal': [MA, JJ], 'min_turn': 4,
        'rep_out': '15510', 'rep_in': '15511',  # one unit going to and fro (vagonweb 2027: 15509 → 15510 → 15511)
        'works': 'Works in 2027: the whole line is closed 7 – 24 June, with buses. The card has the regular timetable.',
        'wait_points': {},
        'notes': ['Every 2 h from Martinice v Krkonoších at L:02 and from Jablonec nad Jizerou at S:10, as in reality all day.',
                  'It stands 12 min at Jilemnice both ways.',
                  'Turns: 18 min at Jablonec nad Jizerou, 4 min at Martinice v Krkonoších. One train.',
                  'To build: Martinice v Krkonoších – Jilemnice – Jablonec nad Jizerou, one track all the way. Martinice needs three tracks: two V41 cross there while this train stands (S:58 – L:02).',
                  'On weekends and holidays some trains go on to Rokytnice nad Jizerou; on workdays none does, so its station has no train.',
                  'Vehicles: one ČD 814 RegioNova: 914 + 814.0.', LEAVE],
        'game': {'new': 'none of its track is built.'},
    },
]
LEFT_OUT = {
    'L3: Sp Liberec 13:23 – Stará Paka, and Sp Semily 5:11 and Horka u Staré Paky 5:12 – Liberec': '1288 1290 1293',
    'L3: early and late trains on a part of the line': '5400 5402 5403 5404 5405 5406 5407 5408 5425 5427 5429 5430',
    'L9: short trains Jilemnice – Martinice and back': '15541 15542',
}
NOT_MODELLED = [
    '<b>L3, Sp:</b> Liberec 13:23 – Stará Paka 14:52 once a day; Semily 5:11 and Horka u Staré Paky 5:12 – Liberec in the morning.',
    '<b>L3 on Fridays:</b> Stará Paka 14:59 – Turnov.',
    '<b>L3, early and late:</b> Semily 4:13, 4:49, 6:03 and 22:00 – Liberec; Stará Paka 4:27 – Semily, 4:41 and 6:33 – Jaroměř; Turnov 5:38 – Nová Paka and back 6:53; Liberec 21:52 – Stará Paka, 22:41 and 23:35 – Semily.',
    '<b>L9:</b> Jilemnice 4:52 – Martinice v Krkonoších and back 20:58.',
    '<b>Summer and weekends only:</b> L35 Liberec – Turnov – Spálov, L34 Liberec – Rovensko pod Troskami (May and June), V5 Hradec Králové – Turnov, and the steam trains.',
    '<b>On other pages:</b> V50 Turnov and V50 Turnov extra (Rovensko pod Troskami, Hrubá Skála, Turnov), V41 (Roztoky u Jilemnice, Martinice v Krkonoších), L5 and V51 Lomnice (Lomnice nad Popelkou) on Hradecko · Jičínsko; R14 Pardubice – Turnov – Liberec on Trutnovsko; '
    'S35 Mladá Boleslav – Turnov on Mladoboleslavsko; R21 Praha – Turnov – Tanvald and L31 (Spálov) on Jablonecko.',
]
SHARED = {
    A_030: ['From Liberec both leave in the even hours, as in reality: R14 at S:05, L3 at S:30. Beyond Turnov they are about an hour apart (R14 at S:40, L3 at L:31), because L3 stands there. Turnov – Železný Brod also has R21 every 2 h.',
            'At Stará Paka L3 to Jaroměř stands S:17 – S:33 and meets R14 to Liberec, V41 to Trutnov and V51 Lomnice; L3 to Liberec stands L:24 – L:36 and meets R14 to Pardubice, V41 to Kolín and V51 Lomnice.'],
    A_042: ['Martinice v Krkonoších also has V41 Kolín – Trutnov every 2 h (Hradecko · Jičínsko).'],
}
INV = {'5003', '5009'}
GONE = {}
DELETE = {}
TO_CHECK = []
WORKS = '<b>Works in 2027.</b> L3: Stará Paka – Semily is closed 2 September – 1 October. L9: the whole line 7 – 24 June. Buses run instead; the cards show the regular timetable.'

if __name__ == '__main__':
    import jr27_semilsko as me
    k.main(me, 'semilsko')

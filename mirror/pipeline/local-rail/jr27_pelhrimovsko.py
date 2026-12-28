"""Train card of Pelhřimovsko, okres Pelhřimov (22 Dec 2026): 224 Tábor – Pelhřimov – Jihlava. 237 to Humpolec is on Havlíčkobrodsko, R11 (Horní Cerekev, Počátky-Žirovnice) on
Jihlavsko. Shared part: jr27_vysocina.py. Notes: jr27_notes/pelhrimovsko.md."""
import jr27_vysocina as k
from jr27_vysocina import LEAVE

TA, PE, HC, NC, KO, JI = 'Tábor', 'Pelhřimov', 'Horní Cerekev', 'Nová Cerekev', 'Kostelec u Jihlavy', 'Jihlava'
A_224 = 'Tábor – Pelhřimov – Jihlava'

LINES = [
    {
        'id': 'l224', 'name': '224', 'area': A_224, 'svc': ['3113', None], 'every': 120, 'terminal': [TA, JI],
        'rep_out': '18414', 'rep_in': '18419',  # Jihlava: in :20, out :37; Tábor: in :52, out :05
        'extra_real': {'out': ['18408'], 'in': ['18417']},
        'wait_points': {('out', NC): 'crossing with the train to Tábor', ('in', NC): 'crossing with the train to Jihlava',
                        ('out', KO): 'crossing with the train to Tábor', ('in', KO): 'crossing with the train to Jihlava'},
        'notes': ['Every 2 h from Tábor at L:05 and from Jihlava at S:37, as in reality all day.',
                  'Tábor 14:19 to Pelhřimov has no train in the game: from 12:00 to 20:00 five trains run there in reality and four back.',
                  'Single track: the trains cross at Nová Cerekev and at Kostelec u Jihlavy at :59; both are timed both ways.',
                  'Turns: 13 min at Tábor, 1 h 17 min at Jihlava, as in reality. Once a day the real train uses that stand for a trip to Dobronín (13:24 there, 14:22 back). 3 trains. First start: at Tábor, one train at each L:05.',
                  'Horní Cerekev – Jihlava město is also R11, Kostelec u Jihlavy – Jihlava město 227 and 227 Sp, Jihlava město – Jihlava also R9 Jihlava and 225.',
                  'To build: Tábor-Měšice – Pelhřimov – Horní Cerekev – Kostelec u Jihlavy – Jihlava město, with two tracks at Nová Cerekev, Horní Cerekev and Kostelec u Jihlavy. Your station Pelhřimov stands already, with four tracks but no line to it. '
                  'There is no card for Tábor – Tábor-Měšice alone: the train would stand 1 h 42 min at a halt.',
                  'Your empty line Os224/1 [S13] can carry it.',
                  'Vehicles: ČD 814 RegioNova, two cars: 914 + 814 (your 814 in the Vysočina paint fits).', LEAVE],
        'works': 'Works in 2027: buses Pelhřimov – Horní Cerekev 2 – 20 April and Horní Cerekev – Kostelec u Jihlavy 21 April – 16 November. The card has the regular timetable.',
    },
]
LEFT_OUT = {
    '224: the short trains Tábor – Pelhřimov (Tábor 14:19 and 21:29; Pelhřimov 3:46, 6:29 and 7:46)': '18403 18407 18409 18412 18422',
    '224: Batelov 5:03 – Tábor and Tábor 19:05 – Kostelec u Jihlavy': '18405 18418',
}
NOT_MODELLED = [
    '<b>224:</b> the short trains Tábor 14:19 and 21:29 – Pelhřimov and Pelhřimov 3:46, 6:29 and 7:46 – Tábor (in the afternoon one more train than on the card, one way), Batelov 5:03 – Tábor, and the end of Tábor 19:05, which stops at Kostelec u Jihlavy.',
    '<b>Early and late trains</b> Horní Cerekev 4:35 – Dobronín, Dobronín 6:22 – Pelhřimov, Jihlava 20:40 – Horní Cerekev and Kostelec u Jihlavy 22:59 – Horní Cerekev.',
]
SHARED = {A_224: ['224 is the only train Tábor – Horní Cerekev. R11 (Jihlavsko) stops at Horní Cerekev and Počátky-Žirovnice.']}
INV = {None, '3113'}
GONE = {'l224-built': 'one sentence on l224'}
DELETE = {1656: 'Os224/2 [S13] Tábor - Pelhřimov has two stops and no train, and 224 is one line (Os224/1): delete it.'}
TO_CHECK = [
]
WORKS = ('<b>Works in 2027.</b> 224: buses Pelhřimov – Horní Cerekev 2 – 20 April and Horní Cerekev – Kostelec u Jihlavy 21 April – 16 November. R11 (Jihlavsko): the same closure, further on also Počátky-Žirovnice – '
         'Horní Cerekev 30 June – 8 August and Veselí nad Lužnicí – Počátky-Žirovnice 30 June – 16 November. 237 (Havlíčkobrodsko): buses 3 – 16 August. The card shows the regular timetable.')

if __name__ == '__main__':
    import jr27_pelhrimovsko as me
    k.main(me, 'pelhrimovsko')

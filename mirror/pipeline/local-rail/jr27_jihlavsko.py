"""Train cards of Jihlavsko, okres Jihlava (22 Dec 2026): 227 Sp with its built part Havlíčkův Brod – Jihlava město, 227, R11. 225 (Trains: PID) and R9 Jihlava (Trains: long
distance) stand on their own sheets, 240 on Třebíčsko, 224 on Pelhřimovsko. Shared part: jr27_vysocina.py. Notes: jr27_notes/jihlavsko.md."""
import jr27_vysocina as k
from jr27_vysocina import LEAVE

HB, JI, JM, KO, TS, TE, DA, DM, SL = ('Havlíčkův Brod', 'Jihlava', 'Jihlava město', 'Kostelec u Jihlavy', 'Třešť', 'Telč', 'Dačice', 'Dačice město', 'Slavonice')
BR, BO, NA, CB, TR, JH = 'Brno hl. n.', 'Brno odstavné nádraží', 'Náměšť nad Oslavou', 'České Budějovice', 'Třebíč', 'Jindřichův Hradec'
A_227, A_R11 = 'Havlíčkův Brod / Jihlava – Telč – Dačice – Slavonice', 'Brno – Jihlava – České Budějovice'
L227S, L227 = '227 Sp', '227'
TURN = 'the train reverses here'


def make(by, wd):
    """R11 waits for its next run at Brno odstavné nádraží, 15 min beyond Brno hl. n., as R9 and R19 do: 1 h 30 min would be too long for a platform there."""
    k.depot(by, 'R11 Brno out', BO, BR, t_b=k.at(by, '656', BR))
    k.depot(by, 'R11 Brno in', BR, BO, t_a=k.at(by, '659', BR, 'arr'))


k.MAKE.append(make)

LINES = [
    {
        'id': 'l227sp', 'name': L227S, 'area': A_227, 'svc': [None, '3114'], 'every': 120, 'cat': 'Sp', 'real_cat': 'Sp', 'terminal': [HB, DM],
        'rep_out': '1913', 'rep_in': '1910', 'min_turn': 5,  # Dačice město: in :54, out :06; Havlíčkův Brod: in :55, out :03
        'real_nums': [(HB, DM, '1903 1907 1909 1911 1913 1915'), (DM, HB, '1902 1904 1906 1908 1910 28316')],
        'wait_points': {('out', KO): TURN, ('in', KO): TURN, ('out', TS): f'crossing with {L227S} to Havlíčkův Brod', ('out', TE): f'crossing with {L227} to Jihlava město',
                        ('in', TE): f'crossing with {L227} to Slavonice', ('in', TS): f'crossing with {L227S} to Dačice město'},
        'tracks': {(HB, JI): '6', (JM, JI): '1', (JI, JM): '4', (JI, HB): '4'},
        'notes': [f'Every 2 h from Havlíčkův Brod at L:03 and from Dačice město at L:06. From Jihlava město to Dačice it runs in the odd hours at :29, {L227} in the even hours, so there is a train every hour.',
                  'Non-stop Havlíčkův Brod – Jihlava, all stops from Kostelec u Jihlavy on. The train reverses at Kostelec u Jihlavy (3 min).',
                  f'Single track from Jihlava město on: going out it waits 8 min at Třešť for the Sp coming back and crosses {L227} at Telč; coming back it crosses {L227} at Telč (4 min).',
                  'Back from Dačice město only the 15:06 is a real Sp the whole way: the 13:06 runs in reality only from Telč (13:35), the 17:06 is an Os as far as Jihlava, and the 19:06 has no real train, nor has the 19:03 from Havlíčkův Brod.',
                  'Once a day a second unit rides along: it leaves Havlíčkův Brod with the 17:03, parts from it at Jihlava and runs on to Znojmo (17:34 – 19:06). In the morning it comes from Znojmo (4:52) and joins the Sp from Slavonice at Jihlava (6:32). It is not in the game: see Trains to check.',
                  'Turns: 12 min at Dačice město, 8 min at Havlíčkův Brod: 2 trains. In reality they change with the Humpolec railcars (237, Havlíčkobrodsko) at Havlíčkův Brod on some trips; here each line keeps its own.',
                  'To build: Jihlava město – Kostelec u Jihlavy – Telč – Dačice město, with two tracks at Kostelec u Jihlavy, Třešť, Telč and Dačice.',
                  'Vehicles: ČD 847 RegioFox, two cars: 847 + 847b (in reality one of the two trains is a single 841).', LEAVE],
    },
    {
        'id': 'l227sp-built', 'name': f'{L227S} (built part)', 'area': A_227, 'svc': 'none', 'every': 120, 'cat': 'Sp', 'terminal': [HB, JM],
        'legs': [{'cut': ('1913', HB, JM)}, {'cut': ('1910', JM, HB)}], 'cut_at': [JM], 'min_turn': 5, 'real_nums': [],
        'temporary': 'built part', 'same_vehicles_as': L227S, 'wait_points': {},
        'tracks': {(HB, JI): '6', (JM, JI): '1', (JI, JM): '4', (JI, HB): '4'},
        'notes': ['The part you have: Havlíčkův Brod – Jihlava – Jihlava město, on the minutes of the full line. Four real Sp a day turn there too: Havlíčkův Brod 9:03 and 11:03, back 10:33 and 12:33.',
                  'It takes the hours between the R9 Jihlava trains, and like them it meets 225 at Šlapanov, where 225 waits.',
                  'Turns: 1 h 04 min at Jihlava město (in :27, out :31), 8 min at Havlíčkův Brod. One train.',
                  'Tracks: Havlíčkův Brod 6, which nobody uses. Jihlava město 1: 225 and R9 stand on 4, and around :26 – :32 all three are there.',
                  'Vehicles: one ČD 847 RegioFox: 847 + 847b.', LEAVE],
        'game': {'new': 'the track and the three stations are there. Your empty line Sp227/2 Havlíčkův Brod - Dačice město can carry it.', 'type_it': True, 'after': 'Trains: one new 847.'},
    },
    {
        'id': 'l227', 'name': L227, 'area': A_227, 'svc': [None, '3114'], 'every': 120, 'real_cat': 'Os', 'terminal': [JM, SL],
        'rep_out': '28307', 'rep_in': '28314',  # Slavonice: in :27, out :26; Jihlava město: in :29, out :30
        'real_nums': [(JM, SL, '1901 1905 28303 28305 28307 28309 28313 28315'), (SL, JM, '28304 28306 28308 28312 28314 28318 1914')],
        'wait_points': {('out', KO): TURN, ('in', KO): TURN, ('out', TS): f'crossing with {L227} to Jihlava město', ('out', TE): f'crossing with {L227S} to Havlíčkův Brod',
                        ('out', DA): f'crossing with {L227} to Jihlava město',
                        ('in', DA): f'crossing with {L227} to Slavonice', ('in', TE): f'crossing with {L227S} to Dačice město',
                        ('in', TS): f'crossing with {L227} to Slavonice'},
        'notes': [f'Every 2 h from Jihlava město at S:29 and from Slavonice at L:26. {L227S} runs Jihlava město – Dačice in the odd hours.',
                  'The train reverses at Kostelec u Jihlavy (3 min).',
                  f'Single track: going out it waits 8 min at Třešť and 5 min at Telč and crosses the other {L227} train at Dačice; coming back it waits 12 min at Dačice and 8 min at Telč.',
                  'The real 12:30 and 20:30 from Jihlava město end at Dačice, and the 8:12 and 14:05 start there; in the game every train runs to and from Slavonice.',
                  'Turns: 59 min at Slavonice and 1 h at Jihlava město, as the real trains do: 3 trains. First start: at Jihlava město, one train at each S:29.',
                  f'To build with {L227S}, and Dačice město – Slavonice. One track is enough at Slavonice. At Jihlava město your four tracks are then just enough: at :28 – :31 this train, 227 Sp, 225 and R9 Jihlava stand there.',
                  'Vehicles: ČD 847 RegioFox, two cars: 847 + 847b (some real trains are a single 841).', LEAVE],
    },
    {
        'id': 'lr11', 'name': 'R11', 'area': A_R11, 'svc': '11', 'every': 120, 'cat': 'R', 'terminal': [CB],
        'legs': ['R11 Brno out', '656', '665', 'R11 Brno in'], 'turns': [0, 5, 0, 10],  # České Budějovice: in :55, out :02
        'wait_points': {('656', TR): 'important station', ('665', TR): 'important station', ('656', JH): 'crossing with R11 to Brno', ('665', JH): 'crossing with R11 to České Budějovice',
                        ('665', NA): 'the stop before Brno hl. n.'},
        'notes': ['Every 2 h from Brno hl. n. at L:44 and from České Budějovice at S:02, as in reality all day.',
                  'The train reverses at Jihlava, where the real one changes from diesel to electric: 7 min there, 8 min on the way back.',
                  'In reality the same train goes on from České Budějovice to Plzeň 9 min later as R31 (S:04), and comes from there (L:54). Here R11 ends at České Budějovice; R31 has no page yet.',
                  'Turns: 7 min at České Budějovice. In Brno it is at the main station from S:14 and leaves at L:44; in between it stands at Brno odstavné nádraží, 15 min away, as R9 does. 5 trains. First start: at Brno odstavné nádraží, one train at each L:29.',
                  'Single track: it meets the other R11 at Krahulov, Kostelec u Jihlavy and Jindřichův Hradec, all three with two tracks. The minutes of 240, 224 and 227 fit in between.',
                  'To build: Zastávka u Brna – Třebíč – Jihlava with 240 (Třebíčsko) and Jihlava město – Horní Cerekev with 224 (Pelhřimovsko), then Horní Cerekev – Jindřichův Hradec. '
                  'There is no card for Jindřichův Hradec – Veselí nad Lužnicí alone, which you have: two trains would stand there most of the time. Your line R11/1 Brno hl.n. - Plzeň hl.n. can carry the full line: remove its nine old entries first.',
                  'Vehicles: 754 + Bfhpvee295 (373) + ABpee347 (372) + Bee238 (369) + Bdpee231 (368). In the game the diesel engine pulls it the whole way.', LEAVE],
        'works': 'Works in 2027: buses Kostelec u Jihlavy – Horní Cerekev 21 April – 16 November, Počátky-Žirovnice – Horní Cerekev 30 June – 8 August and Veselí nad Lužnicí – Počátky-Žirovnice 30 June – 16 November. The card has the regular timetable.',
    },
]
LEFT_OUT = {
    'R11: Brno hl. n. 19:44 – Jihlava and Jihlava 5:39 – České Budějovice': '650 666',
    '227 Sp: Slavonice 4:32 – Havlíčkův Brod': '1900',
    '227: early and late short trains': '28300 28302 28301 28321 28324 28330 28317',
    '227: short trains Dačice – Slavonice': '28322 28323 28326 28328 28325 28327',
    'early and late trains Jihlava / Dobronín – Horní Cerekev / Pelhřimov (their stops have 224 and 225)': '18440 18443 18449 18451',
    'Sp Jihlava – Znojmo and back, the unit that parts from 227 Sp': '1930 1933',
}
NOT_MODELLED = [
    '<b>227 and 227 Sp:</b> Slavonice 4:32 – Havlíčkův Brod; Telč 4:28 and 6:34 – Jihlava město, Jihlava město 5:29 – Dačice město, Sedlejov 5:14 – Dačice město, Dačice město 6:01 and 22:14 – Telč, Dobronín 22:26 – Telč; the short trains Dačice – Slavonice (Slavonice 5:10, 7:10 and 13:10; Dačice 6:20, 14:20 and 22:21).',
    '<b>Sp Jihlava 17:34 – Znojmo and Znojmo 4:52 – Jihlava:</b> once a day each way, coupled with 227 Sp between Havlíčkův Brod and Jihlava (see Trains to check).',
    '<b>R11:</b> Brno hl. n. 19:44 – Jihlava and Jihlava 5:39 – České Budějovice.',
    '<b>Early and late trains</b> Horní Cerekev 4:35 – Dobronín, Dobronín 6:22 – Pelhřimov, Jihlava 20:40 – Horní Cerekev and Kostelec u Jihlavy 22:59 – Horní Cerekev.',
]
SHARED = {
    A_227: [f'From Jihlava město to Telč and Dačice every hour at :29: {L227S} in the odd hours, {L227} in the even hours.',
            'Havlíčkův Brod – Jihlava – Jihlava město is also 225 (every hour) and R9 Jihlava (every 2 h, between the Sp).'],
    A_R11: ['R11 runs Brno – Náměšť nad Oslavou – Třebíč – Okříšky – Jihlava – Jihlava město – Horní Cerekev – Jindřichův Hradec – České Budějovice. The local trains on it: 240 (Třebíčsko), 224 (Pelhřimovsko).'],
}
INV = {None, '3114', '11'}
GONE = {'lr11-built': 'one sentence on lr11'}
DELETE = {1520: 'Sp227/1 Havlíčkův Brod - Slavonice is empty; only three early and late trains run through, and they are not modelled: delete it.'}
TO_CHECK = [
    '<b>227 Sp and Sp Znojmo, a train that parts at Jihlava:</b> once a day the Sp is two units from Havlíčkův Brod to Jihlava; one goes on to Dačice město, the other to Znojmo, and they join again on the way back. Not on a card. It would be a line of its own every 8 h with one more train '
    '(Havlíčkův Brod 17:03, Jihlava 17:34, Znojmo 19:06; Znojmo 20:52, Jihlava 22:24, Havlíčkův Brod 22:57), and 227 Sp would wait for it at Havlíčkův Brod and Jihlava also in the hours when it does not come. The Dačice part has to stand in front, because the train to Znojmo can leave only when R11 from Brno has come in (17:33). It needs the track Jihlava – Znojmo and a test in the game first.',
    '<b>R11 on to Plzeň:</b> in reality the same train runs on as R31 (České Budějovice S:04 – Plzeň L:55, back Plzeň S:04 – České Budějovice L:54). As one line Brno – Plzeň it needs 7 trains instead of 5.',
]
WORKS = ('<b>Works in 2027.</b> R11 and 224: buses Kostelec u Jihlavy – Horní Cerekev 21 April – 16 November; R11 also Počátky-Žirovnice – Horní Cerekev 30 June – 8 August and Veselí nad Lužnicí – Počátky-Žirovnice '
         '30 June – 16 November. 227: nothing in 2027. The cards show the regular timetable.')

if __name__ == '__main__':
    import jr27_jihlavsko as me
    k.main(me, 'jihlavsko')

"""Train cards of Domažlicko (22 Dec 2026): Ex36 (full line), P23, P32, P33, P33 Poběžovice. Shared part: jr27_plk.py. Notes: jr27_notes/domazlicko.md."""
import jr27_plk as k
from jr27_plk import AUTO, LEAVE, MORE

HV, PH, PL, DO, FU = 'Praha-Holešovice', 'Praha hl. n.', 'Plzeň hl. n.', 'Domažlice', 'Furth im Wald'
KT, JN, PC = 'Klatovy', 'Janovice nad Úhlavou', 'Pocinovice'
SK, HT, PO, TA, BE, BO, KL = 'Staňkov', 'Horšovský Týn', 'Poběžovice', 'Tachov', 'Bělá nad Radbuzou', 'Bor', 'Klenčí pod Čerchovem'
XO = 'crossing with the other P33 train'
A_EX, A_P23, A_P32, A_P33 = 'Praha – Plzeň – Domažlice – Furth im Wald', 'Klatovy – Domažlice', 'Staňkov – Poběžovice', 'Domažlice – Bělá nad Radbuzou – Tachov'

def make(by, wd):
    """P23: the train of 20:35 comes from Horažďovice předměstí (Os 17522); here it starts at Klatovy, and eight hours earlier it takes the place of the real 12:46"""
    by['17522k'] = k.part(by['17522'], KT, DO, 0, '17522k')


k.MAKE.append(make)

LINES = [
    {
        'id': 'ex36', 'later': 2649, 'name': 'Ex36', 'area': A_EX, 'svc': ['36', None], 'inv_svcs': {'36'}, 'every': 120, 'cat': 'EC', 'terminal': [HV, FU],
        'rep_out': '352', 'rep_in': '357',
        'stay': {(PH, f'towards {HV}'): '-'},  # no time there in the save
        'wait_points': {('out', DO): 'crossing with Ex36 to Praha', ('in', DO): 'crossing with Ex36 to Furth im Wald'},
        'real_nums': [(HV, FU, '362 360 358 356 354 352 350 364'), (FU, HV, '365 351 353 355 357 359 361 363')],
        'notes': ['Every 2 h from Praha-Holešovice at L:16 and from Furth im Wald at L:40. The real train runs on to München; in the game it turns at Furth im Wald, the first station beyond the border.',
                  'This is the full line of Ex36 (Trains: long distance), for when the track goes on beyond Rokycany. The stop at Rokycany goes then, because the real train passes it; Praha-Holešovice and Praha hl. n. stay as they are in your game (no time at Praha hl. n. towards Holešovice). 2 trains → 4.',
                  'The trains cross at Domažlice every 2 h.',
                  'Turns: 1 h 20 min at Furth im Wald, 33 min at Praha-Holešovice. A round takes 8 h.',
                  'Start: the two new trains at Praha-Holešovice, for the two L:16 departures after those of your two trains.',
                  'To build: Rokycany – Plzeň, and Plzeň – Domažlice – Furth im Wald with P3 (Plzeň-jih).',
                  'Vehicles: as in your game, a Leo Express 193 with two Leo Express and two Die Länderbahn coaches. Leo Express runs the line since 13 December 2026.', MORE],
        'works': 'Works in 2027: Plzeň – Nýřany is closed 18 January – 5 August and Nýřany – Chotěšov 5 August – 31 December. From 1 April to 14 May the trains turn at Česká Kubice. The card has the annual timetable.',
    },
    {
        # the real afternoon: 5 trains each way, two units
        'id': 'p23', 'name': 'P23', 'area': A_P23, 'svc': '3223', 'inv_svcs': {'3223'}, 'every': 480, 'terminal': [KT, DO], 'typed_legs': 2, 'min_turn': 5,
        'legs': ['17568', '17569', '17572', '17573', '17522k', '17567', '17570', '17571', '17574', '17575'],  # one train over 16 hours
        'slot_trains': {0: '17522k 17568 17570 17572 17574', 1: '17567 17569 17571 17573 17575'},
        'wait_points': {('out', PC): '', ('in', PC): '', ('out', JN): '', ('in', JN): ''},
        'stay': {(KT, f'towards {DO}'): 'terminus, stop type terminal (everyone gets off), 30 min – 1 h 33 min', (DO, f'towards {KT}'): 'terminus, stop type terminal (everyone gets off), 5 – 54 min',
                 (PC, f'towards {DO}'): 'crossing with the train to Klatovy, #', (PC, f'towards {KT}'): 'crossing with the train to Domažlice, #',
                 (JN, f'towards {DO}'): 'crossing with P23 and P24 to Klatovy, #', (JN, f'towards {KT}'): 'crossing with P23 and P24 from Klatovy, #'},
        'stations': 'Klatovy – Bezděkov u Klatov (x) – Janovice nad Úhlavou – Dubová Lhota (x) – Úborsko (x) – Pocinovice – Loučim (x) – Dobříkov na Šumavě (x) – Chodská Lhota (x) – Kdyně – Starec (x) – Kout na Šumavě (x) – Spáňov (x) – Domažlice, then the same back.',
        'real_nums': [(KT, DO, '17560 17562 17564 17566 17568 17570 17572 17574 17522'), (DO, KT, '17561 17563 17565 17567 17569 17571 17573 17575')], 'shared_trains': '17522',
        'notes': ['The real afternoon, repeated every 8 h: five trains each way, two units. From Klatovy at 14:33, 15:41, 16:49, 18:46 and 20:35, from Domažlice at 14:21, 15:29, 16:37, 18:06 and 20:03.',
                  'Eight hours before the 20:35 a train leaves at 12:35; the real one leaves at 12:46.',
                  'The 20:35 comes from Horažďovice předměstí in reality (P11). In the afternoon no train runs through at Klatovy.',
                  'Turns: 5 – 54 min at Domažlice, 30 min – 1 h 33 min at Klatovy. 2 trains, each over all departures in 16 hours: the round trip table follows one of them.',
                  'Start: one train at Klatovy for 14:33, the other for 15:41.',
                  'To build: Janovice nad Úhlavou – Pocinovice – Kdyně – Domažlice. Single track: the trains cross at Pocinovice, and at Janovice nad Úhlavou, which needs three tracks with P24.',
                  'Vehicles: one GW Train Regio 841 RegioSpider per train, one car.', LEAVE],
    },
    {
        'id': 'p32', 'name': 'P32', 'area': A_P32, 'svc': '3232', 'inv_svcs': {'3232'}, 'every': 120, 'terminal': [SK, PO],
        'rep_out': '17406', 'rep_in': '17407',
        'wait_points': {},
        'real_nums': [(SK, PO, '17400 7231 17402 17442 17404 17406 17408'), (PO, SK, '17401 17403 7232 17443 17405 17407 17409')],
        'notes': ['Every 2 h from Staňkov at S:19 and from Poběžovice at L:00.',
                  'Real: from Staňkov 14:19, 16:19 and 18:19, from Poběžovice 13:00, 15:00 and 17:20; the last one leaves at 17:00 here.',
                  'It stands 10 min at Horšovský Týn on the way to Staňkov, as in reality.',
                  'Turns: 11 min at Poběžovice, 40 min at Staňkov. One train, as in reality.',
                  'To build: Staňkov – Horšovský Týn – Poběžovice. One train, so one track is enough.',
                  'Vehicles: one ČD 814 RegioNova: 914 + 814.0.', LEAVE],
        'works': 'Works in 2027: the line is closed 13 September – 1 October, with buses. The card has the regular timetable.',
    },
    {
        'id': 'p33', 'name': 'P33', 'area': A_P33, 'svc': '3233', 'inv_svcs': {'3233'}, 'every': 120, 'terminal': [DO, TA],
        'rep_out': '7212', 'rep_in': '7219',
        'wait_points': {('out', KL): 'crossing with P33 Poběžovice', ('out', PO): XO, ('in', PO): XO, ('out', BO): XO, ('in', BO): XO},
        'real_nums': [(DO, TA, '7206 7208 7244 7212 7216 7222 7226 7228'), (TA, DO, '7241 7209 7213 7215 7219 7225 7227 7245')],
        'notes': ['Every 2 h from Domažlice at S:15 and from Tachov at L:27, the whole line.',
                  'Real: from Domažlice 12:15 and 14:15 to Tachov, 16:15 and 18:15 only to Bělá nad Radbuzou; from Tachov 13:27 and 15:30 to Domažlice, 17:30 only to Bor, 19:30 only to Bělá nad Radbuzou.',
                  'Turns: 1 h 03 min at Tachov, 53 min at Domažlice. A round takes 6 h, so 3 trains.',
                  'Start: one train at Domažlice for each of three S:15 departures in a row; the first is back for the fourth.',
                  'To build: Domažlice město – Poběžovice – Bělá nad Radbuzou – Bor – Tachov. Single track with two tracks at Klenčí pod Čerchovem and Bor and three at Poběžovice.',
                  'Vehicles: one ČD 814 RegioNova per train: 914 + 814.0.', LEAVE],
        'works': 'Works in 2027: Domažlice – Bělá nad Radbuzou is closed 13 September – 1 October, Staré Sedliště – Tachov 2 – 10 October and Bělá nad Radbuzou – Bor 11 – 29 October, with buses. The card has the regular timetable.',
    },
    {
        'id': 'p33p', 'name': 'P33 Poběžovice', 'area': A_P33, 'svc': '3233', 'inv_svcs': {'3233'}, 'every': 120, 'terminal': [DO, PO],
        'rep_out': '7234', 'rep_in': '7233',
        'wait_points': {('in', KL): 'crossing with P33 to Tachov'},
        'real_nums': [(DO, PO, '7202 7234 7218 7236'), (PO, DO, '7233 7235')],
        'notes': ['The short trains between them: from Domažlice at L:30 to Poběžovice, back at S:17.',
                  'Real: from Domažlice 13:30 (school days) and 15:30, which runs on to Bělá nad Radbuzou; back 14:17 (school days).',
                  'Turns: 16 min at Poběžovice, 41 min at Domažlice. One train.',
                  'To build with P33: at Klenčí pod Čerchovem it crosses the train to Tachov.',
                  'Vehicles: one ČD 814 RegioNova per train: 914 + 814.0.', LEAVE],
        'works': 'Works in 2027: Domažlice – Bělá nad Radbuzou is closed 13 September – 1 October, with buses. The card has the regular timetable.',
    },
]
LEFT_OUT = {
    'P33: the short trains Tachov – Bor and back': '7220 7229 7242 7243 7246',
    'P33: early trains': '7200 7201 7203 7240 7249',
}
NOT_MODELLED = [
    '<b>P33:</b> the short trains Tachov – Bor: 14:27 and 17:30 out, 8:00, 14:59 and 18:00 back. Tachov – Bor has a train every 2 h from P33. The early trains of Bělá nad Radbuzou (4:41, 5:52, 6:20, 6:25) and Domažlice 6:11 – Bor.',
    '<b>P33 beyond Poběžovice:</b> the 15:30 from Domažlice ends at Poběžovice here; P33 follows it to Bělá nad Radbuzou 50 min later.',
    '<b>Klatovy – Domažlice – Česká Kubice:</b> the trains to Babylon and Česká Kubice run only at weekends and on holidays.',
    '<b>On other pages:</b> P3 Plzeň – Domažlice on Plzeň-jih; P11 and P24 on Klatovsko; P14 Planá – Tachov on Tachovsko; the built part of Ex36, up to Rokycany, on Trains: long distance.',
]
SHARED = {
    A_EX: ['P3 (Plzeň-jih) uses the same track Plzeň – Domažlice: Ex36 passes its trains at Vejprnice, Nýřany, Chotěšov výhybna and Staňkov.'],
    A_P23: ['P24 and R16 Železná Ruda (Klatovsko) use the same track Klatovy – Janovice nad Úhlavou.'],
    A_P32: ['At Poběžovice it meets both P33 trains (:46 – :52).'],
    A_P33: ['Domažlice – Poběžovice: P33 at S:15, P33 Poběžovice at L:30. Back from Poběžovice: P33 at S:51, P33 Poběžovice at S:17.'],
}
DELETE = {}
TO_CHECK = [
    '<b>P23:</b> the five real trains each way with 2 trains. The other way: every 2 h with one train; then Domažlice – Klatovy has four trains each way in the afternoon instead of five.',
    '<b>Ex36 and the closure of 2027:</b> Plzeň – Nýřany is closed 18 January – 5 August 2027 and Nýřany – Chotěšov 5 August – 31 December. The card shows the annual timetable.',
]
WORKS = ('<b>Works in 2027.</b> Ex36: Plzeň – Nýřany is closed 18 January – 5 August 2027 and Nýřany – Chotěšov 5 August – 31 December; from 1 April to 14 May its trains turn at Česká Kubice. The card shows the annual timetable. '
         'Closures of a few weeks, with buses: P32 Staňkov – Poběžovice 13 September – 1 October; P33 Domažlice – Bělá nad Radbuzou 13 September – 1 October, Staré Sedliště – Tachov 2 – 10 October, Bělá nad Radbuzou – Bor 11 – 29 October. The cards show the regular timetable.')
INV = {'36', '3223', '3232', '3233'}
GONE = {}

if __name__ == '__main__':
    import jr27_domazlicko as me
    k.main(me, 'domazlicko')

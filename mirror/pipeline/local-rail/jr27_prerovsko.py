"""Train cards of Přerovsko, okres Přerov (22 Dec 2026): M7, M7 Přerov, M2 Vyškov (Přerov – Vyškov / Nezamyslice). R8 is the card of Trains: long distance (ld-r8).
Shared part: jr27_olk.py. Notes: jr27_notes/prerovsko.md."""
import jr27_olk as k
from jr27_olk import LEAVE

OL, PR, LI, HR, HM, VM, VS, DR = 'Olomouc hl. n.', 'Přerov', 'Lipník nad Bečvou', 'Hranice na Moravě', 'Hranice na Moravě město', 'Valašské Meziříčí', 'Vsetín', 'Drahotuše'
A_M7 = 'Olomouc – Přerov – Hranice na Moravě – Vsetín'
A_M2 = 'Přerov – Kojetín – Nezamyslice – Vyškov'
VY, NE, NM, VZ, IV, CH = 'Vyškov na Moravě', 'Nezamyslice', 'Němčice nad Hanou', 'Věžky', 'Ivanovice na Hané', 'Chropyně'
OWN, R8X = 'crossing with the other M2 train', 'crossing with R8'
HOLD = OWN + ', stop type hold (nobody gets on or off)'
IMP = 'important station'
UNIT = 'Vehicles: ČD 640.2 RegioPanter, three cars: 640.2 + 642.2 + 641.2 (2026 formation), as in the save.'
T7 = {(HR, HM): '2 at 5557,2854', (HR, DR): '3', (DR, HR): '3', (DR, LI): '2', (LI, DR): '4 at 5412,2886', (LI, 'Osek nad Bečvou'): '2',
      (VM, 'Brňov'): '1 at 5759,2954', (VM, 'Lhotka nad Bečvou'): '2 at 5760,2954', (VS, 'Jablůnka'): '2'}


def make(by, wd):
    # no passengers at Věžky 13 Dec 2026 – 11 Dec 2027 (works Kojetín – Přerov, registers/OLK/2026-12-22/works_2027.md). Owner, 1 Jan 2027: the trains out do not wait
    # there, so they run through; only the trains back, which wait for the crossing, stop, as Hold. From 12 Dec 2027: the real legs again and no 'types'.
    for n in ('23826', '23828'):
        by[n + ' through'] = dict(by[n], stops=[s for s in by[n]['stops'] if s['name'] != VZ])


k.MAKE.append(make)

LINES = [
    {
        'id': 'lm7', 'name': 'M7', 'area': A_M7, 'svc': '7107', 'every': 120, 'min_turn': 5, 'terminal': [OL, VS],
        'rep_out': '3225', 'rep_in': '3220',
        'wait_points': {('out', PR): 'the train turns round here', ('in', PR): 'the train turns round here', ('out', VM): IMP, ('in', VM): IMP},
        'tracks': {**T7, (OL, 'Grygov'): '3 at 5170,2803', (PR, 'Prosenice'): '4', (PR, 'Rokytnice u Přerova'): '4'},
        'notes': ['Every 2 h from Olomouc at S:08 and from Vsetín at S:00. M7 Přerov runs the other hours, so Přerov – Vsetín has a train every hour.',
                  'The real trains from Olomouc at 13:08 and 15:08 run through to Vsetín too; in the game the trains of the odd hours start at Přerov (M7 Přerov). Back from Vsetín the real 12:08, 13:08, 14:01 and 16:00 go to Olomouc, the 15:08, 17:08 and 18:01 to Přerov.',
                  'The real 14:08 from Olomouc ends at Hranice; from there the Sp of 14:28 goes on to Vsetín (15:52). Here the 14:08 runs through (15:55).',
                  'Turns: 5 min at Vsetín, 21 min at Olomouc.',
                  'Hustopeče nad Bečvou – Olomouc is in okres Přerov and Olomouc, Lhotka nad Bečvou – Vsetín in okres Vsetín.',
                  'Tracks: Olomouc 3, the long one at 5170,2803, because R13 Sp stands on 6 at L:52 – S:05; Přerov 4, because Leo Express uses 6; Hranice na Moravě 2 (at 5557,2854) towards Vsetín and 3 back, as Ex2: the two directions are there at the same time.',
                  UNIT, LEAVE],
        'game': {'line': 2454, 'first': 'Type it together with M7 Přerov (your Os280/2), with the game paused. S2 Vsetín until 12 June (Vsetínsko · Valašsko) comes first, R13 Sp (Olomoucko) comes after.'},
    },
    {
        'id': 'lm7p', 'name': 'M7 Přerov', 'area': A_M7, 'svc': '7107', 'every': 120, 'min_turn': 5, 'terminal': [PR, VS],
        'rep_out': '3227', 'rep_in': '3232', 'wait_points': {('out', VM): 'timing point you have in the game', ('in', VM): 'timing point you have in the game'},
        'tracks': {**T7, (PR, 'Prosenice'): '3'},
        'notes': ['Every 2 h from Přerov at L:34 and from Vsetín at L:08, between the M7 trains.',
                  'Turns: 21 min at Vsetín, 1 h 12 min at Přerov (the real 15:08 from Vsetín is in Přerov at 16:20, the next train out in this hour is the 17:34).',
                  'Tracks: Přerov 3 for the long stand, because M7 and Ex4 to Břeclav use 4 and Leo Express 6 in that time; Ex4 to Ostrava is on 3 before it comes in. Hranice na Moravě 2 (at 5557,2854) towards Vsetín and 3 back.',
                  UNIT, LEAVE],
        'game': {'line': 2351, 'first': 'Type S2 Vsetín until 12 June (Vsetínsko · Valašsko) first: it takes Os280/3 off track 2 at Vsetín. Then type this list together with M7 (your Os280/1), with the game paused.'},
    },
    {
        # the real M2 has been two trains since 13 Dec 2026: no unit runs through Přerov (see jr27_olomoucko.line_m2). One circuit over both ends: 3 trains, two lines would need 4
        'id': 'lm2v', 'name': 'M2 Vyškov', 'area': A_M2, 'svc': ['7102', '6071'], 'every': 120, 'circuit': True, 'B': f'{VY} / {NE}', 'min_turn': 5, 'terminal': [PR, VY, NE],
        'legs': ['23826 through', '23835', '23828 through', '23837'], 'types': {(VZ, PR): 'hold'},
        'wait_points': {('23826', NM): OWN, ('23828', NM): OWN, ('23835', VZ): HOLD, ('23837', VZ): HOLD,
                        ('23826', IV): R8X, ('23835', IV): R8X, ('23835', CH): R8X, ('23837', CH): R8X},
        'tracks': {(PR, CH): '9', (VZ, PR): '2', (NM, 'Měrovice nad Hanou'): '3 at 5125,3113', (NE, 'Chvalkovice na Hané'): '3', (NE, NM, 1): '3', (NE, NM, 3): '2j'},
        'notes': ['From Přerov every hour at :52, in odd hours to Vyškov, in even hours to Nezamyslice; back from Vyškov at L:03 and from Nezamyslice at S:25, in Přerov at :09.',
                  'At Přerov passengers change to and from M2 to Olomouc and Uničov (Olomoucko). In 2026 the trains ran through, as your two lines do; since 13 December 2026 nearly every daytime train starts or ends at Přerov because of the works Přerov – Kojetín.',
                  'One line over both ends, one round after the other, so 3 trains are enough; as two lines they would need 4.',
                  'Turns: 43 min at Přerov each time, 7 min at Vyškov, 50 min at Nezamyslice.',
                  'Single track: the two M2 trains cross at Němčice nad Hanou (:29 – :30) and Věžky (:00). R8 crosses them at Ivanovice na Hané both ways and at Chropyně on the way back; on the way out they wait for it at Chropyně for 2 min only (no timetable there).',
                  'Until 11 December 2027 the trains do not take passengers at Věžky. Towards Vyškov and Nezamyslice they run through; towards Přerov they wait there for the other M2 train, stop type Hold.',
                  'Chropyně is in okres Kroměříž, Němčice nad Hanou and Nezamyslice in okres Prostějov, Chvalkovice na Hané – Vyškov in okres Vyškov. The trains from Vyškov are S71 of IDS JMK.',
                  'Tracks: Přerov 9, the short track at 5314,2991 beside the S9 track; Věžky 2 and Němčice nad Hanou 3 (at 5125,3113) towards Přerov; Nezamyslice 3 for the Vyškov trains and 2j for the ones that turn there, because M1 stands on 1 at :20 – :40.',
                  UNIT, LEAVE],
        'game': {'line': 1741, 'first': 'Type it together with M2 (Olomoucko, your Os290/2), with the game paused. M2 Šternberk (Olomoucko), R12 and R12 Jeseník (Zábřežsko · Mohelnicko) come after.', 'waypoints_out': [29], 'trains': 'trains 2 → 3: one new 640.2'},
    },
]
LEFT_OUT = {
    'M2: early trains Nezamyslice 5:21 and 6:59 – Vyškov, Vyškov 7:22 – Nezamyslice': '3870 3876 3877',
    'M7: short trains (Přerov – Hranice, Hranice – Přerov, Přerov – Olomouc, Olomouc 14:08 – Hranice, Hranice 6:57 – Olomouc)': '3331 3333 3335 3339 3334 3336 3340 3344 3332 3221 3238',
    'M7: Valašské Meziříčí 4:21 – Olomouc and Přerov 22:34 – Valašské Meziříčí': '3200 3235',
    'M7 Sp: Olomouc 14:28 – Vsetín and Vsetín 6:00 – Olomouc, one a day each way on workdays': '2446 2447',
    'S9: single trains Přerov 6:39 and 16:43 – Staré Město, Otrokovice 12:46 – Přerov, and a late and an early train to and from Uherské Hradiště': '4230 4234 4237 4238 4245',
}
NOT_MODELLED = [
    '<b>M7:</b> the short trains Přerov – Hranice na Moravě (early, 15:28 and 20:04 from Hranice, 19:34 from Přerov), Přerov 4:28 – Olomouc, Olomouc 14:08 – Hranice, Hranice 6:57 – Olomouc, Valašské Meziříčí 4:21 – Olomouc and Přerov 22:34 – Valašské Meziříčí.',
    '<b>M7 Sp:</b> Olomouc 14:28 – Vsetín and Vsetín 6:00 – Olomouc (the minute of M7), one a day each way on workdays, without a stop at Přerov. On Saturdays Sp 2445 Přerov 7:38 – Vsetín 8:47.',
    '<b>S3 and S3/S4 Hranice – Studénka:</b> on Novojičínsko.',
    '<b>S9 Přerov – Břeclav:</b> on Břeclavsko · Hodonínsko. Not in the game: its single trains Přerov 6:39 and 16:43 – Staré Město and Otrokovice 12:46 – Přerov, and Přerov 23:05 – Uherské Hradiště with the 4:15 back.',
    '<b>M2 Přerov – Olomouc – Uničov</b> and <b>R13:</b> on Olomoucko.',
    '<b>M2:</b> the early trains Nezamyslice 5:21 and 6:59 – Vyškov and Vyškov 7:22 – Nezamyslice.',
    '<b>Kojetín – Tovačov:</b> no passenger trains.',
]
SHARED = {
    A_M7: ['Přerov – Vsetín has a train every hour: M7 from Olomouc in the even hours, M7 Přerov in the odd ones. R8 shares Přerov – Hranice na Moravě, Ex2 Hranice – Vsetín.'],
    A_M2: ['Přerov – Vyškov is single track, shared with R8 every hour and from Nezamyslice to Vyškov also with R12 every 2 h.'],
}
INV = {'7107', '7170', '7102', '6071'}
REFERENCES = []
GONE = {}
DELETE = {2438: 'Os304 Kojetín - Tovačov has no trains, and no passenger train runs there: delete it.'}

WORKS = ('<b>Works in 2027.</b> Lipník nad Bečvou – Drahotuše is closed from 15 February to 25 March: buses Lipník – Hranice, at times from Přerov, instead of M7. From 1 September to 26 October one track is closed between Prosenice and Lipník, with buses for some M7 trains. '
         'Vsetín – Horní Lideč is closed until 8 April: Ex2, not M7. The cards show the regular timetable, but M2 Vyškov has no passengers at Věžky until 11 December 2027.')

if __name__ == '__main__':
    import jr27_prerovsko as me
    k.main(me, 'prerovsko')

"""Train cards of Šumpersko · Jesenicko, okres Jeseník and ORP Šumperk (22 Dec 2026): M1, M10 Velké Losiny, M6 Jeseník, M6 Hanušovice, M62, M61.
Shared part: jr27_olk.py. Notes: jr27_notes/sumpersko-jesenicko.md."""
import jr27_olk as k
from jr27_olk import AUTO, LEAVE

NE, PV, OL, ZA, SU, KO = 'Nezamyslice', 'Prostějov hl. n.', 'Olomouc hl. n.', 'Zábřeh na Moravě', 'Šumperk', 'Kouty nad Desnou'
LO, BL, HA, BR, JE, LL = 'Loučná nad Desnou', 'Bludov', 'Hanušovice', 'Branná', 'Jeseník', 'Lipová Lázně'
ZU, JA, SM, VL = 'Žulová', 'Javorník ve Slezsku', 'Staré Město pod Sněžníkem', 'Velké Losiny'
A_M1 = 'Nezamyslice – Olomouc – Šumperk – Kouty nad Desnou'
A_M6 = 'Šumperk – Hanušovice – Jeseník'
A_M61 = 'Lipová Lázně – Javorník ve Slezsku'
PO = 'Postřelmov'
BH, HL, OWN6 = 'Bohdíkov', 'Horní Lipová', 'crossing with the other M6 Jeseník train'
SID, SIDT = 'Olomouc - odstavy sever', '3'  # the siding R13 Sp and R27 wait on (they use track 2)
YOURS = 'timing point you have in the game'


def make(by, wd):
    """M10 Velké Losiny waits on the sidings at Olomouc between 14:27 and 15:28 (no real train)"""
    a, b = by['2441']['stops'][-1]['arr'], by['2442']['stops'][0]['dep']
    for n, st in (('M10 in', [k._st(OL, None, a + 1), k._st(SID, a + 3, None)]), ('M10 out', [k._st(SID, None, b - 8), k._st(OL, b - 5, None)])):
        by[n] = {'num': n, 'svc': None, 'all5': True, 'depot': True, 'raw': [], 'stops': st}


k.MAKE.append(make)

LINES = [
    {
        'id': 'lm1', 'name': 'M1', 'area': A_M1, 'svc': '7101', 'every': 60, 'terminal': [NE, KO],
        'rep_out': '3732', 'rep_in': '3731',
        'wait_points': {('out', PV): YOURS, ('in', PV): YOURS, ('in', BL): 'crossing with M1 Zábřeh or R12', ('out', SU): 'crossing with the train to Nezamyslice', ('in', SU): 'crossing with the train to Kouty nad Desnou',
                        ('out', LO): 'crossing with the train to Nezamyslice', ('in', LO): 'crossing with the train to Kouty nad Desnou'},
        'tracks': {(OL, 'Olomouc-Nové Sady'): '3 at 5170,2803', (OL, 'Štěpánov'): '5', (PV, 'Bedihošť'): '5'},
        'notes': ['Every hour from Nezamyslice at :40 and from Kouty nad Desnou at :48, all stops.',
                  'Šumperk – Kouty nad Desnou is single track: the trains cross at Šumperk (:24 – :28) and at Loučná nad Desnou (:54 – :57).',
                  'From 11 August to 30 November 2027 Olomouc – Blatec is closed and buses replace the trains there; the card keeps the regular timetable.',
                  'Turns: 44 min at Kouty nad Desnou, 20 min at Nezamyslice. A round takes 6 h, so 6 trains.',
                  'Tracks: Olomouc 3, the long one at 5170,2803, towards Nezamyslice: both directions stand there at :27 – :33. Prostějov 5 towards Nezamyslice, because both directions are there at :59 – :01.',
                  'Vehicles: ČD 640.2 RegioPanter, three cars: 640.2 + 642.2 + 641.2 (2026 formation). Your four are 640, the older kind; they can stay.', AUTO],
        'game': {'line': 1152, 'first': 'Type it together with M10 Velké Losiny (your Sp290/1), with the game paused: until then its train stands on Šumperk 2z. R12 and R12 Jeseník (Zábřežsko · Mohelnicko) come after.', 'trains': 'trains 4 → 6: two new 640.2'},
    },
    {
        'id': 'lm10v', 'name': 'M10 Velké Losiny', 'area': A_M1, 'svc': '7110', 'every': 480, 'cat': 'Sp', 'terminal': [OL, VL],
        'legs': ['2442', '2441', 'M10 in', 'M10 out'], 'turns': [10, 1, 5, 1], 'wait_points': {('2442', SU): YOURS, ('2441', SU): YOURS, ('2442', 'Petrov nad Desnou'): 'crossing with M1'}, 'types': {(OL, SID): 'all_off', (SID, OL): 'all_off'},
        'stay': {(OL, f'towards {SID}'): '-', (SID, f'towards {OL}'): 'waits empty, stop type all off'},
        'real_nums': [(OL, VL, '2442'), (VL, OL, '2441 2443')],
        'tracks': {(OL, ZA): '6', (OL, SID): '6', (SID, OL): SIDT, (ZA, SU): '3', ('Petrov nad Desnou', 'Vikýřovice-Lesní'): '1'},
        'notes': ['Sp Olomouc – Šumperk – Velké Losiny every 8 h: from Olomouc at 15:28, back from Velké Losiny at 5:29.',
                  'In reality one train a day out (15:28) and two back in the morning (5:29, 6:30). The 7:28 and 23:28 from Olomouc and the 13:29 and 21:29 from Velké Losiny have no real train.',
                  'It waits 5 h 4 min at Velké Losiny and 1 h 1 min at Olomouc, there on the sidings (Olomouc odstavy sever), as R13 Sp and R27 do: R13 needs track 6 in between. One train.',
                  'It crosses M1 at Petrov nad Desnou both ways; on the way back it waits there for 2 min only (no timetable there).',
                  'M1 serves all its stops every hour.',
                  'Vehicles: ČD 640 RegioPanter, three cars: 640 + 642 + 641, as in the save.', LEAVE],
        'game': {'line': 2491, 'first': 'Type it together with M1 (your Os301), with the game paused.'},
    },
    {
        'id': 'lm6j', 'name': 'M6 Jeseník', 'area': A_M6, 'svc': '7106', 'every': 120, 'terminal': [SU, JE],
        'rep_out': '3609', 'rep_in': '3606', 'tracks': {(SU, BL): '4z', (BL, 'Bludov lázně'): '1', (BL, SU): '3'},
        'wait_points': {('out', BL): 'crossing with M6 Hanušovice', ('in', BL): 'crossing with M6 Hanušovice', ('out', BR): 'crossing with R12 Jeseník', ('in', BR): 'crossing with R12 Jeseník',
                        ('out', BH): OWN6, ('in', BH): OWN6, ('out', HL): OWN6, ('in', HL): OWN6},
        'notes': ['Every 2 h from Šumperk at S:26 and from Jeseník at L:40. M6 Hanušovice runs the other hours, so Šumperk – Hanušovice has a train every hour.',
                  'Single track: it crosses M6 Hanušovice at Bludov and R12 Jeseník at Branná, both ways, and the other M6 Jeseník train at Bohdíkov (S:57 – :59) and Horní Lipová (L:56 – :59). At Hanušovice it waits 7 and 11 min.',
                  'Turns: 1 h 27 min at Jeseník, 58 min at Šumperk, so 3 trains.',
                  'To build: Bludov – Hanušovice – Jeseník (Bludov lázně, Bohutín, Bartoňov, Ruda nad Moravou, Komňátka, Bohdíkov, Raškov, Hanušovice Holba, Hanušovice, Potůčník, Jindřichov na Moravě, Nové Losiny, Branná, Ostružná, Ramzová, Horní Lipová, Lipová Lázně, Lipová Lázně zastávka, Jeseník), with two tracks at Bohdíkov, Branná and Horní Lipová.',
                  'Bludov needs a fourth passenger track: at S:36 M6 Jeseník, M6 Hanušovice, M1 and M1 Zábřeh are all there, and your track 4 has no passenger platform. Jeseník needs three tracks: S15 and R12 Jeseník come while this train waits.',
                  'Tracks: Šumperk 4z; Bludov 1 towards Jeseník, 3 towards Šumperk.',
                  'Vehicles: two ČD 848 (848 front + 848 power + 848 rear) and one ČD 810: the 2026 formations have both on this line.', LEAVE],
    },
    {
        'id': 'lm6h', 'name': 'M6 Hanušovice', 'area': A_M6, 'svc': '7106', 'every': 120, 'terminal': [SU, HA],
        'rep_out': '3659', 'rep_in': '3662', 'tracks': {(SU, BL): '1z', (BL, 'Bludov lázně'): '1', (BL, SU): '4'},
        'wait_points': {('out', BL): 'crossing with M6 Jeseník', ('in', BL): 'crossing with M6 Jeseník'},
        'notes': ['Every 2 h from Šumperk at L:12 and from Hanušovice at S:06, between the M6 Jeseník trains.',
                  'Turns: 17 min at Hanušovice, 31 min at Šumperk. One train.',
                  'To build with M6 Jeseník. Hanušovice needs five passenger tracks: at L:55 – :59 this train, M62, R12 Jeseník both ways and 025 from Lichkov are there together.',
                  'Tracks: Šumperk 1z, while R12 is away (it stands there from L:39 to S:08); Bludov 1 towards Hanušovice, 4 towards Šumperk.',
                  'Vehicles: one ČD 848: 848 front + 848 power + 848 rear (2026 formation).', LEAVE],
    },
    {
        # one unit all afternoon, on its real minutes: 13664 → 13665 → 13666 → 13667 → 13668 → 13669 → 13670 → 13671
        'id': 'lm62', 'name': 'M62', 'area': A_M6, 'svc': '7162', 'every': 240, 'min_turn': 5, 'terminal': [HA, SM], 'circuit': True, 'B': SM, 'typed_legs': 2,
        'legs': ['13664', '13665', '13666', '13667', '13668', '13669', '13670', '13671'], 'wait_points': {},
        'stations': f'{HA} – Hanušovice zastávka – Vysoké Žibřidovice – Chrastice – {SM}, then the same back.',
        'slots': {(HA, f'towards {SM}'): ([9, 67, 129, 182], '14:07, 15:09, 16:02, 17:09, then every 4 h'),
                  (SM, f'towards {HA}'): ([33, 104, 153, 207], '14:44, 15:33, 16:27, 17:33, then every 4 h')},
        'stay': {(HA, f'towards {SM}'): 'terminus, stop type terminal (everyone gets off), 5 – 23 min', (SM, f'towards {HA}'): 'terminus, stop type terminal (everyone gets off), 5 – 17 min'},
        'notes': ['The real afternoon, repeated every 4 h: from Hanušovice at 14:07, 15:09, 16:02 and 17:09, from Staré Město pod Sněžníkem at 14:44, 15:33, 16:27 and 17:33.',
                  'Outside the afternoon the real trains run every 2 h, so then the game has about twice as many.',
                  'One train, as in reality.',
                  'To build: Hanušovice – Staré Město pod Sněžníkem.',
                  'Vehicles: one ČD 810 (2026 formation).', LEAVE],
    },
    {
        'id': 'lm61', 'name': 'M61', 'area': A_M61, 'svc': '7161', 'every': 60, 'min_turn': 5, 'terminal': [LL, JA],
        'rep_out': '13616', 'rep_in': '13619',
        'wait_points': {('out', ZU): 'crossing with the train to Lipová Lázně', ('in', ZU): 'crossing with the train to Javorník ve Slezsku'},
        'notes': ['Every hour from Lipová Lázně at :07 and from Javorník ve Slezsku at :01, as in reality from 13 to 19 h (every 2 h before that).',
                  'Single track: the trains cross at Žulová every hour (:27 – :29).',
                  'The early trains and the 13:54 from Jeseník run through between Jeseník and Javorník; in the game everyone changes at Lipová Lázně.',
                  'Turns: 6 min at Javorník ve Slezsku, 18 min at Lipová Lázně.',
                  'To build: Lipová Lázně – Javorník ve Slezsku (Lipová Lázně jeskyně, Vápenná, Žulová, Tomíkovice, Kobylá nad Vidnavkou, Velká Kraš, Horní Heřmanice, Bernartice u Javorníka, Javorník ve Slezsku), with two tracks at Žulová.',
                  'Vehicles: ČD 810, one car each (2026 formation).', AUTO],
    },
]
LEFT_OUT = {
    'M1: short trains (Olomouc – Prostějov, Olomouc – Šumperk, Zábřeh – Šumperk at other minutes, Šumperk – Velké Losiny / Kouty), early, late and single ones':
        '3761 3709 13000 3710 3708 3715 3741 3747 3753 3757 3703 3700 3705 13028 13030 3720 3740 3748 13036 13037 3702 3706 3716 3756 3738 3744 3746 3750 3701 3707 3711 3723 3721 3751 3745 3755',
    'M6: Jeseník 20:49 – Hanušovice': '3670',
    'M61: the trains Jeseník – Javorník (early, and Jeseník 13:54)': '13601 13603 13605 13604 13612',
    'M10: Sp Olomouc 20:56 – Šumperk': '2455',
}
NOT_MODELLED = [
    '<b>M1:</b> the short trains, early, late and single ones: Olomouc – Prostějov, Olomouc – Nezamyslice, Olomouc – Šumperk, Šumperk – Velké Losiny / Kouty nad Desnou. The line runs all day.',
    '<b>M10:</b> Sp Olomouc 20:56 – Šumperk.',
    '<b>M6:</b> Jeseník 20:49 – Hanušovice.',
    '<b>M61:</b> the trains that run through between Jeseník and Javorník ve Slezsku (early, and Jeseník 13:54).',
    '<b>M14 Petrov nad Desnou – Sobotín, M65 Mikulovice – Zlaté Hory:</b> trains only at weekends.',
    '<b>S15 Krnov – Głuchołazy – Jeseník:</b> on Bruntálsko. <b>Hanušovice – Lichkov (025):</b> on Orlickoústecko. <b>R12 Jeseník and M1 Zábřeh:</b> on Zábřežsko · Mohelnicko. <b>M20 Olomouc – Uničov – Šumperk:</b> on Olomoucko.',
]
SHARED = {
    A_M1: ['M1 calls everywhere. Zábřeh – Šumperk also has M1 Zábřeh and R12 (Zábřežsko · Mohelnicko), Olomouc – Prostějov M10 Prostějov (Prostějovsko) and R12.',
           'Tracks at Šumperk: R12 and M6 Hanušovice 1z, M1 2z and 3z, M6 Jeseník and M1 Zábřeh 4z, M20 5.'],
    A_M6: ['From Šumperk towards Hanušovice every hour: S:26 M6 Jeseník, L:12 M6 Hanušovice. At Hanušovice they meet R12 Jeseník, M62 and 025 from Lichkov.'],
    A_M61: ['M61 meets M6 and R12 Jeseník at Lipová Lázně.'],
}
INV = {'7101', '7110', '7106', '7162', '7161'}
GONE = {}
DELETE = {2496: 'Os291/2 [M14] Petrov n/D - Sobotín has no trains, and in reality it runs only at weekends: it can stay empty.'}

WORKS = ('<b>Works in 2027.</b> Olomouc – Blatec is closed from 11 August to 30 November: buses for M1. Hanušovice – Dolní Lipka is closed from 4 to 24 October: the trains to Lichkov (Orlickoústecko). The cards show the regular timetable.')

if __name__ == '__main__':
    import jr27_sumpersko_jesenicko as me
    k.main(me, 'sumpersko-jesenicko')

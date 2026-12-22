"""Train cards of Zábřežsko · Mohelnicko, ORP Zábřeh and ORP Mohelnice (22 Dec 2026): R12, R12 Jeseník (coupled with it), M1 Zábřeh.
Shared part: jr27_olk.py. Notes: jr27_notes/zabrezsko.md."""
import jr27_olk as k
from jr27_olk import LEAVE

BN, PV, OL, ZA, SU, JE = 'Brno hl. n.', 'Prostějov hl. n.', 'Olomouc hl. n.', 'Zábřeh na Moravě', 'Šumperk', 'Jeseník'
HA, BR, BL, PO, VY, IV = 'Hanušovice', 'Branná', 'Bludov', 'Postřelmov', 'Vyškov na Moravě', 'Ivanovice na Hané'
R12, R12J = 'R12', 'R12 Jeseník'
A_R12 = 'Brno – Olomouc – Zábřeh na Moravě – Šumperk / Jeseník'
SID = 'Česká Třebová branch station'  # the game's name of the siding on the stub towards Hanušovice, at 4852,2315
OUT, BACK = f'909 {BN} – {ZA}', f'904 {ZA} – {BN}'
YOURS = 'timing point you have in the game'
X_VY = 'crossing with the R12 the other way'
X_R8 = 'crossing with R8'
W301 = 'From 11 August to 30 November 2027 Olomouc – Blatec is closed and buses replace the trains there; the card keeps the regular timetable.'
TR = {(VY, IV): '2 at 4938,3202', (VY, BN): '3', (OL, PV): '3 at 5170,2803'}  # Olomouc: in the game the train to Brno is there from about S:49, when the one from Brno passes on 5


def make(by, wd):
    """built part of R12 Jeseník: the coaches wait on the siding (no real train). Out of Zábřeh at the real minute of the Sp (:31), back so that they stand
    behind R12 from Šumperk (in at S:21)."""
    a, b = by['2409']['stops'][0]['dep'], by['904']['stops'][2]['dep']
    assert by['904']['stops'][2]['name'] == ZA and int(a) % 60 == 31 and int(b) % 60 == 34, 'R12 changed: redo the siding legs'
    by['R12J in'] = {'num': 'R12J in', 'svc': None, 'all5': True, 'depot': True, 'raw': [], 'stops': [k._st(ZA, None, a), k._st(SID, a + 6, None)]}
    by['R12J out'] = {'num': 'R12J out', 'svc': None, 'all5': True, 'depot': True, 'raw': [], 'stops': [k._st(SID, None, b - 16), k._st(ZA, b - 10, None)]}


k.MAKE.append(make)
C12 = {(BACK, ZA): (R12, 15)}

LINES = [
    {
        'id': 'lr12', 'name': R12, 'area': A_R12, 'svc': '12', 'every': 120, 'cat': 'R', 'couple_with': 'R12', 'terminal': [SU],
        'rep_out': '909', 'rep_in': '904', 'tracks': {**TR, (SU, PO): '1z', (PO, ZA): '2'},
        'wait_points': {('out', PV): YOURS, ('in', PV): YOURS, ('out', VY): X_VY, ('in', VY): X_VY, ('in', IV): X_R8,
                        ('out', ZA): f'the {R12J} coaches stay here', ('in', ZA): f'the {R12J} coaches join here'},
        'notes': ['Every 2 h from Brno hl. n. at L:21 and from Šumperk at S:08.',
                  f'Every train takes the coaches of {R12J} between Brno and Zábřeh na Moravě. "Couple with" is on {R12J} only; here there is nothing to type for it.',
                  'Single track: the two directions cross at Vyškov na Moravě (L:55 – S:01), and R8 crosses them at Ivanovice na Hané both ways.',
                  W301,
                  'Turns: 29 min at Šumperk, 38 min at Brno. Your run to Brno odstavné nádraží in between stays as it is.',
                  'Brno – Ivanovice na Hané is in the Jihomoravský kraj.',
                  'Tracks: Vyškov na Moravě 2 (at 4938,3202) towards Olomouc, 3 towards Brno; Olomouc 3 (the long one at 5170,2803) towards Brno, because it is there early and the train from Brno comes in on 5. Postřelmov 2 towards Zábřeh, because M1 comes the other way on 1 at that minute.',
                  'Vehicles: ČD 362 + Bd264 + Bdtee276 + ABpee347 (2026 formation). Your trains have the same cars, two of them in another order.', LEAVE],
        'game': {'line': 739, 'first': 'Type it together with R12 Jeseník (your Sp292/1), with the game paused: the two run coupled. M1 (Šumpersko · Jesenicko) and M2 Vyškov (Přerovsko) come first: their trains now stand on Zábřeh 4 and Nezamyslice 3.', 'keep': ['Brno - odstavné nádraží', 26]},
    },
    {
        'id': 'lr12j', 'name': R12J, 'area': A_R12, 'svc': '7112', 'every': 120, 'cat': 'Sp', 'couple_with': 'R12', 'terminal': [JE],
        'legs': [{'cut': ('909', BN, ZA)}, '2409', '2402', {'cut': ('904', ZA, BN)}], 'turns': [5, 1, 5, 10],
        'mid': {ZA: f'parts from {R12} (towards Jeseník) or joins it (towards Brno)'}, 'couple': C12, 'couples': {(ZA, 94): (R12, 15)}, 'tracks': TR,
        'real_nums': [(ZA, JE, '2415 2401 2403 2405 2407 2409 2411 2413'), (JE, ZA, '2414 2412 2410 2408 2406 2404 2402 2400')],
        'wait_points': {('2409', BR): 'crossing with M6 Jeseník', ('2402', BR): 'crossing with M6 Jeseník', ('2409', HA): 'connections', (OUT, PV): YOURS, (BACK, PV): YOURS, (OUT, VY): X_VY, (BACK, VY): X_VY, (BACK, IV): X_R8},
        'notes': [f'The through coaches Brno – Jeseník. They run in {R12} from Brno to Zábřeh na Moravě, stay there when it leaves for Šumperk (L:26) and go on at L:31. From Jeseník at L:59 they are in Zábřeh at S:25, behind {R12} from Šumperk, and leave with it at S:34.',
                  f'"Couple with {R12}, wait up to 15 min" goes on one entry only: Zábřeh na Moravě towards Brno. They stay together through Brno and part at Zábřeh by themselves, because the next stops differ. Both lines have the same stops between Brno and Zábřeh.',
                  'Turns: 2 min at Jeseník (the engine pushes back with the control car Bdt280), 38 min at Brno. So 4 trains.',
                  W301,
                  'In reality the 750.7 and the Bdt280 stay on Zábřeh – Jeseník and only the coaches go to Brno. In the game the coaches need an engine, so the whole train goes along.',
                  'To build: Bludov – Hanušovice – Jeseník, as M6 Jeseník (Šumpersko · Jesenicko). The trains from Zábřeh do not go through Bludov station: your stub leaves the line before it.',
                  'Vehicles: ČD 750.7 + Bdt280 + Bd264 + Bdtee276 (2026 formation; on Fridays one Bee273 more). Your four have these cars, two of them with Bee273 as well.', LEAVE],
    },
    {
        'id': 'lr12j-built', 'name': R12J + ' (built part)', 'area': A_R12, 'svc': 'none', 'B': ZA, 'every': 120, 'cat': 'Sp', 'couple_with': 'R12',
        'legs': [{'cut': ('909', BN, ZA)}, 'R12J in', 'R12J out', {'cut': ('904', ZA, BN)}], 'turns': [5, 10, 5, 10], 'cut_at': [ZA],
        'mid': {ZA: f'parts from {R12} (towards the siding) or joins it (towards Brno)'}, 'couple': C12, 'couples': {(ZA, 94): (R12, 15)}, 'tracks': TR, 'types': {(SID, ZA): 'all_off'},
        'stay': {(SID, f'towards {BN}'): 'your siding at 4852,2315, stop type all off, arrives :37, 41 min', (SID, f'towards {ZA}'): 'your siding at 4852,2315, stop type all off, arrives :37, 41 min'},
        'real_nums': [], 'temporary': 'built part', 'same_vehicles_as': R12J,
        'wait_points': {(OUT, PV): YOURS, (BACK, PV): YOURS, (OUT, VY): X_VY, (BACK, VY): X_VY, (BACK, IV): X_R8},
        'notes': ['What you have now: the coaches go with R12 to Zábřeh na Moravě, wait on your siding on the stub towards Hanušovice (the game calls it Česká Třebová branch station) and go back with the next R12.',
                  'The siding gets a timetable (S:18) instead of "full load, wait 120 min". With that wait they miss the next R12 and then stand for an hour on track 4 at Zábřeh, where M1 stops.',
                  'So 3 trains are enough until the track to Jeseník is there; the full line needs 4.',
                  'The minutes at Zábřeh are those of the full line.',
                  'Vehicles: as the full line.', LEAVE],
        'game': {'line': 2455, 'first': 'Type it together with R12 (your R12), with the game paused: the two run coupled. M1 (Šumpersko · Jesenicko) and M2 Vyškov (Přerovsko) come first: their trains now stand on Zábřeh 4 and Nezamyslice 3.', 'keep': ['Brno - odstavné nádraží', 24],
                 'trains': 'trains 4 → 3: send one set to the depot from the siding, where it is not coupled (it comes back for the full line)'},
    },
    {
        'id': 'lm1z', 'name': 'M1 Zábřeh', 'area': A_R12, 'svc': '7101', 'every': 120, 'min_turn': 5, 'terminal': [ZA, SU],
        'rep_out': '13016', 'rep_in': '13021',
        'wait_points': {('out', BL): 'crossing with M1 to Nezamyslice', ('in', PO): 'crossing with M1 to Kouty nad Desnou'},
        'tracks': {(ZA, 'Zábřeh na Moravě zastávka'): '2 at 4816,2393', (BL, SU): '3', (SU, PO): '4z', (PO, 'Zábřeh na Moravě zastávka'): '2'},
        'notes': ['The short M1 trains every 2 h: from Zábřeh na Moravě at S:26 and from Šumperk at L:07. With R12 in the other hours Zábřeh – Šumperk has a second train every hour, besides M1.',
                  'It crosses M1 at Bludov on the way out and at Postřelmov on the way back; back it does not stop at Bludov.',
                  'Turns: 22 min at Šumperk, 1 h 4 min at Zábřeh na Moravě. One train.',
                  'Tracks: Zábřeh na Moravě 2, the short one at 4816,2393; Bludov 3; Šumperk 4z.',
                  'Vehicles: one ČD 640.2 RegioPanter, three cars: 640.2 + 642.2 + 641.2 (2026 formation).', LEAVE],
        'game': {'line': 2495, 'trains': 'trains 0 → 1: one new 640.2'},
    },
]
LEFT_OUT = {'R12: Olomouc 5:57 – Brno and Brno 19:21 – Olomouc': '916 915'}
NOT_MODELLED = [
    '<b>R12:</b> Olomouc 5:57 – Brno and Brno 19:21 – Olomouc.',
    '<b>270 Zábřeh na Moravě – Rudoltice v Čechách / Česká Třebová:</b> on Orlickoústecko.',
    '<b>M1 Nezamyslice – Olomouc – Šumperk – Kouty nad Desnou</b> and <b>M10 Velké Losiny:</b> on Šumpersko · Jesenicko.',
]
SHARED = {
    A_R12: ['R12 every 2 h Brno – Šumperk, with the Jeseník coaches as far as Zábřeh na Moravě. M1 Zábřeh runs Zábřeh – Šumperk in the other hours; M1 (Šumpersko · Jesenicko) every hour, all stops.',
            'Zábřeh na Moravě, track 4: R12 with the coaches (L:22 – :31, S:21 – :34) and M1 (:06 – :08, :47 – :49).'],
}
INV = {'12', '7112', '7101'}
GONE = {}
DELETE = {}

WORKS = ('<b>Works in 2027.</b> Olomouc – Blatec is closed from 11 August to 30 November: buses for R12; its route in those months is not published yet. The cards show the regular timetable.')

if __name__ == '__main__':
    import jr27_zabrezsko as me
    k.main(me, 'zabrezsko')

"""Train cards of Českolipsko (28 Dec 2026): R22 with its built part Kolín – Česká Lípa, L4 and L2 with their built parts, R14 Ústí nad Labem – Liberec. U11 stands on
Litoměřicko, U8 on Děčínsko · Ústecko. Shared part: jr27_liberecky.py. Notes: jr27_notes/ceskolipsko.md."""
import jr27_liberecky as k
from jr27_liberecky import ASIS, LEAVE, MORE, V642

KO, NY, MB, MBM, BA, OK, CL, NB, JE, KL, RU = ('Kolín', 'Nymburk hl. n.', 'Mladá Boleslav hl. n.', 'Mladá Boleslav město', 'Bakov nad Jizerou', 'Okna', 'Česká Lípa hl. n.', 'Nový Bor', 'Jedlová',
                                               'Krásná Lípa', 'Rumburk')
LB, KA, JP, BR, MI, VG, VL, BP, DC, UL = ('Liberec', 'Karlov pod Ještědem', 'Jablonné v Podještědí', 'Brniště', 'Mimoň', 'Velký Grunov', 'Vlčí Důl-Dobranov', 'Benešov nad Ploučnicí', 'Děčín hl. n.',
                                          'Ústí nad Labem hl. n.')
A_080, A_086 = 'Kolín / Mladá Boleslav – Česká Lípa – Rumburk', 'Děčín – Česká Lípa – Liberec'
R14 = 'R14 Ústí'
SIDING = 'At Kolín it waits on your siding odstavné koleje střed. Your entries there stay as they are: the siding first (All off, every 120, offset 38), the last Kolín entry All off. The table leaves them out.'
IMP = 'important station'
TURN = 'the train reverses here'


def make(by, wd):
    """R22 calls at Bezděz and Staré Splavy from the end of March to the end of October, on workdays too, and in the game; the January trains pass.
    Velký Grunov and Vlčí Důl-Dobranov have one train a day (Os 6600, Liberec 5:00): L2 calls there on request, else nothing would."""
    for n in ('1184', '1186', '1191', '1193'):
        by[n + '+'] = k.with_stops(by[n], 'Bezděz', 'Staré Splavy')
    for n in ('6612', '6619'):
        by[n + '+'] = k.with_stops(by[n], VG, VL)


k.MAKE.append(make)
R22O, R22I = f'1186+ {KO} – {CL}', f'1191+ {CL} – {KO}'

LINES = [
    {
        # from Monday to Thursday every second real train ends at Nový Bor. Every 120 to Rumburk takes the same 4 trains as a round with two ends, keeps every value of the built line and leaves
        # Nový Bor - Rumburk no thinner than it is (12:00 - 20:00 seven real trains each way with L4, eight here); the coordinator's decision after the review. The two ends: To check
        'id': 'r22', 'name': 'R22', 'area': A_080, 'svc': '22', 'every': 120, 'cat': 'R', 'terminal': [RU],
        'rep_out': '1184+', 'rep_in': '1193+',
        'real_nums': [(KO, RU, '1180 1182 1184 1186 1188 1190 1192'), (RU, KO, '1181 1183 1185 1187 1189 1191 1193')],
        'wait_points': {(w, s): IMP for w in ('out', 'in') for s in (NY, MB, BA)},
        'notes': ['Arriva. Every 2 h from Kolín at L:45 and from Rumburk at L:12.',
                  'From Monday to Thursday one real pair of the afternoon goes only to Nový Bor (in 15:56, back 16:00): the run on to Rumburk (Nový Bor 15:58) and back (Rumburk 15:12) is real only from Friday to Sunday. The 19:12 from Rumburk is an L4 in reality.',
                  'It stops at Bezděz and Staré Splavy, as your line does: the real trains do so from the end of March to the end of October.',
                  SIDING,
                  'Turns: 35 min at Rumburk, 1 h 35 min at Kolín: 4 trains.',
                  'To build: Česká Lípa – Nový Bor – Rybniště – Rumburk with L4. Two R22 cross at Nový Bor; it meets L4 at Krásná Lípa and U8 (Děčínsko · Ústecko) at Chřibská, where it does not stop: two tracks at all three.',
                  'When the track goes on beyond Česká Lípa: every value you have stays. Česká Lípa becomes an ordinary stop (Regular) with a time each way, the stations to Rumburk and back come in between, and a fourth train is needed: start it from the siding at Kolín, 2 h after the third.',
                  'Vehicles: 2× Arriva 845 as in your game: 845 + 945 + 845 + 945. In reality it is one unit from Monday to Thursday; on Fridays and Sundays some trains take a second one between Kolín and Česká Lípa.', MORE],
    },
    {
        'id': 'r22-built', 'name': 'R22 (built part)', 'area': A_080, 'svc': 'none', 'every': 120, 'cat': 'R', 'terminal': [CL],
        'legs': [{'cut': ('1186+', KO, CL)}, {'cut': ('1191+', CL, KO)}], 'cut_at': [CL], 'real_nums': [], 'temporary': 'built part', 'same_vehicles_as': 'R22',
        'wait_points': {(R22O, s): IMP for s in (NY, MB, BA)} | {(R22I, s): IMP for s in (NY, MB, BA)},
        'notes': ['The part you have: Kolín – Česká Lípa, every 2 h, on the minutes of 2027.',
                  SIDING,
                  'It waits 55 min at Česká Lípa, where the full line goes on.',
                  'Vehicles: 2× Arriva 845: 845 + 945 + 845 + 945, as in your game.', ASIS],
        'game': {'line': 388, 'keep': [0, 19]},
    },
    {
        'id': 'l4', 'name': 'L4', 'area': A_080, 'svc': '5004', 'every': 120, 'cat': 'Os', 'terminal': [MBM, RU],
        'rep_out': '6014', 'rep_in': '6013',
        'real_nums': [(MBM, RU, '6002 6004 6006 6008 6010 6012 6014 6016'), (RU, MBM, '6003 6005 6007 6009 6011 6013 6015 6017 6019')],
        'wait_points': {('out', MB): TURN, ('in', MB): TURN, ('out', OK): 'crossing with L4 to Mladá Boleslav', ('in', OK): 'crossing with L4 to Rumburk', ('out', JE): 'crossing with L4 to Mladá Boleslav', ('in', JE): 'crossing with L4 to Rumburk'},
        'notes': ['Every 2 h from Mladá Boleslav město at L:14 and from Rumburk at S:38.',
                  'The train reverses at Mladá Boleslav hl. n. (3 min out, 8 min back).',
                  'The 11:08 and the 13:08 from Mladá Boleslav město leave at :14 here. The trains that reach Rumburk at 9:18, 11:18 and 21:18 do not wait at Krásná Lípa in reality; here every train does and is there at L:24. Every second real train stops at Srní u České Lípy; here every one does.',
                  'Turns: 28 min at Mladá Boleslav město, 1 h 14 min at Rumburk: 3 trains. First start: at Mladá Boleslav město, one train at each L:14.',
                  'Česká Lípa – Rumburk is also R22 every 2 h, Rybniště – Rumburk also U8 (Děčínsko · Ústecko).',
                  'To build: Česká Lípa – Nový Bor – Rybniště – Krásná Lípa – Rumburk; your station Nový Bor stands there without track. Two L4 cross at Jedlová (and at Okna, which you have); at Krásná Lípa the train to Rumburk waits 6 min for R22 from Rumburk. Two tracks at Jedlová, Rybniště, Krásná Lípa and Rumburk are enough, also with R22, U8 and U28.',
                  V642, LEAVE],
    },
    {
        'id': 'l4-built', 'name': 'L4 (built part)', 'area': A_080, 'svc': 'none', 'every': 120, 'cat': 'Os', 'terminal': [MBM, CL],
        'legs': [{'cut': ('6014', MBM, CL)}, {'cut': ('6013', CL, MBM)}], 'cut_at': [CL], 'real_nums': [], 'temporary': 'built part', 'same_vehicles_as': 'L4',
        'wait_points': {(f'6014 {MBM} – {CL}', MB): TURN, (f'6013 {CL} – {MBM}', MB): TURN, (f'6014 {MBM} – {CL}', OK): 'crossing with L4 to Mladá Boleslav', (f'6013 {CL} – {MBM}', OK): 'crossing with L4 to Česká Lípa'},
        'tracks': {(CL, 'Srní u České Lípy'): '5'},
        'notes': ['The part you have: Mladá Boleslav město – Česká Lípa, on the minutes of the full line. It brings trains to Malá Bělá, Bělá pod Bezdězem zastávka and město, Okna, Jestřebí and Srní u České Lípy, where no train runs today.',
                  'Turns: 28 min at Mladá Boleslav město, 1 h 16 min at Česká Lípa: 2 trains.',
                  'Tracks: at Mladá Boleslav město your two are enough (062 and R43 stand there in the hours between). At Česká Lípa it has track 5, R22 stands on 2.',
                  V642, LEAVE],
        'game': {'line': 1814, 'waypoints_out': [15], 'trains': 'trains 0 → 2: two new 642'},
    },
    {
        'id': 'l2', 'name': 'L2', 'area': A_086, 'svc': '5002', 'every': 120, 'cat': 'Os', 'terminal': [LB, DC], 'min_turn': 5,
        'rep_out': '6612+', 'rep_in': '6619+',
        'real_nums': [(LB, DC, '6600 6602 6604 6606 6608 6610 6612 6614 6616'), (DC, LB, '6605 6607 6609 6611 6613 6615 6617 6619')],
        'wait_points': {('out', KA): f'crossing with {R14} to Liberec', ('in', KA): f'crossing with {R14} to Ústí nad Labem', ('out', BR): 'crossing with L2 to Liberec', ('in', BR): 'crossing with L2 to Děčín',
                        ('out', BP): 'crossing with L2 to Liberec', ('in', BP): 'crossing with L2 to Děčín'},
        'notes': [f'Every 2 h from Liberec at L:01 and from Děčín at S:45. {R14} runs in the hours between.',
                  'The 14:42 from Děčín leaves at 14:45 here. Every second real train stops at Pertoltice pod Ralskem; here every one does.',
                  'It also stops at Velký Grunov and Vlčí Důl-Dobranov: in reality only the 5:00 from Liberec does, and nothing else stops there.',
                  'One more real train runs from Děčín to Česká Lípa at 15:11 and back at 15:56, while this one stands at Děčín. It is not typed.',
                  'Turns: 1 h 35 min at Děčín, 9 min at Liberec: 3 trains. First start: at Liberec, one train at each L:01.',
                  f'To build: Mimoň – Jablonné v Podještědí – Liberec and Česká Lípa – Benešov nad Ploučnicí – Děčín. Two L2 cross at Brniště and Benešov nad Ploučnicí, L2 and {R14} at Karlov pod Ještědem, two {R14} at Rynoltice, where they do not stop: two tracks at all four. Česká Lípa has the five tracks it needs for all lines.',
                  V642, LEAVE],
    },
    {
        'id': 'l2-built', 'name': 'L2 (built part)', 'area': A_086, 'svc': 'none', 'every': 120, 'cat': 'Os', 'terminal': [MI, CL], 'min_turn': 5,
        'legs': [{'cut': ('6612+', MI, CL)}, {'cut': ('6619+', CL, MI)}], 'cut_at': [MI, CL], 'real_nums': [], 'temporary': 'built part', 'same_vehicles_as': 'L2',
        'wait_points': {}, 'tracks': {(CL, VL): '3', (MI, 'Zákupy-Božíkov'): '1'},
        'notes': ['The part you have: Mimoň – Česká Lípa, on the minutes of the full line. It brings trains to Mimoň, Zákupy-Božíkov and Vlčí Důl-Dobranov, where no train runs today.',
                  f'{R14} has the same track but would only double it (Mimoň S:36, Česká Lípa L:33): it waits for the whole line.',
                  'Turns: 16 min at Mimoň, 1 h 13 min at Česká Lípa. One train.',
                  'Tracks: Mimoň 1, Česká Lípa 3. Track 1 at Mimoň can only be left towards Česká Lípa, so the train comes in along track 2 and round the curve north of the station; you need no waypoint for it.',
                  V642, LEAVE],
        'game': {'line': 1972, 'waypoints_out': [5, 10], 'trains': 'trains 0 → 1: one new 642'},
    },
    {
        'id': 'r14u', 'name': R14, 'area': A_086, 'svc': '94', 'every': 120, 'cat': 'R', 'terminal': [LB, UL], 'min_turn': 5,
        'rep_out': '1332', 'rep_in': '1335',
        'wait_points': {(w, s): v for w, to in (('out', 'Liberec'), ('in', 'Ústí nad Labem')) for s, v in ((JP, IMP), (CL, 'crossing with L2 to ' + ('Děčín' if w == 'in' else 'Liberec')), (BP, f'crossing with {R14} to {to}'))},
        'notes': ['Arriva. Every 2 h from Liberec at S:27 and from Ústí nad Labem hl. n. at L:27, as in reality all day.',
                  'R14 Pardubice – Liberec (Trutnovsko) has the same number but is another line with trains of its own: two units there, one here.',
                  'Turns: 59 min at Ústí nad Labem, 1 h 02 min at Liberec: 3 trains. First start: at Liberec, one train at each S:27.',
                  'To build with L2, and Děčín – Ústí nad Labem with U1 and U3 (Teplicko · Mostecko). Your empty line R14B can carry it: remove its six entries first.',
                  'Vehicles: one Arriva 845: 845 + 945; on Fridays two in reality.', LEAVE],
        'game': {'new': 'only Česká Lípa – Mimoň and the station Ústí nad Labem are built (see L2).'},
    },
]
LEFT_OUT = {
    'L2: the extra round Děčín 15:11 – Česká Lípa and back': '6625 6626',
    'L2: early and late trains on a part of the line': '6601 6603 6618 6620 6622 6623 6624 6627 6629',
    'L4: early and late trains on a part of the line, and Rumburk 19:12 – Mladá Boleslav': '6001 6018 6020 6021 6022 6023 6631 16000 16001 16002 16003',
}
NOT_MODELLED = [
    '<b>L2:</b> Děčín 15:11 – Česká Lípa and back 15:56. Early and late: Česká Lípa střelnice 3:35 and Česká Lípa 4:12 and 21:34 – Liberec, Liberec 22:31 and 23:39 – Česká Lípa; Česká Lípa 4:22 and 5:56 – Děčín, Děčín 5:10 and 22:43 – Česká Lípa; on Fridays and Saturdays also Česká Lípa střelnice 23:50 – Děčín.',
    '<b>L4:</b> Rumburk 19:12 – Mladá Boleslav město, an extra train between the 18:38 and the 20:38; R22 runs in its minutes as far as Česká Lípa. Early and late: Doksy 4:50 and 22:04 – Rumburk, Mladá Boleslav 6:27 – Svor and back 21:59 to Česká Lípa, Nový Bor 3:57 – Mladá Boleslav and back 22:25, Nový Bor 23:48 – Česká Lípa, Děčín 20:43 – Česká Lípa – Doksy, and Mladá Boleslav město 20:51 – hl. n. and back 22:07.',
    '<b>L24 Liberec – Mimoň – Doksy:</b> only on weekends and holidays in July and August. <b>Praha – Doksy:</b> only on weekends from March to October.',
    '<b>On other pages:</b> U11 Louny – Úštěk – Česká Lípa on Litoměřicko; U8 Děčín – Rumburk / Varnsdorf and U28 on Děčínsko · Ústecko; S35 Mladá Boleslav – Turnov and R43 on Mladoboleslavsko; R14 Liberec – Pardubice on Trutnovsko.',
]
SHARED = {
    A_080: ['Mladá Boleslav – Česká Lípa – Nový Bor – Rumburk has a train every hour: L4 in the odd hours from Mladá Boleslav (L:23), R22 in the even hours (S:37).',
            'At Česká Lípa your five tracks are just enough when everything runs: at S:21 and L:33 L2, L4, R14, R22 and U11 stand there together.'],
    A_086: [f'Liberec – Česká Lípa – Děčín every hour in turn: L2 from Liberec at L:01, {R14} at S:27; from Děčín L2 at S:45, {R14} at L:45.'],
}
INV = {'22', '5004', '5002', '94'}
GONE = {}
DELETE = {1974: 'Sp086/1 [L24] Liberec - Doksy is empty, and no such train runs on workdays: it can stay empty or go.'}
TO_CHECK = [
    '<b>R22 with two ends, as from Monday to Thursday:</b> every second train turns at Nový Bor. It also takes 4 trains, but everything you have goes to every 240 and the round is typed twice. To Rumburk: siding offset 158, Kolín 165, Nymburk 188, Mladá Boleslav 217, Bakov nad Jizerou 227, Česká Lípa 40, Rumburk 12; '
    'back Nový Bor 60, Česká Lípa 84, Bakov nad Jizerou 128, Mladá Boleslav 142, Nymburk 169. To Nový Bor: siding 38, Kolín 45, Nymburk 68, Mladá Boleslav 97, Bakov nad Jizerou 107, Česká Lípa 160, Nový Bor 180; back Česká Lípa 204, Bakov nad Jizerou 8, Mladá Boleslav 22, Nymburk 49. '
    'It has 4 min to turn at Nový Bor, and Nový Bor – Rumburk gets six trains each way between 12:00 and 20:00 with L4, where seven run.',
]
WORKS = ''

if __name__ == '__main__':
    import jr27_ceskolipsko as me
    k.main(me, 'ceskolipsko')

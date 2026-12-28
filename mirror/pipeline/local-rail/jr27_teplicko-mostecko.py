"""Train cards of Teplicko · Mostecko (23 Dec 2026): U1, U51, U3 to Děčín, to Ústí and to Teplice, U5, U6. Shared part, how to build and the checks:
jr27_litomericko.py. Notes: jr27_notes/teplicko-mostecko.md."""
import jr27_litomericko as u

DC, UH, UZ, TP, BI, MO, CH = 'Děčín hl. n.', 'Ústí nad Labem hl. n.', 'Ústí nad Labem západ', 'Teplice v Čechách', 'Bílina', 'Most', 'Chomutov'
KV, KP, KL, LT, JO, UP, RJ, LK = 'Kadaň předměstí', 'Kadaň-Prunéřov', 'Klášterec nad Ohří', 'Litvínov', 'Jeníkov-Oldřichov', 'Úpořiny', 'Radejčín', 'Louka u Litvínova'
TB, JZ, CM = 'Třebušice', 'Jirkov zastávka', 'Chomutov město'
A_130, A_134, A_131, A_097 = 'Děčín – Ústí nad Labem – Teplice – Most – Chomutov – Kadaň', 'Litvínov – Teplice – Ústí nad Labem – Děčín', 'Ústí nad Labem – Úpořiny – Bílina – Most', 'Radejčín – Teplice'
X, IMP = 'crossing with the train the other way', 'important station'
WORKS = 'Works: one track Chomutov – Kadaň-Prunéřov until 28 May 2027 and from 15 November to 5 December, Kyjice – Chomutov from 18 March to the end of the year. The minutes here already allow for it.'


def _built(rec, num, a, b):
    """the train rec from a to b, only at the stations the save has"""
    st = [dict(s) for s in rec['stops']]
    n = [s['name'] for s in st]
    st = [s for s in st[n.index(a):n.index(b) + 1] if s['name'] in (UH, UZ, MO, TB, JZ, CM, CH)]
    st[0]['arr'], st[-1]['dep'] = None, None
    return dict(rec, num=num, stops=st)


def _legs(by, wd):
    by['6828b'], by['6829b'] = _built(by['6828'], '6828b', UH, CH), _built(by['6829'], '6829b', CH, UH)
    by['1464b'], by['1465b'] = _built(by['1464'], '1464b', UH, CH), _built(by['1465'], '1465b', CH, UH)


u.MAKE.append(_legs)
LINES = [
    {
        'id': 'u1', 'name': 'U1', 'area': A_130, 'svc': '4001', 'every': 60, 'terminal': [DC, KV],
        'legs': ['6828', '6829'], 'turns': [5, 5],
        'wait_points': {('out', UH): IMP, ('in', UH): IMP, ('out', TP): IMP, ('in', TP): IMP, ('out', BI): IMP, ('in', BI): IMP, ('out', KP): 'crossing with U51', ('in', KP): 'crossing with U51'},
        'real_ends': {(DC, KV): [(DC, KV), (UH, KV), (DC, MO)], (KV, DC): [(KV, DC), (KV, UH), (CH, DC), (MO, DC)]},
        'notes': [
            'Every hour from Děčín hl. n. at :30 and from Kadaň předměstí at :02.',
            'Turns: 7 min at Kadaň předměstí and 6 min at Děčín (both real).',
            f"Vehicles: RegioJet 640, one unit of three cars (2027 formation; {u.OBJ['640']}).", u.AUTO],
        'works': WORKS,
        'game': {'new': 'of its stations only Ústí nad Labem hl. n. – Ústí nad Labem západ and Most – Chomutov are built: type the built part.'},
    },
    {
        # the real trains go on to Děčín and Kadaň; between Ústí and Most the save has track and no station. In the game the train is at Ústí long before :57 (nonstop from Most), so
        # the 1 minute there is no risk and saves the fourth train and a platform
        'id': 'u1-built', 'name': 'U1 (built part)', 'area': A_130, 'svc': 'none', 'every': 60, 'terminal': [UH, CH], 'temporary': 'built part', 'same_vehicles_as': 'U1',
        # Ústí západ timed: 62 min from Ústí to the slot at Most are more than the interval, and the game would take a normal arrival for a late one
        'legs': ['6828b', '6829b'], 'turns': [10, 1], 'wait_points': {('out', UZ): 'timing point'},
        'part_of': 'u1',
        'tracks': {(UH, UZ): '2/5', (UZ, MO): '2', (MO, TB): '4', (TB, JZ): '2 at 1588,1383', (JZ, CM): '1', (CM, CH): '1', (CH, CM): '5', (CM, JZ): '2', (JZ, TB): '2', (TB, MO): '1 at 1588,1384',
                   (MO, UZ): '1', (UZ, UH): '1'},
        'notes': [
            'The part your track has: Ústí nad Labem hl. n. – Most – Chomutov every hour, from Ústí at :58 and from Chomutov at :34. It runs through Teplice and Bílina until their stations are built.',
            'Your track Ústí nad Labem západ – Most is single, with one loop; the real line has two tracks. U1 and U51 fit on it: they pass each other in the loop, and a late train holds up the next ones for some minutes. Add the second track before you add more trains.',
            'Turns: 11 min at Chomutov, 1 min at Ústí. Without the stops in between the train is at Ústí long before :57.',
            'Tracks at Most: 4 to Chomutov, 1 to Ústí nad Labem, because U12 has 3 and 5.',
            f"Vehicles: RegioJet 640, one unit of three cars ({u.OBJ['640']}).", u.AUTO],
        'game': {'line': 2075, 'waypoints_out': [1, 9, 17]},
    },
    {
        'id': 'u51', 'name': 'U51', 'area': A_130, 'svc': '4051', 'every': 120, 'terminal': [UH, KL],
        'legs': ['1464', '1465'], 'turns': [10, 10],
        'wait_points': {(d, n): w for d in ('out', 'in') for n, w in ((TP, IMP), (BI, IMP), (MO, IMP), (CH, X), (KP, 'crossing with U1'))},
        'real_ends': {(UH, KL): [(UH, KL)], (KL, UH): [(KL, UH)]},
        'notes': [
            'Every 2 h from Ústí nad Labem hl. n. at L:48 and from Klášterec nad Ohří at S:37.',
            'Turns: 1 h 17 min at Klášterec, 1 h 40 min at Ústí.',
            f"Vehicles: RegioJet 650, one unit of two cars (2027 formation; {u.OBJ['650']}). Some real trains have two units.", u.LEAVE],
        'works': WORKS,
        'game': {'new': 'of its stations only Ústí nad Labem hl. n. – Ústí nad Labem západ and Most – Chomutov are built: type the built part.'},
    },
    {
        'id': 'u51-built', 'name': 'U51 (built part)', 'area': A_130, 'svc': 'none', 'every': 120, 'terminal': [UH, CH], 'temporary': 'built part', 'same_vehicles_as': 'U51',
        # Ústí západ timed: Most L:26 to Ústí L:48 is 142 min, more than the interval
        'legs': ['1464b', '1465b'], 'turns': [2, 10], 'wait_points': {('out', MO): IMP, ('in', MO): IMP, ('in', UZ): 'timing point'},
        'part_of': 'u51',
        'tracks': {(UH, UZ): '1A/9', (UZ, MO): '2', (MO, JZ): '2', (JZ, CM): '1', (CM, CH): '1', (CH, CM): '3', (CM, JZ): '2', (JZ, MO): '2', (MO, UZ): '1', (UZ, UH): '1'},
        'notes': [
            'The part your track has: Ústí nad Labem hl. n. – Most – Chomutov every 2 h, from Ústí at L:48 and from Chomutov at L:00. It runs through Teplice and Bílina until their stations are built.',
            'The two trains meet at Ústí nad Labem západ at L:50: without the stops at Bílina and Teplice the train from Most is there long before S:04 and waits for S:05.',
            'On the single track Ústí nad Labem západ – Most a late U51 also holds up U1.',
            'Turns: 3 min at Chomutov (the real stay), 1 h 40 min at Ústí, on the short track 1A/9.',
            f"Vehicles: RegioJet 650, one unit of two cars ({u.OBJ['650']}).", u.LEAVE],
        'game': {'line': 2079, 'waypoints_out': [7]},
    },
    {
        'id': 'u3', 'name': 'U3', 'area': A_134, 'svc': '4003', 'every': 120, 'terminal': [LT, DC],
        'legs': ['16939', '16940'], 'turns': [10, 10],
        'wait_points': {('in', UH): IMP, ('out', TP): IMP, ('in', TP): IMP, ('out', JO): X, ('in', JO): X},
        'real_ends': {(LT, DC): [(LT, DC)], (DC, LT): [(DC, LT)]},
        'notes': [
            'Every 2 h from Litvínov at L:41 and from Děčín hl. n. at L:07. The trains that end at Ústí nad Labem run between them (U3 Ústí).',
            'The real trains to Děčín run 4:41, 5:46 and 11:41 – 17:41.',
            'Turns: 14 min at Děčín (real), 1 h 26 min at Litvínov.',
            f"Vehicles: RegioJet 650, two units of two cars coupled (2027 formation on workdays; twice {u.OBJ['650']}).", u.LEAVE],
        'game': {'text': 'Nothing to type yet: your line Os134/1 [U3] Litvínov - Děčín hl.n. is empty, and Litvínov, Teplice and Děčín aren’t built.'},
    },
    {
        'id': 'u3u', 'name': 'U3 Ústí', 'area': A_134, 'svc': '4003', 'every': 120, 'terminal': [LT, UH],
        'legs': ['16943', '16944'], 'turns': [10, 10],
        'wait_points': {(d, n): w for d in ('out', 'in') for n, w in ((JO, X), (TP, IMP))},
        'real_ends': {(LT, UH): [(LT, UH)], (UH, LT): [(UH, LT)]},
        'notes': [
            'The U3 trains that end at Ústí nad Labem: every 2 h from Litvínov at S:41 and from Ústí nad Labem hl. n. at S:32. With U3 to Děčín, Litvínov – Ústí has a train every hour.',
            'Turns: 1 h 9 min at Ústí, 1 h 26 min at Litvínov.',
            f"Vehicles: RegioJet 650, one unit of two cars (2027 formation; {u.OBJ['650']}).", u.LEAVE],
        'game': {'text': 'Nothing to type yet: your line Os134/2 [U3] Litvínov - Ústí n/L hl.n. is empty, and none of its stations before Ústí nad Labem západ is built.'},
    },
    {
        'id': 'u3t', 'name': 'U3 Teplice', 'area': A_134, 'svc': '4003', 'every': 60, 'terminal': [LT, TP],
        'legs': ['16945', '16946'], 'turns': [10, 10], 'wait_points': {('out', LK): X, ('in', LK): X},
        'real_ends': {(LT, TP): [(LT, TP)], (TP, LT): [(TP, LT)]},
        'notes': [
            'Every hour from Litvínov at :25 and from Teplice v Čechách at :12. It passes Osek, Háj u Duchcova and Jeníkov-Oldřichov, where U3 stops.',
            'The trains cross at Louka u Litvínova.',
            'Turns: 29 min at Teplice, 55 min at Litvínov.',
            f"Vehicles: RegioJet 640, one unit of three cars (2027 formation; {u.OBJ['640']}).", u.AUTO],
        'game': {'text': 'Nothing to type yet: your line Os134/3 [U3] Litvínov - Teplice v/Č is empty, and none of its stations is built.'},
    },
    {
        'id': 'u5', 'name': 'U5', 'area': A_131, 'svc': '4005', 'every': 60, 'terminal': [UH, MO],
        'legs': ['16514', '16519'], 'turns': [1, 4], 'wait_points': {('out', UP): X, ('in', UP): X, ('in', BI): IMP},
        'real_ends': {(UH, MO): [(UH, BI), (UH, MO)], (MO, UH): [(BI, UH), (MO, UH)]},
        'notes': [
            'Every hour from Ústí nad Labem hl. n. at :30 and from Most at :28.',
            'The trains cross at Úpořiny. At S:57 U6 stands there too.',
            'In reality 6 trains a day each way run to Most, two of them in the afternoon; the others end at Bílina. Here all run to Most, with the same two trains.',
            'Turns: 1 min at Most and 5 min at Ústí (both real).',
            f"Vehicles: RegioJet 654, one unit of two cars (2027 formation; {u.OBJ['RJ 654']}).", u.AUTO],
        'game': {'text': 'Nothing to type yet: your line Os131/1 [U5] Bílina - Ústí n/L hl.n. is empty, and none of its stations between Ústí nad Labem západ and Most is built.'},
    },
    {
        'id': 'u6', 'name': 'U6', 'area': A_097, 'svc': '4006', 'every': 120, 'terminal': [RJ, TP],
        'legs': ['16112', '16115'], 'turns': [10, 10], 'wait_points': {},
        'real_ends': {(RJ, TP): [(RJ, TP)], (TP, RJ): [(TP, RJ)]},
        'notes': [
            'Every 2 h from Radejčín at S:32 and from Teplice v Čechách at S:35.',
            'The trains cross at Úpořiny (S:53 – L:00), with U5 both ways there.',
            'Turns: 1 h 16 min at Teplice, 1 h 10 min at Radejčín.',
            f"Vehicles: ČD 841.2, one car (2027 formation; {u.OBJ['841.2']}).", u.LEAVE],
        'works': 'Works: no trains Lovosice – Radejčín until 11 December 2027. Bus 097 runs there (Litoměřicko).',
        'game': {'text': 'Nothing to type yet: your line Os097/1 Teplice v/Č - Radejčín is empty, and none of its stations is built.'},
    },
]
u.link_parts(LINES)
LEFT_OUT = {
    'U1: early and late trains on a part of the line': '6844 6873 6800 6804 6867 6861 6883 6860 6880',
    'U51: early and late trains on a part of the line': '1450 1451 1452 1471',
}
NOT_MODELLED = [
    '<b>U1 early and late:</b> Ústí nad Labem 0:10 – Teplice, Teplice 3:34 – Ústí, Ústí 4:00 – Děčín, Most 4:07 – Kadaň předměstí, Ústí 4:21 – Most, Most 5:34 – Teplice, Teplice 5:50 – Most, Kadaň předměstí 23:04 – Most, Děčín 23:40 – Ústí.',
    '<b>U51 early and late:</b> Ústí nad Labem 1:13 – Kadaň, Kadaň 3:03 – Ústí, Most 4:34 – Klášterec nad Ohří, Klášterec 20:37 – Chomutov.',
    '<b>U6 Lovosice – Radejčín:</b> no trains until 11 December 2027. Bus 097 is on Litoměřicko.',
]
SHARED = {
    A_130: ['Ústí nad Labem – Teplice: from Ústí U1 at :58, U3 at :32 and U51 at L:48; into Ústí U1 at :57, U3 at :23 and U51 at S:08.',
            'Most – Chomutov also has R25 (Lounsko · Chomutovsko) every 2 h: from Most at L:10, from Chomutov at S:24.',
            'R15 Praha – Cheb runs here every 2 h too in reality. Its card (Trains: long distance) ends at Ústí nad Labem hl. n., as in your game; the whole line is on Karlovarsko.'],
    A_134: ['Litvínov – Teplice has U3 every hour at :41 (every second one to Děčín) and U3 Teplice at :25.'],
    A_131: ['Bílina – Most also has U1 every hour and U51 every 2 h.', 'Úpořiny also has U6 every 2 h.'],
    A_097: ['Úpořiny also has U5 every hour.'],
}
DELETE = {2082: 'Os131/2 Most - Štětí [U5] has no trains. U5 runs only Ústí nad Labem hl. n. – Most, and that is your line Os131/1: delete Os131/2.'}
INV = {'4001', '4003', '4005', '4006', '4051'}

if __name__ == '__main__':
    import importlib
    u.main(importlib.import_module('jr27_teplicko-mostecko'), 'teplicko-mostecko')

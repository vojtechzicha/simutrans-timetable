"""Train cards of Písecko (28 Dec 2026): S9 (Os and Sp, with the parts Tábor – Milevsko that can run today), S66, and the full line R26.
Shared part: jr27_jhc.py. Notes: jr27_notes/pisecko.md."""
import jr27_jhc as k
from jr27_jhc import AUTO, LEAVE, MORE

TA, MI, PI, PM, ST, BZ, BR, PV, CZ_, CM, BL = 'Tábor', 'Milevsko', 'Písek', 'Písek město', 'Strakonice', 'Božejovice', 'Březnice', 'Protivín', 'Čížová', 'Čimelice', 'Balkova Lhota'
CB, PH, BE, PB, MA, ZD = 'České Budějovice', 'Praha hl. n.', 'Beroun', 'Příbram', 'Praha-Malešice', 'Zdice'
A_S9, A_S66, A_R26 = 'Tábor – Milevsko – Písek – Strakonice', 'Březnice – Písek – Protivín', 'Praha – Příbram – Písek – České Budějovice'
IMP = 'important station'
RA, BN = 'Ražice', 'Branice'
XO = 'crossing with the other train of the line'


def make(by, wd):
    """S66: every train stops at Heřmaň on request; in reality every second one does."""
    by['7954+'] = k.with_stops(by['7954'], 'Heřmaň')
    by['7955+'] = k.with_stops(by['7955'], 'Heřmaň')


k.MAKE.append(make)

LINES = [
    {
        'id': 'js9', 'name': 'S9', 'area': A_S9, 'svc': '3109', 'inv_svcs': {'3109'}, 'every': 120, 'terminal': [TA, PI],
        'rep_out': '8430', 'rep_in': '8433',
        'wait_points': {('out', BZ): 'crossing with S9 Sp to Tábor', ('in', BZ): 'crossing with S9 Sp to Strakonice', ('out', BN): XO, ('in', BN): XO},
        'real_nums': [(TA, PI, '8420 8422 8424 8426 8428 8430 8432 8434'), (PI, TA, '8421 8423 8425 8427 8429 8431 8433 8435')],
        'notes': ['The Os with all stops every 2 h: from Tábor at S:11, from Písek at S:17. S9 Sp runs in the odd hours, so Tábor – Písek has a train every hour.',
                  'The part Tábor – Milevsko can run today, on the same minutes: see the built part.',
                  'Every real train between 12:11 and 18:17 runs in the game. The 18:11 from Tábor runs on to Protivín in reality; here it ends at Písek.',
                  'Single track: it crosses S9 Sp at Božejovice both ways, and its own other train at Branice.',
                  'Turns: 47 min at Písek, 33 min at Tábor. 2 trains.',
                  'To build: Milevsko – Branice – Červená nad Vltavou – Písek město – Písek, with two tracks at Branice and Záhoří.',
                  k.VEH['js9'], LEAVE],
        'works': 'Works in 2027: Milevsko – Vlastec is closed 4 – 17 October, with buses. The card has the annual timetable.',
    },
    {
        'id': 'js9-built', 'name': 'S9 (built part)', 'area': A_S9, 'svc': 'none', 'every': 120, 'terminal': [TA, MI],
        'game': {'new': 'No train of it runs in your save; the track and the eight stations are there. Your empty line Os201/1 [S9] Tábor - Písek can carry it: remove its five entries at Písek first.', 'type_it': True, 'after': 'Trains: one new.'},
        'legs': [{'cut': ('8430', TA, MI)}, {'cut': ('8433', MI, TA)}], 'cut_at': [MI], 'real_nums': [], 'temporary': 'built part', 'same_vehicles_as': 'S9',
        'tracks': {(TA, 'Nasavrky'): '1 at 2785,3018', (MI, 'Sepekov'): '2'},
        'wait_points': {('8430 Tábor – Milevsko', BZ): 'crossing with S9 Sp to Tábor', ('8433 Milevsko – Tábor', BZ): 'crossing with S9 Sp to Milevsko'},
        'notes': ['The part you have: Tábor – Milevsko, with all stops, on the minutes of the full line.',
                  'It crosses S9 Sp at Božejovice both ways, where you have two tracks.',
                  'Turns: 21 min at Milevsko, 33 min at Tábor. One train.',
                  'Tracks: the northernmost track at Tábor, which no line uses, is for both S9 trains in turn; at Milevsko this train takes 2 and the Sp takes 1, but both can also turn on track 3.',
                  k.VEH['js9'], LEAVE],
    },
    {
        'id': 'js9s', 'name': 'S9 Sp', 'area': A_S9, 'svc': '3109', 'inv_svcs': {'3109'}, 'every': 120, 'cat': 'Sp', 'terminal': [TA, ST],
        'rep_out': '2070', 'rep_in': '2073',
        'wait_points': {('out', BZ): 'crossing with S9 to Tábor', ('in', BZ): 'crossing with S9 to Písek'},
        'real_nums': [(TA, ST, '2060 2062 2064 2066 2068 2070 2072 2074'), (ST, TA, '2061 2063 2065 2067 2069 2071 2073 2075')],
        'notes': ['The Sp every 2 h: from Tábor at L:03, from Strakonice at L:17, as in reality.',
                  'The part Tábor – Milevsko can run today, on the same minutes: see the built part.',
                  'It stops only at Božejovice, Sepekov, Milevsko, Branice, Písek město, Písek jih, Písek, Putim, Ražice and Čejetice.',
                  'Single track: it crosses S9 at Božejovice both ways. The two Sp cross at Záhoří without a stop, where one waits a minute.',
                  'Turns: 46 min at Strakonice, 17 min at Tábor. 2 trains.',
                  'To build with S9, and Písek – Putim – Ražice – Strakonice.',
                  k.VEH['js9s'], LEAVE],
        'works': 'Works in 2027: Milevsko – Vlastec is closed 4 – 17 October and Nemanice – Strakonice 10 March – 4 April, with buses. The card has the annual timetable.',
    },
    {
        'id': 'js9s-built', 'name': 'S9 Sp (built part)', 'area': A_S9, 'svc': 'none', 'every': 120, 'cat': 'Sp', 'terminal': [TA, MI],
        'legs': [{'cut': ('2070', TA, MI)}, {'cut': ('2073', MI, TA)}], 'cut_at': [MI], 'real_nums': [], 'temporary': 'built part', 'same_vehicles_as': 'S9 Sp',
        'tracks': {(TA, BZ): '1 at 2785,3018'},
        'wait_points': {('2070 Tábor – Milevsko', BZ): 'crossing with S9 to Tábor', ('2073 Milevsko – Tábor', BZ): 'crossing with S9 to Milevsko'},
        'notes': ['The part you have: Tábor – Milevsko, on the minutes of the full line. It stops at Božejovice and Sepekov only.',
                  'It crosses S9 at Božejovice both ways.',
                  'Turns: 50 min at Milevsko, 17 min at Tábor. One train.',
                  k.VEH['js9s'], LEAVE],
        'game': {'line': 1651, 'waypoints_out': [2, 10], 'trains': 'trains 0 → 1'},
    },
    {
        'id': 'js66', 'name': 'S66', 'area': A_S66, 'svc': '3166', 'inv_svcs': {'3166'}, 'every': 120, 'terminal': [BR, PV],
        'own': {(CM, 'towards ' + BR): 20},
        'later': 1144, 'later_when': 'goes on beyond Čimelice',
        'rep_out': '7954+', 'rep_in': '7955+',
        'wait_points': {},
        'real_nums': [(BR, PV, '7946 7948 7950 7952 7954 7956 7958 7960'), (PV, BR, '7947 7949 7951 7953 7955 7957 7959 7961')],
        'notes': ['Březnice – Písek – Protivín every 2 h: from Březnice at S:16, from Protivín at S:35, as in reality all day.',
                  'This is the full line of your Os200/3 (Trains: PID). At Březnice every time stays.',
                  'It stops at Heřmaň on request; in reality every second train does.',
                  'Single track: the two trains cross at Čížová, and it crosses R26 at Mirovice.',
                  'Turns: 1 h 11 min at Protivín, 36 min at Březnice. 2 trains.',
                  'To build: Čimelice – Písek – Putim – Protivín, with two tracks at Čížová and Putim, and three at Protivín: R31 and S1 cross there while this train stands.',
                  k.VEH['js66'], MORE],
        'works': 'Works in 2027: Mirovice – Čimelice is closed 24 August – 20 November, with buses, and Březnice – Písek on single days in April and October. The card has the annual timetable.',
    },
    {
        'id': 'jr26', 'name': 'R26 České Budějovice', 'area': A_R26, 'svc': ['26', None], 'inv_svcs': {'26'}, 'every': 120, 'cat': 'R', 'terminal': [CB],
        'types': {(PH, MA): 'all_off', (MA, PH): 'all_off'},
        'later': 224, 'later_when': 'goes on beyond Čimelice', 'later_more': ['trains to 4, if you took one away'],
        'legs': [{'raw': ('1172', MA, PH), 'route': [MA, PH], 'name': ''}, '1172', '1171', {'raw': ('1171', PH, MA), 'route': [PH, MA], 'name': ''}], 'turns': [9, 10, 7, 10],
        'wait_points': {('1172', BE): IMP, ('1172', PI): XO, ('1171', PI): XO, ('1171', CM): IMP, ('1171', PB): IMP, ('1171', BE): IMP},
        'real_nums': [(PH, CB, '1164 1166 1170 1172 1174 1160 1162 1168'), (CB, PH, '1161 1163 1167 1169 1171 1173 1175')],
        'notes': ['Every 2 h from Praha hl. n. at L:22 and from České Budějovice at L:12. S6 (Českobudějovicko) runs Písek – České Budějovice in the hours between.',
                  'This is the full line of your R26 (Trains: long distance). Every time as far as Čimelice stays.',
                  'Real from Praha 13:22, 15:22 and 17:22, from České Budějovice 13:12, 15:12, 17:12 and 19:12. The 17:22 from Praha and the 19:12 from České Budějovice end at Písek in reality, and there is no 19:22 from Praha.',
                  'The two trains cross at Písek and at Příbram. They cross S60 at Lochovice and S66 at Mirovice.',
                  'Turns: 26 min at České Budějovice, 14 min at Praha-Malešice. A round takes 8 h: 4 trains. Trains: long distance needs only three of your four today; the full line needs all four.',
                  'To build with S66, and Protivín – České Budějovice.',
                  k.VEH['jr26'], MORE],
        'works': 'Works in 2027: Čimelice – Mirovice is closed 24 August – 20 November, Příbram – Březnice in stages 24 August – 11 December, Nemanice – Strakonice 10 March – 4 April and Březnice – Písek on single days in April and October, with buses. The card has the annual timetable.',
    },
]
LEFT_OUT = {
    'S9: early and late trains, and those to and from Protivín': '8451 8438 8480 7974 8481 8417 8479 8418 8452',
    'S66: Protivín 23:41 – Písek': '7977',
}
NOT_MODELLED = [
    '<b>S9:</b> Milevsko 4:21 – Tábor, Tábor 22:44 – Milevsko, Písek město 4:37 – Strakonice, Strakonice 6:18 and 22:40 – Písek město, Strakonice 21:20 – Tábor, Tábor 20:11 – Strakonice, Písek 22:39 – Protivín and Písek město 23:15 – Protivín.',
    '<b>S66:</b> Březnice 3:52 and 4:31 – Písek, Písek 4:45 and 6:15 – Březnice, and Protivín 23:41 – Písek.',
    '<b>S9 beyond Písek:</b> the 18:11 from Tábor runs on to Protivín (19:54), one train a day; S6, S66 and S9 Sp serve the stations after Písek.',
    '<b>Březnice – Rožmitál pod Třemšínem:</b> trains only at weekends and on holidays.',
    '<b>On other pages:</b> S6 Písek – České Budějovice on Českobudějovicko; S1 and R31 at Protivín on Českobudějovicko and Strakonicko; S60 at Březnice on Strakonicko.',
]
SHARED = {
    A_S9: ['Tábor – Milevsko – Písek every hour: from Tábor at S:11 with all stops and at L:03 as Sp, from Písek at S:17 and L:40.', 'Písek needs four tracks for S9, S6, S66 and R26. The station you have there has more, but no track to the rest of the network.'],
    A_S66: ['Březnice – Čimelice – Písek has S66 and R26, each every 2 h.'],
    A_R26: ['R26 shares Praha – Beroun with R16 and Beroun – Březnice with S60, Protivín – České Budějovice with S1, S6 and R31.'],
}
DELETE = {1651: 'Sp201 [S9] Tábor - Strakonice is empty: it is for S9 Sp, today as far as Milevsko.', 1650: 'Os201/1 [S9] Tábor - Písek is empty: it is for S9, today as far as Milevsko.'}
TO_CHECK = [
    '<b>S66 and R26:</b> the bridge at Čimelice is replaced 24 August – 20 November 2027, with buses instead of trains Čimelice – Mirovice. No timetable for that time is published; the cards show the annual one.',
]
WORKS = ('<b>Works in 2027.</b> Čimelice – Mirovice (S66, R26) 24 August – 20 November; Příbram – Březnice (R26) in stages 24 August – 11 December; Březnice – Písek (S66, R26) on single days in April and October; Milevsko – Vlastec (S9) 4 – 17 October; Nemanice – Strakonice (R26, S9 Sp) 10 March – 4 April. Buses run instead; the cards show the annual timetable.')
INV = {'3109', '3166', '26'}
GONE = {}

if __name__ == '__main__':
    import jr27_pisecko as me
    k.main(me, 'pisecko')

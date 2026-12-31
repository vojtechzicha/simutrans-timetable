"""Train cards of Liberecko · Frýdlantsko (28 Dec 2026): L7, L6, L62 (rides with L6 Liberec – Raspenava), L61. R14 Pardubice – Liberec stands on Trutnovsko, R14 Ústí – Liberec
and L2 on Českolipsko, L1 on Jablonecko, L3 on Semilsko. Shared part: jr27_liberecky.py. Notes: jr27_notes/liberecko.md."""
import jr27_liberecky as k
from jr27_liberecky import AUTO, V8413, V642

LB, HR, ZI, SF, CK, VD = 'Liberec', 'Hrádek nad Nisou', 'Zittau', 'Seifhennersdorf', 'Chrastava', 'Varnsdorf'
FR, RA, MS, CE, NM, BP = 'Frýdlant v Čechách', 'Raspenava', 'Mníšek u Liberce', 'Černousy', 'Nové Město pod Smrkem', 'Bílý Potok pod Smrkem'
A_089, A_037 = 'Liberec – Hrádek nad Nisou – Zittau – Varnsdorf', 'Liberec – Frýdlant – Černousy / Bílý Potok / Nové Město pod Smrkem'
RIDE, BACK = f'6318 {LB} – {RA}', f'6345 {RA} – {LB}'
X7S, X7L = 'crossing with L7 to Liberec', 'crossing with L7 from Liberec'
X61I, X61O = 'crossing with L61 to Liberec', 'crossing with L61 to Nové Město pod Smrkem'

def make(by, wd):
    """Bílý Kostel nad Nisou: from Hrádek nad Nisou the 12:30 stops there and at Chotyně, the 13:31 and 14:31 only there, the 15:31, 16:31 and 17:31 only at Chotyně. One line cannot take turns, so it stops at both."""
    by['20961+'] = k.with_stops(by['20961'], 'Bílý Kostel nad Nisou')


k.MAKE.append(make)

LINES = [
    {
        # a choice: no source shows which train a unit takes next at Liberec. 1 min (in :28, out :29) is no turn; Správa železnic's list of the turns under 7 min has Seifhennersdorf (2) and Hrádek nad Nisou (4) of L7 and none at Liberec
        'id': 'l7', 'name': 'L7', 'area': A_089, 'svc': '5007', 'every': 60, 'cat': 'Os', 'terminal': [LB, SF, HR], 'circuit': True,
        'legs': ['20918', '20925', '20958', '20961+'], 'turns': [2, 10, 4, 10],
        'real_nums': [(LB, SF, '20900 20902 20904 20906 20908 20910 20912 20914 20916 20918 20920 20922 20924 20928 20930 20932'),
                      (SF, LB, '20903 20905 20907 20909 20911 20913 20915 20917 20919 20921 20923 20925 20927 20933 20935 20963'),
                      (LB, HR, '20940 20942 20944 20946 20948 20950 20952 20954 20956 20958'),
                      (HR, LB, '20941 20943 20945 20947 20949 20951 20953 20955 20957 20959 20961')],
        'wait_points': {('20918', CK): X7S, ('20925', CK): X7L, ('20958', CK): X7S, ('20961+', CK): X7L, ('20918', ZI): X7S, ('20925', ZI): X7L},
        'notes': ['Every hour from Liberec at :29 to Zittau, Varnsdorf and Seifhennersdorf (from there at :30), and every hour at :03 to Hrádek nad Nisou (from there at :31). So Liberec – Hrádek nad Nisou has a train every half hour.',
                  'One round of both: Liberec :29 – Seifhennersdorf :28, out :30 – Liberec :28, out :03 – Hrádek nad Nisou :27, out :31 – Liberec :54, out :29. It takes 4 h, so 4 trains.',
                  'The line crosses into Germany at Zittau, comes back at Varnsdorf and ends at Seifhennersdorf, the first station beyond the border again.',
                  'The 18:29 from Liberec is RE2 to Zittau and Dresden in reality, and the 18:59 from Zittau comes from there; L7 runs in their place. The 17:29 ends at Varnsdorf-pivovar Kocour, the 19:29 at Varnsdorf.',
                  'In the afternoon only the 12:29, 14:29 and 18:29 from Liberec stop at Machnín; here every one does. From Hrádek nad Nisou the real 13:31 and 14:31 pass Chotyně, the 15:31, 16:31 and 17:31 pass Bílý Kostel nad Nisou; here every one stops at both. Between 12:00 and 20:00 there is no real train from Hrádek nad Nisou at 18:31 and 19:31 and none from Liberec at 19:03. The 19:30 from Seifhennersdorf starts only at Zittau (19:59) in reality.',
                  'To build: the whole line, with two tracks at Chrastava and Zittau, where the trains cross. First start: at Liberec, one train at each :29 towards Seifhennersdorf.',
                  V642, AUTO],
        'game': {'new': 'only a piece of the station Liberec (ten tracks) stands there, without track to it.'},
    },
    {
        # vagonweb 2026: two 840 between Liberec and Raspenava, one goes on to Bílý Potok and comes back into the next train. 2027: Správa železnic's commentary on the timetable lists the turn L6 / L62 at Raspenava (3.5 min)
        'id': 'l6', 'name': 'L6', 'area': A_037, 'svc': '5006', 'every': 60, 'cat': 'Os', 'terminal': [LB, CE], 'couple_with': 'L6',
        'rep_out': '6318', 'rep_in': '6345',
        'wait_points': {('out', RA): 'L62 parts here', ('in', RA): 'L62 joins here', ('out', MS): X61I, ('in', MS): X61O},
        'notes': ['Every hour from Liberec at :34 and from Černousy at :33.',
                  'The real train is two cars between Liberec and Raspenava: one runs to Černousy (this line), the other to Bílý Potok pod Smrkem (L62). This line leads, L62 rides behind it. “Couple with” is on L62 only; here there is nothing to set.',
                  'With L61 in the other half hours Liberec – Frýdlant v Čechách has a train every half hour.',
                  'Between 12:00 and 20:00 the 18:34 ends at Frýdlant v Čechách in reality, and there is no real train from Černousy at 18:33. The 12:26 and 13:26 from Černousy leave at :33 here.',
                  'Turns: 12 min at Černousy, 11 min at Liberec.',
                  'To build: Liberec – Raspenava – Frýdlant v Čechách – Černousy, with two tracks at Mníšek u Liberce (crossing with L61) and Frýdlant v Čechách, and three at Raspenava, where two L6 cross while the L62 cars part and join.',
                  V8413, AUTO],
        'game': {'new': 'none of its track is built.'},
    },
    {
        'id': 'l62', 'name': 'L62', 'area': A_037, 'svc': '5062', 'every': 60, 'cat': 'Os', 'terminal': [LB, BP], 'couple_with': 'L6',
        'legs': [{'cut': ('6318', LB, RA)}, '16325', '16324', {'cut': ('6345', RA, LB)}], 'turns': [1, 10, 5, 10],
        'mid': {RA: 'parts from L6 (towards Bílý Potok pod Smrkem) or joins it (towards Liberec)'},
        'couple': {(BACK, RA): ('L6', 10), (RIDE, LB): ('L6', 10)}, 'couples': {(RA, 59): ('L6', 10), (LB, 34): ('L6', 10)},
        'stay': {(RA, f'towards {BP}'): 'parts from L6 and turns round here, arrives :56, 4 min', (RA, f'towards {LB}'): 'turns round here and joins L6, arrives :53, 6 min, couple with L6, wait up to 10 min'},
        'shared_trains': '6312 6314 6316 6318 6320 6322 6319 6341 6321 6343 6345 6347',  # the L6 trains of the afternoon that carry the car
        'real_nums': [(LB, RA, '6312 6314 6316 6318 6320 6322'), (RA, LB, '6319 6341 6321 6343 6345 6347'), (RA, BP, '16301 16303 16305 16307 16309 16311 16313 16315 16317 16319 16321 16323 16325 16327 16329 16331'),
                      (BP, RA, '16300 16302 16304 16306 16308 16310 16312 16314 16316 16318 16320 16322 16324 16326 16328 16330')],
        'wait_points': {(RIDE, MS): X61I, (BACK, MS): X61O},
        'notes': ['The Bílý Potok car of the Liberec – Černousy train, every hour. It rides behind L6 from Liberec at :34 to Raspenava, stays there when L6 leaves (:59) and goes on at :00. From Bílý Potok pod Smrkem at :40 it is in Raspenava at :53, waits for L6 from Černousy (:54) and leaves with it at :59.',
                  '“Couple with L6” goes on two entries, each with wait up to 10 min: Raspenava towards Liberec, where they join, and Liberec, in case they missed each other. They part at Raspenava by themselves, because the next stops differ. Both lines need the same stops Liberec – Raspenava.',
                  'The car turns round at Raspenava: the lines from Liberec and from Bílý Potok pod Smrkem come in on the same side.',
                  'Turns: 27 min at Bílý Potok pod Smrkem, 11 min at Liberec: 2 trains.',
                  'To build with L6: Raspenava – Bílý Potok pod Smrkem, one track all the way.',
                  V8413, AUTO],
        'game': {'new': 'none of its track is built.'},
    },
    {
        'id': 'l61', 'name': 'L61', 'area': A_037, 'svc': '5061', 'every': 60, 'cat': 'Os', 'terminal': [LB, NM], 'min_turn': 3,
        'rep_out': '6376', 'rep_in': '6377',
        'wait_points': {('out', MS): 'crossing with L6 to Liberec', ('in', MS): 'crossing with L6 to Černousy', ('out', FR): 'crossing with L61 to Liberec', ('in', FR): 'crossing with L61 to Nové Město pod Smrkem'},
        'notes': ['Every hour from Liberec at :00 and from Nové Město pod Smrkem at :02. Between Liberec and Frýdlant v Čechách it stops only at Mníšek u Liberce and Raspenava; L6 stops everywhere.',
                  'Between 12:00 and 20:00 there is no real train from Liberec at 12:00 and 19:00 and none from Nové Město pod Smrkem at 12:02; the 18:02 and the 19:22 (here 19:02) end at Frýdlant v Čechách.',
                  'Turns: 8 min at Nové Město pod Smrkem, 3 min at Liberec: 2 trains.',
                  'To build with L6: Frýdlant v Čechách – Nové Město pod Smrkem, one track at Nové Město. Two L61 cross at Frýdlant v Čechách.',
                  V8413, AUTO],
        'game': {'new': 'none of its track is built.'},
    },
]
LEFT_OUT = {
    'RE2 Liberec – Zittau (– Dresden)': '20844 20845 20853 20854 20855',
    'L7: early and late trains on a part of the line': '20901 20926 20929 20931 20937 20938 20960 20962',
    'L6 and L61: early and late trains, and those that end at Frýdlant v Čechách': '6301 6330 6334 16350 16351 16352 6350 6361 6362 6383 6385 6386 6389',
}
NOT_MODELLED = [
    '<b>RE2 Liberec – Zittau – Dresden:</b> Liberec 10:29 and 18:29, Zittau 10:59, 18:59 and 20:59. L7 runs in its minutes every hour.',
    '<b>L7, early and late:</b> Varnsdorf-pivovar Kocour 4:14 – Liberec and 18:29 – Großschönau, Varnsdorf 5:00 and back 23:30 from Seifhennersdorf, Zittau 19:07 – Seifhennersdorf, Seifhennersdorf 20:14 – Liberec, Liberec 21:40 – Zittau, and Liberec 23:35 – Hrádek nad Nisou (Monday to Thursday).',
    '<b>L6 and L61, early and late:</b> Frýdlant v Čechách 4:06 and 5:06 – Černousy, 4:07 – Liberec, 4:29 – Nové Město pod Smrkem; Liberec 21:39 and 23:35 – Frýdlant v Čechách; Černousy 23:21 – Frýdlant v Čechách. '
    'Trains that turn at Frýdlant v Čechách: Liberec 8:00 and 18:34, Frýdlant 8:48 and 18:48 back, Nové Město pod Smrkem 18:02 and 19:22.',
    '<b>Weekends only:</b> T9 Liberec – Varnsdorf – Mikulášovice.',
    '<b>On other pages:</b> L1 Liberec – Jablonec nad Nisou – Harrachov on Jablonecko; L2 and R14 Liberec – Česká Lípa on Českolipsko; L3 Liberec – Turnov on Semilsko; R14 Liberec – Pardubice on Trutnovsko; S35 at Příšovice on Mladoboleslavsko.',
]
SHARED = {
    A_089: ['Liberec – Hrádek nad Nisou every half hour: :29 to Seifhennersdorf, :03 to Hrádek nad Nisou.'],
    A_037: ['Liberec – Raspenava – Frýdlant v Čechách every half hour: L61 at :00, L6 at :34. Back into Liberec at :23 (L6) and :57 (L61).',
            'At Liberec up to seven trains stand at once when all its lines run (L1, L1 Dolní Polubný, L2, L3, L6, L7, L61 and both R14); your station has ten tracks.'],
}
INV = {'5007', '5006', '5061', '5062'}
GONE = {}
DELETE = {}
TO_CHECK = [
    '<b>L6 and L62, a car that parts at Raspenava:</b> with the through car as in reality L62 needs 2 trains. As a line of its own, only Raspenava :00 – Bílý Potok pod Smrkem and back at :40, it needs one train and no coupling, and everybody changes at Raspenava. Every 60, offset 0 and 40, both Terminal.',
    '<b>L61, 2 or 3 trains:</b> it turns in 3 min at Liberec (in :57, out :00). That is a choice; which train a real unit takes next is not known. If trains run late there, a third one stands 1 h 03 min instead.',
    '<b>L7, 4 trains:</b> it comes in at :28 and leaves at :29, too short to turn, so each train runs to Hrádek nad Nisou in between (35 min at Liberec both times). Also a choice. As two lines it takes as many: 3 trains to Seifhennersdorf with 1 h 01 min at Liberec, and one to Hrádek nad Nisou.',
]
WORKS = ''

if __name__ == '__main__':
    import jr27_liberecko as me
    k.main(me, 'liberecko')

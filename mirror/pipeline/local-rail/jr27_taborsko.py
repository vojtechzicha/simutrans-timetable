"""Train cards of Táborsko (28 Dec 2026): S2 (with the part Tábor – Veselí nad Lužnicí that can run today), S23, S10.
Shared part: jr27_jhc.py. Notes: jr27_notes/taborsko.md."""
import jr27_jhc as k
from jr27_jhc import AUTO, LEAVE, MORE

TA, VE, CB, CH, JH, BC, MS, KR, DO, CY = 'Tábor', 'Veselí nad Lužnicí', 'České Budějovice', 'Chotoviny', 'Jindřichův Hradec', 'Bechyně', 'Malšice', 'Kardašova Řečice', 'Doňov', 'Chotýčany'
A_S2, A_S23, A_S10 = 'Tábor – Veselí nad Lužnicí – České Budějovice', 'Chotoviny – Tábor – Veselí nad Lužnicí – Jindřichův Hradec', 'Tábor – Bechyně'

LINES = [
    {
        'id': 'js2', 'name': 'S2', 'area': A_S2, 'svc': '3102', 'inv_svcs': {'3102'}, 'every': 120, 'terminal': [TA, CB],
        'rep_out': '8215', 'rep_in': '8214',
        'wait_points': {('out', VE): 'important station', ('in', CY): 'crossing with Ex7', ('in', VE): 'important station'},
        'real_nums': [(TA, CB, '8201 8203 8205 8207 8209 8211 8213 8215 8217 8219 8221'), (CB, TA, '8202 8206 8208 8210 8212 8214 8216 8218 8220')],
        'notes': ['Every 2 h from Tábor at L:25 and from České Budějovice at L:22, with all stops. S23 runs Tábor – Veselí nad Lužnicí in the hours between.',
                  'The part Tábor – Veselí nad Lužnicí can run today, on the same minutes: see the built part.',
                  'Real from Tábor 13:25, 15:25, 17:25 and 19:25, from České Budějovice 13:28, 15:22, 17:28 and 19:28. The trains of the :28 stand at Chotýčany only 2 min; here every train leaves at :22.',
                  'It waits 8 min at Chotýčany for Ex7 from Praha: from Ševětín to Chotýčany and from Dobřejovice to Nemanice there is one track.',
                  'Turns: 51 min at České Budějovice, 54 min at Tábor. 2 trains.',
                  'To build with Ex7 and R17: Veselí nad Lužnicí – České Budějovice.',
                  k.VEH['js2'], LEAVE],
        'works': 'Works in 2027: Nemanice – Veselí nad Lužnicí is closed 3 – 20 April, with buses. The card has the annual timetable.',
    },
    {
        'id': 'js2-built', 'name': 'S2 (built part)', 'area': A_S2, 'svc': 'none', 'every': 120, 'terminal': [TA, VE],
        'legs': [{'cut': ('8215', TA, VE)}, {'cut': ('8214', VE, TA)}], 'cut_at': [VE], 'real_nums': [], 'temporary': 'built part', 'same_vehicles_as': 'S2',
        'wait_points': {},
        'notes': ['The part you have: Tábor – Veselí nad Lužnicí, with all stops, on the minutes of the full line. With S23 there is a train every hour.',
                  'Turns: 16 min at Veselí nad Lužnicí, 54 min at Tábor. One train.',
                  'It stands on the southernmost track at Tábor (2) and on track 4 at Veselí, where R17 has left 12 min before.',
                  k.VEH['js2'], LEAVE],
        'game': {'line': 1654, 'waypoints_out': [1], 'trains': 'trains 0 → 1'},
    },
    {
        'id': 'js23', 'name': 'S23', 'area': A_S23, 'svc': ['3123', '3102'], 'inv_svcs': {'3123', '3102'}, 'every': 120, 'terminal': [CH, JH],
        'rep_out': '8314', 'rep_in': '8315',
        'wait_points': {('out', TA): 'important station', ('out', VE): 'the train reverses here, crossing with the other train of the line', ('out', DO): 'crossing with R11 to České Budějovice', ('in', KR): 'crossing with R11 to Brno', ('in', VE): 'the train reverses here, crossing with the other train of the line', ('in', TA): 'Ex7 to Praha passes'},
        'real_nums': [(CH, JH, '8231 8314 8233 8235 8237'), (JH, CH, '8309 8230 8232 8315 8234 8236 8240')],
        'notes': ['Chotoviny – Tábor – Veselí nad Lužnicí – Jindřichův Hradec every 2 h: from Chotoviny at S:17, from Jindřichův Hradec at S:26. This line can run today: the track and the wire are there the whole way.',
                  'Until S3 runs to Jindřichův Hradec, it is the only train at Řípec, Doňov, Kardašova Řečice, Mnich, Děbolín and Jindřichův Hradec.',
                  'Real: Chotoviny 14:17 – Jindřichův Hradec and Jindřichův Hradec 14:26 – Chotoviny. The other real trains on these minutes run only Chotoviny – Tábor – Veselí nad Lužnicí, as S2: from Chotoviny 16:10 and 18:10, from Veselí 13:06, 17:06 and 19:06.',
                  'The train reverses at Veselí nad Lužnicí, where the two trains stand side by side: 15 min on the way out, 6 min on the way back. At Tábor it lets Ex7 to Praha pass.',
                  'The times at Doňov and Kardašova Řečice are for R11, which it will cross there; until then they do no harm.',
                  'Turns: 43 min at Jindřichův Hradec, 30 min at Chotoviny on the side track, so that R17, Ex7, R49 and 220 can pass. 2 trains.',
                  k.VEH['js23'], LEAVE],
        'works': 'Works in 2027: Veselí nad Lužnicí – Jindřichův Hradec is closed 30 June – 16 November, with buses. The card has the annual timetable.',
        'tracks': {(VE, 'Řípec-Dráchov'): '1', (TA, CH): '2 at 2785,3023'},
        'game': {'line': 2221, 'trains': 'trains 0 → 2'},
    },
    {
        'id': 'js10', 'name': 'S10', 'area': A_S10, 'svc': '3110', 'inv_svcs': {'3110'}, 'every': 60, 'terminal': [TA, BC], 'min_turn': 5,
        'rep_out': '28422', 'rep_in': '28425',
        'wait_points': {('out', MS): 'crossing with the train to Tábor'},
        'real_nums': [(TA, BC, '28400 28402 28404 28410 28414 28418 28420 28422 28424 28426 28428 28430 28432 28434'), (BC, TA, '28401 28403 28407 28459 28463 28467 28421 28423 28425 28427 28429 28431 28433 28435')],
        'notes': ['Every hour from Tábor at :08 and from Bechyně at :03, as in the real afternoon.',
                  'Bežerovice and Bechyně zastávka on request; in reality only every second train stops there, and Všechlapy is left out by every second train to Tábor.',
                  'Single track: the trains cross at Malšice.',
                  'Turns: 9 min at Bechyně, 22 min at Tábor. 2 trains.',
                  'To build: Tábor – Malšice – Bechyně, with two tracks at Malšice. The short platform track 1 at Tábor stands already. Your empty line Os202/1 can carry it. The line has its own wire (1.5 kV): it needs vehicles of its own and no track to the other lines.',
                  k.VEH['js10'], AUTO],
        'works': 'Works in 2027: the line is closed 6 – 25 October, with buses. The card has the annual timetable.',
    },
]
LEFT_OUT = {}
NOT_MODELLED = [
    '<b>S2 and S23:</b> in reality the trains before 8:30 and after 21:00 run at other minutes, and between 8:30 and 13:00 the short S2 trains are missing.',
    '<b>S10:</b> Tábor 12:07 and Bechyně 13:03 run only on Fridays; in the game every day.',
    '<b>On other pages:</b> Ex7 and R17 on Trains: long distance and, as full lines, on Českobudějovicko; R49 and 220 Os (S90) towards Praha on Trains: PID; S9 on Písecko; 224 (S13) Tábor – Pelhřimov – Jihlava on Pelhřimovsko; S3 to Jindřichův Hradec on Českokrumlovsko; S5 on Jindřichohradecko; R11 on Strakonicko.',
]
SHARED = {
    A_S2: ['Tábor – Veselí nad Lužnicí every hour with all stops: S2 at L:25 and S23 at S:27 from Tábor, S2 at S:06 and S23 at L:07 from Veselí. Ex7 and R17 run between them.'],
    A_S23: ['At Veselí nad Lužnicí S23 needs two tracks from L:01 to L:06; your 5s and 1 are free.', 'At Tábor S2, S23 and both S9 trains take the two tracks at the edges, so that 3, 4 and 5 stay as they are.'],
    A_S10: ['S10 meets the other lines only at Tábor.'],
}
DELETE = {1654: 'Os220/2 [S2] České Budějovice - Tábor is empty: it is for S2, today as far as Veselí nad Lužnicí.', 2221: 'Os225/2 [S23] Chotoviny - Jindřichův Hradec is empty: it is for S23, which can run today.',
          1652: 'Os202/1 Tábor - Bechyně is empty: use it for S10.', 1653: 'Os202/2 Tábor - Bechyně is empty: delete it.',
          1655: 'Os224/1 [S13] Tábor - Jihlava is empty: it is for 224 on Pelhřimovsko.', 1656: 'Os224/2 [S13] Tábor - Pelhřimov is empty: delete it (Pelhřimovsko says so too).'}
TO_CHECK = [
    '<b>S23:</b> in reality one train each way in the afternoon runs the whole way, here one every 2 h, so that Jindřichův Hradec has trains today. When S3 runs to České Budějovice, there are eight local trains each way in 8 h Veselí nad Lužnicí – Jindřichův Hradec, five in reality. '
    'The other way then: S3 and S23 as one line, with 5 trains instead of 6 (Českokrumlovsko, Trains to check).',
]
WORKS = ('<b>Works in 2027.</b> Nemanice – Veselí nad Lužnicí (S2) 3 – 20 April; Veselí nad Lužnicí – Jindřichův Hradec (S23) 30 June – 16 November; Tábor – Bechyně (S10) 6 – 25 October. Buses run instead; the cards show the annual timetable.')
INV = {'3102', '3123', '3110'}
GONE = {}

if __name__ == '__main__':
    import jr27_taborsko as me
    k.main(me, 'taborsko')

"""Train cards of Sokolovsko (28 Dec 2026): Os Sokolov – Kraslice – Klingenthal, 144 Loket, 144 Nová Role.
Shared part: jr27_kvk.py. Notes: jr27_notes/sokolovsko.md."""
import jr27_kvk as k
from jr27_kvk import AUTO, LEAVE

SO, KR, KG, RO, OL = 'Sokolov', 'Kraslice', 'Klingenthal', 'Rotava', 'Oloví'
LO, NS, NR, CO = 'Loket', 'Nové Sedlo u Lokte', 'Nová Role', 'Chodov'
A_KR, A_LO = 'Sokolov – Kraslice – Klingenthal', 'Loket – Nové Sedlo u Lokte – Chodov – Nová Role'


def make(by, wd):
    """the trains to Zwotental turn at Klingenthal, the first station beyond the border"""
    by['20816k'] = k.part(by['20816'], SO, KG, 0, '20816')
    by['20815k'] = k.part(by['20815'], KG, SO, 0, '20815')


k.MAKE.append(make)

LINES = [
    {
        'id': 'os-kraslice', 'name': '145 Kraslice – Klingenthal', 'area': A_KR, 'svc': None, 'inv_svcs': {'-'}, 'every': 60, 'terminal': [SO, KG], 'min_turn': 5,
        'legs': ['20816k', '20815k'],
        'wait_points': {('20816', RO): 'crossing with the train to Sokolov', ('20815', RO): 'crossing with the train to Kraslice', ('20816', KR): 'important station', ('20815', KR): 'important station'},
        'real_nums': [(SO, KG, '17000 17004 17008 20808 17012 20812 20816 20818 17014 20820 17016 17020 17024 17026 20826 17028 17030'), (KR, KG, '20800 20802 20804 20806 20810 20814 20822 20824 20828'),
                      (KG, SO, '17001 17003 17005 17007 17011 17013 17015 20807 20809 20813 20815 17019 17021 20821 17025 20825 17027'), (KG, KR, '20801 20803 20805 20811 20817 20819 20823 20827 20829')],
        'works': 'Works in 2027: Oloví – Kraslice is closed 1 – 30 July, with buses. The card has the regular timetable.',
        'notes': ['Every hour from Sokolov at :32 and from Klingenthal at :43, through Kraslice (:09 out, :50 back).',
                  'The real trains across the border run on to Falkenstein, on some days to Zwickau; in the game they turn at Klingenthal, the first station beyond the border.',
                  'Real: from Sokolov every hour at :32 and from Kraslice every hour at :50, in the school holidays exactly as here. On school days the 15:32 and the 16:32 leave at 15:47 and 16:44. About two of three trains cross the border: seven each way between 12:00 and 20:00, eight here.',
                  'Two more trains take the school and shift traffic home: 13:44 and 14:49 from Sokolov, 12 and 17 min after the 13:32 and the 14:32. They have no train here. Ten real trains run to Kraslice in the afternoon and eight come back.',
                  'Turns: 28 min at Klingenthal, 5 min at Sokolov. 2 trains.',
                  'To build: Sokolov – Oloví – Rotava – Kraslice – Klingenthal. Single track: the trains cross at Rotava every hour.',
                  f"Vehicles: one Die Länderbahn 650 Regio-Shuttle in Vogtlandbahn paint per train, one car ({k.OBJ['DLB 650']}).", AUTO],
    },
    {
        # the real minutes: L:47 / S:41 from Nové Sedlo, L:10 / S:04 from Loket, after and before the trains of U2 and P1Z; one train, each entry with both departures
        'id': 'os-loket', 'name': '144 Loket', 'area': A_LO, 'svc': None, 'inv_svcs': {'-'}, 'every': 120, 'terminal': [NS, LO], 'typed_legs': 2, 'min_turn': 5,
        'legs': ['27150', '27155', '27152', '27157'],
        'slots': {(NS, f'towards {LO}'): ([47, 101], 'L:47 and S:41'), (LO, f'towards {NS}'): ([10, 64], 'L:10 and S:04')},
        'stay': {(NS, f'towards {LO}'): 'terminus, stop type terminal (everyone gets off), 29 and 30 min', (LO, f'towards {NS}'): 'terminus, stop type terminal (everyone gets off), 22 and 10 min'},
        'stations': 'Nové Sedlo u Lokte – Loučky (x) – Loket, then the same back.',
        'wait_points': {},
        'real_nums': [(NS, LO, '27144 27146 27122 27124 27148 27150 27152 27154 27156 27158'), (LO, NS, '27143 27145 27123 27125 27147 27149 27155 27157 27159 27161')],
        'notes': ['Every hour, on the real minutes: from Nové Sedlo u Lokte at L:47 and S:41, from Loket at L:10 and S:04. Each entry has both departures, so the round is typed once.',
                  'Real: from Nové Sedlo 12:41, 15:47, 16:41, 17:47 and 18:50, from Loket 12:03, 15:10, 16:04, 17:10 and 18:03; between 13:00 and 15:00 the same train runs to Nová Role and back (144 Nová Role). The 18:50 leaves at 18:41 here.',
                  'At Nové Sedlo u Lokte the train from Loket meets the trains to Karlovy Vary: P1Z (in L:18, out L:21) and U2 (in S:11, out S:14). It leaves for Loket after the trains to Cheb: U2 at L:44 and P1Z at S:38.',
                  'Turns: 10 and 22 min at Loket, 29 and 30 min at Nové Sedlo u Lokte. One train.',
                  'To build: Nové Sedlo u Lokte – Loket. One track is enough; Loket needs two with 144 Nová Role. Nové Sedlo u Lokte needs a third track for this train: it stands there from L:18 to L:47 and from S:11 to S:41, while R15 and P1Z pass each other (L:21 and S:38).',
                  f"Vehicles: one ČD 810, one car ({k.OBJ['810']}).", LEAVE],
    },
    {
        'id': 'os-novarole', 'name': '144 Nová Role', 'area': A_LO, 'svc': None, 'inv_svcs': {'-'}, 'every': 480, 'terminal': [LO, NR], 'min_turn': 5,
        'legs': ['27113', '27112'],
        'wait_points': {('27113', CO): 'the train turns round here', ('27112', CO): 'the train turns round here'},
        'real_nums': [(LO, NR, '27111 27113'), (NR, LO, '27110 27112')],
        'notes': ['The real afternoon train, once in 8 hours: Loket 13:00 – Chodov – Nová Role 13:30, back at 14:35. All real minutes.',
                  'It is the only train by day at Mírová and Božičany. The other real pair runs early in the morning.',
                  'Turns: 1 h 05 min at Nová Role, 5 h 56 min at Loket. One train. In reality the 810 of 144 Loket runs it: it comes back at 15:04 and leaves for Nové Sedlo at 15:10.',
                  'To build with 144 Loket: Chodov – Božičany – Nová Role.',
                  f"Vehicles: one ČD 810, one car ({k.OBJ['810']}).", LEAVE],
    },
]
LEFT_OUT = {
    'Sokolov – Kraslice: late trains': '17029 17032',
    'Loket – Nové Sedlo – Chodov: early and late trains': '27139 27140 27141 27142 27160 27163',
}
NOT_MODELLED = [
    '<b>Sokolov – Kraslice:</b> the 13:44 and the 14:49 from Sokolov (see the card), and the late trains Kraslice 22:12 – Sokolov and Sokolov 22:53 – Kraslice.',
    '<b>Loket:</b> the early and late trains, among them Loket 6:18 – Chodov, Chodov 6:42 – Loket and Loket 21:53 – Chodov.',
    '<b>Krásný Jez – Horní Slavkov-Kounice:</b> only at weekends and on holidays, 1 May – 29 August (from Karlovy Vary 8:00 and from Krásný Jez 9:36, 11:36, 15:36 and 17:36; back 9:00, 11:00, 15:00 and 17:00, and 17:56 to Karlovy Vary). Loket – Horní Slavkov-Kounice has no trains.',
    '<b>Trains on other pages:</b> U2 Cheb – Karlovy Vary – Klášterec nad Ohří and R15 Praha – Karlovy Vary – Cheb, which serve Sokolov, Chodov and Kynšperk nad Ohří, on Karlovarsko; P1Z Plzeň – Cheb – Karlovy Vary on Tachovsko.',
]
SHARED = {
    A_KR: ['Sokolov: 145 Kraslice – Klingenthal at :32; U2 to Cheb at L:53 and to Karlovy Vary at S:05, P1Z to Cheb at S:47 and to Karlovy Vary at L:13, R15 to Cheb at L:29 and to Praha at S:32.'],
    A_LO: ['Loket – Nové Sedlo u Lokte: 144 Loket every hour and 144 Nová Role once in 8 hours. Nové Sedlo – Chodov also has U2, P1Z and R15.'],
}
TO_CHECK = [
    '<b>145 Kraslice – Klingenthal:</b> eight trains from Sokolov between 12:00 and 20:00 instead of the ten of a school day; the 13:44 and the 14:49 are left out. The other way: a line of its own for these two, with 2 trains more.',
    '<b>144 Nová Role:</b> a train of its own for one round in 8 hours, because Mírová and Božičany have no other train; in reality the train of 144 Loket runs it between two of its rounds. The other way: leave it out, one train fewer.',
]
WORKS = '<b>Works in 2027.</b> 145: Oloví – Kraslice is closed 1 – 30 July, with buses. The card shows the regular timetable.'
INV = set()
GONE = {}

if __name__ == '__main__':
    import jr27_sokolovsko as me
    k.main(me, 'sokolovsko')

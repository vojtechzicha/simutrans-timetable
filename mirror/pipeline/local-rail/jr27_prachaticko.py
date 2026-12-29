"""Train card of Prachaticko (28 Dec 2026): S8 Strakonice – Vimperk – Volary, with the Lenora shuttle. Shared part: jr27_jhc.py. Notes: jr27_notes/prachaticko.md."""
import jr27_jhc as k
from jr27_jhc import AUTO, LEAVE, MORE

ST, VI, VO, LE = 'Strakonice', 'Vimperk', 'Volary', 'Lenora'
CY = 'Čkyně'
XO = 'crossing with the other train of the line'
A_S8 = 'Strakonice – Vimperk – Volary'

LINES = [
    {
        'id': 'js8', 'name': 'S8', 'area': A_S8, 'svc': '3108', 'inv_svcs': {'3108'}, 'every': 120, 'terminal': [ST, VO, LE], 'min_turn': 5,
        'legs': ['18110', '18131', '18132', '18115'],
        'wait_points': {('18110', CY): XO, ('18110', LE): XO, ('18115', LE): XO, ('18115', CY): XO},
        'real_nums': [(ST, VO, '18100 18102 18104 18106 18108 18110 18112 18114'), (VO, LE, '18131 18133'), (LE, VO, '18130 18132 18134'), (VO, ST, '18101 18103 18107 18109 18111 18113 18115 18117')],
        'notes': ['Every 2 h from Strakonice at L:23 and from Volary at S:43, as in reality all afternoon.',
                  'In its wait at Volary the train runs to Lenora and back (Volary L:21, Lenora L:40). In reality it does so at 15:21 and 19:21; here every time, which costs no train.',
                  'Single track: the trains cross at Čkyně and at Lenora, both timed.',
                  'Turns: 8 and 49 min at Volary, 5 min at Lenora, 47 min at Strakonice. A round takes 6 h: 3 trains. Start: three trains at Strakonice, 2 h apart.',
                  'S7 (Strakonicko) stands at Volary at L:11 – L:23 and S:28 – S:40, so people can change both ways.',
                  'To build: Strakonice – Volyně – Vimperk – Kubova Huť – Lenora – Volary, with two tracks at Čkyně, Vimperk and Lenora.',
                  k.VEH['js8'], LEAVE],
        'works': 'Works in 2027: Volyně – Vimperk is closed 30 March – 19 April, with buses. The card has the annual timetable.',
    },
]
LEFT_OUT = {
    'S8: early and late trains Strakonice – Vimperk': '18120 18124 18121 18123',
}
NOT_MODELLED = [
    '<b>S8:</b> Vimperk 3:47 and 4:20 – Strakonice, Strakonice 6:18 and 22:30 – Vimperk.',
    '<b>On other pages:</b> S7 Číčenice – Prachatice – Volary – Nové Údolí on Strakonicko, S4 České Budějovice – Volary / Nové Údolí on Českokrumlovsko.',
]
SHARED = {A_S8: ['At Volary S8 meets S7. At Strakonice it comes in at S:36 and leaves at L:23, between R31 (S:47 – S:51 to Plzeň, L:03 – L:07 to České Budějovice) and S9 Sp.']}
DELETE = {}
TO_CHECK = [
    '<b>S8, Volary – Lenora:</b> two real short trains in the afternoon, four in the game. The other way: leave them out; then Soumarský Most and Lenora have four trains each way instead of eight, really six, with the same 3 trains.',
]
WORKS = '<b>Works in 2027.</b> Volyně – Vimperk (S8) 30 March – 19 April. Buses run instead; the card shows the annual timetable.'
INV = {'3108'}
GONE = {}

if __name__ == '__main__':
    import jr27_prachaticko as me
    k.main(me, 'prachaticko')

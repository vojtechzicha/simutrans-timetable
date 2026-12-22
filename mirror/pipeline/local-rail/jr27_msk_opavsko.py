"""Train cards of Opavsko · Hlučínsko (22 Dec 2026): R61, S13, the replacement buses S11, S12 and Kouty (line 900140), and S11, S12 as trains for
after the works. Shared part: jr27_msk.py. Notes: jr27_notes/msk_opavsko.md."""
import jr27_msk as k
from jr27_msk import base

SV, OP, KR, HL, KV, CU, HM = 'Ostrava-Svinov', 'Opava východ', 'Krnov', 'Hlučín', 'Kravaře ve Slezsku', 'Chuchelná', 'Hradec nad Moravicí'
A_R = 'Ostrava – Opava – Krnov and Hradec nad Moravicí'
A_N = 'Opava – Hlučín and Chuchelná: replacement buses'
A_T = 'Opava – Hlučín and Chuchelná: trains, after the works'
LEAVE = 'Leave up to: 30 min on every timed entry.'
BUS_EVERY = 'The bus leaves an end a minute before the timetable, so that it clears the loop in time: the values are already a minute earlier.'
WORKS = ('These trains do not run now: buses replace them for the whole timetable year (13 December 2026 – 11 December 2027, except 22 – 25 July), '
         'and the works are to last until about the middle of 2028. Build the bus lines; these values are for after the works.')


def trips(a, b):
    """the numbers of line 900140's workday trips a – b"""
    by, _ = k.load()
    return ' '.join(n for n, r in by.items() if n.startswith('140/') and r['stops'][0]['name'] == a and r['stops'][-1]['name'] == b)


OB, HB, CB, KB, KO = 'Opava, Východní nádraží', 'Hlučín, žel.st.', 'Chuchelná, žel.st.', 'Kravaře, Nádražní', 'Kravaře, Kouty, kult.dům'

LINES = [
    {
        'id': 'o-r61', 'name': 'R61', 'area': A_R, 'svc': '8061', 'every': 120,
        'rep_out': '1614', 'rep_in': '1617', 'terminal': [SV, KR],
        'extra_real': {'out': ['1612', '3466']}, 'cat': 'Sp',
        'wait_points': {},
        'tracks': {(SV, 'Háj ve Slezsku'): '12k', (OP, 'Opava západ'): '2', (OP, 'Štítina'): '4', ('Skrochovice', 'Úvalno'): '2', ('Skrochovice', 'Holasovice'): '1',
                   (KR, 'Krnov-Cvilín'): '4 at 5507,2028'},
        'notes': [
            'Every 2 h from Ostrava-Svinov at L:14 and from Krnov at L:44. With S10 (Bruntálsko), Opava – Krnov has a train every hour.',
            'The 13:14 is two trains in the timetable: Sp 1612 to Opava východ and Os 3466 on to Krnov (13:40).',
            'It reverses at Opava východ (5 – 6 min).',
            'Turns: 1 h 31 min at Krnov, 25 min at Ostrava-Svinov.',
            'Tracks: Ostrava-Svinov 12k (R27 has 10k); Opava východ 2 towards Krnov and 4 towards Ostrava, as R27; Krnov 4, because it stands there :13 – :44. The trains cross at Skrochovice (:58 – :00): towards Krnov on 2, towards Ostrava on 1.',
            'Krnov-Cvilín – Krnov is in okres Bruntál.',
            'Vehicles: ČD battery units from January 2027 (ČD’s plan; no formation is published yet). In the game two new 690.2 RegioPanter.', LEAVE,
        ],
        'game': {'new': 'a new line; its track is all there. Your two lines named R61 become S2 (Sp321/1) and S9 (Sp321/2). Trains: two new 690.2 RegioPanter.', 'type_it': True},
    },
    {
        'id': 'o-s13', 'name': 'S13', 'area': A_R, 'svc': '8013', 'every': 60, 'min_turn': 5,
        'rep_out': '23474', 'rep_in': '23475', 'terminal': [OP, HM],
        'wait_points': {},
        'notes': [
            'Every hour from Opava východ at :39 and from Hradec nad Moravicí at :08: one train, shuttling all day.',
            'Vehicles: ČD 814 RegioNova, one unit (2027 formation).',
        ],
        'game': {'line': 1321},
    },
    {
        'id': 'o-s11n', 'name': 'S11 NAD', 'area': A_N, 'svc': 'NAD', 'every': 60, 'bus': True, 'cat': 'bus',
        'rep_out': '140/61', 'rep_in': '140/76', 'terminal': [OB, HB],
        'real_nums': [(OB, HB, trips(OB, HB)), (HB, OB, trips(HB, OB))],
        'wait_points': {},
        'notes': [
            'The buses instead of S11, all year (line 140 of ČD Bus): every hour from Opava, Východní nádraží at :42 and from Hlučín, žel.st. at :22, by the bus stops in the villages.',
            BUS_EVERY,
            'From 19:26 the buses towards Opava leave Hlučín 4 min later; one early bus starts at Dolní Benešov (6:55).',
            'Turns: 54 min at Hlučín, 30 min at Opava.',
            'Vehicles: 3 buses of ČD Bus, all seen on Opava – Hlučín in November 2026. 7B3 9519 and 7B5 3457: Irisbus Crossway LE 12,8M, white with blue, CDBus-Irisbus_Crossway_LE_12_8M-cdbusbilomodra. '
            '9B5 5077: Irisbus Crossway LE 12M, white with blue, CDBus-Irisbus_Crossway_LE_12M-cdbusbilomodra.',
        ],
        'game': {'new': 'a new bus line; every stop is there.', 'type_it': True},
    },
    {
        'id': 'o-s12n', 'name': 'S12 NAD', 'area': A_N, 'svc': 'NAD', 'every': 60, 'min_turn': 5, 'bus': True, 'cat': 'bus',
        'rep_out': '140/59', 'rep_in': '140/78', 'terminal': [OB, CB],
        'real_nums': [(OB, CB, trips(OB, CB)), (CB, OB, trips(CB, OB)), (KB, CB, trips(KB, CB)), (CB, KB, trips(CB, KB))],
        'wait_points': {},
        'notes': [
            'The buses instead of S12, all year (line 140 of ČD Bus). They run through from Opava, Východní nádraží (:42, the same minute as S11 NAD) to Chuchelná, and back at :29.',
            BUS_EVERY,
            'From 19:31 the real buses run only Kravaře, Nádražní – Chuchelná.',
            'Turns: 9 min at Chuchelná, 30 min at Opava.',
            'Vehicles: 2 buses of ČD Bus, both seen on Opava – Chuchelná on 25 November 2026. 7B3 9804 (white with blue) and 7B5 3460 (in an advert, shown in the same white with blue): Irisbus Crossway LE 12,8M, CDBus-Irisbus_Crossway_LE_12_8M-cdbusbilomodra.',
        ],
        'game': {'new': 'a new bus line; every stop is there.', 'type_it': True},
    },
    {
        'id': 'o-s11k', 'name': 'NAD Kouty', 'area': A_N, 'svc': 'NAD', 'every': 60, 'min_turn': 5, 'bus': True, 'cat': 'bus',
        'rep_out': '140/63', 'rep_in': '140/74', 'terminal': [KB, KO],
        'real_nums': [(KB, KO, trips(KB, KO)), (KO, KB, trips(KO, KB))],
        'wait_points': {},
        'notes': [
            'The short bus of the same line on workdays from 5:40 to 15:09: Kravaře, Nádražní at :04 to Kravaře, Kouty, kult.dům, and back at :40, between the S11 buses.',
            BUS_EVERY,
            'After 15:09 it has no real trips.',
            'Vehicles: 1 bus of ČD Bus, chosen, not recorded: no record names the bus of this shuttle. 9B5 6033, SOR C 12, white with blue, CDBus-SOR_C_12-cdbusbilomodra; it was seen on Opava – Hlučín on 25 November 2026.',
        ],
        'game': {'new': 'a new bus line; every stop is there.', 'type_it': True},
    },
    {
        'id': 'o-s11', 'name': 'S11', 'area': A_T, 'svc': '8011', 'every': 60, 'temporary': 'after the works', 'terminal': [OP, HL],
        'rep_out': '13423', 'rep_in': '13422', 'tracks': {(OP, 'Opava zastávka'): 'to build', ('Kozmice', HL): '1', (HL, 'Kozmice'): '2'},
        'wait_points': {},
        'notes': [WORKS, 'Every hour from Opava východ at :40 and from Hlučín at :29.',
                  'It needs a track of its own at Opava východ, where it stands from :10 to :40, and none of the five is free then: S2 stands on 3 (:15 – :43), S10 on the long 5 (L:05 – S:55), S13 on the short 5 (:21 – :39), '
                  'and R27 and R61 pass on 2 and 4 (S:19 – :28, L:32 – :41). So build a sixth one before these trains come back.',
                  'Vehicles: ČD; the type is not known (your Os317/1 has no train).'],
        'game': {'new': 'your Os317/1 [S11] is a placeholder without times or trains that ends at a waypoint past Kozmice. After the works add Hlučín: the track and the station are there. To build: a sixth track at Opava východ.', 'type_it': True},
    },
    {
        'id': 'o-s12', 'name': 'S12', 'area': A_T, 'svc': '8012', 'every': 60, 'min_turn': 5, 'temporary': 'after the works', 'terminal': [KV, CU],
        'rep_out': '13473', 'rep_in': '13472',
        'wait_points': {},
        'notes': [WORKS, 'Every hour from Kravaře ve Slezsku at :58 and from Chuchelná at :35: one train.', 'Vehicles: ČD; the type is not known (your Os317/2 has no train).'],
        'game': {'new': 'your Os317/2 [S12] is a placeholder without times or trains. Its stops are right.', 'type_it': True},
    },
]
LEFT_OUT = {
    'S11: one early train from Dolní Benešov (replaced by a bus)': '13440',
    'R61: the early trains Opava – Ostrava hl. n. / střed and back': '1601 1605 1602 1600',
}
NOT_MODELLED = [
    '<b>R61:</b> the early trains between Opava východ and Ostrava-Svinov, Ostrava hl. n. or Ostrava střed (4:10, 5:13, 6:01, 7:08).',
    '<b>S11 and S12 as trains:</b> not until the works end; their cards are kept, but not counted.',
    '<b>Opava východ – Svobodné Heřmanice:</b> no workday trains. Your Os314 can stay empty.',
    '<b>S2 (Opava – Ostrava – Český Těšín – Mosty u Jablunkova):</b> on Frýdecko · Těšínsko. <b>S10 (Opava – Krnov) and R27 (Ostrava – Opava – Krnov – Olomouc):</b> on Bruntálsko. <b>S33 to Vítkov and Budišov:</b> on Novojičínsko.',
]
REFERENCES = [['trains-long-distance', 'rj-opava']]
GONE = {}
SHARED = {
    A_R: ['Opava východ – Krnov: R61 in odd hours, S10 in even hours, and R27 every 2 h. Ostrava-Svinov – Opava: S2 every hour, R61 and R27 every 2 h each.'],
    A_N: ['S11 NAD and S12 NAD leave Opava at the same minute and run one behind the other to Kravaře, Nádražní, as in reality.'],
    A_T: ['Not in the totals.'],
}
INV = {'8011', '8012', '8013', '8061', 'NAD'}

if __name__ == '__main__':
    import jr27_msk_opavsko as me
    k.main(me, 'opavsko')

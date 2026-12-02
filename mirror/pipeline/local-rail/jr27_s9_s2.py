"""JR2027 part: S9, S2, R49 and the local trains around Benešov (223, 222, 220). On the Trains PID sheet.

From build_s9_s2.py (16 Oct 2026) and build_benesov.py (9 Oct 2026). JR2027 (Mon–Fri 11–15 Jan 2027):
- S9 is restructured. The 25xx trains run Milovice – Lysá – Praha hl. n. – Benešov u Prahy every 30 min, with the
  2026 S9 Benešov minutes south of Praha (hl. n. :21 / :51, Benešov :23 / :53; back Benešov :05 / :35). The 91xx
  trains run only Praha hl. n. – Strančice every 30 min (hl. n. :01 / :31; back Strančice :21 / :51). In 2026 the 91xx
  trains ran Milovice – Strančice and the 25xx Praha – Benešov. Fewest moves in the game (save: Os221/2 Milovice –
  Strančice 7 trains, Os221/1 Praha – Benešov 4): card s9m (S9 Milovice, Os221/2) is extended Strančice – Benešov
  (8 vehicles), card s9b (now S9 Strančice, Os221/1) is cut at Strančice (3 vehicles, real 6-min turn at Praha hl. n.).
- S2 Kolín: Os 25837 / 25840 are Os 5837 / 5840 (Praha :56, Kolín :32). S2 Nymburk: the same four trains, from Praha
  every hour at :27 (was :19).
- R49: the same trains, from Praha-Holešovice at :01 (was :05). Sp 2480 now ends at Praha-Bubny. R49 Olbramovice
  returns on Sp 2482 (Olbramovice 16:36, via Praha-Malešice) instead of Sp 2474 (via hl. n.), which now stands 11 min at
  hl. n. and reaches Holešovice 2 min before the next departure (3 vehicles instead of 2).
- 223, 222: the same minutes; 220: ±3 min.
The Uhříněves – Říčany works of October 2026 and XS9 are over: their cards are gone.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({'P.-Hor. Počernice': 'Praha-Horní Počernice'})  # as on the 2026 sheet

PH, UH, RI, ST = 'Praha hl. n.', 'Praha-Uhříněves', 'Říčany', 'Strančice'
IMP = 'important station'
TP = 'timing point, waits for its real minute'
A_S9 = 'S9 Milovice – Praha – Benešov u Prahy / Strančice'
A_S2 = 'S2 Praha – Lysá nad Labem – Nymburk / Kolín'
A_R49 = 'R49 Praha – Tábor'

# R49 Tábor 3:1 (owner, 2 Dec 2026): with three Tábor trains each way in 4 h, an R49 going out meets one coming back on
# the single track Heřmaničky – Ješetice, which the real trains never do (check_track.py). The train going out waits
# at Heřmaničky for it (in :27, out :29 instead of :27); every later time is 2 min later (Tábor :52). Copy '2483 R49'.
_load = base.load
HOLD = 2


def load():
    by_num, wd = _load()
    r = by_num['2483']

    def later(seq, after):
        out, on = [], False
        for x in seq:
            x = dict(x)
            if on:
                for k in ('arr', 'dep'):
                    if x.get(k) is not None:
                        x[k] = x[k] + HOLD
            if x['name'] == after:
                if x.get('dep') is not None:
                    x['dep'] = x['dep'] + HOLD
                on = True
            out.append(x)
        return out
    by_num['2483 R49'] = dict(r, stops=later(r['stops'], 'Heřmaničky'), raw=later(r['raw'], 'Heřmaničky'))
    return by_num, wd


base.load = load
A_LOC = 'Local trains around Benešov'

# not Praha-Vysočany (IC 560 follows 3½ min behind) nor Praha-Vršovice (long-distance trains 3 min behind) going out
S9B_OUT_TP = {('out', s): TP for s in ['Čelákovice', 'Praha-Horní Počernice', 'Praha-Hostivař', UH, RI, ST, 'Senohraby', 'Čerčany']}
S9B_IN_TP = {('in', s): TP for s in ['Čerčany', 'Senohraby', ST, RI, 'Praha-Vysočany', 'Praha-Horní Počernice']}
S9B_PH = {('out', PH): IMP, ('in', PH): IMP}
S9S_TP = {**{('out', s): TP for s in ['Praha-Hostivař', UH]}, **{('in', s): TP for s in [RI, UH, 'Praha-Hostivař']}}
S2K_OUT_TP = {('out', s): TP for s in ['Praha-Vysočany', 'Praha-Horní Počernice', 'Čelákovice', 'Lysá nad Labem', 'Poděbrady', 'Velký Osek']}
S2K_IN_TP = {('in', s): TP for s in ['Velký Osek', 'Poděbrady', 'Kostomlaty nad Labem', 'Lysá nad Labem', 'Čelákovice']}
S2N_OUT = ['Praha-Vysočany', 'Praha-Horní Počernice', 'Čelákovice', 'Lysá nad Labem']
S2N_IN = ['Lysá nad Labem', 'Čelákovice']
S2N_TP = {**{(n, s): TP for n in ('5831', '5843') for s in S2N_OUT}, **{(n, s): TP for n in ('5838', '5850') for s in S2N_IN}}

LINES = [
    {
        # continues S9 Milovice (in the game Os221/2, Milovice – Strančice): extended Strančice – Benešov, +1 vehicle
        'id': 's9m', 'name': 'S9 Milovice', 'area': A_S9, 'svc': '1009', 'every': 30, 'inv_svcs': {'1009'},
        'rep_out': '2553', 'rep_in': '2548',
        'wait_points': {**S9B_OUT_TP, **S9B_IN_TP, **S9B_PH},
        'notes': [
            'Milovice – Lysá nad Labem – Praha hl. n. – Benešov u Prahy, every 30 min: from Milovice :03 / :33, Praha hl. n. :21 / :51, from Benešov :05 / :35, Praha hl. n. :07 / :37.',
            'Runs through Praha hl. n. (2 min both ways, timed). Timing points at stations with passing loops, where no faster train follows closely.',
            'Turns: 12 min at Benešov u Prahy, 17 min at Milovice (real minutes).',
            'Vehicles: ČD 471 CityElefant.',
        ],
    },
    {
        # continues S9 Benešov (in the game Os221/1, Praha – Benešov): cut at Strančice, −1 vehicle
        'id': 's9b', 'name': 'S9 Strančice', 'area': A_S9, 'svc': '1009', 'every': 30, 'inv_svcs': {'1009'},
        'rep_out': '9147', 'rep_in': '9146', 'min_turn': 5,
        'wait_points': S9S_TP,
        'notes': [
            'Praha hl. n. – Strančice every 30 min: from Praha hl. n. :01 / :31, from Strančice :21 / :51. With S9 Milovice, Praha – Strančice has a train every 15 min.',
            'Turns: 6 min at Praha hl. n. (in :25, out :31, real minutes), 14 min at Strančice.',
            'Vehicles: ČD 471 CityElefant.',
        ],
    },
    {
        'id': 's2k', 'name': 'S2 Kolín', 'area': A_S2, 'svc': '1002', 'every': 60, 'inv_svcs': {'1002'},
        'rep_out': '5837', 'rep_in': '5840', 'min_turn': 6,
        'wait_points': {**S2K_OUT_TP, **S2K_IN_TP},
        'notes': [
            'Every hour from Praha hl. n. at :56 and from Kolín at :32, via Lysá nad Labem and Nymburk hl. n.',
            'Nymburk hl. n. is timed both ways (12 and 10 min): R10 overtakes S2 there.',
            'Turns: 7 min at Kolín, 55 min at Praha hl. n. (real minutes).',
            'Vehicles: ČD 471 CityElefant.',
        ],
    },
    {
        'id': 's2n', 'name': 'S2 Nymburk', 'area': A_S2, 'svc': '1002', 'every': 120, 'step': 60, 'inv_svcs': {'1002'},
        'legs': ['5831', '5838', '5843', '5850'],
        'wait_points': S2N_TP,
        'notes': [
            'Every hour from Praha hl. n. at :27 to Nymburk hl. n. (:19). Back from Nymburk at :37 in odd hours (7 min at Lysá) and :43 in even hours.',
            'One circuit through both real return patterns: every 120, so Praha hl. n. has an S2 to Nymburk every hour.',
            'Vehicles: ČD 471 CityElefant.',
        ],
    },
    {
        # 3:1 (owner, 2 Dec 2026): the real afternoon from Praha-Holešovice is 15:01 Olbramovice, 16:01, 17:01 and 18:01
        # Tábor. R49 Tábor takes three slots in four hours (Also at), R49 Olbramovice the fourth.
        'id': 'r49', 'name': 'R49 Tábor', 'area': A_R49, 'svc': '1149', 'every': 240, 'step': 60, 'also': [60, 120], 'cat': 'Sp',
        'inv_svcs': {'1149'},
        'rep_out': '2483 R49', 'rep_in': '2478',
        'extra_real': {'out': ['2475'], 'in': ['2470', '2472']},
        'wait_points': {('out', PH): IMP, ('out', 'Benešov u Prahy'): IMP, ('in', 'Benešov u Prahy'): IMP,
                        ('out', 'Heřmaničky'): 'crossing with R49 Tábor coming back (single track)'},
        'notes': [
            'Three trains in every 4 h from Praha-Holešovice (via Praha hl. n.) to Tábor, as the real 16:01, 17:01 and 18:01; R49 Olbramovice takes the fourth hour (the real 15:01), so Praha – Benešov – Olbramovice has an R49 every hour.',
            'Single track beyond Votice: going out the train waits 2 min at Heřmaničky (in :27, out :29) for the R49 coming back, so it reaches Tábor at :52 (real :50).',
            'Back from Tábor at :05 via Praha-Malešice and Praha-Libeň to Praha-Holešovice (:36), not via Praha hl. n., as the real afternoon trains run.',
            'Vehicles: a ČD 362 with four or five coaches.',
        ],
    },
    {
        'id': 'r49o', 'name': 'R49 Olbramovice', 'area': A_R49, 'svc': '1149', 'every': 240, 'step': 60, 'cat': 'Sp',
        'inv_svcs': {'1149'},
        # the real Olbramovice pair: Sp 2481 (Holešovice 15:01 → 16:18) and Sp 2482 (16:36 → Holešovice via Malešice)
        'legs': ['2481', '2482'],
        'turns': [70, 10],  # its real 16:36 slot belongs to an R49 Tábor coming through, so it leaves an hour later
        'extra_real': {'out': ['2479']},
        'wait_points': {('out', PH): IMP, ('out', 'Benešov u Prahy'): IMP, ('in', 'Benešov u Prahy'): IMP},
        'notes': [
            'One train in every 4 h Praha-Holešovice – Praha hl. n. – Olbramovice, the real 15:01; back from Olbramovice at :36 via Praha-Malešice and Praha-Libeň, as the real afternoon train.',
            'It waits 1 h 18 min at Olbramovice: the real 16:36 hour belongs to an R49 Tábor coming through, so in the game it leaves an hour later. 25 min at Praha-Holešovice.',
            'Vehicles: the R49 sets (ČD 362 with coaches).',
        ],
    },
    {
        'id': 's223', 'name': '223 Sedlčany', 'area': A_LOC, 'svc': '1098', 'every': 60,
        'rep_out': '26124', 'rep_in': '26123',
        'wait_points': {('out', 'Olbramovice'): 'reverses here', ('in', 'Olbramovice'): 'reverses here',
                        ('in', 'Štětkovice'): 'crossing with the train to Sedlčany'},
        'notes': [
            'Every hour from Benešov u Prahy at :33 and from Sedlčany at :53. Reverses at Olbramovice (timed both ways).',
            'The trains cross at Štětkovice, where the train to Benešov waits 2 min.',
            'Vehicles: ČD 841.',
        ],
    },
    {
        'id': 's222', 'name': '222 Vlašim', 'area': A_LOC, 'svc': '1099', 'every': 60,
        'rep_out': '19143', 'rep_in': '19142',
        'wait_points': {('in', 'Postupice'): 'crossing with the train to Vlašim'},
        'notes': [
            'Every hour from Benešov u Prahy at :32 and from Vlašim at :26. The trains cross at Postupice.',
            'Vehicles: ČD 841.',
        ],
    },
    {
        'id': 's220', 'name': '220 Os', 'area': A_LOC, 'svc': '1090', 'every': 120,
        'legs': ['8268', '8273', '8270', '8275'],
        'terminal': ['Olbramovice', 'Votice'],
        'wait_points': {},
        'notes': [
            'One circuit Tábor → Olbramovice → Votice → Olbramovice → Tábor, as the real unit runs; Olbramovice and Votice are stop type terminal.',
            'Vehicles: ČD 841.',
        ],
    },
]

LISTED = {
    ('Praha hl. n.', RI), (RI, PH), (PH, ST), (ST, PH), ('Praha-Vysočany', ST), (ST, 'Praha-Vysočany'),
    ('Milovice', 'Lysá nad Labem'), ('Lysá nad Labem', 'Milovice'), ('Milovice', PH), (PH, 'Milovice'),
    ('Lysá nad Labem', PH), (PH, 'Lysá nad Labem'), ('Čerčany', 'Benešov u Prahy'), (RI, 'Praha-Vysočany'),
    ('Kolín', 'Nymburk hl. n.'), ('Nymburk hl. n.', 'Kolín'), ('Poděbrady', PH), (PH, 'Poděbrady'),
    ('Nymburk hl. n.', PH), (PH, 'Nymburk hl. n.'), ('Kolín', PH), (PH, 'Kolín'),
    ('Velký Osek', 'Nymburk hl. n.'), ('Nymburk hl. n.', 'Velký Osek'),
    ('Benešov u Prahy', PH), (PH, 'Benešov u Prahy'), (RI, 'Lysá nad Labem'), ('Benešov u Prahy', 'Lysá nad Labem'),
    ('Votice', 'Praha-Holešovice'), ('Benešov u Prahy', RI), (PH, 'Votice'), ('Benešov u Prahy', 'Tábor'),
    ('Tábor', 'Benešov u Prahy'), (PH, 'Olbramovice'), ('Benešov u Prahy', 'Olbramovice'), ('Olbramovice', 'Benešov u Prahy'),
    ('Sedlčany', 'Olbramovice'), ('Olbramovice', 'Sedlčany'),
}
NOT_MODELLED = [
    '<b>S9 Praha hl. n. – Benešov u Prahy:</b> until about 14:51 from Praha and after 19:05 from Benešov the 25xx trains start or end at Praha hl. n.; in the afternoon peak they all run through to Milovice, which the game runs all day.',
    '<b>S9 at other minutes:</b> the midday Praha hl. n. – Říčany trains, the short Milovice – Lysá nad Labem shuttles, Říčany – Kolín and Benešov – Lysá nad Labem single trains, and the early and late trains.',
    '<b>S2 at other minutes:</b> the peak Kolín – Nymburk trains, Lysá nad Labem – Praha (Os 5834) and the morning and evening trains.',
    '<b>R49 short trains:</b> Sp 2479 Praha-Holešovice – Benešov u Prahy (13:59), Sp 2480 Benešov – Praha-Bubny (16:19), the morning trains to and from Praha hl. n. and Votice, and Sp 2486 Tábor – Benešov (19:10).',
    '<b>223:</b> the short trains Olbramovice – Sedlčany at other minutes.',
    '<b>220:</b> the early and late trains at other minutes.',
    '<b>Other lines on this track:</b> R17 and Ex7 (Trains long distance), S8 / 210 to Čerčany, R42, R10, R22, R23, S22 and the long-distance trains to Brno and Ostrava; the branches at Benešov beyond Vlašim and at Tábor.',
]
SHARED = {
    A_S9: [
        'Praha hl. n. – Strančice has S9 every 15 min: towards Strančice S9 Milovice :21 / :51, S9 Strančice :01 / :31; back from Strančice S9 Strančice :21 / :51, S9 Milovice :00 / :30.',
        'Beyond Strančice S9 Milovice runs alone to Benešov u Prahy; Praha hl. n. – Milovice is S9 Milovice only.',
    ],
    A_S2: [
        'From Praha hl. n. S2 leaves at :27 (Nymburk) and :56 (Kolín). Praha – Lysá also has S9 every 30 min.',
    ],
    A_R49: [
        'R49 shares Praha – Benešov with S9 and with R17 and Ex7 (Trains long distance).',
        'From Praha hl. n. R49 leaves at :15 every hour: to Tábor in three hours out of four and to Olbramovice in the fourth. Towards Praha both run via Praha-Malešice to Praha-Holešovice, not via Praha hl. n.',
    ],
    A_LOC: [
        '223 and 220 meet R49 at Olbramovice; 222 and 223 start at Benešov u Prahy.',
    ],
}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, along=True, inv_svcs={'1149', '1009', '1002', '1098', '1099', '1090'},
             shared=SHARED, not_modelled=NOT_MODELLED)

"""JR2027 part: the local lines around Mladá Boleslav (062, 064, 064N) and Česká Třebová (010S, 010, 260 Os, 260 Sp).
On the Trains PID sheet (build_trains.py pid), in the neighbouring lines.

Port of the hand-written "Local Trains 010 062 064 260.html" (3 Oct 2026, the owner's approved designs on which
rail-design-rules.md was written) to the shared builder, keeping its structure and card ids. JR2027 (11–15 Jan 2027):
- 062, 064, 064N: the same trains and minutes as in 2026. 064N keeps the hand design: Os 8544's minutes an hour later
  (Nymburk L:32, the 10-min wait at Mladá Boleslav hl. n.), back from Mladějov at L:34 (Os 8529's minutes) and from
  Mladá Boleslav hl. n. to Nymburk on Os 6045's minutes. Trains from Mladějov now reach MB hl. n. at :35 (2026: :38),
  so the real :38 departure to Nymburk works again (2026: :41).
- 010S / 010: Kolín :46 (was :44). Timed stops follow the real stays: Choceň (8 and 17 min) instead of Zámrsk (now
  1 min); Záboří nad Labem now 0 min. 010 turns at Česká Třebová in the real 4 min (in :55, out :59).
- 260 Os: Česká Třebová L:04 (was L:07), Letovice S:09. 260 Sp: Česká Třebová S:49 (was S:48), Letovice S:33; the Sp
  no longer stops at Opatov.
010 stays Kolín – Svitavy (never extended past Svitavy).
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({'Záboří n.L.': 'Záboří nad Labem', 'Řečany n.L.': 'Řečany nad Labem', 'Březová n. Svit.': 'Březová nad Svitavou'})

MB, MBM, NY, ML = 'Mladá Boleslav hl. n.', 'Mladá Boleslav město', 'Nymburk hl. n.', 'Mladějov v Čechách'
KO, CT, SV, LE = 'Kolín', 'Česká Třebová', 'Svitavy', 'Letovice'
A_MB = 'Mladá Boleslav area'
A_CT = 'Česká Třebová area'
CROSS = 'crossing'
TPO = 'timing point, real minute'  # timing points the owner added in the save (kept, 2 Dec 2026)

LINES = [
    {
        'id': 'l062', 'name': '062', 'area': A_MB, 'svc': '1031', 'every': 120,
        'rep_out': '6044', 'rep_in': '6051',
        'wait_points': {('in', MB): 'important station'},
        'notes': [
            'Nymburk hl. n. – Mladá Boleslav hl. n. – Mladá Boleslav město (S31): every 2 h from Nymburk at L:04 and from MB město at S:06. MB hl. n. is timed towards Nymburk.',
            'Turns: 18 min at MB město, 13 min at Nymburk.',
            'Vehicles: ČD 814 RegioNova.',
        ],
    },
    {
        'id': 'l064', 'name': '064', 'area': A_MB, 'svc': '1036', 'every': 120,
        'rep_out': '8534', 'rep_in': '8533',
        'wait_points': {('in', 'Dolní Bousov'): CROSS},
        'notes': [
            'Mladá Boleslav hl. n. – Dolní Bousov – Sobotka – Mladějov v Čechách (S36): every 2 h from MB hl. n. at L:24 and from Mladějov at S:34.',
            'Single track: the trains cross at Dolní Bousov, where the train to MB waits 7 min.',
            'Turns: 14 min at Mladějov; at MB hl. n. each vehicle waits for every other departure.',
            'Vehicles: ČD 814 RegioNova.',
        ],
    },
    {
        'id': 'l064n', 'name': '064N', 'area': A_MB, 'svc': ['1031', '1036'], 'every': 120,
        'legs': ['8544', '8529', '6045'], 'shift': 60, 'turns': [10, 3, 10], 'mid': {MB: 'from Mladějov, on to Nymburk'},
        'wait_points': {('8529', 'Dolní Bousov'): CROSS},
        'notes': [
            'Nymburk hl. n. – Mladá Boleslav – Mladějov v Čechách, the Nymburk extras of 064 (S31 through to the 064 line): from Nymburk at L:32 and from Mladějov at L:34, so MB město – Mladějov has a train every hour with 064.',
            'Out on the minutes of Os 8544 (with its 10-min wait at MB hl. n.), an hour later than the real 16:32; back to MB hl. n. on Os 8529\'s minutes and on to Nymburk at :38 like Os 6045.',
            'Turns: 14 min at Mladějov, 12 min at Nymburk.',
            'Vehicles: ČD 814 RegioNova.',
        ],
    },
    {
        'id': 'l010s', 'name': '010S', 'area': A_CT, 'svc': ['1010', None], 'every': 120,
        'rep_out': '5015', 'rep_in': '5020', 'turns': [10, 10],
        'wait_points': {('out', CT): 'important station', ('in', CT): 'important station',
                        ('out', 'Pardubice hl. n.'): TPO, ('in', 'Pardubice hl. n.'): TPO,
                        ('out', 'Zámrsk'): TPO, ('in', 'Zámrsk'): TPO},
        'notes': [
            'The Kolín – Pardubice – Česká Třebová – Svitavy through trains, every 2 h: from Kolín at L:46 and from Svitavy at L:38, in the hours 260 Os does not use south of Česká Třebová.',
            'Timed: Přelouč, Choceň and Česká Třebová (long real stays), Pardubice hl. n. and Zámrsk (timing points at the real minute).',
            'Turns: 1 h 17 min at Svitavy, 1 h 34 min at Kolín.',
            'Vehicles: ČD 650 RegioPanter.',
        ],
    },
    {
        'id': 'l010', 'name': '010', 'area': A_CT, 'svc': ['1010', None], 'every': 120,
        'rep_out': '5021', 'rep_in': '5022', 'turns': [4, 10],  # Česká Třebová: in :55, out :59
        'wait_points': {('out', 'Pardubice hl. n.'): TPO, ('in', 'Pardubice hl. n.'): TPO,
                        ('out', 'Zámrsk'): TPO, ('in', 'Zámrsk'): TPO},
        'notes': [
            'Kolín – Pardubice – Česká Třebová, every 2 h from Kolín at S:46 and from Česká Třebová at S:59; with 010S, Kolín – Česká Třebová has a train every hour.',
            'Timed: Přelouč and Choceň (long real stays), Pardubice hl. n. and Zámrsk (timing points at the real minute).',
            'Turns: the real 4 min at Česká Třebová (in :55, out :59); the long stops on the way back win time back if it leaves late. 1 h 34 min at Kolín.',
            'Vehicles: ČD 650 RegioPanter.',
        ],
    },
    {
        'id': 'l260os', 'name': '260 Os', 'area': A_CT, 'svc': ['6022', None], 'every': 120,
        'rep_out': '4771', 'rep_in': '4778',
        'wait_points': {('out', SV): TPO, ('in', SV): TPO},
        'notes': [
            'Česká Třebová – Svitavy – Letovice: every 2 h from Česká Třebová at L:04 and from Letovice at S:09. With 010S, Česká Třebová – Svitavy has an Os every hour.',
            'Turns: 18 min at Letovice, 10 min at Česká Třebová.',
            'Vehicles: ČD 650 RegioPanter.',
        ],
    },
    {
        'id': 'l260sp', 'name': '260 Sp', 'area': A_CT, 'svc': ['6022', None], 'every': 120,
        'rep_out': '1757', 'rep_in': '1754',
        'wait_points': {('out', SV): TPO, ('in', SV): TPO},
        'notes': [
            'The Sp Česká Třebová – Svitavy – Letovice (stops everywhere south of Svitavy): from Česká Třebová at S:49 and from Letovice at S:33. The real Sp runs only in the peaks; the game runs it all day.',
            'Turns: 1 h 4 min at Letovice, 1 h 38 min at Česká Třebová.',
            'Vehicles: ČD 650 RegioPanter.',
        ],
    },
]

LISTED = {
    (MBM, MB), (MB, MBM), (NY, MB), (MB, 'Sobotka'), ('Sobotka', MB), (MB, 'Řepov'), ('Řepov', MB), (NY, 'Řepov'),
    ('Řepov', NY), (ML, NY), ('Kolín', 'Pardubice hl. n.'), ('Kolín', 'Choceň'), (SV, 'Ústí nad Orlicí'), (CT, 'Ústí nad Orlicí'),
    ('Březová nad Svitavou', LE), (LE, SV), (LE, 'Březová nad Svitavou'),
}
NOT_MODELLED = [
    '<b>062 / 064:</b> the Sobotka short workings (MB hl. n. 12:14 and 18:14, back from Sobotka 13:52 and 19:03), the trains through to and from Všetaty (Os 8521, 8523, 8530, 8537), Nymburk 12:34 and MB město 13:36. The summer-only Mladějov – Lomnice nad Popelkou.',
    '<b>Single trains and shuttles:</b> the Mladá Boleslav město – hl. n. shuttles (Os 8581, 8510, 8585, 8587, and evening trains of other lines); Nymburk 21:04 → Řepov and Řepov 22:19 → Nymburk; Mladějov 5:31 → Poděbrady and the early Nymburk – Mladějov trains; Kolín → Pardubice hl. n. (6:32, 18:46, 22:41); Letovice 6:31 → Ústí nad Orlicí; the Letovice – Březová nad Svitavou / Svitavy shorts.',
    '<b>On Nymburk – Mladá Boleslav:</b> Arriva R22 Kolín – Rumburk (long-distance; not on these sheets) and the S35 Sp to Turnov.',
    '<b>010 / 260:</b> the early Česká Třebová – Svitavy shorts, Os 15302 Česká Třebová – Svitavy – Skuteč, Svitavy 20:38 → Česká Třebová, and the trains outside the 2-hour pattern (Česká Třebová 11:59 – 13:59 and 17:59 – 18:59 hourly back to Kolín; Kolín 12:46 to Svitavy, 13:46, 15:46, 17:46 to Česká Třebová and 21:46 to Choceň).',
    '<b>Long-distance trains</b> on Kolín – Česká Třebová – Letovice (Ex1, Ex2, R18, R19, Leo Express, RegioJet): on the long-distance sheet.',
    '<b>Line 076</b> (Mladá Boleslav – Mšeno – Mělník): no workday trains.',
]
SHARED = {
    A_MB: [
        'Nymburk → Mladá Boleslav: 062 at L:04 and 064N at L:32; the gaps alternate 28 min and 1 h 32 min, as in reality.',
        'MB město → Mladějov every hour at :31 (064 in odd hours, 064N in even hours); Mladějov → MB every hour at :34.',
    ],
    A_CT: [
        'Kolín → Česká Třebová every hour at :46 (010S odd hours, 010 even hours); back every hour at :59 from Česká Třebová.',
        'Česká Třebová → Svitavy: an Os every hour at :04 (010S in even hours, 260 Os in odd hours), plus the Sp at S:49. Svitavy – Letovice: only 260 Os and the Sp.',
    ],
}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, along=True, inv_svcs={'1031', '1036', '1010', '6022'}, shared=SHARED, not_modelled=NOT_MODELLED)

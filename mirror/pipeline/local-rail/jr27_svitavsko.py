"""JR2027 part: the local lines of okres Svitavy that no other sheet has: 261 Svitavy – Polička – Skuteč (and 261 short to
Pustá Kamenice), 017 Česká Třebová – Moravská Třebová, 018 Choceň – Litomyšl. For the Svitavsko pilot sheet (11 Dec 2026).

Not here, because they are designed and built already: 010S, 260 Os, 260 Sp (jr27_local_mb.py) and R19 (jr27_ld_brno.py).
Inventory, the save's state, works and checks: jr27_notes/svitavsko.md.

JR2027, Mon–Fri 11–15 Jan 2027. These trains have no CIS line number (svc None). One thing differs from the other parts:
- okres_inventory() stops the build when a workday train that stops anywhere in okres Svitavy is on no card, not on a built
  card and not in NOT_HERE.

None of the four lines' own track is in the save of 2 Dec 2026 (STATE below), so every card is the full line only.
Design:
- 261: from Svitavy every hour in the afternoon (12:02 – 18:02), to alternating ends. Skuteč in even hours (15308, 15310;
  back 15305, 15309, 15311 at S:31; the weekend trains run the same minutes all day), Pustá Kamenice in odd hours (15330 / 15339). They
  cross every hour at Polička (:30), and the two Skuteč trains at Čachnov (L:00). Back leg 15311, not 15309, which reaches
  Svitavy a minute later (:58) and would miss the S:02.
- 017: hourly, 24769 / 24772, crossing at Mladějov na Moravě.
- 018: every 180, the Litomyšl departures 9:37, 12:37, 15:37, 18:37; 15018 / 15023.
"""
import json
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({'Březová n. Svit.': 'Březová nad Svitavou', 'Záboří n.L.': 'Záboří nad Labem', 'Řečany n.L.': 'Řečany nad Labem'})
base.CATS.update({'209': 'rj', '9004': 'RJ'})

SV, PO, PK, CA, SK = 'Svitavy', 'Polička', 'Pustá Kamenice', 'Čachnov', 'Skuteč'
CT, TR, ML, MT = 'Česká Třebová', 'Třebovice v Čechách', 'Mladějov na Moravě', 'Moravská Třebová'
CH, VM, LI = 'Choceň', 'Vysoké Mýto město', 'Litomyšl'
V18, L18 = '018 Vysoké Mýto', '018 Litomyšl'
A_261, A_017, A_018 = 'Svitavy – Polička – Skuteč', 'Česká Třebová – Moravská Třebová', 'Choceň – Litomyšl'

LINES = [
    {
        'id': 'l261', 'name': '261', 'area': A_261, 'svc': None, 'every': 120,
        'rep_out': '15308', 'rep_in': '15311', 'turns': [10, 5],  # Svitavy: in :57, out :02
        'extra_real': {'out': ['15310'], 'in': ['15301']},  # run on to / start at Žďárec u Skutče
        'wait_points': {('out', PO): 'crossing with the 261 short train to Svitavy',
                        ('out', CA): 'crossing with the train to Svitavy',
                        ('in', CA): 'crossing with the train to Skuteč',
                        ('in', PO): 'crossing with the 261 short train to Pustá Kamenice'},
        'notes': [
            'Every 2 h from Svitavy at S:02 to Skuteč; 261 short runs the other hours to Pustá Kamenice, so Svitavy – Pustá Kamenice has a train every hour.',
            'Single track: the trains cross at Polička (:30) and at Čachnov (L:00), where the train to Svitavy waits 11 min. Both need two tracks.',
            'Turns: 5 min at Svitavy, 1 h 13 min at Skuteč.',
            'Vehicles: ČD 841.2, one unit.',
        ],
    },
    {
        'id': 'l261z', 'name': '261 short', 'area': A_261, 'svc': None, 'every': 120,
        'rep_out': '15330', 'rep_in': '15339', 'turns': [5, 5],  # Pustá Kamenice: in :57, out :02; Svitavy: in :57, out :03
        'wait_points': {('out', PO): 'crossing with the 261 train to Svitavy',
                        ('in', PO): 'crossing with the 261 train to Skuteč'},
        'notes': [
            'Every 2 h from Svitavy at L:03 to Pustá Kamenice, between the Skuteč trains.',
            'Single track: it crosses the 261 trains at Polička (:30).',
            'Turns: 5 min at Pustá Kamenice, 6 min at Svitavy.',
            'Vehicles: ČD 841.2, one unit.',
        ],
    },
    {
        'id': 'l017', 'name': '017', 'area': A_017, 'svc': None, 'every': 60,
        'rep_out': '24769', 'rep_in': '24772',
        'wait_points': {('out', ML): 'crossing with the train to Česká Třebová',
                        ('in', TR): 'wait before the main line'},
        'notes': [
            'Every hour from Česká Třebová at :11 and from Moravská Třebová at :19.',
            'Single track: the trains cross at Mladějov na Moravě, where the train to Moravská Třebová waits 2 min (two tracks). The train to Česká Třebová waits 4 min at Třebovice v Čechách.',
            'Turns: 35 min at Moravská Třebová, 16 min at Česká Třebová.',
            'Vehicles: ČD 841.2, one unit.',
        ],
    },
    {
        'id': 'l018', 'name': L18, 'area': A_018, 'svc': None, 'every': 180, 'B': LI,
        'legs': ['15018', '15023', '15056', '15025'], 'min_turn': 10, 'couple_with': '018',
        'wait_points': {('15018', VM): f'parts from {V18}, which stays here', ('15023', VM): f'{V18} joins here'},
        'notes': [
            f'Two units leave Choceň as one train and split at Vysoké Mýto město: this one goes on to Litomyšl, {V18} turns back. When this one comes back, the other joins it there.',
            'One 3-hour round: Choceň 14:39 / 17:39 – Litomyšl, 15:37 / 18:37 back, then once more Choceň – Vysoké Mýto město and back.',
            f'The coupling is set on {V18}, not here. Both lines list the same stops between Choceň and Vysoké Mýto město.',
            'The real trains leave Choceň for Litomyšl at 10:39, 14:53 (from Česká Třebová) and 17:39, and Litomyšl at 9:37, 12:37, 15:37 and 18:37.',
            'Vehicles: ČD 841.2, one unit.',
        ],
    },
    {
        'id': 'l018v', 'name': V18, 'area': A_018, 'svc': None, 'every': 180, 'B': VM, 'couple_with': '018',
        'legs': ['15020', {'cut': ('15023', VM, CH)}, '15056', '15025', '15022', '15059'], 'min_turn': 10,
        'couple': {(f'15023 {VM} – {CH}', VM): (L18, 10)},
        'wait_points': {},
        'notes': [
            f'The other unit: every hour Choceň :39, Vysoké Mýto město :06. Its 3-hour round is typed out, because only one of the three departures from Vysoké Mýto město couples.',
            f'Type "Couple with {L18}, wait up to 10 min" at that one entry (offset 6) and nowhere else: at the others this train would wait for a unit that is not there.',
            f'Coupled from there for two more trips, until {L18} leaves it at Vysoké Mýto město.',
            'The line belongs to Orlickoústecko, and is here because it runs coupled with 018 Litomyšl.',
            'Vehicles: ČD 841.2, one unit.',
        ],
    },
]

# the save of 2 Dec 2026 (rail_lines.tsv, rail_line_entries.tsv): the stations of each line that a save line calls at, and the
# save's own line for it (all four placeholders: no stops, no trains). state: full / part / none
STATE = {
    'l261': {'state': 'none', 'stations': [SV], 'save_line': 678},
    'l261z': {'state': 'none', 'stations': [SV], 'save_line': None},
    'l017': {'state': 'none', 'stations': [CT, TR], 'save_line': 679},  # Třebovice only on Os270/2 (671) to Lanškroun
    'l018v': {'state': 'none', 'stations': [CH], 'save_line': None},
    'l018': {'state': 'none', 'stations': [CH], 'save_line': 653},
}

# --- every workday train that stops in okres Svitavy -------------------------------------------------------------
OKRES = {'Opatov', 'Opatovec', 'Svitavy', 'Svitavy-Lány', 'Hradec nad Svitavou', 'Březová nad Svitavou-Dlouhá', 'Březová nad Svitavou',
         'Moravská Chrastová', 'Rozhraní',
         'Svitavy zastávka', 'Vendolí zastávka', 'Květná', 'Květná zastávka', 'Pomezí', 'Pomezí zastávka', 'Polička',
         'Sádek u Poličky', 'Oldřiš', 'Borová u Poličky', 'Borová u Poličky zastávka',
         'Cerekvice nad Loučnou', 'Cerekvice nad Loučnou zastávka', 'Řídký', 'Tržek', 'Litomyšl-Nedošín', 'Litomyšl zastávka', 'Litomyšl',
         'Trpík', 'Mladějov na Moravě', 'Kunčina', 'Moravská Třebová', 'Linhartice', 'Rozstání', 'Městečko Trnávka', 'Mezihoří',
         'Chornice', 'Nectava'}
BUILT = {  # on a card that is built already
    'R19': '861 863 865 867 869 871 873 875 879 860 862 864 866 868 870 872 874 876',
    '010S': '5015 5017 5018 5020',
    '260 Os': '4761 4765 4767 4769 4771 4777 4779 4760 4770 4772 4774 4778',
    '260 Sp': '1751 1755 1757 1759 1752 1754 1756',
}
NOT_HERE = {  # not modelled, and why
    'single long-distance train, early, late or in one direction': '578 579 1040 1042 1049 1053',
    'late Ex3 train that also stops at Svitavy (Ex3 cards, long distance)': '52 270',
    'short working of 260': '4762 4763 4764 4766 4773 4781 4782 4784 4786 4788 4789 1750',
    'single train Česká Třebová – Svitavy – Skuteč': '15302',
    'short working of 261 to Borová u Poličky': '15321 15322 15332 15334 15337',
    'short working of 261 to Čachnov': '15304 15307',
    'short working of 261 to Polička (school days)': '15360 15361',
    'short working of 017 to Třebovice v Čechách': '24750 24751 24781 24782',
    'single train Česká Třebová – Litomyšl': '15052',
}


def okres_inventory(lines):
    """[(train, where it is)] for every workday train that stops in okres Svitavy; stops the build on an undecided one"""
    _, wd = base.load()
    where = {r['num']: x['L']['name'] for x in lines for _, _, rs in x['real'] for r in rs}
    tag = {n: f'{k} (built)' for k, v in BUILT.items() for n in v.split()}
    tag.update({n: f'not modelled: {k}' for k, v in NOT_HERE.items() for n in v.split()})
    out, gaps = [], []
    for r in sorted(wd, key=lambda r: (r['stops'][0]['name'], r['stops'][-1]['name'], r['stops'][0]['dep'])):
        if not OKRES & {s['name'] for s in r['stops']}:
            continue
        t = where.get(r['num']) or tag.get(r['num'])
        out.append((r, t))
        if t is None:
            gaps.append(f"{r['num']} {r['stops'][0]['name']} {base.hm(r['stops'][0]['dep'])} – {r['stops'][-1]['name']}")
    stray = set(tag) - {r['num'] for r, _ in out}
    print(f'Okres Svitavy: {len(out)} workday trains')
    if stray:
        print('  named in BUILT / NOT_HERE but not a workday train there:', ', '.join(sorted(stray)))
    if gaps:
        sys.exit('Undecided trains in okres Svitavy: ' + '; '.join(gaps))
    return out


LISTED = {
    # 261
    (SV, 'Borová u Poličky'), ('Borová u Poličky', SV), (SV, CA), (CA, SV), (SV, PO), (PO, SV),
    # 017: the Lanškroun and Zábřeh trains on the main line, and the first and last trains to Třebovice
    (CT, TR), (TR, CT), (TR, MT), (MT, TR),
    # 018: the shuttles to Vysoké Mýto město
    (CH, VM), (VM, CH),
}
NOT_MODELLED = [
    '<b>261:</b> the trains to Borová u Poličky (early, late and one at 14:13), the pair to Čachnov (Svitavy 14:02, back 16:00), the school-day pair to Polička, and the stretch on to Žďárec u Skutče (one train a day each way).',
    '<b>Česká Třebová 12:04 – Svitavy – Skuteč:</b> one train a day, one way.',
    '<b>017:</b> the first and last trains Moravská Třebová – Třebovice v Čechách, a Friday train (Moravská Třebová 12:54), and the weekend trains on to Chornice and Dzbel.',
    '<b>018:</b> Česká Třebová 14:27 – Litomyšl, one train a day.',
    '<b>260:</b> the short trains Letovice – Březová nad Svitavou, Letovice – Svitavy and Česká Třebová – Svitavy, and Letovice 6:31 – Ústí nad Orlicí.',
    '<b>Long distance at Svitavy:</b> single early and late trains to and from Praha (ČD and RegioJet), and Leo Express Praha – Brno, which starts on 1 March 2027.',
    '<b>No passenger trains:</b> Jevíčko.',
]
SHARED = {
    A_261: ['From Svitavy: S:02 261 to Skuteč, L:03 261 short to Pustá Kamenice. Into Svitavy at :57 every hour.'],
    A_017: ['Česká Třebová – Třebovice v Čechách is the main line, with the Lanškroun trains.'],
    A_018: ['Choceň :39 every hour; every third hour the train has a second unit on to Litomyšl.'],
}

if __name__ == '__main__':
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:  # the table in jr27_notes/svitavsko.md
        for r, t in inv:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t} |")
        sys.exit()
    base.run(LINES, None, LISTED, shared=SHARED, not_modelled=NOT_MODELLED)

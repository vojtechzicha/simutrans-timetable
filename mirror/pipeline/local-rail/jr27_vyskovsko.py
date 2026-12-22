"""JR2027 part: the trains of okres Vyškov for the Vyškovsko sheet (Jihomoravský kraj, 18 Dec 2026), built like jr27_svitavsko.py.

Cards: S6 (Brno – Slavkov – Kyjov – Veselí nad Moravou – Uherské Hradiště) and R56 (Brno – Kyjov – Veselí – Staré Město u Uherského
Hradiště), the CIS service 6006 the plan puts here. Both are in the owner's save (not on any sheet, so treated as built): each card
carries its change list against the save of 2 Dec 2026. No built card moves here.
Line names: CIS service 60NN = IDS JMK line S NN, as the save labels them; the Sp of service 6006 are R56 in the save.
Inventory, the save's state, through runs and checks: jr27_notes/vyskovsko.md.

JR2027, Mon–Fri 11–15 Jan 2027. okres_inventory() stops the build when a workday train that stops anywhere in okres Vyškov is on no
card of this part and not in BUILT / ELSEWHERE / NOT_HERE.

Design (checked against the planned 2027 unit rounds on vagonweb, 19 Dec 2026: both cards as they are; owner's decisions of 19 Dec 2026:
no Staré Město hop on S6, Kyjov – Veselí named only):
- S6 (Os): every 2 h, Brno hl. n. S:14, Uherské Hradiště L:35, 3 vehicles (save Os340/1: 4).
- R56 (Sp): every 2 h, Brno hl. n. L:28, Staré Město u Uherského Hradiště S:27, 3 vehicles. The save has it as two lines every 240
  (Sp340/1 to Staré Město, Sp340/2 to Bojkovice, 2 trains each); JR2027 runs one Brno – Bojkovice train a day, so the two become one
  line every 120 (3 trains instead of 4).
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402
import build_trains as BT  # noqa: E402  (read only: the save export and its check, save_check)

# JR2027 abbreviations (before the first load())
base.FULL.update({'Skalice n. Svit.': 'Skalice nad Svitavou', 'Brno-Kr. Pole': 'Brno-Královo Pole', 'Křenovice hor.n.': 'Křenovice horní nádraží',
                  'Křenovice dol.n.': 'Křenovice dolní nádraží', 'N. Město na M.': 'Nové Město na Moravě', 'Žďár n.S.': 'Žďár nad Sázavou',
                  'Březová n. Svit.': 'Březová nad Svitavou', 'Unterretzbach z': 'Unterretzbach', 'Brestovec z': 'Brestovec',
                  'Vrbovce zastávka z': 'Vrbovce zastávka', 'St. Město u U.H.': 'Staré Město u Uherského Hradiště'})
base.CATS.update({'50': 'EC', '63': 'IC', '69': 'Ex', '94': 'SC', '209': 'rj', '9003': 'LE', '9004': 'RJ', '70': 'EN'})

BH, SL, SV, KY, VE, MI, UH, SM = ('Brno hl. n.', 'Brno-Slatina', 'Slavkov u Brna', 'Kyjov', 'Veselí nad Moravou', 'Veselí nad Moravou-Milokošť',
                                  'Uherské Hradiště', 'Staré Město u Uherského Hradiště')
A_6 = 'Brno – Kyjov – Veselí nad Moravou – Uherské Hradiště'
LEAVE = {60: 'Leave up to: automatic.', 120: 'Leave up to: 30 min.', 240: 'Leave up to: 30 min.'}
BEFORE = 'stop before Brno hl. n.'
YOURS = 'timing point you have in the game'

LINES = [
    {
        'id': 'l6', 'name': 'S6', 'area': A_6, 'svc': '6006', 'inv_svcs': {'6006'}, 'every': 120, 'real_cat': 'Os',
        'rep_out': '4119', 'rep_in': '4120',
        'extra_real': {'out': ['4121']},  # Brno 16:14 runs on to Staré Město
        'wait_points': {('out', KY): YOURS, ('in', KY): YOURS, ('out', MI): YOURS, ('in', VE): YOURS, ('in', SL): BEFORE},
        'notes': [
            'Every 2 h from Brno hl. n. at S:14 and from Uherské Hradiště at L:35, all stops.',
            'Turns: 1 h 08 min at Uherské Hradiště, 26 min at Brno hl. n.',
            'The real Brno 16:14 runs on from Uherské Hradiště to Staré Město (18:46); the line ends at Uherské Hradiště like the other trains.',
            'Approximate: the Uherské Hradiště 19:35 slot has no real train (the last S6 leaves at 17:35; the Sp at 20:36 is listed).',
            'In the Uherské Hradiště stand the real unit runs to Staré Město and back twice in the afternoon (S5 14:51 / 15:05 and 16:50 / 17:03, Uherskohradišťsko): not modelled.',
            'Vehicles: ČD 842 or 843 with two trailers (vagonweb 2027).', LEAVE[120],
        ],
    },
    {
        'id': 'l56', 'name': 'S6 Sp', 'area': A_6, 'svc': '6006', 'inv_svcs': {'none: S6 has the inventory of service 6006'}, 'every': 120, 'real_cat': 'Sp', 'cat': 'Sp',
        'rep_out': '1767', 'rep_in': '1770',
        'extra_real': {'out': ['1773']},  # Brno 17:28 runs on to Bojkovice
        'wait_points': {('out', KY): YOURS, ('in', KY): YOURS, ('out', VE): YOURS, ('in', SV): BEFORE},
        'notes': [
            'Every 2 h from Brno hl. n. at L:28 and from Staré Město u Uherského Hradiště at S:27; fewer stops than S6.',
            'Turns: 1 h 01 min at Staré Město, 55 min at Brno hl. n.',
            'The real Brno 17:28 runs on to Bojkovice (once a day): in the game it ends at Staré Město like the others. The Staré Město – Bojkovice trains are S5 and Sp5 (Uherskohradišťsko).',
            'The real units also run S41 and S6 trains out of Brno between these trips (once each); the line keeps its own three trains and the 55 min at Brno.',
            'Vehicles: ČD 842 with two trailers (vagonweb 2027).', LEAVE[120],
        ],
    },
]

# the save of 2 Dec 2026 (rail_lines.tsv, rail_line_entries.tsv). state: full / part / none. save_lines: the save lines the card stands for;
# keep: the owner's depot entries, kept, with the gap to the Brno hl. n. departure the save has
STATE = {
    'l6': {'state': 'full', 'save_lines': [711], 'keep': {'Brno - odstavné nádraží': (BH, 9)},
           'extra': 'Os340/2 [S6] Brno – Nemotice and Os340/3 [S6] Kyjov – Veselí are empty placeholders (no timetable, no trains; their short trains are listed): delete them.'},
    'l56': {'state': 'full', 'save_lines': [2355], 'keep': {'Brno - odstavné nádraží': (BH, 11)},
            'extra': 'R56 is only its name in your save: in 2027 these trains are S6 too, so rename Sp340/1 [R56] to Sp340/1 [S6]. Sp340/2 [R56,Sp5] Brno – Bojkovice goes: its trains no longer run to Bojkovice in the afternoon. First send its two 843 sets to the depot (the game deletes a line only when it has no train), then delete it, its depot entry included. Vehicles: Sp340/1 runs a 750.7 with coaches, Sp340/2 an 843 set; keep Sp340/1\'s type and add one 750.7 with coaches (3 sets); Sp340/2\'s two 843 sets are spare. vagonweb 2027 plans a ČD 842 with two trailers: either type fits.'},
}
SAVE_EMPTY = {  # save lines of this okres with no trains and no timetable, and no card: what to do
    'Os340/2 [S6] Brno hl.n. - Nemotice (714)': 'no card (the Nemotice short trains are listed under Not modelled): leave it empty or delete it',
    'Os340/3 [S6] Kyjov - Veselí n/M (1905)': 'no card (the Kyjov – Veselí short trains are listed under Not modelled): leave it empty or delete it',
}


def missing_stations(x):
    """the card's stations that no save line calls at yet"""
    have = set()
    for rows in BT.SAVE_ENT.values():
        for r in rows:
            have |= BT.norms(r['stop'])
    names = [s_['name'] for t in x['legs'] if not t.get('depot') for s_ in t['stops']]
    return [n for n in dict.fromkeys(names) if BT.norm(n) not in have]


def save_notes(defs):
    """the card's in-game list: the change list of a card that stands for save lines (build_trains.save_check: the card's typed values
    against the save, stop by stop, and the trains; the owner's sidings entries at their new offset), placeholders to delete, and the
    stations no save line calls at yet. Inserted in the card's notes."""
    by, wd = base.load()
    for L in defs:
        st = STATE.get(L['id'], {})
        x = base.build_line(L, by, wd)
        txt = ''
        if st.get('save_lines'):
            card = BT.cards(base.page([x], shared={L['area']: ['-']}, not_modelled=['-']))[L['id']]
            keep = st.get('keep', {})
            names, items, _ = BT.save_check(card, st['save_lines'], {k: '-' for k in keep})
            for k, (stop, gap) in keep.items():
                e_ = next(e for e in x['entries'] if e['stop'] == stop)
                offs = [(o - gap) % L['every'] for o in [e_['off']] + e_['also']]
                new = str(offs[0]) + (', also at ' + ', '.join(str(o) for o in offs[1:]) if offs[1:] else '')
                for lid in st['save_lines']:
                    for r in BT.SAVE_ENT.get(str(lid), []):
                        if r['stop'].startswith(k) and r['every_min']:
                            old = r['offset_min'] + (f", also at {', '.join(r['also_at_min'].split(','))}" if r['also_at_min'] else '')
                            if (r['every_min'], old) != (str(L['every']), new):
                                items.append(f"{k} (your sidings entry, kept, {gap} min before {stop}): every {r['every_min']}, offset {old} → every {L['every']}, offset {new}")
            txt = f'In the save as {names}. To type: ' + ('; '.join(items) if items else 'nothing') + '.'
        if st.get('extra'):
            txt = (txt + ' ' + st['extra']).strip()
        if st.get('build'):
            miss = missing_stations(x)
            if miss:
                txt = (txt + ' Not in the game yet: no save line calls at ' + ', '.join(miss) + '. Build them.').strip()
        if txt:
            L['notes'].insert(-2, txt)
            st['change_list'] = txt


# --- every workday train that stops in okres Vyškov ---------------------------------------------------------------------
OKRES = {'Vyškov na Moravě', 'Hoštice-Heroltice', 'Ivanovice na Hané', 'Chvalkovice na Hané', 'Luleč', 'Rousínov', 'Holubice', 'Křenovice horní nádraží',
         'Křenovice dolní nádraží', 'Zbýšov', 'Hostěrádky-Rešov', SV, 'Křižanovice', 'Bučovice', 'Marefy', 'Nevojice', 'Nesovice', 'Brankovice', 'Nemotice'}
BUILT = {}
ELSEWHERE = {
    'S2 Letovice / Skalice / Rájec – Brno – Křenovice / Holubice / Vyškov (Blanensko · Boskovicko)':
        '4000 4002 4004 4006 4008 4010 4016 4017 4701 4702 4705 4706 4709 4713 4717 4719 4720 4721 4723 4724 4725 4727 4728 4731 4732 4735 4736 '
        '4739 4740 4743 4744 4747 4748 4751 4752 4755',
    'R8 Brno – Vyškov – Přerov – Bohumín (Trains long distance: ld-r8; Přerovsko)':
        '1100 1101 1102 1103 1104 1105 1106 1107 1108 1109 1110 1111 1112 1113 1114 1115 1116 1117 1118 1119 1120 1121 1122 1123 1125 1126 1127 '
        '1128 1129 1132 1133',
    'R12 Brno – Vyškov – Olomouc – Šumperk (Zábřežsko · Mohelnicko, not designed yet)': '901 902 903 904 905 906 907 908 909 910 911 912 913 914 915 916',
    'S71 / M2 Vyškov – Nezamyslice – Kojetín – Přerov, every 2 h, through trains ordered by Olomoucký kraj (Olomoucko: M2 Vyškov, M2 Nezamyslice and their Not modelled list)':
        '3867 3868 3869 23812 23816 23821 23822 23825 23826 23829 23830 23834 23835 23839 23842 23845 23881',
}
NOT_HERE = {
    'S6: short trains Brno – Nemotice / Nesovice / Šlapanice and back, and Brno – Kyjov (all their stops are on S6)':
        '4140 4142 4144 4145 4146 4147 4148 4149 4150 4152 4153 4155 4157 4159 4104',
    'S6 and S6 Sp: early and late trains from and to Veselí nad Moravou, Uherské Hradiště and Bojkovice outside the 2-hour patterns':
        '4102 4103 4106 4108 4110 4125 1758 1760 1762 1777 1778',
    'S71 Vyškov – Nezamyslice, early and late (Os 3870, 3876, 3877)': '3870 3876 3877',
}


def okres_inventory(lines, okres=OKRES, name='Vyškov'):
    """[(train, where it is)] for every workday train that stops in the okres; stops the build on an undecided one"""
    _, wd = base.load()
    have = {s['name'] for r in wd for s in r['stops']}
    assert okres <= have, ('OKRES names not in the data', sorted(okres - have))
    where = {}
    for x in lines:  # a full line before its built part
        for _, _, rs in x['real']:
            for r in rs:
                where.setdefault(r['num'], x['L']['name'])
    tag = {n: f'{k} (built)' for k, v in BUILT.items() for n in v.split()}
    tag.update({n: k for k, v in ELSEWHERE.items() for n in v.split()})
    tag.update({n: f'not modelled: {k}' for k, v in NOT_HERE.items() for n in v.split()})
    twice = sorted(set(where) & set(tag))
    out, gaps = [], []
    for r in sorted(wd, key=lambda r: (r['stops'][0]['name'], r['stops'][-1]['name'], r['stops'][0]['dep'])):
        if not okres & {s['name'] for s in r['stops']}:
            continue
        t = where.get(r['num']) or tag.get(r['num'])
        out.append((r, t))
        if t is None:
            gaps.append(f"{r['num']} {r['stops'][0]['name']} {base.hm(r['stops'][0]['dep'])} – {r['stops'][-1]['name']}")
    stray = set(tag) - {r['num'] for r, _ in out}
    print(f'Okres {name}: {len(out)} workday trains')
    if twice:
        print('  on a card here and also named in BUILT / ELSEWHERE / NOT_HERE:', ', '.join(twice))
    if stray:
        print('  named in BUILT / ELSEWHERE / NOT_HERE but not a workday train there:', ', '.join(sorted(stray, key=int)))
    if gaps:
        sys.exit(f'Undecided trains in okres {name}: ' + '; '.join(gaps))
    return out


def both(*pairs):
    return {p for a, b in pairs for p in ((a, b), (b, a))}


LISTED = both(
    # S6 / R56: short trains, trains that start or end at Veselí nad Moravou or Uherské Hradiště outside the patterns
    (BH, 'Nemotice'), (BH, 'Nesovice'), (BH, 'Šlapanice'), (BH, KY), (BH, VE), (BH, UH), (SM, VE), (VE, UH), (KY, VE),
    ('Brno-Židenice', 'Nemotice'), ('Brno-Židenice', 'Šlapanice'), (KY, UH), ('Brno-Černovice', UH),
    # the same trains where they run via Brno-Židenice (no S6 or R56 stop): their runs here start or end at Brno-Slatina
    (SL, 'Nemotice'), (SL, 'Šlapanice'), (SL, KY), (SL, UH), (SL, 'Nesovice'), ('Kunovice zastávka', VE), ('Kunovice zastávka', BH),
    # S61 Moravský Písek – Veselí nad Moravou (Břeclavsko · Hodonínsko), once a day
    (VE, 'Bzenec'),
)
NOT_MODELLED = [
    '<b>S6:</b> the short trains Brno hl. n. – Nemotice (12:49, 13:43, 14:43, 17:41) and back Nemotice – Brno-Židenice (14:12, 15:12, 16:08, 17:09), Brno – Nesovice (18:43, 23:05), Brno – Kyjov (16:41), Brno – Šlapanice and the morning Nesovice, Kyjov and Šlapanice trains to Brno: all their stops are on S6.',
    '<b>S6 Kyjov – Veselí nad Moravou:</b> the short trains Kyjov 15:04, 16:04, 17:07 and Veselí 12:25, 15:26, 16:34, 18:25 (a ČD 810 of their own at uneven times; all stops on S6), and the once-a-day Kyjov 13:04 – Strážnice and Strážnice 14:19 – Kyjov.',
    '<b>S6 and S6 Sp:</b> the early and late trains to and from Veselí nad Moravou and Uherské Hradiště outside the 2-hour patterns, the Sp Uherské Hradiště 5:33 and 20:36 – Brno, and the once-a-day Sp Bojkovice město 5:50 – Brno and Brno 17:28 – Bojkovice (in the game it ends at Staré Město).',
    '<b>S71 / M2 Vyškov – Nezamyslice – Kojetín – Přerov:</b> every 2 h all afternoon (Vyškov L:03, Přerov L:52), through trains ordered by Olomoucký kraj (numbered S71 one way, M2 the other): on Přerovsko as M2 Vyškov; your Os290/1 [M2, S71] runs them. Three more early trains run Vyškov – Nezamyslice only.',
    '<b>R12 Brno – Vyškov – Olomouc – Šumperk:</b> in the save already (3 trains); on Zábřežsko · Mohelnicko.',
]
SHARED = {
    A_6: ['From Brno hl. n. every 2 h: S6 at S:14 to Uherské Hradiště, S6 Sp at L:28 to Staré Město. Back: S6 from Uherské Hradiště at L:35, S6 Sp from Staré Město at S:27.',
          'Uherské Hradiště – Staré Město and Veselí nad Moravou are shared with the Uherskohradišťsko lines (S5, Sp5, S6 Uherské Hradiště) and Břeclavsko · Hodonínsko (S9, S91).'],
}

if __name__ == '__main__':
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:  # the table in jr27_notes/vyskovsko.md
        for r, t in inv:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t} |")
        sys.exit()
    save_notes(LINES)
    for k, v in STATE.items():
        if v.get('change_list'):
            print('CHANGE', k, v['change_list'])
    base.run(LINES, None, LISTED, along=True, shared=SHARED, not_modelled=NOT_MODELLED)

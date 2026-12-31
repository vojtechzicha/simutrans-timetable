"""JR2027 part: the trains of okres Znojmo for the Znojemsko sheet (Jihomoravský kraj, 18 Dec 2026), built like jr27_svitavsko.py.

New cards: S81 (Znojmo – Moravské Budějovice – Okříšky), S81 Moravské Budějovice (the short trains, added 28 Dec 2026), S82 (Znojmo – Šatov – Retz). No built card moves here.
Line names: CIS service 60NN = IDS JMK S NN, as the save labels its JMK lines ([S2] = 6002, [S41] = 6041 ...).
Inventory, the save's state, through runs and checks: jr27_notes/znojemsko.md.

JR2027, Mon–Fri 11–15 Jan 2027. okres_inventory() stops the build when a workday train that stops anywhere in okres Znojmo is on
no card of this part and not in BUILT / ELSEWHERE / NOT_HERE.

None of the two lines' track is in the save of 2 Dec 2026 (no save line calls at any station of okres Znojmo): full lines only.
Design:
- S81: every 2 h, Znojmo L:38, Okříšky L:02 (real 4-min turn at Okříšky), crossing at Šumná (:59 / :00). 2 vehicles.
- S81 Moravské Budějovice: every 4 h, Znojmo 14:38, back 16:38, 1 vehicle (owner's rule of 19 Dec 2026: real frequency). Real 12:00 – 20:00 at Šumná 13 with the Sp, S81 alone 8,
  with it 12. Every 2 h would take 2 vehicles and give 16.
- S82: every 2 h, Znojmo S:57, Retz S:17. The extra peak pair (Znojmo 15:57, Retz 15:17) is listed. 1 vehicle.
Checked against the planned 2027 unit rounds on vagonweb (19 Dec 2026; owner's decisions of 19 Dec 2026): S81 as it is, 2 trains; the
Moravské Budějovice short trains (worked by the Okříšky units in their Znojmo stand) are two out and one back: one pair is a card since 28 Dec 2026. S82 has no 2027 page yet (timetable fit only; its 2026 trains 2222 – 2265 are ÖBB REX3 with a Wiesel set).
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402
import build_trains as BT  # noqa: E402  (read only: the save export, for the stations no save line calls at)

# JR2027 abbreviations (before the first load())
base.FULL.update({'Skalice n. Svit.': 'Skalice nad Svitavou', 'Brno-Kr. Pole': 'Brno-Královo Pole', 'Křenovice hor.n.': 'Křenovice horní nádraží',
                  'Křenovice dol.n.': 'Křenovice dolní nádraží', 'N. Město na M.': 'Nové Město na Moravě', 'Žďár n.S.': 'Žďár nad Sázavou',
                  'Březová n. Svit.': 'Březová nad Svitavou', 'Unterretzbach z': 'Unterretzbach', 'Brestovec z': 'Brestovec',
                  'Vrbovce zastávka z': 'Vrbovce zastávka', 'St. Město u U.H.': 'Staré Město u Uherského Hradiště'})
base.CATS.update({'50': 'EC', '63': 'IC', '69': 'Ex', '94': 'SC', '209': 'rj', '9003': 'LE', '9004': 'RJ', '70': 'EN'})

ZN, ZNN, SU, GM, MB, OK = 'Znojmo', 'Znojmo nemocnice', 'Šumná', 'Grešlové Mýto', 'Moravské Budějovice', 'Okříšky'
SA, UR, RE, NS = 'Šatov', 'Unterretzbach', 'Retz', 'Znojmo-Nový Šaldorf'
A_81, A_82 = 'Znojmo – Moravské Budějovice – Okříšky', 'Znojmo – Retz'
LEAVE = {60: 'Leave up to: automatic.', 120: 'Leave up to: 30 min.', 240: 'Leave up to: 30 min.'}

LINES = [
    {
        'id': 'l81', 'name': 'S81', 'area': A_81, 'svc': ['6081', None], 'inv_svcs': {'6081', None}, 'every': 120,
        'rep_out': '24818', 'rep_in': '24823', 'turns': [4, 10],  # Okříšky: in :58, out :02 (real)
        'wait_points': {('out', SU): 'crossing with the train to Znojmo', ('in', SU): 'crossing with the train to Okříšky'},
        'notes': [
            'Every 2 h from Znojmo at L:38 and from Okříšky at L:02.',
            'Single track: the two trains cross at Šumná (:59 – :00), so Šumná is timed both ways and needs two tracks.',
            'Turns: 4 min at Okříšky (in :58, out :02, the real minutes), 1 h 16 min at Znojmo.',
            'S81 Moravské Budějovice adds a train every 4 h as far as Moravské Budějovice.',
            'Okříšky is in okres Třebíč (Kraj Vysočina), on the Brno – Jihlava line.',
            'Vehicles: ČD 814 RegioNova, one unit (914 + 814; vagonweb 2027).', LEAVE[120],
        ],
    },
    {
        'id': 'l81b', 'name': 'S81 Moravské Budějovice', 'area': A_81, 'svc': ['6081', None], 'inv_svcs': {'none: S81 has the inventory of service 6081'}, 'every': 240,
        'rep_out': '24834', 'rep_in': '24837', 'terminal': [ZN, MB],
        'wait_points': {},
        'notes': [
            'Every 4 h from Znojmo at 14:38, 18:38 and so on, and from Moravské Budějovice at 12:38, 16:38 and so on. With S81 it gives Znojmo – Moravské Budějovice as many trains as in reality.',
            'The real 14:38 and the 16:38 back are exact. The other real short train, Znojmo 16:38, stays at Moravské Budějovice for the night and has no slot.',
            'Single track: it meets no train on the way. At Moravské Budějovice it stands 1 h 17 min while S81 passes both ways, so it needs a second track there.',
            'Turns: 1 h 17 min at Moravské Budějovice, 1 h 16 min at Znojmo.',
            'Vehicles: ČD 814 RegioNova, one unit (914 + 814), as S81.', LEAVE[240],
        ],
    },
    {
        'id': 'l82', 'name': 'S82', 'area': A_82, 'svc': ['6082', None], 'inv_svcs': {'6082', None}, 'every': 120,
        'rep_out': '2249', 'rep_in': '2238',
        'wait_points': {},
        'notes': [
            'Every 2 h from Znojmo at S:57 and from Retz at S:17. The real Znojmo 15:57 and Retz 15:17 (hourly for one hour) have no slot.',
            'Turns: 1 h 03 min at Retz, 21 min at Znojmo. In the hour with two trains the real ones turn at Retz in 3 min (in 15:14, out 15:17; in 16:14, out 16:17); the line waits for the next S:17.',
            'Retz and Unterretzbach are in Austria; the data ends at Retz (the real trains run on to Wien). If you do not build them, end the line at Šatov.',
            'Znojmo-Nový Šaldorf is served towards Znojmo only.',
            'Vehicles: ÖBB double-deck Cityjet set: control car 86-33, four 26-33 cars, 1116 at the rear (vagonweb 2026).', LEAVE[120],
        ],
    },
]

# the save of 2 Dec 2026 (rail_lines.tsv, rail_line_entries.tsv): no save line calls at a station of okres Znojmo, Okříšky or Retz
STATE = {
    'l81': {'state': 'none', 'build': True},
    'l81b': {'state': 'none', 'build': True},
    'l82': {'state': 'none', 'build': True},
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


# --- every workday train that stops in okres Znojmo -------------------------------------------------------------------
OKRES = {ZN, NS, ZNN, SA, 'Dyje', 'Hodonice', 'Božice u Znojma', 'Hrušovany nad Jevišovkou-Šanov', 'Moravský Krumlov', 'Rakšice', 'Bohutice',
         'Miroslav', 'Dolenice', 'Břežany', 'Pravice', 'Citonice', 'Olbramkostel', SU, GM, 'Blížkovice'}
BUILT = {}
ELSEWHERE = {
    'S41 Brno – Moravský Krumlov – Bohutice / Miroslav / Hrušovany nad Jevišovkou (Brno-venkov; with its Not modelled list)':
        '1637 1639 1640 1641 1642 1643 1644 1645 1646 1647 1648 4406 4408 4409 4411 4416 4421 4423 4424 4425 4426 4427 4428 4429 4430 4431 '
        '4432 4433 4434 4435 4436 4437 4440 4441 4442 4443 4444 4445 4446 4447 4448 4449 4450 4451 4454 4456 4458 4480 4481',
    'S8 Břeclav – Mikulov – Hrušovany nad Jevišovkou – Znojmo (Břeclavsko · Hodonínsko)':
        '4500 4501 4502 4503 4504 4505 4506 4507 4508 4509 4510 4511 4512 4513 4514 4515 4516 4517 4518 4519 4520 4521 4522 4523 4524 4525 '
        '4526 4527 4528 4529 4530 4531 4560 4561',
}
NOT_HERE = {
    'Sp Jihlava – Znojmo, once a day each way': '1930 1933',
}


def okres_inventory(lines, okres=OKRES, name='Znojmo'):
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
    # S81: the short trains Znojmo – Moravské Budějovice, the Sp Jihlava – Znojmo
    (ZN, MB), (ZN, OK), (ZNN, OK), (ZNN, MB), (MB, OK),
    # S82: nothing else
)
NOT_MODELLED = [
    '<b>S81:</b> the trains Moravské Budějovice – Okříšky (one a day each way, in okres Třebíč).',
    '<b>Sp Jihlava – Znojmo:</b> Znojmo 4:52 – Jihlava and Jihlava 17:34 – Znojmo, once a day each way. It is the second unit of 227 Sp to and from Havlíčkův Brod and parts or joins at Jihlava (Jihlavsko, Trains to check).',
    '<b>Other trains in okres Znojmo:</b> S8 Břeclav – Znojmo (Břeclavsko · Hodonínsko) and S41 Brno – Moravský Krumlov – Hrušovany nad Jevišovkou (Brno-venkov).',
]
SHARED = {
    A_81: ['From Znojmo every 2 h at L:38 to Okříšky, every 4 h at 14:38 to Moravské Budějovice; at Okříšky the trains meet the Brno – Jihlava line.'],
    A_82: ['From Znojmo every 2 h at S:57 to Retz. S8 from Břeclav also ends at Znojmo.'],
}

if __name__ == '__main__':
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:  # the table in jr27_notes/znojemsko.md
        for r, t in inv:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t} |")
        sys.exit()
    save_notes(LINES)
    for k, v in STATE.items():
        if v.get('change_list'):
            print('CHANGE', k, v['change_list'])
    base.run(LINES, None, LISTED, shared=SHARED, not_modelled=NOT_MODELLED)

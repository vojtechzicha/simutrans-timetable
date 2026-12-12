"""JR2027 part: the trains of okres Chrudim for the Chrudimsko sheet (11 Dec 2026), built like jr27_svitavsko.py.

New cards: 238 Skuteč (Os Pardubice centrum – Chrudim – Skuteč), 238 Sp (Pardubice centrum – Chrudim – Hlinsko – Havlíčkův Brod),
016 (Chrudim – Moravany). No built card moves here. Inventory, the save's state and checks: jr27_notes/chrudimsko.md.

JR2027, Mon–Fri 11–15 Jan 2027. okres_inventory() stops the build when a workday train that stops anywhere in okres Chrudim is on no
card of this part and not in ELSEWHERE / NOT_HERE.

Design:
- 238 Skuteč: hourly in the afternoon (Pardubice centrum :20, Skuteč :27); real 5-min turn at Skuteč. 3 vehicles.
- 238 Sp: hourly (Pardubice centrum :54, Havlíčkův Brod :10). 5 vehicles. The Os Pardubice – Havlíčkův Brod / Hlinsko run in the
  morning and evening only; the Sp slots cover them.
- 016: every 2 h (Chrudim S:23, Moravany L:05), 1 vehicle.
The save has the 238 track from Pardubice hl. n. to Medlešice (Os238/1, an empty placeholder) and no Pardubice centrum: 238 Skuteč
gets a Full line and a Built part (Pardubice hl. n. – Medlešice). The Sp stops at no built station beyond Pardubice-Rosice, so it has
no Built part.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({'Řečany n.L.': 'Řečany nad Labem', 'Záboří n.L.': 'Záboří nad Labem', 'Pardubice-Rosice n.L.': 'Pardubice-Rosice nad Labem',
                  'Hradec Král. hl. n.': 'Hradec Králové hl. n.', 'Hlinsko v Č.': 'Hlinsko v Čechách', 'Ždírec n.D.': 'Ždírec nad Doubravou',
                  'Březová n. Svit.': 'Březová nad Svitavou'})
base.CATS.update({'50': 'EC', '63': 'IC', '69': 'Ex', '94': 'SC', '209': 'rj', '9003': 'LE', '9004': 'RJ', '70': 'EN'})

PC, PH, RO, ME = 'Pardubice centrum', 'Pardubice hl. n.', 'Pardubice-Rosice nad Labem', 'Medlešice'
CH, CR, ZD, SK, HL, HB = 'Chrudim', 'Chrast u Chrudimi', 'Žďárec u Skutče', 'Skuteč', 'Hlinsko v Čechách', 'Havlíčkův Brod'
MO = 'Moravany'
A_238, A_016 = 'Pardubice – Chrudim – Skuteč / Havlíčkův Brod', 'Chrudim – Moravany'
LEAVE = {60: 'Leave up to: automatic.', 120: 'Leave up to: 30 min.'}
_b, _w = base.load()
SKUTEC = {d: [r['num'] for r in _w if base.cat_of(r, {}) == 'Os' and (r['stops'][0]['name'], r['stops'][-1]['name']) == e]
          for d, e in (('out', (PC, SK)), ('in', (SK, PC)))}  # the real trains of 238 Skuteč, for its built part

LINES = [
    {
        'id': 'l238s', 'name': '238 Skuteč', 'area': A_238, 'svc': None, 'every': 60, 'real_cat': 'Os',
        'rep_out': '5341', 'rep_in': '5342', 'min_turn': 4,  # Skuteč: in :22, out :27
        'wait_points': {('out', CH): 'crossing with 238 Sp to Pardubice', ('out', CR): 'crossing with the train to Pardubice',
                        ('out', ZD): 'crossing with 238 Sp to Pardubice',
                        ('in', CR): 'crossing with the train to Skuteč', ('in', CH): 'crossing with 238 Sp to Havlíčkův Brod'},
        'notes': ['Every hour from Pardubice centrum at :20 and from Skuteč at :27 (the real trains leave Skuteč at :27 or :30 and all leave Chrast u Chrudimi at :00).',
                  'Single track from Pardubice-Rosice nad Labem. Going out it crosses 238 Sp at Chrudim and Žďárec u Skutče and the train back at Chrast u Chrudimi. Going back it waits 10 min at Chrast u Chrudimi, crosses 238 Sp at Chrudim, and waits 2 min at Cejřov hláska (between Vrbatův Kostelec and Prosetín, no passenger stop) for 238 Sp going out: that passing loop must be built.',
                  'Turns: 5 min at Skuteč, 41 min at Pardubice centrum.',
                  'Pardubice centrum is not in the save: it is 2 min beyond Pardubice hl. n.',
                  'Vehicles: ČD 847 RegioFox, one unit.', LEAVE[60]],
    },
    {
        'id': 'l238s-built', 'name': '238 Skuteč (built part)', 'area': A_238, 'svc': 'none', 'every': 60,
        'legs': [{'cut': ('5341', PH, ME)}, {'cut': ('5342', ME, PH)}], 'cut_at': [PH, ME], 'extra_real': SKUTEC,
        'temporary': 'built part', 'same_vehicles_as': '238 Skuteč', 'inv_svcs': {'built part: the full line has the inventory'},
        'wait_points': {},
        'notes': ['The part the save has now: Pardubice hl. n. – Medlešice (Os238/1, no trains yet). Every hour on the real minutes of 238 Skuteč.',
                  'It waits 40 min at Medlešice and 49 min at Pardubice hl. n., so 2 trains for a 15-min run. Build it only if you want the three stations served before the line goes on to Chrudim.',
                  'Vehicles: ČD 847 RegioFox, one unit.', LEAVE[60]],
    },
    {
        'id': 'l238sp', 'name': '238 Sp', 'area': A_238, 'svc': None, 'every': 60, 'real_cat': 'Sp',
        'rep_out': '2811', 'rep_in': '2814',
        'wait_points': {('out', CH): 'crossing with 238 Skuteč to Pardubice', ('out', CR): 'crossing with the train to Pardubice',
                        ('out', 'Chotěboř'): 'crossing with the train to Pardubice',
                        ('in', 'Chotěboř'): 'crossing with the train to Havlíčkův Brod', ('in', HL): 'crossing with the train to Havlíčkův Brod',
                        ('in', CR): 'crossing with the train to Havlíčkův Brod',
                        ('in', ZD): 'crossing with 238 Skuteč to Skuteč', ('in', CH): 'crossing with 238 Skuteč to Skuteč'},
        'notes': ['Every hour from Pardubice centrum at :54 and from Havlíčkův Brod at :10.',
                  'Single track: the Sp trains cross each other at Chrast u Chrudimi, Hlinsko v Čechách (6 min going out, 3 min going back) and Chotěboř, and 238 Skuteč at Chrudim, Žďárec u Skutče and the Cejřov hláska passing loop (no stop).',
                  'Turns: 20 min at Havlíčkův Brod, 47 min at Pardubice centrum.',
                  'The Os Pardubice – Havlíčkův Brod and Pardubice – Hlinsko v Čechách run in the morning and evening, outside these hours.',
                  'Pardubice centrum is not in the save. The save has this track to Medlešice only, where the Sp does not stop, so it has no built part.',
                  'Vehicles: type not known yet.', LEAVE[60]],
    },
    {
        'id': 'l016', 'name': '016', 'area': A_016, 'svc': None, 'every': 120,
        'rep_out': '25050', 'rep_in': '25051',
        'wait_points': {},
        'notes': ['Every 2 h from Chrudim at S:23 and from Moravany at L:05.',
                  'Turns: 11 min at Moravany, 47 min at Chrudim. One train, as in reality.',
                  'At Moravany the 016 Holice train (Pardubicko) stands at the same time (in :54, out :04).',
                  'Vehicles: ČD 814 Regionova, one unit.', LEAVE[120]],
    },
]

STATE = {
    'l238s': {'state': 'part', 'stations': [PH, RO, 'Pardubice závodiště', 'Staré Jesenčany', ME], 'save_line': 615},
    'l238sp': {'state': 'part', 'stations': [PH, RO], 'save_line': 615, 'built_part': None},
    'l016': {'state': 'none', 'stations': [MO], 'save_line': None},
}

# --- every workday train that stops in okres Chrudim -------------------------------------------------------------
OKRES = {ME, 'Chrudim zastávka', CH, 'Chrudim město', 'Tuněchody', 'Úhřetice', 'Vejvanovice', 'Hrochův Týnec', 'Bořice',
         'Heřmanův Městec', 'Slatiňany', 'Orel', 'Zaječice', CR, 'Horka u Chrudimi', 'Vrbatův Kostelec', 'Prosetín',
         ZD, SK, 'Předhradí', 'Krouna zastávka', 'Krouna', 'Čachnov', 'Pokřikov', 'Vojtěchov', 'Holetín', HL, 'Vítanov',
         'Třemošnice', 'Závratec', 'Žlebské Chvalovice', 'Ronov nad Doubravou zastávka', 'Ronov nad Doubravou'}
BUILT = {}
ELSEWHERE = {
    '015 Přelouč – Heřmanův Městec (Pardubicko)': '25000 25001 25002 25003 25004 25005 25006 25007 25010 25011 25012 25013 25014 25015 25018 25019 '
        '25020 25021 25024 25025 25026 25029 25030 25033 25034 25063',
    '261 Svitavy – Polička – Skuteč (Svitavsko: l261, and its Not modelled list)': '15300 15301 15302 15303 15304 15305 15306 15307 15308 15309 15310 15311',
    'Čáslav – Třemošnice (PID line 1027; Kutnohorsko in the plan)': '15900 15901 15902 15903 15904 15906 15907 15908 15909 15910 15912 15913 15914 '
        '15915 15917 15920 15921 15927 15928 15931 15932 15933',
    'Havlíčkův Brod – Hlinsko v Čechách (Havlíčkobrodsko, not designed yet)': '5380 5381 5382 5383 5384 5386 5387 5389',
}
NOT_HERE = {
    '238: Os Pardubice – Havlíčkův Brod and Pardubice – Hlinsko v Čechách, morning and evening (the Sp slots cover them)':
        '5300 5302 5303 5304 5305 5306 5307 5308 5309 5314 5316 5317 5319 5320 5321 5323 5324',
    '238: short trains Pardubice – Chrudim / Slatiňany and Žďárec u Skutče – Pardubice': '5330 5333 5350 5351 5352 5353 5354 5355 5356 5357 5358 5359 5361 5362 5370 5371 5372',
    '016: the through pair Chrudim – Moravany – Holice, early morning': '25042 25043',
    'one train a day Skuteč – Žďárec u Skutče': '15370',
}


def okres_inventory(lines, okres=OKRES, name='Chrudim'):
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
    # 238: the Sp and the Os to Havlíčkův Brod / Hlinsko share Pardubice centrum – Žďárec u Skutče with 238 Skuteč;
    # the short trains end at Chrudim or Slatiňany; 261 (Svitavsko) runs Skuteč – Žďárec u Skutče
    (PC, ZD), (PC, CH), (PC, 'Slatiňany'), (PH, CH), (ZD, PC), (SK, ZD), (PC, RO), (PH, RO),
    # 238 Sp: the Os Havlíčkův Brod – Pardubice / Hlinsko, and Havlíčkův Brod – Hlinsko (Havlíčkobrodsko)
    (HB, ZD), (HB, HL), (ZD, HL), (CH, 'Slatiňany'),
    # the Sp Trutnov – Pardubice (Trutnovsko) on Pardubice hl. n. – Pardubice centrum
    (PH, PC),
)
NOT_MODELLED = [
    '<b>238:</b> the Os Pardubice – Havlíčkův Brod and Pardubice – Hlinsko v Čechách (morning and evening), the short trains Pardubice – Chrudim and Pardubice – Slatiňany, and Žďárec u Skutče 4:00 – Pardubice.',
    '<b>016:</b> the early through pair Chrudim 6:23 – Moravany – Holice and Holice 6:42 – Moravany – Chrudim.',
    '<b>Skuteč – Žďárec u Skutče:</b> one train a day.',
    '<b>Havlíčkův Brod – Hlinsko v Čechách:</b> on the Havlíčkobrodsko sheet. <b>Čáslav – Třemošnice:</b> on the Kutnohorsko sheet.',
]
SHARED = {
    A_238: ['From Pardubice centrum every hour: :20 238 Skuteč, :54 238 Sp. Back into Pardubice centrum at :39 and :07.',
            'At Skuteč 238 Skuteč meets 261 from Svitavy (Svitavsko).'],
    A_016: ['Moravany is on the 010 line and is where 016 Holice (Pardubicko) starts.'],
}

if __name__ == '__main__':
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:  # the table in jr27_notes/chrudimsko.md
        for r, t in inv:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t} |")
        sys.exit()
    base.run(LINES, None, LISTED, shared=SHARED, not_modelled=NOT_MODELLED)

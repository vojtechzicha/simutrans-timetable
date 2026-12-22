"""JR2027 part: the trains of okres Chrudim for the Chrudimsko sheet (11 Dec 2026, reviewed 22 Dec 2026).

Cards: 238 (one circuit Pardubice centrum – Skuteč – Pardubice centrum – Havlíčkův Brod – Pardubice centrum, Os and Sp in turn; until 15 Dec 2026 two
lines, 238 Skuteč and 238 Sp), 016 (Chrudim – Moravany). No built card moves here. Inventory, the save's state and checks: jr27_notes/chrudimsko.md.

JR2027, Mon–Fri 11–15 Jan 2027. okres_inventory() stops the build when a workday train that stops anywhere in okres Chrudim is on no
card of this part and not in ELSEWHERE / NOT_HERE.

Design:
- 238: hourly on both branches (Pardubice centrum :20 and :54), 7 h round trip, 7 vehicles. One circuit because Pardubice centrum has two tracks
  (owner, 15 Dec 2026): turns of 15 and 13 min there instead of 41 and 47. The real 847 units turn this way (vagonweb 2027: Sp 2806 → Os 5341 → 5342, Sp 2807 → 2814 → Os 5371).
- 016: every 2 h (Chrudim S:23, Moravany L:05), 1 vehicle.
The save of 22 Dec 2026 has the 238 track from Pardubice centrum to Medlešice, where it ends (Sp238/1, one train): 238 has a Full line and a Built part.
GAME: what the card says about the owner's save, and what goes on the list "In the game" (JSON: changes, sections.delete).
"""
import json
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
UV = 'the train reverses here (úvrať)'
LEAVE = {60: 'Leave up to: automatic.', 120: 'Leave up to: 30 min.'}
_b, _w = base.load()
SKUTEC = {d: [r['num'] for r in _w if base.cat_of(r, {}) == 'Os' and (r['stops'][0]['name'], r['stops'][-1]['name']) == e]
          for d, e in (('out', (PC, SK)), ('in', (SK, PC)))}  # the real trains of 238 Skuteč, for its built part

LINES = [
    {
        'id': 'l238', 'name': '238', 'area': A_238, 'svc': None, 'every': 60, 'real_cat': {'5341': 'Os', '5342': 'Os', '2811': 'Sp', '2814': 'Sp'}, 'circuit': True,
        'legs': ['5341', '5342', '2811', '2814'],
        'turns': [4, 5, 5, 5],  # Skuteč in :22, out :27; Pardubice centrum :39 - :54 and :07 - :20
        'wait_points': {('5341', CH): 'crossing with the Sp to Pardubice', ('5341', CR): 'crossing with the Os to Pardubice',
                        ('5341', ZD): 'crossing with the Sp to Pardubice',
                        ('5342', CR): 'crossing with the Os to Skuteč', ('5342', CH): 'crossing with the Sp to Havlíčkův Brod',
                        ('2811', CH): 'crossing with the Os to Pardubice', ('2811', CR): 'crossing with the Sp to Pardubice',
                        ('2811', 'Chotěboř'): 'crossing with the Sp to Pardubice',
                        ('2814', 'Chotěboř'): 'crossing with the Sp to Havlíčkův Brod', ('2814', HL): 'crossing with the Sp to Havlíčkův Brod',
                        ('2814', CR): 'crossing with the Sp to Havlíčkův Brod',
                        ('2814', ZD): 'crossing with the Os to Skuteč', ('2814', CH): 'crossing with the Os to Skuteč',
                        ('5341', RO): UV, ('5342', RO): UV, ('2811', RO): UV, ('2814', RO): UV},
        'notes': ['One line, two round trips in turn: Pardubice centrum – Skuteč and back (Os), then Pardubice centrum – Havlíčkův Brod and back (Sp). Pardubice centrum is in the schedule twice: :20 to Skuteč, :54 to Havlíčkův Brod, each every hour.',
                  'So the trains stand at Pardubice centrum only 15 and 13 min and share one of its two tracks with 031 Jaroměř and R14. As two lines they would wait 41 and 47 min and need 8 trains.',
                  'Every hour from Skuteč at :27 (the real trains leave at :27 or :30, and all leave Chrast u Chrudimi at :00) and from Havlíčkův Brod at :10.',
                  'Single track from Pardubice-Rosice nad Labem, with crossings at Chrudim, Chrast u Chrudimi, Žďárec u Skutče, Hlinsko v Čechách and Chotěboř. The Os from Skuteč waits 10 min at Chrast u Chrudimi, and 2 min at Cejřov hláska (between Vrbatův Kostelec and Prosetín, no passenger stop) for the Sp to Havlíčkův Brod: that passing loop must be built. Chrudim needs a third track for the 016 train.',
                  'Every train reverses at Pardubice-Rosice nad Labem (úvrať) and stands there 3 min, both ways.',
                  'Turns: 5 min at Skuteč, 20 min at Havlíčkův Brod, 15 and 13 min at Pardubice centrum. The real units turn the same way.',
                  'Trains meet between Pardubice hl. n. and Pardubice centrum; with one track there they wait 1 – 2 min.',
                  'Pardubice – Chrudim has 16 trains each way 12:00 – 20:00, in reality 14 out and 13 back: the short trains to Chrudim and Slatiňany run in the :20 slots.',
                  'The Os Pardubice – Havlíčkův Brod and Pardubice – Hlinsko v Čechách run mostly in the morning and evening; the Sp has their slots.',
                  'Vehicles: ČD 847 RegioFox, one unit of two cars.', LEAVE[60]],
    },
    {
        'id': 'l238-built', 'name': '238 (built part)', 'area': A_238, 'svc': 'none', 'every': 60,
        # back on the minutes of Os 5358 (the slot of the Sp to Pardubice), so one train does it and uses centrum :07 - :20 like the full line
        'legs': [{'cut': ('5341', PC, ME)}, {'cut': ('5358', ME, PC)}], 'cut_at': [ME], 'min_turn': 5, 'extra_real': {'out': SKUTEC['out'], 'in': SKUTEC['in'] + ['5356', '5358']},
        'temporary': 'built part', 'same_vehicles_as': '238', 'inv_svcs': {'built part: the full line has the inventory'},
        'wait_points': {(f'5341 {PC} – {ME}', RO): UV, (f'5358 {ME} – {PC}', RO): UV},
        'notes': ['The part the game has now: Pardubice centrum – Medlešice, where the track ends.',
                  'One train every hour: 8 min at Medlešice, 13 min at Pardubice centrum.',
                  'It stands at Pardubice centrum from :07 to :20, as in the full line, so it shares the track with 031 Jaroměř and R14.',
                  'Trains meet between Pardubice hl. n. and Pardubice centrum; with one track there they wait 1 – 2 min.',
                  'Back from Medlešice it has the minutes of the real Os at 12:47; the afternoon Os leave at :19.',
                  'Vehicles: ČD 847 RegioFox, one unit of two cars, as in the save.', LEAVE[60]],
    },
    {
        'id': 'l016', 'name': '016', 'area': A_016, 'svc': None, 'every': 120,
        'rep_out': '25050', 'rep_in': '25051',
        'wait_points': {},
        'notes': ['Every 2 h from Chrudim at S:23 and from Moravany at L:05.',
                  'Turns: 11 min at Moravany, 47 min at Chrudim. One train, as in reality.',
                  'At Chrudim it stands L:36 – S:23 while two 238 trains cross there, so Chrudim needs three tracks.',
                  'At Moravany the 016 Holice train (Pardubicko) stands at the same time (in :54, out :04), so Moravany needs a track for each.',
                  'Vehicles: ČD 814 RegioNova, one unit: 814 + 914.', LEAVE[120]],
    },
]

STATE = {  # the save of 22 Dec 2026: the 238 track ends 4 tiles after Medlešice
    'l238': {'state': 'part', 'stations': [PC, PH, RO, 'Pardubice závodiště', 'Staré Jesenčany', ME], 'save_line': 614},
    'l016': {'state': 'none', 'stations': [MO, 'Tuněchody'], 'save_line': 655},  # Tuněchody: a loose piece of 35 tiles
}
GAME = {
    'l238-built': 'In your save: Sp238/1 Pardubice centrum - Havlíčkův Brod (1 train). Nothing to type. When the track reaches Skuteč and Havlíčkův Brod, type the full line into it.',
    'l016': 'Not in your save. Os016/1 is an empty line for it. The track ends 27 tiles after the platforms of Moravany, and the piece with Tuněchody is not joined to it.',
}
DELETE = {615: 'Os238/1 Pardubice hl.n. - Žďárec u Skutče has no trains, and 238 is one line (Sp238/1): delete it.',
          1518: 'Os238/2 Hlinsko v/Č - Havlíčkův Brod is empty, and 238 is one line (Sp238/1): delete it.'}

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
    'Čáslav – Třemošnice (PID line 1027; on Kutnohorsko as S27)': '15900 15901 15902 15903 15904 15906 15907 15908 15909 15910 15912 15913 15914 '
        '15915 15917 15920 15921 15927 15928 15931 15932 15933',
    'Havlíčkův Brod – Hlinsko v Čechách, short trains (named here and on Havlíčkobrodsko)': '5380 5381 5382 5383 5384 5386 5387 5389',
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
    # 238: the morning and evening Os Pardubice – Havlíčkův Brod / Hlinsko, and Havlíčkův Brod – Hlinsko (Havlíčkobrodsko)
    (PC, HB), (PC, HL),
    (HB, ZD), (HB, HL), (ZD, HL), (CH, 'Slatiňany'),
    # the Sp Trutnov – Pardubice (Trutnovsko) on Pardubice hl. n. – Pardubice centrum
    (PH, PC),
)
NOT_MODELLED = [
    '<b>238:</b> the short trains Pardubice – Chrudim and Pardubice – Slatiňany, the Os Pardubice – Havlíčkův Brod and Pardubice – Hlinsko v Čechách (mostly morning and evening) and Žďárec u Skutče 4:00 – Pardubice; the hourly Os and Sp have their slots. Fridays only: Pardubice hl. n. 13:35, 14:35, 15:35 and 16:35 – Chrudim; Chrudim 14:06, 15:06, 16:06 and 17:06 – Pardubice hl. n.; Žďárec u Skutče 20:58 – Skuteč and back 21:22.',
    '<b>016:</b> Chrudim 6:23 – Moravany – Holice and Holice 6:42 – Moravany – Chrudim, one through train a day each way.',
    '<b>Skuteč 18:30 – Žďárec u Skutče:</b> one train a day; 238 runs there every hour.',
    '<b>Havlíčkův Brod – Hlinsko v Čechách:</b> four short trains a day each way; the 238 Sp have their slots. <b>Čáslav – Třemošnice (S27):</b> on the Kutnohorsko sheet.',
]
SHARED = {
    A_238: ['From Pardubice centrum every hour: :20 to Skuteč (Os), :54 to Havlíčkův Brod (Sp). Back into Pardubice centrum at :39 and :07.',
            'At Skuteč the Os meets 261 from Svitavy (Svitavsko).'],
    A_016: ['Moravany is on the 010 line and is where 016 Holice (Pardubicko) starts.'],
}

if __name__ == '__main__':
    for L in LINES:
        if L['id'] in GAME:
            L['notes'] = L['notes'] + [GAME[L['id']]]
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:  # the table in jr27_notes/chrudimsko.md
        for r, t in inv:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t} |")
        sys.exit()
    base.run(LINES, None, LISTED, shared=SHARED, not_modelled=NOT_MODELLED)
    if os.environ.get('RAIL_PART'):  # what the page puts under "In the game"
        d = json.load(open(os.environ['RAIL_PART'], encoding='utf-8'))
        d['sections'] = {'unmodelled': d['not_modelled_html'], 'references': [], 'delete': DELETE}
        d['changes'] = [{'id': 'chg-' + L['id'], 'line': L['name'], 'text': GAME[L['id']]} for L in LINES if 'To type' in GAME.get(L['id'], '')]
        d['gone'] = {}
        json.dump(d, open(os.environ['RAIL_PART'], 'w', encoding='utf-8'), ensure_ascii=False)

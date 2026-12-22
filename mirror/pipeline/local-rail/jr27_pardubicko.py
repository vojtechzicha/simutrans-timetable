"""JR2027 part: the trains of okres Pardubice for the Pardubicko sheet (11 Dec 2026, reviewed 22 Dec 2026).

Cards: 031 Pardubice centrum – Hradec Králové (two lines, one per stopping pattern), 015 Přelouč – Heřmanův Městec,
016 Holice (Moravany – Holice). Shown from another sheet, with its built mark: 010 (Trains PID, card l010).
Inventory, the save's state and checks: jr27_notes/pardubicko.md.

JR2027, Mon–Fri 11–15 Jan 2027. okres_inventory() stops the build when a workday train that stops anywhere in okres Pardubice
is on no card of this part and not in BUILT / ELSEWHERE / NOT_HERE.

Design:
- 031: hourly both ways (Pardubice centrum :28, Hradec Králové :04). The trains alternate which halt they skip: the even hours
  from Pardubice and the odd hours from Hradec stop at Stéblová and pass Opatovice nad Labem-Pohřebačka, the others the other
  way round. Each unit keeps its pattern (in at Hradec :55, out :04; back at Pardubice centrum :31, out :28 the next hour), so
  each pattern is its own line, every 120, 1 vehicle. Both are in the save of 22 Dec 2026 in full (Os031/1, Os031/2), so there
  is no Built part any more.
- 015: hourly, Přelouč :33, Heřmanův Městec :07; real 6-min turn at Přelouč.
- 016 Holice: hourly, Moravany :04, Holice :42.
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

PC, PH, RO, HK = 'Pardubice centrum', 'Pardubice hl. n.', 'Pardubice-Rosice nad Labem', 'Hradec Králové hl. n.'
ST, PO = 'Stéblová', 'Opatovice nad Labem-Pohřebačka'
PR, HM, MO, HO = 'Přelouč', 'Heřmanův Městec', 'Moravany', 'Holice'
A_031, A_015, A_016 = 'Pardubice – Hradec Králové', 'Přelouč – Heřmanův Městec', 'Moravany – Holice'
L031S, L031P = '031 Stéblová', '031 Pohřebačka'

_b, _w = base.load()


def _variant(halt):
    """the Os Pardubice centrum ⇄ Hradec Králové trains of one pattern: Stéblová = even hours from Pardubice centrum and odd hours
    from Hradec Králové (the afternoon trains stop at Stéblová and pass Pohřebačka); Pohřebačka = the other hours. A few early and
    late trains stop at both halts or at neither; they go by their hour."""
    def even(r):
        return (int(r['stops'][0]['dep']) // 60) % 2 == 0
    return [r['num'] for r in _w if base.cat_of(r, {}) == 'Os' and {r['stops'][0]['name'], r['stops'][-1]['name']} == {PC, HK}
            and (even(r) == (r['stops'][0]['name'] == PC)) == (halt == ST)]


V_ST, V_PO = _variant(ST), _variant(PO)
_out = lambda v: [n for n in v if _b[n]['stops'][0]['name'] == PC]  # noqa: E731
_in = lambda v: [n for n in v if _b[n]['stops'][0]['name'] == HK]  # noqa: E731
LEAVE = {60: 'Leave up to: automatic.', 120: 'Leave up to: 30 min.', 240: 'Leave up to: 30 min.'}


def line_031(lid, name, out, back, halt, other):
    v = V_ST if halt == ST else V_PO
    return {
        'id': lid, 'name': name, 'area': A_031, 'svc': 'none', 'every': 120, 'real_cat': 'Os', 'min_turn': 5,
        'legs': [out, back],
        'extra_real': {'out': _out(v), 'in': _in(v)},
        'wait_points': {},
        'notes': [f'Every 2 h from Pardubice centrum at {"S" if halt == ST else "L"}:28 and from Hradec Králové at {"L" if halt == ST else "S"}:04. It stops at {halt} and passes {other}; {L031P if halt == ST else L031S} runs the other hours the other way round, so the two together are hourly.',
                  'The trains to Jaroměř and R14 share the line; their cards are on the pages of the Královéhradecký kraj.',
                  'Turns: 9 min at Hradec Králové, 57 min at Pardubice centrum. The two 031 trains stand there one after the other and fill one of its two tracks; 238, 031 Jaroměř and R14 share the other.',
                  'Vehicles: ČD 640.1 RegioPanter, three cars: 640.1 + 642.1 + 641.1, as in the save.', LEAVE[120]],
    }


LINES = [
    line_031('l031s', L031S, '6246', '6249', ST, PO),
    line_031('l031p', L031P, '6244', '6247', PO, ST),
    {
        'id': 'l015', 'name': '015', 'area': A_015, 'svc': None, 'every': 60,
        'rep_out': '25019', 'rep_in': '25020', 'min_turn': 5,  # Přelouč: in :27, out :33
        'wait_points': {},
        'notes': ['Every hour from Přelouč at :33 and from Heřmanův Městec at :07.',
                  'Turns: 6 min at Přelouč, 14 min at Heřmanův Městec. One train, as in reality.',
                  'Real departures 12:00 – 20:00: six each way (from Přelouč at 12:08, 13:33, 14:33, 15:33, 16:35 and 18:35); in the game every hour.',
                  'Vehicles: ČD 814 RegioNova, one unit: 814 + 914.', LEAVE[60]],
    },
    {
        'id': 'l016h', 'name': '016 Holice', 'area': A_016, 'svc': None, 'every': 60,
        'rep_out': '25342', 'rep_in': '25345', 'min_turn': 5,  # Moravany: in :54, out :04
        'wait_points': {},
        'notes': ['Every hour from Moravany at :04 and from Holice at :42, between the 010 trains at Moravany (in :58 from Pardubice, out :01 to Pardubice).',
                  'Turns: 26 min at Holice, 10 min at Moravany. One train, as in reality.',
                  'Every 2 h the 016 train from Chrudim (Chrudimsko) stands at Moravany at the same time (in :54, out :05), so Moravany needs a track for each.',
                  'Vehicles: ČD 814 RegioNova, one unit: 814 + 914.', LEAVE[60]],
    },
]

# the save of 22 Dec 2026 (registers/PAK/2026-12-22/save/, local-rail/data/raw/save/2026-12-22/full_export.json): which stations of
# each line are there, and the save's own line for it. state: full / part / none
_031 = [PC, PH, RO, 'Pardubice-Semtín', 'Stéblová obec', ST, 'Čeperka', 'Opatovice nad Labem', PO, HK]
STATE = {
    'l031s': {'state': 'full', 'stations': _031, 'save_line': 2273},
    'l031p': {'state': 'full', 'stations': _031, 'save_line': 2274},
    'l015': {'state': 'none', 'stations': [PR, 'Valy u Přelouče zastávka'], 'save_line': None},  # 72 tiles from Přelouč, no line
    'l016h': {'state': 'none', 'stations': [MO], 'save_line': 656},
}
_OBEC = ('To type: entry 13 is a waypoint at 3724,2044, one tile before the platform of Stéblová obec, so the train to Pardubice passes it. '
         'Replace it with the stop Stéblová obec, track 1 (3724,2045). No time changes.')
GAME = {
    'l031s': f'In your save: Os031/1 Pardubice centrum - Hradec Králové hl.n. (1 train). {_OBEC}',
    'l031p': f'In your save: Os031/2 Pardubice centrum - Hradec Králové hl.n. (1 train). {_OBEC}',
    'l015': 'Not in your save. Its track runs from Přelouč to just after Valy u Přelouče zastávka; there is no line for it yet.',
    'l016h': 'Not in your save. Os016/2 is an empty line for it, and the track ends 14 tiles after the platforms of Moravany.',
}
DELETE = {2628: 'Os010/1 Kolín - Svitavy has no trains any more: 010 runs as Os010/1 Kolín - Česká Třebová / Svitavy. Delete it.'}

# --- every workday train that stops in okres Pardubice -------------------------------------------------------------
OKRES = {'Kojice', 'Chvaletice', 'Řečany nad Labem', 'Lhota pod Přeloučí', PR, 'Valy u Přelouče', 'Pardubice-Opočínek', 'Pardubice-Svítkov',
         PH, PC, 'Pardubice-Pardubičky', 'Pardubice-Černá za Bory', 'Kostěnice', MO, 'Uhersko', 'Sedlíšťka',
         RO, 'Pardubice-Semtín', 'Stéblová obec', ST, 'Čeperka', 'Opatovice nad Labem', PO,
         'Pardubice závodiště', 'Staré Jesenčany', 'Platěnice', 'Roveň', HO,
         'Valy u Přelouče zastávka', 'Veselí u Přelouče', 'Choltice zastávka', 'Jeníkovice'}
BUILT = {  # built cards that move to this sheet as they are
    '010 (Trains PID, l010; with the former 010S, also on Svitavsko)': '5015 5017 5018 5020 2841 5000 5001 5002 5004 5005 5006 5007 5008 5010 5011 5012 5013 5014 5016 5019 5021 5022 5023 5024 5025 5026 5027 5029 5030',
}
ELSEWHERE = {  # on a card of another sheet (or of a sheet not designed yet)
    '238 Pardubice – Chrudim – Skuteč / Havlíčkův Brod (Chrudimsko)': '2800 2801 2802 2805 2806 2807 2808 2809 2810 2811 2813 2814 2815 2816 2845 '
        '5300 5302 5303 5304 5305 5306 5307 5308 5309 5314 5316 5317 5319 5320 5321 5323 5324 5330 5331 5332 5333 5337 5338 5339 5340 '
        '5341 5342 5343 5344 5345 5350 5351 5352 5353 5354 5355 5356 5357 5358 5359 5361 5362 5370 5371 5372',
    '016 Chrudim – Moravany (Chrudimsko)': '25040 25041 25042 25043 25044 25045 25046 25047 25048 25049 25050 25051 25052 25053 25054 25055',
    'Pardubice – Hradec Králové – Jaroměř, Sp and Os (pages of the Královéhradecký kraj)': '2821 2822 2823 2824 2825 2826 2827 2829 2830 2832 2833 2835 2837 2838 6200 6201 6202',
    'Sp Pardubice – Hradec Králové and Svoboda nad Úpou – Pardubice, one a day each (pages of the Královéhradecký kraj)': '2004 2081',
    'R14 Pardubice – Liberec (pages of the Královéhradecký kraj)': '1060 1061 1062 1063 1064 1065 1066 1067 1068 1069 1070 1071 1072 1073 1074 1075 1076 1077',
    'Ex32 Praha – Międzylesie (Orlickoústecko)': '160 161 260 261 262 263 264 265 460 461',
    'R18 (Trains long distance: r18, r18l)': '882 883 884 886 887 888 889 890 891 893',
    'R19 (Trains long distance: r19; on Svitavsko)': '860 862 863 864 865 866 867 868 869 870 871 872 873 874 875 876 879',
    'Ex3 Budapest (Trains long distance: ld-ex3-budapest)': '270 272 273 274 275 276 277 278 279 280 281 282 283',
    'Ex3 Wien (Trains long distance: ld-ex3-wien)': '51 52 53 54 55 56 252 253 254 255 256 257 258 259',
    'Ex1 Čadca (Trains long distance: ld-ex1-cadca)': '140 141 142 143 144 145 240 241',
    'Ex1 Warszawa (Trains long distance: ld-ex1-warszawa)': '112 113 114 115 116 117',
    'Ex2 (Trains long distance: ld-ex2, ld-ex2w)': '120 121 122 123 124 125 126 127 128 129 220 221 222 223 521',
    'SC (Trains long distance: ld-sc)': '505 506 507 510 511 516 517',
    'RJ Budapest (Trains long distance: rj-budapest)': '1030 1031 1032 1033 1034 1035 1036 1037',
    'RJ Bratislava (Trains long distance: rj-bratislava)': '1041 1043 1044 1045 1046 1047 1048 1052',
    'RJ Havířov (Trains long distance: rj-havirov)': '1001 1007 1009 1010 1016 1018',
    'RJ Čadca (Trains long distance: rj-cadca)': '1002 1003 1006 1008 1011 1012 1015 1017 1020',
    'RJ Opava (Trains long distance: rj-opava)': '1004 1013',
    'LE Bratislava (Trains long distance: le-bratislava)': '1242 1245 1246',
    'LE Bohumín and Warszawa (Trains long distance: le-bohumin, le-krakow)': '1251 1252 1253 1254 1256 1257 1259 1260 1261 1262 1264 1265',
    'LE Čadca (Trains long distance: le-cadca)': '1255 1258 1263',
}
NOT_HERE = {  # not modelled, and why
    '010: short trains and trains outside its 2-hour pattern (Not modelled on the 010 card)': '2840 5028 5031 5040 5041 5042 5044 5045 5047 5050 5053 5057',
    '015: one train a day from Pardubice hl. n.': '25063',
    '031: Sp Pardubice centrum 6:35 and 20:05 – Hradec Králové, short trains of the Sp to Jaroměř (pages of the Královéhradecký kraj)': '2820 2834',
    'single long-distance trains, early, late or once a day (Not modelled on the long-distance sheet)':
        '174 175 177 250 251 442 443 456 457 500 503 504 512 515 520 546 547 576 577 578 579 877 885 892 894 895 896 897 898 899 998 999 '
        '1000 1005 1014 1019 1021 1022 1023 1040 1042 1049 1053 1248 1250',
}


def okres_inventory(lines, okres=OKRES, name='Pardubice'):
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
    # 031: the Jaroměř Sp / Os, R14 and the Trutnov Sp share the whole line (pages of the Královéhradecký kraj)
    (PC, HK), (PH, HK), (PC, RO), (PC, PH),
    # the Os Pardubice – Jaroměř pass one of the two halts, so their runs on each line break there
    (PC, 'Opatovice nad Labem'), (PC, 'Stéblová obec'), ('Čeperka', HK),
    # 238 (Chrudimsko): Pardubice centrum / hl. n. – Pardubice-Rosice nad Labem
    (PH, RO),
    # 015: nothing else
    # 016 Holice: nothing else
)
NOT_MODELLED = [
    '<b>031:</b> the Sp and Os Pardubice – Hradec Králové – Jaroměř and R14 Pardubice – Liberec are on the pages of the Královéhradecký kraj. Not in the game: the single Sp Pardubice centrum 6:35, 7:35 and 20:05 – Hradec Králové and the morning Sp from Svoboda nad Úpou. Fridays only: Sp Hradec Králové 13:59 and 21:33 – Pardubice centrum.',
    '<b>015:</b> Pardubice hl. n. 22:04 – Přelouč 22:17 – Heřmanův Městec, one train a day. Fridays only: Heřmanův Městec 22:45 – Přelouč.',
    '<b>016:</b> Chrudim 6:23 – Moravany – Holice and Holice 6:42 – Moravany – Chrudim, one through train a day each way.',
    '<b>010:</b> the short trains Kolín – Pardubice and Pardubice – Česká Třebová and the late trains to Přelouč and Choceň; 010 has a train every hour at their stations.',
]
SHARED = {
    A_031: [f'From Pardubice centrum every hour at :28 to Hradec Králové: {L031S} in even hours, {L031P} in odd hours. From Hradec Králové every hour at :04.'],
    A_015: ['Přelouč is on the 010 line: the 015 train comes in at :27 and leaves at :33.'],
    A_016: ['Moravany is on the 010 line. 016 Holice leaves at :04 and is back at :54.'],
}

if __name__ == '__main__':
    for L in LINES:
        if L['id'] in GAME:
            L['notes'] = L['notes'] + [GAME[L['id']]]
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:  # the table in jr27_notes/pardubicko.md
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

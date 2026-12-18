"""JR2027 part: the trains of okres Mělník that no other card has, for the per-kraj Mělnicko page (17 Dec 2026): S3 Praha hl. n. – Mělník.
Built like jr27_svitavsko.py. Part JSON: RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/melnicko_rail.json python3 jr27_melnicko.py
Not registered in jr27_parts/ (Trains PID stays as it is). --inventory prints every workday train of the okres with its decision.

JR2027, Mon–Fri 11–15 Jan 2027. The save of 2 Dec 2026 has Os070/1 [S3] Praha hl. n. – Mělník (line 68, 3 trains, every 60, Praha :44,
Mělník :11), built by hand, on no sheet card. The change list (save -> 2027) is on the page (kraj/melnicko_rail_game.py).
Design: every hour, Praha hl. n. :44, Mělník :11 (the save's minute; real :11 in odd hours, :10 in even hours). The trains cross at Neratovice, where the
train to Praha waits 6 min, and at Praha-Satalice (the train to Mělník waits 3 min). 22 min at Mělník, 23 min at Praha hl. n.: 3 units.
Malý Újezd: every other train stops there each way (even hours); the save stops there both ways and the page keeps it (review 17 Dec, melnicko_check legs).
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

PH, ME, NE, VS, SA = 'Praha hl. n.', 'Mělník', 'Neratovice', 'Všetaty', 'Praha-Satalice'
A_S3 = 'Praha – Neratovice – Mělník'
CROSS = 'crossing'

LINES = [
    {
        'id': 's3', 'name': 'S3', 'area': A_S3, 'svc': '1003', 'every': 60,
        'rep_out': '9526', 'rep_in': '9537', 'turns': [22, 22], 'terminal': [PH, ME],
        'wait_points': {('out', SA): CROSS},
        'notes': [
            'Every hour from Praha hl. n. at :44 and from Mělník at :11 (the real trains leave Mělník at :11 in odd hours and :10 in even hours; your save has :11).',
            'Stops: from Praha hl. n. as the 14:44, towards Praha hl. n. as the 17:11. Malý Újezd (x) has a train every 2 h each way: from Praha hl. n. the :44 in even hours (12:44, 14:44, 16:44, 18:44), from Mělník the :10 in even hours (12:10, 14:10, 16:10, 18:10, 20:10); the :11 in odd hours passes it. The Back list follows the 17:11; your save also stops at Malý Újezd on the way back, as the :10 trains do: keep that stop, nothing to type (Trains: to check).',
            'The trains cross at Neratovice, where the train to Praha waits 6 min, and at Praha-Satalice, where the train to Mělník waits 3 min.',
            'Turns: 22 min at Mělník, 23 min at Praha hl. n.',
            'Vehicles: ČD 847, two units, as in the save.',
        ],
    },
]

# --- every workday train that stops in okres Mělník ---------------------------------------------------------------
OKRES = {'Byšice', 'Chlumín', 'Chvatěruby', 'Cítov', 'Dolní Beřkovice', 'Horní Počaply', 'Kralupy n.V.', 'Liběchov', 'Malý Újezd', ME,
         'Mělník-Mlazice', 'Nelahozeves', NE, 'Neratovice město', 'Olovnice', 'Olovnice zastávka', 'Tišice', 'Vraňany', VS, 'Neratovice sídliště',
         'Kojetice u Prahy', 'Úžice', 'Netřeba', 'Lužec nad Vltavou', 'Kralupy nad Vltavou'}
BY_SVC = {
    '1004': 'S4: Trains PID S4 / S4 Ústí / S4 Ústí 2nd unit (this page) and their Not modelled list',
    '4004': 'S4 / U4 from Ústí: Trains PID S4 Ústí (this page) and its Not modelled list',
    '1005': 'S5: Trains PID S5 + S45 (Kladensko) and its Not modelled list',
    '1045': 'S45: Trains PID S5 + S45 (Kladensko) and its Not modelled list',
    '1023': 'S23: Trains PID S23 (Praha-východ) and its Not modelled list',
    '1030': 'S30 Všetaty – Mladá Boleslav: Mladoboleslavsko, not modelled (no regular train)',
    '1032': 'S32: Trains PID S32 (Litoměřicko) and its Not modelled list',
    '4032': 'S32 / U32 from Ústí: Trains PID (Litoměřicko) and its Not modelled list',
    '1036': '064 through trains Všetaty – Mladějov v Čechách: Trains PID 064 (Mladoboleslavsko), Not modelled',
    '1040': 'S40: Trains PID S40 / S40 Louny (Kladensko) and their Not modelled list',
    '4040': 'S40 / U40 Louny: Trains PID S40 Louny (Kladensko) and its Not modelled list',
    '1043': 'S43: Trains PID S43 (this page) and its Not modelled list',
    '1044': 'S44: Trains PID S44 (this page)',
    '1143': 'R43: Mladoboleslavsko (r43) and its Not modelled list (Praha 20:21 to Mělník)',
    '1144': 'R44 Praha – Kralupy – Slaný: plan sheet Kladensko (not designed yet)',
    '4022': 'U22 Vraňany – Straškov: Trains PID Os Vraňany – Straškov (this page)',
    '15': 'R15: Trains long distance (Karlovarsko)',
    '20': 'R20: Trains long distance (Děčínsko · Ústecko)',
    '23': 'R23: Trains long distance (Litoměřicko)',
    '5': 'Ex5: Trains long distance (Děčínsko · Ústecko)',
    None: 'a long-distance train with no line number in the data (179 Bad Schandau 21:37 – Praha hl. n.): plan sheet Děčínsko · Ústecko',
    '21': 'R21 Praha – Tanvald: long distance, plan sheet Jablonecko (not designed yet)',
}
NOT_HERE = {
    'S3 trains to and from Mladá Boleslav (Praha 5:44, 9:46, 20:44; Neratovice 4:16)': '9504 9514 9538 18500',
    'S3 short trains Mělník – Všetaty and back (one-way, morning, midday and late)': '9551 9553 9554 9557',
    'S3 early and late trains at other minutes, and Všetaty 4:45 – Kralupy nad Vltavou, Všetaty 7:42 – Praha': '9500 9501 9502 9503 9505 9511 19500 9515',
}


def okres_inventory(lines):
    """[(train, where it is)] for every workday train that stops in okres Mělník; stops the build on an undecided one"""
    _, wd = base.load()
    where = {r['num']: x['L']['name'] for x in lines for _, _, rs in x['real'] for r in rs}
    tag = {n: f'not modelled: {k}' for k, v in NOT_HERE.items() for n in v.split()}
    out, gaps = [], []
    for r in sorted(wd, key=lambda r: (r['stops'][0]['name'], r['stops'][-1]['name'], r['stops'][0]['dep'])):
        if not OKRES & {s['name'] for s in r['stops']}:
            continue
        t = where.get(r['num']) or tag.get(r['num']) or (r['svc'] in BY_SVC and f"elsewhere: {BY_SVC[r['svc']]}") or None
        out.append((r, t))
        if t is None:
            gaps.append(f"{r['num']} ({r['svc']}) {r['stops'][0]['name']} {base.hm(r['stops'][0]['dep'])} – {r['stops'][-1]['name']}")
    stray = set(tag) - {r['num'] for r, _ in out}
    print(f'Okres Mělník: {len(out)} workday trains')
    if stray:
        print('  named in NOT_HERE but not a workday train there:', ', '.join(sorted(stray)))
    if gaps:
        sys.exit('Undecided trains in okres Mělník: ' + '; '.join(gaps))
    return out


LISTED = {
    (PH, 'Mladá Boleslav město'), (PH, 'Mladá Boleslav hl. n.'), (NE, 'Mladá Boleslav město'), (PH, VS), (VS, PH),
    (ME, VS), (VS, ME), (VS, 'Kralupy n.V.'), (VS, NE), (NE, VS), (PH, NE), (NE, PH),
}
NOT_MODELLED = [
    '<b>S3:</b> the trains to and from Mladá Boleslav (Praha hl. n. 5:44, 9:46, 20:44; Neratovice 4:16), the short trains Mělník – Všetaty (13:08, 7:08, 23:05; back 10:46), Všetaty 4:45 – Kralupy nad Vltavou, Všetaty 7:42 – Praha, and the early and late trains at other minutes.',
]
SHARED = {
    A_S3: ['From Praha hl. n. every hour at :44, from Mělník at :11. R43 (Mladoboleslavsko) uses the same track as far as Všetaty.'],
}

if __name__ == '__main__':
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:
        for r, t in inv:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {r['svc']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t} |")
        sys.exit()
    base.run(LINES, None, LISTED, along=True, inv_svcs={'1003'}, shared=SHARED, not_modelled=NOT_MODELLED)

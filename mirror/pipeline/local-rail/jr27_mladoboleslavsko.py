"""JR2027 part: the trains of okres Mladá Boleslav that no other card has, for the per-kraj Mladoboleslavsko page (17 Dec 2026):
S35 Mladá Boleslav – Turnov and R43 Praha – Mladá Boleslav město. Built like jr27_svitavsko.py.
Part JSON: RAIL_YEAR=2027 RAIL_PART=<W>/pipeline/kraj/data/mladoboleslavsko_rail.json python3 jr27_mladoboleslavsko.py
Not registered in jr27_parts/ (Trains PID stays as it is). --inventory prints every workday train of the okres with its decision.

JR2027, Mon–Fri 11–15 Jan 2027. The save of 2 Dec 2026 has (built by hand, on no sheet card): Os070/4 [S35] (line 1739, 2 trains),
Sp070/1 [R43] (line 1815, every 120 with the depot Praha - odstav Depo Vršovice, no train), Os070/2 [S30] Všetaty – Mladá Boleslav hl. n.
(line 170, 1 train). The change list (save -> 2027) is on the page (kraj/mladoboleslavsko_rail_game.py, build_trains.save_check).
Design:
- S35: every 2 h, Mladá Boleslav hl. n. L:44 (real :44 / :48 / :47; Os 9572 with Mladá Boleslav-Debř, Bakov :57 as the save's), Turnov L:27.
  Review 17 Dec: the save's Os070/4 is the only line at Debř and 5 of the 10 workday trains towards Turnov stop there (11:44, 13:44), so the
  stop stays (rail-sheets "A stop the save serves never just disappears"); without Debř at L:48 (Os 9574) is a To check. Single track:
  the trains cross at Bakov nad Jizerou, where the train to Mladá Boleslav waits 6 min; Bakov is timed both ways (the save timed it towards
  Turnov, and Bakov nad Jizerou město towards Mladá Boleslav: whether the owner's passing track is there is a To check). 2 units, as in the save.
  Stop types as in the save: Terminal at both ends.
- R43: every 2 h, Praha hl. n. S:21 (14:21, 16:21, 18:21: the peak direction, as in the save) to Mladá Boleslav město, back from there at S:02
  (16:02 is the only afternoon R43 back; 14:02 and 18:02 have no real train), then empty to the depot Praha-Vršovice (Sp 1543's empty-run
  minutes) and back to Praha hl. n. at the save's depot minute S:10 (review 17 Dec: the real Sp 1544 comes 30 min early, rail-sheets keeps
  stays at Praha hl. n. short and the save's 70 is kept; fewest moves). Stop list: Sp 1546 (18:21), the variant of 2 of the 3 afternoon
  trains (Krnsko); 14:21 skips Krnsko, 16:21 skips Zdětín u Chotětova and ends at Mladá Boleslav hl. n. 2 units.
  Owner check: every 4 h (1 unit, no slot without a train). 20:21 (to Mělník) is listed.
- S30 Všetaty – Mladá Boleslav: no regular train in 2027 (afternoon towards Mladá Boleslav Všetaty 12:43, 14:24, 16:16; towards Všetaty Mladá
  Boleslav hl. n. 12:36, 13:33, 14:39, 18:37, three of them 064 trains through from Mladějov / Sobotka, Os 8521, 8523, 8537; no minute repeats):
  not modelled; what to do with the save's Os070/2 is an owner check on the page.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

MB, MBM, TU, BA, PH, VS = 'Mladá Boleslav hl. n.', 'Mladá Boleslav město', 'Turnov', 'Bakov nad Jizerou', 'Praha hl. n.', 'Všetaty'
DEPOT = 'Praha - odstav Depo Vršovice'   # the save's depot halt (Sp070/1)


_depot_leg = base.depot_leg


def depot_leg(spec, by_num):
    """base.depot_leg, with 'move': minutes added to both times (R43: the save's depot departure S:10 instead of Sp 1544's :47)"""
    t = _depot_leg(spec, by_num)
    if spec.get('move'):
        for s_ in t['stops']:
            for k in ('arr', 'dep'):
                if s_[k] is not None:
                    s_[k] += spec['move']
    return t


base.depot_leg = depot_leg
A_S35, A_R43 = 'Mladá Boleslav – Turnov', 'Praha – Mladá Boleslav'
CROSS, TPO = 'crossing', "timing point, real minute (your entry in the save, kept)"

LINES = [
    {
        'id': 's35', 'name': 'S35', 'area': A_S35, 'svc': '1035', 'every': 120,
        'rep_out': '9572', 'rep_in': '9575', 'terminal': [MB, TU],
        'wait_points': {('out', BA): TPO, ('in', BA): CROSS},
        'notes': [
            'Every 2 h from Mladá Boleslav hl. n. at L:44 (the real trains leave at 13:44, 15:48 and 17:47) and from Turnov at L:27.',
            'Single track: the trains cross at Bakov nad Jizerou, where the train to Mladá Boleslav waits 6 min.',
            'Stops: towards Turnov as the 13:44 (Mladá Boleslav-Debř on the way, as in your save); the 15:48 and 17:47 do not stop at Debř. Towards Mladá Boleslav as the 13:27 and 17:27; the 15:27 does not stop at Mladá Boleslav-Debř.',
            'Turns: 57 min at Turnov (the 13:44 is due there at 14:30), 1 h 35 min at Mladá Boleslav hl. n.',
            'Vehicles: ČD 814 + 914 Regionova, two sets, as in the save.',
        ],
    },
    {
        'id': 'r43', 'name': 'R43', 'area': A_R43, 'svc': '1143', 'every': 120, 'step': 60,
        'legs': ['1546', '1547', {'raw': ('1543', PH, 'Praha-Vršovice'), 'route': [PH, 'DEPOT'], 'name': DEPOT},
                 {'raw': ('1544', 'Praha-Vršovice', PH), 'route': ['DEPOT', PH], 'name': DEPOT, 'move': 23}],
        'turns': [8, 0, 2, 7], 'real_cat': None, 'terminal': [MBM],
        'wait_points': {},
        'notes': [
            'Every 2 h from Praha hl. n. at S:21 to Mladá Boleslav město, back from Mladá Boleslav město at S:02. Only the 16:02 is a real R43 back in the afternoon: 14:02 and 18:02 have no real train.',
            'Stops: as the 18:21 (Krnsko on request). The 14:21 does not stop at Krnsko; the 16:21 does not stop at Zdětín u Chotětova and ends at Mladá Boleslav hl. n.',
            'At Praha hl. n. the train sets everyone down, runs empty to the depot (Praha-Vršovice, your "Praha - odstav Depo Vršovice", All off) and leaves the depot at S:10, as in your save; it stands about 7 min at Praha hl. n. before S:21. Praha hl. n. has no timed entry before the empty run.',
            'Turns: 8 min at Mladá Boleslav město.',
            'The real R43 also leaves Praha hl. n. at 20:21 for Mělník. S3 (Mělnicko) runs Praha hl. n. – Všetaty every hour on the same track.',
            'Vehicles: none in the save yet (the line has no train).',
        ],
    },
]

# --- every workday train that stops in okres Mladá Boleslav --------------------------------------------------------
OKRES = {'Chotětov', 'Dlouhá Lhota', 'Dobrovice', 'Dolní Bousov', 'Kolomuty', 'Košátky', 'Krnsko', 'Kropáčova Vrutice', 'Luštěnice', MB, MBM,
         'Mladá Boleslav-Debř', 'Mnichovo Hradiště', 'Nepřevázka', 'Rohatsko', 'Všejany', 'Čachovice', 'Řepov', BA, 'Bakov nad Jizerou město',
         'Zdětín u Chotětova', 'Kojovice', 'Březina nad Jizerou', 'Loukov u Mnichova Hradiště'}
BY_SVC = {
    '1031': '062 / 064N: Trains PID (this page) and their Not modelled list',
    '1036': '064 / 064N: Trains PID (this page) and their Not modelled list',
    '1003': 'S3: Mělnicko (s3) and its Not modelled list (the S3 trains to and from Mladá Boleslav)',
    '21': 'R21 Praha – Tanvald: long distance, plan sheet Jablonecko (not designed yet)',
    '22': 'R22 Kolín – Rumburk: long distance, plan sheet Českolipsko (not designed yet)',
    '5004': 'L4 Mladá Boleslav – Česká Lípa – Rumburk: plan sheet Českolipsko (not designed yet)',
    '3105': 'not in the okres (a station of the same name: Hrdlořezy on Veselí nad Lužnicí – České Velenice)',
    '7204': 'not in the okres (a station of the same name: Loukov on Kojetín – Rožnov pod Radhoštěm)',
}
NOT_HERE = {
    'S30 Všetaty – Mladá Boleslav: no regular train (owner check on the page)': '18501 9507 8502 9513 18509 9527 8530 18556 18558 18519 18516 9547',
    'S35 early and late trains at other minutes': '9560 9559 9562 9581 9586 9583 9588',
    'S35 through trains Turnov – Nymburk (morning)': '1559 9563',
    'S35 to Mladá Boleslav město instead of hl. n. (9:27, 19:27 from Turnov)': '9565 9579',
    'R43 single trains: Praha 16:21 (ends at Mladá Boleslav hl. n.; in the game the 16:21 slot runs to město), the morning trains': '1544 1540 1543 1545',
}


def okres_inventory(lines):
    """[(train, where it is)] for every workday train that stops in okres Mladá Boleslav; stops the build on an undecided one"""
    _, wd = base.load()
    where = {r['num']: x['L']['name'] for x in lines for _, _, rs in x['real'] for r in rs}
    tag = {n: f'not modelled: {k}' for k, v in NOT_HERE.items() for n in v.split()}
    out, gaps = [], []
    for r in sorted(wd, key=lambda r: (r['stops'][0]['name'], r['stops'][-1]['name'], r['stops'][0]['dep'])):
        if not OKRES & {s['name'] for s in r['stops']}:
            continue
        t = where.get(r['num']) or tag.get(r['num']) or (BY_SVC.get(r['svc']) and f"elsewhere: {BY_SVC[r['svc']]}")
        out.append((r, t))
        if t is None:
            gaps.append(f"{r['num']} ({r['svc']}) {r['stops'][0]['name']} {base.hm(r['stops'][0]['dep'])} – {r['stops'][-1]['name']}")
    stray = set(tag) - {r['num'] for r, _ in out}
    print(f'Okres Mladá Boleslav: {len(out)} workday trains')
    if stray:
        print('  named in NOT_HERE but not a workday train there:', ', '.join(sorted(stray)))
    if gaps:
        sys.exit('Undecided trains in okres Mladá Boleslav: ' + '; '.join(gaps))
    return out


LISTED = {
    (MB, TU), (TU, MB), (TU, MBM), (MBM, TU), (TU, 'Nymburk hl. n.'),  # S35 at other minutes, to MB město, through to Nymburk
    (PH, MB), (MB, PH), (PH, VS), (VS, PH), (PH, 'Mělník'), (MBM, PH), (PH, MBM),  # R43 single trains, the S30 / S3 trains on R43's path
    (VS, MB), (MB, VS), (VS, MBM), (MBM, VS), (PH, 'Chotětov'), (MB, MBM), (MBM, MB),
}
NOT_MODELLED = [
    '<b>S35:</b> the early and late trains at other minutes, the trains to and from Mladá Boleslav město (Turnov 9:27, 19:27, 22:41), the morning trains Turnov – Nymburk.',
    '<b>R43:</b> Praha hl. n. 20:21 (to Mělník) and the morning trains (Mladá Boleslav město 6:09, 8:02; Praha 8:17). The real 16:21 ends at Mladá Boleslav hl. n.',
    '<b>S30 Všetaty – Mladá Boleslav:</b> no regular pattern in the afternoon, so no round to repeat. Towards Mladá Boleslav: Všetaty 12:43 (Os 8530, on to Mladějov v Čechách), 14:24, 16:16. Towards Všetaty: Mladá Boleslav hl. n. 12:36 (on to Praha hl. n.), 13:33, 14:39, 18:37 (Os 8521, 8523, 8537: trains through from Mladějov v Čechách and Sobotka, which the 064 card does not model). The other trains: Všetaty 5:35, 20:43; Mladá Boleslav 4:37, 5:32, 6:34, 10:29, 20:29, 22:41 (several on to Praha hl. n.). See Trains: to check for your Os070/2.',
]
SHARED = {
    A_S35: ['From Mladá Boleslav hl. n. every 2 h at L:48; from Turnov at L:27.'],
    A_R43: ['R43 runs Praha hl. n. – Neratovice – Všetaty – Mladá Boleslav on the S3 track as far as Všetaty.'],
}

if __name__ == '__main__':
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:
        for r, t in inv:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {r['svc']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t} |")
        sys.exit()
    base.run(LINES, None, LISTED, along=True, inv_svcs={'1035', '1143'}, shared=SHARED, not_modelled=NOT_MODELLED)

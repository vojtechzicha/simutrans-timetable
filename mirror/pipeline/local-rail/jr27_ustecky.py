"""JR2027 part: neighbouring regional lines of the Ústí nad Labem region that were on the old RegioJet sheet (U1, U3, U5),
redesigned on JR2027 (owner, 2 Dec 2026: nothing on the old RegioJet sheet binds the redesign). On the Trains PID sheet
(build_trains.py pid).

Track (save of 2 Dec 2026, 16:47): rail stations exist at Ústí nad Labem hl. n., Ústí nad Labem západ, Most, Třebušice,
Jirkov zastávka, Chomutov město and Chomutov, and the save has an empty U1 line over exactly those stops. There are no
stations at Děčín, Teplice, Bílina, Duchcov, Litvínov, Kadaň or anywhere between Ústí západ and Most. So:
- U1 (CIS 4001, RegioJet, Děčín – Ústí – Teplice – Bílina – Most – Chomutov – Kadaň, hourly) runs Ústí nad Labem hl. n. –
  Chomutov over the built stations only, at its real minutes there; the trains are reduced to those stations in load().
- U3 (4003, Teplice – Litvínov, with some Ústí and Děčín trains) and U5 (4005, Ústí – Trmice – Bílina, some to Most) have
  no stations in the game beyond Ústí / before Most: not modelled.
Whether the track Ústí nad Labem západ – Most exists is not in the export; the 14 Oct 2026 sheets said the S4 corridor
track ends at Ústí. Listed under To check.
"""
import os
import sys

os.environ.setdefault('RAIL_YEAR', '2027')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_012_014_235 as base  # noqa: E402

base.FULL.update({'Ústí n. L. hl. n.': 'Ústí nad Labem hl. n.', 'Ústí n.L. západ': 'Ústí nad Labem západ'})
UL, UZ, CH = 'Ústí nad Labem hl. n.', 'Ústí nad Labem západ', 'Chomutov'
BUILT = [UL, UZ, 'Most', 'Třebušice', 'Jirkov zastávka', 'Chomutov město', CH]
_load = base.load


def load():
    """the real data; the U1 trains (4001) reduced to the stations that exist in the game"""
    by_num, wd = _load()
    seen = {}
    for r in {id(r): r for r in list(by_num.values()) + wd}.values():
        if r['svc'] != '4001':
            continue
        st = [dict(s_) for s_ in r['stops'] if s_['name'] in BUILT]
        if len(st) < 2:
            continue
        st[0]['arr'], st[-1]['dep'] = None, None
        seen[id(r)] = dict(r, stops=st)
    for k, r in list(by_num.items()):
        if id(r) in seen:
            by_num[k] = seen[id(r)]
    wd[:] = [seen.get(id(r), r) for r in wd if r['svc'] != '4001' or id(r) in seen]
    return by_num, wd


base.load = load
IMP = 'important station'
A_U = 'Ústí nad Labem – Most – Chomutov'

LINES = [
    {
        'id': 'u1', 'name': 'U1', 'area': A_U, 'svc': '4001', 'every': 60,
        'rep_out': '6828', 'rep_in': '6829',
        'wait_points': {},
        'notes': [
            'RegioJet U1 Děčín – Ústí nad Labem – Teplice – Bílina – Most – Chomutov – Kadaň, run in the game between Ústí nad Labem hl. n. and Chomutov, the stations the game has. It passes Teplice and Bílina, which are not built.',
            'Every hour from Ústí nad Labem hl. n. at :58 and from Chomutov at :34. Most is timed both ways (9 min, the real stay).',
            'Turns: 11 min at Chomutov (in :23, out :34) joins two real trains that run on to and come from Kadaň; at Ústí the real train runs on to Děčín, so the game train waits 61 min for the next :58.',
            'Vehicles: RegioJet units (the line passed from ČD to RegioJet on 13 December 2026).',
        ],
    },
]
LISTED = {(UL, 'Most'), ('Most', UL), ('Most', CH), (CH, 'Most'), (UL, UZ), (UZ, UL)}
NOT_MODELLED = [
    '<b>Not in the game:</b> U1 beyond Ústí (to Děčín) and beyond Chomutov (to Kadaň), and its stations Teplice, Bílina, Duchcov and the others between Ústí nad Labem západ and Most.',
    '<b>U3 Teplice – Litvínov</b> (hourly, with some trains from Ústí and Děčín) and <b>U5 Ústí – Trmice – Bílina</b> (some to Most): none of their stations beyond Ústí, or before Most, are built in the game. The empty lines Os134/1 – 3 [U3] and Os131/1 – 2 [U5] in the save stay as they are.',
    '<b>U1 at other minutes:</b> the early and late shorts (Ústí 4:00, 4:21, 3:58; Most 4:07, 5:34, 7:05; Kadaň 6:02 and 20:02 to Ústí; Děčín 22:30 to Most).',
    '<b>U51 Ústí – Most – Chomutov – Klášterec</b> (CIS 4051, every 2 h, Ústí 5:48 – 17:48) also has an empty line in the save (Sp130/1); not on the old RegioJet sheet, so not designed here.',
    '<b>Engineering works</b> (checked 2 December 2026): none long-term on Ústí – Most – Chomutov in JR2027.',
]
SHARED = {
    A_U: [
        'At Most U1 meets U12 from Rakovník and U13 from Žatec (on the S5 part of this sheet); at Ústí nad Labem hl. n. S4, R20, Ex5 and R15 from Praha, and R23.',
    ],
}

if __name__ == '__main__':
    base.run(LINES, None, LISTED, along=True, inv_svcs={'4001'}, shared=SHARED, not_modelled=NOT_MODELLED)

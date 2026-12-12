"""JR2027 part: the trains of okres Ústí nad Orlicí for the Orlickoústecko sheet (11 Dec 2026), built like jr27_svitavsko.py.

New cards: 024 (Ústí nad Orlicí – Letohrad – Lichkov – Králíky – Moravský Karlov), 024 Międzylesie (Lichkov – Międzylesie),
025 (Lichkov – Hanušovice), Ex32 (Praha – Pardubice – Ústí nad Orlicí – Lichkov – Międzylesie, the Wrocław trains),
270 Lanškroun (Česká Třebová – Lanškroun), 270 Zábřeh (Rudoltice v Čechách – Zábřeh na Moravě). No built card moves here.
Inventory, the save's state, splits and checks: jr27_notes/orlickoustecko.md.

JR2027, Mon–Fri 11–15 Jan 2027. okres_inventory() stops the build when a workday train that stops anywhere in okres Ústí nad Orlicí
is on no card of this part and not in ELSEWHERE / NOT_HERE.

Design:
- 024: hourly (Ústí nad Orlicí :41, Moravský Karlov :01), real 6-min turn at Moravský Karlov. 3 vehicles.
- 024 Międzylesie: every 2 h (Lichkov L:35, Międzylesie L:16), 1 vehicle. Międzylesie is the first station beyond the border.
- 025: every 4 h (Lichkov 13:16 / 17:16, Hanušovice 14:03), 1 vehicle.
- Ex32: every 4 h (Praha hl. n. 14:49, Międzylesie 18:49), on the real empty runs from and to Praha odstavné nádraží. The save has
  its track to Ústí nad Orlicí only: Full line and Built part.
- 270 Lanškroun: in the save already (Os270/2, every 60 with Also at, 2 trains); kept as one line: Česká Třebová :08 and :35,
  Lanškroun :31 and :00. Its two real patterns are built separately and merged into one line's entries (build_line below).
- 270 Zábřeh: in the save already (Os270/1, every 120, 1 train): Rudoltice v Čechách S:23, Zábřeh na Moravě L:10.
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

UO, LE, JA, LI, DL, KR, MK = 'Ústí nad Orlicí', 'Letohrad', 'Jablonné nad Orlicí', 'Lichkov', 'Dolní Lipka', 'Králíky', 'Moravský Karlov'
MI, HA = 'Międzylesie', 'Hanušovice'
PH, PO, JIH_V = 'Praha hl. n.', 'Praha odstavné nádraží', 'Vl.01435 PHAjih vj.'
CT, TR, RU, LA, ZA = 'Česká Třebová', 'Třebovice v Čechách', 'Rudoltice v Čechách', 'Lanškroun', 'Zábřeh na Moravě'
A_024, A_EX, A_270 = 'Ústí nad Orlicí – Letohrad – Lichkov', 'Praha – Międzylesie', 'Česká Třebová – Lanškroun / Zábřeh'
LEAVE = {60: 'Leave up to: automatic.', 120: 'Leave up to: 30 min.', 240: 'Leave up to: 30 min.'}

LINES = [
    {
        'id': 'l024', 'name': '024', 'area': A_024, 'svc': None, 'every': 60,
        'rep_out': '7163', 'rep_in': '7170', 'min_turn': 5,  # Moravský Karlov: in :55, out :01
        'wait_points': {('out', LE): 'crossing with the train to Ústí nad Orlicí', ('in', LE): 'crossing with the train to Moravský Karlov',
                        ('out', LI): 'crossing with the train to Ústí nad Orlicí', ('in', LI): 'crossing with the train to Moravský Karlov',
                        ('out', JA): 'crossing with Ex32 to Praha', ('in', JA): 'crossing with Ex32 to Międzylesie',
                        ('in', DL): 'waits for 025 from Lichkov', ('out', DL): 'crossing with 025 to Lichkov'},
        'notes': ['Every hour from Ústí nad Orlicí at :41 and from Moravský Karlov at :01.',
                  'Single track: the 024 trains cross each other at Letohrad and Lichkov, and Ex32 at Jablonné nad Orlicí (4 min going out, 7 min going back). At Dolní Lipka it crosses 025 (every 4 h): going back it waits 3 min there.',
                  'Turns: 6 min at Moravský Karlov, 23 min at Ústí nad Orlicí.',
                  'Vehicles: type not known yet.', LEAVE[60]],
    },
    {
        'id': 'l024m', 'name': '024 Międzylesie', 'area': A_024, 'svc': None, 'every': 120,
        'rep_out': '6284', 'rep_in': '6287',
        'wait_points': {},
        'notes': ['Every 2 h from Lichkov at L:35 and from Międzylesie (Poland, first station beyond the border) at L:16.',
                  'Turns: 1 h 33 min at Międzylesie, 12 min at Lichkov.',
                  'Vehicles: type not known yet.', LEAVE[120]],
    },
    {
        'id': 'l025', 'name': '025', 'area': A_024, 'svc': None, 'every': 240,
        'rep_out': '20503', 'rep_in': '20502', 'min_turn': 5,  # Hanušovice: in 13:55, out 14:03
        'wait_points': {('out', DL): 'crossing with 024 to Ústí nad Orlicí', ('in', DL): 'crossing with 024 to Moravský Karlov'},
        'notes': ['Every 4 h from Lichkov at 13:16 and 17:16, back from Hanušovice at 14:03.',
                  'Turns: 8 min at Hanušovice, 2 h 36 min at Lichkov. One train, as in reality.',
                  'Lichkov – Dolní Lipka is shared with 024: the trains cross at Dolní Lipka both ways.',
                  'Hanušovice is in okres Šumperk, on the Zábřeh – Jeseník line.',
                  'Vehicles: type not known yet.', LEAVE[240]],
    },
    {
        'id': 'lex32', 'name': 'Ex32', 'area': A_EX, 'svc': ['32', None], 'inv_svcs': {'32'}, 'every': 240, 'cat': 'EC', 'min_turn': 0,
        'legs': [{'raw': ('265', JIH_V, PH), 'route': ['DEPOT', PH], 'name': PO}, '265', '262', {'raw': ('262', PH, JIH_V), 'route': [PH, 'DEPOT'], 'name': PO}],
        'turns': [0, 10, 0, 5],
        'wait_points': {('265', 'Pardubice hl. n.'): 'important station', ('262', 'Pardubice hl. n.'): 'important station',
                        ('265', LI): 'border station', ('262', LI): 'border station'},
        'notes': ['The Praha – Wrocław trains, to the first station beyond the border: every 4 h from Praha hl. n. (6:49, 10:49, 14:49, 18:49; the real 8:49 is extra) and from Międzylesie (6:49, 10:49, 14:49, 18:49; the real 16:49 is extra).',
                  'Praha end on the real empty runs from and to Praha odstavné nádraží. It waits 1 h 39 min at Międzylesie.',
                  'Vehicles: EC Baltic Praha – Gdynia: ČD and PKP Intercity coaches behind a ČD locomotive (vagonweb, plan from 11 Dec 2026).', LEAVE[240]],
    },
    {
        'id': 'lex32-built', 'name': 'Ex32 (built part)', 'area': A_EX, 'svc': 'none', 'every': 240, 'cat': 'EC', 'min_turn': 0,
        'legs': [{'raw': ('265', JIH_V, PH), 'route': ['DEPOT', PH], 'name': PO}, {'cut': ('265', PH, UO)}, {'cut': ('262', UO, PH)},
                 {'raw': ('262', PH, JIH_V), 'route': [PH, 'DEPOT'], 'name': PO}],
        'turns': [0, 10, 0, 5], 'cut_at': [UO], 'temporary': 'built part', 'same_vehicles_as': 'Ex32',
        'inv_svcs': {'built part: the full line has the inventory'},
        'wait_points': {('265 Praha hl. n. – Ústí nad Orlicí', 'Pardubice hl. n.'): 'important station',
                        ('262 Ústí nad Orlicí – Praha hl. n.', 'Pardubice hl. n.'): 'important station'},
        'notes': ['The part the save has now: Praha hl. n. – Ústí nad Orlicí (Sp024/2 and Ex32/1, no trains yet).',
                  'It would wait 3 h 11 min at Ústí nad Orlicí. Not recommended: Praha – Ústí nad Orlicí has the Ex1 and R18 trains; build Ex32 when the track reaches Lichkov.',
                  'Vehicles: EC Baltic Praha – Gdynia: ČD and PKP Intercity coaches behind a ČD locomotive.', LEAVE[240]],
    },
    {
        'id': 'l270l', 'name': '270 Lanškroun', 'area': A_270, 'svc': None, 'every': 60,
        'rep_out': '12743', 'rep_in': '12742', 'min_turn': 5,  # Lanškroun: in :26, out :31
        'merge': {'id': 'l270l-2', 'name': '270 Lanškroun', 'area': A_270, 'svc': 'none', 'every': 60,
                  'rep_out': '12741', 'rep_in': '12740', 'min_turn': 5, 'wait_points': {}, 'notes': []},  # :35 / :00
        'wait_points': {},
        'notes': ['Two trains an hour each way: from Česká Třebová at :08 and :35, from Lanškroun at :31 and :00. Type them as Offset and Also at; each train keeps its own slot.',
                  'The round trip below is the :08 train; the :35 train runs Česká Třebová :35 – Lanškroun :54, back :00 – Česká Třebová :19.',
                  'Turns: 5 and 6 min at Lanškroun, 18 and 16 min at Česká Třebová.',
                  'Česká Třebová – Rudoltice v Čechách is the main line; Rudoltice – Lanškroun is single track.',
                  'Vehicles: ČD 841 RegioSpider, one unit (some days 841.2).', LEAVE[60]],
    },
    {
        'id': 'l270z', 'name': '270 Zábřeh', 'area': A_270, 'svc': [None, '7111'], 'every': 120,
        'rep_out': '3785', 'rep_in': '3786',
        'wait_points': {},
        'notes': ['Every 2 h from Rudoltice v Čechách at S:23 and from Zábřeh na Moravě at L:10, on the main line.',
                  'Turns: 23 min at Zábřeh na Moravě, 49 min at Rudoltice v Čechách.',
                  'Rudoltice v Čechách: the 270 Lanškroun train from Česká Třebová comes in 3 min before this one leaves, and the one to Česká Třebová leaves 4 min after it comes in.',
                  'Vehicles: ČD 841 RegioSpider, one unit.', LEAVE[120]],
    },
]

_build_line = base.build_line


def build_line(L, by_num, workday):
    """the shared builder's line, plus 'merge': a second real pattern on the same stops, typed as Also at on the same entries
    (270 Lanškroun: Česká Třebová :08 and :35). Each entry gets the other pattern's offset as Also at; vehicles add up."""
    x = _build_line(L, by_num, workday)
    if not L.get('merge'):
        return x
    y = _build_line(L['merge'], by_num, workday)
    delta = None
    for e in x['entries']:
        f = next(f for f in y['entries'] if (f['stop'], f['dir']) == (e['stop'], e['dir']))
        delta = (f['off'] - e['off']) % L['every'] if delta is None else delta
        slots = sorted({e['off'], f['off']} | set(e['also']) | set(f['also']))
        e['off'], e['also'] = slots[0], slots[1:]
        e['real'] = ' and '.join(sorted({e['real'].replace(' every hour', ''), f['real'].replace(' every hour', '')})) + ' every hour'
    x['vehicles'] += y['vehicles']
    # the page then shows the Also at column and "2 departures"; check_track runs the second train as the first one moved by
    # delta (exact at the first entry, Lanškroun :58 for the real :00). The line itself is not changed.
    x['L'] = dict(L, also=[delta])
    return x


base.build_line = build_line

STATE = {
    'l024': {'state': 'none', 'stations': [UO], 'save_line': None},
    'l024m': {'state': 'none', 'stations': [], 'save_line': None},
    'l025': {'state': 'none', 'stations': [], 'save_line': None},
    'lex32': {'state': 'part', 'stations': [PH, 'Praha-Libeň', 'Kolín', 'Pardubice hl. n.', UO], 'save_line': 2211},  # also Sp024/2 (18)
    'l270l': {'state': 'full', 'stations': [CT, TR, RU, LA], 'save_line': 671},
    'l270z': {'state': 'full', 'stations': [RU, 'Luková u Rudoltic v Čechách', 'Žichlínek', 'Krasíkov', 'Tatenice', 'Hoštejn', 'Lupěné', ZA], 'save_line': 670},
}

# --- every workday train that stops in okres Ústí nad Orlicí ------------------------------------------------------
OKRES = {'Zámrsk', 'Dobříkov u Chocně', 'Sruby', 'Choceň', 'Brandýs nad Orlicí', UO, 'Ústí nad Orlicí město', 'Dlouhá Třebová',
         CT, 'Semanín', TR, 'Anenská Studánka', 'Trpík', RU, LA, 'Luková u Rudoltic v Čechách', 'Žichlínek', 'Krasíkov', 'Tatenice',
         'Dvořisko', 'Slatina u Vysokého Mýta', 'Vysoké Mýto', 'Vysoké Mýto město', 'Džbánov', 'Hrušová', 'Újezd u Chocně', 'Plchůvky',
         'Dolní Libchavy', 'Černovír', 'Lanšperk', 'Hnátnice', 'Dolní Dobrouč', LE, 'Verměřovice', JA, 'Jamné nad Orlicí',
         'Těchonín', 'Mladkov', LI, DL, 'Králíky zastávka', KR, 'Dolní Orlice', 'Červená Voda', 'Červená Voda-Pod rozhlednou', MK,
         'Prostřední Lipka', 'Červený Potok', 'Podlesí', 'Lukavice v Čechách', 'Žamberk', 'Bohousová', 'Litice nad Orlicí', 'Sopotnice'}
BUILT = {}
ELSEWHERE = {
    '010 (Trains PID, l010; moves to Pardubicko)': '2841 5000 5001 5002 5004 5005 5006 5007 5008 5010 5011 5012 5013 5014 5016 5019 5021 5022 5023 '
        '5024 5025 5026 5027 5029 5030',
    '010S (Trains PID, l010s; on Svitavsko)': '5015 5017 5018 5020',
    '260 Os and 260 Sp (Trains PID, l260os, l260sp; on Svitavsko)': '1751 1752 1754 1755 1756 1757 1759 4760 4761 4765 4767 4769 4770 4771 4772 4774 4777 4778 4779',
    '260: short and single trains (Not modelled on Svitavsko)': '1750 4763 4764 4766 4782 4789',
    '017 Česká Třebová – Moravská Třebová (Svitavsko: l017, and its Not modelled list)': '24746 24750 24751 24752 24753 24754 24755 24756 24757 24758 24759 '
        '24760 24761 24762 24763 24765 24768 24769 24770 24771 24772 24773 24774 24775 24778 24779 24781 24782',
    '018 Choceň – Litomyšl / Vysoké Mýto město (Svitavsko: l018, l018v, and its Not modelled list)': '15000 15001 15002 15005 15006 15007 15008 15009 15010 '
        '15011 15012 15013 15015 15016 15018 15019 15020 15021 15022 15023 15024 15025 15032 15033 15034 15036 15037 15038 15039 15041 15042 15044 15045 '
        '15046 15047 15049 15050 15052 15053 15054 15056 15057 15058 15059',
    '261: Česká Třebová 12:04 – Svitavy – Skuteč (Not modelled on Svitavsko)': '15302',
    'Choceň – Týniště nad Orlicí (Rychnovsko, not designed yet)': '1881 5640 5641 5642 5643 5647 5648 5651 5652 5653 5654 5655 5656 5657 5660 5661 5662 5666 5667 5668',
    'Choceň – Týniště nad Orlicí – Náchod / Hronov / Dobruška (Náchodsko, not designed yet)': '1880 1882 1884 1885 1886 1887 1888 1889 1890 1891 1893 1895 1897 5130 5133 5646',
    'Hradec Králové – Týniště nad Orlicí – Letohrad (Rychnovsko, not designed yet)': '1821 1822 1823 1824 1825 1826 1827 1828 1829 1830 1831 1832 1833 1834 1835 '
        '1836 1837 1838 1839 1840 1841 1842 1844 1845 5151 5152',
    'R18 (Trains long distance: r18, r18l)': '882 883 884 886 887 888 889 890 891 893',
    'R19 (Trains long distance: r19; on Svitavsko)': '860 862 863 864 865 866 867 868 869 870 871 872 873 874 875 876 879',
    'Ex3 Budapest (Trains long distance: ld-ex3-budapest)': '270 272 273',
    'Ex3 Wien (Trains long distance: ld-ex3-wien)': '51 52 53 54 55 56 252 253 254 255 256 257 258 259',
    'Ex1 Čadca (Trains long distance: ld-ex1-cadca)': '140 141 142 143 144 145',
    'Ex1 Warszawa (Trains long distance: ld-ex1-warszawa)': '112 113 114 115 116 117',
    'Ex2 (Trains long distance: ld-ex2, ld-ex2w)': '120 121 122 123 124 125 126 127 128 129 220 221 222 223 521',
    'RJ Havířov (Trains long distance: rj-havirov)': '1001 1007 1009 1010 1016 1018',
    'RJ Čadca (Trains long distance: rj-cadca)': '1002 1003 1006 1008 1011 1012 1015 1017',
    'RJ Opava (Trains long distance: rj-opava)': '1004 1013',
    'LE Bratislava (Trains long distance: le-bratislava)': '1242 1245 1246',
    'LE Bohumín and Warszawa (Trains long distance: le-bohumin, le-krakow)': '1251 1252 1253 1254 1256 1257 1259 1260 1261 1262 1264 1265',
    'LE Čadca (Trains long distance: le-cadca)': '1255 1258 1263',
}
NOT_HERE = {
    '010: short trains and trains outside its 2-hour pattern (Not modelled on the 010 card)': '2840 5028 5031 5050 5053 5057 5070 5071 5075 5077',
    '018: single trains Vysoké Mýto město – Česká Třebová and back': '15026 15051 15061',
    '024: short trains to and from Letohrad, Jablonné nad Orlicí and Králíky (the hourly line covers them)': '7140 7142 7143 7144 7146 7147 7148 7149 7154 7162 7167 7173 7175 7177 7179 7180',
    '024 + 025: the Sp Ústí nad Orlicí – Hanušovice, one a day each way': '20501 20504',
    '270 Lanškroun: short trains Lanškroun – Rudoltice v Čechách, early, and Rudoltice 14:43 – Lanškroun': '12704 12707 12708 12733',
    '270 Zábřeh: through trains Zábřeh na Moravě – Česká Třebová (early) and Česká Třebová 14:27 – Zábřeh na Moravě': '3768 3771 3772 3783',
    'single long-distance trains, early, late or once a day (Not modelled on the long-distance sheet)':
        '177 250 251 442 443 520 546 547 576 577 578 579 861 877 885 892 894 895 896 897 898 899 1000 1005 1014 1019 1248 1250',
}


def okres_inventory(lines, okres=OKRES, name='Ústí nad Orlicí'):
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
    # 024: short trains and the Sp to Hanušovice
    (UO, LE), (UO, JA), (UO, KR), (UO, LI), (UO, DL),
    # 025: the 024 short trains to Králíky on Lichkov – Dolní Lipka
    (LI, DL),
    # 270 Lanškroun / Zábřeh: the short trains Lanškroun – Rudoltice, the through trains Zábřeh – Česká Třebová
    (LA, RU), (CT, RU), (CT, ZA), (CT, TR),
)
NOT_MODELLED = [
    '<b>024:</b> the short trains Ústí nad Orlicí – Letohrad, – Jablonné nad Orlicí and – Králíky (early, late, and Ústí 16:41 to Králíky); the Sp Ústí nad Orlicí 8:44 – Hanušovice and Hanušovice 18:03 – Ústí nad Orlicí, one a day each way.',
    '<b>270 Lanškroun:</b> the early short trains Lanškroun – Rudoltice v Čechách and Rudoltice 14:43 – Lanškroun (one train a day).',
    '<b>270 Zábřeh:</b> the early trains Zábřeh na Moravě – Česká Třebová (4:40, 5:50), Česká Třebová 5:01 – Zábřeh na Moravě and Česká Třebová 14:27 – Zábřeh na Moravě.',
    '<b>018:</b> Vysoké Mýto město – Česká Třebová (14:36, 22:12) and Česká Třebová 22:55 – Vysoké Mýto město.',
    '<b>Ex32:</b> the Praha 8:49 and Międzylesie 16:49 trains, outside the 4-hour pattern.',
]
SHARED = {
    A_024: ['From Ústí nad Orlicí every hour at :41 to Moravský Karlov. At Lichkov 024 Międzylesie (every 2 h) and 025 (every 4 h) start; Ex32 runs Ústí nad Orlicí – Lichkov – Międzylesie every 4 h.'],
    A_EX: ['Ex32 shares Praha – Pardubice – Ústí nad Orlicí with the long-distance lines and Ústí nad Orlicí – Lichkov with 024.'],
    A_270: ['From Česká Třebová to Lanškroun at :08 and :35. At Rudoltice v Čechách 270 Zábřeh starts every 2 h.'],
}

if __name__ == '__main__':
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:  # the table in jr27_notes/orlickoustecko.md
        for r, t in inv:
            o, d = r['stops'][0], r['stops'][-1]
            print(f"| {base.cat_of(r, {})} {r['num']} | {o['name']} {base.hm(o['dep'])} | {d['name']} {base.hm(d['arr'])} | {t} |")
        sys.exit()
    base.run(LINES, None, LISTED, shared=SHARED, not_modelled=NOT_MODELLED)

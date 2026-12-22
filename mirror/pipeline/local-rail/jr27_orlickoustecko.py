"""JR2027 part: the trains of okres Ústí nad Orlicí for the Orlickoústecko sheet (11 Dec 2026, reviewed 22 Dec 2026).

Cards: 024 (Ústí nad Orlicí – Letohrad – Lichkov – Králíky – Moravský Karlov), 024 Międzylesie (Lichkov – Międzylesie),
025 (Lichkov – Hanušovice), Ex32 (Praha – Pardubice – Ústí nad Orlicí – Lichkov – Międzylesie, the Wrocław trains),
270 Lanškroun (Česká Třebová – Lanškroun), 270 Zábřeh (Rudoltice v Čechách – Zábřeh na Moravě). No built card moves here.
Inventory, the save's state, splits and checks: jr27_notes/orlickoustecko.md.

JR2027, Mon–Fri 11–15 Jan 2027. okres_inventory() stops the build when a workday train that stops anywhere in okres Ústí nad Orlicí
is on no card of this part and not in ELSEWHERE / NOT_HERE.

Design:
- 024: hourly (Ústí nad Orlicí :41, Moravský Karlov :01), real 6-min turn at Moravský Karlov. 3 vehicles.
- 024 Międzylesie: every 2 h (Lichkov L:35, Międzylesie L:16), 1 vehicle. Międzylesie is the first station beyond the border.
- 024 Hanušovice (table 025 until 12 Dec 2026, in table 024 from the 2027 timetable; card id stays l025): every 4 h (Lichkov 13:16 / 17:16, Hanušovice 14:03), 1 vehicle. With 024 the four LINT 41 of Leo Express Tenders.
- Ex32: every 4 h (Praha hl. n. 14:49, Międzylesie 18:49), on the real empty runs from and to Praha odstavné nádraží. The save has its track
  to Ústí nad Orlicí only. No Built part: no real train of the line turns there, and it would stand 3 h 11 min in Ústí nad Orlicí.
- 270 Lanškroun: in the save (Os270/2, every 60 with Also at, 2 trains); kept as one line: Česká Třebová :08 and :35,
  Lanškroun :31 and :00. Its two real patterns are built separately and merged into one line's entries (build_line below).
- 270 Zábřeh: in the save (Os270/1, every 120, 1 train): Rudoltice v Čechách S:23, Zábřeh na Moravě L:10.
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

UO, LE, JA, LI, DL, KR, MK = 'Ústí nad Orlicí', 'Letohrad', 'Jablonné nad Orlicí', 'Lichkov', 'Dolní Lipka', 'Králíky', 'Moravský Karlov'
MI, HA = 'Międzylesie', 'Hanušovice'
PH, PO, JIH_V = 'Praha hl. n.', 'Praha odstavné nádraží', 'Vl.01435 PHAjih vj.'
CT, TR, RU, LA, ZA = 'Česká Třebová', 'Třebovice v Čechách', 'Rudoltice v Čechách', 'Lanškroun', 'Zábřeh na Moravě'
A_024, A_EX, A_270 = 'Ústí nad Orlicí – Letohrad – Lichkov', 'Praha – Międzylesie', 'Česká Třebová – Lanškroun / Zábřeh'
LEAVE = {60: 'Leave up to: automatic.', 120: 'Leave up to: 30 min.', 240: 'Leave up to: 30 min.'}

LICH = 'Lichkov needs four tracks: every 4 h at :28 both 024 trains, 024 Hanušovice and 024 Międzylesie stand there.'

LINES = [
    {
        'id': 'l024', 'name': '024', 'area': A_024, 'svc': None, 'every': 60,
        'rep_out': '7163', 'rep_in': '7170', 'min_turn': 5,  # Moravský Karlov: in :55, out :01
        'wait_points': {('out', LE): 'crossing with the train to Ústí nad Orlicí', ('in', LE): 'crossing with the train to Moravský Karlov',
                        ('out', LI): 'crossing with the train to Ústí nad Orlicí', ('in', LI): 'crossing with the train to Moravský Karlov',
                        ('out', JA): 'crossing with Ex32 to Praha', ('in', JA): 'crossing with Ex32 to Międzylesie',
                        ('in', DL): 'waits for 024 Hanušovice from Lichkov', ('out', DL): 'crossing with 024 Hanušovice to Lichkov'},
        'notes': ['Every hour from Ústí nad Orlicí at :41 and from Moravský Karlov at :01.',
                  'Single track: the 024 trains cross each other at Letohrad and Lichkov, and Ex32 at Jablonné nad Orlicí (4 min going out, 7 min going back). At Dolní Lipka it crosses 024 Hanušovice (every 4 h): going back it waits 3 min there.',
                  'Turns: 6 min at Moravský Karlov, 23 min at Ústí nad Orlicí.',
                  LICH,
                  'The real 16:41 ends at Králíky and the 19:41 at Letohrad.',
                  'Vehicles: Leo Express 846 (LINT 41), one unit of two cars.', LEAVE[60]],
    },
    {
        'id': 'l024m', 'name': '024 Międzylesie', 'area': A_024, 'svc': None, 'every': 120,
        'rep_out': '6284', 'rep_in': '6287',
        'wait_points': {},
        'notes': ['Every 2 h from Lichkov at L:35 and from Międzylesie (Poland, first station beyond the border) at L:16.',
                  'The real minutes change from train to train: Lichkov 13:50, 15:35, 17:35 and 19:15, Międzylesie 12:15, 15:12, 17:16 and 18:31.',
                  'Turns: 1 h 33 min at Międzylesie, 12 min at Lichkov.',
                  'Międzylesie needs two tracks: Ex32 stands there 17:10 – 18:49, and every 4 h, beside this train. The train is electric: both tracks, the line and its track at Lichkov need wires.',
                  'Vehicles: Koleje Dolnośląskie 45WE, one unit of five cars.', LEAVE[120]],
    },
    {
        'id': 'l025', 'name': '024 Hanušovice', 'area': A_024, 'svc': None, 'every': 240,
        'rep_out': '20503', 'rep_in': '20502', 'min_turn': 5,  # Hanušovice: in 13:55, out 14:03
        'wait_points': {('out', DL): 'crossing with 024 to Ústí nad Orlicí', ('in', DL): 'crossing with 024 to Moravský Karlov'},
        'notes': ['Every 4 h from Lichkov at 13:16 and 17:16, back from Hanušovice at 14:03.',
                  'Turns: 8 min at Hanušovice, 2 h 36 min at Lichkov. One train, as in reality.',
                  LICH,
                  'Lichkov – Dolní Lipka is shared with 024: the trains cross at Dolní Lipka both ways.',
                  'The real 18:03 from Hanušovice runs through to Ústí nad Orlicí; in the game people change to 024 at Lichkov (49 min).',
                  'Hanušovice is in okres Šumperk, on the Zábřeh – Jeseník line.',
                  '024 and 024 Hanušovice together use all four real units of this type.',
                  'Vehicles: Leo Express 846 (LINT 41), one unit of two cars.', LEAVE[240]],
    },
    {
        'id': 'lex32', 'name': 'Ex32', 'area': A_EX, 'svc': ['32', None], 'inv_svcs': {'32'}, 'every': 240, 'cat': 'EC', 'min_turn': 0,
        'legs': [{'raw': ('265', JIH_V, PH), 'route': ['DEPOT', PH], 'name': PO}, '265', '262', {'raw': ('262', PH, JIH_V), 'route': [PH, 'DEPOT'], 'name': PO}],
        'turns': [0, 10, 0, 5],
        'wait_points': {('265', 'Pardubice hl. n.'): 'important station', ('262', 'Pardubice hl. n.'): 'important station',
                        ('265', LI): 'border station', ('262', LI): 'border station'},
        'notes': ['The Praha – Wrocław – Gdynia trains, to the first station beyond the border: every 4 h from Praha hl. n. (6:49, 10:49, 14:49, 18:49) and from Międzylesie (6:49, 10:49, 14:49, 18:49).',
                  'Not in the game: the fifth pair, Praha 8:49 and Międzylesie 16:49. Every 2 h would need 4 trains.',
                  'Praha end on the real empty runs from and to Praha odstavné nádraží. It waits 1 h 39 min at Międzylesie.',
                  'Ústí nad Orlicí – Letohrad – Lichkov – Międzylesie needs wires for it, and Międzylesie two tracks: the 024 Międzylesie train stands there beside it.',
                  'The real night pair (Praha 18:49, Międzylesie 6:49) has a sleeping car more, in front; here both trains are the same.',
                  'Vehicles: PKP Intercity Vectron 5370 (in reality an EU200 from 14 March), two ČD Bdmpee233, a Bbdgmee236, an ARmpee829 (dining car) and a PKP Intercity A9emnouz.', LEAVE[240]],
    },
    {
        'id': 'l270l', 'name': '270 Lanškroun', 'area': A_270, 'svc': None, 'every': 60,
        'rep_out': '12743', 'rep_in': '12742', 'min_turn': 5,  # Lanškroun: in :26, out :31
        'merge': {'id': 'l270l-2', 'name': '270 Lanškroun', 'area': A_270, 'svc': 'none', 'every': 60,
                  'rep_out': '12741', 'rep_in': '12740', 'min_turn': 5, 'wait_points': {}, 'notes': []},  # :35 / :00
        'wait_points': {},
        'notes': ['Two trains an hour each way: from Česká Třebová at :08 and :35, from Lanškroun at :31 and :00. Type them as Offset and Also at; each train keeps its own slot. In the afternoon the real trains run every half hour only from about 15:00 to 17:30, and every hour otherwise.',
                  'The round trip below is the :08 train; the :35 train runs Česká Třebová :35 – Lanškroun :54, back :00 – Česká Třebová :19.',
                  'Turns: 5 and 6 min at Lanškroun, 18 and 16 min at Česká Třebová.',
                  'Česká Třebová – Rudoltice v Čechách is the main line; Rudoltice – Lanškroun is single track.',
                  'Vehicles: ČD 841 RegioSpider, one car (on some days 841.2), as in the save.', LEAVE[60]],
    },
    {
        'id': 'l270z', 'name': '270 Zábřeh', 'area': A_270, 'svc': [None, '7111'], 'every': 120,
        'rep_out': '3785', 'rep_in': '3786',
        'wait_points': {},
        'notes': ['Line number M11. Every 2 h from Rudoltice v Čechách at S:23 and from Zábřeh na Moravě at L:10, on the main line.',
                  'Turns: 23 min at Zábřeh na Moravě, 49 min at Rudoltice v Čechách.',
                  'Rudoltice v Čechách: the 270 Lanškroun train from Česká Třebová comes in 3 min before this one leaves, and the one to Česká Třebová leaves 4 min after it comes in.',
                  'Once a day the real unit goes on to Česká Třebová coupled to the 13:39 from Lanškroun, and comes back with the 14:27, which divides at Rudoltice; not in the game.',
                  'Vehicles: ČD 841 RegioSpider, one car, as in the save.', LEAVE[120]],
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

STATE = {  # the save of 22 Dec 2026 (registers/PAK/2026-12-22/save/, local-rail/data/raw/save/2026-12-22/full_export.json)
    'l024': {'state': 'none', 'stations': [UO], 'save_line': None},  # 10 tiles of the branch; Sp024/1 (17, Praha – Králíky) is empty
    'l024m': {'state': 'none', 'stations': [], 'save_line': None},
    'l025': {'state': 'none', 'stations': [], 'save_line': None},
    'lex32': {'state': 'none', 'stations': [PH, 'Praha-Libeň', 'Kolín', 'Pardubice hl. n.', UO], 'save_line': 2211},  # also Sp024/2 (18)
    'l270l': {'state': 'full', 'stations': [CT, TR, RU, LA], 'save_line': 671},
    'l270z': {'state': 'full', 'stations': [RU, 'Luková u Rudoltic v Čechách', 'Žichlínek', 'Krasíkov', 'Tatenice', 'Hoštejn', 'Lupěné', ZA], 'save_line': 670},
}
GAME = {
    'l024': 'Not in your save. The track ends 10 tiles after Ústí nad Orlicí.',
    'l024m': 'Not in your save: a new line.',
    'l025': 'Not in your save: a new line.',
    'lex32': 'Not in your save. Ex32/1 is a line for it without trains and times, Praha - Ústí nad Orlicí. Build it when the track reaches Międzylesie; until then it would have to turn at Ústí nad Orlicí, where no real train of it does.',
    'l270l': 'In your save: Os270/2 Česká Třebová - Lanškroun (2 trains). To type: entry 1, Česká Třebová: offset 6 → 8, also at 31 → 35; entry 4, Lanškroun: also at 28 → 31 (offset 0 stays).',
    'l270z': 'In your save: Os270/1 [M11] Rudoltice v/Č - Zábřeh n/M (1 train). To type: entry 1, Rudoltice v Čechách: offset 78 → 83; entry 8, Zábřeh na Moravě: offset 11 → 10; Leave up to 30 min on both (now automatic).',
}
DELETE = {
    17: 'Sp024/1 Praha hl.n. - Králíky is empty, and no train runs Praha – Králíky: delete it.',
    18: 'Sp024/2 Praha hl.n. - Wroclav has no trains and is the same run as Ex32/1: delete it.',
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
    '010 (Trains PID, l010, with the former 010S; on Pardubicko and Svitavsko)': '5015 5017 5018 5020 2841 5000 5001 5002 5004 5005 5006 5007 5008 5010 5011 5012 5013 5014 5016 5019 5021 5022 5023 '
        '5024 5025 5026 5027 5029 5030',
    '260 Os and 260 Sp (Trains PID, l260os, l260sp; on Svitavsko)': '1751 1752 1754 1755 1756 1757 1759 4760 4761 4765 4767 4769 4770 4771 4772 4774 4777 4778 4779',
    '260: short and single trains (Not modelled on Svitavsko)': '1750 4763 4764 4766 4782 4789',
    '017 Česká Třebová – Moravská Třebová (Svitavsko: l017, and its Not modelled list)': '24746 24750 24751 24752 24753 24754 24755 24756 24757 24758 24759 '
        '24760 24761 24762 24763 24765 24768 24769 24770 24771 24772 24773 24774 24775 24778 24779 24781 24782',
    '018 Choceň – Litomyšl / Vysoké Mýto město (Svitavsko: l018, l018v, and its Not modelled list)': '15000 15001 15002 15005 15006 15007 15008 15009 15010 '
        '15011 15012 15013 15015 15016 15018 15019 15020 15021 15022 15023 15024 15025 15032 15033 15034 15036 15037 15038 15039 15041 15042 15044 15045 '
        '15046 15047 15049 15050 15052 15053 15054 15056 15057 15058 15059',
    '261: Česká Třebová 12:04 – Svitavy – Skuteč (Not modelled on Svitavsko)': '15302',
    'Choceň – Týniště nad Orlicí (pages of the Královéhradecký kraj)': '1881 5640 5641 5642 5643 5647 5648 5651 5652 5653 5654 5655 5656 5657 5660 5661 5662 5666 5667 5668',
    'Choceň – Týniště nad Orlicí – Náchod / Hronov / Dobruška (pages of the Královéhradecký kraj)': '1880 1882 1884 1885 1886 1887 1888 1889 1890 1891 1893 1895 1897 5130 5133 5646',
    'Hradec Králové – Týniště nad Orlicí – Letohrad (pages of the Královéhradecký kraj)': '1821 1822 1823 1824 1825 1826 1827 1828 1829 1830 1831 1832 1833 1834 1835 '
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
    '010: short trains and trains outside its 2-hour pattern (Not modelled on the 010 card)': '2840 5028 5031 5050 5053 5057',
    '010: Choceň – Česká Třebová and Ústí nad Orlicí – Česká Třebová, early': '5070 5071 5075 5077',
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
    '<b>024:</b> the short trains Ústí nad Orlicí – Letohrad, – Jablonné nad Orlicí and – Králíky (early, late, Letohrad 13:00 – Ústí nad Orlicí and Ústí nad Orlicí 16:41 – Králíky); the Sp Ústí nad Orlicí 8:44 – Hanušovice and Hanušovice 18:03 – Ústí nad Orlicí, one a day each way.',
    '<b>270 Lanškroun:</b> the early short trains Lanškroun – Rudoltice v Čechách (5:03, 6:08), Rudoltice 5:15 – Lanškroun and Rudoltice 14:43 – Lanškroun, one a day each. Fridays only: Česká Třebová 13:35 – Lanškroun, Lanškroun 14:00 – Česká Třebová.',
    '<b>270 Zábřeh:</b> the early trains Zábřeh na Moravě – Česká Třebová (4:40, 5:50), Česká Třebová 5:01 – Zábřeh na Moravě and Česká Třebová 14:27 – Zábřeh na Moravě.',
    '<b>010:</b> on Pardubicko and Svitavsko. Not in the game: Choceň 4:13 and 6:01 – Česká Třebová, Česká Třebová 5:27 – Choceň and Ústí nad Orlicí 8:44 – Česká Třebová; 010 runs there every hour.',
    '<b>017, 018 and 260:</b> on Svitavsko.',
    '<b>Ex32:</b> the Praha 8:49 and Międzylesie 16:49 trains, outside the 4-hour pattern.',
    '<b>Choceň – Týniště nad Orlicí – Náchod and Hradec Králové – Letohrad:</b> on the pages of the Královéhradecký kraj.',
]
SHARED = {
    A_024: ['From Ústí nad Orlicí every hour at :41 to Moravský Karlov. At Lichkov 024 Międzylesie (every 2 h) and 024 Hanušovice (every 4 h) start; Ex32 runs Ústí nad Orlicí – Lichkov – Międzylesie every 4 h.'],
    A_EX: ['Ex32 shares Praha – Pardubice – Ústí nad Orlicí with the long-distance lines and Ústí nad Orlicí – Lichkov with 024.'],
    A_270: ['From Česká Třebová to Lanškroun at :08 and :35. At Rudoltice v Čechách 270 Zábřeh starts every 2 h.'],
}

if __name__ == '__main__':
    for L in LINES:
        if L['id'] in GAME:
            L['notes'] = L['notes'] + [GAME[L['id']]]
    b_, w_ = base.load()
    inv = okres_inventory([base.build_line(L, b_, w_) for L in LINES])
    if '--inventory' in sys.argv:  # the table in jr27_notes/orlickoustecko.md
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

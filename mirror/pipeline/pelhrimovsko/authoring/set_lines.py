"""The line designs of the Pelhřimovsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 22 Dec 2026 (timetable of Tue 12 Jan 2027) as plain lines there and back: two rows for one pair of ends, an interval where 4 or more trips run each way
12:00-20:00, the real minutes every 480 where 3 or fewer do; the reasoning is in method-check-2026-12-22.md, the texts in texts.py.
row() types one row: its road is one real trip (path), or real trips joined end to end (path=[(line, trip, from, to[, minutes to the end where the bus stands there]), ...]).
Stop names are exact, so a renamed stop stops the run. Trips of 250 are named 'licence/number' (its two licences share numbers).
The town lines 1-4 and the coach 350410 are built in the game: built() copies them value by value from the published sheet (../pelhrimov/data/derived/schedule.json); never edit them here.
401, 406, 865 (with 866) and 867 are on the Benešovsko page (401, 406 and 866 built): not typed here.
Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
CUR = None
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
def trip(L, sp):
    """one real trip: its number, or 'licence/number' where licences of one line share numbers"""
    lc, n = str(sp).split('/') if '/' in str(sp) else ('', sp)
    hit = [t for t in T[L] if t['lic'].startswith(lc) and t['sp'] == int(n)]
    assert len(hit) == 1, f'{L} trip {sp}: {len(hit)} trips'
    return hit[0]
def part(L, sp, a, b):
    """the stops of a real trip from a to b and the minutes to each (first call at a, last call at b)"""
    t = trip(L, sp); assert a in t['S'], (L, sp, a, t['S']); i = t['S'].index(a)
    j = len(t['S']) - 1 - t['S'][::-1].index(b) if b in t['S'] else -1
    assert j > i, (L, sp, a, b, t['S'])
    return t['S'][i:j + 1], [m - t['times'][i] for m in t['times'][i:j + 1]]
def road(path, fr, to):
    if not isinstance(path, list): path = [(CUR, path, fr, to)]
    st, tm = [], [0]
    for p in path:
        s, m = part(*p[:4]); m = m[:-1] + [p[4]] if len(p) > 4 else m; assert not st or s[0] == st[-1], (st[-1], s[0])
        tm = tm + [tm[-1] + x for x in m[1:]]; st = st + s[1:] if st else s
    assert st[0] == fr and st[-1] == to, (fr, to, st[0], st[-1])
    return st, tm
def row(fr, to, at, path, knot=None, lay=2, lines=None, **k):
    """one timed row: at = its minutes ('H:MM') at fr, or at the stop `knot` on the way (then the slot at fr is worked back by the running time fr -> knot)"""
    st, tm = road(path, fr, to); at = at if isinstance(at, list) else [at]; assert len(at) <= 8
    d = dict(fr=fr, to=to, stops=st, rt=tm[-1], lay=lay)
    if knot: d.update(knot=knot, knot_at=at, knot_rt=tm[st.index(knot)])
    else: d['at'] = at
    if lines: d['lines'] = lines
    d.update(k); return d
def back(fr, to, rt, note='empty, no stops on the way'):
    """an untimed row: the bus goes to where its next trip starts"""
    return dict(fr=fr, to=to, stops=[fr, to], rt=rt, note=note, untimed=True, empty=True)
DAY = ['12:00', '20:00']                                 # the window of a row with the real minutes: the whole afternoon
def sim(name, every, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs)); w = window or (DAY if every == 480 else None)
    if w: d['window'] = w
    return d
def line(L, core, *sims, anchor=None):
    al = {s for tr in T.values() for t in tr for s in t['S']}
    for x in core: assert x in al, (L, x)
    LINES[L] = dict(core=core, note='', sim=list(sims), **({'anchor': anchor} if anchor else {}))
OLD = json.load(open(os.path.join(PIPE, 'pelhrimov', 'data', 'derived', 'schedule.json'), encoding='utf-8'))
def built(L, old, core, roads=None):
    """a line built in the game: every Simutrans line of the published sheet with its typed values, stops and running times (nem.I / II = nemocnice I / II, as the stops are named in the game);
    roads: the stop lists of the January timetable where it differs (350410: the change list is INGAME in texts.py)"""
    LINES[L] = dict(core=core, note='', sim=[dict(name=s['name'], every=s['every'], window=['12:00', '20:00'],
        legs=[dict(fr=g['fr'], to=g['to'], stops=road_ or [z.replace('nem.I', 'nemocnice I') for z in g['stops']], rt=g['rt'], lay=g['lay'], at=[hm(r) for r in g['real']]) for g, road_ in zip(s['legs'], roads or [None] * 9)]) for s in OLD[old]['sim']])

# ------------------------------------------------------------------------------------------------ stops
PA, PH, HA, HP, HPO = 'Pelhřimov, autobusové nádraží', 'Pelhřimov, Pražská', 'Humpolec, autobusové nádraží', 'Humpolec, Poliklinika', 'Humpolec, pošta'
HB, PC, JI = 'Havlíčkův Brod, Dopravní terminál', 'Pacov, autobusové nádraží', 'Jihlava, autobusové nádraží'
KA, KZ, NC, CE, TA = 'Kamenice nad Lipou, autobusové nádraží', 'Kamenice nad Lipou, železniční stanice', 'Nová Cerekev, náměstí', 'Černovice, náměstí', 'Tábor, autobusové nádraží'
PO, ZI, HC, HZ = 'Počátky, autobusové nádraží', 'Žirovnice, náměstí', 'Horní Cerekev, náměstí', 'Horní Cerekev, železniční stanice'
JH, NV, NT, ST, SM = 'Jindřichův Hradec, Pravdova', 'Nová Včelnice, náměstí', 'Nová Včelnice, TEBO a.s.', 'Studená, ulice 1. máje, autobusová stanice', 'Studená, Masokombinát'
NR, RO, VY = 'Nový Rychnov', 'Praha, Roztyly', 'Vyskytná'

# ------------------------------------------------------------------------------------------------ built in the game: town lines 1-4, coach 350410
built('355001', '1', ['Pelhřimov, silo', PA, 'Pelhřimov, Táborská', 'Pelhřimov, Starý Pelhřimov'])
built('355002', '2', ['Pelhřimov, silo', PA, 'Pelhřimov, Táborská'])
built('355003', '3', [PA])
built('355004', '4', ['Pelhřimov, silo', PA, 'Pelhřimov, Osvobození I'])
built('410', '350410', [PA, HA, RO], roads=[part('410', 3, PA, RO)[0], part('410', 6, RO, PA)[0]])

# ------------------------------------------------------------------------------------------------ Humpolec
CUR = '250'
line(CUR, [PA, HA, HP, HB],
 sim('250', 60, row(PA, HB, '16:43', 37), row(HB, PA, '16:12', 36)),
 sim('250 Humpolec', 120, row(PA, HP, '15:13', 33), row(HP, PA, '14:07', 2)))

CUR = '254'; DM = 'Dolní Město, pošta'
line(CUR, [HA, 'Kaliště [PE]', DM],
 sim('254', 480, row(HA, DM, ['12:28', '16:28'], 15), row(DM, HA, ['13:03', '17:03'], 10), row(HA, DM, ['14:58', '18:28'], 11), row(DM, HA, ['15:33', '19:03'], 14)))

CUR = '256'; BU, KE, SE, SY = 'Budíkov', 'Kejžlice', 'Senožaty, obecní úřad', 'Syrov'
line(CUR, [HA, BU, SE],
 sim('256', 120, row(HA, BU, '12:25', 18), row(BU, SE, '12:54', 17), row(SE, HPO, '13:32', 20), back(HPO, HA, 4)),
 sim('256 Kejžlice', 480, row(HA, KE, '13:55', 22), row(KE, SY, '14:34', 19), row(SY, HPO, '15:22', 28, lay=1), back(HPO, HA, 4)))

CUR = '257'; SV = 'Svépravice'
line(CUR, [HA, 'Sedlice', SV],
 sim('257', 120, row(HA, SV, '12:30', 7), row(SV, HA, '13:01', 8)))

CUR = '259'; MY = 'Mysletín'
line(CUR, [PA, 'Zachotín', MY, HA],
 sim('259', 240, row(PA, HA, '12:30', 10), row(HA, PA, '17:32', [('259', 17, HA, MY), ('259', 15, MY, PA)], core_to=MY), row(PA, HA, '14:38', 14), row(HA, PA, '15:32', 15)))

CUR = '270'; SN = 'Světlá nad Sázavou, železniční stanice'
line(CUR, [PC, 'Hořepník', 'Želiv, restaurace Na Želivce', HA, 'Dolní Město, pošta', SN],
 sim('270', 240, row(PC, SN, ['13:10', '14:30'], 13), row(SN, PC, ['12:21', '15:01'], 20)),
 sim('270 Lesná', 240, row(PC, SN, '15:50', [('270', 7, PC, HA), ('270', 13, HA, SN)], core_to=HA), row(SN, PC, '13:41', [('270', 20, SN, HPO), ('270', 18, HPO, PC)], core_to=HA)))

# ------------------------------------------------------------------------------------------------ Pacov, Želiv, Nová Cerekev, Černovice
CUR = '301'; LU = 'Lukavec [PE]'
line(CUR, [PA, 'Hořepník', LU],
 sim('301', 240, row(PA, LU, '12:33', 5), row(LU, PA, '14:23', 10)),
 sim('301 Rovná', 240, row(PA, LU, '14:33', 7), row(LU, PA, '12:23', 8)))

CUR = '305'
line(CUR, [PC, 'Leskovice, obec', NC],
 sim('305', 120, row(PC, NC, '13:18', 3), row(NC, PC, '14:03', 6)))

CUR = '258'; ZL, ZH = 'Želiv, restaurace Na Želivce', 'Želiv, Lhotice'
line(CUR, [PA, SV, ZL, ZH],
 sim('258', 120, row(PA, ZH, '12:37', 7), row(ZH, PA, '13:37', 8)))

CUR = '280'
line(CUR, [PA, NC, CE],
 sim('280', 120, row(PA, CE, '12:38', 9), row(CE, PA, '12:37', 12)),
 sim('280 Nová Cerekev', 480, row(PA, NC, ['13:38', '15:38'], 11), row(NC, PA, ['14:00', '16:00'], 14)))

CUR = '304'; PS = 'Pacov, strojírny'
line(CUR, [PC, 'Obrataň, železniční stanice', CE],
 sim('304', 120, row(PS, CE, '14:11', 5, knot=PC), row(CE, PS, '13:25', 8, core_to=PC)))

CUR = '923'; RD = 'Rodná'
line(CUR, [PC, RD],
 sim('923', 120, row(PC, RD, '13:30', 3), row(RD, PC, '14:04', 6)))

# ------------------------------------------------------------------------------------------------ Kamenice nad Lipou
CUR = '281'; MN, LV = 'Mnich', 'Libkova Voda'
line(CUR, [PA, 'Libkova Voda', 'Božejov', KA, MN],
 sim('281 + 287', 120, row(PA, MN, '15:01', [('281', 11, PA, KA, 43), ('287', 15, KA, MN)], core_to=KA, lines=['281', '287']),
     row(MN, PA, '14:01', [('287', 12, MN, KA, 17), ('281', 10, KA, PA)], core_to=KA, lines=['281', '287'])),
 sim('281 Libkova Voda', 480, row(PA, LV, ['13:40', '14:40', '15:40'], 13), row(LV, PA, ['14:07', '15:01', '16:01'], 16)))
CUR = '287'
line(CUR, [KZ, KA, MN],
 sim('287', 480, row(KZ, MN, '14:36', 13), row(MN, KZ, '15:05', 2, core_to=KA)))

CUR = '285'
line(CUR, [KA, 'Těmice', NC],
 sim('285', 120, row(KA, NC, '13:21', 7), row(NC, KA, '16:05', 8)))

CUR = '286'
line(CUR, [KZ, KA, 'Lidmaň', CE],
 sim('286', 480, row(KZ, CE, ['11:46', '14:21', '16:21'], 5, knot=KA), row(CE, KZ, ['12:20', '15:12', '17:00'], 2, core_to=KA)))

CUR = '924'
line(CUR, [KA, CE, 'Chýnov, náměstí', TA],
 sim('924', 120, row(KA, TA, '13:50', 13), row(TA, KA, '13:08', 10)),
 sim('924 14:18', 480, row(KA, TA, '12:50', 13), row(TA, KA, '14:18', 12)))

CUR = '292'
line(CUR, [KZ, KA, 'Častrov', HC, HZ],
 sim('292', 120, row(KZ, HZ, '14:27', 11), row(HZ, KZ, '14:38', [('292', 14, HZ, KA), ('292', 2, KA, KZ)], core_to=KA)))

CUR = '310'
line(CUR, [HC, 'Horní Ves', PO, ZI, KA, KZ],
 sim('310', 60, row(HC, KZ, '15:25', [('310', 13, HC, KA), ('310', 1, KA, KZ)], core_to=KA), row(KZ, HC, '14:40', 22, knot=KA)))

CUR = '905'
line(CUR, [PA, 'Ústrašín', 'Božejov', KA, NV, JH],
 sim('905', 120, row(PA, JH, '16:34', [('905', 44, PA, NV), ('905', 28, NV, JH)]), row(JH, PA, '14:09', 29), row(PA, JH, '13:49', 32), row(JH, PA, '17:09', 41)),
 sim('905 Nová Včelnice', 60, row(JH, NV, '13:27', 27), row(NV, JH, '13:02', 26)))

# ------------------------------------------------------------------------------------------------ Počátky, Žirovnice
CUR = '290'
line(CUR, [PA, 'Častrov', ZI, PO],
 sim('290', 120, row(PA, PO, '12:34', 7), row(PO, PA, '12:31', 8)))

CUR = '294'
line(CUR, [PO, ZI, 'Častrov, Jakubín'],
 sim('294', 480, row(PO, PO, ['13:28', '15:18'], 2)))

CUR = '925'; SZ, PP = 'Stojčín, železniční stanice', 'Popelín'
line(CUR, [PA, PO, ZI, SZ, PP],
 sim('925 + 929', 120, row(PA, JH, '12:35', [('925', 11, PA, PO, 37), ('929', 9, PO, JH)], core_to=PO, lines=['925', '929']),
     row(JH, PA, '14:13', [('929', 4, JH, PO, 37), ('925', 22, PO, PA)], core_to=PO, lines=['929', '925'])),
 sim('925', 120, row(PA, PP, '13:35', 13, core_to=SZ), row(PP, PO, '14:36', 60, lay=1), row(PO, SZ, '13:00', 63), row(SZ, PA, '13:30', 20)))

CUR = '926'
line(CUR, [PO, 'Horní Dubenky', ST, SM],
 sim('926', 120, row(PO, SM, '12:23', 7, core_to=ST), row(SM, PO, '13:06', 8, knot=ST)))
CUR = '927'
line(CUR, [PO, 'Panské Dubenky', ST, SM],
 sim('927', 120, row(PO, SM, '13:23', 7, core_to=ST), row(SM, PO, '14:11', 10, knot=ST)))

CUR = '928'; KM = 'Kamenný Malíkov'
line(CUR, [ZI, KM, NV, NT],
 sim('928', 480, row(ZI, NT, ['14:18', '16:18'], 11), row(NT, ZI, ['14:38', '16:38'], 12)),
 sim('928 Kamenný Malíkov', 480, row(ZI, NT, '12:18', 7), row(NT, NT, '12:53', [('928', 8, NT, KM), ('928', 9, KM, NT)], core_to=KM), row(NT, ZI, '13:20', 10)))

# ------------------------------------------------------------------------------------------------ Pelhřimov east and south
CUR = '300'
VL, KM_ = 'Vysoká Lhota, rozcestí 1.0', 'Kámen [PE]'
line(CUR, [JI, VY, PA, 'Leskovice, obec', PC],
 sim('300', 60, row(JI, PC, '12:40', [('300', 17, JI, VL), ('300', 3, VL, KM_, 8), ('300', 17, KM_, PC)]), row(PC, JI, '15:47', 32)),
 sim('300 rychlík', 120, row(JI, PA, '13:10', 19), row(PA, JI, '14:04', 26)))

CUR = '302'
line(CUR, [PA, 'Krasíkovice'], sim('302', 480, row(PA, PA, '14:40', 2)))

CUR = '320'; RH = 'Rohozná'
line(CUR, [PA, NR, RH], sim('320', 120, row(PA, RH, '12:35', 7), row(RH, PA, '13:25', 8)))

CUR = '321'
line(CUR, [PA, VY, NR],
 sim('321', 480, row(PA, NR, ['13:35', '15:35', '17:35'], 5), row(NR, PA, ['12:55', '14:55', '16:25'], 6)),
 sim('321 Jankov', 480, row(NR, NR, ['14:24', '16:55'], [('321', 8, NR, VY, 21), ('321', 7, VY, NR)], core_to='Jankov, obec')))

CUR = '323'
line(CUR, [HC, NR], sim('323', 480, row(HC, NR, ['12:40', '15:15', '16:15'], 3), row(NR, HC, ['12:25', '14:28', '15:30'], 4)))

CUR = '324'
line(CUR, [PA, 'Pavlov [PE]', HC, HZ],
 sim('324', 480, row(PA, HZ, ['12:43', '14:43', '17:43'], 5, core_to=HC), row(HZ, PA, ['13:32', '15:32', '18:32'], 6)))

CUR = '325'
line(CUR, [PA, 'Dobrá Voda, obec', HC],
 sim('325', 480, row(PA, HC, ['14:38', '16:38'], 13), row(HC, PA, ['15:59', '17:05'], 14)),
 sim('325 Vokov', 480, row(PA, HC, ['13:38', '15:38'], 15), row(HC, PA, ['12:59', '14:57'], 12)))

CUR = '326'; ZV = 'Žirov'
line(CUR, [PA, 'Střítež pod Křemešníkem', ZV],
 sim('326', 480, row(PA, ZV, ['14:42', '16:32'], 3), row(ZV, PA, ['15:15', '17:05'], 6)))

# ------------------------------------------------------------------------------------------------ coaches
CUR = '430'; CB = 'České Budějovice, autobusové nádraží'
line(CUR, [PH, PA, KA, JH, CB],
 sim('350430', 480, row(PH, CB, '12:05', 1), row(CB, PA, '15:40', 4), back(PA, PH, 4)))
CUR = '804'
line(CUR, [RO, HP, KA],
 sim('350804', 480, row(RO, KA, '12:45', 4), row(KA, RO, '14:50', 3)))

# ------------------------------------------------------------------------------------------------ the card sentence of each Simutrans line: interval, buses, ends, minutes and running times from the typed values
SHORT = {PA: 'Pelhřimov', HA: 'Humpolec', HP: 'Humpolec, Poliklinika', HPO: 'Humpolec, pošta', HB: 'Havlíčkův Brod', PC: 'Pacov', PS: 'Pacov, strojírny', JI: 'Jihlava', KA: 'Kamenice', KZ: 'Kamenice, railway station', NC: 'Nová Cerekev',
         CE: 'Černovice', TA: 'Tábor', PO: 'Počátky', ZI: 'Žirovnice', HC: 'Horní Cerekev', HZ: 'Horní Cerekev, railway station', JH: 'Jindřichův Hradec', NV: 'Nová Včelnice', NT: 'Nová Včelnice, TEBO', SM: 'Studená, Masokombinát', DM: 'Dolní Město',
         SE: 'Senožaty', SN: 'Světlá, railway station', ZH: 'Lhotice', SZ: 'Stojčín', RO: 'Praha, Roztyly', PH: 'Pelhřimov, Pražská', CB: 'České Budějovice', KM: 'Kamenný Malíkov'}
def need(P_, legs):
    rows = [dict(every=1, real=[0]) if g.get('untimed') else dict(every=P_, real=sorted({(lib.tmin(x) - g.get('knot_rt', 0)) % P_ for x in g.get('at') or g['knot_at']})) for g in legs]
    if len({g['fr'] for g in legs}) == len(legs):
        tl = []
        for i, g in enumerate(legs):
            pv, nx = legs[i - 1], legs[(i + 1) % len(legs)]
            tl.append((g['fr'], g['to'], [(r + pv['rt']) % P_ for r in rows[i - 1]['real']] if g.get('untimed') else rows[i]['real'], g['rt'], 0 if nx.get('untimed') else nx['lay']))
        try: return lib.buslib.slot_need(P_, tl)[0]
        except ValueError: pass
    k = next(i for i, g in enumerate(legs) if not g.get('untimed')); legs, rows = legs[k:] + legs[:k], rows[k:] + rows[:k]
    return lib.pattern_need(rows, [g['rt'] for g in legs], [0 if g.get('untimed') else g['lay'] for g in legs], 960)[0]
def times(g, P_):
    """the departures of a row as the card says them: ':43', ':34 in even hours', or the times between 12:00 and 20:00"""
    q = sorted({(lib.tmin(x) - g.get('knot_rt', 0)) % P_ for x in g.get('at') or g['knot_at']})
    if 60 % P_ == 0: return ' and '.join(':%02d' % x for x in q)
    if P_ == 120 and len(q) == 1: return ':%02d in %s hours' % (q[0] % 60, 'odd' if q[0] // 60 % 2 else 'even')
    v = [hm(m) for m in range(720, 1200) if m % P_ in q] if P_ < 480 else [hm(lib.tmin(x) - g.get('knot_rt', 0)) for x in g.get('at') or g['knot_at']]; v = [hm(lib.tmin(x) + 960) if P_ == 480 and lib.tmin(x) < 240 else hm(lib.tmin(x) + 480) if P_ == 480 and lib.tmin(x) < 480 else x for x in v]; return ' and '.join([', '.join(v[:-1]), v[-1]] if len(v) > 1 else v)
def say(s, via, tail=''):
    """via: per timed row the places on the way ('' = none)"""
    P_, legs = s['every'], s['legs']; run = [g for g in legs if not g.get('untimed')]; n = need(P_, legs); town = s['name'] in ('1', '2', '3 via nádraží', '3 via Pod Floriánem', '4'); nm = lambda x: ('bus station' if x == PA else x.replace('Pelhřimov, ', '')) if town else SHORT.get(x, x); part = []
    for i, (g, v) in enumerate(zip(run, via)):
        a, b = nm(g['fr']), nm(g['to']); back_ = len(run) == 2 and i == 1 and g['to'] == run[0]['fr'] and g['fr'] == run[0]['to']
        part.append(f"{a} {times(g, P_)} back" + ((' ' if v.startswith('the same way') else ' by ') + v if v else '') + f", {g['rt']} minutes" if back_ else f"{a} {times(g, P_)}" + (f" – {v}" if v else '') + f" – {b}, {g['rt']} minutes")
    return f"Every {P_}, {n} bus{'' if n == 1 else 'es'}: " + '; '.join(part) + '.' + (' ' + tail if tail else '')

F = os.path.join(ROOT, 'authoring', 'texts.py'); TEXT, CHECKS, EXC, UNMOD, STATE, INGAME = {}, [], {}, {}, [], {}
exec(open(F, encoding='utf-8').read())     # notes, whys, checks: TEXT {line: (note, [(via per row, tail) per Simutrans line])}, CHECKS, EXC, UNMOD, STATE
for L, x in LINES.items():
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, (via, tail) in zip(x['sim'], w):
        assert len(via) == sum(not g.get('untimed') for g in s['legs']), (s['name'], via); s['why'] = say(s, via, tail)
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
c['ingame_changes'] = dict(title='In the game: changes', items=[dict(card=k, label=c['line_labels'].get(k, k), lines=v) for k, v in INGAME.items()])
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']), 'buses:', sum(need(s['every'], s['legs']) for x in LINES.values() for s in x['sim']))

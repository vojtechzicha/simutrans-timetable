"""The line designs of the Jihlavsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed on 22 Dec 2026, corrected after the review on 23 Dec, by the rules for simplified cards (kb/rules/bus-sheets.md; timetable of Tue 12 Jan 2027): a line is one pair of ends in two rows, on a plain interval where 4 or
more trips run each way 12:00-20:00, else every 480 on the real minutes; the reasoning is in method-check-2026-12-22.md. The run-ons are in through-links.tsv.
R() is one row: ends, minute(s), the real trip whose road and running time it takes. PN() joins pieces of real trips. thr() is a row that runs straight on under another number. two() is a
Simutrans line; its card sentence, bus count and times are worked out from the typed values. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.
A trip is named by its number, or by 'licence/number' where two licences of one line share trip numbers. The texts are in authoring/texts.py. Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}; CUR = None; COUNT = {}; KN_ = []
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
def S(key, L=None):
    pool = sorted({s for t in T[L or CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def trip(sp, L=None):
    L = L or CUR
    if isinstance(sp, str) and '/' in sp: lc, n = sp.split('/'); hit = [t for t in T[L] if t['lic'] == lc and t['sp'] == int(n)]
    else: hit = [t for t in T[L] if t['sp'] == int(sp)]
    assert len(hit) == 1, f'{L} trip {sp}: {len(hit)} trips'
    return hit[0]
def road(sp, fr, to, L=None):
    """the stops and minutes of a real trip between two of its stops (its first call at fr, its last at to)"""
    t = trip(sp, L); i = t['S'].index(fr); j = len(t['S']) - 1 - t['S'][::-1].index(to)
    assert i < j, (L or CUR, sp, fr, to); return t['S'][i:j + 1], t['times'][j] - t['times'][i]
def PN(fr, *q):
    """PN(from, trip, to, trip, to, ...): each piece is the road of the real trip that runs there"""
    st, rt, a = [], 0, S(fr)
    for sp, b in zip(q[::2], q[1::2]): x = road(sp, a, S(b)); st += x[0][1:] if st else x[0]; rt += x[1]; a = S(b)
    return st, rt
def R(fr, to, at, by, lay=2, rt=None, L=None, **k):
    """one row: leaves fr at the minute(s) `at` ('14:20' or '13:10 15:25'); `by` = the real trip it follows, or PN(...); tp = a timing point on the way (real - 60)"""
    f, o = S(fr, L), S(to, L); st, r = by if isinstance(by, tuple) else road(by, f, o, L)
    assert st[0] == f and st[-1] == o, (CUR, fr, to, st[0], st[-1])
    # how the card reads the real trips of the row: core_to (a trip that gets there counts), knot (read at a stop on the way), via / notvia / starts / only
    for x in ('via', 'notvia'):
        if x in k: k[x] = [S(v, L) for v in k[x]]
    if 'core_to' in k: k['core_to'] = S(k['core_to'], L)
    if 'knot' in k: z = k['knot'] = S(k['knot'], L); m = next(road(sp_, f, z, L)[1] for sp_ in ([by] if not isinstance(by, tuple) else KN_) if z in trip(sp_, L)['S']); k.update(knot_rt=m, knot_at=[hm(lib.tmin(v) + m) for v in at.split()])
    d = dict(fr=f, to=o, stops=st, rt=rt or r, lay=lay, at=at.split(), **k)
    if L: d['lines'] = [L]
    return d
def thr(fr, to, by, L):
    """the bus runs straight on under the number L: no time at the stop where the number changes"""
    f, o = S(fr, L), S(to, L); st, r = road(by, f, o, L); return dict(fr=f, to=o, untimed=True, stops=st, rt=r, lines=[L], board=True, note=f'numbered {L} from here, passengers stay on')
def slots(g, P, a=720, b=1200): return [m for m in range(a, b) if any((m - lib.tmin(x)) % P == 0 for x in g['at'])]
def need(P, legs):
    rows = [dict(every=1, real=[0]) if g.get('untimed') else dict(every=P, real=sorted({lib.tmin(x) % P for x in g['at']})) for g in legs]
    if len({g['fr'] for g in legs}) == len(legs):
        tl = []
        for i, g in enumerate(legs):
            pv = legs[i - 1]; nx = legs[(i + 1) % len(legs)]
            tl.append((g['fr'], g['to'], [(r + pv['rt']) % P for r in rows[i - 1]['real']] if g.get('untimed') else rows[i]['real'], g['rt'], 0 if nx.get('untimed') else nx['lay']))
        try: return lib.buslib.slot_need(P, tl)[0]
        except ValueError: pass
    return lib.pattern_need(rows, [g['rt'] for g in legs], [0 if g.get('untimed') else g['lay'] for g in legs], 960)[0]
def isreal(g):
    """every minute of the row is a real departure from its first stop towards its last (or towards the end of that road)"""
    dep = set()
    for L in g.get('lines', [CUR]):
        for t in T[L]:
            if g['fr'] in t['S'][:-1]:
                i = t['S'].index(g['fr']); rest = t['S'][i + 1:]
                if len([s for s in rest if s in g['stops'][1:]]) >= min(2, len(rest)): dep.add(t['times'][i] % 480)
    return all(lib.tmin(x) % 480 in dep for x in g['at'])
def say(g, P):
    m = lib.tmin(g['at'][0])
    if P == 480: return ' and '.join([', '.join(g['at'][:-1]), g['at'][-1]] if len(g['at']) > 1 else g['at'])
    if 60 % P == 0: return ':%02d' % (m % P)
    x = [hm(v) for v in slots(g, P)]; return ', '.join(x[:3]) + ' …' if len(x) > 3 else ' and '.join([', '.join(x[:-1]), x[-1]] if len(x) > 1 else x)
def two(name, P, *legs, tail='', kind='bus'):
    """a Simutrans line and its card sentence: the interval, the buses, the ends with their minutes and running times"""
    # one bus takes the rows in their order, so each must begin where the one before ended (round to the first), and all must leave equally often
    assert all(a['to'] == b['fr'] for a, b in zip(legs, legs[1:] + legs[:1])), (name, 'the rows do not meet', [(g['fr'], g['to']) for g in legs])
    assert len({len(g['at']) for g in legs if g.get('at')}) == 1, (name, 'rows with unequal numbers of departures')
    n = need(P, legs); run = [g for g in legs if g.get('at')]; b = f"{n} {kind}{'' if n == 1 else 'es'}"
    w = f'Every {P}' + (', the real minutes' if P == 480 and all(isreal(g) for g in run) else '') + f', {b}: '
    if len(run) == 2 and len(legs) == 2 and run[0]['to'] == run[1]['fr'] and run[1]['to'] == run[0]['fr'] and run[0]['fr'] != run[0]['to']:
        w += f"{run[0]['fr']} {say(run[0], P)} → {run[0]['to']}, {run[0]['rt']} minutes; back {say(run[1], P)}, {run[1]['rt']} minutes."
    else:                                                 # a row without a time: the bus runs straight on under another number
        part = []
        for i, g in enumerate(legs):
            if not g.get('at'): continue
            nx = legs[(i + 1) % len(legs)]; on = nx.get('untimed')
            part.append(f"{g['fr']} {say(g, P)} → {g['to']}" + (f" → {nx['to']}, {g['rt'] + nx['rt']} minutes" if on else f", {g['rt']} minutes" if g['fr'] != g['to'] else f" (a round), {g['rt']} minutes"))
        w += '; '.join(part) + '.'
    return dict(name=name, every=P, legs=list(legs), why=w + (' ' + tail if tail else ''), window=['12:00', '20:00'])
def line(L, core, *sims, count=()):
    """count: the stretches (a, b) on which real and typed departures are compared in the method check"""
    for s in sims:                                       # every row carries the number of a line whose trips call at both its ends, in its direction
        for g in s['legs']:
            for l in g.get('lines', [L]):
                if not any(g['fr'] in t['S'][:-1] and g['to'] in t['S'][t['S'].index(g['fr']) + 1:] for t in T[l]): print('  no real trip runs the whole row:', s['name'], g['fr'], '→', g['to'])
    LINES[L] = dict(core=[S(x) for x in core], note='', sim=list(sims)); COUNT[L] = [[S(a), S(b)] for a, b in count]

JA, TE, TR = 'Jihlava, autobusové nádraží', 'Telč, autobusové nádraží', 'Třešť, náměstí'
PO, ME, BA = 'Polná, autobusová stanice', 'Měřín, náměstí', 'Batelov, náměstí'
TB, TBZ, BRN = 'Třebíč, autobusové nádraží', 'Třebíč, železniční stanice', 'Brno, ÚAN Zvonařka'
VJ, MY, BO = 'Větrný Jeníkov, náměstí', 'Mysletín', 'Jihlava, BOSCH Pávov'
# ================================================================================================ north and west of Jihlava
CUR = '260'; HU = 'Humpolec, autobusové nádraží'
line(CUR, [HU, VJ, JA], two('260', 60, R(HU, JA, '12:35', 13), R(JA, HU, '12:40', 12)), count=[(HU, JA)])
CUR = '263'; KU = 'Humpolec, Kuchařov'
line(CUR, [VJ, MY], two('259 + 263', 480, R(KU, MY, '11:29 14:29', 13, L='259'), R(MY, VJ, '12:05 15:10', 5, tp=True), R(VJ, MY, '13:08 15:33', 4), R(MY, KU, '14:02 16:02', 12, L='259', tp=True)), count=[(MY, VJ)])
CUR = '195'; ST, SP = 'Štoky, náměstí', 'Štoky, Petrovice'
line(CUR, [JA, ST, SP], two('195', 480, R(JA, SP, '13:34 14:34 17:02 18:34', 11, core_to=ST), R(SP, JA, '14:01 15:01 18:01 19:01', 18, knot=ST)), count=[(JA, ST), (ST, SP)])
CUR = '181'; PB = 'Přibyslav [HB], železniční stanice'
line(CUR, [JA, PO, PB], two('181', 60, R(JA, PB, '12:41', 13), R(PB, JA, '12:16', 16)), count=[(JA, PO), (PO, PB)])
CUR = '182'; ZR, NI = 'Žďár nad Sázavou, autobusové nádraží', 'Nížkov'
line(CUR, [ZR, NI, PO, BO, JA], two('182', 240, R(ZR, JA, '12:27', '842182/3'), R(JA, ZR, '14:05', '842182/4')),
 two('182 Polná', 480, R(PO, JA, '14:45', '764182/53'), R(JA, PO, '15:25', '764182/52', lay=1)), count=[(ZR, NI), (PO, JA)])
CUR = '183'; DS = 'Dobronín, škola'
line(CUR, [PO, DS], two('183', 480, R(PO, PO, '12:16 15:16', 2, core_to=DS, only=['7:28', '12:16', '15:16']), R(PO, PO, '13:46 16:46', 7, only=['4:51', '9:46', '13:46'])), count=[(PO, DS), (DS, PO)])
CUR = '184'
line(CUR, [JA, 'Střítež [JI]', DS], two('184', 480, R(DS, JA, '13:02 14:04 15:37', 6, core_to='Měšín'), R(JA, DS, '13:33 14:35 16:10', PN(JA, 5, 'Ždírec [JI]', 3, DS))), count=[(DS, 'Měšín')])
CUR = '186'; KY = 'Kyjov'
line(CUR, [PO, 'Bohdalov', KY], two('186', 120, R(PO, KY, '12:22', 7), R(KY, PO, '13:00', 8)), count=[(PO, 'Polná, Janovice'), (PO, KY)])
CUR = '201'; ZH = 'Zhoř [JI]'
line(CUR, [ME, ZH, 'Jamné', PO], two('201', 120, R(ME, PO, '12:53', 13, core_to=ZH), R(PO, ME, '13:49', 14, core_to=ZH)), count=[(ME, ZH), (ZH, PO)])
CUR = '202'; AR = 'Arnolec'
line(CUR, [JA, 'Jamné', 'Nadějov', AR], two('202', 60, R(JA, AR, '12:40', 13, core_to='Nadějov'), R(AR, JA, '12:32', 18)), count=[(JA, 'Nadějov'), (JA, AR)])
CUR = '261'; DU = 'Dudín'; VS = 'Vyskytná nad Jihlavou, škola'
line(CUR, [JA, VS, DU], two('261', 80, R(JA, DU, '13:10', 11), R(DU, JA, '13:10', 14)), count=[(JA, VS), (JA, DU)])
CUR = '262'; NR = 'Nový Rychnov'
line(CUR, [JA, VS, NR], two('262', 60, R(JA, NR, '12:40', 11), R(NR, JA, '12:35', 12)), count=[(JA, NR)])
# ================================================================================================ Třešť, Telč
CUR = '330'
line(CUR, [JA, TR, TE], two('330', 60, R(JA, TE, '13:02', 21), R(TE, JA, '13:07', 28)), two('330 BOSCH', 480, R(TE, BO, '12:37', 26), R(BO, TE, '14:13', 27)),
 two('330 Volevčice', 480, R(TE, JA, '13:55', 32), R(JA, TR, '15:32', 31, notvia=[TE], only=['5:42', '7:17', '15:32']), R(TR, JA, '17:00', 46, notvia=[TE], only=['6:00', '7:05', '17:00']), R(JA, TE, '18:32', 29, core_to=TR, notvia=[TE], only=['18:32'])), count=[(JA, TR), (JA, TE)])
CUR = '311'; PC = 'Počátky, autobusové nádraží'
line(CUR, [PC, 'Kaliště [JI]', 'Horní Dubenky', BA, TR], two('311', 120, R(PC, TR, '13:20', 13), R(TR, PC, '14:42', 16), R(PC, TR, '16:00', 15), R(TR, PC, '17:45', 18)), count=[(PC, 'Kaliště [JI]'), (BA, TR)])
CUR = '331'; LO = 'Batelov, Lovětín'
line(CUR, [JA, 'Kostelec, masna', 'Rohozná', BA, LO], two('331', 120, R(JA, BA, '12:05', 11), R(BA, JA, '13:05', 28)), two('331 Lovětín', 120, R(JA, LO, '13:05', 13, core_to=BA), R(LO, JA, '14:06', 18, knot=BA)), count=[(JA, BA), (BA, LO), ('Rohozná', BA), (JA, 'Dolní Cerekev'), (JA, 'Dolní Cerekev, Spělov')])
CUR = '332'; SV = 'Švábov'
line(CUR, [BA, SV], two('332', 480, R(BA, SV, '15:55', 8), R(SV, BA, '16:03', 9)), count=[(BA, SV)])
CUR = '333'
line(CUR, [TR, 'Řásná', TE], two('333', 180, R(TR, TE, '14:05', 11, notvia=['Lhotka [JI]']), R(TE, TR, '14:45', 14), R(TR, TE, '15:35', 9, via=['Lhotka [JI]']), R(TE, TR, '16:20', 16)), count=[(TR, 'Řásná'), ('Řásná', TE)])
CUR = '336'; DB = 'Dlouhá Brtnice, obecní úřad'
line(CUR, [TR, 'Pavlov [JI]', DB], two('336', 90, R(TR, DB, '14:35', 7), R(DB, TR, '15:02', 8)), count=[(TR, DB)])
CUR = '337'; OZ, NV, RA = 'Okříšky, železniční stanice', 'Nová Ves, MANN+HUMMEL', 'Radonín'
line(CUR, [TR, 'Brtnice, náměstí', OZ, RA], two('337', 120, R(TR, RA, '14:05', 11, core_to='Brtnice, náměstí'), R(RA, TR, '13:05', 2, knot=OZ)), count=[(TR, 'Brtnice, náměstí'), ('Brtnice, náměstí', OZ)])
CUR = '338'; RU = 'Růžená'
line(CUR, [TR, RU], two('338', 90, R(TR, RU, '13:35', '764338/9'), R(RU, TR, '13:45', '764338/12')), count=[(TR, RU)])
CUR = '342'
line(CUR, [TE, 'Zadní Vydří', 'Borovná'], two('342 + 343', 480, R(TE, TE, '13:03 15:03', 2), R(TE, TE, '14:18 16:03', 2, L='343')))
CUR = '343'
line(CUR, [TE, 'Radkov [JI]', 'Černíč'])
CUR = '350'; PR = 'Předín'
line(CUR, [TE, 'Stará Říše', PR, TBZ], two('350', 120, R(TE, TBZ, '12:05', 19), R(TBZ, TE, '13:00', 10)), two('350 Ořechov', 480, R(TBZ, TE, '14:00', 12), R(TE, TBZ, '15:05', PN(TE, 17, PR, 15, TBZ), core_to=PR, via=['Ořechov [JI]'])), count=[(TE, PR), (PR, TBZ)])
CUR = '402'
line(CUR, [JA, 'Stonařov', 'Pavlov [JI]', TE], two('402', 80, R(JA, TE, '13:30', 15), R(TE, JA, '13:40', 16)), count=[(JA, 'Stonařov'), ('Stonařov', TE)])
CUR = '403'; NRI = 'Nová Říše, náměstí'
line(CUR, [JA, 'Stonařov', 'Stará Říše', NRI], two('403', 480, R(JA, NRI, '13:50 14:50 16:50 18:50', 15), R(NRI, JA, '12:52 14:54 16:52 18:22', 18)), count=[(JA, 'Stonařov'), ('Dlouhá Brtnice', NRI)])
CUR = '409'; RO, LU = 'Cerekvička-Rosice, Rosice', 'Vílanec, Loučky'
line(CUR, [JA, RO, LU], two('409', 480, R(JA, LU, '14:25 16:00 18:00', '764409/7', core_to=RO), R(LU, JA, '12:11 14:57 16:32', '795409/4')), count=[(JA, RO), (LU, JA)])
CUR = '410'; ZE = 'Želetava'
line(CUR, [JA, 'Brtnice, náměstí', PR, ZE], two('410', 80, R(JA, ZE, '15:55', 15, core_to=PR), R(ZE, JA, '16:05', 18, knot=PR)),
 two('410 + 337', 480, R(JA, NV, '12:35', 13), R(NV, RA, '13:40', 15, L='337'), R(RA, NV, '13:58', 12, L='337'), R(NV, JA, '14:13', 16)), count=[(JA, 'Brtnice, náměstí'), ('Brtnice, náměstí', PR), (PR, ZE)])
CUR = '412'; PM, SZ = 'Brtnice, Přímělkov, II', 'Brtnice, Střížov, II'
line(CUR, [JA, 'Puklice, škola', SZ, PM], two('412', 180, R(JA, PM, '13:25', 7, core_to=SZ), R(PM, JA, '14:04', 10, knot=SZ), R(JA, PM, '14:55', 9, core_to=SZ), R(PM, JA, '15:30', 12, knot=SZ)), count=[(JA, SZ), (SZ, PM)])
CUR = '413'; UO, DSM, PL = 'Brtnice, Uhřínovice, obec', 'Brtnice, Dolní Smrčné', 'Brtnice, Panská Lhota'
line(CUR, [UO, 'Brtnice, náměstí', DSM], two('413', 90, R(UO, DSM, '13:31', 12, core_to='Brtnice, škola'), R(DSM, UO, '14:09', 13, knot=PL)), count=[(UO, 'Brtnice, náměstí'), ('Brtnice, náměstí', PL), (PL, DSM)])
CUR = '420'
line(CUR, [JA, 'Brtnice, náměstí', 'Okříšky, autobusové nádraží', TB], two('420', 60, R(TB, BO, '14:35', 28, core_to=JA), R(BO, TB, '14:13', 31, knot=JA)), count=[(JA, TB), (JA, BO)])
CUR = '400'; MB = 'Moravské Budějovice, autobusové nádraží'
line(CUR, [JA, 'Stonařov', ZE, MB], two('400', 120, R(JA, MB, '13:35', 13), R(MB, JA, '13:25', 14)), two('400 Suchá', 120, R(MB, BO, '16:25', 20, core_to=JA), R(BO, MB, '18:15', 23, knot=JA)), count=[(JA, MB), (JA, BO)])
CUR = '931'; SU = 'Studená, ulice 1. máje, autobusová stanice'
line(CUR, [TE, 'Mrákotín', SU], two('931', 480, R(TE, SU, '12:26 18:36', '764931/9', only=['8:36', '12:26', '18:36']), R(SU, TE, '12:57 19:07', '764931/10', only=['7:24', '12:57'])),
 two('931 Hostětice', 480, R(TE, SU, '14:06', '764931/11', only=['14:06']), R(SU, TE, '15:27', '764931/12', only=['15:27'])), count=[(TE, SU)])
CUR = '932'; KR = 'Krasonice'
line(CUR, [TE, NRI, KR, ZE], two('932', 480, R(TE, ZE, '12:07 15:00', 13), R(ZE, TE, '12:40 15:50', 10), R(TE, KR, '14:05 17:00', 9), R(KR, TE, '14:33 17:25', 8)), count=[(TE, KR), (KR, ZE)])
CUR = '933'; DC, DSO, JE = 'Dačice, autobusové nádraží', 'Dačice, Strojírenská', 'Jemnice, autobusové nádraží'
line(CUR, [TE, DC, JE], two('933', 480, R(TE, DSO, '13:20', 7), R(DSO, TE, '14:12', 10), R(TE, JE, '16:55', 9), R(JE, TE, '20:28', 2)), count=[(TE, DC), (DC, JE)])
CUR = '934'; SR = 'Stará Říše'
line(CUR, [SR, NRI, DC], two('934', 480, R(SR, DC, '13:00 15:00', 5), R(DC, SR, '12:17 14:17', 6)), count=[(SR, DC)])
CUR = '911'
line(CUR, [DC, 'Mrákotín', TE], two('911', 120, R(DC, TE, '12:20', 5), R(TE, DC, '13:00', 8, lay=1)), count=[(DC, TE)])
# ================================================================================================ Kamenice, Měřín, Brno
CUR = '470'; KN, KA, JI, LK = 'Kamenice, náměstí', 'Kamenice, Kamenička', 'Střítež, JIPOCAR', 'Luka nad Jihlavou, náměstí'
line(CUR, [JA, 'Luka nad Jihlavou, náměstí', KN, ME], two('470', 120, R(JA, ME, '13:13', 31, core_to=KA, notvia=[JI]), R(ME, JA, '14:54', 28, core_to=LK), R(JA, ME, '16:13', 27, core_to=KA, notvia=[JI]), R(ME, JA, '17:54', 34, core_to=LK)),
 two('470 JIPOCAR', 240, R(KA, JI, '12:28', 24), R(JI, KA, '14:12', 29)),
 two('470 + 471', 120, R(JA, KN, '13:43', 33, notvia=[KA]), thr(KN, TB, 13, '471'), R(TB, KN, '13:50', 12, L='471'), R(KN, JA, '14:40', 30, tp=True, starts=True)), count=[(JA, KN), (KN, ME)])
CUR = '472'; KS = 'Kamenice, škola'
line(CUR, [JA, KS, ME], two('472 + 471', 120, R(JA, KS, '12:55', 3), thr(KS, TB, 11, '471'), R(TB, KS, '14:40', 14, L='471'), R(KS, JA, '15:30', 10, tp=True)), count=[(JA, KS)])
CUR = '100'; VB, VN = 'Velká Bíteš, náměstí', 'Velké Meziříčí, Novosady'
line(CUR, [JA, ME, VN, VB, BRN], two('100', 60, R(JA, BRN, '12:40', 25), R(BRN, JA, '12:25', 26)), two('100 Měřín', 120, R(BRN, ME, '12:55', 72, core_to=VN, notvia=[JA]), R(ME, BRN, '14:43', 79, knot=VN, notvia=[JA])),
 two('100 rychlík', 60, R(JA, BRN, '13:30', '769100/57'), R(BRN, JA, '13:03', '769100/56')), count=[(JA, ME), (ME, VN), (VN, VB), (VB, BRN)])

exec(open(os.path.join(ROOT, 'authoring', 'texts.py'), encoding='utf-8').read())     # NOTE {line: the card's note}, WHY {Simutrans line: a sentence after its own}, CHECKS, UNMOD, EXC, STATE
assert set(NOTE) == set(LINES), set(NOTE) ^ set(LINES)
for L, x in LINES.items():
    x['note'] = NOTE[L]
    for s in x['sim']: s['why'] += (' ' + WHY.pop(s['name'])) if s['name'] in WHY else ''
assert not WHY, WHY
c.update(lines=LINES, unmodelled=UNMOD, coverage_exceptions=EXC, owner_checks=CHECKS, network_state=STATE)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(COUNT, open(os.path.join(ROOT, 'data', 'derived', 'count_stretches.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(1 for x in LINES.values() for s in x['sim'] for g in s['legs'] if g.get('at')),
      'buses:', sum(need(s['every'], s['legs']) for x in LINES.values() for s in x['sim']))

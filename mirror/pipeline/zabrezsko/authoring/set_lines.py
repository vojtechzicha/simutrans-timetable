"""The line designs of the Zábřežsko · Mohelnicko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 22 Dec 2026 (timetable of Tue 15 Dec 2026) as plain lines there and back: two rows for one pair of ends, an interval where 4 or
more trips run each way 12:00-20:00, the real minutes every 480 where 3 or fewer do; the reasoning is in method-check-2026-12-22.md.
row() types one row: its road is one real trip (path), or real trips joined end to end (path=[(trip, from, to), ...], the join named in `note`).
Stop names are exact, so a renamed stop stops the run. Trips of 207, 246 and 280 are named 'licence/number' (their licences share numbers).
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
    """the road of a row: path = a trip number of the line, or [(line, trip, from, to), ...] joined at the common stop; a fifth value = the
    minutes to the last stop of the part, where the real trip stands there (its time in the data is the departure)"""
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
def sim(name, every, why, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=why); w = window or (DAY if every == 480 else None)
    if w: d['window'] = w
    return d
def line(L, core, note, *sims, anchor=None):
    al = {s for tr in T.values() for t in tr for s in t['S']}
    for x in core: assert x in al, (L, x)
    LINES[L] = dict(core=core, note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))

SA, ZA, ZZ, ZP = 'Šumperk, autobusová stanice', 'Zábřeh, autobusová stanice', 'Zábřeh, železniční stanice', 'Zábřeh, poliklinika'
MA, MZ, MS, LO = 'Mohelnice, autobusová stanice', 'Mohelnice, železniční stanice', 'Mohelnice, SIEMENS autobusová stanice', 'Loštice, náměstí'
SN, SZV = 'Štíty, náměstí', 'Štíty, závod'
S2A = ('241', 5, MS, MA)                                 # SIEMENS - bus station, 5 minutes: the real 6:35 of 241

# ------------------------------------------------------------------------------------------------ Šumperk - Zábřeh - Mohelnice
CUR = '246'
line(CUR, [SA, 'Postřelmov, obecní úřad', ZA, 'Zvole', MA, LO], '',
 sim('246', 60, '', row(SA, LO, '12:40', '933/42', core_to=ZP), row(LO, SA, '12:15', '933/47', knot=None, core_to=MA)),
 sim('246 Mohelnice', 60, '', row(SA, MA, '12:10', '933/32', core_to=ZP), row(MA, SA, '12:51', '933/31', core_to=ZP)),
 sim('246 Zábřeh', 480, '', row(SA, ZP, ['13:55', '14:55'], '930/132'), row(ZP, SA, ['14:25', '15:35'], '930/133')), anchor='16:00')

CUR = '207'; CH, PZ = 'Chromeč, náves', 'Postřelmov, železniční stanice'
line(CUR, [SA, CH, ZA, ZZ], '',
 sim('207', 80, '', row(SA, ZZ, '13:20', '930/17', core_to=ZA), row(ZZ, SA, '12:58', '930/16')),
 sim('207 Postřelmov', 480, '', row(SA, PZ, '14:35', [('207', '930/17', SA, CH), ('207', '932/53', CH, PZ)], knot=CH), row(PZ, SA, '14:43', '932/52')))

CUR = '212'; BR, HR = 'Brníčko, rozcestí', 'Hrabišín, náves'
line(CUR, [SA, HR, BR, 'Postřelmov, obecní úřad', ZA], '',
 sim('212', 480, '', row(SA, BR, ['12:30', '14:05', '16:30'], 17), row(BR, SA, ['13:10', '14:35', '17:05'], 20)),
 sim('212 Zábřeh', 480, '', row(SA, ZZ, ['11:35', '15:05'], 15), row(ZZ, SA, ['13:52', '18:33'], 22, knot=ZA)),
 sim('212 Benkov', 480, '', row(SA, BR, '18:30', 19), row(BR, HR, '12:35', 10), row(HR, ZZ, '13:00', [('212', 11, HR, BR), ('212', 15, BR, ZZ)], core_to=BR), row(ZZ, SA, '14:54', 18)))

CUR = '280'
line(CUR, [SA, 'Sudkov, obecní úřad', 'Postřelmov, obecní úřad', ZP], '',
 sim('280', 480, '', row(SA, ZZ, ['13:13', '14:37'], '930/7', core_to=ZP), row(ZZ, SA, ['13:51', '16:49'], '930/8')))

CUR = '279'; CO = 'Cotkytle, obecní úřad'
line(CUR, [SA, 'Postřelmov, obecní úřad', 'Svébohov, obchod', CO], '',
 sim('279', 480, '', row(SA, CO, '15:05', 9), row(CO, SA, '12:50', 14)))

# ------------------------------------------------------------------------------------------------ Zábřeh - Úsov - Mohelnice, Klopina, Kamenná
CUR = '275'; US, DS, LE = 'Úsov, náměstí', 'Dubicko, škola', 'Leština, obecní úřad'
line(CUR, [ZA, LE, DS, 'Klopina, restaurace', US, MA], '',
 sim('275', 90, '', row(ZA, MA, '12:50', [('275', 17, ZA, US), ('275', 15, US, MA)], core_to=US), row(MA, ZA, '12:57', 20, core_to=US)))

CUR = '271'; KA = 'Kamenná, ŽD'
line(CUR, [ZA, LE, 'Lesnice, náves', 'Rohle, horní zastávka', KA], '',
 sim('271', 120, '', row(ZA, KA, '13:10', 13, core_to=LE), row(KA, ZA, '12:20', 12)),
 sim('271 Úsov', 480, '', row(ZA, US, '18:45', 15), row(US, ZA, '12:36', 10)))

CUR = '272'; KL, TK, TP, UA, UX, RS = 'Klopina, restaurace', 'Troubelice, u kaple', 'Troubelice, u Kropáčů', 'Uničov, autobusová stanice', 'Uničov, UNEX', 'Rohle, střední zastávka'
LI = 'Lipinka, obecní úřad'
line(CUR, [RS, KA, KL, LI, TP, UA], '',
 sim('272 Uničov', 480, '', row(RS, UX, ['13:05', '16:20'], 17, core_to=UA), row(UX, KL, ['15:05', '18:35'], [('272', 14, UX, KL, 34)], knot=UA),
     row(KL, RS, ['15:40', '18:59'], 14, lay=0, tp=True)),
 sim('272 Kamenná', 480, '', row(KL, KA, '13:15', [('272', 23, KL, TK), ('272', 12, TK, KA)], core_to=TK), row(KA, KL, '14:10', [('272', 19, KA, TP), ('272', 22, TP, KL)], core_to=TP),
     *(row(KL, KL, x, [('272', 25, KL, TK), ('272', 16, TK, KL)], core_to=TK) for x in ('15:10', '16:40'))))

CUR = '284'; BZ_ = 'Úsov, Bezděkov, škola'
line(CUR, [MA, US, BZ_, KA], '',
 sim('284', 480, '', row(MA, KA, '15:05', 9), row(KA, MA, '14:15', 8)),
 sim('284 Úsov', 480, '', row(US, KA, ['13:25', '16:38'], 7, knot=KL), row(KA, US, ['12:25', '16:05'], [('271', 11, KA, US)], lines=['271', '284'], core_to=KL)))

# ------------------------------------------------------------------------------------------------ Štíty
CUR = '273'; PS, PK, OZ = 'Písařov, škola', 'Písařov, Kocanda', 'Olšany, závod'
line(CUR, [ZZ, ZA, OZ, 'Bušín, obecní úřad', PK, PS, SN, SZV], '',
 sim('273', 480, '', row(ZZ, SZV, '16:17', [('273', 11, ZZ, SN), ('273', 5, SN, SZV)], core_to=SN), row(SZV, ZZ, '14:27', 8)),
 sim('273 Písařov', 480, '', row(SN, PS, ['12:30', '13:30', '18:50'], 6, core_to='Písařov, točna'), row(PS, SN, ['12:57', '13:57', '19:17'], 7, knot=PK, lay=1)))

CUR = '283'; BU = 'Bušín, hřbitov'
line(CUR, [ZZ, SN, 'Zborov', OZ, BU], '',
 sim('283', 480, '', row(ZZ, SN, '12:32', 5), row(SN, OZ, '13:25', 15, lay=1), row(OZ, SN, '14:20', 18), row(SN, ZZ, '14:55', [('283', 8, SN, BU), ('273', 8, BU, ZZ)], core_to=BU)))

CUR = '286'; VY, NH, HZ = 'Vyšehoří, u kaple', 'Zábřeh, NH', 'Horní Studénky, rozcestí'
line(CUR, [NH, ZZ, ZA, VY, 'Olšany, Klášterec', OZ, 'Zborov', SN, SZV], '',
 sim('286', 120, '', row(NH, SZV, '15:10', [('286', 19, NH, ZZ), ('286', 13, ZZ, HZ), ('286', 19, HZ, SN), ('273', 5, SN, SZV)], knot=ZZ, core_to='Zborov'),
     row(SZV, NH, '14:10', [('286', 16, SZV, SN), ('286', 22, SN, HZ), ('286', 16, HZ, NH)], knot=SN, core_to='Zborov')))

CUR = '274'; JR = 'Jedlí, U Rýznarů'
line(CUR, [ZZ, ZA, 'Svébohov, obchod', JR, SN], '',
 sim('274', 90, '', row(ZZ, SN, '12:10', 11), row(SN, ZZ, '12:55', 14, core_to=ZA)))

CUR = '287'
line(CUR, [ZZ, ZA, 'Jedlí, u kříže', CO, SN], '',
 sim('287', 480, '', row(ZZ, SZV, ['13:02', '16:25'], [('287', 7, ZZ, 'Štíty, nový závod'), ('273', 5, 'Štíty, nový závod', SZV)], core_to=SN), row(SZV, ZZ, ['14:10', '17:40'], 12)))

CUR = '291'; HE = 'Štíty, Heroltice'
line(CUR, [SN, HE], '',
 sim('291', 480, '', row(SN, HE, ['12:35', '16:20'], 7), row(HE, SN, ['12:45', '16:31'], 8, lay=0)))

# ------------------------------------------------------------------------------------------------ around Zábřeh
CUR = '276'; HN, MT, PB = 'Zábřeh, Hněvkov, obchod', 'Maletín, točna', 'Jestřebí, Pobučí, kulturní dům'
line(CUR, [HN, 'Zábřeh, nemocnice', ZA, ZZ, 'Jestřebí, kaple', PB, MT], '',
 sim('276', 90, '', row(HN, MT, '12:30', 21, core_to=ZA), row(MT, HN, '12:59', 20, core_to=ZZ)))

CUR = '277'; HY, HO, KO = 'Hynčina, Dlouhá Ves', 'Hoštejn, škola', 'Kosov, restaurace'
line(CUR, [ZZ, ZA, KO, HO, HY], '',
 sim('277', 96, '', row(ZZ, HY, '13:46', 13, core_to=HO), row(HY, ZZ, '14:36', 18)))

CUR = '278'; DR = 'Drozdov'
line(CUR, [NH, ZZ, ZA, DR], '',
 sim('278', 120, '', row(NH, DR, '14:50', 9, knot=ZZ), row(DR, NH, '14:17', 8, core_to=ZA)))

CUR = '289'; MI, SL, TX = 'Mírov', 'Lukavice, Slavoňov', 'Dubicko, Textil'
line(CUR, [ZA, 'Zvole', SL, MI, DS], '',
 sim('289', 480, '', row(ZA, TX, '12:15', 9), row(TX, ZA, '13:00', 12), row(ZA, MI, '15:05', 15), row(MI, ZA, '15:45', 20)),
 sim('289 + 275', 480, '', row(ZA, DS, '13:45', 14), row(DS, ZA, '14:31', [('275', 14, DS, ZA)], lines=['275'])))

# ------------------------------------------------------------------------------------------------ Mohelnice, Loštice
CUR = '242'
line(CUR, [MA, MS, MZ], '',
 sim('242', 120, '', row(MA, MZ, ['12:07', '12:37', '13:00', '13:37'], 33), row(MZ, MA, ['12:35', '13:04', '13:25', '14:04'], 32)))

CUR = '241'; BO, KR, RP, KI = 'Borušov, Svojanov, točna', 'Krchleby', 'Mohelnice, Řepová, rozcestí Mírov', 'Mohelnice, kino'
line(CUR, [MS, MA, KR, MT, BO], '',
 sim('241', 120, '', row(MS, BO, '12:30', [S2A, ('241', 11, MA, MT), ('241', 17, MT, BO)], core_to=MT), row(BO, MS, '13:12', 18, core_to=MT)),
 sim('241 Řepová', 480, '', row(MS, RP, '13:41', 13), row(RP, MS, '13:53', [('253', 10, RP, KI), ('253', 8, KI, MS)], core_to=KI, lines=['253'], lay=1)))

CUR = '243'; VE = 'Pavlov, Veselí, restaurace'
line(CUR, [MS, MA, 'Líšnice, rozcestí', VE], '',
 sim('243', 120, '', row(MS, VE, '12:37', 9, knot=MA), row(VE, MS, '13:15', 10, core_to=MA)))

CUR = '244'; LA, PU, BL, PA = 'Litovel, autobusové nádraží', 'Palonín, u kostela', 'Bílá Lhota, náměstí', 'Litovel, Papcel'; RR = 'Bílá Lhota, Řimice, rozcestí Červená Lhota'
line(CUR, [MS, MA, LO, PU, RR, BL, LA, PA], '',
 sim('244', 480, '', row(MS, PA, ['12:17', '13:27'], [('244', 13, MS, MA), ('244', 11, MA, PA)], knot=LO, core_to=RR), row(PA, MS, ['13:20', '14:40'], [('244', 14, PA, LA, 5), ('244', 12, LA, MS)], knot=RR, core_to=LO),
     row(MS, LA, ['14:37', '16:20'], 13, knot=LO, core_to=BL), row(LA, MS, ['12:00', '15:40'], 12, core_to=LO)),
 sim('244 Bílá Lhota', 480, '', row(MS, BL, '17:32', 17), row(BL, MS, '18:00', [('244', 18, BL, LO), ('244', 12, LO, MS)], core_to=LO)))

CUR = '245'; VL, JE = 'Vranová Lhota, Vranová', 'Bouzov, Jeřmaň, náves'
line(CUR, [MS, MA, LO, JE, VL], '',
 sim('245', 120, '', row(MS, VL, '12:25', 7, core_to=JE), row(VL, MS, '13:12', 6, core_to=JE)))

CUR = '247'; MV = 'Moravičany, železniční stanice'
line(CUR, [PU, LO, 'Moravičany, náves', MV], '',
 sim('247', 60, '', row(PU, MV, '12:40', 21, knot=LO), row(MV, PU, '12:05', 20, core_to=LO)))

CUR = '248'; RA = 'Pavlov, Radnice'
line(CUR, [MS, MA, LO, RA], '',
 sim('248', 120, '', row(MS, RA, '12:30', 9, core_to=LO), row(RA, MS, '13:10', 10, core_to=LO)))

CUR = '249'; BOH, BZ, LN = 'Bohuslavice', 'Bouzov, náměstí', 'Luká, náměstí'
line(CUR, [MA, LO, BZ, 'Luká, Javoříčko, jeskyně', LN, BOH], '',
 sim('249', 480, '', row(MA, BOH, ['11:20', '14:20'], 9, core_to=LN), row(BOH, MA, ['12:45', '15:55'], [('249', 12, BOH, BZ), ('249', 10, BZ, MA)], knot=LN, core_to=BZ)),
 sim('249 Bouzov', 480, '', row(MA, BZ, '16:05', 11), row(BZ, MA, '16:55', [('249', 14, BZ, MS), S2A], core_to=MS), row(MA, BZ, '19:10', 13), row(BZ, MA, '19:35', 16)))

CUR = '250'; BH, MO = 'Bílá Lhota, Hradečná, náves', 'Moravičany, most'
line(CUR, [MA, MS, 'Moravičany, most', 'Bílá Lhota, Řimice, náves', BH], '',
 sim('250', 480, '', row(MA, BH, ['12:40', '16:00', '18:15'], 11), row(BH, MA, ['13:15', '16:45', '18:55'], 8)),
 sim('250 Měrotín', 480, '', row(MA, MO, '14:03', [('250', 11, MA, KI), ('250', 7, KI, MO)], core_to=MO, knot=None), row(MO, MA, '14:17', [('250', 10, MO, MS), S2A], core_to=MS), row(MA, BH, '14:32', 9), row(BH, MA, '15:15', 12)))

CUR = '251'; MTR, LR, TR = 'Moravská Třebová, autobusové nádraží', 'Líšnice, rozcestí', 'Mohelnice, Třebovská'
line(CUR, [MZ, MA, 'Mohelnice, Studená Loučka, škola', 'Gruna, Žipotín', 'Líšnice, náves', LR, MTR], '',
 sim('251', 120, '', row(MZ, MTR, '13:32', 19), row(MTR, MZ, '12:30', 20, core_to=MA)),
 sim('251 Líšnice', 480, '', row(MS, MA, ['12:55', '14:25', '15:40', '17:15', '18:10'], [S2A, ('251', 35, MA, LR), ('251', 21, LR, MA)], core_to=LR), back(MA, MS, 5)))

CUR = '252'; ZV, LU = 'Zvole', 'Lukavice, náves'
line(CUR, [MA, MS, 'Třeština, náves', DS, TX, 'Bohuslavice, kaple', ZV, LU], '',
 sim('252', 90, '', row(MA, ZV, '14:30', 17), row(ZV, MA, '15:20', 18)),
 sim('252 Lukavice', 480, '', row(MA, ZV, '12:00', 9), row(ZV, MA, '12:55', 14), row(MA, LU, '14:08', 11), row(LU, MA, '14:35', [('252', 16, LU, MZ), ('242', 32, MZ, MA)], core_to=MZ, lay=0)))

CUR = '253'
line(CUR, [MZ, MS, MA, 'Mohelnice, Květín, náves', MI], '',
 sim('253', 90, '', row(MZ, MI, '14:35', [('253', 9, MZ, MS), S2A, ('253', 7, MA, MI)]), row(MI, MZ, '13:34', [('253', 14, MI, MA), ('241', 4, MA, MZ)], core_to=KI)))

# ------------------------------------------------------------------------------------------------ MHD Zábřeh
CUR = '936001'; SK = 'Zábřeh, Skalička, rozcestí'
line(CUR, [SK, ZZ, ZP, 'Zábřeh, sídliště Výsluní', ZA], '',
 sim('MHD Zábřeh 1', 60, '', row(SK, SK, '12:51', 25, knot=None, core_to='Zábřeh, sídliště Výsluní')))
CUR = '936002'
line(CUR, [SK, ZZ, ZP, ZA, 'Zábřeh, Krytý bazén'], '',
 sim('MHD Zábřeh 2', 120, '', row(SK, SK, '12:30', 1, knot=ZZ, core_to='Zábřeh, Krytý bazén'), row(SK, SK, '13:30', 23, knot=ZZ, core_to='Zábřeh, sídliště Výsluní')))

exec(open(os.path.join(ROOT, 'authoring', 'texts.py'), encoding='utf-8').read())     # notes, whys, checks: TEXT, CHECKS, EXC, UNMOD, STATE
for L, x in LINES.items():
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

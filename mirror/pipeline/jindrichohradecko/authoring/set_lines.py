"""The line designs of the Jindřichohradecko page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand for the timetable of Tue 12 Jan 2027; the reasoning is in method-check.md, the run-ons in through-links.tsv, the texts in texts.py.
row() types one row: its road is one real trip (path = the trip's number), or real trips joined end to end (path = [(line, trip, from, to), ...]). Stop names are exact, so a renamed stop stops the run.
Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
T['101'] = json.load(open(os.path.join(PIPE, 'ceskobudejovicko', 'data', 'derived', 'trips.json'), encoding='utf-8'))['101']      # the first half of 101 + 305 (config cross_trips)
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}; CUR = None
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
def part(L, sp, a, b):
    """the stops of a real trip from a to b and the minutes to each (first call at a, last call at b)"""
    hit = [t for t in T[L] if t['sp'] == sp]; assert len(hit) == 1, (L, sp, len(hit)); t = hit[0]
    assert a in t['S'], (L, sp, a, t['S']); i = t['S'].index(a); j = len(t['S']) - 1 - t['S'][::-1].index(b) if b in t['S'] else -1
    assert j > i, (L, sp, a, b, t['S'])
    return t['S'][i:j + 1], [m - t['times'][i] for m in t['times'][i:j + 1]]
def road(path, fr, to):
    """the road of a row: a trip number of the line, or [(line, trip, from, to), ...] joined at the common stop; a fifth value = the minutes to the last stop of the part where the real trip stands there"""
    if not isinstance(path, list): path = [(CUR, path, fr, to)]
    st, tm = [], [0]
    for p in path:
        s, m = part(*p[:4]); m = m[:-1] + [p[4]] if len(p) > 4 else m; assert not st or s[0] == st[-1], (st[-1], s[0])
        tm = tm + [tm[-1] + x for x in m[1:]]; st = st + s[1:] if st else s
    assert st[0] == fr and st[-1] == to, (fr, to, st[0], st[-1])
    return st, tm
def row(fr, to, at, path, lay=2, lines=None, **k):
    """one timed row: at = its minutes ('H:MM') at fr"""
    st, tm = road(path, fr, to); at = at if isinstance(at, list) else [at]; assert len(at) <= 8
    d = dict(fr=fr, to=to, stops=st, rt=tm[-1], lay=lay, at=at)
    if lines: d['lines'] = lines
    d.update(k); return d
def on(L, fr, to, path):
    """the bus runs straight on as line L with its passengers ("pokračuje na lince" in the timetable): the stop where the number changes gets no time"""
    st, tm = road(path, fr, to)
    return dict(fr=fr, to=to, stops=st, rt=tm[-1], lines=[L], untimed=True, board=True, note=f'numbered {"MHD Jindřichův Hradec " + str(int(L[3:])) if len(L) == 6 else L} from here, the passengers stay on')
def back(fr, to, rt, note='empty, no stops on the way'):
    """an untimed row: the bus goes to where its next trip starts"""
    return dict(fr=fr, to=to, stops=[fr, to], rt=rt, note=note, untimed=True, empty=True)
def sim(name, every, *legs):
    d = dict(name=name, every=every, legs=list(legs), why='')
    if every >= 240: d['window'] = ['12:00', '20:00']
    return d
def line(L, core, *sims, anchor=None):
    al = {s for tr in T.values() for t in tr for s in t['S']}
    for x in core: assert x in al, (L, x)
    LINES[L] = dict(core=core, note='', sim=list(sims), **({'anchor': anchor} if anchor else {}))

# THE LINES
JH, PV = 'Jindřichův Hradec, autobusové nádraží', 'Jindřichův Hradec, Pravdova'
TR, CB, LI, ST = 'Třeboň, autobusové nádraží', 'České Budějovice, autobusové nádraží', 'Lišov, náměstí Míru', 'Stráž nad Nežárkou, náměstí'
DA, SL, NB, KU = 'Dačice, autobusové nádraží', 'Slavonice, autobusové nádraží', 'Nová Bystřice, autobusové nádraží', 'Kunžak, náměstí'
SM, SU, JE = 'Strmilov, autobusová stanice', 'Studená, ulice 1. máje, autobusová stanice', 'Jemnice, autobusové nádraží'

# ------------------------------------------------------------------------------------------------ Třeboň, Lišov, Suchdol, Chlum
CUR = '300'
line(CUR, [JH, ST, TR, LI, CB],
 sim('300', 120, row(JH, CB, '13:29', 23), row(CB, JH, '15:04', [('300', 8, CB, PV), ('300', 24, PV, JH)]), row(JH, CB, '16:33', 43), row(CB, JH, '18:00', 24)),
 sim('300 Třeboň', 480, row(TR, CB, ['14:38', '15:38', '16:33', '17:38'], 25), row(CB, TR, ['13:31', '14:31', '15:31', '16:31'], 34)))
CUR = '303'
line(CUR, [JH, 'Lásenice', ST, TR], sim('303', 120, row(JH, TR, '14:25', 11), row(TR, JH, '14:19', 12)))
CUR = '304'; SH = 'Suchdol nad Lužnicí, město'
line(CUR, [PV, 'Lásenice', ST],
 sim('304 + 351', 120, row(PV, ST, '15:15', 9), row(ST, SH, '16:06', [('351', 12, ST, SH)], lines=['351'], tp=True), row(SH, ST, '15:02', [('351', 7, SH, ST)], lines=['351']), row(ST, PV, '16:02', 12, tp=True)))
CUR = '351'
line(CUR, [SH, 'Chlum u Třeboně, garáže ČSAD', ST])                    # typed on the card of 304
CUR = '305'
line(CUR, [JH, 'Novosedly nad Nežárkou', 'Lomnice nad Lužnicí, Václavské náměstí', LI],
 sim('101 + 305', 60, row(CB, LI, '16:09', [('101', 14, CB, LI, 23)], lines=['101']), on('305', LI, JH, [('305', 94, LI, JH)]), row(JH, LI, '14:27', 19), back(LI, CB, 20)))
CUR = '335'
line(CUR, [TR, 'Dunajovice', LI], sim('335', 80, row(TR, LI, '13:46', 9), row(LI, TR, '14:15', 14)))
CUR = '340'; FR = 'Frahelž, obec'
line(CUR, [TR, 'Lomnice nad Lužnicí, Václavské náměstí', FR], sim('340', 90, row(TR, FR, '15:18', 15), row(FR, TR, '16:00', 16)))
CUR = '342'; SZ, SV, LO = 'Smržov [JH]', 'Ševětín, náměstí', 'Lomnice nad Lužnicí, Václavské náměstí'
line(CUR, [SZ, 'Lomnice nad Lužnicí, Václavské náměstí', SV], sim('342', 480, row(SZ, SV, ['12:28', '13:33', '15:28', '19:20'], 5), row(SV, LO, ['13:10', '14:10', '16:50', '19:50'], 22), row(LO, SZ, ['13:26', '14:51', '17:06', '20:06'], 18, tp=True, lay=0)))
CUR = '343'; NO = 'Novosedly nad Nežárkou'
line(CUR, [TR, NO], sim('343', 60, row(TR, NO, '14:37', 11), row(NO, TR, '14:07', 10)))
CUR = '345'; MJ, CH, SK, CE = 'Majdalena, železniční stanice', 'Chlum u Třeboně, garáže ČSAD', 'Staňkov', 'Cep'
line(CUR, [TR, MJ, CH, SK],
 sim('345 + 359', 480, row(CH, MJ, ['13:20', '14:30', '17:10', '19:20'], 28), row(MJ, MJ, ['13:40', '14:50', '17:30', '19:40'], [('359', 11, MJ, CE, 9), ('359', 12, CE, MJ)], lines=['359'], tp=True),
     row(MJ, CH, ['14:00', '15:15', '17:50', '20:00'], 23, tp=True)),
 sim('345 Třeboň', 480, row(TR, SK, ['13:10', '17:05'], 21), row(SK, TR, ['15:05', '20:25'], 10)),
 sim('345 Staňkov', 480, row(CH, SK, ['14:45', '15:30', '16:45', '18:45'], 31), row(SK, CH, ['14:55', '15:40', '16:55', '18:55'], 32)))
CUR = '359'
line(CUR, [MJ, CE])                                                    # typed on the card of 345
CUR = '353'; HR = 'Hranice, kaplička'
line(CUR, [SH, 'Rapšach', HR], sim('353', 480, row(SH, HR, ['13:07', '14:48', '17:42'], 9), row(HR, SH, ['14:04', '16:19', '18:40'], 4)))
CUR = '930'; PR, CV = 'České Budějovice, Průmyslová', 'České Velenice, hotel Konzul'
line(CUR, [PR, 'Třeboň, Táboritská', CV], sim('930', 480, row(PR, CV, '12:12', 4), row(CV, PR, '14:18', 3)))

# ------------------------------------------------------------------------------------------------ Kardašova Řečice, Deštná, Nová Včelnice, Popelín
CUR = '310'; KR = 'Kardašova Řečice, náměstí'; SB = 'Soběslav, autobusové nádraží'
line(CUR, [JH, KR, SB], sim('310', 120, row(JH, SB, '14:15', 9), row(SB, JH, '13:18', 8)))
CUR = '312'; DN = 'Deštná, náměstí'
line(CUR, [KR, 'Pluhův Žďár', DN], sim('312', 120, row(KR, DN, '14:32', 7), row(DN, KR, '13:14', 4)))
CUR = '315'; NV = 'Nová Včelnice, náměstí'
line(CUR, [PV, 'Horní Radouň', NV], sim('315', 60, row(PV, NV, '14:35', 11), row(NV, PV, '14:35', 14)))
CUR = '317'; HO = 'Popelín, Horní Olešná'
line(CUR, [PV, 'Popelín', HO], sim('317', 120, row(PV, HO, '15:08', 9), row(HO, PV, '16:11', 12)))
CUR = '920'; PA, MK = 'Pacov, autobusové nádraží', 'Mnich, kulturní dům'
line(CUR, [JH, DN, MK, PA],
 sim('920', 480, row(JH, PA, ['13:20', '15:20'], 24), row(PA, JH, ['15:15', '17:15'], 23), row(JH, PA, ['17:15', '19:15'], 28), row(PA, JH, ['13:15', '19:15'], 19)),
 sim('920 Mnich', 120, row(JH, MK, '14:15', 22), row(MK, JH, '15:01', 21)))

# ------------------------------------------------------------------------------------------------ Nová Bystřice, Kunžak, Strmilov
CUR = '322'
line(CUR, [JH, 'Blažejov', 'Kačlehy', PV], sim('322', 480, row(JH, PV, ['13:45', '15:15', '17:15'], 4), back(PV, JH, 3)))
CUR = '325'
line(CUR, [JH, NB, SL],
 sim('325', 120, row(JH, SL, '15:07', 17), row(SL, JH, '14:50', 18), row(JH, SL, '16:07', 19), row(SL, JH, '15:50', 22)))
CUR = '326'
line(CUR, [JH, 'Dolní Pěna', NB], sim('326', 80, row(JH, NB, '14:54', 11), row(NB, JH, '15:36', 14)))
CUR = '369'; PO = 'Popelín'
line(CUR, [SM, KU, NB],
 sim('369', 480, row(SM, NB, ['15:24', '18:14'], 13), row(NB, SM, ['14:20', '16:20'], 14)),
 sim('362 + 369', 480, row(KU, PO, ['13:32', '19:02'], [('369', 10, KU, SM, 13), ('362', 9, SM, PO)], lines=['369', '362']), row(PO, SM, ['14:00', '20:25'], [('362', 14, PO, SM)], lines=['362'], lay=1), on('369', SM, KU, [('369', 11, SM, KU)])))
CUR = '362'
line(CUR, [DA, 'Volfířov', SM, PO],
 sim('362', 480, row(DA, SM, '13:23', 11), row(SM, DA, '14:11', 12), row(DA, PO, '16:23', 15), row(PO, DA, '17:57', [('362', 18, PO, SM, 14), ('362', 18, SM, DA)])),
 sim('317 + 362', 480, row(PV, PO, '14:08', [('317', 7, PV, PO)], lines=['317']), row(PO, 'Heřmaneč', '14:40', 16, tp=True), row('Heřmaneč', PO, '15:17', 13), back(PO, PV, 29)))
CUR = '373'; SN = 'Nová Bystřice, Senotín'
line(CUR, [NB, 'Nová Bystřice, Klenová', KU], sim('373', 120, row(NB, KU, '16:25', 11), row(KU, NB, '15:07', 12), row(NB, NB, '13:55', [('373', 9, NB, SN, 11), ('373', 10, SN, NB)])))
CUR = '377'; MY, LA = 'Nová Bystřice, Mýtinky', 'Lásenice'
line(CUR, [MY, NB, 'Číměř [JH]', LA], sim('377', 480, row(MY, LA, ['12:56', '15:26'], 7), row(LA, NB, ['14:10', '16:10'], 8), row(NB, MY, ['15:10', '17:10'], 92, tp=True)))

# ------------------------------------------------------------------------------------------------ Strmilov, Studená, Telč
CUR = '908'
line(CUR, [PV, SM, SU],
 sim('908', 120, row(PV, SU, '15:22', 13), row(SU, PV, '15:32', 16)),
 sim('908 Strmilov', 120, row(PV, SM, '14:22', 11), row(SM, PV, '15:02', 14)))
CUR = '909'; TE = 'Telč, autobusové nádraží'
line(CUR, [JH, 'Blažejov', SM, SU, TE],
 sim('909', 120, row(JH, TE, '15:09', 19), row(TE, JH, '14:36', 18), row(JH, TE, '14:09', 17), row(TE, JH, '15:36', 20)))

# ------------------------------------------------------------------------------------------------ Dačice, Slavonice
CUR = '320'; DS = 'Dačice, Strojírenská'
line(CUR, [JH, KU, DA], sim('320', 120, row(JH, DS, ['14:25', '15:10'], 19), row(DS, JH, ['13:42', '14:27'], [('320', 22, DS, DA, 5), ('320', 22, DA, JH)])))
CUR = '360'
line(CUR, [DA, 'Cizkrajov', SL], 
 sim('360', 120, row(DA, SL, '15:19', 11), row(SL, DA, '16:08', 18)),
 sim('360 Staré Hobzí', 120, row(DA, SL, '16:19', 13), row(SL, DA, '15:08', 16)))
CUR = '361'; MV = 'Český Rudolec, Markvarec'
line(CUR, [DA, 'Český Rudolec, pošta', MV], sim('361', 90, row(DA, MV, '15:31', 9), row(MV, DA, '16:18', 14)))
CUR = '363'
line(CUR, [DA, 'Volfířov', 'Volfířov, Brandlín', SU], sim('363', 60, row(DA, SU, '15:25', 13), row(SU, DA, '15:06', 14)))
CUR = '364'
line(CUR, [DA, 'Dačice, Malý Pěčín'], sim('364', 480, row(DA, DA, '15:27', [('364', 71, DA, 'Dačice, Velký Pěčín', 5), ('364', 72, 'Dačice, Velký Pěčín', DA)])))
CUR = '367'; SY = 'Studená, Skrýchov'
line(CUR, [SL, 'Český Rudolec, pošta', 'Heřmaneč', SU],
 sim('367', 480, row(SU, SL, ['13:34', '15:10'], 6), row(SL, SU, ['14:20', '16:10'], 5, lay=1)),
 sim('367 Skrýchov', 120, row(SU, SY, '15:08', 93), row(SY, SU, '15:14', 96)))
CUR = '368'; MU = 'Slavonice, Mutišov'
line(CUR, [SL, MU], sim('368', 480, row(SL, MU, '14:28', 73), row(MU, SL, '14:35', 74, lay=1)))
CUR = '912'; ZE = 'Želetava'
line(CUR, [DA, 'Budíškovice', ZE], sim('912 Dačice', 90, row(DA, ZE, '14:30', 11), row(ZE, DA, '15:20', 14)))
CUR = '915'
line(CUR, [DA, 'Budíškovice', JE], sim('915', 120, row(DA, JE, '14:12', 9), row(JE, DA, '15:15', 12)),
 sim('915 + 912', 480, row(DA, 'Budíškovice', '15:12', 93), row('Budíškovice', DA, '15:30', [('912', 94, 'Budíškovice', DA)], lines=['912'])))
CUR = '916'; VR = 'Vratěnín'
line(CUR, [DA, JE, VR],
 sim('917 + 916', 480, row(JE, DA, ['12:53', '14:43', '18:13'], [('917', 10, JE, DA)], lines=['917']), row(DA, JE, ['13:26', '15:26', '18:46'], 13, tp=True, lay=1)),
 sim('916', 480, row(DA, VR, ['14:21', '19:26'], 11), row(VR, DA, ['12:37', '15:32'], 14)),
 sim('916 Vratěnín', 480, row(JE, VR, ['16:16', '18:16'], 15), row(VR, JE, ['17:07', '19:07'], 16)))
CUR = '917'
line(CUR, [DA, 'Staré Hobzí', 'Pálovice, náves', JE], sim('917', 480, row(DA, JE, ['12:31', '14:32', '17:26'], 11), row(JE, DA, ['14:11', '15:20', '18:45'], [('916', 12, JE, DA)], lines=['916'])))
CUR = '918'; DE = 'Dešná [JH]'
line(CUR, [DA, 'Staré Hobzí', 'Písečné [JH]', DE], sim('918', 120, row(DA, DE, '14:28', 9), row(DE, DA, '13:16', 10)))
CUR = '919'
line(CUR, [SL, 'Písečné [JH]', DE, JE], sim('919', 90, row(SL, JE, '15:08', 15), row(JE, SL, '14:35', 16)))

# ------------------------------------------------------------------------------------------------ the town lines of Jindřichův Hradec
J = 'Jindřichův Hradec, '; RA, OT, SO = J + 'Radouňka', J + 'Otín-točna', J + 'sídliště Otín'; OC, MS = J + 'OC Hvězdárna', J + 'sídliště Hvězdárna, MŠ'; JB = J + 'Jitka Bobelovka'; VB = J + 'sídliště Vajgar-bazén'; KK = J + 'Ke Kanclovu'; FU = J + 'Fruko'; DT = J + 'Dolní Skrýchov, točna'; PK = J + 'Políkno'; UN = J + 'sídliště U nádraží'
M61, M62, M63, M65, M66, M67, M71, M72, M73 = ('3450%d' % i for i in (61, 62, 63, 65, 66, 67, 71, 72, 73)); NM = 'MHD Jindřichův Hradec '; NAB = J + 'náměstí Masarykovo'
CUR = M61
line(CUR, [RA, JH, NAB, VB, OT], sim(NM + '61', 40, row(RA, OT, '14:59', 125), row(OT, RA, '15:04', 132)))
CUR = M62
line(CUR, [DT, KK, JH, NAB, VB, JB],
 sim(NM + '62 + 63', 60, row(DT, JH, '15:43', [(M63, 111, DT, JH, 9)], lines=[M63]), on(M62, JH, JB, [(M62, 119, JH, JB)]), row(JB, VB, '14:14', [(M62, 116, JB, VB, 4)], lines=[M62]), on(M63, VB, DT, [(M63, 110, VB, DT)])),
 sim(NM + '62 + 65', 60, row(KK, UN, '15:19', [(M65, 115, KK, UN, 4)], lines=[M65]), on(M62, UN, JB, [(M62, 117, UN, JB)]), row(JB, JH, '14:52', [(M62, 126, JB, JH, 22)], lines=[M62]), on(M65, JH, KK, [(M65, 112, JH, KK)])))
CUR = M63
line(CUR, [DT, JH, VB])                                                # typed on the card of 62
CUR = M65
line(CUR, [JH, NAB, MS, FU], sim(NM + '65 + 71', 60, row(JH, FU, '14:14', [(M71, 137, JH, FU)], lines=[M71]), row(FU, JH, '14:49', 116)))
CUR = M66
line(CUR, [OT, SO, VB, MS, OC], sim(NM + '66', 60, row(OT, OC, '14:31', [(M61, 132, OT, SO), (M66, 121, SO, MS), (M66, 117, MS, OC)]), row(OC, OT, '14:05', [(M66, 116, OC, SO), (M61, 123, SO, OT)])))
CUR = M67
line(CUR, [JH, VB, MS, OC], sim(NM + '67', 60, row(JH, OC, '15:12', 119), row(OC, JH, '15:46', 122)))
CUR = M71
line(CUR, [JH, NAB, MS, OC], sim(NM + '71', 40, row(JH, OC, '14:20', 135), row(OC, JH, '14:41', 126)))
CUR = M72
line(CUR, [JB, UN, NAB, MS, OC], sim(NM + '72', 60, row(JB, OC, '14:43', 109), row(OC, JB, '14:14', 114)))
CUR = M73
line(CUR, [JH, J + 'Buk', PK], sim(NM + '73', 480, row(JH, PK, ['15:42', '17:53', '19:15'], 105), row(PK, JH, ['16:05', '18:18', '19:41'], 106, lay=1)))

TX = os.path.join(ROOT, 'authoring', 'texts.py'); TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())     # notes, whys, checks
for L, x in LINES.items():
    if L not in TEXT: print('no text yet:', L); continue
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

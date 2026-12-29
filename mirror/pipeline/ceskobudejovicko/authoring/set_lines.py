"""The line designs of the Českobudějovicko page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand for the timetable of Tue 12 Jan 2027; the reasoning is in method-check.md, the run-ons in through-links.tsv, the texts in texts.py.
row() types one row: its road is one real trip (path = the trip's number), or real trips joined end to end (path = [(line, trip, from, to), ...]). Stop names are exact, so a renamed stop stops the run.
Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
T['353'] = json.load(open(os.path.join(PIPE, 'jindrichohradecko', 'data', 'derived', 'trips.json'), encoding='utf-8'))['353']      # the second half of 355 + 353 (config cross_trips)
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
    return dict(fr=fr, to=to, stops=st, rt=tm[-1], lines=[L], untimed=True, board=True, note=f'numbered {L} from here, the passengers stay on')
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
CB, TY, HN, HK = 'České Budějovice, autobusové nádraží', 'Týn nad Vltavou, autobusové nádraží', 'Týn nad Vltavou, Hlinecké sídliště', 'Hluboká nad Vltavou, pod kostelem'
BE, DR, VO, DB, HA, SE = 'Bechyně, autobusové nádraží', 'Dříteň', 'Vodňany, autobusové nádraží', 'Dolní Bukovsko', 'Hartmanice [CB]', 'Ševětín, náměstí'
LI, LC, TR, LE, BO, BZ = 'Lišov, náměstí Míru', 'Lišov, Čechova', 'Třeboň, autobusové nádraží', 'Ledenice, autobusová stanice', 'Borovany, autobusové nádraží', 'Borovany, železniční stanice'
TS, NH, HS, RK, VE, KA = 'Trhové Sviny, autobusové nádraží', 'Nové Hrady, autobusové nádraží', 'Horní Stropnice', 'Římov, Krumlovská', 'Velešín, autobusové nádraží', 'Kaplice, autobusové nádraží'

# ------------------------------------------------------------------------------------------------ Hluboká, Týn nad Vltavou, Temelín, Vodňany
CUR = '130'
line(CUR, [CB, 'Hluboká nad Vltavou, Hvězdáře', TY, BE], sim('130', 60, row(CB, BE, '12:50', 23), row(BE, CB, '12:10', 26)))
CUR = '131'; MU = 'Týn nad Vltavou, Milevská ulice'
line(CUR, [CB, HK, 'Temelín, Zvěrkovice', TY, HN], sim('131', 60, row(CB, MU, '12:20', 17, core_to=TY), row(MU, CB, '12:34', [('131', 6, MU, HN), ('131', 18, HN, CB)], core_to=CB)))
CUR = '150'
line(CUR, [CB, HK, DR, 'Temelín', TY], sim('150', 60, row(CB, TY, '15:00', 16, core_to=DR), row(TY, CB, '15:17', 21)))
CUR = '157'; DO, KO, RZ, HV = 'Hosín, Dobřejovice', 'Hluboká nad Vltavou, Kostelec', 'Týn nad Vltavou, Hněvkovice, rozcestí 0.8', 'Týn nad Vltavou, Hněvkovice'
line(CUR, [CB, HK, DO, KO, TY],
 sim('157', 120, row(CB, TY, '15:05', 16), row(TY, CB, '12:50', 25)),
 sim('157 Dobřejovice', 120, row(CB, DO, '15:58', 30), row(DO, CB, '16:45', 31)),
 sim('157 Hněvkovice', 480, row(TY, RZ, ['13:15', '14:53'], 27), row(RZ, TY, ['13:30', '15:05'], 20), row(TY, HV, ['14:25', '15:14'], 24, lay=1), row(HV, TY, ['14:33', '15:24'], 29)))
CUR = '158'
line(CUR, [TY, 'Hluboká nad Vltavou, Purkarec', HK], sim('158', 120, row(TY, HK, '14:15', 9), row(HK, TY, '14:56', 8)))
CUR = '151'
line(CUR, [TY, 'Temelín', DR, VO], sim('151', 60, row(TY, VO, '13:33', 13), row(VO, TY, '13:32', 14)))
CUR = '153'; CH, SM, KZ, KL = 'Chrášťany', 'Slabčice, Písecká Smoleč', 'Bechyně, keramické závody', 'Chrášťany, Koloměřice'
line(CUR, [TY, CH, 'Dražíč', SM, BE],
 sim('153', 480, row(TY, SM, ['13:31', '15:01', '17:15', '18:41'], 11, core_to='Chrášťany, Doubravka'), row(SM, TY, ['14:10', '15:40', '17:52', '19:18'], 14)),
 sim('153 Bechyně', 480, row(KZ, TY, ['12:40', '14:55'], [('153', 12, KZ, BE), ('153', 8, BE, TY)]), row(TY, KZ, ['13:40', '15:50'], [('153', 7, TY, BE), ('153', 1, BE, KZ)])))
CUR = '155'; VS = 'Veselí nad Lužnicí, autobusová stanice'
line(CUR, [TY, 'Žimutice', DB, VS], sim('155', 60, row(TY, VS, '15:38', [('155', 11, TY, DB), ('155', 13, DB, VS)], core_to=DB), row(VS, TY, '14:30', [('155', 14, VS, DB), ('155', 6, DB, TY)])))
CUR = '912'
line(CUR, [TY, 'Týn nad Vltavou, Poliklinika'], sim('912', 480, row(TY, TY, ['15:35', '15:55', '16:17', '17:25', '19:20'], 106)))
CUR = '128'
line(CUR, [HK, 'Zliv, sídliště', 'Mydlovary, náves', 'Dívčice, železniční stanice', DR], sim('128', 480, row(HK, DR, ['13:30', '14:20', '15:45', '17:36'], 21, core_to='Mydlovary, náves'), row(DR, HK, ['13:12', '14:36', '15:35', '16:40'], 22)))
CUR = '135'; HZ = 'Hluboká nad Vltavou, železniční stanice'
line(CUR, [CB, 'Hosín', HK, HZ], sim('135', 60, row(CB, HZ, '15:10', 19, core_to=HK), row(HZ, CB, '15:05', 18)))
CUR = '136'
line(CUR, [CB, 'Hrdějovice, Náves', DO], sim('136', 480, row(CB, DO, ['15:20', '19:10'], 7), row(DO, CB, ['16:00', '13:05'], 8)))
CUR = '127'; ZL, CS = 'Zliv, železniční stanice', 'Pištín, Češnovice'
line(CUR, [ZL, 'Pištín', CS], sim('127', 480, row(ZL, CS, ['12:55', '14:50', '15:40'], 1), row(CS, ZL, ['13:10', '15:10', '15:55'], 4)))

# ------------------------------------------------------------------------------------------------ Borek, Ševětín, Dolní Bukovsko, Libníč, Lišov by Kolný
CUR = '138'
line(CUR, [CB, SE, DB, HA],
 sim('138', 120, row(CB, HA, '16:05', 23, core_to=DB), row(HA, CB, '15:05', 22)),
 sim('138 + 156', 120, row(CB, DB, '15:05', 21), on('156', DB, TY, [('156', 12, DB, TY)]), row(TY, DB, '17:30', [('156', 17, TY, DB)], lines=['156']), on('138', DB, CB, [('138', 30, DB, CB)])))
CUR = '156'
line(CUR, [TY, 'Horní Kněžeklady, Štipoklasy', HA, DB, SE], sim('156 Ševětín', 480, row(DB, SE, ['13:26', '15:32'], 13), row(SE, DB, ['13:55', '15:47'], 10)))
CUR = '140'
line(CUR, [CB, SE, 'Dynín', VS], sim('140', 60, row(CB, VS, '14:30', 11), row(VS, CB, '14:25', 16)))
CUR = '144'
line(CUR, [CB, 'Hosín, VETAS', 'Lišov, Kolný', LI, LC], sim('144', 480, row(CB, LC, ['13:40', '15:20', '18:25'], [('144', 9, CB, LI), ('144', 7, LI, LC)], core_to=LI), row(LC, CB, ['12:50', '15:05', '17:07'], 10, core_to=CB)))
CUR = '146'; JE = 'Libníč, Jelmo'
line(CUR, [CB, 'Hůry', JE], sim('146', 60, row(CB, JE, '15:18', 13), row(JE, CB, '14:49', 16)))
CUR = '148'; RU = 'Rudolfov, kostel'
line(CUR, [RU, 'Jivno', 'Hůry', JE], sim('148', 60, row(RU, JE, '15:05', 29, core_to='Hůry'), row(JE, RU, '14:32', 25)))

# ------------------------------------------------------------------------------------------------ Lišov, Třeboň, Zvíkov
CUR = '100'
line(CUR, [CB, 'Rudolfov, kostel', LI, TR], sim('100', 30, row(CB, TR, '15:18', 32), row(TR, CB, '16:20', 39)))
CUR = '101'
line(CUR, [CB, LI, TR], sim('101', 480, row(CB, TR, ['12:09', '14:09'], 10), row(TR, CB, ['13:00', '17:00'], 11)))
CUR = '102'
line(CUR, [CB, LI, TR], sim('102', 60, row(CB, TR, '14:41', 10), row(TR, CB, '14:45', 15)))
CUR = '103'
line(CUR, [CB, 'Zvíkov', 'Libín', TR], sim('103', 90, row(CB, TR, '14:14', 12, core_to='Domanín, obec'), row(TR, CB, '14:37', 11)))
CUR = '333'
line(CUR, [LC, LI, 'Zvíkov'], sim('333', 60, row(LC, 'Zvíkov', '15:23', 11), row('Zvíkov', LC, '15:36', [('333', 10, 'Zvíkov', LI), ('333', 4, LI, LC)], core_to=LI)))

# ------------------------------------------------------------------------------------------------ Ledenice, Borovany
CUR = '104'
line(CUR, [CB, 'Ledenice, Zaliny', LE], sim('104 + 105', 60, row(CB, LE, '15:10', 13), on('105', LE, BO, [('105', 27, LE, BO)]), row(BO, LE, '14:49', [('105', 30, BO, LE)], lines=['105']), on('104', LE, CB, [('104', 16, LE, CB)])))
CUR = '105'; CF, HB = 'Borovany, Calofrig nový závod', 'Borovany, Hluboká u Borovan'
line(CUR, [CB, 'Srubec, Náves', LE, BO, HB],
 sim('105', 120, row(CB, CF, '15:35', 25, core_to=BO), row(CF, CB, '14:45', 28)),
 sim('105 Hluboká', 120, row(CB, HB, '14:35', 29, core_to=BO), row(HB, CB, '13:42', 26)))
CUR = '107'
line(CUR, [CB, 'Strážkovice', 'Ostrolovský Újezd', BO], sim('107', 480, row(CB, BO, ['13:30', '14:20', '15:30', '17:30'], 9), row(BO, CB, ['12:25', '14:25', '15:25', '16:25'], 14)))

# ------------------------------------------------------------------------------------------------ Trhové Sviny, Kaplice, Velešín, Nové Hrady
CUR = '110'
line(CUR, [CB, 'Strážkovice', TS], sim('110', 30, row(CB, TS, '15:10', 35), row(TS, CB, '14:45', 38)))
CUR = '160'; KS = 'Kaplice, škola'
line(CUR, [TS, 'Besednice', 'Soběnov', KA, KS], sim('160', 60, row(TS, KS, '14:20', 11, core_to='Besednice'), row(KS, TS, '14:58', 10, core_to=TS)))
CUR = '161'; GA = 'Slavče, Dobrkovská Lhotka, garáž'
line(CUR, [TS, 'Slavče', GA], sim('161', 60, row(TS, GA, '13:15', 5), row(GA, TS, '13:35', 12)))
CUR = '163'; TK = 'Trhové Sviny, Školní'
line(CUR, [TS, 'Trhové Sviny, Todně', 'Ločenice, rozcestí Svatý Jan', VE], sim('163', 60, row(TK, VE, '14:44', 5), row(VE, TK, '14:55', [('163', 10, VE, TS), ('163', 6, TS, TK)], core_to='Ločenice, rozcestí Svatý Jan')))
CUR = '165'
line(CUR, [TS, 'Olešnice [CB]', 'Jílovice, U Tomášků', 'Hrachoviště', TR], sim('165', 60, row(TS, TR, '14:25', 9), row(TR, TS, '14:41', 18)))
CUR = '166'; SJ, SV = 'Horní Stropnice, Šejby', 'Horní Stropnice, Svébohy'
line(CUR, [TS, 'Žár', HS, SJ], 
 sim('166', 120, row(TS, SJ, '15:07', 13, core_to=HS), row(SJ, TS, '15:49', 16)),
 sim('166 Meziluží', 120, row(TS, SJ, '14:07', 13, core_to=HS), row(SJ, TS, '14:49', [('166', 16, SJ, HS), ('166', 9, HS, SV), ('166', 16, SV, TS)])))
CUR = '168'; BN, KN, LP = 'Benešov nad Černou', 'Benešov nad Černou, Klení', 'Pohorská Ves, Leopoldov'
line(CUR, [TS, 'Kamenná [CB]', BN, 'Pohorská Ves', LP],
 sim('168', 120, row(TS, BN, '14:50', [('168', 11, TS, BN), ('168', 14, BN, KN), ('168', 23, KN, BN)]), row(BN, TS, '16:04', 16, tp=True)),
 sim('168 Leopoldov', 120, row(TS, LP, '13:50', 17, core_to=BN), row(LP, TS, '14:44', 22)))
CUR = '170'; CT = 'Borovany, Calofrig starý závod'
line(CUR, [NH, 'Žár', TS, BZ, BO], sim('170', 60, row(NH, CT, '13:45', 25, core_to=BO), row(CT, NH, '14:31', [('170', 24, CT, BO), ('170', 28, BO, NH)], core_to=NH)))
CUR = '171'; NZ, SH, HR = 'Nové Hrady, železniční stanice', 'Horní Stropnice, Staré Hutě', 'Hranice, kaplička'
line(CUR, [HR, NZ, NH, HS, SH],
 sim('171', 120, row(NZ, SH, '14:50', 27, core_to=HS), row(SH, NZ, '14:10', 30)),
 sim('171 + 175', 120, row(HR, NH, '16:02', 25), row(NH, KA, '16:30', [('175', 11, NH, KA)], lines=['175'], tp=True), row(KA, NH, '15:40', [('175', 10, KA, NH)], lines=['175']), row(NH, HR, '15:32', 32)))
CUR = '175'
line(CUR, [NH, HS, BN, KA], sim('175', 120, row(NH, KA, '13:30', 57), row(KA, NH, '14:40', 60)))
CUR = '173'
line(CUR, [NH, 'Nová Ves nad Lužnicí, Žofina Huť'], sim('173', 480, row(NH, NH, '14:30', 1), row(NH, NH, '15:17', 2)))

# ------------------------------------------------------------------------------------------------ Římov, Komařice, Velešín
CUR = '112'
line(CUR, [CB, 'Heřmaň [CB]', 'Komařice'], sim('112', 80, row(CB, 'Komařice', '16:20', 11), row('Komařice', CB, '14:17', 14)))
CUR = '115'; BS = 'Besednice, škola'
line(CUR, [CB, RK, 'Mokrý Lom', 'Ločenice', 'Besednice', BS],
 sim('115', 480, row(CB, BS, ['13:35', '14:05', '15:35', '17:35', '18:35', '19:50'], 15, core_to=RK), row(BS, CB, ['12:55', '13:45', '14:55', '16:45', '18:45', '19:45'], 22, core_to=CB)),
 sim('115 + 169', 120, row(CB, RK, '16:35', 21), on('169', RK, VE, [('169', 19, RK, VE)]), row(VE, RK, '15:50', [('169', 12, VE, RK)], lines=['169']), on('115', RK, CB, [('115', 24, RK, CB)])))
CUR = '169'
line(CUR, ['Strážkovice', 'Komařice', RK, VE], sim('169', 480, row('Strážkovice', VE, ['14:00', '15:11', '16:10', '17:02'], 13), row(VE, 'Strážkovice', ['13:18', '14:25', '15:34', '16:35'], 16)))
CUR = '116'
line(CUR, [CB, 'Včelná', 'Vrábče'], sim('116', 60, row(CB, 'Vrábče', '15:15', 15), row('Vrábče', CB, '14:40', 14)))
CUR = '561'; KR = 'Křemže, Chlum, rozcestí 0.3'
line(CUR, [KR, 'Vrábče, Nová hospoda', CB], sim('561', 480, row(KR, CB, ['13:27', '14:32', '15:27', '16:27'], 7), row(CB, KR, ['13:40', '14:40', '15:40', '16:40'], 4)))

# ------------------------------------------------------------------------------------------------ Dubné, Lhenice, Netolice, Vodňany
CUR = '119'; ZB = 'Žabovřesky'
line(CUR, [CB, 'Lipí', 'Dubné, nová škola', ZB], sim('119', 60, row(CB, ZB, '15:25', 15, core_to='Dubné, nová škola'), row(ZB, CB, '15:10', 16)))
CUR = '120'
line(CUR, [CB, 'Dubné', 'Záboří [CB]', 'Lhenice'], sim('120', 60, row(CB, 'Lhenice', '14:05', 11), row('Lhenice', CB, '16:12', 20)))
CUR = '124'; LN = 'Záboří, Lipanovice'
line(CUR, [CB, 'Čejkovice [CB]', ZB, 'Strýčice', LN], sim('124', 60, row(CB, LN, '14:30', 13, core_to=ZB), row(LN, CB, '15:25', 14)))
CUR = '126'; LL = 'Sedlec, Lékařova Lhota'
line(CUR, [LL, 'Sedlec, obec', 'Strýčice'], sim('126', 480, row('Strýčice', LL, ['12:55', '15:35'], 8), row(LL, 'Strýčice', ['13:25', '16:05'], 1)))
CUR = '660'; NE = 'Netolice, náměstí'
line(CUR, [NE, 'Němčice [PT]', CS, CB], sim('660', 60, row(NE, CB, '14:35', 11), row(CB, NE, '14:35', 10)))
CUR = '754'
line(CUR, [VO, 'Dříteň, Záblatí', DR], sim('754', 480, row(VO, DR, ['13:00', '15:30'], 5), row(DR, VO, ['13:30', '16:00'], 6)))
CUR = '755'
line(CUR, [VO, 'Sedlec, obec', CS, CB], sim('755', 480, row(VO, CB, ['13:55', '14:55'], 11), row(CB, VO, ['13:20', '14:41'], 10)))

# ------------------------------------------------------------------------------------------------ Třeboň – Borovany – Suchdol, Rapšach, Chlum u Třeboně
CUR = '330'; SU, TU, RA = 'Suchdol nad Lužnicí, město', 'Suchdol nad Lužnicí, Tušť, u váhy', 'Rapšach'
line(CUR, [TR, 'Mladošovice', BO, BZ],
 sim('330 + 355', 60, row(TR, BZ, '13:45', 19), row(BZ, TU, '14:33', [('355', 12, BZ, TU)], lines=['355'], tp=True, core_to=SU),
     row(TU, BZ, '14:34', [('355', 5, TU, SU), ('355', 19, SU, BZ)], lines=['355'], core_to=BZ), row(BZ, TR, '15:32', 20, tp=True)))
CUR = '355'
line(CUR, [BZ, 'Jílovice, U Tomášků', SU, RA],
 sim('355 + 353', 480, row(SU, RA, ['12:33', '15:33'], 96), on('353', RA, SU, [('353', 8, RA, SU)]), back(SU, RA, 9), row(RA, SU, ['14:29', '18:04'], 93)))
CUR = '350'; DL = 'Stráž nad Nežárkou, Dolní Lhota'
line(CUR, [SU, 'Chlum u Třeboně, sklárny', 'Příbraz', DL], sim('350', 120, row(SU, DL, '14:10', 11), row(DL, SU, '15:04', 12)))

TX = os.path.join(ROOT, 'authoring', 'texts.py'); TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())     # notes, whys, checks
for L, x in LINES.items():
    if L not in TEXT: print('no text yet:', L); continue
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

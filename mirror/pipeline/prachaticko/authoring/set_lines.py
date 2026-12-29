"""The line designs of the Prachaticko page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand for the timetable of Tue 12 Jan 2027; the reasoning is in method-check.md, the run-ons in through-links.tsv, the texts in texts.py.
row() types one row: its road is one real trip (path = the trip's number), or real trips joined end to end (path = [(line, trip, from, to), ...]). Stop names are exact, so a renamed stop stops the run.
Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}; CUR = None
hm = lambda m: '%d:%02d' % (m // 60, m % 60)
def part(L, sp, a, b):
    """the stops of a real trip from a to b and the minutes to each (first call at a, last call at b)"""
    hit = [t for t in T[L] if t['sp'] == sp]; assert len(hit) == 1, (L, sp, len(hit)); t = hit[0]
    assert a in t['S'], (L, sp, a, t['S']); i = t['S'].index(a)
    if b.endswith('!'): j = t['S'].index(b[:-1], i + 1)          # 'stop!' = its first call: a trip that turns in the village and comes by again
    else: j = len(t['S']) - 1 - t['S'][::-1].index(b) if b in t['S'] else -1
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
PA, CB, HU, VB, VI = 'Prachatice, autobusové nádraží', 'České Budějovice, autobusové nádraží', 'Husinec, autobusová stanice', 'Vlachovo Březí', 'Vimperk, autobusové nádraží'
NE, LH, SN, SH, ZD, ST, VC, CK, VO = 'Netolice, náměstí', 'Lhenice', 'Strunkovice nad Blanicí', 'Šumavské Hoštice', 'Zdíkov, autobusová stanice', 'Stachy, autobusová stanice', 'Vacov, autobusová stanice', 'Čkyně, autobusové nádraží', 'Volary, autobusové nádraží'

# ------------------------------------------------------------------------------------------------ Vimperk – Prachatice – Netolice – České Budějovice, Vlachovo Březí
CUR = '630'
line(CUR, [VI, SH, HU, PA, 'Vitějovice', NE, CB],
 sim('630', 60, row(VI, CB, '15:05', 29), row(CB, VI, '15:10', 34)),
 sim('630 rychlík', 120, row(CB, PA, '15:05', 32), row(PA, CB, '14:48', 41)))
CUR = '620'
line(CUR, [PA, HU, VB, 'Budkov [PT]', SH, 'Buk', VI], sim('620', 60, row(PA, VI, '14:48', [('620', 15, PA, SH), ('620', 9, SH, VI)]), row(VI, PA, '15:41', 18)))
CUR = '625'; VY = 'Volyně, náměstí'
line(CUR, [PA, HU, VB, 'Předslavice', VY], sim('625', 60, row(PA, VY, '14:25', 15), row(VY, PA, '15:08', 16)))
CUR = '613'; RP = 'Záblatí, Řepešín'
line(CUR, [PA, 'Lažiště', 'Záblatí [PT]', RP], sim('613', 80, row(PA, RP, '13:10', 11, core_to='Lažiště'), row(RP, PA, '13:45', 12)))
CUR = '628'
line(CUR, [PA, 'Vitějovice, náves', 'Hracholusky, Vrbice', NE], sim('628', 480, row(PA, NE, ['15:10', '16:35', '17:54', '19:35'], 11), row(NE, PA, ['13:20', '15:55', '17:15', '18:50'], 10)))
CUR = '655'
line(CUR, [VB, 'Zálezly', CK], sim('655 + 645', 480, row(VC, CK, ['13:00', '14:35', '16:05'], [('645', 18, VC, CK)], lines=['645']), row(CK, VB, ['13:17', '15:23', '16:22'], 12, tp=True),
     row(VB, CK, ['13:46', '15:49', '16:49'], 11, lay=1), row(CK, VC, ['15:20', '16:50', '17:20'], [('645', 13, CK, VC)], lines=['645'], tp=True)))
CUR = '656'; BO = 'Strunkovice nad Blanicí, Velký Bor'
line(CUR, [VB, SN, BO], sim('656', 480, row(VB, BO, '15:03', 3), row(BO, VB, '15:28', 4, lay=1)))
CUR = '657'; DA = 'Vlachovo Březí, Dachov'
line(CUR, [VB, 'Chlumany', DA], sim('657', 480, row(VB, DA, ['12:00', '13:40'], 5), row(DA, VB, ['12:15', '13:57'], 6, lay=1)))
CUR = '658'
line(CUR, [VB, 'Radhostice', SH], sim('658', 480, row(VB, SH, ['14:21', '15:49', '18:17'], 3), row(SH, VB, ['14:42', '16:10', '18:39'], 2, lay=1)))
CUR = '659'
line(CUR, [HU, VB, 'Dub', SN], sim('659', 480, row(HU, SN, ['13:35', '14:45', '15:45', '16:45'], 9), row(SN, HU, ['14:15', '15:15', '16:20', '17:16'], 10, lay=1)))
CUR = '632'; VP = 'Buk, Včelná pod Boubínem'
line(CUR, ['Lažiště', SH, 'Buk', VP], sim('632', 480, row('Lažiště', SH, ['12:40', '14:10'], 8), row(SH, VP, ['12:55', '14:48'], 5), row(VP, 'Lažiště', ['13:10', '15:02'], [('632', 10, VP, SH, 15), ('632', 7, SH, 'Lažiště')], lay=1)))

# ------------------------------------------------------------------------------------------------ Lhenice, Netolice, Ktiš
CUR = '600'
line(CUR, [PA, 'Nebahovy', LH, 'Záboří [CB]', CB], sim('600', 60, row(PA, CB, '15:10', 21, core_to=LH), row(CB, PA, '14:33', 20)))
CUR = '605'
line(CUR, [PA, 'Chroboly', 'Ktiš', LH], sim('605', 120, row(PA, LH, '14:51', 3, core_to='Ktiš'), row(LH, PA, '13:59', 14, core_to='Ktiš')))
CUR = '560'; KT, BR, KR = 'Ktiš', 'Brloh [CK]', 'Křemže'
line(CUR, [KT, BR, KR, CB], sim('560', 120, row(CB, KT, '14:10', 16), row(KT, CB, '15:25', 19), row(CB, BR, '13:10', 18), row(BR, CB, '14:30', 15)))
CUR = '757'; CI, VN = 'Číčenice, železniční stanice', 'Vodňany, autobusové nádraží'
line(CUR, [CI, VN, NE, LH],
 sim('757', 120, row(CI, LH, '13:40', 7, via=['Malovice, Rabín']), row(LH, CI, '16:40', [('757', 12, LH, 'Malovice!'), ('757', 16, 'Malovice', CI)], via=['Malovice'])),
 sim('757 Malovice', 120, row(CI, LH, '14:35', [('757', 13, CI, VN), ('757', 9, VN, LH)]), row(LH, CI, '15:40', 14, via=['Malovice, Rabín'])))
CUR = '663'; SR = 'Strýčice'
line(CUR, [NE, 'Chvalovice [PT]', SR, LH],
 sim('663', 480, row(NE, SR, ['12:30', '15:43'], 9), row(SR, NE, ['12:46', '15:59'], 16, lay=1)),
 sim('663 + 664', 480, row(LH, NE, '13:00', 10), row(NE, LH, '14:21', [('664', 55, NE, LH)], lines=['664']), row(LH, NE, '15:28', [('664', 54, LH, NE)], lines=['664']), row(NE, LH, '16:27', 13)))
CUR = '664'
line(CUR, [NE, LH])                                          # typed on the card of 663
CUR = '667'; ML = 'Malovice, Malovičky'
line(CUR, [ML, NE, BO, SN], sim('667', 480, row(NE, ML, ['13:45', '15:45'], 10), row(ML, SN, ['14:00', '16:00'], 11, core_to=NE), row(SN, NE, ['14:38', '16:40'], 12)))
CUR = '668'
line(CUR, [LH, 'Mičovice'], sim('668', 480, row(LH, LH, ['13:14', '16:04'], 4)))

# ------------------------------------------------------------------------------------------------ Vimperk, Stachy, Kvilda
CUR = '635'; SZ = 'Strážný'
line(CUR, [VI, 'Horní Vltavice', 'Lenora', SZ], sim('635', 60, row(VI, SZ, '15:05', 13), row(SZ, VI, '15:10', 14)))
CUR = '636'; ZA = 'Stachy, Zadov Sporthotel'
line(CUR, [VI, ZD, ST, ZA],
 sim('636', 120, row(VI, ZA, '15:10', 17, via=['Stachy, Zadov Churáňov hotel']), row(ZA, VI, '14:20', 16)),
 sim('636 Stachy', 120, row(VI, ST, '14:05', 15, notvia=['Stachy, Zadov Churáňov hotel']), row(ST, VI, '13:35', 14, notvia=['Stachy, Zadov Churáňov hotel'])))
CUR = '640'
line(CUR, [VI, ZD, VC], sim('640', 60, row(VI, VC, '14:35', 15), row(VC, VI, '15:02', 18, lay=1)))
CUR = '641'; PU = 'Zdíkov, Putkov'
line(CUR, [VI, 'Vimperk, Křesanov', ZD, PU], sim('641', 480, row(VI, PU, ['13:37', '15:15'], 3), row(PU, VI, ['14:02', '15:44'], 4)))
CUR = '645'
line(CUR, [VI, CK, VC],
 sim('645', 120, row(VI, VC, '14:07', 11), row(VC, VI, '13:33', 12)))        # the buses between Čkyně and Vacov are on the card of 655
CUR = '647'; BV, LK = 'Vimperk, Bořanovice', 'Vimperk, Lipka'
line(CUR, [VI, BV], sim('647 + 635 Lipka', 480, row(VI, BV, '14:50', 3), row(BV, VI, '14:58', 4, lay=1), row(VI, LK, '15:07', [('635', 3, VI, LK)], lines=['635']), row(LK, VI, '15:19', [('635', 6, LK, VI)], lines=['635'], lay=1)))
CUR = '648'
line(CUR, [VI, 'Svatá Maří', 'Bošice, Záhoří', CK], sim('648', 80, row(VI, CK, '13:50', 11, core_to='Bošice, Záhoří'), row(CK, VI, '14:23', 6)))
CUR = '651'; JA = 'Vacov, Javorník'
line(CUR, [ZD, ST, JA, VC], sim('651', 480, row(VC, ZD, ['12:00', '13:05', '14:16', '15:22', '17:05'], 8, core_to=JA), row(ZD, VC, ['12:33', '13:37', '14:50', '16:05', '17:37'], 7)))
CUR = '652'
line(CUR, [ZD, ST, 'Stachy, Úbislav', VC], sim('652', 480, row(VC, ZD, ['12:08', '14:08', '15:25'], 8, core_to=ST), row(ZD, VC, ['12:32', '14:50', '15:50'], 5)))
CUR = '949'; HK = 'Horská Kvilda, u hotelu'
line(CUR, [VI, 'Borová Lada', 'Kvilda', HK], sim('949', 480, row(VI, HK, ['15:00', '17:06', '19:35'], 7, core_to='Kvilda'), row(HK, VI, ['13:05', '16:05', '18:05'], 10)))
CUR = '953'
line(CUR, [VI, ZD, 'Kvilda'], sim('953', 480, row(VI, 'Kvilda', '15:05', 5), row('Kvilda', VI, '15:52', 6)))

# ------------------------------------------------------------------------------------------------ Volary, Prachatice
CUR = '608'; NP = 'Nová Pec, statky'
line(CUR, [PA, VO, 'Nová Pec', NP],
 sim('608', 120, row(PA, NP, '15:25', 21, lay=1), row(NP, PA, '16:31', 22)),
 sim('608 Volary', 480, row(PA, VO, ['14:00', '15:00'], 17), row(VO, PA, ['12:00', '14:30'], 18)),
 sim('608 Nová Pec', 480, row(PA, NP, '11:54', 21), row(NP, PA, '13:31', 16)))
CUR = '607'; AR = 'Křišťanov, Arnoštov'
line(CUR, [PA, 'Zbytiny', AR], sim('607', 480, row(PA, AR, ['14:15', '16:30'], 1), row(AR, PA, ['15:07', '17:22'], 4)))
CUR = '671'; MY, ZT = 'Volary, Mlynářovice', 'Lenora, Zátoň'
line(CUR, [VO, MY], sim('671 + 674', 480, row(VO, MY, ['13:25', '15:30'], 3), row(MY, VO, ['13:41', '15:46'], 4, lay=1),
     row(VO, ZT, ['14:05', '16:05'], [('674', 5, VO, ZT)], lines=['674']), row(ZT, VO, ['14:21', '16:21'], [('674', 6, ZT, VO)], lines=['674'], lay=1)))
CUR = '673'; CZ = 'Stožec, České Žleby'
line(CUR, [VO, CZ], sim('673', 480, row(VO, CZ, '14:35', 3), row(CZ, VO, '15:08', 4)))
CUR = '674'
line(CUR, [VO, 'Lenora', ZT])                                # typed on the card of 671
CUR = '609'; OS, SK = 'Prachatice, Oseky', 'Prachatice, škola Národní ulice'
line(CUR, [PA, OS], sim('609 + MHD Prachatice 610', 480, row(PA, PA, ['14:25', '16:15'], [('376610', 8, PA, SK), ('376610', 7, SK, PA)], lines=['376610']), row(PA, OS, ['14:48', '16:40'], 5), row(OS, PA, ['15:00', '16:52'], 10, lay=1)))
CUR = '376610'
line(CUR, [PA, SK])                                          # typed on the card of 609
CUR = '375650'
line(CUR, [VI, 'Vimperk, Nemocnice'], sim('MHD Vimperk 650', 480, row(VI, VI, '14:25', 6), row(VI, VI, '17:05', 9)))

TX = os.path.join(ROOT, 'authoring', 'texts.py'); TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())     # notes, whys, checks
for L, x in LINES.items():
    if L not in TEXT: print('no text yet:', L); continue
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

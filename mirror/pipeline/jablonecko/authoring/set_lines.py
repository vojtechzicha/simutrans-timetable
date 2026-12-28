"""The line designs of the Jablonecko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 28 Dec 2026 (timetable of Tue 12 Jan 2027) as plain lines there and back: two rows for one pair of ends, an interval where the real buses keep one or run four times or more each way
12:00-20:00, the real minutes every 480 where they don't; the reasoning is in method-check-2026-12-28.md. The town lines keep their whole licence as key (535101 = town line 101).
row() types one row: its road is one real trip (path), or real trips joined end to end (path=[(line, trip, from, to), ...]). Stop names are exact, so a renamed stop stops the run.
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
def trip(L, n):
    hit = [t for t in T[L] if t['sp'] == int(n)]
    assert len(hit) == 1, f'{L} trip {n}: {len(hit)} trips'
    return hit[0]
def part(L, sp, a, b):
    """the stops of a real trip from a to b and the minutes to each (first call at a, last call at b)"""
    t = trip(L, sp); assert a in t['S'], (L, sp, a, t['S']); i = t['S'].index(a)
    j = len(t['S']) - 1 - t['S'][::-1].index(b) if b in t['S'] else -1
    assert j > i, (L, sp, a, b, t['S'])
    return t['S'][i:j + 1], [m - t['times'][i] for m in t['times'][i:j + 1]]
def road(path, fr, to):
    """the road of a row: path = a trip number of the line, or [(line, trip, from, to), ...] joined at the common stop"""
    if not isinstance(path, list): path = [(CUR, path, fr, to)]
    st, tm = [], [0]
    for p in path:
        s, m = part(*p); assert not st or s[0] == st[-1], (st[-1], s[0])
        tm = tm + [tm[-1] + x for x in m[1:]]; st = st + s[1:] if st else s
    assert st[0] == fr and st[-1] == to, (fr, to, st[0], st[-1])
    return st, tm
def row(fr, to, at, path, lay=2, L=None, **k):
    """one timed row: at = its minutes ('H:MM') at fr; L = the line whose trips it runs, when it is not the card's own"""
    if L and not isinstance(path, list): path = [(L, path, fr, to)]
    st, tm = road(path, fr, to); at = at if isinstance(at, list) else [at]; assert len(at) <= 8
    d = dict(fr=fr, to=to, stops=st, rt=tm[-1], lay=lay, at=at)
    if L: d['lines'] = [L]
    d.update(k); return d
def on(L, fr, to, n, note=None):
    """an untimed row: the same bus runs straight on, under another number (town lines: the licence without its first three digits)"""
    st, tm = part(L, n, fr, to); return dict(fr=fr, to=to, stops=st, rt=tm[-1], lines=[L], untimed=True, board=True, note=note or f'numbered {str(int(L[-3:]))} from here, the passengers stay on')
def back(fr, to, rt, note='empty, no stops on the way'):
    """an untimed row: the bus goes to where its next trip starts"""
    return dict(fr=fr, to=to, stops=[fr, to], rt=rt, note=note, untimed=True, empty=True)
DAY = ['12:00', '20:00']                                 # the window of a row with the real minutes: the whole afternoon
def sim(name, every, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs)); w = window or (DAY if every >= 240 else None)
    if w: d['window'] = w
    return d
def line(L, core, *sims, anchor=None):
    al = {s for tr in T.values() for t in tr for s in t['S']}
    for x in core: assert x in al, (L, x)
    LINES[L] = dict(core=core, sim=list(sims), **({'anchor': anchor} if anchor else {}))

J = 'Jablonec nad Nisou, '; AN, HN, ELP, RPZ = J + 'autobusové nádraží', J + 'hlavní nádraží', J + 'Jablonecké Paseky, ELP', J + 'Rýnovice, průmyslová zóna'
KOK = J + 'Kokonín, pošta'; RY = 'Rychnov u Jablonce nad Nisou, nádraží'; HO = 'Hodkovice nad Mohelkou, autobusové nádraží'
TC, TT, DO = 'Tanvald, centrum', 'Tanvald, Terminál u železniční stanice', 'Desná, odbočka'
ZB, ZS = 'Železný Brod, Terminál u železniční stanice', 'Železný Brod, sokolovna'

# ------------------------------------------------------------------------------------------------ Jablonec - Rychnov - Hodkovice, Rádlo
CUR = '115'
line(CUR, [ELP, AN, 'Rádlo, odbočka', RY, HO],
 sim('115', 60, row(AN, RY, '13:00', 11), row(RY, AN, '13:43', 22)),
 sim('115 Hodkovice', 480, row(ELP, HO, '14:12', 13), row(HO, ELP, '15:05', [('115', 16, HO, AN), ('115', 14, AN, ELP)], core_to=AN)))
CUR = '150'
line(CUR, [AN, 'Rychnov u Jablonce nad Nisou, hlavní silnice', HO],
 sim('150', 480, row(AN, HO, '13:23', 13), row(HO, AN, '14:13', 14)))
CUR = '151'; RK = 'Rádlo, u kostela'
line(CUR, [AN, 'Rádlo, restaurace na Rychtě', RK],
 sim('151', 80, row(AN, RK, '12:20', 19), row(RK, AN, '12:36', 22)))

# ------------------------------------------------------------------------------------------------ Jablonec - Frýdštejn - Turnov, Malá Skála
CUR = '341'; TL, TU = 'Turnov, Na Lukách', 'Turnov, Terminál u železniční stanice'; FN, VO, MJ = 'Frýdštejn, náves', 'Frýdštejn, Voděrady', 'Jenišovice, Marjánka'
line(CUR, [AN, 'Dalešice', FN, VO, MJ, 'Jenišovice', TU, TL],
 sim('341 Voděrady', 120, row(AN, TL, '12:36', 17, via=[VO]), row(TL, AN, '13:33', 20, via=[VO])),
 sim('341 Marjánka', 120, row(AN, TL, '13:36', 19, via=[MJ]), row(TL, AN, '14:33', 18, via=[MJ])),
 sim('341 Frýdštejn', 480, row(TL, FN, '13:03', 44, core_to=FN), row(FN, TL, '13:32', 45, starts=True), row(TL, AN, '14:03', 18), row(AN, TL, '15:06', 47)))
CUR = '342'; VS, DA = 'Malá Skála, Vranové, u sokolovny', 'Dalešice'
line(CUR, [AN, DA, 'Malá Skála, Mukařov, Filka', VS, 'Rakousy, rozcestí', TU],
 sim('342', 120, row(TU, AN, '13:50', 13), row(AN, TU, '12:50', 14)),
 sim('342 Mukařov', 480, row(VS, DA, '15:05', 15, starts=True), back(DA, VS, 16)))
CUR = '152'
line(CUR, [HO, 'Frýdštejn, Bezděčín', FN],
 sim('152', 120, row(HO, FN, '13:47', 3), row(FN, HO, '14:00', 4)))

# ------------------------------------------------------------------------------------------------ Jablonec - Liberec
CUR = '141'; LI, FU = 'Liberec, autobusové nádraží', 'Liberec, Fügnerova'; VI, JX = J + 'Podhorská Vikýř', J + 'Horní náměstí'
line(CUR, [LI, FU, J + 'Rýnovice, křižovatka', J + 'Mšeno, škola', ELP, AN],
 sim('141', 30, row(LI, AN, '12:55', 43, core_to=ELP), row(AN, LI, '12:20', 40, core_to=FU, via=[VI])),
 sim('141 Jablonex', 60, row(FU, AN, '13:20', 91, notvia=[VI]), row(AN, FU, '14:40', 86, notvia=[VI])))

# ------------------------------------------------------------------------------------------------ the shift buses to Liberec and Mladá Boleslav
CUR = '740'; PJ, NE = 'Liberec, Průmyslová zóna Jih', J + 'nemocnice'
line(CUR, [TT, 'Smržovka, náměstí T. G. Masaryka', NE, AN, J + 'Liberecká', PJ],
 sim('740', 480, row(TT, PJ, '12:20', 3), row(PJ, TT, '14:20', [('740', 4, PJ, TC), ('740', 2, TC, TT)], core_to=TC)),
 sim('740 Jablonec', 480, row(AN, PJ, '13:05', 13), row(PJ, AN, '14:10', 14)))
CUR = '750'; MB = 'Mladá Boleslav, autobusové stanoviště'
line(CUR, [TT, 'Smržovka, náměstí T. G. Masaryka', AN, 'Rychnov u Jablonce nad Nisou, hlavní silnice', MB],
 sim('750', 480, row(TT, MB, '12:15', 3), row(MB, TT, '14:25', 4)))

# ------------------------------------------------------------------------------------------------ Jablonec - Smržovka - Tanvald - Harrachov
CUR = '741'
line(CUR, [AN, ELP, RPZ, 'Smržovka, náměstí T. G. Masaryka', TC, TT, DO],
 sim('741', 120, row(AN, DO, '14:02', 15, core_to=TC, via=[ELP]), row(DO, AN, '13:04', 20, core_to=ELP)),
 sim('741 12:58', 480, row(AN, DO, '12:58', 13), row(DO, AN, '14:04', 20)),
 sim('741 Rýnovice', 480, row(AN, TC, '14:08', 17, via=[RPZ]), row(TC, AN, '12:58', 2, via=[RPZ])))
CUR = '742'; HA, BM, HV = 'Harrachov, autobusové nádraží', 'Smržovka, Bílý mlýn', 'Smržovka, Horní Ves'
line(CUR, [HN, AN, 'Nová Ves nad Nisou, obecní úřad', BM, HV, TC, TT, 'Kořenov, odbočka', HA],
 sim('742', 120, row(HN, TT, '13:34', 17, core_to=TC, via=[BM]), row(TT, HN, '13:45', 16, core_to=AN, via=[HV])),
 sim('742 Harrachov', 240, row(HN, HA, '12:34', 11), row(HA, HN, '14:10', 18, core_to=AN)),
 sim('742 Horní Ves', 240, row(HN, HA, '14:34', 3, core_to=TT), row(HA, HN, '12:10', 14, core_to=AN)))

# ------------------------------------------------------------------------------------------------ round Tanvald
CUR = '744'; JI, AL_ = 'Jiřetín pod Bukovou, obecní úřad', 'Albrechtice v Jizerských horách, pošta'; JD = 'Josefův Důl, železniční stanice'
line(CUR, [TC, TT, 'Desná, střed', AL_, JI, 'Smržovka, Dolní Smržovka, u Ráje', JD],
 sim('744', 480, row(TC, TT, ['14:15', '16:30', '18:35'], 11, core_to=JI, notvia=[JD]), row(TT, TC, ['12:32', '15:02', '17:10'], 10, core_to=JI, notvia=[JD])),
 sim('744 Josefův Důl', 480, row(TC, JD, ['9:30', '11:30'], 23), row(JD, TC, ['9:56', '11:56'], 24)))
CUR = '745'; CS, PU = 'Tanvald, Český Šumburk, otočka', 'Desná, Pustiny, střed'
line(CUR, [TC, CS, 'Tanvald, Světlá, u Žáků', PU, DO],
 sim('745 + 747', 480, row(TC, DO, ['13:40', '15:20', '17:15'], 5, core_to=CS), on('747', DO, TC, 38, 'numbered 747 from here, the bus runs straight on')),
 sim('745 Desná', 480, row(DO, TC, '14:15', 6), back(TC, DO, 11)))
CUR = '746'; SI = 'Tanvald, sídliště'
line(CUR, [TC, SI],
 sim('746', 40, row(TC, TC, '12:18', 29, core_to=SI)))
CUR = '747'; PR, VY = 'Kořenov, Příchovice, Motorest', 'Vysoké nad Jizerou, náměstí'
line(CUR, [TC, DO, 'Kořenov, železniční stanice', PR, 'Kořenov, Rejdice, hostinec', VY],
 sim('747', 60, row(TC, VY, '12:58', 11, core_to=PR), row(VY, TC, '14:02', 18)))
CUR = '748'; OT = 'Desná, otočka'
line(CUR, [TC, 'Desná, střed', OT],
 sim('748', 60, row(TC, OT, '15:40', 15), row(OT, TC, '15:05', 14)))

# ------------------------------------------------------------------------------------------------ Jablonec - Železný Brod
CUR = '841'; BZ = 'Železný Brod, Bzí, kostel'
line(CUR, [AN, KOK, 'Pěnčín', 'Pěnčín, Alšovice', BZ, ZS, ZB],
 sim('841', 60, row(AN, ZB, '13:15', 13, core_to='Pěnčín'), row(ZB, AN, '16:05', 24)))
CUR = '842'
line(CUR, [AN, KOK, 'Pěnčín, Krásná, škola', 'Skuhrov, u prodejny', ZS, ZB],
 sim('842', 60, row(AN, ZB, '14:48', 15), row(ZB, AN, '14:37', 16)))
CUR = '851'; DR, ZA, HK, JS, GL = 'Držkov, náměstí', 'Zásada, škola', 'Železný Brod, Horská Kamenice', 'Železný Brod, Jirkov, Střevelná', J + 'na Hutích sklárna'
line(CUR, [AN, KOK, 'Pěnčín, Dolní Černá Studnice', ZA, DR, 'Loužnice', JS, HK, ZS, ZB],
 sim('851', 80, row(AN, ZB, '12:30', 19, core_to=DR, notvia=[GL]), row(ZB, AN, '12:20', 12, core_to=DR, notvia=[GL])),
 sim('851 Na Hutích', 480, row(AN, ZB, '14:37', 17, via=[GL]), row(ZB, AN, '13:10', 4, via=[GL])),
 sim('851 Horská Kamenice', 120, row(ZB, ZB, '15:50', [('851', 38, ZB, HK), ('851', 36, HK, JS), ('851', 33, JS, ZB)], core_to=HK)))

# ------------------------------------------------------------------------------------------------ Tanvald - Velké Hamry - Zásada, Držkov
CUR = '852'; VH, ZY = 'Velké Hamry, sokolovna', 'Zásada, Zbytky'
line(CUR, [TT, TC, VH, ZY, ZA],
 sim('852', 60, row(TT, ZA, '15:30', 15), row(ZA, TT, '13:05', 12, core_to=TC)),
 sim('852 Zbytky', 480, row(TT, VH, '13:38', 11, via=[ZY]), row(VH, TT, '14:12', 14, lay=1, starts=True)))
CUR = '853'; VL = 'Vlastiboř [JN]'                       # out by dolní ves and back by Klapanda, then the other way round: both places keep a bus both ways
line(CUR, [TT, TC, 'Plavy, křižovatka', DR, VL],
 sim('853', 120, row(TT, VL, '12:40', 35, core_to=DR), row(VL, TT, '13:11', 22, core_to=TC), row(TT, VL, '13:40', 23, core_to=DR), row(VL, TT, '14:11', 6, core_to=TC)))

# ------------------------------------------------------------------------------------------------ Harrachov
CUR = '943'; FF, HZ = 'Harrachov, hotel FIT-FUN', 'Harrachov, železniční stanice'
line(CUR, [FF, HA, HZ],
 sim('943', 60, row(FF, HZ, '13:30', 13), row(HZ, FF, '13:05', 14)))

# ------------------------------------------------------------------------------------------------ the town lines of Jablonec nad Nisou
M = 'MHD Jablonec nad Nisou '
CUR = '535101'; JA, BE = 'Janov nad Nisou, samoobsluha', 'Bedřichov, Maliník otočka'; IMP = J + 'Kokonín, IMP'
line(CUR, [BE, JA, J + 'Mšeno, škola', AN, IMP, RY],
 sim(M + '101', 60, row(JA, RY, '15:20', 49), row(RY, BE, '15:21', 50), row(BE, RY, '15:36', 51), row(RY, JA, '15:51', 52)))
CUR = '535126'; HR = 'Janov nad Nisou, Hrabětice, kaplička'
line(CUR, [JA, 'Janov nad Nisou, Semerink potraviny', HR],
 sim(M + '126', 90, row(JA, HR, '14:40', 9), row(HR, JA, '15:03', 8)))
CUR = '535103'; HP, UT, NB = J + 'Proseč nad Nisou, Horní Proseč', J + 'Proseč nad Nisou, U Tenisu', J + 'náměstí Boženy Němcové'; KON = 'Lučany nad Nisou, Jindřichov, konečná'
line(CUR, [HP, UT, AN, NB, ELP, KON],
 sim(M + '103 + 102', 60, row(HP, ELP, '13:55', 21, core_to=AN), row(ELP, AN, '14:31', 10, L='535102', note='numbered 102'), row(AN, ELP, '14:45', 13, L='535102', lay=1, note='numbered 102'), row(ELP, HP, '13:01', 24, core_to=UT, note='numbered 103')),
 sim(M + '103 Jindřichov', 480, row(ELP, KON, '7:08', 41), row(KON, ELP, '7:18', 10, lay=0)))
CUR = '535102'
line(CUR, [AN, NB, ELP])
CUR = '535104'; KO, HM, LS = J + 'Lukášov, Koruna', 'Lučany nad Nisou, Horní Maxov, kostel', 'Lučany nad Nisou, škola'
line(CUR, [KO, RPZ, AN, J + 'sídliště Šumava', LS, HM],
 sim(M + '104', 60, row(RPZ, HM, '14:01', 43, core_to=AN), row(HM, KO, '14:49', 44, core_to=AN), row(KO, LS, '13:29', 41, core_to=AN), row(LS, RPZ, '13:26', 38, core_to=AN)))
CUR = '535105'
line(CUR, [IMP, KOK, AN, NE, HP],
 sim(M + '105', 30, row(IMP, HP, '14:45', 21), row(HP, IMP, '14:14', 18, lay=0, core_to=AN)))
CUR = '535107'; ZV, RZ, PN, SU = J + 'Žižkův vrch', J + 'Rýnovice, Želivského', J + 'Jablonecké Paseky, nádraží', J + 'sídliště Šumava'
line(CUR, [ZV, AN, J + 'Mšeno, škola', RZ],
 sim(M + '107 + 116 + 106', 60, row(ZV, RZ, '14:20', 88), on('535116', RZ, PN, 86), row(PN, RZ, '14:16', 39, L='535106', note='numbered 106'), on('535107', RZ, ZV, 39)),
 sim(M + '107 + 106 + 116', 60, row(ZV, RZ, '13:50', 38), on('535106', RZ, PN, 38), row(PN, RZ, '14:46', 87, L='535116', note='numbered 116'), on('535107', RZ, ZV, 87)))
CUR = '535106'
line(CUR, [PN, SU, AN, NE, RZ])
CUR = '535116'
line(CUR, [PN, SU, AN, J + 'Nemocniční', RZ])
CUR = '535108'
line(CUR, [ZV, AN],
 sim(M + '108', 60, row(ZV, AN, '14:04', 79), row(AN, ZV, '14:15', 80)))
CUR = '535109'
line(CUR, [PN, J + 'Březová', J + 'Mšeno, škola', RPZ],
 sim(M + '109', 480, row(RPZ, PN, ['14:10', '14:43'], 24, lay=0, core_to=ELP), row(PN, RPZ, ['5:24', '14:26'], 21, lay=1)))
CUR = '535110'; MS = J + 'Mšeno, Arbesova MŠ'
line(CUR, [MS, J + 'Jablonex', AN],
 sim(M + '110', 60, row(MS, AN, '14:39', 17), row(AN, MS, '14:23', 16)))
CUR = '535112'
line(CUR, [RPZ, J + 'Mšeno, škola', AN],
 sim(M + '112', 60, row(RPZ, RPZ, '14:13', 25, core_to=AN)))
CUR = '535113'; MV = J + 'Vrkoslavice, Malé Vrkoslavice'
line(CUR, [AN, MV, KOK],
 sim(M + '113', 40, row(AN, KOK, '14:15', 11), on('535113', KOK, AN, 10, 'straight on, the passengers stay on')))

TX = os.path.join(ROOT, 'authoring', 'texts.py')         # notes, whys, checks: TEXT, CHECKS, EXC, UNMOD, STATE
TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())
for L, x in LINES.items():
    n, w = TEXT.get(L, ('', [''] * len(x['sim']))); x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

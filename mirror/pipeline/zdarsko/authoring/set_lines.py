"""The line designs of the Žďársko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 22 Dec 2026 (timetable of Tue 12 Jan 2027; the town lines as on Tue 15 Dec 2026) as plain lines there and back: two rows for one pair of ends,
an interval where 4 or more trips run each way 12:00-20:00, the real minutes every 480 where 3 or fewer do; the reasoning is in method-check-2026-12-22.md.
row() types one row: its road is one real trip (path), or real trips joined end to end (path=[(line, trip, from, to), ...]). Stop names are exact, so a renamed stop stops the run.
The texts (notes, whys, checks) are in texts.py. Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
CUR = None
def trip(L, sp):
    hit = [t for t in T[L] if t['sp'] == int(sp)]; assert len(hit) == 1, f'{L} trip {sp}: {len(hit)} trips'
    return hit[0]
def part(L, sp, a, b):
    """the stops of a real trip from a to b and the minutes to each (first call at a, last call at b)"""
    t = trip(L, sp); assert a in t['S'], (L, sp, a, t['S']); i = t['S'].index(a)
    j = len(t['S']) - 1 - t['S'][::-1].index(b) if b in t['S'] else -1
    assert j > i, (L, sp, a, b, t['S'])
    return t['S'][i:j + 1], [m - t['times'][i] for m in t['times'][i:j + 1]]
def road(path, fr, to):
    """the road of a row: path = a trip number of the line, or [(line, trip, from, to), ...] joined at the common stop; a fifth value = minutes the bus stands there before it"""
    if not isinstance(path, list): path = [(CUR, path, fr, to)]
    st, tm = [], [0]
    for p in path:
        s, m = part(*p[:4]); w = p[4] if len(p) > 4 else 0; assert not st or s[0] == st[-1], (st[-1], s[0])
        tm = tm + [tm[-1] + w + x for x in m[1:]]; st = st + s[1:] if st else s
    assert st[0] == fr and st[-1] == to, (fr, to, st[0], st[-1])
    return st, tm
def row(fr, to, at, path, knot=None, lay=2, lines=None, without=(), **k):
    """one timed row: at = its minutes ('H:MM') at fr, or at the stop `knot` on the way (then the slot at fr is worked back by the running time fr -> knot);
    without = stops the operator's notes take out of this trip although the timetable gives a minute there"""
    st, tm = road(path, fr, to); assert all(z in st for z in without); keep = [i for i, z in enumerate(st) if z not in without]; st, tm = [st[i] for i in keep], [tm[i] for i in keep]; at = at if isinstance(at, list) else [at]; assert len(at) <= 8
    d = dict(fr=fr, to=to, stops=st, rt=tm[-1], lay=lay)
    if knot: d.update(knot=knot, knot_at=at, knot_rt=tm[st.index(knot)])
    else: d['at'] = at
    if lines: d['lines'] = lines
    d.update(k); return d
DAY = ['12:00', '20:00']                                 # the window of a row with the real minutes: the whole afternoon
def sim(name, every, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=''); w = window or (DAY if every == 480 else None)
    if w: d['window'] = w
    return d
def line(L, core, *sims, anchor=None):
    al = {s for tr in T.values() for t in tr for s in t['S']}
    for x in core: assert x in al, (L, x)
    LINES[L] = dict(core=core, note='', sim=list(sims), **({'anchor': anchor} if anchor else {}))

ZA, NC, ND, NH = 'Žďár nad Sázavou, autobusové nádraží', 'Nové Město na Moravě, centrum', 'Nové Město na Moravě, Dopravní terminál', 'Nové Město na Moravě, nemocnice'
VM, BY, JI = 'Velké Meziříčí, autobusové nádraží', 'Bystřice nad Pernštejnem, autobusové nádraží', 'Jihlava, autobusové nádraží'
SV, SN, JG, JO = 'Svratka, autobusová stanice', 'Sněžné, hotel Záložna', 'Jimramov, GAMA', 'Jimramov, obecní úřad'
PB, PH, VL, NV = 'Přibyslav, Bechyňovo náměstí', 'Přibyslav, Hřiště', 'Velká Losenice', 'Nové Veselí'
DB, RS, MO, KR = 'Bobrová, Dolní Bobrová', 'Radešínská Svratka', 'Moravec', 'Křižanov, náměstí'
JZ, HT, TK = 'Žďár nad Sázavou, Jihlavská ZDAR', 'Žďár nad Sázavou, Jihlavská HETTICH', 'Žďár nad Sázavou, Tokoz'

# ------------------------------------------------------------------------------------------------ Žďár - Nové Město - Bystřice
CUR = '130'; ZI = 'Žďár nad Sázavou, Žižkova'
line(CUR, [ZA, 'Žďár nad Sázavou, Jamská', NC, BY],
 sim('130', 60, row(ZA, BY, '15:05', 34, notvia=[JZ]), row(BY, ZA, '15:05', 33, notvia=[JZ])),
 sim('130 Jihlavská', 480, row(ZA, BY, ['13:40', '14:40', '15:40'], 28, via=[JZ]), row(BY, ZA, ['12:35', '14:35', '15:35'], 25, via=[JZ])))

CUR = '136'; ZU, PT, ZS = 'Zubří', 'Nové Město na Moravě, Petrovice', 'Žďár nad Sázavou, Strojírenská ŽĎAS'
line(CUR, [ZS, ZA, 'Žďár nad Sázavou, Mělkovice', ND, ZU],
 sim('136 Petrovice', 120, row(ZS, ZU, '14:26', 21, knot=ZA, core_to=ND), row(ZU, ZS, '15:06', [('136', 40, ZU, ND), ('136', 18, ND, ZS)], core_to=JZ)),
 sim('136 nemocnice', 120, row(ZA, ZU, '15:22', 27, core_to=ND), row(ZU, ZA, '14:02', 20, core_to=JZ)))

# ------------------------------------------------------------------------------------------------ Žďár - Ostrov, Křižanov, Velká Bíteš, Velké Meziříčí
CUR = '110'; VB, BR, HO = 'Velká Bíteš, náměstí', 'Brno, ÚAN Zvonařka', 'Hodíškov'
line(CUR, [ZA, HO, DB, MO, KR, VB, BR],
 sim('110', 120, row(ZA, VB, '14:38', 21), row(VB, ZA, '14:10', 24)),
 sim('110 Křižanov', 480, row(ZA, DB, '13:18', 15), row(DB, ZA, '13:51', 20), row(ZA, KR, '15:38', 23), row(KR, ZA, '17:31', 24)),
 sim('110 Hodíškov', 480, row(ZA, HO, '13:58', 17), row(HO, ZA, '14:16', 22)),
 sim('110 Brno', 480, row(ZA, BR, '17:38', 3, core_to=DB), row(BR, ZA, '14:30', 26)))

CUR = '117'
line(CUR, [ZA, 'Ostrov nad Oslavou', 'Radostín nad Oslavou', VM],
 sim('117', 60, row(ZA, VM, '15:37', 21), row(VM, ZA, '15:32', 22)))

# ------------------------------------------------------------------------------------------------ Žďár - Jámy - Bobrová, Nové Město - Bobrová
CUR = '119'; MI, OL, JA = 'Mirošov [ZR]', 'Zvole, Olešinky', 'Jámy'
line(CUR, [ZA, JA, RS, DB, MI, MO],
 sim('119', 120, row(ZA, MI, '14:42', 15, core_to=DB), row(MI, ZA, '15:28', 20, core_to=ZA)),
 sim('119 Moravec', 480, row(MO, ZA, '12:30', 12), row(ZA, JA, '13:22', 11), row(JA, ZA, '13:40', 14), row(ZA, MO, '14:02', [('119', 13, ZA, DB), ('119', 25, DB, MO, 1)], core_to=DB)))

CUR = '139'; JK = 'Nové Město na Moravě, Jiříkovice'
line(CUR, [NC, JK, 'Dlouhé', DB, ZA, RS],
 sim('139 + 119 + 118', 480, row(NC, DB, '13:45', 13), row(DB, ZA, '14:12', [('119', 18, DB, ZA)], lines=['119'], tp=True, note='the bus runs on as 119'),
     row(ZA, RS, '15:42', [('119', 17, ZA, RS)], lines=['119']), row(RS, NC, '16:11', [('118', 10, RS, NC)], lines=['118'], tp=True, note='the bus runs on as 118')),
 sim('139', 480, row(NC, DB, ['14:55', '16:10', '18:40'], 15), row(DB, NC, ['12:35', '15:20', '17:30'], 14)),
 sim('139 Jiříkovice', 480, row(NC, JK, ['14:23', '16:23'], 16), row(JK, NC, ['14:35', '16:35'], 23)))

CUR = '118'; BD, OS, HL = 'Bohdalec', 'Ostrov nad Oslavou', 'Nové Město na Moravě, Hlinné'
line(CUR, [NC, RS, HL, HO, OS, BD],
 sim('118', 480, row(NC, BD, ['13:40', '15:05', '18:23'], [('118', 5, NC, OS), ('118', 7, OS, BD)], core_to=OS), row(BD, NC, ['14:21', '15:46', '19:04'], 8)))

CUR = '145'
line(CUR, [VM, 'Křižanov, škola', 'Bobrůvka, obecní úřad', DB, RS, NC, NH],
 sim('145', 120, row(VM, NH, '16:05', 17, core_to=DB), row(NH, VM, '12:42', 12, knot=None, core_to=VM)))

CUR = '138'; ST = 'Strážek'
line(CUR, [ND, 'Křídla', 'Dolní Rožínka, autobusová stanice', ST],
 sim('138', 240, row(ND, ST, '13:05', 9), row(ST, ND, '14:13', 10, via=['Bukov']), row(ND, ST, '15:05', 9), row(ST, ND, '16:19', 12, notvia=['Bukov'])))

# ------------------------------------------------------------------------------------------------ Nové Město - Jimramov, Sněžné, Svratka, Fryšava
CUR = '135'; PZ, PA, OD = 'Polička, železniční stanice', 'Polička, autobusová stanice', 'Věcov, Odranec'
line(CUR, [NC, OD, 'Věcov', JO, 'Borovnice', PA],
 sim('135', 60, row(NC, PZ, '16:05', 31), row(PA, NC, '14:43', 30, core_to=JO)),
 sim('135 Odranec', 480, row(NC, OD, '13:00', 25), row(OD, NC, '13:23', 24, lay=1)))

CUR = '140'
line(CUR, [NC, SN, SV],
 sim('140', 60, row(NC, SV, '15:05', 17), row(SV, NC, '15:15', 20)))

CUR = '142'
line(CUR, [SN, 'Líšná, dolní', 'Javorek', JO, JG],
 sim('142', 480, row(SN, JG, ['12:23', '14:23', '15:38'], 7, core_to=JO, lay=1), row(JG, SN, ['13:17', '15:17', '17:17'], 8, knot=JO)))

CUR = '144'; FR = 'Fryšava, u Peňázů'
line(CUR, [ND, NH, 'Vlachovice [ZR]', 'Tři Studně', FR],
 sim('144', 90, row(ND, FR, '13:30', 9), row(FR, ND, '14:02', 12, core_to=NC)))

# ------------------------------------------------------------------------------------------------ Žďár - Sněžné, Svratka, Polnička, Přibyslav
CUR = '143'; LH, KS, SP = 'Lhotka [ZR]', 'Krásné', 'Spělkov'
line(CUR, [ZA, 'Vysoké', LH, 'Fryšava', SN, SP, KS],
 sim('143 Krásné', 120, row(ZA, KS, '14:43', 17, core_to=SN), row(KS, ZA, '16:19', 28)),
 sim('143 Lhotka', 120, row(ZA, LH, '13:43', 15), row(LH, ZA, '14:02', 20, lay=1)),
 sim('143 Sněžné', 480, row(SN, SP, '12:09', 9), row(SP, SN, '15:15', 10)))

CUR = '150'
line(CUR, [ZA, 'Cikháj', 'Herálec [ZR]', SV],
 sim('150', 60, row(ZA, SV, '15:42', 21), row(SV, ZA, '15:35', 24)))

CUR = '151'; SL = 'Hamry nad Sázavou, Šlakhamry'
line(CUR, [ZA, 'Hamry nad Sázavou, kulturní dům', SL],
 sim('151', 60, row(ZA, SL, '15:40', 19), row(SL, ZA, '15:00', 20)), anchor='15:00')

CUR = '157'
line(CUR, [ZA, 'Sázava', VL, PB],
 sim('157', 80, row(ZA, PB, '14:29', 15, core_to='Sázava'), row(PB, ZA, '13:51', 16, core_to=ZA)))

CUR = '158'; VP, VPO = 'Vepřová', 'Velká Losenice, Pořežín'
line(CUR, [ZA, 'Polnička, obecní úřad', VP, VL, VPO, PB],
 sim('158', 80, row(ZA, PB, '13:50', 19, core_to=VP), row(PB, ZA, '14:48', 16)),
 sim('158 Pořežín', 480, row(ZA, VPO, '14:43', 17), row(VPO, ZA, '15:59', 2, knot=None, core_to=ZA)))

CUR = '159'; PO, SM = 'Polnička, obecní úřad', 'Světnov, u mostu'
line(CUR, [ZA, PO, 'Škrdlovice', SM],
 sim('159', 480, row(ZA, PO, '13:28', 3), row(PO, ZA, '14:05', [('159', 5, PO, SM), ('159', 4, SM, ZA, 1)], core_to=SM)))

# ------------------------------------------------------------------------------------------------ Žďár - Nové Veselí, Polná, Jihlava
CUR = '154'; KO = 'Kotlasy'
line(CUR, [ZA, 'Sázava', 'Rosička', 'Matějov', NV, KO],
 sim('154 + 156', 480, row(ZA, NV, '13:00', 5), row(NV, KO, '13:34', [('156', 13, NV, KO)], lines=['156'], tp=True, note='the bus runs on as 156'),
     row(KO, NV, '13:44', [('156', 14, KO, NV)], lines=['156'], lay=1), row(NV, ZA, '13:55', 6, tp=True, lay=1, note='the bus runs on as 154')),
 sim('154', 480, row(ZA, ZA, ['14:50', '16:20', '18:20'], 8, core_to='Rosička')))

CUR = '155'; ME = 'Měřín, náměstí'
line(CUR, [ZA, NV, 'Bohdalov', 'Pavlov, I', ME],
 sim('155', 120, row(ZA, ME, '16:41', 11, core_to='Pavlov, I'), row(ME, ZA, '15:51', 12)))

CUR = '156'
line(CUR, [ZA, 'Nové Veselí, obecní úřad', KO],
 sim('156', 160, row(ZA, KO, '15:05', 9), row(KO, ZA, '15:26', 12)))

CUR = '180'
line(CUR, [ZA, 'Sázava', 'Nížkov', 'Polná, autobusová stanice', JI],
 sim('180', 80, row(ZA, JI, '14:45', 15, core_to='Polná, autobusová stanice'), row(JI, ZA, '14:56', 16)))

CUR = '185'; PD = 'Poděšín'
line(CUR, [ZA, NV, PD, 'Nížkov', PB, PH],
 sim('185', 120, row(ZA, PH, '14:42', 13, core_to=PB), row(PH, ZA, '16:25', [('185', 56, PH, PB), ('185', 18, PB, ZA)], knot=PB)),
 sim('185 Poděšín', 120, row(ZA, PD, '15:42', 15), row(PD, ZA, '16:05', 16)))

CUR = '200'
line(CUR, [ZA, NV, 'Bohdalov', 'Jamné', JI],
 sim('200', 60, row(ZA, JI, '15:32', 19), row(JI, ZA, '15:37', 20)))

# ------------------------------------------------------------------------------------------------ town lines of Žďár nad Sázavou
CUR = '845001'
line(CUR, [ZA, HT, 'Žďár nad Sázavou, Studentská', TK],
 sim('MHD Žďár 1 + 6', 480, row(ZA, HT, '14:05', 4), row(HT, TK, '14:17', 3), row(TK, ZA, '14:50', [('845006', 4, TK, ZA)], lines=['845006'], lay=1, note='the bus leaves Tokoz as 6')))
CUR = '845002'; PN = 'Žďár nad Sázavou, Pilská nádrž'
line(CUR, [ZA, 'Žďár nad Sázavou, Studentská', TK, PN], sim('MHD Žďár 2', 60, row(ZA, PN, '15:40', 15), row(PN, ZA, '15:00', 14)))
CUR = '845003'
line(CUR, [ZA, 'Žďár nad Sázavou, Jamská I', 'Žďár nad Sázavou, Sychrova'],
 sim('MHD Žďár 3', 480, row(ZA, ZA, '13:09', 5, core_to='Žďár nad Sázavou, Nádražní', only=['13:09', '5:09', '21:18']), *(row(ZA, ZA, x, n, core_to='Žďár nad Sázavou, Sychrova', skip=['13:09', '5:09', '21:18'], without=w) for x, n, w in (('14:10', 6, ()), ('15:10', 8, (HT,)), ('18:10', 10, (HT,))))))
CUR = '845004'
line(CUR, [ZA, 'Žďár nad Sázavou, Vodojem Jamborova', 'Žďár nad Sázavou, Okružní, dolní'], sim('MHD Žďár 4', 60, row(ZA, ZA, '15:50', 29)))
CUR = '845005'
line(CUR, [ZA, 'Žďár nad Sázavou, Havlíčkovo náměstí', 'Žďár nad Sázavou, Sychrova'], sim('MHD Žďár 5', 60, row(ZA, ZA, '15:13', 21)))
CUR = '845006'; ZH = 'Žďár nad Sázavou, Zelená hora, hřbitov'
line(CUR, [ZA, 'Žďár nad Sázavou, Vodojem Jamborova', ZH, TK], sim('MHD Žďár 6', 480, row(ZA, TK, ['13:00', '16:10'], 5, core_to=ZH), row(TK, ZA, ['13:55', '16:44'], 8)))
CUR = '845007'
line(CUR, [ZA, 'Žďár nad Sázavou, Brodská', TK], sim('MHD Žďár 7', 480, row(ZA, TK, '13:27', 11), row(TK, ZA, '14:00', 10)))
CUR = '845008'
line(CUR, [ZA, 'Žďár nad Sázavou, Okružní, dolní', 'Žďár nad Sázavou, Vodojem Jamborova'], sim('MHD Žďár 8', 60, row(ZA, ZA, '15:40', 23)))
CUR = '845009'
line(CUR, [ZA, 'Žďár nad Sázavou, Jamská I', HT, 'Žďár nad Sázavou, Okružní, horní'],
 sim('MHD Žďár 9', 480, row(ZA, ZA, '13:23', 10, via=[HT]), row(ZA, ZA, '14:08', 4, via=['Žďár nad Sázavou, Okružní, horní'])))

# ------------------------------------------------------------------------------------------------ town lines of Nové Město na Moravě
CUR = '845101'
line(CUR, [ND, 'Nové Město na Moravě, Dukelská', NH, 'Nové Město na Moravě, BILLA', NC], sim('MHD Nové Město 1', 480, row(ND, ND, ['13:10', '15:05'], 23)))
CUR = '845102'; MD = 'Nové Město na Moravě, MEDIN'
line(CUR, [ND, NH, MD, NC], sim('MHD Nové Město 2', 60, row(ND, ND, '15:30', 17, core_to=NH)))
CUR = '845103'
line(CUR, [ND, 'Nové Město na Moravě, Maršovská'], sim('MHD Nové Město 3', 480, row(ND, ND, ['12:55', '13:50', '15:55'], 15)))

# ------------------------------------------------------------------------------------------------ coach
CUR = '843168'; HK = 'Hradec Králové, Terminál HD'
line(CUR, [ZA, 'Ždírec nad Doubravou, cukrárna DIPP', 'Chrudim, autobusová stanice', 'Pardubice, Hlavní nádraží', HK],
 sim('Coach 843168', 480, row(ZA, HK, '5:50', 1), row(HK, ZA, '14:00', 2)))

exec(open(os.path.join(ROOT, 'authoring', 'texts.py'), encoding='utf-8').read())     # notes, whys, checks: TEXT, CHECKS, EXC, UNMOD, STATE
for L, x in LINES.items():
    n, w = TEXT.get(L, ('', [''] * len(x['sim']))); x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c.update(lines=LINES, unmodelled=UNMOD, coverage_exceptions=EXC, owner_checks=CHECKS, network_state=STATE)
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

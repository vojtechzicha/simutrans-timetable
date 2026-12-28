"""The line designs of the Domažlicko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 22 Dec 2026 (timetable of Tue 12 Jan 2027) as plain lines there and back: two rows for one pair of ends, an interval where the real buses keep one or run four times or more each way
12:00-20:00, the real minutes every 480 where they don't; the reasoning is in method-check-2026-12-22.md.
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
    """the stops of a real trip from a to b and the minutes to each (first call at a, or the second with '2:' before the name; last call at b)"""
    t = trip(L, sp); two = a.startswith('2:'); a = a[2 * two:]; assert a in t['S'], (L, sp, a, t['S']); i = t['S'].index(a)
    if two: i = t['S'].index(a, i + 1)
    j = len(t['S']) - 1 - t['S'][::-1].index(b) if b in t['S'] else -1
    assert j > i, (L, sp, a, b, t['S'])
    return t['S'][i:j + 1], [m - t['times'][i] for m in t['times'][i:j + 1]]
def road(path, fr, to):
    """the road of a row: path = a trip number of the line, or [(line, trip, from, to), ...] joined at the common stop; a fifth value = the minutes to the last stop of the part, where the real bus stands there"""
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

DP, DV = 'Domažlice, Poděbradova', 'Domažlice, Vlakové nádraží'
HT, HP, PLA = 'Horšovský Týn', 'Horšovský Týn, Pivovarská ulice', 'Horšovský Týn, Plastik'
PZ, PSK = 'Poběžovice, železniční stanice', 'Poběžovice, škola'
KD, KS, KO = 'Kdyně, autobusová stanice', 'Koloveč, škola', 'Koloveč'
SZ, SN, SPO = 'Staňkov, železniční stanice', 'Staňkov, náměstí', 'Staňkov, Pomník padlých'

# ------------------------------------------------------------------------------------------------ Domažlice - Horšovský Týn - Plzeň
CUR = '621'; PL = 'Plzeň, Terminál Hlavní nádraží'
line(CUR, [DP, HT, SN, 'Stod', 'Plzeň, Bory', PL],
 sim('621', 60, row(DP, PL, '13:00', 17), row(PL, DP, '13:30', 10)))
CUR = '631'; HMK = 'Horšovský Týn, Horní Metelsko, kaplička'
line(CUR, [DV, DP, HT, HP, PLA],
 sim('631', 60, row(DP, HP, '13:30', 23), row(HT, DP, '13:15', 26)),
 sim('631 + 648', 480, row(DV, HMK, '13:25', [('631', 19, DV, PLA), ('648', 33, PLA, HMK)], lines=['631', '648'], core_to=PLA), row(HMK, DV, '14:00', [('648', 34, HMK, PLA), ('631', 24, PLA, DV)], lines=['631', '648'], core_to=PLA)))

# ------------------------------------------------------------------------------------------------ out of Horšovský Týn
CUR = '648'; TA = 'Horšovský Týn, Tasnovice'
line(CUR, [HP, PLA, HMK, TA],
 sim('648', 480, row(HP, TA, ['14:20', '15:15', '16:18'], 5, core_to=HMK), row(TA, HP, ['14:40', '15:35', '16:38'], 10)))
CUR = '642'; HO, BAB = 'Hostouň', 'Hostouň, Babice'
line(CUR, [HP, 'Srby u Domažlic', HO, BAB],
 sim('642', 90, row(HP, BAB, '14:10', 17, core_to=HO), row(BAB, HP, '13:31', 10, lay=1)))
CUR = '643'
line(CUR, [DP, 'Meclov, Třebnice', 'Meclov', HP],
 sim('643', 120, row(DP, HP, '13:05', 10), row(HP, DP, '14:18', 9)))
CUR = '640'
line(CUR, [PSK, 'Meclov', HT, HP],
 sim('640', 120, row(PSK, HP, '12:50', 9), row(HT, PSK, '13:55', 8)))
CUR = '644'; OP = 'Horšovský Týn, Oplotec'; HM = 'Horšovský Týn, Horní Metelsko'; KOC = 'Horšovský Týn, Kocourov'
line(CUR, [HP, HM, KOC, 'Mířkov', 'Vidice [DO]', OP],
 sim('644', 480, row(HP, OP, ['13:50', '15:15'], 9, via=[KOC]), row(OP, HP, ['14:35', '16:00'], 10, via=[KOC])),
 sim('644 Horní Metelsko', 480, row(HP, OP, ['12:28', '17:06'], 3, via=[HM]), row(OP, HP, ['13:30', '17:46'], 8, via=[HM])))
CUR = '645'; OS, VM, JI = 'Velký Malahov, Ostromeč', 'Velký Malahov', 'Velký Malahov, Jivjany'
line(CUR, [HP, 'Semněvice', 'Mezholezy u Horšovského Týna', VM, OS],
 sim('645', 480, row(HP, OS, ['12:45', '13:52', '16:20', '17:27'], [('645', 14, HP, JI), ('645', 20, JI, VM), ('645', 8, '2:' + VM, OS)], via=['Semněvice, Pocinovice, rozcestí 0.7'], core_to='Semněvice'), row(OS, HP, ['13:35', '14:51', '17:11', '18:18'], 11, lay=1, starts=True)),
 sim('645 Velký Malahov', 480, row(HP, VM, '15:20', 20, core_to=OS), row(VM, HP, '15:49', 13, lay=1, core_to='Mezholezy u Horšovského Týna')))
CUR = '646'
line(CUR, [SZ, 'Puclice', HP],
 sim('646', 480, row(HP, SZ, ['11:25', '12:25', '14:36', '15:35', '16:27'], 8), row(SZ, HP, ['11:53', '14:10', '15:05', '16:01', '16:53'], 5)))
CUR = '647'; LS, HR, POH, KN = 'Blížejov, Lštění', 'Hradiště u Domažlic', 'Blížejov, u pohostinství', 'Kanice [DO]'
line(CUR, [HP, 'Blížejov', 'Osvračín', LS, KN, HR],
 sim('647', 480, row(HP, LS, ['12:25', '16:10'], 9, core_to='Osvračín'), row(LS, HP, ['12:59', '16:35'], 12, via=['Osvračín']),
     row(HP, HR, ['14:58', '17:15'], [('647', 13, HP, POH), ('647', 17, POH, KN), ('647', 13, KN, HR)], core_to=KN), row(HR, HP, ['15:40', '17:57'], 16)))
CUR = '842'; HZ, MIL = 'Holýšov, železniční stanice', 'Milavče'
line(CUR, [DP, MIL, 'Osvračín', SZ, HZ],
 sim('842', 480, row(DP, HZ, ['12:25', '13:25', '18:15'], [('842', 15, DP, SPO), ('842', 17, SPO, HZ)], core_to=SZ), row(HZ, DP, ['13:44', '15:00', '19:15'], [('842', 14, HZ, MIL), ('861', 24, MIL, DP)], core_to=SZ)))
CUR = '576'; KR, ME = 'Staňkov, Krchleby, II', 'Merklín'
line(CUR, [SZ, SN, KR, ME],
 sim('576', 120, row(SZ, KR, '12:35', 10), row(KR, SZ, '12:45', 9)),
 sim('576 Merklín', 480, row(ME, SN, '14:05', 3), row(SN, ME, '15:14', 4)))

# ------------------------------------------------------------------------------------------------ Domažlice - Kdyně - Klatovy, Mrákov, Pasečnice, Folmava
CUR = '821'; KL = 'Klatovy, Terminál-nádraží'
line(CUR, [DP, 'Zahořany, u obchodu', KD, KL],
 sim('821', 60, row(DP, KL, '13:03', 21), row(KL, DP, '13:00', 28)),
 sim('821 Kdyně', 60, row(DP, KD, '13:33', 29), row(KD, DP, '13:05', 36)),
 sim('821 Zahořany', 240, row(DP, KD, '13:53', 23, via=['Zahořany, u obchodu']), row(KD, DP, '14:25', 30, via=['Zahořany, u obchodu'])))
CUR = '833'; VS, ZS, TL = 'Všeruby [DO]', 'Mrákov, ZŠ', 'Tlumačov'
line(CUR, [DP, DV, ZS, 'Mrákov', TL, VS],
 sim('833', 60, row(DP, DP, '12:38', 11, core_to=ZS)),
 sim('833 Všeruby', 480, row(DP, VS, ['12:12', '15:12', '17:12'], 19), row(VS, DP, ['12:51', '15:51', '17:51'], 14)))
CUR = '832'; PE = 'Pelechy'
line(CUR, [DV, 'Nevolice', 'Pasečnice', PE],
 sim('832', 60, row(DV, PE, '12:05', 11), row(PE, DV, '12:30', 12)))
CUR = '831'; FC, CKS = 'Česká Kubice, Folmava, celnice', 'Česká Kubice, škola'
line(CUR, [DV, DP, 'Babylon, koupaliště', CKS, 'Česká Kubice, Folmava', FC],
 sim('831', 90, row(DV, FC, '12:45', 11, core_to='Česká Kubice, Folmava'), row(FC, DV, '13:20', [('831', 20, FC, CKS), ('831', 12, CKS, DV)], core_to=DP)))

# ------------------------------------------------------------------------------------------------ Domažlice - Koloveč
CUR = '861'
line(CUR, [DP, 'Milavče, Radonice', HR, KN, KS],
 sim('861', 90, row(DP, KS, '13:35', 13, core_to=KO), row(KS, DP, '14:10', 10)))
CUR = '862'
line(CUR, [DP, 'Zahořany, náves', 'Němčice [DO]', 'Úboč', KO, KS],
 sim('862', 480, row(DP, KS, ['11:45', '14:35'], 7, via=['Zahořany, náves'], core_to=KO), row(KO, DP, ['12:35', '15:50'], 10)))
CUR = '863'; OPR = 'Zahořany, Oprechtice, náves'; ST = 'Zahořany, Stanětice'
line(CUR, [DP, 'Zahořany, náves', ST, 'Zahořany, Hříchovice', OPR],
 sim('863', 60, row(DP, OPR, '13:12', 3, core_to=ST), row(OPR, DP, '13:37', 2)))
CUR = '864'; SY = 'Srbice, Strýčkovice'
line(CUR, [KO, 'Srbice', SY],
 sim('864', 480, row(KO, SY, ['13:10', '14:42', '15:38'], 7), row(SY, KO, ['13:28', '15:20', '15:55'], 6)))
CUR = '873'; CE = 'Černíkov'
line(CUR, [KS, KO, 'Všepadly', CE, 'Němčice [DO]', DP],
 sim('873 + 862', 480, row(KS, CE, '12:40', 3), row(CE, KO, '12:55', 4, lay=1), row(KO, DP, '13:10', [('862', 8, KO, DP)], lines=['862']), row(DP, KO, '16:45', [('862', 9, DP, KO)], lines=['862'], via=['Kout na Šumavě, Nový Dvůr'])))

# ------------------------------------------------------------------------------------------------ out of Kdyně
CUR = '834'; MLY = 'Mrákov, Mlýneček'; TIS = 'Mrákov, Tisová, lom'; SPA = 'Spáňov'
line(CUR, [KD, TIS, SPA, ZS, MLY],
 sim('834', 480, row(KD, MLY, ['12:13', '15:27'], 13, core_to=ZS, via=[TIS]), row(MLY, KD, ['13:03', '15:53'], 10),
     row(KD, MLY, ['14:30', '17:10'], 15, via=[SPA], core_to=ZS), row(MLY, KD, ['14:57', '17:37'], [('834', 14, MLY, ZS), ('834', 12, ZS, KD)], via=[SPA])))
CUR = '835'; HY = 'Všeruby, Hyršov'
line(CUR, [KD, VS, HY],
 sim('835', 480, row(KD, HY, ['14:25', '15:32', '18:40'], 9), row(HY, KD, ['13:04', '15:05', '16:07'], 14)))
CUR = '836'
line(CUR, [KD, 'Brnířov, ves', 'Nová Ves u Kdyně', HY, VS],
 sim('836', 480, row(KD, HY, '14:40', 7), row(HY, KD, '15:09', 8), row(KD, VS, '15:55', [('836', 9, KD, HY), ('836', 5, HY, VS, 9)], core_to=HY), row(VS, KD, '13:00', 6)))
CUR = '837'
line(CUR, [KD, 'Kdyně, Podzámčí'],
 sim('837', 480, row(KD, KD, ['12:25', '14:25'], 5)))
CUR = '871'
line(CUR, [KD, 'Loučim', 'Dlažov, Buková', CE],
 sim('871', 480, row(KD, CE, ['12:28', '15:08'], 7), row(CE, KD, ['13:04', '15:44'], 8)))
CUR = '872'
line(CUR, [KD, 'Mezholezy u Kdyně', 'Úsilov', 'Černíkov, Vílov', CE],
 sim('872', 480, row(KD, CE, ['12:40', '15:00', '17:05'], 13, core_to='Úsilov'), row(CE, KD, ['13:16', '15:45', '17:42'], 10)))
CUR = '874'; POC, CHL, ORL, STF = 'Pocinovice', 'Chodská Lhota, I', 'Pocinovice, Orlovice', 'Chodská Lhota, Štefle'
line(CUR, [KD, STF, CHL, 'Libkov [DO]', POC, ORL],
 sim('874', 480, row(KD, POC, '13:30', 15), row(POC, KD, '14:22', 14), row(KD, ORL, '15:10', 11), row(ORL, KD, '15:35', 4)),
 sim('874 Štefle', 480, row(KD, STF, '14:15', 9), row(STF, KD, '14:28', 12, lay=1, starts=True)))

# ------------------------------------------------------------------------------------------------ Domažlice - Klenčí - Díly
CUR = '634'; DI, KSK, KNA = 'Díly, obecní úřad', 'Klenčí pod Čerchovem, škola', 'Klenčí pod Čerchovem, nádraží'
line(CUR, [DV, DP, 'Újezd [DO]', 'Trhanov', KSK, 'Postřekov, II', DI],
 sim('634', 60, row(DV, DI, '13:36', 14, core_to='Újezd [DO]'), row(DI, DV, '13:40', 23, core_to=DP)))
CUR = '641'; PEC = 'Pec'
line(CUR, [KSK, 'Trhanov', PEC],
 sim('641', 60, row(KSK, PEC, '14:00', 10), row(PEC, KSK, '14:40', 11, core_to='Trhanov')))
CUR = '639'; NEM = 'Nemanice, Novosedelské Hutě'
line(CUR, [KNA, 'Klenčí pod Čerchovem, Capartice', NEM],
 sim('639', 480, row(KNA, NEM, ['12:03', '14:10', '15:15', '18:05'], 8), row(NEM, KNA, ['12:28', '14:37', '16:35', '18:31'], 9, lay=1)))

# ------------------------------------------------------------------------------------------------ Domažlice - Poběžovice and out of Poběžovice
CUR = '633'; OT, NK = 'Otov', 'Nový Kramolín'
line(CUR, [DV, DP, 'Draženov, u kapličky', OT, NK, PSK, PZ],
 sim('633 Otov', 120, row(DV, PZ, '14:35', 20, via=[OT]), row(PZ, DV, '15:45', 23, via=[OT], core_to=DP)),
 sim('633 Nový Kramolín', 120, row(DV, PZ, '13:35', 24, via=[NK]), row(PZ, DV, '14:50', 19, via=[NK], core_to=DP)))
CUR = '635'; RY = 'Rybník, bytovky'
line(CUR, [DV, PZ, PSK, HO, 'Mutěnín, II', RY],
 sim('633 + 635', 480, row(DV, RY, '12:03', [('633', 14, DV, PZ, 49), ('635', 8, PZ, RY)], lines=['633', '635'], core_to=PZ), row(RY, PZ, '13:25', [('635', 9, RY, PSK), ('635', 5, PSK, PZ)], core_to=HO, lay=1),
     row(PZ, RY, '14:52', 12), row(RY, PZ, '15:30', [('635', 9, RY, PSK), ('635', 5, PSK, PZ)], core_to=HO), back(PZ, DV, 35)))
CUR = '636'; RK = 'Rybník, křižovatka'
line(CUR, [RK, 'Hora Svatého Václava', PZ],
 sim('636', 480, row(RK, PZ, ['12:03', '14:43'], 7, lay=1), row(PZ, RK, ['14:10', '16:15'], 8)))
CUR = '637'; VR = 'Mnichov, Vranov'
line(CUR, [PZ, PSK, 'Mnichov', VR],
 sim('637', 120, row(PZ, VR, '12:52', 10), row(VR, PZ, '13:08', 11, core_to=PSK)))
CUR = '638'; OH, SED = 'Poběžovice, Ohnišťovice', 'Poběžovice, Sedlec'
line(CUR, [PSK, PZ, OH, SED],
 sim('638', 480, row(PSK, OH, '13:35', 7), row(OH, PZ, '13:46', 8, lay=1), row(PSK, SED, '14:11', 6), row(SED, PZ, '14:19', 5, lay=1)))
CUR = '632'; BN, BM, ZE = 'Bělá nad Radbuzou, nádraží', 'Bělá nad Radbuzou, město', 'Bělá nad Radbuzou, Železná'
line(CUR, [BN, BM, ZE, HO],
 sim('632', 480, row(BN, ZE, ['14:05', '16:30'], 5), row(ZE, BM, ['14:35', '17:10'], 6), row(BM, HO, ['15:17', '17:40'], 8), row(HO, BM, ['15:48', '18:02'], 7)))

# ------------------------------------------------------------------------------------------------ MHD Domažlice
CUR = '405611'; NEMO, ZAV = 'Domažlice, nová nemocnice', 'Domažlice, Cihlářská, závodiště'
line(CUR, [NEMO, 'Domažlice, Baarova I.', DP, DV, ZAV],
 sim('MHD Domažlice 611', 60, row(NEMO, ZAV, '14:10', [('405611', 15, NEMO, DV), ('405611', 23, DV, ZAV)], core_to=DV), row(ZAV, NEMO, '14:40', 34)))

TX = os.path.join(ROOT, 'authoring', 'texts.py')         # notes, whys, checks: TEXT, CHECKS, EXC, UNMOD, STATE
TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())
for L, x in LINES.items():
    n, w = TEXT.get(L, ('', [''] * len(x['sim']))); x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

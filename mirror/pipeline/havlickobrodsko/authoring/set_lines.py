"""The line designs of the Havlíčkobrodsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 22 Dec 2026 (timetable of Tue 12 Jan 2027) as plain lines there and back: two rows for one pair of ends, an interval where 4 or more trips run
each way 12:00-20:00, the real minutes every 480 where 3 or fewer do; the reasoning is in method-check-2026-12-22.md.
row() types one row: its road is one real trip (path), or real trips joined end to end (path=[(line, trip, from, to), ...], the join named in the text).
Stop names are exact, so a renamed stop stops the run. Line 195 is Jihlavsko's: its two trips of 193 + 195 are read from that sheet's trips.json (config cross_trips).
Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
CROSS = {'195': '../jihlavsko/data/derived/trips.json'}
T = lib.load('trips.json')
for l, p in CROSS.items(): T[l] = json.load(open(lib.rel(p), encoding='utf-8'))[l]
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
CUR = None
def part(L, sp, a, b):
    """the stops of a real trip from a to b and the minutes to each (first call at a, last call at b)"""
    hit = [t for t in T[L] if t['sp'] == sp]; assert len(hit) == 1, f'{L} trip {sp}: {len(hit)} trips'; t = hit[0]
    assert a in t['S'], (L, sp, a, t['S']); i = t['S'].index(a)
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
    d = dict(name=name, every=every, legs=list(legs), why=''); w = window or (DAY if every == 480 else None)
    if w: d['window'] = w
    return d
def line(L, core, *sims, anchor=None):
    al = {s for tr in T.values() for t in tr for s in t['S']}
    for x in core: assert x in al, (L, x)
    LINES[L] = dict(core=core, note='', sim=list(sims), **({'anchor': anchor} if anchor else {}))

HB, HS, ZL, LI, US = 'Havlíčkův Brod, Dopravní terminál', 'Havlíčkův Brod, Stavební škola', 'Lípa, ZŠ', 'Lípa [HB]', 'Úsobí, náměstí'
JI, HR, BK, VJ = 'Jihlava, autobusové nádraží', 'Herálec [HB]', 'Boňkov', 'Větrný Jeníkov, náměstí'
ST, SM, SL, OK = 'Štoky, náměstí', 'Štoky, Smilov', 'Šlapanov, náměstí', 'Okrouhlička'
PZ, PB = 'Přibyslav [HB], železniční stanice', 'Přibyslav, Bechyňovo náměstí'
CZ, CN = 'Chotěboř, železniční stanice', 'Chotěboř, náměstí TGM'
ZZ, HA = 'Ždírec nad Doubravou, železniční stanice', 'Habry, autobusová stanice'
JL, KM = 'Jilem [HB]', 'Kámen [HB]'
SZ, SK, SB = 'Světlá nad Sázavou, železniční stanice', 'Světlá nad Sázavou, Komenského', 'Světlá nad Sázavou, Bohemia'
LH, LP, LS = 'Ledeč nad Sázavou, Husovo náměstí', 'Ledeč nad Sázavou, Podolí', 'Ledeč nad Sázavou, sídliště Plácky'
HU, GN, GZ = 'Humpolec, autobusové nádraží', 'Golčův Jeníkov, náměstí TGM', 'Golčův Jeníkov, železniční zastávka'

# ------------------------------------------------------------------------------------------------ Havlíčkův Brod: west and south
CUR = '190'
line(CUR, [HB, ZL, US, JI],
 sim('190', 60, row(HB, JI, '12:13', 16, core_to=US), row(JI, HB, '12:43', 15, core_to=US)))

CUR = '191'
line(CUR, [HB, ZL, US, HR, BK],
 sim('191', 120, row(ZL, BK, '12:32', 7, core_to=US), row(BK, HB, '13:06', 6), back(HB, ZL, 15)))

CUR = '192'
line(CUR, [HB, 'Michalovice [HB]', 'Herálec, křižovatka', VJ],
 sim('192', 90, row(HB, VJ, '12:13', 13), row(VJ, HB, '13:01', 16, core_to='Herálec, křižovatka')))

CUR = '193'
line(CUR, [HB, OK, ST, SM, SL],
 sim('193', 120, row(HB, SL, '12:10', 13, core_to=ST), row(SL, HB, '13:10', 14)),
 sim('193 Lípa', 480, row(LI, ST, ['13:30', '15:30'], 53), row(ST, LI, ['13:58', '15:58'], [('193', 54, ST, ZL), ('191', 9, ZL, LI)], core_to=ZL)),
 sim('193 + 195', 480, row(JI, SM, '15:34', [('195', 13, JI, ST), ('193', 15, ST, SM)], lines=['195', '193'], core_to=ST), row(SM, JI, '16:00', [('193', 16, SM, ST), ('195', 20, ST, JI)], lines=['193', '195'], core_to=ST, lay=0)))

CUR = '194'; SKR = 'Okrouhlička, Skřivánek'
line(CUR, [HB, SKR, JI],
 sim('194', 120, row(HB, JI, '13:10', 11), row(JI, HB, '12:05', 14)))

# ------------------------------------------------------------------------------------------------ Havlíčkův Brod: east
CUR = '210'; PO = 'Polná, autobusová stanice'
line(CUR, [HB, 'Šlapanov, hřbitov', PO],
 sim('210', 80, row(HB, PO, '12:01', 14), row(PO, HB, '12:46', 13)))

CUR = '211'
line(CUR, [HS, HB, 'Dlouhá Ves [HB]', PB, PZ],
 sim('211', 80, row(HS, PZ, '12:12', 13, core_to=PB), row(PZ, HS, '12:58', 14)))

CUR = '212'
line(CUR, [HB, 'Stříbrné Hory', PZ],
 sim('212', 80, row(HB, PZ, '12:56', 9), row(PZ, HB, '12:16', 12)))

BO, CB, JM, OU = 'Havlíčkova Borová', 'Česká Bělá', 'Havlíčkův Brod, Jilemník', 'Oudoleň, křižovatka'
CUR = '213'
line(CUR, [CN, 'Jitkov', 'Oudoleň, křižovatka', BO],
 sim('213', 90, row(CN, BO, '12:33', 11), row(BO, CN, '13:22', 14, core_to='Jitkov')))
CUR = '214'
line(CUR, [HB, JM, CB, BO],
 sim('214 + 215', 120, row(HB, BO, '12:12', 7, core_to=CB), row(BO, HB, '13:10', [('215', 12, BO, HB)], lines=['215'])))
CUR = '215'
line(CUR, [HB, 'Krátká Ves', 'Česká Bělá, horní', BO],
 sim('215 + 214', 120, row(HB, BO, '13:12', [('215', 11, HB, OU), ('215', 7, OU, BO)]), row(BO, HB, '12:00', [('214', 12, BO, JM), ('214', 10, JM, HB)], lines=['214'])))

CUR = '216'; KN = 'Šlapanov, Kněžská'
line(CUR, [PB, KN],
 sim('216', 480, row(PB, KN, ['12:42', '15:17'], 5), row(KN, PB, ['13:01', '15:36'], 6)))

CUR = '223'
line(CUR, [CN, CB, PB, PZ],
 sim('223', 90, row(CN, PZ, '13:05', 15, core_to=PB), row(PZ, CN, '12:22', 12, core_to=CB)))

# ------------------------------------------------------------------------------------------------ Havlíčkův Brod: north
CUR = '220'
line(CUR, [HB, 'Dolní Krupá', 'Rozsochatec', CZ],
 sim('220', 80, row(HB, CZ, '12:52', 18), row(CZ, HB, '12:12', 13)))

CUR = '221'; HK, UD = 'Horní Krupá', 'Horní Krupá, Údolí'
line(CUR, [HB, 'Knyk', HK, UD],
 sim('221', 120, row(HB, UD, '12:32', 13), row(UD, HB, '13:05', 20, lay=1), row(HB, HK, '13:32', 15, core_to=HK, notvia=[UD]), row(HK, HB, '14:01', 14, notvia=[UD])))

CUR = '222'
line(CUR, [HB, 'Břevnice', 'Rozsochatec, pošta', CN, CZ],
 sim('222', 120, row(HB, CZ, '12:45', 9), row(CZ, HB, '13:40', 16)))

CUR = '224'
line(CUR, [CZ, JL, KM, 'Tis, I', HA],
 sim('224', 120, row(CZ, HA, '12:15', 7), row(HA, CZ, '13:08', 10)))

CUR = '225'
line(CUR, [HB, 'Radostín [HB]', KM, JL, HA],
 sim('225', 60, row(HB, HA, '12:13', 17), row(HA, HB, '12:11', 16)),
 sim('225 Jilem', 480, row(HB, JL, ['13:33', '15:33'], 15), row(JL, HB, ['14:16', '16:16'], 20)))

# ------------------------------------------------------------------------------------------------ Habry, Vilémov, Golčův Jeníkov
CUR = '227'; UP, PU = 'Uhelná Příbram', 'Uhelná Příbram, Pukšice'
line(CUR, [CZ, CN, 'Nejepín', UP, PU, HA],
 sim('227', 480, row(CZ, HA, ['14:40', '17:40'], 11), row(HA, CZ, ['12:32', '15:22'], 14)),
 sim('227 Pukšice', 480, row(CZ, PU, ['13:40', '16:00'], 13), row(PU, CZ, ['14:09', '16:28'], 12, core_to=CN, lay=1)))

CUR = '226'; VS, VN, UZ = 'Vilémov, ZŠ', 'Vilémov, náměstí', 'Uhelná Příbram, ZŠ'
line(CUR, [VS, VN, UZ],
 sim('226', 480, row(VS, UZ, ['13:48', '16:03'], 5), row(UZ, VS, ['14:06', '16:26'], 8, core_to=VN)))

CUR = '228'
line(CUR, [HA, 'Leškovice', VS],
 sim('228', 480, row(VS, HA, '12:39', 4), row(HA, VS, '13:00', 3), row(VS, HA, '14:45', 6), row(HA, VS, '15:00', 5)))

CUR = '229'
line(CUR, [HA, 'Chrtníč'],
 sim('229 + 224', 120, row(HA, HA, '12:51', 5, core_to='Chrtníč'), row(HA, HA, '13:44', [('224', 51, HA, HA)], lines=['224'], core_to='Tis, I')))

CUR = '172'
line(CUR, [HA, GN, GZ],
 sim('172', 90, row(HA, GZ, '13:17', 9), row(GZ, HA, '12:30', 10)))

CUR = '170'
line(CUR, [CZ, 'Nová Ves u Chotěboře', 'Borek, hotel', VN, GN, GZ],
 sim('170', 80, row(CZ, GZ, '12:33', 15), row(GZ, CZ, '13:15', 16)))

CUR = '171'; TR, KH = 'Třemošnice, autobusová stanice', 'Golčův Jeníkov, Kobylí Hlava'
line(CUR, [GN, 'Skryje, dvůr Křemen', 'Zvěstovice', TR],
 sim('173 + 171', 120, row(GN, GN, '13:00', [('173', 5, GN, GN)], lines=['173'], core_to=KH), row(GN, TR, '13:27', 11, core_to='Vilémov, Spytice, odbočka'), row(TR, GN, '14:11', 10)))
CUR = '173'
line(CUR, [GN, KH])

# ------------------------------------------------------------------------------------------------ Chotěboř, Ždírec
CUR = '160'; ZD, CU = 'Žďár nad Sázavou, autobusové nádraží', 'Ždírec nad Doubravou, cukrárna DIPP'
line(CUR, [ZD, 'Vojnův Městec, pošta', ZZ, 'Sobíňov', CN],
 sim('160', 120, row(ZD, CN, '12:45', 17), row(CN, ZD, '12:15', 20)),
 sim('160 Ždírec', 120, row(ZD, ZZ, '13:45', 19, core_to='Vojnův Městec, pošta'), row(ZZ, ZD, '13:02', 26)),
 sim('160 Radostín', 480, row(ZZ, ZD, '13:24', 18), row(ZD, ZZ, '14:17', 15)))

CUR = '161'; RZ = 'Radostín [ZR]'
line(CUR, [RZ, 'Vojnův Městec, pošta', ZZ, 'Oudoleň, křižovatka', BO, PZ],
 sim('161', 120, row(ZZ, PZ, '13:24', 7), row(PZ, ZZ, '12:11', 10)),
 sim('161 Radostín', 480, row(ZZ, RZ, ['15:00', '16:46'], 56), row(RZ, ZZ, ['15:22', '17:24'], 55)))

CUR = '162'
line(CUR, [CN, 'Bezděkov [HB]', 'Slavíkov', 'Podmoklany', ZZ],
 sim('162', 120, row(CN, ZZ, '13:35', 11), row(ZZ, CN, '12:45', 10)))

CUR = '163'; TK = 'Trhová Kamenice, náměstí'
line(CUR, [ZZ, 'Slavíkov', TK],
 sim('163', 480, row(ZZ, 'Slavíkov', '13:27', 3, notvia=[TK]), row('Slavíkov', ZZ, '13:46', 4, notvia=[TK], lay=1), row(ZZ, TK, '14:55', 5), row(TK, ZZ, '15:44', 6)))

CUR = '164'; HO = 'Horní Bradlo, autobusová stanice'
line(CUR, [CZ, 'Libice nad Doubravou', HO],
 sim('164', 480, row(CZ, HO, ['14:40', '17:40'], 5), row(HO, CZ, ['12:32', '15:43'], 6)))

CUR = '165'; CH = 'Jeřišno, Chuchel, Strakov'
line(CUR, [CZ, 'Libice nad Doubravou, rozcestí 0.3', 'Čečkovice', CH, TR],
 sim('165', 120, row(CZ, TR, '13:40', 13, core_to=CH), row(TR, CZ, '12:33', 18)),
 sim('165 + 174', 240, row(CZ, TR, '12:40', 11, core_to=CH), row(TR, CZ, '13:33', [('174', 2, TR, CZ)], lines=['174']), row(CZ, TR, '14:40', 15, core_to=CH), row(TR, CZ, '15:33', [('174', 4, TR, CZ)], lines=['174'])))
CUR = '174'
line(CUR, [CZ, 'Nová Ves u Chotěboře', TR])

CUR = '166'; SE = 'Seč, náměstí'
line(CUR, [CZ, 'Víska', 'Klokočov', SE],
 sim('166', 120, row(CZ, SE, '12:43', 7, core_to='Klokočov'), row(SE, CZ, '13:32', 10)))

CUR = '757'; HN, KL = 'Hlinsko, nádraží', 'Krucemburk, Hluboká'
line(CUR, [HN, 'Ždírec nad Doubravou, Benátky', ZZ, KL],
 sim('757', 120, row(HN, KL, '12:32', 21, core_to='Ždírec nad Doubravou, Benátky'), row(KL, HN, '13:17', 2)))

# ------------------------------------------------------------------------------------------------ Ledeč, Světlá
CUR = '230'; LE, KO = 'Leština u Světlé, železniční zastávka', 'Kožlí, Sechov'
L231 = [('231', 3, LH, LH)]
line(CUR, [LH, 'Číhošť', LE],
 sim('230 + 231', 240, row(LH, LH, '14:20', L231, lines=['231'], core_to=KO), row(LH, LE, '14:45', 11), row(LE, LH, '15:42', 14),
     row(LH, LH, '16:20', L231, lines=['231'], core_to=KO), row(LH, LE, '16:45', 13), row(LE, LH, '17:42', 16)))
CUR = '231'
line(CUR, [LH, KO])

CUR = '232'; CI = 'Číhošť'
line(CUR, [SZ, 'Vlkanov [HB]', CI],
 sim('232', 120, row(SZ, CI, '12:50', 7), row(CI, SZ, '13:35', 8)))
CUR = '233'; PV = 'Pavlov [HB]'
line(CUR, [SZ, 'Vlkanov [HB]', PV, LH],
 sim('233', 120, row(SZ, LH, '13:50', 9, core_to=PV), row(LH, SZ, '12:32', 10)))
CUR = '247'; PH = 'Pohleď'
line(CUR, [SK, PH],
 sim('247', 480, row(SK, PH, ['13:42', '15:25'], 3), row(PH, SK, ['13:54', '15:40'], [('247', 4, PH, SZ), ('240', 58, SZ, SK)], core_to=SZ)))

CUR = '240'
line(CUR, [HB, 'Okrouhlice', SK, SZ, LS],
 sim('240', 120, row(HB, LS, '13:12', 14, core_to=SK), row(LS, SZ, '13:05', 55, core_to=SK), row(SZ, HB, '12:11', 17)),
 sim('240 Světlá', 120, row(HB, SZ, '12:12', 16, core_to=SK), row(SZ, HB, '13:11', 17)),
 sim('240 Ledeč', 120, row(SZ, LS, '12:04', 58), row(LS, SZ, '12:05', 57, core_to=SK)))

CUR = '241'; DM = 'Dolní Město, pošta'
line(CUR, [HB, 'Krásná Hora', 'Lipnice nad Sázavou, Lipnické náměstí', DM, LH],
 sim('241', 240, row(HB, LH, '12:15', 11, core_to=DM), row(LH, HB, '14:32', 18, core_to='Lipnice nad Sázavou, Lipnické náměstí')),
 sim('241 Volichov', 240, row(HB, LH, '14:15', 15, core_to=DM), row(LH, HB, '12:32', 14, core_to='Lipnice nad Sázavou, Lipnické náměstí')),
 sim('241 Dolní Město', 120, row(HB, DM, '13:15', 17), row(DM, HB, '12:06', 16)))

CUR = '242'
line(CUR, [HB, 'Lučice, I', 'Malčín', SK],
 sim('242', 60, row(HB, SK, '12:10', 14, core_to='Lučice, II'), row(SK, HB, '12:09', 13, core_to='Lučice, I')))

CUR = '243'; BE = 'Světlá nad Sázavou, Benetice'
line(CUR, [BE, SK, 'Sázavka, rozcestí', HA],
 sim('243', 120, row(BE, HA, '12:06', 9), row(HA, BE, '13:11', 10, core_to=SK)))

CUR = '244'; OL = 'Okrouhlice, Olešnice'
line(CUR, ['Lučice, I', OL, HB],
 sim('244', 480, row('Lučice, II', OL, ['12:42', '15:23'], 3), row(OL, HB, ['13:02', '15:42'], 4, lay=1), back(HB, 'Lučice, II', 23)))

CUR = '246'; LN = 'Lipnice nad Sázavou, Lipnické náměstí'
line(CUR, [SZ, DM, LN],
 sim('246', 80, row(SZ, SZ, '12:58', 9, core_to=LN)))

CUR = '248'; MR, NH = 'Bojiště, Mstislavice, rozcestí 1.1', 'Ledeč nad Sázavou, nemocnice Háj'
line(CUR, [SZ, DM, 'Trpišovice', LH],
 sim('248', 120, row(SZ, LH, '12:50', [('248', 5, SZ, MR), ('248', 7, MR, LH)]), row(LH, SZ, '13:44', 8, core_to=DM)))

CUR = '255'
line(CUR, [LH, 'Kamenná Lhota, Dolní Paseka', HU, JI],
 sim('255', 480, row(LH, HU, '12:45', 11), row(HU, LH, '17:30', 20)),
 sim('255 Háj', 480, row(HU, LH, '12:55', 10), row(LH, NH, '14:00', 52), row(NH, HU, '14:15', 15)),
 sim('255 Jihlava', 480, row(JI, LH, ['14:18', '15:18'], 16), row(LH, HU, ['16:25', '18:25'], 17), row(HU, JI, ['12:10', '14:10'], 13)))

CUR = '251'; MI = 'Herálec, Mikulášov'
line(CUR, [HU, 'Slavníč', MI],
 sim('251', 120, row(HU, MI, '12:24', 7), row(MI, HU, '13:09', 8)))

# ------------------------------------------------------------------------------------------------ Town lines
CUR = '605001'; PK = 'Havlíčkův Brod, Perknov'
line(CUR, [HB, 'Havlíčkův Brod, Nemocnice', PK],
 sim('MHD Havlíčkův Brod 1 + 12', 60, row(HB, PK, '12:52', 21), row(PK, HB, '12:30', [('605012', 16, PK, HB)], lines=['605012'])))
CUR = '605002'
line(CUR, [HB, 'Havlíčkův Brod, Žižkov II', 'Havlíčkův Brod, PENNY market', PK],
 sim('MHD Havlíčkův Brod 2', 60, row(HB, PK, '12:10', 23), row(PK, HB, '12:11', 26)))
CUR = '605003'; VR, PE = 'Havlíčkův Brod, Vršovice', 'Havlíčkův Brod, PENNY market'
line(CUR, [HB, PE, 'Havlíčkův Brod, Reynkova TS', VR],
 sim('MHD Havlíčkův Brod 3', 80, row(HB, VR, '12:17', 21, core_to=PE), row(VR, HB, '12:33', 28)))
CUR = '605004'; CC = 'Havlíčkův Brod, Čechova'
line(CUR, [HB, CC],
 sim('MHD Havlíčkův Brod 4', 120, row(HB, HB, '12:18', [('605004', 9, HB, CC), ('605004', 10, CC, HB)], core_to=CC)))
CUR = '605005'; FU, MV, BA = 'Havlíčkův Brod, Futaba', 'Havlíčkův Brod, Mírovka', 'Havlíčkův Brod, Barum'
line(CUR, [HB, BA, FU, MV],
 sim('MHD Havlíčkův Brod 5', 480, row(HB, MV, ['14:32', '18:03'], 21, core_to=FU), row(MV, HB, ['14:45', '18:46'], 24)),
 sim('MHD Havlíčkův Brod 5 Průmyslová', 480, row(HB, FU, ['13:57', '15:10', '17:07'], 23, core_to=BA), row(FU, HB, ['14:06', '15:20', '17:16'], 26)))
CUR = '605006'; TE = 'Havlíčkův Brod, Termesivy'
line(CUR, [HB, TE],
 sim('MHD Havlíčkův Brod 6', 90, row(HB, TE, '12:47', 13), row(TE, HB, '12:56', 14)))
CUR = '605012'
line(CUR, [HB, PE, 'Havlíčkův Brod, Psychiatrická nemocnice', PK],
 sim('MHD Havlíčkův Brod 12 + 1', 60, row(HB, PK, '12:32', 21, core_to=PE), row(PK, HB, '12:51', [('605001', 20, PK, HB)], lines=['605001'])))
CUR = '605022'
line(CUR, [HB, 'Havlíčkův Brod, Žižkov II'],
 sim('MHD Havlíčkův Brod 22', 480, row(HB, HB, ['15:44', '16:44', '17:44'], 7, core_to='Havlíčkův Brod, Žižkov II')))
CUR = '169'; AC, RU = 'Chotěboř, ACHP', 'Chotěboř, rehabilitační ústav'
line(CUR, [CZ, CN, RU, AC],
 sim('MHD Chotěboř 169', 60, row(CZ, CZ, '12:35', 31, core_to=RU)),
 sim('MHD Chotěboř 169 ACHP', 480, row(CZ, AC, '13:20', 29), row(AC, CZ, '14:07', 33)))

TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(os.path.join(ROOT, 'authoring', 'texts.py')): exec(open(os.path.join(ROOT, 'authoring', 'texts.py'), encoding='utf-8').read())     # notes, whys, checks
for L, x in LINES.items():
    if L not in TEXT: print('no text:', L); continue
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
assert set(LINES) == set(T) - set(CROSS), set(LINES) ^ (set(T) - set(CROSS))
c['cross_trips'] = CROSS; c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

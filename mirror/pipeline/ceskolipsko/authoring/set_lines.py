"""The line designs of the Českolipsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 28 Dec 2026 (timetable of Tue 12 Jan 2027) as plain lines there and back: two rows for one pair of ends, an interval where the real buses keep one or run four times or more each way
12:00-20:00, the real minutes every 480 where they don't; the reasoning is in method-check-2026-12-28.md.
row() types one row: its road is one real trip (path), or real trips joined end to end (path=[(line, trip, from, to), ...]). Trips of 261, 267 and 269 are named 'licence/number' (their two licences).
Stop names are exact, so a renamed stop stops the run. Edit and rerun scripts/run.py."""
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
    """one real trip: its number, or 'licence/number' where the two licences of a line are named"""
    lc, n = str(sp).split('/') if '/' in str(sp) else ('', sp)
    hit = [t for t in T[L] if t['lic'].startswith(lc) and t['sp'] == int(n)]
    assert len(hit) == 1, f'{L} trip {sp}: {len(hit)} trips'
    return hit[0]
def part(L, sp, a, b):
    """the stops of a real trip from a to b and the minutes to each (first call at a, or the second with '2:' before the name; last call at b, or the first with '1:')"""
    t = trip(L, sp); two = a.startswith('2:'); a = a[2 * two:]; one = b.startswith('1:'); b = b[2 * one:]; assert a in t['S'], (L, sp, a, t['S']); i = t['S'].index(a)
    if two: i = t['S'].index(a, i + 1)
    j = (t['S'].index(b, i + 1) if one else len(t['S']) - 1 - t['S'][::-1].index(b)) if b in t['S'][i + 1:] else -1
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

CL, NB, NBN = 'Česká Lípa, autobusové nádraží', 'Nový Bor, autobusové nádraží', 'Nový Bor, náměstí Míru'
NEM, OBL, HN = 'Česká Lípa, Purkyňova - nemocnice', 'Česká Lípa, Obecní les', 'Česká Lípa, Hlavní nádraží'
LI, JZ, JS, CV, CVS = 'Liberec, autobusové nádraží', 'Jablonné v Podještědí, Zdislavy z Lemberka', 'Jablonné v Podještědí, škola', 'Cvikov, autobusová stanice', 'Cvikov, sídliště'
SL, KS, KSS, CK = 'Sloup v Čechách', 'Kamenický Šenov, náměstí', 'Kamenický Šenov, sídliště', 'Česká Kamenice, Pražská'
ZA, ZAS, ZN, MI, BR, ST = 'Zákupy, náměstí', 'Zákupy, škola', 'Zákupy, Nové Zákupy sídliště', 'Mimoň, autobusové stanoviště', 'Brniště, náves', 'Stráž pod Ralskem, autobusová stanice'
DU, DO, DZ, JK, MZ = 'Dubá, autobusové nádraží', 'Doksy [CL], autobusové stanoviště', 'Doksy [CL], železniční stanice', 'Jestřebí [CL], křižovatka', 'Mimoň, Žitavská'

# ------------------------------------------------------------------------------------------------ Nový Bor - Cvikov - Jablonné - Liberec
CUR = '240'
line(CUR, [LI, JZ, CV, NB, CL, OBL],
 sim('240', 240, row(LI, OBL, '12:10', 14, core_to=NB), row(OBL, LI, '14:07', 11, core_to=NB)),
 sim('240 Jablonné', 480, row(NB, JZ, ['14:10', '15:20'], 13), row(JZ, NB, ['14:44', '15:54'], 44)))
CUR = '440'; PZ = 'Liberec, Průmyslová zóna Jih'
line(CUR, [PZ, LI, JZ, CV, NB],
 sim('440', 240, row(LI, NB, ['13:10', '14:10', '15:10'], 28), row(NB, LI, ['12:40', '13:40', '15:40'], 23)),
 sim('440 Průmyslová zóna Jih', 480, row(NB, PZ, '12:15', 17), row(PZ, NB, '14:15', 20)))
CUR = '441'; KR, DS = 'Krompach, kostel', 'Mařenice, Dolní Světlá'
line(CUR, [NB, CV, 'Mařenice, prodejna', DS, KR],
 sim('441', 60, row(NB, KR, '17:20', 17, core_to=CV), row(KR, NB, '14:05', 12, lay=1)))

# ------------------------------------------------------------------------------------------------ Česká Lípa - Nový Bor and Cvikov
CUR = '451'
line(CUR, [CL, NEM, NB],
 sim('451', 60, row(CL, NB, '13:30', 23), row(NB, CL, '13:03', 26)),
 sim('451 15:00', 480, row(CL, NB, ['15:00', '16:00'], 31), row(NB, CL, ['15:32', '16:32'], 36)))
CUR = '455'
line(CUR, [NB, SL, 'Česká Lípa, U Ploučnice', CL],
 sim('455', 60, row(NB, CL, '14:45', 24), row(CL, NB, '15:45', 23)))
CUR = '453'
line(CUR, [CVS, CV, 'Cvikov, Lindava, škola', SL, NEM, CL],
 sim('453', 60, row(CVS, CL, '16:02', 16, core_to=SL), row(CL, CVS, '15:13', 15, core_to=CV)))
CUR = '456'; CX, OK_ = 'Nový Bor, Crystalex', 'Okrouhlá, otočka'
line(CUR, [CL, 'Česká Lípa, Manušice', 'Skalice u České Lípy, křižovatka', OK_, NB, CX],
 sim('456', 120, row(CL, CX, '15:50', 22, core_to=NB), row(CX, CL, '14:25', 19)),
 sim('456 Okrouhlá', 120, row(CL, NB, '14:50', 20, via=[OK_]), row(NB, CL, '15:32', 29)))
CUR = '457'; SU = 'Slunečná, otočka'
line(CUR, [NB, 'Skalice u České Lípy, křižovatka', SU, CL],
 sim('457', 120, row(NB, SU, '15:35', 17), row(SU, NB, '16:02', 18, starts=True)),
 sim('457 Česká Lípa', 480, row(NB, CL, '11:30', 13), row(CL, NB, '12:45', 14)))
CUR = '459'
line(CUR, [NB, 'Česká Lípa, U Jezu', ZA, ZN, 'Velenice, prodejna', BR],
 sim('459', 240, row(NB, BR, '12:50', 3), row(BR, NB, '14:10', 6)))

# ------------------------------------------------------------------------------------------------ Nový Bor - Kamenický Šenov - Česká Kamenice - Děčín
CUR = '461'; ZU = 'Nový Bor, základní škola U Lesa'
line(CUR, [ZU, NBN, NB, KS, KSS, 'Prysk, Horní Prysk, otočka', CK],
 sim('461', 60, row(NBN, CK, '15:35', 25), row(CK, NBN, '15:24', 36, core_to=NB)),
 sim('461 Kamenický Šenov', 480, row(ZU, KSS, ['13:00', '14:00', '15:00'], 23, core_to=KSS), row(KSS, ZU, ['13:29', '14:29', '15:29'], 26, core_to=NB)))
CUR = '462'
line(CUR, [CL, 'Volfartice, obecní úřad', KS, KSS, CK],
 sim('462', 120, row(CL, CK, '14:35', 17, core_to=KS), row(CK, CL, '15:42', 24)),
 sim('462 Prysk', 120, row(CL, CK, '15:35', 27, core_to=KSS, via=[KSS]), row(CK, CL, '16:33', 32, lay=1, core_to='Volfartice, obecní úřad')))
CUR = '460'; DE = 'Děčín, autobusové nádraží'
line(CUR, [NB, KS, 'Česká Kamenice, železniční stanice', DE],
 sim('460', 480, row(NB, DE, ['14:15', '16:15'], 11, core_to='Česká Kamenice, železniční stanice'), row(DE, NB, ['14:45', '15:45'], 10)))

# ------------------------------------------------------------------------------------------------ around Nový Bor
CUR = '482'; KJ, KY, PO = 'Nový Bor, kpt. Jaroše', 'Kytlice, železniční stanice', 'Polevsko, otočka'
line(CUR, [KJ, NB, PO, KY],
 sim('482', 120, row(KJ, PO, '14:50', 15), row(PO, KJ, '15:12', 16, core_to=NB, starts=True), row(KJ, KY, '15:50', 17), row(KY, KJ, '16:20', 18, core_to=NB)))
CUR = '481'
line(CUR, [OK_, NB, 'Chotovice, obec', 'Sloup v Čechách, ÚSP'],
 sim('481', 60, row(OK_, OK_, '15:20', 16, core_to=NB)))
CUR = '474'
line(CUR, [NB, SL, 'Svojkov', ZA, MI],
 sim('474', 120, row(NB, MI, '14:25', 15, core_to=ZA), row(MI, NB, '15:02', 2)))

# ------------------------------------------------------------------------------------------------ Česká Lípa - Zákupy - Mimoň - Stráž, Brniště
CUR = '260'; AD = 'Stráž pod Ralskem, Adient'
line(CUR, [CL, 'Česká Lípa, Dobranov', ZA, MI, ST, AD],
 sim('260', 60, row(CL, AD, '15:30', 27, core_to=ST), row(AD, CL, '15:30', 34)),
 sim('260 Stráž', 60, row(CL, ST, '15:05', 29), row(ST, CL, '15:05', 40)))
CUR = '262'
line(CUR, [CL, ZA, 'Velenice, prodejna', BR],
 sim('262', 120, row(CL, BR, '14:10', 11), row(BR, CL, '14:50', 14)),
 sim('262 15:10', 480, row(CL, BR, '15:10', 13), row(BR, CL, '15:50', 16)))
CUR = '439'
line(CUR, [MI, BR, 'Zákupy, Kamenice', ZN, ZA],
 sim('439', 480, row(MI, ZAS, '13:00', [('439', 3, MI, ZN), ('439', 31, ZN, ZAS)], core_to=ZN), row(ZAS, MI, '13:55', [('439', 14, ZAS, BR), ('439', 13, BR, ZN), ('439', 4, ZN, MI)], core_to=BR),
     row(MI, ZA, '17:00', 5), row(ZA, MI, '18:15', 6)))
CUR = '269'
line(CUR, [ZAS, 'Zákupy, Brenná, rozcestí'],
 sim('269', 480, row(ZAS, ZAS, '13:35', '501/4')))
CUR = '261'
line(CUR, [MI, BR, 'Brniště, Luhov, bytovky', 'Velký Valtinov, kostel', JZ, JS, ST],
 sim('261', 480, row(MI, JS, ['11:15', '14:05', '14:45', '15:45'], '501/13', core_to=JZ), row(JS, MI, ['12:45', '14:47', '15:45', '16:45'], '501/12')),
 sim('261 Stráž', 480, row(BR, ST, ['13:05', '14:05', '15:50'], '500/15'), row(ST, BR, ['12:50', '13:50', '15:35'], '500/42')))
CUR = '267'; BN, KU, VR = 'Bělá pod Bezdězem, Náměstí', 'Ralsko, Kuřivody', 'Mimoň, Vranov'
line(CUR, [MI, 'Ralsko, Ploužnice', KU, BN, VR],
 sim('267', 120, row(MI, BN, '15:10', '501/1031', core_to=KU), row(BN, MI, '16:00', '501/1034')),
 sim('267 Vranov', 480, row(MI, VR, '14:52', '501/1029'), row(VR, MI, '15:02', '501/1030', lay=1), row(MI, KU, '16:10', '501/1033'), row(KU, MI, '16:59', '501/1036')))

# ------------------------------------------------------------------------------------------------ Česká Lípa - Jestřebí - Doksy - Bělá, Dubá
CUR = '250'; BP, BE = 'Bělá pod Bezdězem, papírny', 'Bezděz, obec'
line(CUR, [NEM, CL, 'Provodín, škola', DO, BE, BN, BP],
 sim('250', 120, row(NEM, BP, '14:05', 1013, core_to=BN), row(BP, NEM, '14:20', 1020)),
 sim('250 Bezděz', 480, row(DO, CL, '14:05', 1018, starts=True), row(CL, BE, '15:15', 1017), row(BE, CL, '15:52', 1022, starts=True), back(CL, DO, 25)))
CUR = '251'
line(CUR, [CL, 'Provodín, škola', 'Jestřebí [CL], Újezd', DU],
 sim('251', 240, row(CL, DU, '13:15', 15), row(DU, CL, '14:00', 12, via=['Provodín, škola']), row(CL, DU, '15:15', 17), row(DU, CL, '16:00', 10, via=['Zahrádky [CL], Borek, rozcestí'])))
CUR = '253'; ZD = 'Ždírec [CL], náves'
line(CUR, [DZ, DO, 'Luka', ZD],
 sim('253', 480, row(DZ, ZD, ['13:57', '15:57', '17:20'], 13), row(ZD, DZ, ['14:33', '16:33', '17:52'], 12)))
CUR = '281'; DR = 'Chlum, Drchlava'
line(CUR, [DU, DR, 'Holany', 'Zahrádky, škola', OBL, CL],
 sim('281', 120, row(CL, DU, '15:35', 16), row(DU, CL, '14:20', 17)),
 sim('281 Obecní les', 120, row(CL, DU, '14:15', 14), row(DU, CL, '15:05', 15)))
CUR = '282'
line(CUR, [DU, 'Doksy [CL], Zbyny, náves', DO, DZ, 'Ralsko, Hradčany', MI, MZ],
 sim('282', 480, row(DU, MZ, ['12:45', '15:20'], 15, core_to=DO), row(MZ, DO, ['13:36', '16:12'], [('282', 16, MZ, DO, 33)]), row(DO, DU, ['14:10', '16:55'], 16, lay=1, tp=True)))
CUR = '283'
line(CUR, [DU, ZD],
 sim('283', 480, row(DU, ZD, '15:42', 2), row(ZD, DU, '17:51', 1)))
CUR = '284'; DM = 'Tuhaň, Domašice'
line(CUR, [DU, 'Tuhaň [CL]', DM],
 sim('284', 60, row(DU, DM, '15:15', 13, core_to='Tuhaň [CL]'), row(DM, DU, '15:32', 14)))
CUR = '285'
line(CUR, [DU, 'Dubá, Korce', 'Tachov [CL]', DO, DZ],
 sim('285', 480, row(DU, DZ, ['13:25', '15:25', '16:55'], 5), row(DZ, DU, ['14:05', '16:05', '18:05'], 6)),
 sim('285 Tachov', 480, row(DZ, 'Tachov [CL]', '15:10', 8, starts=True), back('Tachov [CL]', DZ, 9)))

# ------------------------------------------------------------------------------------------------ Česká Lípa - Žandov, Stvolínky - Kravaře
CUR = '290'; KV, ZV = 'Kravaře', 'Žandov, náměstí'
line(CUR, [CL, 'Stružnice, obecní úřad', 'Horní Police, pošta', ZV, KV],
 sim('290', 60, row(CL, KV, '15:05', 21, core_to=ZV), row(KV, CL, '15:05', 26, lay=1)))
CUR = '292'; SA = 'Blíževedly, Skalka'
line(CUR, [SA, KV, 'Stvolínky', HN, CL],
 sim('292', 60, row(SA, CL, '14:35', 22, core_to=KV), row(CL, SA, '15:35', 23, core_to=KV)))

# ------------------------------------------------------------------------------------------------ to Mladá Boleslav
CUR = '450'; CTP, MB = 'Mladá Boleslav, Bezděčín, CTP', 'Mladá Boleslav, autobusové stanoviště'
line(CUR, [NB, 'Česká Lípa, Hrnčířská', CL, DO, MB, CTP],
 sim('450', 480, row(NB, CTP, '12:10', 1003), row(CTP, NB, '14:10', 1004)),
 sim('450 Česká Lípa', 480, row(CL, MB, '12:20', 1011, starts=True), row(MB, CL, '13:55', 1012, starts=True)))
CUR = '259'; RZ, SKO = 'Česká Lípa, K Rozvodně', 'Mladá Boleslav, Zalužany, ŠKODA'
line(CUR, [RZ, 'Česká Lípa, Stadion', JK, SKO],
 sim('259', 480, row(RZ, SKO, '12:10', 3), row(SKO, RZ, '14:20', 4)))

# ------------------------------------------------------------------------------------------------ town lines of Česká Lípa
LA, DB, SOK, SC = 'Česká Lípa, Sídliště Lada', 'Česká Lípa, Dubice', 'Česká Lípa, Sokolská', 'Česká Lípa, Svatopluka Čecha'; M = 'MHD Česká Lípa '
CUR = '505202'
line(CUR, [LA, SOK, HN], sim(M + '202', 60, row(LA, HN, ['15:12', '15:36'], 41), row(HN, LA, ['15:21', '15:57'], 46)))
CUR = '505203'
line(CUR, [LA, 'Česká Lípa, Stadion', HN, DB], sim(M + '203', 60, row(LA, DB, ['15:00', '15:24', '15:48'], 53, core_to=HN), row(DB, LA, ['15:00', '15:24', '15:36'], 68)))
CUR = '505205'; VY, DL = 'Česká Lípa, Na Výsluní', 'Česká Lípa, Dolní Libchava'
line(CUR, [VY, SOK, 'Česká Lípa, Slovanka', DL], sim(M + '205', 30, row(VY, DL, '15:25', 48), row(DL, VY, '15:22', 47)))
CUR = '505206'
line(CUR, [HN, SOK, 'Česká Lípa, Manušice', LA], sim(M + '206', 120, row(HN, LA, '14:30', 12), row(LA, HN, '15:15', 13)))
CUR = '505207'; OKR = 'Česká Lípa, Okřešice'
line(CUR, [OKR, 'Sosnová', HN])                          # on the card of 225: the buses run on at Hlavní nádraží
CUR = '505209'; HE = 'Česká Lípa, Heřmaničky'
line(CUR, [HE, 'Česká Lípa, Žizníkov', SOK, HN], sim(M + '209', 60, row(HN, HE, '15:03', 16, core_to='Česká Lípa, Žizníkov'), row(HE, HN, '15:34', 15)))
CUR = '505218'; VI = 'Česká Lípa, Vítkov'
line(CUR, [VI, 'Česká Lípa, Žizníkov', SOK, HN, OBL],
 sim(M + '218', 60, row(HN, VI, '15:29', 14), row(VI, HN, '15:01', 13, lay=1)),
 sim(M + '218 Obecní les', 480, row(HN, OBL, ['13:29', '17:37'], 17), row(OBL, HN, ['14:12', '18:12'], 16)))
CUR = '505212'
line(CUR, [LA, 'Česká Lípa, Žižkova', HN], sim(M + '212 + 206', 480, row(LA, HN, '14:05', 5), row(HN, LA, '15:20', [('505206', 20, HN, LA)], lines=['505206'])))          # the way back is the real 15:20 of 206
CUR = '505213'; CE = 'Česká Lípa, Česká'
line(CUR, [LA, NEM, CE], sim(M + '213', 480, row(LA, CE, ['12:30', '13:20', '13:56'], 9), row(CE, LA, ['12:48', '13:38', '14:15'], 8)))
CUR = '505224'; SP = 'Česká Lípa, Sídliště Špičák'
line(CUR, [HN, SOK, SP], sim(M + '224', 30, row(HN, SP, '15:00', 45), row(SP, HN, '15:00', 44)))
CUR = '505225'; Q = ['505225', '505207']
line(CUR, [VY, SOK, HN, OKR],
 sim(M + '225 + 207', 60, row(VY, OKR, '15:45', [('505225', 42, VY, HN), ('505207', 24, HN, OKR)], lines=Q, core_to=HN), row(OKR, VY, '15:30', [('505207', 27, OKR, HN), ('505225', 51, HN, VY)], lines=Q, core_to=HN),
     row(VY, HN, '15:15', 48), row(HN, VY, '15:15', 49)))
CUR = '505232'
line(CUR, [LA, OBL, SC], sim(M + '232', 480, row(LA, SC, '13:20', 5), row(SC, LA, '14:10', 4)))
CUR = '505234'
line(CUR, [SP, OBL, SC], sim(M + '234', 480, row(SP, SC, ['13:20', '14:33'], 5), row(SC, SP, ['14:11', '15:11'], 4)))
CUR = '505235'
line(CUR, [VY, OBL, SC], sim(M + '235', 480, row(VY, SC, '13:20', 5), row(SC, VY, '14:12', 4)))

TX = os.path.join(ROOT, 'authoring', 'texts.py')         # notes, whys, checks: TEXT, CHECKS, EXC, UNMOD, STATE
TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())
for L, x in LINES.items():
    n, w = TEXT.get(L, ('', [''] * len(x['sim']))); x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['number_changes'] = {M + '225 + 207': {'0': ['505225', [[HN, '505207']]], '1': ['505207', [[HN, '505225']]]}}          # where the number changes on the way (kraj/regional.py)
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

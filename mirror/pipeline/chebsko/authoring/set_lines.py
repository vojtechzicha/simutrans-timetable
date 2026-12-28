"""The line designs of the Chebsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 28 Dec 2026 for the timetable of Tue 12 Jan 2027 as plain lines there and back: two rows for one pair of ends, an interval where 4 or more trips run each way 12:00-20:00, the real
minutes every 480 where 3 or fewer do, three or four rows only where one real bus makes that round; the reasoning is in method-check-2026-12-28.md, the run-ons in through-links.tsv, the texts in texts.py.
row() types one row: its road is one real trip (path = the trip's number), or real trips joined end to end (path = [(line, trip, from, to), ...]). A stop is named by its full name or by a part of it that only
one stop of that trip has, so a renamed stop stops the run. Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib, re
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}; CUR = None
bare = lambda s: re.sub(r' \[[A-Z]{2}\]', '', s)          # a stop is found without its okres code
def find(key, pool, what):
    """the full name of a stop from a part of it"""
    pool = sorted(set(pool)); hit = [key] if key in pool else [s for s in pool if bare(s) == bare(key)] or [s for s in pool if s.endswith(', ' + key)] or [s for s in pool if key in s]
    assert len(hit) == 1, (what, key, hit); return hit[0]
def part(L, sp, a, b):
    """the stops of a real trip from a to b and the minutes to each (first call at a, last call at b)"""
    hit = [t for t in T[L] if t['sp'] == sp]; assert len(hit) == 1, (L, sp, len(hit)); t = hit[0]; S = t['S']; a = find(a, S, (L, sp)); b = find(b, S, (L, sp))
    i = S.index(a); j = len(S) - 1 - S[::-1].index(b); assert j > i, (L, sp, a, b, S)
    return S[i:j + 1], [m - t['times'][i] for m in t['times'][i:j + 1]]
def road(path, fr, to):
    """the road of a row: a trip number of the line, or [(line, trip, from, to), ...] joined at the common stop; a fifth value = the minutes to the last stop of the part where the real trip stands there"""
    if not isinstance(path, list): path = [(CUR, path, fr, to)]
    st, tm = [], [0]
    for p in path:
        if isinstance(p, dict): s, m = p['stops'], p['minutes']          # a piece no real trip runs in this direction: its stops and minutes by hand (111 by Šitboř)
        else: s, m = part(*p[:4]); m = m[:-1] + [p[4]] if len(p) > 4 else m
        assert not st or s[0] == st[-1], (st[-1], s[0])
        tm = tm + [tm[-1] + x for x in m[1:]]; st = st + s[1:] if st else s
    return st, tm
def full(keys, L):
    al = {s for t in T[L] for s in t['S']}; return [find(k, al, L) for k in keys]
def row(fr, to, at, path, lay=2, lines=None, **k):
    """one timed row: at = its minutes ('H:MM') at fr"""
    st, tm = road(path, fr, to); at = at if isinstance(at, list) else [at]; assert len(at) <= 8
    assert fr in st[0] and to in st[-1], (fr, to, st[0], st[-1]); L = (lines or [CUR])[0]
    for q in ('via', 'notvia', 'stops_via'):
        if q in k: k[q] = full(k[q], L)
    if 'core_to' in k: k['core_to'] = full([k['core_to']], L)[0]
    d = dict(fr=st[0], to=st[-1], stops=st, rt=tm[-1], lay=lay, at=at)
    if lines: d['lines'] = lines
    d.update(k); return d
def back(fr, to, rt, note='empty, no stops on the way'):
    """an untimed row: the bus goes to where its next trip starts"""
    al = {s for tr in T.values() for t in tr for s in t['S']}; fr, to = find(fr, al, 'back'), find(to, al, 'back')
    return dict(fr=fr, to=to, stops=[fr, to], rt=rt, note=note, untimed=True, empty=True)
def sim(name, every, *legs):
    d = dict(name=name, every=every, legs=list(legs), why='')
    if every >= 240: d['window'] = ['12:00', '20:00']
    return d
def line(L, core, *sims, anchor=None):
    LINES[L] = dict(core=full(core, L), note='', sim=list(sims), **({'anchor': anchor} if anchor else {}))

CH, FL, ASS, ASZ, ML = 'Cheb, autobusové nádraží', 'Františkovy Lázně, městské sady', 'Aš, sídliště', 'Aš, železniční stanice', 'Mariánské Lázně, autobusová stanice'
KV, HR, DB, KY, SO = 'Karlovy Vary, terminál', 'Hranice, pod školou', 'Aš, Doubrava', 'Kynšperk nad Ohří, autobusová stanice', 'Sokolov, Terminál'

# ------------------------------------------------------------------------------------------------ Aš – Cheb – Karlovy Vary, Cheb – Libá, Vojtanov, Aš, Hranice
CUR = '100'
line(CUR, [ASS, CH, SO, KV], sim('100', 240, row(ASS, KV, '13:50', 7), row(KV, ASS, '12:00', 4)))
CUR = '101'; HZ = 'Hazlov, železniční stanice'
line(CUR, [CH, 'Libá, náměstí', HZ],
 sim('101', 480, row(CH, HZ, ['12:55', '16:50', '18:52'], 19, via=['Cetnov']), row(HZ, CH, ['16:08', '18:10', '19:35'], 20, via=['Cetnov'])),
 sim('101 Klest', 480, row(CH, HZ, ['13:10', '14:57'], 15, via=['Klest']), row(HZ, CH, ['14:10', '17:10'], 18, via=['Klest'])))
CUR = '102'; VJ, OS = 'Vojtanov, železniční stanice', 'Poustka, Ostroh'
line(CUR, [CH, FL, OS, VJ],
 sim('102', 480, row(CH, VJ, '12:43', 7), row(VJ, FL, '13:22', 12), row(FL, FL, '13:52', [('102', 9, FL, OS), ('102', 14, OS, FL)], core_to=OS), row(FL, CH, '16:00', [('102', 13, FL, OS), ('102', 16, OS, CH)], core_to=OS)))
CUR = '103'
line(CUR, [CH, FL, 'Hazlov', ASS, DB],
 sim('103', 90, row(CH, DB, '15:15', 25, via=['Aš, Nebesa'], core_to=ASS), row(DB, CH, '16:49', 28, via=['Aš, Nebesa'])),
 sim('103 Aš', 480, row(ASZ, DB, ['12:50', '14:20', '15:20'], 19), row(DB, ASZ, ['13:20', '14:45', '15:42'], 24)))
CUR = '104'; TJ, HP = 'Hranice, Trojmezí, restaurace', 'Hazlov, přejezd'
line(CUR, [CH, FL, 'Hazlov', ASS, HR, TJ],
 sim('104', 90, row(CH, HR, '14:30', [('104', 33, CH, HP), ('103', 101, HP, ASS), ('104', 33, ASS, HR)], core_to=ASS), row(HR, CH, '15:58', [('104', 24, HR, ASS), ('103', 102, ASS, HP), ('104', 24, HP, CH)])),
 sim('104 Trojmezí', 480, row(ASZ, TJ, ['13:10', '16:20', '18:20'], 29, core_to=HR), row(TJ, ASZ, ['14:05', '17:00', '19:00'], 30)))
CUR = '105'; HB = 'Aš, hřbitov točna'
line(CUR, [HB, ASS, 'Krásná'], sim('105', 90, row(HB, HB, '12:00', [('105', 9, HB, 'Aš, ZDM'), ('105', 13, 'Aš, ZDM', ASS), ('415001', 25, ASS, HB)], core_to='Krásná')))

# ------------------------------------------------------------------------------------------------ Cheb – Františkovy Lázně – Skalná, Plesná, Luby, Milhostov
CUR = '106'; DL, FZ = 'Františkovy Lázně, Dolní Lomany, sídliště', 'Františkovy Lázně, železniční stanice'
line(CUR, [CH, FL, DL, FZ],
 sim('106 Dolní Lomany', 60, row(CH, DL, '15:05', 41), row(DL, CH, '15:30', 42)),
 sim('106 železniční stanice', 60, row(CH, FZ, '15:35', 43), row(FZ, CH, '16:00', 44)))
CUR = '107'; PP, SK, KR, PL, LO, LU = 'Cheb, Průmyslový park II', 'Skalná', 'Křižovatka', 'Plesná', 'Plesná, Lomnička', 'Luby'
line(CUR, [PP, CH, FL, SK, KR, PL, LO, 'Nový Kostel', LU],
 sim('107', 60, row(CH, LO, '15:10', 65, core_to=PL), row(LO, CH, '14:12', 56, core_to=CH)),
 sim('107 Luby', 120, row(PP, LU, '14:25', [('107', 59, PP, KR), ('107', 47, KR, KR), ('107', 59, KR, LU)]), row(LU, PP, '16:20', 44)),
 sim('107 Hrzín', 480, row(SK, LU, ['14:52', '16:18'], [('107', 55, SK, KR), ('107', 57, KR, LU)], knot=KR, knot_rt=6, notvia=['Lomnička']), row(LU, SK, ['15:35', '19:50'], 68, notvia=['Lomnička'])))
CUR = '108'; MI, TB = 'Milhostov', 'Třebeň'
line(CUR, [CH, FL, TB, MI, 'Nový Kostel', LU],
 sim('108', 480, row(CH, LU, ['13:55', '15:15'], 17), row(LU, CH, ['13:50', '16:45'], 18)),
 sim('108 Milhostov', 480, row(CH, MI, '12:40', 13), row(MI, CH, '13:21', 24), row(CH, MI, '17:10', 23), row(MI, CH, '17:50', 24)),
 sim('108 Třebeň', 480, row(FL, FL, '13:46', [('108', 15, FL, TB), ('108', 7, TB, 'Lesinka, rozcestí'), ('108', 8, 'Lesinka, rozcestí', 'Elektra'), ('108', 16, 'Elektra', FL)], core_to=TB), row(FL, CH, '15:20', [('108', 19, FL, TB), ('108', 20, TB, CH)], core_to=TB), back(CH, FL, 15)))

# ------------------------------------------------------------------------------------------------ Cheb – Lipová, Kynšperk, Sokolov, Mariánské Lázně
CUR = '109'; PC = 'Lipová, Palič'
line(CUR, [CH, 'Lipová', PC],
 sim('109', 480, row(CH, PC, ['14:45', '16:25'], 9), row(PC, CH, ['15:22', '17:02'], 12, via=['Mýtina'])),
 sim('109 Dolní Lipina', 480, row(CH, PC, '19:05', 7), row(PC, CH, '12:25', 8, via=['Dolní Lipina'])))
CUR = '110'; TN, OD, DD = 'Tuřany, Návrší', 'Odrava', 'Cheb, Dolní Dvory'
line(CUR, [CH, OD, KY, TN, SO],
 sim('110', 480, row(CH, KY, ['14:00', '15:20', '16:25'], [('110', 21, CH, DD), ('110', 101, DD, KY)]), row(KY, CH, ['12:25', '14:45', '15:53'], 18)),
 sim('110 Tuřany', 480, row(CH, TN, ['13:45', '15:45'], 31), row(TN, CH, ['14:27', '16:19'], 30)),
 sim('110 Sokolov', 480, row(CH, OD, '13:50', 19, via=['Nebanice']), row(OD, CH, '14:23', 20), row(CH, SO, '17:10', [('110', 33, CH, KY), ('110', 35, KY, SO)], core_to=KY), row(SO, CH, '18:20', [('110', 32, SO, KY), ('110', 34, KY, CH)], core_to=KY)))
CUR = '111'; ZD, PI = 'Dolní Žandov, Ždírnice', 'Cheb, Průmyslový park I'
SITBOR = dict(stops=[ZD, 'Milíkov, Velká Šitboř', 'Milíkov, Malá Šitboř', 'Milíkov, Malá Šitboř, rozcestí', 'Dolní Žandov, Manský Dvůr'], minutes=[0, 2, 5, 6, 10])          # the road of trip 10 the other way round
line(CUR, [CH, 'Okrouhlá', 'Dolní Žandov', 'Stará Voda', ML], sim('111', 90, row(CH, ML, '13:35', [('111', 11, CH, ZD), SITBOR, ('111', 11, 'Dolní Žandov, Manský Dvůr', ML)]), row(ML, CH, '13:35', [('111', 10, ML, PI), ('111', 14, PI, CH)], core_to='Dolní Žandov')))
CUR = '112'; MK = 'Milíkov, Mokřina'
line(CUR, [ML, 'Stará Voda', 'Lázně Kynžvart, autobusová stanice', MK], sim('112', 480, row(ML, MK, ['12:10', '14:17', '16:55'], 9), row(MK, ML, ['13:20', '14:54', '17:37'], 8, core_to='Lázně Kynžvart, autobusová stanice')),
 sim('112 Dolní Žandov', 180, row('Lázně Kynžvart, autobusová stanice', 'Dolní Žandov', '15:40', 11), row('Dolní Žandov', 'Lázně Kynžvart, autobusová stanice', '16:20', 12)))
CUR = '113'; KZ, SV, LZ = 'Lázně Kynžvart, autobusová stanice', 'Stará Voda', 'Lázně Kynžvart, Lazy'
line(CUR, [ML, KZ, SV],
 sim('113', 120, row(ML, KZ, '15:17', 17), row(KZ, ML, '16:10', 28)),
 sim('113 Stará Voda', 120, row(ML, SV, '14:20', 21, core_to=KZ), row(SV, ML, '15:35', 36)),
 sim('113 Lazy', 480, row(KZ, LZ, '15:25', 25), row(LZ, KZ, '15:45', 38)))
CUR = '114'; TS, TV, TR, SU, TH = 'Tři Sekery, Krásné', 'Trstěnice, Horní Ves', 'Mariánské Lázně, tržnice', 'Mariánské Lázně, Úšovice, škola', 'Tři Sekery, Tachovská Huť'
line(CUR, [ML, 'Drmoul, náměstí', TS, TV],
 sim('114 Tři Sekery', 90, row(ML, TS, '15:45', 23), row(TS, ML, '16:31', 34)),
 sim('114 Trstěnice', 480, row(ML, TV, ['13:10', '14:05', '15:25', '17:10'], [('114', 23, ML, TR), ('114', 25, TR, TV)]), row(TV, ML, ['13:42', '14:37', '15:57', '17:42'], [('114', 26, TV, SU), ('116', 9, SU, ML)], core_to='Drmoul, náměstí')),
 sim('114 Tachovská Huť', 480, row(SU, TH, '14:40', 29), row(TH, SU, '15:20', [('114', 30, TH, ML), ('116', 2, ML, SU)], core_to=ML)))
CUR = '115'; MN = 'Mnichov, autobusová stanice'
line(CUR, [ML, 'Zádub, Závišín', MN], sim('115', 80, row(ML, MN, '14:20', 11, core_to='Zádub, Závišín'), row(MN, ML, '14:52', 28)))
CUR = '116'; US, PR = 'Mariánské Lázně, Úšovice, škola', 'Prameny'
line(CUR, [US, ML, 'Kladská', PR], sim('116', 480, row(US, PR, ['14:05', '17:13'], 9), row(PR, US, ['15:40', '17:47'], [('116', 12, PR, ML), ('116', 2, ML, US)], core_to=ML)))
CUR = '406'; TZ, TK = 'Teplá, železniční stanice', 'Teplá, škola'
line(CUR, [TZ, 'Teplá, Klášter', 'Teplá, Mrázov'],
 sim('406 + 407', 480, row(TZ, TZ, '13:45', 3, core_to='Teplá, Mrázov', via=['Staré Sedlo, rozcestí']), back(TZ, TK, 4), row(TK, TZ, '15:45', [('407', 2, TK, TZ)], lines=['407']), row(TZ, TZ, '16:35', 5, core_to='Teplá, Mrázov', notvia=['Staré Sedlo, rozcestí'])))
CUR = '407'
line(CUR, [TK, 'Teplá, Poutnov', TZ])                             # typed on the card of 406

# ------------------------------------------------------------------------------------------------ MHD Aš
CUR = '415001'; GA = 'Aš, garáže'
line(CUR, [GA, ASS, 'Aš, Mokřiny', ASZ, HB],
 sim('MHD Aš 1', 480, row(GA, HB, '14:08', 25), row(HB, GA, '14:21', 24), row(GA, ASZ, '15:23', [('415001', 7, GA, ASS), ('415001', 21, ASS, ASZ)], core_to='Aš, Mokřiny'), back(ASZ, GA, 5)))
CUR = '415003'
line(CUR, [GA, ASZ, HB, 'Aš, Vernéřov'], sim('MHD Aš 3', 480, row(GA, GA, ['14:30', '16:06'], 9, core_to='Aš, Vernéřov')))

# ------------------------------------------------------------------------------------------------ MHD Cheb
CUR = '416001'; NE, SS = 'Cheb, nemocnice', 'Cheb, Skalka sídliště'
line(CUR, [CH, NE, 'Riegerova'], sim('MHD Cheb 1', 60, row(CH, CH, '16:00', 21, core_to=NE)))
CUR = '416002'; PT, JT = 'Cheb, Podhrad, točna', 'Cheb, Jindřichov, točna'
line(CUR, [PT, CH, JT], sim('MHD Cheb 2', 60, row(PT, JT, '14:36', 19, core_to=CH), row(JT, PT, '15:10', 22)))
CUR = '416003'; DD, HA = 'Cheb, Dolní Dvory', 'Cheb, Háje, Požárníků'
line(CUR, [DD, CH, HA],
 sim('MHD Cheb 3', 60, row(DD, HA, '14:38', 31, core_to='Cheb, křižovatka'), row(HA, DD, '15:09', 30, core_to='Cheb, křižovatka')),
 sim('MHD Cheb 3 Průmyslový park', 480, row(CH, DD, ['13:15', '13:25'], 24), row(DD, CH, ['14:11', '14:19'], 35)))
CUR = '416004'
line(CUR, [CH, 'Skalka Přátelství'], sim('MHD Cheb 4', 60, row(CH, CH, '16:20', 27, core_to='Skalka Přátelství')))
CUR = '416005'; PO = 'Pomezí nad Ohří'
line(CUR, [CH, SS, PO], sim('MHD Cheb 5', 90, row(CH, PO, '14:35', 9), row(PO, CH, '15:05', 10)))
CUR = '416006'
line(CUR, [CH, 'Riegerova', NE], sim('MHD Cheb 6', 60, row(CH, CH, '15:35', 19, core_to=NE)))
CUR = '416007'; HN = 'Cheb, Hrozňatov'
line(CUR, [CH, 'Svatý Kříž', HN], sim('MHD Cheb 7', 480, row(CH, HN, ['13:45', '14:40', '16:35', '18:35'], 11), row(HN, CH, ['14:15', '15:10', '17:05', '19:05'], 14)))
CUR = '416008'
line(CUR, [CH, 'Boženy Němcové'], sim('MHD Cheb 8', 30, row(CH, CH, '15:05', 41, core_to='Boženy Němcové')))

# ------------------------------------------------------------------------------------------------ MHD Mariánské Lázně
CUR = '417003'; AP, CS, CE = 'Mariánské Lázně, Antoníčkův pramen', 'Mariánské Lázně, City service', 'Mariánské Lázně, Centrum'
line(CUR, [AP, CE, CS], sim('MHD Mariánské Lázně 3', 40, row(AP, AP, '15:04', 29, core_to=CS)))
CUR = '417006'
line(CUR, [CS, 'Velká Hleďsebe, Klimentov, sídliště', CE], sim('MHD Mariánské Lázně 6', 40, row(CS, CS, '14:20', [('417006', 89, CS, CE), ('417006', 13, CE, CS)], core_to=CE)))
CUR = '417007'
line(CUR, [AP, 'Nádraží', CE, CS], sim('MHD Mariánské Lázně 7', 20, row(AP, AP, '15:08', 167, core_to=CS)))
CUR = '417010'; HM = 'Mariánské Lázně, Hamrníky'
line(CUR, [HM, CE, 'Hřbitov'], sim('MHD Mariánské Lázně 10', 80, row(HM, HM, '14:15', 15, core_to='Hřbitov')))
CUR = '417013'; KN = 'Mariánské Lázně, Krakonoš'
line(CUR, [HM, CE, CS, KN], sim('MHD Mariánské Lázně 13', 80, row(HM, KN, '13:50', 55, core_to=CE), row(KN, HM, '14:17', 40, core_to=CS)))

TX = os.path.join(ROOT, 'authoring', 'texts.py'); TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())     # notes, whys, checks
for L, x in LINES.items():
    if L not in TEXT: print('no text yet:', L); continue
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

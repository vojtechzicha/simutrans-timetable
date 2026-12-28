"""The line designs of the Tachovsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 22 Dec 2026 for the timetable of Tue 12 Jan 2027 as plain lines there and back: two rows for one pair of ends, an interval where 4 or more trips run each way 12:00-20:00, the real
minutes every 480 where 3 or fewer do, three or four rows only where one real bus makes that round; the reasoning is in method-check-2026-12-22.md, the run-ons in through-links.tsv, the texts in texts.py.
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

TA, TR, BO, SA, SZ, PA, PZ = 'Tachov, autobusové nádraží', 'Tachov, u Rybeny', 'Bor, autobusová stanice', 'Stříbro, autobusová stanice', 'Stříbro, železniční stanice', 'Planá, autobusová stanice', 'Planá, železniční stanice'
KL, BZ, CE, KZ, PR = 'Konstantinovy Lázně, autobusová stanice', 'Bezdružice, autobusová stanice', 'Černošín', 'Kladruby, Zadní', 'Přimda'

# ------------------------------------------------------------------------------------------------ Tachov – Bor – Stříbro – Plzeň, Tachov – Planá – Mariánské Lázně
CUR = '722'; PL = 'Plzeň, Terminál Hlavní nádraží'
line(CUR, [TA, BO, SA, PL],
 sim('722', 60, row(TA, PL, '14:10', 29, core_to=BO), row(PL, TA, '14:24', 32, core_to=SA)),
 sim('722 Stříbro', 480, row(SZ, TA, ['13:45', '16:52'], 44), row(TA, SZ, ['12:28', '15:50'], 35)),
 sim('722 Nová Hospoda', 480, row(TA, BO, '13:20', 41, core_to='Bor, Nová Hospoda, B4'), row(BO, TA, '14:15', 42)))
CUR = '723'; ML = 'Mariánské Lázně, autobusová stanice'
line(CUR, [TR, PA, ML], sim('723', 60, row(TR, ML, '14:05', 23, core_to=PA), row(ML, TR, '14:10', 24, core_to=PA)))

# ------------------------------------------------------------------------------------------------ Stříbro – Bezdružice – Úterý, Pernarec, Svojšín, Planá
CUR = '731'; UT = 'Úterý, Na točně'
line(CUR, [SA, 'Horní Kozolupy', 'Cebiv', KL, BZ, UT],
 sim('731', 120, row(SA, UT, '14:15', 17, core_to='Horní Kozolupy, Strahov'), row(UT, SA, '13:15', 22, core_to=BZ)),
 sim('731 Cebiv', 120, row(SA, UT, '15:15', 21, core_to='Cebiv'), row(UT, SA, '14:15', [('731', 30, UT, BZ), ('731', 24, BZ, SA)], core_to=BZ)),
 sim('731 Poloučany', 480, row(SZ, BZ, ['14:35', '18:15'], [('731', 19, SZ, KL), ('731', 53, KL, BZ)]), row(BZ, SZ, ['16:55', '19:55'], [('731', 24, BZ, SA), ('731', 22, SA, SZ)])))
CUR = '732'; LH, MI = 'Stříbro, Lhota', 'Stříbro, Milíkov'
line(CUR, [SA, LH, MI], sim('732', 480, row(SA, LH, '13:00', 5), row(LH, SA, '13:11', 8, lay=1), row(SA, MI, '15:26', 2), row(MI, SA, '15:36', 3, lay=1)))
CUR = '733'; PE, BU, OB = 'Pernarec', 'Úněšov, Budeč', 'Ostrov u Bezdružic'
line(CUR, [SA, 'Kšice', 'Trpísty', PE, OB, BU],
 sim('733', 480, row(SA, PE, ['14:15', '15:20', '17:20'], 25, via=['Únehle']), row(PE, SA, ['14:50', '16:50', '19:20'], 32, via=['Únehle'])),
 sim('733 Kšice', 480, row(SA, PE, ['13:15', '14:16', '18:20'], 33, via=['Kšice'], core_to='Kšice'), row(PE, SA, ['13:46', '15:00', '18:51'], 12, via=['Kšice'])),
 sim('733 Budeč', 480, row(SA, BU, '12:55', 19), row(BU, SA, '14:09', 26, lay=1), row(SA, OB, '16:20', 33), row(OB, SA, '17:11', [('733', 26, OB, PE), ('733', 30, PE, SA)])))
CUR = '734'; SV = 'Svojšín'
line(CUR, [SA, SV], sim('734', 480, row(SA, SV, ['14:20', '15:30'], 5), row(SV, SA, ['14:50', '15:50'], 8)))
CUR = '735'
line(CUR, [SA, CE, PA, PZ], sim('735', 60, row(SA, PZ, '14:15', 21, core_to=CE), row(PZ, SA, '14:29', [('735', 14, PZ, PA), ('735', 18, PA, SA)], core_to=CE)))

# ------------------------------------------------------------------------------------------------ Stříbro – Kladruby and beyond
CUR = '736'; SK = 'Skapce'
line(CUR, [SA, KZ, BO], sim('736', 480, row(SA, BO, '14:11', 1), row(BO, SA, '15:03', 2), row(SA, KZ, '19:15', 7), row(KZ, SA, '13:20', 16)))
CUR = '737'; BY = 'Plzeň, Bory'
line(CUR, [SA, KZ, 'Heřmanova Huť', 'Nýřany, nádraží', BY], sim('737', 480, row(SA, BY, '12:15', 3), row(BY, SA, '14:20', 4)))
CUR = '738'; VM = 'Velký Malahov'
line(CUR, [SA, KZ, 'Zhoř [TC]', VM], sim('738', 480, row(SA, VM, ['12:42', '15:13', '17:35'], 5), row(VM, SA, ['13:20', '16:50', '18:12'], 10)))
CUR = '739'
line(CUR, [SA, KZ, 'Kostelec', SK],
 sim('739', 480, row(SA, SK, ['12:42', '15:15', '17:15', '18:42'], 7), row(SK, SA, ['14:10', '16:00', '17:59', '19:45'], 10)),
 sim('739 + 736', 480, row(SA, SK, '13:30', 19), row(SK, KZ, '14:12', [('739', 20, SK, KZ, 12)], lay=1), on('736', KZ, SA, [('736', 12, KZ, SA)]),
     row(SA, KZ, '15:40', [('736', 13, SA, KZ)], lines=['736']), row(KZ, SA, '16:00', [('736', 14, KZ, SA)], lines=['736'])))
CUR = '740'; PB = 'Prostiboř'
line(CUR, [KZ, PB], sim('740', 480, row(KZ, PB, ['12:52', '15:30', '17:28', '19:52'], 11), row(PB, KZ, ['13:06', '16:05', '17:45', '20:12'], 14, lay=1)))
CUR = '760'; SN, HH = 'Stod, u nemocnice', 'Heřmanova Huť'
line(CUR, [SA, KZ, HH, 'Stod, železniční stanice'],
 sim('760', 480, row(SA, SN, ['15:10', '19:00'], [('760', 3, SA, 'Stod, železniční stanice'), ('760', 1, 'Stod, železniční stanice', SN)], core_to='Stod, železniční stanice'), row(SN, SA, ['17:53', '19:55'], 2)),
 sim('760 Heřmanova Huť', 480, row(SA, HH, ['16:15', '18:35'], 5, via=[KZ]), row(HH, SA, ['16:40', '19:02'], 8, notvia=[KZ])))

# ------------------------------------------------------------------------------------------------ around Bezdružice and Černošín
CUR = '741'; ZH, LO, OK = 'Bezdružice, Zhořec', 'Kokašice, Lomy', 'Konstantinovy Lázně, Okrouhlé Hradiště'
line(CUR, [ZH, BZ, LO, OK], sim('741', 480, row(ZH, LO, '14:21', [('741', 7, ZH, BZ), ('741', 9, BZ, LO)], core_to=BZ), row(LO, ZH, '14:48', 12, lay=1), row(ZH, OK, '15:07', 11, lay=1),
     row(OK, ZH, '13:26', [('741', 8, OK, BZ), ('741', 10, BZ, ZH)], core_to=BZ)))
CUR = '761'; OL, B4 = 'Olbramov', 'Bor, Nová Hospoda, B4'
line(CUR, [BO, B4, 'Ošelín', SV, CE, OL], sim('761', 480, row(BO, OL, ['14:28', '16:24'], [('761', 10, BO, CE), ('761', 14, CE, OL)], core_to=CE), row(OL, CE, ['15:08', '17:05'], 11), row(CE, BO, ['13:36', '15:38'], 9)))
CUR = '746'
line(CUR, [PZ, PA, 'Lestkov', KL, BZ], sim('746', 90, row(PZ, BZ, '14:00', 7, core_to=KL), row(BZ, PZ, '14:45', [('746', 14, BZ, PA), ('746', 12, PA, PZ)], core_to=PA)))

# ------------------------------------------------------------------------------------------------ Bor
CUR = '742'; KU = 'Bor, Kurojedy'
line(CUR, [PA, 'Kočov', 'Bor, Damnov', BO, KU],
 sim('742', 480, row(PA, BO, ['13:58', '15:35', '16:53', '19:05'], 15, via=['Bor, Damnov']), row(BO, PA, ['14:34', '16:15', '18:15', '19:45'], 16, via=['Bor, Damnov'])),
 sim('742 Kurojedy', 480, row(BO, KU, '15:30', 18), row(KU, BO, '15:51', 17)))
CUR = '743'; DA, BV, LU, ST = 'Staré Sedlo, Darmyšl', 'Bor, Borovany', 'Bor, Lužná', 'Stráž [TC]'
line(CUR, [BO, ST, DA, BV, LU],
 sim('743', 480, row(BO, DA, ['12:40', '14:40'], 17), row(DA, BO, ['13:11', '15:11'], 16)),
 sim('743 Borovany', 480, row(BO, BV, ['12:40', '14:45'], 11), row(BV, BO, ['12:56', '15:01'], 12, lay=1)),
 sim('743 Lužná', 480, row(BO, LU, '13:50', 14), row(LU, BO, '13:56', 15, lay=1), row(BO, DA, '16:20', 21), row(DA, BO, '17:02', 16)))
CUR = '744'
line(CUR, [BO, ST, 'Stráž, Bernartice'], sim('744', 480, row(BO, BO, ['13:45', '16:20', '17:50'], 4, core_to=ST)))
CUR = '745'; RO = 'Rozvadov, horní zastávka'
line(CUR, [BO, PR, 'Hošťka', RO],
 sim('745', 90, row(BO, RO, '15:20', 11), row(RO, BO, '16:17', 6)),
 sim('745 Přimda', 480, row(BO, PR, ['13:35', '15:40', '17:35'], 13), row(PR, BO, ['14:15', '17:10', '18:05'], 18)))
CUR = '747'; H1, H2 = 'Horšovský Týn, Pivovarská ulice', 'Horšovský Týn'
line(CUR, [TA, 'Staré Sedliště', BO, 'Mířkov', H2],
 sim('747 + 763', 480, row(TA, BO, ['13:50', '15:00'], 11), row(BO, H1, ['12:25', '14:35'], [('763', 7, BO, H1)], lines=['763']), back(H1, H2, 2), row(H2, BO, ['13:15', '15:17'], [('763', 4, H2, BO)], lines=['763']), on('747', BO, TA, [('747', 8, BO, TA)])))
CUR = '763'
line(CUR, [BO, 'Mířkov', H2])                             # typed on the card of 747
CUR = '748'
line(CUR, [PR, 'Bělá nad Radbuzou, město', ST, BO, TA], sim('748', 480, row(PR, TA, '12:10', 3), row(TA, PR, '14:10', 2)))

# ------------------------------------------------------------------------------------------------ around Tachov
CUR = '749'; DU, ZC = 'Dlouhý Újezd', 'Zadní Chodov'
line(CUR, [TA, TR, DU],
 sim('749', 120, row(TA, DU, '13:10', 5), row(DU, TA, '13:21', 8, lay=1, core_to=TR)))
CUR = '755'
line(CUR, [TA, TR, 'Chodský Újezd', ZC],
 sim('749 + 755', 480, row(TA, DU, '13:54', [('749', 13, TA, DU)], lines=['749']), row(DU, TR, '14:03', [('749', 14, DU, TR)], lines=['749'], lay=1), on('755', TR, ZC, 5), row(ZC, TR, '14:45', 8), back(TR, TA, 3)))
CUR = '750'; LE, SH = 'Lesná', 'Lesná, Stará Knížecí Huť'
line(CUR, [TA, 'Studánka, náves', LE, SH],
 sim('750', 60, row(TA, LE, '14:10', 15, core_to='Studánka, náves'), row(LE, TA, '14:37', 18)),
 sim('750 Stará Knížecí Huť', 480, row(TA, SH, '15:10', 17), row(SH, TA, '15:40', [('750', 26, SH, LE), ('750', 12, LE, TA)], lay=1)))
CUR = '751'
line(CUR, [TA, 'Hošťka', RO], sim('751', 120, row(TA, RO, '15:15', 7), row(RO, TA, '14:10', 8)))
CUR = '752'; ZM = 'Milíře, Zadní Milíře'
line(CUR, [TA, 'Halže, Svobodka', 'Milíře', ZM], sim('752', 480, row(TA, ZM, ['12:07', '14:07', '15:10', '17:40'], 17), row(ZM, TA, ['12:38', '14:38', '15:41', '18:10'], 12, lay=1)))
CUR = '753'; PV, TE, TI = 'Třemešné, Pavlíkov', 'Třemešné', 'Tisová, u kostela'
line(CUR, [TA, 'Staré Sedliště', PR, TE, PV],
 sim('753', 480, row(TA, PV, '12:50', 9), row(PV, TA, '13:55', [('753', 14, PV, PR), ('753', 8, PR, TA)], lay=1), row(TA, PV, '14:55', 15), row(PV, TA, '16:11', 20, lay=1)),
 sim('753 Třemešné', 480, row(TA, TE, '15:50', 19), row(TE, TA, '16:46', [('753', 24, TE, PR), ('753', 20, PR, TA)], lay=1), row(TA, PR, '17:40', 21), row(PR, TA, '18:17', 22)),
 sim('753 Tisová', 480, row(TA, TI, '14:40', 11), row(TI, TA, '15:10', 16), row(TA, PR, '16:50', 23), row(PR, TA, '17:28', 12)))
CUR = '754'; UC, BR, HA = 'Tachov, Urbanity Campus', 'Halže, Branka', 'Halže'
line(CUR, [UC, TR, TA, HA, BR], sim('754', 120, row(UC, BR, '14:06', 11, core_to=HA), row(BR, TR, '14:42', [('754', 14, BR, TA), ('754', 16, TA, TR)], core_to=TA), row(TR, HA, '15:08', 9), row(HA, UC, '15:30', 12, core_to=TA)))
CUR = '757'
line(CUR, [TR, TA, 'Chodský Újezd', PA], sim('757', 240, row(TR, PA, '15:26', [('757', 6, TR, TA), ('757', 4, TA, PA)]), row(PA, TR, '16:05', 3)))
CUR = '764'
line(CUR, [TA, 'Halže, Svobodka', BR], sim('764', 480, row(TA, BR, ['16:00', '19:00'], 11), row(BR, TA, ['12:00', '16:45'], 12)))

# ------------------------------------------------------------------------------------------------ around Planá
CUR = '756'; BM, ZD = 'Broumov', 'Chodský Újezd, Prostřední Žďár'
line(CUR, [PZ, PA, 'Chodský Újezd', 'Zadní Chodov, Kyjov', ZC, BM, ZD],
 sim('756', 120, row(PZ, BM, '13:10', 11, via=['Chodský Újezd'], core_to=ZC), row(BM, PZ, '13:45', 14, via=['Chodský Újezd']), row(PZ, BM, '14:10', [('756', 13, PZ, PA), ('756', 5, PA, BM)], via=['Zadní Chodov, Kyjov']),
     row(BM, PZ, '14:38', [('756', 18, BM, PA), ('742', 13, PA, PZ)], via=['Zadní Chodov, Kyjov'], core_to=PA)),
 sim('756 Žďár', 480, row(PA, ZD, ['12:20', '14:20'], 9), row(ZD, PA, ['13:00', '14:45'], 4)))
CUR = '758'; BN = 'Chodová Planá, Boněnov'
line(CUR, [PA, 'Chodová Planá, Michalovy Hory', BN], sim('758', 480, row(PA, BN, ['14:37', '15:37', '16:37'], 7), row(BN, PA, ['15:05', '16:05', '17:04'], 8)))
CUR = '759'; KR = 'Planá, Křínov'
line(CUR, [PA, 'Planá, Otín', KR], sim('759', 480, row(PA, KR, '14:30', 7), row(KR, PA, '14:40', 8)))

# ------------------------------------------------------------------------------------------------ town lines
CUR = '495712'; WE, OT, PK, BJ, NS = 'Tachov, sídliště západ', 'Tachov, Oldřichov, točna', 'Tachov, poliklinika', 'Tachov, Bělojarská', 'Tachov, Novasport'
line(CUR, [WE, TA, PK, 'Tachov, hřbitov', OT],
 sim('MHD Tachov', 60, row(WE, OT, '14:00', 49, core_to=PK), row(OT, WE, '14:32', [(CUR, 30, OT, PK), (CUR, 38, PK, WE)], core_to=PK)),
 sim('MHD Tachov Rotarex', 480, row(WE, OT, ['13:05', '14:47'], [(CUR, 37, WE, TA), (CUR, 19, TA, OT)]), row(OT, WE, ['14:07', '15:39'], [(CUR, 26, OT, BJ), (CUR, 34, BJ, TA), (CUR, 26, TA, NS), (CUR, 22, NS, WE)], core_to=TA)))
CUR = '496711'
line(CUR, [SZ, 'Stříbro, Gymnázium', 'Stříbro, Průmyslová'], sim('MHD Stříbro', 60, row(SZ, SZ, '14:40', 17, core_to='Stříbro, Průmyslová')))

TX = os.path.join(ROOT, 'authoring', 'texts.py'); TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())     # notes, whys, checks
for L, x in LINES.items():
    if L not in TEXT: print('no text yet:', L); continue
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

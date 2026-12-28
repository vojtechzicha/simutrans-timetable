"""The line designs of the Sokolovsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 28 Dec 2026 for the timetable of Tue 12 Jan 2027 as plain lines there and back: two rows for one pair of ends, an interval where 4 or more trips run each way 12:00-20:00, the real
minutes every 480 where 3 or fewer do. The reasoning is in method-check-2026-12-28.md, every run-on in through-links.tsv, the texts in authoring/texts.py.
row() types one row: its road is one real trip (a trip number), or real trips joined end to end [(trip, from, to), ...]; a trip of another line is (line, trip, from, to). Stops are found by a part of their
name among the line's own stops (an okres code in the name does not matter), so a renamed stop stops the run. Edit and rerun scripts/run.py."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}; CUR = None
bare = lambda s: re.sub(r' \[[A-Z]{2}\]', '', s)
def S(key, L=None):
    """the full name of a stop from a part of it, among the stops of the line"""
    pool = sorted({s for t in T[L or CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if bare(s) == bare(key)] or [s for s in pool if bare(key) in bare(s)]
    assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def trip(sp, L=None):
    """one real trip: its number, or 'licence/number' where the line has two licences"""
    lic, _, n = str(sp).rpartition('/'); hit = [t for t in T[L or CUR] if t['sp'] == int(n) and (not lic or t['lic'] == lic)]
    assert len(hit) == 1, f'{L or CUR} trip {sp}: {len(hit)} trips'
    return hit[0]
def part(sp, a, b, L=None):
    """the stops of a real trip from a (first call) to b (last call) and the minutes to each"""
    t = trip(sp, L); a, b = S(a, L), S(b, L); i = t['S'].index(a); j = len(t['S']) - 1 - t['S'][::-1].index(b) if b in t['S'] else -1
    assert j > i, (L or CUR, sp, a, b, t['S'])
    return t['S'][i:j + 1], [m - t['times'][i] for m in t['times'][i:j + 1]]
def road(path, fr, to, L=None):
    if not isinstance(path, list): path = [(path, fr, to)]
    st, tm, src = [], [0], []
    for p in path:
        l, q = (p[0], p[1:]) if len(p) == 4 else (L, p)
        s, m = part(*q, L=l); assert not st or s[0] == st[-1], (st[-1], s[0])
        tm = tm + [tm[-1] + x for x in m[1:]]; st = st + s[1:] if st else s; src.append(f'{l or CUR}/{q[0]}')
    return st, tm, src
def row(fr, to, at, path, lay=2, lines=None, L=None, **k):
    """one timed row: leaves fr at the clock time(s) at, on the road and with the running time of path. lay = the shortest turn before it"""
    st, tm, src = road(path, fr, to, L); at = at if isinstance(at, list) else [at]; assert len(at) <= 8
    d = dict(fr=st[0], to=st[-1], stops=st, rt=tm[-1], lay=lay, src=' + '.join(src), at=at)
    if lines or L: d['lines'] = lines or [L]
    if 'core_to' in k: k['core_to'] = S(k['core_to'], L)
    for x in ('via', 'notvia'):
        if x in k: k[x] = [S(z, L) for z in k[x]]
    d.update(k); return d
def on(L, fr, to, path):
    """the bus runs straight on as line L with its passengers ("pokračuje na lince" in the timetable): the stop where the number changes gets no time"""
    st, tm, src = road(path, fr, to, L)
    return dict(fr=st[0], to=st[-1], stops=st, rt=tm[-1], lines=[L], untimed=True, board=True, note=f'numbered {L} from here, the passengers stay on', src=src[0])
def back(fr, to, rt, note='empty, no stops on the way'):
    """an untimed row: the bus goes to where its next trip starts"""
    a, b = S(fr), S(to); return dict(fr=a, to=b, stops=[a, b], rt=rt, note=note, untimed=True, empty=True)
DAY = ['12:00', '20:00']                                 # the window of a row with the real minutes: the whole afternoon
def sim(name, every, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=''); w = window or (DAY if every == 480 else None)
    if w: d['window'] = w
    return d
def line(L, core, *sims, anchor=None):
    assert L not in LINES, L
    LINES[L] = dict(core=[S(x) for x in core], note='', sim=list(sims), **({'anchor': anchor} if anchor else {}))

ST, KA, KM, RA = 'Sokolov, Terminál', 'Kraslice, autobusová stanice', 'Kraslice, město', 'Rotava, autobusová stanice'
KY, HA, LI, ETI = 'Kynšperk nad Ohří, autobusová stanice', 'Habartov, autobusová stanice', 'Habartov, Lítov', 'Tisová, ETI'
CH, CS, KB, JI, OU, NR = 'Chodov, aut', 'Chodov, sídliště', 'Vřesová, kombinát', 'Vintířov, velkolom Jiří', 'Vřesová, obecní úřad', 'Nová Role, sídliště'
HS, LK, KV, TE = 'Horní Slavkov, sídliště', 'Loket', 'Karlovy Vary, terminál', 'Těšovice'

# ------------------------------------------------------------------------------------------------ Kraslice
CUR = '201'
line(CUR, [KA, RA], sim('201', 120, row(KA, RA, '12:13', 7), row(RA, KA, '13:22', 14)))
CUR = '203'; PR = 'Přebuz'
line(CUR, [KA, RA, 'Šindelová, obchod', PR], sim('203', 120, row(KA, PR, '15:30', 9), row(PR, KA, '16:17', 14)))
CUR = '204'; HV = 'Kraslice, základní škola Havlíčkova'          # HV: only the round that starts towards Bublava calls there
line(CUR, [KA, 'Stříbrná, hostinec U kina', 'Bublava, centrum'],
 sim('204', 480, row(KA, KA, ['13:13', '15:39'], 8, lay=1, via=[HV]), row(KA, KA, ['14:10', '17:35'], 17, notvia=[HV]), row(KA, KA, ['15:05', '19:19'], 19, notvia=[HV])))
CUR = '205'
line(CUR, [KM, KA, 'Kraslice, Liboc', 'Kraslice, Kostelní'], sim('205', 480, row(KM, KA, '14:00', 5), row(KA, KA, '15:50', 4), back(KA, KM, 5)))
CUR = '206'
line(CUR, [KA, RA, 'Jindřichovice', 'Dolní Nivy', ST],
 sim('206', 180, row(KA, ST, '14:23', 9), row(ST, KA, '15:30', 8)),                   # both ways by Šindelová
 sim('206 Háj', 180, row(KA, ST, '12:53', 107), row(ST, KA, '14:00', 6)))             # out by parlament, back by Horní Nivy, Háj and Šindelová
CUR = '302'; NM = 'Nejdek, METALIS'
line(CUR, [NM, 'Nejdek, autobusová stanice', 'Šindelová, obchod', KA], sim('302', 480, row(NM, KA, ['12:10', '14:15', '15:02'], 7), row(KA, NM, ['12:58', '13:50', '16:50'], 6)))

# ------------------------------------------------------------------------------------------------ Sokolov – Kynšperk, Habartov, Krajková
CUR = '207'; KO, CK = 'Kynšperk nad Ohří, Kolová', 'Kynšperk nad Ohří, Chotíkov'
line(CUR, [ST, 'Citice, u mostu', 'Libavské Údolí', KY, KO],
 sim('207', 60, row(ST, KY, '15:45', 39), row(KY, ST, '14:45', 30)),
 sim('207 Kolová + 208 Chotíkov', 480, row(KY, KO, ['13:15', '15:30'], 34), row(KO, KY, ['13:24', '15:40'], 37, lay=1), row(KY, CK, ['13:40', '16:00'], 8, L='208'), row(CK, KY, ['13:52', '16:12'], 3, L='208')))
CUR = '208'
line(CUR, [ST, 'Bukovany', 'Chlum Svaté Maří', 'Kaceřov', KY], sim('208', 90, row(ST, KY, '16:55', 13), row(KY, ST, '16:09', 10)))
CUR = '210'
line(CUR, [ST, 'Citice, u mostu', 'Bukovany', 'Chlum Svaté Maří', HA, ETI],
 sim('210', 90, row(ST, HA, '14:40', 21, core_to='Bukovany'), row(HA, ST, '14:05', 28)),
 sim('210 Tisová', 480, row(HA, ETI, ['13:10', '15:05'], 30), row(ETI, HA, ['14:35', '15:20'], 29, lay=0)))
CUR = '209'; LB = 'Libavské Údolí'
line(CUR, [ST, 'Svatava, škola', HA, LI, KY, LB],
 sim('209', 40, row(ST, LI, '12:15', 43, core_to=HA), row(LI, ST, '14:20', 34)),
 sim('209 Kynšperk', 480, row(HA, LB, ['13:30', '14:50'], 27, core_to=KY), row(LB, HA, ['14:40', '16:30'], 36)))
CUR = '211'; SU, KN, KS = 'Oloví, Studenec', 'Krajková, Květná', 'Krajková, sklárna'
line(CUR, [ST, 'Josefov', HA, KS, KN, SU],
 sim('211', 90, row(ST, SU, '15:10', 17, core_to=KS), row(SU, ST, '15:45', 24, lay=0)),
 sim('211 Habartov', 480, row(ST, KN, '13:30', 11, core_to=KS), row(KN, HA, '14:05', [(18, KN, KS), (22, KS, HA)]), row(HA, KS, '14:27', 13), row(KS, ST, '14:45', 8, core_to='Habartov, Kluč')))

# ------------------------------------------------------------------------------------------------ Sokolov, Horní Slavkov, Karlovy Vary – Chodov, Vintířov, Vřesová, Nová Role
CUR = '212'
line(CUR, [TE, ST, JI, CH, KB],
 sim('212 + 215', 120, row(ST, CH, '15:15', 11), back(CH, KB, 12), row(KB, ST, '14:15', 14, L='215')),
 sim('212 Vřesová', 480, row(TE, KB, ['12:50', '13:45', '16:15'], 9), row(KB, TE, ['14:20', '15:05', '18:20'], 14)))
CUR = '215'
line(CUR, [ST, LK, 'Nové Sedlo, nádraží', CH, KB])          # typed on the card of 212
CUR = '213'
line(CUR, [ST, 'Dolní Nivy', KB, CH], sim('213', 480, row(CH, ST, '13:15', 8), row(ST, CH, '15:15', 101)))
CUR = '214'
line(CUR, [ST, 'Královské Poříčí, sídliště', 'Nové Sedlo, nádraží', CH, JI, KB], sim('214', 80, row(ST, KB, '16:30', [(29, ST, CH), (21, CH, JI), (29, JI, 'Vintířov, keramzitka'), (27, 'Vintířov, keramzitka', 'Vřesová, rozcestí'), (29, 'Vřesová, rozcestí', KB)], core_to='Královské Poříčí, sídliště'),
     row(KB, ST, '18:10', [(30, KB, 'Chodov, Stará Chodovská'), (16, 'Chodov, Stará Chodovská', 'Vintířov, keramzitka'), ('212', 14, 'Vintířov, keramzitka', JI), (24, JI, ST)])))
CUR = '216'
line(CUR, [OU, KB, JI, CH, NR],
 sim('216', 60, row(JI, NR, '15:15', 55, core_to=CH), row(NR, JI, '15:45', 58, core_to=CH)),
 sim('216 Vřesová', 60, row(CH, OU, '14:45', 40, core_to=KB), row(OU, CH, '14:05', 39)))
CUR = '217'
line(CUR, [HS, 'Loket, železniční stanice', 'Nové Sedlo, nádraží', CH, JI],
 sim('217', 480, row(HS, JI, ['12:45', '15:30', '16:35', '18:10'], 9, core_to=CH), row(JI, HS, ['14:35', '15:10', '16:55', '18:35'], 10)))
CUR = '316'
line(CUR, [KV, 'Nové Sedlo, Loučky', CH, CS], sim('316', 480, row(KV, CS, ['13:30', '14:45', '18:30'], 5), row(CS, KV, ['14:05', '16:45', '19:35'], 6)))

# ------------------------------------------------------------------------------------------------ Loket, Horní Slavkov, Krásno, Bečov, Karlovy Vary, Rovná
CUR = '218'; BE = 'Bečov nad Teplou, železniční stanice'; NL = 'Loket, Nadlesí, pramen'; LS = 'Loket, sídliště'
line(CUR, [ST, LK, HS],
 sim('218 + 221', 60, row(ST, HS, '14:45', 95), on('221', HS, BE, 85), row(BE, HS, '13:45', 64, L='221'), on('218', HS, ST, 76)),
 sim('218 Nadlesí + 215', 480, row(HS, LK, '15:00', 30), row(LK, LS, '15:30', 101, L='215'), row(LS, LK, '15:42', 8, L='215'), row(LK, HS, '16:00', 83, via=[NL])))
CUR = '221'; KR, HJ, LO, LZ = 'Krásno', 'Krásno, Háje', 'Nová Ves u Bečova, Louka', 'Horní Slavkov, Ležnice, rozcestí'
line(CUR, [HS, KR, HJ, BE, LO, LZ],
 sim('221 Háje', 480, row(HS, HJ, ['12:00', '14:05'], 59), row(HJ, HS, ['12:25', '14:20'], 52)),
 sim('221 Nová Ves', 480, row(HS, LO, ['15:45', '17:54'], 75), row(LO, HS, ['16:30', '18:31'], [(92, LO, KR), (90, KR, HS)], core_to=KR)),
 sim('221 Ležnice', 90, row(HS, LZ, '15:40', 88), row(LZ, HS, '15:50', 73)))
CUR = '219'
line(CUR, [HS, 'Loket, Epiag', 'Nové Sedlo, Jalový Dvůr', KV], sim('219', 60, row(HS, KV, '14:50', 103), row(KV, HS, '14:50', 16)))
CUR = '304'
line(CUR, [ST, LK, 'Nové Sedlo, Jalový Dvůr', KV], sim('304 Karlovy Vary – Sokolov', 60, row(KV, ST, '15:25', 27), row(ST, KV, '15:15', 22)))
CUR = '220'; RV = 'Rovná'
line(CUR, [ST, 'autobusová stanice', RV], sim('220', 160, row(ST, RV, '16:55', 17), row(RV, ST, '14:55', 18)))

# ------------------------------------------------------------------------------------------------ MHD Sokolov
ZM, MI, SM, BZ, KL, HR, HL = 'Sokolov, Závodu míru', 'Sokolov, sídliště Michal', 'Sokolov, sídliště Michal škola', 'autobusová stanice', 'Sokolov, u kláštera', 'Sokolov, Hrušková', 'Citice, Hlavno'
CUR = '485001'
VT = 'Sokolov, Vítězná II'
line(CUR, [BZ, 'Dolní Rychnov, pošta', ST],
 sim('MHD Sokolov 1', 60, row(BZ, BZ, '15:05', 81, core_to=ST, notvia=[VT])),
 sim('MHD Sokolov 1 Vítězná II', 60, row(BZ, BZ, '13:35', 67, core_to=ST, via=[VT])))
CUR = '485002'; LT = 'Lomnice, Týn'
line(CUR, [ST, 'Svatava, Podlesí', LT], sim('MHD Sokolov 2', 60, row(ST, LT, '14:30', 28), row(LT, ST, '14:55', 31)))
CUR = '485003'
line(CUR, [HR, ZM, MI, ST, KL, HL, ETI],
 sim('MHD Sokolov 3', 20, row(ZM, ST, '14:18', 103), row(ST, ZM, '14:20', 106)),
 sim('MHD Sokolov 3 u kláštera', 120, row(ZM, KL, '14:48', 101), row(KL, ZM, '15:22', 88)),
 sim('MHD Sokolov 3 Tisová', 120, row(HR, ETI, '15:02', [(97, HR, ZM), (87, ZM, ETI)], core_to=ZM), row(ETI, HR, '14:15', 92, core_to=ZM)))
CUR = '485004'
line(CUR, [ZM, 'Sokolov, Cheza', ST], sim('MHD Sokolov 4', 480, row(ZM, ZM, ['13:47', '14:24', '15:48', '16:33', '17:07'], 19, core_to=ST)))
CUR = '485005'
line(CUR, [ZM, MI, 'Sokolov, poliklinika', ETI],
 sim('MHD Sokolov 5 + 3 Hlavno', 480, row(MI, HL, '12:10', 69, L='485003'), row(HL, ZM, '12:35', [(308, HL, ST), (64, ST, ZM)], L='485003', core_to=ST), row(ZM, ETI, '13:25', 9), row(ETI, MI, '14:35', 4)))
CUR = '485033'
line(CUR, [ST, 'Sokolov, nemocnice', SM], sim('MHD Sokolov 33 + 6', 60, row(ST, SM, '13:30', 21), row(SM, SM, '13:45', 23, L='485006', core_to=ST), back(SM, ST, 10)))
CUR = '485006'
line(CUR, [SM, 'Sokolov, Vítězná II', ST])                # typed on the card of 33
CUR = '485007'
line(CUR, [BZ, ZM, ST], sim('MHD Sokolov 7', 480, row(BZ, ST, ['12:50', '16:20'], 5), row(ST, BZ, ['15:50', '16:55'], 6)))

TX = os.path.join(ROOT, 'authoring', 'texts.py'); TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())     # the texts: TEXT, CHECKS, EXC, UNMOD, STATE
for L, x in LINES.items():
    if L not in TEXT: print('no text yet:', L); continue
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

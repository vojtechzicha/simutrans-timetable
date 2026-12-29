"""The line designs of the Českokrumlovsko page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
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
CB, CK, KA, VE = 'České Budějovice, autobusové nádraží', 'Český Krumlov, autobusové nádraží', 'Kaplice, autobusové nádraží', 'Velešín, autobusové nádraží'
VB, LO, HP, TT = 'Vyšší Brod, náměstí', 'Loučovice', 'Horní Planá', 'Český Krumlov, Tovární točna'

# ------------------------------------------------------------------------------------------------ České Budějovice – Český Krumlov: 500, 530, 535 (offsets chosen together)
CUR = '500'; PS = 'Český Krumlov, Plešivec, sídliště'
line(CUR, [CB, 'Kamenný Újezd', CK, PS], sim('500', 30, row(CB, PS, '13:55', 26, core_to=CK), row(PS, CB, '13:55', 31, knot=CK, knot_at=['14:05'], knot_rt=10)))
CUR = '530'; VT = 'Větřní, točna'
line(CUR, [CB, CK, 'Větřní', VT], sim('530', 60, row(CB, VT, '14:39', 22, core_to='Větřní'), row(VT, CB, '14:23', 23, knot='Větřní', knot_at=['14:28'], knot_rt=5)))
CUR = '535'
line(CUR, [CB, CK, 'Kájov', 'Hořice na Šumavě', 'Černá v Pošumaví', HP], sim('535', 60, row(CB, HP, '13:05', 14, core_to=CK), row(HP, CB, '14:37', [('535', 21, HP, CK), ('535', 19, CK, CB)])))

# ------------------------------------------------------------------------------------------------ České Budějovice – Velešín – Kaplice, Český Krumlov – Velešín
CUR = '540'
line(CUR, [CB, 'Kamenný Újezd', VE, KA],
 sim('540', 60, row(KA, CB, '13:31', 31), row(CB, KA, '14:30', 30)),
 sim('540 Velešín', 120, row(CB, VE, '14:00', 28), row(VE, CB, '14:35', [('540', 33, VE, 'Včelná'), ('540', 29, 'Včelná', CB)])))
CUR = '503'; ZK, HT = 'Zlatá Koruna', 'Dolní Třebonín, Horní Třebonín'
line(CUR, [CK, HT, 'Mojné', VE],
 sim('503', 480, row(CK, VE, ['14:10', '16:10'], 11), row(VE, CK, ['12:05', '15:35'], 10)),
 sim('503 Zlatá Koruna', 480, row(VE, VE, '13:05', [('503', 12, VE, ZK, 20), ('503', 9, ZK, VE)]), row(VE, VE, '14:05', [('503', 14, VE, ZK, 20), ('503', 13, ZK, VE)]), row(VE, VE, '17:31', [('503', 18, VE, HT), ('503', 17, HT, VE)])))
CUR = '504'; ZA, ZU, CC = 'Mirkovice, Žaltice, rozcestí', 'Zubčice', 'Český Krumlov, Chvalšinská'
line(CUR, [CK, 'Mirkovice', 'Zubčice, Markvartice', VE],
 sim('504', 120, row(CC, VE, '14:38', 13, knot=CK, knot_at=['14:43'], knot_rt=5, via=[ZA]), row(VE, CK, '15:10', 16, via=[ZU]), row(CK, VE, '15:43', 15, via=[ZU]), row(VE, CC, '14:10', 14, core_to=CK, via=[ZA])))

# ------------------------------------------------------------------------------------------------ Český Krumlov – Kaplice – Malonty, Přídolí
CUR = '510'; MY = 'Malonty'
line(CUR, [CK, 'Mirkovice', KA, MY],
 sim('510 + 551', 120, row(CK, MY, '14:23', 27, core_to=KA), on('551', MY, MY, [('551', 4, MY, MY)]), on('510', MY, CK, [('510', 26, MY, CK)]),
     row(CK, MY, '15:23', 21, core_to=KA), row(MY, CK, '14:42', 24)))
CUR = '551'
line(CUR, [MY])                                              # typed on the card of 510
CUR = '512'; PC = 'Přídolí, Práčov'
line(CUR, [CK, 'Přídolí', PC], sim('512', 120, row(CC, PC, '14:45', 11, knot=CK, knot_at=['14:50'], knot_rt=5), row(PC, CC, '15:10', [('512', 12, PC, CK), ('504', 14, CK, CC)], core_to=CK)))

# ------------------------------------------------------------------------------------------------ Větřní, Vyšší Brod, Lipno
CUR = '515'; VZ = 'Vyšší Brod, železniční stanice'
line(CUR, [CK, 'Větřní, závod', 'Rožmberk nad Vltavou, náměstí', VB, VZ], sim('515', 120, row(CK, VZ, '14:28', 11), row(VZ, CK, '14:40', 14)))
CUR = '516'; SV = 'Bohdalovice, Slavkov'
line(CUR, [CK, 'Větřní', 'Bohdalovice', SV], sim('516', 480, row(CK, SV, ['13:50', '15:50'], 7), row(SV, CK, ['14:45', '16:51'], 8)))
CUR = '518'
line(CUR, [TT, CK, 'Větřní', 'Světlík', 'Frymburk [CK]', 'Lipno nad Vltavou, přístaviště', LO], sim('518', 120, row(TT, LO, '14:30', 9, knot=CK, knot_at=['14:50'], knot_rt=20), row(LO, TT, '14:50', [('518', 14, LO, CK), ('518', 12, CK, TT)], core_to=CK)))
CUR = '553'; RN = 'Rožmberk nad Vltavou, náměstí'
line(CUR, [VB, 'Malšín, Ostrov', RN], sim('553', 480, row(VB, RN, ['12:25', '15:17'], 7), row(RN, VB, ['13:10', '15:49'], 6)))
CUR = '554'; DK, VS = 'Vyšší Brod, Dolní Drkolná', 'Vyšší Brod, škola'
line(CUR, [VB, DK])                                          # typed on the card of 555
CUR = '555'; FR, MU = 'Frymburk [CK]', 'Černá v Pošumaví, Muckov'
line(CUR, [VB, LO, FR, 'Černá v Pošumaví', HP],
 sim('555 + 554', 120, row(VB, HP, '13:35', 15), row(HP, VB, '15:40', 16), row(VB, DK, '14:35', [('554', 9, VB, DK)], lines=['554'], tp=True), row(DK, VB, '14:45', [('554', 10, DK, VS), ('554', 4, VS, VB)], lines=['554'], lay=1, core_to=VS)))
CUR = '557'; PV = 'Přední Výtoň, náves'
line(CUR, [FR, 'Lipno nad Vltavou, přístaviště', PV], sim('557', 480, row(PV, FR, ['13:20', '15:03'], 4), row(FR, PV, ['13:45', '15:45'], [('557', 7, FR, PV, 22), ('557', 9, PV, PV)])))
CUR = '559'; DV, NP = 'Černá v Pošumaví, Dolní Vltavice', 'Nová Pec'
line(CUR, [DV, 'Černá v Pošumaví', HP, 'Horní Planá, Hodňov', NP],
 sim('559', 120, row(DV, NP, '14:45', 9, core_to=HP), row(NP, DV, '13:55', 10)),
 sim('559 Hodňov', 480, row(HP, HP, ['13:25', '15:10'], 7)))

# ------------------------------------------------------------------------------------------------ Chvalšiny, Křemže, Brloh
CUR = '519'; KV = 'Polná na Šumavě, Květušín'
line(CUR, [CK, 'Chvalšiny', KV], sim('519', 480, row(CK, KV, '14:50', 3), row(KV, CK, '15:35', 4)))
CUR = '520'; KT = 'Ktiš'
line(CUR, [CK, 'Chvalšiny', KT], sim('520', 480, row(CK, KT, ['14:40', '16:10', '19:50'], 5), row(KT, CK, ['13:15', '15:15', '17:20'], 6)))
CUR = '522'; NV, BO = 'Nová Ves [CK]', 'Chvalšiny, Borová'
line(CUR, [CK, 'Kájov', 'Chvalšiny', 'Brloh [CK]', NV],
 sim('522', 480, row(CK, NV, ['13:15', '15:15', '16:56', '18:45'], 13, notvia=[BO]), row(NV, CK, ['12:25', '14:21', '16:06', '17:44'], 12)),
 sim('522 Borová', 480, row(TT, NV, '14:08', 11, via=[BO]), row(NV, TT, '15:15', [('522', 6, NV, CK), ('522', 12, CK, TT)])))
CUR = '525'; BR, HO, CH, DO = 'Brloh [CK]', 'Holubov', 'Křemže, Chlum, rozcestí 0.3', 'Český Krumlov, Domoradice'
line(CUR, [CK, 'Zlatá Koruna', 'Křemže', BR],
 sim('525', 480, row(CK, BR, ['13:00', '14:20', '16:00', '18:30'], 13), row(BR, CK, ['12:40', '14:40', '15:50', '17:50'], [('525', 16, BR, DO), ('525', 12, DO, CK)])),
 sim('525 Holubov', 480, row(CH, HO, '14:10', 14), row(HO, CH, '15:23', 5)))

# ------------------------------------------------------------------------------------------------ around Kaplice
CUR = '542'; SO = 'Soběnov'
line(CUR, [KA, 'Besednice', SO], sim('542', 480, row(KA, SO, ['13:00', '14:25', '16:25'], 5, core_to='Besednice'), row(SO, KA, ['13:30', '15:28', '16:50'], 6, core_to=KA)))
CUR = '546'; TI, RY = 'Dolní Dvořiště, Tichá', 'Dolní Dvořiště, Rychnov nad Malší'
line(CUR, [KA, 'Dolní Dvořiště', RY, TI], sim('546', 480, row(KA, TI, ['12:45', '14:57', '16:35', '18:35'], 7, core_to=RY), row(TI, KA, ['13:55', '15:55', '17:10', '19:10'], 8)))
CUR = '548'; HD = 'Horní Dvořiště'
line(CUR, [KA, 'Dolní Dvořiště', HD, VB, LO], sim('548', 480, row(KA, LO, ['13:05', '14:20', '16:05', '18:07', '19:40'], 11), row(LO, KA, ['12:42', '15:00', '17:05', '18:38', '19:10'], 12)))
CUR = '549'; RO = 'Rožmitál na Šumavě'
line(CUR, [KA, 'Omlenice', 'Bujanov', RO], sim('549', 60, row(KA, RO, '14:30', 11), row(RO, KA, '14:55', 14)))

# ------------------------------------------------------------------------------------------------ town lines
CUR = '335075'; KE, US = 'Český Krumlov, Spolí, Kemp', 'Český Krumlov, U Supermarketu'
line(CUR, [KE, CK, 'Český Krumlov, Svatá Trojice', US],
 sim('MHD Český Krumlov 75', 60, row(KE, US, '16:25', 21), row(US, KE, '17:53', 24)),
 sim('MHD Český Krumlov 75 Tovární', 480, row(KE, TT, ['12:50', '15:06'], 19), row(TT, KE, ['14:10', '15:40'], 20)))
CUR = '335076'; VO = 'Český Krumlov, Vyšný, osada'
line(CUR, [CK, 'Český Krumlov, železniční stanice', VO], sim('MHD Český Krumlov 76', 60, row(CK, VO, '16:00', 19), row(VO, CK, '16:18', 20)))
CUR = '336550'
line(CUR, [KA, 'Kaplice, sídliště 9. května'], sim('MHD Kaplice 550', 480, row(KA, KA, ['14:15', '16:00'], 4)))

TX = os.path.join(ROOT, 'authoring', 'texts.py'); TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())     # notes, whys, checks
for L, x in LINES.items():
    if L not in TEXT: print('no text yet:', L); continue
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

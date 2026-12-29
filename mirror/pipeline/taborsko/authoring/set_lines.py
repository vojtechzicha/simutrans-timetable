"""The line designs of the Táborsko page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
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
TA, KO, SO, BE, MV = 'Tábor, autobusové nádraží', 'Sezimovo Ústí, Kovosvit', 'Soběslav, autobusové nádraží', 'Bechyně, autobusové nádraží', 'Mladá Vožice, autobusové stanoviště'
VA, CS, CH, MN, CE, PC = 'Veselí nad Lužnicí, autobusová stanice', 'Chýnov, škola', 'Choustník', 'Mnich', 'Černovice, náměstí', 'Pacov, autobusové nádraží'

# ------------------------------------------------------------------------------------------------ Tábor – Planá – Soběslav – Veselí, Želeč, Tučapy
CUR = '205'; VK = 'Veselí nad Lužnicí, kulturní dům'
line(CUR, [TA, KO, 'Planá nad Lužnicí, náměstí', 'Soběslav, škola', VA, VK], sim('205', 60, row(TA, VK, '15:30', 19), row(VK, TA, '15:40', 22)))
CUR = '207'; KL = 'Zálší, Klečaty'
line(CUR, [TA, KO, 'Planá nad Lužnicí, náměstí', 'Želeč [TA]', KL],
 sim('207 + 208', 240, row(KO, KL, '16:35', 15, core_to='Želeč [TA]'), row(KL, KO, '13:35', 18), row(KO, 'Želeč [TA]', '14:28', [('208', 7, KO, 'Želeč [TA]')], lines=['208']), back('Želeč [TA]', KO, 20)),
 sim('207 Tábor', 480, row(TA, KL, ['14:23', '18:23'], 13), row(KL, TA, ['12:30', '15:35'], 2)))
CUR = '208'; DU, ZE = 'Skrýchov u Malšic, Dudov', 'Želeč [TA]'
line(CUR, [KO, 'Planá nad Lužnicí, náměstí', 'Lom, kovošrot', ZE, DU], sim('208', 120, row(KO, DU, '13:33', 5, core_to=ZE), row(DU, ZE, '14:17', 94), row(ZE, KO, '14:57', 10, tp=True)))
CUR = '225'; TU, BD, SM = 'Tučapy [TA]', 'Budislav', 'Pluhův Žďár, Samosoly'
line(CUR, [TA, KO, 'Planá nad Lužnicí, náměstí', 'Košice [TA]', TU],
 sim('225 + 229 Budislav', 120, row(TA, TU, '13:12', [('225', 11, TA, TU, 39)]), on('229', TU, BD, [('229', 71, TU, BD)]), row(BD, TU, '14:00', [('229', 8, BD, TU)], lines=['229']), row(TU, TA, '14:08', 14, tp=True, lay=1)),
 sim('225 + 229 Samosoly', 120, row(TA, TU, '14:04', [('225', 13, TA, TU, 47)]), on('229', TU, SM, [('229', 9, TU, BD), ('229', 5, BD, SM)]), row(SM, TU, '13:32', [('229', 10, SM, TU)], lines=['229']), row(TU, TA, '12:48', 12)))
CUR = '229'
line(CUR, [TU, BD, 'Dírná', SM])                             # typed on the card of 225

# ------------------------------------------------------------------------------------------------ Bechyně, Malšice, Týn nad Vltavou, Milevsko
CUR = '210'; MA = 'Malšice, náměstí'
line(CUR, [TA, MA, BE], sim('210', 60, row(TA, BE, '16:35', 17, core_to=MA), row(BE, TA, '14:50', 16, core_to=MA)))
CUR = '254'; LO, DJ = 'Lom, kovošrot', 'Malšice, Dobřejice'
line(CUR, [LO, MA, DJ], sim('254', 480, row(LO, MA, ['12:52', '13:52', '14:52', '15:52'], [('254', 7, LO, MA, 5)]), row(MA, DJ, ['13:09', '14:09', '15:09', '16:09'], 9, tp=True), row(DJ, LO, ['13:30', '14:30', '15:30', '16:30'], 10, lay=1, core_to=MA)))
CUR = '154'; TV = 'Týn nad Vltavou, autobusové nádraží'
line(CUR, [TV, 'Hodětín', BE], sim('154', 480, row(TV, BE, ['12:35', '14:50', '17:00', '18:35'], 9), row(BE, TV, ['12:25', '13:48', '15:56', '18:48'], 12)))
CUR = '250'; MI, OP = 'Milevsko, autobusové stanoviště', 'Opařany, autobusová stanice'
line(CUR, [BE, OP, MI], sim('250', 60, row(BE, MI, '15:02', 17), row(MI, BE, '15:00', 18, lay=1)))
CUR = '251'; BZ = 'Březnice, obec'
line(CUR, [BE, BZ], sim('251', 480, row(BE, BZ, ['12:18', '14:13', '15:13', '16:13'], 11), row(BZ, BE, ['12:28', '14:23', '15:23', '16:23'], 12, lay=1)))

# ------------------------------------------------------------------------------------------------ Opařany, Jistebnice, Borotín
CUR = '215'; BN, DR = 'Bernartice [PI], náměstí', 'Drhovice'
line(CUR, [TA, DR, 'Stádlec, náměstí', OP, BN],
 sim('215', 60, row(TA, BN, '13:45', 15, core_to=OP), row(BN, TA, '14:43', 20)),
 sim('215 Opařany', 480, row(TA, DR, '14:10', 73), row(DR, TA, '14:29', 76, lay=1), row(TA, OP, '15:15', 75), row(OP, TA, '16:11', [('215', 12, OP, TA)])))
CUR = '257'; BJ, JI, BT = 'Jistebnice, Božejovice, železniční stanice', 'Jistebnice', 'Borotín [TA]'
line(CUR, [OP, 'Opařany, Hodušín, rozcestí Skrýchov', BJ],
 sim('257 + 258 + 458 Smrkov', 240, row(OP, BJ, '12:12', 7), row(BJ, JI, '16:33', [('258', 10, BJ, JI, 22)], lines=['258']), on('458', JI, BT, [('458', 1009, JI, BT)]),
     row(BT, JI, '13:20', [('458', 1012, BT, JI)], lines=['458'], via=['Jistebnice, Cunkov']), row(JI, BJ, '14:50', [('258', 9, JI, BJ)], lines=['258']), row(BJ, OP, '15:23', 8)),
 sim('257 + 258 + 458 Cunkov', 240, row(OP, BJ, '14:12', 7), row(BJ, JI, '14:33', [('258', 10, BJ, JI, 22)], lines=['258']), on('458', JI, BT, [('458', 1011, JI, BT)]),
     row(BT, JI, '15:20', [('458', 1014, BT, JI)], lines=['458'], lay=1, via=['Jistebnice, Smrkov']), row(JI, BJ, '16:05', [('258', 9, JI, BJ)], lines=['258']), row(BJ, OP, '17:23', 8)))
CUR = '258'
line(CUR, [JI, BJ])                                          # typed on the card of 257
CUR = '458'
line(CUR, [JI, 'Borotín [TA], Libenice, rozcestí 0.8', BT])  # typed on the card of 257
CUR = '216'
line(CUR, [TA, 'Radkov [TA]', BT], sim('216', 120, row(TA, BT, '15:10', 7), row(BT, TA, '14:10', 8)))

# ------------------------------------------------------------------------------------------------ Mladá Vožice, Chýnov
CUR = '217'
line(CUR, [TA, 'Hlasivo', MV], sim('217', 480, row(TA, MV, ['12:11', '13:51', '15:11', '16:51'], 11), row(MV, TA, ['12:47', '14:31', '15:47', '18:33'], 12)))
CUR = '218'; MO, DB, PO, RH, RA = 'Dolní Hrachovice, Mostek', 'Chýnov, Dobronice u Chýnova', 'Dolní Hořice, Pořín', 'Ratibořské Hory', 'Ratibořské Hory, Ratibořice'
turn = on('224', PO, CS, [('224', 20, PO, CS)]); turn['note'] = 'numbered 224, the bus turns at once'
line(CUR, [DB, CS, 'Ratibořské Hory', MO],
 sim('218', 120, row(DB, MO, '12:30', 11, core_to=CS), row(MO, DB, '17:32', 24, core_to='Ratibořské Hory')),
 sim('218 Ratibořice', 480, row(RH, RA, '14:03', 15), row(RA, CS, '14:24', 18), row(CS, CS, '15:10', [('218', 20, CS, DB, 10), ('218', 19, DB, CS)]), back(CS, RH, 17)),
 sim('218 + 224', 480, row(TA, CS, '13:23', [('218', 13, TA, CS, 18)]), on('224', CS, PO, [('224', 13, CS, PO)]), turn, row(CS, TA, '14:20', 16)))
CUR = '220'
line(CUR, [TA, CS, 'Radenín', CH],
 sim('220', 120, row(TA, CH, '15:42', 19, notvia=['Radenín, Bítov']), row(CH, TA, '14:50', 18, via=['Radenín, Bítov'])),
 sim('220 Lažany', 120, row(TA, CH, '14:42', 21, via=['Radenín, Bítov']), row(CH, TA, '15:57', 20, notvia=['Radenín, Bítov'])))
CUR = '224'; PJ = 'Pojbuky'
line(CUR, [KO, 'Turovec', CS, 'Dolní Hořice', PJ], sim('224', 90, row(KO, PJ, '15:20', 17, core_to=CS), row(PJ, KO, '14:00', 14, core_to='Dolní Hořice')))
CUR = '922'
line(CUR, [PC, 'Vodice', 'Chýnov, náměstí', TA], sim('922', 120, row(PC, TA, '13:06', 9), row(TA, PC, '14:13', 12)))
CUR = '260'; SU, OL = 'Sudoměřice u Tábora, železniční stanice', 'Oldřichov [TA]'
line(CUR, [MV, OL, SU], sim('260', 60, row(MV, SU, '14:30', 13, core_to=OL), row(SU, MV, '14:57', 14, lay=1)))
CUR = '904'
line(CUR, [MV, 'Smilovy Hory', PC], sim('904', 120, row(MV, PC, '14:50', 9), row(PC, MV, '15:28', 12)))
CUR = '900'
line(CUR, [TA, 'Turovec, u kapličky', CH, MN], sim('900', 60, row(TA, MN, '14:10', 13), row(MN, TA, '14:02', 14)))

# ------------------------------------------------------------------------------------------------ Soběslav, Veselí nad Lužnicí
CUR = '230'
line(CUR, [SO, 'Vlastiboř [TA]', 'Sudoměřice u Bechyně', BE], sim('230', 120, row(SO, BE, '14:50', 11), row(BE, SO, '13:30', 14)))
CUR = '232'; VL = 'Vlastiboř [TA]'
line(CUR, [SO, 'Vesce', VL], sim('232', 120, row(SO, VL, '13:50', 7), row(VL, SO, '15:08', 10)))
CUR = '233'; VY = 'Hlavatce, Vyhnanice'
line(CUR, [SO, 'Skalice', ZE, 'Hlavatce [TA]', VY], sim('233', 90, row(SO, VY, '15:49', 15, core_to=ZE), row(VY, SO, '16:37', 16)))
CUR = '237'; DN = 'Deštná, náměstí'
line(CUR, [SO, 'Dírná', DN], sim('237', 120, row(SO, DN, '14:18', 9, core_to='Dírná'), row(DN, SO, '14:55', 10, lay=1)))
CUR = '239'; SL, BK = 'Soběslav, náměstí hotel Slunce', 'Borkovice'
line(CUR, [SL, VA, BK, KL],
 sim('239', 120, row(SL, KL, '13:17', 21), row(KL, SL, '14:16', 18)),
 sim('239 Žíšov', 240, row(SL, VA, '14:17', [('239', 23, SL, BK, 34), ('239', 20, BK, VA)]), row(VA, VA, '12:37', [('239', 19, VA, BK, 14), ('239', 16, BK, VA)]), back(VA, SL, 20)))
CUR = '242'; KR, DV = 'Kardašova Řečice, náměstí', 'Drahov'
line(CUR, [VA, DV, KR], sim('242', 480, row(VA, KR, ['13:54', '15:54'], 9), row(KR, VA, ['14:34', '16:34'], 10)))
CUR = '243'; HA = 'Val, Hamr'
line(CUR, [VA, HA], sim('243 + 242', 480, row(VA, VA, ['13:59', '15:59', '18:39'], [('243', 5, VA, HA, 14), ('243', 6, HA, VA)]),
     row(VA, VA, ['14:54', '17:54', '19:54'], [('242', 11, VA, DV, 13), ('242', 12, DV, VA)], lines=['242'])))
CUR = '901'; MY, SS = 'Myslkovice, u pošty', 'Soběslav, škola'
line(CUR, [SO, 'Košice [TA]', CH, CE],
 sim('901', 60, row(SO, CE, '15:20', 17, core_to=CH), row(CE, SO, '14:24', 16)),
 sim('901 + 205', 480, row(SO, MY, '15:20', [('901', 71, SO, MY, 12)]), on('205', MY, SS, [('205', 71, MY, SS)]), back(SS, SO, 2)))
CUR = '902'
line(CUR, [SO, TU, CH, 'Hojovice', CE],
 sim('902', 480, row(SO, SO, ['13:20', '15:50'], [('902', 71, SO, 'Zvěrotice', 10), ('902', 72, 'Zvěrotice', SO)]), row(SO, CH, ['14:20', '16:20'], 13), row(CH, SO, ['15:06', '17:06'], 16)),
 sim('902 Černovice', 480, row(SO, CE, ['12:20', '15:20', '18:30'], 15, core_to=CH), row(CE, SO, ['12:43', '15:43', '17:43'], 18, core_to='Hojovice')))
CUR = '903'
MK = 'Mnich, kulturní dům'
line(CUR, [SO, 'Dírná, Nová Ves', DN, MN, MK], sim('903', 120, row(SO, MK, '17:20', 11, core_to=MN), row(MK, SO, '18:01', 12)))

TX = os.path.join(ROOT, 'authoring', 'texts.py'); TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())     # notes, whys, checks
for L, x in LINES.items():
    if L not in TEXT: print('no text yet:', L); continue
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

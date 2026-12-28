"""The line designs of the Klatovsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 22 Dec 2026 for the timetable of Tue 12 Jan 2027 as plain lines there and back: two rows for one pair of ends, an interval where 4 or more trips run each way 12:00-20:00, the real
minutes every 480 where 3 or fewer do. The reasoning is in method-check-2026-12-22.md, every run-on in through-links.tsv, the texts in authoring/texts.py.
row() types one row: its road is one real trip (a trip number), or real trips joined end to end [(trip, from, to), ...]; a trip of another line is (line, trip, from, to). Stops are found by a part of their
name among the line's own stops, so a renamed stop stops the run. Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib, re
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}; CUR = None
hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
bare = lambda s: re.sub(r' \[[A-Z]{2}\]', '', s)          # a stop is found without its okres code
def S(key, L=None):
    """the full name of a stop from a part of it, among the stops of the line"""
    pool = sorted({s for t in T[L or CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if bare(s) == bare(key)] or [s for s in pool if key in s]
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
        if p[0] == '+': st = st + [S(p[1], L)]; tm = tm + [tm[-1] + p[2]]; src.append(f'{p[2]} min to {p[1]}'); continue     # a spur of 300 to 400 m between a village and its turning
        l, q = (p[0], p[1:]) if len(p) == 4 else (L, p)
        s, m = part(*q, L=l); assert not st or s[0] == st[-1], (st[-1], s[0])
        tm = tm + [tm[-1] + x for x in m[1:]]; st = st + s[1:] if st else s; src.append(f'{l or CUR}/{q[0]}')
    return st, tm, src
def row(fr, to, at, path, knot=None, lay=2, lines=None, L=None, **k):
    """one timed row: leaves fr at the clock time(s) at (or passes the stop knot then), on the road and with the running time of path. lay = the shortest turn before it; tp = a timing point on the way"""
    st, tm, src = road(path, fr, to, L); at = at if isinstance(at, list) else [at]; assert len(at) <= 8
    d = dict(fr=st[0], to=st[-1], stops=st, rt=tm[-1], lay=lay, src=' + '.join(src))
    if knot: kn = S(knot, L); d.update(knot=kn, knot_at=at, knot_rt=tm[st.index(kn)])
    else: d['at'] = at
    if lines or L: d['lines'] = lines or [L]
    for x in ('core_to',):
        if x in k: k[x] = S(k[x], L)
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

KT, HL, TY = 'Klatovy, Terminál-nádraží', 'Klatovy, Hlávkova', 'Klatovy, Tylovo nábřeží'
HZ, HP = 'Horažďovice, železniční stanice', 'Horažďovice, předměstí železniční stanice'
SZ, SN = 'Sušice, železniční stanice', 'Sušice, nábřeží'
JN, NK, NV = 'Janovice nad Úhlavou, náměstí', 'Nýrsko, Komenského', 'Nýrsko, vlakové nádraží'
SV, SM = 'Švihov, železniční stanice', 'Švihov, náměstí'
PN, NH = 'Plánice, náměstí', 'Nalžovské Hory'

# ------------------------------------------------------------------------------------------------ Plzeň – Přeštice – Švihov – Klatovy
CUR = '424'; PL, BO, PR = 'Plzeň, Terminál Hlavní nádraží', 'Plzeň, Bory', 'Přeštice, náměstí'
line(CUR, [PL, BO, PR, SM, KT],
 sim('424', 120, row(PL, KT, '14:05', 23), row(KT, PL, '15:46', 24), row(PL, KT, '17:05', [(31, PL, PR), (29, PR, KT)]), row(KT, PL, '18:46', [(26, KT, PR), (28, PR, PL)])),
 sim('424 Přeštice', 120, row(BO, PR, '13:50', 51), row(PR, BO, '14:10', 36)))
# ------------------------------------------------------------------------------------------------ Švihov
CUR = '851'; KB = 'Kbel, obecní úřad'
line(CUR, [SV, SM, 'Švihov, Stropčice', KB],
 sim('851', 480, row(SV, KB, ['13:35', '15:23'], 7), row(KB, SV, ['14:24', '16:15'], 10, lay=1)))
CUR = '852'; CH = 'Chudenice, náměstí'
line(CUR, [KT, SV, SM, 'Ježovy, Trnčí', 'Křenice, Přetín', CH],
 sim('852', 480, row(SV, CH, ['13:50', '17:35'], 11), row(CH, SV, ['14:28', '18:15'], 14)),
 sim('852 Klatovy', 480, row(KT, CH, '12:20', 9), row(CH, SV, '13:24', 12, lay=1), row(SV, CH, '15:30', 13), row(CH, KT, '16:18', [(16, CH, SM), (10, SM, KT)], lay=1, core_to=SM)))
CUR = '853'; PE, BI = 'Křenice, Přetín', 'Biřkov, kaplička'
line(CUR, [KT, 'Dolany, náves', SM, 'Vřeskovice', BI, PE],
 sim('853', 120, row(KT, PE, '15:15', 9), row(PE, KT, '16:06', 12)))
CUR = '858'                                              # one bus: the midday round of 853 to Biřkov and the round of 858 to Kamýk
line(CUR, [SV, SM], sim('853 + 858', 480, row(SV, BI, '12:42', 7, L='853'), row(BI, SV, '13:03', 10, L='853', lay=1), row(SV, SM, '15:05', 3), back(SM, SV, 3)))
# ------------------------------------------------------------------------------------------------ around Klatovy
CUR = '854'; BE = 'Bezděkov'
line(CUR, [KT, 'Klatovy, Tupadly', 'Koryta', BE],
 sim('854', 480, row(KT, BE, ['12:30', '15:10', '17:10'], 7), row(BE, KT, ['12:57', '15:37', '17:37'], 10)))
CUR = '855'; BH = 'Běhařov'
line(CUR, [KT, 'Dlažov, Vráž', BH, JN],
 sim('855', 480, row(KT, JN, ['11:45', '15:05', '17:05'], [(19, KT, BH), (13, BH, JN)]), row(JN, KT, ['14:20', '16:15', '17:52'], 16)))
CUR = '857'
line(CUR, [KT, 'Klatovy, Otín'], sim('857', 480, row(KT, KT, '14:02', 2)))
CUR = '943'
line(CUR, [HL, 'Mochtín, Hoštice', KT], sim('943', 480, row(HL, KT, '14:10', 1), back(KT, HL, 2)))
CUR = '940'; MN, ML = 'Měčín, náves', 'Kbel, Malinec'
line(CUR, [KT, 'Ostřetice', MN, ML],
 sim('940', 480, row(KT, ML, ['12:45', '15:20', '17:20'], 9, core_to=MN), row(ML, KT, ['13:22', '15:59', '18:00'], [(2, ML, 'Měčín, Petrovice'), (10, 'Měčín, Petrovice', KT)])))
CUR = '941'; ZI, MS = 'Žinkovy', 'Měčín, u školy'
line(CUR, [KT, 'Předslav, u školy', MS, ZI],
 sim('941', 480, row(KT, ZI, ['11:50', '14:55', '16:45'], [(9, KT, 'Měčín, Nedaničky, rozcestí 0.3'), ('+', 'Měčín, Nedaničky', 1), (1, 'Měčín, Nedaničky', ZI)]), row(ZI, MS, ['12:37', '15:42', '17:32'], 12), row(MS, KT, ['13:40', '15:54', '17:44'], 14, lay=0, tp=True)))
CUR = '942'; HA = 'Klatovy, Habartice, garáž ČSAD'
line(CUR, [KT, 'Mochtín, Hoštice', 'Obytce', HA],
 sim('942', 480, row(KT, HA, ['13:17', '15:20', '16:45'], 9), row(HA, KT, ['13:56', '15:58', '17:23'], 14, lay=1)))
CUR = '944'
line(CUR, [KT, 'Předslav, Makov', 'Mlýnské Struhadlo', PN],
 sim('944', 480, row(KT, PN, ['12:00', '15:18', '17:18'], 5), row(PN, KT, ['13:30', '16:16', '18:17'], 10)))
CUR = '945'
line(CUR, [KT, 'Mochtín, Srbice', 'Chlistov'],
 sim('945', 480, row(KT, 'Chlistov', ['14:50', '16:45'], 5), row('Chlistov', KT, ['15:30', '17:23'], 8)))
# ------------------------------------------------------------------------------------------------ Klatovy – Janovice – Strážov, Nýrsko
CUR = '960'
line(CUR, [KT, JN, NV, NK],
 sim('960', 60, row(KT, NK, '15:02', [(21, KT, 'Nýrsko, Bystřice nad Úhlavou, rozcestí'), (19, 'Nýrsko, Bystřice nad Úhlavou, rozcestí', NK)]), row(NK, KT, '15:20', 20)))
CUR = '961'; ST = 'Strážov'
line(CUR, [KT, JN, ST], sim('961', 60, row(KT, ST, '14:35', 9), row(ST, KT, '13:58', 10)))
CUR = '967'
line(CUR, [KT, 'Týnec, náves', 'Javor', JN],
 sim('967', 480, row(KT, JN, ['12:37', '15:17', '17:17'], 17), row(JN, KT, ['14:24', '16:24', '18:00'], 12)))
# ------------------------------------------------------------------------------------------------ Nýrsko
CUR = '962'; ZR, AZ = 'Železná Ruda', 'Železná Ruda, Alžbětín, státní hranice'
line(CUR, [NK, 'Nýrsko, Zelená Lhota', 'Železná Ruda, Špičák', ZR, AZ],
 sim('962', 120, row(NK, AZ, '14:31', 8, core_to=ZR), row(AZ, NK, '15:21', 11)))
CUR = '963'; SK = 'Chudenín, Svatá Kateřina, státní hranice'
line(CUR, [NV, NK, 'Chudenín, Uhliště', SK],
 sim('963', 480, row(NV, SK, '13:07', 7), row(SK, NV, '13:37', 10, lay=1), row(NV, SK, '16:03', 9), row(SK, NV, '16:20', 12, lay=1)))
CUR = '964'
line(CUR, [NV, NK, 'Chudenín, Přední Fleky'], sim('964', 480, row(NV, NV, ['14:30', '15:08', '16:37'], [(9, NV, NK), ('965', 12, NK, NV)])))
CUR = '965'; HO, HD = 'Nýrsko, Hodousice', 'Chudenín, Hadrava'
line(CUR, [NV, NK, HO, HD],
 sim('965', 480, row(NV, HO, '13:31', [(9, NV, NK), (7, NK, HO)]), row(HO, NV, '13:42', 14, lay=1), row(NV, HD, '14:16', [(9, NV, NK), (11, NK, HD)]), row(HD, NV, '14:28', 16, lay=1)))
CUR = '966'; HM, ZL = 'Hamry, točna', 'Nýrsko, Zelená Lhota'
line(CUR, [NV, NK, 'Dešenice, Milence, přehrada', ZL, HM],
 sim('966', 480, row(NV, HM, '13:33', 5), row(HM, NV, '14:24', 8), row(NV, HM, '15:08', 11), row(HM, NV, '16:02', [(16, HM, ZL), (8, ZL, NV)], lay=1, core_to=ZL)))
# ------------------------------------------------------------------------------------------------ Klatovy – Plánice, Nalžovské Hory, Horažďovice
CUR = '921'; BOS = 'Bolešiny, Slavošovice, rozcestí 0.5'
line(CUR, [KT, PN, NH, HZ, HP],
 sim('921', 120, row(KT, HP, '13:32', [('921', 20, KT, BOS), ('921', 28, BOS, HP)], core_to=HZ), row(HP, KT, '13:09', 25)),
 sim('921 Plánice', 120, row(KT, PN, '14:32', 26), row(PN, KT, '15:10', 27)))
CUR = '951'
line(CUR, [KT, 'Číhaň, Plánička', NH, HZ],
 sim('951', 120, row(KT, HZ, '14:37', 4), row(HZ, KT, '15:38', 9)))
CUR = '931'; TE = 'Nalžovské Hory, Těchonice'
line(CUR, [HZ, 'Hradešice, Smrkovec', NH, TE],
 sim('931', 480, row(NH, TE, '13:35', 11), row(TE, HZ, '13:47', 8, lay=1), row(HZ, TE, '16:08', 19), row(TE, NH, '16:46', 16, lay=1)),
 sim('931 Těchonice', 480, row(NH, TE, ['15:23', '17:40'], 11), row(TE, NH, ['15:35', '17:54'], 12, lay=1)))
CUR = '932'; PS, PZ = 'Pačejov, u školy', 'Pačejov, Pačejov-nádraží'
line(CUR, [PS, PZ, 'Zborovy', PN],
 sim('932', 480, row(PS, PN, ['14:34', '15:20', '16:31'], [(15, PS, PZ), (13, PZ, PN)], knot=PZ), row(PN, PS, ['14:15', '15:33', '17:10'], 8, core_to=PZ)))
CUR = '933'; ZD = 'Plánice, Zdebořice'
line(CUR, [PN, 'Číhaň, točna', ZD], sim('933', 60, row(PN, ZD, '15:25', 9), row(ZD, PN, '14:52', 12)))
# ------------------------------------------------------------------------------------------------ Horažďovice
CUR = '934'; KO, CZ, SL = 'Oselce, Kotouň, železniční stanice', 'Chanovice, závod', 'Slatina [KT]'
line(CUR, [HZ, 'Velký Bor', SL, CZ, 'Chanovice, restaurace', 'Oselce', KO],
 sim('934', 480, row(HZ, KO, ['12:05', '14:55', '16:50', '18:25'], 17, core_to='Oselce'), row(KO, HZ, ['12:50', '15:44', '17:30', '19:06'], 24)),
 sim('934 Chanovice', 480, row(HZ, HZ, ['14:23', '15:23', '16:15', '17:23'], [(15, HZ, CZ), (20, CZ, HZ)], core_to=SL)))
CUR = '950'; KA, KD = 'Kasejovice, náměstí', 'Kadov, Pole'
line(CUR, [CZ, 'Svéradice', KD, KA],
 sim('950 + 934', 480, row(HP, 'Oselce', '11:18', 9, L='934'), row('Oselce', HP, '12:05', 14, L='934'), row(HP, CZ, '13:18', 13, L='934'), row(CZ, KD, '13:41', 3), row(KD, SL, '14:06', 4, lay=1),
     on('934', SL, HP, [(18, SL, HZ), (14, HZ, HP)])),
 sim('950', 480, row(CZ, KA, '15:05', 5), row(KA, CZ, '15:45', 2)))
CUR = '935'; SP = 'Plánice, Štipoklasy, u ZD'
line(CUR, [HZ, PZ, PS, 'Nehodiv', PN],
 sim('935', 480, row(HZ, PN, '17:04', [(27, HZ, SP), (29, SP, PN)], lay=1, core_to=SP), row(PN, HZ, '16:10', 26)),
 sim('935 Pačejov', 480, row(PN, PS, ['12:03', '14:15', '17:10'], 20, core_to='Myslív, Milčice'), row(PS, PN, ['12:54', '15:09', '18:00'], 21, lay=1)),
 sim('935 Horažďovice', 480, row(HZ, PZ, ['13:50', '14:50'], 25), row(PZ, HZ, ['14:15', '15:20'], 22)))
CUR = '936'
line(CUR, [HP, HZ, PS, PZ], sim('936', 60, row(HP, PZ, '16:10', 19, core_to=PS), row(PZ, HP, '16:39', 14, core_to=PS)))
CUR = '937'
line(CUR, [HZ, 'Hejná'], sim('937', 480, row(HZ, 'Hejná', '14:33', 3), row('Hejná', HZ, '14:44', 6, lay=1)))
CUR = '938'; NZ = 'Nezamyslice [KT]'
line(CUR, [HZ, 'Kalenice', NZ], sim('938', 480, row(HZ, NZ, ['12:45', '15:12', '16:50'], 12), row(NZ, HZ, ['13:15', '15:42', '17:20'], 11)))
CUR = '939'; RB, HN = 'Rabí, náměstí', 'Hradešice, náves'
line(CUR, [RB, 'Budětice, Vlkonice', HN], sim('939', 60, row(RB, HN, '14:05', 10, core_to='Budětice, Vlkonice'), row(HN, RB, '14:40', 13)))
CUR = '952'
line(CUR, [HZ, RB, SN], sim('952', 60, row(HZ, SN, '15:45', 10), row(SN, HZ, '15:47', 13)))
CUR = '956'; ZB = 'Záboří'
line(CUR, [HZ, HP, 'Mečichov', ZB], sim('956', 80, row(HZ, ZB, '14:47', '380956/10'), row(ZB, HZ, '15:22', '380956/9')))
# ------------------------------------------------------------------------------------------------ Klatovy – Kolinec – Sušice
CUR = '922'; KL = 'Kolinec'
line(CUR, [KT, 'Mochtín, náves', KL, 'u obecního úřadu', SN],
 sim('922', 120, row(KT, SN, '14:13', 18), row(SN, KT, '16:00', 17), row(KT, SN, '15:13', [(20, KT, KL), (16, KL, SN)]), row(SN, KT, '15:00', 19)))
CUR = '946'; MA, BK = 'Kolinec, Malonice', 'Kolinec, Boříkovy, točna'
line(CUR, [KL, MA, BK],
 sim('946', 480, row(KL, MA, '13:20', 5), row(MA, KL, '13:40', 6), row(KL, BK, '13:55', 7), row(BK, KL, '14:07', 8)))
CUR = '947'
line(CUR, [SN, 'Zbynice', NH], sim('947', 480, row(SN, NH, ['13:00', '14:47', '16:30'], 9), row(NH, SN, ['13:40', '15:50', '17:10'], 12)))
CUR = '948'
line(CUR, [SN, 'Žichovice, u železniční stanice', NZ], sim('948', 480, row(SN, NZ, ['12:35', '14:55', '16:40'], 11), row(NZ, SN, ['13:16', '15:40', '17:20'], 12)))
# ------------------------------------------------------------------------------------------------ Klatovy – Běšiny – Velhartice, Čachrov, Strážov
CUR = '970'; TR = 'Petrovice u Sušice, Trsice, rozcestí 2.0'
line(CUR, [KT, 'Běšiny, náves', 'Velhartice', TR, SN, SZ],
 sim('970', 120, row(KT, SZ, '17:10', [(16, KT, TR), (18, TR, SZ)]), row(SZ, KT, '13:57', 11)),
 sim('970 Petrovice', 120, row(KT, TR, '16:04', 14), row(TR, KT, '15:08', 19)))
CUR = '968'; JV = 'Čachrov, Javorná, prodejna'
line(CUR, [KT, 'Běšiny, u železniční stanice', 'Čachrov', JV], sim('968', 120, row(KT, JV, '15:00', 5), row(JV, KT, '16:07', 10)))
CUR = '969'; BS, DV = 'Běšiny, železniční stanice', 'Dešenice, Divišovice'
line(CUR, [KT, BS, ST, DV],
 sim('969', 480, row(ST, BS, ['13:06', '14:06', '15:06', '17:02'], 21), row(BS, ST, ['13:34', '14:24', '15:37', '17:16'], 28)),
 sim('969 Klatovy', 480, row(KT, ST, '12:02', 16), row(ST, DV, '14:35', 26), row(DV, ST, '14:48', 23, lay=1), row(ST, KT, '16:50', [(25, ST, 'Běšiny, u železniční stanice'), ('968', 4, 'Běšiny, u železniční stanice', KT)])))
# ------------------------------------------------------------------------------------------------ Sušice
CUR = '911'; VO = 'Sušice, sídliště Vojtěška'
line(CUR, [SZ, SN, VO], sim('911', 40, row(SZ, VO, '14:30', 39), row(VO, SZ, '14:48', 36)))
CUR = '971'; VE = 'Velhartice'
line(CUR, [SN, TR, 'Hlavňovice, Cihelna', VE], sim('971', 480, row(SN, VE, ['12:36', '15:28', '17:27'], [(13, SN, 'Velhartice, Hory Matky Boží'), (11, 'Velhartice, Hory Matky Boží', VE)]), row(VE, SN, ['14:28', '16:22', '18:10'], 14)))
CUR = '972'; HT, KU = 'Hartmanice', 'Hartmanice, Kundratice'
line(CUR, [SZ, SN, TR, HT],
 sim('972', 480, row(SZ, HT, ['13:45', '17:42', '18:42'], 30), row(HT, SZ, ['12:50', '14:20', '18:12'], 23, lay=1)),
 sim('972 Kundratice', 480, row(SZ, KU, '14:45', 24), row(KU, SZ, '15:26', 25, lay=1)),
 sim('972 + 973', 480, row(SZ, HT, '15:45', 26), row(HT, SZ, '16:21', 4, L='973')))
CUR = '973'
line(CUR, [SZ, 'Dlouhá Ves', HT],
 sim('973 + 972', 480, row(SZ, HT, '14:15', 3), on('972', HT, ZR, 22), row(ZR, SZ, '15:38', 29, L='972'), row(SZ, ZR, '16:54', 28, L='972'), row(ZR, SZ, '18:10', 29, L='972')))
CUR = '974'; FH, KH = 'Modrava, Filipova Huť', 'Kašperské Hory'
line(CUR, [SZ, KH, 'Srní', 'Modrava', FH],
 sim('974', 480, row(SZ, FH, ['13:35', '18:45'], 5, core_to='Modrava'), row(FH, SZ, ['15:03', '20:10'], 10), row(SZ, FH, ['15:07', '16:45'], 7, core_to='Modrava'), row(FH, SZ, ['16:53', '18:57'], 12)))
CUR = '975'; SC = 'Stachy, autobusová stanice'
line(CUR, [SZ, SN, 'Dlouhá Ves', KH, SC],
 sim('975', 480, row(SZ, KH, ['17:40', '19:40'], 15), row(KH, SZ, ['14:18', '18:15'], 12)),
 sim('975 Stachy', 480, row(SZ, KH, ['12:35', '15:35'], 9), row(KH, SC, ['14:07', '16:09'], 11, tp=True), row(SC, SZ, ['14:25', '16:27'], 14)))
CUR = '976'; SR = 'Strašín'
line(CUR, [SZ, 'Nezdice na Šumavě, Ostružno', 'Nezdice na Šumavě, Pohorsko', SR],
 sim('976', 120, row(SZ, SR, '14:50', 7), row(SR, SZ, '15:34', 12)))
CUR = '977'; ZH, NE, SO, PH = 'Žihobce', 'Nezdice na Šumavě', 'Soběšice', 'Nezdice na Šumavě, Pohorsko'
line(CUR, [SZ, 'Podmokly', ZH, SO, SR, NE, KH],
 sim('977', 480, row(SZ, PH, ['15:05', '18:45'], [(9, SZ, SR), (23, SR, PH)], core_to=SR), row(PH, SZ, ['12:58', '16:30'], [('976', 14, PH, NE), (18, NE, SR), (16, SR, SZ)], core_to=SZ)),
 sim('977 Žihobce', 480, row(SZ, ZH, ['14:23', '15:40', '17:40'], 17), row(ZH, SZ, ['14:58', '16:41', '18:13'], 24)),
 sim('977 Kašperské Hory', 480, row(KH, SR, '14:05', 18), row(SR, KH, '14:22', 13, lay=1), row(KH, SZ, '15:35', 22), row(SZ, KH, '16:45', [(19, SZ, SO), (15, SO, SR), (13, SR, KH)], core_to=SO)))
CUR = '978'; CE, TU = 'Kašperské Hory, Červená', 'Kašperské Hory, Tuškov'
line(CUR, [KH, 'Rejštejn', CE, TU],
 sim('978', 480, row(KH, CE, '13:00', 6), row(CE, KH, '13:30', 3), row(KH, TU, '14:45', 5), row(TU, KH, '14:57', 8)))
# ------------------------------------------------------------------------------------------------ Klatovy – Chudenice – Koloveč – Staňkov – Holýšov
CUR = '822'; HS, SG = 'Holýšov, železniční stanice', 'Staňkov, železniční stanice'
line(CUR, [KT, CH, 'Koloveč', SG, HS],
 sim('822', 120, row(KT, SG, '14:35', [(18, KT, 'Srbice'), (28, 'Srbice', 'Hlohovčice'), ('+', 'Hlohovčice, rozcestí 0.4', 1), (18, 'Hlohovčice, rozcestí 0.4', SG)], core_to=CH), row(SG, KT, '17:34', 35, core_to=CH)),
 sim('822 Poleň', 120, row(KT, HS, '13:35', 20, core_to=CH), row(HS, KT, '16:09', 29, core_to=CH)))
# ------------------------------------------------------------------------------------------------ the ski bus, MHD Klatovy
CUR = '201'; HJ, GH, SI = 'Hojsova Stráž, rozcestí k železniční stanici', 'Čachrov, Gerlova Huť', 'Železná Ruda, Špičák'
line(CUR, [HJ, SI, ZR, GH], sim('201 Skibus', 120, row(HJ, GH, '15:00', 11), row(GH, HJ, '16:00', [(14, GH, SI), (12, SI, HJ)], core_to=SI)))
CUR = '436001'; LU, LA = 'Klatovy, Luby, u drůbežárny', 'Klatovy, Městské lázně'
line(CUR, [LU, 'Klatovy, náměstí Míru', KT, LA], sim('MHD Klatovy 1', 60, row(LA, LU, '14:31', 1023, core_to=KT, knot=None), row(LU, LA, '13:59', 1024, lay=0, core_to=KT)))
CUR = '436002'; PK = 'Klatovy, Plánická u kruhového objezdu'
line(CUR, [KT, 'Klatovy, náměstí Míru', PK], sim('MHD Klatovy 2', 30, row(KT, PK, '14:07', 1033), row(PK, KT, '14:29', 1034, lay=0)))

UNMOD = {}; EXC = {}; CHECKS = []; STATE = []; F = os.path.join(ROOT, 'authoring', 'texts.py')
exec(open(F, encoding='utf-8').read())     # the texts: TEXT, CHECKS, EXC, UNMOD, STATE
for L, x in LINES.items():
    x['note'], w = TEXT[L]
    for z, y in zip(x['sim'], w): z['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

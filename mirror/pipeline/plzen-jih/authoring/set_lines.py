"""The line designs of the Plzeň-jih sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state. (22 Dec 2026, timetable of Tue 12 Jan 2027)
Plain lines there and back: two rows for one pair of ends, an interval where 4 or more trips run each way 12:00-20:00, the real minutes every 480 where 3 or fewer do; the reasoning is in
method-check-2026-12-22.md, the texts are in texts.py (the numbers of each "why" are worked out from the typed rows), every run-on is in through-links.tsv.
row(from, to, minutes, path) types one row. path = the number of a real trip of the line, or a list of pieces (line, trip, from, to[, minutes the bus stands after it]) joined at their common stops: the road and the
running time come from those real trips. Stops are written as in the timetable (N() expands them), so a renamed stop stops the run. Edit and rerun scripts/run.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json'); N = lambda s: lib.AL(lib.nm(s)); hm = lambda m: '%d:%02d' % (m // 60 % 24, m % 60)
c = json.load(open(P, encoding='utf-8')); LINES = {}; CUR = None
def piece(L, sp, a, b, stand=0):
    """the stops of a real trip from a to b and the minutes to each"""
    t = next(t for t in T[L] if t['sp'] == sp); s = t['stops']; assert a in s and b in s, (L, sp, a, b, s)
    i = s.index(a); j = len(s) - 1 - s[::-1].index(b); assert j > i, (L, sp, a, b)
    m = [x - t['times'][i] for x in t['times'][i:j + 1]]; m[-1] += stand
    return s[i:j + 1], m
def road(path, fr, to):
    path = path if isinstance(path, list) else [(CUR, path, fr, to)]; st, tm = [], [0]
    for p in path:
        s, m = piece(*p); assert not st or s[0] == st[-1], (st[-1], s[0]); tm = tm + [tm[-1] + x for x in m[1:]]; st = st + s[1:] if st else s
    assert st[0] == fr and st[-1] == to, (fr, to, st[0], st[-1]); return st, tm
def row(fr, to, at, path, knot=None, core=None, lay=2, L=None, **k):
    """at = the minutes at fr, or at the stop `knot` on the way (the minute at fr is worked back)"""
    st, tm = road(path, fr, to); at = at.split(); assert len(at) <= 8
    d = dict(fr=N(fr), to=N(to), stops=[N(x) for x in st], rt=tm[-1], lay=lay)
    if knot: d.update(knot=N(knot), knot_at=at, knot_rt=tm[st.index(knot)])
    else: d['at'] = at
    if core: d['core_to'] = N(core)
    if L: d['lines'] = [L]
    d.update(k); return d
def on(L, fr, to, path):
    """the bus runs straight on as line L with its passengers ("pokračuje na lince" in the timetable): the stop where the number changes gets no time"""
    st, tm = road(path, fr, to); return dict(fr=N(fr), to=N(to), stops=[N(x) for x in st], rt=tm[-1], lines=[L], untimed=True, board=True, note=f'numbered {L} from here, the passengers stay on')
def back(fr, to, rt): return dict(fr=N(fr), to=N(to), stops=[N(fr), N(to)], rt=rt, note='empty, no stops on the way', untimed=True, empty=True)
def sim(name, every, *legs): return dict(name=name, every=every, legs=list(legs), why='', window=['12:00', '20:00'])
def line(L, core, *sims): LINES[L] = dict(core=[N(x) for x in core], note='', sim=list(sims))

TH, SL, BO, CE = 'Plzeň,Terminál Hlavní nádraží', 'Plzeň,Slovany', 'Plzeň,Bory', 'Plzeň,Rozcestí Černice'
PZ, PN, BZ, BN, NZ, NM, NS = 'Přeštice,žel.st.', 'Přeštice,nám.', 'Blovice,žel.st.', 'Blovice,nám.', 'Nepomuk,žel.st.', 'Nepomuk,město', 'Nepomuk,ZŠ'
TOWN = ('446', 14, NZ, NM)                                # Nepomuk, railway station - město, 6 minutes: the end of the real 17:45 from Blatná

# ------------------------------------------------------------------------------------------------ Plzeň - Losiná - Chválenice - Blovice / Plánice
CUR = '422'
CH_ = 'Chlum (okres Plzeň-jih)'
line(CUR, [TH, 'Losiná', 'Chválenice,ObÚ', CH_, 'Únětice', BZ, BN],
 sim('422', 60, row(TH, BZ, '15:10', 26), back(BZ, BN, 5), row(BN, TH, '15:40', 19)))

CUR = '432'; PL, NE_, ZK = 'Plánice,nám.', 'Neurazy', 'Chocenice,Kotousov'
line(CUR, [TH, 'Losiná', ZK, 'Žinkovy', NE_, PL, BZ],
 sim('432', 120, row(TH, PL, '15:40', 14, core='Chocenice'), row(PL, TH, '15:08', 11, core='Chocenice')),
 sim('432 Blovice', 120, row(BZ, NE_, '15:25', 10), row(NE_, BZ, '16:25', 15)))

CUR = '462'; SU = 'Sušice,nábřeží'
line(CUR, [TH, 'Losiná', 'Žinkovy', PL, SU],
 sim('462', 480, row(TH, SU, '14:40', 3), row(SU, TH, '19:55', [('462', 2, SU, PL), ('462', 4, PL, TH)], knot=PL)))

CUR = '439'; NB = 'Nebílovy'
line(CUR, [TH, SL, 'Štěnovice,Čižická', 'Losiná', CH_, NB],
 sim('439', 480, row(TH, NB, '13:23 15:00', 5, knot=SL), row(NB, TH, '14:15 15:52', 4, core=SL, lay=1)))

# ------------------------------------------------------------------------------------------------ Plzeň - Štěnovice - Přeštice, Letiny
CUR = '421'; NT, PD, RS = 'Netunice', 'Předenice', 'Řenče,u školy'
line(CUR, [TH, 'Štěnovice,Čižická', 'Čižice', 'Štěnovický Borek', NB, NT, PD, 'Dolní Lukavice', PN, PZ],
 sim('421', 60, row(TH, PZ, '15:30', 30, core=PN), row(PZ, TH, '15:33', 43, core=None)),
 sim('421 Netunice', 120, row(TH, PD, '14:00', 24, core='Štěnovický Borek,Nebílovský Borek'), row(PD, TH, '15:01', 23, core=None)),
 sim('421 + 433', 120, row(TH, NT, '13:00', 20, core='Štěnovický Borek,Nebílovský Borek'), on('433', NT, RS, [('433', 9, NT, RS)]), 
     row(RS, NT, '13:55', [('433', 12, RS, NT)], L='433', lay=1), on('421', NT, TH, [('421', 41, NT, TH)])))

CUR = '431'; LL = 'Letiny,lázně'
line(CUR, [BO, 'Dolní Lukavice', 'Řenče,Vodokrty', RS, LL],
 sim('431', 120, row(BO, LL, '14:20', 12), row(LL, BO, '13:05', 13)),
 sim('431 Osek', 120, row(BO, LL, '15:08', 20), row(LL, BO, '14:05', 15)))

CUR = '433'; PV, LB = 'Řenče,Plevňov', 'Řenče,Libákovice'
line(CUR, [PZ, PN, 'Řenče,Vodokrty', RS, LB, PV, NT],
 sim('433', 90, row(PZ, PV, '13:40', [('433', 7, PZ, LB), ('433', 11, LB, PV)], core=RS), row(PV, PZ, '14:15', 14)))

CUR = '434'; SK, BR, HO = 'Skašov', 'Žinkovy,Březí', 'Horšice'
line(CUR, [PZ, PN, HO, 'Horšice,Vitouň', SK, BR, 'Žinkovy', NM, NZ],
 sim('434', 120, row(PZ, NZ, '14:10', 20, core=SK), row(NZ, PZ, '13:40', 23)),
 sim('434 Březí', 120, row(PZ, BR, '15:10', 26, core=SK), row(BR, PZ, '15:49', 25)),
 sim('434 Vitouň', 480, row(PZ, PZ, '13:34', [('434', 18, PZ, HO, 1), ('434', 21, HO, PN), ('434', 23, PN, PZ)], core=HO)))

CUR = '435'; PE = 'Měčín,Petrovice'
line(CUR, [PZ, PN, 'Lužany', 'Kbel', 'Měčín,náves', PE],
 sim('435', 60, row(PZ, PE, '15:12', 13, lay=1), row(PE, PZ, '15:44', 18, core=PN, lay=1)))

# ------------------------------------------------------------------------------------------------ Blovice
CUR = '436'
line(CUR, [BZ, 'Letiny,Bzí', 'Drahkov', LL, SK],
 sim('436', 120, row(BZ, SK, '13:40', 13), row(SK, BZ, '14:52', 18)),
 sim('436 Letiny', 480, row(BZ, LL, '13:50', 19), row(LL, BZ, '14:05', 22, lay=1)))

CUR = '440'; SPN = 'Starý Plzenec,nádraží'
line(CUR, [SPN, 'Šťáhlavy', 'Nezvěstice', 'Zdemyslice', BZ, SL],
 sim('440', 480, row(SPN, BZ, '14:10', 16), row(BZ, SL, '13:05', 1), back(SL, SPN, 13)))

CUR = '444'
line(CUR, [BZ, 'Chocenice', 'Měcholupy', 'Klášter', NM, NZ], sim('444', 120, row(BZ, NZ, '15:45', 12), row(NZ, BZ, '14:37', 15)))
CUR = '445'; CI = 'Čížkov'
line(CUR, [BZ, 'Blovice,Hradiště', 'Louňová,Kbely', CI], sim('445', 120, row(BZ, CI, '15:42', 18), row(CI, BZ, '14:25', 13)))
CUR = '452'; SM = 'Ždírec,Smederov'
line(CUR, [BZ, 'Blovice,Vlčice', SM], sim('452', 480, row(BZ, SM, '12:56 15:05', 14), row(SM, BZ, '13:15 15:25', 13)))

# ------------------------------------------------------------------------------------------------ Nezvěstice, Spálené Poříčí
CUR = '441'; ZN, SP, MS, NV = 'Nezvěstice,žel.st.', 'Spálené Poříčí', 'Mladý Smolivec', 'Nové Mitrovice'
line(CUR, [ZN, 'Žákava', SP, NV, 'Čížkov,Chynín', MS], sim('441', 120, row(ZN, MS, '15:16', 8, core=NV), row(MS, ZN, '14:21', 11)))
CUR = '443'
line(CUR, [ZN, 'Milínov', SP, NV], sim('443', 120, row(ZN, NV, '15:33', 20, core=SP), row(NV, ZN, '16:07', 23, core=SP)))
CUR = '442'; PO = 'Nezvěstice,pož.zbroj.'
line(CUR, [PO, 'Šťáhlavy,Šťáhlavice', 'Nezbavětice', 'Chválenice,ObÚ', ZN], sim('442', 480, row(PO, PO, '13:55', [('442', 2, PO, ZN), ('443', 14, ZN, PO)], core=ZN)))
CUR = '523'; ST = 'Šťáhlavy,Šťáhlavice'
line(CUR, [SL, 'Starý Plzenec,Sedlec', 'Šťáhlavy,u hřbitova', ST], sim('523 Šťáhlavice', 120, row(SL, ST, '13:25', 15), row(ST, SL, '14:05', 22)))

# ------------------------------------------------------------------------------------------------ Nepomuk
CUR = '446'; KA, LN, BT = 'Kasejovice,nám.', 'Lnáře,střed', 'Blatná,žel.st.'
line(CUR, [NM, NZ, KA, LN, BT],
 sim('446 + 451', 480, row(NM, LN, '13:00', 5), row(LN, KA, '14:10', 10), on('451', KA, NS, [('451', 4, KA, NS)]), row(NS, LN, '14:54', 7), row(LN, KA, '15:26', 12), on('451', KA, NM, [('451', 6, KA, NZ), TOWN])),
 sim('446 Blatná', 480, row(NM, BT, '16:35 18:52', [('446', 5, NM, NZ), ('446', 9, NZ, BT)], knot=NZ), row(BT, NM, '12:45 17:45', 14, core=NZ)))
CUR = '448'
line(CUR, [NZ, NM, 'Neurazy,Soběsuky', NE_, PL], sim('448', 90, row(NZ, PL, '12:55', 5, core=NE_), row(PL, NZ, '15:10', 10, core=NM)))
CUR = '449'; CK, RE, CZ = 'Kasejovice,Chloumek', 'Kasejovice,Řesanice', 'Chanovice,závod'
line(CUR, [KA, CK, 'Hradiště (okres Plzeň-jih)', RE, CZ],
 sim('449', 480, row(KA, KA, '13:30 15:30 16:53', [('449', 14, KA, CK, 2), ('449', 13, CK, KA, 1), ('449', 11, KA, RE, 1), ('449', 18, RE, KA)], core=RE)),
 sim('449 Chanovice', 480, row(KA, CZ, '14:41', 15), row(CZ, KA, '15:55', 12)))
CUR = '454'; KD = 'Kasejovice,Kladrubce'
MH = 'Mohelnice'
line(CUR, [NM, NZ, 'Čmelíny', MH, KD],
 sim('454', 480, row(NM, KD, '13:37', 6), row(KD, NZ, '14:20', 7), row(NZ, NZ, '15:50', [('454', 8, NZ, MH, 1), ('454', 9, MH, NZ)], core=MH), row(NZ, KD, '16:35', 10), back(KD, NM, 24)))
CUR = '455'; PK = 'Polánka'
line(CUR, [NZ, NS, 'Kramolín', 'Myslív', PK], sim('455', 480, row(NZ, PK, '12:55 15:00 16:55', 12), row(PK, NZ, '11:30 13:30 15:35', 9, lay=1)))
CUR = '456'; CH = 'Chlumy'
line(CUR, [NZ, NM, 'Mileč', 'Nekvasovy', CH], sim('456', 480, row(NZ, CH, '14:05 15:00', 9), row(CH, NZ, '14:41 15:31', 8, lay=1)))
CUR = '458'; SR = 'Srby,točna u kapličky'
line(CUR, [NM, NZ, 'Vrčeň', SR], sim('458', 480, row(NM, SR, '13:04 15:18', 6, knot=NZ), row(SR, NM, '13:16 15:30', [('458', 5, SR, NZ), TOWN], core=NZ, lay=1)))
CUR = '460'
line(CUR, [NM, NZ, CI, 'Mladý Smolivec,Dožice,na točně', MS, KA], sim('460', 120, row(NM, KA, '13:50', 15, core=MS), row(KA, NM, '14:50', [('460', 16, KA, NZ), TOWN], core=NZ)))

# ------------------------------------------------------------------------------------------------ Stod, Holýšov
CUR = '550'; SZ, SO, HZ, HB = 'Stod,žel.st.', 'Stod', 'Holýšov,žel.st.', 'Holýšov,u Obuvi'
line(CUR, [SZ, SO, HB, HZ], sim('550', 480, row(SZ, HZ, '15:05 17:01', 1), row(HZ, SZ, '16:50 17:45', [('841', 13, HZ, HB), ('550', 4, HB, SZ)], knot=HB)))
CUR = '551'; BK, MK = 'Buková', 'Merklín'
line(CUR, [SZ, SO, 'Líšina', 'Zemětice', MK, BK], sim('551', 60, row(SZ, BK, '15:55', 13, core=MK), row(BK, SZ, '15:35', 18, core=SO)))
CUR = '552'; HD = 'Honezovice,Hradišťany'
line(CUR, [SZ, 'Ves Touškov', 'Honezovice', HD], sim('552', 480, row(SZ, HD, '11:55 13:55 15:55 17:55', 7, core='Honezovice'), row(HD, SZ, '12:42 14:16 16:42 18:16', 12, core='Stod,Nádražní')))
CUR = '553'; HH, LO, KS = 'Heřmanova Huť', 'Lochousice', 'Kostelec'
line(CUR, [SZ, 'Přehýšov', HH, LO, KS],
 sim('553', 480, row(SZ, HH, '14:04', 9), row(HH, SZ, '14:25', 12), row(SZ, HH, '15:20', 11), row(HH, HH, '16:00', [('553', 16, HH, LO, 2), ('553', 3, LO, HH)], core=LO), back(HH, SZ, 19)),
 sim('553 Kostelec', 480, row(SZ, KS, '13:14', 7), row(KS, SZ, '14:10', 14)))
CUR = '554'; TY = 'Chotěšov,Týnec'
LZ, HK = 'Chotěšov,Losina', 'Chotěšov,Hoříkovice'
line(CUR, [SZ, 'Chotěšov,žel.st.', TY, LZ, HK], sim('554', 480, row(SZ, LZ, '14:55', [('554', 5, SZ, 'Stod,Nádražní'), ('554', 1, 'Stod,Nádražní', LZ)]), row(LZ, SZ, '15:07', 2, lay=1),
     row(SZ, HK, '15:37', [('554', 5, SZ, 'Stod,Nádražní'), ('554', 3, 'Stod,Nádražní', HK)]), row(HK, SZ, '15:48', 4, lay=1)))
CUR = '555'; HN = 'Honezovice'
line(CUR, [SZ, 'Střelice', 'Lisov', HN], sim('555', 480, row(SZ, HN, '13:20 14:55', 5), row(HN, SZ, '13:38 15:15', 6, lay=1)))
CUR = '841'; CV = 'Černovice'
line(CUR, [HZ, 'Kvíčovice,I', 'Všekary', 'Čečovice', 'Bukovec', CV],
 sim('841', 120, row(HZ, CV, '14:02', 13, core='Všekary'), row(CV, HZ, '14:38', 22, core='Všekary'), row(HZ, CV, '15:05', [('841', 35, HZ, 'Čečovice'), ('841', 31, 'Čečovice', CV)], core='Všekary'), row(CV, HZ, '15:31', 18, core='Všekary')))
CUR = '843'; KN = 'Holýšov,Kasárenská'
line(CUR, [HZ, 'Holýšov,škola', KN], sim('843', 480, row(HZ, HZ, '13:22 15:25', [('841', 13, HZ, 'Holýšov,škola'), ('843', 3, 'Holýšov,škola', HZ)], core=KN)))

# ------------------------------------------------------------------------------------------------ Dobřany, Merklín, Přeštice
CUR = '561'; DC = 'Dobřany,u čerp.st.'
line(CUR, [BO, 'Dobřany,Šlovice', DC, 'Chlumčany,záv.', 'Dnešice', 'Soběkury', MK],
 sim('561', 120, row(BO, MK, '14:15', 28, core='Dnešice'), row(MK, BO, '15:05', [('561', 25, MK, 'Oplot,rozc.1.8'), ('561', 21, 'Oplot,rozc.1.8', 'Dnešice'), ('561', 29, 'Dnešice', BO)], core='Dnešice')),
 sim('561 léčebna', 120, row(BO, MK, '15:15', 24, core='Dnešice'), row(MK, BO, '16:07', 27, core='Dnešice')),
 sim('561 + 566', 480, row(BO, DC, '13:45 14:50 15:45', 42), row(DC, BO, '14:03 15:03 16:03', [('566', 7, DC, BO)], L='566', lay=1)))
CUR = '562'; OP, CN = 'Oplot', 'Chlumčany,nám.'
line(CUR, [BO, 'Dobřany,Šlovice', CN, 'Dnešice', OP], sim('562', 120, row(BO, OP, '15:15', 12), row(OP, BO, '16:12', [('562', 13, OP, CN), ('562', 7, CN, BO)], core='Dobřany,Šlovice')))
CUR = '563'; VB, DZ = 'Vstiš,Bayer důl', 'Dobřany,žel.st.'
line(CUR, [DZ, DC, VB], sim('563', 60, row(DZ, VB, '15:08', 12), row(VB, DZ, '15:45', 17)))
CUR = '564'; CD = 'Chlumčany,Dobřanská'
line(CUR, [SZ, 'Chotěšov,u hřbitova', DC, CD, DZ], sim('564', 60, row(SZ, CD, '15:10', 13, core=DC), row(CD, SZ, '15:40', 12, core=None)))
CUR = '565'
line(CUR, [PN, 'Horní Lukavice', DC], sim('565', 480, row(PN, DC, '13:30 14:35 15:50 16:30', 1), row(DC, PN, '13:50 15:10 16:10 16:50', 6)))
CUR = '571'; CT = 'Dnešice,Černotín'
line(CUR, [PN, 'Oplot', 'Dnešice', 'Přestavlky', CT], sim('571', 120, row(PZ, CT, '14:07', 11), row(CT, PN, '14:42', 16, lay=1), row(PN, CT, '15:10', 9), row(CT, PN, '15:35', 12), back(PN, PZ, 3)))
CUR = '572'; UJ = 'Ptenín,Újezdec'
line(CUR, [PZ, 'Přeštice,Skočice', 'Soběkury', MK, UJ], sim('572', 90, row(PZ, UJ, '12:45', 13), row(UJ, PZ, '13:20', 12)))
CUR = '573'; BV = 'Biřkov,vodní nádrž'
line(CUR, [PZ, 'Přeštice,Skočice', 'Roupov', 'Otěšice', BV], sim('573', 90, row(PZ, BV, '13:38', 5, core='Bolkov'), row(BV, PZ, '14:05', 8, core=PN)))
CUR = '575'; DL, NE = 'Lužany,Dlouhá Louka', 'Nezdice'
line(CUR, [PZ, 'Lužany,obecní úřad', DL, NE], sim('575', 480, row(PZ, NE, '13:35', 3), row(NE, PZ, '13:57', 4, lay=1), row(PZ, DL, '15:40', 5), row(DL, PZ, '15:52', 6, lay=1)))

def need(P, legs):
    """the buses of a line, as 05_schedule counts them (one bus followed round the typed departures)"""
    rows = [dict(every=1, real=[0]) if g.get('untimed') else dict(every=P, real=reals(g, P)) for g in legs]; lay = [0 if g.get('untimed') else g['lay'] for g in legs]
    if len({g['fr'] for g in legs}) == len(legs):
        tl = [(g['fr'], g['to'], [(r + legs[i - 1]['rt']) % P for r in reals(legs[i - 1], P)] if g.get('untimed') else reals(g, P), g['rt'], lay[(i + 1) % len(legs)]) for i, g in enumerate(legs)]
        try: return lib.buslib.slot_need(P, tl)[0]
        except ValueError: pass
    return lib.pattern_need(rows, [g['rt'] for g in legs], lay, 960)[0]
def reals(g, P): return sorted({(lib.tmin(x) - g.get('knot_rt', 0)) % P for x in g.get('knot_at', g.get('at', []))})
def short(s): return s.replace(', železniční stanice', ', railway station')
def say(g, P):
    r = reals(g, P); t = [m for m in range(720, 1200) if m % P in r]; j = lambda x: x[0] if len(x) == 1 else ', '.join(x[:-1]) + ' and ' + x[-1]
    if P == 60: return ':%02d' % r[0]
    if P == 120: return ':%02d in %s hours' % (r[0] % 60, 'odd' if r[0] >= 60 else 'even')
    return j([hm(m) for m in t])
def why(s, via, tail):
    """the card sentence of a Simutrans line: interval, buses, ends, minutes and running times from the typed rows; via and tail are written by hand"""
    P, G = s['every'], s['legs']; n = need(P, G); via = list(via) + [''] * len(G); out = []; pair = len([g for g in G if not g.get('untimed')]) == 2 and len(G) == 2
    for i, g in enumerate(G):
        v = f' {via[i]}' if via[i] else ''; m = f"{g['rt']} minutes"
        if g.get('empty'): out[-1] += f", then empty to {short(g['to'])}, {m}"
        elif g.get('untimed'): out[-1] += f", straight on as {g['lines'][0]}{v} to {short(g['to'])}, {m}"
        elif g['fr'] == g['to']: out.append(f"{short(g['fr'])} {say(g, P)}{v}, {m} for the round")
        else: out.append(f"{short(g['fr'])} {say(g, P)}{' as ' + g['lines'][0] if g.get('lines') else ''}{v}" + (f" back, {m}" if pair and i else f" to {short(g['to'])}, {m}"))
    return f"Every {P}, {n} bus{'es' if n > 1 else ''}: " + '; '.join(out) + '.' + (' ' + tail if tail else '')
exec(open(os.path.join(ROOT, 'authoring', 'texts.py'), encoding='utf-8').read())     # NOTE {line: note}, VIA {Simutrans line: (roads of its rows, one more sentence)}, CHECKS, EXC, UNMOD, STATE
names = [s['name'] for x in LINES.values() for s in x['sim']]; assert len(names) == len(set(names)) and set(VIA) <= set(names) and set(NOTE) == set(LINES), (set(VIA) - set(names), set(NOTE) ^ set(LINES))
for L, x in LINES.items():
    x['note'] = NOTE[L]
    for s in x['sim']: s['why'] = why(s, *VIA.get(s['name'], ((), '')))
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

"""The line designs of the Strakonicko page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand for the timetable of Tue 12 Jan 2027; the reasoning is in method-check.md, the run-ons in through-links.tsv, the texts in texts.py.
row() types one row: its road is one real trip (path = its first departure, or its number), or real trips joined end to end (path = [(line, trip, from, to), ...]). Stop names are exact, so a renamed stop stops the run.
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
    """the stops of a real trip from a to b and the minutes to each (first call at a, last call at b); sp = the trip's number, or its first departure 'H:MM' """
    hit = [t for t in T[L] if t['sp'] == sp or isinstance(sp, str) and hm(t['dep']) == sp and a in t['S'] and b in t['S'][t['S'].index(a) + 1:]]; assert len(hit) == 1, (L, sp, len(hit)); t = hit[0]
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
AN, VO, CI, VY = 'Strakonice, autobusové nádraží', 'Vodňany, autobusové nádraží', 'Číčenice, železniční stanice', 'Volyně, náměstí'
BL, BP, BV, CH = 'Blatná, železniční stanice', 'Blatná, Palackého', 'Bavorov, náměstí', 'Cehnice'

# ------------------------------------------------------------------------------------------------ Volyně, Vimperk, Čestice, Vacov
CUR = '715'
line(CUR, [AN, 'Strunkovice nad Volyňkou', VY], sim('715', 60, row(AN, VY, '14:35', '14:35'), row(VY, AN, '14:10', '14:10')))
CUR = '710'; VI = 'Vimperk, autobusové nádraží'
line(CUR, [AN, VY, 'Čkyně, autobusové nádraží', VI], sim('710', 120, row(AN, VI, '14:15', '5:35'), row(VI, AN, '15:10', '17:05')))
CUR = '709'; PR = 'Předslavice'
line(CUR, [AN, 'Hoštice [ST]', VY, 'Litochovice', PR], sim('709', 480, row(AN, PR, ['14:40', '16:40', '19:40'], '14:40'), row(PR, AN, ['12:40', '13:40', '15:40'], '15:40', core_to=VY)))
CUR = '725'; VA = 'Vacov, autobusová stanice'
line(CUR, [AN, 'Němětice', 'Čestice', 'Dřešín', VA],
 sim('725', 120, row(AN, VA, '15:15', '13:15', core_to='Čestice'), row(VA, AN, '14:20', '14:25')),
 sim('725 Drážov', 120, row(AN, VA, '14:30', '14:30', via=['Drážov']), row(VA, AN, '15:20', '17:20', via=['Drážov'])))
CUR = '719'; CE = 'Čestice'
line(CUR, [VY, 'Vacovice', CE], sim('719', 480, row(VY, CE, ['12:10', '14:15', '16:02', '17:35'], '14:15'), row(CE, VY, ['13:00', '14:55', '16:55', '18:45'], '14:55')))
CUR = '723'; LH = 'Nová Ves, Lhota pod Kůstrým'
line(CUR, [CE, 'Hoslovice', LH], sim('723', 160, row(CE, LH, '15:05', '15:05'), row(LH, CE, '15:35', '15:35')))

# ------------------------------------------------------------------------------------------------ Němčice, Kraselov, Katovice, Volenice, Horažďovice
CUR = '727'; NE = 'Němčice [ST]'
line(CUR, [AN, 'Sousedovice', NE], sim('727', 90, row(AN, NE, '13:30', '14:35', core_to='Sousedovice'), row(NE, AN, '12:55', '12:55')))
CUR = '728'; HO = 'Hoslovice, Hodějov'
line(CUR, [AN, 'Katovice, Liboč', 'Kraselov', HO], sim('728', 480, row(AN, HO, ['12:00', '14:45', '16:25', '17:59'], '14:45'), row(HO, AN, ['12:52', '15:40', '17:17', '19:00'], '15:40')))
CUR = '729'; MN = 'Mnichov [ST]'
line(CUR, [AN, 'Katovice, škola', MN], sim('729', 480, row(AN, MN, ['12:52', '14:35', '16:46'], '14:35'), row(MN, AN, ['13:17', '15:11', '17:39'], '4:55', lay=1, core_to='Katovice')))
CUR = '954'; SB, VL, KS = 'Soběšice', 'Volenice', 'Katovice, škola'
line(CUR, [AN, KS, VL, SB],
 sim('954', 480, row(AN, SB, ['13:50', '14:45', '16:40', '18:30', '19:45'], '16:40'), row(SB, AN, ['12:45', '14:51', '15:51', '17:35', '19:30'], '14:51')),
 sim('954 Katovice', 480, row(VL, KS, '12:51', '12:51'), row(KS, VL, '13:27', '7:02')))
CUR = '731'; ZV = 'Zvotoky'
line(CUR, [VL, ZV], sim('731', 480, row(VL, ZV, ['12:18', '14:25', '15:27', '17:10', '19:00'], '14:25'), row(ZV, VL, ['12:32', '14:55', '15:50', '17:35', '19:30'], '14:55', lay=1)))
CUR = '732'; ST = 'Strašice'
line(CUR, [VL, 'Krejnice', ST], sim('732', 480, row(VL, ST, ['12:18', '14:25', '15:25', '17:10', '19:00'], '14:25'), row(ST, VL, ['12:43', '14:50', '15:50', '17:30', '19:30'], '14:50')))
CUR = '955'; HZ, SE, SH = 'Horažďovice, železniční stanice', 'Střelské Hoštice, Sedlo', 'Střelské Hoštice'
line(CUR, [AN, KS, SH, HZ, SE],
 sim('955', 60, row(AN, HZ, '15:10', '15:10'), row(HZ, AN, '14:20', '14:20')),
 sim('955 Sedlo', 480, row(AN, SE, ['12:40', '14:45', '16:45'], '14:45'), row(SE, AN, ['13:07', '15:45', '17:40'], '15:45', lay=1)))

# ------------------------------------------------------------------------------------------------ Blatná: Třebohostice, Doubravice, Radomyšl, Sedlice, Kadov, Lnáře
CUR = '735'; TR = 'Třebohostice'
line(CUR, [AN, 'Chrášťovice', TR, 'Mečichov', 'Záboří [ST]', BL],
 sim('735', 120, row(AN, BL, '14:33', '14:41', core_to=TR), row(BL, AN, '13:27', '13:35')),
 sim('735 Leskovice', 120, row(AN, BL, '13:33', [(CUR, '13:33', AN, TR), (CUR, '14:41', TR, BL)], core_to=TR), row(BL, AN, '14:33', '15:40')))
CUR = '737'
line(CUR, [AN, TR, 'Doubravice', BL], sim('737', 60, row(AN, BL, '14:45', '14:45'), row(BL, AN, '14:40', '14:40')))
CUR = '740'; SA = 'Blatná, Sádlov'
line(CUR, [AN, 'Radomyšl, nákupní středisko', 'Sedlice, náměstí', BL, SA],
 sim('740', 120, row(AN, BL, '13:45', '13:45'), row(BL, AN, '14:45', '12:45')),
 sim('740 Rojice', 120, row(AN, BL, '14:45', '14:35'), row(BL, AN, '15:45', '15:45')),
 sim('740 Sádlov', 480, row(AN, SA, '12:55', '12:55'), row(SA, AN, '14:15', '14:15')))
CUR = '742'; RA = 'Radomyšl, nákupní středisko'
line(CUR, [AN, 'Rovná [ST]', 'Osek [ST]', RA], sim('742', 160, row(AN, RA, '17:30', '15:00'), row(RA, AN, '15:40', '15:40')))
CUR = '761'; SK, SN, MI = 'Sedlice, škola', 'Sedlice, náměstí', 'Mirotice'
line(CUR, [BL, 'Škvořetice', 'Lom', SN, SK, MI],
 sim('761', 480, row(BL, SK, ['12:13', '14:35', '17:05'], [(CUR, '14:35', BL, SN), (CUR, '6:23', SN, SK)], core_to=SN), row(SK, BL, ['13:05', '15:20', '18:05'], '13:05')),
 sim('761 Mirotice', 480, row(SN, BL, '12:05', '12:05'), back(BL, SN, 20), row(SN, MI, '14:00', '6:00'), row(MI, SN, '14:23', '6:23')))
CUR = '766'; UZ = 'Uzeničky'
line(CUR, [BL, 'Chobot', UZ], sim('766', 480, row(BL, UZ, ['14:25', '16:15'], '14:25'), row(UZ, BL, ['14:55', '16:45'], '14:55')))
CUR = '768'; BU = 'Buzice'
line(CUR, [BL, BU], sim('768', 480, row(BL, BU, ['13:15', '14:20', '16:20'], '14:20'), row(BU, BL, ['13:30', '14:32', '16:32'], '14:30')))
CUR = '958'
line(CUR, [BL, 'Kadov [ST]', 'Svéradice', HZ], sim('958', 480, row(BL, HZ, ['12:03', '15:02', '17:05'], '15:02', core_to='Svéradice'), row(HZ, BL, ['12:47', '15:50', '18:10'], '15:50')))
CUR = '959'; MS, RD = 'Mladý Smolivec', 'Mladý Smolivec, Radošice'
line(CUR, [BP, 'Lnáře, střed', 'Předmíř', MS, RD],
 sim('959', 480, row(BP, MS, ['13:45', '15:40', '17:20', '19:00'], '13:45', core_to='Předmíř'), row(MS, BP, ['12:18', '14:30', '16:23', '18:18'], '14:30')),
 sim('959 Radošice', 480, row(BP, RD, ['11:58', '15:10'], '15:10'), row(RD, BP, ['12:51', '16:25'], '16:25')))

# ------------------------------------------------------------------------------------------------ Štěkeň, Písek
CUR = '747'; ML, SM = 'Čejetice, Mladějovice', 'Štěkeň, náměstí'
line(CUR, [AN, SM, 'Čejetice, železniční stanice', ML], sim('747', 60, row(AN, ML, '14:20', '14:20'), row(ML, AN, '16:15', '16:15')))
CUR = '745'; PI = 'Písek, autobusové nádraží'
line(CUR, [AN, SM, PI], sim('745', 480, row(AN, PI, '12:55', '12:55'), row(PI, AN, '14:05', '14:05')))
CUR = '749'; MO = 'Strakonice, Modlešovice'
line(CUR, [AN, MO, SM], sim('749', 480, row(AN, SM, ['13:10', '15:48', '16:50'], '15:48'), row(SM, AN, ['13:35', '16:10', '17:10'], '16:10')))

# ------------------------------------------------------------------------------------------------ Vodňany, Cehnice, Bavorov
CUR = '705'
line(CUR, [AN, CH, 'Krašlovice', VO, CI], sim('705', 60, row(AN, CI, '13:35', '13:35'), row(CI, AN, '13:40', '19:40')))     # back on the road of the 19:40: by the school and by Volyňská, 43 minutes as the 12:35, 13:40 and 14:35
CUR = '706'
line(CUR, [AN, 'Miloňovice', 'Paračov', BV], sim('706', 480, row(AN, BV, ['14:55', '18:20'], '14:55'), row(BV, AN, ['12:15', '16:15'], '16:15')))
CUR = '707'
line(CUR, [AN, 'Miloňovice', 'Paračov', CH], sim('707', 480, row(AN, CH, ['12:20', '14:20', '16:20'], '14:20'), row(CH, AN, ['13:10', '15:08', '19:33'], '15:08')))
CUR = '750'; CB = 'České Budějovice, autobusové nádraží'
line(CUR, [VO, 'Malovice', 'Sedlec, obec', CB], sim('750', 60, row(VO, CB, '14:20', '14:20'), row(CB, VO, '14:35', '14:35')))
CUR = '752'; PT = 'Prachatice, autobusové nádraží'
line(CUR, [VO, BV, 'Strunkovice nad Blanicí', PT], sim('752', 480, row(VO, PT, ['12:15', '14:35', '17:15'], '14:35'), row(PT, VO, ['13:20', '15:20', '18:00'], '15:20')))
CUR = '753'
line(CUR, [VO, BV, 'Bílsko', CH],
 sim('753', 480, row(VO, CH, ['12:30', '14:30', '16:25'], '14:30', core_to=BV), row(CH, VO, ['13:25', '15:25', '17:20'], '15:25', core_to=BV)),
 sim('753 Radějovice', 480, row(VO, CH, ['13:15', '15:25', '18:20'], [(CUR, '13:15', VO, BV), (CUR, '18:20', BV, CH)], core_to=BV), row(CH, VO, ['12:25', '14:25', '16:50'], [(CUR, '16:50', CH, BV), (CUR, '13:36', BV, VO)], core_to=BV)))
CUR = '758'; NT = 'Netolice, náměstí'
line(CUR, [CI, VO, 'Chelčice', 'Truskovice', NT], sim('758', 480, row(CI, NT, ['12:50', '14:50', '16:03', '18:03'], '12:50'), row(NT, CI, ['13:30', '15:25', '17:25', '18:35'], [(CUR, '13:30', NT, VO), (CUR, '17:25', VO, CI)], core_to='Truskovice')))

# ------------------------------------------------------------------------------------------------ the town lines of Strakonice
SD, KT = 'Strakonice, Starý Dražejov', 'Katovice, U Trčků'
CUR = '385081'
line(CUR, [AN, 'Strakonice, Sídliště', SD],
 sim('MHD Strakonice 81', 120, row(AN, SD, '14:40', '14:37'), row(SD, AN, '15:12', '15:12'), row(AN, SD, '13:55', [('385082', '17:55', AN, SD)], lines=['385081', '385082']), row(SD, AN, '14:20', '14:10')))
CUR = '385082'
line(CUR, [MO, AN, 'Strakonice, Sídliště', SD],
 sim('MHD Strakonice 82 + 85', 240, row(SD, MO, '15:55', '15:55'), row(MO, SD, '16:55', '9:00'), row(SD, MO, '13:50', [('385085', '14:00', SD, MO)], lines=['385085']), row(MO, SD, '15:05', [('385085', '19:05', MO, SD)], lines=['385085'])))
CUR = '385083'
line(CUR, [AN, 'Strakonice, Střela', KS, KT],
 sim('MHD Strakonice 83 + 84', 480, row(AN, KT, ['12:35', '14:45', '16:35'], '14:45'), row(KT, AN, ['13:00', '15:20', '17:00'], '15:20'), row(AN, AN, ['14:20', '16:02', '18:00'], [('385084', '14:20', AN, AN)], lines=['385084'])))
CUR = '385084'
line(CUR, [AN, 'Strakonice, Raisova'])                       # typed on the card of 385083
CUR = '385085'
line(CUR, [AN, 'Strakonice, Nemocnice', SD])                 # typed on the card of 385082

TX = os.path.join(ROOT, 'authoring', 'texts.py'); TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())     # notes, whys, checks
for L, x in LINES.items():
    if L not in TEXT: print('no text yet:', L); continue
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

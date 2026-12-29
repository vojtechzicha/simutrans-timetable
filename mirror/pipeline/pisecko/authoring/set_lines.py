"""The line designs of the Písecko page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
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
PI, PZ, SN = 'Písek, autobusové nádraží', 'Písek [PI], železniční stanice', 'Písek, Dobešice, SNOP'
MI, MR, BP = 'Milevsko, autobusové stanoviště', 'Mirovice, náměstí', 'Bernartice [PI], náměstí'
VO, PN, PS, BL, SD, DN = 'Vodňany, autobusové nádraží', 'Protivín, náměstí', 'Protivín, železniční stanice', 'Blatná, železniční stanice', 'Písek, Sedláčkova', 'Dolní Novosedly, rozcestí'
MY, BA, ZV, KO, AL_, TV = 'Protivín, Myšenec, rozcestí', 'Bavorov, náměstí', 'Zvíkovské Podhradí', 'Kostelec nad Vltavou, U rybníka', 'Albrechtice nad Vltavou', 'Týn nad Vltavou, autobusové nádraží'

# ------------------------------------------------------------------------------------------------ Písek – Protivín – Vodňany – České Budějovice
CUR = '805'
line(CUR, [SN, PI, MY, PN, VO],
 sim('805', 120, row(SN, VO, '14:02', 21, core_to=MY), row(VO, SN, '12:45', 18, core_to=PI)),
 sim('805 Maletice', 120, row(PI, VO, '15:01', 23), row(VO, PI, '15:45', 26, lay=2)))
CUR = '899'; CB = 'České Budějovice, autobusové nádraží'
line(CUR, [PI, PN, VO, CB], sim('899', 240, row(PI, CB, '6:20', 1), row(CB, PI, '16:20', 4)))
CUR = '871'; MD = 'Protivín, Milenovice'; OUT_CH = ['Protivín, Chvaletice', 'Protivín, Krč']
line(CUR, [PS, PN, VO, 'Číčenice', MD],
 sim('871', 120, row(PS, PS, '14:05', 7, order=OUT_CH), row(PS, PS, '15:00', 8, order=OUT_CH[::-1])),
 sim('871 Milenovice', 480, row(PS, PS, '12:05', 24, order=OUT_CH[::-1]), row(PS, PS, '13:46', [('871', 26, PS, PN), ('871', 23, PN, MD, 6), ('871', 22, MD, PS)], via=[MD]), row(PS, VO, '14:10', 26), back(VO, PS, 16)))
CUR = '807'
line(CUR, [PI, 'Putim', 'Ražice', PN, BA],
 sim('807', 480, row(PI, PN, ['13:29', '15:00'], 9), row(PN, PI, ['14:10', '15:45'], 10)),
 sim('807 Bavorov', 480, row(PI, BA, ['11:30', '16:40'], 11), row(BA, PI, ['12:37', '17:45'], 8)))
CUR = '828'
line(CUR, [SN, PI, MY, 'Paseky', AL_],
 sim('828', 120, row(PI, AL_, '13:25', 9), row(AL_, PI, '14:30', 16)),
 sim('828 SNOP', 480, row(SN, AL_, '14:12', 11, core_to=PI), row(AL_, PI, '15:10', 14), row(PI, AL_, '15:47', 9), row(AL_, SN, '13:03', 10)))

# ------------------------------------------------------------------------------------------------ Písek – Štěkeň, Strakonice, Drhovle, Blatná
CUR = '808'; ST = 'Štěkeň, náměstí'
line(CUR, [PI, 'Kestřany, obecní úřad', ST], sim('808', 60, row(PI, ST, '13:10', 9), row(ST, PI, '14:40', 12)))
CUR = '810'; SR, OD, MN, VN = 'Strakonice, autobusové nádraží', 'Dobev, Oldřichov', 'Dobev, Malé Nepodřice', 'Dobev, Velké Nepodřice, rozcestí'
line(CUR, [PI, VN, SR],
 sim('810', 80, row(PI, SR, '13:35', 21, via=[MN]), row(SR, PI, '13:19', 20, via=[MN])),
 sim('810 Oldřichov', 120, row(PI, SR, '13:10', 13, via=[OD]), row(SR, PI, '16:14', 32, via=[OD])))
CUR = '813'
line(CUR, [PI, 'Drhovle', 'Předotice'], sim('813', 480, row(PI, PI, ['14:05', '16:00'], 4)))
CUR = '815'
line(CUR, [PI, SN, 'Sedlice, náměstí', BL], sim('815', 60, row(PI, BL, '14:05', 13), row(BL, PI, '13:00', 14)))

# ------------------------------------------------------------------------------------------------ Písek – Mirotice, Orlík, Zvíkov
CUR = '816'; CN = 'Čimelice, náměstí'; STS = 'Čížová, Zlivice, STS'
line(CUR, [PI, 'Čížová, škola', 'Mirotice', CN, MR],
 sim('816', 90, row(PI, MR, '12:15', 13), row(MR, PI, '13:25', [('816', 20, MR, STS), ('816', 16, STS, PI)])))
CUR = '817'; ZL, PR = 'Čížová, Zlivice', 'Písek, Pražská'
line(CUR, [PI, 'Písek, Pražská', 'Vráž, Stará Vráž', 'Varvažov', 'Orlík nad Vltavou, zámek', KO, ZL],
 sim('817', 480, row(PI, KO, '14:00', 7), row(KO, PI, '15:45', 14), row(PI, KO, '17:30', 11), row(KO, PI, '12:40', 10)),
 sim('817 Zlivice', 480, row(PI, ZL, '14:15', 9), row(ZL, PI, '14:46', 12), row(PI, KO, '15:15', 11), row(KO, PI, '17:00', [('817', 8, KO, PR), ('817', 10, PR, PI)])))
CUR = '818'; KH = 'Záhoří, Kašina hora'; DZ = 'Záhoří, Dolní Záhoří'
line(CUR, [PZ, PI, DZ, ZV],
 sim('818', 120, row(PZ, ZV, '13:22', 9), row(ZV, PZ, '14:05', 10)),
 sim('818 Vojníkov', 480, row(PI, PI, '6:35', [('818', 3, PI, KH, 45), ('818', 4, KH, PI)])))

# ------------------------------------------------------------------------------------------------ Písek – Bernartice – Milevsko, Týn nad Vltavou
CUR = '820'; PO = 'Podolí I, rozcestí 0.3'
line(CUR, [PI, DN, PO, BP, MI],
 sim('820', 60, row(PI, MI, '15:05', 21), row(MI, PI, '14:22', 26)),
 sim('820 + 866', 480, row(BP, PO, '13:00', [('866', 7, BP, PO, 30)], lines=['866']), on('820', PO, PI, 16), row(PI, PO, '14:40', 19), on('866', PO, BP, [('866', 8, PO, BP)])))
CUR = '866'
line(CUR, [BP, 'Slabčice', PO], sim('866', 480, row(BP, PO, ['15:13', '17:16'], 11, lay=1), row(PO, BP, ['16:50', '17:45'], 10)))
CUR = '825'; UJ = 'Albrechtice nad Vltavou, Újezd'
line(CUR, [PI, DN, 'Kluky', AL_, 'Všemyslice, Neznašov', TV],
 sim('825', 80, row(PI, TV, '12:40', 11, core_to=AL_), row(TV, PI, '12:35', 16)),
 sim('825 Újezd', 480, row(AL_, TV, '7:13', 7, via=[UJ]), row(TV, AL_, '9:15', 10, via=[UJ])))

# ------------------------------------------------------------------------------------------------ Milevsko
CUR = '840'; ET = 'Temelín, ETE autobusová stanice'
line(CUR, [MI, BP, TV, ET], sim('840', 120, row(MI, ET, '13:40', [('840', 9, MI, TV), ('840', 3, TV, ET)], core_to=TV), row(ET, MI, '13:25', 8)))
CUR = '841'
line(CUR, [MI, 'Jetětice', PO, BP],
 sim('841', 480, row(MI, BP, '13:35', 5), row(BP, MI, '14:15', 6, lay=1)),
 sim('841 Podolí', 480, row(MI, PO, '16:07', 7), row(PO, MI, '15:35', 8)))
CUR = '842'; CK = 'Čimelice, u kostela'
line(CUR, [MI, 'Květov', ZV, 'Mirotice', CK],
 sim('842', 480, row(MI, CK, ['15:12', '17:12'], 9), row(CK, MI, ['16:10', '12:35'], 10)),
 sim('842 Zvíkov', 480, row(MI, ZV, '13:33', 7), row(ZV, MI, '14:05', 8)))
CUR = '844'
line(CUR, [MI, 'Kostelec nad Vltavou', 'Kovářov'], sim('844', 120, row(MI, 'Kovářov', '13:15', 7), row('Kovářov', MI, '14:05', 10)))
CUR = '845'
line(CUR, [MI, 'Hrejkovice', KO, MR], sim('845', 480, row(MI, MR, ['12:35', '15:10', '17:20'], 7), row(MR, MI, ['13:20', '16:05', '10:35'], 8)))
CUR = '851'
line(CUR, ['Kovářov', 'Hrazany'], sim('851', 480, row('Kovářov', 'Kovářov', ['12:55', '15:10', '17:25'], 1), row('Kovářov', 'Kovářov', ['13:30', '15:55', '18:05'], 6)))
CUR = '853'; CP = 'Chyšky, pošta'; KV = 'Chyšky, Květuš'
line(CUR, [MI, 'Zhoř [PI]', CP],
 sim('853 + 856', 90, row(MI, CP, '12:20', 7), on('856', CP, CP, [('856', 11, CP, KV, 11), ('856', 10, KV, CP)]), row(CP, MI, '13:03', 8, tp=True)))
CUR = '856'; NA = 'Nadějkov'; VR = 'Nadějkov, Větrov, šlechtitelská stanice, rozcestí'
line(CUR, [CP, KV, NA])                                     # typed on the cards of 853 and 858
CUR = '858'
line(CUR, [MI, 'Sepekov', NA],
 sim('858 + 856', 120, row(MI, NA, '15:15', 7), on('856', NA, CP, [('856', 12, NA, VR), ('856', 14, VR, CP)]),
     row(CP, NA, '16:01', [('856', 1, CP, VR), ('856', 3, VR, NA)], lines=['856'], core_to=KV), on('858', NA, MI, 10)),
 sim('858 Staňkův dvůr', 480, row(MI, NA, '5:55', 1), row(NA, MI, '6:50', 4)))
CUR = '854'
line(CUR, [MI, 'Přeštěnice', 'Chyšky'], sim('854', 480, row(MI, 'Chyšky', ['13:35', '15:20', '17:20'], 7), row('Chyšky', MI, ['14:10', '16:15', '12:50'], 10)))

# ------------------------------------------------------------------------------------------------ Bernartice
CUR = '865'; BE = 'Bechyně, autobusové nádraží'
line(CUR, [BP, 'Borovany', BE], sim('865', 90, row(BP, BE, '13:20', 9), row(BE, BP, '14:10', 12)))
CUR = '868'; RA, SA = 'Rataje [TA]', 'Stádlec, náměstí'
line(CUR, [BP, RA, 'Zběšičky', SA], sim('868', 480, row(BP, RA, ['13:00', '14:55', '16:52'], 5), row(RA, BP, ['13:09', '15:04', '17:01'], 6, lay=1), row(BP, SA, ['13:45', '15:55', '17:11'], 7, core_to='Zběšičky'), row(SA, BP, ['14:10', '16:25', '17:38'], 8)))

# ------------------------------------------------------------------------------------------------ Mirovice, Čimelice
CUR = '874'; RT = 'Mirovice, Řeteč'
line(CUR, [MR, 'Mirovice, Boješice', RT], sim('874', 480, row(MR, MR, '15:20', [('874', 3, MR, RT), ('874', 4, RT, MR)])))
CUR = '875'; SV = 'Blatná, Sádlov'
line(CUR, [MR, 'Myštice', BL, SV],
 sim('876 + 875', 120, row(SV, MR, '13:17', 8), row(MR, MR, '14:10', [('876', 3, MR, MR)], lines=['876'], tp=True), on('875', MR, SV, 7)),
 sim('875', 480, row(MR, SV, ['13:15', '15:20'], 7, core_to=BL), row(SV, MR, ['14:18', '15:55'], 8)))
CUR = '876'
line(CUR, [MR, 'Mišovice'])                                 # typed on the card of 875
CUR = '878'; KZ = 'Kožlí u Orlíka'
line(CUR, [CK, 'Králova Lhota', 'Orlík nad Vltavou, náměstí', KZ], sim('878', 480, row(CK, KZ, ['15:15', '16:15'], 3), row(KZ, CK, ['15:45', '5:47'], 6)))

# ------------------------------------------------------------------------------------------------ town lines
VL, HR, DO, NE, BU = 'Písek [PI], železniční stanice', 'Písek, Hradiště', 'Písek, Dobešice', 'Písek, Nemocnice', 'Písek, Budovcova'
CUR = '365090'
line(CUR, [VL, 'Písek, Strakonická', 'Písek, Dvořákova', NE], sim('MHD Písek 90', 60, row(VL, VL, '15:20', 7)))
CUR = '365091'
line(CUR, [VL, NE, 'Písek, Dvořákova', 'Písek, Strakonická'], sim('MHD Písek 91', 480, row(VL, VL, ['15:30', '16:30', '17:30'], 11)))
CUR = '365092'
line(CUR, [HR, BU, NE], sim('MHD Písek 92', 60, row(HR, NE, '13:25', 15), row(NE, HR, '13:46', 16)))
CUR = '365093'
line(CUR, [HR, BU, 'Písek, Žižkova', 'Písek, Dvořákova', DO], sim('MHD Písek 93', 90, row(HR, DO, '16:15', 13), row(DO, HR, '14:13', 10)))
CUR = '365094'
line(CUR, [HR, 'Písek, Václavské náměstí', DO], sim('MHD Písek 94', 480, row(HR, DO, '13:25', 3), row(DO, HR, '14:10', 4)))
CUR = '365095'; SM = 'Písek, Smrkovice'; FL = 'Písek, Flekačky'
line(CUR, [SM, 'Písek, Semice', BU, 'Písek, Čelakovského', DO], sim('MHD Písek 95', 80, row(SM, DO, '13:15', 3, core_to=BU), row(DO, SM, '13:55', 4)))
CUR = '365096'; NZ = 'Písek, Nezamyslova'
line(CUR, [HR, BU, 'Písek, Žižkova', 'Písek, Dvořákova', NZ], sim('MHD Písek 96', 90, row(HR, NZ, '13:37', 7), row(NZ, HR, '12:55', 10)))
CUR = '366850'; MA, MC = 'Milevsko, autobusové stanoviště', 'Milevsko, Nádraží ČD'
line(CUR, [MA, 'Milevsko, Karla Čapka', MC], sim('MHD Milevsko 850', 60, row(MA, MC, '13:06', 31), row(MC, MA, '13:35', 22)))

TX = os.path.join(ROOT, 'authoring', 'texts.py'); TEXT, CHECKS, EXC, UNMOD, STATE = {}, [], {}, {}, []
if os.path.exists(TX): exec(open(TX, encoding='utf-8').read())     # notes, whys, checks
for L, x in LINES.items():
    if L not in TEXT: print('no text yet:', L); continue
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

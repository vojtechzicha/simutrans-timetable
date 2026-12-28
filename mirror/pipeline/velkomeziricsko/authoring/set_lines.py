"""The line designs of the Velkomeziříčsko · Bystřicko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 22 Dec 2026 (timetable of Tue 12 Jan 2027) as plain lines there and back: two rows for one pair of ends, an interval where 4 or more trips run each way
12:00-20:00, the real minutes every 480 where 3 or fewer do; the run-ons marked "bez přestupu" are typed as one line. The reasoning is in method-check-2026-12-22.md.
row() types one row: its road is one real trip (path), or real trips joined end to end (path=[(line, trip, from, to), ...]). Stop names are found by substring among the
line's own stops, so a renamed stop stops the run. Trips of a line with two licences are named 'licence/number' (their licences share numbers).
Edit and rerun scripts/run.py."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
CUR = None
def S(key, L=None):
    """a stop of the line: its name, or a part of it that only one stop has; the okres in brackets (villages of one name) may be left out"""
    pool = {s for t in T[L or CUR] for s in t['S']}; short = lambda z: re.sub(r' (?:\(okres [^)]*\)|\[[A-Z]{2}\])', '', z)
    if key in pool: return key
    hit = sorted(s for s in pool if short(s) == key) or sorted(s for s in pool if key in short(s)); assert len(hit) == 1, f'{L or CUR} {key}: {hit}'
    return hit[0]
def trip(L, sp):
    """one real trip: its number, or 'licence/number' where the licences of a line share numbers"""
    lc, n = str(sp).split('/') if '/' in str(sp) else ('', sp)
    hit = [t for t in T[L] if t['lic'].startswith(lc) and t['sp'] == int(n)]; assert len(hit) == 1, f'{L} trip {sp}: {len(hit)} trips'
    return hit[0]
def part(L, sp, a, b):
    """the stops of a real trip from a to b and the minutes to each: the first call at a (the k-th with a = (stop, k)), the last call at b"""
    t = trip(L, sp); a, k = a if isinstance(a, tuple) else (a, 1); a, b = S(a, L), S(b, L)
    i = [n for n, z in enumerate(t['S']) if z == a][k - 1]; j = len(t['S']) - 1 - t['S'][::-1].index(b); assert j > i, (L, sp, a, b, t['S'])
    return t['S'][i:j + 1], [m - t['times'][i] for m in t['times'][i:j + 1]]
def road(path, fr, to, wait=0):
    """the road of a row: path = a trip number of the line, or [(line, trip, from, to), ...] joined at the common stop; wait = the minutes the bus stands at the joints"""
    if not isinstance(path, list): path = [(CUR, path, fr, to)]
    st, rt = [], wait
    for p in path:
        s, m = part(*p); assert not st or s[0] == st[-1], (st[-1], s[0]); rt += m[-1]; st = st + s[1:] if st else s
    return st, rt
def row(fr, to, at, path, L=None, knot=None, knot_rt=None, wait=0, core_to=None, via=(), notvia=(), rt=None, **k):
    """one timed row: at = its minutes 'H:MM' (blanks between them) at fr. knot: the real trips are read at this stop on the way (knot_rt: the minutes to it, where the
    real trip stands there; rt then too). L: the bus runs it as this line"""
    L = L or CUR; path = path if isinstance(path, list) else [(L, path, fr, to)]; st, r = road(path, fr, to, wait); at = at.split(); assert len(at) <= 8
    d = dict(fr=st[0], to=st[-1], stops=st, rt=rt or r, lay=k.pop('lay', 2))
    if knot:
        kn = S(knot, L); s0, m0 = [], []
        for p in path:
            s, m = part(*p); o = m0[-1] if m0 else 0; s0 += s[1:] if s0 else s; m0 += [o + x for x in (m[1:] if m0 else m)]
        kr = knot_rt or m0[s0.index(kn)]; d.update(knot=kn, knot_rt=kr, knot_at=['%d:%02d' % divmod(lib.tmin(x) + kr, 60) for x in at])
    else: d['at'] = at
    if core_to: d['core_to'] = S(core_to, L)
    if via: d['via'] = [S(v, L) for v in via]
    if notvia: d['notvia'] = [S(v, L) for v in notvia]
    if L != CUR: d['lines'] = [L]
    d.update(k); return d
def on(fr, to, path, L=None, note=None):
    """an untimed row: the bus runs straight on, passengers stay on"""
    L = L or CUR; st, r = road(path if isinstance(path, list) else [(L, path, fr, to)], fr, to)
    return dict(fr=st[0], to=st[-1], stops=st, rt=r, untimed=True, note=note or f'the bus runs on as {L}', **({'lines': [L]} if L != CUR else {}))
def back(fr, to, rt, note='empty, no stops on the way'):
    """an untimed row without passengers: the bus goes to where its next trip starts"""
    fr, to = S(fr), S(to); return dict(fr=fr, to=to, stops=[fr, to], rt=rt, note=note, untimed=True, empty=True)
DAY = ['12:00', '20:00']                                 # the window of a row with the real minutes: the whole afternoon
def sim(name, every, *legs):
    return dict(name=name, every=every, legs=list(legs), **({'window': DAY} if every == 480 else {}))
def line(L, core, *sims, anchor=None):
    al = {s for tr in T.values() for t in tr for s in t['S']}; co = []
    for x in core:
        try: co.append(S(x))
        except AssertionError: assert x in al, (L, x); co.append(x)
    LINES[L] = dict(core=co, note='', sim=list(sims), **({'anchor': anchor} if anchor else {}))

VA, NS, ZS = 'Velké Meziříčí, autobusové nádraží', 'Velké Meziříčí, Novosady', 'Velké Meziříčí, Zámecké schody'
BN = 'Bystřice nad Pernštejnem, autobusové nádraží'
VB, PBS = 'Velká Bíteš, náměstí', 'Velká Bíteš, PBS'
KN, KS, KZ = 'Křižanov, náměstí', 'Křižanov, škola', 'Křižanov [ZR], železniční stanice'
NZ, NU = 'Nedvědice, železniční stanice', 'Nedvědice, u zdravotního střediska'
ME, RV, JO, GA = 'Měřín, náměstí', 'Rovečné', 'Jimramov, obecní úřad', 'Jimramov, GAMA'

# ------------------------------------------------------------------------------------------------ town lines
CUR = '841101'; PR = 'Velké Meziříčí, Průmyslová II'
line(CUR, [VA, 'Velké Meziříčí, Oslavická škola', PR],
 sim('MHD Velké Meziříčí', 60, row(PR, PR, '15:41', [(CUR, '841101/27', PR, VA), (CUR, '841101/21', (VA, 2), PR)], core_to=VA)))

CUR = '846120'; DK, VY, BZ, SI = 'Bystřice nad Pernštejnem, Domanínek', 'Bystřice nad Pernštejnem, Výrobní', 'Bystřice nad Pernštejnem, železniční stanice', 'Bystřice nad Pernštejnem, sídliště I'
line(CUR, [DK, 'Bystřice nad Pernštejnem, Masarykovo náměstí', BZ, VY],
 sim('MHD Bystřice nad Pernštejnem', 60, row(DK, VY, '15:12', 33, core_to='gymnázium'), row(VY, DK, '15:27', 34, knot=BZ)),
 sim('MHD Bystřice nad Pernštejnem Bratrušín', 480, row(DK, SI, '14:47', 31), on(SI, DK, 32, note='the bus runs straight on')))

# ------------------------------------------------------------------------------------------------ Velké Meziříčí
CUR = '102'; HO = 'Hodov'
line(CUR, [VA, 'Rohy', 'Budišov, škola', HO],
 sim('102', 480, row(VA, HO, '12:15 14:35 15:53 17:35', 17), row(HO, VA, '12:58 15:13 16:48 18:14', 16, core_to='Rohy', lay=1)))

CUR = '103'
line(CUR, [NS, VB, PBS], sim('103', 240, row(NS, PBS, '13:13', 3), row(PBS, NS, '18:12', 6, core_to='Velké Meziříčí, U Kozů')))

CUR = '104'; RO, NE, OD = 'Radostín nad Oslavou', 'Velké Meziříčí, Mostiště, nemocnice', 'Velké Meziříčí, Olší nad Oslavou'
line(CUR, [VA, NE, OD, 'Netín', RO],
 sim('104', 120, row(VA, RO, '16:12', 21), row(RO, VA, '15:03', 22)),
 sim('104 Olší', 240, row(VA, OD, '13:47', 17, core_to=NE, notvia=['Netín']), row(OD, VA, '14:10', 20, knot=NE, notvia=['Netín'])))

CUR = '106'; TA, LH = 'Tasov [ZR]', 'Ruda, Lhotka'
line(CUR, [ZS, 'Petráveč', TA, LH],
 sim('106', 120, row(ZS, TA, '16:35', 15), row(TA, ZS, '15:02', 14), row(ZS, LH, '15:35', 13, core_to=TA), row(LH, ZS, '16:02', [(CUR, 16, LH, TA), (CUR, 18, TA, ZS)], lay=1)))

CUR = '107'; NZH, GE = 'Stránecká Zhoř, Nová Zhoř, rozcestí 1.0', 'Otín, Geršov'
line(CUR, [VA, 'Uhřínov', 'Otín', ME],
 sim('107', 120, row(VA, ME, '14:05', 13), row(ME, VA, '15:17', 20)),
 sim('107 Nová Zhoř', 480, row(ME, VA, '14:05', [(CUR, 16, ME, NS), (CUR, 20, NS, VA)], core_to=NS, via=[NZH]), row(VA, ME, '15:05', [(CUR, 15, VA, GE), (CUR, 5, GE, ME)], core_to='Otín')))

CUR = '108'
line(CUR, [VA, 'Velké Meziříčí, Svařenov', 'Lavičky'], sim('108', 120, row(VA, VA, '14:15', 4), row(VA, VA, '15:15', 11)))

CUR = '109'
line(CUR, [ME, 'Blízkov', 'Netín, křižovatka', 'Stránecká Zhoř'],
 sim('109', 480, row(ME, ME, '13:20 15:23', '841109/4'), row(ME, ME, '14:52 16:47', '841109/7')))

CUR = '113'; OB, KR, BL = 'Osová Bítýška, u kostela', 'Křoví, II', 'Baliny'
line(CUR, [BL, ZS, 'Ořechov, Ronov', OB, KR],
 sim('113', 90, row(BL, KR, '14:26', 13, knot=ZS, core_to=OB), row(KR, BL, '14:01', 22, knot=OB, core_to=NS)))

CUR = '460'; TB = 'Třebíč, autobusové nádraží'
line(CUR, [VA, 'Oslavice', 'Rudíkov', TB],
 sim('460', 120, row(VA, TB, '16:37', 27), row(TB, VA, '17:38', 30)),                  # out by the main road, back by Trnava
 sim('460 Trnava', 120, row(VA, TB, '17:37', 29), row(TB, VA, '16:38', 28)))            # out by Trnava, back by the main road

# ------------------------------------------------------------------------------------------------ Velká Bíteš – Křižanov – Velké Meziříčí
CUR = '115'; DV = 'Dobrá Voda'
line(CUR, [VA, 'Martinice [ZR]', KN, 'Dolní Rožínka, autobusová stanice', BN],
 sim('115', 480, row(VA, BN, '12:48 14:48 16:48', 10), row(BN, VA, '12:15 14:20 17:01', 13)),
 sim('115 Dobrá Voda', 480, row(VA, DV, '14:13 19:48', 12, core_to=KN, notvia=[BN]), row(DV, VA, '14:50 12:41', [(CUR, 23, DV, KN), (CUR, 9, KN, NS), (CUR, 11, NS, VA)], knot=KN, core_to=NS, notvia=[BN])))

CUR = '111'; SV, KO = 'Sviny', 'Velká Bíteš, průmyslová zóna Košíkov'
line(CUR, [VB, 'Skřinářov', 'Kadolec', KN, KZ],
 sim('111 + 112', 240, row(VB, KN, '13:12', 7), on(KN, KZ, '841116/28', L='116'), row(KZ, VB, '13:57', [('112', 12, KZ, KS), ('112', 10, KS, VB)], L='112', knot=KS)))

CUR = '112'; MI = 'Milešín'
line(CUR, [VB, 'Osová Bítýška, u kostela', 'Vidonín', 'Heřmanov', KN],
 sim('112', 480, row(VB, KZ, '16:12 18:12', [(CUR, 11, VB, MI), (CUR, 9, MI, KN), ('116', '841116/28', KN, KZ)], core_to=MI, notvia=['Březí, Ondrušky']), row(KZ, VB, '15:06 17:10', 12, core_to='Vidonín')),
 sim('112 Osová Bítýška', 480, row(VB, KZ, '14:42', [(CUR, 9, VB, KN), ('116', '841116/28', KN, KZ)], core_to=KN, via=['Březí, Ondrušky']), row(KZ, VB, '19:10', 12)),
 sim('112 + 111 Sviny', 480, row(VB, KS, '12:17', 7), on(KS, SV, 5, L='111'), row(SV, KO, '13:23', 8, L='111', lay=1), row(KO, SV, '14:15', 11, L='111', lay=1), row(SV, VB, '15:23', 14, L='111', lay=1)))

CUR = '116'; CY, HB, OS = 'Bory, Cyrilov', 'Bory, Horní Bory', 'Ostrov nad Oslavou'; ZA, ZAS = 'Žďár nad Sázavou, autobusové nádraží', 'Žďár nad Sázavou, Strojírenská ŽĎAS'
line(CUR, [KN, 'Jívoví', 'Rousměrov', HB, OS, ZA],
 sim('116', 480, row(KN, CY, '12:30 13:32 18:12', '841116/11', core_to='Rousměrov', notvia=['Rousměrov, Laštovičky']), row(CY, KN, '12:59 14:01 18:42', '841116/16', knot=HB, lay=1)),
 sim('116 Ostrov', 480, row(KZ, OS, '11:29 16:24', [(CUR, '841116/19', KZ, KN), (CUR, '841116/17', KN, OS)], knot=KN),
     row(OS, KZ, '12:02 16:57', [(CUR, '841116/26', OS, KN), (CUR, '841116/28', KN, KZ)], core_to=KN)),
 sim('116 Žďár', 480, row(ZAS, HB, '14:17', '842116/20'), row(HB, KN, '15:03', '842116/22'), row(KN, ZA, '15:35', '842116/13'), back(ZA, ZAS, 8)))

# ------------------------------------------------------------------------------------------------ Bystřice nad Pernštejnem, Nedvědice
CUR = '124'; PO, OL, SS = 'Prosetín', 'Olešnice, náměstí', 'Štěpánov nad Svratkou, škola'
line(CUR, [BN, 'Štěpánov nad Svratkou, náměstí', PO, OL],
 sim('124', 120, row(BN, OL, '14:02', [(CUR, '841124/13', BN, PO), (CUR, '849124/13', PO, OL)], wait=2, core_to=PO), row(OL, BN, '13:13', [(CUR, '849124/14', OL, PO), (CUR, '841124/14', PO, BN)], wait=1, core_to=PO)),
 sim('124 + 122', 120, row(BN, PO, '13:02', '841124/11'), row(PO, SS, '13:26', '841124/22', notvia=[BN], lay=1), row(SS, NZ, '13:43', 15, L='122', notvia=['Vír, rozcestí k Dalečínu'], tp=True, note='the bus runs on as 122'),
     row(NZ, BN, '14:09', 8, L='121', note='back to Bystřice as 121')))

CUR = '122'; DA, VR = 'Dalečín, náves', 'Vír, rozcestí k Dalečínu'
line(CUR, [NZ, 'Ujčov', 'Štěpánov nad Svratkou, náměstí', VR, DA],
 sim('122', 120, row(NZ, VR, '13:05', 14), row(VR, NZ, '14:17', 25)),
 sim('122 Dalečín', 120, row(NZ, DA, '12:05', 12, core_to=VR, rt=57), row(DA, NZ, '13:07', [(CUR, 17, DA, VR), (CUR, 25, VR, NZ)], core_to=VR)))

CUR = '121'; RZ = 'Rožná, železniční stanice'
line(CUR, [BN, RZ, 'Věžná', NZ])

CUR = '123'; SK = 'Skorotice'
line(CUR, [NZ, 'Ujčov, Dolní Čepí', SK], sim('123', 480, row(NZ, SK, '14:20 16:05', 6), row(SK, NZ, '14:37 16:22', 5, lay=1)))

CUR = '125'; SB = 'Sejřek, Bor'
line(CUR, [NZ, 'Sejřek, Mansberk', SB, RZ, BN],
 sim('125 + 121', 120, row(NZ, SB, '15:05', 8), row(SB, NU, '15:22', 9, core_to='Nedvědice, rozcestí Sejřek', lay=1), on(NU, BN, 8, L='121'), row(BN, NZ, '14:06', 5, L='121')))

CUR = '126'; RA, STZ, MO = 'Radkov', 'Strážek', 'Moravec'
line(CUR, [BN, RZ, 'Dolní Rožínka, autobusová stanice', STZ, MO, RA],
 sim('126', 120, row(BN, RA, '14:05', 21), row(RA, BN, '15:06', 26)),
 sim('126 Moravec', 120, row(BN, MO, '15:05', 23, core_to=STZ, via=['Bukov']), row(MO, BN, '13:54', [(CUR, 26, MO, STZ), (CUR, 24, STZ, BN)], knot=STZ, notvia=[RA])))

CUR = '127'; KU = 'Rozsochy, Kundratice'
line(CUR, [BN, 'Rodkov', 'Rozsochy', KU], sim('127', 90, row(BN, BN, '13:05', 3, core_to=KU)))

CUR = '128'; LV, VC = 'Lísek, Vojtěchov', 'Věcov, Jimramovské Pavlovice'
line(CUR, [BN, 'Bohuňov', 'Lísek', LV, VC],
 sim('128', 120, row(BZ, VC, '13:55', 13, knot=BN, knot_rt=8, rt=32), row(VC, BN, '14:34', 12), row(BN, LV, '15:03', 15), row(LV, BZ, '15:23', [(CUR, 18, LV, BN), (CUR, 14, BN, BZ)], core_to=BN)))

CUR = '129'
line(CUR, [BN, 'Písečné', 'Dalečín', JO],
 sim('129', 120, row(BN, GA, '13:04', 15, core_to=JO), row(GA, BN, '14:14', 18, knot=JO)),
 sim('129 Velké Janovice', 120, row(BN, JO, '16:04', 13), row(JO, BN, '15:17', 20)))

CUR = '131'; BO = 'Věstín, Bolešín'
line(CUR, [BN, 'Vír, u mostu', RV, OL],
 sim('131 + 132', 120, row(VY, RV, '14:23', 15, knot=BN, knot_rt=10, rt=36, notvia=[OL]), row(RV, BO, '13:12', 3, L='132', note='as 132'), row(BO, RV, '13:23', 4, L='132'), row(RV, VY, '13:35', [(CUR, 20, RV, BN), (CUR, 14, BN, VY)], core_to=BN, note='as 131', notvia=[OL])),
 sim('131 Olešnice', 120, row(BN, OL, '13:33', 13), row(OL, BN, '14:30', 18, core_to=RV)))

CUR = '132'
line(CUR, [RV, 'Rovečné, u školy', BO])

CUR = '133'
line(CUR, [RV, 'Bystré, městský úřad', 'Sulkovec', JO],
 sim('133', 120, row(RV, JO, '14:02', '841133/11'), row(JO, RV, '14:45', '841133/4', core_to='Nyklovice, u kapličky')))

CUR = '334'; TI = 'Tišnov, železniční stanice'
line(CUR, [BN, 'Nedvědice, u zdravotního střediska', 'Doubravník, náměstí', TI],
 sim('334', 60, row(BN, TI, '15:05', 115, core_to=NU), row(TI, BN, '15:09', 114)))

exec(open(os.path.join(ROOT, 'authoring', 'texts.py'), encoding='utf-8').read())     # notes, whys, checks: TEXT, CHECKS, EXC, UNMOD, STATE
for L, x in LINES.items():
    n, w = TEXT[L]; x['note'] = n; assert len(w) == len(x['sim']), L
    for s, y in zip(x['sim'], w): s['why'] = y
assert set(LINES) | set(UNMOD) >= set(T), set(T) - set(LINES) - set(UNMOD)
c['lines'] = LINES; c['unmodelled'] = UNMOD; c['coverage_exceptions'] = EXC; c['owner_checks'] = CHECKS; c['network_state'] = STATE
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()), 'rows:', sum(len(s['legs']) for x in LINES.values() for s in x['sim']))

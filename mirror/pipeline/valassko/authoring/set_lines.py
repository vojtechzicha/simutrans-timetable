"""The line designs of the Vsetínsko · Valašsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Set by hand on 22 Dec 2026 (timetable of Tue 15 Dec 2026) by the rules of that day: plain lines there and back, two rows, one pair of ends, on a plain interval with
at least the real number of departures each way 12:00-20:00 (I), or every 480 with the real departures where there are three or fewer and for shift and school trips (X).
Every decision with its counts is in method-check-2026-12-22.md, the run-ons are in through-links.tsv. Stop names are found by substring among the line's own stops, so a
renamed stop stops the run. Edit and rerun scripts/run.py --audits, then scripts/record.py."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PIPE = os.path.dirname(ROOT); P = os.path.join(ROOT, 'config.json')
sys.argv = sys.argv[:1]; os.environ['ODIS_BASE'] = ROOT; sys.path.insert(0, os.path.join(PIPE, 'odis-regional-hko', 'scripts'))
import lib
T = lib.load('trips.json')
for tr in T.values():
    for t in tr: t['S'] = [lib.AL(lib.nm(x)) for x in t['stops']]
c = json.load(open(P, encoding='utf-8')); LINES = {}
CUR = None
def S(key):
    pool = sorted({s for t in T[CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    assert len(hit) == 1, f'{CUR} {key}: {hit}'
    return hit[0]
def trip(sp, L=None):
    hit = [t for t in T[L or CUR] if t['sp'] == sp]
    assert len(hit) == 1, (L or CUR, sp, len(hit)); return hit[0]
def leg(fr, to, at=None, sp=None, **k):
    d = dict(fr=S(fr), to=S(to))
    if sp:                                               # the stops and the running time of one real trip, fr to to
        t = trip(sp); i = t['S'].index(d['fr']); j = len(t['S']) - 1 - t['S'][::-1].index(d['to'])
        k.setdefault('stops', t['S'][i:j + 1]); k.setdefault('rt', t['times'][j] - t['times'][i])
    if at is not None:
        d['at'] = at if isinstance(at, list) else [at]
        if k.pop('exact', False): k['only'] = list(d['at'])       # typed real trips: the leg reads only the trips at its own minutes
    for x in ('via', 'notvia', 'stops_via'):
        if x in k: k[x] = [S(v) for v in k[x]]
    for x in ('core_to', 'knot'):
        if x in k: k[x] = S(k[x])
    if at is None and 'knot_at' not in k: k['untimed'] = True
    d.update(k); return d
def X(*a, **k):
    """a row with the real departures at its minutes (every 480), a turn of at least 2 minutes before it"""
    return leg(*a, exact=True, **{'lay': 2, **k})
def I(fr, to, at, sp, **k):
    """a row on a plain interval, its stops and running time those of the real trip sp"""
    return leg(fr, to, at, sp=sp, **{'lay': 2, **k})
def as_line(L, f, *a, **k):
    """a row run as another line: the bus runs on under that number (its trips are read from that line)"""
    global CUR
    me, CUR = CUR, L
    try: return f(*a, lines=[L], **k)
    finally: CUR = me
def empty(fr, to, rt): return dict(fr=S(fr), to=S(to), untimed=True, rt=rt, stops=[S(fr), S(to)], note='empty, no passengers')
W8 = ['12:00', '20:00']
def sim(name, every, why, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window or every >= 180: d['window'] = window or W8
    return d
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def C(key):
    """a core point: a stop of the line, or (on a joint card) the exact name of a stop of the line it runs on as"""
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def line(L, core, note, *sims, anchor=None):
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))
def m_(x): return int(x.split(':')[0]) * 60 + int(x.split(':')[1])
def tt(at, every):
    """the typed departures of a row as real minutes: ':05 and :35' when the interval divides 60, else the clock times 12:00-20:00"""
    r = sorted({m_(x) % every for x in (at if isinstance(at, list) else [at])})
    if 60 % every == 0:
        z = sorted({v % 60 for q in r for v in range(q % every, 60, every)}); return ' and '.join(f':{v:02d}' for v in z)
    return ', '.join(f'{v // 60}:{v % 60:02d}' for v in range(720, 1200) if v % every in r)
def two(name, every, A, B, a, b, spa, spb, buses, extra='', na=None, nb=None, ka=None, kb=None, window=None):
    """a plain line A - B: a row each way at the minutes a / b, the stops of the real trips spa / spb; the text says the minutes, the running times and the buses"""
    la, lb = I(A, B, a, spa, **(ka or {})), I(B, A, b, spb, **(kb or {})); sh = lambda s: s.split(', ')[-1] if s.count(', ') and len(s) > 28 else s
    why = f"Every {every}, {buses} bus{'es' if buses > 1 else ''}: {na or sh(la['fr'])} {tt(a, every)} to {nb or sh(la['to'])}, {la['rt']} minutes; {nb or sh(la['to'])} {tt(b, every)} back, {lb['rt']} minutes."
    return sim(name, every, why + (' ' + extra if extra else ''), la, lb, window=window)
def exact(name, A, B, a, b, spa, spb, buses, extra='', na=None, nb=None, ka=None, kb=None, per='every 480'):
    """a plain line there and back with the real departures, every 480"""
    la, lb = X(A, B, a, sp=spa, **(ka or {})), X(B, A, b, sp=spb, **(kb or {})); sh = lambda s: s.split(', ')[-1] if s.count(', ') and len(s) > 28 else s
    why = f"The real departures, {per}, {buses} bus{'es' if buses > 1 else ''}: {na or sh(la['fr'])} {tt(a, 480)} to {nb or sh(la['to'])}, {la['rt']} minutes; {nb or sh(la['to'])} {tt(b, 480)} back, {lb['rt']} minutes."
    return sim(name, 480, why + (' ' + extra if extra else ''), la, lb)

DT, VMA, RA, ZL = 'Vsetín, dopravní terminál', 'Valašské Meziříčí, autobusová stanice', 'Rožnov pod Radhoštěm, autobusová stanice', 'Zlín, autobusové nádraží'
VMZ, BY, HL = 'Valašské Meziříčí, železniční stanice', 'Bystřička, železniční stanice', 'Horní Lideč, u železniční stanice'
STAN, NEM = 'Valašské Meziříčí, Stan.MHD u náměstí', 'Valašské Meziříčí, u nemocnice'
VS, RZ, VM = 'Vsetín', 'Rožnov', 'Valašské Meziříčí'
# ------------------------------------------------------------------------------------------------ MHD Vsetín (Z-Group)
CUR = '945601'; TES, XV, CV, TT = 'Vsetín, TES', 'Vsetín, Jasenice, XV', 'Vsetín, Červenka', 'Vsetín, Trávníky, točna'
line(CUR, [TES, DT, 'Vsetín, Jasenice točna', XV, CV],
 'TES – town centre – Jasenice, two buses, each on its own end: Jasenice, XV and Červenka. '
 'A few real buses only go to Jasenice, točna (17:14, back 17:42) or start and end at Trávníky, točna; here every Červenka bus starts and ends there.',
 sim('601 Jasenice', 60, 'Every 60, 1 bus: TES :44 to Jasenice, XV, 22 minutes; Jasenice, XV :08 back, 23 minutes. The 641 buses to Jasenice take another road.', leg(TES, XV, 44), leg(XV, TES, 8)),
 sim('601 Červenka', 60, 'Every 60, 1 bus: Trávníky, točna :12 (TES :14) to Červenka, 25 minutes; Červenka :38 back, 25 minutes. The bus turns at Červenka in 1 minute, as in the timetable.',
     leg(TT, CV, knot=TES, knot_at=[14]), leg(CV, TT, 38, core_to=TES, sp=3)), anchor='15:30')
CUR = '945602'; HJ = 'Vsetín, Horní Jasenka'
line(CUR, [DT, HJ], 'Dopravní terminál – Horní Jasenka. The real line runs every 30 minutes from 14:26 to 16:26 and every hour before and after, at the same minutes but for the 13:49; here it is every 30 all day.',
 sim('602', 30, 'Every 30, 1 bus: dopravní terminál :26 and :56 to Horní Jasenka, 11 minutes; Horní Jasenka :08 and :38 back, 12 minutes.', leg(DT, HJ, 26), leg(HJ, DT, 8)), anchor='15:20')
CUR = '945603'; OS, SE = 'Vsetín, Ohrada, sportovní areál', 'Vsetín, Semetín'
line(CUR, [OS, DT, SE], 'Ohrada – dopravní terminál – Semetín, every hour. The 14:18 and 15:03 from Semetín go by průmyslová zóna II at the end of the shift; that stop has no other bus, so here every bus from Semetín goes that way, 1 minute longer.',
 sim('603', 60, 'Every 60, 1 bus: Ohrada, sportovní areál :31 to Semetín, 25 minutes; Semetín :59 back by průmyslová zóna II, 25 minutes.', leg(OS, SE, 31), leg(SE, OS, 59, stops_via=['průmyslová zóna II'], sp=22)))
CUR = '945604'; JA = 'Vsetín, Janišov'
line(CUR, [OS, DT, JA], 'Ohrada – dopravní terminál – Rokytnice – Janišov, every hour. The real 17:23 and 18:23 from Ohrada leave 15 minutes after the :08. 611 has two more trips to and from Janišov at the change of shifts.',
 sim('604', 60, 'Every 60, 1 bus: Ohrada, sportovní areál :08 to Janišov, 18 minutes; Janišov :45 back, 18 minutes.', leg(OS, JA, 8), leg(JA, OS, 45)), anchor='15:30')
CUR = '945606'
line(CUR, [DT, 'Vsetín, Rokytnice, škola'], 'A loop from dopravní terminál by Sychrov, Rokytnice and Horní náměstí: every 30 minutes to 16:54, then every hour. Here it is every 30 all day. The 12:54 ends and the 14:36 starts in Rokytnice.',
 sim('606', 30, 'Every 30, 1 bus: dopravní terminál :24 and :54, the loop takes 24 minutes.', leg(DT, DT, 54)), anchor='15:20')
CUR = '945607'; RY = 'Vsetín, Rybníky'
line(CUR, [DT, RY], 'Dopravní terminál – Rybníky. Every 30 minutes from 14:59 to 16:38, every hour in the evening; here every 30 all day. '
 'The 14:43 from Rybníky runs on at Dolní náměstí as 601 to Jasenice, XV; here everyone changes there.',
 sim('607', 30, 'Every 30, 1 bus: dopravní terminál :29 and :59 to Rybníky, 9 minutes; Rybníky :08 and :38 back, 9 minutes. The bus turns at Rybníky in the same minute, as in the timetable.', leg(DT, RY, 29), leg(RY, DT, 8, lay=0)), anchor='15:20')
CUR = '945608'
line(CUR, [RY, OS, XV], 'The shift bus Rybníky – Ohrada – Jasenice, three times a day at the change of shifts: Rybníky 4:59, 12:59, 20:59, Jasenice, XV 6:07, 14:07, 22:07. The morning trips from Horní Jasenka (5:10, 7:12) are on 602 and 601.',
 exact('608', RY, XV, '12:59', '14:07', 8, 5, 1))
CUR = '945611'; KOT = 'Vsetín, Rokytnice, škola'
line(CUR, [JA, KOT, TES, XV], 'The shift bus Janišov – Rokytnice – TES – Jasenice: Janišov 13:00, Jasenice, XV 14:08. The 13:58 from Jasenice, XV to Rokytnice, škola is left out: its road is on 601 (14:08), its end on 606. In the early morning and at night the bus starts and ends in Rokytnice.',
 exact('611', JA, XV, '13:00', '14:08', 8, 3, 1))
# ------------------------------------------------------------------------------------------------ MHD Valašské Meziříčí (TQM)
CUR = '946001'; KR, PC = 'Krhová, točna', 'Poličná, točna'
line(CUR, [PC, STAN, KR],
 'Krhová – town stop – Poličná. In the timetable 9 buses each way go to Krhová and 7 to Poličná between 12:00 and 20:00, five of them the whole way, at no fixed minute. '
 'Simplified: one line every 40 minutes, the whole way. Three buses to Krhová at the end of school go by Škola Křižná (here MHD Valašské Meziříčí 3 does), the 13:57 from Krhová and two evening buses by the railway station.',
 two('MHD Valašské Meziříčí 1', 40, PC, KR, '14:37', '14:37', 62, 47, 2, na='Poličná', nb='Krhová', kb=dict(core_to=STAN)), anchor='14:00')
CUR = '946003'; BT, PT = 'Valašské Meziříčí, Bynina, točna', 'Valašské Meziříčí, Podlesí, točna'
_a, _b = trip(38), trip(56)                                # Bynina 13:58 - railway station 14:13 and railway station 14:25 - town stop - Palackého - Podlesí 14:40
line(CUR, [BT, VMZ, STAN, 'Valašské Meziříčí, Nemocnice', 'Valašské Meziříčí, Palackého', PT],
 'Bynina – railway station – town stop – Podlesí, 9 or 10 buses each way between 12:00 and 20:00, about every 40 minutes at no fixed minute; some only run half of the way. Between the town stop and Podlesí they go by the hospital or by Palackého. '
 'Simplified: a line on each of the two roads, together a bus every 40 minutes the whole way. The one by the hospital comes back by Škola Křižná, as the 13:26 from Podlesí does at the end of school.',
 two('MHD Valašské Meziříčí 3 Nemocnice', 80, BT, PT, '15:21', '16:00', 40, 29, 1, na='Bynina', nb='Podlesí', ka=dict(core_to=VMZ), kb=dict(core_to=STAN)),
 sim('MHD Valašské Meziříčí 3 Palackého', 80, 'Every 80, 1 bus: Bynina ' + tt('14:41', 80) + ' by the railway station and Palackého to Podlesí, 31 minutes; Podlesí ' + tt('15:20', 80) + ' back by Palackého, 25 minutes.',
     dict(leg(BT, PT, '14:41', sp=40, core_to=VMZ, lay=2), stops=_a['S'] + _b['S'][1:], rt=31), I(PT, BT, '15:20', 37, core_to=STAN)), anchor='14:30')
CUR = '946005'; JT = 'Valašské Meziříčí, Juřinka, točna'
line(CUR, [JT, STAN],
 'Juřinka – railway station – town stop and back by Škola Masarykova, one bus, 6 times each way between 12:00 and 20:00 (Juřinka 12:33, 13:17, 14:04, 15:10, 16:02, 18:33). Simplified: every hour. The 14:27 and the 18:10 back start at the railway station.',
 sim('MHD Valašské Meziříčí 5', 60, 'Every 60, 1 bus: Juřinka :07 to the town stop, 19 minutes; the town stop :35 back, 13 minutes. The real buses leave the town stop at 12:17, 14:35 and in between when they come round from Juřinka.',
     leg(JT, STAN, 7, core_to=VMZ, sp=27), leg(STAN, JT, 35, sp=21)), anchor='14:00')
CUR = '946006'; ST = 'Valašské Meziříčí, Na Štěpánově točna'
_a, _b = trip(53), trip(55)                                # Na Štěpánově 15:53 - town stop 16:02 and town stop 15:32 - railway station - hospital - Na Štěpánově 15:51
line(CUR, [ST, STAN, VMZ, 'Valašské Meziříčí, Nemocnice'],
 'Na Štěpánově – hospital – town stop – railway station – Škola Masarykova – hospital – Na Štěpánově, one bus all afternoon at no fixed minute (Na Štěpánově 12:37, 13:27, 14:06, 14:53, 15:53, 17:00, 19:51). '
 'Simplified: the loop every hour. The 13:27, 14:06 and 14:53 come back by the bus station, which is on MHD Valašské Meziříčí 1 and 10. From 16:05 the real bus also goes on to Hrachovec, lom three times (out 16:05, 17:24, 18:52, back 16:49, 17:57, 19:40): those trips are on line 7.',
 sim('MHD Valašské Meziříčí 6', 60, 'Every 60, 1 bus: Na Štěpánově, točna :55, the loop takes 30 minutes.', dict(leg(ST, ST, '14:55', sp=43, core_to=STAN, lay=2), stops=_a['S'] + _b['S'][1:], rt=30)), anchor='14:00')
CUR = '946007'; HLM = 'Valašské Meziříčí, Hrachovec, lom'
line(CUR, [STAN, HLM],
 'Town stop – Hrachovec, lom. One bus until 16:13, then the bus of MHD Valašské Meziříčí 6 takes over; together 8 buses each way between 12:00 and 20:00. Simplified: every hour, both ways by Hrachovec, kulturní dům and točna. The 14:07 goes round by the bus station and the railway station, which are on lines 1, 6 and 10.',
 two('MHD Valašské Meziříčí 7', 60, STAN, HLM, '15:44', '15:06', 69, 23, 1, na='the town stop', nb='Hrachovec, lom'), anchor='15:00')
CUR = '946008'; DZ, AU = 'Valašské Meziříčí, DEZA I', 'Valašské Meziříčí, u autobusové stanice'
line(CUR, [AU, DZ, VMZ],
 'The shift buses to the DEZA works: bus station 13:15, 13:35, 17:18, DEZA 14:05, 15:05, 18:08, all at their real times. '
 'In the town the real buses take different streets: the 17:18 and the 18:08 go by the hospital, the 15:05 and the 18:08 by Škola Masarykova. Here every bus goes straight there, as the 13:15, and comes back by the railway station and the town stop, as one of the two 14:05; those streets have MHD Valašské Meziříčí 1, 3, 5, 6 and 10. '
 'The other 14:05 from DEZA, by the hospital, is left out.',
 sim('MHD Valašské Meziříčí 8', 480, 'The real departures, every 480, 2 buses: the bus station 13:15, 13:35, 17:18 to DEZA I, 7 minutes; DEZA I 14:05, 15:05, 18:08 back, 14 minutes.',
     X(AU, DZ, ['13:15', '13:35', '17:18'], sp=8), X(DZ, AU, ['14:05', '15:05', '18:08'], sp=13)))
CUR = '946010'
line(CUR, [VMZ],
 'A ring from the railway station by Koupaliště, Solární, the hospital and the town stop. One bus goes round in turn each way: 12:20, 13:28, 14:50, 15:57, 17:35, 19:11 by the bus station first, 12:55, 14:15, 15:24, 17:00 by the town stop first. Simplified: each way every 80 minutes.',
 sim('MHD Valašské Meziříčí 10', 80, 'Every 80, 1 bus: the railway station ' + tt('14:50', 80) + ' by the bus station first and ' + tt('14:15', 80) + ' by the town stop first, 33 minutes each.',
     I(VMZ, VMZ, '14:50', 16), I(VMZ, VMZ, '14:15', 19)), anchor='14:30')
# ------------------------------------------------------------------------------------------------ Rožnov pod Radhoštěm
CUR = '650'; UN, DP, KP = 'Rožnov pod Radhoštěm, u náměstí', 'Rožnov pod Radhoštěm, Dolní Paseky, točna', 'Rožnov pod Radhoštěm, Koryčanské paseky'
line(CUR, [UN, RA, DP, KP],
 'Rožnov – Dolní Paseky and Rožnov – Koryčanské paseky, 6 or 7 buses each way on each branch between 12:00 and 20:00. Simplified: a plain line to each end. '
 'The 14:05, 14:20, 14:35 and 14:55 go from one branch to the other; here everyone changes in the town. 663 has more buses to Koryčanské paseky.',
 two('650 Dolní Paseky', 80, UN, DP, '13:47', '14:07', 28, 51, 1, na='u náměstí', nb='Dolní Paseky', kb=dict(core_to=RA)),
 two('650 Koryčanské paseky', 60, UN, KP, '15:40', '16:17', 36, 7, 1, na='u náměstí', nb='Koryčanské paseky', kb=dict(core_to='Rožnov pod Radhoštěm, 1.máje')), anchor='15:30')
CUR = '651'; ZK = 'Zašová, konečná'
line(CUR, [NEM, VMA, 'Zašová, železniční stanice', ZK, 'Vidče, škola', RA],
 'Three roads: Valašské Meziříčí – Zašová, Zašová – Rožnov and Valašské Meziříčí – Vidče – Rožnov. From Valašské Meziříčí to Zašová the real buses leave at :35 (one at 12:50); every bus here goes by Zašová, Veselá, as every second real one. '
 'Simplified: a plain line on each road. Left out, as their roads are on these three: the 12:35 from Rožnov by Vidče to Zašová, the 13:25 from Zašová to Veselá, the 13:40 back and on by Vidče to Rožnov, and the pair Zašová 15:20 – Střítež – Valašské Meziříčí (15:30). 654 goes round by Vidče too.',
 two('651', 60, VMA, ZK, '16:35', '17:00', 78, 77, 1, na='Valašské Meziříčí', nb='Zašová'),
 two('651 Rožnov', 120, RA, ZK, '14:48', '13:10', 47, 42, 1, 'The real buses leave Rožnov at 12:35, 12:40, 14:35 and 16:00, Zašová at 13:05, 16:00 and 19:00.', na='Rožnov', nb='Zašová'),
 two('651 Vidče', 120, NEM, RA, '14:25', '13:20', 46, 43, 1, 'The real buses leave the hospital at 14:25 and 17:04 (the bus station also at 15:20), Rožnov at 12:35, 13:10 and 14:25.', na='Valašské Meziříčí, hospital', nb='Rožnov'), anchor='16:30')
CUR = '652'; ZC, DZ = 'Zubří, centrum', 'Valašské Meziříčí, DEZA I'
line(CUR, [RA, VMA, DZ, 'Zubří, točna', ZC],
 'The shift bus to the DEZA works: Rožnov 13:15 to DEZA, 14:15 back by Zubří, točna to Zubří, centrum. The 12:15 from Staré Zubří to Valašské Meziříčí is left out: Staré Zubří is on 653, the main road on 620 and 120.',
 sim('652', 480, 'The real departures, every 480, 1 bus: Rožnov 13:15 to DEZA I, 25 minutes; DEZA I 14:15 to Zubří, centrum, 50 minutes. Everyone gets off there and the bus runs back to Rožnov empty.',
     X(RA, DZ, '13:15', sp=11), X(DZ, ZC, '14:15', sp=8), empty(ZC, RA, 10)))
CUR = '653'; ZT, LZ = 'Zubří, točna', 'Střítež n.Bečvou, lesní záv.'
line(CUR, [RA, 'Zubří, Staré Zubří', ZT, 'Zubří, Klub'],
 'A loop from Rožnov by Zubří, Staré Zubří and Zubří, točna. In the timetable 9 buses between 12:00 and 20:00 reach Staré Zubří; four go the whole loop, the others turn there or at Zubří, točna. Simplified: every bus goes the whole loop, every 40 minutes. '
 'Klub, výzkumný ústav and Střítež, lesní závod have a pair of buses of their own; the midday trips between the loop and Klub (12:33, 13:04, 15:00) are left out.',
 sim('653', 40, 'Every 40, 2 buses: Rožnov ' + tt('14:35', 40) + ', the loop takes 44 minutes.', I(RA, RA, '14:35', 65)),
 exact('653 lesní závod', RA, LZ, '13:45', '14:00', 45, 47, 1, na='Rožnov', nb='Střítež, lesní závod'), anchor='15:00')
CUR = '654'
line(CUR, [RA, 'Vidče, škola', 'Zubří, železniční stanice'],
 'A loop Rožnov – Vidče – Střítež – Zubří – Rožnov, both ways round: 14:45, 15:35, 16:35 and 18:35 by Vidče first, 12:40, 14:20 and in the evening by Zubří first. Simplified: each way round every 2 hours. The 18:35 really turns at Střítež.',
 sim('654', 120, 'Every 120, 1 bus: Rožnov ' + tt('16:35', 120) + ' by Vidče first, 33 minutes; ' + tt('14:00', 120) + ' by Zubří first, 30 minutes.',
     I(RA, RA, '16:35', 16), I(RA, RA, '14:00', 13)), anchor='15:00')
CUR = '661'; SO, PS, MI = 'Velké Karlovice, rozcestí Soláň', 'Velké Karlovice, Podťaté, Světlá', 'Velké Karlovice, Miloňov, hotel'
line(CUR, [RA, 'Hutisko-Solanec, autobusová stanice', SO, PS, MI],
 'Rožnov – Hutisko – over the Soláň pass – Velké Karlovice, every hour at :35 from Rožnov. At rozcestí Soláň the buses from Rožnov meet 640 and 649; those from Podťaté pass there 15 minutes after the 640 to Vsetín, which 649 from Podťaté meets. '
 'In the timetable the 12:35, 16:35 and 18:35 go on to Podťaté and the others turn at rozcestí Soláň; here every second bus goes on to Podťaté, as the 14:35 also does (as 649, by Tísňavy). '
 'The 15:30 from Miloňov (648) runs on as 661 to Rožnov; in the timetable three more buses a day, early and late, link the two lines, from and to Vranča and Nový Hrozenkov. Here the other buses run Rožnov – Miloňov, passengers stay on at rozcestí Soláň. Miloňov so has a bus every 2 hours (really rozcestí Soláň 13:55 and 15:20, back 14:04 and 15:30).',
 two('661 Podťaté', 120, RA, PS, '16:35', '13:36', 13, 18, 1, na='Rožnov', nb='Podťaté'),
 sim('661 + 648', 120, 'Every 120, 1 bus: Rožnov ' + tt('15:35', 120) + ' as 661 to rozcestí Soláň, 44 minutes, on as 648 to Miloňov, 9 minutes; Miloňov ' + tt('16:31', 120) + ' as 648 to rozcestí Soláň (' + tt('16:40', 120) + '), on as 661 to Rožnov, 42 minutes. Passengers stay on.',
     I(RA, SO, '15:35', 11, note='on as 648'), as_line('648', leg, SO, MI, sp=35, note='on as 648 from rozcestí Soláň'), as_line('648', I, MI, SO, '16:31', 40, note='on as 661'), leg(SO, RA, sp=16, note='on as 661 from rozcestí Soláň')), anchor='15:30')
CUR = '662'; PU, SK = 'Prostřední Bečva, Pustevny konečná', 'Prostřední Bečva, Kněhyně, Skokan'
line(CUR, [RA, 'Hutisko-Solanec, autobusová stanice', 'Prostřední Bečva, rozcestí Nová', SK, PU],
 'Rožnov – Hutisko – Prostřední Bečva – Pustevny, every hour at :30, back at :45, and shorter buses to Kněhyně, Skokan. At Prostřední Bečva, rozcestí Nová the Pustevny buses meet the hourly 979 at :50 out and :07 back, a guaranteed connection; the Kněhyně buses pass at :20 and :39 and meet no 979. '
 'The real 17:30, 18:30 and 19:30 end at Kněhyně; here they go on to Pustevny. Simplified: the four other Kněhyně buses are a line every 2 hours.',
 two('662 Pustevny', 60, RA, PU, '14:30', '14:45', 21, 28, 2, na='Rožnov', nb='Pustevny'),
 two('662 Kněhyně', 120, RA, SK, '15:00', '15:30', 23, 44, 1, 'The real buses leave Rožnov at 12:50, 14:10, 15:00 and 16:00.', na='Rožnov', nb='Kněhyně, Skokan', ka=dict(notvia=[PU]), kb=dict(notvia=[PU])), anchor='15:00')
CUR = '663'
line(CUR, [RA, 'Dolní Bečva, Dolní Rozpité, točna', KP],
 'A loop Rožnov – Dolní Bečva – Hutisko – Rožnov, the only bus of Dolní Bečva, Rozpité: Rožnov 12:40 by Dolní Bečva first and on to Koryčanské paseky, Koryčanské paseky 15:23 the same way round, Rožnov 16:40 by Hutisko first. '
 'The 13:45 from Koryčanské paseky, which does not go to Rozpité, and the 14:10 back there are left out: their roads are on 650, 661, 662 and 979.',
 sim('663', 480, 'The real departures, every 480, 1 bus: Rožnov 12:40 round to Koryčanské paseky, 51 minutes; Koryčanské paseky 15:23 round to Rožnov, 52 minutes; Rožnov 16:40 round to Rožnov, 40 minutes.',
     X(RA, KP, '12:40', sp=6), X(KP, RA, '15:23', sp=8), X(RA, RA, '16:40', sp=7)))
CUR = '979'; HBN, BA = 'Horní Bečva, restaurace Na Bečvici', 'Bílá, autobusová stanice'
OUB = dict(core_to='Horní Bečva, obecní úřad', notvia=[BA])
line(CUR, [RA, 'Prostřední Bečva, rozcestí Nová', 'Horní Bečva, obecní úřad', HBN, BA],
 'Rožnov – Dolní Bečva – Prostřední Bečva – Horní Bečva, every hour at :35, back at :50, with more buses in the afternoon; every third hour the bus goes on to Bílá. In the afternoon it is the only bus of Slaná, Mezivodí, hájenka and Hlavatá; Bílá itself also has 348 (Frýdecko · Těšínsko). '
 'At Prostřední Bečva, rozcestí Nová the hourly buses (979 and 979 Bílá) meet the Pustevny buses of 662 at :50 out and :07 back; 979 Horní Bečva passes at :30 out, when no 662 comes, and at :50 back, when the 662 to Pustevny leaves. In the timetable the 12:35, 14:35, 16:35 and 18:35 go round by Bacov; here every bus of the lines 979 and 979 Bílá out of Rožnov does, 8 minutes longer. Towards Rožnov the 13:20 goes round by Kněhyně, Skokan and Bacov; here every bus of 979 Horní Bečva does. '
 'Simplified: the other buses (12:55, 14:15, 16:05 and the 13:35 and 15:05, which end at the municipal office) are a line every 2 hours between the hourly ones.',
 two('979', 180, RA, HBN, ['12:35', '13:35'], ['13:50', '14:50'], 31, 32, 2, 'The bus to Bílá takes the hour in between.', na='Rožnov', nb='Horní Bečva', window=W8, ka=OUB, kb=dict(notvia=[BA])),
 two('979 Bílá', 180, RA, BA, '14:35', '15:35', 23, 16, 1, 'The real buses leave Rožnov at 5:35, 8:35, 11:45 and 14:35, Bílá at 6:32, 9:36, 12:36 and 15:35.', na='Rožnov', nb='Bílá', window=W8),
 two('979 Horní Bečva', 120, RA, HBN, '14:15', '13:20', 21, 50, 1, na='Rožnov', nb='Horní Bečva', ka=OUB, kb=dict(notvia=[BA])), anchor='16:00')
CUR = '626'; KE, HAJ = 'Valašská Bystřice, Kelnar', 'Valašská Bystřice, Hajdůšky'
line(CUR, [RA, 'Valašská Bystřice, centrum', KE, HAJ],
 'Rožnov – Valašská Bystřice, Kelnar, 7 buses each way between 12:00 and 20:00, and a shuttle Kelnar – Hajdůšky, 6 each way. Simplified: one plain line on each. '
 'Every bus from Rožnov goes round by Žáry, as the real 14:35; towards Rožnov only the 12:47 really does, here none.',
 two('626', 60, RA, KE, '14:00', '14:30', 59, 16, 1, 'It leaves Rožnov half an hour after 621, which runs in even hours at :30 on the same road; the real buses take turns, 626 in odd hours at :30.', na='Rožnov', nb='Kelnar'),
 two('626 Hajdůšky', 80, KE, HAJ, '15:00', '15:17', 76, 77, 1, 'The real buses leave Kelnar at 12:20, 15:02, 16:30, 17:00, 18:30 and 19:00.', na='Kelnar', nb='Hajdůšky'), anchor='15:00')
CUR = '621'; MBB = 'Malá Bystřice, restaurace U Bušů'
line(CUR, [DT, 'Malá Bystřice, škola', 'Valašská Bystřice, kostel', RA],
 'Vsetín – Jasenka – Malá Bystřice – Valašská Bystřice – Rožnov, every 2 hours, and a school bus Vsetín – Malá Bystřice. The 12:28 from Vsetín and the 14:30 from Rožnov go round by Valašská Bystřice, Na horách and Spina, which have no other bus in the afternoon; here every bus does, with no bus more.',
 two('621', 120, DT, RA, '14:28', '14:30', 55, 56, 2, na='Vsetín', nb='Rožnov'),
 exact('621 Malá Bystřice', DT, MBB, '13:03', '13:55', 9, 8, 1, na='Vsetín', nb='Malá Bystřice, restaurace U Bušů'))
# ------------------------------------------------------------------------------------------------ Valašské Meziříčí, Bystřička
CUR = '120'
line(CUR, [RA, VMA, DT, 'Vizovice, náměstí', ZL],
 'Rožnov – Valašské Meziříčí – Vsetín – Vizovice – Zlín: every 30 minutes to 15:33 from Rožnov and to 17:00 from Zlín, less often after that; here every 30 all day. '
 'Some trips start or end at Vsetín. The 14:00 from Rožnov ends there and the same bus goes on to Zlín at 15:05: one trip, here the 14:03.',
 two('120', 30, RA, ZL, '14:33', '15:00', 57, 18, 8, 'The real buses leave Rožnov at the same minutes, Zlín at :00 and :30 or 5 minutes before.', na='Rožnov', nb='Zlín'))
CUR = '620'
line(CUR, [RA, VMA, BY, DT],
 'Rožnov – Valašské Meziříčí – Vsetín every 30 minutes, with 120 a bus about every 15 minutes. '
 'The hourly buses by Vsetín, Sychrov have no slot of their own: 120 stops at Sychrov every 30 minutes both ways. The short trips Rožnov – Valašské Meziříčí (15:05, 15:33, 17:48) and Valašské Meziříčí – Bystřička (12:35, 13:10, 14:35) are on the same road; the 15:05 and the 15:33 call at only half of the stops there. '
 'The 12:35 to Bystřička really runs on as 623 to Oznice, the 14:35 as 627 to Mikulůvka, Oznice and Růžďka; the 13:10 from Bystřička is the 623 from Oznice running on, the 15:33 to Rožnov the 125 from Bystřice pod Hostýnem; here everyone changes at Bystřička and at Valašské Meziříčí. Towards Rožnov the buses go by Jarcová, obecní úřad, as the real 14:44, in the same time; Jarcová, rozcestí is on 120 and 622.',
 two('620', 30, RA, DT, '14:15', '14:14', 12, 69, 4, 'The real buses leave Rožnov at :18 and :48, 3 minutes later, which takes 5 buses.', na='Rožnov', nb='Vsetín'))
CUR = '622'; MB = 'Malá Bystřice, revír'
line(CUR, [VMA, BY, MB],
 'Valašské Meziříčí – Bystřička – Malá Bystřice, 5 buses each way between 12:00 and 20:00; two each way run the whole road (Valašské Meziříčí 14:22, 18:22, Malá Bystřice 12:58, 16:58), the others only from and to Bystřička, railway station. Simplified: every 90 minutes, the whole way.',
 two('622', 90, VMA, MB, '18:22', '15:58', 15, 16, 1, 'Bystřička, railway station towards Malá Bystřice ' + tt('18:39', 90) + '; the real buses leave there at 12:41, 14:39, 15:41, 16:41 and 18:39.', na='Valašské Meziříčí', nb='Malá Bystřice', kb=dict(core_to=BY)), anchor='15:30')
CUR = '623'; OZ, HO, RV = 'Oznice, konečná', 'Růžďka, Holešov', 'Růžďka, vozovna ČSAD'
line(CUR, [BY, OZ, RV, HO],
 'Bystřička, railway station – Oznice and Bystřička – Růžďka. In the evening one bus goes round every hour: to Oznice at :50, back and on to Růžďka at :59, back to Bystřička at :25; here it does so all day, at the real minutes. '
 'More buses run to Růžďka in the early afternoon: a second line every 2 hours. '
 'The 12:50 to Oznice is the 620 from Valašské Meziříčí running on, and it goes back there as the 13:10; here everyone changes at Bystřička. At 14:48 and 14:55 two buses go round Oznice and Mikulůvka as 627 (left out).',
 sim('623', 60, 'Every 60, 1 bus: Bystřička :50 to Oznice, 9 minutes; Oznice :59 by Bystřička (:12) to Růžďka, Holešov, 26 minutes; Holešov :25 to Bystřička, 13 minutes. The bus turns at Oznice and Holešov in the same minute, as in the timetable.',
     leg(BY, OZ, 50, sp=25), leg(OZ, HO, 59, sp=22, lay=0, core_to=BY), leg(HO, BY, 25, sp=41, lay=0)),
 two('623 vozovna', 120, BY, RV, '14:50', '15:04', 34, 43, 1, 'The real buses leave Bystřička at 12:50 and 14:52, the depot at 13:01.', na='Bystřička', nb='Růžďka, vozovna'), anchor='16:30')
CUR = '624'; MH = 'Mikulůvka, hájenka'
line(CUR, [BY, MH, DT],
 'Bystřička, railway station – Mikulůvka, every hour. The 12:53 from Mikulůvka goes on to Vsetín and the 14:25 from Vsetín ends at Bystřička, where the bus runs on as 627 round Oznice and Mikulůvka; here everyone changes at Bystřička to 620 or 120. '
 'Two more buses reach Mikulůvka as 627 at 15:04 and 15:10; here it is the 14:59.',
 sim('624', 60, 'Every 60, 1 bus: Bystřička :50 to Mikulůvka, hájenka, 9 minutes; Mikulůvka :59 back, 9 minutes. The bus turns at Mikulůvka in the same minute, as in the timetable.', leg(BY, MH, 50), leg(MH, BY, 59, lay=0)), anchor='16:30')
CUR = '625'; VL, LH = 'Velká Lhota, točna', 'Lešná, Lhotka n.Bečvou, prům.zóna'
line(CUR, [VMA, VL, LH],
 'Valašské Meziříčí – Velká Lhota, 4 buses each way between 12:00 and 20:00 (Valašské Meziříčí 12:40, 14:30, 16:20, 18:30; Velká Lhota 13:00, 14:00, 15:15, 17:00). Between its trips the bus runs as 632 to the industrial zone at Lhotka and back for the change of shifts (13:30 and 17:30, back 14:10 and 18:10); everyone gets off at the bus station. '
 'Simplified: one bus runs both in turn, every 2 hours. The four real Lhotka trips are on the minute; the buses between them (15:30 and 19:30, back 12:10 and 16:10) have no real one. The 12:40 calls at Škola Křižná, which is on MHD Valašské Meziříčí 3.',
 sim('625 + 632', 120, 'Every 120, 1 bus: Valašské Meziříčí ' + tt('14:30', 120) + ' as 625 to Velká Lhota, 27 minutes; Velká Lhota ' + tt('15:00', 120) + ' back, 27 minutes; Valašské Meziříčí ' + tt('13:30', 120) + ' as 632 to Lhotka, 11 minutes; Lhotka ' + tt('14:10', 120) + ' back, 11 minutes.',
     I(VMA, VL, '14:30', 23), I(VL, VMA, '15:00', 26), as_line('632', I, VMA, LH, '13:30', 35, notvia=['Choryně, rozcestí Lhota']), as_line('632', I, LH, VMA, '14:10', 36, notvia=['Choryně, rozcestí Lhota'])), anchor='15:00')
CUR = '628'; KV, KL, JR = 'Kateřinice, pod Vrtaným', 'Kateřinice, lom', 'Jablůnka, rozcestí Ratiboř'
line(CUR, [JR, KL, KV],
 'A shuttle from Jablůnka, rozcestí Ratiboř (620, 120 and 140 stop there) to Kateřinice, every 30 minutes in the afternoon peak and every hour otherwise; here every 30 all day. '
 'Left out: the school buses Hošťálková – Kateřinice (12:30, 13:20, back 12:50) and the pair Valašské Meziříčí 14:28 – Ratiboř – Valašské Meziříčí (14:53): their roads are on 140, 620 and this line. The 13:20 really runs on at Ratiboř, kino as 140 to Vsetín (13:45); here everyone changes there.',
 two('628', 30, JR, KV, '14:22', '14:36', 28, 31, 1, 'The real buses leave Kateřinice at :05 and :35.', na='Jablůnka', nb='Kateřinice', ka=dict(core_to=KL)), anchor='15:00')
CUR = '630'; KA = 'Kelč, autobusová stanice'
line(CUR, [VMA, 'Poličná, točna', 'Choryně, rozcestí Lhota', KA],
 'Valašské Meziříčí – Poličná – Choryně – Kladeruby – Kelč, every hour. The 13:50 from Valašské Meziříčí and the 15:42 back run only from and to Choryně, where they meet 632.',
 two('630', 60, VMA, KA, '15:35', '15:50', 31, 22, 2, na='Valašské Meziříčí', nb='Kelč', ka=dict(core_to='Choryně, rozcestí Lhota')), anchor='14:50')
CUR = '631'; KZ, LL = 'Kunovice, železniční stanice', 'Loučka, Lázy, obecní úřad'
_q, _r, _kl = trip(59), trip(31), S('Kelč, Lhota, náves')     # Valašské Meziříčí 18:40 - Lázy - Kelč, Lhota 19:26 (46 minutes), then through Kelč as the 13:00 (Lhota 13:37 - 13:44)
line(CUR, [VMA, 'Police, točna', KZ, LL, KA],
 'Valašské Meziříčí – Poličná – Branky – Police – Kunovice – Kelč, and Kunovice, railway station – Loučka – Podolí – Lázy. Between 12:00 and 20:00 8 buses leave Valašské Meziříčí at no fixed minute, 4 for Kelč, 1 for Všechovice, 2 for Lázy and 1 for Branky; 6 come back. '
 'Simplified: every hour the whole way to Kelč, half an hour from the 630. Every second bus to Kelč goes round by Podolí and Lázy, as the real 18:40, 9 minutes longer; it stands for the three buses from Valašské Meziříčí to Lázy (14:35, 16:05, 18:40) and the 14:00 from Lázy to Kelč. Lázy also has buses from the railway station at Kunovice, as most of the real ones. '
 'The buses between Kelč and the railway station at Kunovice (16:40, 17:09, 18:09) are left out: everyone changes at Loučka, rozcestí. '
 'The 12:05 and 14:40 go by Všechovice, which has buses of 537, 538 and 943 (Přerovsko) and 945 and 946 (Kroměřížsko).',
 two('631', 120, VMA, KA, '13:05', '14:00', 31, 52, 1, na='Valašské Meziříčí', nb='Kelč', ka=dict(core_to='Branky, náves', notvia=['Podolí, obecní úřad']), kb=dict(notvia=['Podolí, obecní úřad'])),
 sim('631 Podolí', 120, 'Every 120, 1 bus: Valašské Meziříčí ' + tt('16:05', 120) + ' by Podolí and Lázy (' + tt('16:34', 120) + ') to Kelč, 53 minutes; Kelč ' + tt('15:00', 120) + ' straight back, 48 minutes.',
     dict(leg(VMA, KA, '16:05', lay=2, core_to='Podolí, obecní úřad', via=['Podolí, obecní úřad']), stops=_q['S'][:_q['S'].index(_kl)] + _r['S'][_r['S'].index(_kl):], rt=53), I(KA, VMA, '15:00', 52, notvia=['Podolí, obecní úřad'])),
 two('631 Lázy', 80, KZ, LL, '14:57', '14:00', 58, 47, 1, na='Kunovice, railway station', nb='Lázy'), anchor='15:00')
CUR = '632'; LH = 'Lešná, Lhotka n.Bečvou, prům.zóna'
line(CUR, [VMA, 'Lešná, škola', LH, 'Choryně, rozcestí Lhota', KA],
 'Valašské Meziříčí – Lešná – Choryně – Kelč, 5 buses out and 5 back between 12:00 and 20:00 (one back only from Choryně, one only to Choryně), and a shift bus to the industrial zone at Lhotka. '
 'Simplified: Kelč every 80 minutes, out by the industrial zone and Lešná as the 14:10, back by the zone as the 14:15. The shift bus to the zone (13:30, 17:30, back 14:10, 18:10) is on the card of 625: the same bus runs both.',
 two('632', 80, VMA, KA, '13:33', '14:15', 17, 18, 1, na='Valašské Meziříčí', nb='Kelč'), anchor='14:30')
CUR = '633'; LJ = 'Lešná, Jasenice, točna'
line(CUR, [VMA, 'Lešná, škola', 'Lešná, Vysoká, točna', LJ],
 'Valašské Meziříčí – Lešná, Jasenice, every hour at :35: in even hours straight, in odd hours by Lešná village, Perná and Vysoká. Simplified: a plain line on each road. '
 'The real buses to Vysoká leave at 12:40, 13:35 and 14:55, and from Jasenice at 14:54; the 16:53 and 18:50 from Jasenice only go to Vysoká and back, here they run on to Valašské Meziříčí. The 15:24 from Jasenice to Podboří is left out.',
 two('633', 120, VMA, LJ, '16:35', '17:08', 21, 18, 1, na='Valašské Meziříčí', nb='Jasenice', ka=dict(notvia=['Lešná, Vysoká, točna']), kb=dict(notvia=['Lešná, Vysoká, točna'])),
 two('633 Vysoká', 120, VMA, LJ, '13:35', '14:54', 9, 30, 1, na='Valašské Meziříčí', nb='Jasenice', ka=dict(via=['Lešná, Vysoká, točna']), kb=dict(via=['Lešná, Vysoká, točna'])), anchor='15:00')
# ------------------------------------------------------------------------------------------------ Vsetín regional (Transdev Morava)
CUR = '101'; VS_, SJ, XV = 'Valašská Senice, konečná', 'Střelná, Jednota', 'Vsetín, Jasenice, XV'
line(CUR, [DT, 'Valašská Polanka, škola', HL, SJ, VS_, XV],
 'Vsetín – Valašská Polanka – Horní Lideč, then to Střelná or by Francova Lhota to Valašská Senice. Until 12 June 2027 these buses replace the S2 trains, because the railway Vsetín – Horní Lideč – Střelná is closed for works: between 12:00 and 20:00 14 buses run each way between Vsetín and Horní Lideč, after that date 8. The timetable is read again then; the full S2 comes back on 13 June. '
 'Of the 14 buses 5 run to or from Valašská Senice; one more Senice bus each way runs only from and to Horní Lideč (13:00, back 16:30). '
 'Some Senice buses run on at Vsetín as 641 to the factories at Jasenice and back for the change of shifts, passengers stay on: a line of its own with its real times (101 + 641). '
 'Nine real buses are fast, seven of them without a stop between Vsetín and Horní Lideč (from Vsetín 12:50, 13:30, 15:00, 16:54 and 18:00, back from Střelná 13:28, 17:24 and 19:26 and from Horní Lideč 15:29): here 101 rychlík, which ends on 12 June too. '
 'Simplified: 101 rychlík and the other Senice buses every 2 hours, 101 Střelná every hour. '
 'At Vsetín the real fast buses come in 2 to 5 minutes before an M7 leaves for Olomouc or Přerov; 101 rychlík comes at :57 in odd hours, the M7 leaves at :00. Ex2 to Praha (:57 in even hours) has 101 Střelná at :45; from Praha (:01 in odd hours) 101 Střelná leaves at :05 and the Senice bus at :15. '
 'At Horní Lideč 101 rychlík comes 7 minutes before the 592 to Valašské Klobouky leaves and goes 2 minutes after it comes in; 101 Střelná comes 5 minutes before the 592 to Brumov-Bylnice. 592 is on Zlínsko and ends on 8 February 2027; then 101 rychlík meets the trains at Horní Lideč, in at :28 and out at :30 (card S2 Bylnice 9 February – 12 June). '
 'The 16:20 from Vsetín really runs on at Horní Lideč as 502 to Lačnov; here everyone changes there. The Senice buses at 13:15, 17:10 and 18:25 also call at Střelná, Jednota; of the lines here the one every 2 hours does.',
 two('101 Valašská Senice', 120, DT, VS_, '13:15', '14:20', 19, 26, 1, na='Vsetín', nb='Valašská Senice'),
 two('101 rychlík', 120, DT, SJ, '14:50', '15:26', 521, 526, 1, 'Horní Lideč, u železniční stanice ' + tt('15:15', 120) + ' towards Střelná, ' + tt('15:33', 120) + ' towards Vsetín.', na='Vsetín', nb='Střelná', ka=dict(core_to=HL, notvia=[VS_, 'Lidečko, pila']), kb=dict(notvia=[VS_, 'Lidečko, pila'])),
 two('101 Střelná', 60, DT, SJ, '15:05', '15:05', 53, 58, 2, na='Vsetín', nb='Střelná', ka=dict(core_to=HL, via=['Lidečko, pila'], notvia=[VS_]), kb=dict(via=['Lidečko, pila'], notvia=[VS_])),
 sim('101 + 641', 480, 'The real departures, every 480 (the Jasenice rows every 240), 1 bus: Valašská Senice 12:35 and 15:40 as 101 to Vsetín, 53 minutes; Vsetín 13:30 and 17:30 as 641 to Jasenice, XV, 10 minutes; Jasenice, XV 14:08 and 18:08 as 641 to Vsetín, 11 minutes; Vsetín 14:30 and 18:25 as 101 to Valašská Senice, 55 minutes. '
     'Passengers stay on at Vsetín but for the 15:40: that bus waits there for the 17:30.',
     X(VS_, DT, ['12:35', '15:40'], sp=24, note='on as 641'), as_line('641', X, DT, XV, ['13:30', '17:30'], sp=74), as_line('641', X, XV, DT, ['14:08', '18:08'], sp=73, note='on as 101'), X(DT, VS_, ['14:30', '18:25'], sp=21)), anchor='15:00')
CUR = '110'; VI, PO = 'Vizovice, náměstí', 'Pozděchov, točna'
line(CUR, [DT, 'Valašská Polanka, rozcestí', PO, 'Bratřejov, točna', VI, ZL],
 'Vsetín – Valašská Polanka – Pozděchov – Vizovice, some buses on to Zlín, some only to Pozděchov, točna. Between 12:00 and 20:00 9 buses leave Vsetín and 10 come back. '
 'Simplified: Zlín and Vizovice every 2 hours each; the short buses to Pozděchov, točna keep their real times. '
 'Out, the Vizovice buses go round by Pozděchov, točna and Bratřejov, točna, back by Bratřejov, točna, as the real 12:55 from Vsetín and 14:35 from Zlín. Those two run on to and from Zlín; here Bratřejov, točna has no direct bus to Zlín: change at Vizovice, náměstí to 120 (every 30 minutes) or 110. '
 'The Zlín buses go straight, as most of the real ones. The 15:45 from Vizovice to Bratřejov, točna is left out.',
 two('110 Zlín', 120, DT, ZL, '16:45', '16:20', 37, 24, 2, 'The real buses leave Vsetín at 12:55, 16:45 and 18:32, Zlín at 13:15, 14:35, 16:20 and 18:20.', na='Vsetín', nb='Zlín'),
 two('110 Vizovice', 120, DT, VI, '14:20', '15:25', 19, 22, 1, 'The real buses leave Vsetín at 13:35, 14:35, 15:20 and 19:20, Vizovice at 12:05, 12:40, 14:25 and 16:05.', na='Vsetín', nb='Vizovice', ka=dict(notvia=[ZL]), kb=dict(notvia=[ZL])),
 exact('110 Pozděchov', DT, PO, ['12:05', '17:15'], ['13:05', '17:50'], 27, 28, 1, na='Vsetín', nb='Pozděchov, točna'), anchor='16:00')
CUR = '140'; HP, TV = 'Hošťálková, Pod horou', 'Hošťálková, tělocvična'
line(CUR, [DT, 'Ratiboř, kino', 'Hošťálková, tělocvična', HP, ZL, XV],
 'Vsetín – Ratiboř – Hošťálková, some buses on by Lukov to Zlín. Between 12:00 and 20:00 12 buses leave Vsetín, 4 of them for Zlín, mostly at :10 or :40; 13 come back, 5 of them from Zlín. '
 'Hošťálková has its hourly buses at the real minutes. Simplified: Zlín every 2 hours. '
 'One Zlín bus runs on at Vsetín as 641 to the factories at Jasenice and back for the change of shifts, passengers stay on: a line of its own with its real times (140 + 641); at 13:02 it passes Pod horou a minute behind the hourly bus. '
 'Three real buses out and two back turn at Hošťálková, tělocvična, 6 minutes before Pod horou. The 12:30 comes from Rajnochovice, Troják, which has buses of 141 and 941 (Kroměřížsko). The 13:10 to Zlín goes round by Vlčková, which has buses of 440 and 443 (Zlínsko).',
 two('140 Zlín', 120, DT, ZL, '15:40', '15:46', 29, 36, 2, 'The real buses leave Vsetín at 12:40, 13:10, 14:25 and 15:40, Zlín at 12:16, 13:52, 14:46, 15:46 and 17:16.', na='Vsetín', nb='Zlín'),
 two('140 Hošťálková', 60, DT, HP, '14:10', '15:01', 23, 30, 2, na='Vsetín', nb='Hošťálková, Pod horou', ka=dict(core_to=TV, notvia=[ZL]), kb=dict(notvia=[ZL])),
 sim('140 + 641', 480, 'The real departures, every 480, 1 bus: Zlín 12:16 as 140 to Vsetín, 74 minutes, on as 641 to Jasenice, XV; Jasenice, XV 14:08 as 641 to Vsetín, 12 minutes; Vsetín 14:25 as 140 to Zlín, 71 minutes. Passengers stay on.',
     X(ZL, DT, '12:16', sp=22, note='on as 641'), as_line('641', leg, DT, XV, sp=34, note='on as 641 from Vsetín'), as_line('641', X, XV, DT, '14:08', sp=29, note='on as 140'), X(DT, ZL, '14:25', sp=25)), anchor='15:30')
CUR = '640'; LS, NT, VR = 'Velké Karlovice, Leskové, Pod Javorem', 'Nový Hrozenkov, točna', 'Nový Hrozenkov, Vranča, konečná'
line(CUR, [DT, 'Huslenky, železniční stanice', 'Halenkov, střed', NT, SO, LS, VR, XV],
 'Vsetín – Huslenky – Halenkov – Nový Hrozenkov – Karolinka – Velké Karlovice, Leskové, every hour, and short buses to Halenkov, Nový Hrozenkov and rozcestí Soláň: together 12 buses out and 11 back between 12:00 and 20:00. '
 'At rozcestí Soláň the hourly buses meet 661 and 649. '
 'Two pairs of buses run on as another line, passengers stay on: 640 as 648 from Nový Hrozenkov to Vranča and back (six times a day), here a line every 2 hours that also stands for the other short buses; and 640 as 641 at Vsetín to the factories at Jasenice and back for the change of shifts, with its real times. '
 'The 12:22 to Halenkov runs on as 647 to Lušová; here everyone changes there.',
 two('640', 60, DT, LS, '15:35', '15:20', 25, 28, 3, na='Vsetín', nb='Leskové', ka=dict(core_to='Halenkov, střed')),
 sim('640 + 648', 120, 'Every 120, 1 bus: Vsetín ' + tt('14:05', 120) + ' as 640 to Nový Hrozenkov, točna, 33 minutes, on as 648 to Vranča, 11 minutes; Vranča ' + tt('15:06', 120) + ' as 648 to Nový Hrozenkov, točna, 14 minutes, on as 640 to Vsetín, 32 minutes. Passengers stay on. The real ones leave Vsetín at 14:30 and Vranča at 12:42.',
     I(DT, NT, '14:05', 107, note='on as 648', core_to='Halenkov, střed'), as_line('648', leg, NT, VR, sp=4, note='on as 648 from Nový Hrozenkov'), as_line('648', I, VR, NT, '15:06', 11, note='on as 640'), leg(NT, DT, sp=108, note='on as 640 from Nový Hrozenkov')),
 sim('640 + 641', 480, 'The real departures, every 480, 1 bus: Leskové 12:20 as 640 to Vsetín, 62 minutes, on as 641 to Jasenice, XV; Jasenice, XV 14:13 as 641 to Vsetín, 12 minutes; straight on as 640 to Leskové, 59 minutes (the real bus waits at Vsetín and leaves at 14:35, 10 minutes later). Passengers stay on. At 12:20 it leaves Leskové together with the line 640.',
     X(LS, DT, '12:20', sp=22, note='on as 641', via=['Halenkov, střed']), as_line('641', leg, DT, XV, sp=32, note='on as 641 from Vsetín'), as_line('641', X, XV, DT, '14:13', sp=31, note='on as 640'), leg(DT, LS, sp=23, note='on as 640 from Vsetín')), anchor='15:30')
CUR = '641'; SH = 'Seninka, Hořansko'
line(CUR, [DT, 'Ústí, točna', SH, XV],
 'Vsetín – Ústí – Leskovec – Seninka. Between 12:00 and 20:00 5 buses out (12:40, 13:30, 14:45, 16:35, 18:35) and 6 back (12:00, 13:00, 14:00, 15:15, 17:00, 19:00). Simplified: every hour. The 13:30 and 14:45 go round by Valašská Polanka, škola; here every second bus from Vsetín does. '
 'The 641 trips to the factories at Vsetín, Jasenice (Vsetín 13:24, 13:30, 13:31, 17:30, back 14:08 twice, 14:13, 18:08) are buses of 640, 101, 140 and 100 running on: they are on the cards of 640, 101 and 140, the 17:30 (really the 100 from Valašské Klobouky) on 101. Jasenice, I has no other bus.',
 sim('641', 120, 'Every 120, 1 bus, which goes there and back twice in that time: Vsetín ' + tt('13:30', 120) + ' by Valašská Polanka, škola to Seninka, 27 minutes; Seninka ' + tt('14:00', 120) + ' back, 20 minutes; Vsetín ' + tt('16:35', 120) + ' straight to Seninka, 19 minutes; Seninka ' + tt('17:00', 120) + ' back, 20 minutes.',
     I(DT, SH, '13:30', 37, via=['Valašská Polanka, škola']), I(SH, DT, '14:00', 18), I(DT, SH, '16:35', 13, notvia=['Valašská Polanka, škola']), I(SH, DT, '17:00', 18)), anchor='15:30')
CUR = '643'; HH, HOB, JRE = 'Hovězí, Hořansko, točna', 'Hovězí, obec', 'Janová, Řečiska'
line(CUR, [DT, HOB, 'Hovězí, Hovízky, konečná', HH, JRE],
 'One bus a few times a day, the only one of Hořansko, Hovízky and Janová, Řečiska: between Vsetín and Hořansko or Řečiska, and between Hovězí and Hořansko. Everything keeps its real times, as two lines with a bus each.',
 sim('643', 480, 'The real departures, every 480, 1 bus: Hořansko 12:52 to Vsetín, 31 minutes; Vsetín 13:45 to Janová, Řečiska, 17 minutes; Řečiska 14:05 to Vsetín, 8 minutes; Vsetín 14:45 to Hořansko, 29 minutes.',
     X(HH, DT, '12:52', sp=16), X(DT, JRE, '13:45', sp=13), X(JRE, DT, '14:05', sp=22), X(DT, HH, '14:45', sp=21)),
 sim('643 Hovězí', 480, 'The real departures, every 480, 1 bus: Hovězí, obec 12:20 and 15:47 to Hořansko, 14 minutes; Hořansko 15:15 back, 18 minutes, and at 17:42 (the real 9:42, eight hours later).',
     X(HOB, HH, ['12:20', '15:47'], sp=23), I(HH, HOB, ['15:15', '17:42'], 26)))
CUR = '644'; ZH, JZ = 'Zděchov, hotel', 'Jablůnka, záv.'
line(CUR, [DT, 'Huslenky, rozcestí Uherská', ZH, JZ],
 'Vsetín – Hovězí – Huslenky – Zděchov, 6 buses each way between 12:00 and 20:00; two of them run through Vsetín from and to Jablůnka, závod, which has no other bus. Simplified: the four other buses are a line every 2 hours, the Jablůnka buses a line every 4 hours.',
 two('644', 120, DT, ZH, '15:37', '16:04', 15, 18, 1, 'The real buses leave Vsetín at 12:22, 13:32, 15:37 and 16:32, Zděchov at 14:00, 15:08, 16:04 and 19:00.', na='Vsetín', nb='Zděchov', ka=dict(notvia=[JZ]), kb=dict(notvia=[JZ])),
 two('644 Jablůnka', 240, ZH, JZ, '17:00', '18:10', 20, 19, 1, 'The real buses leave Zděchov at 4:50, 12:50, 17:00 and 21:00, Jablůnka at 6:10, 14:12, 18:10 and 22:10.', na='Zděchov', nb='Jablůnka, závod'), anchor='15:00')
CUR = '645'; HU, HC = 'Huslenky, Uherská, konečná', 'Halenkov, Černé, konečná'
line(CUR, [HU, HS := 'Halenkov, střed', HC],
 'One bus between Huslenky, Uherská and Halenkov, Černé: Uherská 12:32, 13:32, 14:31, 15:37, Černé 12:57, 14:07, 15:13, none after 16:08. Simplified: every 2 hours all day, the same number of buses between 12:00 and 20:00. The 12:15 from Halenkov to Uherská is left out.',
 two('645', 120, HU, HC, '14:32', '14:07', 15, 18, 1, na='Uherská', nb='Černé'), anchor='14:00')
CUR = '646'; HZ, KY = 'Huslenky, železniční stanice', 'Huslenky, Kychová, ozdravovna'
_i, _k, _o = trip(36), trip(14), trip(37)                 # Halenkov 12:38 - Huslenky, railway station 12:45 and the 14:55 on to Kychová; back Kychová 16:13 - Huslenky, railway station, on to Halenkov on the road of the 12:38
_h = _i['S'][_i['S'].index(HS):_i['S'].index(HZ) + 1]
line(CUR, [HS, HZ, 'Huslenky, Bařiny, škola', KY],
 'Halenkov – Huslenky, railway station – Kychová, 6 buses each way between 12:00 and 20:00, three of them from or to Halenkov, the others from and to the railway station at Huslenky. Simplified: every hour, the whole way. The 646 buses Halenkov – Dinotice are on the card of 647: at Halenkov they run on as 647 to Lušová. '
 'Two real buses go from Dinotice straight on to Kychová (12:29, 13:39); here everyone changes at Halenkov, where the bus from Dinotice comes in 18 minutes before this one leaves.',
 sim('646', 60, 'Every 60, 1 bus: Halenkov ' + tt('12:38', 60) + ' by Huslenky, railway station (' + tt('12:45', 60) + ') to Kychová, 18 minutes; Kychová ' + tt('14:13', 60) + ' back by the railway station (' + tt('14:25', 60) + '), 19 minutes.',
     dict(leg(HS, KY, '12:38', lay=2, core_to='Huslenky, Bařiny, škola'), stops=_h + _k['S'][1:], rt=18), dict(leg(KY, HS, '14:13', lay=2, core_to=HZ), stops=_o['S'] + _h[::-1][1:], rt=19)), anchor='15:30')
CUR = '647'; LR, BZ, DS = 'Halenkov, Lušová, revír', 'Halenkov, Břežitá, konečná', 'Halenkov, Dinotice, u Svrčinů'
line(CUR, [HS, BZ, LR, DS],
 'Halenkov – Dinotice (646) and Halenkov – Lušová (647). The 646 from Dinotice at 15:10 runs on at Halenkov as 647 to Lušová, as two more buses do in the morning; here every bus does, passengers stay on. '
 'Real buses: to Dinotice 12:20, 13:30, 15:00, back 12:29, 13:39, 15:10; to Lušová 12:44, 13:20, 14:20, 15:20, back 12:54, 13:40, 14:30, 15:30. Simplified: every 2 hours all day. Every bus to Lušová goes round by Břežitá, as the 13:20: Břežitá has no other bus.',
 sim('646 + 647', 120, 'Every 120, 1 bus: Halenkov ' + tt('15:00', 120) + ' as 646 to Dinotice, 8 minutes; Dinotice ' + tt('15:10', 120) + ' as 646 to Halenkov (' + tt('15:20', 120) + '), on as 647 by Břežitá to Lušová, 26 minutes together; Lušová ' + tt('15:40', 120) + ' to Halenkov, 10 minutes.',
     as_line('646', I, HS, DS, '15:00', 17), as_line('646', I, DS, HS, '15:10', 40, note='on as 647'), leg(HS, LR, sp=7, note='on as 647 from Halenkov'), I(LR, HS, '15:40', 8)), anchor='14:30')
CUR = '648'
line(CUR, [NT, VR, SO, MI],
 'Nový Hrozenkov – Vranča, about every hour, and two buses from Vranča by Karolinka to Velké Karlovice (13:33 to Miloňov, 14:45 to rozcestí Soláň) and one back (14:04 from Miloňov). '
 'Here one bus runs both in turn, every 2 hours, as the real one does at 13:22. The buses that run on as 640 to Vsetín, every 2 hours too, are on the card of 640 (640 + 648): together Vranča has a bus to and from Nový Hrozenkov about every hour. The buses to Miloňov are on the card of 661 (661 + 648).',
 sim('648', 120, 'Every 120, 1 bus: Nový Hrozenkov ' + tt('13:22', 120) + ' to Vranča, 11 minutes; Vranča ' + tt('13:35', 120) + ' by Karolinka to rozcestí Soláň, 22 minutes; rozcestí Soláň ' + tt('14:13', 120) + ' back to Vranča, 18 minutes; Vranča ' + tt('14:33', 120) + ' to Nový Hrozenkov, 14 minutes.',
     I(NT, VR, '13:22', 14), I(VR, SO, '13:35', 17), I(SO, VR, '14:13', 28), I(VR, NT, '14:33', 21)), anchor='15:00')
CUR = '649'; KS = 'Karolinka, Stanovnice, Spálená'
line(CUR, [PS, 'Velké Karlovice, Tísňavy, točna', SO, 'Velké Karlovice, Pluskovec, točna', KS],
 'The buses of the Velké Karlovice valleys: Podťaté and Tísňavy, Pluskovec, and Karolinka, Stanovnice, a different road each time. Simplified: one plain line Podťaté – Stanovnice every 2 hours, out by Tísňavy and round Pluskovec as the 15:00 from Podťaté, back by Tísňavy as the 14:00 from Stanovnice. '
 'With 661 Podťaté has a bus every hour from rozcestí Soláň. There the bus to Podťaté leaves just after the 640 from Vsetín comes in (:21), and the bus to Stanovnice just before the 640 to Vsetín.',
 two('649', 120, PS, KS, '15:00', '14:02', 6, 11, 1, 'Rozcestí Soláň towards Podťaté ' + tt('14:22', 120) + ', towards Stanovnice ' + tt('15:35', 120) + '. The real buses leave Podťaté at 13:23, 15:00 and 16:58, Stanovnice at 14:00 and 15:55, and rozcestí Soláň for Podťaté at 12:42, 14:20, 15:22 and 16:22.', na='Podťaté', nb='Stanovnice'), anchor='15:30')
# ------------------------------------------------------------------------------------------------ ČSAD BUS Uherské Hradiště, coach
CUR = '100'; VKA = 'Valašské Klobouky, autobusová stanice'
line(CUR, [DT, HL, 'Študlov, točna', VKA],
 'Vsetín – Horní Lideč – Študlov – Valašské Klobouky, a few trips a day, one each way between 12:00 and 20:00. Until 12 June 2027 buses replace the S2 trains between Vsetín and Horní Lideč (card of 101). The timetable is read again then; the next one has the same two afternoon buses. The 16:30 from Valašské Klobouky runs on at Vsetín as 641 to Jasenice (17:30); here that trip is on 101 + 641 and everyone changes.',
 exact('100', DT, VKA, '14:45', '16:30', 8, 11, 1, na='Vsetín', nb='Valašské Klobouky'))
CUR = '102'; FP = 'Francova Lhota, Pulčín'
_h, _v = trip(8), trip(6)                                 # Pulčín 13:35 - Horní Lideč 13:49 and Horní Lideč 12:31 - Študlov - Valašské Klobouky 13:00
line(CUR, [FP, HL, 'Študlov, točna', VKA],
 'Pulčín – Horní Lideč – Študlov – Valašské Klobouky, the only bus of Pulčín. Between 12:00 and 20:00 3 buses each way at Pulčín; two of those towards Pulčín come from Valašské Klobouky (12:40, 14:35), and one bus goes to Valašské Klobouky (Horní Lideč 12:31). Simplified: every 2 hours, the whole way. '
 'The 13:35 from Pulčín runs on at Horní Lideč as 502 to Lačnov and the 17:50 as 101 to Střelná; here everyone changes. The 12:38 from Študlov is left out.',
 sim('102', 120, 'Every 120, 1 bus: Valašské Klobouky ' + tt('14:40', 120) + ' by Študlov and Horní Lideč to Pulčín, 47 minutes; Pulčín ' + tt('15:35', 120) + ' back, 44 minutes (Horní Lideč 14 minutes after Pulčín). All three real minutes at Pulčín are within 15 minutes, two are exact.',
     I(VKA, FP, '14:40', 5), dict(leg(FP, HL, '15:35', sp=8, core_to=HL, lay=2), to=S(VKA), stops=_h['S'] + _v['S'][1:], rt=44)), anchor='14:30')
CUR = '502'; LK, HLZ = 'Lačnov, Kozinec', 'Horní Lideč, železniční stanice'
line(CUR, [LK, HLZ, VKA],
 'Lačnov – Horní Lideč, about every hour; 3 of the 7 buses from Lačnov go on to Valašské Klobouky, 2 of the 7 back come from there. Simplified: every hour, the whole way. The 14:32 from Valašské Klobouky is the 504 from Sidonie running on; here everyone changes. Until 12 June 2027 buses replace the S2 trains between Vsetín and Horní Lideč (card of 101). The timetable is read again then; the next one has as many buses, four of the afternoon ones 2 to 14 minutes earlier or later.',
 two('502', 60, LK, VKA, '14:04', '14:37', 28, 11, 1, 'Horní Lideč towards Lačnov ' + tt('14:50', 60) + '.', na='Lačnov', nb='Valašské Klobouky', ka=dict(core_to=HLZ)), anchor='15:00')
CUR = '001101'
line(CUR, [DT, HL, SJ],
 'Line 101 on to Púchov in Slovakia (there line 901), every day four times each way; here its part in Czechia. It is a bus of the region, no coach; it has run since the railway closed (16 February 2026). It stops at nine stops of 101. Its timetable is valid until 11 December 2027, longer than those of 100, 101 and 502. '
 'The bus that leaves Vsetín at 12:00 comes back from Púchov at 16:12 (Střelná), so each bus waits for its next trip at Střelná for as long as it is away in Slovakia.',
 exact('001101', DT, SJ, ['12:00', '16:00'], ['12:02', '16:12'], 587, 586, 2, na='Vsetín', nb='Střelná', per='every 480 (from Vsetín every 240)'))

c['lines'] = LINES
c['unmodelled'] = {
 '627': 'Bystřička – Oznice – Mikulůvka, two afternoon trips (14:48 and 14:55), the 624 from Vsetín and the 620 from Valašské Meziříčí running on; every stop is on 623 and 624.',
 '945609': 'Rokytnice, škola – Rybníky, two trips one way at the end of school (13:09, 14:09); every stop is on 606 and 607.',
 '940831': 'coach Olomouc – Brno: on workdays it is on Olomoucko; it reaches Horní Bečva only on 31 December and 1 January.'}
c['coverage_exceptions'] = {
 'Vlčková, zast.': 'One trip of 140 a day each way (13:10 from Vsetín, 7:00 from Zlín); 440 and 443 on Zlínsko stop there.',
 'Vlčková, most': 'One trip of 140 a day each way (13:10 from Vsetín, 7:00 from Zlín); 440 and 443 on Zlínsko stop there.',
 'Vlčková, točna': 'One trip of 140 a day each way (13:10 from Vsetín, 7:00 from Zlín); 440 and 443 on Zlínsko stop there.',
 'Všechovice, autobusová stanice': 'Two trips of 631 (12:05 and 14:40 from Valašské Meziříčí); 537, 538 and 943 (Přerovsko) and 945 and 946 (Kroměřížsko) stop there.'}
_ch = os.path.join(ROOT, 'authoring', 'checks_1222.json')                # written by scripts/record.py from the typed lines: run run.py, record.py, run.py after a change
c['owner_checks'] = json.load(open(_ch, encoding='utf-8')) if os.path.exists(_ch) else []
for _a in c['areas']:
    if _a['id'] == 'coach_td': _a['name'] = 'Line 101 to Púchov, Transdev Morava'       # a regional bus (line 101 in the tariff of the region), no coach
c['network_state'] = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable, except the three below.'],
 ['in', '101, 100 and 502, railway Vsetín – Střelná closed, until 12 June 2027', 'The timetables of the closure are modelled.']]
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

"""The line designs of the Lounsko · Chomutovsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Set by hand on 23 Dec 2026 (regular timetable, read on Tuesday 12 January 2027) by registers/ULK/briefs/BRIEF.md: plain lines there and back, two rows, one pair of ends, on a plain interval with at
least the real number of departures each way 12:00-20:00 (I), or every 480 with the real departures where there are three or fewer and for shift, school and factory trips (X).
A circuit of four rows only where one real bus alternates between two ends (745, 768, MHD Kadaň 1) or two roads (767). Every decision with its counts is in method-check-2026-12-22.md.
Stop names are found by substring among the line's own stops, so a renamed stop stops the run. Edit and rerun scripts/run.py --audits (texts.py is read at the end)."""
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
def cut(sp, fr=None, to=None, L=None):
    """(stops, minutes) of one real trip, from the first call at fr to the last call at to"""
    t = trip(sp, L); s = t['S']; i = s.index(S(fr)) if fr else 0; j = len(s) - 1 - s[::-1].index(S(to)) if to else len(s) - 1
    return s[i:j + 1], t['times'][j] - t['times'][i]
def glue(*parts, wait=0):
    """several cuts one after another (each starts at the stop where the one before ends): stops= and rt="""
    st, rt = list(parts[0][0]), parts[0][1]
    for s, m in parts[1:]:
        assert s[0] == st[-1], (st[-1], s[0]); st += s[1:]; rt += m
    return dict(stops=st, rt=rt + wait)
def ins(stops, after, *new):
    """a stop list with stops put in after the first call at `after` (stops some of the line's buses serve, others not)"""
    i = stops.index(S(after)); return stops[:i + 1] + [S(x) for x in new] + stops[i + 1:]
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
def I(fr, to, at, sp=None, **k):
    """a row on a plain interval, its stops and running time those of the real trip sp"""
    return leg(fr, to, at, sp=sp, **{'lay': 2, **k})
def as_line(L, f, *a, **k):
    """a row run as another line: everyone gets off, the bus leaves under that number (its trips are read from that line)"""
    global CUR
    me, CUR = CUR, L
    try: return f(*a, lines=[L], **k)
    finally: CUR = me
def empty(fr, to, rt): return dict(fr=S(fr), to=S(to), untimed=True, rt=rt, stops=[S(fr), S(to)], note='empty, everyone gets off before it')
W8 = ['12:00', '20:00']
def sim(name, every, why, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window or every >= 120: d['window'] = window or W8
    return d
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def C(key):
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def line(L, core, note, *sims, anchor=None):
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))
def m_(x): return x if isinstance(x, int) else int(x.split(':')[0]) * 60 + int(x.split(':')[1])
def tt(at, every):
    """the typed departures of a row as real minutes: ':05 and :35' when the interval divides 60, else the clock times 12:00-20:00"""
    r = sorted({m_(x) % every for x in (at if isinstance(at, list) else [at])})
    if 60 % every == 0:
        z = sorted({v % 60 for q in r for v in range(q % every, 60, every)}); return ' and '.join(f':{v:02d}' for v in z)
    return ', '.join(f'{v // 60}:{v % 60:02d}' for v in range(720, 1200) if v % every in r)
B = lambda n: f"{n} bus{'es' if n > 1 else ''}"
def shn(s):
    """a short name for the text: the town where the stop is its bus or railway station or its square, else the last part of a long name"""
    p = s.split(', ')
    if len(p) == 2 and p[1] in ('autobusové nádraží', 'autobusová stanice', 'nádraží', 'náměstí', '1. náměstí'): return p[0].replace('Klášterec nad Ohří', 'Klášterec')
    return p[-1] if len(p) > 1 and len(s) > 28 else s
def two(name, every, A, Z, a, b, spa, spb, buses, extra='', na=None, nz=None, ka=None, kb=None, window=None):
    """a plain line A - Z: a row each way at the minutes a / b, the stops of the real trips spa / spb"""
    la, lb = I(A, Z, a, spa, **(ka or {})), I(Z, A, b, spb, **(kb or {}))
    why = f"Every {every}, {B(buses)}: {na or shn(la['fr'])} {tt(a, every)} to {nz or shn(la['to'])}, {la['rt']} minutes; {nz or shn(la['to'])} {tt(b, every)} back, {lb['rt']} minutes."
    return sim(name, every, why + (' ' + extra if extra else ''), la, lb, window=window)
def exact(name, A, Z, a, b, spa, spb, buses, extra='', na=None, nz=None, ka=None, kb=None, lead='The real departures, every 480', f=X):
    """a plain line there and back with the real departures, every 480"""
    la, lb = f(A, Z, a, sp=spa, **(ka or {})), f(Z, A, b, sp=spb, **(kb or {}))
    why = f"{lead}, {B(buses)}: {na or shn(la['fr'])} {tt(a, 480)} to {nz or shn(la['to'])}, {la['rt']} minutes; {nz or shn(la['to'])} {tt(b, 480)} back, {lb['rt']} minutes."
    return sim(name, 480, why + (' ' + extra if extra else ''), la, lb)

CV, CVZ = 'Chomutov, autobusové nádraží', 'Chomutov, železniční stanice'; KA = 'Kadaň, autobusové nádraží'
ZA, ZAZ = 'Žatec, autobusové nádraží', 'Žatec, železniční stanice'; PO = 'Podbořany, autobusové nádraží'
LN, LNZ, LC, EPL = 'Louny, autobusové nádraží', 'Louny, železniční stanice', 'Louny, ČSAD', 'Louny, EPL hlavní vrátnice'

# ================================================================================================ MHD Kadaň (Technické služby Kadaň)
CUR = '526001'; SZ, NM = 'Kadaň, Strážiště', 'Kadaň, nemocnice dětské oddělení'
line(CUR, [SZ, 'Kadaň, U Nádraží', 'Kadaň, Pošta', NM],
 'Strážiště – town centre – hospital, one bus. It goes by U Nádraží and koupaliště on one round and by Pošta on the next, as the real one does in turn. '
 'The real bus has no fixed minute. Before 8:00 it also goes to the power stations at Prunéřov; the regional 578 and 580 run there.',
 sim('MHD Kadaň 1', 160, 'Every 160, 1 bus, 15 minutes each way: Strážiště 12:50, 15:30, 18:10 by U Nádraží, the hospital 13:07, 15:47, 18:27 back the same way; Strážiště 13:55, 16:35, 19:15 by Pošta, the hospital 14:30, 17:10, 19:50 back the same way.',
     I(SZ, NM, '15:30', 27, via=['Kadaň, U Nádraží']), I(NM, SZ, '15:47', 24, via=['Kadaň, U Nádraží'], core_to='Kadaň, koupaliště'),
     I(SZ, NM, '16:35', 29, via=['Kadaň, Pošta']), I(NM, SZ, '17:10', 36, via=['Kadaň, Pošta'], core_to='Kadaň, Jungmanova')))
CUR = '526002'; PL = 'Kadaň, Polní'
line(CUR, [PL, 'Kadaň, Pošta', NM], 'Polní – town centre – Pošta – hospital, one bus. The real one runs seven times each way between 12:00 and 20:00, at no fixed minute; here it is every hour, and every bus stops at U Hřbitova, as one each way does in the afternoon.',
 two('MHD Kadaň 2', 60, PL, NM, 20, 45, 25, 20, 1, nz='the hospital', kb=dict(rt=20, stops=ins(cut(20)[0], 'Kadaň, 5. května, U Školního statku', 'Kadaň, U Hřbitova'))), anchor='16:30')
CUR = '526003'; BR = 'Kadaň, Brodce'; JU = 'Kadaň, Jungmanova'
line(CUR, [JU, 'Kadaň, u mostu', BR], 'Kadaň – Kadaňská Jeseň – Úhošťany – Brodce, two round trips in the afternoon. The real 15:50 starts at koupaliště, here it leaves Jungmanova at 15:49; coming back both buses run on from koupaliště to Jungmanova.',
 sim('MHD Kadaň 3', 480, 'The real departures, every 480, 1 bus: Jungmanova 14:15, 15:49 to Brodce, 15 minutes; Brodce 14:32, 16:10 back, 15 minutes.',
     leg(JU, BR, ['14:15', '15:49'], sp=5, lay=2), leg(BR, JU, ['14:32', '16:10'], core_to='Kadaň, koupaliště', stops=cut(8)[0] + [S(JU)], rt=15, lay=2)))
# ================================================================================================ MHD Klášterec (AKV bus)
CUR = '527356'; KZ = 'Klášterec nad Ohří, železniční stanice'
line(CUR, [KZ, 'Klášterec nad Ohří, Evženie'], 'A loop from the railway station by sídliště, zdravotní středisko and náměstí to Evženie and back, one bus. The real one runs eight times between 12:00 and 20:00 at no fixed minute; the 12:55 ends and the 14:20 starts at porcelánka, where 580 and 590 stop. It leaves 3 minutes after the train U2 from Kadaň-Prunéřov (in at :53) and is back 3 minutes before the U51 to Ústí nad Labem in the even hours (:37).',
 sim('MHD Klášterec 356', 60, 'Every 60, 1 bus: železniční stanice :56, the loop takes 38 minutes.', I(KZ, KZ, 56, 23)), anchor='15:30')
CUR = '527357'; PE, V3 = 'Klášterec nad Ohří, Petlérská', 'IP Verne III'
line(CUR, [PE, 'Klášterec nad Ohří, autobusové nádraží', V3], 'The shift bus Petlérská – autobusové nádraží – industrial zone Verne. The real buses bring people at 13:37 and take them home at 14:18, 14:47 and 15:37; the last two leave 7 and 2 minutes later here, so that one bus is enough.',
 exact('MHD Klášterec 357', PE, V3, ['13:20', '14:35', '15:20'], ['14:18', '14:54', '15:39'], 5, 6, 1, lead='Every 480', f=I, nz='IP Verne III', extra='The 14:35 and the 15:20 have no real bus.'))
# ================================================================================================ MHD Louny (AKV bus)
CUR = '565001'; OK_, OB = 'Louny, otočka u kotelny', 'Obora'
line(CUR, [EPL, OK_, 'Louny, Komenského náměstí', LNZ, OB],
 'Otočka u kotelny – Komenského náměstí – railway station, and on to Černčice and Obora. '
 'Simplified: ten or eleven real buses each way at no fixed minute, four of them to Obora, three of those from the EPL factory. Here one line runs in the town every hour and one to Obora every two hours, twelve buses each way together. The 14:10 from EPL to Obora goes the short way without the stops in between. The town bus is at the station at :55 for the U11 to Postoloprty (:59).',
 two('MHD Louny 1', 60, OK_, LNZ, 42, 27, 71, 68, 1, na='otočka u kotelny', nz='the railway station'),
 two('MHD Louny 1 Obora', 120, EPL, OB, '14:10', '14:42', 57, 48, 1, na='EPL', nz='Obora', ka=dict(knot=OK_, knot_at=['14:15'], knot_rt=5), kb=dict(core_to=OK_)), anchor='15:00')
LINES[CUR]['sim'][1]['legs'][0].pop('at', None)
CUR = '565002'; SK, VR = 'rozcestí skanzen', 'Vršovice'
LOOP = ('U spravedlnosti', 'Cítolibská', 'Vladimirská')
line(CUR, [EPL, OK_, 'Louny, poliklinika', LNZ, VR],
 'EPL – otočka u kotelny – Tyršovo náměstí – poliklinika – railway station, and on to Černčice and Vršovice. '
 'Simplified: 15 real buses towards the station and 12 back at no fixed minute; here two lines, a bus about every half an hour. All buses of the first line go by U spravedlnosti, Cítolibská and Vladimirská and turn at Březno, rozcestí skanzen, where one real bus goes in the afternoon; '
 'line 3 runs on the same road by the industrial zone. The :35 from the station leaves 2 minutes after the U12 from Most (in at :33).',
 sim('MHD Louny 2', 60, 'Every 60, 1 bus: Březno, rozcestí skanzen :04 (EPL :06) to the railway station, 27 minutes; railway station :35 back, 24 minutes.',
     dict(leg(SK, LNZ, None, knot=OK_, knot_at=[10], knot_rt=6, notvia=[VR], lay=2, rt=27, stops=[S(SK)] + ins(cut(61)[0], 'Louny, Fügnerova', *LOOP))),
     dict(leg(LNZ, SK, 35, core_to='Louny, Luna', lay=2, rt=24, stops=cut(74)[0] + [S(SK)]))),
 two('MHD Louny 2 Vršovice', 60, OK_, VR, 33, 4, 83, 84, 1, na='otočka u kotelny', nz='Vršovice'), anchor='15:30')
CUR = '565003'; PZ = 'Louny, průmyslová zóna'
line(CUR, [OK_, 'Louny, poliklinika', PZ, LNZ],
 'Otočka u kotelny – poliklinika – industrial zone – railway station, for the shifts in the industrial zone. The real buses run at no fixed minute, more of them from the station than to it; some start or end in Vršovice, Černčice, at EPL or at Březno, rozcestí skanzen, where lines 1 and 2 go. From the industrial zone nine real buses go to otočka u kotelny between 12:00 and 20:00, here eight.',
 two('MHD Louny 3', 60, OK_, LNZ, 20, 50, 81, 104, 1, na='otočka u kotelny', nz='the railway station', ka=dict(core_to=PZ), kb=dict(core_to=PZ)), anchor='15:30')
# ================================================================================================ MHD Žatec (DPÚK)
CUR = '566001'; BZ, DU = 'Žatec, Bezděkov', 'Žatec, Dukelská'
line(CUR, [ZAZ, 'Velichov, točna', ZA, DU, BZ],
 'Railway station – bus station – hospital – Bezděkov, with some buses round by Velichov. '
 'Simplified: 11 real buses each way at no fixed minute, four of them only to Dukelská and two only from there; here all run to Bezděkov, one line every hour and one by Velichov every two hours. The Velichov buses also go by Záhoří on the way back, as the real 12:42 and 16:47 do. The Velichov buses meet the R25 trains (in at 13:56, 15:56, 17:56, out at 14:00, 16:00, 18:00): they leave the station at 14:05, 16:05, 18:05 and are back at 13:56, 15:56, 17:56.',
 two('MHD Žatec 1', 60, ZAZ, BZ, 35, 30, 29, 42, 2, na='railway station', nz='Bezděkov', ka=dict(core_to=DU, notvia=['Velichov, točna'], rt=37, stops=ins(cut(29)[0], 'Žatec, Osvoboditelů', 'Žatec, Mostecká')), kb=dict(core_to='Žatec, Lučanská', notvia=['Velichov, točna'])),
 two('MHD Žatec 1 Velichov', 120, ZAZ, BZ, '14:05', '15:01', 37, 52, 1, na='railway station', nz='Bezděkov', ka=dict(via=['Velichov, točna']), kb=dict(via=['Velichov, točna'])), anchor='15:30')
CUR = '566002'
line(CUR, [ZAZ, 'SEPAP'], 'A loop from the railway station to the SEPAP factory and back, three times in the afternoon, once in the early morning.',
 sim('MHD Žatec 2', 480, 'The real departures, every 480, 1 bus: railway station 13:40, 14:45, 15:15, the loop takes 20 minutes.', X(ZAZ, ZAZ, ['13:40', '14:45', '15:15'], sp=9)))

# ================================================================================================ Chomutov and the Krušné hory (Umbrella City Lines, AKV bus)
CUR = '560'
line(CUR, [CVZ, 'Blatno', 'Kalek', 'Načetín'], 'Chomutov – Blatno – Kalek – Načetín every two hours, on the real minutes; only the 13:44 from Načetín really leaves 10 minutes earlier.',
 two('560', 120, CVZ, 'Načetín', '15:08', '15:54', 107, 110, 1, na='railway station'))
CUR = '561'
line(CUR, [CV, 'Jirkov, autobusové nádraží', 'Boleboř'], 'Chomutov – Jirkov – Boleboř every two hours, on the real minutes. The last bus from Boleboř really leaves at 18:52 and ends in Jirkov, here it is the 19:07 to Chomutov. Hora Svaté Kateřiny has no bus of this line on a workday.',
 two('561', 120, 'Chomutov, poliklinika', 'Boleboř', '14:10', '15:07', 107, 110, 1, na='poliklinika'))
CUR = '565'; VP, CB, RD, MO = 'Vysoká Pec', 'Chbany', 'Radonice', 'Most, nádraží'; TM, NE = 'Tušimice, důl Merkur', 'Březno, Nechranice'
line(CUR, [MO, VP, 'Jirkov, autobusové nádraží', CV, 'Březno, zdravotní středisko', CB, RD],
 'A long line across Chomutov: Most or Vysoká Pec – Jirkov – Chomutov – Březno, and on to Chbany, Radonice, Nechranice or the Tušimice power stations. The real buses pass Chomutov about every hour each way and go to a different end each time. '
 'Here one line runs the whole way from Most to Radonice every two hours, a second one runs between Vysoká Pec and Chbany every two hours, and two lines go to Nechranice and to the Tušimice power stations at the real minutes. Only one real bus each way goes to Radonice in the afternoon. The 13:06 from Chbany really runs on to the works at Komořany, which is on 732 here; '
 'the bus from Litvínov (17:27) has no slot, 732 runs from there every hour.',
 sim('565', 120, 'Every 120, 3 buses: Most 12:20, 14:20, 16:20, 18:20 (Chomutov about an hour later) to Radonice, 110 minutes; Radonice 13:50, 15:50, 17:50, 19:50 (Chomutov 50 minutes later) to Most, 101 minutes.',
     I(MO, RD, '14:20', 138, core_to=CV), leg(RD, MO, None, knot=CB, knot_at=['14:07'], knot_rt=17, core_to=CV, lay=2, **glue(cut(137, RD, CB), cut(129, CB, CV), cut(135, CV, MO)))),
 two('565 Chbany', 120, VP, CB, '16:08', '17:08', 144, 143, 1, ka=dict(core_to=CV), kb=dict(core_to=CV)),
 exact('565 Nechranice', VP, NE, '13:45', '15:13', 136, 133, 1, extra='The only bus of Vičice, Stranná and Nechranice.', ka=dict(core_to=NE)),
 sim('565 Tušimice', 480, 'The shift bus, every 480, 1 bus: Vysoká Pec 13:15, 15:45 (Chomutov 13:48, 16:18) to důl Merkur, 69 minutes; důl Merkur 14:33, 18:08 back, 62 minutes. The first one really starts in Chomutov.',
     leg(VP, TM, None, knot=CV, knot_at=['13:48', '16:18'], knot_rt=33, sp=142, lay=2), X(TM, VP, ['14:33', '18:08'], sp=141)), anchor='15:00')
CUR = '568'; JZ = 'Jirkov, železniční stanice'
line(CUR, [CV, 'Strupčice', 'Jirkov, autobusové nádraží', JZ], 'Chomutov – Pesvice – Strupčice – Vrskmaň – Jirkov. The real buses run every hour from 12:35 to 16:31 and once more at 18:25, here every hour all day; they leave Jirkov at :48, here 5 minutes earlier, so that two buses are enough. The 18:48 from Jirkov really ends in Strupčice.',
 two('568', 60, CV, JZ, 33, 43, 115, 114, 2, ka=dict(core_to='Strupčice'), kb=dict(core_to='Strupčice')), anchor='14:30')
CUR = '569'; VE = 'Velemyšleves'
line(CUR, [CVZ, 'Údlice, náměstí', 'Nezabylice', VE], 'Chomutov – Údlice – Nezabylice – Bílence – Velemyšleves, five real buses out and four back. Simplified: every 90 minutes, all by Všehrdy, where four of the five and two of the four go. On the way out of Chomutov its minutes keep it apart from 317 and 732.',
 two('569', 90, CVZ, VE, '12:25', '13:18', 111, 116, 1, na='railway station'))
CUR = '570'; JA, TV = 'Jirkov, autobusové nádraží', 'Bitozeves, Triangle-východ'
line(CUR, [JA, CV, TV], 'The shift bus from Jirkov and Chomutov to the Triangle industrial zone, two lines with their real minutes: one from Jirkov by Písečná, one from Chomutov that also stops at Triangle-západ and Triangle-jih. The bus of the first line runs back to Jirkov, železniční stanice and then empty to autobusové nádraží.',
 sim('570', 240, 'The real departures, every 240, 1 bus: Jirkov, autobusové nádraží 12:58, 16:58 to Triangle-východ, 42 minutes; Triangle-východ 14:11, 18:11 to Jirkov, železniční stanice, 36 minutes; empty to autobusové nádraží, 8 minutes.',
     I(JA, TV, '12:58', 107), I(TV, JZ, '14:11', 108), empty(JZ, JA, 8)),
 exact('570 Chomutov', CV, TV, ['16:15', '17:20'], ['16:43', '18:10'], 113, 112, 1, extra='The real 16:43 goes the shorter way without Triangle-jih.'))
CUR = '578'
line(CUR, [CV, KA, 'Radonice', 'Mašťov, náměstí', PO], 'Chomutov – Prunéřov – Kadaň – Radonice – Mašťov – Podbořany every hour, on the real minutes. A few buses go straight past Chrášťany, here all stop there. The 13:25 from Mašťov is the 13:04 from Podbořany here.',
 two('578', 60, CV, PO, 35, 4, 121, 122, 3, ka=dict(core_to='Mašťov, náměstí'), kb=dict(knot='Mašťov, náměstí', knot_at=[25], knot_rt=21)))
LINES[CUR]['sim'][0]['legs'][1].pop('at', None)
CUR = '580'; KN = 'Klášterec nad Ohří, náměstí'; KC = 'Klášterec nad Ohří, Kulturní centrum'
line(CUR, [CV, 'Kadaň, Jungmanova', 'IP Verne III', 'Klášterec nad Ohří, autobusové nádraží', KN], 'Chomutov – Prunéřov – Klášterec, two lines with one bus each. One goes out by Kadaň and back straight by Vernéřov every three hours, on the real minutes but for one bus 5 minutes off; the other is the shift bus by the industrial zone Verne and the Kadaň hospital. '
 'The real 15:10 goes the shorter way without Verne, 10 minutes less.',
 two('580', 180, CV, KN, '14:15', '15:13', 109, 112, 1, nz='Klášterec, náměstí', extra='The 12:13 has no real bus.'),
 exact('580 Verne', CV, KC, ['13:05', '15:10'], ['14:03', '16:08'], 107, 110, 1, nz='Klášterec, Kulturní centrum', f=I, extra='The 16:08 has no real bus: it brings the bus back.'))
CUR = '582'; VJ, BD = 'Vejprty, autobusová stanice', 'Boží Dar, u kostela'
line(CUR, [VJ, 'Loučná, městský úřad', BD], 'Vejprty – Kovářská – Loučná – Boží Dar, two round trips in the afternoon. Out by Kovářská, back by Háj and Nové Zvolání.', exact('582', VJ, BD, ['13:22', '15:22'], ['14:08', '16:08'], 105, 106, 1))
CUR = '586'; KH = 'Kryštofovy Hamry, rozcestí 3.0'
line(CUR, [CV, 'Výsluní', 'Kryštofovy Hamry', VJ], 'Chomutov – Výsluní – Vejprty every two hours, on the real minutes from Chomutov; the evening one is really the 19:03 of 587. Every bus goes round by Kryštofovy Hamry, as one of three does out and two of four back. The 13:05 really starts at Chomutov, Jitřenka at 12:56 and goes by Bezručova.',
 two('586', 120, CV, VJ, '15:05', '16:05', 111, 112, 1, ka=dict(stops=ins(cut(111)[0], 'Výsluní, Volyně, rozcestí', KH)), kb=dict(stops=ins(cut(112)[0], 'Černý Potok', KH))))
CUR = '587'
line(CUR, [CVZ, 'Místo', 'Místo, Vysoká Jedle'], 'Chomutov – Málkov – Místo every hour, on the real minutes. It is at the station at :53, before the U51 trains of the odd hours (out at :00), and leaves at :03 after them. The 19:03 really runs on to Vejprty; here that is the 19:05 of 586 from the bus station.',
 two('587', 60, CVZ, 'Vysoká Jedle', 3, 31, 115, 118, 1, na='railway station', nz='Vysoká Jedle', extra='The bus turns at Vysoká Jedle in 1 minute, as in the timetable.', kb=dict(lay=1)))
CUR = '588'; HS = 'Hora Svatého Šebestiána'
line(CUR, [CVZ, 'Křimov', HS], 'Chomutov – Křimov – Hora Svatého Šebestiána, and on to Marienberg in Saxony. Only the Czech part is typed: the real buses go on to Marienberg and are back at the border 50 minutes later. The real 18:38 out and 19:24 back are the 19:05 and the 18:24 or 20:24 here.',
 two('588', 120, CVZ, HS, '15:05', '16:24', 113, 116, 1, na='railway station', nz='Hora Svatého Šebestiána'))
# ================================================================================================ Kadaň and Klášterec
CUR = '590'
line(CUR, [KA, 'Klášterec nad Ohří, autobusové nádraží', 'Měděnec', 'Kovářská, obecní úřad', VJ], 'Kadaň – Klášterec – Měděnec – Kovářská – Vejprty every hour, on the real minutes. At Klášterec, railway station it leaves for Vejprty at :29, in the odd hours after the U51 from Ústí nad Labem (in at :20). Some real buses run on from Vejprty to Annaberg-Buchholz in Saxony; only the Czech part is typed. Until 30 June 2027 they leave out three stops in Annaberg because of a diversion, after that they stop there again; the Czech part stays the same.',
 two('590', 60, KA, VJ, 15, 38, 121, 126, 3))
CUR = '591'; PJ, OU = 'Perštejn, pošta', 'Okounov, obecní úřad'; KL = 'Klášterec nad Ohří, autobusové nádraží'
line(CUR, [TM, KA, KL, PJ, OU], 'Tušimice power stations – Kadaň – Klášterec – Perštejn or Okounov. The real buses leave důl Merkur every hour in the afternoon, in turn to Perštejn and to Okounov, and both ends are typed on their real minutes. '
 'Both go by the village stop Vernéřov. A third bus runs between Kadaň and Klášterec by the industrial zone Verne at the change of shifts; the real 15:36 and 17:27 from Okounov and the 17:32 from důl Merkur go that way too. Klášterecká Jeseň is served only on the way to Okounov.',
 two('591', 120, TM, PJ, '15:32', '16:36', 129, 134, 1, ka=dict(core_to='Perštejn, pošta'), kb=dict(core_to=KA)),
 two('591 Okounov', 120, TM, OU, '14:32', '13:36', 127, 126, 1, kb=dict(core_to=KA)),
 exact('591 Verne', KA, KL, ['13:10', '14:10', '15:30', '17:10'], ['13:31', '14:31', '16:00', '18:15'], 121, 128, 1, lead='The shift bus, every 480', f=I, ka=dict(notvia=['Perštejn, kino']), kb=dict(notvia=['Perštejn, kino']),
       extra='The real 13:30 and 14:26 from Klášterec leave 1 and 5 minutes earlier; the 13:30 and the 14:10 go straight by Vernéřov. The 16:00 really comes from Okounov; the 15:30 from Kadaň has no real bus. The last pair really runs to and from náměstí.'))
CUR = '593'
line(CUR, [KA, KN, 'Petlery'], 'Kadaň – Pokutice – Rašovice – Klášterec – Domašín – Petlery every two hours, on the real minutes; there is no real bus from Kadaň at 18:12. The 17:06 from Petlery really ends in Klášterec.',
 two('593', 120, KA, 'Petlery', '14:12', '15:06', 109, 110, 1, extra='The bus turns at Petlery in 1 minute, as in the timetable.', kb=dict(lay=1, core_to=KL)))
CUR = '598'
line(CUR, [KA, 'Vilémov', 'Veliká Ves', PO], 'Kadaň – Vintířov – Radonice – Veliká Ves – Podbořany every two hours, on the real minutes. The real 16:30 and 18:30 end at Vilémov, and the last bus back starts there. Široké Třebčice, where one bus each way goes round, is on 599.',
 two('598', 120, KA, PO, '14:30', '15:30', 105, 110, 1, ka=dict(core_to='Vilémov'), kb=dict(core_to='Vilémov')))
CUR = '599'
line(CUR, [KA, 'Pětipsy', PO], 'Kadaň – Pětipsy – Podbořany, on the real minutes: every hour between 13:38 and 17:40, here all day. As far as Rokle it runs half an hour after 578. The 16:39 from Kadaň really turns at Široké Třebčice.',
 two('599', 60, KA, PO, 39, 40, 113, 116, 2, ka=dict(core_to='Široké Třebčice'), kb=dict(knot='Široké Třebčice', knot_at=[52], knot_rt=12)))
LINES[CUR]['sim'][0]['legs'][1].pop('at', None)
# ================================================================================================ Louny
CUR = '702'; VL, LB = 'Chlumčany, Vlčí', 'Libčeves'
line(CUR, [VL, LN, LB], 'Chlumčany, Vlčí – Louny – Libčeves every hour, on the real minutes. The real 13:32 and 19:32 to Vlčí start and the 16:58 ends in Louny. At Libčeves the 18:12 takes over from 661 from Litoměřice.',
 two('702', 60, VL, LB, 58, 12, 115, 118, 2, na='Vlčí', nz='Libčeves', ka=dict(core_to='Louny, sokolovna'), kb=dict(knot='Louny, sokolovna', knot_at=[32], knot_rt=20)))
LINES[CUR]['sim'][0]['legs'][1].pop('at', None)
CUR = '703'; TB, TJ = 'Třebívlice, náměstí', 'Triangle-jih'
line(CUR, [TB, 'Děčany', LN, LC, TJ], 'Třebívlice – Děčany – Vršovice – Louny, and the shift bus the whole way on to the Triangle industrial zone. Six real buses leave Louny between 12:00 and 20:00 and five come back, two each way of the shift bus. '
 'On the way to Louny all of them go round by Lukohořany, where the real 14:39 only lets people off and the 12:34 stops only on call.',
 sim('703', 480, 'The real departures, every 480, 2 buses: Louny, ČSAD 12:36, 15:36, 16:36, 17:36 to Třebívlice, 40 minutes; Třebívlice 14:39, 15:38, 16:20, 18:38 back, 40 minutes. The 16:20 has no real bus: it brings a bus back for the 17:36.',
     X(LC, TB, ['12:36', '15:36', '16:36', '17:36'], sp=114, notvia=[TJ]), leg(TB, LC, ['14:39', '15:38', '16:20', '18:38'], sp=113, notvia=[TJ], lay=2)),
 two('703 Triangle', 240, TB, TJ, '12:36', '14:10', 111, 112, 1, na='Třebívlice', nz='Triangle-jih', extra='From Třebívlice the real ones leave 2 minutes earlier or later.', ka=dict(rt=71)))
CUR = '704'; RI = 'Libčeves, Řisuty'
line(CUR, [EPL, LC, LN, 'Koštice', TB, RI], 'Louny – Obora – Koštice – Třebívlice – Řisuty every two hours, on the real minutes. Every bus starts and ends at the EPL factory, as the real 14:32 and the 13:31 from Řisuty do. Počedělice, Volenice is only on call in reality.',
 two('704', 120, EPL, RI, '14:30', '15:31', 107, 108, 1, na='EPL', nz='Řisuty', ka=dict(knot=LC, knot_at=['14:32'], knot_rt=2), kb=dict(core_to=LC)))
LINES[CUR]['sim'][0]['legs'][0].pop('at', None)
CUR = '705'; TE = 'Peruc, Telce'
line(CUR, [EPL, LC, LN, 'Slavětín', 'Peruc, Stradonice', TE], 'Louny – Slavětín – Peruc – Telce every hour, on the real minutes. Every bus runs to Telce and starts at the EPL factory; really the 13:07 turns at Stradonice, the 17:07 at Slavětín, and only the 14:05 starts and the 13:06 from Telce ends at EPL. Kystra is served only on the way to Peruc.',
 sim('705', 60, 'Every 60, 2 buses: EPL :05 (Louny, ČSAD :07) to Telce, 51 minutes; Telce :06 back, 44 minutes.',
     leg(EPL, TE, None, knot=LC, knot_at=[7], knot_rt=2, core_to='Slavětín', lay=2, stops=[S(EPL)] + cut(115)[0], rt=51), I(TE, EPL, 6, 114, core_to=LC)))
CUR = '716'; PN = 'Pnětluky'
line(CUR, [LN, 'Hřivice', PN], 'Louny – Zbrašín – Hřivice – Pnětluky, five real buses out and four back. Simplified: every 90 minutes; the 12:00, 13:30 and 16:30 out and the 12:30, 14:00 and 17:00 back are exact, the others half an hour off.',
 two('716', 90, LN, PN, '13:30', '14:00', 109, 112, 1, extra='The bus turns at Pnětluky in the same minute, as in the timetable.', kb=dict(lay=0)))
CUR = '717'; LI, TR = 'Lipno, Lipenec, škola', 'Tuchořice, Třeskonice'
line(CUR, [LI, 'Hřivice', TR], 'The school bus of the villages between Lipno and Tuchořice: Lipenec 13:05 and 15:05, back 14:25 (and one in the morning).',
 exact('717', LI, TR, ['13:05', '15:05'], ['14:25', '15:45'], 101, 104, 1, na='Lipenec', nz='Třeskonice', f=I, extra='The 15:45 has no real bus: it brings the bus back.'))
CUR = '718'
line(CUR, [LN, 'Postoloprty, Skupice', ZA], 'Louny – Postoloprty, Skupice – Zálužice – Žatec every two hours, on the real minutes. Drahomyšl, kaplička is only on call in reality.', two('718', 120, LN, ZA, '15:00', '14:12', 109, 112, 1))
CUR = '721'; EL = 'Počerady, Elna'
line(CUR, [LN, 'Lenešice, náměstí', 'Postoloprty, náměstí', MO, EL], 'Louny – Lenešice, and on every hour to Postoloprty and Most and every two hours to the Počerady power station, both on the real minutes. '
 'Simplified: here both run all day. The real buses to Most leave Louny only from 12:50 to 15:50, the ones from Most until 17:05 (the 12:05 and the 19:05 end at Postoloprty); the 16:20 and the 18:40 from Louny turn at Lenešice. To the power station four real buses run each way, and so do these. The 14:20 and the 16:20 from Louny, the 15:07 from Elna and the 19:22 from Lenešice have no slot.',
 two('721', 60, LN, MO, 50, 5, 127, 126, 3, na='Louny', ka=dict(core_to='Lenešice, náměstí', notvia=[EL]), kb=dict(core_to='Postoloprty, náměstí')),
 two('721 Počerady', 120, LN, EL, '13:20', '14:07', 125, 128, 1, na='Louny', nz='Počerady, Elna', ka=dict(core_to='Lenešice, náměstí'), kb=dict(core_to='Lenešice, náměstí')), anchor='15:00')
# ================================================================================================ Postoloprty, Žatec
CUR = '726'; PP = 'Postoloprty'
line(CUR, [PP, 'Lišany', 'Postoloprty, Malnice'], 'A loop from Postoloprty by Levonice, Lišany, Skupice, Malnice and Březno, in one direction only, on the real minutes (12:05, 14:05, 16:05). The 12:05 really ends at Malnice.',
 sim('726', 120, 'Every 120, 1 bus: Postoloprty 12:05, 14:05, 16:05, 18:05, the loop takes 36 minutes. The 18:05 has no real bus.', I(PP, PP, '14:05', 103)))
CUR = '731'
line(CUR, [ZA, TV, TJ], 'The shift bus Žatec – Staňkovice – Triangle industrial zone. The real 18:08 runs on to Žatec, Červený hrádek, where 743, 744 and 745 stop.',
 exact('731', ZA, TJ, ['13:25', '16:23', '17:23'], ['14:08', '16:48', '18:08'], 107, 106, 1, na='Žatec', nz='Triangle-jih', extra='The bus turns at Triangle-jih in 1 minute at 16:47, as in the timetable.', kb=dict(lay=1, core_to=ZA)))
CUR = '732'; LT = 'Litvínov, náměstí Míru'; OM = 'Komořany, Obránců míru'
line(CUR, [ZA, 'Údlice, náměstí', CV, 'Jirkov, autobusové nádraží', 'Komořany', LT],
 'Žatec – Chomutov – Jirkov – Litvínov every hour, on the real minutes (four real buses leave Žatec 3 minutes earlier or 2 later), and a shift bus from Chomutov to the works at Komořany. '
 'Two faster buses between Žatec and Chomutov (14:03 out, 14:20 back) have no slot. The shift bus to Komořany at 13:50 is really the 13:06 of 565 from Chbany, which goes round by Vysoká Pec; the real 16:36 runs on to Litvínov and the 18:16 comes from there.',
 two('732', 60, ZA, LT, 33, 58, 129, 128, 3, na='Žatec', nz='Litvínov', ka=dict(core_to=CV), kb=dict(knot=CV, knot_at=[45], knot_rt=47, core_to=ZA)),
 sim('732 Komořany', 480, 'The shift bus, every 480, 1 bus: Chomutov 13:50, 16:36 to Komořany, Obránců míru, 29 minutes; Obránců míru 14:25, 18:16 back, 32 minutes.',
     I(CV, OM, ['13:50', '16:36'], 133), X(OM, CV, ['14:25', '18:16'], sp=124)))
LINES[CUR]['sim'][0]['legs'][1].pop('at', None)
CUR = '733'
line(CUR, [ZA, 'Velemyšleves', 'Havraň', MO], 'Žatec – Velemyšleves – Havraň – Most every hour, on the real minutes. On the way to Most every bus goes by Minice and Truzenice, as the real 14:33 does; back none does. One fast bus each way (Žatec 14:01, Most 14:20) has no slot.',
 two('733', 60, ZA, MO, 33, 40, 115, 116, 2, na='Žatec', nz='Most'))
CUR = '734'
line(CUR, [ZA, 'Bitozeves', 'Postoloprty', LN], 'Žatec – Postoloprty – Louny every hour, on the real minutes.', two('734', 60, ZA, LN, 5, 10, 113, 114, 2, na='Žatec', nz='Louny'))
CUR = '735'; EN, NH, PZS = 'Výškov, Počerady, Elna', 'Bitozeves, Nehasice', 'Postoloprty, železniční stanice'
line(CUR, [ZA, 'Bitozeves', PZS, 'Výškov', EN, NH],
 'The shift bus to the Počerady power station: one line from Žatec to Elna every two hours, one from Postoloprty and Nehasice at the real minutes. Really the 15:40 turns at Výškov, and there is a 12:30 only to Bitozeves, škola. '
 'The 13:11 from Postoloprty starts at Nehasice here, and the 15:12 from Elna, which really ends at Triangle-východ, runs to Nehasice.',
 two('735', 120, ZA, EN, '13:40', '14:39', 111, 112, 1, na='Žatec', nz='Elna', ka=dict(core_to='Bitozeves, škola'), kb=dict(knot='Bitozeves, škola', knot_at=['14:59'], knot_rt=20)),
 sim('735 Nehasice', 480, 'The real departures, every 480, 1 bus: Nehasice 12:49, 14:34 (Postoloprty 13:11, 14:56) to Elna, 36 minutes; Elna 14:05, 15:12 to Nehasice, 29 minutes. The bus turns at Nehasice in the same minute at 14:34, as in the timetable.',
     leg(NH, EN, None, sp=113, knot=PZS, knot_at=['13:11', '14:56'], knot_rt=22, notvia=[ZA], lay=0), X(EN, NH, ['14:05', '15:12'], sp=110, core_to='Bitozeves', notvia=[ZA])))
LINES[CUR]['sim'][0]['legs'][1].pop('at', None)
CUR = '738'
line(CUR, [ZA, 'Staňkovice, Tvršice', 'Lišany', PP], 'Žatec – Tvršice – Lišany – Postoloprty: 13:30 and 15:30, back 14:55. The 15:30 goes round by Levonice only on call; 726 stops there.',
 exact('738', ZA, PP, ['13:30', '15:30'], ['14:55', '16:10'], 103, 106, 1, na='Žatec', nz='Postoloprty', f=I, extra='The 16:10 has no real bus: it brings the bus back.'))
CUR = '739'
line(CUR, [ZA, 'Tuchořice', LNZ], 'Žatec – Liběšice – Tuchořice – Lipno – Louny every hour, on the real minutes. At Louny, railway station it is at :14 for the U12 to Most (:22) and leaves at :39 after the U12 from Most (in at :33). Only the buses from Louny stop at autobusové nádraží and Zahradní město. The 18:32 really ends at Louny, autobusové nádraží.',
 two('739', 60, ZA, LNZ, 32, 39, 117, 120, 2, na='Žatec', nz='Louny, railway station', ka=dict(core_to='Louny, Osvoboditelů')))
CUR = '741'; NC = 'Tuchořice, Nečemice'
line(CUR, [ZA, NC, 'Domoušice', PN], 'Žatec – Liběšice – Nečemice – Kounov – Domoušice – Pnětluky, one bus: four real departures from Žatec (12:13, 15:08, 17:08, 18:20) and three back, half of them only to Nečemice. Simplified: every two hours the whole way.',
 two('741', 120, ZA, PN, '15:08', '16:05', 109, 110, 1, na='Žatec', nz='Pnětluky', ka=dict(core_to=NC), kb=dict(knot=NC, knot_at=['16:19'], knot_rt=14)))
LINES[CUR]['sim'][0]['legs'][1].pop('at', None)
# ================================================================================================ Podbořany
CUR = '743'; LR = 'Libořice'
line(CUR, [ZA, 'Měcholupy', LR, 'Blšany, náměstí', PO], 'Žatec – Holedeč – Měcholupy – Blšany – Podbořany every two hours, and one more bus between Žatec and Libořice after school. Out every bus goes by Veletice and Letov; the real 17:00 and 19:00 go by Očihov instead, which is on 764. '
 'At Podbořany the 14:05 takes over from 745 from Lubenec.',
 two('743', 120, ZA, PO, '15:00', '14:05', 115, 116, 1, na='Žatec', nz='Podbořany'),
 exact('743 Libořice', ZA, LR, '14:00', '13:26', 113, 114, 1, lead='Every 480', f=I, na='Žatec', nz='Libořice', extra='The bus from Libořice really leaves at 13:50, 24 minutes later: two buses would be needed.', ka=dict(only=['14:00']), kb=dict(only=['13:50'])))
CUR = '744'; BL, SB = 'Blatno', 'Kryry, Stebno'
_o = ins(cut(127)[0], 'Petrohrad, Černčice', 'Petrohrad, Bílenec')
line(CUR, [ZAZ, PO, 'Kryry', SB, BL],
 'Žatec – Podbořany – Kryry – Petrohrad – Blatno every two hours, in the hours between 745, and two buses after school. On the way to Blatno every bus from Žatec goes by Milčeves and Bílenec, where only some real ones go; Bílenec has no bus back. At Blatno, railway station it is at 14:46 for the R25 to Plzeň (14:49) and leaves at 15:18 after the R25 from Plzeň (in at 15:09), every two hours. '
 'The real 15:28 ends at Podbořany and another bus goes on at 16:00; here the bus runs through. After school two buses each run in from Podbořany as 745 and leave Žatec again as 744; everyone gets off in Žatec. The bus of the 14:33 also runs the 19:00 from Podbořany to Blatno.',
 sim('744', 120, 'Every 120, 2 buses: Žatec 13:28, 15:28, 17:28, 19:28 to Blatno, 80 minutes; Blatno 13:16, 15:16, 17:16, 19:16 back, 72 minutes.',
     leg(ZAZ, BL, '13:28', stops=_o, rt=80, core_to=PO, lay=2), I(BL, ZAZ, '15:16', 120)),
 sim('744 + 745 Stebno', 480, 'The real departures, every 480, 1 bus: Podbořany 13:33 to Žatec as 745, 25 minutes; Žatec 14:03 to Stebno as 744, 64 minutes; Stebno 15:10 to Podbořany, 28 minutes.',
     as_line('745', X, PO, ZA, '13:33', sp=120), X(ZA, SB, '14:03', sp=119), X(SB, PO, '15:10', sp=118)),
 sim('744 + 745', 480, 'The real departures, every 480, 1 bus: Podbořany 14:33 to Žatec as 745, 25 minutes; Žatec 15:03 to Podbořany as 744, 26 minutes; Podbořany 19:00 to Blatno, 37 minutes; Blatno 19:40 back to Podbořany, 44 minutes. The 19:40 has no real bus: it brings the bus back. The 14:33 takes over from 767 from Valeč.',
     as_line('745', X, PO, ZA, '14:33', sp=124), X(ZA, PO, '15:03', sp=121), X(PO, BL, '19:00', sp=129), I(BL, PO, '19:40', 120, rt=44, only=['19:16'])))
CUR = '745'; LP, LE = 'Lubenec, Pražská', 'Lubenec, Ležky'
line(CUR, [ZAZ, PO, 'Vroutek', LP, LE],
 'Žatec – Podbořany – Lubenec every two hours; between Podbořany and Lubenec every hour, in turn to Pražská and to Ležky. One bus makes both: Žatec – Lubenec – Podbořany – Ležky – Žatec, and at Podbořany it starts again. '
 'The buses from Pražská leave 3 minutes earlier than the real ones, so that two buses are enough; all others are on the real minutes. At Lubenec 460345 to Blatno and Plasy (Plzeňský kraj) waits for this line at 14:22 and 15:24. Two buses to Žatec after school are on the card of 744.',
 sim('745', 120, 'Every 120, 2 buses: Žatec 12:28, 14:28, 16:28, 18:28 to Lubenec, Pražská, 56 minutes; Pražská 13:34, 15:34, 17:34, 19:34 to Podbořany, 23 minutes; Podbořany 12:00, 14:00, 16:00, 18:00 to Ležky, 29 minutes; Ležky 12:31, 14:31, 16:31, 18:31 to Žatec, 59 minutes.',
     I(ZAZ, LP, '14:28', 121), I(LP, PO, '13:34', 122, notvia=[ZA]), I(PO, LE, '14:00', 119, core_to=LP, notvia=[ZA]), I(LE, ZAZ, '14:31', 126, core_to=ZAZ)))
CUR = '750'
line(CUR, [PO, 'Krásný Dvůr', 'Čeradice', ZAZ], 'Podbořany – Krásný Dvůr – Čeradice – Žatec every two hours, on the real minutes.', two('750', 120, PO, ZAZ, '15:05', '14:05', 107, 106, 1, nz='Žatec, railway station'))
CUR = '751'; RO = 'Kadaňský Rohozec'
line(CUR, [ZA, 'Libědice', RD, RO], 'Žatec – Čeradice – Libědice – Radonice every two hours, on the real minutes or up to 3 minutes earlier. Every bus runs on to Kadaňský Rohozec, where really only the 15:02 goes. Radechov is served only on the way there, Pětipsy only on the way back. '
 'The short bus between Radonice and Libědice (13:35, back 14:07) has no slot; 565 passes Radonice at 13:50 and Libědice at 13:58.',
 sim('751', 120, 'Every 120, 1 bus: Žatec 13:02, 15:02, 17:02, 19:02 to Kadaňský Rohozec, 42 minutes; Kadaňský Rohozec 12:15, 14:15, 16:15, 18:15 (Radonice 6 minutes later) back, 45 minutes.',
     I(ZA, RO, '15:02', 111, core_to=RD), leg(RO, ZA, None, knot=RD, knot_at=['14:21'], knot_rt=6, lay=2, **glue(cut(112), cut(110)))))
CUR = '752'; BY = 'Nové Sedlo, Břežany'
line(CUR, [ZA, 'Nové Sedlo', BY], 'Žatec – Nové Sedlo – Břežany, two round trips in the afternoon. Both buses back go by Žabokliky and Sedčice, as the real 15:35 does; the 13:19 really goes straight by Libočany.',
 exact('752', ZA, BY, ['13:00', '15:15'], ['13:19', '15:35'], 103, 106, 1, na='Žatec', nz='Břežany', extra='The bus turns at Břežany in 1 minute at 13:18, as in the timetable.', kb=dict(lay=1)))
CUR = '755'; ST = 'Žiželice, Stroupeč'
line(CUR, [ZA, 'Žatec, Záhoří, rozcestí', ST], 'Žatec – Záhoří – Stroupeč, three round trips in the afternoon. Záhoří itself is served only on the way out.',
 exact('755', ZA, ST, ['12:40', '14:36', '16:05'], ['13:01', '14:57', '16:25'], 107, 110, 1, na='Žatec', nz='Stroupeč', extra='The bus turns at Stroupeč in 1 minute or less, as in the timetable.', kb=dict(lay=0)))
CUR = '762'; KZE = 'Podbořany, Kněžice'
line(CUR, [PO, 'Veliká Ves', KZE], 'The school bus of the villages north of Podbořany: out by Chotěbudice, Veliká Ves and Mory to Kněžice, back by Mory. Once in the morning, once at 12:47.',
 exact('762', PO, KZE, '12:47', '13:23', 103, 104, 1, na='Podbořany', nz='Kněžice', extra='The bus turns at Kněžice in 1 minute, as in the timetable.', kb=dict(lay=1)))
CUR = '764'; VC, MC = 'Měcholupy, Velká Černoc', 'Blšany, Malá Černoc'
line(CUR, [PO, 'Blšany, náměstí', MC, VC], 'Podbořany – Očihov – Blšany – Velká Černoc every two hours, on the real minutes. The 17:05 really ends at Malá Černoc; the 19:05 and the 18:25 back have no real bus.',
 two('764', 120, PO, VC, '15:05', '14:25', 107, 110, 1, ka=dict(core_to=MC)))
CUR = '766'; KR = 'Kralovice'
line(CUR, [PO, 'Petrohrad', 'Jesenice, náměstí', KR], 'Podbořany – Kryry – Petrohrad – Jesenice – Kralovice every two hours, on the real minutes; from Kralovice 2 minutes earlier, so that one bus is enough. With 744 there is a bus every hour between Podbořany and Petrohrad.',
 two('766', 120, PO, KR, '15:00', '14:00', 111, 110, 1))
CUR = '767'; VA = 'Valeč'
line(CUR, [PO, 'Vroutek', 'Vroutek, Skytaly', 'Vroutek, Vrbička', VA], 'Podbořany – Vroutek – Valeč on two roads: by Vrbička and by Skytaly. The bus goes out on one and back on the other, and the second time the other way round. The first one is at Podbořany a minute before the 14:33 to Žatec.',
 sim('767', 480, 'The real departures, every 480, 1 bus: Podbořany 13:40 by Vrbička, 24 minutes; Valeč 14:05 back by Skytaly, 27; Podbořany 15:50 by Skytaly, 26; Valeč 16:17 back by Vrbička, 25. The bus turns at Valeč in 1 minute, as in the timetable.',
     X(PO, VA, '13:40', sp=103), X(VA, PO, '14:05', sp=104, lay=1), X(PO, VA, '15:50', sp=105), X(VA, PO, '16:17', sp=106, lay=1)))
CUR = '768'; PR = 'Podbořanský Rohozec'; NP = 'Nepomyšl'
line(CUR, [PO, NP, PR, 'Vroutek'], 'Podbořany – Nepomyšl every hour, in turn on to Podbořanský Rohozec and by Dvérce to Vroutek, one bus for both, on the real minutes. The 15:05 really goes round by Krásný Dvůr, and the 16:05 turns at Dvérce.',
 sim('768', 120, 'Every 120, 1 bus: Podbořany 13:05, 15:05, 17:05, 19:05 to Podbořanský Rohozec, 19 minutes; back 13:35, 15:35, 17:35, 19:35, 20 minutes; Podbořany 12:05, 14:05, 16:05, 18:05 to Vroutek, 24 minutes; Vroutek 12:30, 14:30, 16:30, 18:30 back, 25 minutes. The bus turns at Vroutek in 1 minute, as in the timetable.',
     I(PO, PR, '13:05', 111), I(PR, PO, '13:35', 114), I(PO, 'Vroutek', '14:05', 113, core_to='Nepomyšl, Dvérce'), leg('Vroutek', PO, None, knot='Nepomyšl, Dvérce', knot_at=['14:37'], knot_rt=7, sp=116, lay=1)))
# ================================================================================================ coaches
CUR = '152101'; PF, M1 = 'Praha, ÚAN Florenc', 'Most, 1. náměstí'
line(CUR, [PF, LN, M1, 'Jirkov, autobusové nádraží', CV],
 'RegioJet coach Praha – Louny – Most – Jirkov – Chomutov, and straight from Louny to Chomutov and Jirkov. Between 12:00 and 20:00 seven real coaches leave Praha and five come back, all of those by Most. '
 'Simplified: one line by Most and one straight, each every two hours. Three real coaches from Praha end in Most (14:00, 16:30, and the 19:00, which goes by Chomutov and Jirkov) and one starts there (16:30).',
 sim('152101 Most', 120, 'Every 120, 3 coaches: Praha 12:00, 14:00, 16:00, 18:00 to Chomutov, 130 minutes; Chomutov 12:55, 14:55, 16:55, 18:55 back, 135 minutes.', I(PF, CV, '14:00', 11, core_to=M1), I(CV, PF, '14:55', 28)),
 sim('152101', 120, 'Every 120, 3 coaches: Praha 13:00, 15:00, 17:00, 19:00 straight to Chomutov and Jirkov, 115 minutes; empty to Chomutov, 10 minutes; Chomutov 13:55, 15:55, 17:55, 19:55 to Praha by Most, 135 minutes.',
     I(PF, 'Jirkov, autobusové nádraží', '15:00', 15, core_to=CV, notvia=['Rudolická']), empty('Jirkov, autobusové nádraží', CV, 10), I(CV, PF, '13:55', 24)), anchor='15:00')
CUR = '156100'
line(CUR, ['Praha, Hradčanská', 'Louny, Luna', ZA], 'Coach (Data Autotrans) Praha, Hradčanská – Louny – Žatec, once a day each way: Žatec 7:20, Praha 14:00.',
 sim('156100', 480, 'Every 480, 1 coach: Praha 14:00 to Žatec, 83 minutes; Žatec 7:26, 15:26 back. The coach to Praha really leaves at 7:20; 6 minutes later one coach is enough.',
     X('Praha, Hradčanská', ZA, '14:00', sp=1), leg(ZA, 'Praha, Hradčanská', '15:26', sp=2, lay=2), window=['13:00', '21:00']))
CUR = '421530'; PZL, MOT = 'Praha, Zličín', 'Praha, Nemocnice Motol'
line(CUR, [PZL, LN, 'Postoloprty', ZA, CV], 'Coach (Michal Pelc) Praha, Zličín – Louny – Postoloprty – Žatec – Chomutov, once a day each way in the afternoon; most stops are on request. Coming back it runs on from Zličín to Nemocnice Motol, where everyone gets off. '
 'In the morning there is one more each way, only as far as Žatec: Praha, Zličín 6:40 and Žatec 8:25.',
 sim('421530', 480, 'The real departures, every 480, 1 coach: Praha, Zličín 15:40 to Chomutov, 105 minutes; Chomutov 17:50 to Praha, Nemocnice Motol, 120 minutes; empty to Zličín, 13 minutes.',
     X(PZL, CV, '15:40', sp=104), X(CV, MOT, '17:50', sp=103), empty(MOT, PZL, 13)))

exec(open(os.path.join(ROOT, 'authoring', 'texts.py'), encoding='utf-8').read())
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

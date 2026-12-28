"""The line designs of the Teplicko · Mostecko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Set by hand on 23 Dec 2026 (regular timetable, read on Tuesday 12 January 2027) by registers/ULK/briefs/BRIEF.md: plain lines there and back, two rows, one pair of ends, on a plain interval with at
least the real number of departures each way 12:00-20:00 (I), or every 480 with the real departures where there are three or fewer and for shift, school and factory trips (X).
The road Osek - Duchcov - Teplice - Krupka / Dubí keeps its real joint minutes of the afternoon peak (13:30-17:00), when every line runs on the half hour or the hour: that is the hour the pattern stands for.
More than two rows only where the real bus alternates between two ends (484, every 120), where everyone gets off and the bus runs empty to its next stop (102), and where two lines change into each other at a
shared end and that saves a bus (105 + 107, 485 + 486, 491 + 492, 490 + 483, 524 + 501): four rows, everyone gets off at the shared end; 485 and 486 from Osek and 492 from Dubí stand 1 to 2 minutes off the real minute for turns of 2 minutes. A guest line has no card (line() without a sim).
Every decision with its counts is in method-check-2026-12-22.md.
Stop names are found by substring among the line's own stops, so a renamed stop stops the run. Edit and rerun scripts/run.py --audits (texts.py is read at the end)."""
import collections, json, os, sys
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
    if not hit and key in ALL: return key                              # a stop only the partner line serves (Osek, sídliště on 485)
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
    if sp and not ('stops' in k and 'rt' in k):          # the stops and the running time of one real trip, fr to to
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
COACHES = ('157710', '570923', '570930', '580916', '000481'); TROLLEY = [str(x) for x in range(101, 109)]
def B(n): w = 'coach' if CUR in COACHES else 'trolleybus' if CUR in TROLLEY else 'bus'; return f"{n} {w}{'es' if n > 1 else ''}"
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

TH, TB, PAN = 'Teplice, Hlavní nádraží', 'Teplice, Benešovo náměstí', 'Teplice, Panorama'
DN, ON, UL = 'Duchcov, nemocnice', 'Osek, Národní dům', 'Krupka, Unčín, U Lípy'
BI, LV, MN = 'Bílina, autobusové nádraží', 'Litvínov, nádraží', 'Most, nádraží'
KR, LA = 'Dubí, Krušnohorská', 'Dubí, lázně'

# ================================================================================================ the road Osek - Duchcov - Teplice - Krupka / Dubí (Doprava Teplice)
CUR = '480'; CH = 'Chlumec'
line(CUR, [KR, TH, 'Krupka, Bohosudov, železniční stanice', UL, CH],
 'Dubí – Teplice – Trnovany – Olympia – Krupka – Bohosudov – Unčín – Chlumec every hour, on the real minutes. At Krupka every bus goes by the industrial zones I and III, as the real 14:00, 17:00 and 18:00 do. '
 'The first and the last real buses start or end at Dubí, lázně, where 491 and 492 go. Two real buses of the afternoon (13:04, 17:52) also call at Dubí, Bystřice, škola.',
 two('480', 60, KR, CH, 0, 0, 127, 124, 2, na='Dubí, Krušnohorská'), anchor='15:00')

CUR = '481'; PR, BR, ZI = 'Proboštov, Přítkov', 'Bořislav', 'Žim'
line(CUR, [PR, TH, 'Bystřany, hřbitov', 'Rtyně nad Bílinou, Velvěty', BR, ZI],
 'Proboštov – Novosedlice – Teplice – Bystřany – Velvěty – Rtyně – Žalany – Bořislav every hour, in turn by Sezemice and Lelov and straight on to Žim, as the real buses do. Between Teplice and Proboštov it runs half an hour after 482. '
 'Malhostice has one real bus in the afternoon, the 13:27 from Bořislav; here every bus of the first line goes there on its way back. One real bus (Žim 14:21) also goes round by Řehlovice, which has the buses of Ústí.',
 two('481 Bořislav', 120, PR, BR, '14:29', '15:27', 115, 118, 1, na='Proboštov, Přítkov', nz='Bořislav'),
 two('481 Žim', 120, PR, ZI, '15:29', '16:36', 117, 124, 1, na='Proboštov, Přítkov', nz='Žim'), anchor='15:30')

CUR = '482'; PB, KO = 'Proboštov', 'Kostomlaty pod Milešovkou, náměstí'
line(CUR, [PR, TH, 'Bystřany, škola', 'Bžany', KO],
 'Proboštov – Novosedlice – Teplice – Bystřany – Úpořiny – Bžany – Kostomlaty pod Milešovkou every hour, on the real minutes. The real buses start and end in part at the stop Proboštov and in part one stop on at Přítkov, here all at Přítkov. '
 'A few turn at Velvěty instead of Kostomlaty (18:01 out, 12:17 and 19:23 back), where 481 runs every hour. From Přítkov no real bus stops at Proboštov; here 482 does, because five real ones start there.',
 two('482', 60, PR, KO, 59, 3, 125, 122, 2, na='Proboštov, Přítkov', nz='Kostomlaty', ka=dict(stops=[PR] + cut(125)[0], rt=49, core_to='Bystřany, škola'), kb=dict(stops=cut(122)[0] + [PR], rt=50, core_to='Proboštov, Přítkovská')), anchor='15:00')

CUR = '483'; VR = 'Krupka, Vrchoslav, točna'
line(CUR, [TB, TH, 'Krupka, stadion', VR], 'It is on the card of 490.')

CUR = '484'; HU, FO, HA = 'Krupka, Husitská', 'Krupka, Fojtovice', 'Háj u Duchcova, Dolní Háj'
line(CUR, [DN, TB, TH, 'Krupka, Bohosudov, městský úřad', HU, FO],
 'Duchcov – Zabrušany – Teplice – Krupka every hour, on the real minutes as far as Olympia: every other bus goes up to Horní Krupka and Fojtovice, the others turn at Husitská. From the main station to Olympia it leaves with 488, as in reality. '
 'Every bus goes by the industrial zones at Krupka, as the real ones do at the shift changes; the others need 5 minutes less there. Two school buses go round Osek and Háj u Duchcova; here only they stop at Dolní Háj and obecní úřad; the real 11:14 from Fojtovice, there at 12:29, has no slot.',
 sim('484', 120, 'Every 120, 3 buses, each in turn to both ends: Duchcov 13:29, 15:29, 17:29, 19:29 to Fojtovice, 79 minutes; Fojtovice 13:06, 15:06, 17:06, 19:06 back, 78 minutes; Duchcov 12:29, 14:29, 16:29, 18:29 to Husitská, 67 minutes; Husitská 12:17, 14:17, 16:17, 18:17 back, 67 minutes.',
     I(DN, FO, '15:29', 127, rt=79), I(FO, DN, '13:06', 122), I(DN, HU, '14:29', 115, core_to='Krupka, Bohosudov, městský úřad', notvia=[FO]), I(HU, DN, '14:17', 124, notvia=[FO])),
 sim('484 Osek', 480, 'The real school buses, every 480, 1 bus: Osek, Národní dům 12:35 and 13:03, a loop by Dolní Háj and Horní Háj, 13 minutes.', leg(ON, ON, ['12:35', '13:03'], sp=140, lay=2, core_to=HA)), anchor='15:30')

CUR = '485'; ST = 'Krupka, Soběchleby, točna'; OS = 'Osek, sídliště'
line(CUR, [ON, 'Košťany, náměstí', DN, TH, 'Krupka, Bohosudov, náměstí', 'Krupka, Bohosudov, železniční stanice', UL, ST],
 '485 Osek – Hrob – Košťany – Teplice – Sobědruhy – Krupka – Unčín – Soběchleby and 486 Osek – Duchcov – Lahošť – Teplice – Trnovany – Srbice – Krupka – Unčín, each every half hour. '
 'At Osek, sídliště everyone gets off and the bus goes on as the other line; the real ones do the same one stop earlier, at Národní dům. '
 'The buses to Osek are on the real minutes; from Osek 485 runs 1 minute and 486 2 minutes later than the real ones, which gives the bus 2 minutes to turn. '
 'At the main station 485 leaves for Osek with 491 to Duchcov, about a quarter of an hour after 486 and 492, as in reality. '
 'Simplified: the real 485 runs every half hour from 13:19 to 17:20 and every hour before and after that, and more than half of them turn at Unčín, U Lípy; here all run to Soběchleby. Eight real ones, most of them after 16:00, also go by Střelná, sídliště, where 492 and 524 stop. The extra 13:10 from Řetenice has no slot of its own; a 485 from Osek is there at 13:16. '
 'The real 486 runs every half hour from 13:35 to 16:36 and every hour before and after that, when 491 runs to Osek too. Only the real 12:03 and the buses after 17:00 go to Osek, sídliště; here all do. The evening ones to Soběchleby are on 485.',
 sim('485 + 486', 30, 'Every 30, 9 buses instead of 10 on two lines apart. As 485 Osek, sídliště :18 and :48 to Soběchleby, točna, 64 minutes; Soběchleby, točna :29 and :59 back, 64 minutes. '
     'As 486 Osek, sídliště :05 and :35 to Unčín, U Lípy, 60 minutes; Unčín, U Lípy :16 and :46 back, 60 minutes.',
     I(OS, ST, 18, stops=[OS] + cut(131)[0], rt=64, core_to=UL, knot=ON, knot_rt=2), I(ST, OS, 29, stops=cut(132)[0] + [OS], rt=64, core_to=ON, knot=UL, knot_rt=5),
     as_line('486', I, OS, UL, 5, stops=[OS] + cut(133, L='486')[0], rt=60, knot=ON, knot_rt=2), as_line('486', I, UL, OS, 16, stops=cut(146, L='486')[0] + [OS], rt=60, core_to=ON)), anchor='15:00')

CUR = '486'
line(CUR, [OS, DN, TH, 'Krupka, Bohosudov, železniční stanice', UL], 'It is on the card of 485.')

CUR = '488'; US = 'Ústí nad Labem, Severní Terasa'
line(CUR, [DN, TH, 'Krupka, rozcestí', 'Chlumec', US],
 'Duchcov – Jeníkov – Řetenice – Teplice – Olympia – Přestanov – Chlumec – Ústí nad Labem, Severní Terasa every hour, on the real minutes. The real 19:16 and 20:18 from Ústí run on to Osek, sídliště.',
 two('488', 60, DN, US, 28, 12, 121, 118, 3, na='Duchcov, nemocnice', nz='Ústí nad Labem'), anchor='15:00')

CUR = '490'; MO = 'Modlany'
line(CUR, [KR, TH, MO, TB, 'Krupka, stadion', VR],
 '490 Dubí – Mstišov – Teplice – Srbice – Modlany – Kvítkov – Teplice, Benešovo náměstí and back the same way, and 483 Teplice – Trnovany – Sobědruhy – Krupka – Vrchoslav, both every hour, on the real minutes. '
 'At Benešovo náměstí everyone gets off and the bus goes on as the other line 1 minute later, as the real ones do. In the timetable each round of 490 is two trips that meet at Modlany in the same minute; it is one bus. '
 'One real 483 each way goes by Rudné doly instead of the stop Sobědruhy.',
 sim('490 + 483', 60, 'Every 60, 3 buses instead of 4 on two lines apart. As 490 Dubí, Krušnohorská :36 to Benešovo náměstí, 55 minutes, at Modlany :07; as 483 Benešovo náměstí :32 to Vrchoslav, 23 minutes; Vrchoslav :57 back, 26 minutes; '
     'as 490 Benešovo náměstí :24 to Krušnohorská, 52 minutes, at Modlany :47.',
     I(KR, TB, 36, core_to=MO, **glue(cut(129, None, MO), cut(132, MO, TB))), as_line('483', I, TB, VR, 32, 117, lay=1), as_line('483', I, VR, TB, 57, 120),
     I(TB, KR, 24, core_to=MO, lay=1, **glue(cut(131, None, MO), cut(134, MO, KR)))), anchor='15:00')

CUR = '491'; SS = 'Košťany, Střelná, sídliště'
line(CUR, [LA, 'Novosedlice, pošta', TH, DN, 'Košťany, náměstí', SS],
 '491 Dubí – Novosedlice – Teplice – Lahošť – Duchcov and 492 Dubí – Bystřice – Novosedlice – Teplice – Košťany – Střelná, each every half hour. At Dubí, lázně everyone gets off and the bus goes on as the other line, as the real ones do. '
 '492 from Dubí runs 2 minutes later than the real one, which gives the bus 2 minutes to turn; all others are on the real minutes. '
 'With 486 there is a bus about every quarter of an hour between Teplice and Duchcov, with 485 between Teplice and Košťany; 491 and 492 together make one between Novosedlice and Teplice. '
 'Simplified: the real buses run every half hour from 13:06 to 17:04 (491) and from 13:17 to 16:48 (492) and every hour before and after that. The hourly 491 goes on to Osek, where here 486 runs every half hour; from 18:00 492 goes on to Hrob, which has 485 and 524.',
 sim('491 + 492', 30, 'Every 30, 7 buses instead of 8 on two lines apart. As 491 Dubí, lázně :06 and :36 to Duchcov, nemocnice, 44 minutes; Duchcov, nemocnice :02 and :32 back, 45 minutes. '
     'As 492 Dubí, lázně :19 and :49 to Střelná, sídliště, 48 minutes; Střelná, sídliště :17 and :47 back, 47 minutes.',
     I(LA, DN, 6, 129), I(DN, LA, 2, 130), as_line('492', I, LA, SS, 19, 129), as_line('492', I, SS, LA, 17, 132)), anchor='15:00')

CUR = '492'
line(CUR, [LA, 'Novosedlice, pošta', TH, 'Košťany, náměstí', SS], 'It is on the card of 491.')

CUR = '493'; MD = 'Moldava, Dolní Moldava'
line(CUR, [TH, 'Hrob', 'Mikulov', MD],
 'Teplice – Hrob – Mikulov – Nové Město – Moldava. The trains to Moldava run at weekends and on some working days, not on this one. The real buses leave Teplice at 12:13, 14:30, 17:13 and 19:58 (this one only to Mikulov; it has no slot) and Moldava at 13:00, 15:50 and 17:58. '
 'The real 13:00 from Moldava runs on to the industrial zone III at Krupka (14:06); the next one to Moldava starts there at 14:10.',
 sim('493', 480, 'The real departures, every 480, 1 bus: Teplice 12:13, 14:30, 17:13 to Dolní Moldava, 46 minutes; Dolní Moldava 13:01, 15:50, 18:01 back, 52 minutes. The real 13:00 and 17:58 leave 1 and 3 minutes later here, so that one bus is enough.',
     X(TH, MD, ['12:13', '14:30', '17:13'], sp=105), I(MD, TH, ['13:01', '15:50', '18:01'], 110, only=['13:00', '15:50', '17:58'])), anchor='15:00')

CUR = '494'
line(CUR, [TB, TH, 'Novosedlice, pošta', PR, KR],
 'Teplice – Novosedlice – Proboštov – Přítkov – Drahůnky – Běhánky – Dubí. Simplified: every hour all afternoon; the real buses run at these minutes from 13:28 to 16:58, four each way.',
 two('494', 60, TB, KR, 28, 58, 111, 114, 1, na='Benešovo náměstí', nz='Dubí, Krušnohorská', kb=dict(lay=1), extra='It turns at Krušnohorská in 1 minute, as in the timetable.'), anchor='15:00')

# ================================================================================================ MHD Teplice
CUR = '101'; NV, AN = 'Teplice, Nová Ves', 'Teplice, Anger'
line(CUR, [NV, TB, 'Teplice, Trnovany, Policie ČR', AN], 'Trolleybus Nová Ves – Benešovo náměstí – Šanov – Trnovany – Anger every half hour, on the real minutes. The real 19:24, 20:12 and 21:12 run on to Olympia.',
 two('MHD Teplice 101', 30, NV, AN, 24, 5, 99, 98, 3, nz='Anger', na='Nová Ves'), anchor='15:00')
CUR = '102'; HC, OL, SR = 'Teplice, Hudcov', 'Teplice, Olympia', 'Teplice, Srbická'
line(CUR, [HC, TB, TH, 'Teplice, Šanov II', OL, SR], 'Trolleybus Hudcov – Řetenice – Benešovo náměstí – main station – Šanov II – Trnovany – Sobědruhy – Olympia every half hour, on the real minutes. Everyone gets off at Olympia; the trolleybus starts back from Srbická, one stop before it.',
 sim('MHD Teplice 102', 30, 'Every 30, 4 trolleybuses: Hudcov :02 and :32 to Olympia, 47 minutes; empty to Srbická; Srbická :26 and :56 back, 50 minutes.', I(HC, OL, 2, 97), empty(OL, SR, 3), I(SR, HC, 26, 94)), anchor='15:00')
CUR = '103'; PC, SN = 'Teplice, Prosetice', 'Teplice, Šanov II'
line(CUR, [PC, TB, TH, SN], 'Trolleybus Prosetice – Benešovo náměstí – main station – Trnovany – Šanov II every half hour, on the real minutes. From 19:00 the real ones run on to Panorama, where 104 and 108 go.',
 two('MHD Teplice 103', 30, PC, SN, 29, 8, 97, 102, 3, na='Prosetice', nz='Šanov II'), anchor='15:00')
CUR = '104'; TO = 'Teplice, Řetenice, Tolstého'
line(CUR, [PAN, TB, 'Teplice, nemocnice', TO], 'Trolleybus Panorama – Šanov – Benešovo náměstí – hospital – Řetenice every half hour, on the real minutes. Until 13:30 the real ones turn at the hospital.',
 two('MHD Teplice 104', 30, PAN, TO, 2, 21, 99, 102, 3, na='Panorama', nz='Řetenice, Tolstého'), anchor='15:00')
CUR = '105'
line(CUR, [TO, 'Teplice, nemocnice', TB, AN], 'Trolleybus Řetenice – hospital – Benešovo náměstí – Trnovany – Anger every half hour, and between two rounds the same trolleybus runs as 107 to Prosetice. Both on the real minutes. At Řetenice, Tolstého everyone gets off: the 107 comes in 3 minutes before the 105 leaves, and the 105 5 minutes before the 107.',
 sim('MHD Teplice 105 + 107', 30, 'Every 30, 5 trolleybuses instead of 6 on two lines apart. As 105 Řetenice, Tolstého :10 and :40 to Anger, 26 minutes; Anger :25 and :55 back, 27 minutes. As 107 Řetenice, Tolstého :27 and :57 to Prosetice, 23 minutes; Prosetice :14 and :44 back, 23 minutes.',
     I(TO, AN, 10, 97), I(AN, TO, 25, 100), as_line('107', I, TO, 'Teplice, Prosetice', 27, 99), as_line('107', I, 'Teplice, Prosetice', TO, 14, 98)), anchor='15:00')
CUR = '106'; KL = 'Kladruby, náves'
line(CUR, [NV, 'Teplice, nemocnice', TB, 'Teplice, Trnovany, Bohosudovská', AN, PR, KL],
 'Trolleybus Nová Ves – Bílinská – hospital – Benešovo náměstí – Trnovany – Anger every half hour, on the real minutes. A second line runs every two hours from Kladruby to Proboštov, Přítkov; the real trolleybuses go there twice in the afternoon each way. '
 'No other line stops at Proboštov, hřiště and železniční zastávka.',
 two('MHD Teplice 106', 30, NV, AN, 7, 16, 105, 106, 4, na='Nová Ves', nz='Anger'),
 two('MHD Teplice 106 Proboštov', 120, KL, PR, '12:49', '13:56', 87, 88, 1, na='Kladruby', nz='Přítkov', ka=dict(knot=NV), kb=dict(core_to=NV)), anchor='15:00')
CUR = '107'
line(CUR, [TO, 'Teplice, nemocnice', TB, PC], 'It is on the card of 105.')
CUR = '108'
line(CUR, [NV, TB, 'Teplice, Trnovany', SN, PAN], 'Trolleybus Nová Ves – Benešovo náměstí – Trnovany – Šanov II – Panorama every half hour, on the real minutes.',
 two('MHD Teplice 108', 30, NV, PAN, 9, 19, 97, 100, 3, na='Nová Ves', nz='Panorama'), anchor='15:00')
CUR = '109'
line(CUR, [PC, TB, TH, 'Teplice, Trnovany, Somet', PAN], 'Bus Prosetice – Šanov – Benešovo náměstí – main station – Trnovany – Gagarinova – Panorama. '
 'Simplified: the real bus runs every hour from Prosetice 12:05 to 15:05 and at 17:05, five times, and four times back.',
 two('MHD Teplice 109', 90, PC, PAN, '15:05', '15:50', 23, 24, 1, na='Prosetice', nz='Panorama'), anchor='15:00')
CUR = '110'; DB, BU = 'Teplice, Doubravická', 'Teplice, Buzulucká'
line(CUR, [DB, TH, TB, BU], 'Bus Doubravická – Panorama – Šanov – main station – Benešovo náměstí – sports hall – Buzulucká every 40 minutes, on the real minutes. On football days it leaves out Na Stínadlech and the sports hall.',
 two('MHD Teplice 110', 40, DB, BU, '15:08', '14:59', 45, 42, 2, na='Doubravická', nz='Buzulucká'), anchor='15:00')

# ================================================================================================ Bílina and Duchcov
CUR = '501'
line(CUR, [BI, 'Světec, Chotějovice', DN, 'Osek, Kolonie', LV], 'It is on the card of 524.')

CUR = '503'; UP, HM, VZ = 'Světec, Úpoř', 'Hostomice, náměstí', 'Rtyně nad Bílinou, Velvěty, závod'
line(CUR, [BI, 'Ledvice, kino', HM, 'Ohníč', TH],
 'Bílina – Ledvice – Hostomice – Ohníč – Kladruby – Teplice, half an hour after 504 on the straight road. '
 'Simplified: every hour the whole way. The real buses run between Bílina and Teplice at 13:45 and 15:40 and back at 13:45, 15:45, 16:32 and 19:25; the others turn at Ledvice, Křemýž, Úpoř or Velvěty. '
 'The school bus to Úpoř (Bílina 13:00, back at 13:27) and the shift bus of the glassworks at Velvěty (Bílina 5:02, back at 14:14 by Bžany) are two buses in reality; here they are one line.',
 two('503', 60, BI, TH, 40, 45, 125, 124, 2, na='Bílina', nz='Teplice', ka=dict(core_to=HM), kb=dict(knot=HM)),
 sim('503 Velvěty', 480, 'Every 480, 1 bus: Bílina 13:00 (in the morning 5:00) by Úpoř (13:26) and Bžany to the glassworks at Velvěty, 52 minutes; Velvěty 14:14 back by Bžany and Úpoř (14:35), 42 minutes.',
     I(BI, VZ, '13:00', core_to=HM, stops=cut(119)[0] + cut(116, UP, HM)[0][1:] + cut(105, HM, VZ)[0][1:], rt=52),
     I(VZ, BI, '14:14', core_to=HM, stops=cut(120, VZ, HM)[0] + cut(119, HM, UP)[0][1:] + cut(116, UP, HM)[0][1:] + cut(120, HM, BI)[0][1:], rt=42)), anchor='15:00')

CUR = '504'; LO, HB = 'Louny, autobusové nádraží', 'Hrobčice'
line(CUR, [TH, 'Hostomice, náměstí', BI, HB, 'Raná', LO],
 'Teplice – Hostomice – Bílina – Hrobčice – Raná – Louny every hour, on the real minutes. Six real trips run only on one side of Bílina or Kozly (17:15 from Teplice, 18:04 from Kozly, 13:24 and 17:33 from Louny, 14:05 and 18:06 from Bílina). Mnichov and Charvatce are served only on call in reality.',
 two('504', 60, TH, LO, 15, 27, 123, 122, 3, na='Teplice', nz='Louny', ka=dict(core_to=BI), kb=dict(core_to='Raná')), anchor='15:00')

CUR = '506'; ME, MR = 'Měrunice', 'Měrunice, rozcestí'
line(CUR, [ME, HB, BI, 'Hostomice, náměstí', KO],
 'Kostomlaty pod Milešovkou – Světec – Hostomice – Bílina – Hrobčice – Měrunice every hour. South of Bílina the buses go one round by Razice and Tvrdín both ways and the next one out by Kučlín and back by Žichov and Mirošovice, as the real ones do in part. '
 'At Bílina it leaves for Kostomlaty 4 minutes after the train U1 from Most (:18) and comes in from there 7 minutes before the U1 to Most (:39).',
 two('506', 120, KO, ME, '16:07', '15:00', 126, 121, 1, na='Kostomlaty', nz='Měrunice', ka=dict(knot=BI)),
 two('506 Žichov', 120, KO, MR, '13:07', '14:00', 120, 135, 1, na='Kostomlaty', nz='Měrunice, rozcestí', ka=dict(core_to='Hrobčice, Razice', knot=BI)), anchor='15:00')

CUR = '508'; LK = 'Lukov'
line(CUR, [BI, HB, 'Hrobčice, Červený Újezd', LK],
 'Bílina – Hrobčice – Razice – Mukov – Červený Újezd – Lukov, back straight to Razice. Simplified: the real buses leave Bílina at 12:55, 14:00, 15:05 and 17:00 and Lukov at 13:35, 14:40, 15:40 and 17:34; here every hour with the same one bus. The first two real ones also call at PP II škola (on 506 Žichov).',
 two('508', 60, BI, LK, 3, 40, 111, 114, 1, na='Bílina', nz='Lukov', kb=dict(rt=21)), anchor='15:00')

CUR = '502'; ZN = 'Zabrušany, Želénky'
line(CUR, [TH, 'Teplice, Hudcov', KO],
 'After school, one bus: Teplice – Hudcov – Zabrušany – Želénky and back, then Teplice – Hudcov – Zabrušany – Hostomice – Světec – Kostomlaty and back. The third trip, Kostomlaty 13:49 to Velvěty, has no slot; 482 runs the same road at 14:03 as far as Úpořiny.',
 sim('502', 480, 'The real departures, every 480, 1 bus: Teplice 12:50 to Želénky, 19 minutes; Želénky 13:11 back, 20 minutes; Teplice 14:30 to Kostomlaty, 34 minutes; Kostomlaty 15:06 back, 35 minutes.',
     X(TH, ZN, '12:50', sp=105), X(ZN, TH, '13:11', sp=104), X(TH, KO, '14:30', sp=103), X(KO, TH, '15:06', sp=106)))

CUR = '586001'; PK, NS = 'Duchcov, U polikliniky', 'Duchcov, Nové sady'
line(CUR, [PK, DN, 'Duchcov, železniční stanice', NS], 'One bus there and back between U polikliniky, the hospital and the railway station, every hour from 12:55 to 18:35, on the real minutes. Simplified: here every bus runs on to Nové sady, the real one only twice in the afternoon; it stands at the station in that time.',
 two('MHD Duchcov', 60, PK, NS, 55, 25, 34, 33, 1, na='U polikliniky', nz='Nové sady', ka=dict(core_to='Duchcov, železniční stanice'), kb=dict(knot='Duchcov, železniční stanice')), anchor='15:00')

CUR = '587281'; LI = 'Bílina, sídliště ZCH Litoměřická'
line(CUR, [LI, BI, 'Bílina, poliklinika'], 'One loop from sídliště ZCH by the bus station, the square, Mírová and poliklinika and back by the bus station, always the same way round. With 283 it makes a bus every half hour; the real ones of 281, 282 and 283 together run 14 times between 12:00 and 20:00, every 22 to 56 minutes.',
 sim('MHD Bílina 281', 60, 'Every 60, 1 bus: Litoměřická :07, the loop takes 55 minutes.', I(LI, LI, 7, 19, core_to='Bílina, poliklinika')), anchor='15:30')
CUR = '587283'; VM, ZV, BZ = 'Bílina, VMG I', 'Chudeřice, závod', 'Bílina, Břežánská'
line(CUR, [VM, ZV, LI, BI], 'The same loop from sídliště ZCH half an hour after 281, and on both sides of it out by Chudeřice to the glassworks VMG I. The real bus runs from VMG I at 14:25 and 18:21 and from sídliště ZCH at 12:45 and 16:32. '
 'Every bus also calls at VMG I by kino and výkup, as the 16:32 and the 13:53 of 282 do.',
 sim('MHD Bílina 283', 60, 'Every 60, 2 buses: VMG I :25, Litoměřická :37, VMG I again :21, Litoměřická :43, back at VMG I :54; 89 minutes.',
     I(VM, VM, 25, core_to=LI, **glue(cut(11, VM, BZ), cut(13, BZ, ZV), cut(9, ZV, VM)))), anchor='15:00')

# ================================================================================================ Litvínov and Most
CUR = '521'; NC = 'Brandov, Na Čáře'
line(CUR, [LV, 'Nová Ves v Horách', 'Hora Svaté Kateřiny, náměstí', NC],
 'Litvínov – Nová Ves v Horách – Hora Svaté Kateřiny – Brandov. Most real buses run on from the border stop Na Čáře to Olbernhau in Saxony; only the part in Czechia is here. '
 'Simplified: every hour. The real buses leave Litvínov at 12:20, 14:25, 15:20, 16:20 and 18:20 and Brandov at 12:40, 14:20, 15:20, 16:40 and 19:21. At Litvínov it leaves 5 minutes after the U3 from Ústí and Teplice comes in (:15) and is back 9 minutes before the U3 to Teplice leaves (:25).',
 two('521', 60, LV, NC, 20, 20, 113, 114, 2, na='Litvínov', nz='Brandov, Na Čáře'), anchor='15:00')

CUR = '523'; CJ = 'Český Jiřetín'
line(CUR, [LV, 'Klíny, obecní úřad', CJ], 'Litvínov – Klíny – Fláje – Český Jiřetín every two hours, on the real minutes.',
 two('523', 120, LV, CJ, '14:35', '13:48', 107, 108, 1, na='Litvínov', nz='Český Jiřetín'), anchor='15:00')

CUR = '524'
line(CUR, [LV, 'Osek, Národní dům', 'Hrob', KR, 'Krupka, škola', UL, CH, DN, 'Světec, Chotějovice', BI],
 '524 Litvínov – Lom – Osek – Hrob – Dubí – Krupka – Chlumec and 501 Litvínov – Lom – Osek – Duchcov – Ledvice – Bílina, both every hour. At Litvínov everyone gets off and the bus goes on as the other line, as the real ones do in the afternoon. '
 '524 is on the real minutes. 501 is simplified: the real buses leave Bílina 1 to 6 minutes earlier and Litvínov 3 to 9 minutes later, one at 16:24; the minutes here save one bus. Every 501 goes by Ledvice, úpravna uhlí, as three real ones do. '
 'Four real shift buses of the early morning are not typed: Krupka, Unčín, U Lípy 4:39 to Litvínov, Záluží, Chempark, and from there at 5:14 to Chlumec (524); Duchcov, kino 4:36 to Chempark, and from there at 5:40 to Bílina (501). The trams of Most and Litvínov stop there (CHEMOPETROL on your map). The real 13:41 from Litvínov also goes by Hostomice, náměstí, where 503, 504 and 506 stop.',
 sim('524 + 501', 60, 'Every 60, 4 buses instead of 5 on two lines apart. As 524 Litvínov :20 to Chlumec, 59 minutes; Chlumec :36 back, 59 minutes. As 501 Litvínov :38 to Bílina, 48 minutes; Bílina :28 back, 50 minutes.',
     I(LV, CH, 20, 117), I(CH, LV, 36, 118), as_line('501', I, LV, BI, 38, stops=cut(122, LV, BI, L='501')[0], rt=48), as_line('501', I, BI, LV, 28, stops=cut(115, BI, LV, L='501')[0], rt=50)), anchor='15:00')

CUR = '525'; BZV = 'Braňany, závod'
line(CUR, [LV, 'Mariánské Radčice, otočka', BZV], 'Litvínov – Louka – Mariánské Radčice – Braňany every hour, on the real minutes. Simplified: after 15:00 the real buses turn at Mariánské Radčice, here all run to Braňany. The real 16:50 from Litvínov runs a quarter of an hour late against the others.',
 two('525', 60, LV, BZV, 35, 5, 119, 120, 1, na='Litvínov', nz='Braňany', ka=dict(core_to='Mariánské Radčice, otočka'), kb=dict(knot='Mariánské Radčice, otočka')), anchor='15:00')

CUR = '529'; LM, TV = 'Litvínov, náměstí Míru', 'Bitozeves, Triangle-východ'
line(CUR, [LM, 'Most, 1. náměstí', 'Havraň', TV], 'The shift bus Litvínov – Most – Havraň – industrial zone Triangle. An interval of four hours holds all shift changes: there at 4:58, 12:58, 16:58 and 20:58, back at 6:12, 14:12, 18:12 and 22:12, as in reality. '
 'Two real trips have no slot: 7:08 there and 8:00 back. The 16:30 back is on 543. The short 12:37 Most – Litvínov only brings the bus to its start.',
 two('529', 240, LM, TV, '12:58', '14:12', 105, 108, 1, na='Litvínov', nz='Triangle-východ', window=['12:00', '20:00']), anchor='15:00')

CUR = '543'
line(CUR, [MN, 'Most, 14. ZŠ', 'Havraň', TV],
 'The shift bus from the housing estates of Most to the industrial zone Triangle. The real one runs at 5:07 and 17:07 and back at 6:10 and 18:10; the 6:10 is on 529 here (6:12). The 16:30 back is a real bus of 529, by Triangle-sever and 1. náměstí; it then runs the 17:07 of 543, so here it is on this line.',
 sim('543', 480, 'Every 480, 1 bus: Most, nádraží 13:07 and 17:10 to Triangle-východ, 37 minutes; Triangle-východ 16:30 and 18:10 back, 38 minutes. The 13:07 comes with the real 5:07 of the morning; the real 17:07 leaves 3 minutes later here.',
     I(MN, TV, ['13:07', '17:10'], 105), I(TV, MN, ['16:30', '18:10'], 106, lines=['543', '529'], only=['16:30', '18:10'])), anchor='17:00')

CUR = '544'; SP = 'Strupčice'
line(CUR, [BZV, 'Obrnice', MN, 'Most, 1. náměstí', SP], 'Braňany – Želenice – Obrnice – Most – Strupčice every hour, on the real minutes. The first and the last real trips run only on one side of Most.',
 two('544', 60, BZV, SP, 1, 11, 117, 118, 2, na='Braňany', nz='Strupčice', ka=dict(core_to=MN), kb=dict(core_to='Most, 1. náměstí')), anchor='15:00')

CUR = '545'; BE, EL, OD = 'Bečov', 'Výškov, Počerady, Elna', 'Bělušice, Odolice, osada'; ST2, ZL, OB = 'Obrnice, štěrkovna', 'České Zlatníky', 'Obrnice'
line(CUR, [BE, 'Lužice', MN, 'Volevčice', EL, OD],
 'Bečov – Lužice – Most – Polerady – Volevčice – Počerady every hour, on the real minutes; every other bus from Počerady runs on to Bělušice and Odolice and comes back from there. The road Bečov – Volevčice is closed until 11 April 2027, so the line runs in two halves; from 12 April it runs Lužice – Most – Volevčice – Bečov – Odolice again. '
 'Every bus runs to the power station at Počerady, half of the real ones turn at Volevčice. Koporeč has one real bus this way, the 13:38 from Odolice; here all from Odolice call there. The buses that start and end at Bečov go by Havraň both ways, as the real 17:35 and 19:34 from Bečov and the 17:45 from Počerady do.',
 two('545', 120, BE, EL, '14:32', '13:34', 117, 128, 1, na='Bečov', nz='Počerady', ka=dict(stops=ins(ins(cut(117)[0], ST2, ZL), 'Čepirohy, Hrabák', 'Havraň'), rt=53, core_to='Volevčice'), kb=dict(stops=ins(ins(cut(128)[0], OB, ZL), 'Nemilkov', 'Havraň'), rt=54, knot='Volevčice')),
 two('545 Odolice', 120, OD, EL, '15:38', '14:34', 123, 120, 1, na='Odolice', nz='Počerady', ka=dict(stops=ins(cut(123)[0], 'Nemilkov', 'Lišnice, Koporeč') + [S(EL)], rt=52, core_to='Volevčice'), kb=dict(knot='Volevčice')), anchor='15:00')

# ================================================================================================ coaches
CUR = '157710'; PHO, L1 = 'Praha, Nádraží Holešovice', 'Most, 1. náměstí'
line(CUR, [PHO, L1, LV], 'Coach (Arriva) Praha – Most – Litvínov every hour, on the real minutes. Simplified: the real ones run six times to Litvínov and four times to Praha between 12:00 and 20:00. Towards Praha every coach goes by Louny, as three real ones do; towards Litvínov only the real 12:45 does. A coach of LinkBus (570930) runs on the same road.',
 two('157710', 60, PHO, LV, 45, 40, 19, 18, 4, na='Praha, Nádraží Holešovice', nz='Litvínov'), anchor='16:00')
CUR = '570930'; CI, HR = 'Litvínov, Citadela', 'Praha, Hradčanská'
line(CUR, [CI, L1, 'Louny, Luna', HR], 'Coach (LinkBus) Litvínov – Most – Louny – Praha on workdays: at 4:35 and 13:35 to Praha, at 7:45 and 16:15 back.',
 exact('570930', CI, HR, '13:35', '16:15', 3, 4, 1, na='Litvínov, Citadela', nz='Praha, Hradčanská'))
CUR = '570923'; CVA, FL = 'Chomutov, autobusové nádraží', 'Praha, ÚAN Florenc'
line(CUR, [CVA, L1, LO, FL], 'Coach (FlixBus) Praha – airport – Louny – Most / Chomutov, four times a day each way. It goes in turn by Most and Jirkov to Chomutov and by Chomutov and Jirkov to Most. The real 8:40 and 20:15 from Praha and the Most 4:30 and Chomutov 9:30 to Praha have no slot of their own.',
 exact('570923', FL, CVA, '13:15', '17:00', 8, 11, 1, na='Praha, Florenc', nz='Chomutov'),
 sim('570923 Most', 480, 'The real departures, every 480, 1 coach: Praha, Florenc 15:10 by Chomutov and Jirkov to Most, 150 minutes; Most, 1. náměstí 11:30 by Jirkov and Chomutov to Praha, 140 minutes. In the game it also leaves Most at 3:30 and 19:30 and Praha at 7:10 and 23:10.',
     X(FL, L1, '15:10', sp=10), X(L1, FL, '11:30', sp=7), window=['11:00', '19:00']))
CUR = '580916'; CE = 'Teplice, Celní'
line(CUR, [CE, TB, PHO], 'Coach (Arriva) Teplice – Praha every hour, on the real minutes. On workdays one more leaves Praha at 16:55; it has no slot, the next ones leave at 16:25 and 17:25.',
 two('580916', 60, CE, PHO, 0, 25, 13, 110, 3, na='Teplice, Celní', nz='Praha, Nádraží Holešovice'), anchor='16:00')
CUR = '000481'; BG = 'Brno, Benešova třída hotel GRAND'
line(CUR, [CE, FL, BG], 'Coach (FlixBus) Teplice – Praha – Brno – Bratislava, once a day each way. Only its part in Czechia is here.',
 sim('000481', 480, 'The real departures, every 480, 2 coaches: Teplice, Celní 5:25 to Brno, 265 minutes; Brno 15:10 back, 255 minutes. In the game it also leaves Teplice at 13:25 and 21:25 and Brno at 7:10 and 23:10.',
     X(CE, BG, '5:25', sp=3), X(BG, CE, '15:10', sp=4), window=['5:00', '16:00']))

exec(open(os.path.join(ROOT, 'authoring', 'texts.py'), encoding='utf-8').read())
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

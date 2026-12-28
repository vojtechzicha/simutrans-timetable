"""The line designs of the Děčínsko · Ústecko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 23 Dec 2026 (timetable of Tue 12 Jan 2027) by the rules of 18-22 Dec 2026 (kb/rules/bus-sheets.md, "Simplified cards", "Spacing on a shared road";
registers/ULK/briefs/BRIEF.md): plain lines there and back on an interval (I) with at least the real number of departures each way 12:00-20:00, or the real departures every 480 (N)
for 3 trips or fewer, school trips and peak buses. The reasoning of every line is in method-check-2026-12-22.md, every run-on in through-links.tsv.
Stop names are found by substring among the line's own stops, trips by their departure (o = away, e = back, as the trip numbers are odd or even), so a changed timetable stops the run.
Edit and rerun scripts/run.py --audits."""
import json, os, re, sys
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
    h = [t for t in T[L or CUR] if t['sp'] == sp]; assert len(h) == 1, (L or CUR, sp, len(h)); return h[0]
def o(clock, L=None, p=1):
    """the odd-numbered trip of the line that starts at this minute (e = the even-numbered one)"""
    m = lib.tmin(clock); h = [t['sp'] for t in T[L or CUR] if t['dep'] == m and t['sp'] % 2 == p]; assert len(h) == 1, (L or CUR, clock, p, h); return h[0]
def e(clock, L=None): return o(clock, L, 0)
def cut(sp, fr=None, to=None, L=None):
    """the stops of one real trip, from the first call at fr to the last call at to"""
    s = trip(sp, L)['S']; i = s.index(S(fr)) if fr else 0; j = len(s) - 1 - s[::-1].index(S(to)) if to else len(s) - 1
    return s[i:j + 1]
def mins(sp, fr=None, to=None, L=None):
    """the minutes of one real trip from the first call at fr to the last call at to"""
    t = trip(sp, L); s = t['S']; i = s.index(S(fr)) if fr else 0; j = len(s) - 1 - s[::-1].index(S(to)) if to else len(s) - 1
    return t['times'][j] - t['times'][i]
def clocks(sp, fr=None, to=None, L=None):
    """the minutes of one real trip at each stop of cut(sp, fr, to), counted from its first"""
    t = trip(sp, L); s = t['S']; i = s.index(S(fr)) if fr else 0; j = len(s) - 1 - s[::-1].index(S(to)) if to else len(s) - 1
    return [m - t['times'][i] for m in t['times'][i:j + 1]]
def glue(*parts):
    """one road from cuts of several real trips (sp, fr, to), each starting where the one before ends: stops= and rt="""
    st, rt, tt = [], 0, []
    for sp, fr, to in parts:
        c_ = cut(sp, fr, to); z = [rt + m for m in clocks(sp, fr, to)]; assert not st or st[-1] == c_[0], (st[-1], c_[0])
        st += c_[1:] if st else c_; tt += z[1:] if tt else z; rt += mins(sp, fr, to)
    return dict(stops=st, rt=rt, tt=tt)
def ins(stops, after, *new):
    """a stop list with stops put in after the first call at `after` (a stop some of the line's buses serve, others not)"""
    i = stops.index(S(after)); return stops[:i + 1] + [S(x) for x in new] + stops[i + 1:]
def leg(fr, to, at=None, sp=None, **k):
    d = dict(fr=S(fr), to=S(to))
    if sp:                                               # the stops and the running time of one real trip, fr to to
        if os.environ.get('SRC'): k['src'] = f"{trip(sp)['lic']}/{sp}"          # only for checking which trip a road comes from
        t = trip(sp); i = t['S'].index(d['fr']); j = len(t['S']) - 1 - t['S'][::-1].index(d['to'])
        if 'stops' not in k: k['tt'] = [m - t['times'][i] for m in t['times'][i:j + 1]]
        k.setdefault('stops', t['S'][i:j + 1]); k.setdefault('rt', t['times'][j] - t['times'][i])
    if at is not None:
        d['at'] = at if isinstance(at, list) else [at]
        if k.pop('exact', False): k['only'] = list(d['at'])       # a typed real trip: the leg reads only the trips at its own minutes
    for x in ('via', 'notvia', 'stops_via'):
        if x in k: k[x] = [S(v) for v in k[x]]
    for x in ('core_to', 'knot'):
        if x in k: k[x] = S(k[x])
    if at is None and 'knot_at' not in k: k['untimed'] = True
    d.update(k); return d
def leg8(L, *a, **k):
    """a leg run as another line: the bus changes number (its trips are read from that line)"""
    global CUR
    me, CUR = CUR, L
    try: return leg(*a, lines=[L], **k)
    finally: CUR = me
def N(*a, **k):
    """a row typed as the real trips at its minutes (every 480), a turn of at least 2 minutes before it"""
    return leg(*a, exact=True, **{'lay': 2, **k})
def I(*a, **k):
    """a row on a plain interval, a turn of at least 2 minutes before it"""
    return leg(*a, **{'lay': 2, **k})
def I8(L, *a, **k): return leg8(L, *a, **{'lay': 2, **k})
ALL = {s for tr in T.values() for t in tr for s in t['S']}
def C(key):
    try: return S(key)
    except AssertionError:
        assert key in ALL, f'{CUR} core {key}'; return key
def empty(fr, to, rt, note='empty, everyone gets off before it'):
    """an empty run back to where the next real trip starts (untimed: the bus leaves on arrival)"""
    return dict(fr=C(fr), to=C(to), untimed=True, rt=rt, stops=[C(fr), C(to)], note=note)
def sim(name, every, why, *legs, window=None):
    d = dict(name=name, every=every, legs=list(legs), why=why)
    if window or every == 480: d['window'] = window or ['12:00', '20:00']
    return d
def line(L, core, note, *sims, anchor=None):
    LINES[L] = dict(core=[C(x) for x in core], note=note, sim=list(sims), **({'anchor': anchor} if anchor else {}))


AN, HL, MY = 'Děčín, autobusové nádraží', 'Děčín, hlavní nádraží', 'Děčín, Myslbekova'
UM, UH, UD = 'Ústí nad Labem, Mírové náměstí', 'Ústí nad Labem, hlavní nádraží', 'Ústí nad Labem, Divadlo'
VA, RZ, RX, KL = 'Varnsdorf, autobusové nádraží', 'Rumburk, železniční stanice', 'Rumburk, Bytex 01', 'Krásná Lípa, náměstí'
LIB, PR = 'Libouchec, obecní úřad', 'Česká Kamenice, Pražská'

# ------------------------------------------------------------------------------------------------ town lines of Děčín
CUR = '201'; CH, NE, PN = 'Děčín, Chrochvice', 'Děčín, Nemocnice', 'Děčín, Pod Nemocnicí'
line(CUR, [CH, HL, MY, NE, PN],
 'Chrochvice – Želenice – bus station – railway station – Masarykovo náměstí – hospital (Nemocnice), the main line of the town with 202; between the railway station and Myslbekova the two leave 5 minutes apart, both ways. '
 'The real buses run at these minutes 12:38–16:38 and every 15 to 20 minutes later. Every bus goes on to Pod Nemocnicí, 1 minute further, where six of the real 39 end.',
 sim('MHD Děčín 201', 10, 'Every 10, 7 buses: Chrochvice :08, :18, :28 …, 31 minutes; Pod Nemocnicí :01, :11, :21 …, 33 minutes, 1 minute after the real ones.', I(CH, PN, 8, sp=o('13:28'), core_to=NE), I(PN, CH, 1, sp=e('14:10'), knot=NE)), anchor='15:00')

CUR = '202'; BY, SM, KA, BZ, HO = 'Děčín, Bynov', 'Děčín, Staré Město', 'Děčín, Kaufland', 'Děčín, Březová', 'Děčín, Horní Oldřichov'
line(CUR, [BY, 'Děčín, Prokopa Holého', MY, SM],
 'Bynov – Teplická – railway station – Masarykovo náměstí – Staré Město, 5 minutes after 201 between the railway station and Myslbekova. The buses pass either Kaufland or Březová, and some of those to Bynov go round by Horní Oldřichov; here every second bus does. '
 'The real buses run at these minutes 12:46–16:50 and every 15 to 20 minutes later.',
 sim('MHD Děčín 202', 20, 'One line with four rows, every 20, together every 10, 7 buses. Bynov :16, :36, :56 by Kaufland, 27 minutes; Staré Město :10, :30, :50 back by Kaufland and Horní Oldřichov, 31 minutes; Bynov :06, :26, :46 by Březová, 27 minutes; Staré Město :00, :20, :40 back by Březová, 26 minutes.',
     I(BY, SM, 16, sp=o('14:26'), via=[KA]), I(SM, BY, 10, sp=e('13:10'), via=[KA]), I(BY, SM, 6, sp=o('14:16'), via=[BZ]), I(SM, BY, 0, sp=e('13:20'), via=[BZ])), anchor='15:00')

CUR = '204'; LE, BR, BS = 'Děčín, Letná', 'Děčín, Březiny', 'Děčín, Březiny, sídliště'
line(CUR, [LE, HL, MY, 'Děčín, Březiny, Libverda', BR, BS],
 'Letná – bus station – railway station – Masarykovo náměstí – Východní nádraží – Březiny every half hour, and once an hour bus station – 28. října – Březiny, sídliště, all on the real minutes. The real 14:16 from Letná to the bus station has no slot.',
 sim('MHD Děčín 204', 30, 'Every 30, 2 buses: Letná :06, :36, 24 minutes; Březiny :05, :35, 23 minutes.', I(LE, BR, 6, sp=o('15:06')), I(BR, LE, 5, sp=e('15:05'))),
 sim('MHD Děčín 204 sídliště', 60, 'Every 60, 1 bus: bus station :58, 20 minutes; Březiny, sídliště :20, 20 minutes. The real ones run 12:13–16:20.', I(AN, BS, 58, sp=o('14:58')), I(BS, AN, 20, sp=e('15:20'))), anchor='15:00')

CUR = '208'; VV = 'Děčín, Velká Veleň'
line(CUR, [AN, MY, 'Děčín, Boletice nad Labem, škola', VV],
 'Bus station – Křešice – Boletice – Velká Veleň. The real buses leave the bus station at 13:11, 14:55, 16:15, 17:35 and 19:20 and Velká Veleň at 13:50, 15:31, 16:51, 18:11 and 19:55. The 13:11 also calls at Kaufland and Březová and the 13:50 at Kaufland, where 202 and 209 stop.',
 sim('MHD Děčín 208', 80, 'Every 80, 1 bus: bus station 12:15, 13:35, 14:55, 16:15, 17:35 …, 32 minutes; Velká Veleň 12:51, 14:11, 15:31, 16:51, 18:11 …, 32 minutes.', I(AN, VV, '14:55', sp=o('14:55')), I(VV, AN, '15:31', sp=e('15:31'))), anchor='15:00')

CUR = '209'; NK, NB = 'Děčín, Nebočady, konečná', 'Děčín, Nebočady'
line(CUR, [AN, MY, 'Děčín, Křešice škola', NB, NK],
 'Bus station – Křešice – Boletice – Nebočady, 24 buses a direction 12:00–20:00 as really; only the way back goes through Boletice, sídliště. One real bus in four goes round by Kaufland and Březová (Kaufland alone on the way back), here every second one. '
 'Simplified: the real buses leave at no fixed interval, 3 to 40 minutes apart. At Nebočady everyone gets off at konečná and the bus starts again at the stop Nebočady, as in the timetable.',
 sim('MHD Děčín 209', 40, 'One line with four rows, every 40, together every 20, 3 buses. Bus station 13:07, 13:47, 14:27, 15:07 … straight, 23 minutes; Nebočady 12:57, 13:37, 14:17, 14:57 … back, 26 minutes; bus station 13:27, 14:07, 14:47, 15:27 … by Kaufland, 28 minutes; Nebočady 13:17, 13:57, 14:37, 15:17 … back by Kaufland, 28 minutes.',
     I(AN, NK, '14:27', sp=o('14:27'), notvia=[KA]), I(NB, AN, '14:17', sp=e('15:01'), notvia=[KA]), I(AN, NK, '14:07', sp=o('14:06'), via=[KA]), I(NB, AN, '14:37', sp=e('17:07'), via=[KA])), anchor='15:00')

CUR = '210'; KS, JA, MX = 'Děčín, Krásný Studenec', 'Děčín, Jalůvčí', 'Děčín, Maxičky'
line(CUR, [KS, HL, 'Děčín, Jalůvčí, rozcestí', JA, MX],
 'Krásný Studenec – railway station – Přípeř, and from there in turn to Jalůvčí and to Maxičky. Every bus runs the whole road; five real ones from Krásný Studenec end at the railway station and four towards Přípeř start there or at the bus station.',
 sim('MHD Děčín 210 Jalůvčí', 60, 'Every 60, 1 bus: Krásný Studenec :04, 18 minutes; Jalůvčí :30, 18 minutes. The real 15:04, 16:04 and 15:30–18:30 are exact.', I(KS, JA, 4, sp=o('15:04'), core_to=HL, notvia=[MX]), I(JA, KS, 30, sp=e('15:30'))),
 sim('MHD Děčín 210 Maxičky', 60, 'Every 60, 1 bus: Krásný Studenec :39, 23 minutes; Maxičky :05, 23 minutes. The real 15:39, 16:39 and 15:05–18:05 are exact.', I(KS, MX, 39, sp=o('15:39')), I(MX, KS, 5, sp=e('16:05'))), anchor='16:00')

CUR = '212'; BL, FO = 'Děčín, Bělá', 'Děčín, Folknáře'
line(CUR, [BL, 'Děčín, Prokopa Holého', MY, FO],
 'Bělá – Teplická – railway station – Masarykovo náměstí – Folknáře. Every bus runs the whole road (four real ones from Bělá end at the railway or the bus station) and goes by Čechy on the way back, as seven of the real twelve do.',
 sim('MHD Děčín 212', 30, 'Every 30, 2 buses: Bělá :05, :35, 24 minutes; Folknáře :03, :33, 28 minutes.', I(BL, FO, 5, sp=o('14:05'), core_to=HL), I(FO, BL, 3, sp=e('14:33'))), anchor='15:00')

CUR = '214'; SR, PO = 'Děčín, Škrabky', 'Děčín, Podskalí'
line(CUR, [SR, HL, 'Děčín, Tyršova', 'Děčín, Loubí, I', PO],
 'Škrabky – railway station – Tyršova – Loubí – Podskalí. Simplified: the real buses leave Škrabky at 12:25, 13:25, 14:38, 15:07, 15:32, 16:00, 16:59, 17:27 and 18:34, five of them only to the railway or the bus station; here every bus runs the whole road. 434 and 438 also stop in Loubí.',
 sim('MHD Děčín 214', 45, 'Every 45, 2 buses: Škrabky 12:25, 13:10, 13:55, 14:40, 15:25, 16:10 …, 23 minutes; Podskalí 12:37, 13:22, 14:07, 14:52, 15:37, 16:22 …, 21 minutes.', I(SR, PO, '13:10', sp=o('13:25'), core_to=HL), I(PO, SR, '14:07', sp=e('15:37'), knot='Děčín, Loubí, I')), anchor='15:00')

CUR = '218'
line(CUR, [AN, 'Děčín, Prokopa Holého', 'Děčín, Horní Oldřichov'], 'Bus station – Teplická – Na Vyhlídce – Horní Oldřichov every hour, on the real minutes (6:49–18:00). 202 also goes through Horní Oldřichov on its way to Bynov.',
 sim('MHD Děčín 218', 60, 'Every 60, 1 bus: bus station :38, 20 minutes; Horní Oldřichov :00, 11 minutes.', I(AN, HO, 38, sp=o('14:38')), I(HO, AN, 0, sp=e('15:00'))), anchor='15:00')

CUR = '237'
line(CUR, [CH, 'Děčín, Dopravní podnik', 'Děčín, Desta', HL],
 'Chrochvice – Dopravní podnik – Kotva – Desta – railway station and bus station, past the factories on the left bank. Simplified: eight real buses out and seven back 12:00–20:00, most at :00, :35 or :10, :40. '
 'Every bus calls at Kotva, 1 to 3 minutes longer, really the 15:01 and the 17:10. Not typed: the two buses that start at Dopravní podnik (14:15, 14:35), and the 14:01 that runs on to the hospital and the 12:58 that starts at Kamenická.',
 sim('MHD Děčín 237', 60, 'Every 60, 1 bus: Chrochvice :35 to the bus station, 23 minutes; railway station :10 (bus station :11), 21 minutes. Everyone gets off at the bus station and the bus starts again at the railway station.',
     I(CH, AN, 35, sp=o('15:01'), core_to=HL), I(HL, CH, 10, sp=e('17:10'), lay=4)), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Varnsdorf, Rumburk, Šluknov
CUR = '191'; VN, VK = 'Varnsdorf, nemocnice', 'Varnsdorf, Kaufland'
line(CUR, [VN, VA, VK],
 'Hospital – Horská – bus station – Východní škola – Kaufland, twice each way in the afternoon and hourly in the morning (5:28–10:27). Until 30 June 2027 the buses go by pošta instead of poliklinika; that road is typed.',
 sim('MHD Varnsdorf 191', 480, 'Kaufland 13:28 and 14:28, 21 minutes; hospital 14:07 and 15:07, 20 minutes; 1 bus, which turns at Kaufland in 1 minute, as in the timetable.', N(VN, VK, ['14:07', '15:07'], sp=o('14:07')), N(VK, VN, ['13:28', '14:28'], sp=e('14:28'), lay=1)))

CUR = '401'; JE, VZ = 'Jiříkov, Elitex', 'Varnsdorf, Žitavská'
line(CUR, [JE, RZ, RX, VA, VZ],
 'Jiříkov – Filipov – Rumburk – Horní Jindřichov – Varnsdorf every hour. The real bus comes from Ebersbach and runs on to Großschönau, and between Rumburk and Varnsdorf it goes through Seifhennersdorf, all in Saxony; only the Czech stops are typed, with the real times between them. '
 'From Žitavská the real bus leaves at :28; here at :31, which needs 2 buses instead of 3.',
 sim('401', 60, 'Every 60, 2 buses: Jiříkov :38 (Rumburk :54), 51 minutes; Varnsdorf, Žitavská :31 (bus station :42), 50 minutes.', I(JE, VZ, 38, sp=o('14:38')), I(VZ, JE, 31, sp=e('15:28'))), anchor='15:00')

CUR = '402'
line(CUR, [VA, 'Rybniště, pošta', 'Chřibská, náměstí', PR, 'Markvartice', AN],
 'Varnsdorf – Rybniště – Chřibská – Česká Kamenice – Markvartice – Děčín every hour, on the real minutes. At Chřibská, náměstí the buses of both directions (:28 and :30), 409 (in :25, out :33) and 434 meet.',
 sim('402', 60, 'Every 60, 4 buses: Varnsdorf, bus station :55, 82 minutes; Děčín, bus station :38, 84 minutes.', I(VA, AN, 55, sp=o('14:55')), I(AN, VA, 38, sp=e('14:38'))), anchor='15:00')

CUR = '403'; KP, RY = 'Chřibská, Krásné Pole', 'Rybniště, železniční stanice'
line(CUR, [VA, 'Horní Podluží, křižovatka', RY, KP],
 'Varnsdorf – Dolní Podluží – Rybniště every hour, every second bus on through Chřibská to Krásné Pole, on the real minutes (12:20–18:04). Until 30 June 2027 the buses go by pošta in Varnsdorf; that road is typed. '
 'The real 14:02 from Rybniště also calls at Jiřetín (402) and at TOS (407), and the 17:10 from Krásné Pole ends at Rybniště.',
 sim('403', 120, 'Every 120, 1 bus: Varnsdorf 12:20, 14:20, 16:20, 18:20, 49 minutes; Krásné Pole 13:10, 15:10, 17:10, 19:10, 42 minutes. It turns at Krásné Pole in 1 minute, as in the timetable.', I(VA, KP, '14:20', sp=o('14:20')), I(KP, VA, '15:10', sp=e('15:10'), lay=1)),
 sim('403 Rybniště', 120, 'Every 120, 1 bus: Varnsdorf 13:20, 15:20, 17:20, 19:20, 35 minutes; Rybniště 12:04, 14:04, 16:04, 18:04, 28 minutes.', I(VA, RY, '15:20', sp=o('15:20'), notvia=[KP]), I(RY, VA, '16:04', sp=e('16:04'))), anchor='15:00')

CUR = '404'; DO = 'Doubice, obecní úřad'
line(CUR, [RX, 'Staré Křečany, obecní úřad', KL, DO],
 'Rumburk – Staré Křečany – Krásná Lípa – Kyjov – Doubice. Simplified: the real buses leave Rumburk at 13:31 and 17:36 (to Krásná Lípa), Staré Křečany at 16:15 (to Doubice), Krásná Lípa at 12:48, 15:27, 17:08 and 18:58; here every bus runs the whole road. '
 'At Krásná Lípa the bus from Rumburk (:56) meets 407 to Varnsdorf (:59).',
 sim('404', 120, 'Every 120, 1 bus: Rumburk, Bytex 13:31, 15:31, 17:31, 19:31 (Krásná Lípa :56), 40 minutes; Doubice 12:41, 14:41, 16:41, 18:41 (Krásná Lípa :00), 44 minutes.',
     I(RX, DO, '13:31', core_to='Staré Křečany, obecní úřad', **glue((o('13:31'), RX, KL), (o('16:15'), KL, DO))), I(DO, RX, '14:41', sp=e('16:49'), knot=KL, knot_rt=19, core_to='Staré Křečany, obecní úřad')), anchor='15:00')

CUR = '406'; LO, DP = 'Lobendava', 'Dolní Poustevna, železniční stanice'
line(CUR, [LO, DP],
 'Lobendava – Horní Poustevna – Dolní Poustevna. The real buses leave Lobendava at 13:30, 14:30 and 15:30 and Dolní Poustevna at 12:16, 14:16, 15:16 and 16:16. The 14:30 and the 15:16 run an hour from a slot.',
 sim('406', 120, 'Every 120, 1 bus: Lobendava 13:30, 15:30, 17:30, 19:30, 11 minutes; Dolní Poustevna 12:16, 14:16, 16:16, 18:16, 11 minutes.', I(LO, DP, '13:30', sp=o('13:30')), I(DP, LO, '14:16', sp=e('14:16'))), anchor='14:30')

CUR = '407'; NR, TO = 'Staré Křečany, Brtníky, Na růžku', 'Varnsdorf, TOS'
line(CUR, [NR, KL, VA, 'Varnsdorf, železniční stanice', TO],
 'Brtníky – Vlčí Hora – Krásná Lípa – Studánka – Varnsdorf every hour, on the real minutes. Every bus runs on from the railway station to the factory TOS, 5 minutes further, as really the 13:59 and the 14:38 do. Until 30 June 2027 the buses go by pošta in Varnsdorf; that road is typed. '
 'The real 18:33 ends at Krásná Lípa and the 13:59 and the 18:59 start there.',
 sim('407', 60, 'Every 60, 2 buses: Brtníky :43 (Krásná Lípa :59), 43 minutes; TOS :28 (railway station :33, Krásná Lípa :58), 45 minutes.', I(NR, TO, 43, sp=o('14:38'), knot=KL, knot_rt=16, core_to=VA), I(TO, NR, 28, sp=e('14:28'), knot='Varnsdorf, železniční stanice', core_to=KL)), anchor='15:00')

CUR = '408'; MI, RB = 'Mikulášovice, střední-škola', 'Šluknov, Rožany, Bytex'
line(CUR, [MI, 'Velký Šenov, náměstí', 'Šluknov, zámek, terminál', RB],
 'Mikulášovice – Velký Šenov – Janovka – Císařský – Šluknov – Rožany every hour, on the real minutes. Every bus runs on from Šluknov to Rožany, 5 minutes further, as really the 14:34 does; no other bus goes there. '
 'Towards Šluknov the bus takes the straight road by U rybníčku, back it goes by Stap, Vilémov and the station Mikulášovice dolní nádraží, as most of the real ones do. The real 13:34 goes by Vilémov on the way there too. The real buses run 13:34–17:34, five each way.',
 sim('408', 60, 'Every 60, 1 bus: Mikulášovice :34, 24 minutes; Rožany :59 (Šluknov :04), 31 minutes. It turns at Rožany in 1 minute, as in the timetable.', I(MI, RB, 34, sp=o('14:34'), core_to='Velký Šenov, Janovka'), I(RB, MI, 59, sp=e('14:59'), lay=1, knot='Velký Šenov, Janovka', knot_rt=13)), anchor='15:00')

CUR = '409'; CN, HP = 'Chřibská, náměstí', 'Horní Podluží, železniční zastávka'
line(CUR, [CN, KL, RX, RZ, 'Mikulášovice, střední-škola', DP],
 'Chřibská – Rybniště – Krásná Lípa – Rumburk – Brtníky – Mikulášovice – Vilémov – Dolní Poustevna every hour, on the real minutes. Between Krásná Lípa and Rumburk five short trips run beside it: Horní Podluží 14:04, Krásná Lípa 15:18, back from Rumburk, Bytex 13:30, 14:35 and 15:35; they have a line of their own.',
 sim('409', 60, 'Every 60, 3 buses: Chřibská :33 (Rumburk :04), 76 minutes; Dolní Poustevna :07 (Rumburk :53), 78 minutes.', I(CN, DP, 33, sp=o('14:33')), I(DP, CN, 7, sp=e('14:07'))),
 sim('409 Horní Podluží', 480, 'Rumburk, Bytex 13:30, 14:35 and 15:35, 26 minutes; Horní Podluží 14:04, 15:03 and 16:03 (Krásná Lípa 14:20, 15:19, 16:19), 26 minutes; 1 bus. The real 14:35 and 15:35 end at Krásná Lípa, the 15:18 starts there, and the 16:03 has no real bus.',
     I(RX, HP, ['13:30', '14:35', '15:35'], sp=e('13:26'), core_to=KL, notvia=[CN]), I(HP, RX, ['14:04', '15:03', '16:03'], sp=o('14:04'), knot=KL, notvia=[CN])), anchor='15:00')

CUR = '410'; VX, LS = 'Varnsdorf, železniční stanice', 'Lobendava, Severní'
line(CUR, [VX, VA, RZ, 'Jiříkov, náměstí', 'Šluknov, zámek, terminál', 'Velký Šenov, náměstí', LO, LS],
 'Varnsdorf – Studánka – Rumburk – Jiříkov – Šluknov – Velký Šenov – Lobendava every hour, on the real minutes. Every bus runs to Lobendava, Severní, really the 13:09 and the 15:09; the 16:09, 18:09, 17:44 and 19:44 end or start at Velký Šenov. '
 'Between Varnsdorf and Rumburk five extra trips after school have a line of their own.',
 sim('410', 60, 'Every 60, 3 buses: Varnsdorf, railway station :09 (bus station :17, Rumburk :38), 76 minutes; Lobendava, Severní :30 (Rumburk :19), 77 minutes.', I(VX, LS, 9, sp=o('13:09'), core_to='Šluknov, zámek, terminál'), I(LS, VX, 30, sp=e('14:30'), knot='Velký Šenov, náměstí', knot_rt=14)),
 sim('410 Rumburk', 480, 'Varnsdorf, bus station 13:02, 14:11 and 14:36, 15 minutes; Rumburk, railway station 13:49, 14:33 and 14:53, 16 minutes; 2 buses. Exact but for the 13:49, which has no real bus and brings the first one back.',
     I(VA, RZ, ['13:02', '14:11', '14:36'], sp=o('14:11'), notvia=[VX]), I(RZ, VA, ['13:49', '14:33', '14:53'], sp=e('14:33'), notvia=[VX])), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Česká Kamenice, Benešov nad Ploučnicí
CUR = '421'; SK = 'Srbská Kamenice, křižovatka'
line(CUR, [PR, 'Janská, prodejna', SK],
 'Česká Kamenice – Janská – Srbská Kamenice. The real buses leave Česká Kamenice at 14:05, 15:05, 16:15 and 18:10 and Srbská Kamenice at 14:22, 15:22 and 16:32; the 15:05 and the 15:22 run an hour from a slot. In Česká Kamenice the bus comes in at :35, 7 minutes before 422 to Kunratice.',
 sim('421', 120, 'Every 120, 1 bus: Česká Kamenice 12:05, 14:05, 16:05, 18:05, 14 minutes; Srbská Kamenice 12:22, 14:22, 16:22, 18:22, 13 minutes.', I(PR, SK, '14:05', sp=o('14:05')), I(SK, PR, '14:22', sp=e('14:22'))), anchor='15:00')

CUR = '422'; BE, KE, ST = 'Benešov nad Ploučnicí, železniční stanice', 'Česká Kamenice, Kerhartice', 'Kunratice, Studený'
line(CUR, [BE, 'Markvartice', KE, PR, ST],
 'Benešov nad Ploučnicí – Markvartice – Veselé – Kerhartice – Česká Kamenice – Kunratice – Studený. Simplified: the real buses run pieces of this road: Benešov 14:10 to Česká Kamenice, back 15:25; Kerhartice 12:34 to Studený, 13:34 and 17:54 to Česká Kamenice; Studený 13:05 and 15:55; Česká Kamenice 12:09 and 17:42 to Kerhartice, 15:38 to Studený. '
 'Here every bus runs the whole road.',
 sim('422', 120, 'Every 120, 1 bus: Benešov 12:10, 14:10, 16:10, 18:10 (Česká Kamenice, Pražská :42), 48 minutes; Studený 13:05, 15:05, 17:05, 19:05 (Česká Kamenice, Pražská :22), 49 minutes.',
     I(BE, ST, '14:10', core_to=PR, knot=KE, knot_rt=24, **glue((o('14:10'), BE, PR), (o('12:34'), PR, ST))), I(ST, BE, '13:05', core_to=KE, knot=PR, knot_rt=17, **glue((e('13:05'), ST, PR), (e('15:25'), PR, BE)))), anchor='14:00')

CUR = '423'; VE = 'Verneřice'
line(CUR, [BE, 'Žandov, náměstí', 'Merboltice, hostinec', VE],
 'Benešov nad Ploučnicí – Velká Bukovina – Žandov – Starý Šachov – Merboltice – Verneřice. The real buses leave Benešov at 13:07 and 16:07 and Verneřice at 14:54.',
 sim('423 Verneřice', 180, 'Every 180, 1 bus: Benešov 13:07, 16:07, 19:07, 49 minutes; Verneřice 14:54, 17:54, 44 minutes.', I(BE, VE, '13:07', sp=o('13:07')), I(VE, BE, '14:54', sp=e('14:54'))), anchor='14:30')

CUR = '424'; FJ = 'Heřmanov, Fojtovice, konečná'
line(CUR, [BE, 'Heřmanov, rozcestí Blankartice', FJ],
 'Benešov nad Ploučnicí – Heřmanov – Blankartice – Fojtovice. Every bus goes round by Blankartice, 12 minutes longer, as really the 13:04 and the 16:25 back. Simplified: the real buses leave Benešov at 13:04, 14:39, 15:29 and 17:04 and Fojtovice at 13:35, 15:05, 16:25 and 17:25; the 13:04, 17:04, 15:05 and 16:25 are exact, the others 20 minutes or less from a slot.',
 sim('424', 80, 'Every 80, 1 bus: Benešov 13:04, 14:24, 15:44, 17:04, 18:24 …, 31 minutes; Fojtovice 12:25, 13:45, 15:05, 16:25, 17:45 …, 31 minutes.', I(BE, FJ, '13:04', sp=o('13:04')), I(FJ, BE, '15:05', sp=e('16:25'))), anchor='15:00')

CUR = '431'; BO = 'Malšovice, Borek'
line(CUR, [AN, 'Děčín, Desta', 'Malšovice, točna', BO],
 'Děčín – Desta – Vilsnice – Malšovice – Javory – Borek every hour. Javory is served on the way out, as in the timetable; only the real 17:01 back starts there. Simplified: five real buses each way 12:00–20:00; the 14:28, 15:28, 16:28 and the 14:59, 15:59 are exact.',
 sim('431', 60, 'Every 60, 1 bus: Děčín, bus station :28, 29 minutes; Borek :59, 24 minutes.', I(AN, BO, 28, sp=o('14:28'), core_to='Malšovice, Javory'), I(BO, AN, 59, sp=e('14:59'))), anchor='15:00')

CUR = '436'; VL, JH = 'Jetřichovice, Vysoká Lípa, restaurace', 'Jetřichovice, hostinec'
_o = cut(o('13:40'), AN, 'Dobrná, rozcestí Brložec') + ['Dobrná, Brložec'] + cut(o('13:40'), 'Huntířov, kostel', VL)
_t = clocks(o('13:40'), AN, VL); _i = _o.index('Dobrná, Brložec'); _t = _t[:_i] + [_t[_i - 1] + 2] + [m + 2 for m in _t[_i:]]      # by Brložec, as the 15:54: 2 minutes more
line(CUR, [AN, HL, 'Děčín, Březiny, Libverda', SK, JH, VL],
 'Děčín – Dobrná – Huntířov – Srbská Kamenice – Jetřichovice – Vysoká Lípa. Every bus runs to Vysoká Lípa and on the way there by Brložec, 2 minutes longer, as really the 15:54. '
 'Simplified: the real buses leave the railway station at 13:44, 14:44, 15:54, 16:44 and 18:44 and Vysoká Lípa or Jetřichovice so that they pass Jetřichovice at 12:26, 14:56, 15:56, 16:56 and 17:56; all are 40 minutes or less from a slot. The short 18:26 from Srbská Kamenice has none, and the 15:56 from Jetřichovice really takes the shorter road by Ludvíkovice.',
 sim('436', 90, 'Every 90, 2 buses: Děčín, bus station 12:10, 13:40, 15:10, 16:40, 18:10 (railway station :14 or :44), 66 minutes; Vysoká Lípa 12:17, 13:47, 15:17, 16:47, 18:17 (Jetřichovice :26 or :56), 63 minutes.',
     I(AN, VL, '13:40', stops=_o, rt=66, tt=_t, knot=HL, core_to=JH), I(VL, AN, '12:17', sp=e('17:47'), knot=JH, core_to=HL)), anchor='15:00')

CUR = '437'; RC = 'Verneřice, Rychnov'
line(CUR, [HL, 'Benešov nad Ploučnicí, náměstí', 'Valkeřice, pošta', VE, RC],
 'Děčín – Benešov nad Ploučnicí – Valkeřice – Verneřice – Rychnov every hour, on the real minutes. Every bus runs on to Rychnov; the real ones do at 14:35 and 19:35, and they start there at 13:17, 15:35 and 17:17. The real 12:35 and the extra 14:05 end at Benešov; the 14:05 has no slot. The 16:57 from Verneřice to Rychnov has a slot 25 minutes later.',
 sim('437', 60, 'Every 60, 3 buses: Děčín, railway station :35, 58 minutes; Rychnov :22 (Verneřice :33), 59 minutes.',
     I(HL, RC, 35, sp=o('14:35'), core_to='Benešov nad Ploučnicí, náměstí'), I(RC, HL, 22, knot=VE, knot_rt=11, core_to='Benešov nad Ploučnicí, náměstí', **glue((e('17:17'), RC, VE), (e('17:33'), VE, HL)))), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Hřensko, Jílové, Libouchec
CUR = '434'
line(CUR, [AN, 'Hřensko, střed', JH, CN, DO, KL],
 'Děčín – Hřensko – Jetřichovice – Chřibská – Doubice – Krásná Lípa, on the real minutes (12:12 and 15:12, back 12:01 and 15:01). At Chřibská, náměstí it meets 402 and 409 both ways (:30 and :31). In summer more buses run than here.',
 sim('434', 180, 'Every 180, 2 buses: Děčín, bus station 12:12, 15:12, 18:12, 105 minutes; Krásná Lípa 12:01, 15:01, 18:01, 103 minutes.', I(AN, KL, '12:12', sp=o('12:12')), I(KL, AN, '12:01', sp=e('12:01'))), anchor='14:00')

CUR = '438'; MZ = 'Hřensko, Mezná'
line(CUR, [AN, 'Hřensko, střed', MZ],
 'Děčín – Podskalí – Hřensko – Mezní Louka – Mezná every two hours, on the real minutes (14:07–18:07, back 15:05–19:05). Between Děčín and Hřensko 434 runs too. In summer more buses run than here.',
 sim('438', 120, 'Every 120, 1 bus: Děčín, bus station 12:07, 14:07, 16:07, 18:07, 42 minutes; Mezná 13:05, 15:05, 17:05, 19:05, 42 minutes.', I(AN, MZ, '14:07', sp=o('14:07')), I(MZ, AN, '15:05', sp=e('15:05'))), anchor='15:00')

CUR = '439'; JN, CE = 'Jílové, náměstí', 'Jílové, Sněžník, celnice'
line(CUR, [JN, CE],
 'Jílové – Sněžník. It leaves Jílové 3 minutes after 432 comes in from Děčín and is back 2 minutes before 432 to Děčín. The real buses leave at 12:44, 14:44, 15:44 and 17:44 and Sněžník, celnice at 12:58, 14:58, 15:58 and 17:58; all are 30 minutes or less from a slot.',
 sim('439', 90, 'Every 90, 1 bus: Jílové 12:44, 14:14, 15:44, 17:14, 18:44, 13 minutes; Sněžník, celnice 12:58, 14:28, 15:58, 17:28, 18:58, 14 minutes. It turns at Sněžník in 1 minute, as in the timetable.', I(JN, CE, '12:44', sp=o('12:44')), I(CE, JN, '12:58', sp=e('12:58'), lay=1)), anchor='15:00')

CUR = '432'; LA, JV = 'Labská Stráň', 'Janov'
line(CUR, [LIB, JN, 'Děčín, Tyršova', MY, 'Bynovec, hřiště', LA, JV],
 'Libouchec – Jílové – Bynov – Děčín – Ludvíkovice – Bynovec, and from there in turn to Labská Stráň and to Janov, on the real minutes. Between Jílové and Bynovec a bus runs every half hour. One bus runs from Libouchec to Labská Stráň, back to Jílové, on to Janov and from there back to Libouchec, as in the timetable. '
 'At Jílové, náměstí the 472 from Ústí nad Labem comes in as the bus to Janov leaves (:44). The real buses run half as often after 17:00. The 18:12 Jílové, papírny – Děčín, which takes over from the last 439, has no slot.',
 sim('432', 60, 'One line with four rows, every 60, 5 buses. Libouchec :05 to Labská Stráň, 60 minutes; Labská Stráň :21 to Jílové, 50 minutes; Jílové :44 to Janov, 56 minutes; Janov :46 to Libouchec, 64 minutes.',
     I(LIB, LA, 5, sp=o('15:05'), core_to='Děčín, Tyršova'), I(LA, JN, 21, sp=e('15:21')), I(JN, JV, 44, sp=o('15:44')), I(JV, LIB, 46, sp=e('15:46'))), anchor='15:00')

CUR = '470'; CM = 'Libouchec, Čermná'
line(CUR, [LIB, CM],
 'Libouchec – Čermná, three round trips after school and two in the morning; from Čermná the bus is only on call in reality. No other bus goes there. At Libouchec it comes back at :05, 1 minute before 453 leaves for Ústí nad Labem.',
 sim('470', 480, 'Libouchec 12:50, 13:50 and 14:50, 7 minutes; Čermná 12:58, 13:58 and 14:58, 7 minutes; 1 bus, which turns at Čermná in 1 minute, as in the timetable.', N(LIB, CM, ['12:50', '13:50', '14:50'], sp=o('12:50')), N(CM, LIB, ['12:58', '13:58', '14:58'], sp=e('12:58'), lay=1)))

CUR = '472'; JS = 'Jílové, sídliště'
line(CUR, [UM, 'Ústí nad Labem, Božtěšice', LIB, JN, JS],
 'Ústí nad Labem – Masarykova nemocnice – Božtěšice – Libouchec – Jílové every hour, on the real minutes. At Jílové, náměstí it comes in as the 432 to Janov leaves (:44). The stop odbočka Neznabohy is served towards Jílové only on call in reality. In Ústí everyone gets off at the railway station and the bus starts again at Mírové náměstí.',
 sim('472', 60, 'Every 60, 2 buses: Ústí, Mírové náměstí :05 (Libouchec :33), 41 minutes; Jílové, sídliště :10 (Libouchec :26), 40 minutes.', I(UM, JS, 5, sp=o('14:05'), lay=4), I(JS, UH, 10, sp=e('14:10'))), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Ústí nad Labem
CUR = '450'; CL = 'Chlumec'
line(CUR, [CL, 'Chabařovice, radnice', UD, 'Velké Březno', AN],
 'Chlumec – Chabařovice – Ústí nad Labem – Velké Březno – Boletice – Děčín every hour, on the real minutes, and extra buses Ústí – Děčín at 13:33 and 15:33 and back at 14:32: they stand in for the trains of the right bank, which no longer run on workdays. The real 12:03 and 20:03 from Ústí start at Divadlo and the 19:01 and 20:01 to Chlumec at Mírové náměstí.',
 sim('450', 60, 'Every 60, 3 buses: Chlumec :43 (Ústí, Divadlo :03), 74 minutes; Děčín, bus station :59 (Ústí, Divadlo :53), 74 minutes.', I(CL, AN, 43, sp=o('16:43'), core_to=UD), I(AN, CL, 59, sp=e('12:59'), knot=UD, knot_rt=54)),
 sim('450 Děčín', 120, 'Every 120, 1 bus: Ústí, Divadlo 13:33, 15:33, 17:33, 19:33, 52 minutes; Děčín, railway station 12:32, 14:32, 16:32, 18:32, 51 minutes.', I(UD, HL, '13:33', sp=o('13:33'), notvia=[CL]), I(HL, UD, '14:32', sp=e('14:32'), notvia=[CL])), anchor='15:00')

CUR = '451'; SU, HU, ZT, KK, TK, VSK = 'Homole u Panny, Suletice', 'Homole u Panny', 'Telnice, Zadní Telnice', 'Petrovice, Krásný Les, konečná', 'Tisá, kulturní dům', 'Velké Březno, škola'
line(CUR, [ZT, KK, 'Telnice, rozcestí Krásný Les', UH, 'Velké Březno', HU, SU],
 'Telnice – Chlumec – Všebořice – Bukov – Ústí nad Labem – Velké Březno – Homole u Panny – Suletice every hour, on the real minutes. At the other end the buses start and end in turn at Zadní Telnice and at Krásný Les. '
 'Of the real buses four each way go to Zadní Telnice, two from Krásný Les and one there, at no fixed turn; some run an hour from a slot of their end. Every bus runs to Suletice, where the real 15:09 and 17:02 end at Homole. Towards Ústí one bus in two goes round by Bláhov and Haslice, really the 13:27.',
 sim('451', 120, 'One line with four rows, every 120, together every 60, 3 buses. Zadní Telnice 12:09, 14:09, 16:09, 18:09 (Ústí, railway station :43), 74 minutes; Suletice 13:32, 15:32, 17:32, 19:32 by Bláhov (Ústí, Mírové náměstí :11) to Krásný Les, 79 minutes; '
     'Krásný Les 13:02, 15:02, 17:02, 19:02 (Ústí, railway station :43), 81 minutes; Suletice 12:38, 14:38, 16:38, 18:38 (Ústí, Mírové náměstí :11) to Zadní Telnice, 66 minutes.',
     I(ZT, SU, '16:09', sp=o('16:09'), core_to=UH), I(SU, KK, '15:32', knot=HU, knot_rt=10, core_to='Telnice, rozcestí Krásný Les', **glue((e('13:27'), SU, HU), (e('15:38'), HU, KK))), I(KK, SU, '17:02', sp=o('14:02'), core_to=UH),
     I(SU, ZT, '14:38', sp=e('14:38'), knot=HU, knot_rt=4, core_to='Telnice, železniční stanice')),
 sim('451 + 452 + 459', 480, 'The school bus of Petrovice, 1 bus, passengers stay on where the number changes. Ústí, Mírové náměstí 12:56 as 451 to Tisá (13:37), from there as 452 to Petrovice, škola (13:45) and as 459 to Krásný Les (13:55). '
     'Back it leaves Krásný Les at 7:40 (in the game also 15:40 and 23:40) as 459 to Petrovice, škola and as 452 to Libouchec, 24 minutes; from there empty to Ústí.',
     N(UM, TK, '12:56', sp=e('12:56')), leg8('452', TK, 'Petrovice, škola', sp=o('13:37', '452')), leg8('459', 'Petrovice, škola', KK, sp=e('13:46', '459')),
     I8('459', KK, 'Petrovice, škola', '7:40', sp=o('7:40', '459')), leg8('452', 'Petrovice, škola', LIB, sp=e('7:50', '452')), empty(LIB, UM, 26)), anchor='15:00')
CUR = '459'; line(CUR, [KK, 'Petrovice, škola'], 'It is on the card of 451: one bus a day each way between Krásný Les and the school in Petrovice.')

CUR = '452'; PK = 'Petrovice, konečná'
_o = ins(cut(e('14:35'), PK, VE), 'Zubrnice', 'Zubrnice, Týniště'); _t = clocks(e('14:35'), PK, VE); _i = _o.index('Zubrnice, Týniště'); _t = _t[:_i] + [_t[_i - 1] + 2] + [m + 4 for m in _t[_i:]]      # by Týniště as well, 4 minutes more
line(CUR, [VE, 'Lovečkovice', 'Zubrnice', UM, UH, LIB, 'Tisá, kulturní dům', PK],
 'Verneřice – Lovečkovice – Zubrnice – Velké Březno – Ústí nad Labem – Bukov – Libouchec – Tisá – Petrovice every hour, on the real minutes. From Petrovice only the stop on the border at Bahratal in Saxony is left out. '
 'Knínice and Týniště are served only on call in reality, each by three buses in the afternoon; here every bus calls, at Týniště only on the way to Verneřice, as in the timetable. '
 'Three short trips have no slot: Verneřice 13:17 to Lovečkovice and back at 13:26, and Ústí 14:18 to Libouchec.',
 sim('452', 60, 'Every 60, 4 buses: Verneřice :45 (Ústí, Mírové náměstí :31), 93 minutes; Petrovice :35 (Ústí, Divadlo :20), 100 minutes.',
     I(VE, PK, 45, sp=o('16:45')), I(PK, VE, 35, rt=100, stops=_o, tt=_t, core_to=UH)), anchor='15:00')

CUR = '453'; RD, CS = 'Malečov, Rýdeč', 'Malečov, Čeřeniště'
line(CUR, [LIB, 'Velké Chvojno', 'Chuderov', UD, 'Tašov', RD],
 'Libouchec – Velké Chvojno – Chuderov – Ústí nad Labem – Malečov – Tašov – Rýdeč every hour, on the real minutes. Žďár (1 minute) and Čeřeniště (6 minutes, on the way to Ústí) are served only on call in reality, Čeřeniště by three buses in the afternoon; no other bus goes there, so here every bus calls. '
 'At Rýdeč 622 to Litoměřice (Litoměřicko page) starts. The real 12:04 starts at Divadlo, the 12:43 at Hraničář, the 18:13 and the 19:13 at Velké Chvojno; the 16:36 and the 17:36 end at Velké Chvojno and the 18:36 at Mírové náměstí.',
 sim('453', 60, 'Every 60, 3 buses: Libouchec :06 (Ústí, Divadlo :48), 75 minutes; Rýdeč :30 (Ústí, Divadlo :04), 74 minutes.', I(LIB, RD, 6, sp=o('14:05'), knot=UD, knot_rt=42), I(RD, LIB, 30, sp=e('15:30'), core_to=UD)), anchor='15:00')

CUR = '454'; ZE, OL = 'Chuderov, Žežice', 'Teplice, Olympia'
line(CUR, [ZE, 'Chuderov', UD, 'Chabařovice, radnice', OL],
 'Žežice – Chuderov – Ústí nad Labem – Chabařovice – Roudníky – Modlany – Teplice, Olympia every hour, on the real minutes, run by two operators. Žežice, Chuderovec and Vlachovka are served partly on call; every bus runs to Žežice, really five of the seven from Teplice.',
 sim('454', 60, 'Every 60, 2 buses: Žežice :08 (Ústí, Divadlo :23), 45 minutes; Teplice, Olympia :03 (Ústí, Divadlo :34), 51 minutes.', I(ZE, OL, 8, sp=o('16:08'), core_to='Chuderov'), I(OL, ZE, 3, sp=e('14:03'), core_to=UD)), anchor='15:00')

CUR = '455'; CB = 'Povrly, Český Bukov'
line(CUR, [UD, 'Povrly, koupaliště', 'Povrly, Slavošov', CB],
 'Ústí nad Labem – Neštěmice – Povrly – Mírkov – Slavošov – Český Bukov, three buses each way in the afternoon. Every bus runs to Český Bukov, as really the 14:05; the 12:15 ends at Povrly, koupaliště (back 12:44) and the 17:10 at Slavošov (back 17:54).',
 sim('455', 480, 'Ústí, Divadlo 12:15, 14:05 and 17:10, 46 minutes; Český Bukov 13:03, 14:54 and 17:58, 45 minutes; 1 bus. The 13:03 passes Povrly 42 minutes after the real 12:44.',
     N(UD, CB, ['12:15', '14:05', '17:10'], sp=o('14:05'), core_to='Povrly, koupaliště'), I(CB, UD, ['13:03', '14:54', '17:58'], knot='Povrly, koupaliště', knot_rt=23, core_to=UM, **glue((e('14:54'), CB, UM), (e('17:54'), UM, UD)))))

CUR = '456'; CV = 'Stebno, Chvalov'
line(CUR, [UM, 'Trmice, Globus', 'Stebno', CV],
 'Ústí nad Labem – Trmice – Hostovice – Stebno – Chvalov. Simplified: seven real buses out and five back 12:00–20:00; the 12:39, 15:39, 16:39 and 19:39 are exact, the others from Ústí 20 to 30 minutes from a slot, all from Chvalov 16 or less. Every bus goes to Suchá both ways, on the way back really two of the five. '
 'Back it leaves 6 minutes before the real 13:32 and 16:32, so that it is at Divadlo at :04, 1 minute before the 14:05 of 455. '
 'In Ústí everyone gets off at the railway station and the bus starts again at Mírové náměstí.',
 sim('456', 60, 'Every 60, 2 buses: Ústí, Mírové náměstí :39, 37 minutes; Chvalov :26, 41 minutes.', I(UM, CV, 39, sp=o('15:39'), lay=4), I(CV, UH, 26, sp=e('12:16'), core_to=UD)), anchor='16:00')

CUR = '457'; DU = 'Řehlovice, Dubice, Dubičky'
line(CUR, [UM, 'Trmice, Globus', 'Řehlovice', DU],
 'Ústí nad Labem – Trmice – Koštov – Řehlovice – Habrovany – Radejčín – Dubice. Brozánky (on the way out), Hliňany and Habří (on the way back) are 6 minutes off the road and served only on call in reality; here every bus calls. '
 'Simplified: the real buses leave Ústí at 12:23, 14:13, 15:43, 17:43 and 19:43 and Dubičky at 13:10, 14:57, 16:27 and 18:37; all are 40 minutes or less from a slot. In Ústí everyone gets off at the railway station and the bus starts again at Mírové náměstí.',
 sim('457', 90, 'Every 90, 1 bus: Ústí, Mírové náměstí 12:43, 14:13, 15:43, 17:13, 18:43, 42 minutes; Dubičky 13:27, 14:57, 16:27, 17:57, 19:27, 42 minutes.', I(UM, DU, '14:13', sp=o('14:13'), lay=4), I(DU, UH, '14:57', sp=e('13:10'))), anchor='15:00')

CUR = '458'; KU = 'Krupka, sídliště'
line(CUR, [UM, 'Chabařovice, radnice', 'Přestanov', KU],
 'Ústí nad Labem – Chabařovice – Přestanov – Krupka every half hour, on the real minutes (13:04–17:48, hourly before and after). At Ústí everyone gets off at the railway station and the bus starts again at Mírové náměstí.',
 sim('458', 30, 'Every 30, 3 buses: Ústí, Mírové náměstí :04, :34, 33 minutes; Krupka, sídliště :18, :48, 33 minutes.', I(UM, KU, 4, sp=o('15:04'), lay=4), I(KU, UH, 18, sp=e('15:18'))), anchor='15:00')

UNMODELLED, COVEX, OWNER, NETWORK = {}, {}, [], []
exec(open(os.path.join(ROOT, 'authoring', 'texts.py'), encoding='utf-8').read()) if os.path.exists(os.path.join(ROOT, 'authoring', 'texts.py')) else None

# ================================================================================================ END OF LINES
ROWS = {}                                                # the minutes at every stop of every row, for the neighbours' minutes and the method check
for x in LINES.values():
    for y in x['sim']:
        ROWS[y['name']] = [g.pop('tt', None) for g in y['legs']]
        for g, t in zip(y['legs'], ROWS[y['name']]): assert t is None or (len(t) == len(g['stops']) and t[-1] == g['rt'] and t == sorted(t)), (y['name'], g['fr'], t and t[-1], g['rt'], len(t or []), len(g['stops']))
lib.save('row_minutes.json', ROWS)
c['lines'] = LINES
c['unmodelled'], c['coverage_exceptions'], c['owner_checks'], c['network_state'] = UNMODELLED, COVEX, OWNER, NETWORK
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

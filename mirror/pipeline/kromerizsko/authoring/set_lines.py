"""The line designs of the Kroměřížsko sheet: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Redesigned by hand on 22 Dec 2026 (timetable of Tue 15 Dec 2026; the coach 144 + 380 of Fri 18 Dec) by the rules of 18-22 Dec 2026 (kb/rules/bus-sheets.md, "Simplified cards", "Spacing on a shared
road"; registers/ZLK/briefs/BRIEF.md): plain two-row lines, an interval (I) with at least the real number of departures each way 12:00-20:00, or the real departures
every 480 (N, X) for 3 trips or fewer and for shift and school trips. The reasoning of every line is in method-check-2026-12-22.md; the draft of 12 Dec is in
_snapshots/zlk-2026-12-22/kromerizsko. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.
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
def S(key):
    pool = sorted({s for t in T[CUR] for s in t['S']})
    if key in pool: return key
    hit = [s for s in pool if key in s]
    assert len(hit) == 1, f'{CUR} {key}: {hit}'
    return hit[0]
def trip(sp, L=None): return next(t for t in T[L or CUR] if t['sp'] == sp)
def cut(sp, fr=None, to=None, L=None):
    """the stops of one real trip, from the first call at fr to the last call at to"""
    s = trip(sp, L)['S']; i = s.index(S(fr)) if fr else 0; j = len(s) - 1 - s[::-1].index(S(to)) if to else len(s) - 1
    return s[i:j + 1]
def ins(stops, after, *new):
    """a stop list with stops put in after the first call at `after` (a stop some of the line's buses serve, others not)"""
    i = stops.index(S(after)); return stops[:i + 1] + [S(x) for x in new] + stops[i + 1:]
def leg(fr, to, at=None, sp=None, **k):
    d = dict(fr=S(fr), to=S(to))
    if sp:                                               # the stops and the running time of one real trip, fr to to
        t = trip(sp); i = t['S'].index(d['fr']); j = len(t['S']) - 1 - t['S'][::-1].index(d['to'])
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

KA = 'Kroměříž, autobusové nádraží'; HT = 'Kroměříž, Havlíčkova točna'
BY, HO = 'Bystřice pod Hostýnem, autobusová stanice', 'Holešov, železniční stanice'
ZL = 'Zlín, autobusové nádraží'; HN = 'Hulín, náměstí'; PA = 'Pravčice, autobusová stanice'

# ------------------------------------------------------------------------------------------------ Bystřice pod Hostýnem, Holešov
CUR = '150'
line(CUR, [ZL, 'Fryšták, náměstí', HO, HN, KA, HT],
 'Zlín – Fryšták – Holešov – Hulín – Kroměříž every 30 minutes, on to Havlíčkova točna (the hospital). In Holešov every bus goes through the industrial zone (prům.zóna střed), as the real ones do from about 13:30 to 16:00. '
 'Simplified: most real buses turn at the bus station of Kroměříž; three run on to Havlíčkova točna (Zlín 12:25, 13:25, 16:55) and two start there (14:47, 18:42). Here every bus goes on to Havlíčkova točna, which takes no more buses.',
 sim('150', 30, 'Every 30, 6 buses: Zlín :25 and :55 to Havlíčkova točna, 69 minutes; Havlíčkova točna :16 and :46 back, 72 minutes, through Kroměříž, autobusové nádraží at the real :25 and :55. Zlín has no real 17:25, and from Kroměříž one real bus at 15:03 stands for the 14:55 and the 15:25. '
     'The list of real departures from Havlíčkova točna gives the minute at the bus station less 9 minutes; most of those buses start at the bus station.',
     I(ZL, HT, 25, core_to=KA, stops=cut(23) + cut(21, KA)[1:], rt=69), I(HT, ZL, knot=KA, knot_at=[25], knot_rt=9, stops=cut(34, None, KA) + cut(24)[1:], rt=72)))

CUR = '250'
line(CUR, [BY, HO, HN, KA, HT],
 'Bystřice – Holešov every 30 minutes, every second bus on through Hulín to Kroměříž and Havlíčkova točna (the hospital). With 150 that is three buses an hour between Holešov and Kroměříž. '
 'Simplified: the real buses run to Kroměříž at 12:35 to 14:35 (every 30 minutes) and 15:35 only, and back mostly at :05 and :35; four of them go on to Havlíčkova točna or start there. '
 'The 13:35 goes round by Holešov, 3.ZŠ, Rymice and Hulín, TOS, the 14:05 from Kroměříž by Hulín, TOS and the railway station: Rymice is on 942. 253 stops at TOS towards Kostelec and towards Kroměříž, 265 at the station only from Kvasice; neither runs to Holešov or Bystřice. '
 'The short 13:30 Holešov – Hulín and 14:10 back are slots of 250 and 150. From Kroměříž to Bystřice there are nine real buses and eight here.',
 sim('250', 60, 'Every 60, 2 buses: Bystřice :05 to Havlíčkova točna, 51 minutes; Havlíčkova točna :58 back, 60 minutes (Kroměříž, autobusové nádraží about :10, the real buses :05). '
     'It calls at Pravčice, autobusová stanice both ways, as half of the buses to Kroměříž do.',
     I(BY, HT, 5, core_to=HO, stops=ins(cut(35), 'Třebětice', PA), rt=51),
     I(HT, BY, 58, sp=40, stops=ins(cut(40), 'Hulín, u podjezdu', PA), core_to=KA)),
 sim('250 Holešov', 60, 'Every 60, 1 bus: Bystřice :35 to Holešov, Holešov :05 back, 17 minutes each way, the real minutes. With 250 this is the real every 30 minutes.',
     I(BY, HO, 35, sp=41, core_to=HO), I(HO, BY, 5, sp=42)), anchor='16:00')

CUR = '251'
line(CUR, [HO, 'Prusinovice, autobusová stanice', 'Pacetluky', 'Brusné, dolní zastávka', BY],
 'Holešov – Prusinovice – Brusné – Slavkov – Bystřice every 40 minutes, both ways round by Pacetluky, which has no other bus. '
 'Simplified: the real buses leave Holešov at :25 and Bystřice at :15, with extra ones from 12:45 to 14:55; from Bystřice only the 12:10 and the 17:15 go by Pacetluky. The 13:45 starts at the school, Holešov, 3.ZŠ.',
 sim('251', 40, 'Every 40, 2 buses: Holešov 12:28, 13:08, 13:48 …, 36 minutes; Bystřice 12:29, 13:09, 13:49 …, 37 minutes, without the wait of some real buses at Hlinsko.',
     I(HO, BY, '14:28', sp=17), I(BY, HO, '13:49', sp=16)), anchor='16:00')

CUR = '242'; BZ, HY = 'Bystřice pod Hostýnem, železniční stanice', 'Bystřice pod Hostýnem, Hostýn'
line(CUR, [BZ, BY, HY], 'To the Hostýn pilgrimage hill every hour. The real bus runs from 8:02 to 16:35 at the same minutes.',
 sim('242', 60, 'Every 60, 1 bus: Bystřice, železniční stanice :02, 23 minutes up; Hostýn :35, 16 minutes down.', I(BZ, HY, 2, sp=15), I(HY, BZ, 35, sp=16)), anchor='14:30')

CUR = '240'; HL, RH, RR = 'Bystřice pod Hostýnem, Hlinsko pod Hostýnem', 'Rusava, Hořansko', 'Rusava, Ráztoka, u mostu'
line(CUR, [BY, HL, RH, RR],
 'Bystřice – Hlinsko – Chomýž – Rusava with two ends in Rusava: Ráztoka and Hořansko. Between Hlinsko and Hořansko the two lines leave 20 minutes or more apart. '
 'Simplified: the real buses have no fixed minute, and the 12:27 and all after 15:20 start at Hlinsko, where 250 and 251 stop. The 13:47 goes round by the school (Bystřice, ZŠ Bratrství), Slavkov and Brusné, the 14:25 runs only Bystřice – Slavkov – Chomýž – Bystřice; those villages are on 251.',
 sim('240', 80, 'Every 80, 1 bus: Bystřice 12:40, 14:00, 15:20 … to Ráztoka, 28 minutes; Ráztoka 13:10, 14:30, 15:50 … back, 26 minutes, both ways by Hořansko.',
     I(BY, RR, '15:20', sp=25), I(RR, BY, '14:30', sp=26, core_to=HL)),
 sim('240 Hořansko', 120, 'Every 120, 1 bus: Hlinsko 12:27, 14:27, 16:27, 18:27 to Hořansko, 14 minutes; Hořansko 12:57, 14:57, 16:57, 18:57 back, 13 minutes.',
     I(HL, RH, '12:27', sp=17, notvia=[RR]), I(RH, HL, '12:57', sp=22, notvia=[RR])), anchor='16:00')

CUR = '141'; CH, CV = 'Chvalčov, hotel Říka', 'Chvalčov, Valašky'
line(CUR, [ZL, 'Držková', CH, BY],
 'Zlín – Lukov – Držková – Rajnochovice – Chvalčov – Bystřice, and short trips Bystřice – Chvalčov, hotel Říka. '
 'Simplified: three real buses a direction run the whole way (Zlín 12:40, 13:15, 14:30; Bystřice 12:00, 14:00, 16:35), and the 15:40 from Bystřice ends at Držková. The 14:30 also goes round by Vlčková, which is on 440 and 443 (Zlínsko page). '
 'Some Chvalčov buses start at Bystřice, železniční stanice.',
 sim('141', 120, 'Every 120, 2 buses: Zlín 12:40, 14:40, 16:40, 18:40, 67 minutes; Bystřice 12:00, 14:00, 16:00, 18:00, 70 minutes.',
     I(ZL, BY, '12:40', sp=5), I(BY, ZL, '12:00', sp=4, core_to='Držková')),
 sim('141 Chvalčov', 90, 'Every 90, 1 bus: Bystřice 13:05, 14:35, 16:05, 17:35, 19:05 to hotel Říka, 9 minutes; back 13:16, 14:46, 16:16, 17:46, 19:16, 10 minutes.',
     I(BY, CH, '13:05', sp=68, notvia=[CV]), I(CH, BY, '14:46', sp=67, notvia=[CV])), anchor='14:00')

CUR = '125'; VM = 'Valašské Meziříčí, autobusová stanice'
line(CUR, [VM, 'Podhradní Lhota, železniční stanice', BY],
 'Valašské Meziříčí – Podhradní Lhota – Loukov – Bystřice every hour. The real minutes are the same or 5 minutes off. The real 14:35 from Bystřice runs on as 620 to Rožnov (15:33 from Valašské Meziříčí); here everyone changes at Valašské Meziříčí. '
 'Every bus calls at Loukov, Benzina, where only the 13:35 and the 13:40 really go, and at Valašské Meziříčí, Křižná ul.rozcestí, as half of them do. The short trips Bystřice 13:05 – Podhradní Lhota (by the school) and Podhradní Lhota 13:20 – Bystřice are slots of the same line.',
 sim('125', 60, 'Every 60, 2 buses: Valašské Meziříčí :40, 52 minutes; Bystřice :35, 55 minutes.',
     I(VM, BY, 40, stops=ins(cut(9), 'Valašské Meziříčí, železniční stanice', 'Valašské Meziříčí, Křižná ul.rozcestí'), rt=52, core_to='Podhradní Lhota, železniční stanice'),
     I(BY, VM, 35, sp=58, core_to='Podhradní Lhota, železniční stanice')), anchor='16:00')

CUR = '941'; VS, PR = 'Vsetín, dopravní terminál', 'Přerov, autobusové nádraží'; ZB4, LK = 'Bystřice pod Hostýnem, ZŠ Bratrství', 'Lipová, kaple'
line(CUR, [VS, CH, BY, LK, PR],
 'Two parts under one number: Vsetín – Hošťálková – Rajnochovice – Bystřice – Dřevohostice – Přerov, and school trips from Bystřice to Rychlov and Lipová. The other buses of 941, Přerov – Bystřice, are on the Přerovsko page.',
 sim('941', 480, 'Vsetín 9:35 and 14:40 to Přerov, Přerov 15:25 and 17:35 to Vsetín, about 100 minutes, 2 buses. In the game the 9:35 from Vsetín also leaves at 17:35, to Přerov; the real 17:35 from Vsetín ends at Bystřice.',
     N(VS, PR, ['9:35', '14:40'], sp=3), N(PR, VS, ['15:25', '17:35'], sp=54)),
 sim('941 Lipová', 480, 'Bystřice, ZŠ Bratrství 12:55 and 14:05 through the bus station to Lipová, kaple, 15 minutes; Lipová 13:12 and 14:22 back to the school, 14 minutes; 1 bus. '
     'The second trip is really shorter: it starts at the bus station at 14:10 and turns at Rychlov, točna (back 14:21).',
     I(ZB4, LK, ['12:55', '14:05'], sp=77), I(LK, ZB4, ['13:12', '14:22'], stops=cut(80) + cut(78)[1:], rt=14, core_to=BY)))

CUR = '942'; NE = 'Němčice, náves'
line(CUR, [HO, 'Kostelec u Holešova, náměstí', NE, PR],
 'Holešov – Kostelec – Němčice every hour, and Holešov – Přerov every two hours at the other half hour. The other buses of 942, Přerov – Kostelec, are on the Přerovsko page. '
 'Simplified: the real buses to Přerov leave Holešov at 14:03, 15:00 and 17:30 and Přerov at 12:00, 14:00, 17:10 and 18:25; the 17:10, 17:30 and 18:25 go by Rymice, Přerovská, as every bus from Přerov does here (the 12:00 and the 14:00 really go by Rymice, náves). Every bus to Němčice calls at the school, Holešov, 3.ZŠ, as the real 13:35.',
 sim('942', 60, 'Every 60, 1 bus: Holešov :30 to Němčice, 29 minutes; Němčice :01 back, 23 minutes. The real buses leave at :30 and :00.', I(HO, NE, 30, stops=ins(cut(15), HO, 'Holešov, 3.ZŠ'), rt=29, notvia=[PR]), I(NE, HO, 1, sp=14, notvia=[PR])),
 sim('942 Přerov', 120, 'Every 120, 1 bus: Holešov 13:00, 15:00, 17:00, 19:00, 43 minutes; Přerov 12:00, 14:00, 16:00, 18:00, 47 minutes, by Kostelec, Karlovice as the real 12:00.',
     I(HO, PR, '15:00', sp=17), I(PR, HO, '14:00', rt=47, stops=ins(cut(58), 'Kostelec u Holešova, náměstí', 'Kostelec u Holešova, Karlovice, rest.', 'Kostelec u Holešova, křižovatka'))), anchor='16:00')

CUR = '254'; ZO, BO = 'Holešov, Žopy, točna', 'Bořenovice, točna'
line(CUR, [HO, ZO, BO],
 'Holešov town line Žopy – railway station – round the town (Dukelská, TYMY centrum) – Bořenovice. From Bořenovice the bus goes straight to the station and on to Žopy. '
 'Simplified: the real buses have no fixed minute; three of the 17 run from one end to the other (Žopy 14:01 and 17:45, Bořenovice 18:55), the others turn at the railway station. The 18:55 goes round the town on the way back too.',
 sim('254', 80, 'Every 80, 1 bus: Žopy 12:41, 14:01, 15:21, 16:41, 18:01, 19:21 to Bořenovice, 27 minutes; Bořenovice 12:18, 13:38, 14:58, 16:18, 17:38, 18:58 to Žopy, 19 minutes.',
     I(ZO, BO, '14:01', rt=27, core_to=HO, stops=cut(15) + cut(35)[1:]), I(BO, ZO, '14:58', rt=19, core_to=HO, stops=cut(34) + cut(20)[1:])), anchor='15:00')

CUR = '155'; LE, OB, OP = 'Lechotice', 'Otrokovice, Baťov, autobusové nádraží', 'Otrokovice, pneumatikárna'
line(CUR, [HO, 'Ludslavice', 'Kurovice', LE, OB],
 'Holešov – Ludslavice – Kurovice – Míškovice – Mysločovice – Lechotice every two hours, and two buses to Otrokovice. '
 'Simplified: the real Lechotice buses leave Holešov at 14:35, 16:20 and 19:05 and Lechotice at 15:25, 16:51 and 19:35 (the 15:25 and the 19:35 by the short road through Zahnašovice, Kameňák); the 14:05 Holešov – Ludslavice and 14:18 back are a slot of the same line.',
 sim('155 Lechotice', 120, 'Every 120, 1 bus: Holešov 12:19, 14:19, 16:19, 18:19, 30 minutes; Lechotice 12:51, 14:51, 16:51, 18:51, 29 minutes.',
     I(HO, LE, '16:19', sp=17, core_to='Ludslavice', notvia=['Tlumačov, Holešovská']), I(LE, HO, '16:51', sp=18)),
 sim('155 Otrokovice', 480, 'Holešov 13:10 by Míškovice, Tlumačov and Baťov to the tyre works (pneumatikárna), 14:22 back by Kurovice; 39 minutes each way, 1 bus.', N(HO, OP, '13:10', sp=9), N(OP, HO, '14:22', sp=12)),
 sim('155 Tečovice', 480, 'Holešov 13:55 by Tlumačov to Otrokovice, Baťov, 25 minutes; Baťov 14:25 back by Malenovice, Tečovice, Sazovice and Hostišová, 48 minutes; 1 bus.', N(HO, OB, '13:55', sp=11, notvia=[OP]), N(OB, HO, '14:25', sp=14, notvia=[OP])),
 anchor='16:00')

# ------------------------------------------------------------------------------------------------ Hulín, Kvasice, Otrokovice
CUR = '161'; KV, ND, OZ, VT = 'Kvasice, náměstí', 'Nová Dědina, točna', 'Otrokovice, železniční stanice', 'Bařice-Vel.Těšany, Vel.Těšany, točna'
line(CUR, [VT, KV, ND, 'Vrbka', OB],
 'School and works trips between Nová Dědina, Kvasice, Velké Těšany and Otrokovice, typed as they really run. Between Kvasice and Otrokovice 160 and 165 (Zlínsko page) run all day.',
 sim('161', 480, 'Nová Dědina 12:35, 14:15, 15:25 by Kvasice and Tlumačov to Otrokovice, Baťov, 27 minutes; Baťov 11:54 (in the game also 19:54), 13:45, 15:02 by Bělov and Kvasice back, 20 minutes; 1 bus. '
     'The 12:35 and the 15:25 really end at Kvasice, and the 13:45 goes by Tlumačov.',
     N(ND, OB, ['12:35', '14:15', '15:25'], sp=15, core_to=KV), N(OB, ND, ['11:54', '13:45', '15:02'], sp=18)),
 sim('161 Velké Těšany', 480, 'One school bus: Kvasice 13:10 – Nová Dědina; 13:20 – Otrokovice, železniční stanice; 14:25 – Kvasice – Karolín – Vrbka – Lubná – Velké Těšany; 15:20 – Vrbka – Kvasice (15:32). It turns at Nová Dědina in 1 minute, as in the timetable.',
     N(KV, ND, '13:10', sp=12), N(ND, OZ, '13:20', sp=13, lay=1), N(OZ, VT, '14:25', sp=16), N(VT, KV, '15:20', sp=17)))

CUR = '265'; HZ = 'Hulín, Záhlinice, rest.'
line(CUR, [HN, HZ, KV], 'Hulín – Záhlinice – Kvasice, a few trips a day.',
 sim('265', 480, 'Hulín 13:50 and 16:10 by Chrášťany and Záhlinice to Kvasice, 18 minutes; Kvasice 4:55 (in the game also 12:55) and 15:45 back by both stops of Záhlinice, Chrášťany and u štěrkoviště, 23 minutes; 1 bus. '
     'The 13:50 really turns at Záhlinice and is back at Hulín at 14:06 (Záhlinice 14:00, by u štěrkoviště); here it runs on to Kvasice.',
     N(HN, KV, ['13:50', '16:10'], sp=5, core_to=HZ),
     N(KV, HN, ['4:55', '15:45'], rt=23, stops=cut(8, None, 'Hulín, Chrášťany') + cut(6, HZ, 'Hulín, cukrovar') + cut(8, 'Hulín, cukrovar')[1:])))

CUR = '253'; KO, KC = 'Kostelec u Holešova, náměstí', 'Kostelec u Holešova, Karlovice, rest.'; TOS = ['Hulín, u mostu', 'Hulín, TOS', 'Hulín, u mostu']
line(CUR, [KA, HN, PA, KO, KC],
 'Kroměříž – Hulín – Pravčice – Němčice – Kostelec u Holešova, a few trips a day; the only bus between Pravčice and Němčice. The 16:10 really ends at Roštění, 3 minutes from Kostelec, which is on 942. '
 'Both ways it goes by the works Hulín, TOS, as its morning buses do.',
 sim('253', 480, 'Kroměříž 14:50 and 16:10 to Kostelec, Karlovice, 31 minutes; Karlovice 10:49 (in the game also 18:49) and 15:24 back, 33 minutes; 1 bus. The 10:49 really starts at Kostelec, náměstí at 10:55.',
     I(KA, KC, ['14:50', '16:10'], stops=ins(cut(8, KA), HN, *TOS), rt=31, core_to=KO), I(KC, KA, ['10:49', '15:24'], stops=ins(cut(9), 'Hulín, u podjezdu', *TOS), rt=33)))

CUR = '263'; LU, KR = 'Lubná', 'Karolín, točna'
line(CUR, [KA, VT, LU, KV, KR],
 'Kroměříž – Kotojedy – Bařice – Velké Těšany – Vrbka – Lubná, and two short lines to places the main one does not reach. '
 'Simplified: the real buses to Lubná have no fixed minute (Kroměříž 13:00, 13:50, 15:10, 16:10, 17:37, 19:45; Lubná 12:35, 13:36, 14:25, 15:47, 18:11).',
 sim('263', 80, 'Every 80, 1 bus: Kroměříž 12:30, 13:50, 15:10 … to Lubná, 31 minutes; Lubná 13:05, 14:25, 15:45 … back, 27 minutes.', I(KA, LU, '13:50', sp=25), I(LU, KA, '14:25', sp=22)),
 sim('263 Trávnické zahrádky', 480, 'Kroměříž 13:42 by Trávnické zahrádky and Kvasice to Karolín, 41 minutes; Karolín 6:50 (in the game also 14:50) the same way back, 44 minutes; 1 bus. The only bus of Trávnické zahrádky.',
     N(KA, KR, '13:42', sp=21), N(KR, KA, '6:50', sp=8)),
 sim('263 Nová Dědina', 480, 'Kvasice 17:05 and 19:04 by Nová Dědina and Vrbka to Karolín, 22 minutes; the bus goes back to Kvasice empty; 1 bus. Vrbka, Tabarky has no other bus in the afternoon.',
     N(KV, KR, ['17:05', '19:04'], sp=29), empty(KR, KV, 10)), anchor='15:00')

CUR = '264'
line(CUR, [KA, KV, KR],
 'Kroměříž – Střížovice – Kvasice – Karolín. Between Kroměříž and Kvasice 160 and 165 (Zlínsko page) run on the same road. '
 'Simplified: the real buses leave Kroměříž at 14:55, 16:10 and 18:40 (the last to Kvasice only) and Karolín at 12:37, 13:19, 14:24, 15:22, 16:35 and 19:20 (the 12:37 and the 16:35 to Kvasice only); the 13:10 Kvasice – Karolín is a slot of the same line.',
 sim('264', 80, 'Every 80, 1 bus: Kroměříž 12:10, 13:30, 14:50, 16:10 …, 24 minutes; Karolín 12:40, 14:00, 15:20, 16:40 … back by Vrbka and Sulimov, 28 minutes.',
     I(KA, KR, '16:10', sp=19, core_to=KV), I(KR, KA, '19:20', sp=24, core_to=KV)), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Kroměříž to the west and south
CUR = '271'; KO1 = 'Kostelany'
line(CUR, [KA, KO1], 'Kroměříž – Jarohněvice – Kostelany every 90 minutes. Simplified: the real buses leave Kroměříž at 13:45, 15:00, 16:00, 17:05 and 19:10 and Kostelany at 12:40, 14:20, 16:30 and 17:35.',
 sim('271', 90, 'Every 90, 1 bus: Kroměříž 12:00, 13:30, 15:00 …, 30 minutes; Kostelany 12:50, 14:20, 15:50 …, 25 minutes.', I(KA, KO1, '15:00', sp=11), I(KO1, KA, '14:20', sp=14)), anchor='15:00')

CUR = '270'; ZN, KY = 'Zdounky, náměstí', 'Koryčany, náměstí'; SK = 'Soběsuky, Skržice'
line(CUR, [KA, ZN, 'Střílky, náměstí', KY],
 'Kroměříž – Zdounky – Roštín – Střílky – Koryčany every hour, every second bus round by Soběsuky, Milovice and Cvrčovice. '
 'Simplified: the real buses have no fixed minute (eight out and six back in 12:00–20:00; the 13:50 from Koryčany ends at Zdounky). Round by Soběsuky go the Kroměříž 13:00, 17:50 and 19:40 and the Koryčany 12:42 and 17:28. 270 Soběsuky does not call at Chvalnov, škola, only at na Příhoně.',
 sim('270', 120, 'Every 120, 1 bus: Kroměříž 12:45, 14:45, 16:45, 18:45 to Koryčany, 54 minutes; Koryčany 13:42, 15:42, 17:42, 19:42 back, 51 minutes; the straight road, both ways by Chvalnov, škola.',
     I(KA, KY, '14:45', sp=25, stops=ins(cut(25), 'Cetechovice', 'Chvalnov-Lísky, Chvalnov, na Příhoně'), notvia=[SK]), I(KY, KA, '15:42', core_to=ZN, rt=51, stops=cut(24) + cut(28, ZN)[1:], notvia=[SK])),
 sim('270 Soběsuky', 120, 'Every 120, 1 bus: Kroměříž 13:45, 15:45, 17:45, 19:45 to Koryčany, 57 minutes; Koryčany 12:45, 14:45, 16:45, 18:45 back, 55 minutes; both ways round by Soběsuky, Milovice and Cvrčovice. Towards Koryčany it also calls at Soběsuky, Olšina, where the real buses round by Soběsuky stop only towards Kroměříž.',
     I(KA, KY, '15:45', sp=19, stops=ins(cut(19), 'Šelešovice', 'Soběsuky, Olšina'), via=[SK]), I(KY, KA, '14:45', sp=22, via=[SK])), anchor='15:00')

CUR = '272'; ZD, ZM, SR, DR = 'Zdounky, Divoky', 'Morkovice-Slížany, Morkovice, náměstí', 'Dřínov, dvůr Srnov točna', 'Dřínov'
line(CUR, [KA, ZN, 'Zborovice, závod', SR, ZM],
 'Two lines that meet at Zdounky: Kroměříž – Soběsuky – Zdounky – Divoky, and Zdounky – Zborovice – Medlov – Dřínov – Počenice – Morkovice. '
 'Simplified: the real buses are 22 short and long trips on these two roads. Those that run through at Zdounky (Kroměříž 15:45 to Zborovice; Zborovice 14:07 and 17:20 to Kroměříž) have no through bus on 272; between Kroměříž and Zborovice 273 Zborovice runs every two hours.',
 sim('272', 80, 'Every 80, 1 bus: Kroměříž 12:15, 13:35, 14:55, 16:15 … by Soběsuky to Divoky, 36 minutes; Divoky 12:59, 14:19, 15:39, 16:59 … back, 32 minutes.',
     I(KA, ZD, '14:55', sp=31, core_to=ZN), I(ZD, KA, '15:39', sp=30, core_to=ZN)),
 sim('272 Morkovice', 90, 'Every 90, 1 bus: Zdounky 13:00, 14:30, 16:00, 17:30, 19:00 to Morkovice, 38 minutes; Morkovice 12:10, 13:40, 15:10, 16:40, 18:10, 19:40 back, 42 minutes. Both ways it goes round by Věžky, Vlčí Doly and Dřínov, so it takes 16 minutes longer to Morkovice than the real bus, which goes straight.',
     I(ZN, ZM, '16:00', rt=38, core_to='Zborovice, závod', stops=ins(cut(27, ZN, SR), 'Zdounky, železniční stanice', 'Zborovice, obecní úřad') + cut(43, SR, DR)[1:] + cut(35, DR, 'Počenice-Tetětice, Počenice')[1:] + cut(27, 'Počenice-Tetětice, Počenice')[1:]),
     I(ZM, ZN, '15:10', rt=42, core_to='Zborovice, závod', stops=cut(22, ZM, SR) + cut(28, SR, DR)[1:] + cut(32, DR, ZN)[1:])), anchor='15:00')

CUR = '273'; RA, KU, NI, ZZ, ZBZ = 'Rataje, točna', 'Kunkovice', 'Nítkovice', 'Zdounky, železniční stanice', 'Zborovice, závod'; NC = 'Zdounky, Nětčice'
line(CUR, [KA, RA, ZZ, 'Litenčice, autobusová stanice', KU, NI],
 'Kroměříž – Rataje – Zdounky – Troubky – Litenčice – Nítkovice – Kunkovice every 80 minutes, and Kroměříž – Rataje – Zborovice every two hours. '
 'Simplified: the real long buses have no fixed minute and end at Zdounky, Zborovice, Zdislavice, Nítkovice or Kunkovice (Kroměříž 12:50, 14:52, 15:05, 15:55, 16:45, 18:30, 19:45). The buses back from Kunkovice go round by Nítkovice and Litenčice, Strabenice, as three of the five real ones do. '
 'The buses that really turn at Rataje (Kroměříž 13:50, 14:30, 17:40) ride on both lines. From Zborovice the real 14:07 and 17:20 to Kroměříž are 272 and go by Zdounky; here 273 comes back by Rataje.',
 sim('273', 80, 'Every 80, 2 buses: Kroměříž 13:10, 14:30, 15:50, 17:10, 18:30, 19:50 to Kunkovice, 64 minutes; Kunkovice 13:05, 14:25, 15:45, 17:05, 18:25, 19:45 back, 75 minutes.', I(KA, KU, '14:30', sp=25, core_to=NC, notvia=[ZBZ]), I(KU, KA, '17:05', sp=22)),
 sim('273 Zborovice', 120, 'Every 120, 1 bus: Kroměříž 12:45, 14:45, 16:45, 18:45 by Rataje to Zborovice, závod, 26 minutes; Zborovice 13:20, 15:20, 17:20, 19:20 back, 37 minutes.',
     I(KA, ZBZ, '16:45', sp=29), I(ZBZ, KA, '17:20', sp=14)), anchor='16:00')

CUR = '981'; VY = 'Vyškov, autobusové nádraží'
line(CUR, [KA, 'Nezamyslice', VY],
 'Kroměříž – Bezměrov – Nezamyslice – Ivanovice na Hané – Vyškov every 80 minutes. The real buses leave Kroměříž at 12:45, 14:10, 15:45 and 16:45 and Vyškov at 12:55, 14:25, 15:25, 16:55 and 17:55; '
 'the 18:45 runs only to Nezamyslice, railway station, and comes back at 19:45. Every bus calls at Ivanovice, Fischer, and from Vyškov at the works Kojetín, Popůvky, firma Hanák, as part of the real ones do.',
 sim('981', 80, 'Every 80, 2 buses: Kroměříž 12:45, 14:05, 15:25 …, 55 minutes; Vyškov 12:55, 14:15, 15:35 …, 53 minutes.', I(KA, VY, '12:45', sp=19, core_to='Nezamyslice'), I(VY, KA, '16:55', sp=20)), anchor='15:00')

CUR = '931'; KJ, PV, ZB = 'Kojetín, železniční stanice', 'Prostějov, autobusová stanice', 'Zlobice, Bojanovice'
line(CUR, [KA, ZB, KJ, PV],
 'Kroměříž – Bezměrov – Kojetín, one afternoon bus on to Prostějov, and buses back from Zlobice, Bojanovice, which are on the card of 280 (280 + 931). The other buses of 931 are on the Prostějovsko page. '
 'The school trip Kroměříž 14:05 – Bezměrov, náves and 14:25 back has no line; 280 + 931 calls there on the way to Kroměříž, 981 at Bezměrov.',
 sim('931', 480, 'Kroměříž 12:30, 13:35 and 14:55 to Kojetín, railway station, 25 minutes; Kojetín 13:05, 14:05 and 15:22 back, 22 minutes; 1 bus. The real 12:30 comes from Zlín (11:30) and goes on to Prostějov; here change at Kojetín at 12:55 to the 931 of the Prostějovsko page (13:02). '
     'The 13:05 stands for the real 12:10 from Kojetín, which comes from Prostějov (11:35). The 15:22 really goes round by Zlobice, Bojanovice.',
     N(KA, KJ, ['12:30', '13:35', '14:55'], sp=23, notvia=[PV]), N(KJ, KA, ['13:05', '14:05', '15:22'], sp=16, notvia=[PV])),
 sim('931 Prostějov', 480, 'Kroměříž 14:40 by Kojetín to Prostějov, 60 minutes; Prostějov 17:50 back, 57 minutes; 1 bus.', N(KA, PV, '14:40', sp=21), N(PV, KA, '17:50', sp=24)))

CUR = '290'; ZA, ZP = 'Záříčí, obecní úřad', 'Záříčí, Plučisko'
line(CUR, [KA, 'Chropyně, ZŠ Fučíkova', ZA, ZP],
 'Kroměříž – Kaplanova – Chropyně – Záříčí every 40 minutes. Simplified: the real buses have no fixed minute (eleven out and nine back in 12:00–20:00); only the 12:10 and the 14:05 go on to Záříčí, Plučisko, here every bus does.',
 sim('290', 40, 'Every 40, 2 buses: Kroměříž 12:05, 12:45, 13:25, 14:05 …, 28 minutes; Záříčí, Plučisko 12:36, 13:16, 13:56, 14:36 …, 25 minutes.',
     I(KA, ZP, '14:05', sp=17, core_to='Chropyně, náměstí'), I(ZP, KA, '14:36', sp=28)), anchor='15:00')

CUR = '940'; KS, CZ, CM = 'Kyselovice, rest.', 'Chropyně, ZŠ Fučíkova', 'Chropyně, náměstí u ulice Míru'
line(CUR, [KA, KS, CZ, PR],
 'Kroměříž – Kyselovice, from there in turn to Přerov and to Chropyně. The other buses of 940, Přerov – Chropyně – Kojetín, are on the Přerovsko page. '
 'Simplified: the real buses to Přerov leave Kroměříž at 12:15 and 15:15 and Přerov at 12:45, 15:05 and 16:05; to Chropyně 13:40, 14:45 and 16:30, back 14:13 and 15:44 (from Záříčí); the evening ones turn at Kyselovice (17:30, 18:30, 19:45). '
 'One bus a direction runs straight between Přerov and Chropyně and has a line of its own; the other two direct buses each way are on the Přerovsko page.',
 sim('940', 120, 'Every 120, 1 bus: Kroměříž 12:15, 14:15, 16:15, 18:15, 34 minutes; Přerov 13:05, 15:05, 17:05, 19:05, 35 minutes.', I(KA, PR, '12:15', sp=13), I(PR, KA, '15:05', sp=22)),
 sim('940 Kroměříž – Chropyně', 120, 'Every 120, 1 bus: Kroměříž 13:40, 15:40, 17:40, 19:40, 31 minutes; Chropyně, ZŠ 12:13, 14:13, 16:13, 18:13 back, 32 minutes.',
     I(KA, CZ, '13:40', sp=15, core_to=KS, notvia=[PR]), I(CZ, KA, '14:13', sp=20, notvia=[PR])),
 sim('940 Přerov – Chropyně', 480, 'Přerov 13:15 by Kyselovice, náves to Chropyně, náměstí u ulice Míru, 21 minutes; Chropyně 14:15 back, 25 minutes; 1 bus.', N(PR, CM, '13:15', sp=18), N(CM, PR, '14:15', sp=17)), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Morkovice, Koryčany
CUR = '283'; MZ, KZ, BL = 'Morkovice-Slížany, Morkovice, železniční stanice', 'Koryčany, závod', 'Koryčany, Blišice'
line(CUR, [MZ, 'Střílky, náměstí', KY, BL],
 'Morkovice – Litenčice – Lísky – Střílky – Koryčany, two trips each way, and Koryčany – Blišice. The short 13:20 Koryčany – Střílky and 14:20 back are slots of 270.',
 sim('283', 480, 'Morkovice, železniční stanice 14:15 and 16:50 by Kunkovice to Koryčany, 50 minutes; Koryčany 12:42 and 15:35 back, 49 minutes; 1 bus. The 16:50 really goes straight to Střílky and ends there.',
     N(MZ, KZ, ['14:15', '16:50'], sp=21, core_to='Střílky, náměstí'), N(KY, MZ, ['12:42', '15:35'], sp=26, core_to=ZM)),
 sim('283 Blišice', 480, 'Koryčany 12:30 and 14:28 to Blišice, Blišice 12:35 and 14:35 back, 4 minutes each way; 1 bus, which turns in 1 minute at 12:34, as in the timetable.',
     N(KY, BL, ['12:30', '14:28'], sp=17), N(BL, KY, ['12:35', '14:35'], sp=18, lay=1)))

CUR = '280'; PL, SRN = 'Pačlavice, Lhota', SR
line(CUR, [KA, 'Věžky', SRN, ZM, 'Pačlavice', PL],
 'Kroměříž – Věžky – Počenice – Morkovice – Pačlavice, Lhota every 40 minutes. '
 'Simplified: in the early afternoon most real buses turn at Morkovice and others shuttle Morkovice – Pačlavice; here every bus runs the whole way. The 12:20 and the 12:55 also go by Dřínov, which is on 272, 933 and 280 Dřínov; the 16:00 goes by Zlobice, Bojanovice. '
 'At Pačlavice 753 (Vyškovsko page) runs to Vyškov.',
 sim('280', 40, 'Every 40, 3 buses: Kroměříž 12:20, 13:00, 13:40, 14:20 …, 50 minutes; Pačlavice, Lhota 12:05, 12:45, 13:25, 14:05 …, 46 minutes.',
     I(KA, PL, '15:40', sp=43, core_to=ZM), I(PL, KA, '18:05', sp=50, core_to=ZM)),
 sim('280 Dřínov', 480, 'Kroměříž 14:50 by Bojanovice and Vlčí Doly to Dřínov, 40 minutes; Dřínov 5:50 (in the game also 13:50) back, 28 minutes; 1 bus.', N(KA, DR, '14:50', sp=37), N(DR, KA, '5:50', sp=8)),
 sim('280 + 931', 120, 'Every 120, 1 bus: Kroměříž 12:00, 14:00, 16:00, 18:00 as 280 to Zlobice, Bojanovice, 20 minutes; Bojanovice 13:32, 15:32, 17:32, 19:32 back as 931 by Bezměrov, náves, 21 minutes. '
     'Everyone gets off at Bojanovice, where the bus changes its number, as the real 13:10 and 14:00 do.',
     I(KA, ZB, '14:00', sp=59), I8('931', ZB, KA, '13:32', sp=14)), anchor='16:00')

CUR = '933'; UH, SL = 'Uhřice', 'Morkovice-Slížany, Slížany, točna'
line(CUR, [ZM, SL, UH, DR],
 'Morkovice – Slížany – Uhřice – Pavlovice – Dřínov every two hours. The other buses of 933 are on the Prostějovsko page. '
 'Simplified: the real bus makes short trips to Slížany (12:25, 13:44) and Uhřice (13:25, 16:37) and goes on to Dřínov at 14:15 and 15:45, where a 272 leaves at once; here it always runs the whole way and back.',
 sim('933', 120, 'Every 120, 1 bus: Morkovice 13:45, 15:45, 17:45, 19:45 to Dřínov, 22 minutes; Dřínov 12:36, 14:36, 16:36, 18:36 back, 23 minutes; both ways by Slížany.',
     I(ZM, DR, '15:45', sp=19, core_to=UH), I(DR, ZM, '14:36', rt=23, stops=cut(10, DR, MZ) + cut(8, MZ, ZM)[1:])), anchor='15:00')

# ------------------------------------------------------------------------------------------------ Bystřice to the east
CUR = '945'; PLZ, RO, RK, VS2 = 'Podhradní Lhota, železniční stanice', 'Rajnochovice, Rosošná', 'Rajnochovice, Košovy', 'Všechovice, autobusová stanice'
line(CUR, [PLZ, RO, RK, VS2],
 'From the Podhradní Lhota railway station up the valley to Rajnochovice every hour, and three trips over Komárno to Všechovice. '
 'Simplified: the real buses have no fixed minute, and most turn at Rosošná; only the 12:43, 15:12 and 19:20 go on to Košovy, here every bus does.',
 sim('945', 60, 'Every 60, 1 bus: Podhradní Lhota :42 to Košovy, 13 minutes; Košovy :58 back, 12 minutes.', I(PLZ, RK, 42, sp=30, core_to=RO, notvia=[VS2]), I(RK, PLZ, 58, sp=43)),
 sim('945 Všechovice', 480, 'Rajnochovice, Rosošná 15:50, 17:27, 18:25 by Podhradní Lhota and Komárno to Všechovice, 18 minutes; Všechovice 16:10, 17:51, 19:05 back, 16 minutes; 1 bus. The 19:05 really goes on to Košovy.',
     N(RO, VS2, ['15:50', '17:27', '18:25'], sp=31), N(VS2, RO, ['16:10', '17:51', '19:05'], sp=34)), anchor='15:00')

CUR = '946'; KE = 'Kelč, autobusová stanice'
line(CUR, [BY, 'Býškovice, DESTA', VS2, KE],
 'Bystřice – Všechovice – Kelč. Simplified: the real buses leave Bystřice at 12:25 and 15:00 to Kelč and at 16:00 to Provodovice, and Kelč at 13:00 and 15:40; the 18:15 of 950 runs to Všechovice too. '
 'The 15:00 goes out by Loukov; here all go out by Vítonice, Býškovice and Provodovice, as the 16:00, and back by Provodovice and Loukov, as the 13:00.',
 sim('946', 120, 'Every 120, 1 bus: Bystřice 13:00, 15:00, 17:00, 19:00, 35 minutes; Kelč 13:40, 15:40, 17:40, 19:40, 39 minutes.', I(BY, KE, '15:00', rt=35, core_to=VS2, stops=cut(9) + cut(7, 'Provodovice, rozcestí')[1:]), I(KE, BY, '15:40', sp=8)), anchor='14:00')

CUR = '950'; HR, DE = 'Hranice, autobusová stanice', 'Býškovice, DESTA'
line(CUR, [BY, DE, HR],
 'Bystřice – Vítonice – Býškovice – Rakov – Teplice nad Bečvou – Hranice, the detour timetable that runs until 30 April 2027. The other buses of 950, also Bystřice – Hranice, are on the Přerovsko page. '
 'Simplified: the real buses leave Bystřice at 13:05 (to Býškovice), 14:40, 15:05 and 18:15 (to Všechovice) and Hranice at 15:25, 15:50 (to Býškovice) and 17:10. The 14:40 starts at the railway station at 14:37.',
 sim('950', 120, 'Every 120, 1 bus: Bystřice 12:40, 14:40, 16:40, 18:40, 40 minutes; Hranice 13:25, 15:25, 17:25, 19:25, 38 minutes.', I(BY, HR, '14:40', sp=15, core_to=DE), I(HR, BY, '15:25', sp=24, core_to=DE)), anchor='15:00')

# ------------------------------------------------------------------------------------------------ coach
CUR = '910144'; NJ, BRN = 'Nový Jičín, autobusové nádraží', 'Brno, ÚAN Zvonařka'
line(CUR, [NJ, VM, BY, HO, HN, BRN],
 'Coach Nový Jičín – Valašské Meziříčí – Bystřice – Holešov – Hulín – Kroměříž – Brno and back, on Fridays only (Z-Group bus). It is 144 between Nový Jičín and Hulín and 380 between Hulín and Brno; the coach runs through and passengers stay on. '
 'The other coaches of 380 are on the card 380 + 811 on the Zlínsko page.',
 sim('144 + 380', 480, 'Nový Jičín 11:15 (in the game also 19:15) to Brno, 145 minutes; Brno 14:44 back, 146 minutes; 1 coach. Towards Nový Jičín it also stops at Hodslavice.',
     N(NJ, HN, '11:15', sp=1, note='on as 380'), leg8('721380', HN, BRN, sp=6, note='on at once from Hulín', rt=61),
     leg8('721380', BRN, HN, '14:44', sp=1, exact=True, lay=2, note='on as 144'), leg(HN, NJ, sp=2, note='on at once from Hulín', rt=87), window=['11:00', '18:00']))
CUR = '721380'; line(CUR, [HN, BRN], 'It is on the card of 144 + 380.')

# ------------------------------------------------------------------------------------------------ Kroměříž town lines (Kroměřížské technické služby)
KN = 'Kroměříž, Nádraží'; NEM = 'Kroměříž, Nemocnice, parkoviště'
CUR = '775004'
line(CUR, [KN, NEM],
 'A ring from the railway station through Oskol, Slovan, the hospital, Lindovka and Milíčovo náměstí back to the station, where it ends and everyone gets off. Every 30 minutes, in turn the short ring and the long one by Vážany, as the real buses until 15:30; '
 'later the real minutes drift (15:55, 16:20, 16:45, 17:05, 17:46). Line 6 runs the ring the other way.',
 sim('MHD Kroměříž 4', 60, 'Every 60 at :30, 1 bus: the short ring, 30 minutes.', I(KN, KN, 30, sp=47)),
 sim('MHD Kroměříž 4 Vážany', 60, 'Every 60 at :00, 1 bus: the long ring by Vážany, Kazimíra Rudého and Lutopecká, 41 minutes.', I(KN, KN, 0, sp=45)), anchor='14:30')

CUR = '775006'
line(CUR, [KN, NEM],
 'The ring of line 4 the other way: station – Milíčovo náměstí – Lindovka – hospital – Slovan – Oskol – station, where it ends and everyone gets off. '
 'Simplified: the real buses have no fixed minute, 17 in 12:00–20:00; seven of them go round by Vážany.',
 sim('MHD Kroměříž 6', 40, 'Every 40, 1 bus: 12:05, 12:45, 13:25, 14:05 …, the short ring, 29 minutes.', I(KN, KN, '14:05', sp=43)),
 sim('MHD Kroměříž 6 Vážany', 60, 'Every 60 at :10, 1 bus: the long ring by Lutopecká and Vážany, 37 minutes.', I(KN, KN, 10, sp=53)), anchor='14:30')

CUR = '775007'; VU = 'Kroměříž, Výzkumný ústav'
line(CUR, [KN, VU], 'Station – Milíčovo náměstí – Slovan – hospital – Výzkumný ústav. Simplified: the real buses run every 30 to 50 minutes from 12:53 to 16:23, six each way, and none later.',
 sim('MHD Kroměříž 7', 60, 'Every 60, 1 bus: station :40, 19 minutes; Výzkumný ústav :05, 22 minutes.', I(KN, VU, 40, sp=21), I(VU, KN, 5, sp=22)), anchor='14:30')

CUR = '775001'
line(CUR, [KN, VU], 'Four trips in the morning only (5:20 to 7:02), station – Milíčovo náměstí – hospital – Výzkumný ústav or Havlíčkova točna. Every stop is on 7, 4 and 6, so it has no Simutrans line.')

CUR = '775002'; BI = 'Kroměříž, Bílany, točna'
line(CUR, [KN, BI], 'Station – Dolní Zahrady – Jožky Silného – Bílany, three afternoon round trips. The real 15:40 and 15:48 take the short road without Dolní Zahrady.',
 sim('MHD Kroměříž 2', 480, 'Station 13:19, 14:01, 15:40, 13 minutes; Bílany 13:35, 14:25, 15:55, 14 minutes; 1 bus. The real last one back leaves Bílany at 15:48: with the longer road the bus gets there at 15:53.',
     N(KN, BI, ['13:19', '14:01', '15:40'], sp=7), I(BI, KN, ['13:35', '14:25', '15:55'], sp=8)))

CUR = '775003'; VP = 'Kroměříž, Vážany, za přejezdem'
line(CUR, [KN, VP], 'Station – Oskol – Milíčovo náměstí – hospital – Vážany, two round trips in the afternoon.',
 sim('MHD Kroměříž 3', 480, 'Station 13:10 and 14:10, 24 minutes; Vážany, za přejezdem 13:35 and 14:37, 28 minutes; 1 bus, which turns at Vážany in 1 minute at 13:34, as in the timetable.',
     N(KN, VP, ['13:10', '14:10'], sp=11), N(VP, KN, ['13:35', '14:37'], sp=10, lay=1)))

CUR = '775005'; HZT = 'Kroměříž, Horní Zahrady, točna'
line(CUR, [KN, 'Kroměříž, Na Sádkách', HZT], 'Station – Hulínská – Na Sádkách – Horní Zahrady every hour. Simplified: only the real 13:44, 15:42 and 17:57 go to Horní Zahrady; the others (12:37, 14:35, 15:13) turn at Plastika or Na Sádkách, here every bus runs the whole way.',
 sim('MHD Kroměříž 5', 60, 'Every 60, 1 bus: station :42, 9 minutes; Horní Zahrady :07, 11 minutes.', I(KN, HZT, 42, sp=26, core_to='Kroměříž, Na Sádkách'), I(HZT, KN, 7, sp=27)), anchor='15:00')

CUR = '775008'; DZ, OV = 'Kroměříž, Dolní Zahrady, točna', 'Kroměříž, Dolní Zahrady, Ovocná'
line(CUR, [KN, OV, DZ], 'A short shuttle from the railway station to Dolní Zahrady, where it ends at the turning loop (točna). Simplified: the real buses have no fixed minute, ten each way in 12:00–20:00, and more than half turn at Ovocná; here every bus runs to the loop.',
 sim('MHD Kroměříž 8', 40, 'Every 40, 1 bus: station 12:37, 13:17, 13:57 …, 7 minutes; Dolní Zahrady, točna 12:14, 12:54, 13:34 …, 8 minutes.', I(KN, DZ, '16:37', sp=33, core_to=OV), I(DZ, KN, '13:34', sp=34)), anchor='15:00')

# ------------------------------------------------------------------------------------------------ not modelled, coverage, checks, network
UNMODELLED = {
 '775001': 'MHD Kroměříž 1: four morning trips (5:20 to 7:02), none in the afternoon; every stop is on lines 7, 4 and 6.'}
COVEX = {
 'Rataje': 'The stop in the village itself, on one trip each way (273: 14:40 to Kroměříž, 15:08 from it); Rataje, točna, křižovatka and Popovice are on 273.',
 **{x: 'Vlčková village, on one trip of 141 (Zlín 14:30); 440 and 443 (Zlínsko page) serve it, and Vlčková, rozcestí is on 141.' for x in ('Vlčková, zast.', 'Vlčková, most', 'Vlčková, točna')}}
OWNER = [
 ['150', '150 every 30, every bus on to Havlíčkova točna, 6 buses. Three real buses run on there 12:00–20:00 and two start there; the others turn at the bus station of Kroměříž.', 'two lines every 60, 3 buses each, one of them only to the bus station.'],
 ['250', '250 every 60 the whole way to Havlíčkova točna and 250 Holešov every 60, 3 buses. Every real bus has one within 10 minutes on its road, but the real 12:35, 13:35, 14:35 and 15:35 from Bystřice run on to Kroměříž, where here the :05 does, and from Kroměříž to Bystřice there are eight buses for nine real ones. '
  'The shift buses at Hulín, TOS (13:37 and 14:17 from Kroměříž, 14:24 to it) are not typed at their minutes: 253 calls there at 15:02 and 16:22, and at 15:45 towards Kroměříž.',
  'Bystřice 13:35 to Kroměříž and Kroměříž 14:05 to Bystřice, both by Hulín, TOS, on a line of their own every 480: 2 buses more and one more every-480 line.'],
 ['251', '251 every 40, both ways by Pacetluky, 2 buses. The real buses are up to 19 minutes from a slot. From Bystřice two of the nine go by Pacetluky; the others are 5 minutes quicker between Prusinovice and Holešov.', 'the real departures, every 480: 3 or 4 buses.'],
 ['240', '240 every 80 to Ráztoka and every 120 to Hořansko, 2 buses. The Hlinsko 14:57, 15:57 and 17:27 are 30 to 40 minutes from a slot, the others less.', 'the real departures, every 480: five lines instead of two, up to 7 buses.'],
 ['141', '141 every 120 (2 buses) and 141 Chvalčov every 90 (1 bus). The Zlín 12:40 and the Bystřice 12:00 and 14:00 are exact, the Zlín 14:30 is 10 minutes from a slot, the Bystřice 15:40 20, the Zlín 13:15 and the Bystřice 16:35 35; of the Chvalčov buses the 15:05 and the 17:05 are 30 minutes off, the others exact.', 'the real departures, every 480: 3 buses Zlín – Bystřice, 1 to Držková and 2 to Chvalčov.'],
 ['125', '125 every 60, 2 buses. The real buses are 5 minutes or less from a slot, the short 13:05 Bystřice – Podhradní Lhota 30.', 'the real departures, every 480: 4 buses.'],
 ['941', '941 Lipová as two round trips from the school to Lipová. The real second one starts at the bus station (14:10, exact here) and turns at Rychlov, točna; here it comes back through Rychlov at 14:25 instead of 14:21. The 12:46 to the school has no slot.', 'four rows: the school – Lipová and the bus station – Rychlov, 1 bus as now, but no bus to the school.'],
 ['942', '942 every 60 at the real minutes and 942 Přerov every 120, 2 buses. Beyond Němčice the Holešov 15:00 and the Přerov 12:00 and 14:00 are exact, the Holešov 14:03 and 17:30 are 57 and 30 minutes from a slot, the Přerov 17:10 and 18:25 50 and 25.', 'the real Přerov departures, every 480: 3 buses instead of 1.'],
 ['254', '254 every 80 from end to end, 1 bus. Six real buses each way run to Žopy and four to Bořenovice, here six to both. The Žopy 14:01 and 16:41 are exact, six of the 17 trips are within 3 minutes of a slot, the others up to 39 minutes off.', 'Žopy every 80 and Bořenovice every 120 on two lines: 2 buses, and everyone changes at the railway station.'],
 ['155', '155 Lechotice every 120, 1 bus, with the two Otrokovice buses exact. The Holešov 14:35 is 16 minutes from a slot, the Lechotice 15:25 34, the last pair (19:05, 19:35) about 45.', 'Holešov 14:35, 16:20, 19:05 and Lechotice 15:25, 16:51, 19:35, every 480: 1 bus too, one bus each way fewer to Ludslavice and a turn of 1 minute.'],
 ['265', '265 with two round trips Hulín – Kvasice, 1 bus. The real 13:50 turns at Záhlinice, and its 14:00 back has no slot (the next bus to Hulín passes at 15:54). The real buses back take one of two roads, by Chrášťany (15:45) or by u štěrkoviště (14:00, 4:55); here the bus takes both, 2 minutes longer.', 'a line of its own Hulín – Záhlinice (13:50, 14:00): 1 bus more.'],
 ['253', '253 with its real minutes, 1 bus. Kroměříž 16:10 ends at Karlovice, not at Roštění 3 minutes on.', 'a line of its own to Roštění: 1 bus more.'],
 ['263', '263 every 80, 1 bus, with Trávnické zahrádky and Nová Dědina exact. The real Lubná buses are up to 35 minutes from a slot; the 13:50 and the 15:10 out and the 14:25 back are exact.', 'the real Lubná departures, every 480: 2 buses instead of 1.'],
 ['264', '264 every 80, 1 bus. The Kroměříž 16:10 and the Karolín 19:20 are exact, the 14:55, 15:22, 16:35 and 12:37 5 minutes or less off, the 13:10, 13:19 and 14:24 24 to 40.', 'the real departures, every 480: three lines, 3 buses.'],
 ['270', '270 and 270 Soběsuky every 120 each, an hour apart, 2 buses. The real buses are up to 23 minutes from the next bus of either line and up to 60 from one on their own road.', 'the real departures, every 480: 3 buses. Or 270 every 60 on the straight road, 2 buses: Soběsuky, Milovice and Cvrčovice then have only 272, with a change at Zdounky.'],
 ['271', '271 every 90, 1 bus. The 15:00 out and the 14:20 back are exact, the others 10 to 40 minutes from a slot.', 'Kroměříž 13:45, 15:00, 17:05 and Kostelany 14:20, 16:30, 17:35, every 480: 1 bus too, two buses out and one back fewer than the timetable.'],
 ['272', '272 every 80 and 272 Morkovice every 90, 2 buses. The Kroměříž 14:55, the Divoky 15:39 and the Zdounky 16:00 are exact, the others up to 40 minutes from a slot. By Dřínov the bus takes 38 and 42 minutes between Zdounky and Morkovice, the real one 22 and 26.', '272 Morkovice only to Dřínov, and the real Zdounky 14:25 and Morkovice 13:12 straight on a line of their own, every 480: 1 bus more.'],
 ['273', '273 every 80 to Kunkovice, 2 buses, and 273 Zborovice every 120, 1 bus: together ten buses each way to Rataje (really ten out, seven back). The Kroměříž 14:30, 16:45 and 18:30 and the Kunkovice 17:05 and 19:45 are exact, the others up to 40 minutes from a slot.', 'the real departures, every 480: ten pairs of ends, at least 4 buses.'],
 ['280', '280 every 40 all the way to Pačlavice, Lhota, 3 buses, with 280 Dřínov exact and 280 + 931 every 120. The real buses are up to 20 minutes from a slot. The Bojanovice 14:25 back is 53 minutes from a slot of 280 + 931.', 'the real departures, every 480: at least 8 buses in eight lines.'],
 ['931', '931 with its real minutes but for the Kojetín 13:05, which stands for the 12:10. The real 12:30 from Kroměříž runs on to Prostějov; here everyone changes at Kojetín. The school trip Kroměříž 14:05 – Bezměrov, náves (14:23) and 14:25 back is not typed: 280 + 931 calls at náves only on the way to Kroměříž.', 'a line of its own, every 480: 1 bus more.'],
 ['290', '290 every 40, 2 buses, as many as the real line runs. The real buses are up to 20 minutes from a slot.', 'the real departures, every 480: 4 buses in three lines.'],
 ['940', '940 and 940 Kroměříž – Chropyně every 120, 2 buses, so that Kroměříž – Kyselovice has a bus every hour or so. The 12:15 out and the 15:05 back on 940 and the 13:40 and 14:13 on 940 Kroměříž – Chropyně are exact, the others up to 60 minutes from a slot of their own end and 30 from any bus to Kyselovice. 940 Přerov – Chropyně has its real minutes, 1 bus.', 'the real departures, every 480: at least 5 buses in five lines.'],
 ['933', '933 every 120, 1 bus. The Morkovice 15:45 and the Uhřice 16:45 are exact, the Slížany 13:44 1 minute off, the others up to 52 minutes from a slot.', 'the real departures, every 480: Slížany, Uhřice and Dřínov apart, 3 or 4 buses.'],
 ['945', '945 every 60 and 945 Všechovice exact, 2 buses. The Podhradní Lhota 12:43, 13:42, 14:42 and 15:42 fit, the other real buses are up to 30 minutes from a slot.', 'every 40 to Košovy and no other line: 1 bus, but Všechovice loses its three buses from the valley.'],
 ['946', '946 every 120, 1 bus. The Bystřice 15:00 and the Kelč 15:40 are exact, the Bystřice 12:25 is 35 minutes from a slot, the 16:00 60, the Kelč 13:00 40. At these minutes it runs between the buses of 943 (Přerovsko page) from Býškovice to Všechovice and does not follow them.', 'every 160 (Bystřice 15:00, Kelč 13:00 and 15:40 exact), 1 bus too, but one bus fewer to Všechovice than the timetable.'],
 ['950', '950 every 120, 1 bus. The 14:40 out and the 15:25 back are exact, the others 15 to 35 minutes from a slot.', 'Bystřice 14:40, 15:05 and Hranice 15:25, 17:10, every 480: 2 buses, and fewer buses to Býškovice than the timetable.'],
 ['981', '981 every 80, 2 buses. The 12:45 and 16:45 out and the 12:55 and 16:55 back are exact, the others 5 to 20 minutes from a slot. The 18:45 to Nezamyslice, railway station has no line of its own.', 'the real departures, every 480: 2 buses to Vyškov and 1 to Nezamyslice.'],
 ['775002', 'MHD Kroměříž 2 leaves Bílany at 15:55 instead of 15:48.', 'the real 15:48: 1 bus more.'],
 ['775004', 'MHD Kroměříž 4 in turn every 30 minutes, 2 buses: until 15:30 exact but for the 12:55, then up to 15 minutes from the real ones.', 'the real departures, every 480, two lines: 2 or 3 buses.'],
 ['775005', 'MHD Kroměříž 5 every 60 to Horní Zahrady, 1 bus. The real buses are up to 29 minutes from a slot.', 'the real departures, every 480: three lines, up to 4 buses.'],
 ['775006', 'MHD Kroměříž 6 every 40 and 6 Vážany every 60, 2 buses, 20 departures for 17 real ones, up to 15 minutes off. 6 Vážany leaves at :10, so that it is at Vážany a quarter of an hour after line 4 and never together with 6.', 'one line every 30 by Vážany: 2 buses, one departure fewer than the timetable.'],
 ['775007', 'MHD Kroměříž 7 every 60 all day, 1 bus. The real buses run every 30 to 50 minutes from 12:53 to 16:23 and then stop; they are up to 21 minutes from a slot.', 'the six real round trips, every 480: 2 buses.'],
 ['775008', 'MHD Kroměříž 8 every 40, 1 bus. The real buses are up to 19 minutes from a slot.', 'the real departures, every 480: ten in a row do not fit (8 at most), so two lines, 2 buses.']]
NETWORK = [
 ['in', 'Timetables valid from 13 December 2026', 'Every line runs its regular timetable, except the two below.'],
 ['in', '950 Bystřice – Býškovice – Hranice, detour until 30 April 2027', 'The detour timetable is modelled.'],
 ['in', 'Kroměříž town lines', 'Their timetables are valid until 31 March 2027.'],
 ['out', '771983 Morkovice – Pačlavice – Vyškov', 'On the Vyškovsko sheet (most of its stops are in okres Vyškov).']]

# ================================================================================================ END OF LINES
c['lines'] = LINES
c['unmodelled'], c['coverage_exceptions'], c['owner_checks'], c['network_state'] = UNMODELLED, COVEX, OWNER, NETWORK
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))

"""The line designs of the Chomutov · Jirkov page: config.json -> lines, unmodelled, coverage_exceptions, owner_checks, network_state.
Designed by hand on 22 Dec 2026 on the timetable of Tuesday 12 January 2027 by the rules of 18-22 Dec 2026 (kb/rules/bus-sheets.md "Simplified cards", "Spacing on a
shared road"; registers/ULK/briefs/BRIEF.md): the trolleybuses on their real minutes, the buses on plain intervals between them. What each line types and leaves off,
and how the minutes were chosen: method-check-2026-12-22.md. Stop names are found by substring among the line's own stops, so a renamed stop stops the run.
Edit and rerun scripts/run.py --audits."""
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
def trip(sp): h = [t for t in T[CUR] if t['sp'] == sp]; assert len(h) == 1, (CUR, sp); return h[0]
def ins(stops, after, *new):
    """a stop list with stops put in after the first call at `after`"""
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
def as_line(L, f, *a, **k):
    """a row run as another line: everyone gets off, the trolleybus changes its number (the row's trips are read from that line)"""
    global CUR
    me, CUR = CUR, L
    try: return f(*a, lines=[L], **k)
    finally: CUR = me
def X(*a, **k):
    """a row typed as exactly the real trips at its minutes (every 480), a turn of at least 2 minutes before it"""
    return leg(*a, exact=True, **{'lay': 2, **k})
def I(*a, **k):
    """a row on a plain interval, a turn of at least 2 minutes before it"""
    return leg(*a, **{'lay': 2, **k})
W8 = ['12:00', '20:00']
def sim(name, every, why, *legs): return dict(name=name, every=every, legs=list(legs), why=why, window=W8)
def line(L, core, note, *sims, anchor='15:00'): LINES[L] = dict(core=[S(x) for x in core], note=note, sim=list(sims), anchor=anchor)

JA, CA, HK = 'Jirkov, autobusové nádraží', 'Chomutov, autobusové nádraží', 'Jirkov, Horník'
PI, PO, KA, GL = 'Chomutov, Písečná', 'Chomutov, poliklinika', 'Jirkov, Kaufland', 'Chomutov, Globus'
PA, UP, VO, ZV = 'Chomutov, Palackého', 'Chomutov, u pekárny', 'Chomutov, Vodní', 'Chomutov, Zadní Vinohrady'
OK, DR, MA, CE, NS = 'Chomutov, Okály', 'Droužkovice', 'Chomutov, Masokombinát', 'Černovice', 'Chomutov, Nové Spořice'

# ================================================================================================ trolleybuses, on their real minutes
CUR = '340'
line(CUR, [JA, 'Zahradní TIP', PA, PO],
 'Trolleybus poliklinika – Palackého – Březenecká – Zahradní – Jirkov: every 30 minutes until 8:13 and from 12:43 to 18:43, every hour in between and in the evening (Jirkov 18:32 and 19:33, poliklinika 19:56). '
 'With 341, 350, 351, 352 and 353 a trolleybus passes Kamenná every 7 or 8 minutes towards the centre and every 5 to 10 back.',
 sim('340', 30, 'Every 30, 3 trolleybuses: Jirkov :17 and :47 to poliklinika, 32 minutes; poliklinika :13 and :43 back, 31 minutes. The real minutes; like the real ones they wait 24 minutes at poliklinika.',
     I(JA, PO, 17, sp=35), I(PO, JA, 13, sp=40)))

CUR = '341'
line(CUR, [HK, 'Zahradní TIP', VO, PA],
 'Trolleybus ring from Jirkov, Horník by Zahradní and Březenecká to the centre, there round by Vinohradská, Vodní, Palackého and Lipská I, and the same way back to Horník. Horník is the only terminal. '
 'The real ones run every 30 minutes until 8:03 and from 13:03 to 18:03, every hour in between and in the evening.',
 sim('341', 30, 'Every 30, 2 trolleybuses: Horník :03 and :33, 57 minutes round, on the real minutes.', I(HK, HK, 3, sp=37)))

CUR = '350'
line(CUR, [PI, PA, PO],
 'Trolleybuses 350 Písečná – Palackého – poliklinika and 351 Písečná – Vodní – Chomutov, autobusové nádraží, both by Zahradní TIP. The real ones run every hour in the morning and from 13:00 to 19:00, six each way in the afternoon. '
 'One Simutrans line runs both: at Písečná everyone gets off, and the trolleybus that came as 350 leaves as 351 and the other way round. On two lines they would need 4 trolleybuses.',
 sim('350 + 351', 60, 'Every 60, 3 trolleybuses, on the real minutes: as 350 Písečná :32 to poliklinika (24 minutes) and :20 back (26); as 351 Písečná :02 to the bus station (26) and :52 back (25). '
     'The real 18:25 from Písečná and 19:00 from poliklinika are 7 and 20 minutes from a slot. Line number: 350 at the first Písečná, 351 at the second.',
     I(PI, PO, 32, sp=13), I(PO, PI, 20, sp=12), as_line('351', I, PI, CA, 2, sp=11), as_line('351', I, CA, PI, 52, sp=10)))
CUR = '351'; line(CUR, [PI, VO, CA], 'It is on the card of 350.')

CUR = '352'
line(CUR, [PI, PA, PO],
 'Trolleybuses 352 Písečná – Palackého – poliklinika and 353 Písečná – Vodní – Chomutov, autobusové nádraží, both by Zahradní I and II, every hour all day. '
 'One Simutrans line runs both: at Písečná everyone gets off, and the trolleybus that came as 352 leaves as 353 and the other way round. On two lines they would need 4 trolleybuses.',
 sim('352 + 353', 60, 'Every 60, 3 trolleybuses, on the real minutes: as 352 Písečná :47 to poliklinika (24 minutes) and :35 back (26); as 353 Písečná :17 to the bus station (26) and :09 back (25). '
     'Between 8:15 and 12:30 and after 18:45 the real ones leave 4 to 12 minutes later. Line number: 352 at the first Písečná, 353 at the second.',
     I(PI, PO, 47, sp=21), I(PO, PI, 35, sp=22), as_line('353', I, PI, CA, 17, sp=21), as_line('353', I, CA, PI, 9, sp=20)))
CUR = '353'; line(CUR, [PI, VO, CA], 'It is on the card of 352.')

# ================================================================================================ buses
CUR = '301'
line(CUR, [JA, 'Zahradní TIP', 'Severka', GL],
 'Globus – Kostnická – Severka – Březenecká – Zahradní – Jirkov. The real buses leave at changing minutes, 15 to 60 minutes apart, 14 from each end between 12:00 and 20:00. Two more start at Kadaňská kaplička at 13:50 and 14:55, just ahead of a bus from Globus; they have no slot of their own. '
 'Simplified: one plain line every 30.',
 sim('301', 30, 'Every 30, 3 buses: Jirkov :05 and :35 to Globus, 35 minutes; Globus :25 and :55 back, 32 minutes. Ten of the 14 real buses from Jirkov leave within 5 minutes of these times; the real 14:55, 15:25, 16:25, 17:25, 18:25 and 19:25 from Globus are exact.',
     I(JA, GL, 5, sp=33), I(GL, JA, None, sp=28, knot='Kadaňská kaplička', knot_at=[27], knot_rt=2)))

CUR = '302'
line(CUR, [CA, 'Severka', 'Zahradní TIP', KA], 'Chomutov, autobusové nádraží – Kostnická – Severka – Březenecká – Zahradní – Písečná – Kaufland, every hour all day.',
 sim('302', 60, 'Every 60, 1 bus: the bus station :20, Kaufland :50, 26 minutes each way, on the real minutes.', I(CA, KA, 20, sp=19), I(KA, CA, 50, sp=20)))

CUR = '303'; PV, JZ = 'Chomutov, Povodí Ohře', 'Chomutov, Jezero'
line(CUR, [PV, PA, ZV, 'SD aréna', JZ],
 'Povodí Ohře – Severka – Palackého – Zadní Vinohrady, and on to SD aréna and Aquasvět or to Jezero. The real buses leave every 20 to 60 minutes; of the 13 each way between 12:00 and 20:00 five run to or from Jezero, six to Aquasvět or from SD aréna, two only to or from Zadní Vinohrady. '
 'Simplified: one plain line every 30, and every bus runs by SD aréna and Aquasvět to Jezero.',
 sim('303', 30, 'Every 30, 2 buses: Povodí Ohře :20 and :50 to Jezero, 24 minutes; Jezero :22 and :52 back, 25 minutes (Zadní Vinohrady :00 and :30).',
     I(PV, JZ, 20, sp=37, core_to=ZV), I(JZ, PV, None, sp=40, knot=ZV, knot_at=[30], knot_rt=8)))

CUR = '304'; PH = 'Chomutov, Podhorská'
line(CUR, [PH, 'Autoškola', PA, PO],
 'Podhorská – Kadaňská – Autoškola – Lipská II – Palackého – poliklinika. The real buses leave Podhorská at 12:55, 14:32, 15:32, 16:26, 17:26, 18:35 and 19:55 and poliklinika at 12:15, 14:10, 15:10, 16:00, 17:00, 18:10 and 19:30. '
 'Autoškola, Třebízského and Lipská II are passed in this order both ways. Simplified: one plain line every 60.',
 sim('304', 60, 'Every 60, 1 bus: Podhorská :32 to poliklinika, poliklinika :10 back, 19 minutes each way.', I(PH, PO, 32, sp=17), I(PO, PH, 10, sp=18)))

CUR = '306'
line(CUR, [PO, PA, 'Severka', 'Autoškola', GL],
 'Poliklinika – Palackého – Mostecká – Chomutov, železniční zastávka – Severka – Kostnická – Autoškola – Lipská II, about every two hours; some buses run on to Globus, and some go round by Povodí Ohře. '
 'The real buses leave poliklinika at 12:50 and 16:37 (to Lipská II), 14:40 and 18:15 (to Globus), Autoškola at 12:15, 13:30 and 17:15 and Globus at 16:00. '
 'Simplified: one plain line every 120, and every bus runs to and from Globus, on the way out round by Povodí Ohře.',
 sim('306', 120, 'Every 120, 1 bus: poliklinika 12:40, 14:40, 16:40, 18:40 to Globus, 30 minutes; Globus 12:00, 14:00, 16:00, 18:00 back, 26 minutes.',
     I(PO, GL, '14:40', sp=14, core_to='Lipská II'), I(GL, PO, None, sp=15, knot='Autoškola', knot_at=['16:06'], knot_rt=6)))

CUR = '307'
line(CUR, [VO, PA, CA, 'Spořice'],
 'A ring from Vodní by Palackého and the bus station to Spořice and back to Vodní, the only terminal. The real buses leave at 12:14, 12:55, 13:35, 14:34, 15:24, 16:14, 17:14, 18:05 and 19:19. The 14:34 and the 18:05 call at Železárny first, the 12:55 and the 17:14 at the end of the round; the 13:35, 14:34 and 15:24 go by Spořice, V Loužích. '
 'Simplified: one plain line every 45, and every bus goes by Železárny and V Loužích, as the real 14:34. To Železárny from the town stay on the bus through Vodní.',
 sim('307', 45, 'Every 45, 1 bus: Vodní 12:10, 12:55, 13:40, 14:25, 15:10, 15:55, 16:40, 17:25, 18:10, 18:55, 19:40, 39 minutes round.', I(VO, VO, '12:55', sp=27)))

CUR = '308'
line(CUR, [OK, PA, 'Průmyslová zóna I', DR],
 'Okály – Severka – Palackého – Pražská – Droužkovice. Around the shift changes some buses go by Průmyslová zóna I (Okály 13:05 and 13:30, Droužkovice 14:10 and 14:32); the 15:05 from Okály ends at u pekárny, and the 16:10 to Okály starts at Pražská. '
 'The two morning buses to Březno, zdravotní středisko (Okály 6:31 and 7:10, back 7:05 and 7:48) have no slot; 565 stops there (Lounsko · Chomutovsko page). '
 'Simplified: one plain line every 40, and every bus runs to Droužkovice by Průmyslová zóna I.',
 sim('308', 40, 'Every 40, 2 buses: Okály 12:25, 13:05, 13:45, 14:25, 15:05 …, Droužkovice 12:28, 13:08, 13:48, 14:28, 15:08 …, 23 minutes each way.',
     I(OK, DR, '13:05', sp=29, core_to=UP), I(DR, OK, '13:08', sp=28)))

CUR = '309'
line(CUR, [MA, VO, UP, PA, 'U Hačky', NS, CE],
 'Masokombinát or Vodní – Palackého – Kadaňská – Černovice or Nové Spořice, 13 real buses out and 12 back between 12:00 and 20:00. Seven each way run to and from Černovice, most of them from Masokombinát. '
 'The 14:11 from Černovice goes round by PZ Nové Spořice, the only bus there in the afternoon. The 8:26 from Vodní to Globus has no slot; 301 and 306 stop there. '
 'Simplified: two plain lines that leave u pekárny about half an hour apart. Every bus from Černovice calls at PZ Nové Spořice; towards Černovice none does, so ride through Černovice.',
 sim('309 Černovice', 60, 'Every 60, 1 bus: Masokombinát :44 to Černovice, 19 minutes; Černovice :11 by PZ Nové Spořice (:15) back, 21 minutes.',
     I(MA, CE, None, sp=31, knot=UP, knot_at=[48], knot_rt=4), I(CE, MA, 11, sp=28, core_to=UP)),
 sim('309 Nové Spořice', 120, 'Every 120, 1 bus, which runs in turn to Vodní and to Masokombinát, as the real one from 14:40 to 16:30: Nové Spořice 12:40, 14:40, 16:40, 18:40 to Vodní, 14 minutes; Vodní 13:16, 15:16, 17:16, 19:16 back, 14; '
     'Nové Spořice 13:45, 15:45, 17:45, 19:45 to Masokombinát, 15; Masokombinát 12:14, 14:14, 16:14, 18:14 back, 16.',
     I(NS, VO, '14:40', sp=30), I(VO, NS, '15:16', sp=33), I(NS, MA, '15:45', sp=34), I(MA, NS, '16:14', sp=37)))

CUR = '312'; DZ = 'Chomutov, Důl Jana Žižky'
line(CUR, [OK, PA, DZ],
 'The shift bus Okály – Březenecká I – Chomutov, železniční zastávka – Palackého – industrial zone – Důl Jan Žižka. It runs only around the shift changes and is the only bus of Pod Strážištěm.',
 sim('312', 480, 'Okály 13:30, Důl Jan Žižka 14:12 back, 16 minutes each way, 1 bus. In the game also at 5:30 and 21:30 and back at 6:12 and 22:12; the real ones leave at 5:30 and 21:20 and at 6:10 and 22:15. The other morning buses (Okály 6:30 and 7:30, back 7:10 and 7:50) have no slot.',
     X(OK, DZ, '13:30', sp=7), X(DZ, OK, '14:12', sp=8)))

CUR = '313'
line(CUR, [JA, 'Na Borku', 'Jirkov, Březenec', KA],
 'Jirkov, autobusové nádraží – Staré Vinařice – Na Borku – Nové Ervěnice – Písečná – Kaufland, every hour all day. Two real buses each way in the afternoon go round by Březenec (Jirkov 13:40 and 15:40, Kaufland 15:19 and 18:19), and no other line does. '
 'Simplified: every bus goes round by Březenec, which takes 7 minutes more.',
 sim('313', 60, 'Every 60, 1 bus: Jirkov :47 to Kaufland, 27 minutes; Kaufland :19 back, 25 minutes. The real minutes; the two buses that really go by Březenec leave Jirkov at :40.', I(JA, KA, 47, sp=23), I(KA, JA, 19, sp=22)))

CUR = '314'
line(CUR, [PO, VO, PA, ZV, 'Jezero'],
 'A ring from poliklinika by Vodní, Palackého, Zadní Vinohrady and Jezero and back to poliklinika, the only terminal. In the afternoon the real bus leaves at 14:30, 15:25, 16:25 and 17:05. '
 'Simplified: one plain line every 90.',
 sim('314', 90, 'Every 90, 1 bus: poliklinika 13:00, 14:30, 16:00, 17:30 and 19:00, 37 minutes round. At Mostecká it is 7 minutes behind 303.', I(PO, PO, '14:30', sp=15)))

CUR = '316'
line(CUR, [CA, 'Zoopark', 'Na Borku', JA], 'Chomutov, autobusové nádraží – Moravská – Zoopark – Písečná – Na Borku – Staré Vinařice – Jirkov, autobusové nádraží, every hour all day.',
 sim('316', 60, 'Every 60, 1 bus: Jirkov :00 to Chomutov, 25 minutes; Chomutov :30 back, 24 minutes, on the real minutes.', I(JA, CA, 0, sp=21), I(CA, JA, 30, sp=22)))

CUR = '317'; PC, D2, Z2, D3 = 'Přečaply', 'Dukelská II', 'Průmyslová zóna II', 'Důl Jana Žižky'
line(CUR, [CA, VO, Z2, 'Údlice, náměstí', PC],
 'Chomutov, autobusové nádraží – Palackého – Vodní – Důl Jan Žižka – Údlice – Přečaply. The real buses leave the bus station at 12:50 (only to Průmyslová zóna II), 14:00 (to Přečaply), 14:41, 16:00 and 17:30 (to Údlice), and come back from Průmyslová zóna II at 13:22, Přečaply 14:20 and Údlice 15:00, 17:00 and 18:00. '
 'Simplified: one plain line every 90, and every bus runs to Přečaply and calls at Průmyslová zóna II both ways, which takes 2 minutes more. 569 and 732 also serve Údlice and Přečaply (Lounsko · Chomutovsko page).',
 sim('317', 90, 'Every 90, 1 bus: the bus station 13:00, 14:30, 16:00, 17:30, 19:00 to Přečaply, 19 minutes; Přečaply 11:56, 13:26, 14:56, 16:26, 17:56, 19:26 back (Údlice 4 minutes later), 20 minutes.',
     I(CA, PC, '16:00', stops=ins(trip(9)['S'], D2, Z2), rt=19, core_to=D2),
     I(PC, CA, None, stops=ins(trip(10)['S'], D3, Z2), rt=20, knot='Údlice, náměstí', knot_at=['15:00'], knot_rt=4)))

# ================================================================================================ page texts
UNMODELLED = {
 '310': 'One morning bus on workdays except in July and August, Jirkov, autobusové nádraží 7:15 by V Alejích to Globus. 301 runs between the same ends; 578, 580 and 586 stop at V Alejích (Lounsko · Chomutovsko page).',
 '311': 'Chomutov, železniční stanice – Jirkov, autobusové nádraží, only on 24 and 31 December.'}
COVEX = {}
OWNER = [
 ['340', '340 every 30, 3 trolleybuses. The real minutes from 12:43 to 18:13 and the 18:43; the 12:28, 18:32, 19:33 and 19:56 are 11 to 15 minutes from a slot.', 'the real departures, every 480: two lines with 28 values, at least 4 trolleybuses.'],
 ['350', '350 + 351 every 60, 3 trolleybuses, also between 12:00 and 13:00 and after 19:00, when the real ones do not run. The real minutes, but for the 18:25 and the 19:00 of 350.', 'every 480 with 6 values in each of the four rows: the same 3 trolleybuses, 24 values instead of 4.'],
 ['352', '352 + 353 every 60, 3 trolleybuses. The real minutes from 12:35 to 18:35; the others are 4 to 12 minutes from a slot.', 'every 480 with 8 values in each of the four rows: the same 3 trolleybuses, 32 values instead of 4.'],
 ['301', '301 every 30, 3 buses. Of 30 real trips 12:00–20:00, 19 are within 5 minutes of a typed bus, all within 15 (eight of them 15: 17:20, 18:20 and 19:50 from Jirkov, 12:10, 12:40, 13:10, 14:10 and 16:40 from Globus). The two buses from Kadaňská kaplička have no slot of their own.', 'the real departures, every 480: three lines with 30 values, at least 5 buses.'],
 ['303', '303 every 30, 2 buses. Of 26 real trips 12:00–20:00, 21 are within 5 minutes of a typed bus, all within 10. Every bus runs to Jezero, really ten of the 26.', 'the real departures, every 480: a line for each of the three ends, 7 buses.'],
 ['304', '304 every 60, 1 bus. Of 14 real trips 12:00–20:00, 7 are within 5 minutes of a typed bus, 11 within 15, the farthest (12:55 and 19:55 from Podhorská) 23.', 'the real departures, every 480, 14 values, 1 bus with one turn of 1 minute, else 2.'],
 ['306', '306 every 120, 1 bus. The real 14:40 and 16:37 from poliklinika and the 16:00 from Globus have their slot; the 17:15 from Autoškola is 51 minutes from one, the 13:30 36, the 18:15 from poliklinika 25. Four of the eight real buses go round by Povodí Ohře or run to or from Globus.', 'the real departures, every 480: two lines (to Lipská II and to Globus), at least 2 buses.'],
 ['307', '307 every 45, 1 bus. Eleven typed rounds for nine real ones; the real buses are up to 21 minutes from a slot (the 19:19), four of the nine within 5.', 'the real departures, every 480: two lines (9 values), 2 buses. Every 60 would be one round short of the real nine.'],
 ['308', '308 every 40, 2 buses. Of 21 real trips 12:00–20:00, 10 are within 5 minutes of a typed bus, 18 within 15, the farthest (14:10 from Droužkovice) 18. Every bus goes by Průmyslová zóna I, really four of the 21.', 'the real departures, every 480: one line straight on and one by the zone, 19 values, at least 4 buses.'],
 ['309', '309 Černovice every 60 and 309 Nové Spořice every 120 with a round to Vodní and one to Masokombinát, 1 bus each. Of 25 real trips 12:00–20:00, 13 are within 5 minutes of a typed bus with the same ends and 16 within 15. '
  'The 16:35 from Nové Spořice and the 17:09 to it are 50 and 55 minutes from one, but 5 from the bus to and from Vodní; the 17:41 and the 18:14 from Masokombinát and the 18:10 from Nové Spořice are 30 to 33. The four between Černovice and Vodní (12:00, 12:33, 12:54, 19:13) have no direct bus; change at Palackého.',
  'the real departures, every 480: a line for each of the four pairs of ends, 25 values, at least 5 buses.'],
 ['313', '313 every 60, 1 bus, always round by Březenec (really two buses each way). The 13:40 and the 15:40 from Jirkov leave 7 minutes later here.', 'the 12 buses straight on and the 4 round by Březenec on two every-480 lines, 4 buses.'],
 ['314', '314 every 90, 1 bus. The 14:30 is exact, the 16:25 and the 17:05 are 25 minutes from a slot, the 15:25 35. Five typed rounds for four real ones.', 'every 60 (:30), also 1 bus, twice as many rounds as in reality; or the real four, every 480, 1 bus.'],
 ['317', '317 every 90, 1 bus. The 16:00 and the 17:30 from Chomutov and the 15:00 and the 18:00 from Údlice are exact; the 12:50, the 13:22 and the 14:41 are 10 to 14 minutes from a slot, the 14:00, the 14:20 and the 17:00 30 to 36.', 'the real departures, every 480: three lines (Průmyslová zóna II, Údlice, Přečaply), 10 values, 3 buses.'],
 ['Trains to Jirkov', 'From 5 to 9 June and from 30 September to 18 November 2027 no trains are planned between Chomutov město and Jirkov (U14), with buses instead. The bus stop at the station in Jirkov is served by 561, 565, 568 and 570 (Lounsko · Chomutovsko page), not by the town lines. 302 and 313 stop at Jirkov, železniční zastávka, which is another station, without U14. 306, 312, 341, 351 and 353 stop at Chomutov, železniční zastávka. The town lines stay as they are.',
  'the replacement buses for these weeks, once their timetable is out.']]
NETWORK = [['in', 'Timetables valid from 13 December 2026', 'The detour of 303, 314 and 317 round Riegrova ended on 22 December 2026.']]
c['lines'] = LINES
c['unmodelled'], c['coverage_exceptions'], c['owner_checks'], c['network_state'] = UNMODELLED, COVEX, OWNER, NETWORK
json.dump(c, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lines set:', len(LINES), 'Simutrans lines:', sum(len(x['sim']) for x in LINES.values()))
